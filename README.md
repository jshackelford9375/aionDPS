# Aion DPS Meter

A real-time damage-per-second (DPS) meter for Aion that automatically captures and analyzes combat log data directly from your screen. No more manual copy-pasting!

## ✨ Features

- **🎥 Real-time Screen Capture** - Automatically reads combat text from your game window using OCR
- **📊 Live DPS Tracking** - Watch your damage per second update in real-time as you fight
- **🎯 Skill Breakdown** - See which abilities deal the most damage with detailed statistics
- **💥 Critical Hit Analysis** - Track critical hit rate and average damage
- **👾 Target Tracking** - Monitor damage distribution across different enemies
- **🖥️ User-friendly GUI** - Clean interface with auto-updating statistics
- **📋 Manual Mode** - Fallback option to paste logs manually if needed

## 🚀 Quick Start

### One-Click Installation (Windows)

**PowerShell (Recommended):**
```powershell
.\setup.ps1
```

**Command Prompt:**
```cmd
setup.bat
```

The setup script will:
- ✅ Check for Python installation
- ✅ Check for Tesseract OCR (needed for screen capture)
- ✅ Install all Python dependencies
- ✅ Offer to launch the application

### Running the DPS Meter

**PowerShell:**
```powershell
.\run.ps1
```

**Command Prompt:**
```cmd
run.bat
```

**Or manually:**
```powershell
python dps_meter.py
```

### Manual Installation

See [INSTALLATION.md](INSTALLATION.md) for detailed setup instructions.

**Quick version:**
1. Install Python 3.7+
2. Install Tesseract OCR: https://github.com/UB-Mannheim/tesseract/wiki
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   python dps_meter.py
   ```

### Using Screen Capture Mode (Recommended)

1. **Position your game** with the combat log visible
2. **Enter the screen region** coordinates in the DPS meter:
   - X, Y: Top-left corner of your combat log
   - Width, Height: Size of the combat log area
3. **Click "Test Capture"** to verify the region is correct
4. **Click "Start Monitoring"** to begin real-time tracking!

The DPS meter will now automatically:
- ✅ Read combat text from your screen
- ✅ Parse damage values and skill names  
- ✅ Calculate and display DPS in real-time
- ✅ Update statistics automatically

### Manual Mode (Alternative)

If you prefer not to use screen capture, you can still paste logs manually:
1. Copy combat text from the game
2. Paste into "Manual Log Input" text area
3. Click "Parse Log"

## 📋 What Gets Tracked

- **Total Damage** - Sum of all damage dealt
- **DPS** - Damage per second over combat duration
- **Total Hits** - Number of attacks landed
- **Critical Hits** - Number of critical strikes
- **Critical Rate** - Percentage of hits that were critical
- **Average Damage** - Mean damage per hit
- **Skill Breakdown** - Damage, hits, and crits per ability
- **Target Breakdown** - Damage distribution across enemies

## 📁 File Structure

- **`dps_meter.py`** - Main GUI with screen capture and real-time monitoring
- **`screen_capture.py`** - Screen capture and OCR text extraction
- **`combat_parser.py`** - Combat log parsing and statistics calculation
- **`example.py`** - Command-line demo (run: `python example.py`)
- **`INSTALLATION.md`** - Detailed installation instructions
- **`requirements.txt`** - Python dependencies

## 🎮 Supported Combat Log Formats

The parser recognizes:
- `Used [Skill] against [Target] and dealt X [Critical] damage.`
- `Dealt additional damage of X to [Target].`
- Numbers with/without commas (e.g., "5,490" or "5490")

## 🔧 How It Works

1. **Screen Capture** - Uses `mss` library to capture your combat log region
2. **Image Processing** - OpenCV preprocesses the image for better text recognition
3. **OCR** - Tesseract extracts text from the captured image
4. **Parsing** - Regex patterns extract damage, skills, and targets
5. **Analysis** - Statistics are calculated and DPS is updated every 0.5 seconds
6. **Display** - GUI shows real-time results with breakdown by skill

## 💡 Tips for Best Results

1. **📏 Accurate Region** - Use "Test Capture" to ensure you're capturing only the combat log
2. **🔤 Large Text** - Increase your game's UI scale for better OCR accuracy
3. **🎨 Clean Background** - OCR works best with text on solid backgrounds
4. **⚡ Performance** - Smaller capture region = faster processing
5. **🔄 Reset Between Fights** - Click "Reset Stats" for per-encounter tracking

## 🛠️ Troubleshooting

**OCR not working?**
- See [INSTALLATION.md](INSTALLATION.md) for Tesseract setup
- Use "Test Capture" to verify the region captures combat text
- Check `test_capture.png` to see what's being captured

**Text not recognized?**
- Adjust screen region to capture only text (no backgrounds/images)
- Increase game UI scale
- Modify preprocessing in `screen_capture.py`

**No dependencies?**
- Use manual mode - just paste logs and click "Parse Log"
- No OCR required for manual mode!

## 🎯 Advanced Usage

### Command-Line Example
```bash
python example.py
```

### Using the Parser Directly
```python
from combat_parser import CombatLogParser

parser = CombatLogParser()
parser.parse_lines([
    "Used Pyroclasm against Enemy and dealt 5,490 [Critical] damage.",
])

summary = parser.get_summary()
print(f"DPS: {summary['dps']:.1f}")
```

## 🤝 Contributing

Contributions welcome! Open issues or submit pull requests.

## 📜 License

Open source for personal use.

## 🎮 Future Features

- ⏱️ Combat session history and replay
- 📊 Export to CSV/JSON
- 📈 Performance graphs and charts
- 🔔 DPS milestone alerts
- 🎯 Fight-by-fight comparison

---

**Note**: Third-party tool, not affiliated with NCSOFT or Aion.

## 💬 FAQ

**Q: Does this violate the game's terms of service?**  
A: This tool only reads text from your screen - it doesn't modify game files or memory. Similar to recording gameplay.

**Q: Will this slow down my game?**  
A: No, screen capture runs independently and doesn't interact with the game process.

**Q: Can I use this on multiple monitors?**  
A: Yes! Just adjust the X,Y coordinates to your combat log location on any monitor.

**Q: The DPS seems low, is it accurate?**  
A: DPS is calculated from first to last attack. Reset between encounters for accurate per-fight stats.