# ًںژ¯ LumaGrab

> **"Capture a luz. Guarde o momento."**

<p align="center">
  <b>Aplicativo desktop para baixar vأ­deos e أ،udios</b> â€¢ Baseado em <b>yt-dlp</b>, <b>ffmpeg</b> e <b>PySide6</b>
</p>

<p align="center">
  <a href="README.md">English</a> آ· <a href="README.ar.md">ط§ظ„ط¹ط±ط¨ظٹط©</a> آ· <a href="README.es.md">Espaأ±ol</a> آ· <b>Portuguأھs</b> آ· <a href="README.ru.md">ذ رƒرپرپذ؛ذ¸ذ¹</a> آ· <a href="README.tr.md">Tأ¼rkأ§e</a>
</p>

> ًں”„ **Sincronizado com [README.md](README.md) آ· commit 9fa5e8a**

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/PySide6-6.6+-green?style=for-the-badge&logo=qt" alt="PySide6 6.6+"/>
  <img src="https://img.shields.io/badge/yt--dlp-latest-orange?style=for-the-badge" alt="yt-dlp"/>
  <img src="https://img.shields.io/badge/ffmpeg-bundled-red?style=for-the-badge&logo=ffmpeg" alt="ffmpeg"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="Licenأ§a MIT"/>
  <img src="https://img.shields.io/badge/Tests-144%20passing-brightgreen?style=for-the-badge" alt="144 testes aprovados"/>
</p>

---

## ًں“¸ Captura de tela

> Capturada no **tema escuro** (o aplicativo tambأ©m vem com tema claro e a opأ§أ£o "seguir o sistema").

<p align="center">
  <img src="docs/Images/HomeEN.PNG" alt="Tela inicial do LumaGrab â€” inglأھs, tema escuro" width="800"/>
  <br/>
  <em>Tela inicial â€” <b>Inglأھs (LTR) آ· Tema escuro</b></em>
</p>

> **Nota:** a interface do aplicativo em si sأ³ estأ، disponأ­vel em inglأھs e أ،rabe.

---

## ًں“‘ أچndice

