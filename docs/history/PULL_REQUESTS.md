# BPV — Complete GitHub Pull Request / Feature Change History

**Snapshot:** 1 December 2026 (Africa/Kampala) · **Repository:** https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor · **Captured PR range:** #1–#110 · **Count:** 110.

Each entry records its original public request text, creation/merge/close dates, status, and link to its GitHub **Files changed** and discussions. This provides intent, decisions, abandoned work, fixes and reversals; it supplements, rather than duplicates, the exact per-commit SHA index in [COMMITS.md](COMMITS.md). **Only merged changes reached `main`; closed/unmerged proposals are historical, not active implementation.** Historical original PR narrative is preserved except sensitive payment recipient identifiers redacted from this public-facing documentation; follow the linked source and verify current live payment setup with authorized owner, not this archive. Original PR descriptions may reflect proposals that were later corrected; the current source and recent owner instructions take priority.


**Safety of public archive:** Historic payment contact identifiers are redacted rather than republished, although their original PR links remain available. Always confirm current payment instructions through authorized account settings. No admin credentials, customer records or uploaded evidence should appear here.

---


## 2026-10-30 (PR creation date, UTC)

### [PR #1 — Client-ready website: landing, login, dashboard, secure prediction history](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/1)

- **Status:** MERGED; **created:** 2026-10-30T05:22:29Z; **merged:** 2026-11-11T13:03:23Z; **closed:** 2026-11-11T13:03:23Z.
- **Branch:** `feature/client-ready-site` → `main`; **merge commit:** [`1244d314db55`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1244d314db55f3d5e946cd8dc9ebff3e05121f77); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/1/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/1).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## What changed
> - Public, responsive homepage with clear independent-service and responsible-use messaging
> - Refreshed client login, dashboard, subscription request status, and password-change flow
> - Consistent light market-page theme and clearer timing limitations
> - Restored next-matchday fixture output to market API
> - Fixed category-scoped prediction history and My Combo statistics
> - Persisted full private strategy support server-side while sanitizing all client-facing predictions and history
> - Added account-scoped subscription request endpoint
> - Added integration tests and enabled GitHub Actions for feature branches/PRs
> 
> ## Validation
> - GitHub Actions run 41008025733 passed (Python compile and unit/integration tests)
> 
> ## Launch checklist
> - Review on local app before merging
> - Confirm hosting provider and charges; Render Blueprint is prepared but not deployed
> - Confirm payment flow and prices separately; current workflow is manual administrator approval
> - Back up persistent SQLite before production rollout
> 
> No changes to frozen prediction strategy rules.


## 2026-11-06 (PR creation date, UTC)

### [PR #2 — Add verified payments and automatic subscription activation (Flutterwave first)](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/2)

- **Status:** OPEN; **created:** 2026-11-06T15:41:24Z; **merged:** not merged; **closed:** not closed.
- **Branch:** `feature/verified-subscription-payments` → `feature/client-ready-site`; **merge commit:** none; **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/2/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/2).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Adds a payment ledger, UGX pricing via environment configuration, MTN MoMo/Airtel Money/Flutterwave hosted checkout, signed Flutterwave v3 webhook handling, server-to-server transaction verification, atomic/idempotent subscription activation, client payment history and admin payment audit. Crypto and Binance Pay are visibly listed but disabled pending merchant API verification integrations. Includes tests and PAYMENTS_SETUP.md. **Draft**: no live credentials or prices configured; merchant approval, compliance, live webhook testing, and crypto/Binance Pay adapters remain before launch. Based on feature/client-ready-site; main is unchanged.

### [PR #3 — Centralize client selections in My Picks Hub with matchday history and bet journal](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/3)

- **Status:** MERGED; **created:** 2026-11-06T16:04:56Z; **merged:** 2026-11-06T16:07:45Z; **closed:** 2026-11-06T16:07:45Z.
- **Branch:** `feature/centralized-picks-hub` → `feature/client-ready-site`; **merge commit:** [`cf4ce740b5c0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cf4ce740b5c05be5dcb9149d1d6a2c4f5b9064f6); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/3/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/3).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Adds a responsive My Picks Hub at `/client/picks` with a combined latest combo, market-specific Overs/Unders/BTTS/Wins filters, saved selection history across all matchdays (paginated), result status filters, overall selected-pick statistics, one-click outcome refresh, and a private self-reported historical bet journal (create/edit/delete, UGX stake/decimal odds, outcome, calculated net P/L). Adds dashboard and market navigation. Backend reads are account-scoped and exclude private strategy metadata. Graded/older selections cannot be retroactively modified. Includes tests for privacy, history, grading, pagination and journal ownership. Based on `feature/client-ready-site`, separate from the unconfigured payments PR; no live payment gateway or hosting changes.

### [PR #4 — Add supervised client invitations, forced password setup and ngrok tester launcher](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/4)

- **Status:** MERGED; **created:** 2026-11-06T18:38:41Z; **merged:** 2026-11-06T18:40:49Z; **closed:** 2026-11-06T18:40:49Z.
- **Branch:** `feature/supervised-client-onboarding-ngrok` → `feature/client-ready-site`; **merge commit:** [`668c28b9cead`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/668c28b9ceadedd81967d50b610efb9d8d0f2a0a); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/4/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/4).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Implements the requested supervised tester flow: admin creates a client and receives a one-time, securely generated temporary password; a prominent **Clients & Invitations** screen provides copyable invitation credentials and per-client password resets. First login is forced through `/password-setup` before dashboards/markets/protected APIs; clients confirm the 25+ policy, choose a personal 12+ character password, and sign in again. Admin resets revoke previous credentials and sessions without changing subscriptions. Includes a Windows `start-ngrok.bat` tunnel launcher and `NGROK_TESTER_SETUP.md` with safety instructions. Tests cover first-login restrictions, admin-only resets, age attestation, session invalidation and existing client workflows. **No live ngrok tunnel is started remotely, no payment gateway is enabled, and main remains untouched.**


## 2026-11-07 (PR creation date, UTC)

### [PR #5 — Add one-tap client activation and revocable personal sign-in links](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/5)

- **Status:** MERGED; **created:** 2026-11-07T04:31:20Z; **merged:** 2026-11-07T04:38:36Z; **closed:** 2026-11-07T04:38:36Z.
- **Branch:** `feature/personal-invitation-links` → `feature/client-ready-site`; **merge commit:** [`1ccb740c295a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1ccb740c295a1e64dc4897f87648e07bc90f99de); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/5/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/5).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Implements the requested two-link workflow without changing main.
> 
> - Admin-generated 24-hour one-time activation link replaces manual temporary-password entry for new clients; client confirms age 25+, sets password, and enters dashboard.
> - Admin-generated 90-day personal sign-in link signs an activated subscribed client into the dashboard automatically; password login remains available.
> - Rotate/revoke controls, password reset invalidation, subscription gating, active-client-only and client-only bearer login.
> - SHA-256 token hashes at rest, URL fragments rather than HTTP-path tokens, HTTPS-cookie support, no-store responses, audit entries.
> - Windows UTF-8 frontend syntax-test fix and new API regression tests.
> 
> Review and test CI and live browser flows before merging. Do not merge into main.

### [PR #6 — Keep full invitations, add direct link copy and client deletion](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/6)

- **Status:** MERGED; **created:** 2026-11-07T04:50:15Z; **merged:** 2026-11-07T04:50:51Z; **closed:** 2026-11-07T04:50:52Z.
- **Branch:** `feature/links-only-client-deletion` → `feature/client-ready-site`; **merge commit:** [`fe9aada90c5c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fe9aada90c5c0410be9692e92edd220c537990e4); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/6/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/6).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Preserves the original full invitation (username, temporary password, login URL) and adds a separate **Copy direct link** control. Client rows already support generating/rotating a personal direct-login link after activation. Adds admin-only, confirmed client deletion that removes that client's sessions, subscriptions, links, predictions and bet journal while preserving other clients and global round cache. Includes regression tests. Targets feature/client-ready-site only; main remains untouched. Do not merge until tests pass.

### [PR #7 — Add exact subscription expiry and admin-set PUBLIC TRIAL login](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/7)

- **Status:** MERGED; **created:** 2026-11-07T07:07:26Z; **merged:** 2026-11-07T07:09:49Z; **closed:** 2026-11-07T07:09:49Z.
- **Branch:** `feature/public-trial-expiry-controls` → `feature/client-ready-site`; **merge commit:** [`c821abd1af52`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c821abd1af529391b9a7a90af5ba313e726f8927); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/7/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/7).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Adds two administration capabilities without changing main:
> 
> 1. Set an absolute subscription expiry date/time, replacing the previous expiry rather than extending it; per-client date/time field and Set expiry action.
> 2. Create an explicitly named PUBLIC TRIAL account with an admin-chosen 12+ character password and exact expiry. Unlike standard invite-only clients, it is directly password-accessible, with no first-login password rotation. Other client usernames and invitation flows remain unchanged.
> 
> The PUBLIC TRIAL password cannot be changed by shared-login visitors. Authentication continues to enforce expiry on protected markets. Adds regression tests covering exact date, expired restrictions, authorization and validation.
> 
> CAUTION: A shared public account means saved picks and journal are shared across its users. Confirm public usage and applicable legal/age controls before publication. Please review CI before merging.

### [PR #8 — Add public purchase requests, proof review and verified client email onboarding](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/8)

- **Status:** MERGED; **created:** 2026-11-07T07:37:09Z; **merged:** 2026-11-07T07:54:04Z; **closed:** 2026-11-07T07:54:04Z.
- **Branch:** `feature/customer-payment-proof-onboarding` → `feature/client-ready-site`; **merge commit:** [`5ed6cf0f233e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5ed6cf0f233e756a079dee58846c9fe3e89f12bf); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/8/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/8).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Customer purchase MVP, based on the latest client-ready branch. Adds public plan selection and manual MTN/crypto instructions (from the owner's exact details); 2MB receipt attachment and transaction-reference submission; private admin proof download, verified approve/reject; client account creation after explicit manual settlement confirmation; SMTP activation email when configured or honest admin-only fallback link if unavailable. Daily price set to UGX 5,000; other prices require environment configuration (no invented prices). Includes regression tests and setup documentation. Payment proof is never auto-accepted. Not production-ready for untrusted public users until mail, rate limiting, backups, privacy retention, compliance, and actual receipt settlement checks are configured. Keep main untouched; review and test before merge.

### [PR #9 — Remove redundant username prompt from Delete Client](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/9)

- **Status:** MERGED; **created:** 2026-11-07T08:31:21Z; **merged:** 2026-11-07T08:31:43Z; **closed:** 2026-11-07T08:31:43Z.
- **Branch:** `fix/single-confirm-client-delete` → `feature/client-ready-site`; **merge commit:** [`24a04b8fb92f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/24a04b8fb92fb060e8f6e3eabafa89e6c0cc3cb4); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/9/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/9).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Simplifies deletion: the existing confirmation dialog names the client and warns of permanent loss. After the user confirms, perform the delete without requiring a second typed username. Backend authorization, client-only deletion and data isolation are unchanged. `main` remains untouched.


## 2026-11-10 (PR creation date, UTC)

### [PR #10 — Free evening EPL/Dutch rounds, self-signup, VIP upgrades, promotions and referrals](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/10)

- **Status:** MERGED; **created:** 2026-11-10T18:34:29Z; **merged:** 2026-11-10T18:34:58Z; **closed:** 2026-11-10T18:34:58Z.
- **Branch:** `feature/free-vip-promotions-referrals` → `feature/client-ready-site`; **merge commit:** [`79af4cccba6b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/79af4cccba6b2f94666fb0d0b5793d1ec5263e20); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/10/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/10).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Implemented
> - Open 25+ signup, server-managed Free accounts and referral attribution
> - Five EAT 22:00–22:25 virtual-football matchdays available to free registered members (EPL/DUTCH only), filtered backend results from same VIP engine
> - Existing Free users purchase VIP using current proof-and-manual-approval flow, same credentials, repeat renewals
> - Admin-configurable plan-scoped promo prices, optional promo codes, dates, disable toggle; weekly example UGX 5,000 without modifying UGX 20,000 official price
> - Referral links and dashboard for visits, signups and first verified VIP conversion; no cash payouts
> - Tests and usage/deployment document; original 25+ protections and admin invitation workflow preserved
> 
> ## Guardrails
> - Manual independent payment verification remains mandatory; purchases disabled by default
> - Existing admin-created shared trial restrictions preserved
> - Does NOT alter main, deployment, domain, or production database
> - Free-round time is based on estimated 5-minute cycle; CI tests verify gate/filter; live feed still requires field verification
> 
> Merge target is feature/client-ready-site ONLY.


## 2026-11-11 (PR creation date, UTC)

### [PR #11 — Make free preview releases admin-controlled and remove public timing promises](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/11)

- **Status:** MERGED; **created:** 2026-11-11T10:22:24Z; **merged:** 2026-11-11T10:22:38Z; **closed:** 2026-11-11T10:22:38Z.
- **Branch:** `feature/admin-scheduled-free-releases` → `feature/client-ready-site`; **merge commit:** [`8434c0d246a9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8434c0d246a925af2ce153bb16c92fff2ca18a22); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/11/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/11).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Changes
> - Removes guaranteed daily 10 PM Free access and the five EPL/Dutch + VIP optional language from signup, login, landing and client pages.
> - Adds Admin > Free Access where administrator can open a one-off preview immediately, schedule for any selected date/time, disable, re-enable, or delete.
> - Default public previews are CLOSED: no automatic daily release. Each explicitly enabled release permits only five consecutive estimated upcoming virtual matchdays, restricted server-side to EPL/Dutch and the same engine VIP uses.
> - Adds status endpoint with no future timetable exposure, preserving VIP, payment review, membership, promo codes, referrals, admin-created trials and other features.
> - Tests cover admin-only authorization, arbitrary release timing, no sixth round, no recurrence, stop/delete, and existing business logic.
> 
> ## Verification
> GitHub Actions run 43002948664 completed successfully on feature/admin-scheduled-free-releases. Manual live feed timing still needs verification after pulling.
> 
> **Merge target: feature/client-ready-site ONLY. Do not touch main.**

### [PR #12 — Allow 8+ character customer passwords; retain 12+ for administrators](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/12)

- **Status:** MERGED; **created:** 2026-11-11T11:09:31Z; **merged:** 2026-11-11T11:09:56Z; **closed:** 2026-11-11T11:09:57Z.
- **Branch:** `feature/customer-password-minimum-eight` → `feature/client-ready-site`; **merge commit:** [`886359464f44`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/886359464f44508f4e43f7ccf079f4fa42bc6624); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/12/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/12).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Update the customer password minimum from 12 to 8 characters, consistently across public signup, signed-in password changes, first-login setup and one-time activation links. Admin passwords continue requiring 12–128 characters on the server and UI. Shared PUBLIC TRIAL password remains admin-managed at 12+. Added regression tests for 7-character rejection, 8-character signup and change, and admin 8-character rejection. Preserve all other features. Merge ONLY into feature/client-ready-site; main untouched.

### [PR #13 — Open manual purchase requests and accept flexible payment evidence](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/13)

- **Status:** MERGED; **created:** 2026-11-11T11:43:45Z; **merged:** 2026-11-11T11:44:02Z; **closed:** 2026-11-11T11:44:02Z.
- **Branch:** `feature/open-manual-payments-flexible-evidence` → `feature/client-ready-site`; **merge commit:** [`29bb599ff327`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/29bb599ff327b994108af6317f2c42e80025a375); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/13/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/13).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Requested behavior
> - Enable payment request submissions by default (with `PREDICTOR_PURCHASE_ENABLED=false` remaining an explicit emergency shutoff).
> - Make transaction reference/blockchain hash and screenshot/PDF individually optional while requiring at least one valid payment evidence field. No customer-facing either/or explanation is added.
> - Store reference-only submissions with empty proof safely in existing SQLite schema; admin proof-download button only appears when proof exists.
> - Prevent repeated identical proof uploads via SHA-256 digest, backfill stored legacy proof digests, and retain existing duplicate transaction-reference checks.
> - Keep proof format/size limits, promo prices, account renewal flow, 25+ checks, and independent **admin verification** before VIP access unchanged.
> - Add regression tests for reference-only, attachment-only, neither, duplicate receipt, and open-by-default/explicitly-disabled checkout.
> - Update setup guide for operational readiness.
> 
> ## Tests
> GitHub Actions Predictor Tests run 43014178423 passed on commit d3363404cf63777adad6f207ad0c7a8cff54943e. Previous failed run was due to reusing the same sample receipt bytes for two separate renewals, corrected by making each transaction fixture distinct.
> 
> **Merge destination: feature/client-ready-site ONLY; main must remain untouched.**

### [PR #14 — Fix admin approval errors for subscription and VIP payment requests](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/14)

- **Status:** MERGED; **created:** 2026-11-11T11:54:26Z; **merged:** 2026-11-11T11:54:43Z; **closed:** 2026-11-11T11:54:43Z.
- **Branch:** `feature/fix-admin-approval-paths` → `feature/client-ready-site`; **merge commit:** [`be7710eab4a2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/be7710eab4a25055469ddd97942d9974e5dd632c); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/14/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/14).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Fixes
> - Fix `verified is not defined` in legacy subscription request approval by obtaining an explicit admin confirmation and sending `verified` to the already-protected backend.
> - For manually verified VIP payment requests belonging to an existing signed-in client, do **not** demand an HTTPS public activation URL: the same account is upgraded, and no new activation link is created.
> - Continue to require a valid public HTTPS origin for first-time buyer activation links, validated before processing so bad input never strands requests.
> - Admin UI only enforces the URL for requests without `buyer_account_id`.
> - No changes to payment verification, funds checking, prices, subscribers, database contents, or public deployment.
> 
> ## Verification
> GitHub Actions workflow run `43015679565` passed on commit `941ec38f4a6601536bea5d2b22601870d652f650`. Added tests for existing-account no-URL approval, new-account URL enforcement, and frontend review handler regression.
> 
> Merge into `feature/client-ready-site` ONLY; do not modify `main`.

