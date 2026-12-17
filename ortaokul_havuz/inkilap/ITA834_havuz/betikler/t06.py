from o834 import *
S = []

# 1 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "Tekâlif-i Millîye Emirleri'nden birine göre halkın elindeki silah ve cephane üç gün içinde orduya teslim edilecekti.\n\n"
 "Bu hükme bakılarak,\nI. Ordunun silah ve cephane eksiği vardır.\nII. Halkın elinde orduya yarayacak silahlar bulunmaktadır.\n"
 "III. Ordu, ihtiyaç duyduğu silahların tamamını yurt dışından satın almıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B",
 "Silahların halktan toplanması ordunun eksiğini ve halkın elindeki silahların değerlendirildiğini gösterir.",
 "I: Eksik olmasa toplanmazdı. II: Teslim edilecek silah halkın elindedir. III: Hüküm, silahların halktan toplandığını gösterir.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: Halkın elinde silah bulunduğu da hükümden anlaşılır.", "C": "Desteklenmeyen yargı: Hüküm silahların halktan toplandığını gösterir.",
  "D": "Desteklenmeyen yargı: III çıkarılamaz; I seçilmemiştir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 2 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde bir köylünün kağnısıyla Tekâlif-i Millîye komisyonuna geldiği temsilî olarak canlandırılmıştır.\n\n"
 "<b>Kağnının komisyona getirilmesi, Tekâlif-i Millîye Emirleri'nin hangi hükmüyle ilgilidir?</b>",
 ["Halkın taşıtlarının askerî taşımada kullanılması", "Silah ve cephanenin üç gün içinde teslim edilmesi",
  "Sahibi olmayan mallara el konulması", "Ustaların atölyelerde ordu için çalışması"], "A",
 "Taşıtların %20'si orduya verilmiş, halkın taşıtları ayda bir kez 100 km askerî taşıma yapmıştır.",
 "Görsel: öküzlerin çektiği, yüklü kağnı.",
 "Cevap A.",
 {"B": "İlgisiz hüküm: Kağnı bir silah değildir.", "C": "İlgisiz hüküm: Kağnının sahibi yanındadır.",
  "D": "İlgisiz hüküm: Atölye çalışması ustalarla ilgilidir."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=komisyon("Kağnıyla gelen köylü"), baz="ITA834_komisyon"))

# 3 · K3 · olumsuz · zor · uzun şıklı
S.append(Q("K3", "zor", "metin",
 "Tekâlif-i Millîye Emirleri, Ağustos 1921'in ilk haftasında Mustafa Kemal tarafından yayımlanmıştır.\n\n"
 "<b>Emirlerin yayımlandığı dönemle ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["TBMM Hükûmeti'nin ekonomik imkânları sınırlıydı.", "Ordu, Sakarya Nehri'nin doğusunda savunma hazırlığı yapıyordu.",
  "Mustafa Kemal, Başkomutan olarak geniş yetkiye sahipti.", "Yunan ordusu Anadolu'dan tamamen çıkarılmıştı."], "D",
 "Ağustos 1921'de Yunan ordusu Ankara'ya doğru ilerliyordu; Anadolu'dan ancak Eylül 1922'de çıkarıldı.",
 "A, B, C dönemin özellikleridir. D Büyük Taarruz'dan sonraki duruma aittir.",
 "D. Cevap D.",
 {"A": "Söylenebilir: İhtiyaçlar halktan karşılanmıştır.", "B": "Söylenebilir: Ordu çekildikten sonra yeni hat kurmuştur.",
  "C": "Söylenebilir: Başkomutanlık Kanunu ile yetki verilmiştir."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 4 · K4 · gantt hesap · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki zaman çubuklarında 1921 yılının bazı gelişmeleri gösterilmiştir. TBMM, 5 Ağustos 1921'de Meclisin yetkilerini ilk olarak üç ay süreyle Başkomutan'a vermiştir.\n\n"
 "<b>Grafiğe göre Sakarya Meydan Muharebesi sona erdiğinde, bu ilk üç aylık sürenin dolmasına yaklaşık kaç gün kalmıştı?</b>",
 ["23", "53", "83", "90"], "B",
 "Sakarya Meydan Muharebesi 13 Eylül 1921'de sona erdi; ilk üç aylık süre 5 Kasım 1921'de doluyordu.",
 "13 Eylül → 30 Eylül: 17 gün · Ekim: 31 gün · 1-5 Kasım: 5 gün → 53 gün.",
 "Yaklaşık 53 gün. Cevap B.",
 {"A": "Hesap hatası: Ekim ayı sayılmamış.", "C": "Yanlış aralık: Sakarya'nın başlangıcından (23 Ağustos) hesaplanmış.",
  "D": "Yanlış aralık: Üç ayın tamamı alınmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=gantt(["Başkomutanlık\nyetkisi (ilk 3 ay)", "Tekâlif-i Millîye\n(7-8 Ağu)", "Sakarya\n(23 Ağu-13 Eyl)"],
              [(yil(8, 5), yil(11, 5)), (yil(8, 7), yil(8, 9)), (yil(8, 23), yil(9, 13))],
              [(yil(8, 1), "1 Ağu"), (yil(9, 1), "1 Eyl"), (yil(10, 1), "1 Eki"), (yil(11, 1), "1 Kas"), (yil(11, 15), "15 Kas")],
              baslik="1921 yazı ve sonbaharı"), baz="grafik"))

