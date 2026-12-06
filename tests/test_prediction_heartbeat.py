"""Prediction Heartbeat: accuracy, ordering, independence and consistency."""
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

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

    def next_pick_report(self):
        rows = []
        for season in ("101", "102", "103", "104"):
            for d in range(1, 19):
                score = (3, 0) if d % 4 == 0 else (2, 1)   # BTTS Yes misses every 4th round
                rows += [fx(season, d, 1, "AAA", "BBB", *score, league="French"),
                         fx(season, d, 2, "CCC", "DDD", 0, 0, league="French")]
        target = {"French": [{"position": 1, "home": "AAA", "away": "DDD"},
                              {"position": 2, "home": "BBB", "away": "CCC"}]}
        return season_report(rows, "104", league="French", min_tests=5, next_fixtures=target,
                             expected_latest_matchday=18, source_expected_fixture_counts={"French": 2}), rows

    def test_every_next_pick_market_has_its_own_heartbeat(self):
        report, rows = self.next_pick_report()
        league = report["leagues"][0]
        markets = [m for item in league["prediction"] for m in item["markets"]]
        self.assertGreaterEqual(len({m["market"] for m in markets}), 2)   # several predictions, none dropped
        groups = rotation._grouped_targets(rows, "total", "all")
        for m in markets:
            beat = m["heartbeat"]
            expected = hb.from_groups(groups, league["best"]["role"], m["market"])
            self.assertEqual([(i["season"], i["matchday"], i["result"]) for i in beat["indicators"]],
                             [(i["season"], i["matchday"], i["result"]) for i in expected["indicators"]])
            self.assertEqual({i["market"] for i in beat["indicators"]}, {hb.MARKET_LABELS[m["market"]]})
            self.assertEqual(len(beat["indicators"]), 5)
        by_market = {m["market"]: [i["result"] for i in m["heartbeat"]["indicators"]] for m in markets}
        self.assertNotEqual(by_market["btts_yes"], by_market["over25"])   # own history, not the primary's

    def test_adding_heartbeats_does_not_change_any_prediction_or_stat(self):
        report, _ = self.next_pick_report()
        for item in report["leagues"][0]["prediction"]:
            for m in item["markets"]:
                stripped = {k: v for k, v in m.items() if k != "heartbeat"}
                self.assertIn("past_rate", stripped)
                self.assertIn("current_rate", stripped)
                self.assertIn("primary", stripped)
                self.assertIn("decimal_odds", stripped)

    def test_no_best_pattern_means_no_heartbeat_key(self):
        report = season_report([fx("104", 24, 1, "PSG", "MAR", 5, 2, "French")], "104",
                               league="French", min_tests=5)
        self.assertNotIn("heartbeat", report["leagues"][0])


LEAGUE_IDS = {"English": "7794", "Spanish": "7795", "Italian": "7796", "German": "9184", "Dutch": "13774"}
# AAA-BBB is the only non-draw fixture each round (home wins), so every role
# follows the same next-round AAA-BBB fixture. Targets are the scores of md 2..9.
SCORES = {1: (1, 0), 2: (2, 1), 3: (1, 0), 4: (3, 1), 5: (2, 0), 6: (1, 0), 7: (2, 1), 8: (3, 2), 9: (1, 0)}
# Expected Over 2.5 outcome per target matchday: 2 W, 3 L, 4 W, 5 L, 6 L, 7 W, 8 W, 9 L.


