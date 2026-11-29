"""Admin-only research engine for highest-score trigger inversions.

No picks are published, no odds are fabricated, and every feature uses
information from rounds completed before the selected fixture.
"""
from collections import defaultdict
from math import sqrt

MARKETS = ("over25", "over35", "under25", "under35", "btts_yes", "btts_no", "1", "X", "2", "1X", "X2", "12")
ROLES = ("winner", "loser", "both")


def _hit(row, market):
    home, away = int(row["ft_home"]), int(row["ft_away"])
    total = home + away
    return {
        "over25": total >= 3, "over35": total >= 4,
        "under25": total <= 2, "under35": total <= 3,
        "btts_yes": home > 0 and away > 0,
        "btts_no": home == 0 or away == 0,
        "1": home > away, "X": home == away, "2": home < away,
        "1X": home >= away, "X2": home <= away, "12": home != away,
    }[market]


def _normalize(rows, *, max_fixtures=50000):
    # Public/ad-hoc research requests retain the 50,000 fixture safety limit.
    # The server-owned settled-round cache is handled separately by the
    # historical season hunter using a larger, explicitly bounded cap.
    if len(rows) > max_fixtures:
        raise ValueError(f"At most {max_fixtures:,} historical fixtures per request.")
    out = []
    seen = set()
    for raw in rows:
        try:
            row = {
                "season": str(raw["season"]).strip(),
                "league": str(raw["league"]).strip(),
                "matchday": int(raw["matchday"]),
                "position": int(raw["position"]),
                "home": str(raw["home"]).strip().upper(),
                "away": str(raw["away"]).strip().upper(),
                "ft_home": int(raw["ft_home"]),
                "ft_away": int(raw["ft_away"]),
            }
        except (KeyError, ValueError, TypeError) as exc:
            raise ValueError("Invalid fixture; expected season, league, matchday, position, home, away, ft_home, ft_away.") from exc
        if (not row["season"] or not row["league"] or not row["home"] or not row["away"]
                or row["home"] == row["away"] or row["matchday"] < 1
                or row["position"] < 1 or min(row["ft_home"], row["ft_away"]) < 0):
            raise ValueError("Invalid fixture names, scores or matchday.")
        key = (row["season"], row["league"], row["matchday"], row["position"])
        if key in seen:
            raise ValueError("Duplicate season/league/matchday/position.")
        seen.add(key)
        out.append(row)
    return out


def _events(rows, trigger="total", ties="all"):
    """For each round select highest-scoring non-draw(s), then next MD fixtures.

    'total' means sum of home and away goals; 'winner' means winning-team goals.
    If ties='first', deterministic position order selects exactly one match.
    """
    if trigger not in ("total", "winner") or ties not in ("all", "first"):
        raise ValueError("Unsupported trigger or tie policy.")
    rounds = defaultdict(list)
    for row in rows:
        rounds[(row["season"], row["league"], row["matchday"])].append(row)
    events = []
    for (season, league, day), fixtures in sorted(rounds.items()):
        eligible = [r for r in fixtures if r["ft_home"] != r["ft_away"]]
        if not eligible:
            continue
        score = lambda r: (r["ft_home"] + r["ft_away"]) if trigger == "total" else max(r["ft_home"], r["ft_away"])
        top = max(map(score, eligible))
        leads = sorted((r for r in eligible if score(r) == top), key=lambda r: r["position"])
        if ties == "first":
            leads = leads[:1]
        next_fixtures = rounds.get((season, league, day + 1), [])
        for lead in leads:
            winner = lead["home"] if lead["ft_home"] > lead["ft_away"] else lead["away"]
            loser = lead["away"] if lead["ft_home"] > lead["ft_away"] else lead["home"]
            for target in next_fixtures:
                roles = tuple(role for role, team in (("winner", winner), ("loser", loser)) if team in (target["home"], target["away"]))
                if roles:
                    events.append({"season": season, "league": league, "trigger_day": day,
                                   "trigger_position": lead["position"], "trigger_fixture": lead["home"] + "-" + lead["away"],
                                   "trigger_score": str(lead["ft_home"]) + "-" + str(lead["ft_away"]),
                                   "matchday": day + 1, "position": target["position"],
                                   "fixture": target["home"] + "-" + target["away"],
                                   "roles": roles, "outcomes": {m: _hit(target, m) for m in MARKETS}})
    return events


