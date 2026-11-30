$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
$root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$db = Join-Path $root '.local-bpv\predictor.db'
$python = Join-Path $root '.venv-bpv-local\Scripts\python.exe'
if (!(Test-Path $db)) { throw 'No BPV Local database exists yet. Start BPV Local first.' }
if (!(Test-Path $python)) { throw 'Local Python environment not found.' }
$folder = Join-Path $root '.local-bpv\backups'
New-Item -ItemType Directory -Path $folder -Force | Out-Null
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$destination = Join-Path $folder "bpv-$stamp.sqlite"
$code = 'import sqlite3,sys; src=sqlite3.connect(sys.argv[1]); dst=sqlite3.connect(sys.argv[2]); src.backup(dst); dst.close(); src.close()'
& $python -c $code $db $destination
if ($LASTEXITCODE -ne 0) { throw 'SQLite backup failed.' }
Write-Host "Local BPV backup saved: $destination"
Write-Host 'Treat this as private: it contains local accounts and saved results.'
