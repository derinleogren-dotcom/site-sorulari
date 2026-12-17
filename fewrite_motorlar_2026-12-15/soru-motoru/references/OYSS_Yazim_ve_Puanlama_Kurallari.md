> Kaynak: OYSS kılavuzu + MEB 9/10/11 hazırlık kitapçıkları incelemesi (13.12.2026); 207 soruluk OYSS havuzunda uygulandı (14.12.2026).

# OYSS Açık Uçlu Soru Yazım ve Puanlama Kuralları (Kimya 9–11)

Hazırlanma: 13.12.2026 · Sürüm: son (denetçi kararları uygulandı: 27 doğru, 27 düzeltildi, 0 çıkarıldı) · Kapsam: MEB Ortak Yazılı Sınav Sistemi (OYSS) kılavuzu, MEB "Yazılıya Hazırlanıyorum" kimya kitapçıkları (9, 10, 11. sınıf 1. dönem 1. yazılı), Ferrum standardı ve havuzu.
Uydurma yoktur. Her kural bir kaynağa ve sayfaya dayanır. Kaynakta geçmeyen konular "GEÇMEZ" diye işaretlidir.

## 1. Kaynaklar

| Kısa ad | Belge | Sayfa | Klasör (bulut) |
|---|---|---|---|
| kilavuz | OYSS Uygulama Kılavuzu (MEB, 2026) | 16 (s.16 boş; s.9–15 ekran görüntüsü) | `/home/user/femily/oyss/kilavuz` |
| meb9 | 9. Sınıf Kimya 1. Dönem 1. Yazılı, Yazılıya Hazırlanıyorum (OGM) | 26 (s.1–15 soru, s.16 tablolar, s.16–26 çözüm) | `/home/user/femily/oyss/meb9` |
| meb10 | 10. Sınıf Kimya 1. Dönem 1. Yazılı, Yazılıya Hazırlanıyorum (OGM) | 23 (s.1–13 soru, s.14 tablolar, s.14–23 çözüm) | `/home/user/femily/oyss/meb10` |
| meb11 | 11. Sınıf Kimya 1. Dönem 1. Yazılı, Yazılıya Hazırlanıyorum (OGM) | 22 (s.1–11 soru, s.12 tablolar, s.12–22 çözüm) | `/home/user/femily/oyss/meb11` |
| Ferrum | `standart/Soru_Sinifi_ve_Turu_Standardi.md` (Sınıf5, 272–345), `standart/Test_Yapisi_Standardi.md` (Yazılı satırı, 53), `standart/Mufredat_ve_MEB_Mantigi.md` (KP3 85, KE1–KE5 78–82), `soru-havuzu/taslak/*/deneme.json → oyss`, `taslak/YONERGE.md` (OYSS 36–37), `taslak/denetle.py` (75–78), `soru-havuzu/kaynak/app.html`, `derle.py` | – | Mac: `/Users/ykp/Desktop/FeWrite` (yalnız okundu) |

**Standart satır atıfları:** Mac'teki `Soru_Sinifi_ve_Turu_Standardi.md` (13.12.2026 13:22) ile yeniden üretildi. İlk taslaktaki 281–329 aralığı atıfları 2–3 satır kaymıştı. Doğru eşleme: Kapsam 1–3 = 281–283, anatomi 290–298, görev türleri 301–310, Kural 1–6 = 313–318, puanlama 320–327, kontrol 345. 274, 277, 278, 330–332, 336, 516 ve Test_Yapisi 53 değişmedi.

**Kılavuzda GEÇMEYENLER:** sınav süresi; TAM/KISMİ/SIFIR PUAN ifadeleri ya da dereceli rubrik; ayrı bir ÖÇ–beceri tablosu; alt madde numaralama kuralı; "kısa cevaplı" ifadesi; çoktan seçmeli/eşleştirme/D-Y yasağı (kılavuz yalnız "beceri temelli açık uçlu maddeler" der, s.4).

**Ham rapor düzeltmesi:** meb9 puanlama tablosunda 23 puanlanan alt soru vardır (1.1–7.2; s.16). Ham rapordaki "21 alt soru" sayımı hatalıdır; 23 doğrudur (Ferrum standardındaki 23/15/21 sayıları tablolarla uyuşur). meb11 tablosu 21 hücredir; 4.1 a/b ayrı sayılınca 22 olur.

## 2. Kural tablosu

