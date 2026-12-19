# SB.5.1.1 — Soru dili düzeltme raporu (2026-12-19)

Kapsam: `test_setleri/*/sorular.json`, `OYSS/*/sorular.json` ve `test/sorular.json` (eski, _eski_v1, pilot, ornek_v2 hariç). Kurallar: `_gorsel_onarim/DIL_DUZELTME_BRIEFI.md` (Ek 13:25 dahil), referans: MAT.7.1.1 örnek dili.

## Sayılar

| Ölçüt | Önce | Sonra |
|---|---|---|
| Toplam soru | 128 | 128 |
| Kökü değişen soru (`dil_surum: 2`) | — | 94 |
| Soru cümlesi birebir tekrarı (çoktan seçmeli, 101 soru) | 15 (%15) | 0 (%0) |
| Giriş cümlesi birebir tekrarı | 2 | 2 |
| "Görsel…/Yukarıdaki…" ile açılan kök | 29 | 0 |
| "Buna göre" sayısı | 11 | 0 |

Değişmeyenler: cevap, şık sırası ve şık metinleri, `gorsel`, `cizim`, `tablo`, `mantik`, `zorluk`, `beklenen`, `puan`. Her değişen kök kör çözümle kontrol edildi; görseldeki ad ve numaralar SVG `<text>` öğeleriyle karşılaştırıldı. Görsel dosyalarına dokunulmadı.

## Örnekler (önce → sonra)

**test #8** (cevap B)

- Önce: Görselde Ali'nin bir hafta içinde farklı ortamlarda yaptıkları gösterilmiştir. Ali evde kardeşinin ödevine yardım etmekte, okulda nöbetçi olduğu gün tahtayı silmekte, hafta sonu ise mahallesindeki futbol takımında kaleye geçmektedir. / **Buna göre** / I. Bir kişi aynı anda birden fazla grupta yer alabilir. / II. Bir kişinin farklı gruplardaki rolleri birbirinden farklı olabilir. / III. Kişi dâhil olduğu her grupta aynı sorumlulukları üstlenir. / yargılarından hangilerine ulaşılabilir?
- Sonra: Ali'nin bir haftası üç karede anlatılıyor. Ali evde kardeşinin ödevine yardım ediyor, nöbetçi olduğu gün okulda tahtayı siliyor, hafta sonu da mahalledeki futbol takımında kaleye geçiyor. / I. Bir kişi aynı anda birden fazla grupta yer alabilir. / II. Bir kişinin farklı gruplardaki rolleri birbirinden farklı olabilir. / III. Kişi dâhil olduğu her grupta aynı sorumlulukları üstlenir. / Ali'nin haftasına bakan biri bu yargılardan hangilerine ulaşabilir?

**5_SB.5.1.1_T06 #3** (cevap A)

- Önce: Görseldeki numaralı kartlarda dört grup ve bu gruplardaki bazı roller verilmiştir. Aşağıda ise bu grupların amaçları harflerle sıralanmıştır. / a) Afet ve ihtiyaç durumlarında insanlara yardım etmek / b) Maçlarda takım olarak başarı elde etmek / c) Üyelerinin bakımını, sevgisini ve güvenliğini sağlamak / d) Şarkılarla etkinliklerde müzik sunmak / Gruplar ile amaçları aşağıdakilerin hangisinde doğru eşleştirilmiştir?
- Sonra: Sosyal bilgiler dersinde dört grup kartı hazırlanıyor. Her kartta grubun adı ve gruptaki bazı roller yazıyor. Öğretmen de grupların amaçlarını harflerle sıralıyor. / a) Afet ve ihtiyaç durumlarında insanlara yardım etmek / b) Maçlarda takım olarak başarı elde etmek / c) Üyelerinin bakımını, sevgisini ve güvenliğini sağlamak / d) Şarkılarla etkinliklerde müzik sunmak / Kartlardaki gruplar ile amaçların doğru eşleştirmesi hangisidir?

**5_SB.5.1.1_T08 #7** (cevap B)

- Önce: Görselde Toprak'ın hafta içi ve hafta sonu en çok zaman geçirdiği gruplar ve bu gruplardaki rolleri karşılaştırılmıştır. / Görsele göre aşağıdaki yorumlardan hangisi doğrudur?
- Sonra: Toprak, hafta içi ve hafta sonu en çok zaman geçirdiği grupları ve bu gruplardaki rollerini iki sütunda karşılaştırıyor. / Toprak'ın karşılaştırmasına göre hangi yorum doğrudur?

## Kuşkulu / dikkat edilecek sorular

- `test/sorular.json` #11 ve #12 aynı okuma parçasını paylaşıyor; giriş metni bilerek aynı bırakıldı (ortak metinli soru çifti).
- Hiçbir soruda cevap, şık sırası ya da görsel değişmedi; kuşkulu soru yok.
