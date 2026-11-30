"""Evidence-driven warnings across later matchdays, never fixed odds thresholds."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from backend import db, adaptive_market_engine as adaptive
from backend import pattern_risk_lifecycle as risk


class SeasonalRiskLifecycleTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.patch=patch.object(db,"DB",Path(self.temp.name)/"risk-test.db")
        self.patch.start()
        self.con=db.connect()
        adaptive._schema(self.con)
        risk.ensure_schema(self.con)
        self.season="139999"
        self.key=(self.season,"French","loser","under35")

    def tearDown(self):
        self.con.close()
        self.patch.stop()
        self.temp.cleanup()

    def add(self,market,md,wins,losses=0,role="loser",league="French"):
        for i in range(wins+losses):
            result=1 if i<wins else 0
            label=f"{league[:2]}-{md}-{market}-{i}"
            self.con.execute("""INSERT INTO adaptive_forward_trials
             (season,target_matchday,league,role,market,trigger_position,
              home,away,first_observed_epoch,result)
             VALUES(?,?,?,?,?,?,?,?,?,?)""",
             (self.season,md,league,role,market,i+1,label,"AWAY",1.0,result))
        self.con.commit()

    def alert(self,md=11,market="under35",reason="UNUSUAL_ODDS_INCREASE"):
        detail={"status":"RED_FOLDER","reason":reason}
        if reason=="UNUSUAL_ODDS_INCREASE":
            detail.update(quoted_odds=2.55,observed_max=1.86)
        return risk.observe(self.con,self.season,md,"French","loser",market,[detail])

    def seed_before(self):
        for md in range(2,10):
            self.add("under35",md,1)

    def test_high_then_next_matchday_moderate_without_guessing_outcome(self):
        self.seed_before()
        warning=self.alert()
        self.assertEqual(warning["status"],"HIGH_ALERT")
        self.assertEqual(warning["alert_matchday"],11)
        moderate=risk.observe(self.con,*self.key[:1],12,*self.key[1:],[])
        self.assertEqual(moderate["status"],"MODERATE_RISK")
        self.assertNotIn("rate",moderate)
        # Same-round reruns never downgrade a previous high alert.
        same=risk.observe(self.con,*self.key[:1],11,*self.key[1:],[])
        self.assertEqual(same["status"],"MODERATE_RISK")
        event_count=self.con.execute(
            "SELECT COUNT(*) FROM pattern_risk_events").fetchone()[0]
        self.assertEqual(event_count,1)

    def test_same_matchday_high_is_stable_even_if_quote_vanishes(self):
        self.seed_before()
        self.alert()
        warning=risk.observe(self.con,self.season,11,"French","loser","under35",[])
        self.assertEqual(warning["status"],"HIGH_ALERT")
        self.alert()
        self.assertEqual(self.con.execute(
            "SELECT COUNT(*) FROM pattern_risk_events").fetchone()[0],1)

    def test_decline_is_only_from_later_settled_matches_and_freezes_alternative(self):
        self.seed_before()
        self.alert()
        for md in (12,13,14):
            self.add("under35",md,0,3)
            self.add("over35",md,3)
        warning=risk.observe(self.con,self.season,15,"French","loser","under35",[])
        self.assertEqual(warning["status"],"POSSIBLE_SHIFT")
        row=self.con.execute("SELECT * FROM pattern_risk_lifecycle").fetchone()
        self.assertEqual(row["challenger_market"],"over35")
        self.assertEqual(row["challenger_frozen_md"],15)
        # The 9 successful Over 3.5 results used to CHOOSE it do not validate it.
        self.assertNotEqual(row["state"],"NEW_PATTERN_VERIFIED")
        # Validate only with later days 16–20, not pre-freeze or incomplete results.
        for md in (16,17,18,19,20):
            self.add("under35",md,0,3)
            self.add("over35",md,3)
        state=risk.observe(self.con,self.season,21,"French","loser","under35",[])
        self.assertEqual(state["status"],"NEW_PATTERN_VERIFIED")
        self.assertEqual(state["replacement_market"],"Over 3.5 FT")
        shifts=risk.verified_shifts(self.con,self.season)
        self.assertEqual(len(shifts),1)
        self.assertEqual(shifts[0]["challenger_market"],"over35")

    def test_recovery_clears_warning_only_after_settled_support(self):
        self.seed_before()
        self.alert()
        for md in (12,13,14):
            self.add("under35",md,3)
        warning=risk.observe(self.con,self.season,15,"French","loser","under35",[])
        self.assertIsNone(warning)
        state=self.con.execute("SELECT state FROM pattern_risk_lifecycle").fetchone()
        self.assertEqual(state["state"],"RECOVERED")
        self.assertIsNone(risk.observe(self.con,self.season,16,"French","loser","under35",[]))

    def test_no_false_decline_without_baseline_or_enough_future_matchdays(self):
        self.alert()
        for md in (12,13):
            self.add("under35",md,0,3)
        warning=risk.observe(self.con,self.season,14,"French","loser","under35",[])
        self.assertEqual(warning["status"],"MODERATE_RISK")
        self.assertEqual(len(risk.verified_shifts(self.con,self.season)),0)

    def test_market_and_league_isolation_and_two_alert_reasons(self):
        self.seed_before()
        self.alert()
        risk.observe(self.con,self.season,11,"French","loser","btts_yes",[
            {"status":"RED_FOLDER","reason":"SELECTION_COUNT_SURGE",
             "previous_max":1,"current_count":4}])
        self.assertEqual(self.con.execute(
            "SELECT COUNT(*) FROM pattern_risk_lifecycle").fetchone()[0],2)
        self.assertEqual(self.con.execute(
            "SELECT COUNT(*) FROM pattern_risk_events").fetchone()[0],2)
        self.assertIsNone(risk.observe(
            self.con,self.season,12,"German","loser","under35",[]))
        self.assertEqual(risk.observe(
            self.con,self.season,12,"French","loser","btts_yes",[])["status"],
            "MODERATE_RISK")


if __name__=="__main__":
    unittest.main()