# 5 · K5 · çok sütunlu · kolay
S.append(Q("K5", "kolay", "metin",
 "Tekâlif-i Millîye döneminde halkın davranışları, Türk milletinin bazı değerlerini yansıtmıştır.\n\n"
 "<b>Aşağıdakilerin hangisinde bir davranış ile bu davranışın yansıttığı değer doğru eşleştirilmiştir?</b>",
 ["Davranış: Kadınların ordu için çorap örmesi · Değer: Dayanışma", "Davranış: Halkın silahlarını orduya teslim etmesi · Değer: Bencillik",
  "Davranış: Komisyonların gelen malları kaydetmesi · Değer: Düzensizlik", "Davranış: Ustaların ordu için çalışması · Değer: Kayıtsızlık"], "A",
 "Halkın ortak amaç için elindekini ve emeğini vermesi dayanışmadır.",
 "B, C, D'de davranışlara ters değerler yazılmıştır.",
 "Cevap A.",
 {"B": "Ters değer: Silahını teslim etmek fedakârlıktır.", "C": "Ters değer: Kayıt tutmak düzeni gösterir.",
  "D": "Ters değer: Ustalar sorumluluk duygusuyla çalışmıştır."},
 kalip="", beceri="değer ilişkilendirme", uzun=True))

# 6 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda Tekâlif-i Millîye Emirleri'nde adı geçen bazı mallar, sağda bu mallarla ilgili hükümler verilmiştir. Sağdaki hükümlerden biri açıkta kalacaktır.\n\n"
 "<b>Mallar ile hükümler nasıl eşleştirilmelidir?</b>",
 ["1-b, 2-a, 3-c", "1-a, 2-b, 3-d", "1-a, 2-b, 3-c", "1-a, 2-c, 3-b"], "C",
 "Giyim eşyası her evden istenmiş; ticari malların %40'ı alınmış; taşıtların %20'si alınıp ayda bir 100 km taşıma yaptırılmıştır.",
 "1 → a · 2 → b · 3 → c · d (üç gün içinde teslim) silah içindir, açıkta.",
 "Cevap C.",
 {"A": "Kayma: Giyim eşyası ile ticari malların hükümleri yer değiştirmiş.", "B": "Yanlış hüküm: Üç gün süre silah ve cephane için verilmiştir.",
  "D": "Kayma: Ticari mallar ile taşıtların hükümleri yer değiştirmiş."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Çamaşır, çorap, çarık", "Bez, kumaş, deri", "Kağnı ve arabalar"],
                 ["Her evden istenir.", "Tüccardakinin %40'ı alınır.", "%20'si alınır; ayda bir 100 km taşıma yapar.", "Üç gün içinde teslim edilir."]), baz="eslestir"))

