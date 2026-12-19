# İTA.8.1.4 · Soru dili düzeltmesi (19.12.2026)

Dayanak: `_gorsel_onarim/DIL_DUZELTME_BRIEFI.md`. Yalnız `kok` alanları (ve yazılılarda bazı `parts[].kok` maddeleri) yeniden yazıldı. `secenekler`, `cevap`, `gorsel`, `cizim`, `mantik`, `zorluk`, `puan`, `beklenen` alanları değişmedi; bu, betikle özgün dosyalarla karşılaştırılarak doğrulandı. Değişen her soruya `dil_surum: 2` eklendi.

## Kapsam ve sayılar
| Set | Soru | Değişen |
|---|---|---|
| ITA814/T01–T13 (LGS testleri) | 182 | 182 |
| 8_ITA814_Yazili, _B, _C (açık uçlu) | 41 | 41 (ayrıca 17 alt madde kökü) |
| **Toplam** | **223** | **223** |

## Tekrar ölçümü (kazanım içi, birebir aynı soru cümlesi)
| | Önce | Sonra |
|---|---|---|
| Çoktan seçmeli (182 soru, `soru_dili_tekrar.py` yöntemi) | 89 soru, %48,9 | 0 soru, %0 |
| Yazılı kapanış cümlesi (41 soru) | 35 soru | 0 |
| “Yukarıdaki …” ile başlayan giriş | 13 D/Y yönergesi dahil çok sayıda | 0 |

En sık tekrarlar ve sonrası: “Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?” (13 → 0), ““?” yerine aşağıdakilerden hangisi yazılabilir/yazılmalıdır?” (20 → 0), “Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?” (7 → 0), “Hangi öğrencilerin yorumu/paylaştığı bilgi doğrudur?” (12 → 0), “Aşağıdakilerden hangisi Mustafa Kemal'in bu tutumuna/davranışına en çok benzemektedir?” (11 → 0), “Notları sırasıyla doğru (D) ya da yanlış (Y)…” (6 → 0).

## Önce → sonra örnekleri
1. **T02 / 1 (görsel, bilgi → yorum)**
   - Önce: “Yukarıdaki görselde 25 Nisan 1915'te … durdurdu. **Bu davranış Mustafa Kemal'in hangi kişilik özelliğini en açık biçimde gösterir?**”
   - Sonra: “Bir müzedeki tabloda 25 Nisan 1915'te … canlandırılmıştır. Tablonun yanındaki açıklama şöyledir: ‘… üst komutanlıktan emir beklemeden …’ **Açıklamadaki ‘emir beklemeden’ ifadesi, Mustafa Kemal'in komutanlığına dair hangi özelliği vurgulamaktadır?**”
2. **T08 / 11 (anakronizm)**
   - Önce: “**Ali'nin hikâyesindeki hangi numaralı cümle dönemin koşullarına uygun <u>değildir</u>?**”
   - Sonra: “**Ali'nin hikâyesinde zaman hatası (anakronizm) içeren, 1915 koşullarıyla <u>bağdaşmayan</u> cümle hangisidir?**”
3. **T06 / 7 (karşılaştırma)**
   - Önce: “… **Arıburnu'nda düşmanın durdurulabilmesinde etkili olan durum aşağıdakilerden hangisidir?**”
   - Sonra: “… **İki komutanın tahminleri karşılaştırıldığında, Arıburnu'nda düşmanın durdurulmasını mümkün kılan etken hangisidir?**”

## Kör çözüm
Her yeni kök, şıklar ve görsel etiketleriyle (I–V, Y1–Y3, numaralı notlar, harita numaraları) birlikte yeniden çözüldü; 223 sorunun hepsinde tek doğru cevap kayıtlı `cevap` ile aynı. Kökte yalnız görselde bulunan adlar anıldı (ör. T07/13'te kök, görselde yazılı olan “Tobruk” ve “Arıburnu” adlarını anıyor).

## Kuşkulu / not düşülen sorular
- **ITA814/T12/13**: A (“üst düzey görev üstlendiği birlikler”) ile C (“komutan olarak yönettiği birlikler”) arasındaki fark ince: Hareket Ordusu'nda kurmay başkanı olduğunun bilinmesi gerekiyor. Cevap A doğru, ama 8. sınıf için ayırt edicilik zor olabilir.
- **ITA814/T09/4** ve **ITA814/T10/4**: Öncüller özgün sürümde soru cümlesinden sonra geliyordu; standart öncüllü biçime (öncüller → soru cümlesi) çevrildi. Mantık ve cevap aynı, yalnız düzen değişti.
- Bu kazanımın `*_paket.md` ve `*_kor*.json` dosyaları eski kökleri taşıyor; kapsam dışında olduğu için yeniden üretilmedi.
