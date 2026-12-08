# 🎯 LumaGrab

> **"捕捉光影，留住此刻。"**

<p align="center">
  <b>用于下载视频与音频的桌面应用</b> • 基于 <b>yt-dlp</b>、<b>ffmpeg</b> 与 <b>PySide6</b> 打造
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.ar.md">العربية</a> · <a href="README.es.md">Español</a> · <a href="README.pt-BR.md">Português</a> · <a href="README.ru.md">Русский</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.fa.md">فارسی</a> · <a href="README.it.md">Italiano</a> · <b>中文</b>
</p>

> 🔄 **已与 [README.md](README.md) 同步 · commit 300a0f2**

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/PySide6-6.6+-green?style=for-the-badge&logo=qt" alt="PySide6 6.6+"/>
  <img src="https://img.shields.io/badge/yt--dlp-latest-orange?style=for-the-badge" alt="yt-dlp"/>
  <img src="https://img.shields.io/badge/ffmpeg-bundled-red?style=for-the-badge&logo=ffmpeg" alt="ffmpeg"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="MIT License"/>
  <img src="https://img.shields.io/badge/Tests-144%20passing-brightgreen?style=for-the-badge" alt="144 tests passing"/>
</p>

---

## 📸 截图

> 截图取自**深色主题**（应用还提供浅色主题以及“跟随系统”选项）。

<p align="center">
  <img src="docs/Images/HomeEN.PNG" alt="LumaGrab 主界面 — 英文、深色主题" width="800"/>
  <br/>
  <em>主界面 — <b>英文 (LTR) · 深色主题</b></em>
</p>

注：应用界面本身目前仅提供英文与阿拉伯语两种语言。

---

## 📑 目录

