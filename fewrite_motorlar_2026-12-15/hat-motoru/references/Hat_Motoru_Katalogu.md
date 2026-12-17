# Hat Motoru Kataloğu

**Durum:** ✅ Onaylı (09.12.2026). Taslak ve gerekçe: `Hat_Motoru_Taslak_Onay.md`. Skill: `skills/hat-motoru/`.

**Hat:** MEB sınıflarının dışındaki her ürün çizgisi. Bugün üç hat var: `olimpiyat` (Kimya Olimpiyatı), `ib` (IB Kimya), `universite` (Üniversite Kimyası).
**Blok:** Hattın en küçük yazım birimi: olimpiyat bloğu, IB bloğu, üniversite dersinin bölümü. Birden çok blok yazılacaksa her blok bir alt ajana gider; tek blok ana oturumda yazılır.
**Profil:** Hatta özgü kurallar `standart/brans/<hat>/Hat_Profili.md` dosyasındadır. Bu katalog ortak kuralları, profil hattın farklarını verir. İkisi çelişirse profil geçerlidir; çelişkiyi günlüğe yaz.

## 1. Çalışma biçimleri

| Biçim | Kullanıcının sözü | İş | Kullanıcıya sorulan |
|---|---|---|---|
| **Kur** | "kimya olimpiyatı için sınıf açalım", "IB nedir, araştır", "yeni bir program ekleyelim" | §3 | konu akışı (1. onay), pilot blok (2. onay) |
| **Doldur** | "Fizikokimya 2'yi de aynı şekilde doldur", "S1.4'ü yaz", "18 bloğu doldur", "sormadan tamamını doldur" | §4 | yeni ders ya da blokta bölüm tablosu ("sormadan" denmediyse); blok zaten yazılıysa ne istendiği; bitince durum ve en çok 3–5 karar |
| **Denetle** | "Codex'in bulgularını işle", "kör çözüm sonuçları geldi", "ikinci okuma yap" | §5, §6 | anlaşılamayan farklar, iki görüşle |
| **Sınav** | "havuzdan vize kur", "Tıp finali", "mock kur", "tam deneme" | §7 | — |
| **Durum** | "olimpiyat ne durumda", "kaç blok bitti", "olimpiyatta nerede kaldık", "sence bitti mi" | `hat.py durum`, §10 | — |
| **Teslim** | "Codex nasıl alacak", "Codex'e ne diyeyim", "PDF'ye geçelim" | §9 | yayın onayı |

## 2. Her başlayışta

1. `ORTAK_GUNLUK.md`'nin son birkaç kaydını oku. Hattın dosyalarında başka bir oturumun ya da Codex'in "devam ediyor" kaydı varsa o dosyalara dokunma; gerekirse kullanıcıya sor.
2. `python3 standart/araclar/hat.py durum <hat>` çalıştır: blokların aşaması, bitti ölçütü (§10) ve sıradaki iş.
3. Hattın profilini oku. Yazmadan önce profilin gösterdiği yönergeyi, profilin yönerge için yazdığı düzeltmeleri ve pilot bloğu da oku.
4. Dosya değiştireceksen kendi "devam ediyor" kaydını aç ve dosyaları yaz.

## 3. Kur (yeni hat)

