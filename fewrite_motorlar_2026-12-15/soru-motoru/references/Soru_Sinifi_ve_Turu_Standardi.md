# Soru Sınıfı ve Soru Türü Standardı

**Sürüm:** 2.3 · ✅ onaylı (07.12.2026)
**Kapsam:** Ders bağımsız. Örnekler kimyadan (pilot branş).
**Yerini aldığı yapı:** v1'deki K1–K13 / U1–U6 ekseni. v1 belgesi (`Soru_Tipleri_Yazim_Standardi.md`) **kural kütüphanesi** olarak kalır: ortak kurallar (bölüm 0), zorluk ölçütü ve çeldirici kaynakları bu belgede de geçerlidir. K2–K13 tipleri, sonraki "Soru Türü" eklemelerinde yedek olarak kullanılacak.

Her soru iki eksende tanımlanır:

| Eksen | Sorduğu | Değerler |
|---|---|---|
| **Soru Sınıfı** | Soru **neyi ve ne kadarını** kapsıyor? Kaç sorudan oluşuyor? | Sınıf1 Öğrenme Çıktısı · Sınıf2 Tema · Sınıf3 Bağlam–Tek Çıktı · Sınıf4 Bağlam–Tema · Sınıf5 OYSS |
| **Soru Türü** | Soru **nasıl kurulmuş**? | T01 Öncüllü · T02 Görselli · T03 Tablo/Grafikli · (T04+ sonra) |

---

## A. SORU SINIFLARI

### A.0 Ortak kavramlar

- **Hedef çıktı (ÖÇₙ):** Sorunun yazıldığı, o an öğretilen öğrenme çıktısı. Örnek: `KİM.10.1.4`.
- **Tema sırası:** Öğretim programındaki çıktı sırası (ÖÇ₁ → ÖÇ₂ → … → ÖÇₙ). Kapsam bu sıraya göre belirlenir.
- **Önceki çıktılar:** Aynı tema içinde ÖÇₙ'den önce gelen ÖÇ₁ … ÖÇₙ₋₁.
- **Sonraki çıktılar:** ÖÇₙ₊₁ ve sonrası. Henüz öğretilmedikleri için **hiçbir sınıfta sorulmaz.**
- **Ön bilgi:** Önceki sınıflardan ya da önceki temalardan gelen temel bilgi. Kullanılabilir ama **ölçülmez;** program istiyorsa yalnız ara adım olur.
- **Alt başlıklar:** Ferrum'daki numaralı başlıklar ya da programdaki süreç bileşenleri. Kapsam etiketinde kullanılır.

### Sınıfların karşılaştırması

| Sınıf | Kapsam | Soru sayısı | Biçim | Tür kullanımı |
|---|---|---|---|---|
| **Sınıf1** Öğrenme Çıktısı ✅ | Yalnız ÖÇₙ (+ ön bilgi) | 1 (test modunda N) | Çoktan seçmeli | T01, T02, T03 |
| **Sınıf2** Tema ✅ | ÖÇₙ + önceki çıktılardan en az biri | 1 (tema testinde N, ≥ %50 birleştirici) | Çoktan seçmeli | T01, T02, T03 |
| **Sınıf3** Bağlam–Tek Çıktı ✅ (3a/3b) | Yalnız ÖÇₙ | Öğretmen seçer: 2–6 (varsayılan 2) | Çoktan seçmeli set | Set içinde karışık |
| **Sınıf4** Bağlam–Tema ✅ (4a/4b) | ÖÇₙ + önceki çıktılar (en az 2 çıktı) | Öğretmen seçer: 2–6 (varsayılan 2) | Çoktan seçmeli set | Set içinde karışık |
| **Sınıf5** OYSS | ÖÇₙ (gerekirse önceki çıktılar) | 1 bağlam + alt maddeler (sınır yok) | Açık uçlu + puanlama anahtarı | Uyaran olarak T02/T03; öncül değerlendirme olarak T01 |

---

### Sınıf1 · Öğrenme Çıktısı Sorusu  ✅ Onaylandı (06.12.2026)

**Tanım:** Tek bir öğrenme çıktısını ölçer. Konu anlatımının hemen ardından, o çıktı öğretilirken kullanılır (Ferrum'daki UYGULA karşılığı). Örnek kaynak: Orbital, KİM.10.1.4 Mol (9 soru) ve KİM.10.1.3 Redoks (11 soru) sayfaları.

**Üretim birimi**
- **Varsayılan: tek soru.**
- **Test modu:** Öğretmen isterse N soruluk "Sınıf1 testi" üretilir (örneklerde 9–11). Testteki her soru ayrı ayrı Sınıf1'dir; sorular birbirine bağlı değildir (bağlam seti değil → bkz. Sınıf3).

**Kapsam kuralları**
1. Sorudaki her yargı, seçenek ve hesap yalnızca ÖÇₙ'nin alt başlıklarına (a, b, c …) dayanır. Test modunda sorular alt başlıklara dağıtılır.
2. Aynı temadaki önceki çıktıların bilgisi **ölçülmez.** Hedef çıktının süreç bileşeni ya da program açıklaması ona dayanıyorsa çözümde **ara adım** olabilir; çeldirici önceki çıktının hatasından üretilmez. Kimya örneği: KİM.10.1.7 (stokiyometri) sorusunda mol hesabı ara adımdır; denkleştirme ölçülmediği için denklem denkleştirilmiş verilir.
3. **Ön bilgi** (önceki sınıf düzeyleri) destek olarak kullanılabilir; ölçülen şey yine ÖÇₙ'dir. Örnek: mol testinde izotop ve ortalama atom kütlesi.
4. **Sonraki çıktının ya da ÖÇₙ'nin derinliğini aşan bilgi kullanılmaz.** Örnek: KİM.10.1.3 redoks sorusunda yükseltgenme basamağı hesabı (Cr₂O₇²⁻'de +6) istenmez; programın "gösterge tanımlama, sembolik ve mikro açıklama" düzeyinde kalınır.
5. Öncüllü soruda üç öncülün üçü de ÖÇₙ'den olur.

**İçerik kuralları**
6. **Temsil düzeyleri:** Test modunda makro (gözlem/görsel), sembolik (denklem/formül) ve mikro (tanecik modeli) düzeylerinin üçü de bulunur. Tek soruda düzey etikette belirtilir.
7. **Somutlaştırma (analoji) bağlamı:** Soyut kavramlarda analoji kullanılabilir (bilye, ölçek, "msr", düzine/deste). Analoji ile hedef kavram arasında **tek ve tutarlı bir eşleme** kurulur; analoji yanlış bir genelleme taşımamalı. Örnek hata: "ölçek" önce hacim, sonra sayı standardı olarak kullanılırsa "mol bir hacimdir" yanılgısını besler.
8. **Günlük hayat/teknoloji bağlamı:** Pil, paslanma, saç açıcı, nefes vb. Kullanılan değerler gerçek veriyle uyumludur (örnek hata: "bir nefeste 0,05 mol CO₂", gerçekte ≈ 0,001 mol).
9. **Tanecik modeli/genel gösterimde** sonucu belirleyen varsayım gövdede verilir. Örnek: A + BC → AC + B modelinde "A bir metaldir" yazılmazsa I–II öncülleri iki yönlü okunur.

