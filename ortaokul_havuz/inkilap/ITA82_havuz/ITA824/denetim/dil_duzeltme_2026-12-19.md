# ITA824 — Soru dili düzeltmesi (2026-12-19)

Kapsam: `setler/T01–T11/sorular.json` (11 set). `ornek_v2`, görseller, cevaplar, seçenek sırası, `gorsel`, `cizim`, `mantik`, `zorluk`, `beklenen`, `puan` değiştirilmedi (yedekle alan alan karşılaştırıldı).

## Sayılar

- Kökü yeniden yazılan test sorusu: **135 / 135** (hepsinde `dil_surum: 2`)
- Girişi ve/veya alt soruları yeniden yazılan açık uçlu madde: **41** (`dil_surum: 2`)
- Seçenek metninde dil düzeltmesi: 0
- Kazanım içinde birebir tekrar eden soru cümlesi: önce **60 soru (%44.4)** → sonra **0 (%0)**
- Kazanım içinde tekrar eden giriş cümlesi (test + açık uçlu): sonra **0**
- Set içinde aynı soru cümlesi: 0

Ölçüm: son cümle (soru cümlesi) kazanım içinde birebir karşılaştırıldı; `_gorsel_onarim/soru_dili_tekrar.py` de bu kazanım için 0 tekrar veriyor.

## Önce → sonra örnekleri

### T03 #10

Önce:

>Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.
>
><b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>

Sonra:

>Kuvâ-yı Millîye'yi tekrar eden Ege, üç basamaklı bir doğru-yanlış ağacında Y1 kutusundan başlayıp her yargıyı değerlendirerek aşağı inmektedir.
>
><b>Ege üç yargıyı da doğru değerlendirirse hangi numaralı çıkışa varır?</b>

### T06 #1

Önce:

>Görselde 1921'de TBMM ordusuna ait bir birlik canlandırılmıştır.
>
><b>Görseldeki ordunun Kuvâ-yı Millîye birliklerinden temel farkı aşağıdakilerden hangisidir?</b>

Sonra:

>Bir askerî müzede “TBMM ordusu, 1921” başlıklı bir canlandırma resmi sergilenmektedir. Resimde aynı üniformayı giymiş askerler, bayrağın yanında düzgün bir sıra hâlinde yürümektedir.
>
><b>Resimdeki orduyu Kuvâ-yı Millîye birliklerinden ayıran en belirgin özellik hangisidir?</b>

### T11 #7

Önce:

>Venn şemasında Hasan Tahsin ile Sütçü İmam'a ait bazı bilgiler verilmiş, ortak alan boş bırakılmıştır.
>
><b>Ortak alana aşağıdakilerden hangisi yazılabilir?</b>

Sonra:

>Bir öğrenci Hasan Tahsin ile Sütçü İmam'ı iki kümeli bir şemada karşılaştırmıştır. Hasan Tahsin kümesine “İzmir” ve “Gazeteci”, Sütçü İmam kümesine “Maraş” ve “Fransızlar” yazmış; kesişim alanını boş bırakmıştır.
>
><b>İki kahramanı ortak bir noktada buluşturan ve kesişim alanına yazılması gereken bilgi hangisidir?</b>

## Kuşkulu / gözden geçirilmesi önerilen sorular

- T06 #5 — tablodaki (X) işaretlerinin konumu SVG metninden doğrulanamadı; cevap (4. satır) korunmuştur.
- T09 #10 — D seçeneği “(temsilî)” zayıf bir çeldiricidir; seçenek metni brief gereği değiştirilmedi, ayrıca düzeltilmesi önerilir.
- T11 #6 — doğru cevap (1, 3, 5) Tayyar Rahmiye'nin Güney'de (Maraş) savaşmış sayılmasına dayanır.
- T02 #4, T05 #4, T08 #4 ve ilgili açık uçlular — görsel çizgi grafik; kökte "çizgi grafik" olarak yazıldı (değerler SVG koordinatlarından yeniden hesaplandı, cevaplar tutarlı).

## Yöntem

Her set için ayrı, elle yazılmış bir betikle (`/tmp/dil_ITA824_Txx.py`) her sorunun kökü içeriğine özgü bağlamla yeniden yazıldı; otomatik eş anlamlı/şablon döndürme kullanılmadı. Her soru cevap anahtarına bakmadan yeniden çözüldü; D/Y ağaçları ve grafik soruları SVG metni/koordinatlarından doğrulandı. Olumsuz köklerde `<b>`/`<u>` vurgusu korundu.
