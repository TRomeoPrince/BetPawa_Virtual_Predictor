@echo off
setlocal
cd /d "%~dp0"
title BPV Local - Stop
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0local\Stop-BPVLocal.ps1"
if errorlevel 1 (
  echo.
  echo BPV Local could not be stopped automatically.
  pause
  exit /b 1
)
pause
exit /b 0
