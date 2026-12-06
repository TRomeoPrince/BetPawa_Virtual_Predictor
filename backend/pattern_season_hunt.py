"""Season-by-season pattern research, history collection and next-round watchlist.

Admin-only: never places bets or publishes client picks. A research selection is
only shown when the current season's source and destination fixtures are confirmed.
"""
from collections import defaultdict
from threading import Lock, Thread
from time import time
from uuid import uuid4

from . import pattern_rotation as rotation
from . import prediction_heartbeat as heartbeat

ROLES = ("winner", "loser", "both", "position_match")
MARKETS = rotation.HUNT_MARKETS
MIN_MARKET_PAST_RATE = .50  # Absolute exclusion: sub-50% historical markets
MIN_MARKET_CURRENT_RATE = .50  # Avoid currently weak alternative markets
MIN_STRONG_SUPPORT_RATE = .60  # Stronger in past OR current, never odds alone
LABELS = {
    "winner": "Follow winner", "loser": "Follow loser",
    "both": "Follow both teams", "position_match": "Follow matching fixture position",
}
MARKET_LABELS = {
    "over25": "Over 2.5", "over35": "Over 3.5",
    "under25": "Under 2.5", "under35": "Under 3.5",
    "btts_yes": "BTTS Yes", "btts_no": "BTTS No",
}


def selected_leagues(league):
    """Resolve legacy single/all and comma-separated league selections.

    Only exact known leagues are accepted; duplicates are removed and
    display order always follows betPawa's canonical order.
    """
    if not isinstance(league, str):
        raise ValueError("Invalid league selection")
    if league == "all":
        return tuple(rotation.LEAGUE_NAMES)
    requested = [part.strip() for part in league.split(",")]
    if not requested or any(not part or part not in rotation.LEAGUE_NAMES for part in requested):
        raise ValueError("Invalid league selection")
    return tuple(lg for lg in rotation.LEAGUE_NAMES if lg in set(requested))


def canonical_league_selection(league):
    selected = selected_leagues(league)
    return "all" if len(selected) == len(rotation.LEAGUE_NAMES) else ",".join(selected)


def _successes(groups, role, market):
    return rotation._candidate_results(groups, role, market)


def _source_groups(rows, trigger, ties):
    """Group a full season's trigger opportunities; never span seasons."""
    return rotation._grouped_targets(rows, trigger, ties)


