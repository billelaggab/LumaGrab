# 🎯 LumaGrab

> **« Saisis la lumière. Garde l’instant. »**

<p align="center">
  <b>Application de bureau pour télécharger des vidéos et de l’audio</b> • Bâtie sur <b>yt-dlp</b>, <b>ffmpeg</b> et <b>PySide6</b>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.ar.md">العربية</a> · <a href="README.es.md">Español</a> · <a href="README.pt-BR.md">Português</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <b>Français</b> · <a href="README.de.md">Deutsch</a> · <a href="README.fa.md">فارسی</a> · <a href="README.it.md">Italiano</a> · <a href="README.zh-CN.md">中文</a>
</p>

> 🔄 **Synchronisé avec [README.md](README.md) · commit 300a0f2**

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/PySide6-6.6+-green?style=for-the-badge&logo=qt" alt="PySide6 6.6+"/>
  <img src="https://img.shields.io/badge/yt--dlp-latest-orange?style=for-the-badge" alt="yt-dlp"/>
  <img src="https://img.shields.io/badge/ffmpeg-bundled-red?style=for-the-badge&logo=ffmpeg" alt="ffmpeg"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="MIT License"/>
  <img src="https://img.shields.io/badge/Tests-144%20passing-brightgreen?style=for-the-badge" alt="144 tests passing"/>
</p>

---

## 📸 Capture d’écran

> Capture réalisée dans le **thème sombre** (l’application propose aussi un thème clair et une option « suivre le système »).

<p align="center">
  <img src="docs/Images/HomeEN.PNG" alt="Écran d’accueil de LumaGrab — anglais, thème sombre" width="800"/>
  <br/>
  <em>Écran d’accueil — <b>anglais (LTR) · Thème sombre</b></em>
</p>

> ℹ️ **Note :** l’interface de l’application elle-même n’est disponible qu’en anglais et en arabe ; la capture ci-dessus est en anglais.

---

## 📑 Table des matières

