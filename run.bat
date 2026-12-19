@echo off
rem Eddy's Encoder (CO.TOY-004-EEE) - Deck Host window (needs ROM DECK / rom-deck-surface)
cd /d "%~dp0prod"
python run-in-deck-host.py %*
if errorlevel 1 pause
