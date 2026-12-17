# Kimya Öğrenme Çıktıları (Maarif) — 9–12

Kaynak: Kimya Dersi Öğretim Programı (Maarif), 13 Mayıs 2026 değişikliği dahil. Her çıktıda kod, ifade, süreç bileşenleri (a, b, c…) ve programın açıklaması vardır. Konu payları: `brans_kimya.json` (kaynak klasörde `brans/kimya.json`).

| Satır | Anlamı |
|---|---|
| Program (s.) | Programın bu çıktıda yaptırdığı iş ve sayfası |
| Hesap | **istenir:** program açıkça ister · **sınırlı:** yalnız yazılan hesap · **yok:** açıklamada geçmez, sorulmaz · **yasak:** program "girilmez" der. Denetim ve plan betikleri bu satırı okur |
| Sınır | Bunun dışı sorulmaz |
| Yalnız zenginleştirmede | Temanın ders kitabına girmeyen ek konuları: bağlam olarak geçebilir, bilgisi sorulmaz |

Tek çıktı için dosyanın tamamını okuma; çıktıyı ve temasının zenginleştirme sınırını oku:
`grep -A12 '^\*\*KİM.10.1.7\*\*' <skill>/references/Kimya_Ogrenme_Ciktilari.md; grep -A2 '^## 10. Sınıf · 1. Tema' <skill>/references/Kimya_Ogrenme_Ciktilari.md`


## 9. Sınıf · 1. Tema: Etkileşim

> **Yalnız zenginleştirmede:** Schrödinger denklemi ve orbital biçimiyle ilişkisi (orbital türleri serbesttir) · gıdada boya, antioksidan, koruyucu analizi · kirli su temizleme tasarımı.

**KİM.9.1.1** Kimya biliminin günlük hayata katkısına ilişkin bilimsel çıkarım yapabilme
- a) Evde kullanılan kimyasal ürünlerin niteliklerini gözlemleyebileceği ortamlar oluşturarak kimyasal ürünlerin niteliklerindeki farklılıkları ortaya çıkarır.
- b) Kimyasal ürünlerin niteliklerindeki farklılıkları kimya bilimiyle ilişkilendirmek üzere topladığı veri ya da verileri kaydeder.
- c) Topladığı veri ya da verileri yorumlayarak kimya biliminin günlük hayata katkısına ilişkin değerlendirme yapar.
- Program (s. 16): Evdeki ürünlerin (temizlik, mutfak, öz bakım, hazır gıda) niteliği kimyayla, sağlık ve çevre etkisiyle ilişkilendirilir; kimyanın tanımı, alt disiplinleri, meslekler ve katkı yapan bilim insanları.
- Hesap: yok
- Sınır: Alt disiplinler örneklerle kısaca tanıtılır; bilim insanının yaşamı değil katkısı sorulur.

**KİM.9.1.2** Farklı ortamlarda kimyasal maddelerin kullanımından kaynaklanan problemleri çözebilme
- a) Farklı ortamlarda kimyasal maddelerin kullanımından kaynaklanan problemleri yapılandırır.
- b) Farklı ortamlarda kimyasal maddelerin kullanımına yönelik yapılandırdığı problemleri özetler.
- c) Farklı ortamlarda kimyasal maddelerin kullanımına yönelik yapılandırdığı problemlerin çözümünü gözleme/mevcut bilgiye/veriye dayalı tahmin eder.
- ç) Kimyasal maddelerin kullanımına yönelik yapılandırdığı problemler hakkında kimyasal maddelerin kullanımı ve güvenlik konusu temelinde akıl yürütür.
- d) Kimyasal maddelerin kullanımına yönelik yapılandırdığı problemlerin çözümüne ilişkin değerlendirmede bulunur.
- Program (s. 16–17): Kimyasalların hatalı kullanımından doğan kazalar örnek olayla incelenir: sorun, neden, madde, önlem. Laboratuvar kuralları ve güvenlik piktogramları.
- Hesap: yok

**KİM.9.1.3** Atom teorilerindeki varsayımları kullanarak bilimsel bilginin değişebilirliğine ilişkin bilimsel çıkarım yapabilme
- a) Atom teorilerinin gelişim sürecinde atomun yapısına ilişkin niteliklerin farkını ortaya koyar.
- b) Elektron, proton ve nötronun yükü, kütlesi ve keşif tarihlerine ilişkin hazır veri seti kullanır.
- c) Atom ve atom altı parçacıklar ile ilgili bilimsel verileri inceleyerek bilimsel bilginin değişebilirliğini değerlendirir.
- Program (s. 17): Dalton, Thomson, Rutherford, Bohr ve modern teorinin varsayımları karşılaştırılır; Bohr'un eksikleri, Heisenberg belirsizliği, orbital. Absorbsiyon ve emisyon Bohr'la işlenir. Proton, nötron, elektronun yükü, kütlesi ve keşif tarihi veri olarak verilir.
- Hesap: yok · tanecik sayısı bulma ön bilgidir

**KİM.9.1.4** Atom orbitallerinin bağıl enerjilerine ilişkin bilimsel veriye dayalı tahminde bulunabilme
- a) Verilere dayalı olarak atom orbitallerinin bağıl enerjilerine ilişkin önermeler oluşturur.
- b) Atom orbitallerinin bağıl enerjilerine ilişkin veriye dayalı olan ve olmayan önermeleri karşılaştırır.
- c) Orbitallere ait bağıl enerji diyagramlarından elde ettiği verileri inceleyerek geçersiz çıkarımları ayıklar.
- ç) Atom orbitallerinin bağıl enerjilerine ilişkin geçerli tahminleri temelinde yargıya varır.
- Program (s. 18): Orbital türleri tanıtılır; bağıl enerji diyagramından orbitaller sıralanır, veriden çıkmayan yargı elenir.
- Hesap: yok

**KİM.9.1.5** Elektronların atom orbitallerine yerleşimine ilişkin tümevarımsal akıl yürütebilme
- a) Elektronların atom orbitallerine yerleşimine ilişkin örüntü bulur.
- b) Bilimsel ilkelere ulaşmak için örüntülerden genellemeler yapar.
- Program (s. 18): Dizilim ve orbital şeması örneklerinden Aufbau, Pauli ve Hund kuralına ulaşılır, dizilim yazılır; valans elektron, küresel simetri ve kararlılık.
- Hesap: yok

**KİM.9.1.6** Elementlerin periyodik tablodaki yerlerine ilişkin tümevarımsal akıl yürütebilme
- a) Atomların elektron dizilimiyle periyodik tablodaki yeri arasında bulduğu örüntüyü yeni örnekler üzerinde dener.
- b) Atomların periyodik tablodaki yerini belirlemede kullanılan kurallara ilişkin genelleme yapar.
- Program (s. 18): Dizilimden periyot, grup ve blok (A ve B grupları); 1A–8A ve IUPAC grup numaraları; katman dağılımının ilk 36 elementteki geçerliliği.
- Hesap: yok
- Sınır: Özel adı ve genel özelliği verilenler: 1A, 2A, 3A, 7A, 8A ile d ve f blokları.

**KİM.9.1.7** İyon oluşumuna ilişkin tümevarımsal akıl yürütebilme
- a) Atomların elektron dizilimiyle iyonların elektron dizilimi arasında örüntü bulur.
- b) İyon oluşumuna ilişkin genelleme yapar.
- Program (s. 19): Atom ve iyon dizilimleri karşılaştırılır; elektronun hangi orbitalden verildiği ya da alındığı; izoelektronik tanecikler.
- Hesap: yok
- Sınır: İlk 20 element.

**KİM.9.1.8** Elementlerin periyodik özelliklerinin periyodik tablodaki değişimini çözümleyebilme
- a) Elementlerin periyodik özelliklerini etkileyen etmenleri belirler.
- b) Elementlerin periyodik özelliklerini etkileyen etmenler ile periyodik tablodaki değişimler arasındaki ilişkiyi belirler.
- Program (s. 19): Atom yarıçapı, 1. iyonlaşma enerjisi ve elektronegatifliğin değişimi ve nedeni; izoelektronik taneciklerin yarıçapı, küresel simetriden doğan sapma, ardışık iyonlaşma enerjisinden valans elektron sayısı.
- Hesap: yok
- Sınır: A grubu elementleri; periyotta 2 ya da 3. periyot; elektronegatiflikte ilk 20 element.


## 9. Sınıf · 2. Tema: Çeşitlilik

> **Yalnız zenginleştirmede:** süperhidrofilik ve süperhidrofobik malzeme, temas açısı · Newton tipi olan ve olmayan akışkan, viskozite hesabı · hidrojel.

**KİM.9.2.1** Metalik bağın oluşumuna yönelik tümevarımsal akıl yürütebilme
- a) Pozitif yüklü metal iyonları ile negatif yüklü elektron denizi arasında örüntü oluşturur.
- b) Metalik bağın oluşumuna ilişkin genelleme yapar.
- Program (s. 26): İki hidrojen atomu arasındaki itme ve çekme, net kuvvetin sıfır olduğu durumda bağ. Metalik bağ: pozitif iyonlar ile serbest valans elektronları arasındaki çekim; kuvveti valans elektron sayısı ve iyon yüküyle ilişkilidir.
- Hesap: yok

**KİM.9.2.2** İyonik bağın oluşumunu bilimsel gözleme dayalı tahmin edebilme
- a) Metal ve ametallerden oluşan katyonlar ve anyonlar arasındaki elektrostatik etkileşim sürecine ilişkin gözlem temelinde önermeler oluşturur.
- b) Katyonlar ve anyonlar arasındaki etkileşim sürecine ilişkin gözleme dayalı olan ve olmayan önermeleri karşılaştırır.
- c) Katyonlar ve anyonlar arasındaki etkileşim sürecine ilişkin tahminlerini temellendirmek için gözlem verilerinden sonuç çıkarır.
- ç) Katyonlar ve anyonlar arasındaki etkileşim süreci ile ilgili gözlemlenmemiş durumlara ilişkin tahminde bulunur.
- d) Katyonlar ve anyonlar arasındaki etkileşimle ilgili tahminlerinin geçerliliğini sorgular.
- Program (s. 26–27): Metal–ametal tepkimelerinden katyon, anyon ve elektrostatik çekim; iyonik bağın tanecik açıklaması, iyonlardan formül yazma.
- Hesap: yok
- Sınır: Çok atomlu iyonlar: NH₄⁺, CO₃²⁻, NO₃⁻, PO₄³⁻, HCO₃⁻, CH₃COO⁻, SO₄²⁻, OH⁻.

**KİM.9.2.3** Kovalent bağ oluşumunu bilimsel gözleme dayalı tahmin edebilme
- a) Bağ yapan ametal atomlarının çekirdekleri ve ortak kullanılan elektronlar arasındaki elektrostatik etkileşim sürecine ilişkin gözlem temelinde önermeler oluşturur.
- b) Gözleme dayalı olan ve olmayan önermeleri karşılaştırır.
- c) Ametal atomları arasındaki etkileşim sürecine ilişkin tahminlerini temellendirmek için gözlem verilerinden sonuç çıkarır.
- ç) Ametal atomları arasındaki etkileşimler ile ilgili gözlemlenmemiş durumlara ilişkin tahminde bulunur.
- d) Tahminlerinin geçerliliğini sorgular.
- Program (s. 27): İki ametal atomunun elektronlarını ortak kullanması; çekirdek–ortak elektron çekimiyle kovalent bağ, model çizimi.
- Hesap: yok