### [PR #15 — Production bootstrap: require Railway volume and disable live writes until configured](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/15)

- **Status:** MERGED; **created:** 2026-11-11T13:02:06Z; **merged:** 2026-11-11T13:02:26Z; **closed:** 2026-11-11T13:02:26Z.
- **Branch:** `feature/railway-safeguards` → `feature/client-ready-site`; **merge commit:** [`45e68bfec4ec`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/45e68bfec4ec49e680008932bc4f0fc18e723fdf); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/15/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/15).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Prepares the FastAPI/Selenium/SQLite predictor for safer Railway production release. The Docker startup preflight requires Railway's actual RAILWAY_VOLUME_MOUNT_PATH=/var/data and a strong PREDICTOR_ADMIN_PASSWORD before running, ensuring no data is written to ephemeral disk. On Railway only, purchase and public signup default to disabled pending customer SQLite migration and settlement checks; local developer behavior remains unchanged. Includes tests, RAILWAY_DEPLOY.md, and Docker startup changes. CI run 43025344950 passed. Merge target feature/client-ready-site, main untouched for this PR.


## 2026-11-12 (PR creation date, UTC)

### [PR #16 — Referral commission wallet: 20% first 30 days, 15% thereafter and manual withdrawals](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/16)

- **Status:** MERGED; **created:** 2026-11-12T00:22:25Z; **merged:** 2026-11-12T00:23:06Z; **closed:** 2026-11-12T00:23:06Z.
- **Branch:** `feature/referral-commission-wallet` → `main`; **merge commit:** [`fdcfe09e91da`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fdcfe09e91daae0c80e98d094a4249df94cd2ac9); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/16/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/16).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Product changes
> - Every VERIFIED, admin-approved referred-member VIP purchase/renewal now credits an immutable UGX referral commission entry within the SAME SQLite transaction as the VIP approval.
> - Rate: 20% during first 30 elapsed 24-hour days after each referred customer's first verified VIP purchase; 15% thereafter. Uses actual locked discounted UGX checkout amount, rounded half-up.
> - Referral wallet shows earned, current balance, reserved, available-to-withdraw and manually paid amounts; customer sees only own data.
> - Withdrawal requests reserve funds and require manual admin transfer and unique verified payout reference; cannot overdraw or double-pay. Withdrawals remain DISABLED by default until configured.
> - Admin wallet review and reversal records for independently confirmed refunds/chargebacks, preserving audit trail and privacy.
> - Removes the customer-visible v0.4.1 label; commit and PR SHA remain the private GitHub release trail.
> - Preserves existing Railway volume /var/data, existing database, public signup/payment flags, core prediction features and admin controls.
> 
> ## Safety and tests
> - Added tests covering discount calculation, every renewal, exact 30-day boundary, unverified rejection, replay prevention, customer privacy, payout approval/rejection, CSRF Origin check, refund reversal and disabled-by-default withdrawals.
> - Tests on branch under GitHub Actions; only merge once the last run passes.
> - Only new verified approvals accrue commissions; prior historical purchases are not automatically back-credited. No automated money transfer.
> 
> Deployment: merge to main triggers existing Railway GitHub deployment. Verify healthy before reporting live. No change to payment/signup/withdrawal toggles or destructive database migrations.

### [PR #17 — UGX 1,000 referral withdrawals and instant VIP purchases with wallet earnings](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/17)

- **Status:** MERGED; **created:** 2026-11-12T00:45:40Z; **merged:** 2026-11-12T00:47:04Z; **closed:** 2026-11-12T00:47:04Z.
- **Branch:** `feature/wallet-vip-checkout-minimum-1000` → `main`; **merge commit:** [`fdab93cacb5b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fdab93cacb5b583874625b1ce29fece9150ce935); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/17/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/17).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Implemented
> - Set referral wallet withdrawal floor to UGX 1,000 (environment override remains available).
> - Let authenticated members buy/renew Daily, Weekly, Monthly, Yearly or Lifetime VIP using their *available* referral earnings, requiring a full-price balance. Honors server-side active promo quotes. Existing external MTN/crypto checkout is unchanged.
> - Atomic SQLite transaction: unique immutable wallet-spend receipt, wallet deduction, VIP activation/extension and access audit. Cannot spend funds reserved for pending withdrawal requests or double spend. Browser retry idempotency key prevents duplicate charges/renewals.
> - Explicit client acceptance of the exact quoted UGX amount; server rejects changed prices. Wallet-funded VIP redemptions do not create additional referral commissions or external payment claims (no recursive credits).
> - Client dashboard includes wallet-funded VIP link and spending history. Existing referral/payout histories preserved.
> - Added regression tests for verified commission funding, UGX 1,000 withdrawal minimum, promos, wrong quote, insufficient balance, reserved funds, cross-origin requests, idempotency/replays, VIP renewals and lifetime.
> 
> ## Deployment safety
> - Additive table only; no existing financial ledger rebuild, no SQLite wipe, same Railway /var/data volume and replica.
> - Existing Railway public signup/purchase flags unchanged. Withdrawal requests still require admin manual payment confirmation; no actual transfer is made automatically.
> - No partial wallet/external payment split in this release.
> - GitHub Actions successful on wallet feature and further check pending for latest label-only revision. Merge only once the final commit passes.
> 
> Target: main (user authorized GitHub+Railway production deployment).

### [PR #18 — Simplify homepage sign-in button label](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/18)

- **Status:** MERGED; **created:** 2026-11-12T00:58:21Z; **merged:** 2026-11-12T01:01:25Z; **closed:** 2026-11-12T01:01:26Z.
- **Branch:** `fix/homepage-sign-in-label` → `main`; **merge commit:** [`ad466a2f4403`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ad466a2f44033bbc01c25f8ac309228e7c6100b5); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/18/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/18).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Change the homepage hero button from 'Client sign in' to 'Sign in'. Preserve the /login destination and all other website behavior. Deploy through main only after checks pass.

### [PR #19 — Private admin website analytics, member presence and one-time admin login recovery](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/19)

- **Status:** MERGED; **created:** 2026-11-12T06:40:17Z; **merged:** 2026-11-12T06:40:42Z; **closed:** 2026-11-12T06:40:42Z.
- **Branch:** `feature/admin-analytics-login-recovery` → `main`; **merge commit:** [`ae8bcba8a45f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ae8bcba8a45f83e1c14201a71ca0020cc6c7df50); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/19/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/19).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Private admin analytics
> - Add Admin Console Overview analytics cards for online signed-in members (5-minute activity window), daily and weekly active members, total / today's / 7-day / month signups, active VIP vs free, verified gross external VIP revenue, wallet-funded VIP redemptions tracked separately, referral signups / conversions / link visits.
> - Historical signups and authenticated daily-active trend chart for 14 EAT days; 90-day retention, cleanup on member deletion, efficient indexed SQLite migration on existing persistent database.
> - Sign-in/session activity tracking with visible-tab heartbeat every 60 seconds on client, picks and markets pages. 'Online' represents recently active logged-in members, NOT unidentified site visitors or live socket connections.
> - Authenticated admin-only analytics endpoint, private no-store headers, no exposed customer identities, credentials or session details.
> 
> ## Safely recover administrator login
> - Add operator-only `PREDICTOR_ADMIN_RECOVERY_ONCE` marker to reset only the existing active `admin` account to the already configured `PREDICTOR_ADMIN_PASSWORD` Railway secret. Single atomic, auditable, one-shot recovery keyed by marker hash, revoking old admin sessions. Force password change on login; does not modify clients or overwrite the database.
> - This release does NOT set the marker. The operator will set it via Railway only after deployment then verify logs, and clear it.
> 
> ## Safety
> - Feature branch, all **93 tests passing** via GitHub Actions (run 43169607715), including privacy, login recovery idempotence, activity and finance metrics.
> - Existing Railway volume `/var/data`, service, environment variables, signup and payment flows remain unchanged. No DB wipe or public analytics. Removed status API version key to avoid publicly showing internal builds.
> 
> Deploy via main and verify Railway health.

### [PR #20 — Add Uganda's responsible betting warning and age 25+ notice to website footers](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/20)

- **Status:** MERGED; **created:** 2026-11-12T07:03:23Z; **merged:** 2026-11-12T07:04:05Z; **closed:** 2026-11-12T07:04:05Z.
- **Branch:** `feature/responsible-betting-footer-25plus` → `main`; **merge commit:** [`d2261f2d2cd3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d2261f2d2cd3fe92b81f947b1af4f56a4957ea8c); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/20/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/20).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Requested website safety update
> - Display the exact Uganda responsible betting caution **“Betting is addictive and can be psychologically harmful.”** and age reminder **“You have to be 25 years and above to bet.”** in the footer on seven public/member-facing BetPawa Predictor pages: homepage, sign-in, signup, purchase, client dashboard, market and picks.
> - Keep the site's independent/non-affiliation notice and predictions disclaimer intact. Do not copy betPawa's operator licence claims (they are not ours).
> - Use simple responsive footer styling with accessible label and no JavaScript dependency, without touching user accounts, payments, volume or subscriptions.
> - Add regression test confirming the exact wording remains inside a footer on every customer-facing page; existing GitHub Actions must pass before merge.
> 
> Sources verified against betpawa.ug and Uganda betting advertising regulations, including the exact statutory gambling warning. Target production service and Railway domain remain unchanged.

### [PR #21 — Admin-controlled Free access ending times and selected BTTS/Overs/Unders markets](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/21)

- **Status:** MERGED; **created:** 2026-11-12T07:28:12Z; **merged:** 2026-11-12T07:28:41Z; **closed:** 2026-11-12T07:28:41Z.
- **Branch:** `feature/free-access-custom-window-markets` → `main`; **merge commit:** [`0afc1ee398f9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0afc1ee398f985b924f4bc98e4f06813e5515556); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/21/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/21).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Why
> - Production signup was found disabled because `PREDICTOR_SIGNUP_ENABLED` is missing and Railway uses the secure off-by-default policy. **This PR does not change signup or payments flags**. They require a separate decision.
> - Free releases previously ended automatically after five estimated matchdays and only had a fixed Enable/Disable toggle. An old disabled or expired release could not be extended from the Admin Console.
> 
> ## Changes
> - Admin Free Access now has editable start/end timestamps (local timezone), optional default five matchdays, checkboxes for BTTS, OVERS and UNDERS (one or more), and a release enabled switch.
> - New Edit button allows modifying existing start, end, market selection and enabled status. An ended release explicitly prompts users to edit future dates before reopening.
> - Each custom Free window may run up to 24 hours, while legacy default windows remain five estimated matchdays, and active free rounds must be within the exact chosen window. The EPL and Dutch league restriction remains.
> - Free status returns only whether access is open and which markets are currently selected; it does not expose the admin schedule. Prediction endpoint blocks unselected categories *before* attempting data fetch. VIP members keep all markets.
> - Additive SQLite migration adds market_codes to the existing free_release_windows table, leaving the existing CHECK and data unchanged; dynamic round count in API reflects custom windows. No new repo/database/service, no wipe.
> - Targeted tests for endpoint auth, timestamp validation, non-overlap, future and expired windows, custom markets and API restrictions, legacy DB migration, plus frontend JS syntax.
> - 100 tests passed on GitHub Actions run 43175296523.
> 
> ## Operational boundaries
> Do not enable PREDICTOR_SIGNUP_ENABLED or modify external payment methods without explicit confirmation. Existing Railway volume and domain preserved. Merge after verifying CI; Railway auto-deploys main.

### [PR #22 — Update Airtel Money VIP recipient and launch Pattern Partner submissions](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/22)

- **Status:** MERGED; **created:** 2026-11-12T08:07:41Z; **merged:** 2026-11-12T08:09:19Z; **closed:** 2026-11-12T08:09:19Z.
- **Branch:** `fix/change-vip-mobile-money-recipient-norah` → `main`; **merge commit:** [`a8116691b6a2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a8116691b6a27c685a1d63a1c6a12a92f097fb07); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/22/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/22).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Payment destination (user-confirmed)
> - Replace obsolete MTN receiving instructions with **Airtel Money — [payment recipient details redacted in public archive]** in the public VIP purchase catalog and customer payment instructions. The checkout renders the catalog dynamically and displays the account name and number.
> - Update payment acceptance tests and the admin payment-review warning. Keep unrelated cryptocurrency addresses and plans untouched.
> - Historical transactions and their stored `payment_method` values remain unchanged; existing receipts and subscription data are not migrated or overwritten.
> 
> ## Community Pattern Partners program
> - New homepage call for original testable virtual-football patterns and a `/partners` public submission page accepting rule details and supporting evidence; age 25+ reminder.
> - Public submissions use validation, daily email throttling, duplicate rejection, honeypot, HTTPS-only evidence URLs and same-origin checks.
> - Private Admin Console tab lists submitted patterns. Admin independently reviews/validates, records acceptance/rejection with audit note, and grants Lifetime VIP **only after successful acceptance/adoption and explicit verification** of an existing client's matching email and username.
> - Lifetime reward and review status are an atomic, audited SQLite operation; duplicates, unapproved claims and unauthenticated access cannot grant VIP. New application tables are additive in the existing `/var/data` database. If contributor has no account yet, accepted application waits until a matching account exists; existing signup flag remains unchanged.
> - Regression tests for the new Airtel Money payment catalog and partner review/reward lifecycle, permissions, cross-origin checks, and rate limiting.
> 
> ## Production
> Only merge after GitHub Actions CI passes. Auto-deploy to the existing Railway `betpawa-predictor` service at https://bpvirtual.up.railway.app. Preserve persistent volume, existing accounts, all payment records and withdrawal settings. No automated payment verification or payout.

### [PR #23 — Ship Predictor Coins and capped, audited pattern-contributor rewards](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/23)

- **Status:** MERGED; **created:** 2026-11-12T08:49:46Z; **merged:** 2026-11-12T08:50:13Z; **closed:** 2026-11-12T08:50:13Z.
- **Branch:** `feature/predictor-coins-pattern-rewards` → `main`; **merge commit:** [`17898eef4bc6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/17898eef4bc6cdcbb0176e006c26bbf3e50a7f2a); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/23/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/23).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Included
> - Wallet amounts displayed as **100 Predictor Coins = UGX 1**, with the accurate UGX equivalent; original financial records, 20%/15% referrals, UGX withdrawals, and VIP checkout remain compatible.
> - Replace future Lifetime VIP giveaways for pattern contributors with independently reviewed, verified contributor-to-deployed-rule attribution. Historical grants are preserved.
> - **5% maximum** of each independently verified external subscription price, once per paid period, apportioned across actual unique selected picks (including unassigned picks in denominator), with equal split among approved contributors sharing a pick. Exclude self-purchases and historic selections; lifetime purchase window is 30 days only.
> - After-period, idempotent settlement; new reward audit ledger; cross-ledger wallet math; verified refund/chargeback negative adjustments and deletion protection.
> - Admin reward status, settlement/refund controls, partner copy, and policy.
> - Regression tests for approval, no automatic VIP, conversion, capped sharing, duplicate-settlement, refund.
> 
> ## Release gates
> - CI must pass.
> - Railway production service is `betpawa-predictor`, repo `TRomeoPrince/BetPawa_Virtual_Predictor`, branch `main`, mounted persistent volume `/var/data`.
> - Enable `PREDICTOR_CONTRIBUTOR_REWARDS_ENABLED=true` for future paid purchases only after merge; keep other production flags unchanged.
> - Confirm successful Railway deployment and health endpoint before reporting live.
> 
> No changes to payments recipient, free access, responsible-betting footer or prediction strategy rules.


## 2026-11-13 (PR creation date, UTC)

### [PR #24 — Document NEW_PATTERNS by market with reproducible research and API collection](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/24)

