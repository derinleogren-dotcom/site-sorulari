# SB.7.2.2 soru dili düzeltmesi (2026-12-19)

Kural kaynağı: `_gorsel_onarim/DIL_DUZELTME_BRIEFI.md`. Cevap, şık sırası, görsel, çizim, zorluk, mantık, OYSS beklenen ve puan değişmedi. Her değişen soruda `dil_surum: 2`.

## Sayılar

- Değişen soru: 107 (6 test seti x 14 + OYSS 23)
- Test soru cümlesi kazanım içi birebir tekrar: önce 16/84 (%19.0), sonra 2/84 (%2.4)
- Önceki en sık soru cümleleri: "Boş kutuya aşağıdakilerden hangisi yazılmalıdır?" (6); "Bu bilgilerden hangileri doğrudur?" (4); "Bu bilgiyi anlamını değiştirmeden en doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?" (2)
- OYSS kapanış cümlesi tekrarı ("Aşağıdaki soruları/soruyu cevaplayınız." vb.): önce 15/23, sonra 0/23
- Kazanım içinde aynı giriş cümlesi: sonra 0; aynı set içinde aynı soru cümlesi: 0

## Önce → sonra örnekleri

**T01 #7**

- Önce: Türkiye'nin bölgesel ve küresel sorunlarla ilgili şu bilgiler verilmiştir: / I. Türkiye, Birleşmiş Milletlerin kurucu üyelerindendir. II. Türkiye, yalnızca kendi sınırları içindeki sorunlarla ilgilenir. III. Türkiye, afetlerden etkilenen ülkelere insani yardım ulaştırır. / Bu bilgilerden hangileri doğrudur?
- Sonra: Bir öğrenci, "Türkiye ve dünya" sunumunda şu bilgilere yer vermiştir: / I. Türkiye, Birleşmiş Milletlerin kurucu üyelerindendir. II. Türkiye, yalnızca kendi sınırları içindeki sorunlarla ilgilenir. III. Türkiye, afetlerden etkilenen ülkelere insani yardım ulaştırır. / Sunumu değerlendiren öğretmen hangi bilgileri doğru kabul eder?

**T03 #14**

- Önce: Görseldeki akışta, Türkiye'nin arabuluculuk yaptığı bir sürecin adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır. / Boş kutuya aşağıdakilerden hangisi yazılmalıdır?
- Sonra: Bir diplomasi uzmanı, Türkiye'nin arabuluculuk yaptığı bir süreci dört kutuluk bir akışla anlatmış, üçüncü kutuyu boş bırakmıştır. / Türkiye arabulucu olmayı önerdikten sonra anlaşma imzalanmadan önce gerçekleşmesi gereken adım aşağıdakilerden hangisidir?

**O1 #1**

- Önce: Haritada Türkiye'den yardım ulaştırılan bazı ülkeler numaralarla gösterilmiştir. Bu ülkelere kıtlık, sel, deprem ve iç karışıklık gibi sorunlar yaşandığında gıda, ilaç ve barınma yardımı gönderilmiştir. / Aşağıdaki soruları cevaplayınız.
- Sonra: Türk Kızılayın yıllık raporundaki haritada, Türkiye'den yardım ulaştırılan bazı ülkeler numaralarla gösterilmiştir. Raporda bu ülkelere kıtlık, sel, deprem ve iç karışıklık gibi sorunlar yaşandığında gıda, ilaç ve barınma yardımı gönderildiği belirtilmektedir. / Raporu inceleyen bir gazeteci gibi haritayı yorumlayarak aşağıdaki maddeleri yanıtlayınız.

## Kuşkulu / gözle bakılması önerilen sorular

- T02 #2 ve T04 #3: Grafik sorularında sütun değerleri SVG'de metin olarak görünmüyor; yeni kökün görselle uyumu gözle kontrol edilmeli.
- Kazanım içinde 1 soru cümlesi 2 kez geçiyor (kural: en çok 2, uygun).

Yöntem: her set için `/tmp/dil_<kazanım>_<set>.py` betiğinde kökler soruya özgü elle yazıldı; her kök cevap anahtarına bakmadan yeniden çözülerek tek doğru şıkkın korunduğu denetlendi. Olumsuz köklerde olumsuz sözcük `<u>` ile vurgulandı.
