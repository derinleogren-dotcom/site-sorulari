# Müfredat Sınırları ve MEB Ölçme Mantığı

Her soru, test, etkinlik ve denemede **yazmadan önce** okunur. Kaynaklar: Kimya Dersi Öğretim Programı (Maarif), MEB 9–11 kimya kitaplarının tema sonu ölçme soruları (9 temanın tamamı), MEB Bağlam Temelli Soru Yazım Kılavuzu.

## 1. Müfredat sınırları (M)

- **M1** Önce çıktının **program açıklamasını** oku: `Kimya_Ogrenme_Ciktilari.md` içinde her çıktının altında Program, Hesap ve Sınır satırları vardır. Süreç bileşeninin ve açıklamanın istemediği işlemi sorma.
- **M2** Hesap yalnız programın istediği ÖÇ'de sorulur. Yasaksa `test_plan.py --hesap yok`; A8 uygulanmaz. "Kolay sayı" yasağı kaldırmaz: oranla bulunan sonuç da hesaptır. Öğretmen programın yasakladığı hesabı isterse uyar, aynı konunun hesapsız sorusunu öner.
- **M3** Hesap yasağında serbest olanlar: artar/azalır/değişmez, büyüktür/küçüktür, orantı türü, grafik şekli, veriden matematiksel model, tanecik modeli, KMT açıklaması, hipotez ve değişken.
- **M5 Olimpiyat istisnası (09.12.2026):** M1–M4 yalnız MEB sınıflarında geçerlidir. P-OLİ1 ve P-OLİ2 profillerinde hesap serbesttir, kapsam `brans/olimpiyat/` listesidir. "Soru kimya ölçsün" kuralı ve ÖM ilkeleri olimpiyatta da geçerlidir. Olimpiyat sorusu MEB testine konmaz.
- **M4** Açıklamada hesap yazmıyorsa hesap sorulmaz. Aşağıdaki tablo en çok karışan sınırların özetidir; tabloda olmayan ÖÇ serbest demek değildir.

| ÖÇ | Yapılır | Girilmez / sınır | Program s. |
|---|---|---|---|
| 9 · modern atom teorisi | Heisenberg belirsizliği ve orbital vurgusu | Programın anmadığı kuantum hesapları sorulmaz | 17 |
| 9 · elektronegatiflik | İlk 20 element, Pauling ölçeği | 20'den sonraki elementler için değer sorulmaz | 19 |
| KİM.10.1.4 | İzotop, ortalama atom kütlesi, akb **tanımı** | Yalnız tanım; hesap yok | 44 |
| KİM.10.1.5 | Mol–kütle–tanecik hesabı | Gaz hacmi (22,4 L) anılmaz | 44 |
| KİM.10.1.6 | Tepkime denkleştirme | – | 44 |
| KİM.10.1.7 | Stokiyometri (mol, kütle, tanecik) | Sınırlayıcı bileşen ve yüzde verim temel düzeyde; gaz hacmi anılmaz | 45 |
| **KİM.10.1.9** | Araştırma sorusu, hipotez, ikili grafik, matematiksel model, yasa adı, KMT | **"Gaz yasaları ile ilgili hesaplamalara girilmez."** | 45 |
| **KİM.10.1.10** | Örüntüden PV = nRT'ye ulaşma, ilişkileri açıklama | **"ideal gaz denklemi ile ilgili hesaplamalara girilmez"** (çalışma yaprağında kullanıcı isterse problem çözdürülebilir; testte sorulmaz) | 46 |
| KİM.10.1.11 | Efüzyon/difüzyon, deney tasarlama | Nitel karşılaştırma | 46 |
| KİM.10.2.7 | Molarite, seyreltme (M₁V₁ = M₂V₂) | ppm yalnız kavram | 53 |
| 11 · entalpi | Bağ enerjisi ve oluşum entalpisinden ΔH | – | 64 |
| 11 · hız | Ortalama hız, hız denklemi (deney verisinden) | – | 65–66 |
| 11 · denge | Kc, Q | – | 73 |
| KİM.11.2.6 | Saf suda H₃O⁺ ve OH⁻ derişimi | Saf su, 25 °C | 74 |
| KİM.11.2.9 | pH ve H₃O⁺ hesabı (kuvvetli, zayıf asit-baz) | Yalnız monofonksiyonel; zayıfta Ca/Ka > 10² ve Cb/Kb > 10² | 75 |
| KİM.11.2.10–11 | Nötralleşme, titrasyon, derişim bulma | Yalnız kuvvetli asit–kuvvetli baz. MEB kitabı burada H₂SO₄ de kullanır (s. 277) | 75–76 |
| KİM.11.2.13 | Kçç'den molar çözünürlük | – | 76–77 |
| KİM.11.2.14 | Çözünürlüğe etki: ortak iyon, sıcaklık | Başka etken sorulmaz | 77 |
| 12 · galvanik hücre | Standart hücre potansiyeli | – | 90 |
| KİM.12.1.7 | Akım, süre, madde miktarı ilişkisi (veriden) | **Faraday yasasıyla hesap yapılmaz** | 91–92 |
| KİM.12.1.8 | Elektrolizle kaplama | Yalnız gereken en küçük potansiyel bulunur | 92 |

