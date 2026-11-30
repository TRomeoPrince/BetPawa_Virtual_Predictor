from __future__ import annotations

import json
import os
import sqlite3
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

DEFAULT_DB = Path(__file__).resolve().parent.parent / "data" / "predictor.db"
DB = Path(os.environ.get("PREDICTOR_DB_PATH", str(DEFAULT_DB)))


def _ensure_column(con, table: str, column: str, definition: str):
    cols = {row["name"] for row in con.execute(f"PRAGMA table_info({table})").fetchall()}
    if column not in cols:
        con.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")


def connect():
    DB.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB, timeout=20)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("PRAGMA busy_timeout=5000")

    # New v0.3 tables. The old predictions table is intentionally left alone so
    # existing installations migrate without destructive schema changes.
    con.execute("""
    CREATE TABLE IF NOT EXISTS user_prediction_batches (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id TEXT NOT NULL,
      season TEXT NOT NULL,
      matchday TEXT NOT NULL,
      target_round_id TEXT,
      candidate_count INTEGER NOT NULL DEFAULT 0,
      checked_at TEXT NOT NULL,
      UNIQUE(user_id, season, matchday)
    )
    """)

    # Additive schedule columns: old worker accounts and selections stay intact.
    _ensure_column(con, "user_prediction_batches", "round_open_utc", "TEXT")
    _ensure_column(con, "user_prediction_batches", "round_close_utc", "TEXT")

    con.execute("""
    CREATE TABLE IF NOT EXISTS user_predictions (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id TEXT NOT NULL,
      season TEXT NOT NULL,
      matchday TEXT NOT NULL,
      target_round_id TEXT,
      prediction_key TEXT NOT NULL,
      league TEXT NOT NULL,
      selected_team TEXT,
      target_position INTEGER,
      target_home TEXT NOT NULL,
      target_away TEXT NOT NULL,
      confidence REAL,
      alignment TEXT,
      recent_wins INTEGER,
      recent_tests INTEGER,
      expected TEXT NOT NULL DEFAULT 'Over 2.5 FT',
      outcome TEXT NOT NULL DEFAULT 'PENDING',
      ht_home INTEGER,
      ht_away INTEGER,
      ft_home INTEGER,
      ft_away INTEGER,
      graded_at TEXT,
      created_at TEXT NOT NULL,
      UNIQUE(user_id, season, matchday, prediction_key)
    )
    """)

    _ensure_column(con, "user_predictions", "ht_home", "INTEGER")
    _ensure_column(con, "user_predictions", "ht_away", "INTEGER")
    _ensure_column(con, "user_predictions", "supports_json", "TEXT")
    _ensure_column(con, "user_predictions", "selected", "INTEGER NOT NULL DEFAULT 0")
    _ensure_column(con, "user_predictions", "selected_at", "TEXT")
    _ensure_column(con, "user_predictions", "time_historical_rate", "REAL")
    _ensure_column(con, "user_predictions", "time_historical_tests", "INTEGER")
    _ensure_column(con, "user_predictions", "time_historical_wins", "INTEGER")
    _ensure_column(con, "user_predictions", "time_status", "TEXT")
    _ensure_column(con, "user_predictions", "utc_offset", "TEXT")
    _ensure_column(con, "user_predictions", "timezone", "TEXT")
    _ensure_column(con, "user_predictions", "time_source", "TEXT")
    _ensure_column(con, "user_predictions", "time_window", "TEXT")
    _ensure_column(con, "user_predictions", "estimated_target_time_eat", "TEXT")

    con.execute("""
    CREATE TABLE IF NOT EXISTS prediction_supports (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      user_id TEXT NOT NULL,
      season TEXT NOT NULL,
      matchday TEXT NOT NULL,
      prediction_key TEXT NOT NULL,
      strategy_family TEXT NOT NULL,
      rule_id TEXT NOT NULL,
      league TEXT NOT NULL,
      target_home TEXT NOT NULL,
      target_away TEXT NOT NULL,
      market TEXT NOT NULL,
      historical_win_rate REAL,
      baseline REAL,
      edge_pp REAL,
      positive_seasons TEXT,
      outcome TEXT NOT NULL DEFAULT 'PENDING',
      created_at TEXT NOT NULL,
      graded_at TEXT,
      UNIQUE(user_id, season, matchday, prediction_key, strategy_family, rule_id)
    )
    """)

    _ensure_column(con, "prediction_supports", "estimated_target_time_eat", "TEXT")
    _ensure_column(con, "prediction_supports", "time_window", "TEXT")
    _ensure_column(con, "prediction_supports", "time_source", "TEXT")
    _ensure_column(con, "prediction_supports", "timezone", "TEXT")
    _ensure_column(con, "prediction_supports", "utc_offset", "TEXT")
    _ensure_column(con, "prediction_supports", "time_status", "TEXT")
    _ensure_column(con, "prediction_supports", "time_historical_wins", "INTEGER")
    _ensure_column(con, "prediction_supports", "time_historical_tests", "INTEGER")
    _ensure_column(con, "prediction_supports", "time_historical_rate", "REAL")

    con.execute("""
    CREATE TABLE IF NOT EXISTS round_cache (
      round_id TEXT PRIMARY KEY,
      season_id TEXT,
      matchday INTEGER,
      payload_json TEXT NOT NULL,
      settled INTEGER NOT NULL DEFAULT 0,
      updated_epoch REAL NOT NULL
    )
    """)
    con.commit()
    return con


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _prediction_key(p: dict[str, Any]) -> str:
    return "|".join([
        str(p.get("league") or ""),
        str(p.get("selected_team") or ""),
        str(p.get("target_position") or ""),
        str(p.get("target_home") or ""),
        str(p.get("target_away") or ""),
        str(p.get("expected") or "Over 2.5 FT"),
    ])


