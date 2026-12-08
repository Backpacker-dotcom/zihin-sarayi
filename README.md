# Solis · Otel & Dil Akademisi

Ön büro ve otelcilik ekibi için İngilizce eğitim uygulaması *(eski adıyla Zihin Sarayı)*: A0–C1 konu anlatımı dersleri, Zeytin Otel hikâyesi, sesli hikâyeler, otel İngilizcesi, kelime kartları, hafıza sarayı, bulmacalar, takım düelloları ve 64+ hazır sınav.
Öğretmen not verir, mesajlaşır, ödev ve kendi sınavını/yarışmasını oluşturur. Veriler Firebase Realtime Database'te ekip koduyla tutulur.

- Uygulama: https://backpacker-dotcom.github.io/zihin-sarayi/
- `index.html` uygulamanın kendisidir; bu dosya güncellenince herkes bir sonraki açılışta yeni sürümü görür.

## İlk kurulum (yönetici, bir kez)

Zihin Sarayı için **ayrı bir Firebase projesi** önerilir (Turno'nun açık kurallarından etkilenmemesi için).

1. console.firebase.google.com → **Proje ekle** (ör. `zihin-sarayi`). Analytics gerekmez.
2. **Authentication** → Get started → Sign-in method → **Email/Password** → Enable → Save.
3. **Realtime Database** → Veritabanı oluştur → konum *europe-west1* → kilitli modda başlat.
4. **Rules** sekmesine `database.rules.json` dosyasının içeriğini yapıştır → **Publish**.
   (Uygulamadaki kurulum ekranında "Kuralları kopyala" düğmesi de aynı metni verir.)
5. ⚙ **Proje ayarları** → Genel → **Web API Key** değerini kopyala.
6. Uygulamayı aç → **Ekip kur** → veritabanı adresi + Web API anahtarı → yönetici hesabın (e-posta önerilir) → Ekibi kur.
7. Panel › Kullanıcılar'dan ekibi ekle; her kişinin giriş bilgisini WhatsApp'tan gönder.

## Güvenlik

- Şifreler Firebase Authentication'da tutulur; uygulama veritabanında şifre ya da şifre karması yoktur.
- Her istek sunucu tarafında `database.rules.json` kurallarıyla denetlenir:
  - Öğrenci yalnızca kendi sonuçlarını, notlarını, mesajlarını, karnelerini ve özel sorularını okuyabilir.
  - Not verme, ödev, sınav hazırlama, içerik düzenleme ve kullanıcı yönetimi yalnızca öğretmen ve yöneticidedir.
  - Öğretmen yalnızca öğrenci hesabı açıp değiştirebilir; öğretmen atamak, ayarlar ve kullanıcı silmek yöneticidedir.
  - Gönderilmiş sınav sonuçları ve mesajlar sonradan değiştirilemez ya da silinemez.
  - Pasifleştirilen kişi ekip verisine anında erişimini kaybeder.
- Sayfa yalnızca Firebase, Google giriş servisleri ve FormSubmit ile konuşabilir (Content-Security-Policy).
- "Ortak bilgisayar" seçeneğiyle girilen oturum, tarayıcı kapanınca ve 30 dakika hareketsizlikte kapanır.
- Otomatik sınav puanları öğrencinin cihazında hesaplanır; resmî değerlendirme için öğretmen notu esas alınmalıdır.

## Yarış, ilan panosu ve çıktılar (3.1)

- **Yarış sekmesi:** Günün yarışması (herkese aynı 10 soru, tek hak, süre yok), Üç Can oyunu, haftalık XP ligi, ekip hedefi, 18 rozet.
- **İlan panosu:** Panel › 📌 İlan sekmesinden sınav sonucu, başarı sıralaması, karne listesi ya da lig tablosu yayınlanır; herkes Yarış sekmesinde görür. Her ilan A4 yazdırılır / PDF yapılır.
- **Yarışmalar (3.2):** Panel › 🏁 Yarışma sekmesinden öğretmen ya da yönetici kendi yarışmasını kurar (hazır bir sınavdan ya da kendi yazdığı sorulardan); tek hak, isteğe bağlı son gün, ödül ve gizli sıralama; bitince sonuç tek dokunuşla ilan panosuna asılır.
- **Ödevler:** kişiye ayrı ayrı gönderme, öğrencinin yazılı cevap teslimi, ödev kâğıdı (cevap anahtarıyla) ve ödev çizelgesi çıktısı.
- **Sınav sonuçları:** öğrenci ve öğretmen için sonuç belgesi çıktısı.

> 3.1 ve 3.2 ile `database.rules.json` güncellendi. Firebase › Realtime Database › Rules sekmesine yeni dosyayı yapıştırıp **Publish** etmek gerekir.

## Yöneticinin gizliliği (3.3)

Yöneticinin (owner) kendi sınav sonuçları, ilerlemesi, günün yarışması ve oyun puanları yalnızca kendisinin okuyabildiği `me/<uid>` dalında tutulur; öğretmen ve öğrenciler bunları göremez, ligde ve sıralamalarda görünmez.

## Sonuç yayınlama ve Bugüne bir cümle (3.7)

- Öğrenci sınav puanını, doğru-yanlışlarını ve otomatik karnesini öğretmen/yönetici "📢 Yayınla" deyince görür (Panel › Öğrenciler, öğrencinin Sınavlar sekmesi, Sınav analizi ya da İlan).
- **Bugüne bir cümle:** her öğrenci günde bir İngilizce cümle yazar, herkes oylar; 5 ve üzeri oy alan cümleler havuza girer, Bugün ekranında her gün havuzdan bir cümle gösterilir.

> 3.7 ile `database.rules.json` güncellendi; Firebase'e yeniden yapıştırıp Publish edin.

## 3.8 · Genel kontrol

- Cevap kontrolü esnetildi: Türkçe klavye (İ/ı), kısaltmalar (I'm / I am, dont), rakam/yazı (7 / seven), saat yazımları, İngiliz/Amerikan yazımı.
- Otomatik üretilen sorularda aynı anlamlı iki doğru şık çıkması engellendi.
- Yarım kalan sınav cihazda saklanır; internet yokken sonuçlar giden kutusunda bekler.
- APK: yazdır/PDF ve dosya kaydetme; yeni sürüm uyarısı (`version.json`, `ZihinSarayi.apk`).
- Yönetici: tüm verilerin yedeği ve eski günlük verilerin temizliği (Panel › Kullanıcılar).

> `database.rules.json` güncellendi; Firebase'e yeniden yapıştırıp Publish edin.

## 7.0 · Ege Güneşi tasarımı

- **Yeni görsel dil:** sıcak açık tema ve koyu tema (Ayarlar › Görünüm: Sistem / Açık / Koyu), yeni "Doğan Hece" logosu ve açılış ekranı, maskot Pamuk, tek çizgi ikon seti.
- **Gezinme:** telefonda 7 sekmeli alt menü ve "Ekip" düğmesi, geniş ekranda yan menü. Ders, sınav ve kart oturumlarında alt menü gizlenir.
- **Ekranlar:** Bugün, ders yolu haritası, ders adımları, sınav ve sınav sonucu, Otel İngilizcesi, çevrilen kelime kartları, Yarış (lig kürsüsü, rozet süzgeci), Bulmaca, panel, mesajlar, Hocaya Sor ve ayarlar yenilendi.
- **Hareket:** doğru/yanlış cevap, XP, yeni unvan, rozet, gün serisi ve ders bitişi için kısa animasyonlar; telefonda "hareketi azalt" açıksa kapalıdır.
- **İçerik (6.0.1–6.0.3):** yazma sorularında küçük yazım hatası toleransı, yeni sesli hikâye "Word for Word", yedi yeni kelime avı bulmacası.
- İş mantığı, kayıt yapısı ve Firebase veri yolları aynıdır; `database.rules.json` değişmedi.

> Android uygulamasının kabuğu (simge, çubuk renkleri, titreşim) bu sürümde değişmedi; yeni tasarım kurulu uygulamada da kendiliğinden görünür.

## 6.0 · Solis yenilemesi ve hata ayıklama

- **Yeni marka & tasarım:** Özel SOLIS SVG amblemi, tek çizgi kalınlığında vektör ikon seti, dairesel XP halkalı Bento ana ekran, gradyan alan dolgulu SVG grafikler ve 4 kademeli çalışma ısı haritası.
- **Kritik düzeltmeler:**
  - Yönetici Bulmaca sekmesindeki takıma özel kilit açma hatası (`pzToggleTeam`) giderildi.
  - Karne ve İlerleme Raporu artık A2, B1, B2 ve C1 sınavlarını/derslerini de kapsıyor; karne metin kontrastı düzeltildi.
  - Aktif düello rozeti, masaüstü geniş panel menüsü, `.kh`/`.chips` CSS çakışmaları, `bulmaca` canlı yenileme, sekme değişiminde hikâye sesi durdurma, APK geri tuşu ve şifre yenilemede takım/lig veri aktarımı düzeltildi.
  - Pasifleştirilen hesapların kendi `u/$uid` ve `st/$uid` dallarına erişimi `database.rules.json` içinde kapatıldı.

> 6.0 ile `database.rules.json` güncellendi; Firebase › Realtime Database › Rules sekmesine yapıştırıp **Publish** edin. (Mevcut Firebase veri yolları ve kullanıcı girişleri aynen korunmuştur.)
