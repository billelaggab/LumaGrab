# 🎯 LumaGrab

> **"Greif das Licht. Behalte den Moment."**

<p align="center">
  <b>Desktop-Anwendung zum Herunterladen von Videos und Audio</b> • Basierend auf <b>yt-dlp</b>, <b>ffmpeg</b> und <b>PySide6</b>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.ar.md">العربية</a> · <a href="README.es.md">Español</a> · <a href="README.pt-BR.md">Português</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.fr.md">Français</a> · <b>Deutsch</b> · <a href="README.fa.md">فارسی</a> · <a href="README.it.md">Italiano</a> · <a href="README.zh-CN.md">中文</a>
</p>

> 🔄 **Mit [README.md](README.md) synchronisiert · commit 300a0f2**

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/PySide6-6.6+-green?style=for-the-badge&logo=qt" alt="PySide6 6.6+"/>
  <img src="https://img.shields.io/badge/yt--dlp-latest-orange?style=for-the-badge" alt="yt-dlp"/>
  <img src="https://img.shields.io/badge/ffmpeg-bundled-red?style=for-the-badge&logo=ffmpeg" alt="ffmpeg"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="MIT License"/>
  <img src="https://img.shields.io/badge/Tests-144%20passing-brightgreen?style=for-the-badge" alt="144 tests passing"/>
</p>

---

## 📸 Bildschirmfoto

