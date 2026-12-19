# ITA826 — Soru dili düzeltmesi (2026-12-19)

Kaynak: `_gorsel_onarim/DIL_DUZELTME_BRIEFI.md`

## Özet

- Değişen test sorusu: **135/135** (11 set). Her sorunun giriş ve soru cümlesi elle, kendi durumuna göre yeniden yazıldı.
- Değişen açık uçlu madde: **41**. Kök ve a)/b) parça kökleri yeniden yazıldı; `beklenen` ve `puan` değişmedi.
- Değişen her maddeye `dil_surum: 2` eklendi.
- `secenekler`, `cevap`, `gorsel`, `cizim`, `mantik` ve `zorluk` alanlarının değişmediği betikle doğrulandı. Bütün JSON dosyaları geçerli.
- “Yukarıdaki …” ile başlayan giriş kalmadı. Olumsuz köklerde `<u>` korundu.

## Kazanım içi soru cümlesi tekrarı

| | Tekrar eden | Oran |
|---|---|---|
| Önce | 77/135 | %57 |
| Sonra | 0/135 | %0 |

Aynı kazanım içinde birebir tekrar eden giriş cümlesi ya da açık uçlu parça kökü de kalmadı.

## Önce → sonra örnekleri

### 1. T01 no 5

**Önce:**

> Tabloda 1920 yılının ilk aylarındaki bazı gelişmeler verilmiştir.
>
> <b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>

**Sonra:**

> Nazlı, 1920 yılının ilk aylarındaki gelişmeleri tarih ve sonuçlarıyla birlikte bir tabloda sıralamıştır.
>
> <b>Nazlı'nın tablosundaki neden-sonuç ilişkileri izlendiğinde aşağıdaki yorumlardan hangisine ulaşılır?</b>

### 2. T05 no 6

**Önce:**

> Şemada 1920 yılına ait bazı belge ve kararlar ile bunların içeriği verilmiştir.
>
> <b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>

**Sonra:**

> Bir arşiv etkinliğinde 1920 yılına ait üç belge ve kararın adı sol sütunda, içerikleri ise sağ sütunda karışık olarak verilmiştir.
>
> <b>Belgeleri içerikleriyle doğru eşleştiren bir öğrencinin cevabı aşağıdakilerden hangisidir?</b>

### 3. T09 no 9

**Önce:**

> Haritada güneydeki bazı yerler numaralarla gösterilmiştir (1 Hatay, 2 Halep, 3 Antep, 4 Musul).
>
> I. 1 numaralı yer Misakımillî sınırları içinde sayılmıştır.
> II. 2 numaralı yer Mondros imzalandığında Türk ordusunun elinde değildi.
> III. 4 numaralı yer Mondros'tan sonra İngilizler tarafından işgal edilmiştir.
> IV. 3 numaralı yerin geleceği Misakımillî'de halk oylamasına bırakılmıştır.
>
> <b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>

**Sonra:**

> Hatay (1), Halep (2), Antep (3) ve Musul (4) bir haritada numaralarla işaretlenmiştir. Haritayla ilgili hazırlanan bir değerlendirme etkinliğinde şu yargılar yer almıştır:
>
> I. 1 numaralı yer Misakımillî sınırları içinde sayılmıştır.
> II. 2 numaralı yer Mondros imzalandığında Türk ordusunun elinde değildi.
> III. 4 numaralı yer Mondros'tan sonra İngilizler tarafından işgal edilmiştir.
> IV. 3 numaralı yerin geleceği Misakımillî'de halk oylamasına bırakılmıştır.
>
> <b>Etkinlikteki yargılar doğru (D) ya da yanlış (Y) olarak işaretlendiğinde hangi sıralama elde edilir?</b>

## Kuşkulu / gözden geçirilmesi önerilen sorular

- `setler/T06/sorular.json` no 5: soru cümlesine “(<u>Tabloda bulunmayan</u> özelliği seçiniz.)” yönergesi eklendi. Cevap doğru, ama cümle biraz ağır; sadeleştirilebilir.
- `setler/T01/sorular.json` no 3: halk oylaması yapılan yerler ve Hatay ile ilgili bilgi. İçerik özgün haliyle kaldı, tarih bilgisi bir kez daha doğrulanmalı.
