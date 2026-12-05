"""Prediction Heartbeat: the five most recent SETTLED outcomes of one exact strategy.

One shared evaluation core feeds every interface so they can never disagree:

* Pattern Test cards -> ``from_groups`` over the strategy's own followed fixtures
  (the same ``_grouped_targets`` / ``_hit`` logic that produces the card's
  Past seasons / Current / Recent statistics).
* Client, admin and VIP market cards -> ``for_predictions`` evaluates each
  prediction's exact (league, role, market) over the same settled history with
  the same grouping, so it always agrees with the card's own win rate.

Nothing here writes to the database, creates settlement records, infers a result
from a percentage, or counts a pending/unscored fixture. Private strategy
identities (role/trigger) are only returned when ``admin=True``.
"""
from __future__ import annotations

from collections import defaultdict

from . import db
from . import pattern_rotation as rotation

LIMIT = 5
ROLES = ("winner", "loser", "both", "position_match")
MARKET_LABELS = {
    "over25": "Over 2.5 FT", "over35": "Over 3.5 FT",
    "under25": "Under 2.5 FT", "under35": "Under 3.5 FT",
    "btts_yes": "BTTS YES", "btts_no": "BTTS NO",
}
ROLE_LABELS = {
    "winner": "Follow winner", "loser": "Follow loser",
    "both": "Follow both teams", "position_match": "Follow matching fixture position",
}
_STRATEGY_PREFIX = "adaptive_"


def parse_strategy_id(strategy_id):
    """``adaptive_<role>_<market>`` -> (role, market) or None.

    Roles and markets both contain underscores (``position_match``, ``btts_yes``),
    so match the known role prefix instead of splitting on ``_``.
    """
    text = str(strategy_id or "")
    if not text.startswith(_STRATEGY_PREFIX):
        return None
    rest = text[len(_STRATEGY_PREFIX):]
    for role in ROLES:
        if rest.startswith(role + "_"):
            market = rest[len(role) + 1:]
            return (role, market) if market in MARKET_LABELS else None
    return None


def _score(row):
    return str(row["ft_home"]) + "-" + str(row["ft_away"])


def _fixture_entry(row, market):
    return {"home": row["home"], "away": row["away"],
            "score": _score(row), "goals": int(row["ft_home"]) + int(row["ft_away"]),
            "hit": bool(rotation._hit(row, market))}


def _season_key(value):
    text = str(value)
    return (0, int(text)) if text.isdigit() else (1, text)


def _public_shape(event, market):
    """Fields safe for every authorised member (no role/trigger)."""
    fixtures = event["fixtures"]
    return {
        "result": "WIN" if event["success"] else "LOSS",
        "season": event["season"], "matchday": event["matchday"],
        "fixture": " + ".join(f["home"] + " vs " + f["away"] for f in fixtures),
        "score": " + ".join(f["score"] for f in fixtures) if all(f["score"] for f in fixtures) else None,
        "market": MARKET_LABELS[market],
    }


def _admin_shape(event, role, market):
    out = _public_shape(event, market)
    fixtures = event["fixtures"]
    out.update({
        "expected": MARKET_LABELS[market],
        "actual": ("; ".join(f["score"] + " (" + str(f["goals"]) + " goals)" for f in fixtures)
                   if all(f["score"] for f in fixtures) else None),
        "settlement": out["result"], "status": "Settled",
        "strategy": ROLE_LABELS[role] + " \u2192 " + MARKET_LABELS[market],
        "trigger_fixture": event.get("trigger_fixture"),
        "trigger_score": event.get("trigger_score"),
    })
    return out


def _wrap(events, role, market, admin, source):
    ordered = sorted(events, key=lambda e: (_season_key(e["season"]), e["matchday"], e["order"]),
                     reverse=True)
    chosen = ordered[:LIMIT]
    return {
        "source": source, "limit": LIMIT, "settled_available": len(ordered),
        "indicators": [(_admin_shape(e, role, market) if admin else _public_shape(e, market))
                       for e in chosen],
    }


# ---------------------------------------------------------------- Pattern Test
def from_groups(groups, role, market, admin=True, source="pattern-test-backtest"):
    """Heartbeat for one Pattern Test strategy from its own trigger groups.

    ``groups`` come from ``rotation._grouped_targets`` over settled, scored rows.
    Each group's followed fixture is evaluated under THIS role/market only, so two
    strategies that share a market never share results. Groups without a followed
    fixture (no settled target) are skipped, never counted as losses.
    """
    if role not in ROLES or market not in MARKET_LABELS:
        raise ValueError("Unknown strategy")
    events = []
    for group in groups:
        target = group.get(role)
        if target is None:
            continue
        rows = tuple(target) if role == "both" else (target,)
        if any(not isinstance(r.get("ft_home"), int) or not isinstance(r.get("ft_away"), int)
               for r in rows):
            continue
        # Same rule as rotation._candidate_results: BOTH needs both fixtures to hit.
        success = all(rotation._hit(r, market) for r in rows)
        events.append({
            "season": rows[0]["season"], "matchday": rows[0]["matchday"],
            "order": int(group["position"]),
            "fixtures": [_fixture_entry(r, market) for r in rows],
            "success": bool(success),
            "trigger_fixture": group.get("trigger"), "trigger_score": group.get("score"),
        })
    return _wrap(events, role, market, admin, source)


# ------------------------------------------------- Client / admin market cards
# Settled history rarely changes (once per round), so the per-league trigger
# groups are cached and rebuilt only when the set of settled rounds changes.
HISTORY_ROUNDS = 360          # same window the adaptive engine itself uses
_cache = {"stamp": None, "groups": {}}


def _history_groups(con):
    """{league: trigger groups} from every settled, scored round (read-only)."""
    stamp = (str(getattr(db, "DB", "")),) + tuple(con.execute(
        "SELECT COUNT(*), COALESCE(MAX(updated_epoch),0) FROM round_cache WHERE settled=1").fetchone())
    if _cache["stamp"] != stamp:
        by_league = defaultdict(list)
        for row in rotation.cached_settled_fixtures(limit_rounds=HISTORY_ROUNDS):
            by_league[row["league"]].append(row)
        # Identical grouping to the adaptive engine and Pattern Test.
        _cache["groups"] = {lg: rotation._grouped_targets(rows, "total", "all")
                            for lg, rows in by_league.items()}
        _cache["stamp"] = stamp
    return _cache["groups"]


def for_predictions(predictions, season=None, admin=False, con=None):
    """Heartbeats aligned to ``predictions`` (None where no exact strategy exists).

    Each prediction's own (league, role, market) is evaluated over that league's
    settled history, exactly as Pattern Test evaluates it. This never filters,
    re-ranks or changes a prediction; it only reads results. One cached history
    read serves the whole page: no per-card queries.
    """
    wanted = []
    for p in predictions:
        parsed = None
        for support in p.get("supports") or []:
            parsed = parse_strategy_id(support.get("strategy_id"))
            if parsed:
                break
        wanted.append((p.get("league"),) + parsed if parsed and p.get("league") else None)
    if not any(wanted):
        return [None] * len(predictions)
    owned = con is None
    if owned:
        con = db.connect()
    try:
        groups = _history_groups(con)
    finally:
        if owned:
            con.close()
    memo = {}
    out = []
    for key in wanted:
        if key is None:
            out.append(None)
            continue
        if key not in memo:
            memo[key] = from_groups(groups.get(key[0], []), key[1], key[2], admin=admin,
                                    source="settled-history")
        out.append(memo[key])
    return out
