param([switch]$NoBrowser)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

$Root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$Work = Join-Path $Root '.local-bpv'
$Port = 8010
$Url = "http://127.0.0.1:$Port/login"

function Write-Step([string]$message) {
    Write-Host "[BPV Local] $message" -ForegroundColor Cyan
}

function Find-Chrome {
    $paths = @(
        (Join-Path $env:ProgramFiles 'Google\Chrome\Application\chrome.exe'),
        (Join-Path ${env:ProgramFiles(x86)} 'Google\Chrome\Application\chrome.exe'),
        (Join-Path $env:LOCALAPPDATA 'Google\Chrome\Application\chrome.exe')
    )
    foreach ($path in $paths) { if ($path -and (Test-Path $path)) { return $path } }
    $cmd = Get-Command 'chrome.exe' -ErrorAction SilentlyContinue
    if ($cmd) { return $cmd.Source }
    return $null
}

function Test-Ready {
    try {
        $result = Invoke-WebRequest -Uri "http://127.0.0.1:$Port/api/status" -UseBasicParsing -TimeoutSec 2
        return $result.StatusCode -eq 200
    } catch {
        return $false
    }
}

function Open-App {
    $chrome = Find-Chrome
    if ($chrome) {
        Write-Step 'Opening the Chrome application window.'
        Start-Process -FilePath $chrome -ArgumentList @("--app=$Url","--window-size=1220,850")
    } else {
        Write-Step 'Chrome was not located. Opening in the default browser.'
        Start-Process $Url
    }
}

function Find-WorkingPython {
    # Windows' py launcher can point at a Python installation that has been
    # moved or uninstalled (e.g. D:\Python\python3.13t.exe). Never trust the
    # existence of py.exe itself: execute and validate each candidate first.
    $candidates = @()
    $py = Get-Command py.exe -ErrorAction SilentlyContinue
    if ($py) {
        foreach ($version in @('-3.12','-3.11','-3.13','-3')) {
            $candidates += [pscustomobject]@{
                Exe = $py.Source; Args = @($version); Name = "py $version"
            }
        }
    }
    foreach ($cmd in @(Get-Command python.exe -All -ErrorAction SilentlyContinue)) {
        if ($cmd -and $cmd.Source) {
            $candidates += [pscustomobject]@{
                Exe = $cmd.Source; Args = @(); Name = $cmd.Source
            }
        }
    }
    foreach ($candidate in $candidates) {
        try {
            # Prefer stable, GIL-enabled CPython 3.11–3.13; the 3.13t
            # experimental free-threaded runtime is not used for BPV.
            $test = 'import sys; assert sys.implementation.name == "cpython"; assert (3,11) <= sys.version_info[:2] < (3,14); assert "t" not in getattr(sys,"abiflags",""); print(sys.executable)'
            if ($candidate.Args.Count) {
                $verified = & $candidate.Exe $candidate.Args[0] -c $test 2>$null
            } else {
                $verified = & $candidate.Exe -c $test 2>$null
            }
            if ($LASTEXITCODE -eq 0 -and $verified) {
                Write-Step ("Using Python: " + ($verified | Select-Object -Last 1))
                return $candidate
            }
        } catch {
            # A broken launcher/Windows Store alias must not stop discovery.
        }
    }
    return $null
}

New-Item -ItemType Directory -Path $Work -Force | Out-Null
$venvDir = Join-Path $Root '.venv-bpv-local'
$venvPython = Join-Path $venvDir 'Scripts\python.exe'
if (!(Test-Path $venvPython)) {
    $python = Find-WorkingPython
    if (!$python) {
        throw 'No working CPython 3.11, 3.12 or 3.13 (regular build) found. Install Python 3.12 for Windows, reopen PowerShell, then start BPV Local again. The broken py launcher must not be used.'
    }
    Write-Step 'Creating a separate Python virtual environment (first run only).'
    # Recover from a previous failed creation in ONLY the dedicated virtualenv.
    # Never touch the separate .local-bpv SQLite database or backups.
    if (Test-Path $venvDir) {
        Write-Step 'Recovering the incomplete .venv-bpv-local environment.'
        Remove-Item -LiteralPath $venvDir -Recurse -Force
    }
    if ($python.Args.Count) {
        & $python.Exe $python.Args[0] -m venv $venvDir
    } else {
        & $python.Exe -m venv $venvDir
    }
    if ($LASTEXITCODE -ne 0 -or !(Test-Path $venvPython)) {
        throw 'Python virtual environment creation failed. Check Python installation and try again.'
    }
}
if (!(Test-Path $venvPython)) { throw "Python executable not found: $venvPython" }
$req = Join-Path $Root 'requirements.txt'
$reqHash = (Get-FileHash -Algorithm SHA256 $req).Hash
$marker = Join-Path $Work 'requirements.sha256'
if (!(Test-Path $marker) -or (Get-Content $marker -Raw).Trim() -ne $reqHash) {
    Write-Step 'Installing Python requirements (only first run or after requirements change).'
    & $venvPython -m pip install -r $req
    if ($LASTEXITCODE -ne 0) { throw 'Package installation failed; requirements marker was not updated.' }
    Set-Content -Path $marker -Value $reqHash -NoNewline
}

