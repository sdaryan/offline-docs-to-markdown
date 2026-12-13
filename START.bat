@echo off
setlocal DisableDelayedExpansion
title Offline Docs to Markdown - Console Edition
color 07
set "PYTHONUTF8=1"
set "PYTHONPATH="
set "PYTHONHOME="
py -3 -c "import sys;sys.exit(not ( (3,10) <= sys.version_info[:2] <= (3,14) ))" >nul 2>&1
if not errorlevel 1 goto usepy
python -c "import sys;sys.exit(not ( (3,10) <= sys.version_info[:2] <= (3,14) ))" >nul 2>&1
if not errorlevel 1 goto usepython
echo [ERROR] Install Python 3.10 - 3.14 from https://www.python.org/downloads/windows/
echo Enable Add Python to PATH, then run this file again.
pause
exit /b 1
:usepy
py -3 -s "%~dp0launcher.py" %*
goto finish
:usepython
python -s "%~dp0launcher.py" %*
:finish
set "result=%errorlevel%"
if not "%result%"=="0" pause
if "%result%"=="0" if not "%~1"=="" pause
exit /b %result%