**KİM.9.2.4** Moleküllerin Lewis nokta yapısına ilişkin çıkarımda bulunabilme
- a) Moleküllerin Lewis nokta yapısına ilişkin varsayımda bulunur.
- b) Lewis nokta yapısını kullanarak moleküllerin yapısına ilişkin örüntüler oluşturur.
- c) Oluşturduğu örüntüleri kullanarak farklı moleküllerin yapılarını karşılaştırır.
- ç) Lewis nokta yapısının oluşturulmasına ilişkin önermeler sunar.
- d) Önermelerini farklı moleküllerin Lewis nokta yapılarını kullanarak değerlendirir.
- Program (s. 27–28): Oktet ve dublet kuralıyla moleküllerin Lewis yapısı; merkez atomdaki ortaklanmamış çiftin molekül yapısına etkisi uzay-dolgu modeliyle.
- Hesap: yok

**KİM.9.2.5** Molekülleri polar ya da apolar olarak sınıflandırabilme
- a) Moleküllerin polarlığını belirlemek için ölçütler (elektronegatiflik farkı ve merkez atomdaki ortaklanmamış elektron çifti) oluşturur.
- b) Elektronegatiflik farkının ve elektron çifti itmesinin etkisiyle oluşan molekül yapılarını ayrıştırır.
- c) Molekülleri dipol momentine göre gruplandırır.
- ç) Molekülleri polar ya da apolar olarak adlandırır.
- Program (s. 28): Lewis yapısı, uzay-dolgu modeli ve elektronegatiflik verisinden polar–apolar ayrımı: elektronegatiflik farkı, ortaklanmamış çift, dipol moment.
- Hesap: yok

**KİM.9.2.6** Bileşikleri adlandırma kurallarına ilişkin tümdengelimsel akıl yürütebilme
- a) İyonik ve kovalent bağlı bileşikleri oluşturan atom veya iyonları belirler.
- b) İyonik ve kovalent bağlı bileşikleri oluşturan atomların veya iyonların adları ile bileşiklerin adları arasında ilişki kurar.
- c) İyonik ve kovalent bağlı bileşiklerin adlandırma kurallarına ilişkin genelleme yapar.
- Program (s. 28): İyonik bileşiklerde (sabit ve değişken değerlikli metal) ve kovalent bileşiklerde (sayı ön ekleri) adlandırma kuralı; ad–formül eşleme.
- Hesap: yok
- Sınır: Değişken değerlikli metaller: Cr, Mn, Cu, Pb, Sn, Fe, Co.

**KİM.9.2.7** Moleküller arası etkileşimleri sınıflandırabilme
- a) Moleküller arası etkileşimlerin sınıflandırılmasına ilişkin ölçütler (atom, iyon, polar molekül ve apolar molekül) belirler.
- b) Belirlediği ölçütler doğrultusunda aynı ya da farklı kimyasal türler arasında oluşan moleküller arası etkileşimleri ayrıştırır.
- c) Moleküller arası etkileşimleri gruplandırır.
- ç) Oluşturduğu grupları adlandırıp bilimsel karşılığıyla kıyaslar.
- Program (s. 28–29): Dipol-dipol, dipol-indüklenmiş dipol, iyon-dipol, iyon-indüklenmiş dipol ve London etkileşimleri; F–H, O–H, N–H bağlı moleküllerde hidrojen bağı; madde çiftindeki etkileşimi bulma.
- Hesap: yok

**KİM.9.2.8** Etkileşimlerin katıların özellikleri üzerindeki etkilerine ilişkin bilimsel çıkarım yapabilme
- a) Aynı ya da farklı etkileşimlere sahip katılara ilişkin niteliklerin farkını ortaya koyar.
- b) Etkileşimlerle katılar arasındaki ilişkiyi belirlemek üzere gözlem verilerini veya hazır veri setini kullanır.
- c) Çıkarımlarını bilim insanlarının çıkarımları ile karşılaştırır.
- Program (s. 29): Kristal ve amorf katı; kristaldeki etkileşim türünün sertlik, erime noktası ve iletkenliğe etkisi gözlem ya da hazır veriden.
- Hesap: yok

**KİM.9.2.9** Sıvıların buhar basıncını etkileyen faktörlere ilişkin hipotez oluşturabilme
- a) Buhar basıncını etkileyebilecek faktörleri belirlemek amacıyla sorular oluşturur.
- b) Belirlediği faktörlerin buhar basıncına etkilerini neden-sonuç ilişkileri kurarak belirtir.
- c) Belirlediği faktörlerin buhar basıncına etkilerini araştırabilmek için bağımlı-bağımsız değişkenleri ve kontrol değişkenlerini belirler.
- ç) Değişkenler arasındaki ilişkiyi belirlemek üzere denemeler yapar.
- d) Sıvıların buhar basıncını etkileyen faktörleri belirlemek için sunduğu önermeleri bilimsel kuramlar ile destekler.
- Program (s. 29–30): Buhar basıncı ve denge buhar basıncı; saf sıvılarda etkileyen etkenler veriden bulunur, değişkenler belirlenip denenir, moleküller arası etkileşimle açıklanır.
- Hesap: yok

**KİM.9.2.10** Sıvıların kaynama sıcaklığını etkileyen faktörleri belirlemeye yönelik kanıt kullanabilme
- a) Sıvıların kaynama sıcaklığını etkileyen faktörleri belirlemeye yönelik ölçütler (moleküller arası etkileşimin türü ve açık hava basıncı) belirler.
- b) Gözlem veya hazır veri setinden seçtiği verileri değişkenler arası ilişkileri belirleyecek şekilde düzenler.
- c) Kaynama sıcaklığını etkileyen faktörlere yönelik iddialarını kanıtlara dayalı açıklar.
- Program (s. 30): Sıcaklık–buhar basıncı grafiğinden kaynama koşulu (buhar basıncı = dış basınç); dış basıncın ve sıvı türünün etkisi; hidrojen bağlı sıvıların karşılaştırılması.
- Hesap: yok
- Sınır: Saf sıvılar; etken yalnız dış basınç ve moleküller arası etkileşim.

**KİM.9.2.11** Sıvıların viskozitesini etkileyen faktörlere ilişkin bilimsel gözlem yapabilme
- a) Sıvıların viskozitesine ilişkin niteliklerin farkını ortaya koyar.
- b) Belirlediği nitelikler ile sıvıların viskozitesi arasındaki ilişkiyi tespit etmek üzere veriler toplayarak bu verileri kaydeder.
- c) Sıvılar hakkında elde ettiği benzer verilerden hareketle keşfettiği örüntüleri açıklar.
- Program (s. 30–31): Viskozite ve akışkanlık; sıvı türünün ve sıcaklığın etkisi deneyle, moleküller arası etkileşimle.
- Hesap: yok

**KİM.9.2.12** Adezyon ve kohezyon kuvvetlerinin sıvıların özellikleri üzerindeki etkilerine ilişkin bilimsel çıkarım yapabilme
- a) Aynı ya da farklı etkileşimlere sahip sıvıların özellikleri ile ilgili farkları ortaya koyar.
- b) Etkileşimler ile sıvıların özellikleri arasındaki ilişkiyi belirlemek üzere gözlem verilerini ve hazır veri setini kullanır.
- c) Çıkarımlarını bilim insanlarının çıkarımları ile karşılaştırır.
- Program (s. 31): Adezyon ve kohezyonun yüzey gerilimi, kılcallık, içbükey–dışbükey görünüm ve ıslatmayla ilişkisi; veri ve tanecik çiziminden.
- Hesap: yok

**KİM.9.2.13** Sıvıların yüzey gerilimini etkileyen faktörlere ilişkin bilimsel sorgulama yapabilme
- a) Sıvıların yüzey gerilimini etkileyen faktörlere ilişkin araştırılabilir sorular oluşturur.
- b) Araştırma sorularını cevaplamak üzere moleküller arası etkileşimlere ilişkin teorileri kullanarak önermeler sunar.
- c) Sıvıların yüzey gerilimini etkileyen faktörleri belirlemeye yönelik planladığı araştırmayı uygular.
- ç) Araştırmadan elde ettiği verileri yorumlar.
- d) Sıvıların yüzey gerilimini etkileyen faktörlere ilişkin ulaştığı sonuçları bilimsel bilgilerle karşılaştırır.
- e) Günlük hayatta yüzey geriliminden kaynaklanan problemlerin çözüm sürecini bilimsel bilgilerle ilişkilendirir.
- Program (s. 31): Sıcaklığın ve çözünen madde cinsinin yüzey gerilimine etkisi: araştırma sorusu, dolaylı ölçüm deneyi, gerekçe, günlük sorunlar.
- Hesap: yok


## 9. Sınıf · 3. Tema: Sürdürülebilirlik

> **Yalnız zenginleştirmede:** bitki özü ya da mikroorganizmayla sentez, pH–derişim–süre etkisini araştırma (evsel atıkla sentez ve hazır tablo yorumu serbesttir) · altın nanoparçacık · sanayi atığından geri kazanım · bitki büyümesine etkisi.

**KİM.9.3.1** Evsel atıklardan metal nanoparçacık elde etmek üzere deney yapabilme
- a) Evsel atıkları kullanarak gümüş ve bakır nanoparçacık elde etmek üzere deneyler planlar.
- b) Farklı evsel atıklardan gümüş ve bakır nanoparçacık eldesine ilişkin deney verilerini analiz eder.
- Program (s. 35–36): Nano boyut, nanoparçacık ve kullanım alanları; çevre dostu biyolojik yöntemin klasik senteze üstünlüğü; en az üç evsel atıkla nanoparçacık deneyi; atık önleme ilkesi, sorumlu üretim ve tüketim.
- Hesap: yok
- Sınır: Nanoparçacık gümüş ve bakır, kaynak evsel atık.

**KİM.9.3.2** Metal, alaşım ve metal nanoparçacıkların ekosistemdeki etkilerine ilişkin problem çözebilme
- a) Metaller, alaşımlar ve metal nanoparçacıkların ekosistemdeki etkilerine ilişkin problemleri (sucul sistemde ve toprakta ağır metal birikimi, metal nanoparçacıkların sucul sistemden uzaklaştırılamaması sorunu vb.) belirler.
- b) Belirlediği problemlerin ekosistem üzerindeki etkilerini özetler.
- c) Problemlerin çözümüne yönelik veriye dayalı önermelerde bulunur.
- ç) Problemin çözümüne yönelik önermelere ilişkin akıl yürütür.
- d) Problemin çözümüne ilişkin değerlendirmelerde bulunur.
- Program (s. 37): Metal, alaşım ve metal nanoparçacıkların suda ve toprakta birikmesi, canlılara etkisi; kimyasal ayak izini azaltan çözümlerin karşılaştırılması.
- Hesap: yok


