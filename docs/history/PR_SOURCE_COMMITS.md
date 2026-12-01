# BPV — Original Source Commits from Every Pull Request

**Inventory baseline:** 1 December 2026 · PRs #1–#110, including unmerged/closed work. Branch/source commits are documented separately from the [278 main-reachable commits](COMMITS.md), because squash merges can hide intermediate commit SHA history from the default branch. Every entry links to its exact GitHub commit diff. Some SHAs legitimately appear in multiple PRs; **unmerged commits are not production features**. Deleted/private unrecorded material cannot be reconstructed.

**PR titles, changes, review and exact merge status:** [PULL_REQUESTS.md](PULL_REQUESTS.md).

---

## PR #1 — MERGED

**Original commits:** 71 · [PR and exact changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/1/files).

- 2026-10-30T05:18:18Z · [`9a2d67ae3aed`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9a2d67ae3aed4185ef288c99a248dea04d26c958) — Build public client-ready landing page with responsible access messaging
- 2026-10-30T05:18:35Z · [`4f66c37959d0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4f66c37959d07160ed7d80b39c748d22477ebe0b) — Refresh responsive client login with reliable error handling
- 2026-10-30T05:18:45Z · [`72fd9b2e8321`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/72fd9b2e832128c66c31d556bd6fc604b602c407) — Expose account-scoped subscription request history
- 2026-10-30T05:18:53Z · [`2af5b18e56e3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2af5b18e56e3d37f83d828e143ce2dd45a17cb95) — Serve public homepage and account-specific subscription status
- 2026-10-30T05:19:24Z · [`e65d6f724919`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e65d6f724919c69c779eb8130ce8d3d3dd0e1486) — Create responsive client dashboard with plan request status and security controls
- 2026-10-30T05:20:24Z · [`473b7ae47236`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/473b7ae47236dcd6368e5e748e24071f134003fd) — Fix category-scoped history and personal combo performance
- 2026-10-30T05:20:50Z · [`a867a8a5eb0d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a867a8a5eb0d5fde7541fcb8af0011c8baf32359) — Fix client market fixtures, protect private rules, and sanitize history
- 2026-10-30T05:21:01Z · [`104f3e560c30`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/104f3e560c302f7143b7cfc00a5949b7ff06624a) — Match market pages to client design and clarify timestamp limitations
- 2026-10-30T05:21:40Z · [`dabedf6d8e75`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dabedf6d8e759f7c72e86bea4f9c309b1cfca63d) — Add client login, subscription isolation, market history and privacy integration tests
- 2026-10-30T05:21:48Z · [`d996c41d89a9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d996c41d89a93ecf4c597bd6144e2a1432da980e) — Add lightweight test client dependency
- 2026-10-30T05:21:52Z · [`8ee5fb9694e0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8ee5fb9694e07d28ecd1f41e04523c93699cb147) — Run client site integration tests on feature branches and pull requests
- 2026-10-30T05:22:50Z · [`25e778cdb856`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/25e778cdb8563a57e9ffb065b931ca4d84bf78f8) — Verify selected combo grading and private rule protection across endpoints
- 2026-10-30T05:23:22Z · [`fffd5b5eed03`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fffd5b5eed033516fb9258658075d626f788e66e) — Document client site launch requirements and non-billable review steps
- 2026-11-06T16:07:45Z · [`cf4ce740b5c0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cf4ce740b5c05be5dcb9149d1d6a2c4f5b9064f6) — Add centralized My Picks Hub and historical bet journal
  - Original message notes: * Add account-scoped centralized picks and manual bet journal · * Add My Picks Hub page and private picks/bet journal APIs · * Build responsive My Picks Hub with market tabs and personal bet journal · * Enable one-click grading refresh from centralized picks hub · * Feature My Picks Hub prominently on client dashboard · * Link market combos to centralized My Picks Hub · * Test centralized multi-market picks, historical selections and private bet journal · * Protect graded and historical selections from retroactive changes · * Reject late or historical selection changes at API boundary · * Verify immutable graded history and editable current pending selections · * Handle fast tab changes safely and use local dates in bet journal · * Ignore outdated responses when switching hub views rapidly · * Hide internal account key and validate journal dates in Uganda timezone · * Syntax-check client inline JavaScript in CI when Node is available · * Correct JavaScript script extraction for syntax CI · * Show live cross-market combo counts and latest picks on client dashboard · * Expose exact latest-combo counts by market for dashboard · * Display latest-matchday category counts instead of all-time totals · * Deep-link dashboard market tiles into filtered picks hub · * Assert accurate per-market counts for latest saved combo
- 2026-11-06T18:40:49Z · [`668c28b9cead`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/668c28b9ceadedd81967d50b610efb9d8d0f2a0a) — Add supervised client invitations and ngrok tester onboarding
  - Original message notes: * Require secure first-login password rotation and admin-issued resets with session revocation · * Enforce password setup before dashboard or APIs and add admin reset endpoint · * Add dedicated first-login password setup screen for invited clients · * Require 25+ age attestation for first client password setup · * Wire client eligibility confirmation into setup form · * Redirect temporary-password users into first-login setup · * Redesign admin client invitations with one-time credentials, copy actions and password reset · * Align client password change with secure 12-character policy and session rotation · * Add one-click Windows ngrok tunnel launcher for supervised testers · * Document supervised tester onboarding and ngrok setup for Windows · * Update client API tests to complete required first-login password setup · * Use fully onboarded clients in existing picks hub tests · * Validate invitation usernames and plans before creating client accounts · * Always close database connection when client invitation fails validation · * Return reset account directly without rescanning all clients · * Test forced password setup, admin invitations and resets, age attestation and session revocation · * Close test database connection before temporary folder cleanup · * Allow admin to paste public ngrok URL into copied tester invitations · * Document ngrok public URL field for tester invitations · * Prevent caching one-time client credentials in admin API responses · * Link supervised client onboarding and ngrok tester instructions from README
- 2026-11-07T04:30:03Z · [`82544ee7d1df`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/82544ee7d1df5bf363e4456f4850729b77fb7c65) — Implement hashed, expiring activation and personal-login tokens in backend
- 2026-11-07T04:30:41Z · [`e05c8f3b8650`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e05c8f3b8650d76d763b9bd26f021a6fab477274) — Add client activation page, personal sign-in page and admin link controls
- 2026-11-07T04:31:16Z · [`49ffedd71c52`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/49ffedd71c524707c28292d8549a2c0120350d3e) — Test activation, sign-in, rotation, revocation and subscription gating
- 2026-11-07T04:38:35Z · [`1ccb740c295a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1ccb740c295a1e64dc4897f87648e07bc90f99de) — Merge pull request #5 from TRomeoPrince/feature/personal-invitation-links
  - Original message notes: Add one-tap client activation and revocable personal sign-in links
- 2026-11-07T04:49:12Z · [`99c37ddc9ee8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/99c37ddc9ee87d0f1bc1e0975d0dafffa9b45855) — Copy only private links and add confirmed client deletion
- 2026-11-07T04:49:42Z · [`bff042ff150f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bff042ff150f4eb84f91f1d9efa155dea3f7c79f) — Preserve full client invitation and add separate copy-direct-link button
- 2026-11-07T04:50:10Z · [`ae77d0db9bb0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ae77d0db9bb0849a1ea673efeecd703180a77472) — Test deletion isolation, link invalidation and admin authorization
- 2026-11-07T04:50:51Z · [`fe9aada90c5c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fe9aada90c5c0410be9692e92edd220c537990e4) — Merge pull request #6 from TRomeoPrince/feature/links-only-client-deletion
  - Original message notes: Keep full invitations, add direct link copy and client deletion
- 2026-11-07T07:06:40Z · [`54dcb92e7e18`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/54dcb92e7e185530e4f410802f4c8304eecdbd22) — Add exact subscription expiry and shared PUBLIC TRIAL with admin-set password
- 2026-11-07T07:07:15Z · [`837bcea033cc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/837bcea033ccfd251785b5b77562e49aa044d434) — Protect shared trial password and test custom expiry and gating
- 2026-11-07T07:07:58Z · [`2111fdf78d07`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2111fdf78d0723cf1dd4433d454a7dcf1ebdcaca) — Fix public trial admin password input JavaScript selector
- 2026-11-07T07:09:02Z · [`cfff0d2e6141`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cfff0d2e6141f3f5502380a4de2a03858239391d) — Require age attestation for shared public trial and prevent bearer-link bypass
- 2026-11-07T07:09:48Z · [`c821abd1af52`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c821abd1af529391b9a7a90af5ba313e726f8927) — Merge pull request #7 from TRomeoPrince/feature/public-trial-expiry-controls
  - Original message notes: Add exact subscription expiry and admin-set PUBLIC TRIAL login
- 2026-11-07T07:33:13Z · [`373c53ac2e00`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/373c53ac2e006f6feebe3fad25398b285aece036) — Add manual payment proof ledger and exact mobile/crypto receiving instructions
- 2026-11-07T07:33:44Z · [`91ddb87ed936`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/91ddb87ed936a60ca9bddef9557f8a56197ff92c) — Add public payment proof submission and admin verification/activation APIs
- 2026-11-07T07:35:07Z · [`04237a4bd0ad`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/04237a4bd0adc8c24adecc764f7685259e5b288e) — Link public landing page to customer purchase request
- 2026-11-07T07:35:44Z · [`ec0c012dc9ae`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ec0c012dc9ae91e8b96e2bbd3f54c52a452870bf) — Add payment-method, plan selection and receipt upload purchase page
- 2026-11-07T07:36:07Z · [`15ccb387294c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/15ccb387294c4ef018d6aedf7c7e32403065c629) — Add admin payment requests table, proof review and email retry
- 2026-11-07T07:36:56Z · [`623d3bf01b90`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/623d3bf01b900121ce3d4a3bde037be2eb1dd9e9) — Test payment request validation, admin approval and manual email fallback
- 2026-11-07T07:42:34Z · [`1621f5e6c4ed`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1621f5e6c4ed1de4ddfb80d52d8e70ba0caafda4) — Use confirmed five subscription prices and indefinite Lifetime plan
- 2026-11-07T07:52:16Z · [`5e907d64d5c7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5e907d64d5c7f9d6ca05b1ec520203b43d0c7e14) — Gate public purchase submissions and ensure HTTPS activation link fallback
- 2026-11-07T07:53:15Z · [`9b963a0fb6cf`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9b963a0fb6cf6180f8bda2e71d5e2e9c86932c28) — Update email-retry tests and cover disabled checkout and HTTPS origin checks
- 2026-11-07T07:54:03Z · [`5ed6cf0f233e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5ed6cf0f233e756a079dee58846c9fe3e89f12bf) — Merge pull request #8 from TRomeoPrince/feature/customer-payment-proof-onboarding
  - Original message notes: Add public purchase requests, proof review and verified client email onboarding
- 2026-11-07T08:31:16Z · [`8072708a84f7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8072708a84f75082e5ca44741f62b8a29730c9c6) — Use one confirmation for client deletion without retyping username
- 2026-11-07T08:31:43Z · [`24a04b8fb92f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/24a04b8fb92fb060e8f6e3eabafa89e6c0cc3cb4) — Merge pull request #9 from TRomeoPrince/fix/single-confirm-client-delete
  - Original message notes: Remove redundant username prompt from Delete Client
- 2026-11-10T18:10:00Z · [`a172d4c8ac01`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a172d4c8ac015cf6c2a1d170bae97fe2d2d2d989) — Introduce free signup, referrals, and time-bound promo pricing services
- 2026-11-10T18:13:24Z · [`11090f4b4bbd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/11090f4b4bbdf16add02c176a26ec5e0675b39ff) — Freeze promo checkout prices and enable verified VIP upgrades to existing accounts
- 2026-11-10T18:14:24Z · [`752d3265c1cd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/752d3265c1cddcee3a481f12c70f68e993269d66) — Add signup, referral and promo routes, and enforce free market response limits
- 2026-11-10T18:16:11Z · [`f2279271c2e9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f2279271c2e9d12f85eb331558f672d0f4714cee) — Create free-registration page and public signup entry points
- 2026-11-10T18:18:17Z · [`9d596c0fa559`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9d596c0fa559ca541f3e87178ed9f3758e8e28c6) — Show free membership and referral dashboard; enable authenticated VIP checkout and promo codes
- 2026-11-10T18:20:36Z · [`49a09073064f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/49a09073064f5e9243bc6741ac46e3d942b00946) — Add admin promotion manager, offer scheduling and VIP upgrade controls
- 2026-11-10T18:21:58Z · [`1f9ad8398f9b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1f9ad8398f9bd3082905d874bb7e0e2133964feb) — Preserve expired managed-trial restrictions and verify manual subscription approvals
- 2026-11-10T18:27:10Z · [`ab1400d6a0d2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ab1400d6a0d2c116fb0c6fe05ddf5c8d75ed2538) — Fix repeat VIP renewals, cleanup referrals on delete, and show limited Free UI
- 2026-11-10T18:30:08Z · [`cb892039ce0c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cb892039ce0c5028dc707e7884747b9b90a7da66) — Test Free registration, referral attribution, promotional prices and evening release gate
- 2026-11-10T18:32:28Z · [`091715c12b7e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/091715c12b7e917ad796954e518a82cd53571aa2) — Prove manual payment approval upgrades the same account without duplicate renewals
- 2026-11-10T18:33:52Z · [`846a4866d436`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/846a4866d4368202886a6d0607f0972e1e8ddbc4) — Document Free tiers, payment safeguards, promo management and deployment cautions
- 2026-11-10T18:34:57Z · [`79af4cccba6b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/79af4cccba6b2f94666fb0d0b5793d1ec5263e20) — Merge pull request #10 from TRomeoPrince/feature/free-vip-promotions-referrals
  - Original message notes: Free evening EPL/Dutch rounds, self-signup, VIP upgrades, promotions and referrals
- 2026-11-11T10:17:02Z · [`97dafe50fe9e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/97dafe50fe9e67b4a68c582246b7919521f98ef3) — Add administrator-scheduled, nonrecurring five-round Free releases
- 2026-11-11T10:17:36Z · [`9af2de98b648`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9af2de98b648976fc0aa28580d97183f5c67f729) — Replace automatic 10 PM access with admin-only scheduling endpoints and guarded public releases
- 2026-11-11T10:18:31Z · [`5585f62a5cd0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5585f62a5cd05998c8710e058a6f97889bc3cdbd) — Remove fixed Free-round timing and league disclosures from public copy
- 2026-11-11T10:19:10Z · [`e6479c1cac7a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e6479c1cac7a2cfeea1e2cfd6fe17c5ecab2517a) — Give admin full control of one-off Free matchday releases
- 2026-11-11T10:20:27Z · [`c889fa80397e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c889fa80397e8b5a716a05aa0e656dd9152bb0b3) — Test nonrecurring Free releases, admin authorization and five-round restrictions
- 2026-11-11T10:22:38Z · [`8434c0d246a9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8434c0d246a925af2ce153bb16c92fff2ca18a22) — Merge pull request #11 from TRomeoPrince/feature/admin-scheduled-free-releases
  - Original message notes: Make free preview releases admin-controlled and remove public timing promises
- 2026-11-11T11:07:34Z · [`dc266275f686`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dc266275f686e77bd0444a7d711a96352fe4fb57) — Lower client password minimum to eight; keep admin twelve
- 2026-11-11T11:09:01Z · [`1b06446b2c08`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1b06446b2c08fc2984429650ed2d96dbfa08d29d) — Test eight-character customer and twelve-character administrator password policy
- 2026-11-11T11:09:56Z · [`886359464f44`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/886359464f44508f4e43f7ccf079f4fa42bc6624) — Merge pull request #12 from TRomeoPrince/feature/customer-password-minimum-eight
  - Original message notes: Allow 8+ character customer passwords; retain 12+ for administrators
- 2026-11-11T11:39:09Z · [`f631df8f0601`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f631df8f0601cd33942000b14456c5229c94b4c1) — Open manual payment requests and accept reference-only or receipt-only evidence
- 2026-11-11T11:40:21Z · [`3f7b21f7f916`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3f7b21f7f916c197b780b12025597d3c89a7e610) — Allow reference-only or receipt-only payment submissions in customer and admin UI
- 2026-11-11T11:41:34Z · [`fbecab3c4fbb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fbecab3c4fbb1cd56d15fde3f97a214775842caa) — Test both payment-evidence alternatives and document open checkout safeguards
- 2026-11-11T11:42:33Z · [`d3363404cf63`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d3363404cf63777adad6f207ad0c7a8cff54943e) — Use distinct receipt fixtures for separate verified renewal transactions
- 2026-11-11T11:44:01Z · [`29bb599ff327`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/29bb599ff327b994108af6317f2c42e80025a375) — Merge pull request #13 from TRomeoPrince/feature/open-manual-payments-flexible-evidence
  - Original message notes: Open manual purchase requests and accept flexible payment evidence
- 2026-11-11T11:52:12Z · [`5d995c00ed4a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5d995c00ed4ad258b00c1f725351b1695665173a) — Repair subscription review and activation-URL checks for existing account upgrades
- 2026-11-11T11:53:28Z · [`941ec38f4a66`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/941ec38f4a6601536bea5d2b22601870d652f650) — Test legacy review confirmation and no-URL existing VIP payment approvals
- 2026-11-11T11:54:43Z · [`be7710eab4a2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/be7710eab4a25055469ddd97942d9974e5dd632c) — Merge pull request #14 from TRomeoPrince/feature/fix-admin-approval-paths
  - Original message notes: Fix admin approval errors for subscription and VIP payment requests
- 2026-11-11T13:01:01Z · [`8789c74fe358`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8789c74fe358fb8fe127c1e3edb621129c5d6990) — Protect Railway startup with volume preflight and closed-by-default public write access
- 2026-11-11T13:02:25Z · [`45e68bfec4ec`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/45e68bfec4ec49e680008932bc4f0fc18e723fdf) — Merge pull request #15 from TRomeoPrince/feature/railway-safeguards
  - Original message notes: Production bootstrap: require Railway volume and disable live writes until configured

## PR #2 — OPEN / UNMERGED

**Original commits:** 9 · [PR and exact changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/2/files).

- 2026-11-06T15:38:12Z · [`69d33be04f99`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/69d33be04f994e1e77f55504644bb6a5f6197924) — Add verified Flutterwave checkout and atomic subscription activation
- 2026-11-06T15:38:29Z · [`7e1f2f9b8c2c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7e1f2f9b8c2ce45b8f54290d32552e3065f199c9) — Expose secure payment checkout, verification and Flutterwave webhook endpoints
- 2026-11-06T15:39:23Z · [`9b6388d0f508`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9b6388d0f5080f41d7ca324460f715d902ecf868) — Add client payment checkout controls and verified order history
- 2026-11-06T15:39:46Z · [`8de3bd6c7dc2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8de3bd6c7dc2dba587ba2eff2b4436383dc786f4) — Test verified payment activation, replay resistance and client isolation
- 2026-11-06T15:40:14Z · [`34a5f9ece7da`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/34a5f9ece7da5082e6a6b55d6728e211117ff12a) — Add admin-visible payment order audit listing
- 2026-11-06T15:40:28Z · [`f42dc2f3725f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f42dc2f3725fee3f2e242bcc61b5547a392bea07) — Expose admin-only payment audit endpoint
- 2026-11-06T15:40:40Z · [`8d7ff1ecaf36`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8d7ff1ecaf3642f852b6c736e623d064d5014163) — Show payment order audit history in admin console
- 2026-11-06T15:40:49Z · [`45f183664d30`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/45f183664d301a27624bf71e1d22a0d92ef5b230) — Clarify verified checkout and adult access on landing page
- 2026-11-06T15:41:04Z · [`cade339b6c3a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cade339b6c3a31d087d1b66196eea64fba93cb64) — Document payment configuration, provider limitations and safe launch checks

## PR #3 — MERGED

**Original commits:** 20 · [PR and exact changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/3/files).

- 2026-11-06T15:58:53Z · [`8de3407538c6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8de3407538c690fbf18bca2e5edfc3824fe89d42) — Add account-scoped centralized picks and manual bet journal
- 2026-11-06T15:59:16Z · [`37690b4d4736`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/37690b4d47368380f51e7e0a53e9cde81d5f1a0a) — Add My Picks Hub page and private picks/bet journal APIs
- 2026-11-06T16:00:43Z · [`6d7f450215bc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6d7f450215bc01826eebc0d6cc1517bcef97ef5e) — Build responsive My Picks Hub with market tabs and personal bet journal
- 2026-11-06T16:01:02Z · [`6f8e74e829af`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6f8e74e829af9895d5f8a339b69073efa2e36ba0) — Enable one-click grading refresh from centralized picks hub
- 2026-11-06T16:01:21Z · [`8c3971ba57d4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8c3971ba57d4530b82ccce4d32292495413e2e9c) — Feature My Picks Hub prominently on client dashboard
- 2026-11-06T16:01:26Z · [`289191ddfec2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/289191ddfec2d0b6470e44acb728fb3508583f21) — Link market combos to centralized My Picks Hub
- 2026-11-06T16:02:07Z · [`4459a1f44407`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4459a1f444072470748f301d2adebfaaaad76e99) — Test centralized multi-market picks, historical selections and private bet journal
- 2026-11-06T16:03:15Z · [`936303c65cf1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/936303c65cf1db6573e02513304f5fb5152f1eed) — Protect graded and historical selections from retroactive changes
- 2026-11-06T16:03:28Z · [`fdcf49c3bf54`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fdcf49c3bf54080412b778a34c9f8f8327e77b12) — Reject late or historical selection changes at API boundary
- 2026-11-06T16:03:41Z · [`8136a7709f5c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8136a7709f5c24e49e9fbc81a75282a7f100dcf5) — Verify immutable graded history and editable current pending selections
- 2026-11-06T16:04:03Z · [`872f9afad78d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/872f9afad78dd86ed5683950f5135089b799ca81) — Handle fast tab changes safely and use local dates in bet journal
- 2026-11-06T16:04:17Z · [`9261df4e40bc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9261df4e40bc9adee187f1e44da4cfa5205c37ed) — Ignore outdated responses when switching hub views rapidly
- 2026-11-06T16:04:43Z · [`f3f09687187e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f3f09687187eab88c5404d32232e8e8aa02a4736) — Hide internal account key and validate journal dates in Uganda timezone
- 2026-11-06T16:05:22Z · [`4ff495815112`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4ff4958151120004ed92ccc9586bde41af774165) — Syntax-check client inline JavaScript in CI when Node is available
- 2026-11-06T16:05:40Z · [`62216d0c90dc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/62216d0c90dcbd4dd3959b2ffbd7e7e3c3357816) — Correct JavaScript script extraction for syntax CI
- 2026-11-06T16:06:15Z · [`6c957ca47d80`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6c957ca47d80560294f31e3a2f8b229b9df30da8) — Show live cross-market combo counts and latest picks on client dashboard
- 2026-11-06T16:06:29Z · [`e6341cf2d8f1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e6341cf2d8f1eb4245cb9191402479bdbb605d5b) — Expose exact latest-combo counts by market for dashboard
- 2026-11-06T16:06:40Z · [`cfa3291e493c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cfa3291e493c884fe670a80ef827769ab4b4b352) — Display latest-matchday category counts instead of all-time totals
- 2026-11-06T16:06:49Z · [`7b68f1452005`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7b68f1452005b5786ec0e31397e8f7a2ac228d72) — Deep-link dashboard market tiles into filtered picks hub
- 2026-11-06T16:07:00Z · [`022cfb46b650`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/022cfb46b6504a0bfeb014c562a34c215928c09e) — Assert accurate per-market counts for latest saved combo

## PR #4 — MERGED

**Original commits:** 21 · [PR and exact changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/4/files).

