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

    def test_admin_report_selections_are_visible_while_under_observation(self):
        # The admin can select a past-season winner rule at MD3 even though
        # current-season training alone has too few event groups. Both clients
        # and admins must see the same provider-verified fixture/market.
        admin_report={
            "current_season":"139900","next_matchday":3,
            "leagues":[{"league":"English","prediction":[{
                "role":"winner","home":"A","away":"B","position":1,
                "markets":[
                    {"market":"over25","current_wins":2,"current_n":2,
                     "past_wins":40,"past_n":55},
                    {"market":"btts_yes","current_wins":2,"current_n":2,
                     "past_wins":44,"past_n":55},
                ]}]}],
        }
        with patch.object(adaptive,"_admin_equivalent_report",
                          return_value=(admin_report,"ADMIN_CURRENT_ROUND")):
            predictions,summary=adaptive.advance(_context(2),self.legacy)
        selected=[p for p in predictions if p.get("research_status")=="adaptive-forward"]
        self.assertEqual({p["expected"] for p in selected},
                         {"Over 2.5 FT","BTTS YES"})
        self.assertTrue(all(p["target_home"]=="A" and p["target_away"]=="B"
                            for p in selected))
        self.assertTrue(all(p["prediction_status"]=="OBSERVATION_ONLY" for p in selected))
        self.assertTrue(all(p["top_historical_win_rate"] is None for p in selected))
        self.assertEqual(summary["pattern_test_selection_source"],"ADMIN_CURRENT_ROUND")
        self.assertEqual(summary["admin_candidate_count"],2)
        self.assertFalse(any(p.get("strategy_family")=="Legacy" for p in predictions))

    def test_current_season_rate_and_actual_quote_are_descriptive(self):
        item={"position":1,"home":"A","away":"B"}
        prospect={"wins":2,"n":4,"rate":.5,"matchdays":2}
        training={"wins":9,"n":12,"past_wins":38,"past_n":50}
        candidate=adaptive._make_public_candidate(
            item,"English","winner","over25",training,prospect,"OBSERVING",[],
            quote=1.67)
        self.assertEqual(candidate["current_season_win_rate_pct"],75.0)
        self.assertEqual(candidate["decimal_odds"],1.67)
        self.assertEqual(candidate["quote_status"],"recorded_current_round")
        # Current-season rate is separate from prospectively observed
        # evidence and the historical record; never imply a 75% probability.
        self.assertIsNone(candidate["top_historical_win_rate"])
        self.assertEqual(candidate["adaptive_forward_tests"],4)

    def test_missing_or_invalid_bookmaker_odds_never_become_zero_or_fake(self):
        item={"position":1,"home":"A","away":"B"}
        forward={"wins":0,"n":0,"rate":None,"matchdays":0}
        for quote in (None,"not a number",0,1,float("inf"),float("nan")):
            with self.subTest(quote=quote):
                item_out=adaptive._make_public_candidate(
                    item,"English","winner","btts_yes",
                    {"wins":0,"n":0},forward,"OBSERVING",[],quote=quote)
                self.assertIsNone(item_out["decimal_odds"])
                self.assertIsNone(item_out["current_season_win_rate_pct"])
                self.assertEqual(item_out["quote_status"],"unavailable")

    def test_admin_selected_fixture_carries_only_matching_source_quote(self):
        admin_report={
          "leagues":[{"league":"English","prediction":[{
            "role":"winner","home":"A","away":"B","position":1,
            "markets":[{"market":"over25","current_wins":3,
                        "current_n":4,"past_wins":40,"past_n":55}]}]}],
        }
        market_quotes={
          ("English","a","b"):{"over25":1.42},
          ("English","c","d"):{"over25":4.91},
        }
        with patch.object(adaptive,"_admin_equivalent_report",
                          return_value=(admin_report,"ADMIN_CURRENT_ROUND")):
            with patch.object(adaptive,"_price_quotes",return_value=market_quotes):
                picks,_=adaptive.advance(_context(2),self.legacy)
        selected=[p for p in picks if p.get("research_status")=="adaptive-forward"]
        self.assertEqual(len(selected),1)
        self.assertEqual(selected[0]["decimal_odds"],1.42)
        self.assertEqual(selected[0]["current_season_win_rate_pct"],75.0)

    def test_admin_report_cannot_publish_fixtures_outside_verified_round(self):
        forged={"leagues":[{"league":"English","prediction":[{
            "role":"winner","home":"NOT","away":"LISTED","position":1,
            "markets":[{"market":"over25","current_wins":1,"current_n":1,
                        "past_wins":100,"past_n":100}]}]}]}
        with patch.object(adaptive,"_admin_equivalent_report",
                          return_value=(forged,"ADMIN_CURRENT_ROUND")):
            predictions,summary=adaptive.advance(_context(2),self.legacy)
        self.assertEqual(summary["admin_candidate_count"],0)
        self.assertEqual([p["expected"] for p in predictions],["1"])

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
            for table in ("adaptive_regimes","adaptive_forward_trials","adaptive_selection_counts","adaptive_admin_candidates"):
                found={r[0] for r in con.execute("SELECT DISTINCT season FROM "+table)}
                # The per-candidate freeze table remains empty if no
                # admin-equivalent historical candidate was available.
                self.assertTrue(found.issubset({"139901"}))
                if table!="adaptive_admin_candidates":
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
