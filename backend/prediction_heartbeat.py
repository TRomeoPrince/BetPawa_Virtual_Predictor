"""Prediction Heartbeat: the five most recent SETTLED outcomes of one exact strategy.

One shared evaluation core feeds every interface so they can never disagree:

* Pattern Test cards -> ``from_groups`` over the strategy's own followed fixtures
  (the same ``_grouped_targets`` / ``_hit`` logic that produces the card's
  Past seasons / Current / Recent statistics).
* Client and admin market cards -> ``for_predictions`` reads the prospectively
  recorded ``adaptive_forward_trials`` ledger. These rows are written before the
  result is known and graded only from later verified settlement.

Nothing here writes to the database, creates settlement records, infers a result
from a percentage, or counts a pending/unscored fixture. Private strategy
identities (role/trigger) are only returned when ``admin=True``.
"""
from __future__ import annotations

import json
import sqlite3
from collections import defaultdict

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
def from_groups(groups, role, market, admin=True):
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
    return _wrap(events, role, market, admin, "pattern-test-backtest")


# ------------------------------------------------- Client / admin market cards
def _scores_for(con, season, matchdays):
    """One batched read of settled, scored fixtures for the needed matchdays."""
    if not matchdays:
        return {}
    from .providers.betpawa import BetPawaFeed
    marks = ",".join("?" for _ in matchdays)
    rows = con.execute(
        "SELECT matchday, payload_json FROM round_cache WHERE settled=1 AND season_id=? "
        "AND matchday IN (" + marks + ")", (str(season), *sorted(matchdays))).fetchall()
    found = {}
    for row in rows:
        try:
            grouped = BetPawaFeed.normalize_round(json.loads(row["payload_json"]), include_scores=True)
        except (ValueError, TypeError, KeyError):
            continue
        for league, matches in grouped.items():
            for m in matches:
                if isinstance(m.get("ft_home"), int) and isinstance(m.get("ft_away"), int):
                    found[(int(row["matchday"]), league, str(m["home"]).casefold(),
                           str(m["away"]).casefold())] = m
    return found


def forward_heartbeats(con, season, keys, admin=False):
    """{(league, role, market): heartbeat} from the prospective trial ledger.

    A trigger group counts only when EVERY one of its trials has a recorded result
    (so BOTH needs both fixtures; one pending fixture keeps the group pending).
    """
    keys = {k for k in keys if k[1] in ROLES and k[2] in MARKET_LABELS}
    if not keys:
        return {}
    try:
        rows = con.execute(
            "SELECT league, role, market, target_matchday, trigger_position, home, away, result "
            "FROM adaptive_forward_trials WHERE season=?", (str(season),)).fetchall()
    except sqlite3.OperationalError:  # ledger not created yet: honest empty state
        rows = []
    groups = defaultdict(list)
    for r in rows:
        key = (r["league"], r["role"], r["market"])
        if key in keys:
            groups[key + (int(r["target_matchday"]), int(r["trigger_position"]))].append(r)
    per_key = defaultdict(list)
    for gkey, members in groups.items():
        if all(m["result"] is not None for m in members):
            per_key[gkey[:3]].append((gkey[3], gkey[4], members))
    selected = {}
    needed = set()
    for key, items in per_key.items():
        items.sort(key=lambda x: (x[0], x[1]), reverse=True)
        selected[key] = items[:LIMIT]
        needed.update(md for md, _, _ in selected[key])
    scores = _scores_for(con, season, needed)
    out = {}
    for key in keys:
        league, role, market = key
        events = []
        for md, order, members in selected.get(key, ()):
            fixtures = []
            for m in members:
                row = scores.get((md, league, m["home"], m["away"]))
                fixtures.append({
                    "home": str(m["home"]).upper(), "away": str(m["away"]).upper(),
                    # Score comes from the settled round; the WIN/LOSS itself is the
                    # engine's recorded settlement. Never guess a missing score.
                    "score": _score(row) if row else None,
                    "goals": (int(row["ft_home"]) + int(row["ft_away"])) if row else None,
                    "hit": bool(m["result"])})
            events.append({"season": str(season), "matchday": md, "order": order,
                           "fixtures": fixtures,
                           "success": all(f["hit"] for f in fixtures)})
        beat = _wrap(events, role, market, admin, "published-forward-ledger")
        beat["settled_available"] = len(per_key.get(key, ()))
        out[key] = beat
    return out


def for_predictions(predictions, season, admin=False, con=None):
    """Heartbeats aligned to ``predictions`` (None where no exact strategy exists).

    One ledger query + one score query for the whole page: no per-card queries.
    """
    wanted = []
    for p in predictions:
        parsed = None
        for support in p.get("supports") or []:
            parsed = parse_strategy_id(support.get("strategy_id"))
            if parsed:
                break
        wanted.append((p.get("league"),) + parsed if parsed and p.get("league") else None)
    keys = {k for k in wanted if k}
    if not keys:
        return [None] * len(predictions)
    owned = con is None
    if owned:
        from .db import connect
        con = connect()
    try:
        beats = forward_heartbeats(con, season, keys, admin=admin)
    finally:
        if owned:
            con.close()
    return [beats.get(k) if k else None for k in wanted]