def season_report(fixtures, current_season, next_fixtures=None, league="all",
                  trigger="total", ties="all", min_tests=12, threshold=.60,
                  last_n=23, covered_seasons=None, expected_latest_matchday=None,
                  eligible_past_seasons_by_league=None, source_expected_fixture_counts=None,
                  next_quotes=None, trusted_cache=False):
    """Select candidate using completed historical seasons; evaluate current separately.

    'Season succeeded' means its eligible followed fixtures reached the
    required hit percentage, not that one isolated match won. Every denominator
    is shown. Current-season stats do not affect candidate selection.
    """
    leagues = selected_leagues(league)
    # The 50k cap applies to user-supplied analysis requests. Internal cached
    # settled rounds can exceed it without being invalid. Do not bypass the
    # cap for untrusted input; filter relevant leagues before normalizing.
    relevant=[r for r in fixtures if r.get("league") in leagues]
    rows = rotation._normalize(relevant,max_fixtures=250000 if trusted_cache else 50000)
    if trigger not in ("total", "winner") or ties not in ("all", "first"):
        raise ValueError("Unknown trigger or ties setting")
    if not (5 <= min_tests <= 1000 and .5 <= threshold <= 1 and 1 <= last_n <= 100):
        raise ValueError("Invalid testing thresholds")
    next_fixtures = next_fixtures or {}
    next_quotes = next_quotes or {}
    groups = _source_groups(rows, trigger, ties)
    by_league = defaultdict(list)
    for g in groups:
        by_league[g["league"]].append(g)
    results = []
    for lg in leagues:
        past = [g for g in by_league[lg] if g["season"] != str(current_season)
                and (eligible_past_seasons_by_league is None
                     or g["season"] in eligible_past_seasons_by_league.get(lg, set()))]
        current = sorted((g for g in by_league[lg] if g["season"] == str(current_season)),
                         key=lambda x: (x["day"], x["position"]))
        season_ids = sorted({g["season"] for g in past}, key=lambda x: (int(x) if x.isdigit() else x))
        past_by_season = {sid: [g for g in past if g["season"] == sid] for sid in season_ids}
        possibilities = []
        for role in ROLES:
            for market in MARKETS:
                per_season = []
                for sid, source in past_by_season.items():
                    attempts = _successes(source, role, market)
                    if len(attempts) < min_tests:
                        continue
                    wins = sum(attempts)
                    per_season.append({"season": sid, "wins": wins, "n": len(attempts),
                                       "rate": round(wins / len(attempts), 4),
                                       "successful": wins / len(attempts) >= threshold})
                if not per_season:
                    continue
                succeeded = sum(x["successful"] for x in per_season)
                past_wins = sum(x["wins"] for x in per_season)
                past_n = sum(x["n"] for x in per_season)
                # Do not use current-season results for candidate ranking.
                possibilities.append({"role": role, "market": market, "past_seasons": per_season,
                                      "seasons_passed": succeeded, "seasons_tested": len(per_season),
                                      "season_consistency": round(succeeded / len(per_season), 4),
                                      "past_wins": past_wins, "past_n": past_n,
                                      "past_rate": round(past_wins / past_n, 4)})
        possibilities.sort(key=lambda p: (-p["season_consistency"], -p["seasons_tested"],
                                          -p["past_rate"], -p["past_n"], p["role"], p["market"]))
        # A useful 'None' is better than selecting from a pile of weak variants.
        best = next((p for p in possibilities if p["season_consistency"] >= .60
                     and p["past_rate"] >= threshold), None)
        latest = max((r["matchday"] for r in rows if r["league"] == lg
                      and r["season"] == str(current_season)), default=None)
        record = {"league": lg, "status": "candidate" if best else "none",
                  "summary": LABELS[best["role"]] + " → " + MARKET_LABELS[best["market"]] if best else "None — historical evidence is insufficient",
                  "current_season": str(current_season), "latest_settled_matchday": latest,
                  "available_historical_seasons": len(season_ids),
                  "actual_last_completed_matchday": expected_latest_matchday,
                  "qualified_variations": len(possibilities),
                  "top_alternatives": possibilities[:5],
                  "prediction": [], "current": None,
                  "best": best}
        if best:
            # Prediction Heartbeat: this exact strategy's five newest settled
            # outcomes, from the same trigger groups as every statistic above.
            # Each league/role/market is evaluated independently.
            record["heartbeat"] = heartbeat.from_groups(
                by_league[lg], best["role"], best["market"], admin=True)
            # Retain source matchday and followed fixture for an audit trail.
            history = []
            for group in current:
                outcome = _successes([group], best["role"], best["market"])
                if not outcome:
                    continue
                targets = group[best["role"]]
                targets = targets if best["role"] == "both" else (targets,)
                history.append({
                    "source_matchday": group["day"], "target_matchday": group["day"] + 1,
                    "trigger_fixture": group["trigger"], "trigger_score": group["score"],
                    "followed_fixtures": [r["home"] + " vs " + r["away"] for r in targets],
                    "selection": MARKET_LABELS[best["market"]], "success": bool(outcome[0]),
                })
            recent = history[-last_n:]
            # A matchday may have tied highest-scoring triggers. Count each
            # source matchday ONCE when deciding whether current-season evidence
            # is sufficient, to avoid three ties masquerading as three rounds.
            day_records = {}
            for item in history:
                day_records.setdefault(item["source_matchday"], []).append(item)
            distinct_days = sorted(day_records)
            windows = []
            for n_days in (3, 5, 10, 23):
                selected_days = distinct_days[-n_days:]
                outcomes = [item for day in selected_days for item in day_records[day]]
                windows.append({"requested_matchdays": n_days,
                                "actual_matchdays": len(selected_days),
                                "wins": sum(item["success"] for item in outcomes),
                                "n": len(outcomes),
                                "rate": round(sum(item["success"] for item in outcomes)/len(outcomes), 4)
                                        if outcomes else None})
            enough_current = len(distinct_days) >= 3
            record["current"] = {
                "wins": sum(item["success"] for item in history), "n": len(history),
                "rate": round(sum(item["success"] for item in history)/len(history), 4) if history else None,
                "recent_wins": sum(item["success"] for item in recent), "recent_n": len(recent),
                "recent_rate": round(sum(item["success"] for item in recent)/len(recent), 4) if recent else None,
                "recent_events": recent, "recent_windows": windows,
                "distinct_matchdays_tested": len(distinct_days),
                "minimum_matchdays_required": 3, "current_evidence_sufficient": enough_current,
                "recent_window": last_n,
                "note": "Current validation requires at least 3 distinct source matchdays. Tied triggers do not count as multiple matchdays.",
            }
            if (enough_current and latest is not None and latest == expected_latest_matchday and next_fixtures.get(lg)
                    and source_expected_fixture_counts is not None
                    and sum(1 for r in rows if r["league"] == lg and r["season"] == str(current_season)
                            and r["matchday"] == latest) == source_expected_fixture_counts.get(lg, 0)
                    and source_expected_fixture_counts.get(lg, 0) > 0):
                source = [r for r in rows if r["league"] == lg and r["season"] == str(current_season)
                          and r["matchday"] == latest]
                if source:
                    # Multiple market inversions on the SAME triggered fixture:
                    # the most historically consistent choice is marked as
                    # primary, while other markets remain visible for comparison.
                    # Current-season outcomes are descriptive, not used to select
                    # the historic primary rule.
                    market_picks = {}
                    for candidate_market in MARKETS:
                        past_values = _successes(past, best["role"], candidate_market)
                        current_values = _successes(current, best["role"], candidate_market)
                        if len(past_values) < min_tests or not current_values:
                            continue
                        past_rate = sum(past_values) / len(past_values)
                        current_rate = sum(current_values) / len(current_values)
                        # Best-picks list, not an exhaustive catalog of
                        # outcomes: reject every historically sub-50% market.
                        # Also require at least half of current test results.
                        if (past_rate < MIN_MARKET_PAST_RATE
                                or current_rate < MIN_MARKET_CURRENT_RATE
                                or max(past_rate, current_rate) < MIN_STRONG_SUPPORT_RATE):
                            continue
                        prior = next_round_watchlist(
                            source, next_fixtures[lg], best["role"],
                            candidate_market, trigger, ties,
                        )
                        # Prediction Heartbeat for THIS prediction only: the same
                        # role and market that produced its Past/Now figures,
                        # read from settled history. Never filters a market.
                        market_beat = heartbeat.from_groups(
                            by_league[lg], best["role"], candidate_market, admin=True)
                        for pick in prior:
                            fixture_key = (pick["home"].casefold(), pick["away"].casefold(), pick["position"])
                            if fixture_key not in market_picks:
                                market_picks[fixture_key] = {
                                    "fixture": pick["fixture"],
                                    "home": pick["home"], "away": pick["away"],
                                    "position": pick["position"],
                                    "role": best["role"],
                                    "trigger_fixture": pick["trigger_fixture"],
                                    "trigger_score": pick["trigger_score"],
                                    "markets": [],
                                }
                            quoted = next_quotes.get((lg, pick["home"].casefold(), pick["away"].casefold()), {})
                            market_picks[fixture_key]["markets"].append({
                                "market": candidate_market,
                                "selection": MARKET_LABELS[candidate_market],
                                "past_wins": sum(past_values),
                                "past_n": len(past_values),
                                "past_rate": round(sum(past_values)/len(past_values), 4),
                                "current_wins": sum(current_values),
                                "current_n": len(current_values),
                                "current_rate": round(sum(current_values)/len(current_values), 4),
                                "decimal_odds": quoted.get(candidate_market),
                                "primary": candidate_market == best["market"],
                                "heartbeat": market_beat,
                                "quote_status": "live" if candidate_market in quoted else "unavailable",
                            })
                    for item in market_picks.values():
                        # Primary is only a label when it itself passed all
                        # minimum-quality gates. High-odds alternatives are
                        # shown with their separate historic evidence.
                        item["markets"].sort(key=lambda m: (
                            not m["primary"], m["decimal_odds"] is None,
                            -m["past_rate"], -(m["decimal_odds"] or 0),
                        ))
                    record["prediction"] = sorted(
                        (item for item in market_picks.values() if item["markets"]),
                        key=lambda p: p["position"],
                    )
        if covered_seasons:
            record["coverage"] = covered_seasons.get(lg, [])
        results.append(record)
    return {
        "pattern": "Highest Number of Goals",
        "source": "Settled betPawa fixture archive and provider-confirmed next matchday",
        "fixture_count": len(rows), "current_season": str(current_season),
        "selected_leagues": list(leagues), "leagues": results,
        "note": "Historical patterns are research candidates, not verified future advantages. "
                "The number of passing seasons is computed from available complete seasons, never a fixed 11/13 target. "
                "Current-season selections require evidence from at least three distinct completed source matchdays.",
    }


