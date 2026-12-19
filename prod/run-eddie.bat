@echo off
rem Eddy's Encoder - Deck Host window (needs ROM DECK / rom-deck-surface)
cd /d "%~dp0"
python run-in-deck-host.py %*
