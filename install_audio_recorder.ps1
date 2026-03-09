# Install Audio Recording Feature for Voice AI Evaluation Pipeline
# This script installs the audio-recorder-streamlit package

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Voice AI - Audio Recorder Installation" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "Installing audio-recorder-streamlit package..." -ForegroundColor Yellow
pip install audio-recorder-streamlit

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "Installation Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "You can now use the real-time recording feature in the app!" -ForegroundColor Green
Write-Host "Run the app with: streamlit run app.py" -ForegroundColor Cyan
Write-Host ""
