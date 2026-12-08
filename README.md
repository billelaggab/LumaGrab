# 🎯 LumaGrab

> **"Grab the Light. Keep the Moment."**

<p align="center">
  <b>Desktop application for downloading videos and audio</b> • Built on <b>yt-dlp</b>, <b>ffmpeg</b> and <b>PySide6</b>
</p>

<p align="center">
  <b>English</b> · <a href="README.ar.md">العربية</a> · <a href="README.es.md">Español</a> · <a href="README.pt-BR.md">Português</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.fa.md">فارسی</a> · <a href="README.it.md">Italiano</a> · <a href="README.zh-CN.md">中文</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/PySide6-6.6+-green?style=for-the-badge&logo=qt" alt="PySide6 6.6+"/>
  <img src="https://img.shields.io/badge/yt--dlp-latest-orange?style=for-the-badge" alt="yt-dlp"/>
  <img src="https://img.shields.io/badge/ffmpeg-bundled-red?style=for-the-badge&logo=ffmpeg" alt="ffmpeg"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="MIT License"/>
  <img src="https://img.shields.io/badge/Tests-144%20passing-brightgreen?style=for-the-badge" alt="144 tests passing"/>
</p>

---

## 📸 Screenshot

> Captured in the **dark theme** (the app also ships with a light theme and a "follow system" option).

<p align="center">
  <img src="docs/Images/HomeEN.PNG" alt="LumaGrab home screen — English, dark theme" width="800"/>
  <br/>
  <em>Home screen — <b>English (LTR) · Dark theme</b></em>
</p>

---

## 📑 Table of Contents