def save_user_prediction_batch(user_id: str, result: dict[str, Any]):
    con = connect()
    season = str(result.get("season"))
    matchday = str(result.get("next_matchday"))
    now = _utc_now()
    predictions = result.get("predictions", [])

    con.execute("""
    INSERT INTO user_prediction_batches
      (user_id, season, matchday, target_round_id, candidate_count, checked_at,
       round_open_utc, round_close_utc)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ON CONFLICT(user_id, season, matchday) DO UPDATE SET
      target_round_id=excluded.target_round_id,
      candidate_count=excluded.candidate_count,
      checked_at=excluded.checked_at,
      round_open_utc=COALESCE(excluded.round_open_utc,user_prediction_batches.round_open_utc),
      round_close_utc=COALESCE(excluded.round_close_utc,user_prediction_batches.round_close_utc)
    """, (
        user_id, season, matchday, result.get("next_round_id"),
        len(predictions), now,
        result.get("next_round_open_utc"),result.get("next_round_close_utc"),
    ))

    for p in predictions:
        prediction_key = _prediction_key(p)
        con.execute("""
        INSERT INTO user_predictions
          (user_id, season, matchday, target_round_id, prediction_key, league,
           selected_team, target_position, target_home, target_away, confidence,
           alignment, recent_wins, recent_tests, expected, supports_json,
           estimated_target_time_eat, time_window, time_source, timezone, utc_offset,
           time_status, time_historical_wins, time_historical_tests,
           time_historical_rate, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(user_id, season, matchday, prediction_key) DO UPDATE SET
          target_round_id=excluded.target_round_id,
          selected_team=excluded.selected_team,
          target_position=excluded.target_position,
          target_home=excluded.target_home,
          target_away=excluded.target_away,
          confidence=excluded.confidence,
          alignment=excluded.alignment,
          recent_wins=excluded.recent_wins,
          recent_tests=excluded.recent_tests,
          expected=excluded.expected,
          supports_json=excluded.supports_json,
          estimated_target_time_eat=excluded.estimated_target_time_eat,
          time_window=excluded.time_window,
          time_source=excluded.time_source,
          timezone=excluded.timezone,
          utc_offset=excluded.utc_offset,
          time_status=excluded.time_status,
          time_historical_wins=excluded.time_historical_wins,
          time_historical_tests=excluded.time_historical_tests,
          time_historical_rate=excluded.time_historical_rate
        """, (
            user_id, season, matchday, result.get("next_round_id"),
            prediction_key, p.get("league"), p.get("selected_team"),
            p.get("target_position"), p.get("target_home"), p.get("target_away"),
            p.get("confidence"), p.get("alignment"), p.get("recent_wins"),
            p.get("recent_tests"), p.get("expected") or "Over 2.5 FT",
            json.dumps(p.get("supports") or [], separators=(",", ":")),
            p.get("estimated_target_time_eat"), p.get("time_window"),
            p.get("time_source"), p.get("timezone"), p.get("utc_offset"),
            p.get("time_status"), p.get("time_historical_wins"),
            p.get("time_historical_tests"), p.get("time_historical_rate"), now,
        ))

        for support in p.get("supports") or []:
            family = str(support.get("strategy_family") or "Pattern 1")
            rule_id = str(support.get("rule_id") or support.get("strategy_id") or "")
            if not rule_id:
                continue
            con.execute("""
            INSERT INTO prediction_supports
              (user_id, season, matchday, prediction_key, strategy_family, rule_id,
               league, target_home, target_away, market, historical_win_rate,
               baseline, edge_pp, positive_seasons,
               estimated_target_time_eat, time_window, time_source, timezone,
               utc_offset, time_status, time_historical_wins,
               time_historical_tests, time_historical_rate, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(user_id, season, matchday, prediction_key, strategy_family, rule_id)
            DO UPDATE SET
              league=excluded.league,
              target_home=excluded.target_home,
              target_away=excluded.target_away,
              market=excluded.market,
              historical_win_rate=excluded.historical_win_rate,
              baseline=excluded.baseline,
              edge_pp=excluded.edge_pp,
              positive_seasons=excluded.positive_seasons,
              estimated_target_time_eat=excluded.estimated_target_time_eat,
              time_window=excluded.time_window,
              time_source=excluded.time_source,
              timezone=excluded.timezone,
              utc_offset=excluded.utc_offset,
              time_status=excluded.time_status,
              time_historical_wins=excluded.time_historical_wins,
              time_historical_tests=excluded.time_historical_tests,
              time_historical_rate=excluded.time_historical_rate
            """, (
                user_id, season, matchday, prediction_key, family, rule_id,
                p.get("league"), p.get("target_home"), p.get("target_away"),
                p.get("expected") or "Over 2.5 FT",
                support.get("historical_win_rate"), support.get("baseline"),
                support.get("edge_pp"), support.get("positive_seasons"),
                support.get("estimated_target_time_eat"), support.get("time_window"),
                support.get("time_source"), support.get("timezone"),
                support.get("utc_offset"), support.get("time_status"),
                support.get("time_historical_wins"),
                support.get("time_historical_tests"),
                support.get("time_historical_rate"), now,
            ))

    con.commit()
    con.close()


