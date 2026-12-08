# ًںژ¯ LumaGrab

> **"Iإںؤ±ؤںؤ± Yakala. Anؤ± Sakla."**

<p align="center">
  <b>Videolarؤ± ve sesi indirmek iأ§in masaأ¼stأ¼ uygulamasؤ±</b> â€¢ <b>yt-dlp</b>, <b>ffmpeg</b> ve <b>PySide6</b> أ¼zerine kurulmuإںtur
</p>

<p align="center">
  <a href="README.md">English</a> آ· <a href="README.ar.md">ط§ظ„ط¹ط±ط¨ظٹط©</a> آ· <a href="README.es.md">Espaأ±ol</a> آ· <a href="README.pt-BR.md">Portuguأھs</a> آ· <a href="README.ru.md">ذ رƒرپرپذ؛ذ¸ذ¹</a> آ· <b>Tأ¼rkأ§e</b>
</p>

> ًں”„ **[README.md](README.md) ile senkronize آ· commit 9fa5e8a**

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/PySide6-6.6+-green?style=for-the-badge&logo=qt" alt="PySide6 6.6+"/>
  <img src="https://img.shields.io/badge/yt--dlp-latest-orange?style=for-the-badge" alt="yt-dlp"/>
  <img src="https://img.shields.io/badge/ffmpeg-bundled-red?style=for-the-badge&logo=ffmpeg" alt="ffmpeg"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="MIT License"/>
  <img src="https://img.shields.io/badge/Tests-144%20passing-brightgreen?style=for-the-badge" alt="144 tests passing"/>
</p>

---

## ًں“¸ Ekran Gأ¶rأ¼ntأ¼sأ¼

> Ekran gأ¶rأ¼ntأ¼sأ¼ **koyu temada** alؤ±nmؤ±إںtؤ±r (uygulama ayrؤ±ca aأ§ؤ±k tema ve "sistemi izle" seأ§eneؤںiyle birlikte gelir).

<p align="center">
  <img src="docs/Images/HomeEN.PNG" alt="LumaGrab ana ekranؤ± â€” ؤ°ngilizce, koyu tema" width="800"/>
  <br/>
  <em>Ana ekran â€” <b>ؤ°ngilizce (LTR) آ· Koyu tema</b></em>
</p>

> **Not:** Ekran gأ¶rأ¼ntأ¼sأ¼ ؤ°ngilizce arayأ¼zأ¼ gأ¶stermektedir; uygulamanؤ±n arayأ¼zأ¼ yalnؤ±zca ؤ°ngilizce ve Arapأ§a olarak mevcuttur.

---

## ًں“‘ Konu Baإںlؤ±klarؤ±

