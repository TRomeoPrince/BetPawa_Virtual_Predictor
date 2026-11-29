import unittest

from backend.pattern_rotation import _events, _candidate_results, _grouped_targets, hunt_summary, analyze


def row(day, position, home, away, h, a, season="139214", league="French"):
    return {"season": season, "league": league, "matchday": day,
            "position": position, "home": home, "away": away,
            "ft_home": h, "ft_away": a}


class RotationResearchTests(unittest.TestCase):
    def test_loser_and_winner_follow_next_round(self):
        rows = [row(1, 1, "PSG", "MAR", 5, 2), row(1, 2, "LYO", "LIL", 1, 0),
                row(2, 1, "PSG", "LYO", 2, 0), row(2, 2, "LIL", "MAR", 2, 2)]
        events = [ev for ev in _events(rows) if ev["trigger_day"] == 1]
        self.assertEqual({e["fixture"] for e in events}, {"PSG-LYO", "LIL-MAR"})
        self.assertTrue(next(e for e in events if e["fixture"] == "LIL-MAR")["outcomes"]["over25"])
        self.assertEqual(next(e for e in events if e["fixture"] == "LIL-MAR")["roles"], ("loser",))

    def test_no_cross_season_leakage(self):
        rows = [row(34, 1, "A", "B", 5, 0), row(1, 1, "A", "C", 4, 1, season="139215")]
        self.assertEqual(_events(rows), [])

    def test_ties_and_no_draw_triggers(self):
        rows = [row(1, 1, "A", "B", 3, 3), row(1, 2, "C", "D", 4, 1),
                row(1, 3, "E", "F", 2, 3), row(2, 1, "C", "E", 3, 1),
                row(2, 2, "D", "F", 1, 0)]
        self.assertEqual(len(_events(rows, ties="all")), 4)
        self.assertEqual(len(_events(rows, ties="first")), 2)

    def test_nonfuture_selection_on_new_results(self):
        rows = []
        for d in range(1, 16):
            rows.extend([row(d, 1, "A", "B", 4, 1), row(d, 2, "C", "D", 2, 1)])
        a = analyze(rows, min_samples=5, window=5, minimum=3)
        changed = [dict(r) for r in rows]
        for r in changed:
            if r["matchday"] == 15:
                r["ft_home"], r["ft_away"] = 0, 0
        b = analyze(changed, min_samples=5, window=5, minimum=3)
        before = [(x["matchday"], x["role"], x["market"]) for x in a["rotation"]["predictions"] if x["matchday"] < 15]
        after = [(x["matchday"], x["role"], x["market"]) for x in b["rotation"]["predictions"] if x["matchday"] < 15]
        self.assertEqual(before, after)

    def test_reject_duplicates(self):
        fixtures = [row(1, 1, "A", "B", 1, 0)]
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            analyze(fixtures + fixtures, min_samples=5)

    def test_validate_limits(self):
        with self.assertRaises(ValueError):
            analyze([], window=0)

    def test_both_means_both_teams_hit_market(self):
        rows = [row(1, 1, "AAA", "BBB", 5, 1),
                row(1, 2, "CCC", "DDD", 1, 0),
                row(2, 1, "AAA", "CCC", 3, 1),
                row(2, 2, "BBB", "DDD", 0, 1)]
        groups = [g for g in _grouped_targets(rows) if g["day"] == 1]
        self.assertEqual(_candidate_results(groups, "winner", "over25"), [True])
        self.assertEqual(_candidate_results(groups, "loser", "over25"), [False])
        self.assertEqual(_candidate_results(groups, "both", "over25"), [False])

    def test_no_unearned_recommendation_for_small_archive(self):
        rows = [row(1, 1, "AAA", "BBB", 5, 1),
                row(2, 1, "AAA", "CCC", 3, 1)]
        report = hunt_summary(rows, league="French")
        self.assertEqual(len(report["leagues"]), 1)
        self.assertEqual(report["leagues"][0]["status"], "none")
        self.assertEqual(report["leagues"][0]["tested_variations"], 24)

    def test_all_leagues_or_individual_league(self):
        rows = [row(1, 1, "AAA", "BBB", 5, 1),
                row(2, 1, "AAA", "CCC", 3, 1)]
        entire = hunt_summary(rows)
        self.assertEqual(len(entire["leagues"]), 7)
        italian = hunt_summary(rows, league="Italian")
        self.assertEqual([x["league"] for x in italian["leagues"]], ["Italian"])

    def test_reject_unknown_league(self):
        with self.assertRaises(ValueError):
            hunt_summary([], league="Atlantis")


if __name__ == "__main__":
    unittest.main()