## 2. MEB tema sonu sorularının mantığı (ÖM)

- **ÖM1 Ortak uyaran:** 2–7 soru tek uyarana bağlıdır (deney, veri tablosu, gözlem, oyun, haber, grafik). Çözüm verisi uyarandadır, kavram bilgisi öğrencidedir.
- **ÖM2 Süreç bileşeni sırası:** sorular ÖÇ'nin a → b → c → ç → d → e sırasını izler; yer yettikçe her bileşene bir soru düşer, komşu bileşenler bir soruda birleşebilir. Örnek (10.1.9): araştırma sorusu → hipotez/değişken → grafikten model → ilişki → KMT.
- **ÖM3 Sayı örüntü içindir:** öğrenci veriyi okur, karşılaştırır, genelleme kurar; işlem yapmaz (hesap istenen ÖÇ hariç).
- **ÖM4 Kök dili:** "… hangisine ulaşılabilir / ulaşılamaz", "… çıkarımlardan hangisi yapılabilir", "… hangisini sorması beklenir", "… hangi gözlem kanıttır", "en iyi açıklar", "… hangi iki durumu karşılaştırmalıdır".
- **ÖM5 Seçenek dili:** her seçenek veriyle sınanabilen tam bir çıkarım; çeldirici yanılgıdır.
- **ÖM6 Üç düzey:** aynı olay makro (gözlem), alt mikro (tanecik), sembolik (model) düzeyde sorulur.
- **ÖM7 Sonda aktarma:** set yeni bir koşulda öngörü, karar ya da öneriyle biter.
- **ÖM8 Biçim:** çoktan seçmelide çıkarım, sütunlu artar/azalır ve öncüllü; etkinlikte tablo tamamlama, çizme, D/Y, tanılayıcı ağaç.
- **ÖM9 Hata ve uyuşmazlık:** deneydeki yanlış basamak, modeldeki yanlış, ölçülen değerin kaynaktakinden farklı çıkma nedeni sorulur ("hangi basamakta hata yapılmıştır", "farklı olmasının nedeni olabilir"). *11 T2: 64, 74, 75*
- **ÖM10 Kanıtın sınırı:** kök kaynağı daraltır ("**yalnızca grafikten** yararlanarak", "en güçlü kanıt", "hangi veriye ihtiyaç duyar"). Bilimsel olarak doğru ama o veriden çıkmayan yargı en güçlü çeldiricidir. *11 T2: 40, 43, 63; 9 T2: 13, 53*
- **ÖM11 Etkiden sonuca değil, sonuçtan etkiye:** grafikteki ya da tablodaki değişim verilir, yapılan işlem veya karışan madde bulunur (etiketi karışan kaplar, dengeye yapılan etki, tepkimeyi hızlandıran etken). *11 T1: 33; 11 T2: 22, 54–57; 9 T2: 31–37*
- **ÖM12 Çok değişkenli tablo:** birkaç değişkenin birlikte değiştiği veri verilir; öğrenci tek değişkenin değiştiği satırları kendisi ayıklar. Verinin tepe yaptığı (önce artan, sonra azalan) durum da kullanılır. *11 T3: 16, 17; 9 T3: 1–3*
- **ÖM13 Çok ölçütlü karar:** sürdürülebilirlikte iki ölçütü birlikte sağlayan seçenek doğrudur ("avantajı korurken riski en aza indiren"). Çeldiriciler tek ölçüte bakar ya da uçtadır (tümüyle yasakla, riski yok say). *11 T3: 29–42*
- **ÖM14 Kuralı öğrenciye kurdur:** örneklerden kural çıkarma → kuralı yeni örneğe uygulama. *9 T2: 17–19, 23–28*
- **ÖM15 Hesabın yeri:** hesaba açık ÖÇ'de bile hesap setin bir iki sorusudur, kısa ve uyarandaki veriyledir; önünde ya da ardında mutlaka yorum sorusu vardır. *11 T1: 42–49, 54–58; 11 T2: 58–65*