**Test modu kuralları**
10. 8 ve üstü soruda en az 4 farklı Tip kullanılır; aynı Tip art arda en fazla 2 kez gelir (Tip'i öğretmen seçtiyse aranmaz).
11. Aynı cevap harfi art arda en fazla 2 kez gelir; harfler dengeli dağılır.
12. **Olumsuz kök:** testte ≤ %25, kitapta (havuzda) ≤ %15. Olumsuz kelime altı çizili ve kalın yazılır; çift olumsuz yasaktır.

**Etiket:** `sinif: Sınıf1 · hedef_cikti: ÖÇₙ · kapsanan_ciktilar: [ÖÇₙ] · alt_baslik: n.x · temsil: makro|sembolik|mikro · tip: TipX`

**Kontrol**
- [ ] Sonraki çıktıyı bilmeden çözülebiliyor mu? Önceki çıktı varsa yalnız ara adım mı?
- [ ] ÖÇₙ'nin derinliğini aşan bir işlem (ör. yükseltgenme basamağı) var mı?
- [ ] Hangi alt başlığı ölçtüğü belli mi?
- [ ] Analoji varsa eşleme tek ve tutarlı mı?
- [ ] Sayısal değerler gerçek veriyle uyumlu mu?
- [ ] (Test) Tip çeşitliliği, harf dağılımı, olumsuz kök oranı uygun mu?

**Kimya demosu (KİM.10.1.1)**

*Demo 1 · Tip3g, olumlu kök, makro*
Bir öğrenci mutfakta yaptığı gözlemleri not ediyor:
I. Karbonat ile sirke karıştırılınca kabarcık çıkması
II. Buz erirken çevreden ısı alınması
III. Kesilen elmanın yüzeyinin zamanla kahverengiye dönmesi
**Bu gözlemlerden hangileri kimyasal değişime kanıt olarak kullanılabilir?**
A) Yalnız I  B) Yalnız II  C) I ve II  **D) I ve III**  E) I, II ve III
*Çeldirici II: "enerji değişimi varsa kimyasal değişimdir" yanılgısı.*

*Demo 2 · Tip3b Çıkarım, makro + mikro*
Kapalı bir kapta magnezyum şerit yakıldığında parlak bir ışık çıkıyor ve beyaz bir katı oluşuyor. Kabın toplam kütlesi değişmiyor.
**Buna göre aşağıdaki yorumlardan hangisi yapılabilir?**
**A) Oluşan beyaz katı, magnezyumdan farklı bir maddedir.**
B) Işık çıkışı tepkimenin ısı aldığını gösterir.
C) Kütle değişmediğine göre kimyasal değişim gerçekleşmemiştir.
D) Magnezyum atomları başka bir elementin atomlarına dönüşmüştür.
E) Beyaz katının oluşması fiziksel değişimin göstergesidir.

---

### Sınıf2 · Tema Sorusu  ✅ Onaylandı (06.12.2026)

**Tanım:** Aynı tema içinde ÖÇₙ ile birlikte önceki çıktıları da kapsayan, birden fazla çıktıyı birleştiren soru. Ünite ya da tema tekrarında ve deneme sınavında kullanılır. Örnek kaynak: Orbital, Sıvılar (9.2.7–13), Kimyasal Bağ (9.2.1–6), Atom/Periyodik (9.1.3–8), Kimya Hayattır (9.1.1–2) test sayfaları.

**Üretim birimi**
- **Varsayılan: tek birleştirici soru.**
- **Tema testi modu:** N soruluk test. En az **%50'si birleştirici** Sınıf2 sorusu olur; kalanlar ÖÇ₁…ÖÇₙ'den tek çıktılı (Sınıf1 düzeyinde) olabilir. N yeterliyse kapsamdaki her çıktı en az bir kez sorulur.
- **Tema bölümü:** Öğretmen tüm tema yerine bir konu başlığı seçebilir; kapsam ÖÇₐ…ÖÇₙ aralığı olur (ör. sıvılar 9.2.7–9.2.13).

**Kapsam kuralları**
1. **ÖÇₙ zorunludur.** Soru ÖÇₙ'yi mutlaka ölçer.
2. ÖÇₙ'ye ek olarak önceki çıktılardan **en az biri** kapsanır. Yalnız ÖÇₙ'yi kapsıyorsa soru Sınıf1'dir. **Kapsanan çıktı sayısında üst sınır yoktur;** ÖÇ₁…ÖÇₙ'nin tamamı kapsanabilir.
3. **Sonraki çıktılar kesinlikle kapsanmaz.** Gerekirse veri hazır verilir: ÖÇₙ = 10.1.5 sorusunda denklem denkleştirilmiş (10.1.6) ve ürün miktarı doğrudan (10.1.7 stokiyometri gerekmesin diye) verilir.
4. **Başka temanın bilgisi:** Veri soruda verilirse kullanılabilir (ör. EN tablosu verilerek bağ türü sorulması). Öğrencinin değeri hatırlaması gerekiyorsa o bilgi ölçülmüş sayılır ve **yasaktır** (ör. bağ temasında N ile S'nin EN'sini ezberden karşılaştırtmak).
5. Çıktılar soruda **gerçekten birleşir**; yan yana iki ayrı mini soru olmaz. Öncüllü türde öncüller farklı çıktılara dağıtılabilir; ÖÇₙ en az bir öncülde yer alır.

**Birleştirme biçimleri**
- **(a) Zincir:** Bir çıktının sonucu ötekinin girdisidir (etkileşim türü → atom kimliği → kutupluluk).
- **(b) Öncül dağılımı:** Öncüller farklı çıktılara dağılır (I–II kaynama, III buhar basıncı).
- **(c) Veri + kural:** Verilen tablo ile programdaki eğilim birlikte kullanılır (erime/sertlik tablosu + periyodik eğilim).
- **(d) Tek model, çok yorum:** Bir şema üzerinden birden fazla çıktı (HF şeması → değerlik, bağ, Lewis, polarlık).

**İçerik kuralları**
6. Sınıf1'in içerik kuralları (6–9: temsil düzeyleri, analoji tutarlılığı, gerçek veri, model varsayımı) aynen geçerlidir.
7. **Kimya bağı zorunlu:** Kariyer, disiplin gibi konularda bile soru kimya içeriği taşır (genel kariyer tavsiyesi sorusu kabul edilmez).
8. **Güncel ve güvenli malzeme/terim:** "amyant tel" yerine "seramikli tel"; çamaşır suyu gibi yükseltgenlerin etkileşimi doğru ifade edilir ("gaz çıkışı gözlenmez" ≠ "etkileşmez").
9. **"Ulaşılabilir" kökünde** yargı verinin desteklediği kadar olur; iki uç noktadan genelleme yapılmaz.
10. Görsel metinle çelişmez (ör. emisyon düzeneğinde dış ışık kaynağı çizilmez).

**Test modu kuralları**
11. Sınıf1 test kuralları (10–12: Tip çeşitliliği, cevap harfleri, olumsuz kök) aynen geçerlidir.
12. Birleştirici soru oranı ≥ %50; her çıktı en az bir kez (N yeterliyse).

**Etiket:** `sinif: Sınıf2 · hedef_cikti: ÖÇₙ · kapsanan_ciktilar: [ÖÇ₁, ÖÇₙ …] · birlestirme: zincir|oncul|veri_kural|model · temsil · tip`

**Kontrol**
- [ ] ÖÇₙ var mı? Önceki çıktılardan en az biri var mı?
- [ ] Kapsanan çıktıların hepsi ÖÇₙ'den önce mi ve aynı temada mı?
- [ ] Başka temadan bilgi ezberden mi isteniyor, veri olarak mı verilmiş?
- [ ] Çıktılar tek bir çözümde birleşiyor mu? Birleştirme biçimi belli mi?
- [ ] (Test) Birleştirici oran ≥ %50, çıktı dağılımı, harf/olumsuz kök kuralları uygun mu?

