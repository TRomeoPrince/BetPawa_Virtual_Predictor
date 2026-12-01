"""Sitewide popup menus should dismiss after pointer exit, not research accordions."""
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/"frontend"
THEMES=(ROOT/"bpv-themes.js").read_text(encoding="utf-8")
SIDEBAR=(ROOT/"bpv-stadium-dashboard.js").read_text(encoding="utf-8")
ADMIN=(ROOT/"admin.html").read_text(encoding="utf-8")
CLIENT=(ROOT/"client.html").read_text(encoding="utf-8")

class CustomDropdownAutoDismissTests(unittest.TestCase):
    def test_admin_pattern_league_picker_is_registered_globally(self):
        self.assertIn('id="patternLeaguePicker" class="patternLeaguePicker"',ADMIN)
        self.assertIn('details.patternLeaguePicker, details[data-bpv-dropdown-dismiss]',THEMES)
        self.assertIn('setupAutoDismissDropdowns()',THEMES)
        self.assertIn('dropdown.addEventListener("pointerleave"',THEMES)
        self.assertIn('dropdown.addEventListener("pointerenter",cancel)',THEMES)
        self.assertIn('if(dropdown.open && !dropdown.matches(":hover"))',THEMES)
        self.assertIn('dropdown.open=false',THEMES)
        self.assertIn('},360)',THEMES)

    def test_theme_picker_closes_after_mouse_exit(self):
        self.assertIn('root.addEventListener("pointerleave"',THEMES)
        self.assertIn('root.addEventListener("pointerenter"',THEMES)
        self.assertIn('if(!root.matches(":hover") && !panel.hidden)',THEMES)
        self.assertIn('if(focusInside) toggle.focus({preventScroll:true})',THEMES)
        self.assertIn('panel.hidden = true',THEMES)

    def test_account_popup_is_portaled_and_hover_regions_are_linked(self):
        self.assertIn('document.body.append(accountLinks)',SIDEBAR)
        self.assertIn('for(const region of [accountMenu,accountLinks])',SIDEBAR)
        self.assertIn('region.addEventListener("pointerleave",scheduleAccountDropdownLeave)',SIDEBAR)
        self.assertIn('accountMenu.open&&!accountMenu.matches(":hover")&&!accountLinks.matches(":hover")',SIDEBAR)
        self.assertIn('},380)',SIDEBAR)
        self.assertIn('if(!accountMenu.open)cancelAccountDropdownLeave()',SIDEBAR)

    def test_touch_and_informational_accordions_not_dismissed(self):
        self.assertIn('event.pointerType!=="mouse" && event.pointerType!=="pen"',THEMES)
        self.assertIn('event.pointerType !== "mouse" && event.pointerType !== "pen"',THEMES)
        self.assertIn('!["mouse","pen"].includes(event.pointerType)',SIDEBAR)
        self.assertNotIn('querySelectorAll("details")',THEMES)
        self.assertIn('id="winProofSubmissionDetails"',CLIENT)
        self.assertIn('bpv-admin-analytics-details',ADMIN)

if __name__=="__main__":
    unittest.main()
