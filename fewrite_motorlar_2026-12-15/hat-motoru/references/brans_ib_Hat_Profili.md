# Hat Profili: IB Kimya (`ib`)

> **Kalite (10.12.2026, kullanıcı kararı):** Bu hattın soruları `standart/Hat_Kalite_Standardi.md`'ye (HK1–HK7) uyar: en az YKS düzeyinde dizgi, gerçek tablo, görsel oranı tabanı ve dengeli sınav. Bu profildeki eski görsel sınırları geçersizdir. Ölçüm: `hat.py durum` HB10 (dizgi), HB11 (görsel oranı).


**Durum:** ✅ Onaylı (09.12.2026, Hat Motoru). Ortak kurallar `standart/Hat_Motoru_Katalogu.md`'dedir; bu dosya yalnız hattın farklarını verir. İkisi çelişirse bu dosya geçerlidir. Sayılar 09.12.2026 okumasıdır; güncelini `python3 standart/araclar/hat.py durum ib` verir.

## 1. Kimlik

- **Ad:** IB Kimya (IB Diploma Programme Chemistry; ilk sınavı 2025 olan program). Hat kodu `ib`.
- **Makine okunur profil:** `standart/brans/ib/ib_kimya.json`, sürüm 0.1, "🟡 Taslak profil". Dil, düzey, tema, sınav, değerlendirme, künye alanları, durumlar ve komut fiilleri buradadır.
- **FerrumOne:** IB sınıfı. Practice, Topic Test, Paper 1, Spiral ve Mock'u demo havuzdan anında seçer.
- **Kullanıcı kararları:** Konu akışı ve havuz tasarımı onaylandı (09.12.2026). Öğrenciye yalnız `onayli` soru gider. "IB" adının sınıf adında kullanımı için hukuk görüşü bekleniyor.

## 2. Belgeler

| Dosya | İçerik |
|---|---|
| `ib/kimya/URETIM_YONERGESI.md` | Ajan yönergesi: blok çıktıları, 27 soru ve dağılımı, künye, yazım kuralları, veri kitapçığı, 34 bloğun DP, düzey, kapsam ve MEB köprüsü tablosu. Ajana tamamı verilir. |
| `standart/brans/ib/Konu_Akisi_ve_Havuz.md` | Onaylı yapı, blok yolu, değerlendirmeler (§3), künye (§4), puanlama (§5), rapor (§6), üretim ve onay (§7) |
| `standart/brans/ib/ib_kimya.json` | Makine okunur profil |
| `ib/kimya/GORSEL_SIPARISI.md`, `gorsel_siparisi.json` | Görsel siparişi ve `figure` alanının biçimi |
| `ib/kimya/INCELEME_LISTESI.md` | Kapsamı doğrulanacak sorular, kurgusal veri listesi. Başlıktaki "hepsi taslak" eskidir. |
| `ib/kimya/S1.4_Mol/` | Pilot blok. Ders notu, kartlar ve öğretmen kartı yalnız bu blokta vardır. |

## 3. Dil ve biçim

- İçerik İngilizcedir: soru, markscheme, ders notu, kartın iki yüzü.
- Türkçe olanlar: ders notunun sonundaki kısa açıklama, öğretmen kartı, `distractors` gerekçeleri, `explanation`.
- Ondalık ayırıcı noktadır (IB biçimi). Unicode alt ve üst simge kullanılır.
- Birimler: mol dm⁻³, g mol⁻¹, kJ mol⁻¹, cm³, dm³. Anlamlı basamak verideki en az kesin değere uyar.
- Komut fiili parçanın başında yazılır. Puan parantezle değil `marks` alanıyla verilir.

## 4. Birim ve klasörler