**Kimya demosu (ÖÇₙ = KİM.10.1.5 · kapsanan: 10.1.3, 10.1.5 · Tip6d · zincir/öncül dağılımı)**
Bakır tel, gümüş nitrat çözeltisine daldırılıyor. Bir süre sonra telin yüzeyinde gümüş metali birikiyor ve çözelti maviye dönüyor. Tepkimede 0,2 mol gümüş oluşuyor.
Cu(k) + 2AgNO₃(suda) → Cu(NO₃)₂(suda) + 2Ag(k)
**Buna göre**
I. Çözeltinin maviye dönmesi, gerçekleşen redoks tepkimesinin gözlemlenebilir bir göstergesidir. *(10.1.3)*
II. Oluşan gümüş atomu sayısı 1,204×10²³'tür. *(10.1.5)*
III. Telin yüzeyinde biriken katı, bakır atomlarının gümüş atomlarına dönüşmesiyle oluşmuştur. *(10.1.3 mikro; atom dönüşümü yanılgısı)*
**yargılarından hangileri doğrudur?** (Avogadro sayısı: 6,02×10²³)
A) Yalnız I  B) Yalnız II  **C) I ve II**  D) II ve III  E) I, II ve III

*ÖSYM 2026'ya göre güncellendi (13.12.2026): öncül öncesi giriş kalın ve noktalamasız ("Buna göre", "… ile ilgili"); kapanış kalın (ÖY-K1, K2, K4, G4).*

---

### Sınıf3 · Bağlam Sorusu – Tek Çıktı  ✅ Onaylandı (06.12.2026)

**Tanım:** Tek bir bağlama bağlı **N soruluk set.** N, öğretmen tarafından esnek olarak seçilir: **en az 2, en fazla 6** (varsayılan 2; tam sayfada 4–6). Basılı sayfada set ya sağ sütunda 2 ya da tam sayfada 4–6 sorudur; öğretmen 3 derse PDF'ten önce "iki mi, dört mü?" diye sorulur. PDF istenmiyorsa 3 soruluk set yazılabilir. Bütün sorular yalnız ÖÇₙ'yi ölçer. Ferrum'daki BAĞLAM KUR karşılığıdır. Örnek kaynak: Ferrum BAĞLAM KUR setleri (10.1.1, 10.1.3, 11.1.6, 11.1.7, 11.1.8, 9.1.8).

**Alt biçimler**
| Kod | Ad | Bağlam | Örnek |
|---|---|---|---|
| **3a** | Otantik bağlam | Deney/gözlem kaydı, laboratuvar, günlük hayat, gerçek bir olay | KOH + Fe(NO₃)₃ çökelmesi, Mg + HCl gaz hacmi, mağara oluşumu |
| **3b** | Veri uyaranı | Model, diyagram ya da veri kesiti (gerçek hayat durumu olmadan) | Orbital görselleri, orbital diyagramı, periyodik tablo kesiti |

**Set girişi:** Yalnız **"a–b. soruları aşağıdaki bilgilere göre cevaplayınız."** cümlesi (a, b setin ilk ve son soru numarası; iki soruda "a ve b. soruları …"). Set üstüne "Bağlam Kur" yazılmaz (Dizgi Standardı DZ9).

**Bağlam kuralları** (MEB Bağlam Temelli Soru Yazım Kılavuzu)
1. **3a'da** bağlam gerçekçi ve öğrencinin karşılaşabileceği bir durumdur: mutfak, okul, laboratuvar, sağlık, çevre, sanayi, doğa olayı. **3b'de** bu kural aranmaz.
2. **İşlevsellik testi (3a ve 3b):** her soru bağlamdaki veri okunmadan çözülemez.
3. Cevap bağlamda doğrudan yazmaz. Bağlam ile alan bilgisi birlikte gerekir.
4. Bağlam N sorunun hepsini besleyecek kadar veri içerir; kullanılmayan veri bırakılmaz.
5. Kullanılan değerler gerçek veriyle uyumludur (ör. NO + O₃ için k ≈ 10⁷ L·mol⁻¹·s⁻¹). Basit kinetik varsayılan sorularda karmaşık mekanizmalı tepkime (H₂ + Cl₂ zincir tepkimesi) seçilmez; gerekirse hipotetik X + Y kullanılır.
6. **Birim ve gösterim tutarlılığı:** bağlam, tablo ve sorular aynı birimi kullanır (örnek hata: tabloda "temas yüzeyi (cm³)", soruda cm²).
7. **Görsel-metin uyumu:** görsel neyi gösteriyorsa metin onu söyler (örnek hata: tek orbital çizilip "2 elektron" ile alt düzeyin kastedilmesi; katman modelinde tek halka).

**Kapsam kuralları**
8. Setteki **her soru** yalnız ÖÇₙ'yi ölçer. Bir soru bile başka bir çıktıyı ölçüyorsa set **Sınıf4** olur.
9. Doğru ya da yanlış olsun, hiçbir öncül veya seçenek ÖÇₙ dışı bilgi gerektirmez (örnek hata: orbital setinde fiziksel hâl, moleküler yapı, yükseltgenme basamağı, asitlik). Hedef çıktının dayandığı önceki çıktı bunun dışındadır (Sınıf1 madde 2).

**Set kuralları**
10. **Bağımsızlık:** her soru tek başına çözülür. "Bir önceki soruda bulduğunuz …" yasaktır.
11. **Bilgi bağımlılığı yasağı:** bir sorunun ihtiyaç duyduğu veri bağlamda ya da kendi kökünde olur; başka bir sorunun kökünde olmaz (örnek hata: k değeri 17. sorunun kökünde, 20. soru da ona muhtaç). Bir sorunun cevabı başka sorunun girdisi olmaz (denklem gerekiyorsa köke yazılır).
12. **İpucu ve tekrar yasağı:** bir sorunun öncülü ya da seçeneği diğerinin cevabını ele vermez; aynı ifade iki soruda tekrar edilmez.
13. **Çeşitlilik:** N ≥ 3 ise set içinde en az iki farklı Tip kullanılır. Örnek: öncüllü + sütunlu seçenek + hesap + değişken belirleme.
14. **Kademeli zorluk:** set kolayla başlar, zorla biter, arada geri düşmez. N = 2 → K, Z · N = 3 → K, O, Z · N = 4 → K, O, O, Z · N = 5 → K, O, O, O, Z ya da K, O, O, Z, Z · N = 6 → K, K, O, O, Z, Z. Kolay sorusu olmayan üst düzey testte set ortayla başlar.
15. **Alt başlık dağılımı:** mümkünse her soru ÖÇₙ'nin farklı bir alt başlığını ya da süreç bileşenini ölçer.
16. **Cevap harfleri:** aynı harf art arda gelmez ve sette en fazla 2 kez kullanılır.
17. **Olumsuz kök:** sette en fazla 1.
18. Çeldiriciler kavram yanılgısından, gerçek hesap hatasından ya da **doğru ama veriden çıkmayan bilgiden** gelir; saçma çeldirici yazılmaz. Doğru ama ilgisiz çeldirici varsa kök kaynağı daraltır ("yalnız grafiğe göre").
19. **Sahne (3a ve 4a; BK10–BK13, `Baglam_Kurallari.md`):** bağlam hikâye + veri taşıyan çok katmanlı görsel + tablo ya da grafik olarak kurulur; bankadaki kayıt düz metin ya da tek basit tabloyla aktarılmaz. Kök kaynakları birlikte işaret eder; sette en az bir değişken kontrolü, model değerlendirme ya da yeni koşula aktarma sorusu vardır. Görsel kalitesi kullanıcının 13.12.2026 örneklerinin altına inmez.

