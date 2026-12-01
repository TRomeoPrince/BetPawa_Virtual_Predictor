# BPV — Complete Recorded `main` Commit History

**Inventory generated:** 2026-12-01 (Africa/Kampala)  
**Repository:** https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor  
**Snapshot `main` HEAD:** `18275bb22f5bb7e13940ba7758976a5604a39aee`  
**Coverage:** 278 commits in the default branch's reachable history, earliest 2026-10-01 to latest 2026-12-01.  
**Time display:** UTC. Each entry links to GitHub's **exact code diff**, including every changed path, addition and deletion. Original public commit-message details are also retained below their entries.

> **Scope note:** This is an exhaustive index of commits reachable from the documented `main` baseline, *not* a claim to include every unmerged, deleted, private or branch-only commit. Squash merges produce a new `main` commit while the original feature-branch commits may not be `main` ancestors. The [all-PR chronology](PULL_REQUESTS.md) captures reviews, closed work and branch changes separately. Historical pre-repository work cannot be reconstructed from Git metadata. This documentation branch itself is not included in its pre-merge snapshot; future documentation changes should regenerate the index or link their PR. Never infer operational success solely from a commit message.

**How to use this record:** Find a feature/date below, open the SHA link to review its exact patch, cross-check the PR's intent and acceptance in [PULL_REQUESTS.md](PULL_REQUESTS.md), and read the owner decisions and current state in [../HANDOVER.md](../HANDOVER.md). Branch and file history in GitHub remain the final source of exact edits.

---


## 2026-10-01 (UTC)

- **2026-10-01 07:12** · [`89577209b0eb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/89577209b0eb624d182d1a884345401913a9ac05) — chore: initialize TG Mining Bot repository
- **2026-10-01 07:27** · [`3030c8c9a45c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3030c8c9a45cb029be2bc745cdb48a3f47f1d40f) — Add Python dependencies
- **2026-10-01 07:27** · [`a66d5c21c281`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a66d5c21c28154dd8df87b0ca97f752842edd279) — Add environment template
- **2026-10-01 07:27** · [`f9a0eeaae245`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f9a0eeaae245b6e62b07a38a91421ba6a74db89b) — Add gitignore
- **2026-10-01 07:27** · [`b4283e75d391`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b4283e75d391629507554139cd2fcdb9079f9ae7) — Create app package
- **2026-10-01 07:27** · [`719aad42e81d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/719aad42e81de5be8d179b59ffc5c01b457a0127) — Add application configuration
- **2026-10-01 07:28** · [`7364b7d0a94b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7364b7d0a94bacb5ad659f6f2ad93cfecb5f5ad9) — Add SQLite mining and referral storage
- **2026-10-01 07:29** · [`06a49d621fe6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/06a49d621fe6fe01c90ff0deb90d7332daca9598) — Add Telegram mining bot MVP
- **2026-10-01 07:29** · [`2a0c3c1becb4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2a0c3c1becb471a80cb5c17062dc079dcd1332dc) — Fix callback user handling and finalize MVP flow
- **2026-10-01 07:29** · [`8c8f9b22e6e5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8c8f9b22e6e587ac4ba2c9ba9555b1cd1793f368) — Document mining bot MVP and local setup

## 2026-10-07 (UTC)

- **2026-10-07 11:55** · [`61892ebbd13f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/61892ebbd13fd568c70c25588398de7bd4d3d243) — Add leaderboard query
- **2026-10-07 11:56** · [`dcffb9592769`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dcffb9592769423e439085fd9234184460b09a21) — Build interactive dashboard navigation

## 2026-10-19 (UTC)

- **2026-10-19 14:00** · [`9a47161985c9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9a47161985c9943bee9170eb9770c43e4714f589) — Replace mining bot with BetPawa Predictor v0.2.0
- **2026-10-19 14:25** · [`e70fc406fbaa`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e70fc406fbaaf4d5cec99c440394aaf294457b78) — Improve live feed discovery and move predictor to port 8010
- **2026-10-19 15:03** · [`398b22d2af6c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/398b22d2af6c661caccc78207ed1836f6886428f) — Make live event capture resilient to unavailable Chrome response bodies
- **2026-10-19 15:21** · [`878464fd8359`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/878464fd8359c31acf2cda8a2ccc8e1d3c38c357) — Wait for completed betPawa responses before reading event bodies
- **2026-10-19 15:26** · [`0fc638b8f4fe`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0fc638b8f4fed0966b0ffc7105599a119215a50b) — Request betPawa round feeds as isolated JSON instead of protobuf
- **2026-10-19 16:05** · [`ea5e7c7c1c73`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ea5e7c7c1c738ca97ed0a3eef08676cff91639e1) — Add personal prediction results and persistent fast caching
- **2026-10-19 16:06** · [`a93ef1ac4c7d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a93ef1ac4c7d9c7154a15166381f1d8430a98003) — Show the user's last completed prediction result
- **2026-10-19 17:02** · [`8eba4d9646e8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8eba4d9646e8574f74182e0aad57c0c8cd2f62a5) — Prepare v0.3 personal results for multi-market strategies
- **2026-10-19 18:35** · [`604f943cc0f7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/604f943cc0f79274159d4cfb2b0e31e7fcd39445) — Add qualified 41-rule multi-market strategy registry and engine
- **2026-10-19 18:36** · [`3f69b24752ef`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3f69b24752efe578cfd87aa91689b91ab1027ff4) — Wire qualified multi-market rules into live predictor and history
- **2026-10-19 18:37** · [`ea5dc78352d9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ea5dc78352d9eedc52d918a5e7c78640bc412d86) — Add grouped multi-market candidate UI and strategy filters
- **2026-10-19 18:38** · [`d840c7690f98`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d840c7690f980520a9663a7af998a2cbcacdc164) — Fix prediction support upsert for v0.3.2

## 2026-10-20 (UTC)

- **2026-10-20 00:27** · [`441aaa6df66b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/441aaa6df66b9d7f64e9dc8e1c8d822f15f9e061) — Hide private strategy logic from public API and UI
- **2026-10-20 14:33** · [`cd6c39cb7626`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cd6c39cb762689ced79772b50a0de1097f97e705) — Split predictor UI into separate market pages
- **2026-10-20 14:41** · [`d3a0e0f4098f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d3a0e0f4098fd62ee80269f0ff21ef0fa6a2516f) — Rank picks and add persistent user combos by league
- **2026-10-20 14:55** · [`40f37caa7c86`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/40f37caa7c869d1c2015113b197832fcd510ed64) — Change local predictor port to 8011
- **2026-10-20 14:55** · [`e9cfddb48e4e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e9cfddb48e4e506058d29905dd4786dcfae30845) — Document new local port
- **2026-10-20 14:55** · [`51e704140a4a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/51e704140a4a71217d3b7dbb2498206b9bed0d78) — Track English live pattern and fix stale backend combo errors
- **2026-10-20 14:56** · [`07eb996c1371`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/07eb996c13716a8e5d9b2422a54dc28de47e306a) — Stop English tracker after season abandonment
- **2026-10-20 15:03** · [`f64d9b30b75d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f64d9b30b75db7c96bc08fbfb6155b69ead99396) — Add Pattern 2 transition strategy family and validation tests
- **2026-10-20 15:05** · [`caa1291b2180`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/caa1291b21809217a3aa038cbce3aa6f03c3ac8f) — Add automated Pattern 2 CI checks
- **2026-10-20 15:19** · [`5b3bc7c08618`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5b3bc7c086184e0290cf405f91e1919bb5f82624) — Add estimated EAT time-window confirmation layer
- **2026-10-20 15:20** · [`c8bfeff11edb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c8bfeff11edb505dc219d141ff6e08b11bf53ce7) — Fix time tests and verify time persistence end to end
- **2026-10-20 20:10** · [`22ae8f6c25ce`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/22ae8f6c25ceb5d747c14cc53162796eb9b7fb28) — Keep English tracker recoverable after repeated losses
- **2026-10-20 20:18** · [`e457eed768a0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e457eed768a02804fdfad73f5d5def077404a60e) — Prevent stale frontend cache after predictor updates

## 2026-10-21 (UTC)

- **2026-10-21 04:16** · [`1e9ac3ddcc33`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1e9ac3ddcc33ae8823542f6b2f93ce7a772215ba) — Add client accounts subscriptions and admin console foundation
- **2026-10-21 04:17** · [`ac66469896fc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ac66469896fc5be72c035db18ac628f563f18ef7) — Fix password hash encoding for account login
- **2026-10-21 04:18** · [`e4f5f95df4aa`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e4f5f95df4aafc8b4f7c22ba27a1a15e5b039785) — Add authenticated client and admin API separation
- **2026-10-21 04:19** · [`279683e04bee`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/279683e04beef902f677d1b2d44d9ba27e644dce) — Align client market UI with authenticated v0.4 routes
- **2026-10-21 04:20** · [`152687d4c5de`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/152687d4c5de8c999df508da7bed4d37630670cd) — Document v0.4 access split and compile-check backend

## 2026-10-24 (UTC)

- **2026-10-24 02:25** · [`29e4d01e4fe5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/29e4d01e4fe5e8fbbeccd1cf863a92971fa2df59) — Make historical time alignment explicit
- **2026-10-24 02:25** · [`2230db30e1cc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2230db30e1cc7520d69584659d822623b3fc4329) — Test explicit historical time alignment
- **2026-10-24 02:26** · [`223c409a69c0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/223c409a69c03a6883b9c2c1981f2f819188656a) — Bump predictor to v0.4.1 time alignment
- **2026-10-24 02:27** · [`1b4d55c3035f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1b4d55c3035fa455494c4593f424f1d9f698869f) — Show explicit historical time alignment on client picks
- **2026-10-24 02:27** · [`d70bd56f80f4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d70bd56f80f4e4fe36f858a915965e49384651f1) — Launch v0.4.1 client login page
- **2026-10-24 02:28** · [`5fa96cc4442d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5fa96cc4442d815e6d6ac8bc2ef3fbe7d1c586ca) — Prioritize explicit no-time-match over unconfirmed
- **2026-10-24 02:50** · [`d4ed2877134c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d4ed2877134ccd2d9b83c5aad8f124875e2d0601) — Allow admin client-view preview instead of redirecting back to admin
- **2026-10-24 02:50** · [`73777e770719`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/73777e770719df0efbc61c198ee74e5a8e194fbd) — Show next matchday fixtures and allow selecting qualifying predictions from the fixture list
- **2026-10-24 03:00** · [`9f6a8eca7c45`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9f6a8eca7c45df5fb097e1bd984eb3f94504dc14) — Fix market check HTTP method
- **2026-10-24 03:00** · [`41976e4647d5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/41976e4647d5ce9a898ab3147db094933f90a645) — Allow persistent database path for hosted deployments
- **2026-10-24 03:00** · [`36eebcd4f253`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/36eebcd4f25308a76e80703d98159c1ac0ee7bab) — Support headless Chromium on hosted deployments
- **2026-10-24 03:00** · [`797c1b1dcd67`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/797c1b1dcd67e83026af9e1e4b87f24c25f359ea) — Avoid logging configured hosted admin password
- **2026-10-24 03:01** · [`0c5ffa3ff0a2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0c5ffa3ff0a247fdb80ee3031bd0a84e758fdf83) — Add regression test for market-check HTTP method
- **2026-10-24 03:01** · [`b623ea9035e6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b623ea9035e6e9a9a3084a76e03664538355a4fa) — Add Docker image for hosted predictor
- **2026-10-24 03:01** · [`bf1c0e714ec7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bf1c0e714ec71ff773a422336a4525abf3f48057) — Keep local data and secrets out of hosted image
- **2026-10-24 03:01** · [`7aa5a0168164`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7aa5a0168164c12e0037bc47fb2629ca64357fa5) — Add persistent Render deployment blueprint
- **2026-10-24 03:01** · [`d86873ec87d5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d86873ec87d5be35baf4b1a5bc5de71268e1f855) — Document persistent Render deployment steps
- **2026-10-24 03:02** · [`82d103e60fed`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/82d103e60fedc9ad40ad04de2482f97729a66bbe) — Clean up configurable database path
- **2026-10-24 03:09** · [`b09fd72409b9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b09fd72409b9afe82fbe129aa9b753f9829729a5) — Remove unavailable Under 4.5 market strategies
- **2026-10-24 03:09** · [`4c030311272b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4c030311272b46f00ba5492208a4e6712dc4866b) — Update market documentation after removing Under 4.5
- **2026-10-24 03:10** · [`ffa84d774e33`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ffa84d774e3387183ae5ef66bf6ff8cdf44c8976) — Add regression test excluding unavailable Under 4.5 market

## 2026-10-30 (UTC)

