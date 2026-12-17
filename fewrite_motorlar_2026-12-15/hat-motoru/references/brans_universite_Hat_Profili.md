# Hat Profili: Üniversite Kimyası (`universite`)

> **Kalite (10.12.2026, kullanıcı kararı):** Bu hattın soruları `standart/Hat_Kalite_Standardi.md`'ye (HK1–HK7) uyar: en az YKS düzeyinde dizgi, gerçek tablo, görsel oranı tabanı ve dengeli sınav. Bu profildeki eski görsel sınırları geçersizdir. Ölçüm: `hat.py durum` HB10 (dizgi), HB11 (görsel oranı).


**Durum:** ✅ Onaylı (09.12.2026, Hat Motoru). Ortak kurallar `standart/Hat_Motoru_Katalogu.md`'dedir; bu dosya yalnız hattın farklarını verir. İkisi çelişirse bu dosya geçerlidir. Sayılar 09.12.2026 okumasıdır; güncelini `python3 standart/araclar/hat.py durum universite` verir.

## 1. Kimlik

- **Ad:** Üniversite Kimyası. Hat kodu `universite`.
- **Katmanlar:** fakülte → ders → bölüm. Hat Motoru'nda "blok", dersin bir bölümüdür.
- **Fakülteler:** `fen`, `tip`, `muh`, `tek`. Eczacılık ve diğerleri sonraya kaldı.
- **Dersler:**

  | Kod | Ad | Bölüm | Fakülte |
  |---|---|---|---|
  | GK1 | Genel Kimya 1 | 11 | dördü |
  | GK2 | Genel Kimya 2 | 9 | dördü |
  | ORG1 | Organik Kimya 1 | 8 | dördü |
  | FK1 | Fizikokimya 1 | 7 | fen, muh |
  | AK1 | Analitik Kimya 1 | 7 | fen, muh |
  | ORG2 | Organik Kimya 2 | 8 | fen, muh |
  | AK2 | Analitik Kimya 2 | 7 | fen, muh |
  | FK2 | Fizikokimya 2 | 7 | fen, muh |
  | TUS | TUS Tıbbi Biyokimya | 8 (`TUS_Klinik_Lab` açık kayıtta) | tip |

- **FerrumOne:** Üniversite sınıfı. Fakülte → ders → ders notu, kartlar, soru çöz, vize ve final ekranlarını Codex kurar.
- **Kullanıcı kararları:** Hangi derslerin yazılacağına kullanıcı karar verir (ör. ORG2, AK2 ve FK2, 09.12.2026). Pilot ders GK1'dir. Yeni derste biçim örneği olarak en yakın dersin derlemeden geçmiş bir bölümü verilir (ör. Fizikokimya için `FK1_Serbest_Enerji`). Örneğin `sabitler` satırı kopyalanmaz; dersin sabitleri §8'deki listeden sabitlenir (`FK1_Serbest_Enerji` 298 K kullanır, §8 298,15 K der).

## 2. Belgeler

| Dosya | İçerik |
|---|---|
| `universite/BLOK_YAZIM_YONERGESI.md` | Bölüm yazım yönergesi: 6 dosya ve ölçüleri, `sorular.json` şeması, dağılım, `not_ref`, sabitler. Ajana tamamı verilir. |
| `standart/brans/universite/Konu_Akisi.md` | Ürün akışı, fakülte düzeyleri, vize ve final biçimi, ders başına bölüm tabloları |
| `universite/araclar/blok_derle.py`, `sinav_kur.py` | Yürürlükteki derleme ve sınav kuralları (`DERSLER`, `DERS_FAK`, `BICIM`, `ZORLUK`…) |
| `universite/kaynak_ozet/` | Ders başına kaynak özetleri. Kural değil, dayanaktır. |
| `universite/oneri/index.html` | Kullanıcıya gösterilen öneri sayfası. Kural kaynağı değildir. Ders eklenince sayıları güncellenir; yeniden yayımlamadan önce kullanıcıya sorulur. |

