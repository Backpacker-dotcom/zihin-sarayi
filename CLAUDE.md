# Solis — Claude için proje rehberi

Bu dosyayı her oturumun başında oku. Amaç: kodun tamamını baştan taramadan doğru yere gidip çalışmak.
Dosya güncel kalmalı: bir aşama bitince, önemli bir karar alınınca ya da yapı değişince **"Nerede kaldık"** bölümünü güncelle.

## Proje özeti

- **Solis · Otel & Dil Akademisi** (eski adı Zihin Sarayı). Sahibi: Ufuk Gülen (Ortunç Otel ön büro müdürü).
- Otel ön büro ekibi için A0–C1 İngilizce eğitim uygulaması: konu anlatımı dersleri, otel İngilizcesi (departmanlara göre), kelime kartları, sınavlar, ödevler, karne, yarışmalar, bulmacalar, Hocaya sor.
- Roller: **owner** (Ufuk), **öğretmen** (İrem Yıldız), **öğrenci** (ekip). Kullanıcı adı + şifreyle giriş.
- Owner'ın kendi sınavları, ilerlemesi ve oyun puanları kimseye görünmez (`me/<uid>` dalı) — bu kural bozulmamalı.
- Kullanıcı ile her zaman **Türkçe** konuş. Uygulama metinleri Türkçe, öğretilen içerik İngilizce.

## Dosya haritası

| Dosya | Ne işe yarar |
|---|---|
| `index.html` | **Canlı uygulamanın tamamı** (~9.900 satır, ~1,2 MB). Tek dosya: CSS + `RAW` içerik verisi + tüm JS. |
| `yeni/index.html` | **Ege Güneşi yeniden tasarımının önizlemesi.** Canlıyı etkilemez. |
| `database.rules.json` | Firebase Realtime Database güvenlik kuralları (canlı). |
| `database.rules.setup.json` | Kurulum ekranının kullandığı kural metni; `database.rules.json` ile birebir aynı değil, birini değiştirirken ötekini de kontrol et. |
| `version.json` | APK'nın "yeni sürüm var" uyarısı için sürüm ve not. Actions günceller. |
| `Solis.apk`, `ZihinSarayi.apk` | Derlenmiş APK (ikisi aynı; eski bağlantılar için ikinci ad korunuyor). Elle düzenleme. |
| `android/` | APK kaynağı: WebView kabuğu (`MainActivity.java`), manifest, ikon. |
| `.github/workflows/build-apk.yml` | APK'yı derleyip imzalayan ve `version.json`'u güncelleyen iş akışı. |
| `README.md` | Kullanıcıya dönük kurulum, güvenlik ve sürüm notları. |

### `index.html` içinde yön bulma

Dosya büyük: **asla tamamını okuma.** `grep -n` ile bölümü bul, sonra yalnızca o aralığı oku.

- `<style>` … `</style>`: satır ~1–640. Katmanlar sırayla üst üste biner; sonraki katman öncekini ezer:
  - `5.0 görünüm katmanı: "Ege gecesi"` (eski görünüm)
  - `/* EGE GÜNEŞİ · Aşama N … */` başlıkları — yalnızca `yeni/index.html` içinde
- `const RAW={` (satır ~642): ders, kelime (A1–C1), otel cümleleri, sınav içerikleri. İçerik değişiklikleri buraya.
- Sonrası: uygulama JS'i (Firebase REST çağrıları, ekranlar, sınav motoru, panel). Fonksiyon adıyla `grep` et (ör. `pzToggleTeam`, `function render`).

## Yayın ve dağıtım

- GitHub Pages, `main` dalının kökünden yayınlar:
  - Canlı: https://backpacker-dotcom.github.io/zihin-sarayi/
  - Önizleme: https://backpacker-dotcom.github.io/zihin-sarayi/yeni/
- APK, canlı `index.html`'i uzaktan yükler (`REMOTE_HTML`); içine çevrimdışı yedek olarak da gömülür. Yani **canlı `index.html`'e her push, herkesin uygulamasını değiştirir.**
- `index.html`, `android/**` veya workflow değişince Actions APK'yı otomatik derler ve `[skip ci]` commit'iyle geri yükler. Push'tan önce `git pull` yap, yoksa çakışırsın.
- `yeni/` ve `CLAUDE.md` değişiklikleri APK derlemesini tetiklemez.
- `database.rules.json` değişirse Firebase konsolunda **Rules → yapıştır → Publish** gerekir. Ufuk bu adımı Claude'un tarayıcıdan kendisinin yapmasını istiyor (Firebase projesi: `zihin-sarayi`).

## Çalışma kuralları

