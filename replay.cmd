@echo off
cd /d "%~dp0"
if exist ".playwright-local\playwright" set "PYTHONPATH=%CD%\.playwright-local"
python reproduce.py %*
if errorlevel 1 (
 echo Replay failed. See README.md for setup.
 pause
 exit /b 1
)
start "" "runs\latest\replay.html"
