# 🎯 LumaGrab

> **"Captura la luz. Conserva el momento."**

<p align="center">
  <b>Aplicación de escritorio para descargar videos y audio</b> • Basada en <b>yt-dlp</b>, <b>ffmpeg</b> y <b>PySide6</b>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.ar.md">العربية</a> · <b>Español</b> · <a href="README.pt-BR.md">Português</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.fa.md">فارسی</a> · <a href="README.it.md">Italiano</a> · <a href="README.zh-CN.md">中文</a>
</p>

> 🔄 **Sincronizado con [README.md](README.md) · commit 9fa5e8a**

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/PySide6-6.6+-green?style=for-the-badge&logo=qt" alt="PySide6 6.6+"/>
  <img src="https://img.shields.io/badge/yt--dlp-latest-orange?style=for-the-badge" alt="yt-dlp"/>
  <img src="https://img.shields.io/badge/ffmpeg-bundled-red?style=for-the-badge&logo=ffmpeg" alt="ffmpeg"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="MIT License"/>
  <img src="https://img.shields.io/badge/Tests-144%20passing-brightgreen?style=for-the-badge" alt="144 tests passing"/>
</p>

---

## 📸 Captura

> Capturada con el **tema oscuro** (la aplicación también incluye un tema claro y una opción de "seguir al sistema").

<p align="center">
  <img src="docs/Images/HomeEN.PNG" alt="Pantalla de inicio de LumaGrab — inglés, tema oscuro" width="800"/>
  <br/>
  <em>Pantalla de inicio — <b>Inglés (LTR) · Tema oscuro</b></em>
</p>

> **Nota:** la interfaz de la propia aplicación solo está disponible en inglés y árabe.

---

## 📑 Índice