## 10. Sınıf · 1. Tema: Etkileşim

> **Yalnız zenginleştirmede:** nanomalzemeli gaz sensörü · gaz ayıran nano filtre (zeolit, MOF) · oksijen tedavisi sistemleri · sensör ve yapay zekâyla tepkime izleme.

**KİM.10.1.1** Kimyasal değişimlere ilişkin kanıtları belirlemeye yönelik bilimsel gözlem yapabilme
- a) Kimyasal değişimlerin gözlemlenebilir göstergelerini (enerji değişimi, gaz çıkışı, renk değişimi veya yeni bir katının oluşumu) tanımlar.
- b) Kimyasal değişimlerin gözlemlenebilir göstergelerine ilişkin veri toplar ve kaydeder.
- c) Kimyasal değişimlerin gözlemlenebilir göstergelerine ilişkin topladığı verileri tepkenlerin alt mikro seviyedeki değişimi temelinde açıklar.
- Program (s. 42): Kimyasal değişimin kanıtları: enerji değişimi, gaz çıkışı, renk değişimi, yeni katı. Gözlem kaydı ve taneciklerin yeniden düzenlenmesi.
- Hesap: yok

**KİM.10.1.2** Kimyasal tepkimelerin oluşumunu açıklamak için bilimsel model oluşturabilme
- a) Taneciklerin yeniden düzenlenmesi temelinde kimyasal tepkimelerin oluşumu için önerdiği modeli farklı kimyasal tepkimelerin oluşum süreçlerini inceleyerek sınar.
- b) Sınama sürecinde elde ettiği kanıtlara uygun olarak modelini geliştirir.
- Program (s. 43): Tepkimenin oluşumu tanecik çizimiyle aşama aşama modellenir; model başka tepkimelerle sınanıp geliştirilir.
- Hesap: yok

**KİM.10.1.3** Kimyasal tepkime türlerinin oluşum sürecine ilişkin bilimsel gözlem yapabilme
- a) Tepkime türlerinin (çökelme, indirgenme-yükseltgenme ve asit-baz) oluşum sürecine ilişkin gözlemlenebilir göstergeleri (renk değişimi, çökelek oluşumu, enerji değişimi ve gaz çıkışı) tanımlar.
- b) Tepkime türlerinin oluşum sürecine ilişkin gözlemlenebilir göstergelere yönelik veri toplar ve kaydeder.
- c) Tepkimelerin oluşum sürecine ilişkin verileri sembolik ve alt mikro seviyedeki gösterimlerle açıklar.
- Program (s. 43): Çökelme, indirgenme-yükseltgenme ve asit-baz tepkimeleri: gözlem, tanecik açıklaması, denklem. Çift ve tekli yer değiştirmeye değinilir.
- Hesap: yok
- Sınır: Yalnız bu üç tür. Redoksta metal–seyreltik HCl, metal–tuz çözeltisi, Mg ve Fe'nin yanması; asit-bazda kuvvetli asit–kuvvetli baz.

**KİM.10.1.4** Mol kavramına ilişkin operasyonel tanımlama yapabilme
- a) Maddelerin miktarını ifade etmek için ölçülebilir (kütle, tanecik sayısı vb.) özellikleri belirler.
- b) Maddelerin aynı sayıda tanecik içeren örneklerinin kütlesini ölçer.
- c) Maddelerin tanecik sayısını ifade etmek için yaptığı işlemlere uygun tanım yapar.
- Program (s. 44): Eşit sayıda tanenin kütle oranından mol kavramına ulaşılır; izotop atom, ortalama atom kütlesi ve atomik kütle birimi tanımlanır.
- Hesap: yasak · izotop, ortalama atom kütlesi ve akb'nin yalnız tanımı verilir (etkinlikteki kütle oranı serbest; mol hesabı KİM.10.1.5'te)

**KİM.10.1.5** Saf maddelerin ölçülebilir özellikleri arasındaki ilişkileri belirlemeye yönelik tümdengelimsel akıl yürütebilme
- a) Atom sayısı, molekül sayısı, kütle ile mol sayısı arasındaki ilişkiyi kuramsal temele dayalı kurduğu hipotezleri ile test eder.
- b) Değişkenler arasındaki orantısal ilişkilere yönelik hipotezlerini yeni durumları açıklamak için kullanır.
- Program (s. 44): Mol sayısı ile atom sayısı, molekül sayısı ve kütle arasındaki ilişki için hipotez kurulur, hesapla sınanır, yeni maddelere uygulanır.
- Hesap: istenir · mol–tanecik sayısı–kütle dönüşümü; gaz hacmi (22,4 L) anılmaz

**KİM.10.1.6** Kimyasal tepkime denklemlerinde tanecik sayılarının tutarsızlıklarına ilişkin çelişkiyi giderebilme
- a) Kimyasal tepkime denklemlerinde tepken ve ürünlerin tanecik sayılarındaki tutarsızlıkların nerede olduğunu belirler.
- b) Kimyasal tepkime denklemlerinde tepken ve ürünlerin tanecik sayılarının denkleştirilmesi için olası yolları araştırır.
- c) Kimyasal tepkime denklemlerinde tepken ve ürünlerin tanecik sayılarının denkleştirilmesi için uygun yolu seçerek uygular.
- ç) Kimyasal tepkime denklemlerinde tanecik sayılarının denkliğini değerlendirir.
- Program (s. 44): Kütlenin korunumuna göre denklem denkleştirilir; hangi sıranın daha kısa olduğu tartışılır, sonuç kontrol edilir.
- Hesap: istenir · katsayı bulma (deneme yanılma yolu)

**KİM.10.1.7** Kimyasal tepkimelerde stokiyometrik ilişkilere yönelik tümdengelimsel akıl yürütebilme
- a) Denkleştirilmiş kimyasal tepkimelerde tepken ve ürünlerin katsayıları ile mol sayıları arasındaki ilişkileri belirler.
- b) Denkleştirilmiş kimyasal tepkimelerde tepken ve ürünler arasındaki stokiyometrik ilişkileri kurar.
- c) Denkleştirilmiş kimyasal tepkimelerde tepken ve ürünler arasındaki stokiyometrik ilişkilere yönelik çıkarım yapar.
- Program (s. 45): Denkleşmiş denklemde mol sayısı, kütle ve tanecik sayısı ilişkileri kurulup başka tepkimelere uygulanır; sınırlayıcı bileşen, yüzde verim.
- Hesap: sınırlı · sınırlayıcı bileşen ve yüzde verim temel düzeyde; gaz hacmi anılmaz

**KİM.10.1.8** Gazların özelliklerine ilişkin bilimsel gözlem yapabilme
- a) Gazların özelliklerinin (hacim, basınç, genleşme, sıkıştırılabilirlik, karışabilirlik ve yoğunluk) farkını ortaya koyar.
- b) Gazların özelliklerine ilişkin veri toplar ve kaydeder.
- c) Topladığı veriler üzerinden gazların özelliklerine (basınç, hacim, sıcaklık ve madde miktarı) ilişkin keşfettiği örüntüleri tanecikli model ile açıklar.
- Program (s. 45): Gazların kütle, hacim, basınç, genleşme, sıkıştırılabilirlik, karışabilirlik ve yoğunluk özellikleri katı ve sıvıyla karşılaştırılır; tanecik modeli, kinetik moleküler teori.
- Hesap: yok

**KİM.10.1.9** Gazların özellikleri arasındaki ilişkileri bilimsel sorgulayabilme
- a) Gazların hacim, basınç, sıcaklık ve madde miktarı değişkenleri arasındaki ilişkilere yönelik araştırılabilir sorular oluşturur.
- b) Değişkenler arasındaki ilişkiyi belirlemek üzere hipotez kurar.
- c) Basınç, hacim, sıcaklık ve madde miktarı arasındaki ikili ilişkileri gösteren gaz yasalarına yönelik araştırma planlar ve planladığı araştırmayı gerçekleştirir.
- ç) Çizdiği grafikler üzerinden matematiksel modeller önerir.
- d) Elde ettiği grafiksel ve matematiksel modelleri kullanarak gazlara ilişkin değişkenler (P, V, T ve n) arasındaki ilişkileri açıklar.
- e) Gaz yasalarını kinetik moleküler teori ile değerlendirir.
- Program (s. 45–46): Basınç, hacim, sıcaklık ve madde miktarının ikili ilişkileri: araştırma sorusu, hipotez, grafik, matematiksel model, yasa adı (Boyle, Charles, Gay-Lussac, Avogadro), kinetik moleküler teori.
- Hesap: yasak · sayısal sonuç istenmez; grafik, orantı ve model sorulur

**KİM.10.1.10** İdeal gaz denklemini tümevarımsal akıl yürütme yoluyla oluşturabilme
- a) Boyle, Charles ve Avogadro yasaları arasında örüntü oluşturur.
- b) Gazların basınç, hacim, sıcaklık ve mol sayısı değişkenleri arasındaki ilişkiyi genel matematiksel bir eşitlikle ifade eder.
- Program (s. 46): Boyle, Charles ve Avogadro ilişkileri birleştirilip ideal gaz denklemine ulaşılır; R sabiti, değişkenler arası ilişki.
- Hesap: yasak · testte ve denemede sorulmaz; çalışma yaprağına problem yalnız öğretmen isterse konur

**KİM.10.1.11** Gazların farklı ortamlarda yayılmasına ilişkin deney yapabilme
- a) Efüzyon ve difüzyon ile ilgili deney tasarlar.
- b) Deney sonuçlarını günlük hayattaki durumları açıklamak için kullanır.
- Program (s. 46): Efüzyon ve difüzyon olayları kinetik moleküler teoriyle açıklanır, deneyle gösterilir; difüzyon hızının sıcaklık ve mol kütlesiyle ilişkisi (Graham yasası).
- Hesap: yok · nitel karşılaştırma


## 10. Sınıf · 2. Tema: Çeşitlilik

> **Yalnız zenginleştirmede:** doymuş çözeltide başka bir katının çözünürlüğü · enerji içeceğinde derişim belirleme · petrol sızıntısı temizleme.

**KİM.10.2.1** Çözünme sürecine ilişkin bilimsel model oluşturabilme
- a) Çözünme sürecini temsil etmek için basit tanecik modelleri geliştirir.
- b) Çözünme sürecine ilişkin modelleri bilimsel modellerle karşılaştırır.
- Program (s. 51): Katının sıvıda çözünmesi tanecik modeliyle çizilir; çözücü-çözücü, çözünen-çözünen ve çözücü-çözünen etkileşimleri.
- Hesap: yok
- Sınır: Bir katının bir sıvıda çözünmesi.

