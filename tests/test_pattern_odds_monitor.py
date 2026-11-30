"""Regression checks for real, seasonal Pattern Test odds observations."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from backend import db, pattern_odds_monitor


def _report(day, quote, season="139001", market="btts_yes"):
    return {
        "current_season":season,
        "next_matchday":day,
        "leagues":[{
            "league":"French",
            "prediction":[{
                "role":"winner",
                "home":"HOME"+str(day),
                "away":"AWAY"+str(day),
                "markets":[{
                    "market":market,
                    "selection":"BTTS YES",
                    "quote_status":"live" if quote is not None else "unavailable",
                    "decimal_odds":quote,
                }]
            }]
        }]
    }


class PatternOddsMonitorTests(unittest.TestCase):
    def setUp(self):
        self.directory=tempfile.TemporaryDirectory()
        self.patch=patch.object(db,"DB",Path(self.directory.name)/"bpv.sqlite")
        self.patch.start()

    def tearDown(self):
        self.patch.stop()
        self.directory.cleanup()

    def _observe(self,day,odds,season="139001",market="btts_yes"):
        report=_report(day,odds,season,market)
        result=pattern_odds_monitor.annotate_report(report)
        return result,report["leagues"][0]["prediction"][0]["markets"][0]["odds_monitor"]

    def test_season_learns_actual_prices_and_flags_unusual_increase(self):
        prices=[1.20,1.60,1.70,1.10,1.80,1.50,1.90,1.20]
        for day,odds in enumerate(prices,1):
            recorded,alert=self._observe(day,odds)
            self.assertEqual(recorded["recorded"],1)
            self.assertEqual(alert["status"],"LEARNING")
        _,alert=self._observe(9,2.50)
        self.assertEqual(alert["status"],"RED_FOLDER")
        self.assertEqual(alert["direction"],"increase")
        self.assertEqual(alert["observed_min"],1.10)
        self.assertEqual(alert["observed_max"],1.90)
        self.assertEqual(alert["matchdays"],8)

    def test_downward_moves_do_not_raise_red_folder_and_markets_are_independent(self):
        for day,odds in enumerate([1.3,1.4,1.5,1.4,1.6,1.3,1.5,1.4],1):
            self._observe(day,odds)
        _,low=self._observe(9,1.01)
        self.assertEqual(low["status"],"NORMAL")
        self.assertIsNone(low["direction"])
        _,different=self._observe(9,2.5,market="over_35")
        self.assertEqual(different["status"],"LEARNING")

    def test_one_quote_per_fixture_and_season_cleanup(self):
        self._observe(1,1.40)
        again,alert=self._observe(1,2.50)
        self.assertEqual(again["recorded"],0)
        self.assertEqual(alert["status"],"LEARNING")
        new,alert=self._observe(1,1.35,season="139002")
        self.assertEqual(new["recorded"],1)
        con=db.connect()
        try:
            rows=con.execute("SELECT season,decimal_odds FROM pattern_season_odds").fetchall()
            self.assertEqual(len(rows),1)
            self.assertEqual(rows[0]["season"],"139002")
        finally:
            con.close()

    def test_missing_quote_never_creates_baseline_or_alert(self):
        summary,alert=self._observe(1,None)
        self.assertEqual(summary["recorded"],0)
        self.assertEqual(alert["status"],"UNAVAILABLE")


if __name__=="__main__":
    unittest.main()
