# BPV Local — Windows fallback (independent instance)

This is a **locally hosted copy of BP Virtual**, based on the same application code as production, with no paid hosting dependency. It runs on your own Windows computer on loopback address `http://127.0.0.1:8010`.

> This is a contingency instance, NOT a synced replica of the live Railway website. Local users, subscriptions, balances, receipts, and selected picks begin in a **separate local SQLite database**. Running this program does not automatically make `bpvirtual.cc.cd` available to other people. Do not copy production account information to GitHub or publish the localhost server directly to the internet.

## Install without Git (recommended for first-time Windows setup)

Your PowerShell message `git : The term 'git' is not recognized` means the download never happened; the later folder and launcher errors follow from that. You do **not** need Git to install the fallback.

Open Windows PowerShell 5.1 and paste this entire block:

```powershell
$folder = Join-Path $env:USERPROFILE 'Desktop\Bots'
New-Item -ItemType Directory -Force $folder | Out-Null
$zip = Join-Path $env:TEMP 'BPV-Local.zip'
Invoke-WebRequest -UseBasicParsing -Uri 'https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/archive/refs/heads/local-fallback-windows.zip' -OutFile $zip
Expand-Archive -LiteralPath $zip -DestinationPath $folder -Force
$source = Join-Path $folder 'BetPawa_Virtual_Predictor-local-fallback-windows'
$target = Join-Path $folder 'BPV Local'
if (!(Test-Path $source)) { throw 'The BPV ZIP did not extract correctly.' }
if (Test-Path $target) { throw 'BPV Local already exists. Do not overwrite an installation containing your database.' }
Move-Item -LiteralPath $source -Destination $target
Set-Location $target
.\START_BPV_LOCAL.bat
```

Check that `py -V` or `python --version` works and Chrome is installed. This download is a snapshot of the branch, not a Git checkout; to update it later, make a private copy of `.local-bpv` and install newer source carefully. Never share the local database, log files or bootstrap password.

## Fix: Python launcher points to missing `D:\Python\python3.13t.exe`

If `START_BPV_LOCAL.bat` fails with `Unable to create process using D:\Python\python3.13t.exe`, your Windows Python launcher (`py -3`) refers to a moved/uninstalled **free-threaded** Python. The updated BPV launcher tries independently verified regular CPython 3.12, 3.11 or 3.13 instead and safely rebuilds an incomplete local virtual environment. It **does not delete** `.local-bpv` or its SQLite database.

To install the patched launcher on an existing ZIP-based installation **without Git and without overwriting your data**, open PowerShell:

```powershell
$root = Join-Path $env:USERPROFILE 'Desktop\Bots\BPV Local'
$script = Join-Path $root 'local\Start-BPVLocal.ps1'
if (!(Test-Path $script)) { throw 'Your BPV Local folder was not found.' }
$download = 'https://raw.githubusercontent.com/TRomeoPrince/BetPawa_Virtual_Predictor/local-fallback-windows/local/Start-BPVLocal.ps1'
Invoke-WebRequest -UseBasicParsing -Uri $download -OutFile $script
Set-Location $root
.\START_BPV_LOCAL.bat
```

If it now reports no working Python, inspect what Windows actually has:

```powershell
py -0p
Get-Command python.exe -All -ErrorAction SilentlyContinue | Select-Object Source
```

The output is diagnostic; entries pointing to deleted files are **not** a successful Python install. Install the **regular CPython 3.12 64-bit Windows** build from https://www.python.org/downloads/windows/ (select "Add python.exe to PATH" if offered), reopen PowerShell, and retry the same `START_BPV_LOCAL.bat`. The app avoids the optional `3.13t` free-threaded build until dependencies support it.

## One-time setup