Durum: **uyuyor** · **aykırı** · **eksik** (Ferrum'da yok) · **belirsiz**. Standart ile havuz verisi ayrışırsa kötü olan yazılır ve gerekçe verilir. Makine okunur sürüm: `oyss_kurallar.json`.

### OY-C · Çerçeve (kılavuz)

| Kod | Kural | Kanıt | Ferrum |
|---|---|---|---|
| OY-C1 | Okul geneli ortak yazılılar 2026-2027 1. dönem 1. sınavlarından itibaren OYSS'de hazırlanır; lisede 9-10-11 kimya kapsamdadır. Sınav dersin 1. dönem 1. yazılısı sayılır. OYSS 26 Ekim 2026'da açılır. | kilavuz s.4, s.5 b, s.6 (Sınavların Değerlendirilmesi c) | **uyuyor** — Sınıf5 tanımı OYSS kılavuzu ve 2026 örneklerine dayanır (Standart 272–276). |
| OY-C2 | Sorular öğrenme çıktılarıyla uyumlu, beceri temelli, açık uçludur. | kilavuz s.4 (faydalar f) | **uyuyor** — Sınıf5 'beceri temelli açık uçlu' (Standart 274). |
| OY-C3 | 'Kısa cevaplı' soru ve 'çoktan seçmeli, eşleştirme, D-Y kullanılmaz' ifadesi kılavuzda GEÇMEZ. Üç MEB kitapçığında da yalnız açık uçlu görev var. | kilavuz s.4 (yalnız açık uçlu; 'kısa cevap', 'çoktan', 'eşleştir', 'doğru-yanlış' 0 sonuç); meb9/10/11 tüm sorular | **belirsiz** — Standart 277 bu iki ifadeyi 276'da OYSS Uygulama Kılavuzu'na dayandırıyor, kılavuzda yok. Uygulamada doğru, kaynak gösterimi düzeltilmeli. |
| OY-C4 | Senaryo: hangi ÖÇ'den kaç soru sorulacağını gösteren konu soru dağılım şablonu. Senaryoların toplam soru sayısı farklıdır (9. sınıf matematik: 6, 7, 8, 9 soru). Zümre senaryoyu seçer, okul idaresi/müdürlüğü öğrencilere sene başında duyurur. | kilavuz s.3 i, s.5 c, s.8 (zümre c, okul müdürlüğü ç), s.10 | **uyuyor** — '6–7 ana soru (MEB senaryosu varsa senaryodaki sayı)' (Standart 330; Test_Yapisi 53). Kimya senaryoları görülmedi. |
| OY-C5 | Her sınavda 2 soru zümrece yazılıp puanlama anahtarıyla girilir; diğerleri OYS havuzundan gelir (6 soruda 4 havuz + 2 zümre). Havuz soruları sınavdan 1 gün önce açılır; en çok 2'si gerekçeyle değiştirilebilir. | kilavuz s.5 e, f, ğ; s.11 g ve ekran (Zümre 2/2, Havuz 4/4); s.12 i | **eksik** — 'Zümre sorusu' kullanım modu tanımlı değil; deneme.json oyss anahtarları: no, kaz, sb, fbab, sinif, on, parcalar, puanlama, tb, gr. |
| OY-C6 | Güçlük dağılımı Bakanlıkça senaryonun yapısına, toplam soru sayısına ve ÖÇ'lere göre kurala bağlanır. Örnek: 9. sınıf matematik senaryo 02 (6 soru) K2/O3/Z1; kimya dağılımı görülmedi. Puan aralığı Kolay 10–15 · Orta 15–20 · Zor 20–25 yalnız matematik ekranında görüldü, kimya için doğrulanmadı. Kayıttan sonra senaryo, kaynak ve güçlük değişmez. | kilavuz s.4, s.11 (metin + matematik senaryo 02 ekranı), s.13 (puan ekranı) | **eksik** — OYSS sorularında zr alanı yok (36/36); güçlük–puan aralığı standartta yok. |
| OY-C7 | Toplam 100 puan; puan ÖÇ, kapsam ve güçlüğe göre zümrece belirlenir. | kilavuz s.5 h, s.6 b, s.13 k | **uyuyor** — Standart 278, 330; denetle.py 76 toplam 100 denetler; 6 denemenin hepsi 100. |
| OY-C8 | Sınav süresi kılavuzda GEÇMEZ; sınav ders saatinde, o sınıfın öğretmenince yapılır. | kilavuz s.6 Genel Açıklamalar b | **belirsiz** — deneme.json → oyss.sure = 40 (6/6). İç kaynak taslak/YONERGE.md 37 ('sure':40); MEB kaynağı yok. |
| OY-C9 | Zümre sorusu için taahhüt: basılı/dijital kaynaktan, internetten ya da yapay zekâ uygulamasından kopyalanmamış, zümre komisyonunca hazırlanmış ve MEB dışında kullanılmayacak olmalı. | kilavuz s.12 (taahhüt kutusu) | **eksik** — Ferrum soruları YZ destekli; YONERGE 37 yalnız 'MEB'in resmî senaryosu olduğunu iddia etme' der, zümre sorusu uyarısı yok. Havuz 'hazırlık' amaçlıdır, zümre sorusu olarak sunulmamalı. |
| OY-C10 | Sınav kâğıdı en çok 4 sayfa (gerekirse ek kâğıt). | kilavuz s.6 c, s.14 l | **eksik** — Sayfa sınırı yok. |
| OY-C11 | 1. yazılı kapsamı (gözlem, üç kitapçık): her sınıfın ilk 5 ÖÇ'si (9.1.1–9.1.5; 10.1.1–10.1.5; 11.1.1–11.1.5). Kılavuzda kural olarak GEÇMEZ; resmî kimya senaryosu değildir. | meb9 s.16, meb10 s.14, meb11 s.12 | **eksik** — OYSS denemeleri bölüm bazlı. Bolum_OC_Iskeleti.md: 9-1=9.1.1–9.1.2, 9-2=9.1.3–9.1.8; 10-1=10.1.1–10.1.3, 10-2=10.1.4–10.1.5; 11-1=11.1.1–11.1.4, 11-2=11.1.5–11.1.8 → yazılı kapsamı bölüm sınırını keser. |

### OY-B · Bağlam

| Kod | Kural | Kanıt | Ferrum |
|---|---|---|---|
| OY-B1 | Her ana soru bağlamla açılır (metin + tablo ve/veya görsel). 19 ana soruda bağlamın sonunda kalın yönerge gelir: 'Buna göre X.1, X.2 …’te yer alan soruları cevaplayınız.'; meb11 2'de ana gövde yoktur, yönerge alt bağlam (2.1, 2.2) düzeyindedir. Fiil 'cevaplayınız' (bir kez 'yanıtlayınız', meb9 2). Tablo/görsel çoğunlukla başlıklıdır (meb11 4 başlıksız). MEB kusurları örnek alınmaz: meb10 6'da yönerge yanlışlıkla '6.1.' numaralı. | meb9 s.1, s.3, s.15; meb10 s.1, s.11, s.13; meb11 s.1, s.3, s.4 | **eksik** — Standart anatomide var (290–294). Havuzda yönerge alanı yok; on içinde 'Buna göre … cevaplayınız' 0/36. |
| OY-B2 | Bağlamlar gerçek yaşam, laboratuvar, tarihsel model ya da simülasyon durumudur. Hazır veri verilir; yorum öğrenciye bırakılır. | meb9 s.8, s.10; meb10 s.10, s.11 | **uyuyor** — Standart Kural 3 (315). |
| OY-B3 | Varsayımlar açıkça yazılır ('dış ortamla ısı alışverişi olmadığı kabul edilmiştir'). Kurgu veriye not düşülür ('Veriler soru amacıyla oluşturulmuştur.'). Yalnız meb11'de görüldü. | meb11 s.1, s.3, s.4, s.5 | **eksik** — Standartta yok. |
| OY-B4 | Tartışılacak ifadeler tırnak içinde ya da harf/numara etiketli liste hâlinde verilir ve adlandırılır: I./II. Varsayım (yıl ile), A–Ç önermeleri, 1.–4. Çıkarım, öğrenci iddiaları, öğrenci hipotezi. Etiket kalın. Öğretmen modelinde kasıtlı yanlış önerme kullanılabilir (meb10 2/Ç, tırnaksız harf listesi). | meb9 s.8, s.11, s.13; meb10 s.4, s.11, s.13 | **uyuyor** — Standart Kural 5 (317), T01 kullanımı (336). |
| OY-B5 | İç içe alt bağlam: 2.1 ve 2.2 kendi bağlamı ve yönergesiyle (2.1.1, 2.2.1 …). | meb11 s.3, s.4 | **uyuyor** — Standart anatomi 296–298. |
| OY-B6 | Hesap sabitleri parantez içinde, tablonun ya da yönergenin hemen altında verilir ('(H: 1 g/mol, C: 12 g/mol; 1 mol = 6,02x10²³ tanecik)'). | meb10 s.11 (tablo altı), s.13 (yönerge altı) | **eksik** — Konu sorularında sab alanı var, OYSS sorularında yok. |
| OY-B7 | Soru kökü bağlamda olmayan veriye başvurmaz; tarih, kişi ve keşif bilgisi tutarlıdır. MEB hatası örnek alınmaz: meb9 1.3 'pH değerleri' der, görselde pH yok. Not: meb9 5. soru tablosu ('Bazı Orbitaller…') üç 3d, 6. soru diyagramı beş 3d gösterir; bu hata değil, iki soru arasında tutarsız görünen seçimdir — aynı sette kaçınılır. | meb9 s.1, s.2, s.10, s.13 | **uyuyor** — Standart Kural 3 (315, pH örneği) ve Kural 6 (318, 1913/1932 örneği). |

### OY-A · Alt madde

| Kod | Kural | Kanıt | Ferrum |
|---|---|---|---|
| OY-A1 | Numaralama: ana soru '1.', alt soru '1.1.' (kalın, noktayla biter), gerekirse '2.1.1.'; şıklar 'a) b) c) ç)' (Türk alfabesi). | meb9 s.1, s.3–5; meb10 s.10; meb11 s.3 | **aykırı** — Standart Etiket satırı 338 'alt_maddeler[{no, parcalar…}]' ister. Havuz verisi düz parcalar[{harf, gorev, puan}] (36 soru, 111 parça); X.Y düzeyi yok. |
| OY-A2 | Alt soru üç biçimde gelir: (i) numara başlığı + şıklar; (ii) ortak gövde cümlesi + şıklar; (iii) şıksız tek görev. Alt soruda ek bağlam düz yazılır, görev 'Buna göre …' ile kalın verilir. | meb9 s.1, s.2, s.3; meb10 s.3, s.11, s.13 | **eksik** — Biçim ayrımı tanımlı değil. |
| OY-A3 | Ana soru başına 2–5 alt soru; puanlanan alt soru sayısı 23 / 15 / 21; alt soru başına 0–4 şık. | meb9 s.16; meb10 s.14; meb11 s.12 (puanlama tabloları) | **uyuyor** — 'Sınır yok, en az 1' (274) ve sınav modunda 15–25 (330). Havuzda 2–4 parça. |
| OY-A4 | Alt sorular becerinin süreç adımlarını sırayla izler. KB3.2 (meb9 2): neden gerekçelendir → özetle → öneri/etki → gerekçelendir; program 9.1.2 a→ç sırasıyla örtüşür. FBAB4: önerme → sınama → tahmin → genel yargı. FBAB10: örüntü → genelleme → yeni duruma uygulama. | meb9 s.3–5, s.10–12, s.15 | **uyuyor** — Standart Kapsam 3 (283); havuzda sb alanı 36/36. |
| OY-A5 | Bilişsel sıra genel eğilim olarak basitten karmaşığa gider: belirle/yaz → açıkla/gerekçelendir → değerlendir/genelle. | meb9 s.7, s.12, s.13–14 | **uyuyor** — Görev türleri tablosu 'basitten karmaşığa' (Standart 301). |
| OY-A6 | MEB bazı alt maddelerde a/b'yi birlikte, bütüncül puanlar: meb10 6.1 ve 6.2 (5'er puan, TAM a+b; KISMİ 4/3/2 düzeyli). meb10 4.2 ise analitiktir (tepkime başına 2 puan). | meb10 s.20, s.21–22 | **uyuyor** — Standart Kural 2 (314) alt maddeler arası bağımsızlık ister; a/b içi bütüncül puanlamayı yasaklamaz. |

### OY-F · Görev fiilleri