def _aggregate(events, min_samples=20):
    collected = defaultdict(list)
    baseline = defaultdict(list)
    unique = set()
    for ev in events:
        for market in MARKETS:
            bkey = (ev["league"], ev["season"], ev["matchday"], ev["position"], market)
            if bkey not in unique:
                baseline[(ev["league"], market)].append(ev["outcomes"][market])
                unique.add(bkey)
            for role in ("winner", "loser", "both"):
                if role == "both" or role in ev["roles"]:
                    collected[(ev["league"], role, market)].append(ev["outcomes"][market])
    results = []
    for (league, role, market), values in collected.items():
        n = len(values)
        if n < min_samples:
            continue
        wins = sum(values)
        base = baseline[(league, market)]
        rate = wins / n
        base_rate = sum(base) / len(base)
        results.append({"league": league, "role": role, "market": market,
                        "wins": wins, "n": n, "hit_rate": round(rate, 4),
                        "baseline": round(base_rate, 4), "uplift_pp": round(100 * (rate - base_rate), 2),
                        "standard_error_pp": round(100 * sqrt(rate * (1 - rate) / n), 2)})
    return sorted(results, key=lambda r: (-r["uplift_pp"], -r["n"], r["league"], r["role"], r["market"]))


def _walk_forward(events, window=8, minimum=12):
    """Choose the best prior-window inversion, across season boundaries.

    Seasons and matchdays are sorted chronologically per league. A candidate
    only sees completed earlier rounds, never another fixture from its day.
    """
    by_league = defaultdict(lambda: defaultdict(list))
    for ev in events:
        by_league[ev["league"]][(ev["season"], ev["matchday"])].append(ev)
    predictions = []
    for league, days in sorted(by_league.items()):
        keys = sorted(days, key=lambda key: (int(key[0]) if key[0].isdigit() else key[0], key[1]))
        for index, key in enumerate(keys):
            season, day = key
            prior = [ev for earlier in keys[max(0, index - window):index] for ev in days[earlier]]
            candidates = []
            for role in ROLES:
                for market in MARKETS:
                    eligible = [ev for ev in prior if role == "both" or role in ev["roles"]]
                    if len(eligible) < minimum:
                        continue
                    rate = sum(ev["outcomes"][market] for ev in eligible) / len(eligible)
                    base = sum(ev["outcomes"][market] for ev in prior) / len(prior)
                    candidates.append((rate - base, len(eligible), role, market))
            if not candidates:
                continue
            _, historical_n, role, market = max(candidates)
            for ev in days[key]:
                if role != "both" and role not in ev["roles"]:
                    continue
                predictions.append({"season": season, "league": league, "matchday": day,
                                    "role": role, "market": market, "fixture": ev["fixture"],
                                    "success": ev["outcomes"][market], "prior_samples": historical_n})
    summaries = []
    for league in sorted({p["league"] for p in predictions}):
        selected = [p for p in predictions if p["league"] == league]
        summaries.append({"league": league, "wins": sum(p["success"] for p in selected),
                          "n": len(selected), "hit_rate": round(sum(p["success"] for p in selected) / len(selected), 4)})
    return {"summaries": summaries, "predictions": predictions[:300], "total_predictions": len(predictions),
            "note": "Retrospective walk-forward simulation across seasons. Only preceding rounds are used for selecting each variation."}