class SeedMixin:
    """Seeds a throwaway DB with settled rounds in the provider's payload shape."""

    def setUp(self):
        hb._cache.update({"stamp": None, "groups": {}})
        self.temp = tempfile.TemporaryDirectory()
        self.patch = patch.object(db, "DB", Path(self.temp.name) / "t.db")
        self.patch.start()
        self.con = db.connect()
        self.epoch = 1.0

    def tearDown(self):
        self.con.close()
        self.patch.stop()
        self.temp.cleanup()
        hb._cache.update({"stamp": None, "groups": {}})

    def round(self, md, league="English", score=None, settled=1, season="200", scored=True):
        hs, as_ = score if score is not None else SCORES.get(md, (0, 0))
        events = [{"competition": {"id": LEAGUE_IDS[league]}, "name": "AAA - BBB",
                   "HomeScore": hs if scored else None, "AwayScore": as_ if scored else None},
                  {"competition": {"id": LEAGUE_IDS[league]}, "name": "CCC - DDD",
                   "HomeScore": 0 if scored else None, "AwayScore": 0 if scored else None}]
        existing = self.con.execute("SELECT payload_json FROM round_cache WHERE round_id=?",
                                    ("r%s_%s" % (season, md),)).fetchone()
        if existing:   # add another league to an existing round
            events = json.loads(existing["payload_json"])["events"] + events
            self.con.execute("DELETE FROM round_cache WHERE round_id=?", ("r%s_%s" % (season, md),))
        self.epoch += 1
        self.con.execute(
            "INSERT INTO round_cache(round_id,season_id,matchday,payload_json,settled,updated_epoch) "
            "VALUES(?,?,?,?,?,?)", ("r%s_%s" % (season, md), season, md,
                                    json.dumps({"events": events}), settled, self.epoch))
        self.con.commit()

    def pred(self, league="English", role="winner", market="over25"):
        return {"league": league, "supports": [{"strategy_id": "adaptive_%s_%s" % (role, market)}]}

    def beats(self, preds, admin=False):
        return hb.for_predictions(preds, "200", admin=admin, con=self.con)



class HistoryHeartbeatTests(SeedMixin, unittest.TestCase):
    def test_five_newest_settled_from_history_over25(self):
        for md in range(1, 10):
            self.round(md)
        beat = self.beats([self.pred()])[0]
        self.assertEqual([i["matchday"] for i in beat["indicators"]], [9, 8, 7, 6, 5])
        self.assertEqual([i["result"] for i in beat["indicators"]],
                         ["LOSS", "WIN", "WIN", "LOSS", "LOSS"])
        self.assertEqual(beat["settled_available"], 8)
        self.assertEqual(beat["source"], "settled-history")

    def test_agrees_with_the_adaptive_engines_own_grouping(self):
        for md in range(1, 10):
            self.round(md)
        rows = rotation.cached_settled_fixtures(limit_rounds=50)
        groups = rotation._grouped_targets([r for r in rows if r["league"] == "English"], "total", "all")
        expected = ["WIN" if ok else "LOSS" for ok in
                    [rotation._hit(g["winner"], "over25") for g in groups][-5:][::-1]]
        self.assertEqual([i["result"] for i in self.beats([self.pred()])[0]["indicators"]], expected)

    def test_pending_unsettled_and_unscored_rounds_never_count(self):
        for md in range(1, 10):
            self.round(md)
        self.round(10, score=(5, 0), settled=0)            # not settled yet
        self.round(11, scored=False)                       # settled but no scores
        beat = self.beats([self.pred()])[0]
        self.assertEqual(beat["indicators"][0]["matchday"], 9)
        self.assertEqual(len(beat["indicators"]), 5)

    def test_fewer_than_five_is_not_padded(self):
        for md in (1, 2, 3):
            self.round(md, league="Spanish")
        beat = self.beats([self.pred("Spanish")])[0]
        self.assertEqual([i["matchday"] for i in beat["indicators"]], [3, 2])

    def test_league_with_no_history_is_an_empty_state(self):
        self.round(1)
        self.assertEqual(self.beats([self.pred("Dutch")])[0]["indicators"], [])

    def test_same_market_different_strategies_and_leagues_are_independent(self):
        for md in range(1, 10):
            self.round(md)
            self.round(md, league="German", score=(2, 1) if md % 2 else (1, 0))
        eng_o, eng_u, ger_o = self.beats([self.pred(), self.pred(market="under35"),
                                          self.pred("German")])
        res = lambda b: [i["result"] for i in b["indicators"]]
        self.assertNotEqual(res(eng_o), res(eng_u))            # Over 2.5 vs Under 3.5
        self.assertNotEqual(res(eng_o), res(ger_o))            # English vs German
        self.assertTrue(all("EEE" not in i["fixture"] for i in eng_o["indicators"]))

    def test_every_prediction_gets_its_own_heartbeat_none_are_dropped(self):
        for md in range(1, 10):
            self.round(md)
        preds = [self.pred(), self.pred(role="loser", market="btts_yes"),
                 self.pred(market="under35"), {"league": "English", "supports": []}]
        out = self.beats(preds)
        self.assertEqual(len(out), 4)
        self.assertTrue(all(o is not None for o in out[:3]))
        self.assertIsNone(out[3])                              # no strategy -> no heartbeat

    def test_history_is_cached_and_refreshes_when_a_round_settles(self):
        for md in range(1, 10):
            self.round(md)
        with patch.object(rotation, "cached_settled_fixtures",
                          wraps=rotation.cached_settled_fixtures) as spy:
            self.beats([self.pred()] * 12)
            self.beats([self.pred()] * 12)
            self.assertEqual(spy.call_count, 1)                # no per-card / per-request rebuild
            self.round(10, score=(4, 0))                       # a new round settles
            newest = self.beats([self.pred()])[0]["indicators"][0]
            self.assertEqual((newest["matchday"], newest["result"]), (10, "WIN"))
            self.assertEqual(spy.call_count, 2)

    def test_client_and_admin_results_are_identical(self):
        for md in range(1, 10):
            self.round(md)
        pub = self.beats([self.pred()], admin=False)[0]["indicators"]
        adm = self.beats([self.pred()], admin=True)[0]["indicators"]
        self.assertEqual([(i["matchday"], i["result"]) for i in pub],
                         [(i["matchday"], i["result"]) for i in adm])
        self.assertNotIn("strategy", pub[0])
        self.assertEqual(adm[0]["strategy"], "Follow winner \u2192 Over 2.5 FT")


