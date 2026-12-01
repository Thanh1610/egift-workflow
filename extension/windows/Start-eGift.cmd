@echo off
cd /d "%~dp0"
if exist ".egift-venv\Scripts\python.exe" (
  set "PATH=%~dp0.egift-venv\Scripts;%PATH%"
)
where python.exe >nul 2>nul
if errorlevel 1 (
  echo Install Python 3.11 or later and add it to PATH.
  pause
  exit /b 1
)
where codex.exe >nul 2>nul
if errorlevel 1 (
  echo Install Codex CLI and run codex login before running eGift Studio.
  pause
  exit /b 1
)
python.exe extension\runner.py
if errorlevel 1 pause