**Etiket:** Set için `sinif: Sınıf3 · alt_bicim: 3a|3b · set_id · N · hedef_cikti`. Her soru için ayrıca `tip · zorluk · alt_baslik · cevap`.

**Kontrol**
- [ ] N doğru mu? Her soru bağımsız mı, başka sorunun kökündeki veriye muhtaç mı?
- [ ] Bütün sorular yalnız ÖÇₙ'yi mi ölçüyor? (Değilse → Sınıf4)
- [ ] Bağlam işlevsel mi? Bütün veriler kullanılıyor mu? Birimler tutarlı mı?
- [ ] Sorular arasında tekrar ya da ipucu var mı? Setteki her öncül ve seçenek öteki soruların cevaplarıyla okundu mu; aynı yanılgı sette bir kez mi?
- [ ] Sahne (madde 19): hikâyede amaç, işlem, sabitler ve kabul var mı? Görsel veri taşıyor, en az iki temsil düzeyini bağlıyor mu? Kanıt haritasında her soru en az bir kez iki kaynağı birleştiriyor mu? `cizim` alanı tek okumada çizilebilecek ayrıntıda mı?
- [ ] Zorluk kademeli mi? Tipler çeşitli mi? Harf ve olumsuz kök kuralı uygun mu?

**Kimya demosu (Sınıf3a · KİM.11.1.6 · PDF'siz üç soruluk örnek)**

*1–3. soruları aşağıdaki bilgilere göre cevaplayınız.*
Bir öğrenci, sabit sıcaklıkta bir erlendeki seyreltik HCl çözeltisine fazla miktarda magnezyum şerit atıyor. Oluşan hidrojen gazını ters çevrilmiş dereceli bir silindirde topluyor ve gaz hacmini 20 saniyede bir kaydediyor.
Mg(k) + 2HCl(suda) → MgCl₂(suda) + H₂(g)

| Zaman (s) | 0 | 20 | 40 | 60 | 80 |
|---|---|---|---|---|---|
| H₂ hacmi (mL) | 0 | 30 | 50 | 62 | 68 |

**1. (K · Tip5d · 11.1.6c)** İlk 20 saniyede H₂ gazının ortalama oluşma hızı kaç mL/s'dir?
A) 0,3  B) 1,0  **C) 1,5**  D) 2,5  E) 3,4

**2. (O · Tip5a · 11.1.6a-b)** **Buna göre** I. 0–40 s arasındaki ortalama hız, 40–80 s arasındakinden büyüktür. II. Tepkime hızı zamanla azalmaktadır. III. 80. saniyede tepkime tamamen durmuştur. **yargılarından hangileri veriye dayalıdır?**
A) Yalnız I  B) Yalnız II  C) Yalnız III  **D) I ve II**  E) II ve III

*ÖSYM 2026'ya göre güncellendi (13.12.2026): öncül öncesi giriş kalın ve noktalamasız ("Buna göre", "… ile ilgili"); kapanış kalın (ÖY-K1, K2, K4, G4).*

**3. (Z · Tip3j · 11.1.6ç)** Gaz hacmindeki artışın zamanla yavaşlamasının nedeni aşağıdakilerden hangisidir?
A) Magnezyum yüzeyinin zamanla genişlemesi
**B) H⁺ derişiminin zamanla azalması**
C) Taneciklerin kinetik enerjisinin zamanla azalması
D) Tepkime ilerledikçe aktivasyon enerjisinin artması
E) Oluşan H₂'nin tepkimeyi geri yönde ilerletmesi

---

### Sınıf4 · Bağlam Sorusu – Tema  ✅ Onaylandı (06.12.2026)

**Tanım:** Sınıf3 ile aynı yapıda bir N soruluk set (N: öğretmen seçer, 2–6). Farkı kapsamdadır: set, Sınıf2'deki gibi tema ya da tema bölümünden (ÖÇₐ…ÖÇₙ) birden fazla çıktıyı ölçer. Örnek kaynak: Orbital TYT bağlam setleri (petrol rafinerisi, KCl, bağ üçgeni, DNA, ağaç/selüloz, demir birim hücre, KClO₃, demir-çelik, Everest).

**Set başlığı:** **"1–N. soruları aşağıdaki bilgilere göre cevaplayınız."** Alt biçimler Sınıf3 ile aynı (**4a** otantik bağlam, **4b** veri uyaranı).

**Kapsam kuralları**
1. Set bir bütün olarak **en az 2 farklı çıktıyı** ölçer ve **ÖÇₙ'yi en az bir soruda** ölçer. Bütün sorular tek çıktıyı ölçüyorsa set **Sınıf3'tür.**
2. **Birleştirici soru:** N ≥ 3 ise en az bir soru iki çıktıyı aynı çözümde birleştirir (Sınıf2 kapsamında). Diğer sorular tek çıktılı olabilir.
3. Sonraki çıktılar ölçülmez. Başka tema ya da sınıf düzeyinin bilgisi **veri olarak metinde verilirse** kullanılabilir (ör. birim hücrede köşe atomunun 1/8 katkısı metinde açıklanır); ezberden istenirse yasaktır (ör. bağ temasında EN sıralamasını ezberden sormak).
4. Önerilen sıra: önceki çıktıdan başlayıp ÖÇₙ'ye ilerleyen sorular; zorluk da bu sırayla artar.

