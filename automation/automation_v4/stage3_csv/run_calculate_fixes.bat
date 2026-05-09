@echo off
echo Running Calculate Agent Fixes...
cd /d "%~dp0"
python apply_calculate_fixes.py
echo.
echo Done. Press any key...
pause > nul