- [✨ Overview](#-overview)
- [🌟 Highlights](#-highlights)
- [🚀 Feature Reference](#-feature-reference)
- [🎚️ How Quality Selection Works](#%EF%B8%8F-how-quality-selection-works)
- [❓ FAQ](#-faq)
- [🛠️ Technology Stack](#%EF%B8%8F-technology-stack)
- [📋 Requirements](#-requirements)
- [📦 Installation](#-installation)
- [🏗️ Building the Executable](#%EF%B8%8F-building-the-executable)
- [🧪 Testing](#-testing)
- [📁 Project Structure](#-project-structure)
- [📚 Documentation](#-documentation)
- [🗺️ Roadmap](#%EF%B8%8F-roadmap)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)
- [⚖️ Legal Notice](#%EF%B8%8F-legal-notice)

---

## ✨ Overview

LumaGrab is a desktop application for downloading video and audio from any platform supported by `yt-dlp` — YouTube, Instagram, TikTok, Facebook and others — plus direct HTTP links.

`yt-dlp` is used as a **Python library** (no shell commands), `ffmpeg` handles media work (merging streams, extracting audio, subtitles), and **PySide6 (Qt 6)** provides a native cross-platform interface with full **Arabic RTL** support.

**Data locations**

| What | Where |
|------|-------|
| Settings & data | `%LOCALAPPDATA%\BillelAggab\LumaGrab\` (Windows) |
| Portable mode | `./data/` next to the executable (see below) |
| History & queue | `history.db` (SQLite) — restored after restart or crash |
| Settings file | `settings.json` (JSON) |

---

## 🌟 Highlights

| Highlight | What it does |
|-----------|--------------|
| 📚 **Playlist cards** | A playlist is analysed once, then shown as a collapsible group header that expands into one card per video — download all or a selection. |
| 🎚️ **Quality in the command bar** | Quality and FPS dropdowns sit right next to the URL field, seeded from your Settings defaults; no dialog needed. |
| ⚡ **Instant queue cards** | The card appears the moment you paste a link, in an "Analysing" state, and fills in title, platform and thumbnail when analysis returns. |
| ⚠️ **Compatibility warning** | If the requested FPS or resolution is unavailable for that video, LumaGrab keeps the resolution and warns you *before* downloading. |
| 🖼️ **Explorer-friendly codec** | For MP4 output LumaGrab prefers H.264 *at the requested resolution only* — so Windows Explorer can generate thumbnails. Never a resolution downgrade. |
| 🎨 **QtAwesome icons** | Consistent vector icons across the whole interface (buttons, badges, dialogs, tray), refreshed live when the theme changes. |
| 🔤 **Rubik typeface** | A single, well-hinted family for both scripts, with explicit weight snapping in the UI. |
| 🌗 **Three themes** | Light · Dark · System — plus a custom accent colour. |

---

## 🚀 Feature Reference

### 📥 Adding content

| Feature | Details |
|---------|---------|
| Single video | Paste a link and press **Add** |
| Playlist | Detected automatically → choose the whole list or individual items |
| Multiple URLs | One URL per line in the same field |
| Drag & drop | Drop links anywhere on the window |
| Clipboard monitor | Detects links as you copy, with a preview before adding (can be disabled) |
| Direct HTTP links | `Range` requests with `.part` resume for non-YouTube files |
| Thumbnails | Lazy-loaded with an on-disk cache |
| Save folder | Global default or a folder per task |
| Duplicate protection | `download_archive` so a video is never downloaded twice (optional) |

### 🎚️ Quality, format and output

| Option | Values |
|--------|--------|
| Resolution | Best · 4K · 1440p · 1080p · 720p · 480p · 360p · Audio only |
| Frame rate | Original · 24 · 30 · 60 (stream selection, **no re-encode**) |
| Container | MP4 · MKV |
| Audio extraction | MP3 · M4A · WAV · FLAC (bitrate selectable) |
| Subtitles | `.srt` / `.vtt`, manual and automatic, per-language |
| Metadata | Title, duration, thumbnails embedded into the file |

### ⚡ Queue and download management

| Feature | Details |
|---------|---------|
| Concurrent downloads | 1–10 active at once (default 3), the rest queued |
| Speed limit | Optional global cap, shared by active downloads (0 = unlimited) |
| Auto retry | 0–10 attempts (default 3) with backoff |
| Resume | Interrupted downloads continue from where they stopped |
| Per-task control | Pause · Resume · Cancel · Retry |
| Bulk actions | Pause all · Resume all · Clear completed |
| Persistence | Queue restored after shutdown or crash |
| After completion | Notification + sound · open file or folder · optional PC shutdown |

### 🎨 Interface, language and themes

| Feature | Details |
|---------|---------|
| Languages | English (LTR) and Arabic (RTL), instant switch, no restart |
| Themes | Light · Dark · System, plus a custom accent colour (default gold `#F5B700`) |
| Typography | Rubik family with explicit weights |
| Icons | QtAwesome (Font Awesome) throughout |
| History dialog | Full list with search and re-download |
| System tray | Minimise to tray with quick actions |
| Empty state | Guided "no downloads yet" placeholder |

### 🔧 Advanced settings

| Feature | Details |
|---------|---------|
| Cookies | `cookies.txt` file, or read directly from Firefox / Chrome / Edge |
| Proxy | HTTP(S) / SOCKS proxy string |
| Filename template | Default `{platform} - {title} - {date}` |
| yt-dlp updater | Checks PyPI, downloads the wheel, verifies **SHA-256**, smoke-tests it and **rolls back automatically** if it fails |
| Default presets | Quality, FPS, container, audio format/quality |
| Startup update check | Toggleable |

---

## 🎚️ How Quality Selection Works

LumaGrab builds a yt-dlp format string from your Quality + FPS + Container choices. The rules, in order:

1. **Resolution is sacred.** Every alternative carries the anchor for the height you asked for; a frame-rate or codec filter can never lower it.
2. **FPS is a courtesy, not a constraint.** An FPS filter applies *only* at the exact requested height; if the video has no such FPS, LumaGrab falls back to the best stream at that height.
3. **Warn instead of silently downgrading.** If analysis shows the requested FPS/resolution is unavailable, you get a warning dialog before the download starts — quality is kept as requested.
4. **Prefer H.264 inside MP4, at the same height only.** `avc1`/`avc3` alternatives are inserted *before* generic ones so Explorer can thumbnail the file; if H.264 doesn't exist at that exact height, selection falls through to any codec. Skipped entirely for **Best** (no height anchor) and for non-MP4 containers.
5. **Single-file fallback.** If `ffmpeg` is unavailable the same ladder is applied to progressive formats (video + audio in one file).

---

## ❓ FAQ

<details>
<summary><b>Why don't my videos show thumbnails in Windows Explorer?</b></summary>

<br/>

Explorer's video thumbnails need a codec it understands. **AV1** (and VP9) files show a generic icon unless the free <b>"AV1 Video Extension"</b> from the Microsoft Store is installed.

What LumaGrab does about it:

- In MP4 it **prefers H.264 at exactly the resolution you requested**, so new downloads are thumbnail-friendly whenever the platform offers H.264 there (most videos do up to 720p, many up to 1080p).
- It **never trades resolution for the codec** — if only AV1/VP9 exist at your chosen height, quality wins and you still get a warning-free download.

To make **existing** AV1 files thumbnailable too, install **AV1 Video Extension** from the Microsoft Store (free, ~15 MB). No re-download, no quality loss.

</details>

<details>
<summary><b>Do I need Python or FFmpeg installed?</b></summary>

<br/>

No. The prebuilt Windows package ships everything. On first launch LumaGrab extracts the bundled <code>files/ffmpeg-*.7z</code> into its data folder using the bundled <code>7zr.exe</code>; downloading an official build is only a last-resort fallback. You can also drop <code>ffmpeg.exe</code>/<code>ffprobe.exe</code> into <code>assets/bin/</code>.

</details>

<details>
<summary><b>How do playlists behave?</b></summary>

<br/>

A playlist URL is analysed flat (fast), then rendered as a <b>collapsible group header</b> with one card per video underneath. Expand or collapse the group, and download everything or only the items you tick.

</details>

---

## 🛠️ Technology Stack

| Layer | Technology |
|-------|------------|
| Language | Python 3.10+ |
| UI | PySide6 (Qt 6) |
| Download engine | yt-dlp (as a Python library) |
| Media processing | ffmpeg / ffprobe (bundled) |
| Icons | QtAwesome (Font Awesome) |
| Storage | SQLite (history + queue) and JSON (settings) |
| Audio tagging | mutagen |
| HTTP | requests |
| Tray & sound | QSystemTrayIcon + QSoundEffect |
| Packaging | PyInstaller (onedir) |

---

## 📋 Requirements

| Component | Version |
|-----------|---------|
| Python | 3.10 or newer |
| PySide6 | 6.6 or newer |
| yt-dlp | 2025.1.1 or newer |
| QtAwesome | 1.4 or newer |
| ffmpeg | Bundled — extracted offline from `files/`; `PATH` and `assets/bin/` also work |

---

## 📦 Installation

### Windows — prebuilt

1. Download `LumaGrab-0.1.1-win64.zip` from [Releases](https://github.com/billelaggab/lumagrab/releases).
2. Extract it anywhere.
3. Run `LumaGrab.exe` — no Python, no FFmpeg installation required.

### From source (development)

```bash
# 1. Clone and enter the project
git clone https://github.com/billelaggab/lumagrab.git
cd lumagrab

# 2. Create and activate a virtual environment
python -m venv .venv
# Windows:
.\.venv\Scripts\Activate.ps1
# Linux / macOS:
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run
python main.py
```

### Portable mode

Create an empty file named `portable.flag` next to `main.py` (or next to the executable). All data is then written to `./data/` instead of `%LOCALAPPDATA%`.

> **FFmpeg — automatic and offline:** no manual copying and no extra install. On first launch the bundled `files/ffmpeg-git-essentials.7z` is extracted with the bundled `assets/bin/7zr.exe` into the user data folder (`%LOCALAPPDATA%\...\bin`, or `./data/bin` in portable mode). Downloading an official build happens only as a last resort.

---

## 🏗️ Building the Executable

```bash
python -m PyInstaller build/lumagrab.spec --noconfirm
```

Output: `dist\LumaGrab\LumaGrab.exe` plus the `_internal\` folder — **copy the whole folder**, the exe does not run alone. The build collects PySide6, yt-dlp, QtAwesome assets, icons, fonts, sounds and the offline ffmpeg/yt-dlp archives.

---

## 🧪 Testing

**144 automated tests across 17 test modules**, covering the format builder, queue, i18n keys, translator, theme manager, icons, playlists, clipboard, updater, ffmpeg detection and more.

```bash
# Run everything
python -m pytest -q

# Verbose
python -m pytest tests/ -v

# With coverage
pip install pytest-cov
python -m pytest tests/ --cov=app --cov-report=html
```

Tests are offline by design: no network access, no real downloads.

---

## 📁 Project Structure

```
LumaGrab/
├── main.py                     # Application entry point
├── README.md                   # This file (English)
├── README.ar.md                # Arabic documentation
├── RELEASE_NOTES.md            # Version-by-version release notes
├── THIRD_PARTY_NOTICES.md      # Third-party licenses
├── LICENSE                     # MIT License
├── pyproject.toml              # Project metadata, ruff & mypy config
├── requirements.txt            # Python dependencies
├── portable.flag               # Optional: enable Portable mode
│
├── app/                        # Application code
│   ├── config.py               # App-wide constants
│   ├── core/                   # Engines: yt-dlp, queue, format builder,
│   │                           #   playlist, clipboard, history, updater,
│   │                           #   thumbnails, direct HTTP downloader
│   ├── models/                 # DownloadTask & AppSettings dataclasses
│   ├── ui/                     # Windows, dialogs, widgets, themes, icons
│   ├── i18n/                   # Translator + en.json / ar.json
│   └── utils/                  # paths, ffmpeg, helpers, time, platform
│
├── assets/                     # icons/ fonts/ sounds/ bin/ (7zr, ffmpeg)
├── files/                      # Offline archives (ffmpeg, yt-dlp)
├── tests/                      # 144 tests (17 modules)
├── docs/                       # Technical documentation (01–13 + index)
├── build/                      # PyInstaller spec + build output
└── dist/                       # Packaged application
```

---

## 📚 Documentation

The `docs/` folder holds the full technical documentation (Arabic):

| Doc | Topic |
|-----|-------|
| [`01-overview.md`](docs/01-overview.md) | Scope, goals and terminology |
| [`02-architecture.md`](docs/02-architecture.md) | Layered architecture and data flow |
| [`03-project-structure.md`](docs/03-project-structure.md) | Folders and module responsibilities |
| [`04-data-models.md`](docs/04-data-models.md) | `DownloadTask`, `AppSettings`, SQLite schema |
| [`05-ytdlp-integration.md`](docs/05-ytdlp-integration.md) | Engine, options, hooks, format selection |
| [`06-queue-and-concurrency.md`](docs/06-queue-and-concurrency.md) | Queue manager, workers, retries |
| [`07-ui-i18n-themes.md`](docs/07-ui-i18n-themes.md) | UI, RTL, translations, theming |
| [`08-storage-and-settings.md`](docs/08-storage-and-settings.md) | Settings, data folders, Portable mode |
| [`09-updater.md`](docs/09-updater.md) | yt-dlp self-update with rollback |
| [`10-testing.md`](docs/10-testing.md) | Test strategy and conventions |
| [`11-build-and-release.md`](docs/11-build-and-release.md) | Packaging and release checklist |
| [`12-risks-and-legal.md`](docs/12-risks-and-legal.md) | Risks, compliance, legal notes |
| [`13-roadmap.md`](docs/13-roadmap.md) | Phases and future ideas |

---

## 🗺️ Roadmap

| Phase | Name | Status | Content |
|-------|------|--------|---------|
| 1️⃣ | Core | ✅ Done | Engine + single-URL download + basic UI |
| 2️⃣ | Queue | ✅ Done | Concurrency + resume + retries + settings |
| 3️⃣ | Content | ✅ Done | Playlists + thumbnails + clipboard + drag & drop |
| 4️⃣ | Experience | ✅ Done | Languages + RTL + themes + history + notifications |
| 5️⃣ | Release | ✅ Done | Updater + packaging + Portable mode + tests |
| 6️⃣ | Polish | 🔄 Ongoing | QtAwesome icons, Rubik, playlist cards, quality/FPS warnings, Explorer-friendly codec |

**Ideas under consideration:** more subtitle sources, per-download speed limits, scheduling, browser-profile cookies, additional languages.

---

## 🤝 Contributing

Contributions are welcome. Before starting, read:

- 📖 [`docs/02-architecture.md`](docs/02-architecture.md) — how the layers fit together
- 📖 [`docs/03-project-structure.md`](docs/03-project-structure.md) — where new code belongs
- 📖 [`docs/10-testing.md`](docs/10-testing.md) — how tests are written

Please keep the suite green (`python -m pytest -q`), run `ruff` on new code, and add tests for any behaviour change.

### 🌍 Adding a translation

Translations live next to this file as `README.<code>.md` and must:

1. Keep the **same sections, order and tables** as [`README.md`](README.md) (the source of truth).
2. Carry the full language bar at the top (add your link there, bolded in your own file).
3. Leave commands, paths, badges, URLs and image references untouched — reuse `docs/Images/HomeEN.PNG` unless a screenshot in your language exists.
4. Rebuild the table of contents so every link matches the anchor GitHub generates from your translated heading (lowercase, emoji removed, spaces → `-`).
5. Keep the sync line (`🔄 Synced with …`) pointing at the commit where the translation last matched the source.

Then open a pull request that adds your file and links it from every language bar.

---

## 📄 License

This project is licensed under the **MIT License** — see [`LICENSE`](LICENSE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) for third-party components.

---

## ⚖️ Legal Notice

> ⚠️ LumaGrab is designed to download content you own or have permission to download. It does not support cracking DRM, bypassing logins or paying for subscriptions on your behalf. Users are responsible for complying with each platform's Terms of Service and the copyright laws of their country.

---

<p align="center">
  <b>Made with ❤️ by Billel Aggab</b> • 2026
</p>

<p align="center">
  <a href="https://github.com/billelaggab/lumagrab">⭐ GitHub</a> •
  <a href="https://github.com/billelaggab/lumagrab/releases">📦 Releases</a> •
  <a href="https://github.com/billelaggab/lumagrab/issues">🐛 Issues</a>
</p>