- **Status:** MERGED; **created:** 2026-11-13T10:26:07Z; **merged:** 2026-11-13T10:26:41Z; **closed:** 2026-11-13T10:26:41Z.
- **Branch:** `docs/new-patterns-research-20261113` → `main`; **merge commit:** [`effd102c4d2d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/effd102c4d2daa4f13abac58089717d087321a0c); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/24/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/24).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Creates `NEW_PATTERNS/` with Wins, OVERS, UNDERS, BTTS and HT_FT documentation, including prior 12-season validation, English head-to-head direction comparisons, original and expanded private rule counts, status thresholds and a read-only current v2/v3 betPawa collection guide. Documentation only: production predictor, financial logic and frontend unchanged. Under 4.5 marked historically high but unavailable; weak HT/FT and wins candidates distinguished from validated high-rate rules. Sources: saved 2026-10-18/19 backtests, 2026-11-13 BPV chat and backend/private_rules.py.

### [PR #25 — Add VIP Top Recommended Premium Picks to member dashboard](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/25)

- **Status:** MERGED; **created:** 2026-11-13T17:34:23Z; **merged:** 2026-11-13T17:35:15Z; **closed:** 2026-11-13T17:35:15Z.
- **Branch:** `feature/vip-premium-picks-20261113` → `main`; **merge commit:** [`dbef35f2b749`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dbef35f2b74940f6f996424269d1f8f85489414d); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/25/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/25).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Adds 9 manually curated 13-Nov-2026 EPL recommendations to a dedicated member dashboard section with exact season, matchday, selection, alarm and EAT betting windows. Server-side GET /api/premium-picks requires active VIP or currently active Free Access (plus registered email); no content is placed into public HTML. Free Access schedule remains administrator-controlled. Distinguishes win/loss pattern as a research watch and BTTS/Over 2.5 as alternative markets. Time-sensitive status labels update per minute; expired rows drop after one day. Adds unit and API gating tests. No betting, payment, predictor strategy, or other site modifications.

### [PR #26 — Member Win Proof submissions, admin moderation and homepage carousel](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/26)

- **Status:** MERGED; **created:** 2026-11-13T17:43:25Z; **merged:** 2026-11-13T17:45:12Z; **closed:** 2026-11-13T17:45:12Z.
- **Branch:** `feature/member-win-proof-gallery-20261113` → `main`; **merge commit:** [`2b68820e1138`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2b68820e113835c569898a1eef989b69642695cb); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/26/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/26).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Implement consent-based screenshot uploads for signed-in members, sanitize/re-encode images to WebP without metadata, store them beside persistent Railway DB in win_proofs/, keep pending/rejected images private, allow owners to remove, and give admin an approve/reject/unpublish tab. The public homepage gains a horizontal moving Win Proof carousel similar to the supplied video, captioned 'Won by @username' and populated only with approved submissions. Honest labeling: member-provided screenshots are not independently verified wins/payouts. Respect reduced motion and privacy. Add regression tests for authentication, moderation, image access and deletion. No changes to prediction, bets, payments or Free Access.

### [PR #27 — Show referral funnel and individual referred members in client dashboard](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/27)

- **Status:** MERGED; **created:** 2026-11-13T18:17:01Z; **merged:** 2026-11-13T18:18:02Z; **closed:** 2026-11-13T18:18:02Z.
- **Branch:** `feature/referral-funnel-people-20261113` → `main`; **merge commit:** [`e531d49d8820`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e531d49d8820a8428426f54ef65c1ad35c278e06); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/27/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/27).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Adds a private member-scoped `/api/referrals/people` view and dashboard funnel for referral link visits, registered users, verified paying referrals, and per-person earned commissions. Link visits are explicitly anonymous opens, not unique identities. User rows show usernames, joining date, credited payment status and net earned UGX/PC; all accounting is read-only from the verified referral wallet ledger, including recorded reversals. No email or payment details exposed. Supports pagination and member-only authorization. Existing reward rates, payouts and referrals remain unchanged. Tests cover clicks, registered vs verified paid, refund reversal and cross-member privacy.

### [PR #28 — Refresh premium pick results one minute after completed matchday](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/28)

- **Status:** MERGED; **created:** 2026-11-13T18:23:44Z; **merged:** 2026-11-13T18:26:19Z; **closed:** 2026-11-13T18:26:19Z.
- **Branch:** `feature/premium-result-refresh-20261113` → `main`; **merge commit:** [`e10d37bcf83c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e10d37bcf83c02baf7841b84d3485b3202b7eb9b); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/28/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/28).

**Original public PR description (with payment recipient identifiers redacted where present):**

> The existing VIP Top Recommended Premium Picks table now checks completed betPawa English results starting one minute after each scheduled matchday betting window closes (EAT), automatically refreshes then and every minute, and grades explicit home/away wins with official FT scores. BTTS and Over 2.5 are independently graded; CRY–TOT win/loss pattern remains an ungraded research watch. Missing/unpublished results remain pending with no invented winners. Reuses the existing read-only provider and immutable settled-round cache with per-round retries. Preserves VIP and active Free Access server restrictions, other predictions, rewards and payments. Adds regression tests for home/away, missing data, market independence and one-minute delay.

### [PR #29 — Add Admin Premium Picks publisher (keep BRE–SUN MD1 as BRE WIN)](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/29)

- **Status:** MERGED; **created:** 2026-11-13T20:05:39Z; **merged:** 2026-11-13T20:10:01Z; **closed:** 2026-11-13T20:10:01Z.
- **Branch:** `feature/admin-premium-picks-publisher-20261113` → `main`; **merge commit:** [`4ee15f81b28e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4ee15f81b28e9ad8acc358fb3f612e17c9ee1a64); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/29/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/29).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Adds a secure Admin Console Premium Picks tab for publishing, editing, and unpublishing scheduled picks with EAT times. The original season 139446 Matchday 1 BRE–SUN **remains BRE WIN**, unchanged; the previously proposed change to BTTS / Over 2.5 has been withdrawn. Migrates original nine existing picks to persistent SQLite once, then preserves admin updates across Railway deployments. Server-side VIP/active Free Access access stays in place. Supports selectable markets, scores after settlement, and input validation. No automatic bets or payment changes. Includes tests for original picks and admin edit/publish toggles.

### [PR #30 — Research: split verified English head-to-head evidence into Wins, Overs and BTTS](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/30)

- **Status:** MERGED; **created:** 2026-11-13T20:45:56Z; **merged:** 2026-11-13T20:46:14Z; **closed:** 2026-11-13T20:46:14Z.
- **Branch:** `research/pair-market-verification-20261113` → `main`; **merge commit:** [`6752dd1f0a1e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6752dd1f0a1e9e8b0789244b44b3992218c3564b); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/30/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/30).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Scope
> Market-specific reports for AST↔CRY, TOT↔CRY, CHE↔TOT, and BRE↔SUN (both home/away orientations) under the existing NEW_PATTERNS/{Wins,OVERS,BTTS}/ folders. Each market is named and graded independently; a separate intersections report lists exact same-match BTTS+Over2.5+Home/Away win coincidences.
> 
> ## Sources & verification
> - 82 archived fixtures from 139214 and 139216–139226 (11 held-out historical seasons after discovery)
> - 20 independently retrieved results from 139430–139432
> - Cross-reference every triple-success outcome with source fixture CSV; exactly 39 observed intersections in the archive.
> - Earlier 21-season reports overlap these data and are not double-counted.
> - Spot checks: 82+20 unique valid score rows; exactly 39 documented non-draw BTTS+Over2.5 overlaps; no score or count mismatch.
> 
> ## Safety
> Documentation-only; no live predictor rule, payment, deployment configuration or pricing changes. Small directional samples remain exploratory/insufficient; no claims of guaranteed bets or odds-based profitability.
> 
> Website screenshot publication is a separate workflow; user continues sending screenshots and those are not included here.


## 2026-11-14 (PR creation date, UTC)

### [PR #31 — Add admin bulk import for reviewed BPV Win Proof screenshots](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/31)

- **Status:** MERGED; **created:** 2026-11-14T00:31:58Z; **merged:** 2026-11-14T00:33:35Z; **closed:** 2026-11-14T00:33:35Z.
- **Branch:** `feat/bpv-curated-win-proof-import-20261114` → `main`; **merge commit:** [`6e9e8f65aacb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6e9e8f65aacb310678864e9d5ae8002c9aff5291); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/31/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/31).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Purpose
> Allow the authenticated BPV admin to import a ZIP of 1–25 pre-reviewed, privacy-cropped winning-bet screenshots into the existing homepage Win Proof gallery. Without this, member uploads are rate-limited and cannot ingest the provided chat batch directly.
> 
> ## Implementation
> - Backend validates admin/write-origin, ZIP size, each image format and pixel limits; strips metadata and stores in persistent proof directory.
> - Creates approved entries with neutral `Community win` captions rather than falsely claiming that the admin account won the bet.
> - Homepage respects `caption` from the API; existing member `Won by @username` captions are preserved.
> - Admin Win Proof tab now has a ZIP importer and explicit redaction/permission confirmation.
> - Tests cover admin-only access, redaction consent, valid archive import/public read and invalid ZIP rejection.
> 
> ## Privacy/ops
> The screenshot ZIP is *not* checked into GitHub. The user has the curated ZIP in ChatGPT and must make the one-time authenticated admin upload before these 13 screenshots become public. The screenshot showing registration temporarily closed is excluded because it contains private account information and is not win proof. No signup or prediction rules changed.

### [PR #32 — Show new paired-fixture research in Wins, Overs, BTTS and Top Picks](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/32)

- **Status:** MERGED; **created:** 2026-11-14T05:43:54Z; **merged:** 2026-11-14T05:45:18Z; **closed:** 2026-11-14T05:45:18Z.
- **Branch:** `feature/cross-market-pair-picks-20261114` → `main`; **merge commit:** [`56519486c86e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/56519486c86ebb5fd87b9e60e51dd3ccb5649dd1); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/32/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/32).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Change
> - Evaluate exact home-and-away fixture patterns from `NEW_PATTERNS`, independently per market (Win, Over 2.5, BTTS Yes/No).
> - Retain three explicitly requested below-60% directions as labelled *watchlist* selections, not strong recommendations.
> - Expose a read-only, subscription-gated next-round cross-market recommendations summary, with fixture grouping and links to each market page.
> - Show research status/validation denominators rather than combined probabilities or guaranteed odds.
> - Add regression tests for reverse fixtures, multiple markets on one match, no result look-ahead, and independence of grading.
> 
> ## Scope / limitations
> This uses the predictor's **next published matchday** context rather than predicting unpublished future seasons. These H2H samples remain exploratory; this does not assert a profitable betting edge. Existing admin-scheduled picks and user combo history are preserved.
> 
> ## Verification
> Run existing GitHub Actions unittest suite before merging.


## 2026-11-16 (PR creation date, UTC)

### [PR #33 — Allow flexible Free Access durations (week, custom end dates) without affecting registration](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/33)

- **Status:** MERGED; **created:** 2026-11-16T02:40:01Z; **merged:** 2026-11-16T02:43:17Z; **closed:** 2026-11-16T02:43:17Z.
- **Branch:** `feature/flexible-free-access-duration-20261116` → `main`; **merge commit:** [`7f149365825e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7f149365825e6f865b708c4929c1c25e1fee35bf); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/33/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/33).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Problem
> Free Access save/edit rejects any release longer than 24 hours, even though admin may need a week or longer (e.g. Nov 16–25). The backend max and UI copy both imposed this limit.
> 
> ## Fix
> - Allow admin-scheduled non-recurring Free Access windows up to 365 days; keep start<end, five-minute minimum, market whitelist, overlap checks and admin-only authorization.
> - Admin UI: quick 1-hour/24-hour/3-day/7-day/14-day/30-day duration presets, and still allow arbitrary start/end dates within limit.
> - Display clear duration guidance and explicitly note Free Access does not affect account registration.
> - Continue restricting Free predictions to selected markets and EPL/Dutch, preserving existing API safeguards.
> - Tests cover week-long and nine-day release, authorization, expired boundary, selected markets and signup independence; update old 24h rejection test to reject >365 days.
> 
> ## Deployment
> No changes to PREDICTOR_SIGNUP_ENABLED; existing production signup remains open. No existing release will be silently rescheduled. Once deployed, admin can edit Free release #4 with their preferred dates and click Save.


## 2026-11-17 (PR creation date, UTC)

### [PR #34 — Add six customizable BPV themes across all pages](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/34)

- **Status:** MERGED; **created:** 2026-11-17T01:56:39Z; **merged:** 2026-11-17T01:58:54Z; **closed:** 2026-11-17T01:58:54Z.
- **Branch:** `feature/shared-bpv-themes-20261117` → `main`; **merge commit:** [`47b0e8a6b8d9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/47b0e8a6b8d9898022ab0e0114aea7b02a03fbe8); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/34/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/34).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Summary
> Introduce an accessible, shared BPV appearance system across all 12 pages: Follow Device, Botanical Light, Midnight, Forest, Ocean, Sunset and Royal Violet. Compact floating switcher works on desktop/mobile, supports keyboard Escape and aria-pressed state, and remembers the visitor's selection in browser localStorage (no user-account or server storage). Device preference is honored until a visitor chooses a theme.
> 
> ## Scope
> - Shared `frontend/bpv-themes.js` and `frontend/bpv-themes.css` serve variable-driven palettes and themed cards, tables, forms, charts, status badges, hero areas and public Win Proof gallery.
> - Client/browser/theme choices have no effect on signup, free access, paid access, predictions, payments or database.
> - Head bootstrap loaded before page styles; shared stylesheet loaded after inline page styles for palette overrides.
> - Public static asset routes are read-only and use nosniff/MIME headers.
> - Automated coverage: each HTML document includes exactly one theme script and stylesheet; correct order; all palettes and accessibility; public asset responses and optional Node syntax check.
> 
> ## Verification
> All existing GitHub Actions tests must pass before merge; verify pages after Railway deployment. No production changes until merge.

### [PR #35 — Add Stadium Neon football-night theme to BPV](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/35)

- **Status:** MERGED; **created:** 2026-11-17T02:08:34Z; **merged:** 2026-11-17T02:09:44Z; **closed:** 2026-11-17T02:09:44Z.
- **Branch:** `feature/stadium-neon-theme-20261117` → `main`; **merge commit:** [`e8c2510cbeb4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e8c2510cbeb4d761a53f035f6cf035964884b093); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/35/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/35).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Requested design
> A seventh switchable theme that closely follows the user's attached BetPawa Predictor reference: deep midnight surfaces, vivid neon-emerald highlights, subtle stadium floodlights/pitch atmosphere, luminous data cards, contrasting outcome labels, and gold VIP accents. Pure CSS treatment, without copying the provided screenshot or introducing fictional ROI, bets, odds or win rates.
> 
> ## Implementation
> - Append a Stadium Neon palette and page-specific styling to the existing `bpv-themes.css` used by every page, including admin, signup, client dashboard, picks and markets.
> - Add `stadium` to `bpv-themes.js` selectable options, browser theme color, dark color-scheme and localStorage persistence.
> - Preserve all existing themes, default Follow Device behavior, accessibility and mobile picker.
> - Update automated tests to cover the seventh theme and ensure no fabricated statistics are inserted.
> 
> ## Safety
> No backend/business logic, signup, free-access, subscription, payouts or prediction computations changed. The screenshot is a design reference, not actual BPV performance data.
> 
> ## Verification
> Require GitHub Actions green and browser-style check before merge; after merge verify Railway and the theme on live site.

### [PR #36 — Recreate Stadium Neon client dashboard with real BPV data and fix white panels](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/36)

- **Status:** MERGED; **created:** 2026-11-17T02:28:08Z; **merged:** 2026-11-17T02:30:11Z; **closed:** 2026-11-17T02:30:11Z.
- **Branch:** `feature/stadium-dashboard-recreation-20261117` → `main`; **merge commit:** [`add2cd69da7e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/add2cd69da7e906aee84b3e06798ab7286a664f2); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/36/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/36).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Requested screenshot recreation
> - User-selected Stadium Neon now displays a three-column client workspace on `/client` and `/client/picks`: left navigation and account tier, center graded picks and actual saved-selection stats, right live research candidates and manual ROI calculator, with responsive two-column/tablet and stacked/mobile breakpoints.
> - Preserve all existing account management, Win Proof, referrals, subscription, market pages and journal below the new overview.
> - All metrics come from account-scoped `/api/client/picks` and `/api/client/bet-journal` endpoints; model shortlist comes from existing gated `/api/recommended-picks`. No fictitious ROI, odds, confidence, payouts, or bets. ROI only calculates from user-entered stake and decimal odds. ‘Graded picks’ explicitly distinguishes results from verified bookmaker bets.
> 
> ## Theme/white card fixes
> - Existing theme selector remains **per-browser, user-selected**, persisted through localStorage, with Follow Device as its default. This PR does not switch users globally or remove any themes.
> - Normalize previously hardcoded white Win Proof panel, uploader, referrals table/cards, premium recommendation panels and badges using shared theme CSS variables.
> - Stage-only `.stadium-shell` layout: invisible/`display:contents` for all non-Stadium themes so their existing page layouts remain intact. Stadium theme adds mobile-friendly sidebar, stats, table, recommendation rail and calculator.
> 
> ## Tests
> - Static JS asset route, unauthorized account redirects, responsive selectors, opt-in theme conditions, no fabricated performance data, original client panel color variables; Node JS check where available.
> - Run all GitHub Actions checks before merging.
> 
> No signup, Free Access, prediction, account, betting or payment business logic changes.

### [PR #37 — Fix Stadium Neon sidebar links and preserve navigation across market pages](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/37)

