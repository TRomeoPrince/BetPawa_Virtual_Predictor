"""Design 02 header style is consistent, theme-safe and sourced from actual round data."""
import re
import unittest
from pathlib import Path

FRONTEND=Path(__file__).resolve().parents[1]/"frontend"
CLIENT=(FRONTEND/"client.html").read_text(encoding="utf-8")
THEMES=(FRONTEND/"bpv-themes.css").read_text(encoding="utf-8")

class LivelyHeaderTests(unittest.TestCase):
    def test_vip_design_02_has_dynamic_verified_matchday_fields(self):
        for name in (
            "vipMarketBanner","vipMarketStatus","vipMarketMatchday","vipMarketSeason",
            "vipMarketDate","vipMarketTime","vipMarketFixtures","vipMarketUpdated",
            "modelRecommendationsRows"
        ):
            self.assertIn('id="'+name+'"',CLIENT)
        self.assertIn("VIP Market Watch",CLIENT)
        self.assertIn("LIVE · AUTO REFRESH",CLIENT)
        self.assertIn("UPCOMING · AUTO REFRESH",CLIENT)
        self.assertIn("LATEST VERIFIED ROUND",CLIENT)
        self.assertIn("ROUND NOT VERIFIED",CLIENT)
        self.assertIn("timeZone:'Africa/Kampala'",CLIENT)
        self.assertIn("grouped.size",CLIENT)
        self.assertIn("data.prepared_at_utc",CLIENT)
        self.assertIn("data.next_round_open_utc",CLIENT)
        self.assertIn("data.next_round_close_utc",CLIENT)
        self.assertIn("Tap a fixture to view markets and details.",CLIENT)
        self.assertIn("Season results reflect past outcomes, not probabilities.",CLIENT)
        self.assertIn("fixtureMarketDisclosure",CLIENT)
        self.assertNotIn("Season 139590",CLIENT)

    def test_every_section_header_has_theme_aware_accents(self):
        new=THEMES.split("/* Unified lively headings —",1)[1]
        for selector in (
            ".sectionHead",".premiumHeader:not(.bpv-vip-banner)",
            ".stadium-panel-header",".bpv-home-panel-head",
            ".bpv-admin-block>h3",".tab.panel>h2",
            ".hero",".bpv-home-hero",".bpv-admin-hero",
        ):
            self.assertIn(selector,new)
        for color in ("--bpv-link","--bpv-highlight","--bpv-hero","--bpv-raised"):
            self.assertIn("var("+color+")",new)
        self.assertNotRegex(new,re.compile(r"#[0-9A-Fa-f]{3,8}\b"))
        self.assertIn("@media(prefers-reduced-motion:reduce)",new)

    def test_updated_shared_styles_are_used_across_site(self):
        paths=(
            "access-link","activate","admin","client","index","login","market",
            "partners","password-setup","picks","purchase","signup"
        )
        for name in paths:
            with self.subTest(page=name):
                page=(FRONTEND/(name+".html")).read_text(encoding="utf-8")
                self.assertRegex(page,r'href="/bpv-themes\\.css\\?v=[a-zA-Z0-9_-]+"')
                if name=="admin":
                    self.assertIn('/bpv-themes.css?v=admin-mobile-menu-20261201',page)
        lab=(FRONTEND/"rotation-lab.html").read_text(encoding="utf-8")
        self.assertIn("header{display:flex",lab)
        self.assertIn("border-left:4px solid #176b51",lab)

if __name__=="__main__":
    unittest.main()