1. **Araştır, anlat.** Sınavın biçimini, aşamalarını ve resmî kaynaklarını bul. Kullanıcı konuyu bilmiyorsa kısaca öğret.
2. **Kaynak.** Yalnız yasal kaynak kullan: resmî belge, satın alınan kitap, açık lisanslı içerik. Korsan PDF ve izinsiz kopya kullanılmaz, kaynak olarak da gösterilmez. Çıkmış sınavlardan yalnız tür, düzey ve konu payı çıkarılır (Motorları Eğit'in öğrenme raporu). Soru, sayı ve metin kopyalanmaz.
3. **Codex'e ekran istemi.** Kullanıcıya, FerrumOne'da sınıfı kurdurmak için Codex'e yapıştıracağı kısa istemi ver. Codex var olan bir hattı örnek alır, içerik uydurmaz, boş sekmede "Hazırlanıyor" yazar, ekranı 320, 360 ve 390 px'de dener.
4. **Demo ve öneri.** Demonun öğrenci, öğretmen ve havuz ekranlarına bak. Konu akışını, blok yolunu, sınav takvimini ve havuz künyesini tek sayfada göster. **1. onay.**
5. **Profil ve yönerge.** Onaydan sonra konu akışını ve `Hat_Profili.md`'yi (§12) `standart/brans/<hat>/` altına yaz. Ajan yönergesini ve derleme betiğini hazırla. Program sınırı değişiyorsa (ör. olimpiyatta hesabın serbest olması, M5) Motorları Eğit'in K0 akışıyla onay al.
6. **Pilot blok.** Bir bloğu baştan sona yaz, derlemeden geçir, cevapsız paketi Codex'e ver. Pilot, diğer blokların biçim örneğidir. **2. onay.**
7. **Doldur** (§4).

## 4. Doldur

### 4.0 Başlamadan

- **Blok zaten yazılı.** `hat.py` bloğu derlemeden geçmiş gösteriyorsa yazma. Durumunu tek cümleyle söyle (soru sayısı, kör çözüm, eksik belge) ve üç yoldan hangisinin istendiğini sor. Hangisi seçilirse seçilsin önce günlüğe kayıt açılır.
  - **Eksik belge:** Profilin blok içeriği listesindeki (profil §5) eksik dosyalar yazılır; sorular değişmez.
  - **Yeniden yazım:** Yalnız kullanıcı açıkça isterse. Değişen soru §5.4'ten gider: taslağa döner, sürümü artar, yeniden kör çözülür.
  - **Kapsam ya da düzey değişikliği** (ör. IB'de SL bloğa HL eklemek): yeni tasarımdır; aşağıdaki gibi önce tablo gösterilir.
- **Yeni ders ya da blok.** Konu akışında yoksa yeni tasarımdır. Bölüm tablosunu (klasör, modül, hafta, köprü, fakülte kapsamı) göster, onay al; kullanıcı "sormadan" dediyse tabloyu yaz ve raporda ilk karar yap. Köprünün kaynağı da tabloda yazılır: lise mi, önceki ders mi (üniversitede profil §6). Bir sütun ya da ders başlığının altında tek satır yeter. Ajanlardan önce konu akışını, betik tablolarını ve profilin ders ve blok tablolarını güncelle (profil §14). Bu dosyalardan biri başka bir oturumun açık kaydındaysa dokunma; izni tablo onayıyla aynı mesajda iste. Kullanıcı "sormadan" demiş olsa da bu izin sorulur (AGENTS.md).
  - **Karar (09.12.2026, K4):** "Aynı şekilde doldur" sözü yeni dersin bölüm tablosu için onay sayılmaz. Tablo önce kullanıcıya gösterilir; tek satırlık onay yeter.
- **Ortak ölçüler.** Ana oturum ajanlardan önce sabit listesini (HD7), başlık biçimlerini (ör. klasik problem ve köprü başlığı, köprü alanının ne taşıyacağı), biçim örneği bloğu ve aynı konuyu işleyen blokların listesini (HD2) sabitler. Biçim örneği pilot blok ya da profilin gösterdiği bloktur; örneğin sabitler satırı kopyalanmaz, profilin sabit listesi kullanılır.

### 4.1 Ajana verilenler

Birden çok blok yazılacaksa her blok bir alt ajana gider; tek blok ana oturumda yazılır. İki ajan aynı dosyaya yazmaz. Ajana şunlar verilir:
- yönergenin tamamı (özeti değil), profilin yönerge için yazdığı düzeltmeler ve profilin yolu;
- blok kimliği ve klasörü, alt başlıklar, modül ve hafta; üniversitede fakülte kapsamı;
- pilot ya da biçim örneği bloğun yolu;
- §4.0'da sabitlenen ortak ölçüler, her ajana aynı metinle;
- Türkçe hatlarda bağlamlı soru için Bağlam Motoru (§13);
- HA1–HA8, aynen.

### 4.2 Ajan kuralları

- **HA1** Yalnız kendi blok klasörüne yazar. Başka bloğa, günlüğe, git'e ve araç betiklerine dokunmaz.
- **HA2** Üretici betiği `<blok>/_uretim/` altında, blok adıyla tutar (`uret_<blok>.py`). Ortak klasörde betik çalıştırmaz.
- **HA3** Her sayıyı ve her çeldirici değerini `python3 -I` ile hesaplar. Çeldiricinin değeri, gerekçesinde adı konan hatadan çıkar.
- **HA4** Künyede profildeki alanların dışında alan açmaz. Başlıkları ve kimlikleri profildeki biçimde yazar.
- **HA5** Görseli soruyla birlikte düşünür. Gereken yerde `python3 standart/araclar/gorsel_parca.py bul <söz>` ile hazır parça arar ve tarifi yazar. Tarif de kök de cevabı vermez.
- **HA6** Betiğin ürettiği dosyaları (soru ve anahtar dökümleri) elle yazmaz.
- **HA7** Derleme GEÇTİ diyene kadar düzeltir. Sonra soruları anahtara bakmadan yeniden çözer. İki doğru, doğrusuz, eksik veri, bilimsel hata ve kimyasız çözüm (K) arar.
- **HA8** Raporuna düzelttiklerini ve emin olmadığı noktaları soru numarasıyla yazar.

### 4.3 Ana oturum

- Her ajan bitince hattın derleme betiğini yeniden çalıştır.
- Ajanların şüpheli dediklerini hattın denetim klasöründeki `BAKILACAKLAR.md`'ye topla. İki doğrulu ya da doğrusuz olma riski olanı hemen düzelt.
- Kullanıcı "sormadan doldur" dediyse araya soru sokma; kararları rapora biriktir.
- Derleme ve kurucu betiklerin `--hepsi` seçeneği başka kayıtların dosyalarını da yeniden yazar. Yalnız kendi blok ya da dersinle çalıştır; salt okumak için `hat.py durum` kullan.

### 4.4 Toplu öz denetim

Bütün bloklar bitince:

- **HD1 Derleme.** Hattın derleme betiği bütün bloklarda GEÇTİ diyor.
- **HD2 Tekrar.** Blok içinde ve bloklar arasında aynı soru da, aynı problemi başka sözle (aynı veri, aynı doğru cevap) soran soru da yok: `hat.py durum <hat> --tekrar`. Aynı kalıpla başka madde soran kardeş sorular tekrar değildir. Listedeki iki sayı kelime ve veri benzerliğidir (0–1); liste şüphedir, okunur. Doldur'da yeni bloklara değen her çifte karar verilir; yalnız eski bloklar arasındaki çiftler açık kalabilir ve rapora yazılır.
- **HD3 Çeldirici değeri.** Her sayısal çeldirici, gerekçesindeki hatayla yeniden hesaplanınca şıktaki değeri veriyor. Ana oturum her bloktan sayısal soruların bir örneklemini ve ajanın şüpheli dediği her soruyu `python3 -I` ile yeniden hesaplar.
- **HD4 Sızıntı.** Görsel tarifi, tablo başlığı ya da kök cevabı vermiyor.
- **HD5 Künye.** Bütün sorularda aynı alanlar, aynı yazım; fazla ya da eksik alan yok. Modül ve hafta konu akışıyla tutuyor.
- **HD6 Kapsam.** Profilin kapsam satırına uyuluyor: SL soruda AHL yok, köprü sorusu MEB sınırında, plan saati konu akışıyla aynı.
- **HD7 Sabitler.** Aynı derste ya da blokta bir büyüklük tek değerle kullanılıyor (ör. 298,15 K, Trouton sabiti).
- **HD8 Ölçüler.** Satır, kart ve soru sayıları profildeki aralıkta.
- **HD9 Dağılım.** Harf, zorluk, olumsuz kök ve görsel sayıları profildeki sınırda; dört soru üst üste aynı cevap yok.
- **HD10 Örnek okuma.** Her bloktan en az iki soru ve ajanların şüpheli dediği her soru anahtara bakmadan çözüldü.

## 5. Denetle

### 5.1 Kör çözüm

Soruyu yazmayan çözer: Codex ya da yazımda bulunmamış temiz bir alt ajan. Cevapsız paket hattın biçimiyle hazırlanır (profil, "Kör çözüm"). Codex'e verilecek istemin kalıbı:

```text
<Hat> kör çözüm: <paket ya da klasör>. Cevap anahtarına ve havuz JSON'una bakmadan çöz.
Cevapları <cevap dosyası> dosyasına <biçim> olarak yaz. Kusur görürsen not alanına tek cümleyle yaz.
Aranacak kusurlar: iki doğru, doğru yok, eksik veri, bilimsel hata, şıkkı vermeyen çeldirici gerekçesi, cevabı ele veren görsel ya da kök, kimyasız çözüm (doğru seçenek kimya bilmeden kesin bulunuyorsa not "K: …" diye başlar).
Raporunda kimyasız çözümü aradığını ve kaç soruda bulduğunu yaz.
Bitince günlüğe kayıt aç ve "Haber: Claude" yaz.
```

Kimyasız çözümün hatta uyarlanışı profildedir. Kural metni: `Soru_Tipleri_Yazim_Standardi.md` §0.6.

### 5.2 Farkları işleme

- Kör cevaplar anahtarla karşılaştırılır. Her fark ve her not için karar yazılır: kabul (soru düzeltilir) ya da ret (gerekçesiyle). Kararlar `denetim/<hat>/` altında tutulur.
- **Karar dosyası (09.12.2026, K3):** Olimpiyat ve üniversitede kör cevabın anahtarı tutmadığı her soru karar dosyasına yazılır: `denetim/<hat>/<tarih>-<hat>-KARARLAR.json`. Biçim: `{"<Klasor>": {"<no>": {"karar": "anahtar_dogru" | "soru_duzeltildi", "gerekce": "…", "surum": n}}}` (köprü numarası "K3"). `anahtar_dogru` aynı sürümdeki farkı kapatır; `hat.py` onu tutmuş sayar ve Not satırında sayar. `soru_duzeltildi` farkı kapatmaz: soru düzeltilir, `surum` artar, yeniden kör çözülür. Dosya adında KARAR geçtiği için `hat.py` onu kör cevap saymaz. IB kendi karar dosyasıyla devam eder.
- K eleştirisi tartışmalıysa üç bakışla oylanır: kimya bilmeyen çözücü, öğretmen, hattın programı. En az ikisi haklı derse soru yeniden yazılır (Denetim Kataloğu, S6).
- Anlaşılamayan farklar kullanıcıya iki görüşle, kısaca sunulur.

### 5.3 İkinci kör okuma

Yayından önce ya da kullanıcı isteyince yapılır. Temiz alt ajanlar 3–6 bloktan oluşan grupları anahtarsız çözer. Her çeldirici değerini yeniden hesaplar, K'yi arar ve Codex'in notlarını tartar. Her ajan yalnız kendi grubuna yazar ya da yama verir; yamayı ana oturum uygular.

### 5.4 Değişen soru

Kökü, şıkları, cevabı ya da verisi değişen soru taslağa döner, sürümü artar ve yeniden kör çözülür. Noktalama ve biçim düzeltmesi soruyu taslağa döndürmez.

**Soru sürümü (09.12.2026, K2):** Olimpiyat ve üniversitede her soruda `surum` alanı bulunur (tam sayı; yoksa 1). Sorunun kökü, verisi, şıkları ya da cevabı değişince `surum` bir artar. Kör cevap dosyası çözdüğü sürümü yazar: `"7": {"cevap": "B", "surum": 2}` (sürüm yazılmazsa 1 sayılır). `hat.py` sorunun sürümünden eski kör cevabı saymaz; soru "çözülmemiş" görünür. IB'de aynı iş `version` alanıyla yapılır.

### 5.5 Mühür

Kör çözümden geçmeyen soru basılmaz ve öğrenciye gitmez. `denetim.py` hat sorularını mühürleyene kadar (§14) "kör çözüldü" bilgisi hattın kendi izinden okunur (profil, "Kör çözüm").

## 6. Görsel

- Görselin yeri soru yazılırken belirlenir (HA5). Veri tablosu yetiyorsa görsel eklenmez.
- Tarif profildeki alana yazılır: ne çizilecek, hangi değerler kullanılacak, ne gösterilmeyecek.
- Codex Görsel Motoru'yla çizer. Gelen SVG `gorsel_olc.py` ile ölçülür ve tarayıcıda soruyla yan yana incelenir. Cevabı ele veren görsel geri döner.
- Görsel bloğun `gorseller/` klasörüne bağlanır. Gerekli görseli çizilmemiş soru öğrenciye gitmez.
- Kalite `Gorsel_Standardi.md`'ye uyar ve Orbital 1. Aşama'nın altına düşmez. Çizimler özgündür.

## 7. Sınav kurma

- Sınavı hattın kurucu betiği havuzdan kurar (profil). Elle seçimde de aynı kurallar geçerlidir.
- Bir soru tek sınavda kullanılır; profil başka bir şey demiyorsa ödev soruları sınava girmez.
- Konu payı konu akışından gelir: hafta ya da ders saati ağırlığı. Zorluk ve harf dengesi profildedir.
- Kurulan sınavın çıktısı okunur: harf dağılımı, zorluk, konu, parçalı ya da klasik problemin doğru ayrılması, veri sayfası.
- Kurucu dengeyi tutturamıyorsa sınav elle yamanmaz; kurucunun kuralı düzeltilir ve sınav yeniden kurulur.

## 8. Havuz ve durum zinciri

Ortak zincir: **taslak → kör çözüldü → incelendi → onaylı**.

| Durum | Anlamı |
|---|---|
| taslak | Yazıldı, derlemeden geçti. |
| kör çözüldü | Yazmayan çözdü, anahtar tuttu, notlar kapandı. |
| incelendi | İkinci kör okuma ya da uzman inceleyici gördü (IB'de IB öğretmeni). |
| onaylı | Kullanıcı onayladı. Öğrenciye yalnız onaylı gider. |

- Hattın kendi durum adları profilde bu zincire eşlenir.
- Demoda onaysız içerik "Örnek içerik · taslak" etiketiyle görünür ve ödev olarak atanamaz.
- Havuz dosyası hattın kurucu betiğiyle yeniden kurulur, elle düzenlenmez.

## 9. Teslim

- Codex'in işi: kör çözüm, görsel, DZ11 çözümsüz ve çözümlü A4 PDF, FerrumOne demosu. Codex kendiliğinden çalıştırılmaz.
- Teslimde iki şey yazılır: günlükte "Haber: Codex" satırı ve kullanıcının Codex'e yapıştıracağı kısa istem (`text` kod bloğu). İstemde ne yapılacağı, hangi dosyaların kullanılacağı, sonucun nereye yazılacağı ve bitince ne yazılacağı bulunur.
- PDF yalnız onaylı DZ11 tasarımıyla (`cozum_pdf.py`) basılır ve Denetim Motoru'nun PDF kapısından geçer. Profildeki telif notu her sayfada bulunur.
- Yayın (canlı site, öğrenciye açma) yalnız kullanıcının açık onayıyla yapılır.

## 10. Bitti ölçütü

"Sence bitti mi" sorusu bu listeyle cevaplanır. `hat.py durum <hat>` her maddeyi ✓ (tamam), ✗ (eksik) ya da ? (iz yok ya da karar bekliyor) diye verir. Cevaba çıktının "Not:" satırları ve profil §17'deki açık sorular da eklenir.

| Kod | Ölçüt | `hat.py` nasıl bakar |
|---|---|---|
| HB1 | Bütün bloklar derlemeden geçti. | Zorunlu dosyalar, soru sayısı ve hattın salt okuyan denetimi (olimpiyat ve üniversitede `blok_derle.py` `denetle`, IB'de `ib_havuz.py` `dogrula`). |
| HB2 | Bloklar arasında tekrar yok. | Blok içinde ve bloklar arasında kök, şık ve doğru seçeneğin kalıbı ve verisi (sayı, formül, ad). Aynı problemi başka sözle soran çift de yakalanır. Liste şüphedir (`--tekrar`); okunup karar verilir. Tekrar olmadığına karar verilen çift `standart/brans/<hat>/tekrar_kabul.txt`'ye `A ~ B | gerekçe` satırıyla yazılır. |
| HB3 | Her soru, yazmayan biri tarafından anahtarsız çözüldü; farklar kapandı. | Kör cevap dosyasındaki harf bugünkü anahtarı tutuyor mu (IB'de soru durumu). Yalnız harfe bakar: kör dosyadan sonra değişen bloklar "Not:" satırında yazılır, oradaki değişen sorular §5.4'e göre yeniden kör çözülür. Tutmayanların listesi: `--fark`. |
| HB4 | Kimya bilmeden çözülen soru yok. | Kör çözüm notlarındaki "K:" kayıtları ve K aramasının izi: `denetim/<hat>/` altındaki bir raporda "kimyasız" sözü. İz, Codex'in raporunda kimyasız çözümü aradığını yazmasıyla oluşur (§5.1). |
| HB5 | Gerekli görseller çizildi ve bağlandı. | Görsel tarifi ve SVG dosyası. |
| HB6 | Sınavlar kuruldu; denge tuttu. | Sınav dosyaları; sınavdaki soru havuzdakiyle aynı mı (bayat), sahipsiz soru var mı, aynı soru birden çok sınavda mı (§7). Sınav dosyası FeWrite'ta değilse ?. Zorluk, harf ve soru sayısı dengesini ölçmez; o, sınav kurulunca okunur (§7). |
| HB7 | Havuzdaki durumlar güncel; öğrenciye yalnız onaylı gidiyor. | IB'de soru düzeyindeki `status`; olimpiyat ve üniversitede soru başına durum alanı yok, durum kör sonucundan çıkarılır (profil §13). |
| HB8 | İstenen PDF denetimden geçti. | Hattın kökü altında bir PDF var mı. Denetimden geçip geçmediğine `hat.py` bakmaz; denetim kaydına elle bakılır. |
| HB9 | Günlükte hatta ait açık kayıt yok. | `ORTAK_GUNLUK.md`: "Dosyalar" satırı ya da metni hatta değen "devam ediyor" kaydı. Hattın profilini ya da betiğini değiştiren kayıt da sayılır. |
| HB10 | Dizgi kusuru yok (Hat_Kalite_Standardi HK1–HK2). | `hat_dizgi.kusurlar`: kök, seçenek ve açıklamada `_`, `^`, LaTeX ya da Markdown tablo. |
| HB11 | Her blok görsel oranı tabanında (HK4). | Görselli: `cizim`, `gorsel`, `gorsel_tarifi` ya da IB `figure`; tablolu: `tablo` ya da veri tablosu uyaranı. Hedef blok önekine göre `hat.py` HK4 tablosunda. |

## 11. Kusur defteri

| Tarih | Hat | Ne oldu | Kural |
|---|---|---|---|
| 09.12.2026 | Olimpiyat | Paralel ajanlar ortak klasörde aynı adlı betiği çalıştırdı; bir bloğun soruları ezildi. | HA1, HA2 |
| 09.12.2026 | Üniversite, IB | Üretici betikler geçici klasörde kayboldu. | HA2 |
| 09.12.2026 | Olimpiyat, IB | Bloklar arasında aynı kök çıktı (MO ve Çözeltiler; S3.2). | HD2 |
| 09.12.2026 | Olimpiyat | Onlarca soruda çeldirici gerekçesi şıktaki değeri vermiyordu. | HA3, HD3 |
| 09.12.2026 | Olimpiyat | Görsel tarifi ya da kök cevabı veriyordu (Bağ 36–37, MO 20). | HA5, HD4 |
| 09.12.2026 | Üniversite | Künye alanları ajandan ajana değişti. Problem başlığı beş biçimde yazıldı; sınav kurucu anahtarı soru sandı. | HA4, HD5 |
| 09.12.2026 | IB, Olimpiyat | SL soruya AHL konu girdi. Plan, haftada 3 ders saatiyle yazıldı. | HD6 |
| 09.12.2026 | Üniversite | Aynı derste 298 K ile 298,15 K, Trouton sabiti için 85 ile 88 kullanıldı. | HD7 |
| 09.12.2026 | Üniversite | TUS ders notu satır sınırını aştı. | HD8 |
| 09.12.2026 | IB | Görseller yazımda düşünülmedi; 27 şekil sonradan istendi. | HA5 |
| 09.12.2026 | Üniversite | İlk Fen vizesine zor soru düşmedi, harfler dengesizdi. | §7 |

## 12. Profil şablonu

Her `Hat_Profili.md` şu başlıkları taşır. Yeni hat açılırken boş başlık bırakılmaz; bilinmiyorsa "karar bekliyor" yazılır.

1. Kimlik: ad, kısaltma, FerrumOne'daki yeri, kullanıcı kararları ve tarihleri
2. Belgeler: kuralların asıl kaynağı olan dosyalar
3. Dil ve biçim
4. Birim ve klasörler: blokların yeri, blok sayılmayan klasörler
5. Blok içeriği ve ölçüler
6. Soru biçimi ve dağılım
7. Sınavlar
8. Kapsam sınırı
9. Puanlama
10. Kimyasız çözüm (K) uyarlaması
11. Telif ve kaynak
12. Künye
13. Durum zinciri eşlemesi
14. Araçlar: komutlar, hangisi dosya yazar
15. Kör çözüm: paket, cevap dosyası, eşleştirme
16. Görsel
17. Açık sorular

## 13. Diğer motorlarla sınır

- MEB sorusu, testi, denemesi ve bölümü soru, test, deneme ve bölüm motorlarının işidir. Hat sorusu MEB havuzuna girmez.
- Kör çözüm, mühür ve PDF kapısı Denetim Motoru'ndadır. Kusur listesi aynıdır; kimyasız çözüm (K) de içindedir.
- Görsel için Görsel Motoru kullanılır (`gorsel_parca.py bul`, `gorsel_olc.py`). Çizimi Codex yapar.
- Yeni kaynak, çıkmış sınav ya da kural değişikliği Motorları Eğit'e gider.
- Bağlam: Türkçe hatlarda Bağlam Motoru kullanılır; IB'de yalnız fikir kaynağıdır.
- Sınıf sonuçları Sonuç Motoru'yla işlenir.

## 14. Açık işler

Çalışan oturumlar bitince ve kullanıcıya sorularak yapılır:

- Derleme, tekrar taraması, sınav kurma ve havuz kurma tek `hat.py` altında birleşir. Hatta özgü değerler profilden gelir.
- `denetim.py` hat sorularını da paketler, işler ve mühürler.
- Yönergeler `standart/brans/<hat>/` altına taşınır; `skill_derle.py` onları skill'e kopyalar.
- Kodu Codex inceler.

Kullanıcının kararını bekleyenler (bütün hatlar; karar gelene kadar bugünkü uygulama sürer):

- **Kapandı (09.12.2026):** Kör durumu ve sürüm: `surum` alanı ve kör cevapta sürüm (§5.4, K2). Eski soru: **Değişiklikten sonra kör durumu:** Kör cevap dosyası, sorunun hangi hâlini çözdüğünü göstermiyor; `hat.py` yalnız harfe bakar. Soru başına sürüm ya da durum alanı mı açılsın (IB'deki `version` ve `status` gibi), yoksa cevap dosyasına sorunun kısa özeti mi yazılsın?
- **Kapandı (09.12.2026):** `KARARLAR.json` tutulur (§5.2, K3). Eski soru: **Kapanan farklar:** Olimpiyat ve üniversitede de IB'deki gibi makine okunur karar dosyası (`KARARLAR.json`) tutulsun mu? Tutulmazsa kapanan farklar `hat.py`'de açık görünür.
- **Kör dosya adı:** Tek kalıp kullanılsın mı: `denetim/<hat>/<tarih>-<hat>-kor-<kapsam>.json`? Karar dosyası adı artık belli (§5.2); bu madde yalnız kör dosya adı için açık kalır. Bugün `hat.py` dosyaları değişme zamanına göre sıralar; aynı soruya iki dosyada cevap varsa en son değişen dosyadaki geçerlidir.
- **K oylaması (§5.2):** Üç bakışla oylama ana oturumda mı yapılsın, yoksa AGENTS.md'deki alt ajan kuralına bunun için istisna mı yazılsın?
- **Kapandı (09.12.2026):** "Aynı şekilde doldur" onay sayılmaz; tablo gösterilir, tek satırlık onay yeter (§4.0, K4). Eski soru: **"Aynı şekilde doldur":** Bu söz, yeni dersin bölüm tablosunu onaylamış sayılır mı? Bugün sayılmaz; tablo gösterilir (§4.0).