- **Status:** MERGED; **created:** 2026-11-17T02:44:02Z; **merged:** 2026-11-17T02:45:35Z; **closed:** 2026-11-17T02:45:35Z.
- **Branch:** `fix/stadium-sidebar-navigation-20261117` → `main`; **merge commit:** [`d1dfd1b9ddf3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d1dfd1b9ddf36f3da7c2b29cb3fe57aa548e06f8); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/37/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/37).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Problem observed from screenshot
> Stadium sidebar looked attractive but several links were functionally misleading: Live Selections opened saved history, Market Research opened only Overs, VIP Predictions could target a hidden section, Win Proof navigated to the form instead of its full section, and navigating to an individual market removed the sidebar. Stadium also hid the old admin-console link.
> 
> ## Fix
> - Map menu items to working destinations: Dashboard `/client`, Client Wins `/client/picks`, Live Selections the current-model research rail, VIP Predictions its actual section (or `/purchase` for Free accounts), Market Research the all-market hub, Win Proof its upload/review section.
> - Make the sidebar persist on `/client/{overs,unders,btts,wins}` with active-state highlighting; keep market-specific controls and layouts functional.
> - Add smooth/rehydrated fragment navigation after dynamically building the dashboard, including direct links from other pages.
> - Restore the Admin console link for admins only, without exposing hidden controls to members.
> - Keep all other themes opt-in as before and preserve authorization, signup, free-access windows, and data.
> 
> ## Tests
> Extend test_stadium_dashboard.py to verify every link resolves to a real section/route, role-aware VIP routing, admin console link, four market routes, stylesheet layout, and non-Stadium behavior. Require green CI and browser checks before merging.

### [PR #38 — Replace BPV sidebar with functional compact market pill navigation](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/38)

- **Status:** MERGED; **created:** 2026-11-17T04:30:00Z; **merged:** 2026-11-17T04:33:20Z; **closed:** 2026-11-17T04:33:20Z.
- **Branch:** `feature/unified-functional-pill-navigation-20261117` → `main`; **merge commit:** [`7b4ce11d8574`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7b4ce11d8574cbe1b4c5ced49c7b6f6726f1e376); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/38/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/38).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## User request
> The user prefers the compact Dashboard / My Picks Hub / Overs / Unders / BTTS / Wins / Sign out navigation seen on market pages, says the Stadium sidebar was redundant and some buttons did not work. Replace the sidebar for all themes and pages; distinguish market research (four markets) from current matchday predictions (Check Predictions within a market), avoid misleading duplicate menu items.
> 
> ## Fix
> - Rebuild `bpv-stadium-dashboard.js` to mount one unified keyboard-accessible pill nav above client dashboard, picks, and each market page. Links: Dashboard, My Picks Hub, Overs, Unders, BTTS, Wins, Win Proof, VIP, role-restricted Admin and working Sign Out. Active location highlighted; persistent browser URLs and tabs, no fake data.
> - Preserve the actual Stadium dashboard stats/ROI/recommendations, now in a central+right-column layout without an extra sidebar. Non-Stadium themes retain their own content layout but use the same pill nav, respecting the existing user's theme setting.
> - Hide duplicate old page navigation when new bar mounted. Responsive horizontal scroll on phones, real focus/keyboard styling, no duplicate sign-out buttons.
> - Market pages now load for any authenticated user rather than silently redirect Free users without email. **Unchanged API gates** still require VIP or eligible active Free Access and selected markets. Add clear visible Free/VIP restriction messages and a VIP plans link; no private predictions leaked.
> - Include integration tests for real authenticated URLs and still-denied prediction APIs, plus static tests for links, roles and accessibility.
> 
> ## Restrictions
> No change to registration, Free release scheduling, admin permissions, payments, prediction algorithms, historical data, or theme preference. Tests and browser verification required before merge.

### [PR #39 — Put every BPV navigation link into a persistent left sidebar](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/39)

- **Status:** MERGED; **created:** 2026-11-17T04:39:20Z; **merged:** 2026-11-17T04:40:56Z; **closed:** 2026-11-17T04:40:56Z.
- **Branch:** `fix/persistent-sidebar-all-navigation-20261117` → `main`; **merge commit:** [`8b7fa01e5a95`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8b7fa01e5a950333d6ad248f26851c3b9e84abf4); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/39/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/39).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## User correction
> The previous change incorrectly moved the navigation into horizontal pills. The user explicitly wants all links in the left sidebar like the screenshot they liked.
> 
> ## Implemented
> - Replace the horizontal navigation with the original branded BPV vertical sidebar on `/client`, `/client/picks`, and `/client/{overs,unders,btts,wins}`.
> - Keep the full working navigation: Dashboard, My Picks Hub, Overs, Unders, BTTS, Wins, Win Proof, VIP Predictions, admin-only Admin console, and Sign Out.
> - Show account-tier badge in the sidebar, keep active route highlighting and role-aware VIP destination.
> - Desktop: sticky sidebar, normal content panel, and Stadium Neon right-side recommendations/ROI panel; other themes retain their selected palettes. No forcing Stadium Neon.
> - Mobile: accessible Menu button opens dismissible left-side drawer; supports close button, backdrop click, Escape, and navigation close. Hide legacy duplicate menu and top header without changing page business logic.
> - Preserve existing signup, free release, all prediction permissions, pricing, account data and password flow.
> 
> ## Tests
> Update existing static tests, preserve navigation/auth integration tests, verify browser layouts for 1440 desktop and 390px mobile, require successful GitHub Actions before merge and Railway production verification.

### [PR #40 — Fix blank market pages behind sidebar; curate source-backed H2H recommendations](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/40)

- **Status:** MERGED; **created:** 2026-11-17T06:08:41Z; **merged:** 2026-11-17T06:10:06Z; **closed:** 2026-11-17T06:10:06Z.
- **Branch:** `fix/market-grid-featured-picks-20261117` → `main`; **merge commit:** [`a700a283af47`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a700a283af47355649874bca2e90c2a2c4e80136); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/40/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/40).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## User video / screenshot findings
> - Reproduced the blank central market panel using the actual `frontend/market.html` DOM at 1600px: it rendered at x=18, y=790, width=245 **beneath the left sidebar**, due to an older high-specificity Stadium selector assigning `.stadium-content` to grid column 1 / row 2. This left the middle/right of the screen empty, exactly as the user video shows.
> - Append a targeted specificity override so all `/client/{overs,unders,btts,wins}` market content is grid-column 2 / row 1 on desktop; mobile x=10, y=82, width=370 directly below Menu. Browser DOM tests on the actual market HTML/CSS: desktop main x=281 y=18 w=1301; mobile x=10 y=82 w=370, no horizontal overflow.
> - Sidebar, links, old-market functionality, auth and theme preferences remain unchanged.
> 
> ## Featured recommendations, not fictional 'sure wins'
> - Add `backend/recommendation_quality.py` with exact-direction English H2H records from `NEW_PATTERNS` archive: the market and current published prediction must both match. Require >=70% validation over >=8 matches, >=2/3 success in an independent recent check over >=2 matches; show each sample's wins/tests.
> - Historically stronger research includes TOT–CHE BTTS/Over, CHE–TOT Over, AST–CRY Home Win/Over, TOT–CRY Home Win/Over/BTTS if appearing in actual next round. CRY–TOT BTTS YES remains watch-only (7/11 validation, recent 3/3); cannot be called a strong confident pick on that evidence.
> - Exclude BRE–SUN/SUN–BRE from **featured** listings because of weak recent validation; leave their historical data, market pages and backtest intact.
> - Endpoint retains authorized original `predictions`, adds `featured_predictions` and separate `research_watchlist`. Both central client Top Recommended Picks and right dashboard rail now use only featured picks, with honest empty states. No guaranteed results, calibrated probabilities, odds or new bets invented.
> - Add evidence review under `NEW_PATTERNS/TESTS/FEATURED_RECOMMENDATION_REVIEW_2026-11-17.md` and unit/API tests for exact direction, exclusions, auth gating and no unseen scores.
> 
> ## Risk
> Pure layout and research presentation changes; no signup closure, payments, balance changes, Free schedules or prediction engine changes. Only merge after green CI; verify Railway and live assets.

### [PR #41 — Refine BPV sidebar to clean, readable reference navigation](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/41)

- **Status:** MERGED; **created:** 2026-11-17T09:19:19Z; **merged:** 2026-11-17T09:21:11Z; **closed:** 2026-11-17T09:21:11Z.
- **Branch:** `feat/sidebar-readable-clean-navigation-20261117` → `main`; **merge commit:** [`130ec3ea88dc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/130ec3ea88dcae5ee5db04e8b0bde267c5c80391); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/41/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/41).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## User-requested UI refresh
> Match the reference sidebar's professional navigation proportions and typography while retaining BPV's black/emerald Stadium Neon identity and all working routes.
> 
> - Replace inconsistent Unicode symbols with local, consistent 20px accessible outline SVGs for Dashboard, My Picks Hub, Overs, Unders, BTTS, Wins, Win Proof, VIP Predictions, Admin and Sign out. No external icon font or library.
> - Medium-weight readable 15.5px nav labels, precise icon alignment, 43px touch targets on desktop and 46px on mobile, smaller balanced branding and account-tier badge.
> - Sidebar visually integrated with page rather than an isolated rounded glowing card: flat divider, subtle hover/active emerald highlight, restrained borders and shadows; simplify inner scroll so all links fit more often.
> - Retain accessible mobile drawer and user-selected theme palettes. No changes to routes, access controls, registration, Free releases, subscriptions, recommendation logic, account data or content.
> - Add regression test verifying outlines, accessibility, typography, responsive layout and existing links.
> 
> Run GitHub Actions and desktop/mobile browser checks before merge; verify Railway deployment and live site after.

### [PR #42 — Make Stadium Neon panels translucent glass, matching supplied reference](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/42)

- **Status:** MERGED; **created:** 2026-11-17T09:33:49Z; **merged:** 2026-11-17T09:36:07Z; **closed:** 2026-11-17T09:36:07Z.
- **Branch:** `feature/stadium-glass-transparency-20261117` → `main`; **merge commit:** [`422cda42cbe9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/422cda42cbe9b9065b538299b3c78b960c61be73); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/42/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/42).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## User correction
> The visual target is **transparent/frosted-glass panels** with the dark stadium scene showing through, not solid dark opaque card backgrounds. The attached implementation specification explicitly calls for an obsidian base canvas with glass-like cards, thin borders, subtle emerald glows, and the existing functional three-column app.
> 
> ## Implementation
> - Keep the existing dark stadium atmosphere and user-selected Stadium Neon theme, but replace opaque backgrounds on KPI cards, results tables, right-side featured picks/ROI rail, market panels, premium/referrals, Win Proof and sidebar with rgba gradient glass surfaces.
> - Add `backdrop-filter` blur/saturation, subtle luminous edges and restrained shadows, preserving white text and outcome-status contrast.
> - Preserve responsive legibility with slightly more opaque glass for mobile; provide fallback for browsers without backdrop filter.
> - Do not force this styling on Botanical, Midnight, Ocean, Forest, Sunset or Violet themes; no changes to theme choice storage.
> - Do not change authentication, registration, Free access, predictions, payment data, referrals or business logic.
> 
> ## Verification
> Regression test ensures glass CSS is translucent, theme-gated and responsive; verify computed visual styles in browser and CI before production merge/deploy.

### [PR #43 — Make Stadium glass visibly transparent; show actual expected round windows in EAT](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/43)

- **Status:** MERGED; **created:** 2026-11-17T10:48:02Z; **merged:** 2026-11-17T10:50:31Z; **closed:** 2026-11-17T10:50:31Z.
- **Branch:** `fix/stadium-visible-glass-round-times-20261117` → `main`; **merge commit:** [`33bb95f1d40a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/33bb95f1d40a60fef13638308abb4aaa437175c5); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/43/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/43).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Why
> User reports that Stadium Neon cards still look solid dark despite prior glass CSS and asks for expected match times on the dashboard. Screenshot shows saved selections with Season/MD but no times. Historical `estimated_target_time_eat` is generated from a hardcoded season anchor and can differ from betPawa's actual schedule.
> 
> ## Visual fix
> - Increase stadium backdrop detail (floodlight beams, emerald/cyan glows, pitch striping) and reduce the opacity of glass cards, sidebar, KPI tiles, prediction tables, Win Proof, VIP and market panels. Ensure high-contrast foreground labels.
> - Keep blurs subtle on phones, allow reduced-transparency opt-out. Stadium changes are **opt-in to Stadium Neon only**; other themes unaffected.
> - Serve theme/CSS/JS assets with revalidation rather than allowing stale cached design to remain for 5 minutes after deployment.
> 
> ## Source-driven expected times
> - Read exact `tradingTime.start/end` from the source **round metadata**, normalize to ISO UTC in `prediction_context()` and propagate through read-only recommendations and market responses, including Free market response.
> - Store the round timestamps on future saved selection batches through additive `round_open_utc`/`round_close_utc` columns. Old balances, predictions, and users unaffected; prior source-confirmed times preserved when saving again without fresh timestamps.
> - Display 'Expected play (EAT)' as source round window in dashboard saved picks, right-side research picks, `/client/picks`, and market pages. Dates formatted in Africa/Kampala, source time window explicitly not asserted as the individual game's exact kickoff.
> - Old selections without source time visibly show 'Model estimate' or 'Not available' instead of falsely calling the historical model anchor a verified kickoff time.
> 
> ## Verification
> New automated tests cover synthetic timezone conversion, DB persistence, legacy estimate labeling, browser JS syntax, no cookie leaks, and responsive glass CSS. Run CI and browser computed-style checks before merge; verify live Railway deployment and assets after.


## 2026-11-20 (PR creation date, UTC)

### [PR #44 — Verify live virtual season and separate old picks from owner's requested H2H research](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/44)

- **Status:** MERGED; **created:** 2026-11-20T15:57:03Z; **merged:** 2026-11-20T15:59:06Z; **closed:** 2026-11-20T15:59:06Z.
- **Branch:** `fix/live-seasons-history-and-curated-h2h-20261120` → `main`; **merge commit:** [`287e537dda76`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/287e537dda767057e4dc51b2f1d1bb6c036320f6); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/44/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/44).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## User-reported bug
> Dashboard previously showed saved season 139474/139475 selections in the central table while the official betPawa source had advanced to season 139503. Those records belong in My Picks Hub, not a current-live view. User also explicitly requested TOT–CHE, CHE–TOT, TOT–CRY, CRY–TOT and AST–CRY market-specific H2H patterns, excluding BRE–SUN.
> 
> ## Official source verification
> Checked the actual public betPawa `/api/sportsbook/virtual/v2/seasons/list/actual` feed at 2026-11-20 15:46 UTC: season 139503 active MD28 (15:45–15:50 UTC), next MD29 (15:50–15:55 UTC), season 139502 completed, season 139504 future.
> 
> ## Changes
> - New `/api/virtual/season-status` from the existing direct source catalog (signed-in; no selections/odds returned). Resolves active/current season and round by UTC `tradingTime`, never largest season ID or saved-pick history. If source unavailable, status is unavailable rather than falsely live.
> - Dashboard header now displays verified source season/MD and EAT active/next round windows. Poll season state once per minute and refresh heavier selection requests only when active/next round IDs change.
> - Dashboard central table now shows only pending saved selections from the **actual current season** whose source round-close time is still in the future. All older/won/lost selections remain intact under My Picks Hub; lifetime summary stats remain historical and labeled as such.
> - Current-round featured picks must match the official current or next source **round ID**, matching season/MD and future close time. Expired or mismatched model selections cannot be labeled live. The source API `/api/recommended-picks` now includes its target round ID.
> - Reviewed H2H historical catalog is available separately in the right rail, with market-specific validation counts for TOT–CHE, CHE–TOT, TOT–CRY, AST–CRY and CRY–TOT watch-only. BRE–SUN and SUN–BRE remain excluded. Historical catalog cards are labeled `Not currently scheduled`, never copied as live picks. No future fixture fabricated.
> 
> ## Safety
> No changes to odds, prediction algorithms, bet placement, account data, historical grade/outcome records, subscriptions, signup, Free Access configuration, or theme choice. Tests for current feed resolution, auth, archived research, and frontend live-safety checks; require green CI + browser verification before merge/deploy.


## 2026-11-21 (PR creation date, UTC)

### [PR #45 — Add experimental Double Chance 12 / 1X odds-band research to VIP dashboard](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/45)

- **Status:** MERGED; **created:** 2026-11-21T06:53:34Z; **merged:** 2026-11-21T06:54:38Z; **closed:** 2026-11-21T06:54:38Z.
- **Branch:** `feature/bpv-double-chance-research-20261121` → `main`; **merge commit:** [`099778f1ea9f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/099778f1ea9f09b081cf0b4d1c74a023b1b6cf76); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/45/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/45).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Adds VIP-only read-only experimental DC 12 / 1X research candidates to the next-round dashboard. Uses a complete, unsuspended 1X/X2/12 bookmaker odds vector and correct fair-mass-two de-vig, filters 65%–80%, and suppresses quotes after trading close. Historical E011 rates and **negative** ROI shown honestly. Does not change existing picks, subscriptions, client balances, databases, the E011 freeze, or live bet placement. Includes conservative failure tests. Please do not present as profitable predictions.

### [PR #46 — Replace WINS with 1X2 and track qualifying 12 / 1X Double Chance picks](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/46)

- **Status:** MERGED; **created:** 2026-11-21T07:35:49Z; **merged:** 2026-11-21T07:37:48Z; **closed:** 2026-11-21T07:37:48Z.
- **Branch:** `feature/bpv-1x2-double-chance-market-20261121` → `main`; **merge commit:** [`17495fbae4a7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/17495fbae4a716581957cfd1a4683b484c46929b); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/46/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/46).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Renames the client WINS market to 1X2 (canonical /client/1x2), keeps legacy URL and historical data compatible, and adds the E011 12 and 1X selections to the actual market signal counter and saveable My Picks history. Users can review 1/X/2 and 1X/X2/12 labels on one screen, while the sportsbook 1X2 and Double Chance markets remain distinct. E011 candidates require complete, valid, unsuspended, open-window bookmaker DC quotes and the frozen 65–80% de-vig filter; ROI is not a screening gate. No fabricated X/X2 predictions. Add per-selection grading, fixtures with overlapping candidates, tests, and sidebar renames. No change to customer balances, payments, E011 freeze or collector DB.

