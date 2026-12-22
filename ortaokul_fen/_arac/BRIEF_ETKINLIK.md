# Ortaokul Fen · Maarif etkinlik briefi (düzen Mert'ce onaylandı, 22.12.2026)

Oku: `/mnt/project-files/fewrite_motorlar/soru-yazim-motoru/SKILL.md` §9 · `.../references/Etkinlik_Katalogu.md` içinden kendi ESınıf'larının kuralları ve kontrol listesi (E1=ESınıf1 …) · onaylı dört örnek: `etkinlik/FB.7.4.1_E1.py`, `FB.7.2.2_E2.py`, `F.8.3.1.1_E4.py`, `F.8.2.5.2_E5.py` (biçim ve dil bunlar gibi) · `etkinlik/_kod/etkinlik.py` (blok türleri ve `denetle`).
Çalışma yeri `/home/user/site-sorulari/ortaokul_fen`; her etkinlik tek dosya: `etkinlik/<KOD>_E<n>.py`. Kod ve tür planı: `_arac/ETKINLIK_PLANI.txt`.

## Her kazanım için
1. Program: `/tmp/fen.txt` (5, 6, 7; süreç bileşenleri ve sınır) ya da `/mnt/project-files/meb_belgeleri/yillik_planlar/okunur/Fen_<sınıf>.md` (8). `kazanim` alanı havuzdaki `site.json` "ad" ile birebir. Kapsam dışına çıkma; sıradaki kazanımın bilgisini isteme.
2. `python3 _arac/oku.py <kazanım klasörü> | cut -c1-260` ile havuzdaki soruların bağlamlarına bak; etkinliğin olayı ve görseli onlardan farklı olsun. Kendi yedi etkinliğin de birbirinden farklı olay, görev tipi ve sayfa iskeleti kullansın.
3. Ana olay gerçek yaşamdan (meslek, ev, doğa, spor, tarih); okul, kulüp, bilim şenliği, okul laboratuvarı ana bağlam olmaz. Deneyin sınıfta yapılması sorun değildir. Başlık merak uyandıran, 3–6 sözcük.
4. Öğrenci YAPAR: gözler, ölçer, dizer, çizer, keser, sınıflar, karar verir, yazar. Çoktan seçmeli soru yok. Görev başına en çok 2 emir ("-ınız"). Görev tipleri en az üç çeşit; düz "yazınız" görevi üst üste ikiden fazla gelmez.
5. Uzunluk: E1 1 sayfa · E3 1–2 · E2, E5, E6 2 · E4 2–3. Süre 10–40 dk; gerçekten sığmalı.
6. Tür kuralları: E1 terim geçmez, tahmin tablosunda geri dönüş sütunu, puan yok · E2 kural verilmez, ≥4 örnek/veri, öğrencinin kendi cümlesiyle kural, 2 yeni örnekte sınama · E3 2–3 farklı tip görev, biri hata düzeltme/gerekçe · E4 güvenlik + malzeme (grup başına miktar) + hipotez/değişken (yapım etkinliğinde ölçüt) + basamak + kayıt + sonuç + hata kaynağı + rubrik; öğretmen sayfasında malzeme yoksa kullanılacak hazır veri · E5 3–5 kanıt kartı aynı şablonda, açık ölçütler, tek savunulabilir karar, sınır sorusu, rubrik · E6 ünitenin bütün çıktılarına en az birer görev, öz değerlendirme, çıkış sorusu, rubrik.
7. Güvenlik: yalnız kolay bulunan, zararsız malzeme. Isı kaynağı, sıcak su, kesici, çamaşır suyu, tuz ruhu, asit gibi tehlikeli işler öğretmende ya da hiç yok. Güneş'e bakılmaz. Çamaşır suyu ile asit/amonyak karışımı hiçbir biçimde yaptırılmaz.
8. Sayılar gerçekçi; gerçek kurum, yer, tarih, istatistik yalnız eminsen ya da WebSearch ile doğruladıysan; kurgu veriyi "Dayanak"ta belirt. Bilim hatası bırakma; bütün cevapları kâğıda bakarak yeniden çöz. Deneyin gerçekten o sonucu vereceğinden emin ol.
9. Beklenen yanıtlar kırmızı alanlarda (`cev` ya da tablo `("?", yanıt)`), açık uçluda "Örnek:" ile. Öğretmen sayfası: uygulama/hazırlık, kabul edilen farklı yanıtlar, 2–3 olası yanılgı ve sorulacak soru, puanlama (varsa), destek, zenginleştirme, dayanak.
10. Görsel: etkinlik başına 1 (gerekirse 2) sahne görseli `gorsel="<KOD>_E<n>_G1"`; `E["istem"]={"<ad>": "English prompt"}`: ne, kaç tane, nerede, hangi yönde; yazı/harf/rakam yok; öğrenci bu görselde bir şey gözlesin. Yatay 16:9 iste. İstem sonu: "Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width." Veri şeması, çizim zemini, eksen, düzenek: SVG ile kendin çiz (yazı ≥11 px, taşma yok). Kesilecek kartlar da sayfada olabilir.
11. Dil: kısa, sade, "siz" ("yazınız"); sınıf düzeyinde; ondalık virgül; tırnak “ ”. "Öğrenci, sınıf, öğretmen" sözleri metinde gereksiz geçmez. Tire (—) kullanma.

## Kur ve bak
`cd etkinlik && python3 _kod/etkinlik.py <dosyalar>` → HATA ve UYARI kalmasın. Sonra her PDF'yi (öğrenci ve öğretmen) `pdftoppm -r 70 -png` ile çevirip Read ile GÖZÜNLE bak: taşma, çakışma, kesik yazı, dar yanıt sütunu, boş kalan sayfa, çok küçük yazı. Geçici dosyaların yalnız `/tmp/w/etk_<sıra>/` altında dursun. `_kod/etkinlik.py`'yi ve başkasının dosyasını DEĞİŞTİRME (eksik gördüğünü raporda yaz). Git komutu, alt ajan ve `/mnt/project-files`'a yazma yok.

## Dönüş (yalnız bu, kısa)
Etkinlik başına bir satır: KOD_E · başlık · öğrencinin yaptığı iş · görev tipleri. Sonra: doğruladığın gerçekler, emin olmadığın noktalar, yapmadığın kontrol.
Ek (ilk turdan): tabloda `gen` uzunluğu `bas` ile aynı olmalı. Çizim görevinde yanıtı `cev` içinde sözle ver. Görsele dayanan görevin yanıtını istemde açıkça tarif ettiğin ayrıntıya bağla.
Yazılmış öteki etkinliklerin başlık ve olaylarıyla çakışma: `grep -h "baslik=" etkinlik/*.py` ile bak.
