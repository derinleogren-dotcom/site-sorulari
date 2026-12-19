# SB.7.1.3 soru dili düzeltmesi (2026-12-19)

Kural kaynağı: `_gorsel_onarim/DIL_DUZELTME_BRIEFI.md`. Cevap, şık sırası, görsel, çizim, zorluk, mantık, OYSS beklenen ve puan değişmedi. Her değişen soruda `dil_surum: 2`.

## Sayılar

- Değişen soru: 107 (6 test seti x 14 + OYSS 23)
- Test soru cümlesi kazanım içi birebir tekrar: önce 12/84 (%14.3), sonra 0/84 (%0.0)
- Önceki en sık soru cümleleri: "Boş kutuya aşağıdakilerden hangisi yazılmalıdır?" (6); "Bu ifadelerden hangileri doğrudur?" (4); "Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?" (2)
- OYSS kapanış cümlesi tekrarı ("Aşağıdaki soruları/soruyu cevaplayınız." vb.): önce 16/23, sonra 0/23
- Kazanım içinde aynı giriş cümlesi: sonra 0; aynı set içinde aynı soru cümlesi: 0

## Önce → sonra örnekleri

**T01 #7**

- Önce: Türk toplumunun millî meseleler karşısındaki tutumlarıyla ilgili şu ifadeler verilmiştir: / I. Zor zamanlarda yardımlaşma ve dayanışma gösterir. II. Bu tutumlar toplumsal birlikteliği güçlendirir. III. Bu tutumlar yalnızca savaş dönemlerinde görülür. / Bu ifadelerden hangileri doğrudur?
- Sonra: Tarih kulübü, Türk toplumunun millî meseleler karşısındaki tutumlarını araştırdıktan sonra şu yargılara varmıştır: / I. Zor zamanlarda yardımlaşma ve dayanışma gösterir. II. Bu tutumlar toplumsal birlikteliği güçlendirir. III. Bu tutumlar yalnızca savaş dönemlerinde görülür. / Kulübün vardığı yargılardan hangileri, Kurtuluş Savaşı'ndan 2023 depremlerine uzanan örneklerle desteklenebilir?

**T03 #14**

- Önce: Görseldeki akışta, orman yangınından sonra bir okulun yürüttüğü ağaçlandırma çalışmasının adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır. / Boş kutuya aşağıdakilerden hangisi yazılmalıdır?
- Sonra: Orman yangınından sonra bir okulun yürüttüğü ağaçlandırma çalışmasının adımları dört kutuluk bir akışla belgelenmiş, üçüncü kutu boş bırakılmıştır. / Fidan bağışları toplandıktan sonra fidanların sulanmasından önce gerçekleşmesi gereken adım aşağıdakilerden hangisidir?

**O1 #1**

- Önce: Zaman şeridinde Türk toplumunun birlik ve dayanışma gösterdiği beş olay simgeler ve yıllarla verilmiştir. Olayların adları yerine 1-5 arası numaralar yazılmıştır. / Aşağıdaki soruları cevaplayınız.
- Sonra: Okul koridorundaki zaman şeridinde Türk toplumunun birlik ve dayanışma gösterdiği beş olay simgeler ve yıllarla verilmiştir; olayların adları silinmiş, yerlerine 1-5 arası numaralar yazılmıştır. / Zaman şeridini yeniden düzenleyen tarih kulübü üyesi olduğunuzu düşünerek aşağıdaki maddeleri yanıtlayınız.

## Kuşkulu / gözle bakılması önerilen sorular

- T04 #12: Vatanseverlik tanım sorusu öğrenci günlüğü bağlamına çevrildi; çeldiricilerle karışmadığı gözle doğrulanmalı.
- T05 #3: Giriş tekrarı nedeniyle yeni bağlam (deprem kolileri planı) yazıldı.

Yöntem: her set için `/tmp/dil_<kazanım>_<set>.py` betiğinde kökler soruya özgü elle yazıldı; her kök cevap anahtarına bakmadan yeniden çözülerek tek doğru şıkkın korunduğu denetlendi. Olumsuz köklerde olumsuz sözcük `<u>` ile vurgulandı.