def save_pattern_combo(user_id: str, report: dict, choices: list[dict]) -> int:
    """Store verified Pattern Test picks in the existing personal prediction ledger.

    The caller must be authenticated and submit a currently completed report's
    actual next-round eligible markets. One row per fixture/market; writes are
    atomic and do not overwrite an existing predictor-generated selection.
    """
    from datetime import datetime, timezone
    if not report or not report.get("next_matchday") or not report.get("next_round_id"):
        raise ValueError("No confirmed next-round fixture is available.")
    if not 1 <= len(choices) <= 30:
        raise ValueError("Select between 1 and 30 markets.")
    end=report.get("next_round_close_utc")
    if not end or datetime.fromisoformat(end).astimezone(timezone.utc) <= datetime.now(timezone.utc):
        raise ValueError("This matchday has expired. Refresh the pattern hunt.")
    season=str(report["current_season"]); md=str(report["next_matchday"])
    available={}
    for league in report.get("leagues",[]):
        for item in league.get("prediction",[]):
            for market in item.get("markets",[]):
                if (market.get("past_rate",0)<.50 or market.get("current_rate",0)<.50
                        or max(market.get("past_rate",0),market.get("current_rate",0))<.60):
                    continue
                key=(league["league"],item["home"],item["away"],int(item["position"]),market["market"])
                available[key]=(item,market)
    records=[]; seen=set()
    for choice in choices:
        if str(choice.get("season"))!=season or str(choice.get("matchday"))!=md:
            raise ValueError("Outdated combo selection; refresh Pattern Test.")
        key=(choice.get("league"),choice.get("home"),choice.get("away"),
             int(choice.get("position",0)),choice.get("market"))
        if key not in available:
            raise ValueError("That fixture/market is not an eligible Pattern Test selection.")
        if key in seen: raise ValueError("The same fixture and market was selected twice.")
        seen.add(key)
        item,market=available[key]
        records.append((item,market,key))
    now=_utc_now()
    con=connect()
    try:
        con.execute("BEGIN IMMEDIATE")
        con.execute("""
          INSERT INTO user_prediction_batches
            (user_id,season,matchday,target_round_id,candidate_count,checked_at,
             round_open_utc,round_close_utc)
          VALUES(?,?,?,?,?,?,?,?)
          ON CONFLICT(user_id,season,matchday) DO UPDATE SET
            target_round_id=COALESCE(user_prediction_batches.target_round_id,excluded.target_round_id),
            round_open_utc=COALESCE(user_prediction_batches.round_open_utc,excluded.round_open_utc),
            round_close_utc=COALESCE(user_prediction_batches.round_close_utc,excluded.round_close_utc)
        """,(user_id,season,md,str(report["next_round_id"]),0,now,
             report.get("next_round_open_utc"),end))
        inserted=0
        for item,market,key in records:
            prediction={
                "league":key[0],"selected_team":None,"target_position":key[3],
                "target_home":key[1],"target_away":key[2],
                "expected":market["selection"],
            }
            pkey=_prediction_key(prediction)
            cur=con.execute("""
                INSERT INTO user_predictions
                (user_id,season,matchday,target_round_id,prediction_key,
                 league,target_position,target_home,target_away,expected,
                 alignment,outcome,selected,selected_at,created_at)
                VALUES(?,?,?,?,?,?,?,?,?,?,'PATTERN_TEST','PENDING',1,?,?)
                ON CONFLICT(user_id,season,matchday,prediction_key)
                DO UPDATE SET selected=1,
                  selected_at=COALESCE(user_predictions.selected_at,excluded.selected_at)
                WHERE user_predictions.outcome='PENDING'
            """,(user_id,season,md,str(report["next_round_id"]),pkey,
                 key[0],key[3],key[1],key[2],market["selection"],now,now))
            inserted+=cur.rowcount
        con.commit()
        return inserted
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()


