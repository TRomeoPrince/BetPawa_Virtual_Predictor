"""Current-season, per-market risk lifecycle for BPV.

High Alert is caused only by actual RED_FOLDER odds/selection anomalies;
Moderate Risk follows the event without hiding any choices. A possible
pattern shift requires independently settled observations after the alert.
An alternative is frozen BEFORE its later validation starts. An observed
recovery retires the warning. No conclusion assumes bookmaker manipulation.

Exactly one shared collector calls observe(). All state is season-scoped SQLite.
"""
from __future__ import annotations

from collections import defaultdict

from . import adaptive_market_engine as adaptive

# Evidence gates are minimum sample sizes, never numeric odds triggers.
MIN_PRE_EVENTS = 8
MIN_POST_EVENTS = 8
MIN_POST_DAYS = 3
MIN_DECLINE = .20
RECOVERY_TOLERANCE = .10
MIN_CHALLENGER_EVENTS = 12
MIN_CHALLENGER_DAYS = 5
MIN_CHALLENGER_RATE = .60


def ensure_schema(con):
    con.executescript("""
    CREATE TABLE IF NOT EXISTS pattern_risk_lifecycle (
        season TEXT NOT NULL,
        league TEXT NOT NULL,
        role TEXT NOT NULL,
        market TEXT NOT NULL,
        first_alert_md INTEGER NOT NULL,
        latest_high_md INTEGER NOT NULL,
        state TEXT NOT NULL DEFAULT 'HIGH_ALERT',
        baseline_wins INTEGER NOT NULL DEFAULT 0,
        baseline_tests INTEGER NOT NULL DEFAULT 0,
        challenger_role TEXT,
        challenger_market TEXT,
        challenger_frozen_md INTEGER,
        updated_md INTEGER NOT NULL,
        PRIMARY KEY(season,league,role,market)
    );
    CREATE TABLE IF NOT EXISTS pattern_risk_events (
        season TEXT NOT NULL, league TEXT NOT NULL,
        role TEXT NOT NULL, market TEXT NOT NULL,
        matchday INTEGER NOT NULL, reason TEXT NOT NULL,
        detail_json TEXT,
        PRIMARY KEY(season,league,role,market,matchday,reason)
    );
    CREATE INDEX IF NOT EXISTS risk_events_current_season
      ON pattern_risk_events(season,league,role,market,matchday);
    """)


def _results(con, season, league, role, market, low=1, high=None):
    """Settle by source MD + trigger, not by two correlated BOTH fixtures."""
    sql="""SELECT target_matchday,trigger_position,result
        FROM adaptive_forward_trials WHERE season=? AND league=?
          AND role=? AND market=? AND target_matchday>=?"""
    args=[season,league,role,market,int(low)]
    if high is not None:
        sql+=" AND target_matchday<?"
        args.append(int(high))
    sql+=" ORDER BY target_matchday,trigger_position"
    groups=defaultdict(list)
    for row in con.execute(sql,args):
        groups[(int(row["target_matchday"]),int(row["trigger_position"]))].append(row["result"])
    complete={key:all(bool(x) for x in vals) for key,vals in groups.items()
              if vals and all(x is not None for x in vals)}
    count=len(complete)
    wins=sum(complete.values())
    days=len({day for day,_ in complete})
    return {"wins":wins,"tests":count,"days":days,
            "rate":wins/count if count else None}


def _warning(status, row, post):
    """Return a succinct factual alert. Never leak internal research counters."""
    reason={
        "HIGH_ALERT":"HIGH_ALERT",
        "MODERATE_RISK":"POST_ALERT_MONITORING",
        "POSSIBLE_SHIFT":"PERFORMANCE_DETERIORATION",
        "NEW_PATTERN_VERIFIED":"VALIDATED_ALTERNATIVE",
    }.get(status)
    if reason is None:
        return None
    out={"status":status,"reason":reason,
         "alert_matchday":int(row["first_alert_md"])}
    if status=="POSSIBLE_SHIFT":
        out["conclusion"]="Recent prospectively recorded outcomes are weaker than the pre-alert baseline."
    if status=="NEW_PATTERN_VERIFIED":
        target=row["challenger_market"]
        if target in adaptive.LABELS:
            out["replacement_market"]=adaptive.LABELS[target]
        out["conclusion"]="Alternative passed subsequent forward observation; future results are not guaranteed."
    if status=="MODERATE_RISK":
        out["conclusion"]="This market is being monitored following earlier unusual activity."
    return out


