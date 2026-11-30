"""One shared, capped BPV prediction producer.

The producer performs the expensive provider operation once per cycle. Users
press Check to read the prepared record; no user request drives Selenium.
Uses the existing SQLite volume and never saves per-user selections.
"""
from __future__ import annotations

import json
import os
import threading
import time
from datetime import datetime, timezone

from .db import connect

_LOCK = threading.Lock()
_STARTED = False
_STATE = {"status":"starting", "checked_at":None, "error":None}
# Prepare once per verified round, close to the NEXT actual round boundary.
# Do not run a costly provider scan once per user or on a busy fixed timer.
RETRY_SECONDS = max(20, int(os.getenv("BPV_PREPARE_RETRY_SECONDS","30")))
ROUND_GUARD_SECONDS = 2
MAX_SLEEP_SECONDS = 300


def seconds_until_next_check(close_utc, now=None):
    """Wait until the actual round closes; on unavailable data retry boundedly."""
    if not close_utc:
        return RETRY_SECONDS
    now=time.time() if now is None else float(now)
    try:
        close_epoch=datetime.fromisoformat(str(close_utc).replace("Z","+00:00")).timestamp()
    except (ValueError,TypeError):
        return RETRY_SECONDS
    left=close_epoch + ROUND_GUARD_SECONDS - now
    # A provider may still be settling; avoid tight loops if close has passed.
    return min(MAX_SLEEP_SECONDS,max(ROUND_GUARD_SECONDS,left)) if left>0 else RETRY_SECONDS



def _schema(con):
    con.execute("""
      CREATE TABLE IF NOT EXISTS prepared_market_snapshot (
        key TEXT PRIMARY KEY,
        season TEXT NOT NULL,
        matchday INTEGER NOT NULL,
        round_id TEXT NOT NULL,
        close_utc TEXT,
        prepared_epoch REAL NOT NULL,
        payload_json TEXT NOT NULL
      )
    """)


def save_snapshot(context, predictions, experimental_predictions=None, adaptive_summary=None):
    season=str(context["season"])
    matchday=int(context["next_matchday"])
    round_id=str(context["next_round_id"])
    if not season or not round_id or round_id=="None":
        raise ValueError("Missing verified target round")
    close=context.get("next_round_close_utc")
    if not close:
        raise ValueError("Missing verified target close time")
    try:
        close_epoch=datetime.fromisoformat(str(close).replace("Z","+00:00")).timestamp()
    except (ValueError,TypeError) as exc:
        raise ValueError("Invalid target close time") from exc
    if close_epoch <= time.time():
        raise ValueError("Target betting window has already closed")
    # Do not store provider responses, personal accounts, private credentials,
    # or past season fixture archives in this small shared snapshot.
    payload={
      "season":season,"next_matchday":matchday,
      "latest_completed_matchday":context.get("latest_completed_matchday"),
      "next_round_id":round_id,
      "next_round_open_utc":context.get("next_round_open_utc"),
      "next_round_close_utc":close,
      "next_target":context.get("next_target") or {},
      "predictions":predictions,
      "experimental_predictions":experimental_predictions or [],
      "adaptive_monitor_summary":adaptive_summary or {"status":"NOT_YET_MONITORED"},
      "double_chance_research":context.get("double_chance_research") or [],
      "prepared_at_utc":datetime.now(timezone.utc).isoformat(),
    }
    serialized=json.dumps(payload,ensure_ascii=False,allow_nan=False,default=str)
    con=connect()
    try:
        _schema(con)
        con.execute("""
          INSERT INTO prepared_market_snapshot
            (key,season,matchday,round_id,close_utc,prepared_epoch,payload_json)
          VALUES ('latest',?,?,?,?,?,?)
          ON CONFLICT(key) DO UPDATE SET
            season=excluded.season,matchday=excluded.matchday,
            round_id=excluded.round_id,close_utc=excluded.close_utc,
            prepared_epoch=excluded.prepared_epoch,payload_json=excluded.payload_json
        """,(season,matchday,round_id,close,time.time(),serialized))
        con.commit()
    finally:
        con.close()
    return payload