- **2026-10-30 05:18** · [`9a2d67ae3aed`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9a2d67ae3aed4185ef288c99a248dea04d26c958) — Build public client-ready landing page with responsible access messaging
- **2026-10-30 05:18** · [`4f66c37959d0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4f66c37959d07160ed7d80b39c748d22477ebe0b) — Refresh responsive client login with reliable error handling
- **2026-10-30 05:18** · [`72fd9b2e8321`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/72fd9b2e832128c66c31d556bd6fc604b602c407) — Expose account-scoped subscription request history
- **2026-10-30 05:18** · [`2af5b18e56e3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2af5b18e56e3d37f83d828e143ce2dd45a17cb95) — Serve public homepage and account-specific subscription status
- **2026-10-30 05:19** · [`e65d6f724919`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e65d6f724919c69c779eb8130ce8d3d3dd0e1486) — Create responsive client dashboard with plan request status and security controls
- **2026-10-30 05:20** · [`473b7ae47236`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/473b7ae47236dcd6368e5e748e24071f134003fd) — Fix category-scoped history and personal combo performance
- **2026-10-30 05:20** · [`a867a8a5eb0d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a867a8a5eb0d5fde7541fcb8af0011c8baf32359) — Fix client market fixtures, protect private rules, and sanitize history
- **2026-10-30 05:21** · [`104f3e560c30`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/104f3e560c302f7143b7cfc00a5949b7ff06624a) — Match market pages to client design and clarify timestamp limitations
- **2026-10-30 05:21** · [`dabedf6d8e75`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dabedf6d8e759f7c72e86bea4f9c309b1cfca63d) — Add client login, subscription isolation, market history and privacy integration tests
- **2026-10-30 05:21** · [`d996c41d89a9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d996c41d89a93ecf4c597bd6144e2a1432da980e) — Add lightweight test client dependency
- **2026-10-30 05:21** · [`8ee5fb9694e0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8ee5fb9694e07d28ecd1f41e04523c93699cb147) — Run client site integration tests on feature branches and pull requests
- **2026-10-30 05:22** · [`25e778cdb856`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/25e778cdb8563a57e9ffb065b931ca4d84bf78f8) — Verify selected combo grading and private rule protection across endpoints
- **2026-10-30 05:23** · [`fffd5b5eed03`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fffd5b5eed033516fb9258658075d626f788e66e) — Document client site launch requirements and non-billable review steps

## 2026-11-06 (UTC)

- **2026-11-06 16:07** · [`cf4ce740b5c0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cf4ce740b5c05be5dcb9149d1d6a2c4f5b9064f6) — Add centralized My Picks Hub and historical bet journal
  - Recorded notes (39 lines):

    > * Add account-scoped centralized picks and manual bet journal
    > 
    > * Add My Picks Hub page and private picks/bet journal APIs
    > 
    > * Build responsive My Picks Hub with market tabs and personal bet journal
    > 
    > * Enable one-click grading refresh from centralized picks hub
    > 
    > * Feature My Picks Hub prominently on client dashboard
    > 
    > * Link market combos to centralized My Picks Hub
    > 
    > * Test centralized multi-market picks, historical selections and private bet journal
    > 
    > * Protect graded and historical selections from retroactive changes
    > 
    > * Reject late or historical selection changes at API boundary
    > 
    > * Verify immutable graded history and editable current pending selections
    > 
    > * Handle fast tab changes safely and use local dates in bet journal
    > 
    > * Ignore outdated responses when switching hub views rapidly
    > 
    > * Hide internal account key and validate journal dates in Uganda timezone
    > 
    > * Syntax-check client inline JavaScript in CI when Node is available
    > 
    > * Correct JavaScript script extraction for syntax CI
    > 
    > * Show live cross-market combo counts and latest picks on client dashboard
    > 
    > * Expose exact latest-combo counts by market for dashboard
    > 
    > * Display latest-matchday category counts instead of all-time totals
    > 
    > * Deep-link dashboard market tiles into filtered picks hub
    > 
    > * Assert accurate per-market counts for latest saved combo

- **2026-11-06 18:40** · [`668c28b9cead`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/668c28b9ceadedd81967d50b610efb9d8d0f2a0a) — Add supervised client invitations and ngrok tester onboarding
  - Recorded notes (41 lines):

    > * Require secure first-login password rotation and admin-issued resets with session revocation
    > 
    > * Enforce password setup before dashboard or APIs and add admin reset endpoint
    > 
    > * Add dedicated first-login password setup screen for invited clients
    > 
    > * Require 25+ age attestation for first client password setup
    > 
    > * Wire client eligibility confirmation into setup form
    > 
    > * Redirect temporary-password users into first-login setup
    > 
    > * Redesign admin client invitations with one-time credentials, copy actions and password reset
    > 
    > * Align client password change with secure 12-character policy and session rotation
    > 
    > * Add one-click Windows ngrok tunnel launcher for supervised testers
    > 
    > * Document supervised tester onboarding and ngrok setup for Windows
    > 
    > * Update client API tests to complete required first-login password setup
    > 
    > * Use fully onboarded clients in existing picks hub tests
    > 
    > * Validate invitation usernames and plans before creating client accounts
    > 
    > * Always close database connection when client invitation fails validation
    > 
    > * Return reset account directly without rescanning all clients
    > 
    > * Test forced password setup, admin invitations and resets, age attestation and session revocation
    > 
    > * Close test database connection before temporary folder cleanup
    > 
    > * Allow admin to paste public ngrok URL into copied tester invitations
    > 
    > * Document ngrok public URL field for tester invitations
    > 
    > * Prevent caching one-time client credentials in admin API responses
    > 
    > * Link supervised client onboarding and ngrok tester instructions from README


## 2026-11-07 (UTC)

- **2026-11-07 04:30** · [`82544ee7d1df`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/82544ee7d1df5bf363e4456f4850729b77fb7c65) — Implement hashed, expiring activation and personal-login tokens in backend
- **2026-11-07 04:30** · [`e05c8f3b8650`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e05c8f3b8650d76d763b9bd26f021a6fab477274) — Add client activation page, personal sign-in page and admin link controls
- **2026-11-07 04:31** · [`49ffedd71c52`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/49ffedd71c524707c28292d8549a2c0120350d3e) — Test activation, sign-in, rotation, revocation and subscription gating
- **2026-11-07 04:38** · [`1ccb740c295a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1ccb740c295a1e64dc4897f87648e07bc90f99de) — Merge pull request #5 from TRomeoPrince/feature/personal-invitation-links
  - Recorded notes (1 lines):

    > Add one-tap client activation and revocable personal sign-in links

- **2026-11-07 04:49** · [`99c37ddc9ee8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/99c37ddc9ee87d0f1bc1e0975d0dafffa9b45855) — Copy only private links and add confirmed client deletion
- **2026-11-07 04:49** · [`bff042ff150f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bff042ff150f4eb84f91f1d9efa155dea3f7c79f) — Preserve full client invitation and add separate copy-direct-link button
- **2026-11-07 04:50** · [`ae77d0db9bb0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ae77d0db9bb0849a1ea673efeecd703180a77472) — Test deletion isolation, link invalidation and admin authorization
- **2026-11-07 04:50** · [`fe9aada90c5c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fe9aada90c5c0410be9692e92edd220c537990e4) — Merge pull request #6 from TRomeoPrince/feature/links-only-client-deletion
  - Recorded notes (1 lines):

    > Keep full invitations, add direct link copy and client deletion

- **2026-11-07 07:06** · [`54dcb92e7e18`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/54dcb92e7e185530e4f410802f4c8304eecdbd22) — Add exact subscription expiry and shared PUBLIC TRIAL with admin-set password
- **2026-11-07 07:07** · [`837bcea033cc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/837bcea033ccfd251785b5b77562e49aa044d434) — Protect shared trial password and test custom expiry and gating
- **2026-11-07 07:07** · [`2111fdf78d07`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2111fdf78d0723cf1dd4433d454a7dcf1ebdcaca) — Fix public trial admin password input JavaScript selector
- **2026-11-07 07:09** · [`cfff0d2e6141`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cfff0d2e6141f3f5502380a4de2a03858239391d) — Require age attestation for shared public trial and prevent bearer-link bypass
- **2026-11-07 07:09** · [`c821abd1af52`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c821abd1af529391b9a7a90af5ba313e726f8927) — Merge pull request #7 from TRomeoPrince/feature/public-trial-expiry-controls
  - Recorded notes (1 lines):

    > Add exact subscription expiry and admin-set PUBLIC TRIAL login

- **2026-11-07 07:33** · [`373c53ac2e00`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/373c53ac2e006f6feebe3fad25398b285aece036) — Add manual payment proof ledger and exact mobile/crypto receiving instructions
- **2026-11-07 07:33** · [`91ddb87ed936`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/91ddb87ed936a60ca9bddef9557f8a56197ff92c) — Add public payment proof submission and admin verification/activation APIs
- **2026-11-07 07:35** · [`04237a4bd0ad`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/04237a4bd0adc8c24adecc764f7685259e5b288e) — Link public landing page to customer purchase request
- **2026-11-07 07:35** · [`ec0c012dc9ae`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ec0c012dc9ae91e8b96e2bbd3f54c52a452870bf) — Add payment-method, plan selection and receipt upload purchase page
- **2026-11-07 07:36** · [`15ccb387294c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/15ccb387294c4ef018d6aedf7c7e32403065c629) — Add admin payment requests table, proof review and email retry
- **2026-11-07 07:36** · [`623d3bf01b90`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/623d3bf01b900121ce3d4a3bde037be2eb1dd9e9) — Test payment request validation, admin approval and manual email fallback
- **2026-11-07 07:42** · [`1621f5e6c4ed`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1621f5e6c4ed1de4ddfb80d52d8e70ba0caafda4) — Use confirmed five subscription prices and indefinite Lifetime plan
- **2026-11-07 07:52** · [`5e907d64d5c7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5e907d64d5c7f9d6ca05b1ec520203b43d0c7e14) — Gate public purchase submissions and ensure HTTPS activation link fallback
- **2026-11-07 07:53** · [`9b963a0fb6cf`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9b963a0fb6cf6180f8bda2e71d5e2e9c86932c28) — Update email-retry tests and cover disabled checkout and HTTPS origin checks
- **2026-11-07 07:54** · [`5ed6cf0f233e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5ed6cf0f233e756a079dee58846c9fe3e89f12bf) — Merge pull request #8 from TRomeoPrince/feature/customer-payment-proof-onboarding
  - Recorded notes (1 lines):

    > Add public purchase requests, proof review and verified client email onboarding

- **2026-11-07 08:31** · [`8072708a84f7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8072708a84f75082e5ca44741f62b8a29730c9c6) — Use one confirmation for client deletion without retyping username
- **2026-11-07 08:31** · [`24a04b8fb92f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/24a04b8fb92fb060e8f6e3eabafa89e6c0cc3cb4) — Merge pull request #9 from TRomeoPrince/fix/single-confirm-client-delete
  - Recorded notes (1 lines):

    > Remove redundant username prompt from Delete Client


## 2026-11-10 (UTC)

- **2026-11-10 18:10** · [`a172d4c8ac01`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a172d4c8ac015cf6c2a1d170bae97fe2d2d2d989) — Introduce free signup, referrals, and time-bound promo pricing services
- **2026-11-10 18:13** · [`11090f4b4bbd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/11090f4b4bbdf16add02c176a26ec5e0675b39ff) — Freeze promo checkout prices and enable verified VIP upgrades to existing accounts
- **2026-11-10 18:14** · [`752d3265c1cd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/752d3265c1cddcee3a481f12c70f68e993269d66) — Add signup, referral and promo routes, and enforce free market response limits
- **2026-11-10 18:16** · [`f2279271c2e9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f2279271c2e9d12f85eb331558f672d0f4714cee) — Create free-registration page and public signup entry points
- **2026-11-10 18:18** · [`9d596c0fa559`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9d596c0fa559ca541f3e87178ed9f3758e8e28c6) — Show free membership and referral dashboard; enable authenticated VIP checkout and promo codes
- **2026-11-10 18:20** · [`49a09073064f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/49a09073064f5e9243bc6741ac46e3d942b00946) — Add admin promotion manager, offer scheduling and VIP upgrade controls
- **2026-11-10 18:21** · [`1f9ad8398f9b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1f9ad8398f9bd3082905d874bb7e0e2133964feb) — Preserve expired managed-trial restrictions and verify manual subscription approvals
- **2026-11-10 18:27** · [`ab1400d6a0d2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ab1400d6a0d2c116fb0c6fe05ddf5c8d75ed2538) — Fix repeat VIP renewals, cleanup referrals on delete, and show limited Free UI
- **2026-11-10 18:30** · [`cb892039ce0c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cb892039ce0c5028dc707e7884747b9b90a7da66) — Test Free registration, referral attribution, promotional prices and evening release gate
- **2026-11-10 18:32** · [`091715c12b7e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/091715c12b7e917ad796954e518a82cd53571aa2) — Prove manual payment approval upgrades the same account without duplicate renewals
- **2026-11-10 18:33** · [`846a4866d436`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/846a4866d4368202886a6d0607f0972e1e8ddbc4) — Document Free tiers, payment safeguards, promo management and deployment cautions
- **2026-11-10 18:34** · [`79af4cccba6b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/79af4cccba6b2f94666fb0d0b5793d1ec5263e20) — Merge pull request #10 from TRomeoPrince/feature/free-vip-promotions-referrals
  - Recorded notes (1 lines):

    > Free evening EPL/Dutch rounds, self-signup, VIP upgrades, promotions and referrals


## 2026-11-11 (UTC)

- **2026-11-11 10:17** · [`97dafe50fe9e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/97dafe50fe9e67b4a68c582246b7919521f98ef3) — Add administrator-scheduled, nonrecurring five-round Free releases
- **2026-11-11 10:17** · [`9af2de98b648`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9af2de98b648976fc0aa28580d97183f5c67f729) — Replace automatic 10 PM access with admin-only scheduling endpoints and guarded public releases
- **2026-11-11 10:18** · [`5585f62a5cd0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5585f62a5cd05998c8710e058a6f97889bc3cdbd) — Remove fixed Free-round timing and league disclosures from public copy
- **2026-11-11 10:19** · [`e6479c1cac7a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e6479c1cac7a2cfeea1e2cfd6fe17c5ecab2517a) — Give admin full control of one-off Free matchday releases
- **2026-11-11 10:20** · [`c889fa80397e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c889fa80397e8b5a716a05aa0e656dd9152bb0b3) — Test nonrecurring Free releases, admin authorization and five-round restrictions
- **2026-11-11 10:22** · [`8434c0d246a9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8434c0d246a925af2ce153bb16c92fff2ca18a22) — Merge pull request #11 from TRomeoPrince/feature/admin-scheduled-free-releases
  - Recorded notes (1 lines):

    > Make free preview releases admin-controlled and remove public timing promises

- **2026-11-11 11:07** · [`dc266275f686`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dc266275f686e77bd0444a7d711a96352fe4fb57) — Lower client password minimum to eight; keep admin twelve
- **2026-11-11 11:09** · [`1b06446b2c08`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1b06446b2c08fc2984429650ed2d96dbfa08d29d) — Test eight-character customer and twelve-character administrator password policy
- **2026-11-11 11:09** · [`886359464f44`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/886359464f44508f4e43f7ccf079f4fa42bc6624) — Merge pull request #12 from TRomeoPrince/feature/customer-password-minimum-eight
  - Recorded notes (1 lines):

    > Allow 8+ character customer passwords; retain 12+ for administrators

- **2026-11-11 11:39** · [`f631df8f0601`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f631df8f0601cd33942000b14456c5229c94b4c1) — Open manual payment requests and accept reference-only or receipt-only evidence
- **2026-11-11 11:40** · [`3f7b21f7f916`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3f7b21f7f916c197b780b12025597d3c89a7e610) — Allow reference-only or receipt-only payment submissions in customer and admin UI
- **2026-11-11 11:41** · [`fbecab3c4fbb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fbecab3c4fbb1cd56d15fde3f97a214775842caa) — Test both payment-evidence alternatives and document open checkout safeguards
- **2026-11-11 11:42** · [`d3363404cf63`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d3363404cf63777adad6f207ad0c7a8cff54943e) — Use distinct receipt fixtures for separate verified renewal transactions
- **2026-11-11 11:44** · [`29bb599ff327`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/29bb599ff327b994108af6317f2c42e80025a375) — Merge pull request #13 from TRomeoPrince/feature/open-manual-payments-flexible-evidence
  - Recorded notes (1 lines):

    > Open manual purchase requests and accept flexible payment evidence

