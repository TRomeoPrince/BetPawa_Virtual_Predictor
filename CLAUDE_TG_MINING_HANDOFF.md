# Claude project handover — TG Mining Bot

**Prepared:** 2026-11-29  
**Project:** TG Mining Bot (Python / Telegram / simulated time-based rewards)  
**Original GitHub URL:** https://github.com/TRomeoPrince/TG-MINING_BOT1.git  
**Original local Windows folder:** C:\Users\USER\Desktop\Bots\TG mining  
**Known latest mining-source commit:** dcffb9592769423e439085fd9234184460b09a21 (2026-10-07)  
**Handover branch:** handoff/tg-mining-claude-20261129  
**State:** Development MVP, not a verified production deployment.

> **Critical repository warning.** As checked on 2026-11-29, the original TG-MINING_BOT1 GitHub URL redirects to the repository now called TRomeoPrince/BetPawa_Virtual_Predictor (same GitHub repository ID 1399379433). Its current main branch is the **BetPawa Virtual Predictor**, not the mining bot. Do NOT merge this mining branch into its current main, and do NOT run git pull origin main in the user's mining folder until the remote is separated or corrected. This handover branch starts from the known mining commit and leaves BetPawa main untouched. The user may want a new standalone TG-MINING_BOT1 repository before future development.

## 1. Instructions to Claude

You are inheriting a real, partially implemented Telegram mining-style rewards bot from ChatGPT. Respect the user’s exact directory, existing Python code, local environment and data. This is not an actual proof-of-work miner. Build incrementally and distinguish **implemented** features from **ideas**. The user prefers real execution and files, not just generic examples. Preserve existing account data, referral relationships, ledger entries, credentials and mining sessions. Do not guess the user's BotFather token or ask them to paste it in chat.

**First work item:** verify the real Git remote, branch and working tree on the user's Windows machine, and rescue/rehome the mining repo if the original remote still redirects to BetPawa. No forced pushes, overwrites, destructive git resets, credential commits or merging into the BetPawa project's main.

**Second work item:** reproduce the existing Telegram command/inline-button MVP, fix defects, add meaningful tests, and confirm it works using the user's private .env without exposing credentials.

**Product milestone after stability:** deliver a real Telegram Mini App with a graphical, responsive mining dashboard (not merely another text message menu).

## 2. Product concept, user decisions and intent

The user showed a Telegram channel advertising a bot called Mining GRAM: referral tasks, time-limited rewards, an in-app launch button and BEP20 withdrawal claims. That screenshot inspired this project; it was **not** an authorized instruction to copy branding, promise returns, create false stablecoin claims, or implement a payout scheme.

The user explicitly chose to build their **own Telegram mining bot**, rather than merely investigate others. We agreed:

- The "mining" is **time-based accumulation of internal points** calculated by the backend; no phone CPU/GPU proof-of-work.
- Users start sessions, can close Telegram, return later, claim the completed reward and start again.
- A bot handles /start, commands, deep links, referral tracking and messaging.
- A Telegram Mini App is the desired eventual visual experience.
- Initial currency name is **MIN**, which is an internal point with **no guaranteed cash value**.
- Initial development economics: an 8-hour session, 100 MIN/hour, a full-session reward of 800 MIN and a one-time 500 MIN referral reward after the invitee claims their first session.
- The user asked that settings eventually be editable by administrators without editing the source or .env.
- No funded withdrawal mechanism, crypto token contract, bank integration or real-money promise is currently implemented or approved.

Possible future features discussed: daily check-in, tasks, referrals, mining boosts, levels, streaks, leaderboard, wallet, moderation, admin controls, anti-abuse controls, analytics, campaigns, broadcasts and real payouts **only if funded/legitimate and explicitly designed**.

## 3. Development timeline and observed outcomes

- **2026-10-01:** Project started on the originally named GitHub repo TRomeoPrince/TG-MINING_BOT1. Python bot, SQLite persistence, mining sessions, referrals, .env.example and README were added.
- **2026-10-01:** User specified exact folder C:\Users\USER\Desktop\Bots\TG mining. Commands to clone repo, create venv and install requirements were provided.
- **2026-10-01 onward:** User copied .env.example to .env and ran python -m app.bot. First traceback: aiogram TokenValidationError: Token is invalid. Guidance was to replace placeholder with private BotFather token.
- **2026-10-03:** The bot got past the token-format error, but long polling reported TelegramNetworkError / unable to connect to api.telegram.org:443. User's subsequent CMD screenshot showed successful ping (0% packet loss), DNS resolution and curl HTTPS response (302 Found). This establishes reachability **at test time**, not a sustained working polling session, and does not independently confirm the token is authenticated.
- **2026-10-07:** User said the bot was not interactive enough. A new message-editing inline-button dashboard, task/wallet placeholder views, and leaderboard were committed. Latest confirmed mining code commit **dcffb9592769423e439085fd9234184460b09a21**.
- **2026-10-07:** User ran git pull successfully: fast-forward to dcffb959. The next screenshot showed ModuleNotFoundError: No module named 'aiogram' because Command Prompt had been reopened without activating venv. Guidance was to run venv\Scripts\activate && python -m app.bot in **Command Prompt**. The user later confirmed the intended single-line startup syntax. No later runtime-success screenshot is on record.
- **2026-11-29:** Handover investigation found the original GitHub path redirects to the **BetPawa_Virtual_Predictor** repo, whose present main has unrelated code. Git history still contains all mining source at the frozen commit. There is an older branch feat/mining-mvp at commit 89577209b0eb624d182d1a884345401913a9ac05, 11 commits behind the last mining snapshot. The active BetPawa main has hundreds of later unrelated commits. A safe handover branch was created from the last mining commit; BetPawa main was not modified.

## 4. Architecture — implemented vs envisioned

### Implemented: Python polling Telegram bot

~~~text
Telegram user
    |
    | /start, /mine, /claim, /balance, /referral, /leaderboard
    | inline callback buttons
    v
aiogram 3 Dispatcher (app/bot.py)
    |
    | asynchronous function calls
    v
Database wrapper (app/db.py / aiosqlite)
    |
    v
Local SQLite file (default mining_bot.db)
    |- users: identity, referrer, balance, mining timestamps
    |- ledger: completed mining claims and referral awards
~~~

The bot runs with **long polling** using dp.start_polling(bot). No Flask, FastAPI, server routes, web frontend, webhooks, Redis, Celery, blockchain or cloud hosting exists in the frozen source.

The user sees a Telegram message dashboard with an inline keyboard. Button presses trigger CallbackQuery handlers and usually **edit the existing message** through render(), reducing chat clutter. Time shown in messages refreshes only when the user requests it. There is **no continuously ticking visual counter** and **no Mini App frontend yet**.

