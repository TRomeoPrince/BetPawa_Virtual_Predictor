"""Pattern Test to Premium Picks integration: batch and validation tests."""
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient
from backend import access, main, premium_picks


def example_report():
    upcoming=(datetime.now(premium_picks.EAT)+timedelta(days=1)).replace(hour=15,minute=0,second=0,microsecond=0)
    closing=upcoming+timedelta(minutes=5)
    return {
        "current_season":"139999","next_matchday":7,
        "next_round_open_utc":upcoming.astimezone(timezone.utc).isoformat(),
        "next_round_close_utc":closing.astimezone(timezone.utc).isoformat(),
        "leagues":[{"league":"English","prediction":[
            {"home":"BRE","away":"SUN","position":1,"markets":[
                {"market":"over25","selection":"Over 2.5"},
                {"market":"btts_yes","selection":"BTTS Yes"}]},
            {"home":"CHE","away":"TOT","position":2,"markets":[
                {"market":"under35","selection":"Under 3.5"}]},
        ]}],
    }


def choice(home,away,position,market):
    return {"season":"139999","matchday":7,"league":"English",
            "home":home,"away":away,"position":position,"market":market}


class PatternBulkPublishTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.patch=patch.object(access,"DB",Path(self.tmp.name)/"premium.sqlite")
        self.patch.start()

    def tearDown(self):
        self.patch.stop()
        self.tmp.cleanup()

    def test_manual_batch_publishes_exactly_chosen_markets(self):
        published=premium_picks.publish_pattern_batch(example_report(),[
            choice("BRE","SUN",1,"btts_yes"),
            choice("CHE","TOT",2,"under35"),
        ],admin_id=1)
        self.assertEqual(len(published),2)
        self.assertEqual([p["selection"] for p in published],["BTTS YES","Under 3.5"])
        self.assertTrue(all(p["enabled"] for p in published))
        self.assertEqual(len(premium_picks.list_entries()),11)

    def test_multiple_markets_same_fixture_and_atomic_collision(self):
        report=example_report()
        saved=premium_picks.publish_pattern_batch(report,[
            choice("BRE","SUN",1,"over25"), choice("BRE","SUN",1,"btts_yes"),
        ],admin_id=1)
        self.assertEqual(len(saved),2)
        self.assertEqual([x["selection"] for x in saved],["Over 2.5","BTTS YES"])
        self.assertEqual(saved[0]["fixture"],saved[1]["fixture"])
        self.assertEqual(len(premium_picks.list_entries()),11)
        with self.assertRaisesRegex(ValueError,"same fixture and market twice"):
            premium_picks.publish_pattern_batch(report,[
                choice("CHE","TOT",2,"under35"),choice("CHE","TOT",2,"under35"),
            ],admin_id=1)
        with self.assertRaisesRegex(ValueError,"nothing was published"):
            premium_picks.publish_pattern_batch(report,[
                choice("CHE","TOT",2,"under35"),choice("BRE","SUN",1,"btts_yes"),
            ],admin_id=1)
        self.assertEqual(len(premium_picks.list_entries()),11)
        more=premium_picks.publish_pattern_batch(report,[choice("CHE","TOT",2,"under35")],admin_id=1)
        self.assertEqual(len(more),1)
        self.assertEqual(len(premium_picks.list_entries()),12)

    def test_rejects_fabricated_or_stale_selections(self):
        with self.assertRaisesRegex(ValueError,"not an eligible"):
            premium_picks.publish_pattern_batch(example_report(),[
                choice("BRE","SUN",1,"over35")],admin_id=1)
        stale=example_report()
        # Keep the source round's start/close on the same past EAT date.
        expired_start=(datetime.now(premium_picks.EAT)-timedelta(days=1)).replace(hour=15,minute=0,second=0,microsecond=0)
        stale["next_round_open_utc"]=expired_start.astimezone(timezone.utc).isoformat()
        stale["next_round_close_utc"]=(expired_start+timedelta(minutes=5)).astimezone(timezone.utc).isoformat()
        with self.assertRaisesRegex(ValueError,"expired"):
            premium_picks.publish_pattern_batch(stale,[choice("BRE","SUN",1,"over25")],admin_id=1)
        self.assertEqual(len(premium_picks.list_entries()),9)

    def test_admin_only_and_explicit_job_identity(self):
        client=TestClient(main.app)
        payload={"job_id":"other-job","choices":[choice("BRE","SUN",1,"over25")]}
        response=client.post("/api/admin/pattern-test/publish",json=payload)
        self.assertIn(response.status_code,(401,403))
        with patch.object(main,"_require_admin",return_value={"id":1,"role":"admin"}):
            with patch.object(main.pattern_season_hunt,"job_status",return_value={
                "status":"complete","id":"correct-job","report":example_report()}):
                response=client.post("/api/admin/pattern-test/publish",json=payload)
                self.assertEqual(response.status_code,409)
                payload["job_id"]="correct-job"
                response=client.post("/api/admin/pattern-test/publish",json=payload)
                self.assertEqual(response.status_code,200,response.text)
                self.assertEqual(response.json()["published"],1)
        client.close()


if __name__=="__main__":
    unittest.main()