def vip_current_combo_keys(user_id: str, season: str, matchday: int) -> list[list[str]]:
    """Read only this authenticated user's selected, still-pending picks."""
    con=connect()
    try:
        return [[str(r["league"]),str(r["target_home"]),str(r["target_away"]),
                 str(r["expected"])] for r in con.execute("""
          SELECT league,target_home,target_away,expected FROM user_predictions
          WHERE user_id=? AND season=? AND matchday=? AND selected=1
            AND outcome='PENDING'
          ORDER BY id
        """,(user_id,str(season),str(matchday))).fetchall()]
    finally:
        con.close()


def save_vip_market_selection(user_id: str, snapshot: dict, selected_pick: dict,
                              selected: bool) -> bool:
    """Atomically upsert a VERIFIED prepared pick in the user's existing Combo.

    The caller validates the pick against the current unexpired shared snapshot.
    Never overwrite a graded selection or delete the user's previous history.
    """
    season=str(snapshot["season"])
    md=str(snapshot["next_matchday"])
    now=_utc_now()
    con=connect()
    try:
        con.execute("BEGIN IMMEDIATE")
        con.execute("""
          INSERT INTO user_prediction_batches
            (user_id,season,matchday,target_round_id,candidate_count,
             checked_at,round_open_utc,round_close_utc)
          VALUES(?,?,?,?,?,?,?,?)
          ON CONFLICT(user_id,season,matchday) DO UPDATE SET
            target_round_id=excluded.target_round_id,
            candidate_count=MAX(user_prediction_batches.candidate_count,excluded.candidate_count),
            round_open_utc=COALESCE(excluded.round_open_utc,user_prediction_batches.round_open_utc),
            round_close_utc=COALESCE(excluded.round_close_utc,user_prediction_batches.round_close_utc)
        """,(user_id,season,md,str(snapshot["next_round_id"]),
             len(snapshot.get("predictions") or []),now,
             snapshot.get("next_round_open_utc"),snapshot.get("next_round_close_utc")))
        key=_prediction_key(selected_pick)
        p=selected_pick
        con.execute("""
          INSERT INTO user_predictions
            (user_id,season,matchday,target_round_id,prediction_key,league,
             selected_team,target_position,target_home,target_away,confidence,
             alignment,expected,supports_json,selected,selected_at,created_at)
          VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
          ON CONFLICT(user_id,season,matchday,prediction_key) DO NOTHING
        """,(user_id,season,md,str(snapshot["next_round_id"]),key,
             p["league"],p.get("selected_team"),p.get("target_position"),
             p["target_home"],p["target_away"],p.get("confidence"),
             "PATTERN_TEST" if p.get("research_status")=="adaptive-forward" else "MODEL",
             p["expected"],json.dumps(p.get("supports") or [],separators=(",",":")),
             0,None,now))
        changed=con.execute("""
          UPDATE user_predictions SET selected=?,selected_at=?
          WHERE user_id=? AND season=? AND matchday=? AND prediction_key=?
            AND outcome='PENDING'
        """,(int(bool(selected)),now if selected else None,user_id,season,md,key)).rowcount
        if not changed:
            con.rollback()
            return False
        con.commit()
        return True
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()


def pending_pattern_combo_rounds(user_id: str) -> list[tuple[str, int]]:
    con=connect()
    try:
        return [(str(r["season"]),int(r["matchday"])) for r in con.execute("""
            SELECT DISTINCT season,matchday FROM user_predictions
            WHERE user_id=? AND selected=1 AND outcome='PENDING'
              AND alignment='PATTERN_TEST'
            ORDER BY id DESC LIMIT 20
        """,(user_id,)).fetchall()]
    finally: con.close()