### Envisioned next architecture

~~~text
Telegram bot / deep links / notifications
              |
              +---- Telegram Mini App (HTTPS browser UI inside Telegram)
                              |
                     authenticated API
                              |
                      application backend
                              |
                   PostgreSQL production DB
                              |
                      ledger / controls
~~~

Suggested design (not implemented): FastAPI or comparable API backend, Telegram WebApp.initData server-side validation, SQL transactions, session snapshots, admin RBAC and a separate mobile-first frontend; PostgreSQL in production. Do not introduce external infrastructure without evaluating costs, deployments and data migration.

## 5. Source tree and responsibilities

The following paths were directly recovered from the original mining commit:

~~~text
TG mining/
├── .env.example            Placeholder environment values (safe to commit)
├── .gitignore              Ignores .env, DB, venv and bytecode
├── README.md               MVP run instructions and roadmap
├── requirements.txt        Pinned dependencies
└── app/
    ├── __init__.py         Empty package marker
    ├── bot.py              Bot interface, commands and callback handlers
    ├── config.py           dotenv loader and settings dataclass
    └── db.py               SQLite schema and mining/referral operations
~~~

**Local-only expected files:** .env (contains private token), venv/ (packages) and mining_bot.db (user balances/sessions if activity occurred). These local files were **not directly inspected** in this handover and must never be assumed empty.

**app/bot.py — key functions:**
- dashboard_keyboard(): main button layout (Mine, Balance, Friends, Tasks, Leaderboard, Wallet, Help).
- home_keyboard(): Home button.
- mining_keyboard(state): contextual Start Mining, Refresh or Claim plus Home.
- format_seconds(): HH:MM:SS formatting.
- ensure_user(): creates/updates Telegram user record.
- render(): edit original Telegram message where possible, otherwise send a new one; suppresses 'message is not modified' error.
- dashboard_text(), show_home(): summary of balance/rate/session/referrals/mining status.
- show_mining(): idle / active / complete view; calculates estimated accrued amount from time; does **not** itself initiate a session.
- start_mining(): creates a session after explicit button press.
- show_balance(), show_referral(), show_leaderboard(): account, invite, top balance views.
- show_tasks(), show_wallet(): **informational placeholders only**.
- show_help(): explains point-accrual nature.
- do_claim(): delegates atomic claim, displays result and tries to notify referrer.
- /start handler: parses ref_<numeric Telegram ID> deep-link payload; assigns referrer only when creating a new user.
- /menu, /mine, /claim, /balance, /referral, /leaderboard, /help commands.
- callback data: home, mine, mine_start, balance, referral, tasks, leaderboard, wallet, help, claim.
- main(): initializes DB, constructs Bot, installs BotCommand menu and begins polling.

**app/db.py — key functions:**
- Database.init(): creates schema if missing.
- ensure_user(): creates a new user; referrer must already exist, cannot equal invitee; existing users keep initial referrer.
- get_user(): returns a UserState dataclass.
- start_mining(): writes start and end timestamps.
- claim_mining(): BEGIN IMMEDIATE transaction, checks if session exists/is finished, adds reward and ledger entry, resets session, optionally credits referrer one time, commits.
- referral_count() and qualified_referral_count(): invite counts.
- top_users(10): ranks stored balances.

**app/config.py:** Settings dataclass and get_settings() using python-dotenv and environment variables. Validation of numeric settings is minimal.

## 6. Configuration and economics

~~~dotenv
BOT_TOKEN=replace_with_botfather_token
DB_PATH=mining_bot.db
MINING_SESSION_HOURS=8
MINING_RATE_PER_HOUR=100
REFERRAL_REWARD=500
~~~

The above is the **committed template only**. The real token lives in the user's local .env and must never be copied to GitHub, logs, handover documents or chat.

**Dependencies (original pinned versions):**
- aiogram==3.22.0
- python-dotenv==1.1.1
- aiosqlite==0.21.0

The user's traceback shows local Windows Python 3.13 and an activated venv in successful earlier setup. The bot starts with python -m app.bot.

### Exact reward logic in the recovered code

1. On session start, now = int(time.time()), ends_at = now + MINING_SESSION_HOURS * 3600; both timestamps are stored.
2. If the session is running, the interface estimates accrued = elapsed_seconds / 3600 * current MINING_RATE_PER_HOUR; this number is **unclaimed**.
3. When the end timestamp has passed, claim_mining computes mined = round(((ends_at - started_at) / 3600) * current rate, 8). Defaults make it 800 MIN for a full 8-hour session.
4. In one DB transaction, the user's balance grows by the mined amount, timestamps are cleared, and a mining_claim ledger entry is added.
5. If this is the invitee's first completed claim and they have a valid referrer, the referrer's balance grows by the current REFERRAL_REWARD (default 500); one referral_reward ledger entry is created; the invitee's referral_rewarded flag becomes 1.
6. After committing, the bot attempts to send the inviter an update. That notification is best effort; notification failure does not undo the reward.
7. Users must manually start the next mining session; inactive time after session completion yields no extra accrual.

**Do not reinterpret MIN as USDT or a marketable asset.** No on-chain transfers exist.

### Referral deep links

A user's Telegram ID is embedded in a deep link resembling:

~~~text
https://t.me/<bot_username>?start=ref_<inviter_telegram_id>
~~~

The inviter must already be in users table; no self-referrals. A successful first claim is the only qualification rule in existing code; there are no two-task or three-day checks, no IP/device abuse controls and no multi-level commission scheme.

## 7. Database model and preservation

### users table (created if absent)

| Column | SQLite type | Meaning |
|---|---|---|
| telegram_id | INTEGER PRIMARY KEY | Stable Telegram identity |
| username | TEXT nullable | Current username |
| first_name | TEXT nullable | Current name |
| balance | REAL NOT NULL DEFAULT 0 | Accumulated MIN points |
| referrer_id | INTEGER nullable | Referrer's Telegram ID |
| mining_started_at | INTEGER nullable | Unix seconds |
| mining_ends_at | INTEGER nullable | Unix seconds |
| referral_rewarded | INTEGER NOT NULL DEFAULT 0 | Whether first-claim inviter reward already sent |
| created_at | INTEGER NOT NULL | Unix seconds |

### ledger table

| Column | SQLite type | Meaning |
|---|---|---|
| id | INTEGER PRIMARY KEY AUTOINCREMENT | Ledger row key |
| telegram_id | INTEGER NOT NULL | Beneficiary user |
| amount | REAL NOT NULL | Point amount credited |
| entry_type | TEXT NOT NULL | mining_claim or referral_reward |
| note | TEXT nullable | Human-readable reason |
| created_at | INTEGER NOT NULL | Unix seconds |

