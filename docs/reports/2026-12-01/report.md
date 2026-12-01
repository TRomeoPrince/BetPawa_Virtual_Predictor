# BPV — Full Project Progress and Development Report

**Report date:** 1 December 2026 (Africa/Kampala, UTC+03:00)  
**Report type:** Historical, engineering, product, operations and continuity audit  
**Project:** BPV / BetPawa Virtual Predictor  
**Repository:** https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor  
**Live website:** https://bpvirtual.cc.cd/  
**Administrator website:** https://bpvirtual.cc.cd/admin  
**Primary handover:** [../../HANDOVER.md](../../HANDOVER.md)  
**Commit-by-commit history:** [../../history/COMMITS.md](../../history/COMMITS.md)  
**Every recorded pull request:** [../../history/PULL_REQUESTS.md](../../history/PULL_REQUESTS.md)
**Original source-branch commits:** [../../history/PR_SOURCE_COMMITS.md](../../history/PR_SOURCE_COMMITS.md) — 883 entries (821 unique SHAs) across all 110 PRs.

> **Reading note.** This report is an independent, dated picture of the **whole BPV project**, not merely the latest visual changes. It describes the project's purposes, origin evidence, evolution, technical and commercial architecture, implemented features, lessons from failures, known uncertainties, verified progress and next work. All 278 documented main-branch commits and all 110 then-existing PRs have their own indexed historical records. This report does not pretend to reconstruct unpublished pre-Git conversations or deleted commits. Historical intentions, test results and live observations are identified separately.

---

## 1. Executive assessment

BPV developed from a private rules-based BetPawa virtual-football pattern study into a deployed, authenticated, multi-market research and member service with manual VIP publishing, subscriber accounts, personal predictions/Combos, financial and referral features, an administrator research console and moderated community evidence. The long-term objective is not merely to produce algorithmic “tips”; it is to **trace how a selection was discovered, validated, monitored, displayed, chosen, settled and archived**, with source identity and honest limitations.

At the 1 December reporting baseline:

- The primary deployable application is **Python FastAPI + Selenium/Chromium + SQLite + simple HTML/JavaScript/CSS**, hosted in Railway behind the public BPV domain. It is not a React/Next frontend, and it should not be rewritten during an unrelated UX fix.
- The original fixed private rules and Pattern 2 variants remain part of the historical development and compatibility story; **the owner's later instruction made the current-season Pattern Test/adaptive engine the exclusive source for client Overs, Unders and BTTS**. Older goal and BTTS patterns must not quietly reappear as production fallback. The 1X2/Double Chance path is separate.
- The administrator can investigate completed seasons, compare market patterns across real history and current matchdays, observe quote/risk changes and **deliberately** publish eligible individual fixture/market selections to Premium Picks. Selecting, hunting or changing a filter must never automatically publish.
- The client dashboard is intended to be compact and personal: subscription, own graded metrics, shortcuts, current-matchday VIP **count**, actual Predictor Coins and approved/pending proof counts, with ROI calculator collapsed. Full selections belong in the VIP view, not an endless home feed.
- Recent work significantly improved mobile access, menu hiding, themed headers, archived result readability, moderation density and dropdown dismissal. These are source-and-test verified changes, but a successful Railway release alone is not pixel-level proof on every logged-in device.
- Payments are **manual verification flows**. Uploaded transfer evidence is an untrusted claim, not verified revenue, and should never activate a subscription or create referral commissions before independent approval.
- The project currently retains a considerable public GitHub history: **278 commits reachable from the default-branch snapshot**, spanning 1 October–1 December 2026, and **PRs #1–#110** covering the first public client work, rapid product evolution and the 1 December handover update. Of those PRs, **107 are merged, 2 were closed unmerged and 1 remained open** at the snapshot; see section 18 and the PR archive.
- A documented production checkpoint is **main 18275bb22f5bb7e13940ba7758976a5604a39aee**, the documentation-only PR #110 release, shown by Railway as SUCCESS. The preceding feature release was **da0b5903e522450fcce874d3c08dee282e8ab872 (PR #109)**, whose automated test suite passed **335 tests**. Both are historical checks, not guarantees about future HEAD.

**Overall progress:** The web product is functioning as an engineering platform with a broad set of implemented modules, not a blank prototype. The main future work lies in trustworthy source reliability and external verification, rigorous forward research, authentic browser-level acceptance, data recovery, and preventing UI regressions in an increasingly feature-rich system.

---

## 2. Evidence reviewed, scope and reliability

**Repository sources inspected:** the prior 53-section handover; README.md, NEW_PATTERNS/README.md, RAILWAY_DEPLOY.md, LOCAL_FALLBACK_README.md, PURCHASE_REQUEST_SETUP.md, REFERRAL_WALLET_POLICY.md, FREE_VIP_PROMOS_REFERRALS.md, ADMIN_ANALYTICS_RECOVERY.md, requirements, backend/front-end file inventory and GitHub Actions workflow.

**GitHub evidence:** REST API listing of the main commit history (three pages, 278 records), all pull requests #1–#110 (two pages), their merge states, public PR narratives and exact commit links. The two dedicated history files preserve the detailed indexes; this report selectively explains the major changes and their consequences.

**Deployment evidence:** Railway production deployment records available at report preparation showed PR #110's documentation commit 18275bb2 as SUCCESS, after the feature release da0b5903. PR #109 tests reported 335 passing unit tests; PR #110's documentation change also passed the same 335-test suite before merging. Verify live status again before making code changes.

**Limits:** The assistant did not independently authenticate as a real customer on every phone, view WhatsApp's receiver-side preview, prove all betPawa current markets were available at the reporting moment, or perform a production SQLite restore. The old handover includes proposals and intermediate state that later releases superseded. This report avoids claiming otherwise. The earliest visible main commit carries a mining-bot initialization title, so repository ancestry cannot alone establish when the *BPV research idea* originated. Original analysis can predate its present Git history.