def set_prediction_selected(
    user_id: str,
    season: str,
    matchday: str,
    league: str,
    target_home: str,
    target_away: str,
    expected: str,
    selected: bool,
) -> bool:
    """Only modify a pending pick in the latest checked matchday.

    Prevent backfilling winners after results are known or rewriting graded
    historical selection records. Returns False when a pick is not editable.
    """
    con = connect()
    cur = con.execute("""
      UPDATE user_predictions
      SET selected=?,selected_at=?
      WHERE user_id=? AND season=? AND matchday=? AND league=?
        AND target_home=? AND target_away=? AND expected=?
        AND outcome='PENDING'
        AND EXISTS (
          SELECT 1 FROM user_prediction_batches b
          WHERE b.user_id=user_predictions.user_id
            AND b.season=user_predictions.season
            AND b.matchday=user_predictions.matchday
            AND b.id=(
              SELECT MAX(id) FROM user_prediction_batches WHERE user_id=?
            )
        )
    """, (
        1 if selected else 0, _utc_now() if selected else None,
        str(user_id), str(season), str(matchday), str(league),
        str(target_home), str(target_away), str(expected), str(user_id),
    ))
    con.commit()
    changed = cur.rowcount > 0
    con.close()
    return changed


def _result_side(home: int, away: int) -> str:
    if home > away:
        return "HOME"
    if home < away:
        return "AWAY"
    return "DRAW"


def _grade_market(expected: str, fixture: dict[str, Any]) -> bool | None:
    """Grade supported public market labels without exposing strategy internals.

    This prepares v0.3 for future approved strategies across Overs, Unders,
    BTTS, 1X2, Draws and HT/FT. Unknown labels stay pending instead of being
    incorrectly graded.
    """
    import re

    label = " ".join(str(expected or "").strip().upper().split())
    ht_home = fixture.get("ht_home")
    ht_away = fixture.get("ht_away")
    ft_home = fixture.get("ft_home")
    ft_away = fixture.get("ft_away")

    if not isinstance(ft_home, int) or not isinstance(ft_away, int):
        return None

    ft_total = ft_home + ft_away

    m = re.search(r"\b(OVER|UNDER)\s+(\d+(?:\.5)?)\s*(?:FT)?\b", label)
    if m:
        side, threshold = m.group(1), float(m.group(2))
        return ft_total > threshold if side == "OVER" else ft_total < threshold

    if "BTTS" in label:
        yes = ("YES" in label) or label.endswith("BTTS")
        no = "NO" in label
        if yes and not no:
            return ft_home > 0 and ft_away > 0
        if no:
            return not (ft_home > 0 and ft_away > 0)

    ft_side = _result_side(ft_home, ft_away)

    if label in {"HOME WIN", "HOME FT", "1", "FT HOME"}:
        return ft_side == "HOME"
    if label in {"AWAY WIN", "AWAY FT", "2", "FT AWAY"}:
        return ft_side == "AWAY"
    if label in {"DRAW", "FT DRAW", "FULL-TIME DRAW", "FULL TIME DRAW", "X"}:
        return ft_side == "DRAW"
    # Double Chance is not the 1X2 market at the bookmaker: these are
    # independently priced 1X/X2/12 outcomes, graded against full-time scores.
    if label == "1X":
        return ft_side in {"HOME", "DRAW"}
    if label == "X2":
        return ft_side in {"DRAW", "AWAY"}
    if label == "12":
        return ft_side in {"HOME", "AWAY"}

    if label in {"HT DRAW", "HALF-TIME DRAW", "HALF TIME DRAW"}:
        if not isinstance(ht_home, int) or not isinstance(ht_away, int):
            return None
        return ht_home == ht_away

    # HT/FT labels accepted in either form:
    # "HT/FT DRAW/HOME" or "DRAW/HOME HT/FT".
    if "HT/FT" in label or "HT FT" in label:
        if not isinstance(ht_home, int) or not isinstance(ht_away, int):
            return None
        cleaned = label.replace("HT/FT", " ").replace("HT FT", " ")
        tokens = re.findall(r"\b(HOME|DRAW|AWAY)\b", cleaned)
        if len(tokens) >= 2:
            return _result_side(ht_home, ht_away) == tokens[0] and ft_side == tokens[1]

    return None


