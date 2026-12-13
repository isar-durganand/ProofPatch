@echo off
cd /d "%~dp0"
if exist ".playwright-local\playwright" set "PYTHONPATH=%CD%\.playwright-local"
python repair.py
if errorlevel 1 (
 echo No new verified repair. Check the output above.
 pause
 exit /b 1
)
start "" "runs\repair\repair.html"