**Source hierarchy for future investigators:** (1) Owner's latest explicit decision; (2) actual current code and permitted production settings; (3) real current provider/settlement data; (4) versioned tests and PR/commit diffs; (5) historical handover and other narrative; (6) illustrative mockups and untested proposals. Never silently substitute an older design assertion for today's implementation.

---

## 3. Product mission and intended outcomes

BPV's central hypothesis is that recurring virtual-football sequences, fixture positions, team roles and goal/outcome structures may be observed and evaluated systematically. Its product must make this research **testable and accountable**, not merely persuasive.

The project combines three distinct experiences:

1. **Administrator research workstation:** Access historical and live season catalogs, retrieve settled matchdays by league, form a pattern hypothesis, train/validate against distinct seasons and current matchdays, examine quoted current markets, observe odds and lifecycle risks, inspect next-round exact fixtures, deliberately publish or withhold a selection, then grade and learn from results.
2. **Member service:** Log in, view actual subscription entitlement, browse eligible selections, use match-specific categories, save a personal Combo, track graded outcomes and reported betting journal, manage referrals/wallet, and submit authentic Win Proof for review.
3. **Operations and public presence:** Present an independent brand, suitable age/responsibility warnings, truthful preview and public approved gallery; manage verification of payments, customer accounts, subscriptions, free releases, contributors, promotions, security and moderation.

**Key distinctions:** A historical hit rate is a sample statistic, not an estimated probability of the next fixture. A higher odd does not by itself imply better value. A winning screenshot is not independent payout verification. A green deployment does not validate a bookmaker source feed. A saved pick is not evidence of a real stake. These distinctions are repeated because they are central to user trust.

---

## 4. Research origins and evolution of the prediction strategy

### 4.1 Original research corpus

The NEW_PATTERNS research notebook reports a saved multi-market study covering **12 seasons and 26,928 fixtures across seven leagues** as of 19 October 2026. The original discovery season was 139214, with historical validation seasons 139216–139226 cited in the notebook; another exploratory English pairing study references 21 seasons. These exact datasets and sample sizes are **historical notebook records**, not a claim that current live seasons still have the same data coverage.

The original predictor included seven frozen Over 2.5 rules, then 37 additional multi-market strategies and eight Pattern 2 transition/sequence aliases or variants, documented in README.md and the old handover. Original categories include Over goal totals, Under goal totals, BTTS, wins/1X2, and exploratory HT and HT/FT. A mathematical alias that uses the same underlying condition must not be counted as independent support simply because its label differs.

### 4.2 Progressive replacement, not two competing public systems

The project later sought stronger, season-aware prospective evidence than the original static historical rules alone could give. Pattern Test was built as a history investigator and forward observer. The owner explicitly corrected an intermediate development choice that allowed old goal/BTTS rules to remain a client fallback. **PR #75 established Pattern Test/adaptive outputs as exclusive for client Overs, Unders and BTTS on all relevant code paths**, while retaining legacy calculations internally where genuinely needed for other research/compatibility, including 1X2.

Any new assistant must not accidentally restore Pattern 1 or Pattern 2 client market recommendations under a generic "merge all strategy families" change. That would reverse a documented product decision.

### 4.3 1X2 / Double Chance is separate

The early navigation had a WINS area. PRs #45–#48 introduced and integrated 1X2/Double Chance experimental markets, including 12 (no draw) and 1X (home or draw), with a separate research evidence interpretation. Later UI work intentionally removed 1X2 research from the general dashboard/VIP clutter and left it with its market area. The old research's historical ROI columns and negative averages were explicitly rejected as marketing on VIP screens; show relevant, current observed rates without silently presenting them as profitable forecasts.

---

## 5. Provider and the seven leagues

**Research source:** betPawa Uganda's virtual-football website, through the project's source adapter. Source route examples recorded in handover section 4 include actual/past season catalogs, virtual-round event lists, matchday and results UI endpoints. These are **observed website endpoints, not a permanent licensed public API contract**; they may change.

**Seven supported leagues:** English, Spanish, Italian, German, French, Dutch and Portuguese. Historical list/display order should follow the real source where appropriate. League IDs, round IDs, published fixture identities and settlement states must be resolved from the provider, not guessed from match abbreviations.

**Technical retrieval:** The FastAPI process may use direct JSON requests where supported and a persistent Selenium/Chromium browser context for same-origin source requests. Cached completed rounds and short-lived upcoming-round data reduce unnecessary retrieval and avoid treating settled rounds as unconfirmed indefinitely.

**Critical time interpretation:** BPV's user-facing time is Africa/Kampala (EAT, UTC+3). Source timestamps, provider-finality buffering and genuine matchday open/close times are distinct. A status bar must say VERIFIED or LIVE only when the underlying source window justifies it. "Model estimated" times are not source-verified. Historical favourable time buckets may confirm analysis but must not clutter completed result cards.

**Source reliability risk:** An otherwise healthy HTTP server can have no prepared current-round prediction when a season rolls over or a provider fetch fails. A previously observed /api/recommended-picks 503 is evidence of an unavailable prepared round, not permission to fabricate fallback predictions.

---

## 6. Historical Pattern Test methodology

Pattern Test asks specific questions about completed source matchdays and future fixture relationships. One important research family identifies the non-draw fixture with the highest goals in a completed matchday, resolves ties, compares winner/loser/team role or fixture position, and tests whether selected markets recur in the following matchday.

The desired investigation is **not** a one-line assertion such as "11/13 seasons always wins." That figure was only a user-supplied formatting example; the system must report actual evaluated denominators and season coverage. A sound analysis separates:

