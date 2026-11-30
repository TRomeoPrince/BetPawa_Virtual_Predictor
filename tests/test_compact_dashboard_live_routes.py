"""Regressions for the actual production dashboard failure and compact home."""
import unittest
from pathlib import Path
from fastapi.testclient import TestClient
from backend.main import app

ROOT=Path(__file__).resolve().parents[1]

class LiveDashboardAssetsTests(unittest.TestCase):
    def test_new_dashboards_are_actually_served_over_http(self):
        # PR 99 added <script> tags but forgot the FastAPI file routes.
        with TestClient(app) as client:
            for uri,marker in (
                ("/bpv-home-dashboard.js","BPVCompactHome"),
                ("/bpv-admin-home.js","BPVAdminHome"),
            ):
                with self.subTest(uri=uri):
                    response=client.get(uri)
                    self.assertEqual(response.status_code,200,response.text[:160])
                    self.assertIn("javascript",response.headers.get("content-type",""))
                    self.assertIn("no-store",response.headers.get("cache-control",""))
                    self.assertIn(marker,response.text)

    def test_home_has_only_a_vip_count_not_recommendation_list(self):
        js=(ROOT/"frontend/bpv-home-dashboard.js").read_text(encoding="utf-8")
        self.assertIn("VIP · Current matchday",js)
        self.assertIn("vipCount.textContent=number(unique.size)",js)
        self.assertIn("data.predictions",js)
        self.assertNotIn("Current market picks",js)
        self.assertNotIn("target_home||",js)
        self.assertNotIn("innerHTML",js)

    def test_account_controls_and_recommendations_are_not_home_widgets(self):
        js=(ROOT/"frontend/bpv-home-dashboard.js").read_text(encoding="utf-8")
        css=(ROOT/"frontend/bpv-themes.css").read_text(encoding="utf-8")
        html=(ROOT/"frontend/client.html").read_text(encoding="utf-8")
        self.assertIn('accountSecurity:"Profile & Security"',js)
        self.assertIn('modelRecommendationsSection:"VIP Predictions"',js)
        self.assertIn("body.bpv-dashboard-home-mode .stadium-content > :not(#bpv-home-dashboard)",css)
        self.assertIn("loadActiveDetail()",html)
        self.assertIn("window.addEventListener('hashchange',loadActiveDetail)",html)
        self.assertIn("position:sticky;top:0;z-index:120",css)
        self.assertIn("position:sticky;top:9px",css)

if __name__=="__main__":
    unittest.main()
