# Hat Profili: Kimya Olimpiyatı (`olimpiyat`)

> **Kalite (10.12.2026, kullanıcı kararı):** Bu hattın soruları `standart/Hat_Kalite_Standardi.md`'ye (HK1–HK7) uyar: en az YKS düzeyinde dizgi, gerçek tablo, görsel oranı tabanı ve dengeli sınav. Bu profildeki eski görsel sınırları geçersizdir. Ölçüm: `hat.py durum` HB10 (dizgi), HB11 (görsel oranı).


**Durum:** ✅ Onaylı (09.12.2026, Hat Motoru). Ortak kurallar `standart/Hat_Motoru_Katalogu.md`'dedir; bu dosya yalnız hattın farklarını verir. İkisi çelişirse bu dosya geçerlidir. Sayılar 09.12.2026 okumasıdır; güncelini `python3 standart/araclar/hat.py durum olimpiyat` verir.

## 1. Kimlik

- **Ad:** Kimya Olimpiyatı. Kısaltma OLİ, hat kodu `olimpiyat`.
- **Profiller:** P-OLİ1, TÜBİTAK Ulusal Kimya Olimpiyatı 1. Aşama (çoktan seçmeli); P-OLİ2, 2. Aşama (açık uçlu problem). Kayıtları `standart/soru_tipleri.json` ve `standart/Deneme_Katalogu.md` §1b'dedir.
- **FerrumOne:** Olimpiyat sınıfı; ekranları Codex kurar (katalog §3).
- **Kullanıcı kararları:** OLİ profili ve konu akışı onaylandı (09.12.2026, Öğrenme Günlüğü #16). Olimpiyatta hesap serbesttir (M5). Mol'de cevap harfleri kör çözümden sonra kullanıcı kararıyla değişti (09.12.2026).

## 2. Belgeler

| Dosya | İçerik |
|---|---|
| `olimpiyat/BLOK_YAZIM_YONERGESI.md` | Asıl yazım kuralı. Ajana tamamı verilir. |
| `standart/brans/olimpiyat/Konu_Akisi.md` | 18 blok, 5 modül, 32 hafta; sınav payları, değerlendirme takvimi, havuz künyesi |
| `standart/brans/olimpiyat/Ogrenme_Raporu_Olimpiyat_1.md` | TÜBİTAK 2017–2018 1. Aşama eşlemesi, konu payları, telif kuralı |
| `standart/Deneme_Katalogu.md` §1b | P-OLİ1 ve P-OLİ2 |
| `standart/Mufredat_ve_MEB_Mantigi.md` | M5 (10. satır) |
| `olimpiyat/kimya/Mol_ve_Stokiyometri/` | Pilot blok. Planı `Blok_Mol_ve_Stokiyometri_Plan.md`'dir; başlığı hâlâ "TASLAK". |
| `olimpiyat/oneri/index.html` | Kullanıcıya gösterilen öneri sayfası. Kural kaynağı değildir. Blok ya da sınav sayısı değişince güncellenir; yeniden yayımlamadan önce kullanıcıya sorulur. |

## 3. Dil ve biçim

- Türkçe, kısa ve açık.
- Ondalık ayırıcı virgüldür (0,250). Formüllerde Unicode alt ve üst simge kullanılır (H₂SO₄, Fe³⁺, ΔH°).
- Yapı formülü yoğun yazılır: CH₃CH(OH)CH₂CH₃.
- Çözüm DZ11 biçimindedir: İlke, Veri, Sonuç.

## 4. Birim ve klasörler

- **Blok:** `olimpiyat/kimya/<Klasor>/`. Klasör adı ASCII ve alt çizgilidir (`Bag_Lewis_VSEPR_Hibritlesme`). Görünen Türkçe ad `sorular.json`'daki `blok` alanıdır.
- **Sıra:** Blok numarası, modülü ve bitiş haftası `olimpiyat/araclar/deneme_kur.py` içindeki `BLOK` listesindedir. Klasör taramasına değil bu listeye güven.
- **Modüller:** A Temel (bloklar 1–4), B Yapı (5–7), C Tepkime (8–13), D Organik (14–16), E İnorganik (17–18). Yıl 32 haftadır; 32. hafta prova, blok değildir.
- **Blok sayılmaz:** adı `.` ya da `_` ile başlayan klasörler (`_Denemeler`, `.claude`), `havuz.json`, `havuz.html`.
- **Denetim klasörü:** `denetim/olimpiyat/`.

## 5. Blok içeriği ve ölçüler

| Dosya | Ölçü |
|---|---|
| `konu_notu.md` | 120–250 satır. "Temeli (MEB köprüsü)" bölümü, en az bir tablo, çözümsüz kısa örnek, "MEB'de yok, olimpiyatta var" işareti |
| `kartlar.md` | Tam 10 kart: `\| # \| Tür \| Ön yüz \| Arka yüz \|`. Tür: Tanım, Formül, Yöntem, Tuzak, Veri |
| `haftalik_plan.md` | Haftada 2 ders saati. Önkoşullar, 4–6 sık yanılgı, öğrenme kanıtı; "Ödev önerisi" bölümünde havuzdan 12 soru numarası |
| `cozumlu_ornekler.md` | 5 zor örnek, İlke / Veri / Sonuç; sonda Tuzak satırı |
| `problemler.md` | P-OLİ2 için 3 çok adımlı problem; her biri 3–5 alt madde; kısmi puan anahtarı |
| `sorular.json` | 40 çoktan seçmeli soru |

- `sorular.md` (cevapsız) ve `cevap_anahtari.md` betikten çıkar, elle yazılmaz (HA6).
- Yalnız Mol'de `mini_deneme.md` ve `mini_deneme_cevap.md` vardır.
- Derleme kart, satır, problem, örnek ve ödev sayısını, olumsuz kök ve görselli soru sınırını, alt başlık başına soru sayısını ve zorluk sırasını denetlemez; bunlar HD8'de elle sayılır.

## 6. Soru biçimi ve dağılım

- **Biçim:** Beş şık (A–E), beşi farklı. Sayısal şıklar küçükten büyüğe ya da anlamlı sırada. Öncüllü soruda I, II, III ve "Yalnız I", "I ve II" gibi şıklar.
- **Çeldirici:** Her yanlış şık gerçek bir hatadan gelir. Gerekçesi `celdiriciler` alanına yazılır; anahtarlar tam olarak dört yanlış harftir.
- **Parçalı soru** yalnız P-OLİ2 problemlerindedir (a, b, c…).
- **Blok başına (40 soru):**
  - Zorluk 12 orta / 20 zor / 8 çok zor. Derleme orta 9–15, zor 16–24, çok zor 5–11 aralığını kabul eder.
  - Sıra kolaydan zora: orta → zor → çok zor.
  - Her harf 6–10 kez; dört soru üst üste aynı cevap olmaz.
  - Alt başlık başına 4–8 soru; bloğun bütün alt başlıkları kapsanır.
  - Olumsuz kök en çok 6 (%15). "Yanlıştır, değildir" kalın yazılmaz.
  - Görselli soru en çok 6.
- **Değer kümeleri:**
  - `uyaran`: sözel, denklem, yapı formülü, grafik, tablo, deney düzeneği.
  - `kok_tipi`: tek doğru, öncüllü, olumsuz kök, hesaplamalı, iki sütunlu, sıralama, çok adımlı hesap.
- **Havuz geneli:** orta %30, zor %50, çok zor %20.

## 7. Sınavlar

- **P-OLİ1:**
  - Mini deneme: 16 soru, 50 dk; her modülün sonunda.
  - İzleme sınavı: 16 soru, sarmal. İşlenen modüller sınav paylarıyla girer: A 20, B 20, C 23, D 29, E 8.
  - Tam deneme: 32 soru, 100 dk. Dağılım: Organik 9, Atom ve bağ 6, Mol-stokiyometri-derişim 5, Asit-baz-çözünürlük-denge 5, Termokimya-kinetik 3, İnorganik 3, Diğer 1. 22. haftadaki deneme yalnız A–C modüllerinden ölçeklenerek kurulur.
- **Takvim:** Modül sonu 6, 12, 22 ve 29. haftalar; E minisi 31. hafta. İzleme 12, 22 ve 29. haftalarda; tam deneme 22 ve 32. haftalarda.
- **Kurucu:** `deneme_kur.py` 10 sınavı `olimpiyat/kimya/_Denemeler/` altına kurar (5 mini, 3 izleme, 2 tam; her biri `.md` ve `_cevap.md`). Mol Mini Deneme 1 ayrıdır ve Mol klasöründedir; kurucu onu üretmez.
- **Kurallar:** Bir soru tek denemede kullanılır. Ödev soruları ve Mol minisinin soruları denemeye girmez.
- **Veri sayfası:** `deneme_kur.py` içindeki `VERI`. Soruya özgü değer soruda kalır.
- **P-OLİ2:** Problem seti 2–4 problem; modül sonunda 2 problem; problem başına 20–30 dk. Kurucu betiği yok (§17).

## 8. Kapsam sınırı

- **M5:** MEB'in hesap yasağı (M1–M4) uygulanmaz; hesap serbesttir.
- Düzey TÜBİTAK 1. Aşama'dır ve lise programını aşar (MO teorisi, stereokimya, HSAB…). Kapsam ÖÇ'ler değil, konu akışındaki 18 bloktur.
- Olimpiyat sorusu MEB testine ve MEB havuzuna girmez.
- Verilmesi gereken her sabit ve koşul (sıcaklık, Ka, Kçç, E°, bağ enerjisi, atom kütlesi) soruda ya da `sabitler` alanında verilir. Atom kütleleri: H 1, C 12, N 14, O 16, Na 23, Mg 24, Al 27, S 32, Cl 35,5, K 39, Ca 40, Fe 56, Cu 64, Ag 108.
- Fonksiyonel hesap makinesi serbesttir.

## 9. Puanlama

- **P-OLİ1:** Tek doğru, A–E. Yanlışın doğruyu götürüp götürmediği (net kuralı) çağrıda yazmıyor; her yılın duyurusundan doğrulanır.
- **P-OLİ2:** Kısmi puan. `problemler.md`'de her alt madde için beklenen cevap, puan ve kabul edilen varyasyonlar yazılır. 17 blokta her problem 20 puandır; Adlandırma ve İzomeri'de üç problemin toplamı 20'dir (7 + 7 + 6) (§17).

## 10. Kimyasız çözüm (K) uyarlaması

- Kural `Soru_Tipleri_Yazim_Standardi.md` §0.6'dadır ve **her soruda** aranır.
- Olimpiyatta hesap serbesttir, ama hesap kimyasız olamaz. Şunlar K sayılır:
  - Verilen sayıları oranlamakla ya da birim çevirmekle biten soru.
  - Kimya kuralı kökte hazır verilmiş ve yalnız uygulatılan soru.
  - Şıkları eleme ve sağduyuyla kesin çözülen soru.
- **P-OLİ2:** Problem bütünüyle kimyasız çözülüyorsa kusurdur. Tek bir alt maddenin aritmetik olması kusur değildir.
- **09.12.2026:** Codex'in kör çözümü K kuralından önce yapıldı; bu hatta K aranmadı. `hat.py` HB4'ü bu yüzden "?" verir.

## 11. Telif ve kaynak

- Bütün metin, sayı ve bağlam özgündür. TÜBİTAK, IChO, ders kitabı ve soru bankası soruları kopyalanmaz, uyarlanmaz, sayısı değiştirilip de kullanılmaz.
- Çıkmış sınavlar yalnız tür, düzey ve dağılım için okunur. Kaynak yalnız resmî TÜBİTAK yayınlarıdır (2202 çağrısı 2026; 2017–2018 kitapçıkları).
- Her çıktının sonunda: "İçerik özgündür; TÜBİTAK ile bağlantılı değildir." Bunu `blok_derle`, `deneme_kur` ve `havuz_kur` ekler.

## 12. Künye

- **Üst düzey (`sorular.json`):** `blok` (görünen ad), `modul` ("A Temel"), `sabitler` (tek satır metin), `sorular`. Yalnız Mol'de `mini_deneme_eslesme` vardır.
- **Soru, zorunlu:** `no` (1–40, sıradaki yeriyle aynı), `alt_baslik`, `zorluk`, `uyaran`, `kok_tipi`, `sure_dk` (tam sayı, 1–5), `kok`, `secenekler` (5 metin), `cevap` (A–E), `ilke`, `veri`, `sonuc`, `celdiriciler` ({yanlış harf: hata}).
- **Soru, isteğe bağlı:** `meb_kopru`, `gorsel_tarifi`, `gorsel`. `meb_kopru`'nun olmaması kusur değildir.
- **Kimlik:** `sorular.json`'da kimlik alanı yoktur; blok içinde soru (klasör, `no`) çiftidir. Havuzda kimlik `OLİ-<blok no 2 hane>-<soru no 2 hane>`'dir (ör. OLİ-03-24); `havuz_kur.py` üretir.
- Künyede bu alanların dışında alan açılmaz (HA4).

## 13. Durum zinciri eşlemesi

- Soru başına durum alanı yoktur. `havuz.json`'daki `durum` bütün sorularda aynı sabit metindir; durum bilgisi sayılmaz.
- `hat.py` durumu dosyalardan çıkarır:
  - **taslak:** Yazıldı, derlemeden geçti.
  - **kör çözüldü:** Codex'in kör cevabı bugünkü anahtarı tutuyor. Kör cevap sürüme bağlıdır (K2): sorunun `surum`undan eski kör cevap sayılmaz; soru çözülmemiş görünür. Anahtarı tutmayan ama `anahtar_dogru` kararı olan soru, aynı sürümde tutmuş sayılır (K3). Kör cevap dosyasından sonra `sorular.json`'u değişen bloklar `hat.py`'de "Not:" satırında listelenir.
  - **incelendi:** Makine okunur iz yok. Claude'un ikinci kör okumaları `IKINCI_OKUMA.md` ve `IKINCI_OKUMA_2.md`'de (10.12.2026: 720/720, K düzeltmesi sonrası 59/59) ve günlükte yazılıdır.
  - **onaylı:** Kullanıcı onayı. Bugün yok.
- Mühür: `denetim/muhurler.json`'da olimpiyat sorusu yok (katalog §5.5).

## 14. Araçlar

| Komut | Ne yapar | Dosya yazar mı |
|---|---|---|
| `python3 standart/araclar/hat.py durum olimpiyat` | Durum, bitti ölçütü, sıradaki iş | Hayır |
| `python3 olimpiyat/araclar/blok_derle.py olimpiyat/kimya/<Klasor>` (ya da `--hepsi`) | Bloğu denetler. Çıkış 0 GEÇTİ, 1 kusur. | **Evet:** `sorular.md` ve `cevap_anahtari.md`, kusur olsa da |
| `python3 olimpiyat/araclar/deneme_kur.py` | 10 sınavı kurar | **Evet:** `_Denemeler/` altındaki 20 dosyanın üzerine |
| `python3 olimpiyat/araclar/havuz_kur.py` | Birleşik havuzu kurar | **Evet:** `havuz.json` ve `havuz.html`'in üzerine |

- Blok değişince sıra: `blok_derle` → `deneme_kur` → `havuz_kur`.
- `deneme_kur` seçimi sabit tohumla (2026) ama havuzun o günkü içeriğiyle yapar. Blok değişince denemelerdeki sorular da değişebilir. Öğrenciye verilmiş deneme varsa yeniden kurmadan önce kullanıcıya sor.
- `denetim/olimpiyat/gorseller/cizim-kaynaklari/*.py` Codex'in çizim üreticileridir; çalıştırma.
- Mol minisini hiçbir betik üretmez. Mol'de bir sorunun harfi değişirse `mini_deneme_cevap.md` ve `mini_deneme_eslesme` elle güncellenir; o soru minide de yeniden kör çözülür.

## 15. Kör çözüm

- **Paket:** `denetim/olimpiyat/OLIMPIYAT_BLOKLAR_PAKETI.md` (cevapsız). Mol minisi: `olimpiyat_mol_sorular.md`.
- **Cevap dosyası:** `denetim/olimpiyat/olimpiyat_bloklar_cevaplar.json`
  - Biçim: `{"<Klasor>": {"<no>": "B" | {"cevap": ["A", "E"], "not": "…", "tur": "İfade" | "Eksik veri"}}}`.
  - Boş liste: çözülmedi. Birden çok harf: iki doğru iddiası.
  - K notu `"not": "K: …"` diye başlar.
- **Mini cevap dosyası:** `olimpiyat_mol_cevaplar.json`, biçimi `{"<mini no>": {"cevap": "B", "sorun": ""}}`. Mini no, Mol'deki `mini_deneme_eslesme` ile havuz numarasına çevrilir. `hat.py` bu dosyayı okumaz; minideki kör durum HB3'e girmez.
- **Eşleştirme:** `<Klasor>` → `olimpiyat/kimya/<Klasor>/sorular.json`; `str(no)` → `sorular[no-1].cevap`.
- **Yeni tur:** Aynı biçimde yeni bir dosya açılır, eskisi silinmez.
- **`hat.py` nasıl okur:** `denetim/olimpiyat/` altında üst anahtarları blok adı olan bütün JSON'ları değişme zamanına göre, eskiden yeniye okur. Aynı soruya birden çok dosyada cevap varsa en son değişen dosyadaki geçerlidir; eski bir dosya sonradan düzenlenirse en yeni sayılır. Kör cevap çözdüğü sürümü yazar: `{"cevap": "B", "surum": 2}` (sürüm yazılmazsa 1 sayılır). Sorudaki `surum` alanı (tam sayı; yoksa 1) kök, veri, şık ya da cevap değişince bir artar; `hat.py` sorunun sürümünden eski kör cevabı saymaz (katalog §5.4, K2). Numara "7" ya da "07" yazılabilir. Harf "B", `["A", "E"]` ya da "A ve E" biçiminde okunur. Gerekçeli boş liste (`{"cevap": [], "not": "…"}`) "doğru şık yok" iddiasıdır ve fark sayılır.
- **Karar dosyası (K3):** Kör cevabın anahtarı tutmadığı her soru `denetim/olimpiyat/<tarih>-olimpiyat-KARARLAR.json` dosyasına yazılır: `{"<Klasor>": {"<no>": {"karar": "anahtar_dogru" | "soru_duzeltildi", "gerekce": "…", "surum": n}}}`. `anahtar_dogru` aynı sürümdeki farkı kapatır: `hat.py` onu tutmuş sayar ve Not satırında sayar. `soru_duzeltildi` farkı kapatmaz: soru düzeltilir, `surum` artar, yeniden kör çözülür. Dosya adında KARAR geçtiği için `hat.py` onu kör cevap saymaz (katalog §5.2).
- **Raporlar:** `OLIMPIYAT_BLOKLAR_DENETIMI.md` (Codex), `IKINCI_OKUMA.md` (Claude), `BAKILACAKLAR.md` (ajanların şüphelileri).
- **Bilinen durum (09.12.2026):**
  - Codex'in dosyası Mol harfleri değişmeden önce yazıldı. Mol'deki 14 farkın 13'ü bu yüzdendir. `hat.py` bunu "Toplu fark" notuyla ayrıca gösterir.
  - Atom 19, Kinetik 38, Organik 39, Termokimya 5 ve 20, Çözünürlük 38 ve Mol 1 Codex'in ikinci kontrolünde kapandı. Bu kapanış yalnız raporda yazılıdır; dosyada değildir.
  - Mol minisinin Codex cevapları da harf değişikliğinden önce yazıldı: 16 cevabın 5'i bugünkü mini anahtarını tutuyor.
  - 18 bloğun `sorular.json`'u kör cevap dosyasından sonra değişti. Hangi sorunun kökü, verisi ya da şıkkı değiştiği dosyadan okunamıyordu; **Kapandı (09.12.2026):** bundan sonra `surum` alanı bunu söyler (K2, katalog §5.4).
  - Koordinasyon_ve_HSAB #33 tekrar nedeniyle yeniden yazıldı (surum 2); yeniden kör çözülene kadar çözülmemiş görünür.

## 16. Görsel

- Yazar, gerekiyorsa `gorsel_tarifi` alanına çizilecek şeyi tarif eder. Blokta en çok 6 görselli soru olur.
- Codex'in çizdiği asıl: `denetim/olimpiyat/gorseller/<Klasor>-NN.svg`.
- Bloğa bağlanan kopya: `olimpiyat/kimya/<Klasor>/gorseller/soruNN.svg` (NN iki hane). Soruya `"gorsel": "gorseller/soruNN.svg"` eklenir.
- Gerekli görsel: `gorsel_tarifi` dolu. Bağlı görsel: `gorsel` dolu ve dosya var.
- **09.12.2026:** 31 gerekli, 29 bağlı. Bağ 36 ve 37 cevabı ele verdiği için geri çevrildi, yeniden çizilecek. `denetim/olimpiyat/gorseller/` içindeki Bağ 36–37 dosyaları eski hâldir; çizilmiş sayılmaz.

## 17. Açık sorular

Kullanıcıya sorulacak; karar gelene kadar bugünkü uygulama sürer.

1. **Durum alanı:** Soru başına durum alanı (IB'deki `status` gibi) açılsın mı? Açılmazsa "incelendi" ve "onaylı" dosyadan okunamaz.
2. **Mol kör çözümü:** Codex Mol'ü ve Mol minisini yeniden mi çözsün, yoksa eski harf → yeni harf eşlemesi bir dosyaya mı yazılsın?
3. **Kapanan farklar:** Codex'in ikinci kontrolde kapattığı farklar makine okunur bir karar dosyasına yazılsın mı (IB'deki `KARARLAR.json` gibi)?
4. ~~**K taraması**~~ Yapıldı (10.12.2026): 54 soru düzeltildi; `blok_derle.py` ortak payda ve sıralama medyanını kusur sayıyor; `denetim/olimpiyat/k_tara.py` 0.
5. **P-OLİ2 puanı:** Her problem 20 puan mı (17 blok), üç problemin toplamı mı 20 (Adlandırma)?
6. **2. Aşama sınavı:** Problem seti ve modül sonu "2 problem" sınavı kurulacak mı? Kurulacaksa bir kurucu betik gerekir ve HB6'ya girer.
7. **Mol minisi:** Mol Mini Deneme 1 ile `Mini_A_Temel` ayrı kalacak mı? Deneme sayısı 10 mu, 11 mi?
8. **PDF:** 10.12.2026'da HK6 gereği basıldı: 18 blok + 10 sınav, öğrenci + çözümlü (56 PDF) → `output/hat-baski/olimpiyat/`. Havuz PDF'si istenip istenmeyeceği açık.
9. ~~**Hal simgesi**~~ Kullanıcı kararı (10.12.2026): tek biçim "(suda)"; tüm olimpiyat içeriği buna çevrildi.
10. **Yönerge:** Yönerge yardımcı betikleri `scratchpad/<blok>/` altına koyduruyor. Katalog HA2 `<blok>/_uretim/` diyor ve geçerlidir. Yönerge buna göre güncellensin mi?