**KİM.10.2.2** Farklı maddelerin birbiri içinde çözünebilirliğini kanıt kullanarak açıklayabilme
- a) Farklı maddelerin birbiri içinde çözünmesi ya da çözünmemesi durumuna ilişkin ölçütler (çözücü ve çözünenin polar/apolar veya iyonik/moleküler olması) belirler.
- b) Çözünme sürecine yönelik verileri kullanarak çözünme ya da çözünmeme durumlarını açıklayacak şekilde veri seti oluşturur.
- c) Farklı maddelerin birbiri içinde çözünme ya da çözünmeme durumunu kanıtlara dayalı olarak açıklar.
- Program (s. 51): Maddelerin birbirinde çözünüp çözünmemesi polarlık, iyonik ya da moleküler yapı ve etkileşim türüyle gerekçelendirilir.
- Hesap: yok

**KİM.10.2.3** Çözünme olayını sınıflandırabilme
- a) Çeşitli maddelerin suda çözünme olayını ayırt etmek için ölçütler (çözücü ve çözünenin etkileşimleri ve sembolik gösterimleri) belirler.
- b) Çözünme olayını belirlediği ölçütlere (iyonik veya moleküler, fiziksel veya kimyasal) göre ayrıştırır.
- c) Belirlediği ölçütleri kullanarak çözünme olaylarını gruplandırır.
- ç) Oluşturduğu grup adlandırmalarını bilimsel karşılığı ile kıyaslar.
- Program (s. 51): Suda çözünme, tanecik yapısına göre iyonik ya da moleküler; yapının yeniden düzenlenmesine göre kimyasal ya da fiziksel diye gruplanır; tanecik ve sembolik gösterim.
- Hesap: yok

**KİM.10.2.4** Çözünürlük kavramına ilişkin operasyonel tanımlama yapabilme
- a) Katıların saf sudaki çözünürlüğüne ilişkin ölçütler (maddde cinsi ve sıcaklık) belirler.
- b) Çözünürlüğe ilişkin belirlediği ölçütleri test eder.
- c) Çözünürlüğün tanımını yaparak kendi tanımı ile bilimsel tanım arasındaki farkı açıklar.
- Program (s. 52): Çözünürlüğün tanımı: belirli sıcaklık ve basınçta 100 g suda çözünen en çok madde (g); deneyle bulunur, bilimsel tanımla karşılaştırılır.
- Hesap: yok · değerler hazır verilir ya da ölçülür
- Sınır: Katıların sudaki çözünürlüğü; ölçüt madde cinsi ve sıcaklık.

**KİM.10.2.5** Çözünürlüğe etki eden faktörleri belirlemeye yönelik kanıt kullanabilme
- a) Katı ve gazların saf sudaki çözünürlüğüne etki eden faktörlere ilişkin ölçütler (madde cinsi, sıcaklık ve basınç) belirler.
- b) Çözünürlük ile ilgili seçtiği verileri değişkenler arası ilişkileri belirleyecek şekilde düzenler.
- c) Çözünürlüğe etki eden faktörleri veriye dayalı açıklar.
- Program (s. 49, 52): Tuz ve gazların sıcaklık–çözünürlük, gazların basınç–çözünürlük grafikleri yorumlanır; sıvıların sıvılardaki çözünürlüğüne değinilebilir.
- Hesap: yok
- Sınır: Katı ve gazların sudaki çözünürlüğü; etken madde cinsi, sıcaklık, basınç.

**KİM.10.2.6** Çözeltileri sınıflandırabilme
- a) Çözeltileri ayırt etmek için ölçütler (içerdiği çözünenin miktarı üzerinden doymuş, doymamış, aşırı doymuş; içerdiği çözünenin iyonik karakteri üzerinden elektrolit olan, elektrolit olmayan) belirler.
- b) Çözeltileri belirlediği ölçütlere göre ayrıştırır.
- c) Çözeltileri farklı biçimlerde gruplandırır.
- ç) Oluşturduğu grup adlandırmalarını bilimsel karşılığı ile kıyaslar.
- Program (s. 52): Doymuş, doymamış, aşırı doymuş; elektrolit, elektrolit olmayan çözelti; dibinde katı kalan çözeltinin yorumu.
- Hesap: yok

**KİM.10.2.7** Çözeltilerin molar derişimine ilişkin tümevarımsal akıl yürütebilme
- a) Çözeltilerin molar derişimine ilişkin keşfettiği örüntüyü matematiksel olarak modelleyip bu modeli yeni çözeltilerin verileri üzerinde test eder.
- b) Çözeltilerin molar derişimini, kurduğu matematiksel model üzerinden geneller.
- Program (s. 53): Veriden molar derişim bağıntısı bulunur, yeni çözeltilere uygulanır; derişik–seyreltik karşılaştırma, seyreltme ve derişim artırma; ppm tanıtılır.
- Hesap: sınırlı · molarite ve M₁V₁ = M₂V₂; ppm yalnız kavram
- Sınır: Derişim birimi yalnız molarite ve ppm.

**KİM.10.2.8** Çözünen maddenin tanecik sayısının çözeltilerin kaynama ve donma noktasına etkisini belirlemeye yönelik hipotez oluşturabilme
- a) Katı-sıvı çözeltilerin kaynama ve donma noktasının saf suya göre değişimine yönelik araştırma sorusu belirler.
- b) Çözeltilerin kaynama ve donma noktasının değişimine yönelik neden-sonuç ilişkilerini belirtir.
- c) Neden-sonuç ilişkilerini araştırabilmek için bağımlı-bağımsız değişkenleri ve kontrol değişkenlerini belirler.
- ç) Değişkenler arasındaki ilişkiyi belirlemek üzere deneyler yaparak elde ettiği verilere dayalı önermeler sunar.
- d) Çözeltilerin kaynama noktasının yükselmesi ve donma noktasının düşmesine neden olan faktörlere yönelik sunduğu önermeleri bilimsel kuramlar ile destekler.
- Program (s. 50, 53–54): Kaynama noktası yükselmesi ve donma noktası düşmesi saf suya göre deneyle incelenir: soru, değişkenler; sonuç birim hacimdeki çözünen tanecik sayısıyla açıklanır.
- Hesap: yok
- Sınır: Katı–sıvı çözelti; yalnız bu iki koligatif özellik.


## 10. Sınıf · 3. Tema: Sürdürülebilirlik

> **Yalnız zenginleştirmede:** kükürt ve azot oksitleri giderme tasarımı · emisyon gazının yeniden kullanımı · CO₂'den gazlı içecek ya da asidik su · okyanus ve buzul kaynaklı metan.

**KİM.10.3.1** Kimya dersinde mikro ölçekli deney tercih etmenin sonuçlarını ekosistem açısından değerlendirebilme
- a) Makro ve mikro ölçekli deneylerin ekosisteme etkilerine ilişkin ölçütler (kimyasal madde miktarı, su miktarı ve kimyasal kirlilik miktarı) belirler.
- b) Kimyasal tepkimelerle ilgili makro ve mikro ölçekli deneyleri gerçekleştirirken belirlediği ölçütler temelinde ölçümler yapar.
- c) Ölçme sonuçlarından hareketle makro ve mikro ölçekli deneylerin etkilerine ilişkin belirlediği ölçütleri karşılaştırır.
- ç) Makro ve mikro ölçekli deneylerin ekosisteme etkileri hakkında yargıya varır.
- Program (s. 58): Çökelme, redoks ve asit-baz deneyleri makro ve mikro ölçekte yapılır; kullanılan kimyasal, su, kirlilik ölçülür; atom ekonomisi, su ayak izi ve ekosisteme etki karşılaştırılır.
- Hesap: yok

**KİM.10.3.2** Kimyasal tepkimeler sonucunda atmosferin doğasındaki değişimin ekosisteme etkilerine yönelik problem çözebilme
- a) Kimyasal tepkimeler sonucunda atmosferin doğasındaki değişimin ekosisteme etkilerine yönelik problemleri (hava kirliliği, ozon azalımı, asit yağmurları, sera etkisi, küresel ısınma vb.) belirler.
- b) Belirlediği problemlerin ekosistem (canlı, cansız, sucul sistem, toprak, hava, sağlık vb.) üzerindeki etkilerini özetler.
- c) Problemlerin çözümüne yönelik veriye dayalı tahminlerde bulunur.
- ç) Problemin çözümüne yönelik önermeler üzerinden akıl yürütür.
- d) Problemin çözümüne ilişkin değerlendirmelerde bulunur.
- Program (s. 58–59): Atmosferi etkileyen tepkimeler; hava kirliliği, ozon azalımı, asit yağmuru, sera etkisi, küresel ısınma, emisyon ayak izi; çözümlerin veriyle karşılaştırılması.
- Hesap: yok


## 11. Sınıf · 1. Tema: Etkileşim

> **Yalnız zenginleştirmede:** ilaç kapsülü ve tablet tasarımı · koruyucu madde ve raf ömrü · atom ekonomisi hesabı, enerji verimliliği (atom ekonomisi kavramı 10.3.1'dedir) · endüstride maliyet hesabı · paslanmayı yavaşlatan inhibitörler (yemeğin bozulması ve paslanma serbesttir).

**KİM.11.1.1** Fiziksel ve kimyasal olaylardaki enerji değişimine ilişkin deney yapabilme
- a) Fiziksel ve kimyasal olaylardaki enerji değişimini gözlemlemek amacıyla deney tasarlar ve tasarladığı deneyi gerçekleştirir.
- b) Fiziksel ve kimyasal olaylardaki enerji değişimine ilişkin elde ettiği sonuçları günlük hayattaki olayları açıklamak için kullanır.
- Program (s. 63): Fiziksel ve kimyasal olaylardaki enerji değişimi deneyle gözlenir; olaylar ekzotermik ve endotermik diye ayrılır, günlük olaylara uygulanır.
- Hesap: yok

**KİM.11.1.2** Maddelerin enerji kaynağı olma potansiyeline ilişkin hipotezler oluşturabilme
- a) Yanma tepkimeleri temelinde maddelerin enerji kaynağı olma potansiyeline ilişkin problemleri tanımlar.
- b) Yanma tepkimeleri temelinde maddelerin enerji kaynağı olma potansiyeline ilişkin neden-sonuç ilişkilerini belirler.
- c) Maddelerin enerji kaynağı olma potansiyellerinin tespitine yönelik oluşturduğu neden-sonuç ilişkileri temelinde bağımlı-bağımsız değişkenleri ve kontrol değişkenlerini belirler.
- ç) Değişkenler arasındaki ilişkiyi belirlemek üzere deneyler yapar.
- d) Deneyler sonucunda yakıtların veya canlılara enerji veren maddelerin enerji kaynağı olma potansiyeline ilişkin önermelerini bilimsel veriler temelinde geliştirir.
- Program (s. 63–64): Yakıt ve besinlerin yanma ısıları karşılaştırılır: hipotez, değişkenler, deney; sonuç etiket ve içerikle karşılaştırılır, yanma denklemi yazılır.
- Hesap: yok · ısı değerleri hazır verilir ya da ölçülür

**KİM.11.1.3** Bağ enerjileri temelinde tepkimelerin entalpi değişimine ilişkin tümevarımsal akıl yürütebilme
- a) Farklı tepkimelerde kırılan ve oluşan bağların enerjileri ile tepkimelerin entalpi değişimi arasında keşfettiği örüntüyü matematiksel olarak modeller.
- b) Matematiksel modelini kullanarak bir tepkimenin endotermik ya da ekzotermik olma durumuna ilişkin genellemeler yapar.
- Program (s. 64): Ortalama bağ enerjileri karşılaştırılır, kırılan ve oluşan bağlardan ΔH bağıntısı kurulur; ΔH'nin işareti potansiyel enerji–tepkime koordinatı grafiğiyle açıklanır.
- Hesap: istenir · bağ enerjilerinden tepkime entalpisi

