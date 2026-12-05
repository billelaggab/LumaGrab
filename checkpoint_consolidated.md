# LumaGrab v0.1.1 — Consolidated Checkpoint

## Objective
Finish LumaGrab v0.1.1 release: UI overhaul, progress-tracking fixes, FPS selector, failed-task removal, Tajawal all weights, improved icons. Then begin UI improvement work using pyqt6-ui-designer skill.

## Requirements
- Main window: toolbar, URL row with explicit **Add** button, download rows (thumbnail/title/stats/actions), status bar
- FPS selector in Add dialog and Settings alongside video quality
- Visible "add to queue" button next to video URL field
- Fix download progress: unstable total size and `0 KB/s` speed
- Failed downloads deletable from queue (not just retry)
- Improve unclear icons (replace emojis with text labels)
- Tajawal font all weights (Regular/Medium/Bold/Black), larger base size
- Keep English `README.md` primary, Arabic `README.ar.md` separate

## Decisions
- Quality normalized centrally via `QUALITY_ALIASES` + `normalize_quality()` in `app/config.py`
- FFmpeg auto-installed offline from bundled `files/ffmpeg-git-essentials.7z` using `assets/bin/7zr.exe`; download last-resort fallback
- Format selection container-aware: mp4 prefers `bv*[ext=mp4]+ba[ext=m4a]`, then generic `bv*+ba`, then single-file `b`
- Build: PyInstaller **onedir** with `build/lumagrab.spec`; bundle only `7zr.exe` + ffmpeg archive (not 223MB binaries)
- Windows release distributed as ZIP on GitHub Releases (no installer)
- UI improvements will use **pyqt6-ui-designer** skill (QSS theming, light/dark, component patterns)

## Work State

### Completed
- Quality/ffmpeg fixes committed and pushed: `c843a00`, `ab6b138`, `579ad77`, `e0f066d`
- `app/utils/ffmpeg.py` detects `assets/bin` → `<app_data>/bin` → PATH, extracts bundled archive, downloads as fallback; verified offline extraction (~16s)
- `build/lumagrab.spec`, `build/version_info.txt`, multi-size `assets/icons/app.ico` added; `.gitignore` adjusted
- Built `dist/LumaGrab/LumaGrab.exe` (188.7MB onedir); smoke-tested frozen exe
- Release asset `LumaGrab-0.1.0-win64.zip` (108,557,803 bytes) uploaded to `v0.1.0`
- `ProgressTracker` class in `app/core/progress_tracker.py` — stabilizes total size, computes live speed, avoids `0 KB/s`
- `default_fps` in `AppSettings`; FPS combo in `AddDialog` and `SettingsDialog`; FPS passed into `DownloadTask`
- `remove_task` in `QueueManager`; delete/remove action for failed/canceled tasks in `DownloadItem`
- Main window rewired: toolbar with **[+ Add]**, URL row with explicit Add button, `QListView` + `QAbstractListModel` + `QStyledItemDelegate`
- Tajawal all weights registered; base font size 11px
- Improved icons: clear/trash/play/pause/cancel with tooltips; remove button per failed/queued item
- KindBadge uses text labels (no emojis); SpeedProgressBar RTL-aware
- App icon from `assets/icons/app.svg`; Settings button uses icon
- 101 tests pass (incl. new `test_progress_tracker.py` and `remove_task` test)
- Commit `3049674` pushed to `origin/main`
- `LumaGrab-0.1.1-win64.zip` (110,671,339 bytes) created locally; SHA-256 `085448EA44F62008A5A40A668E818F0108B4E52D58005CE6946FE38B79F40D2F`
- **`app/ui/styles/tokens.py`** — updated with full design tokens (15+ tokens, light/dark palettes, 4px spacing grid, radius scale, typography scale, elevation shadows)
- **`app/ui/styles/base.qss.tpl`** — rewritten token-driven QSS template with conditional states, focus rings, modern patterns
- **`app/ui/widgets/kind_badge.py`** — updated to use design tokens instead of hardcoded values

### Active
- Create GitHub release `v0.1.1` manually: tag `v0.1.1`, target `main` (commit `3049674`), upload `LumaGrab-0.1.1-win64.zip`, use release body from previous summary
- UI improvement work ongoing — foundation files (`tokens.py`, `base.qss.tpl`, `kind_badge.py`) updated per design tokens; further refinements to follow 4px grid, light/dark parity, consistent radius, modern QSS patterns

### Blocked
- (none)

## Next Move
1. Create GitHub release `v0.1.1` manually: tag `v0.1.1`, target `main` (commit `3049674`), upload `LumaGrab-0.1.1-win64.zip`
2. Continue UI improvement work — refine `app/ui/styles/` tokens and QSS, apply design tokens to remaining widgets, ensure light/dark parity across all screens

## Relevant Files (most important first)
- `app/ui/styles/tokens.py` — design tokens (colors, spacing, radius, typography, elevation)
- `app/ui/styles/base.qss.tpl` — token-driven QSS template
- `app/ui/widgets/kind_badge.py` — kind badge using design tokens
- `app/core/progress_tracker.py` — progress tracking stabilizes total size and speed
- `app/core/ytdlp_engine.py` — integrated `ProgressTracker` into progress hooks
- `app/core/queue_manager.py` — added `remove_task` method + updated transitions
- `app/ui/main_window.py` — rewired layout with toolbar, URL row [Add] button, QListView
- `app/ui/download_item.py` — card style with hover/focus states, per-state action visibility
- `app/ui/add_dialog.py` — FPS combo added; fps passed into DownloadTask
- `app/ui/settings_dialog.py` — FPS combo + default_fps saved/loaded
- `app/ui/widgets/speed_progress_bar.py` — improved set_info for speed/size/ETA conditionally
- `app/models/app_settings.py` — `default_fps: Optional[int] = None`
- `app/config.py` — `QUALITY_ALIASES` + `normalize_quality()` central normalization
- `main.py` — font registration loops all Tajawal files, larger base size
- `tests/test_progress_tracker.py` — new ProgressTracker tests
- `tests/test_queue_manager.py` — remove_task test added
- `LumaGrab-0.1.1-win64.zip` — release asset (local, needs upload on GitHub web UI)
- `C:\Users\Billel\.config\opencode\skills\pyqt6-ui-designer\references\design_tokens.md` — design tokens for UI improvement
- `C:\Users\Billel\.config\opencode\skills\pyqt6-ui-designer\references\qss_patterns.md` — QSS patterns reference
- `C:\Users\Billel\.config\opencode\skills\pyqt6-ui-designer\references\component_library.md` — component library patterns

## Important Context
- Release `v0.1.0` published; `v0.1.1` needs new tag + asset upload on GitHub web UI
- Git push works via credential manager; `gh` CLI not installed
- Build command: `.\.venv\Scripts\python.exe -m PyInstaller build\lumagrab.spec --noconfirm --clean`
- `assets/bin/ffmpeg.exe` and `ffprobe.exe` exist locally but gitignored; build excludes them intentionally
- UI improvement follows pyqt6-ui-designer tokens: 4px spacing grid, light/dark parity, radius scale, elevation shadows, modern QSS patterns