"""Premium shortlist regression tests: fixture exactness, EAT timing and access.

The UI and prediction-engine data are intentionally kept separate.
"""
import unittest
import tempfile
from pathlib import Path
from datetime import datetime, timedelta
from unittest.mock import patch

from backend import premium_picks, access


class PremiumPickTests(unittest.TestCase):
    def test_nine_curated_entries_and_reverse_fixtures(self):
        snap = premium_picks.snapshot(datetime(2026, 11, 13, 20, 25, tzinfo=premium_picks.EAT))
        rows = snap["items"]
        self.assertEqual(len(rows), 9)
        self.assertEqual([p["matchday"] for p in rows], [7, 11, 13, 20, 26, 30, 32, 1, 5])
        self.assertEqual(rows[0]["window_open_eat"], "20:40")
        self.assertEqual(rows[8]["season"], "139446")
        self.assertEqual(rows[8]["window_close_eat"], "23:25")
        self.assertEqual(rows[3]["kind"], "watch")
        self.assertEqual(rows[3]["selection"], "Win/loss pattern")
        self.assertEqual(rows[5]["fixture"], "TOT – CHE")
        self.assertEqual(rows[6]["fixture"], "CRY – AST")
        self.assertEqual(rows[7]["selection"],"BRE WIN")
        self.assertFalse(rows[7]["edited_after_open"])
        self.assertEqual(rows[7]["revised_from"],"")

    def test_clock_status_and_expiry_are_eat(self):
        now = lambda h, m: datetime(2026, 11, 13, h, m, tzinfo=premium_picks.EAT)
        self.assertEqual(premium_picks.snapshot(now(20, 25))["items"][0]["status"], "upcoming")
        self.assertEqual(premium_picks.snapshot(now(20, 38))["items"][0]["status"], "soon")
        self.assertEqual(premium_picks.snapshot(now(20, 40))["items"][0]["status"], "window")
        self.assertEqual(premium_picks.snapshot(now(20, 45))["items"][0]["status"], "closed")
        self.assertEqual(premium_picks.snapshot(now(20, 45))["items"][1]["status"], "upcoming")
        # Recent history remains available for 30 days after close.
        self.assertEqual(len(premium_picks.snapshot(datetime(2026, 11, 15, 0, 0, tzinfo=premium_picks.EAT))["items"]),9)
        self.assertEqual(premium_picks.snapshot(datetime(2026, 12, 15, 0, 0, tzinfo=premium_picks.EAT))["items"], [])


    def test_completed_score_grades_win_and_reverse_away_direction(self):
        source = [
            {"home":"Brentford", "away":"Sunderland", "ft_home":2, "ft_away":0},
            {"home":"Crystal Palace", "away":"Aston Villa", "ft_home":0, "ft_away":1},
        ]
        base = premium_picks.snapshot(datetime(2026, 11, 13, 23, 30, tzinfo=premium_picks.EAT))
        bre = next(p for p in base["items"] if p["season"]=="139445" and p["matchday"]==7)
        villa = next(p for p in base["items"] if p["matchday"]==32)
        self.assertEqual(premium_picks._grade(bre,source)["status"],"won")
        self.assertEqual(premium_picks._grade(villa,source)["status"],"won")
        self.assertIsNone(premium_picks._grade(bre,[
            {"home":"Sunderland","away":"Brentford","ft_home":0,"ft_away":2},
        ]))
        self.assertIsNone(premium_picks._grade(bre,[
            {"home":"Brentford","away":"Sunderland","ft_home":None,"ft_away":None},
        ]))

    def test_btts_and_over_are_independent_and_watch_is_not_a_bet(self):
        snap=premium_picks.snapshot(datetime(2026, 11, 13, 23, 30, tzinfo=premium_picks.EAT))
        combo=next(p for p in snap["items"] if p["matchday"]==11)
        mixed=premium_picks._grade(combo,[{
            "home":"Chelsea","away":"Tottenham Hotspur","ft_home":1,"ft_away":1,
        }])
        self.assertEqual(mixed["status"],"mixed")
        self.assertEqual(mixed["market_results"],{"btts":"WON","over_2_5":"LOST"})
        watch=next(p for p in snap["items"] if p["matchday"]==20)
        result=premium_picks._grade(watch,[{
            "home":"Crystal Palace","away":"Tottenham","ft_home":1,"ft_away":0,
        }])
        self.assertEqual(result["status"],"watch-result")
        self.assertNotIn("WON",result["result_summary"])

    def test_one_minute_grace_and_pending_if_feed_unavailable(self):
        from unittest.mock import Mock
        premium_picks._RESULTS.clear()
        premium_picks._ATTEMPTS.clear()
        feed = Mock()
        moment=lambda h,m: datetime(2026,11,13,h,m,tzinfo=premium_picks.EAT)
        early=premium_picks.attach_results(premium_picks.snapshot(moment(20,45)),feed,now=moment(20,45))
        self.assertEqual(feed.completed_premium_rounds.call_count,0)
        self.assertEqual(early["items"][0]["status"],"closed")
        feed.completed_premium_rounds.return_value = {
            ("139445",7):[{"home":"BRE","away":"SUN","ft_home":2,"ft_away":1}]
        }
        after=premium_picks.attach_results(premium_picks.snapshot(moment(20,46)),feed,now=moment(20,46))
        self.assertEqual(feed.completed_premium_rounds.call_count,1)
        self.assertEqual(after["items"][0]["ft_score"],"2–1")
        self.assertEqual(after["items"][0]["status"],"won")
        feed.completed_premium_rounds.side_effect=RuntimeError("feed offline")
        later=premium_picks.attach_results(premium_picks.snapshot(moment(21,6)),feed,now=moment(21,6))
        second=next(i for i in later["items"] if i["matchday"]==11)
        self.assertEqual(second["status"],"awaiting")
        self.assertIsNone(second["ft_score"])
        premium_picks._RESULTS.clear()
        premium_picks._ATTEMPTS.clear()

    @patch("backend.premium_picks.attach_results", side_effect=lambda payload, provider: payload)
    def test_active_free_and_vip_are_separately_gated(self, _mock_attach):
        from backend import main
        from fastapi.testclient import TestClient

        api = TestClient(main.app)
        self.assertEqual(api.get("/api/premium-picks").status_code, 401)
        free_user = {"role":"client","email":"free@example.com","subscription":{"is_active":False}}
        vip_user = {"role":"client","email":"vip@example.com","subscription":{"is_active":True}}
        with patch.object(main, "_require_account", return_value=free_user):
            with patch.object(main.free_access, "active_release", return_value=None):
                self.assertEqual(api.get("/api/premium-picks").status_code, 403)
            with patch.object(main.free_access, "active_release", return_value={"id":1,"markets":["btts"]}):
                self.assertEqual(api.get("/api/premium-picks").status_code, 200)
        with patch.object(main, "_require_account", return_value=vip_user):
            self.assertEqual(api.get("/api/premium-picks").status_code, 200)
        api.close()



class PremiumAdminCrudTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.db_patch=patch.object(access,"DB",Path(self.temp.name)/"premium.sqlite")
        self.db_patch.start()
        premium_picks._RESULTS.clear()
        premium_picks._ATTEMPTS.clear()

    def tearDown(self):
        premium_picks._RESULTS.clear()
        premium_picks._ATTEMPTS.clear()
        self.db_patch.stop()
        self.temp.cleanup()

    def test_legacy_fixture_unique_schema_migrates_without_losing_existing_rows(self):
        con=access.connect()
        con.execute("""
            CREATE TABLE premium_pick_entries(
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              date_eat TEXT NOT NULL, season TEXT NOT NULL,
              matchday INTEGER NOT NULL CHECK(matchday BETWEEN 1 AND 34),
              fixture TEXT NOT NULL, selection TEXT NOT NULL,
              alarm_eat TEXT NOT NULL, window_open_eat TEXT NOT NULL,
              window_close_eat TEXT NOT NULL,kind TEXT NOT NULL DEFAULT 'pick',
              enabled INTEGER NOT NULL DEFAULT 1,
              edited_after_open INTEGER NOT NULL DEFAULT 0,
              revised_from TEXT NOT NULL DEFAULT '',
              created_at TEXT NOT NULL,updated_at TEXT NOT NULL,
              updated_by INTEGER,
              UNIQUE(date_eat,season,matchday,fixture)
            )
        """)
        con.execute("""
            INSERT INTO premium_pick_entries
            (id,date_eat,season,matchday,fixture,selection,alarm_eat,
             window_open_eat,window_close_eat,kind,enabled,edited_after_open,
             revised_from,created_at,updated_at,updated_by)
            VALUES(42,'2026-12-01','139999',7,'BRE – SUN','Over 2.5',
                   '14:58','15:00','15:05','pick',0,1,'BTTS YES',
                   '2026-11-29T00:00:00Z','2026-11-29T01:00:00Z',7)
        """)
        con.commit();con.close()
        original=next(x for x in premium_picks.list_entries(include_disabled=True) if x["id"]==42)
        self.assertEqual(original["revised_from"],"BTTS YES")
        self.assertTrue(original["edited_after_open"])
        self.assertFalse(original["enabled"])
        self.assertEqual(original["updated_at"],"2026-11-29T01:00:00Z")
        another=premium_picks.save_entry({
            "date_eat":"2026-12-01","season":"139999","matchday":7,
            "fixture":"BRE – SUN","selection":"BTTS YES",
            "alarm_eat":"14:58","window_open_eat":"15:00","window_close_eat":"15:05",
        },admin_id=1)
        self.assertNotEqual(another["id"],42)
        self.assertEqual(another["fixture"],original["fixture"])
        self.assertEqual(len([x for x in premium_picks.list_entries(include_disabled=True)
                              if x["season"]=="139999"]),2)
        # Reconnection must never reseed existing premium rows.
        self.assertEqual(len([x for x in premium_picks.list_entries(include_disabled=True)
                              if x["season"]=="139999"]),2)

    def test_multileague_premium_results_persist_and_survive_reconnect(self):
        from unittest.mock import Mock
        provider=Mock()
        provider.completed_premium_rounds.return_value={
            ("139999",7):{
                "English":[{"home":"Brentford","away":"Sunderland","position":1,
                            "ft_home":2,"ft_away":1}],
                "Spanish":[{"home":"Malaga","away":"Alaves","position":3,
                            "ft_home":0,"ft_away":1}],
            }
        }
        today=datetime.now(premium_picks.EAT).date()
        past=(today-timedelta(days=2)).isoformat()
        for market in ("Over 2.5","BTTS YES"):
            premium_picks.save_entry({
                "date_eat":past,"season":"139999","matchday":7,
                "league":"Spanish","target_position":3,
                "fixture":"MGA – ALA","selection":market,
                "alarm_eat":"17:58","window_open_eat":"18:00","window_close_eat":"18:05",
            },1)
        at=datetime.now(premium_picks.EAT)
        results=premium_picks.attach_results(premium_picks.snapshot(at),provider,now=at)
        spanish=[x for x in results["items"] if x["season"]=="139999"]
        self.assertEqual(len(spanish),2)
        self.assertEqual([x["status"] for x in spanish],["lost","lost"])
        self.assertTrue(all(x["ft_score"]=="0–1" for x in spanish))
        self.assertEqual(provider.completed_premium_rounds.call_count,1)
        args,kwargs=provider.completed_premium_rounds.call_args
        self.assertIn(("139999",7),args[0])
        self.assertTrue(kwargs["all_leagues"])
        premium_picks._RESULTS.clear()
        persisted=[x for x in premium_picks.snapshot(at)["items"] if x["season"]=="139999"]
        self.assertEqual([x["status"] for x in persisted],["lost","lost"])
        self.assertTrue(all(x["graded_at"] for x in persisted))
        premium_picks.attach_results(premium_picks.snapshot(at),provider,now=at)
        self.assertEqual(provider.completed_premium_rounds.call_count,1)

    def test_legacy_source_rows_remain_preserved_with_new_columns(self):
        rows=premium_picks.list_entries(include_disabled=True)
        legacy=[x for x in rows if x["season"]=="139445"]
        self.assertEqual(len(legacy),7)
        self.assertTrue(all("league" in x and "target_position" in x for x in legacy))
        self.assertTrue(all("result_status" in x and "graded_at" in x for x in legacy))

    def test_original_bre_win_preserved_and_admin_edits_are_auditable(self):
        entries=premium_picks.list_entries()
        self.assertEqual(len(entries),9)
        md1=next(p for p in entries if p["season"]=="139446" and p["matchday"]==1)
        self.assertEqual(md1["selection"],"BRE WIN")
        self.assertEqual(md1["revised_from"],"")
        self.assertFalse(md1["edited_after_open"])
        # Use a future event to test normal admin edit without touching BRE–SUN.
        data={"date_eat":"2026-12-01","season":"139600","matchday":4,
              "fixture":"BRE – SUN","selection":"BRE WIN",
              "alarm_eat":"22:57","window_open_eat":"23:00",
              "window_close_eat":"23:05","enabled":True}
        made=premium_picks.save_entry(data,1)
        self.assertEqual(made["selection"],"BRE WIN")
        data["selection"]="BTTS / Over 2.5"
        changed=premium_picks.save_entry(data,1,made["id"])
        self.assertEqual(changed["selection"],"BTTS / Over 2.5")
        self.assertEqual(changed["revised_from"],"BRE WIN")
        # Original season 139446 MD1 remains unchanged.
        original=next(p for p in premium_picks.list_entries() if p["season"]=="139446" and p["matchday"]==1)
        self.assertEqual(original["selection"],"BRE WIN")
        self.assertFalse(original["edited_after_open"])

    def test_admin_create_unpublish_and_republish(self):
        item={
            "date_eat":"2026-11-15","season":"139460","matchday":3,
            "fixture":"MUN – LIV","selection":"BTTS YES",
            "alarm_eat":"19:57","window_open_eat":"20:00","window_close_eat":"20:05",
            "enabled":True,
        }
        made=premium_picks.save_entry(item,1)
        self.assertEqual(len(premium_picks.list_entries()),10)
        self.assertEqual(made["kind"],"pick")
        self.assertEqual(made["selection"],"BTTS YES")
        self.assertTrue(premium_picks.toggle_entry(made["id"],1,False)["enabled"] is False)
        self.assertEqual(len(premium_picks.list_entries()),9)
        self.assertTrue(premium_picks.toggle_entry(made["id"],1,True)["enabled"])
        self.assertEqual(len(premium_picks.list_entries()),10)
        with self.assertRaisesRegex(ValueError,"already exists"):
            premium_picks.save_entry(item,1)

    def test_validation_and_grade_cached_per_selection(self):
        # Use a genuinely future fixture: the test must not change outcome
        # simply because the wall clock passes a hard-coded date.
        future_date = (datetime.now(premium_picks.EAT) + timedelta(days=7)).date().isoformat()
        entry={
            "date_eat":future_date,"season":"139460","matchday":3,
            "fixture":"BRE – SUN","selection":"BTTS / Over 2.5",
            "alarm_eat":"19:57","window_open_eat":"20:00","window_close_eat":"20:05",
        }
        good=premium_picks.save_entry(entry,1)
        self.assertFalse(good["edited_after_open"])
        self.assertEqual(premium_picks._grade(good,[{"home":"Brentford","away":"Sunderland",
                 "ft_home":1,"ft_away":1}])["status"],"mixed")
        item=dict(entry,fixture="BRE – BRE")
        with self.assertRaises(ValueError):
            premium_picks.save_entry(item,1)
        item=dict(entry,selection="BRE WIN")
        self.assertEqual(premium_picks._grade(item,[{"home":"Brentford","away":"Sunderland",
                 "ft_home":1,"ft_away":1}])["status"],"lost")


if __name__ == "__main__":
    unittest.main()
