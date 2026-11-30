"""Forward-only Pattern Test promotion and temporary season storage."""
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from backend import db, adaptive_market_engine as adaptive


def _context(completed,season="139900"):
    played=[]
    for day in range(1,completed+1):
        # Illustrative scored fixtures; no network or fabricated real betPawa data.
        played.append({"English":[
            {"position":1,"home":"A","away":"B","ft_home":2,"ft_away":1},
            {"position":2,"home":"C","away":"D","ft_home":0,"ft_away":0},
        ]})
    target={"English":[
        {"position":1,"home":"A","away":"B"},
        {"position":2,"home":"C","away":"D"},
    ]}
    return {
        "season":season,
        "latest_completed_matchday":completed,
        "next_matchday":completed+1,
        "next_round_id":"round-"+str(completed+1),
        "next_round_close_utc":(datetime.now(timezone.utc)+timedelta(minutes=3)).isoformat(),
        "next_target":target,
        "strategy_rounds":played+[target],
        "strategy_target_index":len(played),
    }


class AdaptiveForwardTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.db_patch=patch.object(db,"DB",Path(self.temp.name)/"test.db")
        self.db_patch.start()
        self.values=[]
        for name,value in [
            ("MIN_TRAIN_MATCHDAYS",1),("MIN_TRAIN_EVENTS",1),
            ("MIN_FORWARD_MATCHDAYS",2),("MIN_FORWARD_EVENTS",2)]:
            p=patch.object(adaptive,name,value)
            p.start()
            self.values.append(p)
        self.legacy=[{"league":"English","expected":"Over 2.5 FT",
                      "target_home":"C","target_away":"D","strategy_family":"Legacy"},
                     {"league":"English","expected":"BTTS YES",
                      "target_home":"C","target_away":"D","strategy_family":"Legacy"},
                     {"league":"English","expected":"Under 3.5 FT",
                      "target_home":"C","target_away":"D","strategy_family":"Legacy"},
                     {"league":"English","expected":"1",
                      "target_home":"A","target_away":"B","strategy_family":"Legacy 1X2"}]

    def tearDown(self):
        for p in reversed(self.values):p.stop()
        self.db_patch.stop()
        self.temp.cleanup()

    def test_first_observation_does_not_replace_legacy(self):
        predictions,summary=adaptive.advance(_context(2),self.legacy)
        self.assertFalse(any(p.get("strategy_family")=="Legacy" for p in predictions))
        self.assertTrue(any(p["expected"]=="1" for p in predictions))
        provisional=[p for p in predictions if p.get("research_status")=="adaptive-forward"]
        self.assertTrue(provisional)
        self.assertTrue(all(p["prediction_status"]=="OBSERVATION_ONLY" for p in provisional))
        self.assertTrue(all(p["top_historical_win_rate"] is None for p in provisional))
        self.assertEqual(summary["forward_supported_groups"],0)
        self.assertTrue(summary["regimes"])
        self.assertEqual(summary["regimes"][0]["status"],"OBSERVING")

    def test_only_later_settled_outcomes_can_promote(self):
        adaptive.advance(_context(2),self.legacy)
        predictions,summary=adaptive.advance(_context(3),self.legacy)
        self.assertEqual(summary["forward_supported_groups"],0)
        self.assertFalse(any(p.get("strategy_family")=="Legacy" for p in predictions))
        self.assertTrue(any(p["expected"]=="1" for p in predictions))
        predictions,summary=adaptive.advance(_context(4),self.legacy)
        self.assertGreaterEqual(summary["forward_supported_groups"],1)
        replacements=[p for p in predictions if p.get("research_status")=="adaptive-forward"]
        self.assertTrue(replacements)
        self.assertTrue(all(p["adaptive_forward_tests"]>=2 for p in replacements))
        self.assertTrue(all(p["adaptive_status"]=="FORWARD_SUPPORTED" for p in replacements))
        self.assertFalse(any(p.get("strategy_family")=="Legacy" for p in predictions
                             if p.get("expected")=="Over 2.5 FT" and p.get("league")=="English"))

    def test_no_legacy_overs_unders_btts_even_when_target_not_ready(self):
        bad=_context(2)
        bad["next_matchday"]=0
        predictions,summary=adaptive.advance(bad,self.legacy)
        self.assertEqual([p["expected"] for p in predictions],["1"])
        self.assertEqual(summary["status"],"INSUFFICIENT_SOURCE")

    def test_malformed_market_categories_do_not_affect_1x2(self):
        source=[
            {"expected":"BTTS NO"},{"expected":"Over 3.5 FT"},
            {"expected":"Under 2.5 FT"},{"expected":"1"},
            {"expected":"12"},{"expected":"HOME WIN"}]
        self.assertEqual([p["expected"] for p in adaptive._preserve_nonresearch_markets(source)],
                         ["1","12","HOME WIN"])

    def test_repeat_preparation_does_not_create_fake_extra_wins(self):
        adaptive.advance(_context(2),self.legacy)
        adaptive.advance(_context(2),self.legacy)
        _,summary=adaptive.advance(_context(3),self.legacy)
        self.assertTrue(all(r.get("forward_tests",0)<=1 for r in summary["regimes"]))
        con=db.connect()
        try:
            duplicates=con.execute("""SELECT COUNT(*) FROM (
               SELECT season,target_matchday,league,role,market,trigger_position,home,away,
                 COUNT(*) n FROM adaptive_forward_trials GROUP BY
                 season,target_matchday,league,role,market,trigger_position,home,away
                 HAVING n>1)""").fetchone()[0]
            self.assertEqual(duplicates,0)
        finally:
            con.close()

    def test_new_season_clears_only_transient_research(self):
        adaptive.advance(_context(2),self.legacy)
        adaptive.advance(_context(2,season="139901"),self.legacy)
        con=db.connect()
        try:
            for table in ("adaptive_regimes","adaptive_forward_trials","adaptive_selection_counts"):
                found={r[0] for r in con.execute("SELECT DISTINCT season FROM "+table)}
                self.assertEqual(found,{"139901"})
        finally:con.close()

    def test_bad_source_leaves_legacy_predictions_visible(self):
        bad=_context(2)
        bad["strategy_rounds"]=[]
        predictions,summary=adaptive.advance(bad,self.legacy)
        self.assertEqual(predictions,[self.legacy[3]])
        self.assertEqual(summary["status"],"INCOMPLETE_CURRENT_SOURCE")


if __name__=="__main__":
    unittest.main()