The bot connects with aiosqlite. Foreign-key declarations are in the schema, but no explicit PRAGMA foreign_keys = ON is present. There is no schema migration framework, backup manager, debit ledger, withdrawals table, admin table or anti-abuse table. Production financial value should use integer minor units or Decimal, **not floating point REAL**.

**Data safety:** Never delete or recreate mining_bot.db just to fix an import error. Before refactoring or migrating, shut down bot, take a verified copy of the SQLite file, test the backup, and ensure there is no concurrent writer. Do not store tokens in the repo.

## 8. Dashboard and user journeys

**Home page:** the bot displays greeting, stored balance, current mining rate, session duration, referral count and a human-readable status. Button layout:

~~~text
[⛏ Mine]             [💰 Balance]
[👥 Friends]         [🎯 Tasks]
[🏆 Leaderboard]     [👛 Wallet]
[❓ Help]
~~~

**Mine idle:** rate, duration, expected reward, Start Mining button and Home.  
**Mine active:** current accrual estimate, remaining time, Refresh and Home.  
**Mine complete:** waiting reward, Claim and Home.  
**After claim:** newly credited amount, total balance, option to start another session.  
**Friends:** unique invite URL, total and qualified referrals, one-tap share link.  
**Leaderboard:** top ten users by stored balance, with medal labels for first three.  
**Tasks:** informational list of proposed tasks; no actual task/reward verification.  
**Wallet:** stored internal points, withdrawals unavailable.  
**Help:** explains simulated mining and how to claim.

The interactive navigation is real **inline-keyboard navigation**, not a Mini App. The user's complaint "not interactive" led to the October 7 upgrade. The next requested improvement is a genuinely graphical app, not just new emoji/text layouts.

## 9. Technical review: issues Claude should address

The items below are **review findings from code inspection**, not claims that they have been exploited or fixed.

1. **Repository identity / remote safety (critical).** Original repo path redirects to BetPawa; current main is the wrong app for this project. Recover to a standalone mining repository before normal main-branch development.
2. **No tests or CI in mining snapshot.** Implement unit, integration and callback tests; run offline fixtures before deploying.
3. **Token security.** Never publish BOT_TOKEN; protect .env, backups, screenshots and logs. A structurally valid token string does not prove BotFather authentication; validate with getMe when network is reachable.
4. **Mining configuration changes mid-session.** Reward calculation uses the **current rate at claim time**, not a rate captured at session start. The visible accrued estimate also uses the current duration/rate. Snapshot per-session rate and rules to protect promised payouts.
5. **Race condition starting sessions.** start_mining() reads state in one connection and writes in another without a conditional write/transaction; concurrent starts might overwrite timestamps. Make start atomic.
6. **HTML injection / formatting.** Bot inserts first_name and leaderboard names into HTML parse-mode messages without escaping. Escape untrusted text via html.escape or use safe entity formatting.
7. **Referral display bug.** /start may say "Referral recorded" whenever input has a numeric referrer even if database rejected a nonexistent referrer. Display only after confirmed attachment.
8. **Referral abuse.** Existing referral qualification is just first claim; there is no task verification, rate limiting, bot detection or suspicious-account review.
9. **Float accounting.** REAL balances can accumulate rounding errors; use integer units or fixed precision when building a true rewards economy.
10. **Concurrent claims.** claim_mining() uses BEGIN IMMEDIATE and is directionally safe against double claims in SQLite, but deserves race, retry, idempotency and failure-injection tests.
11. **Leaderboard privacy/performance.** Exposes all top usernames/names publicly; add opt-in or pseudonyms if needed, indices and pagination for growth.
12. **Status output:** waiting reward is estimated from current settings rather than persisted session snapshots. Correct alongside #4.
13. **Configuration validation.** Reject negative, zero, non-finite mining rates, durations and rewards; define maxima and default behavior.
14. **No service or persistence deployment.** Bot currently runs as a local CMD process, dependent on PC, internet and process lifetime. This is not 24/7 hosting.
15. **No Mini App authentication.** For a future Mini App, validate Telegram signed initData on the server and never trust a browser-supplied Telegram ID.
16. **No real tasks / withdrawals.** Sections are placeholders. Do not represent them as complete or publicly promise withdrawals without an actual funding and compliance plan.
17. **Error handling/observability.** Referrer notification silently catches any exception; add structured logging without secrets, and health indicators.
18. **Database migrations and backups.** Need schema versioning, backups, atomic operations, WAL/foreign-key policies and recovery tests.
19. **Telegram menu commands vs screens.** /tasks and /wallet are clickable screens but not registered as slash commands; decide UX and test callback context.
20. **No guarantee that the last local checkout equals the frozen commit.** GitHub history does not expose edits never committed on the user's C: drive.

## 10. Windows runbook — preserving private data

**Do not run git pull from the old remote yet** (it currently redirects to a different app). First inspect the local project directory and remote.

### Read-only inspection (Windows Command Prompt)

~~~bat
cd /d "C:\Users\USER\Desktop\Bots\TG mining"
git remote -v
git status --short
git branch -vv
git log -5 --oneline --decorate
git rev-parse HEAD
git ls-files
~~~

These commands identify dirty/untracked files, local branches and the current commit, but cannot be run remotely from this handover. Do not share .env, any BotFather token, or database records publicly.

### Backup before fixing the remote

- Shut down the bot cleanly (Ctrl+C).
- Copy the entire local TG mining folder to an external safe backup location, including private .env and local mining_bot.db, **without publishing them**.
- As an optional Git history backup, run inside the repo:

~~~bat
git bundle create "..\TG-mining-pre-migration.bundle" --all
~~~

The Git bundle preserves Git objects and refs but **does not include untracked .env, mining_bot.db or uncommitted source changes**. Keep a separate complete folder backup.

### Start the existing Python bot (only after confirming its source)

From **Command Prompt** (cmd.exe):

~~~bat
cd /d "C:\Users\USER\Desktop\Bots\TG mining"
venv\Scripts\activate && python -m pip install -r requirements.txt && python -m app.bot
~~~

If venv doesn't exist:

~~~bat
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python -m app.bot
~~~

For **Windows PowerShell 5.1**, the && operator is not a statement separator. Use:

~~~powershell
Set-Location "C:\Users\USER\Desktop\Bots\TG mining"
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m app.bot
~~~

If activation is blocked by policy, a safer no-activation command is:

~~~powershell
& ".\venv\Scripts\python.exe" -m app.bot
~~~

### Troubleshooting (observed in earlier conversation)

