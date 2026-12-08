# Ege Güneşi dönüşüm araçları

Bu klasör yalnızca `ege-gunesi` dalında durur; canlı siteye çıkmaz.

- `phase1.py … phase3.py`: her aşamanın `index.html` üzerinde yaptığı değişiklik (bir önceki aşamanın çıktısını alır).
  Yollar bu dosyalar yazılırken kullanılan çalışma alanına göredir; yeniden çalıştırmadan önce baştaki `ZS` ve `B` yollarını düzelt.
- `tokens.css`: kanonik değişkenler. `layerN.css`: her aşamanın stil katmanı. `theme.js`, `splash.js`: sayfanın başına gömülen küçük betikler.
- Sonraki aşamalar doğrudan bu daldaki `index.html` üzerinde çalışır; önizleme için `main` dalında `yeni/index.html` bu dosyayla değiştirilir.
- Tasarım referansları: `design-ref/` (Gemini'nin ürettiği beş HTML).
