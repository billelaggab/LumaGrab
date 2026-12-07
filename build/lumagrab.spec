# -*- mode: python ; coding: utf-8 -*-
"""PyInstaller build spec for LumaGrab (Windows / onedir).

Build with:
    pyinstaller build/lumagrab.spec --noconfirm

Output: dist/LumaGrab/LumaGrab.exe
"""

from pathlib import Path

from PyInstaller.utils.hooks import collect_data_files, collect_submodules

ROOT = Path(SPECPATH).parent

# Only ship the standalone 7-Zip extractor here; the ffmpeg binaries are
# unpacked from files/ffmpeg-git-essentials.7z on first launch, which keeps
# the bundle roughly 200 MB smaller than embedding ffmpeg.exe directly.
datas = [
    (str(ROOT / "assets" / "icons"), "assets/icons"),
    (str(ROOT / "assets" / "fonts"), "assets/fonts"),
    (str(ROOT / "assets" / "sounds"), "assets/sounds"),
    (str(ROOT / "assets" / "bin" / "7zr.exe"), "assets/bin"),
    (str(ROOT / "files" / "ffmpeg-git-essentials.7z"), "files"),
    (str(ROOT / "app" / "i18n" / "en.json"), "app/i18n"),
    (str(ROOT / "app" / "i18n" / "ar.json"), "app/i18n"),
    (str(ROOT / "app" / "ui" / "styles" / "base.qss.tpl"), "app/ui/styles"),
    # خطوط أيقونات QtAwesome (Font Awesome...) — تُحمَّل من مجلد الحزمة
]

# qtpy يختار الربط (PySide6) ديناميكياً ← نضمّن وحداته صراحة
hiddenimports = collect_submodules("yt_dlp") + collect_submodules("qtpy")

# بيانات QtAwesome: ملفات الخطوط وأسماء المحارف تُقرأ من مجلد الحزمة
datas += collect_data_files("qtawesome")

a = Analysis(
    [str(ROOT / "main.py")],
    pathex=[str(ROOT)],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        "tkinter",
        "PySide6.QtWebEngineCore",
        "PySide6.QtWebEngineWidgets",
        "PySide6.QtWebEngineQuick",
        "PySide6.QtWebChannel",
        "PySide6.QtPdf",
        "PySide6.QtPdfWidgets",
        "PySide6.QtDesigner",
        "PySide6.QtHelp",
        "PySide6.QtTest",
        "PySide6.QtUiTools",
    ],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="LumaGrab",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=str(ROOT / "assets" / "icons" / "app.ico"),
    version=str(ROOT / "build" / "version_info.txt"),
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name="LumaGrab",
)
