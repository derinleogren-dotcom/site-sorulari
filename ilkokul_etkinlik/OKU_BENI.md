# İlkokul 1-4 etkinlik sayfaları

Durum (11.12.2026): 3 örnek hazır, Mert'in onayı bekleniyor. Onay gelmeden toplu üretim yok.

- Motor: `_kod/etkinlik.py <etkinlik.json>` → `<ad>_ogrenci.pdf` + `<ad>_ogretmen.pdf` (öğretmen PDF'i: kırmızı cevaplı öğrenci sayfaları + öğretmen sayfası; cevap anahtarı görevlerden otomatik).
- Düzen: A ailesi, ilkokul sarısı; ilk sayfada bant (sınıf/ders, etkinlik no, başlık, Ad/Tarih), kazanım şeridi; numaralı görev kutuları (tam/yarım genişlik, yönerge simgesi); son sayfada "Kendimi değerlendiriyorum"; altta yalnız sayfa no. Punto 1.sınıf 15.5, 2: 14, 3: 13, 4: 12. Sayfaya sığmazsa resimler otomatik küçülür.
- Görev tipleri: gorsel, gorseller (kırpılmış kart dizisi), kutular, tablo, eslestir, dy, isaretle, cizim, yazi, siniflandir, ogeler, metin, adimlar.
- Görseller: `gorseller/<ders>/<sınıf>/<kazanım>/*_Vxx.png` (soru havuzu için çizilenler yeniden kullanılır; PDF için /tmp'de küçültülür, proje alanına kopya yazılmaz).
- Kurallar: etkinlik-motoru (etkinlikte çoktan seçmeli soru yok, öğretmen sürümü zorunlu), ilkokul-motoru (1-2. sınıfta soyut terim yok, kısa cümle, 1. sınıfta yönergeyi öğretmen okur).
- Örnekler: `ornek/` (MAT.1.1.5, HB.2.2.3, F.4.1.2.1).
- Kapsam: 1. dönem (1-18. hafta), kazanım başına 1 etkinlik (1-2 sayfa). JSON'a göre 476 kod; İngilizce 2-3'teki 69'ar küçük kod tema/beceri grubunda birleştirilecek.
