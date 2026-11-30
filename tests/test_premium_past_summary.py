"""Client Past Results should stay compact and statistically honest."""
import unittest
from pathlib import Path

CLIENT = (Path(__file__).resolve().parents[1] / "frontend" / "client.html").read_text(encoding="utf-8")

class PastResultSummaryTests(unittest.TestCase):
    def test_past_view_hides_fixture_table_and_shows_statistics(self):
        self.assertIn('id="premiumPastStats"', CLIENT)
        self.assertIn('id="premiumPastGrid"', CLIENT)
        self.assertIn('id="premiumLatestTable"', CLIENT)
        self.assertIn("$('premiumPastStats').hidden=!viewingPast", CLIENT)
        self.assertIn("$('premiumLatestTable').hidden=viewingPast", CLIENT)
        self.assertIn("if(viewingPast){", CLIENT)
        self.assertIn("section.hidden=false;\n    return;\n  }\n  if(!items.length)", CLIENT)

    def test_statistics_do_not_grade_pending_mixed_or_research_as_wins(self):
        self.assertIn("const graded=counts.won+counts.lost", CLIENT)
        self.assertIn("counts.won/graded", CLIENT)
        self.assertIn("counts[item.status]++", CLIENT)
        self.assertIn("item.kind==='watch'||item.status==='watch-result'", CLIENT)
        self.assertIn("['Mixed outcomes',counts.mixed]", CLIENT)
        self.assertIn("['Awaiting results',counts.pending]", CLIENT)
        self.assertIn("Statistics describe published selections", CLIENT)

if __name__ == "__main__":
    unittest.main()
