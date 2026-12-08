# ًںژ¯ LumaGrab

> **"Captura la luz. Conserva el momento."**

<p align="center">
  <b>Aplicaciأ³n de escritorio para descargar videos y audio</b> â€¢ Basada en <b>yt-dlp</b>, <b>ffmpeg</b> y <b>PySide6</b>
</p>

<p align="center">
  <a href="README.md">English</a> آ· <a href="README.ar.md">ط§ظ„ط¹ط±ط¨ظٹط©</a> آ· <b>Espaأ±ol</b> آ· <a href="README.pt-BR.md">Portuguأھs</a> آ· <a href="README.ru.md">ذ رƒرپرپذ؛ذ¸ذ¹</a> آ· <a href="README.tr.md">Tأ¼rkأ§e</a>
</p>

> ًں”„ **Sincronizado con [README.md](README.md) آ· commit 9fa5e8a**

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/PySide6-6.6+-green?style=for-the-badge&logo=qt" alt="PySide6 6.6+"/>
  <img src="https://img.shields.io/badge/yt--dlp-latest-orange?style=for-the-badge" alt="yt-dlp"/>
  <img src="https://img.shields.io/badge/ffmpeg-bundled-red?style=for-the-badge&logo=ffmpeg" alt="ffmpeg"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="MIT License"/>
  <img src="https://img.shields.io/badge/Tests-144%20passing-brightgreen?style=for-the-badge" alt="144 tests passing"/>
</p>

---

## ًں“¸ Captura

> Capturada con el **tema oscuro** (la aplicaciأ³n tambiأ©n incluye un tema claro y una opciأ³n de "seguir al sistema").

<p align="center">
  <img src="docs/Images/HomeEN.PNG" alt="Pantalla de inicio de LumaGrab â€” inglأ©s, tema oscuro" width="800"/>
  <br/>
  <em>Pantalla de inicio â€” <b>Inglأ©s (LTR) آ· Tema oscuro</b></em>
</p>

> **Nota:** la interfaz de la propia aplicaciأ³n solo estأ، disponible en inglأ©s y أ،rabe.

---

## ًں“‘ أچndice