**Sınıfa göre doku:** 9. sınıf: model, sınıflama ve gerekçe, neredeyse hesapsız. 10. sınıf: deney, değişken, çıkarım; hesap yalnız izinli ÖÇ'de. 11. sınıf: tanılayıcı ağaç → boşluk doldurma → açık uçlu → çoktan seçmeli setler; grafik ve tablo ağırlıklı, hesap ve yorum iç içe. Sürdürülebilirlik temaları her sınıfta hesapsız, karar ve öneri ağırlıklıdır.

## 3. Bağlam kuralları (MEB kılavuzu)

- **BK1** Bağlam okunmadan cevap bulunabiliyorsa bağlam işlevsizdir.
- **BK2** Bir sorunun kökü ya da seçeneği ötekinin cevabını vermez; sorular birbirinden bağımsız çözülür.
- **BK3** Seçenekler uzunluk ve yapı bakımından benzerdir; doğru seçenek en uzunu olmaz. Tek ve belirgin olumsuzluk.
- **BK4** Görsel metni tekrar etmez, çözüm için gerekli veri taşır; herkesin tanıdığı bir durum seçilir. Set ve keşif sahnesi veri taşımadan durumu tanıtabilir.
- **BK5–BK13** Kimyada bağlam önce **Bağlam Havuzu**'ndan (Bağlam Bankası) seçilir. Seçimi ve bağlam kartını **Bağlam Motoru** yapar: `baglam-motoru` skill'i (kurulu değilse `baglam/Baglam_Kurallari.md`).

### Bağlamlı soru için editör kaydı (BK1–BK4)

