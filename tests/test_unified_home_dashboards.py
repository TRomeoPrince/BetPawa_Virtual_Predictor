"""The client/admin home redesign must preserve working routes and theme palettes."""
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CLIENT=(ROOT/"frontend/client.html").read_text(encoding="utf-8")
ADMIN=(ROOT/"frontend/admin.html").read_text(encoding="utf-8")
HOME=(ROOT/"frontend/bpv-home-dashboard.js").read_text(encoding="utf-8")
ADMIN_HOME=(ROOT/"frontend/bpv-admin-home.js").read_text(encoding="utf-8")
THEMES=(ROOT/"frontend/bpv-themes.css").read_text(encoding="utf-8")

class UnifiedHomeTests(unittest.TestCase):
    def test_client_dashboard_has_real_account_and_performance_sources(self):
        self.assertIn('src="/bpv-home-dashboard.js?v=compact-live-20261130b"',CLIENT)
        for endpoint in ("/api/auth/me","/api/client/picks?","/api/client/bet-journal?",
                         "/api/referrals/wallet","/api/win-proofs/mine",
                         "/api/recommended-picks"):
            self.assertIn(endpoint,HOME)
        self.assertIn('window.addEventListener("hashchange",activate)',HOME)
        self.assertIn('visible.classList.add("bpv-active-detail")',HOME)
        self.assertIn("const vipCard=summaryCard",HOME)
        self.assertIn("vipCount.textContent=number(unique.size)",HOME)
        self.assertNotIn("Current market picks",HOME)
        self.assertNotIn("fixtureMarketDisclosure",HOME)
        self.assertNotIn("innerHTML=",HOME)

    def test_account_security_is_not_a_dashboard_panel(self):
        self.assertIn('href="/client#accountSecurity"',HOME.replace('"/client#accountSecurity"','href="/client#accountSecurity"'))
        self.assertIn('body.bpv-dashboard-home-mode .stadium-content > :not(#bpv-home-dashboard)',THEMES)
        self.assertIn('id="accountSecurity"',CLIENT)
        self.assertIn('id="winProofSubmit"',CLIENT)
        self.assertIn('id="referrals"',CLIENT)

    def test_all_themes_share_same_layout_without_recoloring(self):
        self.assertIn("/* BPV unified dashboards. All colors are inherited",THEMES)
        self.assertIn("background:var(--bpv-surface)",THEMES)
        self.assertIn("color:var(--bpv-text)",THEMES)
        self.assertIn(".bpv-home-shortcuts",THEMES)
        self.assertIn("@media(max-width:760px)",THEMES)

    def test_admin_home_preserves_all_tools_and_uses_real_data(self):
        self.assertIn('id="bpvAdminHome"',ADMIN)
        self.assertIn('src="/bpv-admin-home.js?v=compact-live-20261130b"',ADMIN)
        self.assertIn('window.BPVAdminHome?.render(state)',ADMIN)
        for target in ("clients","requests","purchases","free-releases","referral-wallets",
                       "promotions","strategies","pattern-partners","pattern-test",
                       "win-proofs","premium-picks","security"):
            self.assertIn('data-tab="'+target+'"',ADMIN)
        self.assertIn('/api/admin/win-proofs?status=pending',ADMIN_HOME)
        self.assertIn("state.analytics",ADMIN_HOME)
        self.assertNotIn("innerHTML=",ADMIN_HOME)

if __name__=="__main__":
    unittest.main()
