import unittest
from backend.pattern_season_hunt import season_report, next_round_watchlist


def row(season, day, pos, home, away, h, a, league="French"):
    return {"season": str(season), "matchday": day, "position": pos, "home": home,
            "away": away, "ft_home": h, "ft_away": a, "league": league}


class PatternSeasonHistoryTests(unittest.TestCase):
    def test_multiple_leagues_only_in_provider_order(self):
        fixtures=[
            row("101",1,1,"AAA","BBB",4,1,league="English"),
            row("101",1,1,"CCC","DDD",3,1,league="Spanish"),
            row("101",1,1,"EEE","FFF",3,0,league="Italian"),
        ]
        report=season_report(fixtures,"104",league="Italian,English",min_tests=5)
        self.assertEqual(report["selected_leagues"],["English","Italian"])
        self.assertEqual([r["league"] for r in report["leagues"]],["English","Italian"])
        all_report=season_report([], "104", league="all", min_tests=5)
        self.assertEqual(len(all_report["leagues"]),7)

    def test_multi_league_validation_and_normalization(self):
        from backend.pattern_season_hunt import selected_leagues,canonical_league_selection
        self.assertEqual(selected_leagues("Portuguese,English,English"),
                         ("English","Portuguese"))
        self.assertEqual(canonical_league_selection("Portuguese,English,English"),
                         "English,Portuguese")
        self.assertEqual(canonical_league_selection("English,Spanish,Italian,German,French,Dutch,Portuguese"),
                         "all")
        for invalid in ("",",","English,","English,Unknown","all,English","English,,Spanish"):
            with self.subTest(value=invalid):
                with self.assertRaises(ValueError):
                    selected_leagues(invalid)

    def test_season_history_and_current_are_separate(self):
        fixtures=[]
        for season in ("101", "102", "103", "104"):
            for day in range(1, 19):
                # Each day creates one non-draw trigger, followed next MD.
                fixtures.extend([
                    row(season, day, 1, "AAA", "BBB", 5, 1),
                    row(season, day, 2, "CCC", "DDD", 0, 0),
                ])
        report=season_report(fixtures, "104", league="French", min_tests=5)
        self.assertEqual(report["leagues"][0]["current_season"], "104")
        if report["leagues"][0]["best"]:
            self.assertNotIn("104", {x["season"] for x in report["leagues"][0]["best"]["past_seasons"]})

    def test_source_trigger_to_exact_next_fixture(self):
        source=[row("104", 24, 1, "PSG", "MAR", 5, 2), row("104", 24, 2, "LIL", "LYO", 0, 0)]
        target=[{"position":1,"home":"PSG","away":"LIL"},
                {"position":2,"home":"MAR","away":"LYO"}]
        p=next_round_watchlist(source,target,"loser","over25")
        self.assertEqual([(v["fixture"],v["selection"]) for v in p],[("MAR vs LYO","Over 2.5")])
        p=next_round_watchlist(source,target,"both","over25")
        self.assertEqual(len(p),2)
        self.assertEqual(next_round_watchlist(source,[], "winner","over25"),[])

    def test_follow_position_independent_of_teams(self):
        source=[row("104", 24, 3, "PSG", "MAR", 5, 2)]
        target=[{"position":3,"home":"AAA","away":"BBB"},
                {"position":4,"home":"PSG","away":"CCC"}]
        p=next_round_watchlist(source,target,"position_match","under35")
        self.assertEqual(p[0]["fixture"],"AAA vs BBB")

    def test_missing_season_evidence_does_not_issue_prediction(self):
        fixtures=[row("104",24,1,"PSG","MAR",5,2)]
        report=season_report(fixtures,"104",league="French",min_tests=5,
                             next_fixtures={"French":[{"position":1,"home":"PSG","away":"LIL"}]})
        self.assertEqual(report["leagues"][0]["status"],"none")
        self.assertEqual(report["leagues"][0]["prediction"],[])

    def test_results_cannot_change_when_future_fixture_scores_change(self):
        fixtures=[]
        for season in ("101","102","103","104"):
            for day in range(1,19):
                fixtures.append(row(season,day,1,"AAA","BBB",5,1))
                fixtures.append(row(season,day,2,"CCC","DDD",1,0))
        a=season_report(fixtures,"104",league="French",min_tests=5)
        changed=[dict(x) for x in fixtures]
        for r in changed:
            if r["season"]=="104":
                r["ft_home"],r["ft_away"]=0,0
        b=season_report(changed,"104",league="French",min_tests=5)
        self.assertEqual(a["leagues"][0]["best"],b["leagues"][0]["best"])

    def test_incomplete_historical_seasons_not_counted(self):
        fixtures=[]
        for season in ("101","102","103","104"):
            for day in range(1,19):
                fixtures.append(row(season,day,1,"AAA","BBB",5,1))
                fixtures.append(row(season,day,2,"CCC","DDD",1,0))
        report=season_report(fixtures,"104",league="French",min_tests=5,
                             eligible_past_seasons_by_league={"French":{"101","102"}})
        self.assertEqual(report["leagues"][0]["available_historical_seasons"],2)
        if report["leagues"][0]["best"]:
            self.assertLessEqual(report["leagues"][0]["best"]["seasons_tested"],2)

    def test_stale_source_cannot_produce_next_matchday_watchlist(self):
        fixtures=[]
        for season in ("101","102","103","104"):
            for day in range(1,19):
                fixtures.append(row(season,day,1,"AAA","BBB",5,1))
                fixtures.append(row(season,day,2,"CCC","DDD",1,0))
        target={"French":[{"position":1,"home":"AAA","away":"DDD"}]}
        report=season_report(fixtures,"104",league="French",min_tests=5,
                             next_fixtures=target,expected_latest_matchday=24)
        self.assertEqual(report["leagues"][0]["prediction"],[])

    def test_three_distinct_matchdays_required_for_next_round(self):
        fixtures=[]
        for season in ("101","102","103","104"):
            for day in range(1,17 if season != "104" else 4):
                fixtures += [row(season,day,1,"AAA","BBB",5,1),
                             row(season,day,2,"CCC","DDD",0,0)]
        target={"French":[{"position":1,"home":"AAA","away":"DDD"},
                          {"position":2,"home":"BBB","away":"CCC"}]}
        a=season_report(fixtures,"104",league="French",min_tests=5,
                        next_fixtures=target,expected_latest_matchday=3,
                        source_expected_fixture_counts={"French":2})
        item=a["leagues"][0]
        self.assertIsNotNone(item["best"])
        self.assertEqual(item["current"]["distinct_matchdays_tested"],2)
        self.assertFalse(item["current"]["current_evidence_sufficient"])
        self.assertEqual(item["prediction"],[])
        # Another scored matchday supplies a third *distinct* source day.
        fixtures += [row("104",4,1,"AAA","BBB",5,1),
                     row("104",4,2,"CCC","DDD",0,0)]
        b=season_report(fixtures,"104",league="French",min_tests=5,
                        next_fixtures=target,expected_latest_matchday=4,
                        source_expected_fixture_counts={"French":2})
        self.assertEqual(b["leagues"][0]["current"]["distinct_matchdays_tested"],3)
        self.assertTrue(b["leagues"][0]["current"]["current_evidence_sufficient"])
        self.assertEqual([w["requested_matchdays"] for w in b["leagues"][0]["current"]["recent_windows"]],
                         [3,5,10,23])

    def test_historical_season_count_is_not_fixed(self):
        fixtures=[]
        for season in ("101","102","104"):
            for day in range(1,17):
                fixtures += [row(season,day,1,"AAA","BBB",5,1),
                             row(season,day,2,"CCC","DDD",0,0)]
        report=season_report(fixtures,"104",league="French",min_tests=5)
        self.assertEqual(report["leagues"][0]["available_historical_seasons"],2)
        self.assertEqual(report["leagues"][0]["best"]["seasons_tested"],2)

    def test_all_leagues_follow_betpawa_order(self):
        report=season_report([],current_season="104",league="all",min_tests=5)
        self.assertEqual([item["league"] for item in report["leagues"]],
                         ["English","Spanish","Italian","German","French","Dutch","Portuguese"])


if __name__ == "__main__":
    unittest.main()