- **Blok:** `ib/kimya/<klasör>/havuz.json` dosyası olan her klasör. Bugün 34 blok: S teması 17, R teması 17.
- **Blok kodu** klasör adından değil, `havuz.json`'daki `block` alanından alınır: `S1.3 HL` → klasör `S1.3_HL`. İstisna: `S1.4` → `S1.4_Mol`.
- **Düzey:** 21 SL, 13 HL blok. R1.4 yalnız HL'dir ama klasöründe `_HL` eki yoktur. Düzeyi klasör adından çıkarma; soru düzeyinde (`level`) say.
- **Yıl:** `dp` bloktan gelir (17 blok DP1, 17 blok DP2). R1.2 DP1, R1.2 HL DP2'dir; koddan tahmin etme.
- **Blok sayılmaz:** `ib/kimya/` altındaki dosyalar ve bloğun `gorseller/` klasörü. `havuz.json` yalnız `ib/kimya/<klasör>/` derinliğinde aranır.
- **Denetim klasörü:** `denetim/ib/`.

## 5. Blok içeriği ve ölçüler

| Dosya | Ölçü |
|---|---|
| `havuz.json` | Tek kaynak. 27 soru: 18 × 1A, 4 × 1B, 5 × Paper 2. Mock 5 (3 × 1A, 1 × 1B, 1 × P2), practice 22. |
| `sorular.md` | Cevapsız döküm (`ib_havuz.py cevapsiz`) ve Codex'in eklediği şekil satırları |
| `markscheme.md` | Puan anahtarı (`ib_havuz.py anahtar`) |
| `gorseller/<fig_id>.svg` | Yalnız `figure` alanı dolu sorusu olan blokta |

- Ders notu, kartlar ve öğretmen kartı pilot blokta vardır (ders notu 110 satır, 16 kart, öğretmen kartı 42 satır). Diğer 33 blokta zorunlu olup olmadığı kararı bekliyor (§17). O güne kadar eksik sayılmaz.
- `sorular.md`'yi `cevapsiz` ile yeniden üretmek Codex'in şekil satırlarını siler. Yeniden üretmeden önce şekil satırlarını koru ya da kullanıcıya sor.

## 6. Soru biçimi ve dağılım

- **1A:** 4 seçenek (A–D), 1 puan, `command: []`. `distractors` üç yanlış harf için Türkçe hata türüdür. "Hepsi" ya da "hiçbiri" şıkkı yoktur.
- **1B:** Veri, grafik ya da deney tabanlı; 2–4 parça; 4–8 puan.
- **Paper 2:** Yapılandırılmış; 2–5 parça; 4–9 puan.
- **Parça:** `label`, `command`, `marks`, `prompt`, `markscheme: [{point, accept, reject, ecf}]`. Sorunun `marks`'ı parça puanlarının toplamıdır.
- **Dağılım (blok başına):**
  - 1A'da her harf 3–6 kez; hiçbir harf %35'i geçmez.
  - Zorluk yaklaşık %30 kolay, %45 orta, %25 zor.
  - Mock payı yaklaşık %20; `ib_havuz.py` 0,12–0,30 dışını uyarır.
- **Diğer:** Bir soru tek şey ölçer. Her sayısal cevap ve çeldirici `python3 -I` ile hesaplanır.
- **Veri kitapçığı:** H 1.01 … I 126.90; NA = 6.02 × 10²³ mol⁻¹; R = 8.31; STP'de molar hacim 22.7 dm³ mol⁻¹ (273 K, 100 kPa); c(su) = 4.18 J g⁻¹ K⁻¹; Kw = 1.00 × 10⁻¹⁴; F = 96 500; h = 6.63 × 10⁻³⁴; c = 3.00 × 10⁸. Kullanılanlar bloğun `data_booklet` sözlüğüne yazılır.

## 7. Sınavlar