**Yönergenin eskimiş satırları.** Yönerge Genel Kimya için yazıldı. Ajana tamamı, şu düzeltmelerle verilir (yönerge güncellenene kadar, §17):
- **7. satır:** Yardımcı betik geçici klasöre değil, `universite/kimya/<Klasor>/_uretim/` altına konur (HA2).
- **14. satır:** Önce dersin kaynak özeti okunur: GK1 ve GK2 için `01_Genel_Kimya.md`, ORG1 ve ORG2 için `02_Organik_Biyokimya.md`, AK1 ve AK2 için `03_Analitik_Uygulamali.md`, FK1 ve FK2 için `04_Fizikokimya_Anorganik.md`, TUS için `06_TUS.md` ve `07_TUS_Biyokimya_Internet.md`. Listede olmayan yeni derste `universite/kaynak_ozet/` altındaki ilgili dosya okunur.
- **18. satır:** Düzey dersin düzeyidir; ileri derslerde "1. sınıf Genel Kimya" değil, kaynak özetindeki ders düzeyi geçerlidir.
- **29. satır:** Fakülte hedefi dersin kapsamına göredir (§6). Yalnız fen ve mühendislikte okutulan derste fen en az 25, muh en az 15; tip ve tek yoktur.
- **13., 31., 34. ve 44. satırlar:** FK1, FK2, AK1, AK2, ORG2 ve TUS'ta "lise" önceki ders demektir. Bugünkü uygulamada köprü önceki dersten kurulur (bazı bölümler liseyi de anar) ve o dersin düzeyindedir (§6). `lise_koprusu` alanına önceki dersin bölümü yazılır (ör. "GK2 Sulu denge"). Tek kural karar bekliyor (§17).

## 3. Dil ve biçim

- Türkçe. Ondalık ayırıcı virgüldür. Unicode alt ve üst simge kullanılır.
- Her yeni terimin İngilizcesi ders notunda ve kartlarda bir kez parantezde verilir. Kartlarda EN sütunu, ders notunun sonunda "Terimler (TR–EN)" tablosu bulunur.
- Çözüm DZ11 biçimindedir: İlke, Veri, Sonuç.

## 4. Birim ve klasörler

- **Bölüm:** `universite/kimya/<Klasor>/`. Adlar ASCII'dir.
- **Klasör adı:** GK1 ve GK2'de ders öneki yoktur (`Gazlar`, `Termokimya`). Diğer derslerde `<DERS>_<Ad>` biçimi kullanılır (`ORG1_Alkenler`, `FK1_Gazlar`, `TUS_Lipit`). GK1 `Gazlar` ile FK1 `FK1_Gazlar` ayrı bölümlerdir.
- **Ders:** Klasör adından değil, `sorular.json`'daki `ders` alanından ya da `sinav_kur.DERSLER`'den bulunur.
- **Sıra:** `DERSLER`'deki liste sırası; JSON'da `bolum` (ders içi sıra, int). `hafta` ders içi bir dizedir ("1–2"); TUS'ta "—". Sayıya çevrilmez.
- **Blok sayılmaz:** adı `.` ile başlayan klasörler (`.claude`). `sorular.json`'u olmayan klasör yarımdır; açık bir günlük kaydındaysa "yazılıyor" sayılır.
- **Sınavlar:** `universite/sinavlar/`. Denetim klasörü: `denetim/universite/` (henüz yok).

## 5. Blok içeriği ve ölçüler

| Dosya | Ölçü |
|---|---|
| `ders_notu.md` | 150–280 satır. Numaralı başlıklar (`## N.`, `### N.M`), köprü bölümü, en az bir tablo, en az bir çözümsüz örnek, sonda Terimler (TR–EN). Köprü başlığı GK1, GK2 ve ORG1'de "Liseden köprü"dür. İleri derslerde tek başlık vardır: "## 1. Önceki derslerden köprü" (**Kapandı (09.12.2026):** kural budur, §17.17; mevcut dosyalar 10.12.2026'da taşındı). |
| `kartlar.md` | Tam 12 kart: `\| # \| Tür \| Ön yüz \| Arka yüz \| EN \|`. Tür: Tanım, Formül, Yöntem, Tuzak, Birim |
| `haftalik_plan.md` | Öğretmen için. Haftada 4 ders saati, 4–6 yanılgı, problem seti önerisi |
| `cozumlu_problemler.md` | 5 problem, İlke / Veri / Sonuç ve Tuzak. TUS'ta 5 klinik vaka (`## Vaka N · …`) |
| `klasik_problemler.md` | 4 problem; her biri 2–4 alt madde, 10–25 puan, adım puanı anahtarıyla. TUS'ta yoktur. |
| `sorular.json` | 30 çoktan seçmeli (ÇS) ve 5 köprü sorusu |

