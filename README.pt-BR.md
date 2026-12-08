# 🎯 LumaGrab

> **"Capture a luz. Guarde o momento."**

<p align="center">
  <b>Aplicativo desktop para baixar vídeos e áudios</b> • Baseado em <b>yt-dlp</b>, <b>ffmpeg</b> e <b>PySide6</b>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.ar.md">العربية</a> · <a href="README.es.md">Español</a> · <b>Português</b> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.fa.md">فارسی</a> · <a href="README.it.md">Italiano</a> · <a href="README.zh-CN.md">中文</a>
</p>

> 🔄 **Sincronizado com [README.md](README.md) · commit 9fa5e8a**

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/PySide6-6.6+-green?style=for-the-badge&logo=qt" alt="PySide6 6.6+"/>
  <img src="https://img.shields.io/badge/yt--dlp-latest-orange?style=for-the-badge" alt="yt-dlp"/>
  <img src="https://img.shields.io/badge/ffmpeg-bundled-red?style=for-the-badge&logo=ffmpeg" alt="ffmpeg"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="Licença MIT"/>
  <img src="https://img.shields.io/badge/Tests-144%20passing-brightgreen?style=for-the-badge" alt="144 testes aprovados"/>
</p>

---

## 📸 Captura de tela

> Capturada no **tema escuro** (o aplicativo também vem com tema claro e a opção "seguir o sistema").

<p align="center">
  <img src="docs/Images/HomeEN.PNG" alt="Tela inicial do LumaGrab — inglês, tema escuro" width="800"/>
  <br/>
  <em>Tela inicial — <b>Inglês (LTR) · Tema escuro</b></em>
</p>

> **Nota:** a interface do aplicativo em si só está disponível em inglês e árabe.

---

## 📑 Índice

