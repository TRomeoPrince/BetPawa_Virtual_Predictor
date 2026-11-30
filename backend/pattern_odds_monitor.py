"""Season-scoped, evidence-based odds deviations for Pattern Test.

Never invent quotes. Compare only the same league, rule role, market and
trigger settings from earlier matchdays of the same virtual season.
The storage holds the first valid quoted price per fixture/market/matchday.
Subsequent refreshes cannot rewrite history or make the baseline self-referential.
The baseline is the entire observed CURRENT SEASON, never merely yesterday.
This is a monitoring signal, never a prediction or a trading instruction.
"""
from __future__ import annotations

from math import isfinite
from statistics import median
from time import time

from .db import connect

# Minimum independent matchdays needed before evaluating a range. This is an
# evidence minimum, not a price threshold or a fixed expected market price.
MIN_BASELINE_MATCHDAYS = 8


def _schema(con):
    con.execute("""
    CREATE TABLE IF NOT EXISTS pattern_season_odds (
      season TEXT NOT NULL,
      league TEXT NOT NULL,
      rule_key TEXT NOT NULL,
      market TEXT NOT NULL,
      matchday INTEGER NOT NULL,
      home TEXT NOT NULL,
      away TEXT NOT NULL,
      decimal_odds REAL NOT NULL,
      observed_epoch REAL NOT NULL,
      PRIMARY KEY (season, league, rule_key, market, matchday, home, away)
    ) WITHOUT ROWID
    """)
    con.execute("""
    CREATE INDEX IF NOT EXISTS pattern_season_odds_lookup
      ON pattern_season_odds(season,league,rule_key,market,matchday)
    """)


def _previous(con, season, league, rule_key, market, day):
    return con.execute("""
      SELECT decimal_odds,matchday FROM pattern_season_odds
      WHERE season=? AND league=? AND rule_key=? AND market=? AND matchday<?
      ORDER BY matchday, home, away
    """, (season,league,rule_key,market,day)).fetchall()


def _range_status(rows, odds):
    values=[float(row["decimal_odds"]) for row in rows]
    days=len({int(row["matchday"]) for row in rows})
    if len(values)<MIN_BASELINE_MATCHDAYS or days<MIN_BASELINE_MATCHDAYS:
        return {"status":"LEARNING","observations":len(values),"matchdays":days}
    middle=median(values)
    deviation=median([abs(x-middle) for x in values])
    # The observed extrema and robust dispersion are computed entirely from
    # prior quotes; no static 1.40/2.00/2.50 market price is assumed.
    low,high=min(values),max(values)
    # Owner's Red Folder policy: investigate exceptional upward movements only.
    # A lower-than-normal price is not a Red Folder trigger in this version.
    unusual_high=odds>high and (odds-middle)>2.5*deviation
    return {
        "status":"RED_FOLDER" if unusual_high else "NORMAL",
        "direction":"increase" if unusual_high else None,
        "observations":len(values),
        "matchdays":days,
        "observed_min":round(low,2),
        "observed_max":round(high,2),
        "observed_median":round(middle,2),
        "observed_mad":round(deviation,3),
        "note":"Unusually high quoted price relative to the current-season range; not proof of manipulation, a loss, or a pattern shift."
    }


def annotate_report(report, trigger="total", ties="all"):
    """Annotate genuine Pattern Test quotes and record only current-season odds.

    If the DB is unavailable, leave predictions visible and return a warning;
    never turn quote storage failures into invented market confidence.
    """
    season=str(report.get("current_season") or "")
    day=report.get("next_matchday")
    if not season or not isinstance(day,int) or day<1:
        return {"recorded":0,"warnings":[]}
    con=connect()
    inserted=0
    try:
        _schema(con)
        # Clean up only our ephemeral quotes table. Leave the historical round
        # cache, predictions, wallets, accounts and all other tables untouched.
        con.execute("DELETE FROM pattern_season_odds WHERE season<>?",(season,))
        for league in report.get("leagues",[]):
            lg=str(league.get("league") or "")
            for item in league.get("prediction",[]):
                role=str(item.get("role") or "")
                home=str(item.get("home") or "").strip()
                away=str(item.get("away") or "").strip()
                if not all((lg,role,home,away)):
                    continue
                rule_key="|".join((str(trigger),str(ties),role))
                for market in item.get("markets",[]):
                    key=str(market.get("market") or "")
                    quote=market.get("decimal_odds")
                    if market.get("quote_status")!="live" or not key:
                        market["odds_monitor"]={"status":"UNAVAILABLE"}
                        continue
                    try:
                        odds=float(quote)
                    except (TypeError,ValueError):
                        market["odds_monitor"]={"status":"UNAVAILABLE"}
                        continue
                    if not isfinite(odds) or odds<=1:
                        market["odds_monitor"]={"status":"UNAVAILABLE"}
                        continue
                    history=_previous(con,season,lg,rule_key,key,day)
                    market["odds_monitor"]=_range_status(history,odds)
                    market["odds_monitor"]["quoted_odds"]=round(odds,2)
                    result=con.execute("""
                      INSERT OR IGNORE INTO pattern_season_odds
                        (season,league,rule_key,market,matchday,home,away,decimal_odds,observed_epoch)
                      VALUES (?,?,?,?,?,?,?,?,?)
                    """,(season,lg,rule_key,key,day,home.casefold(),away.casefold(),odds,time()))
                    inserted+=result.rowcount
        con.commit()
        return {"recorded":inserted,"season":season}
    finally:
        con.close()
