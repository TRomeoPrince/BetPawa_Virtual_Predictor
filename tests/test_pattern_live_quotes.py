import unittest

from backend.pattern_live_quotes import quotes_for_round
from backend.pattern_season_hunt import season_report


def source_event(home="ROM", away="INT", markets=None, league_id="7796"):
    return {"id": "event-123", "name": home+" - "+away,
            "competition": {"id": league_id}, "markets": markets or []}


def market(title, line, options):
    return {"marketType": {"name": title}, "suspended": False,
            "row": [{"name": line, "suspended": False,
                     "prices": [{"name": key, "odds": odds, "suspended": False}
                                for key, odds in options]}]}


class OddsExtractorTests(unittest.TestCase):
    def test_real_market_price_vectors(self):
        payload={"responses":[source_event(markets=[
            market("Total Goals", "2.5", [("Over", 1.78), ("Under", 2.05)]),
            market("Total Goals", "3.5", [("Over", 2.75), ("Under", 1.35)]),
            market("Both Teams To Score", "", [("Yes", 1.81), ("No", 1.88)]),
        ])]}
        odds=quotes_for_round(payload)
        self.assertEqual(odds[("Italian","rom","int")],
                         {"over25": 1.78, "under25": 2.05,
                          "over35": 2.75, "under35": 1.35,
                          "btts_yes": 1.81, "btts_no": 1.88})

    def test_suspended_or_missing_flag_ignores_quote(self):
        m=market("Total Goals","2.5",[("Over",1.78),("Under",2.05)])
        m["row"][0]["prices"][0]["suspended"]=True
        m["row"][0]["prices"][1].pop("suspended")
        self.assertEqual(quotes_for_round({"responses":[source_event(markets=[m])]}),{})
        m["row"][0]["prices"][0]["suspended"]=False
        m["row"][0]["prices"][1]["suspended"]=False
        m["suspended"]=True
        self.assertEqual(quotes_for_round({"responses":[source_event(markets=[m])]}),{})

    def test_no_period_mismatch_or_other_markets(self):
        raw={"responses":[source_event(markets=[
            market("First Half Total Goals","2.5",[("Over",1.8)]),
            market("1X2","",[("1",1.8),("X",2.6)]),
        ])]}
        self.assertEqual(quotes_for_round(raw),{})

    def test_conflicting_price_cannot_choose_arbitrary_quote(self):
        raw={"responses":[source_event(markets=[
            market("Total Goals","2.5",[("Over",1.78)]),
            market("Total Goals","2.5",[("Over",1.98)]),
        ])]}
        self.assertEqual(quotes_for_round(raw),{})

    def test_variant_full_time_goal_market_labels(self):
        markets=[
            market("Over / Under", "2.5", [("Over 2.5", 1.83), ("Under 2.5", 1.93)]),
            market("Goals", "3.5", [("O", 2.79), ("U", 1.33)]),
            market("Home Team Total", "2.5", [("Over", 1.98)]),
        ]
        found=quotes_for_round({"responses":[source_event(markets=markets)]})
        self.assertEqual(found[("Italian","rom","int")],
                         {"over25":1.83, "under25":1.93,
                          "over35":2.79, "under35":1.33})

    def test_missing_quote_is_not_fabricated(self):
        markets=[market("Both Teams To Score", "", [("Yes",1.61)])]
        found=quotes_for_round({"responses":[source_event(markets=markets)]})
        self.assertEqual(found[("Italian","rom","int")], {"btts_yes":1.61})

    def test_total_goals_line_hidden_in_price_specifier(self):
        payload={"responses":[source_event(markets=[{
            "marketType":{"name":"Total Goals"},
            "row":[{"prices":[
                {"name":"Over","specialOddsValue":"2.5","odds":1.92,"suspended":False},
                {"name":"Under","specialOddsValue":"2.5","odds":1.87,"suspended":False},
            ]}],
        }])]}
        prices=quotes_for_round(payload)
        self.assertEqual(prices[("Italian","rom","int")],
                         {"over25":1.92,"under25":1.87})

    def test_market_id_label_diagnostics_no_price_leak(self):
        from backend.pattern_live_quotes import market_label_diagnostics
        payload={"responses":[source_event(markets=[
            {"marketType":{"name":"Total Goals","id":"1234"},
             "row":[{"name":"2.5","prices":[{"name":"Over","odds":1.9,"suspended":False}]}]},
        ])]}
        result=market_label_diagnostics(payload)
        self.assertEqual(result[0]["market_id"],"1234")
        self.assertNotIn("1.9",str(result))

    def test_next_round_multiple_market_options_and_odds(self):
        fixtures=[]
        for season in ("101","102","103","104"):
            for day in range(1,19):
                fixtures += [
                    {"season": season, "league": "Italian", "matchday":day,
                     "position":1, "home":"ROM","away":"INT","ft_home":4,"ft_away":1},
                    {"season": season, "league": "Italian", "matchday":day,
                     "position":2, "home":"LIL","away":"MAR","ft_home":0,"ft_away":0},
                ]
        next_fixtures={"Italian":[{"position":1,"home":"ROM","away":"INT"},
                                   {"position":2,"home":"LIL","away":"MAR"}]}
        quotes={("Italian","rom","int"):{"over25":1.85,"btts_yes":1.75,"under35":1.30}}
        result=season_report(fixtures,"104",league="Italian",min_tests=5,
                             next_fixtures=next_fixtures,next_quotes=quotes,
                             expected_latest_matchday=18,source_expected_fixture_counts={"Italian":2})
        item=result["leagues"][0]
        self.assertIsNotNone(item["best"])
        self.assertTrue(item["prediction"])
        selected=item["prediction"][0]
        choices={m["market"]:m for m in selected["markets"]}
        self.assertIn("over25",choices)
        self.assertIn("btts_yes",choices)
        self.assertEqual(choices["over25"]["decimal_odds"],1.85)
        self.assertEqual(choices["btts_yes"]["decimal_odds"],1.75)
        self.assertIn("past_rate",choices["over25"])
        self.assertIn("current_rate",choices["over25"])
        # Historical failure rates below 50% are never suggestions.
        self.assertNotIn("under35", choices)
        self.assertNotIn("under25", choices)
        self.assertNotIn("btts_no", choices)
        self.assertIn("over35", choices)
        self.assertEqual(choices["over35"]["quote_status"],"unavailable")


if __name__ == "__main__":
    unittest.main()
