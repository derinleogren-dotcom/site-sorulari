---
name: kitap-motoru
description: IB, Kimya Olimpiyatı, TUS ve üniversite derslerinin baskıya hazır PDF'lerini onaylı Ferrum tasarımıyla basar. Üç ürün çıkarır. Konu anlatımlı soru kitabında kapak, içindekiler, ünite açılışı, konu notu, çözümlü örnek ya da klinik vaka, sorular, iki sütun çözüm ve cevap anahtarı bulunur. Örnek bölüm aynı kitabın tek ünitesidir. Sınav çalışma kağıdı vize, final, TUS denemesi ya da IB mock için hazırlanır. Her ürün A4 ve tablet boyunda basılır; soru, çözüm ve konu arasında tıklanır bağlantılar vardır. Kullanıcı "konu anlatımlı kitap", "soru kitabı", "kitap bas", "PDF'ini çıkar", "örnek bölüm", "tablet sürümü", "Genel Kimya 1 kitabı", "TUS biyokimya kitabı", "olimpiyat denge konusu", "IB S1.4", "final çalışma kağıdı", "vize kağıdı", "TUS denemesini bas", "mock'u bas", "kapak", "çözüm bağlantısı" dediğinde ya da bu hatlarda öğrenciye verilecek bir PDF istendiğinde bu skill'i kullan. Soru ya da ders notu yazmak gerekiyorsa önce hat-motoru; MEB lise testleri için test-motoru ve deneme-motoru kullanılır.
---

# Kitap Motoru

Hatlardaki onaylı içerikten öğrenciye verilecek PDF'yi tek komutla basar. İçerik yazmaz: eksik not ya da hatalı soru görürsen basmayı durdur ve Hat Motoru'yla düzelt.

## Dosyalar

| Dosya | Ne zaman |
|---|---|
| `references/Kitap_Motoru_Katalogu.md` | Her istekte. Ürünler §1, kodlar §2, tasarım kuralları KM1–KM12 §3, iş akışı §4, bilinen açıklar §5 |
| `references/Hat_Kalite_Standardi.md` | Baskı kalitesi (HK1, HK6) ve görsel oranı |
| `references/Gorsel_Standardi.md` | Çizim kesik ya da okunaksız çıkarsa |
| `references/Denetim_Katalogu.md` | Yeni sınavı basmadan önce kör çözüm ve mühür |

Komutlar FeWrite klasöründe çalışır: `python3 standart/araclar/konu_kitabi.py …`. Skill'deki `scripts/` kopyası başka yerden çalıştırılırsa `FEWRITE=<FeWrite klasörü>` ortam değişkeni verilir. PDF'yi headless Chrome bastığından komutu sandbox dışında çalıştır.

## Hangi ürün?

| Kullanıcı der ki | Ürün | Komut |
|---|---|---|
| "Genel Kimya 1 kitabını bas", "Organik 1'in tamamı" | Tam kitap | `konu_kitabi.py GK1` |
| "Örnek olarak Gazlar ünitesi", "TUS biyokimyadan bir konu" | Örnek bölüm | `konu_kitabi.py GK1 --blok Gazlar` · `konu_kitabi.py TUS-BIY --blok TUS_Karbonhidrat` |
| "Olimpiyattan bir konu", "IB'den bir konu" | Örnek bölüm | `konu_kitabi.py OLI --blok Denge` · `konu_kitabi.py IB --blok S1.4_Mol` |
| "Final sınavı", "vize kağıdı", "TUS denemesi", "mock" | Sınav çalışma kağıdı | `konu_kitabi.py x --sinav GK1_fen_final` · `TUS_FAR_tip_deneme` · `Mock_DP1_SL_Paper1` |

- **"Final" ya da "vize" demek sınavı ister, tam kitabı değil** (kullanıcının düzeltmesi, 11.12.2026). Fakülte söylenmediyse `fen` bas ve öteki fakülteleri (tip, muh, tek) öner.
- Kod ya da sınav adı belirsizse `python3 standart/araclar/konu_kitabi.py liste` çalıştır; betik dosya yazmaz.
- Çalışma kağıdı her zaman kapakla (KM11) ve formül kağıdıyla (KM12) başlar. Formül dosyası `universite/formul/<DERS>.json`; yoksa önce yazılır (Claude yazar, bilimsel denetimden geçer), yoksa kağıt formülsüz basılır ve bu söylenir.
- Seçenekler: `--boy a4|tablet|ikisi` (varsayılan ikisi), `--ad <dosya adı>`.

## İş akışı

1. **Bas.** Çıktı `output/konu-kitabi/<ad>-a4.pdf` ve `-tablet.pdf` olur.
2. **Sayfalara bak** (KM kuralları). PDF'den resim üretmek için:
   ```bash
   swift standart/araclar/pdf_resim.swift output/konu-kitabi/<ad>-a4.pdf $TMPDIR/sayfa 1,3,12,20
   ```
   Bakılacak sayfalar katalog §4'te listelenir: kapak, açılış, konu, örnek, görselli soru, çözüm, anahtar. Uzun kitapta her üniteden bir sayfa seçilir. Aranacaklar: taşma, kesik çizim, boş sayfa, liste yerine çıkan cümle, kırmızı bant üstünde görünmeyen kırmızı çizgi.
3. **Düzelt.** Tasarım hatası `konu_kitabi.py` içinde düzeltilir (CSS ya da kapak çizimi). İçerik hatası blok dosyasında düzeltilir. Ardından yeniden basılır.
4. **Gönder.** PDF'yi kullanıcıya ver. Raporda sayfa sayısı, hangi sayfalara bakıldığı ve açık kalan sorunlar yazılır. Bakılmayan sayfa bakılmış gibi anlatılmaz.

## Sınırlar

- Yeni tasarım ya da kural önce kullanıcıya gösterilir, onaydan sonra katalogdaki KM kurallarına eklenir.
- IB kitabındaki Türkçe açıklama notları çevrilmeden öğrenciye verilmez (katalog §5).
- Ders notu olmayan IB konusu kitaba girmez; önce Hat Motoru'yla not yazılır.
- Lise (MEB) testleri, denemeleri ve etkinlikleri bu motorla basılmaz; onlar için test-motoru, deneme-motoru ve `cozum_pdf.py` kullanılır.
- Commit, GitHub'a gönderme ve silme yalnız kullanıcının açık onayıyla yapılır.