- 2026-11-06T18:32:37Z · [`b63e0fa73973`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b63e0fa739736aaae1de4064366f742eaeffdd08) — Require secure first-login password rotation and admin-issued resets with session revocation
- 2026-11-06T18:32:55Z · [`5c78f9fc44e7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5c78f9fc44e78f2d681c6707b067fd4b4cae791e) — Enforce password setup before dashboard or APIs and add admin reset endpoint
- 2026-11-06T18:33:16Z · [`34e33e71c1a9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/34e33e71c1a9dbb79f523c200e0449fffc6124ab) — Add dedicated first-login password setup screen for invited clients
- 2026-11-06T18:33:28Z · [`f44dfaa2e383`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f44dfaa2e3839ce1219f9c6df27c045cf41a3a37) — Require 25+ age attestation for first client password setup
- 2026-11-06T18:33:44Z · [`8bf87b56494b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8bf87b56494beccbbc2e28d6ae32f7d46a1530c4) — Wire client eligibility confirmation into setup form
- 2026-11-06T18:33:58Z · [`24b029ce846b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/24b029ce846b490b7fe7bfbb50933e70e6e18555) — Redirect temporary-password users into first-login setup
- 2026-11-06T18:35:24Z · [`7809882bcff0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7809882bcff0bdb6384db903cd2c00cb8e46f4b2) — Redesign admin client invitations with one-time credentials, copy actions and password reset
- 2026-11-06T18:35:36Z · [`2fd84ecb612a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2fd84ecb612a61ac05216b9342b2f756b37e3e7b) — Align client password change with secure 12-character policy and session rotation
- 2026-11-06T18:35:46Z · [`81e74e62b72f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/81e74e62b72f40064dabf5c571616060a0b9d4ee) — Add one-click Windows ngrok tunnel launcher for supervised testers
- 2026-11-06T18:36:04Z · [`23d474a51b58`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/23d474a51b58c1be57aa519b4a4d0864de35b75b) — Document supervised tester onboarding and ngrok setup for Windows
- 2026-11-06T18:36:29Z · [`e4bf3e372f67`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e4bf3e372f679fd3cf6e03d510a253f141b3b109) — Update client API tests to complete required first-login password setup
- 2026-11-06T18:36:41Z · [`6047e49b3b52`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6047e49b3b52d1e8051eb06497dc653464260c8a) — Use fully onboarded clients in existing picks hub tests
- 2026-11-06T18:36:57Z · [`0dc1c1e5947b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0dc1c1e5947be61cbc67223e751c9dba07d3e32d) — Validate invitation usernames and plans before creating client accounts
- 2026-11-06T18:37:18Z · [`7d8c3546b4a7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7d8c3546b4a76326fe40519b0eb5d5ef9ff6a9d9) — Always close database connection when client invitation fails validation
- 2026-11-06T18:37:36Z · [`0c6f111599cd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0c6f111599cdac08f6b998d9fa176d2a62d7aef4) — Return reset account directly without rescanning all clients
- 2026-11-06T18:37:55Z · [`3f3436f2c396`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3f3436f2c396719c2a2af4beb8c2237f5b3caa18) — Test forced password setup, admin invitations and resets, age attestation and session revocation
- 2026-11-06T18:38:12Z · [`02edb18251cf`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/02edb18251cfca76602d78e9db45c54c85f999df) — Close test database connection before temporary folder cleanup
- 2026-11-06T18:39:07Z · [`3bef40388ac7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3bef40388ac7b1861f5c28267370001cb5b06bb1) — Allow admin to paste public ngrok URL into copied tester invitations
- 2026-11-06T18:39:16Z · [`8a86e9831ab8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8a86e9831ab8717e5cd2dacea8b451c200c352bd) — Document ngrok public URL field for tester invitations
- 2026-11-06T18:39:42Z · [`ca1999204eba`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ca1999204eba0a1b3f598d7ef9edfd2180947171) — Prevent caching one-time client credentials in admin API responses
- 2026-11-06T18:40:01Z · [`605e4f325901`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/605e4f325901d9ba6b9789288bf16035c240097c) — Link supervised client onboarding and ngrok tester instructions from README

## PR #5 — MERGED

**Original commits:** 3 · [PR and exact changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/5/files).

- 2026-11-07T04:30:03Z · [`82544ee7d1df`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/82544ee7d1df5bf363e4456f4850729b77fb7c65) — Implement hashed, expiring activation and personal-login tokens in backend
- 2026-11-07T04:30:41Z · [`e05c8f3b8650`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e05c8f3b8650d76d763b9bd26f021a6fab477274) — Add client activation page, personal sign-in page and admin link controls
- 2026-11-07T04:31:16Z · [`49ffedd71c52`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/49ffedd71c524707c28292d8549a2c0120350d3e) — Test activation, sign-in, rotation, revocation and subscription gating

## PR #6 — MERGED

**Original commits:** 3 · [PR and exact changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/6/files).

- 2026-11-07T04:49:12Z · [`99c37ddc9ee8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/99c37ddc9ee87d0f1bc1e0975d0dafffa9b45855) — Copy only private links and add confirmed client deletion
- 2026-11-07T04:49:42Z · [`bff042ff150f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bff042ff150f4eb84f91f1d9efa155dea3f7c79f) — Preserve full client invitation and add separate copy-direct-link button
- 2026-11-07T04:50:10Z · [`ae77d0db9bb0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ae77d0db9bb0849a1ea673efeecd703180a77472) — Test deletion isolation, link invalidation and admin authorization

## PR #7 — MERGED

**Original commits:** 4 · [PR and exact changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/7/files).

- 2026-11-07T07:06:40Z · [`54dcb92e7e18`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/54dcb92e7e185530e4f410802f4c8304eecdbd22) — Add exact subscription expiry and shared PUBLIC TRIAL with admin-set password
- 2026-11-07T07:07:15Z · [`837bcea033cc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/837bcea033ccfd251785b5b77562e49aa044d434) — Protect shared trial password and test custom expiry and gating
- 2026-11-07T07:07:58Z · [`2111fdf78d07`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2111fdf78d0723cf1dd4433d454a7dcf1ebdcaca) — Fix public trial admin password input JavaScript selector
- 2026-11-07T07:09:02Z · [`cfff0d2e6141`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cfff0d2e6141f3f5502380a4de2a03858239391d) — Require age attestation for shared public trial and prevent bearer-link bypass

## PR #8 — MERGED

**Original commits:** 9 · [PR changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/8/files).

- 2026-11-07T07:33:13Z · [`373c53ac2e00`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/373c53ac2e006f6feebe3fad25398b285aece036) — Add manual payment proof ledger and exact mobile/crypto receiving instructions
- 2026-11-07T07:33:44Z · [`91ddb87ed936`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/91ddb87ed936a60ca9bddef9557f8a56197ff92c) — Add public payment proof submission and admin verification/activation APIs
- 2026-11-07T07:35:07Z · [`04237a4bd0ad`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/04237a4bd0adc8c24adecc764f7685259e5b288e) — Link public landing page to customer purchase request
- 2026-11-07T07:35:44Z · [`ec0c012dc9ae`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ec0c012dc9ae91e8b96e2bbd3f54c52a452870bf) — Add payment-method, plan selection and receipt upload purchase page
- 2026-11-07T07:36:07Z · [`15ccb387294c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/15ccb387294c4ef018d6aedf7c7e32403065c629) — Add admin payment requests table, proof review and email retry
- 2026-11-07T07:36:56Z · [`623d3bf01b90`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/623d3bf01b900121ce3d4a3bde037be2eb1dd9e9) — Test payment request validation, admin approval and manual email fallback
- 2026-11-07T07:42:34Z · [`1621f5e6c4ed`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1621f5e6c4ed1de4ddfb80d52d8e70ba0caafda4) — Use confirmed five subscription prices and indefinite Lifetime plan
- 2026-11-07T07:52:16Z · [`5e907d64d5c7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5e907d64d5c7f9d6ca05b1ec520203b43d0c7e14) — Gate public purchase submissions and ensure HTTPS activation link fallback
- 2026-11-07T07:53:15Z · [`9b963a0fb6cf`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9b963a0fb6cf6180f8bda2e71d5e2e9c86932c28) — Update email-retry tests and cover disabled checkout and HTTPS origin checks

## PR #9 — MERGED

**Original commits:** 1 · [PR changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/9/files).

- 2026-11-07T08:31:16Z · [`8072708a84f7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8072708a84f75082e5ca44741f62b8a29730c9c6) — Use one confirmation for client deletion without retyping username

## PR #10 — MERGED

**Original commits:** 11 · [PR changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/10/files).

- 2026-11-10T18:10:00Z · [`a172d4c8ac01`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a172d4c8ac015cf6c2a1d170bae97fe2d2d2d989) — Introduce free signup, referrals, and time-bound promo pricing services
- 2026-11-10T18:13:24Z · [`11090f4b4bbd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/11090f4b4bbdf16add02c176a26ec5e0675b39ff) — Freeze promo checkout prices and enable verified VIP upgrades to existing accounts
- 2026-11-10T18:14:24Z · [`752d3265c1cd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/752d3265c1cddcee3a481f12c70f68e993269d66) — Add signup, referral and promo routes, and enforce free market response limits
- 2026-11-10T18:16:11Z · [`f2279271c2e9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f2279271c2e9d12f85eb331558f672d0f4714cee) — Create free-registration page and public signup entry points
- 2026-11-10T18:18:17Z · [`9d596c0fa559`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9d596c0fa559ca541f3e87178ed9f3758e8e28c6) — Show free membership and referral dashboard; enable authenticated VIP checkout and promo codes
- 2026-11-10T18:20:36Z · [`49a09073064f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/49a09073064f5e9243bc6741ac46e3d942b00946) — Add admin promotion manager, offer scheduling and VIP upgrade controls
- 2026-11-10T18:21:58Z · [`1f9ad8398f9b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1f9ad8398f9bd3082905d874bb7e0e2133964feb) — Preserve expired managed-trial restrictions and verify manual subscription approvals
- 2026-11-10T18:27:10Z · [`ab1400d6a0d2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ab1400d6a0d2c116fb0c6fe05ddf5c8d75ed2538) — Fix repeat VIP renewals, cleanup referrals on delete, and show limited Free UI
- 2026-11-10T18:30:08Z · [`cb892039ce0c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cb892039ce0c5028dc707e7884747b9b90a7da66) — Test Free registration, referral attribution, promotional prices and evening release gate
- 2026-11-10T18:32:28Z · [`091715c12b7e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/091715c12b7e917ad796954e518a82cd53571aa2) — Prove manual payment approval upgrades the same account without duplicate renewals
- 2026-11-10T18:33:52Z · [`846a4866d436`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/846a4866d4368202886a6d0607f0972e1e8ddbc4) — Document Free tiers, payment safeguards, promo management and deployment cautions

## PR #11 — MERGED

**Original commits:** 5 · [PR changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/11/files).

- 2026-11-11T10:17:02Z · [`97dafe50fe9e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/97dafe50fe9e67b4a68c582246b7919521f98ef3) — Add administrator-scheduled, nonrecurring five-round Free releases
- 2026-11-11T10:17:36Z · [`9af2de98b648`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9af2de98b648976fc0aa28580d97183f5c67f729) — Replace automatic 10 PM access with admin-only scheduling endpoints and guarded public releases
- 2026-11-11T10:18:31Z · [`5585f62a5cd0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5585f62a5cd05998c8710e058a6f97889bc3cdbd) — Remove fixed Free-round timing and league disclosures from public copy
- 2026-11-11T10:19:10Z · [`e6479c1cac7a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e6479c1cac7a2cfeea1e2cfd6fe17c5ecab2517a) — Give admin full control of one-off Free matchday releases
- 2026-11-11T10:20:27Z · [`c889fa80397e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c889fa80397e8b5a716a05aa0e656dd9152bb0b3) — Test nonrecurring Free releases, admin authorization and five-round restrictions

## PR #12 — MERGED

**Original commits:** 2 · [PR changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/12/files).

- 2026-11-11T11:07:34Z · [`dc266275f686`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dc266275f686e77bd0444a7d711a96352fe4fb57) — Lower client password minimum to eight; keep admin twelve
- 2026-11-11T11:09:01Z · [`1b06446b2c08`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1b06446b2c08fc2984429650ed2d96dbfa08d29d) — Test eight-character customer and twelve-character administrator password policy

## PR #13 — MERGED

**Original commits:** 4 · [PR changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/13/files).

- 2026-11-11T11:39:09Z · [`f631df8f0601`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f631df8f0601cd33942000b14456c5229c94b4c1) — Open manual payment requests and accept reference-only or receipt-only evidence
- 2026-11-11T11:40:21Z · [`3f7b21f7f916`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3f7b21f7f916c197b780b12025597d3c89a7e610) — Allow reference-only or receipt-only payment submissions in customer and admin UI
- 2026-11-11T11:41:34Z · [`fbecab3c4fbb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fbecab3c4fbb1cd56d15fde3f97a214775842caa) — Test both payment-evidence alternatives and document open checkout safeguards
- 2026-11-11T11:42:33Z · [`d3363404cf63`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d3363404cf63777adad6f207ad0c7a8cff54943e) — Use distinct receipt fixtures for separate verified renewal transactions

## PR #14 — MERGED

**Original commits:** 2 · [PR changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/14/files).

- 2026-11-11T11:52:12Z · [`5d995c00ed4a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5d995c00ed4ad258b00c1f725351b1695665173a) — Repair subscription review and activation-URL checks for existing account upgrades
- 2026-11-11T11:53:28Z · [`941ec38f4a66`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/941ec38f4a6601536bea5d2b22601870d652f650) — Test legacy review confirmation and no-URL existing VIP payment approvals

## PR #15 — MERGED

**Original commits:** 1 · [PR changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/15/files).

- 2026-11-11T13:01:01Z · [`8789c74fe358`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8789c74fe358fb8fe127c1e3edb621129c5d6990) — Protect Railway startup with volume preflight and closed-by-default public write access

## PR #16 — MERGED

**Original commits:** 7 · [PR changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/16/files).

- 2026-11-12T00:09:54Z · [`0f94afef6cd3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0f94afef6cd3d970434602735c6caee51d44984f) — Implement auditable 20/15% verified-payment referral ledger and manual payout wallet
- 2026-11-12T00:10:58Z · [`d2152c52c598`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d2152c52c598b13085d20de1a08c0fe47d13c7a3) — Credit referral commissions atomically on approved VIP purchases and secure wallet endpoints
- 2026-11-12T00:13:01Z · [`d7568630ece3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d7568630ece3fa79ba2315c8388c387948472ff3) — Add member referral wallet and admin-reviewed payout interface; remove public build label
- 2026-11-12T00:14:09Z · [`14abf76f812e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/14abf76f812ef8c279f4c8ec184660c200fd3f16) — Initialize referral tables before account-delete transaction and enable commission status
- 2026-11-12T00:17:47Z · [`9e9d02b34677`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9e9d02b346779cc5187e68b5a9cde5310566a952) — Add tests for 30-day referral rate, paid renewals, wallet payouts and chargebacks
- 2026-11-12T00:18:58Z · [`eb19253ba76e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/eb19253ba76ee7578afeba538385d29d2256fec0) — Document private commission policy and correct historical boundary test setup
- 2026-11-12T00:21:16Z · [`0f4e99dddf72`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0f4e99dddf72430e682e226409fddeca2d4bbf52) — Make first VIP referral conversion and commission credit one atomic approval

## PR #17 — MERGED

**Original commits:** 9 · [PR changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/17/files).

- 2026-11-12T00:36:09Z · [`b2930c87e723`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b2930c87e723a9704639229da39f6d4a93981f1c) — Set UGX 1000 withdrawal minimum and add audited VIP wallet-spend receipts
- 2026-11-12T00:36:59Z · [`396d452ead70`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/396d452ead706d50576856292050da82d34b1d65) — Add atomic, idempotent wallet-funded VIP activation with reservation safeguards
- 2026-11-12T00:37:36Z · [`ca285e2afc37`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ca285e2afc3700fffa1b0744e12993bdc444f388) — Expose authenticated wallet VIP purchase endpoint with same-origin protection
- 2026-11-12T00:38:33Z · [`abf85f11e9c0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/abf85f11e9c0fdeae2d4312957fc652f88719f91) — Require explicit customer acceptance of the quoted wallet VIP price
- 2026-11-12T00:40:40Z · [`683835cb87a6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/683835cb87a6f1ec224bd72e8a903562960038e0) — Offer secure wallet-funded VIP checkout beside external payment instructions
- 2026-11-12T00:41:13Z · [`25aa41a975e3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/25aa41a975e3bb67f38102d539b798d61387c982) — Show UGX 1000 withdrawal threshold, VIP spending history and wallet checkout link
- 2026-11-12T00:42:55Z · [`7808edd8c763`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7808edd8c763334dc8c11e9e043006fe93d5ba8c) — Test UGX 1000 withdrawal floor and idempotent wallet VIP purchases, prices and reservations
- 2026-11-12T00:43:57Z · [`294fa613aaf5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/294fa613aaf55556e52bd3c924f55d6ae72e9c00) — Document UGX 1000 withdrawal rule and full-balance VIP wallet redemption
- 2026-11-12T00:45:14Z · [`e1fda97b95ba`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e1fda97b95ba1860ecba5e04972929a5b810ffc8) — Clarify wallet available balance can be used for VIP or withdrawal

## PR #18 — MERGED

**Original commits:** 2 · [PR changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/18/files).

- 2026-11-12T00:58:02Z · [`91ae7420cb2c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/91ae7420cb2cf156e5692de7b27639e677d46e5a) — Simplify homepage login button to Sign in
- 2026-11-12T00:59:59Z · [`9e1a942599e6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9e1a942599e6c0a16df681120efe8815257fb827) — Update landing page test for new Sign in label

## PR #19 — MERGED

**Original commits:** 9 · [PR changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/19/files).

- 2026-11-12T06:26:38Z · [`ff420ea72021`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ff420ea720216f12d6f87ab1bb723dca8488d2a4) — Add private database-backed member analytics and activity trend aggregation
- 2026-11-12T06:28:32Z · [`6f57684014cf`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6f57684014cf8c01c2a604ebcc2e6becd0c88aed) — Track authenticated users and provide one-shot private admin account recovery
- 2026-11-12T06:29:26Z · [`5f6a789a86fd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5f6a789a86fd6febe77ea8990bc81685a2499954) — Secure private admin analytics and member activity heartbeat endpoints with recovery hook
- 2026-11-12T06:30:53Z · [`bf93277aa2d3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bf93277aa2d387d4fa9920a4ca475853c858ad87) — Add private admin analytics cards, signups/active trends and live refresh
- 2026-11-12T06:32:10Z · [`f1399a137d4e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f1399a137d4e4d8250348286201819331fb9421c) — Enable live authenticated presence heartbeat and open analytics by default for admin
- 2026-11-12T06:34:01Z · [`893ad1132a30`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/893ad1132a30b3f7e78671bc1d40636bfe31aa51) — Test private live analytics, gross revenue separation, admin recovery and activity retention
- 2026-11-12T06:35:42Z · [`81e51d138ff2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/81e51d138ff2abcbf51c76343d18b35b87cd8a18) — Record first authenticated activity when signup or activation creates a session
- 2026-11-12T06:37:10Z · [`cb2cd0e95a1f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cb2cd0e95a1fed9c90e836dfcdf3aa436c7bec16) — Exclude admin sessions from daily active member chart
- 2026-11-12T06:38:53Z · [`ffd05f68e7a3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ffd05f68e7a38b9b24ef7b57ae9c28316fff85ed) — Correct VIP fixture update and erase activity history when deleting a member

## PR #20 — MERGED

**Original commits:** 2 · [PR changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/20/files).

- 2026-11-12T07:01:49Z · [`40caf0f54a37`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/40caf0f54a376478d7db0b8458b8248388f23996) — Add exact Uganda responsible betting warning and 25+ notice to customer-facing footers
- 2026-11-12T07:02:40Z · [`0bf70bce71c8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0bf70bce71c85d4146412beacc17ed7fa595ff4c) — Test statutory responsible betting notice on all customer-facing footers

## PR #21 — MERGED

**Original commits:** 6 · [PR changed files](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/21/files).

- 2026-11-12T07:19:45Z · [`970d5204407c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/970d5204407c23f65047132362c942f0e0993ef9) — Support editable Free access start/end windows and explicitly selected prediction markets
- 2026-11-12T07:20:50Z · [`28585d2cc7e4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/28585d2cc7e48291dc409f56dc7f2cd43391f48a) — Authorize admin Free release editing and strictly enforce selected free markets
- 2026-11-12T07:22:41Z · [`d8804078f7fb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d8804078f7fb34855d9a59310496a1b3553c53f5) — Add Free release date range and market checkboxes with editable previous releases
- 2026-11-12T07:24:04Z · [`6b94fb18b8fe`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6b94fb18b8fef02db3c5d7c285736423c622bb79) — Show only enabled free prediction markets to members during release
- 2026-11-12T07:25:30Z · [`40584c9052eb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/40584c9052ebb371829251a64f0c280c18474dc2) — Polish accessible Free-market checkboxes and expired-release editing guidance
- 2026-11-12T07:26:26Z · [`83f6a6e3c9f0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/83f6a6e3c9f0afd4ebdf3c2449a1cbbd28dcac6f) — Test free-window end times, market restrictions, expired release editing and safe legacy migration

## PR #22 — MERGED

**Original commits:** 11 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/22/files).

- 2026-11-12T07:55:12Z · [`7fa1c646e937`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7fa1c646e9375874d457dfa03e36a93be40bc889) — Update Airtel Money VIP receiver account to Norah Nagawa
- 2026-11-12T07:55:53Z · [`0dbf087e0fea`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0dbf087e0fea626f442cc0facbe68731d740264c) — Align VIP payment tests and instructions with current Airtel Money recipient
- 2026-11-12T07:56:02Z · [`2b85f9a34f64`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2b85f9a34f64733f899444b6a327e911498977ed) — Align VIP payment tests and instructions with current Airtel Money recipient
- 2026-11-12T07:56:09Z · [`648d37edf67d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/648d37edf67d379894a225f16b078555e1a48ede) — Align VIP payment tests and instructions with current Airtel Money recipient
- 2026-11-12T07:56:17Z · [`2d76d6a532b0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2d76d6a532b05852ecbec2636df6b8802e7bebde) — Align VIP payment tests and instructions with current Airtel Money recipient
- 2026-11-12T08:01:08Z · [`c6a6182053c2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c6a6182053c2d9275288f2c290fd200b3bb4f448) — Add auditable pattern partnership applications and manual Lifetime VIP rewards
- 2026-11-12T08:02:07Z · [`1dc1ba0ba994`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1dc1ba0ba994c2d0f4ab45bea3558cbe8eb0a9a0) — Add public pattern partner submission and private reviewed Lifetime VIP reward API
- 2026-11-12T08:03:11Z · [`e963d7ea0a3c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e963d7ea0a3c00accbb8bbb9f307b3287d36ff2f) — Add public Pattern Partners application page and Lifetime VIP reward conditions
- 2026-11-12T08:03:45Z · [`faade7a0c4f7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/faade7a0c4f72c8103f1378b531133091b2f6ea4) — Invite Pattern Partners on homepage with verified Lifetime VIP incentive
- 2026-11-12T08:05:18Z · [`edcd8e818d0f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/edcd8e818d0f20569f7fcd747f1f8ebb5b5e1f61) — Review and reward adopted Pattern Partner submissions in Admin Console
- 2026-11-12T08:06:41Z · [`e7bb597bb13b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e7bb597bb13b7af0199a8e3f139e1e83d40120ad) — Test Pattern Partner applications, restricted admin approval and Lifetime VIP awards

## PR #23 — MERGED

**Original commits:** 19 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/23/files).