- [✨ Descripción general](#-descripción-general)
- [🌟 Aspectos destacados](#-aspectos-destacados)
- [🚀 Referencia de funciones](#-referencia-de-funciones)
- [🎚️ Cómo funciona la selección de calidad](#%EF%B8%8F-cómo-funciona-la-selección-de-calidad)
- [❓ Preguntas frecuentes](#-preguntas-frecuentes)
- [🛠️ Tecnologías utilizadas](#%EF%B8%8F-tecnologías-utilizadas)
- [📋 Requisitos](#-requisitos)
- [📦 Instalación](#-instalación)
- [🏗️ Compilar el ejecutable](#%EF%B8%8F-compilar-el-ejecutable)
- [🧪 Pruebas](#-pruebas)
- [📁 Estructura del proyecto](#-estructura-del-proyecto)
- [📚 Documentación](#-documentación)
- [🗺️ Hoja de ruta](#%EF%B8%8F-hoja-de-ruta)
- [🤝 Contribuciones](#-contribuciones)
- [📄 Licencia](#-licencia)
- [⚖️ Aviso legal](#%EF%B8%8F-aviso-legal)

---

## ✨ Descripción general

LumaGrab es una aplicación de escritorio para descargar videos y audio de cualquier plataforma compatible con `yt-dlp` — YouTube, Instagram, TikTok, Facebook y otras — además de enlaces HTTP directos.

`yt-dlp` se usa como **biblioteca de Python** (sin comandos de shell), `ffmpeg` se encarga de los trabajos con medios (fusionar flujos, extraer audio, subtítulos) y **PySide6 (Qt 6)** proporciona una interfaz nativa multiplataforma con soporte completo de **árabe RTL**.

**Ubicación de los datos**

| Qué | Dónde |
|------|-------|
| Configuración y datos | `%LOCALAPPDATA%\BillelAggab\LumaGrab\` (Windows) |
| Modo portátil | `./data/` junto al ejecutable (ver más abajo) |
| Historial y cola | `history.db` (SQLite) — se restaura tras reiniciar o tras una caída |
| Archivo de configuración | `settings.json` (JSON) |

---

## 🌟 Aspectos destacados

| Aspecto destacado | Qué hace |
|-----------|--------------|
| 📚 **Tarjetas de listas de reproducción** | Una lista de reproducción se analiza una sola vez y luego se muestra como un grupo plegable que se expande en una tarjeta por video: descarga todo o solo una selección. |
| 🎚️ **Calidad en la barra de comandos** | Los desplegables de calidad y FPS están justo al lado del campo de URL, con los valores predeterminados de tu configuración; no hace falta ningún diálogo. |
| ⚡ **Tarjetas de cola instantáneas** | La tarjeta aparece en cuanto pegas un enlace, en un estado "Analizando", y se completa con el título, la plataforma y la miniatura cuando termina el análisis. |
| ⚠️ **Aviso de compatibilidad** | Si el FPS o la resolución solicitados no están disponibles para ese video, LumaGrab conserva la resolución y te avisa *antes* de descargar. |
| 🖼️ **Códec compatible con el explorador** | Para la salida MP4, LumaGrab prefiere H.264 *solo en la resolución solicitada*, para que el Explorador de Windows pueda generar miniaturas. Nunca reduce la resolución. |
| 🎨 **Iconos QtAwesome** | Iconos vectoriales coherentes en toda la interfaz (botones, insignias, diálogos, bandeja del sistema), actualizados en vivo al cambiar el tema. |
| 🔤 **Tipografía Rubik** | Una sola familia, bien hinting, para ambos sistemas de escritura, con pesos explícitos en la interfaz. |
| 🌗 **Tres temas** | Claro · Oscuro · Sistema — más un color de acento personalizado. |

---

## 🚀 Referencia de funciones

### 📥 Añadir contenido

| Función | Detalles |
|---------|---------|
| Video único | Pega un enlace y pulsa **Añadir** |
| Lista de reproducción | Se detecta automáticamente → elige la lista completa o elementos individuales |
| Varias URL | Una URL por línea en el mismo campo |
| Arrastrar y soltar | Suelta enlaces en cualquier parte de la ventana |
| Monitor del portapapeles | Detecta los enlaces mientras los copias, con vista previa antes de añadirlos (se puede desactivar) |
| Enlaces HTTP directos | Peticiones `Range` con reanudación `.part` para archivos que no son de YouTube |
| Miniaturas | Cargadas de forma diferida con una caché en disco |
| Carpeta de guardado | Predeterminada global o una carpeta por tarea |
| Protección contra duplicados | `download_archive` para que un video nunca se descargue dos veces (opcional) |

### 🎚️ Calidad, formato y salida

| Opción | Valores |
|--------|--------|
| Resolución | Mejor · 4K · 1440p · 1080p · 720p · 480p · 360p · Solo audio |
| Fotogramas por segundo | Original · 24 · 30 · 60 (selección de flujo, **sin recodificar**) |
| Contenedor | MP4 · MKV |
| Extracción de audio | MP3 · M4A · WAV · FLAC (bitrate seleccionable) |
| Subtítulos | `.srt` / `.vtt`, manuales y automáticos, por idioma |
| Metadatos | Título, duración y miniaturas incrustados en el archivo |

### ⚡ Cola y gestión de descargas

| Función | Detalles |
|---------|---------|
| Descargas simultáneas | 1–10 activas a la vez (3 por defecto), el resto en cola |
| Límite de velocidad | Tope global opcional, compartido entre las descargas activas (0 = sin límite) |
| Reintento automático | 0–10 intentos (3 por defecto) con retroceso |
| Reanudación | Las descargas interrumpidas continúan desde donde se detuvieron |
| Control por tarea | Pausar · Reanudar · Cancelar · Reintentar |
| Acciones en lote | Pausar todo · Reanudar todo · Limpiar las completadas |
| Persistencia | La cola se restaura tras apagar o tras una caída |
| Después de completar | Notificación + sonido · abrir archivo o carpeta · apagado opcional del PC |

### 🎨 Interfaz, idioma y temas

| Función | Detalles |
|---------|---------|
| Idiomas | Inglés (LTR) y árabe (RTL), cambio instantáneo, sin reiniciar |
| Temas | Claro · Oscuro · Sistema, más un color de acento personalizado (dorado por defecto `#F5B700`) |
| Tipografía | Familia Rubik con pesos explícitos |
| Iconos | QtAwesome (Font Awesome) en toda la interfaz |
| Diálogo de historial | Lista completa con búsqueda y nueva descarga |
| Bandeja del sistema | Minimizar a la bandeja con acciones rápidas |
| Estado vacío | Marcador orientativo "aún no hay descargas" |

### 🔧 Configuración avanzada

| Función | Detalles |
|---------|---------|
| Cookies | Archivo `cookies.txt`, o lectura directa desde Firefox / Chrome / Edge |
| Proxy | Cadena de proxy HTTP(S) / SOCKS |
| Plantilla de nombre de archivo | Predeterminada `{platform} - {title} - {date}` |
| Actualizador de yt-dlp | Comprueba PyPI, descarga el wheel, verifica **SHA-256**, lo prueba y **revierte automáticamente** si falla |
| Valores predeterminados | Calidad, FPS, contenedor, formato/calidad de audio |
| Comprobación de actualización al inicio | Se puede activar o desactivar |

---

## 🎚️ Cómo funciona la selección de calidad

LumaGrab construye una cadena de formatos de yt-dlp a partir de tus elecciones de Calidad + FPS + Contenedor. Las reglas, en orden:

1. **La resolución es sagrada.** Toda alternativa lleva el ancla de la altura que pediste; un filtro de fotogramas o de códec nunca puede reducirla.
2. **El FPS es una cortesía, no una restricción.** Un filtro de FPS se aplica *solo* en la altura exacta solicitada; si el video no tiene ese FPS, LumaGrab recurre al mejor flujo a esa altura.
3. **Avisar en vez de reducir en silencio.** Si el análisis muestra que el FPS o la resolución solicitados no están disponibles, verás un diálogo de aviso antes de que empiece la descarga: la calidad se mantiene como se pidió.
4. **Preferir H.264 dentro de MP4, solo a la misma altura.** Las alternativas `avc1`/`avc3` se insertan *antes* de las genéricas para que el Explorador pueda generar la miniatura; si H.264 no existe exactamente a esa altura, la selección pasa a cualquier códec. Se omite por completo para **Mejor** (sin ancla de altura) y para contenedores que no sean MP4.
5. **Alternativa de archivo único.** Si `ffmpeg` no está disponible, se aplica la misma escalera a los formatos progresivos (video + audio en un solo archivo).

---

## ❓ Preguntas frecuentes

<details>
<summary><b>¿Por qué mis videos no muestran miniaturas en el Explorador de Windows?</b></summary>

<br/>

Las miniaturas de video del Explorador necesitan un códec que entienda. Los archivos **AV1** (y VP9) muestran un icono genérico a menos que se instale la extensión gratuita <b>"AV1 Video Extension"</b> de Microsoft Store.

Qué hace LumaGrab al respecto:

- En MP4 **prefiere H.264 exactamente en la resolución que solicitaste**, para que las descargas nuevas sean aptas para miniaturas siempre que la plataforma ofrezca H.264 ahí (la mayoría de videos lo hacen hasta 720p, muchos hasta 1080p).
- **Nunca cambia la resolución por el códec** — si solo existen AV1/VP9 a la altura que elegiste, gana la calidad y aun así obtienes la descarga sin avisos.

Para que los archivos AV1 **existentes** también tengan miniaturas, instala **AV1 Video Extension** desde Microsoft Store (gratis, ~15 MB). Sin volver a descargar, sin pérdida de calidad.

</details>

<details>
<summary><b>¿Necesito tener Python o FFmpeg instalados?</b></summary>

<br/>

No. El paquete precompilado para Windows trae todo incluido. En el primer arranque, LumaGrab extrae el <code>files/ffmpeg-*.7z</code> incluido en su carpeta de datos usando el <code>7zr.exe</code> incluido; descargar una compilación oficial solo es un último recurso. También puedes colocar <code>ffmpeg.exe</code>/<code>ffprobe.exe</code> en <code>assets/bin/</code>.

</details>

<details>
<summary><b>¿Cómo se comportan las listas de reproducción?</b></summary>

<br/>

La URL de una lista de reproducción se analiza de forma plana (rápida) y luego se muestra como un <b>encabezado de grupo plegable</b> con una tarjeta por video debajo. Expande o contrae el grupo y descarga todo, o solo los elementos que marques.

</details>

---

## 🛠️ Tecnologías utilizadas

| Capa | Tecnología |
|-------|------------|
| Lenguaje | Python 3.10+ |
| Interfaz | PySide6 (Qt 6) |
| Motor de descarga | yt-dlp (como biblioteca de Python) |
| Procesamiento de medios | ffmpeg / ffprobe (incluidos) |
| Iconos | QtAwesome (Font Awesome) |
| Almacenamiento | SQLite (historial + cola) y JSON (configuración) |
| Etiquetado de audio | mutagen |
| HTTP | requests |
| Bandeja y sonido | QSystemTrayIcon + QSoundEffect |
| Empaquetado | PyInstaller (onedir) |

---

## 📋 Requisitos

| Componente | Versión |
|-----------|---------|
| Python | 3.10 o posterior |
| PySide6 | 6.6 o posterior |
| yt-dlp | 2025.1.1 o posterior |
| QtAwesome | 1.4 o posterior |
| ffmpeg | Incluido — se extrae sin conexión desde `files/`; `PATH` y `assets/bin/` también funcionan |

---

## 📦 Instalación

### Windows — precompilado

1. Descarga `LumaGrab-0.1.1-win64.zip` desde [Releases](https://github.com/billelaggab/lumagrab/releases).
2. Extráelo donde quieras.
3. Ejecuta `LumaGrab.exe` — no hace falta instalar Python ni FFmpeg.

### Desde el código fuente (desarrollo)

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

### Modo portátil

Crea un archivo vacío llamado `portable.flag` junto a `main.py` (o junto al ejecutable). Todos los datos se escribirán entonces en `./data/` en lugar de `%LOCALAPPDATA%`.

> **FFmpeg — automático y sin conexión:** sin copias manuales ni instalaciones extra. En el primer arranque, el archivo incluido `files/ffmpeg-git-essentials.7z` se extrae con el `assets/bin/7zr.exe` incluido en la carpeta de datos del usuario (`%LOCALAPPDATA%\...\bin`, o `./data/bin` en modo portátil). La descarga de una compilación oficial solo ocurre como último recurso.

---

## 🏗️ Compilar el ejecutable

```bash
python -m PyInstaller build/lumagrab.spec --noconfirm
```

Salida: `dist\LumaGrab\LumaGrab.exe` junto con la carpeta `_internal\` — **copia la carpeta completa**, el exe no funciona por sí solo. La compilación recopila PySide6, yt-dlp, los recursos de QtAwesome, iconos, fuentes, sonidos y los archivos sin conexión de ffmpeg/yt-dlp.

---

## 🧪 Pruebas

**144 pruebas automatizadas en 17 módulos de prueba**, que cubren el generador de formatos, la cola, las claves de i18n, el traductor, el gestor de temas, los iconos, las listas de reproducción, el portapapeles, el actualizador, la detección de ffmpeg y más.

```bash
# Run everything
python -m pytest -q

# Verbose
python -m pytest tests/ -v

# With coverage
pip install pytest-cov
python -m pytest tests/ --cov=app --cov-report=html
```

Las pruebas funcionan sin conexión por diseño: sin acceso a la red, sin descargas reales.

---

## 📁 Estructura del proyecto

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

## 📚 Documentación

La carpeta `docs/` contiene la documentación técnica completa (en árabe):

| Documento | Tema |
|-----|-------|
| [`01-overview.md`](docs/01-overview.md) | Alcance, objetivos y terminología |
| [`02-architecture.md`](docs/02-architecture.md) | Arquitectura por capas y flujo de datos |
| [`03-project-structure.md`](docs/03-project-structure.md) | Carpetas y responsabilidades de los módulos |
| [`04-data-models.md`](docs/04-data-models.md) | `DownloadTask`, `AppSettings`, esquema de SQLite |
| [`05-ytdlp-integration.md`](docs/05-ytdlp-integration.md) | Motor, opciones, hooks, selección de formatos |
| [`06-queue-and-concurrency.md`](docs/06-queue-and-concurrency.md) | Gestor de cola, trabajadores, reintentos |
| [`07-ui-i18n-themes.md`](docs/07-ui-i18n-themes.md) | Interfaz, RTL, traducciones, temas |
| [`08-storage-and-settings.md`](docs/08-storage-and-settings.md) | Configuración, carpetas de datos, modo portátil |
| [`09-updater.md`](docs/09-updater.md) | Autoactualización de yt-dlp con reversión |
| [`10-testing.md`](docs/10-testing.md) | Estrategia y convenciones de pruebas |
| [`11-build-and-release.md`](docs/11-build-and-release.md) | Empaquetado y lista de verificación de la versión |
| [`12-risks-and-legal.md`](docs/12-risks-and-legal.md) | Riesgos, cumplimiento, notas legales |
| [`13-roadmap.md`](docs/13-roadmap.md) | Fases e ideas futuras |

---

## 🗺️ Hoja de ruta

| Fase | Nombre | Estado | Contenido |
|-------|------|--------|---------|
| 1️⃣ | Núcleo | ✅ Hecho | Motor + descarga de una URL + interfaz básica |
| 2️⃣ | Cola | ✅ Hecho | Concurrencia + reanudación + reintentos + configuración |
| 3️⃣ | Contenido | ✅ Hecho | Listas de reproducción + miniaturas + portapapeles + arrastrar y soltar |
| 4️⃣ | Experiencia | ✅ Hecho | Idiomas + RTL + temas + historial + notificaciones |
| 5️⃣ | Lanzamiento | ✅ Hecho | Actualizador + empaquetado + modo portátil + pruebas |
| 6️⃣ | Pulido | 🔄 En curso | Iconos QtAwesome, Rubik, tarjetas de listas de reproducción, avisos de calidad/FPS, códec compatible con el Explorador |

**Ideas en consideración:** más fuentes de subtítulos, límites de velocidad por descarga, programación, cookies de perfiles del navegador, idiomas adicionales.

---

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Antes de empezar, lee:

- 📖 [`docs/02-architecture.md`](docs/02-architecture.md) — cómo encajan las capas
- 📖 [`docs/03-project-structure.md`](docs/03-project-structure.md) — dónde va el código nuevo
- 📖 [`docs/10-testing.md`](docs/10-testing.md) — cómo se escriben las pruebas

Por favor, mantén la suite en verde (`python -m pytest -q`), ejecuta `ruff` sobre el código nuevo y añade pruebas para cualquier cambio de comportamiento.

### 🌍 Añadir una traducción

Las traducciones viven junto a este archivo como `README.<code>.md` y deben:

1. Mantener **las mismas secciones, orden y tablas** que [`README.md`](README.md) (la fuente de verdad).
2. Llevar la barra de idiomas completa arriba (añade tu enlace ahí, en negrita en tu propio archivo).
3. Dejar intactos comandos, rutas, insignias, URLs y referencias de imagen — reutiliza `docs/Images/HomeEN.PNG` salvo que exista una captura en tu idioma.
4. Reconstruir el índice para que cada enlace coincida con el ancla que GitHub genera desde tu título traducido (minúsculas, sin emoji, espacios → `-`).
5. Mantener la línea de sincronización (`🔄 Synced with …`) apuntando al commit donde la traducción coincidió por última vez con el original.

Después, abre un pull request que añada tu archivo y lo enlace desde la barra de idiomas de todas las traducciones.

---

## 📄 Licencia

Este proyecto está licenciado bajo la **Licencia MIT** — consulta [`LICENSE`](LICENSE) y [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) para los componentes de terceros.

---

## ⚖️ Aviso legal

> ⚠️ LumaGrab está diseñado para descargar contenido del que eres propietario o que tienes permiso para descargar. No permite descifrar DRM, eludir inicios de sesión ni pagar suscripciones en tu nombre. Los usuarios son responsables de cumplir los Términos de Servicio de cada plataforma y las leyes de derechos de autor de su país.

---

<p align="center">
  <b>Hecho con ❤️ por Billel Aggab</b> • 2026
</p>

<p align="center">
  <a href="https://github.com/billelaggab/lumagrab">⭐ GitHub</a> •
  <a href="https://github.com/billelaggab/lumagrab/releases">📦 Releases</a> •
  <a href="https://github.com/billelaggab/lumagrab/issues">🐛 Issues</a>
</p>
