# SB.7.3.3 soru dili düzeltmesi (2026-12-19)

Kural kaynağı: `_gorsel_onarim/DIL_DUZELTME_BRIEFI.md`. Cevap, şık sırası, görsel, çizim, zorluk, mantık, OYSS beklenen ve puan değişmedi. Her değişen soruda `dil_surum: 2`.

## Sayılar

- Değişen soru: 107 (6 test seti x 14 + OYSS 23)
- Test soru cümlesi kazanım içi birebir tekrar: önce 14/84 (%16.7), sonra 0/84 (%0.0)
- Önceki en sık soru cümleleri: "Bu bilgilerden hangileri doğrudur?" (6); "Boş kutuya aşağıdakilerden hangisi yazılmalıdır?" (6); "Tablodaki bilgileri anlamını değiştirmeden en doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?" (2)
- OYSS kapanış cümlesi tekrarı ("Aşağıdaki soruları/soruyu cevaplayınız." vb.): önce 18/23, sonra 0/23
- Kazanım içinde aynı giriş cümlesi: sonra 0; aynı set içinde aynı soru cümlesi: 0

## Önce → sonra örnekleri

**T01 #7**

- Önce: Osmanlı kültür ve medeniyetiyle ilgili şu bilgiler verilmiştir: / I. Mimar Sinan'ın yaptığı Süleymaniye Külliyesi İstanbul'dadır. II. Karagöz ve Hacivat bir gölge oyunudur. III. İznik ve Kütahya çinicilikle tanınan şehirlerdir. / Bu bilgilerden hangileri doğrudur?
- Sonra: "Osmanlı kültürü" konulu bir bilgi yarışmasında bir yarışmacının cevapları şunlardır: / I. Mimar Sinan'ın yaptığı Süleymaniye Külliyesi İstanbul'dadır. II. Karagöz ve Hacivat bir gölge oyunudur. III. İznik ve Kütahya çinicilikle tanınan şehirlerdir. / Yarışmacının hangi cevapları puan almalıdır?

**T03 #14**

- Önce: Görseldeki akışta, bir öğrencinin Osmanlı kültürüyle ilgili afiş hazırlama adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır. / Boş kutuya aşağıdakilerden hangisi yazılmalıdır?
- Sonra: Bir öğrenci, Osmanlı kültürüyle ilgili afişini hazırlarken izlediği yolu dört kutuda göstermiş, üçüncü kutuyu boş bırakmıştır. / Görseller seçildikten sonra afiş panoya asılmadan önce öğrencinin yapması gereken iş hangisidir?

**O1 #1**

- Önce: Görselde bir Osmanlı külliyesinin yukarıdan görünüşü temsilî olarak çizilmiştir. Numaralı yapılar şunlardır: 1 cami, 2 medrese, 3 imaret, 4 darüşşifa, 5 hamam, 6 çarşı. / Aşağıdaki soruları cevaplayınız.
- Sonra: Bir şehir rehberindeki kuşbakışı çizimde bir Osmanlı külliyesinin yapıları numaralandırılmıştır: 1 cami, 2 medrese, 3 imaret, 4 darüşşifa, 5 hamam, 6 çarşı. / Yapıların yerleşimini ve işlevlerini inceleyerek külliyenin şehir hayatındaki rolünü açıklayınız.

## Kuşkulu / gözle bakılması önerilen sorular

- T01 #12 (Lonca, Bursa bakırcıları), T02 #12 (Meddah, seyyah anlatımı), T03 #12 (Şadırvan), T04 #12 (Hattat, müze kartı), T05 #12 (Nakkaş), T06 #12 (Kültürel miras): Tanım soruları kurgusal bağlama çevrildi; çeldiricilerle karışmadığı gözle doğrulanmalı.
- T05 #1: Ebru ile çini tabaktaki ortak motif (lale/çiçek) SVG metninden doğrulanamadı; orijinal cevaba dayanıldı.
- T01–T06 #8: Olumsuz köke <u>değildir</u> vurgusu eklendi.

Yöntem: her set için `/tmp/dil_<kazanım>_<set>.py` betiğinde kökler soruya özgü elle yazıldı; her kök cevap anahtarına bakmadan yeniden çözülerek tek doğru şıkkın korunduğu denetlendi. Olumsuz köklerde olumsuz sözcük `<u>` ile vurgulandı.