- Discovery on an initial set of seasons.
- Validation on untouched past seasons, **season by season**.
- Current season checks on multiple **distinct completed matchdays** rather than counting duplicated predictions as independent observations.
- Exact next-round fixture identity and eligible bookmaker-quoted market selections before the close.
- Forward observation after outcomes settle, so candidate pattern shifts are not retroactively selected as "correct" merely because the result is known.

PRs #49–#56 created the admin Rotation Lab and increasingly capable historical season hunt: real history retrieval, current-season minimum sample gate, compact evidence cards, actual current-round alternative market/odds comparison, weak pattern filtering, manual batch publishing, and combined multi-league research. A later 50,000-fixture cap failure was corrected with bounded, filtered trusted internal history processing while retaining the user-input safety guard.

**Pattern lifecycle:** Subsequent modules cover odds anomalies, market-specific warning levels, sudden selection-count changes, degraded performance, alternate market candidates, recovery and prospective verification. "High Alert" is not an automatic bet recommendation; it is a research warning. The owner requested large *upward* quoted-price changes to receive high-alert treatment according to observed season/market history, not an arbitrary universal price cap. Present candidates honestly and maintain reviewed selection controls.

---

## 7. Market engine, source integrity and selection grading

Relevant backend modules include private_rules.py, rules_engine.py, predictor.py, adaptive_market_engine.py, pattern_season_hunt.py, prepared_markets.py, current_seasons.py, pattern_live_quotes.py, pattern_odds_monitor.py, pattern_risk_lifecycle.py, recommendation_quality.py, premium_picks.py and picks.py.

**Preparation:** A shared round snapshot is created from actual current/upcoming market and fixture data; only qualifying selections should reach client markets. Background preparation avoids separate independent provider fetches per user. Exact round identity, prepared_at and provider-verified source timestamps matter.

**Current-season percentage:** Show observed completed win/graded sample records for each exact league/fixture-category-market as available. Do not conflate season-level descriptive frequency with a calibrated betting probability or copy historical pooled rates into a "current" column.

**Grading:** A personal or Premium selection should move from PENDING only after source-final outcomes are available. Scores and WON/LOST/VOID status must correspond to the actual selected market. Cross-market outcomes for the same fixture are independent and should not overwrite one another. Preserve personal save time and batch context.

**Ranking and confluence:** Historical support, number of tests, independent rules, time windows and market/league samples can inform ranking only where legitimately defined. Merely summing related aliases or averaging overlapping rates produces false confidence.

**Market choices:** Current design exposes available markets as separate selections under a fixture. In collapsed VIP rows, show only category labels, not all market descriptions. Risk and quotation details are still accessible on expansion.

---

## 8. Client membership and dashboard features

### Identity and account

Clients can use supervised invitations or public signup as currently configured; activation/personal login links are secure and revocable, with password setup/recovery and age attestation. Subscription entitlement remains server-side. Profile & Security is an account destination; password/security forms should never clutter the dashboard.

The owner's clearest modern design request is an **account dashboard**, not a page that concatenates all research. It should answer: Am I subscribed? How much time is left? What personal outcomes are graded? How many VIP picks are available for the current matchday? Where are My Picks, markets, Wallet, Win Proof, and Account?

### Personal history, My Picks and Combo

Members can track selected predictions, per-market results and their own My Combo. The Picks Hub provides fuller history and journal functions. Net P/L displayed from recorded bet-journal entries is **user-reported performance**, distinct from independently verified payments or the ROI calculator's illustrative stake/odds arithmetic. Zero, unavailable and pending states must remain accurate. Empty states should be constructive, not force false metrics.

### Compact home after PR #100

The consolidated home has welcome/plan/expiry, four personal KPIs, quick access, VIP current-day **number** card, Predictor Coins, proof counts and a collapsed ROI calculator. Do not list live fixtures or market-by-market predictions on the home; the VIP section owns those details.

The root cause of a visible deployment failure after PR #99 was missing FastAPI routes to actually serve the new dashboard JavaScript. **PR #100 added those routes and explicit HTTP regression tests.** This incident is a standing reminder to test client-delivered assets, not merely JavaScript syntax and server availability.

### Completed results

The owner specifically requested "bet, result outcome (goals and whether win or lost)" and rejected long time-unconfirmed explanations. PR #101 renders compact completed results, initially six with disclosure for older rows. A completed result view should not reopen a verbose research report.

---

## 9. VIP Market Watch, current selections and publication

There are **two distinct product concepts**:

1. **Research / live qualifying selections:** Current round's qualified fixture markets with real available odds, descriptive current-season hit rates, appropriate monitoring, source timestamps, and add-to-Combo interactions.
2. **Premium/Premium Picks publishing:** Entries deliberately selected, reviewed and published by an administrator, graded after settlement and retained as latest published or past results.

These must not be silently merged into an unverified "the algorithm guarantees these bets" promise.

**Design 02 — Emerald Accent:** The owner selected a supplied market-watch header design as the visual direction. PR #102 added a lively theme-aware banner: matchday, season, EAT date and window, fixture count, refresh status and actual last update, with honest live/upcoming/unverified states. This does not justify marking every card "LIVE" when source data is old.

**Fixture-first browsing:** PRs #103 and #105 require compact collapsed fixture rows with only actual market family labels, e.g. BTTS, OVERS, UNDERS. Tapping the fixture opens BTTS YES/NO, Over 2.5, Under 3.5 and whichever actual options are present, each accompanied by real **current-season** hit rate, recorded odds and independent +Combo control. Keep risk disclosures available without blanketing the table with alerts.

**Latest vs past:** A published latest matchday is separate from past Premium results; past results now have summary statistics. A round closed long ago must not be labeled newly live because no more recent publication exists. Disabling/unpublishing entries follows existing admin checks; do not clear the archive.

---

## 10. Administrator workstation and operational queues