**KİM.11.1.4** Kimyasal tepkimelerin standart tepkime entalpilerini standart oluşum entalpi verilerini kullanarak tahmin edebilme
- a) Standart oluşum entalpi verileri üzerinden kimyasal tepkimelerin standart tepkime entalpilerinin hesaplanmasına ilişkin önermeler oluşturur.
- b) Entalpi değişimine ilişkin veriye dayalı olan ve olmayan önermeleri karşılaştırır.
- c) Standart oluşum entalpi verileriyle farklı tepkimelerin standart tepkime entalpilerini hesaplar.
- ç) Standart tepkime entalpi hesaplamalarının sonuçlarını önermelerinin geçerliliğini sorgulamak için kullanır.
- Program (s. 64–65): Standart oluşum entalpileri tablosundan tepkime entalpisi bağıntısı öğrenciye kurdurulur, yeni tepkimelere uygulanır.
- Hesap: istenir · standart oluşum entalpilerinden tepkime entalpisi

**KİM.11.1.5** Kimyasal tepkimelerin gerçekleşme şartlarını açıklamak için kanıt kullanabilme
- a) Kimyasal tepkimelerin gerçekleşmesi için gerekli şartları belirlemeye yönelik ölçütler (gerekli enerji ve uygun doğrultuda çarpışma) oluşturur.
- b) Kimyasal tepkimelerin oluşum sürecine ilişkin alt mikro seviyedeki gösterimlerden seçtiği verilerden örüntüler oluşturur.
- c) Kimyasal tepkimelerin gerçekleşme şartlarına yönelik iddialarını veriye dayalı olarak açıklayarak bu açıklamalarını desteklemek için çarpışma teorisi ile sembolik modelleri kullanır.
- Program (s. 65): Tepkimenin gerçekleşme koşulları tanecik görselinden çıkarılır: yeterli enerji, uygun doğrultu, etkin çarpışma, eşik değeri, aktivasyon enerjisi; çarpışma teorisi.
- Hesap: yok

**KİM.11.1.6** Tepkime hızının zamanla değişimini bilimsel veriye dayalı tahmin edebilme
- a) Bir kimyasal tepkimede tepken ve ürünlerin derişimlerinin zamanla değişimi ile ilgili hazır verileri kullanarak tepkime hızının zamanla değişimine ilişkin önermeler oluşturur.
- b) Tepkime hızının zamanla değişimine ilişkin veriye dayalı olan ve olmayan önermeleri karşılaştırır.
- c) Bir tepkimenin farklı zaman aralıklarındaki ortalama hızlarına ilişkin hesaplamalar yapar.
- ç) Tepkime hızının zamanla değişimine ilişkin çıkarımlarının geçerliliğini çarpışma teorisi temelinde sorgular.
- Program (s. 65): Hazır veriden derişim–zaman grafiği çizilir; hızın sözel ve matematiksel tanımı, zamanla değişimi, çarpışma teorisiyle açıklaması.
- Hesap: istenir · ortalama hız; maddelerin harcanma ve oluşum hızları

**KİM.11.1.7** Tepkime hızına etki eden faktörleri bilimsel sorgulayabilme
- a) Tepken cinsinin, fiziksel hâlin, tepken derişiminin, sıcaklığın, katı tepkenin temas yüzeyinin ve katalizörün tepkime hızına etkisine ilişkin araştırılabilir sorular oluşturur.
- b) İlgili değişkenlerin tepkime hızına etkisini belirlemek üzere hipotezler oluşturur.
- c) Tepken cinsinin, fiziksel hâlinin ve derişiminin, sıcaklığın, katı tepkenin temas yüzeyinin ve katalizörün tepkime hızına etkisine ilişkin bir deney planlar ve deneyi gerçekleştirir.
- ç) Deney verilerini analiz ederek yorumlar.
- d) Deney sonuçlarını kullanarak her bir değişkenin tepkime hızına etkisini alt mikro seviyede açıklar.
- e) Tepkime hızına etki eden faktörleri çarpışma teorisi ile ilişkilendirir.
- Program (s. 66): Tepken cinsi, fiziksel hâl, derişim, sıcaklık, temas yüzeyi ve katalizörün hıza etkisi: araştırma sorusu, hipotez, deney, çarpışma teorisi.
- Hesap: yok
- Sınır: Etken yalnız bu altısı; inhibitör zenginleştirmededir.

**KİM.11.1.8** Kimyasal tepkimelerin hız denklemini bilimsel veriye dayalı tahmin edebilme
- a) Bir tepkimenin tepken derişimlerine ve başlangıç hızlarına ait hazır veri seti kullanarak tepken derişiminin tepkime hızına etkisine ilişkin önermeler oluşturur.
- b) Tepken derişiminin tepkime hızına etkisine ilişkin veriye dayalı olan ve olmayan önermeleri karşılaştırır.
- c) Veri setini kullanarak belirlediği tepkimenin hız denkleminden hareketle tepken derişiminin tepkime hızına etkisine ilişkin tahminlerde bulunur.
- ç) Kimyasal tepkimelerin hız denklemine ilişkin tahminlerinin geçerliliğini sorgular.
- Program (s. 62, 66): Başlangıç hızı verisinden hız denklemi bulunur; hız sabiti, tepkime derecesi, derişim değişiminin hıza etkisi.
- Hesap: istenir · veriden hız denklemi, hız sabiti, derece
- Sınır: İçerik çerçevesi tek basamaklı tepkimedir; hız denklemi deney verisinden bulunur.


## 11. Sınıf · 2. Tema: Çeşitlilik

> **Yalnız zenginleştirmede:** Haber-Bosch yönteminin ayrıntısı · buzul erimesi ve deniz tuzluluğu, mineral çöktürme · oksijensiz ölü bölgeler, gübre tuzları · kireçle toprak düzenleme · enerji üretiminde denge.

**KİM.11.2.1** Tepkimelerin tersinir olabileceğine ilişkin bilimsel gözlem yapabilme
- a) Tersinir tepkimelerin oluşumuna kanıt oluşturacak gözlemlenebilir nitelikler belirler.
- b) Tersinir tepkimelerde gözlemlenebilir niteliklere ilişkin veri toplar ve topladığı verileri kaydeder.
- c) Tepkimelerin tersinir olabileceğini verilere dayalı olarak açıklar.
- Program (s. 72–73): Tepkimenin ileri ve geri yürüyebildiği gözlenir (renk değişimi, yeni katı); tersinir tepkime makro, tanecik ve sembolik düzeyde örneklenir.
- Hesap: yok

**KİM.11.2.2** Tepkimelerdeki denge sürecine ilişkin bilimsel gözleme dayalı tahminde bulunabilme
- a) Denge sürecine ilişkin önermeler oluşturur.
- b) Denge sürecine ilişkin gözleme dayalı olan ve olmayan önermeleri karşılaştırır.
- c) Denge sürecine ilişkin önermelerini temellendirmek için gözlem verilerinden hareketle sonuç çıkarır.
- ç) İleri ve geri tepkime hızlarının eşitliğine ilişkin tahminlerde bulunur.
- d) Bilimsel verilerden hareketle tahminlerinin geçerliliğini sorgular.
- Program (s. 73): Denge, ileri ve geri hızın eşitliğiyle açıklanır; tanecik düzeyi ve hız–zaman grafiği. Fiziksel denge de içeriktedir.
- Hesap: yok

**KİM.11.2.3** Denge sabiti ifadesinin oluşturulmasına ilişkin tümevarımsal akıl yürütebilme
- a) Homojen ve heterojen denge tepkimelerinin denge sabiti ifadelerinde keşfettiği örüntüyü matematiksel olarak modeller.
- b) Denge sabiti ifadesinin matematiksel modelini geneller.
- Program (s. 73): Homojen ve heterojen denge verilerinden (derişimler, hız sabitleri, derişim–zaman grafiği) denge sabiti ifadesi çıkarılır.
- Hesap: istenir · denge derişimlerinden K ya da K'den bir derişim

**KİM.11.2.4** Tersinir tepkimelerin dengeye ulaşıp ulaşmadığını bilimsel veriye dayalı tahmin edebilme
- a) Tersinir tepkimelerin dengeye ulaşıp ulaşmadığına ilişkin önermeler oluşturur.
- b) Tersinir tepkimelere ilişkin veriye dayalı olan ve olmayan önermeleri karşılaştırır.
- c) Tepkime oranını hesaplayarak denge durumuna ilişkin tahminde bulunur.
- ç) Tahminlerinin geçerliliğini sorgular.
- Program (s. 73): Bir andaki derişimlerden tepkime oranı (Q) bulunur, K ile karşılaştırılıp tepkimenin yönü belirlenir.
- Hesap: istenir · Q hesabı

**KİM.11.2.5** Dengeye etki eden faktörleri bilimsel sorgulayabilme
- a) Derişim, hacim, basınç, sıcaklık ve katalizör değişkenlerinin dengeye etkisine ilişkin araştırılabilir sorular oluşturur.
- b) Değişkenlerin dengeye etkisini belirlemek üzere hipotezler kurar.
- c) Derişim, hacim, basınç, sıcaklık ve katalizör değişkenlerinin dengeye etkisine yönelik deney gerçekleştirir.
- ç) Deneyden elde ettiği verileri analiz ederek yorumlar.
- d) Deney sonuçlarını çarpışma kuramını kullanarak açıklar.
- e) Dengeye etki eden faktörleri Le Chatelier ilkesi ile ilişkilendirir.
- Program (s. 73–74): Derişim, hacim, basınç, sıcaklık ve katalizörün dengeye etkisi: araştırma sorusu, hipotez, deney; çarpışma teorisi ve Le Chatelier ilkesi.
- Hesap: yok
- Sınır: Etken yalnız bu beşi.

**KİM.11.2.6** Saf suyun otoiyonizasyonuna ilişkin bilimsel gözlem yapabilme
- a) Saf suyun otoiyonizasyonunu gözlemleyebileceği nitelikleri tanımlar.
- b) Saf suyun otoiyonizasyonuna ilişkin gözlem yoluyla veri toplar ve kaydeder.
- c) Saf suyun otoiyonizasyonunu suyun iyonlaşma sabitini kullanarak açıklar.
- Program (s. 74): Suyun otoiyonizasyonu tanecik ve sembolik düzeyde; 25 °C'de saf suyun pH ve iletkenlik verisi; pH–H₃O⁺ bağıntısı, pOH.
- Hesap: sınırlı · yalnız saf suda, 25 °C'de H₃O⁺ ve OH⁻ derişimi (Ksu)

