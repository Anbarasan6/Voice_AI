# Voice AI Evaluation Pipeline - Setup Script
# Run this script to set up the environment (PowerShell)

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "   Voice AI Evaluation Pipeline - Setup Script" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# Check Python version
Write-Host "Checking Python version..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
Write-Host "  $pythonVersion" -ForegroundColor Green

# Create virtual environment
Write-Host "`nCreating virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "  Virtual environment already exists" -ForegroundColor Green
} else {
    python -m venv venv
    Write-Host "  Virtual environment created" -ForegroundColor Green
}

# Activate virtual environment
Write-Host "`nActivating virtual environment..." -ForegroundColor Yellow
& "venv\Scripts\Activate.ps1"

# Upgrade pip
Write-Host "`nUpgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip

# Install dependencies
Write-Host "`nInstalling dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt

Write-Host "`nVerifying installation..." -ForegroundColor Yellow
python -c "import whisper; import torch; import jiwer; import sentence_transformers; print('  All packages installed successfully!')"

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "   Setup Complete!" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "  1. Install Ollama from https://ollama.ai" -ForegroundColor White
Write-Host "  2. Run: ollama pull llama3" -ForegroundColor White
Write-Host "  3. Start Ollama: ollama serve" -ForegroundColor White
Write-Host "  4. Add audio files to data/audio/" -ForegroundColor White
Write-Host "  5. Update data/references.json" -ForegroundColor White
Write-Host "  6. Run: python main.py" -ForegroundColor White
Write-Host ""
Write-Host "For more details, see README.md or QUICKSTART.md" -ForegroundColor Cyan
Write-Host ""
