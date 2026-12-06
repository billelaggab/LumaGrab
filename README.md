# 🎯 LumaGrab

> **"Grab the Light. Keep the Moment."**

<p align="center">
  <b>Desktop application for downloading videos and audio</b> • Built on <b>yt-dlp</b>, <b>ffmpeg</b> and <b>PySide6</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" alt="Python"/>
  <img src="https://img.shields.io/badge/PySide6-6.6+-green?style=for-the-badge&logo=qt" alt="PySide6"/>
  <img src="https://img.shields.io/badge/yt--dlp-latest-orange?style=for-the-badge" alt="yt-dlp"/>
  <img src="https://img.shields.io/badge/ffmpeg-supported-red?style=for-the-badge&logo=ffmpeg" alt="ffmpeg"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="License"/>
  <img src="https://img.shields.io/badge/Tests-101%20passing-brightgreen?style=for-the-badge" alt="Tests"/>
</p>

<p align="center">
  <img src="docs/Images/Home_EN.PNG" alt="LumaGrab Home Screen (English)" width="800"/>
  <br/>
  <em>LumaGrab — Home Screen (English, Light Theme)</em>
</p>

---

## ✨ What is LumaGrab?

A simple and reliable desktop application for downloading video and audio content from platforms supported by `yt-dlp` such as YouTube, Instagram, TikTok, and others. Uses `yt-dlp` as a Python library (not as a CLI command), and `ffmpeg` for media processing (merging, audio extraction, subtitles, etc.).

---

## 🚀 Main Features

### 📥 Download

| Feature | Description |
|---------|-------------|
| 🎬 Single Video / Playlist | Download one video or full playlist with selective item selection |
| 🔗 Multiple URLs | Paste several URLs at once |
| 🌐 Direct Link | Download direct links with `Range` support and `.part` resume |
| 🖱️ Drag & Drop | Drag URLs and drop them onto the window |
| 📋 Clipboard Monitor | Detect links from clipboard with preview window before adding |
| 🖼️ Thumbnails | Lazy loading thumbnail display with cache |
| 📁 Save Folder | Choose global or per-task save folder |
| 🔄 Prevent Duplicates | Use `download_archive` to avoid re-downloading |

### 🎚️ Quality & Format

| Option | Supported Values |
|--------|------------------|
| 📊 Quality | Best / 4K / 1440p / 1080p / 720p / 480p / 360p / Audio only |
| 🎞️ Frame Rate | Original / 24 / 30 / 60 (stream selection without re-encoding) |
| 📦 Container | MP4 / MKV |
| 🎵 Audio Extraction | MP3 / M4A / WAV / FLAC |
| 🏷️ Metadata | Embed thumbnail and metadata |
| 💬 Subtitles | `.srt` / `.vtt` (manual and automatic) |

### ⚡ Download Management

| Feature | Details |
|---------|---------|
| ⏱️ Concurrent Downloads | User-defined active count, rest queued |
| 🚀 Speed Limit | Divided among active downloads |
| 🔁 Resume | Resume interrupted downloads from where they stopped |
| 🔄 Auto Retry | Automatic (default 3 attempts) |
| ⏸️ Control | Pause / Resume / Cancel / Manual Retry |
| 🗑️ Clear Completed | One button to clear all completed |
| 💾 Queue Persistence | Restore queue after shutdown or crash |
| 📂 Open File | Open file or folder after completion |

### 🎨 Interface

| Feature | Details |
|---------|---------|
| 🌐 Bilingual | English LTR / Arabic RTL with instant switching |
| 🌗 Themes | Light / Dark / System |
| 🔔 Notifications | Desktop notification and sound on completion |
| 📱 System Tray | Minimize to system tray icon |
| 📚 History | Download history with search |

### 🔧 Advanced

| Feature | Details |
|---------|---------|
| 🍪 Cookies | `cookies.txt` file or from browser |
| 🌍 Proxy | Proxy support |
| 📝 Filename Template | Custom filename template |
| 🔄 yt-dlp Updater | Update from within the app without reinstallation |
| 🔌 Shutdown | Optional shutdown when done |

---

## 🛠️ Technologies Used

| Layer | Technology | Icon |
|-------|------------|------|
| Language | Python 3.10+ | 🐍 |
| UI | PySide6 (Qt 6) | 🎨 |
| Download Engine | yt-dlp (Python library) | ⬇️ |
| Media Processing | ffmpeg (external) | 🎬 |
| Storage | SQLite + JSON | 💾 |
| Audio Tagging | mutagen | 🎵 |
| Direct HTTP | requests | 🌐 |
| Notifications | QSystemTrayIcon + QSoundEffect | 🔔 |