# 7 · K7 · sıralama · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki kartlarda Millî Mücadele dönemine ait bazı gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin kronolojik sıralanışı aşağıdakilerden hangisidir?</b>",
 ["II - I - IV - III", "IV - II - I - III", "II - IV - III - I", "II - IV - I - III"], "D",
 "TBMM Nisan 1920'de açıldı; I. İnönü Ocak 1921'de, Tekâlif-i Millîye Ağustos 1921'de, Büyük Taarruz Ağustos 1922'de yapıldı.",
 "II → IV → I → III.",
 "Cevap D.",
 {"A": "Kronoloji: I. İnönü, Tekâlif-i Millîye'den önce yapılmıştır.", "B": "Kronoloji: I. İnönü, TBMM'nin ordusuyla yapılmıştır; TBMM önce açılmıştır.",
  "C": "Kronoloji: Büyük Taarruz Tekâlif-i Millîye'den sonradır."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=kartlar(["Tekâlif-i Millîye Emirleri yayımlandı.", "TBMM açıldı.", "Büyük Taarruz başladı.", "I. İnönü Savaşı yapıldı."], fs=40), baz="kartlar"))

# 8 · K8 · panel2 boşluk · orta
S.append(Q("K8", "orta", "şema",
 "Yukarıdaki iki panelde Türk ordusunun Tekâlif-i Millîye Emirleri'nden önceki (Temmuz 1921) ve sonraki (Ağustos 1921) durumu karşılaştırılmış, ikinci panel soru işaretiyle boş bırakılmıştır.\n\n"
 "<b>Soru işaretli panele aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Ordunun giyim, yiyecek ve taşıma eksikleri büyük ölçüde giderildi.", "Ordu silahlarını halka dağıttı.",
  "Ordu Ankara'yı boşaltarak Sivas'a çekildi.", "Ordu terhis edildi."], "A",
 "Tekâlif-i Millîye ile ordunun eksikleri büyük ölçüde giderilmiş ve ordu Sakarya'ya hazırlanmıştır.",
 "Önce: eksikler · Sonra: Tekâlif-i Millîye ile giderildi.",
 "Cevap A.",
 {"B": "Ters bilgi: Silahlar halktan toplanmıştır.", "C": "Ters bilgi: Ordu Sakarya'da savunma yapmış, Ankara boşaltılmamıştır.",
  "D": "Ters bilgi: Ordu savaşa hazırlanmıştır."},
 kalip="görselli", beceri="karşılaştırma",
 gorsel=panel2("Önce", "Sonra", "Çarık, çorap, erzak ve taşıt eksik", "?", fs=46), baz="panel2"))

# 9 · K9 · D/Y kartlar · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki kartlarda Tekâlif-i Millîye komisyonlarıyla ilgili ifadeler verilmiştir.\n\n"
 "<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - Y - Y", "D - Y - Y - Y", "D - D - D - Y", "Y - D - Y - Y"], "A",
 "Komisyonlar her ilçede TBMM Hükûmeti'nce kurulmuş, giyimden erzaka pek çok malı toplayıp kaydetmiştir.",
 "I D · II D · III Y (yalnız silah değil) · IV Y.",
 "D - D - Y - Y. Cevap A.",
 {"B": "Hatalı değerlendirme: Komisyonlar malları kaydetmiştir.", "C": "Hatalı değerlendirme: Komisyonlar yalnızca silah toplamamıştır.",
  "D": "Hatalı değerlendirme: Komisyonlar her ilçede kurulmuştur."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=kartlar(["Komisyonlar her ilçede kuruldu.", "Komisyonlar halktan gelen malları kaydetti.",
                 "Komisyonlar yalnızca silah topladı.", "Komisyonları Yunan yönetimi kurdu."], fs=40), baz="kartlar"))