- `sorular.md` ve `cevap_anahtari.md` betikten çıkar, elle yazılmaz (HA6).
- Klasik problem başlığı bugün birkaç biçimde yazılmış (09.12.2026 sayımı):
  - En çok `## Problem N (N puan) · Başlık` (120 başlık, bütün derslerde), sonra `## Klasik Problem N (N puan) · Başlık` (64).
  - Azı `## Problem N · Başlık (N puan)`, `## Klasik N · Başlık (N puan)`.
  - Anahtar ya `## Problem N anahtarı` (GK, AK1, FK1), ya `## Adım puanı anahtarı` altında (ORG1, ORG2), ya da aynı numaranın ikinci başlığıdır.
  - Sınav kurucu hepsini `sinav_kur.klasikler()` ile okur: her numaranın ilk bloğu soru, ikincisi anahtardır.
  - Yeni bölümde aynı dersin önceki bölümünün biçimi izlenir. Yeni derste ana oturum en yaygın biçimi (`## Problem N (N puan) · Başlık` ve `## Problem N anahtarı`) seçer ve bütün ajanlara aynısını verir. Tek biçim §17'de.
- Derleme satır, kart, görsel ve alt başlık sayısını denetlemez; bunlar HD8'de sayılır.
- **TUS ders notu:** 280 satır sınırını aşabilir; günlükte kabul edildi (§17).

## 6. Soru biçimi ve dağılım