| Kod | Kural | Kanıt | Ferrum |
|---|---|---|---|
| OY-F1 | Görev cümlesi 2. çoğul emir kipinde (-iniz/-ınız) biter ve kalın yazılır; bağlam metni normaldir. | meb9 s.1, s.10, s.13; meb10 s.3, s.11; meb11 s.3, s.5 | **eksik** — OYSS görev dizgisi tanımlı değil: YONERGE 17 'ks (kalın kök)' Sınıf1–4 konu soruları içindir; OYSS gorev metinlerinde kalın işareti 0/111; app.html'de OYSS görünümü yok. |
| OY-F2 | Bileşik görev yaygındır: bir maddede iki ana fiil ya da '-erek' zarf-fiili ('gerekçelendirerek açıklayınız'); meb10 1.2'de üç ana fiil (belirleyiniz, açıklayınız, çiziniz). | meb9 s.1, s.2, s.10, s.11; meb10 s.3, s.13; meb11 s.5 | **aykırı** — Standart Kural 1 (313) 'her parça tek görevli' MEB yapısıyla çelişiyor. Havuz da kendi kuralına uymuyor: yaklaşık 31/111 parçada ≥2 emir kalıbı (sayım sıfat-fiilleri de içerir). Planlanan 'parça başına en çok 2 fiil' denetimi meb10 1.2'yi de yakalar; uyarı düzeyinde olmalı. |
| OY-F3 | Görev, cevabın kapsamını ya da sayısını söyler ('iki güvenlik önlemi', 'tek cümleyle', 'üç adet önerme'). Kullanılacak veriyi belirtir ('n = 2 veya n = 3 orbitallerinin verileriyle'). İçerilecek öğeler parantezle ya da '•' listeyle verilebilir. | meb9 s.1, s.10; meb10 s.13; meb11 s.3 | **eksik** — Standartta karşılığı yok. |
| OY-F4 | Fiil sıklığı (§3): açıklayınız ve yazınız başta gelir, ardından belirleyiniz, gerekçelendiriniz, değerlendiriniz. | §3 (soru sayfalarında yeniden sayıldı) | **eksik** — Sıklık yönlendirmesi yok. Havuzda (geçiş sayısı) yazınız 54, açıklayınız 20, hesaplayınız 9; MEB'de görülmeyen seçiniz 2, ayırınız 4, sıralayınız 1. |
| OY-F5 | Fiil beceriye göre seçilir. FBAB4: önerme yazınız, destekleyiniz, tahminde bulununuz, yargıya varınız. FBAB6: problem cümlesi yazınız, değişkenleri yazınız, tasarlayınız, geliştiriniz. FBAB7: tasarlayınız. FBAB9: geliştiriniz, modelleyiniz. FBAB5: tanımlayınız. FBAB10: örüntü/model yazınız, gösteriniz. FBAB11: hipotez kurunuz, test ediniz. FBAB12: ölçüt oluşturunuz, kıyaslayınız, iddiayı değerlendiriniz. KB3.2: özetleyiniz, çözüm yazınız, sınama. | meb9 s.3–5, s.10, s.12; meb10 s.7, s.10, s.11; meb11 s.3, s.5, s.7, s.11 | **eksik** — Görev türleri tablosu (Standart 303–310) beceriye bağlı değil. |

### OY-P · Puanlama anahtarı

| Kod | Kural | Kanıt | Ferrum |
|---|---|---|---|
| OY-P1 | Hazırlık kitapçıklarında soru sayfasında puan yazmaz; puan yalnız puanlama tablosunda ve 'TAM PUAN (n PUAN)' başlığında görünür. OYSS sistem çıktısında her soru kutusunun sağ üstünde 'n Puan' yazar. İki kaynak farklıdır. | meb9 s.1, s.10, s.13, s.16; meb10 s.3, s.11, s.13, s.14; meb11 s.3, s.5, s.12; kilavuz s.14 | **belirsiz** — Standartta karar yok. |
| OY-P2 | Her alt soru için üç kalın blok yazılır: 'x.y. TAM PUAN (n PUAN)' altında tam cevap; 'KISMİ PUAN (a/b/c PUAN)' altında ölçütler ve her ölçüt sonunda kalın '(k puan)'; dereceli maddede başlık tek sayıdır: 'KISMİ PUAN (n PUAN)'; son olarak 'SIFIR PUAN'. Bu yapı 23 + 15 + 21 = 59 alt sorunun hepsinde var. | meb9 s.16–26; meb10 s.14–23; meb11 s.12–22 | **aykırı** — Standart bu yapıyı ister (puanlama bölümü 320–326). Havuzda hiçbir parça MEB biçiminde değil ('KISMİ PUAN (…)' iki noktasız): parantezli 38 (11-1, 11-4; 'KISMİ PUAN: (a/b PUAN)'), parantezsiz dağılım 27 + tek sayı 6 (10-5, 10-6), dağılım hiç yok 39 (9-3, 9-4). |
| OY-P3 | SIFIR PUAN cümlesi birebir aynıdır: 'Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır.' | meb9 23/23; meb10 15/15; meb11 21/21 | **aykırı** — Standart birebir ister (326). Havuzda birebir 33/111 (10-5 18, 10-6 15; 'SIFIR PUAN (0 PUAN):' önekiyle). 9-3/9-4: 'Yanlış, belirsiz ya da boş cevap 0 puandır.' (31) ve gerekçeli özel sıfırlar. 11-1/11-4: 'Yetersiz, yanlış ya da belirsiz …' (39) yakın ama birebir değil. |
| OY-P4 | Puanlama ağırlıkla analitiktir: dağılımın toplamı TAM PUAN'a eşittir, ölçüt başına 0,5–4 puan verilir, 0,5 kullanılabilir (meb9 '(0,5/0,5/0,5/0,5/0,5/0,5 PUAN)'; meb11 '(1/1/1/1/2)'). | meb9 s.17; meb10 s.19; meb11 s.13 | **uyuyor** — Analitik biçim (Standart 323). |
| OY-P5 | Dereceli/bütüncül kısmi puan: başlıkta tek sayı, altında azalan düzeyler (meb10 6.1/6.2 'KISMİ PUAN (5 PUAN)' 4/3/2; 7.1 '(4 PUAN)'; 1.2 olay başına düzey puanları). meb11 3.2 ve 6.3 seviye betimlemeli. meb9'da dereceli yok. | meb10 s.16, s.19, s.21–22, s.23; meb11 s.16, s.22 | **uyuyor** — Dereceli biçim (Standart 324). |
| OY-P6 | Kabul ve ret notları: 'Alternatif cevap:', 'Not: Aynı anlamı taşıyan bilimsel olarak doğru ifadeler kabul edilir.', 'Fazla gübreyle yeni deneme önerileri kabul edilmez.', '6 değişkenden 3 tanesinin yazılması yeterlidir.', 'Aşağıdaki örnekler alternatif cevaplardır, birbirine eklenmez.', 'Koşul puanı, araştırılabilir ilişki kurulmuşsa verilir.' | meb9 s.16, s.17, s.19; meb11 s.14, s.15, s.16 | **uyuyor** — Standart 321 (TAM/Alternatif), 325 (Yaratıcı/Örnek), 327 (Not). Havuzda seyrek: 'Alternatif' 2/111, 'kabul edilir' 5/111. |
| OY-P7 | Anahtar iki biçimde yazılır: (i) örnek öğrenci cevabı (bildirim cümlesi, kimi zaman 1. tekil kişi); (ii) gözlenebilir davranış ifadesi ('… belirtir'). İç alt başlıklar kullanılır ('Önerme:/Veri Kanıtı:'). Tablolu sorularda aynı tablo doldurulmuş olarak verilir. | meb9 s.16, s.21, s.22; meb10 s.14, s.15, s.17; meb11 s.12 | **eksik** — Standart yalnız 'örnek cevap metniyle' der (321); davranış ifadesi biçimi yok. |
| OY-P8 | OYSS sisteminde anahtar 'Sorunun Cevabı' alanına yazılır. Çıktıda 'Cevap Açıklaması:' ve 'Örnek Öğrenci Cevabı:' bölümleri bulunur. TAM/KISMİ/SIFIR kılavuzda GEÇMEZ. Anahtar ayrıca basılır, değerlendirme ona göre yapılır. | kilavuz s.11, s.12, s.13, s.14 | **belirsiz** — Ferrum biçimi MEB hazırlık kitapçığını izliyor; sistemin tek alanlarına (tek cevap, tek satır sayısı, tek puan) eşleme tanımlı değil. |
| OY-P9 | MEB anahtarlarındaki başlık–içerik tutarsızlıkları örnek alınmaz: meb10 1.2 olay başına düzey puanlarını dağılım gibi yazar ('2/1/3/1/2/1 PUAN'), altındaki 2,5/1,5 ara puanlar başlıkta yok; meb10 4.1 KISMİ'de 'E (1 puan)' (TAM'da D); meb10 5.3 'KISMİ (2/2 PUAN)' altında tek ölçüt; meb11 3.1/3.2/6.3 başlıklarıyla örnekler uyuşmuyor. | meb10 s.16, s.19, s.21; meb11 s.15, s.16, s.22 | **uyuyor** — Kontrol listesinde 'analitikte kısmi toplamı = tam puan' (Standart 345). |
| OY-P10 | Alt soru puanları: meb9 3–7, meb10 4–12, meb11 3–9. Ana soru puanları: meb9 10–19, meb10 8–20, meb11 13–22; toplamlar 100. Not: meb10 2. soru (8 puan) matematik ekranındaki Kolay alt sınırının (10) altındadır. | meb9 s.16; meb10 s.14; meb11 s.12 | **uyuyor** — Önerilen 3–12 (görev türleri tablosu, Standart 303–310). Havuzda parça puanı 3–10, ana soru 14–20. |