def next_round_watchlist(source_round, next_round, role, market, trigger="total", ties="all"):
    """Attach selections to exact provider-supplied next-round fixtures.

    No predicted fixture score is generated. Missing teams => no suggestion.
    """
    complete = [r for r in source_round
                if isinstance(r.get("ft_home"), int) and isinstance(r.get("ft_away"), int)
                and r["ft_home"] != r["ft_away"]]
    if not complete:
        return []
    score = (lambda r: r["ft_home"] + r["ft_away"]) if trigger == "total" else (lambda r: max(r["ft_home"], r["ft_away"]))
    peak = max(score(r) for r in complete)
    triggers = sorted((r for r in complete if score(r) == peak), key=lambda r: r["position"])
    if ties == "first":
        triggers = triggers[:1]
    picks = {}
    for trigger_match in triggers:
        winner = trigger_match["home"] if trigger_match["ft_home"] > trigger_match["ft_away"] else trigger_match["away"]
        loser = trigger_match["away"] if winner == trigger_match["home"] else trigger_match["home"]
        targets = []
        for row in next_round:
            if role == "winner" and winner in (row["home"], row["away"]):
                targets.append(row)
            elif role == "loser" and loser in (row["home"], row["away"]):
                targets.append(row)
            elif role == "position_match" and row["position"] == trigger_match["position"]:
                targets.append(row)
        if role == "both":
            a = [r for r in next_round if winner in (r["home"], r["away"])]
            b = [r for r in next_round if loser in (r["home"], r["away"])]
            if a and b:
                targets = list({r["position"]: r for r in a+b}.values())
        for row in targets:
            picks[(row["home"], row["away"], market)] = {
                "fixture": row["home"] + " vs " + row["away"],
                "home": row["home"], "away": row["away"],
                "position": row["position"], "market": market,
                "selection": MARKET_LABELS[market],
                "trigger_fixture": trigger_match["home"] + " vs " + trigger_match["away"],
                "trigger_score": str(trigger_match["ft_home"]) + "-" + str(trigger_match["ft_away"]),
                "trigger_position": trigger_match["position"],
                "role": role, "research_only": True,
            }
    return sorted(picks.values(), key=lambda x: x["position"])