$pidFile = Join-Path $Work 'server.pid'
$owner = $null
if (Test-Path $pidFile) {
    $savedPid = 0
    if ([int]::TryParse((Get-Content $pidFile -Raw).Trim(), [ref]$savedPid)) {
        $owner = Get-CimInstance Win32_Process -Filter "ProcessId=$savedPid" -ErrorAction SilentlyContinue
        if ($owner -and $owner.CommandLine.Contains('backend.main:app') -and
                $owner.CommandLine.Contains('--port') -and
                $owner.CommandLine.Contains('8010') -and (Test-Ready)) {
            Write-Step 'BPV Local is already running; opening the app.'
            if (!$NoBrowser) { Open-App }
            exit 0
        }
    }
}
$listener = Get-NetTCPConnection -State Listen -LocalPort $Port -ErrorAction SilentlyContinue
if ($listener) {
    throw "Port $Port is already occupied. BPV will NOT terminate another program. Stop that app or check $pidFile."
}

# Local secrets / accounts are isolated. Never point this at the Railway volume.
$env:PREDICTOR_DB_PATH = Join-Path $Work 'predictor.db'
$env:PREDICTOR_PUBLIC_BASE_URL = "http://127.0.0.1:$Port"
$env:PREDICTOR_HEADLESS_ONLY = '1'
$env:PREDICTOR_SIGNUP_ENABLED = 'true'
Remove-Item Env:\RAILWAY_PROJECT_ID -ErrorAction SilentlyContinue
Remove-Item Env:\RAILWAY_VOLUME_MOUNT_PATH -ErrorAction SilentlyContinue

$stdout = Join-Path $Work 'server.stdout.log'
$stderr = Join-Path $Work 'server.stderr.log'
Write-Step "Starting BPV only on localhost port $Port."
$server = Start-Process -FilePath $venvPython -ArgumentList @(
    '-m','uvicorn','backend.main:app','--host','127.0.0.1','--port',"$Port"
) -WorkingDirectory $Root -RedirectStandardOutput $stdout -RedirectStandardError $stderr -WindowStyle Hidden -PassThru
Set-Content -Path $pidFile -Value $server.Id
$ready = $false
for ($i = 0; $i -lt 45; $i++) {
    if (Test-Ready) { $ready = $true; break }
    $server.Refresh()
    if ($server.HasExited) { break }
    Start-Sleep -Seconds 1
}
if (!$ready) {
    Write-Host 'Server did not become ready. Last log entries:' -ForegroundColor Red
    if (Test-Path $stderr) { Get-Content $stderr -Tail 25 }
    if (Test-Path $stdout) { Get-Content $stdout -Tail 20 }
    throw "Startup failed; see $Work for logs."
}
Write-Step "Ready at $Url"
Write-Host 'On first install, find the generated admin password in:'
Write-Host "  $stdout"
Write-Host "Stop safely using STOP_BPV_LOCAL.bat"
if (!$NoBrowser) { Open-App }

# Create a desktop shortcut without installing or publishing an app package.
try {
    $desktop = [Environment]::GetFolderPath('Desktop')
    $linkPath = Join-Path $desktop 'BPV Local.lnk'
    if (!(Test-Path $linkPath)) {
        $shell = New-Object -ComObject WScript.Shell
        $link = $shell.CreateShortcut($linkPath)
        $link.TargetPath = Join-Path $Root 'START_BPV_LOCAL.bat'
        $link.WorkingDirectory = $Root
        $link.Description = 'Start the local BPV app and open its dashboard'
        $chrome = Find-Chrome
        if ($chrome) { $link.IconLocation = "$chrome,0" }
        $link.Save()
        Write-Step 'BPV Local desktop shortcut created.'
    }
} catch {
    Write-Step 'Desktop shortcut was not created; launcher still works.'
}