**Bağlam kuralları** (Sınıf3 bağlam kurallarına ek)
5. **Disiplinlerarası bağlam serbesttir** (biyoloji, fizik, sağlık, endüstri, zanaat, doğa). Öteki disiplinin bilgisi metinde verilir; ölçülen şey kimya çıktısıdır. Öteki disiplini ölçen öncül ya da seçenek yazılmaz (ör. DNA setinde fosfodiester hidrolizi).
6. **Zengin ama cevabı söylemeyen bağlam:** metin + görsel/tablo/model. Metni yeniden ifade etmekten ibaret öncül yasaktır (ör. meslek gruplarının görevleri metinde yazılıyken "hangi grup ne yapar" sormak). Cevap ezber bilgiye de dayanmaz; bağlamdan çıkarılamayan bilgi (ör. tankerde hangi piktogramın olmadığı) işlevsellik testini geçemez.
7. **Koşul tutarlılığı:** doğru cevap bağlamdaki koşulda da doğrudur (örnek hata: 200 atm ve −40 °C'deki O₂ için "gerçek hacim ideal hesaptan büyüktür"; bu koşulda Z < 1).
8. **Model ve diyagram verileri gerçek sıralamaya uyar** (örnek hata: bağ üçgeninde NaF'nin Na₂O ve Na₃P'den daha az iyonik çizilmesi; diyagram ile kimya bilgisi farklı cevaba götürür).
9. Deney yorumunda yaygın yanılgıyı doğruymuş gibi kuran bağlam kullanılmaz (ör. su akışının sapmasını yalnız kalıcı dipolle açıklamak).
10. **Karar/uygulama sorusu** önerilir: bağlamdaki sonucun günlük hayata aktarımı ("… en bilinçli uygulama hangisidir?").

**Set kuralları:** Sınıf3'ün bütün set kuralları geçerlidir: bağımsızlık ve bilgi bağımlılığı yasağı, ipucu/tekrar yasağı, en az iki farklı Tip, kademeli zorluk, aynı harf art arda gelmez ve sette en fazla 2 kez, sette en fazla 1 olumsuz kök; çeldirici yanılgıdan, hesap hatasından ya da veriden çıkmayan doğru bilgiden.

**Etiket:** Set için `sinif: Sınıf4 · alt_bicim: 4a|4b · set_id · N · hedef_cikti · kapsanan_ciktilar`. Her soru için ayrıca kendi `kapsanan_ciktilar · birlestirici: evet|hayır · tip · zorluk · cevap`.

**Kontrol**
- [ ] Sette en az 2 çıktı var mı? ÖÇₙ var mı? Sonraki çıktı yok mu? (Tek çıktı → Sınıf3)
- [ ] N ≥ 3 ise en az bir birleştirici soru var mı?
- [ ] Başka tema/disiplin bilgisi metinde mi veriliyor?
- [ ] Öncüller metni tekrar etmiyor mu? Cevap ezbere dayanmıyor mu?
- [ ] Doğru cevap bağlamdaki koşulda da doğru mu? Diyagram verileri gerçekle uyumlu mu?
- [ ] Sahne kuralları (Sınıf3 madde 19, BK10–BK13) karşılanıyor mu?
- [ ] Sınıf3'ün set kontrolleri geçti mi?

**Kimya demosu (Sınıf4a · ÖÇₙ = KİM.10.1.9 · kapsanan: 10.1.5, 10.1.8, 10.1.9 · PDF'siz üç soruluk örnek)**

*1–3. soruları aşağıdaki bilgilere göre cevaplayınız.*
Bir bisikletçi, bisikletinin lastiğini sabah serin havada şişiriyor. Öğleye kadar sıcak asfaltta bekleyen bisikletin lastiğindeki hava ısınıyor. Lastik hacminin değişmediği ve lastiğin hava sızdırmadığı kabul ediliyor.

**1. (K · Tip1 · 10.1.8)** Lastikteki havanın sıcaklığı arttığında, I. taneciklerin ortalama hızı artar. II. taneciklerin lastik çeperine birim zamanda çarpma sayısı artar. III. taneciklerin boyutu büyür. **yargılarından hangileri doğrudur?**
A) Yalnız I  B) Yalnız II  C) Yalnız III  **D) I ve II**  E) I, II ve III

**2. (O · Tip3h · 10.1.9)** Lastikteki havanın basıncı (P) ile mutlak sıcaklığı (T) arasındaki matematiksel model hangisidir? (k: sabit)
A) P·T = k  B) P + T = k  **C) P/T = k**  D) P − T = k  E) P/T² = k

**3. (Z · Tip1 · birleştirici: 10.1.9 + 10.1.5 + 10.1.8)** Başka bir gün, basıncı 3,3 atm olan bu lastikten hava boşaltılarak basınç 3,0 atm'ye düşürülüyor. Sıcaklık ve hacim değişmiyor. **Buna göre** I. Lastikteki havanın mol sayısı azalmıştır. II. Birim hacimdeki tanecik sayısı azalmıştır. III. Taneciklerin ortalama kinetik enerjisi azalmıştır. **yargılarından hangileri doğrudur?**
A) Yalnız I  **B) I ve II**  C) I ve III  D) II ve III  E) I, II ve III

*ÖSYM 2026'ya göre güncellendi (13.12.2026): öncül öncesi giriş kalın ve noktalamasız ("Buna göre", "… ile ilgili"); kapanış kalın (ÖY-K1, K2, K4, G4).*

---

### Sınıf5 · OYSS Sorusu (Açık Uçlu)  ✅ Onaylandı (06.12.2026)

**Tanım:** MEB Ortak Yazılı Sınav Sistemi (OYSS) ve "Yazılıya Hazırlanıyorum" örneklerine benzeyen, beceri temelli **açık uçlu** soru. Bir bağlam ve ona bağlı alt maddelerden oluşur (1.1, 1.2 …). **Alt madde sayısında sınır yoktur** (en az 1). Her alt madde puanlama anahtarıyla birlikte üretilir. Örnek kaynak: MEB 9, 10, 11. sınıf 1. Dönem 1. Yazılı "Yazılıya Hazırlanıyorum" kitapçıkları (7 / 7 / 6 ana soru; 23 / 15 / 21 alt madde; toplam 100).

**MEB çerçevesi** (OYSS Uygulama Kılavuzu ve 2026 yazılı örnekleri)
- Okul ortak sınavları **açık uçlu ya da kısa cevaplı** sorulardan oluşur. Çoktan seçmeli, eşleştirme ve doğru-yanlış **kullanılmaz.**
- Zümre, seçilen senaryodaki öğrenme çıktıları için soru ve **puanlama anahtarını** OYSS'ye girer. Toplam puan 100'dür; her alt maddenin puanı ayrı belirlenir.

**Kapsam kuralları**
1. **Her ana soru tek bir öğrenme çıktısına (ÖÇₙ) ve bir alan becerisine (FBAB) bağlanır.** Önceki çıktılar yalnızca ön bilgi olarak kullanılır, ölçülmez.
2. Aynı çıktı birden fazla ana soruda kullanılabilir (ör. 9. sınıfta 5 ve 6. sorular ikisi de 9.1.4).
3. **Alt maddeler çıktının süreç bileşenlerini sırayla izler.** Üretimde önce ÖÇₙ'nin süreç bileşenleri (a, b, c, ç, d …) listelenir; her bileşen bir alt maddeye dönüşür, komşu bileşenler birleşebilir. Örnek: KİM.9.1.2 (a yapılandırır → b özetler → c tahmin eder → ç akıl yürütür → d değerlendirir) → 2.1 → 2.5.

**Anatomi**
```
1. [Bağlam: olay/deney/tablo/görsel/tanecik modeli – 8–25 satır]
   Tablo ve görseller başlıklıdır: "Tablo: …", "Görsel: …"
   Buna göre 1.1, 1.2 ve 1.3'te yer alan soruları cevaplayınız.

1.1. a) [Görev] …          ← her parça tek görevli
     b) [Görev] …
     [Cevap alanı: başlıklı boş tablo / çizim kutusu / satırlar]
1.2. …

İç içe bağlam (gerekirse):
2.1. [Alt bağlam 1]  → 2.1.1, 2.1.2
2.2. [Alt bağlam 2]  → 2.2.1, 2.2.2, 2.2.3
```

**Görev türleri** (alt maddeler basitten karmaşığa sıralanır)

| Düzey | Görevler | Cevap alanı | Önerilen puan |
|---|---|---|---|
| Belirleme | belirleyiniz, yazınız, sınıflandırınız, tabloyu doldurunuz, tek cümleyle özetleyiniz, değişkenleri yazınız | Boş tablo, kısa satır | 3–6 |
| Açıklama / Hesap | açıklayınız, ilişkilendiriniz, hesaplayınız (işlem basamaklarıyla), sayısal kanıtla açıklayınız | 3–5 satır, işlem alanı | 4–8 |
| Önerme ve iddia | önerme oluşturunuz, öğrenci iddialarından desteklenen/desteklenmeyenleri belirleyiniz, çıkarımın geçerliliğini sınayınız, veriye dayalı tahminde bulununuz | Satır / tablo | 4–7 |
| Sorgulama | araştırılabilir problem cümlesi yazınız, hipotez kurunuz, hipotezi sonuçlara göre geliştiriniz, matematiksel model kurunuz | Satır | 3–9 |
| Tasarım / Problem çözme | deney planı tablosu, çözüm önerisi + beklenen etki + değerlendirme döngüsü, tasarım karşılaştırma | Başlıklı tablo | 6–9 |
| Modelleme | tanecik modelini çiziniz ve açıklayınız | Çizim kutusu + açıklama | 10–12 |