def _latest_current_round(feed, current):
    from .providers.betpawa import _parse_ts, FINALITY_BUFFER_SECONDS
    now = time()
    rounds = feed._season_rounds(current)
    completed = [i for i,r in enumerate(rounds)
                 if (lambda t: t is not None and t + FINALITY_BUFFER_SECONDS <= now)(
                     _parse_ts((r.get("tradingTime") or {}).get("end")))]
    return (max(completed) if completed else None), rounds


def catalog_scope(feed, max_past_seasons=16):
    """Enumerate actual past seasons supplied by betPawa; no fabricated IDs."""
    actual, past, _ = feed._catalog()
    a = [s for s in feed._items(actual) if s.get("id") is not None and feed._season_rounds(s)]
    p = [s for s in feed._items(past) if s.get("id") is not None and feed._season_rounds(s)]
    if not a:
        raise ValueError("Provider has not supplied a current season")
    now = time()
    live = [s for s in a if (feed._season_start(s) or 1e30) <= now]
    current = max(live or a, key=lambda s: feed._season_start(s) or 0)
    history = {str(s["id"]): s for s in p + a
               if str(s["id"]) != str(current["id"])
               and (feed._season_end(s) or 1e30) < now}
    past_seasons = sorted(history.values(), key=lambda s: feed._season_start(s) or 0, reverse=True)[:max_past_seasons]
    return current, past_seasons


