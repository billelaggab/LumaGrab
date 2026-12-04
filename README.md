# LumaGrab

> **"Grab the Light. Keep the Moment."**

Desktop application for downloading videos and audio from platforms supported via `yt-dlp`, with media processing via `ffmpeg`. Features a bilingual interface (English LTR / Arabic RTL), Light/Dark/System themes, and advanced download queue management.

---

## What is LumaGrab?

A simple and reliable desktop application for downloading video and audio content from platforms supported by `yt-dlp` such as YouTube, Instagram, TikTok, and others. Uses `yt-dlp` as a Python library (not as a CLI command), and `ffmpeg` for media processing (merging, audio extraction, subtitles, etc.).

---

## Project Status

| Phase | Name | Content | Status |
|---|---|---|---|
| 1 | Core | Engine + single URL download + simple UI | ✅ Complete |
| 2 | Queue | Concurrency + resume + retries + settings + queue persistence | ✅ Complete |
| 3 | Content | Playlists + thumbnails + clipboard + drag & drop + qualities + audio + subtitles | ✅ Complete |
| 4 | Experience | Languages + RTL + themes + history + notifications + tray | ✅ Complete |
| 5 | Release | Updater + packaging + Portable + comprehensive tests | ✅ Complete |

---

## Features

### Download
- ✅ Individual video or full playlist, with selective item selection
- ✅ Paste multiple URLs at once
- ✅ Direct Link via independent HTTP engine with Range/.part resume support
- ✅ Drag and drop URLs onto the window
- ✅ Clipboard link detection with preview window before adding
- ✅ Thumbnail display (lazy loading with cache)
- ✅ Choose save folder, global and per-task
- ✅ Prevent duplicates (`download_archive`)

### Quality and Format
- ✅ Quality: Best / 4K / 1440p / 1080p / 720p / 480p / 360p / Audio only
- ✅ Frame rate: Original / 24 / 30 / 60 (stream selection without re-encoding)
- ✅ Optional actual FPS conversion (slow, with warning)
- ✅ Container: MP4 / MKV
- ✅ Audio extraction: MP3 / M4A / WAV / FLAC
- ✅ Embed thumbnail and metadata
- ✅ Subtitles: `.srt` / `.vtt`, manual and automatic

### Download Management
- ✅ User-defined concurrent downloads, rest queued
- ✅ Speed limit (divided among active downloads)
- ✅ Resume interrupted downloads
- ✅ Automatic retry (default 3)
- ✅ Pause / Resume / Cancel / Manual retry
- ✅ Clear completed with one button
- ✅ Save queue and restore after shutdown or crash
- ✅ Open file / Open folder after completion

### Interface
- ✅ English LTR and Arabic RTL with instant switching (no restart required)
- ✅ Themes: Light / Dark / System
- ✅ Desktop notification and sound on completion
- ✅ Minimize to system tray
- ✅ Download history with search

### Advanced
- ✅ Cookies (`cookies.txt` or from browser)
- ✅ Proxy
- ✅ Custom filename template
- ✅ yt-dlp auto-update from within the app
- ✅ Shutdown when done (optional)

---

## Technologies Used

| Layer | Technology |
|---|---|
| Language | Python 3.10+ |
| UI | PySide6 (Qt 6) |
| Download Engine | yt-dlp (Python library) |
| Media Processing | ffmpeg (external executable) |
| Storage | SQLite (history + queue) + JSON (settings) |
| Audio Tagging | mutagen |
| Direct HTTP | requests |
| Notifications | QSystemTrayIcon + QSoundEffect |

---

## Requirements

| Component | Version |
|---|---|
| Python | 3.10 or newer |
| PySide6 | 6.6 or newer |
| yt-dlp | 2025.1.1 or newer |
| ffmpeg | External executable (in PATH or `assets/bin/`) |

---

## Installation and Usage

### From Source (Development)

```bash
# Navigate to project directory
cd LumaGrab

# Create virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1   # Windows
# or: source .venv/bin/activate  # Linux/macOS

# Install requirements
pip install -r requirements.txt

# Run application
python main.py
```

### Running Tests

The project includes **75 unit tests** covering all layers:

```bash
# Run all tests
python -m pytest tests/ -v

# Run with coverage
pip install pytest-cov
python -m pytest tests/ --cov=app --cov-report=html
```

### Portable Mode

Create an empty file named `portable.flag` in the project root (next to the executable) to save all data in `./data/` instead of `%APPDATA%/LumaGrab/`.

---

## Project Structure

