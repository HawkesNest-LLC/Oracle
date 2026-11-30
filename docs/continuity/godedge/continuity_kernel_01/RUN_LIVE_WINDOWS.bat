@echo off
setlocal
REM First-Wake local read-only UI, needs Python 3 and an internet connection.
REM Never silently substitutes an old snapshot when live GitHub is unreachable.
cd /d "%~dp0"
if not exist state mkdir state
where py >nul 2>nul
if %ERRORLEVEL% EQU 0 (
  set "PYCMD=py -3"
) else (
  set "PYCMD=python"
)
%PYCMD% real_wake.py --db state\continuity.sqlite run --output state\reports
if %ERRORLEVEL% NEQ 0 (
  echo GitHub read failed. No fresh status was recorded.
  pause
  exit /b 1
)
echo Read-only local page: http://127.0.0.1:8791
start "" "http://127.0.0.1:8791"
%PYCMD% real_wake.py --db state\continuity.sqlite serve --port 8791
