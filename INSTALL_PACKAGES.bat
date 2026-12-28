@echo off
title Cricket Auction packages
cd /d "%~dp0"
set PY=python
where py >nul 2>nul && set PY=py -3
%PY% -m pip install -r requirements.txt
if errorlevel 1 (echo Installation failed. Check the internet connection.) else (echo Done. Start Cricket Auction again.)
pause