```
LumaGrab/
├── main.py                    # Application entry point
├── README.md                  # This file
├── LICENSE                    # MIT License
├── pyproject.toml             # Project settings and dependencies
├── requirements.txt           # Python dependencies
├── portable.flag              # Optional: enable Portable mode
│
├── app/
│   ├── __init__.py
│   ├── config.py              # Global constants and settings
│   ├── models/
│   │   ├── __init__.py
│   │   ├── download_task.py   # Task models, states, errors
│   │   └── app_settings.py    # App settings model
│   ├── core/
│   │   ├── __init__.py
│   │   ├── engine.py          # Abstract engine interface (BaseEngine)
│   │   ├── ytdlp_engine.py    # yt-dlp engine (analyze + download + cancel)
│   │   ├── direct_downloader.py # Direct download with resume
│   │   ├── url_analyzer.py    # URL classification (video/reel/playlist/direct)
│   │   ├── format_builder.py  # Build yt-dlp format options
│   │   ├── ffmpeg_utils.py    # ffmpeg detection and FPS conversion
│   │   ├── queue_manager.py   # Queue manager, concurrency, retries
│   │   ├── history.py         # SQLite database (history + queue)
│   │   ├── settings_manager.py # Settings manager with atomic writes
│   │   ├── clipboard.py       # Clipboard monitor
│   │   ├── thumbnail_cache.py # Thumbnail cache
│   │   └── updater.py         # Independent yt-dlp updater
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── main_window.py     # Main window
│   │   ├── add_dialog.py      # Add and analyze URLs dialog
│   │   ├── playlist_dialog.py # Playlist item selection dialog
│   │   ├── download_item.py   # Single download item in list
│   │   ├── settings_dialog.py # Settings dialog
│   │   ├── history_dialog.py  # Download history dialog
│   │   ├── tray_icon.py       # System tray icon
│   │   ├── notification.py    # Notifications and sound
│   │   ├── theme_manager.py   # Theme manager (Light/Dark/System)
│   │   ├── widgets/
│   │   │   ├── __init__.py
│   │   │   ├── thumbnail_label.py
│   │   │   ├── kind_badge.py
│   │   │   └── speed_progress_bar.py
│   │   └── styles/
│   │       ├── __init__.py
│   │       ├── base.qss.tpl   # QSS template
│   │       └── tokens.py      # Color dictionary
│   ├── i18n/
│   │   ├── __init__.py
│   │   ├── translator.py      # Translator with CLDR plurals and RTL
│   │   ├── en.json            # English texts
│   │   └── ar.json            # Arabic texts
│   └── utils/
│       ├── __init__.py
│       ├── helpers.py         # Format size/time/speed helpers
│       ├── paths.py           # Data and resource paths
│       └── platform_detect.py # Platform detection from URL
│
├── assets/
│   ├── icons/                 # Application icons
│   ├── fonts/                 # Fonts (Cairo/Tajawal for Arabic)
│   ├── sounds/                # Notification sounds
│   └── bin/                   # ffmpeg.exe
│
├── tests/
│   ├── __init__.py
│   ├── test_format_builder.py     # yt-dlp format building
│   ├── test_helpers.py            # Helper functions
│   ├── test_i18n_keys.py          # Translation key matching
│   ├── test_url_analyzer.py       # URL classification
│   ├── test_queue_manager.py      # Queue manager (fake engine)
│   ├── test_playlist_dialog.py    # Playlist selection dialog
│   ├── test_thumbnail_cache.py    # Thumbnail cache
│   ├── test_clipboard.py          # Clipboard monitor
│   ├── test_direct_downloader.py  # Direct download
│   ├── test_error_classifier.py   # yt-dlp error classification
│   ├── test_translator.py         # Translation system (i18n)
│   └── test_theme_manager.py      # Theme manager
│
├── docs/
│   ├── 01-overview.md
│   ├── 02-architecture.md
│   ├── 03-project-structure.md
│   ├── 04-data-models.md
│   ├── 05-ytdlp-integration.md
│   ├── 06-queue-and-concurrency.md
│   ├── 07-ui-i18n-themes.md
│   ├── 08-storage-and-settings.md
│   ├── 09-updater.md
│   ├── 10-testing.md
│   ├── 11-build-and-release.md
│   ├── 12-risks-and-legal.md
│   ├── 13-roadmap.md
│   └── README.md
│
├── build/                     # Packaging output
└── files/
    ├── yt-dlp-master.zip      # yt-dlp library
    └── ffmpeg-git-essentials.7z # ffmpeg build
```

---

## Test Results

```
75 passed, 26 warnings in ~25 seconds
```

All tests pass and cover:
- yt-dlp format building (quality, FPS, container)
- Helper functions (format size, time, speed, filename sanitization)
- Translation system (English/Arabic, CLDR plurals, variables)
- URL classification (video, reel, playlist, direct link)
- Queue manager (max concurrent, state machine, retries, recovery)
- Playlist selection dialog
- Thumbnail cache
- Clipboard monitor
- Direct downloader (full download, resume, failure)
- yt-dlp error classification to ErrorKind
- Theme manager (Light/Dark/System, QSS generation)
- yt-dlp updater (version comparison, check, SHA-256, revert)

---

## Contributing

Contributions are welcome! Please read the documentation in the `docs/` folder before contributing, especially:
- `02-architecture.md` — Architecture flow, layers, and threads
- `03-project-structure.md` — Folder structure and file responsibilities
- `10-testing.md` — Testing strategy

---

## License

This project is licensed under the **MIT License**. See the `LICENSE` file for details.

---

## Legal Notice

LumaGrab is designed to download content you own rights to or have permission to download. The application does not support DRM cracking (Netflix, etc.) or bypassing logins or paid subscriptions. The user is responsible for complying with platform Terms of Service and applicable copyright laws in their country.