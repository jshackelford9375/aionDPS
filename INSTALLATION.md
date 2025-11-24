# Installation Guide for Aion DPS Meter

This guide will help you set up the DPS meter with screen capture capabilities.

## Prerequisites

- **Python 3.7 or higher** - [Download Python](https://www.python.org/downloads/)
- **Tesseract OCR** - Required for reading text from the screen

## Step 1: Install Python Dependencies

Open a terminal (PowerShell or Command Prompt) in the project directory and run:

```bash
pip install -r requirements.txt
```

This will install:
- `pillow` - Image processing
- `mss` - Fast screen capture
- `pytesseract` - OCR (text recognition)
- `opencv-python` - Image preprocessing

## Step 2: Install Tesseract OCR

Tesseract is the OCR engine that reads text from your screen.

### Windows Installation:

1. **Download the Tesseract installer**:
   - Go to: https://github.com/UB-Mannheim/tesseract/wiki
   - Download the latest Windows installer (e.g., `tesseract-ocr-w64-setup-5.3.3.exe`)

2. **Run the installer**:
   - Install to the default location: `C:\Program Files\Tesseract-OCR`
   - Make sure to select "Add to PATH" during installation

3. **Verify installation**:
   ```bash
   tesseract --version
   ```
   
   If this doesn't work, you may need to add Tesseract to your PATH manually:
   - Add `C:\Program Files\Tesseract-OCR` to your system PATH environment variable
   - Or set it in Python by adding this to the top of `screen_capture.py`:
     ```python
     pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
     ```

## Step 3: Run the DPS Meter

```bash
python dps_meter.py
```

## Step 4: Configure Screen Capture

1. **Launch your game** and position the combat log window where you want it

2. **Find the combat log coordinates**:
   - The combat log region is defined by X, Y position and Width, Height
   - Start with approximate values (e.g., X: 100, Y: 100, Width: 600, Height: 400)
   - You can find exact coordinates using Windows Snipping Tool or similar

3. **Test the capture**:
   - Enter your coordinates in the DPS meter
   - Click "Test Capture"
   - Check the saved `test_capture.png` to see if it captured the right area
   - Adjust coordinates as needed

4. **Start monitoring**:
   - Once the region is correct, click "Start Monitoring"
   - The DPS meter will now automatically track combat in real-time!

## Troubleshooting

### "Import could not be resolved" errors
- Make sure you ran `pip install -r requirements.txt`
- Try: `python -m pip install -r requirements.txt`

### Tesseract not found
- Verify Tesseract is installed: `tesseract --version`
- Add Tesseract to PATH or set `pytesseract.pytesseract.tesseract_cmd` manually

### OCR not reading text correctly
- Adjust the region to capture only the combat log (no background images)
- Try different preprocessing parameters in `screen_capture.py`
- Ensure the combat log text is large enough and has good contrast
- Consider increasing your game's UI scale if text is too small

### Screen capture is slow
- Reduce the capture region size to only include the combat log
- Increase `capture_interval` in `screen_capture.py` (default: 0.5 seconds)

### No text detected
- Make sure the combat log is visible and not covered by other windows
- Check `test_capture.png` to see what's being captured
- Ensure there's actual combat text in the log when testing

## Tips for Best Results

1. **Use a solid background**: The OCR works best when combat text is on a consistent background
2. **Increase UI scale**: Larger text = better OCR accuracy
3. **Position carefully**: Capture only the combat log area, exclude borders/decorations
4. **Test first**: Always use "Test Capture" before starting monitoring
5. **Adjust threshold**: If OCR isn't working, you may need to tweak the preprocessing in `screen_capture.py`

## Manual Mode (Fallback)

If screen capture isn't working, you can still use manual mode:
1. Copy combat text from the game
2. Paste into the "Manual Log Input" text area
3. Click "Parse Log"

This works without any OCR installation!