- 2026-11-12T08:23:41Z · [`8c3cd4771c1f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8c3cd4771c1f76795950d795bd6f30cd2f5d8511) — Replace Lifetime VIP contributor reward with verified rule attribution
- 2026-11-12T08:24:00Z · [`3b410ef26aae`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3b410ef26aae3b5752d9620c9e49761de0751525) — Require deployed strategy ID when activating verified pattern contributors
- 2026-11-12T08:26:24Z · [`d1abf99bc417`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d1abf99bc417c30b9a9e780ab1ba89549a19f42f) — Change admin pattern reward workflow to verified deployed-strategy ownership
- 2026-11-12T08:26:51Z · [`e5966e495b6c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e5966e495b6c29eb773fb0dbd10e8ecd1c72a340) — Replace Lifetime VIP partner offer with transparent capped coin proposal
- 2026-11-12T08:27:18Z · [`fd7e74f6f798`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fd7e74f6f798ca8bc52941c198a91b62889e68e0) — Add exact 100 PC per UGX wallet projection without changing ledger or payouts
- 2026-11-12T08:28:02Z · [`b31b76cf3984`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b31b76cf39848561fffee5cd34d54ac32824e912) — Show transparent Predictor Coin balances alongside unchanged UGX value
- 2026-11-12T08:41:17Z · [`9310d246c89a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9310d246c89ae1cbfdf861bbd1fafe304ec735c7) — Add capped subscription-period contributor reward ledger, settlement and reversals
- 2026-11-12T08:41:51Z · [`e969b6c9346e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e969b6c9346e4ca8ae210c2f9d65ea1ec480b7c4) — Integrate contributor ledger into existing UGX wallet summaries, payouts and audit history
- 2026-11-12T08:42:07Z · [`17b6c5931b92`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/17b6c5931b92d1749028818cdf3e40797ab91fbc) — Timestamp actual selected picks for attribution; keep private rule metadata private
- 2026-11-12T08:42:26Z · [`b690f13d620c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b690f13d620c96516b01ef29d3927cd3b76438c5) — Reserve at most 5% contributor pool atomically on verified VIP purchases
- 2026-11-12T08:43:14Z · [`7d01a1744e17`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7d01a1744e17615b4dca87727220bfe23f530229) — Initialize attribution schema and retain all picks in capped allocation denominator
- 2026-11-12T08:43:52Z · [`ec66f3661e12`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ec66f3661e12b12a96ca565232c15c87f1fe3bbf) — Settle due contributor rewards on wallet access and reverse them with verified refunds
- 2026-11-12T08:44:11Z · [`834d3f5dd030`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/834d3f5dd0305999fa3a52cb11653557889522bc) — Expose audited admin settlement/refund endpoints for capped contributor rewards
- 2026-11-12T08:44:44Z · [`25e88dec9f50`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/25e88dec9f50d8442aa4d723227b8f10da3eceb2) — Update partner tests to verify strategy attribution and no surprise Lifetime VIP grants
- 2026-11-12T08:46:21Z · [`fc996d4c3ab5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fc996d4c3ab5cd6336e5698c17e7017c9c6774e2) — Add admin controls for contributor reward period settlement, status and refunds
- 2026-11-12T08:47:10Z · [`79194e0cfca6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/79194e0cfca651730d27ceec76cc2c6fad7606da) — Test capped coin rewards from actual picks, no duplicate settlement and full refunds
- 2026-11-12T08:48:26Z · [`8f60aeb87938`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8f60aeb87938b23741ccd9c62b9ce88533697601) — Initialize prediction tables before synthetic contributor reward fixture
- 2026-11-12T08:48:39Z · [`a110a26b748d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a110a26b748ddf77456adf0c922b433fdae3f9b7) — Explain contributor earning window and exact 5% cap
- 2026-11-12T08:49:08Z · [`411f438e6601`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/411f438e6601d366fd525dcce645f7ac7a47074c) — Document Predictor Coins, capped attribution, payout accounting and reversal policy

## PR #24 — MERGED

**Original commits:** 1 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/24/files).

- 2026-11-13T10:26:02Z · [`81696d7f381d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/81696d7f381dc407f9ac8379039f92ee4ff79eff) — Document BPV historical patterns by market and read-only data collection

## PR #25 — MERGED

**Original commits:** 1 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/25/files).

- 2026-11-13T17:34:18Z · [`0aa4688c54da`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0aa4688c54da5af4db93d76069e6cea24f344eef) — Publish curated VIP premium picks with active Free Access visibility

## PR #26 — MERGED

**Original commits:** 2 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/26/files).

- 2026-11-13T17:43:20Z · [`a79128cba75f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a79128cba75fdba32c2e51e89cc59d8c71c6819f) — Add moderated member Win Proof uploads and moving homepage gallery
- 2026-11-13T17:44:09Z · [`599b5ca28bcb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/599b5ca28bcb53e93a3357b4244523ee9519d802) — Fix admin session setup in Win Proof authorization test

## PR #27 — MERGED

**Original commits:** 1 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/27/files).

- 2026-11-13T18:16:51Z · [`c13d4883d681`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c13d4883d681e8331e9720e4bb13db4c0995bd35) — Show member-scoped referral funnel, referred usernames and credited conversions

## PR #28 — MERGED

**Original commits:** 2 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/28/files).

- 2026-11-13T18:23:39Z · [`8f37aee986b9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8f37aee986b973e53394bd6cc9218f6d5ff71f75) — Grade premium picks from settled betPawa rounds one minute after matchday
- 2026-11-13T18:25:12Z · [`8bff199d0869`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8bff199d0869e265bd27bbaabd2aa448997fc7d8) — Isolate premium access-control tests from live score network lookups

## PR #29 — MERGED

**Original commits:** 4 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/29/files).

- 2026-11-13T20:05:34Z · [`0927a9fb714e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0927a9fb714e95b50a69e0dc25e72e9cc51f74c9) — Add admin publisher for premium fixtures and change BRE SUN MD1 to BTTS or O2.5
- 2026-11-13T20:06:23Z · [`ab64b2ede947`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ab64b2ede947cb3b463e3cc6fca36fa98dd80f20) — Fix admin input regex validation and extend English league team aliases
- 2026-11-13T20:07:32Z · [`9435407a19f1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9435407a19f1f5b81bfee2ab505d9f2183d2eea0) — Preserve original BRE SUN WIN pick and remove proposed late change
- 2026-11-13T20:08:58Z · [`a946cdc51961`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a946cdc51961344d3fb500bba28215a6eaaa558f) — Handle missing grade kind gracefully in admin validation tests

## PR #30 — MERGED

**Original commits:** 10 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/30/files).

- 2026-11-13T20:39:04Z · [`0ab51568f10c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0ab51568f10cbce2d7bd932364e6a7cb8bb8b2a5) — research: add paired English fixture evidence with home/away score provenance
- 2026-11-13T20:39:14Z · [`680b99b5e4ff`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/680b99b5e4ff4c11ef98ebef3a299c1366b9d632) — research: add paired English fixture evidence with home/away score provenance
- 2026-11-13T20:42:07Z · [`968bf8eaaf3b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/968bf8eaaf3ba7cf761956a14988f0c4bc3c6f71) — research: document home and away win evidence separately for all four discussed pairings
- 2026-11-13T20:42:46Z · [`65019a511beb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/65019a511bebecce416d7df3eddaebd37d92d84a) — research: classify Over 2.5 fixture rules separately by home away direction
- 2026-11-13T20:43:20Z · [`5ae52d6be22f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5ae52d6be22fe03c4d9cdd2f7bd17691e8364e82) — research: independently document BTTS yes and no outcomes per fixture venue
- 2026-11-13T20:43:59Z · [`50e4550cc2e3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/50e4550cc2e32616e360c660816984fe022e80c4) — research: verify exact same-match win BTTS and over 2.5 overlaps without conflating markets
- 2026-11-13T20:44:33Z · [`90d5498f6458`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/90d5498f6458c2ac3ab6f47ca0c3de7b556b7b4c) — research: index separately verified team pair patterns in existing market folders
- 2026-11-13T20:44:39Z · [`16951742c384`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/16951742c38432bd014c5f44ef655660ac2495a6) — research: index separately verified team pair patterns in existing market folders
- 2026-11-13T20:44:44Z · [`adca87814ad1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/adca87814ad1f4f3811de7f3902bb5c1aa752426) — research: index separately verified team pair patterns in existing market folders
- 2026-11-13T20:44:49Z · [`475d5c87dd40`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/475d5c87dd40b363fcbc90fe733dbbc1b276d0b6) — research: index separately verified team pair patterns in existing market folders

## PR #31 — MERGED

**Original commits:** 5 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/31/files).

- 2026-11-14T00:28:07Z · [`907d0b2ba7dd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/907d0b2ba7dd7294a41d24535ac86ddc176bdb32) — feat: import admin-curated privacy-reviewed win proof ZIPs with neutral attribution
- 2026-11-14T00:29:47Z · [`f6e497d72a6e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f6e497d72a6e50b319c12114f3289ffe6c147258) — feat: admin-only endpoint to import reviewed Win Proof ZIP
- 2026-11-14T00:30:06Z · [`290473be5db7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/290473be5db7c0386c94e732ee9164857301a818) — fix: respect approved caption in Win Proof homepage gallery
- 2026-11-14T00:30:50Z · [`c5e8f9b0d555`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c5e8f9b0d555fca4e64440c0e79c5aa57375f94a) — feat: admin ZIP importer for anonymized community Win Proofs
- 2026-11-14T00:31:27Z · [`bcbb0f6eac3a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bcbb0f6eac3ad949c3e74f00631ac57b779366be) — test: admin-only bulk ZIP import, caption privacy and invalid archive rollback

## PR #32 — MERGED

**Original commits:** 1 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/32/files).

- 2026-11-14T05:43:38Z · [`e6a4461792ca`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e6a4461792caabe349b53be75de79dab387216a5) — feat: surface exact-direction paired-fixture markets in live picks and dashboard

## PR #33 — MERGED

**Original commits:** 4 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/33/files).

- 2026-11-16T02:38:05Z · [`afb46ca02b5c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/afb46ca02b5c002883c6ae104725de6239361fcf) — Enable flexible Free Access windows from minutes to 365 days
- 2026-11-16T02:38:49Z · [`f89781e14026`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f89781e14026b609ebf367e0d727ea7d544cef87) — Add flexible Free Access duration presets and custom-date guidance to admin
- 2026-11-16T02:39:29Z · [`d6d41a30c41a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d6d41a30c41a39eaa794ef4b98f5c36eef5320e4) — Test seven-day and custom nine-day releases, market gating, and signup independence
- 2026-11-16T02:42:02Z · [`01d8a6eb8b23`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/01d8a6eb8b232348f9d229c1ed0721ab25ea3ceb) — Fix wall-clock-dependent premium test that expired on Nov 15

## PR #34 — MERGED

**Original commits:** 18 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/34/files).

- 2026-11-17T01:53:26Z · [`5d3b3dcd223a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5d3b3dcd223aeeda502ca47dd093b64e13c04441) — feat: shared accessible theme selector and browser-persisted device-aware themes
- 2026-11-17T01:54:34Z · [`3876659ac4ec`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3876659ac4ecb98285ea20b898db8b709bc3b172) — feat: add six coordinated BPV theme palettes and cross-page skin styles
- 2026-11-17T01:54:49Z · [`a2ed2ee1d293`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a2ed2ee1d293d9e45a74940774a0406a15624637) — feat: serve shared theme assets on public versioned routes
- 2026-11-17T01:55:02Z · [`0a92da797b6f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0a92da797b6fc4148df9c0ae45476180d2fff609) — feat: enable shared appearance picker on index page
- 2026-11-17T01:55:06Z · [`dbc073b7834c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dbc073b7834ca4036bdaf6c0f1dbb113a1ff39af) — feat: enable shared appearance picker on admin page
- 2026-11-17T01:55:09Z · [`a954b7dd7675`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a954b7dd767571cae3561d5407bf4af7eb86f569) — feat: enable shared appearance picker on client page
- 2026-11-17T01:55:13Z · [`5b783df06e56`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5b783df06e56bb4559554662b6ecdc9150d6c065) — feat: enable shared appearance picker on login page
- 2026-11-17T01:55:16Z · [`970ae5db33d4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/970ae5db33d4a3b7a9353a6c8833740e03af656b) — feat: enable shared appearance picker on signup page
- 2026-11-17T01:55:19Z · [`1f431515a5de`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1f431515a5de677d3bf8e0233fed3df2d4354026) — feat: enable shared appearance picker on market page
- 2026-11-17T01:55:30Z · [`3449d41246ce`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3449d41246ceff468a3aec91f11ce43b7c9b1d44) — feat: enable shared appearance picker on picks page
- 2026-11-17T01:55:34Z · [`aeef27c7e5ce`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/aeef27c7e5ce848477db785b55140fc3420c9713) — feat: enable shared appearance picker on purchase page
- 2026-11-17T01:55:37Z · [`d27ef5c8fd18`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d27ef5c8fd18036086d634ac7c44783e780657fa) — feat: enable shared appearance picker on partners page
- 2026-11-17T01:55:40Z · [`cee35a92f7fc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cee35a92f7fc95f9ade7ad3376785db4c8914b59) — feat: enable shared appearance picker on activate page
- 2026-11-17T01:55:44Z · [`ebb5a6310749`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ebb5a6310749bbe43c01d83c02daba9b6f056fb3) — feat: enable shared appearance picker on access-link page
- 2026-11-17T01:55:47Z · [`af7579224db3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/af7579224db35a2a2275ae1b4120770e640985b6) — feat: enable shared appearance picker on password-setup page
- 2026-11-17T01:56:24Z · [`13ca9882ab08`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/13ca9882ab08a03e6bb17710f8db394f290f3fc7) — test: all BPV pages share accessible theme assets and preserve guest access
- 2026-11-17T01:57:14Z · [`882bbec9c8da`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/882bbec9c8da8e641ea24afd97e5faa446a79547) — refine theme accents and remove unused page selector
- 2026-11-17T01:57:48Z · [`c8b5bf75c093`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c8b5bf75c093e71cae6e490f1f77c3b4a005f5bc) — Fix explicit light palette metadata and theme regression test

## PR #35 — MERGED

**Original commits:** 3 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/35/files).

- 2026-11-17T02:06:48Z · [`f5a676d68f7e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f5a676d68f7e7594158320e58367ea2f528e8397) — feat: add Stadium Neon to saved theme choices and dark browser chrome
- 2026-11-17T02:07:51Z · [`6d7dbbdc303f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6d7dbbdc303f83d363b3c7ced1517c0676a3072c) — style: create Stadium Neon football-night theme with emerald glass panels, pitch lights and gold VIP accents
- 2026-11-17T02:08:08Z · [`c98b645e359d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c98b645e359dd3e872b3f6147d20e001d7cd3586) — test: verify seventh Stadium Neon palette, dark mode and no fake statistics

## PR #36 — MERGED

**Original commits:** 6 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/36/files).

- 2026-11-17T02:25:43Z · [`69d94c93c84d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/69d94c93c84d3167221a002c1808c5d0424fa367) — fix: theme all client panels and add responsive Stadium Neon dashboard grid
- 2026-11-17T02:26:47Z · [`7fbba080db6d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7fbba080db6d580e6f1dfe7f148d16e74d001bfe) — feat: render screenshot-inspired Stadium dashboard with real picks, account stats, research and manual ROI calculator
- 2026-11-17T02:27:03Z · [`3a3d86560d91`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3a3d86560d91ac86d0e0d8a6ed278f38acc4a7f0) — feat: serve client Stadium dashboard enhancement as public static asset
- 2026-11-17T02:27:15Z · [`c7aa85327c3c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c7aa85327c3c4d8ab9699984239e3f759ee20843) — feat: add live Stadium layout enhancement to client page
- 2026-11-17T02:27:19Z · [`ab686d8c62e6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ab686d8c62e62429fd40b9801ae8c087580292b5) — feat: add live Stadium layout enhancement to picks page
- 2026-11-17T02:27:48Z · [`eabaae72341e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/eabaae72341ed3a8c17ddfbbfd0c55222fe93a8b) — test: opt-in stadium layout, mobile design, themed cards, real APIs and safe ROI calculator

## PR #37 — MERGED

**Original commits:** 6 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/37/files).

- 2026-11-17T02:41:42Z · [`928936672144`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/928936672144db3a1bf95a498a9e7873f85a92df) — fix: make Stadium sidebar routes valid, persistent across markets and responsive to section links
- 2026-11-17T02:42:00Z · [`4de5838c643c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4de5838c643c5824688b616ba9282a13bed16883) — fix: give all-market research section a real navigation target
- 2026-11-17T02:42:03Z · [`24533638046e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/24533638046e59ee78c112019ef730ed34edec60) — fix: keep Stadium navigation available on all four market pages
- 2026-11-17T02:42:17Z · [`084d47ad4eb3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/084d47ad4eb3ea3fd90fbcd24df9321ed9f0070d) — fix: persistent, clickable Stadium sidebar on all market routes and mobile
- 2026-11-17T02:42:47Z · [`d25e5b60fcc7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d25e5b60fcc76afc809e7239469cf3e1ce76c42f) — fix: retain administrator access when Stadium replaces original client header
- 2026-11-17T02:43:27Z · [`66f1a0ec0013`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/66f1a0ec00137c233f4595ce11cc942f86c291ee) — test: verify every Stadium nav destination, persistent market layout, VIP fallback and admin link

## PR #38 — MERGED

**Original commits:** 11 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/38/files).

- 2026-11-17T04:27:15Z · [`c1978f2ee781`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c1978f2ee781d93ed7273955b1cd787bc0e956b0) — feat: replace Stadium sidebar with functional cross-theme BPV pill navigation
- 2026-11-17T04:27:46Z · [`f4210c0891d7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f4210c0891d7eb767216f759bab782caa232a362) — style: replace sidebar with consistent pill navigation across all BPV themes and devices
- 2026-11-17T04:28:25Z · [`77c19db3986a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/77c19db3986a4913588bf15d44f49be423d1d514) — fix: show market page instead of silently redirecting Free members without email; retain API access gates
- 2026-11-17T04:28:47Z · [`514d3d11c751`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/514d3d11c7514927a63b4a0e8e3a4d5fb9a0a3d9) — ux: explain locked Free markets on page instead of making prediction buttons appear broken
- 2026-11-17T04:28:56Z · [`a820f2c50036`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a820f2c500369544604746356436e4f838a2ab4b) — style: add theme-aware market access explanations without changing permission rules
- 2026-11-17T04:29:25Z · [`4d1c3a6cba0e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4d1c3a6cba0e4f2c8da4486c25efa29ca28c74f2) — test: verify full functional pill navigation and market access messaging
- 2026-11-17T04:29:48Z · [`fe8b16b4f339`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fe8b16b4f339508b0276b3d29d283651f4b381d2) — test: ensure authenticated pill links work while Free predictions remain gated
- 2026-11-17T04:31:27Z · [`f99ae69b3903`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f99ae69b3903545aaf517ac586ff10f47222c629) — test: market pages remain accessible while data stays subscription gated
- 2026-11-17T04:31:30Z · [`212c30ab4090`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/212c30ab40908fe8d12bbbf6e4bcb2af0d971fde) — test: market pages remain accessible while data stays subscription gated
- 2026-11-17T04:31:33Z · [`0f35e7dbd9cc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0f35e7dbd9cc06c65d42c3f38b9f82522582a18e) — ux: clearly distinguish graded picks from verified wagers
- 2026-11-17T04:32:05Z · [`0c3375e713d1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0c3375e713d119885b134592e43bf0820790a842) — fix: show VIP empty state so navigation is useful when no premium selections exist

## PR #39 — MERGED

**Original commits:** 4 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/39/files).

- 2026-11-17T04:37:21Z · [`5d76f0a41526`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5d76f0a41526c30544c3fdfa4afa38755781d213) — fix: restore vertical left sidebar containing every navigation link; add accessible mobile drawer
- 2026-11-17T04:38:01Z · [`816de62a18e2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/816de62a18e2260ba894a2b9915e6b5b7bf325b6) — style: restore sticky left sidebar for every theme with responsive hamburger drawer and Stadium Neon finish
- 2026-11-17T04:38:57Z · [`582b9796030a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/582b9796030a70d8cb4542b1b22f3a53df7a00ef) — test: verify full vertical sidebar and responsive mobile drawer
- 2026-11-17T04:39:07Z · [`046b6a83da1f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/046b6a83da1fec70147796222b1694f9bf4a696c) — test: assert shared sidebar asset rather than retired horizontal pill navigation

## PR #40 — MERGED

**Original commits:** 8 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/40/files).

- 2026-11-17T06:04:30Z · [`9ef7d2387b8c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9ef7d2387b8ce38572837ff355c50fedf4c7a956) — fix: place market main beside sidebar instead of below it in Stadium grid
- 2026-11-17T06:04:53Z · [`389a481b3afe`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/389a481b3afea7799d11195a8a4d34b6105e8611) — feat: conservative featured H2H selection with exact venues and independent validation
- 2026-11-17T06:05:09Z · [`8cf9cb01e3b9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8cf9cb01e3b98acb98f62fc560ac734636d28ec4) — feat: expose small-sample H2H featured shortlist without altering existing predictions or access gates
- 2026-11-17T06:05:30Z · [`087d246ff7c0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/087d246ff7c03931a1b9c76d236595b97176632b) — fix: show only source-backed featured H2H picks in dashboard recommendations with sample sizes
- 2026-11-17T06:06:09Z · [`462726fe4300`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/462726fe430083836d84978f1a7605b58e73e40d) — fix: source-backed featured recommendations on main client page; remove inconsistent BRE-SUN
- 2026-11-17T06:06:31Z · [`8ccfd43125fe`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8ccfd43125fe9e26b746dbdaf6d861a6b764bcef) — test: strong H2H shortlist by exact direction; BRE-SUN removed and CRY-TOT watch kept separate
- 2026-11-17T06:07:53Z · [`cc5b28ae70bf`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cc5b28ae70bf3b7322e3acb5b2d6fbd38e5a0f5f) — docs: record featured H2H venue counts, BRE-SUN removal and small-sample caution
- 2026-11-17T06:08:23Z · [`5f7655292ea2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5f7655292ea2ed1e544564830812252d5aa67de3) — test: strict featured endpoint returns authorized picks and preserves Free Access rules

## PR #41 — MERGED

**Original commits:** 3 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/41/files).

- 2026-11-17T09:17:35Z · [`4aa977ddba71`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4aa977ddba717cc760b0913f516cbdd6d31d32f7) — Use consistent 20px accessible vector icons throughout BPV sidebar
- 2026-11-17T09:18:36Z · [`6fd1508b2bd8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6fd1508b2bd8f99ab4fc1ff844ece5fa3dc53bfb) — Refine BPV sidebar proportions, readable labels and subtle Neon active states
- 2026-11-17T09:18:59Z · [`764261586993`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/764261586993e2d6146382bdc014c5476ae099b2) — Test consistent outline SVG icons, readable sidebar styling and mobile navigation

## PR #42 — MERGED

**Original commits:** 3 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/42/files).

- 2026-11-17T09:33:04Z · [`e75752f0682e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e75752f0682ea91228c2dd08904e4d9db8a509b7) — style: replace opaque Stadium Neon panels with translucent blurred glass surfaces
- 2026-11-17T09:33:31Z · [`0474e53aacb3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0474e53aacb3bc24e8a55182b17b5926b67ac0ac) — test: verify translucent Stadium glass cards and opt-in theme safety
- 2026-11-17T09:34:49Z · [`801975d9f6fc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/801975d9f6fc83bf165b61518974e4df52a98321) — fix: override legacy opaque client/market panels with translucent Stadium glass

## PR #43 — MERGED

**Original commits:** 20 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/43/files).

