# ITA822 — Soru dili düzeltmesi (2026-12-19)

Kapsam: `setler/T01–T11/sorular.json` (11 set). `ornek_v2`, görseller, cevaplar, seçenek sırası, `gorsel`, `cizim`, `mantik`, `zorluk`, `beklenen`, `puan` değiştirilmedi (yedekle alan alan karşılaştırıldı).

## Sayılar

- Kökü yeniden yazılan test sorusu: **135 / 135** (hepsinde `dil_surum: 2`)
- Girişi ve/veya alt soruları yeniden yazılan açık uçlu madde: **41** (`dil_surum: 2`)
- Seçenek metninde dil düzeltmesi: 0
- Kazanım içinde birebir tekrar eden soru cümlesi: önce **52 soru (%38.5)** → sonra **0 (%0)**
- Kazanım içinde tekrar eden giriş cümlesi (test + açık uçlu): sonra **0**
- Set içinde aynı soru cümlesi: 0

Ölçüm: son cümle (soru cümlesi) kazanım içinde birebir karşılaştırıldı; `_gorsel_onarim/soru_dili_tekrar.py` de bu kazanım için 0 tekrar veriyor.

## Önce → sonra örnekleri

### T03 #4

Önce:

>Basamaklarda Kafkas Cephesi'ndeki bazı gelişmeler tarih sırasıyla aşağıdan yukarıya doğru verilmiş, bir basamak boş bırakılmıştır.
>
><b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>

Sonra:

>Bir öğrenci, Kafkas Cephesi'ndeki gelişmeleri aşağıdan yukarıya doğru tarih sırasıyla basamaklara yazdı. 1916 ile 1918 arasındaki basamağı boş bıraktı.
>
><b>Hem tarih sırasına hem de son basamaktaki sonuca uygun olarak boş basamağa yazılması gereken gelişme aşağıdakilerden hangisidir?</b>

### T05 #10

Önce:

>Ekim 1918'de Osmanlı yönetimi şu durumla karşı karşıyadır: Bulgaristan savaştan çekilmiş, Almanya ile kara bağlantısı kesilmiştir. Suriye ve Irak'ta ordu geri çekilmekte, Almanya da ateşkes arayışına girmiştir. Ekonomi tükenmiş, ordu yıpranmıştır.
>
><b>Bu koşullarda Osmanlı yönetiminin alabileceği en gerçekçi karar aşağıdakilerden hangisidir?</b>

Sonra:

>Bir tarih öğretmeni, sınıfı Ekim 1918'deki Osmanlı yönetiminin yerine koyan bir canlandırma etkinliği yapıyor ve durumu şöyle özetliyor: “Bulgaristan savaştan çekilmiş, Almanya ile kara bağlantısı kesilmiştir. Suriye ve Irak'ta ordu geri çekilmekte, Almanya da ateşkes arayışına girmiştir. Ekonomi tükenmiş, ordu yıpranmıştır.”
>
><b>Öğretmenin anlattığı koşullar altında yönetimin alabileceği en gerçekçi karar hangisidir?</b>

### T08 #7

Önce:

>Kavram haritasında Birinci Dünya Savaşı'nın Osmanlı Devleti'ne etkileri verilmiş, bir kutu boş bırakılmıştır.
>
><b>Boş kutuya aşağıdakilerden hangisi yazılabilir?</b>

Sonra:

>“Savaşın Osmanlı'ya etkileri” başlıklı bir kavram haritasının dallarından biri boş bırakılmıştır. Haritadaki diğer dallarda nüfus kaybı, toprak kaybı, ekonominin çökmesi, salgınlar ve kadınların çalışma hayatına katılımı yer almaktadır.
>
><b>Diğer dallarla uyumlu olarak boş dala yazılabilecek etki aşağıdakilerden hangisidir?</b>

## Kuşkulu / gözden geçirilmesi önerilen sorular

- T04 #8 — tablodaki (X) işaretlerinin hangi sütunda olduğu SVG metninden okunamadı; cevap anahtarı değiştirilmedi, görsel üzerinden bir kez bakılmalı.
- T06 #5 — III. yargı grafikte doğrudan yer almıyor, çıkarım gerektiriyor; cevap korunmuştur.
- T10 #8 — görseldeki karakter adı (Mert) görsel metni olduğu için kökte korunmuştur.

## Yöntem

Her set için ayrı, elle yazılmış bir betikle (`/tmp/dil_ITA822_Txx.py`) her sorunun kökü içeriğine özgü bağlamla yeniden yazıldı; otomatik eş anlamlı/şablon döndürme kullanılmadı. Her soru cevap anahtarına bakmadan yeniden çözüldü; D/Y ağaçları ve grafik soruları SVG metni/koordinatlarından doğrulandı. Olumsuz köklerde `<b>`/`<u>` vurgusu korundu.