- **2026-11-11 11:52** · [`5d995c00ed4a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5d995c00ed4ad258b00c1f725351b1695665173a) — Repair subscription review and activation-URL checks for existing account upgrades
- **2026-11-11 11:53** · [`941ec38f4a66`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/941ec38f4a6601536bea5d2b22601870d652f650) — Test legacy review confirmation and no-URL existing VIP payment approvals
- **2026-11-11 11:54** · [`be7710eab4a2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/be7710eab4a25055469ddd97942d9974e5dd632c) — Merge pull request #14 from TRomeoPrince/feature/fix-admin-approval-paths
  - Recorded notes (1 lines):

    > Fix admin approval errors for subscription and VIP payment requests

- **2026-11-11 13:01** · [`8789c74fe358`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8789c74fe358fb8fe127c1e3edb621129c5d6990) — Protect Railway startup with volume preflight and closed-by-default public write access
- **2026-11-11 13:02** · [`45e68bfec4ec`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/45e68bfec4ec49e680008932bc4f0fc18e723fdf) — Merge pull request #15 from TRomeoPrince/feature/railway-safeguards
  - Recorded notes (1 lines):

    > Production bootstrap: require Railway volume and disable live writes until configured

- **2026-11-11 13:03** · [`1244d314db55`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1244d314db55f3d5e946cd8dc9ebff3e05121f77) — Merge pull request #1 from TRomeoPrince/feature/client-ready-site
  - Recorded notes (1 lines):

    > Client-ready website: landing, login, dashboard, secure prediction history


## 2026-11-12 (UTC)

- **2026-11-12 00:09** · [`0f94afef6cd3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0f94afef6cd3d970434602735c6caee51d44984f) — Implement auditable 20/15% verified-payment referral ledger and manual payout wallet
- **2026-11-12 00:10** · [`d2152c52c598`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d2152c52c598b13085d20de1a08c0fe47d13c7a3) — Credit referral commissions atomically on approved VIP purchases and secure wallet endpoints
- **2026-11-12 00:13** · [`d7568630ece3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d7568630ece3fa79ba2315c8388c387948472ff3) — Add member referral wallet and admin-reviewed payout interface; remove public build label
- **2026-11-12 00:14** · [`14abf76f812e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/14abf76f812ef8c279f4c8ec184660c200fd3f16) — Initialize referral tables before account-delete transaction and enable commission status
- **2026-11-12 00:17** · [`9e9d02b34677`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9e9d02b346779cc5187e68b5a9cde5310566a952) — Add tests for 30-day referral rate, paid renewals, wallet payouts and chargebacks
- **2026-11-12 00:18** · [`eb19253ba76e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/eb19253ba76ee7578afeba538385d29d2256fec0) — Document private commission policy and correct historical boundary test setup
- **2026-11-12 00:21** · [`0f4e99dddf72`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0f4e99dddf72430e682e226409fddeca2d4bbf52) — Make first VIP referral conversion and commission credit one atomic approval
- **2026-11-12 00:23** · [`fdcfe09e91da`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fdcfe09e91daae0c80e98d094a4249df94cd2ac9) — Merge pull request #16 from TRomeoPrince/feature/referral-commission-wallet
  - Recorded notes (1 lines):

    > Referral commission wallet: 20% first 30 days, 15% thereafter and manual withdrawals

- **2026-11-12 00:36** · [`b2930c87e723`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b2930c87e723a9704639229da39f6d4a93981f1c) — Set UGX 1000 withdrawal minimum and add audited VIP wallet-spend receipts
- **2026-11-12 00:36** · [`396d452ead70`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/396d452ead706d50576856292050da82d34b1d65) — Add atomic, idempotent wallet-funded VIP activation with reservation safeguards
- **2026-11-12 00:37** · [`ca285e2afc37`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ca285e2afc3700fffa1b0744e12993bdc444f388) — Expose authenticated wallet VIP purchase endpoint with same-origin protection
- **2026-11-12 00:38** · [`abf85f11e9c0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/abf85f11e9c0fdeae2d4312957fc652f88719f91) — Require explicit customer acceptance of the quoted wallet VIP price
- **2026-11-12 00:40** · [`683835cb87a6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/683835cb87a6f1ec224bd72e8a903562960038e0) — Offer secure wallet-funded VIP checkout beside external payment instructions
- **2026-11-12 00:41** · [`25aa41a975e3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/25aa41a975e3bb67f38102d539b798d61387c982) — Show UGX 1000 withdrawal threshold, VIP spending history and wallet checkout link
- **2026-11-12 00:42** · [`7808edd8c763`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7808edd8c763334dc8c11e9e043006fe93d5ba8c) — Test UGX 1000 withdrawal floor and idempotent wallet VIP purchases, prices and reservations
- **2026-11-12 00:43** · [`294fa613aaf5`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/294fa613aaf55556e52bd3c924f55d6ae72e9c00) — Document UGX 1000 withdrawal rule and full-balance VIP wallet redemption
- **2026-11-12 00:45** · [`e1fda97b95ba`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e1fda97b95ba1860ecba5e04972929a5b810ffc8) — Clarify wallet available balance can be used for VIP or withdrawal
- **2026-11-12 00:47** · [`fdab93cacb5b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/fdab93cacb5b583874625b1ce29fece9150ce935) — Merge pull request #17 from TRomeoPrince/feature/wallet-vip-checkout-minimum-1000
  - Recorded notes (1 lines):

    > UGX 1,000 referral withdrawals and instant VIP purchases with wallet earnings

- **2026-11-12 00:58** · [`91ae7420cb2c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/91ae7420cb2cf156e5692de7b27639e677d46e5a) — Simplify homepage login button to Sign in
- **2026-11-12 00:59** · [`9e1a942599e6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9e1a942599e6c0a16df681120efe8815257fb827) — Update landing page test for new Sign in label
- **2026-11-12 01:01** · [`ad466a2f4403`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ad466a2f44033bbc01c25f8ac309228e7c6100b5) — Merge pull request #18 from TRomeoPrince/fix/homepage-sign-in-label
  - Recorded notes (1 lines):

    > Simplify homepage sign-in button label

- **2026-11-12 06:26** · [`ff420ea72021`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ff420ea720216f12d6f87ab1bb723dca8488d2a4) — Add private database-backed member analytics and activity trend aggregation
- **2026-11-12 06:28** · [`6f57684014cf`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6f57684014cf8c01c2a604ebcc2e6becd0c88aed) — Track authenticated users and provide one-shot private admin account recovery
- **2026-11-12 06:29** · [`5f6a789a86fd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5f6a789a86fd6febe77ea8990bc81685a2499954) — Secure private admin analytics and member activity heartbeat endpoints with recovery hook
- **2026-11-12 06:30** · [`bf93277aa2d3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bf93277aa2d387d4fa9920a4ca475853c858ad87) — Add private admin analytics cards, signups/active trends and live refresh
- **2026-11-12 06:32** · [`f1399a137d4e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/f1399a137d4e4d8250348286201819331fb9421c) — Enable live authenticated presence heartbeat and open analytics by default for admin
- **2026-11-12 06:34** · [`893ad1132a30`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/893ad1132a30b3f7e78671bc1d40636bfe31aa51) — Test private live analytics, gross revenue separation, admin recovery and activity retention
- **2026-11-12 06:35** · [`81e51d138ff2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/81e51d138ff2abcbf51c76343d18b35b87cd8a18) — Record first authenticated activity when signup or activation creates a session
- **2026-11-12 06:37** · [`cb2cd0e95a1f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cb2cd0e95a1fed9c90e836dfcdf3aa436c7bec16) — Exclude admin sessions from daily active member chart
- **2026-11-12 06:38** · [`ffd05f68e7a3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ffd05f68e7a38b9b24ef7b57ae9c28316fff85ed) — Correct VIP fixture update and erase activity history when deleting a member
- **2026-11-12 06:40** · [`ae8bcba8a45f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ae8bcba8a45f83e1c14201a71ca0020cc6c7df50) — Merge pull request #19 from TRomeoPrince/feature/admin-analytics-login-recovery
  - Recorded notes (1 lines):

    > Private admin website analytics, member presence and one-time admin login recovery

- **2026-11-12 07:01** · [`40caf0f54a37`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/40caf0f54a376478d7db0b8458b8248388f23996) — Add exact Uganda responsible betting warning and 25+ notice to customer-facing footers
- **2026-11-12 07:02** · [`0bf70bce71c8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0bf70bce71c85d4146412beacc17ed7fa595ff4c) — Test statutory responsible betting notice on all customer-facing footers
- **2026-11-12 07:04** · [`d2261f2d2cd3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d2261f2d2cd3fe92b81f947b1af4f56a4957ea8c) — Merge pull request #20 from TRomeoPrince/feature/responsible-betting-footer-25plus
  - Recorded notes (1 lines):

    > Add Uganda's responsible betting warning and age 25+ notice to website footers

- **2026-11-12 07:19** · [`970d5204407c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/970d5204407c23f65047132362c942f0e0993ef9) — Support editable Free access start/end windows and explicitly selected prediction markets
- **2026-11-12 07:20** · [`28585d2cc7e4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/28585d2cc7e48291dc409f56dc7f2cd43391f48a) — Authorize admin Free release editing and strictly enforce selected free markets
- **2026-11-12 07:22** · [`d8804078f7fb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d8804078f7fb34855d9a59310496a1b3553c53f5) — Add Free release date range and market checkboxes with editable previous releases
- **2026-11-12 07:24** · [`6b94fb18b8fe`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6b94fb18b8fef02db3c5d7c285736423c622bb79) — Show only enabled free prediction markets to members during release
- **2026-11-12 07:25** · [`40584c9052eb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/40584c9052ebb371829251a64f0c280c18474dc2) — Polish accessible Free-market checkboxes and expired-release editing guidance
- **2026-11-12 07:26** · [`83f6a6e3c9f0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/83f6a6e3c9f0afd4ebdf3c2449a1cbbd28dcac6f) — Test free-window end times, market restrictions, expired release editing and safe legacy migration
- **2026-11-12 07:28** · [`0afc1ee398f9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0afc1ee398f985b924f4bc98e4f06813e5515556) — Merge pull request #21 from TRomeoPrince/feature/free-access-custom-window-markets
  - Recorded notes (1 lines):

    > Admin-controlled Free access ending times and selected BTTS/Overs/Unders markets

- **2026-11-12 07:55** · [`7fa1c646e937`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7fa1c646e9375874d457dfa03e36a93be40bc889) — Update Airtel Money VIP receiver account to Norah Nagawa
- **2026-11-12 07:55** · [`0dbf087e0fea`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0dbf087e0fea626f442cc0facbe68731d740264c) — Align VIP payment tests and instructions with current Airtel Money recipient
- **2026-11-12 07:56** · [`2b85f9a34f64`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2b85f9a34f64733f899444b6a327e911498977ed) — Align VIP payment tests and instructions with current Airtel Money recipient
- **2026-11-12 07:56** · [`648d37edf67d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/648d37edf67d379894a225f16b078555e1a48ede) — Align VIP payment tests and instructions with current Airtel Money recipient
- **2026-11-12 07:56** · [`2d76d6a532b0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2d76d6a532b05852ecbec2636df6b8802e7bebde) — Align VIP payment tests and instructions with current Airtel Money recipient
- **2026-11-12 08:01** · [`c6a6182053c2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c6a6182053c2d9275288f2c290fd200b3bb4f448) — Add auditable pattern partnership applications and manual Lifetime VIP rewards
- **2026-11-12 08:02** · [`1dc1ba0ba994`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1dc1ba0ba994c2d0f4ab45bea3558cbe8eb0a9a0) — Add public pattern partner submission and private reviewed Lifetime VIP reward API
- **2026-11-12 08:03** · [`e963d7ea0a3c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e963d7ea0a3c00accbb8bbb9f307b3287d36ff2f) — Add public Pattern Partners application page and Lifetime VIP reward conditions
- **2026-11-12 08:03** · [`faade7a0c4f7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/faade7a0c4f72c8103f1378b531133091b2f6ea4) — Invite Pattern Partners on homepage with verified Lifetime VIP incentive
- **2026-11-12 08:05** · [`edcd8e818d0f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/edcd8e818d0f20569f7fcd747f1f8ebb5b5e1f61) — Review and reward adopted Pattern Partner submissions in Admin Console
- **2026-11-12 08:06** · [`e7bb597bb13b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e7bb597bb13b7af0199a8e3f139e1e83d40120ad) — Test Pattern Partner applications, restricted admin approval and Lifetime VIP awards
- **2026-11-12 08:09** · [`a8116691b6a2`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a8116691b6a27c685a1d63a1c6a12a92f097fb07) — Merge pull request #22 from TRomeoPrince/fix/change-vip-mobile-money-recipient-norah
  - Recorded notes (1 lines):

    > Update Airtel Money VIP recipient and launch Pattern Partner submissions