class ServerAttachmentTests(SeedMixin, unittest.TestCase):
    """The heartbeat is additive: predictions themselves are never changed."""

    def raw(self):
        out = []
        for league, role, market, odds in (("English", "winner", "over25", 1.39),
                                           ("English", "loser", "btts_yes", 1.28),
                                           ("German", "winner", "under35", 1.5)):
            out.append({"league": league, "expected": hb.MARKET_LABELS[market],
                        "target_home": "AAA", "target_away": "BBB", "decimal_odds": odds,
                        "research_status": "adaptive-forward",
                        "supports": [{"strategy_id": "adaptive_%s_%s" % (role, market),
                                      "strategy_family": "Pattern"}]})
        out.append({"league": "English", "expected": "HOME WIN", "supports": []})
        return out

    def test_predictions_are_never_filtered_reordered_or_altered(self):
        from backend import main
        for md in range(1, 10):
            self.round(md)
        raw = self.raw()
        with patch.object(db, "connect", return_value=self.con):
            out = main._public_predictions(raw, "200", admin=False)
        self.assertEqual(len(out), len(raw))
        for item, original in zip(out, raw):
            stripped = {k: v for k, v in item.items() if k != "heartbeat"}
            self.assertEqual(stripped, main._public_prediction(original))
        self.assertIn("heartbeat", out[0])
        self.assertNotIn("heartbeat", out[3])
        self.assertNotIn("strategy_id", repr(out))
        self.assertNotIn("winner", repr(out[0]["heartbeat"]).lower())

    def test_heartbeat_failure_never_breaks_predictions(self):
        from backend import main
        with patch.object(main.prediction_heartbeat, "for_predictions", side_effect=RuntimeError):
            out = main._public_predictions(self.raw(), "200")
        self.assertEqual(len(out), 4)
        self.assertTrue(all("heartbeat" not in o for o in out))

    def test_vip_and_market_endpoints_share_the_same_attachment(self):
        import inspect
        from backend import main
        self.assertIn("_public_predictions(", inspect.getsource(main.recommended_picks))
        self.assertIn("_public_predictions(", inspect.getsource(main._public_result))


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
        client = self.read("client.html")
        self.assertIn('/bpv-heartbeat.js', client)
        self.assertIn("BPVHeartbeat.render(hb", client)
        self.assertIn("BPVHeartbeat.render(market.heartbeat", admin)   # one per prediction row
        self.assertNotIn("patternHead", admin)                          # no league-level heartbeat
        self.assertIn("BPVHeartbeat.table(league.heartbeat.indicators", admin)
        self.assertIn("Last 5 matches", self.read("bpv-heartbeat.js"))
        # Server order stays newest-first; the component draws oldest left, newest right.
        self.assertIn("list.slice().reverse()", self.read("bpv-heartbeat.js"))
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