- 2026-11-17T10:41:55Z · [`85b4643841c8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/85b4643841c815417dadf8d869568bc28f544fc5) — feat: propagate authoritative betPawa round window in UTC
- 2026-11-17T10:42:01Z · [`cfe5b806c31b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cfe5b806c31b8ed5e18d41198d5b5ed687f0aea3) — feat: propagate authoritative betPawa round window in UTC
- 2026-11-17T10:42:05Z · [`fb73d8267e67`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fb73d8267e672bb0d835c93f3bce42f65e1b5b9b) — feat: propagate authoritative betPawa round window in UTC
- 2026-11-17T10:42:11Z · [`65f0f38503cb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/65f0f38503cb62fb04bf23e6393786e4e25cfcfb) — feat: propagate authoritative betPawa round window in UTC
- 2026-11-17T10:42:16Z · [`1ed3a2184d76`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1ed3a2184d764bc969e4ef42ea661589a9262c94) — db: persist source round window additively without touching history
- 2026-11-17T10:42:21Z · [`e7c5612fc912`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e7c5612fc912de0b0a88e3e23cd53533510436e6) — db: persist source round window additively without touching history
- 2026-11-17T10:42:26Z · [`617e58eac27e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/617e58eac27ea794b68951689623d9689c6396a6) — feat: expose saved picks scheduled round window
- 2026-11-17T10:42:48Z · [`e60c03726de3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e60c03726de3957d2618b73fafd9cc59ddfa4ba2) — fix: import UTC timezone for source round timestamps
- 2026-11-17T10:43:31Z · [`5447f52cfc2d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5447f52cfc2d54d75ec9b3e2a47e0d76f0c545cd) — feat: safely format actual betPawa round windows in EAT; distinguish model-only estimates
- 2026-11-17T10:43:45Z · [`370458a38116`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/370458a38116c116b36b99275f1515931f666a87) — feat: serve read-only round-window formatter to dashboard, markets and picks
- 2026-11-17T10:43:59Z · [`1939682b883d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1939682b883db9c613a8c13e2daa41ffe5861866) — feat: load source-timed matchday formatting on client pages
- 2026-11-17T10:44:05Z · [`5dd7194d915a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5dd7194d915a81ba73f4c33e455ee8a2d4d06730) — feat: load source-timed matchday formatting on client pages
- 2026-11-17T10:44:11Z · [`db71789c4b52`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/db71789c4b52e73a465a15b78668e5793a9f2be9) — feat: load source-timed matchday formatting on client pages
- 2026-11-17T10:44:44Z · [`9d3249437c32`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9d3249437c32774f9f54846a10c1caf46c151cc1) — feat: show precise EAT round window or visibly labeled historical estimates on saved picks and research cards
- 2026-11-17T10:45:11Z · [`d23ea8215bfa`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d23ea8215bfa23378b3f4211edb7fb7d199006d8) — feat: show verified source round windows or clearly labeled estimates for saved selections
- 2026-11-17T10:45:53Z · [`a0edb3a53982`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a0edb3a539828025814816b52c091f9a3e748332) — feat: use betPawa round times in every market, clearly mark model estimates
- 2026-11-17T10:46:43Z · [`48d9794e1b1d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/48d9794e1b1d6ae09e8fb8535b8ed2a24854c7c1) — style: make Stadium cards visibly transparent over illuminated stadium backdrop with good contrast
- 2026-11-17T10:46:59Z · [`bccddb301e48`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bccddb301e48873c237d3a6a6c41034b2010dcec) — fix: force theme and JS asset revalidation so users see live styling updates
- 2026-11-17T10:47:41Z · [`0969449098f2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0969449098f2c42958a711f51e1cc5f20db63853) — test: source round times persisted, legacy estimates labeled, browser assets and Stadium glass
- 2026-11-17T10:49:19Z · [`8fb6eb6051fe`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8fb6eb6051fe8211fe783e942efa865f77a42acf) — feat: show actual EAT next-round schedule above central recommended markets

## PR #44 — MERGED

**Original commits:** 11 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/44/files).

- 2026-11-20T15:49:25Z · [`f240d1499b66`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f240d1499b665b4114ac641b41297a7672e86a03) — feat: resolve actual live virtual season and round from source UTC schedule, never from saved history
- 2026-11-20T15:49:45Z · [`36e682154dbd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/36e682154dbdc94a5b70de4c64c44bef4a8d3694) — feat: authenticated season-status endpoint verifying real betPawa current and upcoming matchdays
- 2026-11-20T15:50:16Z · [`0d35f6f51f46`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0d35f6f51f468f263d0aaae0b32866f6f058fa7d) — feat: preserve owner's exact reviewed TOT-CHE, TOT-CRY, CRY-TOT and AST-CRY H2H research watchlist
- 2026-11-20T15:50:44Z · [`ec9cafdf72d5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ec9cafdf72d5cd02dbbd8e921964ec6076c24959) — feat: deliver user's historical H2H shortlist separately from verified upcoming model picks
- 2026-11-20T15:51:35Z · [`9e4fbc692bc9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9e4fbc692bc972c3cfcc99a618ef05ffe328ab2d) — ui: separate current season status, current saved picks, and historical H2H research
- 2026-11-20T15:52:57Z · [`ba4195b94119`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ba4195b94119939df9fa1aff8d52862c1cd8ee16) — fix: show verified current-season picks only and preserve requested H2H catalog as clearly historical research
- 2026-11-20T15:54:01Z · [`6a79f0c2b13c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6a79f0c2b13c43d1a8ba211e8c0aa352c821f3bc) — fix: include round ID so upcoming recommendations can be checked against official active/next rounds
- 2026-11-20T15:54:24Z · [`9074bf735b40`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9074bf735b403add47eae9e09e09423112f8b2e6) — fix: verify candidate against official active OR next round ID without falsely rejecting current betting round
- 2026-11-20T15:54:53Z · [`b5e115dd3e89`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b5e115dd3e89449cd89ac87c22156480c8eb3047) — style: distinguish verified current-round picks from owner's archival H2H shortlist
- 2026-11-20T15:55:46Z · [`4563e4f39fd6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4563e4f39fd6ad3cb179ae26f9e0e7ccdeda3faa) — feat: refresh virtual season every minute, recheck selected picks only on round changes
- 2026-11-20T15:56:26Z · [`56e906571ea9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/56e906571ea9d4aace41f307ad42d2ae83a5a7ee) — test: confirm official current season, block stale/future, preserve requested archival H2H watchlist

## PR #45 — MERGED

**Original commits:** 7 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/45/files).

- 2026-11-21T06:51:58Z · [`4266fcb6a4f1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4266fcb6a4f175dd44a7bf3e3f68e4252bb57b5c) — Add conservative Double Chance quote screening research module
- 2026-11-21T06:52:10Z · [`907aa9ed5b9e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/907aa9ed5b9eb553f35d56de803b03dc6a415bcd) — Screen next-round Double Chance prices before market close
- 2026-11-21T06:52:26Z · [`42e9e8c4b096`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/42e9e8c4b0965b910c086263226872a39980e000) — Expose experimental Double Chance research to VIP dashboard and admin catalog
- 2026-11-21T06:52:37Z · [`dbd71a0f3958`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dbd71a0f3958a3f585f11b3844ecb0e7d7664f64) — Expose VIP access flag for DC research presentation
- 2026-11-21T06:52:49Z · [`ff670bfad057`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ff670bfad057f51c91120e2f958b1525652e68aa) — Show clearly labelled odds-filtered 12 and 1X research on member dashboard
- 2026-11-21T06:53:05Z · [`472efc5c9940`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/472efc5c9940fb5318001cd817f97a06152cae62) — Test Double Chance live quote selection and experimental-only access
- 2026-11-21T06:53:27Z · [`407398b1539b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/407398b1539be10278201bba05f9a4cacc0a50c7) — Suppress cached Double Chance candidates when trading closes

## PR #46 — MERGED

**Original commits:** 17 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/46/files).

- 2026-11-21T07:32:06Z · [`2b980a87d35c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2b980a87d35cb935aaea3235c28bc518fb96fedb) — Adapt qualified Double Chance quotes into 1X2 market predictions without a profitability gate
- 2026-11-21T07:32:23Z · [`b56072feda9d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b56072feda9d3b9bbc8db40037b7941a455f1a95) — Add canonical 1X2 market and expose E011 12/1X candidates as saveable, gradable selections
- 2026-11-21T07:32:32Z · [`233db7c9ede7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/233db7c9ede715ff2d74288b6c7068b859054ef2) — Grade 1X/X2/12 correctly and include all 1X2 options in legacy-safe market history
- 2026-11-21T07:32:39Z · [`b5066590a922`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b5066590a9228740e84734b19a0ac07f8dc0adfb) — Classify saved 1X2 and Double Chance picks together without migrating older records
- 2026-11-21T07:32:58Z · [`2aba5870f0e3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2aba5870f0e38214bef1bfa2acbc8ea815b8476b) — Rename market header and browser navigation to 1X2 with result and Double Chance legend
- 2026-11-21T07:33:17Z · [`1e39b0a9d055`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1e39b0a9d0551730ace28f42391cb80a609c3d5a) — Display 1X2/Double Chance options, experimental hit rates, and multiple signals per fixture
- 2026-11-21T07:33:25Z · [`8ab7eddb1962`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8ab7eddb19627adcc7580e8fb09828a0966bdda0) — Rename shared sidebar WINS to 1X2 with canonical market route
- 2026-11-21T07:33:39Z · [`20329ad2a988`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/20329ad2a988b62bad2b33b4efa382d6750169c7) — Link dashboard Double Chance research and renamed 1X2 market without ROI screening
- 2026-11-21T07:33:48Z · [`61f1b4516dc4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/61f1b4516dc4018b84851058256a4a2482c5a0b4) — Label historical saved full-time and Double Chance selections as 1X2 in My Picks Hub
- 2026-11-21T07:34:30Z · [`375a7c47fe26`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/375a7c47fe260671de0b3fede4471af777dbd50b) — Add end-to-end 1X2, Double Chance grading and backward compatibility tests
- 2026-11-21T07:34:54Z · [`314bf0e32bc3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/314bf0e32bc3115223d999e6808948527b0ae854) — Keep old WINS links redirecting while preserving sign-in checks
- 2026-11-21T07:35:09Z · [`24518d588b7b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/24518d588b7b7e31e161f1410aef78d2cbf5221b) — Update stadium sidebar route checks for 1X2
- 2026-11-21T07:35:16Z · [`9f943bbe5f06`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9f943bbe5f063f9cf502bc5d1c42a49e53564a99) — Test canonical 1X2 navigation and backward-compatible WINS route
- 2026-11-21T07:35:26Z · [`a18870d57e25`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a18870d57e25b283d80741c6dceb95c596ff3277) — Authenticate page session explicitly in 1X2 integration test
- 2026-11-21T07:35:41Z · [`58b1bd237159`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/58b1bd237159de52732f4963e638d42b83718602) — Avoid dropping exact-band DC candidates after displayed probability rounding
- 2026-11-21T07:36:28Z · [`08145b2b4912`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/08145b2b4912030d9e913194c9231027b274c581) — Give restricted-member test a realistic account key
- 2026-11-21T07:36:49Z · [`dff166821e58`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dff166821e581cc53688e5096edb5caa56ccc0d6) — Provide complete mock prediction metadata in 1X2 integration test

## PR #47 — MERGED

**Original commits:** 5 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/47/files).

- 2026-11-21T08:38:00Z · [`e0dd89e229fd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e0dd89e229fd4ea3619a49b910b4c4a1224dab16) — Keep existing sidebar order and correctly highlight active 1X2
- 2026-11-21T08:38:04Z · [`97ff96b80448`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/97ff96b8044883cce285870e57ed29136af33ed9) — Refresh sidebar asset without changing its layout
- 2026-11-21T08:38:06Z · [`053921da6b6c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/053921da6b6ccaa7d2367b7adfd323e6a2d777ad) — Refresh sidebar asset without changing its layout
- 2026-11-21T08:38:09Z · [`2cf941d44f6c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2cf941d44f6cf662b02555280b392c3b460d8922) — Refresh sidebar asset without changing its layout
- 2026-11-21T08:38:11Z · [`a48644c18ba5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a48644c18ba5bbc7178e9964dc22dcf546093e15) — Regression-check 1X2 active sidebar and cache-busted layout

## PR #48 — MERGED

**Original commits:** 5 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/48/files).

- 2026-11-21T10:32:05Z · [`c14c7aadd613`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c14c7aadd613d6aa0b3233b51c04e220aef471bd) — Allow admin-selected 1X2 in free releases without changing legacy defaults
- 2026-11-21T10:32:09Z · [`590665b99274`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/590665b992749713c59e876f2230a1215bee3b19) — Show 1X2 option in Free Access editor; preserve existing defaults and navigation
- 2026-11-21T10:32:11Z · [`6e07ec0879ba`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6e07ec0879ba9fa2fc0937629e2198c1cf96ed60) — Expose admin-authorized 1X2 with public market code in free status
- 2026-11-21T10:32:31Z · [`7dc63f45613e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7dc63f45613ed53f48586beb4a008bd1ebb9e0ce) — Accept public 1x2 alias while storing canonical wins market
- 2026-11-21T10:32:44Z · [`6c6488556681`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6c64885566810fdc727f6f30f530864fdc252af0) — Test opt-in 1X2 free releases, canonical market alias, and VIP privacy

## PR #49 — MERGED

**Original commits:** 17 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/49/files).

- 2026-11-29T05:44:46Z · [`307e8480e3f9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/307e8480e3f9d1e85f3fc3f0f01d7a6f3bbf93cb) — Add lookahead-safe pattern inversion research engine
- 2026-11-29T05:44:53Z · [`b27007ed77b5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b27007ed77b5fecc574f5e78b4ac2ff480ca3a26) — Expose secured admin-only rotation research API and page
- 2026-11-29T05:45:07Z · [`2cdb4622945d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2cdb4622945d0e85499dfd748d6cb28998388d07) — Add admin Rotation Lab CSV upload and research dashboard
- 2026-11-29T05:45:22Z · [`75a962bb5fc8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/75a962bb5fc8356e8117e7b736b9291b8f741449) — Test trigger ties, next-round selection and lookahead isolation
- 2026-11-29T05:45:27Z · [`427ce8e6cf8b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/427ce8e6cf8b6bb6ba119c58fa84b2aa57e1bca2) — Link new research lab without modifying admin navigation tabs
- 2026-11-29T05:45:40Z · [`a52b15104211`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a52b15104211ab64fb9e37d5031de1c62c5fb381) — Apply existing same-origin safeguard to rotation lab research POST
- 2026-11-29T05:46:01Z · [`bd8e9aefbf8e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bd8e9aefbf8ed4d17faee0ddd47725d5c25d10f1) — Allow rolling inversion selection to carry across seasons
- 2026-11-29T05:46:35Z · [`b8fa422e5f16`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b8fa422e5f163dfa2c7075c71549a1b13741ce4b) — Read completed multi-league rounds from BPV's existing settled cache
- 2026-11-29T05:46:39Z · [`63619c3bf65a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/63619c3bf65aa7a7b6eaf0981c75b2432cd33894) — Expose secured research of BPV's collected settled rounds
- 2026-11-29T05:46:53Z · [`85b0c2a7b958`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/85b0c2a7b9587132dc167a1e55ded81b33c7f68d) — Add analysis button for settled rounds collected by BPV
- 2026-11-29T06:02:24Z · [`9a03623a2217`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9a03623a22171fb5861f70169232ee4dc91d94e6) — Add readable per-league inversion hunt with separate winner loser both and position tests
- 2026-11-29T06:02:34Z · [`8ba13480544e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8ba13480544e679d4723fb91ab0762cfe96a6a55) — Add admin-only one-tap Pattern Test hunt API
- 2026-11-29T06:02:51Z · [`8a1712a2c2e4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8a1712a2c2e413ccd13645feec458db72d8db098) — Add Pattern Test admin tab with one-tap all/individual-league hunt and result cards
- 2026-11-29T06:03:03Z · [`a194b355ee58`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a194b355ee58d9e2730af098a70c525cbad69317) — Test Pattern Test summary, both-team semantics and league filtering
- 2026-11-29T06:03:26Z · [`2fc71bcd43cd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2fc71bcd43cdfdc7976b615fa78c5e3d5a4c3fd2) — On admin hunt request fetch a bounded set of missing finished rounds
- 2026-11-29T06:03:33Z · [`c1b289382786`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c1b289382786af3c748b90f3fe7cd285913478d1) — Refresh bounded completed source rounds before admin Pattern Test analysis
- 2026-11-29T06:03:47Z · [`ba2656421dfe`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ba2656421dfe1924069febe8e92694f3f062b24c) — Show source refresh coverage in Pattern Test results

## PR #50 — MERGED

**Original commits:** 12 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/50/files).

- 2026-11-29T06:29:55Z · [`d819821711ca`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d819821711ca9ae8b839642f9ef3bc03731a656b) — Implement season-by-season source history research with progress and verified next-round watchlist
- 2026-11-29T06:30:04Z · [`b3e8f5e05cc5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b3e8f5e05cc5d480940a8307d921ec03670d147a) — Add secured start and progress APIs for season-by-season pattern research
- 2026-11-29T06:30:25Z · [`38feaa33a9e5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/38feaa33a9e50ae856856c848cce0fd1a0ccc724) — Show past-season hit rates, current streak and verified next-round selections with collection progress
- 2026-11-29T06:30:42Z · [`7b8516edfe7e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7b8516edfe7e7607b0c48661f491063e1d02d84a) — Test per-season rule selection and real next-round fixture targeting
- 2026-11-29T06:30:53Z · [`3d6db5a02311`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3d6db5a0231115dc34fa904f19b73aff51ec6e05) — Prevent next-round selection from stale cached matchdays
- 2026-11-29T06:31:01Z · [`a9bb574a0ed7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a9bb574a0ed7cf14abc655d29f1c9441759f838e) — Show actual provider matchday and separately verified score coverage
- 2026-11-29T06:31:43Z · [`e9c82af4809d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e9c82af4809d1eea8d7bda7031a23a08b690ceb0) — Count only fully covered historical seasons toward season-consistency figures
- 2026-11-29T06:31:52Z · [`f38c0005e253`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f38c0005e2537da298d2cc36226daf11c0f8e938) — Guard against incomplete past seasons and stale-source next-round selections
- 2026-11-29T06:31:59Z · [`570a29e8bdee`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/570a29e8bdeeb374aa1a43a56865a08f4612bf20) — Make historical coverage and excluded incomplete seasons explicit in admin cards
- 2026-11-29T06:32:36Z · [`19afef776fa2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/19afef776fa2548a0fd52f89121a287976d120b9) — Expose audited source and next-matchday results for each recent current-season pattern event
- 2026-11-29T06:32:43Z · [`81d4c96bcd55`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/81d4c96bcd55c4447fec16bbcb80df80fca5372e) — Let admins inspect each current-season source matchday and its next-round hit or miss
- 2026-11-29T06:33:07Z · [`51e2f0b48c57`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/51e2f0b48c57d45a16f17026a9956d84137ec20d) — Require complete latest betPawa source fixture scores before issuing next-round research picks

## PR #51 — MERGED

**Original commits:** 5 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/51/files).

- 2026-11-29T06:37:39Z · [`acc4426c3bfe`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/acc4426c3bfee3a8340980fe6e43c3a4e0c077b2) — Run a one-time live season study on BPV production and persist audited result
- 2026-11-29T06:38:12Z · [`56611740ce39`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/56611740ce3989505e24bdff7d0ae0cbca41e22d) — Use dynamic historical season counts and require 3+ distinct current matchdays before a watchlist
- 2026-11-29T06:38:20Z · [`9c3ca5ee4a52`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9c3ca5ee4a52fddf402a331cc8d98e3edeee529b) — Show 3/5/10/23 current-season matchday windows and 3-matchday evidence gate
- 2026-11-29T06:38:29Z · [`d47cc2d87a2d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d47cc2d87a2dce2d7de2dbe28965a7284f8be334) — Trigger one-time source history study automatically after production startup
- 2026-11-29T06:38:40Z · [`23befc2b1500`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/23befc2b15006c7eb92592be573b16bd250cb5a7) — Test variable historical season counts and three distinct current-season matchdays

## PR #52 — MERGED

**Original commits:** 1 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/52/files).

- 2026-11-29T06:50:03Z · [`f12309efd1ce`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f12309efd1ce6b969390b024647d0cb5e88ebf30) — Condense Pattern Test cards with key metrics and expandable evidence

## PR #53 — MERGED

**Original commits:** 7 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/53/files).

- 2026-11-29T07:01:11Z · [`3f9867e6c027`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3f9867e6c027eec6a4327e86668c4712b7d63b6f) — Extract exact upcoming betPawa total-goals and BTTS quotes without guessing odds
- 2026-11-29T07:01:26Z · [`3dfe44d20916`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3dfe44d20916c40524e7ab37833848786f2c36cc) — Evaluate multiple markets per upcoming match with real bookmaker odds and separate historical rates
- 2026-11-29T07:01:40Z · [`b7214eb2e55e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b7214eb2e55e118706ad4fe264dfea0f0551573c) — Display alternative Over/Under and BTTS markets with actual odds and tested percentages
- 2026-11-29T07:01:55Z · [`80680dc688e5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/80680dc688e5bf189f8d313a28655f3bf5b4558b) — Test betPawa quote extraction, suspended odds and multi-market next-round comparisons
- 2026-11-29T07:02:25Z · [`8cbdc164aad0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8cbdc164aad0bf15f6d862b801478d7bce41b070) — Match Pattern Test league ordering to betPawa competition display
- 2026-11-29T07:02:28Z · [`04beb0e654d5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/04beb0e654d5a0447a0872ebd88409ced1e13d46) — Match Pattern Test league ordering to betPawa competition display
- 2026-11-29T07:02:39Z · [`6dc9ee174ac3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6dc9ee174ac3adea8af6874d96f761a86278d9bc) — Prevent Pattern Test league order from drifting from betPawa

## PR #54 — MERGED

**Original commits:** 6 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/54/files).

- 2026-11-29T07:06:57Z · [`a1a2c7046736`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a1a2c70467365acec12d5d5d5229cbf18f28e07f) — Hide sub-50% historical and current markets; only show qualifying alternatives
- 2026-11-29T07:07:21Z · [`f4a9aeef9e05`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f4a9aeef9e0570752dbe63880ea0002dd354547e) — Recognize more real betPawa full-time goal market labels without guessing quotes
- 2026-11-29T07:07:42Z · [`e4a26a9f669a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e4a26a9f669a43b04fb38c6c8cee209d0a470ef8) — Test strict sub-50% market filtering and expanded betPawa goal-market labels
- 2026-11-29T07:08:05Z · [`dee6394dc535`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dee6394dc5356d1b0bffc5ecfe913d0ac3db6162) — Require at least 60% in past or current history for a listed market
- 2026-11-29T07:09:04Z · [`fedb76eb6062`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fedb76eb6062abf436d3f49a7ad623a8494dff67) — Correct expected Over 3.5 outcome in five-goal test fixture
- 2026-11-29T07:09:21Z · [`4aff62fe8744`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4aff62fe87448489d439c1ae21a6210dfab449f2) — Limit primary view to 3 strong markets and clearly label missing live prices

## PR #55 — MERGED

**Original commits:** 11 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/55/files).

