@echo off
title Global Internships Hub
cd /d "%~dp0"
python updater.py --no-sync
echo Opening Global Internships Portal at http://127.0.0.1:8040 ...
start "" http://127.0.0.1:8040
python -m http.server 8040
pause