### [PR #47 — Restore existing vertical sidebar behavior on 1X2](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/47)

- **Status:** MERGED; **created:** 2026-11-21T08:38:21Z; **merged:** 2026-11-21T08:39:46Z; **closed:** 2026-11-21T08:39:46Z.
- **Branch:** `fix/bpv-preserve-sidebar-1x2-20261121` → `main`; **merge commit:** [`ab8f171f9083`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ab8f171f9083c89093a59c37170b25f12e79b01f); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/47/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/47).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Minimal navigation-only correction: preserve the established left sidebar menu/order/icons, fix the 1X2 active-item key, and refresh the shared sidebar JavaScript URL on all client views so an old cached script cannot leave /client/1x2 on the fallback horizontal navigation. Preserve 1X2 / DC markets, result grading, research data and production balances unchanged. Includes regression check for active key and asset version.

### [PR #48 — Allow admin-controlled 1X2 during Free Access (preserve existing releases and nav)](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/48)

- **Status:** MERGED; **created:** 2026-11-21T10:32:59Z; **merged:** 2026-11-21T12:03:34Z; **closed:** 2026-11-21T12:03:34Z.
- **Branch:** `fix/free-access-1x2-market-20261121` → `main`; **merge commit:** [`3fc7af948173`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3fc7af948173ba24daef4aab03033945fc20fc65); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/48/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/48).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Scope
> - Add 1X2 to the Free Access admin market checkboxes. The internal market key remains `wins` to match the existing prediction engine.
> - Accept `1x2` from the admin API and normalize it to `wins` in storage.
> - Expose authorized 1X2 as `1x2` in the member status response so `/client/1x2` passes its access check.
> - Preserve the current 3-market defaults and all pre-existing release rows; 1X2 stays opt-in.
> - Leave all navigation and other site layout untouched.
> - Keep experimental E011 Double Chance research and private trading history VIP-only; selection of 1X2 does not auto-publish research.
> - Add regression tests for admin selection, public alias, API access and segregation.
> 
> **Development-only review**: do not merge/deploy to production until CI and staging checks pass.


## 2026-11-29 (PR creation date, UTC)

### [PR #49 — Add admin Pattern Rotation Lab for inverted high-score triggers](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/49)

- **Status:** MERGED; **created:** 2026-11-29T05:45:46Z; **merged:** 2026-11-29T06:12:11Z; **closed:** 2026-11-29T06:12:11Z.
- **Branch:** `feature/pattern-rotation-lab` → `main`; **merge commit:** [`a7fcd6ff0766`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a7fcd6ff07666ef7b17d755a36f17142e5bca372); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/49/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/49).

**Original public PR description (with payment recipient identifiers redacted where present):**

> ## Implementation
> - Add an admin-only CSV-backed Rotation Lab for highest-scoring non-draw fixtures and next-round winner/loser/both-team inversions.
> - Evaluate Overs, Unders, BTTS, 1X2 and double-chance across leagues, with deterministic tie handling and two highest-score definitions.
> - Add historical rolling-window rotation simulation that chooses rules only from preceding completed matchdays; expose per-league performance and warnings.
> - Add an admin-only endpoint, upload interface and a link within the existing Pattern Partners section; no navigation-bar changes.
> - Add tests for ties, role targeting, cross-season isolation, duplicate detection and lookahead independence.
> 
> ## Safety
> - Research only: no VIP promotion, automatic bets, odds claims, or database changes.
> - CSV is supplied by admin; live data auto-following and persistence remain future integration steps.
> - Please review/verify CI before merge or deployment.

### [PR #50 — Pattern Test: retrieve and validate seasons, current matchdays and next-round watchlist](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/50)

- **Status:** MERGED; **created:** 2026-11-29T06:32:20Z; **merged:** 2026-11-29T06:34:01Z; **closed:** 2026-11-29T06:34:01Z.
- **Branch:** `feature/pattern-test-season-validation` → `main`; **merge commit:** [`b3987dfd7ffd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b3987dfd7ffd4ae6a5fd745e0afe7a244722bd46); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/50/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/50).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Replace pooled historical summary with admin-only historical research that:
> - Discovers available past/current seasons from betPawa's real virtual-season catalog.
> - Collects missing completed rounds into the existing settled cache in a background thread, with admin progress polling.
> - Separately reports season-level qualifying hit rate (e.g. 11/13 seasons), overall historical wins, current-season performance, and last 23 eligible events.
> - Excludes incomplete historical seasons from the season-consistency denominator, discloses coverage.
> - Builds watchlists only from exact upcoming provider fixtures and the latest completed matchday, with no invented scores or bets.
> - Adds test coverage for season independence, stale results, no-recommendation fallback, winner/loser/both and position targeting.
> 
> Research-only: no client picks or payment/navigation changes. Source lookups can be incomplete; UI reports gaps and does not fabricate results.

### [PR #51 — Verify live Pattern Test history and require 3 distinct current matchdays](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/51)

- **Status:** MERGED; **created:** 2026-11-29T06:38:52Z; **merged:** 2026-11-29T06:39:49Z; **closed:** 2026-11-29T06:39:50Z.
- **Branch:** `fix/one-time-live-pattern-hunt` → `main`; **merge commit:** [`3325cbd53e8c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3325cbd53e8cc191845770ed16b77133e67771a1); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/51/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/51).

**Original public PR description (with payment recipient identifiers redacted where present):**

> - One-time production server-side historical hunt, persisting an audit report to the existing Railway volume and recording bounded progress in logs.
> - Dynamic historical season counts: no fixed 11/13 rule; any fully covered eligible source seasons may contribute.
> - Require at least 3 distinct completed source matchdays before showing a next-round research watchlist (tied triggers count only once per day).
> - Show 3/5/10/23-matchday recent performance windows in admin and add safeguards/tests.
> - No automatic client picks, odds, bets or changes to existing admin authentication/payment/navigation.
> 
> The one-time historical study launches after application startup on the BPV Railway service only and writes audit output when complete. Live source provider access remains subject to availability.

### [PR #52 — Make Pattern Test cards compact and move detail behind expansion](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/52)

- **Status:** MERGED; **created:** 2026-11-29T06:50:08Z; **merged:** 2026-11-29T06:51:25Z; **closed:** 2026-11-29T06:51:25Z.
- **Branch:** `ui/compact-pattern-test-cards` → `main`; **merge commit:** [`15220d7a8578`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/15220d7a857814090f8898d6757a5b07d8650518); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/52/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/52).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Simplify admin Pattern Test cards to league + chosen rule, past season record, current hit rate, recent hit rate, and next-round research picks. Put season-by-season evidence, matchday events, source coverage, and raw counts inside a 'View details' disclosure. Preserve API and research logic; frontend presentation only.

### [PR #53 — Compare multiple pattern markets with genuine upcoming betPawa odds](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/53)

- **Status:** MERGED; **created:** 2026-11-29T07:02:03Z; **merged:** 2026-11-29T07:03:45Z; **closed:** 2026-11-29T07:03:45Z.
- **Branch:** `feature/pattern-test-multi-market-odds` → `main`; **merge commit:** [`40efc5478420`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/40efc5478420def49702d1958dc753b3d0a9e161); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/53/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/53).

**Original public PR description (with payment recipient identifiers redacted where present):**

> For each Pattern Test next-round fixture, preserve the season-selected primary pattern and show other tested Overs, Unders, and BTTS choices with distinct past/current-season success rates. Read bookmaker decimal prices from the exact upcoming betPawa event payload only while its trading window is open. Match league and fixture exactly, reject suspended/invalid/conflicting prices and display unavailable instead of fabricating odds. Add compact choice rows and tests. No automatic bets/VIP publishing or navigation changes.

### [PR #54 — Filter weak Pattern Test markets and recognize more betPawa goal quote labels](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/54)

- **Status:** MERGED; **created:** 2026-11-29T07:07:49Z; **merged:** 2026-11-29T07:10:19Z; **closed:** 2026-11-29T07:10:19Z.
- **Branch:** `fix/pattern-test-quality-odds` → `main`; **merge commit:** [`dee0bfa492d7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dee0bfa492d7623611db5b7f3d50feb43ef682a3); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/54/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/54).

**Original public PR description (with payment recipient identifiers redacted where present):**

> - Hard-exclude markets with historical hit rate below 50%, and markets with current-season hit rate below 50%, from next-round market suggestions. Keep only sufficient sample histories.
> - Recognize additional full-time Total Goals market title/label formats (Over / Under, Goals, etc.), still exclude team/first-half/corners markets and require exact provider odds.
> - Update tests for no fabricated prices, no weak alternatives, and market-label variants. No automatic bets, VIP publishing, or navigation changes.

### [PR #55 — Add admin Pattern Test bulk publishing and live full-time O/U odds refresh](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/55)

- **Status:** MERGED; **created:** 2026-11-29T13:03:07Z; **merged:** 2026-11-29T13:05:02Z; **closed:** 2026-11-29T13:05:03Z.
- **Branch:** `feature/pattern-test-bulk-publish-live-odds` → `main`; **merge commit:** [`2772f838685e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2772f838685ee60c711084a8eefc3e126d217274); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/55/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/55).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Implements a manual Select & Publish workflow on Pattern Test. Select one market per fixture, select any number of fixtures, confirm once, and publish atomically through existing premium_pick_entries with existing VIP eligibility. Validates selections against the latest completed admin hunt and source-confirmed next-round betting window; rejects stale, altered, duplicate, expired or ineligible markets without partial publication. Adds fresh on-demand betPawa odds refresh for the exact upcoming round, recognizes goal lines in row/price specifier fields, and exposes sanitized admin-only market mapping diagnostics for missing Over/Under odds. Preserves existing BTTS parsing, source market safeguards and public navigation. Adds automated tests. No auto-publication, no bets placed.

### [PR #56 — Let Pattern Test hunt any combination of leagues and update Claude handover](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/56)

- **Status:** MERGED; **created:** 2026-11-29T15:23:03Z; **merged:** 2026-11-29T15:29:48Z; **closed:** 2026-11-29T15:29:48Z.
- **Branch:** `feature/pattern-test-multi-league-select` → `main`; **merge commit:** [`693c99e4a3f7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/693c99e4a3f79e8a6e9ba6636e50053d4d5b5607); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/56/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/56).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Replace the single-choice Pattern Test league select with seven independent checkboxes in a mobile-friendly popover, with Select all / Clear and a selection summary. Accept `league=English,Spanish,...` through the existing historical job endpoint; validate and canonicalize league subsets server-side, preserve official betPawa order and backward compatible `all`/single-league requests. Add backend and frontend regression tests. Update `CLAUDE_PROJECT_HANDOFF.md` with current progress and acceptance criteria. No changes to customer navigation, VIP publishing rules, payment settings, database schema or collector data.

### [PR #57 — Fix stale Premium Picks heading and restore cross-league result tracking](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/57)

- **Status:** MERGED; **created:** 2026-11-29T16:43:48Z; **merged:** 2026-11-29T16:50:05Z; **closed:** 2026-11-29T16:50:05Z.
- **Branch:** `fix/premium-current-date-multileague-results` → `main`; **merge commit:** [`d78f58819b22`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d78f58819b22a400320f8f8b37893d177bba03b2); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/57/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/57).

**Original public PR description (with payment recipient identifiers redacted where present):**

> - Remove the November 13 hard-coded client banner; display real published dates, league coverage and a date column, newest first.
> - Repair official settlement: use all seven leagues instead of English-only results, persist each new selection's source league and row position, and use exact league + source position when provider team names differ from abbreviated publish names.
> - Add durable, per-market settlement fields to existing SQLite Premium picks with additive migrations; preserve all existing IDs, financial/customer data and published records. Retain recent picks for 30 days rather than removing after one day.
> - Add regression tests for Spanish multi-market grading, restart persistence, and legacy rows. No changes to public navigation or payment systems.

### [PR #58 — Separate latest VIP matchday from Past Results tab](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/58)

- **Status:** MERGED; **created:** 2026-11-29T17:26:34Z; **merged:** 2026-11-29T17:27:35Z; **closed:** 2026-11-29T17:27:35Z.
- **Branch:** `feature/vip-latest-picks-history-tabs` → `main`; **merge commit:** [`4b2d261f8b44`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4b2d261f8b447d7de79f019635c3b7b8d1eb6165); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/58/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/58).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Move old VIP matchday picks out of the live shortlist into a dedicated Past Results tab. Latest Picks displays exactly the most recently published source matchday across its leagues/market choices and its official FT score and independently graded WON/LOST after settlement (stays visible through the current 24-hour window); older matchdays are accessible only via Past Results. Preserve 30-day server-side history and existing authentication, grading, market publishing and account settings. Add frontend regression checks and update CLAUDE_PROJECT_HANDOFF.md. No new database migration or navigation changes.

### [PR #59 — Fix Pattern Test 50k archive error and unify dashboard features across themes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/59)

- **Status:** MERGED; **created:** 2026-11-29T17:43:43Z; **merged:** 2026-11-29T17:45:00Z; **closed:** 2026-11-29T17:45:00Z.
- **Branch:** `fix/pattern-history-cap-unified-themes` → `main`; **merge commit:** [`4b874132630e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4b874132630e305afbecad23ad921b120d39dfd1); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/59/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/59).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Fix historical season hunt's 50,000-fixture failure without removing public analysis safety guard: normalize up to 250,000 trusted source-cache fixtures, filter to catalog-listed seasons and selected leagues first, and keep duplicate/integrity validation. Unify dashboard/sidebar, saved results/statistics, research panels and ROI calculator across all theme choices; only visuals/colors vary. Add backend/front-end regressions and update CLAUDE_PROJECT_HANDOFF.md. No database, account, payment, or publishing schema change.

### [PR #60 — Add live UI feedback, collapsible sidebar and VIP pick league labels](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/60)

- **Status:** MERGED; **created:** 2026-11-29T18:00:43Z; **merged:** 2026-11-29T18:02:32Z; **closed:** 2026-11-29T18:02:32Z.
- **Branch:** `feature/ui-feedback-collapsible-sidebar` → `main`; **merge commit:** [`757af424de27`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/757af424de276ffb5afdf722bff68a5ecdbe8827); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/60/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/60).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Make all themes responsive without changing feature access: shared palette-based hover glow, press feedback, keyboard focus indicators, animation while actual Refresh actions execute, accessible persistent desktop icon-rail sidebar with existing mobile drawer preserved. Update client, admin, market and picks manual refresh actions to use the shared stateful helper. Show the persisted league for each entry in VIP Latest Picks and Past Results. Add frontend tests and update Claude handover. No API/database/permissions/payment changes.

### [PR #61 — Replace browser popups with theme-aware dialogs and publish Premium Picks directly](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/61)

- **Status:** MERGED; **created:** 2026-11-29T18:28:25Z; **merged:** 2026-11-29T18:29:34Z; **closed:** 2026-11-29T18:29:34Z.
- **Branch:** `feature/theme-dialogs-direct-premium-publish` → `main`; **merge commit:** [`5d19dc395663`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5d19dc3956639a0b6959528a98412919fefbfe6c); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/61/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/61).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Remove the redundant native browser confirm from the explicit admin Pattern Test Publish action; retain all server-side admin/session/market/job/atomic validation. Give the Publish button a true async loading state and success/error feedback. Create accessible, theme-aware dialogs for all other frontend confirmations, notices and typed inputs (admin, client, My Picks Hub, market, and purchase), preserving explicit independent verification of payments, withdrawals, public win-proof consent, irreversible deletes and financial reversals. Cancel/Escape aborts actions and input dialogs distinguish canceled from blank responses. Add CSS for desktop/mobile/reduced motion, regression tests for no direct-publish confirmation/native browser dialogs, and update CLAUDE_PROJECT_HANDOFF.md.

### [PR #62 — Make BPV sitewide responsive with live action feedback and unified microinteractions](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/62)

- **Status:** MERGED; **created:** 2026-11-29T19:31:56Z; **merged:** 2026-11-29T19:32:50Z; **closed:** 2026-11-29T19:32:50Z.
- **Branch:** `feature/sitewide-interactive-feedback` → `main`; **merge commit:** [`8bcc706abba8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8bcc706abba87c5cdc3811017d34b24ce78e7a50); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/62/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/62).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Implement sitewide, theme-aware interactive UX without changing business behavior: shared text-only action toasts, same-origin navigation progress, responsive pointer ripples, form-field validity signals, card/table hover/selection feedback, connectivity notices and a scrolling back-to-top control. Connect toasts to real admin, client, saved-pick, market selection and VIP purchase actions. Keep existing inline feedback, server auth, payment confirmation and historical data unchanged. Honor reduced-motion and mobile layouts. Add frontend regressions and update CLAUDE_PROJECT_HANDOFF.md.

### [PR #63 — Improve BPV attachment selection feedback across themes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/63)

- **Status:** MERGED; **created:** 2026-11-29T20:00:24Z; **merged:** 2026-11-29T20:04:18Z; **closed:** 2026-11-29T20:04:18Z.
- **Branch:** `feature/bpv-file-feedback-20261129` → `main`; **merge commit:** [`b9cb03ff1d00`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b9cb03ff1d0072ed5447ce50ee50d820fae1d4d6); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/63/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/63).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Adds shared, accessible live summaries for selected file uploads (filename/count and size), clear empty state, focus-visible styling, and frontend regression coverage. This does not submit uploads, change validation limits, payment verification, backend logic, navigation, or prediction markets. Please run frontend regression/CI prior to merge and deployment.

### [PR #64 — Unify BPV typography across themes with Inter and Geist Mono](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/64)

- **Status:** MERGED; **created:** 2026-11-29T20:11:41Z; **merged:** 2026-11-29T20:12:55Z; **closed:** 2026-11-29T20:12:55Z.
- **Branch:** `feature/unified-inter-geist-typography-20261129` → `main`; **merge commit:** [`35fecb5260a1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/35fecb5260a14010a3fbbac8228a69c6d05232f9); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/64/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/64).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Standardizes the shared typography system across all existing BPV themes using Inter for headings/navigation/buttons/forms/dialogs and Geist Mono for technical identifiers, with tabular figures for odds/stats. Retains fallbacks when external fonts are unavailable. Adds frontend source regression coverage and updates CLAUDE_PROJECT_HANDOFF.md. No business logic or navigation changes. Merge/deploy after CI passes.