- **2026-11-12 08:50** · [`17898eef4bc6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/17898eef4bc6cdcbb0176e006c26bbf3e50a7f2a) — Deploy Predictor Coins and capped contributor rewards
  - Recorded notes (37 lines):

    > * Replace Lifetime VIP contributor reward with verified rule attribution
    > 
    > * Require deployed strategy ID when activating verified pattern contributors
    > 
    > * Change admin pattern reward workflow to verified deployed-strategy ownership
    > 
    > * Replace Lifetime VIP partner offer with transparent capped coin proposal
    > 
    > * Add exact 100 PC per UGX wallet projection without changing ledger or payouts
    > 
    > * Show transparent Predictor Coin balances alongside unchanged UGX value
    > 
    > * Add capped subscription-period contributor reward ledger, settlement and reversals
    > 
    > * Integrate contributor ledger into existing UGX wallet summaries, payouts and audit history
    > 
    > * Timestamp actual selected picks for attribution; keep private rule metadata private
    > 
    > * Reserve at most 5% contributor pool atomically on verified VIP purchases
    > 
    > * Initialize attribution schema and retain all picks in capped allocation denominator
    > 
    > * Settle due contributor rewards on wallet access and reverse them with verified refunds
    > 
    > * Expose audited admin settlement/refund endpoints for capped contributor rewards
    > 
    > * Update partner tests to verify strategy attribution and no surprise Lifetime VIP grants
    > 
    > * Add admin controls for contributor reward period settlement, status and refunds
    > 
    > * Test capped coin rewards from actual picks, no duplicate settlement and full refunds
    > 
    > * Initialize prediction tables before synthetic contributor reward fixture
    > 
    > * Explain contributor earning window and exact 5% cap
    > 
    > * Document Predictor Coins, capped attribution, payout accounting and reversal policy


## 2026-11-13 (UTC)

- **2026-11-13 10:26** · [`effd102c4d2d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/effd102c4d2daa4f13abac58089717d087321a0c) — Add NEW_PATTERNS documentation and market-data research guide
- **2026-11-13 17:35** · [`dbef35f2b749`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dbef35f2b74940f6f996424269d1f8f85489414d) — Publish VIP Top Recommended Premium Picks for 13 November
- **2026-11-13 17:45** · [`2b68820e1138`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2b68820e113835c569898a1eef989b69642695cb) — Launch moderated Win Proof submissions and homepage carousel
  - Recorded notes (3 lines):

    > * Add moderated member Win Proof uploads and moving homepage gallery
    > 
    > * Fix admin session setup in Win Proof authorization test

- **2026-11-13 18:18** · [`e531d49d8820`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e531d49d8820a8428426f54ef65c1ad35c278e06) — Add referral funnel and credited referred-member list
- **2026-11-13 18:26** · [`e10d37bcf83c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e10d37bcf83c02baf7841b84d3485b3202b7eb9b) — Automatically check premium results one minute after matchday
  - Recorded notes (3 lines):

    > * Grade premium picks from settled betPawa rounds one minute after matchday
    > 
    > * Isolate premium access-control tests from live score network lookups

- **2026-11-13 20:10** · [`4ee15f81b28e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4ee15f81b28e9ad8acc358fb3f612e17c9ee1a64) — Add Admin Premium Picks publisher while preserving BRE SUN WIN
  - Recorded notes (7 lines):

    > * Add admin publisher for premium fixtures and change BRE SUN MD1 to BTTS or O2.5
    > 
    > * Fix admin input regex validation and extend English league team aliases
    > 
    > * Preserve original BRE SUN WIN pick and remove proposed late change
    > 
    > * Handle missing grade kind gracefully in admin validation tests

- **2026-11-13 20:46** · [`6752dd1f0a1e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6752dd1f0a1e9e8b0789244b44b3992218c3564b) — Research: classify English pair patterns by Wins, Overs, BTTS and verified overlap
  - Recorded notes (19 lines):

    > * research: add paired English fixture evidence with home/away score provenance
    > 
    > * research: add paired English fixture evidence with home/away score provenance
    > 
    > * research: document home and away win evidence separately for all four discussed pairings
    > 
    > * research: classify Over 2.5 fixture rules separately by home away direction
    > 
    > * research: independently document BTTS yes and no outcomes per fixture venue
    > 
    > * research: verify exact same-match win BTTS and over 2.5 overlaps without conflating markets
    > 
    > * research: index separately verified team pair patterns in existing market folders
    > 
    > * research: index separately verified team pair patterns in existing market folders
    > 
    > * research: index separately verified team pair patterns in existing market folders
    > 
    > * research: index separately verified team pair patterns in existing market folders


## 2026-11-14 (UTC)

- **2026-11-14 00:33** · [`6e9e8f65aacb`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6e9e8f65aacb310678864e9d5ae8002c9aff5291) — Win Proof: admin bulk import of privacy-reviewed community screenshots
  - Recorded notes (9 lines):

    > * feat: import admin-curated privacy-reviewed win proof ZIPs with neutral attribution
    > 
    > * feat: admin-only endpoint to import reviewed Win Proof ZIP
    > 
    > * fix: respect approved caption in Win Proof homepage gallery
    > 
    > * feat: admin ZIP importer for anonymized community Win Proofs
    > 
    > * test: admin-only bulk ZIP import, caption privacy and invalid archive rollback

- **2026-11-14 05:45** · [`56519486c86e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/56519486c86ebb5fd87b9e60e51dd3ccb5649dd1) — feat: cross-market paired-fixture picks in Wins, Overs, BTTS, and dashboard

## 2026-11-16 (UTC)

- **2026-11-16 02:43** · [`7f149365825e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7f149365825e6f865b708c4929c1c25e1fee35bf) — Enable flexible Free Access durations while preserving open signup
  - Recorded notes (7 lines):

    > * Enable flexible Free Access windows from minutes to 365 days
    > 
    > * Add flexible Free Access duration presets and custom-date guidance to admin
    > 
    > * Test seven-day and custom nine-day releases, market gating, and signup independence
    > 
    > * Fix wall-clock-dependent premium test that expired on Nov 15


## 2026-11-17 (UTC)

- **2026-11-17 01:58** · [`47b0e8a6b8d9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/47b0e8a6b8d9898022ab0e0114aea7b02a03fbe8) — BPV: add six synchronized, accessible website themes
  - Recorded notes (35 lines):

    > * feat: shared accessible theme selector and browser-persisted device-aware themes
    > 
    > * feat: add six coordinated BPV theme palettes and cross-page skin styles
    > 
    > * feat: serve shared theme assets on public versioned routes
    > 
    > * feat: enable shared appearance picker on index page
    > 
    > * feat: enable shared appearance picker on admin page
    > 
    > * feat: enable shared appearance picker on client page
    > 
    > * feat: enable shared appearance picker on login page
    > 
    > * feat: enable shared appearance picker on signup page
    > 
    > * feat: enable shared appearance picker on market page
    > 
    > * feat: enable shared appearance picker on picks page
    > 
    > * feat: enable shared appearance picker on purchase page
    > 
    > * feat: enable shared appearance picker on partners page
    > 
    > * feat: enable shared appearance picker on activate page
    > 
    > * feat: enable shared appearance picker on access-link page
    > 
    > * feat: enable shared appearance picker on password-setup page
    > 
    > * test: all BPV pages share accessible theme assets and preserve guest access
    > 
    > * refine theme accents and remove unused page selector
    > 
    > * Fix explicit light palette metadata and theme regression test

- **2026-11-17 02:09** · [`e8c2510cbeb4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/e8c2510cbeb4d761a53f035f6cf035964884b093) — BPV: add Stadium Neon football-night theme
  - Recorded notes (5 lines):

    > * feat: add Stadium Neon to saved theme choices and dark browser chrome
    > 
    > * style: create Stadium Neon football-night theme with emerald glass panels, pitch lights and gold VIP accents
    > 
    > * test: verify seventh Stadium Neon palette, dark mode and no fake statistics

- **2026-11-17 02:30** · [`add2cd69da7e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/add2cd69da7e906aee84b3e06798ab7286a664f2) — BPV: responsive Stadium Neon dashboard and theme-aware client panels
  - Recorded notes (11 lines):

    > * fix: theme all client panels and add responsive Stadium Neon dashboard grid
    > 
    > * feat: render screenshot-inspired Stadium dashboard with real picks, account stats, research and manual ROI calculator
    > 
    > * feat: serve client Stadium dashboard enhancement as public static asset
    > 
    > * feat: add live Stadium layout enhancement to client page
    > 
    > * feat: add live Stadium layout enhancement to picks page
    > 
    > * test: opt-in stadium layout, mobile design, themed cards, real APIs and safe ROI calculator

- **2026-11-17 02:45** · [`d1dfd1b9ddf3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d1dfd1b9ddf36f3da7c2b29cb3fe57aa548e06f8) — Fix BPV Stadium sidebar navigation and keep menu across markets
  - Recorded notes (11 lines):

    > * fix: make Stadium sidebar routes valid, persistent across markets and responsive to section links
    > 
    > * fix: give all-market research section a real navigation target
    > 
    > * fix: keep Stadium navigation available on all four market pages
    > 
    > * fix: persistent, clickable Stadium sidebar on all market routes and mobile
    > 
    > * fix: retain administrator access when Stadium replaces original client header
    > 
    > * test: verify every Stadium nav destination, persistent market layout, VIP fallback and admin link

- **2026-11-17 04:33** · [`7b4ce11d8574`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7b4ce11d8574cbe1b4c5ced49c7b6f6726f1e376) — BPV: unified functional pill navigation and clear Free market access
  - Recorded notes (21 lines):

    > * feat: replace Stadium sidebar with functional cross-theme BPV pill navigation
    > 
    > * style: replace sidebar with consistent pill navigation across all BPV themes and devices
    > 
    > * fix: show market page instead of silently redirecting Free members without email; retain API access gates
    > 
    > * ux: explain locked Free markets on page instead of making prediction buttons appear broken
    > 
    > * style: add theme-aware market access explanations without changing permission rules
    > 
    > * test: verify full functional pill navigation and market access messaging
    > 
    > * test: ensure authenticated pill links work while Free predictions remain gated
    > 
    > * test: market pages remain accessible while data stays subscription gated
    > 
    > * test: market pages remain accessible while data stays subscription gated
    > 
    > * ux: clearly distinguish graded picks from verified wagers
    > 
    > * fix: show VIP empty state so navigation is useful when no premium selections exist

- **2026-11-17 04:40** · [`8b7fa01e5a95`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8b7fa01e5a950333d6ad248f26851c3b9e84abf4) — BPV: move complete navigation back into persistent left sidebar
  - Recorded notes (7 lines):

    > * fix: restore vertical left sidebar containing every navigation link; add accessible mobile drawer
    > 
    > * style: restore sticky left sidebar for every theme with responsive hamburger drawer and Stadium Neon finish
    > 
    > * test: verify full vertical sidebar and responsive mobile drawer
    > 
    > * test: assert shared sidebar asset rather than retired horizontal pill navigation

- **2026-11-17 06:10** · [`a700a283af47`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a700a283af47355649874bca2e90c2a2c4e80136) — BPV: repair blank market grid and curate validated H2H featured picks
  - Recorded notes (15 lines):

    > * fix: place market main beside sidebar instead of below it in Stadium grid
    > 
    > * feat: conservative featured H2H selection with exact venues and independent validation
    > 
    > * feat: expose small-sample H2H featured shortlist without altering existing predictions or access gates
    > 
    > * fix: show only source-backed featured H2H picks in dashboard recommendations with sample sizes
    > 
    > * fix: source-backed featured recommendations on main client page; remove inconsistent BRE-SUN
    > 
    > * test: strong H2H shortlist by exact direction; BRE-SUN removed and CRY-TOT watch kept separate
    > 
    > * docs: record featured H2H venue counts, BRE-SUN removal and small-sample caution
    > 
    > * test: strict featured endpoint returns authorized picks and preserves Free Access rules

- **2026-11-17 09:21** · [`130ec3ea88dc`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/130ec3ea88dcae5ee5db04e8b0bde267c5c80391) — BPV: refine Stadium sidebar readability, icons and spacing
  - Recorded notes (5 lines):

    > * Use consistent 20px accessible vector icons throughout BPV sidebar
    > 
    > * Refine BPV sidebar proportions, readable labels and subtle Neon active states
    > 
    > * Test consistent outline SVG icons, readable sidebar styling and mobile navigation

- **2026-11-17 09:36** · [`422cda42cbe9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/422cda42cbe9b9065b538299b3c78b960c61be73) — BPV: restore translucent frosted glass Stadium Neon surfaces
  - Recorded notes (5 lines):

    > * style: replace opaque Stadium Neon panels with translucent blurred glass surfaces
    > 
    > * test: verify translucent Stadium glass cards and opt-in theme safety
    > 
    > * fix: override legacy opaque client/market panels with translucent Stadium glass

- **2026-11-17 10:50** · [`33bb95f1d40a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/33bb95f1d40a60fef13638308abb4aaa437175c5) — BPV: visible translucent Stadium glass and source-scheduled EAT round windows
  - Recorded notes (39 lines):

    > * feat: propagate authoritative betPawa round window in UTC
    > 
    > * feat: propagate authoritative betPawa round window in UTC
    > 
    > * feat: propagate authoritative betPawa round window in UTC
    > 
    > * feat: propagate authoritative betPawa round window in UTC
    > 
    > * db: persist source round window additively without touching history
    > 
    > * db: persist source round window additively without touching history
    > 
    > * feat: expose saved picks scheduled round window
    > 
    > * fix: import UTC timezone for source round timestamps
    > 
    > * feat: safely format actual betPawa round windows in EAT; distinguish model-only estimates
    > 
    > * feat: serve read-only round-window formatter to dashboard, markets and picks
    > 
    > * feat: load source-timed matchday formatting on client pages
    > 
    > * feat: load source-timed matchday formatting on client pages
    > 
    > * feat: load source-timed matchday formatting on client pages
    > 
    > * feat: show precise EAT round window or visibly labeled historical estimates on saved picks and research cards
    > 
    > * feat: show verified source round windows or clearly labeled estimates for saved selections
    > 
    > * feat: use betPawa round times in every market, clearly mark model estimates
    > 
    > * style: make Stadium cards visibly transparent over illuminated stadium backdrop with good contrast
    > 
    > * fix: force theme and JS asset revalidation so users see live styling updates
    > 
    > * test: source round times persisted, legacy estimates labeled, browser assets and Stadium glass
    > 
    > * feat: show actual EAT next-round schedule above central recommended markets


## 2026-11-20 (UTC)

- **2026-11-20 15:59** · [`287e537dda76`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/287e537dda767057e4dc51b2f1d1bb6c036320f6) — BPV: verify live season and separate current picks from H2H research history
  - Recorded notes (21 lines):

    > * feat: resolve actual live virtual season and round from source UTC schedule, never from saved history
    > 
    > * feat: authenticated season-status endpoint verifying real betPawa current and upcoming matchdays
    > 
    > * feat: preserve owner's exact reviewed TOT-CHE, TOT-CRY, CRY-TOT and AST-CRY H2H research watchlist
    > 
    > * feat: deliver user's historical H2H shortlist separately from verified upcoming model picks
    > 
    > * ui: separate current season status, current saved picks, and historical H2H research
    > 
    > * fix: show verified current-season picks only and preserve requested H2H catalog as clearly historical research
    > 
    > * fix: include round ID so upcoming recommendations can be checked against official active/next rounds
    > 
    > * fix: verify candidate against official active OR next round ID without falsely rejecting current betting round
    > 
    > * style: distinguish verified current-round picks from owner's archival H2H shortlist
    > 
    > * feat: refresh virtual season every minute, recheck selected picks only on round changes
    > 
    > * test: confirm official current season, block stale/future, preserve requested archival H2H watchlist


## 2026-11-21 (UTC)

- **2026-11-21 06:54** · [`099778f1ea9f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/099778f1ea9f09b081cf0b4d1c74a023b1b6cf76) — Release experimental Double Chance 12 / 1X research screen
  - Recorded notes (13 lines):

    > * Add conservative Double Chance quote screening research module
    > 
    > * Screen next-round Double Chance prices before market close
    > 
    > * Expose experimental Double Chance research to VIP dashboard and admin catalog
    > 
    > * Expose VIP access flag for DC research presentation
    > 
    > * Show clearly labelled odds-filtered 12 and 1X research on member dashboard
    > 
    > * Test Double Chance live quote selection and experimental-only access
    > 
    > * Suppress cached Double Chance candidates when trading closes

