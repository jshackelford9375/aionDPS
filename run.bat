@echo off
echo Starting Aion DPS Meter...

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python not found!
    echo Please run setup.bat first or install Python
    pause
    exit /b 1
)

REM Launch the DPS meter
if exist "dps_meter.py" (
    python dps_meter.py
) else (
    echo Error: dps_meter.py not found!
    echo Make sure you're running this from the aionDPS folder
    pause
    exit /b 1
)