> Aufgenommen im **dunklen Theme** (die App bringt zusätzlich ein helles Theme und die Option „System folgen" mit).

<p align="center">
  <img src="docs/Images/HomeEN.PNG" alt="LumaGrab-Startbildschirm — Englisch, dunkles Theme" width="800"/>
  <br/>
  <em>Startbildschirm — <b>Englisch (LTR) · Dunkles Theme</b></em>
</p>

> ℹ️ **Hinweis:** Die Benutzeroberfläche der Anwendung selbst ist derzeit nur auf Englisch und Arabisch verfügbar; dieses Bildschirmfoto ist daher auf Englisch.

---

## 📑 Inhalt

- [✨ Überblick](#-überblick)
- [🌟 Highlights](#-highlights)
- [🚀 Funktionsübersicht](#-funktionsübersicht)
- [🎚️ So funktioniert die Qualitätsauswahl](#%EF%B8%8F-so-funktioniert-die-qualitätsauswahl)
- [❓ FAQ](#-faq)
- [🛠️ Technologie-Stack](#%EF%B8%8F-technologie-stack)
- [📋 Voraussetzungen](#-voraussetzungen)
- [📦 Installation](#-installation)
- [🏗️ Erstellen der ausführbaren Datei](#%EF%B8%8F-erstellen-der-ausführbaren-datei)
- [🧪 Tests](#-tests)
- [📁 Projektstruktur](#-projektstruktur)
- [📚 Dokumentation](#-dokumentation)
- [🗺️ Roadmap](#%EF%B8%8F-roadmap)
- [🤝 Mitwirken](#-mitwirken)
- [📄 Lizenz](#-lizenz)
- [⚖️ Rechtlicher Hinweis](#%EF%B8%8F-rechtlicher-hinweis)

---

## ✨ Überblick

LumaGrab ist eine Desktop-Anwendung zum Herunterladen von Videos und Audio von jeder von `yt-dlp` unterstützten Plattform — YouTube, Instagram, TikTok, Facebook und andere — sowie über direkte HTTP-Links.

`yt-dlp` wird als **Python-Bibliothek** verwendet (keine Shell-Befehle), `ffmpeg` übernimmt die Medienarbeit (Zusammenführen von Streams, Extraktion von Audio, Untertitel) und **PySide6 (Qt 6)** liefert eine native, plattformübergreifende Oberfläche mit voller Unterstützung für **Arabisch RTL**.

**Datenorte**

| Was | Wo |
|------|-------|
| Einstellungen & Daten | `%LOCALAPPDATA%\BillelAggab\LumaGrab\` (Windows) |
| Portable-Modus | `./data/` neben der ausführbaren Datei (siehe unten) |
| Verlauf & Warteschlange | `history.db` (SQLite) — wird nach Neustart oder Absturz wiederhergestellt |
| Einstellungsdatei | `settings.json` (JSON) |

---

## 🌟 Highlights

| Highlight | Was es bewirkt |
|-----------|--------------|
| 📚 **Playlist-Karten** | Eine Playlist wird einmal analysiert und dann als einklappbare Gruppenüberschrift angezeigt, die sich zu einer Karte pro Video ausklappen lässt — alles oder eine Auswahl herunterladen. |
| 🎚️ **Qualität in der Befehlsleiste** | Die Dropdowns für Qualität und FPS sitzen direkt neben dem URL-Feld, befüllt mit deinen Standardwerten aus den Einstellungen; kein Dialog nötig. |
| ⚡ **Sofortige Warteschlangen-Karten** | Die Karte erscheint, sobald du einen Link einfügst, im Zustand „Wird analysiert", und übernimmt Titel, Plattform und Vorschaubild, sobald die Analyse abgeschlossen ist. |
| ⚠️ **Kompatibilitätswarnung** | Ist die gewünschte FPS- oder Auflösung für dieses Video nicht verfügbar, behält LumaGrab die Auflösung und warnt dich *vor* dem Download. |
| 🖼️ **Explorer-freundlicher Codec** | Bei MP4-Ausgabe bevorzugt LumaGrab H.264 *nur bei der angeforderten Auflösung* — damit der Windows-Explorer Vorschaubilder erzeugen kann. Niemals eine Absenkung der Auflösung. |
| 🎨 **QtAwesome-Symbole** | Einheitliche Vektorsymbole in der gesamten Oberfläche (Schaltflächen, Badges, Dialoge, Tray), die beim Theme-Wechsel live aktualisiert werden. |
| 🔤 **Rubik-Schriftart** | Eine einzige, gut gehintete Schriftfamilie für beide Schriftsysteme, mit expliziter Festlegung der Schriftgewichte in der UI. |
| 🌗 **Drei Themes** | Hell · Dunkel · System — plus eine eigene Akzentfarbe. |

---

## 🚀 Funktionsübersicht

### 📥 Inhalte hinzufügen

| Funktion | Details |
|---------|---------|
| Einzelnes Video | Link einfügen und auf **Hinzufügen** klicken |
| Playlist | Automatisch erkannt → ganze Liste oder einzelne Einträge wählen |
| Mehrere URLs | Eine URL pro Zeile im selben Feld |
| Drag & drop | Links irgendwo im Fenster ablegen |
| Zwischenablage-Überwachung | Erkennt Links beim Kopieren, mit Vorschau vor dem Hinzufügen (kann deaktiviert werden) |
| Direkte HTTP-Links | `Range`-Anfragen mit `.part`-Fortsetzung für Nicht-YouTube-Dateien |
| Vorschaubilder | Nachgeladen mit einem Cache auf der Festplatte |
| Zielordner | Globaler Standard oder ein Ordner pro Aufgabe |
| Doppelschutz | `download_archive`, damit ein Video nie zweimal heruntergeladen wird (optional) |

### 🎚️ Qualität, Format und Ausgabe

| Option | Werte |
|--------|--------|
| Auflösung | Best · 4K · 1440p · 1080p · 720p · 480p · 360p · Nur Audio |
| Bildrate | Original · 24 · 30 · 60 (Stream-Auswahl, **kein Re-Encoding**) |
| Container | MP4 · MKV |
| Audio-Extraktion | MP3 · M4A · WAV · FLAC (Bitrate wählbar) |
| Untertitel | `.srt` / `.vtt`, manuell und automatisch, pro Sprache |
| Metadaten | Titel, Dauer, Vorschaubilder werden in die Datei eingebettet |

### ⚡ Verwaltung von Warteschlange und Downloads

| Funktion | Details |
|---------|---------|
| Parallele Downloads | 1–10 gleichzeitig aktiv (Standard 3), der Rest wird eingereiht |
| Geschwindigkeitslimit | Optionale globale Obergrenze, von den aktiven Downloads gemeinsam genutzt (0 = unbegrenzt) |
| Automatische Wiederholung | 0–10 Versuche (Standard 3) mit Backoff |
| Fortsetzen | Unterbrochene Downloads werden dort fortgesetzt, wo sie gestoppt haben |
| Steuerung pro Aufgabe | Pause · Fortsetzen · Abbrechen · Wiederholen |
| Sammelaktionen | Alle pausieren · Alle fortsetzen · Abgeschlossene löschen |
| Persistenz | Warteschlange wird nach Beendigung oder Absturz wiederhergestellt |
| Nach Abschluss | Benachrichtigung + Ton · Datei oder Ordner öffnen · optionales Herunterfahren des PCs |

### 🎨 Oberfläche, Sprache und Themes

| Funktion | Details |
|---------|---------|
| Sprachen | Englisch (LTR) und Arabisch (RTL), sofortiger Wechsel, kein Neustart |
| Themes | Hell · Dunkel · System, plus eine eigene Akzentfarbe (Standard Gold `#F5B700`) |
| Typografie | Rubik-Familie mit expliziten Schriftgewichten |
| Symbole | QtAwesome (Font Awesome) durchgehend |
| Verlaufsdialog | Vollständige Liste mit Suche und erneutem Download |
| System-Tray | Minimieren in den Tray mit Schnellaktionen |
| Leerzustand | Geführter Platzhalter „Noch keine Downloads" |

### 🔧 Erweiterte Einstellungen

| Funktion | Details |
|---------|---------|
| Cookies | Datei `cookies.txt` oder direktes Lesen aus Firefox / Chrome / Edge |
| Proxy | HTTP(S)-/SOCKS-Proxy-String |
| Dateinamen-Vorlage | Standard `{platform} - {title} - {date}` |
| yt-dlp-Updater | Prüft PyPI, lädt das Rad herunter, verifiziert **SHA-256**, führt einen Smoke-Test durch und **rollt bei Misserfolg automatisch zurück** |
| Standard-Voreinstellungen | Qualität, FPS, Container, Audioformat/Qualität |
| Update-Check beim Start | Ein-/ausschaltbar |

---

## 🎚️ So funktioniert die Qualitätsauswahl

LumaGrab baut aus deinen Auswahlmöglichkeiten (Qualität + FPS + Container) einen yt-dlp-Formatstring. Die Regeln der Reihe nach:

1. **Die Auflösung ist heilig.** Jede Alternative enthält den Anker für die von dir gewünschte Höhe; ein FPS- oder Codec-Filter kann sie nie senken.
2. **FPS sind eine Höflichkeit, kein Zwang.** Ein FPS-Filter greift *nur* bei exakt der angeforderten Höhe; hat das Video diese FPS nicht, greift LumaGrab auf den besten Stream in dieser Höhe zurück.
3. **Warnen statt still zu senken.** Zeigt die Analyse, dass die gewünschte FPS/Auflösung nicht verfügbar ist, bekommst du vor dem Download einen Warnhinweis — die Qualität bleibt wie angefordert.
4. **H.264 in MP4 bevorzugen, aber nur bei gleicher Höhe.** `avc1`/`avc3`-Alternativen werden *vor* generischen eingefügt, damit der Explorer Vorschaubilder erzeugen kann; existiert H.264 nicht exakt in dieser Höhe, fällt die Auswahl auf beliebige Codecs durch. Für **Best** (kein Höhenanker) und Container, die nicht MP4 sind, wird das übersprungen.
5. **Fallback auf eine Datei.** Ist `ffmpeg` nicht verfügbar, wird dieselbe Leiter auf progressive Formate angewendet (Video + Audio in einer Datei).

---

## ❓ FAQ

<details>
<summary><b>Warum zeigen meine Videos im Windows-Explorer keine Vorschaubilder?</b></summary>

<br/>

Die Video-Vorschaubilder des Explorers brauchen einen Codec, den er versteht. **AV1**-Dateien (und VP9) zeigen ein generisches Symbol, solange die kostenlose <b>"AV1 Video Extension"</b> aus dem Microsoft Store nicht installiert ist.

Was LumaGrab dagegen tut:

- Bei MP4 **bevorzugt es H.264 exakt in der von dir angeforderten Auflösung**, sodass neue Downloads Vorschaubilder bekommen, wenn die Plattform dort H.264 anbietet (die meisten Videos bis 720p, viele bis 1080p).
- Es **tauscht nie die Auflösung gegen den Codec** — existieren auf deiner gewählten Höhe nur AV1/VP9, gewinnt die Qualität und du bekommst trotzdem einen Download ohne Warnung.

Um auch **bereits vorhandene** AV1-Dateien Vorschaubilder zu ermöglichen, installiere **AV1 Video Extension** aus dem Microsoft Store (kostenlos, ~15 MB). Kein erneutes Herunterladen, kein Qualitätsverlust.

</details>

<details>
<summary><b>Muss ich Python oder FFmpeg installieren?</b></summary>

<br/>

Nein. Das vorkompilierte Windows-Paket enthält alles. Beim ersten Start extrahiert LumaGrab das gebündelte <code>files/ffmpeg-*.7z</code> mit dem mitgelieferten <code>7zr.exe</code> in seinen Datenordner; das Herunterladen eines offiziellen Builds ist nur ein Notfall-Fallback. Du kannst auch <code>ffmpeg.exe</code>/<code>ffprobe.exe</code> in <code>assets/bin/</code> ablegen.

</details>

<details>
<summary><b>Wie verhalten sich Playlists?</b></summary>

<br/>

Eine Playlist-URL wird flach analysiert (schnell) und dann als <b>einklappbare Gruppenüberschrift</b> mit einer Karte pro Video dargestellt. Klapp die Gruppe auf oder zu und lade alles herunter oder nur die Einträge, die du ankreuzt.

</details>

---

## 🛠️ Technologie-Stack

| Ebene | Technologie |
|-------|------------|
| Sprache | Python 3.10+ |
| UI | PySide6 (Qt 6) |
| Download-Engine | yt-dlp (als Python-Bibliothek) |
| Medienverarbeitung | ffmpeg / ffprobe (mitgeliefert) |
| Symbole | QtAwesome (Font Awesome) |
| Speicherung | SQLite (Verlauf + Warteschlange) und JSON (Einstellungen) |
| Audio-Tagging | mutagen |
| HTTP | requests |
| Tray & Sound | QSystemTrayIcon + QSoundEffect |
| Packaging | PyInstaller (onedir) |

---

## 📋 Voraussetzungen

| Komponente | Version |
|-----------|---------|
| Python | 3.10 oder neuer |
| PySide6 | 6.6 oder neuer |
| yt-dlp | 2025.1.1 oder neuer |
| QtAwesome | 1.4 oder neuer |
| ffmpeg | Mitgeliefert — offline aus `files/` entpackt; `PATH` und `assets/bin/` funktionieren auch |

---

## 📦 Installation

### Windows — vorkompiliert

1. `LumaGrab-0.1.1-win64.zip` von [Releases](https://github.com/billelaggab/lumagrab/releases) herunterladen.
2. Irgendwo entpacken.
3. `LumaGrab.exe` starten — keine Python- und keine FFmpeg-Installation erforderlich.

### Aus dem Quellcode (Entwicklung)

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

### Portable-Modus

Lege eine leere Datei namens `portable.flag` neben `main.py` (oder neben der ausführbaren Datei) an. Alle Daten werden dann in `./data/` statt in `%LOCALAPPDATA%` geschrieben.

> **FFmpeg — automatisch und offline:** kein manuelles Kopieren und keine zusätzliche Installation. Beim ersten Start wird das gebündelte `files/ffmpeg-git-essentials.7z` mit dem mitgelieferten `assets/bin/7zr.exe` in den Benutzerdatenordner entpackt (`%LOCALAPPDATA%\...\bin` bzw. `./data/bin` im Portable-Modus). Ein offizieller Build wird nur als letztes Mittel heruntergeladen.

---

## 🏗️ Erstellen der ausführbaren Datei

```bash
python -m PyInstaller build/lumagrab.spec --noconfirm
```

Ausgabe: `dist\LumaGrab\LumaGrab.exe` plus der Ordner `_internal\` — **den ganzen Ordner kopieren**, die exe läuft nicht allein. Der Build sammelt PySide6, yt-dlp, QtAwesome-Assets, Symbole, Schriften, Sounds und die Offline-Archive für ffmpeg/yt-dlp.

---

## 🧪 Tests

**144 automatisierte Tests in 17 Testmodulen**, die den Format-Builder, die Warteschlange, die i18n-Schlüssel, den Übersetzer, den Theme-Manager, die Symbole, Playlists, die Zwischenablage, den Updater, die ffmpeg-Erkennung und mehr abdecken.

```bash
# Run everything
python -m pytest -q

# Verbose
python -m pytest tests/ -v

# With coverage
pip install pytest-cov
python -m pytest tests/ --cov=app --cov-report=html
```

Die Tests sind offline konzipiert: kein Netzwerkzugriff, keine echten Downloads.

---

## 📁 Projektstruktur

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

## 📚 Dokumentation

Der Ordner `docs/` enthält die vollständige technische Dokumentation (Arabisch):

| Dokument | Thema |
|-----|-------|
| [`01-overview.md`](docs/01-overview.md) | Umfang, Ziele und Terminologie |
| [`02-architecture.md`](docs/02-architecture.md) | Schichtenarchitektur und Datenfluss |
| [`03-project-structure.md`](docs/03-project-structure.md) | Ordner und Aufgaben der Module |
| [`04-data-models.md`](docs/04-data-models.md) | `DownloadTask`, `AppSettings`, SQLite-Schema |
| [`05-ytdlp-integration.md`](docs/05-ytdlp-integration.md) | Engine, Optionen, Hooks, Auswahl der Formate |
| [`06-queue-and-concurrency.md`](docs/06-queue-and-concurrency.md) | Warteschlangen-Manager, Worker, Wiederholungen |
| [`07-ui-i18n-themes.md`](docs/07-ui-i18n-themes.md) | UI, RTL, Übersetzungen, Theming |
| [`08-storage-and-settings.md`](docs/08-storage-and-settings.md) | Einstellungen, Datenordner, Portable-Modus |
| [`09-updater.md`](docs/09-updater.md) | yt-dlp-Selbstupdate mit Rollback |
| [`10-testing.md`](docs/10-testing.md) | Teststrategie und Konventionen |
| [`11-build-and-release.md`](docs/11-build-and-release.md) | Packaging und Release-Checkliste |
| [`12-risks-and-legal.md`](docs/12-risks-and-legal.md) | Risiken, Compliance, rechtliche Hinweise |
| [`13-roadmap.md`](docs/13-roadmap.md) | Phasen und zukünftige Ideen |

---

## 🗺️ Roadmap

| Phase | Name | Status | Inhalt |
|-------|------|--------|---------|
| 1️⃣ | Core | ✅ Fertig | Engine + Download einzelner URLs + grundlegende UI |
| 2️⃣ | Queue | ✅ Fertig | Parallelität + Fortsetzen + Wiederholungen + Einstellungen |
| 3️⃣ | Content | ✅ Fertig | Playlists + Vorschaubilder + Zwischenablage + Drag & drop |
| 4️⃣ | Experience | ✅ Fertig | Sprachen + RTL + Themes + Verlauf + Benachrichtigungen |
| 5️⃣ | Release | ✅ Fertig | Updater + Packaging + Portable-Modus + Tests |
| 6️⃣ | Polish | 🔄 Läuft | QtAwesome-Symbole, Rubik, Playlist-Karten, Qualitäts-/FPS-Warnungen, Explorer-freundlicher Codec |

**Ideen in Erwägung:** mehr Untertitelquellen, Geschwindigkeitslimits pro Download, Planung, Cookies aus Browserprofilen, zusätzliche Sprachen.

---

## 🤝 Mitwirken

Beiträge sind willkommen. Lies vor dem Start:

- 📖 [`docs/02-architecture.md`](docs/02-architecture.md) — wie die Schichten zusammenpassen
- 📖 [`docs/03-project-structure.md`](docs/03-project-structure.md) — wo neuer Code hingehört
- 📖 [`docs/10-testing.md`](docs/10-testing.md) — wie Tests geschrieben werden

Bitte halte die Testsuite grün (`python -m pytest -q`), führe `ruff` auf neuem Code aus und ergänze Tests für jede Verhaltensänderung.

### 🌍 Eine Übersetzung hinzufügen

Übersetzungen liegen neben dieser Datei als `README.<code>.md` und müssen:

1. **Abschnitte, Reihenfolge und Tabellen** beibehalten, die [`README.md`](README.md) gleichen (die Quelle der Wahrheit).
2. Die vollständige Sprachleiste oben tragen (füge deinen Link dort ein und mache ihn in deiner eigenen Datei fett).
3. Befehle, Pfade, Badges, URLs und Bildreferenzen unangetastet lassen — verwende `docs/Images/HomeEN.PNG` weiter, es sei denn, es gibt einen Screenshot in deiner Sprache.
4. Das Inhaltsverzeichnis neu aufbauen, sodass jeder Link den Anker trifft, den GitHub aus deinem übersetzten Heading erzeugt (Kleinbuchstaben, Emoji entfernt, Leerzeichen → `-`).
5. Die Sync-Zeile (`🔄 … synchronisiert`) auf den Commit zeigen lassen, bei dem die Übersetzung zuletzt mit der Quelle übereinstimmte.

Öffne dann einen Pull Request, der deine Datei hinzufügt und sie aus jeder Sprachleiste heraus verlinkt.

---

## 📄 Lizenz

Dieses Projekt steht unter der **MIT-Lizenz** — siehe [`LICENSE`](LICENSE) und [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) für Komponenten von Dritten.

---

## ⚖️ Rechtlicher Hinweis

> ⚠️ LumaGrab ist dafür gedacht, Inhalte herunterzuladen, die dir gehören oder für die du die Erlaubnis dazu hast. Es unterstützt weder das Knacken von DRM, das Umgehen von Anmeldungen noch das Bezahlen von Abonnements in deinem Namen. Nutzer sind dafür verantwortlich, die Nutzungsbedingungen der jeweiligen Plattform und die Urheberrechtsgesetze ihres Landes einzuhalten.

---

<p align="center">
  <b>Mit ❤️ erstellt von Billel Aggab</b> • 2026
</p>

<p align="center">
  <a href="https://github.com/billelaggab/lumagrab">⭐ GitHub</a> •
  <a href="https://github.com/billelaggab/lumagrab/releases">📦 Releases</a> •
  <a href="https://github.com/billelaggab/lumagrab/issues">🐛 Issues</a>
</p>