- **2026-11-21 07:37** · [`17495fbae4a7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/17495fbae4a716581957cfd1a4683b484c46929b) — BPV: replace Wins with 1X2 and integrate live 12/1X research picks
  - Recorded notes (33 lines):

    > * Adapt qualified Double Chance quotes into 1X2 market predictions without a profitability gate
    > 
    > * Add canonical 1X2 market and expose E011 12/1X candidates as saveable, gradable selections
    > 
    > * Grade 1X/X2/12 correctly and include all 1X2 options in legacy-safe market history
    > 
    > * Classify saved 1X2 and Double Chance picks together without migrating older records
    > 
    > * Rename market header and browser navigation to 1X2 with result and Double Chance legend
    > 
    > * Display 1X2/Double Chance options, experimental hit rates, and multiple signals per fixture
    > 
    > * Rename shared sidebar WINS to 1X2 with canonical market route
    > 
    > * Link dashboard Double Chance research and renamed 1X2 market without ROI screening
    > 
    > * Label historical saved full-time and Double Chance selections as 1X2 in My Picks Hub
    > 
    > * Add end-to-end 1X2, Double Chance grading and backward compatibility tests
    > 
    > * Keep old WINS links redirecting while preserving sign-in checks
    > 
    > * Update stadium sidebar route checks for 1X2
    > 
    > * Test canonical 1X2 navigation and backward-compatible WINS route
    > 
    > * Authenticate page session explicitly in 1X2 integration test
    > 
    > * Avoid dropping exact-band DC candidates after displayed probability rounding
    > 
    > * Give restricted-member test a realistic account key
    > 
    > * Provide complete mock prediction metadata in 1X2 integration test

- **2026-11-21 08:39** · [`ab8f171f9083`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/ab8f171f9083c89093a59c37170b25f12e79b01f) — Fix 1X2 sidebar highlight and preserve original navigation
  - Recorded notes (9 lines):

    > * Keep existing sidebar order and correctly highlight active 1X2
    > 
    > * Refresh sidebar asset without changing its layout
    > 
    > * Refresh sidebar asset without changing its layout
    > 
    > * Refresh sidebar asset without changing its layout
    > 
    > * Regression-check 1X2 active sidebar and cache-busted layout

- **2026-11-21 12:03** · [`3fc7af948173`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3fc7af948173ba24daef4aab03033945fc20fc65) — Enable admin-selected 1X2 in BPV Free Access
  - Recorded notes (1 lines):

    > Allow 1X2 market to be configured for free releases while preserving existing BTTS/Overs/Unders defaults and release records. Map internal wins to public 1x2; retain VIP-only research and unchanged navigation. Verified 178 passing tests.


## 2026-11-29 (UTC)

- **2026-11-29 06:12** · [`a7fcd6ff0766`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a7fcd6ff07666ef7b17d755a36f17142e5bca372) — Deploy admin Pattern Test and rotation research engine
  - Recorded notes (33 lines):

    > * Add lookahead-safe pattern inversion research engine
    > 
    > * Expose secured admin-only rotation research API and page
    > 
    > * Add admin Rotation Lab CSV upload and research dashboard
    > 
    > * Test trigger ties, next-round selection and lookahead isolation
    > 
    > * Link new research lab without modifying admin navigation tabs
    > 
    > * Apply existing same-origin safeguard to rotation lab research POST
    > 
    > * Allow rolling inversion selection to carry across seasons
    > 
    > * Read completed multi-league rounds from BPV's existing settled cache
    > 
    > * Expose secured research of BPV's collected settled rounds
    > 
    > * Add analysis button for settled rounds collected by BPV
    > 
    > * Add readable per-league inversion hunt with separate winner loser both and position tests
    > 
    > * Add admin-only one-tap Pattern Test hunt API
    > 
    > * Add Pattern Test admin tab with one-tap all/individual-league hunt and result cards
    > 
    > * Test Pattern Test summary, both-team semantics and league filtering
    > 
    > * On admin hunt request fetch a bounded set of missing finished rounds
    > 
    > * Refresh bounded completed source rounds before admin Pattern Test analysis
    > 
    > * Show source refresh coverage in Pattern Test results

- **2026-11-29 06:34** · [`b3987dfd7ffd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b3987dfd7ffd4ae6a5fd745e0afe7a244722bd46) — Add full season-aware admin Pattern Test and next-round research validation
  - Recorded notes (23 lines):

    > * Implement season-by-season source history research with progress and verified next-round watchlist
    > 
    > * Add secured start and progress APIs for season-by-season pattern research
    > 
    > * Show past-season hit rates, current streak and verified next-round selections with collection progress
    > 
    > * Test per-season rule selection and real next-round fixture targeting
    > 
    > * Prevent next-round selection from stale cached matchdays
    > 
    > * Show actual provider matchday and separately verified score coverage
    > 
    > * Count only fully covered historical seasons toward season-consistency figures
    > 
    > * Guard against incomplete past seasons and stale-source next-round selections
    > 
    > * Make historical coverage and excluded incomplete seasons explicit in admin cards
    > 
    > * Expose audited source and next-matchday results for each recent current-season pattern event
    > 
    > * Let admins inspect each current-season source matchday and its next-round hit or miss
    > 
    > * Require complete latest betPawa source fixture scores before issuing next-round research picks

- **2026-11-29 06:39** · [`3325cbd53e8c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3325cbd53e8cc191845770ed16b77133e67771a1) — Verify live Pattern Test and validate 3+ current matchdays
  - Recorded notes (9 lines):

    > * Run a one-time live season study on BPV production and persist audited result
    > 
    > * Use dynamic historical season counts and require 3+ distinct current matchdays before a watchlist
    > 
    > * Show 3/5/10/23 current-season matchday windows and 3-matchday evidence gate
    > 
    > * Trigger one-time source history study automatically after production startup
    > 
    > * Test variable historical season counts and three distinct current-season matchdays

- **2026-11-29 06:51** · [`15220d7a8578`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/15220d7a857814090f8898d6757a5b07d8650518) — Make BPV Pattern Test results compact
- **2026-11-29 07:03** · [`40efc5478420`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/40efc5478420def49702d1958dc753b3d0a9e161) — Display Pattern Test market alternatives and actual betPawa odds in league order
  - Recorded notes (13 lines):

    > * Extract exact upcoming betPawa total-goals and BTTS quotes without guessing odds
    > 
    > * Evaluate multiple markets per upcoming match with real bookmaker odds and separate historical rates
    > 
    > * Display alternative Over/Under and BTTS markets with actual odds and tested percentages
    > 
    > * Test betPawa quote extraction, suspended odds and multi-market next-round comparisons
    > 
    > * Match Pattern Test league ordering to betPawa competition display
    > 
    > * Match Pattern Test league ordering to betPawa competition display
    > 
    > * Prevent Pattern Test league order from drifting from betPawa

- **2026-11-29 07:10** · [`dee0bfa492d7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dee0bfa492d7623611db5b7f3d50feb43ef682a3) — Improve Pattern Test odds recognition and filter weak markets
  - Recorded notes (11 lines):

    > * Hide sub-50% historical and current markets; only show qualifying alternatives
    > 
    > * Recognize more real betPawa full-time goal market labels without guessing quotes
    > 
    > * Test strict sub-50% market filtering and expanded betPawa goal-market labels
    > 
    > * Require at least 60% in past or current history for a listed market
    > 
    > * Correct expected Over 3.5 outcome in five-goal test fixture
    > 
    > * Limit primary view to 3 strong markets and clearly label missing live prices

- **2026-11-29 13:05** · [`2772f838685e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2772f838685ee60c711084a8eefc3e126d217274) — Add manual Pattern Test batch publisher and live Over Under odds refresh
  - Recorded notes (21 lines):

    > * Add atomic admin-selected multi-pick publishing through existing Premium Picks database
    > 
    > * Include provider-verified next-round trading window and round identity in Pattern Test report
    > 
    > * Provide authenticated same-origin bulk Pattern Test to Premium Picks publishing API
    > 
    > * Add manual multi-select next-round markets and confirm-to-publish toolbar to Pattern Test
    > 
    > * Support real-time goal lines in bookmaker specifier fields and expose safe market-label diagnostics
    > 
    > * Allow on-demand fresh exact-round odds retrieval without rerunning season research
    > 
    > * Add admin-only fresh odds refresh API for current virtual matchday
    > 
    > * Add on-demand live bookmaker odds refresh and private market diagnostics
    > 
    > * Test admin-only bulk publish, exact market selection, atomic rollback and stale-round safeguards
    > 
    > * Cover full-time goal lines carried in actual price specifiers and safe market debugging
    > 
    > * Correct stale-window test to use expired same-day EAT source round

- **2026-11-29 14:22** · [`bfefa40516d1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bfefa40516d12bcd6aa30b544bcc8a13a6ea32a2) — docs: add comprehensive BPV project handover for Claude
- **2026-11-29 14:26** · [`35868c22c9ee`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/35868c22c9ee7a5031f04aa655d55a0d6b9b1ce4) — docs: expand Claude handover with BPV progress dashboard, phased roadmap and long-term vision
- **2026-11-29 15:29** · [`693c99e4a3f7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/693c99e4a3f79e8a6e9ba6636e50053d4d5b5607) — Support multi-league Pattern Test, multi-market Premium Picks and personal Combo tracking
  - Recorded notes (39 lines):

    > * Support validated multi-league Pattern Test selections with canonical display order
    > 
    > * Add mobile-friendly checkbox multi-select for Pattern Test leagues
    > 
    > * Test multi-league report filtering, deduplication and invalid selections
    > 
    > * docs: record combined-league Pattern Test behavior and acceptance checklist in Claude handover
    > 
    > * Add admin UI regression for independent multi-league selector
    > 
    > * Migrate premium entries transactionally to one row per fixture and market; allow multi-market batches
    > 
    > * Allow multiple checkbox markets per fixture and publish all selected choices in a batch
    > 
    > * Test different markets on one fixture, duplicate market denial and atomic publication
    > 
    > * Regression test transactional premium uniqueness upgrade preserving legacy IDs and audit fields
    > 
    > * docs: document multi-market same-fixture premium publishing and safe schema migration
    > 
    > * Persist checked Pattern Test market entries to existing per-account My Combo results ledger
    > 
    > * Allow official settled score retrieval for My Combo across all seven leagues
    > 
    > * Add verified Pattern Test to personal My Combo API and exact-round official result refresh
    > 
    > * Add My Combo action beside bulk Premium Picks publisher for selected markets
    > 
    > * Test per-account Pattern Test My Combo selections, duplicate handling, and official grading
    > 
    > * Keep existing duplicate-error contract after multi-market premium migration
    > 
    > * Automatically check official My Combo outcomes after known round close while picks hub is open
    > 
    > * docs: add current personal My Combo pattern selections and official outcome tracking to Claude handover
    > 
    > * Tag Pattern Test combo entries for targeted multi-league settlement without affecting legacy picks
    > 
    > * Preserve existing picks refresh behavior and additionally grade Pattern Test combos from exact settled rounds

- **2026-11-29 16:50** · [`d78f58819b22`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d78f58819b22a400320f8f8b37893d177bba03b2) — Fix stale Premium date and persist cross-league results on client dashboard
  - Recorded notes (31 lines):

    > * Persist verified league per Premium pick and preserve legacy records, newest first
    > 
    > * Retain source fixture position for robust cross-league Premium results matching
    > 
    > * Persist Premium settlement grades, match source league/position, and retain recent history
    > 
    > * Replace stale November 13 banner with actual Premium pick dates and leagues; show recent history
    > 
    > * Test cross-league Premium settlement and durable grades across restarts
    > 
    > * docs: record Premium Picks stale date and cross-league settlement root causes and fix
    > 
    > * Preserve snapshot iteration ordering and original EAT status contract
    > 
    > * Assert cross-league round requested alongside preserved historical picks
    > 
    > * Sort Premium pick rows newest-first in UI without changing snapshot API
    > 
    > * Expose league in manual Premium Picks publisher for accurate cross-league settlement
    > 
    > * Accept optional league in Premium Picks admin publish/edit API
    > 
    > * Update Premium tests for 30-day audited history and nullable stored FT score
    > 
    > * Invalidate stored Premium grade when admin edits fixture identity or selection
    > 
    > * Keep older Premium picks in optional history while showing today's picks by default
    > 
    > * Prioritize current settlement and stop unnecessary week-old source polling
    > 
    > * docs: describe Premium current/history split, manual league selection and durable outcomes

- **2026-11-29 17:27** · [`4b2d261f8b44`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4b2d261f8b447d7de79f019635c3b7b8d1eb6165) — Separate latest VIP matchday from Past Results with official FT tracking
  - Recorded notes (5 lines):

    > * Add dedicated Latest Picks and Past Results tabs; show only most recent round with settled FT results
    > 
    > * Test VIP tab structure and exact newest matchday selection
    > 
    > * docs: record VIP latest-round tab, separate Past Results and post-settlement visibility

- **2026-11-29 17:44** · [`4b874132630e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4b874132630e305afbecad23ad921b120d39dfd1) — Fix Pattern Test 50k archive failure and unify dashboard across themes
  - Recorded notes (13 lines):

    > * Keep public 50k fixture cap while supporting bounded server-owned historical batches
    > 
    > * Normalize bounded trusted settled archive beyond 50k; restrict to source seasons and chosen leagues
    > 
    > * Unify client dashboard sidebar, stats and recommendation layout across every theme; retain palette variations
    > 
    > * Document unified dashboard structure independent of selected color theme
    > 
    > * Cover 50k public analysis limit, trusted cache capacity and selected league filtering
    > 
    > * Protect unified BPV feature layout for every color theme
    > 
    > * docs: explain 50k historical cache failure and cross-theme workspace parity