1. **Veri yollarını ve kayıt yapısını bozma.** Firebase'teki mevcut yollar, kullanıcı girişleri ve kayıtlar (notlar, sınav sonuçları, ödevler) kalıcıdır; geriye dönük uyumu koru.
2. **Dış kaynak yok:** harici font, kütüphane, CDN, resim yok. Her şey `index.html` içinde (CSP de buna göre kurulu).
3. Büyük işlerde önce aşamalı plan yaz, Ufuk onaylayınca kodla.
4. Ufuk Mac'te geliştirici ortamı (Android Studio, Xcode) kurmak istemiyor. Her şey bu depo + GitHub Actions + telefona APK yolu ile ilerler.
5. Değişiklikten sonra en azından JS sözdizimini kontrol et (`<script>` bloğunu ayıklayıp `node --check`), mümkünse sayfayı tarayıcıda açıp konsolda hata olmadığına bak.
6. Commit mesajları Türkçe, sürüm numarasıyla: `6.0.1: …`. README'deki sürüm notlarını büyük değişikliklerde güncelle.
7. Güvenlik kurallarını gevşetme; öğrenci yalnızca kendi verisini okur, gönderilmiş sonuçlar ve mesajlar değiştirilemez.

## Nerede kaldık (güncel tutun)

**Son güncelleme: 8 Aralık 2026 — sürüm 6.0.1 canlıda.**

### Ege Güneşi yeniden tasarımı (devam ediyor)

- Amaç: uygulama "eski" görünüyor; daha modern, canlı, eğlenceli bir görünüm. **Yalnızca görsel katman ve etkileşimler** yenilenir; iş mantığı, veri yapısı ve kayıt mekanizması aynen kalır.
- İş akışı: Claude prompt yazar → Gemini örnek ekranlar tasarlar → çıkan HTML referans olarak gelir → Claude tasarımı çalışan uygulamaya uygular. Gemini gerçek `index.html`'i yeniden yazmaz. Ufuk, eksik bir şey olursa Claude'un Gemini sohbetine prompt yazıp kendisinin denemesine izin verdi.
- **Çalışma dalı: `ege-gunesi`.** Yeni tasarımın `index.html`'i, Android değişiklikleri (uyarlanabilir ikon, tema köprüsü), Gemini'nin beş referans HTML'i (`design-ref/`) ve aşama betikleri (`tools/ege-gunesi/`) bu dalda. `main`'deki `yeni/index.html`, o daldaki `index.html`'in kopyasıdır: aşama bitince `git show ege-gunesi:index.html > yeni/index.html` ile güncellenir.
- Android değişiklikleri yalnızca dalda; APK canlıya geçiş günü derlenecek (cihazda henüz denenmedi). Geçişten önce `APK_KEYSTORE_B64` secret'ının tanımlı olduğunu kontrol et: yoksa her derleme yeni anahtarla imzalanır ve APK eskisinin üzerine kurulmaz.
- Renk sistemi: `--color-primary` (gün batımı turuncusu), `--color-aegean` (Ege mavisi), altın vurgu; açık ve koyu tema değişkenleri `yeni/index.html` başında.
- Yayın planı: tüm aşamalar `yeni/` önizlemesinde bitti; web tarafı 8 Ara 2026'da canlıya alındı (7.0). Android kabuğu ayrı adım olarak bekliyor (aşağıdaki tablo). Bundan sonra canlı değişiklikler doğrudan kök `index.html`'de yapılır; `ege-gunesi` dalı tasarım araçları (`tools/ege-gunesi/`, `design-ref/`) için arşivdir.

