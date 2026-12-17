@echo off
setlocal
cd /d "%~dp0"
python arm_replay.py --play
if errorlevel 1 pause