def grade_user_predictions(user_id: str, completed_rounds: list[dict[str, Any]]) -> int:
    lookup: dict[tuple[str, str], dict[str, list[dict[str, Any]]]] = {}
    for item in completed_rounds or []:
        lookup[(str(item.get("season")), str(item.get("matchday")))] = item.get("leagues") or {}

    if not lookup:
        return 0

    con = connect()
    rows = con.execute(
        "SELECT * FROM user_predictions WHERE user_id=? AND outcome='PENDING'",
        (user_id,),
    ).fetchall()

    graded = 0
    now = _utc_now()
    for row in rows:
        leagues = lookup.get((str(row["season"]), str(row["matchday"])))
        if not leagues:
            continue

        fixtures = leagues.get(row["league"]) or []
        fixture = next((
            x for x in fixtures
            if x.get("home") == row["target_home"]
            and x.get("away") == row["target_away"]
        ), None)
        if not fixture:
            continue

        ft_home = fixture.get("ft_home")
        ft_away = fixture.get("ft_away")
        if not isinstance(ft_home, int) or not isinstance(ft_away, int):
            continue

        graded_value = _grade_market(row["expected"], fixture)
        if graded_value is None:
            continue

        ht_home = fixture.get("ht_home")
        ht_away = fixture.get("ht_away")
        outcome = "WON" if graded_value else "LOST"
        con.execute("""
        UPDATE user_predictions
        SET outcome=?, ht_home=?, ht_away=?, ft_home=?, ft_away=?, graded_at=?
        WHERE id=?
        """, (
            outcome,
            ht_home if isinstance(ht_home, int) else None,
            ht_away if isinstance(ht_away, int) else None,
            ft_home, ft_away, now, row["id"],
        ))
        con.execute("""
        UPDATE prediction_supports
        SET outcome=?, graded_at=?
        WHERE user_id=? AND season=? AND matchday=? AND prediction_key=?
        """, (
            outcome, now, user_id, str(row["season"]), str(row["matchday"]),
            str(row["prediction_key"]),
        ))
        graded += 1

    con.commit()
    con.close()
    return graded


_CATEGORY_SQL = {
    "overs": "UPPER(expected) LIKE '%OVER%'",
    "unders": "UPPER(expected) LIKE '%UNDER%'",
    "btts": "UPPER(expected) LIKE '%BTTS%'",
    "wins": "(UPPER(expected) LIKE '%HOME WIN%' OR UPPER(expected) LIKE '%AWAY WIN%' OR UPPER(expected) IN ('HOME','AWAY','1','X','2','1X','X2','12','DRAW','FT DRAW','FULL-TIME DRAW','FULL TIME DRAW'))",
}


def _category_sql(category: str | None) -> str:
    if category is None:
        return "1=1"
    if category not in _CATEGORY_SQL:
        raise ValueError("Unknown prediction category.")
    return _CATEGORY_SQL[category]


def _batch_predictions(con, user_id: str, season: str, matchday: str, category: str | None = None):
    rows = con.execute(f"""
      SELECT league, selected_team, target_position, target_home, target_away,
             confidence, alignment, recent_wins, recent_tests, expected,
             outcome, ht_home, ht_away, ft_home, ft_away, graded_at, created_at,
             supports_json, selected, estimated_target_time_eat, time_window,
             time_source, timezone, utc_offset, time_status,
             time_historical_wins, time_historical_tests, time_historical_rate
      FROM user_predictions
      WHERE user_id=? AND season=? AND matchday=? AND ({_category_sql(category)})
      ORDER BY confidence DESC, league, id
    """, (user_id, season, matchday)).fetchall()
    out = []
    for r in rows:
        item = dict(r)
        raw = item.pop("supports_json", None)
        try:
            item["supports"] = json.loads(raw) if raw else []
        except Exception:
            item["supports"] = []
        out.append(item)
    return out


