"""Check public versus authenticated API boundaries and cache isolation."""
import unittest
from pathlib import Path
from fastapi.testclient import TestClient
from backend.main import app

ROOT=Path(__file__).resolve().parents[1]

class ApiBoundaryTests(unittest.TestCase):
    def test_anonymous_cannot_read_private_api_data(self):
        with TestClient(app) as client:
            for url in (
                "/api/admin/clients",
                "/api/admin/analytics",
                "/api/admin/win-proofs",
                "/api/referrals/wallet",
                "/api/referrals/people",
                "/api/client/picks",
                "/api/client/bet-journal",
                "/api/auth/me",
                "/api/recommended-picks",
                "/api/premium-picks",
                "/api/predictions",
                "/api/diagnose",
            ):
                with self.subTest(url=url):
                    response=client.get(url)
                    self.assertIn(response.status_code,(401,403))
                    self.assertEqual(response.headers.get("cache-control"),"private, no-store")

    def test_public_routes_remain_accessible(self):
        with TestClient(app) as client:
            gallery=client.get("/api/win-proofs")
            self.assertEqual(gallery.status_code,200)
            self.assertIn("items",gallery.json())
            self.assertEqual(client.get("/api/status").status_code,200)

    def test_homepage_interactive_demo_remains_without_badge(self):
        home=(ROOT/"frontend/index.html").read_text(encoding="utf-8")
        self.assertIn('data-demo-market="overs"',home)
        self.assertIn('data-demo-market="wins"',home)
        self.assertIn("function selectMarket(id)",home)
        self.assertNotIn("Interactive demo · illustrative",home)

if __name__=="__main__":
    unittest.main()