- 2026-11-29T13:00:12Z · [`8e0c79c2fa7f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8e0c79c2fa7f6888b3c5b57a69b0ac748bae38e1) — Add atomic admin-selected multi-pick publishing through existing Premium Picks database
- 2026-11-29T13:00:20Z · [`4d2f805e80fb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4d2f805e80fb277a0d8623bb34c48a66b2aa0c7c) — Include provider-verified next-round trading window and round identity in Pattern Test report
- 2026-11-29T13:00:28Z · [`12a8f037f148`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/12a8f037f1486dcbac934e76291b5a5a7a4c9d92) — Provide authenticated same-origin bulk Pattern Test to Premium Picks publishing API
- 2026-11-29T13:01:02Z · [`6a24565caaf9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6a24565caaf9e72170c7ea9890bd5aff501ca865) — Add manual multi-select next-round markets and confirm-to-publish toolbar to Pattern Test
- 2026-11-29T13:01:36Z · [`05b81a6e6503`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/05b81a6e6503942e128b8cefbf8765134d36b23f) — Support real-time goal lines in bookmaker specifier fields and expose safe market-label diagnostics
- 2026-11-29T13:01:54Z · [`8350dde6a07e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8350dde6a07e2da4e128ab3e4e16da0ea161b1c5) — Allow on-demand fresh exact-round odds retrieval without rerunning season research
- 2026-11-29T13:02:01Z · [`82fea3559117`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/82fea35591178481133d47d675fef5926fbdb659) — Add admin-only fresh odds refresh API for current virtual matchday
- 2026-11-29T13:02:23Z · [`991f4334a69e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/991f4334a69e1c0c85b07bb296ea01309eb27ce8) — Add on-demand live bookmaker odds refresh and private market diagnostics
- 2026-11-29T13:02:50Z · [`1dc5830d0ebe`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1dc5830d0ebeb1f9161ba589f2dd28d5feec8fba) — Test admin-only bulk publish, exact market selection, atomic rollback and stale-round safeguards
- 2026-11-29T13:02:58Z · [`8e04bf1a0ace`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8e04bf1a0ace205db2db9f721b4c14fc1da24db7) — Cover full-time goal lines carried in actual price specifiers and safe market debugging
- 2026-11-29T13:03:56Z · [`588a2975ee1a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/588a2975ee1a0336ce1842f4d294367e6a1dd80e) — Correct stale-window test to use expired same-day EAT source round

## PR #56 — MERGED

**Original commits:** 20 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/56/files).

- 2026-11-29T15:21:34Z · [`388a7c7bb5df`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/388a7c7bb5df9ab213d435ab0fa2a3fb7d5f339f) — Support validated multi-league Pattern Test selections with canonical display order
- 2026-11-29T15:22:02Z · [`57178b6ff946`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/57178b6ff946b97a6d45822310d3d215d54ffb51) — Add mobile-friendly checkbox multi-select for Pattern Test leagues
- 2026-11-29T15:22:11Z · [`6d2cef8bb384`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6d2cef8bb384b1195a98f24dc57beed90fc81285) — Test multi-league report filtering, deduplication and invalid selections
- 2026-11-29T15:22:36Z · [`773f41335041`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/773f4133504199c3d87585ccae3efedd54869e1a) — docs: record combined-league Pattern Test behavior and acceptance checklist in Claude handover
- 2026-11-29T15:22:50Z · [`ac375f31f678`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ac375f31f6788969edacc96faeed80678e84344d) — Add admin UI regression for independent multi-league selector
- 2026-11-29T15:23:59Z · [`a1d0826742af`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a1d0826742afdb11256328e524be49790d7582a7) — Migrate premium entries transactionally to one row per fixture and market; allow multi-market batches
- 2026-11-29T15:24:12Z · [`e898e1ac8ec5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e898e1ac8ec5cda331d3e5afd98e44fbba312746) — Allow multiple checkbox markets per fixture and publish all selected choices in a batch
- 2026-11-29T15:24:23Z · [`513c50c8b04d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/513c50c8b04db8a492c47080e382abab1cdb4be8) — Test different markets on one fixture, duplicate market denial and atomic publication
- 2026-11-29T15:24:36Z · [`0f2cccef352e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0f2cccef352edfa7e6dcb362a46cbb7c3f0b13fb) — Regression test transactional premium uniqueness upgrade preserving legacy IDs and audit fields
- 2026-11-29T15:25:10Z · [`f44a1ba19699`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f44a1ba1969952f3056d06f7301f703523de25a4) — docs: document multi-market same-fixture premium publishing and safe schema migration
- 2026-11-29T15:26:05Z · [`64d421523956`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/64d421523956c1312debfc25c08757aa49971444) — Persist checked Pattern Test market entries to existing per-account My Combo results ledger
- 2026-11-29T15:26:31Z · [`74c8b0331159`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/74c8b033115905a5bc37a9e7ec503bf4d477ce53) — Allow official settled score retrieval for My Combo across all seven leagues
- 2026-11-29T15:26:42Z · [`a9648f63b99a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a9648f63b99a27b9e1ad28c9025c024337748341) — Add verified Pattern Test to personal My Combo API and exact-round official result refresh
- 2026-11-29T15:26:54Z · [`b60b21f6d01a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b60b21f6d01a12573875eeb66840122c46880ce2) — Add My Combo action beside bulk Premium Picks publisher for selected markets
- 2026-11-29T15:27:08Z · [`5b9dc50c0ad4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5b9dc50c0ad4dc3c4007f9f19b08321217157074) — Test per-account Pattern Test My Combo selections, duplicate handling, and official grading
- 2026-11-29T15:27:29Z · [`15a3b4dc94a7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/15a3b4dc94a706f53a270022c8edb7d1d45a01a7) — Keep existing duplicate-error contract after multi-market premium migration
- 2026-11-29T15:27:47Z · [`f21ce3323466`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f21ce33234666834b2752d696ea993ca9b5cd081) — Automatically check official My Combo outcomes after known round close while picks hub is open
- 2026-11-29T15:28:08Z · [`ff0d8e5013c4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ff0d8e5013c4322083001a020962f40e39054869) — docs: add current personal My Combo pattern selections and official outcome tracking to Claude handover
- 2026-11-29T15:28:35Z · [`1c4dbecebbbb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1c4dbecebbbb97df5bef6a448e45ad5e3482baeb) — Tag Pattern Test combo entries for targeted multi-league settlement without affecting legacy picks
- 2026-11-29T15:28:44Z · [`8f576b63b622`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8f576b63b6222dc74df583582055f2d79756abe1) — Preserve existing picks refresh behavior and additionally grade Pattern Test combos from exact settled rounds

## PR #57 — MERGED

**Original commits:** 16 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/57/files).

- 2026-11-29T16:42:02Z · [`3bb73eb4fc83`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3bb73eb4fc83d32d71486b3d6d0c93dd415288ea) — Persist verified league per Premium pick and preserve legacy records, newest first
- 2026-11-29T16:42:26Z · [`fb25d7101c1f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fb25d7101c1fe4efa6c25a9727670bfe6e9c5ecd) — Retain source fixture position for robust cross-league Premium results matching
- 2026-11-29T16:42:49Z · [`1e35435fd69d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1e35435fd69d4ffdd81b2094bb19ad0849051ed8) — Persist Premium settlement grades, match source league/position, and retain recent history
- 2026-11-29T16:43:11Z · [`b143176768ed`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b143176768ede4ea22cc320cbd08b3098d715388) — Replace stale November 13 banner with actual Premium pick dates and leagues; show recent history
- 2026-11-29T16:43:34Z · [`e5ff9c0cd876`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e5ff9c0cd8761e74e93475fc9c1110f730e1372c) — Test cross-league Premium settlement and durable grades across restarts
- 2026-11-29T16:44:29Z · [`f8f39531c539`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f8f39531c539f6e0f203fefd17ff6657cf5c84ae) — docs: record Premium Picks stale date and cross-league settlement root causes and fix
- 2026-11-29T16:44:58Z · [`9663949c8b7d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9663949c8b7dcb3625160d531f05717317edd7f6) — Preserve snapshot iteration ordering and original EAT status contract
- 2026-11-29T16:45:02Z · [`15b80236f41c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/15b80236f41c49468207ca164857d3dc810d1d9f) — Assert cross-league round requested alongside preserved historical picks
- 2026-11-29T16:45:05Z · [`ffdacd3f6ce1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ffdacd3f6ce133292aec38800b423f2e645acdb8) — Sort Premium pick rows newest-first in UI without changing snapshot API
- 2026-11-29T16:46:04Z · [`8de538a6c37d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8de538a6c37d27768948d946c75dd7e49ce6cf09) — Expose league in manual Premium Picks publisher for accurate cross-league settlement
- 2026-11-29T16:46:07Z · [`a819f7a04281`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a819f7a0428171129d45a9f6893e0547ac287047) — Accept optional league in Premium Picks admin publish/edit API
- 2026-11-29T16:46:36Z · [`711cffba31d7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/711cffba31d7a221fe25270d971fb3ec4f25c708) — Update Premium tests for 30-day audited history and nullable stored FT score
- 2026-11-29T16:46:49Z · [`4d6c7aa3ccd2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4d6c7aa3ccd20ad6eb0bcd3fc56b8b8f88a42aa7) — Invalidate stored Premium grade when admin edits fixture identity or selection
- 2026-11-29T16:48:03Z · [`6e4a479e7038`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6e4a479e7038f24a144f5c05250ea4a7e8634643) — Keep older Premium picks in optional history while showing today's picks by default
- 2026-11-29T16:48:28Z · [`964bfff80ac0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/964bfff80ac06766c1d5c39a56e0b90eb4ec3a9f) — Prioritize current settlement and stop unnecessary week-old source polling
- 2026-11-29T16:48:49Z · [`1ee68e698109`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1ee68e698109e00769942b575152c9a2804d7ea7) — docs: describe Premium current/history split, manual league selection and durable outcomes

## PR #58 — MERGED

**Original commits:** 3 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/58/files).

- 2026-11-29T17:25:45Z · [`a8e8941649bd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a8e8941649bd50e3477dcf540ee75487b323b870) — Add dedicated Latest Picks and Past Results tabs; show only most recent round with settled FT results
- 2026-11-29T17:26:00Z · [`7bcede208b96`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7bcede208b9648cfa204e1bd50ae8ea69015a196) — Test VIP tab structure and exact newest matchday selection
- 2026-11-29T17:26:14Z · [`c6df49572889`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c6df495728893cee795f801ffef0bc7131162936) — docs: record VIP latest-round tab, separate Past Results and post-settlement visibility

## PR #59 — MERGED

**Original commits:** 7 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/59/files).

- 2026-11-29T17:41:28Z · [`5122008f5355`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5122008f53558a6a8e0d4d6aef0e5a78c5843009) — Keep public 50k fixture cap while supporting bounded server-owned historical batches
- 2026-11-29T17:41:50Z · [`6b8970c97d03`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6b8970c97d035a76b0724c366a0960d39111c8e6) — Normalize bounded trusted settled archive beyond 50k; restrict to source seasons and chosen leagues
- 2026-11-29T17:42:23Z · [`911af83afe58`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/911af83afe58f6018d9f6440c8e366c083eb64cd) — Unify client dashboard sidebar, stats and recommendation layout across every theme; retain palette variations
- 2026-11-29T17:42:47Z · [`44d535228096`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/44d5352280960e12935828663e3070731aa4422c) — Document unified dashboard structure independent of selected color theme
- 2026-11-29T17:42:59Z · [`4eac549bec8b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4eac549bec8b735b2c381ca8c38448ef5c1a477f) — Cover 50k public analysis limit, trusted cache capacity and selected league filtering
- 2026-11-29T17:43:10Z · [`cf9fb256effd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cf9fb256effdc9d6162060bfe2b919402258451c) — Protect unified BPV feature layout for every color theme
- 2026-11-29T17:43:27Z · [`815359c5c2ed`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/815359c5c2ed522224c44bb7460266f614ee908d) — docs: explain 50k historical cache failure and cross-theme workspace parity

## PR #60 — MERGED

**Original commits:** 10 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/60/files).

- 2026-11-29T17:58:40Z · [`c636316de12f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c636316de12f54ff5dae902669cf2e8d6ab59826) — Add persistent desktop sidebar minimize and expand controls across BPV themes
- 2026-11-29T17:58:56Z · [`b7111273fa07`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b7111273fa0741970bb71283ff450a63f761d04b) — Add theme-aware hover, press, refresh spinner and compact sidebar styling
- 2026-11-29T17:59:10Z · [`879be67c2144`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/879be67c214407e18b892a5dc330f775ca08baa4) — Provide shared accurate async refresh animation and immediate click feedback for every BPV theme
- 2026-11-29T17:59:46Z · [`c90372eaa207`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c90372eaa20768614189f77f40a7c3ebbe42e475) — Show league for every VIP pick in latest and past results; animate dashboard refreshes
- 2026-11-29T17:59:59Z · [`d7145dec0f61`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d7145dec0f616f5149d11eb56dda543b3945c2fb) — Animate genuine async refresh actions without changing business logic
- 2026-11-29T18:00:02Z · [`d91d0df23a61`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d91d0df23a61145e38bfaf58f2a13120c5df4b52) — Animate genuine async refresh actions without changing business logic
- 2026-11-29T18:00:05Z · [`3743584a9abe`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3743584a9abeea6ca1af1aeab4b5b032035a01b0) — Animate genuine async refresh actions without changing business logic
- 2026-11-29T18:00:17Z · [`3f329f32fa34`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3f329f32fa341d96125d00366fad426a69e79937) — Test consistent UI feedback, collapsible sidebar, VIP league labeling, and refresh states
- 2026-11-29T18:00:34Z · [`ec9679c376d6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ec9679c376d662895a4d727a8ba22ea8084d3c24) — docs: hand over interaction design, collapsible sidebar and per-pick league labeling
- 2026-11-29T18:01:26Z · [`c98a48790014`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c98a48790014e6f314109760bc2109e5f8528b97) — Update navigation regression to verify accessible collapsible sidebar labels

## PR #61 — MERGED

**Original commits:** 11 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/61/files).

- 2026-11-29T18:24:03Z · [`229852d18b8d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/229852d18b8d2b594ac762469b3af71d893cddd2) — Introduce accessible theme-aware dialog, input and notice UI for BPV confirmations
- 2026-11-29T18:24:17Z · [`a1eb3479f67f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a1eb3479f67fab995965e5d8efd2bdfcff794019) — Style responsive, theme-aware approval, warning, and input dialogs with accessible focus
- 2026-11-29T18:25:16Z · [`6ff68b02ab9f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6ff68b02ab9f9b799a881d599e765968872c96bc) — Remove Premium publish popup; upgrade all admin browser confirmations and inputs to theme-aware dialogs
- 2026-11-29T18:25:28Z · [`21ef09461384`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/21ef09461384ad8ee1165395b739f4ce2c99e2fc) — Use unified theme-aware dialogs in client and picks interactions
- 2026-11-29T18:25:30Z · [`b09a82368d9f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b09a82368d9f2ffd5163a949c5b206630075746d) — Use unified theme-aware dialogs in client and picks interactions
- 2026-11-29T18:25:33Z · [`0959822f3065`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0959822f306539028110dcae20e0cef36032be73) — Use unified theme-aware dialogs in client and picks interactions
- 2026-11-29T18:25:54Z · [`22528ad794ab`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/22528ad794abcfcb22ead5064eae783a3d48a7bd) — Assert direct Premium publication and themed dialogs replace blocking browser prompts
- 2026-11-29T18:26:08Z · [`c66e77b9178d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c66e77b9178d3d9c6fcdbd8ca7dacdb3b6112741) — docs: record direct Premium publishing and themed confirmation dialog changes
- 2026-11-29T18:26:47Z · [`3e50020e53df`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3e50020e53df7efe28ef3c7dfdaf80b6e16d5ff5) — Use theme-aware confirmation before referral-wallet VIP purchase
- 2026-11-29T18:26:57Z · [`40e01549efc3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/40e01549efc31b2826a533eae5cd29efb80da020) — Detect native browser prompts in all key frontend pages, including VIP wallet checkout
- 2026-11-29T18:28:05Z · [`3f7d18d82e31`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3f7d18d82e31badb75d6fb15e5a51bf2b0148ae0) — Add busy animation during direct premium publication and correct singular market label

## PR #62 — MERGED

**Original commits:** 9 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/62/files).

- 2026-11-29T19:30:09Z · [`a449bab21272`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a449bab212723a723e273eb5aab5e8fba601b5a1) — Introduce shared live toast, navigation progress, connectivity feedback, button ripples, field validation and back-to-top
- 2026-11-29T19:30:27Z · [`5a2bcce14dd8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5a2bcce14dd842711c3e5fd15186271d8c5ab72d) — Style sitewide live UI toasts, progress, ripple feedback, forms, cards, tables and accessible motion preferences
- 2026-11-29T19:30:46Z · [`be4bac97854b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/be4bac97854bd33cc4b5bff457ab5c3ebb27268d) — Surface immediate, accessible action feedback without replacing existing inline status messages
- 2026-11-29T19:30:48Z · [`f1e8d86319bf`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f1e8d86319bf9662e5885de49dcde6fd0ab17ff8) — Surface immediate, accessible action feedback without replacing existing inline status messages
- 2026-11-29T19:30:51Z · [`5b94cf565aa6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5b94cf565aa6a4c762eb7cabbb0516d4daba891e) — Surface immediate, accessible action feedback without replacing existing inline status messages
- 2026-11-29T19:30:54Z · [`e97de4a2f07d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e97de4a2f07d336d6c40908201b7e08285bc8d2b) — Surface immediate, accessible action feedback without replacing existing inline status messages
- 2026-11-29T19:31:11Z · [`23380c03567d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/23380c03567d1bc4e6bf13ab6fa068c2fc18cb1b) — Show explicit live feedback for wallet VIP purchases and payment verification requests
- 2026-11-29T19:31:28Z · [`87723fcdb5c4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/87723fcdb5c4ac32ff95140ed856df14fe7d6f56) — Add regressions for global interaction feedback, safe status toasts, reduced motion, and JavaScript syntax
- 2026-11-29T19:31:44Z · [`07cb986fc4d8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/07cb986fc4d88ee5d682ff02bb2e680c8eca4b0b) — docs: describe all-page interaction improvements, user action feedback, accessibility, and acceptance checks

## PR #63 — MERGED

**Original commits:** 4 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/63/files).

- 2026-11-29T20:00:11Z · [`fe4135f3f662`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fe4135f3f6624aab969f000c2509967f19e200a5) — Add accessible attachment-selection feedback: frontend/bpv-themes.js
- 2026-11-29T20:00:14Z · [`f9c39b7c2562`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f9c39b7c2562cbbd7b9122f8df96b288340f21b1) — Add accessible attachment-selection feedback: frontend/bpv-themes.css
- 2026-11-29T20:00:17Z · [`8bf16bfd6fd2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8bf16bfd6fd2bf194e58329cdec723e10b8ea492) — Add accessible attachment-selection feedback: tests/test_frontend_js.py
- 2026-11-29T20:03:20Z · [`db781927d8c7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/db781927d8c7905a5e5e39df0f63c3fb541a20a6) — docs: update Claude handover for BPV interactions and PR 63 deployment safeguards

## PR #64 — MERGED

**Original commits:** 3 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/64/files).

- 2026-11-29T20:11:22Z · [`bc13434e2cba`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bc13434e2cbae8a02b1cdb8cc3d6311d2b57e65c) — style: unify Inter and Geist Mono typography across BPV themes
- 2026-11-29T20:11:33Z · [`70a3e7b7c291`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/70a3e7b7c291b3ee51dfb1e6591360967256d8ea) — test: cover cross-theme BPV typography loading
- 2026-11-29T20:11:36Z · [`47cbac58abfe`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/47cbac58abfedf96ac0643d5344b3d24ffe7af68) — docs: add typography release details to Claude project handover

## PR #65 — MERGED

**Original commits:** 3 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/65/files).

- 2026-11-29T20:15:23Z · [`a0e6f5beae0b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a0e6f5beae0bdf46843c83c9fb876140bb221575) — feat: interactive public market tour, readable plan cards, honest gallery empty state
- 2026-11-29T20:15:38Z · [`6c7b9fc1afd7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6c7b9fc1afd7a3ceeceeaa9d3f474de98bcc704d) — test: preserve interactive homepage market tour and honest empty-state experience
- 2026-11-29T20:15:41Z · [`30ffd37e38e2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/30ffd37e38e2d99af1c23a7662b130e90183cf58) — docs: handover homepage engagement upgrades and audit cautions

## PR #66 — MERGED

**Original commits:** 11 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/66/files).

- 2026-11-29T20:24:32Z · [`0cefcb48fe53`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0cefcb48fe531e70a4be087db92fd8c869792c41) — feat: move client sign-out inside accessible My Account menu
- 2026-11-29T20:24:41Z · [`9007c87c5a92`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9007c87c5a924f5f4ddb886c19367c01be462229) — feat: move subscription management near dashboard status and remove duplicate sign-out
- 2026-11-29T20:24:57Z · [`33f6cad87000`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/33f6cad87000eae87c564df1a25bbd05de4f77f3) — style: theme-aware responsive My Account menu and membership shortcut
- 2026-11-29T20:25:07Z · [`87c1db0a8d08`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/87c1db0a8d0868c7b8ee29053c7c96f2e7f6a675) — fix: account menu supports collapsed sidebar, mobile and deep links
- 2026-11-29T20:25:12Z · [`dd25dad48f3e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dd25dad48f3eccd09c34c1047d5a44818d7aec0a) — chore: refresh shared sidebar and theme assets for account menu
- 2026-11-29T20:25:15Z · [`4e97fc798d07`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4e97fc798d074df722f2ddbaa01c6d888b53b8d6) — chore: refresh shared sidebar and theme assets for account menu
- 2026-11-29T20:25:17Z · [`4c1ea5431807`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4c1ea543180708a3f0c646f2addf56978cb2b2e0) — chore: refresh shared sidebar and theme assets for account menu
- 2026-11-29T20:25:25Z · [`5527641b0b47`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5527641b0b470222bbd8b00e382f35cd22032016) — test: account navigation, subscription shortcuts and guarded logout
- 2026-11-29T20:25:36Z · [`cc338ea1add5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cc338ea1add5d1efa60002d1a77293cfd8fab94f) — docs: hand over Fahad-inspired My Account and membership navigation updates
- 2026-11-29T20:26:52Z · [`9fa54884e628`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9fa54884e62886b7d3c3457636860bce9a6190d8) — test: recognize versioned shared theme stylesheet on client pages
- 2026-11-29T20:26:55Z · [`e71e5b0397e0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e71e5b0397e0eb7099f34689edc5a9a2dab99244) — test: update shared client sidebar expectations for My Account menu

## PR #67 — MERGED

**Original commits:** 10 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/67/files).

- 2026-11-29T20:41:57Z · [`fc6a7bd3c08f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fc6a7bd3c08fc8cb371d1e3c77d4c038e08e7e91) — fix: put membership first and personalize dashboard results heading
- 2026-11-29T20:42:06Z · [`6bb19e84b31d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6bb19e84b31d52b48f58b089fe852362b235e4df) — fix: use user-facing My Workspace heading and refresh dashboard script
- 2026-11-29T20:42:09Z · [`ce63c3859be8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ce63c3859be8c9c6a669c81d8714bf8757508e87) — test: dashboard identity and membership precede personal results
- 2026-11-29T20:42:11Z · [`f055b4dcac46`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f055b4dcac464c0d71eb7fb95d3cfb82d126611b) — test: track dashboard-specific cache version
- 2026-11-29T20:42:14Z · [`2cae95d12864`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2cae95d128649322bc4bc666aba16912f4aed7c6) — test: align account menu checks with dashboard cache version
- 2026-11-29T20:42:23Z · [`fa9b1a70c23e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fa9b1a70c23e538c463d256ee780d3704faa9f92) — chore: cache-bust shared client layout for all market views
- 2026-11-29T20:42:26Z · [`35327c2bd53c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/35327c2bd53cf3737f5d4faf811f2a3751af327d) — chore: cache-bust shared client layout for all market views
- 2026-11-29T20:42:29Z · [`015994278355`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/015994278355ab4a737e390eaa3f0142b8db80c1) — test: verify shared dashboard script asset is refreshed
- 2026-11-29T20:42:32Z · [`9c1c3f112668`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9c1c3f1126687b7a77df52d66c7287a5c6c0299f) — test: verify shared dashboard script asset is refreshed
- 2026-11-29T20:42:41Z · [`c356d3b778b0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c356d3b778b00cbe5fb6d9ef1901ab74ff67261a) — docs: explain mobile dashboard ordering bug and customer-facing label corrections

