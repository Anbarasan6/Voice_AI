# Voice AI Evaluation Pipeline - Streamlit UI Launcher
# Activate virtual environment and launch Streamlit app

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "Voice AI Evaluation Pipeline - Web Interface" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# Check if virtual environment exists
$venvPath = ".venv\Scripts\Activate.ps1"
if (Test-Path $venvPath) {
    Write-Host "[OK] Virtual environment found" -ForegroundColor Green
    
    # Activate virtual environment
    & $venvPath
    
    # Check Ollama
    Write-Host ""
    Write-Host "Checking Ollama service..." -ForegroundColor Yellow
    try {
        $response = Invoke-WebRequest -Uri "http://localhost:11434/api/tags" -Method GET -UseBasicParsing -TimeoutSec 2 -ErrorAction Stop
        Write-Host "[OK] Ollama is running" -ForegroundColor Green
    } catch {
        Write-Host "[WARNING] Ollama is not running!" -ForegroundColor Red
        Write-Host "Please start Ollama first:" -ForegroundColor Yellow
        Write-Host "  ollama serve" -ForegroundColor White
        Write-Host ""
        $continue = Read-Host "Continue anyway? (y/N)"
        if ($continue -ne "y") {
            exit 1
        }
    }
    
    Write-Host ""
    Write-Host "============================================================" -ForegroundColor Cyan
    Write-Host "Starting Streamlit UI..." -ForegroundColor Green
    Write-Host "============================================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "The web interface will open in your browser automatically." -ForegroundColor Yellow
    Write-Host "If not, navigate to: http://localhost:8501" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Cyan
    Write-Host ""
    
    # Launch Streamlit
    streamlit run app.py
    
} else {
    Write-Host "[ERROR] Virtual environment not found" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please create the virtual environment first:" -ForegroundColor Yellow
    Write-Host "  python -m venv .venv" -ForegroundColor White
    Write-Host "  .\.venv\Scripts\Activate.ps1" -ForegroundColor White
    Write-Host "  pip install -r requirements.txt" -ForegroundColor White
    Write-Host ""
    exit 1
}
