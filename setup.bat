@echo off
echo ========================================
echo   Aion DPS Meter - Setup Script
echo ========================================
echo.

REM Check Python installation
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found!
    echo Please install Python 3.7+ from https://www.python.org/downloads/
    echo Make sure to check 'Add Python to PATH' during installation
    pause
    exit /b 1
)
echo [OK] Python found

REM Check Tesseract installation
echo.
echo Checking Tesseract OCR installation...
if exist "C:\Program Files\Tesseract-OCR\tesseract.exe" (
    echo [OK] Tesseract OCR found
) else (
    echo [WARNING] Tesseract OCR not found
    echo.
    echo Tesseract is required for screen capture mode.
    echo Download from: https://github.com/UB-Mannheim/tesseract/wiki
    echo.
    echo You can still use manual mode without Tesseract!
    echo.
)

REM Install dependencies
echo.
echo Installing Python dependencies...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

if errorlevel 1 (
    echo [WARNING] Some dependencies may not have installed correctly
) else (
    echo [OK] Dependencies installed successfully
)

REM Setup complete
echo.
echo ========================================
echo   Setup Complete!
echo ========================================
echo.

REM Ask to launch
set /p launch="Would you like to launch the DPS Meter now? (Y/N): "
if /i "%launch%"=="Y" (
    echo.
    echo Launching Aion DPS Meter...
    python dps_meter.py
) else (
    echo.
    echo To launch later, run: python dps_meter.py
    echo.
    pause
)