The administrator console is not only a dashboard; it is the control plane for the platform. Main functions include:

- Client accounts, invitation and activation links, password and subscription lifecycle.
- Subscription requests and independently verified manual payment evidence.
- Admin-selected Free Access windows and markets, VIP plans, promotions and referral wallets.
- Private Strategies reference, Pattern Test/Rotation Lab, odds refresh and candidate publishing to Premium Picks.
- Pattern Partner / contributor submissions and reward approvals.
- Win Proof approval, rejection, source attribution, consent and archive.
- Website analytics, membership activity, payment-claim metrics and administrator security.

**Admin dashboard design:** PRs #99/#100 introduced compact operational KPI cards and pending queue counts rather than listing all records. Analytics moved into expandable details. Important queued actions remain accessible via shortcuts. A "0 pending" badge is genuinely counted data, not a statement that a payment was verified.

**Admin navigation:** Recent iteration followed real mobile/desktop screenshots. Desktop uses visible Dashboard, Client view and grouped management tabs. The Client view action is a **top-level button** beside Dashboard; Sign out is located at the bottom footer. On mobile, the top row is Dashboard | Client view | Sections. Expanded section choices should take space in page layout rather than covering research forms.

**On scroll:** Mobile bar hides on downward scrolling and returns on upward scrolling/near top; desktop navigation continues to provide easy access. Menus collapse when pointer leaves with a short grace period, without forcing users to scroll back to the beginning.

---

## 11. Appearance, interactive behavior and UX discipline

The project supports multiple established theme palettes, from Stadium Neon to light/dark and nature/ocean/violet variants. The user's long-standing requirement is **identical feature availability, information hierarchy and interactions across themes**, with colors controlled by the existing theme tokens. Never implement an essential feature only for a particular theme or hardcode emerald into light mode.

Sitewide interaction work includes hover/click feedback, accessible focus states, true loading spinners tied to real requests, responsive mobile layouts, and reduced-motion accommodations. Later work added the theme-aware animated border accents for four performance cards, lively section headers, and the Design 02 market-watch treatment.

**Dropdowns:** In PR #109, the Pattern Test multi-league selector, global appearance picker and floating client account menu close ~360–380ms after the pointer leaves (with cancellation on reentry). The desktop admin navbar has a shorter grace (~160ms). Native browser selects remain native. Expanded market research, journal history, Win Proof forms and informational analytics disclosures must **not** auto-close just because they contain a details element.

**Anti-congestion rule:** Don't fix clutter by only changing colors or adding more small text. Preserve the hierarchy: a short summary first, meaningful counts, one-click navigation, precise market details on request, quiet empty states and no duplicate information.

---

## 12. Accounts, VIP subscriptions and Free Access

User flows include public and invitation onboarding (subject to configured gates), administrator-controlled account activation, password policy, age attestation, account-scoped access, and premium entitlements. Available plan periods documented in policy include Daily, Weekly, Monthly, Annual and Lifetime, plus admin custom duration.

Historical base-price examples from project policy are **UGX 5,000 daily; 20,000 weekly; 60,000 monthly; 500,000 annually; 1,000,000 lifetime**. These are not a live checkout quote: promotions and locked prices can change the actual amount. The source of truth for a specific request is the backend quote and the payment record.

Free Access releases are manually configured; they do not imply an eternally open free trial. Release windows, enabled markets, leagues and durations have evolved; review backend/free_access.py and current admin settings. Never silently grant all VIP markets to every Free account to make a page "work".

The responsible-use and minimum age notice require **25+ attestation** under the existing product decisions. Respect legality and source branding; BPV is independent from BetPawa and does not operate the provider's sportsbook.

---

## 13. Payments, referrals, Predictor Coins and contributor rewards

### Manual verification

The /purchase flow supports customer claims with transaction references or valid evidence attachments; an administrator checks real incoming funds and approves or rejects. Attachment upload is not payment verification. Confirm the currently active price, payment recipient and platform configuration in protected operational settings rather than copying old recipient details from dated documents.