# 10 · K10 · dallanma hata · zor
S.append(Q("K10", "zor", "şema",
 "Yukarıdaki şemada bir öğrencinin Tekâlif-i Millîye Emirleri'nin sonuçları olarak yazdığı bilgiler verilmiştir. Öğretmen, bilgilerden birinin bu emirlerin sonucu olmadığını söylemiştir.\n\n"
 "<b>Hatalı bilgi ve gerekçesi aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["III · Saltanat, 1922'de TBMM kararıyla kaldırılmıştır.", "I · Emirlerden sonra ordunun eksikleri artmıştır.",
  "II · Emirler Sakarya'dan sonra yayımlanmıştır.", "IV · Emirler halk arasında ayrılığa yol açmıştır."], "A",
 "Saltanatın kaldırılması Kasım 1922'de TBMM'nin aldığı bir karardır; Tekâlif-i Millîye'nin sonucu değildir.",
 "I, II, IV emirlerin sonuçlarıdır. III farklı bir gelişmedir.",
 "Cevap A.",
 {"B": "Yanlış gerekçe: Emirler eksikleri gidermiştir.", "C": "Yanlış gerekçe: Emirler Sakarya'dan önce yayımlanmıştır.",
  "D": "Yanlış gerekçe: Emirler dayanışmayı güçlendirmiştir."},
 kalip="görselli", beceri="hata bulma",
 gorsel=dallan("Tekâlif-i Millîye Emirleri", ["I. Ordunun eksikleri giderildi.", "II. Sakarya'ya katkı sağladı.", "III. Saltanat kaldırıldı.", "IV. Dayanışma güçlendi."], fs=38), baz="dallan"))

# 11 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "2", "3", "5"], "A",
 "Emirler Kütahya-Eskişehir yenilgisinden sonra yayımlandı; ustalar ordu için çalıştırıldı; sahipsiz mallara el konuldu.",
 "Kök D → sol kutu 'ustalar çalıştırıldı' D → a kutusu 'sahipsiz mallara el konuldu' D → 1.",
 "1 numaralı çıkış. Cevap A.",
 {"B": "Hatalı değerlendirme: Sahipsiz mallara el konulduğu yanlış sanılmış.",
  "C": "Hatalı değerlendirme: Ustaların çalıştırıldığı yanlış, komisyonların kurulmadığı doğru sanılmış.",
  "D": "Hatalı başlangıç: Emirlerin yenilgiden sonra yayımlandığı yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Emirler Kütahya-Eskişehir yenilgisinden sonra yayımlanmıştır.",
             ["Emirlerle ustalar ordu için çalıştırılmıştır.", "Emirler 1920'de yayımlanmıştır."],
             ["Sahipsiz mallara el konulmuştur.", "Komisyonlar kurulmamıştır.",
              "Çarık istenmiştir.", "Erzak alınmamıştır."]), baz="agac"))

# 12 · K13 · görüş · orta
S.append(Q("K13", "orta", "şema",
 "Yukarıdaki balonlarda üç öğrencinin Tekâlif-i Millîye Emirleri'nin uygulanışıyla ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Emre ve Zeynep", "Yalnız Elif", "Emre ve Elif", "Zeynep ve Elif"], "C",
 "Emirlerde malların tamamı değil belirli oranları istenmiş; toplama işi her ilçede komisyonlarla düzenli yürütülmüştür.",
 "Emre (D) · Zeynep (Y: komisyon düzeni vardı) · Elif (D).",
 "Emre ve Elif. Cevap C.",
 {"A": "Hatalı değerlendirme: Zeynep'in görüşü yanlıştır.", "B": "Eksik değerlendirme: Emre'nin görüşü de doğrudur.",
  "D": "Hatalı değerlendirme: Zeynep'in görüşü yanlıştır."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["emre", "zeynep", "elif"], ["Oranlar belirlenerek halkın elinde de mal bırakıldı.",
                                                "Mallar hiçbir düzen olmadan toplandı.", "Komisyonlar sayesinde toplama işi düzenli yürüdü."], fs=34), baz="ogrenciler"))

