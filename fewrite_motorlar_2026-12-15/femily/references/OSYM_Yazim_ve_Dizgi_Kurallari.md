# ÖSYM TYT Yazım ve Dizgi Kuralları (2018–2026) ve Ferrum Karşılaştırması

**Hazırlanma:** 13.12.2026 · **Sürüm:** denetim sonrası son hâl; 3. tur (kullanıcı kararları K1, K2) 14.12.2026 · **Amaç:** Ferrum soru havuzunun ekran görünümünü, verisini, yazım standardını ve PDF dizgisini ÖSYM kitapçıklarındaki gerçek dizgiye yaklaştırmak.
**Makine okunur kopya:** `standart/osym_kaynak/osym_kurallar.json` (bulutta; aynı 38 kural, aynı alanlar).
**Karar (13.12.2026):** 2026 biçimi esas: "Buna göre" virgülsüz (ÖY-K4), öncül girişi noktalamasız (ÖY-G4, K3). Kurallar şu yerlere işlendi: `Soru_Tipleri_Yazim_Standardi.md` §0.7 (1. tur), `Dizgi_Standardi.md` §5 (1. tur; araç durumu 2. turda güncellendi), `Tip_Katalogu.md` (1. tur; kalan virgül 2. turda), `skills/soru-motoru/SKILL.md` "ÖSYM dizgisi" bölümü (1. tur), `Femily_Kural_Matrisi` (.json/.md; 38 ÖY kuralı 2. turda eklendi, 1. turda matriste yoktu) ve katalog/onay dosyalarındaki eski virgüllü örnekler (2. tur). `femily_matris/tum.tsv` 3. turda matristen yeniden üretildi; `standart/izotop/` talimatları (kullanıcı dosyası) güncellenmedi. Havuz verisine uygulanış: bkz. sondaki "Uygulama sonucu".
**Kullanıcı kararları (14.12.2026):** (K1) "hatalıdır" ÖY-V1 kapsamındadır: olumsuzluk/yanlışlık bildiren yüklem olarak kalın ve altı çizili yazılır (`__hatalıdır__`); ÖY-V2 istisnası değildir. (K2) Soru içindeki veri tabloları (soru gövdesi ve bağlam sahnesi) ÖSYM gibi ince (≈0,5 pt / 0,2 mm) düz siyah (#000) çerçeveli ve köşesizdir; başlık satırı krem zemin ve normal ağırlık, gövde beyaz. Öğretmen/cevap tabloları (`.cvt`), künye ve uygulama arayüzü tabloları Ferrum renginde kalır (ÖY-T2).

## 0. Denetim sonucu

- 38 kuraldan 37'si denetçilerce görüntü ve metin dökümünden yeniden kontrol edildi; ÖY-G7 denetlenmedi.
- **"Yanlış" kararı alan kural yok**; çıkarılan kural yok.
- 22 kural "doğru", 15 kural "düzelt" (ÖY-K1, K3, K4, G6, S2*, S3, S5, V1, V2, V4, T2, T3, T4, C1, C2) kararı aldı ve yeniden yazıldı. *S2'de kural doğru, yalnız Ferrum kanıtı düzeltildi.
- Önemli düzeltmeler: resmî cevap anahtarı kitapçıkların son sayfasında **var** (önceki "anahtar yok, kendi çözümler" ifadesi yanlıştı); Türkçe ve Matematikte art arda 3 aynı harf görülür; "yanlıştır" yüklemi çizilir ama "yanlış kullanılmıştır / yanlışlık yapılmıştır" çizilmez; yüklem dışı olumsuz sözcük ("olmadığı") da çizilir; ortak parça kutusu kalın çerçevelidir; `ferrum_dizgi.py` görselli 5 seçenekte 2×2 ızgara kullanıp E'yi sola dayalı bırakır.
- **Doğrulandı sütunu**: "Evet" = görüntüden/metinden yeniden görüldü; "Kısmen" = kuralın bir bölümü görüldü; "Hayır" = denetlenmedi. Ferrum sütunundaki `app.html` satır iddiaları (89, 101, 102, 4173) ve havuz sayıları (11 kök, 97/65 öncül, 73 giriş, 4 "Buna göre,") önceki taramadan gelir; havuz dosyaları Mac'te olduğu için bu denetimde **doğrulanmadı** ve uygulama öncesi yeniden sayılmalıdır.
- 2021 kanıtları bu denetimde doğrulanamadı; 2021'e dayanan ifadeler çıkarıldı ya da "doğrulanamadı" diye işaretlendi.

## 1. Kaynak

| Kitapçık | Bakılan sayfa (görüntü no) | Not |
|---|---|---|
| 2018 TYT | g-13, g-34–g-37, s42 (anahtar) | Görüntüden okundu. |
| 2019 TYT | g-03, g-37, g-38, g-41, s43 (anahtar) | Görüntüden okundu. |
| 2020 TYT | g-14, g-36, g-38, g-41, s44 (anahtar) | Görüntüden okundu. |
| 2021 TYT | – | PDF'te yazı tipi nesnesi yok; metin glif kodlarından çözülmüştü. Denetimde yeniden doğrulanamadı: zayıf kanıt. |
| 2026 TYT | g-06, g-07, g-13, g-15, g-38–g-41, s45 (anahtar) | En güncel kitapçık; çelişkide esas alınır. |

Görüntüler: `standart/osym_kaynak/<yıl>/g-NN.png` (bulutta). Basılı sayfa numarası 2021 ve 2026'da PDF numarasından 2 eksiktir.

**Yıla göre değişen ve 2026'nın esas alındığı noktalar:** "Buna göre" virgülsüz (ÖY-K4); öncül girişi noktalamasız (ÖY-G4); "kesinlikle" ve olumsuz olmayan vurgu çizilmez (ÖY-V3, V4); veri tablosu başlığı normal ve krem zeminli (ÖY-T2); Fen şekillerinde "Şekil" yazısı yok (ÖY-T3); ortak parça numarası "NN - NN." (ÖY-G6).

## 2. Kullanıcının gözlemleri – doğrulama

| Gözlem | Sonuç | Kanıt |
|---|---|---|
| Havuzda seçenek harfleri kalın; ÖSYM'de değil | **Doğru.** ÖSYM'de 4 yılda, bütün testlerde seçenek harfi ve metni normal (ÖY-S1). `ferrum_dizgi.py` uyuyor; havuz sayfasındaki kalınlık `app.html`'den geliyor (satırlar doğrulanmadı). | 2026 g-40 S9–S11, g-07 S14–S17; 2018 g-35 S3–S5 |
| Öncüllü soruda öncül öncesi giriş ("… ile ilgili", "Buna göre") ÖSYM'de kalın | **Doğru.** 4 yılda kalın; giriş yalnız "Buna göre" olabilir, öncül öncesi gövde hiç olmayabilir (ÖY-K1, K2). | 2018 g-35 S3 "Ahsen'in bu gözlemine göre;"; 2026 g-38 S3–S5 |
| Olumsuz kelimelerin altı çizilir | **Doğru, kuralı ince.** Olumsuzluğu taşıyan sözcük kalın + altı çizili, soru işareti çizgisiz; "yanlıştır" çizilir, "yanlış kullanılmıştır / yanlışlık yapılmıştır" çizilmez (ÖY-V1, V2). | 2020 g-41 S15 "olmadığı", S16 "yanlıştır"; 2026 g-06 S11–S12 (çizgisiz) |

## 3. Kural tablosu

"Uygulama" sütunu: (a) görüntüleme `app.html`, (b) veri dönüşümü `sorular.json`, (c) yazım standardı/skill, (d) PDF dizgisi `ferrum_dizgi.py`.

### Kök (ÖY-K)

| Kod | Kural | Kanıt | Ferrum | Uygulama | Doğrulandı | Denetçi |
|---|---|---|---|---|---|---|
| ÖY-K1 | Soru kökü kalın ve düz (italik değil) yazılır, soru işareti de kalındır. Giriş metni normaldir. Giriş varsa kök ondan yaklaşık yarım ile bir satır boşlukla ayrılır; giriş yoksa kök numaranın hemen yanından başlar. Öncüllü soruda kökün iki parçası da kalındır: öncüllerden önceki giriş parçası ('Buna göre', '… ile ilgili'; 2026 biçimi, noktalamasız) ve öncüllerden sonraki soru parçası ('ifadelerinden hangileri doğrudur?'). | 2026 g-40 S9, S11; 2018 g-37 S10, S11–S12 (girişsiz); 2019 g-41 S20; 2020 g-41 S15, S16 (girişsiz) | **uyuyor** – ferrum_dizgi.py .kok{font-weight:bold} uyuyor. app.html .soru .kok: app.html Mac'te; bu oturumda doğrulanmadı. | – | Evet (görüntü, 4 yıl) | düzelt |
| ÖY-K2 | Öncüllü soruda kök ikiye bölünür: öncül öncesi giriş ('Buna göre', '… ile ilgili', 'Bu deneye göre') kalın, öncül numaraları ve metni normal, kapanış ('yargılarından hangileri doğrudur?') kalın ve küçük harfle başlar. Giriş bazen yalnız 'Buna göre' kadar kısadır (2026 S5, S11); bazen öncül öncesinde gövde hiç yoktur ve sorunun ilk satırı doğrudan kalın giriştir (2018 S1 'Bilimsel bilgiye ulaşmak için;'). | 2018 g-35 S3, S4; 2019 g-37 S6; 2020 g-38 S6, S7; 2026 g-38 S3–S5, g-41 S12, S13 | **aykırı (doğrulanmadı)** – Tip_Katalogu.md satır 86 uyuyor. Havuz sayfasında ks2'nin düz <p> basıldığı (app.html 4173) ve 73 soruda girişin on alanında durduğu iddiası app.html Mac'te; bu oturumda doğrulanmadı. | (a) ks2 kalın basılır; (b) on sonundaki giriş ks2'ye taşınır (liste elle onaylanır); (c) K1 anatomisi düzeltilir | Evet (görüntü, 4 yıl, 8+ soru); 2021 yeniden sayılamadı | doğru |
| ÖY-K3 | Kökün son parçası her zaman soru işaretiyle biter. Öncüllü soruda öncüllerden önceki giriş parçasının noktalaması yıla göre değişir: 2018'de ';' ya da ',', 2019'da ';' ya da ',', 2020'de ',', 2026'da noktalamasız. Esas 2026: 'Buna göre' ve '… ilgili' noktalamasız (bkz. ÖY-G4). *Not: Denetçi metni 2026 için 'ilgili,' virgüllü önermişti; ÖY-G4 kanıtı (2026'da hiçbir öncül girişinde noktalama yok) ile çelişmemesi için noktalamasız yazıldı.* | 2018 g-35 S3 'gözlemine göre;', S6 'Buna göre;', g-37 S11–12 'ilgili,'; 2019 g-37 S6; 2026 g-38 S5 'Buna göre' | **uyuyor** – Kökün '?' ile bitmesi uyuyor; giriş noktalaması için bkz. ÖY-G4. | – | Evet (görüntü, 4 yıl) | düzelt |
| ÖY-K4 | 'Buna göre' kökün başında gelir. 2018–2020'de çoğunlukla virgüllüdür ('Buna göre,' yaklaşık %80–90), noktalı virgüllü ('Buna göre;', 2019'da 6 kez) ve virgülsüz örnekler de vardır. 2026'da tüm kullanımlar (44; Fen 9) virgülsüzdür. Esas 2026: virgülsüz. Türkçe kökler 'Bu parçada / Bu parçaya göre' ile başlar. *Not: Önceki '2026: 37 kullanım' sayısı 44 olarak düzeltildi; 2021 iddiası (9'un 8'i virgülsüz) doğrulanamadığı için çıkarıldı.* | Sayım: 2018 34/3/1, 2019 29/7/6, 2020 32/4/1 (virgüllü/virgülsüz/';'), 2026 0/44/0. Görüntü: 2018 g-34 S2, 2019 g-37 S6, 2020 g-38 S6, 2026 g-40 S9 | **kısmen aykırı** – Havuzda 424 virgülsüz, 4 virgüllü; Tip_Katalogu.md örneklerinde (satır 564, 618, 619) 'Buna göre,' var (önceki tarama; bu oturumda yeniden sayılmadı). | (b) 4 soru betikle; (c) katalog örnekleri | Evet (metin sayımı + görüntü); 2021 dosyası yok | düzelt |
| ÖY-K5 | Çözüm verisi (atom numarası, mol kütlesi, varsayım) kökten sonra parantez içinde, normal ağırlıkta verilir; kökle aynı satırda (2019, 2020) ya da altında (2018, 2026). | 2018 g-37 S10 '(₁H, ₁₁Na, ₁₇Cl)', S13; 2019 g-38 S10 '(₇N)'; 2026 g-40 S11 | **uyuyor** – ferrum_dizgi .n normal: uyuyor. app.html .kok .sab: app.html Mac'te; bu oturumda doğrulanmadı. | – | Evet (görüntü, 3 yıl); 2021 S12 doğrulanamadı | doğru |
| ÖY-K6 | Öncüllü kapanış öncül türünü adlandırır: yargılarından / ifadelerinden / niceliklerinden / yorumlarından / sıralamalarından / eylemlerinden / değişkenlerinden hangileri …? Tekil soruda 'hangisi', öncüllüde 'hangileri'. Tekli kökler: '… ilgili aşağıdaki ifadelerden hangisi doğrudur / yanlıştır?', '… aşağıdakilerin hangisinde doğru (olarak) verilmiştir?', '… eşleştirmelerinden hangisi doğrudur?'. | 2026 g-38 S3, S4, g-39 S8, g-40 S9, S11, g-41 S14; 2018 g-34 S1, g-35 S6; 2020 g-36 S2 | **uyuyor** – Tip_Katalogu kök kalıpları uyuyor. | (c) Bölüm 5 kalıpları kataloğa sıklıkla eklenir | Evet (görüntü, 3 yıl) | doğru |

### Giriş ve öncül (ÖY-G)

| Kod | Kural | Kanıt | Ferrum | Uygulama | Doğrulandı | Denetçi |
|---|---|---|---|---|---|---|
| ÖY-G1 | Öncül numarası Roma rakamı + nokta ('I.') normal ağırlıkta, kökten içeride; öncül numarası sola hizalı (I., II., III. aynı sütundan başlar), metinler ortak hizada başlar; taşan satır metnin hizasından devam eder (asılı girinti). *2. turda düzeltildi (13.12.2026): önceki "numaralardaki noktalar aynı sütunda hizalı" ifadesi 2026 s41 ile uyuşmuyordu; numaralar sola hizalıdır.* | 2018 g-35 S3–S4; 2019 g-38 S9–S10; 2026 g-38 S3–S5, g-40 S11, s41 | **uyuyor** – ferrum_dizgi .on b{font-weight:normal}, .on>div{grid 5.5mm 1fr} uyuyor. | – | Evet (görüntü, 3 yıl) | doğru |
| ÖY-G2 | Öncül sayısı 2026'da her zaman 3; eski yıllarda 4 öncül de var (2018 S7). | 2026 Fen metninde 'III.' 11 kez, 'IV.' hiç yok; 2018 s36 'I ve IV', 'II, III ve IV' | **uyuyor** – Havuzda öncüllü soruların hepsi 3 öncüllü (önceki tarama). | – | Evet (metin + görüntü); 2021 S19 doğrulanamadı | doğru |
| ÖY-G3 | Öncül noktalaması: tam cümle öncül büyük harfle başlar, noktayla biter. Kökün içine gömülen isim öbeği öncül küçük harfle başlar, virgülle biter, sonuncusu noktalamasızdır ('I. pozitif, II. negatif, III. nötr'). Formül/eşitsizlik öncülü noktalamasız. | 2026 g-40 S11, g-38 S5; 2018 g-35 S3, S6, g-37 S13 | **aykırı (veri, doğrulanmadı)** – Havuzda 97 öbek öncüllü soruda virgül yok, 65'inde büyük harf (önceki tarama; bu oturumda Mac verisi yüzünden doğrulanmadı). | (b) virgül betikle; küçük harf özel ad/formül kontrolüyle elle; (c) standarda yazılır | Evet (görüntü, 2 yıl); Ferrum sayıları doğrulanmadı | doğru |
| ÖY-G4 | Öncül öncesi girişin son noktalaması yıla göre değişti: 2018 ';' ya da ','; 2019 ';' baskın ('Buna göre; … ilgili;'); 2020 ','; 2026'da hiçbir öncül girişinde noktalama yok ('Bu çözeltilerle ilgili', 'Buna göre'). Esas 2026: noktalamasız. | 2018 g-35 S3, S4; 2019 g-37 S6; 2020 g-38 S6, S7; 2026 g-38 S3–S5, g-40 S11, g-41 S13 | **belirsiz** – Havuzda 1.246 giriş ',' ile, 18 noktalamasız (önceki tarama): 2020 ile uyumlu, 2026'dan farklı. | (c) yeni sorular için karar: 2026 biçimi (noktalamasız) önerilir | Evet (görüntü, 4 yıl) | doğru |
| ÖY-G5 | Giriş içi bilgi maddeleri '•' ile girintili ve normal; maddeye ad veren etiket (varsa) kalın ('X elementi:', 'Kerem —'). Etiket her maddede bulunmaz; etiketsiz maddeler de normaldir. | 2019 g-38 S11; 2026 g-38 S3 (etiketsiz), g-07 S14 (konuşmacı adı kalın) | **uyuyor** – Tip_Katalogu.md satır 624 '**1. tüp:**' uyuyor. | – | Evet (görüntü, 2 yıl) | doğru |
| ÖY-G6 | Ortak parça yönergesi kalın yazılır, KALIN (yaklaşık 2 pt) siyah düz çerçeveli, keskin köşeli kutuda, sütun başında durur; parça kutunun altında normal yazıyla gelir. Numara yazımı yıla göre değişir: 2018 '35. - 36.', 2020 '35.-36.', 2026 '37 - 38.' (esas: 'NN - NN.'). | 2026 g-15 (kitapçık s.13); 2018 g-13; 2020 g-14 | **belirsiz** – DZ9 yönerge metni uyuyor; kalın çerçeveli kutu kullanımı belirsiz. | (d) kalın çerçeveli kutu; numara biçimi 'NN - NN.' | Evet (görüntü, 3 yıl) | düzelt |
| ÖY-G7 | Alıntılanan soru/görüş tipografik çift tırnakla (“ ”) ve normal yazılır. Şapkalı yazım korunur (hâl, kâğıt). | 2018 S15, S17; 2019 Türkçe S1 | **uyuyor** – Örnek veride “ ” ve 'hâle' var (önceki tarama). | – | Hayır (denetlenmedi) | denetlenmedi |

### Seçenek (ÖY-S)

| Kod | Kural | Kanıt | Ferrum | Uygulama | Doğrulandı | Denetçi |
|---|---|---|---|---|---|---|
| ÖY-S1 | Seçenek harfi 'A)' biçiminde, normal ağırlıkta; seçenek metni normal. | 2026 g-40 S9–S11, g-07 S14–S17; 2018 g-35 S3–S5; 2019 g-38 S8–S11; 2020 g-41 S15–S17 | **aykırı (havuz sayfası; satırlar doğrulanmadı)** – ferrum_dizgi.py .s b,.r b{font-weight:normal} uyuyor. Havuz sayfası app.html 89 .secenek .h{700} ve 102 table.iki td.h{700} (kullanıcı gözlemiyle tutarlı) app.html Mac'te; bu oturumda doğrulanmadı. | (a) iki CSS kuralı 400 yapılır | Evet (görüntü, 4 yıl) | doğru |
| ÖY-S2 | Seçenek dizilimi uzunluğa göre dört biçimdir: tek satır 5'li (Roma rakamı, kısa sayı), 3+2 (Yalnız I…, kısa sıralama; D ve E üst satırın boşluklarına kaydırılmış), 2+2+1 (1–3 sözcüklük terim, isim öbeği, grafik; E ortada), tek sütun (cümle, eşleştirme tablosu; tablo seçeneklerinde sütun başlıkları altı çizili, normal). | 3+2: 2026 g-38 S3–S5, 2018 g-35 S3, S4, S6, 2020 g-38 S6, S7; 2+2+1: 2026 g-41 S15, 2020 g-36 S2, 2018 g-34 S2; tek sütun: 2026 g-40 S9, g-13 S30–33; tablo: 2026 g-41 S14; 5'li: 2026 g-06 S13, 2019 g-03 S1 | **eksik** – ferrum_dizgi.py 5'li, 3+2 ve tek sütunu biliyor; görselli 5 seçenekte r4 2x2 ızgarası devreye giriyor ve E'yi SOLA dayalı bırakıyor (ÖSYM'de E ortada). Havuz sayfasının yalnız s3/s1 bildiği iddiası app.html Mac'te; bu oturumda doğrulanmadı. | (a) s5, s32 (D–E kaydırmalı), s221 sınıfları; (d) r4'te 5. seçeneği ortala | Evet (görüntü, 4 yıl) | düzelt (yalnız Ferrum kanıtı) |
| ÖY-S3 | Öncül seçenekleri 'Yalnız I', 'I ve II', 'I, II ve III' biçiminde yazılır ve teklerden ikililere, ikililerden üçlüye doğru sıralanır. 2026 Fen'de 'I, II ve III' yalnız 1 soruda (S11) geçer; Sosyal testinde 2 sayfada daha kullanılır. | 2026 g-38 S3, s17, s18, s40; 2018 g-35 S3 (2018'de 10 satır/7 dosya), 2019'da 4, 2020'de 4 | **uyuyor** – K1 seçenek kuralları uyuyor. | – | Evet (görüntü + metin) | düzelt |
| ÖY-S4 | Cümle seçenek büyük harfle başlar, noktayla biter; isim öbeği seçenek noktasız. '…ğına / …diğine' ile biten yan cümle seçenekleri büyük harfle başlar ama noktasızdır. | 2026 g-40 S9, g-41 S15, g-13 S31–S33, g-15 S38; 2020 g-36 S2; 2019 g-37 S7 | **uyuyor** – Örnek veri (9-1-1/102, 109) uyuyor. | (c) yan cümle seçeneği notu standarda | Evet (görüntü, 3 yıl) | doğru |
| ÖY-S5 | Taşan seçenekte ikinci satır metnin hizasından başlar (asılı girinti). Alt alta dizilen uzun seçenekler arasında yaklaşık 1 boş satır bulunur. Dizilim uzunluğa göre: çok kısaysa tek satırda 5, kısaysa 3+2, orta uzunluktaysa 2+2+1 (E ortalı), uzunsa tek sütun. | 2026 g-40 S9 C, g-07 S15–S17; 2020 g-41 S16 C/D/E; 2019 g-38 S11, g-41 S19 | **aykırı (havuz sayfası; doğrulanmadı)** – ferrum_dizgi grid 5.5mm 1fr uyuyor. Havuz kartında harfin satır içi span olup taşan satırın harfin altına indiği iddiası app.html Mac'te; bu oturumda doğrulanmadı. | (a) .secenek>div{display:grid;grid-template-columns:auto 1fr} | Evet (görüntü, 3 yıl) | düzelt |
| ÖY-S6 | Sıralama ve ilişki seçeneklerinde işaretlerin iki yanı boşluklu: 'I > II > III', 'K - L - M', 'v₁ = v₂'; öncül bağlacı 'I ve II', 'I, II ve III'. | 2026 g-41 S12, g-38 | **belirsiz** – Havuzda taranmadı. | (b) gerekirse betikle denetlenir | Kısmen (2026 görüntü; 2019 S12, 2021 S6 açılmadı) | doğru |

### Vurgu (ÖY-V)

| Kod | Kural | Kanıt | Ferrum | Uygulama | Doğrulandı | Denetçi |
|---|---|---|---|---|---|---|
| ÖY-V1 | Kökteki olumsuzluğu taşıyan sözcük kalın ve altı çizili yazılır: olumsuz ekli yüklem (değildir, ulaşılamaz, yoktur, değinilmemiştir), 'yanlıştır' ve 'hatalıdır' yüklemleri (yanlışlık bildiren yüklem) ve yüklem dışında olumsuzluğu taşıyan sözcük (ör. '…farklılık olmadığı görülür?' kökünde yalnız 'olmadığı'). Yalnız o sözcük çizilir; soru işareti çizilmez. *'hatalıdır': kullanıcı kararı 14.12.2026 (K1); ÖSYM görüntüsünde örneği yok, yapısı 'yanlıştır' ile aynı.* | 2020 g-41 S15 'olmadığı', S16, S17 'yanlıştır'; 2026 g-07 S15 'yoktur', g-13 S31–S33, g-15 S38, g-39 S8; 'hatalıdır': kullanıcı kararı 14.12.2026 | **kısmen aykırı (veri)** – Standart (Soru_Tipleri 0.4, K3; Tip_Katalogu Tip3a) uyuyor. 651/662 olumsuz kökün işaretli, 11'inin işaretsiz olduğu (önceki tarama) doğrulanmadı; liste elle kontrol edilirken ÖY-V2 istisnası gözetilmeli. | (b) işaretsiz kökler betikle listelenir, ÖY-V2 istisnası ayıklanır, kalanına __ eklenir | Evet (görüntü, 2 yıl) | düzelt |
| ÖY-V2 | Olumlu yüklemle kurulmuş hata bulma ve ayırt etme kalıpları çizilmez: 'yanlış kullanılmıştır', 'yazım yanlışı yapılmıştır', 'yanlışlık yapılmıştır', 'farklı', 'bozmaktadır'. 'yanlış' sıfatı olumsuzluk sayılmaz; 'yanlıştır' ve 'hatalıdır' yüklemleri ise çizilir (ÖY-V1; 'hatalıdır' bu istisnaya girmez, kullanıcı kararı 14.12.2026). | 2026 g-06 S11, S12, S13, g-07 S14 (çizgisiz); karşıt: 2026 g-39 S8, 2020 g-41 S16 'yanlıştır' çizili | **kısmen uyuyor** – Soru_Tipleri satır 58 '(yanlış, değildir, ulaşılamaz) altı çizili ve kalın': 'yanlıştır' için uyuyor, 'yanlış yapılmıştır' için not eksik. | (c) 0.4'e 'yalnız olumsuz anlamlı sözcük çizilir; yanlış yapılmıştır/kullanılmıştır çizilmez' notu | Evet (görüntü, 2 yıl) | düzelt |
| ÖY-V3 | 'kesinlikle' 2018'de kalın ve altı çizili, 2026'da çizgisiz (yalnız kökün kalınlığı). Esas 2026. | 2018 g-35 S3; 2026 g-38 S4 | **uyuyor** – Havuzda 18 'kesinlikle' kökünün hiçbiri çizili değil (önceki tarama). | – | Evet (görüntü, 2 yıl) | doğru |
| ÖY-V4 | Eski yıllarda (2018–2019) olumsuz olmayan vurgu da çizilmiş: 'asıl', 'daha zor', 'en yakındır', 'kesinlikle' (2018 Fen S3). 2026'da çizilmiyor; esas: yalnız olumsuzluk çizilir. | 2019 g-03 S2 'asıl', g-37 S7 'daha zor'; 2018 g-35 S3; karşıt 2026 g-38 S4 (en az 6 örnek) | **uyuyor** – Ferrum kullanmıyor (2026 ile aynı). | – | Evet (görüntü, 3 yıl) | düzelt |
| ÖY-V5 | Tanımlanan terim girişte italik, kalın kökte kalın italik (2019 'biyolojik birikim'); eser adı italik. Alel simgesi italik (2018 R, r). | 2019 g-41 S20 | **eksik/belirsiz** – Havuz verisinde italik işareti için kural yok (fmt <i> kabul ediyor; doğrulanmadı). | (c) isteğe bağlı | Kısmen (2019 görüntü; 2018 S19 açılmadı) | doğru |

### Birim, simge, formül (ÖY-B)

| Kod | Kural | Kanıt | Ferrum | Uygulama | Doğrulandı | Denetçi |
|---|---|---|---|---|---|---|
| ÖY-B1 | Formül indisleri alt simge (Al₂O₃); atom numarası sembolün sol altında (₁₁Na); yük sağ üstte, rakam önce işaret sonra (Mg²⁺, S²⁻); kalın kökte formül de kalın ve alt simgeli. | 2026 g-40 S10, g-41 S12, S14 | **uyuyor** – matematikParcalari, <sub> uyuyor. | – | Evet (görüntü, 2026) | doğru |
| ÖY-B2 | Sayı-boşluk-birim (10 g, 1 atm); ondalık virgül; '25 °C'; birime/sayıya ek tipografik kesmeyle (’) ('25 °C’de', 'NaCl’nin', '1,80 m’den'). Birim tablo başlığında ve eksende parantezde: 'Sıcaklık (°C)'. *Not: 2020'de bir yerde düz kesme (') var; genel kullanım ’.* | 2019 s39, 2020 s36, 2026 s41 (metin dökümü) | **uyuyor** – Soru_Tipleri 0.4, kartMetni bölünmez boşluk uyuyor. | – | Kısmen (metin; başlıktaki parantezli birim görüntüde doğrulanmadı) | doğru |
| ÖY-B3 | Tepkime denklemi ayrı satırda, girintili; katsayı formüle bitişik ('4Al', '3O₂'); hâl simgesi formüle bitişik (k)(g)(suda); '+' ve '→' iki yanı boşluklu; ürün yerine metin de yazılabilir ('Tepkime vermez.'). | 2026 g-41 S12, S14 | **uyuyor** – Uyuyor. | – | Evet (görüntü, 2026); 2021 doğrulanamadı | doğru |