- [âœ¨ Genel Bakؤ±إں](#-genel-bakؤ±إں)
- [ًںŒں أ–ne أ‡ؤ±kanlar](#-أ¶ne-أ§ؤ±kanlar)
- [ًںڑ€ أ–zellik Rehberi](#-أ¶zellik-rehberi)
- [ًںژڑï¸ڈ Kalite Seأ§imi Nasؤ±l أ‡alؤ±إںؤ±r](#%EF%B8%8F-kalite-seأ§imi-nasؤ±l-أ§alؤ±إںؤ±r)
- [â‌“ Sؤ±kأ§a Sorulan Sorular](#-sؤ±kأ§a-sorulan-sorular)
- [ًں› ï¸ڈ Teknoloji Yؤ±ؤںؤ±nؤ±](#%EF%B8%8F-teknoloji-yؤ±ؤںؤ±nؤ±)
- [ًں“‹ Gereksinimler](#-gereksinimler)
- [ًں“¦ Kurulum](#-kurulum)
- [ًںڈ—ï¸ڈ أ‡alؤ±إںtؤ±rؤ±labilir Dosyayؤ± Oluإںturma](#%EF%B8%8F-أ§alؤ±إںtؤ±rؤ±labilir-dosyayؤ±-oluإںturma)
- [ًں§ھ Testler](#-testler)
- [ًں“پ Proje Yapؤ±sؤ±](#-proje-yapؤ±sؤ±)
- [ًں“ڑ Belgeler](#-belgeler)
- [ًں—؛ï¸ڈ Yol Haritasؤ±](#%EF%B8%8F-yol-haritasؤ±)
- [ًں¤‌ Katkؤ±da Bulunma](#-katkؤ±da-bulunma)
- [ًں“„ Lisans](#-lisans)
- [âڑ–ï¸ڈ Yasal Bildirim](#%EF%B8%8F-yasal-bildirim)

---

## âœ¨ Genel Bakؤ±إں

LumaGrab, `yt-dlp` tarafؤ±ndan desteklenen her platformdan â€” YouTube, Instagram, TikTok, Facebook ve diؤںerleri â€” video ve ses indirmek iأ§in tasarlanmؤ±إں bir masaأ¼stأ¼ uygulamasؤ±dؤ±r; ayrؤ±ca doؤںrudan HTTP baؤںlantؤ±larؤ±nؤ± da destekler.

`yt-dlp` bir **Python kitaplؤ±ؤںؤ±** olarak kullanؤ±lؤ±r (komut satؤ±rؤ± komutu yoktur), `ffmpeg` medya iإںlemlerini (akؤ±إںlarؤ± birleإںtirme, ses أ§ؤ±karma, altyazؤ±lar) yأ¼rأ¼tأ¼r ve **PySide6 (Qt 6)** tam **Arapأ§a RTL** desteؤںiyle yerel, platformlar arasؤ± bir arayأ¼z sunar.

**Veri konumlarؤ±**

| Ne | Nerede |
|------|-------|
| Ayarlar ve veriler | `%LOCALAPPDATA%\BillelAggab\LumaGrab\` (Windows) |
| Taإںؤ±nabilir mod | أ‡alؤ±إںtؤ±rؤ±labilir dosyanؤ±n yanؤ±ndaki `./data/` (aإںaؤںؤ±ya bakؤ±n) |
| Geأ§miإں ve kuyruk | `history.db` (SQLite) â€” yeniden baإںlatma veya أ§أ¶kmeden sonra geri yأ¼klenir |
| Ayar dosyasؤ± | `settings.json` (JSON) |

---

## ًںŒں أ–ne أ‡ؤ±kanlar

| أ–ne أ‡ؤ±kan | ؤ°إںlevi |
|-----------|--------------|
| ًں“ڑ **Oynatma Listesi Kartlarؤ±** | Bir oynatma listesi bir kez analiz edilir; ardؤ±ndan katlanabilir bir grup baإںlؤ±ؤںؤ± olarak gأ¶sterilir ve altؤ±nda video baإںؤ±na tek tek kartlara aأ§ؤ±lؤ±r â€” tأ¼mأ¼nأ¼ ya da seأ§tiklerinizi indirin. |
| ًںژڑï¸ڈ **Komut أ‡ubuؤںundaki Kalite** | Kalite ve FPS aأ§ؤ±lؤ±r menileri, Ayarlarؤ±nؤ±zdaki varsayؤ±lanlarla doldurulmuإں olarak URL alanؤ±nؤ±n hemen yanؤ±nda durur; ayrؤ± pencereye gerek yoktur. |
| âڑ، **Anlؤ±k Kuyruk Kartlarؤ±** | Kart, baؤںlantؤ±yؤ± yapؤ±إںtؤ±rdؤ±ؤںؤ±nؤ±z anda "Analiz ediliyor" durumunda gأ¶rأ¼nأ¼r; analiz tamamlandؤ±ؤںؤ±nda baإںlؤ±k, platform ve kأ¼أ§أ¼k resim bilgileriyle dolar. |
| âڑ ï¸ڈ **Uyumluluk Uyarؤ±sؤ±** | ؤ°stenen FPS veya أ§أ¶zأ¼nأ¼rlأ¼k o video iأ§in mevcut deؤںilse LumaGrab أ§أ¶zأ¼nأ¼rlأ¼ؤںأ¼ korur ve indirmeden *أ¶nce* sizi uyarؤ±r. |
| ًں–¼ï¸ڈ **Gezgin'e Uyumlu Kodlayؤ±cؤ±** | MP4 أ§ؤ±ktؤ±sؤ±nda LumaGrab, H.264 kodlayؤ±cؤ±sؤ±nؤ± *yalnؤ±zca istenen أ§أ¶zأ¼nأ¼rlأ¼kte* tercih eder; bأ¶ylece Windows Gezgini kأ¼أ§أ¼k resim oluإںturabilir. Asla أ§أ¶zأ¼nأ¼rlأ¼k dأ¼إںأ¼rأ¼lmez. |
| ًںژ¨ **QtAwesome Simgeleri** | Tأ¼m arayأ¼z boyunca tutarlؤ± vektأ¶r simgeleri (dأ¼ؤںmeler, rozetler, pencereler, tepsi); tema deؤںiإںtiؤںinde anؤ±nda yenilenir. |
| ًں”¤ **Rubik Yazؤ± Tipi** | Her iki yazؤ± sistemi iأ§in tek ve net gأ¶rأ¼ntأ¼lenen bir yazؤ± ailesi; arayأ¼zde aأ§ؤ±k aؤںؤ±rlؤ±k seأ§imiyle. |
| ًںŒ— **أœأ§ Tema** | Aأ§ؤ±k آ· Koyu آ· Sistem â€” ayrؤ±ca أ¶zel bir vurgu rengi. |

---

## ًںڑ€ أ–zellik Rehberi

### ًں“¥ Baؤںlantؤ± Ekleme

| أ–zellik | Ayrؤ±ntؤ±lar |
|---------|---------|
| Tekli video | Bir baؤںlantؤ±yؤ± yapؤ±إںtؤ±rؤ±n ve **Ekle** dأ¼ؤںmesine basؤ±n |
| Oynatma listesi | Otomatik olarak algؤ±lanؤ±r â†’ tأ¼m listeyi ya da tek tek أ¶ؤںeleri seأ§in |
| أ‡oklu URL | Aynؤ± alanda satؤ±r baإںؤ±na bir URL |
| Sأ¼rأ¼kle & bؤ±rak | Baؤںlantؤ±larؤ± pencerenin herhangi bir yerine bؤ±rakؤ±n |
| Pano izleyici | Kopyaladؤ±kأ§a baؤںlantؤ±larؤ± algؤ±lar, eklemeden أ¶nce أ¶nizleme sunar (devre dؤ±إںؤ± bؤ±rakؤ±labilir) |
| Doؤںrudan HTTP baؤںlantؤ±larؤ± | YouTube dؤ±إںؤ± dosyalar iأ§in `Range` istekleri ve `.part` ile devam ettirme |
| Kأ¼أ§أ¼k resimler | Disk أ¼zerindeki أ¶nbellekle tembel (lazy) yأ¼kleme |
| Kayؤ±t klasأ¶rأ¼ | Genel varsayؤ±lan ya da gأ¶rev baإںؤ±na ayrؤ± bir klasأ¶r |
| Tekrar indirmeyi أ¶nleme | `download_archive` ile bir video asla iki kez indirilmez (isteؤںe baؤںlؤ±) |

### ًںژڑï¸ڈ Kalite, Biأ§im ve أ‡ؤ±ktؤ±

| Seأ§enek | Deؤںerler |
|--------|--------|
| أ‡أ¶zأ¼nأ¼rlأ¼k | En iyi آ· 4K آ· 1440p آ· 1080p آ· 720p آ· 480p آ· 360p آ· Yalnؤ±zca ses |
| Kare hؤ±zؤ± | Orijinal آ· 24 آ· 30 آ· 60 (akؤ±إں seأ§imi, **yeniden kodlama yok**) |
| Kapsayؤ±cؤ± | MP4 آ· MKV |
| Ses أ§ؤ±karma | MP3 آ· M4A آ· WAV آ· FLAC (bit hؤ±zؤ± seأ§ilebilir) |
| Altyazؤ±lar | `.srt` / `.vtt`, manuel ve otomatik, dil bazؤ±nda |
| Meta veriler | Baإںlؤ±k, sأ¼re ve kأ¼أ§أ¼k resimler dosyaya gأ¶mأ¼lأ¼ |

### âڑ، Kuyruk ve ؤ°ndirme Yأ¶netimi

| أ–zellik | Ayrؤ±ntؤ±lar |
|---------|---------|
| Eإںzamanlؤ± indirmeler | Aynؤ± anda 1â€“10 aktif (varsayؤ±lan 3), diؤںerleri kuyrukta bekler |
| Hؤ±z sؤ±nؤ±rؤ± | ؤ°steؤںe baؤںlؤ± genel أ¼st sؤ±nؤ±r, aktif indirmeler arasؤ±nda paylaإںؤ±lؤ±r (0 = sؤ±nؤ±rsؤ±z) |
| Otomatik yeniden deneme | 0â€“10 deneme (varsayؤ±lan 3), geri أ§ekilme (backoff) ile |
| Devam ettirme | Kesilen indirmeler kaldؤ±klarؤ± yerden devam eder |
| Gأ¶rev bazlؤ± denetim | Duraklat آ· Devam et آ· ؤ°ptal et آ· Yeniden dene |
| Toplu iإںlemler | Tأ¼mأ¼nأ¼ duraklat آ· Tأ¼mأ¼nأ¼ devam ettir آ· Tamamlananlarؤ± temizle |
| Kalؤ±cؤ±lؤ±k | Kuyruk, kapatma veya أ§أ¶kmeden sonra geri yأ¼klenir |
| Tamamlandؤ±ktan sonra | Bildirim + ses آ· dosya veya klasأ¶rأ¼ aأ§ آ· isteؤںe baؤںlؤ± bilgisayarؤ± kapatma |

### ًںژ¨ Arayأ¼z, Dil ve Temalar

| أ–zellik | Ayrؤ±ntؤ±lar |
|---------|---------|
| Diller | ؤ°ngilizce (LTR) ve Arapأ§a (RTL), anؤ±nda geأ§iإں, yeniden baإںlatma gerekmez |
| Temalar | Aأ§ؤ±k آ· Koyu آ· Sistem, ayrؤ±ca أ¶zel vurgu rengi (varsayؤ±lan altؤ±n `#F5B700`) |
| Tipografi | Rubik ailesi, aأ§ؤ±k aؤںؤ±rlؤ±klarla |
| Simgeler | Genel أ§apta QtAwesome (Font Awesome) |
| Geأ§miإں penceresi | Arama ve yeniden indirme ile tam liste |
| Sistem tepsisi | Hؤ±zlؤ± iإںlemlerle tepsiye kأ¼أ§أ¼ltme |
| Boإں durum | "Henأ¼z indirme yok" rehberli yer tutucusu |

### ًں”§ Geliإںmiإں Ayarlar

| أ–zellik | Ayrؤ±ntؤ±lar |
|---------|---------|
| أ‡erezler | `cookies.txt` dosyasؤ± ya da doؤںrudan Firefox / Chrome / Edge'den okuma |
| Proksi | HTTP(S) / SOCKS proksi metni |
| Dosya adؤ± إںablonu | Varsayؤ±lan `{platform} - {title} - {date}` |
| yt-dlp gأ¼ncelleإںtiricisi | PyPI'yi kontrol eder, wheel dosyasؤ±nؤ± indirir, **SHA-256** doؤںrular, hؤ±zlؤ± bir testten geأ§irir ve baإںarؤ±sؤ±z olursa **otomatik olarak geri alؤ±r** |
| Varsayؤ±lan أ¶n ayarlar | Kalite, FPS, kapsayؤ±cؤ±, ses biأ§imi/kalitesi |
| Baإںlangؤ±أ§ta gأ¼ncelleإںtirme denetimi | Aأ§ؤ±lؤ±p kapatؤ±labilir |

---

## ًںژڑï¸ڈ Kalite Seأ§imi Nasؤ±l أ‡alؤ±إںؤ±r

LumaGrab, Kalite + FPS + Kapsayؤ±cؤ± seأ§imlerinizden bir yt-dlp biأ§im dizesi oluإںturur. Kurallar, sؤ±rayla:

1. **أ‡أ¶zأ¼nأ¼rlأ¼k kutsaldؤ±r.** Her alternatif, istediؤںiniz yأ¼ksekliؤںin أ§apasؤ±nؤ± taإںؤ±r; kare hؤ±zؤ± veya kodlayؤ±cؤ± filtresi bunu asla dأ¼إںأ¼remez.
2. **FPS bir nezaket, kؤ±sؤ±t deؤںil.** FPS filtresi *yalnؤ±zca* istenen tam yأ¼kseklikte uygulanؤ±r; videoda bأ¶yle bir FPS yoksa LumaGrab, o yأ¼kseklikteki en iyi akؤ±إںa geri dأ¶ner.
3. **Sessizce dأ¼إںأ¼rmek yerine uyarؤ±n.** Analiz, istenen FPS/أ§أ¶zأ¼nأ¼rlأ¼ؤںأ¼n mevcut olmadؤ±ؤںؤ±nؤ± gأ¶steriyorsa indirme baإںlamadan أ¶nce bir uyarؤ± penceresi alؤ±rsؤ±nؤ±z; kalite istediؤںiniz gibi korunur.
4. **MP4 iأ§inde H.264'أ¼ tercih et, أ¼stelik yalnؤ±zca aynؤ± yأ¼kseklikte.** `avc1`/`avc3` alternatifleri, Gezgin'in dosyanؤ±n kأ¼أ§أ¼k resmini oluإںturabilmesi iأ§in genel alternatiflerin *أ¶ncesine* eklenir; tam o yأ¼kseklikte H.264 yoksa seأ§im herhangi bir kodlayؤ±cؤ±ya dأ¼إںer. **En iyi** (yأ¼kseklik أ§apasؤ± yok) ve MP4 olmayan kapsayؤ±cؤ±lar iأ§in tamamen atlanؤ±r.
5. **Tek dosyaya yedeklenme.** `ffmpeg` kullanؤ±lamؤ±yorsa aynؤ± merdiven ilerici (progressive) biأ§imlere uygulanؤ±r (video + ses tek dosyada).

---

## â‌“ Sؤ±kأ§a Sorulan Sorular

<details>
<summary><b>Videolarؤ±m neden Windows Gezgini'nde kأ¼أ§أ¼k resim gأ¶stermiyor?</b></summary>

<br/>

Gezgin'in video kأ¼أ§أ¼k resimleri, anladؤ±ؤںؤ± bir kodlayؤ±cؤ±ya ihtiyaأ§ duyar. **AV1** (ve VP9) dosyalarؤ±, Microsoft Store'daki أ¼cretsiz <b>"AV1 Video Extension"</b> bileإںeni yأ¼klأ¼ olmadؤ±kأ§a genel bir simge gأ¶sterir.

LumaGrab bunun iأ§in إںunlarؤ± yapar:

- MP4'te **tam olarak istediؤںiniz أ§أ¶zأ¼nأ¼rlأ¼kte H.264'أ¼ tercih eder**; bأ¶ylece platform orada H.264 sunduؤںunda yeni indirmeler kأ¼أ§أ¼k resime uygun olur (videolarؤ±n أ§oؤںu 720p'ye kadar, birأ§oؤںu 1080p'ye kadar H.264 sunar).
- **أ‡أ¶zأ¼nأ¼rlأ¼ؤںأ¼ kodlayؤ±cؤ±ya asla feda etmez** â€” seأ§tiؤںiniz yأ¼kseklikte yalnؤ±zca AV1/VP9 varsa kalite أ¶nceliklidir ve yine de uyarؤ±sؤ±z bir indirme alؤ±rsؤ±nؤ±z.

**Mevcut** AV1 dosyalarؤ±nؤ±n da kأ¼أ§أ¼k resim oluإںturabilmesi iأ§in Microsoft Store'dan **AV1 Video Extension** bileإںenini yأ¼kleyin (أ¼cretsiz, ~15 MB). Yeniden indirmeye gerek yok, kalite kaybؤ± yok.

</details>

<details>
<summary><b>Python veya FFmpeg kurulu olmalؤ± mؤ±?</b></summary>

<br/>

Hayؤ±r. Hazؤ±r Windows paketi her إںeyi iأ§erir. ؤ°lk أ§alؤ±إںtؤ±rmada LumaGrab, pakete dahil <code>files/ffmpeg-*.7z</code> dosyasؤ±nؤ± pakete dahil <code>7zr.exe</code> kullanarak veri klasأ¶rأ¼ne أ§ؤ±karؤ±r; resmi bir sأ¼rأ¼mأ¼ indirmek yalnؤ±zca son أ§are olarak yapؤ±lؤ±r. Ayrؤ±ca <code>ffmpeg.exe</code>/<code>ffprobe.exe</code> dosyalarؤ±nؤ± <code>assets/bin/</code> klasأ¶rأ¼ne bؤ±rakabilirsiniz.

</details>

<details>
<summary><b>Oynatma listeleri nasؤ±l davranؤ±r?</b></summary>

<br/>

Bir oynatma listesi URL'si dأ¼z (hؤ±zlؤ±) biأ§imde analiz edilir; ardؤ±ndan altؤ±nda video baإںؤ±na bir kart bulunan <b>katlanabilir bir grup baإںlؤ±ؤںؤ±</b> olarak gأ¶rأ¼ntأ¼lenir. Grubu geniإںletin veya daraltؤ±n; her إںeyi ya da yalnؤ±zca iإںaretlediؤںiniz أ¶ؤںeleri indirin.

</details>

---

## ًں› ï¸ڈ Teknoloji Yؤ±ؤںؤ±nؤ±

| Katman | Teknoloji |
|-------|------------|
| Dil | Python 3.10+ |
| Arayأ¼z | PySide6 (Qt 6) |
| ؤ°ndirme motoru | yt-dlp (bir Python kitaplؤ±ؤںؤ± olarak) |
| Medya iإںleme | ffmpeg / ffprobe (paketle birlikte) |
| Simgeler | QtAwesome (Font Awesome) |
| Depolama | SQLite (geأ§miإں + kuyruk) ve JSON (ayarlar) |
| Ses etiketleme | mutagen |
| HTTP | requests |
| Tepsi ve ses | QSystemTrayIcon + QSoundEffect |
| Paketleme | PyInstaller (onedir) |

---

## ًں“‹ Gereksinimler

| Bileإںen | Sأ¼rأ¼m |
|-----------|---------|
| Python | 3.10 veya daha yenisi |
| PySide6 | 6.6 veya daha yenisi |
| yt-dlp | 2025.1.1 veya daha yenisi |
| QtAwesome | 1.4 veya daha yenisi |
| ffmpeg | Paketle birlikte gelir â€” `files/` klasأ¶rأ¼nden أ§evrimdؤ±إںؤ± أ§ؤ±karؤ±lؤ±r; `PATH` ve `assets/bin/` de أ§alؤ±إںؤ±r |

---

## ًں“¦ Kurulum

### Windows â€” Hazؤ±r Paket

1. [Releases](https://github.com/billelaggab/lumagrab/releases) sayfasؤ±ndan `LumaGrab-0.1.1-win64.zip` dosyasؤ±nؤ± indirin.
2. Dosyayؤ± istediؤںiniz bir yere أ§ؤ±karؤ±n.
3. `LumaGrab.exe` dosyasؤ±nؤ± أ§alؤ±إںtؤ±rؤ±n â€” Python veya FFmpeg kurulumu gerekmez.

### Kaynaktan (Geliإںtirme)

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

### Taإںؤ±nabilir Mod

`main.py` dosyasؤ±nؤ±n (veya أ§alؤ±إںtؤ±rؤ±labilir dosyanؤ±n) yanؤ±na `portable.flag` adؤ±nda boإں bir dosya oluإںturun. Bأ¶ylece tأ¼m veriler `%LOCALAPPDATA%` yerine `./data/` klasأ¶rأ¼ne yazؤ±lؤ±r.

> **FFmpeg â€” otomatik ve أ§evrimdؤ±إںؤ±:** manuel kopyalama veya ek kurulum gerekmez. ؤ°lk أ§alؤ±إںtؤ±rmada, pakete dahil `files/ffmpeg-git-essentials.7z` arإںivi, pakete dahil `assets/bin/7zr.exe` ile kullanؤ±cؤ± veri klasأ¶rأ¼ne أ§ؤ±karؤ±lؤ±r (`%LOCALAPPDATA%\...\bin`; taإںؤ±nabilir modda ise `./data/bin`). Resmi bir sأ¼rأ¼m yalnؤ±zca son أ§are olarak indirilir.

---

## ًںڈ—ï¸ڈ أ‡alؤ±إںtؤ±rؤ±labilir Dosyayؤ± Oluإںturma

```bash
python -m PyInstaller build/lumagrab.spec --noconfirm
```

أ‡ؤ±ktؤ±: `dist\LumaGrab\LumaGrab.exe` ve `_internal\` klasأ¶rأ¼ â€” **klasأ¶rأ¼n tamamؤ±nؤ± kopyalayؤ±n**; exe tek baإںؤ±na أ§alؤ±إںmaz. Derleme; PySide6, yt-dlp, QtAwesome varlؤ±klarؤ±nؤ±, simgeleri, yazؤ± tiplerini, sesleri ve أ§evrimdؤ±إںؤ± ffmpeg/yt-dlp arإںivlerini toplar.

---

## ًں§ھ Testler

**17 test modأ¼lأ¼nde 144 otomatik test**; biأ§im oluإںturucu, kuyruk, i18n anahtarlarؤ±, أ§evirici, tema yأ¶neticisi, simgeler, oynatma listeleri, pano, gأ¼ncelleإںtirici, ffmpeg algؤ±lama ve daha fazlasؤ±nؤ± kapsar.

```bash
# Run everything
python -m pytest -q

# Verbose
python -m pytest tests/ -v

# With coverage
pip install pytest-cov
python -m pytest tests/ --cov=app --cov-report=html
```

Testler tasarؤ±m gereؤںi أ§evrimdؤ±إںؤ±dؤ±r: aؤں eriإںimi yok, gerأ§ek indirme yok.

---

## ًں“پ Proje Yapؤ±sؤ±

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

## ًں“ڑ Belgeler

`docs/` klasأ¶rأ¼ tأ¼m teknik belgeleri (Arapأ§a) iأ§erir:

| Belge | Konu |
|-----|-------|
| [`01-overview.md`](docs/01-overview.md) | Kapsam, hedefler ve terminoloji |
| [`02-architecture.md`](docs/02-architecture.md) | Katmanlؤ± mimari ve veri akؤ±إںؤ± |
| [`03-project-structure.md`](docs/03-project-structure.md) | Klasأ¶rler ve modأ¼l sorumluluklarؤ± |
| [`04-data-models.md`](docs/04-data-models.md) | `DownloadTask`, `AppSettings`, SQLite إںemasؤ± |
| [`05-ytdlp-integration.md`](docs/05-ytdlp-integration.md) | Motor, seأ§enekler, kanca (hook'lar), biأ§im seأ§imi |
| [`06-queue-and-concurrency.md`](docs/06-queue-and-concurrency.md) | Kuyruk yأ¶neticisi, أ§alؤ±إںan sأ¼reأ§ler, yeniden denemeler |
| [`07-ui-i18n-themes.md`](docs/07-ui-i18n-themes.md) | Arayأ¼z, RTL, أ§eviriler, tema desteؤںi |
| [`08-storage-and-settings.md`](docs/08-storage-and-settings.md) | Ayarlar, veri klasأ¶rleri, Taإںؤ±nabilir mod |
| [`09-updater.md`](docs/09-updater.md) | Geri alma أ¶zellikli yt-dlp kendini gأ¼ncelleme |
| [`10-testing.md`](docs/10-testing.md) | Test stratejisi ve kurallarؤ± |
| [`11-build-and-release.md`](docs/11-build-and-release.md) | Paketleme ve yayؤ±n kontrol listesi |
| [`12-risks-and-legal.md`](docs/12-risks-and-legal.md) | Riskler, uyumluluk, hukuki notlar |
| [`13-roadmap.md`](docs/13-roadmap.md) | Aإںamalar ve gelecek fikirler |

---

## ًں—؛ï¸ڈ Yol Haritasؤ±

| Aإںama | Ad | Durum | ؤ°أ§erik |
|-------|------|--------|---------|
| 1ï¸ڈâƒ£ | أ‡ekirdek | âœ… Tamamlandؤ± | Motor + tek URL indirme + temel arayأ¼z |
| 2ï¸ڈâƒ£ | Kuyruk | âœ… Tamamlandؤ± | Eإںzamanlؤ±lؤ±k + devam ettirme + yeniden denemeler + ayarlar |
| 3ï¸ڈâƒ£ | ؤ°أ§erik | âœ… Tamamlandؤ± | Oynatma listeleri + kأ¼أ§أ¼k resimler + pano + sأ¼rأ¼kle & bؤ±rak |
| 4ï¸ڈâƒ£ | Deneyim | âœ… Tamamlandؤ± | Diller + RTL + temalar + geأ§miإں + bildirimler |
| 5ï¸ڈâƒ£ | Yayؤ±n | âœ… Tamamlandؤ± | Gأ¼ncelleإںtirici + paketleme + Taإںؤ±nabilir mod + testler |
| 6ï¸ڈâƒ£ | ؤ°yileإںtirme | ًں”„ Devam ediyor | QtAwesome simgeleri, Rubik, oynatma listesi kartlarؤ±, kalite/FPS uyarؤ±larؤ±, Gezgin'e uyumlu kodlayؤ±cؤ± |

**Deؤںerlendirilen fikirler:** daha fazla altyazؤ± kaynaؤںؤ±, indirme baإںؤ±na hؤ±z sؤ±nؤ±rlarؤ±, zamanlama, tarayؤ±cؤ± profili أ§erezleri ve ek diller.

---

## ًں¤‌ Katkؤ±da Bulunma

Katkؤ±lar memnuniyetle karإںؤ±lanؤ±r. Baإںlamadan أ¶nce إںunlarؤ± okuyun:

- ًں“– [`docs/02-architecture.md`](docs/02-architecture.md) â€” katmanlarؤ±n birbirine nasؤ±l uyduؤںu
- ًں“– [`docs/03-project-structure.md`](docs/03-project-structure.md) â€” yeni kodun nereye ait olduؤںu
- ًں“– [`docs/10-testing.md`](docs/10-testing.md) â€” testlerin nasؤ±l yazؤ±ldؤ±ؤںؤ±

Lأ¼tfen test paketini yeإںil tutun (`python -m pytest -q`), yeni kod أ¼zerinde `ruff` أ§alؤ±إںtؤ±rؤ±n ve her davranؤ±إں deؤںiإںikliؤںi iأ§in test ekleyin.

### ًںŒچ أ‡eviri ekleme

أ‡eviriler bu dosyanؤ±n yanؤ±nda `README.<code>.md` adؤ±yla bulunur ve إںunlarؤ± yapmalؤ±dؤ±r:

1. [`README.md`](README.md) ile **aynؤ± bأ¶lأ¼mleri, sؤ±rayؤ± ve tablolarؤ±** korumalؤ±dؤ±r (gerأ§ek kaynak).
2. Baإںta tam dil أ§ubuؤںu bulunmalؤ±dؤ±r (baؤںlantؤ±nؤ±zؤ± oraya ekleyin, kendi dosyanؤ±zda kalؤ±n yazؤ±n).
3. Komutlarؤ±, yollarؤ±, rozetleri, URL'leri ve gأ¶rsel referanslarؤ± olduؤںu gibi bؤ±rakmalؤ±dؤ±r â€” dilinizde bir ekran gأ¶rأ¼ntأ¼sأ¼ yoksa `docs/Images/HomeEN.PNG` kullanؤ±n.
4. ؤ°أ§indekiler tablosunu, her baؤںlantؤ±nؤ±n أ§evrilmiإں baإںlؤ±ؤںؤ±nؤ±zdan أ¼retilen أ§apa ile eإںleإںecek biأ§imde yeniden kurmalؤ±dؤ±r (kأ¼أ§أ¼k harf, emojiler أ§ؤ±karؤ±lmؤ±إں, boإںluklar â†’ `-`).
5. Eإںitleme satؤ±rؤ±nؤ± (`ًں”„ Synced with â€¦`) أ§evirinin en son kaynakla eإںleإںtiؤںi commit'i gأ¶sterecek biأ§imde gأ¼ncel tutmalؤ±dؤ±r.

Ardؤ±ndan dosyanؤ±zؤ± ekleyen ve tأ¼m dil أ§ubuklarؤ±ndan baؤںlayan bir pull request aأ§ؤ±n.

---

## ًں“„ Lisans

Bu proje **MIT Lisansؤ±** ile lisanslanmؤ±إںtؤ±r â€” أ¼أ§أ¼ncأ¼ taraf bileإںenler iأ§in [`LICENSE`](LICENSE) ve [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) dosyalarؤ±na bakؤ±n.

---

## âڑ–ï¸ڈ Yasal Bildirim

> âڑ ï¸ڈ LumaGrab, sahip olduؤںunuz veya indirme izniniz olan iأ§erikleri indirmek iأ§in tasarlanmؤ±إںtؤ±r. DRM kؤ±rma, oturum aأ§ma adؤ±mlarؤ±nؤ±n atlanmasؤ± veya sizin adؤ±nؤ±za abonelik أ¶demeleri desteklenmez. Kullanؤ±cؤ±lar, her platformun Hizmet إ‍artlarؤ±'na ve bulunduklarؤ± أ¼lkenin telif hakkؤ± yasalarؤ±na uymaktan sorumludur.

---

<p align="center">
  <b>â‌¤ï¸ڈ ile Billel Aggab tarafؤ±ndan yapؤ±ldؤ±</b> â€¢ 2026
</p>

<p align="center">
  <a href="https://github.com/billelaggab/lumagrab">â­گ GitHub</a> â€¢
  <a href="https://github.com/billelaggab/lumagrab/releases">ًں“¦ Sأ¼rأ¼mler</a> â€¢
  <a href="https://github.com/billelaggab/lumagrab/issues">ًںگ› Sorunlar</a>
</p>