**KİM.11.2.7** Asit ve baz teorilerini karşılaştırabilme
- a) Arrhenius ve Brønsted-Lowry asit ve baz teorilerinin varsayımlarına ilişkin özellikleri belirler.
- b) Belirlediği özelliklerin benzerliklerini listeler.
- c) Belirlediği özelliklerdeki farklılıkları listeler.
- Program (s. 74): Arrhenius ve Brønsted-Lowry tanımları karşılaştırılır; eşlenik asit–baz çifti, monofonksiyonel ve polifonksiyonel, ametal oksitlerin asidik özelliği.
- Hesap: yok

**KİM.11.2.8** Asitlerin ve bazların kuvvetlerine ilişkin bilimsel sorgulama yapabilme
- a) Asitlerin ve bazların kuvvetlerine ilişkin araştırma soruları oluşturur.
- b) Asitlerin ve bazların kuvvetlerine ilişkin sembolik ve alt mikro seviyede modeller geliştirir.
- c) Farklı asitlerin ve bazların kuvvetlerini karşılaştırmak üzere araştırma gerçekleştirir.
- ç) Araştırma verilerini asitlerin ve bazların saf suda iyonlaşma yüzdelerini kullanarak yorumlar.
- d) Açıklamalarında alt mikro ve sembolik seviyede gösterimler kullanır.
- e) Açıklamalarını bilimsel bilgiler ile değerlendirir.
- Program (s. 74–75): Asit ve bazların kuvveti: iyonlaşma yüzdesi, tanecik modeli; aynı sıcaklık ve derişimdeki çözeltilerin pH ve iletkenliği karşılaştırılır.
- Hesap: yok

**KİM.11.2.9** Kuvvetli asit-zayıf asit ve kuvvetli baz-zayıf baz sulu çözeltilerindeki pH hesaplamalarını karşılaştırabilme
- a) Derişimleri aynı olan kuvvetli asit-zayıf asit ve kuvvetli baz-zayıf baz sulu çözeltilerinin pH değerine ilişkin özellikleri belirler.
- b) Kuvvetli asit-zayıf asit ve kuvvetli baz-zayıf baz çözeltilerinin pH hesaplamalarına ilişkin benzerlikleri listeler.
- c) Kuvvetli asit-zayıf asit ve kuvvetli baz-zayıf baz çözeltilerindeki pH hesaplamalarına ilişkin farklılıkları listeler.
- Program (s. 75): Aynı derişimli kuvvetli ve zayıf asit (sonra baz) çözeltilerinin pH'ı karşılaştırılır; hesaplarının benzer ve farklı yanları.
- Hesap: sınırlı · monofonksiyonel asit ve bazda pH ve H₃O⁺; zayıfta Ca/Ka ve Cb/Kb > 10²

**KİM.11.2.10** Nötralleşme olayını operasyonel tanımlayabilme
- a) Kuvvetli asit ve kuvvetli baz sulu çözeltileri arasında gerçekleşen nötralleşme tepkimelerini gözlemleyebilmek için ölçütler (iletkenlik, pH değişimi ve indikatörün renk değişimi) belirler.
- b) Nötralleşme olayına ilişkin belirlediği ölçütleri test eder.
- c) Nötralleşme olayına ilişkin matematiksel ilişkiler içeren tanımlar yapar.
- Program (s. 75): Nötralleşme iletkenlik, pH ve indikatör rengiyle sınanır; tanecik ve sembolik gösterim, matematiksel ilişki içeren tanım.
- Hesap: sınırlı · yalnız H₃O⁺ ve OH⁻ mol sayılarının ilişkisi; derişim bulma KİM.11.2.11'dedir
- Sınır: Yalnız kuvvetli asit–kuvvetli baz.

**KİM.11.2.11** Kuvvetli asit ve kuvvetli baz çözeltilerinin derişimlerini titrasyon yöntemiyle belirlemeye yönelik deney yapabilme
- a) Derişimi bilinmeyen kuvvetli asit ya da kuvvetli baz çözeltilerinin derişimlerini belirlemeye ilişkin deney planlar.
- b) Derişimi bilinmeyen kuvvetli asit ya da kuvvetli baz çözeltisinin derişimini belirler.
- Program (s. 75–76): Derişimi bilinen kuvvetli asit ya da bazla titrasyon deneyi planlanıp yapılır; eş değerlik noktası, indikatör.
- Hesap: sınırlı · titrasyon verisinden derişim
- Sınır: Yalnız kuvvetli asit–kuvvetli baz.

**KİM.11.2.12** Asidik ya da bazik ürünlerin en uygun olanına karar verebilme
- a) Mide, ağız, diş ve cilt sağlığı için kullanılan asidik ya da bazik özellik gösteren ürünlerin seçimine yönelik amaç belirler.
- b) Amaçlarına yönelik deneyler gerçekleştirerek bilgi elde eder.
- c) Deneydeki gözlemlerine dayanarak asit-baz tepkimelerinin sonucuna ilişkin önermeler oluşturur.
- ç) Oluşturduğu önermeler üzerinde mantıksal denetleme yapar.
- d) Mide, ağız, diş ve cilt sağlığı açısından asidik ya da bazik özellik gösteren uygun ürünleri seçer.
- e) Mide, ağız, diş ve cilt sağlığı için seçtiği ürünlerin sağlık açısından etkisine yönelik yansıtma yapar.
- Program (s. 76): Mide, ağız, diş ve cilt sağlığında kullanılan asidik ya da bazik ürünler denenir, yargılar sınanır, uygun ürün seçilir; vücut sıvılarının pH dengesi.
- Hesap: yok

**KİM.11.2.13** Suda az çözünen tuzların çözünürlüğüne ilişkin bilimsel model oluşturabilme
- a) Suda az çözünen tuzların çözünürlüğünü açıklamak için model önerir.
- b) Modelini bilim insanlarının modelleriyle karşılaştırır.
- Program (s. 76–77): Suda az çözünen tuzun çözünmesi tanecik düzeyinde modellenir; Kçç değerlerinden çözünürlük karşılaştırılır.
- Hesap: istenir · Kçç ile molar çözünürlük arasında

**KİM.11.2.14** Suda az çözünen tuzların çözünürlüğüne etki eden faktörlere ilişkin bilimsel çıkarım yapabilme
- a) Suda az çözünen tuzların çözünürlüğüne etki eden faktörlere ilişkin farklı gözlem ortamları oluşturur.
- b) Ortak iyon ve sıcaklığın bir tuzun sudaki çözünürlüğüne etkisini belirlemek için molar çözünürlük ve Kçç değerlerini içeren hazır veri seti kullanır.
- c) Çıkarımlarını Le Chatelier ilkesi ile açıklar.
- Program (s. 72, 77): Ortak iyonun ve sıcaklığın az çözünen tuza etkisi gözlenir; hazır molar çözünürlük ve Kçç verisiyle, Le Chatelier ilkesiyle açıklanır.
- Hesap: yok
- Sınır: Etken yalnız sıcaklık ve ortak iyon.


## 11. Sınıf · 3. Tema: Sürdürülebilirlik

> **Yalnız zenginleştirmede:** hidrojenin gri, turkuaz, mavi renk kodları ve biyogazla karşılaştırılması (yeşil hidrojen serbesttir) · bisfenol A · mikroplastiğin genetik etkisi · giyilebilir teknoloji, nanoteknolojiyle güneş enerjisi · nanomalzemede çevre etki analizi.

**KİM.11.3.1** Evsel atıklardan fermantasyon yöntemi ile yeşil hidrojen enerjisi elde etme sürecine yönelik hipotez oluşturabilme
- a) Evsel atıklardan fermantasyon yöntemi ile yeşil hidrojen enerjisi elde etme sürecini etkileyen faktörlere yönelik araştırma soruları belirler.
- b) Yeşil hidrojen enerjisi elde etmek üzere seçilen evsel atık türünün hidrojen gazı miktarının değişimine etkisine yönelik neden-sonuç ilişkilerini belirler.
- c) Neden-sonuç ilişkilerini araştırabilmek için yeşil hidrojen gazı eldesine yönelik bağımlı-bağımsız değişkenleri ve kontrol değişkenlerini belirler.
- ç) Değişkenler arasındaki ilişkiyi belirlemek üzere deneyler yapar.
- d) Hidrojen gazı miktarının değişimine neden olan faktörlere yönelik önermeler sunar.
- Program (s. 81–82): Hidrojenin neden yeşil sayıldığı; bakteri ya da mayayla fermantasyon deneyinde evsel atık türünün hidrojen miktarına etkisi, değişkenler.
- Hesap: yok

**KİM.11.3.2** Nanoteknolojik ürünlerin seçimine yönelik eleştirel düşünebilme
- a) Nanoteknolojik ürünlerin potansiyel faydalarını ve olası zararlarını sorgular.
- b) Sağlık, etik, güvenlik ve sürdürülebilirlik açılarından nanoteknolojik ürünlerin etkileri hakkında akıl yürütür.
- c) Akıl yürütmeyle ulaştığı çıkarımları yansıtır.
- Program (s. 82): Nanoteknolojik ürünlerin (sağlık, teknoloji, tekstil, gıda) yararı ve olası zararı; sağlık, etik, güvenlik ve sürdürülebilirlik açısından gerekçeli görüş.
- Hesap: yok

**KİM.11.3.3** Mikroplastik ve nanoplastiklerin etkilerini sorgulayabilme
- a) Mikroplastik ve nanoplastiklerin etkilerine ilişkin merak ettiği konuyu tanımlar.
- b) Mikroplastik ve nanoplastiklerin çevre, sağlık, gıda, enerji, malzeme bilimi, kozmetik ve kişisel bakıma etkileri hakkında araştırma soruları sorar.
- c) Mikroplastik ve nanoplastiklerin çevre, sağlık, gıda, enerji, malzeme bilimi, kozmetik ve kişisel bakıma etkileri hakkında bilgi toplar.
- ç) Topladığı bilgilerin doğruluğunu değerlendirir.
- d) Topladığı bilgileri kullanarak mikroplastik ve nanoplastiklerin çevre, sağlık, gıda, enerji, malzeme bilimi, kozmetik ve kişisel bakıma etkilerine ilişkin çıkarımlar yapar.
- Program (s. 82–83): Mikroplastik ve nanoplastiklerin çevreye ve insana etkisi; kaynakların doğruluğu denetlenir, etkinin azalacağı durumlar tahmin edilir.
- Hesap: yok


## 12. Sınıf · 1. Tema: Etkileşim

> **Yalnız zenginleştirmede:** yakıt hücresinin çalışma ilkesi (suyun elektrolizi ve hidrojen yakıtı serbesttir) · e-atıktan metal geri kazanımı · akıllı cam · kimyasal enerjiyle çalışan araç, elektrikli otomobil · bor madeni.