**TokenValidationError: Token is invalid!** — .env might still contain placeholder, extra spaces or malformed token. Inspect privately in Notepad. Never send token in screenshots or chat.  
**ModuleNotFoundError: No module named 'aiogram'** — venv isn't active or packages are missing; use venv's python and install pinned requirements.  
**TelegramNetworkError: api.telegram.org:443 unreachable** — check host connectivity, DNS and HTTPS; tests with ping, nslookup and curl previously worked. Test separately; don't conclude IPv6 is broken without -4/-6 comparison.  
**No terminal output after startup** — long polling may be idle by design; test /start in Telegram and verify actual response.  
**One-line command** — venv\Scripts\activate && python -m app.bot is suitable in cmd.exe, not in PowerShell 5.1.

## 11. GitHub incident and precise status

The original project URL, originally called TRomeoPrince/TG-MINING_BOT1, **did exist** and was used for all early implementation commits. On 2026-11-29:

- GitHub repository ID **1399379433** is now named **TRomeoPrince/BetPawa_Virtual_Predictor**.
- A request to the old mining URL was redirected to the BetPawa URL.
- The active main branch points to **bfefa40516d12bcd6aa30b544bcc8a13a6ea32a2** with BetPawa files.
- The last known mining commit, **dcffb9592769423e439085fd9234184460b09a21**, is retrievable in Git history and contains all the mining files listed above.
- The branch **feat/mining-mvp** exists at **89577209b0eb624d182d1a884345401913a9ac05**, which is older than the last mining commit.
- A separate handover branch, **handoff/tg-mining-claude-20261129**, has been created from dcffb959 to preserve mining source and this document without touching main.
- **No mining source was merged into current BetPawa main.**
- The user's Windows working tree cannot be inspected through the GitHub connector; **no claim of zero uncommitted changes, safe fast-forward or fully synchronized local files is possible**.
- No new mining code was tested or deployed during preparation of this handover.

**Suggested migration:** Ask the user whether they want a fresh standalone mining repository. Once the user approves that repository change, migrate the frozen mining commit + verified local work + documentation to its main, protecting any local modified/untracked files and preserving history where possible. Never force push to BetPawa main.

## 12. Roadmap with acceptance criteria

### Phase A — Rescue and stabilize (first)

