"""Prediction Heartbeat: accuracy, ordering, independence and consistency."""
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from backend import adaptive_market_engine as adaptive
from backend import db
from backend import pattern_rotation as rotation
from backend import prediction_heartbeat as hb
from backend.pattern_season_hunt import season_report

ROOT = Path(__file__).resolve().parent.parent


def fx(season, day, pos, home, away, h, a, league="English"):
    return {"season": str(season), "matchday": day, "position": pos, "home": home,
            "away": away, "ft_home": h, "ft_away": a, "league": league}


def group(season, day, trigger_pos, **targets):
    """Shape produced by rotation._grouped_targets (target rows are fixtures)."""
    base = {"season": str(season), "league": "English", "day": day,
            "trigger": "AAA\u2013BBB", "score": "3\u20131", "position": trigger_pos,
            "winner": None, "loser": None, "both": None, "position_match": None}
    base.update(targets)
    return base


class StrategyIdTests(unittest.TestCase):
    def test_parses_roles_and_markets_containing_underscores(self):
        self.assertEqual(hb.parse_strategy_id("adaptive_winner_over25"), ("winner", "over25"))
        self.assertEqual(hb.parse_strategy_id("adaptive_loser_btts_yes"), ("loser", "btts_yes"))
        self.assertEqual(hb.parse_strategy_id("adaptive_position_match_under35"),
                         ("position_match", "under35"))

    def test_rejects_unknown_or_foreign_ids(self):
        for bad in (None, "", "rule_12", "adaptive_winner_1x2", "adaptive_nobody_over25",
                    "adaptive_winner_"):
            self.assertIsNone(hb.parse_strategy_id(bad), bad)


class MarketSettlementTests(unittest.TestCase):
    """Heartbeat must use the platform's existing _hit rules, not its own."""

    def one(self, market, h, a):
        g = [group("1", 1, 1, winner=fx("1", 2, 1, "X", "Y", h, a))]
        return hb.from_groups(g, "winner", market)["indicators"][0]["result"]

    def test_over25(self):
        self.assertEqual(self.one("over25", 2, 1), "WIN")
        self.assertEqual(self.one("over25", 1, 1), "LOSS")
        self.assertEqual(self.one("over25", 0, 0), "LOSS")

    def test_under35(self):
        self.assertEqual(self.one("under35", 2, 1), "WIN")
        self.assertEqual(self.one("under35", 4, 0), "LOSS")

    def test_btts(self):
        self.assertEqual(self.one("btts_yes", 1, 1), "WIN")
        self.assertEqual(self.one("btts_yes", 2, 0), "LOSS")
        self.assertEqual(self.one("btts_no", 2, 0), "WIN")
        self.assertEqual(self.one("btts_no", 1, 1), "LOSS")

    def test_matches_rotation_hit_for_every_market(self):
        for market in hb.MARKET_LABELS:
            for h in range(0, 5):
                for a in range(0, 5):
                    row = fx("1", 2, 1, "X", "Y", h, a)
                    expect = "WIN" if rotation._hit(row, market) else "LOSS"
                    self.assertEqual(self.one(market, h, a), expect, (market, h, a))


class OrderingAndAvailabilityTests(unittest.TestCase):
    def groups(self, n):
        return [group("7", d, 1, winner=fx("7", d + 1, 1, "A", "C", 3, 0)) for d in range(1, n + 1)]

    def test_five_newest_first(self):
        beat = hb.from_groups(self.groups(8), "winner", "over25")
        self.assertEqual(len(beat["indicators"]), 5)
        self.assertEqual([i["matchday"] for i in beat["indicators"]], [9, 8, 7, 6, 5])
        self.assertEqual(beat["settled_available"], 8)

    def test_newest_season_beats_higher_matchday_of_older_season(self):
        g = [group("6", 30, 1, winner=fx("6", 31, 1, "A", "C", 0, 0)),
             group("7", 1, 1, winner=fx("7", 2, 1, "A", "C", 3, 0))]
        got = hb.from_groups(g, "winner", "over25")["indicators"]
        self.assertEqual([(i["season"], i["matchday"]) for i in got], [("7", 2), ("6", 31)])

    def test_fewer_than_five_is_not_padded(self):
        self.assertEqual(len(hb.from_groups(self.groups(3), "winner", "over25")["indicators"]), 3)

    def test_no_settled_matches_is_empty_state(self):
        self.assertEqual(hb.from_groups([], "winner", "over25")["indicators"], [])

    def test_groups_without_followed_fixture_are_skipped_not_losses(self):
        g = self.groups(2) + [group("7", 9, 1, winner=None)]
        beat = hb.from_groups(g, "winner", "over25")
        self.assertEqual(len(beat["indicators"]), 2)
        self.assertTrue(all(i["result"] == "WIN" for i in beat["indicators"]))

    def test_missing_scores_are_never_counted_as_losses(self):
        bad = fx("7", 5, 1, "A", "C", 0, 0)
        bad["ft_home"] = None
        g = self.groups(2) + [group("7", 4, 1, winner=bad)]
        beat = hb.from_groups(g, "winner", "over25")
        self.assertEqual(len(beat["indicators"]), 2)


