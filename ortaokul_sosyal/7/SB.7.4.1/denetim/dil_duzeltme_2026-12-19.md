# SB.7.4.1 soru dili düzeltmesi (2026-12-19)

Kural kaynağı: `_gorsel_onarim/DIL_DUZELTME_BRIEFI.md`. Cevap, şık sırası, görsel, çizim, zorluk, mantık, OYSS beklenen ve puan değişmedi. Her değişen soruda `dil_surum: 2`.

## Sayılar

- Değişen soru: 107 (6 test seti x 14 + OYSS 23)
- Test soru cümlesi kazanım içi birebir tekrar: önce 2/84 (%2.4), sonra 0/84 (%0.0)
- Önceki en sık soru cümleleri: "Boş bırakılan yere aşağıdakilerden hangisi yazılmalıdır?" (2)
- OYSS kapanış cümlesi tekrarı ("Aşağıdaki soruları/soruyu cevaplayınız." vb.): önce 23/23, sonra 0/23
- Kazanım içinde aynı giriş cümlesi: sonra 0; aynı set içinde aynı soru cümlesi: 0

## Önce → sonra örnekleri

**T01 #7**

- Önce: Görselde Ece'nin hukuk devletiyle ilgili düşüncesi verilmiştir. Ece'nin düşüncesi yanlıştır. / Ece'nin düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?
- Sonra: Ece'nin sosyal bilgiler dersinde hukuk devletiyle ilgili söylediği söz konuşma balonunda verilmiştir. Öğretmeni bu sözün hukuk devleti anlayışıyla çeliştiğini belirtmiştir. / Ece'nin yanılgısını gideren açıklama aşağıdakilerden hangisidir?

**T03 #14**

- Önce: Anayasa'nın 10. maddesine göre herkes dil, ırk, renk, cinsiyet, siyasi düşünce, felsefi inanç, din ve mezhep ayrımı gözetilmeksizin kanun önünde eşittir. / Aşağıdakilerden hangisi bu maddenin doğrudan bir gereği değildir?
- Sonra: Anayasa'nın 10. maddesine göre herkes dil, ırk, renk, cinsiyet, siyasi düşünce, felsefi inanç, din ve mezhep ayrımı gözetilmeksizin kanun önünde eşittir. / Aşağıdakilerden hangisi kanun önünde eşitlik ilkesinin doğrudan bir gereği <u>değildir</u>?

**O1 #1**

- Önce: Kartlarda günlük hayattan dört durum verilmiştir. / Aşağıdaki soruları cevaplayınız.
- Sonra: Bir vatandaşlık panosunda günlük hayattan dört durum A, B, C ve D harfli kartlarla anlatılmıştır. / Kartlardaki durumları devletin nitelikleriyle ilişkilendirip bir durumun yokluğunda doğacak sorunu tartışınız.

## Kuşkulu / gözle bakılması önerilen sorular

- T01 #8 (Laiklik) ve T05 #8 (Sosyal devlet): Tanım soruları vatandaş anlatımı / örnek durum bağlamına çevrildi.
- T02 #12 <u>bağdaşmaz</u>, T03 #11 ve #14 <u>değildir</u>, T04 #13 <u>aykırıdır</u>, T05 #13 <u>değildir</u>, T06 #5 <u>uymaz</u> (önce "görülmez"), T06 #13 <u>yer almaz</u> (önce "sayılmamıştır"): olumsuz kökler vurgulandı, anlam aynı.

Yöntem: her set için `/tmp/dil_<kazanım>_<set>.py` betiğinde kökler soruya özgü elle yazıldı; her kök cevap anahtarına bakmadan yeniden çözülerek tek doğru şıkkın korunduğu denetlendi. Olumsuz köklerde olumsuz sözcük `<u>` ile vurgulandı.