def _cached_result_rows():
    # Historical file cache is already shared with normal BPV predictions.
    return rotation.cached_settled_fixtures(limit_rounds=2000)


def season_coverage(feed, seasons, cached_rows):
    observed = defaultdict(set)
    for row in cached_rows:
        observed[row["season"]].add(row["matchday"])
    return [{"season": str(s["id"]), "completed_rounds_cached": len(observed[str(s["id"])]),
             "rounds_listed": len(feed._season_rounds(s))}
            for s in seasons]


def fetch_watchlist(feed, current, next_index):
    """Get only next-round fixtures and verified, fresh event-level odds.

    Quotes are not available once the provider round trading window closes.
    Cache age is capped at 30 seconds for all live sportsbook prices.
    """
    from .db import get_cached_round
    from .providers.betpawa import _parse_ts
    from .pattern_live_quotes import quotes_for_round
    rounds = feed._season_rounds(current)
    if next_index is None or next_index >= len(rounds):
        return {}, None, {}
    r = rounds[next_index]
    rid = str(r["id"])
    payload = get_cached_round(rid, max_age_seconds=30)
    if payload is None:
        # Existing feed fetch follows exactly this source round identifier.
        payloads, _, _, _, _, _ = feed._fetch_rounds(
            [{"season_id": str(current["id"]), "matchday": next_index+1, "round": r}],
            {"season_id": str(current["id"]), "matchday": next_index+1, "round": r})
        payload = payloads.get(rid)
    if payload is None:
        return {}, next_index + 1, {}
    grouped = feed.normalize_round(payload, include_scores=False)
    closing = _parse_ts((r.get("tradingTime") or {}).get("end"))
    live_quotes = quotes_for_round(payload) if closing is not None and closing > time() else {}
    return grouped, next_index + 1, live_quotes


_lock = Lock()
_job = None


def start_job(feed, league="all", trigger="total", ties="all", startup_run=False):
    """One bounded shared source-collection task; progress can be polled."""
    global _job
    league = canonical_league_selection(league)
    if trigger not in ("total", "winner") or ties not in ("all", "first"):
        raise ValueError("Invalid settings")
    with _lock:
        if _job and _job["status"] in ("running", "queued"):
            if (_job["league"], _job["trigger"], _job["ties"]) != (league, trigger, ties):
                raise ValueError("Another admin hunt is already running. Follow its progress before switching settings.")
            return {k:v for k,v in _job.items() if k != "report"}
        job = {"id": uuid4().hex, "status": "queued", "league": league,
               "trigger": trigger, "ties": ties, "completed": 0, "total": 0,
               "message": "Finding available historical seasons", "report": None,
               "startup_run": bool(startup_run)}
        _job = job
    Thread(target=_execute, args=(feed, job), daemon=True, name="bpv-pattern-history").start()
    return {k:v for k,v in job.items() if k != "report"}


def job_status():
    with _lock:
        if _job is None:
            return {"status": "idle"}
        return {k: v for k, v in _job.items() if k != "comparison_inputs"}


