"""Shared matchday snapshot does not invoke providers on individual checks."""
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from backend import db, prepared_markets


def context(close_in=180):
    now=datetime.now(timezone.utc)
    return {
        "season":"139777","next_matchday":14,"next_round_id":"round-14",
        "latest_completed_matchday":13,
        "next_round_open_utc":now.isoformat(),
        "next_round_close_utc":(now+timedelta(seconds=close_in)).isoformat(),
        "next_target":{"German":[{"home":"A","away":"B","position":1}]},
        "double_chance_research":[{"league":"English","selection":"12"}],
    }


class PreparedMarketTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.patch=patch.object(db,"DB",Path(self.temp.name)/"test.sqlite")
        self.patch.start()

    def tearDown(self):
        self.patch.stop()
        self.temp.cleanup()

    def test_collector_tracks_actual_round_boundary(self):
        now=datetime(2026,11,30,4,45,0,tzinfo=timezone.utc)
        close=(now+timedelta(seconds=70)).isoformat()
        self.assertEqual(prepared_markets.seconds_until_next_check(close,now.timestamp()),72)
        self.assertEqual(prepared_markets.seconds_until_next_check(close,now.timestamp()+400),
                         prepared_markets.RETRY_SECONDS)
        self.assertEqual(prepared_markets.seconds_until_next_check(None,now.timestamp()),
                         prepared_markets.RETRY_SECONDS)
        self.assertLessEqual(prepared_markets.seconds_until_next_check(
            (now+timedelta(hours=2)).isoformat(),now.timestamp()),
            prepared_markets.MAX_SLEEP_SECONDS)

    def test_background_collector_has_source_and_market_count_diagnostics(self):
        source=(Path(__file__).resolve().parents[1]/"backend"/"prepared_markets.py").read_text()
        self.assertIn("[BPV-PREPARED] season=",source)
        self.assertIn("pattern_test_selection_source",source)
        self.assertIn("admin_candidate_count",source)
        for market in ("overs","unders","btts"):
            self.assertIn('sources.get("'+market+'",0)',source)

    def test_read_prepared_without_provider_calls(self):
        self.assertIsNone(prepared_markets.load_snapshot())
        payload=prepared_markets.save_snapshot(context(),[{
            "league":"German","target_home":"A","target_away":"B",
            "expected":"Over 2.5 FT","top_historical_win_rate":0.75,
        }])
        self.assertEqual(payload["next_matchday"],14)
        saved=prepared_markets.load_snapshot()
        self.assertEqual(saved["experimental_predictions"],[])
        self.assertEqual(len(saved["predictions"]),1)
        self.assertEqual(saved["season"],"139777")
        self.assertEqual(saved["double_chance_research"][0]["selection"],"12")
        prepared_markets.save_snapshot(context(), [], [{"research_status":"experimental","expected":"12"}])
        isolated=prepared_markets.load_snapshot()
        self.assertEqual(isolated["predictions"],[])
        self.assertEqual(isolated["experimental_predictions"][0]["expected"],"12")

    def test_expired_matchday_not_served(self):
        prepared_markets.save_snapshot(context(close_in=60),[])
        self.assertIsNone(prepared_markets.load_snapshot(now=time.time()+65))

    def test_single_shared_row_replaces_old_round(self):
        prepared_markets.save_snapshot(context(),[])
        later=context()
        later["next_matchday"]=15
        later["next_round_id"]="round-15"
        prepared_markets.save_snapshot(later,[])
        dbcon=db.connect()
        try:
            self.assertEqual(dbcon.execute("SELECT COUNT(*) FROM prepared_market_snapshot").fetchone()[0],1)
        finally:
            dbcon.close()
        self.assertEqual(prepared_markets.load_snapshot()["next_matchday"],15)

    def test_reject_closed_or_missing_round(self):
        with self.assertRaises(ValueError):
            prepared_markets.save_snapshot(context(close_in=-30),[])
        bad=context()
        bad["next_round_id"]=None
        with self.assertRaises(ValueError):
            prepared_markets.save_snapshot(bad,[])


if __name__=="__main__":
    unittest.main()