## PR #68 — MERGED

**Original commits:** 8 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/68/files).

- 2026-11-29T21:26:24Z · [`68fd2166df95`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/68fd2166df956bd9474d8b4aafcc7e1f5f7b162d) — feat: anchored account popover with avatar and responsive portal
- 2026-11-29T21:26:38Z · [`9cab08cd29e0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9cab08cd29e0e724ab19ef5eb97995d6590e8e8b) — style: themed floating account card, pointer, avatar and motion
- 2026-11-29T21:26:46Z · [`36f8c4e0d234`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/36f8c4e0d234957d0c97719e623bf93e521812b2) — chore: refresh account menu assets on client pages
- 2026-11-29T21:26:48Z · [`d0cb5e598005`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d0cb5e598005810dc9390e4fa686fb9e3197d84b) — chore: refresh account menu assets on client pages
- 2026-11-29T21:26:51Z · [`beade17a20bf`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/beade17a20bff283f3d37c4a9c36b02912e9481b) — chore: refresh account menu assets on client pages
- 2026-11-29T21:27:05Z · [`ae48df701ca4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ae48df701ca4428e79e8eb1f757b1221056be195) — test: verify floating account anchoring and updated assets
- 2026-11-29T21:27:07Z · [`dcba213dfab8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dcba213dfab8224800976287eff07daaac0f137e) — test: verify floating account anchoring and updated assets
- 2026-11-29T21:27:19Z · [`554e8cda5432`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/554e8cda54328b44b17ddc18f52d1088a8a05937) — docs: document floating account menu architecture and QA

## PR #69 — MERGED

**Original commits:** 9 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/69/files).

- 2026-11-30T03:57:47Z · [`dbb0cc4591b2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dbb0cc4591b27d21cacd11cb05b06f5a6fa78d9b) — feat: learn seasonal odds range from observed Pattern Test quotes
- 2026-11-30T03:57:55Z · [`805b9bf5246c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/805b9bf5246c52a5934305b4f1f38c45ecac8240) — feat: annotate current-season Pattern Test odds on hunt and refresh
- 2026-11-30T03:58:05Z · [`5fa8c51b8bf3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5fa8c51b8bf3293619feff073afb976406effd8e) — ui: show non-blocking Red Folder odds warnings in Pattern Test
- 2026-11-30T03:58:16Z · [`93efccac20a4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/93efccac20a461e6177a6f79cfe84f602c3dee01) — test: season-only odds learning, both directions and quote validation
- 2026-11-30T03:58:39Z · [`e3c3e19a449e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e3c3e19a449e06d7b4caca54777f56356dd8d619) — docs: record season odds monitoring decisions, Railway/Neon audit and safeguards
- 2026-11-30T03:59:41Z · [`25abda3b2775`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/25abda3b2775004cde1a7bf02828c457cf000160) — refine: Red Folder detects exceptional upward odds changes over current-season history
- 2026-11-30T03:59:48Z · [`f4a16b75befe`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f4a16b75befeb0fe6e20e91a4cb126d28a36b447) — test: exceptional odds declines remain visible but are not Red Folder alerts
- 2026-11-30T03:59:50Z · [`067cc24cd8b5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/067cc24cd8b547f541b60363805988b388b9342f) — ui: label Red Folder specifically as upward current-season odds anomaly
- 2026-11-30T04:00:00Z · [`9e8678b29bf1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9e8678b29bf1a46174a134466ede45cc2bdf955e) — docs: clarify full-season baseline and increase-only Red Folder policy

## PR #70 — MERGED

**Original commits:** 20 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/70/files).

- 2026-11-30T04:24:01Z · [`deeba27c38ee`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/deeba27c38ee5551d98490d68411638e698c9e2a) — feat: prepare shared matchday predictions asynchronously with bounded polling
- 2026-11-30T04:24:14Z · [`b0f67a9545e7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b0f67a9545e7745789c9305f41e47f762feff037) — feat: authenticated checks read shared prepared market snapshot instead of fetching provider
- 2026-11-30T04:24:26Z · [`4ff136e1fd4f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4ff136e1fd4f1004f848bfd52555696cbb4e79f5) — ui: retain Check interactions and display actual prepared snapshot timestamp
- 2026-11-30T04:24:29Z · [`a66f1f1a01c5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a66f1f1a01c51e7a3c3b68b0708799828ee6fb9f) — ui: clarify automatically prepared VIP screened recommendations
- 2026-11-30T04:24:43Z · [`8140eb9ff384`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8140eb9ff384c22cff04993d4daf25d467bc17a9) — fix: preserve free-access exclusion of experimental Double Chance market
- 2026-11-30T04:24:45Z · [`7faa774058df`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7faa774058df1e25f0a2088eeaa732fbccb7d7c1) — fix: preserve current-round VIP Double Chance research in shared snapshot
- 2026-11-30T04:24:55Z · [`bee8e680f0e7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bee8e680f0e7a2dc415164684ddb06f17f56edee) — test: shared prepared snapshots, expiry and bounded persistence
- 2026-11-30T04:25:12Z · [`b87187f48f42`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b87187f48f422a2163ff2122ea5ea32f0f880b47) — docs: handoff shared background predictions and automatic VIP shortlist architecture
- 2026-11-30T04:25:33Z · [`46fdcbd9bf9d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/46fdcbd9bf9da0a9636a70197e167277d1ff6d5d) — security: keep VIP experimental 1X2 selections outside shared public recommendations
- 2026-11-30T04:25:36Z · [`96d9ace8463e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/96d9ace8463ef972700f3ed7ee1f43c6f3e8031c) — security: only VIP 1X2 Check receives separate experimental picks
- 2026-11-30T04:25:43Z · [`7df286d705c6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7df286d705c647b462cac7a572d2f75b422fc17d) — test: experimental 1X2 remains separate from normal preview and recommendation snapshot
- 2026-11-30T04:25:46Z · [`185bccaa76ff`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/185bccaa76ff49c599110f9e6b5902cf1e32723c) — docs: document separation of private experimental picks in prepared cache
- 2026-11-30T04:26:09Z · [`0c2f5f72867e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0c2f5f72867eb170a8da0f3132e413eb59ff3b26) — ui: rank automatic VIP shortlist by screened validation win rate then sample size
- 2026-11-30T04:26:39Z · [`71719f74838b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/71719f74838b1b4b6dcb62287a0ac447bb16045f) — docs: specify highest screened VIP hit-rate ranking and automatic presentation
- 2026-11-30T04:27:30Z · [`93151d3dc133`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/93151d3dc133efbbac3210359f93a9beae5bf6a5) — test: validate private-strategy filtering from prepared market snapshot
- 2026-11-30T04:27:32Z · [`508ab6448a80`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/508ab6448a8098027a3a337c55812b1591c22203) — test: recommended API preserves separate private DC research from shared snapshot
- 2026-11-30T04:27:35Z · [`31c123a6b609`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/31c123a6b6098b731205cc33e155fbb9ff43680b) — test: enforce Free Access when predictions come from shared cache
- 2026-11-30T04:27:41Z · [`76362fee7213`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/76362fee721343978901e10d0394e0436b4230d8) — test: saved VIP 1X2 picks come from separate prepared experimental selections
- 2026-11-30T04:27:43Z · [`99cdec2ad274`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/99cdec2ad274568d1c8747341af62cdcdcabbcf7) — test: top VIP picks remain validated and current under prepared snapshots
- 2026-11-30T04:27:53Z · [`7fb81123b66a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7fb81123b66ad424fd48feeea9ef8f92d97e1e65) — docs: record integration-test migration to prepared snapshots

## PR #71 — MERGED

**Original commits:** 5 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/71/files).

- 2026-11-30T04:47:55Z · [`d28d4735e170`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d28d4735e170d29572fa60a77ac1b9fa9608bef3) — fix: schedule shared prediction collection around true matchday rollover
- 2026-11-30T04:48:05Z · [`88c6ef5d61a7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/88c6ef5d61a77c2261ff60c009203de34289a8cc) — fix: display only qualifying fixtures and clear stale market results on update errors
- 2026-11-30T04:48:13Z · [`c07bfc777c11`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c07bfc777c11d6c8e3e020acf3121cef0004b414) — test: next background fetch follows actual matchday boundary and bounded retry
- 2026-11-30T04:48:21Z · [`29b4e36998b2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/29b4e36998b20e5056bf1391f6604a60f966b6ee) — test: qualifying-only market fixtures and no stale results after failed Check
- 2026-11-30T04:48:32Z · [`8ff9e3d94db3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8ff9e3d94db3baf0420abe0e769974956ceb1ea6) — docs: diagnose live 503 rollover gap and qualifying fixtures UX repair

## PR #72 — MERGED

**Original commits:** 11 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/72/files).

- 2026-11-30T04:52:12Z · [`ab8dac84252f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ab8dac84252faae9fad8817f11551d54e626367e) — feat(local): independent Windows BPV local host with Chrome app shortcut
- 2026-11-30T04:52:35Z · [`68b40c001f94`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/68b40c001f9420d8b139fc32cfa4d4093e690951) — feat(local): safe Windows start stop and SQLite backup utilities
- 2026-11-30T04:52:37Z · [`c0a3946c3604`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c0a3946c3604a12f07dea14bbfde4035a18f4849) — feat(local): safe Windows start stop and SQLite backup utilities
- 2026-11-30T04:52:39Z · [`813dcd03a02e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/813dcd03a02ebbf3e10e30fd0e199fd5fe5092f2) — feat(local): safe Windows start stop and SQLite backup utilities
- 2026-11-30T04:52:41Z · [`7f27811139d0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7f27811139d00f95d2ea6d5cd771ef4ba138d3ab) — feat(local): safe Windows start stop and SQLite backup utilities
- 2026-11-30T04:52:43Z · [`f2f909e6aabf`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f2f909e6aabfe37ee0427278c343f0dd94b84951) — feat(local): safe Windows start stop and SQLite backup utilities
- 2026-11-30T04:52:53Z · [`434cc57bce74`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/434cc57bce74fe99408cdcd2db034973b6af9303) — chore(local): exclude local data accounts logs and virtualenv from Git
- 2026-11-30T04:52:56Z · [`8f6dcfd02de1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8f6dcfd02de11275cc3820be10b4e4959f7b0d34) — fix(local): define app launcher before use and tolerate quoted process arguments
- 2026-11-30T04:53:09Z · [`d82ec7216449`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d82ec7216449356b7f18fa14eb7aa44acdf96d30) — docs(local): Windows fallback setup usage migration limitations and costs
- 2026-11-30T04:53:29Z · [`b4b690daa537`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b4b690daa537503685d51e92333a9eb0a029a420) — test(local): guard independent Windows app launchers, backups and security
- 2026-11-30T04:53:42Z · [`cb2c71b8dca0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cb2c71b8dca065d25b886658c93b8d3d48b3be10) — docs: handover Windows local contingency and Railway Hobby cost risk

## PR #73 — MERGED

**Original commits:** 18 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/73/files).

- 2026-11-30T05:08:24Z · [`49e69f317342`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/49e69f317342a46f3ae8a30233d5ed2ff4593277) — ui: hide empty VIP H2H rail and remove unscheduled archived research filler
- 2026-11-30T05:08:30Z · [`502f63979607`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/502f63979607f1aa75031451edbd302a69eae759) — style: ensure empty VIP research panels stay hidden in every theme
- 2026-11-30T05:09:25Z · [`33cfe3e0d78f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/33cfe3e0d78f0ef133a3cb353e94f6603d5ae8a0) — docs: provide Git-free Windows local installation for PowerShell 5.1
- 2026-11-30T05:10:34Z · [`8ab1627fe804`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8ab1627fe804c85982549cb6b8753431a250be72) — feat: record seasonal Pattern Test candidates and gate market replacement on forward verification
- 2026-11-30T05:10:54Z · [`ae9579724c2c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ae9579724c2c635fac2f17c3db20d720a34b31b9) — feat: monitor all current-season candidate odds before promotion, surface Red Folder surges
- 2026-11-30T05:11:09Z · [`5bf9deec532e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5bf9deec532e56cb766ac9d8f4766ebb6d0930a2) — feat: run season-local prospective Pattern Test monitor inside single shared collector
- 2026-11-30T05:11:20Z · [`1de881c69c98`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1de881c69c980005ba14a62a7c4aa57443a412d1) — feat: auto-feature strongest prospectively screened adaptive picks alongside reviewed H2H
- 2026-11-30T05:11:42Z · [`9f69676788b2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9f69676788b2f6916c5868538926cca74895efe5) — feat: expose safe market regime state to users and full forward monitor only to admin
- 2026-11-30T05:11:57Z · [`4705d62f5776`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4705d62f5776bfc7f1559725c0da2659ecdfdf4f) — ui: clearly distinguish legacy predictions from forward-observed Pattern Test shifts and Red Folder warnings
- 2026-11-30T05:12:09Z · [`cddf4d1c2ce0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cddf4d1c2ce02a7550be4fb35b121578d3db8232) — ui: hide empty VIP shortlist and label prospectively screened Pattern Test selections
- 2026-11-30T05:12:30Z · [`8d2cc36e8660`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8d2cc36e8660d5f54158ff8c6fb074fa43e433b8) — test: forward-only promotion, repeat-round idempotency, season reset and fallback
- 2026-11-30T05:13:24Z · [`504a7a0af3a3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/504a7a0af3a36764172c651caa9c044972f67336) — test: hide empty VIP sidebar and show only evidenced adaptive monitoring warnings
- 2026-11-30T05:13:50Z · [`e802918f1166`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e802918f1166e6c6946d63bbb3a40458729d89cf) — feat: carry factual Red Folder odds and selection-surges warnings onto still-active legacy fixtures
- 2026-11-30T05:13:58Z · [`9be73436fcd5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9be73436fcd564e1d66e1106ff59b7839455c05d) — ui: show Red Folder warnings on both legacy and promoted adaptive selections
- 2026-11-30T05:14:15Z · [`6a6cf49515c3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6a6cf49515c39735573e1b83bb21be38fab2bac9) — docs: handover adaptive market forward validation, VIP H2H cleanup, Git-free installation and Railway trial risks
- 2026-11-30T05:15:52Z · [`e66eb95730cb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e66eb95730cb2584cb58d9875f247d648a94eba2) — test: no longer require archived H2H sidebar filler after approved UX removal
- 2026-11-30T05:15:55Z · [`e65519a73496`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e65519a734965f2c03f978f8e47a3117a5180030) — style: keep theme CSS last to preserve intentional theme overrides
- 2026-11-30T05:16:30Z · [`c23621d36f3f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c23621d36f3f6953d002fa835ec131932ced734e) — fix: deduplicate exact fixture/market when validated regimes shift across market families

## PR #74 — MERGED

**Original commits:** 5 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/74/files).

- 2026-11-30T05:31:28Z · [`4e8509e80e3a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4e8509e80e3a4312cf8a561e7ce4a61011849571) — fix(local): probe real installed Python, bypass stale 3.13t launcher, recover incomplete venv safely
- 2026-11-30T05:31:40Z · [`d513f5d30fdf`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d513f5d30fdfc678ae7a19d6d9d07009fded101d) — fix(local): pass selected Python version as an explicit PowerShell 5.1 native argument
- 2026-11-30T05:31:49Z · [`76f67436ff64`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/76f67436ff6464d5d21802daa175b0082dc231e3) — docs(local): recover PowerShell 5.1 from stale Python 3.13t path without Git or deleting data
- 2026-11-30T05:31:56Z · [`a2150f3ff9c6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a2150f3ff9c677a0f5b17cca6773770baac01d8b) — test: broken Windows py launcher fallback and non-destructive venv recovery
- 2026-11-30T05:32:08Z · [`0ef9645a53be`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0ef9645a53bea56b888394bd88791f0be83dcbcc) — docs: log confirmed Windows 3.13t missing-executable failure and safe Git-free recovery

## PR #75 — MERGED

**Original commits:** 7 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/75/files).

- 2026-11-30T05:50:45Z · [`671eabc5e69e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/671eabc5e69e7be4514007d6f3e5c529615eafd5) — fix: make Pattern Test exclusive source for current Overs, Unders and BTTS with unvalidated observation labels
- 2026-11-30T05:50:52Z · [`6883a0bbf5d4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6883a0bbf5d4efc0ec96796272ceae6bc8b7aac0) — fix: never resurrect legacy markets if Pattern Test monitoring raises an exception
- 2026-11-30T05:51:08Z · [`64bb367efbb8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/64bb367efbb8fd2bb46362b1fa88825121ceb654) — ui: clearly label Pattern Test observations and stop ranking legacy signal confidence in Overs/Unders/BTTS
- 2026-11-30T05:51:21Z · [`fb821e5ff964`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fb821e5ff964a4c22aef6fe9c382c19557a6256a) — test: Pattern Test observations replace all legacy goal and BTTS signals while 1X2 remains
- 2026-11-30T05:51:36Z · [`da17c914f1fc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/da17c914f1fc6457cb93a0b81649fa69a6e7666a) — docs: record explicitly agreed Pattern Test exclusive market source and observation-only labeling
- 2026-11-30T05:52:45Z · [`b9e694856dba`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b9e694856dbac9327081c23b420c2c014bc72555) — test: assert updated explicit non-guarantee language for observation-only Pattern Test picks
- 2026-11-30T05:53:47Z · [`62452f60867b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/62452f60867bfc08322eba886146f2aa72600a2c) — test: replace obsolete legacy-fallback assertion with explicit Pattern Test only statement

## PR #76 — MERGED

**Original commits:** 6 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/76/files).

- 2026-11-30T06:23:44Z · [`f2d5320f60bc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f2d5320f60bcd86561ca91cab25a809ea23f979f) — fix: reuse admin Pattern Test historical-season selector from shared settled SQLite archive
- 2026-11-30T06:24:00Z · [`150b5d55c30f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/150b5d55c30f437494583a35c18bf27836c04353) — fix: publish same verified next-round selections as admin hunter while freezing each candidate for forward checks
- 2026-11-30T06:24:16Z · [`666ebae246e6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/666ebae246e65bc29e07a312740276368962818b) — test: admin Pattern Test parity, observation labeling and verified fixture guard
- 2026-11-30T06:24:30Z · [`4fc432942626`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4fc4329426260c4e2300faab757896456cec58fc) — docs: diagnose admin/user Pattern Test mismatch and historical-season parity fix
- 2026-11-30T06:26:19Z · [`a05ec5eded5d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a05ec5eded5dc123ef019b9e374c68bcef39f243) — fix: summarize admin candidate tuples correctly and preserve validation status
- 2026-11-30T06:26:28Z · [`444427f601fe`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/444427f601feca671d6435a8f3c02aa7b11f9039) — test: season reset permits empty candidate freeze table until a rule is chosen

## PR #77 — MERGED

**Original commits:** 3 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/77/files).

- 2026-11-30T06:29:06Z · [`fa67582d1b84`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fa67582d1b84a3d0ed681ed19ada6ef45aa84b83) — ops: log non-sensitive Pattern Test candidate counts and exact report source per prepared matchday
- 2026-11-30T06:29:14Z · [`3e8b8a2ae8b5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3e8b8a2ae8b5967efe3d851ad674bfbe2d8829dd) — test: ensure source- and market-count logging survives collector refactors
- 2026-11-30T06:29:24Z · [`585bbb8dfcdd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/585bbb8dfcdd44e922b4db565c2a5479d000a6bd) — docs: note admin-equivalent candidate source diagnostics and production verification

## PR #78 — MERGED

**Original commits:** 6 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/78/files).

- 2026-11-30T06:44:35Z · [`f9d00fc13da4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f9d00fc13da471e43c45a9fa0bba0347c4ca4fc0) — ui: hide internal pattern test status and ratios; show only fixtures and actionable market warnings
- 2026-11-30T06:45:10Z · [`08f9f0cbf1dc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/08f9f0cbf1dca6710fcf76780084a41af1f3bcab) — ui: show automatically prepared current VIP market overview above separate historical published results
- 2026-11-30T06:45:33Z · [`c0a94f3d84bd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c0a94f3d84bdda0e260182619e0126ce8c461a23) — ui: remove debug ratios, ranking badges and repetitive notes from customer match cards
- 2026-11-30T06:45:42Z · [`53d8f5c51463`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/53d8f5c514632fe62ccb9da35bc42df475cd75cc) — test: customer UI hides internal study statistics and shows current VIP market snapshot first
- 2026-11-30T06:46:41Z · [`02b546a0cad2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/02b546a0cad279d355ef2cd8b82d9bcbb9f6dea4) — nav: VIP sidebar opens current automatically updated market selections rather than old published results
- 2026-11-30T06:47:02Z · [`aaa85bd2947a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/aaa85bd2947aac13adf5cae172b78cca731a36d7) — docs: quiet customer research and current-vs-published VIP separation

## PR #79 — MERGED

**Original commits:** 9 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/79/files).