def get_user_history(user_id: str, limit_batches: int = 6, category: str | None = None) -> dict[str, Any]:
    con = connect()

    filter_sql = _category_sql(category)
    totals = con.execute(f"""
      SELECT
        COUNT(*) AS total,
        SUM(CASE WHEN outcome='WON' THEN 1 ELSE 0 END) AS wins,
        SUM(CASE WHEN outcome='LOST' THEN 1 ELSE 0 END) AS losses,
        SUM(CASE WHEN outcome='PENDING' THEN 1 ELSE 0 END) AS pending
      FROM user_predictions WHERE user_id=? AND ({filter_sql})
    """, (user_id,)).fetchone()

    selected_totals = con.execute(f"""
      SELECT
        SUM(CASE WHEN outcome='WON' THEN 1 ELSE 0 END) AS wins,
        SUM(CASE WHEN outcome='LOST' THEN 1 ELSE 0 END) AS losses,
        SUM(CASE WHEN outcome='PENDING' THEN 1 ELSE 0 END) AS pending
      FROM user_predictions WHERE user_id=? AND selected=1 AND ({filter_sql})
    """, (user_id,)).fetchone()

    batch_rows = con.execute(f"""
      SELECT b.season, b.matchday, b.target_round_id, b.candidate_count, b.checked_at
      FROM user_prediction_batches b
      WHERE b.user_id=?
        AND (? IS NULL OR EXISTS (
          SELECT 1 FROM user_predictions
          WHERE user_id=b.user_id AND season=b.season AND matchday=b.matchday
            AND ({filter_sql})
        ))
      ORDER BY b.id DESC
      LIMIT ?
    """, (user_id, category, max(1, min(limit_batches, 20)))).fetchall()

    batches = []
    for b in batch_rows:
        item = dict(b)
        preds = _batch_predictions(con, user_id, item["season"], item["matchday"], category)
        if category is not None:
            item["candidate_count"] = len(preds)
        wins = sum(p["outcome"] == "WON" for p in preds)
        losses = sum(p["outcome"] == "LOST" for p in preds)
        pending = sum(p["outcome"] == "PENDING" for p in preds)
        graded = wins + losses
        item.update({
            "predictions": preds,
            "wins": wins,
            "losses": losses,
            "pending": pending,
            "graded": graded,
            "win_rate": (wins / graded) if graded else None,
        })
        batches.append(item)

    market_rows = con.execute(f"""
      SELECT expected,
             SUM(CASE WHEN outcome='WON' THEN 1 ELSE 0 END) AS wins,
             SUM(CASE WHEN outcome='LOST' THEN 1 ELSE 0 END) AS losses,
             SUM(CASE WHEN outcome='PENDING' THEN 1 ELSE 0 END) AS pending
      FROM user_predictions
      WHERE user_id=? AND ({filter_sql})
      GROUP BY expected
      ORDER BY expected
    """, (user_id,)).fetchall()

    by_market = []
    for row in market_rows:
        mw = int(row["wins"] or 0)
        ml = int(row["losses"] or 0)
        mp = int(row["pending"] or 0)
        mg = mw + ml
        by_market.append({
            "market": row["expected"],
            "wins": mw,
            "losses": ml,
            "pending": mp,
            "graded": mg,
            "win_rate": (mw / mg) if mg else None,
        })

    family_market_rows = con.execute("""
      WITH family_picks AS (
        SELECT DISTINCT user_id, season, matchday, prediction_key,
               strategy_family, market, outcome
        FROM prediction_supports
        WHERE user_id=?
      )
      SELECT strategy_family, market,
             SUM(CASE WHEN outcome='WON' THEN 1 ELSE 0 END) AS wins,
             SUM(CASE WHEN outcome='LOST' THEN 1 ELSE 0 END) AS losses,
             SUM(CASE WHEN outcome='PENDING' THEN 1 ELSE 0 END) AS pending
      FROM family_picks
      GROUP BY strategy_family, market
      ORDER BY strategy_family, market
    """, (user_id,)).fetchall()

    by_family_market = []
    for row in family_market_rows:
        fw = int(row["wins"] or 0)
        fl = int(row["losses"] or 0)
        fp = int(row["pending"] or 0)
        fg = fw + fl
        by_family_market.append({
            "strategy_family": row["strategy_family"],
            "market": row["market"],
            "wins": fw,
            "losses": fl,
            "pending": fp,
            "graded": fg,
            "win_rate": (fw / fg) if fg else None,
        })

    rule_rows = con.execute("""
      SELECT strategy_family, rule_id, league, market,
             COUNT(*) AS predictions,
             SUM(CASE WHEN outcome='WON' THEN 1 ELSE 0 END) AS wins,
             SUM(CASE WHEN outcome='LOST' THEN 1 ELSE 0 END) AS losses,
             SUM(CASE WHEN outcome='PENDING' THEN 1 ELSE 0 END) AS pending,
             MAX(historical_win_rate) AS historical_win_rate,
             MAX(edge_pp) AS edge_pp
      FROM prediction_supports
      WHERE user_id=?
      GROUP BY strategy_family, rule_id, league, market
      ORDER BY strategy_family, rule_id
    """, (user_id,)).fetchall()

    by_rule_internal = []
    for row in rule_rows:
        item = dict(row)
        graded_count = int(item["wins"] or 0) + int(item["losses"] or 0)
        item["live_win_rate"] = (
            int(item["wins"] or 0) / graded_count if graded_count else None
        )
        by_rule_internal.append(item)

    time_rows = con.execute("""
      SELECT strategy_family, rule_id, league, market, time_window,
             COUNT(*) AS predictions,
             SUM(CASE WHEN outcome='WON' THEN 1 ELSE 0 END) AS wins,
             SUM(CASE WHEN outcome='LOST' THEN 1 ELSE 0 END) AS losses,
             SUM(CASE WHEN outcome='PENDING' THEN 1 ELSE 0 END) AS pending
      FROM prediction_supports
      WHERE user_id=? AND time_window IS NOT NULL
      GROUP BY strategy_family, rule_id, league, market, time_window
      ORDER BY strategy_family, rule_id, time_window
    """, (user_id,)).fetchall()

    by_rule_time_internal = []
    for row in time_rows:
        item = dict(row)
        graded_count = int(item["wins"] or 0) + int(item["losses"] or 0)
        item["live_win_rate"] = (
            int(item["wins"] or 0) / graded_count if graded_count else None
        )
        item["sample_status"] = (
            "stronger evidence" if graded_count >= 50
            else "usable" if graded_count >= 30
            else "provisional" if graded_count >= 20
            else "early"
        )
        by_rule_time_internal.append(item)

    con.close()

    wins = int(totals["wins"] or 0)
    losses = int(totals["losses"] or 0)
    pending = int(totals["pending"] or 0)
    graded = wins + losses
    sw = int(selected_totals["wins"] or 0)
    sl = int(selected_totals["losses"] or 0)
    sp = int(selected_totals["pending"] or 0)
    sg = sw + sl

    selected_results = [
        p for b in batches for p in b["predictions"]
        if p.get("selected") and p.get("outcome") in ("WON", "LOST")
    ][:20]
    selected_batches = [
        b for b in batches if any(p.get("selected") for p in b["predictions"])
    ]
    last_completed_selected_batch = next((
        b for b in selected_batches
        if all(p.get("outcome") != "PENDING" for p in b["predictions"] if p.get("selected"))
    ), None)

    history = []
    for b in batches:
        chosen = [p for p in b["predictions"] if p.get("selected")]
        bw = sum(p["outcome"] == "WON" for p in chosen)
        bl = sum(p["outcome"] == "LOST" for p in chosen)
        bp = sum(p["outcome"] == "PENDING" for p in chosen)
        history.append({
            "matchday": b["matchday"], "season": b["season"],
            "wins": bw, "losses": bl, "pending": bp,
            "win_rate": bw / (bw + bl) if bw + bl else None,
        })

    last_completed_batch = next(
        (
            b for b in batches
            if b.get("predictions")
            and b.get("graded", 0) > 0
            and b.get("pending", 0) == 0
        ),
        None,
    )

    return {
        "overall": {
            "wins": wins,
            "losses": losses,
            "pending": pending,
            "graded": graded,
            "win_rate": (wins / graded) if graded else None,
        },
        "last_batch": batches[0] if batches else None,
        "last_completed_batch": last_completed_batch,
        "selected_overall": {
            "wins": sw, "losses": sl, "pending": sp, "graded": sg,
            "win_rate": sw / sg if sg else None,
        },
        "selected_results": selected_results,
        "last_selected_batch": selected_batches[0] if selected_batches else None,
        "last_completed_selected_batch": last_completed_selected_batch,
        "history": history,
        "by_market": by_market,
        "by_family_market": by_family_market,
        "by_rule_internal": by_rule_internal,
        "by_rule_time_internal": by_rule_time_internal,
        "recent_batches": batches,
    }


