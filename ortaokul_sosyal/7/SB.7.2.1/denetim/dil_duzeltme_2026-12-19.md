# SB.7.2.1 soru dili düzeltmesi (2026-12-19)

Kural kaynağı: `_gorsel_onarim/DIL_DUZELTME_BRIEFI.md`. Cevap, şık sırası, görsel, çizim, zorluk, mantık, OYSS beklenen ve puan değişmedi. Her değişen soruda `dil_surum: 2`.

## Sayılar

- Değişen soru: 107 (6 test seti x 14 + OYSS 23)
- Test soru cümlesi kazanım içi birebir tekrar: önce 9/84 (%10.7), sonra 0/84 (%0.0)
- Önceki en sık soru cümleleri: "Boş kutuya aşağıdakilerden hangisi yazılmalıdır?" (6); "Bu ifadelerden hangileri doğrudur?" (3)
- OYSS kapanış cümlesi tekrarı ("Aşağıdaki soruları/soruyu cevaplayınız." vb.): önce 12/23, sonra 0/23
- Kazanım içinde aynı giriş cümlesi: sonra 0; aynı set içinde aynı soru cümlesi: 0

## Önce → sonra örnekleri

**T01 #7**

- Önce: Küreselleşmeyle ilgili şu ifadeler verilmiştir: / I. Ulaşım ve iletişim teknolojilerindeki gelişmeler küreselleşmeyi hızlandırmıştır. II. Küreselleşmenin yalnızca olumlu etkileri vardır. III. Küreselleşme ekonomi, kültür ve çevre gibi birçok alanı etkiler. / Bu ifadelerden hangileri doğrudur?
- Sonra: Bir sınıf münazarasında küreselleşmeyle ilgili şu görüşler dile getirilmiştir: / I. Ulaşım ve iletişim teknolojilerindeki gelişmeler küreselleşmeyi hızlandırmıştır. II. Küreselleşmenin yalnızca olumlu etkileri vardır. III. Küreselleşme ekonomi, kültür ve çevre gibi birçok alanı etkiler. / Münazarayı yöneten öğretmen hangi görüşleri bilimsel olarak savunulabilir bulur?

**T03 #14**

- Önce: Görseldeki akışta, bir yemeğin dünyaya yayılma süreci gösterilmiştir. Üçüncü kutu boş bırakılmıştır. / Boş kutuya aşağıdakilerden hangisi yazılmalıdır?
- Sonra: Bir yemek belgeselinde, bir yemeğin dünyaya yayılma süreci dört kutuluk bir akışla anlatılmış, üçüncü kutu boş bırakılmıştır. / Yemek göçle başka ülkelere taşındıktan sonra birçok ülkede yaygınlaşmasını sağlayan aşama aşağıdakilerden hangisidir?

**O1 #1**

- Önce: Haritada İstanbul'dan dünyanın farklı şehirlerine uzanan ulaşım bağlantıları gösterilmiştir. Çizgiler yalnızca bağlantıyı gösterir, gerçek güzergâhı yansıtmaz. / Aşağıdaki soruları cevaplayınız.
- Sonra: Bir havalimanının yolcu salonundaki ekranda, İstanbul'dan dünyanın farklı şehirlerine uzanan ulaşım bağlantılarını gösteren harita yer almaktadır. Çizgiler yalnızca bağlantıyı gösterir, gerçek güzergâhı yansıtmaz. / Ekrandaki haritayı inceleyen bir yolcu gibi düşünerek aşağıdaki maddeleri yanıtlayınız.

## Kuşkulu / gözle bakılması önerilen sorular

- T03 #12: Kökte "merkezi İsviçre'de bulunan şirket" örneği eklendi; cevapla uyumlu ama içerik eklemesi olduğu için gözden geçirilmeli.
- T01 #8, T02 #8, T03 #8: Olumsuz köke <u> vurgusu eklendi/korundu.

Yöntem: her set için `/tmp/dil_<kazanım>_<set>.py` betiğinde kökler soruya özgü elle yazıldı; her kök cevap anahtarına bakmadan yeniden çözülerek tek doğru şıkkın korunduğu denetlendi. Olumsuz köklerde olumsuz sözcük `<u>` ile vurgulandı.