- **2026-11-29 18:02** · [`757af424de27`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/757af424de276ffb5afdf722bff68a5ecdbe8827) — Add responsive button interactions, compact sidebar, and VIP pick leagues
  - Recorded notes (19 lines):

    > * Add persistent desktop sidebar minimize and expand controls across BPV themes
    > 
    > * Add theme-aware hover, press, refresh spinner and compact sidebar styling
    > 
    > * Provide shared accurate async refresh animation and immediate click feedback for every BPV theme
    > 
    > * Show league for every VIP pick in latest and past results; animate dashboard refreshes
    > 
    > * Animate genuine async refresh actions without changing business logic
    > 
    > * Animate genuine async refresh actions without changing business logic
    > 
    > * Animate genuine async refresh actions without changing business logic
    > 
    > * Test consistent UI feedback, collapsible sidebar, VIP league labeling, and refresh states
    > 
    > * docs: hand over interaction design, collapsible sidebar and per-pick league labeling
    > 
    > * Update navigation regression to verify accessible collapsible sidebar labels

- **2026-11-29 18:29** · [`5d19dc395663`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5d19dc3956639a0b6959528a98412919fefbfe6c) — Replace native confirms with BPV dialogs and publish Premium selections directly
  - Recorded notes (21 lines):

    > * Introduce accessible theme-aware dialog, input and notice UI for BPV confirmations
    > 
    > * Style responsive, theme-aware approval, warning, and input dialogs with accessible focus
    > 
    > * Remove Premium publish popup; upgrade all admin browser confirmations and inputs to theme-aware dialogs
    > 
    > * Use unified theme-aware dialogs in client and picks interactions
    > 
    > * Use unified theme-aware dialogs in client and picks interactions
    > 
    > * Use unified theme-aware dialogs in client and picks interactions
    > 
    > * Assert direct Premium publication and themed dialogs replace blocking browser prompts
    > 
    > * docs: record direct Premium publishing and themed confirmation dialog changes
    > 
    > * Use theme-aware confirmation before referral-wallet VIP purchase
    > 
    > * Detect native browser prompts in all key frontend pages, including VIP wallet checkout
    > 
    > * Add busy animation during direct premium publication and correct singular market label

- **2026-11-29 19:32** · [`8bcc706abba8`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8bcc706abba87c5cdc3811017d34b24ce78e7a50) — Bring sitewide interactive feedback, navigation cues, responsive controls and real action toasts to BPV
  - Recorded notes (17 lines):

    > * Introduce shared live toast, navigation progress, connectivity feedback, button ripples, field validation and back-to-top
    > 
    > * Style sitewide live UI toasts, progress, ripple feedback, forms, cards, tables and accessible motion preferences
    > 
    > * Surface immediate, accessible action feedback without replacing existing inline status messages
    > 
    > * Surface immediate, accessible action feedback without replacing existing inline status messages
    > 
    > * Surface immediate, accessible action feedback without replacing existing inline status messages
    > 
    > * Surface immediate, accessible action feedback without replacing existing inline status messages
    > 
    > * Show explicit live feedback for wallet VIP purchases and payment verification requests
    > 
    > * Add regressions for global interaction feedback, safe status toasts, reduced motion, and JavaScript syntax
    > 
    > * docs: describe all-page interaction improvements, user action feedback, accessibility, and acceptance checks