**Kurallar**
1. **Her parça (a, b, c …) tek görevlidir.** Çok görevli alt maddede (ör. "gösterge belirle + model çiz + açıkla") cevap alanı başlıklı tabloyla görevlere bölünür.
2. Alt maddeler birbirinden bağımsız puanlanır; 1.1'i yapamayan öğrenci 1.2'ye başlayabilir. Aynı içerik iki alt maddede tekrar sorulmaz.
3. Bağlamda sonuç yorumu verilmez; gözlem ve veri verilir, yorumu öğrenci yapar. Soru kökü bağlamda olmayan veriye başvurmaz (örnek hata: görselde pH yokken "pH değerlerini dikkate alarak").
4. Cevap alanının biçimi (tablo başlıkları, çizim kutusu) soruyla birlikte tanımlanır.
5. **Bilinçli yanlış önerme ile model sınama** önerilir: öğretmen modelinde bir önerme kasıtlı olarak yanlış konur, öğrenci verilerle sınar (ör. "Tepkimeden önce ve sonra molekül sayısı değişmez").
6. Tarih, kişi ve keşif bilgileri birbiriyle tutarlıdır (örnek hata: 1913 tarihli varsayımda 1932'de keşfedilen nötrona gönderme). Sayılar bilimsel gösterimle yazılır (1,806×10²⁴; "18,06×10²³" değil).

**Puanlama anahtarı (her alt madde için zorunlu)**
- **TAM PUAN (x PUAN):** Beklenen eksiksiz cevap, örnek cevap metniyle. Gerekirse "Alternatif cevap:" satırı.
- **KISMİ PUAN — iki biçim:**
  - **Analitik** (hesap, tablo doldurma, listelenebilir ögeler): başlıkta parça puanları "KISMİ PUAN (1/1/1/1 PUAN)"; her ögenin yanında "(1 puan)". Parçaların toplamı tam puana eşittir; 0,5 puan kullanılabilir.
  - **Dereceli** (gerekçelendirme, iddia değerlendirme): "KISMİ PUAN (5 PUAN)" altında 4 / 3 / 2 / 1 puanlık düzey tanımları.
- **Yaratıcı görevlerde** (problem cümlesi, hipotez, deney planı) tam puan bir **ölçüt listesiyle** tanımlanır ve **Örnek 1 / Örnek 2** verilir.
- **SIFIR PUAN:** "Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır."
- **Not satırı:** "Aynı anlamı taşıyan bilimsel olarak doğru ifadeler kabul edilir." Yaygın yanılgı içeren cevabın puan almayacağı ayrıca belirtilir.
- Bağlamdaki veriyi aynen kopyalamak tek başına puan almaz; puan yorum, ilişkilendirme ya da gerekçeye verilir.

**Sınav modu (OYSS yazılısı):** 6–7 ana soru (MEB senaryosu varsa senaryodaki sayı), 15–25 alt madde, toplam 100 puan. Sınav sonunda iki tablo:
- **Öğrenme Çıktısı – Soru No – Beceriler** tablosu.
- **Puanlama Tablosu:** her alt maddenin puanı ve TOPLAM = 100.

**Türlerle ilişkisi:** Sınıf5'te seçenek olmadığı için türler şu biçimde kullanılır:
- **T02 / T03:** bağlamın uyaranı olarak (görsel, tablo, grafik).
- **T01:** öncül/iddia değerlendirme olarak (ör. "Öğrenci iddialarından hangilerinin verilerle desteklendiğini belirleyiniz ve desteklenmeyenleri gerekçelendiriniz.").

**Etiket:** `sinif: Sınıf5 · hedef_cikti · beceri (FBAB) · surec_bilesenleri[] · alt_maddeler[{no, parcalar[{harf, gorev, puan}], puanlama: analitik|dereceli, tam, alternatif?, kismi[], sifir, not?}] · toplam_puan`

**Kontrol**
- [ ] Çoktan seçmeli öğe yok mu?
- [ ] Ana soru tek çıktıya ve bir beceriye bağlı mı? Alt maddeler süreç bileşenlerini sırayla izliyor mu?
- [ ] Her parça tek görevli mi, alt maddeler bağımsız puanlanabiliyor mu, tekrar var mı?
- [ ] Soru kökü bağlamda olmayan veriye başvuruyor mu?
- [ ] Tam / kısmi / sıfır puan yazıldı mı? Analitikte kısmi toplamı = tam puan mı?
- [ ] Cevap alanı tanımlandı mı? (Sınav modunda) toplam 100 mü?

**Kimya demosu (KİM.11.1.7 · Bilimsel sorgulama · 20 puan)**

**1.** Özdeş efervesan tabletler suya atıldığında gaz çıkışı gözlenir. Bir öğrenci grubu, tepkimenin hızını etkileyen faktörleri incelemek için özdeş tabletlerle aşağıdaki deneyleri yapıyor. Gaz çıkışının bittiği an tepkimenin tamamlandığı an olarak kabul ediliyor.

*Tablo: Efervesan tablet deneylerinin verileri*

| Deney | Tabletin hâli | Su sıcaklığı (°C) | Su hacmi (mL) | Gaz çıkışının bitme süresi (s) |
|---|---|---|---|---|
| 1 | Bütün | 20 | 200 | 60 |
| 2 | Bütün | 40 | 200 | 30 |
| 3 | Toz | 20 | 200 | 25 |

Buna göre 1.1, 1.2, 1.3 ve 1.4'te yer alan soruları cevaplayınız.

**1.1.** (4 puan · süreç a–b) Deney 1 ve 2'nin verilerini dikkate alarak araştırılabilir bir soru yazınız ve bu soruya yönelik bir hipotez kurunuz.
- TAM PUAN (4 PUAN): Soru: "Suyun sıcaklığı, efervesan tabletin tepkime hızını nasıl etkiler?" Hipotez: "Su sıcaklığı arttıkça gaz çıkışı daha kısa sürede tamamlanır."
- KISMİ PUAN (2/2 PUAN): araştırılabilir soru (2) · test edilebilir hipotez (2)
- SIFIR PUAN: Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır.

**1.2.** (5 puan · süreç c) Temas yüzeyinin tepkime hızına etkisini sınamak için hangi iki deneyin karşılaştırılması gerektiğini belirleyiniz ve bu karşılaştırmadaki değişkenleri yazınız.
*Cevap alanı:* Deneyler: … / Bağımsız değişken: … / Bağımlı değişken: … / Kontrol değişkenleri: …
- TAM PUAN (5 PUAN): Deneyler: 1 ve 3. Bağımsız değişken: tabletin hâli (temas yüzeyi). Bağımlı değişken: gaz çıkışının bitme süresi (tepkime hızı). Kontrol değişkenleri: su sıcaklığı, su hacmi ve tablet miktarı.
- KISMİ PUAN (1/1/1/1/1 PUAN): Deney 1 ve 3 (1) · bağımsız: tabletin hâli/temas yüzeyi (1) · bağımlı: gaz çıkışının bitme süresi/tepkime hızı (1) · kontrol: su sıcaklığı (1); su hacmi ve tablet miktarı (1)
- SIFIR PUAN: Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır.

**1.3.** (4 puan · süreç ç) Tablodaki sürelerden yararlanarak sıcaklığın ve temas yüzeyinin tepkime hızına etkisini açıklayınız.
- TAM PUAN (4 PUAN): "Su sıcaklığı 20 °C'den 40 °C'ye çıkınca gaz çıkışının bitme süresi 60 saniyeden 30 saniyeye iner; tepkime hızlanır. Tablet toz hâline getirilince süre 60 saniyeden 25 saniyeye iner; tepkime hızlanır."
- KISMİ PUAN (2/2 PUAN): 20 → 40 °C'de süre 60 → 30 s, tepkime hızlanır (2) · toz hâlde süre 60 → 25 s, tepkime hızlanır (2)
- SIFIR PUAN: Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır.
- Not: Hızın kaç katına çıktığını söyleyen doğru ifadeler de kabul edilir.

**1.4.** (7 puan · süreç d–e) a) Deney 3'teki hız artışını tanecik düzeyinde açıklayınız. b) Deney 2'deki hız artışını çarpışma teorisiyle ilişkilendiriniz.
- TAM PUAN (7 PUAN): a) "Toz hâldeki tabletin suyla temas eden tanecik sayısı artar; birim zamandaki çarpışma sayısı, dolayısıyla etkin çarpışma sayısı artar." b) "Sıcaklık artınca taneciklerin ortalama kinetik enerjisi artar, aktivasyon enerjisini aşan tanecik oranı yükselir ve birim zamandaki etkin çarpışma sayısı artar."
- KISMİ PUAN a) (1/1/1 PUAN): suyla temas eden tanecik sayısı artar (1) · birim zamandaki çarpışma sayısı artar (1) · etkin çarpışma sayısı artar (1)
- KISMİ PUAN b) (1/2/1 PUAN): ortalama kinetik enerji artar (1) · aktivasyon enerjisini aşan tanecik oranı artar (2) · birim zamandaki etkin çarpışma sayısı artar (1)
- SIFIR PUAN: Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır.
- Not: "Sıcaklık artışı aktivasyon enerjisini düşürür" diyen cevap b'de puan almaz (yaygın yanılgı).

