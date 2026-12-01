# Getting started with BPV

**Project:** BetPawa Virtual Predictor (BPV)  
**Repository:** https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor  
**Production:** https://bpvirtual.cc.cd/  
**Admin:** https://bpvirtual.cc.cd/admin  
**Prepared:** 1 December 2026 (Africa/Kampala, UTC+3)  
**Primary, comprehensive source:** [HANDOVER.md](HANDOVER.md) (54 chronological sections). **Dated independent report:** [reports/2026-12-01/report.md](reports/2026-12-01/report.md). **Full Git history:** [history/COMMITS.md](history/COMMITS.md) (278 main commits), [history/PULL_REQUESTS.md](history/PULL_REQUESTS.md) (110 PRs), and [history/PR_SOURCE_COMMITS.md](history/PR_SOURCE_COMMITS.md) (883 original PR source commits, 821 unique).  


## Project background

Do **not** attempt to reconstruct the project from screenshots or start a new app. Read HANDOVER.md, the dated report and the exact Git history indexes. It follows the original BetPawa rule-based predictor, its seven virtual football leagues, authenticated selection tracking, multiple market engines, Pattern Test / season history, manually published Premium Picks, user Combo and journal, timing/odds anomaly research, subscriptions/payment approval, referrals and the Predictor Coins wallet, Win Proof, admin moderation, responsive client/admin dashboards, multi-theme UI, reliability/security, deployment, and the latest UI fixes.

**Historical origin:** The original rule-based strategy and its private source patterns were developed before the present client-facing website and are discussed in README.md, NEW_PATTERNS/README.md, backend/private_rules.py and handover sections 0–8. Private pattern trigger formulas and rule identities must remain server-side. Past experiments and historical win rates are not evidence of guaranteed real-money profit.

**Release checkpoint.** Feature PR #109 merged as `da0b5903` with 335 passing tests. Railway reported success for documentation PR #110 at `18275bb2`. GitHub subsequently merged documentation PRs #111 and #112. Check the current GitHub head and active Railway deployment before relying on these checkpoints.

## Repository and deployment checks

1. Ask the owner to **connect the GitHub and Railway plugins** in the new ChatGPT conversation if they are not already connected. The repository is public, but repo writes and deployment verification require the correct accounts. A Markdown attachment cannot transfer old plugin permissions, sessions, cookies, passwords, or access to the owner's local Windows machine.
2. Read all of HANDOVER.md. Start with sections 46–54 for the current UI/architecture, then read sections 0–45 for the full historical sequence, then review all three Git history indexes for every recorded default-branch commit, original PR source commit and pull request and earlier decisions. Follow references to README.md, RAILWAY_DEPLOY.md, NEW_PATTERNS/README.md, FREE_VIP_PROMOS_REFERRALS.md, REFERRAL_WALLET_POLICY.md, PURCHASE_REQUEST_SETUP.md and other focused documents only as relevant.
3. Confirm repo default branch main, latest commit, PRs, any pending feature branches, GitHub Actions checks, Railway service and exact active deployment SHA. Read current code before modifying it. Check /api/status but do not interpret server health as proof every feed or authenticated screen is working.
4. Confirm data path and backup before migrations. BPV runs Python FastAPI + SQLite on a persistent Railway volume, with a Selenium/Chromium BetPawa source adapter; frontend is largely HTML/JavaScript/CSS with theme variables. Do not substitute React/Next/Neon or invent a backend rewrite.
5. Identify the latest user-requested task or documented outstanding problem, implement on a fresh branch, add regression tests, merge after passing checks, confirm the exact Railway SHA becomes SUCCESS, report test evidence and remaining unverified behavior. Provide links. Do not make the owner sign into Railway for routine work if the connected tools can perform it.
6. Add a factual, dated handover note when significant work is completed. Regenerate main and PR history indexes, preserve the project history, and create a new reports/YYYY-MM-DD/report.md when a major milestone is reached.