# 13 · Tip3c · bağlam/ek bilgi · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğrenci şu yorumu yapmıştır: “Tekâlif-i Millîye Emirleri'nde ustaların ordu için çalıştırılması, TBMM Hükûmeti'nin askerî malzeme üretecek fabrikalarının yetersiz olduğunu gösterir.”\n\n"
 "<b>Öğrencinin bu yoruma ulaşabilmesi için aşağıdakilerden hangisini de bilmesi gerekir?</b>",
 ["Osmanlı Devleti'nden kalan sanayi kuruluşlarının az olduğunu ve önemli bir kısmının işgal altındaki İstanbul'da bulunduğunu",
  "Ustaların atölyelerinde nal ve mıh gibi ürünler yaptığını", "Emirlerin Başkomutan sıfatıyla yayımlandığını",
  "Komisyonların her ilçede kurulduğunu"], "A",
 "Anadolu'da TBMM'nin elinde ordunun ihtiyacını karşılayacak sanayi yoktu; bu yüzden ustaların emeğine başvuruldu.",
 "Yorum 'fabrikaların yetersizliği'ne dayanır; dönemin sanayi durumu bilinmelidir.",
 "Cevap A.",
 {"B": "Doğru ama yetersiz: Ustaların ne yaptığı fabrikaların durumunu göstermez.", "C": "Doğru ama ilgisiz: Emri verenin kim olduğu sanayi durumunu göstermez.",
  "D": "Doğru ama ilgisiz: Komisyonlar sanayi ile ilgili değildir."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 14 · Tip3d · düzeltme · orta
S.append(Q("Tip3d", "orta", "metin",
 "“Tekâlif-i Millîye Emirleri <u>TBMM'nin açılmasından önce</u> yayımlanmış ve ordunun ihtiyaçlarının halktan karşılanması istenmiştir.”\n\n"
 "Bu cümlede altı çizili bölümde bir bilgi hatası vardır.\n\n<b>Cümlenin doğru olması için altı çizili bölüm yerine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Kütahya-Eskişehir Savaşları'ndan sonra", "Mudanya Ateşkesi'nden sonra", "Erzurum Kongresi'nden önce", "Lozan Antlaşması'ndan sonra"], "A",
 "Emirler, Temmuz 1921'deki Kütahya-Eskişehir Savaşları'ndan sonra, Ağustos 1921'de yayımlanmıştır.",
 "TBMM 1920 · K-E Temmuz 1921 · Tekâlif Ağustos 1921 · Mudanya 1922 · Lozan 1923.",
 "Cevap A.",
 {"B": "Kronoloji: Mudanya Ekim 1922'dedir.", "C": "Kronoloji: Erzurum Kongresi 1919'dadır.", "D": "Kronoloji: Lozan 1923'tedir."},
 kalip="", beceri="hata düzeltme"))

# 15 · S1 · mektup · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıda Eylül 1921'de cephedeki bir askerin ailesine yazdığı düşünülen temsilî bir mektuptan bölüm verilmiştir.\n\n"
 "<b>Bu mektuba göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Halkın gönderdiği malzeme askerlerin moralini yükseltmiştir.", "Askerler halktan hiçbir yardım alamamıştır.",
  "Mektup savaş bittikten yıllar sonra yazılmıştır.", "Askerlerin giyim eşyası yurt dışından getirilmiştir."], "A",
 "Halkın gönderdiği malzeme askerlere hem maddi hem manevi destek olmuştur.",
 "Mektupta: 'köyümüzden gelen çorapları giydik', 'yalnız olmadığımızı biliyoruz'.",
 "Cevap A.",
 {"B": "Ters anlam: Mektupta halktan gelen malzemeden söz edilir.", "C": "Belgede yok: Mektup cepheden yazılmaktadır.",
  "D": "Ters bilgi: Çoraplar köyden gelmiştir."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("eski", ["“Anneciğim, köyümüzden gelen yün çorapları giydik, ayaklarımız artık üşümüyor. "
                        "Her kağnıyla gelen ekmeğe, çarığa bakınca yalnız olmadığımızı biliyoruz. Bütün köye selam söyle.”"], fs=36), baz="belge"))

set_yaz(K, 6, S)
