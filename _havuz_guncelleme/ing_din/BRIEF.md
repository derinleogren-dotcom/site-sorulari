# İngilizce ve Din 5-8 havuzu · yazar için iş tarifi (22.12.2026)

Amaç: birimindeki **her soruyu oku**, tekrar eden soru, tarz ve görselleri değiştir, zayıf olanı onar. Mert'in üç ürünü: Maarif test, OYSS, Maarif etkinlik; bu iş test ve OYSS'dir. Mert'in sözü: "sorular ve görseller tekrara düşmesin", "7 ve 8. sınıf çok mühim".

## Önce oku
1. `/mnt/project-files/fewrite_motorlar/soru-yazim-motoru/SKILL.md` (tamamı; bağlayıcı).
2. `yamalar/i8_E8.1.L1.py`: bitmiş örnek yama. Uzunluk, gerekçe ve puanlama ölçüsü budur.
3. `yama.py` başındaki açıklama.

## Her birimde sıra
1. `python3 yama.py oku <hat> <birim>` ile bütün soruları oku. Görseli kuşkuluysa PNG'ye bak.
2. Tekrar kümelerini çıkar: aynı kurgu + aynı uyaran + aynı bağlam alanı; aynı soru cümlesi; aynı sahne ve olay (İngilizce: doğum günü, "sınavım var", "tokum", piknik; Din: "yol ayrımı", "form/tablodaki soru işareti", "dört öğrencinin mesajı", afiş). Kümeden en iyi 1-2 soru kalır, gerisi `yenile`.
3. Her soruya karar ver:
   - `BT`/`BO` listesi = bırak (araç en az ölçütü sınar).
   - `onar` = düşünme işi iyi, gerekçe / çözüm / şık / kısmi puan zayıf. Yalnız o alanları yaz.
   - `yenile` = tekrar, ezber, şıkları bariz saçma ya da görseli süs olan soru. SKILL §2 ile baştan yaz.
   Tipik oran: testte %25-40 yenile. Sayıyı doldurmak için iyi soruyu bozma; kötü soruyu da bırakma.
4. Yamayı `yamalar/<hat>_<birim>.py` olarak yaz, `python3 yama.py sina …` TEMİZ verene kadar düzelt.
5. `python3 yama.py pafta …` çıktısına **gözle bak**: taşan yazı, boş kutu, yanlış veri var mı?
6. Yenilenen her soruyu cevabına bakmadan yeniden çöz (SKILL §6). İkinci savunulabilir şık varsa düzelt. Hesaplıysa hesabı doğrula.
7. `python3 yama.py yaz …`.

## Kurallar
- `no`, kod ve öğrenme çıktısı değişmez. Yenilenen soruda cevap harfini koru; böylece denge bozulmaz.
- Bir kurgu, birimdeki yenilenen soruların %20'sini geçmez. Bağlamlar gerçek ve birbirinden farklı olsun; komşu birimlerin bağlamını da tekrarlama.
- Şıklar aynı uzunluk ve yapıda; "yalnızca / hiçbir / her zaman" ile kurulmuş saçma çeldirici yazma. Çeldirici, öğrencinin gerçekten düşeceği hatadır.
- Çeldirici gerekçesi öğrencinin ne yaptığını söyler, en az 4 sözcük. "Dikkatsiz okuma" gerekçe değildir.
- Kök soruyu durumla açar; "Yukarıdaki", "Aşağıdaki görselde", "Look at" ile başlamaz.
- OYSS: görev emir kipinde (Din "-ınız/-iniz"; İngilizce "Write / Explain / Complete"), her alt sorunun kısmi puanı **o soruya özel**. Alt sorulardan en az biri gerekçe, değerlendirme ya da yeni duruma uygulama istesin.
- `alan=None` yazınca alan silinir (ör. artık gereksiz `belge`, `tablo`, `secenek_sutun`).
- İngilizce: kök ve şıklar İngilizce, ünitenin söz varlığı ve yapıları (`/mnt/project-files/meb_belgeleri/yillik_planlar/okunur/Ingilizce_<sınıf>.md`); gerekçe ve çözüm Türkçe. Dinleme biriminde metin sesli metnin dökümüdür.
- Din: ayet ve hadis **yalnız** havuzda zaten bulunan ya da `AYET` modülündeki doğrulanmış metinlerden, kaynağıyla alınır; yeni meal ya da hadis yazma. İnsan, peygamber, melek ve dinî figür çizilmez ve istenmez. Tartışmalı fıkhi görüşü tek doğru gibi sorma. Kapsam: `DinKulturu_<sınıf>.md`.

## Görsel
- Veri taşıyan belge, tablo ve grafik kodla çizilir: `K8.*`, `F.*` (İngilizce), `svgyaz(y, C.*(...))` (Din). İmzalar: `ortaokul/ingilizce/8/_onarim/kart8.py`, `ortaokul_ingilizce/7_sinif/_onarim/f2kit.py`, `/mnt/project-files/ortaokul_din/havuz/_betikler/cizer.py`. Aynı şablonu bir birimde 4'ten çok kullanma.
- Sahne, nesne ve mekân için `istem="..."` (İngilizce, yazısız): Gemini ve ChatGPT üretecek. Birim başına en çok 5. İstemde sahne, sayılar, konumlar, görünmeyecek ögeler ve etiket için boş yerler yazılır. Stil ekini yazma, listeye sonradan eklenir. Görsel gelene kadar soru eldeki görselle ya da metinle çözülebilir kalmalı.

## Kör çözümde çıkan kusurlar (7-8. sınıf; yazarken baştan önle)
- Soru, dersin bilgisi olmadan yalnız sayı toplayarak, saat eşleştirerek ya da harf bularak çözülmesin (Din'de en sık kusur). Veri okunduktan sonra kazanımın bilgisiyle bir yargı gereksin.
- Kökte seçme ölçütü açık olsun: "en iyi rapor hangisi" yetmez, neyi anlatması gerektiği yazılsın. Varsayıma dayanan öncül yazma.
- Görseldeki kişiler adlarıyla ayırt edilsin. Metindeki sayı sözleri ("most") veriyle tutsun.
- Eldeki sahne görsellerinde sık görülen kusur: telefon ya da yiyecek havada, akşam metninde gündüz penceresi, saat yanlış, yüz kesik, metindeki nesne resimde yok. Böyle görseli bırakma: belge/veri ise kodla yeniden çiz, sahne ise `istem` yaz.
- `yenile` yazarken eski görsel uymuyorsa `g=` ya da `gorsel=None` ver; vermezsen eski görsel sessizce kalır.
- Grafikte ilk noktanın etiketi eksene, tepe etiketleri çizgiye binmesin; kutu yazısı kenara değmesin.
- `✓/✗` harfleri `F.belge` ve Din çiziminde boş kutu çıkar; "var/yok" yaz ya da şekil çiz.
- Olgu (tarih, sayı, kişi) yazarsan WebSearch ile doğrula; doğrulayamadığını yazma.

## Sınırlar
- Yalnız kendi birimlerinin yama dosyalarını yaz ve kendi birimlerine `yaz` çalıştır. `yama.py`, çizim kitleri ve başka birimler değiştirilmez; araçta hata görürsen raporla.
- git komutu çalıştırma (commit, checkout, stash yok). PDF basma. `/mnt/project-files` altına dosya yazma. Alt ajan başlatma.
- Bitince kısa rapor: birim başına bırak/onar/yenile sayısı, istem sayısı, doğruluğundan emin olmadığın sorular (birim + no + neden), yapılmayan iş.