---

## 📋 Requirements

| Component | Version |
|-----------|---------|
| Python | 3.10 or newer |
| PySide6 | 6.6 or newer |
| yt-dlp | 2025.1.1 or newer |
| ffmpeg | Auto-installed offline from `files/` using bundled `7zr`; PATH or `assets/bin/` also supported |

---

## 📦 Installation & Usage

### Windows (prebuilt)

Download `LumaGrab-0.1.1-win64.zip` from [Releases](https://github.com/billelaggab/lumagrab/releases), extract it anywhere, and run `LumaGrab.exe`. Python and FFmpeg are **not** required on the target machine; FFmpeg is prepared automatically on first launch.

### From Source (Development)

```bash
# Navigate to project directory
cd LumaGrab

# Create virtual environment
python -m venv .venv

# Activate environment (Windows)
.\.venv\Scripts\Activate.ps1
# or on Linux/macOS:
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

> **FFmpeg — automatic & offline:** no manual copying and no extra installation is needed. On first launch LumaGrab extracts the bundled `files/ffmpeg-git-essentials.7z` into the user data folder (`%LOCALAPPDATA%\...\bin` or `./data/bin` in portable mode) using the bundled `assets/bin/7zr.exe`. Downloading an official build is only a last-resort fallback. You can also place `ffmpeg.exe`/`ffprobe.exe` in `assets/bin/`.

### Portable Mode

Create an empty file named `portable.flag` in the project root to save data in `./data/` instead of `%APPDATA%/LumaGrab/`.

---

## 🧪 Testing

The project includes **101 unit tests** covering all layers:

```bash
# Run all tests
python -m pytest tests/ -v

# Run with coverage
pip install pytest-cov
python -m pytest tests/ --cov=app --cov-report=html
```

---

## 📁 Project Structure

```
LumaGrab/
├── 📄 main.py                    # Application entry point
├── 📄 README.md                  # This file (English)
├── 📄 README.ar.md               # Arabic documentation
├── 📄 LICENSE                    # MIT License
├── 📄 pyproject.toml             # Project settings
├── 📄 requirements.txt           # Python dependencies
├── 📄 portable.flag              # Optional: enable Portable mode
│
├── 📁 app/                       # Application code
│   ├── 📁 core/                  # Core engines and logic
│   ├── 📁 models/                # Data models
│   ├── 📁 ui/                    # User interface
│   ├── 📁 i18n/                  # Translation (English / Arabic)
│   └── 📁 utils/                 # Helper utilities
│
├── 📁 assets/                    # Icons, fonts, sounds, ffmpeg
├── 📁 tests/                     # 101 unit tests
├── 📁 docs/                      # Architectural documentation (14 files)
├── 📁 build/                     # Packaging output
└── 📁 files/                     # yt-dlp + ffmpeg binaries
```

---

## 🗺️ Roadmap

| Phase | Name | Status | Content |
|-------|------|--------|---------|
| 1️⃣ | Core | ✅ Complete | Engine + single URL download + simple UI |
| 2️⃣ | Queue | ✅ Complete | Concurrency + resume + retries + settings |
| 3️⃣ | Content | ✅ Complete | Playlists + thumbnails + clipboard + drag & drop |
| 4️⃣ | Experience | ✅ Complete | Languages + RTL + themes + history + notifications |
| 5️⃣ | Release | ✅ Complete | Updater + packaging + Portable + tests |

---

## 🤝 Contributing

Contributions are welcome! Please read the documentation in the `docs/` folder before contributing:

- 📖 `02-architecture.md` — Architecture flow
- 📖 `03-project-structure.md` — Folder structure
- 📖 `10-testing.md` — Testing strategy

---

## 📄 License

This project is licensed under the **MIT License**. See the `LICENSE` file for details.

---

## ⚖️ Legal Notice

> ⚠️ LumaGrab is designed to download content you own rights to or have permission to download. The application does not support DRM cracking or bypassing logins or paid subscriptions. The user is responsible for complying with platform Terms of Service and applicable copyright laws in their country.

---

<p align="center">
  <b>Made with ❤️ by Billel Aggab</b> • 2026
</p>

<p align="center">
  <a href="https://github.com/billelaggab/lumagrab">⭐ GitHub</a> •
  <a href="https://github.com/billelaggab/lumagrab/releases">📦 Releases</a> •
  <a href="https://github.com/billelaggab/lumagrab/issues">🐛 Issues</a>
</p>