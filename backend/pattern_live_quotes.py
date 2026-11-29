"""Conservative extraction of live betPawa virtual match market quotes.

Only quoted prices from the exact upcoming round and fixture are allowed.
No inferred odds and no substitutions from historical markets.
"""
import math
import re
from collections import defaultdict

from .providers.betpawa import BetPawaFeed, LEAGUE_IDS

_MARKET_GOALS = ("total goals", "total match goals", "match total",
                 "over/under", "over / under", "over under", "over-under",
                 "o/u", "o / u", "total number of goals", "goal total",
                 "goals over", "goals under", "total", "goals")
_MARKET_BTTS = ("both teams to score", "both teams score", "btts", "both teams will score")


def _title(market):
    mt = market.get("marketType") or {}
    text = " ".join(str(x or "") for x in (
        mt.get("name"), mt.get("displayName"), mt.get("label"),
        market.get("name"), market.get("displayName"), market.get("label"),
    ))
    return re.sub(r"\s+", " ", text.lower()).strip()


def _kind(title):
    # A generic "Total" must not be confused with team, corner, card or
    # period totals, and a listed selection is never enough on its own.
    if any(x in title for x in ("half", "1st ", "first ", "2nd ", "second ",
                                "home team", "away team", "team total", "corners",
                                "corner", "cards", "bookings", "handicap",
                                "yellow card", "red card")):
        return None
    if any(x in title for x in _MARKET_BTTS):
        return "btts"
    if any(x in title for x in _MARKET_GOALS):
        return "goals"
    return None


def _line(title, row):
    title = " ".join((title, str(row.get("name") or ""),
                     str(row.get("label") or ""),
                     str(row.get("specification") or ""),
                     str(row.get("specialOddsValue") or ""))).lower()
    vals = re.findall(r"(?<![0-9])(?:2\.5|3\.5)(?![0-9])", title)
    return vals[0] if len(set(vals)) == 1 and vals else None


def _selection(kind, title, row, price):
    name = str(price.get("name") or price.get("label") or "").lower().strip()
    if kind == "btts":
        if name in ("yes", "y", "gg"):
            return "btts_yes"
        if name in ("no", "n", "ng"):
            return "btts_no"
        return None
    limit = _line(title, row)
    if limit is None:
        # Some markets put the total line in selection labels.
        vals = re.findall(r"(?<![0-9])(?:2\.5|3\.5)(?![0-9])", name)
        limit = vals[0] if len(set(vals)) == 1 and vals else None
    if limit is None:
        return None
    if re.match(r"^(?:over|o)\b", name) or name in ("o", "o"+limit, "+"+limit):
        return "over"+limit.replace(".", "")
    if re.match(r"^(?:under|u)\b", name) or name in ("u", "u"+limit, "-"+limit):
        return "under"+limit.replace(".", "")
    return None


def quotes_for_round(raw):
    """Map exact (league, home, away) to valid {market_key: decimal_odds}.

    A duplicate/conflicting price fails closed rather than picking an arbitrary
    sportsbook price. Suspended, stale or nonexistent prices are never shown.
    Caller must check the round trading window and enforce freshness.
    """
    collected = defaultdict(lambda: defaultdict(list))
    for event in BetPawaFeed._events(raw):
        if event.get("suspended") is True:
            continue
        league = LEAGUE_IDS.get(BetPawaFeed._competition_id(event))
        home, away = BetPawaFeed._participants_from_name(event)
        if not league or not home or not away:
            continue
        for market in event.get("markets") or []:
            if not isinstance(market, dict) or market.get("suspended") is True:
                continue
            title = _title(market)
            kind = _kind(title)
            if kind is None:
                continue
            for row in market.get("row") or []:
                if not isinstance(row, dict) or row.get("suspended") is True:
                    continue
                for price in row.get("prices") or []:
                    if not isinstance(price, dict) or price.get("suspended") is not False:
                        continue
                    key = _selection(kind, title, row, price)
                    if key is None:
                        continue
                    try:
                        odds = float(price["odds"])
                    except (ValueError, TypeError, KeyError):
                        continue
                    if math.isfinite(odds) and odds > 1:
                        collected[(league, home.casefold(), away.casefold())][key].append(odds)
    result = {}
    for fixture, markets in collected.items():
        valid = {}
        for key, candidates in markets.items():
            # Repeated identical rows can occur, but differing prices are
            # ambiguous and cannot safely be selected.
            if candidates and max(candidates) == min(candidates):
                valid[key] = candidates[0]
        if valid:
            result[fixture] = valid
    return result