| Tür | Kapsam ve biçim | Süre |
|---|---|---|
| Practice | Blok havuzu, yaklaşık 15 soru, `pool: practice`; her sorudan sonra markscheme | süresiz |
| Topic Test | Aynı blok, Practice'te görülmeyenler: 10 × 1A + 1 × 1B + 1 × P2 | 45 dk |
| Paper 1 Practice | Temanın işlenmiş blokları. SL: 30 × 1A + 1B (25 puan). HL: 40 × 1A + 1B (35 puan). | 90 / 120 dk |
| Spiral Review | Önceki temalar: 15 × 1A + 1 × P2 | 40 dk |
| Mock Exam | DP1 sonunda DP1 blokları, DP2 sonunda hepsi; yalnız `pool: mock`. Paper 1 + Paper 2. | SL 90 + 90, HL 120 + 150 dk |

- Sınavda da 1A harfi %35'i geçmez. SL öğrenciye `level: HL` soru gitmez.
- **Gerçek sınav:** SL P1 55, P2 50 puan; HL P1 75, P2 90 puan. Ağırlıklar P1 0,36, P2 0,44, IA 0,20. Yanlış götürmez. Hesap makinesi ve veri kitapçığı serbesttir.
- **FeWrite'ta kurulan sınavlar (kullanıcı kararı, 10.12.2026: "kur"):** `ib_sinav_kur.py`, `ib/sinavlar/` klasörüne havuz biçiminde 42 sınav yazar.
  - **8 Mock kâğıdı:** DP1 ve DP2 × SL ve HL × Paper 1 ve Paper 2. Paper 1, SL'de 30 × 1A + 1B (55 puan), HL'de 40 × 1A + 1B (75 puan). Paper 2, SL'de 50, HL'de 90 puandır.
  - **34 Topic Test:** her blokta 10 × 1A + 1B + P2.
  - **Seçim kuralları:**
    - Kâğıt düzeni: önce 1A, sonra 1B; her bölümde müfredat sırası.
    - Tema payı havuzdaki payla orantılıdır.
    - DP2 Mock, DP1 Mock'ta görülmemiş soruları önce alır.
    - SL bloğunun Topic Test'ine AHL sorusu girmez.
  - **Sınırlar (havuzdan gelir):**
    - Mock havuzunda kolay soru azdır, bu yüzden zorluk dağılımı orta ve zora kayar.
    - SL Mock'ta DP1 ile DP2 arasında bazı 1A soruları ortaktır: SL mock havuzu iki kâğıda yetmiyor.
    - R1.2 Topic Test'inde SL sorusu az olduğu için 9 × 1A + 1B vardır.
  - **Denetim:** `hat.py` HB6 kurulmuş sınavları havuzla karşılaştırır (`ib_sinav_kur.py --denetle`). Bakılanlar: bayat kopya, SL'de HL sorusu, mock dışı soru, kör çözülmemiş soru, 1A harfinin %35'i aşması. Havuz değişince sınav yeniden kurulur.
  - Practice, Paper 1 Practice ve Spiral Review FerrumOne demosunda havuzdan anında seçilir.

## 8. Kapsam sınırı

- Kapsam yalnız `URETIM_YONERGESI.md`'deki blok tablosudur.
- **SL blok:** AHL madde sorulmaz. SL blok içinde AHL soru varsa `level: HL` olur ve blokta kalır (bugün S1.2'de 6, R1.2'de 11, R2.3'te 5, S3.2'de 12).
- **HL blok** yalnız kendi AHL kapsamını sorar.
- SL/HL sınırı Oxford Course Book (ISBN 9781382016469) gelince doğrulanacak.
- Kapsam kaynağı IB'nin resmî belgeleridir.
- `meb` alanı MEB köprü metnidir ("10. sınıf · Mol Kavramı") ya da `null`. IB sorusu MEB havuzuna girmez. Bağlam Motoru IB'de yalnız fikir kaynağıdır.

## 9. Puanlama

- **1A:** Otomatik, 1 puan, yanlış götürmez.
- **1B ve P2:** Öğrenci cevabını yazar, sonra markscheme noktalarını tek tek işaretler (öz puanlama). Bir nokta 1 puandır.
- **ECF** notlu noktada, önceki hatalı sonucu doğru yöntemle kullanan puan alır. `accept` ve `reject` notları uygulanır.
- Öğretmen öz puanlamayı düzeltebilir; düzeltilen puan esas alınır.