### [PR #65 — Make BPV homepage interactive with honest market tour and clearer plans](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/65)

- **Status:** MERGED; **created:** 2026-11-29T20:15:45Z; **merged:** 2026-11-29T20:16:47Z; **closed:** 2026-11-29T20:16:47Z.
- **Branch:** `feature/bpv-homepage-experience-20261129` → `main`; **merge commit:** [`34594b1eb914`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/34594b1eb914f8552f1c40497417e7aca877c127); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/65/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/65).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Replaces the non-interactive hero market illustration with a keyboard-accessible market tour using explicit illustrative descriptions (no fabricated data); formats existing pricing into responsive readable cards; hides an empty Win Proof track while retaining an honest empty state; adds reduced-motion styling, frontend regression coverage, and updates Claude project handover. Preserves actual prices, admin navigation, authenticated functionality, payouts, payments and prediction algorithms. Deploy after CI passes.

### [PR #66 — Improve client account navigation and subscription access](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/66)

- **Status:** MERGED; **created:** 2026-11-29T20:25:43Z; **merged:** 2026-11-29T20:28:14Z; **closed:** 2026-11-29T20:28:14Z.
- **Branch:** `feature/account-menu-subscription-shortcut-20261129` → `main`; **merge commit:** [`94c1da72aa06`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/94c1da72aa06ba0382d0b4d1faae2672ee4a21f9); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/66/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/66).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Implements Fahad's straightforward UX feedback: replace prominent client Sign Out with a shared bottom-sidebar My Account disclosure (Profile & security, My subscription, Appearance & themes, guarded Sign Out), and add an above-the-fold Manage Subscription shortcut on the existing membership card. Works across client/market/picks navigation and themes, retains mobile/keyboard behavior, uses existing URLs and logout API, and preserves financial and prediction logic. Adds tests and updates CLAUDE_PROJECT_HANDOFF.md. Deploy after CI succeeds.

### [PR #67 — Show personal dashboard and membership before performance analytics](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/67)

- **Status:** MERGED; **created:** 2026-11-29T20:42:48Z; **merged:** 2026-11-29T20:43:48Z; **closed:** 2026-11-29T20:43:48Z.
- **Branch:** `feature/dashboard-first-personal-language-20261129` → `main`; **merge commit:** [`1117fc9a0a4a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1117fc9a0a4a1f03cf2b9007a62b4402d7b553e5); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/67/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/67).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Fixes the mobile ordering reported by a signed-in member: the shared overview previously used main.prepend(), putting Client Wins & Graded Picks ahead of the user's personal dashboard. On /client, place performance overview directly after the existing membership card; call it My Picks & Performance and rename Client workspace to My workspace. Preserve real stats, account roles, membership, markets, payments, and navigation. Refresh shared dashboard assets, add tests, and update CLAUDE_PROJECT_HANDOFF.md. Deploy only after CI passes.

### [PR #68 — Float My Account menu above avatar with theme-aware pointer](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/68)

- **Status:** MERGED; **created:** 2026-11-29T21:27:25Z; **merged:** 2026-11-29T21:28:24Z; **closed:** 2026-11-29T21:28:25Z.
- **Branch:** `feature/floating-account-menu-20261130` → `main`; **merge commit:** [`c5554eb74eea`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c5554eb74eea9d38932f6b3091ca8fbc6d09c706); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/68/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/68).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Implements approved account-menu redesign: account avatar/name/status trigger without chevron, anchored floating option card with theme-colored pointer, smart above/below viewport placement, local iconography, outside/Escape dismissal and reduced-motion support. Portals options outside clipped sidebar while preserving native details/summary, auth/logout endpoints and permissions. Cache refresh, regression coverage, and CLAUDE_PROJECT_HANDOFF.md updated. Merge and deploy only after CI succeeds.


## 2026-11-30 (PR creation date, UTC)

### [PR #69 — Add season-only evidence-based odds anomaly warnings to Pattern Test](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/69)

- **Status:** MERGED; **created:** 2026-11-30T03:58:47Z; **merged:** 2026-11-30T04:01:13Z; **closed:** 2026-11-30T04:01:13Z.
- **Branch:** `feature/season-odds-monitor-20261130` → `main`; **merge commit:** [`8e50ecff77c4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8e50ecff77c4a94ab38ffd0acea5ea1ef9ee0613); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/69/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/69).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Research-only Phase 1 of BPV Pattern Regime Monitoring. Store genuine Pattern Test odds quotes for the current virtual season in existing Railway SQLite, deduplicated by league/market/rule/matchday/fixture; learn from all earlier observed matchdays of THIS season (not yesterday alone). Flag exceptionally HIGH upward price departures as non-blocking Red Folder warnings while retaining every qualifying match; downward moves are stored but do not trigger Red Folder. Adds CI regression tests and updates CLAUDE_PROJECT_HANDOFF.md with user decisions and Railway trial-capacity audit. Does NOT enable continuous Selenium polling, automatically switch Overs/Unders/BTTS engines or claim a shift has been prospectively validated. Future changes require cost measurements, safe collector design and forward evaluation. Final PR head 9e8678b29bf1a46174a134466ede45cc2bdf955e passed Predictor Tests run #658.

### [PR #70 — Prepare shared background matchday predictions, keep Check buttons and auto VIP shortlist](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/70)

- **Status:** MERGED; **created:** 2026-11-30T04:25:18Z; **merged:** 2026-11-30T04:28:59Z; **closed:** 2026-11-30T04:28:59Z.
- **Branch:** `feature/shared-background-predictions-20261130` → `main`; **merge commit:** [`71aa66698a08`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/71aa66698a08d0de953badb7b95ee294929f4c0c); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/70/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/70).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Use one capped background collector with existing Railway service/SQLite volume to prepare reusable current-round snapshots. Authenticated market Check buttons remain interactive and retrieve prepared results without per-user bookmaker fetches; expired/unready rounds return a real Updating matchday message. The VIP Recommended Picks panel automatically reads the same snapshot and retains strict historically screened ranking with denominators. Preserve existing Free/VIP gates, user My Combo selections, current rule engines, 1X2/DC research separation and admin-curated premium publisher. No separate browser service/Neon migration. Includes tests and updates CLAUDE_PROJECT_HANDOFF.md. This release does not yet automate prospective pattern-shift validation or replace Overs/Unders/BTTS engines.

### [PR #71 — Fix prepared matchday rollover gaps and hide non-qualifying market fixtures](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/71)

- **Status:** MERGED; **created:** 2026-11-30T04:48:37Z; **merged:** 2026-11-30T04:49:59Z; **closed:** 2026-11-30T04:49:59Z.
- **Branch:** `fix/matchday-rollover-and-qualified-fixtures-20261130` → `main`; **merge commit:** [`335eb341ef07`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/335eb341ef07380a97605fd6a7acfdd1cd546278); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/71/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/71).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Fixes real screenshots and live Railway 503 logs from 30 Nov: the background worker slept for a fixed 300 seconds even when the prepared round expired sooner. Schedule the next shared refresh at the verified round-close boundary (+2s); bounded retries if provider is unavailable, without creating new per-user data fetches. On Overs/Unders/BTTS/1X2 show only fixtures having matching qualifying selections; remove empty non-qualifying fixture cards. Clear the old round's visible stats and selections on a failed Check instead of displaying stale results below Updating matchday. Preserve user history, Free/VIP gates and manual admin Premium Picks. Regression tests and CLAUDE_PROJECT_HANDOFF.md updated. Deploy after green CI.

### [PR #72 — Add isolated Windows BPV Local fallback with app launcher and backups](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/72)

- **Status:** MERGED; **created:** 2026-11-30T04:53:48Z; **merged:** 2026-11-30T04:54:56Z; **closed:** 2026-11-30T04:54:56Z.
- **Branch:** `local-fallback-windows` → `main`; **merge commit:** [`7f43a46a4caf`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7f43a46a4caf90000e9589b89dc0683be4e49d31); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/72/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/72).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Adds an explicitly isolated Windows local-hosting contingency for BPV without changing production Railway configuration. Safe double-click Start/Stop batch files, PowerShell Python virtualenv/bootstrap, Chrome app-style window and desktop shortcut, loopback-only port 8010, independent private SQLite DB/logs, consistent SQLite backup, exhaustive LOCAL_FALLBACK_README.md, .gitignore and static regression tests. Does NOT import production customer accounts, balances, or billing data; no public internet exposure or Railway changes. CLAUDE_PROJECT_HANDOFF.md updated with actual $1.36 trial balance/12 days from screenshot and Railway Hobby $5 credit risk. Maintain local-fallback-windows branch as stable fallback. CI and Windows launcher manual verification required.

### [PR #73 — Observe Pattern Test forward results and progressively replace validated markets](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/73)

- **Status:** MERGED; **created:** 2026-11-30T05:14:23Z; **merged:** 2026-11-30T05:17:27Z; **closed:** 2026-11-30T05:17:27Z.
- **Branch:** `feature/adaptive-pattern-forward-pipeline-20261130` → `main`; **merge commit:** [`2b5c1cb124a1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2b5c1cb124a1d6364add1ee150753c1bf74261c0); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/73/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/73).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Implements first evidence-gated migration from old Overs/Unders/BTTS to seasonal Pattern Test: share the existing producer and provider cache, persist all live future candidates BEFORE settlement in season-only SQLite; prospectively grade future outcomes by trigger group; track qualifying-selection surges and exceptional upward current-season odds departures; attach Red Folder warnings but never hide matches. Freeze regime by league/category and replace only after >=12 genuinely prospective events over >=5 settled matchdays at >=60%, with independent subsequent validation for a challenger. Until then keep legacy selections and disclose the learning state (1X2/DC unchanged). Auto-VIP shortlist can feature forward-supported selections. Hide the useless empty H2H side rail and empty model VIP panels. Include Git-free PowerShell ZIP installation instructions, tests and updated Claude handover. No claims of guaranteed win rates; all production accounts, subscriptions and ledgers preserved.

### [PR #74 — Fix BPV Local startup when Windows py launcher targets missing Python 3.13t](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/74)

- **Status:** MERGED; **created:** 2026-11-30T05:32:15Z; **merged:** 2026-11-30T05:33:03Z; **closed:** 2026-11-30T05:33:03Z.
- **Branch:** `fix/local-python-runtime-probe-20261130` → `main`; **merge commit:** [`de96cc9b33e4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/de96cc9b33e4f1180b37d6a560020292ffa715e4); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/74/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/74).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Fixes actual Windows PowerShell 5.1 report: Git-free ZIP successfully installed but START_BPV_LOCAL.bat calls `py -3`, which targets deleted D:\Python\python3.13t.exe. Probe executable, valid Python version, and regular non-free-threaded CPython before choosing a launcher; try valid 3.12/3.11/3.13 and python.exe paths, skip stale registrations and aliases. Recover only the incomplete `.venv-bpv-local` (never touch `.local-bpv` accounts, database, backups, or Railway). Document one-command Git-free launcher patch on existing ZIP installation and Python install fallback; regression checks and CLAUDE_PROJECT_HANDOFF.md updated. Keep Railway production otherwise unchanged. Merge after green CI, then fast-forward `local-fallback-windows` to validated commit for raw-file recovery.

### [PR #75 — Make Pattern Test the exclusive source for Overs, Unders and BTTS](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/75)

- **Status:** MERGED; **created:** 2026-11-30T05:51:43Z; **merged:** 2026-11-30T05:54:52Z; **closed:** 2026-11-30T05:54:52Z.
- **Branch:** `fix/pattern-test-exclusive-markets-20261130` → `main`; **merge commit:** [`edf50ea4812c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/edf50ea4812ce78519bee8b8924deec38de13e08); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/75/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/75).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Corrects the user-reported mismatch: PR #73 still displayed original Pattern 1/2 Over 2.5 rates in client markets, despite the agreed Pattern Test replacement. `adaptive_market_engine.advance` now strips legacy Overs, Unders and BTTS in ALL states, including no current source and no prospectively qualified candidate. Frozen current-season Pattern Test selections are displayed as clearly marked OBSERVATION_ONLY research with season observations and actual forward wins/tests (no false confidence); only independently forward-supported regimes are marked validated. No legacy market fallback even when the adaptive collector errors; separate 1X2/DC remain unchanged. Market UI titles and copy reflect observed vs supported status, no default ranking by legacy rates. Regression coverage updated. `CLAUDE_PROJECT_HANDOFF.md` section 34 documents the final agreed contract. User VIP manually published picks/history and all accounts remain unchanged. Merge after CI and verify Railway deployment.

### [PR #76 — Fix empty client Pattern Test markets by sharing admin's historical-season selector](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/76)

- **Status:** MERGED; **created:** 2026-11-30T06:25:01Z; **merged:** 2026-11-30T06:27:33Z; **closed:** 2026-11-30T06:27:33Z.
- **Branch:** `fix/adaptive-admin-candidate-parity-20261130` → `main`; **merge commit:** [`0fee1d86f137`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0fee1d86f13798ba849305b0efb4e8790918b90f); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/76/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/76).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Resolve real production mismatch: Admin Pattern Test season 139585 MD6 finds historical-season-based qualifying fixtures, but client Overs/BTTS return 0 because adaptive worker selects roles using ONLY current-season min 8 outcomes. The shared background collector now reuses the exact active MD/round admin report when available, or the same `season_report` selector from already cached settled historical rounds with required contiguous coverage, exact current source fixture counts, and current verified upcoming matches. It still makes no new provider calls. All admin selections must match actual next-round watchlist role/market/fixture/position. Freeze each selected regime before evaluating subsequent forward trials. Keep observation-only warnings, 1X2/DC, user data, manually published premium picks, and Pattern Test-exclusive goal/BTTS categories. Add tests including early-season admin-versus-client parity and prevent forged fixtures. Update CLAUDE_PROJECT_HANDOFF.md. Merge only after CI, verify Railway live deployment.

### [PR #77 — Log safe background Pattern Test candidate counts for production verification](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/77)

- **Status:** MERGED; **created:** 2026-11-30T06:29:30Z; **merged:** 2026-11-30T06:31:14Z; **closed:** 2026-11-30T06:31:14Z.
- **Branch:** `fix/pattern-test-collector-observability-20261130` → `main`; **merge commit:** [`a73fbb7e001d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a73fbb7e001dac1d82c0f9b0d5dd4c53fbc065ac); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/77/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/77).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Adds one bounded, privacy-safe diagnostic after each actual prepared snapshot: verified season/next matchday, exact Pattern Test report source, number of admin candidate selections, counts in Overs/Unders/BTTS. Necessary to verify #76's admin/client parity in Railway, since /api/status alone only demonstrates server health and user Check routes are authenticated. No user data, odds, fixture names, passwords or balances logged. No external polling/service/billing changes; tests and Claude handover updated.

### [PR #78 — Hide internal Pattern Test statistics and show current VIP selections before past results](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/78)

