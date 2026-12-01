# BPV — Comprehensive Project Handover
**Repository:** https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor  
**Product name:** BPV / BetPawa Virtual Predictor  
**Original detailed handover prepared:** 29 November 2026; **last continuity update:** 1 December 2026 (Africa/Kampala, UTC+3)  
**Historical source baseline of sections 0–45:** main at 2772f838685ee60c711084a8eefc3e126d217274; **newest verified production release before this documentation update:** da0b5903e522450fcce874d3c08dee282e8ab872 (PR #109)  
**Canonical production website:** https://bpvirtual.cc.cd/  
**Production administrator:** https://bpvirtual.cc.cd/admin  
**Secondary Railway-generated domain:** https://bpvirtual.up.railway.app  
**Audience:** Any future AI assistant, developer, maintainer or independent reviewer. **Canonical location:** docs/HANDOVER.md. **Read first:** [docs/START_HERE.md](START_HERE.md), then this entire handover. Sections 0–45 preserve historical decisions; sections 46–54 cover the most recent release and documentation history.

> **Scope and provenance.** This document combines a direct review of the main branch, included research/policy documents, confirmed GitHub Actions and Railway deployment records, and product requirements the owner communicated during prior BPV development. Some older repository documents describe earlier releases and may conflict with current code. Treat CURRENT CODE, actual production configuration and recent verified provider responses as authoritative for behavior; treat product intentions and older notes as requirements or historical context, not necessarily implemented features. No passwords, API keys, session tokens, database exports, or customer information are included.

---

## How to use this permanent handover (2026-12-01)

**This is the complete history and operating context of the BPV project, not a generic technical README or a document addressed only to Claude.** It preserves all previous decisions, reversals, incidents, release descriptions and owner preferences. Do not trim the historical sections when refreshing it; add dated entries and distinguish changes from verified runtime behavior. Specific older sections may describe superseded implementation states, such as the former WINS navigation, old one-pick-per-fixture storage limitations, Render plans, old themed layouts and the 29 November baseline.

**Canonical documentation structure:**
- [START_HERE.md](START_HERE.md) — concise takeover sequence and a reusable prompt for a new AI/chat.
- [HANDOVER.md](HANDOVER.md) — this full chronological technical and product handover.
- [reports/2026-12-01/report.md](reports/2026-12-01/report.md) — independent, dated end-to-end progress and risk report.
- [history/COMMITS.md](history/COMMITS.md) — every commit reachable in `main` at the 1 December baseline (278 entries), original public messages and links to exact line-level GitHub diffs.
- [history/PULL_REQUESTS.md](history/PULL_REQUESTS.md)
- [history/PR_SOURCE_COMMITS.md](history/PR_SOURCE_COMMITS.md) — all 883 recorded branch/source commit occurrences (821 unique SHAs) from the original 110 PRs, including unmerged/closed work. — every PR #1–#110, its original scope, dates, merged/unmerged state, and changed-files links; covers feature-branch decisions missing from squash-merges.
- [README.md](README.md) — repository documentation index; policy and deployment reference documents remain at repository root until deliberately migrated.

**Source snapshot verified on 1 December 2026:** the historical shipping code is main commit `da0b5903e522450fcce874d3c08dee282e8ab872` (PR #109, CI 335 passing tests), followed by documentation-only PR #110 and main commit `18275bb22f5bb7e13940ba7758976a5604a39aee` (Railway SUCCESS). This further documentation reorganization will introduce its own PR and commits after that cutoff and is described in section 54 and the dated report. Future agents must verify the new main HEAD and deployment rather than relying on this static historical checkpoint.

**Why linked GitHub diffs matter:** Even 278 full commit messages and 110 PR narratives do not enumerate every changed source line in human prose. Each archived SHA/PR entry links to the exact GitHub diff. That is the reproducible record of every modification available in the repository; do not invent vanished pre-Git or deleted branch history.

---

> **CURRENT STATE — 1 DECEMBER 2026.** This is a continuous historical and operational handover, not a fresh project specification. BPV already exists, serves real clients and requires careful data preservation. Earlier sections sometimes describe superseded user interfaces, old release branches and a 29 November baseline. **Use sections 46–53 at the end of this file, BPV_CHATGPT_START_HERE.md, and the current main branch for the latest reality.** Latest inspected main and Railway deployment before this documentation change: da0b5903 (PR #109), SUCCESS; GitHub test run for PR #109 passed 335 tests. Source control and live deployment must be rechecked in each new conversation. No secrets are transferred in this document.

---

## Latest progress update — 29 November 2026: Interactive BPV sitewide UX

**Owner goal:** The entire website should feel responsive, lively and clearly interactive—not only buttons in Stadium Neon. Preserve existing subscription, market, payment, research and publishing behavior, but provide visible, consistent and accessible feedback on every page. The user may supply new theme palettes in future; the shared components must inherit CSS palette variables rather than hardcode colors.

**Implemented on branch `feature/sitewide-interactive-feedback`:**
- `frontend/bpv-themes.js` defines a common `BPVUI` API. Explicit `BPVUI.toast(message,{kind})` messages show after genuine actions; they are dismissible, screen-reader accessible, never insert HTML or scrape sensitive form data, and auto-dismiss after short time. Existing in-page feedback remains intact.
- Shared click/tap ripple on actionable buttons, hover/focus transitions and animated state changes. The code honors reduced-motion settings and does not intercept API or form submissions.
- Same-origin **page navigation** shows a slim progress strip. In-page anchor jumps, new-tab links, keyboard modifier shortcuts, current-page navigation, and forms do not fake progress. Browser `pageshow`/`pagehide` reset it.
- Connectivity feedback only reacts to browser online/offline events, informing users when live retrieval may fail or resumes. This is a connectivity hint, not proof betPawa data is live or confirmed.
- Required visible form fields show validity feedback after they are edited. Password and hidden fields are deliberately excluded; no credentials or form values are sent, logged or displayed.
- A floating **Back to top** control appears after scrolling far down. Disabled state and preference for reduced motion are respected.
- `frontend/bpv-themes.css` provides shared palette-adaptive toast, navigation progress, selection flash, ripple, card/table hover, required-field states, responsive placement and reduced-motion settings.
- Page integration: `frontend/admin.html` preserves inline notices and adds toasts to existing admin action feedback; `client.html` does the same for user actions; `picks.html` shows action and settlement feedback but suppresses routine paginated loading banners; `market.html` gives immediate save/remove-selection toasts; `purchase.html` gives real, non-sensitive VIP wallet/purchase-request success or failure feedback. All existing backend routes and permission checks are unchanged.
- `tests/test_frontend_js.py` verifies the shared component, safe text-only messaging, site-wide page hooks, motion preferences, retained business action paths and JS syntax.

**Important boundaries:** No fabricated win/loss, odds, API status, or fake live-feed changes; the new visual feedback is *only* tied to real actions and browser events. A progress strip indicates navigation, not source-data completion. Do not auto-confirm payment, delete accounts, place bets, modify balances, or change markets. The UX is designed for all theme colors with exactly the same features.

**Acceptance checks:** Test on desktop/mobile and at least a light and dark theme: click buttons (ripple and press), save/remove a prediction (toast), submit/admin publish (toast), click internal page links (progress), scroll far (top button), edit a required field (validity feedback), toggle offline/online (connection banner), keyboard focus, and reduced motion. A successful CI run plus Railway health do not replace manual browser checks.

**Release status:** Verify branch PR, CI, merged main SHA, and Railway exact production deployment before declaring it live. Record follow-up visual polish with screenshots rather than assuming all layouts are perfect.

---

## Latest progress update — 29 November 2026: Direct Premium Publish and unified confirmation dialogs

**Owner feedback:** The browser-native `bpvirtual.cc.cd says: Publish 1 selected fixture/market pick(s)?` popup on admin Pattern Test is redundant, visually inconsistent with the themes, and interrupts the publishing flow. The owner explicitly wants the existing **Publish to Premium Picks** button to perform that action without a secondary confirmation. Other browser-native `confirm()`, `prompt()`, and `alert()` experiences should become more polished and responsive.

**Implementation on branch `feature/theme-dialogs-direct-premium-publish`:**
- In `frontend/admin.html`, `publishPatternSelections()` directly submits the explicitly checked fixture/market entries to the **existing protected admin endpoint**, `POST /api/admin/pattern-test/publish`. **No extra confirmation**; successful/failed outcomes remain visible in the existing admin feedback. **Nothing is auto-published** merely by selecting markets, running a hunt, or changing themes.
- The server still independently verifies the current authenticated administrator, same-origin write protection, completed research job ID, provider-confirmed trading window, exact eligible fixtures/markets, duplicate/expiry checks and atomic database transaction. Removing the unnecessary client popup does not bypass any of these safeguards.
- `frontend/bpv-themes.js` exposes `BPVDialogs.confirm(message,options)`, `BPVDialogs.prompt(message,defaultValue,options)` and `BPVDialogs.alert(message,options)`: asynchronous, accessible native `<dialog>` elements rendered within BPV with Cancel/Escape support and queued interactions.
- `frontend/bpv-themes.css` styles confirmations, destructive warnings, audit-detail forms, focus states, backdrop and entrance transitions using the active theme palette; mobile screens and reduced-motion preferences are supported.
- `frontend/admin.html`, `client.html`, `picks.html`, `market.html` migrate browser-native alerts, prompts and confirms to those components. Destructive account deletion, payment verification, commission reversal, withdrawal payout confirmation, contributor attribution and public proof publication **retain explicit manual review**; they have not been converted to one-click actions.
- Confirmation prompts that request a rejection reason now distinguish Cancel from an intentionally blank response; rejected transactions must not accidentally proceed when the dialog is dismissed.
- Regression tests verify that the Premium Publish handler contains no confirm while other critical admin actions still have a confirmation, that the themed dialogs exist, and that no native browser prompts remain in the four interactive pages.

**Manual acceptance:** In Admin → Pattern Test select a valid market, click Publish, and verify immediate server action and clear success/error message without a `bpvirtual.cc.cd says` browser popup. Test a destructive action's cancellation in the new theme-aware dialog, ensure no side effect occurs, and check an input dialog (e.g. withdrawal reference), including Escape and missing required text. Check on desktop/mobile and under every BPV color theme. **Only claim deployed when PR merged, GitHub checks pass and Railway reports the exact commit as SUCCESS.**

---

## Latest progress update — 29 November 2026: Interactive controls, sidebar minimization and per-pick league labels

**Owner requests:** Make BPV's shared site feel more live and responsive: all themes should highlight buttons on hover and show actual pressed/click feedback; Refresh buttons should animate **while their real requests are in flight**; the desktop side navigation should be minimizable without removing links; the VIP Picks table should show each pick's league rather than relying on an aggregate league count. The owner also plans to add more theme choices later, so avoid hardcoding feature behavior to particular theme names.

**Implementation on `feature/ui-feedback-collapsible-sidebar`:**
- `frontend/bpv-themes.css`: shared hover glow, pressed-scale feedback, keyboard focus outlines, spinner class and reduced-motion handling for controls on **every theme**. Effects use the current palette variables rather than forcing Stadium Neon colors on light themes.
- `frontend/bpv-themes.js`: shared `window.BPVFeedback.run(button, asyncAction)` helper toggles `aria-busy`, disables duplicate refresh clicks, shows an animated spinner, and restores controls after the real asynchronous action settles, even after a request failure. Generic short-lived click feedback is also applied to buttons and sidebar links without changing what they do.
- `frontend/client.html`, `admin.html`, `market.html`, `picks.html`: manual refresh actions (Premium Picks, recommendations, H2H research, referrals, analytics, admin premium list, win-proof list, pattern odds, market results and My Picks Hub) use shared refresh feedback. Existing background refreshes still run without artificial spinners.
- `frontend/bpv-stadium-dashboard.js`: desktop `Minimize sidebar` / `Expand sidebar` button with accessible label, icon-rail mode and retained local preference under `bpv-sidebar-collapsed-v1`. The same actual navigation links, permissions and URLs remain in the DOM. Mobile keeps its existing accessible slide-in drawer (no cramped icon-only drawer on a small screen).
- `frontend/client.html`: a **League** column in **both Latest Picks and Past Results** for each actual published row, using the source's persisted league metadata (or “Unspecified” for old entries lacking it), separate from the summary at the top.
- `tests/test_frontend_js.py`: checks all four refresh page integrations, VIP league column, theme-independent sidebar collapse, spinner, `aria-busy` and reduced-motion styles.

**Expected behavior:** A mouse hover shows a subtle color-coordinated light/glow; mouse/keyboard press provides instant feedback; Refresh spins until the request finishes, including proper failure cleanup. On desktop the left sidebar toggles between a full text sidebar and a narrow, fully navigable icon rail; the choice remains when opening another member page. On mobile the menu continues to slide in. Theme changes must never create, hide or authorize a feature. VIP predictions show a league label on every pick in Latest Picks and Past Results.

**Release acceptance:** Check Chromium desktop, keyboard focus, reduced-motion preference, mobile sidebar, all theme variants and all refresh buttons. CI passing and Railway readiness do not replace this authenticated visual smoke test. Preserve existing admin processing, source odds, selection grading and subscriber data. **Release/commit state must be verified independently before claiming live deployment.**

---

## Latest progress update — 29 November 2026: Pattern Test large-cache error and theme parity

**Owner report:** The admin Pattern Test showed `ValueError: At most 50,000 historical fixtures per request.` after running Retrieve History & Hunt Patterns. The owner also reported that client features appeared/disappeared or changed position when selecting a different theme, and explicitly wants all themes to follow the same dashboard arrangement while retaining separate colors.

**Root cause 1 — historical limit leakage:** `backend/pattern_rotation.py::_normalize` has a 50,000-row safety cap for user/ad-hoc analyses. The in-process season history hunter reused that normalization directly on the accumulated server-owned settled-round archive. The large cache is not an untrusted CSV request, so that cap incorrectly prevented the job from completing.

**Fix:** Preserve the original 50k guard for ordinary research inputs. Introduce a bounded `max_fixtures` override for the trusted, server-collected historical research path, currently 250k. Before normalization, restrict cached records to the current plus selected provider-listed past seasons and the explicitly chosen league subset. Keep duplicate fixture validation and source coverage checks intact; do not silently truncate historical records or fabricate missing matchdays. Tests cover ordinary cap enforcement, the larger internal bounded path and league filtering. For substantially larger future archives, migrate to incremental, per-league/per-season streaming rather than continually increasing the in-memory ceiling.

**Root cause 2 — theme-specific structure:** `frontend/bpv-stadium-dashboard.js` already mounts a shared sidebar and richer dashboard components, but some CSS selectors only displayed `.stadium-overview` and `.stadium-rail` for `data-bpv-theme="stadium"`; other themes used a different number of columns and did not show the same sections.

**Fix:** A shared end-of-file CSS layout applies the same sidebar + main workspace + supplementary panel structure to every theme. It makes saved-picks stats, Current-Round H2H research, and ROI calculator visible for all palettes. Light/Forest/Ocean/Sunset/Violet/Midnight/System use their own `--bpv-*` colors for surfaces, text and accents, while Stadium Neon keeps its glass treatment. Preserve existing account-scoped APIs, auth checks, predictions, navigation and feature behavior. Tests guard the common layout selectors. Desktop and mobile visual smoke checks remain important, especially at ~760px, ~1180px breakpoints and while opening the menu.

**Release state:** Feature branch `fix/pattern-history-cap-unified-themes`. Verify PR checks, merged main SHA and Railway SUCCESS before calling this live. Once deployed, re-run the Pattern Test on All seven leagues and verify it finishes without the 50k ValueError. Confirm a partial selected-league run returns only those cards. Switch all themes without reload and confirm navigation/sections/results persist. No database or payment migration is included.

---

## Latest progress update — 29 November 2026: VIP Latest Picks vs Past Results

**Owner clarification:** The VIP dashboard should not mix older matchdays into the live recommendations. Instead, show only the **latest published virtual matchday** in **Latest Picks**, including its FT score and WON/LOST status once officially settled. Older published matchdays and results belong in a separate **Past Results** tab within the existing VIP Predictions section.

**Implemented on `feature/vip-latest-picks-history-tabs`:**
- `frontend/client.html` now has two accessible tabs (`Latest Picks`, `Past Results`) under VIP Top Recommended Premium Picks; the previous `View older picks` toggle is removed.
- Group published rows by exact date, season ID, matchday and betting window. The latest display includes **only one most recently scheduled published round**, with all independently selected fixture/markets in that round. All other rows go to Past Results. A matchday whose betting window closed more than 24 hours ago cannot appear as **live/latest** just because no newer picks were published. Its retained history remains visible under Past Results.
- The latest round **remains visible after the betting window closes** (within the recency window) to show source-confirmed FT scores and independent market WON/LOST; when source settlement is unavailable, it explicitly remains PENDING. Never prefill scores or fabricate grading.
- Both views use the same existing authenticated `/api/premium-picks` endpoint, whose server-side result tracking persists grades and retains past records for 30 days. No second database or duplicate settlement method.
- Frontend regression checks protect the tab structure and newest-round partition. This changes only VIP Picks presentation: **not** My Combo, subscription permissions, finance, admin publishing, research engine or main navigation.

**Validation:** Check on desktop and mobile with several published rounds on the same day. Latest Picks must display only the newest source matchday (but all its markets and leagues). Past Results must display earlier round picks and their results. After official score settlement, Latest Picks should show the score and market-specific WON/LOST without moving immediately to Past Results; it moves out of latest once a newer round is published or after the 24-hour recency window. Old 13 November seeded picks must **not** appear as live latest recommendations. The 30-day retention window applies to the API, and should not imply indefinite history. Verify a fresh main GitHub CI run and Railway release before describing this as deployed.

---

## Latest progress update — 29 November 2026: Premium Picks stale heading and settlement repair

**Live user report:** Client dashboard at `/client#premiumPicksSection` still displayed “Friday, 13 November 2026 · English Virtual League” while presenting newly published matchday selections from other leagues (Spanish, German, French, Dutch, Portuguese). Their status remained “Awaiting official FT score” after settlement.

**Root causes confirmed from main at commit `693c99e4`:**
1. `frontend/client.html` hardcoded the **November 13, English-only heading**, completely independently of actual `premium_pick_entries` returned by the endpoint.
2. `premium_picks.attach_results()` called `feed.completed_premium_rounds(due)` with the provider's default **English-only** result reader. New selections already supported all seven leagues, so their outcomes often could not be graded.
3. Published Premium entries originally did not store the actual provider league or source fixture position; it depended on abbreviation/name matching only.
4. Premium outcome grades were cached in the Python process memory (`_RESULTS`), disappearing on deploy/restart, and dashboard snapshot hid entries after just 24 hours.

**Scoped repair under PR #57 `fix/premium-current-date-multileague-results`:**
- `frontend/client.html`: replace the hardcoded date/league with a dynamic EAT date summary from the actual published records, add an explicit per-row Date (EAT), and accurately indicate the number of leagues in the returned shortlist. By default **show today's/yesterday's picks**, while preserving a `View older picks` control to reveal historical data rather than presenting November 13 as current.
- `backend/premium_picks.py`: add non-destructive SQLite columns for `league`, `target_position`, `result_status`, `ft_score`, `result_summary`, `graded_at`, preserving all existing entry IDs and publication data. New Pattern Test published picks save their exact verified league and source fixture position. Existing legacy rows retain an empty/unknown league; their historical results are matched only if unambiguous. Editing a fixture or market clears an obsolete cached result rather than applying the former fixture's grade.
- Fetch **all-league** official settled results for premium picks, use exact league and fixture identity, and allow source-position fallback only for source-confirmed league/position from a verified Pattern Test publication.
- `frontend/admin.html` + `backend/main.py`: the **manual** Premium Publisher also offers an explicit seven-league selector. The API accepts optional league metadata, defaulting legacy English entries safely and preserving existing item league when editing without providing it.
- Persist result grades atomically in SQLite instead of relying solely on in-memory cache; previously graded outcomes remain after deployment. Retain history for 30 days, with recent picks shown first in the client UI and older records behind an explicit toggle. Automatically poll unverified source rounds within the first 7 days after betting closes, rather than repeatedly loading old November 13 rounds forever.
- Tests: confirm cross-league results, same fixture under multiple markets, durable grades through a simulated restart, and original legacy records after migration.

**Important limitations:** An already published older non-English entry from before the change may have no league/position metadata. Its historical result can be recovered if the exact fixture is unambiguously identifiable from the provider; otherwise it must remain PENDING rather than guess. If necessary, backfill identity from trusted original source payloads/round cache only. Live authenticated settlement is still a required smoke test, independent of CI green and startup 200.

**Release:** This section records the intended fix; check PR #57 merge commit, GitHub Actions outcome and Railway health **before** claiming deployment. The changes do not amend customer balance, subscriptions, payment ledger or navigation.

---

## Latest progress update — 29 November 2026: Personal My Combo from Pattern Test

**Owner requirement:** From the Pattern Test next-matchday research cards, select one or more eligible fixtures/markets and choose to **publish to Premium Picks**, **add privately to My Combo**, or both. A given match may have independent BTTS Yes and Over 2.5 selections. The site must later track each individual choice against official betPawa scores and show PENDING, WON or LOST, with personal hit rates.

**Current implementation on feature branch `feature/pattern-test-multi-league-select`:**
- Admin Pattern Test has separate **Add N markets to My Combo** and **Publish N markets to Premium Picks** actions, using the same checked fixture/market boxes but **different endpoints and storage effects**.
- The admin-only `POST /api/admin/pattern-test/combo` verifies the current completed hunt's exact job ID, validates market choices against the actual report, and saves under the signed-in admin's account user key; it does **not** publish to VIP and does **not** place a bet.
- `backend/db.py` uses the **existing** `user_prediction_batches` and `user_predictions` tables for selected personal picks, with one independent record per league/team/market. It preserves prior user records and supports selected-market deduplication. It rejects expired, stale or invented selections.
- The existing **My Picks Hub** (`/client/picks`) reads account-scoped selections and computes personal wins, losses, pending, and graded hit rate.
- `backend/providers/betpawa.py` supports the previous English-only Premium result reader and an opt-in all-league settled-round result lookup for My Combo. `POST /api/client/picks/refresh` resolves pending selections using source-completed explicit season/matchday pairs, then applies the existing `grade_user_predictions` official FT market grader.
- `frontend/picks.html` keeps its manual Refresh outcomes button, plus automatically attempts settlement while My Picks Hub remains visible after a pending round's known close time + finality buffer. Missing scores must remain PENDING rather than being guessed.
- `tests/test_pattern_combo.py` covers per-account isolation, two markets on one fixture, cross-league selections, duplicate behavior, strict report choice validation and correct WON/LOST settlement.

**Do NOT conflate outcomes:** A saved My Combo item is a personal research selection, not an actual placed bet or money won. Premium Picks is an owner publication to subscribers, and a separate transaction from saving My Combo. Continue to grade each selected market independently even if they refer to the same fixture. No ROI or wagering proof can be inferred without real recorded stakes, bet slip and odds.

**Live verification pending:** a signed-in administrator should select markets from Pattern Test, add them to My Combo, open /client/picks, wait for the official settled matchday, and verify per-market wins/losses. Also confirm correct behaviour when an older round is no longer in the current prediction context, with the exact historical round lookup. The tests are necessary but not proof of complete live operation.

---

## Latest progress update — 29 November 2026: Combined-league Pattern Test filtering

**Owner request:** On mobile, the Pattern Test league dropdown previously offered only one league or all seven. The owner wants to choose **any combination** of the seven leagues in a single historical hunt—for example English + Spanish + Italian—without being forced to include the rest.

**Implementation in `feature/pattern-test-multi-league-select` (also covers multi-market Premium Picks):**
- `frontend/admin.html`: a mobile-friendly expandable league picker with **seven independent checkboxes**, **Select all**, **Clear**, and a compact label summarizing the selection. The default remains all seven; no selection blocks the hunt button.
- The UI sends `league=English,Spanish,Italian` (URL-encoded) to the existing `POST /api/admin/pattern-test/history/start`; selecting all seven preserves `league=all`; selecting one preserves the legacy behavior.
- **Additional owner requirement:** Each fixture now supports independently checking multiple qualifying markets (e.g. BTTS Yes **and** Over 2.5) for one publish batch. Frontend displays selected **market entries**, not only checked fixtures.
- `backend/pattern_season_hunt.py`: `selected_leagues` and `canonical_league_selection` strictly validate comma-separated league names, deduplicate selections, reject unknown/blank values, preserve the official English → Spanish → Italian → German → French → Dutch → Portuguese order, and filter the report to only the selected leagues. Canonicalized job settings keep in-progress-hunt conflict checks accurate.
- `tests/test_pattern_season_hunt.py`: regressions for subset filtering, stable order, duplicates, all-leagues compatibility and invalid inputs.
- **Scope safeguard:** the common historical provider cache can still collect all leagues' settled rounds; this selection restricts which leagues are *analyzed and displayed*. It does not necessarily reduce underlying provider requests sevenfold. The manual Premium Picks publishing and live odds refresh still operate on exact returned report selections.
- **Premium migration:** `backend/premium_picks.py` atomically migrates the legacy `UNIQUE(date_eat,season,matchday,fixture)` key to `UNIQUE(date_eat,season,matchday,fixture,selection)` on first open, preserving record IDs, timestamps, enabled/edited status and existing values. `publish_pattern_batch` allows multiple **distinct** markets on one fixture, still rejects repeating the same fixture+market, and commits or rolls back the entire batch.
- **Publishing regression tests:** `tests/test_pattern_publish.py` and `tests/test_premium_picks.py` cover same-fixture different-market publishing, duplicates, batch atomicity and migration integrity. Existing independent selection grading remains in place.

**Acceptance checklist:** Select 2–4 leagues on desktop/mobile, run Pattern Test, ensure only those league cards appear in betPawa order, confirm all-league mode remains unchanged, test no-selection validation, refresh odds for a returned fixture. Select BTTS Yes + Over 2.5 for the same fixture and one market on another fixture; publish together; verify three independent Premium Picks entries, per-market results, client visibility and the rejection of true duplicates without partial publication. Avoid editing unrelated navigation. The final commit and deployment status must be verified separately.

---

## 0. Current progress, project vision and execution roadmap (read this first)

This section was added after the original handover so the incoming developer can see **where BPV stands now, where the owner wants it to go, and what to build next** before diving into the older implementation narrative. Read the dated verification notes carefully. The statuses are **not** promises that every route has been manually tested end to end.

### 0.1 Product mission and intended destination

BPV should evolve from a rule-based virtual-football predictor into a **traceable, data-driven virtual-football research and member publishing platform**. Its competitive feature is not “AI predicts football” but: independently retrieving betPawa's current and historic seasons; preserving results, quotes and league/fixture identity; discovering repeatable patterns; testing them across unseen seasons and live matchdays; showing evidence per league and market; and allowing a human administrator to select and publish rigorously screened matches to paying subscribers.

There are three interacting but separate product experiences:

1. **Research workstation (admin):** History retrieval and season coverage, AI-assisted pattern generation, reproducible backtests, prospective forward testing, reliable live Over/Under/BTTS/1X2 quote capture, odds comparison, result settlement, and manual decision-making.
2. **Subscription product (member):** Clear eligible picks, evidence and quoted odds, VIP/free permissions, My Combo, personal tracking, visible settlement, Premium Picks and consent-based Win Proof.
3. **Operations/business platform (owner):** One-place management of users, promotions, manual payments, referrals, wallets, contributor submissions, client support, analytics, audit trails and reliable deployment.

The longer-term aim is to reduce guesswork and manual back-and-forth between multiple AI assistants, not to auto-place bets. Strategies should remain **hypotheses until tested**; high win rates, short prices and selected historical examples cannot prove a future edge.

### 0.2 Project progress dashboard — 29 November 2026

| Workstream | Status at handover | What is concretely present | Remaining verification / delivery |
|---|---|---|---|
| GitHub / CI / Railway | **Deployed and CI-green** | main at handover-document commit `bfefa405`; GitHub Actions run `46272501390` succeeded; Railway corresponding deployment SUCCESS | Future commits require their own CI, production-health and live-flow verification |
| Public/client/admin web app | **Implemented** | Landing, login/signup, client market pages, dashboard, admin with major functional tabs | Manual mobile/accessibility and full journey checks |
| Original strategy engine | **Implemented; rules should remain frozen unless approved** | Backend-only rule definitions, multi-market predictions, personal selection and later grading | Revalidate older strategies with independent newer settled seasons; protect private logic |
| Historical archive retrieval | **Implemented, incomplete research coverage** | Actual/past season catalog, settled caches, Pattern Test historical job and progress | Import/verify sufficiently many entire past seasons, detect missing rounds/scores; source route resilience |
| Pattern Test — historical logic | **Implemented; evidence limited** | Winner/loser/both/position high-goal triggers, per-season screening, **select any combination of leagues**, 3+ current-source-matchday gate, rolling 3/5/10/23 MD windows | Stronger holdout / prospective trials, full matchday audit, broaden pattern families |
| Current next-matchday picks | **Implemented with safeguards** | Actual next-round fixture matching, alternative BTTS/Over/Under markets, confidence screening | Verify complete scores and valid upcoming fixtures at live run time; avoid stale candidates |
| Live bookmaker odds | **Partially functioning** | BTTS odds have appeared; full-time Over/Under parser, refresh and diagnostic endpoints exist | Critical: verify real O/U market structure and event-detail API, freshness, time stamp and quote identity |
| Pattern Test → Premium Picks / My Combo | **Multi-market upgrade and private combo tracking implemented; final live verification required** | Check several distinct markets for one fixture, publish as separate premium entries and/or save to the current account's My Combo; independent official outcome grading | Live authenticated publish/unpublish and My Combo WON/LOST test across 7 leagues; full team names may fail legacy validator |
| Premium Picks / featured section | **Implemented** | Manual editor, publication, toggles, settlement grading; separate conservative featured shortlist | Ensure member display reflects newly published picks and appropriate evidence/odds |
| Free Access | **Implemented with editable controls** | Admin releases, enabled market family selection and times | Confirm exact permissions for new categories and scheduling on production |
| Membership / plans / promos / payments | **Implemented with manual verification** | Admin users, invitations, VIP durations, promo quote, manual payment submissions/approval | Audit live account and purchase flows; do not automate payment confirmations without evidence |
| Referrals / wallet | **Implemented; payout controlled by flags** | Referral visits/signups/conversions, commission ledger, wallet-funded VIP, withdrawal review APIs | Verify referrer counts and withdrawals; keep external payouts disabled unless explicitly enabled and operational |
| Pattern partners / contributor rewards | **Implemented frameworks; policy disputed** | Pattern submission/review and separately gated contributor revenue share | Owner must resolve earlier “accepted → lifetime VIP” idea versus newer policy saying no automatic lifetime award |
| Win Proof gallery | **Implemented with moderation** | Image upload, owner/admin review and moderated public gallery | Production storage/access and privacy review; ensure no unverified winner claims |
| Admin analytics | **Implemented** | Online authenticated members, signups, VIP, revenue/referral summaries | Inspect actual production completeness and ensure honest metric labels |
| ML/automatic AI pattern discovery | **Future / research goal; not proven production-ready** | Historical pattern infrastructure and old experiments provide a starting point | Create candidate registry, walk-forward engine, forward validation and owner approval; no auto-activation |
| Continuous collector / settlement coverage | **Needs verification/improvement** | Cached rounds and manual/on-demand source refresh exist | Dedicated auditable collector with actual event+quote+settlement coverage, retention and gap alerts |

**Status legend:** “Implemented” means code/routes/tests exist; “deployed” means deployed artifact reported healthy; neither means every live business flow was manually exercised. “Partially functioning” means some source behavior has been observed but important missing cases remain. “Future” means owner direction, not a claimed completed feature.

### 0.3 Current user-facing flow and expected experience

**Research administrator:** Open /admin → Pattern Test; select all leagues or one league, highest-total vs highest-winner score and tie handling; run Retrieve History & Hunt Patterns; wait for collected rounds and inspect coverage; view league cards in English, Spanish, Italian, German, French, Dutch, Portuguese order; see rule, historical seasons passed/considered, current-season rate, recent matchday performance; check actual next fixture with eligible alternative markets and real current bookmaker odds; click Refresh live odds if prices are stale/missing; inspect diagnostics if O/U markets say No quote; select one market for each of one or many fixtures; confirm Publish selected to Premium Picks **and/or Add selected markets to My Combo** for personal outcome tracking; review published entries in the Premium Picks tab and personal selections in My Picks Hub; publish/unpublish/edit as needed. No prediction is auto-published.

**Subscriber:** Register or sign in → Free or VIP access rules → browse eligible market picks and Premium Picks → optionally save a personal combo / journal → see later settlement and win/loss evidence. A user selection, bookmaker odds display and betting activity are not the same event; BPV does not place the wager.

**Owner/operator:** Admin overview → review access/payment requests and manual settlement → manage subscriptions, allowed free markets, promotions, referral attribution, withdrawal claims, win proofs, contributor evidence and system health. Never assume a submitted payment proof is a received payment.

### 0.4 Product roadmap by priority and acceptance criteria

**Phase A — Production reliability and operational assurance (first priority)**

- Confirm newest running commit, GitHub Actions, Railway release, volume backup and a test restore. Protect account balances, referral records, payment evidence, subscriptions and other live SQLite data.
- Reproduce the real Pattern Test bulk-publish flow with a controlled, reversible admin test. Verify exact source fixture, EAT window, duplicate prevention, confirmation, published client visibility, eventual status/settlement and unpublish. Test English abbreviations and full team names in Italian/Spanish/Dutch/etc. **Acceptance:** one fixture and multi-fixture batch work or produce a clear reason with no partial writes, while no existing customer data is affected.
- Inspect production diagnostics for missing O/U prices. Compare exact betPawa UI/event-detail network requests to round-level JSON. **Acceptance:** true 2.5 and 3.5 Over/Under prices show for applicable fixtures when offered and tradeable; absent/suspended/closed prices remain explicitly unavailable; BTTS remains correct. Store a quote timestamp and source market ID if extending this interface.
- Verify app features after restart and migration and stop users receiving stale cards. **Acceptance:** clean startup, health 200, preserved subscriptions and available picks, no unnecessary changes in navigation.

**Phase B — Full historical coverage and scientifically useful validation**

- Build or improve a bounded, resumable season/backfill collector using the actual source catalog; record season ID, round ID, competition ID, MD, fixture position, teams, scores, timing, quote capture/settlement status, missing reasons and retry attempts. Distinguish *fetched* from *verified settled*.
- Produce a concise per-league coverage grid: available seasons, fully settled seasons, missing MDs, last verified MD, latest target. **Acceptance:** a season counts toward X/Y only when its required history is complete; no inflated denominator or invented records.
- Restore the historical archive documented in NEW_PATTERNS/README.md only from genuine source files and checksum/provenance; don't falsely claim older archives are already live.
- Formalize discovery/training seasons versus untouched validation, prospectively frozen candidates and future round settlement. Calculate wins/tests, baseline rate, season consistency, longest losing streak, relevant odds/ROI where offered, and uncertainty for many-rule searches. **Acceptance:** every displayed result can be traced to exact source season+MD+fixture+market and independently replayed.
- Provide optional research controls for **specific season, range of matchdays, league and market**, not just all-season pooled output. **Acceptance:** tests by day and by season are reproducible and clearly scoped.

**Phase C — Broader research and high-quality recommendations**

- Expand systematically beyond Over/Under/BTTS: 1X2 `1/X/2`, Double Chance `1X/X2/12`, HT/FT, next-round table-rank comparisons, same fixture position, highest win margin, winner vs loser, both home/away directions, and loss/recovery/transition hypotheses.
- Respect market semantics. `1X` is double chance and must not be mislabeled `1`; assess bets only where that market is offered by betPawa. Do not prioritize a high-odds market with an unverified low hit-rate.
- Implement an **AI Pattern Discovery Engine** as a supervised experimental workbench: candidate definition and unique ID, at least 30 independently verified tests, at least 60% screening hit rate, walk-forward / untouched holdout, audit of rejected ideas, and explicit admin acceptance before promotion. These minimums are owner-requested research screens, not guarantees of edge.
- Rank candidates by independent evidence and meaningful sample counts, with price availability and a clearly labelled past/current split; avoid false confidence from repeated correlated fixtures. **Acceptance:** pattern suggestions are reproducible and no research-only rule reaches customers without approval.

**Phase D — Member product improvements and publishing quality**

- Add a compact publication preview: selected fixtures with their exact chosen market, historic numerator/denominator, current numerator/denominator, last refreshed bookmaker odds, target round and EAT window. Warn when any price is missing/stale; avoid silently swapping markets.
- Support multiple **separate** Premium Picks markets for the same fixture (owner approved on 29 November 2026); update uses transactional schema migration and independent entry grading. Verify mobile grouping, duplicate protection and published client visibility.
- Preserve client navigation. Enhance VIP Top Recommended Premium Picks and the moderated Win Proof display; clear selected/settled status and accurate live quote provenance.
- Improve free-access user controls and explain locked/unlocked markets succinctly; test mobile responsiveness and error states.
- Consider configurable matchday-based notifications/alerts and owner review summaries later, without overwhelming users or spamming.

**Phase E — Long-term platform scale and business vision**

- Improve self-service onboarding and verification, referral funnel reporting (visits → registrations → verified paying referrals), wallet transaction explanations and admin client activity metrics, while respecting consent and privacy.
- Make finances independently auditable: payment receipts vs approved real transfer, commission locks, refunds/reversals, referral liabilities, manual withdrawals, contributor incentives and no duplicate credits.
- Reconcile pattern contributor reward promise (lifetime VIP versus gated revenue pool) **with owner approval**, then implement one clear, public policy.
- Upgrade the in-memory research job to a persisted queue / job ledger as needed, and migrate from single-replica SQLite only if scale demands it, with a tested and lossless migration. Add upstream feed health dashboards, backup restore drills and on-demand collector gap monitoring.
- Allow controlled AI research collaboration via shared experiment specs and source-of-truth reports; hypothesis proposals from Claude, Gemini or others should enter the same evaluation gate and cannot bypass reproducible testing.
- Broaden the validated predictor only where real outcome data and market quotes support an empirical advantage; do not promise profits or imply betting outcomes are certain.

### 0.5 Owner decisions to ask *when they become relevant* (do not block unrelated work)

- Multiple distinct markets for the same Premium Picks fixture are **approved** and implemented in the combined-league PR. Future decision only if the owner asks whether to display the picks as one grouped multi-market fixture or independent cards.
- How should “best” picks be ranked: pure historical hit rate, season consistency, recent consistency, or a combination with genuine decimal odds and an explicit minimum sample? Current filters are a starting heuristic, not a final profitability specification.
- What reward should a successfully adopted external pattern receive—lifetime VIP or contributor share? Older requests and later financial policy conflict.
- Should administrators be able to edit future premium picks after an odds refresh without overriding recorded publication-time odds? What historical published price is disclosed?
- Which markets and quotas should Free Access permit now? Keep existing configured values until instructed.
- Before expanding payouts or automation, what explicit legal/financial safeguards and approval checkpoints are required?

### 0.6 Handover tracking checklist for Claude

Maintain a short **current-progress log** (in a new repository document or tracked issues) for every substantive future change. Each record should state date/EAT, branch/PR, source problem, feature status BEFORE/AFTER, test suite/CI link, exact Railway deployed SHA, live manual verification outcome, which data was preserved, and unresolved follow-ups. Do not silently mark a feature “complete” because tests compiled.

Use these distinctions in all updates:
- **Done:** committed, tested and, if requested, confirmed live on production.
- **Working but unverified:** implemented and apparently functioning, with missing live acceptance testing.
- **Research-only:** hypotheses and experiments, no VIP publication.
- **Planned:** future request, not implemented.
- **Blocked:** the concrete dependency, such as a missing full betPawa market quote API or unavailable historical source archive.

---

## 1. Executive orientation

BPV is not simply a virtual-football prediction page. The owner's intended product is a full virtual-football research, verification, publishing, membership and business platform built around betPawa Uganda virtual football. It has several interconnected systems:

1. **Real betPawa feed acquisition:** discover published and past seasons; collect fixtures, matchdays, results and, where available, real sportsbook market quotes.
2. **Original private multi-market prediction system:** evaluate frozen historical strategies, group candidate markets under fixtures, provide limited public strategy evidence, save user-selected predictions and grade them after settlement.
3. **Historical pattern discovery / Pattern Test:** look across past seasons and current-season completed matchdays, test concrete trigger → next-matchday behaviors, report rates by individual season and recent matchdays, and identify actual upcoming fixtures. Most recent work added alternative markets, real bookmaker odds retrieval, and manual bulk publishing to Premium Picks.
4. **Subscriber-facing site:** public landing, registration, authentication, customer dashboard, market pages, recommendations, My Combo, personal results, betting journal, premium content and limited free access.
5. **Commercial and administration layer:** VIP plans, promo codes, manual proof-backed payment requests, admin approval, referrals, commission wallet, withdrawals, win proof gallery, pattern contributions, analytics and security.
6. **Production operations:** Python/FastAPI, Selenium/Chromium, SQLite on a persistent Railway volume, GitHub Actions, Railway deployments, backup and audit discipline.

**Owner's direction:** perform concrete implementation, tests and deployment—not only give code or suggestions. Keep UI compact. Preserve unrelated navigation, payment settings, membership records, historical data and production databases. Do not claim research patterns are validated unless the evidence has actually been measured. AI collaborators (Claude, Gemini, ChatGPT) are peers; hypotheses should be tested rather than accepted on authority.

**Critical distinction:** Pattern Test research findings, historically frozen predictor strategies, featured recommendations, and manually published Premium Picks are DIFFERENT systems. Do not silently mix their success rates or automatically publish a research lead.

---

## 2. Where everything lives and how to work

### 2.1 GitHub and branches

- Owner/repository: TRomeoPrince/BetPawa_Virtual_Predictor
- Primary branch: main; Railway deploys main.
- Branch workflow: new feature/fix branch → implement → tests → PR → merge when checks pass → verify Railway deployment and HTTP health.
- CI workflow: .github/workflows/tests.yml, named **Predictor Tests**. It installs requirements-dev.txt, compiles backend, and runs Python unittest discovery over tests/.
- A push to main, a feature branch or PR can trigger tests; older failed *intermediate* commits do not mean that the newest main commit failed.
- Most recent merged feature work at handover: PR #55, main commit 2772f838. GitHub Actions main run 46265579740 succeeded. Railway deployment edfe163a-5554-4991-bf0d-55917e9ba01e showed SUCCESS with /api/status HTTP 200.
- PR history relevant to the new research flow:
  - PR #49: initial Pattern Rotation Lab and one-button Pattern Test, highest-goals trigger.
  - PR #50: season-by-season historical research and next-round research watchlist.
  - PR #51: one-time production history study and current-season 3+ distinct matchday gate.
  - PR #52: compact Pattern Test cards with detailed evidence behind expansion.
  - PR #53: alternative markets, actual live quoted odds and betPawa league order.
  - PR #54: hide historically weak alternatives, improve goal-market label recognition.
  - PR #55: manual bulk publishing to Premium Picks and live odds refresh/diagnostics.

This documentation-only handoff is not a new prediction release. Always verify HEAD and production deployment again before a future code edit.

### 2.2 Hosting

- Canonical domain: https://bpvirtual.cc.cd (USE THIS in links to end users).
- Secondary generated domain: https://bpvirtual.up.railway.app (not the primary public address).
- Railway project: vigilant-enjoyment; project ID bf0109c8-1088-4eaf-96ae-d0c2a8261556.
- Railway production environment ID 61a2e793-e18d-4dee-b75a-4b057631eb0b.
- Railway service: betpawa-predictor; service ID 6874e6bf-7138-47c5-b8b1-f2d66f12f1d8.
- Dockerfile uses Python 3.12 slim, Chromium, chromedriver, FastAPI, Uvicorn and Selenium. The exposed container port is determined by Railway PORT (local fallback 10000 in Docker CMD). Local Windows runner uses its own port; check run.bat.
- Railway attached persistent volume: /var/data, expected DB /var/data/predictor.db. **Do not delete, detach, overwrite or reinitialize this volume.**
- Production settings must be consulted within Railway, not copied as guessed values from old docs. Never print secret values to logs, GitHub, chat or handoff files.
- Dockerfile requires the Railway preflight to pass before starting the server. backend/deployment_preflight.py refuses an unsafe Railway start if volume/mount/DB path or strong admin bootstrap secret is missing.
- One service replica is currently the safe architecture for the SQLite database. Backup volume regularly, test restore off-service and preserve the integrity of WAL transactions.
- A healthy Uvicorn startup or /api/status 200 proves application startup, **not** successful betPawa data retrieval, accurate prices, customer checkout, or end-to-end manual publishing. Independently test each critical workflow after deployment.

### 2.3 Local developer workflow

Historical local path supplied in repo README:
C:\Users\USER\Desktop\Bots\Personal_AI\BetPawa Predictor

The owner sometimes uses separate Windows working folders. Confirm the actual current clone before running destructive commands. Windows tooling includes PowerShell 5.1, which does not support chaining commands with && as in PowerShell 7 or bash.

Basic workflow:
1. Clone or pull the repository on the chosen feature branch.
2. Use Python and dependencies in requirements.txt / requirements-dev.txt.
3. Run Python compilation and the unittest suite (the GitHub workflow is the baseline).
4. Run locally using run.bat where appropriate and smoke-test screens.
5. Do not test a real payout, debit, or public publication unintentionally.
6. Open a PR; preserve unrelated main branch files and production records.
7. Inspect Railway logs and deployment status after merge.

Run test suite:
    python -m compileall backend
    python -m unittest discover -s tests -v

Full historical research may require Chromium, live betPawa access and source availability. Unit tests mock external interactions and should not make live bets.

---

## 3. Repository map — where to look first

**Entrypoint, routes, HTTP and authorization**
- backend/main.py — FastAPI app, frontend routes, 115+ route decorators, login/admin checks, request/response models, research endpoints, payment operations, public/client APIs, source prediction requests.
- backend/deployment_preflight.py — Railway volume/secret safety checks.
- backend/self_test.py — project internal checks.

**BetPawa feed, prediction and results**
- backend/providers/betpawa.py — live public virtual feed and same-origin browser retrieval; season catalog, completed rounds, target rounds, score normalization, cache interactions, capture handling and diagnostics.
- backend/private_rules.py — frozen private strategy definitions and historical support.
- backend/rules_engine.py — actual strategy evaluation, target identification, multi-market and Pattern 2 evaluation, grading.
- backend/predictor.py — combines strategy support and creates candidate predictions; English highest-goals tracker.
- backend/db.py — anonymous user prediction history, grading, support records, SQLite round_cache.
- backend/time_windows.py — *estimated* EAT time confirmation layer; exact published round timestamps are preferred when available.
- backend/current_seasons.py — published/current season status.
- backend/h2h_markets.py — pair-based market research and evaluation.
- backend/recommendation_quality.py — recommendation ranking and conservative featured/watch logic.
- backend/double_chance_research.py — E011 real-quoted 1X/X2/12 research, separate from ordinary full-time 1X2.
- backend/one_x_two_market.py — research-approved mapping of eligible Double Chance quotes into private market view, not a claim that DC and 1X2 are identical.

**Historical research and publishing (latest major development)**
- backend/pattern_rotation.py — raw normalization, next-round trigger and role logic, market grading, baseline and walk-forward analysis, cached data helper.
- backend/pattern_season_hunt.py — background historical retrieval, per-season screening, current-season validation, 3+ matchday minimum, next-round watchlist, multi-market comparison and live-odds refresh.
- backend/pattern_live_quotes.py — conservative betPawa BTTS and full-time total-goals quote extraction and non-sensitive label diagnostics.
- backend/premium_picks.py — existing premium entries, schedule, edit/unpublish, settlement grading and atomic manually selected batch publishing.
- frontend/rotation-lab.html — advanced research page.

**Accounts, money, growth, moderation**
- backend/access.py — users, password hashing, login sessions, bootstrap admin/recovery, client CRUD, subscriptions.
- backend/access_links.py — invitation / activation links.
- backend/growth.py — registration, referral visits, attribution, promo codes and pricing quotes.
- backend/purchase_requests.py — manual payment proof, review, activation and email.
- backend/free_access.py — manually configured free releases and allowed markets.
- backend/referral_wallet.py — referral rates, immutable ledger, withdrawals, wallet-funded VIP.
- backend/contributor_rewards.py — separate approved pattern-contributor share of externally verified subscription revenue.
- backend/pattern_partners.py — public pattern contribution and admin acceptance.
- backend/win_proofs.py — member-contributed moderated win screenshots/gallery.
- backend/admin_analytics.py — login/activity, signup, VIP, sales and referral summaries.
- backend/picks.py — member saved picks and manually recorded betting journal.

**Frontend**
- frontend/index.html — home/landing.
- frontend/login.html, signup.html, activate.html, password-setup.html, access-link.html — account flows.
- frontend/client.html — client dashboard and sections.
- frontend/market.html — category-specific market presentation.
- frontend/picks.html — saved choices/journal.
- frontend/purchase.html — plan quotation and manual payment proof submission.
- frontend/admin.html — complete multi-tab admin, including Pattern Test and Premium Publisher.
- frontend/partners.html — pattern contribution page.
- frontend/bpv-themes.css, bpv-themes.js, bpv-stadium-dashboard.js, bpv-round-times.js — shared styling, dashboard and round time presentation.
- Other root documents hold launch checklists and historical research decisions. Some are older than current deployment; **do not treat old launch caveats as up-to-date implementation status without checking code**.

**Tests**
tests/ contains modules for account authentication, invites, permissions, plan quotes, promotional pricing, free release configurations, referral wallet, contributor awards, historical research, available markets, premium picks, bulk publishing, quote parsing, UI navigation, responsive dashboard, win proofs and deployment safety. Inspect tests before changing behavior; update the relevant tests when requirements change.

---

## 4. BetPawa source: exact data architecture

### 4.1 Provider

Base: https://www.betpawa.ug

Observed application routes in backend/providers/betpawa.py:
- GET /api/sportsbook/virtual/v2/seasons/list/actual — actual/published season catalog.
- GET /api/sportsbook/virtual/v2/seasons/list/past — past season catalog.
- GET /api/sportsbook/virtual/v3/events/list/by-round/{round_id} — a round's event payload (the web app may use query parameters such as page=matchups).
- /virtual-sports?virtualTab=results&resultsTab=matches — results UI.
- /virtual-sports/matchday/{season_id}?matchday={matchday}&leagueId={league_id} — matchday UI.

These are observed application endpoints, **not a contractual stable public API**. If they change, inspect the betPawa browser's actual network requests. Never fabricate market IDs, fixture identity, prices, settlement state, historical scores, or success counts. Use the actual round ID from the season catalog. Avoid exposing session material in a bug report or repository.

The provider first attempts direct JSON retrieval where possible; when necessary it uses a persistent Selenium/Chromium session and site-observed same-origin requests. It captures only a narrow allowlist of necessary header names. Follow the existing provider logic; do not create an unbounded scraper or copy credentials/cookies.

Important source controls:
- A settled round is only assumed final after the round's time end plus FINALITY_BUFFER_SECONDS (currently 60 seconds).
- Settled payloads can be cached immutably; upcoming/live rounds use short TTL (30 seconds).
- Score slugs include FULL_TIME_EXCLUDING_OVERTIME and FIRST_HALF.
- normalize_round groups events by league, extracts home/away and period scores. It sorts fixture rows by fixture-name order to match the observed virtual UI position convention; always validate whether site ordering still matches.
- A scoring or pattern trigger cannot be based on incomplete or future target results.
- Preserve source season ID, round ID, matchday number, competition/league ID, team names, home/away orientation, fixture row position, scores, timestamp and market quote provenance.
- 34 matchdays per published season are handled throughout the current app; do not assume a 38-game real-football round robin. Head-to-head pairs may not appear twice in a given season.

### 4.2 League IDs and display order

Use betPawa display order for Pattern Test / league select:
1. English — 7794
2. Spanish — 7795
3. Italian — 7796
4. German — 9184
5. French — 9183
6. Dutch — 13774
7. Portuguese — 13773

Do not accidentally revert to the older order in legacy research code.

### 4.3 Most important source limitation today

BTTS market quotes have been observed appearing while many total-goals Over/Under prices were absent in Pattern Test cards. The extractor backend/pattern_live_quotes.py has been broadened to recognize:
- labels such as Total Goals, Over/Under, Over / Under, Goals, etc.;
- line thresholds 2.5 and 3.5 from market title, row metadata, specifier, specialOddsValue or price metadata;
- event-specific odds, checked against suspension flags, duplicate/conflicting prices and exact league/home/away.

However **real live Over/Under prices are NOT fully proven end-to-end across all active betPawa market payloads**. On the new admin Pattern Test, use **Refresh live odds** and open **Odds market diagnostics** to see sanitized actual market IDs, titles, row labels, and selection labels. If the round-level matchups feed genuinely does not include totals, it may be necessary to discover the market-detail endpoint used by the real sportsbook UI. Preserve working BTTS behavior. Display **No quote** when a correct, fresh market price cannot be verified, never a synthetic odds value or another fixture's odds. Treat higher decimal odds as a price comparison, not automatic proof of value or superior predictive accuracy.

### 4.4 Live times, source times and EAT

Timezone is Africa/Kampala (EAT UTC+3), no DST. Published round tradingTime.start and tradingTime.end are authoritative for the round's betting window; they are not necessarily exact individual kickoff timestamps. The time_windows.py layer separately reconstructs *estimated* matchday times using anchor season 139222 MD33 at 2026-10-18 15:05 EAT and 5 minutes per matchday, 34 matchdays/season. Label estimates clearly and never silently replace provider time with an estimate.

---

## 5. Original predictor: frozen strategies and public output

Legacy predictor flow: fetch completed source rounds and exact upcoming target fixtures → evaluate backend/private_rules.py and backend/rules_engine.py → combine valid support into market-specific picks → return sanitized public candidates → allow user to select My Combo → later grade against independently settled scores.

Research versions referenced in the README:
- Initial 7 frozen Over 2.5 rules.
- Additional 37 multi-market strategies across Over 1.5, Under 3.5, Over 2.5 and BTTS YES.
- Eight Pattern 2 transition/sequence rules or variants.
- Relevant categories: Overs, Unders, BTTS, Wins, 1X2/Double Chance research, HT and HT/FT (some are research categories, not necessarily production-selected rules).
- Same exact mechanics implemented as an alias must not count as independent support.
- The private rules include source teams, previous fixtures, target position, highest source total, winner/loser/home/away role, score state and other parameters. Inspect code for exact rule implementations, not old narrative descriptions.

The public client API must never reveal private rule IDs, trigger logic, source fixtures, detailed mechanics or internal sensitive strategy metadata. Admin > Strategies may expose private catalog details under authentication. Client-facing support can include market, historical wins/tests, best historical hit rate, baseline edge, count of supporting private rules and positive season summary, but do not fabricate a combined probability by averaging overlapping supporters.

Ranking is descriptive historical evidence, NOT an insured winning probability. A negative ROI can coexist with a high win rate at short prices. Research should measure both if bookmaker quotes and settled outcomes permit, even if owner prioritizes hit rate for the Pattern Test display.

My Combo is user's own chosen list and must remain separate from admin-published Premium Picks. Prediction grading is performed after settlement, not at selection time. Unknown markets remain pending rather than incorrectly graded.

The English highest-goals → winner → Over 2.5 tracker has ACTIVE, RISKY and WATCHING states. A prior abandoned state was changed to recoverable WATCHING: wins can reactivate the tracker. Do not regress this without testing.

---

## 6. Pattern Test: owner's intended research model

This is a **full historical investigator**. The owner explicitly rejected a simplistic “current betPawa fixture prediction app” that ignores prior seasons and matchdays.

An example research question: For every league and completed matchday, find the non-draw fixture with the highest goal total. In next matchday, does the winner, loser, both teams, or same fixture row position consistently produce Over 2.5, Over 3.5, Under 2.5, Under 3.5, BTTS Yes or BTTS No? Also compare highest winning-team goal count versus total goals and retain ties rather than arbitrarily discarding them.

Separate:
- Discovery/training on old seasons.
- Validation on untouched past seasons, **season by season**.
- Current-season results over multiple **distinct** completed source matchdays, rather than only the latest or a pooled across-season rate.
- Next matchday prediction based on the last complete source matchday and actual published upcoming fixture list.

The owner once gave “11/13 successful seasons” **only as a formatting example**; it is NOT a fixed threshold, required denominator or target. Report actual counts from available fully covered seasons.

Example desired report shape:
- Pattern X: Follow loser → Over 2.5.
- Historical seasons: succeeded in X/Y complete evaluated seasons; show which seasons individually passed.
- Current season: season ID, most recently completed matchday, success over the last 3, 5, 10 and 23 distinct qualified source matchdays (where available), with numerator/denominator and HIT/MISS records.
- Upcoming exact fixture: e.g. TEAM A vs TEAM B, eligible markets with each market's own past and current win rate and real decimal odds (or No quote).
- Admin can choose any qualifying selection and publish selected picks manually.

**Current implementation (as reviewed):**
- backend/pattern_rotation.py provides historical event extraction/market validation and walk-forward support.
- backend/pattern_season_hunt.py pulls historical round payloads, compiles fully-covered eligible historical seasons, ranks variations, evaluates current-season evidence separately and constructs next-round watchlist from actual source/target. It operates as an in-process threaded job with start/status APIs.
- A current-season research recommendation requires at least **3 distinct completed source matchdays**. Three ties in one source MD count as ONE matchday for this gate.
- Do not treat a missing latest fixture score as complete; the source round must have all expected fixture results before selecting the highest scorer.
- Underlying variation selection has default thresholds; inspect season_report to see the actual threshold/minimum number of attempts in current code.
- Additional displayed markets must have at least 50% historical hit rate AND 50% current-season hit rate, plus at least 60% in one of those periods (constants in pattern_season_hunt.py). These are screening heuristics, not proof of profitability.
- The highest historical consistency result is marked Primary; other eligible markets on the same fixture remain visible. Avoid listing every weak alternative.
- The compact admin UI shows league, pattern, past season summary, current and recent hit rates, actual upcoming fixture, alternate markets and odds; more historical detail is behind View details.
- Display order follows English → Spanish → Italian → German → French → Dutch → Portuguese.
- Readiness and error states should be explicit and concise, not long paragraphs.

**Historical coverage caution:** A verified production source collection on 29 Nov 2026 checked 37 missing completed rounds and reported no source errors, but that research snapshot displayed only one fully qualifying historical season per league for the highlighted role/market. This is NOT an acceptable basis to claim reliability over many independent seasons. Need additional trustworthy full-season coverage and holdout tests before strong performance claims.

**Historical archive:** NEW_PATTERNS/README.md documents a distinct older backtest: discovery season 139214 and validation seasons 139216–139226; archive described 12 seasons, seven leagues and ~26,928 fixtures. Some raw source documents are outside this GitHub repository. Do not pretend that this research archive has been fully imported into the current production round_cache. The one-time history report currently appears on persistent volume as /var/data/pattern_history_live_run_20261129.json; its file name is not a guarantee of current freshness.

**Research safeguards:**
- No lookahead: target MD score is never used to trigger its own pick.
- Never mix a current fixture with a past season or cross a season boundary unless specifically testing an explicit cross-season hypothesis.
- Compare home-away AND away-home directions when doing H2H research.
- Preserve role-specific and market-specific rates; a high Under 3.5 rate says nothing automatically about Over 2.5.
- Show historical losses, sample sizes, variance, ties, baselines, season coverage and walk-forward results; do not chase an arbitrary high hit-rate on a tiny sample.
- Do not auto-promote new research ideas into frozen strategy production; admin review required.
- A desired future AI Pattern Discovery Engine should require at least 30 tests, a minimum 60% hit-rate screening threshold and walk-forward validation. These are owner requirements, not evidence that every future candidate meets them.
- Future variants requested in collaboration: full 1X2 / double chance, standings/rank-based triggers, pair-direction checks, transitions, loss/recovery behavior, HT/FT, goals thresholds, and position/row-based patterns. Test them objectively.

---

## 7. Pattern Test → Premium Picks publishing (latest deployed feature)

**User goal:** In Pattern Test, tick one fixture or a list of upcoming fixtures; for each chosen fixture choose one specific offered market; press Publish selected to Premium Picks, confirm; the selected entries appear in existing VIP Premium Picks. No automatic publishing.

Relevant files:
- frontend/admin.html: the Pattern Test market radio buttons, fixture checkbox, selected counter, Publish selected to Premium Picks button, explicit browser confirmation and odds refresh.
- backend/main.py: POST /api/admin/pattern-test/publish, POST /api/admin/pattern-test/odds/refresh and GET/POST history job routes. Both mutations require admin session and same-origin checks.
- backend/pattern_season_hunt.py: current report/job identity; upcoming round open/close and round ID; exact confirmed market candidates; odds refresh.
- backend/premium_picks.py: publish_pattern_batch; existing premium_pick_entries table; insert all or roll back all, including uniqueness errors.

**Important implementation constraints:**
1. The admin can select 1–30 **fixture/market entries** per batch. A fixture can appear under several separately selected qualifying markets; the same fixture+market cannot be duplicated.
2. Browser sends only season, MD, league, exact teams, position and market; backend re-resolves against the latest complete research report/job. Arbitrary client-supplied fixtures/odds must not bypass validation.
3. Source-provided next-round window must exist, still be open, fit current premium schedule requirements and not cross EAT midnight under current backend policy; otherwise use the normal Premium Publisher editor or improve that policy safely.
4. Premium entries now uniquely identify date+season+matchday+fixture+market selection. The schema is migrated transactionally while retaining historical IDs and audit fields. A duplicate **market selection on the same fixture** rejects the entire batch; a different market under the same fixture is allowed.
5. Premium Picks records have dates, times, fixture and selection. The existing manual Premium Publisher also supports edit, visibility toggle, post-window edit disclosure and score grading.
6. The premium backend's string validator accepts short team codes and specific market labels. **Potential limitation:** betPawa provider often uses full team names; for example “Manchester United” may not be accepted by the shortcode-only fixture validator, even if the Pattern Test option is legitimate. Explicitly test and fix this before claiming all seven leagues can be published with one click. If changing schema, migrate additively and preserve old entries, standings and grading.
7. A quoted market odd is currently displayed in Pattern Test but is not necessarily saved as an immutable price snapshot in premium_pick_entries. If owner wants displayed odds/provenance on published picks, add quote-time/round ID and immutable decimal-odds metadata in a migration—never substitute today's odds for the publication-time price.
8. Current publishing flow requires a browser confirm; do not silently publish merely by checking a box or by running a pattern hunt.
9. No betting transaction is placed by BPV.

**High-priority follow-up validation:** Test the actual authenticated /admin Pattern Test → select 2 separate fixture markets → confirm → inspect Premium Picks tab and VIP public endpoint → unpublish one → verify audit and visibility. Automated tests pass, but this particular live authenticated end-to-end workflow was not independently verified in the prior assistant session. Avoid experimenting with real customer-facing picks without owner's approval.

---

## 8. Premium Picks and featured recommendations are distinct

**Premium Picks:** Admin-curated actual posted selections (one separate record for each fixture/market per round in the updated schema), accessible to eligible VIP and during appropriate Free access rules. frontend/admin.html > Premium Picks contains the manually editable publisher. backend/premium_picks.py manages schedule, enable/unpublish, finish grading and source match reconciliation. Seeded November 13 records were migrated once to SQLite; changes persist on volume. Do not reseed and overwrite them.

**Top Recommended Picks / featured:** backend/recommendation_quality.py and NEW_PATTERNS/TESTS/FEATURED_RECOMMENDATION_REVIEW_2026-11-17.md describe a conservative H2H shortlist and exact fixture+market matching to currently offered predictions. Example provenance: TOT–CHE BTTS/Over, AST–CRY home win, weak BRE–SUN removed from *featured* in that research review. Those historical results belong to that exact research protocol and must not be generalized across league/season or reversed fixture direction.

**Win Proof:** Separate moderated user-submitted screenshot gallery. Must not present unapproved member evidence as verified platform wins. Admin import requires redaction/consent; users can remove their own material.

---

## 9. Accounts, roles and access

- Public / (home), /signup, /login, /purchase, /partners.
- Authenticated /client and member market pages /client/overs, /client/unders, /client/btts, /client/wins, as well as navigation to 1X2 functionality where supported.
- /admin is administrator-only.
- Client accounts can be created by admin and invited through secure one-time links, with forced password setup and age attestation. Public signup exists and is controllable via environment flag.
- Existing accounts, subscription timestamps, referral attribution, wallet liabilities, login sessions and evidence must survive deployments.
- Admin > Clients & Invitations can create/manage clients, grant/extend/revoke subscriptions, set custom expiration, reset client password, issue/revoke links and delete eligible clients.
- Never downgrade password or access checks to solve UI problems. Keep routes authenticated with the correct role and no-store headers.
- The product uses an adult **25+** attestation in its current onboarding policy; this is not age/ID verification. Review with applicable legal requirements before broad advertising.

**Security:** backend/access.py handles credentials, sessions and one-time admin bootstrap; backend/access_links.py handles activation tokens. The Railway PREDICTOR_ADMIN_PASSWORD is a bootstrap setting, not an automatically applied password on every start. A dedicated one-time recovery marker exists; see ADMIN_ANALYTICS_RECOVERY.md. Never log secrets or commit them.

---

## 10. VIP pricing, free access and subscription flow

Product plans historically requested: Daily, Weekly, Monthly, Yearly, Lifetime; custom admin durations are also available. A standard schedule is 15 permitted virtual matchdays/day in 3 sessions of 5, although actual current policy must be read from current access/free_access modules and production settings.

Historical base prices in FREE_VIP_PROMOS_REFERRALS.md and PURCHASE_REQUEST_SETUP.md:
- Daily UGX 5,000
- Weekly UGX 20,000
- Monthly UGX 60,000
- Annual UGX 500,000
- Lifetime UGX 1,000,000

Promo discounts can change active checkout prices, e.g. weekly UGX 5,000 promotional campaigns. Treat these as **base examples from policy docs**, NOT a guarantee of today's charged quote. Actual dynamic quote comes from backend/growth.py and GET /api/purchase/quote. Don't overwrite base prices while implementing promo codes.

**Free Access** is admin-controlled; no need to assume it is always running or only offers Over markets. Owner explicitly requested BTTS, Overs, Unders and other permitted market categories be individually configurable and free-release end time editable. backend/free_access.py is the authority. Free membership must not gain all VIP history/permission merely by opening a released market.

**Payments** are manually verified. The site accepts a customer claim/reference or receipt, but only admin approval after independent settlement grants access. The currently documented mobile-money receiving contact in PURCHASE_REQUEST_SETUP.md is Airtel Money receiving details **[redacted; verify current configured recipient securely]**, replacing an older number. **Check production payment configuration with the owner before changing any public receiving details.** Crypto/token-network options may exist in the purchase UI. Never assert a screenshot alone proves payment. SMTP delivery can be configured server-side; absent SMTP, admin-only activation links require private delivery.

Production flags and security posture must be inspected live before any change. Purchase and signup settings have had different historical defaults across versions/docs; don't assume they match old descriptions.

---

## 11. Referrals, wallet and contributors

**Referral funnel:** unique referral links (/r/{code}), visits/clicks, registrations and paying VIP conversions. The owner specifically wanted the referral page to distinguish link taps, registrations and paying referrals, and to see people referred. Current APIs include /api/referrals/me and /api/referrals/people.

**Commission rule (documented policy):** 20% on verified paid VIP purchases within first 30 days of referred customer's first approved VIP payment; 15% thereafter. Calculate from actual locked approved UGX after promos, not list price. A wallet-funded VIP purchase is not external revenue and must not generate a second referral commission.

**Wallet:** immutable append-only financial ledger, available vs reserved withdrawal funds, negative reversal adjustments, admin payouts with independently verified transfer reference, disabled withdrawal requests by default until configured. Minimum documented withdrawal 1,000 UGX. Wallet can pay the full cost of an eligible VIP plan; use atomic debit+subscription extension and idempotency keys. Do not double-spend withdrawal reservations.

**Predictor Coins:** policy display denomination, 100 PC = UGX 1. It is not a blockchain token; UGX remains the accounting liability.

**Pattern contributors:** people can propose rules and attach evidence on /partners; admin reviews, verifies and adopts if appropriate. IMPORTANT: earlier product discussions suggested “accepted pattern contributor gets lifetime VIP,” but the later written REFERRAL_WALLET_POLICY.md explicitly says approved contributions do NOT automatically grant Lifetime VIP. Instead there is a separate verified-contributor pool up to 5% of eligible externally funded subscription receipts (feature-flagged OFF by default). **Treat this as a policy conflict for the owner to resolve, not a license to grant lifetime VIP or accrue money silently.** Admin-only approved mappings are required; never leak private exact rule logic to public contributors.

**Financial preservation:** no deleting financial audit trails, retroactive revaluation of wallet balances, automatic payout disbursements, or toggling reward withdrawal flags without explicit authorization.

---

## 12. Admin console: full feature inventory

Current frontend/admin.html tabs, in displayed navigation order:
- Overview — owner analytics, users online/active, signups, VIP membership, revenue/referrals.
- Clients & Invitations — client registration, password resets, subscription/expiry management and links.
- Requests — subscription requests and admin decisions.
- Payment Requests — proof review and verification.
- Free Access — release setup, enabled markets, windows, toggles.
- Referral Wallets — balances and manually verified withdrawals.
- Promotions — plan discounts and promo codes.
- Strategies — private strategies and archived success evidence.
- Pattern Partners — submitted pattern ideas/review and contributor lifecycle.
- Pattern Test — historical investigation, ranked league cards, target selections, odds refresh, manual bulk publisher.
- Win Proof — review and manage gallery content.
- Premium Picks — schedule, publish, edit, unpublish/republish.
- Security — admin password change.

**Admin analytics definitions** are in ADMIN_ANALYTICS_RECOVERY.md. “Online now” means distinct authenticated active clients with request/heartbeat within five minutes, NOT anonymous page visitors. Verified external revenue is gross approved payment claims, not net income. Do not disclose email addresses or financial individual records to public APIs.

---

## 13. API orientation

The full route list lives in backend/main.py. Examples by purpose (authorization varies):

**Public/navigation:**
- GET /, /signup, /login, /purchase, /partners.
- GET /api/status; GET /api/virtual/season-status.
- GET /api/purchase/catalog; GET /api/purchase/quote.
- POST /api/auth/signup; POST /api/auth/login; POST /api/auth/logout.

**Member:**
- GET /api/auth/me; GET /api/client/picks; POST /api/client/picks/refresh.
- GET /api/referrals/me; GET /api/referrals/people; GET /api/referrals/wallet.
- POST /api/referrals/wallet/purchase-vip.
- POST /api/client/bet-journal; GET /api/client/bet-journal and update/delete versions.
- GET /api/premium-picks requires authorized VIP or qualifying Free release.
- POST /api/predict/{category}; POST /api/selection; GET /api/history/{category}.

**Research admin:**
- POST /api/admin/pattern-test/history/start (accepts league, trigger and ties query parameters).
- GET /api/admin/pattern-test/history/status (returns job status and completed report).
- POST /api/admin/pattern-test/odds/refresh (fetch current matchday quotes).
- POST /api/admin/pattern-test/publish (latest report/job-bound selected fixtures).
- GET /api/admin/pattern-test/hunt (older pooled engine).
- GET /admin/rotation-lab, POST /api/admin/rotation-lab/analyze, GET /api/admin/rotation-lab/cached.

**Premium admin:**
- GET/POST /api/admin/premium-picks.
- PUT /api/admin/premium-picks/{entry_id}.
- POST /api/admin/premium-picks/{entry_id}/visibility.

**Business admin:**
- /api/admin/clients, /api/admin/payment-requests, /api/admin/free-releases, /api/admin/promotions, /api/admin/analytics, /api/admin/referral-wallets, /api/admin/referral-withdrawals, /api/admin/contributor-rewards and /api/admin/win-proofs.

Use backend/main.py to verify exact schemas, HTTP verbs, role checks, and write-origin validation before calling or modifying any endpoint. Never infer an undocumented route from these examples.

---

## 14. Persisted state and data-integrity requirements

Main storage is SQLite with a persistent Railway volume. backend/access.py, backend/db.py, backend/premium_picks.py and related modules create tables/migrate additively as needed; verify actual DB path and migrations before changing schema.

Important classes of records:
- account IDs, username/email, password hash, sessions, subscription dates and expiry.
- customer payment requests and uploaded evidence, manual approval record and activation links.
- referral source attribution, clicks/signups/paid conversions.
- commission wallet ledger, pending withdrawals, reversals and wallet VIP redemptions.
- contributor reward settlements and period attribution.
- free releases and enabled markets.
- promotions and locked checkout pricing.
- cached betPawa round payloads with settlement flags and timestamps.
- personal prediction batches, selections, frozen supports and grading results.
- premium pick entries including enabled/edited after open/revised_from audit fields.
- win proof consent/moderation and image files in controlled storage.
- background historical research reports and cache.

Rules:
- NEVER delete the Railway volume to “fix” a migration or login.
- NEVER overwrite existing production records with local fixture/test data.
- Retain transactionality for batch publication, wallet debits and approval.
- If a new schema is needed, add columns and backfill carefully; test migration against copies of real schema, not only an empty database.
- Maintain a single source of truth for actual quoted odds and distinguish recorded-at timestamp from current price.
- Prefer UTC in persisted timestamps, EAT for user display and applicable local window rules.
- Back up via consistent SQLite snapshot; do not copy only the active DB file if WAL is present.
- Logs/reports must never leak payment proofs, secrets, account identifiers or private rule IDs to public views.

---

## 15. CI, deployment and known recent failure email

A set of GitHub email notifications reported “all jobs failed” during the November 29 Pattern Test publishing work. **The failures were from intermediate feature-branch commits, not from final deployed main.**

Specific failing test:
test_rejects_fabricated_or_stale_selections (tests/test_pattern_publish.py)

Cause: the test constructed an expired closing timestamp that crossed an EAT date boundary relative to its opening timestamp. The validator returned “Round crosses EAT midnight” instead of the test's expected “expired” message. The test was corrected to use an expired window entirely on the same EAT date. Both subsequent feature checks and main commit 2772f838 passed.

At last verification:
- Main CI run: https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/actions/runs/46265579740 — SUCCESS.
- Main SHA: 2772f838685ee60c711084a8eefc3e126d217274.
- Railway deployment: edfe163a-5554-4991-bf0d-55917e9ba01e — SUCCESS, /api/status 200.
- This is a **historical snapshot**: check the newest CI and Railway status afresh before future claims.

If future GitHub notification says failed, inspect its specific run ID, commit SHA, branch and job logs. Intermediate PR commits failing do not override a successful newer main build. A CI green check does not substitute for authorized live browser/business-flow verification.

---

## 16. Product and presentation preferences (owner requirements)

1. Clean, readable, compact cards. The Pattern Test page became excessively wordy and was simplified: main league card should show rule, past-season count, current/recent hit rates, upcoming fixtures, eligible selections and genuine odds, with historical details tucked under View details.
2. Preserve client navigation bar and overall visual behavior. The owner explicitly complained when unrelated updates changed it. Do not redesign it while editing research or payments.
3. Market result list should use betPawa league order: English, Spanish, Italian, German, French, Dutch, Portuguese.
4. Only show qualified patterns; historical rates under 50% should not appear as recommended markets. Current implementation also requires 50%+ current and 60%+ in past or current, and applies sample minimum.
5. Multiple possible markets under the SAME fixture are useful, especially when Over 2.5 has a higher quoted price than Under 3.5. Show each market's own past and current sample rate and actual bookmaker odd. Do not claim a higher odd is inherently a better bet. Keep “primary” as a clearly identified rule choice, not the only visible market.
6. Admin selects and publishes one or multiple matches deliberately. No auto-promotion. One market per fixture is today's premium storage constraint.
7. Full research must evaluate complete betPawa history, season coverage and multiple current matchdays, not only the current fixture page.
8. Past season success format is not a fixed “11/13”; this was an example. Use actual denominators.
9. Owner favors concrete results, executed tests and deployment, and expects factual change reports with commit SHA and failed/unresolved checks. No speculative “done” claims.
10. Work with Claude, Gemini and other AIs cooperatively. No participant's hypothesis is authoritative until tested.
11. Keep version strings and commit identifiers out of client UI; use Git and internal documentation for change tracing.
12. Natural prose, clear evidence, no synthetic marketing hype, avoid cluttering screens with extensive warnings.
13. Ethical/legal compliance: adult betting risks should be communicated honestly. A high hit rate is not a guarantee and short odds can still produce poor/negative returns.

---

## 17. Outstanding problems, investigations and priorities for Claude

### P0 — protect data, access and payments
- Confirm current Railway backup schedule and tested restore method. Do not manipulate attached production SQLite without snapshot.
- Confirm production variables and public canonical domain, but don't expose secret values.
- Verify authenticated Pattern Test → multi-select → publish → Premium Picks → unpublish end-to-end with reversible/safe test data. Prior session verified CI and deployment, **not the entire live browser path**.
- Address possible fixture-name mismatch between full betPawa source names and premium publisher's strict short-code fixture regex across non-English leagues. This may block publication even when UI shows a valid pick. Confirm using actual fixture schema.
- The Premium schema now allows distinct BTTS Yes and Over 2.5 entries under the same fixture after a transactional migration. Verify independent live publishing, grading and client UI grouping; repeated **identical** fixture/market entries remain forbidden.
- Confirm present referral wallet, payment and payout toggles and accounting before anything commercial.

### P1 — source and live odds reliability
- Confirm the exact live betPawa full-time Overs/Unders market structure using authorized Network requests in the same site's session. It is not sufficient that unit fixtures with mocked data pass.
- If total-goals market IDs or full quote data live behind another event-detail endpoint, add a bounded reader with appropriate freshness and source identity. Preserve source event/round ID, market ID, line, selection, odd and timestamp. No fake odds or mixing from other games.
- Keep currently working BTTS quote mapping intact. Explain why a market shows No quote; record incomplete/closed/source-unavailable states.
- Consider a safe live odds history/snapshot for post-publication transparency; distinguish fixed published odds from subsequent price changes.
- Improve source retrieval and fully covered historical seasons; earlier production research only qualified one past season per league. Add explicit coverage completeness and settled-score checks.

### P1 — strengthen true pattern research
- Import missing older archived results only with correct provenance, source IDs and independent validation. Some older research files are external to the repo and need the owner's actual copy for reproduction.
- Use held-out seasons or walk-forward, not just cherry-picked historical peak rates. Respect target-score no-lookahead and role-specific fixture orientation.
- Support broader market families: 1X2, DC, rankings/table-position, HT/FT, score transition and same-position patterns, with proper independent validation and real offered-market verification.
- Admin should be able to filter/query a particular season and matchday, see losses/denominators and compare historical vs current windows. Avoid implying one pooled percentage represents every season.
- Ensure next-round picks use the latest fully settled MD and the *actual* following published round, including season rollover decisions.

### P2 — product and user experience
- Keep cards succinct; use useful filtering, sorting and a simple publish confirmation review of selected fixtures/markets.
- Show a clear selection count and publish outcome; avoid accidental duplicate publishing or mismatched premium schedules.
- Verify Premium Picks visibility, status and grading for all selected leagues and market labels.
- Recheck free access permitted-market controls, end times and VIP boundaries.
- Review referral funnel accuracy and client dashboard responsiveness on mobile.
- Preserve payment contact unless owner explicitly changes it; reflect promotions without overwriting plan defaults.
- Resolve pattern-partner rewards policy conflict (old lifetime VIP offer vs later contributor revenue pool) with owner.

### P3 — maintainability / operational quality
- The historical job is in-process and keeps one report/job in memory. A restart loses in-memory status; historical completion snapshot on volume is separate. Consider a persisted job/lock and cleanup strategy, but do not make long source calls on every unrelated request.
- Review the one-time production startup history job and its fixed report filename. It is intended as a one-off audit, not an always-fresh permanent collector. Avoid resetting/repeating it unnecessarily on new deployments.
- Add structured admin diagnostics for API response version, quote coverage and provider endpoint failures without logging user data or request authentication.
- Update README to current architecture; current README heading still says v0.4.0 and contains older changelog text, so it is not a complete current operational guide.
- Keep tests and CI fast and deterministic; live provider checks should be opt-in and distinguish external failures from code failures.

---

## 18. Suggested takeover sequence

**First session**
1. Read this document, README.md, RAILWAY_DEPLOY.md, NEW_PATTERNS/README.md, REFERRAL_WALLET_POLICY.md, PURCHASE_REQUEST_SETUP.md and NEW_PATTERNS/TESTS/FEATURED_RECOMMENDATION_REVIEW_2026-11-17.md.
2. Inspect backend/main.py, providers/betpawa.py, private_rules.py, rules_engine.py, predictor.py, pattern_rotation.py, pattern_season_hunt.py, pattern_live_quotes.py, premium_picks.py and frontend/admin.html.
3. Confirm main HEAD, most recent GitHub Actions run and Railway SUCCESS status. Check /api/status. Review production variables **by name/status only** and attached volume/backups; do not dump secret values.
4. Run compile and full unit tests on a branch. Fix independent failures before adding features.
5. With the owner, identify one current production issue to reproduce, then trace it end-to-end with data rather than guessing.

**When making any change**
1. Write the exact observed problem and current expected behavior.
2. Identify the source of truth (betPawa response, server DB, actual existing route).
3. Make the smallest scoped fix. Avoid modifying client navigation or payment handling if task is source research.
4. Add test demonstrating the old failure and new behavior, including negative/failure paths.
5. Show owner what changed, untouched areas, test result, unresolved limitations and rollout impact.
6. Merge and verify that exact commit's Railway production health. For features requiring an authenticated operator, note if real manual smoke test is still pending.

**Collaboration protocol**
- Treat the owner as product decision-maker, AI assistants as peers, verified source data and reproducible tests as evidence.
- Clearly label observations, hypotheses, completed changes and unresolved tests.
- Don't claim a betPawa historical record, win rate, real-time odds or deployed feature was personally verified without checking the appropriate source/tool.
- If another agent proposes a new trading rule, first freeze the definition, ensure independent seasons and test counts, then backtest/forward-test before calling it a recommendation.
- Never place bets or move customer funds; BPV is an information, analysis, recordkeeping and manual publishing platform.

---

## 19. Index of primary historical documents

- README.md — older application releases and original strategy architecture.
- RAILWAY_DEPLOY.md — Railway volume, safety flags, backup and deployment.
- ADMIN_ANALYTICS_RECOVERY.md — private analytics definitions and one-time administrator recovery.
- FREE_VIP_PROMOS_REFERRALS.md — legacy Free/VIP/promos/referrals overview.
- PURCHASE_REQUEST_SETUP.md — manual payment, proof and activation workflow.
- REFERRAL_WALLET_POLICY.md — financial referral ledger, wallet, contributor payments and audit.
- NEW_PATTERNS/README.md — pattern notebook, archived seasons and provider routes.
- NEW_PATTERNS/Wins/PATTERNS.md; OVERS/PATTERNS.md; UNDERS/PATTERNS.md; BTTS/PATTERNS.md; HT_FT/PATTERNS.md — domain-specific historical experiments.
- NEW_PATTERNS/TESTS/FEATURED_RECOMMENDATION_REVIEW_2026-11-17.md — specific conservative featured picks and failures.
- NEW_PATTERNS/TESTS/PAIR_MARKET_INTERSECTIONS_2026-11-13.md — market intersections.
- NEW_PATTERNS/TESTS/PAIR_RESULTS_ARCHIVE_2026-11-13.csv and PAIR_RESULTS_RECENT_2026-11-13.csv — historical evidence for specific pair analyses.
- CLIENT_LAUNCH_CHECKLIST.md — older client release checklist (dated status; verify current code).
- Tests under tests/ — authoritative executable behavior examples.

---

## 20. What is verified versus unverified at handover

**Verified directly against repository and tool records**
- The files and route families described above exist on main at the stated handover baseline.
- GitHub Actions main 2772f838 passed after prior temporary test-branch failures were fixed.
- Railway service for that same commit reported SUCCESS and /api/status HTTP 200.
- Pattern Test current code has season job, alternative market quotes, a 3+ distinct-current-MD gate, low-rate candidate filters, manual bulk publishing endpoint and live-odds refresh.
- Existing Premium Picks, referral, wallet, commercial, security, access and moderated win-proof modules exist.

**Not independently verified by the previous assistant**
- Whether the newest betPawa live response currently exposes every Overs/Unders market/line or requires a detail endpoint.
- Every league's current-season empirical predictive quality.
- Sufficient multi-season historical coverage to justify a broadly validated edge.
- Live authenticated manual bulk publication and all fixture-name formats end-to-end.
- Exact currently active production plan rates, payout flags, user counts, finance balances and subscriber data.
- Full external archived historical files that are not committed here.

**Never assume** all past failures are current; never assume all tests imply live functionality; never invent results to fill missing source data.

---

## 21. Direct instruction to Claude

You are taking responsibility for this BPV project. Read the repository, verify the current branch and deployment, and continue development from the real code rather than restarting the project. Preserve production data, customer subscriptions, wallet balances, payment evidence, account security, private rule definitions and the site's existing navigation. Use historical, season-aware research with independent checks; distinguish historical success from real-money profitability and never fabricate betPawa odds or outcomes. When the owner requests implementation, execute tests and make the actual repository/deployment changes available through the normal PR/CI/Railway flow. Report exact completed work and what still needs verification. This handover provides context; the repository, production state and the owner remain the final sources of truth.


---

## 22. Release update — 2026-11-29: interactions and attachment selection

**Authoritative baseline:** main commit `8bcc706abba87c5cdc3811017d34b24ce78e7a50` introduced BPV's sitewide interactive-feedback layer and had a Railway SUCCESS deployment before this follow-up. The previous `5d19dc3956639a0b6959528a98412919fefbfe6c` release replaced native browser confirms with theme-aware dialogs and removed the extra Pattern Test → Premium Picks publishing confirmation.

**Current release PR:** [#63](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/63), branch `feature/bpv-file-feedback-20261129`. File selection now gives an accessible, local-only filename/count and combined size summary next to `input[type=file]`, including empty selection, readable wrapping, and keyboard focus styling. A regression test protects the behavior. No file is uploaded by selection alone and the server is still authoritative for type, size, approval, and receipt validation.

**Existing interaction layer to retain:** shared BPVUI toast, navigation progress, online/offline notices, button feedback, input validity feedback, back-to-top, and reduced-motion handling. Keep actual action semantics, do not invent successful network updates. All themes must retain the same client workspace structure.

**Must preserve:** existing sidebar, Premium Picks and matchday navigation; direct one-click Pattern Test Premium publication (NO redundant confirmation), sensitive-operation custom dialogs; backend prediction/market algorithms, permissions and manual payment verification, wallet/referral ledgers, historic results, production volume at `/var/data`.

**Corrections to older guidance above:** In section 17, the proposed extra "simple publish confirmation review" is obsolete: do **not** reintroduce a confirmation for Pattern Test → Premium Picks. A visible selection count, disabled/busy button and result notification are sufficient. Do not replace browser confirm() with native prompts; use established BPVDialogs for other sensitive actions.

**CI/deployment evidence:** Initial PR #63 code commit `8bf16bfd6fd2bf194e58329cdec723e10b8ea492` passed GitHub Actions "Predictor Tests" run #590 (ID 46304020158). A subsequent documentation-only commit will require checking the final PR head and checks before merge. Railway production was verified as using GitHub main with an attached persistent volume; its prior deployment `899fef3e-88c6-4a42-ac5a-f7ab0e849e2f` was SUCCESS. Do not assume PR #63 is deployed until the merge commit and Railway production status are independently verified.

**Next development opportunities:** Real filter and retry interaction improvements in admin tables and market/history views; keyboard chart exploration; usable loading/empty states; mobile touch interactions. Prefer incremental tests over large redesigns. Do not fabricate research results or claim a high win rate based only on cherry-picked history.

**Future handover rule:** Update this file after substantial feature changes with PR number, exact merged main SHA, CI proof, deployment ID and observed health; clearly mark pending steps, especially authenticated production testing.

---

## 23. 2026-11-29 — Consistent professional typography release

**Goal:** All theme palettes, the homepage, authenticated dashboards, the administrator dashboard, and theme-aware dialogs should render the same professional type system instead of mixing fallback/system fonts.

**Change:** `frontend/bpv-themes.css` now imports the Inter 400–800 and Geist Mono 400–700 families with `display=swap`, defines `--bpv-font-sans` and `--bpv-font-mono` tokens, and applies Inter to shared page elements including the navigation, forms, button labels, and dialogs. Code/identifiers use Geist Mono; numerical tables, stats and odds use tabular figures for alignment. Existing native system font fallbacks remain when font downloads fail or are blocked. Theme selection still alters palette, not typography. No prediction, publishing, wallet, login, permission or data logic was modified.

**Coverage:** `tests/test_frontend_js.py` asserts the font import, tokens, font application and numeric alignment. Check that upstream frontend pages still load the global `bpv-themes.css`; if adding new pages include it too. Google Fonts is an external font provider: do not falsely claim fonts are served locally or loaded offline; where a strict CSP/network filter blocks downloads, the declared system fallbacks render.

**Operational note:** This section records intended changes, not deployment proof. After merging, record the actual main commit and Railway SUCCESS status from the live service. Also verify a logged-in dashboard and a representative modal across every theme for visual consistency; CI source checks alone cannot establish visual fidelity.


---

## 24. Public homepage engagement review and implementation — 2026-11-29

**Owner request:** Review comparative Gemini and Claude website assessments, improve BPV's real interactivity, creativity, liveliness and professionalism, then deploy safely. Those assessments were text/structure-based, not full authenticated visual usability tests. External web fetch of the live homepage was restricted; the implementation is grounded in the actual repository's `frontend/index.html`.

**Implemented in `frontend/index.html`:**
- The hero's old static Overs/Unders/BTTS/Wins illustration is now a functioning, keyboard-focusable four-market tour with selected/pressed state, aria-live explanatory panel, and a real registration CTA. All descriptions are explicitly illustrative; NO fictitious live odds, matchday scores, ROI or win rates.
- The previously cramped pill-only subscription prices are now five readable responsive pricing cards retaining the existing stated periods and prices (Daily 5k, Weekly 20k, Monthly 60k, Yearly 500k, Lifetime 1m UGX). There is no invented discount, popularity statistic, automatic payment verification, or artificial best-value badge.
- The Win Proof image-track is hidden when there are no approved screenshots, with an informative honest empty state instead. Real approved screenshots still appear when returned by the existing API. No fabricated wins or testimonials.
- Responsive and keyboard states plus reduced-motion support have been added; existing community data source, account paths, privacy warning, age warning and all business logic remain untouched.

**Why not enact all external suggestions:** Do not fabricate social proof or scores to fill empty sections. A live-results ticker should only be built with actual timestamped source results and provenance. Do not promise automatic mobile-money checkout without a supported payment provider. Do not change the brand/domain, referral reward policy or paid-access rules as a side effect of cosmetic improvements.

**Font clarification:** Shared `frontend/bpv-themes.css` uses Google Fonts CSS for Inter and Geist Mono with local system fallbacks. No manual font upload or API key is required for the external CSS request. If self-hosting fonts is later desired, source permitted WOFF2 files securely in the repository or static hosting and declare `@font-face`; verify license and cache headers. Do not add or distribute binaries through a user-facing handover.

**Validation required:** CI regression + frontend JS syntax, final PR merge SHA, Railway deploy and a human browser visual review on desktop/mobile. Confirm selected market tour toggles, 5 card prices, real-empty / real-approved gallery behavior, and readable fonts under all themes. Do not claim an independently verified performance rating without browser testing.


---

## 25. Client membership and account navigation — 2026-11-29

**Source:** The owner's discussion with Fahad identified that the subscription controls are too far down the dashboard and the prominently exposed Sign Out option feels disruptive. The owner authorized implementing straightforward improvements and deploying while discussing broader decisions separately.

**Implemented on feature branch `feature/account-menu-subscription-shortcut-20261129`:**
- Reworked `frontend/bpv-stadium-dashboard.js` shared client sidebar into a compact **My Account** disclosure, using native `details`/`summary` and real client account data. It shows the authenticated display name (when available), Free/VIP/admin status, Profile & security, My subscription, Appearance & themes, and finally Sign Out. The logout button uses the **existing** `POST /api/auth/logout` flow and only redirects to login when the request succeeds; on error, it remains on the page with an error status.
- The disclosure closes when clicking outside or pressing Escape, and links close the mobile drawer. Opening the disclosure when the desktop rail is collapsed expands the sidebar so options are readable. The dedicated admin console navigation remains role-restricted.
- In `frontend/client.html`, the existing subscription status card near the top now includes a **Manage subscription** anchor pointing to `#subscriptionPlans`; the existing subscription and account-security panels gain stable fragment IDs. Removed the duplicate prominent header Sign Out button and its separate handler. No new account, plan or payment pathways were created.
- `frontend/bpv-themes.css` provides consistent account menu, shortcut and keyboard-focus styles across all themes including mobile and reduced-motion handling.
- Asset versions were refreshed on client/market/picks pages; `tests/test_frontend_js.py` covers visible account destinations, logout flow, and membership navigation.

**What remains intentionally unchanged:** prediction markets and algorithms, user/admin permissions, subscription pricing, payment verification, stored wallets/referrals, VIP access authorization, and desktop sidebar layout. Profile & security and My subscription are deep links to **existing** panels, not fabricated separate account pages. The theme option opens the established theme picker. No new external support link was invented.

**Follow-up discussion (not implemented):** Whether BPV should have a dedicated account/preferences route; whether VIP members need renewal management separate from the existing purchase flow; the ideal presentation of membership expiry and verification status to users, based on existing API fields. Do not silently add billing automation, false approval ETAs or unrelated settings.

**Release verification:** Run main GitHub Actions checks on the final PR head, squash-merge to main only on success, then verify the Railway production service points to the merged SHA and has SUCCESS/online status. Authenticated manual navigation testing across desktop, mobile and themes remains a separate verification activity.


---

## 26. Mobile dashboard first and user-facing language — 2026-11-29

**Observed report:** A signed-in VIP member supplied a mobile screenshot where a large "Client Wins & Graded Picks" panel appeared *before* their actual personal dashboard heading, membership plan and expiry. The label "Client workspace" also appeared prominently. The member reasonably expected their dashboard to come first and wondered why they were being called "Client".

**Confirmed root cause:** In `frontend/bpv-stadium-dashboard.js`, the shared analytics overview was inserted at the beginning of the dashboard main element with `main.prepend(overview)`. This DOM placement, not the account role or permissions, placed all analytics ahead of the dashboard's natural user identity/access content. "Client" was developer terminology in hardcoded UI headings, not an incorrect database role.

**Change:** On `/client`, place the analytics overview directly after the existing `.membershipCard`; keep the actual dashboard heading, account greeting and real membership/expiry information at the top. Rename "Client Wins & Graded Picks" to "My Picks & Performance" and use an H2 because the page already has "Your prediction dashboard" as H1; replace "Client workspace" with "My workspace". Update the overview subtitle to refer to real sidebar market navigation, rather than saying controls appear "above". On My Picks Hub retain the previous overview placement, and do not insert the overview on market pages. Refresh dashboard JS cache key across client, picks and market pages. Add regression coverage for ordering and terminology.

**Preserve:** Actual graded result counts, hit rates, membership type and expiry timestamps, backend roles, wallet/account access, settlement behavior, controls, theme palette, sidebar navigation, mobile CSS and existing customer data. **Never** infer that the word "Client" indicates a wrong login role.

**Testing:** Run final PR-head GitHub Actions and only merge after green; verify the exact resulting main SHA deploys successfully to Railway. Authenticated mobile visual review (especially 360–420 px widths) is still necessary to confirm the first fold and avoid horizontal overflow.


---

## 27. Floating My Account menu with anchored pointer — 2026-11-30

**Approved design:** User requested the compact account trigger become a clean account/avatar card without a chevron, with a separate floating rounded menu positioned immediately above the account card, a solid matching-color triangular pointer aligned to its top-center, and theme-aware colours/shadows. Order: Profile & security, My subscription, Appearance & themes, divider, Sign Out (red).

**Implementation:** `frontend/bpv-stadium-dashboard.js` keeps the native accessible `details`/`summary` trigger and existing account routes and logout endpoint. It renders the option panel directly under `document.body` (portal) rather than inside the vertically scrollable sidebar, avoiding CSS clipping. A viewport-aware `getBoundingClientRect` measurement anchors the popup to the trigger; when above lacks space it flips below and the triangle moves to the top, and when the sidebar is collapsed it expands before positioning. The initial/avatar and Free/VIP status dot are computed from the authenticated `/api/auth/me` result: account name and status are **not** hardcoded to Fahad. The panel closes on trigger retap, outside pointer, Escape, or following a destination link. Mobile drawer and theme picker behaviour remain intact. Sign Out continues to POST to the existing logout endpoint and redirect only on success.

**Styling:** `frontend/bpv-themes.css` adds an elevated theme-token-based floating menu, pointer triangle, 44px touch targets, accessible focus styles, avatar badge, subtle 180ms fade/slide, and reduced-motion override. Assets are cache-busted in client/market/picks pages. Regression tests cover the render outside sidebar, placement calculation, automatic flip, arrow, dismissal, account status, and script refs.

**Preserved:** VIP/account permissions, server sessions, logout workflow, existing account-management destinations, prediction logic, plans, payments, data, saved picks, and admin navigation. No new backend endpoints.

**Release checklist:** Confirm the final PR CI succeeds, merge only that tested commit to main, verify the Railway production commit and runtime health. Visually inspect at least one mobile Free/VIP case, a desktop collapsed sidebar and all major theme palettes; source-level tests do not guarantee screenshot alignment. Document any remaining visual adjustments.


---

## 28. 2026-11-30 — Season-scoped odds anomaly research; Railway capacity audit

**Owner requirements (important):**
- Pattern Test keeps **every** qualifying selection visible, even under Red Folder, rather than silently removing or suppressing it.
- **Updated user decision (2026-11-30):** Red Folder only on unusually LARGE UPWARD odds departures; downward odds changes may be retained for analysis but do not trigger Red Folder. Learn normal quoted odds from observed current-season prices per league, exact rule identity/trigger and market (BTTS YES and NO, Under and Over lines stay separate). Do **not** assume an absolute market price threshold such as 1.4, 2.0 or 2.5.
- Market replacements (e.g. French Under 3.5 to Over 3.5/BTTS YES, German Under 3.5 to Over 2.5) must remain **shift candidates** until independently prospectively validated on later completed matchdays. Repeatedly choosing alternatives after seeing their wins is not forward validation.
- Monitor unusual selection count surges, deterioration, and unusual price moves. Warning labels may be "Red Folder — Odds Anomaly", "Under Observation" and "Shift Candidate"; none imply guaranteed loss or reversal.
- Odds records must be **temporary, current-season only**. Use the existing Railway persistent volume before migrating to external storage. Avoid increasing provider poll frequency or browser/Chrome usage without measured credit headroom.

**Audited environment:** BPV Railway production uses a single service, volume `/var/data` 500 MB; `PREDICTOR_DB_PATH` is configured and `backend/db.py` already owns a SQLite database and settled `round_cache`. Railway 7-day metrics sampled 2026-11-30: disk max approximately 0.154 GB; memory average approximately 0.858 GB, max approximately 1 GB; CPU average approximately 0.0046. Gmail contained a Railway **"Trial Plan Alert"** dated 2026-11-24 16:05 UTC stating **50% of trial credits used**. No later authoritative exact balance was found; do not claim remaining USD credit or expiration date. Only Neon project available was **TaskHarbor**: do not modify it or put BPV's transient data in its production database. Railway free/trial capacity and current costs need verification through Railway Billing UI before enabling high-frequency monitoring.

**Implemented in initial monitoring phase (research only):**
- `backend/pattern_odds_monitor.py`: a compact SQLite `pattern_season_odds` table storing only genuine decimal quotes from Pattern Test results, one first quote per season/league/trigger/ties/role/market/matchday/fixture. No copied provider JSON or made-up prices. Current-season cleanup removes only *this table's* previous-season observations; does not affect saved picks, paid access, accounts or historic rounds. Statistical adaptive range uses actual earlier matchdays, robust centre/dispersion and observed extrema; a minimum of 8 independently observed matchdays is required before warnings. The shape multiplier in the outlier test is a general statistical calibration parameter, NOT an assumed odds value. Future research should calibrate error/false-alarm rate rather than treat it as proven.
- `backend/pattern_season_hunt.py`: annotate newly quoted Pattern Test results both after historical hunt and when admin refreshes odds. It handles storage failures gracefully; publishing remains an explicit, direct admin action. In `frontend/admin.html`, show non-blocking **Red Folder** increase/decrease messages with the observed season range and an **Odds range learning** status when insufficient source observations exist.
- `tests/test_pattern_odds_monitor.py` covers season cleanup, deduplicated first observations, upward alerts (downward movements remain unflagged), market isolation, and missing prices.

**What this phase does not yet do:** It does not run a new high-frequency background Selenium watcher. It does not detect future rule shifts autonomously, prospectively validate replacement markets, or replace the production Overs/Unders/BTTS engines. Those must be separate tested changes, after checking provider cadence, appropriate event feed authorization, billing headroom, matched outcomes and persistence. This intentionally avoids accidentally exhausting the 50%-used trial credit. Existing history fetch and quotes refresh are collection triggers; every hit/miss requires exact verified settlement. The admin may leave a Pattern Test hunt running but a restarted process doesn't carry live in-memory job state; preserve reports on the volume before adding an always-on orchestration layer.

**Next tasks:** controlled provider quote collector with caps, monitoring around season rollover, joint odds and selection-count anomaly detection, matchday-by-matchday prospective challenger scoreboard, independent holdout checks, UI surfacing to client (with no false-confidence label), compare old/new live before changing production feeds, staged rollout with rollback. Confirm monitoring can run efficiently on railway.com/account/billing before enabling more frequent requests. Maintain privacy and age warnings.

**Latest owner clarification (2026-11-30):** This is a **whole-current-season** historical baseline, not a claim that yesterday determines today. Existing earlier matchdays contribute to a descriptively learned distribution only, not causal inference. The owner prioritizes unusual increases in offered decimal prices as Red Folder; although they suspect bookmaker inducement, no such intent, next-result direction, or market reversal can be inferred from an odds increase. Include complete fixture context, source quote freshness, and market identity before evaluating an anomaly. Monitoring must NOT automatically suppress the fixture or promote an alternative without independently prospective validation.


---

## 29. Shared background matchday preparation, button-triggered reveal, automatic VIP shortlist — 2026-11-30

**User confirmed architecture:** A single server-owned producer must prepare real bookmaker matchday data and predictions in the background. The **Check Overs/Unders/BTTS/1X2 buttons remain essential**: users choose a market and press Check to reveal an already prepared, shared snapshot, with honest in-flight feedback and no artificial delay. The separate **VIP Recommended Picks** section may read the same snapshot automatically without pressing Check; shortlist selection must use screened, real historical evidence with sample denominators and must not advertise guaranteed wins. The displayed account terminology is **user**, never client.

**Implemented initial deployable pipeline:**
- `backend/prepared_markets.py`: exactly one background daemon loop per Python process on startup, using existing `feed.prediction_context()`, `build_prediction()`, and 1X2 experimental candidate computation. Default cycle every **300 seconds**, floored at 240 seconds; no new Railway service or separate browser process. The worker writes one shared `prepared_market_snapshot` row in BPV's existing persistent SQLite file. Includes target season, verified round ID, UTC opening and closing times, next-round fixtures, matching raw model predictions, separate VIP experimental E011 predictions and Double Chance research, and actual prepared timestamp. No account IDs or per-user selections are saved. Old row is overwritten. A snapshot with a closed betting window is rejected (not served).
- `backend/main.py`: authenticated `POST /api/predict/{category}` retains the interactive Check button, free-release access gates, same-market filtering, private saved-selection batch and My Combo history, while reading the shared snapshot instead of calling betPawa per user. `GET /api/recommended-picks` automatically reads the same snapshot and keeps the established conservative `recommendation_quality.rank_recommendations` historical validation screening. Both return 503 with a genuine **Updating matchday** message if the cache is absent or expired. Experimental E011 remains VIP-only. Existing curated `/api/premium-picks` admin publisher is completely separate and **not** silently overwritten by automatic model picks.
- `frontend/market.html`: Check buttons stay; status states refer to opening prepared market data and show actual prepared timestamp. `frontend/client.html`: auto-loading model shortlist is clearly headed **VIP Recommended Picks · Highest Screened Hit Rates** and includes preparation time; no fake animation.
- `tests/test_prepared_markets.py`: covers snapshot round expiry, no empty/closed rounds, single-record replacement and research field retention.
- Config: `BPV_PREPARE_INTERVAL_SECONDS` optional runtime environment variable, default 300, min 240; do not raise frequency without cost audit.

**Important current limitations / planned work:** This release precomputes the **existing** rule-based prediction engine. It does NOT automatically promote the newer Pattern Test hunt to Overs/Unders/BTTS, implement matchday selection-count surge detection, detect actual forward drift, prospectively validate replacement candidates, or guarantee every 5-minute matchday is covered. The VIP shortlist is already-screened evidence, not simply the largest raw rate without a denominator. Existing manual history refresh still performs grading and may access provider; user check does not. Source-price odds monitor continues to accumulate only when Pattern Test quote observations occur; this background snapshot by itself is not a substitute for the agreed phase-2 price collector. No auto-payment, auto-staking, or manual VIP publisher bypass.

**Railway caution:** November 24, 2026 Gmail indicated 50% of Railway trial credits used; exact live credit balance is not exposed through the connected tools. One shared worker is safer than per-user browser calls, but even a 5-minute provider invocation can increase memory/CPU cost. Verify Railway usage; retain existing 500 MB volume. The collector uses the app's existing feed/session/SQLite and does not provision Neon or new Railway services. Keep access controls unchanged and inspect production health after merge.

**Verification:** Final PR-head CI must pass, squash-merge to main, verify exact SHA's Railway deployment reports SUCCESS/online. Browser UX and provider data completeness for different league/market types require manual validation. If the background feed cannot build a round or becomes delayed, fail closed as Updating matchday, never show expired selections.

**Release safety clarification:** Experimental E011 Double Chance selections are stored under a separate `experimental_predictions` key and appended only to the authenticated VIP `wins`/`1x2` market on Check. The `predictions` list consumed by ordinary markets, Free Access, and automatically loaded recommendations does **not** contain these experiments. Do not merge them into shared public predictions.

**Automatic VIP ranking refinement:** Existing automatically loaded `modelRecommendationsSection` sorts featured eligible fixtures by their explicitly reviewed `research_evidence.validation_wins / validation_tests`, breaking ties by sample size, and shows the real wins/test count. Never infer high confidence from raw unscreened percentage. The section refreshes on the dashboard without requiring a market Check button; manually curated `premiumPicksSection` continues independently.

**Testing update:** API integration tests `test_client_site`, `test_double_chance_research`, `test_free_custom_controls`, `test_one_x_two_market` and `test_recommendation_quality` now inject a verified prepared snapshot rather than mocking `feed.prediction_context()` inside the user request. Retain these checks: per-user requests must not invoke provider/model calculations, VIP-only E011 selections remain separate from free/public recommendations, and client history continues to hide private rule IDs. Older tests expecting a fresh provider fetch on each Check are obsolete.


---

## 30. Background rollover and qualifying-fixtures regression — 2026-11-30

**Reported evidence:** The owner's Windows Chrome screenshots showed `/client/overs` listing all 66 next-round fixtures, including many cards reading "No qualifying OVERS signal for this fixture." A second screenshot showed "Updating matchday. Prepared predictions are not yet available." while *previous* matchday stats and fixture cards remained visible. Railway deploy/http logs confirmed `POST /api/predict/overs` HTTP 503 at 2026-11-30 04:43:01Z and 04:43:10Z, HTTP 200 at 04:44:57Z, and another 503 at 04:46:48Z. This is NOT merely an imaginary screenshot concern; the live endpoint did oscillate between valid snapshot and unready state around successive 5-minute rounds. Uvicorn application itself remained online.

**Root cause:** `backend/prepared_markets.py` originally scheduled a full provider calculation every fixed 300 seconds, while the virtual game progresses by 5-minute rounds. The first successful preparation might land late in an active round, leaving a long blind interval after that round's betting close while the old prepared snapshot expired. Frontend `renderFixtures` deliberately rendered *every* scheduled fixture even with no eligible predictions, and `check()` displayed only an error after an API 503 without removing stale previously rendered results.

**Corrections:**
- `backend/prepared_markets.py` now calculates the next refresh from the **verified provider round-close timestamp** of the successful prepared snapshot, with a two-second guard after close. It prepares the next round at the rollover rather than sleeping a fixed 5-minute delay from calculation time. If the provider hasn't settled or a fetch failed, retry every 30 seconds by default (min 20 sec); never on every user click. Cap exceptional long sleeps at 300 seconds. This keeps one shared worker and minimizes unnecessary provider calls when data is already available.
- `frontend/market.html` displays only **qualifying** fixtures for the selected market, across leagues; no cards for non-qualifying fixtures. Fixture counts reflect qualifying fixtures and the copy says so. If the Check request fails, clear the current round header, previous predictions, fixtures, selection highlights and old matchday stats; show "Waiting for the next prepared matchday" instead of implying stale results are current. Private saved history is not deleted.
- Added `tests/test_prepared_markets.py` rollover and retry scheduling checks and `tests/test_frontend_js.py` checks for qualified-only fixture filtering and stale-state removal.

**Operational constraints:** This is a scheduling fix, not a new scraping process or per-user fetch. Provider/catalogue settlement may still lag past the close, in which case the next attempt may fail and recover on bounded retry. Never invent next-round matches, odds or high win rates to fill the gap. Continue using the existing Railway persistent volume. Preserve all user accounts, Free/VIP gates, private selected history, and the manual admin-curated Premium Picks pipeline.

**Deployment validation:** Confirm last PR CI success, squash-merge exactly the tested head, verify Railway deployment of the merge SHA reports SUCCESS and 1/1 replicas with no pending work, then observe several successive actual round rollovers; successful deployment is not equivalent to evidence that *every* matchday can be fetched promptly. If runtime logs show exceptions around close, investigate provider lag/cache and consider measured retry tuning without increasing baseline Railway cost recklessly.


---

## 31. Local Windows contingency instance and Railway cost assessment — 2026-11-30

**User request:** Their Railway Billing screenshot showed trial workspace credit **$1.36 remaining** and **12 days remaining**; trial status says deployments shut down when credits run out. The screenshot of Railway Hobby showed **$5 minimum monthly spend** including **$5 of monthly usage credits**. The owner asked whether $5 would be sufficient and requested a **Windows locally hosted fallback, launcher and desktop-app-like experience**, isolated on a GitHub branch with clear instructions.

**Actual pricing economics:** Railway's publicly documented RAM rate is ~$10 per GB-month, CPU ~$20 per vCPU-month, with additional storage/egress. The previous BPV 7-day metrics estimated ~0.86 GB average RAM: if that continued 24/7 for 30 days, memory alone would be ~$8.60, so $5/month is **unlikely** to cover the unchanged always-on BPV deployment, despite Hobby including $5 usage credits. Actual billed consumption is shown in Railway Usage, not inferred from trial days alone. No Hobby subscription was purchased, no card added, and no plan or live Railway resources were changed.

**Created on `local-fallback-windows` branch (also intended to merge to main for maintenance):**
- `START_BPV_LOCAL.bat` and `local/Start-BPVLocal.ps1`: first-run isolated `.venv-bpv-local` Python environment with dependency installation only when requirements change, port-safety checks (do not kill unrelated processes), localhost-only `uvicorn backend.main:app` on `127.0.0.1:8010`, local `PREDICTOR_DB_PATH=.local-bpv/predictor.db`, own local signup/account lifecycle, Chrome `--app` window, and an optional `BPV Local.lnk` desktop shortcut. Chrome/Selenium and network still needed for live bookmaker data. The existing production deployed code and admin market/odds engine are reused; no alternate mock strategy.
- `STOP_BPV_LOCAL.bat` / `local/Stop-BPVLocal.ps1`: uses verified recorded PID, refuses to kill unrelated apps.
- `BACKUP_BPV_LOCAL.bat` / `local/Backup-BPVLocal.ps1`: SQLite transactional backup to private `.local-bpv/backups` path.
- `LOCAL_FALLBACK_README.md`: complete copy-paste Windows setup steps, launch/stop, logging and credential guidance, privacy, hosting limits, pricing and portability cautions.
- `.gitignore`: excludes both local storage and virtualenv; CI source contract checks `tests/test_local_fallback.py`.

**Critical caveats:** A locally running BPV app is **not** a live production backup and is not reachable at `bpvirtual.cc.cd` without additional private migration and network hosting. Local accounts, payments, wallets, subscriptions, saved picks and referral data are separate from Railway until a privately verified export/restore is performed. No production Railway database was copied, altered, exposed in GitHub, or uploaded into a local repo. Do not sync private database files into git. Without the PC on and connected to the internet, the collector cannot acquire live source data. Launchers were authored/reviewed and Linux CI can statically check them; only a Windows host can verify the full Chrome launch and desktop shortcut.

**Next priorities:** Measure actual latest Railway Usage and cut Chrome/Selenium idle RAM if possible. Avoid paying Hobby assuming $5 caps resource costs. Decide separately on secure transfer of the production SQLite database and whether local-only access is sufficient, versus needing a public HTTPS hosting replacement. Keep user data and publication access guarded.


---

## 32. Season-aware Pattern Test forward observer, selective engine migration, VIP H2H cleanup — 2026-11-30

**User report and evidence:** Latest Over-market screenshot showed only qualifying fixtures (Nov 30 07:55–08:00 EAT) but rates such as 68.7% and 63.5% still come from legacy Pattern 1/Pattern 2. User asked to replace Overs/Unders/BTTS with the newer Pattern Test behavior, preserve 1X2/DC, show high/medium Red Folder warnings, and questioned the large empty "Current-Round H2H Picks" sidebar. Their PowerShell 5.1 output showed `git` unavailable, so `git clone` failed and no local folder or launcher existed. Railway trial screenshot was $1.36 remaining, 12 days left.

**Verified architecture:** Before this change the background producer `backend/prepared_markets.py` unconditionally ran `build_prediction(context)` (frozen original and Pattern 1/Pattern 2), while `backend/pattern_season_hunt.py` only generated research reports for administrator Pattern Test. The old market algorithms were NOT replaced by PRs #69–#72. Do not claim that they were.

**Research-only data and gated production migration implemented in this branch:**
- `backend/adaptive_market_engine.py` observes the entire verified *current season* from the existing prepared provider context and already-cached confirmed scores. For each league, winner/loser/both/position-match and market (Over/Under 2.5, 3.5, BTTS YES/NO), it freezes a current-season candidate BEFORE new results, records every qualifying fixture/trigger/market into season-only `adaptive_forward_trials`, grades it only after that matchday settles, and counts unique trigger groups (not BOTH's two teams as independent cases). It also records per-market qualifying counts and observes genuine same-round market quotes through the existing cached payload, with no new provider fetching process. It flags exceptional UPWARD odds changes against the same season's observed price range (not yesterday's values) and unusual selection-count surges; warnings never suppress matches.
- A frozen league/category candidate can replace legacy Overs/Unders/BTTS only after **at least 12 prospective events over 5 distinct settled matchdays and an observed rate >=60%**. These are initial research criteria, not a scientific performance guarantee. Before sufficient forward observations, legacy market picks remain live and the user receives an explanatory `adaptive_monitor` notice; Red Folder warnings can still attach to their exact fixture/market. Old 1X2 and experimental DC remain untouched. A declining regime can freeze an alternative challenger; the challenger must pass NEW, later prospective events before promotion to `NEW_VALIDATED_SHIFT`. Do not mine completed challenger outcomes and relabel them as independent validation.
- The producer catches adaptive observer failures and keeps functioning with legacy picks; monitoring summaries are available at admin-only `GET /api/admin/adaptive-regimes`, and a limited public summary (no internal role/trigger) is returned by the existing Check endpoint. `backend/recommendation_quality.py` admits forward-screened adaptive picks for automatic VIP recommendations without promoting unscreened trial candidates.
- `frontend/market.html` clearly distinguishes forward-observed Pattern Test selections from old model rates, shows Red Folder warnings without removing matches, and provides a live "learning/forward-supported" status. The Check action and private selection history remain unchanged. `frontend/client.html` hides an empty model VIP shortlist instead of filling it with archived H2H placeholders; `frontend/bpv-stadium-dashboard.js` now hides the former large H2H panel whenever no verified current-round featured pick exists and no longer mixes unscheduled archived H2H cards into it. The old research archive in backend remains intact. `frontend/bpv-themes.css` forces hidden side panels to remain hidden across themes.
- Windows fallback no-Git setup is now in `LOCAL_FALLBACK_README.md`: direct GitHub branch ZIP via `Invoke-WebRequest` + `Expand-Archive`, no Git requirement. The user must still have Python and Chrome; local database is separate and does not automatically back up Railway.

**Infrastructure:** Railway official Free Trial offers exactly **one-time $5 credit up to 30 days**, followed by Free plan $1/month with sleep constraints. As of Nov 30 screenshot, $1.36 remained; Hobby includes $5 monthly usage credit but charges excess. Historical measured average BPV RAM around 0.8GB projects near $8/month at ~$10/GB-month before CPU and network. More users do NOT cause per-user bookmaker scans; however app traffic, database and egress do scale. Railway Trial stateful volume retention is time-sensitive after expiry; *no authenticated private production database export has been performed*, and Railway backup API returned "database tools not enabled". Keep export/migration a critical priority; never put account balances, receipt files, passwords or database dumps into GitHub.

**Important live rollout caveats:** No prospective picks existed before this code began recording them. On first release, there may be **zero** activated adaptive strategies; the engine will accumulate new forward validations and switch ONLY validated league/category subsets. This is an automated evidence-gated migration, not an immediate wholesale strategy swap or a guarantee that a 60% sample predicts future performance. Browser verification across several seasons and matchdays plus resource monitoring required. A successful CI/deploy is not proof of future betting profitability.

**Testing:** `tests/test_adaptive_market_engine.py` covers no immediate switch on historical samples, no outcome leakage, idempotent per-round records, validated promotions and season cleanup; frontend regression checks empty H2H panel and warning presentation. Run the final PR CI, merge tested commit, confirm exact Railway deployment SHA and service health. Never alter authenticated accounts/payment ledgers in this workstream.


---

## 33. BPV Local Windows Python launcher failure and safe recovery — 2026-11-30

**User's actual PowerShell 5.1 failure:** Git wasn't installed; the Git-free ZIP download then succeeded and extracted the repository into `C:\Users\USER\Desktop\Bots\BPV Local`. Running `START_BPV_LOCAL.bat` failed during Python virtual environment creation: `Unable to create process using 'D:\Python\python3.13t.exe -m venv ...': The system cannot find the file specified.` This is a stale/missing Python installation registered with the Windows `py -3` launcher; it is not a BPV server issue and no BPV app server started.

**Repair:** `local/Start-BPVLocal.ps1` no longer assumes `py -3` works merely because `py.exe` exists. It probes the actual executable with `-c`, preferring regular CPython `py -3.12`, `py -3.11`, `py -3.13`, followed by `py -3`, then valid `python.exe` candidates on PATH, requiring CPython 3.11–3.13 and not experimental free-threaded 3.13t. Broken entries are bypassed. If an earlier attempt left an incomplete dedicated `.venv-bpv-local` virtualenv, it removes only that virtualenv and rebuilds it with the selected working interpreter; it never removes `.local-bpv`, the local SQLite DB, its backups or any Railway production data. If no working Python is installed, it reports explicit instructions to install standard CPython 3.12. Uses explicit PowerShell 5.1-compatible argument invocation.

**User recovery (no Git):** Download ONLY the updated `local/Start-BPVLocal.ps1` from the dedicated GitHub `local-fallback-windows` branch to their existing `BPV Local\local` directory using `Invoke-WebRequest -UseBasicParsing`, then rerun the existing `START_BPV_LOCAL.bat`. Complete copy/paste commands are recorded in `LOCAL_FALLBACK_README.md`. The branch should be fast-forwarded to the verified merged fix commit after CI and merge, so the raw download sees the correction. If Python is not installed, `py -0p` and `Get-Command python.exe -All` diagnose; standard Python 3.12 from python.org is required. The script has not been actually executed on the user's Windows machine, so first-run success remains unverified.

**Tests:** `tests/test_local_fallback.py` now validates the actual source detection logic, non-destructive virtualenv recovery, and Git-free repair documentation. Preserve independent localhost-only network binding, admin bootstrap, user data and backup behavior.


---

## 34. EXCLUSIVE Pattern Test source for Overs, Unders and BTTS — 2026-11-30

**Explicit user correction:** The owner showed visible legacy Over 2.5 rates around 68.7%, 63.1% and 66.4% and reiterated that **Pattern Test was agreed to REPLACE Patterns 1 and 2**, not to sit behind them until fully forward-validated. They specifically named Overs and BTTS, with Unders included in prior agreed replacement scope. Our preceding PR #73 wrongly left the old goal/BTTS rules as active fallback, despite the user's repeated directive. This release corrects the discrepancy.

**Final product behavior (do not regress):**
- Only `backend/adaptive_market_engine.py` current-season Pattern Test selections are emitted for **Overs, Unders and BTTS** in the shared prepared snapshot. `backend/predictor.py` may still compute legacy output internally for 1X2 support and historical compatibility, but `advance()` strips legacy Over/Under/BTTS **on every code path**, including insufficient current-season source and unverified target. If the adaptive observer raises an exception, the producer strips the legacy three market families before saving. In that case, show zero current research picks with a truthful `MONITOR_FAILED` status; **never silently restore Pattern 1/2 signals**.
- A frozen current-season rule can yield qualifying fixtures **while under observation**, with `prediction_status=OBSERVATION_ONLY`, `adaptive_status=OBSERVING/UNDER_OBSERVATION/DECLINING`, and current-season training + independent forward result counts. It carries **no calibrated confidence / win-rate claim**, `top_historical_win_rate=null`, and visible "not validated" text. These are *research observations*, not certified recommended bets; users can still inspect/select them and see Red Folder warnings.
- Only a future forward-successful frozen regime with >=12 completed prospective trigger groups across >=5 separately settled matchdays and >=60% observed hit rate receives `FORWARD_SUPPORTED`. A declining rule can present a new market only after the challenger is frozen and separately validated; past data used to choose a new rule cannot also prove it works. These are research thresholds, not promises of future profitability.
- Old **1X2/Double Chance** remain unchanged. Admin-curated Premium Picks are separately published historical records, not automatically converted into Pattern Test predictions, and must not be deleted or relabeled as if automatically generated.
- `frontend/market.html` labels the top section "Pattern Test · Selections to observe" for goal/BTTS pages, shows real prospective forward wins/tests plus descriptive season-training counts, and distinguishes observation-only from supported candidates. Remove prior copy saying "Legacy strategies remain until replacements pass validation"; this is no longer true for the three market pages.
- `tests/test_adaptive_market_engine.py` checks that no legacy Over/Under/BTTS selections can leak in normal, learning or incomplete-source states, that unvalidated observations contain null win rate, that subsequent forward settlement is necessary to gain approved status, and that 1X2 remains.

**Rollout:** Merge only the tested final PR, verify Railway production deploy SHA and health, monitor several actual matchdays. In the first matchdays following this update, **fewer or zero** eligible signals are expected if not enough current-season history is available; this is preferable to falsely passing old 68.7%/63.1% legacy rates off as Pattern Test performance. The user requested transparency and full replacement, not a fake continuity of recommendations.


---

## 35. FIX: user Pattern Test screens blank despite admin hunt showing next-round picks — 2026-11-30

**Actual reproduced visual discrepancy:** User screenshots from season **139585**, latest MD5, next MD6, show admin Pattern Test selecting e.g. English Follow Loser → Under 3.5, Spanish Follow Winner → Under 3.5, Italian Follow Winner → Under 3.5 and German Follow Loser → Under 3.5, including current verified fixtures and other market variations. At the same time, client Overs and BTTS each display **0 selections**, 7 leagues "still learning", despite a confirmed upcoming fixture catalogue of 66 matches.

**Root cause:** PR #75 correctly removed old Pattern 1/2 signals, but the new auto collector mistakenly selected candidate roles/markets using `_training()` on the **current season alone**, with `MIN_TRAIN_EVENTS=8` and `MIN_TRAIN_MATCHDAYS=3`. On MD6 there are at most four completed source→target comparisons and it cannot train a rule. The admin's `pattern_season_hunt.season_report()` instead chooses the best role and primary market from already completed **past seasons**, then examines current-season support and additional eligible markets. Two unrelated selectors produced conflicting user experiences. This was an implementation mismatch, not evidence that the provider supplied no qualifying fixtures.

**Correction:** `backend/adaptive_market_engine.py` adds `_admin_equivalent_report()` and `_admin_market_candidates()`. The background worker first reuses an **exact current season + next matchday + round ID** completed admin `job_status().report`, only for the same `trigger=total`, `ties=all`, all leagues. Otherwise it calls the same admin `season_report()` from already cached completed historical rounds (up to 360), the provider-verified current season rounds already in context, and the confirmed upcoming fixtures; **no additional provider/browser polling**. For a past season to count in fallback it must have at least 20 consecutive completed matchdays already cached; an incomplete archive is never silently treated as full coverage. The chosen historical-season rule yields all current qualified markets that passed admin `season_report()`'s quality tests, not just its single primary market.
- Each published candidate must still match the actual `hunt.next_round_watchlist()` role/fixture/position/market in the just-verified next round; stale or invented fixture rows are excluded.
- Selected role/market combinations are independently frozen into new transient `adaptive_admin_candidates` keyed by season/league/role/market. Forward win/test counts are calculated strictly from data observed **after** freeze, not the retrospective selection sample. All early candidates are visibly `OBSERVATION_ONLY`; they do not inherit old 68.7% model rates or claim guaranteed outcomes. All other agreed limits remain: 1X2/DC untouched, account/payment/pick ledgers preserved, previous admin manual published VIP picks unchanged, no newly spawned Railway service or costly second scraper.
- If neither exact admin job nor adequate cached historic source exists, do not invent candidates or silently revive Patterns 1/2. The snapshot monitor summary explains `NO_COMPLETE_HISTORICAL_ARCHIVE` / `HISTORICAL_ARCHIVE_INCOMPLETE` / `ADMIN_REPORT_ERROR_...` where relevant.
- Tests `tests/test_adaptive_market_engine.py` cover exact admin-selected fixture/market parity before forward validation, prevention of stale/mismatched fixtures, and temporary per-season candidate cleanup. Continue verification against production MD6-like cases.

**Important:** Admin's historical season coverage depends on provider's actual complete season round count. The capped cached-history fallback can only compare locally available rounds and uses a conservative contiguous 20-round minimum; it should not be represented as perfectly identical if that metadata is missing. The exact admin report match takes precedence whenever possible. Future work can share a persisted canonical historical catalog without rescanning cache on every round. Availability of actual candidates depends on source coverage and market quality. Deployment and current live feed need independent verification after CI.


**Operational verification addendum for #76:** the producer now logs a privacy-safe one-line `[BPV-PREPARED] season=... md=... source=... admin_candidates=... overs=... unders=... btts=...` after a successful matchday preparation. This distinguishes a healthy but empty release from `NO_COMPLETE_HISTORICAL_ARCHIVE`, `HISTORICAL_ARCHIVE_INCOMPLETE`, or an actual candidate-rich admin-equivalent report. Never add user identifiers, fixture-level private choices, account secrets or raw odds payloads to this log line. Tests guard that diagnostic. For deployment verification, inspect the actual newly deployed service logs after the worker's first completed round; an HTTP 200 status alone is NOT proof of nonempty Pattern Test candidates.


---

## 36. Customer presentation: quiet monitoring, live VIP watch, historical published records — 2026-11-30

**Explicit owner correction:** New screenshot showed internal yellow text on every market fixture such as `Pattern Test · Under observation (not validated) · 3/4 completed prospective tests across 2 matchdays · Current-season research 10/13`, and a repeated `Pattern Test forward 3/4` appended to green match labels. The owner insists these internal monitoring details MUST run in the background, **not appear to users**. Only actionable warnings (season-relative exceptional odds increases, selection-count surges; Red Folder-style caution) should display. The owner also showed VIP Top Recommended Premium Picks still displaying early morning published historical data as 'Latest', and reiterated that Admin Pattern Test setting `All seven leagues / Total goals in match / Test all tied matches` is the intended selection source (unless objectively better validated options exist).

**Implemented:**
- `frontend/market.html`: suppress all customer-visible references to Pattern Test, 3/4 prospective test counts, number of monitored matchdays, retrospective study statistics, internal validation gates, redundant per-fixture round timing text and false adaptive ranking/confidence numbers. Each selection displays simple fixture and market with existing Select action; `adaptiveInfo` produces a short **Market alert** only when a genuine `RED_FOLDER` risk warning is present: rising season-relative bookmaker odds or unusual number of qualifying fixtures. Hidden monitoring banner stays hidden; source collection still performs all ongoing research and saves statistics for admin and subsequent outcome validation. Do not falsely claim unvalidated bets are guaranteed or 'high confidence'.
- `frontend/client.html`: put automatically prepared **Current Matchday · VIP Market Watch** ABOVE the separately curated history. The live overview consumes the same authenticated cached `/api/recommended-picks` snapshot but renders all authorized current fixture/market selections, prioritizing those meeting the independently screened shortlist without disguising the remainder as confirmed wins. Show warning only where actual Red Folder flags exist; no raw 3/4 data or Pattern Test brand mention. This is a read-only live market watch, never an automated publication into `premium_pick_entries`; no fake wins and no additional betPawa requests per user.
- The old `premiumPicksSection` is clearly named **Published Picks & Results**; administrator-published rows and graded outcomes remain unchanged, with a 'Latest Published' tab only for actively upcoming/recently finished (within 10 minutes) published matchdays; older ones move to Past Results promptly, rather than showing a 05:50 morning record at 09:40 as live. No history deleted.
- `frontend/bpv-stadium-dashboard.js`: sidebar VIP shortcut now leads to `#modelRecommendationsSection` (the live snapshot); old `#premiumPicksSection` links remain valid for historical records.

**Important product boundary:** The VIP live watch and manually published Premium Picks are DIFFERENT sources. Automatically refreshing the live watch does **not** silently auto-publish picks to Premium Picks or assume that an observation-only candidate has passed forward validation. The admin Pattern Test `total/all` default remains unchanged, with league selection all seven; avoid changing the historical hunter, tracking database, payment data or owner-controlled Premium Picks publication. Frontend labels and choice ordering should not assert an unsupported numerical win probability.

**Deployment:** Validate all frontend inline scripts using Node CI, update regression tests, merge green PR, verify live Railway SHA/replicas. Live authenticated view should show clean fixture/market cards, conditional risk alerts, the VIP live watch first and old publication records separately as history. The internal Pattern Test stats should remain accessible only to admins or backend research systems, not in customer-facing text.


---

## 37. Current-season descriptive hit rates, genuine prepared-round odds, and theme-aware selection labels — 2026-11-30

**Owner request:** New screenshots confirmed a clean Overs page and live VIP Market Watch. Owner wants win percentages from the **current season, not past seasons**, green-colored markets under "Selections at a glance", and asks why live odds disappeared. Internal forward counts/validation labels must REMAIN hidden from customers except real risk warnings (owner directive in #36).

**Root causes:** The background Pattern Test engine received per-role/market `current_wins/current_n` from the same admin season report, but only stored those counts in `adaptive_season_training` and intentionally left `top_historical_win_rate` null for unvalidated selections. No descriptive current-season percentage was passed to market UI. `quotes_for_round` extracted real bookmaker prices for `pattern_odds_monitor.annotate_report` but did NOT pass them to customer predictions; `_price_quotes()` also rejected source-round cache older than 30 seconds even when the same five-minute upcoming round remained valid. Shared theme CSS could override the visual `.signal` market text within the selection-at-a-glance panel.

**Implemented:**
- `backend/adaptive_market_engine.py`: calculate `current_season_win_rate_pct = round(100 * current_wins / current_n,1)` only with actual completed current-season records (`current_n>0`, wins within [0,n]). This is DESCRIPTIVE, not a calibrated probability or claim about future success. Keep separate `adaptive_forward_*` internal evidence and never substitute historical past-season hit rates.
- Preserve the existing single collector architecture. Take only fresh, exact matching `next_round_id` cached bookmaker odds from `quotes_for_round`, with no new per-user betPawa requests or fake prices; widen internal same-round cache age from 30 to 240 seconds to account for historical research processing. Attach validated finite positive decimal odds only to the exact league/fixture/market candidate, as `decimal_odds` (2 decimal places) and `quote_status=recorded_current_round`. Do not describe these as continuously streaming **live** odds. When unavailable or suspended, no price is claimed (`decimal_odds=null`, `quote_status=unavailable`). Current matchday snapshots expire at their verified round close as before.
- `frontend/market.html` now shows `Current season 75.0%` and `Recorded odds 1.67` (only if those sample values are genuinely present), or subdued `Odds unavailable`, on fixture and selection cards without exposing admin-only forward test counts. Scoped high-specificity theme CSS restores theme-aware green `.signal` text under "Selections at a glance"; no hard-coded dark/light palette.
- `frontend/client.html` live VIP Market Watch displays each market with current-season percentage when available and `@ 1.67` only when the source offered a real recorded quote. Footer clarifies season metrics are from actual completed results, and bookmaker prices can change after recording. Manually published VIP outcomes/archives and account/payment data remain untouched.
- `tests/test_adaptive_market_engine.py` validates percent from current rather than past data, unavailable prices, NaN/Inf rejection and exact quote matching; `tests/test_frontend_js.py` verifies percent/odds and theme styling. Backend observers still store season-specific risk warnings without broadcasting raw monitoring logs.

**Remaining limitations:** A price recorded at the round-preparation moment can change before it closes. No continuous intraround streaming, no client-triggered external scraper, and no guarantee all source markets include active/supported quote rows. If the provider supplies no unambiguous price in a fresh cached source round, the customer must see `Odds unavailable`, not a fabricated number. Railway diagnostics can show snapshot preparation success but do not prove live quote availability until authenticated UI/source observations. Monitor quote coverage in a later verified round before promising that every fixture carries odds.

**Rollout:** Run CI and JS syntax checks, merge the passed PR, verify exact Railway SHA & service health, then manually check an authenticated next-round Overs/BTTS page and VIP Market Watch. Sync `local-fallback-windows` to the same merged commit, and do not claim browser interaction was verified without actually doing it.


---

## 38. VIP one-click My Combo and market-specific anomaly details — 2026-11-30

**Owner's screenshots and request:** VIP Market Watch lists multiple separate selections for each fixture, e.g. French Over 2.5, BTTS YES and Under 3.5, but an "Unusual market activity" label was positioned ambiguously after the row: a user could not tell **which exact market** triggered Red Folder. Owner requests that **VIP users select a pick directly from their VIP dashboard and add it immediately to My Combo**, and a concise, optional explanation showing the particular affected market and supporting actual season observations. Keep professional styling, theme adaptability and the existing background Pattern Test monitoring (do not expose internal prospective testing counts).

**Implementation:**
- `backend/main.py` adds authenticated `POST /api/client/vip-combo`, requiring an active VIP account and existing write-origin/CSRF verification, reading **only** an unexpired, already verified cached prepared snapshot. It accepts season, matchday, round ID, league, target home/away, expected market, selected boolean; rejects stale, fabricated or ambiguous selections and closed/unknown matchdays. This does NOT fetch betPawa data and cannot be used by Free users. The read-only `GET /api/recommended-picks` additionally returns `combo_editable` and this account's current selected keys for VIP; Free users see no saved keys or interactive save controls. Never return other users' combo.
- `backend/db.py` adds `save_vip_market_selection()`, with a SQLite immediate transaction to upsert only the verified prediction into existing `user_prediction_batches` / `user_predictions` for that account and round, preserving all existing data and previous selections, idempotent updates, and edits only while `outcome='PENDING'`. `vip_current_combo_keys()` reads current, pending selected picks only. This allows selecting TWO different markets on the same fixture; it never conflates them. Graded picks remain immutable; no payments/subscriptions/account alterations.
- `frontend/client.html`: each market chip has a small **+ Combo** / **✓ In Combo** toggle directly beside it, with accessible labels/pressed state and real POST-on-click feedback; no navigating to Overs/BTTS is necessary. When selected, reload that account's current-round Combo keys from the API response. A specific `RED_FOLDER` warning now appears in its OWN `vipMarketChoice` grouping, as a compact collapsible `details` disclosure. Odds anomaly: show recorded quoted odds and earlier season observed maximum **only if those are genuine available values**; selection-count anomaly: current qualifying fixtures versus previously observed season maximum. Explain neither is a certain loss nor proof of bookmaker manipulation. Other markets on the same match have NO warning unless they independently trigger one. All labels use existing theme variables; mobile controls at least 44px.
- Preserve the established read-only public market Watch functionality, automatic background preparation, odds on verified upcoming fixtures, season rates, historical VIP published picks and client My Picks Hub. No internal forward record table becomes public; do not hide otherwise qualifying selections during anomalies.
- `tests/test_vip_combo.py` tests idempotent same-market saves, two independent markets on one fixture, account isolation, VIP entitlement, stale round/expired round, forged market rejection, graded-row lock and write-origin verification. `tests/test_frontend_js.py` guards the market-scoped alert and Combo UI controls.

**Operations and handover:** After CI passes, merge the exact commit in the PR; verify Railway production deployment and service health, then sync `local-fallback-windows` to the same merged SHA. Browser click behavior on a real logged-in VIP session requires independent verification. Monitor for any `/api/client/vip-combo` 409 (stale or closed matchday): that is a correct protective rejection. Never silently save to an old season. Never claim a real win rate is a predictive guarantee.


---

## 39. Season-local High Alert → Moderate Risk → Shift / Recovery / Verified Alternative — 2026-11-30

**Explicit requirement:** Owner asked to implement the remainder of the warning lifecycle previously agreed: a genuine abnormal selection surge or upward odds anomaly is High Alert (internal "Red Folder"), the following matchday carries Moderate Risk while continuing to display selections, prospectively settled deterioration can lead to Possible Pattern Shift, and only a frozen alternative validated on later completed matchdays can receive a New Pattern Forward-Verified status. If the original observed performance recovers, the warning clears. Make expandable alerts polished and specific to the exact league/role/market, theme-aware, never spam raw research results or internal roles/counters to users. No bookmaker-motive claims, no guaranteed win predictions and **never hide otherwise qualifying matches**.

**Architecture implemented:**
- New `backend/pattern_risk_lifecycle.py` owns two tiny, temporary, per-season SQLite tables: `pattern_risk_lifecycle` (market state, first/latest high MD, frozen pre-alert wins/tests, frozen challenger) and `pattern_risk_events` (idempotent high-alert reason once per market/matchday). Existing `adaptive_forward_trials` supplies genuine *subsequently settled* outcome evidence. All use the existing Railway volume/SQLite and one shared collector; there is no separate browser worker, polling or Neon dependency. Upon season transition, clear only these research tables and preserve accounts, payments, ledgers and existing completed history.
- State transitions per `(season,league,trigger_role,market)`: High Alert only for actual `RED_FOLDER` upward odds/selection-count anomaly; on a later MD Moderate Risk while monitoring; Possible Shift after at least 8 completed pre-alert trigger tests and at least 8 post-alert trigger tests from 3 distinct MDs plus a >=20-percentage-point deterioration. This numerical sample/effect gate is a *research policy*, never a fixed odds threshold nor a calibrated future win probability. If post-alert results meet the original baseline within 10 points after sufficient settled evidence, mark `RECOVERED` and remove the customer warning.
- Following deterioration, choose an eligible alternative *same league/trigger role* from already scored post-alert observations (>=8 trigger tests/3 MDs, observed >=60% and ahead of incumbent), but **freeze it at that next MD**. Those discovery observations are not forward validation. Confirm a New Pattern only after **12 additional independent triggers spanning at least 5 distinct settled MDs AFTER that freeze**, observed >=60% and ahead of the incumbent in the equivalent forward interval. If no contender qualifies, remain in Possible Shift; no invented replacement. This is "forward-verified" sample evidence, NOT a certain predictive advantage. Both-role triggers are grouped by source position to avoid artificially multiplying one event.
- `backend/adaptive_market_engine.advance` invokes this risk lifecycle once each shared prepared round, after grading older prospective trials and annotating genuinely sourced odds. Runtime monitoring covers active candidate markets and previously alerted market keys, even if a market is not shown in the current admin result. It emits Moderate/Shift/Verified notice only for the affected market; current high alert stays attached only to the actual triggering quote or selection-count fixture. State is idempotent within the same round, including temporary quote disappearance. A confirmed alternative is added ONLY if its market/fixture appears in the actual source-verified upcoming watchlist. The incumbent remains displayed. 1X2/DC, manually published VIP records, all accounts/payment rows and My Combo remain unchanged. Research failure is logged privately and does not interrupt the source feed.
- `frontend/client.html` now renders polished expandable, **market-specific**, theme-adaptive risk details in four tones (red high, amber moderate, blue/info possible shift, green verified alternative). Real odds or selection-count before/after values become a 2-column mini metric grid only when both source values are genuine; missing values are omitted, not filled from examples. Small footer explains uncertainty. VIP's + Combo remains directly attached to each market. `frontend/market.html` renders compact disclosures for exactly these stages; no giant monitoring banners or raw internal testing counters.
- Old `pattern_odds_monitor.py` continues calculating unusual increases from the **whole current season's earlier recorded prices**, not yesterday or an assumed 2.00 price threshold; `MIN_PRE_EVENTS` and related thresholds are for evidence sufficiency, not numeric odds benchmarks. All matchday windows use verified provider source. A client's Refresh still reveals cached selections without another betPawa call.
- `tests/test_pattern_risk_lifecycle.py`: frozen-state and post-alert test windows, HIGH→MODERATE on later MD, stable repeat-round alert, genuinely deteriorated post-alert performance, candidate frozen before later validation, new verified alternative on later 5+ MDs, evidence-based recovery, insufficient samples and exact market/league isolation. `tests/test_frontend_js.py`: all four statuses, themed disclosures, backend integration and absence of fixed odds cutoffs.
 
**Operations:** Run CI and fix any regression before merge. After green PR merge, verify exact Railway SHA, successful service deployment and healthy replica, then fast-forward `local-fallback-windows`. The first customer Moderate Risk alerts cannot be retroactive to old unpersisted high-alert events; they begin accumulating only from verified observations after deployment. Validation takes multiple real matchdays—do not promise instant shift detection or immediate verified replacement at first startup. Browser confirmation with an actual authenticated session remains separate from automated tests.


---

## 40. Unified Live Matchday Status Bar — 2026-11-30

**Owner's explicit design requirements:** Replace the former long plaintext live matchday feed line above dashboard personal performance stats with a compact, elevated horizontal 5-column panel across Dashboard, My Picks Hub, Overs, Unders, BTTS, 1X2, VIP Predictions. The fields are **Official Feed** (accurate green/amber/red state with subtle pulse), **Season**, **Playing Now** (current matchday and true source EAT round window), **Up Next** (next matchday/round schedule), and **Last Verified** (shield-check icon and timestamp of the most recent ACTUAL successful feed verification, not browser clock). Add per-section hover/focus tooltips, a very thin current-round elapsed-time progress line, responsive two-column wrapping when sidebar reduces center space, complete compatibility with all eight themes, and reduced-motion support. No fabricated source status or match start time and no prediction, payments, permissions or subscription changes.

**Implementation:**
- New **single reusable** `frontend/bpv-live-status.js` module served at `GET /bpv-live-status.js` (no-cache) on existing FastAPI. `window.BPVLiveStatus.create(host)` installs exactly the same status bar regardless of member route; controls its own verified snapshot, polling, progress animation and cleanup. Script is included *before* the shared deferred `bpv-stadium-dashboard.js` in `frontend/client.html`, `frontend/market.html`, `frontend/picks.html`. These three templates provide all seven routes; VIP uses `/client#modelRecommendationsSection`.
- Shared `frontend/bpv-stadium-dashboard.js` creates the status bar inside the existing performance overview directly above cards on Dashboard and My Picks Hub and at the start of the central market content for Overs/Unders/BTTS/1X2. It replaces former `#stadium-live-feed` one-line message, prevents duplicate season-status polling and uses the component's **same verified snapshot** for existing pending-saved-pick filtering and current H2H rail verification. Non-trivial account research is refreshed only when verified active/next source round ID actually changes; not every clock tick. The market 'Check' buttons retain their independent deliberate interaction, without a secondary bookmaker research operation on every progress tick.
- `frontend/bpv-live-status.js` makes a single authenticated `GET /api/virtual/season-status` every 30s while page visible and on visibility restoration. Status turns green only if provider-verified `status=live`, current round start/end actually bracket current time, last successful server verification is recent (<=75 seconds), and the latest synchronization did not fail. An outdated window or recent failed request gives amber; missing source or sufficiently stale data gives red; initial state is connecting. It uses verified `verified_at_utc` from source response; it **never** displays `Date.now()` or current device clock as the verification timestamp. All clocks and tooltip times use `Intl.DateTimeFormat(...,{timeZone:"Africa/Kampala"})`. A 1s lightweight local tick interpolates a 0–100% 2px progress bar between true start and end times, resetting to zero on verified new round; no new network request on repaint. Tooltips are keyboard-accessible via focus as well as smooth hover. The five zones are narrow and aligned, with a shield-check vector.
- `frontend/bpv-themes.css` appends source-themed styles based on `--bpv-* tokens` for cards, borders, labels, accent, shadows and semantic red/amber/green feed state. 12px rounded shell with 13px padding, subtle lift and dividers on wide container. The *actual content-width* `@container bpv-matchday (max-width:740px)` query stacks into two columns and a full-width final verification item when the sidebar is pinned/expanded or device is narrow. Smaller containers retain readable numeric labels; no horizontal scrolling or clipped data. Animations and transitions honor `prefers-reduced-motion`.
- Server endpoint `backend/main.py::virtual_season_status` now reuses one process-local verified provider catalog result for 15s under `threading.Lock`, sharply limiting concurrent user-driven bookmaker catalog work. **The cached `verified_at_utc` remains identical to the actual retrieval time**; it is never replaced with current time on cache hits. On unverified catalog or upstream errors, fail visibly rather than claiming a healthy feed. Account authentication remains required. This is in-process only and not a new Railway worker or external storage service.
- Tests: `tests/test_frontend_js.py` verifies all pages use the same module, five exact labels, actual source times, subscription to one feed, theme/container/reduced-motion styles and Node syntax. `tests/test_season_status_cache.py` verifies shared calls preserve real verification timestamps, refresh after expiry and never cache unavailable data as success. GitHub Actions must pass before merge.

**Limitations and operational checks:** Color describes the health/age of the last successful **catalog** verification, not network speed, individual match result settlement or bookmaker payout availability. It must not silently upgrade provider data from a future/expired round to green. Responsive check needed on Android and desktop with sidebar pinned/unpinned: the container query adapts to the available main column. Where provider does not expose an upcoming round window, show `Schedule unavailable`, not an estimate. The web UI should visually be inspected in an authenticated browser when possible; running CI alone is not a pixel-level browser audit. `local-fallback-windows` must be synced to final merged main SHA after production deployment, per project handover rule.


---

## 41. Owner-submitted betting screenshots: honest Win Proof attribution — 2026-11-30

Owner provided many real betpawa screenshots (dark and light source themes) for the existing moderated Win Proof gallery, alongside AI-generated **fictional edits** varying balances, IDs and betting results. **Only originals with privacy redactions are appropriate to publish as evidence. Never use the fictional/generated screenshots as actual bets, imply a batch from one owner represents unrelated winning community members, or invent winners/username endorsements.** Screenshot moderation is not bookmaker payout verification or proof that BPV predictions caused the result.

- Backend `backend/win_proofs.py::import_curated_archive` continues using admin-authenticated redaction-confirmed import into the existing persistent volume, maintaining source integrity and account safeguards; owner-curated images now have caption **Owner-submitted betting result** (rather than the potentially misleading `Community win`). Direct authentic member submissions retain their actual account username and existing consent/review workflow.
- `frontend/admin.html` curator UI and confirmation now state that owner-origin screenshots are NOT independent verification or separate community contributors. `frontend/index.html` description distinguishes owner from community contributions and preserves uncertainty text.
- Existing ZIP import accepts 1–25 PNG/JPG/WebP images, max 10 MB archive, each image <=3 MB. It requires a current administrator browser session plus conscious redaction confirmation. Do not bypass production moderation/authentication with unverified SQL entries or deploy fabricated images as static public proof. User will upload the privacy-reviewed original archive through Admin Console → Win Proof → Import owner-submitted betting screenshots. Browser-authenticated upload is not available via the connected source/deployment tools.
- Keep public image dimensions and gallery animation, allow mixed outcome evidence and real visual theme variety based on the authentic source screenshots. Never change actual balance/stake/odds/payout amounts to simulate different bettors.


---

## 42. Seamless Win Proof motion from even 1–2 approved screenshots; accurate public counts & WhatsApp contributor attribution — 2026-11-30

**Owner screenshot:** Production gallery had exactly TWO approved cards (one @Mado, one @admin) and did not move. User rightly expects moving images even with only two approved items. Earlier frontend required `list.length>=3` to activate animation; there was no numeric count in the public API or homepage. User additionally identified non-site-member contributors `@king`, `@unknown`, `@notorious` to whom specific authentic receipts may belong, but stake sizes alone must never be used to impersonate these people.

**Changes:**
- `frontend/index.html`: removes `>=3` restriction. On successful API response, build enough repetitions of the authentic approved list that one whole group exceeds the actual gallery viewport, duplicate the **complete identical group** and continuously translate half the track width at constant distance-based speed (43 px/s). Supports 1, 2 and many approved screenshots. `ResizeObserver` rebuilds for resized windows; hover/focus pauses and `prefers-reduced-motion` disables autoplay (horizontal browsing remains possible). Keeps empty/error UI hidden until the actual fetch completes, avoiding crawler-style initial empty-state flashes. Header badge `N approved screenshots` uses the API's true `approved_count`. Do NOT label merely moderator-approved screenshots as bookmaker-verified betting payouts.
- `backend/win_proofs.py`: additive optional database columns `contributor_handle` and `source_type` preserve existing proof rows. Public `_item` includes precise source type `owner`, `member` or `whatsapp` and the public API now returns `approved_count` from the approved/active-account DB query (not `len(items)` alone, which could be paginated). Existing @Mado remains genuinely member-attributed; old admin screenshots clearly display as owner-submitted rather than falsely implying an independent member. `public_gallery` remains approved-only, images remain private until approval.
- `POST /api/admin/win-proofs/import` accepts OPTIONAL `attributions` mapping ZIP image filename → specifically CONFIRMED `king`, `unknown` or `notorious`. Each mapping must match an image in the archive and passes validation, otherwise request is rejected. A mapped screenshot displays `Submitted by @handle` and source type `whatsapp`. Unmapped screenshots remain accurately owner-submitted. Admin review/permission and source privacy protection remain required. Do not infer who won a bet based on stake size or vary betting amounts; do not modify image pixels beyond explicit privacy redaction.
- `frontend/admin.html` adds a per-file confirmed attribution text area where admin can enter `owner_original_01.webp = king` etc before uploading the reviewed ZIP. Owner has said they approved images in WhatsApp, but those assertions do not give the assistant a per-image contributor ledger or authenticated publication access. Only record confirmed mapping when owner supplies it. Authenticated admin import remains deliberate and is not bypassed by deploy.
- `tests/test_win_proofs.py` covers true public approved total, exact allowed contributor mapping, invalid filenames/handles rejected, preservation of unmapped owner source. `tests/test_frontend_js.py` checks scrolling for two images, dynamic width, reduced-motion and admin mapping inputs.

**IMPORTANT operational distinction:** GitHub code deployment does not itself upload images to the persistent live gallery, because approved proof images live in Railway's volume and the importer requires real admin authorization + privacy confirmation. There are currently 2 public approved screenshots according to user-supplied public API response (not a production value independently verified at development time). An existing ZIP `BPV_Original_Submitted_Proofs_Privacy_Review.zip` was prepared previously from provided screenshot uploads but still requires user privacy review. AI-generated fake screenshots or generated variants with fabricated balances/stakes/IDs **must never be displayed as genuine community wins**. Do not claim images have been uploaded when only code was deployed. Sync local fallback to merged SHA, verify CI and Railway.


---

## 43. Win Proof owner-caption suppression and production gallery — 2026-11-30 (PR #86)

- **User requirement:** The real moving Win Proof gallery was confirmed to be working well. Remove the visible "Owner submitted" text from screenshots curated by the site owner; leave those cards visually uncaptioned, while keeping genuine submissions from other users credited by their actual username.
- **Implementation:** `frontend/index.html` card renderer checks `item.source_type === "owner"` (and the legacy caption `Owner-submitted betting result`) and omits the per-card `figcaption` entirely for those images. Member and explicitly confirmed WhatsApp contributor cards retain their actual `Submitted by @handle` attribution and provenance note. No changes to the API's `source_type`, `caption`, stored metadata, images, admin approvals, public gallery description/disclosures or frontend scrolling mechanism.
- **Source integrity:** Removing a visible per-card owner label does *not* convert an owner screenshot into a community-member win. Preserve real attribution in backend metadata and the gallery-wide explanation. Never fabricate user names or payment verification.
- **Deployment:** PR #86 merged into `main` as commit `5ae4e5f417cebb32a5d048440f96d65a88c6ae46`; Railway production deployment reported SUCCESS. The user reported the moving gallery worked before this caption-only change. The admin-imported 15 privacy-reviewed images were reported as uploaded by the user; do not claim an independently verified public count unless the live public API is checked.
- **Invariant:** Keep scrolling, theme styling, current card/image dimensions, authentication and admin review intact. Never restore owner labels in a shared theme override or introduce synthetic proofs.

---

## 44. Theme-aware animated performance statistic cards — 2026-11-30 (PR #87)

- **Scope:** Four existing statistics in the shared `frontend/bpv-stadium-dashboard.js` component: `Graded hit rate` (`stadium-win-rate`), `Graded wins` (`stadium-win-total`), `Selected picks` (`stadium-pick-total`), `Reported net P/L` (`stadium-journal-profit`). This shared dashboard component is reused on the main client dashboard and related member pages. No modification to prediction, journal, or financial calculations.
- **Visual effects:** CSS in `frontend/bpv-themes.css`, scoped to `:root[data-bpv-theme] .stadium-stat`, replaces the static bottom accent with a 2.5px flowing gradient underlay cycling every 5s; four cards use staggered negative delays. A masked conic-gradient `::after` overlay creates a rounded perimeter light orbit (2px stroke, 2.6s/revolution) on mouse hover, with 4px vertical lift, understated accent-tinted shadow and border brightening. Touch uses a smaller pressed-state effect. All accent shades derive from existing theme variables `--bpv-primary`, `--bpv-highlight`, `--bpv-border`, and `--bpv-text`; no new hardcoded single-theme border colours. Layered pseudo-elements preserve original cards' sizing, padding and layout; pinned sidebar/right panels must remain undisturbed.
- **Accessibility and efficiency:** `IntersectionObserver` applies `bpv-stat-visible` only while each card intersects the viewport. `visibilitychange` pauses when the document is hidden. `prefers-reduced-motion: reduce` disables continuous animations and transitions; CSS uses masked overlays and transforms, avoiding animated layout properties. Preserve visible focus and user-selected themes.
- **Accurate live pulses:** `updateStatValue(id,value)` updates the real displayed values after successful `/api/client/picks` or `/api/client/bet-journal` requests. A brief 0.85s CSS pulse is shown only when a previous non-placeholder value actually differs; the first placeholder hydration does not pulse. The pulse conveys a value change, **not** a win or verified payout. The net P/L remains manually self-reported.
- **Tests:** `tests/test_stat_card_motion.py` adds source-level regression checks for card labels/IDs, real API bindings, theme variable use, visibility pausing, reduced-motion handling, and genuine-update-only pulses. These are not substitutes for pixel-level visual/interaction testing across themes and screen sizes. During implementation, tool-reported GitHub Actions results for the PR head were empty, so do not claim that the entire CI suite was confirmed passing on this feature.
- **Deployment:** PR #87 merged into `main`, commit `9e5b0861081f79d9b276efa73502df8a9d5952ef`. Railway project `vigilant-enjoyment`, service `betpawa-predictor`, environment `production` reported deployment `f4a9d537-9220-4bfa-aa05-b05f3c76c5ba` SUCCESS for this exact commit. Site: `https://bpvirtual.cc.cd/client`. Check the current Railway commit and the rendered four-card interface when investigating a future animation issue.
- **Preservation:** Do not alter sidebar/navigation, card text, statistics, right-side layout, existing themes, the successful Win Proof gallery or access controls to implement/revise these visual effects.

**Handover maintenance note:** Sections 41–42 describe the system *at their historical implementation dates*. Later updates in Sections 43–44 supersede any earlier statements implying owner captions are still visible or the two-image gallery still does not animate. Future contributors should distinguish observed production status from code inspection and always append a dated change summary for material new features.


---

## 41. Site ownership proof for independent Claude security review — 2026-11-30

- Public ownership challenge: `https://bpvirtual.cc.cd/.well-known/bpv-ownership.txt` (FastAPI FileResponse from `frontend/.well-known/bpv-ownership.txt`).
- Challenge value is a deliberately public nonce for **independent confirmation of web application deployment control**, not a credential or token granting access.
- Reviewer must fetch the URL directly over HTTPS and compare the full challenge. A GitHub or hosting screenshot on its own is weaker proof of currently deployed website control.
- **Testing limits:** Publication of a proof file does not authorize destructive testing, denial-of-service/load testing, credential guessing, user-account access, payment manipulation or attacking external hosts. An active penetration test still requires separately agreed target, authorized accounts, time window and conservative rate limits; use staging and synthetic data for disruptive test cases.
- Test: `tests/test_ownership_challenge.py`. If the owner wants to revoke the public proof later, delete the endpoint and published file in a reviewed PR and deploy.


---

## 42. Security assessment follow-up: headers, origins, payment PDFs, Railway routing — 2026-11-30

**Owner instruction:** Preserve the existing administrator username and password unchanged. Confirm reported vulnerabilities against the actual source; make safe improvements now, run regression tests, then deploy. Preserve production accounts, SQLite volume, predictions, payments, Win Proofs, and Cloudflare routing.

**Confirmed configuration:** The Cloudflare zone `bpvirtual.cc.cd` is ACTIVE and DNS CNAME for its apex is **proxied**; CNAME routes to `bgdazycs.up.railway.app` (Railway custom-domain target). Railway production `betpawa-predictor` currently has custom domain `bpvirtual.cc.cd`, an extra generated **public service domain** `bpvirtual.up.railway.app`, one healthy service replica, and 500 MB volume mounted at `/var/data`. The generated service domain is a possible Cloudflare-WAF bypass, not proof of a successful security compromise. Preserve the custom domain and proxy. Remove only the generated service domain **after verifying** that production remains reachable through the custom domain; the custom-domain CNAME target is separate. Some users previously relied on the Railway URL as a backup; the correct public URL thereafter is `https://bpvirtual.cc.cd`. Do NOT deploy Cloudflare Authenticated Origin Pulls directly to the Railway service: support for that transport hasn't been verified.

**Code review / changes:**
- `backend/main.py`: global HTTP middleware sets `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy` disabling camera/mic/geolocation, enforced minimalist CSP `frame-ancestors 'none'; object-src 'none'; base-uri 'self'`, and a **report-only** CSP for scripts, fonts, images, connections, forms. Report-only deliberately avoids breaking legacy inline JS, the multi-theme selector, external fonts, auth forms and live dashboards; assess browser violation reports before enforcing strict `script-src`. HSTS for HTTPS / configured HTTPS public origin starts at a cautious 24h (`max-age=86400`) **without includeSubDomains** for a delegated cc.cd domain.
- All unsafe HTTP verbs (POST/PUT/PATCH/DELETE) now use the same origin check at middleware level, so endpoints added later do not silently miss `_verify_write_origin`. Reject any cross-site `Sec-Fetch-Site`, cross-origin `Origin`, and mismatching `Referer` when Origin is absent. Compare schemes, hostnames and ports with `PREDICTOR_PUBLIC_BASE_URL` (HTTPS canonical) or local request URL in development. Retain compatibility for same-origin/browser traffic and controlled CLI/test clients without those headers. This does not replace authorization or rate limiting.
- `backend/purchase_requests.py` retains 2 MB uploads, private SQLite BLOBs, SHA-256 duplicate detection, manual approval, admin-only proof download as `application/octet-stream` with attachment and nosniff, and the already sanitized WebP Win Proof system. Tighten PDF branch to require a plausible PDF version/trailer, reject common active PDF actions (including PDF hex-escaped name variants). This is a conservative structural filter, **not** a complete PDF malware scanner. Original PNG/JPEG/WebP receipt compatibility is preserved; do not silently remove PDF without UX review.
- `tests/test_security_hardening_20261130.py` validates protection headers on public and 401 responses, cross-site POST denial even on unwrapped login, matching Origin allow-through, HSTS only for HTTPS canonical, and static PDF filters.
- Existing `backend/access.py` uses PBKDF2-salted password hashes, 30-day hashed session tokens, and invalidates sessions on change/reset. The login identifier/password stays unchanged. Login velocity/rate-limit review remains an explicit independent hardening track if Claude's audit confirms it is not covered by deployment/proxy rules; avoid anti-user lockouts from proxy IP confusion.

**Deployment safety:** Merge only after full CI. Validate custom domain, HTTPS, authentication, themes, dashboard and receipt upload. Then separately remove ONLY `bpvirtual.up.railway.app` from Railway domains, preserve `bpvirtual.cc.cd`, monitor Railway replica/requests and roll back by re-generating service domain if needed. Cloudflare custom-domain proxy remains active. Update `local-fallback-windows` to final main commit. If network probes are restricted, explicitly mark independent external HTTP verification limited and rely on Railway domain status/logs plus browser checks.


**2026-11-30 post-deployment verification (PR #89):** GitHub Actions #805 passed **290 tests**; production code commit `2c56af4490da3597cf83bfcf1d16dae1e4c9cbd7` deployed successfully on Railway. Service is **online (1/1 replicas, 0 warnings/criticals)** and custom `bpvirtual.cc.cd` is **verified, valid TLS certificate, propagated DNS**. After these checks the extra Railway-generated `bpvirtual.up.railway.app` domain was removed LIVE from the service. A second Railway domain list confirmed **serviceDomains=[]** and `customDomains=[bpvirtual.cc.cd]`; custom domain and attached persistent volume remained intact. Cloudflare apex CNAME remains proxied. This closes the easy named fallback-host route, but is **not cryptographic Cloudflare-origin authentication**: direct edge/origin access via other routing paths remains a separate hardening possibility. Do not claim complete prevention of Cloudflare bypass until a verified origin-authentication design is deployed. No admin username or password change occurred. Full external browser/site smoke-check requires an authenticated browser with reliable network access; connector checks confirm deployment, DNS/cert and replica, not all possible end-user paths.


---

## 43. Homepage Community Highlights below moving Win Proof gallery — 2026-11-30

**Owner request:** Make real Win Proof screenshots substantially more visible on the homepage by adding only **four** individually viewable, larger community screenshots below the existing continuously moving gallery. Newer *approved* community submissions should automatically replace older displayed screenshots. Preserve motion and honest attribution: owner-supplied images must not be represented as independent community submissions, and no balances, wins, usernames or fabricated member profiles should be invented. No manual file import required; existing dashboard member uploads and moderator approvals drive content.

**Implementation:**
- `backend/win_proofs.py::featured_community(limit=4)` returns up to four **approved** items from active accounts where the source is a genuine member upload (`source_type=member` or legacy non-admin member) or an explicitly contributor-attributed curated WhatsApp screenshot (`source_type=whatsapp` and nonempty confirmed contributor handle). Owner images are excluded, including legacy owner/admin rows. All information is sourced from the same public-safe `_item()` serialization as the moving gallery, with genuine image path and caption. Order by approval timestamp and ID newest-first; prefer distinct contributors, then fill remaining slots with other approved records. New approvals replace older ones; rejection removes the screenshot automatically. No new storage tables, fake wins, auto-approval or unverifiable account assignment.
- `backend/main.py::api_win_proofs` retains `items` and `approved_count` as before and adds `featured_community` for the new grid.
- `frontend/index.html`: a separate **Community highlights** section below the horizontal moving gallery, hidden entirely when there are no eligible approved community screenshots. Up to 4 larger screenshot cards with captions sourced from the API, view original sanitized image in a new tab. Responsive 4 desktop / 2 medium / 1 very narrow cards; uses theme variables with light/dark support, hover emphasis, and reduced-motion preference. Every 90 seconds while the page is visible, refresh **only** the featured community list; avoid unnecessarily resetting the main gallery's scroll animation and limit DOM replacement to changed IDs. No fabricated usernames or winning amounts.
- Regression tests in `tests/test_win_proofs.py` verify no owner images in highlights, approving a member adds proof, latest wins priority, moderation rejection removes, cap 4. `tests/test_frontend_js.py` verifies layout and refresh behavior.

**Operating notes:** There may be fewer than four screenshots until enough genuine community members submit and an administrator approves them. The independent showcase disappears when none exist; owner screenshots can continue displaying in the original moving gallery with the owner's provenance. Only approved images should ever be public. The existing transparency statement about submitted proof not constituting independently verified betting outcomes remains. This change does not modify any predictions, user balances, payments, approvals, accounts or subscription permissions.

**Release checklist:** Green full CI, merge to main, Railway successful build with healthy replica, verify the homepage and API outputs where accessible, and synchronize `local-fallback-windows`. Actual screenshot prominence should be visually checked on mobile and pinned-sidebar desktop when possible.


---

## 44. Admin Pattern Test high-alert odds warning layout and terminology — 2026-11-30

**User-reported screenshot bug:** In Admin → Pattern Test publication selector, a red `RED FOLDER · Unusual odds increase · previous 1.33–1.84 (12 matchdays)` notice wrapped vertically, one or two letters per line, enlarging the prediction card enormously. The root cause was injecting a full-width warning span as an unpositioned additional child into a four-column CSS-grid checkbox label `.patternPublishMarket`; it inherited a narrow auto column. This was a **presentation bug**, not an odds-analysis error.

**Fix:** In `frontend/admin.html` the warning is now a compact, separate, keyboard-accessible `<details class="patternOddsWarning">` immediately **after** the checkbox market row inside the same fixture/market group, not nested in the checkbox label. Summary: **`High Alert · Unusual odds increase · Details`**. Expand to read a plain-English explanation and, only if actually provided, two clear data blocks: earlier current-season odds range, currently recorded price; optionally show genuine earlier observed matchday count. The conclusion says an unusual price does not guarantee a win or loss. Theme-aware danger highlight, readable panel widths, normal word breaking, responsive fact grid. Monitoring remains per affected market and entirely unchanged server-side. Learning label simplified to `Observing odds history`. Clicking to expand no longer risks toggling the market's publication checkbox. No auto-selected markets, blocked fixtures or probability claims.

**Tests:** `tests/test_frontend_js.py::test_admin_warning_is_compact_and_does_not_toggle_checkbox` verifies source wording, independent DOM placement, non-destructive checkbox behavior and responsive CSS. Run complete tests, merge when green, verify Railway exact deploy SHA/healthy replica and sync `local-fallback-windows`. Note: visual inspection using a real logged-in admin and actual alert data is still recommended; automated checks are not pixel-perfect browser validation.


---

## 45. Scalable Admin Win Proof moderation queue — 2026-11-30

**Reason:** Owner noticed that imported and future member win screenshots were flooding Admin → Win Proof with tall 4-column image cards, making the panel unusable as approval history grew. This is admin-only presentation/data-access maintenance, NOT an excuse to delete or suppress published community screenshots.

**Implementation:**
- `backend/win_proofs.py::admin_page(status="pending",page=1,per_page=12)`: a bounded, administrator-only SELECT with genuine per-status counts (pending, approved, rejected, all), newest-first within statuses and pending-first for All. SQL `LIMIT/OFFSET`, page validation, max 24 per page and clamping to last valid page if moderation empties the current page. Count query includes all historical records; nothing is auto-deleted. The legacy internal `admin_list(status="all")` retains its original 200-entry behavior for compatibility.
- `GET /api/admin/win-proofs` stays behind `_require_admin` and `private,no-store`; now accepts `status,page,per_page`, defaults to pending and 12/page, returns `items,status,page,per_page,pages,total,counts`. Existing `POST /api/admin/win-proofs/{id}/review`, deletion rights, consent rules, public gallery and uploaded image protection are unchanged.
- `frontend/admin.html` now displays a **compact pending review queue** by default, with a small fixed thumbnail, genuine submitter/source caption, ID/status/time, existing Approve/Reject (or Unpublish) actions, and an independent expandable 'Inspect full screenshot' section that does not interfere with moderation. Only 12 rows per page, accurate count pills, previous/next navigation and an empty pending-state message. Approved and rejected records remain accessible through the status dropdown rather than appearing in the default queue. The ZIP import form is placed in a **collapsed expandable panel** below the list; imports and attribution logic still work unchanged. Theme-variable colors, accessible labels, keyboard disclosure and responsive row reflow reduce visual congestion. API requests use request-serial guards to avoid late responses overwriting a newly selected filter.
- Tests: `tests/test_win_proofs.py::test_admin_review_queue_is_paginated_and_archives_are_retained` ensures admin-only access, correct counts, 12-item pages, sorted distinct page IDs, clamped archive pagination, retained history and invalid pagination returns 400. `tests/test_frontend_js.py::test_admin_win_proof_queue_compact_paginated_and_archived` checks compact queue DOM, pending-first filter, pagination, preview, actions and stale-request safety.
- This change does **not** affect the homeowner's moving Win Proof public gallery or newest-four approved community highlights; these remain driven by their existing approved-only public API. The admin archive can grow without the initial page rendering all history. Uploaded images and database rows remain on the persistent Railway volume.

**Deploy procedure:** Only merge green CI. Verify exact Railway commit and service replica health, then sync `local-fallback-windows`. An authenticated browser visual check remains useful after release; do not claim pixel-level verification from source tests alone.


---

## 46. December 2026 takeover checkpoint — what changed since section 45

**Historical scope:** Sections 0–45 trace the evolution from the original rule-based BetPawa virtual football predictor to accounts, seven leagues, per-market experiments, Pattern Test and research, Premium Picks publishing, personal selections, subscriptions, payment review, wallet/referrals, client/admin dashboards and community Win Proof. They should be read in order for *why* the decisions were made, but do not assume an early version's presentation still exists. The following changes were verified against merged GitHub PRs #93–#109 and current repository code on 1 December 2026.

**Verified production checkpoint before documenting:** main commit da0b5903e522450fcce874d3c08dee282e8ab872 is shown as Railway SUCCESS on the BPV production project. Its PR #109 GitHub Actions unit-test run reported 335 tests passed. This is a historical checkpoint, not a promise that a future production commit stays the same. Railway project bf0109c8-1088-4eaf-96ae-d0c2a8261556, service 6874e6bf-7138-47c5-b8b1-f2d66f12f1d8, production environment 61a2e793-e18d-4dee-b75a-4b057631eb0b. Confirm actual connection, status and latest SHA before deployment; do not disclose variable secrets.

**Tool-driven owner workflow:** The owner wants implementation, tests, GitHub PR/merge and Railway verification performed directly using connected GitHub and Railway tools, not a stream of copy-paste instructions or requests to log in to Railway. For a new ChatGPT conversation, connect the GitHub and Railway plugins explicitly; credentials and previous sessions do not transfer merely by importing these docs. Never claim a PR is deployed until the exact merged SHA shows SUCCESS and health is confirmed. Automation cost and account usage should be respected. The assistant should be direct, show work actually done, and distinguish CI from authenticated browser-level inspection.

## 47. Late November to early December releases: home, markets, moderation (PR #93–#101)

- **PR #93** (merge b1ce45df): Premium Picks Past Results became compact statistics instead of long match-by-match output. Six summary figures distinguish won, lost, mixed, pending and observation/watch records. Hit rate is calculated only from definitive graded outcomes. Latest Published still exposes actual entries.
- **PR #94** (cb0284dd): Removed a one-time public ownership verification endpoint and proof file when the owner confirmed its purpose was complete. Never reinstate a public proof token simply for a code review.
- **PR #95** (8ad553d0) briefly removed the public homepage illustrative prediction workspace and clarified approved screenshot image access: approved public gallery images may be served anonymously; pending and private images require permission; disabled-account material is not public. **PR #96** (a03c2082) reversed the workspace removal on owner's explicit request; keep the actual interactive homepage workspace, remove only the superficial “Interactive demo · illustrative” wording. PR #96 also tightened private/no-store cache headers on gated data. For any future redesign, do not repeat the removal mistake.
- **PR #97** (2b248d8b): Brought ROI calculator and My Picks Hub into the dashboard, removed unnecessary persistent right-side rail, grouped the client navigation, retained market pages and account-scoped pick data.
- **PR #98** (c2b98673): Began fixture-first VIP grouping; moved 1X2 research back to the appropriate dedicated route rather than cluttering the home/VIP area. Member Win Proof shows *counts* instead of an endless personal thumbnail grid; submissions stay stored, moderation and the moving approved homepage gallery remain intact. Authenticated My Account exposes the true Predictor Coins balance; do not credit fake wallet funds.
- **PR #99** (8dd12caa): Introduced themed unified client/admin dashboard scripts and account/queue summaries. **Critical production incident:** the pages referenced bpv-home-dashboard.js and bpv-admin-home.js but FastAPI had no routes to serve those scripts. CI and Railway SUCCESS did not mean the dashboard rendered; the owner still saw the old congested view. This is why **PR #100** (dd05e46f) added the actual JavaScript GET routes in backend/main.py and HTTP tests that request them, removed predictions from the home overview in favor of a VIP current-matchday count, moved security to Profile & Security detail, and kept ROI collapsed. Do not reintroduce the 404 regression. Browser verification is still required alongside automated tests.
- **PR #101** (34fe0a88): Completed market result cards (including 1X2) now show only fixture, bet/selection, FT score, WON/LOST/PENDING/VOID, with up to six initially and Show more for older entries. The owner rejected long “Time Unconfirmed”, “Expected play schedule” and “Historical successful time” essays in **past-result cards**. Current prediction analysis can still have truthful details, accessible on demand.

**Latest client home (/client):** small membership/subscription card, four personal performance metrics from real saved/graded selections and journal, shortcuts to workspaces, VIP current-day matchday *number of available predictions* (no individual match list on the home), genuine Predictor Coins, Win Proof counts, ROI collapsed. Detailed premium research belongs to the VIP section; 1X2 research belongs under its market page; Profile & Security controls belong in account detail, not the home. Do not turn speculative historical percentages into betting guarantees or profit estimates.

**VIP current-day count caveat:** The home uses existing recommended-picks/prepared-round APIs. During prior deployment logs, /api/recommended-picks returned 503 when no prepared verified matchday was available. In this case display unavailable/zero as appropriately defined by the current backend, and *never invent* an available pick count, source timestamp or implied probability. Investigate provider/prepared data rather than masking a real failure with fake values.

## 48. Header, navigation and dropdown UX releases (PR #102–#105 and #107–#109)

- **PR #102** (2d398a3e): Applied the owner's reference “Design 02 — Emerald Accent” to the VIP Market Watch banner. It uses actual season, verified matchday, calendar date and scheduled opening/closing in Africa/Kampala EAT, fixture count and genuine update time. Badge states LIVE/UPCOMING/LATEST VERIFIED/UNVERIFIED/UNAVAILABLE are based on source data, not example values. Theme tokens drive all accent colors. Smaller animated header accents apply sitewide without bloating every card. Respect prefers-reduced-motion; do not hard-code emerald for all themes.
- **PR #103** (390b0be0): Mobile admin navigation becomes Dashboard | Client view | Sections, with small in-page expanding section groups that do not cover the Pattern Test form. Client view is a **top-level item** beside Dashboard and the grouped admin tabs on desktop, NOT buried in a submenu. Sign out moved from the top header to the bottom footer. Its same PR also helped create fixture-level BTTS / OVERS / UNDERS family groupings.
- **PR #104** was closed without merge and superseded by **PR #105** (9cebb3b4). On VIP Market Watch, the *collapsed row* must contain the team fixture and only family labels: BTTS, OVERS, UNDERS (when those markets actually exist). Opening the team/fixture reveals individual bet options grouped under those families: e.g. BTTS YES or NO, Over 2.5, Under 3.5, each with **current-season observed win rate**, recorded bookmaker odds if available, anomaly/risk disclosure and + Combo action. Avoid showing “BTTS YES” on collapsed market chips, duplicating a link or introducing a separate unnecessary 1X2 research table into VIP.
- **PR #107** (9d3c9467): Desktop admin navigation groups collapse ~160ms after mouse/pen leaves the navbar; returning cancels the timer; clicking away closes. Mobile remains tap-controlled. This PR also fixed link-preview crawlers that request HEAD /, moved Open Graph metadata before JS and used a baseline JPEG preview.
- **PR #108** (d5ca825e): On **mobile only**, the slim admin Dashboard | Client view | Sections sticky row hides when the user scrolls down (~20px directional threshold past near-top), reappears when scrolling up (~14px) or near top, stays reachable on focus, and is not permanently floating over content. Respect reduced-motion. Desktop remains persistent.
- **PR #109** (da0b5903): Auto-dismiss custom desktop dropdowns after pointer exits for ~360–380ms: the Pattern Test **multi-select leagues picker**, globally shared Appearance/Theme picker, and client My Account floating account menu. Account popover is portaled to body, so hover of the trigger OR floating panel should retain it, including the gap between them. Pointer re-entry cancels dismissal; mouse/pen only; outside click and Escape can close. Mobile touch remains tap-controlled. **Never blindly auto-close every details element**: expanded VIP fixture evidence, personal outcomes, the admin analytics disclosure, and Win Proof forms are intentional readable details, not temporary selection dropdowns. Native browser selects remain browser-managed. Future custom settings menus may opt into the scoped data-bpv-dropdown-dismiss pattern.

**Owner's sustained UI rules:** Mobile first, readable 15–16px type, few large UI blocks, one concise home instead of a tall concatenated encyclopedia, fixture-first tables with optional expansion, high-value stats only, safe outcome wording, real pending status, tabs/menus accessible without scrolling miles to top. All eight themes use the same features and hierarchy, differing only in their established palette. Avoid restoring obsolete right rail, massive win screenshot grids, predictions list on home, giant ROI research blocks, or long explanatory paragraphs in settled results. Do not remove actual approved moving public Win Proof images simply to remove marketing text.

## 49. Public image and WhatsApp sharing (PR #106–#107)

- **PR #106** (de16b2b8) added a *public* 1200×630 BPV-branded image generated and cached in backend/og_preview.py. GET/HEAD /social-preview.jpg returns an image/jpeg; the canonical public frontend/index.html contains Open Graph title, description, absolute og:image/secure_url, width/height, Twitter summary_large_image tags. The card should advertise BPV brand, market picks, personal combos and historical results without inventing performance or accessing user accounts.
- **PR #107** addressed observed 405 from HEAD / during social crawlers' preliminary checks, adjusted metadata position before JS and used a baseline rather than progressive JPEG; version parameter was refreshed (currently ?v=20261201b in frontend/index.html at the PR #109 checkpoint).
- **IMPORTANT UNRESOLVED FACT:** The owner reported that WhatsApp's preview still did not display after the initial deployment. HTTP-level tests, Railway SUCCESS, metadata and a public image endpoint are **not proof** that the actual WhatsApp application displays the image. Reproduce with a fresh link and external crawler, inspect real HEAD/GET status, response size/content-type and Cloudflare/challenge/cache behavior, and check WhatsApp caching. Do not claim it is fixed until visually confirmed or a trusted crawler validator reports success. Avoid random metadata guessing; diagnose external access first.
- Public approved Win Proof image URLs are intentional to render the homepage; this does not imply every /api route is public. Account, admin, payment evidence, unapproved screenshot and private rules endpoints still require correct authorization and no-store.

## 50. Actual source map and architecture at the December 1 checkpoint

**Primary repository:** https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor (source of truth, main branch). Public site https://bpvirtual.cc.cd/ and admin https://bpvirtual.cc.cd/admin. Frontend is mostly HTML with inline JS and shared themed JS/CSS; backend is Python FastAPI with SQLite on a **persistent single-replica Railway volume**; Selenium/Chromium fetches provider content. It is *not* React, Next.js, Neon, Zoho Catalyst, or a generic cloned dashboard. Do not confuse with owner's other projects.

**Relevant backend entrypoints:** backend/main.py (routing, access and file delivery); providers/betpawa.py (provider), db.py (SQLite/storage); predictor.py / private_rules.py / rules_engine.py (protected rule logic); pattern_rotation.py / pattern_season_hunt.py / adaptive_market_engine.py / prepared_markets.py (Pattern Test and current-round preparation); pattern_live_quotes.py / pattern_odds_monitor.py / pattern_risk_lifecycle.py / current_seasons.py / time_windows.py; picks.py (private saved picks, Combo and journal); premium_picks.py (manual Premium publishing and grading); one_x_two_market.py and double_chance_research.py; recommendation_quality.py; access.py / access_links.py / purchase_requests.py / free_access.py / growth.py; referral_wallet.py / contributor_rewards.py / pattern_partners.py; win_proofs.py; admin_analytics.py; og_preview.py for public social preview.

**Relevant frontend files:** frontend/index.html is public landing, client.html is authenticated client home and VIP sections; frontend/bpv-home-dashboard.js builds the short home; bpv-stadium-dashboard.js controls client navigation and the account popup; bpv-admin-home.js builds the admin summary; admin.html retains actual admin forms and Pattern Test; market.html handles settled market cards; picks.html the personal Picks Hub; bpv-themes.js and bpv-themes.css provide global interactive components and all palettes; bpv-live-status.js / bpv-round-times.js display verified source status and EAT times; purchase.html / signup.html / login.html / partners.html; rotation-lab.html private advanced research UI. CSS, HTML and JS all matter; adding a script link without implementing FastAPI GET delivery has already caused a false-positive deployment.

**Key tests:** python -m unittest discover -s tests -v after pip install -r requirements-dev.txt, plus python -m compileall backend. December 1 PR #109: 335 tests passed in GitHub Actions. Specific regression files include test_compact_dashboard_live_routes.py (serve JS), test_unified_home_dashboards.py, test_compact_client_ui.py, test_admin_mobile_navigation.py, test_custom_dropdown_auto_dismiss.py, test_compact_market_results.py, test_lively_header_design.py, test_social_preview.py, test_win_proofs.py, test_pattern_publish.py, test_pattern_season_hunt.py, test_referral_wallet.py, test_security_hardening_20261130.py. The list will grow: discover tests instead of assuming an old count forever.

**Normal rollout:** branch from latest main, modify minimally, add/adjust regressions, ensure tests green, open PR, merge (squash if appropriate), verify Railway deploy for *exact merge commit*, check /api/status, and where possible test actual authenticated browser functionality and several screen widths/themes. Preserve database volume and backup. Cloudflare-fronted public domain vs direct Railway origin should be examined before changing security settings. The old direct origin bypass concern should not be “solved” with unverified platform changes that lock out the provider or members.

## 51. Data integrity, privacy and user-approved behavior that MUST survive

- **Never migrate, reset, replace or purge production SQLite data casually:** accounts, passwords/hashes, sessions, subscription expiry, manual purchase evidence and approval audit trails, referrals, commission wallet liabilities, free releases, personal picks/Combos/graded results, Pattern Partner submissions, public proof metadata/images, admin review archives, cached provider rounds, and manually published Premium selections. Confirm backup and restore before schema/storage changes.
- Keep the actual source-provider link and exact EAT clock: observed current-season hit rate is *descriptive evidence*, NOT a guaranteed future win probability, and certainly not proven financial ROI. Never invent odds, scores, dates or market availability. Risk/high-alert labels must remain per market and explainable but internal rule IDs/formulas remain server-side.
- Owner chooses and approves public Win Proof uploads; do **not** mass-remove their published gallery images. The member-facing personal Win Proof section should be **counts** with submissions behind an optional disclosure. Admin queue pending-first and 12/page, with Approved/Rejected history preserved. Public member highlights only show genuine approved member submissions; no invented winners.
- Account security appears under Profile & Security. Subscription, wallet and personal history must always be user-scoped. Admin gets correct elevated management view but no fictitious wallet coins.
- The product is independent from betPawa; age attestation is **25+** according to existing product requirements; responsible-use warnings stay visible. No claims of verified profit or financial returns from historical pattern results.
- Some historical docs state invitation-only prelaunch, Render hosting, first-version theme layout or historical test counts. They record milestones, **not the latest deployed contract**. The current code, actual Railway service, verified provider data and owner's latest instructions take precedence.
- Don't expose repo secrets, Railway environment values, user PII or session cookies in new handover files. The repository is public; documentation must be appropriate for public distribution.

## 52. Live caveats, verification gaps and next priorities

**Verified at handover:** README + prior historical handover sections exist; PRs #93–#103, #105–#109 are merged, while #104 was closed unmerged and superseded; main at da0b5903 (GitHub + Railway SUCCESS before docs update); 335 GitHub regression tests passed for that release. Tests do not prove WhatsApp link-card appearance nor pixel-perfect authenticated mobile UX.

**Outstanding / not confidently verified:**
1. WhatsApp/social link preview truly displays the 1200×630 image on recipients' devices. The owner previously said “not showing still.” HTTP and metadata fixes were deployed, but the in-app result requires external validation.
2. Intermittent prepared-round /api/recommended-picks 503/no verified active matchday. Investigate upstream collection/caching and exact close/open windows; home should show truthful unavailable state, not fabricated selections.
3. Real signed-in browser visual acceptance on phone and desktop: compact home, exact cards, VIP fixture expansion, drawer behavior, Pattern Test selector auto-close, all palette contrast, Win Proof gallery and admin moderation. Prior assistant had code/CI/deploy access but **not independent authenticated visual control**, so never conflate deployment SUCCESS with visual acceptance.
4. Railway volume backups/restore verification and Windows local fallback sync, if still applicable; do not assume sync happened from a PR description. Test recovery before changes to SQLite or money flows.
5. Periodic security/reliability audit of direct Railway origin, Cloudflare request handling, security headers and PDF/image evidence authorization, without exposing secrets or blocking source ingestion.
6. Strategy validation quality: compare season-aware empirical hit rates, genuine sample support, odds/selection grading and real money ROI **only** when the user supplies confirmed staking/winnings data; pattern research alone does not establish profitable betting.

**Do not mistake future work for delivered features:** full push notifications, universally verified provider schedule, future ML predictors, automatic external payments, or imaginary “live win probabilities” are not necessarily present just because a draft spec mentioned them.

## 53. Instructions to any incoming ChatGPT conversation or engineering agent

1. **Read this document, sections 46–53 first for recency, then 0–45 for full historical context.** Also read BPV_CHATGPT_START_HERE.md, README.md, RAILWAY_DEPLOY.md, NEW_PATTERNS/README.md and focused policy documents before touching related modules. If a linked source cannot be opened, say which source is unavailable rather than guessing.
2. **Verify your working reality** with current main HEAD, PR statuses, GitHub Actions, Railway latest production status/SHA, /api/status and repository tree. Do not reuse a historical SHA as if it is live now. Review existing uncommitted/out-of-band work if available; the ChatGPT connector cannot see a user's Windows disk.
3. Keep client-facing changes **concise, fixture-first, statistics-focused and themed consistently**. Home shows VIP count, not fixture recommendations. VIP shows market-family labels only until clicked. Historical results show bet, score, result. Admin tool selectors auto-close on desktop pointer exit; text/readable accordions do not. Mobile admin nav auto-hides down and restores up. Account security stays in Profile & Security.
4. Protect backend private pattern families, database integrity, privacy boundaries, ages/financial compliance, subscription access and correct Win Proof permissions. Implement authorized changes in code, not just conversational advice. Never hard-code demo win rates or claim confirmed betting profits from descriptive history.
5. Owner prefers hands-on automated execution with PR/CI/deploy and usage efficiency. Avoid repeated questions that were answered previously. If access/tools are missing, explain exactly what must be connected; never fake a merge, deployment, browser screenshot, file upload or a network test.
6. For new changes: isolate root cause; add a regression that could catch the same bug; test mobile/desktop and theme parity; merge green checks; match Railway SUCCESS to merged SHA; report caveats and user acceptance honestly. If a live feature cannot be verified, say so.
7. **Do not delete or rewrite this chronological handover.** Add short, dated appendices with PR, commit, real test evidence and true unresolved risks. Update the current snapshot at top and BPV_CHATGPT_START_HERE.md whenever owner requests a handoff. Continue BPV from the existing code and latest owner instruction; do not restart or duplicate finished milestones.


---

## 54. Permanent documentation system, exhaustive recorded history, and 2026-12-01 progress report

**Owner's direct request on 1 December 2026:** The handover must serve ANY incoming ChatGPT conversation, Claude, other AI or developer and encompass the **whole project's origin, purpose, decisions, code architecture, strategy research, commercial features, implementation incidents, every recoverable commit/PR/change, current verified status, unresolved matters, and next-step procedures**. A short “latest changes” summary is insufficient. The owner requested a proper GitHub `docs/` folder, a separate deeply detailed progress report dated 2026-12-01 named `report.md`, and a permanent non-vendor-specific `HANDOVER.md`. This documentation restructuring **itself** must be part of the history.

**Implementation:**
1. The complete ~227 KB/53-section historical handover was copied intact into `docs/HANDOVER.md` and extended with this section; preceding sections have not been deleted or summarized. Its opening header and audience were made AI-agnostic. The original root `CLAUDE_PROJECT_HANDOFF.md` becomes a **compatibility pointer** rather than a second independently maintained history.
2. `docs/reports/2026-12-01/report.md` is an independent, source-grounded progress report for today's status. It includes the product's evolution, features, market/data architecture, chronology, finance/access architecture, source/provider constraints, privacy/security, release/test/deployment evidence, unresolved issues, decisions and roadmap. It explicitly separates historical research evidence and mockups from verified deployed facts.
3. `docs/history/COMMITS.md` contains **278 `main`-reachable commits** from 2026-10-01 through the documentation PR #110's main commit `18275bb2`. The listing preserves UTC timestamp, exact SHA, subject, publicly recorded body, and a link to the full GitHub code diff for *each* commit. It is not a claim that erased branch-only, private or pre-Git commits can be recovered.
4. `docs/history/PULL_REQUESTS.md` covers **all 110 GitHub PRs** existing at the snapshot, preserving descriptions, state, dates, SHA and exact diff/review links. It records **107 merged**, **2 closed unmerged** (PR #85 superseded by other Win Proof work, PR #104 superseded by PR #105), and **1 still open** (PR #2, an old automatic payment gateway proposal). Do not merge PR #2 without fresh owner approval and a complete audit; current payments are manually verified, and automatic billing is not silently enabled.
5. `docs/history/PR_SOURCE_COMMITS.md` archives **883 original PR source-commit records (821 unique SHA values)** gathered from all 110 PRs, including intermediate feature branch commits hidden from main by squash merges and unmerged proposals. Each has its original timestamp, message and exact commit diff link. This closes an additional history gap beyond the 278 mainline commits. See also its explicit recoverability limitations.
6. `docs/START_HERE.md` provides a vendor-neutral takeover instruction, the need to connect GitHub/Railway tools in any new AI chat, and a verification-first workflow. `docs/README.md` is the index and `docs/report.md` links to the latest dated report. Repository root `README.md` and the legacy handover/start-here paths link to the canonical documentation for backward compatibility.
7. The documentation restructure is a **docs-only change**: it must not modify betting strategies, API exposure, account rules, database schema, subscriptions, balances, proof attachments, payments, or the production Railway configuration. Complete tests and merge a PR in the ordinary workflow, then record the PR number and SHA in the report/PR archive at the next refresh if not included by the baseline snapshot. A commit cannot literally enumerate itself before it exists; the live GitHub history provides the authoritative continuity.

**Documentation reorganization source change:** [GitHub PR #111](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/111) contains the work requested in this conversation: establishing the AI-neutral documents folder, 1 December progress report, root compatibility pointers, exact 278 mainline commits, all 110 prior PRs, all 883 source-PR commit entries and archive regression checks. This is a **docs/test-only PR**. Its final merge SHA and checks must be read from the linked GitHub PR; they cannot be pre-recorded into a file before GitHub creates the final merge commit. The historical indexes intentionally retain a cutoff at PR #110 and main 18275bb2; later updates must incorporate #111 and subsequent releases.

**How later AI work must update the archive:** Do not let the project history freeze again. After each major production change: (a) record user request, why, code files, exact PR/head and merge SHA, CI and Railway status, consequences and reversals in this handover; (b) update or generate the `main` commit and PR indices through the latest known SHA (using GitHub APIs); (c) append a dated progress report when a significant milestone or handover occurs; (d) update START_HERE with current blockers. Distinguish documented intent vs actual deployed behavior; keep unsupported facts explicitly marked unverified. Never leak secrets, identities, uploaded payments or sensitive evidence into this public repository.

**Complete-history limitation, not an omission:** The GitHub default branch only shows commits reachable from it; squash-merged feature branches may have additional source commits and PRs may have review activity not represented in the `main` commit graph. Individual PR links provide original changed-file diffs, branch commit lists and reviews. Earliest reachable `main` commit is dated 2026-10-01, whereas some experimental pattern analysis, conversations or local scripts may have preceded that. Their original unrecorded commits cannot truthfully be recovered. All original narrative and research files that survive in the repository remain linked and must not be “filled in” with guesses.