def load_snapshot(now=None):
    now=time.time() if now is None else float(now)
    con=connect()
    try:
        _schema(con)
        row=con.execute("SELECT close_utc,payload_json FROM prepared_market_snapshot WHERE key='latest'").fetchone()
    finally:
        con.close()
    if row is None:
        return None
    try:
        close_epoch=datetime.fromisoformat(str(row["close_utc"]).replace("Z","+00:00")).timestamp()
        if now>=close_epoch:
            return None
        result=json.loads(row["payload_json"])
        if not result.get("next_round_id") or not result.get("next_matchday"):
            return None
        return result
    except (ValueError,TypeError,KeyError,json.JSONDecodeError):
        return None


def status():
    return dict(_STATE)


def _loop(feed):
    from .predictor import build_prediction
    from . import one_x_two_market
    while True:
        pause=RETRY_SECONDS
        try:
            context=feed.prediction_context()
            result=build_prediction(context)
            predictions=list(result.get("predictions") or [])
            # Learn on the provider's verified current season; use the new
            # Pattern Test regimes only after separately frozen prospective
            # observations have qualified. A failure never blocks legacy picks.
            try:
                from .adaptive_market_engine import advance
                predictions,regime_summary=advance(context,predictions)
            except Exception as exc:
                # A research monitor failure must not re-enable old Pattern 1/2
                # current-market signals. 1X2/DC are explicitly unaffected.
                from .adaptive_market_engine import _preserve_nonresearch_markets
                predictions=_preserve_nonresearch_markets(predictions)
                regime_summary={"status":"MONITOR_FAILED","error":type(exc).__name__}
                print("[BPV-ADAPTIVE] monitor error:",type(exc).__name__,flush=True)
            # Preserve E011 in a separate VIP-only field. Never mix into the
            # normal/free recommended markets, even in a shared cache.
            experiments=one_x_two_market.from_context(context)
            snapshot=save_snapshot(context,predictions,experiments,regime_summary)
            # Bounded source-only diagnostic; no user IDs, balances, passwords
            # or individual research fixtures in the runtime logs.
            sources={}
            for item in predictions:
                market=str(item.get("expected") or "").upper()
                if market.startswith("OVER "):category="overs"
                elif market.startswith("UNDER "):category="unders"
                elif market.startswith("BTTS "):category="btts"
                else:continue
                sources[category]=sources.get(category,0)+1
            print(
                "[BPV-PREPARED] season="+str(snapshot.get("season"))+
                " md="+str(snapshot.get("next_matchday"))+
                " source="+str(regime_summary.get("pattern_test_selection_source","unknown"))+
                " admin_candidates="+str(regime_summary.get("admin_candidate_count",0))+
                " overs="+str(sources.get("overs",0))+
                " unders="+str(sources.get("unders",0))+
                " btts="+str(sources.get("btts",0)),
                flush=True
            )
            _STATE.update(status="ready",checked_at=time.time(),error=None)
            pause=seconds_until_next_check(snapshot["next_round_close_utc"])
        except Exception as exc:
            # Keep the previous cache only until its verified close time.
            _STATE.update(status="updating",checked_at=time.time(),error=type(exc).__name__)
            print("[BPV-PREPARED] refresh unavailable:",type(exc).__name__,flush=True)
        # A successful round sleeps until its real close, rather than leaving
        # an arbitrary five-minute blind spot after each season matchday.
        # Failed/unavailable rounds retry at a bounded cadence, not per click.
        time.sleep(pause)


def start(feed):
    global _STARTED
    with _LOCK:
        if _STARTED:
            return False
        _STARTED=True
    threading.Thread(target=_loop,args=(feed,),name="bpv-shared-prepared-market",daemon=True).start()
    return True
