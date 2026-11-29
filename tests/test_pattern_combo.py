"""Manual Pattern Test My Combo selections and official settlement."""
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch
from fastapi.testclient import TestClient
from backend import access, db, main, picks, premium_picks

def fixture_report():
    opened=(datetime.now(timezone.utc)+timedelta(minutes=3)).replace(second=0,microsecond=0)
    return {
        "current_season":"139999","next_matchday":7,"next_round_id":"round-sev",
        "next_round_open_utc":opened.isoformat(),
        "next_round_close_utc":(opened+timedelta(minutes=5)).isoformat(),
        "leagues":[
            {"league":"English","prediction":[
                {"home":"BRE","away":"SUN","position":1,
                 "markets":[
                    {"market":"over25","selection":"Over 2.5","past_rate":.73,"current_rate":.61},
                    {"market":"btts_yes","selection":"BTTS Yes","past_rate":.75,"current_rate":.69},
                 ]}]},
            {"league":"Spanish","prediction":[
                {"home":"RMA","away":"FCB","position":2,
                 "markets":[{"market":"under35","selection":"Under 3.5","past_rate":.71,"current_rate":.60}]}]},
        ]}

def choice(league,home,away,position,market):
    return {"season":"139999","matchday":7,"league":league,
            "home":home,"away":away,"position":position,"market":market}

class PatternComboTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.db_patch=patch.object(db,"DB",Path(self.temp.name)/"combo.sqlite")
        self.access_patch=patch.object(access,"DB",Path(self.temp.name)/"combo.sqlite")
        self.db_patch.start();self.access_patch.start()
    def tearDown(self):
        self.access_patch.stop();self.db_patch.stop();self.temp.cleanup()

    def test_two_markets_same_fixture_and_other_league_are_independent(self):
        report=fixture_report()
        selections=[
            choice("English","BRE","SUN",1,"btts_yes"),
            choice("English","BRE","SUN",1,"over25"),
            choice("Spanish","RMA","FCB",2,"under35"),
        ]
        self.assertEqual(db.save_pattern_combo("user-a",report,selections),3)
        self.assertEqual(picks.get_picks("user-a",scope="all")["summary"]["total"],3)
        self.assertEqual(picks.get_picks("user-b",scope="all")["summary"]["total"],0)
        # Idempotent selection cannot manufacture duplicate results.
        self.assertEqual(db.save_pattern_combo("user-a",report,selections),3)
        self.assertEqual(picks.get_picks("user-a",scope="all")["summary"]["total"],3)
        grade=db.grade_user_predictions("user-a",[{"season":"139999","matchday":7,"leagues":{
            "English":[{"home":"BRE","away":"SUN","ft_home":2,"ft_away":1}],
            "Spanish":[{"home":"RMA","away":"FCB","ft_home":3,"ft_away":2}],
        }}])
        self.assertEqual(grade,3)
        result=picks.get_picks("user-a",scope="all")
        self.assertEqual(result["summary"]["wins"],2)
        self.assertEqual(result["summary"]["losses"],1)
        self.assertEqual(result["summary"]["pending"],0)

    def test_invalid_batch_rejected_atomically_and_future_results_do_not_grade(self):
        good=choice("English","BRE","SUN",1,"over25")
        bad=choice("English","BRE","SUN",1,"under35")
        with self.assertRaisesRegex(ValueError,"not an eligible"):
            db.save_pattern_combo("user-a",fixture_report(),[good,bad])
        self.assertEqual(picks.get_picks("user-a",scope="all")["summary"]["total"],0)
        db.save_pattern_combo("user-a",fixture_report(),[good])
        self.assertEqual(db.grade_user_predictions("user-a",[]),0)
        self.assertEqual(picks.get_picks("user-a",scope="all")["summary"]["pending"],1)

    def test_admin_api_requires_matching_completed_research_job(self):
        client=TestClient(main.app)
        selected=[choice("English","BRE","SUN",1,"over25")]
        data={"job_id":"stale","choices":selected}
        response=client.post("/api/admin/pattern-test/combo",json=data)
        self.assertIn(response.status_code,(401,403))
        admin={"id":1,"role":"admin","user_key":"a"*32}
        with patch.object(main,"_require_admin",return_value=admin):
            with patch.object(main.pattern_season_hunt,"job_status",return_value={
                "status":"complete","id":"latest","report":fixture_report()}):
                self.assertEqual(client.post("/api/admin/pattern-test/combo",json=data).status_code,409)
                data["job_id"]="latest"
                response=client.post("/api/admin/pattern-test/combo",json=data)
                self.assertEqual(response.status_code,200,response.text)
                self.assertEqual(response.json()["saved"],1)
        client.close()

if __name__=="__main__":unittest.main()