| Aşama | Durum |
|---|---|
| 1 · CSS değişkenleri (açık/koyu tema), tipografi, 24 ikon, Pamuk SVG bileşenleri | ✅ `yeni/` içinde |
| 2 · Logo ("Doğan Hece"), açılış ekranı, navigasyon kabuğu (mobil 7 sekme / masaüstü yan menü) | ✅ `yeni/` içinde |
| 3 · Bugün + Dersler + Ders Adımı | ✅ `yeni/` içinde |
| 4 · Sınav + Sınav Sonucu | ✅ `yeni/` içinde |
| 5 · Otel İngilizcesi + Kelime Kartları + Yarış + Bulmaca | ✅ `yeni/` içinde (otel "Öğrendim"/ilerleme çubuğu, yavaş dinleme ve rozet ilerleme çubukları yapılmadı: veri yok, Ufuk'un kararı bekleniyor) |
| 6 · Hareket vitrinindeki mikro-animasyonlar | ✅ `yeni/` içinde (iskelet görünümü yapılmadı: uygulamada gerçek bir yükleme anı yok; sekme göstergesi kayması yerine içerik geçişi var) |
| 7 · Tasarımı çizilmemiş ekranlar: öğretmen paneli, mesajlar, ödev, karne, giriş, ayarlar (Claude'un eklediği aşama) | ✅ `yeni/` içinde |
| Canlıya geçiş (web): dal `ege-gunesi` → kök `index.html` | ✅ 8 Ara 2026, sürüm 7.0. `yeni/` artık ana adrese yönlendiriyor. |
| Canlıya geçiş (Android kabuğu): dalın `android/` klasörü (yeni simge, açık tema çubukları, `night()`/`bars()` köprüsü, titreşim izni) | ⏳ **bekliyor** — hiç derlenmedi, cihazda denenmedi. Depoda `APK_KEYSTORE_B64` yok: her derleme yeni anahtarla imzalanıyor (8 Ara'da doğrulandı), yani yeni APK eskisinin üstüne kurulmaz. Ufuk karar verince: önce sabit anahtar, sonra `android/` birleştirme, cihaz testi, sürüm 7.0 ile duyuru. |

Her aşamanın kabulü: 375 px ve 1280 px genişlikte, açık ve koyu temada kontrol; `prefers-reduced-motion` desteği; Android WebView + iPhone Safari uyumu.
Ders adımı, sınav ve kelime kartı oturumunda alt menü gizlenir, yerine sabit "Geri / Devam" çubuğu gelir. Emojiler tek çizgi ikonlarla değişir.
Tasarımda olup veride karşılığı olmayan öğeler (kelime kartında IPA, 0,75x yavaş dinleme, rozet ilerleme çubuğu vb.) sahte veriyle doldurulmaz; ilgili aşamada Ufuk'a liste hâlinde sorulur.
Tasarım teslim dokümanı Ufuk'un Google Drive'ında: "Solis — Tasarım Teslim Dokümanı (Claude Handoff).md".

Onaylanmış tasarım kararları:
- Ders yıldızları, ünite sınavındaki en iyi puandan hesaplanır (kayıt yapısı değişmez): %85 ve üzeri 3, %60 ve üzeri 2, altı 1 yıldız; sınav yoksa boş yıldız.
- Uygulamada ders kilidi yok; haritada bitmemiş dersler "açık" durak olarak görünür ve tıklanabilir (tasarımdaki kilitli durak kullanılmadı).
- Sınavda boşluk doldurma soruları yazarak cevaplanır (tasarımdaki çip bankası için veri yok); sonuç ekranında "sınavı tekrar çöz" düğmesi eklenmedi (davranış değişikliği olurdu).
- Tema tercihi `localStorage`'da `solis-theme` anahtarında (kayıt yapısının dışında); varsayılan "Sistem".
- Kart düğmeleri uygulamanın gerçek puanlarını ve tekrar aralıklarını gösterir.
- Öğretmen/owner sekmeleri (Panel, Kutu, Sor) telefonda tek bir **"Ekip"** düğmesi altında, masaüstünde yan menüde ayrı bir grup. Menü sıkışık olmamalı.

### Açık konular

- Ufuk İngilizceyi Türkçe deyimlerle düşündüğü için takılıyor ("bana asılıyor" gibi anlamları İngilizceye aktarmak). İlk adım: sesli hikâye **s7 "Word for Word"** (B1, 8 Ara 2026) bu konuyu işliyor. İleride ayrı bir deyim bölümü iyi olabilir.
- Sesli hikâyeler `const STORIES=[` dizisinde (s1–s7). Yeni hikâye hem `index.html`'e hem **`ege-gunesi` dalındaki `index.html`'e** eklenmeli. `yeni/index.html` o daldan kopyalandığı için yalnızca `yeni/`'ye yapılan değişiklik bir sonraki aşamada silinir.
- Bulmacalar `const PUZZLES=[` dizisinde. Kelime avı (`k:'ws'`) 10 tane: p1, p2, p3 + 6.0.3 ile gelen p13, p14, p15, p16, p18, p21, p23 (8 Ara 2026). Izgara, bulmaca kimliğinden türetilen tohumla üretilir: kimlik değişirse ızgara, en iyi puanlar ve kilit durumu da değişir; mevcut kimliklere dokunma. Yeni kelime avında kimliği, ızgarada istenmeyen rastlantı kelime çıkmayacak şekilde seç (dal: `tools/ege-gunesi/pzcheck.py`, `pzplay.py`). Yeni bulmacalar öğrencilere kilitli gelir; Ufuk Bulmaca sekmesinden açar.
- **Canlı `index.html`'e yapılan her içerik ya da hata düzeltmesi `ege-gunesi` dalına da taşınmalı** (ör. `git diff <commit>^ <commit> -- index.html` yamasını dalda uygula). Aksi halde canlıya geçişte kaybolur.
