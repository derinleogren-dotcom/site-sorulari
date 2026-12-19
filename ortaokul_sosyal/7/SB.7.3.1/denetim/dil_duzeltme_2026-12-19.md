# SB.7.3.1 soru dili düzeltmesi (2026-12-19)

Kural kaynağı: `_gorsel_onarim/DIL_DUZELTME_BRIEFI.md`. Cevap, şık sırası, görsel, çizim, zorluk, mantık, OYSS beklenen ve puan değişmedi. Her değişen soruda `dil_surum: 2`.

## Sayılar

- Değişen soru: 107 (6 test seti x 14 + OYSS 23)
- Test soru cümlesi kazanım içi birebir tekrar: önce 14/84 (%16.7), sonra 0/84 (%0.0)
- Önceki en sık soru cümleleri: "Bu bilgilerden hangileri doğrudur?" (6); "Boş kutuya aşağıdakilerden hangisi yazılmalıdır?" (6); "Tablodaki bilgileri anlamını değiştirmeden en doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?" (2)
- OYSS kapanış cümlesi tekrarı ("Aşağıdaki soruları/soruyu cevaplayınız." vb.): önce 17/23, sonra 0/23
- Kazanım içinde aynı giriş cümlesi: sonra 0; aynı set içinde aynı soru cümlesi: 0

## Önce → sonra örnekleri

**T01 #7**

- Önce: Osmanlı Devleti'nin uyguladığı politikalarla ilgili şu bilgiler verilmiştir: / I. İskân politikasıyla Anadolu'dan Rumeli'ye Türkmen aileleri yerleştirilmiştir. II. İstimalet politikasıyla fethedilen yerlerdeki halkın inanç ve geleneklerine saygı gösterilmiştir. III. Tımar sistemi sayesinde devlet, hazineden maaş ödemeden çok sayıda atlı asker yetiştirmiştir. / Bu bilgilerden hangileri doğrudur?
- Sonra: Tarih kulübünün sergisinde Osmanlı Devleti'nin uyguladığı politikalarla ilgili şu açıklamalar yer almaktadır: / I. İskân politikasıyla Anadolu'dan Rumeli'ye Türkmen aileleri yerleştirilmiştir. II. İstimalet politikasıyla fethedilen yerlerdeki halkın inanç ve geleneklerine saygı gösterilmiştir. III. Tımar sistemi sayesinde devlet, hazineden maaş ödemeden çok sayıda atlı asker yetiştirmiştir. / Sergiyi denetleyen tarih öğretmeni hangi açıklamaları doğru bulur?

**T03 #14**

- Önce: Görseldeki akışta, bir öğrencinin topladığı bilgilerin doğruluğunu değerlendirme adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır. / Boş kutuya aşağıdakilerden hangisi yazılmalıdır?
- Sonra: Bir öğrenci, topladığı bilgilerin doğruluğunu nasıl değerlendirdiğini dört kutuluk bir akışla göstermiş, üçüncü kutuyu boş bırakmıştır. / Bilginin kaynağını belirledikten sonra bilgiyi araştırmada kullanmadan önce yapılması gereken iş aşağıdakilerden hangisidir?

**O1 #1**

- Önce: Haritada Osmanlı Devleti'nin topraklarının genişleme aşamaları renklerle temsilî olarak gösterilmiştir. / Aşağıdaki soruları cevaplayınız.
- Sonra: Sınıfın tarih köşesine asılan haritada Osmanlı Devleti'nin topraklarının genişleme aşamaları üç farklı renkle temsilî olarak gösterilmiştir. / Haritadaki renkleri dönem dönem okuyarak Osmanlı'nın büyüme sürecini yorumlayınız.

## Kuşkulu / gözle bakılması önerilen sorular

- T04 #12 (Tersane), T05 #12 (Cihan devleti), T06 #12 (Ferman): Tanım soruları kurgusal belge/günlük/seyahatname bağlamına çevrildi; bağlamın yalnız doğru kavrama işaret ettiği gözle doğrulanmalı.
- T06 #1: Soru "Akdeniz'in en batısına kadar uzandığını kanıtlayan yer" olarak yeniden kuruldu (Cezayir); harita konumlarıyla kontrol edilmeli.
- T04 #8, T05 #8, T06 #8: Olumsuz köke <u>değildir</u> vurgusu eklendi.

Yöntem: her set için `/tmp/dil_<kazanım>_<set>.py` betiğinde kökler soruya özgü elle yazıldı; her kök cevap anahtarına bakmadan yeniden çözülerek tek doğru şıkkın korunduğu denetlendi. Olumsuz köklerde olumsuz sözcük `<u>` ile vurgulandı.