- [✨ Visão geral](#-visão-geral)
- [🌟 Destaques](#-destaques)
- [🚀 Referência de recursos](#-referência-de-recursos)
- [🎚️ Como funciona a seleção de qualidade](#%EF%B8%8F-como-funciona-a-seleção-de-qualidade)
- [❓ Perguntas frequentes](#-perguntas-frequentes)
- [🛠️ Tecnologias utilizadas](#%EF%B8%8F-tecnologias-utilizadas)
- [📋 Requisitos](#-requisitos)
- [📦 Instalação](#-instalação)
- [🏗️ Gerando o executável](#%EF%B8%8F-gerando-o-executável)
- [🧪 Testes](#-testes)
- [📁 Estrutura do projeto](#-estrutura-do-projeto)
- [📚 Documentação](#-documentação)
- [🗺️ Roadmap](#%EF%B8%8F-roadmap)
- [🤝 Contribuindo](#-contribuindo)
- [📄 Licença](#-licença)
- [⚖️ Aviso legal](#%EF%B8%8F-aviso-legal)

---

## ✨ Visão geral

LumaGrab é um aplicativo desktop para baixar vídeos e áudios de qualquer plataforma suportada pelo `yt-dlp` — YouTube, Instagram, TikTok, Facebook e outras — além de links HTTP diretos.

O `yt-dlp` é usado como **biblioteca Python** (sem comandos de shell), o `ffmpeg` cuida do trabalho com mídia (unir streams, extrair áudio, legendas) e o **PySide6 (Qt 6)** fornece uma interface nativa multiplataforma com suporte completo a **árabe RTL**.

**Locais dos dados**

| O que | Onde |
|------|-------|
| Configurações e dados | `%LOCALAPPDATA%\BillelAggab\LumaGrab\` (Windows) |
| Modo portátil | `./data/` ao lado do executável (veja abaixo) |
| Histórico e fila | `history.db` (SQLite) — restaurado após reinício ou falha |
| Arquivo de configurações | `settings.json` (JSON) |

---

## 🌟 Destaques

| Destaque | O que faz |
|-----------|--------------|
| 📚 **Cards de playlist** | Uma playlist é analisada uma única vez e depois exibida como um cabeçalho de grupo recolhível, que se expande em um card por vídeo — baixe tudo ou apenas uma seleção. |
| 🎚️ **Qualidade na barra de comandos** | Os seletores de qualidade e de FPS ficam logo ao lado do campo de URL, com valores iniciais vindos das configurações padrão; nenhum diálogo é necessário. |
| ⚡ **Cards instantâneos na fila** | O card aparece no momento em que você cola um link, em estado "Analisando", e é preenchido com título, plataforma e miniatura quando a análise termina. |
| ⚠️ **Aviso de compatibilidade** | Se o FPS ou a resolução solicitados não estiverem disponíveis para aquele vídeo, o LumaGrab mantém a resolução e avisa você *antes* do download. |
| 🖼️ **Codec amigável para o Explorer** | Para saída em MP4, o LumaGrab prefere H.264 *apenas na resolução solicitada* — assim o Windows Explorer consegue gerar miniaturas. Nunca há redução de resolução. |
| 🎨 **Ícones QtAwesome** | Ícones vetoriais consistentes em toda a interface (botões, selos, diálogos, bandeja), atualizados em tempo real quando o tema muda. |
| 🔤 **Fonte Rubik** | Uma única família com bom hinting para ambos os sistemas de escrita, com peso de fonte explícito na interface. |
| 🌗 **Três temas** | Claro · Escuro · Sistema — mais uma cor de destaque personalizada. |

---

## 🚀 Referência de recursos

### 📥 Adicionando conteúdo

| Recurso | Detalhes |
|---------|---------|
| Vídeo único | Cole um link e pressione **Adicionar** |
| Playlist | Detectada automaticamente → escolha a lista inteira ou itens individuais |
| Múltiplas URLs | Uma URL por linha no mesmo campo |
| Arrastar e soltar | Solte links em qualquer lugar da janela |
| Monitor da área de transferência | Detecta links conforme você copia, com visualização antes de adicionar (pode ser desativado) |
| Links HTTP diretos | Requisições `Range` com retomada em `.part` para arquivos que não são do YouTube |
| Miniaturas | Carregadas sob demanda com cache em disco |
| Pasta de salvamento | Padrão global ou uma pasta por tarefa |
| Proteção contra duplicatas | `download_archive` para que um vídeo nunca seja baixado duas vezes (opcional) |

### 🎚️ Qualidade, formato e saída

| Opção | Valores |
|--------|--------|
| Resolução | Melhor · 4K · 1440p · 1080p · 720p · 480p · 360p · Somente áudio |
| Taxa de quadros | Original · 24 · 30 · 60 (seleção de stream, **sem re-codificação**) |
| Contêiner | MP4 · MKV |
| Extração de áudio | MP3 · M4A · WAV · FLAC (bitrate selecionável) |
| Legendas | `.srt` / `.vtt`, manuais e automáticas, por idioma |
| Metadados | Título, duração e miniaturas embutidos no arquivo |

### ⚡ Gerenciamento da fila e dos downloads

| Recurso | Detalhes |
|---------|---------|
| Downloads simultâneos | 1–10 ativos ao mesmo tempo (padrão 3), os demais na fila |
| Limite de velocidade | Limite global opcional, compartilhado pelos downloads ativos (0 = ilimitado) |
| Nova tentativa automática | 0–10 tentativas (padrão 3) com backoff |
| Retomada | Downloads interrompidos continuam de onde pararam |
| Controle por tarefa | Pausar · Retomar · Cancelar · Tentar novamente |
| Ações em lote | Pausar tudo · Retomar tudo · Limpar concluídos |
| Persistência | Fila restaurada após desligamento ou falha |
| Após a conclusão | Notificação + som · abrir arquivo ou pasta · desligamento opcional do PC |

### 🎨 Interface, idioma e temas

| Recurso | Detalhes |
|---------|---------|
| Idiomas | Inglês (LTR) e árabe (RTL), troca instantânea, sem reiniciar |
| Temas | Claro · Escuro · Sistema, mais uma cor de destaque personalizada (padrão dourado `#F5B700`) |
| Tipografia | Família Rubik com pesos explícitos |
| Ícones | QtAwesome (Font Awesome) em todo o aplicativo |
| Diálogo de histórico | Lista completa com busca e novo download |
| Bandeja do sistema | Minimizar para a bandeja com ações rápidas |
| Estado vazio | Aviso guiado "nenhum download ainda" |

### 🔧 Configurações avançadas

| Recurso | Detalhes |
|---------|---------|
| Cookies | Arquivo `cookies.txt`, ou leitura direta do Firefox / Chrome / Edge |
| Proxy | String de proxy HTTP(S) / SOCKS |
| Modelo de nome de arquivo | Padrão `{platform} - {title} - {date}` |
| Atualizador do yt-dlp | Verifica o PyPI, baixa o wheel, valida o **SHA-256**, faz um teste de fumaça e **reverte automaticamente** em caso de falha |
| Predefinições padrão | Qualidade, FPS, contêiner, formato/qualidade do áudio |
| Verificação de atualização ao iniciar | Pode ser ativada ou desativada |

---

## 🎚️ Como funciona a seleção de qualidade

O LumaGrab monta uma string de formato do yt-dlp a partir das suas escolhas de Qualidade + FPS + Contêiner. As regras, em ordem:

1. **A resolução é sagrada.** Toda alternativa carrega a âncora da altura que você pediu; um filtro de taxa de quadros ou de codec nunca pode reduzi-la.
2. **O FPS é cortesia, não restrição.** Um filtro de FPS se aplica *apenas* na altura exatamente solicitada; se o vídeo não tiver esse FPS, o LumaGrab recorre ao melhor stream nessa altura.
3. **Avisar em vez de reduzir silenciosamente.** Se a análise mostrar que o FPS/resolução solicitado não está disponível, você recebe um diálogo de aviso antes de o download começar — a qualidade é mantida como foi solicitada.
4. **Preferir H.264 dentro do MP4, apenas na mesma altura.** As alternativas `avc1`/`avc3` são inseridas *antes* das genéricas para que o Explorer possa gerar a miniatura do arquivo; se não houver H.264 exatamente nessa altura, a seleção cai para qualquer codec. Ignorado por completo para **Melhor** (sem âncora de altura) e para contêineres diferentes de MP4.
5. **Alternativa de arquivo único.** Se o `ffmpeg` estiver indisponível, a mesma escada é aplicada aos formatos progressivos (vídeo + áudio em um único arquivo).

---

## ❓ Perguntas frequentes

<details>
<summary><b>Por que meus vídeos não exibem miniaturas no Windows Explorer?</b></summary>

<br/>

As miniaturas de vídeo do Explorer precisam de um codec que ele entenda. Arquivos **AV1** (e VP9) mostram um ícone genérico, a menos que a <b>"AV1 Video Extension"</b> gratuita da Microsoft Store esteja instalada.

O que o LumaGrab faz a respeito:

- Em MP4, ele **prefere H.264 exatamente na resolução que você solicitou**, para que novos downloads sejam compatíveis com miniaturas sempre que a plataforma oferecer H.264 por lá (a maioria dos vídeos tem até 720p, muitos até 1080p).
- Ele **nunca troca resolução pelo codec** — se existirem apenas AV1/VP9 na altura escolhida, a qualidade vence e você ainda tem um download sem avisos.

Para tornar **os arquivos AV1 já existentes** também compatíveis com miniaturas, instale a **AV1 Video Extension** da Microsoft Store (gratuita, ~15 MB). Sem novo download, sem perda de qualidade.

</details>

<details>
<summary><b>Preciso ter Python ou FFmpeg instalados?</b></summary>

<br/>

Não. O pacote pré-compilado para Windows traz tudo. Na primeira inicialização, o LumaGrab extrai o <code>files/ffmpeg-*.7z</code> incluído para a pasta de dados usando o <code>7zr.exe</code> também incluído; baixar uma build oficial é apenas um último recurso. Você também pode colocar <code>ffmpeg.exe</code>/<code>ffprobe.exe</code> em <code>assets/bin/</code>.

</details>

<details>
<summary><b>Como as playlists se comportam?</b></summary>

<br/>

Uma URL de playlist é analisada de forma plana (rápida) e depois renderizada como um <b>cabeçalho de grupo recolhível</b>, com um card por vídeo logo abaixo. Expanda ou recolha o grupo e baixe tudo ou apenas os itens que você marcar.

</details>

---

## 🛠️ Tecnologias utilizadas

| Camada | Tecnologia |
|-------|------------|
| Linguagem | Python 3.10+ |
| Interface | PySide6 (Qt 6) |
| Motor de download | yt-dlp (como biblioteca Python) |
| Processamento de mídia | ffmpeg / ffprobe (incluídos) |
| Ícones | QtAwesome (Font Awesome) |
| Armazenamento | SQLite (histórico + fila) e JSON (configurações) |
| Tags de áudio | mutagen |
| HTTP | requests |
| Bandeja e som | QSystemTrayIcon + QSoundEffect |
| Empacotamento | PyInstaller (onedir) |

---

## 📋 Requisitos

| Componente | Versão |
|-----------|---------|
| Python | 3.10 ou mais recente |
| PySide6 | 6.6 ou mais recente |
| yt-dlp | 2025.1.1 ou mais recente |
| QtAwesome | 1.4 ou mais recente |
| ffmpeg | Incluído — extraído offline de `files/`; `PATH` e `assets/bin/` também funcionam |

---

## 📦 Instalação

### Windows — pré-compilado

1. Baixe `LumaGrab-0.1.1-win64.zip` em [Releases](https://github.com/billelaggab/lumagrab/releases).
2. Extraia em qualquer lugar.
3. Execute `LumaGrab.exe` — sem Python e sem instalar FFmpeg.

### A partir do código-fonte (desenvolvimento)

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

Crie um arquivo vazio chamado `portable.flag` ao lado de `main.py` (ou ao lado do executável). Todos os dados passam a ser gravados em `./data/` em vez de `%LOCALAPPDATA%`.

> **FFmpeg — automático e offline:** nenhuma cópia manual e nenhuma instalação extra. Na primeira inicialização, o `files/ffmpeg-git-essentials.7z` incluído é extraído com o `assets/bin/7zr.exe` também incluído para a pasta de dados do usuário (`%LOCALAPPDATA%\...\bin`, ou `./data/bin` no modo portátil). Baixar uma build oficial acontece apenas em último recurso.

---

## 🏗️ Gerando o executável

```bash
python -m PyInstaller build/lumagrab.spec --noconfirm
```

Saída: `dist\LumaGrab\LumaGrab.exe` mais a pasta `_internal\` — **copie a pasta inteira**, o exe não roda sozinho. O build reúne PySide6, yt-dlp, ativos do QtAwesome, ícones, fontes, sons e os arquivos compactados offline do ffmpeg/yt-dlp.

---

## 🧪 Testes

**144 testes automatizados em 17 módulos de teste**, cobrindo o construtor de formatos, a fila, chaves de i18n, o tradutor, o gerenciador de temas, ícones, playlists, área de transferência, atualizador, detecção do ffmpeg e muito mais.

```bash
# Run everything
python -m pytest -q

# Verbose
python -m pytest tests/ -v

# With coverage
pip install pytest-cov
python -m pytest tests/ --cov=app --cov-report=html
```

Os testes são offline por design: sem acesso à rede, sem downloads reais.

---

## 📁 Estrutura do projeto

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

## 📚 Documentação

A pasta `docs/` contém a documentação técnica completa (árabe):

| Doc | Tópico |
|-----|-------|
| [`01-overview.md`](docs/01-overview.md) | Escopo, objetivos e terminologia |
| [`02-architecture.md`](docs/02-architecture.md) | Arquitetura em camadas e fluxo de dados |
| [`03-project-structure.md`](docs/03-project-structure.md) | Pastas e responsabilidades dos módulos |
| [`04-data-models.md`](docs/04-data-models.md) | `DownloadTask`, `AppSettings`, esquema SQLite |
| [`05-ytdlp-integration.md`](docs/05-ytdlp-integration.md) | Motor, opções, hooks, seleção de formato |
| [`06-queue-and-concurrency.md`](docs/06-queue-and-concurrency.md) | Gerenciador de fila, workers, tentativas |
| [`07-ui-i18n-themes.md`](docs/07-ui-i18n-themes.md) | Interface, RTL, traduções, temas |
| [`08-storage-and-settings.md`](docs/08-storage-and-settings.md) | Configurações, pastas de dados, modo portátil |
| [`09-updater.md`](docs/09-updater.md) | Autoatualização do yt-dlp com reversão |
| [`10-testing.md`](docs/10-testing.md) | Estratégia e convenções de testes |
| [`11-build-and-release.md`](docs/11-build-and-release.md) | Empacotamento e checklist de release |
| [`12-risks-and-legal.md`](docs/12-risks-and-legal.md) | Riscos, conformidade, notas legais |
| [`13-roadmap.md`](docs/13-roadmap.md) | Fases e ideias futuras |

---

## 🗺️ Roadmap

| Fase | Nome | Status | Conteúdo |
|-------|------|--------|---------|
| 1️⃣ | Núcleo | ✅ Concluído | Motor + download de URL única + interface básica |
| 2️⃣ | Fila | ✅ Concluído | Concorrência + retomada + tentativas + configurações |
| 3️⃣ | Conteúdo | ✅ Concluído | Playlists + miniaturas + área de transferência + arrastar e soltar |
| 4️⃣ | Experiência | ✅ Concluído | Idiomas + RTL + temas + histórico + notificações |
| 5️⃣ | Lançamento | ✅ Concluído | Atualizador + empacotamento + modo portátil + testes |
| 6️⃣ | Refinamento | 🔄 Em andamento | Ícones QtAwesome, Rubik, cards de playlist, avisos de qualidade/FPS, codec amigável para o Explorer |

**Ideias em estudo:** mais fontes de legendas, limites de velocidade por download, agendamento, cookies de perfil do navegador e idiomas adicionais.

---

## 🤝 Contribuindo

Contribuições são bem-vindas. Antes de começar, leia:

- 📖 [`docs/02-architecture.md`](docs/02-architecture.md) — como as camadas se encaixam
- 📖 [`docs/03-project-structure.md`](docs/03-project-structure.md) — onde o novo código deve ficar
- 📖 [`docs/10-testing.md`](docs/10-testing.md) — como os testes são escritos

Por favor, mantenha a suíte verde (`python -m pytest -q`), rode o `ruff` no código novo e adicione testes para qualquer mudança de comportamento.

### 🌍 Adicionar uma tradução

As traduções ficam ao lado deste arquivo como `README.<code>.md` e devem:

1. Manter **as mesmas seções, ordem e tabelas** de [`README.md`](README.md) (a fonte da verdade).
2. Carregar a barra de idiomas completa no topo (adicione seu link lá, em negrito no seu próprio arquivo).
3. Manter intactos comandos, caminhos, badges, URLs e referências de imagem — reutilize `docs/Images/HomeEN.PNG`, a menos que exista uma captura no seu idioma.
4. Reconstruir o sumário para que cada link corresponda à âncora que o GitHub gera do seu título traduzido (minúsculas, sem emoji, espaços → `-`).
5. Manter a linha de sincronização (`🔄 Synced with …`) apontando para o commit em que a tradução correspondeu à fonte pela última vez.

Em seguida, abra um pull request adicionando seu arquivo e vinculando-o na barra de idiomas de todas as traduções.

---

## 📄 Licença

Este projeto é licenciado sob a **Licença MIT** — veja [`LICENSE`](LICENSE) e [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) para os componentes de terceiros.

---

## ⚖️ Aviso legal

> ⚠️ O LumaGrab foi projetado para baixar conteúdo que você possui ou tem permissão para baixar. Ele não suporta quebrar DRM, contornar logins nem pagar assinaturas em seu nome. Os usuários são responsáveis por cumprir os Termos de Serviço de cada plataforma e as leis de direitos autorais do seu país.

---

<p align="center">
  <b>Feito com ❤️ por Billel Aggab</b> • 2026
</p>

<p align="center">
  <a href="https://github.com/billelaggab/lumagrab">⭐ GitHub</a> •
  <a href="https://github.com/billelaggab/lumagrab/releases">📦 Releases</a> •
  <a href="https://github.com/billelaggab/lumagrab/issues">🐛 Issues</a>
</p>