def compare_win_rates(league, minimum, basis):
    """Compare settings against the same captured hunt inputs."""
    leagues = set(selected_leagues(league))
    if not 0 <= minimum <= 100 or basis not in ("current", "historical"):
        raise ValueError("Choose a win rate from 0 to 100 and a valid sample.")
    with _lock:
        inputs = _job.get("comparison_inputs") if _job and _job["status"] == "complete" else None
        if inputs is None or not leagues.issubset(selected_leagues(_job["league"])):
            raise ValueError("Run a Pattern Test hunt for the selected leagues first.")
        report = _job["report"]
    rows = []
    for trigger in ("total", "winner"):
        for ties in ("all", "first"):
            comparison = season_report(**inputs, league=league, trigger=trigger, ties=ties)
            for result in comparison["leagues"]:
                best = result["best"]
                if best is None:
                    continue
                markets = {}
                for fixture in result["prediction"]:
                    for candidate in fixture["markets"]:
                        market = candidate["market"]
                        item = markets.setdefault(market, {**candidate, "fixtures": []})
                        item["fixtures"].append(fixture["fixture"])
                current = result["current"]
                markets.setdefault(best["market"], {
                    "selection": MARKET_LABELS[best["market"]],
                    "current_wins": current["wins"], "current_n": current["n"],
                    "past_wins": best["past_wins"], "past_n": best["past_n"],
                    "fixtures": [],
                })
                prefix = "current" if basis == "current" else "past"
                for item in markets.values():
                    wins, count = item[prefix + "_wins"], item[prefix + "_n"]
                    if count and wins * 100 >= minimum * count:
                        rows.append({
                            "league": result["league"], "trigger": trigger, "ties": ties,
                            "role": LABELS[best["role"]], "selection": item["selection"],
                            "wins": wins, "count": count, "fixtures": item["fixtures"],
                        })
    rows.sort(key=lambda row: (-row["wins"]/row["count"], -row["count"]))
    return {"season": report["current_season"], "matchday": report["next_matchday"],
            "partial_history": bool(report["source_errors"]), "rows": rows}


def refresh_current_market_odds(feed):
    """Recheck only the exact current provider round; never infer prices."""
    from .db import get_cached_round
    from .pattern_live_quotes import market_label_diagnostics
    with _lock:
        if _job is None or _job.get("status")!="complete" or not _job.get("report"):
            raise ValueError("Run a Pattern Test before refreshing market odds.")
        job=_job
        report=job["report"]
    current, _ = catalog_scope(feed)
    if str(current["id"])!=str(report["current_season"]):
        raise ValueError("The virtual season has changed; run Pattern Test again.")
    target_md=report.get("next_matchday")
    expected_round_id=report.get("next_round_id")
    if not target_md or not expected_round_id:
        raise ValueError("No upcoming provider round to price.")
    rounds=feed._season_rounds(current)
    if target_md<1 or target_md>len(rounds) or str(rounds[target_md-1]["id"])!=expected_round_id:
        raise ValueError("Provider round has changed; refresh the history first.")
    fixtures, md, quote_map=fetch_watchlist(feed,current,target_md-1)
    if md!=target_md:
        raise ValueError("Provider round no longer matches the current selection.")
    for lg in report.get("leagues",[]):
        for p in lg.get("prediction",[]):
            live=quote_map.get((lg["league"],p["home"].casefold(),p["away"].casefold()),{})
            for market in p.get("markets",[]):
                market["decimal_odds"]=live.get(market["market"])
                market["quote_status"]="live" if market["market"] in live else "unavailable"
    now_str=str(int(time()))
    report["odds_refreshed_unix"]=now_str
    # Record real quotes on the existing Railway volume; do not block the
    # approved picks when persistence is unavailable.
    try:
        from .pattern_odds_monitor import annotate_report
        report["odds_monitor_storage"]=annotate_report(report,job["trigger"],job["ties"])
    except Exception:
        report["odds_monitor_storage"]={"warning":"Odds monitoring temporarily unavailable"}
    payload=get_cached_round(expected_round_id,max_age_seconds=30)
    diagnostic=market_label_diagnostics(payload) if payload else []
    _update(job,report=report)
    return {"ok":True,"report":report,"job_id":job["id"],
            "matched_quote_fixtures":len(quote_map),
            "market_diagnostics":diagnostic}


