# Quick Launch Script for Aion DPS Meter
# Simply double-click this file to run the DPS meter

Write-Host "Starting Aion DPS Meter..." -ForegroundColor Cyan

# Check if Python is available
try {
    python --version | Out-Null
} catch {
    Write-Host "Error: Python not found!" -ForegroundColor Red
    Write-Host "Please run setup.ps1 first or install Python" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Launch the DPS meter
if (Test-Path "dps_meter.py") {
    python dps_meter.py
} else {
    Write-Host "Error: dps_meter.py not found!" -ForegroundColor Red
    Write-Host "Make sure you're running this from the aionDPS folder" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}
