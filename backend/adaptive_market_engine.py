"""Season-local Pattern Test forward monitor and guarded market promotion.

The shared provider worker calls advance() once when a *verified, unplayed*
round is available. It observes every candidate before its outcome is known,
grades only against later verified settlement, and promotes a frozen candidate
only after sufficient independent forward rounds. No bettor action polls the
source. Everything stays in the existing local/Railway SQLite volume.

Important: a historical hit rate is descriptive and is NOT a calibrated
probability. A sudden odd, extra selections or a losing cluster is a warning,
not evidence of bookmaker intent or a guaranteed reversal.
"""
from __future__ import annotations

from collections import defaultdict
from datetime import datetime, timezone
from time import time

from . import pattern_rotation as rotation
from . import pattern_season_hunt as hunt
from .db import connect, get_cached_round

MARKETS_BY_CATEGORY={
    "overs":("over25","over35"),
    "unders":("under25","under35"),
    "btts":("btts_yes","btts_no"),
}
LABELS={
    "over25":"Over 2.5 FT","over35":"Over 3.5 FT",
    "under25":"Under 2.5 FT","under35":"Under 3.5 FT",
    "btts_yes":"BTTS YES","btts_no":"BTTS NO",
}
ROLES=("winner","loser","both","position_match")
# Evidence floors for describing a prospective validation. They are research
# safeguards, not an assertion of success probability or a fixed odds range.
MIN_TRAIN_MATCHDAYS=3
MIN_TRAIN_EVENTS=8
MIN_FORWARD_MATCHDAYS=5
MIN_FORWARD_EVENTS=12
MIN_FORWARD_RATE=.60
MIN_CHALLENGER_EVENTS=8
MIN_CHALLENGER_MATCHDAYS=3


def _schema(con):
    con.executescript("""
    CREATE TABLE IF NOT EXISTS adaptive_regimes (
      season TEXT NOT NULL, league TEXT NOT NULL, category TEXT NOT NULL,
      role TEXT NOT NULL, market TEXT NOT NULL, frozen_matchday INTEGER NOT NULL,
      status TEXT NOT NULL DEFAULT 'OBSERVING',
      challenger_role TEXT, challenger_market TEXT, challenger_frozen_matchday INTEGER,
      PRIMARY KEY(season,league,category)
    );
    CREATE TABLE IF NOT EXISTS adaptive_forward_trials (
      season TEXT NOT NULL, target_matchday INTEGER NOT NULL, league TEXT NOT NULL,
      role TEXT NOT NULL, market TEXT NOT NULL, trigger_position INTEGER NOT NULL,
      home TEXT NOT NULL, away TEXT NOT NULL,
      first_observed_epoch REAL NOT NULL, result INTEGER,
      PRIMARY KEY(season,target_matchday,league,role,market,trigger_position,home,away)
    );
    CREATE INDEX IF NOT EXISTS adaptive_forward_lookup
      ON adaptive_forward_trials(season,league,role,market,target_matchday);
    CREATE TABLE IF NOT EXISTS adaptive_selection_counts (
      season TEXT NOT NULL, matchday INTEGER NOT NULL, league TEXT NOT NULL,
      role TEXT NOT NULL, market TEXT NOT NULL, count INTEGER NOT NULL,
      PRIMARY KEY(season,matchday,league,role,market)
    );
    """)


def _rows(context):
    complete=context.get("strategy_rounds") or []
    target_index=context.get("strategy_target_index")
    if not isinstance(target_index,int) or target_index<1:
        return []
    season=str(context.get("season") or "")
    rows=[]
    for index,league_data in enumerate(complete[:target_index]):
        for league,fixtures in league_data.items():
            if league not in rotation.LEAGUE_NAMES:
                continue
            for f in fixtures:
                try:
                    home=int(f["ft_home"]);away=int(f["ft_away"])
                    if home<0 or away<0:continue
                    rows.append({
                      "season":season,"matchday":index+1,"league":league,
                      "position":int(f["position"]),
                      "home":str(f["home"]).strip().upper(),
                      "away":str(f["away"]).strip().upper(),
                      "ft_home":home,"ft_away":away,
                    })
                except (TypeError,ValueError,KeyError):
                    continue
    return rows


