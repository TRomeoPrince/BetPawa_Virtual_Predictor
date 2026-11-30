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

New-Item -ItemType Directory -Path $Work -Force | Out-Null
$venvPython = Join-Path $Root '.venv-bpv-local\Scripts\python.exe'
if (!(Test-Path $venvPython)) {
    Write-Step 'Creating a separate Python virtual environment (first run only).'
    $launcher = Get-Command py.exe -ErrorAction SilentlyContinue
    if ($launcher) {
        & $launcher.Source -3 -m venv (Join-Path $Root '.venv-bpv-local')
    } else {
        $launcher = Get-Command python.exe -ErrorAction SilentlyContinue
        if (!$launcher) { throw 'Python 3.11+ is required. Install Python and rerun START_BPV_LOCAL.bat.' }
        & $launcher.Source -m venv (Join-Path $Root '.venv-bpv-local')
    }
    if ($LASTEXITCODE -ne 0) { throw 'Python environment creation failed.' }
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
        if ($owner -and $owner.CommandLine -match 'uvicorn\s+backend\.main:app' -and
                $owner.CommandLine -match '--port\s+8010' -and (Test-Ready)) {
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
