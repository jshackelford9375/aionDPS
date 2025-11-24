# Aion DPS Meter - Installation and Setup Script
# This script will install all dependencies and launch the DPS meter

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Aion DPS Meter - Setup Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check Python installation
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found!" -ForegroundColor Red
    Write-Host "Please install Python 3.7+ from https://www.python.org/downloads/" -ForegroundColor Red
    Write-Host "Make sure to check 'Add Python to PATH' during installation" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if Tesseract is installed
Write-Host ""
Write-Host "Checking Tesseract OCR installation..." -ForegroundColor Yellow
$tesseractPath = "C:\Program Files\Tesseract-OCR\tesseract.exe"
$tesseractInstalled = Test-Path $tesseractPath

if ($tesseractInstalled) {
    Write-Host "✓ Tesseract OCR found" -ForegroundColor Green
} else {
    Write-Host "✗ Tesseract OCR not found" -ForegroundColor Red
    Write-Host ""
    Write-Host "Tesseract is required for screen capture mode." -ForegroundColor Yellow
    Write-Host "Would you like to download Tesseract installer now? (Y/N)" -ForegroundColor Yellow
    $response = Read-Host
    
    if ($response -eq 'Y' -or $response -eq 'y') {
        Write-Host "Opening Tesseract download page..." -ForegroundColor Cyan
        Start-Process "https://github.com/UB-Mannheim/tesseract/wiki"
        Write-Host ""
        Write-Host "Please:" -ForegroundColor Yellow
        Write-Host "  1. Download the latest Windows installer" -ForegroundColor White
        Write-Host "  2. Install to default location: C:\Program Files\Tesseract-OCR" -ForegroundColor White
        Write-Host "  3. Run this script again after installation" -ForegroundColor White
        Write-Host ""
        Read-Host "Press Enter to exit"
        exit 0
    } else {
        Write-Host ""
        Write-Host "Note: You can still use manual mode without Tesseract!" -ForegroundColor Cyan
        Write-Host "Continuing installation..." -ForegroundColor Yellow
    }
}

# Install Python dependencies
Write-Host ""
Write-Host "Installing Python dependencies..." -ForegroundColor Yellow

if (Test-Path "requirements.txt") {
    try {
        Write-Host "Running: pip install -r requirements.txt" -ForegroundColor Cyan
        python -m pip install --upgrade pip | Out-Null
        python -m pip install -r requirements.txt
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✓ Dependencies installed successfully" -ForegroundColor Green
        } else {
            Write-Host "⚠ Some dependencies may not have installed correctly" -ForegroundColor Yellow
        }
    } catch {
        Write-Host "✗ Error installing dependencies: $_" -ForegroundColor Red
        Write-Host "You can try manually: pip install -r requirements.txt" -ForegroundColor Yellow
    }
} else {
    Write-Host "✗ requirements.txt not found" -ForegroundColor Red
}

# Setup complete
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Ask if user wants to launch now
Write-Host "Would you like to launch the DPS Meter now? (Y/N)" -ForegroundColor Yellow
$launch = Read-Host

if ($launch -eq 'Y' -or $launch -eq 'y') {
    Write-Host ""
    Write-Host "Launching Aion DPS Meter..." -ForegroundColor Cyan
    Write-Host ""
    
    if (Test-Path "dps_meter.py") {
        python dps_meter.py
    } else {
        Write-Host "✗ dps_meter.py not found!" -ForegroundColor Red
    }
} else {
    Write-Host ""
    Write-Host "To launch later, run:" -ForegroundColor Cyan
    Write-Host "  python dps_meter.py" -ForegroundColor White
    Write-Host ""
}

Write-Host "Tip: For screen capture mode, you'll need Tesseract OCR installed!" -ForegroundColor Yellow
Write-Host ""