**KİM.12.1.1** İndirgenme-yükseltgenme (redoks) tepkime sürecine ilişkin bilimsel gözlem yapabilme
- a) Bazı metallerin oksijen gazı/hava, seyreltik hidroklorik asit ve metal tuzlarının sulu çözeltileriyle olan tepkimelerindeki kimyasal değişimleri gösteren nitelikleri tanımlar.
- b) İndirgenme-yükseltgenme tepkimelerinde kimyasal değişimleri gösteren kanıtlar toplar.
- c) İndirgenme-yükseltgenme tepkime sürecini topladığı makro seviyede kanıtları kullanarak alt mikro ve sembolik seviyelerde gösterimlerle açıklar.
- Program (s. 88): Metallerin oksijenle, seyreltik HCl ile ve metal tuzu çözeltisiyle tepkimeleri; tanecik çizimi, yarı tepkimeler, yük denkliği, net denklem.
- Hesap: yok · yük denkleştirme serbest
- Sınır: Asidik ya da bazik sulu çözeltide yürüyen redoks örneği seçilmez (metal–seyreltik HCl hariç).

**KİM.12.1.2** Metallerin aktiflik sıralamasını belirlemeye ilişkin bilimsel sorgulama yapabilme
- a) Metallerin aktiflik sıralamasının belirlenmesine ilişkin araştırma soruları oluşturur.
- b) Metallerin aktiflik sıralamasına ilişkin seçtiği araştırma sorusunu cevaplamak için bir hipotez oluşturur.
- c) Metallerin aktiflik sıralamasını belirlemek üzere bir deneyi planlayarak gerçekleştirir.
- ç) Deney sonuçlarından elde ettiği verileri metallerin aktiflik sıralamasına ilişkin önerdiği hipotez ile ilişkilendirerek yorumlar.
- d) Metallerin aktiflik sıralamasını açıklarken tepkimelere ilişkin alt mikro ve sembolik seviyelerde gösterimleri kullanır.
- e) Metallerin aktifliğine ilişkin gösterimlerini bilimsel gösterimlerle karşılaştırır.
- Program (s. 89): Metaller tuz çözeltileriyle denenip aktifliğe göre sıralanır; elektron verme eğilimi ve iyonlaşma enerjisiyle açıklanır, yarı tepkimeler yazılır.
- Hesap: yok

**KİM.12.1.3** Galvanik bir hücrenin özelliklerini bilimsel gözleme dayalı tahmin edebilme
- a) İstemli indirgenme-yükseltgenme tepkimelerinden elektrik enerjisi üretilmesine ilişkin önermeler oluşturur.
- b) İstemli indirgenme-yükseltgenme tepkimelerinden elektrik enerjisi üretilmesine ilişkin gözleme dayalı olan ve olmayan önermeleri karşılaştırır.
- c) Galvanik hücrelere ilişkin ulaştığı makro, alt mikro ve sembolik seviyelerde gözlem verilerinden sonuç çıkarır.
- ç) Galvanik hücrelerin gözlem yapılamayan özelliklerine ilişkin tahminlerde bulunur.
- d) Galvanik bir hücrenin özelliklerine ilişkin tahminlerinin geçerliliğini bilimsel bilgilere dayalı sorgular.
- Program (s. 89–90): Galvanik hücre: anot, katot, elektrolit, tuz köprüsünün işlevi; yarı hücre tepkimeleri, elektron akışı ve iyon göçü yönü.
- Hesap: yok

**KİM.12.1.4** Standart hücre potansiyelinin hesaplanmasına ilişkin tümevarımsal akıl yürütebilme
- a) Standart hücre potansiyelinin hesaplanmasına ilişkin keşfettiği örüntüyü matematiksel olarak modelleyerek modelini farklı elektrokimyasal hücrelerin standart potansiyellerinin hesaplanmasında kullanır.
- b) Keşfettiği örüntüyü matematiksel modeller üzerinden geneller.
- Program (s. 86, 90): Standart hidrojen elektrodu ve standart indirgenme potansiyeli; E°hücre = E°katot − E°anot genellemesi, istemlilik.
- Hesap: istenir · E°hücre ve istemlilik

**KİM.12.1.5** Galvanik hücrelerin potansiyelini etkileyen faktörlere ilişkin hipotez oluşturabilme
- a) Galvanik hücrelerin potansiyelini etkileyen faktörleri belirler.
- b) Galvanik hücrelerin potansiyelindeki değişimlerin neden-sonuç ilişkisini belirler.
- c) Galvanik hücrelerin potansiyelini etkileyen bağımlı-bağımsız değişkenleri ve kontrol değişkenlerini belirler.
- ç) Belirlediği bağımsız değişkenlerin hücre potansiyeli üzerindeki etkisine ilişkin denemeler yapar.
- d) Belirlediği faktörlerin galvanik hücrelerin potansiyeline etkisine ilişkin Le Chatelier ilkesi temelinde önermeler oluşturur.
- Program (s. 90–91): Elektrot aktifliği, elektrolit derişimi ve sıcaklığın galvanik hücre potansiyeline etkisi: değişkenler, deney; Le Chatelier ilkesiyle açıklama.
- Hesap: yok · Nernst denklemi anılmaz
- Sınır: Etken yalnız bu üçü.

**KİM.12.1.6** Elektrolitik bir hücrenin özelliklerini bilimsel gözlemlere dayalı tahmin edebilme
- a) İstemsiz indirgenme-yükseltgenme tepkimelerinin gerçekleşebilmesi için gerekli şartlar ile ilgili önermeler oluşturur.
- b) İstemsiz indirgenme-yükseltgenme tepkimelerinin gerçekleşebilmesi için gerekli şartlara ilişkin gözleme dayalı olan ve olmayan önermeleri karşılaştırır.
- c) Elektrolitik hücrelere ilişkin ulaştığı makro, alt mikro ve sembolik seviyelerde gözlem verilerinden sonuç çıkarır.
- ç) Elektrolitik hücrelerin gözlem yapılamayan özelliklerine ilişkin tahminlerde bulunur.
- d) Elektrolitik bir hücrenin özelliklerine ilişkin tahminlerinin geçerliliğini bilimsel bilgilere dayalı sorgular.
- Program (s. 91): Ergimiş tuz ve suyun elektrolizi: anot, katot, güç kaynağının işlevi; elektron, akım ve iyon yönü; galvanik hücreyle karşılaştırma.
- Hesap: yok

**KİM.12.1.7** Elektroliz olayında madde-elektrik akımı miktarı ilişkisini açıklayabilmek için kanıt kullanabilme
- a) Elektroliz olayının gözlemlenebilir ve ölçülebilir niteliklerini belirlemek için ölçütler (katot ve anotta oluşan madde miktarı, akım miktarı ve elektroliz süresi) belirler.
- b) Elektroliz olayı ile ilgili gözlem veya hazır nicel veri setinden seçtiği verileri örüntü ve değişkenleri arasındaki ilişkileri belirleyecek şekilde düzenler.
- c) Elektroliz olayında madde-elektrik akımı miktarı ilişkisine (devreden geçen elektrik akım miktarı ve elektroliz süresi ile elektrotlarda açığa çıkan madde miktarı) yönelik iddialarını verilere dayalı açıklayarak bu açıklamalarını desteklemek için Faraday’in elektroliz yasasına ilişkin bilimsel bilgiyi kullanır.
- Program (s. 91–92): Eriyik tuzun elektrolizinde madde miktarının akım ve süreyle ilişkisi hazır veriden bulunur, Faraday yasasıyla açıklanır.
- Hesap: yasak · Faraday yasası hesapsızdır; ilişki veriden yorumlanır

**KİM.12.1.8** Metallerin elektrolizle kaplanmasına yönelik deney yapabilme
- a) Metal bir eşyanın bakır metali ile kaplanmasına yönelik deney tasarlar.
- b) Deneyden elde ettiği sonuçları günlük hayattaki örnekleri açıklamak için kullanır.
- Program (s. 92): Metal eşya elektrolizle bakır kaplanır: elektrot ve elektrolit seçimi, kalınlığı etkileyen koşullar, yarı ve net tepkimeler; galvaniz, nikel, krom kaplamanın nedeni.
- Hesap: sınırlı · yalnız gereken en küçük potansiyel

**KİM.12.1.9** Korozyonu önlemeye yönelik bilimsel sorgulama yapabilme
- a) Yaygın korozyon tepkimeleri temelinde korozyona neden olan faktörleri belirlemeye yönelik araştırma soruları oluşturur.
- b) Korozyona neden olan faktörlerin etkisine ilişkin model önerir.
- c) Korozyona neden olan faktörleri test etmek üzere deneyler planlayarak planladığı deneyleri yapar.
- ç) Korozyonu etkileyen faktörlere ilişkin topladığı verileri yorumlar.
- d) Kanıtlar temelinde korozyonun önlenmesine yönelik çözümler üretir.
- e) Korozyonun önlenmesine ilişkin ulaştığı bilgileri paylaşır.
- Program (s. 92): Korozyona yol açan etkenler model ve kontrollü deneyle araştırılır; önleme yolları, katodik koruma.
- Hesap: yok


## 12. Sınıf · 2. Tema: Çeşitlilik

> **Yalnız zenginleştirmede:** yapay polimerlerin tanıtımı ve geri dönüşümü (polimerleşme serbesttir) · alkol yapısının azot oksit ve kükürt dioksit salımına etkisi (enerji ve emisyon karşılaştırması serbesttir) · organik çözücülerin zararı · sabun yapımı · pestisit · karbon nötrlüğü hedefi.

**KİM.12.2.1** Molekülleri oluşturan atomlar arasındaki sigma ve pi bağlarını açıklamak için kanıt kullanabilme
- a) Molekülleri oluşturan atomlar arasındaki bağ türlerini belirlemek için ölçütler (bağ sayısı, bağ uzunluğu, bağ enerjisi ve orbital örtüşmesi) geliştirir.
- b) Hazır veri setinden seçtiği veriler üzerinden atomlar arasındaki tek, çift ve üçlü bağların niteliklerine ilişkin örüntü belirler.
- c) Tek, çift ve üçlü bağların niteliklerine ilişkin örüntülerini kanıta dayalı açıklar.
- Program (s. 99): H₂, HF, F₂, O₂, N₂ verilerinden (bağ sayısı, uzunluğu, enerjisi, örtüşme) tek, çift, üçlü bağ; sigma ve pi bağı, karbon bileşiklerinde belirleme.
- Hesap: yok

**KİM.12.2.2** Hibrit orbitallerinin oluşumunu açıklamak için kanıt kullanabilme
- a) Hibrit orbitallerinin oluşumuna ilişkin ölçütler (karbon bağ sayıları, atom orbitallerinin bağıl enerjileri ve valans orbitalleri) belirler.
- b) Hibrit orbitallerinin bağıl enerji diyagramları ve orbital şekillerini, belirlediği ölçütlerle ilişkilendirerek hibrit orbitallerinin oluşumuna ilişkin örüntü belirler.
- c) Hibrit orbitallerinin oluşumuna ilişkin belirlediği örüntüleri kanıta dayalı açıklar.
- Program (s. 99): Metan, etilen ve asetilende hibritleşme ve örtüşmeyle bağ oluşumu; NH₃, H₂O, BeH₂, BH₃ ve verilen başka moleküllerde merkez atomun hibrit türü.
- Hesap: yok