- [ ] Safely inspect the local directory, git remote, clean/dirty state and actual source.
- [ ] Back up local .env and SQLite file securely; verify backup works.
- [ ] Establish a dedicated mining repository remote, **not BetPawa main**.
- [ ] Review all local uncommitted changes. Commit only validated changes; explicitly request approval for ambiguous/destructive changes.
- [ ] Reproduce local startup with Python venv, pinned dependencies and live Telegram BotFather token.
- [ ] Add tests for new users, self-referrals, duplicate referrals, multiple claims, 8-hour expiry, concurrent start/claim, and balance correctness.
- [ ] Address configuration snapshots, HTML escaping and race conditions.
- [ ] Prove the bot handles /start and inline button navigation successfully.
- [ ] Document a known-good tag/commit (e.g. #WORKING) after tests.

### Phase B — Real Telegram Mini App

- [ ] Build mobile-first UI with mining dashboard, status, live countdown, progress indicator, balance and contextual Start/Claim controls.
- [ ] Use accessible responsive layouts, comfortable Telegram theme support and reliable loading/offline states.
- [ ] Validate signed Telegram Mini App initData server-side; no unauthenticated API methods for balances/claims.
- [ ] Keep command bot and Mini App state synchronized with a shared backend/ledger.
- [ ] Provide Friends screen with referral share and qualification details, Leaderboard, Tasks and Wallet.
- [ ] Make server authoritative for balances, clock and mining status.

### Phase C — Admin and rules

- [ ] Authenticated admin dashboard with narrowly scoped authorization.
- [ ] Adjustable mining rate, session duration, qualification, campaign switches, limits, user review and audit logs.
- [ ] Apply policy changes prospectively or with explicit versioning; don't silently alter active sessions.
- [ ] Tasks: Telegram channel membership (when bot has permissions), daily tasks and partner callbacks.
- [ ] Anti-spam/anti-fraud, rate limits, moderation and review queues.
- [ ] Notifications, broadcasts, monitoring and scheduled reminders with opt-in behavior.

### Phase D — Durable operations and possible real rewards

- [ ] PostgreSQL and migrations, backups, monitoring, recovery drills, secrets handling.
- [ ] Robust double-entry or append-only points ledger, idempotency keys and reconciliation.
- [ ] Fraud-resistant balances and eligibility rules.
- [ ] Define sponsor/ad revenue versus reward liability; sustainable issuance rules.
- [ ] Only if explicitly decided: funded redemption, anti-abuse, withdrawal approvals, risk controls, user disclosures and legal review.
- [ ] Never imply guaranteed income or a live crypto asset when only points exist.

## 13. Minimal smoke test for handover owner

After fixing the repository and venv, with bot process running:

1. Fresh Telegram user sends /start → a dashboard is shown, user created once.
2. User taps Mine → idle view, then Start Mining → active view with future end timestamp.
3. User taps Refresh → elapsed/remaining time is consistent with server timestamps.
4. User taps Balance → user total is unchanged until claim.
5. Before session end, Claim cannot give points. After session end, Claim credits exactly one reward.
6. Repeated Claim cannot pay twice; user may start the next session.
7. Second Telegram user signs up from first user's invite link → one referrer relationship.
8. Second user finishes a session → first user gets one referral reward, not multiple.
9. Leaderboard includes eligible users with correct balances.
10. Tasks and Wallet clearly state unavailable rather than pretending to credit funds.
11. Process restarts → database balances and session end timestamps remain intact.
12. No access token or private DB appears in git status, public logs or commits.

For fast automated tests, use an injected/frozen clock or tiny test duration, never wait eight hours in CI. Do not tamper with the real user's DB to bypass time.

## 14. Claude-specific work request

**Please first restore safe project ownership, not redesign everything.** You should inspect git status and remote using the actual Windows workspace or user-provided snapshot, preserve uncommitted files, and establish the mining repo in its own GitHub project. Only then inspect code/test/commit. For the Mini App, plan and implement a functional API and GUI from the existing mining state. Avoid cosmetic-only functionality, accidental financial promises, invented task verification, and long cycles of code-only answers without running checks.

**Open questions requiring the owner's decision:** final bot name/branding and MIN label; preferred Mini App UI style; deployment provider and budget; whether points ever become redeemable; payout policy if any; task sponsor supply; referral qualification beyond first claim; anti-abuse thresholds; exact admin identity and privileges. Default to internal points and withdrawals disabled until decided.

---

# Appendix A — exact repository source snapshot

Everything below is copied from the last retrievable mining-source commit **dcffb9592769423e439085fd9234184460b09a21**. The filenames and content are evidence, **not a claim that the local Windows working tree is identical**. Source code is included so Claude can recover the project even if repository navigation changes. No private .env or runtime DB is included.


## File: README.md

Historical blob SHA: 97ea2368d5cb34e5b70bad9d8a9012604f148ed8

~~~text
# TG Mining Bot

Telegram mining/rewards bot MVP.

This project is a **Telegram bot + planned Telegram Mini App**. The current mining engine accrues internal reward points over timed sessions. It does **not** perform proof-of-work mining on a user's phone or computer.

## Current MVP

- Telegram `/start` onboarding
- Referral links using `?start=ref_<telegram_id>`
- 8-hour mining sessions
- Server-side timestamp calculation
- Claim/restart flow
- Balance display
- Referral statistics
- One-time referral reward after an invitee completes their first mining session
- SQLite persistence
- Transaction ledger for mining and referral rewards
- Inline Telegram buttons

## Commands

- `/start` — create/open account
- `/mine` — start or check mining
- `/claim` — claim a completed session
- `/balance` — view balance and referral statistics
- `/referral` — get your invite link
- `/help` — show help

## Default economics

Configured in `.env`:

- Session duration: **8 hours**
- Base rate: **100 MIN/hour**
- Referral reward: **500 MIN**

These are development defaults and can be changed without editing the bot source.

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/TRomeoPrince/TG-MINING_BOT1.git
cd TG-MINING_BOT1
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the bot

Copy:

```text
.env.example
```

to:

```text
.env
```

Then replace:

```text
BOT_TOKEN=replace_with_botfather_token
```

with the token from BotFather.

### 5. Start the bot

```bash
python -m app.bot
```

## Project structure

```text
TG-MINING_BOT1/
├── app/
│   ├── __init__.py
│   ├── bot.py
│   ├── config.py
│   └── db.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Next build phase

1. Telegram Mini App dashboard
2. Live mining countdown UI
3. Tasks and verification
4. Mining boosts and levels
5. Leaderboards
6. Admin panel
7. Anti-abuse controls
8. PostgreSQL production migration
9. Reward/withdrawal ledger

~~~


## File: app/bot.py

Historical blob SHA: 073a832e538c440f5f99a2ad1e96e8a36d4b3679

~~~python
from __future__ import annotations

import asyncio
import time

from aiogram import Bot, Dispatcher, F
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import Command, CommandStart
from aiogram.types import (
    BotCommand,
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
    User,
)

from .config import get_settings
from .db import Database

settings = get_settings()
db = Database(settings.db_path)
dp = Dispatcher()


def dashboard_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="⛏ Mine", callback_data="mine"),
            InlineKeyboardButton(text="💰 Balance", callback_data="balance"),
        ],
        [
            InlineKeyboardButton(text="👥 Friends", callback_data="referral"),
            InlineKeyboardButton(text="🎯 Tasks", callback_data="tasks"),
        ],
        [
            InlineKeyboardButton(text="🏆 Leaderboard", callback_data="leaderboard"),
            InlineKeyboardButton(text="👛 Wallet", callback_data="wallet"),
        ],
        [InlineKeyboardButton(text="❓ Help", callback_data="help")],
    ])


def home_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="🏠 Home", callback_data="home")]]
    )


def mining_keyboard(state: str) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = []
    if state == "idle":
        rows.append([InlineKeyboardButton(text="⛏ Start Mining", callback_data="mine_start")])
    elif state == "active":
        rows.append([InlineKeyboardButton(text="🔄 Refresh", callback_data="mine")])
    elif state == "complete":
        rows.append([InlineKeyboardButton(text="🎁 Claim Reward", callback_data="claim")])

    rows.append([InlineKeyboardButton(text="🏠 Home", callback_data="home")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def format_seconds(seconds: int) -> str:
    seconds = max(0, int(seconds))
    hours, rem = divmod(seconds, 3600)
    minutes, secs = divmod(rem, 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


async def ensure_user(user: User) -> None:
    await db.ensure_user(user.id, user.username, user.first_name)


async def render(message: Message, text: str, keyboard: InlineKeyboardMarkup, edit: bool = False) -> None:
    if edit:
        try:
            await message.edit_text(text, parse_mode="HTML", reply_markup=keyboard)
            return
        except TelegramBadRequest as exc:
            if "message is not modified" in str(exc).lower():
                return
    await message.answer(text, parse_mode="HTML", reply_markup=keyboard)


async def dashboard_text(user: User) -> str:
    await ensure_user(user)
    state = await db.get_user(user.id)
    total_refs = await db.referral_count(user.id)

    mining_line = "⚪ Not mining"
    if state and state.mining_ends_at is not None:
        now = int(time.time())
        if now >= state.mining_ends_at:
            mining_line = "🟢 Ready to claim"
        else:
            mining_line = f"🟡 Mining • {format_seconds(state.mining_ends_at - now)} left"

    name = user.first_name or "Miner"
    return (
        f"⛏ <b>TG MINING</b>\n\n"
        f"Welcome, <b>{name}</b> 👋\n\n"
        f"💰 Balance: <b>{state.balance:g} MIN</b>\n"
        f"⚡ Rate: <b>{settings.mining_rate_per_hour:g} MIN/hour</b>\n"
        f"⏱ Session: <b>{settings.mining_session_hours} hours</b>\n"
        f"👥 Friends: <b>{total_refs}</b>\n"
        f"⛏ Status: <b>{mining_line}</b>\n\n"
        "Choose what you want to do:"
    )


async def show_home(user: User, target: Message, edit: bool = False) -> None:
    await render(target, await dashboard_text(user), dashboard_keyboard(), edit)


async def show_mining(user: User, target: Message, edit: bool = False) -> None:
    await ensure_user(user)
    state = await db.get_user(user.id)
    now = int(time.time())

    if state.mining_ends_at is None:
        estimated = settings.mining_rate_per_hour * settings.mining_session_hours
        text = (
            "⛏ <b>MINING CENTER</b>\n\n"
            "Status: <b>Not mining</b>\n"
            f"Rate: <b>{settings.mining_rate_per_hour:g} MIN/hour</b>\n"
            f"Session: <b>{settings.mining_session_hours} hours</b>\n"
            f"Full-session reward: <b>{estimated:g} MIN</b>\n\n"
            "Press <b>Start Mining</b> when you're ready."
        )
        await render(target, text, mining_keyboard("idle"), edit)
        return

    if now >= state.mining_ends_at:
        reward = settings.mining_rate_per_hour * settings.mining_session_hours
        text = (
            "✅ <b>MINING COMPLETE</b>\n\n"
            f"Reward waiting: <b>{reward:g} MIN</b>\n\n"
            "Claim it, then you can start another session."
        )
        await render(target, text, mining_keyboard("complete"), edit)
        return

    remaining = state.mining_ends_at - now
    elapsed = settings.mining_session_hours * 3600 - remaining
    accrued = max(0.0, elapsed / 3600 * settings.mining_rate_per_hour)
    text = (
        "⛏ <b>MINING IN PROGRESS</b>\n\n"
        f"🟢 Status: <b>Active</b>\n"
        f"⚡ Rate: <b>{settings.mining_rate_per_hour:g} MIN/hour</b>\n"
        f"🪙 Accrued: <b>{accrued:.2f} MIN</b>\n"
        f"⏳ Remaining: <b>{format_seconds(remaining)}</b>\n\n"
        "You can close Telegram. The server keeps track of the session."
    )
    await render(target, text, mining_keyboard("active"), edit)


async def start_mining(user: User, target: Message, edit: bool = False) -> None:
    await ensure_user(user)
    duration_seconds = settings.mining_session_hours * 3600
    started, _ = await db.start_mining(user.id, duration_seconds)

    if not started:
        await show_mining(user, target, edit)
        return

    estimated = settings.mining_rate_per_hour * settings.mining_session_hours
    text = (
        "🚀 <b>MINING STARTED</b>\n\n"
        f"⚡ Rate: <b>{settings.mining_rate_per_hour:g} MIN/hour</b>\n"
        f"⏱ Session: <b>{settings.mining_session_hours} hours</b>\n"
        f"🎯 Expected reward: <b>{estimated:g} MIN</b>\n\n"
        "Your session is now active."
    )
    await render(target, text, mining_keyboard("active"), edit)


async def show_balance(user: User, target: Message, edit: bool = False) -> None:
    await ensure_user(user)
    state = await db.get_user(user.id)
    total_refs = await db.referral_count(user.id)
    qualified = await db.qualified_referral_count(user.id)

    text = (
        "💰 <b>MY ACCOUNT</b>\n\n"
        f"🪙 Balance: <b>{state.balance:g} MIN</b>\n"
        f"👥 Total referrals: <b>{total_refs}</b>\n"
        f"✅ Qualified referrals: <b>{qualified}</b>\n\n"
        "Mining and referral rewards are recorded in the server ledger."
    )
    await render(target, text, home_keyboard(), edit)


async def show_referral(user: User, target: Message, bot: Bot, edit: bool = False) -> None:
    await ensure_user(user)
    me = await bot.get_me()
    link = f"https://t.me/{me.username}?start=ref_{user.id}"
    total = await db.referral_count(user.id)
    qualified = await db.qualified_referral_count(user.id)

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📤 Share Invite", url=f"https://t.me/share/url?url={link}")],
        [InlineKeyboardButton(text="🏠 Home", callback_data="home")],
    ])

    text = (
        "👥 <b>FRIENDS</b>\n\n"
        f"🎁 Reward: <b>{settings.referral_reward:g} MIN</b> per qualified referral\n"
        f"👤 Invited: <b>{total}</b>\n"
        f"✅ Qualified: <b>{qualified}</b>\n\n"
        "<b>Your invite link</b>\n"
        f"<code>{link}</code>\n\n"
        "A referral qualifies after completing their first mining session."
    )
    await render(target, text, keyboard, edit)


async def show_tasks(user: User, target: Message, edit: bool = False) -> None:
    await ensure_user(user)
    text = (
        "🎯 <b>TASK CENTER</b>\n\n"
        "Tasks will let miners earn extra MIN for verified actions.\n\n"
        "Planned task types:\n"
        "• Daily check-in\n"
        "• Join Telegram channels\n"
        "• Referral milestones\n"
        "• Promotional partner tasks\n\n"
        "Task rewards are not enabled yet."
    )
    await render(target, text, home_keyboard(), edit)


async def show_leaderboard(user: User, target: Message, edit: bool = False) -> None:
    await ensure_user(user)
    rows = await db.top_users(10)

    if not rows:
        body = "No miners yet."
    else:
        medals = ["🥇", "🥈", "🥉"]
        lines = []
        for index, (_, username, first_name, balance) in enumerate(rows, start=1):
            prefix = medals[index - 1] if index <= 3 else f"{index}."
            name = f"@{username}" if username else (first_name or "Miner")
            lines.append(f"{prefix} {name} — <b>{balance:g} MIN</b>")
        body = "\n".join(lines)

    text = f"🏆 <b>LEADERBOARD</b>\n\n{body}"
    await render(target, text, home_keyboard(), edit)


async def show_wallet(user: User, target: Message, edit: bool = False) -> None:
    await ensure_user(user)
    state = await db.get_user(user.id)
    text = (
        "👛 <b>WALLET</b>\n\n"
        f"Available internal balance: <b>{state.balance:g} MIN</b>\n\n"
        "Withdrawals are <b>not enabled yet</b>. MIN is currently an internal reward point. "
        "We'll only enable withdrawals after the reward economics and payout method are configured."
    )
    await render(target, text, home_keyboard(), edit)


async def show_help(user: User, target: Message, edit: bool = False) -> None:
    await ensure_user(user)
    text = (
        "❓ <b>HOW IT WORKS</b>\n\n"
        "1️⃣ Start a mining session\n"
        "2️⃣ The server tracks the elapsed time\n"
        "3️⃣ Claim when the session finishes\n"
        "4️⃣ Invite friends for referral rewards\n"
        "5️⃣ Climb the leaderboard\n\n"
        "MIN is simulated reward accrual, not proof-of-work mining on your device."
    )
    await render(target, text, home_keyboard(), edit)


async def do_claim(user: User, target: Message, bot: Bot, edit: bool = False) -> None:
    await ensure_user(user)
    status, value, rewarded_referrer = await db.claim_mining(
        telegram_id=user.id,
        rate_per_hour=settings.mining_rate_per_hour,
        referral_reward=settings.referral_reward,
    )

    if status == "not_started":
        await show_mining(user, target, edit)
        return

    if status == "not_ready":
        text = (
            "⏳ <b>NOT READY YET</b>\n\n"
            f"Time remaining: <b>{format_seconds(int(value))}</b>"
        )
        await render(target, text, mining_keyboard("active"), edit)
        return

    if status == "missing":
        await render(target, "Run /start first.", home_keyboard(), edit)
        return

    state = await db.get_user(user.id)
    text = (
        "🎉 <b>REWARD CLAIMED</b>\n\n"
        f"Added: <b>+{value:g} MIN</b>\n"
        f"New balance: <b>{state.balance:g} MIN</b>\n\n"
        "Ready for another mining session?"
    )
    await render(target, text, mining_keyboard("idle"), edit)

    if rewarded_referrer is not None:
        try:
            await bot.send_message(
                rewarded_referrer,
                "👥 <b>Referral qualified!</b>\n\n"
                f"Reward: <b>+{settings.referral_reward:g} MIN</b>",
                parse_mode="HTML",
            )
        except Exception:
            pass


@dp.message(CommandStart())
async def start_handler(message: Message) -> None:
    user = message.from_user
    referrer_id = None

    parts = (message.text or "").split(maxsplit=1)
    if len(parts) == 2 and parts[1].startswith("ref_"):
        raw = parts[1][4:]
        if raw.isdigit():
            referrer_id = int(raw)

    created = await db.ensure_user(
        telegram_id=user.id,
        username=user.username,
        first_name=user.first_name,
        referrer_id=referrer_id,
    )

    text = await dashboard_text(user)
    if created and referrer_id:
        text += "\n\n✅ Referral recorded."

    await message.answer(text, parse_mode="HTML", reply_markup=dashboard_keyboard())


@dp.message(Command("menu"))
async def menu_command(message: Message) -> None:
    await show_home(message.from_user, message)


@dp.message(Command("mine"))
async def mine_command(message: Message) -> None:
    await show_mining(message.from_user, message)


@dp.message(Command("claim"))
async def claim_command(message: Message, bot: Bot) -> None:
    await do_claim(message.from_user, message, bot)


@dp.message(Command("balance"))
async def balance_command(message: Message) -> None:
    await show_balance(message.from_user, message)


@dp.message(Command("referral"))
async def referral_command(message: Message, bot: Bot) -> None:
    await show_referral(message.from_user, message, bot)


@dp.message(Command("leaderboard"))
async def leaderboard_command(message: Message) -> None:
    await show_leaderboard(message.from_user, message)


@dp.message(Command("help"))
async def help_command(message: Message) -> None:
    await show_help(message.from_user, message)


@dp.callback_query(F.data == "home")
async def home_callback(query: CallbackQuery) -> None:
    await query.answer()
    await show_home(query.from_user, query.message, True)


@dp.callback_query(F.data == "mine")
async def mine_callback(query: CallbackQuery) -> None:
    await query.answer()
    await show_mining(query.from_user, query.message, True)


@dp.callback_query(F.data == "mine_start")
async def mine_start_callback(query: CallbackQuery) -> None:
    await query.answer("Mining started")
    await start_mining(query.from_user, query.message, True)


@dp.callback_query(F.data == "balance")
async def balance_callback(query: CallbackQuery) -> None:
    await query.answer()
    await show_balance(query.from_user, query.message, True)


@dp.callback_query(F.data == "referral")
async def referral_callback(query: CallbackQuery, bot: Bot) -> None:
    await query.answer()
    await show_referral(query.from_user, query.message, bot, True)


@dp.callback_query(F.data == "tasks")
async def tasks_callback(query: CallbackQuery) -> None:
    await query.answer()
    await show_tasks(query.from_user, query.message, True)


@dp.callback_query(F.data == "leaderboard")
async def leaderboard_callback(query: CallbackQuery) -> None:
    await query.answer()
    await show_leaderboard(query.from_user, query.message, True)


@dp.callback_query(F.data == "wallet")
async def wallet_callback(query: CallbackQuery) -> None:
    await query.answer()
    await show_wallet(query.from_user, query.message, True)


@dp.callback_query(F.data == "help")
async def help_callback(query: CallbackQuery) -> None:
    await query.answer()
    await show_help(query.from_user, query.message, True)


@dp.callback_query(F.data == "claim")
async def claim_callback(query: CallbackQuery, bot: Bot) -> None:
    await query.answer()
    await do_claim(query.from_user, query.message, bot, True)


async def main() -> None:
    await db.init()
    bot = Bot(token=settings.bot_token)

    await bot.set_my_commands([
        BotCommand(command="start", description="Open mining dashboard"),
        BotCommand(command="menu", description="Open main menu"),
        BotCommand(command="mine", description="Open mining center"),
        BotCommand(command="balance", description="View account balance"),
        BotCommand(command="referral", description="Invite friends"),
        BotCommand(command="leaderboard", description="View top miners"),
        BotCommand(command="help", description="How the bot works"),
    ])

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

~~~


## File: app/db.py

Historical blob SHA: bd975ce1dfc23da314e3ead8602ec4c721ae663f

~~~python
from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Optional

import aiosqlite


@dataclass
class UserState:
    telegram_id: int
    username: Optional[str]
    first_name: Optional[str]
    balance: float
    referrer_id: Optional[int]
    mining_started_at: Optional[int]
    mining_ends_at: Optional[int]
    referral_rewarded: bool


class Database:
    def __init__(self, path: str):
        self.path = path

    async def init(self) -> None:
        async with aiosqlite.connect(self.path) as db:
            await db.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    telegram_id INTEGER PRIMARY KEY,
                    username TEXT,
                    first_name TEXT,
                    balance REAL NOT NULL DEFAULT 0,
                    referrer_id INTEGER,
                    mining_started_at INTEGER,
                    mining_ends_at INTEGER,
                    referral_rewarded INTEGER NOT NULL DEFAULT 0,
                    created_at INTEGER NOT NULL,
                    FOREIGN KEY (referrer_id) REFERENCES users(telegram_id)
                )
            """)
            await db.execute("""
                CREATE TABLE IF NOT EXISTS ledger (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    telegram_id INTEGER NOT NULL,
                    amount REAL NOT NULL,
                    entry_type TEXT NOT NULL,
                    note TEXT,
                    created_at INTEGER NOT NULL,
                    FOREIGN KEY (telegram_id) REFERENCES users(telegram_id)
                )
            """)
            await db.commit()

    async def ensure_user(
        self,
        telegram_id: int,
        username: Optional[str],
        first_name: Optional[str],
        referrer_id: Optional[int] = None,
    ) -> bool:
        """Create user if new. Returns True only when a new user is created."""
        if referrer_id == telegram_id:
            referrer_id = None

        async with aiosqlite.connect(self.path) as db:
            cur = await db.execute(
                "SELECT telegram_id FROM users WHERE telegram_id = ?",
                (telegram_id,),
            )
            exists = await cur.fetchone()
            if exists:
                await db.execute(
                    "UPDATE users SET username = ?, first_name = ? WHERE telegram_id = ?",
                    (username, first_name, telegram_id),
                )
                await db.commit()
                return False

            valid_referrer = None
            if referrer_id is not None:
                cur = await db.execute(
                    "SELECT telegram_id FROM users WHERE telegram_id = ?",
                    (referrer_id,),
                )
                if await cur.fetchone():
                    valid_referrer = referrer_id

            await db.execute(
                """
                INSERT INTO users (
                    telegram_id, username, first_name, balance, referrer_id,
                    mining_started_at, mining_ends_at, referral_rewarded, created_at
                ) VALUES (?, ?, ?, 0, ?, NULL, NULL, 0, ?)
                """,
                (telegram_id, username, first_name, valid_referrer, int(time.time())),
            )
            await db.commit()
            return True

    async def get_user(self, telegram_id: int) -> Optional[UserState]:
        async with aiosqlite.connect(self.path) as db:
            cur = await db.execute(
                """
                SELECT telegram_id, username, first_name, balance, referrer_id,
                       mining_started_at, mining_ends_at, referral_rewarded
                FROM users WHERE telegram_id = ?
                """,
                (telegram_id,),
            )
            row = await cur.fetchone()
            if not row:
                return None
            return UserState(
                telegram_id=row[0], username=row[1], first_name=row[2], balance=row[3],
                referrer_id=row[4], mining_started_at=row[5], mining_ends_at=row[6],
                referral_rewarded=bool(row[7]),
            )

    async def start_mining(self, telegram_id: int, duration_seconds: int) -> tuple[bool, int]:
        now = int(time.time())
        user = await self.get_user(telegram_id)
        if not user:
            raise ValueError("User does not exist")

        if user.mining_ends_at is not None:
            return False, user.mining_ends_at

        ends_at = now + duration_seconds
        async with aiosqlite.connect(self.path) as db:
            await db.execute(
                "UPDATE users SET mining_started_at = ?, mining_ends_at = ? WHERE telegram_id = ?",
                (now, ends_at, telegram_id),
            )
            await db.commit()
        return True, ends_at

    async def claim_mining(
        self,
        telegram_id: int,
        rate_per_hour: float,
        referral_reward: float,
    ) -> tuple[str, float, Optional[int]]:
        now = int(time.time())
        async with aiosqlite.connect(self.path) as db:
            await db.execute("BEGIN IMMEDIATE")
            cur = await db.execute(
                """
                SELECT balance, referrer_id, mining_started_at, mining_ends_at, referral_rewarded
                FROM users WHERE telegram_id = ?
                """,
                (telegram_id,),
            )
            row = await cur.fetchone()
            if not row:
                await db.rollback()
                return "missing", 0.0, None

            balance, referrer_id, started_at, ends_at, referral_rewarded = row
            if started_at is None or ends_at is None:
                await db.rollback()
                return "not_started", 0.0, None
            if now < ends_at:
                await db.rollback()
                return "not_ready", float(ends_at - now), None

            hours = max(0.0, (ends_at - started_at) / 3600.0)
            mined = round(hours * rate_per_hour, 8)

            await db.execute(
                """
                UPDATE users
                SET balance = balance + ?, mining_started_at = NULL, mining_ends_at = NULL
                WHERE telegram_id = ?
                """,
                (mined, telegram_id),
            )
            await db.execute(
                "INSERT INTO ledger (telegram_id, amount, entry_type, note, created_at) VALUES (?, ?, ?, ?, ?)",
                (telegram_id, mined, "mining_claim", "Completed mining session", now),
            )

            rewarded_referrer = None
            if referrer_id is not None and not bool(referral_rewarded):
                await db.execute(
                    "UPDATE users SET balance = balance + ? WHERE telegram_id = ?",
                    (referral_reward, referrer_id),
                )
                await db.execute(
                    "UPDATE users SET referral_rewarded = 1 WHERE telegram_id = ?",
                    (telegram_id,),
                )
                await db.execute(
                    "INSERT INTO ledger (telegram_id, amount, entry_type, note, created_at) VALUES (?, ?, ?, ?, ?)",
                    (referrer_id, referral_reward, "referral_reward", f"Qualified referral {telegram_id}", now),
                )
                rewarded_referrer = referrer_id

            await db.commit()
            return "claimed", mined, rewarded_referrer

    async def referral_count(self, telegram_id: int) -> int:
        async with aiosqlite.connect(self.path) as db:
            cur = await db.execute(
                "SELECT COUNT(*) FROM users WHERE referrer_id = ?",
                (telegram_id,),
            )
            row = await cur.fetchone()
            return int(row[0] if row else 0)

    async def qualified_referral_count(self, telegram_id: int) -> int:
        async with aiosqlite.connect(self.path) as db:
            cur = await db.execute(
                "SELECT COUNT(*) FROM users WHERE referrer_id = ? AND referral_rewarded = 1",
                (telegram_id,),
            )
            row = await cur.fetchone()
            return int(row[0] if row else 0)

    async def top_users(self, limit: int = 10) -> list[tuple[int, Optional[str], Optional[str], float]]:
        async with aiosqlite.connect(self.path) as db:
            cur = await db.execute(
                """
                SELECT telegram_id, username, first_name, balance
                FROM users
                ORDER BY balance DESC, created_at ASC
                LIMIT ?
                """,
                (limit,),
            )
            rows = await cur.fetchall()
            return [
                (int(row[0]), row[1], row[2], float(row[3]))
                for row in rows
            ]

~~~


## File: app/config.py

Historical blob SHA: caa5c65ae9800e6d867b905dd96319fe9fc795e7

~~~python
import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    bot_token: str
    db_path: str
    mining_session_hours: int
    mining_rate_per_hour: float
    referral_reward: float


def get_settings() -> Settings:
    token = os.getenv("BOT_TOKEN", "").strip()
    if not token:
        raise RuntimeError("BOT_TOKEN is missing. Copy .env.example to .env and add your BotFather token.")

    return Settings(
        bot_token=token,
        db_path=os.getenv("DB_PATH", "mining_bot.db"),
        mining_session_hours=int(os.getenv("MINING_SESSION_HOURS", "8")),
        mining_rate_per_hour=float(os.getenv("MINING_RATE_PER_HOUR", "100")),
        referral_reward=float(os.getenv("REFERRAL_REWARD", "500")),
    )

~~~


## File: app/__init__.py

Historical blob SHA: e69de29bb2d1d6434b8b29ae775ad8c2e48c5391

~~~python

~~~


## File: requirements.txt

Historical blob SHA: b70c337c8f9c44b3c08c41cd4fd85f4a3d59983f

~~~text
aiogram==3.22.0
python-dotenv==1.1.1
aiosqlite==0.21.0

~~~


## File: .env.example

Historical blob SHA: fec111c8587ef62a7660dad95d611812926c3198

~~~dotenv
BOT_TOKEN=replace_with_botfather_token
DB_PATH=mining_bot.db
MINING_SESSION_HOURS=8
MINING_RATE_PER_HOUR=100
REFERRAL_REWARD=500

~~~


## File: .gitignore

Historical blob SHA: 3f4f90ac3ad9cf5c42d6a26418dd8b21d0c1229d

~~~text
.env
*.db
*.sqlite3
__pycache__/
*.py[cod]
.venv/
venv/
.idea/
.vscode/

~~~