- [✨ 概览](#-概览)
- [🌟 亮点](#-亮点)
- [🚀 功能详解](#-功能详解)
- [🎚️ 画质选择的运作方式](#%EF%B8%8F-画质选择的运作方式)
- [❓ 常见问题](#-常见问题)
- [🛠️ 技术栈](#%EF%B8%8F-技术栈)
- [📋 系统要求](#-系统要求)
- [📦 安装](#-安装)
- [🏗️ 构建可执行文件](#%EF%B8%8F-构建可执行文件)
- [🧪 测试](#-测试)
- [📁 项目结构](#-项目结构)
- [📚 文档](#-文档)
- [🗺️ 路线图](#%EF%B8%8F-路线图)
- [🤝 贡献](#-贡献)
- [📄 许可证](#-许可证)
- [⚖️ 法律声明](#%EF%B8%8F-法律声明)

---

## ✨ 概览

LumaGrab 是一款桌面应用，可从 `yt-dlp` 支持的任意平台下载视频与音频 —— YouTube、Instagram、TikTok、Facebook 等 —— 也支持直接的 HTTP 链接。

`yt-dlp` 以 **Python 库**的方式使用（不调用 shell 命令），`ffmpeg` 负责媒体处理（合并流、提取音频、字幕），**PySide6 (Qt 6)** 提供原生的跨平台界面，并完整支持**阿拉伯语 RTL**。

**数据存放位置**

| 内容 | 位置 |
|------|-------|
| 设置与数据 | `%LOCALAPPDATA%\BillelAggab\LumaGrab\`（Windows） |
| 便携模式 | 可执行文件旁的 `./data/`（见下文） |
| 历史记录与队列 | `history.db`（SQLite）—— 重启或崩溃后自动恢复 |
| 设置文件 | `settings.json`（JSON） |

---

## 🌟 亮点

| 亮点 | 说明 |
|-----------|--------------|
| 📚 **播放列表卡片** | 播放列表只需分析一次，之后以可折叠的分组标题呈现，展开后每个视频一张卡片 —— 可全部下载，也可选择部分下载。 |
| 🎚️ **命令栏中的画质选项** | 画质与帧率下拉框就紧挨着 URL 输入框，取值来自你的设置默认值；无需打开对话框。 |
| ⚡ **即时队列卡片** | 粘贴链接的瞬间卡片即会出现，处于“分析中”状态，分析返回后自动填充标题、平台和缩略图。 |
| ⚠️ **兼容性警告** | 若该视频不支持所请求的帧率或分辨率，LumaGrab 会保留分辨率，并在下载*之前*提醒你。 |
| 🖼️ **资源管理器友好的编码** | 输出 MP4 时，LumaGrab 仅*在所请求的分辨率下*优先选用 H.264 —— 这样 Windows 资源管理器就能生成缩略图。绝不会降低分辨率。 |
| 🎨 **QtAwesome 图标** | 整个界面使用统一的矢量图标（按钮、徽章、对话框、托盘），切换主题时即时刷新。 |
| 🔤 **Rubik 字体** | 两种文字共用一套经过良好微调（hinting）的字族，界面中显式指定字重。 |
| 🌗 **三种主题** | 浅色 · 深色 · 跟随系统 —— 外加自定义强调色。 |

---

## 🚀 功能详解

### 📥 添加内容

| 功能 | 详情 |
|---------|---------|
| 单个视频 | 粘贴链接并点击**添加** |
| 播放列表 | 自动识别 → 可选择整个列表或单个条目 |
| 多个 URL | 同一输入框中每行一个 URL |
| 拖放 | 将链接拖放到窗口任意位置 |
| 剪贴板监听 | 复制时自动识别链接，添加前可预览（可关闭） |
| 直接 HTTP 链接 | 对非 YouTube 文件使用 `Range` 请求并支持 `.part` 断点续传 |
| 缩略图 | 懒加载，并带磁盘缓存 |
| 保存目录 | 全局默认目录，或为每个任务单独指定 |
| 重复保护 | 使用 `download_archive` 确保同一视频不会被下载两次（可选） |

### 🎚️ 画质格式与输出

| 选项 | 取值 |
|--------|--------|
| 分辨率 | 最佳 · 4K · 1440p · 1080p · 720p · 480p · 360p · 仅音频 |
| 帧率 | 原始 · 24 · 30 · 60（流选择，**不重新编码**） |
| 封装容器 | MP4 · MKV |
| 音频提取 | MP3 · M4A · WAV · FLAC（可选比特率） |
| 字幕 | `.srt` / `.vtt`，手动与自动，按语言选择 |
| 元数据 | 标题、时长、缩略图嵌入文件 |

### ⚡ 队列与下载管理

| 功能 | 详情 |
|---------|---------|
| 并发下载 | 同时 1–10 个（默认 3），其余排队等待 |
| 速度限制 | 可选的全局上限，由活动中的下载共享（0 = 不限速） |
| 自动重试 | 0–10 次（默认 3），带退避延迟 |
| 断点续传 | 中断的下载会从停止处继续 |
| 单任务控制 | 暂停 · 继续 · 取消 · 重试 |
| 批量操作 | 全部暂停 · 全部继续 · 清除已完成 |
| 持久化 | 关闭或崩溃后恢复队列 |
| 完成后 | 通知 + 提示音 · 打开文件或文件夹 · 可选自动关机 |

### 🎨 界面语言与主题

| 功能 | 详情 |
|---------|---------|
| 语言 | 英文 (LTR) 与阿拉伯语 (RTL)，即时切换，无需重启 |
| 主题 | 浅色 · 深色 · 跟随系统，外加自定义强调色（默认金色 `#F5B700`） |
| 字体 | Rubik 字族，显式字重 |
| 图标 | 全程使用 QtAwesome (Font Awesome) |
| 历史记录对话框 | 完整列表，支持搜索与重新下载 |
| 系统托盘 | 最小化到托盘，带快捷操作 |
| 空状态 | 引导式的“尚无下载”占位提示 |

### 🔧 高级设置

| 功能 | 详情 |
|---------|---------|
| Cookies | `cookies.txt` 文件，或直接从 Firefox / Chrome / Edge 读取 |
| 代理 | HTTP(S) / SOCKS 代理字符串 |
| 文件名模板 | 默认 `{platform} - {title} - {date}` |
| yt-dlp 更新器 | 检查 PyPI、下载 wheel、校验 **SHA-256**、进行冒烟测试，失败时**自动回滚** |
| 默认预设 | 画质、帧率、容器、音频格式/质量 |
| 启动时检查更新 | 可开关 |

---

## 🎚️ 画质选择的运作方式

LumaGrab 会根据你选择的画质 + 帧率 + 容器生成 yt-dlp 格式字符串。规则按顺序如下：

1. **分辨率不可动摇。** 每个备选项都带有你所请求高度的锚定条件；帧率或编码过滤绝不会降低它。
2. **帧率是锦上添花，而非硬性限制。** 帧率过滤*仅*在精确匹配所请求高度时生效；如果视频没有该帧率，LumaGrab 会回退到该高度下的最佳流。
3. **宁可警告，也不悄悄降级。** 若分析显示所请求的帧率/分辨率不可用，下载开始前你会收到警告对话框 —— 画质按请求保持不变。
4. **在 MP4 内优先 H.264，且仅限同一高度。** `avc1`/`avc3` 备选项会插入在通用选项*之前*，以便资源管理器生成缩略图；如果该精确高度下不存在 H.264，选择会继续落到任意编码。**最佳**（无高度锚定）和非 MP4 容器则完全跳过此规则。
5. **单文件回退。** 若 `ffmpeg` 不可用，同一阶梯规则会应用到渐进式格式（视频 + 音频在同一文件中）。

---

## ❓ 常见问题

<details>
<summary><b>为什么我的视频在 Windows 资源管理器里不显示缩略图？</b></summary>

<br/>

资源管理器的视频缩略图需要它能识别的编码。**AV1**（以及 VP9）文件只会显示通用图标，除非安装了 Microsoft Store 中免费的 <b>“AV1 Video Extension”</b>。

LumaGrab 的应对方式：

- 对于 MP4，它**恰好在你所请求的分辨率下优先选用 H.264**，因此只要平台在该分辨率提供 H.264，新下载就能正常生成缩略图（大多数视频到 720p 都有，许多到 1080p 也有）。
- 它**绝不会为了编码牺牲分辨率** —— 如果你所选高度下只有 AV1/VP9，画质优先，你依然能顺利完成下载而不会收到警告。

要让**已有的** AV1 文件也能生成缩略图，请从 Microsoft Store 安装 **AV1 Video Extension**（免费，约 15 MB）。无需重新下载，也没有画质损失。

</details>

<details>
<summary><b>我需要安装 Python 或 FFmpeg 吗？</b></summary>

<br/>

不需要。预构建的 Windows 包已包含全部内容。首次启动时，LumaGrab 会使用自带的 <code>7zr.exe</code> 将打包的 <code>files/ffmpeg-*.7z</code> 解压到其数据文件夹；只有在万不得已时才会下载官方构建。你也可以把 <code>ffmpeg.exe</code>/<code>ffprobe.exe</code> 放进 <code>assets/bin/</code>。

</details>

<details>
<summary><b>播放列表是如何处理的？</b></summary>

<br/>

播放列表 URL 会先被平铺分析（快速），随后渲染为一个<b>可折叠的分组标题</b>，其下每个视频一张卡片。展开或折叠该分组，全部下载或只下载你勾选的条目。

</details>

---

## 🛠️ 技术栈

| 层 | 技术 |
|-------|------------|
| 语言 | Python 3.10+ |
| 界面 | PySide6 (Qt 6) |
| 下载引擎 | yt-dlp（作为 Python 库） |
| 媒体处理 | ffmpeg / ffprobe（内置） |
| 图标 | QtAwesome (Font Awesome) |
| 存储 | SQLite（历史 + 队列）与 JSON（设置） |
| 音频标签 | mutagen |
| HTTP | requests |
| 托盘与音效 | QSystemTrayIcon + QSoundEffect |
| 打包 | PyInstaller (onedir) |

---

## 📋 系统要求

| 组件 | 版本 |
|-----------|---------|
| Python | 3.10 或更新 |
| PySide6 | 6.6 或更新 |
| yt-dlp | 2025.1.1 或更新 |
| QtAwesome | 1.4 或更新 |
| ffmpeg | 内置 —— 从 `files/` 离线解压；`PATH` 和 `assets/bin/` 同样可用 |

---

## 📦 安装

### Windows 预构建版本

1. 从 [Releases](https://github.com/billelaggab/lumagrab/releases) 下载 `LumaGrab-0.1.1-win64.zip`。
2. 解压到任意位置。
3. 运行 `LumaGrab.exe` —— 无需安装 Python，也无需安装 FFmpeg。

### 从源码运行（开发）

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

### 便携模式

在 `main.py` 旁（或可执行文件旁）创建一个名为 `portable.flag` 的空文件。此后所有数据都会写入 `./data/`，而不是 `%LOCALAPPDATA%`。

> **FFmpeg —— 自动且离线：** 无需手动复制，也无需额外安装。首次启动时，内置的 `files/ffmpeg-git-essentials.7z` 会用自带的 `assets/bin/7zr.exe` 解压到用户数据文件夹（`%LOCALAPPDATA%\...\bin`，便携模式下为 `./data/bin`）。只有在万不得已时才会下载官方构建。

---

## 🏗️ 构建可执行文件

```bash
python -m PyInstaller build/lumagrab.spec --noconfirm
```

输出：`dist\LumaGrab\LumaGrab.exe` 以及 `_internal\` 文件夹 —— **请复制整个文件夹**，exe 无法单独运行。构建过程会收集 PySide6、yt-dlp、QtAwesome 资源、图标、字体、音效以及离线的 ffmpeg/yt-dlp 压缩包。

---

## 🧪 测试

**17 个测试模块共 144 个自动化测试**，覆盖格式构建器、队列、i18n 键、翻译器、主题管理器、图标、播放列表、剪贴板、更新器、ffmpeg 检测等。

```bash
# Run everything
python -m pytest -q

# Verbose
python -m pytest tests/ -v

# With coverage
pip install pytest-cov
python -m pytest tests/ --cov=app --cov-report=html
```

测试在设计上完全离线：不访问网络，不进行真实下载。

---

## 📁 项目结构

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

## 📚 文档

`docs/` 文件夹包含完整的技术文档（阿拉伯语）：

| 文档 | 主题 |
|-----|-------|
| [`01-overview.md`](docs/01-overview.md) | 范围、目标与术语 |
| [`02-architecture.md`](docs/02-architecture.md) | 分层架构与数据流 |
| [`03-project-structure.md`](docs/03-project-structure.md) | 目录结构与模块职责 |
| [`04-data-models.md`](docs/04-data-models.md) | `DownloadTask`、`AppSettings`、SQLite 架构 |
| [`05-ytdlp-integration.md`](docs/05-ytdlp-integration.md) | 引擎、选项、钩子、格式选择 |
| [`06-queue-and-concurrency.md`](docs/06-queue-and-concurrency.md) | 队列管理器、工作线程、重试 |
| [`07-ui-i18n-themes.md`](docs/07-ui-i18n-themes.md) | 界面、RTL、翻译、主题 |
| [`08-storage-and-settings.md`](docs/08-storage-and-settings.md) | 设置、数据文件夹、便携模式 |
| [`09-updater.md`](docs/09-updater.md) | yt-dlp 自动更新与回滚 |
| [`10-testing.md`](docs/10-testing.md) | 测试策略与约定 |
| [`11-build-and-release.md`](docs/11-build-and-release.md) | 打包与发布清单 |
| [`12-risks-and-legal.md`](docs/12-risks-and-legal.md) | 风险、合规、法律说明 |
| [`13-roadmap.md`](docs/13-roadmap.md) | 阶段规划与未来构想 |

---

## 🗺️ 路线图

| 阶段 | 名称 | 状态 | 内容 |
|-------|------|--------|---------|
| 1️⃣ | 核心 | ✅ 已完成 | 引擎 + 单 URL 下载 + 基础界面 |
| 2️⃣ | 队列 | ✅ 已完成 | 并发 + 断点续传 + 重试 + 设置 |
| 3️⃣ | 内容 | ✅ 已完成 | 播放列表 + 缩略图 + 剪贴板 + 拖放 |
| 4️⃣ | 体验 | ✅ 已完成 | 语言 + RTL + 主题 + 历史 + 通知 |
| 5️⃣ | 发布 | ✅ 已完成 | 更新器 + 打包 + 便携模式 + 测试 |
| 6️⃣ | 打磨 | 🔄 进行中 | QtAwesome 图标、Rubik、播放列表卡片、画质/帧率警告、资源管理器友好编码 |

**正在考虑的想法：** 更多字幕来源、按下载限速、定时任务、浏览器配置文件 cookies、更多语言。

---

## 🤝 贡献

欢迎贡献。开始之前请先阅读：

- 📖 [`docs/02-architecture.md`](docs/02-architecture.md) —— 各层如何协同
- 📖 [`docs/03-project-structure.md`](docs/03-project-structure.md) —— 新代码应该放在哪里
- 📖 [`docs/10-testing.md`](docs/10-testing.md) —— 测试是如何编写的

请保持测试套件全绿（`python -m pytest -q`），对新代码运行 `ruff`，并为任何行为变更添加测试。

### 🌍 添加翻译

翻译文件与本文件并排放置，命名为 `README.<code>.md`，并且必须：

1. 与 [`README.md`](README.md)（事实来源）保持**相同的章节、顺序和表格**。
2. 顶部保留完整的语言栏（在那里添加你的链接，在你自己的文件中加粗）。
3. 不要改动命令、路径、徽章、URL 和图片引用 —— 除非已有你所在语言的截图，否则继续复用 `docs/Images/HomeEN.PNG`。
4. 重新生成目录，使每个链接都与 GitHub 从你翻译后的标题生成的锚点一致（转为小写、去除表情符号、空格 → `-`）。
5. 保留同步行（`🔄 已与 … 同步`），指向翻译最后一次与源文件一致的 commit。

完成后，请发起一个 pull request，加入你的文件，并在每个语言栏中链接它。

---

## 📄 许可证

本项目采用 **MIT 许可证** —— 第三方组件见 [`LICENSE`](LICENSE) 和 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)。

---

## ⚖️ 法律声明

> ⚠️ LumaGrab 旨在下载你拥有或已获授权下载的内容。它不支持破解 DRM、绕过登录，也不会代你支付订阅费用。用户须自行遵守各平台的服务条款以及所在国家的版权法律。

---

<p align="center">
  <b>由 Billel Aggab 用 ❤️ 打造</b> • 2026
</p>

<p align="center">
  <a href="https://github.com/billelaggab/lumagrab">⭐ GitHub</a> •
  <a href="https://github.com/billelaggab/lumagrab/releases">📦 发布</a> •
  <a href="https://github.com/billelaggab/lumagrab/issues">🐛 问题反馈</a>
</p>
