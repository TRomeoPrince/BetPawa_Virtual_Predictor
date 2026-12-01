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
        nav=ADMIN.split('<nav class="tabs bpv-admin-nav"',1)[1].split('</nav>',1)[0]
        self.assertLess(nav.index('data-tab="overview"'),nav.index('href="/client"'))
        self.assertLess(nav.index('href="/client"'),nav.index('id="bpvAdminMenuToggle"'))
        self.assertLess(nav.index('href="/client"'),nav.index('id="bpvAdminMenuSections"'))
        self.assertEqual(nav.count('href="/client"'),1)
        self.assertIn('<footer class="bpv-admin-footer"',ADMIN)
        self.assertIn('id="logout"',ADMIN.split('<footer class="bpv-admin-footer"',1)[1])
        self.assertEqual(ADMIN.count('id="logout"'),1)
        self.assertIn('class="bpv-admin-menu-body"',ADMIN)
        self.assertIn('/bpv-themes.css?v=mobile-auto-hide-20261201',ADMIN)
        for section in ("clients","purchases","win-proofs","pattern-test","security"):
            self.assertIn('data-tab="'+section+'"',ADMIN)

    def test_menu_closes_when_work_page_scrolls_or_tab_selected(self):
        self.assertIn("function closeAdminMobileMenu(){",ADMIN)
        self.assertIn("window.addEventListener('scroll',()=>",ADMIN)
        self.assertIn("if(bpvAdminMobile()&&bpvAdminNav.classList.contains('menu-open'))",ADMIN)
        self.assertIn("if(bpvAdminMobile())closeAdminMobileMenu();",ADMIN)
        self.assertIn("event.key==='Escape'",ADMIN)
        self.assertIn("if(bpvAdminNav.contains(event.target))return;",ADMIN)
        self.assertIn("other.open=false",ADMIN)
        self.assertIn("if(group&&!window.matchMedia('(max-width:760px)').matches)",ADMIN_HOME)

    def test_mobile_bar_hides_on_down_scroll_and_reappears_up(self):
        self.assertIn("let bpvAdminLastScrollY=Math.max(0,window.scrollY)",ADMIN)
        self.assertIn("const movement=scrollY-bpvAdminLastScrollY",ADMIN)
        self.assertIn("if(scrollY<120){",ADMIN)
        self.assertIn("if(bpvAdminScrollDistance>20){",ADMIN)
        self.assertIn("if(bpvAdminScrollDistance< -14){",ADMIN)
        self.assertIn("bpvAdminNav.classList.add('bpv-nav-hidden')",ADMIN)
        self.assertIn("bpvAdminNav.classList.remove('bpv-nav-hidden')",ADMIN)
        self.assertIn("bpvAdminNav.addEventListener('focusin'",ADMIN)
        self.assertIn("window.addEventListener('resize'",ADMIN)
        rules=CSS.split("/* Mobile admin header only:",1)[1]
        self.assertIn("@media(max-width:760px)",rules)
        self.assertIn(".bpv-admin-nav.bpv-nav-hidden:not(.menu-open)",rules)
        self.assertIn("transform:translate3d(0,calc(-100% - 12px),0)",rules)
        self.assertIn("opacity:0;pointer-events:none",rules)
        self.assertIn(".bpv-admin-nav.menu-open",rules)
        self.assertIn("(prefers-reduced-motion:reduce)",rules)

    def test_desktop_menu_collapses_when_cursor_leaves(self):
        # Mouse/pen users can leave the dropdown without having to click again.
        self.assertIn("bpvAdminNav.addEventListener('pointerleave',event=>",ADMIN)
        self.assertIn("bpvAdminNav.addEventListener('pointerenter',()=>",ADMIN)
        self.assertIn("if(bpvAdminMobile()||!['mouse','pen'].includes(event.pointerType))return;",ADMIN)
        self.assertIn("if(!bpvAdminNav.matches(':hover'))",ADMIN)
        self.assertIn("for(const group of bpvAdminMenuGroups)group.open=false;",ADMIN)
        self.assertIn("clearTimeout(bpvAdminNavLeaveTimer)",ADMIN)
        self.assertIn("for(const other of bpvAdminMenuGroups)if(other!==group)other.open=false;",ADMIN)

    def test_mobile_bar_small_and_submenus_scroll_with_open_panel(self):
        rules=CSS.split("/* Admin mobile navigation: a 52px bar",1)[1]
        self.assertIn("min-height:56px",rules)
        self.assertIn("flex-wrap:nowrap",rules)
        self.assertIn(".bpv-admin-nav.menu-open .bpv-admin-menu-body",rules)
        self.assertIn(".bpv-admin-nav.menu-open{",rules)
        self.assertIn("position:relative;top:auto;flex-wrap:wrap",rules)
        self.assertIn("display:flex;position:static;flex:1 0 100%",rules)
        self.assertIn("max-height:none;overflow:visible",rules)
        self.assertIn(".bpv-admin-nav .bpv-admin-nav-group[open] .bpv-admin-nav-sub",rules)
        self.assertIn("position:static;inset:auto;z-index:auto",rules)
        self.assertIn("min-height:44px",rules)
        self.assertIn('flex:1 1 0;width:auto;min-width:0;min-height:43px',rules)
        self.assertIn('.bpv-admin-nav .bpv-admin-client-view',rules)
        self.assertIn("var(--bpv-bg)",rules)
        self.assertIn("var(--bpv-surface)",rules)
        self.assertIn("var(--bpv-border)",rules)

if __name__=="__main__":
    unittest.main()
