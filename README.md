# Kick VODs Downloader

A simple and user-friendly command-line tool to download VODs (Videos On Demand) from Kick.com.

## 📋 Features

- 🎥 List the latest 5 VODs from any Kick channel
- ⏱️ Display VOD duration in HH:MM:SS format
- 🎬 Download VODs in multiple qualities (1080p, 720p, 480p, 360p, 160p)
- 📁 Save files with descriptive names including title and quality
- ⚡ Fast downloads using ffmpeg (direct copy, no re-encoding)
- 🎨 Beautiful emoji-enhanced user interface

## 🔧 Prerequisites

### ⚠️ IMPORTANT: FFmpeg Installation Required

**This tool requires FFmpeg to be installed on your system.** FFmpeg is a powerful multimedia framework that handles the video downloading. Without FFmpeg, this script will not work.

#### Installing FFmpeg

**macOS:**
```bash
# Using Homebrew (recommended)
brew install ffmpeg

# Verify installation
ffmpeg -version
```

**Linux (Ubuntu/Debian):**
```bash
# Update package list
sudo apt update

# Install FFmpeg
sudo apt install ffmpeg

# Verify installation
ffmpeg -version
```

**Linux (Fedora/RHEL/CentOS):**
```bash
# Install FFmpeg
sudo dnf install ffmpeg

# Verify installation
ffmpeg -version
```

**Windows:**

1. Download FFmpeg from the official website: https://ffmpeg.org/download.html
2. Choose a Windows build (recommended: gyan.dev builds)
3. Extract the downloaded archive
4. Add the `bin` folder to your system PATH:
   - Right-click on 'This PC' or 'My Computer'
   - Click 'Properties' → 'Advanced system settings'
   - Click 'Environment Variables'
   - Under 'System Variables', find and select 'Path', then click 'Edit'
   - Click 'New' and add the path to FFmpeg's `bin` folder (e.g., `C:\ffmpeg\bin`)
   - Click 'OK' on all windows
5. Restart your terminal/command prompt
6. Verify installation:
```cmd
ffmpeg -version
```

**Alternative Windows Installation (using Chocolatey):**
```cmd
# If you have Chocolatey installed
choco install ffmpeg

# Verify installation
ffmpeg -version
```

### Python 3.10 or higher

Check your Python version:
```bash
python3 --version
```

If you don't have Python 3.10+, download it from [python.org](https://www.python.org/downloads/)

## 📦 Installation

1. **Clone or download this repository**

2. **Navigate to the project directory:**
```bash
cd vodsKick
```

3. **Create a virtual environment (recommended):**
```bash
python3 -m venv venv
```

4. **Activate the virtual environment:**

**macOS/Linux:**
```bash
source venv/bin/activate
```

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate
```

**Windows (PowerShell):**
```powershell
venv\Scripts\Activate.ps1
```

5. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

## 🚀 Usage

1. **Run the script:**
```bash
python kick_vods.py
```

2. **Follow the interactive prompts:**
   - Enter the Kick channel name you want to download from
   - Select the VOD you want to download (0-4)
   - Select the desired quality (1-5)

3. **Wait for the download to complete.** The file will be saved in the current directory with a descriptive name:
   ```
   {VOD_Title}_{quality}.mp4
   ```

## 📝 Usage Example

```
==================================================
🎮 KICK VODs DOWNLOADER 🎮
==================================================

👤 Enter the Kick channel name: xQc

🎬 Showing VODs from xQc 🎬
📋 Select the VOD you want to download:
──────────────────────────────────────────────────
  0 - GAMING MARATHON STREAM ⏱️ 03:15:44
  1 - JUST CHATTING AND GAMING ⏱️ 02:45:30
  2 - VARIETY STREAM ⏱️ 04:12:15
  3 - REACT CONTENT ⏱️ 03:30:22
  4 - GAMING WITH FRIENDS ⏱️ 05:18:40
──────────────────────────────────────────────────
🎯 Select the VOD you want to download: 0
──────────────────────────────────────────────────
📺 Select the quality of the VOD you want to download:
  1 - 1080p 🔥
  2 - 720p  ⭐
  3 - 480p  ✨
  4 - 360p  💫
  5 - 160p  📱
🎨 Select the VOD quality you want to download: 1
──────────────────────────────────────────────────

⬇️  Downloading: GAMING MARATHON STREAM
📁 Output file: GAMING_MARATHON_STREAM_1080p60.mp4
🔄 Downloading... Please wait...

✅ Download completed successfully!
📂 File saved: GAMING_MARATHON_STREAM_1080p60.mp4
```

## 📚 Project Structure

```
vodsKick/
│
├── kick_vods.py          # Main script
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── venv/                # Virtual environment (generated)
```

## 🔍 Main Functions

- **`format_duration(milliseconds)`**: Converts duration from milliseconds to HH:MM:SS format
- **`clean_filename(name)`**: Cleans the VOD title to use as a valid filename
- **`get_vods(username)`**: Retrieves the VOD list and allows selection
- **`download_vod(stream_url, title, quality)`**: Downloads the selected VOD using ffmpeg

## ⚙️ Technical Details

- **No Re-encoding**: Videos are downloaded using ffmpeg's copy mode (`-c copy`), which means the stream is copied directly without re-encoding. This results in:
  - ⚡ Much faster downloads
  - 🎥 No quality loss
  - 💾 Lower CPU usage
- **Clean Filenames**: Automatically removes invalid characters from filenames
- **Filename Length**: Maximum filename length is limited to 200 characters
- **Quality Options**: Supports multiple quality presets (1080p60, 720p60, 480p30, 360p30, 160p30)

## ⚠️ Important Notes

- Make sure you have sufficient disk space before downloading long VODs
- Some VODs may be temporarily unavailable or deleted
- Respect Kick.com's terms of service when using this tool
- This tool is for personal use only

## 🛠️ Troubleshooting

### Error: "module 'ffmpeg' has no attribute 'input'"
Make sure you have installed `ffmpeg-python` and not `python-ffmpeg`:
```bash
pip uninstall python-ffmpeg
pip install ffmpeg-python
```

### Error: "ffmpeg: command not found" or "ffmpeg not recognized"
FFmpeg is not installed on your system or not in your PATH. Please follow the FFmpeg installation instructions in the Prerequisites section above.

To verify FFmpeg is properly installed:
```bash
ffmpeg -version
```

This should display FFmpeg version information. If it doesn't, FFmpeg is not properly installed or not in your system PATH.

### Error: "Connection timeout" or download fails
- Verify your internet connection
- The VOD may have been deleted or is temporarily unavailable
- Try downloading a different VOD
- Some networks may block streaming content; try a different network

### Error: "Channel name cannot be empty"
Make sure you enter a valid Kick channel name when prompted.

### Error: Invalid selection
Make sure you enter a valid number for both VOD selection (0-4) and quality selection (1-5).

## 📄 Dependencies

- **KickApi**: Python wrapper for Kick.com API
- **ffmpeg-python**: Python bindings for FFmpeg

See `requirements.txt` for specific versions.

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## 📧 Support

If you encounter any problems or have suggestions, please open an issue on the repository.

## ⚖️ Legal Disclaimer

This project is not affiliated with Kick.com. This tool is provided for educational and personal use only. Users are responsible for complying with Kick.com's terms of service and applicable laws. The developers of this tool are not responsible for any misuse or violation of terms of service.

---

**Made with ❤️ for the Kick community**