- **2026-11-29 20:04** · [`b9cb03ff1d00`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b9cb03ff1d0072ed5447ce50ee50d820fae1d4d6) — Improve sitewide upload feedback and update Claude handover (#63)
  - Recorded notes (7 lines):

    > * Add accessible attachment-selection feedback: frontend/bpv-themes.js
    > 
    > * Add accessible attachment-selection feedback: frontend/bpv-themes.css
    > 
    > * Add accessible attachment-selection feedback: tests/test_frontend_js.py
    > 
    > * docs: update Claude handover for BPV interactions and PR 63 deployment safeguards

- **2026-11-29 20:12** · [`35fecb5260a1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/35fecb5260a14010a3fbbac8228a69c6d05232f9) — Unify typography with Inter and Geist Mono (#64)
  - Recorded notes (5 lines):

    > * style: unify Inter and Geist Mono typography across BPV themes
    > 
    > * test: cover cross-theme BPV typography loading
    > 
    > * docs: add typography release details to Claude project handover

- **2026-11-29 20:16** · [`34594b1eb914`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/34594b1eb914f8552f1c40497417e7aca877c127) — Improve BPV homepage market tour and subscription presentation (#65)
  - Recorded notes (5 lines):

    > * feat: interactive public market tour, readable plan cards, honest gallery empty state
    > 
    > * test: preserve interactive homepage market tour and honest empty-state experience
    > 
    > * docs: handover homepage engagement upgrades and audit cautions

- **2026-11-29 20:28** · [`94c1da72aa06`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/94c1da72aa06ba0382d0b4d1faae2672ee4a21f9) — Improve account navigation and subscription shortcut (#66)
  - Recorded notes (21 lines):

    > * feat: move client sign-out inside accessible My Account menu
    > 
    > * feat: move subscription management near dashboard status and remove duplicate sign-out
    > 
    > * style: theme-aware responsive My Account menu and membership shortcut
    > 
    > * fix: account menu supports collapsed sidebar, mobile and deep links
    > 
    > * chore: refresh shared sidebar and theme assets for account menu
    > 
    > * chore: refresh shared sidebar and theme assets for account menu
    > 
    > * chore: refresh shared sidebar and theme assets for account menu
    > 
    > * test: account navigation, subscription shortcuts and guarded logout
    > 
    > * docs: hand over Fahad-inspired My Account and membership navigation updates
    > 
    > * test: recognize versioned shared theme stylesheet on client pages
    > 
    > * test: update shared client sidebar expectations for My Account menu

- **2026-11-29 20:43** · [`1117fc9a0a4a`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/1117fc9a0a4a1f03cf2b9007a62b4402d7b553e5) — Prioritize personal dashboard over analytics on mobile (#67)
  - Recorded notes (19 lines):

    > * fix: put membership first and personalize dashboard results heading
    > 
    > * fix: use user-facing My Workspace heading and refresh dashboard script
    > 
    > * test: dashboard identity and membership precede personal results
    > 
    > * test: track dashboard-specific cache version
    > 
    > * test: align account menu checks with dashboard cache version
    > 
    > * chore: cache-bust shared client layout for all market views
    > 
    > * chore: cache-bust shared client layout for all market views
    > 
    > * test: verify shared dashboard script asset is refreshed
    > 
    > * test: verify shared dashboard script asset is refreshed
    > 
    > * docs: explain mobile dashboard ordering bug and customer-facing label corrections

- **2026-11-29 21:28** · [`c5554eb74eea`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c5554eb74eea9d38932f6b3091ca8fbc6d09c706) — Float My Account menu above avatar with anchored pointer (#68)
  - Recorded notes (15 lines):

    > * feat: anchored account popover with avatar and responsive portal
    > 
    > * style: themed floating account card, pointer, avatar and motion
    > 
    > * chore: refresh account menu assets on client pages
    > 
    > * chore: refresh account menu assets on client pages
    > 
    > * chore: refresh account menu assets on client pages
    > 
    > * test: verify floating account anchoring and updated assets
    > 
    > * test: verify floating account anchoring and updated assets
    > 
    > * docs: document floating account menu architecture and QA


## 2026-11-30 (UTC)

- **2026-11-30 04:01** · [`8e50ecff77c4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8e50ecff77c4a94ab38ffd0acea5ea1ef9ee0613) — Add current-season Red Folder odds monitoring (#69)
  - Recorded notes (17 lines):

    > * feat: learn seasonal odds range from observed Pattern Test quotes
    > 
    > * feat: annotate current-season Pattern Test odds on hunt and refresh
    > 
    > * ui: show non-blocking Red Folder odds warnings in Pattern Test
    > 
    > * test: season-only odds learning, both directions and quote validation
    > 
    > * docs: record season odds monitoring decisions, Railway/Neon audit and safeguards
    > 
    > * refine: Red Folder detects exceptional upward odds changes over current-season history
    > 
    > * test: exceptional odds declines remain visible but are not Red Folder alerts
    > 
    > * ui: label Red Folder specifically as upward current-season odds anomaly
    > 
    > * docs: clarify full-season baseline and increase-only Red Folder policy

- **2026-11-30 04:28** · [`71aa66698a08`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/71aa66698a08d0de953badb7b95ee294929f4c0c) — Prepare shared matchday predictions and automatic screened VIP shortlist (#70)
  - Recorded notes (39 lines):

    > * feat: prepare shared matchday predictions asynchronously with bounded polling
    > 
    > * feat: authenticated checks read shared prepared market snapshot instead of fetching provider
    > 
    > * ui: retain Check interactions and display actual prepared snapshot timestamp
    > 
    > * ui: clarify automatically prepared VIP screened recommendations
    > 
    > * fix: preserve free-access exclusion of experimental Double Chance market
    > 
    > * fix: preserve current-round VIP Double Chance research in shared snapshot
    > 
    > * test: shared prepared snapshots, expiry and bounded persistence
    > 
    > * docs: handoff shared background predictions and automatic VIP shortlist architecture
    > 
    > * security: keep VIP experimental 1X2 selections outside shared public recommendations
    > 
    > * security: only VIP 1X2 Check receives separate experimental picks
    > 
    > * test: experimental 1X2 remains separate from normal preview and recommendation snapshot
    > 
    > * docs: document separation of private experimental picks in prepared cache
    > 
    > * ui: rank automatic VIP shortlist by screened validation win rate then sample size
    > 
    > * docs: specify highest screened VIP hit-rate ranking and automatic presentation
    > 
    > * test: validate private-strategy filtering from prepared market snapshot
    > 
    > * test: recommended API preserves separate private DC research from shared snapshot
    > 
    > * test: enforce Free Access when predictions come from shared cache
    > 
    > * test: saved VIP 1X2 picks come from separate prepared experimental selections
    > 
    > * test: top VIP picks remain validated and current under prepared snapshots
    > 
    > * docs: record integration-test migration to prepared snapshots

- **2026-11-30 04:49** · [`335eb341ef07`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/335eb341ef07380a97605fd6a7acfdd1cd546278) — Fix shared matchday rollover and qualify-only market fixtures (#71)
  - Recorded notes (9 lines):

    > * fix: schedule shared prediction collection around true matchday rollover
    > 
    > * fix: display only qualifying fixtures and clear stale market results on update errors
    > 
    > * test: next background fetch follows actual matchday boundary and bounded retry
    > 
    > * test: qualifying-only market fixtures and no stale results after failed Check
    > 
    > * docs: diagnose live 503 rollover gap and qualifying fixtures UX repair

- **2026-11-30 04:54** · [`7f43a46a4caf`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7f43a46a4caf90000e9589b89dc0683be4e49d31) — Add safe Windows BPV Local fallback and GitHub handover (#72)
  - Recorded notes (21 lines):

    > * feat(local): independent Windows BPV local host with Chrome app shortcut
    > 
    > * feat(local): safe Windows start stop and SQLite backup utilities
    > 
    > * feat(local): safe Windows start stop and SQLite backup utilities
    > 
    > * feat(local): safe Windows start stop and SQLite backup utilities
    > 
    > * feat(local): safe Windows start stop and SQLite backup utilities
    > 
    > * feat(local): safe Windows start stop and SQLite backup utilities
    > 
    > * chore(local): exclude local data accounts logs and virtualenv from Git
    > 
    > * fix(local): define app launcher before use and tolerate quoted process arguments
    > 
    > * docs(local): Windows fallback setup usage migration limitations and costs
    > 
    > * test(local): guard independent Windows app launchers, backups and security
    > 
    > * docs: handover Windows local contingency and Railway Hobby cost risk

- **2026-11-30 05:17** · [`2b5c1cb124a1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2b5c1cb124a1d6364add1ee150753c1bf74261c0) — Add forward-gated Pattern Test migration and clean VIP recommendations (#73)
  - Recorded notes (35 lines):

    > * ui: hide empty VIP H2H rail and remove unscheduled archived research filler
    > 
    > * style: ensure empty VIP research panels stay hidden in every theme
    > 
    > * docs: provide Git-free Windows local installation for PowerShell 5.1
    > 
    > * feat: record seasonal Pattern Test candidates and gate market replacement on forward verification
    > 
    > * feat: monitor all current-season candidate odds before promotion, surface Red Folder surges
    > 
    > * feat: run season-local prospective Pattern Test monitor inside single shared collector
    > 
    > * feat: auto-feature strongest prospectively screened adaptive picks alongside reviewed H2H
    > 
    > * feat: expose safe market regime state to users and full forward monitor only to admin
    > 
    > * ui: clearly distinguish legacy predictions from forward-observed Pattern Test shifts and Red Folder warnings
    > 
    > * ui: hide empty VIP shortlist and label prospectively screened Pattern Test selections
    > 
    > * test: forward-only promotion, repeat-round idempotency, season reset and fallback
    > 
    > * test: hide empty VIP sidebar and show only evidenced adaptive monitoring warnings
    > 
    > * feat: carry factual Red Folder odds and selection-surges warnings onto still-active legacy fixtures
    > 
    > * ui: show Red Folder warnings on both legacy and promoted adaptive selections
    > 
    > * docs: handover adaptive market forward validation, VIP H2H cleanup, Git-free installation and Railway trial risks
    > 
    > * test: no longer require archived H2H sidebar filler after approved UX removal
    > 
    > * style: keep theme CSS last to preserve intentional theme overrides
    > 
    > * fix: deduplicate exact fixture/market when validated regimes shift across market families

- **2026-11-30 05:33** · [`de96cc9b33e4`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/de96cc9b33e4f1180b37d6a560020292ffa715e4) — Repair local Python discovery and broken py launcher startup (#74)
  - Recorded notes (9 lines):

    > * fix(local): probe real installed Python, bypass stale 3.13t launcher, recover incomplete venv safely
    > 
    > * fix(local): pass selected Python version as an explicit PowerShell 5.1 native argument
    > 
    > * docs(local): recover PowerShell 5.1 from stale Python 3.13t path without Git or deleting data
    > 
    > * test: broken Windows py launcher fallback and non-destructive venv recovery
    > 
    > * docs: log confirmed Windows 3.13t missing-executable failure and safe Git-free recovery

- **2026-11-30 05:54** · [`edf50ea4812c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/edf50ea4812ce78519bee8b8924deec38de13e08) — Make Pattern Test sole Overs, Unders and BTTS source (#75)
  - Recorded notes (13 lines):

    > * fix: make Pattern Test exclusive source for current Overs, Unders and BTTS with unvalidated observation labels
    > 
    > * fix: never resurrect legacy markets if Pattern Test monitoring raises an exception
    > 
    > * ui: clearly label Pattern Test observations and stop ranking legacy signal confidence in Overs/Unders/BTTS
    > 
    > * test: Pattern Test observations replace all legacy goal and BTTS signals while 1X2 remains
    > 
    > * docs: record explicitly agreed Pattern Test exclusive market source and observation-only labeling
    > 
    > * test: assert updated explicit non-guarantee language for observation-only Pattern Test picks
    > 
    > * test: replace obsolete legacy-fallback assertion with explicit Pattern Test only statement

- **2026-11-30 06:27** · [`0fee1d86f137`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/0fee1d86f13798ba849305b0efb4e8790918b90f) — Align background Pattern Test picks with admin historical-season selections (#76)
  - Recorded notes (11 lines):

    > * fix: reuse admin Pattern Test historical-season selector from shared settled SQLite archive
    > 
    > * fix: publish same verified next-round selections as admin hunter while freezing each candidate for forward checks
    > 
    > * test: admin Pattern Test parity, observation labeling and verified fixture guard
    > 
    > * docs: diagnose admin/user Pattern Test mismatch and historical-season parity fix
    > 
    > * fix: summarize admin candidate tuples correctly and preserve validation status
    > 
    > * test: season reset permits empty candidate freeze table until a rule is chosen

- **2026-11-30 06:31** · [`a73fbb7e001d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a73fbb7e001dac1d82c0f9b0d5dd4c53fbc065ac) — Add privacy-safe background Pattern Test readiness diagnostics (#77)
  - Recorded notes (5 lines):

    > * ops: log non-sensitive Pattern Test candidate counts and exact report source per prepared matchday
    > 
    > * test: ensure source- and market-count logging survives collector refactors
    > 
    > * docs: note admin-equivalent candidate source diagnostics and production verification

- **2026-11-30 06:48** · [`899e6bd4efa0`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/899e6bd4efa0b49e87e4ed94c9fd0eef39100a43) — Polish live VIP and keep Pattern Test monitoring in the background (#78)
  - Recorded notes (11 lines):

    > * ui: hide internal pattern test status and ratios; show only fixtures and actionable market warnings
    > 
    > * ui: show automatically prepared current VIP market overview above separate historical published results
    > 
    > * ui: remove debug ratios, ranking badges and repetitive notes from customer match cards
    > 
    > * test: customer UI hides internal study statistics and shows current VIP market snapshot first
    > 
    > * nav: VIP sidebar opens current automatically updated market selections rather than old published results
    > 
    > * docs: quiet customer research and current-vs-published VIP separation

- **2026-11-30 07:02** · [`7a35f4fd1c28`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7a35f4fd1c28b2fb1f9e2d3bc102da5ea3d7c026) — Show current-season rates and verified recorded odds in BPV (#79)
  - Recorded notes (17 lines):

    > * feat: expose actual current-season hit rates and genuine next-round bookmaker quotes in market snapshots
    > 
    > * ui: show descriptive current-season hit rates and source-recorded prices, restore colored market labels
    > 
    > * ui: add current-season rates and actual recorded 2-decimal odds to live VIP market chips
    > 
    > * test: current-season rate, honest unavailable odds and exact next-round quote matching
    > 
    > * test: use Python 3.11-compatible nested context managers for quote matching
    > 
    > * test: current-season percent and two-decimal source odds render consistently across themes
    > 
    > * docs: record current-season statistics, verified quote visibility and theme-aware market styling
    > 
    > * fix: preserve theme stylesheet as final style layer per sitewide contract
    > 
    > * test: assert season and odds render across both card layouts without exact whitespace dependence

- **2026-11-30 07:27** · [`d14f9b66ea31`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d14f9b66ea318dbd5170140bc750fd897ccbcf49) — Add direct VIP Combo selections and per-market risk details (#80)
  - Recorded notes (15 lines):

    > * feat: atomic VIP current-round Combo selections with no historical row rewrites
    > 
    > * feat: verified VIP-only single-click current-round Combo endpoint and selected-state response
    > 
    > * ui: one-click VIP Combo and per-market expandable warning explanations for actual triggering markets
    > 
    > * test: VIP-only direct Combo saves, two-market selection, isolation, expiry, grade lock and origin checks
    > 
    > * test: direct VIP Combo controls and market-scoped risk details are always present
    > 
    > * docs: handover one-click VIP Combo and precise odds / selection-surge warnings
    > 
    > * fix: preserve existing recommendation responses for non-user test/admin contexts
    > 
    > * fix: keep custom themed error feedback and avoid native browser alerts

- **2026-11-30 08:26** · [`b294ba1fa9d1`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b294ba1fa9d1fd3b21618a34c8d733a51ac3c243) — Implement complete seasonal Red Folder warning lifecycle (#81)
  - Recorded notes (19 lines):

    > * feat: season-local high/moderate/deterioration/recovery/forward-verified shift monitor
    > 
    > * feat: feed per-market moderate, shift, recovery and independently verified alternatives into shared prepared selections
    > 
    > * fix: risk alerts remain stable on same matchday refresh, even if quotes temporarily disappear
    > 
    > * ui: per-market elegant moderate, shift, recovery and high-risk warning disclosures
    > 
    > * ui: polished user-facing High, Moderate, Possible Shift and Verified alert details on market pages
    > 
    > * test: high→moderate→decline→verified shift and recovery, idempotence and league/market isolation
    > 
    > * test: all customer warning states are scoped and styled without internal technical ratios
    > 
    > * feat: show verified-alternative status on its exact newly selected market without hiding incumbent
    > 
    > * docs: fully document seasonal Moderate Risk, deterioration, recovery and independently verified shift lifecycle
    > 
    > * test: use existing FRONTEND fixture root for new risk monitor source assertion

- **2026-11-30 10:55** · [`bca29e91c0aa`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/bca29e91c0aaf3324c46490f7549408629e30eb5) — Add verified responsive live matchday status bar across BPV (#82)
  - Recorded notes (25 lines):

    > * feat: reusable live matchday status bar with true EAT verification, connection states and progress
    > 
    > * feat: serve unified matchday status JS as a cache-revalidated static asset
    > 
    > * feat: share one live feed status component and round-transition updates across all dashboard routes
    > 
    > * feat: load shared live status display on all BPV member routes
    > 
    > * feat: load shared live status display on all BPV member routes
    > 
    > * feat: load shared live status display on all BPV member routes
    > 
    > * style: compact five-zone theme-aware status bar with container queries, tooltips and reduced motion
    > 
    > * fix: container-query CSS selectors match actual descendants when sidebar changes center column width
    > 
    > * perf: brief synchronized server season-status cache preserves actual verification timestamp across many users
    > 
    > * test: shared season status reuses genuine verified timestamps and never caches unavailable feed
    > 
    > * test: shared live status module, source freshness, responsive layout and every member route
    > 
    > * docs: unified live matchday bar architecture, source freshness, responsiveness and deployment checks
    > 
    > * test: source verification now belongs to shared reusable matchday bar rather than layout shell

- **2026-11-30 12:14** · [`6405758967a7`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/6405758967a796e69244305f9f1d429003c89058) — Clarify Win Proof owner provenance and safe curated imports (#83)
  - Recorded notes (9 lines):

    > * fix: honest source attribution for owner-curated betting screenshots
    > 
    > * ui: disclose owner-submitted provenance of curated proof imports
    > 
    > * ui: accurate gallery introduction distinguishes owner examples and community submissions
    > 
    > * docs: source integrity and owner attribution for genuine screenshot ZIP imports
    > 
    > * test: owner-curated proof captions remain accurately attributed

- **2026-11-30 12:39** · [`7205878462bd`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/7205878462bda1cfdb2e9a97c7ca11b89db3bb34) — Animate Win Proof with two screenshots and add count and contributor attribution (#84)
  - Recorded notes (19 lines):

    > * fix: seamless animated Win Proof gallery even with one or two approvals, real approved count and no initial empty flash
    > 
    > * feat: approved total and explicitly attributed WhatsApp contributor screenshot imports
    > 
    > * api: approved screenshot count and per-file confirmed WhatsApp attribution mapping
    > 
    > * admin: map each original screenshot filename to a confirmed WhatsApp contributor, never inferred from stake size
    > 
    > * test: public approved count and explicit per-image WhatsApp contributor attribution
    > 
    > * test: seamless two-image Win Proof marquee, responsive repeats and per-image reviewed attribution
    > 
    > * docs: fix Win Proof motion at two items, approved counts and explicit WhatsApp contributor mapping
    > 
    > * test: align legacy Win Proof expectations with honest new gallery and attribution behavior
    > 
    > * test: align legacy Win Proof expectations with honest new gallery and attribution behavior
    > 
    > * test: gallery visibility is now controlled by shared windowEl after real API response

- **2026-11-30 13:20** · [`5ae4e5f417ce`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/5ae4e5f417cebb32a5d048440f96d65a88c6ae46) — ui(win-proof): hide owner card labels, retain genuine contributor captions (#86)
- **2026-11-30 13:23** · [`9e5b0861081f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9e5b0861081f79d9b276efa73502df8a9d5952ef) — Animate four performance cards with theme-aware flowing and orbit borders (#87)
  - Recorded notes (5 lines):

    > * feat(ui): observe performance cards and pulse only real statistic changes
    > 
    > * feat(ui): themed flowing accent and orbit borders on performance cards
    > 
    > * test(ui): verify four animated stats honor themes and real data updates

- **2026-11-30 13:37** · [`4055ff5935ba`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/4055ff5935ba6841d3c59f5d972bee30bf5cb900) — docs: hand over Win Proof caption policy and animated dashboard statistics
- **2026-11-30 14:09** · [`86748e93379f`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/86748e93379f03271a4dd2dfbbae1e4e2d4c696b) — Publish BPV ownership verification challenge (#88)
  - Recorded notes (7 lines):

    > * security: publish scoped independent BPV ownership challenge for Claude verification
    > 
    > * security: serve public site-control proof at well-known URL without exposing credentials
    > 
    > * test: public ownership verification file and non-destructive scope notice
    > 
    > * docs: site-control challenge and safe scope for external security assessment

- **2026-11-30 14:32** · [`2c56af4490da`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2c56af4490da3597cf83bfcf1d16dae1e4c9cbd7) — Harden BPV HTTP headers, browser origins and PDF receipts (#89)
  - Recorded notes (9 lines):

    > * security: enforce anti-framing headers, staged CSP and centralized write origin protection
    > 
    > * security: refuse malformed and active-action PDFs while preserving private proof download
    > 
    > * fix: properly match PDF version decimal point
    > 
    > * test: CSP, browser-origin validation, safe HSTS and active-PDF receipt rejection
    > 
    > * docs: security audit, origin exposure, safe CSP rollout, upload protections and Railway change plan

- **2026-11-30 14:34** · [`8ff50b73da93`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8ff50b73da93d219e65850c7cd5770d267aac406) — docs: record verified security deployment and removal of extra public Railway domain \[skip ci\]
- **2026-11-30 14:53** · [`3506b519be86`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/3506b519be864a964a77424f1def53bd9c45908e) — Feature approved community Win Proof highlights below moving gallery (#90)
  - Recorded notes (11 lines):

    > * feat: select four newest approved community proofs, prioritize distinct contributors and exclude owner proofs
    > 
    > * api: include rotating latest approved community highlights alongside scrolling win proof gallery
    > 
    > * ui: prominent four-card genuine community highlights beneath moving gallery, theme-aware and auto-refreshing
    > 
    > * test: community features only approved non-owner submissions, recent approvals replace older and rejection removes
    > 
    > * test: responsive community-only homepage proof grid and automatic approved-item refresh
    > 
    > * docs: homepage community screenshot highlights, approved-only replacement and owner attribution policy

- **2026-11-30 16:36** · [`c47b5d90cd7c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c47b5d90cd7c8431f293ce1945a66534781dc830) — Fix admin odds warning layout and High Alert copy (#91)
  - Recorded notes (5 lines):

    > * fix: readable per-market High Alert disclosure outside admin selection grid/checkbox, with actual odds facts
    > 
    > * test: admin warning independently expandable, correct wording, evidence and no checkbox interference
    > 
    > * docs: record admin High Alert copy, grid-wrapping root cause and noninteractive checkbox fix

- **2026-11-30 17:26** · [`270b861c5a7c`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/270b861c5a7c2b0f685f44106097861416dea8df) — Scale Admin Win Proof moderation with paginated review queue (#92)
  - Recorded notes (17 lines):

    > * feat: bounded Win Proof admin queue with per-status counts and server-side pagination
    > 
    > * api: page Win Proof moderation results and supply queue counts without exposing private images
    > 
    > * ui: compact Win Proof moderation with default pending, counts, pagination and collapsible bulk import
    > 
    > * ui: render twelve compact Win Proof review rows per page, inspect-on-demand and approved archive navigation
    > 
    > * test: bounded 12-item queue, accurate status counts, legacy archive retention and invalid page rejection
    > 
    > * test: compact accessible queue, pending default, preview disclosure and archive pagination
    > 
    > * refactor: keep legacy 200-item internal helper unchanged while API uses bounded pages
    > 
    > * docs: record compact paginated Win Proof admin moderation workflow and preservation of proof history
    > 
    > * test: accept correct unauthenticated 401 for private admin Win Proof queue

- **2026-11-30 17:48** · [`b1ce45dfe2cf`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/b1ce45dfe2cf2630b2612f94408a05da7be07556) — Summarize VIP Past Results with compact performance statistics (#93)
  - Recorded notes (3 lines):

    > * ui: summarize past VIP results instead of displaying fixture history
    > 
    > * test: guard compact VIP Past Results and honest hit-rate denominator

- **2026-11-30 17:52** · [`cb0284dd4bf3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/cb0284dd4bf3cd37fd161610a390c4246454ac9b) — Remove completed temporary BPV ownership verification challenge (#94)
  - Recorded notes (5 lines):

    > * chore: retire completed one-time BPV ownership verification endpoint
    > 
    > * chore: remove no-longer-needed public site-control challenge
    > 
    > * test: completed BPV ownership challenge is no longer served

- **2026-11-30 18:18** · [`8ad553d02b3d`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8ad553d02b3dce7f5ddafca53e6be4b30a27fe30) — Remove illustrative homepage demo and align direct proof-image access (#95)
  - Recorded notes (9 lines):

    > * ui: remove obsolete illustrative homepage market workspace and its demo script
    > 
    > * security: prevent public direct links serving approved proofs of inactive accounts
    > 
    > * test: retired homepage demo and disabled-owner proof gating
    > 
    > * ui: rebalance homepage hero after removing mock preview column
    > 
    > * test: replace removed demo expectations with real homepage navigation checks

- **2026-11-30 18:48** · [`a03c2082a4ad`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/a03c2082a4ad67d64e4fe454f240d5963db8db4d) — Restore interactive homepage workspace and protect private API responses (#96)
  - Recorded notes (15 lines):

    > * ui: restore interactive market preview; remove only misleading illustrative badge
    > 
    > * ui: remove entire empty demo badge while retaining interactive gallery preview
    > 
    > * security: prevent caching of authenticated private API responses across browsers and proxies
    > 
    > * test: ensure real interactive homepage preview remains and misleading badge stays removed
    > 
    > * test: verify private API authentication, no-store headers and restored homepage demo
    > 
    > * test compat: retain established no-store private cache directive ordering
    > 
    > * test: align regression with restored interactive demo and secure cache headers
    > 
    > * test: align regression with restored interactive demo and secure cache headers

- **2026-11-30 19:04** · [`2b248d8b7d73`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2b248d8b7d7337f3dbab69c91e0a5014cb479df4) — Declutter client dashboard: ROI and Picks Hub inside dashboard, grouped navigation (#97)
  - Recorded notes (9 lines):

    > * ui: put ROI calculator and My Picks Hub on dashboard and collapse market navigation
    > 
    > * style: use freed right rail width for responsive dashboard and grouped navigation
    > 
    > * test: preserve market routes while validating grouped nav and dashboard-only ROI calculator
    > 
    > * test: compact dashboard keeps calculator, picks and all market routes
    > 
    > * test: verify 1X2 route from expandable Markets navigation

- **2026-11-30 20:04** · [`c2b98673afe3`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/c2b98673afe3b30aa6edb0e0e05e64832bc573ee) — Compact fixture markets, move 1X2 research out of dashboard, summarize Win Proof, expose PC wallet (#98)
  - Recorded notes (21 lines):

    > * ui: fixture-first VIP markets, retire dashboard DC research and summarize member win proofs
    > 
    > * ui: surface existing Predictor Coins Wallet in My Account with real available PC balance
    > 
    > * feat: count all member Win Proof statuses without capped thumbnail listing
    > 
    > * api: return exact owner-scoped Win Proof counts alongside existing records
    > 
    > * ui: use accurate server-side Win Proof submission totals
    > 
    > * test: fixture disclosure, owner proof totals and wallet account navigation
    > 
    > * ui: refresh shared dashboard assets after layout consolidation
    > 
    > * ui: refresh shared dashboard assets after layout consolidation
    > 
    > * ui: refresh shared dashboard assets after layout consolidation
    > 
    > * test: verify current cache-busted dashboard script version
    > 
    > * test: verify current cache-busted dashboard script version

- **2026-11-30 20:26** · [`8dd12caa139b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/8dd12caa139b25faf0b7b6b8b8b66f8850430aab) — Redesign BPV client and admin dashboards using existing live data and all theme palettes (#99)
  - Recorded notes (27 lines):

    > * feat: add theme-neutral client home dashboard with live account overview and shortcuts
    > 
    > * style: add theme-token-only responsive BPV dashboard cards and detail views
    > 
    > * feat: add admin operations home, live queue counts and shortcuts
    > 
    > * fix: reveal the containing dashboard detail section for nested hash routes
    > 
    > * ui: convert admin overview into compact operations dashboard and grouped navigation
    > 
    > * style: admin dashboard cards and review shortcuts inherit all existing theme colors
    > 
    > * ui: load redesigned BPV dashboard with fresh shared theme assets
    > 
    > * ui: load redesigned BPV dashboard with fresh shared theme assets
    > 
    > * ui: load redesigned BPV dashboard with fresh shared theme assets
    > 
    > * test: require current versioned dashboard and theme assets
    > 
    > * test: require current versioned dashboard and theme assets
    > 
    > * test: guard real-data dashboards, account separation and shared themes
    > 
    > * ui: add a genuine saved-combo widget and show only featured qualifying picks
    > 
    > * test: scope original animation layout assertion to its own stylesheet section

- **2026-11-30 20:39** · [`dd05e46f567e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/dd05e46f567e8afab6c26710f2fad9f62caaca91) — Actually serve BPV dashboards; compact home with current-day VIP count and sticky navigation (#100)
  - Recorded notes (21 lines):

    > * fix: actually serve client and admin dashboard scripts referenced by the pages
    > 
    > * ui: replace bloated dashboard with compact account summary and VIP current-day count card
    > 
    > * style: compact one-screen dashboard and keep client/admin navigation accessible while scrolling
    > 
    > * perf: keep VIP predictions in VIP only, defer detailed panels, and force fresh compact dashboard assets
    > 
    > * ui: load verified admin dashboard script and refreshed sticky-navigation styles
    > 
    > * test: expect refreshed compact client and dashboard assets instead of stale versions
    > 
    > * test: expect refreshed compact client and dashboard assets instead of stale versions
    > 
    > * test: assert VIP is count-only and account/security stay outside compact home
    > 
    > * test: catch missing dashboard script routes and enforce VIP count-only compact home
    > 
    > * ui: keep all client routes on the same refreshed sticky-navigation assets
    > 
    > * ui: keep all client routes on the same refreshed sticky-navigation assets

- **2026-11-30 20:49** · [`34fe0a88e1b9`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/34fe0a88e1b9fb7d3c2dea9a69c599d7ef789bc1) — Simplify market history to bet, final score and WON/LOST (#101)
  - Recorded notes (5 lines):

    > * ui: show compact bet, final goals and outcome in market history; remove timing paragraphs
    > 
    > * test: keep settled results limited to bet, goals and outcome across themes
    > 
    > * style: keep shared BPV theme stylesheet last so all existing themes remain authoritative

- **2026-11-30 21:04** · [`2d398a3e9498`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/2d398a3e94987f4b82d1fd105dc666ffe57b4e6e) — Apply lively Design 02 market banner and shared theme-aware headers across BPV (#102)
  - Recorded notes (35 lines):

    > * ui: apply Design 02 banner to VIP with verified dynamic matchday and EAT details
    > 
    > * style: animate accent details for all BPV headers and theme-preserving Design 02 VIP banner
    > 
    > * style: refresh shared theme-aware lively headings across BPV
    > 
    > * style: refresh shared theme-aware lively headings across BPV
    > 
    > * style: refresh shared theme-aware lively headings across BPV
    > 
    > * style: refresh shared theme-aware lively headings across BPV
    > 
    > * style: refresh shared theme-aware lively headings across BPV
    > 
    > * style: refresh shared theme-aware lively headings across BPV
    > 
    > * style: refresh shared theme-aware lively headings across BPV
    > 
    > * style: refresh shared theme-aware lively headings across BPV
    > 
    > * ui: refresh lively header styling without theme palette changes
    > 
    > * ui: refresh lively header styling without theme palette changes
    > 
    > * ui: refresh lively header styling without theme palette changes
    > 
    > * style: consistent theme-safe lively heading styling for account pages
    > 
    > * style: extend theme-aware accent headers to signup, access and account screens
    > 
    > * ui: give private Rotation Lab header the same accent using its existing colors
    > 
    > * test: expect redesigned VIP Market Watch title and live matchday badge
    > 
    > * test: enforce Design 02 verified VIP metadata, all-page theme styling and reduced motion

- **2026-11-30 21:22** · [`390b0be0e1d6`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/390b0be0e1d6978f22286281d41635594f4b53b7) — Fix admin mobile navigation and simplify VIP fixture market categories (#103)
  - Recorded notes (33 lines):

    > * fix(admin): single-row mobile navigation; close dropdown on scroll or selection
    > 
    > * style: replace oversized sticky admin tabs with compact accessible mobile sections
    > 
    > * fix: admin quick-action selection must not reopen closed mobile dropdown
    > 
    > * test: no persistent admin mobile menu overlay and accessible compact navigation
    > 
    > * ui(admin): move Client view to grouped navigation and Sign out to page footer
    > 
    > * style(admin): theme-safe Client view in menu and Sign out in bottom footer
    > 
    > * ui(admin): keep Client view visible beside Dashboard and admin section tabs
    > 
    > * style(admin): fit Dashboard, Client view and Sections in one small mobile row
    > 
    > * test: Client view stays visible beside Dashboard; Sign out only in footer
    > 
    > * fix(admin): expand mobile menu in document flow instead of overlaying work content
    > 
    > * test: mobile admin menu takes page space and never overlays forms
    > 
    > * test: verify theme stylesheet cache-busting without hardcoding stale admin version
    > 
    > * ui(vip): collapse fixture to BTTS/Overs/Unders; expand per-market options with current win rates
    > 
    > * test: verify fixture shows only categories, expands to exact bets and truthful current rates
    > 
    > * test: correctly match versioned theme asset URLs across pages
    > 
    > * ui(vip): show exact BTTS / OVERS / UNDERS category labels before expanding fixture
    > 
    > * ui(vip): keep fixture category badges in predictable BTTS → OVERS → UNDERS order

- **2026-11-30 21:34** · [`9cebb3b4542e`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9cebb3b4542e3a7dd394fb4daa40d3bfb99a066a) — Make VIP fixture rows show only BTTS, OVERS, UNDERS before opening bet details (#105)
  - Recorded notes (3 lines):

    > * ui: VIP compact BTTS/OVERS/UNDERS family chips with expandable team choices and current win rates
    > 
    > * test: fixture chips are market families and expanded bets retain real current-season win rates

- **2026-11-30 21:51** · [`de16b2b87384`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/de16b2b873847b47905fab6772064541e837c8ce) — Add branded link-preview image for WhatsApp and social shares (#106)
  - Recorded notes (9 lines):

    > * feat: generate cached BPV social preview JPEG for shared links
    > 
    > * feat: expose public cacheable social-preview JPEG with GET and HEAD
    > 
    > * seo: add WhatsApp, Facebook, Telegram and X preview metadata to landing page
    > 
    > * test: verify public JPEG preview and Open Graph metadata for WhatsApp
    > 
    > * test: use unambiguous JPEG magic byte assertion


## 2026-12-01 (UTC)

- **2026-12-01 01:10** · [`9d3c94678938`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/9d3c94678938fff2fd061f7e248fd2695f4e473b) — Auto-collapse admin navigation on pointer exit; improve WhatsApp preview crawler compatibility (#107)
  - Recorded notes (15 lines):

    > * fix: collapse admin desktop navigation when pointer leaves or clicks away
    > 
    > * fix: respond 200 to HEAD / for link-preview crawlers
    > 
    > * test: desktop navigation collapses on pointer leave without affecting mobile taps
    > 
    > * test: link-preview crawlers can HEAD public homepage then GET Open Graph tags
    > 
    > * compat: use baseline JPEG preview for conservative social crawler decoders
    > 
    > * seo: place Open Graph metadata before scripts and refresh baseline JPEG preview URL
    > 
    > * test: assert refreshed WhatsApp preview URL and HEAD compatibility
    > 
    > * test: recognize guarded outside-click handler for mobile and desktop

- **2026-12-01 01:20** · [`d5ca825e7c64`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/d5ca825e7c649308d0b89faa7f980469c94d1e4f) — Hide sticky admin mobile bar while scrolling down; reveal on upward scroll (#108)
  - Recorded notes (7 lines):

    > * feat(admin): auto-hide mobile navigation on downward scroll and restore upward
    > 
    > * style: mobile admin nav slides out on scroll down with reduced-motion support
    > 
    > * test: validate mobile nav hides on down-scroll and restores on up-scroll
    > 
    > * test: assert latest admin mobile-nav CSS asset version

- **2026-12-01 01:25** · [`da0b5903e522`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/da0b5903e522450fcce874d3c08dee282e8ab872) — Auto-collapse settings dropdowns after cursor exits across BPV (#109)
  - Recorded notes (5 lines):

    > * ui: auto-dismiss custom settings dropdowns and theme picker after cursor exits
    > 
    > * ui: close client account settings popover when pointer leaves trigger and floating menu
    > 
    > * test: auto-close settings popovers with cursor grace while preserving touch and disclosure accordions

- **2026-12-01 01:31** · [`18275bb22f5b`](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/18275bb22f5bb7e13940ba7758976a5604a39aee) — Bring complete BPV handover up to PR #109 and add new-ChatGPT takeover guide (#110)
  - Recorded notes (5 lines):

    > * docs: update full BPV history through PR 109 with production snapshot, unresolved issues, and ChatGPT takeover instructions
    > 
    > * docs: add fresh-ChatGPT onboarding prompt, source map and verification procedure
    > 
    > * docs: link new ChatGPT takeover guide and complete updated handover from README


---

**Coverage verification:** 278 unique `main` commits, including 101 commits with additional recorded message bodies. **Oldest SHA:** `89577209b0eb624d182d1a884345401913a9ac05`. **Latest snapshotted SHA:** `18275bb22f5bb7e13940ba7758976a5604a39aee`. A new documentation commit will appear after this inventory's cutoff; use GitHub's latest commits page to compare and regenerate this snapshot when more work is merged. Full file-level diffs remain at the linked SHA URLs; commit titles and bodies do not by themselves capture all code lines changed.