def analyze(rows, trigger="total", ties="all", min_samples=20, window=8, minimum=12):
    if not (5 <= min_samples <= 10000 and 2 <= window <= 34 and 2 <= minimum <= 100):
        raise ValueError("Invalid sample or lookback limits.")
    clean = _normalize(rows)
    events = _events(clean, trigger, ties)
    return {"fixture_count": len(clean), "event_count": len(events), "trigger": trigger, "ties": ties,
            "rules": _aggregate(events, min_samples),
            "rotation": _walk_forward(events, window, minimum),
            "caution": "Research only. Data-mined apparent hit rates can be spurious; compare independently collected future seasons and bookmaker odds. No automatic VIP promotion."}


def cached_settled_fixtures(limit_rounds=400):
    """Read only completed rounds already cached by BPV's collector.

    This never fetches unverified results and never updates the database.
    """
    import json
    from .db import connect
    from .providers.betpawa import BetPawaFeed

    connection = connect()
    try:
        rounds = connection.execute(
            "SELECT season_id, matchday, payload_json FROM round_cache "
            "WHERE settled=1 ORDER BY CAST(season_id AS INTEGER) DESC, matchday DESC LIMIT ?",
            (int(limit_rounds),),
        ).fetchall()
    finally:
        connection.close()
    fixtures = []
    for season, matchday, payload_json in rounds:
        try:
            grouped = BetPawaFeed.normalize_round(json.loads(payload_json), include_scores=True)
        except (ValueError, TypeError, KeyError):
            continue
        for league, matches in grouped.items():
            for m in matches:
                if not isinstance(m.get("ft_home"), int) or not isinstance(m.get("ft_away"), int):
                    continue
                fixtures.append({"season": str(season), "league": league,
                                 "matchday": int(matchday), "position": int(m["position"]),
                                 "home": m["home"], "away": m["away"],
                                 "ft_home": m["ft_home"], "ft_away": m["ft_away"]})
    return fixtures


# Decisions are derived from training data only; the later rounds check whether
# a selected variation still behaves consistently. Markets never imply that the
# inverse team must produce the opposite outcome.
HUNT_MARKETS = ("over25", "over35", "under25", "under35", "btts_yes", "btts_no")
LEAGUE_NAMES = ("English", "Spanish", "Italian", "German", "French", "Dutch", "Portuguese")


def _grouped_targets(rows, trigger="total", ties="all"):
    """Return independent trigger groups, with each subsequent fixture once."""
    rounds = defaultdict(list)
    for row in rows:
        rounds[(row["season"], row["league"], row["matchday"])].append(row)
    groups = []
    for (season, league, day), fixtures in sorted(rounds.items()):
        eligible = [r for r in fixtures if r["ft_home"] != r["ft_away"]]
        next_rows = rounds.get((season, league, day + 1), [])
        if not eligible or not next_rows:
            continue
        score = (lambda r: r["ft_home"] + r["ft_away"]) if trigger == "total" else (lambda r: max(r["ft_home"], r["ft_away"]))
        maximum = max(map(score, eligible))
        leading = sorted((r for r in eligible if score(r) == maximum), key=lambda r: r["position"])
        for origin in leading[:1] if ties == "first" else leading:
            winner = origin["home"] if origin["ft_home"] > origin["ft_away"] else origin["away"]
            loser = origin["away"] if origin["ft_home"] > origin["ft_away"] else origin["home"]
            by_team = {team: match for match in next_rows for team in (match["home"], match["away"])}
            winner_match, loser_match = by_team.get(winner), by_team.get(loser)
            position_match = next((r for r in next_rows if r["position"] == origin["position"]), None)
            groups.append({"season": season, "league": league, "day": day,
                           "trigger": origin["home"] + "–" + origin["away"],
                           "score": str(origin["ft_home"]) + "–" + str(origin["ft_away"]),
                           "position": origin["position"],
                           "winner": winner_match, "loser": loser_match,
                           "both": (winner_match, loser_match) if winner_match is not None and loser_match is not None else None,
                           "position_match": position_match})
    return groups


