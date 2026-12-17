@echo off
setlocal
set "ORACLE_HOME=%LOCALAPPDATA%\OracleConvergence"
if not exist "%ORACLE_HOME%" mkdir "%ORACLE_HOME%"
py -3 "%~dp0oracle.py" --db "%ORACLE_HOME%\state.db" init || exit /b 1
py -3 "%~dp0oracle.py" --db "%ORACLE_HOME%\state.db" seed || exit /b 1
py -3 "%~dp0oracle.py" --db "%ORACLE_HOME%\state.db" tasks
