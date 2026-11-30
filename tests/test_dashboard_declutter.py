"""Dashboard decluttering must preserve functionality without redundant side panels."""
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
JS=(ROOT/"frontend/bpv-stadium-dashboard.js").read_text(encoding="utf-8")
CSS=(ROOT/"frontend/bpv-themes.css").read_text(encoding="utf-8")
CLIENT=(ROOT/"frontend/client.html").read_text(encoding="utf-8")

class CompactDashboardTests(unittest.TestCase):
    def test_dashboard_contains_existing_picks_hub_and_roi(self):
        self.assertIn('id="picksHub"',CLIENT)
        self.assertIn('overview.insertAdjacentElement("afterend",myPicks)',JS)
        self.assertIn('calcPanel.id="dashboardRoiCalculator"',JS)
        self.assertIn('if(isDashboard){',JS)
        self.assertIn('hub.insertAdjacentElement("afterend",calcPanel)',JS)
        self.assertIn('shell.append(mobileBar,backdrop,sidebar,main)',JS)
        self.assertNotIn('shell.append(mobileBar,backdrop,sidebar,main,rail)',JS)
        self.assertIn('document.getElementById("stadium-calc-roi")',JS)

    def test_navigation_groups_markets_without_losing_deep_links(self):
        self.assertIn('const marketGroup=el("details","bpv-market-nav")',JS)
        self.assertIn('["overs","Overs","overs"]',JS)
        self.assertIn('["unders","Unders","unders"]',JS)
        self.assertIn('["btts","BTTS","btts"]',JS)
        self.assertIn('["1x2","1X2","wins"]',JS)
        self.assertIn('link.href="/client/"+key',JS)
        self.assertIn('marketGroup.open=isMarket',JS)
        self.assertIn('grid-template-columns:minmax(218px,252px) minmax(0,1fr)',CSS)

if __name__=="__main__":
    unittest.main()