def get_cached_round(
    round_id: str,
    require_settled: bool = False,
    max_age_seconds: int | None = None,
):
    con = connect()
    row = con.execute(
        "SELECT payload_json, settled, updated_epoch FROM round_cache WHERE round_id=?",
        (str(round_id),),
    ).fetchone()
    con.close()

    if not row:
        return None
    if require_settled and not bool(row["settled"]):
        return None
    if max_age_seconds is not None and time.time() - float(row["updated_epoch"]) > max_age_seconds:
        return None

    try:
        return json.loads(row["payload_json"])
    except Exception:
        return None


def save_cached_round(
    round_id: str,
    season_id: str,
    matchday: int,
    payload: Any,
    settled: bool,
):
    con = connect()
    con.execute("""
    INSERT INTO round_cache
      (round_id, season_id, matchday, payload_json, settled, updated_epoch)
    VALUES (?, ?, ?, ?, ?, ?)
    ON CONFLICT(round_id) DO UPDATE SET
      season_id=excluded.season_id,
      matchday=excluded.matchday,
      payload_json=excluded.payload_json,
      settled=MAX(round_cache.settled, excluded.settled),
      updated_epoch=excluded.updated_epoch
    """, (
        str(round_id), str(season_id), int(matchday),
        json.dumps(payload, separators=(",", ":")),
        1 if settled else 0, time.time(),
    ))
    con.commit()
    con.close()
