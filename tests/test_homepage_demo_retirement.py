"""Regression checks for public showcase and screenshot authorization."""
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

class HomepageAndProofAccessTests(unittest.TestCase):
    def test_obsolete_illustrative_demo_is_removed(self):
        html=(ROOT/"frontend/index.html").read_text(encoding="utf-8")
        self.assertNotIn("Interactive demo · illustrative",html)
        self.assertNotIn("initMarketTour",html)
        self.assertNotIn("data-demo-market",html)
        self.assertIn('id="win-proof"',html)
        self.assertIn('href="/signup"',html)

    def test_direct_approved_image_access_respects_account_status(self):
        code=(ROOT/"backend/win_proofs.py").read_text(encoding="utf-8")
        self.assertIn("a.status AS account_status",code)
        self.assertIn('row["account_status"] != "active"',code)
        self.assertIn('row["status"] != "approved"',code)

if __name__=="__main__":
    unittest.main()