## Owner's settled interface decisions

- The client **home dashboard must be short**. Show account membership/expiry, own graded statistics, minimal navigation shortcuts, **count of currently available VIP predictions**, actual Predictor Coins and Win Proof counts; ROI calculator can stay collapsed. **Do not show a match-by-match VIP recommendation table on the home.**
- VIP Market Watch belongs in its own section. Collapsed fixtures show **BTTS, OVERS, UNDERS** category labels only; opening a team reveals actual selectable markets (BTTS YES/NO, Over/Under lines) and **current-season observed win rates**, recorded odds and actions. Separate 1X2 research belongs in the appropriate 1X2 market area.
- Historical result cards should be concise: fixture, **bet, actual final goals, and WON/LOST/PENDING/VOID**. Avoid verbose time-unconfirmed essays in settled-result cards.
- Profile & Security controls belong in **My Account**, never cluttering general dashboard. The owner deliberately approved the public Win Proof moving gallery; do not remove genuine published images. On the member's personal Win Proof area, use **counts** instead of huge picture grids.
- Admin desktop has Dashboard, Client view, grouped tools. Sign out at bottom. Mobile top bar is one row, **hides on downward scroll and returns on upward scroll**, and Sections menus expand without covering the work. Desktop nav menus close on pointer leave; custom settings dropdowns (Pattern Test league selector, Themes, client account) dismiss with grace delay. Don't auto-dismiss intentional informational details/accordions.
- “Design 02 — Emerald Accent” inspires the VIP banner and lively headers; all existing light/dark/forest/ocean/sunset/violet/stadium/system theme palettes retain their OWN colors and identical features. No fake data, odds, scores, rule probabilities or confirmed profitability.
- Keep age 25+ attestation and responsible-use copy, real customer access permissions, protected image endpoints and no-store headers for personal information.

## High-priority unverified or open issues

**Social sharing:** A 1200×630 public JPEG preview and Open Graph tags have been deployed and tested, as has HEAD / support, but the owner reported that **WhatsApp still did not display the picture**. Diagnose externally and visibly rather than claiming the issue solved based on metadata alone.

**Prepared-round data:** /api/recommended-picks has previously returned HTTP 503 when no verified upcoming matchday was available. Distinguish source outage/absence from UI error; don't fabricate VIP counts or odds. Investigate current source only when observed/reproduced.

**Verification limitations:** Old assistant runs included passing CI and successful Railway deployments but often lacked real authenticated visual inspection on the user's phone. The next agent should check the actual mobile/desktop UX with browser access where possible.

**Storage and backup:** Confirm attached persistent Railway SQLite volume, snapshots/restores and local Windows fallback sync state before data-impacting changes. Avoid assumptions based only on old docs.

## Lessons from earlier releases

- **PR #99:** Referenced newly created dashboard JavaScript without FastAPI routes to serve it. Production appeared unchanged despite green CI/Railway. **PR #100 fixed that by adding routes and HTTP tests.** Always request assets over HTTP in tests when changing page script delivery.
- **PR #95:** Removed the interactive homepage workspace when the owner wanted only a small “Interactive demo” label removed; **PR #96 restored it**. Avoid deleting useful functionality without explicit instruction.
- Don't treat descriptive past win rates as current probability or claim ROI without graded financial records.
- Don't assume a temporary feature branch is production; compare exact merged and deployed commit.
- Don't publish exposed provider data or strategy secrets in a handover.
- Don't mistake separate owner projects (TaskHarbor, GOLD_AI, Telegram bots) for BPV.

## Brief for a new work session

> Continue BPV from its existing repository. Read the project handover, the dated progress report, and the three Git history indexes. Verify the current GitHub commit and Railway deployment, then work from the latest requested task. Keep production data and private strategy logic protected, and report which checks you ran and what they verified.

See the [documentation index](README.md) for the handover, report, and Git indexes.