- [âœ¨ Descripciأ³n general](#-descripciأ³n-general)
- [ًںŒں Aspectos destacados](#-aspectos-destacados)
- [ًںڑ€ Referencia de funciones](#-referencia-de-funciones)
- [ًںژڑï¸ڈ Cأ³mo funciona la selecciأ³n de calidad](#%EF%B8%8F-cأ³mo-funciona-la-selecciأ³n-de-calidad)
- [â‌“ Preguntas frecuentes](#-preguntas-frecuentes)
- [ًں› ï¸ڈ Tecnologأ­as utilizadas](#%EF%B8%8F-tecnologأ­as-utilizadas)
- [ًں“‹ Requisitos](#-requisitos)
- [ًں“¦ Instalaciأ³n](#-instalaciأ³n)
- [ًںڈ—ï¸ڈ Compilar el ejecutable](#%EF%B8%8F-compilar-el-ejecutable)
- [ًں§ھ Pruebas](#-pruebas)
- [ًں“پ Estructura del proyecto](#-estructura-del-proyecto)
- [ًں“ڑ Documentaciأ³n](#-documentaciأ³n)
- [ًں—؛ï¸ڈ Hoja de ruta](#%EF%B8%8F-hoja-de-ruta)
- [ًں¤‌ Contribuciones](#-contribuciones)
- [ًں“„ Licencia](#-licencia)
- [âڑ–ï¸ڈ Aviso legal](#%EF%B8%8F-aviso-legal)

---

## âœ¨ Descripciأ³n general

LumaGrab es una aplicaciأ³n de escritorio para descargar videos y audio de cualquier plataforma compatible con `yt-dlp` â€” YouTube, Instagram, TikTok, Facebook y otras â€” ademأ،s de enlaces HTTP directos.

`yt-dlp` se usa como **biblioteca de Python** (sin comandos de shell), `ffmpeg` se encarga de los trabajos con medios (fusionar flujos, extraer audio, subtأ­tulos) y **PySide6 (Qt 6)** proporciona una interfaz nativa multiplataforma con soporte completo de **أ،rabe RTL**.

**Ubicaciأ³n de los datos**

| Quأ© | Dأ³nde |
|------|-------|
| Configuraciأ³n y datos | `%LOCALAPPDATA%\BillelAggab\LumaGrab\` (Windows) |
| Modo portأ،til | `./data/` junto al ejecutable (ver mأ،s abajo) |
| Historial y cola | `history.db` (SQLite) â€” se restaura tras reiniciar o tras una caأ­da |
| Archivo de configuraciأ³n | `settings.json` (JSON) |

---

## ًںŒں Aspectos destacados

| Aspecto destacado | Quأ© hace |
|-----------|--------------|
| ًں“ڑ **Tarjetas de listas de reproducciأ³n** | Una lista de reproducciأ³n se analiza una sola vez y luego se muestra como un grupo plegable que se expande en una tarjeta por video: descarga todo o solo una selecciأ³n. |
| ًںژڑï¸ڈ **Calidad en la barra de comandos** | Los desplegables de calidad y FPS estأ،n justo al lado del campo de URL, con los valores predeterminados de tu configuraciأ³n; no hace falta ningأ؛n diأ،logo. |
| âڑ، **Tarjetas de cola instantأ،neas** | La tarjeta aparece en cuanto pegas un enlace, en un estado "Analizando", y se completa con el tأ­tulo, la plataforma y la miniatura cuando termina el anأ،lisis. |
| âڑ ï¸ڈ **Aviso de compatibilidad** | Si el FPS o la resoluciأ³n solicitados no estأ،n disponibles para ese video, LumaGrab conserva la resoluciأ³n y te avisa *antes* de descargar. |
| ًں–¼ï¸ڈ **Cأ³dec compatible con el explorador** | Para la salida MP4, LumaGrab prefiere H.264 *solo en la resoluciأ³n solicitada*, para que el Explorador de Windows pueda generar miniaturas. Nunca reduce la resoluciأ³n. |
| ًںژ¨ **Iconos QtAwesome** | Iconos vectoriales coherentes en toda la interfaz (botones, insignias, diأ،logos, bandeja del sistema), actualizados en vivo al cambiar el tema. |
| ًں”¤ **Tipografأ­a Rubik** | Una sola familia, bien hinting, para ambos sistemas de escritura, con pesos explأ­citos en la interfaz. |
| ًںŒ— **Tres temas** | Claro آ· Oscuro آ· Sistema â€” mأ،s un color de acento personalizado. |

---

## ًںڑ€ Referencia de funciones

### ًں“¥ Aأ±adir contenido

| Funciأ³n | Detalles |
|---------|---------|
| Video أ؛nico | Pega un enlace y pulsa **Aأ±adir** |
| Lista de reproducciأ³n | Se detecta automأ،ticamente â†’ elige la lista completa o elementos individuales |
| Varias URL | Una URL por lأ­nea en el mismo campo |
| Arrastrar y soltar | Suelta enlaces en cualquier parte de la ventana |
| Monitor del portapapeles | Detecta los enlaces mientras los copias, con vista previa antes de aأ±adirlos (se puede desactivar) |
| Enlaces HTTP directos | Peticiones `Range` con reanudaciأ³n `.part` para archivos que no son de YouTube |
| Miniaturas | Cargadas de forma diferida con una cachأ© en disco |
| Carpeta de guardado | Predeterminada global o una carpeta por tarea |
| Protecciأ³n contra duplicados | `download_archive` para que un video nunca se descargue dos veces (opcional) |

### ًںژڑï¸ڈ Calidad, formato y salida

| Opciأ³n | Valores |
|--------|--------|
| Resoluciأ³n | Mejor آ· 4K آ· 1440p آ· 1080p آ· 720p آ· 480p آ· 360p آ· Solo audio |
| Fotogramas por segundo | Original آ· 24 آ· 30 آ· 60 (selecciأ³n de flujo, **sin recodificar**) |
| Contenedor | MP4 آ· MKV |
| Extracciأ³n de audio | MP3 آ· M4A آ· WAV آ· FLAC (bitrate seleccionable) |
| Subtأ­tulos | `.srt` / `.vtt`, manuales y automأ،ticos, por idioma |
| Metadatos | Tأ­tulo, duraciأ³n y miniaturas incrustados en el archivo |

### âڑ، Cola y gestiأ³n de descargas

| Funciأ³n | Detalles |
|---------|---------|
| Descargas simultأ،neas | 1â€“10 activas a la vez (3 por defecto), el resto en cola |
| Lأ­mite de velocidad | Tope global opcional, compartido entre las descargas activas (0 = sin lأ­mite) |
| Reintento automأ،tico | 0â€“10 intentos (3 por defecto) con retroceso |
| Reanudaciأ³n | Las descargas interrumpidas continأ؛an desde donde se detuvieron |
| Control por tarea | Pausar آ· Reanudar آ· Cancelar آ· Reintentar |
| Acciones en lote | Pausar todo آ· Reanudar todo آ· Limpiar las completadas |
| Persistencia | La cola se restaura tras apagar o tras una caأ­da |
| Despuأ©s de completar | Notificaciأ³n + sonido آ· abrir archivo o carpeta آ· apagado opcional del PC |

### ًںژ¨ Interfaz, idioma y temas

| Funciأ³n | Detalles |
|---------|---------|
| Idiomas | Inglأ©s (LTR) y أ،rabe (RTL), cambio instantأ،neo, sin reiniciar |
| Temas | Claro آ· Oscuro آ· Sistema, mأ،s un color de acento personalizado (dorado por defecto `#F5B700`) |
| Tipografأ­a | Familia Rubik con pesos explأ­citos |
| Iconos | QtAwesome (Font Awesome) en toda la interfaz |
| Diأ،logo de historial | Lista completa con bأ؛squeda y nueva descarga |
| Bandeja del sistema | Minimizar a la bandeja con acciones rأ،pidas |
| Estado vacأ­o | Marcador orientativo "aأ؛n no hay descargas" |

### ًں”§ Configuraciأ³n avanzada

| Funciأ³n | Detalles |
|---------|---------|
| Cookies | Archivo `cookies.txt`, o lectura directa desde Firefox / Chrome / Edge |
| Proxy | Cadena de proxy HTTP(S) / SOCKS |
| Plantilla de nombre de archivo | Predeterminada `{platform} - {title} - {date}` |
| Actualizador de yt-dlp | Comprueba PyPI, descarga el wheel, verifica **SHA-256**, lo prueba y **revierte automأ،ticamente** si falla |
| Valores predeterminados | Calidad, FPS, contenedor, formato/calidad de audio |
| Comprobaciأ³n de actualizaciأ³n al inicio | Se puede activar o desactivar |

---

## ًںژڑï¸ڈ Cأ³mo funciona la selecciأ³n de calidad

LumaGrab construye una cadena de formatos de yt-dlp a partir de tus elecciones de Calidad + FPS + Contenedor. Las reglas, en orden:

1. **La resoluciأ³n es sagrada.** Toda alternativa lleva el ancla de la altura que pediste; un filtro de fotogramas o de cأ³dec nunca puede reducirla.
2. **El FPS es una cortesأ­a, no una restricciأ³n.** Un filtro de FPS se aplica *solo* en la altura exacta solicitada; si el video no tiene ese FPS, LumaGrab recurre al mejor flujo a esa altura.
3. **Avisar en vez de reducir en silencio.** Si el anأ،lisis muestra que el FPS o la resoluciأ³n solicitados no estأ،n disponibles, verأ،s un diأ،logo de aviso antes de que empiece la descarga: la calidad se mantiene como se pidiأ³.
4. **Preferir H.264 dentro de MP4, solo a la misma altura.** Las alternativas `avc1`/`avc3` se insertan *antes* de las genأ©ricas para que el Explorador pueda generar la miniatura; si H.264 no existe exactamente a esa altura, la selecciأ³n pasa a cualquier cأ³dec. Se omite por completo para **Mejor** (sin ancla de altura) y para contenedores que no sean MP4.
5. **Alternativa de archivo أ؛nico.** Si `ffmpeg` no estأ، disponible, se aplica la misma escalera a los formatos progresivos (video + audio en un solo archivo).

---

## â‌“ Preguntas frecuentes

<details>
<summary><b>آ؟Por quأ© mis videos no muestran miniaturas en el Explorador de Windows?</b></summary>

<br/>

Las miniaturas de video del Explorador necesitan un cأ³dec que entienda. Los archivos **AV1** (y VP9) muestran un icono genأ©rico a menos que se instale la extensiأ³n gratuita <b>"AV1 Video Extension"</b> de Microsoft Store.

Quأ© hace LumaGrab al respecto:

- En MP4 **prefiere H.264 exactamente en la resoluciأ³n que solicitaste**, para que las descargas nuevas sean aptas para miniaturas siempre que la plataforma ofrezca H.264 ahأ­ (la mayorأ­a de videos lo hacen hasta 720p, muchos hasta 1080p).
- **Nunca cambia la resoluciأ³n por el cأ³dec** â€” si solo existen AV1/VP9 a la altura que elegiste, gana la calidad y aun asأ­ obtienes la descarga sin avisos.

Para que los archivos AV1 **existentes** tambiأ©n tengan miniaturas, instala **AV1 Video Extension** desde Microsoft Store (gratis, ~15 MB). Sin volver a descargar, sin pأ©rdida de calidad.

</details>

<details>
<summary><b>آ؟Necesito tener Python o FFmpeg instalados?</b></summary>

<br/>

No. El paquete precompilado para Windows trae todo incluido. En el primer arranque, LumaGrab extrae el <code>files/ffmpeg-*.7z</code> incluido en su carpeta de datos usando el <code>7zr.exe</code> incluido; descargar una compilaciأ³n oficial solo es un أ؛ltimo recurso. Tambiأ©n puedes colocar <code>ffmpeg.exe</code>/<code>ffprobe.exe</code> en <code>assets/bin/</code>.

</details>

<details>
<summary><b>آ؟Cأ³mo se comportan las listas de reproducciأ³n?</b></summary>

<br/>

La URL de una lista de reproducciأ³n se analiza de forma plana (rأ،pida) y luego se muestra como un <b>encabezado de grupo plegable</b> con una tarjeta por video debajo. Expande o contrae el grupo y descarga todo, o solo los elementos que marques.

</details>

---

## ًں› ï¸ڈ Tecnologأ­as utilizadas

| Capa | Tecnologأ­a |
|-------|------------|
| Lenguaje | Python 3.10+ |
| Interfaz | PySide6 (Qt 6) |
| Motor de descarga | yt-dlp (como biblioteca de Python) |
| Procesamiento de medios | ffmpeg / ffprobe (incluidos) |
| Iconos | QtAwesome (Font Awesome) |
| Almacenamiento | SQLite (historial + cola) y JSON (configuraciأ³n) |
| Etiquetado de audio | mutagen |
| HTTP | requests |
| Bandeja y sonido | QSystemTrayIcon + QSoundEffect |
| Empaquetado | PyInstaller (onedir) |

---

## ًں“‹ Requisitos

| Componente | Versiأ³n |
|-----------|---------|
| Python | 3.10 o posterior |
| PySide6 | 6.6 o posterior |
| yt-dlp | 2025.1.1 o posterior |
| QtAwesome | 1.4 o posterior |
| ffmpeg | Incluido â€” se extrae sin conexiأ³n desde `files/`; `PATH` y `assets/bin/` tambiأ©n funcionan |

---

## ًں“¦ Instalaciأ³n

### Windows â€” precompilado

1. Descarga `LumaGrab-0.1.1-win64.zip` desde [Releases](https://github.com/billelaggab/lumagrab/releases).
2. Extrأ،elo donde quieras.
3. Ejecuta `LumaGrab.exe` â€” no hace falta instalar Python ni FFmpeg.

### Desde el cأ³digo fuente (desarrollo)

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

### Modo portأ،til

Crea un archivo vacأ­o llamado `portable.flag` junto a `main.py` (o junto al ejecutable). Todos los datos se escribirأ،n entonces en `./data/` en lugar de `%LOCALAPPDATA%`.

> **FFmpeg â€” automأ،tico y sin conexiأ³n:** sin copias manuales ni instalaciones extra. En el primer arranque, el archivo incluido `files/ffmpeg-git-essentials.7z` se extrae con el `assets/bin/7zr.exe` incluido en la carpeta de datos del usuario (`%LOCALAPPDATA%\...\bin`, o `./data/bin` en modo portأ،til). La descarga de una compilaciأ³n oficial solo ocurre como أ؛ltimo recurso.

---

## ًںڈ—ï¸ڈ Compilar el ejecutable

```bash
python -m PyInstaller build/lumagrab.spec --noconfirm
```

Salida: `dist\LumaGrab\LumaGrab.exe` junto con la carpeta `_internal\` â€” **copia la carpeta completa**, el exe no funciona por sأ­ solo. La compilaciأ³n recopila PySide6, yt-dlp, los recursos de QtAwesome, iconos, fuentes, sonidos y los archivos sin conexiأ³n de ffmpeg/yt-dlp.

---

## ًں§ھ Pruebas

**144 pruebas automatizadas en 17 mأ³dulos de prueba**, que cubren el generador de formatos, la cola, las claves de i18n, el traductor, el gestor de temas, los iconos, las listas de reproducciأ³n, el portapapeles, el actualizador, la detecciأ³n de ffmpeg y mأ،s.

```bash
# Run everything
python -m pytest -q

# Verbose
python -m pytest tests/ -v

# With coverage
pip install pytest-cov
python -m pytest tests/ --cov=app --cov-report=html
```

Las pruebas funcionan sin conexiأ³n por diseأ±o: sin acceso a la red, sin descargas reales.

---

## ًں“پ Estructura del proyecto

```
LumaGrab/
â”œâ”€â”€ main.py                     # Application entry point
â”œâ”€â”€ README.md                   # This file (English)
â”œâ”€â”€ README.ar.md                # Arabic documentation
â”œâ”€â”€ RELEASE_NOTES.md            # Version-by-version release notes
â”œâ”€â”€ THIRD_PARTY_NOTICES.md      # Third-party licenses
â”œâ”€â”€ LICENSE                     # MIT License
â”œâ”€â”€ pyproject.toml              # Project metadata, ruff & mypy config
â”œâ”€â”€ requirements.txt            # Python dependencies
â”œâ”€â”€ portable.flag               # Optional: enable Portable mode
â”‚
â”œâ”€â”€ app/                        # Application code
â”‚   â”œâ”€â”€ config.py               # App-wide constants
â”‚   â”œâ”€â”€ core/                   # Engines: yt-dlp, queue, format builder,
â”‚   â”‚                           #   playlist, clipboard, history, updater,
â”‚   â”‚                           #   thumbnails, direct HTTP downloader
â”‚   â”œâ”€â”€ models/                 # DownloadTask & AppSettings dataclasses
â”‚   â”œâ”€â”€ ui/                     # Windows, dialogs, widgets, themes, icons
â”‚   â”œâ”€â”€ i18n/                   # Translator + en.json / ar.json
â”‚   â””â”€â”€ utils/                  # paths, ffmpeg, helpers, time, platform
â”‚
â”œâ”€â”€ assets/                     # icons/ fonts/ sounds/ bin/ (7zr, ffmpeg)
â”œâ”€â”€ files/                      # Offline archives (ffmpeg, yt-dlp)
â”œâ”€â”€ tests/                      # 144 tests (17 modules)
â”œâ”€â”€ docs/                       # Technical documentation (01â€“13 + index)
â”œâ”€â”€ build/                      # PyInstaller spec + build output
â””â”€â”€ dist/                       # Packaged application
```

---

## ًں“ڑ Documentaciأ³n

La carpeta `docs/` contiene la documentaciأ³n tأ©cnica completa (en أ،rabe):

| Documento | Tema |
|-----|-------|
| [`01-overview.md`](docs/01-overview.md) | Alcance, objetivos y terminologأ­a |
| [`02-architecture.md`](docs/02-architecture.md) | Arquitectura por capas y flujo de datos |
| [`03-project-structure.md`](docs/03-project-structure.md) | Carpetas y responsabilidades de los mأ³dulos |
| [`04-data-models.md`](docs/04-data-models.md) | `DownloadTask`, `AppSettings`, esquema de SQLite |
| [`05-ytdlp-integration.md`](docs/05-ytdlp-integration.md) | Motor, opciones, hooks, selecciأ³n de formatos |
| [`06-queue-and-concurrency.md`](docs/06-queue-and-concurrency.md) | Gestor de cola, trabajadores, reintentos |
| [`07-ui-i18n-themes.md`](docs/07-ui-i18n-themes.md) | Interfaz, RTL, traducciones, temas |
| [`08-storage-and-settings.md`](docs/08-storage-and-settings.md) | Configuraciأ³n, carpetas de datos, modo portأ،til |
| [`09-updater.md`](docs/09-updater.md) | Autoactualizaciأ³n de yt-dlp con reversiأ³n |
| [`10-testing.md`](docs/10-testing.md) | Estrategia y convenciones de pruebas |
| [`11-build-and-release.md`](docs/11-build-and-release.md) | Empaquetado y lista de verificaciأ³n de la versiأ³n |
| [`12-risks-and-legal.md`](docs/12-risks-and-legal.md) | Riesgos, cumplimiento, notas legales |
| [`13-roadmap.md`](docs/13-roadmap.md) | Fases e ideas futuras |

---

## ًں—؛ï¸ڈ Hoja de ruta

| Fase | Nombre | Estado | Contenido |
|-------|------|--------|---------|
| 1ï¸ڈâƒ£ | Nأ؛cleo | âœ… Hecho | Motor + descarga de una URL + interfaz bأ،sica |
| 2ï¸ڈâƒ£ | Cola | âœ… Hecho | Concurrencia + reanudaciأ³n + reintentos + configuraciأ³n |
| 3ï¸ڈâƒ£ | Contenido | âœ… Hecho | Listas de reproducciأ³n + miniaturas + portapapeles + arrastrar y soltar |
| 4ï¸ڈâƒ£ | Experiencia | âœ… Hecho | Idiomas + RTL + temas + historial + notificaciones |
| 5ï¸ڈâƒ£ | Lanzamiento | âœ… Hecho | Actualizador + empaquetado + modo portأ،til + pruebas |
| 6ï¸ڈâƒ£ | Pulido | ًں”„ En curso | Iconos QtAwesome, Rubik, tarjetas de listas de reproducciأ³n, avisos de calidad/FPS, cأ³dec compatible con el Explorador |

**Ideas en consideraciأ³n:** mأ،s fuentes de subtأ­tulos, lأ­mites de velocidad por descarga, programaciأ³n, cookies de perfiles del navegador, idiomas adicionales.

---

## ًں¤‌ Contribuciones

Las contribuciones son bienvenidas. Antes de empezar, lee:

- ًں“– [`docs/02-architecture.md`](docs/02-architecture.md) â€” cأ³mo encajan las capas
- ًں“– [`docs/03-project-structure.md`](docs/03-project-structure.md) â€” dأ³nde va el cأ³digo nuevo
- ًں“– [`docs/10-testing.md`](docs/10-testing.md) â€” cأ³mo se escriben las pruebas

Por favor, mantأ©n la suite en verde (`python -m pytest -q`), ejecuta `ruff` sobre el cأ³digo nuevo y aأ±ade pruebas para cualquier cambio de comportamiento.

### ًںŒچ Aأ±adir una traducciأ³n

Las traducciones viven junto a este archivo como `README.<code>.md` y deben:

1. Mantener **las mismas secciones, orden y tablas** que [`README.md`](README.md) (la fuente de verdad).
2. Llevar la barra de idiomas completa arriba (aأ±ade tu enlace ahأ­, en negrita en tu propio archivo).
3. Dejar intactos comandos, rutas, insignias, URLs y referencias de imagen â€” reutiliza `docs/Images/HomeEN.PNG` salvo que exista una captura en tu idioma.
4. Reconstruir el أ­ndice para que cada enlace coincida con el ancla que GitHub genera desde tu tأ­tulo traducido (minأ؛sculas, sin emoji, espacios â†’ `-`).
5. Mantener la lأ­nea de sincronizaciأ³n (`ًں”„ Synced with â€¦`) apuntando al commit donde la traducciأ³n coincidiأ³ por أ؛ltima vez con el original.

Despuأ©s, abre un pull request que aأ±ada tu archivo y lo enlace desde la barra de idiomas de todas las traducciones.

---

## ًں“„ Licencia

Este proyecto estأ، licenciado bajo la **Licencia MIT** â€” consulta [`LICENSE`](LICENSE) y [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) para los componentes de terceros.

---

## âڑ–ï¸ڈ Aviso legal

> âڑ ï¸ڈ LumaGrab estأ، diseأ±ado para descargar contenido del que eres propietario o que tienes permiso para descargar. No permite descifrar DRM, eludir inicios de sesiأ³n ni pagar suscripciones en tu nombre. Los usuarios son responsables de cumplir los Tأ©rminos de Servicio de cada plataforma y las leyes de derechos de autor de su paأ­s.

---

<p align="center">
  <b>Hecho con â‌¤ï¸ڈ por Billel Aggab</b> â€¢ 2026
</p>

<p align="center">
  <a href="https://github.com/billelaggab/lumagrab">â­گ GitHub</a> â€¢
  <a href="https://github.com/billelaggab/lumagrab/releases">ًں“¦ Releases</a> â€¢
  <a href="https://github.com/billelaggab/lumagrab/issues">ًںگ› Issues</a>
</p>
