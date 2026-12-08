# 🎯 LumaGrab

> **"Işığı Yakala. Anı Sakla."**

<p align="center">
  <b>Videoları ve sesi indirmek için masaüstü uygulaması</b> • <b>yt-dlp</b>, <b>ffmpeg</b> ve <b>PySide6</b> üzerine kurulmuştur
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.ar.md">العربية</a> · <a href="README.es.md">Español</a> · <a href="README.pt-BR.md">Português</a> · <a href="README.ru.md">Русский</a> · <b>Türkçe</b> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.fa.md">فارسی</a> · <a href="README.it.md">Italiano</a> · <a href="README.zh-CN.md">中文</a>
</p>

> 🔄 **[README.md](README.md) ile senkronize · commit 9fa5e8a**

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/PySide6-6.6+-green?style=for-the-badge&logo=qt" alt="PySide6 6.6+"/>
  <img src="https://img.shields.io/badge/yt--dlp-latest-orange?style=for-the-badge" alt="yt-dlp"/>
  <img src="https://img.shields.io/badge/ffmpeg-bundled-red?style=for-the-badge&logo=ffmpeg" alt="ffmpeg"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="MIT License"/>
  <img src="https://img.shields.io/badge/Tests-144%20passing-brightgreen?style=for-the-badge" alt="144 tests passing"/>
</p>

---

## 📸 Ekran Görüntüsü

> Ekran görüntüsü **koyu temada** alınmıştır (uygulama ayrıca açık tema ve "sistemi izle" seçeneğiyle birlikte gelir).

<p align="center">
  <img src="docs/Images/HomeEN.PNG" alt="LumaGrab ana ekranı — İngilizce, koyu tema" width="800"/>
  <br/>
  <em>Ana ekran — <b>İngilizce (LTR) · Koyu tema</b></em>
</p>

> **Not:** Ekran görüntüsü İngilizce arayüzü göstermektedir; uygulamanın arayüzü yalnızca İngilizce ve Arapça olarak mevcuttur.

---

## 📑 Konu Başlıkları