- 2026-11-30T06:57:03Z · [`cf1fbb3499fa`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cf1fbb3499facdc8890d729042c31ba5215299ce) — feat: expose actual current-season hit rates and genuine next-round bookmaker quotes in market snapshots
- 2026-11-30T06:57:33Z · [`305cd737c876`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/305cd737c8769294aa9cc5a878f78530006cd7e0) — ui: show descriptive current-season hit rates and source-recorded prices, restore colored market labels
- 2026-11-30T06:57:45Z · [`36dca8c15e53`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/36dca8c15e535b83adbbd2a69b6112cb8e68aef3) — ui: add current-season rates and actual recorded 2-decimal odds to live VIP market chips
- 2026-11-30T06:58:29Z · [`fa7e4a7e45d2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fa7e4a7e45d276b4e2d2293779b719b9755bfb33) — test: current-season rate, honest unavailable odds and exact next-round quote matching
- 2026-11-30T06:58:49Z · [`7230655f5605`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7230655f5605fdb865345d04d2e9c2672010016c) — test: use Python 3.11-compatible nested context managers for quote matching
- 2026-11-30T06:59:00Z · [`f4a265c11cdf`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f4a265c11cdf2c0b7b874b99274005d01e3d01a8) — test: current-season percent and two-decimal source odds render consistently across themes
- 2026-11-30T06:59:16Z · [`dd139b6eccb5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dd139b6eccb53f7f5a18824c6d9ba83f85a1a439) — docs: record current-season statistics, verified quote visibility and theme-aware market styling
- 2026-11-30T07:00:52Z · [`a5287ddd1d72`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a5287ddd1d72f0a729226fc3ba8a9564c52d0cec) — fix: preserve theme stylesheet as final style layer per sitewide contract
- 2026-11-30T07:00:59Z · [`8eb81207d68b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8eb81207d68b359cedc47a6d31ab42cf7cb8ca83) — test: assert season and odds render across both card layouts without exact whitespace dependence

## PR #80 — MERGED

**Original commits:** 8 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/80/files).

- 2026-11-30T07:21:31Z · [`7569404f4437`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7569404f443702c46185af976ba6297e331ddaf3) — feat: atomic VIP current-round Combo selections with no historical row rewrites
- 2026-11-30T07:21:59Z · [`61aa310e5c9a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/61aa310e5c9ae2278d1e213825d4cbee604daa5c) — feat: verified VIP-only single-click current-round Combo endpoint and selected-state response
- 2026-11-30T07:22:22Z · [`6be93cb2e254`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6be93cb2e2546f60e2c5baf1c0693ed64bcb401c) — ui: one-click VIP Combo and per-market expandable warning explanations for actual triggering markets
- 2026-11-30T07:23:38Z · [`72bf70621863`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/72bf706218639bad55c2ed027264cc58dd239969) — test: VIP-only direct Combo saves, two-market selection, isolation, expiry, grade lock and origin checks
- 2026-11-30T07:24:09Z · [`15fdef14ae8c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/15fdef14ae8c00c9f495649499b5e702b256d58a) — test: direct VIP Combo controls and market-scoped risk details are always present
- 2026-11-30T07:24:25Z · [`5e1c26ee41ed`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5e1c26ee41edf678f3a199dcfbd7d9c229a5c301) — docs: handover one-click VIP Combo and precise odds / selection-surge warnings
- 2026-11-30T07:26:01Z · [`e70f78394a36`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e70f78394a365690717a56148f299cfd88c29500) — fix: preserve existing recommendation responses for non-user test/admin contexts
- 2026-11-30T07:26:09Z · [`0a3b15d91298`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0a3b15d9129816b3e156218cc96abafa91648dec) — fix: keep custom themed error feedback and avoid native browser alerts

## PR #81 — MERGED

**Original commits:** 10 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/81/files).

- 2026-11-30T08:20:48Z · [`3f1df0599857`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3f1df059985781c912ac46c0eaf34d7f64eabe67) — feat: season-local high/moderate/deterioration/recovery/forward-verified shift monitor
- 2026-11-30T08:21:18Z · [`5a77d0b713df`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5a77d0b713df5cb376e08fcc46da9591d73385bb) — feat: feed per-market moderate, shift, recovery and independently verified alternatives into shared prepared selections
- 2026-11-30T08:22:05Z · [`ae0b102ac392`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ae0b102ac392104b8d0aac32cfe9489c446328d7) — fix: risk alerts remain stable on same matchday refresh, even if quotes temporarily disappear
- 2026-11-30T08:22:53Z · [`2e8776a1adbd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2e8776a1adbda39916e07056d7cec0a3d6a13acb) — ui: per-market elegant moderate, shift, recovery and high-risk warning disclosures
- 2026-11-30T08:23:11Z · [`de701dacc85e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/de701dacc85ea566d66bb4b7e3c64c98058404c3) — ui: polished user-facing High, Moderate, Possible Shift and Verified alert details on market pages
- 2026-11-30T08:23:40Z · [`7a83df704323`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7a83df7043238d37c86c4ac7b7ef5057e372eb0b) — test: high→moderate→decline→verified shift and recovery, idempotence and league/market isolation
- 2026-11-30T08:23:51Z · [`4c606ef2c74c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4c606ef2c74c8e8ef82a70308e2ddfa189e1c05d) — test: all customer warning states are scoped and styled without internal technical ratios
- 2026-11-30T08:24:03Z · [`4e0561748588`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4e0561748588bbfda8a4995912fd5a94d28a0b77) — feat: show verified-alternative status on its exact newly selected market without hiding incumbent
- 2026-11-30T08:24:23Z · [`53391590e796`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/53391590e79655d489b118ba5a488db6cd2be89b) — docs: fully document seasonal Moderate Risk, deterioration, recovery and independently verified shift lifecycle
- 2026-11-30T08:25:39Z · [`7330522a5796`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7330522a57964884aeabf2ec8ceca295f1b48916) — test: use existing FRONTEND fixture root for new risk monitor source assertion

## PR #82 — MERGED

**Original commits:** 13 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/82/files).

- 2026-11-30T10:48:26Z · [`da2d6b038dad`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/da2d6b038dadc216e195f1d9bc24498415771d78) — feat: reusable live matchday status bar with true EAT verification, connection states and progress
- 2026-11-30T10:49:11Z · [`7a7a09c8b952`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7a7a09c8b952fdf1f85858a0d47e9bd0f86795ee) — feat: serve unified matchday status JS as a cache-revalidated static asset
- 2026-11-30T10:49:34Z · [`9faddfc22f59`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9faddfc22f59a3718c81ed7dad5c8de2557466c6) — feat: share one live feed status component and round-transition updates across all dashboard routes
- 2026-11-30T10:49:45Z · [`6234157a24d8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6234157a24d836ae40c07311ee7bb93ee20791d2) — feat: load shared live status display on all BPV member routes
- 2026-11-30T10:49:48Z · [`f2b984fd8b32`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f2b984fd8b320e3d97907b02a52f34d007a91d56) — feat: load shared live status display on all BPV member routes
- 2026-11-30T10:49:51Z · [`84fe2aad965c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/84fe2aad965c4ec33e7f8ee5dadd600835d700b7) — feat: load shared live status display on all BPV member routes
- 2026-11-30T10:50:10Z · [`5f2c897f0dfc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5f2c897f0dfcc9ea298079fa549b9064d6c8b1f1) — style: compact five-zone theme-aware status bar with container queries, tooltips and reduced motion
- 2026-11-30T10:50:23Z · [`87e60dfd17fb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/87e60dfd17fb49a00549744e37c93192e0013a4b) — fix: container-query CSS selectors match actual descendants when sidebar changes center column width
- 2026-11-30T10:50:42Z · [`8a8ce68f2bb4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8a8ce68f2bb445580a0df7d5bde6b25276260ccd) — perf: brief synchronized server season-status cache preserves actual verification timestamp across many users
- 2026-11-30T10:52:06Z · [`644760ef5990`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/644760ef5990d2d2fb19cbbbe1b0c0f35c7e972d) — test: shared season status reuses genuine verified timestamps and never caches unavailable feed
- 2026-11-30T10:52:16Z · [`bbb9d104e5cd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bbb9d104e5cdd4436e6e340560beed614b87f0e7) — test: shared live status module, source freshness, responsive layout and every member route
- 2026-11-30T10:52:36Z · [`78343c02d7ef`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/78343c02d7ef4de7c3791f07384aefef8e849174) — docs: unified live matchday bar architecture, source freshness, responsiveness and deployment checks
- 2026-11-30T10:54:04Z · [`47f47d877794`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/47f47d87779424c8c1ce2257262d48a17afbed48) — test: source verification now belongs to shared reusable matchday bar rather than layout shell

## PR #83 — MERGED

**Original commits:** 5 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/83/files).

- 2026-11-30T12:09:31Z · [`50284855a59f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/50284855a59f87f265aeec20a16fcb62180ceb49) — fix: honest source attribution for owner-curated betting screenshots
- 2026-11-30T12:09:41Z · [`d6d09ebdf6df`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d6d09ebdf6dfc0413722ae36d1eadf6a3fda79d5) — ui: disclose owner-submitted provenance of curated proof imports
- 2026-11-30T12:09:51Z · [`1987a6c13863`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1987a6c138638c88a4b9b4d822841e508b6387f4) — ui: accurate gallery introduction distinguishes owner examples and community submissions
- 2026-11-30T12:10:13Z · [`7e3219b300c0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7e3219b300c0b28ac791ca8e982bc5d8f4fb20b8) — docs: source integrity and owner attribution for genuine screenshot ZIP imports
- 2026-11-30T12:13:33Z · [`361871c8b01a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/361871c8b01abb9e5043b0d51ee858f8f4d616be) — test: owner-curated proof captions remain accurately attributed

## PR #84 — MERGED

**Original commits:** 10 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/84/files).

- 2026-11-30T12:32:43Z · [`ca6690f30e37`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ca6690f30e3794ca8de20d51fe5090ed3ec581fb) — fix: seamless animated Win Proof gallery even with one or two approvals, real approved count and no initial empty flash
- 2026-11-30T12:32:56Z · [`baf0b8baaef7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/baf0b8baaef78dedfe99025843b67667b57cf839) — feat: approved total and explicitly attributed WhatsApp contributor screenshot imports
- 2026-11-30T12:33:06Z · [`7dd65144ef17`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7dd65144ef17ee64f9e8a589b7eccc38b66ba5b4) — api: approved screenshot count and per-file confirmed WhatsApp attribution mapping
- 2026-11-30T12:33:31Z · [`f5366e84436d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f5366e84436d0f5f525b49cdb4502b094fe466e1) — admin: map each original screenshot filename to a confirmed WhatsApp contributor, never inferred from stake size
- 2026-11-30T12:33:51Z · [`faca148cd67f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/faca148cd67f1e73a264462876748dc3220a5323) — test: public approved count and explicit per-image WhatsApp contributor attribution
- 2026-11-30T12:33:59Z · [`221ae6e18a66`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/221ae6e18a66e060a057be7e3533a1cf7e289de8) — test: seamless two-image Win Proof marquee, responsive repeats and per-image reviewed attribution
- 2026-11-30T12:34:35Z · [`0045a4a9f4c6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0045a4a9f4c649dfe98f94a13f005dec0ff6d43d) — docs: fix Win Proof motion at two items, approved counts and explicit WhatsApp contributor mapping
- 2026-11-30T12:36:10Z · [`98c6cd9307d0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/98c6cd9307d0a95d911e2d8d09798a2047330ab4) — test: align legacy Win Proof expectations with honest new gallery and attribution behavior
- 2026-11-30T12:36:14Z · [`dce44bcbde8e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dce44bcbde8eb8b77e6fe01e4e1c2243a7a9c9d1) — test: align legacy Win Proof expectations with honest new gallery and attribution behavior
- 2026-11-30T12:37:31Z · [`7341cfaac8e3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7341cfaac8e3a20be767fb0c2cbba47a4ef22820) — test: gallery visibility is now controlled by shared windowEl after real API response

## PR #85 — CLOSED / NOT MERGED

**Original commits:** 2 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/85/files).

- 2026-11-30T12:39:05Z · [`35c19a7a33a6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/35c19a7a33a64c7f038af2de8b9b4d0558e46a5f) — fix(win-proof): align public and admin attribution with approved owner source
- 2026-11-30T12:39:08Z · [`ea8b37269af3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ea8b37269af3ecbedf5e474a4d7e36e26b680acc) — fix(win-proof): align public and admin attribution with approved owner source

## PR #86 — MERGED

**Original commits:** 1 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/86/files).

- 2026-11-30T13:20:16Z · [`3bfdd6a4131f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3bfdd6a4131fba594fbfb126bf8f01071a35fa1b) — ui(win-proof): hide owner card labels, retain genuine contributor captions

## PR #87 — MERGED

**Original commits:** 3 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/87/files).

- 2026-11-30T13:22:52Z · [`99c5f7a03681`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/99c5f7a03681779fceb970467caacaf534ec5ce9) — feat(ui): observe performance cards and pulse only real statistic changes
- 2026-11-30T13:22:54Z · [`61100c587457`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/61100c5874575be1154c2a5ac1822ca58c1dbf9b) — feat(ui): themed flowing accent and orbit borders on performance cards
- 2026-11-30T13:23:03Z · [`8c41f0ba80e4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8c41f0ba80e471212481f1f0f45cc5ed881db146) — test(ui): verify four animated stats honor themes and real data updates

## PR #88 — MERGED

**Original commits:** 4 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/88/files).

- 2026-11-30T14:07:55Z · [`fe4e3ef23e64`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fe4e3ef23e64aca457f1863c0120125fa582583d) — security: publish scoped independent BPV ownership challenge for Claude verification
- 2026-11-30T14:08:04Z · [`e461304d367d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e461304d367d1bc9d50ba06b384750ebfbb27bcd) — security: serve public site-control proof at well-known URL without exposing credentials
- 2026-11-30T14:08:12Z · [`7304cb95c892`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7304cb95c8928e70c2d94c29d5d84fbe38f21e84) — test: public ownership verification file and non-destructive scope notice
- 2026-11-30T14:08:23Z · [`9ab52d7abcb4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9ab52d7abcb4be4afd2375e5f5a94bb3c7f8ec0c) — docs: site-control challenge and safe scope for external security assessment

## PR #89 — MERGED

**Original commits:** 5 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/89/files).

- 2026-11-30T14:29:59Z · [`8a0ea18f9893`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8a0ea18f989322ae255c99e5d1ccae062abd271c) — security: enforce anti-framing headers, staged CSP and centralized write origin protection
- 2026-11-30T14:30:28Z · [`2ff4f3e87d12`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2ff4f3e87d12b8770aea4510668ecc7664c84a74) — security: refuse malformed and active-action PDFs while preserving private proof download
- 2026-11-30T14:30:49Z · [`d7ae591e21bd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d7ae591e21bd8abfe535bcbc97c20b48a57e5346) — fix: properly match PDF version decimal point
- 2026-11-30T14:31:03Z · [`6c17287b5e32`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6c17287b5e32b3bd1fb09c529e1599dca97372a8) — test: CSP, browser-origin validation, safe HSTS and active-PDF receipt rejection
- 2026-11-30T14:31:34Z · [`ad5c57044109`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ad5c57044109fc90d1ea4afac28742f9a1533180) — docs: security audit, origin exposure, safe CSP rollout, upload protections and Railway change plan

## PR #90 — MERGED

**Original commits:** 6 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/90/files).

- 2026-11-30T14:51:12Z · [`1b59df484a06`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1b59df484a06689eedeaafcdd3c80cb34163d20d) — feat: select four newest approved community proofs, prioritize distinct contributors and exclude owner proofs
- 2026-11-30T14:51:22Z · [`6c0a588daa7a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6c0a588daa7a6d2493024d389f1554d46eaf9ff2) — api: include rotating latest approved community highlights alongside scrolling win proof gallery
- 2026-11-30T14:51:46Z · [`6de9e8f5838e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6de9e8f5838ee18e77e1e8e72c2023187f7e6b5d) — ui: prominent four-card genuine community highlights beneath moving gallery, theme-aware and auto-refreshing
- 2026-11-30T14:52:00Z · [`3789c9526ad1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3789c9526ad10f69f897473b8be062f1b81a92f1) — test: community features only approved non-owner submissions, recent approvals replace older and rejection removes
- 2026-11-30T14:52:16Z · [`6e91300fc739`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6e91300fc739e9da6b343be103395a754da2727f) — test: responsive community-only homepage proof grid and automatic approved-item refresh
- 2026-11-30T14:52:30Z · [`0b5ba30d23bb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0b5ba30d23bb71e8537215d9a00de07693b3d8b0) — docs: homepage community screenshot highlights, approved-only replacement and owner attribution policy

## PR #91 — MERGED

**Original commits:** 3 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/91/files).

- 2026-11-30T16:35:14Z · [`c273947ae694`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c273947ae6949a1e497f224d310b0c5832697c51) — fix: readable per-market High Alert disclosure outside admin selection grid/checkbox, with actual odds facts
- 2026-11-30T16:35:23Z · [`320ddba31e63`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/320ddba31e6379aee5c156e81e3a85feb0cb128d) — test: admin warning independently expandable, correct wording, evidence and no checkbox interference
- 2026-11-30T16:35:35Z · [`ae8c8a335870`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ae8c8a3358704b325a1d2cc3940896c71e64f43c) — docs: record admin High Alert copy, grid-wrapping root cause and noninteractive checkbox fix

## PR #92 — MERGED

**Original commits:** 9 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/92/files).

- 2026-11-30T17:22:14Z · [`ffb436eb78f5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ffb436eb78f57326069f85ea7a044e2d62b18007) — feat: bounded Win Proof admin queue with per-status counts and server-side pagination
- 2026-11-30T17:22:24Z · [`4a7976a11bd3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4a7976a11bd35e616152ef31e97c7ed65e954afd) — api: page Win Proof moderation results and supply queue counts without exposing private images
- 2026-11-30T17:22:58Z · [`5a59cae63d30`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5a59cae63d306e0daf9a1a4e89aaafb189625f31) — ui: compact Win Proof moderation with default pending, counts, pagination and collapsible bulk import
- 2026-11-30T17:23:14Z · [`8029258b56eb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8029258b56eb720af18f48667fef7397707a1928) — ui: render twelve compact Win Proof review rows per page, inspect-on-demand and approved archive navigation
- 2026-11-30T17:23:29Z · [`c9dd7ebcccae`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c9dd7ebcccaebf38e795fb5cff0f8b12af9077b2) — test: bounded 12-item queue, accurate status counts, legacy archive retention and invalid page rejection
- 2026-11-30T17:23:39Z · [`a3d4b65e8a97`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a3d4b65e8a9762d7609c6a59478352a8439273f0) — test: compact accessible queue, pending default, preview disclosure and archive pagination
- 2026-11-30T17:23:51Z · [`4c6b64b17483`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4c6b64b17483a8e2e89cab07b1950032f918851e) — refactor: keep legacy 200-item internal helper unchanged while API uses bounded pages
- 2026-11-30T17:24:06Z · [`85a6ec92571b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/85a6ec92571bcfa354cc389176f9173d94a40c32) — docs: record compact paginated Win Proof admin moderation workflow and preservation of proof history
- 2026-11-30T17:25:38Z · [`7ba97b2de353`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7ba97b2de353a8e8c018f2a10881d90a4fb3cf2d) — test: accept correct unauthenticated 401 for private admin Win Proof queue

## PR #93 — MERGED

**Original commits:** 2 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/93/files).

- 2026-11-30T17:47:09Z · [`51977a22528b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/51977a22528bdf2ba2fabe408910de1d08014047) — ui: summarize past VIP results instead of displaying fixture history
- 2026-11-30T17:47:18Z · [`9d68b7a1ecda`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9d68b7a1ecda3fe40da45a9f3f08d0763b630996) — test: guard compact VIP Past Results and honest hit-rate denominator

## PR #94 — MERGED

**Original commits:** 3 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/94/files).

- 2026-11-30T17:51:43Z · [`5b4d902b4a2d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5b4d902b4a2de07bd167d195447e4e737ba9031d) — chore: retire completed one-time BPV ownership verification endpoint
- 2026-11-30T17:51:49Z · [`ee97bc3b3552`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ee97bc3b35528983e9f9406f3d3f66eaccf3dfa0) — chore: remove no-longer-needed public site-control challenge
- 2026-11-30T17:51:53Z · [`f3f1e6898e11`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f3f1e6898e11a2d2af1a167b31fbc9f9f7715e5e) — test: completed BPV ownership challenge is no longer served

## PR #95 — MERGED

**Original commits:** 5 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/95/files).

- 2026-11-30T18:16:06Z · [`cbbf24e2373d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cbbf24e2373d23b3786d837c738cc16e32898d8d) — ui: remove obsolete illustrative homepage market workspace and its demo script
- 2026-11-30T18:16:12Z · [`443dd46fa314`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/443dd46fa314f551a960697b8917a313236ea6dc) — security: prevent public direct links serving approved proofs of inactive accounts
- 2026-11-30T18:16:24Z · [`715027db2bea`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/715027db2bea41c543703242edcd7c4c66fffbc4) — test: retired homepage demo and disabled-owner proof gating
- 2026-11-30T18:16:43Z · [`2ed5fd47d073`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2ed5fd47d073764a067290296c35278a7a78ec50) — ui: rebalance homepage hero after removing mock preview column
- 2026-11-30T18:17:16Z · [`a79540bdb233`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a79540bdb2335ee30a6cd506ffb970ba972664cf) — test: replace removed demo expectations with real homepage navigation checks

## PR #96 — MERGED

**Original commits:** 8 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/96/files).

- 2026-11-30T18:45:12Z · [`07344b823aa9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/07344b823aa9fd70a33a40fb96880ff5e12fa8ed) — ui: restore interactive market preview; remove only misleading illustrative badge
- 2026-11-30T18:45:25Z · [`361a280e9a80`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/361a280e9a80b9dbfb87f854ea60c7a97480a17d) — ui: remove entire empty demo badge while retaining interactive gallery preview
- 2026-11-30T18:45:42Z · [`ee2fe5b3f29c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ee2fe5b3f29c8378a3ee74d1a6718d234ee2d069) — security: prevent caching of authenticated private API responses across browsers and proxies
- 2026-11-30T18:45:51Z · [`c13182f6e272`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c13182f6e27268841a0b34bc17ec1ff62cf57b16) — test: ensure real interactive homepage preview remains and misleading badge stays removed
- 2026-11-30T18:45:59Z · [`1c29eb0aba07`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1c29eb0aba07bdfb877dd99d4a9b9b334617d256) — test: verify private API authentication, no-store headers and restored homepage demo
- 2026-11-30T18:47:21Z · [`41e1e57cd6d1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/41e1e57cd6d1cf60f148dec321e180fb3ad593fc) — test compat: retain established no-store private cache directive ordering
- 2026-11-30T18:47:27Z · [`b3e45d9caed3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b3e45d9caed35e63a92a6f2500642f2047a8b86c) — test: align regression with restored interactive demo and secure cache headers
- 2026-11-30T18:47:29Z · [`6dde551e73fd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6dde551e73fdd6c5ce076474d3a05aec2f946843) — test: align regression with restored interactive demo and secure cache headers

## PR #97 — MERGED

**Original commits:** 5 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/97/files).

- 2026-11-30T19:01:45Z · [`523e49e31452`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/523e49e3145254d9ccaecb486ef63e14e5761ac1) — ui: put ROI calculator and My Picks Hub on dashboard and collapse market navigation
- 2026-11-30T19:01:57Z · [`15f232f72cb7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/15f232f72cb7dc301188161266a6f5609071ee87) — style: use freed right rail width for responsive dashboard and grouped navigation
- 2026-11-30T19:02:18Z · [`99cba037455b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/99cba037455b012cbd0053dbebc95640cbd52e68) — test: preserve market routes while validating grouped nav and dashboard-only ROI calculator
- 2026-11-30T19:02:26Z · [`80c47fce8265`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/80c47fce8265e1eba91cae95fd339acc04c25731) — test: compact dashboard keeps calculator, picks and all market routes
- 2026-11-30T19:03:48Z · [`9e8f97c23b8e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9e8f97c23b8e52104d03ea90da926ff8a8818be2) — test: verify 1X2 route from expandable Markets navigation

## PR #98 — MERGED

**Original commits:** 11 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/98/files).

- 2026-11-30T20:00:13Z · [`295f0e4c1f79`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/295f0e4c1f797825720b8324dbd45e786b49c4c7) — ui: fixture-first VIP markets, retire dashboard DC research and summarize member win proofs
- 2026-11-30T20:00:29Z · [`0f83ea8f0524`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0f83ea8f05249dabe50f54062430a052a400cdcc) — ui: surface existing Predictor Coins Wallet in My Account with real available PC balance
- 2026-11-30T20:00:47Z · [`37e536a429fe`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/37e536a429fe6c3ef3772fbc26a3f0dfc1b1a7c4) — feat: count all member Win Proof statuses without capped thumbnail listing
- 2026-11-30T20:00:54Z · [`865d9cdfd8ce`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/865d9cdfd8cea3e7fed03c0a2e6c362ee2a6fde1) — api: return exact owner-scoped Win Proof counts alongside existing records
- 2026-11-30T20:01:01Z · [`6d2592d405e1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6d2592d405e1c599789199e1b970c404da63c7ec) — ui: use accurate server-side Win Proof submission totals
- 2026-11-30T20:01:13Z · [`dbefdcc74530`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dbefdcc7453077409fa4eeb28e3fec1a9200cec4) — test: fixture disclosure, owner proof totals and wallet account navigation
- 2026-11-30T20:01:27Z · [`1108e130400a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1108e130400ac7b6fe1b4240b2e535bfcd01ba26) — ui: refresh shared dashboard assets after layout consolidation
- 2026-11-30T20:01:30Z · [`622ed0a1c231`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/622ed0a1c231d8f9bb7fddd62f611dce3dc6e831) — ui: refresh shared dashboard assets after layout consolidation
- 2026-11-30T20:01:34Z · [`e43228b766f1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e43228b766f1720a47c7fab279cd7b2d223498f4) — ui: refresh shared dashboard assets after layout consolidation
- 2026-11-30T20:02:51Z · [`3b30b960b100`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3b30b960b10017952a1585666161d9659bf85cd6) — test: verify current cache-busted dashboard script version
- 2026-11-30T20:02:54Z · [`bfa802ba62b9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bfa802ba62b992eeea7e76db3fcf0a909fe05514) — test: verify current cache-busted dashboard script version

