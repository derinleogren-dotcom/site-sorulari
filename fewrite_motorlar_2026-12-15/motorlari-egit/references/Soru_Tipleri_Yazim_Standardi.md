# Soru Tipleri Yazım Standardı

**Sürüm:** 1.0 taslak (tip tanımları onaylandı 06.12.2026; örnek turu bekleniyor) · ÖSYM dizgisi (0.7, ÖY kuralları) eklendi 13.12.2026
**Kapsam:** Ders bağımsız. Örnek ve notlar kimyadan (pilot branş).
**İlişkili dosya:** `soru_tipleri.json` (özet veri), `Soru_Tipi_Kartlari.html` (görsel kartlar)

Bu belge, bir soru yazarının ya da yapay zekâ beceresinin (skill) her soru tipini **tek başına, aynı kalitede** yazabilmesi için gereken kuralları içerir. Her tip aynı şablonla anlatılır:

> **Amaç · Anatomi · Kabul edilen kökler · Yasak olanlar · Seçenek kuralları · Çeldirici üretimi · Zorluk ayarı · Uygun uyaranlar · Tipe özgü kontrol**

---

## 0. Ortak kurallar (her tip için geçerli)

### 0.1 Bir sorunun parçaları

| Parça | Görevi | Kural |
|---|---|---|
| **Giriş / bağlam** | Durumu, veriyi, deneyi sunar | Çözüm için gerekli olmayan ayrıntı yok. Bilgi buraya yazılır, köke değil. |
| **Uyaran** | Tablo, grafik, görsel, düzenek | Metni tekrar etmez; metinde olmayan veriyi taşır (set ve keşif sahnesi hariç). |
| **Öncüller / liste** | (Varsa) numaralı yargılar, eşleştirme listeleri | Her madde tek yargı. Benzer uzunlukta. |
| **Kök** | Öğrenciden istenen işi söyler | **Kalın** yazılır. Genellikle "Buna göre …" (virgülsüz, ÖY-K4) ile bağlanır. Tek bir soru içerir. Öncüllü soruda öncül öncesi giriş ve kapanış ikisi de kalındır (ÖY-K1, K2; 0.7). |
| **Seçenekler** | A–E, 5 seçenek | Benzer uzunluk ve dil yapısı; tek kesin doğru. |
| **Çözüm notu** | Cevap + kısa gerekçe + her çeldiricinin hangi yanılgıdan geldiği | Havuzda zorunlu, öğrenciye gösterilmez. |

### 0.2 Zorluk düzeyleri (tüm tiplerde ortak ölçüt)

| Düzey | Tanım | Tipik iş |
|---|---|---|
| **K – Kolay** | Tek adım; doğrudan bilgi ya da doğrudan veri okuma | Tanımı tanıma, tablodan bir değer okuma, tek formüllü hesap |
| **O – Orta** | İki adım; veriyi okuyup bir bilgiyle birleştirme | Grafikten okuyup ilkeyi uygulama, iki dönüşümlü hesap |
| **Z – Zor** | Üç ve daha fazla adım; ters işlem, çok değişken, yeni duruma aktarma | Sonuçtan başlangıca gitme, iki ilkeyi birlikte kullanma, rutin olmayan bağlam |

Zorluğu **metni uzatarak ya da dili karmaşıklaştırarak artırmak yasaktır.** Zorluk yalnızca zihinsel adım sayısıyla artar.

### 0.3 Çeldirici kaynakları (genel havuz)

Her çeldirici, aşağıdaki kaynaklardan birine dayanmalı ve çözüm notunda bu kaynak yazılmalıdır:

1. **Kavram yanılgısı:** öğrencilerde bilinen yanlış düşünce. Kimya örneği: "Katalizör ΔH'yi düşürür."
2. **Eksik adım:** doğru yol ama bir adım atlanmış. Kimya örneği: mol oranında katsayıyı kullanmamak.
3. **Ters ilişki:** artar ↔ azalır, doğru orantı ↔ ters orantı.
4. **Kapsam hatası:** her zaman doğru olmayanı "kesin" sanmak; özel durumu genellemek.
5. **Karıştırılan kavram:** yakın iki kavramı değiştirmek. Kimya örnekleri: atom ↔ molekül, kütle ↔ mol, izotop ↔ izoton.
6. **Birim / dönüşüm hatası:** g ↔ kg, mL ↔ L, °C ↔ K.
7. **Veri okuma hatası:** grafikte yanlış eksen, tabloda yanlış satır.
8. **Doğru ama ilgisiz bilgi:** kendi başına doğru olan ama verilen veriden çıkmayan ya da sorulanı açıklamayan yargı. Tek doğru cevap kalsın diye kök kaynağı daraltır ("yalnız grafiğe göre").

"Bariz yanlış" (konuyu bilmeyen birinin bile eleyeceği) seçenek yazılmaz.