The project once opened a PR proposing automated Flutterwave payment verification (**PR #2**), but that PR remained **OPEN/UNMERGED** in the full 1 December PR inventory. Its source is not an authorized production feature, and must not be merged or activated casually. Current public documentation emphasizes manual review.

### Referral wallet

The documented referral commission policy is **20%** of independently approved paid VIP amounts during the referred customer's first 30 elapsed days from first qualifying payment, then **15%** thereafter. Compute from the locked actual discounted amount, not catalogue price. Wallet spends are not fresh external revenue. Ledger entries, reserves, confirmed withdrawals and reversals must be auditable and transaction-safe.

Prior policy notes include a **UGX 1,000 minimum** for manually authorized withdrawals; a displayed available balance must come from real ledger data. Public signup attribution, referral click activity, paying VIP conversions and payout states are distinct measures.

### Predictor Coins / contributors

Predictor Coins and capped, audited contributor rewards were implemented after the referral/payment system, not as unlimited invented loyalty points. Display an authenticated member's actual balance or a clear unavailable state. Pattern Partner submissions and reward approvals require the appropriate review; granting access or points to a client without a ledger event is an integrity issue.

### Revenue and analytics interpretation

Admin analytics tracks authenticated active clients (within defined windows), signups, VIP memberships, referral funnel, gross externally approved sales, and wallet redemptions separately. "Online now" uses recent authenticated presence, not page visits or TCP connections. Net profit cannot be equated with gross approved revenue, and historical research win percentages cannot substitute for real accounting.

---

## 14. Win Proof, community showcase and image permissions

The Win Proof feature permits members to submit authentic screenshot evidence and admins to approve/reject it, with consent and privacy checks. Public approved images support a moving homepage gallery; genuine member contributions may be highlighted separately in small numbers. **An owner-provided screenshot is not automatically another community member's win.** Never publish fictional/generated screenshots as real betting evidence, invent contributors, or claim the image independently proves payout.

The owner explicitly approved the existing public image gallery and repeatedly requested that the homepage **pictures remain** when removing an unwanted label. Later UI changes moved the account's personal screenshot area to **counts** (approved, pending, total) because displaying a 100-image owner's archive there overloaded the client dashboard. This is separate from the public showcase.

**Admin moderation:** PR #92 introduced pending-first compact pagination with 12 thumbnails per page, status archives (approved/rejected), count badges, full screenshot inspection on demand and retained ZIP import. Nothing is automatically deleted by pagination. Public approved image endpoints intentionally serve gallery pictures; pending/private evidence requires owner/admin authorization and disabled-account safeguards. Broad statements such as "all /api URLs must be secret" are wrong; access depends on endpoint purpose.

---

## 15. Public homepage, branding and link previews

The public homepage is designed to explain BPV, help users join/sign in, tour market categories and display actual approved Win Proof. An earlier assistant mistakenly removed the interactive workspace while the owner wanted only the "Interactive demo · illustrative" badge removed. PR #95 removed the workspace, and **PR #96 restored it**. This reversal is important: preserve actual content, remove only what the owner requested.

The share-preview initiative added a **1200×630 BPV-branded JPEG** generated by backend/og_preview.py, served through /social-preview.jpg with GET and HEAD; frontend/index.html includes absolute Open Graph and Twitter large-image metadata. Later corrections added HEAD / response and baseline JPEG compatibility, with the Open Graph tags before scripts.

**Critical unresolved status at this report:** The owner reported WhatsApp still displaying a text-only link card after the first fix. The code and CI prove a valid image endpoint and page tags are present; they do **not** prove the WhatsApp app successfully renders the image, nor that Cloudflare preview crawlers were not blocked/cached. Reproduce the externally visible case, inspect HEAD/GET and content-type/image dimensions, check origin and Cloudflare controls without broadly weakening security, and seek actual receiving-device confirmation before marking the issue resolved.

---

## 16. Architecture, module map and request flow

### Technology

- **Backend application:** Python FastAPI / Uvicorn (backend/main.py).
- **Source collection:** requests plus Selenium/Chromium browser adapter where needed (backend/providers/betpawa.py).
- **Core state:** SQLite with persistent Railway volume; single process/replica architecture is important for write safety and file locks.
- **Frontend:** actual HTML templates/pages with inline JS, shared bpv-themes.js and bpv-themes.css, dashboard scripts and timing/status components.
- **Tests:** Python unittest + FastAPI test client, GitHub Actions on Python 3.13 and compileall; requirements-dev.txt adds httpx.
- **Deployment:** GitHub main to Railway Docker/container; Cloudflare-managed public domain; separate locally launchable Windows fallback for contingency (not a synced replica).

### Core request/data path

1. Source adapter obtains current season IDs, exact matchdays, fixtures, prices and settled results.
2. Database/cache persists source-verified data and tracks freshness.
3. Research and adaptive engines evaluate rules on historical and current samples; preparer identifies qualified next-round candidate selections.
4. Protected FastAPI routes expose only authorized, sanitized client/admin results; strategy definitions remain server-side.
5. Client selects personal Combo; admin may deliberately publish approved Premium picks.
6. Source finality/settlement updates graded results; clients see truthful outcome history and personal metrics.
7. Account, payment, wallet, proofs and moderation workflows persist independently and must survive deploys.

### Where to edit

| Concern | Main files/modules |
|---|---|
| Public/API routing, access to assets | backend/main.py |
| Source and seasons | backend/providers/betpawa.py, current_seasons.py |
| Historical/legacy rules | backend/private_rules.py, rules_engine.py, predictor.py |
| Adaptive current pattern work | backend/adaptive_market_engine.py, pattern_season_hunt.py, pattern_rotation.py, prepared_markets.py |
| Odds anomalies, lifecycle, timing | pattern_live_quotes.py, pattern_odds_monitor.py, pattern_risk_lifecycle.py, time_windows.py |
| Premium publication / results | premium_picks.py, picks.py |
| Users and subscriptions | access.py, access_links.py, free_access.py, purchase_requests.py |
| Promos, wallets, contributors | growth.py, referral_wallet.py, contributor_rewards.py, pattern_partners.py |
| Win Proof | win_proofs.py |
| Admin analytics | admin_analytics.py |
| Social JPEG | og_preview.py |
| Public and account pages | frontend/index.html, client.html, admin.html, market.html, picks.html, purchase.html |
| Dashboard and navigation | frontend/bpv-home-dashboard.js, bpv-stadium-dashboard.js, bpv-admin-home.js |
| Shared appearance | frontend/bpv-themes.js, bpv-themes.css |
| Source status and EAT | frontend/bpv-live-status.js, bpv-round-times.js |

The actual repository and route declarations should be read again: this mapping is an orientation guide, not an assertion that no additional file exists.

---

## 17. Deployment, CI, backup and operational safeguards

**Routine development pipeline:** start a fresh topic branch from main; reproduce the issue; make the smallest correct change; add/adjust a regression; run compileall and unittest discovery; open a PR; merge only with passing tests; confirm that the **merged SHA** is the one Railway reports as SUCCESS; check HTTP health and actual client-visible behavior; update documentation.

The CI workflow at .github/workflows/tests.yml installs dev requirements, compiles the backend and runs Python unittest discover -s tests -v. At this report's feature checkpoint **335 tests passed** in PR #109. PR #110, a documentation-only release, also passed the same count before merging. Test count changes as the suite evolves; it is not a permanent KPI.

**Production persistence:** SQLite stores real customer accounts, password hashes, subscription expiry, pending/past payment evidence, referral attribution and commission liabilities, free releases, personal pick history, Premium selections, approved/rejected proofs, provider caches and administrative records. Volume snapshots, WAL-safe backups and a demonstrated restore process matter more than routine UI work. **Never overwrite live SQLite with an empty local database or move to a different hosting database without migration approval.**

**Local Windows fallback:** The repository includes scripts and a local-fallback README/branch for running a separate local app. It is not an automatic replica of the public Railway service; local balances and users are independent. The current sync/restore state remains to be verified.

**Operational costs:** The owner prefers automated connected-tool workflows over manually visiting Railway. Avoid gratuitous deployments, repeated provider retrieval, unbounded analytics or extensive external systems when not needed. Backups and data safety override convenience.

**Deployment history checkpoint:** Railway previously reported main 18275bb2 as SUCCESS on 1 December 2026. The feature commit da0b5903 was the last PR with dropdown behavior, followed by docs-only PR #110. The current documentation restructuring adds later commits, so new readers must inspect actual Railway and GitHub state again.

---

## 18. Chronology of the project and major feature milestones

This section groups the evolution. **For every recorded commit and every PR body and exact changed-file diff**, see the two linked history archives; these milestone groups are not replacements for those records.

| Period / PRs | Major engineering and product change |
|---|---|
| Early repository through PR #1 | Original rules/data experiments and the first client-ready landing, login, dashboard, private history and separated client/admin interface |
| #2–#9, early Nov | Proposal for automatic payment gateway (PR #2 remained open/unmerged); central Picks Hub, supervised invitations, one-time activation links, explicit expiries, purchase claims and secure admin approval |
| #10–#23, Nov 10–12 | Public signup/free VIP concepts, admin-controlled releases, promotions and referrals, manual purchase, Railway safeguards, referral wallet, age and responsible-use footer, Pattern Partners and Predictor Coins |
| #24–#33, Nov 13–16 | Organized private NEW_PATTERNS notebook, Premium Picks, proof gallery, referral funnel, English paired-fixture research, manual publisher and more flexible Free Access durations |
| #34–#43, Nov 17 | Multiple shared palettes, Stadium Neon and glass panels, corrected persistent navigation and sourced EAT time-window presentation |
| #44–#48, Nov 20–21 | Current virtual-season verification, experimental Double Chance 12/1X, 1X2 navigation and admin Free Access support |
| #49–#56, Nov 29 | Pattern Rotation Lab, historical season hunt, 3+ distinct current matchday gate, realistic odds/market filtering, multi-league research and manual Pattern Test → Premium publishing |
| #57–#68, Nov 29–30 | Latest/Past Premium result separation, theme parity fixes, sitewide feedback and dialogs, typography, homepage tour, dashboard/member navigation and account menu |
| #69–#82, Nov 30 | Season-scoped unusual odds monitoring, prepared rounds, Windows fallback, Pattern Test current adaptive engine replacing legacy goal markets, truthful current rates, source-verified status/EAT and risk lifecycle |
| #83–#92, Nov 30 | Better source-provenance Win Proof and community highlights, animated KPI borders, site ownership challenge/retraction, security headers, compact odds alerts and paginated admin moderation |
| #93–#101, Nov 30 | Past-results summaries, homepage label-vs-workspace correction, cache protections, compact member home with VIP count, correct JS routes, dense market-history simplification |
| #102–#109, Nov 30–Dec 1 | Design 02 lively headers, mobile/admin navigation and sign-out placement, fixture-first VIP market families/current win rates, social image metadata, crawler compatibility, auto-hide nav and sitewide dropdown auto-dismiss |
| #110, Dec 1 | Consolidated historical Claude/ChatGPT handover and new AI starter guide, without changing production prediction logic |
| Documentation restructuring after #110 | Establish a permanent docs/ directory, dated full project report, AI-neutral HANDOVER.md, exhaustive main commit and PR historical indexes and preserved compatibility links (this very project-management request) |

**Closed or undelivered PRs matter:** PR #2 (automatic payments) was still open and unmerged; PR #85 (outdated Win Proof owner attribution) was closed and superseded; PR #104 (VIP expansion branch) was closed and replaced by successful PR #105. Treating every PR description as a feature that shipped would misdescribe BPV.

---

## 19. Quantitative progress indicators — what the numbers mean

| Measure at snapshot | Verified value | Interpretation / limitation |
|---|---|---|
| GitHub main-reachable commits | 278 | Exact accessible default-branch ancestry as of PR #110; not every abandoned branch-only commit |
| GitHub PRs | 110 | #1–#110 captured with titles, descriptions and states |
| Original PR branch/source commits | 883 occurrences, 821 unique SHAs | Every PR #1–#110's original commit list; captures intermediate/unmerged work absent from main |
| Merged PRs | 107 | Includes revisions and temporary changes, some later reversed |
| Closed without merge | 2 | PR #85 and PR #104; not production releases |
| Open at cutoff | 1 | PR #2 automatic payments proposal; do not interpret as deployed |
| Historic archived research corpus | 12 seasons; 26,928 fixtures | Recorded in NEW_PATTERNS October research; **not** a fresh 1 December live dataset |
| Research leagues | 7 | English, Spanish, Italian, German, French, Dutch, Portuguese |
| Historical rule inventory | 7 original Over 2.5; 37 additional; eight Pattern 2 variants | Historical rule catalog; **not** today's direct Overs/Unders/BTTS client feed |
| Latest feature PR suite | 335 passing tests | PR #109, not a live sporting win rate |
| Last main deploy checked before this docs reorganization | 18275bb2 — SUCCESS | Documentation-only PR #110; inspect exact newer SHA later |

No revenue, profit, betting ROI, subscriber count, current live VIP fixtures or win percentage is asserted in this report: the necessary private, date-specific live values were not inspected or confirmed. A confident-sounding fabricated number would harm this project's integrity.

---

## 20. Authentication, privacy and security posture

Protected access includes admin roles, authenticated member data, subscription permission checks, same-origin writes and private/no-store response headers on sensitive endpoints. Database transactions protect financial ledger and publishing consistency. Public and private files require distinct policies: a live public JPEG preview and approved gallery images are intentionally fetchable without login, whereas pending proof files, user payment evidence and member data are private.

Recent security work added suitable anti-framing, MIME-sniffing and tested CSP measures, PDF-proof validation and cross-origin write protections. A historic architectural concern is whether a direct Railway origin permits clients to bypass Cloudflare filtering. That must be investigated from current DNS, Railway service domains and firewall controls before suggesting lockout-prone changes.

**Secrets:** This repository is public. Do not place live credentials, admin passwords, session cookies, API keys, bank/payment records, user names/phone numbers or unredacted uploaded evidence into handover files or commit messages. New assistants need their own authorized connectors; a Markdown file does not transfer account access. Protect strategy secrets on the backend even when the owner asks for attractive analytics cards.

---

## 21. Known issues, blockers and verification gaps

| Priority | Issue | Why it matters | Evidence needed / safe action |
|---|---|---|---|
| P0 | Live SQLite backup/restore not independently confirmed | Data loss could affect real users, balances and payment records | Verify volume and recoverable snapshot, perform safe restore drill without touching live database |
| P0 | Payment verification / referral liability integrity | Incorrect approval can grant access and commissions without actual funds | Confirm real admin flow, transaction boundaries, audit trails and flags before any financial edit |
| P1 | Prepared-matchday data sometimes unavailable | VIP count, qualifying picks and odds can show 503/unavailable | Compare provider season catalog, scheduled source window, prepared-round cache, logs and exact API response |
| P1 | WhatsApp image preview remains unconfirmed | Actual user complaint persisted after metadata changes | Real crawler/access diagnostics and receiving-device preview test; inspect caching/challenge behavior |
| P1 | Authenticated UI visual regression risk | Green CI can coexist with missing JS routes or unreadable phone layout | Test real accounts on phone+desktop across themes; verify scripts over HTTP and account permissions |
| P1 | Prospective validation and source market mapping | Strong historical sample may fail current season or missing bookmaker quote | Ensure real current-season windows, exact markets, independently settled records and season holdouts |
| P2 | Direct origin/Cloudflare protection review | Potential bypass of application edge controls | Inspect current DNS/headers/firewall carefully; do not blindly block production traffic |
| P2 | Windows fallback synchronization/restore expectations | Users may assume separate local and public databases mirror each other | Confirm separate-state behavior and explicit backup/migration strategy |
| P2 | More polished user controls without screen congestion | Excessive explanatory blocks obscure actions | Prefer summary/expand, current-season rates and owner-approved compact layouts |
| P3 | Continuous documentation and regression hygiene | Old handover had stopped before recent releases | Update HANDOVER, report, both history indexes and START_HERE on meaningful milestones |

**Important operational distinction:** This table is a list of observed gaps or work requiring confirmation. It is not a declaration that every item is currently broken or that a particular fix is safe without reproduction.

---

## 22. Lessons learned from real incidents and reversals

1. **Missing served assets (PRs #99–#100):** Adding JavaScript to the repository and HTML tags isn't sufficient. Test HTTP route, content type, cache policy, authenticated initialization and the actual dashboard. Green deployment with no UI change is possible.
2. **Misread removal instruction (PRs #95–#96):** The owner asked to remove a demo **word**, not the functioning homepage market illustrations. The reversal was necessary. Scope destructive UX changes to the exact target.
3. **Reintroduced old patterns (PRs #73–#75):** A cautious fallback contradicted the explicit owner decision that Pattern Test superseded old Overs/Unders/BTTS patterns. Honor latest documented strategic decisions, not an assistant's convenience.
4. **Admin form overlay (PRs #102–#108):** A sticky multi-row navigation and floating dropdown hid the research form on mobile. Compact single-row nav, in-flow menus and scroll-direction hiding solved the obstruction.
5. **Persistent popovers (PRs #107–#109):** Settings menu should disappear after pointer exits, but deliberate disclosures should remain open. Solve with scoped event listeners and input-device awareness.
6. **Competing claim types:** Preview image metadata can pass tests even though WhatsApp still fails to show an image. Use actual end-client observation to complete an external integration claim.
7. **Financial claims:** Historical win percentage does not equal profitable ROI. Bet journal P/L, verified subscription revenue, illustrative calculator output and predictive statistics are separate sources with separate trust levels.
8. **Media provenance:** Screenshots may be authentic owner submissions, community member submissions, edited fiction or unverified claims. Keep consent, source attribution and moderation; never invent approval or independent winning testimony.
9. **Service and source are different systems:** Railway SUCCESS and /api/status 200 prove infrastructure starts, not that today's betPawa matchday, quote and settlement feed is usable.
10. **Documentation drift is itself a bug:** A 53-section historical handover can be large and still omit the latest 17 PRs. This 1 December documentation-system change gives future assistants both the complete narrative and exact Git histories.

---

## 23. Recommended near-term development sequence

**First: secure continuity.** Verify latest main, production SHA, repository branch changes, server health, scheduled backup and exact storage path. Build a safe read-only production inventory. Don't perform payment or database migrations without a restore plan.

**Second: assess the visible client experience.** Use owner screenshots and preferably authenticated browser checks to confirm dashboard size, VIP matchday count, market-family expansion, Personal Picks, simple results, admin navigation and Win Proof counts. Confirm on phone widths, desktop and every theme. Fix regressions with targeted tests rather than reskinning the entire app.

**Third: verify current source data.** Measure actual next-round retrieval and prepared snapshot readiness, reconcile EAT windows, identify root cause of any current 503, confirm market availability, recorded odds and independently settled outcomes.

**Fourth: close the WhatsApp sharing issue.** Validate the actual public HTML and JPEG response through external fetch paths and WhatsApp-compatible preview testing. Avoid promising a visible preview solely because HTML tags exist.

**Fifth: deepen forward testing.** Audit samples by distinct current-season matchdays, per-league/per-market support and holdout seasons; maintain separate proposed shifts and tested alternatives; publish only deliberately selected Premium entries.

**Sixth: durable documentation.** For each merged production PR, update a brief current-state summary, add a factual dated handover appendix, regenerate history indexes, and write a new report when a significant milestone, deployment investigation or AI handoff occurs. Preserve all earlier decisions.

---

## 24. Release and acceptance checklist for future AI/developer work

A future worker should be able to answer these questions with **actual evidence**, not guesses:

- Which exact current main commit and Railway deployment are live? Did CI pass for the same change, and were any tests skipped?
- Which real user report initiated the change? Was the root cause found in source code, API data, CSS or external browser behavior?
- What changed: files, routes, assets, DB migrations, permissions, flags and interaction behavior? Were similar existing features preserved?
- Do the original private strategy definitions remain on the backend? Is the market output still source-verified and correctly permissioned?
- Did member and admin flows continue to work, including free access, VIP upgrade, histories, personal Combo and payouts?
- Do phone and desktop layouts work with each existing theme? Does keyboard focus work? Do touch controls avoid desktop hover-only assumptions?
- Are external link/image previews verified by a receiving app, or only by tests? Are data gaps honestly displayed?
- Is the documentation updated, including the complete handover, report/history links and PR/commit references?
- If any acceptance check is not possible, is the remaining uncertainty clearly stated instead of being reported as complete?

---

## 25. Dated documentation milestone: this report and the permanent archive

The owner asked on **1 December 2026** for a permanent, AI-agnostic documentation system that another ChatGPT, Claude or any developer can import to understand **the whole BPV journey**, including every recoverable commit, every reported change, reversals, the latest state and how to carry forward development. A short release digest or a handover named only for Claude was explicitly insufficient.

**Work produced in this documentation change:**

- **docs/HANDOVER.md:** The complete prior 53-section handover retained, renamed generically and expanded with a section describing this documentation migration.
- **docs/reports/2026-12-01/report.md:** **This** independent full progress report, grounded in recovered repository sources and operational evidence.
- **docs/history/COMMITS.md:** 278 main-reachable commits, dates, SHAs, message subjects/full recorded notes and exact GitHub code-diff links.
- **docs/history/PULL_REQUESTS.md:** All PRs #1–#110 with original descriptions, merged/closed/open status, timestamps and source-level change links.
- **docs/history/PR_SOURCE_COMMITS.md:** Original per-PR source commit histories from all 110 pull requests (883 entries, 821 distinct SHA values); includes source commits from open PR #2 and superseded #85/#104 without representing them as shipped.
- **docs/README.md** and **docs/report.md:** Discoverable documentation index and latest dated report pointer.
- **docs/START_HERE.md:** Reusable, vendor-neutral prompt and takeover procedure for a new AI/chat.
- Original root documentation links remain as compatibility entrypoints; later reports are stored under docs/reports/YYYY-MM-DD/report.md.

**Implementation source:** [PR #111 — permanent BPV documentation library and complete history](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/111) contains this documentation migration itself. The report records the owner's request and project-management decision; check that PR's final merged SHA and CI for its actual outcome. No code or production-data migration is intended.

**Cutoff rule:** The two history indexes describe the verified repository up to main **18275bb2** (PR #110). A new documentation branch necessarily produces additional Git commits after the list was generated; the live GitHub PR for this migration is the authoritative record of those edits and will be linked from the canonical HANDOVER and/or index once its number is allocated. The next documentation refresh must include the resulting new main commit. No assistant can truthfully record its own final future merge SHA before GitHub creates it.

**No runtime features were changed to produce this report.** Reorganizing documentation is not a betting-system release; any Railway redeploy caused by GitHub main updates is a deployment side-effect, not a claim that strategy, account or user balances changed.

---

## 26. Further reading and historical references

**Core documents:** [HANDOVER](../../HANDOVER.md), [START_HERE](../../START_HERE.md), [docs index](../../README.md), [commit archive](../../history/COMMITS.md), [PR archive](../../history/PULL_REQUESTS.md).

**Operational and research references (repository root):**
- [Project README](../../../README.md) — historical release/version narrative.
- [NEW_PATTERNS notebook](../../../NEW_PATTERNS/README.md) — original market-specific research and its provenance.
- [Railway deployment checklist](../../../RAILWAY_DEPLOY.md) — persistent volume, Python/Chromium and manual production readiness.
- [Local fallback](../../../LOCAL_FALLBACK_README.md) — independent Windows contingency application.
- [Manual purchase requests](../../../PURCHASE_REQUEST_SETUP.md) — transaction evidence and admin approval (verify latest configuration before following old exact instructions).
- [Referral wallet policy](../../../REFERRAL_WALLET_POLICY.md) — financial ledger, commission rules and controls.
- [Free/VIP/promotions](../../../FREE_VIP_PROMOS_REFERRALS.md) — historical access and plan policy.
- [Admin analytics definitions](../../../ADMIN_ANALYTICS_RECOVERY.md) — counts and private recovery.
- [GitHub CI workflow](../../../.github/workflows/tests.yml).

**Final statement:** This document can orient a new developer or AI without needing the old chat transcript to reconstruct BPV's major goals, architecture and documented decisions. The longer handover and complete linked Git history preserve the chronology and exact source changes. Future work still requires reading the actual repository, connecting authorized tools and verifying current production behavior.