- [✨ Genel Bakış](#-genel-bakış)
- [🌟 Öne Çıkanlar](#-öne-çıkanlar)
- [🚀 Özellik Rehberi](#-özellik-rehberi)
- [🎚️ Kalite Seçimi Nasıl Çalışır](#%EF%B8%8F-kalite-seçimi-nasıl-çalışır)
- [❓ Sıkça Sorulan Sorular](#-sıkça-sorulan-sorular)
- [🛠️ Teknoloji Yığını](#%EF%B8%8F-teknoloji-yığını)
- [📋 Gereksinimler](#-gereksinimler)
- [📦 Kurulum](#-kurulum)
- [🏗️ Çalıştırılabilir Dosyayı Oluşturma](#%EF%B8%8F-çalıştırılabilir-dosyayı-oluşturma)
- [🧪 Testler](#-testler)
- [📁 Proje Yapısı](#-proje-yapısı)
- [📚 Belgeler](#-belgeler)
- [🗺️ Yol Haritası](#%EF%B8%8F-yol-haritası)
- [🤝 Katkıda Bulunma](#-katkıda-bulunma)
- [📄 Lisans](#-lisans)
- [⚖️ Yasal Bildirim](#%EF%B8%8F-yasal-bildirim)

---

## ✨ Genel Bakış

LumaGrab, `yt-dlp` tarafından desteklenen her platformdan — YouTube, Instagram, TikTok, Facebook ve diğerleri — video ve ses indirmek için tasarlanmış bir masaüstü uygulamasıdır; ayrıca doğrudan HTTP bağlantılarını da destekler.

`yt-dlp` bir **Python kitaplığı** olarak kullanılır (komut satırı komutu yoktur), `ffmpeg` medya işlemlerini (akışları birleştirme, ses çıkarma, altyazılar) yürütür ve **PySide6 (Qt 6)** tam **Arapça RTL** desteğiyle yerel, platformlar arası bir arayüz sunar.

**Veri konumları**

| Ne | Nerede |
|------|-------|
| Ayarlar ve veriler | `%LOCALAPPDATA%\BillelAggab\LumaGrab\` (Windows) |
| Taşınabilir mod | Çalıştırılabilir dosyanın yanındaki `./data/` (aşağıya bakın) |
| Geçmiş ve kuyruk | `history.db` (SQLite) — yeniden başlatma veya çökmeden sonra geri yüklenir |
| Ayar dosyası | `settings.json` (JSON) |

---

## 🌟 Öne Çıkanlar

| Öne Çıkan | İşlevi |
|-----------|--------------|
| 📚 **Oynatma Listesi Kartları** | Bir oynatma listesi bir kez analiz edilir; ardından katlanabilir bir grup başlığı olarak gösterilir ve altında video başına tek tek kartlara açılır — tümünü ya da seçtiklerinizi indirin. |
| 🎚️ **Komut Çubuğundaki Kalite** | Kalite ve FPS açılır menileri, Ayarlarınızdaki varsayılanlarla doldurulmuş olarak URL alanının hemen yanında durur; ayrı pencereye gerek yoktur. |
| ⚡ **Anlık Kuyruk Kartları** | Kart, bağlantıyı yapıştırdığınız anda "Analiz ediliyor" durumunda görünür; analiz tamamlandığında başlık, platform ve küçük resim bilgileriyle dolar. |
| ⚠️ **Uyumluluk Uyarısı** | İstenen FPS veya çözünürlük o video için mevcut değilse LumaGrab çözünürlüğü korur ve indirmeden *önce* sizi uyarır. |
| 🖼️ **Gezgin'e Uyumlu Kodlayıcı** | MP4 çıktısında LumaGrab, H.264 kodlayıcısını *yalnızca istenen çözünürlükte* tercih eder; böylece Windows Gezgini küçük resim oluşturabilir. Asla çözünürlük düşürülmez. |
| 🎨 **QtAwesome Simgeleri** | Tüm arayüz boyunca tutarlı vektör simgeleri (düğmeler, rozetler, pencereler, tepsi); tema değiştiğinde anında yenilenir. |
| 🔤 **Rubik Yazı Tipi** | Her iki yazı sistemi için tek ve net görüntülenen bir yazı ailesi; arayüzde açık ağırlık seçimiyle. |
| 🌗 **Üç Tema** | Açık · Koyu · Sistem — ayrıca özel bir vurgu rengi. |

---

## 🚀 Özellik Rehberi

### 📥 Bağlantı Ekleme

| Özellik | Ayrıntılar |
|---------|---------|
| Tekli video | Bir bağlantıyı yapıştırın ve **Ekle** düğmesine basın |
| Oynatma listesi | Otomatik olarak algılanır → tüm listeyi ya da tek tek öğeleri seçin |
| Çoklu URL | Aynı alanda satır başına bir URL |
| Sürükle & bırak | Bağlantıları pencerenin herhangi bir yerine bırakın |
| Pano izleyici | Kopyaladıkça bağlantıları algılar, eklemeden önce önizleme sunar (devre dışı bırakılabilir) |
| Doğrudan HTTP bağlantıları | YouTube dışı dosyalar için `Range` istekleri ve `.part` ile devam ettirme |
| Küçük resimler | Disk üzerindeki önbellekle tembel (lazy) yükleme |
| Kayıt klasörü | Genel varsayılan ya da görev başına ayrı bir klasör |
| Tekrar indirmeyi önleme | `download_archive` ile bir video asla iki kez indirilmez (isteğe bağlı) |

### 🎚️ Kalite, Biçim ve Çıktı

| Seçenek | Değerler |
|--------|--------|
| Çözünürlük | En iyi · 4K · 1440p · 1080p · 720p · 480p · 360p · Yalnızca ses |
| Kare hızı | Orijinal · 24 · 30 · 60 (akış seçimi, **yeniden kodlama yok**) |
| Kapsayıcı | MP4 · MKV |
| Ses çıkarma | MP3 · M4A · WAV · FLAC (bit hızı seçilebilir) |
| Altyazılar | `.srt` / `.vtt`, manuel ve otomatik, dil bazında |
| Meta veriler | Başlık, süre ve küçük resimler dosyaya gömülü |

### ⚡ Kuyruk ve İndirme Yönetimi

| Özellik | Ayrıntılar |
|---------|---------|
| Eşzamanlı indirmeler | Aynı anda 1–10 aktif (varsayılan 3), diğerleri kuyrukta bekler |
| Hız sınırı | İsteğe bağlı genel üst sınır, aktif indirmeler arasında paylaşılır (0 = sınırsız) |
| Otomatik yeniden deneme | 0–10 deneme (varsayılan 3), geri çekilme (backoff) ile |
| Devam ettirme | Kesilen indirmeler kaldıkları yerden devam eder |
| Görev bazlı denetim | Duraklat · Devam et · İptal et · Yeniden dene |
| Toplu işlemler | Tümünü duraklat · Tümünü devam ettir · Tamamlananları temizle |
| Kalıcılık | Kuyruk, kapatma veya çökmeden sonra geri yüklenir |
| Tamamlandıktan sonra | Bildirim + ses · dosya veya klasörü aç · isteğe bağlı bilgisayarı kapatma |

### 🎨 Arayüz, Dil ve Temalar

| Özellik | Ayrıntılar |
|---------|---------|
| Diller | İngilizce (LTR) ve Arapça (RTL), anında geçiş, yeniden başlatma gerekmez |
| Temalar | Açık · Koyu · Sistem, ayrıca özel vurgu rengi (varsayılan altın `#F5B700`) |
| Tipografi | Rubik ailesi, açık ağırlıklarla |
| Simgeler | Genel çapta QtAwesome (Font Awesome) |
| Geçmiş penceresi | Arama ve yeniden indirme ile tam liste |
| Sistem tepsisi | Hızlı işlemlerle tepsiye küçültme |
| Boş durum | "Henüz indirme yok" rehberli yer tutucusu |

### 🔧 Gelişmiş Ayarlar

| Özellik | Ayrıntılar |
|---------|---------|
| Çerezler | `cookies.txt` dosyası ya da doğrudan Firefox / Chrome / Edge'den okuma |
| Proksi | HTTP(S) / SOCKS proksi metni |
| Dosya adı şablonu | Varsayılan `{platform} - {title} - {date}` |
| yt-dlp güncelleştiricisi | PyPI'yi kontrol eder, wheel dosyasını indirir, **SHA-256** doğrular, hızlı bir testten geçirir ve başarısız olursa **otomatik olarak geri alır** |
| Varsayılan ön ayarlar | Kalite, FPS, kapsayıcı, ses biçimi/kalitesi |
| Başlangıçta güncelleştirme denetimi | Açılıp kapatılabilir |

---

## 🎚️ Kalite Seçimi Nasıl Çalışır

LumaGrab, Kalite + FPS + Kapsayıcı seçimlerinizden bir yt-dlp biçim dizesi oluşturur. Kurallar, sırayla:

1. **Çözünürlük kutsaldır.** Her alternatif, istediğiniz yüksekliğin çapasını taşır; kare hızı veya kodlayıcı filtresi bunu asla düşüremez.
2. **FPS bir nezaket, kısıt değil.** FPS filtresi *yalnızca* istenen tam yükseklikte uygulanır; videoda böyle bir FPS yoksa LumaGrab, o yükseklikteki en iyi akışa geri döner.
3. **Sessizce düşürmek yerine uyarın.** Analiz, istenen FPS/çözünürlüğün mevcut olmadığını gösteriyorsa indirme başlamadan önce bir uyarı penceresi alırsınız; kalite istediğiniz gibi korunur.
4. **MP4 içinde H.264'ü tercih et, üstelik yalnızca aynı yükseklikte.** `avc1`/`avc3` alternatifleri, Gezgin'in dosyanın küçük resmini oluşturabilmesi için genel alternatiflerin *öncesine* eklenir; tam o yükseklikte H.264 yoksa seçim herhangi bir kodlayıcıya düşer. **En iyi** (yükseklik çapası yok) ve MP4 olmayan kapsayıcılar için tamamen atlanır.
5. **Tek dosyaya yedeklenme.** `ffmpeg` kullanılamıyorsa aynı merdiven ilerici (progressive) biçimlere uygulanır (video + ses tek dosyada).

---

## ❓ Sıkça Sorulan Sorular

<details>
<summary><b>Videolarım neden Windows Gezgini'nde küçük resim göstermiyor?</b></summary>

<br/>

Gezgin'in video küçük resimleri, anladığı bir kodlayıcıya ihtiyaç duyar. **AV1** (ve VP9) dosyaları, Microsoft Store'daki ücretsiz <b>"AV1 Video Extension"</b> bileşeni yüklü olmadıkça genel bir simge gösterir.

LumaGrab bunun için şunları yapar:

- MP4'te **tam olarak istediğiniz çözünürlükte H.264'ü tercih eder**; böylece platform orada H.264 sunduğunda yeni indirmeler küçük resime uygun olur (videoların çoğu 720p'ye kadar, birçoğu 1080p'ye kadar H.264 sunar).
- **Çözünürlüğü kodlayıcıya asla feda etmez** — seçtiğiniz yükseklikte yalnızca AV1/VP9 varsa kalite önceliklidir ve yine de uyarısız bir indirme alırsınız.

**Mevcut** AV1 dosyalarının da küçük resim oluşturabilmesi için Microsoft Store'dan **AV1 Video Extension** bileşenini yükleyin (ücretsiz, ~15 MB). Yeniden indirmeye gerek yok, kalite kaybı yok.

</details>

<details>
<summary><b>Python veya FFmpeg kurulu olmalı mı?</b></summary>

<br/>

Hayır. Hazır Windows paketi her şeyi içerir. İlk çalıştırmada LumaGrab, pakete dahil <code>files/ffmpeg-*.7z</code> dosyasını pakete dahil <code>7zr.exe</code> kullanarak veri klasörüne çıkarır; resmi bir sürümü indirmek yalnızca son çare olarak yapılır. Ayrıca <code>ffmpeg.exe</code>/<code>ffprobe.exe</code> dosyalarını <code>assets/bin/</code> klasörüne bırakabilirsiniz.

</details>

<details>
<summary><b>Oynatma listeleri nasıl davranır?</b></summary>

<br/>

Bir oynatma listesi URL'si düz (hızlı) biçimde analiz edilir; ardından altında video başına bir kart bulunan <b>katlanabilir bir grup başlığı</b> olarak görüntülenir. Grubu genişletin veya daraltın; her şeyi ya da yalnızca işaretlediğiniz öğeleri indirin.

</details>

---

## 🛠️ Teknoloji Yığını

| Katman | Teknoloji |
|-------|------------|
| Dil | Python 3.10+ |
| Arayüz | PySide6 (Qt 6) |
| İndirme motoru | yt-dlp (bir Python kitaplığı olarak) |
| Medya işleme | ffmpeg / ffprobe (paketle birlikte) |
| Simgeler | QtAwesome (Font Awesome) |
| Depolama | SQLite (geçmiş + kuyruk) ve JSON (ayarlar) |
| Ses etiketleme | mutagen |
| HTTP | requests |
| Tepsi ve ses | QSystemTrayIcon + QSoundEffect |
| Paketleme | PyInstaller (onedir) |

---

## 📋 Gereksinimler

| Bileşen | Sürüm |
|-----------|---------|
| Python | 3.10 veya daha yenisi |
| PySide6 | 6.6 veya daha yenisi |
| yt-dlp | 2025.1.1 veya daha yenisi |
| QtAwesome | 1.4 veya daha yenisi |
| ffmpeg | Paketle birlikte gelir — `files/` klasöründen çevrimdışı çıkarılır; `PATH` ve `assets/bin/` de çalışır |

---

## 📦 Kurulum

### Windows — Hazır Paket

1. [Releases](https://github.com/billelaggab/lumagrab/releases) sayfasından `LumaGrab-0.1.1-win64.zip` dosyasını indirin.
2. Dosyayı istediğiniz bir yere çıkarın.
3. `LumaGrab.exe` dosyasını çalıştırın — Python veya FFmpeg kurulumu gerekmez.

### Kaynaktan (Geliştirme)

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

### Taşınabilir Mod

`main.py` dosyasının (veya çalıştırılabilir dosyanın) yanına `portable.flag` adında boş bir dosya oluşturun. Böylece tüm veriler `%LOCALAPPDATA%` yerine `./data/` klasörüne yazılır.

> **FFmpeg — otomatik ve çevrimdışı:** manuel kopyalama veya ek kurulum gerekmez. İlk çalıştırmada, pakete dahil `files/ffmpeg-git-essentials.7z` arşivi, pakete dahil `assets/bin/7zr.exe` ile kullanıcı veri klasörüne çıkarılır (`%LOCALAPPDATA%\...\bin`; taşınabilir modda ise `./data/bin`). Resmi bir sürüm yalnızca son çare olarak indirilir.

---

## 🏗️ Çalıştırılabilir Dosyayı Oluşturma

```bash
python -m PyInstaller build/lumagrab.spec --noconfirm
```

Çıktı: `dist\LumaGrab\LumaGrab.exe` ve `_internal\` klasörü — **klasörün tamamını kopyalayın**; exe tek başına çalışmaz. Derleme; PySide6, yt-dlp, QtAwesome varlıklarını, simgeleri, yazı tiplerini, sesleri ve çevrimdışı ffmpeg/yt-dlp arşivlerini toplar.

---

## 🧪 Testler

**17 test modülünde 144 otomatik test**; biçim oluşturucu, kuyruk, i18n anahtarları, çevirici, tema yöneticisi, simgeler, oynatma listeleri, pano, güncelleştirici, ffmpeg algılama ve daha fazlasını kapsar.

```bash
# Run everything
python -m pytest -q

# Verbose
python -m pytest tests/ -v

# With coverage
pip install pytest-cov
python -m pytest tests/ --cov=app --cov-report=html
```

Testler tasarım gereği çevrimdışıdır: ağ erişimi yok, gerçek indirme yok.

---

## 📁 Proje Yapısı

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

## 📚 Belgeler

`docs/` klasörü tüm teknik belgeleri (Arapça) içerir:

| Belge | Konu |
|-----|-------|
| [`01-overview.md`](docs/01-overview.md) | Kapsam, hedefler ve terminoloji |
| [`02-architecture.md`](docs/02-architecture.md) | Katmanlı mimari ve veri akışı |
| [`03-project-structure.md`](docs/03-project-structure.md) | Klasörler ve modül sorumlulukları |
| [`04-data-models.md`](docs/04-data-models.md) | `DownloadTask`, `AppSettings`, SQLite şeması |
| [`05-ytdlp-integration.md`](docs/05-ytdlp-integration.md) | Motor, seçenekler, kanca (hook'lar), biçim seçimi |
| [`06-queue-and-concurrency.md`](docs/06-queue-and-concurrency.md) | Kuyruk yöneticisi, çalışan süreçler, yeniden denemeler |
| [`07-ui-i18n-themes.md`](docs/07-ui-i18n-themes.md) | Arayüz, RTL, çeviriler, tema desteği |
| [`08-storage-and-settings.md`](docs/08-storage-and-settings.md) | Ayarlar, veri klasörleri, Taşınabilir mod |
| [`09-updater.md`](docs/09-updater.md) | Geri alma özellikli yt-dlp kendini güncelleme |
| [`10-testing.md`](docs/10-testing.md) | Test stratejisi ve kuralları |
| [`11-build-and-release.md`](docs/11-build-and-release.md) | Paketleme ve yayın kontrol listesi |
| [`12-risks-and-legal.md`](docs/12-risks-and-legal.md) | Riskler, uyumluluk, hukuki notlar |
| [`13-roadmap.md`](docs/13-roadmap.md) | Aşamalar ve gelecek fikirler |

---

## 🗺️ Yol Haritası

| Aşama | Ad | Durum | İçerik |
|-------|------|--------|---------|
| 1️⃣ | Çekirdek | ✅ Tamamlandı | Motor + tek URL indirme + temel arayüz |
| 2️⃣ | Kuyruk | ✅ Tamamlandı | Eşzamanlılık + devam ettirme + yeniden denemeler + ayarlar |
| 3️⃣ | İçerik | ✅ Tamamlandı | Oynatma listeleri + küçük resimler + pano + sürükle & bırak |
| 4️⃣ | Deneyim | ✅ Tamamlandı | Diller + RTL + temalar + geçmiş + bildirimler |
| 5️⃣ | Yayın | ✅ Tamamlandı | Güncelleştirici + paketleme + Taşınabilir mod + testler |
| 6️⃣ | İyileştirme | 🔄 Devam ediyor | QtAwesome simgeleri, Rubik, oynatma listesi kartları, kalite/FPS uyarıları, Gezgin'e uyumlu kodlayıcı |

**Değerlendirilen fikirler:** daha fazla altyazı kaynağı, indirme başına hız sınırları, zamanlama, tarayıcı profili çerezleri ve ek diller.

---

## 🤝 Katkıda Bulunma

Katkılar memnuniyetle karşılanır. Başlamadan önce şunları okuyun:

- 📖 [`docs/02-architecture.md`](docs/02-architecture.md) — katmanların birbirine nasıl uyduğu
- 📖 [`docs/03-project-structure.md`](docs/03-project-structure.md) — yeni kodun nereye ait olduğu
- 📖 [`docs/10-testing.md`](docs/10-testing.md) — testlerin nasıl yazıldığı

Lütfen test paketini yeşil tutun (`python -m pytest -q`), yeni kod üzerinde `ruff` çalıştırın ve her davranış değişikliği için test ekleyin.

### 🌍 Çeviri ekleme

Çeviriler bu dosyanın yanında `README.<code>.md` adıyla bulunur ve şunları yapmalıdır:

1. [`README.md`](README.md) ile **aynı bölümleri, sırayı ve tabloları** korumalıdır (gerçek kaynak).
2. Başta tam dil çubuğu bulunmalıdır (bağlantınızı oraya ekleyin, kendi dosyanızda kalın yazın).
3. Komutları, yolları, rozetleri, URL'leri ve görsel referansları olduğu gibi bırakmalıdır — dilinizde bir ekran görüntüsü yoksa `docs/Images/HomeEN.PNG` kullanın.
4. İçindekiler tablosunu, her bağlantının çevrilmiş başlığınızdan üretilen çapa ile eşleşecek biçimde yeniden kurmalıdır (küçük harf, emojiler çıkarılmış, boşluklar → `-`).
5. Eşitleme satırını (`🔄 Synced with …`) çevirinin en son kaynakla eşleştiği commit'i gösterecek biçimde güncel tutmalıdır.

Ardından dosyanızı ekleyen ve tüm dil çubuklarından bağlayan bir pull request açın.

---

## 📄 Lisans

Bu proje **MIT Lisansı** ile lisanslanmıştır — üçüncü taraf bileşenler için [`LICENSE`](LICENSE) ve [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) dosyalarına bakın.

---

## ⚖️ Yasal Bildirim

> ⚠️ LumaGrab, sahip olduğunuz veya indirme izniniz olan içerikleri indirmek için tasarlanmıştır. DRM kırma, oturum açma adımlarının atlanması veya sizin adınıza abonelik ödemeleri desteklenmez. Kullanıcılar, her platformun Hizmet Şartları'na ve bulundukları ülkenin telif hakkı yasalarına uymaktan sorumludur.

---

<p align="center">
  <b>❤️ ile Billel Aggab tarafından yapıldı</b> • 2026
</p>

<p align="center">
  <a href="https://github.com/billelaggab/lumagrab">⭐ GitHub</a> •
  <a href="https://github.com/billelaggab/lumagrab/releases">📦 Sürümler</a> •
  <a href="https://github.com/billelaggab/lumagrab/issues">🐛 Sorunlar</a>
</p>