def _update(job, **fields):
    with _lock:
        job.update(fields)
    if job.get("startup_run"):
        # Intentionally print bounded non-secret diagnostics visible in Railway.
        if fields.get("status") in ("complete", "failed"):
            print("[BPV-HISTORY] "+fields["status"]+" "+str(fields.get("message", "")), flush=True)
            if fields["status"] == "complete":
                _save_startup_report(job.get("report"))
        elif fields.get("completed") is not None:
            checked, total = fields["completed"], max(job.get("total", 0), 1)
            if checked == total or checked % 32 == 0:
                print(f"[BPV-HISTORY] {checked}/{total} missing settled rounds checked", flush=True)


def _report_path():
    """The existing Railway volume persists history-run results across restarts."""
    import os
    from pathlib import Path
    db = os.environ.get("PREDICTOR_DB_PATH", "/var/data/predictor.db")
    return Path(db).parent / "pattern_history_live_run_20261129.json"


def _save_startup_report(report):
    if report is None:
        return
    import json
    destination = _report_path()
    # Never record credentials, cookies, user accounts or personal data.
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        temp = destination.with_suffix(".tmp")
        temp.write_text(json.dumps(report, separators=(",", ":")), encoding="utf-8")
        temp.replace(destination)
        summaries = [
            f"{lg['league']}:{lg['summary']}:{lg.get('available_historical_seasons',0)}past"
            for lg in report.get("leagues", [])
        ]
        print("[BPV-HISTORY] saved report "+str(destination), flush=True)
        print("[BPV-HISTORY] summary "+"; ".join(summaries), flush=True)
        print("[BPV-HISTORY] source_issues "+
              str(len(report.get("source_errors", []))), flush=True)
    except OSError as exc:
        print("[BPV-HISTORY] report persistence failed: "+type(exc).__name__, flush=True)


def start_production_history_once(feed):
    """Explicit one-off live study for BPV's production service.

    Does not run during local tests or other services. Only a completed report
    suppresses repeated execution after restart; failures can be retried.
    """
    import os
    if os.environ.get("RAILWAY_SERVICE_ID") != "6874e6bf-7138-47c5-b8b1-f2d66f12f1d8":
        return None
    if _report_path().exists():
        print("[BPV-HISTORY] one-time historical run already recorded", flush=True)
        return None
    print("[BPV-HISTORY] starting authenticated-server-side live season study", flush=True)
    return start_job(feed, league="all", trigger="total", ties="all", startup_run=True)


