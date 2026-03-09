@echo off
REM Voice AI Evaluation Pipeline - Streamlit UI Launcher

echo.
echo ============================================================
echo Voice AI Evaluation Pipeline - Web Interface
echo ============================================================
echo.

REM Check if virtual environment exists
if exist ".venv\Scripts\activate.bat" (
    echo [OK] Virtual environment found
    call .venv\Scripts\activate.bat
    
    echo.
    echo ============================================================
    echo Starting Streamlit UI...
    echo ============================================================
    echo.
    echo The web interface will open in your browser automatically.
    echo If not, navigate to: http://localhost:8501
    echo.
    echo Press Ctrl+C to stop the server
    echo.
    
    streamlit run app.py
) else (
    echo [ERROR] Virtual environment not found
    echo.
    echo Please create the virtual environment first:
    echo   python -m venv .venv
    echo   .venv\Scripts\activate.bat
    echo   pip install -r requirements.txt
    echo.
    pause
    exit /b 1
)
