# AI Chatbot - PowerShell Run Script
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "  AI Chatbot - Starting Server" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# Set Python path
$env:PYTHONPATH = $PWD

# Check if virtual environment exists
if (-not (Test-Path "venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
    Write-Host ""
}

# Activate virtual environment and install dependencies
Write-Host "Installing dependencies..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"
pip install -r requirements.txt --quiet
Write-Host ""

# Run the application
Write-Host "Starting Flask server..." -ForegroundColor Green
Write-Host "Open your browser at: http://127.0.0.1:5000" -ForegroundColor Green
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""
python frontend\app.py
