"""Completed market results must be short and readable on mobile."""
import unittest
from pathlib import Path

MARKET=(Path(__file__).resolve().parents[1]/"frontend"/"market.html").read_text(encoding="utf-8")

class CompactMarketResultsTests(unittest.TestCase):
    def test_past_results_show_bet_score_and_outcome_without_timing_analysis(self):
        start=MARKET.index("function cardResult(p){")
        end=MARKET.index("function compactResultList(",start)
        result_card=MARKET[start:end]
        self.assertIn("marketResultCard",result_card)
        self.assertIn("marketResultNames",result_card)
        self.assertIn("marketResultFacts",result_card)
        self.assertIn("<b>Bet</b>",result_card)
        self.assertIn("<b>Result</b>",result_card)
        self.assertIn("p.ft_home",result_card)
        self.assertIn("p.ft_away",result_card)
        self.assertIn("outcome",result_card)
        self.assertNotIn("timeComparison(",result_card)
        self.assertNotIn("Historical successful time",result_card)
        self.assertNotIn("Expected play schedule",result_card)

    def test_result_lists_initially_show_six_and_fold_older_results(self):
        start=MARKET.index("function compactResultList(")
        end=MARKET.index("function renderHistory(",start)
        source=MARKET[start:end]
        self.assertIn("items.slice(0,6)",source)
        self.assertIn("items.slice(6)",source)
        self.assertIn("marketResultsMore",source)
        self.assertIn("Show ",source)

    def test_history_uses_short_result_cards_and_filters_nonselected(self):
        start=MARKET.index("function renderHistory(")
        end=MARKET.index("async function loadHistory(",start)
        source=MARKET[start:end]
        self.assertIn("compactResultList(selected",source)
        self.assertIn("compactResultList(others",source)
        self.assertIn(".filter(p=>!p.selected)",source)
        self.assertNotIn("timeComparison(",source)

    def test_result_layout_supports_phone_and_active_themes(self):
        self.assertIn(".marketResultGrid{display:grid",MARKET)
        self.assertIn("@media(max-width:760px){.marketResultGrid",MARKET)
        self.assertIn("var(--bpv-surface,var(--panel2))",MARKET)
        self.assertIn("var(--bpv-border,var(--line))",MARKET)
        self.assertIn("var(--bpv-text,var(--txt))",MARKET)

if __name__=="__main__":
    unittest.main()