---

## B. SORU TÜRLERİ

### B.0 Bir soru hangi türe girer?

Bir soru aynı anda hem öncüllü hem görselli olabilir. Bu yüzden her soruda:
- **`tur` (birincil, tek değer):** sorunun çözümünü belirleyen yapı. Karar sırası:
  1. Numaralı öncüller (I-II-III) varsa → **T01 Öncüllü**
  2. Öncül yoksa ve çözüm görselin okunmasını gerektiriyorsa → **T02 Görselli**
  3. Öncül yoksa ve çözüm tablo ya da grafik okumasını gerektiriyorsa → **T03 Tablo/Grafikli**
  4. Hiçbiri yoksa → **Sözel**
- **`ek_uyaran` (ikincil, birden çok değer olabilir):** soruda bulunan diğer unsurlar (`gorsel`, `tablo`, `grafik`).

Örnek: Grafik verilip I-II-III yargıları sorulan bir soru `tur: T01 · ek_uyaran: [grafik]` olarak etiketlenir. Öğretmen sitede "grafikli sorular" filtresini seçtiğinde bu soru da listelenir.

---

### T01 · Öncüllü

**Tanım:** Üç numaralı yargı (I, II, III) verilir; doğru, kesin ya da ulaşılabilir olanların birleşimi sorulur.

**Anatomi**
```
[Giriş / uyaran (isteğe bağlı: görsel, tablo, grafik)]
**… ile ilgili**
  I.  <yargı>
 II.  <yargı>
III.  <yargı>
**yargılarından hangileri doğrudur?**
A) Yalnız I   B) Yalnız II   C) I ve II
D) I ve III   E) II ve III
```

*ÖSYM 2026'ya göre güncellendi (13.12.2026): öncül öncesi giriş kalın ve noktalamasız ("Buna göre", "… ile ilgili"); kapanış kalın (ÖY-K1, K2, K4, G4).*

**Kabul edilen kökler:** "… hangileri doğrudur?" · "… hangilerine kesinlikle ulaşılabilir?" · "… hangileri ortaktır?" · "… hangileri yanlıştır?" (seyrek, olumsuz kotadan sayılır)

**Öncül kuralları**
1. Her öncül **tek yargı** taşır. "ve" ile iki yargı birleştirilmez.
2. Öncüller benzer uzunluktadır (yaklaşık ±%30).
3. Öncüller birbirinin ipucu değildir. Biri doğruysa diğeri mantıken yanlış olmaz.
4. Yanlış öncül bilinen bir kavram yanılgısı ya da kapsam hatasıdır (v1 bölüm 0.3).
5. Tema sorusunda (Sınıf2) öncüller farklı çıktılara dağıtılabilir; ÖÇₙ en az bir öncülde bulunur.

**Seçenek kuralları**
1. Beş seçenek, yedi birleşimden seçilir: Yalnız I · Yalnız II · Yalnız III · I ve II · I ve III · II ve III · I, II ve III.
2. Seçenekler her zaman bu sırayla dizilir: tekler → ikililer → üçlü.
3. Her öncül en az iki seçenekte geçer.
4. Havuz genelinde doğru öncül sayısı dengelenir: yaklaşık %30'unda 1, %50'sinde 2, %20'sinde 3 doğru öncül.

**Varyantlar**
- **Diyalog öncüllü:** I-II-III yerine karakter görüşleri (Ali, Ece, Can) verilir; seçeneklerde adlar kullanılır.
- **Eşleştirme öncüllü:** üç eşleştirme öncül olarak verilir ("eşleştirmelerinden hangileri doğrudur?").

**Zorluk ayarı**
- K: Üç öncül de doğrudan bilgi.
- O: En az bir öncül veri okuma ve yorum gerektirir.
- Z: En az bir öncül hesap ya da çok adımlı çıkarım gerektirir; "kesinlikle" kökü kapsamı düşündürür.

---

### T02 · Görselli

**Tanım:** Çözüm için bir görselin okunması **zorunludur.** Görsel, metinde olmayan veriyi taşır.

**Görsel çeşitleri (kimya)**

| Kod | Görsel | Kullanım örneği |
|---|---|---|
| G1 | Tanecik modeli (alt mikro) | Saf madde/karışım, tepkime öncesi/sonrası, hâl değişimi |
| G2 | Deney düzeneği | Isıtma, damıtma, elektroliz, gaz toplama, çözünme |
| G3 | Molekül / yapı / Lewis gösterimi | Bağ türü, polarlık, geometri |
| G4 | Atom modeli / orbital / elektron dizilimi | Atom teorileri, katman/orbital doluluğu |
| G5 | Periyodik tablo kesiti | Konumdan özellik çıkarma |
| G6 | Günlük hayat fotoğrafı ya da çizimi | Paslanma, mayalanma, ambalaj, etiket |
| G7 | Şema / kavram haritası / akış | Sınıflandırma, süreç basamakları |
| G8 | Güvenlik sembolü ya da laboratuvar malzemesi | Laboratuvar güvenliği |

**Kurallar**
1. **İşlevsellik:** görsel çıkarıldığında soru çözülemez. Metni tekrarlayan dekoratif görsel yasaktır.
2. Görselin parçaları **numaralı ya da harflidir** (1, 2, 3 / K, L, M) ve kök bu etiketlere başvurur.
3. Tanecik modellerinde **lejant zorunludur** (● = X atomu, ○ = Y atomu).
4. Tek görselde yalnızca çözüm için gereken öğeler bulunur.
5. **Görsel tarifi zorunludur.** Görselli her soru, dizgici ya da çizim motorunun görseli yeniden üretebileceği bir tarif içerir: öğeler, etiketler, sayılar, konumlar. Yapay zekâ üretiminde bu tarif ayrı bir alandır (`gorsel_tarifi`).

