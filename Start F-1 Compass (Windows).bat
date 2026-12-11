@echo off
rem F-1 Compass for Windows: double-click this file.
rem The first time, it installs uv (a small, standard Python installer) and the app's few packages,
rem about 1-2 minutes. Everything goes in uv's own cache, not in this folder, and nothing else changes.

cd /d "%~dp0"
set "PATH=%USERPROFILE%\.local\bin;%PATH%"

where uv >nul 2>nul
if errorlevel 1 (
    echo First run: installing uv...
    powershell -NoProfile -ExecutionPolicy ByPass -Command "irm https://astral.sh/uv/install.ps1 | iex"
    if errorlevel 1 (
        echo Couldn't install uv. Check the internet connection and try again.
        pause
        exit /b 1
    )
)

echo Starting F-1 Compass ^(the first time takes a minute or two^)...
set "UV_PYTHON_PREFERENCE=only-managed"
set "RUN=uv run --no-project --python 3.12 --with-requirements requirements.txt"

rem If an earlier install was interrupted, some package files can be missing: check, and reinstall if so.
%RUN% python -c "import streamlit, openai, pypdf, numpy, dotenv" >nul 2>nul
if errorlevel 1 (
    echo Repairing the installed packages ^(one minute^)...
    uv cache clean >nul 2>nul
)
%RUN% python launch.py
if errorlevel 1 (
    echo.
    echo Something went wrong. Take a screenshot of this window and send it to your team.
    pause
)