**KİM.12.2.3** Moleküllerin geometrisinin belirlenmesine ilişkin çıkarımda bulunabilme
- a) Molekül geometrisine ilişkin varsayımda bulunur.
- b) Hibrit orbitallerinin uzaydaki yönelimlerine göre oluşan molekül geometrisine ilişkin örüntü belirler.
- c) Belirlediği molekül geometrilerini bilimsel molekül geometrileri ile karşılaştırır.
- ç) Karşılaştırmaları sonucunda molekül geometrisinin oluşumuna ilişkin önermeler sunar.
- d) Önermelerini VSEPR [Valans (Değerlik) Kabuğu Çifti İtmesi] kuramı üzerinden değerlendirir.
- Program (s. 99): BeH₂, H₂O, BH₃, NH₃, CH₄ geometrisi hibrit orbital yönelimi ve VSEPR kuramıyla; karbon allotropları, grafen.
- Hesap: yok

**KİM.12.2.4** Organik bileşiklerin gösterimi için kullanılan farklı formüllere ilişkin tümevarımsal akıl yürütebilme
- a) Organik bileşiklerin farklı gösterim biçimleri (açık, yarı açık, çizgi bağ, molekül ve basit formülü) üzerinden yapı formülüne ilişkin örüntü belirler.
- b) Organik bileşiklerin yapı formüllerine ilişkin genelleme yapar.
- Program (s. 99–100): Organik bileşiklerin basit, molekül, çizgi bağ, açık ve yarı açık formülleri ile uzay-dolgu modeli; formül yazma.
- Hesap: yok

**KİM.12.2.5** Hidrokarbonları sınıflandırabilme
- a) Hidrokarbonların sınıflandırılmasına ilişkin ölçütler (tek, çift ya da üçlü bağların varlığı, halkalı yapıların bulunması veya benzen halkasını içerip içermediği) belirler.
- b) Belirlediği ölçütler doğrultusunda hidrokarbonları alifatik ve aromatik olarak ayrıştırır.
- c) Alifatik hidrokarbonları gruplandırır.
- ç) Oluşturduğu grupları adlandırıp bilimsel karşılığı ile kıyaslar.
- Program (s. 100): Hidrokarbonlar bağ, halka ve benzen halkasına göre alifatik (alkan, alken, alkin, halkalı) ve aromatik diye sınıflanır.
- Hesap: yok

**KİM.12.2.6** Alifatik hidrokarbonların sistematik adlandırılmasına ilişkin tümevarımsal akıl yürütebilme
- a) Alifatik hidrokarbonların sistematik adlandırılmasına ilişkin örüntü bulur.
- b) Alifatik hidrokarbonların IUPAC sistemine göre adlandırılmasına ilişkin genelleme yapar.
- Program (s. 100): Alifatik hidrokarbonların genel formülü ve IUPAC adlandırması; birincil, ikincil, üçüncül alkil grupları, aril grupları.
- Hesap: yok
- Sınır: Aromatiklerden yalnız özel adlar: benzen, toluen, fenol, anilin, benzoik asit, benzaldehit, fenil eten.

**KİM.12.2.7** Alifatik hidrokarbonların izomerliklerini sınıflandırabilme
- a) Alifatik hidrokarbonların izomerliklerinin sınıflandırılmasına ilişkin ölçütler (ana zincire bağlı grupların konumu, açık zincir veya halkalı yapı, ikili bağ yapmış karbon atomlarına bağlı grupların konumları ve pi bağının konumu) belirler.
- b) Belirlediği ölçütler doğrultusunda alifatik hidrokarbonların izomerliklerini ayrıştırır.
- c) Alifatik hidrokarbonların izomerliklerini gruplandırır.
- ç) Oluşturduğu grupları adlandırıp bilimdeki karşılığı ile kıyaslar.
- Program (s. 100): İzomerlik: zincir-halka, zincir-dallanma, konum ve cis-trans; dallanmış yapı çizimi.
- Hesap: yok
- Sınır: Sikloalkanlarda cis-trans izomerliği yok.

**KİM.12.2.8** Alifatik hidrokarbonların fiziksel ve kimyasal özelliklerini karşılaştırabilme
- a) Alifatik hidrokarbonlara fiziksel ve kimyasal özellikler kazandıran nitelikleri belirler.
- b) Alifatik hidrokarbonların benzer fiziksel (kaynama noktası ve buhar basıncı) ve kimyasal (yanma, katılma ve polimerleşme) özelliklerini listeler.
- c) Alifatik hidrokarbonların farklı fiziksel ve kimyasal özelliklerini listeler.
- Program (s. 101): Alifatik hidrokarbonların kaynama noktası, buhar basıncı, yanma, katılma (H₂, X₂, HX, H₂O) ve polimerleşmesi; karbon sayısı, dallanma ve pi bağıyla ilişkisi.
- Hesap: yok

**KİM.12.2.9** Organik bileşikleri fonksiyonel grubuna göre sınıflandırabilme
- a) Organik bileşikleri (alkol, eter, aldehit, keton, karboksilik asit ve ester) fonksiyonel grubuna göre sınıflandırmak için ölçütler (-OH, -OR, --COR, -COOH, -COOR) belirler.
- b) Belirlediği ölçütlere göre organik bileşikleri fonksiyonel grubuna göre ayrıştırır.
- c) Ayrıştırdığı organik bileşikleri gruplandırır.
- ç) Belirlediği grupların adlarını bilimsel karşılığı ile kıyaslar.
- Program (s. 101): Fonksiyonel gruba göre alkol, eter, aldehit, keton, karboksilik asit ve ester ayrımı.
- Hesap: yok

**KİM.12.2.10** Fonksiyonel gruba sahip organik bileşiklerin sistematik adlandırılma kurallarına ilişkin tümdengelimsel akıl yürütebilme
- a) Fonksiyonel gruba sahip organik bileşiklerin (alkol, eter, aldehit, keton, karboksilik asit ve ester) fonksiyonel grubunu, ana zincirini ve yan gruplarını belirler.
- b) Fonksiyonel gruba sahip organik bileşiklerin fonksiyonel grubu ile bileşiğin sistematik adı arasında ilişki kurar.
- c) Fonksiyonel gruba sahip organik bileşiklerin sistematik adlandırılma kurallarına ilişkin genelleme yapar.
- Program (s. 101–102): Bu altı sınıfın IUPAC adlandırması, öncelik; diol, triol; primer, sekonder, tersiyer alkol; alkol sayılmayan yapılar.
- Hesap: yok

**KİM.12.2.11** Fonksiyonel grup izomeri olan organik bileşiklerin bilimsel modelini oluşturabilme
- a) Kapalı formülleri aynı, fonksiyonel grubu farklı olan organik bileşikler (alkol, eter, aldehit, keton, karboksilik asit ve ester) için modeller önerir.
- b) Kapalı formülleri aynı, fonksiyonel grubu farklı olan organik bileşikler için önerdiği modelleri bilim insanlarının modelleriyle karşılaştırır.
- Program (s. 102): Alkol–eter, aldehit–keton, karboksilik asit–ester izomerliği; polarlık, hidrojen bağı, çözünürlük, kaynama noktası.
- Hesap: yok

**KİM.12.2.12** Karbon temelli enerji kaynaklarının yanma tepkimelerinin sonuçlarına ilişkin çıkarım yapabilme
- a) Karbon temelli enerji kaynaklarının (kömür, petrol, doğal gaz, alkol vb.) yanma tepkimelerinin ekzotermik özelliği ve yanma ürünlerine ilişkin varsayımlarda bulunur.
- b) Karbon temelli enerji kaynaklarının her bir türü için karbon içerikleri (farklı karbon sayılı, düz zincirli, dallanmış, monoalkol, polialkol vb.), enerji miktarları ve emisyon ayak izlerine ilişkin örüntüler listeler.
- c) Enerji kaynaklarını yanma tepkimeleri sonucunda açığa çıkan enerji miktarı ve emisyon ayak izleri açısından karşılaştırır.
- ç) Karbon temelli enerji kaynaklarının kimyasal içeriğine, bu kaynakların yakılması sonucu açığa çıkan enerji miktarına ve sera etkisi, hava kirliliği, asit yağmuruna neden olma potansiyeline ilişkin önermeler sunar.
- d) Önermelerini bilimsel veriler ile karşılaştırarak değerlendirir.
- Program (s. 102–103): Kömür, petrol, doğal gaz ve alkolün yanması; karbon içeriği, enerji, emisyon verisi; yanma ısısının karbon sayısı, dallanma ve (alkolde) hidrojen bağıyla ilişkisi; hidrojen yakıtı, oktan sayısı.
- Hesap: yok


## 12. Sınıf · 3. Tema: Sürdürülebilirlik

> **Yalnız zenginleştirmede:** biyobaskılama ve biyosensör projeleri · biyobozunur malzemenin doğada parçalanma deneyleri.

**KİM.12.3.1** Boyaya duyarlı güneş pillerinin verimliliklerine ilişkin bilimsel çıkarım yapabilme
- a) Geleneksel güneş pilleri ile boyaya duyarlı güneş pillerinin niteliklerini tanımlar.
- b) Boyaya duyarlı güneş pillerinin verimliliğini belirlemek üzere hazır veri seti kullanır.
- c) Boyaya duyarlı güneş pillerinin verimliliklerine ilişkin topladığı verileri değerlendirir.
- Program (s. 108–109): Güneş hücresi; geleneksel ve boyaya duyarlı güneş pilinin içerik, verim, maliyet, güvenlik verisiyle karşılaştırılması.
- Hesap: yok

**KİM.12.3.2** Biyobozunur polimer eldesinde kullanılacak bileşenlere karar verebilme
- a) Biyobozunur polimerin özelliğini düşünerek polimeri elde etme sürecine ilişkin amacını belirler.
- b) Biyobozunur polimer elde etme sürecine ilişkin belirlediği amaca uygun bilgi toplar.
- c) Biyobozunur polimer elde etme sürecine ilişkin seçenekler belirler.
- ç) Biyobozunur polimer elde etme sürecine ilişkin seçenekler üzerinde mantıksal denetleme yapar.
- d) İstediği özellikte biyobozunur polimer elde etme sürecinde kullanacağı bileşenlerin seçimini yapar.
- e) Seçimi doğrultusunda istediği özellikte biyobozunur polimer elde edip etmediğine yönelik yansıtma yapar.
- Program (s. 109): Biyopolimerin kaynağı ve biyobozunurluğu; nişastadan polimer deneyi, özelliğe göre bileşen seçimi ve kullanım alanı.
- Hesap: yok

**KİM.12.3.3** Yapay zekâ uygulamalarının sürdürülebilirliğe etkilerine yönelik eleştirel düşünebilme
- a) Yapay zekâ uygulamalarının sürdürülebilirliğe etkilerini sorgular.
- b) Yapay zekâ uygulamalarının sürdürülebilirliğe etkileri ile ilgili akıl yürütür.
- c) Yapay zekâ uygulamalarının sürdürülebilirliğe etkilerine ilişkin ulaştığı çıkarımlar üzerine yansıtma yapar.
- Program (s. 109–110): Yapay zekânın kimyaya katkıları ve riskleri; yeşil kimya ve sürdürülebilirlik açısından tartışma.
- Hesap: yok
