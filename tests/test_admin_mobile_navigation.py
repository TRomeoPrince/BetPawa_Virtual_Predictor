"""Mobile admin navigation must not obstruct work while scrolling."""
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/"frontend"
ADMIN=(ROOT/"admin.html").read_text(encoding="utf-8")
CSS=(ROOT/"bpv-themes.css").read_text(encoding="utf-8")
ADMIN_HOME=(ROOT/"bpv-admin-home.js").read_text(encoding="utf-8")

class AdminMobileNavigationTests(unittest.TestCase):
    def test_navigation_has_compact_mobile_toggle(self):
        self.assertIn('id="bpvAdminMenuToggle"',ADMIN)
        self.assertIn('aria-expanded="false"',ADMIN)
        self.assertIn('aria-controls="bpvAdminMenuSections"',ADMIN)
        self.assertIn('id="bpvAdminMenuSections"',ADMIN)
        self.assertIn('class="bpv-admin-menu-body"',ADMIN)
        self.assertIn('/bpv-themes.css?v=admin-mobile-menu-20261201',ADMIN)
        for section in ("clients","purchases","win-proofs","pattern-test","security"):
            self.assertIn('data-tab="'+section+'"',ADMIN)

    def test_menu_closes_when_work_page_scrolls_or_tab_selected(self):
        self.assertIn("function closeAdminMobileMenu(){",ADMIN)
        self.assertIn("window.addEventListener('scroll',()=>",ADMIN)
        self.assertIn("if(bpvAdminMobile()&&bpvAdminNav.classList.contains('menu-open'))",ADMIN)
        self.assertIn("if(bpvAdminMobile())closeAdminMobileMenu();",ADMIN)
        self.assertIn("event.key==='Escape'",ADMIN)
        self.assertIn("!bpvAdminNav.contains(event.target)",ADMIN)
        self.assertIn("other.open=false",ADMIN)
        self.assertIn("if(group&&!window.matchMedia('(max-width:760px)').matches)",ADMIN_HOME)

    def test_mobile_bar_small_and_submenus_scroll_with_open_panel(self):
        rules=CSS.split("/* Admin mobile navigation: a 52px bar",1)[1]
        self.assertIn("min-height:56px",rules)
        self.assertIn("flex-wrap:nowrap",rules)
        self.assertIn(".bpv-admin-nav.menu-open .bpv-admin-menu-body",rules)
        self.assertIn("max-height:calc(100dvh - 105px)",rules)
        self.assertIn(".bpv-admin-nav .bpv-admin-nav-group[open] .bpv-admin-nav-sub",rules)
        self.assertIn("position:static;inset:auto;z-index:auto",rules)
        self.assertIn("min-height:44px",rules)
        self.assertIn("var(--bpv-bg)",rules)
        self.assertIn("var(--bpv-surface)",rules)
        self.assertIn("var(--bpv-border)",rules)

if __name__=="__main__":
    unittest.main()