class StrategyIndependenceTests(unittest.TestCase):
    def test_same_market_different_role_gives_different_results(self):
        g = [group("1", 1, 1, winner=fx("1", 2, 1, "A", "C", 4, 0),
                   loser=fx("1", 2, 2, "B", "D", 0, 0))]
        self.assertEqual(hb.from_groups(g, "winner", "over25")["indicators"][0]["result"], "WIN")
        self.assertEqual(hb.from_groups(g, "loser", "over25")["indicators"][0]["result"], "LOSS")

    def test_both_requires_both_fixtures(self):
        win, lose = fx("1", 2, 1, "A", "C", 4, 0), fx("1", 2, 2, "B", "D", 1, 0)
        g = [group("1", 1, 1, both=(win, lose))]
        beat = hb.from_groups(g, "both", "over25")["indicators"][0]
        self.assertEqual(beat["result"], "LOSS")
        self.assertIn(" + ", beat["fixture"])
        g = [group("1", 1, 1, both=(win, fx("1", 2, 2, "B", "D", 3, 0)))]
        self.assertEqual(hb.from_groups(g, "both", "over25")["indicators"][0]["result"], "WIN")

    def test_unknown_strategy_rejected(self):
        with self.assertRaises(ValueError):
            hb.from_groups([], "nobody", "over25")
        with self.assertRaises(ValueError):
            hb.from_groups([], "winner", "1x2")


class PrivacyShapeTests(unittest.TestCase):
    def test_public_hides_strategy_admin_shows_detail(self):
        g = [group("1", 1, 1, loser=fx("1", 2, 2, "B", "D", 2, 1))]
        pub = hb.from_groups(g, "loser", "over25", admin=False)["indicators"][0]
        adm = hb.from_groups(g, "loser", "over25", admin=True)["indicators"][0]
        for secret in ("strategy", "trigger_fixture", "trigger_score", "settlement", "status"):
            self.assertNotIn(secret, pub)
        self.assertEqual(adm["strategy"], "Follow loser \u2192 Over 2.5 FT")
        self.assertEqual((adm["settlement"], adm["status"]), ("WIN", "Settled"))
        self.assertEqual(adm["actual"], "2-1 (3 goals)")
        for key in ("result", "fixture", "score", "season", "matchday", "market"):
            self.assertEqual(pub[key], adm[key])


class PatternTestIntegrationTests(unittest.TestCase):
    """The heartbeat on each Pattern Test card follows that league's own strategy."""

    def fixtures(self):
        rows = []
        for season in ("101", "102", "103", "104"):
            for day in range(1, 19):
                # English: the followed match is a high-scoring game every round.
                rows += [fx(season, day, 1, "AAA", "BBB", 5, 1, "English"),
                         fx(season, day, 2, "CCC", "DDD", 0, 0, "English")]
                # German: every followed match is a 1-0, so a Under market wins.
                rows += [fx(season, day, 1, "EEE", "FFF", 1, 0, "German"),
                         fx(season, day, 2, "GGG", "HHH", 0, 0, "German")]
        return rows

    def test_each_league_has_its_own_heartbeat(self):
        report = season_report(self.fixtures(), "104", league="English,German", min_tests=5)
        leagues = {r["league"]: r for r in report["leagues"]}
        self.assertTrue(leagues["English"]["best"] and leagues["German"]["best"])
        eng, ger = leagues["English"]["heartbeat"], leagues["German"]["heartbeat"]
        self.assertEqual(len(eng["indicators"]), 5)
        self.assertEqual(len(ger["indicators"]), 5)
        self.assertNotEqual({i["market"] for i in eng["indicators"]},
                            {i["market"] for i in ger["indicators"]})
        # Leagues never share fixtures.
        self.assertFalse(any("EEE" in i["fixture"] for i in eng["indicators"]))
        self.assertFalse(any("AAA" in i["fixture"] for i in ger["indicators"]))
        # Newest first, and the newest season is first.
        for beat in (eng, ger):
            keys = [(int(i["season"]), i["matchday"]) for i in beat["indicators"]]
            self.assertEqual(keys, sorted(keys, reverse=True))
            self.assertEqual(beat["indicators"][0]["season"], "104")

    def test_heartbeat_agrees_with_the_cards_own_statistics(self):
        report = season_report(self.fixtures(), "104", league="English", min_tests=5)
        card = report["leagues"][0]
        newest = card["heartbeat"]["indicators"]
        events = card["current"]["recent_events"]
        # Same strategy evaluation as 'Matchday results': newest 5 outcomes match.
        expected = ["WIN" if e["success"] else "LOSS" for e in reversed(events[-5:])]
        self.assertEqual([i["result"] for i in newest], expected)

    def test_no_best_pattern_means_no_heartbeat_key(self):
        report = season_report([fx("104", 24, 1, "PSG", "MAR", 5, 2, "French")], "104",
                               league="French", min_tests=5)
        self.assertNotIn("heartbeat", report["leagues"][0])


class ForwardLedgerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.patch = patch.object(db, "DB", Path(self.temp.name) / "t.db")
        self.patch.start()
        self.con = db.connect()
        adaptive._schema(self.con)

    def tearDown(self):
        self.con.close()
        self.patch.stop()
        self.temp.cleanup()

    def trial(self, md, home, away, result, role="winner", market="over25", pos=1,
              league="English", season="200"):
        self.con.execute(
            "INSERT INTO adaptive_forward_trials(season,target_matchday,league,role,market,"
            "trigger_position,home,away,first_observed_epoch,result) VALUES(?,?,?,?,?,?,?,?,?,?)",
            (season, md, league, role, market, pos, home.casefold(), away.casefold(), 1.0, result))
        self.con.commit()

    def beat(self, role="winner", market="over25", admin=False, season="200", league="English"):
        return hb.forward_heartbeats(self.con, season, {(league, role, market)},
                                     admin=admin)[(league, role, market)]

    def test_five_newest_settled_only_pending_excluded(self):
        for md in range(2, 10):
            self.trial(md, "AAA", "CCC", 1 if md % 2 else 0)
        self.trial(10, "AAA", "CCC", None)  # pending: must not appear or count
        got = self.beat()["indicators"]
        self.assertEqual([i["matchday"] for i in got], [9, 8, 7, 6, 5])
        self.assertEqual([i["result"] for i in got], ["WIN", "LOSS", "WIN", "LOSS", "WIN"])
        self.assertEqual(self.beat()["settled_available"], 8)

    def test_only_pending_is_empty_state(self):
        self.trial(3, "AAA", "CCC", None)
        self.assertEqual(self.beat()["indicators"], [])

    def test_fewer_than_five(self):
        self.trial(2, "AAA", "CCC", 1)
        self.trial(3, "AAA", "CCC", 0)
        self.assertEqual(len(self.beat()["indicators"]), 2)

    def test_both_group_with_one_pending_fixture_is_pending(self):
        self.trial(4, "AAA", "CCC", 1, role="both")
        self.trial(4, "BBB", "DDD", None, role="both")
        self.assertEqual(self.beat(role="both")["indicators"], [])
        self.con.execute("UPDATE adaptive_forward_trials SET result=0 WHERE home='bbb'")
        self.con.commit()
        got = self.beat(role="both")["indicators"]
        self.assertEqual((len(got), got[0]["result"]), (1, "LOSS"))

    def test_same_market_different_roles_are_independent(self):
        self.trial(2, "AAA", "CCC", 1, role="winner")
        self.trial(2, "BBB", "DDD", 0, role="loser")
        self.assertEqual(self.beat(role="winner")["indicators"][0]["result"], "WIN")
        self.assertEqual(self.beat(role="loser")["indicators"][0]["result"], "LOSS")

    def test_other_leagues_markets_and_seasons_never_mix(self):
        self.trial(2, "AAA", "CCC", 1, league="German")
        self.trial(2, "AAA", "CCC", 1, market="under35")
        self.trial(2, "AAA", "CCC", 1, season="199")
        self.assertEqual(self.beat()["indicators"], [])

    def test_score_unavailable_is_reported_not_invented(self):
        self.trial(2, "AAA", "CCC", 1)
        item = self.beat(admin=True)["indicators"][0]
        self.assertIsNone(item["score"])
        self.assertIsNone(item["actual"])
        self.assertEqual(item["result"], "WIN")

    def test_missing_ledger_table_is_a_graceful_empty_state(self):
        self.con.execute("DROP TABLE adaptive_forward_trials")
        self.assertEqual(self.beat()["indicators"], [])

    def test_client_and_admin_results_are_identical(self):
        for md in range(2, 9):
            self.trial(md, "AAA", "CCC", md % 3 != 0)
        pub = self.beat(admin=False)["indicators"]
        adm = self.beat(admin=True)["indicators"]
        self.assertEqual([i["result"] for i in pub], [i["result"] for i in adm])
        self.assertEqual([i["matchday"] for i in pub], [i["matchday"] for i in adm])

    def test_for_predictions_is_batched_not_n_plus_one(self):
        for md in range(2, 8):
            self.trial(md, "AAA", "CCC", 1)
        preds = [{"league": "English", "supports": [{"strategy_id": "adaptive_winner_over25"}]}
                 for _ in range(12)]
        preds.append({"league": "English", "supports": []})   # e.g. 1X2: no heartbeat
        statements = []
        self.con.set_trace_callback(lambda s: statements.append(s) if s.startswith("SELECT") else None)
        out = hb.for_predictions(preds, "200", con=self.con)
        self.assertLessEqual(len(statements), 2)
        self.assertTrue(all(o is not None for o in out[:12]))
        self.assertIsNone(out[12])


class ServerAttachmentTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.patch = patch.object(db, "DB", Path(self.temp.name) / "t.db")
        self.patch.start()
        con = db.connect()
        adaptive._schema(con)
        for md in range(2, 5):
            con.execute(
                "INSERT INTO adaptive_forward_trials VALUES('200',?,'English','loser','btts_yes',1,"
                "'aaa','ccc',1.0,1)", (md,))
        con.commit()
        con.close()

    def tearDown(self):
        self.patch.stop()
        self.temp.cleanup()

    def result(self):
        return {"season": "200", "predictions": [{
            "league": "English", "expected": "BTTS YES", "target_home": "A", "target_away": "B",
            "research_status": "adaptive-forward",
            "supports": [{"strategy_id": "adaptive_loser_btts_yes", "strategy_family": "Pattern"}]}]}

    def test_attached_server_side_and_private_ids_still_stripped(self):
        from backend import main
        pub = main._public_result(self.result(), admin=False)["predictions"][0]
        adm = main._public_result(self.result(), admin=True)["predictions"][0]
        self.assertEqual(len(pub["heartbeat"]["indicators"]), 3)
        self.assertNotIn("strategy_id", repr(pub))
        self.assertNotIn("loser", repr(pub["heartbeat"]).lower())
        self.assertEqual(adm["heartbeat"]["indicators"][0]["strategy"],
                         "Follow loser \u2192 BTTS YES")
        self.assertEqual([i["result"] for i in pub["heartbeat"]["indicators"]],
                         [i["result"] for i in adm["heartbeat"]["indicators"]])

    def test_heartbeat_failure_never_breaks_predictions(self):
        from backend import main
        with patch.object(main.prediction_heartbeat, "for_predictions", side_effect=RuntimeError):
            out = main._public_result(self.result())["predictions"]
        self.assertEqual(len(out), 1)
        self.assertNotIn("heartbeat", out[0])


class FrontendWiringTests(unittest.TestCase):
    def read(self, name):
        return (ROOT / "frontend" / name).read_text(encoding="utf-8")

    def test_component_has_no_grey_or_unthemed_loss_colour(self):
        css = self.read("bpv-themes.css")
        block = css[css.index("Prediction Heartbeat"):]
        self.assertIn(".bpvHbDot.loss{background:var(--bpv-hb-loss)", block)
        self.assertIn(".bpvHbDot.win{background:var(--bpv-primary)", block)
        # Loss is never grey/neutral: only theme tokens, never a literal grey.
        self.assertNotIn("grey", block.lower())
        self.assertNotIn("gray", block.lower())

    def test_all_three_interfaces_load_and_use_the_shared_component(self):
        market, admin = self.read("market.html"), self.read("admin.html")
        for page in (market, admin):
            self.assertIn('/bpv-heartbeat.js', page)
        self.assertIn("mountHeartbeats()", market)
        self.assertIn("BPVHeartbeat.render(league.heartbeat", admin)
        self.assertIn("BPVHeartbeat.table(league.heartbeat.indicators", admin)
        self.assertIn("Last 5 matches", self.read("bpv-heartbeat.js"))
        self.assertIn("Prediction Heartbeat", self.read("bpv-heartbeat.js"))

    def test_existing_pattern_test_metrics_untouched(self):
        admin = self.read("admin.html")
        for label in ("'Past seasons'", "'Current'", "'Recent '", "Next picks", "View details"):
            self.assertIn(label, admin)

    @unittest.skipUnless(shutil.which("node"), "Node.js not installed")
    def test_component_script_is_valid_javascript(self):
        result = subprocess.run(["node", "--check", str(ROOT / "frontend" / "bpv-heartbeat.js")],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