### OY-D · Dizgi ve cevap alanı

| Kod | Kural | Kanıt | Ferrum |
|---|---|---|---|
| OY-D1 | Hazırlık kitapçıklarında cevap alanı çizgisiz boş beyaz alandır; büyüklüğü göreve göre değişir. OYSS sisteminde 'Cevap Satır Sayısı' ayarlanır (örnek 3), zemin çizgili, çizgisiz ya da kareli olabilir. | meb9 s.1, s.13; meb10 s.11, s.13; kilavuz s.12, s.14 | **eksik** — OYSS sorularında cevap alanı anahtarı yok (0/36). (Standart satır atfı doğrulanmadı.) |
| OY-D2 | Yapılandırılmış cevapta başlıklı boş tablo verilir; ilk sütun (satır başlıkları) doludur. | meb9 s.2, s.15; meb10 s.3; meb11 s.2 | **eksik** — Standartta var (Kural 1 ve 4: 313, 316). Havuz verisinde boş tablo tanımı yok. |
| OY-D3 | Çizim: meb10'da cevap tablosunda 'Tanecik Modeli Gösterimi' hücresi çizim alanıdır, altında italik yönerge vardır. meb9 7.2b'de ayrı kutu yoktur. | meb10 s.3; meb9 s.15 | **uyuyor** — 'Çizim kutusu + açıklama' (Standart 310). |
| OY-D4 | Deney tasarımında 'Deney Süreci \| Cevabınız' tablosu, değişken görevinde etiketli satır başları ('Bağımlı değişken:'), ölçüt tablosunda noktalı başlıklar kullanılır. | meb11 s.2, s.4, s.6, s.10 | **uyuyor** — 'Tasarım / Problem çözme … başlıklı tablo' (Standart 309). |
| OY-D5 | Kalın yazılanlar: görev, şık harfi, alt soru numarası, 'Buna göre…' cümlesi, Tablo/Görsel etiketi. Bağlam metni normaldir. Parantez içi yönerge ve alıntı hipotezler çoğunlukla italiktir (meb10 s.3, s.11, s.13; meb11 s.3 varsayım); meb11'de görev içine gömülü alıntılar kalın-düzdür, parantez yönergesi düz olabilir. Altı çizili ifade görülmedi. | meb9 s.1, s.10; meb10 s.3, s.11, s.13; meb11 s.3, s.5 | **belirsiz** — OYSS kartının dizgisi Ferrum'da yok. |
| OY-D6 | Tablo başlığı üstte, sola yaslı: '**Tablo:** …'. Görsel başlığı altta, ortalı: '**Görsel:** …'. Birden çok tablo varsa 'Tablo 1', 'Tablo 2'. meb11 4. soru tablosu başlıksız. | meb9 s.1, s.6, s.10, s.13; meb10 s.11; meb11 s.3 | **uyuyor** — 'Tablo: …' biçimi uyuyor (Standart 516); 'Görsel altta ortalı' standartta yok. |
| OY-D7 | Tablo başlık satırı renkli zemin üzerinde beyaz kalın yazıdır: meb9 bordo, meb10 koyu mavi (satır etiketleri yeşil-turkuaz), meb11 zeytin yeşili. | meb9 s.10; meb10 s.3, s.11, s.13; meb11 s.3, s.5 | **belirsiz** — OYSS renk tanımı yok. |
| OY-D8 | Ana soru çoğunlukla yeni sayfada başlar (meb9 7/7, meb10 7/7; meb11 3 istisna, meb11 2'nin ayrı gövdesi yok). OYSS kâğıt başlığı: MEB logosu; yıl, dönem, sınav, ders, okul; 'SABAH OTURUMU'; 'Toplam Puan' kutusu; Adı ve Soyadı / Sınıfı-Şubesi / Öğrenci Numarası. | meb9; meb10; meb11 s.5; kilavuz s.14 | **eksik** — OYSS sayfa/kâğıt dizgisi yok. |
| OY-D9 | Kimyasal gösterim: üst/alt simge (1s², ₁₃Al), hâl sembolleri (suda), (k), (g), (s), '→' oku, ondalık virgül. | meb9 s.15; meb10 s.11, s.13, s.20 | **uyuyor** — YONERGE yazım kuralları; Kural 6 (318) bilimsel gösterim (MEB'in '6,02x10²³' yazımından daha katı). |

### OY-T · ÖÇ–beceri ve puan tabloları

| Kod | Kural | Kanıt | Ferrum |
|---|---|---|---|
| OY-T1 | ÖÇ–Soru–Beceri tablosunun sütunları: SORU NO \| ÖĞRENME ÇIKTISI ('KİM.9.1.x.' + tam ifade) \| BECERİLER ('FBAB8. Bilimsel Çıkarım Yapma Becerisi'). Her ana soruya tek ÖÇ ve tek beceri atanır. | meb9 s.16; meb10 s.14; meb11 s.12 | **uyuyor** — Standart Kapsam 1 (281); sınav modu tablosu (331). |
| OY-T2 | Aynı ÖÇ iki soruda kullanılabilir (meb9: 9.1.3, 9.1.4; meb10: 10.1.3, 10.1.5; meb11: 11.1.2; kılavuz ekranında MAT.9.1.1 iki satırda). | meb9 s.16; meb10 s.14; meb11 s.12; kilavuz s.11 | **uyuyor** — Standart Kapsam 2 (282). |
| OY-T3 | Beceri FBAB ya da KB olabilir (meb9 2: KB3.2 Problem Çözme; meb11 5: KB2.11 Gözleme Dayalı Tahmin Etme). | meb9 s.16; meb11 s.12 | **aykırı** — Standart 'bir alan becerisine (FBAB)' der (281). Havuzda KB kullanılıyor (10-6 KB2.17/KB3.2, 11-4 KB2.7/KB3.1). 11-1 sorular 4 ve 6'da KİM.11.1.4 → FBAB4, MEB ise KB2.11. fbab değeri 9-3/9-4'te yalnız kod, diğerlerinde 'kod ad'. |
| OY-T4 | Puanlama Tablosu bir ya da iki blokludur (meb10 tek blok): ana soru birleşik hücre, altında alt soru numaraları, en altta italik puanlar ve TOPLAM 100. İç içe bağlamda üç başlık düzeyi kullanılır (meb11 2 → 2.1/2.2 → 2.1.1…). | meb9 s.16; meb10 s.14; meb11 s.12 | **uyuyor** — Standart 332. Havuz uygulamasında gösterimi yok. |
| OY-T5 | Puanlar e-Okul'a ana soru bazında ve soru sırasıyla girilir (ekran: 1.(20) 2.(10) … Toplam (100)); raporlar ÖÇ bazında üretilir. Girmeyene 'G', kopyaya 'K' yazılır. | kilavuz s.6 d, e; s.15 n, o | **eksik** — ÖÇ bazlı sonuç/analiz şablonu yok. |
| OY-T6 | Ana soru sayısı 7 / 7 / 6; ÖÇ sayısı 5 / 5 / 5. Beceri puanları: meb9 FBAB8 39, FBAB4 31, KB3.2 19, FBAB10 11. meb10 FBAB1 54, FBAB11 24, FBAB5 14, FBAB9 8. meb11 FBAB6 41, FBAB7 16, FBAB12 16, KB2.11 14, FBAB10 13. | meb9 s.16; meb10 s.14; meb11 s.12 | **uyuyor** — 6–7 ana soru; havuz denemeleri 6 × 6 soru. |

## 3. Görev fiili sıklıkları (MEB örnekleri)

Sayım yöntemi: meb9 ve meb10 bağımsız fiil geçişleriyle sayıldı (55 ve 35 geçiş). meb11'de açıklayınız, yazınız, gerekçelendiriniz ve destekleyiniz için tüm geçişler, diğer fiiller için ana fiil kullanıldı.

| Fiil | meb9 | meb10 | meb11 | Toplam |
|---|---|---|---|---|
| açıklayınız | 13 | 10 | 6 | 29 |
| yazınız | 13 | 3 | 9 | 25 |
| belirleyiniz | 5 | 7 | 0 | 12 |
| gerekçelendiriniz | 6 | 2 | 2 | 10 |
| değerlendiriniz | 4 | 1 | 2 | 7 |
| karşılaştırınız | 3 | 0 | 2 | 5 |
| destekleyiniz | 2 | 0 | 2 | 4 |
| oluşturunuz | 1 | 0 | 2 | 3 |
| geliştiriniz | 0 | 1 | 2 | 3 |
| test ediniz | 0 | 3 | 0 | 3 |
| tasarlayınız | 0 | 0 | 3 | 3 |
| belirtiniz | 2 | 0 | 0 | 2 |
| özetleyiniz | 2 | 0 | 0 | 2 |
| inceleyiniz | 0 | 2 | 0 | 2 |
| hesaplayınız | 0 | 1 | 1 | 2 |
| gösteriniz | 1 | 0 | 1 | 2 |
| ilişkilendiriniz, tahminde bulununuz, yargıya varınız | 1'er | – | – | 3 |
| çiziniz, doldurunuz, modelleyiniz, tanımlayınız, kurunuz | – | 1'er | – | 5 |
| sorgulayınız, kıyaslayınız | – | – | 1'er | 2 |

Ferrum havuzu karşılaştırması (36 OYSS sorusu, 111 parça; emir fiili geçiş sayısı, parça sayısı değil): yazınız 54, açıklayınız 20, hesaplayınız 9, belirtiniz 6, değerlendiriniz 5, sınıflandırınız 4, ayırınız 4, çiziniz 3, öneriniz 3, karşılaştırınız 3, gerekçelendiriniz 3, belirleyiniz 2, seçiniz 2, düzeltiniz 2. Havuzda "yazınız" baskın; MEB'de görülmeyen seçiniz 2, ayırınız 4, sıralayınız 1 var; MEB'de sık olan belirleyiniz, gerekçelendiriniz, destekleyiniz, test ediniz, tasarlayınız az ya da hiç yok.

## 4. Puan dağılımları

| Kitapçık | Ana soru puanları | Alt soru puanları | Puanlama türü |
|---|---|---|---|
| meb9 | 10 / 19 / 15 / 14 / 18 / 13 / 11 | 1.1=4 1.2=3 1.3=3 · 2.1=4 2.2=3 2.3=4 2.4=4 2.5=4 · 3.1=4 3.2=6 3.3=5 · 4.1=4 4.2=4 4.3=6 · 5.1=4 5.2=5 5.3=5 5.4=4 · 6.1=3 6.2=6 6.3=4 · 7.1=4 7.2=7 | 23/23 analitik |
| meb10 | 16 / 8 / 18 / 20 / 14 / 10 / 14 | 1.1=6 1.2=10 · 2.1=4 2.2=4 · 3.1=6 3.2=12 · 4.1=10 4.2=10 · 5.1=4 5.2=6 5.3=4 · 6.1=5 6.2=5 · 7.1=8 7.2=6 | 9 analitik, 5 dereceli, 2 bileşen sayısına göre (1.2, 3.2) |
| meb11 | 16 / 19 / 22 / 13 / 14 / 16 | 1.1=9 1.2=7 · 2.1.1=4 2.1.2=3 2.2.1=5 2.2.2=4 2.2.3=3 · 3.1=3 3.2=4 3.3=5 3.4=6 3.5=4 · 4.1=9 4.2=4 · 5.1=3 5.2=3 5.3=4 5.4=4 · 6.1=6 6.2=4 6.3=6 | ağırlıkla analitik; 3.2 ve 6.3 dereceli; 3.1 alternatif örnek puanlı |
| Ferrum havuzu (6 deneme) | 14–20 | 3–10 (4: 40, 6: 35, 5: 16, 8: 7, 7: 4, 9: 3, 10: 3, 3: 3) | serbest metin; KISMİ dağılımı: parantezli 38, parantezsiz 27 + tek sayı 6, yok 39; MEB biçiminde 0/111 |

Kılavuz ekranı (yalnız 9. sınıf matematik senaryo 02, 6 soru): K2, O3, Z1; puan aralığı Kolay 10–15, Orta 15–20, Zor 20–25 (s.11, s.13). Kimya dağılımı ve aralığı görülmedi; genel kural değildir. meb10 2. soru (8 puan) bu aralığın dışında kalırdı.

## 5. MEB örnek envanteri

| Kitapçık | No | ÖÇ | Beceri | Puan | Bağlam | Cevap alanı |
|---|---|---|---|---|---|---|
| meb9 | 1 | KİM.9.1.1 | FBAB8 | 10 | ev temizlik ürünleri, etiket görseli | boş alan + 1.2 boş tablo |
| meb9 | 2 | KİM.9.1.2 | KB3.2 | 19 | deterjan/gübre aşırı kullanım tablosu | boş alan |
| meb9 | 3 | KİM.9.1.3 | FBAB8 | 15 | Dalton–Thomson–Rutherford, Tablo 1–2 | boş alan |
| meb9 | 4 | KİM.9.1.3 | FBAB8 | 14 | Cl-35/37, I./II. Varsayım, tanecik veri seti | boş alan |
| meb9 | 5 | KİM.9.1.4 | FBAB4 | 18 | simülasyon bağıl enerji tablosu, A/B önermesi, 4 çıkarım | boş alan |
| meb9 | 6 | KİM.9.1.4 | FBAB4 | 13 | bağıl enerji diyagramı, 4 öğrenci iddiası | boş alan |
| meb9 | 7 | KİM.9.1.5 | FBAB10 | 11 | 3p orbital şemaları tablosu | boş alan + 7.2a boş tablo |
| meb10 | 1 | KİM.10.1.1 | FBAB1 | 16 | mayalanma, paslanma, AgCl çökelmesi | boş tablo + çizim hücresi |
| meb10 | 2 | KİM.10.1.2 | FBAB9 | 8 | öğretmen modeli A–Ç (Ç kasıtlı yanlış), tanecik görselleri | boş tablo + boş alan |
| meb10 | 3 | KİM.10.1.3 | FBAB1 | 18 | üç deney fotoğrafı ve denklemleri | boş tablo + çizim hücresi |
| meb10 | 4 | KİM.10.1.3 | FBAB1 | 20 | beher içi iyon çizimleri A–D | boş alan |
| meb10 | 5 | KİM.10.1.4 | FBAB5 | 14 | vida/somun/pul tartımı, "1 paket" | boş alan |
| meb10 | 6 | KİM.10.1.5 | FBAB11 | 10 | kamp ocağı yakıtları, sanal laboratuvar | boş alan |
| meb10 | 7 | KİM.10.1.5 | FBAB11 | 14 | NH₃ nicelik tablosu, öğrenci hipotezi | boş alan |
| meb11 | 1 | KİM.11.1.1 | FBAB7 | 16 | buz erimesi ve nötralleşme sıcaklık tablosu | deney planı tablosu + a/b/c alanları |
| meb11 | 2 | KİM.11.1.2 | FBAB6 | 19 | yanma ısıları; P/R besin kalorimetresi | etiketli satırlar + plan tablosu |
| meb11 | 3 | KİM.11.1.2 | FBAB6 | 22 | X/Y yakıtları (kurgu veri notu) | boş alan + plan tablosu |
| meb11 | 4 | KİM.11.1.3 | FBAB10 | 13 | K/O/ΔH tablosu (başlıksız) | boş alan |
| meb11 | 5 | KİM.11.1.4 | KB2.11 | 14 | alevsiz ısıtma kiti, ΔH°f tablosu | boş alan |
| meb11 | 6 | KİM.11.1.5 | FBAB12 | 16 | CO+NO₂ çarpışma simülasyonu | ölçüt tablosu + boş alan |

## 6. Ferrum farkları (özet)

1. **Numaralama (OY-A1, aykırı):** Havuz düz a/b/c parça kullanıyor, MEB X.Y. ve altında a/b kullanıyor. Standart MEB'i izliyor, veri izlemiyor.
2. **Tek görev kuralı (OY-F2, aykırı):** MEB'de bileşik görev olağan (meb10 1.2'de üç ana fiil). Ferrum Kural 1 (313) bunu yasaklıyor, havuz yine de yaklaşık 31/111 parçada bileşik görev kullanıyor. Öneri: "parça başına 2'den çok ana fiil uyarı verir (hata değil); çok görevli maddede cevap alanı başlıklı tabloyla bölünür".
3. **Anahtar biçimi (OY-P2, OY-P3, aykırı):** MEB biçiminde KISMİ başlığı 0/111 (parantezli 38 iki noktalı, parantezsiz 27 + tek sayı 6, yok 39). SIFIR cümlesi birebir 33/111 (önekli); 11-1/11-4'te 39 parça yakın ama birebir değil; 9-3/9-4'te 39 parça farklı.
4. **Beceri (OY-T3, aykırı):** Standart yalnız FBAB diyor, MEB KB de kullanıyor. 11.1.4 eşlemesi MEB'den farklı (FBAB4 / KB2.11). `fbab` değerinin biçimi tutarsız.
5. **Eksik alanlar:** yönerge ("Buna göre…"), cevap alanı tanımı, güçlük (`zr`), sabitler (`sab`), kaynak etiketi (`kaynak`: 0/36, KE1 aykırı), varsayım/kurgu veri notu.
6. **Kapsam (OY-C11):** OYSS denemeleri bölüm bazlı, MEB 1. yazılısı ilk 5 ÖÇ'yü kapsıyor. Yazılı seti için ayrı kapsam tanımı gerekli.
7. **Süre (OY-C8):** `sure: 40` yalnız iç kaynağa (YONERGE 37) dayanıyor; kılavuzda süre yok.
8. **Gösterim:** `app.html` içinde "oyss" geçmiyor (0 eşleşme). `derle.py` yalnız `taslak/konu` ve `denemeler.json` okuyor; `deneme.json → oyss` havuz sayfasına girmiyor. Yalnız `taslak/denetle.py` 75–78 OYSS'yi denetliyor (toplam 100, puanlama harfleri eşleşmesi).
9. **Kaynak gösterimi (OY-C3, belirsiz):** "kısa cevaplı / ÇS kullanılmaz" kılavuza dayandırılmış ama kılavuzda yok.
10. **Zümre taahhüdü (OY-C9, eksik):** Kılavuz zümre sorusunun YZ'den kopyalanmadığını, komisyonca hazırlandığını ve MEB dışında kullanılmayacağını taahhüt ettiriyor. Ferrum soruları zümre sorusu olarak sunulmamalı; uyarı/alan yok.
11. **OYSS görev dizgisi (OY-F1, eksik):** Kalın görev kuralı yalnız Sınıf1–4 için (`ks`); OYSS `gorev` metninde kalın 0/111.
12. **9-3-4/sorular.json:** OYSS sorusu yok. Yalnız id 406'nın `not` alanı "9-3 OYSS hazırlığındaki 4. soruyla aynı fikir; aynı teste koyma." diyor (87 soru; Sınıf1 60, Sınıf3 18, Sınıf2 5, Sınıf4 4).

### Havuzdaki mevcut OYSS (deneme.json → oyss)

| Deneme | id | Ana soru | Parça | ÖÇ |
|---|---|---|---|---|
| 9-3 | 9-3-oyss-1 | 6 | 21 | 9.2.1–9.2.6 (birer) |
| 9-4 | 9-4-oyss-1 | 6 | 18 | 9.2.7, 9.2.8, 9.2.9, 9.2.10, 9.2.12, 9.2.13 |
| 10-5 | 10-5-oyss-1 | 6 | 18 | 10.2.1, 10.2.2, 10.2.5, 10.2.6, 10.2.7, 10.2.8 |
| 10-6 | 10-6-oyss-1 | 6 | 15 | 10.3.1 ×2, 10.3.2 ×4 |
| 11-1 | 11-1-oyss-1 | 6 | 19 | 11.1.1, 11.1.2 ×2, 11.1.3, 11.1.4 ×2 |
| 11-4 | 11-4-oyss-1 | 6 | 20 | 11.2.6, 11.2.7, 11.2.8, 11.2.9, 11.2.11, 11.2.12 |
| **Toplam** | | **36** | **111** | 30 farklı ÖÇ |

Soru alanları: `no, kaz, sb, fbab, sinif ("Sınıf5"), on, tb? (23), gr? (3), parcalar[{harf, gorev, puan}], puanlama[{harf, tam, kismi, sifir}]`. Deneme alanları: `id, ad, sure, sorular`.

## 7. OYSS havuzu planı

Makine okunur sürüm: `oyss_plan.json`. Plan denetçi bulgularıyla güncellendi; **kullanıcıyla netleşecek** maddeler §7.8'de.

### 7.1 Hedef

- **Asgari hedef (doğrulandı):** 69 ÖÇ (9: 23, 10: 21, 11: 25); her ÖÇ'ye 2 ana soru, süreç bileşeni ≥5 olan 18 ÖÇ'ye 3 → **156** ana soru. Mevcut 36 sorudan göç sonrası sayılan 35 (10.3.2'de 4 > 3) → yazılacak **121**.
- **Genişletilmiş hedef (öneri, onay bekler):** her ÖÇ'ye güçlük başına bir sürüm (K/O/Z) için en az 3; bileşen ≥5 ya da 1. yazılı kapsamındaki ÖÇ'ye 4 (iki oturum için farklı set + değiştirme yedeği, kilavuz s.6 f, s.5 ğ, s.12); MEB'in iki soruda kullandığı 5 ÖÇ'ye (9.1.3, 9.1.4, 10.1.3, 10.1.5, 11.1.2) 5 → **243** ana soru; göç sonrası yazılacak **207**. 1. yazılı ÖÇ'leri (15) için 65 soru.
- Gerçekçilik: asgari hedefte 121 soru × 3–4 alt soru ≈ 400 rubrik; genişletilmişte ≈ 700. İş sırası ve kapsam kullanıcıyla netleşmeli.
- Güçlük: OYSS güçlüğü ÖÇ satırı başına seçilir (s.11). Her sorunun `zr` alanı zorunlu. Puan aralığı (K 10–15, O 15–20, Z 20–25) yalnız matematikte görüldü; kimyada **uyarı** olarak gösterilir, hata sayılmaz.

### 7.2 Öncelik ve tarih

OYSS 26 Ekim 2026'da açıldı (s.5 b); bugün 13 Aralık 2026. Kimya 1. yazılısının tarihi kaynaklarda yok; 1. yazılı geçmiş olabilir. İki seçenek, kullanıcıya sorulacak: (a) 1. yazılı ÖÇ'leri (9.1.1–9.1.5, 10.1.1–10.1.5, 11.1.1–11.1.5) önce; (b) sıradaki yazılının kapsamı önce (ör. 9.1.6–9.1.8, 10.1.6+, 11.1.6+). Sıradaki yazılı kapsamı kaynaklarda yok; seçim gözlem/varsayım olarak etiketlenir.

### 7.3 ÖÇ listesi

Bileşen = `Kimya_Ogrenme_Ciktilari.md` süreç bileşeni sayısı (18 ÖÇ ≥5, yeniden sayıldı). Grup = `taslak/konu/*/gorev.json` bölüm kodu. Mevcut = eski deneme.json sorusu (göç edilene kadar hedefe sayılmaz).

| Grup | ÖÇ | Bileşen | 1. yazılı | Asgari | Genişletilmiş | Mevcut | Eksik (asgari) | Eksik (geniş) |
|---|---|---|---|---|---|---|---|---|
| 9-1 | KİM.9.1.1 | 3 | evet | 2 | 4 | 0 | 2 | 4 |
| 9-1 | KİM.9.1.2 | 5 | evet | 3 | 4 | 0 | 3 | 4 |
| 9-2 | KİM.9.1.3 | 3 | evet (MEB 2 soru) | 2 | 5 | 0 | 2 | 5 |
| 9-2 | KİM.9.1.4 | 4 | evet (MEB 2 soru) | 2 | 5 | 0 | 2 | 5 |
| 9-2 | KİM.9.1.5 | 2 | evet | 2 | 4 | 0 | 2 | 4 |
| 9-2 | KİM.9.1.6 | 2 |  | 2 | 3 | 0 | 2 | 3 |
| 9-2 | KİM.9.1.7 | 2 |  | 2 | 3 | 0 | 2 | 3 |
| 9-2 | KİM.9.1.8 | 2 |  | 2 | 3 | 0 | 2 | 3 |
| 9-3 | KİM.9.2.1 | 2 |  | 2 | 3 | 1 | 1 | 2 |
| 9-3 | KİM.9.2.2 | 5 |  | 3 | 4 | 1 | 2 | 3 |
| 9-3 | KİM.9.2.3 | 5 |  | 3 | 4 | 1 | 2 | 3 |
| 9-3 | KİM.9.2.4 | 5 |  | 3 | 4 | 1 | 2 | 3 |
| 9-3 | KİM.9.2.5 | 4 |  | 2 | 3 | 1 | 1 | 2 |
| 9-3 | KİM.9.2.6 | 3 |  | 2 | 3 | 1 | 1 | 2 |
| 9-4 | KİM.9.2.7 | 4 |  | 2 | 3 | 1 | 1 | 2 |
| 9-4 | KİM.9.2.8 | 3 |  | 2 | 3 | 1 | 1 | 2 |
| 9-4 | KİM.9.2.9 | 5 |  | 3 | 4 | 1 | 2 | 3 |
| 9-4 | KİM.9.2.10 | 3 |  | 2 | 3 | 1 | 1 | 2 |
| 9-4 | KİM.9.2.11 | 3 |  | 2 | 3 | 0 | 2 | 3 |
| 9-4 | KİM.9.2.12 | 3 |  | 2 | 3 | 1 | 1 | 2 |
| 9-4 | KİM.9.2.13 | 6 |  | 3 | 4 | 1 | 2 | 3 |
| 9-5 | KİM.9.3.1 | 2 |  | 2 | 3 | 0 | 2 | 3 |
| 9-5 | KİM.9.3.2 | 5 |  | 3 | 4 | 0 | 3 | 4 |
| 10-1 | KİM.10.1.1 | 3 | evet | 2 | 4 | 0 | 2 | 4 |
| 10-1 | KİM.10.1.2 | 2 | evet | 2 | 4 | 0 | 2 | 4 |
| 10-1 | KİM.10.1.3 | 3 | evet (MEB 2 soru) | 2 | 5 | 0 | 2 | 5 |
| 10-2 | KİM.10.1.4 | 3 | evet | 2 | 4 | 0 | 2 | 4 |
| 10-2 | KİM.10.1.5 | 2 | evet (MEB 2 soru) | 2 | 5 | 0 | 2 | 5 |
| 10-3 | KİM.10.1.6 | 4 |  | 2 | 3 | 0 | 2 | 3 |
| 10-3 | KİM.10.1.7 | 3 |  | 2 | 3 | 0 | 2 | 3 |
| 10-4 | KİM.10.1.8 | 3 |  | 2 | 3 | 0 | 2 | 3 |
| 10-4 | KİM.10.1.9 | 6 |  | 3 | 4 | 0 | 3 | 4 |
| 10-4 | KİM.10.1.10 | 2 |  | 2 | 3 | 0 | 2 | 3 |
| 10-4 | KİM.10.1.11 | 2 |  | 2 | 3 | 0 | 2 | 3 |
| 10-5 | KİM.10.2.1 | 2 |  | 2 | 3 | 1 | 1 | 2 |
| 10-5 | KİM.10.2.2 | 3 |  | 2 | 3 | 1 | 1 | 2 |
| 10-5 | KİM.10.2.3 | 4 |  | 2 | 3 | 0 | 2 | 3 |
| 10-5 | KİM.10.2.4 | 3 |  | 2 | 3 | 0 | 2 | 3 |
| 10-5 | KİM.10.2.5 | 3 |  | 2 | 3 | 1 | 1 | 2 |
| 10-5 | KİM.10.2.6 | 4 |  | 2 | 3 | 1 | 1 | 2 |
| 10-5 | KİM.10.2.7 | 2 |  | 2 | 3 | 1 | 1 | 2 |
| 10-5 | KİM.10.2.8 | 5 |  | 3 | 4 | 1 | 2 | 3 |
| 10-6 | KİM.10.3.1 | 4 |  | 2 | 3 | 2 | 0 | 1 |
| 10-6 | KİM.10.3.2 | 5 |  | 3 | 4 | 4 | 0 | 0 |
| 11-1 | KİM.11.1.1 | 2 | evet | 2 | 4 | 1 | 1 | 3 |
| 11-1 | KİM.11.1.2 | 5 | evet (MEB 2 soru) | 3 | 5 | 2 | 1 | 3 |
| 11-1 | KİM.11.1.3 | 2 | evet | 2 | 4 | 1 | 1 | 3 |
| 11-1 | KİM.11.1.4 | 4 | evet | 2 | 4 | 2 | 0 | 2 |
| 11-2 | KİM.11.1.5 | 3 | evet | 2 | 4 | 0 | 2 | 4 |
| 11-2 | KİM.11.1.6 | 4 |  | 2 | 3 | 0 | 2 | 3 |
| 11-2 | KİM.11.1.7 | 6 |  | 3 | 4 | 0 | 3 | 4 |
| 11-2 | KİM.11.1.8 | 4 |  | 2 | 3 | 0 | 2 | 3 |
| 11-3 | KİM.11.2.1 | 3 |  | 2 | 3 | 0 | 2 | 3 |
| 11-3 | KİM.11.2.2 | 5 |  | 3 | 4 | 0 | 3 | 4 |
| 11-3 | KİM.11.2.3 | 2 |  | 2 | 3 | 0 | 2 | 3 |
| 11-3 | KİM.11.2.4 | 4 |  | 2 | 3 | 0 | 2 | 3 |
| 11-3 | KİM.11.2.5 | 6 |  | 3 | 4 | 0 | 3 | 4 |
| 11-4 | KİM.11.2.6 | 3 |  | 2 | 3 | 1 | 1 | 2 |
| 11-4 | KİM.11.2.7 | 3 |  | 2 | 3 | 1 | 1 | 2 |
| 11-4 | KİM.11.2.8 | 6 |  | 3 | 4 | 1 | 2 | 3 |
| 11-4 | KİM.11.2.9 | 3 |  | 2 | 3 | 1 | 1 | 2 |
| 11-4 | KİM.11.2.10 | 3 |  | 2 | 3 | 0 | 2 | 3 |
| 11-4 | KİM.11.2.11 | 2 |  | 2 | 3 | 1 | 1 | 2 |
| 11-4 | KİM.11.2.12 | 6 |  | 3 | 4 | 1 | 2 | 3 |
| 11-5 | KİM.11.2.13 | 2 |  | 2 | 3 | 0 | 2 | 3 |
| 11-5 | KİM.11.2.14 | 3 |  | 2 | 3 | 0 | 2 | 3 |
| 11-6 | KİM.11.3.1 | 5 |  | 3 | 4 | 0 | 3 | 4 |
| 11-6 | KİM.11.3.2 | 3 |  | 2 | 3 | 0 | 2 | 3 |
| 11-6 | KİM.11.3.3 | 5 |  | 3 | 4 | 0 | 3 | 4 |

| Grup | ÖÇ | Asgari | Genişletilmiş | Mevcut | Eksik (asgari) | Eksik (geniş) |
|---|---|---|---|---|---|---|
| 9-1 | 2 | 5 | 8 | 0 | 5 | 8 |
| 9-2 | 6 | 12 | 23 | 0 | 12 | 23 |
| 9-3 | 6 | 15 | 21 | 6 | 9 | 15 |
| 9-4 | 7 | 16 | 23 | 6 | 10 | 17 |
| 9-5 | 2 | 5 | 7 | 0 | 5 | 7 |
| 10-1 | 3 | 6 | 13 | 0 | 6 | 13 |
| 10-2 | 2 | 4 | 9 | 0 | 4 | 9 |
| 10-3 | 2 | 4 | 6 | 0 | 4 | 6 |
| 10-4 | 4 | 9 | 13 | 0 | 9 | 13 |
| 10-5 | 8 | 17 | 25 | 6 | 11 | 19 |
| 10-6 | 2 | 5 | 7 | 6 | 0 | 1 |
| 11-1 | 4 | 9 | 17 | 6 | 3 | 11 |
| 11-2 | 4 | 9 | 14 | 0 | 9 | 14 |
| 11-3 | 5 | 12 | 17 | 0 | 12 | 17 |
| 11-4 | 7 | 16 | 23 | 6 | 10 | 17 |
| 11-5 | 2 | 4 | 6 | 0 | 4 | 6 |
| 11-6 | 3 | 8 | 11 | 0 | 8 | 11 |
| **Toplam** | **69** | **156** | **243** | **36** | **121** | **207** |

### 7.4 Dosya düzeni

```
soru-havuzu/taslak/oyss/
  YONERGE.md                               ← OY-* kurallarının üretim özeti
  <grup>/oyss.json                         ← ör. 9-2/oyss.json: {"grup":"9-2","sorular":[…]}
  goc/<deneme>.json                        ← eski 36 sorunun yeni biçime göçü (ör. goc/9-3.json)
  yazili/<sinif>-<donem>-<yazili>.json     ← ör. 9-1-1.json: {"id","ad","soru_sayisi","oc":[…],"oc_dayanak":"gozlem","zumre_yuva":2,"oturumlar":{"sabah":[…],"ogle":[…]},"yedek":[…]}
```

- **Eski 36 soru:** `taslak/<grup>/deneme.json → oyss` dosyaları değişmez (denemeler bozulmaz). Göç edilmiş kopya `goc/` altında `"kaynak_deneme": "9-3-oyss-1"` ile tutulur; `zr`, `yonerge`, `parcalar.no`, MEB biçimli `kismi`/`sifir` eklenir. Göç edilmemiş eski soru `"eski": true` sayılır: yeni `denetle.py` kurallarından muaftır ve hedefe sayılmaz (SIFIR birebir yalnız 33/111, MEB biçiminde KISMİ 0/111 olduğundan aksi hâlde hepsi hata verir).
- **Kimlik:** OYSS `id`'si tüm gruplarda **genel tekil**dir: 2001'den başlar (konu id'leri 101–792 gruplar arasında tekrar eder; OYSS'de tekrar yasak). Göç kopyaları da bu aralıktan id alır.
- **Yazılı dosyası:** `oc` listesi resmî kimya senaryosu değildir; `"oc_dayanak": "gozlem"` (hazırlık kitapçığı, OY-C11) ya da `"varsayim"` yazılır (YONERGE 37: resmî senaryo iddia edilmez). `soru_sayisi` senaryodan parametre alır (6–9; kilavuz s.10).

### 7.5 Alanlar

Mevcut biçimle uyumlu, eklemeli. Mevcut alanlar aynen kalır.

```
{
  "id": 2001, "no": 1,
  "kaz": "KİM.9.1.4", "sb": "a, b, c, ç",
  "fbab": "FBAB4",                           // yalnız kod (FBAB ya da KB); ÖÇ–beceri tablosuyla eşleşmeli
  "sinif": "Sınıf5", "zr": "Kolay|Orta|Zor", // zorunlu (OY-C6)
  "kullanim": "hazirlik", "zumre_uygun": false,   // OY-C9: YZ destekli sorular zümre sorusu olarak sunulmaz
  "kaynak": "Program KİM.9.1.4 b · … — dayanak",  // KE; OGM materyaline benzerlikte "OGM Materyal · … — esinlenme" ve metin kopyalanmaz
  "on": "…", "tb"/"gr"/"gs": {…}, "sab": "(…)", "varsayim": "…",   // OY-B3, OY-B6
  "yonerge": "Buna göre 1.1, 1.2 ve 1.3’te yer alan soruları cevaplayınız.",   // OY-B1
  "parcalar": [ {"no": "1.1", "harf": "a", "gorev": "…", "puan": 2,
                 "cevap": {"tur": "bos|tablo|cizim|etiketli", "satir": 4, "tb": {…}} } ],
  "puanlama": [ {"no": "1.1", "harf": "a", "tur": "analitik|dereceli",
                 "tam": "TAM PUAN (2 PUAN) …", "alternatif": "…",
                 "kismi": "KISMİ PUAN (1/1 PUAN) … (1 puan) …",   // dereceli: "KISMİ PUAN (5 PUAN)" + düzeyler
                 "sifir": "SIFIR PUAN Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır.",
                 "not": "…" } ],
  "oyss_sistem": { "puan": 14, "cevap_satir": 12, "cevap": "…", "ornek_ogrenci_cevabi": "…" },   // türetilir
  "aile": "9-1-4-onerme-sinama", "eski": false, "kaynak_deneme": null
}
```

- `parcalar.no` yoksa eski davranış: düz a/b/c.
- **Sistem eşlemesi (OY-P8, OY-T5):** OYSS'de soru başına tek puan, tek cevap, tek satır sayısı ve tek güçlük vardır. `oyss_sistem` derlemede türetilir: `puan` = parça puanları toplamı (e-Okul girişi ana soru başına); `cevap_satir` = parça `cevap.satir` toplamı; `cevap` = X.Y sırasıyla TAM blokları + KISMİ ölçütleri tek metinde ("Cevap Açıklaması"); `ornek_ogrenci_cevabi` = TAM örnek cevaplar. TAM/KISMİ/SIFIR blokları ayrıca basılı anahtarda kalır.

### 7.6 Denetim (denetle.py eklemeleri)

| Kural | Düzey | Not |
|---|---|---|
| Yazılı toplamı 100 | hata | mevcut (76) |
| `zr`, `kaynak`, `yonerge` dolu | hata | `eski: true` muaf |
| `yonerge` alt soru numaralarıyla tutarlı | hata | meb10 6 '6.1.' kusuru örnek alınmaz |
| SIFIR cümlesi birebir | hata | eski muaf |
| KISMİ başlığı | hata | analitik: `KISMİ PUAN (a/b/… PUAN)`, toplam = TAM; dereceli: `KISMİ PUAN (n PUAN)`, n < TAM; toplam denetimi yalnız `tur: analitik` |
| Parça başına >2 ana fiil | uyarı | meb10 1.2 üç fiilli |
| `fbab` ↔ ÖÇ programdaki beceri | hata | ÖÇ–beceri tablosu gerekir; mevcut sapma: 11-1 KİM.11.1.4 → FBAB4, MEB KB2.11 |
| Güçlük–puan aralığı | uyarı | yalnız matematikte görüldü |
| Aynı `aile` aynı yazılıda | hata | |
| `zumre_uygun: false` soru zümre yuvasına konamaz | hata | OY-C9 |
| id genel tekil | hata | |

### 7.7 Gösterim (app.html ve derle.py)

- `derle.py`: `taslak/oyss/*/oyss.json`, `goc/*.json` ve `taslak/*/deneme.json → oyss` (eski) dosyalarını okuyup `window.OYSS = {grup: [soru…]}` olarak gömer; `oyss_sistem` alanını türetir.
- `app.html`: yeni **OYSS** sekmesi (bugün `oyss` 0 eşleşme).
  - **Kart:** ÖÇ, grup, güçlük süzgeci; bağlam, kalın yönerge, X.Y alt sorular, cevap alanı önizlemesi. Eski sorular "eski biçim" rozetiyle düz a/b/c gösterilir.
  - **Öğretmen anahtarı:** TAM/KISMİ/SIFIR blokları, kaynak etiketi, sistem görünümü (`oyss_sistem`).
  - **Yazılı oluşturucu:** senaryo parametresi (soru sayısı 6–9, ÖÇ başına soru), 2 zümre yuvası (boş bırakılır; Ferrum sorusu konmaz), sabah/öğle oturumu için farklı set, yedek sorular. Toplam 100, güçlük dağılımı (uyarı), en çok 4 sayfa hedefi. Çıktı: sorular → ÖÇ–Soru–Beceri tablosu → Puanlama Tablosu → ÇÖZÜMLER.
  - **Kapsam rozeti:** ÖÇ başına "mevcut / asgari / genişletilmiş" ve K/O/Z sayacı.

### 7.8 Kullanıcıyla netleşecekler

1. Asgari (156) mi genişletilmiş (243) hedef mi?
2. Öncelik: 1. yazılı kapsamı mı, sıradaki yazılı mı (kimya yazılı tarihi bilinmiyor)?
3. Eski 36 sorunun göçü yapılsın mı (yoksa muaf ve hedef dışı kalır)?
4. ÖÇ–beceri eşleme tablosunun kaynağı (program metni) ve 11.1.4 için KB2.11 kabulü.

## 8. Kök ve uyaran kataloğu

Dosya: `standart/OYSS_Kok_ve_Uyaran_Katalogu.md` (207 Ferrum sorusu / 722 alt soru ve MEB kitapçıkları / 88 alt soru; ham veri ve sayım betiği `soru-havuzu/revizyon/oyss/uyaran/`).

1. **Seçim.** OYSS alt sorusu yazarken uyaran türü (U1–U22, katalog §1) ve kök kalıbı (K1–K28, katalog §2) bu katalogdan seçilir. Uyaran ile kök eşleşmesi için katalogdaki uyaran × kök tablosu (§3) ve tür kartlarındaki "Uygun kökler" alanı esas alınır. Verilen ifadenin alt türü (U1 önerme, U2 genelleme, U3 hipotez, U4 iddia, U5 çıkarım, U6 tahmin) işleve göre seçilir ve etiket buna uydurulur (katalog §1.2 ayrım ölçütü ve U1/U3 karar kuralı). Genel bir ilişki "tahmin" diye etiketlenmez.
2. **Kaçınılacak kökler** (katalog §2.2): bağlamda olmayan veriye başvuran kök (OY-B7); önbilgi olayına dayanan kök (UX); cevap alanı bölünmemiş üç emir fiilli kök; ölçülen beceri yargıysa yargıyı kökte veren kök; tabloya ya da veriye atıf yapmayan, kapsamı belirsiz kök ve "yorumlayınız" (yerine K1 ya da K8; OY-F3); ardından emir kipinde görev gelmeyen tek başına soru cümlesi (OY-F1).
3. **Yazım öncelikleri** (Ferrum–MEB farkından; katalog §4.3):
   - **Gerekçelendirme kökünü artır.** K2 MEB'de %26,1, Ferrum'da %8,0. Değerlendirme, belirleme ve test köklerinin ardına "Kararınızı / Ulaştığınız sonucu … verileriyle gerekçelendiriniz." eklenir.
   - **Model / diyagram uyaranı ekle.** U9 MEB'de %20,5, Ferrum'da %5,1; 11. sınıfta yalnız 1 kayıt. Önce/sonra modeli, enerji diyagramı ya da simülasyon modeli kullanılır.
   - **Tabloya adıyla atıf yap.** Ferrum'da 177 kayıtta (%24,5) tablo var ama görev ona atıf yapmıyor. Kök kullanılacak veriyi adıyla anar ("tablodaki n = 2 ve n = 3 verileriyle").
   - **Genellemeyi sına → geliştir → uygula zinciri kur.** Aşırı geniş, tırnaklı genelleme verilir (U2); "verileri kanıt olarak kullanarak değerlendiriniz" (K8) → "tüm verilerle uyumlu olacak biçimde geliştiriniz" (K11) → yeni durumda uygula (K14). Zincir FBAB10–FBAB11 süreç sırasıyla örtüşür (OY-A4).
   - **Etiketli ifade listesi ve eleme kökü kullan; zinciri bilinçli kur.** "A/B Önermesi" ya da "1.–4. Çıkarım" listesi + "desteklenen ve desteklenmeyenleri belirleyiniz" (K9); bir alt sorunun ürünü bir sonrakinin uyaranı olur (U20: "Yaptığınız bu tahminden …", "Oluşturduğunuz modelden yararlanarak …").
   - **Ek senaryoyu azalt.** Alt soru başına en çok bir yeni durum eklenir (U19; OY-A2); öteki yeni bilgiler ana bağlama konur (katalog §4.3/7). Yeni durumda uygulama adımı (K14) bu sınırın içinde kalır.
