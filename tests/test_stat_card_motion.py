"""Guard BPV's four theme-aware performance card animations and honest updates."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "frontend"

class StatisticMotionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.js = (ROOT / "bpv-stadium-dashboard.js").read_text(encoding="utf-8")
        cls.css = (ROOT / "bpv-themes.css").read_text(encoding="utf-8")

    def test_four_original_cards_and_source_requests_remain(self):
        for expected in ("Graded hit rate", "Graded wins", "Selected picks",
                         "Reported net P/L", "stadium-win-rate", "stadium-win-total",
                         "stadium-pick-total", "stadium-journal-profit",
                         "/api/client/picks?", "/api/client/bet-journal?"):
            self.assertIn(expected, self.js)

    def test_motion_respects_visibility_and_real_updates(self):
        for expected in ("IntersectionObserver", "entry.isIntersecting",
                         "visibilitychange", "document.hidden", "updateStatValue(",
                         'old!=="—"&&old!==value', "prefers-reduced-motion",
                         "bpv-stat-updated"):
            self.assertIn(expected, self.js)

    def test_theme_scoped_border_without_layout_changes(self):
        for expected in (":root[data-bpv-theme] .stadium-stat",
                         "--bpv-primary", "--bpv-highlight", "--bpv-border",
                         "bpv-stat-bottom-flow", "bpv-stat-perimeter",
                         "mask-composite:exclude", "bpv-stat-visible",
                         "bpv-stats-paused", "@media(hover:none)",
                         "@media(prefers-reduced-motion:reduce)"):
            self.assertIn(expected, self.css)
        self.assertNotIn("padding:20px", self.css.split("/* Performance-stat cards:",1)[-1].split("/* Dashboard consolidation:",1)[0])

if __name__ == "__main__":
    unittest.main()
