# SB.7.3.2 soru dili düzeltmesi (2026-12-19)

Kural kaynağı: `_gorsel_onarim/DIL_DUZELTME_BRIEFI.md`. Cevap, şık sırası, görsel, çizim, zorluk, mantık, OYSS beklenen ve puan değişmedi. Her değişen soruda `dil_surum: 2`.

## Sayılar

- Değişen soru: 107 (6 test seti x 14 + OYSS 23)
- Test soru cümlesi kazanım içi birebir tekrar: önce 14/84 (%16.7), sonra 0/84 (%0.0)
- Önceki en sık soru cümleleri: "Bu bilgilerden hangileri doğrudur?" (6); "Boş kutuya aşağıdakilerden hangisi yazılmalıdır?" (6); "Tablodaki bilgileri anlamını değiştirmeden en doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?" (2)
- OYSS kapanış cümlesi tekrarı ("Aşağıdaki soruları/soruyu cevaplayınız." vb.): önce 19/23, sonra 0/23
- Kazanım içinde aynı giriş cümlesi: sonra 0; aynı set içinde aynı soru cümlesi: 0

## Önce → sonra örnekleri

**T01 #7**

- Önce: Osmanlı Devleti'nde yapılan yeniliklerle ilgili şu bilgiler verilmiştir: / I. III. Selim, Avrupa ordularıyla baş edebilmek için Nizam-ı Cedit adlı yeni bir ordu kurmuştur. II. Tanzimat Fermanı ile herkesin can ve mal güvenliğinin devlet güvencesinde olduğu ilan edilmiştir. III. Kanun-ı Esasi, Osmanlı Devleti'nin ilk anayasasıdır. / Bu bilgilerden hangileri doğrudur?
- Sonra: Osmanlı modernleşmesini anlatan bir belgeselde şu bilgiler aktarılmıştır: / I. III. Selim, Avrupa ordularıyla baş edebilmek için Nizam-ı Cedit adlı yeni bir ordu kurmuştur. II. Tanzimat Fermanı ile herkesin can ve mal güvenliğinin devlet güvencesinde olduğu ilan edilmiştir. III. Kanun-ı Esasi, Osmanlı Devleti'nin ilk anayasasıdır. / Belgeselde aktarılan bilgilerden hangileri tarihsel gerçeklerle uyumludur?

**T03 #14**

- Önce: Görseldeki akışta, Coğrafi Keşiflerin Osmanlı Devleti'ni nasıl etkilediği adım adım gösterilmiştir. Üçüncü kutu boş bırakılmıştır. / Boş kutuya aşağıdakilerden hangisi yazılmalıdır?
- Sonra: Coğrafi Keşiflerin Osmanlı Devleti'ne etkisini neden-sonuç zinciriyle anlatan bir şemada üçüncü halka boş bırakılmıştır. / Malların Osmanlı topraklarına uğramadan taşınması ile devletin yeni gelir kaynakları araması arasındaki halka hangisidir?

**O1 #1**

- Önce: Haritada Hindistan'dan Avrupa'ya uzanan iki ticaret yolu gösterilmiştir. Kırmızı yol Osmanlı topraklarından geçen eski ticaret yolu, mavi yol ise Coğrafi Keşiflerle bulunan deniz yoludur. 1 numaralı nokta Hindistan'ı, 2 numaralı nokta Avrupa'yı göstermektedir. / Aşağıdaki soruları cevaplayınız.
- Sonra: Coğrafi Keşifleri anlatan bir duvar haritasında Hindistan'dan Avrupa'ya uzanan iki ticaret yolu karşılaştırılmıştır. Kırmızı yol Osmanlı topraklarından geçen eski ticaret yolu, mavi yol ise Coğrafi Keşiflerle bulunan deniz yoludur. 1 numaralı nokta Hindistan'ı, 2 numaralı nokta Avrupa'yı göstermektedir. / İki yolu karşılaştırarak yeni deniz yolunun Osmanlı'ya yansımalarını açıklayınız.

## Kuşkulu / gözle bakılması önerilen sorular

- T03 #12: Aydınlanma sorusunda "bir Fransız düşünürün" sözü sadeleştirilmiş/kurgusal bir alıntı olarak verildi; doğrudan alıntı gibi okunmaması için gözden geçirilmeli.
- T02 #12 (Daimî elçilik), T04 #12 (Nüfus sayımı 1831), T05 #12 (Sömürgecilik), T06 #12 (Reform, Luther 1517): Tanım soruları tarihsel bağlama çevrildi; tarihler kontrol edilmeli.
- T06 #1: Kart içerikleri SVG'de metin olarak görünmüyor; 1 ve 3 numaralı kartların ulaşım yeniliği olduğu orijinal cevaptan çıkarıldı.
- T01 #8, T02 #8, T03 #8, T04 #8, T05 #8, T06 #8: Olumsuz köke <u>değildir</u> vurgusu eklendi.

Yöntem: her set için `/tmp/dil_<kazanım>_<set>.py` betiğinde kökler soruya özgü elle yazıldı; her kök cevap anahtarına bakmadan yeniden çözülerek tek doğru şıkkın korunduğu denetlendi. Olumsuz köklerde olumsuz sözcük `<u>` ile vurgulandı.