1. On Windows install **regular Python 3.11–3.13**, **Google Chrome**, and optionally **Git** (Chrome supplies Selenium's browser engine; no betPawa login credentials or browser API key are required for public fixtures).
2. In PowerShell, pick the folder on your PC. For example:

   ```powershell
   New-Item -ItemType Directory -Force "$env:USERPROFILE\Desktop\Bots" | Out-Null
   Set-Location "$env:USERPROFILE\Desktop\Bots"
   git clone --branch local-fallback-windows https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor.git "BPV Local"
   Set-Location "BPV Local"
   .\START_BPV_LOCAL.bat
   ```

3. On first launch it creates `.venv-bpv-local\`, installs the Python packages, makes `.local-bpv\predictor.db`, starts the server **bound only to 127.0.0.1**, opens a Chrome app-style window (or your default browser), and tries to create a **BPV Local** desktop shortcut.
4. For first-run admin sign-in, open **`.local-bpv\server.stdout.log`** in Notepad to find the generated admin password. Change it in Admin → Security immediately. The first-run password is not pushed to GitHub. Local signup is enabled to create local test-user accounts.

If `py` or `python` is missing, install Python and ensure it is on PATH. On subsequent launches, package installation is skipped unless `requirements.txt` has changed.

## Everyday use

- Double-click **BPV Local** on your desktop or **`START_BPV_LOCAL.bat`** in the repo.
- Sign in at `http://127.0.0.1:8010/login`. The installed Chrome mode behaves like a desktop application; all processing still happens in the local Python server.
- Double-click **`STOP_BPV_LOCAL.bat`** to stop the saved BPV server. This does **not** kill unrelated processes listening on port 8010.
- Double-click **`BACKUP_BPV_LOCAL.bat`** to create a consistent SQLite backup in `.local-bpv\backups`. Keep the backups private and off GitHub.
- The source repo is on branch `local-fallback-windows`; inspect updates with `git status` before `git pull` so personal changes are not overwritten.

## Offline and background limitations

- You need the computer powered on, connected to the internet, and running BPV Local for live virtual fixtures, odds collection, and background preparation.
- Without the internet or if betPawa changes access/feeds, BPV cannot generate real, new live predictions. No mock wins or fabricated odds are substituted.
- The public domain is **not** automatically rerouted to your PC. A public migration needs an authenticated backup and a separately secured hosting/tunnel plan, including TLS, firewall, access controls, data protection and uptime monitoring.
- The local database starts empty. Do not assume your existing Railway admin/user credentials, VIP plans, withdrawals, referrals, or historical predictions are already transferred.
- For a true migration while Railway still runs, export its database privately and securely, verify account portability, ensure correct schema versions and the DB path, and restore only after a confirmed backup/recovery plan. No Railway production data was downloaded, copied or changed by these launchers.
- Chrome's app mode is a separate window, **not an independent Windows executable**. The backend and Python virtual environment must remain installed.
- Avoid exposing `--host 0.0.0.0`; this launcher intentionally uses localhost only.

## Data and troubleshooting

| Path / item | Purpose |
| --- | --- |
| `.local-bpv\predictor.db` | Private local SQLite data and account credentials (hashed) |
| `.local-bpv\server.stdout.log` | Server output and first-run bootstrap password |
| `.local-bpv\server.stderr.log` | Startup errors and web-server messages |
| `.local-bpv\server.pid` | Server ID used by the Stop launcher |
| `.local-bpv\backups\` | Offline SQLite snapshots |
| `.venv-bpv-local\` | Private Python environment |
| `http://127.0.0.1:8010/api/status` | Local health response |

If startup fails, inspect both log files. If you already have something on port 8010, stop that program **manually**; the BPV launcher will not forcibly kill it. If the browser doesn't open as an app, open `http://127.0.0.1:8010/login` in Chrome yourself.

## Production safety and expected costs

This fallback **does not change Railway's deployed app**, billing, domain, volume, or the production database. Local hosting removes Railway server-resource charges only if the live Railway service is actually stopped after migrating your users safely. While the live service remains running, Railway charges continue to accrue. Local costs include your PC's electricity, internet connection, and uptime availability.

Railway Hobby's $5 included monthly usage is a credit against resource consumption; it is not unlimited. Historical BPV memory averaged around 0.86 GB in a seven-day Railway measurement (Nov 30, 2026). At Railway's published ~$10/GB-month RAM price, continuous service at that usage would cost ~$8.60/month for RAM alone, before CPU, storage and egress. Recheck Railway Usage because subsequent optimizations could change this.