**Kabul edilen kökler:** "Görseldeki / Şekildeki … ile ilgili …" · "Modelde gösterilen …" · "Düzenekte … gözlenir / beklenir?" · "1, 2 ve 3 numaralı … hangisinde doğru verilmiştir?"

**Seçenek biçimleri**
- Cümle seçenekli (en sık).
- Çok sütunlu (1, 2, 3 için değerler).
- **Görsel seçenekli:** her seçenek küçük bir model. Kimya örneği: "Tepkime sonrası kabın içeriği hangisidir?" Bu durumda seçenek görsellerinin her biri de tarif edilir.

**Çeldirici üretimi:** Görseli yanlış okuma (atom sayısını eksik sayma, molekül ile atomu karıştırma), lejantı ters okuma, düzenekte yanlış parçayı dikkate alma.

**Zorluk ayarı**
- K: Görselden doğrudan okuma (sayma, tanıma).
- O: Okunan bilgiyi bir ilkeyle birleştirme.
- Z: Görselden sonraki durumu tahmin etme ya da iki görseli karşılaştırma.

---

### T03 · Tablo ya da Grafikli

**Tanım:** Çözüm için bir tablo ya da grafikteki verinin okunması ve yorumlanması **zorunludur.**

**Tablo çeşitleri**

| Kod | Tablo | Örnek |
|---|---|---|
| TB-a | Ölçüm / deney verisi | Sıcaklık–süre, kütle değişimi, pH ölçümleri |
| TB-b | Özellik karşılaştırma | Erime noktası, iletkenlik, çözünürlük |
| TB-c | Boşluklu tablo | K, L, M boşlukları |
| TB-d | Hesap tablosu | Başlangıç / değişim / son |
| TB-e | Evet/Hayır (✓/✗) matrisi | D/Y ya da onay işaretlerinin düzeltilmesi |

**Grafik çeşitleri**

| Kod | Grafik | Örnek |
|---|---|---|
| GR-a | Çoklu eğri | Buhar basıncı–sıcaklık (X, Y, Z) |
| GR-b | Sütun grafik | Karşılaştırmalı değerler |
| GR-c | Doğrusal ilişki | Kütle–mol, V–T, P–T |
| GR-d | Boş eksen şablonu | Eğimin anlamına göre eksen seçimi |
| GR-e | Nokta / kategori | Kategorik x ekseni |
| GR-f | Nicelik–zaman, ısıtma/soğutma, çözünürlük, potansiyel enerji, Maxwell–Boltzmann | Derişim–zaman, hâl değişimi, Eₐ ve ΔH, katalizör etkisi |

Harfli kodlar çeşidi gösterir ve Tip Kataloğu Tip5 ile aynıdır; numaralı GR1–GR8 ve TB1–TB7 çizim kurallarıdır (Görsel Standardı).

**Tablo kuralları**
1. Yalnızca kullanılacak sütunlar bulunur. En fazla 5 satır × 4 sütun.
2. Birimler başlıkta parantez içinde yazılır: "Kütle (g)".
3. Soruda tek tablo varsa ad konmaz; birden çoksa "Tablo 1", "Tablo 2" yazılır. Yazılıda (Sınıf5) MEB biçimi sürer: "Tablo: …".
4. Değerler bilimsel olarak tutarlı ve gerçekçidir. Gerekiyorsa "Değerler yaklaşık verilmiştir." notu eklenir.

**Grafik kuralları**
1. 2B. Eksen adı ve birimi her zaman yazılır.
2. Okunacak değerler ızgara çizgilerine denk gelir. Ara değer okuması istenmez.
3. Birden çok eğri varsa kesik/düz çizgi ayrımı ve doğrudan etiket kullanılır; etiketler üst üste binmez.
4. **Veri makine okunur biçimde tutulur** (noktalar, eksen aralığı, etiketler). Böylece site grafiği çizim motoruyla (cizPE, cizMB, grafikCizgi) yeniden üretebilir. Alan adı: `veri`.

**Kabul edilen kökler:** "Tablodaki verilere göre …" · "Grafiğe göre …" · "Buna göre … kaçtır? / hangisi doğrudur?" · "… nasıl değişir?"

**Çeldirici üretimi:** Yanlış satır ya da sütun okuma, eksenleri karıştırma, eğim yerine değeri yorumlama, birim dönüşümünü atlama, tek veri noktasından genelleme (kapsam hatası).

**Zorluk ayarı**
- K: Tek bir değeri okuma.
- O: İki değeri karşılaştırma ya da değişimi yorumlama.
- Z: Veriden hesap, eğilimden tahmin (veriye dayalı tahmin, FBAB4) ya da iki grafiği birlikte yorumlama.

---

## C. Sınıf × Tür uyum tablosu

| | T01 Öncüllü | T02 Görselli | T03 Tablo/Grafikli |
|---|---|---|---|
| **Sınıf1** Öğrenme Çıktısı | ✓ | ✓ | ✓ |
| **Sınıf2** Tema | ✓ (öncüller çıktılara dağıtılabilir) | ✓ | ✓ |
| **Sınıf3** Bağlam–Tek Çıktı ✅ (3a/3b) | ✓ (set içinde) | ✓ (bağlam görseli) | ✓ (bağlam verisi) |
| **Sınıf4** Bağlam–Tema | ✓ | ✓ | ✓ |
| **Sınıf5** OYSS | Öncül değerlendirme (açık uçlu) | Uyaran | Uyaran + boş tablo cevap alanı |

## D. Üretim parametreleri (site ve yapay zekâ için)

Öğretmen ya da üretim aracı bir soru isterken şunları seçer:

| Parametre | Değerler | Not |
|---|---|---|
| `ders` | Kimya, Fizik, … | |
| `sinif_duzeyi` | 9, 10, 11, 12 | |
| `tema` | Programdaki tema | |
| `hedef_cikti` | ÖÇₙ | Sonraki çıktılar otomatik dışlanır |
| `soru_sinifi` | Sınıf1–Sınıf5 | |
| `soru_sayisi` | 2–6 | Yalnız Sınıf3/Sınıf4; öğretmen seçer, varsayılan 2 (tam sayfada 4–6) |
| `test_modu` | açık / kapalı + N | Sınıf1 ve Sınıf2; kapalıysa tek soru |
| `tema_bolumu` | ÖÇₐ…ÖÇₙ | Sınıf2; boşsa tüm tema |
| `test_turu` | konu / beceri_baglam / tema / sarmal / deneme / yazili | Testin bütün yapısı `Test_Yapisi_Standardi.md` kurallarına göre kurulur (06.12.2026) |
| `soru_turu` | T01–T03 ya da Sözel (setlerde birden çok) | |
| `zorluk` | K / O / Z (setlerde otomatik kademeli) | |
| `kapsanan_ciktilar` | ÖÇ₁…ÖÇₙ arasından | Yalnız Sınıf2/Sınıf4; boşsa araç seçer |

## E. Açık noktalar (örnek turunda netleşecek)

1. ~~Sınıf3/Sınıf4'te N için üst sınır~~ → **Karar (06.12.2026): öğretmen seçer, en az 2, en fazla 6.**
2. ~~Sınıf5 alt madde sayısı~~ → **Karar (06.12.2026): sınır yok (en az 1).**
3. ~~Sınıf2 kapsanan çıktı üst sınırı~~ → **Karar (06.12.2026): üst sınır yok.**
4. ~~T01'de doğru öncül sayısı dağılımı~~ → **Karar: havuz genelinde yaklaşık %30 / %50 / %20** (T01, seçenek kuralı 4).
