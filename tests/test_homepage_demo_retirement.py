"""Regression checks for public showcase and screenshot authorization."""
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

class HomepageAndProofAccessTests(unittest.TestCase):
    def test_restored_homepage_demo_has_no_illustrative_badge(self):
        html=(ROOT/"frontend/index.html").read_text(encoding="utf-8")
        self.assertNotIn("Interactive demo · illustrative",html)
        self.assertIn("initMarketTour",html)
        self.assertIn("data-demo-market",html)
        self.assertIn('id="win-proof"',html)
        self.assertIn('href="/signup"',html)

    def test_direct_approved_image_access_respects_account_status(self):
        code=(ROOT/"backend/win_proofs.py").read_text(encoding="utf-8")
        self.assertIn("a.status AS account_status",code)
        self.assertIn('row["account_status"] != "active"',code)
        self.assertIn('row["status"] != "approved"',code)

if __name__=="__main__":
    unittest.main()