- **Status:** MERGED; **created:** 2026-11-30T06:47:14Z; **merged:** 2026-11-30T06:48:13Z; **closed:** 2026-11-30T06:48:13Z.
- **Branch:** `fix/vip-live-research-and-clear-status-20261130` → `main`; **merge commit:** [`899e6bd4efa0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/899e6bd4efa0b49e87e4ed94c9fd0eef39100a43); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/78/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/78).

**Original public PR description (with payment recipient identifiers redacted where present):**

> User-facing cleanup after screenshots: remove yellow prospective 3/4 ratios, current-season training counts, 'Pattern Test' branding and monitoring banner from Overs/Unders/BTTS while keeping monitoring and forward validation privately in backend. Only genuinely triggered Red Folder odds/selection-count warnings appear as short Market alerts, and picks retain fixture/market + normal selection action. Make VIP dashboard show an automatically refreshed, current source-backed Market Watch at top; manually published older entries remain separately under Published Picks & Results and move to Past Results after their matchday ends (10-minute grace). Sidebar VIP goes to current watch, prior archive anchor still supported. Same default admin hunt settings (7 leagues, total goals, all ties); no second provider polling, auto-publishing, fabricated confidence figures, or data changes. Updated frontend regression tests and CLAUDE_PROJECT_HANDOFF.md. Merge after CI and verify Railway.

### [PR #79 — Display current-season win rates and verified recorded odds in BPV markets](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/79)

- **Status:** MERGED; **created:** 2026-11-30T06:59:27Z; **merged:** 2026-11-30T07:02:05Z; **closed:** 2026-11-30T07:02:05Z.
- **Branch:** `feature/current-season-rates-and-verified-odds-20261130` → `main`; **merge commit:** [`7a35f4fd1c28`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7a35f4fd1c28b2fb1f9e2d3bc102da5ea3d7c026); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/79/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/79).

**Original public PR description (with payment recipient identifiers redacted where present):**

> User-requested enhancement from real screenshots: show CURRENT-SEASON descriptive hit-rate percentages (not historical or prospective validation stats) in Overs, Unders, BTTS cards and VIP Market Watch; recover exact-source recorded betPawa 2dp bookmaker prices already acquired by shared background collector rather than dropping them in the odds monitor; show 'Odds unavailable' when suspended, missing, ambiguous or source cache stale and never invent prices. Increase fresh cache threshold 30→240 seconds within same 5-minute verified round to allow season report processing, no extra scraping or per-user provider calls. Fix uncolored selection text with scoped theme-aware market CSS. Keep forward study internal, preserve real Red Folder warnings, 1X2/DC, payment/accounts, VIP records, tests and Claude project handover. Price is identified as RECORDed at preparation and may change before betting closes, not continuously streamed.

### [PR #80 — Add VIP picks straight to My Combo with exact market-specific Red Folder details](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/80)

- **Status:** MERGED; **created:** 2026-11-30T07:24:33Z; **merged:** 2026-11-30T07:27:17Z; **closed:** 2026-11-30T07:27:17Z.
- **Branch:** `feature/vip-direct-combo-market-alert-details-20261130` → `main`; **merge commit:** [`d14f9b66ea31`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d14f9b66ea318dbd5170140bc750fd897ccbcf49); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/80/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/80).

**Original public PR description (with payment recipient identifiers redacted where present):**

> VIP Market Watch now lets an eligible member add/remove each verified upcoming fixture-market to their existing My Combo with a one-click accessible toggle (no redirect to Overs/BTTS). Uses verified unexpired shared snapshot, exact season/MD/round ID/fixture/market validation, origin protection, SQLite atomic/upsert, no other-user data or graded-row mutation, and existing Picks Hub ledger. Free users remain read-only. Red Folder warning moved inside its OWN affected market chip (Under 3.5 vs Over 2.5 vs BTTS), with optional expanded detail based strictly on recorded same-season odds high / qualifying-selection surge. No invented price or guarantee. Maintains all themes, testing and updated CLAUDE_PROJECT_HANDOFF.md section 38. Merge after green CI; verify Railway exact deployment and sync local fallback.

### [PR #81 — Complete BPV High/Moderate Risk, pattern-shift, recovery and verified-alternative monitoring](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/81)

- **Status:** MERGED; **created:** 2026-11-30T08:24:33Z; **merged:** 2026-11-30T08:26:43Z; **closed:** 2026-11-30T08:26:43Z.
- **Branch:** `feature/season-risk-lifecycle-20261130` → `main`; **merge commit:** [`b294ba1fa9d1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b294ba1fa9d1fd3b21618a34c8d733a51ac3c243); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/81/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/81).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Implements the remainder of the owner-approved seasonal Pattern Test warning lifecycle, using ONLY real settled current-season outcomes and existing same-round quote anomalies. SQLite state per season/league/role/market: High Alert from true odds/selection-count anomaly; following matchdays Moderate Risk; possible deterioration based on genuine pre/post alert windows; recovery when later observed performance supports it; and independent challenger discovery/freeze + 12 newly observed forward trigger groups across >=5 later matchdays before forward-verification (never use discovery outcomes to validate their own replacement). Verified alternative appears only if matched to actual next-round fixture, incumbent never hidden. Current-matchday alert idempotent. Attractive theme-aware expandable, market-specific red/amber/info/green details on VIP watch and category pages; evidence-only numerical odds/count comparisons, no fake stats or customer-facing internal forward ratios. No new bookmaker polling, Neon service, or user data changes. Includes dedicated regression tests + section 39 of CLAUDE_PROJECT_HANDOFF.md. Merge only when CI passes, then verify Railway and sync local fallback.

### [PR #82 — Add reusable, source-verified Live Matchday Status Bar across BPV](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/82)

- **Status:** MERGED; **created:** 2026-11-30T10:52:46Z; **merged:** 2026-11-30T10:55:20Z; **closed:** 2026-11-30T10:55:20Z.
- **Branch:** `feature/unified-live-matchday-status-bar-20261130` → `main`; **merge commit:** [`bca29e91c0aa`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bca29e91c0aaf3324c46490f7549408629e30eb5); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/82/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/82).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Replace the oversized plaintext virtual season information with one compact, reusable theme-aware 5-zone status bar on Dashboard, My Picks Hub, Overs, Unders, BTTS, 1X2 and VIP Predictions. Shows genuine official provider feed status (fresh green, stale amber, unavailable red), season, playing matchday and its actual EAT source round window, next MD/source window, and last ACTUAL successful provider verification with shield-check icon. Compact background, 12px border radius, dividers, hover/focus tooltips, subtle pulse, elapsed round progress, reduced-motion and container-query responsive two-column reflow even if sidebar is pinned or expanded. All pages share one JS implementation and status snapshot; no duplicate browser season polling, expensive account research refetch only on verified round change. Add 15s synchronized server catalog cache to avoid one provider fetch per user and preserve real verified_at_utc across cache hits. Do not alter prediction logic, VIP, permissions, payments or combos. Includes source/JS/backend cache regression tests and CLAUDE_PROJECT_HANDOFF.md section 40. Merge only after green CI, verify Railway exact SHA & replicas, sync Windows fallback branch.

### [PR #83 — Clarify owner-submitted Win Proof gallery provenance](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/83)

- **Status:** MERGED; **created:** 2026-11-30T12:12:00Z; **merged:** 2026-11-30T12:14:37Z; **closed:** 2026-11-30T12:14:37Z.
- **Branch:** `fix/winproof-honest-owner-attribution-20261130` → `main`; **merge commit:** [`6405758967a7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6405758967a796e69244305f9f1d429003c89058); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/83/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/83).

**Original public PR description (with payment recipient identifiers redacted where present):**

> When the administrator uploads an archive of owner-provided authentic betting receipts, public captions and admin import dialog now accurately say 'Owner-submitted betting result' rather than implying the results belong to unrelated community members. Direct user submissions still use their own username and explicit consent. Public gallery discloses screenshots are not independent proof of payouts; no altered or generated screenshots are seeded. CLAUDE_PROJECT_HANDOFF.md section 41 documents source integrity and the reviewed upload process. This PR does not upload any images or bypass the owner/admin reviewed ZIP import.

### [PR #84 — Make Win Proof scroll with two images and display true approved count](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/84)

- **Status:** MERGED; **created:** 2026-11-30T12:34:43Z; **merged:** 2026-11-30T12:39:03Z; **closed:** 2026-11-30T12:39:03Z.
- **Branch:** `fix/winproof-motion-and-attribution-20261130` → `main`; **merge commit:** [`7205878462bd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7205878462bda1cfdb2e9a97c7ca11b89db3bb34); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/84/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/84).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Fix regression seen in owner's production screenshot: gallery only animates for >=3 images, despite 2 approved; new marquee repeats actual cards enough to fill width and seamlessly scrolls even 1–2 screenshots. Responsive ResizeObserver, reduced-motion support, no initial empty-state flash, actual approved screenshot count in public API and homepage badge. Preserve all original screenshot contents/approval. Add additive per-file ZIP-image contributor handle mapping for *confirmed* WhatsApp sources @king/@unknown/@notorious (no stake-based invention), differentiate owner/member/WhatsApp types in API and captions, keep originals attributed unless explicitly mapped by admin, maintain admin/permission/redaction workflow. Regression tests and CLAUDE_PROJECT_HANDOFF.md section 42. No image upload claimed; reviewed archive still requires signed-in administrator import.

### [PR #85 — Fix Win Proof owner attribution in admin instructions and homepage cards](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/85)

- **Status:** CLOSED WITHOUT MERGE; **created:** 2026-11-30T12:39:15Z; **merged:** not merged; **closed:** 2026-11-30T13:10:39Z.
- **Branch:** `fix/winproof-owner-labels-20261130` → `main`; **merge commit:** none; **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/85/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/85).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Superseded by already-merged PR #84 and subsequent main changes. Main now has more precise source_type-aware attribution (owner / WhatsApp contributor / member) and corrected ZIP import instructions, as well as better 1–2-image scrolling. This outdated patch conflicts with main and must not replace newer functionality. Closed without merging.

### [PR #86 — Hide owner screenshot captions while keeping contributor credit](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/86)

- **Status:** MERGED; **created:** 2026-11-30T13:20:21Z; **merged:** 2026-11-30T13:20:27Z; **closed:** 2026-11-30T13:20:27Z.
- **Branch:** `fix/winproof-hide-owner-card-caption-20261130` → `main`; **merge commit:** [`5ae4e5f417ce`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5ae4e5f417cebb32a5d048440f96d65a88c6ae46); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/86/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/86).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Gallery-only display adjustment: owner-origin screenshots no longer show an 'Owner submitted' label or per-card caption; actual member and confirmed WhatsApp contributor screenshots still show their names and contributor labels. Preserve source_type and captions in the API/database, plus global disclosure and the existing seamless responsive marquee. No changes to uploaded images, moderation, navigation, or payments.

### [PR #87 — Animate four performance cards with theme-aware flowing and orbit borders](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/87)

- **Status:** MERGED; **created:** 2026-11-30T13:23:08Z; **merged:** 2026-11-30T13:23:24Z; **closed:** 2026-11-30T13:23:24Z.
- **Branch:** `feat/bpv-stat-border-motion-20261130` → `main`; **merge commit:** [`9e5b0861081f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9e5b0861081f79d9b276efa73502df8a9d5952ef); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/87/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/87).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Adds subtle, theme-inherited flowing bottom-edge animation (5s) to the four existing stadium performance cards and a 2.6s clockwise perimeter highlight on hover, with a 4px lift, soft shadow, and touch pressed state. Uses pseudo-elements and CSS masking, preserving content, card grid, padding and navigation layout. IntersectionObserver + document visibility pause offscreen/background animation; respects reduced motion. After successful API response, only genuine changed values (not initial placeholder hydration) receive a brief pulse. Adds focused regression tests. No changes to bet grading, payout calculations, odds, user data, routing or sidebar.

### [PR #88 — Publish independent BPV site-control challenge for Claude security review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/88)

- **Status:** MERGED; **created:** 2026-11-30T14:08:32Z; **merged:** 2026-11-30T14:09:38Z; **closed:** 2026-11-30T14:09:38Z.
- **Branch:** `security/claude-ownership-verification-20261130` → `main`; **merge commit:** [`86748e93379f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/86748e93379f03271a4dd2dfbbae1e4e2d4c696b); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/88/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/88).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Adds /.well-known/bpv-ownership.txt with a public, non-secret site control challenge, served as text/plain with cache revalidation and nosniff. Does not expose secrets, modify authentication, or authorize intrusive testing. Includes route test and CLAUDE_PROJECT_HANDOFF.md section 41 documenting appropriate independent verification and scope limitations. Merge after CI passes and verify the exact public HTTPS URL before giving the challenge to the reviewer.

### [PR #89 — Harden BPV security headers, cross-origin writes and PDF proof validation](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/89)

- **Status:** MERGED; **created:** 2026-11-30T14:31:42Z; **merged:** 2026-11-30T14:32:53Z; **closed:** 2026-11-30T14:32:53Z.
- **Branch:** `security/headers-origin-upload-review-20261130` → `main`; **merge commit:** [`2c56af4490da`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2c56af4490da3597cf83bfcf1d16dae1e4c9cbd7); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/89/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/89).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Safely address confirmed security-hardening gaps without changing admin username or password. Add global anti-framing, nosniff, Referrer, Permissions, cautious HSTS, enforced frame-ancestors/object-src/base-uri and REPORT-ONLY full CSP (avoid breaking inline JS/themes). Apply existing Origin/Referer/Sec-Fetch-Site verification centrally across POST/PUT/PATCH/DELETE, anchored to canonical PREDICTOR_PUBLIC_BASE_URL. Harden PDFs with basic header/trailer and active action rejection, preserve admin-only download, all existing image upload behavior. Includes new regression suite and section 42 of Claude handover. Railway bypass verified: Cloudflare proxied custom domain and separate generated Railway hostname; remove generated hostname only AFTER successful deploy, preserving custom domain and volume. Run full CI then merge, monitor Railway and sync Windows fallback.

### [PR #90 — Feature four real community Win Proof screenshots beneath homepage marquee](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/90)

- **Status:** MERGED; **created:** 2026-11-30T14:52:37Z; **merged:** 2026-11-30T14:53:49Z; **closed:** 2026-11-30T14:53:49Z.
- **Branch:** `feature/community-win-proof-highlights-20261130` → `main`; **merge commit:** [`3506b519be86`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3506b519be864a964a77424f1def53bd9c45908e); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/90/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/90).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Keep the original moving Win Proof marquee, but add a larger, visible responsive row of up to FOUR latest approved community screenshots directly beneath it. New moderator approvals automatically replace older highlighted screenshots; cards refresh in place every 90s without resetting marquee animation. Community entries come only from genuine member uploads or separately confirmed WhatsApp contributors, never from the owner's imported screenshots. Prefer distinct contributors; exclude pending/rejected and inactive accounts. Show actual approved captions only, linked to the sanitized images; no fabricated wins/balances/profiles. Hidden when no actual community items. Theme-aware colors, reduced-motion, desktop/mobile grids. Tested and documented in CLAUDE_PROJECT_HANDOFF.md section 43. Merge only after CI then verify Railway and sync local fallback.

### [PR #91 — Fix admin Pattern Test High Alert wording and vertically collapsed odds warning](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/91)

- **Status:** MERGED; **created:** 2026-11-30T16:35:48Z; **merged:** 2026-11-30T16:36:51Z; **closed:** 2026-11-30T16:36:51Z.
- **Branch:** `fix/admin-odds-warning-layout-20261130` → `main`; **merge commit:** [`c47b5d90cd7c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c47b5d90cd7c8431f293ce1945a66534781dc830); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/91/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/91).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Fix the screenshot-reported nearly one-letter-per-line red odds warning in Admin → Pattern Test publish cards. Cause: warning span appended inside the four-column checkbox label auto-grid column. Render a compact, independent, accessible <details> immediately after the market row, not nested inside the publication checkbox label. Use user-friendly 'High Alert · Unusual odds increase · Details', plain-English explanation, actual earlier observed range and current recorded odds only when present, actual observed matchday count and clear uncertainty note. Follow existing theme variables; responsive 2-column metric layout. The market odds monitoring and publication checkbox behavior are unchanged. Include regression test and CLAUDE_PROJECT_HANDOFF.md section 44. Merge only after passing tests; verify Railway and sync local fallback.

### [PR #92 — Keep Admin Win Proof manageable with compact paginated moderation queue](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/92)

- **Status:** MERGED; **created:** 2026-11-30T17:24:13Z; **merged:** 2026-11-30T17:26:56Z; **closed:** 2026-11-30T17:26:56Z.
- **Branch:** `feature/admin-win-proof-review-queue-20261130` → `main`; **merge commit:** [`270b861c5a7c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/270b861c5a7c2b0f685f44106097861416dea8df); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/92/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/92).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Respond to owner-reported crowded Admin Win Proof grid. Default to Pending review (12 compact rows/page), keep complete Approved/Rejected archives accessible via filter and pagination, count badges, small thumbnail plus independently expandable full image for moderation, retain Approve/Reject/Unpublish actions and privacy reminders. Collapse seldom-used reviewed-ZIP import behind disclosure without removing functionality. Backend SQL pagination/status counts with bounded queries and admin-only access; legacy internal list unchanged; no data removal. Include backend and frontend regression tests and Claude handover section 45. Do not alter public moving Win Proof gallery or 4 genuine community highlights. Merge after CI, verify Railway SHA and healthy replica, sync local fallback.

### [PR #93 — Summarize VIP Past Results with compact performance statistics](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/93)

- **Status:** MERGED; **created:** 2026-11-30T17:47:20Z; **merged:** 2026-11-30T17:48:25Z; **closed:** 2026-11-30T17:48:25Z.
- **Branch:** `feature/past-results-statistics-20261130` → `main`; **merge commit:** [`b1ce45dfe2cf`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b1ce45dfe2cf2630b2612f94408a05da7be07556); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/93/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/93).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Replace the client Premium Picks → Past Results long match table with six responsive summary statistics. Latest Published retains its complete records table. Statistics differentiate wins, losses, mixed outcomes, pending results and non-pick research watches; hit rate uses only definitive won/lost outcomes. Retain the existing 30-day API history and preserve all data. Add frontend regression checks. Deploy after CI success.

### [PR #94 — Remove completed temporary BPV ownership verification challenge](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/94)