def _candidate_results(groups, role, market):
    values = []
    for group in groups:
        target = group[role]
        if target is None:
            continue
        if role == "both":
            # BOTH means the two separately followed teams must win this
            # SAME market, not an OR of either team's results.
            winner_match, loser_match = target
            correct = _hit(winner_match, market) and _hit(loser_match, market)
        else:
            correct = _hit(target, market)
        values.append(bool(correct))
    return values


def _baseline(rows, league, market):
    matches = [r for r in rows if r["league"] == league]
    return (sum(_hit(r, market) for r in matches) / len(matches)) if matches else 0.0


def hunt_summary(rows, league="all", trigger="total", ties="all",
                 minimum_train=30, minimum_holdout=12, minimum_hit_rate=0.60,
                 minimum_uplift_pp=3.0):
    """Admin's readable per-league hunt. Select rules using earlier 70% only.

    At least one untouched later 30% period is required. No suggestion is made
    for insufficient evidence. These are diagnostic screening results only.
    """
    clean = _normalize(rows)
    if trigger not in ("total", "winner") or ties not in ("all", "first"):
        raise ValueError("Unsupported trigger definition or tie policy.")
    if league != "all" and league not in LEAGUE_NAMES:
        raise ValueError("Unrecognized league.")
    if not (10 <= minimum_train <= 1000 and 5 <= minimum_holdout <= 1000
            and 0.5 <= minimum_hit_rate <= 1.0 and 0 <= minimum_uplift_pp <= 50):
        raise ValueError("Invalid thresholds.")
    groups = _grouped_targets(clean, trigger, ties)
    leagues = LEAGUE_NAMES if league == "all" else (league,)
    report = []
    for selected_league in leagues:
        local = [g for g in groups if g["league"] == selected_league]
        local.sort(key=lambda g: (int(g["season"]) if g["season"].isdigit() else g["season"], g["day"], g["position"]))
        # Split on complete source matchdays, never between tied triggers.
        keys = sorted({(g["season"], g["day"]) for g in local}, key=lambda k: (int(k[0]) if k[0].isdigit() else k[0], k[1]))
        cutoff = max(1, int(len(keys) * .70))
        train_keys = set(keys[:cutoff])
        test_keys = set(keys[cutoff:])
        train = [g for g in local if (g["season"], g["day"]) in train_keys]
        test = [g for g in local if (g["season"], g["day"]) in test_keys]
        candidates = []
        all_rows = [r for r in clean if r["league"] == selected_league]
        # Candidate selection uses training-period baselines ONLY.
        train_last = keys[cutoff-1] if keys else None
        train_rows = [r for r in all_rows if train_last is not None
                      and (int(r["season"]) if r["season"].isdigit() else r["season"], r["matchday"])
                      <= (int(train_last[0]) if train_last[0].isdigit() else train_last[0], train_last[1]+1)]
        for role in ("winner", "loser", "both", "position_match"):
            for market in HUNT_MARKETS:
                outcomes = _candidate_results(train, role, market)
                if len(outcomes) < minimum_train:
                    continue
                hit = sum(outcomes) / len(outcomes)
                base = _baseline(train_rows, selected_league, market)
                uplift = 100 * (hit - base)
                if hit >= minimum_hit_rate and uplift >= minimum_uplift_pp:
                    candidates.append((uplift, len(outcomes), hit, role, market, base))
        # Select on discovery-period uplift alone, then check the selected
        # candidates separately on later unseen rounds.
        candidates.sort(key=lambda c: (-c[0], -c[1], c[3], c[4]))
        confirmed = []
        for uplift, n, hit, role, market, base in candidates:
            holdout = _candidate_results(test, role, market)
            if len(holdout) < minimum_holdout:
                continue
            validation_rate = sum(holdout) / len(holdout)
            # Holdout baseline is reported for comparison, but never used in
            # selecting among the discovery candidates.
            holdout_last_keys = set(keys[cutoff:])
            test_rows = [r for r in all_rows if (r["season"], r["matchday"]) in holdout_last_keys]
            test_base = _baseline(test_rows, selected_league, market)
            valid = validation_rate >= minimum_hit_rate and 100 * (validation_rate - test_base) >= minimum_uplift_pp
            if valid:
                confirmed.append({"role": role, "market": market,
                                  "train_wins": sum(_candidate_results(train, role, market)),
                                  "train_n": n, "train_rate": round(hit, 4),
                                  "holdout_wins": sum(holdout), "holdout_n": len(holdout),
                                  "holdout_rate": round(validation_rate, 4),
                                  "holdout_baseline": round(test_base, 4),
                                  "holdout_uplift_pp": round(100 * (validation_rate - test_base), 2)})
        # One clearly labelled best candidate per league. Equal trigger
        # position is a separate selection type rather than the loser/winner.
        best = confirmed[0] if confirmed else None
        descriptions = {"winner": "Follow the winner", "loser": "Follow the loser",
                        "both": "Follow both teams (both must hit)",
                        "position_match": "Follow the same fixture position"}
        labels = {"over25": "Over 2.5", "over35": "Over 3.5",
                  "under25": "Under 2.5", "under35": "Under 3.5",
                  "btts_yes": "BTTS Yes", "btts_no": "BTTS No"}
        report.append({"league": selected_league, "trigger_count": len(local),
                       "historical_rounds": len(keys),
                       "status": "candidate" if best else "none",
                       "summary": (descriptions[best["role"]] + " → " + labels[best["market"]]) if best else "None — no variation cleared both test periods",
                       "best": best, "qualifying_variations": confirmed[:10],
                       "tested_variations": 4 * len(HUNT_MARKETS),
                       "minimum_train": minimum_train, "minimum_holdout": minimum_holdout})
    return {"pattern": "Highest Number of Goals", "trigger": trigger, "ties": ties,
            "source": "completed fixture records", "fixture_count": len(clean),
            "leagues": report, "disclaimer": "Exploratory research only. Historical screening and repeated model selection can overfit. Holdout is not a prospective or odds-adjusted validation. No bets or VIP picks are published."}


