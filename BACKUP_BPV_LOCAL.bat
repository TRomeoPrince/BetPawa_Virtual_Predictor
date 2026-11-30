@echo off
setlocal
cd /d "%~dp0"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0local\Backup-BPVLocal.ps1"
pause
exit /b %errorlevel%
