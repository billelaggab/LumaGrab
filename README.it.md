# 🎯 LumaGrab

> **"Afferra la luce. Custodisci il momento."**

<p align="center">
  <b>Applicazione desktop per scaricare video e audio</b> • Basata su <b>yt-dlp</b>, <b>ffmpeg</b> e <b>PySide6</b>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.ar.md">العربية</a> · <a href="README.es.md">Español</a> · <a href="README.pt-BR.md">Português</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.fa.md">فارسی</a> · <b>Italiano</b> · <a href="README.zh-CN.md">中文</a>
</p>

> 🔄 **Sincronizzato con [README.md](README.md) · commit 300a0f2**

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/PySide6-6.6+-green?style=for-the-badge&logo=qt" alt="PySide6 6.6+"/>
  <img src="https://img.shields.io/badge/yt--dlp-latest-orange?style=for-the-badge" alt="yt-dlp"/>
  <img src="https://img.shields.io/badge/ffmpeg-bundled-red?style=for-the-badge&logo=ffmpeg" alt="ffmpeg"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="MIT License"/>
  <img src="https://img.shields.io/badge/Tests-144%20passing-brightgreen?style=for-the-badge" alt="144 tests passing"/>
</p>

---

## 📸 Schermata

> Catturata nel **tema scuro** (l'app include anche un tema chiaro e l'opzione "segui il sistema").

<p align="center">
  <img src="docs/Images/HomeEN.PNG" alt="Schermata principale di LumaGrab — inglese, tema scuro" width="800"/>
  <br/>
  <em>Schermata principale — <b>inglese (LTR) · tema scuro</b></em>
</p>

> ℹ️ **Nota:** l'interfaccia dell'applicazione stessa è disponibile solo in inglese e arabo.

---

## 📑 Indice

