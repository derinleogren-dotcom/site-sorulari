# SB.7.1.1 soru dili düzeltmesi (2026-12-19)

Kural kaynağı: `_gorsel_onarim/DIL_DUZELTME_BRIEFI.md`. Cevap, şık sırası, görsel, çizim, zorluk, mantık, OYSS beklenen ve puan değişmedi. Her değişen soruda `dil_surum: 2`.

## Sayılar

- Değişen soru: 107 (6 test seti x 14 + OYSS 23)
- Test soru cümlesi kazanım içi birebir tekrar: önce 14/84 (%16.7), sonra 0/84 (%0.0)
- Önceki en sık soru cümleleri: "Boş kutuya aşağıdakilerden hangisi yazılmalıdır?" (6); "Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?" (4); "Bu olaydan çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?" (2)
- OYSS kapanış cümlesi tekrarı ("Aşağıdaki soruları/soruyu cevaplayınız." vb.): önce 15/23, sonra 0/23
- Kazanım içinde aynı giriş cümlesi: sonra 0; aynı set içinde aynı soru cümlesi: 0

## Önce → sonra örnekleri

**T01 #7**

- Önce: Etkili dinlemeyle ilgili şu davranışlar verilmiştir: / I. Konuşan kişiyle göz teması kurmak II. Konuşanın sözünü kesip kendi fikrini söylemek III. Anlamadığı yeri soru sorarak netleştirmek / Bu davranışlardan hangileri etkili dinlemeye örnektir?
- Sonra: Okul meclisi "Dinlemek de bir beceridir" haftasında koridorlara şu davranış kartlarını asmıştır: / I. Konuşan kişiyle göz teması kurmak II. Konuşanın sözünü kesip kendi fikrini söylemek III. Anlamadığı yeri soru sorarak netleştirmek / Bu kartlardan hangileri haftanın sloganıyla uyumlu bir dinleyici davranışını anlatır?

**T03 #14**

- Önce: Görseldeki akışta bir proje grubunun çalışma adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır. / Boş kutuya aşağıdakilerden hangisi yazılmalıdır?
- Sonra: Proje ödevine başlayan bir grup, çalışma planını dört adımlık bir akışla göstermiştir. Akışın üçüncü adımı soru işaretiyle bırakılmıştır. / Herkesin görüşü alındıktan sonra ve çalışmalar birleştirilmeden önce grubun atması gereken adım aşağıdakilerden hangisidir?

**O1 #1**

- Önce: Görselin 1. panelinde Zeynep ile Ali yüz yüze konuşmaktadır. 2. panelde Zeynep konuşmaya devam etmektedir. / Aşağıdaki soruları cevaplayınız.
- Sonra: Okulun iletişim haftası sergisinde iki karelik bir fotoğraf hikâyesi yer alıyor. 1. karede Zeynep ile Ali yüz yüze konuşuyor; 2. karede Zeynep anlatmaya devam ediyor. / Sergiyi gezen bir ziyaretçi gibi iki kareyi karşılaştırarak aşağıdaki maddeleri yanıtlayınız.

## Kuşkulu / gözle bakılması önerilen sorular

- T01 #12 ve T02 #12: Tanım soruları bağlamlı örnek durumla yeniden kuruldu; cevap aynı, ama örnek durumun tek kavrama işaret ettiği gözle doğrulanmalı.
- T01 #8: Olumsuz köke <u>uymamaktadır</u> vurgusu eklendi.

Yöntem: her set için `/tmp/dil_<kazanım>_<set>.py` betiğinde kökler soruya özgü elle yazıldı; her kök cevap anahtarına bakmadan yeniden çözülerek tek doğru şıkkın korunduğu denetlendi. Olumsuz köklerde olumsuz sözcük `<u>` ile vurgulandı.
