# Femily kural matrisi

Sürüm 1.2 · 14.12.2026 · 2226 kural (1.2: ÖY-V1, V2 'hatalıdır' çizilir; ÖY-T2 soru içi veri tablosu ince düz siyah çerçeve, köşesiz; TB1-a ÖY-T2'ye bağlandı, kırmızı/yuvarlak görünüm yalnız .cvt, öğretmen anahtarı ve künye tablolarında — kullanıcı kararları 14.12.2026. 1.1: `OSYM_Yazim_ve_Dizgi_Kurallari.md`'deki 38 ÖY kuralı eklendi; FKY-31, DA-16, F93-14, FT7-3, Tip1-Kök-2 ÖSYM 2026'ya göre virgülsüz). Kaynak: standart, katalog, motor SKILL.md, YONERGE, Bağlam Kuralları, AGENTS.md, proje notları ve kullanıcının Femily talimatı (`izotop/2026-12-13_Femily_talimati.md`, FT kodları). Çıkarım: 8 ajan dosyaları okudu, 8 eleştirmen eksikleri ekledi (1.759 → 2.139), tekrarlar ayıklandı, talimat kuralları eklendi.

**Kural:** her satırda üretici ≠ denetçi; denetçisiz kural yok. `kontrol`: betik (araçla), okuma, kor-cozum (cevapsız çözüm), kaynak-acma (sayfa açılarak). `ikinci: codex-kor` olan kurallarda Codex kör çözümü ikinci göz. Makine okunur: `Femily_Kural_Matrisi.json`, `femily_matris/tum.tsv`.

| Denetçi | Kural |
|---|---|
| Titrasyon-Denetim (ölçme) | 956 |
| Prizma (görsel ve baskı) | 380 |
| Rodyum (özgünlük ve kaynak) | 331 |
| Argon-Denetim (dil ve soru standardı) | 333 |
| Platin (bilimsel doğruluk; ikinci göz Codex) | 226 |

| Üretici | Kural |
|---|---|
| grafit | 733 |
| titrasyon | 388 |
| krom | 297 |
| femily | 180 |
| argon | 165 |
| karbon | 147 |
| kobalt | 138 |
| neon | 115 |
| izotop | 51 |
| katalizor | 6 |
| k3 | 4 |
| mol | 1 |
| rodyum | 1 |

**Kapsanmayan dosyalar:** Kitap_Motoru_Katalogu.md, Hat_*, Kademe_* (hat ve ilkokul/ortaokul kuralları kapsam dışı bırakıldı; bu işler Hat ve Kademe motorlarının kendi denetimiyle sürer). Kimya_Ogrenme_Ciktilari.md veri dosyasıdır (Kobalt okur).

## Titrasyon-Denetim (ölçme) — 956 kural

### AGENTS.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| AGENTS-11 | Soru yazmadan önce standart/Mufredat_ve_MEB_Mantigi.md okunur ve programın yasakladığı hesap (ör. KİM.10.1.9, 10.1.10) sorulmaz. | kobalt | okuma |
| AGENTS-12 | Kimya sorusunun bağlamı Bağlam Motoru'ndan (skills/baglam-motoru/SKILL.md) alınır. | grafit | okuma |
| AGENTS-21 | Her test test_denetle.py ile denetlenir. | titrasyon | betik |

### CLAUDE_PROJE_REHBERI.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| CPR-4 | Soru bankası soruları bilgiyi yeni duruma aktarmayı ve kavram yanılgılarını ölçer. | grafit | okuma |
| CPR-8 | KİM.10.1.9 için gaz yasası hesabı sorulmaz. | grafit | okuma |
| CPR-13 | Bölüm sonu değerlendirme sırası Konu Denemesi → Gelişim İzleme Sınavı → OYSS Hazırlık'tır. | titrasyon | okuma |

### Deneme_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| D-YKS | Kullanıcı kararı: 9–10. sınıf her denemesi TYT (kimya 7 soru), 11–12. sınıf her denemesi AYT (kimya 13 soru) dağılımındadır; konu denemesi ve GİS de bu blok uzunluğunu kullanır. | izotop | okuma |
| D-PROFIL | Süre profil oranıyla hesaplanır: TYT 7 soru 10 dk, AYT 13 soru 15 dk, OYSS 40 dk; TYT/AYT'de 4 yanlış 1 doğruyu götürür. | femily | okuma |
| D1 | Deneme soru sayısı profilden gelir ve değiştirilmez (7/13/tam sınav; OYSS'de senaryo toplamı); sığmazsa sayfa eklenir, öğretmen başka sayı isterse "öğretmen tercihi" diye belirtilir. | femily | okuma |
| D2 | Deneme süresi profil oranıyla hesaplanır ve öğretmen bölümünde (istenirse kapakta da) yazılır. | femily | okuma |
| D4 | Deneme türünün kapsam kuralına uyulur; kapsam dışı ÖÇ'den soru yazılmaz. | kobalt | okuma |
| D5 | 7'lik blokta bir ÖÇ en çok 1 soru (zorunlu hâlde 2), 13'lükte en çok 2 soru alır; konu denemesinde sınır yoktur ve aynı ÖÇ'nün farklı süreç bileşenleri sorulur. | titrasyon | okuma |
| D6 | Denemede A1–A10 geçerlidir; kitap genelinde harf %20±2, tek denemede her harf en az 1 kez, aynı harf en çok 2 kez (13'lükte 3) ve art arda aynı harf yoktur. | titrasyon | okuma |
| D7 | Deneme soru sırası müfredat sırasıdır (önceki konular önce, güncel konu sonra); tam denemede ÖSYM test sırası izlenir. | titrasyon | okuma |
| D8 | Deneme zorluğu 30/45/25'tir (Konu Tarama 0/40/60); ilk soru kolay ya da orta, son iki sorudan en az biri zordur. | titrasyon | okuma |
| D10 | Cevap anahtarı ve Soru–Tema–Konu–ÖÇ–FBAB–Tip–Zorluk–Cevap kazanım tablosu zorunludur ve yalnız öğretmen sayfasındadır; kapak ve optik form istenirse ayrı sayfadır. | femily | okuma |
| D11 | Bağlam paylaşan soru seti denemede en çok 1 tanedir (2 soru). | grafit | okuma |
| D12 | Deneme karnesinde profil kuralıyla net, ÖÇ bazında doğru/yanlış/boş ve "tekrar et" listesi bulunur. | katalizor | okuma |
| D13 | GİS ve YKS uyarlamalı denemelerde A8 (hesap ≥ %15) tek denemede değil kitap genelinde denetlenir. | titrasyon | okuma |
| DTUR1-1 | Konu denemesinde bütün sorular tek konudan gelir ve 7'lik blokta konunun her ÖÇ'si en az 1 kez sorulur; ÖÇ sayısı 7'yi aşarsa ÖÇ'ler kitaptaki denemelere dağıtılır. | kobalt | okuma |
| DTUR1-2 | Konu denemesinde sorular ÖÇ'lere eşit dağıtılır, artan soru süreç bileşeni çok olan ÖÇ'ye gider. | titrasyon | okuma |
| DTUR1-3 | Konu başına 2–4 deneme ve sonda konunun en zor sorularından (7; 11–12'de 13) 0/40/60 zorlukta "Konu Tarama" denemesi bulunur. | femily | okuma |
| DTUR2-1 | GİS dağılımı işlenen konuların YKS paylarının (tema saati × konu ÖÇ oranı) blok uzunluğuna orantılı ölçeklenmesidir; güncel konuya ayrıca ağırlık verilmez. | titrasyon | betik |
| DTUR2-2 | AYT GİS'inde 9–10 ön koşul havuzu sabit 2 soru alır, kalan 11 soru 11–12 konularına dağıtılır. | titrasyon | betik |
| DTUR2-3 | Yarım kalan konu işlenen ÖÇ oranıyla girer; paylar ders saati ağırlığıyla en büyük kalan yöntemine göre yuvarlanır, eşitlikte müfredatta önce gelen konu kazanır (dagilim.py). | titrasyon | betik |
| DTUR2-4 | Kitap genelinde paylar korunur: N × blok soru aynı yöntemle dağıtılıp denemelere döndürülür; payı 0,5 altındaki konu tek denemede 0 alabilir. | titrasyon | betik |
| DTUR2-5 | İlk GİS en az 2 konu ya da 5 ÖÇ (11. sınıfta 6) işlendikten sonra yapılır; bir konunun payı ÖÇ sayısını aşarsa ÖÇ başına en çok 2 soru verilir. | titrasyon | okuma |
| DTUR2-6 | GİS takvimi: GİS-1 1D-1Y öncesi, GİS-2 dönem sonu, GİS-3 2D-1Y öncesi, GİS-4 yıl sonu (10 ve 12'de tam TYT/AYT dağılımı, 9 ve 11'de yalnız işlenen konular). | femily | okuma |
| DTUR2-7 | GİS karnesi bir önceki GİS'e göre konu ve ÖÇ gelişimini gösterir. | katalizor | okuma |
| DTUR3-2 | OYSS kitapçığı her yazılı için ayrıdır ve tüm senaryoları içerir; soru sayısı senaryo toplamıyla aynıdır. | femily | okuma |
| DTUR3-3 | OYSS'de bir ÖÇ'ye 2–3 soru düşüyorsa sorular farklı Tip ve bağlamda yazılır (ör. biri görselli, biri neden/açıklama). | grafit | okuma |
| DTUR3-4 | OYSS soruları Sınıf5 kurallarıyla yazılır: ÖÇ–Soru–Beceri tablosu, puanlama anahtarı, 100 puan ve kısmi puan ölçütü. | grafit | okuma |
| DTUR4-1 | ÖSYM denemesi dağılımı §1b ile birebir aynıdır; branş denemesinde yalnız kimya bölümü (TYT 7 / AYT 13) verilir. | titrasyon | okuma |
| DTUR4-2 | ÖSYM denemesi kapsamı 9–11. sınıfta o tarihe kadar işlenen ÖÇ'ler (dagilim.py), 12. sınıf ve mezunda tam müfredattır. | kobalt | betik |
| DTUR4-3 | TYT kimya şablonu K2·K3·K4·K6·K7·K8·K9'dan 1'er soru, AYT şablonu ön koşul 2·A1·A2·A3·A4·A6 1·A8 2·A9 1·A10 2·A11 1'dir; K1, K5, A5, A7 rotasyonla girer. | titrasyon | okuma |

### Deneme_Taslak_Onay.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DTür1 | Konu Denemesinin bütün soruları tek konudan gelir ve 7'lik blokta konunun her ÖÇ'si en az 1 kez sorulur; ÖÇ sayısı 7'yi aşarsa ÖÇ'ler kitaptaki denemelere dağıtılır. | titrasyon | betik |
| DTO-1 | Konu denemesinde soru payı ÖÇ ders saati ağırlığıyla belirlenir; kitapta konu başına 2–4 deneme ve sonda konunun en zor 7 sorusundan Konu Tarama bulunur. | titrasyon | okuma |
| DTür2 | GİS o ana kadar işlenen bütün konuların (önceki sınıflar dahil) YKS paylarını blok uzunluğuna orantılı ölçekler; güncel konuya ek ağırlık verilmez. | titrasyon | betik |
| DTO-2 | Konu ağırlığı tema ders saati × (konunun ÖÇ sayısı / temanın ÖÇ sayısı) ile hesaplanır. | titrasyon | betik |
| DTO-3 | AYT GİS'inde 9–10 ön koşul havuzu sabit 2 soru alır, kalan 11 soru 11–12 konularına dağıtılır. | titrasyon | betik |
| DTO-4 | Yarım kalan konu işlenen ÖÇ oranıyla girer ve paylar en büyük kalan yöntemiyle tam sayıya yuvarlanır. | titrasyon | betik |
| DTO-5 | Payı 0,5'in altındaki konu tek denemede 0 alabilir; kitap genelinde paylar korunur ve denemelere döndürülerek yerleştirilir. | titrasyon | betik |
| DTO-6 | İlk GİS en az 2 konu ya da 5 ÖÇ işlendikten sonra yapılır. | titrasyon | okuma |
| DTO-7 | GİS takvimi GİS-1 1D-1Y öncesi, GİS-2 dönem sonu, GİS-3 2D-1Y öncesi, GİS-4 yıl sonu (tam TYT/AYT dağılımı) şeklindedir. | titrasyon | okuma |
| DTO-8 | GİS karnesi bir önceki GİS'e göre konu ve ÖÇ gelişimini gösterir. | katalizor | okuma |
| DTO-9 | GİS'te hesap oranı tek denemede değil kitap genelinde denetlenir (test_denetle.py --mod gis). | titrasyon | betik |
| DTür3 | OYSS Hazırlık MEB'in o yıl yayımladığı konu-soru dağılım tablosuna dayanır ve her senaryo için bir prova yazılı yazılır. | kobalt | kaynak-acma |
| DTO-10 | OYSS kitapçığı her yazılı (1D-1Y, 1D-2Y, 2D-1Y, 2D-2Y) için ayrı hazırlanır ve tüm senaryoları içerir. | titrasyon | okuma |
| DTO-11 | OYSS provasının soru sayısı senaryodaki toplamla aynıdır; bir ÖÇ'ye 2–3 soru düşerse sorular farklı Tip ve bağlamda yazılır. | grafit | okuma |
| DTO-12 | OYSS soruları Sınıf5 kurallarıyla ÖÇ–Soru–Beceri tablosu, puanlama anahtarı, 100 puan ve kısmi puan ölçütüyle yazılır. | grafit | okuma |
| DTO-13 | 12. sınıf OYSS tablosundaki eski program kazanım kodları aynen kullanılır (FerrumOne notundaki '12. sınıf OYSS kapsamında değil' hükmüyle çelişir). | kobalt | kaynak-acma |
| DTür4 | ÖSYM denemesinin dağılımı TYT 120 soru/165 dk (kimya 7), AYT 160 soru/180 dk (kimya 13) ile birebir aynıdır; branş denemesinde yalnız ilgili bölüm verilir. | titrasyon | okuma |
| DTO-14 | ÖSYM denemesi kapsamı 9–10. sınıfta o tarihe kadar işlenen ÖÇ'ler, 12. sınıf ve mezunda tam müfredattır. | titrasyon | okuma |
| DTO-15 | TYT kimya şablonu K2, K3, K4, K6, K7, K8, K9'dan birer sorudur; K1 ve K5 kitap içi rotasyonla girer. | titrasyon | betik |
| DTO-16 | AYT kimya şablonu ön koşul 2, A1 1, A2 1, A3 1, A4 1, A6 1, A8 2, A9 1, A10 2, A11 1'dir; A5 ve A7 rotasyonla girer. | titrasyon | betik |
| DTO-18 | 9–10. sınıfın her denemesi TYT, 11–12. sınıfın her denemesi AYT dağılımındadır; konu denemesi ve GİS kimyada 7 (9–10) ya da 13 (11–12) soruluk blok kullanır. | titrasyon | betik |
| DTO-19 | P-TYT bloğu 7 soru/10 dk, P-AYT bloğu 13 soru/15 dk, 5 seçenekli ve 4 yanlış 1 doğruyu götürür kuralıyla netlenir. | titrasyon | betik |
| DTO-20 | P-OYSS yazılısı MEB senaryosuna göre 5–9 soru, 100 puan, açık uçlu ya da karma ve 40 dakikadır. | titrasyon | okuma |
| D1 | Deneme soru sayısı profilden gelir ve değiştirilmez (7 / 13 / tam sınav; OYSS'de senaryo toplamı). | titrasyon | betik |
| D3 | TYT/AYT denemesinde 5 seçenek bulunur; OYSS'de seçenek yoktur. | titrasyon | betik |
| D4 | Deneme türünün kapsam kuralı dışındaki ÖÇ'den soru yazılmaz. | titrasyon | betik |
| D5 | 7'lik blokta bir ÖÇ en çok 1 (zorunlu hâlde 2), 13'lükte en çok 2 soruyla sorulur. | titrasyon | betik |
| D6 | Denemede A1–A10 geçerlidir; kitap genelinde harf dengesi %20±2, tek denemede her harf en az 1, aynı harf en çok 2 (13'lükte 3) kez ve art arda aynı harf yoktur. | titrasyon | betik |
| D7 | Deneme sorusu sırası müfredat sırasıdır: önceki konular önce, güncel konu sonra; tam denemede ÖSYM test sırası. | titrasyon | okuma |
| D8 | Deneme zorluğu 30/45/25'tir; ilk soru kolay ya da orta, son iki sorudan en az biri zordur. | titrasyon | betik |
| D11 | Denemede bağlam paylaşan en çok 1 set (2 soru) bulunur. | titrasyon | betik |
| D12 | Deneme karnesi profil kuralıyla neti, ÖÇ bazında doğru/yanlış/boşu ve 'tekrar et' listesini verir. | katalizor | okuma |
| DTO-22 | Konu denemesinde konunun ÖÇ sayısı 7'yi aşarsa ÖÇ'ler kitaptaki denemelere dağıtılır. | titrasyon | betik |
| DTO-23 | GİS'te güncel konuya YKS payının dışında ayrıca ağırlık verilmez. | titrasyon | betik |
| DTO-24 | GİS'te bir konunun payı ÖÇ sayısını aşarsa ÖÇ başına en çok 2 soru verilir. | titrasyon | betik |
| DTO-25 | AYT ön koşul havuzu 9–10. sınıfın Gazlar, Çözeltiler ve Orbital/Periyodik konularından oluşur. | titrasyon | okuma |
| DTO-26 | ÖSYM branş denemesinde yalnız ilgili bölüm verilir (kimya TYT 7, AYT 13). | titrasyon | okuma |
| DTO-29 | Konu denemesi/GİS kitapçığı, profil blok uzunluğundaki denemelerin art arda dizilmesiyle kurulur. | titrasyon | okuma |

### Denetim_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| S5 | Çözene konunun kartı ve ders notu da verilir; öğretilmemiş bilgi isteyen soru basılmaz, havuzda kalır. | kobalt | kor-cozum + codex |
| DK-K1 | Soruda kesin tek doğru bulunur; doğrusu olmayan ya da iki doğrusu olan soru basılmaz. | grafit | kor-cozum + codex |
| DK-K4 | Öncül ve seçeneklerde sözü edilen an (başta/sonda) ve kap açıkça belirtilir; belirsiz an ya da kap bırakılmaz. | grafit | okuma |
| DK-K6 | Programın hesap istemediği konuda hesap yaptıran ya da kapsam dışı bilgi isteyen soru basılmaz. | kobalt | okuma |
| DK-M1 | Her soruda birbirinden farklı beş seçenek bulunur. | grafit | betik |
| DK-M2 | Her sorunun cevap harfi geçerli bir seçenek harfidir. | titrasyon | betik |
| DK-M7 | Soru, programın yasakladığı hesabı istemez. | kobalt | betik |

### Dizgi_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DZ10-b | Testte sayfa dengesi için soru sayısı en çok 1–2 değişebilir; değişirse A1–A10 yeniden denetlenir. | femily | betik |
| JSON-14 | Her soru kaydında cevap, c, tip, zorluk, uyaran, onculu, olumsuz, hesap ve oc alanları doldurulur. | grafit | betik |
| JSON-20 | Dağılım tablosunun dolması için sorularda tema, konu, oc, beceri, sinif, tip ve zorluk alanları yazılır. | kobalt | betik |

### Etkinlik_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| EK-0 | Her etkinlik onaylı (06.12.2026) Etkinlik Sınıfı (ESınıf1–6), Etkinlik Tipi (ETip1–11) ve çalışma biçimi (Bireysel/Grup/Deney) eksenleriyle etiketlenir. | kobalt | okuma |
| EK-O1 | Etkinlik ÖÇ kapsamının dışına çıkmaz. | kobalt | okuma |
| EK-A1b | Künyedeki Amaç bir ÖÇ süreç bileşeni cümlesidir; ESınıf1'de öğrenci kâğıdına terimsiz amaç yazılır, ÖÇ cümlesi öğretmen sürümünde durur. | kobalt | okuma |
| EK-A2 | Her etkinlikte ÖÇ kodu ve FBAB/KB kodu zorunludur. | kobalt | okuma |
| EK-A7 | ESınıf4, ESınıf5 ve ESınıf6 etkinliklerinde ölçme aracı zorunludur ve dereceli puanlama 3 düzeylidir. | neon | okuma |
| EK-A7b | Öz ve akran değerlendirme formu ESınıf5b'de, öz değerlendirme ESınıf6'da zorunludur. | neon | okuma |
| ESınıf1-1 | ESınıf1 etkinliği tek ÖÇ'ye dayanır; yalnız ön bilgi kullanılabilir. | kobalt | okuma |
| ESınıf1-1b | ESınıf1'de henüz öğretilmemiş konu terimi (ör. 'Charles yasası') sorulmaz ve metinde geçmez. | neon | okuma |
| ESınıf1-4 | ESınıf1 görevleri 2–4 maddedir ve gözlem, tahmin, gerekçe (isteğe bağlı günlük örnek) sırasını izler. | neon | okuma |
| ESınıf1-5 | ESınıf1 yanıt alanı 'Tahminim / Gerekçem / Konu sonunda: Doğru muydu? / Düzeltmem' sütunlu tahmin tablosudur ve konu sonunda doldurulan geri dönüş adımı zorunludur. | neon | okuma |
| ESınıf1-6 | ESınıf1 etkinliği puanlanmaz; her gerekçeli tahmin kabul edilir. | neon | okuma |
| ESınıf1-8 | ESınıf1'de yalnız ETip7a (varsayılan), ETip2a, ETip4a ve ETip10b kullanılır. | neon | okuma |
| ESınıf2-1 | ESınıf2 görevleri tek ÖÇ'nün süreç bileşenlerini sırasıyla izler ve her görevin başında bileşen harfi yazılır. | kobalt | okuma |
| ESınıf2-2 | ESınıf2 akışı ÖÇ becerisine göre kurulur: tümevarımda veri→örüntü→kural→sınama, tümdengelimde kural→uygulama→sonuç→tutarlılık, veriye dayalı tahminde veri→grafik/tablo→eğilim→tahmin. | neon | okuma |
| ESınıf2-3b | ESınıf2'de kural ya da kavram tanımı metinde yazılmaz (yalnız tümdengelimde kural baştan verilir). | neon | okuma |
| ESınıf2-4 | ESınıf2'de tablo kullanılıyorsa ilk satır çözülmüş verilir. | neon | okuma |
| ESınıf2-5 | ESınıf2'de genelleme öğrencinin kendi cümlesiyle yazdırılır; boşluk doldurmayla verilmez. | neon | okuma |
| ESınıf2-6 | ESınıf2'de kural tabloda olmayan en az 2 yeni örnekte sınanır (sınama görevi zorunlu). | neon | okuma |
| ESınıf2-6b | Programın hesap istemediği ÖÇ'de sınama hesapla değil artar/azalır biçiminde yapılır. | kobalt | okuma |
| ESınıf2-8 | ESınıf2 grup çalışmasında önce bireysel yanıt, sonra grup uzlaşısı istenir. | neon | okuma |
| ESınıf2-9 | ESınıf2'de puanlama istenirse örüntüyü bulma, genellemeyi yazma ve sınama ölçütlü 3 düzeyli kısa ölçüt kullanılır. | neon | okuma |
| ESınıf2-11 | ESınıf2'de yalnız ETip5a (varsayılan), ETip5c, ETip6a, ETip7a, ETip4b ve ETip11a kullanılır. | neon | okuma |
| ESınıf3-1 | ESınıf3 tek ÖÇ'ye dayanır, yalnız işlenmiş bilgi kullanır ve yeni bilgi vermez. | kobalt | okuma |
| ESınıf3-3 | ESınıf3'te 2–3 görev bulunur, her biri farklı ETip'tir ve aynı tip art arda gelmez. | neon | okuma |
| ESınıf3-4 | ESınıf3'te en az bir görev açıklama, gerekçe ya da yanılgı düzeltme ister. | neon | okuma |
| ESınıf3-7a | ESınıf3 boşluk doldurma görevi 5–8 maddedir; havuzda boşluk sayısından 2 fazla öğe bulunur ve her öğe bir kez kullanılır. | neon | okuma |
| ESınıf3-7b | ESınıf3 Doğru/Yanlış görevi 5–8 maddedir ve doğru maddeler %40–60'tır. | titrasyon | okuma |
| ESınıf3-7c | ESınıf3 dallanmış ağacı 3 yargı/4 çıkış ya da 7 yargı/8 çıkıştır; eşleştirme 4–6 madde ve 1 fazla seçenek, ✓ matrisi 4–6 satırdır. | neon | okuma |
| ESınıf3-8 | ESınıf3'te her yanlış madde bilinen bir kavram yanılgısına dayanır. | titrasyon | okuma |
| ESınıf3-9 | ESınıf3 madde başına 1 puanla puanlanır ve cevap anahtarı verilir. | neon | okuma |
| ESınıf3-11 | ESınıf3'te yalnız ETip1, ETip2, ETip3, ETip4, ETip5b, ETip6, ETip7a, ETip9 ve ETip11 kullanılır. | neon | okuma |
| ESınıf4-1 | ESınıf4'te ÖÇ deney tasarlama, araştırma planlama ya da hipotez kurmayı istiyorsa (veya öğretmen isterse) hipotez ve değişkenleri öğrenci yazar, öteki ÖÇ'lerde hazır verilir; işlem basamakları her ÖÇ'de hazır verilir. | kobalt | okuma |
| ESınıf4-2d | ESınıf4 hazırlık bölümünde hipotez ile bağımsız, bağımlı ve kontrol değişkenleri belirtilir. | neon | okuma |
| ESınıf4-2g | ESınıf4 sonuç soruları gözlem → tanecik düzeyinde açıklama → değişken değiştirme ('… olsaydı') → günlük hayata aktarma sırasını izler. | neon | okuma |
| ESınıf4-4 | ESınıf4'te malzeme yoksa aynı veriyi sağlayan video, simülasyon ya da hazır veri seti alternatif yolu zorunlu olarak verilir. | neon | okuma |
| ESınıf4-5 | ESınıf4'te tasarım/plan, veri toplama-kaydetme, basamak uygulama, sonuca ulaşma ve günlük hayata aktarmadan 4–5 ölçütlü, 3 düzeyli (1–2–3) dereceli puanlama anahtarı bulunur ve puan toplam/en yüksek × 100 ile hesaplanır. | neon | okuma |
| ESınıf4-7 | ESınıf4'te yalnız ETip8 (varsayılan), ETip5b, ETip6a, ETip7c ve ETip11b kullanılır. | neon | okuma |
| ESınıf5a-1 | ESınıf5a 1–2+ ÖÇ kapsar ve başka disiplin bilgisi (sağlık, ekonomi, çevre) yalnız kart ya da metin verisi olarak verilir. | kobalt | okuma |
| ESınıf5a-4 | ESınıf5a görev akışı veri çıkarma → ölçüt belirleme → seçenekleri sınama → iddia–kanıt–gerekçe şablonuyla karar → kararın sınırı sırasını izler. | neon | okuma |
| ESınıf5a-4b | ESınıf5a'daki hesap ya da veri çıkarma adımı ÖÇ'yü ölçer. | kobalt | okuma |
| ESınıf5a-7 | ESınıf5a'da veri çıkarma/hesap, ölçüt kullanımı, karar–gerekçe tutarlılığı ve sınır değerlendirmesi ölçütlü 3 düzeyli dereceli puanlama zorunludur. | neon | okuma |
| ESınıf5a-8 | ESınıf5a 30–40 dakikalıktır ve yalnız ETip7b (varsayılan), ETip5b, ETip10a, ETip10b ve ETip4a kullanır. | neon | okuma |
| ESınıf5b-1 | ESınıf5b'de ÖÇ'nün bütün süreç bileşenleri sırasıyla aşamalara dönüştürülür ve her aşamanın teslim tarihi vardır. | kobalt | okuma |
| ESınıf5b-3 | ESınıf5b ürün ölçütleri (boyut ya da süre, içermesi gerekenler, kaynak gösterme) önceden verilir. | neon | okuma |
| ESınıf5b-6 | ESınıf5b'de 5 ölçüt × 3 düzey dereceli puanlama, öz değerlendirme formu ve MEB yapısında akran değerlendirme formu bulunur. | neon | okuma |
| ESınıf5b-7 | ESınıf5b grup çalışmasında görev dağılımı tablosu bulunur ve yalnız ETip10c (varsayılan), ETip4a, ETip7a kullanılır. | neon | okuma |
| ESınıf6-1 | ESınıf6'da bölüm/temanın her ÖÇ'si en az bir görevde yer alır ve görevlerin başında ÖÇ kodu yazılır. | kobalt | okuma |
| ESınıf6-2 | ESınıf6 3–5 görevi sabit sırada içerir: bağlantı (ETip1c) → tanılama (ETip2b/2c) → birleştirici → öz değerlendirme → çıkış bileti. | neon | okuma |
| ESınıf6-2b | ESınıf6 birleştirici görevi en az iki ÖÇ'yü aynı örnekte kullanır. | neon | okuma |
| ESınıf6-2c | ESınıf6 öz değerlendirmesi her ÖÇ için 'Yapabiliyorum / Kısmen / Henüz değil' ve kanıt görev numarası içerir; çıkış bileti 1–2 cümlelik 'en çok karıştırdığım kavram ve nedeni'dir. | neon | okuma |
| ESınıf6-4 | ESınıf6'da görev 1–3 için madde puanlı cevap anahtarı, görev 4 için öz değerlendirme tablosu ve öğretmen sürümünde her yanlışın hangi ÖÇ'ye yönlendirdiğini gösteren telafi rehberi bulunur. | neon | okuma |
| ESınıf6-5 | ESınıf6 D/Y maddelerinde doğrular %40–60'tır ve her yanlış bir yanılgıya dayanır. | titrasyon | okuma |
| ESınıf6-6 | ESınıf6'da yalnız ETip1c, ETip2b, ETip2c, ETip3, ETip5b, ETip7a ve isteğe bağlı ETip9 kullanılır. | neon | okuma |
| ETip1a | Havuzlu boşluk doldurmada havuz boşluk sayısından 2 fazla, aynı kategoriden öğe içerir, her öğe bir kez kullanılır ve çeldiriciler karıştırılan kavramlardır. | titrasyon | okuma |
| ETip1b | Havuzsuz boşluk doldurmada yalnız tek kelimelik ve tek doğru cevaplı boşluk bırakılır; kabul edilebilir eş anlamlılar öğretmen sürümünde yazılır. | neon | okuma |
| ETip1-O1 | Boşluk anahtar kavramdır; bağlaç ya da sıradan sözcük boşaltılmaz. | neon | okuma |
| ETip1-O3 | ESınıf2'de kuralın kendisi boşluk doldurmayla verilmez. | neon | okuma |
| ETip2a | D/Y listesi 5–8 maddedir ve doğru maddeler %40–60'tır. | titrasyon | okuma |
| ETip2b | Yanlışı düzeltte yanlış maddede yalnız altı çizili kısım değişir, doğru maddede de cevabı ele vermeyen bir sözcük altı çizilir ve düzeltme sütunu bulunur. | titrasyon | okuma |
| ETip2c | Dallanmış ağaç 3 yargı/4 çıkış ya da 7 yargı/8 çıkıştır, tek doğru çıkışı vardır, çıkışlar soldan sağa numaralıdır ve yargılar birbirine ipucu vermez. | titrasyon | okuma |
| ETip2-O1 | Her D/Y maddesi tek yargı içerir; 'her zaman / asla / bütün' gibi ipucu sözcükler yalnız yargının özüyse kullanılır. | argon | okuma |
| ETip2-O2 | D/Y'de yanlış maddeler yanılgıya dayanır. | titrasyon | okuma |
| ETip3-O1 | Eşleştirmede sol listede 4–6 öğe, sağ listede 1 fazla öğe bulunur, listeler homojendir ve eşleşme yönergede aksi yazılmadıkça birebirdir. | titrasyon | okuma |
| ETip4a | ✓ matrisi 4–6 satır ve 2–4 sütundur; bir satırda birden çok ✓ olabiliyorsa bu yönergede yazılır. | neon | okuma |
| ETip4b | Görsel kartla gruplamada 6–8 kart ve 2–3 grup bulunur, her grupta en az 2 kart olur. | neon | okuma |
| ETip4c | Venn/kutu sınıflandırmasında iki ya da üç küme bulunur ve kesişim dahil her bölgede en az 1 öğe olur. | neon | okuma |
| ETip4-O1 | Sınıflandırma ölçütü yönergede açık yazılır; yalnız ESınıf2'de ölçütü öğrenci bulur. | neon | okuma |
| ETip5a | Örnek satırlı tablo 4–7 satırdır ve ilk satırı çözülmüş verilir. | neon | okuma |
| ETip7c | Deney düzeneği soruları etiketli düzenekle verilir ve gözlem → açıklama/denklem → değişken değiştirme sırasını izler. | krom | okuma |
| ETip8b | Grup deneyi 3–4 kişiliktir ve görev dağılımı (uygulayıcı, kayıtçı, zaman tutucu, güvenlik sorumlusu) yazılır. | neon | okuma |
| ETip9a | Bulmaca 8–12 kelimedir ve ipuçları tanım ezberi değil işlev ya da özellik sorar. | neon | okuma |
| ETip9b | Şifre/kod oyununda her hane bir maddenin cevabıdır, tek doğru kombinasyon vardır ve yanlış seçenekler tipik hatalardan üretilir. | titrasyon | okuma |
| ETip9c | Etaplı oyun 3 etap ve her etapta 3 kutudan oluşur; doğru kutu numaraları birleşip bir sayı oluşturur. | neon | okuma |
| ETip9d | Kelime avı en çok 10 terim içerir ve yalnız ESınıf3 mini biçiminde kullanılır. | neon | okuma |
| ETip9-O1 | Oyun öğrenme hedefinin önüne geçmez ve bir etkinlikte en çok 1 oyun görevi bulunur. | neon | okuma |
| ETip10a | Grup tartışması sorusu açık uçlu ve kimyaya dayalıdır ve grup uzlaşısı yazılır. | neon | okuma |
| ETip11b | İşlem basamağı sıralaması 5–7 basamaklıdır, tek doğru sırası vardır ve güvenlik ya da kontrol basamağı içerir. | neon | okuma |
| ESınıf1-5b | ESınıf1 tahmin tablosunun son iki sütunu (Doğru muydu? / Düzeltmem) konu bitince doldurulur ve bu geri dönüş adımı zorunludur. | neon | okuma |
| ESınıf1-7b | ESınıf1 öğretmen sürümünde geri dönüş anının konudaki yeri yazılır. | neon | okuma |
| ESınıf3-10 | ESınıf3 etkinliğinde çoktan seçmeli/test sorusu ve yeni bilgi bulunmaz. | neon | okuma |
| ESınıf4-1b | ESınıf4'te işlem basamakları her ÖÇ'de hazır verilir; öğrenciye yazdırılmaz. | neon | okuma |
| ESınıf4-5b | ESınıf4 dereceli puanlamasında düzeyler Geliştirilmeli 1, Kısmen yeterli 2, Yeterli 3 olarak adlandırılır ve puan toplam/en yüksek × 100 ile hesaplanır. | titrasyon | okuma |
| ESınıf6-2d | ESınıf6'nın son görevi 'En çok karıştırdığım kavram ve nedeni' biçiminde 1–2 cümlelik çıkış biletidir. | neon | okuma |
| ETip1a-2 | Havuzlu boşluk doldurmada havuzdaki fazla öğeler (çeldiriciler) öğrencinin karıştırdığı kavramlardan seçilir. | titrasyon | okuma |
| ETip2-O3 | Dallanmış ağaçta (ETip2c) yargılar birbirine ipucu vermez. | titrasyon | okuma |

### Gorsel_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| PT-6 | Grup ve periyot etiketleri yalnız soru metni bunlara atıf yaptığında kullanılır. | krom | okuma |
| TABAN-12 | Bağlam görseli yalnız metni yineleyen resim olamaz. | krom | okuma |
| GR5-b | Grafiğe cevabı doğrudan veren işaret konmaz. | krom | okuma |
| TB7 | Tabloya sorunun kullanmadığı satır ve sütun konmaz; çeldirici için gerekli veri tabloda kalır. | grafit | okuma |

### Konu_Motoru_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KONU-8 | "Bağlam kur" isteğinde kısa gerçek hayat metni, tek görsel ya da grafik ve farklı türde 2–3 soru verilir. | grafit | okuma |
| KONU-9 | Doldurma tablosu az satırlıdır, satırları karşılaştırma yaptırır ve hiçbir hücresi cevabı vermez. | grafit | okuma |
| KONU-12 | HATIRLA yalnız gerekirse girer, en çok 3 maddedir, bilgiyi doğrudan verir, yeni konu öğretmez ve ardından ÖĞREN etiketiyle konuya dönülür. | karbon | okuma |
| KONU-17 | UYGULA bilginin hemen ardından gelir: önce boş tablo, eşleştirme ya da D/Y, sonra beş seçenekli veya öncüllü soru; sayısını sayfadaki boşluk belirler. | grafit | okuma |
| KONU-18 | BAĞLAM KUR her blokta değil 2–4 sayfada bir gelir; tek görsel ya da kısa metin ve 2–3 soru içerir. | grafit | okuma |
| KM1 | Kapsam MEB kitabıdır; programın "girilmez" dediği hesap ve kavram yazılmaz, gereken ortaokul bilgisi HATIRLA'ya girer. | kobalt | okuma |
| KM3 | Öğretilmemiş kavram soruda, bağlamda ve görselde geçmez; aynı tanım iki kez verilmez. | karbon | okuma |
| KM8-a | Konu içi sorular tek kavramdan iki kavrama gider; sayılar kolay, maddeler gerçektir. | grafit | okuma |
| UYG-1 | UYGULA sırası boş tablo, eşleştirme, D/Y, artar–azalır–değişmez, veriden grafik, hesap kutusu, beş seçenekli, öncüllü biçimindedir. | grafit | okuma |
| UYG-2 | UYGULA zorluğu tek kavram, iki kavram, özel durum sırasıyla artar. | titrasyon | okuma |
| UYG-3 | Tablo ve grafik kalıplarında öğrenci hücreleri ve eğri boş bırakılır; "sadece tablo" denirse başka bir şey yazılmaz. | grafit | okuma |
| UYG-6 | Öncüllü soruda öncüllerden biri tanım, biri görselin ya da olayın yorumu, biri yaygın yanılgıdır. | grafit | okuma |
| UYG-8 | Seçenekli soruda beş seçenek (A–E) ve tek doğru cevap bulunur; aynı seçenek iki kez ya da "hepsi/hiçbiri" seçeneği olmaz. | grafit | betik |
| UYG-9 | Seçenekler kısa ve birbirine yakın uzunluktadır. | titrasyon | okuma |
| UYG-10 | Konu içi doğru cevaplar A–E'ye dengeli dağılır. | titrasyon | okuma |
| UYG-12 | Öğretim tablosunda yazan bilgi soruda geri sorulmaz, kullandırılır. | grafit | okuma |
| BK-2 | BAĞLAM KUR tek ana görsel, grafik ya da kısa metin ve 2–3 soru içerir; altı soru yalnız istenince yazılır. | grafit | okuma |
| BK-3 | BAĞLAM KUR işlenen sayfaları kapsar. | grafit | okuma |
| BK-4 | BAĞLAM KUR olayı günlük hayatta kalır, okul deneyine dönmez. | grafit | okuma |
| BK-6 | Bağlam soruları birbirinin cevabını vermez. | grafit | okuma |
| BK-7 | Kullanıcı grafik ya da görsel verdiyse bütün bağlam soruları onun verisinden çıkar. | grafit | okuma |
| BK-8 | Bağlam soruları olayın kendi nesnesinde kalır; bağlama ilgisiz düzenek (ör. patlamış mısıra pistonlu kap) girmez. | grafit | okuma |
| GORSEL-3 | Öğretilmemiş kavram görselde de geçmez. | krom | okuma |
| KARAR-1 | Kullanıcı kararı: bağlam sorusu 2–3 tanedir, altı soru yalnız istenince yazılır. | izotop | okuma |
| KARAR-5 | Kullanıcı kararı: gaz yasalarında sayısal hesap tablosu değil işlemsiz yorum kullanılır. | izotop | okuma |
| KARAR-6 | Kullanıcı kararı: bilgi miktarı kısa tutulur ancak temel kavram eksik kalmaz. | izotop | okuma |
| SIRA-2 | Konunun içindeki sıra MEB kitabının sırasıdır; sonraki anlatımda gereken kavram başa alınır. | kobalt | kaynak-acma |

### Konu_Motoru_Taslak_Onay.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KMT-9 | UYGULA bilginin hemen ardından gelir: önce boş tablo, eşleştirme ya da D/Y, sonra beş seçenekli veya öncüllü soru. | grafit | okuma |
| KMT-10 | BAĞLAM KUR 2–4 sayfada bir gelir ve tek görsel ya da kısa metin üzerine 2–3 soru içerir. | grafit | okuma |
| KM1 | Kapsam MEB kitabıdır; programın 'girilmez' dediği hesap ve kavram yazılmaz, gereken ortaokul bilgisi HATIRLA'ya girer. | kobalt | kaynak-acma |
| KM3 | Öğretilmemiş kavram soruda, bağlamda ve görselde geçmez; aynı tanım iki kez verilmez. | karbon | okuma |
| KM8b | UYGULA soruları tek kavramdan iki kavrama gider; sayılar kolay, maddeler gerçektir. | grafit | okuma |

### Mufredat_ve_MEB_Mantigi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| M1a | Soru yazılmadan önce ÖÇ'nün Kimya_Ogrenme_Ciktilari.md içindeki Program, Hesap ve Sınır satırları okunur. | kobalt | okuma |
| M1b | Süreç bileşeninin ve program açıklamasının istemediği hiçbir işlem soruda istenmez. | grafit | okuma |
| M2a | Hesap yalnız programın hesap istediği ÖÇ'de sorulur; hesabı yasak ÖÇ'de hesap: true soru bulunmaz. | grafit | betik |
| M2b | Hesabı yasak ÖÇ'nün testi test_plan.py --hesap yok ile planlanır ve bu testte A8 hesap oranı uygulanmaz. | titrasyon | betik |
| M2c | Kolay sayılarla ya da oranla bulunan sonuç da hesap sayılır ve hesabı yasak ÖÇ'de sorulmaz. | grafit | okuma |
| M2d | Öğretmen programın yasakladığı bir hesabı isterse uyarılır ve aynı konunun hesapsız sorusu önerilir. | femily | okuma |
| M3 | Hesap yasağı olan ÖÇ'de yalnız artar/azalır/değişmez, büyüktür/küçüktür, orantı türü, grafik şekli, veriden matematiksel model, tanecik modeli, KMT açıklaması, hipotez ve değişken soruları kullanılır. | grafit | okuma |
| M4a | Program açıklamasında hesap yazmıyorsa o ÖÇ'de hesap sorulmaz; hesapsız benzeri yazılır. | grafit | betik |
| M4b | Sınır tablosunda yer almayan bir ÖÇ serbest sayılmaz; sınırı program açıklamasından okunur. | kobalt | okuma |
| M-9-atom | 9. sınıf modern atom teorisinde Heisenberg belirsizliği ve orbital vurgusu yapılır; programın anmadığı kuantum hesapları sorulmaz. | grafit | okuma |
| M-9-EN | 9. sınıf elektronegatiflikte yalnız ilk 20 element ve Pauling ölçeği kullanılır; 20'den sonraki elementler için değer sorulmaz. | grafit | okuma |
| KİM.10.1.4 | İzotop, ortalama atom kütlesi ve akb yalnız tanım düzeyinde sorulur; ortalama atom kütlesi hesabı yapılmaz. | grafit | okuma |
| KİM.10.1.5 | Mol–kütle–tanecik hesabı sorulabilir; gaz hacmi (22,4 L) anılmaz. | grafit | okuma |
| KİM.10.1.6 | Tepkime denkleştirme bu ÖÇ'de sorulabilir; ek sınır yoktur. | grafit | okuma |
| KİM.10.1.7 | Stokiyometride sınırlayıcı bileşen ve yüzde verim yalnız temel düzeyde sorulur ve gaz hacmi anılmaz. | grafit | okuma |
| KİM.10.1.9 | Gaz yasalarında yalnız araştırma sorusu, hipotez, ikili grafik, matematiksel model, yasa adı ve KMT sorulur; gaz yasaları ile ilgili hesaplamaya girilmez. | grafit | okuma |
| KİM.10.1.10a | İdeal gaz denkleminde örüntüden PV = nRT'ye ulaşma ve ilişkileri açıklama sorulur; ideal gaz denklemi hesabı testte sorulmaz. | grafit | okuma |
| KİM.10.1.10b | İdeal gaz denklemi problemi yalnız çalışma yaprağında ve yalnız kullanıcı isterse çözdürülür. | femily | okuma |
| KİM.10.1.11 | Efüzyon ve difüzyon yalnız nitel karşılaştırma ve deney tasarlama ile sorulur. | grafit | okuma |
| KİM.10.2.7 | Molarite ve seyreltme (M₁V₁ = M₂V₂) hesaplanabilir; ppm yalnız kavram olarak sorulur. | grafit | okuma |
| M-11-entalpi | 11. sınıf entalpide ΔH bağ enerjisi ve oluşum entalpisinden hesaplanabilir. | grafit | okuma |
| M-11-hiz | 11. sınıf hızda ortalama hız ve deney verisinden hız denklemi sorulur. | grafit | okuma |
| M-11-denge | 11. sınıf dengede Kc ve Q hesaplanabilir. | grafit | okuma |
| KİM.11.2.6 | H₃O⁺ ve OH⁻ derişimi yalnız saf su ve 25 °C için sorulur. | grafit | okuma |
| KİM.11.2.9 | pH ve H₃O⁺ hesabı yalnız monofonksiyonel asit-bazla yapılır; zayıf asit-bazda Ca/Ka > 10² ve Cb/Kb > 10² sağlanır. | grafit | okuma |
| KİM.11.2.10–11 | Nötralleşme ve titrasyonda yalnız kuvvetli asit–kuvvetli baz kullanılır (MEB kitabının H₂SO₄ kullanımı s. 277 örneği dahil). | grafit | okuma |
| KİM.11.2.13 | Kçç'den molar çözünürlük hesabı sorulabilir. | grafit | okuma |
| KİM.11.2.14 | Çözünürlüğe etki eden etken olarak yalnız ortak iyon ve sıcaklık sorulur; başka etken sorulmaz. | grafit | okuma |
| M-12-galvanik | 12. sınıf galvanik hücrede standart hücre potansiyeli hesaplanabilir. | grafit | okuma |
| KİM.12.1.7 | Akım, süre ve madde miktarı ilişkisi yalnız veriden sorulur; Faraday yasasıyla hesap yapılmaz. | grafit | okuma |
| KİM.12.1.8 | Elektrolizle kaplamada yalnız gereken en küçük potansiyel bulunur. | grafit | okuma |
| ÖM1a | Ortak uyaranlı sette 2–7 soru tek uyarana (deney, veri tablosu, gözlem, oyun, haber, grafik) bağlanır. | grafit | okuma |
| ÖM1b | Çözüm verisi uyaranda bulunur; öğrenciden yalnız kavram bilgisi beklenir. | grafit | okuma |
| ÖM2 | Set soruları ÖÇ süreç bileşenlerinin a → b → c → ç → d → e sırasını izler; yer yettikçe her bileşene bir soru düşer, yalnız komşu bileşenler birleşebilir. | grafit | okuma |
| ÖM3 | Uyarandaki sayılar örüntü okumak, karşılaştırmak ve genelleme kurmak içindir; hesap istenen ÖÇ dışında işlem yaptırılmaz. | grafit | okuma |
| ÖM5 | Her seçenek veriyle sınanabilen tam bir çıkarımdır ve her çeldirici bir yanılgıya dayanır. | titrasyon | okuma |
| ÖM6 | Aynı olay makro (gözlem), alt mikro (tanecik) ve sembolik (model) düzeyde sorulur. | grafit | okuma |
| ÖM7 | Set yeni bir koşulda öngörü, karar ya da öneri isteyen bir aktarma sorusuyla biter. | grafit | okuma |
| ÖM8 | Çoktan seçmelide çıkarım, sütunlu artar/azalır ve öncüllü biçimler; etkinlikte tablo tamamlama, çizme, D/Y ve tanılayıcı ağaç biçimleri kullanılır. | grafit | okuma |
| ÖM9 | Setlerde deneydeki yanlış basamak, modeldeki hata ya da ölçülen değerin kaynaktakinden farklı çıkma nedeni sorulur. | grafit | okuma |
| ÖM10 | Kök kanıt kaynağını daraltır (yalnızca grafikten, en güçlü kanıt, hangi veriye ihtiyaç duyar) ve bilimsel olarak doğru ama o veriden çıkmayan yargı çeldirici olarak kullanılır. | titrasyon | okuma |
| ÖM11 | Sonuçtan etkiye sorular kurulur: grafikteki ya da tablodaki değişim verilir, yapılan işlem veya karışan madde buldurulur. | grafit | okuma |
| ÖM12 | Birkaç değişkenin birlikte değiştiği tablo verilir ve tek değişkenin değiştiği satırları öğrenci kendisi ayıklar; tepe yapan veri de kullanılır. | grafit | okuma |
| ÖM13 | Sürdürülebilirlik kararında doğru seçenek iki ölçütü birlikte sağlar; çeldiriciler tek ölçüte bakar ya da uç tutum (tümüyle yasakla, riski yok say) içerir. | titrasyon | okuma |
| ÖM14 | Kural öğrenciye kurdurulur: önce örneklerden kural çıkarılır, sonra kural yeni örneğe uygulanır. | grafit | okuma |
| ÖM15a | Hesaba açık ÖÇ'de bile hesap setin yalnız bir iki sorusudur ve kısa, uyarandaki veriyle yapılır. | grafit | okuma |
| ÖM15b | Setteki hesap sorusunun önünde ya da ardında mutlaka bir yorum sorusu bulunur. | grafit | okuma |
| MUF-DOKU9 | 9. sınıf soruları model, sınıflama ve gerekçe ağırlıklıdır ve neredeyse hesapsızdır. | grafit | okuma |
| MUF-DOKU10 | 10. sınıf soruları deney, değişken ve çıkarım ağırlıklıdır; hesap yalnız izinli ÖÇ'de yer alır. | grafit | okuma |
| MUF-DOKU11 | 11. sınıf setleri tanılayıcı ağaç → boşluk doldurma → açık uçlu → çoktan seçmeli düzeninde, grafik ve tablo ağırlıklı, hesap ve yorum iç içe kurulur. | grafit | okuma |
| MUF-DOKUS | Sürdürülebilirlik temalarında her sınıfta sorular hesapsız, karar ve öneri ağırlıklıdır. | grafit | okuma |
| BK2 | Bir sorunun kökü ya da seçeneği setteki başka bir sorunun cevabını vermez; sorular birbirinden bağımsız çözülür. | grafit | okuma |
| BK3a | Seçenekler uzunluk ve yapı bakımından benzerdir ve doğru seçenek en uzun seçenek olmaz. | titrasyon | okuma |
| BK4b | Bağlam için herkesin tanıdığı bir durum seçilir. | grafit | okuma |
| MUF-ER1 | Bağlamlı soruda editör kaydına hedef süreç bileşeni ve çözümde kullanılan metin, tablo, grafik veya görsel verisi yazılır. | grafit | okuma |
| MUF-ER3 | Ortak uyaranlı sette diğer kök ve seçenekler ipucu açısından incelenir; cevabı ele veren madde ve düzeltmesi kaydedilir. | grafit | okuma |
| KP3b | Resmî açık uçlu madde havuzda çoktan seçmeliye çevrilir; OYSS biçimi deneme.json → oyss içinde açık uçlu kalır. | grafit | okuma |
| MUF-KL1 | Hesap yasağı olan ÖÇ'nün testinde hiçbir soru sonuç bulduran işlem istemez. | grafit | betik |
| MUF-KL2 | Her bağlam setinde ÖM9–ÖM13 türlerinden en az biri bulunur. | grafit | okuma |
| MUF-KL3 | Her soruya süreç bileşeni yazılır. | grafit | okuma |
| M5-MEB | Olimpiyat profiliyle (P-OLİ1, P-OLİ2) yazılmış hesaplı soru MEB sınıf testine konmaz. | grafit | okuma |
| ÖM12b | Çok değişkenli tablo sorularında verinin tepe yaptığı (önce artıp sonra azalan) durum da uyaran olarak kullanılır. | grafit | okuma |
| ÖM2b | Sette komşu süreç bileşenleri tek soruda birleştirilebilir, ancak a→e sırası bozulmaz. | grafit | okuma |

### OSYM_Yazim_ve_Dizgi_Kurallari.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| ÖY-C1 | Cevap harf dağılımı Ferrum'da ÖSYM'den sıkıdır: her harf %20 ± 2 (A1); ÖSYM Fen'de harf başına 2–7 görülür (bilinçli fark). | grafit | betik |
| ÖY-C2 | Aynı harf art arda en çok 2 kez gelir (ÖSYM Fen ile uyumlu; Türkçe/Matematikte ÖSYM 3'e izin verir, Ferrum vermez). | grafit | betik |
| ÖY-C3 | Olumsuz kök oranı Fen'de ÖSYM'de %5–15'tir; Ferrum havuz sınırı %15, test sınırı %25. | grafit | betik |
| ÖY-C4 | Öncüllü (I-II-III) pay testte en çok %40'tır (A4); ÖSYM 2026 Fen %50–55 (TYT benzeri deneme profili için ayrı karar). | grafit | betik |

### Ogrenme_Gunlugu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| OG-5 | GİS deneme dağılımında konu ağırlığı ders saatidir; eşitlikte müfredatta önce gelen konu öne alınır. | kobalt | okuma |
| OG-6 | Bağlam seti konu testinde 2 soru, beceri testinde 4–6 soru olur. | grafit | betik |
| OG-7 | Set kolay soruyla başlar ve zor soruyla biter. | titrasyon | betik |
| OG-8 | Konu denemesinde ÖÇ başına soru sınırı uygulanmaz; farklı süreç bileşenleri sorulur. | titrasyon | betik |
| OG-9 | 11. sınıf denemesinde yalnız o tarihe kadar işlenmiş konular sorulur. | kobalt | okuma |
| OG-10 | Denemede soru sayısı sınav formatındaki sayıdan değiştirilmez. | femily | okuma |
| OG-12 | Önceki ÖÇ'lerin çıktısı soruda yalnız ara adım olarak kullanılır, ölçülen hedef olmaz. | grafit | okuma |
| OG-14 | Deney tasarlama sorusunda hipotezi ve değişkenleri öğrenci kurar; soru bunları hazır vermez. | grafit | okuma |
| OG-15 | Olumsuz kök oranı test başına en çok %25'tir. | titrasyon | betik |
| OG-16 | Olumsuz kök oranı kitap genelinde en çok %15'tir. | titrasyon | betik |
| OG-17 | Kitabın ilk, son ve üst düzey testlerinde kendi zorluk oranı (üst düzeyde K/O/Z = 0/40/60) uygulanır. | titrasyon | betik |
| OG-20 | A8 hesap oranı kuralı yalnız hesaba açık ÖÇ'lerde uygulanır. | titrasyon | betik |
| OG-23 | Örneklerde ve sorularda program dışı hesaplar ve eski ÖÇ kodları kullanılmaz. | kobalt | okuma |
| Sınıf3-19 | Bağlam seti teslimden önce çapraz okumayla (Sınıf3 madde 19) denetlenir. | grafit | okuma |
| OG-26 | Çeldirici yazılırken çeldirici düşünme adımı (hangi yanılgıdan doğduğu) kaydedilir. | titrasyon | okuma |
| OG-M2-betik | Hesap yasağı (M2) her testte test_denetle.py M2 denetimiyle sınanır; hesabı yasak ÖÇ'de hesap: true soru kalırsa test geçmez. | titrasyon | betik |
| OG-PHS | Kimya_Ogrenme_Ciktilari.md içindeki her öğrenme çıktısının altında Program, Hesap ve Sınır satırları bulunur. | kobalt | okuma |
| TK-plan | Testler Test Motoru TK1–TK10 kurallarına göre test_plan.py ile planlanır (Mod-O ya da Mod-S dağılım modu seçilerek). | titrasyon | betik |
| BK10-hikaye | Bağlam sahnesinin hikâyesi amaç, yapılan işlem, sabit tutulan koşul ve kabulü açıkça içerir; kök birden çok kaynağı (metin, görsel, tablo) birleştirir. | grafit | okuma |
| OG-GIS-YKS | GİS deneme dağılımında YKS oranı kullanılır (kullanıcı kararı). | kobalt | okuma |

### Soru_Bankasi_Analizi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| Tip3h-a | Tip3h (kavram/örnek) sorusunda seçenekler aynı kategoriden ya da karıştırılan çiftlerden seçilir. | titrasyon | okuma |
| Tip3h-b | Bir testte en çok 2 Tip3h sorusu bulunur. | grafit | betik |
| Tip3i | Tip3i (ilişki/sıralama) sorusunda beş seçenek farklı sıralamadır, en az biri eşitlik içerir ve doğru sıralama iki ilkeyi birlikte gerektirir. | titrasyon | okuma |
| Tip3j | Tip3j (neden/açıklama) sorusunda çeldiriciler doğru bilgi olup verilen durumu açıklamayan ifadelerdir. | titrasyon | okuma |
| Tip3k | Tip3k (karar/en uygun) sorusunda ölçütler metinde açıktır, doğru seçenek tüm ölçütleri karşılar, her çeldirici en az birini ihlal eder ve 'en uygun' tartışmaya açık kalmaz. | titrasyon | okuma |
| Tip3b/6d-ek | '… hangisi olabilir' kökünde doğru seçenek koşulu sağlayan tek olası durumdur ve diğer her seçenek en az bir veriyle çelişir. | titrasyon | okuma |
| A1a | N ≥ 10 olan testte her cevap harfi en az 1, en çok ⌈N/5⌉+1 kez kullanılır. | titrasyon | betik |
| A1b | Kitap ve havuz genelinde her cevap harfinin payı %20 ± 2'dir. | titrasyon | betik |
| A1c | Kitap genelinde A harfinin payı en az %18'dir. | titrasyon | betik |
| A2a | Aynı cevap harfi art arda en çok 2 kez gelir. | titrasyon | betik |
| A2b | Aynı Tip art arda en çok 2 soruda kullanılır. | titrasyon | betik |
| A3a | İki olumsuz kök art arda gelmez. | titrasyon | betik |
| A3b | Testin ilk sorusu olumsuz kök olmaz. | titrasyon | betik |
| A3c | Sınıf1'deki %40 olumsuz kök üst sınırı genel üst sınır olarak kalır; test sınırı %25'tir. | titrasyon | betik |
| A4 | Öncüllü (I-II-III) soru payı testte en çok %40'tır. | titrasyon | betik |
| A5a | N ≥ 8 olan testte en az 4 farklı Tip bulunur. | titrasyon | betik |
| A5b | Hiçbir Tip testin %40'ını geçmez. | titrasyon | betik |
| A6a | N ≥ 8 olan testte en az 1 grafik ya da tablo ve en az 1 görsel ya da deney uyaranı bulunur. | titrasyon | betik |
| A6b | Bağlamsız (uyaransız) soru testte en çok %25'tir. | titrasyon | betik |
| A7a | Testin zorluk dağılımı kolay %30, orta %45, zor %25'tir. | titrasyon | betik |
| A7b | Testin ilk 2 sorusu kolay ya da orta olur. | titrasyon | betik |
| A7c | Testin son çeyreğinde en az 1 zor soru bulunur. | titrasyon | betik |
| A7d | Set içinde zorluk kademeli artar (Sınıf3 kuralı). | titrasyon | betik |
| A8 | ÖÇ elveriyorsa testin en az %15'i hesap sorusudur (Tip3f, 5d, 6b). | titrasyon | betik |
| A9a | Her soruda ÖÇ kodu, FBAB/KB kodu, Tip, Sınıf, zorluk ve cevap etiketi bulunur. | grafit | betik |
| A9b | Testin sonunda dağılım tablosu üretilir. | titrasyon | betik |
| SBA-B1 | Konu (ÖÇ) testi tek ÖÇ'lü, 10–12 soruluk Sınıf1 testidir ve sonunda isteğe bağlı en çok 1 mini set (Sınıf3) bulunur. | femily | okuma |
| SBA-B2 | Beceri/bağlam testi 6–8 soru (2 set) ya da 4 soru (tek set) olur; 1. set 3a (otantik), 2. set 3b (veri) ya da 4a/4b'dir. | femily | okuma |
| SBA-B3 | Tema testi 10–12 sorudur, birleştirici soru payı en az %50'dir, temanın her ÖÇ'si en az 1 kez sorulur ve en az 1 set bulunur. | femily | okuma |
| SBA-B4 | Sarmal test 8–10 sorudur; %60 güncel tema, %40 önceki temalardan oluşur, her önceki temaya en az 1 soru düşer ve eski ÖÇ yalnız kendi derinliğinde sorulur. | femily | okuma |
| SBA-B5 | Branş denemesinde her soru farklı ÖÇ'yü ölçer, sıra müfredat sırasıdır, en az 4 farklı FBAB bulunur, en çok 1 set (2 soru) olur ve zorluk kademeli artar. | femily | betik |
| SBA-B6 | Branş denemesinde konu-kazanım tablosu zorunludur. | kobalt | okuma |
| SBA-B7 | Yazılı (OYSS) 6–7 ana soru ve toplam 100 puandan oluşur. | femily | betik |
| SBA-T4 | Öncüllü soruda kendiliğinden elenen (çeldirici işlevi olmayan) öncül bulunmaz. | titrasyon | okuma |
| SBA-T5 | Testte aynı öncüllü kalıp tekrarlanarak öğrenciye beceri yerine kalıp çözdürülmez. | grafit | okuma |
| SBA-T6 | Açık uçlu etkinlik ve yazılı maddelerinde her maddeye puan yazılır. | grafit | betik |
| SBA-T4b | Bağlam testindeki sorular salt hatırlama olmaz; bağlam verisini kullanır. | grafit | kor-cozum + codex |
| Tip3d-ek | Tip3d düzeltme sorusu yer değiştirme ile düzeltme biçiminde de yazılabilir ve tek bir yer değiştirme tabloyu doğru kılar. | grafit | okuma |
| SBA-B4b | Sarmal testte eski ÖÇ'ler yalnız kendi derinliğinde sorulur; sonraki ÖÇ bilgisiyle derinleştirilmez. | titrasyon | okuma |
| SBA-B5b | Branş denemesinde en çok 1 set (2 soru) bulunur ve zorluk kademeli artar. | titrasyon | okuma |
| SBA-B3b | Tema testinde en az 1 bağlam seti bulunur. | titrasyon | okuma |

### Soru_Sinifi_ve_Turu_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| SST-1 | Her soru hem Soru Sınıfı (Sınıf1–Sınıf5) hem Soru Türü (T01/T02/T03/Sözel) ekseninde etiketlenir. | grafit | betik |
| SST-2 | Hedef çıktıdan sonraki çıktılar (ÖÇₙ₊₁ ve sonrası) hiçbir sınıfta sorulmaz. | grafit | kaynak-acma |
| SST-3 | Ön bilgi (önceki sınıf/tema) kullanılabilir ama ölçülmez; yalnız program istiyorsa ara adım olur. | grafit | okuma |
| Sınıf1-Birim | Sınıf1 varsayılan olarak tek sorudur; test modunda N soru üretilir ve sorular birbirine bağlı olmaz. | grafit | okuma |
| Sınıf1-1 | Sınıf1 sorusundaki her yargı, seçenek ve hesap yalnız ÖÇₙ'nin alt başlıklarına dayanır. | grafit | kaynak-acma |
| Sınıf1-1b | Sınıf1 test modunda sorular ÖÇₙ'nin alt başlıklarına dağıtılır. | titrasyon | okuma |
| Sınıf1-2a | Aynı temadaki önceki çıktıların bilgisi ölçülmez; yalnız hedef çıktı ona dayanıyorsa çözümde ara adım olur. | grafit | okuma |
| Sınıf1-2b | Sınıf1'de çeldirici önceki çıktının hatasından üretilmez. | titrasyon | okuma |
| Sınıf1-2c | Denkleştirme ölçülmüyorsa tepkime denklemi denkleştirilmiş verilir. | grafit | okuma |
| Sınıf1-3 | Ön bilgi yalnız destek olarak kullanılır; ölçülen şey ÖÇₙ olarak kalır. | grafit | okuma |
| Sınıf1-4 | Sonraki çıktının ya da ÖÇₙ'nin program derinliğini aşan bilgi/işlem (ör. redoks çıktısında yükseltgenme basamağı hesabı) istenmez. | grafit | kaynak-acma |
| Sınıf1-5 | Sınıf1 öncüllü sorusunda üç öncülün üçü de ÖÇₙ'den olur. | grafit | okuma |
| Sınıf1-6a | Sınıf1 test modunda makro, sembolik ve mikro temsil düzeylerinin üçü de bulunur. | titrasyon | okuma |
| Sınıf1-6b | Tek soruda temsil düzeyi (makro/sembolik/mikro) etikette belirtilir. | grafit | okuma |
| Sınıf1-10a | 8 ve üstü soruluk testte en az 4 farklı Tip kullanılır (Tip'i öğretmen seçtiyse aranmaz). | titrasyon | betik |
| Sınıf1-10b | Testte aynı Tip art arda en fazla 2 kez gelir (Tip'i öğretmen seçtiyse aranmaz). | titrasyon | betik |
| Sınıf1-11a | Testte aynı cevap harfi art arda en fazla 2 kez gelir. | titrasyon | betik |
| Sınıf1-11b | Testte cevap harfleri dengeli dağılır. | titrasyon | betik |
| Sınıf1-12a | Olumsuz kök oranı bir testte %25'i geçmez. | titrasyon | betik |
| Sınıf1-12b | Olumsuz kök oranı kitapta/havuzda %15'i geçmez. | titrasyon | betik |
| Sınıf1-Etiket | Sınıf1 sorusu sinif, hedef_cikti, kapsanan_ciktilar, alt_baslik, temsil ve tip alanlarıyla etiketlenir. | grafit | betik |
| Sınıf2-Birim | Tema bölümü seçildiğinde Sınıf2 kapsamı ÖÇₐ…ÖÇₙ aralığıyla sınırlanır. | grafit | okuma |
| Sınıf2-1 | Sınıf2 sorusu ÖÇₙ'yi mutlaka ölçer. | grafit | okuma |
| Sınıf2-2 | Sınıf2 sorusu ÖÇₙ'ye ek olarak önceki çıktılardan en az birini kapsar; yalnız ÖÇₙ'yi kapsayan soru Sınıf1 olarak etiketlenir. | grafit | okuma |
| Sınıf2-3 | Sınıf2'de sonraki çıktılar kapsanmaz; gerekirse ilgili veri (denkleştirilmiş denklem, ürün miktarı) hazır verilir. | grafit | kaynak-acma |
| Sınıf2-4 | Başka temanın bilgisi yalnız soruda veri olarak verilirse kullanılır; öğrencinin ezberden hatırlaması istenmez. | grafit | okuma |
| Sınıf2-5a | Sınıf2'de çıktılar tek çözümde gerçekten birleşir; yan yana iki ayrı mini soru yazılmaz. | grafit | okuma |
| Sınıf2-5b | Sınıf2 öncüllü sorusunda öncüller farklı çıktılara dağıtılabilir ama ÖÇₙ en az bir öncülde yer alır. | grafit | okuma |
| Sınıf2-7 | Kariyer, disiplin gibi konularda bile soru kimya içeriği taşır; genel kariyer tavsiyesi sorusu kabul edilmez. | grafit | okuma |
| Sınıf2-9 | 'Ulaşılabilir' kökünde yargı verinin desteklediği kadar olur; iki uç noktadan genelleme yapılmaz. | grafit | okuma |
| Sınıf2-12a | Tema testinde birleştirici Sınıf2 sorusu oranı en az %50'dir. | titrasyon | okuma |
| Sınıf2-12b | Tema testinde N yeterliyse kapsamdaki her çıktı en az bir kez sorulur. | titrasyon | betik |
| Sınıf2-Etiket | Sınıf2 sorusu kapsanan_ciktilar ve birlestirme biçimi (zincir/oncul/veri_kural/model) ile etiketlenir. | grafit | okuma |
| Sınıf2-Kontrol1 | Sınıf2'de kapsanan çıktıların hepsi ÖÇₙ'den önce gelir ve aynı temadadır. | grafit | kaynak-acma |
| Sınıf3-N | Sınıf3/Sınıf4 bağlam seti en az 2, en fazla 6 sorudur (varsayılan 2; tam sayfada 4–6). | grafit | betik |
| Sınıf3-3 | Cevap bağlamda doğrudan yazmaz; bağlam ile alan bilgisi birlikte gerekir. | grafit | okuma |
| Sınıf3-4 | Bağlam N sorunun hepsini besleyecek veriyi içerir ve kullanılmayan veri bırakılmaz. | grafit | okuma |
| Sınıf3-8 | Sınıf3 setindeki her soru yalnız ÖÇₙ'yi ölçer; bir soru başka çıktıyı ölçüyorsa set Sınıf4 olarak etiketlenir. | grafit | okuma |
| Sınıf3-9 | Sınıf3'te doğru ya da yanlış hiçbir öncül veya seçenek ÖÇₙ dışı bilgi gerektirmez (dayanılan önceki çıktı hariç). | grafit | okuma |
| Sınıf3-10 | Setteki her soru tek başına çözülür; 'bir önceki soruda bulduğunuz …' yasaktır. | grafit | okuma |
| Sınıf3-11a | Bir sorunun ihtiyaç duyduğu veri bağlamda ya da kendi kökünde olur, başka bir sorunun kökünde olmaz. | grafit | okuma |
| Sınıf3-11b | Bir sorunun cevabı başka bir sorunun girdisi olmaz; gereken denklem köke yazılır. | grafit | okuma |
| Sınıf3-12a | Bir sorunun öncülü ya da seçeneği setteki diğer sorunun cevabını ele vermez. | grafit | okuma |
| Sınıf3-12b | Aynı ifade setteki iki soruda tekrar edilmez. | grafit | okuma |
| Sınıf3-13 | N ≥ 3 olan sette en az iki farklı Tip kullanılır. | titrasyon | okuma |
| Sınıf3-14 | Set kolayla başlar, zorla biter, arada geri düşmez (N=2 K,Z; N=3 K,O,Z; N=4 K,O,O,Z; N=5 K,O,O,O,Z ya da K,O,O,Z,Z; N=6 K,K,O,O,Z,Z); kolay sorusu olmayan üst düzey testte ortayla başlar. | titrasyon | betik |
| Sınıf3-15 | Mümkünse setteki her soru ÖÇₙ'nin farklı bir alt başlığını ya da süreç bileşenini ölçer. | grafit | okuma |
| Sınıf3-16 | Sette aynı cevap harfi art arda gelmez ve en fazla 2 kez kullanılır. | titrasyon | betik |
| Sınıf3-17 | Sette en fazla 1 olumsuz kök bulunur. | titrasyon | betik |
| Sınıf3-18a | Set çeldiricileri kavram yanılgısından, gerçek hesap hatasından ya da doğru ama veriden çıkmayan bilgiden gelir; saçma çeldirici yazılmaz. | titrasyon | okuma |
| Sınıf3-18b | Doğru ama ilgisiz çeldirici varsa kök kaynağı daraltır ('yalnız grafiğe göre'). | titrasyon | okuma |
| Sınıf3-19b | Sahne setinde kökler kaynakları birlikte işaret eder; kanıt haritasında her soru en az bir kez iki kaynağı birleştirir. | grafit | okuma |
| Sınıf3-19c | Sahne setinde en az bir değişken kontrolü, model değerlendirme ya da yeni koşula aktarma sorusu bulunur. | grafit | okuma |
| Sınıf3-19e | Sahne hikâyesinde amaç, işlem, sabitler ve kabul yer alır. | grafit | okuma |
| Sınıf3-Kontrol1 | Setteki her öncül ve seçenek öteki soruların cevaplarıyla birlikte okunur; aynı yanılgı sette yalnız bir kez kullanılır. | titrasyon | okuma |
| Sınıf3-Etiket | Sınıf3 seti sinif, alt_bicim (3a/3b), set_id, N, hedef_cikti; her sorusu tip, zorluk, alt_baslik, cevap ile etiketlenir. | grafit | okuma |
| Sınıf4-1 | Sınıf4 seti en az 2 farklı çıktıyı ve ÖÇₙ'yi en az bir soruda ölçer; tek çıktılı set Sınıf3 olarak etiketlenir. | grafit | okuma |
| Sınıf4-2 | N ≥ 3 olan Sınıf4 setinde en az bir soru iki çıktıyı aynı çözümde birleştirir. | grafit | okuma |
| Sınıf4-3 | Sınıf4'te sonraki çıktılar ölçülmez; başka tema/sınıf bilgisi yalnız metinde veri olarak verilirse kullanılır, ezberden istenmez. | grafit | kaynak-acma |
| Sınıf4-4 | Sınıf4 setinde önerilen sıra önceki çıktıdan ÖÇₙ'ye ilerler ve zorluk bu sırayla artar. | titrasyon | okuma |
| Sınıf4-5 | Disiplinlerarası bağlamda öteki disiplinin bilgisi metinde verilir ve öteki disiplini ölçen öncül ya da seçenek yazılmaz. | grafit | okuma |
| Sınıf4-6a | Metni yeniden ifade etmekten ibaret öncül yasaktır. | grafit | okuma |
| Sınıf4-10 | Sınıf4 setinde bağlam sonucunu günlük hayata aktaran karar/uygulama sorusu önerilir. | grafit | okuma |
| Sınıf4-Etiket | Sınıf4 seti kapsanan_ciktilar ile, her sorusu kendi kapsanan_ciktilar ve birlestirici (evet/hayır) alanıyla etiketlenir. | grafit | okuma |
| Sınıf5-MEB1 | Sınıf5/OYSS yazılısında çoktan seçmeli, eşleştirme ve doğru-yanlış öğe kullanılmaz; yalnız açık uçlu ya da kısa cevaplı soru olur. | grafit | okuma |
| Sınıf5-MEB2 | Yazılının toplam puanı 100'dür ve her alt maddenin puanı ayrı belirlenir. | grafit | betik |
| Sınıf5-1 | Her ana soru tek bir ÖÇₙ'ye ve bir alan becerisine (FBAB) bağlanır; önceki çıktılar ölçülmez. | grafit | kaynak-acma |
| Sınıf5-3 | Alt maddeler ÖÇₙ'nin süreç bileşenlerini (a, b, c, ç …) sırayla izler. | grafit | kaynak-acma |
| Sınıf5-Görev | Alt maddeler basitten karmaşığa sıralanır. | titrasyon | okuma |
| Sınıf5-K1 | Her parça (a, b, c) tek görevlidir; çok görevli alt maddede cevap alanı başlıklı tabloyla görevlere bölünür. | grafit | okuma |
| Sınıf5-K2a | Alt maddeler birbirinden bağımsız puanlanır; önceki alt maddeyi yapamayan sonrakine başlayabilir. | grafit | okuma |
| Sınıf5-K2b | Aynı içerik iki alt maddede tekrar sorulmaz. | grafit | okuma |
| Sınıf5-K3a | Sınıf5 bağlamında sonuç yorumu verilmez; yalnız gözlem ve veri verilir. | grafit | okuma |
| Sınıf5-K5 | Model sınama için öğretmen modelinde bilinçli yanlış önerme kullanılması önerilir. | grafit | okuma |
| Sınıf5-P1 | Her alt madde için puanlama anahtarı zorunludur; TAM PUAN örnek cevap metniyle (gerekirse alternatif cevapla) yazılır. | grafit | okuma |
| Sınıf5-P2 | Analitik kısmi puanda parça puanları başlıkta yazılır ve parçaların toplamı tam puana eşittir. | grafit | betik |
| Sınıf5-P3 | Dereceli kısmi puanda 4/3/2/1 puanlık düzey tanımları yazılır. | grafit | okuma |
| Sınıf5-P4 | Yaratıcı görevlerde (problem cümlesi, hipotez, deney planı) tam puan ölçüt listesiyle tanımlanır ve Örnek 1 / Örnek 2 verilir. | grafit | okuma |
| Sınıf5-P7 | Bağlamdaki veriyi aynen kopyalamak tek başına puan almaz; puan yorum, ilişkilendirme ya da gerekçeye verilir. | grafit | okuma |
| Sınıf5-Sınav1 | OYSS yazılısı 6–7 ana soru (MEB senaryosu varsa onun sayısı), 15–25 alt madde ve toplam 100 puandan oluşur. | titrasyon | betik |
| Sınıf5-Sınav2 | Yazılı sonunda 'Öğrenme Çıktısı – Soru No – Beceriler' tablosu ve TOPLAM = 100 olan Puanlama Tablosu bulunur. | grafit | okuma |
| Sınıf5-Etiket | Sınıf5 sorusu hedef_cikti, beceri (FBAB), surec_bilesenleri, alt_maddeler (parça, görev, puan, puanlama türü) ve toplam_puan ile etiketlenir. | grafit | okuma |
| B.0-1 | Birincil tur tek değerdir ve karar sırasıyla belirlenir: öncül varsa T01, yoksa görsel okuması gerekiyorsa T02, tablo/grafik okuması gerekiyorsa T03, hiçbiri yoksa Sözel. | grafit | okuma |
| B.0-2 | Soruda bulunan diğer uyaranlar ek_uyaran alanına (gorsel, tablo, grafik) yazılır. | grafit | okuma |
| T01-Öncül-1 | Her öncül tek yargı taşır; 've' ile iki yargı birleştirilmez. | grafit | okuma |
| T01-Öncül-3 | Öncüller birbirinin ipucu değildir; biri doğruysa diğeri mantıken yanlış olmaz. | grafit | okuma |
| T01-Öncül-4 | Yanlış öncül bilinen bir kavram yanılgısı ya da kapsam hatasıdır. | titrasyon | okuma |
| T01-Seçenek-1 | T01'de beş seçenek yedi birleşimden (Yalnız I … I, II ve III) seçilir. | grafit | betik |
| T01-Seçenek-3 | Her öncül en az iki seçenekte geçer. | titrasyon | okuma |
| T01-Seçenek-4 | Havuz genelinde doğru öncül sayısı yaklaşık %30'unda 1, %50'sinde 2, %20'sinde 3 olacak biçimde dengelenir (kullanıcı kararı). | titrasyon | okuma |
| T01-Zorluk | T01 zorluk etiketi öncül içeriğine uyar: K'da üç öncül doğrudan bilgi, O'da en az biri veri yorumu, Z'de en az biri hesap ya da çok adımlı çıkarım. | titrasyon | okuma |
| T02-Çeldirici | T02 çeldiricileri görseli yanlış okuma, lejantı ters okuma ya da düzenekte yanlış parçayı dikkate alma hatalarından üretilir. | titrasyon | okuma |
| T03-Çeldirici | T03 çeldiricileri yanlış satır/sütun okuma, eksen karıştırma, eğim yerine değer yorumlama, birim dönüşümü atlama ya da tek noktadan genellemeden üretilir. | titrasyon | okuma |
| D-test_turu | Testin bütün yapısı test_turu parametresine göre Test_Yapisi_Standardi.md kurallarıyla kurulur. | femily | betik |
| Sınıf2-11 | Sınıf2 tema testinde Sınıf1 test kuralları 10–12 (Tip çeşitliliği, cevap harfi dağılımı, olumsuz kök oranı) aynen uygulanır. | titrasyon | betik |
| Sınıf3-14b | Kolay sorusu olmayan üst düzey testte bağlam seti orta zorlukta bir soruyla başlar. | titrasyon | okuma |
| Sınıf4-SetKurallari | Sınıf4 setinde Sınıf3'ün bütün set kuralları (bağımsızlık, bilgi bağımlılığı yasağı, ipucu/tekrar yasağı, en az iki Tip, kademeli zorluk, harf kuralı, en fazla 1 olumsuz kök, çeldirici kaynağı) uygulanır. | grafit | okuma |
| Sınıf5-Puan | Sınıf5 alt maddesinin puanı görev düzeyinin önerilen aralığındadır (Belirleme 3–6, Açıklama/Hesap 4–8, Önerme 4–7, Sorgulama 3–9, Tasarım 6–9, Modelleme 10–12). | grafit | okuma |
| T01-OlumsuzKota | T01'de 'hangileri yanlıştır' kökü seyrek kullanılır ve olumsuz kök kotasından sayılır. | titrasyon | betik |
| T02-Zorluk | T02 zorluk etiketi görsel işine uyar: K doğrudan okuma, O okunanı bir ilkeyle birleştirme, Z sonraki durumu tahmin ya da iki görseli karşılaştırma. | titrasyon | okuma |
| T03-Zorluk | T03 zorluk etiketi veri işine uyar: K tek değer okuma, O iki değeri karşılaştırma ya da değişimi yorumlama, Z veriden hesap, eğilimden tahmin ya da iki grafiği birlikte yorumlama. | titrasyon | okuma |

### Soru_Tipleri_Yazim_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| STY-0.2-1 | Zorluk metni uzatarak ya da dili karmaşıklaştırarak artırılmaz; yalnız zihinsel adım sayısıyla artar. | titrasyon | okuma |
| STY-0.2-2 | Zorluk etiketi adım sayısına uyar: K tek adım, O iki adım, Z üç ve daha fazla adım. | titrasyon | okuma |
| STY-0.3-1 | Her çeldirici sekiz kaynaktan birine (kavram yanılgısı, eksik adım, ters ilişki, kapsam hatası, karıştırılan kavram, birim hatası, veri okuma hatası, doğru ama ilgisiz) dayanır ve kaynak çözüm notunda yazılır. | titrasyon | okuma |
| STY-0.3-2 | Konuyu bilmeyenin bile eleyeceği bariz yanlış seçenek yazılmaz. | titrasyon | okuma |
| STY-0.3-3 | Editör kaydında her çeldirici için kaynak türü ve öğrencinin o seçeneğe ulaştığı düşünme/işlem adımları yazılır. | titrasyon | okuma |
| STY-0.3-4 | İncelemede editör kaydındaki adımlar yeniden izlenir ve ulaşılan seçenek doğrulanır. | titrasyon | okuma |
| STY-0.3-5 | Öğrenci yanıtına dayalı çeldirici gerekçesinde gözlemin dayanağı belirtilir; öğrenci verisi olmayan gerekçe aday olarak kaydedilir. | titrasyon | okuma |
| STY-0.4-1 | Doğru cevap harfi havuz genelinde dengelenir (100 soruda her harf 20). | titrasyon | betik |
| STY-0.5 | Her soruda Sınıf, tür, Tip, zorluk, beceri kodu, öğrenme çıktısı kodu, cevap ve çözüm notu etiketleri zorunludur. | grafit | betik |
| STY-0.6-4 | Tablo ve grafik yalnız okutulmaz; verinin nedeni ya da veriden kimyayla yapılan tahmin sorulur. | grafit | okuma |
| STY-0.6-5 | Çözüm için gereken kimya kuralı kökte hazır verilmez. | grafit | okuma |
| STY-0.6-6 | Çeldiricilerin bir kısmı veriyi kimya bilmeden izleyen okurun düşeceği yanılgılardan kurulur. | titrasyon | okuma |
| STY-0.6-7 | Kuşkuda MEB ders kitabında ve MEBİ'de o çıktı için sorulan soru türlerine bakılır. | kobalt | kaynak-acma |
| K1-1 | Öncüllü soruda dört ve daha fazla öncül kullanılmaz; standart 3 öncüldür. | grafit | betik |
| K1-2 | Doğru birleşim seçeneklerde yalnız bir kez yer alır. | grafit | betik |
| K1-3 | Havuzda 'I ve II' ya da 'I, II ve III' doğru birleşimi baskın olmaz. | titrasyon | okuma |
| K2-1 | Tek doğru tipinde birden çok doğru oluşturan 'hangisi olabilir?' kökü kullanılmaz (Tip3h/3b/6d'deki tanımlı kullanım dışında). | grafit | okuma |
| K2-3 | Doğru seçenek diğerlerinden belirgin biçimde uzun ya da ayrıntılı olmaz; en kısa ile en uzun seçenek arasında 1,5 kattan fazla fark olmaz. | titrasyon | okuma |
| K3-2 | Olumsuz kökte dört doğru seçenek konunun farklı alt başlıklarından seçilir. | grafit | okuma |
| K3-3 | Olumsuz kökte yanlış seçenek tek bir noktada yanlıştır, bütünüyle saçma değildir. | titrasyon | okuma |
| K4-3 | Yuvarlama nedeniyle iki seçenek birbirine yaklaşmaz. | titrasyon | okuma |
| K4-5 | Hesap sorusunda her çeldirici gerçek bir hesap hatasıyla (katsayı unutma, ters oran, birim atlama, ara sonuç, yanlış molar kütle) hesaplanarak bulunur. | titrasyon | okuma |
| K4-7 | Programın hesabı yasakladığı öğrenme çıktısında hesap sorusu yazılmaz. | grafit | betik |
| K5-2 | Çok sütunlu seçenekte her sütunda en az iki farklı değer geçer; bir sütunda bütün seçenekler aynı değeri almaz. | titrasyon | okuma |
| K5-3 | Doğru satırdaki her değer en az bir çeldiricide de geçer ve hiçbir sütun tek başına cevabı ele vermez. | titrasyon | okuma |
| K6-1 | Eşleştirmede üçten az eşleşme kullanılmaz. | grafit | okuma |
| K6-2 | Eşleştirme listesinde dilbilgisi ipucu (tekil/çoğul uyumu) bulunmaz. | argon | okuma |
| K6-3 | Eşleştirme seçeneklerinde rakam sırası sabit kalır ve doğru eşleştirme tektir. | grafit | okuma |
| K7-1 | Sıralama sorusunda beş ve daha fazla öğe kullanılmaz; sıralama tek değerin doğrudan okunmasına indirgenmez. | grafit | okuma |
| K8-1 | Boşluk doldurmada dört ve daha fazla boşluk kullanılmaz. | grafit | okuma |
| K8-2 | Bir boşluğun cevabı tablodaki başka bir hücrede yazılı olmaz ve her boşluk tek başına bulunabilir. | grafit | okuma |
| K9-1 | D/Y dizisinde hepsi D ya da hepsi Y olan dizi doğru cevap olmaz ve altı ya da daha fazla yargı kullanılmaz. | grafit | okuma |
| K9-2 | D/Y dizisinde her çeldirici dizi doğru diziden 1 ya da 2 konumda farklıdır ve yargılar birbirinin ipucu değildir. | titrasyon | okuma |
| K10-2 | Hata bulmada hatalı madde havuzda farklı konumlara dağıtılır. | titrasyon | okuma |
| K11-1 | Bilimsel süreç sorusunda sonuç bağlamda hazır yazılmaz. | grafit | okuma |
| K12-2 | Dallanmış ağaçta seçenekler doğru çıkış ile tek kararın ters verilmesiyle ulaşılan çıkışlardır ve doğru yol çözüm notunda D/Y dizisiyle yazılır. | titrasyon | okuma |
| U5 | Deney/düzenek uyaranında malzeme, koşul (sıcaklık, miktar, süre) ve gözlem verilir, sonuç yorumu verilmez. | grafit | okuma |
| STY-Son-1 | Soru 'bitti' sayılmadan önce Tip kartının kontrol listesi ve test ise Test Yapısı kontrolü geçer. | femily | betik |
| STY-Son-5 | Soru 'bitti' sayılmadan önce etiketlerin (Sınıf, Tip, zorluk, beceri, çıktı) tam olduğu doğrulanır. | kobalt | betik |
| K2-Çeldirici | 'Kesinlikle' kökünde en güçlü çeldirici 'olabilir ama kesin değil' türünde kapsam hatası yargısıdır; ters ilişki ve karıştırılan kavram çeldiricileri kullanılır. | titrasyon | okuma |
| K3-5 | Olumsuz kökte doğru cevap olan yanlış ifade en yaygın kavram yanılgısıdır. | titrasyon | okuma |
| K3-6 | Havuzdaki %15 olumsuz kök sınırına K1'deki 'hangileri yanlıştır' kökleri de dahil edilir. | titrasyon | betik |
| K4-Zorluk | Hesap sorusunda zorluk etiketi işleme uyar: K tek formül tek adım, O iki dönüşüm, Z sınırlayıcı bileşen, verim, karışım ya da ters işlem. | titrasyon | okuma |
| K5-Çeldirici | Çok sütunlu seçenekte çeldiriciler bir sütunu doğru diğerini ters veren satırlar ve sabit kalanla değişeni karıştıran 'Değişmez' satırlarıdır. | titrasyon | okuma |
| K6-4 | Eşleştirme liste öğeleri benzer uzunluktadır. | grafit | okuma |
| K6-Çeldirici | Eşleştirmede güçlü çeldiriciler iki eşleşmesi doğru, biri yer değiştirmiş seçeneklerdir. | titrasyon | okuma |
| K7-Çeldirici | Sıralama sorusunda çeldiriciler ters sıra, eşitlik tuzağı ve tek etkeni hesaba katıp diğerini unutan sıralamalardır. | titrasyon | okuma |
| K9-4 | D/Y dizi biçiminde doğru dizideki her konum en az bir çeldiricide değişir. | titrasyon | okuma |
| K11-Çeldirici | Bilimsel süreç çeldiricileri bağımlı-bağımsız değişken karışıklığı, kontrol değişkenini bağımsız sanma, iki değişkeni birlikte değiştiren tasarım ve sonucu hipotez sanmadan kurulur. | titrasyon | okuma |
| K12-Zorluk | Dallanmış ağaç genellikle O düzeyindedir; Z etiketi için yargılardan biri veri yorumu gerektirir. | titrasyon | okuma |
| K13-4 | Diyalog sorusunda seçenekler K1 birleşim kurallarına uyar ve öncül numarası yerine karakter adı yazılır. | grafit | okuma |
| K13-Çeldirici | Diyalog sorusunda yanlış görüş yaygın bir kavram yanılgısıdır. | titrasyon | okuma |

### Test_Motoru_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| TTUR5-1 | Üst Düzey Test (TTür5) 6–8 soru, Sınıf4 + Sınıf2'dir ve zorluk 0/40/60'tır (kolay yok). | titrasyon | betik |
| TTUR5-2 | TTür5'te soruların en az %50'si Tip3k Karar, Tip6 Deney ya da Tip4/5 çoklu uyarandır; bağlamsız soru yoktur ve metin içi Tip3k önce gelir. | grafit | okuma |
| TTUR5-3 | Her tema sonunda 1 Üst Düzey Test bulunur. | femily | okuma |
| KP-1 | Kitap profiline göre seçenek sayısı 5 (A–E) ve soru başına süre KP-Okul ≈1,5 dk, KP-TYT ≈1,4 dk, KP-AYT ≈1,1 dk alınır. | femily | betik |
| AKIS-2 | ÖÇ başına öğrenme testi sayısı kᵢ = max(1, round(ÖÇ saati / 3)) ile hesaplanır; hesap ya da çok yasa içeren ÖÇ'ye eklenen +1 kitap planında gerekçesiyle yazılır. | femily | betik |
| MODO-1 | Varsayılan Mod-O'da yalnız soru sayısı girilir; set, sınıf, uyaran, kök biçimi, Tip ve zorluk dağılımını test_plan.py öğrenilmiş oranlardan hesaplar. | titrasyon | betik |
| MODO-2 | Mod-O TTür1 varsayılanları: set %25 (8 sorudan kısa testte set yok), bağlamsız %20, metin %25, görsel %15, deney %15, grafik %12,5, tablo %12,5, öncüllü %30, olumsuz %15, hesap %20 (program istemiyorsa 0). | titrasyon | betik |
| MODO-3 | Bir sette en çok 1 öncüllü ve 1 hesap sorusu bulunur. | grafit | betik |
| MODO-4 | Tip, uyaran ve kök biçimi tablosundan seçilir ve çeşitlilik için döndürülür; hiçbir Tip testin %40'ını geçmez. | grafit | betik |
| MODO-6 | Tekil sorular uyaranları karışacak ve kolaydan zora gidecek biçimde dizilir; her set kolayla başlayıp zorla biter (üst düzey testte ortayla başlar). | titrasyon | betik |
| MODO-7 | 24 soruya (beceride 8) kadar tek test kurulur; daha çok soru türün aralığındaki testlere bölünür, her test A1–A10'u ayrı sağlar, açıklar sonraki teste aktarılır ve set uyaranları ile Tip'ler testten teste döndürülür ("tek blok" denirse bölünmez). | titrasyon | betik |
| MODO-8 | Programın hesabı yasakladığı ÖÇ'de (ör. KİM.10.1.9) hesap sorusu konmaz. | kobalt | betik |
| MODS-1 | Mod-S'de öğretmenin seçtiği sayılar aynen uygulanır, seçilmeyen eksenler Mod-O ile doldurulur. | titrasyon | betik |
| MODS-2 | Mod-S'de seçim toplamı soru sayısını tutmazsa motor soru yazmadan önce sorar ve cevap gelmeden soru yazılmaz. | femily | betik |
| MODS-3 | Öğretmen tercihi A2 Tip serisi, A3 oranı, A4, A5, A6, A7, A8 ve TK6'nın önüne geçer; ihlal gizlenmez, denetim satırında "⚠ öğretmen tercihi" olarak gösterilir. | titrasyon | betik |
| MODS-4 | Hiçbir öğretmen seçimi kapsam, program sınırı (M1–M4), A1–A2 harf dengesi ve serisi, A3 sıra kuralı, A9–A10, TK4 tekrar yasağı ve bilimsel doğruluğu kaldıramaz. | femily | okuma |
| MODS-5 | Uygulanamayan seçim (ör. görsel uyaranlı hesap Tip'i yok) uyarıyla bildirilir ve en yakın Tip önerilir. | titrasyon | betik |
| TK1 | Kitaptaki ÖÇ'lerin %100'ü en az bir öğrenme testinde sorulur; sonraki ÖÇ hiçbir testte sorulmaz ve sarmal test yalnız geriye bakar. | kobalt | okuma |
| TK3 | Her test A1–A10'a uyar; kitap genelinde harf dağılımı %20 ± 2 ve A en az %18, hiçbir Tip %30'u geçmez, öncüllü ≤ %40, olumsuz kök ≤ %15'tir. | titrasyon | betik |
| TK5 | Bir ÖÇ'nün ilk öğrenme testi 40/45/15, son testi 20/45/35 zorluktadır ve kitap ortalaması 30/45/25'te kalır; tek testi olan ÖÇ'de uygulanmaz. | titrasyon | betik |
| TK6 | Kitap genelinde grafik/tablo ≥ %20, görsel/deney ≥ %15, bağlamsız ≤ %25'tir. | titrasyon | betik |
| TK8 | Cevap anahtarı KP-Okul'da her testin altında, KP-TYT/AYT'de kitap sonundadır; kitap sonunda Test–ÖÇ–soru sayısı–Tip dağılımı kazanım tablosu bulunur. | femily | okuma |
| TK9 | Her soru için çözüm notu ve çeldirici gerekçesi havuzda tutulur ve kitapta karekod/bağlantı alanı bırakılır. | titrasyon | okuma |
| TK10 | Karnede ÖÇ bazında doğru/yanlış/boş verilir; sarmal testte eski ÖÇ'lerde düşüş varsa "tekrar et" listesi çıkarılır. | katalizor | okuma |
| TM-KONTROL-1 | Her testte dağılım modu (Mod-O / Mod-S) yazılır. | titrasyon | okuma |

### Test_Motoru_Taslak_Onay.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| TTür1 | Öğrenme Testi Sınıf1 sorulardan, 10–12 soruyla ve tek ÖÇ'den kurulur; sonda isteğe bağlı 2–3 soruluk mini set olabilir. | titrasyon | betik |
| TTür2 | Beceri/Bağlam Testi Sınıf3/4 sorularla 4 (tek set) ya da 6–8 (2 set) soru olur; 1. set otantik bağlam, 2. set veri uyaranıdır. | titrasyon | betik |
| TTür3 | Bölüm/Tema Testi 10–12 sorudur; bölümün her ÖÇ'si en az 1 kez sorulur, birleştirici soru en az %50'dir ve en az 1 set bulunur. | titrasyon | betik |
| TTür4 | Sarmal Test 8–10 sorudur; %60 güncel tema, %40 önceki temalardan gelir ve önceki her temadan en az 1 soru bulunur. | titrasyon | betik |
| TTür5 | (Öneri) Üst Düzey Test 6–8 soru, zorluk 0/40/60, en az %50 Tip3k/Tip6/Tip4-5 çoklu uyaranlı olur ve her tema sonunda 1 tane yer alır. | titrasyon | betik |
| KP-Okul | Okul kitabı profilinde sorular 5 seçeneklidir ve soru başına ≈1,5 dk süre hesaplanır. | titrasyon | betik |
| KP-TYT | KP-TYT profilinde 9–10 ÖÇ'leri 5 seçenekli, TYT diliyle ve soru başına ≈1,4 dk ile sorulur. | titrasyon | betik |
| KP-AYT | KP-AYT profilinde soru başına ≈1,1 dk hesaplanır ve kitap sonunda TTür4 biçiminde ön koşul taraması bulunur. | titrasyon | betik |
| TMT-1 | Test kitabı tema → bölüm → ÖÇ sırasını izler; her bölüm sonunda 1 Beceri/Bağlam ve 1 Bölüm testi, her tema sonunda Tema testi, 2. temadan itibaren Sarmal test gelir. | titrasyon | okuma |
| TMT-2 | ÖÇ başına öğrenme testi sayısı kᵢ = max(1, round(ÖÇ saati / 3)) ile hesaplanır; hesaplı/çok yasalı ÖÇ'ye gerekçesi yazılarak +1 eklenir. | titrasyon | betik |
| TMT-3 | Mod-O'da öğrenme testinde bağlam seti payı %25'tir, setler 2–4 sorudur ve 8 sorudan kısa testte set kurulmaz. | titrasyon | betik |
| A6 | Bağlamsız soru payı en çok %25'tir; testte en az 1 görsel ya da deney ve en az 1 grafik ya da tablo sorusu bulunur. | titrasyon | betik |
| A4 | Öncüllü soru oranı en çok %40'tır (Mod-O varsayılanı %30). | titrasyon | betik |
| A3 | Olumsuz kök oranı en çok %25'tir; ilk soru olumsuz olmaz ve iki olumsuz soru art arda gelmez. | titrasyon | betik |
| A8 | ÖÇ elverişliyse hesap sorusu oranı en az %15'tir (Mod-O varsayılanı %20); ÖÇ elverişsizse 0. | titrasyon | betik |
| A7 | Zorluk dağılımı kolay/orta/zor 30/45/25'tir. | titrasyon | betik |
| A5 | Hiçbir Tip testin %40'ını geçmez. | titrasyon | betik |
| TMT-4 | Bir bağlam setinde en çok 1 öncüllü ve 1 hesap sorusu bulunur. | titrasyon | betik |
| TMT-5 | Set öğrenme testinde sonda, bölüm/tema testinde ortada, beceri testinde başta yer alır. | titrasyon | betik |
| TMT-6 | Zorluk baştan sona kolaydan zora gider; set kendi içinde de zorlaşır ve tekil sorularda uyaranlar karışık dizilir. | titrasyon | betik |
| TMT-7 | 24 soruya kadar tek test kurulur; 25 ve üstü türün aralığındaki testlere bölünür, her test A1–A10'u ayrı sağlar ve öğretmen 'tek blok' derse bölünmez. | titrasyon | betik |
| TMT-8 | Bölünen testlerde uyaran, biçim ve zorluk açıkları sonraki teste aktarılır; set uyaranları ve Tip'ler testten teste döndürülür. | titrasyon | betik |
| TMT-9 | Test dağılımı test_plan.py ile hesaplanır; soru motoru da kısa testlerde aynı planlayıcıyı kullanır. | titrasyon | betik |
| TMT-10 | Mod-S'de öğretmenin seçtiği sayılar aynen uygulanır, seçilmeyen eksenler Mod-O ile doldurulur. | titrasyon | betik |
| TMT-11 | Mod-S seçimi soru sayısını tutmuyorsa motor soru üretmeden önce öğretmene sorar. | titrasyon | okuma |
| TMT-12 | Öğretmen tercihiyle A4, A5, A6, A7, A8 veya TK6 aşılırsa ihlal denetim satırında '⚠ öğretmen tercihi' olarak gösterilir. | titrasyon | betik |
| TMT-13 | Hiçbir öğretmen seçimi kapsam (sonraki ÖÇ), A1–A2 harf dengesi ve seri, A3 sıra kuralı, A9–A10 etiket ve anahtar, TK4 tekrar yasağı ve bilimsel doğruluğu kaldıramaz. | titrasyon | betik |
| TMT-14 | Uygulanamayan öğretmen seçimi uyarıyla bildirilir ve en yakın Tip önerilir. | titrasyon | okuma |
| TK1 | Kitaptaki ÖÇ'lerin %100'ü en az bir öğrenme testinde sorulur; sonraki ÖÇ hiçbir testte sorulmaz ve sarmal test yalnız geriye bakar. | titrasyon | betik |
| TK3 | Her test A1–A10'a uyar; kitap genelinde harf dağılımı %20 ± 2, A en az %18, hiçbir Tip %30'u aşmaz ve öncüllü ≤ %40'tır. | titrasyon | betik |
| TK5 | Bir ÖÇ'nün ilk öğrenme testi 40/45/15, son testi 20/45/35 zorlukta kurulur; kitap ortalaması 30/45/25'te kalır. | titrasyon | betik |
| TK6 | Kitap genelinde grafik/tablo ≥ %20, görsel/deney ≥ %15, bağlamsız ≤ %25'tir. | titrasyon | betik |
| TK9 | Her soru için çözüm notu ve çeldirici gerekçesi havuzda tutulur ve kitapta karekod/bağlantı alanı bırakılır. | titrasyon | okuma |
| TK10 | Karne ÖÇ bazında doğru/yanlış/boş verir ve sarmal testte eski ÖÇ'lerde düşüş varsa 'tekrar et' listesi çıkarır. | titrasyon | okuma |
| TMT-15 | Test çıktısında kullanılan dağılım modu (Mod-O/Mod-S) yazılır. | titrasyon | okuma |
| TMT-16 | Bağlam seti işlevseldir; metin okunmadan set soruları çözülemez. | grafit | kor-cozum + codex |
| TMT-17 | Tema tek bölümden oluşuyorsa tema testi bölüm testinin yerine geçer. | titrasyon | betik |
| TMT-18 | Sarmal test kitabın 2. temasından itibaren her tema sonunda yer alır. | titrasyon | betik |
| TMT-19 | ÖÇ ders saati tema ders saatinin temadaki ÖÇ sayısına bölünmesiyle hesaplanır. | titrasyon | betik |
| TMT-20 | Hesaplı ya da çok yasalı ÖÇ'ye eklenen +1 öğrenme testi kitap planında gerekçesiyle yazılır. | titrasyon | okuma |
| TMT-21 | Beceri/Bağlam testinde set payı %100'dür, setler 4 soruluktur; 1. set metin, 2. set deney verisi tablosu üzerinedir. | grafit | betik |
| TMT-22 | Bölüm/Tema testinde set payı %25 (Sınıf4) olur, tekiller Sınıf2 birleştirici ve kalan Sınıf1'dir. | titrasyon | betik |
| TMT-23 | Sarmal testte set yoktur ve soruların %70'i Sınıf1, %30'u Sınıf2'dir. | titrasyon | betik |
| TMT-24 | Üst Düzey Testte bağlamsız soru yoktur, set payı %50'dir ve metin içi Tip3k Karar sorusu önce gelir. | titrasyon | betik |
| TMT-25 | Mod-O öğrenme testinde uyaran payları bağlamsız %20, metin %25, görsel %15, deney %15, grafik %12,5, tablo %12,5 ve olumsuz kök %15'tir. | titrasyon | betik |
| TMT-26 | Ardışık setlerin uyaranı metin (3a/4a) ile veri (3b/4b: tablo, grafik, deney) arasında sırayla değişir. | grafit | betik |
| TMT-27 | Tekil sorular uyaran kovalarına en büyük kalan yöntemiyle dağıtılır ve setin uyaranı kendi kovasından düşülür. | titrasyon | betik |
| TMT-28 | Hesap soruları sırasıyla deney, grafik, tablo ve metin uyaranlarına yerleştirilir. | titrasyon | betik |
| TMT-29 | Öncüllü sorular sırasıyla metin (Tip1), bağlamsız (Tip3g), görsel (4a) ve deney (6c/6d) uyaranlarına yerleştirilir. | titrasyon | betik |
| TMT-30 | Olumsuz kök soruları sırasıyla bağlamsız (3a), görsel (4c) ve grafik (5c) uyaranlarına yerleştirilir. | titrasyon | betik |
| TMT-31 | Sorunun Tip'i uyaran × kök biçimi tablosundan çıkarılır ve çeşitlilik için döndürülür. | grafit | betik |
| TMT-32 | Öğretmen 'tek blok' derse 25 ve üstü soru testlere bölünmez. | titrasyon | betik |
| TMT-33 | KP-Okul kitabında Sınıf5 açık uçlu 'yazılıya hazırlık' sayfası yalnız isteğe bağlı olarak eklenir. | titrasyon | okuma |
| TMT-35 | Test kitabı deneme ve yazılı hazırlık içermez, bunlara yalnız bağlantı verir. | femily | okuma |
| TMT-37 | Beceri testi setindeki sorular tek ÖÇ'den gelir ve her biri farklı Tip'tedir. | grafit | betik |

### Test_Yapisi_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| A0 | Test adı verilmeden istenen 5 soruya kadar kısa istekte yalnız A9–A10 aranır; beceri testi (4–6 soru) bu kolaylığa girmez. | femily | okuma |
| TY-CELISKI | Sınıf kuralı test kuralından sıkıysa sınıf kuralı uygulanır (ör. Sınıf3 setinde aynı harf art arda gelmez; olumsuz kök havuzda %15, testte %25). | titrasyon | okuma |
| A1 | Cevap harfi dengesi: N ≥ 10'da her harf en az 1, en çok ⌈N/seçenek⌉+1 kez; N 5–9'da en az 4 farklı harf; havuz/kitap genelinde her harf %20 ± 2 ve A en az %18. | titrasyon | betik |
| A2 | Aynı cevap harfi art arda en çok 2 kez, aynı Tip art arda en çok 2 kez gelir (Tip'i öğretmen seçtiyse Tip serisi aranmaz). | titrasyon | betik |
| A3 | Olumsuz kök test başına en çok %25'tir, iki olumsuz kök art arda gelmez ve testin ilk sorusu olumsuz kök olmaz. | grafit | betik |
| A4 | Öncüllü (I-II-III) sorular testin en çok %40'ıdır. | grafit | betik |
| A5 | N ≥ 8'de en az 4 farklı Tip bulunur, hiçbir Tip %40'ı geçmez ve Tip3h en çok 2 kez kullanılır. | grafit | betik |
| A6 | N ≥ 8'de en az 1 grafik ya da tablo ve en az 1 görsel ya da deney bulunur; bağlamsız soru en çok %25'tir. | grafit | betik |
| A7 | Zorluk kolay %30, orta %45, zor %25 (±1 soru); ilk 2 soru kolay ya da orta, son çeyrekte en az 1 zor, set içinde kademeli (istisnalar: üst düzey test ve Konu Tarama 0/40/60, TK5). | titrasyon | betik |
| A8 | Programın hesap istediği ÖÇ'de en az %15 hesap sorusu (Tip3f, 5d, 6b) bulunur; GİS'te kitap genelinde denetlenir. | grafit | betik |
| A9 | Her soruda ÖÇ kodu, FBAB/KB kodu, Tip, Sınıf, zorluk ve cevap etiketi bulunur; test sonunda Soru–ÖÇ–Beceri–Tip–Zorluk–Cevap dağılım tablosu verilir. | kobalt | okuma |
| A10 | Cevap anahtarı test sonunda ya da sayfa altında (denemede yalnız öğretmen sayfasında) verilir; kısa istek dışında test üretildikten sonra A1–A3 otomatik denetlenir ve ihlal seçenek sırası karıştırılarak düzeltilir. | titrasyon | betik |
| A-KARISTIR | Harf dengesi için seçenek karıştırılırken sayısal seçeneklerde küçükten büyüğe sıra ve öncüllü seçeneklerde tekler→ikililer→üçlü sırası bozulmaz; bu durumda soru sırası değiştirilir. | titrasyon | okuma |
| B-KONU | Konu (ÖÇ) testi Sınıf1, 10–12 soru ve tek ÖÇ'dür; sonda isteğe bağlı Sınıf3 kurallarıyla 2 soruluk mini set olabilir. | grafit | okuma |
| B-BECERI | Beceri/Bağlam testi Sınıf3/4, 4–6 soru (tek set) ya da 8 soru (2 set × 4) olur; 1. set 3a otantik bağlam, 2. set 3b veri uyaranı ya da 4a/4b, her set kendi sayfasında. | grafit | okuma |
| B-TEMA | Tema testi Sınıf2, 10–12 soru; birleştirici soru ≥ %50, temanın her ÖÇ'si en az 1 kez ve en az 1 set içerir. | grafit | okuma |
| B-SARMAL | Sarmal test 8–10 soru, %60 güncel tema %40 önceki temalardır; önceki her temadan en az 1 soru gelir ve eski ÖÇ'ler yalnız kendi derinliğinde sorulur. | grafit | okuma |
| B-BRANS | Branş denemesi TYT 7, AYT 13 soru, müfredat sırasında, en az 4 farklı FBAB (kapsamda yoksa hepsi), en çok 1 set (2 soru) ve zorunlu Soru–Tema–Konu–ÖÇ–FBAB–Tip–Zorluk–Cevap tablosu içerir. | titrasyon | okuma |
| B-YAZILI | Yazılı (OYSS) Sınıf5, 6–7 ana soru (ya da MEB senaryosundaki sayı) ve 100 puandır; ÖÇ–Soru–Beceri ve puanlama tablosu bulunur. | grafit | okuma |

### Tip_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| TIPK-1 | Tip adı verildiğinde soru o tipin kartındaki kurallara göre üretilir; aile kuralıyla çelişkide tip kartı geçerlidir. | grafit | okuma |
| TIPK-2 | Deney düzeneği içeren soru her zaman Tip6, grafikli soru Tip5 olarak üretilir; Tip4'te grafik ve deney düzeneği kullanılmaz. | grafit | okuma |
| Tip1-Bağlam-2 | Tip1 bağlamı öğrencinin evde ya da günlük hayatta karşılaştığı bir ürün veya durumdur. | grafit | okuma |
| Tip1-Bağlam-3 | Tip1 bağlamı tam olarak bir kimyasal veri verir. | grafit | okuma |
| Tip1-Bağlam-6 | Tip1 bağlamı öncüllerin cevabını doğrudan yazmaz. | grafit | okuma |
| Tip1-Öncül-1 | Tip1'de üç öncül üç farklı görevi taşır: kavram, kullanım/uyarı, sağlık/güvenlik/sonuç. | grafit | okuma |
| Tip1-Öncül-2 | Tip1'de yanlış öncül her zaman gündelik bir kavram yanılgısıdır. | titrasyon | okuma |
| Tip1-Doğru | Tip1'de doğru öncül sayısı (1, 2, 3) havuzda dengelenir; tek bir sayı baskın olmaz. | titrasyon | okuma |
| Tip2-2 | Sol liste görselse Tip2d tercih edilir. | grafit | okuma |
| Tip2-Uyaran-3 | Tablo satırları karıştırılır; tablodaki sıra doğru eşleşmeyi vermez. | titrasyon | okuma |
| Tip2-Uyaran-4 | Sağ sütundaki öğeler dilbilgisi ya da uzunluk bakımından ipucu vermez. | argon | okuma |
| Tip2-Sayı | Tip2'de en az 3 eşleşme olur; 5 ve üzeri eşleşmede Tip2c ya da Tip2d kullanılır. | grafit | okuma |
| Tip2-Seçenek-1 | Tip2'de doğru cevap hiçbir zaman birebir sıra (1-a, 2-b, 3-c) değildir; birebir sıra yalnız çeldirici olabilir. | titrasyon | okuma |
| Tip2-Seçenek-2 | Tip2 seçeneklerinde listede bulunmayan kavram, meslek ya da ad yer almaz. | grafit | okuma |
| Tip2-Seçenek-3 | Her Tip2 seçeneği geçerli bir eşleştirmedir: her sol öğe tam bir sağ öğeyle eşleşir; boşta kalan sağ öğe açıkça belirtilir. | grafit | okuma |
| Tip2-Seçenek-4 | 3 eşleşmede olası 6 sıralamanın 5'i seçenek yapılır; 4 ve fazla eşleşmede en az iki çeldiricide eşleşmelerin bir kısmı doğrudur. | titrasyon | okuma |
| Tip3-Seçenek-2 | Tip3 seçenekleri farklı alt kavramları tarar; aynı yargının küçük farklarla tekrarı olmaz. | titrasyon | okuma |
| Tip3-Seçenek-4 | Tip3 seçenek uzunlukları benzerdir ve doğru seçenek en uzun olmaz. | titrasyon | okuma |
| Tip3a-2 | Tip3a ve diğer olumsuz kökler birlikte bir testin %25'ini, havuzun (kitabın) %15'ini geçmez. | titrasyon | betik |
| Tip3b-1 | Tip3b'de bağlam bir veri verir ve çeldiriciler doğru ama bu veriden çıkarılamayan bilgilerdir. | titrasyon | okuma |
| Tip3e-1 | Tip3e'de dört yanlış seçeneğin her biri farklı bir yanılgıya dayanır. | titrasyon | okuma |
| Tip3f-1 | Tip3f bağlamı 2–4 cümlelik sözel durumdur ve bütün sayısal veriler metindedir; görsel, tablo, grafik yoktur. | grafit | okuma |
| Tip3f-2 | Tip3f'de denkleştirme ayrı bir öğrenme çıktısıysa denklem denkleştirilmiş verilir. | grafit | okuma |
| Tip3f-5 | Tip3f'de her çeldirici gerçek bir hesap hatasıyla bulunur. | titrasyon | okuma |
| Tip3g-1 | Tip3g'de bağlam yoktur ya da tek satırlık giriştir; günlük bağlam varsa Tip1, görsel Tip4a, grafik/tablo Tip5a, deney Tip6c/6d olarak etiketlenir. | grafit | okuma |
| Tip3g-2 | Tip3g'de üç öncül konunun farklı alt başlıklarından seçilir. | grafit | okuma |
| Tip3h-1 | Tip3h seçenekleri beş kısa kavram/madde/örnektir ve aynı kategoriden ya da karıştırılan çiftlerden seçilir; görsel varsa Tip4d olur. | grafit | okuma |
| Tip3h-3 | Bir testte en çok 2 Tip3h sorusu bulunur. | titrasyon | betik |
| Tip3i-1 | Tip3i'de beş seçenek beş farklı sıralamadır ve en az biri eşitlik içerir; grafikliyse soru Tip5d olur. | grafit | okuma |
| Tip3i-2 | Tip3i'de doğru sıralama en az iki ilke ya da veri birlikte kullanılarak bulunur; çeldiriciler tek ilkeyi uygulayıp ötekini unutan sıralamalardır. | titrasyon | okuma |
| Tip3-Zorluk | Tip3'te alt tipe göre olağan zorluk düzeyleri yalnız rehberdir; planda yazan zorluk geçerlidir. | titrasyon | okuma |
| Tip4-AltTip | Tip4 alt tipi (a öncüllü, b sütunlu, c yargı, d kavram) belli olur ve seçenekler o alt tipin kurallarına uyar. | grafit | okuma |
| Tip4b-1 | Tip4b sütunlarında yalnız soruda geçen ya da konunun doğal kavram çiftleri kullanılır. | grafit | okuma |
| Tip4c-1 | Tip4c'de her seçenek görselin farklı bir bölümüne dayanır. | grafit | okuma |
| Tip4d-1 | Tip4d kavramları aynı kategoriden ya da karıştırılan çiftlerden seçilir. | titrasyon | okuma |
| Tip4-G-i | Algoritma/karar ağacı görselinde (G-i) her uç setteki en az bir soruda kullanılır. | krom | okuma |
| Tip5-Kaynak | Tip5 veri kaynağı (grafik/tablo) belli olur; belirtilmezse ikisi dönüşümlü kullanılır. | grafit | okuma |
| Tip5a-1 | Tip5a öncüllerinden en az biri hesap ya da karşılaştırma içerir. | grafit | okuma |
| Tip5b-1 | Tip5b sütun değerleri yalnız soruda listelenen öğelerdir. | grafit | okuma |
| Tip5c-1 | Tip5c'de her seçenek grafiğin farklı bir verisine dayanır. | grafit | okuma |
| Tip5-Grafik-7 | Tip5 bağlam paragrafı yalnız durumu tanıtır; sayısal veri yalnız grafikte bulunur. | grafit | okuma |
| Tip5-Tablo-7 | Eşleştirme listesi olan tablo Tip2, deney düzeneğiyle gelen veri tablosu Tip6 olarak etiketlenir. | grafit | okuma |
| Tip6-Sayı | Tip6 varsayılan olarak tek sorudur; kullanıcı açıkça set isterse birden fazla soru üretilir ve set kuralları uygulanır. | grafit | okuma |
| Tip6-AltTip | Tip6 alt tipi (a–e) belli olur ve seçilen seçenek biçiminin kuralları (öncüllü T01, cümle Tip3, sütunlu Tip2b/4b, sayısal sıralı) uygulanır. | grafit | okuma |
| Tip6-Metin-4 | Deney metninde sonuç yorumu verilmez; yalnız gözlem verilir. | grafit | okuma |
| Tip6-Bağlam-1 | Tip6'da disiplinler arası bağlam serbesttir ama ölçülen kimya bilgisidir. | grafit | okuma |
| TIPK-Aile | Tipli soru tipin ailesine göre tur ve ek_uyaran ile etiketlenir (Tip1 T01; Tip2 T03, görsel listede +T02; Tip3 Sözel, görsel +T02, veri +T03; Tip4 T02; Tip5 T03; Tip6 T02, veri tablosu +T03). | kobalt | betik |
| TIPK-Format | Dış kaynaktaki soru formatı adı eşleme tablosuna göre tipe atanır (beş cümle seçenekli → Tip3a–e, bağlamsız I-II-III → Tip3g, metin temelli problem → Tip3f, tablo yorumlama → Tip5 tablo, deney → Tip6). | kobalt | okuma |
| Tip1-Bağlam-4 | Tip1 bağlamında ambalaj uyarısı, kullanım talimatı ya da öneri biçiminde bir kullanım bilgisi verilmesi önerilir. | grafit | okuma |
| Tip1-Zorluk | Tip1 zorluk etiketi öncül işine uyar: K kavram öncülü doğrudan veriden çıkar, O kullanım öncülü bir ilkeyle yorumlanır, Z güçlü gündelik yanılgı ya da iki adımlı sonuç öncülü bulunur. | titrasyon | okuma |
| Tip2-Dönüşüm | Tip2 alt biçimi belirtilmezse dört biçim (a–d) havuzda dönüşümlü kullanılır. | titrasyon | betik |
| Tip2-Zorluk | Tip2 zorluk etiketi eşleştirme işine uyar: K tanım/sembol ↔ kavram, O örnek ↔ kategori, Z veri/denklem ↔ tür ya da yakın kavramları ayırt etme. | titrasyon | okuma |
| Tip3-Dönüşüm | Tip3 alt tipi belirtilmezse alt tipler havuzda dönüşümlü kullanılır. | titrasyon | betik |
| Tip3f-Zorluk | Tip3f zorluk etiketi işleme uyar: K tek formül (n = m/M_A), O iki dönüşüm, Z sınırlayıcı bileşen, verim, karışım ya da ters işlem. | titrasyon | okuma |
| Tip3g-3 | Bağlam setindeki öncüllü soru setin uyaranına göre tiplenir: gündelik metin Tip1, görsel Tip4a, grafik/tablo Tip5a, deney Tip6c/6d. | kobalt | okuma |
| Tip3h-4 | Kavram/örnek seçme sorusunda görsel varsa soru Tip3h değil Tip4d olarak üretilir. | kobalt | okuma |
| Tip3k-2 | Sınıf4'teki karar/uygulama sorusu için Tip3k alt biçimi tercih edilir. | grafit | okuma |
| Tip3l-2 | Sözel sütunlu seçenek görselliyse Tip4b, grafikliyse Tip5b olarak üretilir. | kobalt | okuma |
| Tip4-Dönüşüm | Tip4 alt tipi belirtilmezse dört alt tip (a–d) dönüşümlü kullanılır. | titrasyon | betik |
| Tip4-Çeldirici | Tip4 çeldiricileri görseli yanlış okuma, görseldeki tek örnekten genelleme, ters ilişki ya da karıştırılan kavramdan kurulur. | titrasyon | okuma |
| Tip4-Zorluk | Tip4 zorluk etiketi işe uyar: K görselden doğrudan okuma, O okunanı bir ilkeyle yorumlama, Z örüntüden genel kurala ulaşma ya da istisnayı açıklama. | titrasyon | okuma |
| Tip5-Dönüşüm | Tip5 alt tipi belirtilmezse dört alt tip (a–d) dönüşümlü kullanılır. | titrasyon | betik |
| Tip5-Çeldirici | Tip5 çeldiricileri yanlış eksen/seri/kılavuz okuma, durum karışıklığı, oran-miktar karışıklığı, eksik sayım, eğim yorumu hatası ya da ters sıralamadan kurulur. | titrasyon | okuma |
| Tip5-Zorluk | Tip5 zorluk etiketi işe uyar: K tek değer okuma ya da doğrudan karşılaştırma, O okunanla tek adımlı hesap ya da ilke yorumu, Z çok adımlı hesap, eğim anlamı, eksen şablonu ya da çok seri yorumu. | titrasyon | okuma |
| Tip6-Dönüşüm | Tip6 alt tipi belirtilmezse alt tipler (a–e) dönüşümlü kullanılır. | titrasyon | betik |
| Tip6-Çeldirici | Tip6 çeldiricileri gözlemi yanlış değişimle ilişkilendirme, kütle korunumunda bileşen unutma, seyreltme adımını kaydırma, düzenekte ters ilişki, özellik sırasını ters kurma ya da değişken karışıklığından kurulur. | titrasyon | okuma |
| Tip6-Zorluk | Tip6 zorluk etiketi alt tipe uyar: K Tip6a doğrudan gözlem-kavram, O Tip6c/6e düzenek işleyişi ya da tek değişkenli karşılaştırma, Z Tip6b çok adımlı hesap ya da Tip6d çok bilgili çıkarım. | titrasyon | okuma |

### izotop/2026-12-13_Femily_talimati.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| FT6-2 | HATIRLA yalnız gerekli ön bilgi için kullanılır. | karbon | okuma |
| FT6-4 | Bilgi küçük parçalarla verilir, uygun aşamada uygulama yaptırılır. | karbon | okuma |
| FT6-5 | Henüz anlatılmamış bilgi öğrenciden istenmez. | karbon | okuma |
| FT7-2 | Varsayılan biçim beş seçeneklidir. | grafit | betik |
| FT7-5 | Bir soruda farklı bilgilerin birlikte kullanılmasına önem verilir. | grafit | okuma |
| FT7-7 | Seçenekler kısa ve paraleldir. | titrasyon | okuma |
| FT7-10 | Cevap anahtarı dengeli dağılır. | titrasyon | betik |
| FT7-11 | Grafik, tablo, deney, tanecik modeli ve günlük yaşam temsilleri çeşitlenir. | grafit | okuma |
| FT7-12 | Basit bilgi ve üst düzey yorum soruları dengelenir. | titrasyon | okuma |
| FT7-13 | Tablo doldurma, eşleştirme ve çizim etkinlikleri korunur. | grafit | okuma |
| FT7-14 | Serbest açıklama ve gerekçe isteyen klasik soru yalnız kullanıcı isteyince yazılır. | grafit | okuma |
| FT8-2 | Her bağlam gerçekçi bir durum, amaç ya da problem içerir. | grafit | okuma |
| FT8-5 | Sorular farklı kaynaklardaki verileri birleştirmeyi gerektirir. | grafit | okuma |
| FT8-6 | Bağlam kaldırılınca soru yine çözülüyorsa bağlam yeniden tasarlanır. | grafit | okuma |
| FT8-7 | Aynı bağlamın soruları farklı çıkarımlar yaptırır. | grafit | okuma |
| FT8-8 | Bir sorunun cevabı diğerinin çözümü için zorunlu olmaz. | grafit | okuma |
| FT8-10 | Çeldiriciler bağlam verisinin yanlış yorumundan üretilebilir. | titrasyon | okuma |
| FT1-7 | Her çeldiricinin temsil ettiği öğrenci hatası kaydedilir. | titrasyon | okuma |

### projeler/FerrumOne.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| F1-4 | 12. sınıf OYSS kapsamında sayılmaz (Deneme taslağındaki 12. sınıf OYSS hükmüyle çelişir; kontrol edilmeli). | kobalt | okuma |
| F1-7 | 10. sınıf 1. dönem 1. yazılı senaryo sayısı OYSS hazırlığından önce MEB tablosundan doğrulanır. | kobalt | kaynak-acma |
| F1-8 | Soru yazmadan önce ÖÇ ve süreç bileşeni okunur; ilerideki ÖÇ'lerden soru kurulmaz. | grafit | okuma |
| F1-9 | Hesap yalnız programın izin verdiği ÖÇ'de kullanılır. | grafit | okuma |
| F1-10 | Soru künyesinde Sınıf1–5, T01–T03 ve uyaran, Tip1–6 ayrı izlenir; ÖÇ, FBAB/KB beceri kodu, zorluk ve cevap da yazılır. | grafit | betik |
| F1-11 | Pilotun altı maddelik ödevi FeWrite Konu/ÖÇ testi olarak kullanılacaksa 10–12 soruluk yapıya uyarlanır. | titrasyon | betik |
| F1-12 | Kimya Konu Denemesi ve GİS 9–10 için 7 soru/10 dk, 11–12 için 13 soru/15 dk kurulur; pilotun 5 soru/15 dk yapısı kullanılmaz. | titrasyon | betik |
| F1-13 | GİS 'her bölüm konusundan bir soru' ile değil, önceki sınıflar dahil işlenmiş konulara YKS ağırlıklarını ölçekleyen sarmal ölçümle kurulur. | titrasyon | betik |
| F1-14 | OYSS hazırlığında geçerli MEB senaryosunun soru sayısı, 100 puan ve kısmi puan rubriği esas alınır. | titrasyon | kaynak-acma |
| F1-15 | OYSS hazırlık provasında resmî yıl ve senaryo kullanılır; okul geneli uygulama, ülke geneli sınav ve hazırlık materyali karıştırılmaz. | kobalt | kaynak-acma |
| F1-2~2 | Pilot Excel'deki açık uçlu deneme/GİS ve 4 seçenekli ödev maddeleri FeWrite'a doğrudan aktarılmaz; FeWrite denemesi 5 seçenekli ve netlidir. | titrasyon | okuma |
| F1-4~2 | 12. sınıf OYSS kapsamında değildir (DTO-13 ile çelişir; kullanıcıya sorulmalı). | kobalt | kaynak-acma |
| F1-7~2 | Simülasyon varsa öğretmen akışında testten önce gelir. | neon | okuma |
| F1-10~2 | Soru yazılmadan önce ÖÇ ve süreç bileşeni okunur. | grafit | kaynak-acma |
| F1-11~2 | Soru künyesinde Sınıf1–5, T01–T03 ve uyaran, Tip1–6 ayrı alanlar olarak ve ÖÇ, FBAB/KB beceri kodu, zorluk ve cevapla birlikte tutulur. | grafit | betik |
| F1-13~2 | GİS'te 'her bölüm konusundan bir soru' kuralı kullanılmaz; YKS ağırlıklı sarmal dağılım uygulanır. | titrasyon | betik |
| F1-17~2 | OYSS hazırlık provasında resmî yıl ve senaryo kullanılır. | kobalt | kaynak-acma |

### projeler/FerrumOne_Sohbetlerden.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| F1S-2~2 | FerrumOne demosundaki Codex taslağı test ve açık uçlu sorular FeWrite standardından geçmeden kullanılmaz. | grafit | betik |

### projeler/Ferrum_09-03_Ders_Akisi_v1.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DA-4 | Soruya geçiş, öğretmenin şekli gösterip 'Neden böyle oluyor?' sorusunu öğretilen bilgiyle yanıtlayabildiği noktada yapılır; sütun sonu, madde ya da soru adedi bunu belirlemez. | karbon | okuma |
| DA-11 | Her yanlış seçenek bir kimya yanılgısını görünür kılar ve öğrencinin hangi iki kavramı karıştırdığı bir cümleyle söylenebilir. | titrasyon | okuma |
| DA-12 | Zorluk gereksiz işlem, dolambaçlı Türkçe ya da ipucu veren seçenek uzunluğuyla artırılmaz. | titrasyon | okuma |
| DA-13 | Soru görselinde öğrencinin bulacağı yön, sayı veya ilişki etiketle verilmez (anlatım görselinde gösterilebilir). | krom | okuma |
| DA-15 | Görsel kaldırıldığında aynı yoldan çözülen soruda görselsiz sade metin seçeneği değerlendirilir. | grafit | okuma |
| DA-20 | Normal UYGULA sorusu tek başına çözülebilir. | grafit | kor-cozum + codex |
| DA-21 | Ortak veriye bağlı sorular BAĞLAM KUR içinde yer alır ve farklı sonuçlara ulaşır. | grafit | okuma |
| DA-22 | Örnek dizgideki soru sayısı her bağlam için kota sayılmaz. | grafit | okuma |
| DA-27 | Sonraki dizgide toplam cevap harfi dağılımı kontrol edilir. | titrasyon | betik |
| DA-34 | Teslim öncesi her uygulamanın cevabı için gereken bilginin daha önce öğretildiği ve açığa çıkardığı yanlış düşünce belirlenir. | grafit | okuma |
| DA-35 | Teslim öncesi her uygulamada bir önceki uygulamaya göre öğrencinin kararının değiştiği kontrol edilir. | grafit | okuma |
| F93-1 | Yazmadan önce önceki sayfa okunur; öğrencinin bildiği yeniden ders hâline getirilmez, köprü gerekiyorsa tek cümleyle kurulur. | karbon | okuma |
| F93-2 | Soruya geçiş yerini öğretmenin anlatacağı ilişki belirler; sütun sonu, madde ya da soru adedi belirlemez. | karbon | okuma |
| F93-8 | Her yanlış seçenek için öğrencinin karıştırdığı iki kavram bir cümleyle söylenebilir. | titrasyon | okuma |
| F93-10 | Seçenek uzunluğu doğru cevaba ipucu vermez. | titrasyon | okuma |
| F93-11 | Soru görselinde öğrencinin bulacağı yön, sayı ya da ilişki etiketle verilmez. | krom | okuma |
| F93-13 | Görsel kaldırıldığında da aynı yoldan çözülen soruda sade metin seçeneği değerlendirilir. | grafit | okuma |
| F93-20 | Ortak veriye bağlı sorular BAĞLAM KUR içinde yer alır ve her biri farklı bir sonuca ulaşır. | grafit | okuma |
| F93-21 | Son dizgideki soru ya da bağlam sayısı kota olarak kullanılmaz. | grafit | okuma |
| F93-24 | Cevap harfi dağılımı için onaylı doğru cevap ya da bilimsel içerik değiştirilmez. | titrasyon | okuma |
| F93-29 | Teslimden önce her uygulama için gereken bilginin önceden öğretildiği ve hangi yanlış düşünceyi açığa çıkardığı kontrol edilir. | grafit | okuma |

### projeler/Ferrum_Konu_Yazimi_Sohbetlerden.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| FKY-6 | 'Tek bağlamdan 2–3 soru' isteğinde kısa gerçek hayat metni ile bir görsel ya da grafik üzerine farklı türde sorular yazılır. | grafit | okuma |
| FKY-15 | Konu sırası MEB kitabının sırasıdır; sonraki anlatımda gereken kavram başa alınır. | karbon | kaynak-acma |
| FKY-24 | Öğretilmemiş kavram soruda, bağlamda ve görselde geçmez. | grafit | okuma |
| FKY-25 | MEB sayfasındaki ve karekodlardaki her soru çözülebilecek kadar konu öğretilir. | karbon | kaynak-acma |
| FKY-26 | Programda olmasa da gereken ortaokul bilgisi HATIRLA'ya girer; HATIRLA zorunlu değildir. | karbon | okuma |
| FKY-30 | Önce boş tablo, eşleştirme, D/Y, artar-azalır-değişmez, veriden grafik ya da hesap kutusu; sonra beş seçenekli ve öncüllü sorular gelir. | grafit | okuma |
| FKY-32 | Öncüllerden biri tanım, biri görsel yorumu, biri yanılgı üzerine kurulur. | grafit | okuma |
| FKY-33 | Sorular tek kavram → iki kavram → özel durum sırasıyla zorlaşır. | grafit | okuma |
| FKY-37 | BAĞLAM KUR tek ana görsel, grafik ya da kısa metin üzerine 2–3 soru içerir; 6 soru yalnız istenince. | grafit | okuma |
| FKY-38 | BAĞLAM KUR işlenen sayfaları kapsar. | grafit | okuma |
| FKY-39 | BAĞLAM KUR olayı günlük hayatta kalır, okul deneyine dönmez. | grafit | okuma |
| FKY-40 | Bağlam setindeki sorular birbirinin cevabını vermez. | grafit | kor-cozum + codex |
| FKY-54 | Gaz yasalarında sayısal tablo değil işlemsiz yorum kullanılır. | grafit | okuma |
| FKY-55 | Metin kısa tutulur ama temel kavram eksik bırakılmaz. | karbon | okuma |
| FKY-5~2 | Tek bağlamdan yazılan 2–3 soru kısa gerçek hayat metni ya da tek görsel/grafik üzerine kurulur ve farklı türde olur. | grafit | okuma |
| FKY-7~2 | Her basamak bir bilgi öğretir, sorusunu sorar ve sonra sonrakine geçer. | karbon | okuma |
| FKY-16~2 | Konu içi öncüllü soruda öncüllerden biri tanım, biri görsel yorumu, biri yanılgı üzerinedir. | grafit | okuma |
| FKY-17~2 | UYGULA soruları tek kavram → iki kavram → özel durum sırasıyla ilerler ve maddeler çeşitlidir. | grafit | okuma |
| FKY-19~2 | BAĞLAM KUR'da soru sayısı varsayılan 2–3'tür; 6 soru yalnız istenince yazılır. | grafit | okuma |
| FKY-20~2 | BAĞLAM KUR o ana kadar işlenen sayfaları kapsar. | grafit | okuma |
| FKY-22~2 | BAĞLAM KUR soruları birbirinin cevabını vermez. | grafit | okuma |
| FKY-29~2 | Konu metni kısa tutulur ama temel kavram eksik bırakılmaz. | karbon | okuma |

### projeler/Ferrum_Yayinlari.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| FY-1 | KİM.10.1.9–10.1.10 sorularında hesap yapılmaz. | grafit | okuma |
| FY-6 | Denge setinde sorular birbirini ele vermez ve sıcaklık ile katalizör etkisi hesapsız sorulur. | grafit | okuma |
| FY-12 | Eski müfredat yalnız tarihsel referanstır, güncel kapsam kanıtı sayılmaz. | kobalt | okuma |
| FK-032a | Hatırla gerektiğinde zorunlu ortaokul ön bilgisini kısa biçimde yeniden kurar. | karbon | okuma |
| FK-032c | Ferrum Uygula yalnız o ana kadar öğretilen bilgi ve verilen veriyle çözülebilir. | grafit | kor-cozum + codex |
| FK-038 | Referans sayfa, soru ve görsel sayıları kota oluşturmaz. | femily | okuma |
| FK-039b | Tablo doldurma, eşleştirme, çizim ve resmî süreç performansı görevleri korunur. | grafit | okuma |
| FK-039e | Her çeldirici tanımlı bir düşünme hatasına bağlıdır. | titrasyon | okuma |
| FK-036a | Uyaran çözüm için işlevsel kanıt taşır; bağlamı kaldırma testi, 17 ölçüt ve tasarım fişiyle sınanır. | grafit | okuma |
| FK-036b | Ortak sette her madde kendi başına çözülebilir. | grafit | kor-cozum + codex |
| FK-044 | Bağlamlı soru durum → koşul/veri → düşünme işlemi → kanıtlı sonuç mantığıyla kurulur. | grafit | okuma |
| FY-27 | Soru kaydında çıktı/süreç, ön koşul, beceri, güçlük, doğru cevap, çözüm ve seçenek bazında hata kodu tutulur. | grafit | okuma |
| FY-29 | FeWrite Sınıf1 Ferrum UYGULA ile, Sınıf3 BAĞLAM KUR ile eşlenir. | grafit | okuma |
| FY-32 | Öncüller birbirinden bağımsızdır. | grafit | okuma |
| FY-33 | Görselden çıkarılacak sonuç soru kökünde verilmez. | grafit | okuma |
| FY-34 | Tersinirlik sorusunda çift okun cevabı ele verip vermediği kontrol edilir. | grafit | okuma |
| FY-5~2 | Denge setinde sorular birbirinin cevabını ele vermez. | grafit | okuma |
| FY-6~2 | Denge sorularında sıcaklık ve katalizör etkisi hesapsız sorulur. | grafit | okuma |
| FY-10~2 | Deneme bir belirtke tablosuna, soru seçimine ve kalibrasyona dayanır. | titrasyon | okuma |
| FY-14~2 | Soru bankaları ÖDK hattını izler ve ödev sistemine bağlanır. | titrasyon | okuma |
| FY-21~2 | Referans kaynaktaki sayfa, soru ve görsel sayıları kota oluşturmaz. | karbon | okuma |
| FY-22~2 | Varsayılan soru biçimi beş seçenekli ya da seçenekleri gösterilmeyen öncüllü sorudur. | grafit | okuma |
| FY-23~2 | Serbest kısa cevap, açıklama ya da gerekçe isteyen klasik soru yalnız açık kullanıcı talebiyle yazılır. | grafit | okuma |
| FY-28~2 | Uyaran çözüm için işlevsel kanıt taşır. | grafit | okuma |
| FY-30~2 | Bağlamlı soruya bağlamı kaldırma testi, 17 ölçüt ve tasarım fişi uygulanır (FK-036). | grafit | okuma |
| FY-31~2 | Bağlam durum → koşul/veri → düşünme işlemi → kanıtlı sonuç mantığıyla kurulur (FK-044). | grafit | okuma |
| FY-60 | FeWrite Sınıf1–4 soruları çoktan seçmelidir ve T01 öncüllü soruda A–E seçenekleri görünür. | grafit | okuma |
| FY-61 | Sınıf5 puanlı açık uçlu soru yalnız OYSS profilinde kullanılır. | grafit | okuma |
| FY-62 | FeWrite testinde dağılım, harf serileri, öncül ve olumsuz kök oranları ile metadata FeWrite test standardından okunur. | titrasyon | betik |
| FY-66 | Denge sorularında öncüller birbirinden bağımsızdır. | grafit | okuma |
| FY-67 | Görselden çıkarılması beklenen sonuç soru kökünde verilmez. | grafit | okuma |

### skills/baglam-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BAGLAM-1 | Olay sorudan önce seçilir; sonradan eklenen süs olay kabul edilmez. | grafit | okuma |
| BK10-BK13a | Bankadaki kayıt düz metin ya da basit tabloyla soruya taşınmaz; amacı ve koşulları olan bir hikâye sahnesine çevrilir. | grafit | okuma |
| BK10-BK13d | Kök metni, görseli ve tabloyu birleştirir. | grafit | okuma |
| BAGLAM-2 | Bağlam setleri (Sınıf3, Sınıf4), OYSS (Sınıf5), BAĞLAM KUR, Tip1, olaylı Tip3, Tip6 ve gerçek veriyle kurulan Tip5 bağlamlı; tanecik modeli, X–Y–Z maddeleri, soyut tablo/grafik, tanım, adlandırma ve denkleştirme soruları bağlamsız kurulur. | grafit | okuma |
| BAGLAM-6 | Her olaya KART, Olay, Sahne, Veri, Sorular, Kanıt, Yanılgı ve Sınır satırlarından oluşan bir bağlam kartı yazılır. | grafit | okuma |
| BAGLAM-7 | Kartın Olay satırı tek soruda 2–4, sette 3–6 cümledir; kim, amaç, yapılan, görülen/ölçülen, sabitler ve verilen kabulleri içerir; nedeni ve yasanın adını içermez. | grafit | okuma |
| BAGLAM-10 | Kanıt satırında her soru, öncül ve seçenek kullandığı parçaya bağlanır; her soruda en az bir yargı iki kaynağı birleştirir ve hiçbir parça boşta kalmaz. | grafit | okuma |
| BAGLAM-11 | Yanılgı satırında 2–4 olay yanılgısı yazılır, çeldiriciler bunlardan çıkar ve aynı yanılgı sette bir kez kullanılır. | titrasyon | okuma |
| BAGLAM-12 | Sınır satırına kaydın 'Dikkat' satırı aynen ve programın bu çıktıda yasakladığı şeyler yazılır. | kobalt | okuma |
| BAGLAM-13 | Sorunun cevabı olayda yazıyorsa olaydan neden çıkarılır, yalnız gözlem bırakılır. | grafit | okuma |
| BK2 | Setteki bir soru diğerinin cevabını veriyorsa değiştirilir. | grafit | okuma |
| BAGLAM-14 | Kurgu ölçüm olaydaki kişi tarafından olaydaki nesneyle yapılır; hikâyenin yanına ayrı laboratuvar deneyi eklenmez. | grafit | okuma |
| BAGLAM-17 | Sette değişken kontrolü, model değerlendirme (kasıtlı eksik model) ya da yeni koşula aktarma sorusu bulunup bulunmadığı denetlenir. | grafit | okuma |
| BAGLAM-19 | Bağlam kartından programın istemediği hesap ve sonraki çıktının bilgisi atılır. | kobalt | okuma |
| BAGLAM-22 | Kartta olmayan bilgi soruya girmez; gerekiyorsa önce karta eklenir ve kart yeniden sınanır. | grafit | okuma |
| BAGLAM-24 | Seçeneklerde olaydaki bilgiyi yineleyip cevabı ele veren söz çıkarılır. | titrasyon | okuma |
| BAGLAM-25 | Gerekçesi tek başına yanlış olan seçenekler olaya bağlı yanılgılarla değiştirilir. | titrasyon | okuma |
| BAGLAM-26 | Kayıtta sorulacak nedeni anlatan cümle bağlam kartına girmez. | grafit | okuma |
| BAGLAM-34 | Soru fikri program sınırında kalır; aşan kısım D satırına yazılır. | kobalt | okuma |
| BAGLAM-43 | Tanecik modeli, X–Y–Z maddeleri, soyut tablo ve grafik, tanım, adlandırma ve denkleştirme soruları bağlamsız kalır. | grafit | okuma |
| BAGLAM-44 | Test planındaki setler ile 'Metin/günlük hayat' ve 'Deney' satırları bağlam isteyen sütuna girer; bağlam isteyen soru yoksa Besle durur. | grafit | okuma |
| BAGLAM-47 | Kartın Olay satırında nedenin ve yasanın adı yazılmaz. | grafit | okuma |
| BAGLAM-48 | Kartın Sorular satırında her soru için süreç bileşeni, ne sorulduğu, olayın hangi bilgisiyle çözüldüğü ve cevap yazılır. | grafit | okuma |

### skills/deneme-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DENEME-1 | Deneme dağılımı tahminle değil betikle hesaplanır ve YKS konu oranı birebir korunur. | titrasyon | betik |
| DENEME-2 | P-TYT (9–10. sınıf) kimya bloğu 7 soru, 5 seçenek ve yaklaşık 10 dakikadır. | titrasyon | betik |
| DENEME-3 | P-AYT (11–12. sınıf) kimya bloğu 13 soru ve yaklaşık 15 dakikadır. | titrasyon | betik |
| DENEME-4 | P-OYSS senaryo kadar soru, toplam 100 puan, açık uçlu ya da kısa cevaplıdır. | grafit | okuma |
| DENEME-5 | Kullanıcı kararı: 9–10. sınıfın her denemesi TYT, 11–12'nin her denemesi AYT dağılımındadır; konu denemesi ve GİS de bu blok uzunluğunu kullanır. | titrasyon | betik |
| DENEME-6 | Eksik deneme parametreleri türün kuralından türetilir ve başta yazılır. | titrasyon | okuma |
| DENEME-7 | GİS ve 9–11. sınıf DTür4 dağılımı dagilim.py ile yalnız işlenen konulardan, yarım konular 'K6:5/7' biçiminde ölçeklenerek hesaplanır. | titrasyon | betik |
| DENEME-8 | AYT'de ön koşul havuzu sabit 2 soru alır. | titrasyon | betik |
| DENEME-9 | Birden çok denemede (--adet > 1) kitap toplamı korunur ve küçük konular denemelere döndürülür. | titrasyon | betik |
| DENEME-10 | Konu denemesinde (DTür1) konunun her ÖÇ'si en az 1 kez sorulur (ÖÇ blok sayısını aşarsa kitaba dağıtılır); ÖÇ başına soru sınırı yoktur ve aynı ÖÇ'nün farklı süreç bileşenleri sorulur. | titrasyon | betik |
| DENEME-11 | OYSS hazırlıkta (DTür3) kullanıcıdan o yılın MEB senaryo tablosu istenir ve her senaryo bir prova yazılı olur; tablo gelmezse işlenen ÖÇ'lerden 6 ana soru (100 puan) yazılır ve 'senaryo varsayımı' denir. | kobalt | kaynak-acma |
| DENEME-12 | DTür4 tam deneme §1b tablosuna birebir uyar (TYT 120 soru/165 dk, AYT 160 soru/180 dk). | titrasyon | betik |
| D5 | 7 soruluk blokta ÖÇ başına 1 (zorunluysa 2), 13 ve 20 soruluk blokta ÖÇ başına en çok 2 soru olur; konu denemesinde sınır yoktur ve plan tablo olarak gösterilir. | titrasyon | betik |
| DENEME-13 | Denemede bağlam isteyen sorulara ve sete baglam-motoru Besle ile kart hazırlanır; model, tablo ya da grafikle kurulan soru bağlamsız kalabilir. | grafit | okuma |
| DENEME-14 | Denemede birbirinden farklı ve tek soruda 1–3 cümlede anlatılabilen olaylar seçilir (set daha uzun olabilir). | grafit | okuma |
| DENEME-15 | OYSS'de her ana soruya bir bağlam verilir. | grafit | okuma |
| D7 | Deneme soruları müfredat sırasına göre dizilir. | titrasyon | betik |
| DENEME-16 | Deneme zorluk dağılımı 30/45/25'tir (Konu Tarama'da 0/40/60). | titrasyon | betik |
| D8 | Denemenin ilk sorusu kolay ya da orta, son iki sorudan biri zordur. | titrasyon | betik |
| DENEME-17 | Deneme test_denetle.py --mod deneme (konu denemesinde --mod konu, GİS'te --mod gis) ile denetlenir. | titrasyon | betik |
| D6-a | Denemede aynı cevap harfi en çok 2 kez (13 soruluk blokta 3 kez) kullanılır. | titrasyon | betik |
| D6-b | Denemede art arda aynı cevap harfi gelmez. | titrasyon | betik |
| D6-c | Denemede her cevap harfi en az 1 kez kullanılır. | titrasyon | betik |
| D13 | GİS'te hesap oranı (A8) tek denemede değil kitap genelinde aranır. | titrasyon | betik |
| DENEME-18 | Deneme kitabı bitince bütün denemeler --mod kitap ile harf payı, hesap, tekrar ve hiç sorulmayan ÖÇ için birlikte denetlenir. | titrasyon | betik |
| D10-D12 | Öğretmen bölümünde süre, cevap anahtarı, bağlam satırı, Soru–Tema–Konu–ÖÇ–FBAB–Tip–Zorluk–Cevap kazanım tablosu ve karne alanları (TYT/AYT 4Y=1D net, ÖÇ bazında D/Y/B, tekrar listesi) verilir. | titrasyon | okuma |
| D9-c | Deneme kitabında kapsamdaki ÖÇ'lerin %100'ü en az bir kez sorulur. | titrasyon | betik |
| DENEME-20 | OYSS kitapçığında her prova başlık (yazılı, senaryo no), puanlı sorular ve cevap alanları içerir; öğretmen bölümünde puanlama anahtarı ve ÖÇ–Soru–Beceri tablosu bulunur. | grafit | okuma |
| DENEME-26 | Deneme yazılırken her istekte yazmadan önce Mufredat_ve_MEB_Mantigi.md okunur, programın istemediği hesap sorulmaz; istenirse uyarılıp hesapsız benzeri önerilir. | kobalt | okuma |
| DENEME-28 | Konu denemesinde (DTür1) ÖÇ başına soru sınırı yoktur ve aynı ÖÇ'nün farklı süreç bileşenleri sorulur. | titrasyon | okuma |
| DENEME-29 | OYSS hazırlıkta MEB senaryo tablosu gelmezse işlenen ÖÇ'lerden 6 ana soru (100 puan) yazılır ve 'senaryo varsayımı' diye belirtilir. | grafit | okuma |
| DENEME-30 | Konu → ÖÇ → soru planı yazımdan önce tablo olarak gösterilir. | titrasyon | okuma |
| DENEME-32 | Karne alanlarında net TYT/AYT'de 4 yanlış = 1 doğru ile hesaplanır, ÖÇ bazında D/Y/B ve tekrar listesi verilir. | titrasyon | okuma |
| DENEME-33 | Öğretmen bölümünün denetim satırında harf dağılımı, olumsuz/öncüllü/hesap, Tip sayısı, zorluk K/O/Z ve D5/D6 sonucu yazılır. | titrasyon | betik |

### skills/denetim-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| S6 | Tartışmalı eleştiride kimya bilmeyen çözücü, kimya öğretmeni ve MEB karşılığını arayan üç denetçi oylar; en az ikisi haklı derse soru yeniden yazılır. | femily | kor-cozum + codex |
| DENETIM-21 | Tartışmalı eleştiride üç denetçiden en az ikisi haklı derse soru yeniden yazılır. | grafit | okuma |

### skills/konu-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KONU-7 | Konu anlatımındaki soru, bağlam ve görsel programın yasakladığı hesap/kavramı içermez ve yalnız öğrencinin o satıra kadar öğrendiğini kullanır. | karbon | okuma |
| KONU-17 | Konu biçiminde başlık sırası katalog §10 ve MEB kitabından çıkarılır; sonraki anlatımda gereken kavram başa alınır. | karbon | kaynak-acma |
| KM2 | MEB sayfasındaki her soru Ferrum konu metniyle çözülebilmelidir. | karbon | kaynak-acma |

### skills/soru-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| SORU-2 | Her istekte yazmadan önce Mufredat_ve_MEB_Mantigi.md okunur ve programın istemediği hesap sorulmaz; kullanıcı isterse uyarılır ve aynı konunun hesapsız sorusu önerilir. | kobalt | okuma |
| SORU-4 | İstek ders, sınıf düzeyi, hedef ÖÇ, soru sınıfı, tür, tip, zorluk, test türü ve sayı parametrelerine çevrilir; eksikler makul varsayılanla doldurulup çıktının başında tek 'Varsayım:' satırında yazılır. | grafit | okuma |
| SORU-5 | Hedef ÖÇ belirsizse varsayım yapılmaz, kullanıcıya sorulur. | kobalt | okuma |
| SORU-6 | Hedef ÖÇ'den sonraki çıktılar hiçbir soru sınıfında sorulmaz; ön bilgi kullanılabilir ama ölçülmez. | kobalt | okuma |
| SORU-7 | Aynı temadaki önceki çıktı yalnız hedef çıktı ona dayanıyorsa ve yalnız ara adım olarak kullanılır. | kobalt | okuma |
| SORU-8 | Sınıf2 ve Sınıf4 sorularında önceki çıktılardan en az biri hedef çıktıyla birleştirilir. | grafit | okuma |
| SORU-9 | Kök, seçilen Tip kartındaki kök kalıplarından biridir; Tip verilmemişse ÖÇ'nün beceri fiiline uygun Tip seçilir. | grafit | okuma |
| SORU-10 | Kimyada bağlamlı soru yazılırken baglam-motoru Besle adımları uygulanır ve soru bağlam kartından yazılır (kullanıcı bağlamsız istemedikçe). | grafit | okuma |
| SORU-13 | Zorluk metni uzatarak değil adım sayısıyla (K/O/Z) ayarlanır. | titrasyon | okuma |
| SORU-14 | Her çeldirici Yazım Standardı 0.3'teki çeldirici kaynaklarından (1–8) birine dayanır. | titrasyon | okuma |
| SORU-18 | Test (6 ve üstü soru ya da test adıyla istenen) JSON'a dökülüp test_denetle.py --mod test (öğretmen seçiminde --ogretmen) ile denetlenir ve tüm ✗ düzeltilir; betik yoksa A1–A8 elle sayılır. | titrasyon | betik |
| SORU-19 | Harf dengesi için seçenekler karıştırılırken sayısal sıra (küçükten büyüğe) ve öncül sırası (tekler, ikililer, üçlü) bozulmaz; bozulacaksa soru sırası değiştirilir. | titrasyon | betik |
| A9-A10 | Test adı verilmeden istenen 5 soruya kadar kısa istekte yalnız A9–A10 uygulanır, etiket ve anahtar verilir. | titrasyon | okuma |
| SORU-22 | Her soruya öğrenciye gösterilmeyen tablo verilir: S, ÖÇ, FBAB/KB, Sınıf, Tür, Tip, Zorluk, Cevap, Kaynak (KE), Çözüm ve çeldirici kaynakları. | grafit | okuma |
| SORU-23 | Testlerin sonunda denetim satırı verilir: harf dağılımı, olumsuz/öncüllü/hesap oranları, Tip sayısı, zorluk K/O/Z. | titrasyon | betik |
| SORU-24 | Sınıf5 (OYSS) sorusu seçeneksizdir; bağlam, alt maddeler, kısmi puan ölçütlü puanlama anahtarı ve ÖÇ–Soru–Beceri tablosu verilir. | grafit | okuma |
| SORU-29 | Soru bankası, fasikül, kitap planı ya da 12 sorudan uzun test istenirse test-motoru önerilir. | femily | okuma |
| SORU-30 | Kısa testte soru dağılımı elle uydurulmaz, test_plan.py ile (--tur, --n, --oc ya da --secim) hesaplanır. | titrasyon | betik |
| SORU-31 | Öğretmen sayı verdiyse kalan otomatik dolar ve oran ihlali '⚠ öğretmen tercihi' diye yazılır. | titrasyon | betik |
| SORU-32 | Planlayıcı '? …' satırı yazıp durursa soru öğretmene sorulur ve cevap gelmeden soru yazılmaz. | femily | betik |
| SORU-40 | Sorunun ölçtüğü şey Kimya_Ogrenme_Ciktilari.md'deki ÖÇ ifadesi, süreç bileşenleri ve Program/Hesap/Sınır satırlarıyla sınırlanır. | kobalt | okuma |
| SORU-41 | Eksik parametreler makul varsayılanla doldurulur ve çıktının başında tek satırda 'Varsayım: ...' diye yazılır. | grafit | okuma |
| SORU-42 | test_denetle.py yoksa A1–A8 kuralları elle sayılarak denetlenir. | titrasyon | okuma |
| SORU-43 | Kullanıcı programın istemediği hesabı isterse uyarılır ve aynı konunun hesapsız sorusu önerilir. | kobalt | okuma |

### skills/test-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| TEST-1 | Test dağılımı tahminle değil test_plan.py ile hesaplanır, oranlar testten teste ve kitap genelinde tutarlıdır. | titrasyon | betik |
| TTür1 | Öğrenme Testi Sınıf1 sorulardan oluşur, 10–12 sorudur ve sonunda 2 soruluk set bulunur. | titrasyon | betik |
| TTür2 | Beceri/Bağlam Testi Sınıf3/4'tür ve 4–6 soruluk tek set ya da 8 soruluk 2 settir. | titrasyon | betik |
| TTür3 | Bölüm/Tema Testinde Sınıf2 birleştirici soru en az %50, en az 1 set ve 10–12 soru bulunur. | titrasyon | betik |
| TTür4 | Sarmal Test %60 güncel, %40 önceki konudan oluşur ve 8–10 sorudur. | titrasyon | betik |
| TTür5 | Üst Düzey Test Sınıf4 ve Sınıf2'den oluşur, zorluk 0/40/60'tır ve 6–8 sorudur. | titrasyon | betik |
| TEST-3 | Kullanıcı yalnız soru sayısı verdiyse Mod-O uygulanır ve görselli, bağlamlı, tablolu, öncüllü dağılım otomatik eklenir; 10 soruda bile bir bağlam seti olur. | titrasyon | betik |
| TEST-4 | Kullanıcı herhangi bir Tip, sınıf, set, uyaran, biçim ya da zorluk sayısı verdiyse Mod-S uygulanır; verilen sayılar aynen kullanılır, kalanı Mod-O doldurur. | titrasyon | betik |
| TEST-5 | 25 ve üstü soru 10–12'lik testlere bölünür; 'tek blok' istenirse --bolme yok kullanılır. | titrasyon | betik |
| TK5 | Bir ÖÇ'nün ilk testi 40/45/15, son testi 20/45/35 zorluk dağılımındadır ve ÖÇ içi zorluk eğrisi elle kontrol edilir. | titrasyon | betik |
| TEST-6 | Program testin hiçbir çıktısında hesap istemiyorsa hesap sorusu konmaz ve A8 uygulanmaz. | kobalt | betik |
| TEST-7 | Planlayıcı '? …' yazarsa (uyumsuz seçim, 1 ya da 3 soruluk set, 4'ten az ya da 7 soruluk beceri testi, yasak hesap) öğretmene sorulur, cevapsız soru yazılmaz; 'olduğu gibi yap' derse --sorma kullanılır. | femily | betik |
| TEST-8 | Plan yazımdan önce özet tabloyla gösterilir; Mod-S'de öğretmenin seçtikleri ve otomatik dolanlar ayrı belli olur. | titrasyon | okuma |
| TEST-9 | Plandaki uyaran/Tip ÖÇ'ye uymuyorsa aynı kovada başka Tip seçilir ve nedeni denetim satırına yazılır. | grafit | okuma |
| TEST-10 | Mod-S'de toplam soru sayısını tutmayan seçimde soru yazılmadan önce öğretmene sorulur. | femily | betik |
| TEST-11 | Öğretmen tercihi A2, A3 oranı, A4–A8 ve TK6 oranlarını aşabilir ama ihlal gizlenmez, denetimde '⚠ öğretmen tercihi' yazılır. | titrasyon | betik |
| TEST-12 | Hiçbir öğretmen seçimi kapsamı (sonraki ÖÇ sorulmaz) kaldıramaz. | kobalt | okuma |
| TEST-13 | Hiçbir öğretmen seçimi program sınırını kaldıramaz; yasak hesap yazılmaz, uyarılır ve hesapsız benzeri önerilir. | kobalt | okuma |
| A1-A2 | Hiçbir öğretmen seçimi A1–A2 harf dengesi ve harf serisi kuralını kaldıramaz. | titrasyon | betik |
| A3 | İlk soru olumsuz kökü olamaz ve olumsuz kökler art arda gelmez; hiçbir seçim bunu kaldıramaz. | titrasyon | betik |
| A9-A10-T | Hiçbir öğretmen seçimi A9–A10 kurallarını kaldıramaz. | titrasyon | betik |
| TEST-15 | Tip'i olmayan bir birleşim (ör. görselli hesap) istenirse en yakın Tip önerilir. | grafit | okuma |
| TEST-16 | Eksik test parametreleri makul varsayılanla doldurulup başta tek satırda yazılır; yalnız kapsam (ÖÇ) belirsizse sorulur. | titrasyon | okuma |
| TEST-17 | Kitap planında ÖÇ başına test sayısı kᵢ = max(1, round(ÖÇ saati / 3)) ile hesaplanır, hesap ya da çok yasa içeren ÖÇ'ye gerekçeyle +1 eklenir. | titrasyon | okuma |
| TEST-18 | Bölüm sonunda beceri ve bölüm testi, tema sonunda tema, üst düzey ve (2. temadan itibaren) sarmal test bulunur. | titrasyon | okuma |
| TEST-19 | Kitap/bölüm planı Sıra, Test, Kapsam, Soru, Sayfa sütunlu tabloyla, toplam soru ve sayfayla verilir. | femily | okuma |
| TEST-21 | Set soruları aynı bağlama dayanır, kolayla başlayıp zorla biter. | grafit | okuma |
| TEST-22 | Test test_denetle.py --mod test ile (Mod-S'de --ogretmen, ilk/son testte --zorluk) denetlenir ve ✗ düzeltilirken sayısal ve öncül sırası bozulmaz. | titrasyon | betik |
| TK1-TK3-TK6 | Kitapta bütün testler test_denetle.py --mod kitap ile birlikte denetlenir: TK1 kapsam, TK3 harf ve Tip payları, TK4 tekrar, TK6 uyaran. | titrasyon | betik |
| TEST-24 | Teste Test–ÖÇ–soru–Tip kazanım dağılım tablosu eklenir. | titrasyon | okuma |
| TEST-25 | Teste çözüm notu ve çeldirici gerekçesi eklenir. | titrasyon | okuma |
| TEST-27 | Öğretmen bölümü TTür, KP, mod, soru sayısı, süre, dağılım satırı, S–ÖÇ–FBAB–Sınıf–Tip–Zorluk–Cevap–Çözüm tablosu, bağlam satırı ve denetim satırı içerir. | titrasyon | okuma |
| TEST-33 | Test yazılırken her istekte yazmadan önce Mufredat_ve_MEB_Mantigi.md okunur, programın istemediği hesap sorulmaz; istenirse uyarılıp hesapsız benzeri önerilir. | kobalt | okuma |
| TEST-35 | Mod-O'da 10 soruluk testte bile bir bağlam seti bulunur. | titrasyon | betik |
| TEST-36 | Planlayıcı sorusuna öğretmen 'olduğu gibi yap' derse test_plan.py --sorma ile çalıştırılır. | titrasyon | betik |
| TEST-38 | Testteki her soru kendi Tip kartına göre yazılır, bağlamlı soru bağlam kartından yazılır, bağlam işlevsel ve çeldiriciler kaynaklıdır. | grafit | okuma |
| TEST-40 | Tek soru ya da 2–5 soruluk hızlı istek soru-motoru'na, deneme/GİS/yazılı hazırlık deneme-motoru'na yönlendirilir. | femily | okuma |
| TEST-41 | Öğretmen bölümünün denetim satırında A1–A8 sonucu, TK4 ve Mod-S ihlalleri '⚠ öğretmen tercihi' olarak yazılır. | titrasyon | betik |

### soru-havuzu/baglam-bankasi/Baglam_Kurallari.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BK5d | Bağlamsız soruya bağlam eklenmez; tanecik modeli, X–Y–Z maddeleri ya da soyut tabloyla daha kısa kurulan soru bağlamsız kalır. | grafit | okuma |
| BK6a | Kayıttaki 'Kimya', 'Soru fikri', Tip ve Sınıf etiketleri yalnız öneridir; kaydın hedef ÖÇ dışına ya da sonraki çıktıya taşan kısmı soruya alınmaz. | grafit | okuma |
| BK6b | Kayıttaki olay, istenen Tip'e yazar tarafından çevrilir (kayıttaki Tip önerisine bağlı kalınmaz). | grafit | okuma |
| BK6c | Kaydın 'Dikkat' satırı ve program sınırı (M1–M4) bağlayıcıdır; ihlal eden soru kabul edilmez. | grafit | okuma |
| BK10a | Banka kaydı soruya düz metinle ya da basit bir tabloyla aktarılmaz; sahneye çevrilir. | grafit | okuma |
| BK10c | Bağlam hikâyesi hangi işlemin yapıldığını ve neyin sabit tutulduğunu belirtir. | grafit | okuma |
| BK10d | Bağlam hikâyesi çözüm için gereken kabul ve ilişkiyi verir (ör. 'yoğunluk farkı ihmal ediliyor', 'Z > X > Y'). | grafit | okuma |
| BK10e | Bağlam hikâyesi olayın nedenini söylemez; neden soruda sorulur. | grafit | okuma |
| BK11g | Bağlam görseli cevabı vermez. | krom | okuma |
| BK12b | Bağlam sorusunun öncülleri ya da seçenekleri farklı kaynaklara (metin, görsel, tablo) dayanır. | grafit | okuma |
| BK12c | Bağlam sorusunda en az bir öncül ya da seçenek iki kaynak birleştirilmeden çözülemez. | grafit | okuma |
| BK12d | Bağlam sorusunun çeldiricilerinden biri tablodan ya da görselden yapılan aşırı genellemedir. | titrasyon | okuma |
| BK12e | Her bağlam setinde en az bir soru değişken kontrolü, model değerlendirme (kasıtlı eksik/hatalı model) ya da yeni koşula aktarma sorusudur. | grafit | okuma |
| BAGLAM-A2 | Öneriler arasından hedef süreç bileşenini en çok besleyen, sete yetecek veri taşıyan ve herkesin tanıdığı durum seçilir. | grafit | okuma |
| BAGLAM-A3 | Öneride ✓ işareti yoksa kayıttaki olay istenen Tip, tür ya da veriye yazar tarafından çevrilir. | grafit | okuma |
| BAGLAM-3.1 | Kayıttaki olayın açıklaması metinden çıkarılır; gözlem ve veri metinde kalır, açıklama sorulur (cevap metinde hazır durmaz). | grafit | okuma |
| BAGLAM-3.3a | Kayıt sete yetmiyorsa aynı olaya ikinci koşul, öğrenci gözlemi ya da ölçüm eklenir (BK7); olmuyorsa soru sayısı azaltılır ya da başka kayıt seçilir. | grafit | okuma |
| BAGLAM-3.3b | Denemede kayıt yetmediği gerekçesiyle bağlam setinin soru sayısı azaltılmaz. | femily | okuma |
| BAGLAM-3.4b | Bağlamda kalan her cümle ve görsel bir soruya hizmet eder; yalnız set ve keşif sahnesinin görseli veri taşımadan durumu tanıtabilir ve metinle çelişmez. | grafit | okuma |
| BAGLAM-3.5a | Etkinlikte kaydın 'Soru fikri' göreve dönüştürülür; etkinlikte çoktan seçmeli soru yasaktır. | neon | okuma |
| BAGLAM-3.5b | Etkinlik türü kayda göre seçilir: metin → ETip7a, grafik/tablo → ETip6a, deney → ETip7c ya da ETip8, karar → ETip7b ve ETip4a. | neon | okuma |
| BAGLAM-3.6a | Bağlam kartına 'Sahne' ve 'Kanıt haritası' satırları yazılır. | grafit | okuma |
| BAGLAM-3.6b | Kanıt haritasında her soru ve her öncül ya da seçenek için kullanılan kaynak parçası (metin cümlesi, görsel paneli, tablo satırı) gösterilir. | grafit | okuma |
| BAGLAM-3.6c | Kanıt haritasında hiçbir soruda kullanılmayan bağlam parçası çıkarılır. | grafit | okuma |
| BAGLAM-3.6d | Tek kaynaktan çözülen bağlam seti BK12'yi karşılamaz ve yeniden kurulur. | grafit | okuma |
| BAGLAM-3.7c | cizim alanında cevabı vereceği için görselde bilerek gösterilmeyen ayrıntı açıkça yazılır. | grafit | okuma |

### soru-havuzu/taslak/YONERGE.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BOLYON-16 | sinif alanı 'Sınıf1'–'Sınıf4' değerlerinden biridir (havuz soruları için). | grafit | betik |
| BOLYON-21 | 100 soruluk havuzda uyaran dağılımı Sözel 25, Tablolu 20, Grafikli 15, Görselli 20, Bağlam 20'dir (±2). | grafit | betik |
| BOLYON-22 | Bağlam soruları B1–B5 olmak üzere her bağlamda 4 ardışık soru olarak ve süreç bileşeni sırasıyla dizilir. | grafit | okuma |
| BOLYON-23 | Havuzda güçlük dağılımı Kolay 30, Orta 45, Zor 25'tir (±2). | titrasyon | betik |
| BOLYON-24 | Havuzda cevap harfleri A–E 20'şer (±2) dağılır. | titrasyon | betik |
| BOLYON-25 | Havuzda art arda en çok iki soru aynı cevap harfine sahip olur. | titrasyon | betik |
| BOLYON-26 | Hesap izinliyse kök türü dağılımı Öncüllü 30, Tek doğru 25, Olumsuz kök 15, Hesaplamalı 15, İki sütunlu 15'tir. | grafit | betik |
| BOLYON-27 | Hesap izinli değilse kök türü dağılımı Öncüllü 30, Tek doğru 35, Olumsuz kök 15, İki sütunlu 20'dir ve Hesaplamalı soru yoktur. | grafit | betik |
| BOLYON-28 | Her ÖÇ'den en az 3 soru bulunur. | grafit | betik |
| BOLYON-29 | Her süreç bileşeninden en az 3 soru bulunur ve ağırlık ÖÇ'nün süreç bileşeni sayısıyla orantılıdır. | titrasyon | okuma |
| BOLYON-33 | Her soruda tek kesin doğru cevap bulunur. | grafit | kor-cozum + codex |
| BOLYON-36 | Çeldiriciler gerçek öğrenci yanılgılarından türetilir. | titrasyon | okuma |
| BOLYON-37 | Seçenekler benzer uzunluktadır ve doğru seçenek sürekli en uzun seçenek olmaz. | titrasyon | betik |
| BOLYON-40 | Soru sonraki ÖÇ'nün bilgisini istemez. | grafit | okuma |
| BOLYON-43 | Konu denemesi 9–10. sınıfta 7, 11. sınıfta 13 sorudur. | femily | betik |
| BOLYON-45 | Konu denemesinde her ÖÇ en az bir kez yer alır. | grafit | betik |
| BOLYON-46 | Konu denemesindeki sorular müfredat sırasıyla dizilir. | femily | okuma |
| BOLYON-47 | Konu denemesinde her cevap harfi en az 1 kez, 7 soruluda en çok 2, 13 soruluda en çok 3 kez kullanılır. | titrasyon | betik |
| BOLYON-48 | Konu denemesinde art arda aynı cevap harfi bulunmaz. | titrasyon | betik |
| BOLYON-49 | Konu denemesinin ilk sorusu kolay ya da orta güçlüktedir ve olumsuz kök taşımaz. | titrasyon | okuma |
| BOLYON-50 | Konu denemesinin son iki sorusundan biri zordur. | titrasyon | betik |
| BOLYON-51 | Konu denemesinde en çok bir bağlam seti (2 soru) bulunur. | grafit | okuma |
| BOLYON-54 | OYSS testinin parça puanları toplamı 100'dür. | grafit | betik |
| BOLYON-56 | OYSS'de her parçanın puanlama karşılığı bulunur ve tam, kısmi, sıfır düzeyleri puanlı metinle yazılır. | grafit | betik |
| BOLYON-57 | OYSS soruları açık uçludur ve bölümün ÖÇ'lerine dağıtılır. | grafit | okuma |
| BOLYON-59 | Bölüm, python3 soru-havuzu/taslak/denetle.py <kod> hiç ✗ vermeyene dek düzeltilir. | grafit | betik |

### soru-havuzu/taslak/konu/YONERGE.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KONUYON-5 | uy, zr ve kk sayıları gorev.json'dakiyle birebir aynıdır ve toplam yazilacak değerine eşittir. | grafit | betik |
| KONUYON-8 | gorev.json'da hesap false ise sonuç bulduran işlem sorulmaz. | grafit | okuma |
| KONUYON-9 | Yalnız bu konu sorulur; aynı bölümün sonraki konularının bilgisi istenmez. | grafit | okuma |
| KONUYON-10 | Bağlam soruları Sınıf3 (ya da Sınıf4) olur; bağlamsız soru Sınıf3/Sınıf4 olamaz. | grafit | betik |
| KONUYON-11 | ilk_konu değilse bağlam sorularından 4'ü Sınıf4 olur; ilk konuda Sınıf4 ve Sınıf2 kullanılmaz. | grafit | betik |
| KONUYON-12 | ilk_konu değilse bağlamsız sorulardan 5'i önceki çıktıyla birleşen Sınıf2 sorusudur. | grafit | okuma |
| KONUYON-13 | Kalan sorular Sınıf1'dir. | grafit | betik |
| KONUYON-14 | Bağlam setleri 3–5 soruluktur ve her setin soruları ardışık id taşır. | grafit | betik |
| KONUYON-17 | Cevap harfleri eşit dağılır (±2). | titrasyon | betik |
| KONUYON-18 | Art arda en çok iki soru aynı cevap harfine sahiptir. | titrasyon | betik |
| KONUYON-19 | Konunun süreç bileşenlerinin her birinden en az 3 soru bulunur. | titrasyon | betik |
| KONUYON-20 | Doğru seçenek sürekli en uzun seçenek olmaz. | titrasyon | betik |
| KONUYON-21 | Konu, python3 soru-havuzu/taslak/konu/denetle.py <kod> hiç ✗ vermeyene dek düzeltilir. | grafit | betik |
| KONUYON-36 | 'Hiçbiri' seçeneği kullanılmaz; yerine gerçek bir yanılgıyı yakalayan çeldirici yazılır. | titrasyon | okuma |
| KONUYON-38 | Çözüm için gerekli kural (ör. etkin çarpışma yönelimi) kökte ya da notta verilir. | grafit | okuma |
| KONUYON-39 | Malzeme ve cam görsellerinin altına yalnız harf (K, L, M…) yazılır; ad yazılmaz. | krom | okuma |
| KONUYON-63 | Konu işinde kaydın açıklaması bağlam metninden çıkarılır; gözlem ve veri metinde kalır. | grafit | okuma |
| KONUYON-64 | Konu işinde program sınırı ve kaydın 'Dikkat' satırı bağlayıcıdır; kayıttan sonraki konuya taşan kısım alınmaz. | kobalt | okuma |
| KONUYON-65 | Tanecik modeli, X–Y–Z ve soyut tablo soruları bağlamsız kalır; bunlara banka bağlamı eklenmez. | grafit | okuma |

## Prizma (görsel ve baskı) — 380 kural

### AGENTS.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| AGENTS-3 | Öğrenciye teslim biçimi baskıya hazır A4 PDF'dir; çözümsüz çıktı yalnız soru, görsel ve seçenekleri, çözümlü çıktı ek olarak cevap anahtarı ve soru açıklamalarını içerir. | femily | okuma |
| AGENTS-4 | Özgün görsel Krom'un tarifinden Codex tarafından çizilir. | krom | okuma |
| AGENTS-13 | Görselli soru yazılırken ve çizilirken önce gorsel_parca.py bul ile hazır parça aranır. | krom | betik |
| AGENTS-14 | Her çizim gorsel_olc.py ile ölçülür. | krom | betik |
| AGENTS-16 | Çözümlü PDF yalnız onaylı DZ11 tasarımıyla cozum_pdf.py ile üretilir; test_pdf.py --cozumlu kullanılmaz. | femily | betik |
| AGENTS-17 | Görselde standart/Gorsel_Standardi.md, sayfada standart/Dizgi_Standardi.md uygulanır. | krom | okuma |
| AGENTS-19 | Çizim kalitesi Orbital 1. Aşama düzeyinin altına düşmez. | krom | okuma |
| AGENTS-26 | Yalnız onaylı soru ve testler baskıya hazır PDF'ye dönüştürülür; onaysız içerik PDF'ye girmez. | femily | okuma |

### Deneme_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DTUR4-4 | Deneme soruları iki sütundur; kapak istenirse ayrı sayfada ÖSYM sırasını (test adı, soru sayısı, süre, net kuralı) izler, optik form da ayrı sayfadır. | argon | okuma |

### Deneme_Taslak_Onay.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DTO-17 | ÖSYM denemesi kapağı ÖSYM sırasıyla test adı, soru sayısı, süre ve '4 yanlış 1 doğruyu götürür' ibaresini içerir; sorular iki sütundur. | argon | okuma |
| D2 | Deneme süresi profil oranıyla hesaplanır ve kapakta yazılır. | titrasyon | okuma |
| D10 | Denemeye cevap anahtarı, Soru–Tema–Konu–ÖÇ–FBAB–Tip–Zorluk–Cevap kazanım dağılım tablosu ve optik form eklenir. | titrasyon | okuma |
| DTO-27 | ÖSYM denemesinde sorular iki sütuna dizilir. | argon | okuma |

### Denetim_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DK-M4 | Soruda sözü edilen grafik ya da tablo soruda gerçekten bulunur. | krom | betik |
| DK-G1 | Her görselin gorsel_olc.py ölçümü ✗ vermez. | krom | betik |
| DK-G2 | Her çizime büyütülmüş baskı provasında gözle bakılır. | krom | okuma |
| DK-G3 | Gözle görülmemiş bir görsel için asla 'bitti' yazılmaz. | femily | okuma |
| P1 | Bütün sayfalar A4 boyutundadır. | argon | betik |
| P2 | Sayfa numaraları kesintisizdir. | argon | betik |
| P3 | Test, Deneme ve Etkinlik numaraları kitap boyunca sırayla gider (konu başına baştan başlamaz) ve soru numaraları eksiksizdir. | argon | betik |
| P4 | Öğrenci baskısında cevap, çözüm, puanlama ve öğretmen notu bulunmaz. | argon | betik |
| P5 | Sayfada çöp yazı (undefined, NaN, {, <br …) bulunmaz. | argon | betik |
| P6 | Yazı taşmaz ve üst üste binmez. | argon | betik |
| P8 | Listedeki bütün sorular sayfada yer alır ve grafikler parçalanmamıştır (SVG içi yazı HTML etiketiyle sarılmaz). | argon | betik |
| P9 | Testin son sayfası dışında alt yarısı boş sayfa bulunmaz. | argon | betik |
| P10 | Çizimlerde gri kutu, beyaz kare, kayıp eğri ya da kaymış etiket bulunmaz (mask ve geçişli opacity kullanılmaz). | krom | okuma |
| P11 | Etkinlik ve yazılı sayfalarında öğrencinin yazacağı yer bırakılır. | argon | okuma |
| P12 | Soru numarası (100 ve üstü dahil) metne değmez ve seçenekler hizalıdır. | argon | okuma |
| DK-P13 | denetim.py --levha ile çıkan küçük resim levhalarının hepsine bakılır ve şüpheli sayfa büyütülerek incelenir. | argon | betik |

### Dizgi_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DZ1-c | Üst başlık ve alt bilgi ile sorular arasında ferah boşluk kalır. | argon | okuma |
| DZ2-d | Başlık kapsülü tek sayfada solda, çift sayfada sağdadır. | argon | betik |
| DZ4 | Sayfa kenarlarında gerçek moleküllerin çizgi-bağ formülleri (serotonin, dopamin, adrenalin, aspirin, kafein, parasetamol, vanilin, mentol) bulunur. | argon | betik |
| DZ5 | Orta çizgide tek yazı "Ferrum Yayınları"dır; logo ve filigran yoktur. | argon | betik |
| DZ6 | Alt bilgide solda "www.ferrumone.com'dan ücretsiz üretilmiştir.", ortada erlenmayer içinde sayfa numarası, sağda ferrumone'a giden tıklanır QR ("Daha fazlası için dokun ya da okut") bulunur. | argon | betik |
| DZ8-a | Bağlam seti ya sayfanın sağ sütununun tamamıdır ya da tam sayfadır; başka yerleşim kullanılmaz. | argon | betik |
| DZ10-a | Sütun taşmaz ve sıkışmaz; ferrum_dizgi.py ✗ taşma ya da ⚠ çok boş derse soru taşınır, azaltılır ya da eklenir ve yeniden basılır. | argon | betik |
| DZ11-b | Çözüm sayfasında soru görseli ve seçenekleriyle yeniden verilir; altında kareli çözüm kutusu bulunur. | argon | betik |
| DZ11-d | Çözüm sayfasında çoğunlukla iki soru, sığmazsa bir soru bulunur. | argon | betik |
| JSON-4 | Görsel gv içinde en çok 70 mm genişlikte (max-width:70mm) verilir; resim dosyası JSON ile aynı klasörde durur ve sayfaya gömülür. | krom | betik |
| AKIS-3 | PDF verilmeden önce sayfalar gözle denetlenir (görsel, seçenek hizası). | femily | okuma |
| AKIS-4 | Çözümlü çıktı cozum_pdf.py ile basılır; ✗ taşma derse cozum_sayfalari alanında sorular ayrılır. | argon | betik |
| DIZGI-GORSEL | Dizgideki her görselde Gorsel_Standardi.md (GS1–GS6, GR1–GR8, TB1–TB7) uygulanır; kalite Orbital 1. Aşama Deneme'nin altına düşmez ve çizim her zaman özgündür. | krom | okuma |
| JSON-15 | Tablo gv içinde grafik.py'nin ürettiği <table class="ft"> biçimiyle, SVG görsel <svg class="g" style="max-width:70mm"> biçimiyle verilir. | krom | betik |
| JSON-16 | Resim dosyalı sahnede etiketler resmin içine çizilmez, "gorsel": {"dosya", "etiketler"} alanında resmin piksel koordinatıyla verilir. | krom | okuma |
| JSON-18 | Grafikli seçeneklerde c = 2 kullanılır (ikişer ikişer, eşit boy). | grafit | betik |
| AKIS-5 | Chrome yoksa betiğin bıraktığı HTML tarayıcıdan PDF'ye yazdırılır; korumalı alanda Chrome açılmazsa kullanıcıdan izin istenir, elle tasarıma geçilmez. | femily | okuma |

### Etkinlik_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| EK-O4 | Etkinlikteki görsel ile metin birbiriyle tutarlıdır. | krom | okuma |
| ESınıf4-2f | ESınıf4 veri tablosunun başlığında birim bulunur ve ölçüm zamanları ya da tekrarları hazır verilir. | neon | okuma |
| ETip-O2 | Yanıt alanı beklenen yanıtın uzunluğuna göre hazırlanır. | argon | okuma |
| ETip1c | Şema boşluğunda okların üzerinde ilişki sözcüğü yazılır. | krom | okuma |
| ETip3b-c | Görsel–kavram eşleştirmede görsel ile kavram, sembol–model eşleştirmede tanecik modeli ile sembolik gösterim eşleştirilir. | krom | okuma |
| ETip5c | Zaman çizelgeli tablo tarih şeridi ve model/olay sütunlarıyla MEB Etkinlik-1.7 biçiminde kurulur. | neon | okuma |
| ETip6a | Grafik çizdirmede eksen adları ve birimleri hazır verilir, ölçeğin verilip verilmediği yönergede belirtilir, 5–10 gerçek veri noktası kullanılır ve ardından en az bir yorum sorusu gelir. | krom | okuma |
| ETip6c | Lewis/orbital şemasında kutu, ok ya da nokta şablonu hazır verilir. | krom | okuma |
| ETip11c | Akış şeması Başla → Evet/Hayır karar elmasları → sonuç biçiminde kurulur. | krom | okuma |
| ETip2b-2 | Yanlışı düzelt görevinde düzeltme sütunu bulunur. | neon | okuma |

### Gorsel_Parca_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KATALOG-2 | Soru yazan görselli soruyu katalogdaki hazır parçalarla kurar; çizim verisini örnek sorudan kopyalayıp değiştirir. | grafit | okuma |
| KATALOG-3 | Çizen yeni çizimden önce katalogdaki parçayı kullanır; gerçekten yeni parça gerekiyorsa çizer ve kataloğu yeniler. | krom | betik |
| KATALOG-4 | Özel sahnelere benzer bir görsel gerektiğinde katalogdaki özel sahne örnek alınır. | krom | okuma |
| KATALOG-5 | Çizim verisi soruda gs alanına, grafikte gr alanına yazılır. | krom | betik |
| KATALOG-6 | Gerçekçi parçalar soru-havuzu/kaynak/gs3-varliklar/ klasöründeki varlıklardan alınır. | krom | okuma |

### Gorsel_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| GORSEL-1 | Görsel kalitesi hiçbir zaman Orbital 1. Aşama Deneme görsellerinin altına düşmez (kullanıcı kuralı 06.12.2026). | krom | okuma |
| GS1-a | Her görsel §2'deki kendi türünün tabanını karşılar. | krom | okuma |
| GS1-b | Türünün tabanını karşılamayan görsel basılmaz, yeniden çizilir. | krom | okuma |
| GS1-c | Kaynağın zayıf çizimleri (düz pistonlu kap, düz renk balon, Rutherford şeması) taban sayılmaz ve örnek alınmaz. | krom | okuma |
| GS4-a | Resmin (raster görüntünün) içine yazı çizdirilmez. | krom | okuma |
| GS4-b | Görseldeki etiket ve sayılar vektör Arial yazıdır. | krom | okuma |
| GS4-c | Görseldeki etiket ve sayılar baskıda en az 6,5 pt'dir. | krom | okuma |
| GS4-d | Etiketler düzeneğin ya da çizginin üstüne binmez. | krom | okuma |
| GS4-e | Düzenekte etiket ince oklu çizgiyle, sahnede beyaz kutuyla gösterilir. | krom | okuma |
| GS5-a | Sütun içinde düzenek ve sahne görselleri 70–85 mm genişliktedir. | krom | okuma |
| GS5-b | Küçük modeller en az 60 mm genişliktedir. | krom | okuma |
| GS5-c | Sayfada yer yetmezse görsel küçültülmez; soru başka yere taşınır. | argon | okuma |
| GS6 | Metin ve görsel orta çizgiye yapışmaz; sütun arası 14 mm korunur. | argon | okuma |
| PT-1 | Periyodik tablo tam görünüm ve kesiti gerçek sütun boşlukları korunarak, aralıklı kareler ve ince sınırlarla çizilir. | krom | okuma |
| PT-2 | Periyodik tablo hücresinde simge koyu kırmızı renkte ve hücreye ortalanmıştır. | krom | okuma |
| PT-3 | Periyodik tablonun tam görünümü yedi periyodu gösterir. | krom | okuma |
| PT-4 | Periyodik tablo kesiti 1. periyottan başlar, en az ilk dört periyodu ve d blokunu içerir. | krom | okuma |
| TABAN-1 | Kap, piston ve deney düzeneği beyaz zeminde, yansıma ve gölgeli yarı gerçekçi 3B cam ve metal olarak çizilir; düz çizgili dikdörtgen kap yasaktır. | krom | okuma |
| TABAN-2 | Tanecik ve molekül gölgeli 3B küre (CPK renk), çubuk ya da kristal olarak çizilir; düz boyalı daire yasaktır. | krom | okuma |
| TABAN-3 | Tanecik/molekül görselinde renk açıklaması (lejant) bulunur. | krom | okuma |
| TABAN-4 | Öncesi/sonrası tanecik görselleri aynı ölçekte çizilir. | krom | okuma |
| TABAN-5 | Orbital ve atom gölgeli 3B lob olarak kart içinde çizilir; düz oval yasaktır. | krom | okuma |
| TABAN-6 | Bağlam sahnesi gerçekçi ve tam dolu sahnedir. | krom | okuma |
| TABAN-7 | Yalnız durumu tanıtan bağlam sahnesinde en çok 2–3 etiket bulunur. | krom | okuma |
| TABAN-8 | Veri taşıyan bağlam görseli (BK11) panellidir: önce/sonra, numaralı aşama ya da etiketli düzenek. | krom | okuma |
| TABAN-9 | Veri taşıyan bağlam görseli makro sahne ile mikro modeli (büyüteç dairesi, ok, ortak renk) ve gerekiyorsa sembolik düzeyi (formül, denklem) birleştirir. | krom | okuma |
| TABAN-10 | Veri taşıyan bağlam görseli lejant ve renk skalası taşır ve kalitede kullanıcının 13.12.2026 örneklerini (BK13) taban alır. | krom | okuma |
| TABAN-11 | Bağlam sahnesinde simge, emoji, hazır klip ve düz kutu şema kullanılmaz. | krom | okuma |
| TABAN-13 | Bağlam tek düz tabloyla geçiştirilmez. | grafit | okuma |
| TABAN-14 | Süreç ve kesit görselleri (tesis, hücre, kristalleşme) gerçekçi kesit, yuvarlak büyüteçle ayrıntı ve soldan sağa akışla çizilir. | krom | okuma |
| TABAN-15 | Süreç görselinde gri kutuda hazır resim ve koyu zeminde okunmayan yazı kullanılmaz. | krom | okuma |
| YONTEM-1 | Boş düzenek ya da sahne görüntü üreticisine (Codex) yazı, sayı ve ok olmadan çizdirilir; düzenekte beyaz zemin ve tam karşıdan bakış kullanılır. | krom | okuma |
| YONTEM-3 | Kesin katman (tanecik, sıvı düzeyi, hacim, etiket, ölçü, grafik, tablo) grafik.py ile, molekül/kristal/orbital model3b.py ile vektör olarak eklenir. | krom | betik |
| YONTEM-4 | Sayfa basılıp gözle GS1–GS6, grafikte GR, tabloda TB denetlenir; biri tutmuyorsa görsel yeniden çizilir. | krom | okuma |
| YONTEM-5 | Görüntü üreticisi yoksa kap, düzenek ve sahne geçişli (gradyan) vektörle çizilir. | krom | okuma |
| YONTEM-6 | Yeniden çizime rağmen tabanın altında kalan çizim PDF'ye konmaz, ayrıca taslak olarak gösterilir ve yalnız kullanıcı onaylarsa eklenir. | femily | okuma |
| GR1-a | Grafik eksenleri ince, koyu ve ucu oklu çizilir. | krom | okuma |
| GR1-b | Her eksende nicelik adı ve birimi yazılır. | krom | okuma |
| GR1-c | y ekseni adı eksenin üstünde yatay, x ekseni adı sağ altta yazılır. | krom | okuma |
| GR1-d | Grafikte yalnız yatay, kolay okunan yazı kullanılır; dik ya da çapraz yazı yasaktır. | krom | okuma |
| GR2-a | Grafik ızgarası çok açık gridir ve her zaman eğriden soluktur; koyu sık ızgara yasaktır. | krom | okuma |
| GR2-b | Değer okunmayan (nitel) grafikte ızgara ve sayı bulunmaz. | krom | okuma |
| GR3-a | Eğri renk sırası kırmızı, mavi, yeşil, turuncudur. | krom | okuma |
| GR3-b | Eğriler yalnız renkle ayrılmaz; her eğride çizgi türü ya da işaret de değişir ve siyah-beyaz fotokopide ayırt edilir. | krom | okuma |
| GR4-a | Eğrinin adı kendi renginde ve eğrinin yanında yazılır. | krom | okuma |
| GR4-b | Açıklama (lejant) kutusu yalnız sütun grafiğinde kullanılır. | krom | okuma |
| GR4-c | Grafikte hiçbir yazı çizginin üstüne binmez. | krom | okuma |
| GR5-a | Sorunun istediği değerler eksene ince kesikli izdüşüm çizgisiyle iner. | krom | okuma |
| GR6-b | Sütun grafiği ekseni sıfırdan başlar. | krom | okuma |
| GR6-c | Grafik eksen aralıkları eşittir. | krom | okuma |
| GR7-a | Sütun içindeki grafik 75–86 mm genişlikte, yazısı en az 6,5 pt'dir. | krom | okuma |
| GR7-b | Seçenek grafiği en az 25 mm'dir ve beş seçenek grafiği aynı ölçektedir. | krom | okuma |
| GR8 | Sütun grafiği düz (2B), açık renkli ya da taralı sütunlarla ve değer sütunun üstünde yazılarak çizilir; 3B sütun yasaktır. | krom | okuma |
| GR-YASAK-1 | Bulanık (pikselli) grafik basılmaz. | krom | okuma |
| GR-YASAK-2 | Değeri yazılıp ekseni boş bırakılan grafik kullanılmaz. | krom | okuma |
| TB1-a | Soru içi veri tablosu (soru gövdesi ve bağlam sahnesi) ÖY-T2'ye uyar: ince (≈0,5 pt / 0,2 mm) düz siyah (#000) çerçeve, köşesiz; başlık satırı krem (#FEF4DA) ve normal ağırlıkta, gövde beyaz. Köşesi yuvarlak ince kırmızı çerçeve, açık kırmızı başlık, koyu kırmızı kalın başlık yazısı ve bir beyaz bir çok açık gri satır görünümü yalnız öğretmen/cevap (.cvt), öğretmen anahtarı ve künye tablolarında kullanılır. | krom | okuma |
| TB1-b | Orbital'in sarı-mavi tablo görünümü kullanılmaz; kalın siyah ızgara yasaktır. | krom | okuma |
| TB2-a | Tabloda birim başlıkta yazılır; hücrede yalnız değer bulunur. | krom | okuma |
| TB2-b | Tabloda ortak başlık iki katlı birleştirilir. | krom | okuma |
| TB3-a | Tabloda sayı, sembol ve kısa yazı ortaya, açıklama cümlesi sola hizalanır. | krom | okuma |
| TB3-b | Satır adlarının bulunduğu ilk sütun başlık rengindedir. | krom | okuma |
| TB4-b | Tablonun aynı sütununda aynı ondalık basamak sayısı kullanılır. | krom | okuma |
| TB4-c | Tabloda alt ve üst simgeler tam ve doğrudur; eksik karakter (□) bulunmaz. | krom | okuma |
| TB5-a | Tablo sütun genişliğindedir ve yazısı en az 8,5 pt'dir. | krom | okuma |
| TB5-b | 4 sütunu aşan uzun metinli tablo tam sayfa eninde yazılır. | krom | okuma |
| TB-YASAK-1 | Tabloda boş sütun ve hücreye sıkışmış yazı bulunmaz. | krom | okuma |
| TB-YASAK-2 | Tablo başlığı kelime ortasından bölünmez. | krom | okuma |
| ARAC-1 | grafik.py çıktısı testin JSON'unda ilgili sorunun gv alanına yazılır. | krom | betik |
| TB-TUR-1 | Seçenek tablosu çizgisiz ve altı çizili başlıklı çizilir. | krom | okuma |
| GR-YASAK-3 | 3B sütun grafik kullanılmaz. | krom | okuma |
| TABAN-16 | Kap, piston ve deney düzeneği düz çizgili dikdörtgen kap olarak çizilmez. | krom | okuma |
| TB-ARAC-1 | Tablo biçimi elle kurulmaz; grafik.py (G.tablo, G.eslestirme, G.sik_tablo) ve ferrum_dizgi.py içindeki hazır biçimlerle üretilir. | krom | betik |

### Konu_Motoru_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KONU-15 | Görsel desteklediği maddenin yanında (altında) ve tek sütunda yer alır. | krom | okuma |
| KM9 | Görsel tek sütun (86–95 mm), Arial 9'dur; içinde başlık, dipnot ve cümle yoktur, yalnız kısa etiket vardır. | krom | betik |
| KM9-a | Konu boyunca görsellerde aynı örnek madde kullanılır. | krom | okuma |
| UYG-5 | Veriden grafik kalıbı dolu veri tablosu, boş grafik, yasa adı ve bağıntısı için iki boş kutu ve kısa a, b, c sorularından oluşur. | grafit | okuma |
| UYG-16 | Hesaplı konuda çözümlü örnek işlem adımlarını gösteren görsel olarak verilir. | krom | okuma |
| GORSEL-1 | Görsel köşeli ayraçta, desteklediği maddenin altında; konum, genişlik, ne çizileceği ve etiketleriyle tarif edilir. | krom | okuma |
| GORSEL-2 | Görsel az yükseklikte tutulur. | krom | okuma |
| GORSEL-4 | Grafik tarifi eksenleri, sabit koşulu ve eğrinin yönünü söyler; dört grafik 2×2 dizilir. | krom | okuma |
| GORSEL-5 | Kap tarifi kabın türünü ve verisini (gaz, sıcaklık vb.) söyler. | krom | okuma |
| GORSEL-6 | "Görseli birebir kullan" denirse yeni çizim tarif edilmez. | krom | okuma |
| KARAR-2 | Kullanıcı kararı: cümleli not ataşlı açık mavi ve mavi tiklidir, bağıntı notu yeşildir; yeşil kâğıt ve balon kullanılmaz. | izotop | okuma |

### Konu_Motoru_Taslak_Onay.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KMT-8 | NOT gerekirse başlıksız ve 1–4 satırdır; bağıntı yeşil kâğıtta, cümle ataşlı mavi kâğıtta verilir. | karbon | okuma |
| KM9 | Konu görseli tek sütun (86–95 mm) ve Arial 9'dur, içinde başlık ve cümle bulunmaz, konu boyunca aynı örnek madde kullanılır ve Codex çizer. | krom | betik |
| KMT-17 | Görsel desteklediği maddenin yanında, tek sütunda yer alır. | krom | okuma |
| KMT-18 | UYGULA soru sayısını sayfadaki boşluk belirler; sabit kota uygulanmaz. | grafit | okuma |
| KMT-19 | Konu görselinde konu boyunca aynı örnek madde kullanılır ve görseli Krom'un tarifinden Codex çizer. | krom | okuma |

### Mufredat_ve_MEB_Mantigi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BK4a | Görsel metni tekrar etmez ve çözüm için gerekli veriyi taşır. | krom | okuma |
| BK4c | Yalnız set ve keşif sahnesi görseli veri taşımadan durumu tanıtabilir; diğer görseller veri taşır. | krom | okuma |
| KE0 | Kaynak etiketi öğretmen içindir ve öğrenci sayfasında hiçbir zaman basılmaz (kullanıcı kararı 13.12.2026). | argon | okuma |
| KE1b | Kaynak etiketi cevap anahtarında, öğretmen sürümünde ve havuz uygulamasında görünür. | argon | okuma |
| MUF-KL5 | Bağlam sahneye çevrilir: hikâye, veri taşıyan çok katmanlı görsel, tablo ya da grafik ve kaynak birleştiren kök (BK10–BK13). | grafit | okuma |

### OSYM_Yazim_ve_Dizgi_Kurallari.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| ÖY-S1 | Seçenek harfi 'A)' biçiminde ve seçenek metni normal ağırlıktadır; harf kalın basılmaz. | grafit | okuma |
| ÖY-S2 | Seçenek dizilimi uzunluğa göre dört biçimdir: tek satır 5'li (c: 5), 3+2 D–E kaydırmalı (c: 3), 2+2+1 E ortada (c: 2; 1–3 sözcüklük terim, isim öbeği, grafik), tek sütun (c: 1; cümle, eşleştirme tablosu). | grafit | okuma |
| ÖY-S5 | Taşan seçenekte ikinci satır metnin hizasından başlar (asılı girinti); alt alta dizilen uzun seçenekler arasında yaklaşık 1 boş satır bulunur. | grafit | okuma |
| ÖY-T1 | Tablo biçimli seçeneklerde sütun başlıkları seçeneklerin üstünde, normal ağırlıkta, altı çizili, çerçevesizdir; harf sütununun başlığı yoktur. | grafit | okuma |
| ÖY-T2 | Soru içindeki veri tablosu (soru gövdesi ve bağlam sahnesi) tam çerçeveli: ince (≈0,5 pt / 0,2 mm) düz siyah (#000) çizgi, köşesiz; hücreler ortalı; başlık normal ağırlıkta ve yalnız başlık satırı krem zeminli (#FEF4DA), gövde beyazdır (ÖSYM 2026). Öğretmen/cevap (.cvt), künye ve uygulama arayüzü tabloları Ferrum renginde kalır. [Çerçeve: kullanıcı kararı 14.12.2026] | grafit | okuma |
| ÖY-T3 | Şekil giriş ile kök arasında, sütunda ortalanır; Fen'de 'Şekil' yazılmaz, '1. düzenek', '1. kap' gibi etiketler şeklin altında ortalı yazılır. | grafit | okuma |
| ÖY-T4 | Grafik/görsel seçenekleri 2+2+1 dizilir, E ortada; harf görselin sol üstünde, görsel çerçevesinin dışındadır. | grafit | okuma |
| ÖY-D1 | Soru numarası kalın '9.' biçiminde, girintisiz, sola asılıdır; soru içindeki her şey numaranın sağındaki hizadan başlar. | grafit | okuma |
| ÖY-D2 | İki sütun, dikey ayırıcı; sütunda 1–2 soru, aralarında geniş boşluk; soru sütunlar arasında bölünmez. | grafit | okuma |
| ÖY-D3 | ÖSYM üst/alt bilgisi ve test başı şeridi uygulanmaz; sayfa kimliği Ferrum'undur (DZ2–DZ6; bilinçli fark). | grafit | okuma |

### Ogrenme_Gunlugu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| OG-11 | Deneme cevap anahtarı öğrenci sayfasında değil öğretmen sayfasında basılır. | argon | okuma |
| OG-13 | Zayıf çizim yalnız taslakta kalır ve basılı ürüne girmez. | krom | okuma |
| OG-18 | Bağlam seti dizgide sağ sütuna ya da tam sayfaya yerleştirilir (TK7). | argon | okuma |
| OG-19 | İki sütunlu sayfada sütun arası 14 mm'dir. | argon | okuma |
| DZ11 | Çözüm sayfası cozum_pdf.py ile kareli kutu ve mavi el yazısı biçiminde basılır. | argon | betik |
| DZ12 | Yazılı, etkinlik ve öğretmen sayfası DZ12 dizgi kuralına göre basılır. | argon | okuma |
| DZ1–DZ10 | Basılı ürün Dizgi Standardı DZ1–DZ10'a uyar ve ferrum_dizgi.py ile dizilir. | argon | betik |
| GS-GR-TB | Görseller Görsel Standardı GS1–GS6, grafikler GR1–GR8, tablolar TB1–TB7'ye uyar; grafik grafik.py, 3B model model3b.py ile üretilir. | krom | betik |
| OG-GS2-sahne | Bağlam sahnesi görseli Görsel Standardı §2 bağlam sahnesi tabanını (veri taşıyan çok katmanlı görsel) karşılar. | krom | okuma |

### Soru_Bankasi_Analizi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| G-i | Algoritma/karar ağacı (Evet–Hayır dallanma) görseli set uyaranı olarak (Sınıf3b) kullanılır. | krom | okuma |
| G-j | Kavram haritası (G-j) görsel çeşidi olarak kullanılabilir ve veri taşır. | krom | okuma |
| TB-e | Evet/Hayır (✓/✗) özellik ya da uyumluluk matrisi TB-e tablo çeşidi olarak kullanılabilir. | krom | okuma |

### Soru_Sinifi_ve_Turu_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| Sınıf2-10 | Görsel metinle çelişmez (ör. emisyon düzeneğinde dış ışık kaynağı çizilmez). | krom | okuma |
| Sınıf3-PDF | Basılı sayfada set sağ sütunda 2 ya da tam sayfada 4–6 sorudur; 3 soruluk set yalnız PDF istenmiyorsa yazılır ve öğretmene PDF'ten önce 'iki mi, dört mü?' sorulur. | femily | betik |
| Sınıf3-7 | Görsel neyi gösteriyorsa metin onu söyler (görsel-metin uyumu). | krom | okuma |
| Sınıf3-19a | 3a/4a sahnesi hikâye + veri taşıyan çok katmanlı görsel + tablo ya da grafik olarak kurulur; bankadaki kayıt düz metin ya da tek basit tabloyla aktarılmaz. | grafit | okuma |
| Sınıf3-19d | Sahne görselinin kalitesi kullanıcının 13.12.2026 örneklerinin altına inmez (kullanıcı kararı). | krom | okuma |
| Sınıf3-19f | Sahne görseli veri taşır ve en az iki temsil düzeyini bağlar. | krom | okuma |
| Sınıf5-K4 | Cevap alanının biçimi (tablo başlıkları, çizim kutusu, satır) soruyla birlikte tanımlanır. | grafit | okuma |
| T02-2 | Görselin parçaları numaralı ya da harflidir ve kök bu etiketlere başvurur. | krom | okuma |
| T02-3 | Tanecik modellerinde lejant (● = X atomu, ○ = Y atomu) zorunludur. | krom | okuma |
| T02-4 | Görselde yalnız çözüm için gereken öğeler bulunur. | krom | okuma |
| T02-5 | Görselli her soru öğeleri, etiketleri, sayıları ve konumları içeren bir gorsel_tarifi alanı taşır. | krom | okuma |
| T02-6 | Görsel seçenekli soruda her seçenek görseli ayrıca tarif edilir. | krom | okuma |
| T03-Tablo-1 | Tabloda yalnız kullanılacak sütunlar bulunur ve boyut en fazla 5 satır × 4 sütundur. | grafit | okuma |
| T03-Tablo-2 | Tablo birimleri başlıkta parantez içinde yazılır ('Kütle (g)'). | argon | okuma |
| T03-Grafik-1 | Grafik 2B'dir ve eksen adı ile birimi her zaman yazılır. | krom | betik |
| T03-Grafik-2 | Okunacak değerler ızgara çizgilerine denk gelir; ara değer okuması istenmez. | krom | okuma |
| T03-Grafik-3 | Birden çok eğride kesik/düz çizgi ayrımı ve doğrudan etiket kullanılır; etiketler üst üste binmez. | krom | okuma |
| T03-Grafik-4 | Grafik verisi (noktalar, eksen aralığı, etiketler) veri alanında makine okunur biçimde tutulur. | krom | betik |
| Sınıf4-6c | Sınıf4 bağlamı metin ile birlikte görsel, tablo ya da model içeren zengin bir uyarandır ve cevabı söylemez. | grafit | okuma |

### Soru_Tipleri_Yazim_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| STY-0.1-2 | Uyaran metni tekrar etmez ve metinde olmayan veriyi taşır (set ve keşif sahnesi hariç). | krom | okuma |
| K12-1 | Dallanmış ağaç 3 karar düzeyi ve yukarıdan aşağı 1–8 numaralı 8 çıkıştan oluşur ve ağaç görseli zorunludur. | krom | okuma |
| STY-0.1-7 | Çözüm notu havuzda tutulur ve öğrenciye gösterilen sayfada/çıktıda yer almaz. | argon | okuma |

### Test_Motoru_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| MODO-5 | Set yeri öğrenme testinde sonda, bölüm ve tema testinde ortada, beceri ve üst düzey testte baştadır; iki soruluk set sağ sütuna gelecek biçimde yerleşir ve iki set art arda gelmez. | titrasyon | betik |
| TK2 | Basılı sayfada onaylı test başlığı (numara, konu, tür, ÖÇ kodu) bulunur; soru sayısı, önerilen süre ve zorluk dağılımı öğretmen bölümündedir. | femily | okuma |
| TK7 | 9–12 soruluk test 2 sayfa, 4–8 soruluk test 1 sayfa, iki sütundur; set sağ sütunun tamamı ya da tam sayfadır ve tam sayfa set kendi sayfasını alır. | argon | okuma |

### Test_Motoru_Taslak_Onay.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| TK7 | 10–12 soruluk test 2 sayfa, 4–8 soruluk test 1 sayfa ve iki sütundur; set soruları aynı sayfa çiftinde kalır. | argon | okuma |
| TK8 | Cevap anahtarı KP-Okul'da her testin altında, KP-TYT/AYT'de kitap sonunda yer alır ve kitap sonunda Test–ÖÇ–soru sayısı–Tip kazanım dağılım tablosu bulunur. | titrasyon | okuma |
| TMT-34 | KP-TYT kitabının sonunda deneme motoruna bağlantı verilir. | femily | okuma |
| TMT-36 | Bölüm başındaki bilgi kutusu/konu özeti isteğe bağlıdır, en çok ½ sayfadır ve test sayılmaz. | karbon | okuma |

### Tip_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| Tip1-Bağlam-5 | Tip1'de görsel, tablo ya da grafik kullanılmaz. | grafit | okuma |
| Tip2-Uyaran-1 | Eşleştirme listesi tek tabloda iki sütun, iki ayrı tablo ya da görsel liste düzeninden biriyle verilir. | grafit | okuma |
| Tip2-Kontrol | Tip2'de beş seçenek birbirinden farklıdır ve görsel listede her görselin gorsel_tarifi yazılıdır. | krom | betik |
| Tip3-Seçenek-5 | Şema ya da görsel varsa seçenekler görseldeki etiketlere başvurur. | grafit | okuma |
| Tip3-Uyaran | Tip3'te görsel ya da şema varsa gorsel_tarifi zorunludur. | krom | okuma |
| Tip4-Görsel-3 | Tip4 görselinde sayısal değer, numara, lejant ya da formül etiketi zorunludur ve kök ile seçenekler bu etiketlere başvurur. | krom | okuma |
| Tip4-Görsel-4 | Tip4 görseli yalnız çözüm için gerekenleri içerir; dekoratif öğe yoktur. | krom | okuma |
| Tip4-Görsel-6 | Tip4'te öğeleri, sayılarını, konumlarını, etiketlerini ve renk/lejant bilgisini içeren gorsel_tarifi zorunludur. | krom | okuma |
| Tip5-Grafik-2 | Her eksende ad ve birim, kategorik eksende kategori adları yazılır. | krom | betik |
| Tip5-Grafik-3 | Okunacak değerler kılavuz çizgi, sütun üstü değer ya da tam ızgara çizgisiyle belli olur; ara değer tahmini istenmez. | krom | okuma |
| Tip5-Grafik-4 | Seriler doğrudan etiketlenir, renk/çizgi biçimiyle ayrılır ve etiketler üst üste binmez. | krom | okuma |
| Tip5-Grafik-6 | Grafik verisi (eksen adı/birimi/aralığı, seri adları, noktalar, kılavuz çizgileri) veri alanında makine okunur yazılır. | krom | betik |
| Tip5-TB-e | Evet/Hayır (✓/✗) matrisinde lejant zorunludur. | krom | okuma |
| Tip5-Tablo-3 | Tip5 tablosunda yalnız soruda kullanılan satır ve sütunlar bulunur (önerilen en fazla 5 × 4). | grafit | okuma |
| Tip5-Tablo-6 | Tablo verisi (başlıklar, birimler, satırlar) veri alanında makine okunur yazılır. | grafit | betik |
| Tip6-Metin-3 | Görselde görünen koşul deney metninde yinelenmez. | grafit | okuma |
| Tip6-Görsel-1 | Tip6'da düzenek görseli zorunludur (koşullar tabloyla verildiyse aranmaz); parçalar etiketli, düzenekler numaralıdır. | krom | okuma |
| Tip6-Görsel-3 | Tip6'da düzenek parçaları, etiketler, madde adları ve düzenek numaralarını içeren gorsel_tarifi zorunludur. | krom | okuma |
| Tip4-Görsel-7 | G-g günlük hayat fotoğraflı görselde fotoğraf yalnız durumu tanıtır, veri madde işaretli açıklamalarda verilir. | krom | okuma |

### izotop/2026-12-13_Femily_talimati.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| FT6-6 | Görsel ilgili bilginin hemen yanında ya da altındadır. | karbon | okuma |
| FT6-9 | Alt başlıklar sade, normal kalınlıkta ve kelime başları büyük yazılır. | karbon | okuma |
| FT6-11 | Bilişsel yük ve sayfa ferahlığı korunur. | karbon | okuma |
| FT7-16 | Öğrenciye çözümsüz baskıda cevap görünmez. | grafit | okuma |
| FT8-3 | Bağlam görseli çözüm için gerekli veri taşır. | krom | okuma |
| FT8-4 | Görsel, metin, tablo ve grafik birbirini tamamlar. | krom | okuma |
| FT9-5 | Kaynak etiketi öğrenci baskısında görünmez. | kobalt | okuma |
| FT1-3 | Krom önce onaylı görsel kütüphanesine bakar; kullanıcı istemedikçe yeni görsel kimlik oluşturmaz. | krom | okuma |
| FT1-4 | Molekül ve atom modellerinde CPK/Jmol renkleri; model türü öğretim amacına göre seçilir. | krom | okuma |
| FT1-5 | Görsel tek sütuna sığar; yazı, indis, yük ve ok çakışmaz; gri tonda ve baskı boyutunda okunur. | krom | okuma |
| FT1-6 | Görsel SVG ve yüksek çözünürlüklü PNG olarak teslim edilir. | krom | okuma |

### projeler/FerrumOne.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DZ5 | Femily maskotu test PDF'sine girmez. | krom | okuma |
| F1-19 | Cevap anahtarı öğrenciye teslim öncesinde kapalı tutulur. | femily | okuma |
| F1-6~2 | Femily maskotu test PDF'sine girmez (DZ5). | argon | okuma |

### projeler/Ferrum_09-03_Ders_Akisi_v1.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DA-7 | Görseldeki etiketler metinde altta yeniden sayılmaz. | karbon | okuma |
| DA-14 | Soru için gereken model sorunun yanında yer alır. | krom | okuma |
| DA-18 | Görev model kurma veya tablo doldurma ise öğrenciye cevap alanı bırakılır. | grafit | okuma |
| DA-29 | Basım öncesi kimyasal işaretlerin siyah kare göründüğü yerler özgün dizgide kontrol edilir. | argon | okuma |
| DA-36 | Teslim öncesi kimyasal indisler, yükler, sayılar, eksenler ve görsel konumlarının tek sütunda açık okunduğu kontrol edilir. | argon | okuma |
| F93-16 | Model kurma ya da tablo doldurma görevinde öğrenciye cevap alanı bırakılır. | grafit | okuma |
| F93-25 | Basım öncesi siyah kare görünen kimyasal işaretler özgün dizgide kontrol edilir. | argon | okuma |
| F93-30 | Teslimden önce kimyasal indisler, yükler, sayılar, eksenler ve görsel konumlarının tek sütunda açık olduğu kontrol edilir. | argon | okuma |

### projeler/Ferrum_Konu_Yazimi_Sohbetlerden.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| FKY-7 | Sütuna sığacak çizim 86–95 mm genişlikte, Arial 9, başlıksız ve az yükseklikte yapılır. | krom | betik |
| FKY-11 | Görsel desteklediği maddenin yanında durur. | krom | okuma |
| FKY-41 | Ferrum kitabı 220 × 290 mm ve iki sütundur; görsel ve tablo tek sütun, 86–95 mm genişliktedir. | argon | betik |
| FKY-42 | Görsel ve sayfa yazısı Arial 9'dur. | krom | okuma |
| FKY-43 | Görselde başlık, dipnot ve cümle bulunmaz; metin görselden ayrı verilir. | krom | okuma |
| FKY-45 | NOT kutusu başlıksızdır. | karbon | okuma |
| FKY-46 | Bağıntı ve eşitlik notu yeşil kâğıt ve balonla verilir. | krom | okuma |
| FKY-47 | Cümleli not ataşlı açık mavi kâğıt ve mavi tikle verilir. | krom | okuma |
| FKY-48 | İstisna bilgisi kırmızı italikle yazılır. | argon | okuma |
| FKY-49 | Başlık en çok iki düzeydir: kırmızı konu adı ve yeşil alt konu adı. | argon | okuma |
| FKY-50 | Hesaplı konuda çözümlü örnek, işlem adımlarını gösteren görsel olarak verilir. | krom | okuma |
| FKY-6~2 | Konu görseli mümkün olan en az yükseklikte çizilir. | krom | okuma |
| FKY-23~2 | Konu sayfasındaki tablolar da tek sütun (86–95 mm) genişliğindedir. | krom | okuma |
| FKY-24~2 | Görselde dipnot bulunmaz; görselle ilgili metin ayrı verilir. | krom | okuma |
| FKY-25~2 | Cümleli not ataşlı açık mavi kâğıtta mavi tikle verilir; istisnalar kırmızı italik yazılır. | argon | okuma |
| FKY-26~2 | Başlıkta konu adı kırmızı, alt konu adı yeşil yazılır. | argon | okuma |
| FKY-27~2 | Hesaplı konuda çözümlü örnek işlem adımlarını gösteren görsel olarak verilir. | krom | okuma |

### projeler/Ferrum_Yayinlari.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| FY-4 | Denge etki–tepki grafikleri yan yana iki tane, uzun boylu, yalnız açık mavi alanlı ve t₁/t₂ net etiketli çizilir; 2×2 dizilim yalnız dört grafikte kullanılır. | krom | okuma |
| FY-8 | Word ve PDF ikilisi yalnız basılı sayfa ya da Word/PDF istenince birlikte hazırlanır ve PDF görsel olarak denetlenir. | argon | okuma |
| FK-038b | Ferrum ana sayfası 220 × 290 mm, gövde Arial 9 punto, içerik başlığı kırmızı 10 punto ve varsayılan iki sütundur. | argon | okuma |
| FK-034 | Görsel Krom stüdyosunda üretilir ve Platin ile Prizma'nın bağımsız kabulü olmadan kullanılmaz. | krom | okuma |
| FK-041 | Ferrum görsel paleti #C62835, #263442, #48745C, #78558C, #387C9B, #B58A35'tir; genel görselde 3–5 ana renk ve kayıtlı açık tonlar kullanılır. | krom | okuma |
| FY-15 | Matbaa CMYK değerleri prova ve profile bağlı olarak belirlenir. | krom | okuma |
| FK-042 | Tanecik çizimlerinde CPK/Jmol element renkleri kullanılır. | krom | okuma |
| FK-043 | Sabit cam ailesi ve zorunlu 10 araç atlası (FK-033/035) uygulanmaz; yerine Shutterstock referanslı araştırma yapılır. | krom | okuma |
| FK-045a | Sabit kapaklı ve ideal pistonlu silindirik kaplar için onaylı v3 ailesi kullanılır; v1 SVG ile v3 PNG ayrı varlıklar sayılır. | krom | okuma |
| FK-045b | Standart kaptaki küçük mavi noktalar şematik gaz dokusudur, miktar kodlamaz; piston üstü dokusuz bırakılır. | krom | okuma |
| FK-046a | Ferrum tablosu açık mavi başlık, ince gri çizgi, yuvarlatılmış dış köşe ve boş öğrenci hücreleriyle çizilir. | krom | okuma |
| FK-046b | Ferrum notu açık yeşil ön kâğıt, açık mavi arka zemin ve solda kimya balonuyla, başlıksız verilir. | krom | okuma |
| FK-047 | Ferrum grafiği açık mavi/beyaz zeminli, ince noktalı gridli, koyu ok uçlu eksenli ve magenta referans eğrilidir; dört grafik 2×2 dizilir. | krom | okuma |
| FY-35 | Denge grafiğinde t₁ müdahalesi ve t₂ yeni dengesi etiketlerde ayırt edilir. | krom | okuma |
| FY-3~2 | Denge etki–tepki grafikleri yan yana iki tane, uzun boylu, yalnız açık mavi alanlı ve t₁/t₂ net olarak çizilir; 2×2 dizilim yalnız dört grafikte kullanılır. | krom | okuma |
| FY-8~2 | Word ve PDF ikilisi yalnız basılı sayfa ya da Word/PDF istendiğinde hazırlanır. | argon | okuma |
| FY-35~2 | Basılı sayfa ya da Word/PDF istenirse Word ve PDF birlikte hazırlanır ve PDF görsel olarak denetlenir. | argon | okuma |
| FY-37~2 | Görseller Krom'un stüdyosunda üretilir; bağımsız kabulü Platin (bilim) ve Prizma (görsel) verir. | krom | okuma |
| FY-40 | Ferrum görsel paleti #C62835, #263442, #48745C, #78558C, #387C9B, #B58A35 renklerinden oluşur. | krom | okuma |
| FY-41 | Genel görselde 3–5 ana renk ve kayıtlı açık tonlar kullanılır. | krom | okuma |
| FY-42 | Matbaa CMYK değerleri prova ve renk profiline bağlı olarak belirlenir. | krom | okuma |
| FY-43 | Tanecik görsellerinde CPK/Jmol element renkleri kullanılır (FK-042). | krom | okuma |
| FY-44 | Sabit kapaklı ve ideal pistonlu silindirik kaplarda onaylı v3 kap ailesi kullanılır (FK-045). | krom | okuma |
| FY-45 | Kapta küçük mavi noktalar yalnız şematik gaz dokusudur ve piston üstü dokusuz bırakılır. | krom | okuma |
| FY-46 | Tabloda açık mavi başlık, ince gri çizgi, yuvarlatılmış dış köşe ve boş öğrenci hücreleri kullanılır (FK-046). | krom | okuma |
| FY-47 | Not kutusu açık yeşil ön kâğıt, açık mavi arka zemin ve solda kimya balonuyla, başlıksız verilir. | krom | okuma |
| FY-48 | Grafik açık mavi/beyaz zeminli, ince noktalı gridli, koyu ok uçlu eksenli ve referans eğrisi magenta olarak çizilir (FK-047). | krom | okuma |
| FY-49 | Dört grafik birlikte verilecekse 2×2 dizilir. | krom | okuma |
| FY-69 | Denge grafiğinde t₁ müdahalesi ile t₂ yeni dengesi etiketlerde ayırt edilir. | krom | okuma |

### skills/baglam-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BK10-BK13b | Bağlam görseli veri taşır ve makro, mikro ve sembolik düzeylerden en az ikisini bağlar. | krom | okuma |
| BK10-BK13c | Bağlamdaki tablo ya da grafik görseli yinelemez. | krom | okuma |
| BK10-BK13e | Hiçbir bağlam görseli kullanıcının 13.12.2026 kalite tabanı örneklerinin (bakteri-ağır metal, damlalık-yüzey gerilimi, sabun-misel, NaCl iletkenlik, feromon düzeneği) altına inmez. | krom | okuma |
| BAGLAM-8 | Kartın Sahne satırı panel düzenini, her paneldeki nesne/malzeme/bakışı, biçimi (önce/sonra, numaralı aşama, etiketli ölçü), temsil düzeyleri bağlantısını, etiket/lejant/renk skalasını ve bilerek gösterilmeyen ayrıntıyı belirtir. | krom | okuma |

### skills/deneme-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| D11 | Denemede en çok 1 bağlam seti bulunur; set 2 soru olup sağ sütunun tamamını kaplar. | titrasyon | betik |
| DENEME-19 | Öğrenci sayfasında cevap anahtarı bulunmaz; kapak ve optik form yalnız istenirse ayrı sayfa olarak eklenir. | argon | betik |
| D1 | Deneme dizgisinde taşma olursa soru sayısı değiştirilmez, sayfa eklenir; öğretmen azaltmak isterse önce sayfa eklemek önerilir, yine isterse 'öğretmen tercihi' yazılır. | argon | betik |
| DENEME-23 | Deneme JSON'unda tur, sure ve 'ogretmen': true yazılır; anahtar öğrenci sayfasına basılmaz, öğretmen ekleri ayrı _Ogretmen.pdf'e çıkar. | argon | betik |
| DENEME-24 | OYSS yazılısı şıksız basılır ve puanlama anahtarı ogretmen alanına liste olarak yazılır. | argon | betik |
| DENEME-25 | Basılan deneme PDF'i teslimden önce denetim-motoru ile denetlenir. | femily | betik |
| DZ11-D | Çözümlü deneme PDF'i DZ11 tasarımıyla cozum_pdf.py ile basılır ve her soruya öğrenci diliyle 2–3 kısa coz_adim yazılır. | argon | betik |
| DENEME-27 | Deneme görselleri hep özgün çizilir; kalite tabanının altındaki çizim yalnız taslak diye gösterilir ve onaysız PDF'e konmaz. | krom | okuma |

### skills/denetim-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DENETIM-1 | Soru, görsel ve sayfa kapılarından geçmeyen hiçbir soru ya da sayfa basılmaz. | femily | betik |
| DENETIM-10 | Çizimler Görsel Motoru ölçümü ve büyütülmüş provayla denetlenir. | krom | betik |
| DENETIM-11 | Öğrenci ve öğretmen PDF'si denetim.py pdf ile denetlenir ve ✗ satırları düzelttirilir. | femily | betik |
| DENETIM-12 | PDF denetiminden sonra bütün levhalara gözle bakılır ve şüpheli sayfa büyütülür. | femily | okuma |
| DENETIM-13 | Sonuç 'Basılabilir' ya da 'basılmaz' diye yazılır; basılmazsa sayfa, soru ve yapılacak iş en önemlisi üstte olacak biçimde verilir. | femily | okuma |

### skills/gorsel-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| GORSEL-1 | Yeni çizim son çaredir; önce gorsel_parca.py bul ile hazır parça aranır. | krom | betik |
| GORSEL-2 | Parça verisi havuz sorusunda gs (grafikte gr) alanına kopyalanır; test JSON'unda görsel gv alanına SVG olarak yazılır. | krom | okuma |
| GORSEL-3 | Çizimdeki sayılar sorudakilerle aynıdır. | krom | okuma |
| GORSEL-5 | Uyan parça yoksa önce soru tablolu ya da yazılı kurulmaya çalışılır; çizim şartsa cizim alanı 'yeni parça:' ile başlayıp görünecekleri, tanecik sayısını, etiketi ve ölçüyü tarif eder. | krom | okuma |
| GORSEL-6 | Bağlam sorusunda (Sınıf3–5) görsel zorunludur ve cizim alanı 'sahne:' ile başlayan ayrıntılı tariftir (panel, nesne, aşama, büyüteçte tanecik modeli ve sayısı, etiket, renk kodu/lejant, gösterilmeyen ayrıntı). | krom | okuma |
| GORSEL-7 | Derlemeden sonra gorsel_olc.py ile ölçülür ve hiçbir ✗ kalmaz. | krom | betik |
| GORSEL-8 | Havuz ölçümü yazı boyuna ve çakışmaya bakmadığından bunlar baskı provasında görülür. | krom | okuma |
| GORSEL-9 | Yeni çizim yeniden kullanılabilir parça olarak motora eklenir ve gorsel_parca.py katalog ve levha ile liste yenilenir. | krom | betik |
| GORSEL-10 | Baskı provası büyütülüp gözle görülmeden çizim için 'bitti' yazılmaz. | krom | okuma |
| GORSEL-11 | Görseldeki yazı baskıda 8–9 punto, en az 6,5 puntodur ve çizim küçülünce yazı küçülmez. | krom | betik |
| GORSEL-12 | Görsel eni tek parçada 50–60 mm, iki parçada 65–75 mm, üç ve fazlasında 75–81 mm, ders notunda en çok 88 mm'dir. | krom | betik |
| GORSEL-13 | Görsel boyu en çok 85 mm'dir; sığmıyorsa küçültülmez, yeniden dizilir. | krom | betik |
| GORSEL-14 | Görsel ortalanır, tek kalan son kart da ortadadır; kap ile adı arası en çok 4 mm'dir ve boş bant yoktur. | krom | okuma |
| GORSEL-15 | Aynı çizimdeki aynı kaplar aynı boyda, öncesi ve sonrası aynı ölçektedir. | krom | okuma |
| GORSEL-16 | Sıvı camın içine kırpılır, yüzeyi elipstir ve kabarcık parlak küre olarak çizilir. | krom | okuma |
| GORSEL-17 | En küçük atom 3,5 mm'dir, ışık hep aynı yönden gelir ve tanecikler üst üste binmez. | krom | okuma |
| GORSEL-18 | Çizimdeki tanecik sayısı sorudakiyle aynıdır; yük ve alt simge kürenin içindedir. | krom | okuma |
| GORSEL-19 | Grafikte eğriler renk, çizgi türü ve işaretle ayrılır ve eğri adı eğrinin ucunda sıkışmaz. | krom | okuma |
| GORSEL-20 | Grafikte eksen sıfırdan başlamıyorsa kırık çizgi konur. | krom | okuma |
| GORSEL-21 | Gösterge çizgisi anlattığı parçanın üstünde biter. | krom | okuma |
| GORSEL-22 | SVG'de <mask>, feDropShadow, box-shadow ve geçişli şekilde opacity kullanılmaz; yerine kırpma yolu, açık renk geçiş, fill-opacity ya da stroke-opacity kullanılır. | krom | betik |
| GORSEL-23 | mix-blend-mode yalnız fotoğrafta ve yalıtılmış grubun içinde kullanılır; beyaz zeminli JPG yerine saydam WebP ya da PNG kullanılır. | krom | okuma |
| GORSEL-24 | SVG yazısına HTML etiketi (ör. <span>) girmez. | krom | betik |
| GORSEL-25 | Bitişte gorsel_olc.py ✗ vermez ve tüm ⚠ satırlarına bakılmıştır. | krom | betik |
| GORSEL-26 | Bitişte büyütülmüş baskıda kesik, üst üste binme, boş bant ve gri kutu yoktur. | krom | okuma |
| GORSEL-27 | Bitişte yeni parça kataloğa ve levhaya girmiştir. | krom | betik |

### skills/konu-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KONU-23 | Konu motoru görseli çizmez, katalog §5'e göre tarifini yazar; hazır çizim varsa tarife adını ekler. | karbon | okuma |

### skills/soru-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| SORU-3 | Görsel, grafik ve tablo her zaman özgün çizilir; kalite tabanının altındaki çizim yalnız taslak olarak gösterilir ve onaysız PDF'e konmaz. | krom | okuma |
| SORU-15 | Görselli ya da grafikli soruda önce gorsel-motoru ile hazır parça aranır ve soru o çizime göre kurulur. | krom | betik |
| SORU-34 | PDF, basılı test ya da dizgi istenirse Ferrum şablonu kullanılır, tasarım yeniden kurulmaz; Dizgi_Standardi.md (DZ1–DZ12) okunur ve ferrum_dizgi.py çalıştırılır. | argon | betik |
| SORU-35 | Dizgide bağlam seti ya sağ sütunun tamamı (2 soru) ya da tam sayfadır (4–6 soru). | argon | okuma |
| SORU-36 | Dizgi betiği taşma (✗) gösterirse sorular taşınır ya da sayı 1–2 değiştirilir ve A1–A10 yeniden denetlenir. | argon | betik |
| SORU-37 | Basılan PDF teslim edilmeden denetim-motoru ile denetlenir. | femily | betik |
| SORU-38 | Yazılı (Sınıf5) PDF'inde seçenek yoktur, puan ve cevap alanı vardır; puanlama anahtarı ve ÖÇ–Soru–Beceri tablosu ayrı _Ogretmen.pdf dosyasına çıkar. | argon | betik |
| DZ11 | Çözümlü PDF onaylı DZ11 tasarımıyla (kareli kutu, mavi el yazısı, yuvarlak içinde doğru seçenek) cozum_pdf.py ile basılır ve her soruya öğrenci diliyle 2–3 kısa coz_adim yazılır. | argon | betik |
| SORU-44 | FeWrite klasörü (parça kutusu) yoksa görsel Görsel Standardı'na göre kurulur. | krom | okuma |

### skills/test-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| TEST-29 | Test PDF'i Ferrum şablonu ve ferrum_dizgi.py ile basılır; bağlam seti sağ sütunun tamamı (2 soru) ya da tam sayfadır (4–6 soru). | argon | betik |
| TEST-30 | Test dizgisinde taşma olursa sorular taşınır ya da sayı 1–2 değiştirilir ve A1–A10 yeniden denetlenir. | argon | betik |
| TEST-31 | Basılan test PDF'i teslimden önce denetim-motoru ile denetlenir. | femily | betik |
| TEST-32 | 'ogretmen': true ile öğretmen bölümü (anahtar, dağılım, bağlam satırı, çözümler) ayrı _Ogretmen.pdf dosyasına basılır. | argon | betik |
| DZ11-T | Çözümlü test PDF'i DZ11 tasarımıyla cozum_pdf.py ile basılır ve her soruya öğrenci diliyle 2–3 kısa coz_adim yazılır. | argon | betik |
| TEST-34 | Test görselleri hep özgün çizilir; kalite tabanının altındaki çizim yalnız taslak diye gösterilir ve onaysız PDF'e konmaz. | krom | okuma |
| TEST-39 | Testte görselli ve grafikli soruda önce gorsel-motoru ile hazır parça aranır. | krom | betik |

### soru-havuzu/baglam-bankasi/Baglam_Kurallari.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BK11a | Her bağlamda en az bir sahne ya da düzenek görseli bulunur. | krom | okuma |
| BK11b | Her bağlamda en az bir veri yapısı (tablo, grafik ya da şema) bulunur. | grafit | okuma |
| BK11c | Bağlam görseli önce/sonra, numaralı aşamalar (I, II, III, oklu akış), etiketli ölçü (a, b, V) ya da nitel veri (lamba parlaklığı, renk skalası) biçimlerinden en az birini taşır. | krom | okuma |
| BK11d | Bağlam görselinde en az iki temsil düzeyi (makro sahne, mikro tanecik modeli, sembolik formül/denklem) büyüteç dairesi, ok ya da ortak renk koduyla birbirine bağlanır. | krom | okuma |
| BK11e | Bağlam görseline lejant konur. | krom | okuma |
| BK11f | Bağlam görseli metni ve tabloyu yinelemez. | krom | okuma |
| BK13a | Bağlam görseli Gorsel_Standardi.md §2 'Bağlam sahnesi' tabanını karşılar: yarı gerçekçi ya da fotogerçekçi 3B cam ve metal, gerçek nesne/mineral görüntüsü, gölgeli tanecik modeli, renk açıklaması. | krom | okuma |
| BK13b | Kalitesi kullanıcının 13.12.2026'da verdiği örnek görsellerin (aspirin, misel, ozon, NaCl iletkenlik vb.) altına inen bağlam görseli basılmaz (kullanıcı kararı). | krom | okuma |
| BAGLAM-3.7b | cizim alanı panel sayısını ve soldan sağa yerleşimi, her nesnenin malzemesini ve bakışını, etiketleri ve konumlarını, renk kodu ve lejantı, büyüteç dairelerini ve içlerindeki tanecik sayısını belirtir. | grafit | okuma |
| BAGLAM-3.4d | Veri taşımadan durumu tanıtan set ya da keşif sahnesi görseli bağlam metniyle çelişmez. | krom | okuma |

### soru-havuzu/taslak/YONERGE.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BOLYON-30 | Uyaran gerçek olur: Tablolu soruda tb, Grafikli soruda gr (ya da pe/mb türünde gs), Görselli soruda gs bulunur. | grafit | betik |
| BOLYON-31 | Görselde yalnız app.html'de var olan çizim türleri kullanılır; grafik türü yalnız cizgi ya da sutun olur. | krom | betik |
| BOLYON-32 | Uygun görsel türü yoksa 'kartlar' türü yalnız veri taşıyorsa kullanılır. | krom | okuma |

### soru-havuzu/taslak/konu/YONERGE.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KONUYON-24 | sise etiketinde satirlar en çok 3 satırdır. | krom | okuma |
| KONUYON-25 | deney görselinde en çok 4 kap bulunur. | krom | okuma |
| KONUYON-26 | termometre görseli sıcaklık farkını göstermek için kullanılmaz (hep aynı düzeyi çizer). | krom | okuma |
| KONUYON-27 | Çizim motorunun gösteremediği nesne (ör. balonun içindeki tüp, buz küpü) görselde var sayılmaz. | krom | okuma |
| KONUYON-28 | Tanecik modelinde en çok 2 kap kullanılır. | krom | okuma |
| KONUYON-29 | Motor hâl farkını çizmediği için hâl değişimi önce/sonra tanecik modeliyle sorulmaz. | grafit | okuma |
| KONUYON-30 | 4+ atomlu büyük moleküller tanecik modelinde kap başına en çok 2 tane çizilir. | krom | okuma |
| KONUYON-31 | Görselli ya da grafikli her soruya cizim alanı eklenir ve görünmesi gereken her ayrıntı (nesne, sıvı düzeyi, kap türü, tıpa, renk, tanecik hâli, eğri biçimi) yazılır. | grafit | okuma |
| KONUYON-33 | Grafikte birden çok seri varsa çizgi türü veride de "kesik": true / "noktali": true ile belirtilir; yalnız cizim cümlesinde yazmak yetmez. | krom | okuma |
| KONUYON-34 | Beyaz çökelti ya da katı için cizim alanına 'çevresi ince gri çizgili, taneli dokulu' eklenir. | grafit | okuma |
| KONUYON-35 | Cevap yalnız renge dayanıyorsa siyah-beyaz baskı için kabın altına renk adı yazılır. | krom | okuma |
| KONUYON-48 | Grafikte nokta adı gr.notlar: [[x, y, "ad"]] ile verilir. | krom | okuma |
| KONUYON-49 | Grafikte henüz çizilmeyen harfler, cizgisiz ve x ekseninde kirik özelliklerine soru dayandırılmaz. | grafit | okuma |
| KONUYON-50 | Tablo adı (tb.b) öğrenciye görünmez; yalnız tek bir birimle ((°C), (kJ), (g), (mL), (mol), (s), (dk)) bitiyorsa ortak başlık olur, bu yüzden bilgi tb.b'ye dayanmaz. | grafit | okuma |
| KONUYON-51 | Tabloda birim ve nicelik adı sütun başlığında, satır adında ya da metinde bulunur. | grafit | okuma |

## Rodyum (özgünlük ve kaynak) — 331 kural

### AGENTS.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| AGENTS-2 | Claude ile Codex soru hakkında ayrışırsa gerekçeler karşılaştırılır, ortak karar ortak günlüğe yazılır, anlaşılamazsa iki görüş kısaca kullanıcıya sunulur. | femily | okuma |
| AGENTS-5 | Ferrum Yayınları ve FerrumOne işlerinden önce projeler/ notları okunur. | femily | okuma |
| AGENTS-6 | Yayıncılık işinde gereken uzmanları Femily seçer; kullanıcıdan ajan adı beklenmez. | femily | okuma |
| AGENTS-7 | İçeriği üreten ajan aynı içeriği denetleyemez. | femily | okuma |
| AGENTS-9 | Diğer yapay zekâya erişilemediyse onun görüşü alınmış gibi yazılmaz. | femily | okuma |
| AGENTS-10 | Kullanıcı kararları ve kabul/ret örnekleri standart/izotop/KARARLAR.md ve ORNEKLER.md'ye yazılır; kullanıcı onayı olmayan öneri kural olarak kaydedilmez. | izotop | okuma |
| AGENTS-18 | Çizimler özgündür; başka kaynaktan kopya görsel kullanılmaz. | krom | okuma |
| AGENTS-20 | İstenen işin kataloğu ve skills/<motor>/SKILL.md dosyası okunmadan üretime başlanmaz. | femily | okuma |
| AGENTS-22 | Bölüm hazırlığında sıradaki iş bolum.py durum <bölüm> ile belirlenir. | femily | betik |
| AGENTS-23 | Yeni tasarım ya da kural önce kullanıcıya gösterilir, ancak onaydan sonra kataloğa ve skill'lere girer. | izotop | okuma |
| AGENTS-24 | Diğer yapay zekânın notu kullanıcı onayı sayılmaz. | femily | okuma |
| AGENTS-25 | Skill referansları standart/skill_derle.py ile üretilir; düzeltme kopyada değil standart/ aslında yapılır. | izotop | betik |
| AGENTS-27 | İçerik dosyası değiştirilmeden önce ORTAK_GUNLUK.md'de 'devam ediyor' kaydı açılır ve diğer yapay zekânın 'devam ediyor' kaydındaki dosyaya dokunulmaz. | femily | okuma |
| AGENTS-28 | İki ajan aynı içerik dosyasına yazmaz. | femily | okuma |
| AGENTS-29 | Claude'un eski oturum klasöründeki kopyalar kullanılmaz ve değiştirilmez; asıl kaynak /Users/ykp/Desktop/FeWrite altındadır. | femily | okuma |
| AGENTS-30 | Sınıf sonuçları Sonuç Motoru'yla işlenir ve sonuç dosyalarına öğrenci adı yazılmaz. | katalizor | okuma |
| AGENTS-31 | Yayına çıkacak son sürümde bağımsız inceleme bir kez yapılır ve bulgular tek toplu mesajla iletilir. | femily | okuma |

### CLAUDE_PROJE_REHBERI.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| CPR-3 | Her ÖÇ MEB programı, ders kitapları ve ilgili QR, OGM ve EBA kaynaklarıyla eşlenir. | kobalt | kaynak-acma |
| CPR-5 | Yazım, bağımsız inceleme, dizgi, dizgi sonrası tashih ve video ayrı adımlar olarak yürütülür. | femily | okuma |
| CPR-9 | Soru içeriği ve dizgi kaynakları değiştirilmeden önce ortak günlük kontrol edilir. | femily | okuma |
| CPR-10 | Görseller özgündür; başka yayından alınmış görsel kullanılmaz. | krom | okuma |
| CPR-11 | Gaz Yasaları için Ferrum Yayınları'ndaki mısır patlama etkinliği ile FeWrite'taki Öğrenme Testi v2 ayrı içerik olarak tutulur, birbirine karıştırılmaz. | izotop | okuma |
| CPR-12 | Bir sohbet önerisi uygulamaya alınmadan önce yerel karar dosyasındaki güncel durumla karşılaştırılır. | izotop | okuma |

### Deneme_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| D-YKS-2028 | Kullanıcı kararı: YKS dağılımı (TYT 120: Kimya 7; AYT 160: Kimya 13) 2028 ve sonrası için teyitlidir; yapı değişirse yalnız §1b tablosu ve JSON tam_dagilim güncellenir. | izotop | okuma |
| D9 | Aynı deneme kitabında aynı bağlam ya da kök tekrar etmez ve kapsamdaki ÖÇ'lerin %100'ü en az bir kez sorulur. | grafit | okuma |
| DTUR3-1 | OYSS hazırlıkta kaynak MEB'in o yıl yayımladığı konu-soru dağılım tablosudur ve her senaryo için bir prova yazılı yazılır. | kobalt | kaynak-acma |
| DTUR3-5 | 12. sınıf OYSS'de 2026-2027 tablosundaki eski program kazanım kodları aynen kullanılır. | kobalt | kaynak-acma |

### Deneme_Taslak_Onay.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DTO-21 | YKS soru sayıları kayda geçmeden önce ÖSYM kılavuzuyla bir kez teyit edilir. | kobalt | kaynak-acma |
| D9 | Aynı deneme kitabında bağlam ya da kök tekrar etmez ve kapsamdaki ÖÇ'lerin %100'ü en az bir kez sorulur. | titrasyon | betik |
| DTO-28 | OYSS kitapçığına 2. dönem senaryoları ancak MEB tablolarını yayımladıktan sonra eklenir. | kobalt | kaynak-acma |

### Denetim_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DK-1 | Her soru ve sayfa baskıdan önce soru, görsel ve sayfa kapılarından geçer; ✗ alan basılmaz, ⚠ alan ancak yazılı gerekçeyle geçer. | femily | betik |
| S4 | Kör çözüme bütün havuz değil yalnız o baskıya girecek sorular gönderilir. | femily | okuma |
| S6-d | K eleştirisi çürürse sorun alanı boşaltılır, gerekçe günlüğe yazılır ve denetim.py isle yeniden çalıştırılır. | femily | betik |
| DK-M8 | Aynı soru baskıda iki yerde kullanılmaz. | femily | betik |
| DK-KD1 | Baskıda yeni tür bir kusur çıkınca Kusur defterine tarih, kusur, neden ve yakalayan kontrolle bir satır eklenir. | izotop | okuma |
| DK-KD2 | Makinenin yakalayabildiği kusur için denetim.py'ye kontrol yazılır; aynı kusur ikinci kez elle aranmaz. | femily | betik |

### Dizgi_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| JSON-9 | Bağlam seti ya da sorusu havuzdan geliyorsa banka kodu (ör. B-10.1.9-07) yazılır ki öğretmen sayfasına bağlam satırı girsin. | izotop | betik |

### Etkinlik_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| ESınıf5b-5 | ESınıf5b'de en az 2 güvenilir kaynak (kurum, üniversite, resmî site) gösterilir. | neon | okuma |
| ETip10c | Araştırma/poster/sunumda ürün ölçütleri önceden verilir, en az 2 güvenilir kaynak gösterilir ve rubrik zorunludur. | neon | okuma |

### Gorsel_Parca_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KATALOG-1 | Görsel Parça Kataloğu gorsel_parca.py katalog komutuyla üretilir; elle düzenlenmez. | krom | betik |

### Gorsel_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| GORSEL-2 | Görselde özgünlük hiçbir zaman atlanmaz (kullanıcı kuralı 06.12.2026). | krom | okuma |
| GORSEL-3 | Taban yayınlara (Orbital deneme ve soru bankaları) kalitede ulaşılır; onların çizimi, kompozisyonu ve bağlamı kopyalanmaz. | krom | kaynak-acma |
| GS2-a | Görselde yayınlardan kopya, iz sürme ve aynı kompozisyon bulunmaz. | krom | kaynak-acma |
| GS2-b | Yayındakiyle aynı düzenek gerekiyorsa farklı bakış, farklı kurulum ya da farklı bağlam seçilir. | krom | kaynak-acma |
| ARAC-2 | grafik.py'deki örnek grafikler (denge, pe, maxwell, titrasyon, sutun, vt, siklar) soruya aynı veri ve bağlamla konmaz. | krom | okuma |

### Konu_Motoru_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KONU-3 | Konu ve bölüm biçiminde önce başlık sırası ve ilk blok verilir, kalanı onaydan sonra blok blok yazılır; uzun bölüm tek seferde dökülmez. | femily | okuma |
| KONU-4 | Birleştir biçiminde onaylı metin, görsel, not ve sorular §2 sırasıyla tek akışta verilir, yeni bilgi eklenmez ve cevaplar sonda "Cevaplar: 7. D, 8. E" biçiminde yazılır. | karbon | okuma |
| KONU-7 | "Buna benzer soru yaz" isteğinde aynı kalıp ve kök kullanılır; yalnız madde, sayı ya da tepkime değişir. | grafit | okuma |
| KM6 | Verilen metinde sıra ve bilgi aynı kalır, cümle, örnek ve sayı yenilenir; yalnız tek sözcük değiştirmek yeterli sayılmaz. | karbon | okuma |
| KM6-a | "Birebir" denen metne dokunulmaz. | karbon | okuma |
| KM8 | Soru yazmadan önce soru havuzuna bakılır, uygunu yoksa yazılır. | grafit | okuma |
| KE-KONU | Her UYGULA ve BAĞLAM KUR sorusunun öğretmen sürümünde başlık "UYGULA <no> · <MEB/MEBİ/OGM bölümü>" ve altında italik tek satır sayfa/soru kaynağı bulunur. | kobalt | kaynak-acma |
| KE-KONU-a | Kaynak etiketi öğrenci metnine basılmaz; piyasa yayını ve Ferrum adı etikette yazılmaz. | kobalt | okuma |
| SIRA-1 | Konular §10'daki onaylı kitap sırasını ve konu kodlarını (bölüm-sıra, ör. 10-5-1) izler. | kobalt | okuma |

### Konu_Motoru_Taslak_Onay.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KMT-2 | 'Konu' biçiminde önce başlık sırası ve ilk blok verilir, kalanı onaydan sonra yazılır. | karbon | okuma |
| KMT-3 | 'Birleştir' biçiminde onaylı parçalara yeni bilgi eklenmez. | karbon | okuma |
| KM6 | Verilen metnin sırası ve bilgisi korunur, cümle, örnek ve sayı yenilenir; 'birebir' denirse dokunulmaz ve bilimsel yanlış ayrıca bildirilir. | karbon | okuma |
| KM8a | UYGULA için önce soru havuzuna bakılır (havuz_bak.py), uygun soru yoksa yeni soru yazılır. | grafit | betik |

### Mufredat_ve_MEB_Mantigi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| MUF-1 | Her soru, test, etkinlik ve deneme yazılmadan önce Müfredat ve MEB Mantığı dosyası okunmuş olmalıdır. | femily | okuma |
| BK5–BK13 | Kimyada bağlam önce Bağlam Havuzu'ndan seçilir ve seçim ile bağlam kartı Bağlam Motoru (baglam-motoru skill'i ya da baglam/Baglam_Kurallari.md) ile yapılır. | grafit | okuma |
| KE1a | Yazılan her soru (havuz, test, deneme, UYGULA, BAĞLAM KUR) dolu bir kaynak alanı taşır. | kobalt | okuma |
| KE2a | Etikette yalnız MEB ders kitabı (MEB 9–12), MEBİ, OGM Materyal (OYSS dahil) ve öğretim programı anılır. | kobalt | okuma |
| KE2b | Piyasa yayını (Orbital, Oktet, Bilgi Sarmal, Palme, Apotemi vb.) ve Ferrum kitabı etikette hiçbir zaman anılmaz, soru oradan esinlenmiş olsa bile. | kobalt | okuma |
| KE2c | Esin kaynağı piyasa yayınıysa etikete sorunun MEB, MEBİ ya da OGM karşılığı, o da yoksa KE4 program dayanağı yazılır. | kobalt | kaynak-acma |
| KE3a | Etiket '<kaynak> s. <basılı sayfa> · <bölüm ve numara>[/<soru no>] [ve …] — <ilişki>' biçiminde yazılır. | kobalt | okuma |
| KE3b | Etiketteki ilişki yalnız benzeri, ölçer, uyarlaması, devamı ya da dayanak sözcüklerinden biridir ve sorunun kaynakla gerçek ilişkisine uyar. | kobalt | okuma |
| KE4a | Etiketteki sayfa kitabın basılı sayfa numarasıdır, PDF sayfa numarası değildir. | kobalt | kaynak-acma |
| KE4b | Sayfa kaynak açılıp görülmeden yazılmaz; uydurma sayfa ya da madde olmaz. | kobalt | kaynak-acma |
| KE4c | Etiket hiçbir zaman boş kalmaz ve 'karşılığı yok' yazılmaz (kullanıcı kararı 13.12.2026). | kobalt | okuma |
| KE4d | MEB, MEBİ ve OGM'de karşılık yoksa etikete 'Program <kazanım kodu> <alt madde> · <alt madde içeriği> — dayanak' biçiminde program dayanağı yazılır. | kobalt | okuma |
| KE4e | Erişilemeyen kaynak (OGM girişi gibi) etikete yazılmaz ve kayda 'erişilemedi' notu düşülür. | kobalt | okuma |
| KE5a | Bağlam setinde kaynak etiketi her soruya ayrı yazılır. | kobalt | okuma |
| KE5b | Bağlamın banka kimliği (BK9) kaynak etiketinden ayrı alanda tutulur. | grafit | okuma |
| KE5c | JSON'da etiket soruda "kaynak" alanına, çıktı tablosunda 'Kaynak' sütununa yazılır. | kobalt | okuma |
| KP1a | Bir ÖÇ'nün soruları yazılmadan önce o ÖÇ'ye ait bütün resmî sorular (MEB etkinlik, Kontrol Noktası, tema sonu Ölçme ve Değerlendirme; MEBİ; OGM Materyal ve OYSS) kapsama tablosunda listelenir. | kobalt | kaynak-acma |
| KP1b | Kapsama tablosunun her satırında kaynak, sayfa ve no, soru biçimi, süreç bileşeni, uyaran türü ve öğrencinin yaptığı iş yazılır. | kobalt | okuma |
| KP2a | Kapsama tablosundaki her resmî madde havuzda en az bir soruyla karşılanır ve o sorunun etiketi maddeyi anar. | kobalt | okuma |
| KP2b | Karşılanmayan resmî maddeye yeni soru yazılır. | grafit | okuma |
| KP3a | Resmî kaynakta görülen her soru biçimi (model değerlendirme, deney ve değişken, tablo tamamlama, D/Y, eşleştirme, sınıflama, aşama karşılaştırma, OYSS alt maddeleri) havuzda en az bir kez bulunur. | grafit | okuma |
| KP4 | Resmî sorunun cümlesi, verisi ve görsel kompozisyonu kopyalanmaz; aynı bilgi ve beceri yeni olay ya da yeni veriyle ölçülür. | grafit | kaynak-acma |
| KP5a | ÖÇ bitince 'kaynak maddesi → havuz soruları' kapsama raporu teslim edilir ve karşılanmayan madde sayısı 0 olur. | kobalt | okuma |
| KP5b | Kapsama raporunda erişilemeyen kaynak ayrıca yazılır. | kobalt | okuma |
| MUF-KL4 | Bağlamın banka kimliği cevap anahtarına yazılır ya da bağlam açıkça 'banka dışı' olarak işaretlenir. | grafit | betik |
| KP5c | Kapsama raporunda karşılanmayan resmî madde sayısı 0 olmadan ÖÇ teslim edilmez. | kobalt | okuma |

### Ogrenme_Gunlugu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| OG-1 | Her öğrenme döngüsü Öğrenme Günlüğü'ne tarih, branş, durum, kaynak (tür · güven), öğrenilen (katman), tashih, onay ve sürüm sütunlarıyla bir satır olarak düşülür. | izotop | okuma |
| OG-2 | Günlükteki her öğrenme satırı kullanıcı onayı ve etkilenen standardın yeni sürüm numarasıyla kaydedilir. | izotop | okuma |
| OG-21 | Bağlam Bankası aramasında eş sözcükler de taranır. | grafit | okuma |
| OG-22 | Aynı bağlam kitapta tekrar kullanılmaz; test_denetle.py bağlam tekrarı denetiminden geçer. | grafit | betik |
| OG-25 | Bağlam kartında Sahne ve Kanıt haritası satırları ile cizim sahne tarifi bulunur. | grafit | okuma |
| OG-matris | Kural matrisinde her kurala bir üretici ve ondan ayrı bir bağımsız denetçi atanır; denetçisiz kural bırakılmaz. | femily | okuma |
| OG-karar | Kullanıcı kararları İzotop karar defterine (standart/izotop/) kaydedilir. | izotop | okuma |

### Soru_Sinifi_ve_Turu_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| Sınıf3-PDF2 | Öğretmen 3 soruluk set isterse PDF üretiminden önce kendisine 'iki mi, dört mü?' diye sorulur. | femily | okuma |

### Test_Motoru_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| AKIS-1 | Test kitabı tema → bölüm → ÖÇ sırasını izler; her ÖÇ'den sonra TTür1, her bölüm sonunda TTür2 ve TTür3, tema sonunda tema testi, TTür5 ve 2. temadan itibaren TTür4 gelir. | femily | okuma |
| TK4 | Aynı bağlam, aynı veri seti ya da aynı kök–sayı kombinasyonu kitapta ikinci kez kullanılmaz ve etkinlik ile deneme demolarıyla çakışmaz. | grafit | okuma |

### Test_Motoru_Taslak_Onay.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| TK4 | Aynı bağlam, veri seti ya da kök–sayı kombinasyonu kitapta ikinci kez kullanılmaz ve etkinlik/deneme demolarıyla çakışmaz. | grafit | betik |

### izotop/2026-12-13_Femily_talimati.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| FT5-1 | Femily her talebi önce analiz eder; yalnız gerekli ajanları çalıştırır. | femily | okuma |
| FT5-2 | Küçük düzeltmede bütün ajanlar çalıştırılmaz. | femily | okuma |
| FT5-3 | Bağımsız işler paralel, bağımlı işler sıralı yürür. | femily | okuma |
| FT5-4 | Her ajan yalnız kendi uzmanlığında çalışır; alt ajanlar kendiliğinden ajan açmaz. | femily | okuma |
| FT5-5 | İki ajan aynı dosyaya eş zamanlı yazmaz. | femily | okuma |
| FT5-6 | Üretici kendi içeriğinin bağımsız denetçisi olamaz. | femily | okuma |
| FT5-7 | Bağımsız denetçiye üretim geçmişi, doğru cevap ve çözüm önceden verilmez. | femily | okuma |
| FT5-9 | Bulgular üreticiye döner; düzeltmeden sonra ilgili denetim tekrarlanır. | femily | okuma |
| FT5-11 | Çözülebilir sorun kullanıcıya taşınmaz; çözülemeyen önemli karar gerekçeyle sunulur. | femily | okuma |
| FT5-12 | Yalnız bir kısmın değişmesi istendiyse kabul edilmiş bölümler korunur. | femily | okuma |
| FT5-13 | Kullanıcının son açık kararı önceki tercihlerden önceliklidir. | femily | okuma |
| FT5-14 | Her yeni işte ilgili proje notları, standartlar, kataloglar ve motorlar okunur. | femily | okuma |
| FT5-15 | Erişilemeyen kaynak, çalışmayan ajan, yapılmayan denetim yapılmış gibi gösterilmez. | femily | okuma |
| FT5-16 | Bağımsız alt ajan yoksa sınırlılık yazılır; rol değiştirerek öz denetim kurul denetimi diye sunulmaz. | femily | okuma |
| FT5-17 | Kullanıcı istemedikçe dosya silinmez, eski sürümün üzerine yazılmaz, dışarı gönderilmez. | femily | okuma |
| FT5-18 | Nihai yayın onayı kullanıcınındır. | femily | okuma |
| FT7-8 | Sayı artırmak için benzer soru tekrarlanmaz. | grafit | okuma |
| FT7-9 | Aynı harfler, elementler, bileşikler ve kalıplar sürekli kullanılmaz. | grafit | okuma |
| FT7-15 | Sohbet içi teslimde cevap sorunun hemen altındadır. | femily | okuma |
| FT8-1 | Bağlam Bağlam Motoru ile hazırlanır. | grafit | okuma |
| FT8-11 | Her bağlam için sahne ve kanıt bilgisi kaydedilir. | grafit | okuma |
| FT9-1 | Her ÖÇ'de program, MEB kitabı, ölçme bölümleri, MEBİ, OGM Materyal, EBA/karekod ve güncel resmî materyaller birlikte incelenir; erişilemeyen 'erişilemedi' diye yazılır. | kobalt | kaynak-acma |
| FT9-2 | Her sorunun etiketinde ÖÇ kodu, kaynak adı, doğrulanmış basılı sayfa, varsa etkinlik/soru no ve ölçülen bilgi-beceri bulunur. | kobalt | kaynak-acma |
| FT9-3 | Doğrudan resmî karşılık yoksa programdaki doğrulanmış dayanak yazılır. | kobalt | kaynak-acma |
| FT9-4 | Ticari yayınlar ve Ferrum soruları resmî kaynak etiketi olarak kullanılmaz. | kobalt | betik |
| FT9-6 | Her ÖÇ için kapsama tablosu hazırlanır; resmî kaynaktaki beceriler havuzda karşılanır. | kobalt | kaynak-acma |
| FT1-1 | Rakip yayın içeriği kopyalanmaz; yalnız sayı, element ya da isim değiştirerek soru üretilmez. | k3 | okuma |
| FT1-2 | İncelenmeyen kaynak hakkında değerlendirme uydurulmaz. | k3 | okuma |
| FT1-10 | İzotop onaylanmamış öneriyi kalıcı kurala dönüştürmez. | izotop | okuma |

### projeler/FERRUM-BOLUM-CALISMA-KOKU-2026-12-11.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KOKU-1 | Bölüm çıktıları FeWrite altında bölümü ayırt eden sürümlü dosyalar olarak tutulur ve mevcut FeWrite içeriğinin üzerine izinsiz yazılmaz. | izotop | okuma |
| KOKU-2 | Eski Ferrum Yayınları kökündeki dosyalar taşınmaz ve silinmez; yalnız karar, kaynak ve geçmiş için okunur. | izotop | okuma |
| KOKU-3 | Hiçbir geçmiş onay yeni içeriğin onayı sayılmaz. | femily | okuma |
| KOKU-4 | Ferrum bölüm sohbet kodları (09-01…11-03) FeWrite motor bölüm kodlarıyla karıştırılmaz. | izotop | okuma |
| KOKU-5 | Ferrum bölüm işlerinde FK-049 ve kullanıcının daha yeni açık kararları esas alınır. | izotop | okuma |
| FBK-1 | Yeni bölüm çıktıları FeWrite altında bölümü ayırt eden sürümlü dosyalar olarak tutulur ve mevcut FeWrite içeriklerinin üzerine izinsiz yazılmaz. | femily | okuma |
| FBK-2 | Eski Ferrum Yayınları kökündeki dosyalar taşınmaz ve silinmez, yalnız başvuru için okunur. | izotop | okuma |
| FBK-4 | Ferrum sohbet bölüm kodları (09-01 … 11-03) FeWrite motor bölüm kodlarıyla karıştırılmaz. | izotop | okuma |
| FBK-5 | Çalışma kökü kararı yeni içerik üretme ya da eski çıktıları toplu yeniden üretme emri sayılmaz. | femily | okuma |

### projeler/FerrumOne.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| F1-2 | FerrumOne pilotundaki maddeler FeWrite denemesine doğrudan aktarılmaz; FeWrite denemesi 5 seçenekli ve netlidir. | titrasyon | okuma |
| F1-3 | Yapay zekânın yazdığı soru resmî OYSS zümre sorusu olarak sunulmaz, yalnız hazırlıkta kullanılır. | grafit | okuma |
| F1-6 | Öğretmen ekranında simülasyon varsa testten önce gelir. | neon | okuma |
| F1-16 | Pilot rubrik resmî e-Okul puanlaması veya doğrulanmış otomatik notlandırma olarak sunulmaz. | titrasyon | okuma |
| F1-17 | İçerik pilotunda her madde için ÖÇ, kaynak sayfası, kullanım hakkı, çözüm ve rubrik kaydedilir. | izotop | okuma |
| F1-18 | Form onaylı soru kimliğine ve sürümüne bağlanır; anlamlı değişiklik yeniden onaylatılır. | izotop | okuma |
| F1-3~2 | Yapay zekâ ile yazılan soru resmî OYSS zümre sorusu diye sunulmaz, yalnız hazırlıkta kullanılır. | grafit | okuma |
| F1-8~2 | 10. sınıf 1. dönem 1. yazılı senaryo sayısı (FeWrite 6, FerrumOne 5) OYSS hazırlığından önce MEB tablosuyla kontrol edilir. | kobalt | kaynak-acma |
| F1-9~2 | Ajan önerisi kullanıcı kararı diye kaydedilmez. | izotop | okuma |
| F1-14~2 | İçerik pilotunda her soru için ÖÇ, kaynak sayfası, kullanım hakkı, çözüm ve rubrik kaydedilir. | kobalt | okuma |
| F1-16~2 | Cevap anahtarı öğrenciye teslimden önce kapalı tutulur. | femily | okuma |
| F1-18~2 | Pilot rubrik resmî e-Okul puanlaması ya da doğrulanmış otomatik notlandırma olarak sunulmaz. | titrasyon | okuma |

### projeler/FerrumOne_Sohbetlerden.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| F1S-1 | Öğretmen demosundaki 108 test ve 90 açık uçlu soru Codex taslağıdır; FeWrite standardından geçmeden onaylı içerik sayılmaz. | femily | okuma |
| F1S-2 | 'Öneri' diye işaretlenmiş satırlar kullanıcı kararı olarak kaydedilmez. | izotop | okuma |
| F1S-3 | Konu blok adımları Haftalık Plan → Ders Notu → İnteraktif Etkinlik → Simülasyon → Ödev sırasını, bölüm sonu Konu Denemesi → Gelişim İzleme Sınavı → OYSS Hazırlık sırasını izler. | femily | okuma |
| F1S-1~2 | 'Öneri' olarak işaretli satırlar kullanıcı kararı sayılmaz ve kural olarak uygulanmaz. | izotop | okuma |

### projeler/Ferrum_09-03_Ders_Akisi_v1.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DA-1 | 09-03 bölümüne devam ederken öğretmenin seçtiği dört çift örnek sayfa açılır ve öğretmenin sonradan belirttiği düzeltmeler önceliklidir. | karbon | kaynak-acma |
| DA-10 | Birbirine yakın iki soru ancak öğrencinin yaptığı işlem değişiyorsa birlikte tutulur. | grafit | okuma |
| DA-23 | Birleştirmede her uygulama konusu, görseli, kökü, seçenekleri ve cevabıyla birlikte izlenir. | femily | okuma |
| DA-24 | Son dizgide bulunan soru, daha yeni bir taslak üretildi diye değiştirilmez. | femily | okuma |
| DA-25 | Yalnız istenen parça ve ona bağlı cevap, görsel ve numaralar güncellenir. | femily | okuma |
| DA-26 | Tek akış verilirken eski sorular yeniden üretilmez, seçilen sürümler bir araya getirilir. | femily | okuma |
| DA-31 | Kaynak sayfa veya etkinlik numarası yazılmadan önce güncel program, MEB, MEBİ ve ilgili dijital içerik doğrulanır. | kobalt | kaynak-acma |
| DA-32 | Uygulama devam numarası son dizgiden alınır. | femily | okuma |
| DA-33 | Önceki bir uygulamada sorulan ilişki aynı sırayla yeniden sorulmaz. | grafit | okuma |
| DA-38 | Teslim son kabul edilen sayfayla karşılaştırılır; talep dışı değişiklik, düşen görsel ya da geri gelen eski soru bulunmaz. | femily | okuma |
| F93-7 | Birbirine yakın iki soru yalnız öğrencinin yaptığı işlem değişiyorsa birlikte tutulur. | grafit | okuma |
| F93-22 | Son dizgide bulunan soru daha yeni taslak üretildi diye değiştirilmez; yalnız istenen parça ve ona bağlı cevap, görsel ve numaralar güncellenir. | femily | okuma |
| F93-23 | Birleştirmede eski sorular yeniden üretilmez, seçilen sürümler bir araya getirilir ve her uygulama konusu, görseli, kökü, seçenekleri ve cevabıyla izlenir. | femily | okuma |
| F93-27 | Kaynak sayfa ya da etkinlik numarası yazılmadan önce güncel program, MEB, MEBİ ve ilgili dijital içerik doğrulanır. | kobalt | kaynak-acma |
| F93-32 | Teslimden önce son kabul edilen sayfayla karşılaştırılarak talep dışı değişiklik, düşen görsel ya da geri gelen eski soru olmadığı doğrulanır. | femily | okuma |
| F93-34 | Öğretmenin sonradan belirttiği düzeltmeler örnek sayfalardan önceliklidir. | izotop | okuma |

### projeler/Ferrum_Konu_Yazimi_Sohbetlerden.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| FKY-3 | 'Sıra ile ver' isteğinde onaylı metin, görsel ve sorular yeni içerik eklenmeden tek akışta, cevaplar sonda verilir. | femily | okuma |
| FKY-5 | 'Buna benzer soru yaz' isteğinde aynı kalıp ve kök korunur; yalnız madde, sayı ya da tepkime değişir. | grafit | okuma |
| FKY-8 | Bölümün tümü tek seferde dökülmez; önce basamak listesi, sonra blok blok yazılır. | karbon | okuma |
| FKY-27 | Verilen metnin sırası, madde sayısı ve bilgisi korunur; cümle, örnek, sayı ve çizim yenilenir; yeni terim eklenmez. | karbon | okuma |
| FKY-13~2 | Verilen metin yeniden yazılırken madde sayısı korunur ve yeni terim eklenmez. | karbon | okuma |
| FKY-31~2 | Kural listesiyle kullanıcı sözü çelişirse kullanıcının son sözü geçerlidir. | izotop | okuma |

### projeler/Ferrum_Yayinlari.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| FY-7 | Onaylı soruda yalnız istenen öğe değiştirilir. | grafit | okuma |
| FY-9 | Her resmî öğrenme çıktısının ayrı kalıcı görevi vardır ve genel kararlar kimlikle sicile işlenir. | izotop | okuma |
| FY-10 | Üretim temiz denetim → dizgi → dizgi kontrolü → video sırasını izler. | femily | okuma |
| FK-014 | Kapsam için güncel MEB/TYMM programı, ders kitabının ilgili bütün sayfaları, QR ve bağlantıları, açtıkları OGM/EBA içerikleri ve aynı ÖÇ'ye bağlı resmî ölçme materyalleri birlikte incelenir. | kobalt | kaynak-acma |
| FY-11 | Kaynak kimliği, sürüm, erişim tarihi ve sınır kaydedilir; basılı kitap ile resmî dijital tamamlayıcı ayrı kaydedilir. | kobalt | okuma |
| FK-016 | Resmî ve ticari soru, bağlam, özgün görsel veya veri dizisi yeni içeriğe taşınmaz. | grafit | okuma |
| FK-003 | Orbital ve rakip fasiküller yalnız ürün mimarisi ve kalite karşılaştırması için kullanılır. | k3 | okuma |
| FK-040 | Ferrum işinde her çizimden önce Shutterstock araştırması yapılır ve çizim özgün ve işlevsel olur (FeWrite'ta kullanıcı kararı bekliyor). | krom | okuma |
| FY-14 | Görsel popülerlik iddiası kanıtla desteklenir. | k3 | okuma |
| FK-024 | Her çıktı için tek KİM.x.x.x ana klasörü ve altında numaralı etkinlikler kullanılır. | neon | okuma |
| FY-19 | Kaynak derlemesinde seçilen tam sayfalar değiştirilmeden ayrılır; özgün tasarım yalnız açık istekle yapılır. | kobalt | okuma |
| FY-20 | Femily kritik ve önemli denetim bulgularını ilgili üreticiye iade eder ve düzeltilmiş sürümü yeniden denetletir. | femily | okuma |
| FY-21 | Temiz sürüm İNSAN_ONAYI aşamasına gelir; nihai yayın onayı insandadır. | femily | okuma |
| FY-22 | Mevcut dosyalar için üzerine yazmak yerine yeni sürüm veya açık yama kullanılır. | izotop | okuma |
| FY-23 | ÖDK/yazarlık işinde FK-032 standardı ve FK-038/039 rehberi bütünüyle okunur. | karbon | okuma |
| FY-24 | İş K0 senkron → K1 kaynak → K2 çıktı-süreç-kanıt → K3 pazar → K4 tasarım → K5 ÖDK → K6 üretim → K7 bağımsız denetim → K7R düzeltme → K8 insan onayı zinciriyle yürür. | femily | okuma |
| FY-25 | PDF'den soru istenirse K6-P açılır, Maarif Kaynaklar PDF'leri sayfa sayfa incelenir ve soru sıfırdan yazılır. | grafit | kaynak-acma |
| FY-26 | PDF girdili soruda Platin, Kobalt, Titrasyon-denetim, Argon ve Rodyum ayrı hüküm verir; görsele Prizma da bakar. | femily | okuma |
| FY-28 | Test sayfası etkinlik olarak sınıflandırılmaz. | neon | okuma |
| FY-31 | İNSAN_ONAYI, denetim kabulü, stil onayı, Word/PDF oluşması ve teknik test ayrı aşamalardır; yayın hükmü sürümün onay kaydından alınır. | femily | okuma |
| FY-36 | Yayınevi testi etkinlik, eski program ya da eksik dijital tarama güncel kapsam kanıtı sayılmaz. | kobalt | okuma |
| FY-7~2 | Onaylı soruda yalnız istenen öge değiştirilir. | grafit | okuma |
| FY-9~2 | Soru prompt standardındaki FK-033/035 atlas zorunluluğu eskidir ve uygulanmaz. | izotop | okuma |
| FY-11~2 | Kitap, video, ödev ve FerrumOne etkinliği aynı öğrenme çıktısı kimliğine bağlanır. | kobalt | okuma |
| FY-12~2 | Her resmî öğrenme çıktısının ayrı kalıcı görevi tutulur ve genel karar kimlikle sicile işlenir. | izotop | okuma |
| FY-13~2 | Yeni görev veya sıra değişikliğinden önce '01. Planlama' kontrol edilir. | femily | okuma |
| FY-15~2 | Kullanılan her kaynağın kimliği, sürümü, erişim tarihi ve sınırı kaydedilir. | kobalt | kaynak-acma |
| FY-16~2 | Basılı ders kitabı ile resmî dijital tamamlayıcı (QR, OGM, EBA) ayrı kaydedilir. | kobalt | kaynak-acma |
| FY-18~2 | Resmî etkileşimlerde erişilebilen yönerge, doğru/yanlış, geri bildirim ve tekrar akışları denenerek incelenir. | kobalt | kaynak-acma |
| FY-32~2 | Resmî ve ticari kaynaklardaki soru, bağlam, özgün görsel ya da veri dizisi yeni içeriğe taşınmaz. | grafit | okuma |
| FY-38 | Ferrum'da her çizimden önce Shutterstock araştırması yapılır ve çizim özgün ve işlevsel olur (FK-040). | krom | okuma |
| FY-39 | Görselin popülerliğine ilişkin iddia kanıtla desteklenir. | krom | kaynak-acma |
| FY-51 | Femily kritik ve önemli denetim bulgularını ilgili üreticiye iade eder ve düzeltmeyi yeniden denetletir. | femily | okuma |
| FY-52 | Temiz sürüm İNSAN_ONAYI aşamasına gelir ve nihai yayın onayı insandadır. | femily | okuma |
| FY-53 | Mevcut dosyalar değiştirilirken yeni sürüm veya açık yama kullanılır. | izotop | okuma |
| FY-54 | Üretim K0 senkron → K1 kaynak → K2 çıktı–süreç–kanıt → K3 pazar → K4 tasarım → K5 ÖDK → K6 üretim → K7 bağımsız denetim → K7R düzeltme → K8 insan onayı sırasını izler. | femily | okuma |
| FY-55 | Devir kaydında sürüm, kaynak ve karar kimlikleri, dosyalar, risk ve sonraki sorumlu bulunur. | izotop | okuma |
| FY-56 | PDF'ten soru istendiğinde ilgili Maarif kaynak PDF'leri sayfa sayfa incelenir, resmî zincir tamamlanır ve soru sıfırdan yazılır (K6-P). | grafit | kaynak-acma |
| FY-57 | K6-P sorusuna Platin, Kobalt, Titrasyon-denetim, Argon ve Rodyum ayrı hüküm verir; görsele Prizma da bakar. | femily | okuma |
| FY-64 | Motor eğitimi kaynak → öğrenme raporu → onay → kanonik katalog/JSON ve günlük → skill_derle.py sırasını izler. | izotop | betik |
| FY-65 | İNSAN_ONAYI, denetim kabulü, stil onayı, Word/PDF oluşması ve teknik test ayrı aşamalardır; yayın hükmü ilgili sürümün onay kaydından alınır. | izotop | okuma |
| FY-70 | PDF'ten kaynak sayfası ayırma kararı özgün soru yazma sürecinden ayrı yürütülür. | kobalt | okuma |
| FY-71 | Bir yayınevinin testi etkinlik, eski program ya da eksik dijital tarama güncel kapsam kanıtı sayılmaz. | kobalt | kaynak-acma |

### skills/baglam-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BAGLAM-3 | Olay seçmeden önce Baglam_Kurallari.md (BK5–BK13) okunur ve bul.py ile öneri alınır. | grafit | betik |
| BAGLAM-4 | FeWrite'ta daha önce kullanılan bağlamlar bul.py --haric ile çıkarılır. | grafit | betik |
| BAGLAM-5 | Kullanıcı kendi olayını verdiyse banka araması yapılmaz, kart o olaydan yazılır ve kimlik yerine 'banka dışı' denir. | grafit | okuma |
| BAGLAM-18 | Setteki her öncül ve seçenek öteki soruların cevaplarıyla ve aynı konudaki tek sorularla çapraz okunur; çakışan soru ayni_teste_konmamali alanına yazılır. | grafit | okuma |
| BK9-b | Bağlam kimliği yalnız öğretmen bölümüne yazılır, öğrenci metnine yazılmaz. | grafit | okuma |
| BAGLAM-27 | Yeni olay eklenmeden önce havuzda adları tek tek aranır; varsa eski kayda veri ya da kaynak eklenmesi önerilir. | grafit | betik |
| BAGLAM-28 | Aynı olay başka bir çıktıya ve başka bir soruya gidiyorsa yeni kayıt açılır. | grafit | okuma |
| BAGLAM-29 | Bağlam adayı cümleleri özgündür, kaynaktan kopyalanmaz. | grafit | okuma |
| BAGLAM-30 | Bağlam adayı @ (çıktılar, tür, başlık), N, K, V, S, D, Q satırlarıyla yazılır; ilk çıktı kaydın yeridir. | grafit | okuma |
| BAGLAM-31 | Q satırına kaynak ve sayfa, sayfasızsa kurum ve yıl, öğretmen gözlemiyse 'Ferrum: öğretmen gözlemi, 2026' yazılır. | grafit | okuma |
| BAGLAM-32 | Soru fikri olmayan çıktı bağlam kaydına eklenmez. | grafit | okuma |
| BAGLAM-37 | Bağlam adayı kullanıcı onayından önce havuza işlenmez. | femily | okuma |
| BAGLAM-38 | Onaylı kayıt notlar/ altındaki numaralı dosyaya eklenir ve derle.py ile skill_derle.py çalıştırılır. | izotop | betik |
| BAGLAM-39 | kimlikler.json silinmez ve kayıt başlıkları değiştirilmez. | izotop | betik |
| BAGLAM-40 | Eski bir kayıtla aynı olayı anlatan yeni kaydın iki kimliği notlar/esler.txt'ye bir satır olarak yazılır ve yeniden derlenir. | izotop | betik |
| BAGLAM-41 | Bağlam kuralları (BK) değişikliği skill içinde yapılmaz, motorlari-egit akışına gider. | izotop | okuma |
| BAGLAM-42 | Besle, hedef çıktı, Tip, Sınıf ve soru sayısı belli olmadan başlamaz; soru isteği doğrudan bağlam motoruna geldiyse önce soru-motoru çağrılır. | femily | okuma |
| BAGLAM-45 | Kullanıcı bağlam kimliği verdiyse bul.py --id ile o kayıt kullanılır. | grafit | betik |
| BAGLAM-49 | Bul isteğinde ilgisiz kayıtlar elenir, kalanlar 'kimlik · bir cümle · öğrenme çıktısı' biçiminde, uzunsa en iyi sekizi listelenir ve soru yazılmaz. | grafit | betik |
| BAGLAM-50 | Yeni kaynaktan gelen onaylı kayıt notlar/ altında yeni numaralı dosyaya eklenir; FeWrite klasörü yoksa hazır kayıt metin olarak verilir. | izotop | okuma |

### skills/deneme-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| D9-a | Deneme kitabında aynı bağlam kimliği ikinci kez kullanılmaz; önceki denemeler --haric denemeler/ ile çıkarılır. | grafit | betik |
| D9-b | Deneme kitabında bağlam ya da kök tekrarı olmaz. | grafit | betik |
| DENEME-21 | YKS dağılımı 2028 ve sonrası için kullanıcıca teyitlidir; ÖSYM yapıyı değiştirirse yalnız §1b ve konu_paylari motorlari-egit akışıyla güncellenir. | izotop | okuma |
| DENEME-22 | 12. sınıf OYSS tablosu 2026-27'de yayımlandığı eski kazanım kodlarıyla (12.1.1.1 …) aynen kullanılır. | kobalt | kaynak-acma |
| DENEME-31 | Deneme bağlam aramasında soru planındaki çıktılar birlikte verilir; konu denemesinde bölümün bütün listesine bakılıp seçilenler --id ile açılır. | grafit | betik |

### skills/denetim-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DENETIM-7 | Anlaşılamayan soruda iki görüş birer cümleyle kullanıcıya sunulur. | femily | okuma |
| DENETIM-19 | Geçmeyen soruyu baskıdan çıkarmak ya da değiştirmek kullanıcının kararıdır. | femily | okuma |
| DENETIM-20 | Yeni tür kusur kataloğun kusur defterine satır olarak eklenir; makine yakalayabiliyorsa denetim.py'ye kontrol yazılır. | izotop | okuma |
| DENETIM-22 | Basılmaz sonucunda düzeltmeyi Codex yapacaksa yapılacak iş ortak günlüğe yazılır. | femily | okuma |
| DENETIM-23 | Kör çözücü çözümü bitirince isle komutunu çalıştırır ve sonucu ortak günlüğe yazar. | femily | betik |

### skills/konu-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KONU-4 | Verilen metnin ve ekran görüntüsündeki her satırın bilgisi sırayla çıkarılır. | karbon | okuma |
| KONU-9 | Kaynağın sırası ve bilgisi korunur, yeni terim eklenmez. | karbon | okuma |
| KONU-10 | Kaynağın cümlesi, örneği ve sayısı yenilenir; eş anlamlı sözcük değiştirmek yenileme sayılmaz, cümle baştan kurulur. | karbon | okuma |
| KE-K1 | Her UYGULA ve BAĞLAM KUR sorusunun öğretmen sürümünde başlıkta ('UYGULA 34 · MEB Kontrol Noktası 2.3') ve altında (sayfa ve soru) kaynak etiketi bulunur. | kobalt | kaynak-acma |
| KE-K2 | Konu anlatımı kaynak etiketinde yalnız MEB, MEBİ, OGM anılır; piyasa ve Ferrum adı geçmez ve etiket öğrenci metnine basılmaz. | kobalt | okuma |
| KONU-20 | MEB kitabına ulaşılamıyorsa metnin altına tek satır 'MEB sayfasına bakılamadı.' yazılır. | karbon | okuma |
| KM8 | UYGULA yazmadan önce havuz_bak.py ile soru havuzuna bakılır; uygun soru kısaltılarak kullanılır, yoksa yazılır. | karbon | betik |
| KONU-21 | BAĞLAM KUR yazmadan önce baglam-motoru Besle adımları uygulanır ve metne bağlam kimliği yazılmaz. | karbon | okuma |
| KONU-24 | Konu motoru kataloğu kural değişikliği için skill içinde değiştirilmez, motorlari-egit akışına gider. | izotop | okuma |
| KONU-28 | Kaynak etiketinde kullanıcı MEB sayfasını verdiyse o, vermediyse bilgisayardaki MEB kitabında görülen sayfa kullanılır. | karbon | kaynak-acma |
| KONU-29 | Maarif MEB Dökümanları klasöründeki MEB kitapları yalnız okunur, değiştirilmez. | femily | okuma |

### skills/soru-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| SORU-1 | Onaylı soru standartları 'daha iyi olur' diye esnetilmez; bir kural uymuyorsa çıktıda belirtilir ve kullanıcıya sorulur. | femily | okuma |
| KP1-KP5 | Havuz, konu ya da ÖÇ testi yazılırken kapsama tablosu çıkarılır, ÖÇ'nün MEB, MEBİ ve OGM soruları listelenir ve yazılan sorular bunların hepsini karşılar. | kobalt | kaynak-acma |
| KE-1 | Her soruya öğretmen kaynak etiketi verilir ve bu etiket öğrenci sayfasında basılmaz. | kobalt | okuma |
| KE-2 | Kaynak etiketinde yalnız MEB, MEBİ, OGM Materyal ya da program anılır; piyasa yayını ve Ferrum, esinlenilse bile asla anılmaz. | kobalt | okuma |
| KE-3 | Kaynak etiketi 'MEB 9 s. 133 · Kontrol Noktası 2.3/2 ve s. 219 · Ölçme ve Değerlendirme 15 — benzeri' biçimindedir. | kobalt | okuma |
| KE-4 | Etiketteki sayfa basılı sayfa numarasıdır ve kaynak açılıp görülerek yazılır. | kobalt | kaynak-acma |
| KE-5 | MEB/MEBİ/OGM karşılığı yoksa etiket boş bırakılmaz ve 'karşılığı yok' yazılmaz; 'Program KİM.x.y.z <alt madde> · <alt madde içeriği> — dayanak' yazılır. | kobalt | okuma |
| KE-6 | JSON çıktısında kaynak etiketi 'kaynak' alanına yazılır. | kobalt | okuma |
| BK9 | Bağlamlı soru varsa öğretmen tablosunun altına tek bağlam satırı yazılır ('Bağlam: 3 → B-10.1.9-05 · 6 → banka dışı'). | grafit | okuma |
| SORU-33 | Yeni kaynak ya da kural değişikliği isteğinde kural skill içinde değiştirilmez; motorlari-egit akışına (öğrenme raporu → onay) yönlendirilir. | izotop | okuma |

### skills/test-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| TK4 | Kitapta soru/bağlam tekrarı yasaktır ve hiçbir seçim bunu kaldıramaz; seçilen bağlam kimlikleri ve önceki testlerin klasörü --haric ile çıkarılır. | grafit | betik |
| TEST-20 | Kimyada test yazılırken baglam-motoru Besle adımlarıyla setlere ve bağlam isteyen sorulara bağlam kartı hazırlanır; kitap planında beceri testi setlerine bağlam kimliği önerilir. | grafit | okuma |
| TEST-26 | Teste bağlam satırı (BK9) ve karne alanı eklenir. | femily | okuma |
| TEST-28 | Test kitabı kataloğu kural değişikliği için skill içinde değiştirilmez, motorlari-egit akışına gider. | izotop | okuma |
| TEST-37 | Kitap planında beceri testlerinin setlerine bağlam kimliği önerilir (ör. 'Set 1: B-10.1.9-05 ...'). | grafit | okuma |

### soru-havuzu/baglam-bankasi/Baglam_Kurallari.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BK5a | Olay, hikâye, deney ya da gerçek veri isteyen soru veya etkinliğin bağlamı önce Bağlam Bankası'ndan seçilir. | grafit | okuma |
| BK5b | Kullanıcı bir bağlam kimliği verdiyse o kayıt kullanılır; çıktı belirtilmediyse hedef ÖÇ kaydın KİM kodudur. | grafit | okuma |
| BK5c | Kullanıcı kendi bağlamını verdiyse bankaya bakılmaz, verilen bağlam kullanılır. | grafit | okuma |
| BK6d | Kayıt hedefe hiç uymuyorsa bu açıkça söylenir ve uyan bir kayıt önerilir. | grafit | okuma |
| BK7a | Bağlam kaydının cümlesi kopyalanmaz; metin yeniden yazılır. | grafit | okuma |
| BK8a | Bir bağlam kimliği aynı testte, kitapta ya da deneme kitabında yalnız bir kez kullanılır; set bir kez sayılır (TK4, D9). | grafit | betik |
| BK8b | Bağlam aramasında önceki testlerde kullanılan kimlikler bul.py --haric ile çıkarılır. | grafit | betik |
| BK8c | Aynı olayı anlatan iki banka kaydı aynı testte birlikte kullanılmaz. | grafit | okuma |
| BK8d | 'Ferrum'da kullanıldı' işaretli kayıt ancak olayı ya da verisi değiştirilerek kullanılır. | grafit | okuma |
| BK8e | Kullanıcı kullanılmış bir kimliği kendisi verdiyse soru yazılır ve kullanıcıya kimliğin kullanılmış olduğu bir cümleyle hatırlatılır. | femily | okuma |
| BK9a | Bağlam kimliği öğrenci sayfasında görünmez. | grafit | okuma |
| BK9b | Cevap anahtarının ya da öğretmen sürümünün sonuna 'Bağlam: 3 → B-10.1.9-05 · 8–9 → B-10.1.9-07 · 6 → banka dışı' biçiminde tek satır eklenir. | argon | okuma |
| BK9c | Değiştirilerek kullanılan banka kaydının kimliği de öğretmen satırına yazılır. | grafit | okuma |
| BK9d | Kurgu ölçüm ya da dış kaynak varsa bağlam satırının altına 'Kurgu: …' ve 'Kaynak: …' satırları yazılır. | grafit | okuma |
| BK9e | JSON'da bağlam kimliği sette baglamlar.<ad>.banka alanına, tek soruda sorunun banka alanına yazılır. | grafit | okuma |
| BK13c | Örnek görsellerin kompozisyonu kopyalanmaz (GS2); yalnız kalite düzeyi alınır. | krom | okuma |
| BAGLAM-A1 | Bağlam araması bul.py betiğiyle, kullanıcının klasöründe ve betiğin tam yolu yazılarak yapılır. | grafit | betik |
| BAGLAM-A4 | Öneriler zayıfsa çıktının bütün listesine (--ozet) bakılır. | grafit | betik |
| BAGLAM-A5 | Gündelik hayat öncüllü (Tip1) soru için arama --tip Tip1 --tur GH filtresiyle yapılır. | grafit | betik |
| BAGLAM-A6 | Grafikli/tablolu (Tip5) soru için arama --tip Tip5 --veri filtresiyle yapılır. | grafit | betik |
| BAGLAM-A7 | Deney sorusu (Tip6, ESınıf4, ETip8) için arama --tip Tip6 --tur DG filtresiyle yapılır. | grafit | betik |
| BAGLAM-A8 | Bağlam seti için arama Sınıf3'te --tip Sınıf3, Sınıf4'te --tip Sınıf4,Sınıf3 filtresiyle yapılır. | grafit | betik |
| BAGLAM-A9 | Karar sorusu (Tip3k, ESınıf5a) için arama --tip Tip3k,ÖM13 filtresiyle yapılır. | grafit | betik |
| BAGLAM-A10 | Keşif etkinliği (ESınıf1) için arama --tur GH,BH,DG filtresiyle yapılır. | neon | betik |
| BAGLAM-A11 | OYSS (Sınıf5) sorusu için arama --tip Sınıf5,Sınıf3 filtresiyle yapılır. | grafit | betik |
| BAGLAM-3.5c | Karar etkinliği tek kayda dayanmaz: olay bir kayıttan, seçenekler ve veri 1–2 ek kayıttan alınır. | neon | okuma |
| BAGLAM-3.8 | Bölüm testinde ve denemede olaylar birbirinden farklıdır; iki soruda aynı olay ya da nesne (ör. iki balon, iki dalgıç) kullanılmaz. | grafit | okuma |
| BAGLAM-A12 | Bölüm testi ya da deneme için bağlam aramasında her öğrenme çıktısına 2 öneri alınır (bul.py --oc <aralık> --oneri 2). | grafit | betik |

### soru-havuzu/taslak/YONERGE.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BOLYON-1 | Bölüm yazarı yalnız soru-havuzu/taslak/<kod>/ klasörüne yazar; başka dosyaya, günlüğe ve git'e dokunmaz. | femily | okuma |
| BOLYON-2 | Bölüm yazarı alt ajan ya da Codex çalıştırmaz. | femily | okuma |
| BOLYON-3 | Yazmadan önce standart/Mufredat_ve_MEB_Mantigi.md tamamı (ÖÇ sınırı ve hesap yasağı) ve MEB_Kimya_9-11_Ogrenme_Ciktilari.md içindeki kendi ÖÇ'lerin süreç bileşenleri okunur. | grafit | okuma |
| BOLYON-4 | Yazmadan önce veri biçimi için 10-4-gazlar-b.js ilk 130 satırı ve app.html 233–330 ile kullanılacak ciz… işlevleri (grafikCizgi, grafikSutun) okunur. | grafit | okuma |
| BOLYON-5 | OYSS için Soru_Sinifi_ve_Turu_Standardi.md 269–335, etiketler için Tip_Katalogu.md okunur ve Tip adları oradan alınır. | grafit | okuma |
| BOLYON-9 | Her soruda kaynak alanı zorunludur ve öğretmen etiketidir; yalnız MEB, MEBİ, OGM Materyal ya da program kaynak olarak yazılır (KE1–KE5). | kobalt | kaynak-acma |
| BOLYON-10 | kaynak etiketinde piyasa yayını ve Ferrum adı yazılmaz. | kobalt | okuma |
| BOLYON-11 | kaynak etiketi 'MEB 9 s. 133 · Kontrol Noktası 2.3/2 — benzeri' biçiminde yazılır. | kobalt | okuma |
| BOLYON-38 | Havuzda aynı kök ya da veri tekrar etmez. | grafit | betik |
| BOLYON-41 | Sorular özgün yazılır. | grafit | okuma |
| BOLYON-52 | Konu denemesinde havuz sorusu tekrarlanmaz. | grafit | okuma |
| BOLYON-58 | OYSS metninde MEB'in resmî senaryosu olduğu iddia edilmez. | grafit | okuma |
| BOLYON-61 | Bölüm son raporu en çok 8 satırdır ve denetim sonucu, yeniden çözümde düzeltilenler ve emin olunmayan soru no'larını içerir. | femily | okuma |
| BOLYON-62 | Sorunun kaynak etiketi standart/Mufredat_ve_MEB_Mantigi.md §4 KE1–KE5 kurallarına uyar. | kobalt | okuma |

### soru-havuzu/taslak/konu/YONERGE.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KONUYON-1 | Konu yazarı yalnız soru-havuzu/taslak/konu/<kod>/ içine yazar. | femily | okuma |
| KONUYON-2 | kitap.txt (Ferrum kitabı) yalnız kapsam ve dil için kullanılır; ondan soru kopyalanmaz. | grafit | okuma |
| KONUYON-3 | gorev.json → mevcut özetindeki sorular tekrarlanmaz. | grafit | okuma |
| KONUYON-4 | Konu işinde taslak/YONERGE.md'nin 'Önce oku', soru alanları, yazım ve Kalite kuralları geçerlidir; 100'lük dağılım, deneme ve OYSS bölümleri geçersizdir. | femily | okuma |
| KONUYON-23 | Konu raporu en çok 6 satırdır ve denetim, düzeltilenler ve emin olunmayan no'ları içerir. | femily | okuma |
| KONUYON-40 | Sorular 12–15'lik parçalar hâlinde yazılır, dosyaya eklenir ve her parçadan sonra denetle.py çalıştırılır. | grafit | betik |
| KONUYON-43 | Aile adı ASCII ve tireli yazılır ve konu koduyla başlar (ör. 10-3-3-kutleden-artan). | grafit | okuma |
| KONUYON-45 | Aynı bölümün yazılmış konuları (taslak/konu/<bölüm>-*/sorular.json) taranır; sayı, madde, kurulum ve bağlam tekrarlanmaz. | grafit | okuma |
| KONUYON-46 | Havuzdaki mevcut bir soruyla aynı fikirdeki soruya 'Havuzdaki mevcut … ile aynı fikir; aynı teste koyma.' biçiminde not alanı eklenir. | grafit | okuma |
| KONUYON-52 | Bağlam seti ya da olay, deney, gerçek veri isteyen soru yazılmadan önce skills/baglam-motoru/SKILL.md okunur ve Besle adımları uygulanır: önce bağlam kartı, sonra soru (kullanıcı kararı 2026-12-08). | grafit | okuma |
| KONUYON-53 | Konu işinde Baglam_Kurallari.md'deki etkinlik ve deneme maddeleri uygulanmaz. | femily | okuma |
| KONUYON-54 | Öğrenme çıktısının bağlam listesi python3 soru-havuzu/baglam-bankasi/bul.py --oc <çıktı> --ozet --haric soru-havuzu/taslak/konu/ ile alınır. | grafit | betik |
| KONUYON-55 | Uygun kayıt varsa bağlam setlerinin en az yarısı bankadan kurulur. | grafit | okuma |
| KONUYON-56 | Bağlamsız sorulardan gündelik hayat, deney ya da gerçek veri isteyenlerde de önce banka kullanılır. | grafit | okuma |
| KONUYON-58 | Aynı olay aynı bölümde yalnız bir kez geçer; başka konuda kullanılmış kimlik ve aynı olayı anlatan kayıt alınmaz. | grafit | betik |
| KONUYON-59 | Bağlam kimliği öğrenciye görünen metne yazılmaz; sette baglamlar.json'daki bağlama, tek soruda soruya "banka": "<kimlik>" alanı eklenir. | grafit | okuma |
| KONUYON-60 | Banka dışı bağlamda banka alanı yazılmaz. | grafit | okuma |
| KONUYON-61 | Bağlam Motoru'nun Besle adımları uygulanır: önce bağlam kartı yazılır, soru ondan sonra yazılır. | femily | okuma |
| KONUYON-62 | Konu işinde bağlam kaydının cümlesi kopyalanmaz; olay yazarın kendi cümleleriyle yazılır. | grafit | okuma |

## Argon-Denetim (dil ve soru standardı) — 333 kural

### CLAUDE_PROJE_REHBERI.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| CPR-1 | 9–11. sınıf kimya ÖDK akışı Hatırla → Ferrum Öğren → Ferrum Uygula sırasını izler. | karbon | okuma |
| CPR-2 | Konu küçük adımlarla doğrudan öğretilir. | karbon | okuma |
| CPR-7 | Tashih raporu başta sonuç özeti, ardından sayfa/test/soru/basılı anahtar/doğru anahtar için tek tablo ve kritik hatalar için ayrı bölümden oluşur. | femily | okuma |

### Deneme_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| D3 | TYT/AYT denemesinde 5 seçenek bulunur; OYSS'de seçenek yoktur (açık uçlu ya da kısa cevaplı). | grafit | okuma |

### Denetim_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DK-M5 | Soru metninde kapanmamış formül işareti bulunmaz. | argon | betik |
| DK-M6 | Olumsuz soru kökündeki olumsuz ifadenin altı çizilir. | argon | betik |
| P7 | Denklem ve sayı–birim çifti satır sonunda bölünmez. | argon | betik |

### Dizgi_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DIZGI-1 | Test, deneme ve yazılı tasarımı elle yeniden kurulmaz; içerik JSON'a yazılır ve ferrum_dizgi.py çalıştırılır. | argon | betik |
| DZ1-a | Test ve deneme A4, iki sütun, 9 pt Arial, iki yana yaslı ve Türkçe hecelemeli basılır. | argon | betik |
| DZ1-b | Yazılı tek sütun ve 10 pt basılır. | argon | betik |
| DZ2-a | Başlık kırmızı-beyaz Fe cam kapsülüdür; kırmızı yarıda "Test n" (denemede "Deneme n", yazılıda "Yazılı n") yazar. | argon | betik |
| DZ2-b | Kapsülün beyaz yarısındaki konu adı en çok 30 harftir. | argon | betik |
| DZ2-c | Kapsülün yanında test türü ve ÖÇ kodu kısa biçimde (ör. KİM.9.1.3–9.1.8) yazılır. | argon | okuma |
| DZ3 | Başlık ve etiketlerde her kelimenin ilk harfi büyük, kalanı küçüktür; tamamı büyük harfli başlık yoktur (çözüm sayfasındaki sınıf etiketi hariç). | argon | okuma |
| DZ7-a | Testte cevap anahtarı son sayfanın altında küçük tablo olarak basılır. | argon | betik |
| DZ7-b | Denemede (DTür1–4) ve TYT/AYT kitabında öğrenci sayfasına cevap anahtarı basılmaz; anahtar öğretmen sayfasında ya da kitap sonundadır (kitapta "anahtar": false). | argon | betik |
| DZ8-b | Sağ sütun bağlam seti görsel + metin + 2 sorudan oluşur. | grafit | okuma |
| DZ8-c | Tam sayfa bağlam setinde bağlam üstte, altında 4–6 soru bulunur. | grafit | okuma |
| DZ9 | Bağlam seti üstünde "Bağlam Kur" yazmaz; yalnız "8 ve 9. soruları aşağıdaki bilgilere göre cevaplayınız." biçiminde yönerge bulunur. | argon | betik |
| DZ10-c | Denemede soru sayısı değişmez (D1); sığmayan soru taşınır ya da sayfa eklenir. | argon | betik |
| DZ11-a | Çözüm sayfasında üstte Ferrum One logosu, pembe noktalar ve sınıf etiketi (ör. "10. SINIF KİMYA"); kırmızı "Konu - Çözüm" başlığı, altında ÖÇ kodu, test ve soru numaraları bulunur. | argon | betik |
| DZ11-c | Çözüm mavi el yazısıyla (Bradley Hand, 12,5 pt) yazılır; doğru seçenek mavi kalemle yuvarlak içine alınır ve son satır "Cevap: D" biçimindedir. | argon | betik |
| DZ12-a | Yazılıda üstte ad, sınıf, numara ve puan satırı; soru altında çizgili, kareli ya da boş cevap alanı bulunur. | argon | betik |
| DZ12-b | Cevaplar, puanlama anahtarı ve dağılım tablosu öğrenci sayfasına girmez; ayrı öğretmen sayfası dosyasına (…_Ogretmen.pdf) basılır. | argon | betik |
| DZ12-c | Denemede kapak ve optik form istenirse ayrı sayfa olarak basılır. | argon | betik |
| JSON-1 | Seçenek düzeni c alanına göre seçilir: kısa sayıda 5 (tek satır), öncüllü/orta uzunlukta 3 (3+2), uzun seçenekte 1 (alt alta), grafikli seçenekte 2 (eşit boy). | argon | okuma |
| JSON-2 | Öncüller onculler alanında ayrı verilir; gövdeyle öncül arasındaki kalın cümle gv'nin sonuna yazılır. | grafit | betik |
| JSON-3 | Soru kökündeki olumsuz kelimenin altı çizilir (<u>yanlıştır</u>). | grafit | betik |
| JSON-5 | Çözümlü çıktıda her soruya 2–3 kısa adımlık coz_adim yazılır. | grafit | okuma |
| JSON-6 | Çözüm adımları öğrenci diliyle yazılır (öncüllüde "I. doğru: …", eşleştirmede "1 → b: …"). | grafit | okuma |
| JSON-7 | Çeldirici analizi ve öğretmen notu öğrenciye giden çözüm adımlarına (coz_adim) yazılmaz. | titrasyon | okuma |
| JSON-8 | Öğretmen sayfasının içeriği öğrenci sayfasına girmez. | argon | betik |
| JSON-10 | Yazılıda öğretmen sayfası liste biçiminde (puanlama anahtarı, öğretmen sürümü) yazılır. | argon | betik |
| JSON-11 | Test JSON'u test_denetle.py ile denetlenir; yazılıda puan toplamı da kontrol edilir. | argon | betik |
| AKIS-1 | Testte 1. sayfa çoğunlukla 5 soru (3+2), 2. sayfa 2 soru + sağ sütun bağlamıdır. | argon | okuma |
| AKIS-2 | Basımdan önce test_denetle.py çalıştırılır (denemede --mod konu/deneme/gis). | femily | betik |
| DZ8-d | Bağlam setinde soru sayısı ayrılan yere göre artırılır ya da azaltılır (sağ sütunda 2, tam sayfada 4–6 sınırında). | femily | okuma |
| DZ11-e | DZ3'ün büyük harf yasağının tek istisnası çözüm sayfasındaki sınıf etiketidir (ör. "10. SINIF KİMYA"); başka hiçbir başlık tamamen büyük harfle yazılmaz. | argon | okuma |
| DZ11-f | Çözüm sayfasında kırmızı "Konu - Çözüm" başlığı ve altında ÖÇ kodu, test ve soru numaraları bulunur; çözümün son satırı "Cevap: X" biçimindedir. | argon | betik |
| DZ7-c | Denemede JSON'a "anahtar": true yazılsa da öğrenci sayfasına anahtar basılmaz; TYT/AYT kitabında "anahtar": false yazılır ve anahtar kitap sonuna konur. | femily | betik |
| JSON-12 | Test JSON'unda tur alanı TTür1–5 ya da DTür1–4 değerlerinden biridir; tema testinde "tur_adi": "Tema Testi" yazılır (yazılmazsa "Bölüm Testi" çıkar). | femily | betik |
| JSON-13 | Bağlam setli sayfada yer alanı yalnız "sag" ya da "tam" olur; "tam" yerleşimde sol+sag sütunları set sorularından oluşur. | femily | betik |
| JSON-17 | Alt simge <sub> ile, soru notu <span class="n">(…)</span> ile yazılır; düz metinle alt simge taklit edilmez. | argon | okuma |
| JSON-19 | Öğretmen sayfası ("ogretmen": true) soru sayısı, süre, zorluk, cevap anahtarı ve dağılım tablosunu; sette ya da soruda banka varsa bağlam satırını; denemede karneyi içerir. | femily | betik |
| JSON-21 | Yazılıda sayfaya sığmayan soru alt maddelerinden bölünür ({"soru": n, "alt": [...]}); alt maddeler 1.1, 1.2 diye numaralanır. | femily | betik |

### Etkinlik_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| EK-Y1 | Etkinliğe çoktan seçmeli soru konmaz (tek istisna ETip9b şifre oyununun seçenekli kod kâğıdı); test sorusu gerekiyorsa Soru Motoru kullanılır. | neon | okuma |
| EK-A1 | Her etkinlik künye (No, Adı, Amacı, Süresi, çalışma biçimi ikonu), ÖÇ ve FBAB/KB kodu, yönerge, uyaran, görev ve yanıt alanı ile öğretmen sürümü parçalarının hepsini içerir. | neon | okuma |
| EK-A4 | Yönergeler numaralıdır ve eylem fiiliyle başlar. | argon | okuma |
| EK-A9 | Parçalar önerilen sırada dizilir; ESınıf4'te kendi bölüm sırası, öteki sınıflarda onaylı demonun sırası uygulanır. | neon | okuma |
| ESınıf1-2 | ESınıf1 etkinliği 5–10 dakikalıktır ve konunun başında yer alır. | neon | okuma |
| ESınıf1-9 | ESınıf1 etiketi 'ESınıf1 · ETip · KİM kodu · KB kodu · Bireysel/Grup' biçiminde yazılır. | kobalt | okuma |
| ESınıf2-7 | ESınıf2 etkinliği 20–40 dakikalıktır ve konu içinde bilginin verileceği yerden hemen önce yer alır. | neon | okuma |
| ESınıf3-2 | ESınıf3 etkinliği 10–15 dakikalıktır ve konunun hemen ardından gelir; mini biçimi tek görev ve 5 dakikadır. | neon | okuma |
| ESınıf4-2 | ESınıf4 bölümleri sabit sırada bulunur: künye → güvenlik → malzeme → hazırlık → işlem basamakları → veri tablosu → sonuç soruları → atık yönetimi. | neon | okuma |
| ESınıf4-2e | ESınıf4 işlem basamakları numaralıdır ve her basamakta tek eylem bulunur. | neon | okuma |
| ESınıf5a-6 | Sağlık ya da güvenlik bağlamlı ESınıf5a etkinliğinde 'Bu etkinlik tavsiye değildir' notu bulunur. | neon | okuma |
| ESınıf5b-2 | ESınıf5b 1–3 hafta sürer; sınıf içi başlangıç ve sunum oturumları belirtilir. | neon | okuma |
| ESınıf6-3 | ESınıf6 30–40 dakikalıktır. | neon | okuma |
| ETip-O1 | Her etkinlik tipinde yönerge eylem fiiliyle başlar. | argon | okuma |
| ETip1-O2 | Boşluk doldurmada cümle başına en çok 1 boşluk ve toplam 5–8 madde bulunur. | neon | okuma |
| ETip3a | Numara–harf ızgarasında bir numara birden çok kez kullanılabiliyorsa bu yönergede yazılır. | neon | okuma |
| ESınıf2-12 | ESınıf2 etiketi 'ESınıf2 · ETip · KİM kodu (bileşen harfleri) · FBAB kodu · Bireysel/Grup' biçiminde yazılır. | kobalt | okuma |
| ESınıf3-12 | ESınıf3 etiketi 'ESınıf3 · ETip + ETip … · KİM kodu · FBAB kodu · Bireysel' biçiminde, kullanılan bütün tipleri sayarak yazılır. | kobalt | okuma |
| ESınıf4-8 | ESınıf4 etiketi 'ESınıf4 · ETip · KİM kodu (bileşen harfleri) · FBAB7 Deney · Grup/Deney' biçiminde yazılır. | kobalt | okuma |
| ESınıf5a-10 | ESınıf5a etiketi 'ESınıf5a · ETip + ETip · KİM kodu (bileşen harfleri) · FBAB12 Kanıt Kullanma · Grup' biçiminde yazılır. | kobalt | okuma |
| ESınıf5b-9 | ESınıf5b etiketi 'ESınıf5b · ETip10c · KİM kodu (bileşen harfleri) · FBAB/KB kodu · Grup' biçiminde yazılır. | kobalt | okuma |
| ESınıf6-7 | ESınıf6 etiketi 'ESınıf6 · ETip + ETip … · KİM kod aralığı · FBAB kodu · Bireysel' biçiminde yazılır. | kobalt | okuma |

### Gorsel_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| TB4-a | Tabloda ondalık ayırıcı virgüldür. | krom | okuma |
| TB6-a | Soruda birden çok tablo ya da grafik varsa "Tablo 1", "Grafik 1" diye adlandırılır. | grafit | okuma |
| TB6-b | Soruda tek tablo ya da grafik varsa ad konmaz; yalnız yazılıda MEB biçimi "Tablo: …" sürer. | grafit | okuma |

### Konu_Motoru_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KONU-1 | Parça biçiminde yalnız istenen parça verilir: 3–6 kısa madde, yeni terim kalın, kaynağın sırası korunur. | karbon | okuma |
| KONU-2 | Kalıp biçiminde sıradaki başlık onaylanan parçanın kalıbıyla yazılır; yalnız ad, değer ve bilgi değişir, bilgi sırası ve cümle kuruluşu aynı kalır. | karbon | okuma |
| KONU-5 | Teslimde önsöz, rapor, kaynak notu, "hangisini yapayım" türü soru ya da istenmemiş dosya bulunmaz (tek istisna öğretmen sürümündeki KE etiketi). | femily | betik |
| KONU-6 | "Not olarak ver" isteğinde başlıksız 1–4 satırlık not verilir ve verilen cümle aynen korunur. | karbon | okuma |
| KONU-10 | Blok başlığı kısa konu adıdır, ÖÇ kodu içermez ve en çok iki düzeydir (konu adı, alt konu adı). | karbon | betik |
| KONU-11 | Blok önceki konudan ya da günlük hayattan 1–2 cümlelik geçişle başlar. | karbon | okuma |
| KONU-13 | Blokta 3–6 madde bulunur; ⌬ ana bilgi, ✓ alt bilgi için kullanılır. | karbon | betik |
| KONU-16 | NOT yalnız gerekirse girer, başlıksızdır ve 1–4 satırdır. | karbon | okuma |
| KONU-19 | HATIRLA, görsel ve not bloğa yalnız işe yarıyorsa girer; blok zorunlu form değildir. | karbon | okuma |
| KM4 | Bilgi buldurulmaz, doğrudan söylenir; "kabul edilir, varsayılır, yaklaşık" gibi çekince ve "sizce, acaba" gibi buldurma sözü yazılmaz, çekince yerine kısa koşul yazılır. | karbon | betik |
| KM5 | Her madde tek cümledir ve yazıldıktan sonra bir kez daha kısaltılır. | karbon | betik |
| KM7 | Öğrenci dili kullanılır (mol kütlesi, hız, 273, en kararlı hâl, endotermik/ekzotermik); MEB terimi silinmez, yanına "yani …" açıklaması yazılır. | argon | betik |
| UYG-4 | Değişim tablosu "İncelenen özellik · I. işlem · II. işlem", D/Y tablosu "İfade · D · Y" düzenindedir. | grafit | okuma |
| UYG-7 | Soru kökü kalın ve ÖSYM dilindedir; "Bir öğrenci …" diye başlanmaz. | grafit | betik |
| UYG-11 | Yer darsa öncüllü sorunun seçenekleri yazılmaz ve cevap "I ve III" biçiminde verilir. | grafit | okuma |
| UYG-13 | UYGULA ve BAĞLAM KUR ayrı ayrı numaralanır ve numara bölüm boyunca sürer; önceki numara bilinmiyorsa 1'den başlanır. | karbon | okuma |
| UYG-14 | Serbest açık uçlu ("açıklayınız") soru yazılmaz; yerine tablo, eşleştirme ve D/Y yazılır. | grafit | betik |
| UYG-15 | Öğrenci sayfasında çözüm yoktur, yalnız cevap vardır: seçeneklide yalnız harf, D/Y ve eşleştirmede tek satır. | grafit | betik |
| BK-1 | BAĞLAM KUR "1–2. soruları aşağıdaki bilgilere göre cevaplayınız." kalıbıyla başlar. | grafit | okuma |
| NOT-1 | Not başlıksızdır ve türü köşeli ayraçta yazılır: [Yeşil not] bağıntı, [Ataşlı mavi not] ✓ ile başlayan cümleler, [Kırmızı italik] istisna. | karbon | okuma |
| TESLIM-1 | Konu metni sohbette düz metin olarak, maddeler ve soru satırları arasında boş satır olmadan InDesign'a yapışacak biçimde verilir. | argon | okuma |
| TESLIM-2 | Formül, iyon, elektron dizilimi ve üsler Unicode alt/üst simgeyle, oklar → ve ⇄ ile, hâller (k)(s)(g)(suda) ile yazılır; LaTeX, bağlantı ve kod kullanılmaz. | argon | betik |
| TESLIM-3 | Ondalık ayırıcı virgüldür. | argon | betik |
| TESLIM-4 | Kalın yalnız yeni terim ve soru kökü için kullanılır. | argon | okuma |
| TESLIM-5 | Word ve PDF dosyası yalnız istenince üretilir; istenmedikçe yalnız metin verilir. | femily | okuma |
| ORNEK-1 | Yeni metin yazmadan önce §8'deki aynı türden kabul edilmiş metne boy ve dil ölçüsü olarak bakılır. | karbon | okuma |
| KARAR-3 | Kullanıcı kararı: açık uçlu soru yoktur; beş seçenekli, tablo ve eşleştirme vardır. | izotop | betik |
| KARAR-4 | Kullanıcı kararı: kavram içinde ara başlık kullanılmaz, düz madde yazılır. | izotop | okuma |

### Konu_Motoru_Taslak_Onay.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KMT-1 | Konu Motoru varsayılan olarak yalnız istenen parçayı yazar. | karbon | okuma |
| KMT-4 | Konu çıktısında önsöz, rapor, kaynak notu, 'hangisini yapayım' sorusu ya da istenmemiş dosya bulunmaz. | karbon | betik |
| KMT-5 | Blok başlığı kısa konu adıdır, ÖÇ kodu içermez ve en çok iki düzeydir. | karbon | okuma |
| KMT-6 | HATIRLA gerektiğinde en çok 3 madde olur. | karbon | betik |
| KMT-7 | Blokta 3–6 madde bulunur; ⌬ ana bilgi, ✓ alt bilgi için kullanılır. | karbon | betik |
| KMT-11 | Konu metnindeki sorularda yalnız cevap harfi verilir, çözüm yazılmaz. | grafit | okuma |
| KMT-12 | Konu metni sohbette düz metin olarak teslim edilir, PDF istenmedikçe üretilmez. | karbon | okuma |
| KM4 | Bilgi buldurulmaz, doğrudan söylenir; 'kabul edilir, varsayılır, yaklaşık' yazılmaz. | karbon | betik |
| KM5 | Bir madde bir cümledir ve yazıldıktan sonra bir kez daha kısaltılır. | karbon | betik |
| KM7 | Öğrenci dili kullanılır (mol kütlesi, hız, 273, en kararlı hâl, endotermik); MEB terimi silinmez, yanına 'yani …' yazılır. | karbon | betik |
| KMT-14 | 'Kalıp' biçiminde sıradaki başlık onaylanan parçanın kalıbıyla yazılır; yalnız ad ve değer değişir. | karbon | okuma |
| KMT-15 | Her blok önceki konudan ya da günlük hayattan gelen 1–2 cümlelik geçişle başlar. | karbon | okuma |
| KMT-16 | Bir etki anlatan blok 'ne artar, ne azalır, ne değişmez' maddeleriyle biter. | karbon | okuma |

### Mufredat_ve_MEB_Mantigi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| ÖM4 | Kökler MEB kalıplarıyla kurulur: ulaşılabilir/ulaşılamaz, çıkarımlardan hangisi yapılabilir, sorması beklenir, hangi gözlem kanıttır, en iyi açıklar, hangi iki durumu karşılaştırmalıdır. | grafit | okuma |
| BK3b | Olumsuz kökte tek ve belirgin (vurgulanmış) bir olumsuzluk bulunur. | argon | okuma |
| MUF-ER4 | Bağlamın sınıf düzeyine uygunluğu ve tarafsızlığı değerlendirilip gerekli düzeltme not edilir. | grafit | okuma |

### OSYM_Yazim_ve_Dizgi_Kurallari.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| ÖY-K1 | Soru kökü kalın ve düz (italik değil) yazılır, soru işareti de kalındır; giriş metni normaldir. Öncüllü soruda kökün iki parçası da kalındır: öncül öncesi giriş (ks2: 'Buna göre', '… ile ilgili') ve öncül sonrası kapanış (ks). | grafit | okuma |
| ÖY-K2 | Öncüllü soruda sıra on → ks2 → onc → ks: gövde (bağlam, veri, olay cümleleri) on alanında ve normal; öncül öncesi giriş ks2'de ve kalın; öncül numarası ve metni normal; kapanış ks'de, kalın ve küçük harfle başlar. Giriş on alanının sonuna yazılmaz. | grafit | betik |
| ÖY-K3 | Kökün son parçası her zaman soru işaretiyle biter; öncül öncesi giriş noktalamasızdır ('Buna göre', '… ilgili'; ÖSYM 2026). | grafit | betik |
| ÖY-K4 | 'Buna göre' virgülsüz yazılır; 'Buna göre,' ve 'Buna göre;' yazılmaz (ÖSYM 2026). | grafit | betik |
| ÖY-K5 | Çözüm verisi (atom numarası, mol kütlesi, varsayım) kökten sonra parantez içinde, normal ağırlıkta verilir; kökle aynı satırda ya da altında. | grafit | okuma |
| ÖY-K6 | Öncüllü kapanış öncül türünü adlandırır (yargılarından / ifadelerinden / niceliklerinden / yorumlarından / sıralamalarından / eylemlerinden / değişkenlerinden hangileri …?); tekli soruda 'hangisi', öncüllüde 'hangileri'. | grafit | okuma |
| ÖY-G1 | Öncül numarası Roma rakamı + nokta ('I.') normal ağırlıkta, kökten içeride; numara sola hizalı (I., II., III. aynı sütundan başlar), metinler ortak hizada; taşan satır metnin hizasından devam eder (asılı girinti). | grafit | okuma |
| ÖY-G2 | Öncül sayısı 3'tür (ÖSYM 2026). | grafit | betik |
| ÖY-G3 | Tam cümle öncül büyük harfle başlar, noktayla biter; kökün içine gömülen isim öbeği öncül küçük harfle başlar, virgülle biter, sonuncusu noktalamasızdır; özel ad ve formül büyük harfini korur; formül/eşitsizlik öncülü noktalamasızdır. | grafit | okuma |
| ÖY-G4 | Öncül öncesi girişin sonunda noktalama yoktur ('Bu çözeltilerle ilgili', 'Buna göre'); virgül ya da noktalı virgül konmaz (ÖSYM 2026). | grafit | betik |
| ÖY-G5 | Giriş içi bilgi maddeleri '•' ile girintili ve normal yazılır; maddeye ad veren etiket (varsa) kalındır ('1. tüp:', 'Kerem:'). | grafit | okuma |
| ÖY-G6 | Ortak parça (bağlam seti) yönergesi kalın, kalın (~2 pt) siyah düz çerçeveli, keskin köşeli kutuda sütun başında durur; numara 'NN - NN.' biçimindedir; parça kutunun altında normal yazılır. | grafit | okuma |
| ÖY-G7 | Alıntılanan soru/görüş tipografik çift tırnakla (“ ”) ve normal yazılır; şapkalı yazım korunur (hâl, kâğıt). | grafit | okuma |
| ÖY-S3 | Öncül seçenekleri 'Yalnız I', 'I ve II', 'I, II ve III' biçiminde yazılır ve teklerden ikililere, ikililerden üçlüye doğru sıralanır. | grafit | betik |
| ÖY-S4 | Cümle seçenek büyük harfle başlar, noktayla biter; isim öbeği seçenek noktasızdır; '…ğına / …diğine' ile biten yan cümle seçenek büyük harfle başlar, noktasızdır. | grafit | okuma |
| ÖY-S6 | Sıralama ve ilişki seçeneklerinde işaretlerin iki yanı boşluklu yazılır ('I > II > III', 'K - L - M', 'v₁ = v₂'); öncül bağlacı 'I ve II', 'I, II ve III'. | grafit | okuma |
| ÖY-V1 | Kökte olumsuzluğu taşıyan sözcük kalın ve altı çizili yazılır (olumsuz ekli yüklem, 'yanlıştır' ve 'hatalıdır' yüklemleri, yüklem dışı olumsuz sözcük, ör. 'olmadığı'); yalnız o sözcük çizilir, soru işareti çizilmez. ['hatalıdır': kullanıcı kararı 14.12.2026] | grafit | betik |
| ÖY-V2 | Olumlu yüklemli hata bulma ve ayırt etme kalıpları çizilmez ('yanlış kullanılmıştır', 'yazım yanlışı / yanlışlık yapılmıştır', 'farklı', 'bozmaktadır'); 'yanlış' sıfatı olumsuzluk sayılmaz. 'hatalıdır' bu istisnaya girmez, ÖY-V1'e göre çizilir (kullanıcı kararı 14.12.2026). | grafit | okuma |
| ÖY-V3 | 'kesinlikle' çizilmez; yalnız kökün kalınlığı kalır (ÖSYM 2026). | grafit | betik |
| ÖY-V4 | Olumsuz olmayan vurgu ('asıl', 'daha zor', 'en yakındır') çizilmez; yalnız olumsuzluk çizilir (ÖSYM 2026). | grafit | okuma |
| ÖY-V5 | Tanımlanan terim girişte italik, kalın kökte kalın italik; eser adı ve alel simgesi italik yazılır (isteğe bağlı). | grafit | okuma |
| ÖY-B1 | Formül indisleri alt simge (Al₂O₃); atom numarası sembolün sol altında (₁₁Na); yük sağ üstte, rakam önce işaret sonra (Mg²⁺); kalın kökte formül de kalın ve alt simgelidir. | grafit | okuma |
| ÖY-B2 | Sayı-boşluk-birim (10 g, 25 °C), ondalık virgül; birime/sayıya ek tipografik kesmeyle (’) gelir ('25 °C’de'); tablo başlığında ve eksende birim parantezde: 'Sıcaklık (°C)'. | grafit | okuma |
| ÖY-B3 | Tepkime denklemi ayrı satırda, girintili; katsayı ve hâl simgesi formüle bitişik ('4Al', '(suda)'); '+' ve '→' iki yanı boşluklu. | grafit | okuma |

### Ogrenme_Gunlugu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| OG-24 | 'Aktivasyon enerjisi' ve 'nötralleşme' gibi terimler programdaki güncel biçimiyle yazılır. | argon | okuma |

### Soru_Bankasi_Analizi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| Tip3l | Tip3l (sözel sütunlu) soru altı çizili başlıklı 2–3 sütunla ve Tip4b kurallarıyla yazılır. | grafit | okuma |

### Soru_Sinifi_ve_Turu_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| Sınıf1-12c | Olumsuz kökteki olumsuz kelime altı çizili ve kalın yazılır. | argon | betik |
| Sınıf1-12d | Çift olumsuz kök yasaktır. | argon | okuma |
| Sınıf3-Giriş | Set girişi yalnız 'a–b. soruları aşağıdaki bilgilere göre cevaplayınız.' cümlesidir (iki soruda 'a ve b. soruları …'). | argon | okuma |
| Sınıf3-Giriş2 | Set üstüne 'Bağlam Kur' yazılmaz (DZ9). | argon | okuma |
| Sınıf4-Başlık | Sınıf4 set başlığı '1–N. soruları aşağıdaki bilgilere göre cevaplayınız.' biçimindedir. | argon | okuma |
| Sınıf5-Anatomi1 | Sınıf5 bağlamı 8–25 satırdır ve tablo/görseller 'Tablo: …', 'Görsel: …' biçiminde başlıklıdır. | argon | okuma |
| Sınıf5-Anatomi2 | Sınıf5 bağlamı 'Buna göre 1.1, 1.2 ve 1.3'te yer alan soruları cevaplayınız.' cümlesiyle alt maddelere bağlanır. | argon | okuma |
| Sınıf5-K6b | Sayılar bilimsel gösterimle yazılır (1,806×10²⁴; 18,06×10²³ değil). | argon | okuma |
| Sınıf5-P5 | Her alt maddede SIFIR PUAN satırı standart cümleyle yazılır. | argon | okuma |
| T01-Kök | T01 kökü kabul edilen kalıplardan biridir (hangileri doğrudur / kesinlikle ulaşılabilir / ortaktır / yanlıştır); 'hangileri yanlıştır' olumsuz kotadan sayılır. | argon | okuma |
| T01-Öncül-2 | Öncüller benzer uzunluktadır (yaklaşık ±%30). | grafit | okuma |
| T01-Seçenek-2 | T01 seçenekleri her zaman tekler → ikililer → üçlü sırasıyla dizilir. | argon | okuma |
| T01-Varyant | Diyalog öncüllü varyantta seçeneklerde karakter adları, eşleştirme öncüllü varyantta 'eşleştirmelerinden hangileri doğrudur?' kökü kullanılır. | grafit | okuma |
| T03-Tablo-3 | Soruda tek tablo varsa ad konmaz, birden çoksa 'Tablo 1', 'Tablo 2' yazılır; Sınıf5'te 'Tablo: …' biçimi sürer. | argon | okuma |
| Sınıf5-P2b | Analitik kısmi puanda her ögenin yanında kendi puanı '(1 puan)' biçiminde yazılır. | grafit | okuma |
| T02-Kök | T02 kökü kabul edilen kalıplardan biridir ('Görseldeki/Şekildeki … ile ilgili', 'Modelde gösterilen …', 'Düzenekte … gözlenir/beklenir?', '1, 2 ve 3 numaralı … hangisinde doğru verilmiştir?'). | grafit | okuma |
| T03-Kök | T03 kökü kabul edilen kalıplardan biridir ('Tablodaki verilere göre …', 'Grafiğe göre …', 'Buna göre … kaçtır?/hangisi doğrudur?', '… nasıl değişir?'). | grafit | okuma |

### Soru_Tipleri_Yazim_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| STY-0.1-1 | Giriş/bağlamda çözüm için gerekli olmayan ayrıntı bulunmaz ve bilgi köke değil girişe yazılır. | grafit | okuma |
| STY-0.1-3 | Kök kalın yazılır ve tek bir soru içerir. | argon | okuma |
| STY-0.1-4 | Seçenekler A–E beş tanedir, benzer uzunluk ve dil yapısındadır. | grafit | betik |
| STY-0.4-2 | Seçenekler iki satıra (A B C / D E) dağılır; uzun seçenekler alt alta yazılır. | argon | okuma |
| STY-0.4-3 | Sayısal seçenekler küçükten büyüğe sıralanır. | grafit | okuma |
| STY-0.4-4 | Olumsuz kelime (yanlış, değildir, ulaşılamaz) altı çizili ve kalın yazılır. | argon | betik |
| STY-0.4-5 | Kimyasal gösterimde hâl belirteçleri (g)(s)(k)(suda), tersinir ok ⇄, ondalık virgül ve '6,02 × 10²³' bilimsel gösterimi kullanılır. | argon | okuma |
| STY-0.4-6 | Gerekli sabitler ve atom kütleleri soru içinde, kökle aynı satırda parantezle verilir. | grafit | okuma |
| K2-2 | 'Sizce …' gibi öznel kök yazılmaz. | argon | okuma |
| K2-4 | Beş seçenek aynı dilbilgisel yapıdadır (hepsi tam cümle ya da hepsi isim öbeği). | argon | okuma |
| K3-1 | Kök olumsuzken seçeneklerde olumsuz ifade ('… değildir') kullanılmaz. | argon | okuma |
| K4-4 | Hesap sorusunda birim kökte yazılır, seçeneklerde tekrarlanmaz. | argon | okuma |
| K5-1 | Çok sütunlu seçenekte 2 ya da 3 sütun kullanılır; dört ve daha fazla sütun yasaktır. | grafit | okuma |
| K5-4 | Değişim sütunlarında değer seti Artar / Azalır / Değişmez olarak sabit tutulur; sütun başlıkları altı çizili ya da kalındır. | argon | okuma |
| K7-2 | Sıralama seçeneklerinde simgeler her seçenekte aynıdır ve en az bir seçenek eşitlik içerir. | grafit | okuma |
| K8-3 | Boşluk harfleri tablodaki element/madde simgeleriyle karışmaz; gerekirse ①②③ kullanılır. | argon | okuma |
| K11-3 | Değişken sorularında seçenekler kısa isim öbeği, tasarım sorularında aynı kalıpla ('X'i sabit tutarak Y'yi değiştirmek') yazılır. | argon | okuma |
| K13-1 | Diyalog sorusunda 3 karakter, kısa yaygın adlar ve havuzda cinsiyet dengesi kullanılır. | argon | okuma |
| K13-2 | Diyalogdaki görüşler benzer uzunlukta ve aynı konuya dairdir. | grafit | okuma |
| U1 | Sözel uyaran 1–4 cümledir ve gereksiz hikâye içermez; kökte konu anlatmaya devam edilmez. | grafit | okuma |
| STY-Son-3 | Soru 'bitti' sayılmadan önce tipin anatomisine ve kök kalıbına uyduğu doğrulanır. | grafit | okuma |
| K2-Kök | K2 kökü kabul edilen kalıplardan biridir (hangisi doğrudur / kesinlikle doğrudur / en uygun açıklama / hangisi beklenir-gözlenir). | grafit | okuma |
| K3-Kök | K3 kökü kabul edilen olumsuz kalıplardan biridir (yanlıştır / değildir / ulaşılamaz / söylenemez / beklenmez). | grafit | okuma |
| K4-Kök | K4 kökü 'kaç gram/mol/litre/tanedir', 'kaçtır', 'yüzde kaçıdır' ya da 'oranı kaçtır' kalıbıyla kurulur. | grafit | okuma |
| K8-4 | Boşluk doldurma seçenekleri K5 çok sütunlu biçimindedir ve boşluk harfleri sütun başlığı olur. | argon | okuma |
| K9-3 | D/Y dizi biçiminde dizi değerleri tire ile ayrılır. | argon | okuma |
| K9-5 | D/Y düzeltme biçiminde seçenekler K1 biçiminde satır numarası birleşimleridir. | grafit | okuma |
| K10-4 | Hata bulma seçenekleri numaralardır ve sırayla (1–5) dizilir. | argon | okuma |

### Test_Motoru_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KP-2 | KP-TYT kitabında sorular TYT diliyle yazılır; KP-AYT kitabında ön koşul konuları için kitap sonunda TTür4 biçiminde "Ön koşul tarama" bulunur. | grafit | okuma |

### Test_Motoru_Taslak_Onay.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| TK2 | Her testin künyesinde test adı (tür + numara), ÖÇ ya da kapsam, soru sayısı, önerilen süre ve zorluk göstergesi bulunur. | titrasyon | okuma |

### Tip_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| Tip1-Bağlam-1 | Tip1 bağlamı 1–2 cümle ve en fazla 3 satırdır. | grafit | okuma |
| Tip1-Kök-1 | Tip1 kökü yargı biçimi ya da neden-sonuç biçimi kalıplarından birine uyar; neden-sonuç biçiminde öncüller isim öbeğidir. | argon | okuma |
| Tip1-Kök-2 | Tip1'de giriş satırı ('Buna göre … ile ilgili', noktalamasız) ve son satır kalın yazılır. [ÖSYM 2026'ya göre güncellendi (13.12.2026)] | argon | okuma |
| Tip2-1 | Tip2 alt biçimi (a çizgi, b sütun, c kod, d dikey) belli olur ve kök o biçimin kalıbına uyar; belirtilmezse dört biçim havuzda dönüşümlü kullanılır. | grafit | okuma |
| Tip2-Uyaran-2 | Sol öğeler rakam ya da Roma rakamıyla, sağ öğeler harfle numaralanır (Tip2b'de sol X, Y, Z olabilir). | argon | okuma |
| Tip2-Seçenek-5 | Tip2c'de rakam sırası her seçenekte sabittir. | argon | okuma |
| Tip3-AltTip | Tip3 alt tipi (a–l) belli olur ve kök o alt tipin kalıbına uyar. | grafit | okuma |
| Tip3-Seçenek-1 | Tip3'te beş seçenek tam cümle ve aynı dilbilgisel yapıdadır (3c isim öbeği, 3f sayı, 3g birleşim, 3h kavram, 3i bağıntı, 3l sütun istisnaları dışında). | argon | okuma |
| Tip3-Seçenek-3 | Tip3 seçenek kalıbı '<Özne / teori / şema> + (göre) + yargı' biçimindedir. | argon | okuma |
| Tip3f-3 | Tip3f'de sabitler ve atom kütleleri kökte parantez içinde verilir. | grafit | okuma |
| Tip3f-4 | Tip3f seçenekleri beş sayıdır, küçükten büyüğe sıralanır, birim kökte yazılır ve sonuç temiz bir sayıdır. | grafit | okuma |
| Tip3l-1 | Tip3l altı çizili başlıklı 2–3 sütunlu görselsiz seçenek biçimidir ve Tip4b kurallarına uyar. | grafit | okuma |
| Tip4-Görsel-2 | Tip4'te metin görseli tekrar etmez; giriş cümlesi yalnız görselin ne olduğunu söyler. | argon | okuma |
| Tip4-Kök-1 | Tip4 kökü görsele açıkça atıf yapar ('Görseldeki …', '… modellerine göre'). | argon | okuma |
| Tip4-Kök-2 | Gerekli atom numaraları kökün sonunda parantez içinde verilir. | grafit | okuma |
| Tip5d-1 | Tip5d'de sayısal seçenekler sıralıdır; bağıntı seçeneklerinde eşitlik, büyüklük ve oran biçimleri karışık kullanılır. | grafit | okuma |
| Tip5-Tablo-5 | Tablo satır ve sütun adları kök ve seçeneklerde aynen kullanılır. | argon | okuma |
| Tip5-Kök | Tip5 kökü tabloya ya da grafiğe atıf yapar ve hesap gerekiyorsa sabitler kökte parantez içinde verilir. | argon | okuma |
| Tip6-Metin-1 | Deney metni sabit sırayla yazılır: kişi ve amaç → düzenek ve malzeme → işlem → gözlem/veri → (isteğe bağlı) denklem veya madde bilgisi. | grafit | okuma |
| Tip6-Metin-2 | Deney metninde düzenekler kalın etiketle ya da madde işaretiyle verilir ve koşullar açık yazılır. | argon | okuma |
| Tip6-Bağlam-2 | Deney metninde tanımı bilinmeyen terim kullanılırsa metinde açıklanır. | argon | okuma |
| Tip5-Tablo-2 | Tip5 sorusunda tek tablo varsa ad konmaz, birden çoksa 'Tablo 1', 'Tablo 2' yazılır ve birimler sütun başlığında parantez içinde verilir. | argon | okuma |
| Tip6-Metin-5 | Tek soruluk Tip6'da deney metni o sorunun ihtiyacına göre kısaltılır; kullanılmayan deney ayrıntısı bırakılmaz. | grafit | okuma |

### izotop/2026-12-13_Femily_talimati.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| FT6-1 | Öğretim sırası HATIRLA → ÖĞREN → UYGULA → BAĞLAM KUR'dur. | karbon | okuma |
| FT6-3 | Konu doğrudan, anlaşılır ve sistematik öğretilir. | karbon | okuma |
| FT6-7 | Görselde anlatılan bilgi metinde gereksiz tekrarlanmaz. | karbon | okuma |
| FT6-8 | Konu geçişleri doğal ve bağlantılıdır. | karbon | okuma |
| FT6-10 | Uzun paragraf ve gereksiz tablo kullanılmaz. | karbon | okuma |
| FT6-12 | Kabul edilmiş nihai sayfalar yazarlık referansıdır. | karbon | okuma |
| FT7-1 | Sorular kısa, nesnel, özgün ve ÖSYM diline yakındır. | grafit | okuma |
| FT7-3 | Öncüllü soru sırası: veri/giriş → görsel/tablo → 'Buna göre' (kalın, virgülsüz; veride ks2) → I–III → kök → seçenekler. [ÖSYM 2026'ya göre güncellendi (13.12.2026)] | grafit | okuma |
| FT7-4 | Öncüller kökten önce gelir. | grafit | okuma |
| FT7-6 | Öncüller gereksiz uzun olmaz. | argon | okuma |
| FT8-9 | Gereksiz hikâye, kişi adı ve süsleyici ayrıntı kullanılmaz. | grafit | okuma |
| FT1-9 | Argon anlamı ya da cevabı değiştirecek müdahaleyi uzmana gönderir. | argon | okuma |

### projeler/FerrumOne.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| F1-5 | İçerik yönergesi kimya bilmeyen bir kişinin de uygulayabileceği açıklıkta yazılır. | femily | okuma |

### projeler/FerrumOne_Sohbetlerden.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| F1S-4 | Kullanıcı 'sormadan hepsini bitir' dediğinde ara onay istenmez; çıktı kısa ve tek kopyalık metin olarak verilir. | femily | okuma |

### projeler/Ferrum_09-03_Ders_Akisi_v1.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DA-3 | Yazmadan önce önceki sayfa okunur; öğrencinin bildiği bilgi yeniden ders hâline getirilmez, gerekiyorsa köprü tek cümleyle kurulur. | karbon | okuma |
| DA-5 | Konu metni derste okunacak kadar kısadır: ad biçiminde başlık, ana madde ve gerekiyorsa içeri alınmış tik. | karbon | betik |
| DA-6 | Anlatımda önce tanım, sonra tanecik düzeyinde neden, sonra gözlenen sonuç verilir. | karbon | okuma |
| DA-9 | Öğretmenin sözlü açıklayabileceği ayrıntı öğrenci sayfasına yığılmaz. | karbon | okuma |
| DA-16 | Öncüllü uygulama 'Modele göre' / 'Grafiğe göre' / 'Buna göre' (kalın, virgülsüz) → I, II, III → 'yargılarından hangileri doğrudur?' kalıbıyla yazılır. [ÖSYM 2026'ya göre güncellendi (13.12.2026)] | grafit | okuma |
| DA-17 | Doğrudan yargılı soruda tek kısa kök ve beş seçenek bulunur. | grafit | okuma |
| DA-19 | Sohbet tesliminde cevap sorunun hemen altında verilir; açıklama ve doğrulanmış MEB eşlemeleri öğretmen için ayrı tutulur. | femily | okuma |
| F93-4 | Görseldeki etiketler altta metinle yeniden sayılmaz. | karbon | okuma |
| F93-9 | Zorluk gereksiz işlem ve dolambaçlı Türkçeyle artırılmaz. | grafit | okuma |
| F93-14 | Veri ya da görselli öncüllü uygulama 'Modele göre' / 'Grafiğe göre' / 'Buna göre' (kalın, virgülsüz) ile başlar ve I, II, III öncüllerden sonra 'yargılarından hangileri doğrudur?' ile biter. [ÖSYM 2026'ya göre güncellendi (13.12.2026)] | grafit | okuma |
| F93-17 | Sohbet tesliminde cevap sorunun hemen altında verilir. | grafit | okuma |
| F93-18 | Açıklamalar ve doğrulanmış MEB eşlemeleri öğretmen için ayrı tutulur, yalnız istenince ilgili başlığın yanında gösterilir. | kobalt | okuma |
| F93-28 | UYGULA devam numarası son dizgiden alınır. | argon | okuma |

### projeler/Ferrum_Konu_Yazimi_Sohbetlerden.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| FKY-1 | 'Maddeleştir/kısalt/Ferrum diline çevir' isteğinde yalnız o parça 3–6 kısa madde, terim kalın ve kaynağın sırasıyla verilir; önsöz, kaynak notu ve dosya eklenmez. | karbon | betik |
| FKY-2 | Kardeş başlık istenince onaylanan ilk bloğun aynı kalıbı kullanılır; yalnız ad ve değerler değişir. | karbon | okuma |
| FKY-4 | 'Not olarak ver' isteğinde başlıksız, 1–4 satırlık not verilen cümle aynen korunarak yazılır. | karbon | okuma |
| FKY-9 | Konu küçük basamaklarla ilerler: her basamak öğretir, sorusunu sorar, sonra sonrakine geçer. | karbon | okuma |
| FKY-10 | Blok sırası kısa maddeler → görsel → UYGULA'dır. | karbon | okuma |
| FKY-12 | Her konu önceki konudan doğan ya da günlük hayattan gelen 1–2 cümleyle başlar. | karbon | okuma |
| FKY-13 | Bölüm başında konuyu söyleyen tek cümle ve alt başlık listesi bulunur. | karbon | okuma |
| FKY-14 | Başlık kısa konu adıdır ve altına ara başlık konmaz. | karbon | okuma |
| FKY-16 | Bir etkiyi anlatan blok 'ne artar, ne azalır, ne değişmez' maddeleriyle biter. | karbon | okuma |
| FKY-17 | Bilgi doğrudan verilir, buldurulmaz; küçük bilgiden ya da kısa veriden kurala gidilir. | karbon | betik |
| FKY-18 | Bir madde tek cümledir; iki bilgi iki ayrı madde olur. | karbon | betik |
| FKY-19 | Beğenilen metin bile teslimden önce bir kez daha kısaltılır. | karbon | okuma |
| FKY-20 | 'Kabul edilir, varsayılır, model, yaklaşık' gibi çekinceler yazılmaz; gerekirse 'sabit sıcaklıkta' gibi kısa koşul kullanılır. | karbon | betik |
| FKY-21 | Öğrencinin sözcükleri kullanılır: mol kütlesi, hız, eşit, 273, en kararlı hâl, ekzotermik/endotermik. | karbon | betik |
| FKY-22 | MEB terimi silinmez; gerekiyorsa yanına 'yani …' açıklaması yazılır. | karbon | okuma |
| FKY-23 | Bir tanım ikinci kez verilmez. | karbon | okuma |
| FKY-29 | Soru bilginin hemen ardından gelir; sayısını sayfadaki boşluk belirler. | grafit | okuma |
| FKY-31 | Öncüllü soru 'Buna göre' (kalın, virgülsüz) → öncüller → 'yargılarından hangileri doğrudur?' kalıbıyla yazılır. [ÖSYM 2026'ya göre güncellendi (13.12.2026)] | grafit | okuma |
| FKY-35 | Soru 'Bir öğrenci …' diye başlamaz. | grafit | okuma |
| FKY-36 | Konu anlatımlı öğrenci sayfasında yalnız cevap verilir, çözüm yazılmaz. | grafit | okuma |
| FKY-44 | Konu akışı boyunca aynı örnek madde kullanılır. | karbon | okuma |
| FKY-51 | Teslim sohbette InDesign'a yapışan düz metindir: Unicode alt/üst simge ve ⇄ kullanılır, LaTeX ve bağlantı kullanılmaz. | argon | okuma |
| FKY-52 | Konu metni için Word ve PDF yalnız istenince hazırlanır. | femily | okuma |
| FKY-53 | Açık uçlu soru yerine beş seçenekli soru yazılır; tablo ve eşleştirme görevleri korunur. | grafit | okuma |
| FKY-56 | Yeni konu metni yazılırken §5'teki kabul edilmiş örnek metinlerin boyu ve dili ölçü alınır. | karbon | okuma |
| FKY-1~2 | Parça biçiminde maddelerde terimler kalın yazılır ve kaynağın sırası korunur. | karbon | okuma |
| FKY-2~2 | 'Sıra ile ver' çıktısında cevaplar sonda toplanır. | karbon | okuma |
| FKY-3~2 | 'Not olarak ver' isteğinde verilen cümle aynen kullanılır. | karbon | okuma |
| FKY-8~2 | Bölüm başı konuyu söyleyen tek cümle ve alt başlık listesiyle açılır. | karbon | okuma |
| FKY-10~2 | Anlatım küçük bir bilgiden ya da kısa bir veriden kurala gider. | karbon | okuma |
| FKY-11~2 | Konu metninde 'model' gibi çekinceler kullanılmaz; gerekirse yalnız kısa koşul ('sabit sıcaklıkta') yazılır. | karbon | betik |
| FKY-28~2 | Konu metni InDesign'a yapışacak düz metindir: alt/üst simge ve oklar Unicode (₂ ²⁺ → ⇄) yazılır, LaTeX ve bağlantı kullanılmaz. | argon | betik |
| FKY-30~2 | Yeni konu metni yazılırken kabul edilmiş örnek metinler boy ve dil ölçüsü olarak kullanılır. | karbon | okuma |

### projeler/Ferrum_Yayinlari.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| FY-2 | Soru kökü ve tarzı ÖSYM dilinin dışına çıkmaz. | grafit | okuma |
| FY-3 | Denge sorularında 'faz içi' ve 'sağdaki' denmez; 'ekzotermik/endotermik' kullanılır. | grafit | okuma |
| FK-032b | Ferrum Öğren tanım, ayrım, koşul ve örneği küçük adımlarla doğrudan verir. | karbon | okuma |
| FK-032d | Anlatım örneği, açıklamalı örnek ve öğrenci görevi ayrı işlevlerle verilir; çalışma alanı öğrenci ürününe göre ayrılır. | karbon | okuma |
| FK-039a | Varsayılan soru beş seçenekli ya da seçenekleri gösterilmeyen öncüllü sorudur; serbest kısa cevap ve gerekçe isteyen klasik soru yalnız açık kullanıcı talebiyle yazılır. | grafit | okuma |
| FK-039c | Soru kökü kısa ve tek anlamlıdır. | grafit | okuma |
| FK-039d | Seçenekler biçim ve uzunlukça paraleldir. | titrasyon | okuma |
| FY-13 | Sohbet içi uyarlamada metin doğrudan, gereken görsel ayrı verilir. | femily | okuma |
| FY-30 | FeWrite'ta T01 öncüllü soruda A–E seçenekleri görünür; Sınıf5 puanlı açık uçlu yalnız OYSS profilinde kullanılır. | grafit | okuma |
| FY-2~2 | Denge sorularında 'faz içi', 'sağdaki' gibi ifadeler kullanılmaz; 'ekzotermik/endotermik' yazılır. | grafit | okuma |
| FY-20~2 | Anlatım örneği, açıklamalı örnek ve öğrencinin görevi ayrı işlevlerle ayrı tutulur. | karbon | okuma |
| FY-26~2 | Seçenekler biçim ve yapı bakımından paraleldir. | titrasyon | okuma |

### skills/baglam-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BAGLAM-21 | Kök bağlam kaynaklarını birlikte işaret eder ('metin, tablo ve görseldeki değişimler dikkate alındığında'). | grafit | okuma |
| BAGLAM-46 | Bağlam kartı soruyu yazanın malzemesidir ve kullanıcı istemedikçe çıktıda gösterilmez. | grafit | okuma |

### skills/konu-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KONU-1 | Konu motoru yalnız istenen metni verir; açıklama, seçenek ve dosya eklemez. | karbon | okuma |
| KONU-2 | Her istekte Konu_Motoru_Katalogu §1–§3 okunur ve yazmadan önce §8'deki aynı türdeki kabul edilmiş metin boy ve dil ölçüsü olarak alınır. | karbon | okuma |
| KONU-3 | Biçim seçilir: Parça (varsayılan, 3–6 madde), Kalıp, Konu ya da Birleştir; emin olunamazsa Parça sayılır. | karbon | okuma |
| KONU-5 | Kalıp biçiminde yeni blok onaylı bloğun satırlarını aynı sırayla, satır eklemeden, MEB'in o konuda sorduğu bilgiyle doldurur. | karbon | okuma |
| KONU-6 | Kalıp cümlesi yeni bilgiye uymuyorsa doğal Türkçesi yazılır; onaylı blok sohbette yoksa §8'deki en yakın blok kalıp alınır. | karbon | okuma |
| KONU-8 | Bir madde bir cümledir ve bilgiyi doğrudan söyler. | karbon | okuma |
| KONU-11 | Her maddeden çıkarılabilen sözcük çıkarılır; özne, neden ve temel kavram kalır, madde tek başına anlaşılır. | karbon | okuma |
| KONU-14 | Dil ders kitabı Türkçesidir ('potasyum nitratlı su' değil 'potasyum nitrat çözeltisi'). | karbon | okuma |
| KONU-15 | Konu ve Birleştir gibi uzun metinde konu_denetle.py çalıştırılır. | karbon | betik |
| KONU-16 | Çıktı yalnız metindir; maddeler ve soru satırları boş satırsız alt alta yazılır ve satır sonlarına iki boşluk konur. | argon | okuma |
| KONU-18 | Her başlık tek bilgilik bloklara bölünür; blok geçiş, 3–6 madde, görsel ve UYGULA sırasındadır. | karbon | okuma |
| KONU-19 | Konu biçiminde önce başlık listesi ve ilk blok verilip durulur; sonraki bloklar öğretmen 'devam' deyince yazılır. | karbon | okuma |
| KONU-25 | Konu motoru Word ya da PDF çıktısını yalnız istenince verir. | karbon | okuma |
| KONU-26 | Kullanıcı 'birebir' dediyse verilen metne dokunulmaz, yanlış ya da program yasağı yalnız en altta tek satırla söylenir. | karbon | okuma |
| KONU-27 | Metnin dışına yalnız iki durumda (bilimsel yanlış/program yasağı, MEB sayfasına bakılamaması) en altta tek satır eklenir. | karbon | okuma |

### skills/soru-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| SORU-12 | Bilgi bağlamda, iş kökte verilir. | grafit | okuma |
| SORU-20 | Soru biçimi: numara, bağlam/uyaran, varsa I. II. III. öncülleri, kalın kök ve A–E seçenekleri. | argon | okuma |
| SORU-21 | Kökteki olumsuz kelime altı çizili ve kalın yazılır. | argon | okuma |
| SORU-25 | Hâl belirteçleri (g) (s) (k) (suda) ve tersinir tepkime oku ⇄ biçiminde yazılır. | argon | okuma |
| SORU-26 | Ondalıklar virgülle (0,25) ve bilimsel gösterim '6,02 × 10²³' biçiminde yazılır. | argon | okuma |
| SORU-27 | Atom kütleleri kökle aynı satırda parantez içinde verilir: (H: 1, C: 12). | argon | okuma |
| SORU-28 | Lise sorularında 5 seçenek bulunur. | grafit | betik |

### skills/test-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| TEST-2 | KP-Okul, KP-TYT ve KP-AYT profillerinde 5 seçenek kullanılır. | grafit | betik |
| TEST-23 | Cevap anahtarı Okul profilinde test altında, TYT/AYT profilinde kitap sonunda verilir. | femily | okuma |

### soru-havuzu/baglam-bankasi/Baglam_Kurallari.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BK10b | Bağlam olayı 3–6 cümlelik bir hikâyeye çevrilir ve kimin neyi hangi amaçla yaptığını söyler. | grafit | okuma |
| BK12a | Bağlam sorusunun kökü metni, görseli ve tabloyu birlikte işaret eder (ör. 'metin, tablo ve görsellerdeki değişimler dikkate alındığında'). | grafit | okuma |

### soru-havuzu/taslak/YONERGE.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BOLYON-6 | Bölüm teslimi dört geçerli JSON dosyasıdır: bolum.json, havuz-1.json (id 1–50), havuz-2.json (id 51–100), deneme.json. | grafit | betik |
| BOLYON-7 | bolum.json kod, sinif, tema, bolum, ad, kazanimlar, altlar ve B1–B5 baglamlar (ad, metin, tb/gr/gs, sab) alanlarını taşır. | grafit | betik |
| BOLYON-8 | Her soruda id, alt, kaz, sb, uy, kk, zr, tip, sinif, fbab, ks, c ve cz alanları dolu olur. | grafit | betik |
| BOLYON-12 | Soruda seçenek türü olarak yalnız biri bulunur: sec, os ya da iki. | grafit | betik |
| BOLYON-13 | sec alanı 5 farklı seçenek metni taşır. | grafit | betik |
| BOLYON-14 | os alanı S1–S6 kalıplarından biridir ve yalnız üç öncüllü (onc 3 öge) soruda kullanılır. | grafit | betik |
| BOLYON-15 | iki alanı başlık (h) ve başlıkla aynı uzunlukta 5 farklı satır (r) taşır. | grafit | betik |
| BOLYON-17 | Formül {H2O}, iyon {Ca^2+}, üs 10^-3 biçiminde yazılır. | argon | okuma |
| BOLYON-18 | Olumsuz kök ifadesi __yanlıştır__ biçiminde altı çizili yazılır; kalın vurgu **…** ile yapılır. | argon | betik |
| BOLYON-19 | Ondalık ayırıcı virgüldür. | argon | okuma |
| BOLYON-20 | Sıcaklık eki '°C'ta' biçiminde yazılır. | argon | okuma |
| BOLYON-44 | Konu denemesi soru id'leri 1001'den başlar. | grafit | okuma |
| BOLYON-53 | OYSS hazırlık testi id '<kod>-oyss-1', ad, sure 40 ve 6 soru içerir. | grafit | okuma |
| BOLYON-55 | OYSS sorusu no, kaz, sb, fbab, sinif 'Sınıf5', on, gerekirse tb/gr/gs, parcalar [{harf, gorev, puan}] ve puanlama [{harf, tam, kismi, sifir}] alanlarını taşır. | grafit | okuma |
| BOLYON-63 | Soruda alt alanı sayı olarak, sb alanı süreç bileşeninin harfi olarak yazılır. | grafit | betik |
| BOLYON-64 | onc alanı kullanıldığında tam üç öncül taşır. | grafit | betik |

### soru-havuzu/taslak/konu/YONERGE.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KONUYON-6 | Soru id'leri id_ilk–id_son aralığını eksiksiz kaplar. | grafit | betik |
| KONUYON-7 | Her sorunun alt alanı konu numarasına eşittir. | grafit | betik |
| KONUYON-15 | Bağlam kodları B1, B2… biçimindedir. | grafit | okuma |
| KONUYON-16 | Konu teslimi geçerli JSON olarak sorular.json (liste) ve baglamlar.json ({"B1":{ad, metin, tb/gr/gs}}) dosyalarıdır. | grafit | betik |
| KONUYON-41 | 'Öteki' yerine 'diğer' yazılır. | argon | okuma |
| KONUYON-42 | Tersinir tepkimede ⇄ işareti kullanılır (⇌ değil). | argon | okuma |
| KONUYON-44 | JSON'da boş (null) alan yazılmaz. | grafit | okuma |

## Platin (bilimsel doğruluk; ikinci göz Codex) — 226 kural

### AGENTS.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| AGENTS-1 | Soruyu Claude yazar; Codex cevaba bakmadan çözer ve bilimsel doğruluk, müfredat, soru standardı, dil ve çeldiriciler yönünden görüş verir. | grafit | kor-cozum + codex |
| AGENTS-8 | Denetçiye ve Codex'e cevap, çözüm ve üretim geçmişi verilmez; denetçi önce kendi çözümünü yapar, sonra karşılaştırır. | femily | kor-cozum + codex |
| AGENTS-15 | Baskıdan önce soruyu yazmayan biri denetim.py paketiyle cevapsız çözer, PDF'ye bakılır ve denetimden geçmeyen soru basılmaz. | femily | betik + codex |

### CLAUDE_PROJE_REHBERI.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| CPR-6 | Görseller bilimsel olarak doğrudur. | krom | okuma |

### Denetim_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| S1 | Soruyu yazan ajan soruyu çözmez; soru cevaba bakılmadan Codex ya da temiz bir alt ajan tarafından çözülür. | grafit | kor-cozum + codex |
| S2 | Yalnız kör çözümde cevabı anahtarla tutan ve kusuru olmayan soru denetim/muhurler.json dosyasına mühürlenir. | femily | betik |
| S3 | Mühürden sonra metni, tablosu, çizimi ya da cevabı değişen sorunun mührü düşürülür ve soru yeniden kör çözülür. | femily | betik + codex |
| S6 | Kimya bilmeyen ama okuduğunu anlayıp dört işlem yapabilen biri doğru seçeneği kesin bulabiliyorsa soru basılmaz. | grafit | kor-cozum + codex |
| S6-b | Kör çözen, kimyasız çözülen soruyu sorun alanına 'K: …' önekiyle ve nasıl çözüldüğüyle yazar; bu soru mühürlenmez. | femily | betik + codex |
| S6-c | K eleştirisi tartışmalıysa kimya bilmeyen çözücü, kimya öğretmeni ve MEB karşılığını arayan üç denetçi ayrı ayrı oylar; en az ikisi haklı derse soru yeniden yazılır. | femily | okuma |
| DK-K2 | Sonucu belirleyen bütün koşullar (ör. eklenen çözeltinin sıcaklığı, eklenen miktarın yeterliliği) kökte verilir. | grafit | kor-cozum + codex |
| DK-K3 | Doğru cevap verilen veriye dayanır; grafik ya da tablodaki bir özellik tek başına kanıtlamıyorsa onu kanıt sayan soru basılmaz. | grafit | kor-cozum + codex |
| DK-K5 | Çözümde yapılan her ihmal (ör. az çözünen çökelekte iyonun yok sayılması) kökte yazılır. | grafit | kor-cozum + codex |
| DK-K7 | Yalnız orantı, bölme ya da tablo okumayla çözülen kimyasız soru basılmaz; yerine konan soru da aynı ölçütle sınanır. | grafit | kor-cozum + codex |
| DK-M3 | Her sorunun çözümü yazılıdır. | grafit | betik |

### Etkinlik_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| EK-O2 | Etkinlikte güncel ve güvenli terimler kullanılır. | neon | okuma |
| EK-O3 | Etkinlikte kullanılan veri gerçektir. | neon | okuma |
| EK-O5 | Etkinlikte kullanılan model varsayımı açıkça yazılır. | neon | okuma |
| EK-A3 | Deney içeren her etkinlikte güvenlik işaretleri zorunludur. | neon | okuma |
| EK-A8 | Öğretmen sürümünde beklenen yanıt, kabul edilebilir alternatifler ve olası yanılgılar yazılır. | neon | okuma |
| ESınıf1-3 | ESınıf1 uyaranı 2–4 cümlelik gerçek bir olay ya da gözlem ve bir görselden oluşur. | neon | okuma |
| ESınıf1-3b | ESınıf1 uyaranında veri varsa gerçektir ve konu bilgisini veren açıklama yazılmaz. | neon | okuma |
| ESınıf1-7 | ESınıf1 öğretmen sürümünde beklenen doğru açıklama, 2–3 kavram yanılgısı ve her birini çürütecek konu içi bilgi ile geri dönüş anının konudaki yeri yazılır. | neon | okuma |
| ESınıf2-3 | ESınıf2 veri seti örüntüyü bulduracak çeşitlilikte en az 4 gerçek değerli örnek içerir. | neon | okuma |
| ESınıf2-10 | ESınıf2 öğretmen sürümünde tablonun tam cevabı, beklenen genelleme, kabul edilebilir alternatif ifadeler ve olası yanlış genellemeler yazılır. | neon | okuma |
| ESınıf3-5 | ESınıf3'te makroskobik, tanecik ve sembolik temsil düzeylerinden en az ikisi kullanılır. | neon | okuma |
| ESınıf4-2b | ESınıf4 güvenlik bölümünde tehlikeli madde varsa GHS piktogramı, yoksa uygun güvenlik işareti ve maddeler hâlinde önlemler bulunur; işaretler maddelerle uyumludur. | krom | okuma |
| ESınıf4-2c | ESınıf4 malzemeleri grup başı miktarlarıyla yazılır. | neon | okuma |
| ESınıf4-3a | Derişik asit ya da baz, zehirli ve yanıcı gaz öğrenci elinde asla kullanılmaz; bu deneyler öğretmen gösterisi (ETip8a) ya da video/simülasyonla yapılır. | neon | okuma |
| ESınıf4-3b | Ev deneylerinde yalnız mutfak malzemesi kullanılır. | neon | okuma |
| ESınıf4-6 | ESınıf4 öğretmen sürümünde beklenen sonuç ve örnek veri, olası hata kaynakları, hazırlık süresi ve sınıf için toplam malzeme yazılır. | neon | okuma |
| ESınıf5a-2 | ESınıf5a bağlamı 3–6 cümlelik otantik ve güncel bir senaryodur; senaryo gerçek, veriler doğrulanmıştır. | neon | okuma |
| ESınıf5a-3 | ESınıf5a'da aynı başlık şablonunda 3–5 kanıt kartı bulunur ve en az bir kart karar için yanıltıcı ama gerçek bir bilgi taşır. | neon | okuma |
| ESınıf5a-5 | ESınıf5a'da ölçütler açık verildiğinde bütün ölçütleri karşılayan tek bir savunulabilir seçenek bulunur. | neon | kor-cozum + codex |
| ESınıf5b-4 | ESınıf5b'de öğrenci ürünleri açmaz, karıştırmaz, denemez; veri yalnız etiket, fotoğraf ve güvenilir kaynaktan toplanır. | neon | okuma |
| ETip-O3 | Her etkinlik tipinin öğretmen sürümünde tam cevap bulunur. | neon | okuma |
| ETip5b | Hesap tablosunda birimler sütun başlığındadır, sonuçlar temiz sayıdır ve hesap doğrulaması zorunludur. | neon | kor-cozum + codex |
| ETip6b | Tanecik/molekül modelinde lejant zorunludur, kap ve ölçek verilir ve öğretmen sürümünde tanecik sayısının korunduğu denetlenir. | krom | okuma |
| ETip7a | Uyaran + açık uçlu görevde 2–6 soru bulunur, her biri farklı süreç bileşeni ya da düzey ölçer ve uyarana bakmadan yanıtlanamaz. | neon | kor-cozum + codex |
| ETip7b | Kanıt kartları 3–5 adet ve aynı şablondadır, en az biri yanıltıcı ama gerçek bilgi taşır ve görev iddia–kanıt–gerekçe ile biter. | neon | okuma |
| ETip8a | Gösteri deneyini öğretmen yapar, öğrenci gözlem tablosunu doldurur; tehlikeli madde içeren deneyler yalnız bu biçimde yapılır. | neon | okuma |
| ETip8c | Mikro ölçek/ev deneyi az madde ve az atıkla yapılır; ev deneyinde yalnız mutfak malzemesi kullanılır ve yetişkin gözetimi notu bulunur. | neon | okuma |
| ETip8-O1 | Deney föylerinde ESınıf4 bölüm sırası ve güvenlik kuralları uygulanır. | neon | okuma |
| ETip9-O2 | Oyunlardaki kimyasal veri gerçekçidir; kararsız izotop kullanımı gibi bilimsel hatalar yapılmaz. | neon | okuma |
| ETip10b | Görüş + gerekçe görevinde iddia–kanıt–gerekçe şablonu kullanılır ve kanıt kimyasal bilgi ya da veridir. | neon | okuma |
| ETip11a | Kronoloji görevinde tarih şeridi üzerinde 4–6 olay ya da model bulunur. | neon | okuma |
| ETip6a-2 | Grafik çizdirme görevinde 5–10 gerçek veri noktası verilir ve ardından en az bir yorum sorusu gelir. | neon | okuma |
| ETip8c-2 | Ev deneyinde yetişkin gözetimi notu bulunur. | neon | okuma |

### Gorsel_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| GS3-a | Bilimsel olarak yanlış görsel, güzel olsa da basılmaz. | krom | okuma |
| GS3-b | Çizilen tanecik sayısı mol sayısıyla orantılıdır. | krom | okuma |
| GS3-c | Kaptaki gaz yüksekliği hacimle orantılı çizilir. | krom | okuma |
| GS3-d | Manometre/U borusundaki sıvı seviye farkı basınçla orantılı çizilir. | krom | okuma |
| GS3-e | Gaz çıkış borusu sıvının içine girecek biçimde çizilmez. | krom | okuma |
| GS3-f | Isıtılan düzenek kapalı (tamamen kapatılmış) çizilmez. | krom | okuma |
| GS3-g | Soğutucuda soğutma suyu alttan girer. | krom | okuma |
| GS3-h | Hidratasyon çiziminde suyun O ucu katyona, H ucu anyona döner. | krom | okuma |
| PT-5 | Soru daha alt bir periyot gerektiriyorsa periyodik tablo çizimi o satıra kadar sürer. | krom | okuma |
| PT-7 | Periyodik tablodaki hücre konumları ve taramalar sorunun verisinden alınır. | krom | okuma |
| YONTEM-2 | Üretilen boş görsel GS3 denetiminden geçirilir; yanlışsa aynı görsel hatalar tek tek yazılarak düzelttirilir. | krom | okuma |
| GR6-a | Eğri elle değil denklemle ya da veriyle çizilir (denge sabiti, pH, gaz yasası, dağılım). | krom | betik |
| GR6-d | Ölçüm aralığı dışına uzatma kesikli çizilir. | krom | okuma |
| GR-TUR-1 | Derişim–zaman grafiğinde denge bölgeleri bantlı, potansiyel enerji grafiğinde Eₐ ve ΔH oklu, kinetik enerji dağılımında E ≥ Eₐ taralı, titrasyon grafiğinde indikatör bandı ve P–V/V–T/P–T grafiğinde uzatma kesikli gösterilir. | krom | okuma |

### Konu_Motoru_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KONU-14 | Bir etki anlatılıyorsa maddeler "ne artar, ne azalır, ne değişmez" ile biter. | karbon | okuma |
| KM2 | MEB kitabının o konudaki her sorusu, karekodlardakiler dahil, bizim konu metniyle çözülebilir olmalıdır. | kobalt | kor-cozum + codex |
| KM6-b | Verilen metindeki bilimsel yanlış metne işlenmez; metnin altında tek satırla bildirilir. | karbon | okuma |
| KM9-b | Görseli Codex çizer ve çizim Gorsel_Standardi.md kurallarına uyar; konu metninde yalnız tarif verilir. | krom | okuma + codex |
| KM10 | Değerler gerçektir, denklemler denktir, hesaplar ve cevaplar yeniden yapılarak doğrulanır. | karbon | kor-cozum + codex |
| UYG-17 | UYGULA ve BAĞLAM KUR soruları yalnız o ana kadar öğretilenle çözülür. | grafit | kor-cozum + codex |
| BK-5 | Bağlam metnindeki veri çözüm için gereklidir. | grafit | kor-cozum + codex |
| NOT-2 | Bağıntı notunda ≈ değil = yazılır ve eşit olmayan birimler (1 atm ile 1 bar) eşitlenmez. | karbon | okuma |

### Konu_Motoru_Taslak_Onay.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KM2 | MEB kitabının o konudaki her sorusu yazılan metinle çözülebilir. | karbon | kaynak-acma + codex |
| KM10 | Konu metnindeki değerler gerçek, denklemler denk ve hesaplar yeniden yapılmıştır. | karbon | okuma |
| KMT-13 | Konu metni konu_denetle.py ile KM kurallarına göre denetlenir; KM3 ve bilimsel doğruluk okunarak denetlenir. | karbon | betik |
| KMT-20 | 'Birebir' denen verilen metinde bilimsel yanlış varsa metne dokunulmaz, yanlış ayrıca bildirilir. | karbon | okuma |
| KMT-21 | Konu metni için KM2 denetimi MEB kitabındaki ilgili sayfa ve soru numaralarıyla kaydedilir. | kobalt | kaynak-acma + codex |

### Mufredat_ve_MEB_Mantigi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BK1 | Bağlam okunmadan cevaplanabilen soru işlevsiz bağlamlı sayılır ve düzeltilir. | grafit | kor-cozum + codex |
| MUF-ER2 | Editör kaydında, çözüm verisi çıkarılınca hangi karşılaştırma, çıkarım veya kararın yapılamadığı yazılır; soru hâlâ çözülüyorsa bağlam ya da kök düzeltilir. | grafit | kor-cozum + codex |
| MUF-ER2b | Editör kaydında belirtilen çözüm verisi çıkarıldığında soru hâlâ çözülebiliyorsa bağlam ya da kök düzeltilir. | grafit | kor-cozum + codex |

### Ogrenme_Gunlugu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| OG-3 | Civa(I) klorür HgCl değil Hg₂Cl₂ olarak yazılır (piyasa tashihi). | grafit | okuma |
| OG-4 | ⁸Be kararsız izotop olarak verilir; kararlı izotop gibi sunulmaz (piyasa tashihi). | grafit | okuma |
| OG-korcozum | Her soru teslimden önce cevap gösterilmeden iki bağımsız kör çözümden (Claude ve Codex) geçer; tutmayan soru tartışma ve revizyona döner. | femily | kor-cozum + codex |

### Soru_Sinifi_ve_Turu_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| Sınıf1-7 | Analoji ile hedef kavram arasında tek ve tutarlı bir eşleme kurulur; analoji yanlış genelleme (ör. mol bir hacimdir) taşımaz. | grafit | okuma |
| Sınıf1-8 | Günlük hayat/teknoloji bağlamında kullanılan sayısal değerler gerçek veriyle uyumludur. | grafit | kaynak-acma |
| Sınıf1-9 | Tanecik modeli ya da genel gösterimde sonucu belirleyen varsayım (ör. A bir metaldir) soru gövdesinde verilir. | grafit | kor-cozum + codex |
| Sınıf1-Kontrol1 | Sınıf1 sorusu sonraki çıktıyı bilmeden çözülebilir olmalıdır. | grafit | kor-cozum + codex |
| Sınıf2-8a | Güncel ve güvenli malzeme/terim kullanılır (ör. amyant tel yerine seramikli tel). | argon | okuma |
| Sınıf2-8b | Yükseltgenlerin (çamaşır suyu vb.) etkileşimi bilimsel olarak doğru ifade edilir (gaz çıkışı gözlenmez ≠ etkileşmez). | grafit | okuma |
| Sınıf3-1 | 3a/4a otantik bağlam gerçekçi ve öğrencinin karşılaşabileceği bir durumdur (mutfak, okul, laboratuvar, sağlık, çevre, sanayi, doğa). | grafit | okuma |
| Sınıf3-2 | İşlevsellik: setteki her soru bağlamdaki veri okunmadan çözülemez. | grafit | kor-cozum + codex |
| Sınıf3-5a | Bağlamda kullanılan değerler gerçek veriyle uyumludur. | grafit | kaynak-acma |
| Sınıf3-5b | Basit kinetik varsayılan sorularda karmaşık mekanizmalı tepkime seçilmez; gerekirse hipotetik X + Y kullanılır. | grafit | okuma |
| Sınıf3-6 | Bağlam, tablo ve sorular aynı birim ve gösterimi kullanır. | grafit | okuma |
| Sınıf3-19g | Sahnenin cizim alanı tek okumada çizilebilecek ayrıntıda yazılır. | krom | okuma + codex |
| Sınıf4-6b | Sınıf4'te cevap bağlamdan çıkarılamayan ezber bilgiye dayanmaz. | grafit | kor-cozum + codex |
| Sınıf4-7 | Doğru cevap bağlamda belirtilen koşulda (basınç, sıcaklık vb.) da doğrudur. | grafit | okuma |
| Sınıf4-8 | Model ve diyagram verileri gerçek kimyasal sıralamaya uyar; diyagram ile kimya bilgisi farklı cevaba götürmez. | krom | kaynak-acma |
| Sınıf4-9 | Deney yorumunda yaygın yanılgıyı doğruymuş gibi kuran bağlam kullanılmaz. | grafit | okuma |
| Sınıf5-K3b | Soru kökü bağlamda olmayan veriye başvurmaz. | grafit | okuma + codex |
| Sınıf5-K6a | Tarih, kişi ve keşif bilgileri birbiriyle tutarlıdır. | grafit | kaynak-acma |
| Sınıf5-P6 | Not satırında eşanlamlı bilimsel ifadelerin kabul edildiği ve yaygın yanılgı içeren cevabın puan almayacağı belirtilir. | grafit | okuma |
| T02-1 | T02'de görsel çıkarıldığında soru çözülemez; metni tekrarlayan dekoratif görsel yasaktır. | krom | kor-cozum + codex |
| T03-Tablo-4 | Tablo değerleri bilimsel olarak tutarlı ve gerçekçidir; gerekiyorsa 'Değerler yaklaşık verilmiştir.' notu eklenir. | grafit | kaynak-acma |
| Sınıf2-6 | Sınıf2 sorusunda Sınıf1 içerik kuralları 6–9 (temsil düzeyi, analoji tutarlılığı, gerçek veri, model varsayımı gövdede) aynen uygulanır. | grafit | okuma |
| Sınıf4-BaglamKurallari | Sınıf4 bağlamı Sınıf3 bağlam kurallarının (gerçekçilik, işlevsellik, cevabı yazmama, verinin tamamen kullanılması, gerçek değer, birim tutarlılığı, görsel-metin uyumu) hepsine uyar. | grafit | okuma + codex |

### Soru_Tipleri_Yazim_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| STY-0.1-5 | Her soruda tek kesin doğru cevap bulunur. | grafit | kor-cozum + codex |
| STY-0.1-6 | Havuzdaki her soruda cevap, kısa gerekçe ve her çeldiricinin yanılgısını içeren çözüm notu zorunludur ve öğrenciye gösterilmez. | grafit | betik |
| STY-0.6-1 | Kimya bilmeyen ama okuyup dört işlem yapabilen biri doğru seçeneği kesin buluyorsa soru basılmaz ve yeniden yazılır. | grafit | kor-cozum + codex |
| STY-0.6-2 | Kimyasız çözüm yasağının istisnaları yalnız güvenlik, ÖÇ konusu olan değişken kontrolü ve tanecik modelinde atom/molekül/iyon saymadır; gündelik nesne ya da işlem adımı saymak istisna değildir. | grafit | okuma |
| STY-0.6-3 | Yazar her soruyu bir kez yalnız metin, tablo, grafik, kökteki kural, dört işlem ve gündelik bilgiyle kimya bilmeyen biri gibi çözer. | grafit | kor-cozum + codex |
| STY-0.6-8 | Kör çözen 'kimyasız çözülür' derse soru mühürlenmez; eleştiri tartışmalıysa üç denetçi oylar (Denetim Kataloğu S6). | femily | kor-cozum + codex |
| K2-5 | 'En uygun' kökünde doğru seçenek açıkça daha iyidir ve gerekçesi çözüm notunda yazılır. | grafit | okuma |
| K3-4 | Olumsuz kökte diğer dört seçenek tartışmasız doğrudur. | grafit | okuma |
| K4-1 | Sabit ya da atom kütlesi verilmeden hesap istenmez. | grafit | okuma |
| K4-2 | Hesap makinesi gerektiren sayılar kullanılmaz; sonuç temiz bir sayıdır. | grafit | okuma |
| K4-6 | Hesap sorusunun çözüm notunda tam çözüm adımları ve her çeldiricinin hatası yazılıdır. | grafit | okuma |
| K7-3 | Eşitlik durumunun gerçekten olup olmadığı çözüm notunda açıkça yazılır. | grafit | okuma |
| K10-1 | Hata bulma sorusunda tek alan hatası bulunur; yazım ya da dizgi hatası hata olarak sorulmaz. | grafit | okuma |
| K10-3 | Çözüm basamağı biçiminde hatadan sonraki basamaklar hatalı sonuca göre tutarlı yazılır ve hatanın doğrusu çözüm notunda yer alır. | grafit | okuma |
| K11-2 | Birden çok koşulun aynı anda değiştiği tasarım doğru cevap yapılmaz; düzenekte yalnız bir koşul farklıdır (ya da hata kasıtlı ve tektir). | grafit | okuma |
| K13-3 | Görüşlerin doğruluğu bağlam ve alan bilgisine dayanır; öğretmen dahil karakterin otoritesiyle doğru sayılmaz. | grafit | okuma |
| STY-Son-2 | Soru 'bitti' sayılmadan önce bilimsel doğruluk ve yazım-noktalama kontrolü yapılır. | femily | okuma |
| STY-Son-4 | Soru 'bitti' sayılmadan önce bağlamın işlevsel olduğu, yani metin okunmadan sorunun çözülemediği doğrulanır. | grafit | kor-cozum + codex |
| K12-3 | Dallanmış ağaç sorusunun çözüm notunda doğru yol D/Y dizisiyle yazılır (ör. D-D-Y → 2). | grafit | okuma |

### Test_Motoru_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| TM-DEMO-SET | Bağlam seti işlevseldir: soru bağlam metni okunmadan çözülemez. | grafit | kor-cozum + codex |

### Test_Yapisi_Standardi.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| A-KARISTIR-D | Denemede soru sırası sabit olduğundan harf dengesi öncül ya da sayı değiştirilerek sağlanır ve soru yeniden çözülüp doğrulanır. | titrasyon | kor-cozum + codex |

### Tip_Katalogu.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| Tip1-Kontrol | Tip1 sorusunun güvenlik bilgisi başta olmak üzere bilimsel doğruluğu denetlenir. | grafit | okuma |
| Tip3a-1 | Tip3a'da yanlış seçenek klasik bir kavram yanılgısıdır ya da bir ilkeyi başka bir ilkeyle karıştırır; diğer dört seçenek tartışmasız doğrudur. | titrasyon | okuma |
| Tip3b-2 | Tip3b'de doğru seçenek yalnız veriye dayanarak savunulabilir. | grafit | kor-cozum + codex |
| Tip3c-1 | Tip3c'de doğru cevap varsayılan modelin mantıksal sonucudur, gerçekte gözlenen değil; çeldiriciler gerçek sonuç, ters sonuç ve ilgisiz çekici sonuçlardır. | grafit | okuma |
| Tip3d-1 | Tip3d'de hatalı şema/düzenek/çözüm etiketli verilir; tek bir işlem bütün kurallara uygunluğu sağlar, diğer seçenekler bir kuralı düzeltip başkasını bozar. | grafit | okuma |
| Tip3d-2 | Tip3d çözüm notunda düzeltilmiş hâl yazılır. | grafit | okuma |
| Tip3d-3 | Yer değiştirmeli düzeltmede seçenekler ikili çiftlerdir ve yalnız bir çift değişimi tabloyu tamamen doğru yapar. | grafit | kor-cozum + codex |
| Tip3f-6 | Tip3f'de doğru cevap ve her çeldirici tek tek hesaplanır ve çözüm notuna yazılır. | grafit | okuma |
| Tip3h-2 | 'Hangisi olabilir' kökünde doğru seçenek bütün koşulları sağlayan tek öğedir; her çeldirici en az bir koşulu ihlal eder. | grafit | kor-cozum + codex |
| Tip3j-1 | Tip3j'de çeldiriciler doğru olup durumu açıklamayan ifadeler artı bir kavram yanılgısıdır; doğru seçenek gözlemle doğrudan neden-sonuç bağı kurar. | titrasyon | okuma |
| Tip3k-1 | Tip3k'da karar ölçütleri metinde ya da tabloda açıkça verilir; doğru seçenek bütün ölçütleri karşılar, her çeldirici en az bir ölçütü ihlal eder. | grafit | kor-cozum + codex |
| Tip3-OlasıDurum | Olası durum kökünde (Tip3b, Tip6d) doğru seçenek veriyle tutarlı tek olası durumdur; diğerleri en az bir veriyle çelişir. | grafit | kor-cozum + codex |
| Tip4-Görsel-1 | Tip4'te soruda kullanılan veri (değer, konum, sayı, yön, renk) yalnız görselde bulunur; görsel kaldırılınca soru çözülemez. | krom | kor-cozum + codex |
| Tip4-Görsel-5 | Tip4 görselindeki sayısal değerler gerçek ölçümlerle uyumludur ve beklenen cevap gerçek veriyle çelişmez. | krom | kaynak-acma |
| Tip5-Grafik-1 | Tip5'te soruda kullanılan bütün sayısal veri grafikte bulunur; grafik kaldırılınca soru çözülemez. | krom | kor-cozum + codex |
| Tip5-Grafik-5 | Grafik değerleri bilimsel olarak tutarlı ve hesapta temiz sonuç verecek biçimde seçilir. | krom | okuma |
| Tip5-Tablo-1 | Tip5'te soruda kullanılan bütün sayısal veri tabloda bulunur; tablo kaldırılınca soru çözülemez. | grafit | kor-cozum + codex |
| Tip5-Tablo-4 | Tip5 tablo değerleri gerçekçidir ve hesapta temiz sonuç verir. | grafit | okuma |
| Tip5-Hesap | Hesap içeren her seçenek ya da öncül tek tek hesaplanır, sonuç çözüm notuna yazılır ve tek doğru (olumsuz kökte tek yanlış) cevap kanıtlanır. | grafit | okuma |
| Tip6-Görsel-2 | Görseldeki ölçüm aletinin konumu (ör. termometre buhar çıkışında ya da çözeltide) öncül ve seçeneklerle tutarlıdır. | krom | okuma |
| Tip6-Görsel-4 | Laboratuvar güvenliği gerçekçidir; tehlikeli ya da yanlış uygulama doğru gibi gösterilmez. | krom | okuma |
| Tip6-Veri-1 | Tip6 deney değerleri gerçekçidir ve hesapta temiz sonuç verir; gerekli sabitler kökte parantez içinde verilir. | grafit | okuma |
| Tip6-Veri-2 | Tip6'da hesaplı her seçenek ya da öncül tek tek hesaplanır ve çözüm notuna yazılır. | grafit | okuma |

### izotop/2026-12-13_Femily_talimati.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| FT5-8 | Denetçi önce kendi çözümünü/değerlendirmesini yazar, sonra yazarınkiyle karşılaştırır. | femily | okuma |
| FT5-10 | Çatışmada bilimsel kanıt, resmî kaynak ve kullanıcı tercihi kendi alanında esastır. | femily | okuma |
| FT1-8 | Dağılım için bilimsel doğruluk ya da soru niteliği bozulmaz. | titrasyon | okuma |
| FT1-11 | Rodyum doğrulanmamış benzerlik yüzdesi üretmez. | rodyum | okuma |

### projeler/FerrumOne.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| F1-1 | Tashihi girilmemiş Ferrum 10. sınıf PDF'leri yalnız blok sınırı kaynağıdır, bilimsel doğruluk kaynağı sayılmaz. | karbon | okuma |
| F1-1~2 | Tashihi girilmemiş Ferrum 10. sınıf bölüm PDF'leri bilimsel doğruluk kaynağı sayılmaz. | kobalt | okuma |

### projeler/Ferrum_09-03_Ders_Akisi_v1.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DA-2 | Bir örneğin kitapta yer alması bilimsel ve teknik son kontrolünün yapıldığı anlamına gelmez; örnek yeniden doğrulanır. | karbon | okuma |
| DA-8 | Kısaltılan metinde koşul ve nedensellik korunur. | karbon | okuma |
| DA-28 | Onaylı doğru cevap veya bilimsel içerik harf dağılımını düzeltmek için değiştirilmez. | titrasyon | okuma |
| DA-30 | Bilimsel genellemelerde örneklerin sınırı belirtilir; periyodik eğilimler tüm metallere yayılmaz. | karbon | okuma |
| DA-37 | Seçeneklerin yeri değiştiyse cevap anahtarı yeniden çözülerek doğrulanır. | titrasyon | kor-cozum + codex |
| F93-3 | Anlatım önce tanımı, sonra tanecik düzeyindeki nedeni, sonra gözlenen sonucu verir. | karbon | okuma |
| F93-5 | Kısaltırken koşul ve nedensellik korunur. | karbon | okuma |
| F93-26 | Bilimsel genellemede örneklerin sınırı belirtilir; periyodik eğilimler tüm metallere yayılmaz. | karbon | okuma |
| F93-31 | Seçeneklerin yeri değiştiyse cevap anahtarı yeniden çözülür. | titrasyon | kor-cozum + codex |
| F93-33 | Bir örneğin kitapta yer alması bilimsel ve teknik son kontrolünün yapıldığı anlamına gelmez; örnekler yeniden denetlenir. | izotop | okuma |

### projeler/Ferrum_Konu_Yazimi_Sohbetlerden.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| FKY-28 | 'Birebir' denen metne dokunulmaz; bilimsel yanlış varsa metne işlenmez, ayrıca söylenir. | karbon | okuma |
| FKY-34 | Sorularda sayılar kolay, maddeler gerçek ve çeşitlidir. | grafit | okuma |
| FKY-12~2 | MEB sayfasındaki ve karekodlardaki her soru konu metniyle çözülecek kadar öğretilir. | karbon | kor-cozum + codex |
| FKY-14~2 | Verilen metindeki bilimsel yanlış yeni metne işlenmez, ayrıca bildirilir. | karbon | okuma |

### projeler/Ferrum_Yayinlari.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| FY-5 | Denge setleri gerçek ve birbirinden farklı tepkimelerle, kısa öncüllü ve yorum ağırlıklı yazılır. | grafit | okuma |
| FY-16 | Gaz yasası grafiği üretilmeden önce uygun Boyle/Charles/Gay-Lussac/Avogadro PNG'si incelenir, SVG veya kod temel alınır ve bilimsel ilişki yeniden kontrol edilir. | krom | okuma |
| FY-17 | Her resmî öğrenme çıktısı için FerrumOne'da en az bir oynanabilir etkinlik planlanır ve bağımsız bilim/ölçme kabulüne gönderilir. | neon | okuma |
| FY-18 | Yazılımcıya bilim veya cevap kararı bırakılmaz. | mol | okuma |
| FY-37 | Bilimsel koşullar ve cevap anahtarı referans görselden bağımsız olarak doğrulanır. | titrasyon | kor-cozum + codex |
| FY-4~2 | Denge setlerinde gerçek ve birbirinden farklı tepkimeler, kısa öncüller ve yorum ağırlıklı sorular kullanılır. | grafit | okuma |
| FY-19~2 | Ferrum Uygula soruları yalnız o ana kadar öğretilen bilgi ve verilen veriyle çözülebilir. | grafit | kor-cozum + codex |
| FY-50 | Gaz yasası grafiği üretilmeden önce mevcut uygun PNG incelenir, SVG veya kod temel alınır ve bilimsel ilişki yeniden kontrol edilir. | krom | okuma |
| FY-63 | FeWrite nicel tanecik görselinde tanecik sayısı mol miktarıyla orantılıdır (GS3). | krom | okuma |
| FY-72 | Bilimsel koşullar ve cevap anahtarı referans görselden bağımsız doğrulanır. | grafit | kor-cozum + codex |

### skills/baglam-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BAGLAM-9 | Kartın Veri satırı sütun, satır, sayı ve birimleri verir, görseli yinelemez ve verinin kayıttan, dış kaynaktan ya da kurgudan geldiğini belirtir. | grafit | okuma |
| BK1 | Olay kapatılınca soru çözülüyorsa olay süstür; soru olayın verisine bağlanır ya da başka olay seçilir. | grafit | kor-cozum + codex |
| BAGLAM-15 | Olaya eklenen her ayrıntı günlük hayatta da gerçekten öyle olmalıdır. | grafit | okuma |
| BAGLAM-16 | Görsel silinince ve tablo silinince en az bir yargı çözülemez olmalıdır; olmuyorsa görsel ya da tablo süstür ve değiştirilir. | krom | kor-cozum + codex |
| BAGLAM-20 | Kartın Sahne satırı sorunun cizim alanına Codex'in tek okumada çizebileceği ayrıntılı sahne tarifi olarak geçer. | krom | okuma + codex |
| BAGLAM-23 | Yazılan soru olay kapatılarak yalnız kök ve seçeneklerle yeniden çözülür. | grafit | kor-cozum + codex |
| BAGLAM-33 | Her soru fikrinin tek doğru cevabı olur; gerekiyorsa çözümü V'deki veri sağlar. | grafit | okuma |
| BAGLAM-35 | Doğrulanamayan sayı, tarih ve ad V satırına yazılmaz. | grafit | kaynak-acma |
| BAGLAM-36 | İki resmî kaynak çelişirse kimyaca doğru olan alınır ve nedeni D satırına yazılır. | grafit | kaynak-acma |

### skills/denetim-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| DENETIM-2 | Denetime denetim.py kapi ile mühür durumuna bakılarak başlanır. | femily | betik + codex |
| DENETIM-3 | Cevapsız paket denetim.py paket ile yalnız mühürsüz sorulardan çıkarılır ve soruyu yazmayan çözer. | femily | kor-cozum + codex |
| DENETIM-4 | Soruyu Claude yazdıysa paket adıyla ortak günlükten Codex'e 'Haber: Codex' yazılır. | femily | okuma + codex |
| DENETIM-5 | Paketi alt ajan çözerse ona yalnız paket dosyası verilir. | femily | kor-cozum + codex |
| DENETIM-6 | Çözüm denetim.py isle ile işlenir; geçen mühürlenir, kalan tartışılır ve düzeltilen soru için paket yeniden çıkarılır. | femily | betik + codex |
| DENETIM-8 | Çözen 'K: kimyasız çözülür' dediyse soru mühürlenmez. | grafit | kor-cozum + codex |
| DENETIM-9 | Eleştiri çürürse sorun alanı boşaltılır, gerekçe günlüğe yazılır ve isle yeniden çalıştırılır. | femily | betik + codex |
| DENETIM-14 | Kör çözücü havuza, çözüme ve icerik-yonergesi dosyalarına bakmaz, yalnız paket dosyasını okur. | femily | kor-cozum + codex |
| DENETIM-15 | Kör çözücü her soruya harf yazar; katalogdaki yedi kusurdan birini görürse sorun alanına tek cümle yazar. | femily | kor-cozum + codex |
| DENETIM-16 | Kör çözücü her soruyu kimya bilmeyen biri gibi de çözer; doğru seçenek kimyasız bulunuyorsa sorun alanına 'K: …' yazar. | femily | kor-cozum + codex |
| DENETIM-17 | Emin olunmayan soru geçirilmez. | femily | kor-cozum + codex |
| DENETIM-18 | Mühür elle yazılmaz, muhurler.json düzenlenmez; mühür yalnız isle ile basılır. | femily | betik + codex |

### skills/gorsel-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| GORSEL-4 | Çizim cevabı vermez. | krom | kor-cozum + codex |
| GS3 | Çizim soruyla aynı şeyi söyler ve bilimsel olarak doğrudur. | krom | okuma |

### skills/konu-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KONU-12 | Konu metnindeki denklemler denk, değerler gerçek ve her sorunun tek doğru cevabı vardır. | karbon | okuma |
| KONU-13 | Konu içi sorular cevaba bakılmadan yeniden çözülür. | karbon | kor-cozum + codex |
| KONU-22 | Verilen metindeki bilimsel yanlış ya da program yasağı metne işlenmez ve en altta tek satırla söylenir; 'birebir' denmişse metne dokunulmaz, yalnız söylenir. | karbon | okuma |

### skills/soru-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| SORU-11 | Bağlam işlevseldir: bağlam okunmadan soru çözülemez. | grafit | kor-cozum + codex |
| SORU-16 | Her soru bilimsel doğruluk için çözülür: tek kesin doğru vardır, sayısal cevap tutar, gerçek veri (kaynama noktası, yoğunluk vb.) doğrudur ve brans_kimya.json dogruluk_kontrol listesi uygulanır. | grafit | kor-cozum + codex |
| SORU-17 | Soru kimya bilmeyen biri gibi çözülür; yalnız tablo/grafik okuma, dört işlem, sağduyu ya da metindeki yazıyla doğru seçenek kesin bulunuyorsa soru basılmaz ve yeniden yazılır. | grafit | kor-cozum + codex |
| SORU-39 | Kimyada her soruya brans_kimya.json içindeki dogruluk_kontrol listesi uygulanır. | grafit | okuma |

### skills/test-motoru/SKILL.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| TEST-14 | Hiçbir öğretmen seçimi bilimsel doğruluğu kaldıramaz. | grafit | kor-cozum + codex |

### soru-havuzu/baglam-bankasi/Baglam_Kurallari.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BK7b | Gerçek bir yere, kişiye, ürüne ya da araştırmaya bağlanan sayı yalnız kaydın 'Veri' satırından ya da güvenilir kaynaktan (kurum, makale, ders kitabı) alınır; bulunamazsa metin sayısız yazılır. | grafit | kaynak-acma |
| BK7c | Kurgu deneyin (öğrenci, mühendis, adsız fabrika) ölçümleri gerçek yasa ve sabitlerden üretilir ve ESınıf2'nin 'gerçek değerler' koşulunu karşılar. | grafit | okuma |
| BK7d | 'Doğrula' ya da 'genel bilgi' işaretli kayıttaki sayı, tarih ve ad doğrulanmadan basılmaz. | grafit | kaynak-acma |
| BAGLAM-3.2 | Bağlam silindiğinde soru yine çözülüyorsa bağlam süstür; kök metindeki veriye bağlanır (BK1). | grafit | kor-cozum + codex |
| BAGLAM-3.4a | Yapay hikâye kurulmaz; bağlam olayı gerçek hayatta anlatıldığı gibi gerçekleşebilir olmalıdır. | grafit | okuma |
| BAGLAM-3.4c | Kullanıcı bilim hikâyesi istediyse kim, nerede, ne zaman ve neyi merak etti bilgisi metinde durur; kayıtta eksikse güvenilir kaynaktan tamamlanır. | grafit | kaynak-acma |
| BAGLAM-3.7a | cizim alanı Codex'in tek okumada çizebileceği ayrıntıda bir sahne tarifidir; 'bir iki cümle' yetmez. | grafit | okuma + codex |

### soru-havuzu/taslak/YONERGE.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| BOLYON-34 | Her öncül ve seçenek tek tek sınanır; os listesinde doğru birleşim gerçekten bulunur. | grafit | kor-cozum + codex |
| BOLYON-35 | Her sayısal cevap hesaplanarak doğrulanır. | grafit | kor-cozum + codex |
| BOLYON-39 | Bağlam ya da veri çıkarıldığında soru çözülemez olmalıdır. | grafit | kor-cozum + codex |
| BOLYON-42 | cz alanı kısadır ve doğru cevabın gerekçesi ile en güçlü çeldiricinin neden yanlış olduğunu içerir. | grafit | okuma |
| BOLYON-60 | Denetimden sonra 10 zor ya da hesaplı soru cevaba bakmadan yeniden çözülür. | grafit | kor-cozum + codex |

### soru-havuzu/taslak/konu/YONERGE.md

| Kod | Kural | Üretici | Kontrol |
|---|---|---|---|
| KONUYON-22 | Denetimden sonra her 5. soru cevaba bakmadan çözülür. | grafit | kor-cozum + codex |
| KONUYON-32 | Soru gs alanına değil cizim cümlesine dayanır ve cizim cümlesi ile soru metni birebir uyuşur. | grafit | okuma + codex |
| KONUYON-37 | Sprey (aerosol) kutularına basınçlı gaz piktogramı konmaz (CLP); yalnız yanıcı vb. piktogram konur. | krom | okuma |
| KONUYON-47 | Fiziksel değerler (erime sıcaklığı, yarıçap, çözünürlük, K…) gerçektir; emin olunmayan madde X, Y diye adlandırılır. | grafit | kaynak-acma |
| KONUYON-57 | Konu işinde 'Doğrula' ya da 'genel bilgi' işaretli kayıttaki sayı, tarih ve ad hiç kullanılmaz. | grafit | okuma |
