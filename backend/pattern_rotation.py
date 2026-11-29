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


def _normalize(rows):
    if len(rows) > 50000:
        raise ValueError("At most 50,000 historical fixtures per request.")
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