def _execute(feed, job):
    try:
        from .db import get_cached_round
        from .providers.betpawa import _parse_ts, FINALITY_BUFFER_SECONDS
        current, past = catalog_scope(feed)
        selected = list(reversed(past)) + [current]
        latest, rounds = _latest_current_round(feed, current)
        if latest is None:
            raise ValueError("Current season does not have any confirmed completed matchday.")
        specs = []
        for season in selected:
            sr = feed._season_rounds(season)
            for index, r in enumerate(sr):
                end = _parse_ts((r.get("tradingTime") or {}).get("end"))
                if end is None or end + FINALITY_BUFFER_SECONDS > time():
                    continue
                rid = str(r["id"])
                if get_cached_round(rid, require_settled=True) is not None:
                    continue
                specs.append({"season_id": str(season["id"]), "matchday": index+1, "round": r})
        _update(job, status="running", total=len(specs), completed=0,
                message="Retrieving completed matchdays from source history")
        failures = []
        for idx in range(0, len(specs), 8):
            batch = specs[idx:idx+8]
            try:
                feed._fetch_rounds(batch, batch[0])
            except Exception as exc:
                failures.append({"season": batch[0]["season_id"], "matchday": batch[0]["matchday"],
                                 "error": type(exc).__name__})
            _update(job, completed=min(idx+len(batch), len(specs)),
                    message="Checked " + str(min(idx+len(batch), len(specs))) + " / " + str(len(specs)) + " missing completed rounds")
        # The current round's completed payload must exist for a future pick.
        current_round = rounds[latest]
        current_round_id = str(current_round["id"])
        if get_cached_round(current_round_id, require_settled=True) is None:
            try:
                feed._fetch_rounds([{"season_id": str(current["id"]), "matchday": latest+1,
                                     "round": current_round}], {"season_id": str(current["id"]),
                                                                "matchday": latest+1, "round": current_round})
            except Exception:
                pass
        # Count the full provider fixture list before treating a scored source
        # round as complete; otherwise a missing 6-3 match could change the trigger.
        expected_source_counts = {}
        source_payload = get_cached_round(current_round_id, require_settled=True)
        if source_payload is not None:
            all_source_fixtures = feed.normalize_round(source_payload, include_scores=False)
            expected_source_counts = {lg: len(matches) for lg, matches in all_source_fixtures.items()}
        next_fixtures, next_md, next_quotes = {}, None, {}
        try:
            next_fixtures, next_md, next_quotes = fetch_watchlist(feed, current, latest + 1)
        except Exception as exc:
            failures.append({"source": "upcoming fixtures", "error": type(exc).__name__})
        selected_ids={str(s["id"]) for s in selected}
        leagues=set(selected_leagues(job["league"]))
        fixtures=[r for r in _cached_result_rows()
                  if str(r.get("season")) in selected_ids and r.get("league") in leagues]
        coverage = season_coverage(feed, selected, fixtures)
        # A past season is eligible for season-level consistency only when
        # *every* listed matchday has scored fixtures for that league.
        by_league_day = defaultdict(set)
        for row in fixtures:
            by_league_day[(row["league"], row["season"])].add(row["matchday"])
        eligible = defaultdict(set)
        for s in past:
            sid = str(s["id"])
            required = set(range(1, len(feed._season_rounds(s)) + 1))
            for lg in rotation.LEAGUE_NAMES:
                if required and required.issubset(by_league_day[(lg, sid)]):
                    eligible[lg].add(sid)
        comparison_inputs = dict(
            fixtures=fixtures, current_season=str(current["id"]), next_fixtures=next_fixtures,
            expected_latest_matchday=latest + 1, eligible_past_seasons_by_league=eligible,
            source_expected_fixture_counts=expected_source_counts,
            next_quotes=next_quotes, trusted_cache=True,
        )
        report = season_report(**comparison_inputs, league=job["league"],
                               trigger=job["trigger"], ties=job["ties"])
        from datetime import datetime, timezone
        next_spec=rounds[latest+1] if next_md is not None and latest+1<len(rounds) else None
        next_times=(next_spec or {}).get("tradingTime") or {}
        open_ts=_parse_ts(next_times.get("start"))
        close_ts=_parse_ts(next_times.get("end"))
        report.update({"next_matchday": next_md,
                       "next_round_open_utc": datetime.fromtimestamp(open_ts,timezone.utc).isoformat() if open_ts else None,
                       "next_round_close_utc": datetime.fromtimestamp(close_ts,timezone.utc).isoformat() if close_ts else None,
                       "next_round_id": str(next_spec["id"]) if next_spec else None,
                       "source_rounds_attempted": len(specs),
                       "source_errors": failures[:12], "season_coverage": coverage,
                       "source_seasons_available": len(past), "source_season_limit": 16,
                       "fully_covered_historical_seasons": {k: len(v) for k,v in eligible.items()}})
        # Monitor genuine current-season quote observations captured by this
        # history job. The existing research selection and publish flows remain.
        try:
            from .pattern_odds_monitor import annotate_report
            report["odds_monitor_storage"]=annotate_report(report,job["trigger"],job["ties"])
        except Exception:
            report["odds_monitor_storage"]={"warning":"Odds monitoring temporarily unavailable"}
        _update(job, report=report, comparison_inputs=comparison_inputs, status="complete",
                message="History checked; see coverage and any missing seasons.")
    except Exception as exc:
        _update(job, status="failed", message=type(exc).__name__ + ": " + str(exc)[:300])