- [✨ Panoramica](#-panoramica)
- [🌟 Punti di forza](#-punti-di-forza)
- [🚀 Riferimento delle funzionalità](#-riferimento-delle-funzionalità)
- [🎚️ Come funziona la selezione della qualità](#%EF%B8%8F-come-funziona-la-selezione-della-qualità)
- [❓ Domande frequenti](#-domande-frequenti)
- [🛠️ Stack tecnologico](#%EF%B8%8F-stack-tecnologico)
- [📋 Requisiti](#-requisiti)
- [📦 Installazione](#-installazione)
- [🏗️ Creazione dell'eseguibile](#%EF%B8%8F-creazione-delleseguibile)
- [🧪 Test](#-test)
- [📁 Struttura del progetto](#-struttura-del-progetto)
- [📚 Documentazione](#-documentazione)
- [🗺️ Piano di sviluppo](#%EF%B8%8F-piano-di-sviluppo)
- [🤝 Contribuire](#-contribuire)
- [📄 Licenza](#-licenza)
- [⚖️ Avviso legale](#%EF%B8%8F-avviso-legale)

---

## ✨ Panoramica

LumaGrab è un'applicazione desktop per scaricare video e audio da qualsiasi piattaforma supportata da `yt-dlp` — YouTube, Instagram, TikTok, Facebook e altre — oltre che da link HTTP diretti.

`yt-dlp` viene usato come **libreria Python** (nessun comando shell), `ffmpeg` si occupa dell'elaborazione dei media (unione degli stream, estrazione dell'audio, sottotitoli), mentre **PySide6 (Qt 6)** fornisce un'interfaccia nativa multipiattaforma con pieno supporto **RTL per l'arabo**.

**Posizioni dei dati**

| Cosa | Dove |
|------|-------|
| Impostazioni e dati | `%LOCALAPPDATA%\BillelAggab\LumaGrab\` (Windows) |
| Modalità portabile | `./data/` accanto all'eseguibile (vedi sotto) |
| Cronologia e coda | `history.db` (SQLite) — ripristinata dopo riavvio o crash |
| File delle impostazioni | `settings.json` (JSON) |

---

## 🌟 Punti di forza

| Punto di forza | Cosa fa |
|-----------|--------------|
| 📚 **Card delle playlist** | Una playlist viene analizzata una sola volta, poi mostrata come gruppo collassabile che si espande in una card per ciascun video — scarica tutto o una selezione. |
| 🎚️ **Qualità nella barra dei comandi** | I menu a tendina per qualità e FPS si trovano subito accanto al campo URL, inizializzati con i valori predefiniti delle Impostazioni; nessuna finestra di dialogo necessaria. |
| ⚡ **Card istantanee della coda** | La card appare nel momento in cui incolli un link, in stato "Analisi", e viene riempita con titolo, piattaforma e miniatura quando l'analisi restituisce il risultato. |
| ⚠️ **Avviso di compatibilità** | Se il FPS o la risoluzione richiesti non sono disponibili per quel video, LumaGrab mantiene la risoluzione e ti avverte *prima* del download. |
| 🖼️ **Codec compatibile con Esplora file** | Per l'output MP4 LumaGrab preferisce H.264 *solo alla risoluzione richiesta* — così Esplora file di Windows può generare le miniature. Mai una riduzione di risoluzione. |
| 🎨 **Icone QtAwesome** | Icone vettoriali coerenti in tutta l'interfaccia (pulsanti, badge, finestre di dialogo, vassoio), aggiornate in tempo reale al cambio di tema. |
| 🔤 **Caratteri Rubik** | Una sola famiglia, con un ottimo hinting, per entrambi i sistemi di scrittura, con pesi espliciti nell'interfaccia. |
| 🌗 **Tre temi** | Chiaro · Scuro · Sistema — più un colore accent personalizzato. |

---

## 🚀 Riferimento delle funzionalità

### 📥 Aggiungere contenuti

| Funzionalità | Dettagli |
|---------|---------|
| Video singolo | Incolla un link e premi **Aggiungi** |
| Playlist | Rilevata automaticamente → scegli l'intera lista o i singoli elementi |
| URL multipli | Un URL per riga nello stesso campo |
| Trascinamento | Rilascia i link in qualsiasi punto della finestra |
| Monitor degli appunti | Rileva i link mentre li copi, con un'anteprima prima dell'aggiunta (può essere disattivato) |
| Link HTTP diretti | Richieste `Range` con ripresa del file `.part` per i file non provenienti da YouTube |
| Miniature | Caricate in lazy con una cache su disco |
| Cartella di salvataggio | Predefinita globale o una cartella per ogni attività |
| Protezione dai duplicati | `download_archive` così un video non viene mai scaricato due volte (facoltativo) |

### 🎚️ Qualità, formato e output

| Opzione | Valori |
|--------|--------|
| Risoluzione | Migliore · 4K · 1440p · 1080p · 720p · 480p · 360p · Solo audio |
| Frequenza dei fotogrammi | Originale · 24 · 30 · 60 (selezione dello stream, **nessuna ricodifica**) |
| Contenitore | MP4 · MKV |
| Estrazione audio | MP3 · M4A · WAV · FLAC (bitrate selezionabile) |
| Sottotitoli | `.srt` / `.vtt`, manuali e automatici, per lingua |
| Metadati | Titolo, durata, miniature incorporate nel file |

### ⚡ Coda e gestione dei download

| Funzionalità | Dettagli |
|---------|---------|
| Download concorrenti | 1–10 attivi contemporaneamente (predefinito 3), gli altri in coda |
| Limite di velocità | Limite globale facoltativo, condiviso dai download attivi (0 = illimitato) |
| Ripetizione automatica | 0–10 tentativi (predefinito 3) con backoff |
| Ripresa | I download interrotti riprendono da dove si erano fermati |
| Controllo per attività | Pausa · Ripresa · Annulla · Riprova |
| Azioni di gruppo | Pausa tutto · Riprendi tutto · Svuota i completati |
| Persistenza | Coda ripristinata dopo chiusura o crash |
| Al termine | Notifica + suono · apri file o cartella · spegnimento del PC facoltativo |

### 🎨 Interfaccia, lingua e temi

| Funzionalità | Dettagli |
|---------|---------|
| Lingue | Inglese (LTR) e arabo (RTL), cambio istantaneo, senza riavvio |
| Temi | Chiaro · Scuro · Sistema, più un colore accent personalizzato (predefinito oro `#F5B700`) |
| Tipografia | Famiglia Rubik con pesi espliciti |
| Icone | QtAwesome (Font Awesome) ovunque |
| Finestra di cronologia | Elenco completo con ricerca e nuovo download |
| Vassoio di sistema | Riduci a icona nel vassoio con azioni rapide |
| Stato vuoto | Segnaposto guidato "nessun download ancora" |

### 🔧 Impostazioni avanzate

| Funzionalità | Dettagli |
|---------|---------|
| Cookie | File `cookies.txt`, o lettura diretta da Firefox / Chrome / Edge |
| Proxy | Stringa proxy HTTP(S) / SOCKS |
| Modello del nome file | Predefinito `{platform} - {title} - {date}` |
| Aggiornatore yt-dlp | Controlla PyPI, scarica la wheel, verifica **SHA-256**, esegue un test funzionale e **ripristina automaticamente** in caso di fallimento |
| Predefiniti | Qualità, FPS, contenitore, formato/qualità audio |
| Controllo aggiornamenti all'avvio | Attivabile o disattivabile |

---

## 🎚️ Come funziona la selezione della qualità

LumaGrab costruisce una stringa di formato yt-dlp a partire dalle tue scelte di Qualità + FPS + Contenitore. Le regole, in ordine:

1. **La risoluzione è sacra.** Ogni alternativa riporta l'ancoraggio per l'altezza che hai richiesto; un filtro sul fotogramma o sul codec non può mai abbassarla.
2. **Il FPS è una cortesia, non un vincolo.** Un filtro FPS si applica *solo* all'altezza esattamente richiesta; se il video non ha quel FPS, LumaGrab torna al miglior stream a quell'altezza.
3. **Avvisare invece di degradare silenziosamente.** Se l'analisi mostra che il FPS o la risoluzione richiesti non sono disponibili, ricevi una finestra di avviso prima che il download inizi — la qualità viene mantenuta come richiesto.
4. **Preferire H.264 dentro MP4, solo alla stessa altezza.** Le alternative `avc1`/`avc3` vengono inserite *prima* di quelle generiche così Esplora file può creare le miniature; se H.264 non esiste a quell'altezza esatta, la selezione passa a qualsiasi codec. Saltato del tutto per **Migliore** (nessun ancoraggio sull'altezza) e per i contenitori diversi da MP4.
5. **Ripiego a file singolo.** Se `ffmpeg` non è disponibile, la stessa scala viene applicata ai formati progressivi (video + audio in un unico file).

---

## ❓ Domande frequenti

<details>
<summary><b>Perché i miei video non mostrano miniature in Esplora file?</b></summary>

<br/>

Le miniature video di Esplora file richiedono un codec che il programma comprenda. I file **AV1** (e VP9) mostrano un'icona generica a meno che non sia installata la gratuita <b>"Estensione video AV1"</b> dal Microsoft Store.

Cosa fa LumaGrab al riguardo:

- In MP4 **preferisce H.264 esattamente alla risoluzione che hai richiesto**, così i nuovi download sono compatibili con le miniature quando la piattaforma offre H.264 a quella risoluzione (la maggior parte dei video lo fa fino a 720p, molti fino a 1080p).
- **Non scambia mai la risoluzione per il codec** — se a quell'altezza esistono solo AV1/VP9, vince la qualità e ottieni comunque un download senza avvisi.

Per fare in modo che anche i file AV1 **già esistenti** mostrino le miniature, installa **Estensione video AV1** dal Microsoft Store (gratuita, ~15 MB). Nessun nuovo download, nessuna perdita di qualità.

</details>

<details>
<summary><b>Devo avere Python o FFmpeg installati?</b></summary>

<br/>

No. Il pacchetto Windows precompilato include tutto. Al primo avvio LumaGrab estrae il file allegato <code>files/ffmpeg-*.7z</code> nella sua cartella dati usando <code>7zr.exe</code> allegato; scaricare una build ufficiale è solo un ripiego estremo. Puoi anche inserire <code>ffmpeg.exe</code>/<code>ffprobe.exe</code> in <code>assets/bin/</code>.

</details>

<details>
<summary><b>Come si comportano le playlist?</b></summary>

<br/>

L'URL di una playlist viene analizzato in modo piatto (veloce), poi reso come un <b>gruppo collassabile</b> con una card per ciascun video al di sotto. Espandi o comprimi il gruppo e scarica tutto o solo gli elementi che selezioni.

</details>

---

## 🛠️ Stack tecnologico

| Livello | Tecnologia |
|-------|------------|
| Linguaggio | Python 3.10+ |
| Interfaccia | PySide6 (Qt 6) |
| Motore di download | yt-dlp (come libreria Python) |
| Elaborazione media | ffmpeg / ffprobe (inclusi) |
| Icone | QtAwesome (Font Awesome) |
| Archiviazione | SQLite (cronologia + coda) e JSON (impostazioni) |
| Tag audio | mutagen |
| HTTP | requests |
| Vassoio e suono | QSystemTrayIcon + QSoundEffect |
| Packaging | PyInstaller (onedir) |

---

## 📋 Requisiti

| Componente | Versione |
|-----------|---------|
| Python | 3.10 o successiva |
| PySide6 | 6.6 o successiva |
| yt-dlp | 2025.1.1 o successiva |
| QtAwesome | 1.4 o successiva |
| ffmpeg | Incluso — estratto offline da `files/`; funzionano anche `PATH` e `assets/bin/` |

---

## 📦 Installazione

### Windows — precompilato

1. Scarica `LumaGrab-0.1.1-win64.zip` da [Releases](https://github.com/billelaggab/lumagrab/releases).
2. Estrailo dove preferisci.
3. Esegui `LumaGrab.exe` — non serve installare Python né FFmpeg.

### Da sorgente (sviluppo)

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

### Modalità portabile

Crea un file vuoto chiamato `portable.flag` accanto a `main.py` (o accanto all'eseguibile). Tutti i dati verranno poi scritti in `./data/` invece che in `%LOCALAPPDATA%`.

> **FFmpeg — automatico e offline:** nessuna copia manuale e nessuna installazione aggiuntiva. Al primo avvio il file allegato `files/ffmpeg-git-essentials.7z` viene estratto con `assets/bin/7zr.exe` allegato nella cartella dati dell'utente (`%LOCALAPPDATA%\...\bin`, oppure `./data/bin` in modalità portabile). Scaricare una build ufficiale avviene solo in estrema emergenza.

---

## 🏗️ Creazione dell'eseguibile

```bash
python -m PyInstaller build/lumagrab.spec --noconfirm
```

Output: `dist\LumaGrab\LumaGrab.exe` più la cartella `_internal\` — **copia l'intera cartella**, l'eseguibile da solo non si avvia. La build raccoglie PySide6, yt-dlp, gli asset di QtAwesome, icone, font, suoni e gli archivi offline di ffmpeg/yt-dlp.

---

## 🧪 Test

**144 test automatizzati distribuiti in 17 moduli di test**, che coprono il costruttore dei formati, la coda, le chiavi i18n, il traduttore, il gestore dei temi, le icone, le playlist, gli appunti, l'aggiornatore, il rilevamento di ffmpeg e altro ancora.

```bash
# Run everything
python -m pytest -q

# Verbose
python -m pytest tests/ -v

# With coverage
pip install pytest-cov
python -m pytest tests/ --cov=app --cov-report=html
```

I test sono offline per design: nessun accesso alla rete, nessun download reale.

---

## 📁 Struttura del progetto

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

## 📚 Documentazione

La cartella `docs/` contiene l'intera documentazione tecnica (in arabo):

| Documento | Argomento |
|-----|-------|
| [`01-overview.md`](docs/01-overview.md) | Ambito, obiettivi e terminologia |
| [`02-architecture.md`](docs/02-architecture.md) | Architettura a livelli e flusso dei dati |
| [`03-project-structure.md`](docs/03-project-structure.md) | Cartelle e responsabilità dei moduli |
| [`04-data-models.md`](docs/04-data-models.md) | `DownloadTask`, `AppSettings`, schema SQLite |
| [`05-ytdlp-integration.md`](docs/05-ytdlp-integration.md) | Motore, opzioni, hook, selezione dei formati |
| [`06-queue-and-concurrency.md`](docs/06-queue-and-concurrency.md) | Gestore della coda, worker, ripetizioni |
| [`07-ui-i18n-themes.md`](docs/07-ui-i18n-themes.md) | Interfaccia, RTL, traduzioni, temi |
| [`08-storage-and-settings.md`](docs/08-storage-and-settings.md) | Impostazioni, cartelle dati, modalità portabile |
| [`09-updater.md`](docs/09-updater.md) | Auto-aggiornamento di yt-dlp con ripristino |
| [`10-testing.md`](docs/10-testing.md) | Strategia e convenzioni dei test |
| [`11-build-and-release.md`](docs/11-build-and-release.md) | Packaging e checklist di rilascio |
| [`12-risks-and-legal.md`](docs/12-risks-and-legal.md) | Rischi, conformità, note legali |
| [`13-roadmap.md`](docs/13-roadmap.md) | Fasi e idee future |

---

## 🗺️ Piano di sviluppo

| Fase | Nome | Stato | Contenuto |
|-------|------|--------|---------|
| 1️⃣ | Nucleo | ✅ Completato | Motore + download di un singolo URL + interfaccia base |
| 2️⃣ | Coda | ✅ Completato | Concorrenza + ripresa + ripetizioni + impostazioni |
| 3️⃣ | Contenuti | ✅ Completato | Playlist + miniature + appunti + trascinamento |
| 4️⃣ | Esperienza | ✅ Completato | Lingue + RTL + temi + cronologia + notifiche |
| 5️⃣ | Rilascio | ✅ Completato | Aggiornatore + packaging + modalità portabile + test |
| 6️⃣ | Rifinitura | 🔄 In corso | Icone QtAwesome, Rubik, card delle playlist, avvisi qualità/FPS, codec compatibile con Esplora file |

**Idea in valutazione:** altre fonti di sottotitoli, limiti di velocità per singolo download, pianificazione, cookie dal profilo del browser, lingue aggiuntive.

---

## 🤝 Contribuire

I contributi sono ben accetti. Prima di iniziare, leggi:

- 📖 [`docs/02-architecture.md`](docs/02-architecture.md) — come si incastrano i livelli
- 📖 [`docs/03-project-structure.md`](docs/03-project-structure.md) — dove va collocato il nuovo codice
- 📖 [`docs/10-testing.md`](docs/10-testing.md) — come vengono scritti i test

Ti chiediamo di mantenere la suite verde (`python -m pytest -q`), di eseguire `ruff` sul nuovo codice e di aggiungere test per qualsiasi cambiamento di comportamento.

### 🌍 Aggiungere una traduzione

Le traduzioni si trovano accanto a questo file come `README.<code>.md` e devono:

1. Mantenere **le stesse sezioni, lo stesso ordine e le stesse tabelle** di [`README.md`](README.md) (la fonte della verità).
2. Riportare l'intera barra delle lingue in alto (aggiungi il tuo link lì, in grassetto nel tuo file).
3. Lasciare intatti comandi, percorsi, badge, URL e riferimenti alle immagini — riusa `docs/Images/HomeEN.PNG` a meno che non esista una schermata nella tua lingua.
4. Ricostruire l'indice in modo che ogni collegamento corrisponda all'ancora che GitHub genera dal tuo titolo tradotto (minuscole, emoji rimosse, spazi → `-`).
5. Mantenere la riga di sincronizzazione (`🔄 Synced with …`) puntata al commit in cui la traduzione corrispondeva per ultima volta alla fonte.

Poi apri una pull request che aggiunge il tuo file e lo collega da ogni barra delle lingue.

---

## 📄 Licenza

Questo progetto è rilasciato sotto **Licenza MIT** — vedi [`LICENSE`](LICENSE) e [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) per i componenti di terze parti.

---

## ⚖️ Avviso legale

> ⚠️ LumaGrab è progettato per scaricare contenuti di tua proprietà o che hai il permesso di scaricare. Non supporta il cracking dei DRM, l'aggiramento degli accessi né il pagamento di abbonamenti al tuo posto. Gli utenti sono responsabili del rispetto dei Termini di servizio di ogni piattaforma e delle leggi sul copyright del proprio paese.

---

<p align="center">
  <b>Fatto con ❤️ da Billel Aggab</b> • 2026
</p>

<p align="center">
  <a href="https://github.com/billelaggab/lumagrab">⭐ GitHub</a> •
  <a href="https://github.com/billelaggab/lumagrab/releases">📦 Releases</a> •
  <a href="https://github.com/billelaggab/lumagrab/issues">🐛 Issues</a>
</p>