**Editör kaydı.** Her çeldirici için kaynak türünü ve öğrencinin hangi düşünme veya işlem adımlarıyla o seçeneğe ulaşacağını yaz. İncelemede bu adımları yeniden izle ve ulaşılan seçeneği doğrula. Öğrenci yanıtlarında görülen örneklerde gözlemin dayanağını belirt. Öğrenci verisi olmayan gerekçeyi aday olarak kaydet. Bu kayıt havuz içindir. [Yöntem dayanağı: DiVERT](https://aclanthology.org/2024.emnlp-main.512/).

### 0.4 Cevap ve dizgi

- Doğru cevap harfi havuz genelinde dengelenir (100 soruda her harf 20).
- ~~Seçenekler iki satıra dağılır: `A) B) C)` / `D) E)`. Uzun seçenekler alt alta yazılır.~~ **ÖSYM 2026'ya göre güncellendi (13.12.2026):** seçenekler uzunluğa göre dört dizilimden birine dağılır: tek satır 5'li, 3+2 (D ve E kaydırılmış), 2+2+1 (E ortada), tek sütun (ÖY-S2, S5; ayrıntı 0.7).
- Sayısal seçenekler küçükten büyüğe sıralanır.
- ~~Olumsuz kelime (yanlış, değildir, ulaşılamaz) **altı çizili ve kalın** yazılır.~~ **ÖSYM 2026'ya göre güncellendi (13.12.2026):** kökte olumsuzluğu taşıyan sözcük **kalın ve altı çizili** yazılır (değildir, ulaşılamaz, yoktur, `yanlıştır` yüklemi; yüklem dışında olumsuzluğu taşıyan sözcük de, ör. "… olmadığı görülür?" kökünde yalnız "olmadığı"). Soru işareti çizilmez. "yanlış kullanılmıştır", "yanlışlık / yazım yanlışı yapılmıştır", "farklı" gibi olumlu yüklemli kalıplar ve "kesinlikle" çizilmez (ÖY-V1–V4). "hatalıdır" çizilir (ÖY-V1; kullanıcı kararı 14.12.2026): `__hatalıdır__`; yapı olarak "yanlıştır" ile aynıdır, ÖY-V2 istisnası değildir.
- Seçenek harfi (`A)`) ve seçenek metni **normal** ağırlıktadır, kalın değildir (ÖY-S1).
- Kimyasal gösterim: hâl belirteçleri `(g) (s) (k) (suda)`, tersinir tepkime `⇄`, ondalık virgül `0,25`, bilimsel gösterim `6,02 × 10²³`.
- Gerekli sabitler ve atom kütleleri soru içinde, kökle aynı satırda parantezle verilir: `(H: 1, C: 12, O: 16)`.

### 0.5 Etiketler (her soruda zorunlu)

`Sınıf · tür (T01–T03 ya da Sözel) · Tip · zorluk (K/O/Z) · beceri kodu · öğrenme çıktısı kodu · cevap · çözüm notu`

### 0.6 Soru kimya ölçer (kimyasız çözüm yasağı)

**Kural.** Kimya bilmeyen ama okuduğunu anlayıp dört işlem yapabilen biri doğru seçeneği kesin buluyorsa soru basılmaz. Şu sorular yeniden yazılır: yalnız tablo ya da grafik okutan, dört işlemle biten, sağduyuyla çözülen ya da cevabı metinde yazan.

**İstisnalar:** güvenlik, öğrenme çıktısının konusu olan değişken kontrolü ve tanecik modelinde sayma (atom, molekül, iyon). Gündelik nesneleri ya da işlem adımlarını saymak istisna değildir.

**Sınama.** Soruyu yazınca bir kez de kimya bilmeyen biri gibi çöz. Yalnız şunları kullan: metin, tablo, grafik, kökte verilen kural, dört işlem ve gündelik bilgi. Doğru seçeneğe kesin ulaşıyorsan soru kimya ölçmüyordur.

**Düzeltme yolları**
- Tablo ve grafik yalnız okutulmaz. Verinin nedeni ya da veriden kimyayla yapılan bir tahmin sorulur (ör. ölçülmemiş bir bağın uzunluğu).
- Çözüm için gereken kimya kuralı kökte hazır verilmez.
- Çeldiricilerin bir kısmı, veriyi kimya bilmeden izleyen okurun düşeceği yanılgılardan kurulur.
- Kuşkuda MEB ders kitabında ve MEBİ'de bu çıktı için sorulan türlere bakılır.

Kör çözen "kimyasız çözülür" derse soru mühürlenmez; eleştiri tartışmalıysa üç denetçi oylar (Denetim Kataloğu, S6).

### 0.7 ÖSYM dizgisi (ÖY kuralları, 13.12.2026)

Kaynak: `OSYM_Yazim_ve_Dizgi_Kurallari.md` (ÖSYM TYT 2018–2026 kitapçıkları; çelişkide 2026 esas). Kodlar o belgedeki ÖY kodlarıdır. Bu bölüm ile 0.4 ve tip kartları çelişirse bu bölüm geçerlidir.

**Kök ve öncül girişi**
- **ÖY-K1, K2:** Kök kalın ve düz yazılır, soru işareti de kalındır; giriş metni normaldir. Öncüllü soruda kökün iki parçası da **kalındır**: öncül öncesi giriş ("Buna göre", "Kimyanın alt disiplinleriyle ilgili") ve öncül sonrası kapanış ("ifadelerinden hangileri doğrudur?"). Öncül numaraları ve metni normaldir. Kapanış küçük harfle başlar.
- **Veri alanları:** öncüllü soruda sıra `on` → `ks2` → `onc` → `ks`. `ks2` = öncül öncesi giriş, `ks` = öncül sonrası kapanış; ikisi de kalın basılır. Giriş `on` alanının sonuna yazılmaz, `ks2`'ye yazılır.
- **ÖY-K3, G4:** Öncül öncesi giriş **noktalamasızdır** (2026 biçimi): "Buna göre", "Bu çözeltilerle ilgili". Kökün son parçası her zaman "?" ile biter. *ÖSYM 2026'ya göre güncellendi (13.12.2026): eski "… ile ilgili," (virgüllü) biçimi yerine.*
- **ÖY-K4:** "Buna göre" virgülsüz yazılır ("Buna göre," ve "Buna göre;" yazılmaz). *ÖSYM 2026'ya göre güncellendi (13.12.2026).*
- **ÖY-K5:** Çözüm verisi (atom numarası, mol kütlesi, varsayım) kökten sonra parantez içinde, normal ağırlıkta; kökle aynı satırda ya da altında.
- **ÖY-K6:** Öncüllü kapanış öncül türünü adlandırır: yargılarından / ifadelerinden / niceliklerinden / yorumlarından / sıralamalarından / eylemlerinden / değişkenlerinden / olaylarından hangileri …? Tekli soruda "hangisi", öncüllüde "hangileri". Tekli kökler: "… ilgili aşağıdaki ifadelerden hangisi doğrudur / __yanlıştır__?", "… aşağıdakilerin hangisinde doğru (olarak) verilmiştir?", "… eşleştirmelerinden hangisi doğrudur?". 2026 Fen'de "hangileri doğru olabilir?" ve "hangileri kesinlikle doğrudur?" da kullanılır.

**Öncül**
- **ÖY-G1:** Öncül numarası Roma rakamı + nokta ("I."), normal; öncül numarası sola hizalı (I., II., III. aynı sütundan başlar), metinler ortak hizada; taşan satır metnin hizasından devam eder. *ÖSYM 2026'ya göre düzeltildi (13.12.2026, 2026 s41): eski "noktalar aynı sütunda hizalı" ifadesi yerine.*
- **ÖY-G2:** Öncül sayısı 3.
- **ÖY-G3:** Tam cümle öncül büyük harfle başlar, noktayla biter. Kökün içine gömülen isim öbeği öncül **küçük harfle** başlar, **virgülle** biter, **sonuncusu noktalamasızdır** ("I. pozitif, II. negatif, III. nötr"; "I. suyun daha geç kaynamasına, II. enerji tüketiminin artmasına, III. suyun asitliğinin artmasına"). Özel ad ve formülle başlayan öbek büyük harfini korur. Formül ya da eşitsizlik öncülü noktalamasızdır.
- **ÖY-G5:** Giriş içi bilgi maddeleri "•" ile, normal; maddeye ad veren etiket (varsa) kalın ("**1. tüp:**", "**Kerem:**").
- **ÖY-G6:** Ortak parça (bağlam seti) yönergesi kalın, kalın (~2 pt) siyah düz çerçeveli kutuda; numara biçimi "NN - NN.".
- **ÖY-G7:** Alıntılanan görüş tipografik çift tırnakla (“ ”), normal; şapkalı yazım korunur (hâl, kâğıt).

**Seçenek**
- **ÖY-S1:** Seçenek harfi "A)" biçiminde, **normal** ağırlıkta; seçenek metni normal.
- **ÖY-S2, S5:** Dört dizilim: (1) tek satır 5'li: Roma rakamı, kısa sayı, tek harf; (2) 3+2: "Yalnız I …", kısa sıralama, tek sözcük; D ve E üst satırın boşluklarına kaydırılır; (3) 2+2+1: 1–3 sözcüklük terim, isim öbeği, grafik; E ortada; (4) tek sütun: cümle, uzun öbek, eşleştirme tablosu; aralarında ~1 boş satır. Taşan seçenek asılı girintiyle metnin hizasından devam eder.
- **ÖY-S3:** Öncül seçenekleri "Yalnız I", "I ve II", "I, II ve III" yazılır; tekler → ikililer → üçlü.
- **ÖY-S4:** Cümle seçenek büyük harfle başlar, noktayla biter; isim öbeği seçenek noktasızdır. "…ğına / …diğine / …masına" ile biten **yan cümle seçeneği** büyük harfle başlar ama **noktasızdır**.
- **ÖY-S6:** Sıralama ve ilişki işaretlerinin iki yanı boşluklu: "I > II > III", "K - L - M", "v₁ = v₂".

**Vurgu**
- **ÖY-V1:** Kökte olumsuzluğu taşıyan sözcük kalın ve altı çizili: olumsuz ekli yüklem (değildir, ulaşılamaz, yoktur, değinilmemiştir), "yanlıştır" yüklemi ve yüklem dışında olumsuzluğu taşıyan sözcük ("olmadığı"). Yalnız o sözcük çizilir; soru işareti çizilmez. Veride `__…__` ya da `<u>…</u>`.
- **ÖY-V2:** Olumlu yüklemli hata bulma ve ayırt etme kalıpları çizilmez: "yanlış kullanılmıştır", "yazım yanlışı yapılmıştır", "yanlışlık yapılmıştır", "farklı", "bozmaktadır". "yanlış" sıfatı olumsuzluk sayılmaz.
- **ÖY-V3, V4:** "kesinlikle" ve olumsuz olmayan vurgu ("asıl", "daha zor", "en yakındır") çizilmez; yalnız kökün kalınlığı kalır. *ÖSYM 2026'ya göre (2018–2019'da çiziliyordu).*
- **ÖY-V5 (isteğe bağlı):** Tanımlanan terim girişte italik, kalın kökte kalın italik; eser adı ve alel simgesi italik.

