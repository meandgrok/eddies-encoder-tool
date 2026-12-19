@echo off
rem Eddy's Encoder - standalone browser mode (Windows)
cd /d "%~dp0"
python run-standalone.py %*
if errorlevel 1 pause
