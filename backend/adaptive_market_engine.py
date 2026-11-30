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
    CREATE TABLE IF NOT EXISTS adaptive_admin_candidates (
      season TEXT NOT NULL, league TEXT NOT NULL, role TEXT NOT NULL,
      market TEXT NOT NULL, frozen_matchday INTEGER NOT NULL,
      PRIMARY KEY(season,league,role,market)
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


def _admin_equivalent_report(context, rows):
    """Run the very SAME admin Pattern Test selector on already-cached history.

    The live collector already fetched the current and upcoming fixture lists.
    Reuse those exact lists and the existing settled SQLite archive; never
    invoke a second provider request or a separate expensive browser. A
    current/round-matched admin report can be used directly.
    """
    season=str(context["season"])
    target_md=int(context["next_matchday"])
    round_id=str(context.get("next_round_id") or "")
    job=hunt.job_status()
    report=job.get("report") if job.get("status")=="complete" and (
        job.get("trigger")=="total" and job.get("ties")=="all"
        and job.get("league")=="all") else None
    if (isinstance(report,dict) and
        str(report.get("current_season"))==season and
        report.get("next_matchday")==target_md and
        str(report.get("next_round_id"))==round_id):
        return report,"ADMIN_CURRENT_ROUND"

    # Only settled rows: capped to avoid unbounded full-history rescans.
    # Current-season context is authoritative, not a previous round cache.
    cached=rotation.cached_settled_fixtures(limit_rounds=360)
    past=[r for r in cached if str(r.get("season"))!=season
          and r.get("league") in rotation.LEAGUE_NAMES]
    if not past:
        return None,"NO_COMPLETE_HISTORICAL_ARCHIVE"

    # Do not treat isolated or partially collected seasons as verified evidence.
    # Unlike admin's catalog, the collector has no full past-season schedule in
    # this context. Count a season only if its league has >=20 continuous
    # settled matchdays, each with at least one scored match.
    grouped=defaultdict(set)
    for r in past:
        grouped[(str(r["season"]),r["league"])].add(int(r["matchday"]))
    eligible=defaultdict(set)
    for (sid,league),days in grouped.items():
        if len(days)>=20 and set(range(1,max(days)+1))==days:
            eligible[league].add(sid)
    past=[r for r in past if str(r["season"]) in eligible.get(r["league"],set())]
    if not past:
        return None,"HISTORICAL_ARCHIVE_INCOMPLETE"

    target=context.get("next_target") or {}
    expected=(context.get("strategy_rounds") or [])
    source_round=expected[int(context["strategy_target_index"])-1] if (
        isinstance(context.get("strategy_target_index"),int)
        and 0<int(context["strategy_target_index"])<=len(expected)) else {}
    expected_counts={lg:len(fx) for lg,fx in source_round.items()}
    return hunt.season_report(
        past+rows,current_season=season,next_fixtures=target,
        league="all",trigger="total",ties="all",
        expected_latest_matchday=target_md-1,
        eligible_past_seasons_by_league=eligible,
        source_expected_fixture_counts=expected_counts,
        trusted_cache=True,
    ),"CACHED_ADMIN_EQUIVALENT"


def _admin_market_candidates(report):
    """Translate vetted admin report picks, with matching role/market IDs."""
    result=[]
    for group in report.get("leagues",[]):
        league=group["league"]
        for item in group.get("prediction",[]):
            for market_row in item.get("markets",[]):
                market=market_row["market"]
                if market not in LABELS:
                    continue
                result.append((league,item["role"],market,{
                    "position":int(item["position"]),
                    "home":item["home"],"away":item["away"],
                    "trigger_position":None,
                    "trigger_fixture":item.get("trigger_fixture"),
                },{
                    "wins":int(market_row["current_wins"]),
                    "n":int(market_row["current_n"]),
                    "past_wins":int(market_row["past_wins"]),
                    "past_n":int(market_row["past_n"]),
                }))
    return result


def _price_quotes(context):
    try:
        from .pattern_live_quotes import quotes_for_round
        # A verified virtual round runs about five minutes. The collector's
        # admin-equivalent history analysis can take >30s, so a 30s cache
        # cutoff discarded genuine same-round quotes before they reached UI.
        # Never reuse another round, an expired source, or infer a market price.
        raw=get_cached_round(str(context["next_round_id"]),max_age_seconds=240)
        if raw is None:return {}
        return quotes_for_round(raw)
    except Exception:
        return {}


def _make_public_candidate(item,league,role,market,history,forward,status,warning,quote=None):
    rate=forward.get("rate") if status in ("FORWARD_SUPPORTED","NEW_VALIDATED_SHIFT") else None
    recorded_wins=history.get("wins")
    recorded_tests=history.get("n")
    season_rate=None
    if (isinstance(recorded_wins,int) and isinstance(recorded_tests,int)
            and recorded_tests>0 and 0<=recorded_wins<=recorded_tests):
        season_rate=round(100.0*recorded_wins/recorded_tests,1)
    # Only carry a genuine, non-suspended quote from the source round.
    # No previous matchday prices or inferred odds.
    recorded_price=None
    try:
        from math import isfinite
        observed=float(quote) if quote is not None else None
        if observed is not None and isfinite(observed) and observed>1:
            recorded_price=round(observed,2)
    except (TypeError,ValueError,OverflowError):
        pass
    return {
      "league":league,"target_position":item["position"],
      "target_home":item["home"],"target_away":item["away"],
      "expected":LABELS[market],"target_market":LABELS[market],
      "supports":[{
        "strategy_family":"Pattern Test · Prospective",
        "strategy_id":"adaptive_"+role+"_"+market,
        "historical_win_rate":rate,
        "wins":forward["wins"],"tests":forward["n"],
        "research_status":"forward-validated" if rate is not None else "observation-only",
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
      "current_season_win_rate_pct":season_rate,
      "decimal_odds":recorded_price,
      "quote_status":"recorded_current_round" if recorded_price is not None else "unavailable",
      "adaptive_warning":warning,
      "research_status":"adaptive-forward",
      "prediction_status":"FORWARD_OBSERVED" if rate is not None else "OBSERVATION_ONLY",
      "time_status":"UNVERIFIED",
      "time_alignment_note":"Current source matchday window, not an individual kickoff or guaranteed timing rule.",
    }


def _market_family(label):
    """Only research-targeted categories are replaced. 1X2/DC stay unchanged."""
    label=str(label or "").upper().strip()
    if label.startswith("OVER "):return "overs"
    if label.startswith("UNDER "):return "unders"
    if label.startswith("BTTS "):return "btts"
    return None


def _preserve_nonresearch_markets(predictions):
    # Old Pattern 1 and Pattern 2 selections may remain in historical tables,
    # but must never be served as current Overs, Unders or BTTS signals.
    return [p for p in predictions if _market_family(p.get("expected")) is None]


def advance(context, original):
    """Serve Pattern Test, and only Pattern Test, in Overs/Unders/BTTS.

    Observation candidates stay clearly labelled as unvalidated research;
    confirmation requires NEW settled matchdays. Never silently fall back
    to the frozen legacy markets or mislabel training rates as confidence.
    """
    original=_preserve_nonresearch_markets(original)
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
    # Identical historical-season rule selection to Admin Pattern Test. A
    # current-season-only learner cannot supply the same MD6 selections.
    try:
        admin_report,admin_source=_admin_equivalent_report(context,rows)
    except (ValueError,TypeError,KeyError,OverflowError) as exc:
        admin_report,admin_source=None,"ADMIN_REPORT_ERROR_"+type(exc).__name__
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
        for table in ("adaptive_regimes","adaptive_forward_trials","adaptive_selection_counts","adaptive_admin_candidates"):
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
                # Even while learning, show the qualifying source fixtures,
                # explicitly as OBSERVATION, without a purported confidence.
                # This meets the agreed exclusive Pattern Test market source
                # while preserving the separate forward promotion gate.
                matches=picks_by_role.get((league,role,market)) or []
                for item in matches:
                    warn=count_surges.get((league,role,market))
                    activated.append((league,category,role,market,item,
                                     history.get(league,{}).get((role,market),{}),
                                     forward,status,warn))
        # Admin and client markets must emit the same eligible market rows,
        # not a different/current-season-only subset. Reuse the already
        # observed trial ledger for forward validation; freeze the chosen
        # historical-admin candidate BEFORE counting later outcomes.
        if admin_report is not None:
            selected=[]
            seen=set()
            for league,role,market,item,training in _admin_market_candidates(admin_report):
                expected=picks_by_role.get((league,role,market),())
                if not any(p["home"]==item["home"] and p["away"]==item["away"]
                           and p["position"]==item["position"] for p in expected):
                    continue
                key=(league,role,market,item["home"],item["away"])
                if key in seen:continue
                seen.add(key)
                con.execute("""INSERT OR IGNORE INTO adaptive_admin_candidates
                  (season,league,role,market,frozen_matchday)
                  VALUES(?,?,?,?,?)""",(season,league,role,market,next_md))
                frozen=con.execute("""SELECT frozen_matchday FROM adaptive_admin_candidates
                  WHERE season=? AND league=? AND role=? AND market=?""",
                  (season,league,role,market)).fetchone()
                forward=_forward(con,season,league,role,market,
                                 frozen["frozen_matchday"])
                supported=(forward["n"]>=MIN_FORWARD_EVENTS and
                           forward["matchdays"]>=MIN_FORWARD_MATCHDAYS and
                           forward["rate"] is not None and forward["rate"]>=MIN_FORWARD_RATE)
                status="FORWARD_SUPPORTED" if supported else "OBSERVING"
                selected.append((league,_market_family(LABELS[market]),role,market,
                                 item,training,forward,status,
                                 count_surges.get((league,role,market))))
            activated=selected
            summaries=[{"league":lg,"category":_market_family(LABELS[market]),
                        "market":market,"status":next(
                         (value[7] for value in selected
                          if value[0]==lg and value[3]==market and value[2]==role),
                         "OBSERVING")}
                       for lg,role,market,_,_ in _admin_market_candidates(admin_report)]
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
    # Follow each previously flagged exact league / trigger-role / market
    # across subsequent settled matchdays. The risk monitor runs only inside
    # this shared background job, never on a user's Check or Combo click.
    lifecycle={}
    verified_alternatives=[]
    try:
        from . import pattern_risk_lifecycle as risk
        risk_con=connect()
        try:
            risk.ensure_schema(risk_con)
            # Season cleanup affects only the temporary risk-monitor tables.
            for table in ("pattern_risk_events","pattern_risk_lifecycle"):
                risk_con.execute("DELETE FROM "+table+" WHERE season<>?",(season,))
            all_keys=set()
            detected={}
            for (league,role,market,home,away),quote in price_rows.items():
                notice=quote.get("odds_monitor") or {}
                if notice.get("status")=="RED_FOLDER":
                    k=(league,role,market)
                    all_keys.add(k)
                    detected.setdefault(k,[]).append({
                        "status":"RED_FOLDER","reason":"UNUSUAL_ODDS_INCREASE",
                        "quoted_odds":notice.get("quoted_odds"),
                        "observed_max":notice.get("observed_max")})
            for k,alert in count_surges.items():
                all_keys.add(k)
                detected.setdefault(k,[]).append(alert)
            for league,_,role,market,*_ in activated:
                all_keys.add((league,role,market))
            for record in risk_con.execute("""SELECT league,role,market
                    FROM pattern_risk_lifecycle WHERE season=?""",(season,)):
                all_keys.add((record["league"],record["role"],record["market"]))
            for league,role,market in sorted(all_keys):
                result=risk.observe(risk_con,season,next_md,league,role,market,
                                    detected.get((league,role,market),[]))
                if result is not None:
                    lifecycle[(league,role,market)]=result
            # A confirmed alternative must match a genuine forthcoming
            # fixture, frozen rule and market; never invent a new match.
            for regime in risk.verified_shifts(risk_con,season):
                role=regime["challenger_role"];market=regime["challenger_market"]
                league=regime["league"]
                if not role or not market:continue
                verified_forward=_forward(risk_con,season,league,role,market,
                         int(regime["challenger_frozen_md"])+1)
                for candidate in picks_by_role.get((league,role,market),()):
                    verified_alternatives.append((
                      league,_market_family(LABELS[market]),role,market,candidate,
                      history.get(league,{}).get((role,market),{}),
                      verified_forward,"NEW_VALIDATED_SHIFT",None
                    ))
            risk_con.commit()
        finally:
            risk_con.close()
    except Exception as exc:
        # Risk research must not prevent the shared collector from serving
        # real selections. No fabricated green/recovery state on failure.
        print("[BPV-RISK] monitor unavailable:",type(exc).__name__,flush=True)

    # Independently confirmed alternatives join the existing next-round
    # candidates without hiding or replacing the previously followed market.
    activated.extend(verified_alternatives)
    # Legacy Overs/Unders/BTTS are excluded even if source data is delayed,
    # the season is still being learned, or no forward rule qualifies.
    # Experimental 1X2/DC and other unaffected categories remain.
    retained=list(original)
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
        risk_state=lifecycle.get((league,role,market))
        # Current red is specific to the triggered fixture/market; following
        # rounds show moderate / shift / verified state for that market only.
        if risk_state and risk_state.get("status") not in ("HIGH_ALERT",):
            warnings.append(risk_state)
        if status=="NEW_VALIDATED_SHIFT" and not any(
                w.get("status")=="NEW_PATTERN_VERIFIED" for w in warnings):
            warnings.append({
                "status":"NEW_PATTERN_VERIFIED",
                "reason":"VALIDATED_ALTERNATIVE",
                "replacement_market":LABELS[market],
                "conclusion":"Confirmed from subsequent forward observations; not a guarantee."})
        # Warn clearly; no selection is hidden or turned into a certain loss.
        retained.append(_make_public_candidate(item,league,role,market,
                                                training,forward,status,warnings,
                                                quote=quote.get("decimal_odds") if
                                                quote.get("quote_status")=="live" else None))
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
      "pattern_test_market_groups":len({(lg,cat) for lg,cat,*_ in activated}),
      "forward_supported_groups":len({(lg,cat) for lg,cat,_,_,_,_,_,status,_ in activated
                                       if status in ("FORWARD_SUPPORTED","NEW_VALIDATED_SHIFT")}),
      "red_folder_selection_surges":len(count_surges),
      "risk_states_active":sum(1 for state in lifecycle.values()
             if state.get("status") in ("MODERATE_RISK","POSSIBLE_SHIFT","NEW_PATTERN_VERIFIED")),
      "verified_alternative_candidates":len(verified_alternatives),
      "pattern_test_selection_source":admin_source,
      "admin_candidate_count":len(activated) if admin_report is not None else 0,
      "regimes":summaries,
    }