- Hedef süreç bileşenini ve çözümde kullanılan metin, tablo, grafik veya görsel verisini yaz.
- Bu veri çıkarıldığında hangi karşılaştırma, çıkarım veya kararın artık yapılamadığını kaydet. Soru hâlâ çözülüyorsa bağlamı ya da kökü düzelt.
- Ortak uyaranlı sette diğer kök ve seçenekleri ipucu açısından incele. Varsa cevabı ele veren maddeyi ve düzeltmeyi kaydet.
- Bağlamın sınıf düzeyine uygunluğunu ve tarafsızlığını değerlendir. Gerekli düzeltmeyi not et. [MEB kılavuzu, §2.4.4](https://www.meb.gov.tr/meb_iys_dosyalar/2026_04/01080317_TUYRKIYYE_YUYZYILI_MAARIYF_MODELIY_SORU_YAZIM_TEKNIYKLERIY17_MART.pdf#page=18).

## 4. Kaynak etiketi (KE) ve MEB kapsaması (KP)

Etiket öğretmen içindir: soru nereden türedi, neyi ölçüyor, MEB'de nereye karşılık geliyor. Öğrenci sayfasında basılmaz. *Kullanıcı kararı, 13.12.2026.*

| Kod | Kural |
|---|---|
| **KE1** | **Her soruda etiket.** Yazılan her soru (havuz, test, deneme, UYGULA, BAĞLAM KUR) `kaynak` alanını taşır. Öğrenci sayfasında basılmaz; cevap anahtarında, öğretmen sürümünde ve havuz uygulamasında görünür. |
| **KE2** | **Yalnız resmî kaynak.** Etikette yalnız MEB ders kitabı (MEB 9–12), MEBİ, OGM Materyal (OYSS dahil) ve öğretim programı anılır. Piyasa yayını (Orbital, Oktet, Bilgi Sarmal, Palme, Apotemi…) ve Ferrum kitabı **hiçbir zaman** anılmaz; soru oradan esinlenmiş olsa da. Esin kaynağı piyasaysa etikete o sorunun MEB, MEBİ ya da OGM karşılığı yazılır; yoksa KE4. |
| **KE3** | **Biçim:** `<kaynak> s. <basılı sayfa> · <bölüm ve numara>[/<soru no>] [ve …] — <ilişki>`. İlişki: **benzeri** (aynı soru kalıbı), **ölçer** (etkinliğin, kontrol noktasının ya da sayfanın kazandırdığını), **uyarlaması** (aynı olay ya da veri, yeni soru), **devamı** (aynı deney, yeni koşul), **dayanak** (resmî kitaplarda karşılık yok; programdaki yeri, KE4). Örnekler: `MEB 9 s. 133 · Kontrol Noktası 2.3/2 ve s. 219 · Ölçme ve Değerlendirme 15 — benzeri` · `MEB 9 s. 127 · Etkinlik 2.6 ve s. 219 · Ölçme ve Değerlendirme 14 — ölçer` · `MEB 9 s. 128–129 · Etkinlik 2.7 — ölçer` · `MEBİ 9 s. 193 · ortak elektron çiftleri — ölçer` · `OGM Materyal · <materyal adı> <soru no> — benzeri`. |
| **KE4** | **Doğrulanmış sayfa, uydurma yok.** Sayfa kitabın basılı numarasıdır (PDF sayfası değil); açıp görmeden yazılmaz. **Etiket hiçbir zaman boş kalmaz ve "karşılığı yok" yazılmaz.** MEB, MEBİ ve OGM'de karşılık yoksa sorunun öğretim programındaki dayanağı yazılır: kazanım kodu, alt madde ve sorunun neden bu konuya konduğunu gösteren alt madde içeriği. Biçim: `Program KİM.9.2.1 b · metallerin işlenebilirlik ve iletkenliğinin metalik bağ modeliyle açıklanması — dayanak`. *Kullanıcı kararı, 13.12.2026.* Kaynağa erişilemediyse (OGM girişi gibi) yazılmaz, kayda "erişilemedi" notu düşülür. |
| **KE5** | **Sette her soruya ayrı.** Bağlam setinde etiket soru başına yazılır; bağlamın banka kimliği (BK9) ayrı alandadır. JSON: soruda `"kaynak": "…"`. Çıktı tablosunda "Kaynak" sütunu. |
| **KP1** | **Önce kapsama tablosu.** Bir ÖÇ'nin soruları yazılmadan önce o ÖÇ'ye ait bütün resmî sorular listelenir: MEB kitabındaki etkinlik soruları, Kontrol Noktaları, tema sonu Ölçme ve Değerlendirme; MEBİ (Değerlendiriyorum, Öğrendiklerim, testler); OGM Materyal (testler, çalışma kâğıtları, OYSS). Her satır: kaynak, sayfa ve no, soru biçimi (kk, uy, Tip), süreç bileşeni, uyaran türü, öğrencinin yaptığı iş. |
| **KP2** | **Her resmî soru karşılanır.** Tablodaki her madde havuzda en az bir soruyla karşılanır ve o soru etiketinde maddeyi anar. Karşılanmayan maddeye soru yazılır. Hedef: havuzu çalışan öğrenci MEB, MEBİ ve OGM'nin o ÖÇ'deki her sorusunu çözebilir. |
| **KP3** | **Çeşitlilik kaynaktan.** Kaynakta görülen her soru biçimi havuzda en az bir kez bulunur: model değerlendirme, deney ve değişken, tablo tamamlama, D/Y, eşleştirme, sınıflama, aşama karşılaştırma, OYSS alt maddeleri. Açık uçlu madde çoktan seçmeliye çevrilir; OYSS biçimi `deneme.json → oyss` içinde açık uçlu kalır. |
| **KP4** | **Kopya yok.** Resmî sorunun cümlesi, verisi ve görsel kompozisyonu kopyalanmaz; aynı bilgi ve beceri yeni olay ya da yeni veriyle ölçülür (BK7, GS2). |
| **KP5** | **Kapsama raporu.** ÖÇ bitince `kaynak maddesi → havuz soruları` tablosu ve karşılanmayan madde sayısı (0 olmalı) teslim edilir; erişilemeyen kaynak ayrıca yazılır. |

## 5. Yazım öncesi kontrol

- [ ] ÖÇ sınırı okundu (M1–M4) · [ ] hesap yasağı varsa hiçbir soru sonuç bulduran işlem istemiyor
- [ ] sette ÖM9–ÖM13'ten en az biri var
- [ ] her soruya süreç bileşeni yazıldı, set sırası doğru (ÖM2) · [ ] BK1, BK2 denendi
- [ ] bağlam bankadan seçildi, kimliği anahtara yazıldı ya da "banka dışı" dendi (BK5–BK9) · [ ] bağlam sahneye çevrildi: hikâye, veri taşıyan çok katmanlı görsel, tablo ya da grafik, kaynak birleştiren kök (BK10–BK13)
- [ ] ÖÇ'nün kapsama tablosu var, her resmî madde karşılanıyor (KP1–KP5) · [ ] her soruda `kaynak` etiketi: yalnız MEB, MEBİ, OGM ya da program; piyasa ve Ferrum adı yok; sayfa doğrulandı (KE1–KE5)
