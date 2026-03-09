# Voice AI Evaluation Pipeline - PowerShell Launcher
# This script activates the virtual environment and runs main.py

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "   Voice AI Evaluation Pipeline" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# Activate virtual environment
if (Test-Path ".venv\Scripts\Activate.ps1") {
    & ".venv\Scripts\Activate.ps1"
    Write-Host "Virtual environment activated." -ForegroundColor Green
    Write-Host ""
} else {
    Write-Host "ERROR: Virtual environment not found!" -ForegroundColor Red
    Write-Host "Please run setup.ps1 first." -ForegroundColor Yellow
    exit 1
}

# Run main.py
python main.py