- **Status:** MERGED; **created:** 2026-11-30T17:51:59Z; **merged:** 2026-11-30T17:52:49Z; **closed:** 2026-11-30T17:52:49Z.
- **Branch:** `chore/remove-completed-ownership-proof-20261130` → `main`; **merge commit:** [`cb0284dd4bf3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cb0284dd4bf3cd37fd161610a390c4246454ac9b); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/94/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/94).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Remove the one-time `/.well-known/bpv-ownership.txt` proof after the owner confirms independent verification is complete. Delete public challenge file, dedicated endpoint and invert regression test to require HTTP 404. Preserve app authentication, security headers and all other controls. This does not change Win Proof bulk importing.

### [PR #95 — Remove illustrative homepage demo and align direct proof-image access](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/95)

- **Status:** MERGED; **created:** 2026-11-30T18:16:30Z; **merged:** 2026-11-30T18:18:25Z; **closed:** 2026-11-30T18:18:25Z.
- **Branch:** `fix/remove-homepage-demo-and-tighten-proof-image-20261130` → `main`; **merge commit:** [`8ad553d02b3d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8ad553d02b3dce7f5ddafca53e6be4b30a27fe30); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/95/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/95).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Remove the entire interactive mock Prediction workspace from the public homepage, including its JavaScript, while retaining real account CTA and approved Win Proof gallery. Audit direct /api/win-proofs/{id}/image URLs: approved proofs remain intentionally public so the gallery works; unapproved remain owner/admin-only. Align direct approved-image access with the gallery's active-account filter, so disabled accounts' images aren't accessible anonymously. Add regression guards. No data deletion or admin-route changes.

### [PR #96 — Restore interactive homepage workspace and protect private API responses](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/96)

- **Status:** MERGED; **created:** 2026-11-30T18:46:04Z; **merged:** 2026-11-30T18:48:32Z; **closed:** 2026-11-30T18:48:32Z.
- **Branch:** `fix/restore-homepage-preview-api-hardening-20261130` → `main`; **merge commit:** [`a03c2082a4ad`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a03c2082a4ad67d64e4fe454f240d5963db8db4d); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/96/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/96).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Restore complete homepage interactive workspace removed in #95, keeping Overs/Unders/BTTS/1X2 tiles, JavaScript and responsive two-column hero. Remove only the 'Interactive demo · illustrative' badge. Preserve public approved Win Proof gallery links. Security hardening: add private/no-store cache controls for account, admin, client, referral and gated prediction API routes; keep existing authorization and cross-origin write checks. Add anonymous-access and cache regression tests. No data or screenshots removed.

### [PR #97 — Declutter client dashboard: ROI and Picks Hub inside dashboard, grouped navigation](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/97)

- **Status:** MERGED; **created:** 2026-11-30T19:02:33Z; **merged:** 2026-11-30T19:04:55Z; **closed:** 2026-11-30T19:04:55Z.
- **Branch:** `feature/dashboard-declutter-20261130` → `main`; **merge commit:** [`2b248d8b7d73`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2b248d8b7d7337f3dbab69c91e0a5014cb479df4); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/97/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/97).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Move the existing working ROI calculator out of the persistent right rail into the Dashboard itself; preserve actual stake/odds math. Bring existing My Picks Hub directly below the personal performance overview (retain full /client/picks page and all account-scoped data). Remove empty sidebar rail across pages, widen central content, simplify navigation to Dashboard, expandable Markets (Overs, Unders, BTTS, 1X2), Win Proof and VIP. Keep all deep links and permission gates; responsive CSS and regression tests. No database changes.

### [PR #98 — Compact fixture markets, move 1X2 research out of dashboard, summarize Win Proof, expose PC wallet](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/98)

- **Status:** MERGED; **created:** 2026-11-30T20:01:40Z; **merged:** 2026-11-30T20:04:02Z; **closed:** 2026-11-30T20:04:02Z.
- **Branch:** `feature/compact-fixtures-proof-wallet-20261130` → `main`; **merge commit:** [`c2b98673afe3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c2b98673afe3b30aa6edb0e0e05e64832bc573ee); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/98/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/98).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Dashboard declutter per owner screenshots. Group VIP market selections into one fixture row with small market labels; reveal quoted odds, current-season win rates, market-specific risk disclosures and +Combo controls only after expanding a fixture. Keep 1X2/Double Chance research and selection flows on dedicated /client/1x2 instead of large dashboard research table; do not delete backend data. Replace member's 100-thumbnail Win Proof listing with exact approved/pending/rejected/total counts (new owner-scoped database aggregate), preserving approved public gallery and existing moderation. Collapse new screenshot upload behind an accessible disclosure. Expose real Predictor Coins Wallet in the My Account menu with available amount from authenticated /api/referrals/wallet; no fake grants/balances. Bump shared layout asset versions and add regression tests. No data deletion or payout changes.

### [PR #99 — Redesign BPV client and admin dashboards using existing live data and all theme palettes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/99)

- **Status:** MERGED; **created:** 2026-11-30T20:23:36Z; **merged:** 2026-11-30T20:26:01Z; **closed:** 2026-11-30T20:26:01Z.
- **Branch:** `feature/unified-client-admin-dashboards-20261130` → `main`; **merge commit:** [`8dd12caa139b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8dd12caa139b25faf0b7b6b8b8b66f8850430aab); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/99/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/99).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Implement the client and admin dashboard concepts with theme-token-only presentation (no palette changes). Client /client becomes an overview-first home: account subscription/expiry, graded saved-pick KPIs, journal net, accurate available Predictor Coins, Win Proof counts, quick access to every market and workspace, current pick feed with market filter, saved selections and ROI calculator. Move account security/subscription and detailed legacy sections into same-page detail navigation, retain all existing backend access controls. Admin overview becomes compact operations KPI/queue home with grouped nav, 12 management shortcuts and analytics in an expandable section; all existing admin tabs and actions remain available. Adds responsive styling, reduced-motion considerations, DOM text rendering without unescaped HTML, regressions and cache-busted assets. Mockup values are never hardcoded as production results. No database migrations or theme color changes.

### [PR #100 — Actually serve BPV dashboards; compact home with current-day VIP count and sticky navigation](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/100)

- **Status:** MERGED; **created:** 2026-11-30T20:37:48Z; **merged:** 2026-11-30T20:39:43Z; **closed:** 2026-11-30T20:39:43Z.
- **Branch:** `fix/real-compact-dashboard-and-sticky-navigation-20261130` → `main`; **merge commit:** [`dd05e46f567e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dd05e46f567e8afab6c26710f2fad9f62caaca91); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/100/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/100).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Fix root cause of PR #99's invisible redesign: `/bpv-home-dashboard.js` and `/bpv-admin-home.js` were included in HTML but had no FastAPI routes, causing 404 and leaving the old dashboard on screen. Add explicit no-store file routes and tests that request them over HTTP. Replace client home with a deliberately short dashboard: welcome/subscription, four personal KPIs, 8 shortcuts, VIP current-matchday count (no fixture list/recommendations), Predictor Coins balance, Win Proof count, and collapsed ROI calculator. Profile & Security is accessible exclusively in its detail section, not in home. Defer loading full VIP picks until VIP is opened. Keep desktop sidebar and mobile menu sticky on all themes, with colors inherited unchanged. Also keep admin navigation sticky and asset versions refreshed. No database changes or personal data deletion.

### [PR #101 — Simplify market history to bet, final score and WON/LOST](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/101)

- **Status:** MERGED; **created:** 2026-11-30T20:46:49Z; **merged:** 2026-11-30T20:49:21Z; **closed:** 2026-11-30T20:49:21Z.
- **Branch:** `fix/compact-market-result-cards-20261201` → `main`; **merge commit:** [`34fe0a88e1b9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/34fe0a88e1b9fb7d3c2dea9a69c599d7ef789bc1); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/101/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/101).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Address the mobile screenshot of /client/1x2 results. Completed My Combo and Other Prediction Results cards now show only fixture, bet/market, final goals and result status (WON, LOST, PENDING, VOID). Remove verbose historical time/alignment panels from settled cards; retain analysis only in current qualifying picks. Display just six results initially, with a Show more disclosure for older records. On Other Results exclude personally selected items to avoid duplication. Use the existing theme colors and responsive single-column phone layout; preserve history and grading data. Add regression tests for concise result cards, score/status data and mobile styling. No backend or database changes.

### [PR #102 — Apply lively Design 02 market banner and shared theme-aware headers across BPV](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/102)

- **Status:** MERGED; **created:** 2026-11-30T21:02:45Z; **merged:** 2026-11-30T21:04:33Z; **closed:** 2026-11-30T21:04:33Z.
- **Branch:** `feature/vip-emerald-accent-banner-20261201` → `main`; **merge commit:** [`2d398a3e9498`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2d398a3e94987f4b82d1fd105dc666ffe57b4e6e); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/102/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/102).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Implement requested #02 Emerald Accent VIP Market Watch header with verified dynamic matchday, season, Uganda date, EAT start/close window, number of fixtures, last preparation time and honest LIVE / UPCOMING / UNVERIFIED / UNAVAILABLE states (no static sample values). Keep expandable fixture-market rows beneath the banner. Extend the same visual language — compact accent rails, soft header sheen and theme-variable highlights — to all section and page headers across client, admin, market, Picks Hub, public site and account pages. Preserve every existing theme's color palette, honor reduced-motion accessibility, avoid falsely labeling static sections as LIVE. Keep the private Rotation Lab on its own existing colors. Version stylesheet links on all pages to avoid stale browser assets. Add design regression tests. No backend data or strategy changes.

### [PR #103 — Fix admin mobile navigation and simplify VIP fixture market categories](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/103)

- **Status:** MERGED; **created:** 2026-11-30T21:15:18Z; **merged:** 2026-11-30T21:22:14Z; **closed:** 2026-11-30T21:22:14Z.
- **Branch:** `fix/admin-mobile-navigation-no-overlay-20261201` → `main`; **merge commit:** [`390b0be0e1d6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/390b0be0e1d6978f22286281d41635594f4b53b7); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/103/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/103).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Two UI refinements, preserving all theme colors and existing data. (1) Admin mobile: compact top row Dashboard | Client view | Sections. Sections expand within document flow instead of covering forms, collapse on scroll/selection/outside click/Escape, and Sign out moves to the bottom footer; desktop Client view sits with main admin navigation. (2) VIP Market Watch: collapsed fixtures show only BTTS / OVERS / UNDERS categories, never individual choices such as BTTS YES. Clicking fixture/Details expands grouped choices by category, showing actual bets (e.g. BTTS YES, Over 2.5, Under 3.5), each option's current-season win rate when verified (or Unavailable), recorded odds, original risk disclosures, and per-option My Combo actions. No fabricated rates or deleted records. Regression tests updated for categories, navigation and cache asset version.

### [PR #104 — Finish VIP fixture-first expansion with market families and current win rates](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/104)

- **Status:** CLOSED WITHOUT MERGE; **created:** 2026-11-30T21:32:05Z; **merged:** not merged; **closed:** 2026-11-30T21:32:53Z.
- **Branch:** `fix/admin-mobile-navigation-no-overlay-20261201` → `main`; **merge commit:** none; **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/104/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/104).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Superseded by clean PR #105 based on latest main to avoid outdated branch conflicts. No changes from this PR were merged.

### [PR #105 — Make VIP fixture rows show only BTTS, OVERS, UNDERS before opening bet details](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/105)

- **Status:** MERGED; **created:** 2026-11-30T21:32:50Z; **merged:** 2026-11-30T21:34:13Z; **closed:** 2026-11-30T21:34:13Z.
- **Branch:** `fix/vip-market-family-expand-clean-20261201` → `main`; **merge commit:** [`9cebb3b4542e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9cebb3b4542e3a7dd394fb4daa40d3bfb99a066a); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/105/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/105).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Clean follow-up to merged admin navigation PR #103. VIP Market Watch fixture rows show only available BTTS / OVERS / UNDERS market families. Tapping the team name expands the available options grouped by family, displaying actual current-season win rate per BTTS YES/NO, OVER X or UNDER X selection. Preserve per-selection odds, +Combo and risk explanations inside the expanded view. Fix a duplicate link append and add open/close arrow feedback. All existing themes preserved; no backend changes. Add regression test.

### [PR #106 — Add branded link-preview image for WhatsApp and social shares](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/106)

- **Status:** MERGED; **created:** 2026-11-30T21:50:02Z; **merged:** 2026-11-30T21:51:25Z; **closed:** 2026-11-30T21:51:25Z.
- **Branch:** `feature/whatsapp-og-preview-20261201` → `main`; **merge commit:** [`de16b2b87384`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/de16b2b873847b47905fab6772064541e837c8ce); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/106/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/106).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Create a public, cacheable 1200x630 JPEG social sharing card featuring BPV branding, market picks, personal combos and historical results. Built with Pillow already present in requirements and cached per process; no private data or external image service. Expose /social-preview.jpg via GET/HEAD, add canonical Open Graph and Twitter large-image metadata on the public landing page, and add HTTP tests for image type, dimensions, size, public accessibility and social meta tags. This allows WhatsApp/Telegram/Facebook/X to render the picture automatically when sharing https://bpvirtual.cc.cd/ . No user or account changes.


## 2026-12-01 (PR creation date, UTC)

### [PR #107 — Auto-collapse admin navigation on pointer exit; improve WhatsApp preview crawler compatibility](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/107)

- **Status:** MERGED; **created:** 2026-12-01T01:08:06Z; **merged:** 2026-12-01T01:10:38Z; **closed:** 2026-12-01T01:10:38Z.
- **Branch:** `fix/admin-nav-auto-collapse-preview-head-20261201` → `main`; **merge commit:** [`9d3c94678938`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9d3c94678938fff2fd061f7e248fd2695f4e473b); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/107/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/107).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Admin desktop: automatically close open navigation groups when mouse/pen leaves nav (160ms grace to cross dropdown gap); cancel pending closure on re-entry; opening a group closes siblings, clicking elsewhere dismisses dropdown. Mobile touch and click controls remain unchanged. Social preview: accept HEAD / (previously 405 for some link checkers), put Open Graph metadata before scripts, deliver baseline JPEG rather than progressive and bump og:image URL version. Tests cover menu pointer exit and public HEAD+GET metadata access. All existing theme colors, user data and admin workflows preserved.

### [PR #108 — Hide sticky admin mobile bar while scrolling down; reveal on upward scroll](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/108)

- **Status:** MERGED; **created:** 2026-12-01T01:18:27Z; **merged:** 2026-12-01T01:20:15Z; **closed:** 2026-12-01T01:20:15Z.
- **Branch:** `fix/mobile-admin-nav-hide-on-scroll-20261201` → `main`; **merge commit:** [`d5ca825e7c64`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d5ca825e7c649308d0b89faa7f980469c94d1e4f); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/108/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/108).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Fix the admin top bar obstructing content on phones. Retain the compact Dashboard / Client view / Sections bar but automatically slide it away after meaningful downward scrolling and show it on upward scrolling, near the top, or when receiving keyboard focus. Use direction accumulation to prevent flicker from tiny gestures; preserve desktop behavior and show the menu while explicitly expanded. Use existing theme tokens, keep accessibility and reduced-motion support, bump CSS cache version, and extend regression tests. No backend/data/security changes.

### [PR #109 — Auto-collapse settings dropdowns after cursor exits across BPV](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/109)

- **Status:** MERGED; **created:** 2026-12-01T01:24:12Z; **merged:** 2026-12-01T01:25:32Z; **closed:** 2026-12-01T01:25:32Z.
- **Branch:** `fix/sitewide-custom-dropdown-auto-dismiss-20261201` → `main`; **merge commit:** [`da0b5903e522`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/da0b5903e522450fcce874d3c08dee282e8ab872); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/109/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/109).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Shared desktop popup behavior for custom settings menus: the Pattern Test multi-league picker, theme selector across all BPV pages and client Profile/Account floating menu close ~360-380ms after mouse/pen leaves, with cancellation upon reentry and outside click/Escape handling. The account panel is portaled and treats both trigger and floating panel as one hover region so crossing the gap does not accidentally dismiss it. Touch remains tap-based and intentional expandable details/analytics/Win Proof accordions never auto-dismiss. Allows future custom details to opt in with `data-bpv-dropdown-dismiss`. No visual color changes or backend changes. Regression tests cover mouse hover, touch safety and scoping.

### [PR #110 — Bring complete BPV handover up to PR #109 and add new-ChatGPT takeover guide](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/110)

- **Status:** MERGED; **created:** 2026-12-01T01:30:43Z; **merged:** 2026-12-01T01:31:55Z; **closed:** 2026-12-01T01:31:55Z.
- **Branch:** `docs/chatgpt-complete-handover-through-pr109-20261201` → `main`; **merge commit:** [`18275bb22f5b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/18275bb22f5bb7e13940ba7758976a5604a39aee); **commits in PR:** unavailable; **changed files:** unavailable.
- **Exact change review:** [files changed](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/110/files) · [conversation/review](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/110).

**Original public PR description (with payment recipient identifiers redacted where present):**

> Update the complete chronological public-safe handover from the original project through merged PR #109: add current production/test checkpoint, detailed #93–#109 release and owner-decision history, source/module map, security/data protections, unresolved WhatsApp preview and prepared-matchday 503, caveats about authenticated visual checks, and actionable takeover steps. Add BPV_CHATGPT_START_HERE.md with a copy/paste new-chat onboarding prompt and required GitHub/Railway connection guidance, linked from README. Preserve original 0–45 historical sections and confidential-data exclusions. Documentation only; no production code or database modifications.

---

**Audit:** 110 PRs, 107 merged, 2 closed without merging, 1 open, 110 with archived descriptions. Captures PRs #1–#110 only. The documentation-modernization PR created after this baseline is recorded in the dated report and must be incorporated in the next index refresh. For individual branch commits outside `main`, open each PR's “Commits” tab; those are not all reachable in the default-branch commit history.