## 10. Kimyasız çözüm (K) uyarlaması

- Kural `Soru_Tipleri_Yazim_Standardi.md` §0.6'dadır.
- **1A:** Her soruda aranır.
- **1B ve P2:** Sorunun bütünü kimyasız çözülüyorsa kusurdur.
  - Veri okutan tek bir parça (AO3 becerisi) kusur değildir.
  - Ama hiçbir parça kimya bilgisi istemiyorsa soru yeniden yazılır.
- **09.12.2026:** IB kör cevaplarında "K:" notu yok ve K arandığına dair kayıt yok. `hat.py` HB4'ü bu yüzden "?" verir.

## 11. Telif ve kaynak

- Her sayfada: "Developed independently, not endorsed by the International Baccalaureate (IB)." Bu cümle `havuz.json`'un `uyari` alanında ve `sorular.md` ile `markscheme.md`'nin başındadır.
- IB metni, geçmiş soru ve logo kullanılmaz. Geçmiş sorular, örnek sınavlar ve ders kitapları kopyalanmaz; sayı değiştirilerek de uyarlanmaz.
- Komut fiili tanımları kendi sözlerimizle yazılır.
- İzinsiz Guide kopyası (StudyLib vb.) kaynak gösterilmez.

## 12. Künye

- **Blok üstü (`havuz.json`):** `uyari`, `block`, `title`, `status`, `data_booklet`, `items`. Blok `status`'u güncellenmez; kullanılmaz.
- **Soru:** `id`, `block`, `theme`, `level`, `dp`, `meb`, `status`, `version`, `paper` (`"1A"`, `"1B"`, `"2"`), `pool`, `command`, `ao`, `marks`, `difficulty`, `stem`, `stimulus`, `figure`, `options`, `correct`, `distractors`, `parts`, `linking`; isteğe bağlı `explanation`.
- **Kimlik:** `IB-<block, boşluksuz>-<3 haneli sıra>`, ör. `IB-S1.3HL-001`, `IB-S1.4-001`. Sıra, `items` içindeki 1 tabanlı yerle aynıdır.
- **Değerler:**
  - `ao`: AO1, AO2, AO3 ya da aralık ("AO2–AO3", en dash).
  - `difficulty`: kolay, orta, zor. Sonuç Motoru gerçek veriyle günceller.
  - `stimulus`: `null`, metin ya da `{type: "table", headers, rows}`.
  - `figure`: `null` ya da `{fig_id, dosya, durum, oncelik, tablonun_yerine}`.
  - `linking`: bağlantılı blok kodları.
- **Komut fiilleri:** `ib_kimya.json`'daki 23 fiil. Parçalarda listede olmayan write, show, distinguish, classify ve comment de geçiyor (§17).

## 13. Durum zinciri eşlemesi

| IB `status` | Ortak zincir | Anlamı |
|---|---|---|
| `taslak` | taslak | Yazıldı ya da anlamlı biçimde değişti. Kör çözülmüş ama açık bulgusu olan soru da buradadır. |
| `codex` | kör çözüldü | Codex anahtara bakmadan çözdü, ortak karar günlüğe yazıldı. |
| `inceleyici` | incelendi | IB inceleyici gördü: ilk üç blokta bütün sorular, sonra her bloktan %10. İnceleyici henüz yok. |
| `onayli` | onaylı | Kullanıcının yayın onayı. Öğrenciye yalnız bu gider. |

- Anlamlı değişiklikte `version` artar ve soru `taslak`'a döner (katalog §5.4).
- Durumu soru düzeyindeki `status`'tan say, blok `status`'undan değil.

## 14. Araçlar