### Tablo ve görsel (ÖY-T)

| Kod | Kural | Kanıt | Ferrum | Uygulama | Doğrulandı | Denetçi |
|---|---|---|---|---|---|---|
| ÖY-T1 | Tablo biçimli seçeneklerde sütun başlıkları seçeneklerin üstünde, normal ağırlıkta, altı çizili (sütun genişliğinde düz çizgi), çerçevesiz; harf sütununun başlığı yok. Bu kural yalnız seçenek tabloları içindir; girişteki veri tabloları çerçevelidir (ÖY-T2). | 2026 g-40 S10; 2019 g-38 S8; 2018 g-35 S5, g-37 S10 | **aykırı** – ferrum_dizgi .s2 (<u> normal) uyuyor; ferrum_dizgi .fs th{font-weight:bold} AYKIRI. Havuz sayfası table.iki th{700} iddiası app.html Mac'te; bu oturumda doğrulanmadı. | (a) table.iki th 400; (d) .fs th normal | Evet (görüntü, 3 yıl) | doğru |
| ÖY-T2 | Veri tablosu (soru gövdesi ve bağlam sahnesi tabloları) tam çerçevelidir: ince (≈0,5 pt / 0,2 mm) düz siyah (#000) çizgi, köşesiz (yuvarlatma yok); hücreler ortalı, '… aşağıdaki tabloda verilmiştir.' ile tanıtılır. Başlık 2018–2021'de kalın (2018'de sarı zemin), 2026'da NORMAL ve yalnız başlık satırı krem zeminli (#FEF4DA), gövde beyaz. Yatay tabloda başlık ilk sütunda olabilir (2018 S2). Öğretmen/cevap tabloları (`.cvt`), künye ve uygulama arayüzü tabloları soru tablosu değildir; Ferrum renginde kalır. *Çerçeve rengi, kalınlığı ve köşe: kullanıcı kararı 14.12.2026 (K2).* | 2026 g-40 S9 (piksel ölçümü 254,244,218); 2018 g-34 S2; çerçeve: kullanıcı kararı 14.12.2026 | **uyuyor** (3. tur, 14.12.2026) – `app.html` `table.tb`: th 400, başlık #FEF4DA, .5pt düz #000 çerçeve, köşe 0; `ferrum_dizgi.py` `:is(.q,.bt) table:is(.t,.ft):not(.cvt)` 0,5 pt #000, köşe 0. `.cvt`, OYSS öğretmen anahtarı (`.oyss-anahtar table.tb`), künye ve arayüz tabloları Ferrum renginde (K2 istisnası). ~~aykırı: th kalın, pembe zemin~~ | (a) th 400, başlık zemini #FEF4DA; (d) aynı; (a)(d) soru içi veri tablosunda çerçeve #000 ≈0,2 mm, köşe yuvarlatması yok (K2); `.cvt`, künye ve arayüz tabloları hariç | Kısmen (2018, 2026 görüntü; 2019–2021 başlık kalınlığı açılmadı) | düzelt |
| ÖY-T3 | Şekil giriş ile kök arasında, sütunda ortalanır. 2026 Fen'de 'Şekil' yazısı kullanılmaz; '1. düzenek', '1. Kap' gibi etiketler şeklin altında ortalı yazılır. 2026 Matematikte ve eski yıllarda 'Şekil 1' kullanılmaya devam eder. | 2026 g-38 S3, g-40 S11, s35, s36 (Mat); 2019 g-41 S19; 2020 g-41 S15 | **uyuyor** – Yerleşim uyuyor. | (c) Fen için etiket biçimi standarda | Evet (görüntü + metin) | düzelt |
| ÖY-T4 | Grafik/görsel seçenekleri 2+2+1, E ortada; harf görselin sol üstünde, görsel çerçevesinin dışında. | 2018 g-34 S2; 2+2+1 grafik dışı: 2020 g-36 S2, 2026 g-41 S15 | **eksik (E ortalama)** – ferrum_dizgi.py satır 219: r4, len(L)==4 VEYA svg/img içeren seçenekte kullanılıyor; görselli 5 seçenekte 2x2 ızgarada E solda kalıyor. | (d) r4'te 5. seçeneği ortala (grid-column:1/-1; justify-self:center) | Evet (görüntü + kod) | düzelt |

### Sayfa düzeni (ÖY-D)

| Kod | Kural | Kanıt | Ferrum | Uygulama | Doğrulandı | Denetçi |
|---|---|---|---|---|---|---|
| ÖY-D1 | Soru numarası kalın '9.' biçiminde, girintisiz, sola asılı; soru içindeki her şey numaranın sağındaki hizadan başlar. | 2026 g-07, g-38, g-40; 2018 g-35, g-37; 2019 g-38, g-41; 2020 g-41 | **uyuyor** – .q grid, .no kalın uyuyor. | – | Evet (görüntü, 4 yıl) | doğru |
| ÖY-D2 | İki sütun, renkli dikey ayırıcı (Fen mor, Türkçe açık mavi, 2019–2020 turuncu); sütunda 1–2 soru, aralarında geniş boşluk; soru sütunlar arasında bölünmez. | 2026 g-06, g-13, g-38, g-40, g-41; 2019 g-03; 2020 g-36; 2018 g-34 | **uyuyor** – DZ1, DZ10 uyuyor. | – | Evet (görüntü, 4 yıl) | doğru |
| ÖY-D3 | Üst bilgi yuvarlak köşeli kutuda 'YIL-TYT/Test' ('2026-TYT/FEN'; 2018–2020'de test adı uzun: '2018-TYT/Fen Bilimleri'); alt bilgi ortada kalın sayfa no, sağda italik 'Diğer sayfaya geçiniz.'; test sonunda kalın 'TEST BİTTİ. CEVAPLARINIZI KONTROL EDİNİZ.'; test başında renkli test adı şeridi ve kalın yönerge kutusu. | 2026 g-38, g-40; 2018 g-35; 2019 g-41 | **bilinçli fark** – Bilinçli fark: Ferrum kendi kimliğini kullanır (DZ2–DZ6). | Kapsam dışı | Kısmen (test başı sayfası açılmadı) | doğru |

### Cevap ve test yapısı (ÖY-C)

| Kod | Kural | Kanıt | Ferrum | Uygulama | Doğrulandı | Denetçi |
|---|---|---|---|---|---|---|
| ÖY-C1 | Fen testinde (20 soru) harf dağılımı dengeli değil: en az 2, en çok 7. Dört yıl resmî anahtarı (80 soru): A 13, B 12, C 17, D 18, E 20. | Resmî cevap anahtarı kitapçığın son sayfasında: 2018 s42, 2019 s43, 2020 s44, 2026 s45 | **bilinçli fark (Ferrum daha sıkı)** – A1 daha sıkı (her harf %20 ± 2); havuz A 890, B 890, C 889, D 894, E 891 (önceki tarama). | – | Evet (resmî anahtar, 4 yıl); 2021 düşük güven | düzelt |
| ÖY-C2 | Fen ve Sosyal testlerinde aynı harf art arda en çok 2 kez gelir (2018–2026). Türkçe ve Temel Matematikte art arda 3 kez görülür (6 örnek). 3'ten uzun seri yok. | Resmî anahtar: 2018 Tür 26–28 EEE, Mat 31–33 CCC; 2019 Tür 13–15 BBB, Mat 6–8 BBB; 2020 Mat 25–27 EEE; 2026 Mat 19–21 EEE; Fen 2018 7–8 EE, 2020 11–12 CC, 2026 7–8 CC | **uyuyor** – A2 (en çok 2) Fen için ÖSYM ile uyumlu; Türkçe/Mat için ÖSYM'den sıkı. | – | Evet (resmî anahtar, 4 yıl) | düzelt |
| ÖY-C3 | Olumsuz kök oranı: Fen %5–15 (3/20 en çok); Türkçe 2026 yaklaşık %25; Sosyal 2026 yaklaşık %32. Sayım görüntüden ya da sözcük listesinden yapılmalı (metindeki __ işaretleri kökteki çizgileri yakalamıyor). | Fen metin taraması: 2018 3, 2019 1, 2020 3, 2026 3; 2026 g-39 S8, S16; 2020 g-41 S16 | **uyuyor** – Havuz sınırı %15, test %25; havuz %14,9 (önceki tarama). | – | Kısmen (Fen sayıldı; Türkçe/Sosyal yeniden sayılmadı) | doğru |
| ÖY-C4 | Öncüllü (I-II-III) pay Fen: 2018 %60, 2019 %30, 2020 %25, 2026 %50–55. | Fen 'Yalnız I' sayımı: 2018 12/20, 2019 6/20, 2020 5/20, 2026 10–11/20 | **belirsiz** – A4 testte en çok %40; havuz %30. ÖSYM 2026 bu sınırın üstünde. | (c) TYT benzeri deneme profili için ayrıca karar | Evet (sayım, 4 yıl); 2021 (%45) doğrulanamadı | doğru |
## 4. Cevap dağılımı (Fen Bilimleri, 20 soru, resmî anahtar)

Resmî cevap anahtarı kitapçıkların son sayfasında yer alır (2018 s42, 2019 s43, 2020 s44, 2026 s45; sağ sütun "FEN BİLİMLERİ TESTİ"). Aşağıdaki dağılım resmî anahtarla birebir uyuşur. 2021 kendi çözümdür, düşük güvenlidir ve toplama katılmadı.

| Yıl | A | B | C | D | E | En çok | En az | Art arda aynı harf (en uzun) |
|---|---|---|---|---|---|---|---|---|
| 2018 | 3 | 2 | 3 | 5 | 7 | E (7) | B (2) | 2 (4-5 D, 7-8 E, 17-18 E) |
| 2019 | 2 | 5 | 3 | 5 | 5 | B, D, E (5) | A (2) | 2 (4-5 E, 15-16 B) |
| 2020 | 4 | 2 | 6 | 3 | 5 | C (6) | B (2) | 2 (3-4 A, 5-6 D, 7-8 C, 11-12 C) |
| 2021* | 3 | 3 | 6 | 5 | 3 | C (6) | A, B, E (3) | 2 |
| 2026 | 4 | 3 | 5 | 5 | 3 | C, D (5) | B, E (3) | 2 (7-8 C) |
| **Toplam (2018–2020, 2026)** | **13** | **12** | **17** | **18** | **20** | | | Fen'de 3'lü seri yok |

Diğer testlerde 3'lü seri (resmî anahtar): 2018 Türkçe 26–28 EEE, Mat 31–33 CCC; 2019 Türkçe 13–15 BBB, Mat 6–8 BBB; 2020 Mat 25–27 EEE; 2026 Mat 19–21 EEE. Sosyal'de 3'lü seri yok.

Cevaplar (Fen): 2018 E C A D D B E E C A D E A D C B E E D E · 2019 C B D E E D A C E D B D B A B B E C D E · 2020 B E A A D D C C E A C C A B D E C E C E · 2021* E D C C B A D A C C B C E E A D B C D D · 2026 D B E A C D C C A C B D E D A D E B A C

## 5. Kök kalıpları (Fen, sıklık)

| Kalıp | 2018 | 2019 | 2020 | 2021* | 2026 |
|---|---|---|---|---|---|
| [öncüllü] … yargılarından / ifadelerinden hangileri doğrudur? | 4 | 4 | 4 | 4 | 2 |
| [öncüllü] … hangileri doğru olabilir? | – | – | – | – | 3 |
| [öncüllü] … hangileri kesinlikle doğrudur? | 1 | – | – | – | 1 |
| [öncüllü] başka ad + yüklem (niceliklerinden, olaylarından, yorumlarından, eylemlerinden, değişkenlerinden …) | 7 | 2 | 1 | 4 | 4 |
| … ilgili aşağıdaki ifadelerden / aşağıdakilerden hangisi doğrudur? | 1 | 1 | 3 | – | 1 |
| … ilgili aşağıdaki ifadelerden hangisi __yanlıştır__? | 1 | 1 | 2 | 3 | 2 |
| … aşağıdakilerin hangisinde doğru (olarak) verilmiştir? / eşleştirmelerinden hangisi doğrudur? | 1 | 2 | 2 | 4 | 3 |
| … aşağıdakilerden hangisi (gibi) olabilir? / hangisidir? / biridir? | 2 | 6 | 2 | 3 | 1 |
| … hangisi [olumsuz sözcük]? (yer almaz, karşılaşılmaz, beklenmez, olmadığı, yapılamaz) | 2 | – | 2 | – | 1 |
| Diğer (kaç mol, olasılığı kaçtır, nasıl değişir, hangi nicelik …) | 1 | 4 | 4 | 2 | 2 |
| **Toplam** | 20 | 20 | 20 | 20 | 20 |

2026 Türkçe/Sosyal/Matematik (105 soru, yaklaşık): "Buna göre … kaçtır?" 22, "Bu parçada … hangisidir?" 10, "Buna göre … hangisi(dir/olabilir/olamaz)?" 10, "Bu parçada numaralanmış …" 8, "… olduğuna göre …" 8, öncüllü "hangilerine …" 6, "ulaşılamaz" 5, "söylenebilir" 5. (Bu tablolar denetimde soru soru yeniden sayılmadı.)

## 6. Seçenek dizilimi (sıklık)

| Biçim | Ne zaman | Fen 2018 | 2019 | 2020 | 2021* | 2026 | 2026 Tür+Sos+Mat |
|---|---|---|---|---|---|---|---|
| 3+2 (D, E kaydırılmış) | Yalnız I / I ve II; kısa sıralama; 1 sözcük | 12 | 10 | 5 | 13 | 11 | 11 |
| Tek sütun (metin, aralarda ~1 boş satır) | Cümle, uzun öbek | 4 | 6 | 9 | 3 | 6 | 52 |
| Tek sütun tablo (altı çizili, normal başlık) | Çok bileşenli eşleştirme | 2 | 2 | 3 | 2 | 2 | – |
| 2+2+1 (E ortada) | 1–3 sözcüklük terim, isim öbeği, grafik | 2 | 1 | 2 | 2 | 1 | 4 |
| Tek satır 5'li | Roma rakamı, kısa sayı, tek harf | – | 1 | 1 | – | – | 38 |

## 7. Ferrum ile fark listesi (önem sırasıyla)

1. **Seçenek harfi kalın** (ÖY-S1) – havuz sayfası `app.html` (89 `.secenek .h`, 102 `table.iki td.h`; satırlar doğrulanmadı). Etki: bütün havuz.
2. **Öncül öncesi giriş normal basılıyor** (ÖY-K2, K1) – `app.html` `ks2` düz `<p>`; bir kısım soruda giriş `on` alanında.
3. **Olumsuz sözcük çizgisi** (ÖY-V1, V2) – işaretsiz olumsuz kökler var (önceki tarama 11); standart "yanlış" sözcüğünü tek başına olumsuz sayıyor, "yanlış kullanılmıştır" istisnası yazılı değil; yüklem dışı olumsuz sözcük ("olmadığı") kuralda yok.
4. **Tablo-seçenek başlığı kalın** (ÖY-T1) – `ferrum_dizgi.py` `.fs th{font-weight:bold}` (doğrulandı); `app.html` `table.iki th`.
5. **Görselli 5 seçenekte E sola dayalı** (ÖY-T4, S2) – `ferrum_dizgi.py` satır 219 `r4` 2×2 ızgara; ÖSYM'de 2+2+1, E ortada.
6. **Havuz sayfasında dizilim eksik** (ÖY-S2, S5) – 5'li tek satır, D–E kaydırmalı 3+2, 2+2+1 yok; seçenekte asılı girinti yok.
7. **Veri tablosu başlığı kalın, pembe zemin** (ÖY-T2) – 2026'da normal, başlık satırı krem (#FEF4DA). *Giderildi: başlık 1. tur, çerçeve 3. tur (K2, 14.12.2026).*
8. **Öbek öncül noktalaması** (ÖY-G3) – virgülsüz ve büyük harfle başlayan öbek öncüller (önceki tarama 97 / 65).
9. **Öncül girişi ve "Buna göre" noktalaması** (ÖY-G4, K4) – havuzda girişler virgüllü (2020 biçimi), 2026'da noktalamasız; 4 kökte "Buna göre,"; katalog örneklerinde virgüllü kullanım.
10. **Ortak parça kutusu** (ÖY-G6) – ÖSYM'de kalın (~2 pt) siyah çerçeve, "NN - NN." numara; Ferrum'da kutu biçimi belirsiz.

Bilinçli farklar (dokunulmaz): sayfa kimliği (ÖY-D3); harf dengesinin ÖSYM'den sıkı olması (ÖY-C1); Türkçe/Matematikte art arda 3'ü yasaklamak (ÖY-C2, Ferrum daha sıkı); öncüllü pay sınırı (ÖY-C4, ayrıca karar).

## 8. Uygulama planı

| Sıra | İş | Tür | Yöntem | Kural |
|---|---|---|---|---|
| 0 | Mac'te `app.html` satırlarını ve havuz sayılarını yeniden doğrula (11 kök, 97/65 öncül, 73 giriş, 4 "Buna göre,"); sonucu bu belgeye işle | – | grep + betik, yalnız okuma | tümü |
| 1 | `.secenek .h`, `table.iki td.h`, `table.iki th` → `font-weight:400` (altı çizgi kalır) | (a) | CSS | S1, T1 |
| 2 | `soruHTML`: `ks2` → kalın (`<p class="kok">`) | (a) | şablon | K1, K2 |
| 3 | Seçenekte asılı girinti: `.secenek>div{display:grid;grid-template-columns:auto 1fr}`; uzun seçenekler arasında ~1 satır | (a) | CSS | S5 |
| 4 | Dizilim sınıfları `s5`, `s32` (D–E kaydırmalı), `s221` (E ortada); `secenekler()` uzunluğa göre seçer | (a) | şablon + CSS | S2, S5 |
| 5 | Veri tablosu `th` normal, başlık zemini #FEF4DA | (a)(d) | CSS | T2 |
| 6 | `ferrum_dizgi.py`: `.fs th` normal; `r4`'te 5. seçenek ortalanır; ortak parça kutusu kalın çerçeve | (d) | kod | T1, T4, S2, G6 |
| 7 | `on` sonundaki girişi `ks2`ye taşı | (b) | betik → liste → onay | K2 |
| 8 | İşaretsiz olumsuz köklere `__…__` (V2 istisnası ayıklanarak) | (b) | betik → liste → onay | V1, V2 |
| 9 | Öbek öncüllere virgül; ilk harf küçük (özel ad/formül elle) | (b) | betik → liste → onay | G3 |
| 10 | "Buna göre," → "Buna göre"; öncül girişi sonundaki "," / ";" kaldırma kararı (2026 biçimi) | (b)(c) | betik, karar sonrası | K4, G4 |
| 11 | `Soru_Tipleri_Yazim_Standardi.md` 0.4 ve K1, `Tip_Katalogu.md` örnekleri ve soru-motoru skill'i: seçenek harfi normal; giriş kalın; olumsuzluk çizgisi + V2 istisnası; "kesinlikle" çizilmez; dört dizilim; öbek öncül noktalaması; kapanış listesi; yan cümle seçenekleri; Fen şekil etiketi; harf serisi kuralı | (c) | elle | S1, K2, V1–V4, S2, G3, K6, S4, T3, C2 |

Sıra 1–6 yalnız görünümü değiştirir, veriye dokunmaz; kullanıcının iki gözlemini (kalın harf, normal giriş) tek başına düzeltir. Sıra 7–10 için betik önce değişecek soruların listesini üretmeli, liste onaylanmadan yazmamalı.

## Uygulama sonucu (13–14.12.2026)

Esas: 2026 biçimi ("Buna göre" virgülsüz, öncül girişi noktalamasız). Veri sözleşmesi: öncüllü soruda `soruHTML` sırası `on` → `ks2` → `onc` → `ks`; `ks2` öncül öncesi giriş (kalın, noktalamasız), `ks` öncül sonrası kapanış (kalın); gövde (bağlam, veri, olay cümleleri) `on` alanındadır ve normal basılır.

**1. tur — havuz verisi** (rapor: `soru-havuzu/revizyon/osym-dizgi/v1/RAPOR.md`, `LISTE_OZET.md`; 1.696 kayıtlık liste elle onaylandı)

| Ölçü | Değer |
|---|---|
| Havuzdaki soru | 5.192 (yazımdan önce ve sonra aynı) |
| Öncüllü soru (`onc`) | 1.546 |
| `ks2`'siz öncüllü soru | 130 → 25 |
| T7 (ÖY-K2): giriş `on` sonundan `ks2`'ye taşındı | 105 kayıt (84'ünde `on` tümüyle girişti, silindi) |
| T10 (ÖY-K4, G4): "Buna göre," → "Buna göre", giriş sonundaki "," / ";" kaldırıldı | 1.497 kayıt |
| T8 (ÖY-V1, V2): olumsuzluk sözcüğü `__…__` | 19 kayıt |
| T9 (ÖY-G3): öbek öncül noktalaması / harf | 61 kayıt |
| Reddedilen | 13 (T7 1, T8 7, T9 5); atlanan 1 (T10, bağlı T7 reddedildiği için) |

Kalan 25 `ks2`'siz öncüllü sorunun 20'si ÖSYM'ye uygun (gövde ":" / "." ile biten tam cümle, kapanış büyük harfle ayrı cümle), 4'ünde giriş eksik ya da kopuk (`9-2-2/206`, `9-2-2/215`, `10-1-3/317`, `11-1-3/310`; elle bakılacak), 1'i reddedilen T7 (`9-1-2/202`). Ters yönde, çizilmemesi gerekebilecek 41 işaretli kök sözcüğü (`__yanlış__` 14, `__uygun değildir__` 10 …) listelendi; 1. turda dokunulmadı, 2. tur veri yazımında (T11) ele alındı.

**1. tur — araçlar:** havuz sayfası (`app.html`): seçenek harfi ve `table.iki` başlığı normal (S1, T1), `ks2` kalın (K1, K2), dizilim sınıfları `s5` / `s32` / `s221` / `s1` ve asılı girinti (S2, S5), veri tablosu başlığı normal ve #FEF4DA (T2). `ferrum_dizgi.py`: `.fs th` normal (T1), veri tablosu başlığı normal ve #FEF4DA (T2), `r4`'te 5. seçenek ortalı (T4, S2), bağlam yönergesi kalın siyah çerçeveli kutuda, "NN - NN." (G6), `ks2` alanı kalın (K2).

**2. tur (13.12.2026) — standartlar, kural matrisi, skill'ler (Prizma bulguları)**
- `Femily_Kural_Matrisi.json` / `.md`: 38 ÖY kuralı eklendi (üretici grafit; denetçi argon-denetim: K, G, V, S3, S4, S6, B; prizma: S1, S2, S5, T, D; titrasyon-denetim: C). Virgüllü girişi şart koşan FKY-31, DA-16, F93-14, FT7-3 (ve Tip1-Kök-2) virgülsüz yapıldı, not düşüldü.
- Bu belge: 5. satırdaki "işlendiği yerler" cümlesi gerçeğe uyduruldu; ÖY-G1 düzeltildi (öncül numarası sola hizalı, 2026 s41); bu bölüm eklendi.
- `Soru_Tipleri_Yazim_Standardi.md`: ÖY-G1 düzeltildi; "hatalıdır çizilmez" kesin kural olmaktan çıkarıldı (o tarihte kullanıcı kararı bekliyordu; 14.12.2026'da karar verildi: çizilir, bkz. 3. tur).
- Eski virgüllü / normal giriş örnekleri 2026 biçimine getirildi: `Soru_Sinifi_ve_Turu_Standardi.md`, `Test_Motoru_Katalogu.md`, `Test_Motoru_Taslak_Onay.md`, `Deneme_Katalogu.md`, `Deneme_Taslak_Onay.md`, `Konu_Motoru_Katalogu.md`, `Konu_Motoru_Taslak_Onay.md`, `Tip_Katalogu.md`.
- `araclar/dizgi_ornek_ogrenme.json`, `dizgi_ornek_beceri.json`: `gv` içindeki "<b>… ilgili,</b>" girişlerinden virgül kaldırıldı (4 yer).
- `Dizgi_Standardi.md`: §5 "Araç durumu" güncellendi; `c: 2` kuralı (5 seçenekli metin sorusunda 2+2+1, E ortada; `ferrum_dizgi.py` bu turda düzeltildi); JSON şemasına isteğe bağlı `ks2` alanı eklendi.
- `skill_derle.py --paket` ile skill kopyaları yenilendi.
- 2. turda açık kalanlar: "hatalıdır" çizgisi (3. turda karara bağlandı); `standart/izotop/` talimatlarındaki virgüllü "Buna göre," (kullanıcı dosyası, değiştirilmedi; hâlâ açık); `femily_matris/tum.tsv` yeni kuralları içermiyordu (3. turda yeniden üretildi).

**2. tur (14.12.2026) — havuz verisi** (rapor: `soru-havuzu/revizyon/osym-dizgi/v2/RAPOR2.md`; 105 kayıtlık liste elle onaylandı: 104 kabul, 1 red)

| Dönüşüm | Kural | Uygulanan |
|---|---|---|
| T14: `konular.json` dışındaki taslak konularda (10-6-1, 11-4-1, 9-3-5, 9-5-1) "Buna göre," virgülü ve giriş sonu noktalaması kaldırıldı (`ks2` 40, `ks` 4) | ÖY-K2, K4, G4 | 44 |
| T12: `ks2`'deki gövde cümleleri `on`'a taşındı (11 soruda `on` yeni, 4 soruda `ks2` silindi) | ÖY-K1 | 12 |
| T13: öncülden kopuk küçük harfli kapanış tam soru cümlesine çevrildi | ÖY-K1, K2 | 4 |
| T11: olumsuzluk çizgisi daraltıldı ya da hata bulma kalıbında kaldırıldı | ÖY-V1, V2, V4 | 43 |
| T15: `ks2` + `onc` + `ks` birlikte yeniden yazıldı (`10-2-3/330`) | ÖY-K1, K2 | 1 |
| **Toplam** | | **104** |

Reddedilen 1: `10-2-1/184` (T11) — "hangisi __yanlış__ olur?" ad-yüklemdir, ÖY-V1'e göre çizgi korundu. Havuzdaki soru sayısı 5.192 (değişmedi); liste dışında değişiklik yok; `derle.py` çıkış kodu 0. Elle bakılması önerilenler: `10-2-3/330` ("hatalıdır" çizgisi; K1 kararıyla 3. turda çizildi, T16), `9-1-5/531`, `10-2-1/165`.

**3. tur (14.12.2026) — kullanıcı kararları ve standartlar**
- K1 ("hatalıdır" çizilir) ve K2 (soru içi veri tablosu ince düz siyah çerçeve, köşesiz; öğretmen/künye tabloları Ferrum rengi) bu belgeye (ÖY-V1, V2, T2), `Soru_Tipleri_Yazim_Standardi.md` (0.4 ve hata bulma tipi), `Dizgi_Standardi.md` (§5) ve `Femily_Kural_Matrisi` (.json/.md) dosyalarına işlendi.
- `soru_tipleri.json`: virgüllü giriş ve kalıplar ("Buna göre,", "… ile ilgili,", "Buna göre, I. …") 2026 biçimine (virgülsüz) getirildi.
- `femily_matris/tum.tsv` ve `parca_*.tsv` matristen yeniden üretildi (ÖY kuralları dahil).
- Açık: `standart/izotop/` talimatlarındaki virgüllü "Buna göre," (kullanıcı dosyası); K2 araçta: `ferrum_dizgi.py` soru ve bağlam tablolarında (`:is(.q,.bt) table:is(.t,.ft):not(.cvt)`) 0,5 pt #000 düz çerçeve, köşe 0 (14.12.2026 sürümü; `.cvt` Ferrum renginde); `app.html` K2'ye göre değişti: `table.tb` .5pt düz #000, köşe 0, `border-collapse:collapse` (baskı görünümü de aynı); OYSS öğretmen anahtarı tabloları (`.oyss-anahtar table.tb`) K2 istisnası olarak Ferrum renginde (eski `table.tb` görünümü).
- 'hatalıdır' veri turu yapıldı (T16, K1): 3 kayıt `__hatalıdır__` oldu: `9-3-4/447`, `9-3-5/533`, `10-2-3/330` (`revizyon/osym-dizgi/v3/RAPOR3.md` §3). ÖY-T2 durumu: **uyuyor**.