## PR #99 — MERGED

**Original commits:** 14 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/99/files).

- 2026-11-30T20:21:24Z · [`c6ed36704041`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c6ed36704041d4e6f8cd877565152817009ffa86) — feat: add theme-neutral client home dashboard with live account overview and shortcuts
- 2026-11-30T20:21:47Z · [`7ab01565f3cb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7ab01565f3cbbbd0db2c61ba3575ffe676c9cbe2) — style: add theme-token-only responsive BPV dashboard cards and detail views
- 2026-11-30T20:22:12Z · [`56f4f8042a66`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/56f4f8042a668952021e03229b973efa1411a0fd) — feat: add admin operations home, live queue counts and shortcuts
- 2026-11-30T20:22:28Z · [`fae551d7a00c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fae551d7a00c697bcb21f6320bbc65f59b31d0f0) — fix: reveal the containing dashboard detail section for nested hash routes
- 2026-11-30T20:22:39Z · [`895d81c3278e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/895d81c3278ea255ac122ebe878ea102440ff9b1) — ui: convert admin overview into compact operations dashboard and grouped navigation
- 2026-11-30T20:22:53Z · [`3ddb5f6ae365`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3ddb5f6ae365c860a2d81e39c941c8f8b15db256) — style: admin dashboard cards and review shortcuts inherit all existing theme colors
- 2026-11-30T20:23:02Z · [`ee802a8114a8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ee802a8114a8274745c4c1b9acfcb5ac1af50769) — ui: load redesigned BPV dashboard with fresh shared theme assets
- 2026-11-30T20:23:05Z · [`2b9169d27968`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2b9169d2796824a1b19b54b5f8f88e55ada3ed77) — ui: load redesigned BPV dashboard with fresh shared theme assets
- 2026-11-30T20:23:08Z · [`6a950c38f602`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6a950c38f6028a36d0649ea9abd9f89d2d7da40d) — ui: load redesigned BPV dashboard with fresh shared theme assets
- 2026-11-30T20:23:18Z · [`c315565cfca3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c315565cfca3a181977c5c0aa35fd1eed30d1f1a) — test: require current versioned dashboard and theme assets
- 2026-11-30T20:23:21Z · [`e2be8c29adfe`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e2be8c29adfe8c38c8b3775ab971351489fa932d) — test: require current versioned dashboard and theme assets
- 2026-11-30T20:23:29Z · [`26797b0ce1b6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/26797b0ce1b64fd50cb9adf9cef243a81f1b1285) — test: guard real-data dashboards, account separation and shared themes
- 2026-11-30T20:24:34Z · [`380ffe8d1037`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/380ffe8d103787d23401e60b59cd3ad3d8e10635) — ui: add a genuine saved-combo widget and show only featured qualifying picks
- 2026-11-30T20:25:01Z · [`8961d3f4e812`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8961d3f4e8124eaba21dca867244f6b10952a3cf) — test: scope original animation layout assertion to its own stylesheet section

## PR #100 — MERGED

**Original commits:** 11 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/100/files).

- 2026-11-30T20:35:39Z · [`772ebe351c2a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/772ebe351c2a6b8bf785e79d74f35134468988a6) — fix: actually serve client and admin dashboard scripts referenced by the pages
- 2026-11-30T20:36:09Z · [`838a71068b7e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/838a71068b7ef2e227211fb240b611726df6e450) — ui: replace bloated dashboard with compact account summary and VIP current-day count card
- 2026-11-30T20:36:30Z · [`f2a4061f1f72`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f2a4061f1f72419fb2278902841cb66ab658e23e) — style: compact one-screen dashboard and keep client/admin navigation accessible while scrolling
- 2026-11-30T20:36:51Z · [`3fa33484321e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3fa33484321e6ef71446aab8df5ac9b64b016824) — perf: keep VIP predictions in VIP only, defer detailed panels, and force fresh compact dashboard assets
- 2026-11-30T20:36:59Z · [`08616e0fc4ab`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/08616e0fc4abc6dd8920748b9fda31c9a1b34727) — ui: load verified admin dashboard script and refreshed sticky-navigation styles
- 2026-11-30T20:37:22Z · [`2b8108da4d75`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2b8108da4d7598edda50a7f77d5c17bf04349ad2) — test: expect refreshed compact client and dashboard assets instead of stale versions
- 2026-11-30T20:37:25Z · [`229cbbefceeb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/229cbbefceeb92f9c9b1edb2a761a1c20a17571c) — test: expect refreshed compact client and dashboard assets instead of stale versions
- 2026-11-30T20:37:31Z · [`a9308bcc7357`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a9308bcc73577c6ac643bc8df861eb47a82f4eb8) — test: assert VIP is count-only and account/security stay outside compact home
- 2026-11-30T20:37:41Z · [`7d5f25303a7f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7d5f25303a7ffb01fb43c5faaa2e38420b70ad3b) — test: catch missing dashboard script routes and enforce VIP count-only compact home
- 2026-11-30T20:38:18Z · [`464ef3cd4e1c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/464ef3cd4e1cb6a05cead0a943eaff5779740df5) — ui: keep all client routes on the same refreshed sticky-navigation assets
- 2026-11-30T20:38:22Z · [`8a5c0f5aaa7f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8a5c0f5aaa7fa223a0cf0bbe88376e66b4fc8e7b) — ui: keep all client routes on the same refreshed sticky-navigation assets

## PR #101 — MERGED

**Original commits:** 3 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/101/files).

- 2026-11-30T20:46:25Z · [`e4fb05c012c0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e4fb05c012c047c615ab4343856053db516e4862) — ui: show compact bet, final goals and outcome in market history; remove timing paragraphs
- 2026-11-30T20:46:41Z · [`4752c3494f60`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4752c3494f60b1e66ad4e546eb9493c704dcb16e) — test: keep settled results limited to bet, goals and outcome across themes
- 2026-11-30T20:48:01Z · [`7c0ef486b36c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7c0ef486b36c4d8573d5c8d2eace79f6469ebfa0) — style: keep shared BPV theme stylesheet last so all existing themes remain authoritative

## PR #102 — MERGED

**Original commits:** 18 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/102/files).

- 2026-11-30T20:59:15Z · [`770be88d352d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/770be88d352d12dd8d61e9061e5de5bdd1ad5f87) — ui: apply Design 02 banner to VIP with verified dynamic matchday and EAT details
- 2026-11-30T20:59:52Z · [`10aa111b214c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/10aa111b214cab9afa663f71e8d719966fa8fb61) — style: animate accent details for all BPV headers and theme-preserving Design 02 VIP banner
- 2026-11-30T21:00:43Z · [`3c1c671d7ad3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3c1c671d7ad363205ee388d02d7321c2a9724174) — style: refresh shared theme-aware lively headings across BPV
- 2026-11-30T21:00:45Z · [`7cb3d66c1d97`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7cb3d66c1d977386d3542c69256c699573b3ede8) — style: refresh shared theme-aware lively headings across BPV
- 2026-11-30T21:00:48Z · [`83f60ae2580d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/83f60ae2580ddec828ea9418a21e8ae51d249e63) — style: refresh shared theme-aware lively headings across BPV
- 2026-11-30T21:00:50Z · [`ee216bffdbfa`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ee216bffdbfa5ec7f67cb06b6818c660501a9fb6) — style: refresh shared theme-aware lively headings across BPV
- 2026-11-30T21:00:53Z · [`47072a967ac9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/47072a967ac9490189fcc035e2fc7631e176c6e6) — style: refresh shared theme-aware lively headings across BPV
- 2026-11-30T21:00:55Z · [`2f639f3bfd75`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2f639f3bfd75170a6a510389eeb527f188eea2d7) — style: refresh shared theme-aware lively headings across BPV
- 2026-11-30T21:00:58Z · [`6034e9867649`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6034e9867649a3ad85ac4b6cbdaa9a94a4dbeb0c) — style: refresh shared theme-aware lively headings across BPV
- 2026-11-30T21:01:00Z · [`6d7ce0a1dd73`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6d7ce0a1dd733d4d7c5d525b296b3eb4b3ffcc42) — style: refresh shared theme-aware lively headings across BPV
- 2026-11-30T21:01:25Z · [`4d183ba5f8c0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4d183ba5f8c0f6deee2f33e548ff461eccb082b0) — ui: refresh lively header styling without theme palette changes
- 2026-11-30T21:01:28Z · [`dfcdbcea9309`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dfcdbcea93092201af8a8a335e4897c2c4f06363) — ui: refresh lively header styling without theme palette changes
- 2026-11-30T21:01:31Z · [`69f83b5f609c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/69f83b5f609c014cf42c5729d603446baff4dd39) — ui: refresh lively header styling without theme palette changes
- 2026-11-30T21:01:39Z · [`23cde96b0112`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/23cde96b0112a96ce63ed1cf988f07edcdcc0563) — style: consistent theme-safe lively heading styling for account pages
- 2026-11-30T21:01:54Z · [`f0021625626e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f0021625626e33ef98b3ba553641e23d89e62f31) — style: extend theme-aware accent headers to signup, access and account screens
- 2026-11-30T21:02:02Z · [`aea0bae0cd90`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/aea0bae0cd907e9ba575ac18d0c9934309ff76d1) — ui: give private Rotation Lab header the same accent using its existing colors
- 2026-11-30T21:02:23Z · [`60b3c59d5ad4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/60b3c59d5ad4d83bfbba0391779234472e79cbbb) — test: expect redesigned VIP Market Watch title and live matchday badge
- 2026-11-30T21:02:34Z · [`dd9c77817c6a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dd9c77817c6a5656cab4024201721e3956792e36) — test: enforce Design 02 verified VIP metadata, all-page theme styling and reduced motion

## PR #103 — MERGED

**Original commits:** 17 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/103/files).

- 2026-11-30T21:14:35Z · [`3c685b0faf20`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3c685b0faf201d060050a49e3f81e6cac9eb04ae) — fix(admin): single-row mobile navigation; close dropdown on scroll or selection
- 2026-11-30T21:14:52Z · [`e4cbe76acfc8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e4cbe76acfc85d21bc506c05465fccf5c50ca722) — style: replace oversized sticky admin tabs with compact accessible mobile sections
- 2026-11-30T21:15:00Z · [`41377d8ed443`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/41377d8ed4436ffbb6a53aa0e5556fc000f821dc) — fix: admin quick-action selection must not reopen closed mobile dropdown
- 2026-11-30T21:15:11Z · [`7cabc0b8a58c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7cabc0b8a58c569523828f0db965496c4d41fdce) — test: no persistent admin mobile menu overlay and accessible compact navigation
- 2026-11-30T21:16:11Z · [`e57c306b6020`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e57c306b6020ffd76a491c84719b0bae835ba606) — ui(admin): move Client view to grouped navigation and Sign out to page footer
- 2026-11-30T21:16:22Z · [`19f2da48acc6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/19f2da48acc61c67d5e76df6a9ab84db2e613603) — style(admin): theme-safe Client view in menu and Sign out in bottom footer
- 2026-11-30T21:16:41Z · [`319b1c0085a4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/319b1c0085a47c025ad53053a1d53b59b3293517) — ui(admin): keep Client view visible beside Dashboard and admin section tabs
- 2026-11-30T21:16:51Z · [`376964bb1b3e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/376964bb1b3e60865975e94b1a37c958e4ecbf05) — style(admin): fit Dashboard, Client view and Sections in one small mobile row
- 2026-11-30T21:17:00Z · [`264b8119bc7e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/264b8119bc7e7be01cfb10768e8bcf2d1def52ae) — test: Client view stays visible beside Dashboard; Sign out only in footer
- 2026-11-30T21:17:29Z · [`3070ba5531c2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3070ba5531c2921a32bd034f0919466467170bff) — fix(admin): expand mobile menu in document flow instead of overlaying work content
- 2026-11-30T21:17:36Z · [`e6f6d6b00cb6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e6f6d6b00cb6992b2fdec1c2168094b34d9602c9) — test: mobile admin menu takes page space and never overlays forms
- 2026-11-30T21:18:56Z · [`86e8f4557eec`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/86e8f4557eecd2815123b4a949085d7206c16a0e) — test: verify theme stylesheet cache-busting without hardcoding stale admin version
- 2026-11-30T21:19:31Z · [`5db8023bd10d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5db8023bd10d4faed6905b623368c4295684224d) — ui(vip): collapse fixture to BTTS/Overs/Unders; expand per-market options with current win rates
- 2026-11-30T21:19:48Z · [`fa77b721915a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fa77b721915afe64f025d025f58def48cc5f89a8) — test: verify fixture shows only categories, expands to exact bets and truthful current rates
- 2026-11-30T21:19:59Z · [`53b2a1260ac8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/53b2a1260ac83fca92892536a6b6e0a7317b3c05) — test: correctly match versioned theme asset URLs across pages
- 2026-11-30T21:20:08Z · [`19fbef37e774`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/19fbef37e77453ad8ff6b2c32fdd647c041dcb9e) — ui(vip): show exact BTTS / OVERS / UNDERS category labels before expanding fixture
- 2026-11-30T21:20:59Z · [`d60fb37abd5a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d60fb37abd5a0a624df0fafee10b01ef4dd94e8a) — ui(vip): keep fixture category badges in predictable BTTS → OVERS → UNDERS order

## PR #104 — CLOSED / NOT MERGED

**Original commits:** 20 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/104/files).

- 2026-11-30T21:14:35Z · [`3c685b0faf20`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3c685b0faf201d060050a49e3f81e6cac9eb04ae) — fix(admin): single-row mobile navigation; close dropdown on scroll or selection
- 2026-11-30T21:14:52Z · [`e4cbe76acfc8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e4cbe76acfc85d21bc506c05465fccf5c50ca722) — style: replace oversized sticky admin tabs with compact accessible mobile sections
- 2026-11-30T21:15:00Z · [`41377d8ed443`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/41377d8ed4436ffbb6a53aa0e5556fc000f821dc) — fix: admin quick-action selection must not reopen closed mobile dropdown
- 2026-11-30T21:15:11Z · [`7cabc0b8a58c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7cabc0b8a58c569523828f0db965496c4d41fdce) — test: no persistent admin mobile menu overlay and accessible compact navigation
- 2026-11-30T21:16:11Z · [`e57c306b6020`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e57c306b6020ffd76a491c84719b0bae835ba606) — ui(admin): move Client view to grouped navigation and Sign out to page footer
- 2026-11-30T21:16:22Z · [`19f2da48acc6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/19f2da48acc61c67d5e76df6a9ab84db2e613603) — style(admin): theme-safe Client view in menu and Sign out in bottom footer
- 2026-11-30T21:16:41Z · [`319b1c0085a4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/319b1c0085a47c025ad53053a1d53b59b3293517) — ui(admin): keep Client view visible beside Dashboard and admin section tabs
- 2026-11-30T21:16:51Z · [`376964bb1b3e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/376964bb1b3e60865975e94b1a37c958e4ecbf05) — style(admin): fit Dashboard, Client view and Sections in one small mobile row
- 2026-11-30T21:17:00Z · [`264b8119bc7e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/264b8119bc7e7be01cfb10768e8bcf2d1def52ae) — test: Client view stays visible beside Dashboard; Sign out only in footer
- 2026-11-30T21:17:29Z · [`3070ba5531c2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3070ba5531c2921a32bd034f0919466467170bff) — fix(admin): expand mobile menu in document flow instead of overlaying work content
- 2026-11-30T21:17:36Z · [`e6f6d6b00cb6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e6f6d6b00cb6992b2fdec1c2168094b34d9602c9) — test: mobile admin menu takes page space and never overlays forms
- 2026-11-30T21:18:56Z · [`86e8f4557eec`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/86e8f4557eecd2815123b4a949085d7206c16a0e) — test: verify theme stylesheet cache-busting without hardcoding stale admin version
- 2026-11-30T21:19:31Z · [`5db8023bd10d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5db8023bd10d4faed6905b623368c4295684224d) — ui(vip): collapse fixture to BTTS/Overs/Unders; expand per-market options with current win rates
- 2026-11-30T21:19:48Z · [`fa77b721915a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fa77b721915afe64f025d025f58def48cc5f89a8) — test: verify fixture shows only categories, expands to exact bets and truthful current rates
- 2026-11-30T21:19:59Z · [`53b2a1260ac8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/53b2a1260ac83fca92892536a6b6e0a7317b3c05) — test: correctly match versioned theme asset URLs across pages
- 2026-11-30T21:20:08Z · [`19fbef37e774`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/19fbef37e77453ad8ff6b2c32fdd647c041dcb9e) — ui(vip): show exact BTTS / OVERS / UNDERS category labels before expanding fixture
- 2026-11-30T21:20:59Z · [`d60fb37abd5a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d60fb37abd5a0a624df0fafee10b01ef4dd94e8a) — ui(vip): keep fixture category badges in predictable BTTS → OVERS → UNDERS order
- 2026-11-30T21:31:03Z · [`7579f06c642b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7579f06c642b7cca06a629b2e5b87c0f90f5e91c) — fix(VIP): show only BTTS/OVERS/UNDERS at fixture level; open individual current-rate selections on team tap
- 2026-11-30T21:31:16Z · [`f8ebf70e49bd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f8ebf70e49bda3a41deb324f2d241dad63100ef1) — fix: preserve exact available market selection labels and avoid redundant links
- 2026-11-30T21:31:29Z · [`d7b0198c4950`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d7b0198c49508385bd129f7d2e2be7de0b2b26a9) — test: VIP fixture chips show only BTTS/OVERS/UNDERS; selections retain current win rates after expansion

## PR #105 — MERGED

**Original commits:** 2 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/105/files).

- 2026-11-30T21:32:37Z · [`780681c37374`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/780681c37374041712d1c4a178f38e3936a49537) — ui: VIP compact BTTS/OVERS/UNDERS family chips with expandable team choices and current win rates
- 2026-11-30T21:32:44Z · [`2cc942ce9aa2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2cc942ce9aa2df2658e82327b65af6ad99572f0e) — test: fixture chips are market families and expanded bets retain real current-season win rates

## PR #106 — MERGED

**Original commits:** 5 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/106/files).

- 2026-11-30T21:49:06Z · [`5d918f17a62e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5d918f17a62ecca588374d60c5025cbee54033b5) — feat: generate cached BPV social preview JPEG for shared links
- 2026-11-30T21:49:17Z · [`478d181077f0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/478d181077f0f8f773ba5cc83b64dd1743d2054c) — feat: expose public cacheable social-preview JPEG with GET and HEAD
- 2026-11-30T21:49:25Z · [`cbf180e574d7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cbf180e574d78fbdb889986ad6ba8ae4c64f568a) — seo: add WhatsApp, Facebook, Telegram and X preview metadata to landing page
- 2026-11-30T21:49:36Z · [`1e9a90ef789e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1e9a90ef789eabecb948272b981d4eebf3665724) — test: verify public JPEG preview and Open Graph metadata for WhatsApp
- 2026-11-30T21:49:52Z · [`aac892fe79b7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/aac892fe79b78ab6cfd4b462b7d540c5647b5e13) — test: use unambiguous JPEG magic byte assertion

## PR #107 — MERGED

**Original commits:** 8 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/107/files).

- 2026-12-01T01:05:45Z · [`4df2a4508184`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4df2a4508184c50ee74ce1b42a5d5944f19ca48b) — fix: collapse admin desktop navigation when pointer leaves or clicks away
- 2026-12-01T01:06:48Z · [`753d813bb7bd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/753d813bb7bdf05c4931ca77964afd7b1d75f860) — fix: respond 200 to HEAD / for link-preview crawlers
- 2026-12-01T01:07:05Z · [`9fff89ca6d33`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9fff89ca6d33577e0df5c3dbec1f2f2acb5d537d) — test: desktop navigation collapses on pointer leave without affecting mobile taps
- 2026-12-01T01:07:12Z · [`82bdc2a7131d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/82bdc2a7131da7ac4cae3e1004cacd54d86ca304) — test: link-preview crawlers can HEAD public homepage then GET Open Graph tags
- 2026-12-01T01:07:42Z · [`ac9fcf4b1e46`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ac9fcf4b1e468ef79b4d33b33fb1e845360a516d) — compat: use baseline JPEG preview for conservative social crawler decoders
- 2026-12-01T01:07:51Z · [`a7fde6b9ec56`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a7fde6b9ec56b1940bc65370ce9b1d59ae03d847) — seo: place Open Graph metadata before scripts and refresh baseline JPEG preview URL
- 2026-12-01T01:07:59Z · [`1264990e9f5a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1264990e9f5ae83635eb6a7e024e567d91321757) — test: assert refreshed WhatsApp preview URL and HEAD compatibility
- 2026-12-01T01:09:23Z · [`bf1062a391cd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bf1062a391cd5565a538e8d8dda3f177ad4515fc) — test: recognize guarded outside-click handler for mobile and desktop

## PR #108 — MERGED

**Original commits:** 4 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/108/files).

- 2026-12-01T01:17:38Z · [`e42171fb98b0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e42171fb98b03eb18b602390e6ec5786b1fcef60) — feat(admin): auto-hide mobile navigation on downward scroll and restore upward
- 2026-12-01T01:17:47Z · [`0b9609f69c69`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0b9609f69c69442f41b56e2c08d45a501d736c8c) — style: mobile admin nav slides out on scroll down with reduced-motion support
- 2026-12-01T01:17:58Z · [`1ff27c932102`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1ff27c9321029b6b45f2bfd8de85739452828406) — test: validate mobile nav hides on down-scroll and restores on up-scroll
- 2026-12-01T01:18:16Z · [`130610993133`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1306109931331c00c839ae156668c45f754500b4) — test: assert latest admin mobile-nav CSS asset version

## PR #109 — MERGED

**Original commits:** 3 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/109/files).

- 2026-12-01T01:23:30Z · [`8022fe95d8c7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8022fe95d8c71621857a3dd88968ec42f01edfdf) — ui: auto-dismiss custom settings dropdowns and theme picker after cursor exits
- 2026-12-01T01:23:40Z · [`f7557233c448`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f7557233c448eb1cb8b1e25d25481489cea2e969) — ui: close client account settings popover when pointer leaves trigger and floating menu
- 2026-12-01T01:24:01Z · [`67df38b78eb5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/67df38b78eb5af44e901d6cd415fa45eb0694f09) — test: auto-close settings popovers with cursor grace while preserving touch and disclosure accordions

## PR #110 — MERGED

**Original commits:** 3 · [Changes](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/110/files).

- 2026-12-01T01:29:43Z · [`2885cf10e8e4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2885cf10e8e43d4ff4d1b96330803e1b18517d3f) — docs: update full BPV history through PR 109 with production snapshot, unresolved issues, and ChatGPT takeover instructions
- 2026-12-01T01:30:21Z · [`ab7e767c0471`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ab7e767c047167156f5c8fa8ddf1fead69021e1e) — docs: add fresh-ChatGPT onboarding prompt, source map and verification procedure
- 2026-12-01T01:30:33Z · [`c886ac9d1376`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c886ac9d1376b7976c09b58998e20903c9a0ab8f) — docs: link new ChatGPT takeover guide and complete updated handover from README

---

**Coverage verification (1 December 2026):** 110 of 110 PR commit lists retrieved, **883 PR source-commit occurrences (821 distinct SHAs)**. Repetition occurs where the same source commit is part of more than one PR's history. Includes PR #2 (OPEN, unmerged) and PRs #85/#104 (CLOSED without merge); do not treat their code as deployed. This expands upon the separately indexed **278 commits reachable in main**. PR #111 or later documentation commits did not exist at the captured snapshot and should be appended or regenerated at the next update. Other abandoned/deleted/private refs outside accessible PR history remain outside the recoverable evidence.
