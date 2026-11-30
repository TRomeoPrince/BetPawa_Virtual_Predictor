"""Syntax-check inline frontend JavaScript when Node.js is available."""
import re
import shutil
import subprocess
import unittest
from pathlib import Path


FRONTEND = Path(__file__).resolve().parent.parent / "frontend"


@unittest.skipUnless(shutil.which("node"), "Node.js not installed")
class FrontendSyntaxTests(unittest.TestCase):
    def test_admin_review_callbacks_have_explicit_verification(self):
        source=(FRONTEND / "admin.html").read_text(encoding="utf-8")
        self.assertIn("async function review(id,approve){\n let verified=false;",source)
        self.assertIn("body:JSON.stringify({approve,verified})",source)
        self.assertIn("purchase.buyer_account_id==null",source)


    def test_pattern_test_supports_independent_league_checkboxes(self):
        source=(FRONTEND / "admin.html").read_text(encoding="utf-8")
        self.assertEqual(source.count('name="patternLeague" value='), 7)
        self.assertIn('id="patternLeagueAll"', source)
        self.assertIn('id="patternLeagueClear"', source)
        self.assertIn("function patternSelectedLeagues()", source)
        self.assertIn("selected.join(',')", source)
        self.assertNotIn('id="patternTestLeague"', source)

    def test_vip_tabs_show_newest_round_and_separate_past(self):
        source=(FRONTEND / "client.html").read_text(encoding="utf-8")
        self.assertIn('id="premiumLatestTab"',source)
        self.assertIn('id="premiumPastTab"',source)
        self.assertIn('role="tablist"',source)
        self.assertIn("function premiumRoundKey(item)",source)
        self.assertIn("item.window_open_eat||''",source)
        self.assertIn("recent[0].key",source)
        self.assertIn("items=premiumView==='latest'?items.filter(isLatest):past;",source)
        self.assertIn("displayPremiumPicks(data.items||[])",source)
        self.assertNotIn('id="premiumHistoryToggle"',source)

    def test_dashboard_structure_does_not_depend_on_theme(self):
        css=(FRONTEND / "bpv-themes.css").read_text(encoding="utf-8")
        js=(FRONTEND / "bpv-stadium-dashboard.js").read_text(encoding="utf-8")
        self.assertIn('Shared BPV workspace layout',css)
        self.assertIn(':root[data-bpv-theme] .stadium-shell .stadium-rail{',css)
        self.assertIn(':root[data-bpv-theme] .stadium-shell .stadium-overview{',css)
        self.assertIn(':root[data-bpv-theme]:not([data-bpv-theme="stadium"])',css)
        self.assertIn('Every theme uses the SAME navigation',js)
        self.assertIn('loadSaved();',js)
        self.assertIn('loadRecommended();',js)
        self.assertIn('loadJournal();',js)

    def test_common_interactivity_and_sidebar_in_all_themes(self):
        css=(FRONTEND / "bpv-themes.css").read_text(encoding="utf-8")
        themes=(FRONTEND / "bpv-themes.js").read_text(encoding="utf-8")
        shell=(FRONTEND / "bpv-stadium-dashboard.js").read_text(encoding="utf-8")
        self.assertIn("bpv-sidebar-collapse",shell)
        self.assertIn("bpv-sidebar-collapsed-v1",shell)
        self.assertIn("syncSidebar()",shell)
        self.assertIn("bpv-collapsed",css)
        self.assertIn("bpv-refreshing::before",css)
        self.assertIn("@keyframes bpv-refresh-spin",css)
        self.assertIn("prefers-reduced-motion:reduce",css)
        self.assertIn("window.BPVFeedback",themes)
        self.assertIn('button.setAttribute("aria-busy","true")',themes)
        self.assertIn("finally{",themes)
        for file,button in (
            ("client.html","refreshPremiumPicks"),
            ("admin.html","refreshAnalytics"),
            ("picks.html","refresh"),
            ("market.html","refresh"),
        ):
            with self.subTest(page=file):
                source=(FRONTEND / file).read_text(encoding="utf-8")
                self.assertIn("BPVFeedback.run",source)
        client=(FRONTEND / "client.html").read_text(encoding="utf-8")
        self.assertIn("<th>League</th>",client)
        self.assertIn("makeCell(item.league||'Unspecified')",client)
        self.assertIn("td.colSpan=10",client)

    def test_theme_dialogs_and_direct_premium_publish(self):
        admin=(FRONTEND / "admin.html").read_text(encoding="utf-8")
        themes=(FRONTEND / "bpv-themes.js").read_text(encoding="utf-8")
        styles=(FRONTEND / "bpv-themes.css").read_text(encoding="utf-8")
        self.assertIn("window.BPVDialogs=Object.freeze",themes)
        self.assertIn('dialog.showModal()',themes)
        self.assertIn('dialog.addEventListener("cancel"',themes)
        self.assertIn('field.required=true',themes)
        self.assertIn(".bpv-dialog::backdrop",styles)
        self.assertIn("@media(prefers-reduced-motion:reduce)",styles)
        publish=admin.split("async function publishPatternSelections(){",1)[1].split(
            "$('patternPublishButton').addEventListener",1)[0]
        self.assertNotIn("BPVDialogs.confirm",publish)
        self.assertIn("'/api/admin/pattern-test/publish'",publish)
        self.assertIn("BPVDialogs.confirm",admin)
        self.assertIn("BPVDialogs.prompt",admin)
        self.assertIn("BPVDialogs.alert",admin)
        for page in ("admin.html","client.html","market.html","picks.html","purchase.html"):
            source=(FRONTEND / page).read_text(encoding="utf-8")
            self.assertNotRegex(source,r"(?<!BPVDialogs[.])\b(?:confirm|prompt|alert)\s*\(")

    def test_shared_sitewide_interactions_are_present_without_bypassing_actions(self):
        source=(FRONTEND / "bpv-themes.js").read_text(encoding="utf-8")
        css=(FRONTEND / "bpv-themes.css").read_text(encoding="utf-8")
        self.assertIn("window.BPVUI=BPVUI",source)
        self.assertIn('window.addEventListener("online"',source)
        self.assertIn('window.addEventListener("offline"',source)
        self.assertIn('document.addEventListener("pointerdown"',source)
        self.assertIn('document.addEventListener("input"',source)
        self.assertIn('document.addEventListener("click"',source)
        self.assertIn('target.classList.add("bpv-ripple-host")',source)
        self.assertIn('textNode.textContent=text.slice(0,240)',source)
        self.assertIn("if(event.defaultPrevented",source)
        self.assertIn('url.origin===location.origin',source)
        self.assertIn('event.target.closest("a[href]")',source)
        self.assertIn('aria-invalid',source)
        self.assertIn('bpv-back-to-top',source)
        self.assertIn('bpv-live-toast[hidden]',css)
        self.assertIn('bpv-navigation-progress.is-loading',css)
        self.assertIn('@media(prefers-reduced-motion:reduce)',css)
        self.assertIn('bpv-touch-ripple',css)
        self.assertIn('bpv-field-touched:invalid',css)
        self.assertNotIn('innerHTML=text',source)
        self.assertNotIn('location.reload()',source)
        for page,feedback in (
            ("admin.html","BPVUI.toast(message"),
            ("client.html","BPVUI.toast(message"),
            ("picks.html","BPVUI.toast(msg"),
            ("market.html","BPVUI.toast(selected"),
            ("purchase.html","BPVUI.toast('Payment verification"),
        ):
            with self.subTest(page=page):
                self.assertIn(feedback,(FRONTEND / page).read_text(encoding="utf-8"))

    def test_attachment_selection_has_accessible_local_feedback(self):
        themes=(FRONTEND / "bpv-themes.js").read_text(encoding="utf-8")
        styles=(FRONTEND / "bpv-themes.css").read_text(encoding="utf-8")
        self.assertIn('input[type="file"]',themes)
        self.assertIn('note.setAttribute("aria-live","polite")',themes)
        self.assertIn('note.textContent=label+" · "+size',themes)
        self.assertIn('server validation stays authoritative',themes)
        self.assertIn('.bpv-file-selection{',styles)
        self.assertIn('input[type="file"]:focus-visible',styles)

    def test_shared_typography_is_loaded_and_theme_independent(self):
        css=(FRONTEND / "bpv-themes.css").read_text(encoding="utf-8")
        self.assertTrue(css.startswith("/* Load one consistent type system"))
        self.assertIn('family=Inter:wght@400;500;600;700;800',css)
        self.assertIn('family=Geist+Mono:wght@400;500;600;700',css)
        self.assertIn('--bpv-font-sans:"Inter"',css)
        self.assertIn('--bpv-font-mono:"Geist Mono"',css)
        self.assertIn('font-family:var(--bpv-font-sans)',css)
        self.assertIn('font-family:var(--bpv-font-mono)',css)
        self.assertIn('font-variant-numeric:tabular-nums',css)
        self.assertIn('.bpv-dialog-actions button',css)
        self.assertNotIn('font-family:"Times New Roman"',css)

    def test_homepage_market_tour_and_pricing_are_interactive_and_truthful(self):
        home=(FRONTEND / "index.html").read_text(encoding="utf-8")
        self.assertIn('data-demo-market="overs"',home)
        self.assertIn('data-demo-market="unders"',home)
        self.assertIn('data-demo-market="btts"',home)
        self.assertIn('data-demo-market="wins"',home)
        self.assertIn('aria-pressed="true"',home)
        self.assertIn("function selectMarket(id)",home)
        self.assertIn("heading.textContent=item[0]",home)
        self.assertIn("description.textContent=item[1]",home)
        self.assertIn("No live fixture or performance data shown.".lower(),home.lower())
        self.assertIn('class="planGrid" aria-label="VIP subscription durations"',home)
        self.assertEqual(home.count('<article class="plan">'),5)
        self.assertIn('id="proofWindow" hidden',home)
        self.assertIn("if(!list.length){",home)
        self.assertIn("empty.hidden=false;",home)
        self.assertIn("windowEl.hidden=false;",home)
        self.assertNotIn("sample win rate",home.lower())

    def test_account_menu_replaces_prominent_client_logout(self):
        shell=(FRONTEND / "bpv-stadium-dashboard.js").read_text(encoding="utf-8")
        client=(FRONTEND / "client.html").read_text(encoding="utf-8")
        css=(FRONTEND / "bpv-themes.css").read_text(encoding="utf-8")
        self.assertIn('el("details","bpv-account-menu")',shell)
        self.assertIn('el("summary","bpv-account-trigger")',shell)
        self.assertIn('accountLink("My subscription","/client#subscriptionPlans")',shell)
        self.assertIn('accountLink("Profile & security","/client#accountSecurity")',shell)
        self.assertIn('el("button","bpv-account-link bpv-account-logout","Sign Out")',shell)
        self.assertNotIn('nav.append(logOut)',shell)
        self.assertIn('accountMenu.open=false',shell)
        self.assertIn('accountMenu.addEventListener("toggle"',shell)
        self.assertIn('picker.click()',shell)
        self.assertIn('closeMenu();',shell)
        self.assertIn('if(!response.ok)throw new Error("Sign out failed.',shell)
        self.assertIn('id="subscriptionPlans"',client)
        self.assertIn('id="accountSecurity"',client)
        self.assertIn('href="#subscriptionPlans">Manage subscription',client)
        self.assertNotIn('id="logout"',client)
        self.assertIn('.bpv-account-trigger:focus-visible',css)
        self.assertIn('.bpv-account-menu',css)
        self.assertIn('.membershipManage',css)
        for page in ("client.html","market.html","picks.html"):
            content=(FRONTEND / page).read_text(encoding="utf-8")
            self.assertIn('/bpv-stadium-dashboard.js?v='+'floating-account-20261130',content)

    def test_client_dashboard_starts_with_membership_then_results(self):
        client=(FRONTEND / "client.html").read_text(encoding="utf-8")
        shell=(FRONTEND / "bpv-stadium-dashboard.js").read_text(encoding="utf-8")
        self.assertIn('<div class="eyebrow">My workspace</div>',client)
        self.assertNotIn('Client workspace',client)
        self.assertIn('class="statusCard membershipCard"',client)
        self.assertIn('main.querySelector(".membershipCard")',shell)
        self.assertIn('membership.insertAdjacentElement("afterend",overview)',shell)
        self.assertIn('el("h2","","My Picks & Performance")',shell)
        self.assertNotIn('Client Wins & Graded Picks',shell)
        self.assertIn('/bpv-stadium-dashboard.js?v=floating-account-20261130',client)

    def test_floating_account_window_has_arrow_and_outside_dismissal(self):
        shell=(FRONTEND / "bpv-stadium-dashboard.js").read_text(encoding="utf-8")
        css=(FRONTEND / "bpv-themes.css").read_text(encoding="utf-8")
        self.assertIn('document.body.append(accountLinks)',shell)
        self.assertIn('function positionAccountPopover()',shell)
        self.assertIn('accountLinks.dataset.placement=placeAbove?"top":"bottom"',shell)
        self.assertIn('accountLinks.style.setProperty("--bpv-arrow-left"',shell)
        self.assertIn('!accountLinks.contains(event.target)',shell)
        self.assertIn('accountInitial.textContent=',shell)
        self.assertIn('accountMenu.dataset.access=vip?"vip":"free"',shell)
        self.assertIn('window.addEventListener("resize",positionAccountPopover)',shell)
        self.assertIn('window.addEventListener("scroll",positionAccountPopover,true)',shell)
        self.assertIn('.bpv-floating-account[data-placement="top"]::after',css)
        self.assertIn('.bpv-floating-account[data-placement="bottom"]::after',css)
        self.assertIn('.bpv-floating-account[hidden]',css)
        self.assertIn('@media(prefers-reduced-motion:reduce)',css)
        self.assertNotIn('bpv-account-chevron',shell)

    def test_market_only_renders_qualifying_fixtures_and_clears_stale_results(self):
        page=(FRONTEND / "market.html").read_text(encoding="utf-8")
        self.assertIn(".filter(item=>item.signals.length>0)",page)
        self.assertIn("Only matches with qualifying ",page)
        self.assertNotIn("No qualifying '+esc(cfg.title)+' signal for this fixture.",page)
        self.assertIn("latestPredictions=[];selectedKeys=new Set();currentSeason=null",page)
        self.assertIn("$('#overview').style.display='none'",page)
        self.assertIn("Waiting for the next prepared matchday.",page)

    def test_vip_recommendations_hide_unscheduled_h2h_archive(self):
        shell=(FRONTEND / "bpv-stadium-dashboard.js").read_text(encoding="utf-8")
        css=(FRONTEND / "bpv-themes.css").read_text(encoding="utf-8")
        page=(FRONTEND / "client.html").read_text(encoding="utf-8")
        self.assertIn("recPanel.hidden=true",shell)
        self.assertIn("recPanel.hidden=!sourceVerified||!predictions.length",shell)
        self.assertNotIn("Reviewed H2H patterns to watch",shell)
        self.assertIn(".stadium-side-panel[hidden]",css)
        self.assertIn("Current Matchday · VIP Market Watch",page)
        self.assertIn("Published Picks &amp; Results",page)
        self.assertIn("data.predictions",page)
        self.assertIn("premiumRoundKey(item)",page)
        self.assertIn("x.close>=Date.now()-600000",page)

    def test_adaptive_forward_labels_do_not_claim_guaranteed_wins(self):
        market=(FRONTEND / "market.html").read_text(encoding="utf-8")
        self.assertIn("function adaptiveInfo(p)",market)
        self.assertIn("function adaptiveInfo(p)",market)
        self.assertIn("High Alert · Odds increase",market)
        self.assertIn("Moderate Risk · Monitoring",market)
        self.assertIn("Possible pattern shift",market)
        self.assertIn("New pattern forward-verified",market)
        self.assertIn("adaptiveRisk",market)
        self.assertIn("$('#adaptiveNotice').hidden=true;",market)
        self.assertIn("Selections at a glance",market)
        self.assertNotIn("Pattern Test forward '+Number",market)
        self.assertNotIn("Pattern Test · Under observation (not validated)",market)

    def test_current_season_rate_and_recorded_odds_in_market_and_vip(self):
        market=(FRONTEND / "market.html").read_text(encoding="utf-8")
        vip=(FRONTEND / "client.html").read_text(encoding="utf-8")
        self.assertIn("function seasonAndOdds(p)",market)
        self.assertIn("current_season_win_rate_pct",market)
        self.assertIn("Recorded odds ",market)
        self.assertIn("quote_status==='recorded_current_round'",market)
        self.assertIn("Odds unavailable",market)
        self.assertIn("seasonAndOdds(p)+",market)
        self.assertIn("adaptiveInfo(p)+",market)
        self.assertIn(".stadium-market-shell :is(.fixtureList,.grid) .signal",market)
        self.assertIn("color:var(--bpv-link)!important",market)
        self.assertIn("current_season_win_rate_pct",vip)
        self.assertIn("quote_status==='recorded_current_round'",vip)
        self.assertIn("odds.toFixed(2)",vip)
        self.assertIn("Percentage figures use completed matches in the current season",vip)
        # User-facing markets must not expose internal forward-validation ratios.
        self.assertNotIn("Pattern Test forward '+Number",market)

    def test_vip_market_direct_combo_and_specific_alert_disclosures(self):
        page=(FRONTEND / "client.html").read_text(encoding="utf-8")
        self.assertIn("async function changeVipCombo(pick,button)",page)
        self.assertIn("'/api/client/vip-combo'",page)
        self.assertIn("round_id:String(data.next_round_id)",page)
        self.assertIn("data.saved_selection_keys=result.saved_selection_keys",page)
        self.assertIn("if(data.combo_editable)",page)
        self.assertIn("toggle.setAttribute('aria-pressed'",page)
        self.assertIn("vipRiskDetails(warning)",page)
        self.assertIn("w.reason==='UNUSUAL_ODDS_INCREASE'",page)
        self.assertIn("w.reason==='SELECTION_COUNT_SURGE'",page)
        self.assertIn("w.quoted_odds",page)
        self.assertIn("w.current_count",page)
        self.assertIn("Moderate Risk · Monitoring",page)
        self.assertIn("Possible pattern shift",page)
        self.assertIn("New pattern forward-verified",page)
        self.assertIn("vipRiskFacts",page)
        self.assertIn("disclosure.dataset.level=line.level",page)
        self.assertIn("block.append(disclosure)",page)
        self.assertNotIn("alert.textContent='Unusual market activity · review carefully'",page)

    def test_pattern_risk_lifecycle_is_source_scoped_and_not_fixed_odds(self):
        engine=(FRONTEND.parent / "backend" / "adaptive_market_engine.py").read_text(encoding="utf-8")
        risk=(FRONTEND.parent / "backend" / "pattern_risk_lifecycle.py").read_text(encoding="utf-8")
        self.assertIn("risk.observe(risk_con,season,next_md",engine)
        self.assertIn("activated.extend(verified_alternatives)",engine)
        self.assertIn("risk_states_active",engine)
        self.assertIn("first_alert_md",risk)
        self.assertIn("challenger_frozen_md",risk)
        self.assertIn("MODERATE_RISK",risk)
        self.assertIn("POSSIBLE_SHIFT",risk)
        self.assertIn("NEW_PATTERN_VERIFIED",risk)
        self.assertIn("RECOVERED",risk)
        self.assertNotIn("odds>2.0",risk)
        self.assertNotIn("odds>2.5",risk)

    def test_reusable_matchday_status_across_all_member_routes(self):
        shared=(FRONTEND/"bpv-live-status.js").read_text(encoding="utf-8")
        layout=(FRONTEND/"bpv-stadium-dashboard.js").read_text(encoding="utf-8")
        styles=(FRONTEND/"bpv-themes.css").read_text(encoding="utf-8")
        for route in ("client.html","market.html","picks.html"):
            source=(FRONTEND/route).read_text(encoding="utf-8")
            self.assertIn('/bpv-live-status.js?v=20261130',source)
            self.assertLess(source.index('/bpv-live-status.js'),
                            source.index('/bpv-stadium-dashboard.js'))
        for heading in ("Official Feed","Season","Playing Now","Up Next","Last Verified"):
            self.assertIn(heading,shared)
        self.assertIn('window',shared)
        self.assertIn('root.BPVLiveStatus=Object.freeze({create})',shared)
        self.assertIn('"/api/virtual/season-status"',shared)
        self.assertIn('data-state',shared)
        self.assertIn('lastValid?.verified_at_utc',shared)
        self.assertIn('timeZone:EAT',shared)
        self.assertIn('formatWindow(lastValid?.active_round)',shared)
        self.assertIn('formatWindow(lastValid?.next_round)',shared)
        self.assertIn('setInterval(repaint,1000)',shared)
        self.assertIn('setInterval(()=>',shared)
        self.assertIn('root.BPVLiveStatus',shared)
        self.assertIn('const liveMatchday=window.BPVLiveStatus?.create',layout)
        self.assertIn('if(isMarket)main.prepend(liveFeedHost)',layout)
        self.assertIn('liveMatchday?.subscribe(next=>',layout)
        self.assertNotIn('readSeasonStatus()',layout)
        self.assertIn('@container bpv-matchday (max-width:740px)',styles)
        self.assertIn('container-type:inline-size',styles)
        self.assertIn('prefers-reduced-motion:reduce',styles)
        self.assertIn('bpv-live-progress-fill',styles)

    def test_winproof_marquee_runs_with_two_approved_images_and_scales_to_width(self):
        homepage=(FRONTEND/"index.html").read_text(encoding="utf-8")
        admin=(FRONTEND/"admin.html").read_text(encoding="utf-8")
        self.assertIn("winProofCount",homepage)
        self.assertIn("data.approved_count",homepage)
        self.assertIn("Math.ceil((viewport+cardWidth)",homepage)
        self.assertIn("track.append(original,mirror)",homepage)
        self.assertIn("track.classList.add('moving')",homepage)
        self.assertNotIn("if(list.length>=3)",homepage)
        self.assertIn("ResizeObserver",homepage)
        self.assertIn("prefers-reduced-motion: reduce",homepage)
        self.assertIn("winProofAttributions",admin)
        self.assertIn("archive_base64:archive,redaction_confirmed:true,attributions",admin)

    def test_landing_community_highlights_use_approved_api_without_fake_profiles(self):
        page=(FRONTEND/"index.html").read_text(encoding="utf-8")
        self.assertIn('id="communityProofs"',page)
        self.assertIn('id="communityProofGrid"',page)
        self.assertIn('class="communityProofGrid"',page)
        self.assertIn('renderCommunity(data.featured_community)',page)
        self.assertIn('item.status===\'approved\'',page)
        self.assertIn("item.source_type==='member'||item.source_type==='whatsapp'",page)
        self.assertIn('communitySection.hidden=cards.length===0',page)
        self.assertIn('setInterval(refreshHighlights,90000)',page)
        self.assertIn('communityGrid.replaceChildren(...cards)',page)
        self.assertIn('grid-template-columns:repeat(4,minmax(0,1fr))',page)
        self.assertIn('prefers-reduced-motion:reduce',page)

    def test_admin_warning_is_compact_and_does_not_toggle_checkbox(self):
        page=(FRONTEND/"admin.html").read_text(encoding="utf-8")
        self.assertIn('summary.textContent="High Alert · Unusual odds increase · Details"',page)
        self.assertIn('warning=document.createElement("details")',page)
        self.assertIn('warning.className="patternOddsWarning"',page)
        self.assertIn('body.className="patternOddsBody"',page)
        self.assertIn('Earlier observed range',page)
        self.assertIn('Current recorded odds',page)
        self.assertIn('if(warning)parent.append(warning)',page)
        self.assertIn('parent.append(row);',page)
        self.assertNotIn('row.append(warning)',page)
        self.assertNotIn('warning.textContent="RED FOLDER',page)
        self.assertIn('.patternOddsFacts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr))',page)
        self.assertIn('word-break:normal',page)
        self.assertIn('An unusual price does not guarantee a win or loss.',page)

    def test_admin_win_proof_queue_compact_paginated_and_archived(self):
        admin=(FRONTEND/"admin.html").read_text(encoding="utf-8")
        self.assertIn('<option value="pending" selected>Pending review</option>',admin)
        self.assertIn('id="winProofQueueCounts"',admin)
        self.assertIn('id="winProofPager" hidden',admin)
        self.assertIn('class="winProofImportPanel"',admin)
        self.assertIn('id="adminWinProofList" class="winProofQueueList"',admin)
        self.assertIn("'&page='+winProofPage+'&per_page=12'",admin)
        self.assertIn('let winProofPage=1;',admin)
        self.assertIn("winProofPage=Number(result.page)||1;",admin)
        self.assertIn("preview.className='winProofQueuePreview'",admin)
        self.assertIn("if(serial!==winProofRequestId)return;",admin)
        self.assertIn("item.status==='approved'",admin)
        self.assertIn("await decideWinProof(item.id,'approved')",admin)
        self.assertIn("await decideWinProof(item.id,'rejected')",admin)
        self.assertIn("()=>loadWinProofReviews(true)",admin)
        self.assertIn('.winProofQueueItem{',admin)
        self.assertNotIn('id="adminWinProofList" class="grid"',admin)

    def test_shared_theme_scripts_parse(self):
        for name in ("bpv-themes.js","bpv-stadium-dashboard.js","bpv-live-status.js"):
            result=subprocess.run(["node","--check",str(FRONTEND / name)],
                capture_output=True,text=True,timeout=15,check=False)
            self.assertEqual(result.returncode,0,result.stderr)

    def test_inline_scripts_parse(self):
        for page in sorted(FRONTEND.glob("*.html")):
            scripts = re.findall(
                r"<script(?:\s[^>]*)?>([\s\S]*?)</script>",
                page.read_text(encoding="utf-8"), flags=re.IGNORECASE,
            )
            for index, script in enumerate(scripts):
                if not script.strip():
                    continue
                with self.subTest(page=page.name, script=index):
                    check = subprocess.run(
                        ["node", "--check"], input=script, text=True,
                        capture_output=True, timeout=15, check=False,
                        encoding="utf-8", errors="replace",
                    )
                    self.assertEqual(check.returncode, 0, check.stderr)


if __name__ == "__main__":
    unittest.main()