def _training(rows):
    """Latest full-season completed history only; never train on target MD."""
    groups=rotation._grouped_targets(rows,"total","all")
    per_league=defaultdict(list)
    for g in groups:per_league[g["league"]].append(g)
    eligible={}
    for league,events in per_league.items():
        candidate={}
        for role in ROLES:
            for market in LABELS:
                chosen=[ev for ev in events if ev.get(role) is not None]
                days={ev["day"] for ev in chosen}
                scores=rotation._candidate_results(chosen,role,market)
                if len(days)<MIN_TRAIN_MATCHDAYS or len(scores)<MIN_TRAIN_EVENTS:
                    continue
                wins=sum(scores);n=len(scores)
                if wins/n<.60:continue
                candidate[(role,market)]={"wins":wins,"n":n,"rate":wins/n,"days":len(days)}
        eligible[league]=candidate
    return eligible


def _settle(con,season,rows):
    scores={(r["matchday"],r["league"],r["home"].casefold(),r["away"].casefold()):r for r in rows}
    pending=con.execute("""SELECT target_matchday,league,role,market,trigger_position,home,away
       FROM adaptive_forward_trials WHERE season=? AND result IS NULL""",(season,)).fetchall()
    count=0
    for row in pending:
        fixture=scores.get((row["target_matchday"],row["league"],row["home"],row["away"]))
        if fixture is None:continue
        outcome=int(rotation._hit(fixture,row["market"]))
        con.execute("""UPDATE adaptive_forward_trials SET result=?
          WHERE season=? AND target_matchday=? AND league=? AND role=? AND market=?
            AND trigger_position=? AND home=? AND away=?""",
          (outcome,season,row["target_matchday"],row["league"],row["role"],row["market"],
           row["trigger_position"],row["home"],row["away"]))
        count+=1
    return count


def _forward(con,season,league,role,market,start=0):
    """Group prospective outcomes by trigger and source MD.

    The BOTH role succeeds only if both followed fixtures won their SAME
    market. One tied trigger counts once, never twice because of two teams.
    """
    rows=con.execute("""SELECT target_matchday,trigger_position,result FROM adaptive_forward_trials
       WHERE season=? AND league=? AND role=? AND market=? AND target_matchday>=?
       ORDER BY target_matchday,trigger_position""",
       (season,league,role,market,int(start))).fetchall()
    groups=defaultdict(list)
    for r in rows:groups[(r["target_matchday"],r["trigger_position"])].append(r["result"])
    settled=[(key,all(values)) for key,values in groups.items()
             if values and all(v is not None for v in values)]
    n=len(settled);wins=sum(result for _,result in settled)
    return {"wins":wins,"n":n,"rate":wins/n if n else None,
            "matchdays":len({md for (md,_),_ in settled})}


def _rank_training(training,category):
    choices=[(role,market,stats) for (role,market),stats in training.items()
             if market in MARKETS_BY_CATEGORY[category]]
    choices.sort(key=lambda row:(-row[2]["rate"],-row[2]["days"],
                                 -row[2]["n"],row[0],row[1]))
    return choices


