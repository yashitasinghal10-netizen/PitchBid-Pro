@echo off
title Cricket Auction
cd /d "%~dp0"
set PY=
where py >nul 2>nul && set PY=py -3
if not defined PY (where python >nul 2>nul && set PY=python)
if not defined PY goto nopython
%PY% -c "import sys; sys.exit(sys.version_info < (3,10))" >nul 2>nul
if errorlevel 1 goto nopython
%PY% main.py
if errorlevel 1 pause
exit /b
:nopython
echo Cricket Auction needs Python 3.10 or newer.
echo Download it from https://www.python.org/downloads/ and tick "Add python.exe to PATH".
pause
