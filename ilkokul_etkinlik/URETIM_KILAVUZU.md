# İlkokul etkinlik üretimi · hat kılavuzu (Mert onayı 12.12.2026 00:07)

Mert 3 örneği onayladı (`ornek/`): "Bu şekilde ilerleyebiliriz." Her hat bu örneklerin kalitesini ve düzenini aynen izler.

## Kapsam
1. dönem (1-18. hafta), **kazanım başına 1 etkinlik, 1-2 sayfa** (öğrenci PDF + öğretmen PDF). Kazanım listesi: `ilkokul_havuz/kazanimlar/ilkokul_kazanimlar_2026-27.json` (hafta ≤ 18). İngilizce 2-3: ünite (ENG.x.y) başına 3-4 etkinlik, beceri gruplarıyla (dinleme, konuşma, okuma-yazma, oyun).

## Hatlar
| Hat | Dersler | ~Etkinlik |
|---|---|---|
| 1 | Matematik 1-4 | 72 |
| 2 | Türkçe 1-2 | 44 |
| 3 | Türkçe 3-4 | 92 |
| 4 | Hayat Bilgisi 1-3 + Sosyal 4 + İHVD 4 | 67 |
| 5 | Fen 3-4 + Din Kültürü 4 | 39 |
| 6 | İngilizce 2-4 | ~45 |

## Yapım
1. JSON yaz: `ilkokul_etkinlik/<ders_kod>/<sinif>/<KOD>_E1.json` (alanlar: `_kod/etkinlik.py` başı ve `ornek/*.json`). ders_kod: matematik, turkce, hayat, fen, sosyal, ingilizce, din, ihvd.
2. Bas: `python3 /mnt/project-files/ilkokul_etkinlik/_kod/etkinlik.py <json>` → aynı klasöre `_ogrenci.pdf`, `_ogretmen.pdf`.
3. Göz kontrolü: `pdftoppm -r 50 -png` ile iki sayfaya bak; taşma, boş kalan büyük alan, okunmayan küçük görsel olmasın.
4. İlerlemeyi `ilkokul_etkinlik/ILERLEME.md`'ye satır olarak ekle (dosyayı yazmadan hemen önce yeniden oku).

## İçerik kuralları
- Etkinlik-motoru: etkinlikte çoktan seçmeli soru yok; görevler eylem fiiliyle başlar; öğretmen sayfası (amaç, materyal, uygulama, destek/zenginleştirme, gözlem) zorunlu; cevap anahtarı görevlerin `cevap` alanından otomatik.
- İlkokul-motoru: 1-2. sınıfta kısa cümle, soyut terim yok; 1. sınıfta yönergeyi öğretmen okur (öğretmen sayfasında belirt). Kazanım metni plandan birebir.
- Her etkinlikte 6-10 görev, en az 4 farklı görev tipi; çoğunluğu görselli; en az 1 hareketli/oyun ya da grup/aile görevi; son sayfada 3 maddelik "Kendimi değerlendiriyorum".
- Programın dışına çıkma (ör. F.4.1.2.1'de gece-gündüz sonucu sorulmaz, o F.4.1.2.2'nin işi).
- Belirsiz cevaplı görsel kullanma (ör. atlıkarınca dönme/dolanma için çıkarıldı).
- Görseller: önce `gorseller/<ders>/<sınıf>/<kazanım>/*_Vxx.png` (soru havuzu için çizilenler). Kart dizisi gerekiyorsa `gorseller` + `kirp` ile böl. Eksik görsel `gorseller/_ilkokul/ilk.py` ile yalnız PNG olarak çizilir; proje alanı 10 GB'a yakın, PDF'leri büyütme, kopya görsel yazma.
- Din Kültürü: insan figürü yok.