def _promote_status(con,regime,season,league,category,md):
    role=regime["role"];market=regime["market"]
    baseline=_forward(con,season,league,role,market,regime["frozen_matchday"])
    status=str(regime["status"])
    enough=(baseline["n"]>=MIN_FORWARD_EVENTS and
            baseline["matchdays"]>=MIN_FORWARD_MATCHDAYS)
    if enough:
        if baseline["rate"]>=MIN_FORWARD_RATE:
            status="FORWARD_SUPPORTED"
        elif baseline["rate"]<.50:
            status="DECLINING"
        else:
            status="UNDER_OBSERVATION"
    # Keep the first frozen hypothesis fixed. Alternative discovery is separate;
    # a contender must earn NEW forward outcomes after its own freeze.
    challenger_role=regime["challenger_role"]
    challenger_market=regime["challenger_market"]
    challenger_start=regime["challenger_frozen_matchday"]
    if challenger_role and challenger_start:
        challenger=_forward(con,season,league,challenger_role,challenger_market,challenger_start)
        if (challenger["n"]>=MIN_CHALLENGER_EVENTS
                and challenger["matchdays"]>=MIN_CHALLENGER_MATCHDAYS):
            if (challenger["rate"] is not None
                    and challenger["rate"]>=MIN_FORWARD_RATE
                    and (baseline["rate"] is None
                         or challenger["rate"]>baseline["rate"])
                    and status=="DECLINING"):
                # Promote only after independent forward validation AFTER
                # challenger selection. The old regime's history is retained.
                con.execute("""UPDATE adaptive_regimes
                   SET role=?, market=?, frozen_matchday=?,status='NEW_VALIDATED_SHIFT',
                       challenger_role=NULL,challenger_market=NULL,
                       challenger_frozen_matchday=NULL
                   WHERE season=? AND league=? AND category=?""",
                   (challenger_role,challenger_market,challenger_start,
                    season,league,category))
                return {"status":"NEW_VALIDATED_SHIFT","role":challenger_role,
                        "market":challenger_market,"forward":challenger}
            # Candidate did not confirm; keep the established hypothesis.
            con.execute("""UPDATE adaptive_regimes SET challenger_role=NULL,
              challenger_market=NULL,challenger_frozen_matchday=NULL
              WHERE season=? AND league=? AND category=?""",(season,league,category))
    if status=="DECLINING" and not challenger_role:
        contenders=[]
        for candidate_role in ROLES:
            for candidate_market in LABELS:
                if (candidate_role,candidate_market)==(role,market):continue
                scores=_forward(con,season,league,candidate_role,candidate_market)
                if (scores["n"]>=MIN_FORWARD_EVENTS and
                    scores["matchdays"]>=MIN_FORWARD_MATCHDAYS and
                    scores["rate"] is not None and scores["rate"]>=MIN_FORWARD_RATE and
                    (baseline["rate"] is None or scores["rate"]>baseline["rate"])):
                    contenders.append((scores["rate"],scores["n"],candidate_role,candidate_market))
        if contenders:
            contenders.sort(key=lambda x:(-x[0],-x[1],x[2],x[3]))
            _,_,next_role,next_market=contenders[0]
            con.execute("""UPDATE adaptive_regimes SET challenger_role=?,
                challenger_market=?,challenger_frozen_matchday=?
                WHERE season=? AND league=? AND category=?""",
                (next_role,next_market,int(md),season,league,category))
    con.execute("""UPDATE adaptive_regimes SET status=? WHERE season=? AND league=? AND category=?""",
                (status,season,league,category))
    return {"status":status,"role":role,"market":market,"forward":baseline}


def _price_quotes(context):
    try:
        from .pattern_live_quotes import quotes_for_round
        raw=get_cached_round(str(context["next_round_id"]),max_age_seconds=30)
        if raw is None:return {}
        return quotes_for_round(raw)
    except Exception:
        return {}


def _make_public_candidate(item,league,role,market,history,forward,status,warning):
    rate=forward.get("rate") if status in ("FORWARD_SUPPORTED","NEW_VALIDATED_SHIFT") else None
    return {
      "league":league,"target_position":item["position"],
      "target_home":item["home"],"target_away":item["away"],
      "expected":LABELS[market],"target_market":LABELS[market],
      "supports":[{
        "strategy_family":"Pattern Test · Prospective",
        "strategy_id":"adaptive_"+role+"_"+market,
        "historical_win_rate":rate,
        "wins":forward["wins"],"tests":forward["n"],
        "research_status":"forward-validated" if rate is not None else "watch",
      }],
      "top_historical_win_rate":rate,
      "top_wins":forward["wins"],"top_tests":forward["n"],
      "support_count":1,
      "confidence":None,
      "adaptive_status":status,
      "adaptive_forward_wins":forward["wins"],
      "adaptive_forward_tests":forward["n"],
      "adaptive_forward_matchdays":forward["matchdays"],
      "adaptive_season_training":{"wins":history.get("wins",0),"n":history.get("n",0)},
      "adaptive_warning":warning,
      "research_status":"adaptive-forward",
      "time_status":"UNVERIFIED",
      "time_alignment_note":"Current source matchday window, not an individual kickoff or guaranteed timing rule.",
    }


