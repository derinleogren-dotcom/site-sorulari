# ITA821 — Soru dili düzeltmesi (2026-12-19)

Kapsam: `setler/T01–T11/sorular.json` (11 set). `ornek_v2`, görseller, cevaplar, seçenek sırası, `gorsel`, `cizim`, `mantik`, `zorluk`, `beklenen`, `puan` değiştirilmedi (yedekle alan alan karşılaştırıldı).

## Sayılar

- Kökü yeniden yazılan test sorusu: **135 / 135** (hepsinde `dil_surum: 2`)
- Girişi ve/veya alt soruları yeniden yazılan açık uçlu madde: **41** (`dil_surum: 2`)
- Seçenek metninde dil düzeltmesi: 0
- Kazanım içinde birebir tekrar eden soru cümlesi: önce **24 soru (%17.8)** → sonra **0 (%0)**
- Kazanım içinde tekrar eden giriş cümlesi (test + açık uçlu): sonra **0**
- Set içinde aynı soru cümlesi: 0

Ölçüm: son cümle (soru cümlesi) kazanım içinde birebir karşılaştırıldı; `_gorsel_onarim/soru_dili_tekrar.py` de bu kazanım için 0 tekrar veriyor.

## Önce → sonra örnekleri

### T02 #5

Önce:

>Ece, Birinci Dünya Savaşı öncesinde kurulan bloklardan biri için yukarıdaki kavram haritasını hazırlamıştır. Haritadaki dallardan biri yanlıştır.
>
><b>Ece'nin yanlış yazdığı dal aşağıdakilerden hangisidir?</b>

Sonra:

>Ece, Birinci Dünya Savaşı öncesinde kurulan bloklardan birini tanıtmak için bir kavram haritası çizdi. Öğretmeni, haritadaki dallardan birine bu blokta yer almayan bir devletin yazıldığını fark etti.
>
><b>Ece'nin bu bloğa yanlışlıkla eklediği devlet aşağıdakilerden hangisidir?</b>

### T06 #9

Önce:

>Almanya Başbakanı Bismarck, 1871'den sonra Fransa'nın intikam almak için müttefik bulmasını engellemeye çalıştı ve Rusya ile iyi ilişkiler kurdu. Bismarck 1890'da görevden ayrıldıktan sonra Almanya, Rusya ile antlaşmasını yenilemedi. Rusya kısa süre sonra Fransa ile ittifak yaptı.
>
><b>Bismarck döneminde ve sonrasında Fransa'nın uluslararası durumu aşağıdakilerin hangisinde doğru verilmiştir?</b>

Sonra:

>Bir tarih kitabında Bismarck dönemi Alman dış politikası şöyle anlatılmaktadır:
>
>“Almanya Başbakanı Bismarck, 1871'den sonra Fransa'nın intikam almak için müttefik bulmasını engellemeye çalıştı ve Rusya ile iyi ilişkiler kurdu. Bismarck 1890'da görevden ayrıldıktan sonra Almanya, Rusya ile antlaşmasını yenilemedi. Rusya kısa süre sonra Fransa ile ittifak yaptı.”
>
><b>Kitaptaki bilgilere göre Fransa'nın uluslararası konumu Bismarck döneminde ve sonrasında nasıl değişmiştir?</b>

### T09 #11

Önce:

>“Sanayi İnkılabı Birinci Dünya Savaşı'nı nasıl etkiledi?” sorusuna iki öğrenci şu cevapları vermiştir:
>
>• Emre: “Sanayi İnkılabı, ham madde ve pazar ihtiyacını artırarak sömürge rekabetine yol açtı.”
>• Defne: “Sanayi İnkılabı, seri silah üretimini kolaylaştırarak silahlanma yarışını hızlandırdı.”
>
><b>Öğrencilerin cevapları için aşağıdakilerden hangisi söylenebilir?</b>

Sonra:

>Öğretmen sınıfa “Sanayi İnkılabı Birinci Dünya Savaşı'nı nasıl etkiledi?” diye sordu. İki öğrenci şu cevapları verdi:
>
>• Emre: “Sanayi İnkılabı, ham madde ve pazar ihtiyacını artırarak sömürge rekabetine yol açtı.”
>• Defne: “Sanayi İnkılabı, seri silah üretimini kolaylaştırarak silahlanma yarışını hızlandırdı.”
>
><b>Öğretmenin iki cevabı birlikte değerlendirerek yapacağı geri bildirim aşağıdakilerden hangisi olmalıdır?</b>

## Kuşkulu / gözden geçirilmesi önerilen sorular

- T01 Y2 — açık uçlu haritanın numaralandırması T01 #1'deki haritadan farklıdır (ayrı Y2.svg); kök ve beklenen cevap Y2.svg ile tutarlı bırakıldı.

## Yöntem

Her set için ayrı, elle yazılmış bir betikle (`/tmp/dil_ITA821_Txx.py`) her sorunun kökü içeriğine özgü bağlamla yeniden yazıldı; otomatik eş anlamlı/şablon döndürme kullanılmadı. Her soru cevap anahtarına bakmadan yeniden çözüldü; D/Y ağaçları ve grafik soruları SVG metni/koordinatlarından doğrulandı. Olumsuz köklerde `<b>`/`<u>` vurgusu korundu.