def observe(con, season, matchday, league, role, market, high_alerts):
    """Advance one exact season/league/role/market once per source matchday.

    Call only after prospective trials from earlier MDs are settled, with
    anomalies already evaluated against previously recorded season odds.
    """
    key=(str(season),str(league),str(role),str(market))
    md=int(matchday)
    now_alerts=[w for w in high_alerts if w.get("status")=="RED_FOLDER"]
    existing=con.execute("""SELECT * FROM pattern_risk_lifecycle
      WHERE season=? AND league=? AND role=? AND market=?""",key).fetchone()
    if existing and int(existing["updated_md"])>=md and (
            int(existing["updated_md"])>md or not now_alerts):
        # A repeated preparation in the SAME round must not prematurely
        # downgrade a red alert because provider quotes temporarily vanished.
        return _warning(existing["state"],existing,None)

    if now_alerts:
        # An alert from this MD is one event. Repeated preparation cannot
        # create extra observations or overwrite an earlier pre-alert baseline.
        import json
        for signal in now_alerts:
            con.execute("""INSERT OR IGNORE INTO pattern_risk_events
              (season,league,role,market,matchday,reason,detail_json)
              VALUES(?,?,?,?,?,?,?)""",(*key,md,str(signal["reason"]),
                  json.dumps(signal,separators=(",",":"))))
        if existing is None or existing["state"]=="RECOVERED":
            baseline=_results(con,*key,low=1,high=md)
            con.execute("""INSERT INTO pattern_risk_lifecycle
              (season,league,role,market,first_alert_md,latest_high_md,
               state,baseline_wins,baseline_tests,updated_md)
              VALUES(?,?,?,?,?,?,'HIGH_ALERT',?,?,?)
              ON CONFLICT(season,league,role,market) DO UPDATE SET
                 first_alert_md=excluded.first_alert_md,
                 latest_high_md=excluded.latest_high_md,
                 state='HIGH_ALERT',
                 baseline_wins=excluded.baseline_wins,
                 baseline_tests=excluded.baseline_tests,
                 challenger_role=NULL,challenger_market=NULL,
                 challenger_frozen_md=NULL,updated_md=excluded.updated_md
            """,(*key,md,md,baseline["wins"],baseline["tests"],md))
        else:
            con.execute("""UPDATE pattern_risk_lifecycle
              SET latest_high_md=?,updated_md=?,state=?
              WHERE season=? AND league=? AND role=? AND market=?""",
              (md,md,"HIGH_ALERT",*key))
        existing=con.execute("""SELECT * FROM pattern_risk_lifecycle
          WHERE season=? AND league=? AND role=? AND market=?""",key).fetchone()
        return _warning("HIGH_ALERT",existing,None)

    if existing is None or existing["state"]=="RECOVERED":
        return None
    first=int(existing["first_alert_md"])
    baseline_n=int(existing["baseline_tests"])
    baseline_rate=(int(existing["baseline_wins"])/baseline_n if baseline_n else None)
    post=_results(con,*key,low=first+1,high=md)
    enough=(baseline_n>=MIN_PRE_EVENTS and post["tests"]>=MIN_POST_EVENTS
            and post["days"]>=MIN_POST_DAYS)
    deteriorated=bool(enough and baseline_rate is not None and
                      post["rate"] is not None and
                      baseline_rate-post["rate"]>=MIN_DECLINE)
    recovered=bool(enough and baseline_rate is not None and
                   post["rate"] is not None and
                   post["rate"]>=baseline_rate-RECOVERY_TOLERANCE)
    state="POSSIBLE_SHIFT" if deteriorated else "RECOVERED" if recovered else "MODERATE_RISK"
    if existing["state"]=="NEW_PATTERN_VERIFIED":
        # A verified shift remains informational for the current season;
        # it is not retracted by a single subsequent fluctuation.
        state="NEW_PATTERN_VERIFIED"
    challenger_role=existing["challenger_role"]
    challenger_market=existing["challenger_market"]
    frozen_md=existing["challenger_frozen_md"]
    if challenger_role and challenger_market and frozen_md:
        # Strictly *after* the freeze, not the data used to select contender.
        champion=_results(con,season,league,challenger_role,challenger_market,
                          low=int(frozen_md)+1,high=md)
        incumbent=_results(con,*key,low=int(frozen_md)+1,high=md)
        validated=(champion["tests"]>=MIN_CHALLENGER_EVENTS
                   and champion["days"]>=MIN_CHALLENGER_DAYS
                   and champion["rate"] is not None
                   and champion["rate"]>=MIN_CHALLENGER_RATE
                   and (incumbent["rate"] is None or
                        champion["rate"]>incumbent["rate"]))
        if state=="POSSIBLE_SHIFT" and validated:
            state="NEW_PATTERN_VERIFIED"
        elif state=="RECOVERED":
            # No further shift recommendation while the original recovered.
            challenger_role=challenger_market=frozen_md=None
    elif state=="POSSIBLE_SHIFT":
        # Candidate discovery looks at already SETTLED observations, but
        # never calls those results prospective validation of that candidate.
        options=[]
        for alt_market in adaptive.LABELS:
            if alt_market==market:
                continue
            # Compare possible replacements on the same role and league.
            alt=_results(con,season,league,role,alt_market,
                         low=first+1,high=md)
            if (alt["tests"]>=MIN_POST_EVENTS and alt["days"]>=MIN_POST_DAYS
                    and alt["rate"] is not None
                    and alt["rate"]>=MIN_CHALLENGER_RATE
                    and alt["rate"]>post["rate"]):
                options.append((alt["rate"],alt["tests"],alt_market))
        if options:
            options.sort(key=lambda t:(-t[0],-t[1],t[2]))
            challenger_role=role
            challenger_market=options[0][2]
            frozen_md=md

    con.execute("""UPDATE pattern_risk_lifecycle SET state=?,updated_md=?,
       challenger_role=?,challenger_market=?,challenger_frozen_md=?
       WHERE season=? AND league=? AND role=? AND market=?""",
       (state,md,challenger_role,challenger_market,frozen_md,*key))
    row=con.execute("""SELECT * FROM pattern_risk_lifecycle
       WHERE season=? AND league=? AND role=? AND market=?""",key).fetchone()
    return _warning(state,row,post)


def verified_shifts(con,season,league=None):
    """Active confirmed alternatives, for actual current-round fixture matching."""
    where="WHERE season=? AND state='NEW_PATTERN_VERIFIED'"
    args=[str(season)]
    if league:
        where+=" AND league=?"
        args.append(league)
    return con.execute("""SELECT league,role,market,challenger_role,
      challenger_market,challenger_frozen_md FROM pattern_risk_lifecycle """+
      where,args).fetchall()