| Komut | Ne yapar | Dosya yazar mı |
|---|---|---|
| `python3 standart/araclar/hat.py durum ib` | Durum, bitti ölçütü, sıradaki iş | Hayır |
| `python3 standart/araclar/ib_havuz.py dogrula ib/kimya/*/havuz.json` | Blokları denetler; hata varsa çıkış 1 | Hayır |
| `python3 standart/araclar/ib_havuz.py ozet ib/kimya` | Blok ve paper sayıları | Hayır |
| `python3 standart/araclar/ib_sinav_kur.py [--tohum n]` | 8 Mock kâğıdı + 34 Topic Test kurar (§7) | **Evet:** ib/sinavlar/*.json |
| `python3 standart/araclar/ib_sinav_kur.py --denetle` | Sınavları havuzla karşılaştırır | Hayır |
| `python3 standart/araclar/ib_havuz.py cevapsiz <havuz.json> <cikti.md>` | Cevapsız döküm | **Evet:** verilen dosyanın üzerine (şekil satırları gider) |
| `python3 standart/araclar/ib_havuz.py anahtar <havuz.json> <cikti.md>` | Markscheme | **Evet:** verilen dosyanın üzerine |

- `dogrula` şunlara bakmaz: `figure` ve SVG'nin varlığı, `theme`, `dp`, `version`, `meb`, md dosyalarının güncelliği, parça sayısı. "GEÇTİ" tam bitti demek değildir; bunları `hat.py` ve HD5 tamamlar.

## 15. Kör çözüm

- **Paket:** `sorular.md` dosyaları (cevapsız). Codex markscheme'e ve `havuz.json`'a bakmaz.
- **1. tur:** `denetim/ib/2026-12-09-ib-kor-<grup>.json`, gruplar content, krom, platin, root. Biçim `{"<klasör>": {"<no>": cevap}}`.
  - `no` "7" ya da "007" olabilir; sayıya çevrilip `items` sırasıyla eşlenir.
  - Cevap düz metin ya da `{answer, reason | issue}` olabilir.
- **2. tur:** `2026-12-09-IB-IKINCI-KOR-CEVAPLAR.json` (`{soru id: metin ya da {a, b, c, d}}`) ve `…-KARARLAR.json` (`{soru id: {pass, reason}}`).
- **`hat.py` nasıl okur:**
  - `denetim/ib/` altındaki JSON'ları değişme zamanına göre, eskiden yeniye okur. Bütün anahtarları `IB-` ile başlayan dosya soru kimliklidir; diğerleri klasör anahtarlıdır (1. tur).
  - Soru kimlikli dosyada adında KARAR geçen dosyanın kayıtları ve `pass` alanı olan kayıtlar karardır; diğer kayıtlar cevaptır.
  - Soru kimlikli cevap klasör anahtarlı cevabın yerine geçer. Aynı soruya iki dosyada cevap varsa en son değişen dosyadaki geçerlidir. `version` 2 ya da daha büyük olan soruda 1. tur cevabı sayılmaz.
  - **Sonuç bütün paper'larda `status`'tan okunur:** `taslak` açık bulgudur (`--fark`); `codex` ve sonraki durumlar kabuldür. Düzeltilen soru yeniden kör çözülüp `codex`'e geçene kadar "farklı" görünür.
  - **1A:** Harf cevap metninin başından alınır ("C", "C · …", "A ve D"). Yalnız denetim içindir: harfi `correct`'i tutmayan ama `codex` olan sorular ve harfsiz cevaplar "Not:" satırında listelenir.
  - **1B ve P2:** Cevaplar serbest metindir; karar kayıtları K notu ve kararın izi için okunur, `pass` sonucu değiştirmez.
  - **K notu:** Cevap metninde ya da karar kaydının bir metin alanında satır başında `K:` diye yazılır, ör. `"B · K: şıklardan bulunuyor"` ya da `{"pass": false, "reason": "K: …"}`. "K: yok" K sayılmaz.
- **Yeni tur:** Tarihli adla yeni dosya açılır, eski dosya silinmez.
- Olimpiyat ve üniversitede aynı iş `surum` alanı ve KARARLAR.json ile yapılır (katalog §5.2, §5.4).
- **Raporlar:** `2026-12-09-IB-KOR-DENETIM.md`, `2026-12-09-IB-IKINCI-KOR-DENETIM.md`.
- **Bilinen durum (09.12.2026):**
  - 918/918 kör çözüldü: 898 `codex`, 20 `taslak` (açık bulgu).
  - 1. tur JSON'unda üç harf kopyalama hatasıdır: IB-R1.2HL-006, IB-R2.2-009, IB-R2.2-010. Rapor bunları düzeltti, JSON düzeltmedi. `hat.py` bunları "harfi tutmayan ama kabul edilmiş" diye ayrı listeler.
  - IB-R3.4-013'te harf yok ("doğru seçenek yok"); soru `taslak`'tadır.

## 16. Görsel

- Özgün çizilir: `Gorsel_Standardi.md`; önce `gorsel_parca.py bul`, sonra `gorsel_olc.py`.
- Görünüm IB sınavı gibidir: siyah-beyaz, ince çizgi, İngilizce etiket.
- **Dosya:** `ib/kimya/<klasör>/gorseller/<fig_id>.svg`; `fig_id` = `<soru id>-F1`. Bir şekil birden çok soruda kullanılabilir.
- **Bağlantı:** `figure = {fig_id, dosya: "gorseller/<fig_id>.svg", durum: "cizildi", oncelik: "gerekli" | "iyilestirme", tablonun_yerine}`. `sorular.md`'de kökten sonra `![Figure for <id>](gorseller/<fig_id>.svg)` satırı bulunur.
- `tablonun_yerine: true` ise ve şekil tablodaki veriyi gösteriyorsa tablo silinir; kök "… shown in the graph." olur.
- `oncelik: gerekli` olan şekil çizilmeden soru demoda ya da ödevde kullanılmaz.
- Görsel yazım sırasında düşünülür (HA5). Görsel sayısı soru üzerinden sayılır: 09.12.2026'da 28 soru, 27 dosya, hepsi çizili.
- `hat.py` HB5'te yalnız `oncelik: gerekli` şekilleri sayar (09.12.2026: 4/4); `iyilestirme` şekilleri sayılmaz.

## 17. Açık sorular

1. **Blok içeriği:** Ders notu, kartlar ve öğretmen kartı 33 blokta da yazılacak mı, yoksa IB yalnız soru havuzu mu? Yazılacaksa iki ayrıntı da karar ister: `Konu_Akisi_ve_Havuz.md` §2'deki öğretmen yolu Haftalık Plan'ı da sayıyor ama pilotta yok; SL blokta `level: HL` işaretli sorular var (yönergeye uygun), SL ders notu bu AHL maddelerini işleyecek mi?
2. **İnceleyici:** IB inceleyici yok. `codex`'ten doğrudan `onayli`'ya geçilebilir mi? Geçilemezse hiçbir soru öğrenciye gidemez.
3. ~~**Sınavlar**~~ **Kapandı (10.12.2026):** FeWrite'ta kuruldu (§7).
4. **PDF:** İngilizce A4 PDF istenecek mi?
5. **K taraması:** 918 soru K için taransın mı? 2. tur K kuralından sonra yapıldı ama "K:" notu yazılmadı.
6. **Şekil satırları:** `ib_havuz.py cevapsiz` şekil satırlarını da yazacak biçimde güncellensin mi?
7. **Komut fiilleri:** Liste mi genişlesin (write, show, distinguish, classify, comment), sorular mı düzelsin?
8. **Parça sınırı:** IB-R2.1-020, IB-R2.2-019, IB-S1.2-020, IB-S1.3-019 ve IB-S1.4-011 (1B, 5 parça) ile IB-R2.2HL-023 (P2, 6 parça) sınırı aşıyor. Sorular mı bölünsün, sınır mı değişsin?
9. **Kopyalama hatası:** 1. tur JSON'undaki üç harf düzeltilsin mi?
10. **Rapordaki bağlantılar:** 1. tur raporu izinsiz Guide kopyalarına bağlantı veriyor. Temizlensin mi?
