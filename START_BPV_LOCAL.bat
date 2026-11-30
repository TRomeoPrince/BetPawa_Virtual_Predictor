@echo off
setlocal
cd /d "%~dp0"
title BPV Local - Start
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0local\Start-BPVLocal.ps1"
if errorlevel 1 (
  echo.
  echo BPV Local could not start. Review the error above.
  pause
  exit /b 1
)
exit /b 0