- [âœ¨ Visأ£o geral](#-visأ£o-geral)
- [ًںŒں Destaques](#-destaques)
- [ًںڑ€ Referأھncia de recursos](#-referأھncia-de-recursos)
- [ًںژڑï¸ڈ Como funciona a seleأ§أ£o de qualidade](#%EF%B8%8F-como-funciona-a-seleأ§أ£o-de-qualidade)
- [â‌“ Perguntas frequentes](#-perguntas-frequentes)
- [ًں› ï¸ڈ Tecnologias utilizadas](#%EF%B8%8F-tecnologias-utilizadas)
- [ًں“‹ Requisitos](#-requisitos)
- [ًں“¦ Instalaأ§أ£o](#-instalaأ§أ£o)
- [ًںڈ—ï¸ڈ Gerando o executأ،vel](#%EF%B8%8F-gerando-o-executأ،vel)
- [ًں§ھ Testes](#-testes)
- [ًں“پ Estrutura do projeto](#-estrutura-do-projeto)
- [ًں“ڑ Documentaأ§أ£o](#-documentaأ§أ£o)
- [ًں—؛ï¸ڈ Roadmap](#%EF%B8%8F-roadmap)
- [ًں¤‌ Contribuindo](#-contribuindo)
- [ًں“„ Licenأ§a](#-licenأ§a)
- [âڑ–ï¸ڈ Aviso legal](#%EF%B8%8F-aviso-legal)

---

## âœ¨ Visأ£o geral

LumaGrab أ© um aplicativo desktop para baixar vأ­deos e أ،udios de qualquer plataforma suportada pelo `yt-dlp` â€” YouTube, Instagram, TikTok, Facebook e outras â€” alأ©m de links HTTP diretos.

O `yt-dlp` أ© usado como **biblioteca Python** (sem comandos de shell), o `ffmpeg` cuida do trabalho com mأ­dia (unir streams, extrair أ،udio, legendas) e o **PySide6 (Qt 6)** fornece uma interface nativa multiplataforma com suporte completo a **أ،rabe RTL**.

**Locais dos dados**

| O que | Onde |
|------|-------|
| Configuraأ§أµes e dados | `%LOCALAPPDATA%\BillelAggab\LumaGrab\` (Windows) |
| Modo portأ،til | `./data/` ao lado do executأ،vel (veja abaixo) |
| Histأ³rico e fila | `history.db` (SQLite) â€” restaurado apأ³s reinأ­cio ou falha |
| Arquivo de configuraأ§أµes | `settings.json` (JSON) |

---

## ًںŒں Destaques

| Destaque | O que faz |
|-----------|--------------|
| ًں“ڑ **Cards de playlist** | Uma playlist أ© analisada uma أ؛nica vez e depois exibida como um cabeأ§alho de grupo recolhأ­vel, que se expande em um card por vأ­deo â€” baixe tudo ou apenas uma seleأ§أ£o. |
| ًںژڑï¸ڈ **Qualidade na barra de comandos** | Os seletores de qualidade e de FPS ficam logo ao lado do campo de URL, com valores iniciais vindos das configuraأ§أµes padrأ£o; nenhum diأ،logo أ© necessأ،rio. |
| âڑ، **Cards instantأ¢neos na fila** | O card aparece no momento em que vocأھ cola um link, em estado "Analisando", e أ© preenchido com tأ­tulo, plataforma e miniatura quando a anأ،lise termina. |
| âڑ ï¸ڈ **Aviso de compatibilidade** | Se o FPS ou a resoluأ§أ£o solicitados nأ£o estiverem disponأ­veis para aquele vأ­deo, o LumaGrab mantأ©m a resoluأ§أ£o e avisa vocأھ *antes* do download. |
| ًں–¼ï¸ڈ **Codec amigأ،vel para o Explorer** | Para saأ­da em MP4, o LumaGrab prefere H.264 *apenas na resoluأ§أ£o solicitada* â€” assim o Windows Explorer consegue gerar miniaturas. Nunca hأ، reduأ§أ£o de resoluأ§أ£o. |
| ًںژ¨ **أچcones QtAwesome** | أچcones vetoriais consistentes em toda a interface (botأµes, selos, diأ،logos, bandeja), atualizados em tempo real quando o tema muda. |
| ًں”¤ **Fonte Rubik** | Uma أ؛nica famأ­lia com bom hinting para ambos os sistemas de escrita, com peso de fonte explأ­cito na interface. |
| ًںŒ— **Trأھs temas** | Claro آ· Escuro آ· Sistema â€” mais uma cor de destaque personalizada. |

---

## ًںڑ€ Referأھncia de recursos

### ًں“¥ Adicionando conteأ؛do

| Recurso | Detalhes |
|---------|---------|
| Vأ­deo أ؛nico | Cole um link e pressione **Adicionar** |
| Playlist | Detectada automaticamente â†’ escolha a lista inteira ou itens individuais |
| Mأ؛ltiplas URLs | Uma URL por linha no mesmo campo |
| Arrastar e soltar | Solte links em qualquer lugar da janela |
| Monitor da أ،rea de transferأھncia | Detecta links conforme vocأھ copia, com visualizaأ§أ£o antes de adicionar (pode ser desativado) |
| Links HTTP diretos | Requisiأ§أµes `Range` com retomada em `.part` para arquivos que nأ£o sأ£o do YouTube |
| Miniaturas | Carregadas sob demanda com cache em disco |
| Pasta de salvamento | Padrأ£o global ou uma pasta por tarefa |
| Proteأ§أ£o contra duplicatas | `download_archive` para que um vأ­deo nunca seja baixado duas vezes (opcional) |

### ًںژڑï¸ڈ Qualidade, formato e saأ­da

| Opأ§أ£o | Valores |
|--------|--------|
| Resoluأ§أ£o | Melhor آ· 4K آ· 1440p آ· 1080p آ· 720p آ· 480p آ· 360p آ· Somente أ،udio |
| Taxa de quadros | Original آ· 24 آ· 30 آ· 60 (seleأ§أ£o de stream, **sem re-codificaأ§أ£o**) |
| Contأھiner | MP4 آ· MKV |
| Extraأ§أ£o de أ،udio | MP3 آ· M4A آ· WAV آ· FLAC (bitrate selecionأ،vel) |
| Legendas | `.srt` / `.vtt`, manuais e automأ،ticas, por idioma |
| Metadados | Tأ­tulo, duraأ§أ£o e miniaturas embutidos no arquivo |

### âڑ، Gerenciamento da fila e dos downloads

| Recurso | Detalhes |
|---------|---------|
| Downloads simultأ¢neos | 1â€“10 ativos ao mesmo tempo (padrأ£o 3), os demais na fila |
| Limite de velocidade | Limite global opcional, compartilhado pelos downloads ativos (0 = ilimitado) |
| Nova tentativa automأ،tica | 0â€“10 tentativas (padrأ£o 3) com backoff |
| Retomada | Downloads interrompidos continuam de onde pararam |
| Controle por tarefa | Pausar آ· Retomar آ· Cancelar آ· Tentar novamente |
| Aأ§أµes em lote | Pausar tudo آ· Retomar tudo آ· Limpar concluأ­dos |
| Persistأھncia | Fila restaurada apأ³s desligamento ou falha |
| Apأ³s a conclusأ£o | Notificaأ§أ£o + som آ· abrir arquivo ou pasta آ· desligamento opcional do PC |

### ًںژ¨ Interface, idioma e temas

| Recurso | Detalhes |
|---------|---------|
| Idiomas | Inglأھs (LTR) e أ،rabe (RTL), troca instantأ¢nea, sem reiniciar |
| Temas | Claro آ· Escuro آ· Sistema, mais uma cor de destaque personalizada (padrأ£o dourado `#F5B700`) |
| Tipografia | Famأ­lia Rubik com pesos explأ­citos |
| أچcones | QtAwesome (Font Awesome) em todo o aplicativo |
| Diأ،logo de histأ³rico | Lista completa com busca e novo download |
| Bandeja do sistema | Minimizar para a bandeja com aأ§أµes rأ،pidas |
| Estado vazio | Aviso guiado "nenhum download ainda" |

### ًں”§ Configuraأ§أµes avanأ§adas

| Recurso | Detalhes |
|---------|---------|
| Cookies | Arquivo `cookies.txt`, ou leitura direta do Firefox / Chrome / Edge |
| Proxy | String de proxy HTTP(S) / SOCKS |
| Modelo de nome de arquivo | Padrأ£o `{platform} - {title} - {date}` |
| Atualizador do yt-dlp | Verifica o PyPI, baixa o wheel, valida o **SHA-256**, faz um teste de fumaأ§a e **reverte automaticamente** em caso de falha |
| Predefiniأ§أµes padrأ£o | Qualidade, FPS, contأھiner, formato/qualidade do أ،udio |
| Verificaأ§أ£o de atualizaأ§أ£o ao iniciar | Pode ser ativada ou desativada |

---

## ًںژڑï¸ڈ Como funciona a seleأ§أ£o de qualidade

O LumaGrab monta uma string de formato do yt-dlp a partir das suas escolhas de Qualidade + FPS + Contأھiner. As regras, em ordem:

1. **A resoluأ§أ£o أ© sagrada.** Toda alternativa carrega a أ¢ncora da altura que vocأھ pediu; um filtro de taxa de quadros ou de codec nunca pode reduzi-la.
2. **O FPS أ© cortesia, nأ£o restriأ§أ£o.** Um filtro de FPS se aplica *apenas* na altura exatamente solicitada; se o vأ­deo nأ£o tiver esse FPS, o LumaGrab recorre ao melhor stream nessa altura.
3. **Avisar em vez de reduzir silenciosamente.** Se a anأ،lise mostrar que o FPS/resoluأ§أ£o solicitado nأ£o estأ، disponأ­vel, vocأھ recebe um diأ،logo de aviso antes de o download comeأ§ar â€” a qualidade أ© mantida como foi solicitada.
4. **Preferir H.264 dentro do MP4, apenas na mesma altura.** As alternativas `avc1`/`avc3` sأ£o inseridas *antes* das genأ©ricas para que o Explorer possa gerar a miniatura do arquivo; se nأ£o houver H.264 exatamente nessa altura, a seleأ§أ£o cai para qualquer codec. Ignorado por completo para **Melhor** (sem أ¢ncora de altura) e para contأھineres diferentes de MP4.
5. **Alternativa de arquivo أ؛nico.** Se o `ffmpeg` estiver indisponأ­vel, a mesma escada أ© aplicada aos formatos progressivos (vأ­deo + أ،udio em um أ؛nico arquivo).

---

## â‌“ Perguntas frequentes

<details>
<summary><b>Por que meus vأ­deos nأ£o exibem miniaturas no Windows Explorer?</b></summary>

<br/>

As miniaturas de vأ­deo do Explorer precisam de um codec que ele entenda. Arquivos **AV1** (e VP9) mostram um أ­cone genأ©rico, a menos que a <b>"AV1 Video Extension"</b> gratuita da Microsoft Store esteja instalada.

O que o LumaGrab faz a respeito:

- Em MP4, ele **prefere H.264 exatamente na resoluأ§أ£o que vocأھ solicitou**, para que novos downloads sejam compatأ­veis com miniaturas sempre que a plataforma oferecer H.264 por lأ، (a maioria dos vأ­deos tem atأ© 720p, muitos atأ© 1080p).
- Ele **nunca troca resoluأ§أ£o pelo codec** â€” se existirem apenas AV1/VP9 na altura escolhida, a qualidade vence e vocأھ ainda tem um download sem avisos.

Para tornar **os arquivos AV1 jأ، existentes** tambأ©m compatأ­veis com miniaturas, instale a **AV1 Video Extension** da Microsoft Store (gratuita, ~15 MB). Sem novo download, sem perda de qualidade.

</details>

<details>
<summary><b>Preciso ter Python ou FFmpeg instalados?</b></summary>

<br/>

Nأ£o. O pacote prأ©-compilado para Windows traz tudo. Na primeira inicializaأ§أ£o, o LumaGrab extrai o <code>files/ffmpeg-*.7z</code> incluأ­do para a pasta de dados usando o <code>7zr.exe</code> tambأ©m incluأ­do; baixar uma build oficial أ© apenas um أ؛ltimo recurso. Vocأھ tambأ©m pode colocar <code>ffmpeg.exe</code>/<code>ffprobe.exe</code> em <code>assets/bin/</code>.

</details>

<details>
<summary><b>Como as playlists se comportam?</b></summary>

<br/>

Uma URL de playlist أ© analisada de forma plana (rأ،pida) e depois renderizada como um <b>cabeأ§alho de grupo recolhأ­vel</b>, com um card por vأ­deo logo abaixo. Expanda ou recolha o grupo e baixe tudo ou apenas os itens que vocأھ marcar.

</details>

---

## ًں› ï¸ڈ Tecnologias utilizadas

| Camada | Tecnologia |
|-------|------------|
| Linguagem | Python 3.10+ |
| Interface | PySide6 (Qt 6) |
| Motor de download | yt-dlp (como biblioteca Python) |
| Processamento de mأ­dia | ffmpeg / ffprobe (incluأ­dos) |
| أچcones | QtAwesome (Font Awesome) |
| Armazenamento | SQLite (histأ³rico + fila) e JSON (configuraأ§أµes) |
| Tags de أ،udio | mutagen |
| HTTP | requests |
| Bandeja e som | QSystemTrayIcon + QSoundEffect |
| Empacotamento | PyInstaller (onedir) |

---

## ًں“‹ Requisitos

| Componente | Versأ£o |
|-----------|---------|
| Python | 3.10 ou mais recente |
| PySide6 | 6.6 ou mais recente |
| yt-dlp | 2025.1.1 ou mais recente |
| QtAwesome | 1.4 ou mais recente |
| ffmpeg | Incluأ­do â€” extraأ­do offline de `files/`; `PATH` e `assets/bin/` tambأ©m funcionam |

---

## ًں“¦ Instalaأ§أ£o

### Windows â€” prأ©-compilado

1. Baixe `LumaGrab-0.1.1-win64.zip` em [Releases](https://github.com/billelaggab/lumagrab/releases).
2. Extraia em qualquer lugar.
3. Execute `LumaGrab.exe` â€” sem Python e sem instalar FFmpeg.

### A partir do cأ³digo-fonte (desenvolvimento)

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

Crie um arquivo vazio chamado `portable.flag` ao lado de `main.py` (ou ao lado do executأ،vel). Todos os dados passam a ser gravados em `./data/` em vez de `%LOCALAPPDATA%`.

> **FFmpeg â€” automأ،tico e offline:** nenhuma cأ³pia manual e nenhuma instalaأ§أ£o extra. Na primeira inicializaأ§أ£o, o `files/ffmpeg-git-essentials.7z` incluأ­do أ© extraأ­do com o `assets/bin/7zr.exe` tambأ©m incluأ­do para a pasta de dados do usuأ،rio (`%LOCALAPPDATA%\...\bin`, ou `./data/bin` no modo portأ،til). Baixar uma build oficial acontece apenas em أ؛ltimo recurso.

---

## ًںڈ—ï¸ڈ Gerando o executأ،vel

```bash
python -m PyInstaller build/lumagrab.spec --noconfirm
```

Saأ­da: `dist\LumaGrab\LumaGrab.exe` mais a pasta `_internal\` â€” **copie a pasta inteira**, o exe nأ£o roda sozinho. O build reأ؛ne PySide6, yt-dlp, ativos do QtAwesome, أ­cones, fontes, sons e os arquivos compactados offline do ffmpeg/yt-dlp.

---

## ًں§ھ Testes

**144 testes automatizados em 17 mأ³dulos de teste**, cobrindo o construtor de formatos, a fila, chaves de i18n, o tradutor, o gerenciador de temas, أ­cones, playlists, أ،rea de transferأھncia, atualizador, detecأ§أ£o do ffmpeg e muito mais.

```bash
# Run everything
python -m pytest -q

# Verbose
python -m pytest tests/ -v

# With coverage
pip install pytest-cov
python -m pytest tests/ --cov=app --cov-report=html
```

Os testes sأ£o offline por design: sem acesso أ  rede, sem downloads reais.

---

## ًں“پ Estrutura do projeto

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

## ًں“ڑ Documentaأ§أ£o

A pasta `docs/` contأ©m a documentaأ§أ£o tأ©cnica completa (أ،rabe):

| Doc | Tأ³pico |
|-----|-------|
| [`01-overview.md`](docs/01-overview.md) | Escopo, objetivos e terminologia |
| [`02-architecture.md`](docs/02-architecture.md) | Arquitetura em camadas e fluxo de dados |
| [`03-project-structure.md`](docs/03-project-structure.md) | Pastas e responsabilidades dos mأ³dulos |
| [`04-data-models.md`](docs/04-data-models.md) | `DownloadTask`, `AppSettings`, esquema SQLite |
| [`05-ytdlp-integration.md`](docs/05-ytdlp-integration.md) | Motor, opأ§أµes, hooks, seleأ§أ£o de formato |
| [`06-queue-and-concurrency.md`](docs/06-queue-and-concurrency.md) | Gerenciador de fila, workers, tentativas |
| [`07-ui-i18n-themes.md`](docs/07-ui-i18n-themes.md) | Interface, RTL, traduأ§أµes, temas |
| [`08-storage-and-settings.md`](docs/08-storage-and-settings.md) | Configuraأ§أµes, pastas de dados, modo portأ،til |
| [`09-updater.md`](docs/09-updater.md) | Autoatualizaأ§أ£o do yt-dlp com reversأ£o |
| [`10-testing.md`](docs/10-testing.md) | Estratأ©gia e convenأ§أµes de testes |
| [`11-build-and-release.md`](docs/11-build-and-release.md) | Empacotamento e checklist de release |
| [`12-risks-and-legal.md`](docs/12-risks-and-legal.md) | Riscos, conformidade, notas legais |
| [`13-roadmap.md`](docs/13-roadmap.md) | Fases e ideias futuras |

---

## ًں—؛ï¸ڈ Roadmap

| Fase | Nome | Status | Conteأ؛do |
|-------|------|--------|---------|
| 1ï¸ڈâƒ£ | Nأ؛cleo | âœ… Concluأ­do | Motor + download de URL أ؛nica + interface bأ،sica |
| 2ï¸ڈâƒ£ | Fila | âœ… Concluأ­do | Concorrأھncia + retomada + tentativas + configuraأ§أµes |
| 3ï¸ڈâƒ£ | Conteأ؛do | âœ… Concluأ­do | Playlists + miniaturas + أ،rea de transferأھncia + arrastar e soltar |
| 4ï¸ڈâƒ£ | Experiأھncia | âœ… Concluأ­do | Idiomas + RTL + temas + histأ³rico + notificaأ§أµes |
| 5ï¸ڈâƒ£ | Lanأ§amento | âœ… Concluأ­do | Atualizador + empacotamento + modo portأ،til + testes |
| 6ï¸ڈâƒ£ | Refinamento | ًں”„ Em andamento | أچcones QtAwesome, Rubik, cards de playlist, avisos de qualidade/FPS, codec amigأ،vel para o Explorer |

**Ideias em estudo:** mais fontes de legendas, limites de velocidade por download, agendamento, cookies de perfil do navegador e idiomas adicionais.

---

## ًں¤‌ Contribuindo

Contribuiأ§أµes sأ£o bem-vindas. Antes de comeأ§ar, leia:

- ًں“– [`docs/02-architecture.md`](docs/02-architecture.md) â€” como as camadas se encaixam
- ًں“– [`docs/03-project-structure.md`](docs/03-project-structure.md) â€” onde o novo cأ³digo deve ficar
- ًں“– [`docs/10-testing.md`](docs/10-testing.md) â€” como os testes sأ£o escritos

Por favor, mantenha a suأ­te verde (`python -m pytest -q`), rode o `ruff` no cأ³digo novo e adicione testes para qualquer mudanأ§a de comportamento.

### ًںŒچ Adicionar uma traduأ§أ£o

As traduأ§أµes ficam ao lado deste arquivo como `README.<code>.md` e devem:

1. Manter **as mesmas seأ§أµes, ordem e tabelas** de [`README.md`](README.md) (a fonte da verdade).
2. Carregar a barra de idiomas completa no topo (adicione seu link lأ،, em negrito no seu prأ³prio arquivo).
3. Manter intactos comandos, caminhos, badges, URLs e referأھncias de imagem â€” reutilize `docs/Images/HomeEN.PNG`, a menos que exista uma captura no seu idioma.
4. Reconstruir o sumأ،rio para que cada link corresponda أ  أ¢ncora que o GitHub gera do seu tأ­tulo traduzido (minأ؛sculas, sem emoji, espaأ§os â†’ `-`).
5. Manter a linha de sincronizaأ§أ£o (`ًں”„ Synced with â€¦`) apontando para o commit em que a traduأ§أ£o correspondeu أ  fonte pela أ؛ltima vez.

Em seguida, abra um pull request adicionando seu arquivo e vinculando-o na barra de idiomas de todas as traduأ§أµes.

---

## ًں“„ Licenأ§a

Este projeto أ© licenciado sob a **Licenأ§a MIT** â€” veja [`LICENSE`](LICENSE) e [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) para os componentes de terceiros.

---

## âڑ–ï¸ڈ Aviso legal

> âڑ ï¸ڈ O LumaGrab foi projetado para baixar conteأ؛do que vocأھ possui ou tem permissأ£o para baixar. Ele nأ£o suporta quebrar DRM, contornar logins nem pagar assinaturas em seu nome. Os usuأ،rios sأ£o responsأ،veis por cumprir os Termos de Serviأ§o de cada plataforma e as leis de direitos autorais do seu paأ­s.

---

<p align="center">
  <b>Feito com â‌¤ï¸ڈ por Billel Aggab</b> â€¢ 2026
</p>

<p align="center">
  <a href="https://github.com/billelaggab/lumagrab">â­گ GitHub</a> â€¢
  <a href="https://github.com/billelaggab/lumagrab/releases">ًں“¦ Releases</a> â€¢
  <a href="https://github.com/billelaggab/lumagrab/issues">ًںگ› Issues</a>
</p>
