# Beygir Mühendisi

Eğitim amaçlı çoklu ajan demosu. Tek sayfalık statik site: `index.html`, `sahne.svg`, `logo.jpg` ve `fonts/` (Barlow, SIL OFL). Derleme adımı ve sunucu kodu yoktur. **18+ · bahis tavsiyesi değildir.**

## Yerelde çalıştırma
    python3 -m http.server 8000
Ardından http://localhost:8000

## Vercel'e yükleme
    npx vercel        # önizleme
    npx vercel --prod # yayına alma
Sorulursa framework olarak **Other** seçin; build komutu ve output klasörü boş kalsın.
`.vercelignore` dosyası `veri/` klasörünü ve eski tek dosyalık sürümü dışarıda bırakır.

## API anahtarı
Sunucuda anahtar yoktur ve koda anahtar yazılmaz. Her ziyaretçi "Anahtar bağla" penceresinden kendi Google AI Studio anahtarını girer; anahtar yalnızca kendi tarayıcısında kalır ve doğrudan Google'a gider.

## Veri
Program ve sonuçlar tarayıcıdan doğrudan `medya-cdn.tjk.org` üzerindeki CSV dosyalarından alınır; tarama arşivi tarayıcının IndexedDB'sinde saklanır. Veriler TJK'ya aittir. Siteyi herkese açmadan önce TJK'nın kullanım koşullarını kontrol edin.