**Birim, simge, formül**
- **ÖY-B1:** İndis alt simge (Al₂O₃); atom numarası sol altta (₁₁Na); yük sağ üstte, rakam önce (Mg²⁺, S²⁻); kalın kökte formül de kalın.
- **ÖY-B2:** Sayı-boşluk-birim (10 g, 25 °C); ondalık virgül; ek tipografik kesmeyle (25 °C’de, NaCl’nin); birim tablo başlığında ve eksende parantezde: "Sıcaklık (°C)".
- **ÖY-B3:** Tepkime denklemi ayrı satırda, girintili; katsayı ve hâl simgesi formüle bitişik; "+" ve "→" iki yanı boşluklu.

**Tablo ve görsel**
- **ÖY-T1:** Tablo biçimli seçenekte sütun başlıkları **normal ağırlıkta, altı çizili**, çerçevesiz; harf sütununun başlığı yoktur.
- **ÖY-T2:** Soru içindeki veri tablosu (gövde ve bağlam sahnesi) tam çerçeveli: ince (≈0,5 pt) düz siyah (#000) çizgi, köşesiz (kullanıcı kararı 14.12.2026); öğretmen/cevap, künye ve arayüz tabloları Ferrum renginde kalır. Hücreler ortalı, "… aşağıdaki tabloda verilmiştir." ile tanıtılır; başlık satırı **normal** ağırlıkta ve **krem zeminli (#FEF4DA)**, gövde beyaz. *ÖSYM 2026'ya göre (2018–2021'de başlık kalındı).*
- **ÖY-T3:** Fen'de şekil giriş ile kök arasında, ortalı; **"Şekil" yazısı kullanılmaz**, etiket şeklin altında ortalı: "1. düzenek", "2. düzenek", "1. kap". ("Şekil 1" yalnız matematikte.)
- **ÖY-T4:** Grafik ya da görsel seçenekler 2+2+1, E ortada; harf görselin sol üstünde, çerçevenin dışında.

**Sayfa**
- **ÖY-D1:** Soru numarası kalın "9.", sola asılı; soru içindeki her şey numaranın sağındaki hizadan başlar.
- **ÖY-D2:** İki sütun; sütunda 1–2 soru; soru sütunlar arasında bölünmez. (Sayfa kimliği Ferrum'undur, ÖY-D3 uygulanmaz.)

**Cevap ve test yapısı**
- **ÖY-C1:** ÖSYM Fen anahtarı dengeli değildir (bir harf 2–7 kez); Ferrum daha sıkıdır ve A1 (her harf %20 ± 2) geçerli kalır.
- **ÖY-C2:** Fen'de aynı cevap harfi art arda **en çok 2** kez gelir (ÖSYM 2018–2026; Ferrum A2 ile aynı). Türkçe ve matematikte ÖSYM 3'lü seri kullansa da Ferrum'da da en çok 2.
- **ÖY-C3:** Olumsuz kök oranı Fen'de %5–15; Ferrum sınırı havuzda %15, testte %25.

---

## K1 · Öncüllü (I-II-III)

**Amaç:** Bir konunun üç farklı yönünü tek soruda yoklamak. Öğrencinin her yargıyı ayrı ayrı değerlendirmesini sağlamak.

**Anatomi**
```
[Giriş/uyaran]
**… ile ilgili**
  I.  <yargı 1>
 II.  <yargı 2>
III.  <yargı 3>
**yargılarından hangileri doğrudur?**
A) Yalnız I   B) Yalnız II   C) I ve II
     D) I ve III   E) II ve III
```
*ÖSYM 2026'ya göre güncellendi (13.12.2026):* öncül öncesi giriş (`ks2`) ve kapanış (`ks`) ikisi de **kalın**; giriş **noktalamasız** ("… ile ilgili", "Buna göre"; eski biçim "… ile ilgili," virgüllüydü). Öncül numarası ve metni normal; seçenek harfleri normal; dizilim 3+2, D ve E kaydırılmış (ÖY-K1, K2, K3, G4, S1, S2). Cümle öncül büyük harf + nokta; kökün içine gömülen öbek öncül küçük harf + virgül, sonuncusu noktalamasız (ÖY-G3).

**Kabul edilen kökler**
- "… yargılarından / ifadelerinden hangileri doğrudur?"
- "… hangilerine kesinlikle ulaşılabilir?" (veri/bağlam varsa)
- "… hangileri yanlıştır?" (seyrek; olumsuz kök kotasından sayılır)
- "… hangileri ortaktır?" (iki maddeyi karşılaştırırken)
- "… hangileri doğru olabilir?" (2026 Fen'de 3 soru)
- Kapanış öncül türünü adlandırır: yargılarından / ifadelerinden / niceliklerinden / yorumlarından / sıralamalarından / eylemlerinden / değişkenlerinden / olaylarından hangileri …? (ÖY-K6)

**Yasak olanlar**
- Tek öncülde iki yargı ("… polardır ve hidrojen bağı yapar").
- Öncüllerin birbirinin ipucu olması (I doğruysa III mantıken yanlış gibi).
- Dört ve daha fazla öncül (TYT'de nadiren 4 öncül var; bizim standartta 3).

**Seçenek kuralları**
- Beş seçenek, aşağıdaki yedi birleşimden seçilir: Yalnız I, Yalnız II, Yalnız III, I ve II, I ve III, II ve III, I, II ve III.
- Seçenekler her zaman bu sırada dizilir: tekler → ikililer → üçlü.
- Her öncül en az iki seçenekte geçer (öğrenci tek öncülü bilerek cevaba gidemez).
- Doğru birleşim havuz genelinde çeşitlenir. "I ve II" ya da "I, II ve III" baskın olmaz; doğru öncül sayısı 1, 2 ve 3 olarak dağılır.

**Çeldirici üretimi**
- Yanlış öncül, bilinen bir kavram yanılgısından ya da kapsam hatasından yazılır.
- Doğru öncüllerden biri "sezgiye ters ama doğru" olursa ayırt edicilik artar.

**Zorluk ayarı**
- K: Üç öncül doğrudan tanım bilgisi.
- O: Öncüllerden en az biri veriden okuma ve yorum gerektirir.
- Z: Öncüllerden en az biri hesap ya da çok adımlı çıkarım gerektirir; "kesinlikle" ile kapsam düşündürülür.

**Uygun uyaranlar:** Tümü. En sık U1, U2, U4.

**Tipe özgü kontrol**
- [ ] Her öncül tek yargı ve benzer uzunlukta.
- [ ] Doğru birleşim seçeneklerde bir kez var.
- [ ] Her öncül en az iki seçenekte geçiyor.
- [ ] Giriş (`ks2`) ve kapanış (`ks`) kalın; giriş noktalamasız; "Buna göre" virgülsüz; öbek öncül noktalaması ÖY-G3'e uygun.

---

## K2 · Tek Doğru / En Uygun

**Amaç:** Beş bağımsız yargı arasından doğru, kesin ya da en uygun olanı seçtirmek.

**Anatomi**
```
[Giriş/uyaran]
**Buna göre aşağıdakilerden hangisi kesinlikle doğrudur?**
A) <yargı>  B) <yargı>  C) <yargı>  D) <yargı>  E) <yargı>
```

**Kabul edilen kökler**
- "… aşağıdakilerden hangisi doğrudur?"
- "… hangisi kesinlikle doğrudur? / hangisine kesinlikle ulaşılabilir?"
- "… en uygun açıklama / en doğru yorum aşağıdakilerden hangisidir?"
- "… hangisi beklenir? / hangisi gözlenir?"

**Yasak olanlar**
- "Hangisi olabilir?" (birden çok doğru oluşturur).
- Öznel kök: "Sizce …".
- Doğru seçeneğin diğerlerinden belirgin biçimde uzun ya da ayrıntılı olması.

**Seçenek kuralları**
- Beş seçenek aynı dilbilgisel yapıda olur (hepsi tam cümle ya da hepsi isim öbeği).
- "En uygun" kökünde diğer seçenekler kısmen doğru olabilir. Ancak doğru seçenek açıkça daha iyi olmalı ve gerekçesi çözüm notunda yazılmalıdır.

**Çeldirici üretimi**
- "Kesinlikle" kökünde en güçlü çeldirici, "olabilir ama kesin değil" türündeki yargıdır (kapsam hatası).
- Ters ilişki ve karıştırılan kavram çeldiricileri kullanılır.

**Zorluk ayarı**
- K: Doğrudan bilgi.
- O: Veri ile bilgiyi birleştirme.
- Z: "Kesinlikle" ile birden çok olasılığın elenmesi; yeni duruma aktarma.

**Uygun uyaranlar:** Tümü.

**Tipe özgü kontrol**
- [ ] Yalnızca bir seçenek savunulabilir.
- [ ] Seçenek uzunlukları en kısa ile en uzun arasında 1,5 kattan fazla fark etmiyor.

---

## K3 · Olumsuz Kök

**Amaç:** Bir kavramın sınırlarını ve sık yanılgıları yoklamak. Dört doğru bilginin yanında tek yanlışı buldurmak.

**Anatomi**
```
[Giriş/uyaran]
… ile ilgili **aşağıdaki ifadelerden hangisi __yanlıştır__?**
```

**Kabul edilen kökler**
- "… hangisi yanlıştır?"
- "… hangisi değildir?"
- "… hangisine ulaşılamaz?"
- "… hangisi söylenemez?"
- "… hangisi beklenmez?"

**Yasak olanlar**
- Çift olumsuz: "… olmadığı söylenemez", "… yanlış değildir".
- Seçeneklerde de olumsuz ifade (kök olumsuzken seçenekte "… değildir" kullanmak).
- Havuzda %15'ten fazla olumsuz kök (K1'deki "hangileri yanlıştır" dahil).

**Seçenek kuralları**
- Dört doğru seçenek, konunun farklı alt başlıklarından seçilir (tekrar yok).
- Yanlış seçenek tek bir noktada yanlıştır (cümle bütünüyle saçma değildir).

**Çeldirici üretimi**
- Burada "çeldirici" doğru seçeneklerdir. Bunlar öğrencinin "yanlış sanacağı" doğru bilgilerden seçilirse ayırt edicilik artar. Kimya örneği: "Katalizör tepkime mekanizmasını değiştirir."
- Doğru cevap (yanlış ifade) en yaygın kavram yanılgısıdır.

**Zorluk ayarı**
- K: Tanım düzeyinde yanılgı.
- O: Yanlış ifade veri/bağlam okumayla fark edilir.
- Z: Yanlış ifade bir kapsam ya da koşul hatasıdır (örneğin "her zaman" yerine "sabit sıcaklıkta").

**Uygun uyaranlar:** U1, U2, U4, U5.

**Tipe özgü kontrol**
- [ ] Olumsuz kelime altı çizili ve kalın. *ÖSYM 2026'ya göre güncellendi (13.12.2026):* yalnız olumsuzluğu taşıyan sözcük çizilir (yüklem dışı "olmadığı" dahil), soru işareti çizilmez; "yanlış kullanılmıştır / yanlışlık yapılmıştır" ve "kesinlikle" çizilmez (ÖY-V1–V3).
- [ ] Dört seçenek tartışmasız doğru.

---

## K4 · Hesaplamalı

**Amaç:** Bir ilke, yasa ya da formülün sayısal uygulanmasını ölçmek.

**Anatomi**
```
[Veri: miktar, koşul, tepkime denklemi]
**Buna göre … kaç gramdır?** (H: 1, C: 12, O: 16)
A) 3,2  B) 6,4  C) 9,6  D) 12,8  E) 16,0
```

**Kabul edilen kökler**
- "… kaç gram / mol / litre / tanedir?"
- "… kaçtır?"
- "… yüzde kaçıdır?"
- "… oranı kaçtır?"

**Yasak olanlar**
- Sabit ya da atom kütlesi vermeden hesap istemek.
- Hesap makinesi gerektiren sayılar.
- Sonucun yuvarlanmasıyla iki seçeneğin birbirine yaklaşması.

**Seçenek kuralları**
- Beş sayı, küçükten büyüğe sıralı.
- Birim kökte yazılır, seçeneklerde tekrarlanmaz.
- Sonuç temiz bir sayıdır: tam sayı, 0,1–0,5 gibi ondalık ya da kesirli NA.

**Çeldirici üretimi (her çeldirici hesaplanarak bulunur)**
- Katsayı unutma (mol oranını 1:1 alma).
- Ters oran (bölme yerine çarpma).
- Birim dönüşümü atlama (mL ↔ L, g ↔ kg).
- Ara sonucu cevap sanma (mol bulup kütleye çevirmeme).
- Yanlış molar kütle (O yerine O₂).

**Zorluk ayarı**
- K: Tek formül, tek adım (n = m / MA).
- O: İki dönüşüm (kütle → mol → tanecik sayısı).
- Z: Sınırlayıcı bileşen, verim, karışım ya da ters işlem (sonuçtan başlangıç miktarına gitme).

**Uygun uyaranlar:** U1, U2, U3, U6.

**Tipe özgü kontrol**
- [ ] Çözüm notunda tam çözüm adımları var.
- [ ] Her çeldiricinin hangi hatadan çıktığı yazılı.
- [ ] Gerekli tüm sabitler soruda verilmiş.

---

## K5 · Çok Sütunlu Seçenek

**Amaç:** Bir değişikliğin ya da durumun birden çok nicelik üzerindeki etkisini birlikte sordurmak.

**Anatomi**
```
[Değişiklik / durum]
**Buna göre X ve Y nasıl değişir?**
        __X__        __Y__
A)      Artar        Artar
B)      Artar        Değişmez
…
```

**Kabul edilen kökler**
- "… nasıl değişir?"
- "X, Y ve Z için aşağıdakilerden hangisi doğru verilmiştir?"
- "… hangisinde doğru verilmiştir?" (kavram adlarıyla)

**Yasak olanlar**
- Dört ve daha fazla sütun.
- Bir sütunda bütün seçeneklerin aynı değeri alması.

**Seçenek kuralları**
- 2 ya da 3 sütun. ~~Sütun başlıkları altı çizili ya da kalın.~~ *ÖSYM 2026'ya göre güncellendi (13.12.2026):* sütun başlıkları **normal ağırlıkta ve altı çizili**, çerçevesiz; kalın yazılmaz; harf sütununun başlığı yoktur (ÖY-T1). Seçenekler tek sütunda alt alta dizilir (ÖY-S2).
- Her sütunda en az iki farklı değer geçer. Doğru satırdaki her değer en az bir çeldiricide de geçer.
- Değer seti sabit tutulur: Artar / Azalır / Değişmez. Kavram sütunlarında kısa adlar kullanılır.

**Çeldirici üretimi**
- Bir sütunu doğru, diğerini ters yapan satırlar (kısmi bilgi tuzağı).
- "Değişmez" çeldiricisi: sabit kalanla değişeni karıştırma.

**Zorluk ayarı**
- K: İki sütun, doğrudan ilişki.
- O: Bir sütun ikinci bir ilkeyle bulunur.
- Z: Üç sütun ya da birbirine bağlı değişkenler. Kimya örneği: denge kayması sonrasında derişim, Kc ve renk.

**Uygun uyaranlar:** U1, U4, U5.

**Tipe özgü kontrol**
- [ ] Hiçbir sütun tek başına cevabı ele vermiyor.

---

## K6 · Eşleştirme

**Amaç:** Kavram–örnek, madde–özellik ya da olay–açıklama ilişkisini sınıflandırma düzeyinde ölçmek.

**Anatomi**
```
Liste 1: 1. …  2. …  3. …
Liste 2: a. …  b. …  c. …
**Buna göre yapılan eşleştirme aşağıdakilerden hangisinde doğru verilmiştir?**
A) 1-a, 2-b, 3-c   …
```

**Kabul edilen kökler**
- "… eşleştirme hangisinde doğru verilmiştir?"
- "… eşleştirmelerinden hangileri doğrudur?" Bu biçim K1 ile birleşir: üç eşleştirme öncül olarak verilir.

**Yasak olanlar**
- Üçten az eşleşme.
- Liste 2'de dilbilgisi ipucu (tekil/çoğul uyumu).

**Seçenek kuralları**
- Rakam sırası sabit kalır: 1-…, 2-…, 3-… .
- Liste 2'de bir fazla seçenek olabilir (a–d). Bu durumda bir harf hiçbir şeyle eşleşmez.

**Çeldirici üretimi**
- İki eşleşmesi doğru, biri yer değiştirmiş seçenekler en güçlü çeldiricidir.

**Zorluk ayarı**
- K: Tanım–örnek.
- O: Özellik–madde (önce maddenin türü bulunur).
- Z: Veri–sonuç (tablo verisinden türü çıkarma).

**Uygun uyaranlar:** U1, U2, U4.

**Tipe özgü kontrol**
- [ ] Doğru eşleştirme tek.
- [ ] Liste öğeleri benzer uzunlukta.

---

## K7 · Sıralama / Karşılaştırma

**Amaç:** Bir etkenin göreli büyüklüğünü ya da bir sürecin aşama sırasını ölçmek.

**Anatomi**
```
[Üç ya da dört öğe ve koşullar]
**… büyükten küçüğe sıralanışı aşağıdakilerden hangisinde doğru verilmiştir?**
A) I > II > III   B) I > III > II   C) II > I > III   D) III > II > I   E) I = II > III
```

**Kabul edilen kökler**
- "… büyükten küçüğe / küçükten büyüğe sıralanışı hangisinde doğru verilmiştir?"
- "… arasındaki ilişki aşağıdakilerden hangisidir?"
- "… gerçekleşme sırası hangisidir?" (süreç aşamaları için)

**Yasak olanlar**
- Beş ve daha fazla öğe.
- Sıralamayı tek bir sayısal değerin doğrudan okunmasına indirmek (bu durumda soru K2 olur).

**Seçenek kuralları**
- Simgeler (I, II, III ya da X, Y, Z) her seçenekte aynı.
- En az bir seçenek eşitlik (=) içerir.

**Çeldirici üretimi**
- Ters sıra, eşitlik tuzağı, tek etkeni hesaba katıp diğerini unutma.

**Zorluk ayarı**
- K: Tek etken, doğrudan karşılaştırma.
- O: Bir hesap ya da dönüşümden sonra karşılaştırma.
- Z: İki etken birlikte (örneğin hem derişim hem sıcaklık farkı).

**Uygun uyaranlar:** U1, U2, U3, U4.

**Tipe özgü kontrol**
- [ ] Eşitlik durumu gerçekten var mı, yok mu? Çözüm notunda açıkça yazılı.

---

## K8 · Boşluk Doldurma

**Amaç:** Bir tablo, şema ya da kavram ağındaki eksik halkaları buldurmak.

**Anatomi**
```
[Tablo / şema; boşluklar K, L, M harfleriyle]
**K, L ve M boşluklarına gelmesi gerekenler aşağıdakilerden hangisinde doğru verilmiştir?**
        __K__     __L__     __M__
A)      …         …         …
```

**Kabul edilen kökler**
- "… K, L ve M yerine aşağıdakilerden hangileri getirilmelidir?"
- "… boşluklara gelmesi gerekenler hangisinde doğru verilmiştir?"

**Yasak olanlar**
- Dört ve daha fazla boşluk.
- Bir boşluğun cevabının tablodaki başka bir hücrede yazılı olması.

**Seçenek kuralları**
- Biçim K5 ile aynıdır (çok sütunlu). Boşluk harfleri sütun başlığı olur.
- Boşluk harfleri tablodaki element/madde simgeleriyle karışmamalıdır. Gerekirse ①②③ kullanılır.

**Çeldirici üretimi**
- Yakın kavramlar: metal ↔ yarı metal, endotermik ↔ ekzotermik.
- Bir boşluğu doğru, ikisini kaydırılmış veren satırlar.

**Zorluk ayarı**
- K: Tanım boşluğu.
- O: Boşluk tablodaki başka verilerden çıkarılır.
- Z: Boşluklar zincirleme ilişkiyle bulunur. Bu durumda T2 kuralına dikkat edilir: bir boşluk diğerinin ipucu olmamalıdır.

**Uygun uyaranlar:** U2, U4.

**Tipe özgü kontrol**
- [ ] Her boşluk tek başına bulunabiliyor.

---

## K9 · Doğru / Yanlış Dizisi

**Amaç:** Üç–beş kısa yargıyı aynı anda taramak. İki biçimi vardır:
**(a) Dizi biçimi:** yargılar sırayla D/Y olarak işaretlenir.
**(b) Düzeltme biçimi:** D/Y işaretlenmiş bir tabloda hangi satırların yanlış işaretlendiği sorulur.

**Anatomi (a)**
```
• <yargı 1>   • <yargı 2>   • <yargı 3>
**Yargılar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?**
A) D - D - Y   B) D - Y - D   …
```

**Anatomi (b)**
```
| No | Yargı | D | Y |   (öğrencinin işaretleri ✓)
**Öğrencinin hangi numaralı satırlardaki işaretleri yer değiştirmelidir?**
A) Yalnız 1   B) 2 ve 3   …
```

**Yasak olanlar**
- Hepsi D ya da hepsi Y olan dizinin doğru cevap olması.
- Altı ve daha fazla yargı.

**Seçenek kuralları**
- (a): D/Y dizileri tire ile ayrılır. Doğru dizideki her konum çeldiricilerde değişir.
- (b): K1 biçiminde satır numarası birleşimleri kullanılır.

**Çeldirici üretimi**
- Her çeldirici dizi doğru diziden 1 ya da 2 konumda farklıdır.

**Zorluk ayarı**
- K: 3 yargı, tanım düzeyi.
- O: 4 yargı, biri veriye dayalı.
- Z: 5 yargı ya da (b) biçimi (öğrencinin hatasını bulma).

**Uygun uyaranlar:** U1, U2, U4.

**Tipe özgü kontrol**
- [ ] Yargılar birbirinin ipucu değil.

---

## K10 · Hata Bulma

**Amaç:** Bir öğrenci ürünündeki (kavram haritası, çözüm basamakları, rapor, numaralı bilgi listesi) hatayı buldurmak. Üst biliş ve kavram yanılgısı tanılamayı ölçer.

**Anatomi**
```
[Öğrencinin kavram haritası / çözüm basamakları (1)…(5)]
**… numaralı bilgilerden / basamaklardan hangisi __hatalıdır__?**
A) 1   B) 2   C) 3   D) 4   E) 5
```

**Kabul edilen kökler**
- "… hangisi __hatalıdır__?"
- "… hangi numaralı basamakta hata yapılmıştır?"
- "… bilgilerden hangisinin düzeltilmesi gerekir?"

**Yasak olanlar**
- Birden çok hata.
- Yazım ya da dizgi hatasını "hata" olarak sormak (alan hatası olmalıdır).

**Seçenek kuralları**
- Seçenekler numaralardır ve sırayla dizilir (1–5); kısa numaralar tek satırda 5'li dizilir (ÖY-S2).
- "hata yapılmıştır", "yanlış kullanılmıştır" gibi olumlu yüklemli kökler altı çizilmez (ÖY-V2).
- "hatalıdır" çizilir (ÖY-V1; kullanıcı kararı 14.12.2026): kökte `__hatalıdır__` yazılır; yapı olarak "yanlıştır" ile aynıdır, ÖY-V2 istisnası değildir.
- Hatalı madde her konuma dağıtılır (havuzda hep 3 olmamalı).

**Çeldirici üretimi**
- Doğru maddelerden biri "yanlış görünen doğru"dur.
- Çözüm basamağı biçiminde hata, kendisinden sonraki basamakları da etkiler. Sonraki basamaklar hatalı sonuca göre tutarlı yazılır.

**Zorluk ayarı**
- K: Kavram haritasında tanım hatası.
- O: Numaralı bilgilerde koşul hatası.
- Z: Çok adımlı çözümde işlem ya da mantık hatası.

**Uygun uyaranlar:** U4 (kavram haritası/şema), U1.

**Tipe özgü kontrol**
- [ ] Tek hata var. Hatanın doğrusu çözüm notunda yazılı.

---

## K11 · Bilimsel Süreç (Hipotez / Değişken / Deney Tasarımı)

**Amaç:** Bilimsel süreç becerilerini doğrudan ölçmek: araştırma sorusu, hipotez, bağımsız/bağımlı/kontrol değişkeni, uygun deney tasarımı, hatalı düzeneği fark etme.

**Anatomi**
```
[Araştırmacı/öğrenci, amaç, düzenek, gözlem verisi (sonuç yorumu verilmez)]
**Bu deneyde bağımsız değişken aşağıdakilerden hangisidir?**
```

**Kabul edilen kökler**
- "… araştırma sorusu / temel hipotezi aşağıdakilerden hangisidir?"
- "… bağımsız / bağımlı / kontrol edilen değişken hangisidir?"
- "… test etmek için en uygun deney düzeneği / yaklaşım hangisidir?"
- "… hangi düzenekler karşılaştırılmalıdır?"
- "Deneyin güvenilirliğini artırmak için ne yapılmalıdır?"

**Yasak olanlar**
- Sonucun bağlamda hazır yazılması ("… olduğu görülmüştür, buna göre hipotez …").
- Birden çok koşulun aynı anda değiştiği bir tasarımı doğru cevap yapmak.

**Seçenek kuralları**
- Değişken sorularında seçenekler kısa isim öbekleridir.
- Tasarım sorularında seçenekler aynı kalıpla yazılır: "X'i sabit tutarak Y'yi değiştirmek".

**Çeldirici üretimi**
- Bağımlı ↔ bağımsız değişken karışıklığı.
- Kontrol değişkenini bağımsız sanmak.
- İki değişkeni birlikte değiştiren tasarım.
- Sonucu hipotez sanmak.

**Zorluk ayarı**
- K: Değişken tanıma.
- O: Hipotez ya da araştırma sorusu seçme.
- Z: Tasarım seçme ya da hatalı düzeneği düzeltme (birden çok düzenekten doğru çifti seçme).

**Uygun uyaranlar:** U5 (öncelikli), U2, U6.

**Tipe özgü kontrol**
- [ ] Düzenekte yalnızca bir koşul farklı (ya da hata kasıtlı ve tek).

---

## K12 · Tanılayıcı Dallanmış Ağaç

**Amaç:** Üç yargıyı D/Y kararlarıyla zincirleyerek tek bir çıkışa ulaştırmak. Ünite sonu tarama içindir.

**Anatomi**
```
         ┌─ D ─ [Yargı 2] ─┬─ D ─ [Yargı 3] ─┬─ D → 1
[Yargı 1]┤                 │                 └─ Y → 2
         │                 └─ Y ─ [Yargı 3'] ─ …  → 3 / 4
         └─ Y ─ …                                  → 5–8
**Yargıları doğru (D) ya da yanlış (Y) olarak değerlendiren öğrenci kaç numaralı çıkışa ulaşır?**
```

**Kurallar**
- 3 karar düzeyi → 8 çıkış. Çıkışlar yukarıdan aşağıya 1–8 numaralanır.
- Dallarda farklı yargılar olabilir; Y dalındaki yargı D dalındakinden farklı olabilir.
- Ağaç görseli zorunludur (dizgide U4).

**Seçenek kuralları:** 8 çıkıştan 5'i. Doğru çıkış ile tek bir kararın ters verilmesiyle ulaşılan çıkışlar seçeneklerde bulunur.

**Çeldirici üretimi:** Her çeldirici, bir yargının yanlış değerlendirilmesiyle ulaşılan çıkıştır.

**Zorluk ayarı:** Genellikle O. Z için yargılardan biri veri yorumu gerektirir.

**Tipe özgü kontrol**
- [ ] Çözüm notunda doğru yol D/Y dizisiyle yazılı (ör. D-D-Y → 2).

---

## K13 · Görüş / Diyalog Değerlendirme

**Amaç:** Karakterlerin bir olay hakkındaki görüşlerini kanıta göre değerlendirtmek.

**Anatomi**
```
[Olay / deney]
Ali: "…"   Ece: "…"   Can: "…"
**Buna göre hangi öğrencilerin söyledikleri doğrudur?**
A) Yalnız Ali   B) Yalnız Can   C) Ali ve Ece   D) Ece ve Can   E) Ali, Ece ve Can
```

**Kurallar**
- 3 karakter. Kısa, yaygın adlar kullanılır; havuz genelinde cinsiyet dengesi gözetilir.
- Görüşler benzer uzunlukta ve aynı konuya dair olur.
- Seçenekler K1 birleşim kurallarına uyar; öncül numarası yerine karakter adı yazılır.
- Karakter öğretmen de olabilir. Görüş doğrudan "öğretmen dedi ki" otoritesiyle doğru sayılmaz; içerikle değerlendirilir.

**Çeldirici üretimi:** Yanlış görüş yaygın bir kavram yanılgısıdır. Doğru görüşlerden biri sezgiye terstir.

**Zorluk ayarı:** K: tanım. O: gözleme dayalı yorum. Z: görüşlerden biri koşula bağlı (kapsam).

**Uygun uyaranlar:** U1, U4, U5, U6.

**Tipe özgü kontrol**
- [ ] Görüşlerin doğruluğu bağlama ve alan bilgisine dayanıyor; karakterin kim olduğuna değil.

---

## Uyaran tipleri – yazım kuralları

| Kod | Ad | Zorunlu kurallar | Sık hata |
|---|---|---|---|
| **U1** | Sözel | 1–4 cümle. Gereksiz hikâye yok. | Kökte konu anlatmaya devam etmek |
| **U2** | Tablolu | Yalnızca kullanılacak sütunlar. Birimler başlıkta parantezle ("Kütle (g)"). En fazla 5 satır × 4 sütun. Tam çerçeveli, hücreler ortalı; başlık satırı normal ağırlıkta, krem zeminli (ÖY-T2). | Kullanılmayan sütunlar, birim eksikliği |
| **U3** | Grafikli | 2B. Eksen adı ve birimi. Çizgiler kesişiyorsa etiketler ayrık. Değerler ızgara çizgilerine denk gelir. | Ölçeksiz eksen, okunamayan ara değer |
| **U4** | Görsel / Model | Görsel metinde olmayan veriyi taşır. Parçalar numaralı/harfli. Tanecik modellerinde renk açıklaması (lejant). | Metni tekrar eden dekoratif görsel |
| **U5** | Deney / Düzenek | Malzeme, koşul (sıcaklık, miktar, süre) ve gözlem verilir. Sonuç yorumu verilmez. Şekil etiketi şeklin altında ortalı "1. düzenek", "1. kap"; "Şekil" yazılmaz (ÖY-T3). | Sonucun hazır yazılması |
| **U6** | Bağlam seti | "a–b. soruları aşağıdaki bilgilere göre cevaplayınız." 2 soru, tam sayfada 4–6 soru. Sorular birbirinden bağımsız çözülür. Tip çeşitliliği ve zorluk sırası Sınıf3 set kurallarındaki gibidir. | İpucu zinciri ("önceki soruda bulduğunuz …") |

---

## Bir soruyu "bitti" saymak için son kontrol

1. Etiketler tam mı (Sınıf, Tip, zorluk, beceri, çıktı)?
2. Tipin anatomisine ve kök kalıbına uyuyor mu?
3. Bağlam işlevsel mi? Metin okunmadan çözülemiyor mu?
4. Tek kesin doğru cevap var mı? Çözüm notu yazılı mı?
5. Her çeldiricinin kaynağı, seçeneğe götüren düşünme adımı ve gözlem durumu editör kaydında mı?
6. Tip kartının kontrol listesi ve (test ise) Test Yapısı kontrolü geçti mi?
7. Bilimsel doğruluk ve yazım-noktalama kontrolü yapıldı mı?
8. Soru kimya ölçüyor mu? Kimya bilmeyen biri doğru seçeneği kesin bulamıyor mu (0.6)?
9. ÖSYM dizgisine uyuyor mu (0.7)? Seçenek harfi normal; öncül girişi ve kapanış kalın, giriş noktalamasız; olumsuzluk sözcüğü kalın + altı çizili (V2 istisnası); dizilim uzunluğa uygun.
