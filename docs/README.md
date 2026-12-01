# BPV — Documentation Library

**Last reorganized:** 1 December 2026 (Africa/Kampala)  
**Project:** BetPawa Virtual Predictor (BPV) · [GitHub source](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor) · [Live site](https://bpvirtual.cc.cd/)

This is the **canonical permanent documentation folder**. Its audience is any new ChatGPT conversation, Claude, other AI, developer, maintainer, owner or reviewer. It is designed to explain **what BPV is, where it began, what has changed in source control, why decisions were made, what is deployed and how to resume safely**. Do not treat it as a one-time provider-specific handoff.

## Read in this order

1. **[START_HERE.md](START_HERE.md)** — short first-session orientation and a reusable prompt to transfer BPV to a new assistant.
2. **[HANDOVER.md](HANDOVER.md)** — the **entire** detailed technical and product history: original predictor, historical research, seven leagues, patterns, strategic changes, account/payment systems, admin/client UX, security, incidents, release outcomes, current state and future work. The 53-section original document remains preserved, with an additional section documenting this reorganization.
3. **[reports/2026-12-01/report.md](reports/2026-12-01/report.md)** — independent detailed, date-specific progress report covering origins, research, code architecture, services, source trust, UX decisions, commercial operations, technical debt, tests, risks and current roadmap.
4. **[history/COMMITS.md](history/COMMITS.md)** — **278 default-branch commits** recorded to the pre-reorganization snapshot, including exact SHA, UTC date, public title/extended message and link to the exact GitHub source diff.
5. **[history/PULL_REQUESTS.md](history/PULL_REQUESTS.md)**
6. **[history/PR_SOURCE_COMMITS.md](history/PR_SOURCE_COMMITS.md)** — **883 original PR source-commit entries (821 distinct SHA values)** spanning all 110 PRs, including unmerged proposals and intermediate fixes hidden by squash merges. — **all PRs #1–#110** then recorded, with original public descriptions, merged/closed/open status and links to changed files/reviews. A PR can be unmerged or superseded; its inclusion in history does not make it a live product feature.

## Directory structure

```text
docs/
├── README.md                   <- documentation index (this file)
├── START_HERE.md               <- first-session AI/developer orientation
├── HANDOVER.md                 <- canonical full history and handover
├── report.md                   <- pointer to newest dated report
├── history/
│   ├── COMMITS.md              <- each main-reachable commit, link to full diff
│   ├── PULL_REQUESTS.md        <- each PR and its historical scope/status
│   └── PR_SOURCE_COMMITS.md    <- original commits from each of 110 PRs
└── reports/
    └── 2026-12-01/
        └── report.md           <- comprehensive report as of 1 Dec 2026
```

Create future reports as **docs/reports/YYYY-MM-DD/report.md** rather than overwriting previous dates. Update docs/report.md to point to the newest accepted report, and append to the current handover. Preserve earlier documents even when they contain superseded implementation descriptions.

## Existing specialist references at repository root

These sources remain in the repository and must not be silently rewritten during the docs migration:

- [README.md](../README.md) — original version-by-version predictor history and local running instructions (some entries reflect older architecture).
- [NEW_PATTERNS research notebook](../NEW_PATTERNS/README.md) — private pattern research categories, original corpus and provenance.
- [Railway deployment](../RAILWAY_DEPLOY.md) — container, persistence and initial deployment safeguards (verify current settings).
- [Local Windows fallback](../LOCAL_FALLBACK_README.md) — independent local installation, not an automatic production data replica.
- [Purchase request setup](../PURCHASE_REQUEST_SETUP.md) — historical manual payment workflow; always verify current production configuration.
- [VIP/free/promotion policy](../FREE_VIP_PROMOS_REFERRALS.md) — historical pricing and access policy, not the authoritative live quote.
- [Referral wallet policy](../REFERRAL_WALLET_POLICY.md) — commission, audit ledger and withdrawal safeguards.
- [Admin analytics definitions](../ADMIN_ANALYTICS_RECOVERY.md) — authenticated activity and revenue accounting terminology.
- [Client launch checklist](../CLIENT_LAUNCH_CHECKLIST.md) — earlier launch milestone, not necessarily the current completion state.
- [GitHub Actions workflow](../.github/workflows/tests.yml) — authoritative standard test invocation.
- [Root legacy CLAUDE_PROJECT_HANDOFF.md](../CLAUDE_PROJECT_HANDOFF.md) and [root BPV_CHATGPT_START_HERE.md](../BPV_CHATGPT_START_HERE.md) — compatibility entrypoints directing readers to this library.

**This archive's own implementation is documented in [PR #111](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/111)** and section 54 of the full handover. All permanent history indices use a pre-PR-111 snapshot cutoff; refresh them after the documentation PR's final merge to include its actual SHA without inventing future commit identities.

## Documentation and release discipline

A substantive production code or policy change should include:

- **Problem + request:** user-reported issue, owner direction, relevant previous decisions, affected users and security/data boundaries.
- **Actual modifications:** PR URL, branch, merge SHA, changed source files and APIs, UI behavior, data migrations (or explicitly none), accessibility and other themes.
- **Verification:** exact automated checks and outcomes; confirmed Railway SHA and status; actual logged-in browser/source/provider verification where available; explicitly label what was not independently verified.
- **Consequences:** whether a previous behavior was replaced, an older PR was superseded, a feature was removed then restored, a regression occurred, or an experiment did not ship.
- **Historical continuity:** append a dated entry in HANDOVER.md; regenerate or extend the commit and PR indexes; update START_HERE and the current report when necessary.

**History scope:** The archived commits cover everything **reachable from the captured main HEAD**, not literally every deleted branch-only or pre-Git commit. The PR index exposes merge-branch decisions and exact changed-files records; consult each GitHub PR's “Commits” tab for non-main commits. A newly created documentation PR is not retroactively in a snapshot taken before it was merged; future updates must include the new final SHA. Do not fabricate missing historical conversations or hidden actions.

**Safety:** This is a public GitHub repository. Never put passwords, secrets, real customer identity/financial records, evidence attachments, access tokens, session cookies, or private strategy trigger formulas in these documents. Linking to a public source file is different from copying private production data. New AI chats require fresh permission for GitHub and Railway tools; no documentation file can grant access.

**Current carry-over concerns (1 December):** WhatsApp card still reported absent despite image metadata work; prepared-current-matchday API may return unavailable while source data is missing; actual multi-theme authenticated visual smoke tests and tested backups are still important. Read the dated report for supporting evidence and priority.