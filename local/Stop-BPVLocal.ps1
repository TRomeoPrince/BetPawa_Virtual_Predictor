$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
$root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$pidFile = Join-Path $root '.local-bpv\server.pid'
if (!(Test-Path $pidFile)) {
    Write-Host 'No BPV Local process ID is saved. Nothing to stop.'
    exit 0
}
$processId = 0
if (![int]::TryParse((Get-Content $pidFile -Raw).Trim(), [ref]$processId)) {
    throw 'Saved process ID is malformed. Refusing to terminate any process.'
}
$proc = Get-CimInstance Win32_Process -Filter "ProcessId=$processId" -ErrorAction SilentlyContinue
if (!$proc) {
    Remove-Item $pidFile -Force
    Write-Host 'BPV Local is no longer running.'
    exit 0
}
$line = [string]$proc.CommandLine
if (!$line.Contains('backend.main:app') -or !$line.Contains('--port') -or !$line.Contains('8010')) {
    throw "PID $processId is not clearly the BPV localhost server. No process was terminated."
}
Stop-Process -Id $processId -ErrorAction Stop
Remove-Item $pidFile -Force
Write-Host 'Stopped the saved BPV Local server. No other application was terminated.'
