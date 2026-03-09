@echo off
REM Voice AI Evaluation Pipeline - Windows Launcher
REM This script activates the virtual environment and runs main.py

echo ============================================================
echo   Voice AI Evaluation Pipeline
echo ============================================================
echo.

REM Activate virtual environment
if exist ".venv\Scripts\activate.bat" (
    call .venv\Scripts\activate.bat
    echo Virtual environment activated.
    echo.
) else (
    echo ERROR: Virtual environment not found!
    echo Please run setup.ps1 first.
    exit /b 1
)

REM Run main.py
python main.py

REM Keep window open if run by double-clicking
pause