- **ÇS:** Beş şık (A–E), beşi farklı. Sayısal şıklar küçükten büyüğe dizilir. Tek doğru vardır. Öncüllü sorular I, II, III biçimindedir.
- **Çeldirici:** Dört yanlış harfin her biri için `celdiriciler` gerekçesi zorunludur.
- **Köprü sorusu:** 5 şıklı ve `aciklama`'lıdır.
  - GK1, GK2 ve ORG1'de MEB 9–12'ye bağlanır ve MEB sınırında kalır (§8).
  - **Kapandı (09.12.2026), kural:** GK1, GK2 ve ORG1 liseye (MEB 9–12) köprü kurar. Sonraki dersler (FK1, FK2, AK1, AK2, AN1, AN2, ORG2, TUS…) kendinden önceki derslere köprü kurar; düzey önceki dersin düzeyidir, MEB sınırı uygulanmaz (ör. AK2'de Nernst hesabı). Örnek: FK1 ve AK1 GK1, GK2'ye; FK2 GK2 ve FK1'e; AK2 GK1, GK2 ve AK1'e; ORG2 ORG1'e; TUS GK2 ve ORG1'e.
  - **Alan adı:** İleri derslerde veri alanı soru düzeyinde `kopru`, dosya düzeyinde `kopru_kaynagi`dır: önceki dersin kodu ve bölümü, ör. "GK2 Kimyasal kinetik". `lise_koprusu` ve `meb_kopru` yalnız GK1, GK2 ve ORG1'de kalır (§12).
  - **Taşıma (10.12.2026):** 158 ileri ders bölümünde alanlar ve ilk başlık taşındı; yalnız liseden köprü kuran 16 bölümün köprü kısmı önceki derslere bağlandı. `blok_derle.py` iki adı da okur, etiketi derse göre yazar ("Lise köprüsü" ya da "Önceki ders köprüsü").
- **Bölüm başına (30 ÇS):**
  - Zorluk 12 temel / 12 orta / 6 zor. Derleme temel 9–15, orta 9–15, zor 4–8 kabul eder.
  - Her harf 4–8 kez; dört soru üst üste aynı cevap olmaz.
  - Olumsuz kök en çok 4.
  - Görselli soru tabandır (HK4: en az %30; ORG %40, TUS Anatomi %60, Histoloji %50, Patoloji ve Fizyoloji %40), `cizim` alanıyla; alt başlık başına 3–7 soru; kolaydan zora sıra.
  - Bölüm içinde kökün ilk 80 karakteri tekrar etmez.
- **Fakülte:**
  - GK1, GK2, ORG1: fen en az 20, muh en az 15, tip en az 12, tek en az 10.
  - FK1, FK2, AK1, AK2, ORG2: fen en az 25, muh en az 15; tip ve tek yok.
  - TUS: 30'u da tip; fen isteğe bağlı.
- **Değer kümeleri:**
  - `zorluk`: temel, orta, zor.
  - `uyaran`: sözel, denklem, veri tablosu, grafik, yapı formülü, deney düzeneği, klinik vaka (yalnız TUS).
  - `kok_tipi`: tek doğru, öncüllü, olumsuz kök, hesaplamalı, iki sütunlu, sıralama, çok adımlı hesap, kaç tanesi.
  - `klinik_test`: `null`, pediatri, dahiliye, kadın doğum, cerrahi.

## 7. Sınavlar

| Fakülte | Vize | Final |
|---|---|---|
| fen | 15 ÇS × 4 + 2 klasik × 20, 90 dk | 20 ÇS × 3 + 2 klasik × 20, 120 dk |
| tip | 25 ÇS × 4, 40 dk | 40 ÇS × 2,5, 60 dk |
| muh | 20 ÇS × 5, 90 dk | 20 ÇS × 5, 90 dk |
| tek | 20 ÇS × 5, 50 dk | 20 ÇS × 5, 60 dk |

- **TUS deneme:** 18 ÇS, 24 dk. Net = doğru − yanlış/4.
- **Kapsam:** Vize ilk n bölümü kapsar (GK1 6; GK2, ORG1, FK1, FK2, AK1, AK2 ve ORG2 4). Final ve TUS denemesi bütün bölümleri kapsar.
- **Pay:** Bölüm payı hafta ağırlığıyla orantılıdır. TUS'ta ağırlıklar deneme paylarıdır.
- **Seçim:** Yalnız `fakulteler` alanı o fakülteyi içeren sorular seçilir. Fen sınavına farklı bölümlerden 2 klasik problem girer. Finalde aynı tohumla kurulan vizenin klasikleri tekrar edilmez.
- **ÇS tekrarı:** Aynı ÇS aynı ders ve fakültenin vize ve finalinde bulunabilir (kullanıcı kararı, 09.12.2026). Katalog §7'deki "bir soru tek sınavda" kuralı üniversitede ÇS için uygulanmaz; klasik problemler için yukarıdaki kural sürer. `hat.py` bu tekrarı bilgi olarak sayar.
- **Fakülteler arası ÇS (K5):** **Kapandı (09.12.2026):** Aynı ÇS'nin farklı fakültelerin sınavlarında bulunmasına izin vardır (öğrenciler ayrı sınava girer). `hat.py` bunu bilgi olarak gösterir (§17.16).
- **Zorluk karışımı:** fen 30/40/30, muh 30/45/25, tip 45/45/10, tek 60/40/0, TUS 30/45/25. Harfleri kurucu dengeler.
- **Dosyalar:** `universite/sinavlar/<DERS>_<fak>_<tur>[_t<tohum>].{json,md}` ve `…_cevap.md`. TUS'ta `TUS_tip_deneme`.
- **Tohum:** Tohum 1 (varsayılan) ve `--hepsi` asıl dosyanın üzerine yazar; başka tohum `_t<tohum>` ekli ayrı dosya açar.
- **Kurmadan önce:** Kurucu, fakültenin dersin kapsamında (`DERS_FAK`) olup olmadığına bakmaz. Kapsam dışı fakülte için boş, havuzda soru yetmezse eksik sınav yazar. Bu yüzden fakülte ve uygun soru sayısı önce denetlenir.
- **Bayatlık:** Sınav, sorunun kopyasını taşır: `_klasor`, bölümdeki `no`, kök, şık ve cevap. Bölüm değişince sınav bayatlar ve yeniden kurulur. `hat.py` bayat soruları sayar.

## 8. Kapsam sınırı

- **Derinlik:** Fen soruları Petrucci derinliğindedir (türetme, çok adım, klasik problem). Tıp, mühendislik ve teknoloji soruları Chang dilinde ve düzeyindedir.
- **MEB sınırı:** Üniversite soruları MEB sınırına bağlı değildir. GK1, GK2 ve ORG1'in köprü soruları MEB 9–12 düzeyindedir ve programın yasakladığı hesabı sormaz. İleri derslerin köprüsü önceki derse bağlanır (§6).
- **TUS:** Tıp zorunlu, fen (kimya ve biyokimya bölümü) isteğe bağlı. Klasik problem yoktur; soru üslubu klinik vakadır.
- **Sabitler:**
  - Bölümün `sabitler` alanında serbest metin olarak verilir.
  - Ortak liste: R 0,08206 ve 8,314; h, c, N_A, F; 1 atm = 760 mmHg = 101325 Pa; Kw = 1,0×10⁻¹⁴.
  - Atom kütleleri: H 1,008 · C 12,01 · N 14,01 · O 16,00 · Na 22,99 · Mg 24,31 · Al 26,98 · S 32,07 · Cl 35,45 · K 39,10 · Ca 40,08 · Fe 55,85 · Cu 63,55 · Ag 107,9.
  - Aynı derste bir büyüklük tek değerle kullanılır (HD7), ör. 298,15 K.

## 9. Puanlama

- Her sınavın toplamı 100'dür. ÇS puanı fakülteye ve sınav türüne göre değişir (§7).
- Klasik problemler adım puanı anahtarıyla değerlendirilir: beklenen cevap, puan, kabul edilen varyasyon ve ardışık hata kuralı.
- TUS'ta net = doğru − yanlış/4 (ÖSYM).

## 10. Kimyasız çözüm (K) uyarlaması

- Kural `Soru_Tipleri_Yazim_Standardi.md` §0.6'dadır.
- **ÇS ve köprü sorusu:** Her soruda aranır.
- **Klasik problem:** Problemin bütünü kimyasız çözülüyorsa kusurdur. Tek bir alt maddenin aritmetik olması kusur değildir.
- **TUS:** "Kimya" burada biyokimya demektir. Vakayı okuyup yalnız gündelik ya da klinik sağduyuyla kesin çözülen soru K'dir. Kök ya da vaka, istenen biyokimya bilgisini hazır vermez.
- **09.12.2026:** Bu hatta kör çözüm yapılmadı; HB4 "?"tir.

## 11. Telif ve kaynak

- Bütün içerik özgündür. Petrucci, Chang ve sınav arşivleri yalnız kapsam, sıra ve biçim için kullanılır.
- Kitaplardan soru, sayı ya da metin kopyalanmaz; sayısı değiştirilerek de kullanılmaz. Uyarlamaya açık tek kaynak OpenStax Chemistry'dir (CC-BY).
- Kişisel veri içeren dosyalar kullanılmaz (öğrenci not listesi, e-posta).
- Çıktıların altında: "İçerik özgündür; belirli bir üniversite ya da ders kitabıyla bağlantılı değildir."

## 12. Künye

- **Üst düzey (`sorular.json`):** `ders`, `bolum`, `klasor`, `blok`, `modul` ("A Temeller"; TUS'ta "TUS Tıbbi Biyokimya"), `hafta`, `lise_koprusu` (GK1, GK2, ORG1) ya da `kopru_kaynagi` (ileri dersler), `sabitler`, `sorular`, `kopru` (köprü soruları listesi).
- **Köprü alanları (K1):** İleri derslerde dosya düzeyindeki köprü kaynağı `kopru_kaynagi`, soru düzeyindeki `kopru` alanındadır; değer önceki dersin kodu ve bölümüdür (ör. "GK2 Kimyasal kinetik"). Dosya düzeyindeki `kopru` köprü sorularının listesi olarak kalır, bu yüzden kaynak alanı ayrı adla tutulur. `lise_koprusu` ve `meb_kopru` yalnız GK1, GK2 ve ORG1'dedir. Taşıma 10.12.2026'da yapıldı.
- **`surum` (K2), isteğe bağlı:** ÇS ve köprü sorusunda tam sayı; yoksa 1. Sorunun kökü, verisi, şıkları ya da cevabı değişince bir artar.
- **ÇS, zorunlu ve boş olamaz:** `no` (1–30, sıralı), `alt_baslik`, `zorluk`, `uyaran`, `kok_tipi`, `sure_dk`, `kok`, `secenekler` (5), `cevap`, `ilke`, `veri`, `sonuc`, `celdiriciler`, `fakulteler`, `not_ref`.
- **ÇS, isteğe bağlı:** `meb_kopru` (GK1, GK2, ORG1) ya da `kopru` (ileri dersler), `gorsel_tarifi`, `klinik_test` (yalnız TUS).
- **`not_ref`:** "§N" ya da "§N.M" biçimindedir ve ders notundaki numaralı bir başlığa karşılık gelir; derleme bunu denetler.
- **Köprü:** `no` (1–5), `kok`, `secenekler`, `cevap`, `aciklama`, `meb_kopru` (GK1, GK2, ORG1) ya da `kopru` (ileri dersler).
- **Kimlik:** Küresel kimlik alanı yoktur. ÇS `<Klasor>#<no>` (ör. `Gazlar#5`), köprü `<Klasor>#K<no>`, klasik problem (klasör, `no`).
- Künyede bu alanların dışında alan açılmaz (HA4).

## 13. Durum zinciri eşlemesi

- Soru başına durum alanı yoktur. `hat.py` durumu dosyalardan çıkarır:
  - **taslak:** Yazıldı, derlemeden geçti. 09.12.2026'da bütün sorular buradadır.
  - **kör çözüldü:** Kör cevap dosyasındaki harf bugünkü anahtarı tutuyor ve kör cevabın `surum`u sorunun `surum`undan eski değil (K2). Sürümü eski kalan kör cevap sayılmaz; soru çözülmemiş görünür.
  - **incelendi, onaylı:** Dosyada izi yok; karar bekliyor (§17).
- Mühür: `denetim/muhurler.json`'da üniversite sorusu yok.

## 14. Araçlar

| Komut | Ne yapar | Dosya yazar mı |
|---|---|---|
| `python3 standart/araclar/hat.py durum universite` | Durum, bitti ölçütü, sıradaki iş | Hayır |
| `python3 universite/araclar/blok_derle.py universite/kimya/<Klasor>` (ya da `--hepsi`) | Bölümü denetler; çıkış 0 GEÇTİ | **Evet:** `sorular.md` ve `cevap_anahtari.md`, kusur olsa da |
| `python3 universite/araclar/sinav_kur.py <DERS> <fen\|tip\|muh\|tek> <vize\|final> [--tohum N]` | Tek sınav kurar | **Evet:** `universite/sinavlar/` altına üç dosya |
| `python3 universite/araclar/sinav_kur.py TUS tip deneme` | TUS denemesi | **Evet** |
| `python3 universite/araclar/sinav_kur.py --hepsi` | Bütün sınavları yeniden kurar | **Evet:** bütün sınavların üzerine |

- Bölüm değişince sıra: `blok_derle` → o dersin sınavları (`sinav_kur`).
- **Yeni ders açılınca**, ajanlar başlamadan önce sırayla:
  1. `Konu_Akisi.md`'ye dersin bölüm tablosu (klasör, modül, hafta, köprü) ve fakülte kapsamı yazılır.
  2. `sinav_kur.py`'de `DERSLER`, `DERS_FAK` ve `ADI` güncellenir.
  3. Ders yalnız fen ve mühendislikte okutuluyorsa `blok_derle.py`'de `YALNIZ_FEN_MUH`'a eklenir. Eklenmezse bölümler tip ve tek sayısı denetiminden kalır.
  4. Bu profilin (`standart/brans/universite/Hat_Profili.md`) §1 ders tablosuna satır eklenir; §2'deki kaynak özeti satırı, §6 ve §7'deki ders listeleri güncellenir. Sonra `python3 standart/skill_derle.py skills hat-motoru` çalıştırılır.
  - `hat.py`'ye dokunulmaz; dersleri `sinav_kur.py`'deki `DERSLER`'den okur.
  - Bu dosyalar başka bir oturumun açık kaydındaysa dokunma, kullanıcıya sor.

## 15. Kör çözüm

09.12.2026'da bu hatta kör çözüm yok. İlk tur şöyle yapılır (öneri; ilk turda kesinleşir):

- **Paket:** Bölümlerin `sorular.md` dosyaları (cevapsız). Klasik problemler `klasik_problemler.md`'den anahtar bölümleri çıkarılarak verilir.
- **Cevap dosyası:** `denetim/universite/universite_cevaplar.json`
  - Biçim Olimpiyat'ınkidir: `{"<Klasor>": {"<no>": "B" | {"cevap": ["B"], "not": "…"}}}`.
  - Köprü sorusunun anahtarı `"K<no>"`dur.
  - K notu `"not": "K: …"` diye başlar.
- **Klasik problemler:** Ayrı karar dosyasına yazılır: `{"<Klasor>#P<no>": {"pass": true | false, "not": "…"}}`.
- **Eşleştirme:** `<Klasor>` → `universite/kimya/<Klasor>/sorular.json`; `no` → `sorular[no-1].cevap`; `K<no>` → `kopru[no-1].cevap`.
- **Yeni tur:** Yeni dosya açılır, eskisi silinmez.
- **`hat.py` nasıl okur:** `denetim/universite/` altındaki JSON'ları değişme zamanına göre, eskiden yeniye okur. Aynı soruya birden çok dosyada cevap varsa en son değişen dosyadaki geçerlidir; eski bir dosya sonradan düzenlenirse en yeni sayılır. Numara "7", "07", "K1" ya da "k01" yazılabilir. Kör cevap sürüme bağlıdır (K2): kör cevap `{"cevap": "B", "surum": 2}` biçiminde çözdüğü sürümü yazar (sürüm yazılmazsa 1 sayılır); `hat.py` sorunun `surum`undan eski kör cevabı saymaz. Cevap dosyasından sonra `sorular.json`'u değişen bölümler "Not:" satırında listelenir (katalog §5.4).
- **Karar dosyası (K3):** Kör cevabın anahtarı tutmadığı her soru `denetim/universite/<tarih>-universite-KARARLAR.json` dosyasına yazılır: `{"<Klasor>": {"<no>": {"karar": "anahtar_dogru" | "soru_duzeltildi", "gerekce": "…", "surum": n}}}` (köprü numarası "K3"). `hat.py`, `anahtar_dogru` kararını aynı sürümdeki farkı kapatan karar sayar ve Not satırında sayar. `soru_duzeltildi` farkı kapatmaz: soru düzeltilir, `surum` artar, yeniden kör çözülür. Dosya adında KARAR geçtiği için `hat.py` onu kör cevap saymaz (katalog §5.2).

## 16. Görsel

- Bugün görsel yalnız `gorsel_tarifi` metniyle tarif ediliyor; çizilmiş görsel yok. Tarif sayısını `hat.py` verir (HB5; 09.12.2026'da 118).
- Çizimi Codex yapar; Görsel Motoru ve `gorsel_olc.py` kullanılır.
- **Yer ve bağlantı (öneri):** Olimpiyat'taki gibi `universite/kimya/<Klasor>/gorseller/soruNN.svg` ve soruda `"gorsel": "gorseller/soruNN.svg"` (§17). `hat.py` bu alan doluysa ve dosya varsa görseli bağlı sayar.

## 17. Açık sorular

1. **Görsel yeri:** §16'daki öneri onaylanıyor mu?
2. **Durum alanı:** Soru başına durum alanı açılsın mı? Açılmazsa "incelendi" ve "onaylı" dosyadan okunamaz.
3. **Kör çözüm biçimi:** §15'teki cevap ve karar dosyası biçimi onaylanıyor mu? Köprü ve klasik problemler kör çözüme girecek mi?
4. **Şık sayısı:** Bütün derslerde 5 şık mı kalacak? ORG1'in kaynak finalinde 4 seçenek var.
5. **Konu akışı:** `Konu_Akisi.md`'deki sınav kurucu bölümü eski: yalnız GK1, GK2 ve ORG1'i yazıyor; "Final (25)" satırları 25 soruluk eski şablondan. Güncellensin mi?
6. **Klinik vaka:** `klinik vaka` uyaranı kodda var, yönergede yok. Yönergeye eklensin mi?
7. **TUS satır sınırı:** TUS ders notları için 280 satır sınırı gevşetilsin mi?
8. **Görsel kotası:** ORG1 Stereokimya ve Alkenler'de 6 görsel tarifi var, sınır 5. Kota mı değişsin, sorular mı?
9. **Sabit tablosu:** Her ders için tek sabit tablosu yazılsın mı? Bugün sabitler bölüm başına serbest metin.
10. **TUS'ta fen:** Fen etiketli TUS soruları hiçbir sınava girmiyor. Fen fakültesine TUS denemesi açılacak mı?
11. **Kapandı (09.12.2026):** TUS dahil ileri derslerde köprü verisi `kopru` / `kopru_kaynagi` alanlarındadır (§12, madde 17). Eski soru: **Köprü alanı:** TUS'ta `meb_kopru` GK2 ve ORG1 bağlantısı için kullanılıyor. Ayrı bir alan mı açılsın?
12. **Ders kaydı:** Ders listesi altı yerde tutuluyor: `sinav_kur.py`'de `DERSLER`, `DERS_FAK` ve `ADI`; `blok_derle.py`'de `YALNIZ_FEN_MUH`; `Konu_Akisi.md` ve bu profilin §1 tablosu. Tek kayıt dosyasında toplansın mı?
13. **PDF:** Hangi PDF'ler isteniyor ve nereye konacak? Öneri: `universite/pdf/`.
14. **Klasik problem başlığı:** Tek biçim seçilsin mi (öneri, en yaygın olan: `## Problem N (N puan) · Başlık` ve `## Problem N anahtarı`)?
15. **Yönerge:** Yönergenin 7., 14., 18. ve 29. satırları Genel Kimya'ya göre ya da eski (§2'deki düzeltmeler). Yönerge güncellensin mi?
16. **Kapandı (09.12.2026):** Fakülteler arası ÇS'ye izin var (§7, K5). Eski soru: **Fakülteler arası ÇS:** Farklı fakültelerin sınavlarında aynı ÇS bulunabilsin mi (09.12.2026: 141 ÇS)? Vize-final tekrarı kararla kapandı (§7).
17. **Kapandı (09.12.2026):** İleri derslerde köprü önceki dersten kurulur; başlık "## 1. Önceki derslerden köprü", veri alanı soru düzeyinde `kopru`, dosya düzeyinde `kopru_kaynagi` (§5, §6, §12). Taşıma 10.12.2026'da yapıldı. Eski soru: **İleri derslerde köprü:** FK1, FK2, AK1, AK2, ORG2 ve TUS'ta köprü önceki dersten mi kurulsun (bugünkü uygulama, §6), liseden mi? Ders notundaki köprü başlığı için tek ad seçilsin mi (ileri derslerde bugün dokuz biçim var, §5)? `lise_koprusu` alanının adı ileri derslerde önceki dersi taşıyor; ayrı bir alan açılsın mı?
18. **Kapandı (09.12.2026):** "Aynı şekilde doldur" tablo için onay sayılmaz; tablo önce kullanıcıya gösterilir, tek satırlık onay yeter (katalog §4.0, K4). Eski soru: **"Aynı şekilde doldur":** Bu söz yeni dersin bölüm tablosunu onaylamış sayılır mı (katalog §14)?
19. **Kör çözüm aracı:** Bölümlerin `sorular.md` dosyalarını ve anahtarı çıkarılmış klasik problemleri tek pakette toplayan betik yazılsın mı (§15)?