def advance(context, original):
    """Return filtered predictions and monitoring summary from one shared scan.

    A regime does NOT replace a production market until its frozen rule
    validates on subsequent independently observed completed matchdays.
    """
    season=str(context.get("season") or "")
    next_md=int(context.get("next_matchday") or 0)
    target=context.get("next_target") or {}
    if not season or next_md<=1 or not target:
        return list(original),{"status":"INSUFFICIENT_SOURCE"}
    close=context.get("next_round_close_utc")
    try:
        if datetime.fromisoformat(str(close).replace("Z","+00:00")).timestamp()<=time():
            return list(original),{"status":"TARGET_CLOSED"}
    except (ValueError,TypeError):
        return list(original),{"status":"NO_VERIFIED_TARGET_TIME"}
    rows=_rows(context)
    if not rows or max(r["matchday"] for r in rows)!=next_md-1:
        return list(original),{"status":"INCOMPLETE_CURRENT_SOURCE"}
    history=_training(rows)
    source=defaultdict(list)
    for r in rows:
        if r["matchday"]==next_md-1:source[r["league"]].append(r)
    con=connect()
    activated=[]
    summaries=[]
    count_surges={}
    try:
        _schema(con)
        # Cleanup applies ONLY to these transient research tables, never
        # user accounts, subscriptions, settled history or saved picks.
        for table in ("adaptive_regimes","adaptive_forward_trials","adaptive_selection_counts"):
            con.execute("DELETE FROM "+table+" WHERE season<>?",(season,))
        _settle(con,season,rows)
        picks_by_role={}
        for league in rotation.LEAGUE_NAMES:
            if not source.get(league) or not target.get(league):
                continue
            for role in ROLES:
                for market in LABELS:
                    picks=hunt.next_round_watchlist(
                        source[league],target[league],role,market,
                        trigger="total",ties="all")
                    picks_by_role[(league,role,market)]=picks
                    for p in picks:
                        con.execute("""INSERT OR IGNORE INTO adaptive_forward_trials
                         (season,target_matchday,league,role,market,trigger_position,
                          home,away,first_observed_epoch,result)
                         VALUES(?,?,?,?,?,?,?,?,?,NULL)""",
                         (season,next_md,league,role,market,int(p["trigger_position"]),
                          p["home"].casefold(),p["away"].casefold(),time()))
                    total=len({(p["home"].casefold(),p["away"].casefold()) for p in picks})
                    old=con.execute("""SELECT count FROM adaptive_selection_counts
                      WHERE season=? AND league=? AND role=? AND market=? AND matchday<?""",
                      (season,league,role,market,next_md)).fetchall()
                    if len(old)>=3 and total>=2 and total>max(x["count"] for x in old):
                        count_surges[(league,role,market)]={
                          "status":"RED_FOLDER","reason":"SELECTION_COUNT_SURGE",
                          "current_count":total,
                          "previous_max":max(x["count"] for x in old),
                          "observed_matchdays":len(old)}
                    con.execute("""INSERT OR IGNORE INTO adaptive_selection_counts
                      (season,matchday,league,role,market,count) VALUES(?,?,?,?,?,?)""",
                      (season,next_md,league,role,market,total))
            for category in MARKETS_BY_CATEGORY:
                frozen=con.execute("""SELECT * FROM adaptive_regimes
                  WHERE season=? AND league=? AND category=?""",
                  (season,league,category)).fetchone()
                if frozen is None:
                    ranked=_rank_training(history.get(league,{}),category)
                    if ranked:
                        role,market,_=ranked[0]
                        con.execute("""INSERT INTO adaptive_regimes
                            (season,league,category,role,market,frozen_matchday)
                            VALUES(?,?,?,?,?,?)""",
                            (season,league,category,role,market,next_md))
                        frozen=con.execute("""SELECT * FROM adaptive_regimes
                          WHERE season=? AND league=? AND category=?""",
                          (season,league,category)).fetchone()
                if frozen is None:
                    summaries.append({"league":league,"category":category,"status":"LEARNING"})
                    continue
                evaluation=_promote_status(con,frozen,season,league,category,next_md)
                status=evaluation["status"]
                role=evaluation["role"];market=evaluation["market"]
                forward=evaluation["forward"]
                summaries.append({"league":league,"category":category,"market":market,
                  "status":status,"forward_wins":forward["wins"],
                  "forward_tests":forward["n"],"forward_matchdays":forward["matchdays"]})
                # Only a frozen, prospectively confirmed hypothesis may replace
                # the legacy market in the shared production prediction output.
                if status not in ("FORWARD_SUPPORTED","NEW_VALIDATED_SHIFT"):
                    continue
                matches=picks_by_role.get((league,role,market)) or []
                for item in matches:
                    warn=count_surges.get((league,role,market))
                    activated.append((league,category,role,market,item,
                                     history.get(league,{}).get((role,market),{}),
                                     forward,status,warn))
        con.commit()
    finally:
        con.close()

    # Quote monitoring is intentionally based on raw cached, fresh market
    # prices from THIS round. Never perform a second betPawa fetch.
    quoted=_price_quotes(context)
    # Store *all* eligible role/market quote observations, not just previously
    # promoted rules. This gives later shift candidates a genuine season-local
    # baseline accumulated BEFORE they are considered for promotion.
    odds_report={"current_season":season,"next_matchday":next_md,"leagues":[]}
    price_rows={}
    for (league,role,market),items in picks_by_role.items():
        league_report={"league":league,"prediction":[]}
        for item in items:
            price=quoted.get((league,item["home"].casefold(),item["away"].casefold()),{}).get(market)
            row={"role":role,"home":item["home"],"away":item["away"],
                 "markets":[{"market":market,"decimal_odds":price,
                             "quote_status":"live" if price is not None else "unavailable"}]}
            league_report["prediction"].append(row)
            price_rows[(league,role,market,item["home"],item["away"])]=row["markets"][0]
        odds_report["leagues"].append(league_report)
    try:
        from .pattern_odds_monitor import annotate_report
        annotate_report(odds_report,"total","all")
    except Exception:
        pass
    promoted={(league,category) for league,category,*_ in activated}
    # No global erasure: one validated league/category replaces ONLY its own
    # legacy candidates. All other markets and all original 1X2/DC survive.
    def category_of(label):
        s=str(label or "").upper()
        if s.startswith("OVER"):return "overs"
        if s.startswith("UNDER"):return "unders"
        if "BTTS" in s:return "btts"
        return None
    # Also show evidence-based Red Folder warnings on legacy fixtures while
    # their new Pattern Test replacements are still prospectively learning.
    # Warnings never remove these selections or assert bookmaker intent.
    observed_warnings=defaultdict(list)
    for (league,role,market,home,away),q in price_rows.items():
        if q.get("odds_monitor",{}).get("status")=="RED_FOLDER":
            observed_warnings[(league,home.casefold(),away.casefold(),LABELS[market])].append({
                "status":"RED_FOLDER","reason":"UNUSUAL_ODDS_INCREASE",
                "quoted_odds":q["odds_monitor"].get("quoted_odds"),
                "observed_max":q["odds_monitor"].get("observed_max")})
        surge=count_surges.get((league,role,market))
        if surge and any(item["home"]==home and item["away"]==away
                         for item in picks_by_role.get((league,role,market),[])):
            observed_warnings[(league,home.casefold(),away.casefold(),LABELS[market])].append(surge)
    retained=[]
    for p in original:
        if (p.get("league"),category_of(p.get("expected"))) in promoted:
            continue
        key=(p.get("league"),str(p.get("target_home","")).casefold(),
             str(p.get("target_away","")).casefold(),
             str(p.get("expected","")).strip())
        warnings=observed_warnings.get(key,[])
        if warnings:
            copied=dict(p)
            copied["adaptive_warning"]=list({w["reason"]:w for w in warnings}.values())
            retained.append(copied)
        else:retained.append(p)
    for league,category,role,market,item,training,forward,status,warning in activated:
        quote=price_rows.get((league,role,market,item["home"],item["away"]),{})
        odd_notice=quote.get("odds_monitor") or {}
        warnings=[]
        if warning:warnings.append(warning)
        if odd_notice.get("status")=="RED_FOLDER":
            warnings.append({"status":"RED_FOLDER","reason":"UNUSUAL_ODDS_INCREASE",
              "quoted_odds":odd_notice.get("quoted_odds"),
              "observed_max":odd_notice.get("observed_max"),
              "observed_matchdays":odd_notice.get("matchdays")})
        # Warn clearly; no selection is hidden or turned into a certain loss.
        retained.append(_make_public_candidate(item,league,role,market,
                                                training,forward,status,warnings))
    # Cross-category shifts (e.g. Under 3.5 -> Over 3.5 or BTTS YES)
    # can overlap an independently validated Over/BTTS strategy. Never show
    # duplicate fixture/market cards or count the same selection twice.
    unique={}
    for p in retained:
        key=(p.get("league"),p.get("target_home"),p.get("target_away"),
             p.get("expected"))
        previous=unique.get(key)
        if previous is None or (
            p.get("research_status")=="adaptive-forward"
            and previous.get("research_status")!="adaptive-forward"):
            unique[key]=p
    return list(unique.values()),{
      "status":"MONITORING",
      "season":season,"matchday":next_md,
      "forward_selections_written":sum(
        len(p) for p in picks_by_role.values()),
      "activated_market_groups":len(promoted),
      "red_folder_selection_surges":len(count_surges),
      "regimes":summaries,
    }
