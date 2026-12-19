# ITA823 — Soru dili düzeltmesi (2026-12-19)

Kapsam: `setler/T01–T11/sorular.json` (11 set). `ornek_v2`, görseller, cevaplar, seçenek sırası, `gorsel`, `cizim`, `mantik`, `zorluk`, `beklenen`, `puan` değiştirilmedi (yedekle alan alan karşılaştırıldı).

## Sayılar

- Kökü yeniden yazılan test sorusu: **135 / 135** (hepsinde `dil_surum: 2`)
- Girişi ve/veya alt soruları yeniden yazılan açık uçlu madde: **41** (`dil_surum: 2`)
- Seçenek metninde dil düzeltmesi: 0
- Kazanım içinde birebir tekrar eden soru cümlesi: önce **44 soru (%32.6)** → sonra **0 (%0)**
- Kazanım içinde tekrar eden giriş cümlesi (test + açık uçlu): sonra **0**
- Set içinde aynı soru cümlesi: 0

Ölçüm: son cümle (soru cümlesi) kazanım içinde birebir karşılaştırıldı; `_gorsel_onarim/soru_dili_tekrar.py` de bu kazanım için 0 tekrar veriyor.

## Önce → sonra örnekleri

### T02 #6

Önce:

>Terazinin sol kefesine Osmanlı yönetiminin, sağ kefesine Mustafa Kemal'in Mondros karşısındaki tutumu yazılmıştır.
>
><b>Bu iki tutum karşılaştırıldığında aşağıdakilerden hangisi söylenebilir?</b>

Sonra:

>Bir karikatürde iki kefeli bir terazi çizilmiştir. Sol kefede Osmanlı yönetiminin, sağ kefede Mustafa Kemal'in Mondros karşısındaki tutumu tek cümleyle yazılmıştır.
>
><b>Karikatürdeki iki kefe karşılaştırıldığında hangi tespit yapılabilir?</b>

### T05 #9

Önce:

>Görselde bir öğrencinin hazırladığı temsilî gazete sayfası verilmiştir. Öğretmen, manşetteki bilginin yanlış olduğunu söylemiştir.
>
><b>Manşet nasıl düzeltilmelidir?</b>

Sonra:

>Bir öğrencinin “1918'den haberler” projesi için hazırladığı temsilî gazete sayfasının manşetinde Meclis-i Mebusan'ın kapatılması haber verilmektedir. Öğretmen, manşette meclisi kapatanın yanlış yazıldığını söyledi.
>
><b>Öğrencinin gazete sayfasındaki manşeti hangi biçimde düzeltmesi gerekir?</b>

### T08 #11

Önce:

>Şemada Mondros'un bazı maddeleri ve bunların ortak sonucu verilmiştir. Bir öğrenci şemadaki sonucu destekleyecek bir kanıt daha eklemek istemektedir.
>
><b>Öğrenci aşağıdakilerden hangisini eklemelidir?</b>

Sonra:

>Bir öğrenci, Mondros'un üç maddesini “Osmanlı Devleti savunma gücünü yitirdi.” sonucuna bağlayan bir şema çizdi. Öğretmeni, şemadaki sonucu güçlendirecek bir kanıt daha eklemesini istedi.
>
><b>Öğrencinin şemaya ekleyeceği ve aynı sonucu destekleyen madde hangisidir?</b>

## Kuşkulu / gözden geçirilmesi önerilen sorular

- T06 #2 — Kürt Teali ve Teali-i İslam cemiyetlerinin "azınlık cemiyeti" sayılıp sayılmaması tartışmalı; cevap (I ve III) korunmuştur.
- T05 #10 Y1 — "İzmir'in işgali Paris'te kararlaştırıldı" yargısı ağaçta Doğru kabul ediliyor (Paris Barış Konferansı); tartışmaya açık.
- T07 #3 — tablodaki (X) işaretlerinin konumu SVG metninden doğrulanamadı; cevap anahtarı değiştirilmedi.
- T08 #1 — görselde yazı olmadığı için "resmin altında söz yazılı" ifadesi kaldırıldı; söz kökte ayrıca verildi.

## Yöntem

Her set için ayrı, elle yazılmış bir betikle (`/tmp/dil_ITA823_Txx.py`) her sorunun kökü içeriğine özgü bağlamla yeniden yazıldı; otomatik eş anlamlı/şablon döndürme kullanılmadı. Her soru cevap anahtarına bakmadan yeniden çözüldü; D/Y ağaçları ve grafik soruları SVG metni/koordinatlarından doğrulandı. Olumsuz köklerde `<b>`/`<u>` vurgusu korundu.