- [✨ Présentation](#-présentation)
- [🌟 Points forts](#-points-forts)
- [🚀 Référence des fonctionnalités](#-référence-des-fonctionnalités)
- [🎚️ Fonctionnement de la sélection de la qualité](#%EF%B8%8F-fonctionnement-de-la-sélection-de-la-qualité)
- [❓ Foire aux questions](#-foire-aux-questions)
- [🛠️ Pile technologique](#%EF%B8%8F-pile-technologique)
- [📋 Prérequis](#-prérequis)
- [📦 Installation](#-installation)
- [🏗️ Création de l’exécutable](#%EF%B8%8F-création-de-lexécutable)
- [🧪 Tests](#-tests)
- [📁 Structure du projet](#-structure-du-projet)
- [📚 Documentation](#-documentation)
- [🗺️ Feuille de route](#%EF%B8%8F-feuille-de-route)
- [🤝 Contribution](#-contribution)
- [📄 Licence](#-licence)
- [⚖️ Mention légale](#%EF%B8%8F-mention-légale)

---

## ✨ Présentation

LumaGrab est une application de bureau pour télécharger des vidéos et de l’audio depuis toute plateforme prise en charge par `yt-dlp` — YouTube, Instagram, TikTok, Facebook et d’autres — ainsi que par liens HTTP directs.

`yt-dlp` est utilisé en tant que **bibliothèque Python** (aucune commande shell), `ffmpeg` s’occupe du traitement des médias (fusion des flux, extraction de l’audio, sous-titres), et **PySide6 (Qt 6)** fournit une interface native multiplateforme avec prise en charge complète de l’**arabe RTL**.

**Emplacements des données**

| Élément | Emplacement |
|------|-------|
| Paramètres et données | `%LOCALAPPDATA%\BillelAggab\LumaGrab\` (Windows) |
| Mode portable | `./data/` à côté de l’exécutable (voir ci-dessous) |
| Historique et file d’attente | `history.db` (SQLite) — restauré après un redémarrage ou un plantage |
| Fichier de paramètres | `settings.json` (JSON) |

---

## 🌟 Points forts

| Point fort | Ce qu’il fait |
|-----------|--------------|
| 📚 **Cartes de playlist** | Une playlist est analysée une seule fois, puis affichée sous forme d’en-tête de groupe repliable qui se déploie en une carte par vidéo — tout télécharger ou faire une sélection. |
| 🎚️ **Qualité dans la barre de commandes** | Les menus déroulants de qualité et de FPS se trouvent juste à côté du champ URL, initialisés avec vos valeurs par défaut des Réglages ; aucun dialogue nécessaire. |
| ⚡ **Cartes de file instantanées** | La carte apparaît dès que vous collez un lien, dans un état « Analyse… », puis renseigne le titre, la plateforme et la miniature dès que l’analyse revient. |
| ⚠️ **Avertissement de compatibilité** | Si le FPS ou la résolution demandé n’est pas disponible pour cette vidéo, LumaGrab conserve la résolution et vous avertit *avant* le téléchargement. |
| 🖼️ **Codec compatible avec l’Explorateur** | Pour une sortie MP4, LumaGrab préfère H.264 *uniquement à la résolution demandée* — ainsi l’Explorateur Windows peut générer les miniatures. Jamais de baisse de résolution. |
| 🎨 **Icônes QtAwesome** | Des icônes vectorielles cohérentes dans toute l’interface (boutons, badges, dialogues, zone de notification), actualisées en direct lorsque le thème change. |
| 🔤 **Police Rubik** | Une seule famille, bien hintée, pour les deux écritures, avec un poids explicite dans l’interface. |
| 🌗 **Trois thèmes** | Clair · Sombre · Système — plus une couleur d’accent personnalisée. |

---

## 🚀 Référence des fonctionnalités

### 📥 Ajout de contenu

| Fonctionnalité | Détails |
|---------|---------|
| Vidéo unique | Collez un lien et appuyez sur **Ajouter** |
| Playlist | Détectée automatiquement → choisissez la liste entière ou des éléments individuels |
| URL multiples | Une URL par ligne dans le même champ |
| Glisser-déposer | Déposez des liens n’importe où sur la fenêtre |
| Surveillant du presse-papiers | Détecte les liens au fur et à mesure de leur copie, avec un aperçu avant ajout (peut être désactivé) |
| Liens HTTP directs | Requêtes `Range` avec reprise `.part` pour les fichiers hors YouTube |
| Miniatures | Chargées à la demande avec un cache sur disque |
| Dossier de sauvegarde | Valeur globale par défaut ou un dossier par tâche |
| Protection contre les doublons | `download_archive` afin qu’une vidéo ne soit jamais téléchargée deux fois (facultatif) |

### 🎚️ Qualité, format et sortie

| Option | Valeurs |
|--------|--------|
| Résolution | Meilleure · 4K · 1440p · 1080p · 720p · 480p · 360p · Audio uniquement |
| Fréquence d’images | Originale · 24 · 30 · 60 (sélection de flux, **sans ré-encodage**) |
| Conteneur | MP4 · MKV |
| Extraction audio | MP3 · M4A · WAV · FLAC (débit sélectionnable) |
| Sous-titres | `.srt` / `.vtt`, manuels et automatiques, par langue |
| Métadonnées | Titre, durée, miniatures intégrées au fichier |

### ⚡ File d’attente et gestion des téléchargements

| Fonctionnalité | Détails |
|---------|---------|
| Téléchargements simultanés | 1 à 10 en même temps (3 par défaut), le reste en file d’attente |
| Limite de vitesse | Plafond global facultatif, partagé entre les téléchargements actifs (0 = illimité) |
| Réessai automatique | 0 à 10 tentatives (3 par défaut) avec backoff |
| Reprise | Les téléchargements interrompus reprennent là où ils s’étaient arrêtés |
| Contrôle par tâche | Pause · Reprise · Annulation · Réessai |
| Actions groupées | Tout mettre en pause · Tout reprendre · Effacer les éléments terminés |
| Persistance | File d’attente restaurée après arrêt ou plantage |
| Après la fin | Notification + son · ouvrir le fichier ou le dossier · arrêt du PC facultatif |

### 🎨 Interface, langues et thèmes

| Fonctionnalité | Détails |
|---------|---------|
| Langues | Anglais (LTR) et arabe (RTL), changement instantané, sans redémarrage |
| Thèmes | Clair · Sombre · Système, plus une couleur d’accent personnalisée (or par défaut `#F5B700`) |
| Typographie | Famille Rubik avec des poids explicites |
| Icônes | QtAwesome (Font Awesome) partout |
| Dialogue d’historique | Liste complète avec recherche et retéléchargement |
| Zone de notification | Minimiser dans la zone de notification avec actions rapides |
| État vide | Emplacement d’aide « aucun téléchargement pour l’instant » |

### 🔧 Réglages avancés

| Fonctionnalité | Détails |
|---------|---------|
| Cookies | Fichier `cookies.txt`, ou lecture directe depuis Firefox / Chrome / Edge |
| Proxy | Chaîne de proxy HTTP(S) / SOCKS |
| Modèle de nom de fichier | `{platform} - {title} - {date}` par défaut |
| Mise à jour de yt-dlp | Vérifie PyPI, télécharge la wheel, vérifie le **SHA-256**, lui fait passer un test de fumée et **rétablit automatiquement** en cas d’échec |
| Préréglages par défaut | Qualité, FPS, conteneur, format/qualité audio |
| Vérification de mise à jour au démarrage | Activable |

---

## 🎚️ Fonctionnement de la sélection de la qualité

LumaGrab construit une chaîne de format yt-dlp à partir de vos choix Qualité + FPS + Conteneur. Les règles, dans l’ordre :

1. **La résolution est sacrée.** Chaque alternative porte l’ancre pour la hauteur demandée ; un filtre de fréquence d’images ou de codec ne peut jamais l’abaisser.
2. **Le FPS est une courtoisie, pas une contrainte.** Un filtre FPS ne s’applique *que* à la hauteur exactement demandée ; si la vidéo n’a pas ce FPS, LumaGrab retombe sur le meilleur flux à cette hauteur.
3. **Avertir plutôt que de réduire silencieusement.** Si l’analyse montre que le FPS ou la résolution demandé n’est pas disponible, vous obtenez un dialogue d’avertissement avant le début du téléchargement — la qualité est conservée comme demandé.
4. **Préférer H.264 dans le MP4, à la même hauteur uniquement.** Les alternatives `avc1`/`avc3` sont insérées *avant* les génériques afin que l’Explorateur puisse créer une miniature du fichier ; si H.264 n’existe pas à cette hauteur exacte, la sélection se porte sur n’importe quel codec. Ignoré entièrement pour **Meilleure** (sans ancre de hauteur) et pour les conteneurs non MP4.
5. **Repli sur un fichier unique.** Si `ffmpeg` n’est pas disponible, la même échelle s’applique aux formats progressifs (vidéo + audio dans un seul fichier).

---

## ❓ Foire aux questions

<details>
<summary><b>Pourquoi mes vidéos n’affichent-elles pas de miniatures dans l’Explorateur Windows ?</b></summary>

<br/>

Les miniatures vidéo de l’Explorateur ont besoin d’un codec qu’il comprend. Les fichiers **AV1** (et VP9) affichent une icône générique sauf si l’extension gratuite <b>« AV1 Video Extension »</b> du Microsoft Store est installée.

Ce que LumaGrab fait à ce sujet :

- Dans le MP4, il **préfère H.264 exactement à la résolution que vous avez demandée**, afin que les nouveaux téléchargements soient compatibles avec les miniatures quand la plateforme y propose H.264 (la plupart des vidéos le proposent jusqu’à 720p, beaucoup jusqu’à 1080p).
- Il **ne troque jamais la résolution contre le codec** — si seuls AV1/VP9 existent à la hauteur choisie, la qualité l’emporte et vous obtenez toujours un téléchargement sans avertissement.

Pour que les fichiers AV1 **existants** puissent aussi avoir des miniatures, installez **AV1 Video Extension** depuis le Microsoft Store (gratuit, ~15 MB). Aucun retéléchargement, aucune perte de qualité.

</details>

<details>
<summary><b>Ai-je besoin de Python ou FFmpeg installés ?</b></summary>

<br/>

Non. Le paquet Windows précompilé embarque tout. Au premier lancement, LumaGrab extrait le <code>files/ffmpeg-*.7z</code> embarqué dans son dossier de données à l’aide du <code>7zr.exe</code> embarqué ; le téléchargement d’une build officielle n’est qu’un recours de dernier ressort. Vous pouvez aussi déposer <code>ffmpeg.exe</code>/<code>ffprobe.exe</code> dans <code>assets/bin/</code>.

</details>

<details>
<summary><b>Comment se comportent les playlists ?</b></summary>

<br/>

Une URL de playlist est analysée de façon plate (rapide), puis rendue sous forme d’**en-tête de groupe repliable** avec une carte par vidéo en dessous. Dépliez ou repliez le groupe, et téléchargez tout ou uniquement les éléments que vous cochez.

</details>

---

## 🛠️ Pile technologique

| Couche | Technologie |
|-------|------------|
| Langage | Python 3.10+ |
| Interface | PySide6 (Qt 6) |
| Moteur de téléchargement | yt-dlp (en bibliothèque Python) |
| Traitement média | ffmpeg / ffprobe (embarqué) |
| Icônes | QtAwesome (Font Awesome) |
| Stockage | SQLite (historique + file) et JSON (paramètres) |
| Étiquetage audio | mutagen |
| HTTP | requests |
| Zone de notification et son | QSystemTrayIcon + QSoundEffect |
| Packaging | PyInstaller (onedir) |

---

## 📋 Prérequis

| Composant | Version |
|-----------|---------|
| Python | 3.10 ou plus récent |
| PySide6 | 6.6 ou plus récent |
| yt-dlp | 2025.1.1 ou plus récent |
| QtAwesome | 1.4 ou plus récent |
| ffmpeg | Embarqué — extrait hors ligne depuis `files/` ; `PATH` et `assets/bin/` fonctionnent aussi |

---

## 📦 Installation

### Windows — précompilé

1. Téléchargez `LumaGrab-0.1.1-win64.zip` depuis [Releases](https://github.com/billelaggab/lumagrab/releases).
2. Décompressez-le où vous voulez.
3. Lancez `LumaGrab.exe` — aucune installation de Python ni de FFmpeg requise.

### Depuis les sources (développement)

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

### Mode portable

Créez un fichier vide nommé `portable.flag` à côté de `main.py` (ou à côté de l’exécutable). Toutes les données sont alors écrites dans `./data/` au lieu de `%LOCALAPPDATA%`.

> **FFmpeg — automatique et hors ligne :** aucune copie manuelle ni installation supplémentaire. Au premier lancement, l’archive embarquée `files/ffmpeg-git-essentials.7z` est extraite avec le `assets/bin/7zr.exe` embarqué vers le dossier de données de l’utilisateur (`%LOCALAPPDATA%\...\bin`, ou `./data/bin` en mode portable). Le téléchargement d’une build officielle n’a lieu qu’en dernier recours.

---

## 🏗️ Création de l’exécutable

```bash
python -m PyInstaller build/lumagrab.spec --noconfirm
```

Sortie : `dist\LumaGrab\LumaGrab.exe` plus le dossier `_internal\` — **copiez tout le dossier**, l’exécutable ne tourne pas seul. La compilation rassemble PySide6, yt-dlp, les ressources QtAwesome, les icônes, les polices, les sons et les archives hors ligne ffmpeg/yt-dlp.

---

## 🧪 Tests

**144 tests automatisés répartis en 17 modules de tests**, couvrant le générateur de formats, la file d’attente, les clés i18n, le traducteur, le gestionnaire de thèmes, les icônes, les playlists, le presse-papiers, le programme de mise à jour, la détection de ffmpeg et bien plus encore.

```bash
# Run everything
python -m pytest -q

# Verbose
python -m pytest tests/ -v

# With coverage
pip install pytest-cov
python -m pytest tests/ --cov=app --cov-report=html
```

Les tests sont hors ligne par conception : aucun accès réseau, aucun vrai téléchargement.

---

## 📁 Structure du projet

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

Le dossier `docs/` contient la documentation technique complète (en arabe) :

| Doc | Sujet |
|-----|-------|
| [`01-overview.md`](docs/01-overview.md) | Périmètre, objectifs et terminologie |
| [`02-architecture.md`](docs/02-architecture.md) | Architecture en couches et flux de données |
| [`03-project-structure.md`](docs/03-project-structure.md) | Dossiers et responsabilités des modules |
| [`04-data-models.md`](docs/04-data-models.md) | `DownloadTask`, `AppSettings`, schéma SQLite |
| [`05-ytdlp-integration.md`](docs/05-ytdlp-integration.md) | Moteur, options, hooks, sélection des formats |
| [`06-queue-and-concurrency.md`](docs/06-queue-and-concurrency.md) | Gestionnaire de file, workers, réessais |
| [`07-ui-i18n-themes.md`](docs/07-ui-i18n-themes.md) | Interface, RTL, traductions, thèmes |
| [`08-storage-and-settings.md`](docs/08-storage-and-settings.md) | Paramètres, dossiers de données, mode portable |
| [`09-updater.md`](docs/09-updater.md) | Auto-mise à jour de yt-dlp avec retour arrière |
| [`10-testing.md`](docs/10-testing.md) | Stratégie et conventions de test |
| [`11-build-and-release.md`](docs/11-build-and-release.md) | Packaging et liste de contrôle de publication |
| [`12-risks-and-legal.md`](docs/12-risks-and-legal.md) | Risques, conformité, mentions légales |
| [`13-roadmap.md`](docs/13-roadmap.md) | Phases et idées futures |

---

## 🗺️ Feuille de route

| Phase | Nom | Statut | Contenu |
|-------|------|--------|---------|
| 1️⃣ | Cœur | ✅ Terminé | Moteur + téléchargement d’une URL + interface de base |
| 2️⃣ | File d’attente | ✅ Terminé | Concurrence + reprise + réessais + paramètres |
| 3️⃣ | Contenu | ✅ Terminé | Playlists + miniatures + presse-papiers + glisser-déposer |
| 4️⃣ | Expérience | ✅ Terminé | Langues + RTL + thèmes + historique + notifications |
| 5️⃣ | Publication | ✅ Terminé | Mise à jour + packaging + mode portable + tests |
| 6️⃣ | Finitions | 🔄 En cours | Icônes QtAwesome, Rubik, cartes de playlist, avertissements qualité/FPS, codec compatible avec l’Explorateur |

**Idées en cours de réflexion :** davantage de sources de sous-titres, limites de vitesse par téléchargement, planification, cookies de profil de navigateur, langues supplémentaires.

---

## 🤝 Contribution

Les contributions sont bienvenues. Avant de commencer, lisez :

- 📖 [`docs/02-architecture.md`](docs/02-architecture.md) — comment les couches s’articulent
- 📖 [`docs/03-project-structure.md`](docs/03-project-structure.md) — où placer le nouveau code
- 📖 [`docs/10-testing.md`](docs/10-testing.md) — comment les tests sont écrits

Merci de garder la suite verte (`python -m pytest -q`), de lancer `ruff` sur le nouveau code et d’ajouter des tests pour tout changement de comportement.

### 🌍 Ajouter une traduction

Les traductions se trouvent à côté de ce fichier sous le nom `README.<code>.md` et doivent :

1. Conserver les **mêmes sections, le même ordre et les mêmes tableaux** que [`README.md`](README.md) (la source de vérité).
2. Porter la barre de langues complète en haut (ajoutez-y votre lien, en gras dans votre propre fichier).
3. Laisser intacts les commandes, les chemins, les badges, les URL et les références d’images — réutilisez `docs/Images/HomeEN.PNG` sauf si une capture d’écran dans votre langue existe.
4. Reconstruire le sommaire afin que chaque lien corresponde à l’ancre que GitHub génère depuis votre titre traduit (minuscules, emoji supprimés, espaces → `-`).
5. Conserver la ligne de synchronisation (`🔄 Synced with …`) pointant vers le commit où la traduction a correspondu pour la dernière fois à la source.

Ouvrez ensuite une pull request qui ajoute votre fichier et le relie depuis chaque barre de langues.

---

## 📄 Licence

Ce projet est sous licence **MIT License** — voir [`LICENSE`](LICENSE) et [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) pour les composants tiers.

---

## ⚖️ Mention légale

> ⚠️ LumaGrab est conçu pour télécharger des contenus dont vous êtes propriétaire ou que vous avez le droit de télécharger. Il ne prend pas en charge le contournement du DRM, celui des connexions, ni le paiement d’abonnements en votre nom. Les utilisateurs sont responsables du respect des conditions d’utilisation de chaque plateforme et des lois sur le droit d’auteur de leur pays.

---

<p align="center">
  <b>Fait avec ❤️ par Billel Aggab</b> • 2026
</p>

<p align="center">
  <a href="https://github.com/billelaggab/lumagrab">⭐ GitHub</a> •
  <a href="https://github.com/billelaggab/lumagrab/releases">📦 Releases</a> •
  <a href="https://github.com/billelaggab/lumagrab/issues">🐛 Issues</a>
</p>