def refresh_recent_settled(feed, batch_limit=12):
    """Fill a bounded gap in the site's existing cache on admin request.

    The source trading window must have ended plus the site's finality delay.
    Only scores from the live provider are saved, never reconstructed scores.
    """
    import time
    from .db import get_cached_round
    from .providers.betpawa import _parse_ts, FINALITY_BUFFER_SECONDS
    batch_limit = max(1, min(20, int(batch_limit)))
    actual, past, _ = feed._catalog()
    seasons = feed._items(actual) + feed._items(past)
    seasons = [s for s in seasons if s.get("id") is not None and feed._season_rounds(s)]
    seasons.sort(key=lambda s: feed._season_start(s) or 0, reverse=True)
    now = time.time()
    missing = []
    for season in seasons[:3]:
        round_list = feed._season_rounds(season)
        for i in range(len(round_list)-1, -1, -1):
            rnd = round_list[i]
            closed = _parse_ts((rnd.get("tradingTime") or {}).get("end"))
            if closed is None or closed + FINALITY_BUFFER_SECONDS > now:
                continue
            if get_cached_round(str(rnd["id"]), require_settled=True) is not None:
                continue
            missing.append({"season_id": str(season["id"]), "matchday": i+1, "round": rnd})
            if len(missing) >= batch_limit:
                break
        if len(missing) >= batch_limit:
            break
    if not missing:
        return {"fetched": 0, "message": "No uncached completed rounds found in recent seasons."}
    # Existing validated provider fetch saves settled payloads to the database.
    feed._fetch_rounds(missing, missing[0])
    return {"fetched": len(missing), "message": "Additional settled rounds requested from betPawa."}
