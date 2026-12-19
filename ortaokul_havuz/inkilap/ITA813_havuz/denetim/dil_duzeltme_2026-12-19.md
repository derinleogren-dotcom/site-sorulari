# İTA.8.1.3 · Soru dili düzeltmesi (19.12.2026)

Dayanak: `_gorsel_onarim/DIL_DUZELTME_BRIEFI.md`. Yalnız `kok` alanları (ve yazılılarda bazı `parts[].kok` maddeleri) yeniden yazıldı. `secenekler`, `cevap`, `gorsel`, `cizim`, `mantik`, `zorluk`, `puan`, `beklenen` alanları değişmedi; bu, betikle özgün dosyalarla karşılaştırılarak doğrulandı. Değişen her soruya `dil_surum: 2` eklendi.

## Kapsam ve sayılar
| Set | Soru | Değişen |
|---|---|---|
| ITA813/T01–T08 (LGS testleri) | 112 | 112 |
| 8_ITA813_Yazili, _B, _C (açık uçlu) | 41 | 41 (ayrıca 22 alt madde kökü) |
| **Toplam** | **153** | **153** |

## Tekrar ölçümü (kazanım içi, birebir aynı soru cümlesi)
| | Önce | Sonra |
|---|---|---|
| Çoktan seçmeli (112 soru, `soru_dili_tekrar.py` yöntemi) | 36 soru, %32,1 | 0 soru, %0 |
| Yazılı kapanış cümlesi (41 soru) | 40 soru (“X'e ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.”) | 0 |
| “Yukarıdaki …” ile başlayan giriş | 8 D/Y yönergesi dahil çok sayıda | 0 |

En sık tekrarlar ve sonrası: “Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?” (8 kez → her D/Y ağacında bağlama özgü farklı yönerge), “Hangi öğrencilerin yorumu doğrudur?” (6 → 0), “yargılarından hangilerine ulaşılabilir?” (5 → 0), ““?” yerine aşağıdakilerden hangisi yazılmalıdır/yazılabilir?” (7 → 0).

## Önce → sonra örnekleri
1. **T01 / 10 (D/Y ağacı)**
   - Önce: “Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır. **Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?**”
   - Sonra: “Tarih kulübündeki Efe, öğretmeninin hazırladığı doğru-yanlış etkinliğini Y1'den başlayarak çözüyor; her ifadeyi doğru (D) ya da yanlış (Y) olarak işaretleyip okları izliyor. **Efe üç ifadeyi de doğru değerlendirirse etkinliği hangi çıkışta bitirir?**”
2. **T02 / 8 (grafik)**
   - Önce: “Yukarıdaki grafikte Osmanlı Devleti'nde 1907 ve 1908 yıllarında yayımlanan gazete ve dergi sayıları temsilî olarak gösterilmiştir. **Grafikteki değişime yol açan gelişme aşağıdakilerden hangisidir?**”
   - Sonra: “Osmanlı basın tarihini araştıran Kerem, 1907 ve 1908 yıllarında yayımlanan gazete ve dergi sayılarını temsilî bir grafikte karşılaştırmıştır. Grafikte bir yıldan ötekine dikkat çekici bir sıçrama görülmektedir. **Kerem'in grafiğindeki bu sıçramanın en olası nedeni aşağıdakilerden hangisidir?**”
3. **T01 / 11 (bağlam, ezberden çıkarıma)**
   - Önce: “… **Mustafa Kemal'in Şam'a atanmasının temel nedeni aşağıdakilerden hangisidir?**”
   - Sonra: “Bir tarihçi, Mustafa Kemal'in Harp Akademisi sonrasındaki yıllarını şöyle anlatıyor: ‘…’ **Tarihçinin aktardığı olayların sırasına bakıldığında, Mustafa Kemal'in Şam'a atanmasının asıl nedeni hakkında hangi çıkarım yapılabilir?**”

## Kör çözüm
Her yeni kök, şıklar ve görsel etiketleri (I–IV, Y1–Y3, numaralı notlar) ile birlikte yeniden okunup çözüldü; 153 sorunun hepsinde tek doğru cevap kayıtlı `cevap` ile aynı. Kökte yalnız görselde bulunan adlar/etiketler anıldı.

## Kuşkulu / not düşülen sorular
- **ITA813/T02/13** ve **ITA813/T03/12**: `ilke`/`veri` alanında doğru şık “D” diye anılıyor, ama `cevap` C ve A. Şık içerikleri incelendiğinde kayıtlı `cevap` doğru; sorun yalnız açıklama metninde (değiştirilmedi, düzeltilmesi önerilir).
- **ITA813/T08/11**: `ilke`/`veri` “A olgu” diyor, `cevap` C. Kayıtlı `cevap` doğru; açıklama hatalı (değiştirilmedi).
- Bu kazanımın `*_paket.md` ve `*_kor*.json` dosyaları eski kökleri taşıyor; kapsam dışında olduğu için yeniden üretilmedi.
