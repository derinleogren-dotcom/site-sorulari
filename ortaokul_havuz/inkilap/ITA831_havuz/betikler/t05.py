import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA83_ortak")
from ita83 import *
K = "İTA.8.3.1"; S = []
DOGU = (39.5, 38.8, 46.0, 42.0); GUNEY = (33.8, 35.6, 40.2, 38.4); SK = (42.59, 40.33)

# 1 · K2 · sahne (antlaşma masası) · orta
S.append(Q("K2", "orta", "resim",
 "Yukarıdaki görselde bir antlaşma masasında bir araya gelen iki heyet canlandırılmıştır.\n\n"
 "<b>Görselde canlandırılan antlaşmanın TBMM açısından taşıdığı en önemli anlam aşağıdakilerden hangisidir?</b>",
 ["TBMM'nin bir devlet tarafından muhatap alınarak uluslararası alanda ilk kez antlaşma imzalaması", "TBMM'nin İtilaf devletleriyle olan bütün sorunlarını çözmesi",
  "Saltanatın kaldırılarak yeni bir devletin ilan edilmesi", "Batı Cephesi'ndeki savaşın sona ermesi"], "A",
 "Gümrü Antlaşması, TBMM'nin uluslararası alanda imzaladığı ilk antlaşmadır; TBMM bir devlet tarafından muhatap alınmıştır.",
 "Görseldeki etiketler: TBMM heyeti, Ermenistan heyeti, Aralık 1920. Bu Gümrü Antlaşması'dır.", "Cevap A.",
 {"B": "Aşırı genelleme: Ermenistan İtilaf devleti değildir; diğer sorunlar sürmüştür.", "C": "Dönem hatası: Saltanat 1922'de kaldırılmıştır.",
  "D": "Karıştırılan cephe: Batı'da savaş 1922'ye kadar sürmüştür."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=sahne("ITA.8.3.1", "gumru_masa", yazilar=[((210, 190, 430, 90), "TBMM heyeti", 40), ((960, 190, 430, 90), "Ermenistan heyeti", 40), ((600, 40, 400, 80), "Aralık 1920", 40)]),
 baz="ITA831_V05"))

# 2 · K4 · hesaplama · orta
S.append(Q("K4", "orta", "metin",
 "Türk ordusu Kars'ı 30 Ekim 1920'de aldı. Gümrü Antlaşması Aralık 1920'de imzalandı, ancak Ermenistan'da yönetimin değişmesi üzerine uygulanamadı. "
 "Türkiye'nin doğu sınırı, Kars'ın alınmasından yaklaşık bir yıl sonra Kafkas cumhuriyetleriyle imzalanan bir antlaşmayla kesinleşti.\n\n"
 "<b>Buna göre doğu sınırını kesinleştiren antlaşma ve imzalandığı yıl aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["Kars Antlaşması · 1921", "Gümrü Antlaşması · 1920", "Moskova Antlaşması · 1920", "Ankara Antlaşması · 1922"], "A",
 "Doğu sınırı 13 Ekim 1921'de imzalanan Kars Antlaşması ile kesinleşmiştir.",
 "Ekim 1920 + yaklaşık 1 yıl = Ekim 1921. Kafkas cumhuriyetleriyle imzalanan antlaşma: Kars.", "Cevap A.",
 {"B": "Metinle çelişir: Gümrü uygulanamamıştır.", "C": "Karıştırılan antlaşma: Moskova Antlaşması Sovyet Rusya ile 1921'de imzalanmıştır.",
  "D": "Karıştırılan antlaşma: Ankara Antlaşması Fransa ile 1921'de imzalanmıştır."},
 kalip="metin", beceri="hesaplama"))

# 3 · K1 · öncüllü · zor
S.append(Q("K1", "zor", "metin",
 "Doğu Cephesi'ndeki başarı TBMM'de büyük sevinçle karşılandı. Meclis kürsüsüne çıkan milletvekilleri, bu zaferin Anadolu'nun her köşesine umut verdiğini söyledi. "
 "Doğu'dan gelen silah ve cephane Batı'ya sevk edildi. İtilaf devletleri ise TBMM'nin yalnızca bir “isyancı grup” olmadığını görmeye başladı.\n\n"
 "Bu bilgilere göre Doğu Cephesi'ndeki başarının,\nI. Halkın Millî Mücadele'ye inancını artırma\nII. Batı Cephesi'ni maddi olarak destekleme\n"
 "III. TBMM'nin dış dünyadaki saygınlığını artırma\n\n<b>sonuçlarından hangilerini doğurduğu söylenebilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D",
 "Doğu'daki başarı moral, maddi destek ve uluslararası saygınlık bakımından TBMM'yi güçlendirmiştir.",
 "I: 'umut verdiğini'. II: silah ve cephane Batı'ya. III: 'isyancı grup olmadığını görmeye başladı'.", "Cevap D.",
 {"A": "Eksik okuma: Silah sevkiyatı ve İtilaf'ın bakışı atlanmış.", "B": "Eksik okuma: İtilaf devletlerinin değişen bakışı III'ü destekler.",
  "C": "Eksik okuma: Milletvekillerinin sözleri I'i destekler."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 4 · K6 · eşleştirme 4x4 · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıdaki şemada Millî Mücadele Dönemi'nde imzalanan bazı antlaşmalar ile bu antlaşmaların imzalandığı devletler karışık olarak verilmiştir.\n\n"
 "<b>Antlaşmalar ve devletler doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["1-b, 2-d, 3-a, 4-c", "1-d, 2-b, 3-a, 4-c", "1-b, 2-d, 3-c, 4-a", "1-a, 2-b, 3-c, 4-d"], "A",
 "Gümrü: Ermenistan · Ankara: Fransa · Moskova: Sovyet Rusya · Kars: Kafkas cumhuriyetleri.",
 "1 Gümrü → b · 2 Ankara → d · 3 Moskova → a · 4 Kars → c.", "Cevap A.",
 {"B": "Karıştırılan antlaşma: Gümrü ile Ankara'nın devletleri yer değiştirmiş.", "C": "Karıştırılan antlaşma: Moskova ile Kars yer değiştirmiş.",
  "D": "Eşleştirme yapılmadan sıra korunmuş."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Gümrü Antlaşması", "Ankara Antlaşması", "Moskova Antlaşması", "Kars Antlaşması"], ["Sovyet Rusya", "Ermenistan", "Kafkas cumhuriyetleri", "Fransa"]),
 baz="ITA831_V14"))

# 5 · K7 · kartlar (5 kart) · kolay
S.append(Q("K7", "kolay", "şema",
 "Yukarıdaki kartlarda Güney Cephesi'ndeki gelişmeler karışık sırayla verilmiştir.\n\n<b>Kartlardaki gelişmelerden en eski ve en yeni olanlar hangileridir?</b>",
 ["En eski: III · En yeni: II", "En eski: I · En yeni: V", "En eski: III · En yeni: IV", "En eski: V · En yeni: II"], "A",
 "İngiliz işgali (1918-19) en eski; Ankara Antlaşması (Ekim 1921) en yenidir.",
 "I Maraş'ın kurtuluşu (Şubat 1920) · II Ankara Antlaşması (Ekim 1921) · III İngiliz işgali (1918-19) · IV Antep'in teslim olması (Şubat 1921) · V Fransızların bölgeye gelmesi (1919 sonu).",
 "En eski III, en yeni II. Cevap A.",
 {"B": "Kronoloji: Maraş'ın kurtuluşundan önce İngiliz işgali ve Fransızların gelişi vardır.", "C": "Kronoloji: Antep'in teslim olması Ankara Antlaşması'ndan öncedir.",
  "D": "Kronoloji: Fransızlar bölgeye İngilizlerden sonra gelmiştir."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=kartlar(["Maraş halkı Fransızları şehirden çıkardı.", "Fransa ile Ankara Antlaşması imzalandı.", "İngilizler Antep, Maraş ve Urfa'yı işgal etti.",
                 "Antep, açlık nedeniyle teslim olmak zorunda kaldı.", "Fransızlar, İngilizlerin yerine bölgeye yerleşti."]), baz="ITA831_V12"))

# 6 · K8 · kavram haritası · orta
S.append(Q("K8", "orta", "şema",
 "Yukarıdaki kavram haritasında Güney Cephesi'nin özellikleri verilmiş, bir dal boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Maraş, Antep ve Urfa'da halk şehir savunmaları yaptı.", "Kâzım Karabekir komutasındaki kolordu savaştı.",
  "Cephe, Gümrü Antlaşması ile kapandı.", "Mücadele Yunan ordusuna karşı yapıldı."], "A",
 "Güney Cephesi'nde Maraş, Antep ve Urfa'da halk şehir savunmaları yapmıştır.",
 "Dallar: Fransız ve Ermeni birliklerine karşı · düzenli ordu yerine Kuvayımilliye · Ankara Antlaşması ile kapandı · boş.", "Cevap A.",
 {"B": "Karıştırılan cephe: Kâzım Karabekir Doğu Cephesi'nde savaşmıştır.", "C": "Karıştırılan antlaşma: Gümrü Doğu Cephesi'ni kapatmıştır.",
  "D": "Karıştırılan cephe: Yunan ordusuna karşı Batı'da savaşılmıştır."},
 kalip="görselli", beceri="kavram ilişkilendirme",
 gorsel=kavram("Güney Cephesi", ["Fransız ve Ermeni birliklerine karşı mücadele", "Düzenli ordu yerine Kuvayımilliye", "Ankara Antlaşması ile kapandı", "?"]),
 baz="ITA831_V16"))

# 7 · K9 · D/Y · orta
S.append(Q("K9", "orta", "metin",
 "• Kahramanmaraş'a 'Kahraman' unvanı Millî Mücadele yıllarında TBMM tarafından verilmiştir.\n"
 "• Gaziantep'e 'Gazi' unvanı 1921'de TBMM tarafından verilmiştir.\n"
 "• Şanlıurfa'ya 'Şanlı' unvanı Cumhuriyet döneminde verilmiştir.\n\n"
 "<b>Yukarıdaki yargılar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["Y - D - D", "D - D - D", "D - Y - D", "Y - D - Y"], "A",
 "Maraş'a 'Kahraman' unvanı 1973'te, Antep'e 'Gazi' unvanı 1921'de, Urfa'ya 'Şanlı' unvanı 1984'te verilmiştir.",
 "1 Y (1973) · 2 D · 3 D (1984).", "Cevap A.",
 {"B": "Tarih hatası: Kahraman unvanı Millî Mücadele yıllarında değil, 1973'te verilmiştir.", "C": "Tarih hatası: Gazi unvanının 1921'de verildiği doğrudur.",
  "D": "Tarih hatası: Şanlı unvanı 1984'te, yani Cumhuriyet döneminde verilmiştir."},
 kalip="metin", beceri="doğru-yanlış", sira_sabit=True))

# 8 · K10 · tablo hata · kolay
S.append(Q("K10", "kolay", "şema",
 "Bir öğrenci, Doğu ve Güney cephelerinde öne çıkan kişileri yukarıdaki tabloya yazmış, ancak bir satırda hata yapmıştır.\n\n<b>Hangi satırdaki bilgi hatalıdır?</b>",
 ["1", "2", "3", "4"], "C",
 "Şahin Bey Antep'te savaşmıştır; Urfa direnişinin önderi Ali Saip Bey'dir.",
 "1 Doğu · Kâzım Karabekir (doğru) · 2 Maraş · Sütçü İmam (doğru) · 3 Urfa · Şahin Bey (hatalı) · 4 Antep · Şehit Kâmil (doğru).", "Cevap C.",
 {"A": "Doğru satır: Doğu Cephesi komutanı Kâzım Karabekir'dir.", "B": "Doğru satır: Sütçü İmam Maraş'ta direnişin simgesidir.",
  "D": "Doğru satır: Çocuk kahraman Kâmil Antep'te şehit düşmüştür."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=tablo(["No", "Yer", "Öne çıkan kişi"], [["1", "Doğu Cephesi", "Kâzım Karabekir"], ["2", "Maraş", "Sütçü İmam"], ["3", "Urfa", "Şahin Bey"], ["4", "Antep", "Şehit Kâmil"]]),
 baz="ITA831_V10"))

# 9 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"], "B",
 "Doğu harekâtı Sevr'in Ermeni hükümlerine karşı yapılmıştır; Ermenistan Gümrü ile Sevr'den vazgeçmiştir; Gümrü sonrası Doğu'daki birliklerin bir kısmı Batı'ya kaydırılmıştır.",
 "Kök 'Doğu harekâtı, Sevr'in Ermenistan ile ilgili hükümlerine karşı yapıldı.' D → sol kutu 'Doğu'daki birlikler Gümrü'den sonra Batı'ya kaydırıldı.' D → a kutusu 'Ermenistan, Gümrü ile Sevr'den vazgeçmedi.' Y → 2.",
 "2 numaralı çıkış. Cevap B.",
 {"A": "Hatalı değerlendirme: Ermenistan'ın Sevr'den vazgeçmediği sanılmış.", "C": "Hatalı değerlendirme: Birliklerin Batı'ya kaydırıldığı yargısı yanlış sayılmış.",
  "D": "Hatalı değerlendirme: Birliklerin Batı'ya kaydırılması yanlış sayılmış, b kutusu da yanlış değerlendirilmiş."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Doğu harekâtı, Sevr'in Ermenistan ile ilgili hükümlerine karşı yapıldı.", ["Doğu'daki birliklerin bir kısmı Gümrü'den sonra Batı'ya kaydırıldı.", "Doğu'da Fransızlarla savaşıldı."],
             ["Ermenistan, Gümrü ile Sevr'den vazgeçmedi.", "Kars, Gümrü'den sonra alındı.", "Doğu Cephesi Kuvayımilliye ile kazanıldı.", "Gümrü TBMM'nin ilk antlaşmasıdır."]),
 baz="ITA831_V13"))

# 10 · K13 · diyalog (dede-torun) · kolay
S.append(Q("K13", "kolay", "şema",
 "Yukarıdaki görselde Gaziantepli bir dede ile torunu arasında geçen konuşma verilmiştir.\n\n<b>Dedenin anlattıklarından hareketle torunun ulaşabileceği en doğru sonuç aşağıdakilerden hangisidir?</b>",
 ["Antep savunması halkın büyük fedakârlıklarıyla sürdürülmüştür.", "Antep'teki savaş Gümrü Antlaşması ile sona ermiştir.",
  "Antep'te düzenli ordu birlikleri Fransızlara karşı savaşmıştır.", "Antep halkı kısa sürede Fransızları şehirden çıkarmıştır."], "A",
 "Antep halkı aylarca süren kuşatma boyunca açlık ve yokluğa rağmen direnmiştir.",
 "Dede: 'Büyük dedemler aylarca aç kalmış ama teslim olmamış.' Torun: 'Peki ya kadınlar?' Dede: 'Onlar da cepheye ekmek ve cephane taşımış.'", "Cevap A.",
 {"B": "Karıştırılan antlaşma: Gümrü Doğu Cephesi'ne aittir.", "C": "Ters bilgi: Antep'i halk savunmuştur.",
  "D": "Ters bilgi: Antep savunması yaklaşık 10 ay sürmüştür."},
 kalip="görselli", beceri="çıkarım",
 gorsel=ogrenciler(["dede", "ece"], ["Büyük dedemler aylarca aç kalmış ama teslim olmamış. Kadınlar da cepheye ekmek ve cephane taşımış.",
                                    "Demek ki şehrimizin 'Gazi' unvanı boşuna değil!"]), baz="ITA831_V11"))

# 11 · Tip3c · harita (yardım yolu) · zor
S.append(Q("Tip3c", "zor", "şema",
 "Yukarıdaki haritada, 1921 yılında Kafkasya'dan Ankara'ya ulaşan bir ikmal yolu okla gösterilmiştir (K: Kars, A: Ankara). Bir öğrenci haritayı inceleyerek "
 "“Doğu Cephesi'ndeki başarı, Batı Cephesi'ndeki ordunun silah ihtiyacının karşılanmasına katkı sağlamıştır.” sonucuna varmıştır.\n\n"
 "<b>Öğrencinin bu sonuca ulaşabilmesi için haritaya ek olarak aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["Sovyet Rusya'nın gönderdiği silah ve cephanenin bu yolla Anadolu'ya ulaştığını", "Doğu Cephesi komutanının Kâzım Karabekir olduğunu",
  "Ermenistan'ın Gümrü Antlaşması'nda Sevr'i geçersiz saydığını", "Kars'ın 1920 yılının Ekim ayında alındığını"], "A",
 "Doğu'nun güvenliği Sovyet yardımlarının kara yoluyla Anadolu'ya ulaşmasını sağlamıştır.",
 "Harita yalnız yolu gösterir. Yoldan ne taşındığı bilinmeden 'silah ihtiyacı' sonucuna ulaşılamaz.", "Cevap A.",
 {"B": "Doğru ama bağ kurmuyor: Komutan bilgisi silah yardımıyla ilgili değildir.", "C": "Doğru ama yetersiz: Sevr'in geçersizliği ikmali açıklamaz.",
  "D": "Doğru ama yetersiz: Tarih bilgisi taşınan malzemeyi göstermez."},
 kalip="görselli", beceri="ek bilgi belirleme",
 gorsel=harita((31.5, 37.0, 46.5, 42.8), [("A", SEHIR["Ankara"], "Ankara"), ("K", SEHIR["Kars"], "Kars")],
               oklar=[([SEHIR["Kars"], SEHIR["Erzurum"], SEHIR["Sivas"], SEHIR["Kayseri"], SEHIR["Ankara"]], "#2f6496", False)],
               yazilar=[("Karadeniz", (36.0, 42.3), 40)]), baz="harita:ikmal"))

# 12 · Tip3d · uzun şıklı · zor
S.append(Q("Tip3d", "zor", "metin",
 "Can, Doğu Cephesi ile ilgili şu paragrafı yazmıştır: “Sevr Antlaşması'ndan sonra Doğu Anadolu'da Ermeni saldırıları arttı. <u>Bunun üzerine bölge halkı kendi "
 "kurduğu Kuvayımilliye birlikleriyle Ermenilere karşı koydu ve Kars'ı geri aldı.</u> Aralık 1920'de imzalanan Gümrü Antlaşması ile Doğu Cephesi kapandı.” "
 "Öğretmen altı çizili cümlelerin hatalı olduğunu söylemiştir.\n\n<b>Altı çizili bölüm aşağıdakilerden hangisiyle değiştirilirse paragraf doğru olur?</b>",
 ["Bunun üzerine TBMM'nin kararıyla Kâzım Karabekir komutasındaki düzenli ordu birlikleri harekete geçti ve Kars'ı aldı.",
  "Bunun üzerine Fransız ve Ermeni birlikleri birleşerek Kars'ı ele geçirdi ve bölgeyi Fransız yönetimine bağladı.",
  "Bunun üzerine İstanbul Hükûmeti, Ermenistan ile barış yaparak Kars'ı Ermenistan'a bıraktı.",
  "Bunun üzerine Sovyet Rusya birlikleri Ermenistan'a girerek Kars'ı Türkiye'ye teslim etti."], "A",
 "Doğu Cephesi'nde mücadeleyi Kâzım Karabekir komutasındaki düzenli ordu birlikleri yürütmüş, Kars'ı Ekim 1920'de almıştır.",
 "Hata: Doğu'da Kuvayımilliye değil düzenli ordu savaşmıştır.", "Cevap A.",
 {"B": "Karıştırılan cephe: Fransızlar Güney'deydi.", "C": "Ters bilgi: Gümrü'yü TBMM imzalamış, Kars Türkiye'de kalmıştır.",
  "D": "Uydurma ilişki: Kars'ı Türk ordusu almıştır."},
 kalip="bağlam + uzun şıklı", beceri="hata düzeltme", baglam=True, uzun=True))

# 13 · S1 · belge (temsilî rapor) · orta
S.append(Q("S1", "orta", "belge",
 "Aşağıda, 1920 yılında Güney'deki bir Fransız subayının üstlerine yazdığı varsayılan temsilî bir rapordan bölüm verilmiştir:\n\n"
 "“Karşımızda düzenli bir Türk ordusu bulunmuyor. Fakat her köy bir karakol, her ev bir siper gibi. Yollarımız kesiliyor, erzak kafilelerimiz baskına uğruyor. "
 "Kadınlar bile cephaneyi sırtında taşıyor. Bu şartlarda şehirleri uzun süre elde tutmamız çok zordur.”\n\n"
 "<b>Bu rapordan Güney Cephesi ile ilgili aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Halkın topyekûn direnişi, işgalcilerin bölgede tutunmasını zorlaştırmıştır.", "Fransızlar bölgeye İngilizlerden önce gelmiştir.",
  "Güney Cephesi Ankara Antlaşması ile kapanmıştır.", "Fransızlar bölgede Ermeni birliklerinden yararlanmamıştır."], "A",
 "Güney'de halkın her kesimiyle verdiği direniş Fransızları yıpratmıştır.",
 "Rapor: düzenli ordu yok, her köy karakol, kadınlar cephane taşıyor, şehirleri tutmak zor.", "Cevap A.",
 {"B": "Raporda yok ve yanlış: Fransızlar İngilizlerden sonra gelmiştir.", "C": "Doğru ama raporda yok: Antlaşma 1921'dedir.",
  "D": "Raporda yok: Raporda Ermeni birliklerinden söz edilmez; gerçekte Fransızlar bu birliklerden yararlanmıştır."},
 kalip="bağlam", beceri="belge yorumlama", baglam=True))

# 14 · S2 · analoji · zor
S.append(Q("S2", "zor", "metin",
 "Üç arkadaş, bir yarışmada ortak hareket edip ödülü paylaşmak için anlaşmıştır. Yarışma sürerken arkadaşlardan biri, rakip takımla ayrı bir anlaşma yaparak "
 "gruptan ayrılmıştır. Bu durum geride kalan iki arkadaşın gücünü azaltmıştır.\n\n<b>Bu durum Millî Mücadele Dönemi'ndeki hangi gelişmenin sonucuna benzemektedir?</b>",
 ["Fransa'nın TBMM ile Ankara Antlaşması'nı imzalamasıyla İtilaf devletleri arasındaki birliğin bozulması",
  "Ermenistan'ın Gümrü Antlaşması ile Sevr'i geçersiz saymasıyla Doğu Cephesi'nin kapanması",
  "İngilizlerin güneydeki şehirleri Fransızlara bırakarak bölgeden çekilmesi",
  "Güney'de halkın Kuvayımilliye birlikleri kurarak işgalcilere direnmesi"], "A",
 "Fransa'nın TBMM ile ayrı antlaşma yapması İtilaf cephesini zayıflatmıştır.",
 "Üç arkadaş ↔ İtilaf devletleri; rakiple ayrı anlaşma ↔ Ankara Antlaşması.", "Cevap A.",
 {"B": "Benzerlik eksik: Ermenistan bir ittifak grubunun üyesi değildir.", "C": "Benzerlik yok: İngiltere ile Fransa kendi aralarında anlaşmıştır, rakiple değil.",
  "D": "Benzerlik yok: Halkın örgütlenmesi ittifaktan ayrılma değildir."},
 kalip="bağlam + uzun şıklı", beceri="analoji", baglam=True, uzun=True))

# 15 · Tip3k · grafik (anket) · kolay
S.append(Q("Tip3k", "kolay", "grafik",
 "Bir öğretmen, 30 öğrencili sınıfına “Unvanını neden aldığını bildiğiniz şehirleri işaretleyin.” diye sormuş ve sonuçları yukarıdaki grafikte göstermiştir.\n\n"
 "<b>Öğretmen bu sonuçlara göre bir sonraki derste hangi şehrin Millî Mücadele'deki direnişine daha çok yer vermelidir?</b>",
 ["Şanlıurfa", "Gaziantep", "Kahramanmaraş", "Hatay"], "A",
 "Veriye dayalı karar: En az bilinen konuya öncelik verilir.",
 "Gaziantep 24, Kahramanmaraş 18, Şanlıurfa 9 öğrenci. En az bilinen Şanlıurfa.", "Cevap A.",
 {"B": "Ters okuma: Gaziantep en çok bilinen şehirdir.", "C": "Ters okuma: Kahramanmaraş ortada kalmaktadır.",
  "D": "Grafikte yok: Hatay ankette yer almamaktadır."},
 kalip="grafikli", beceri="veriye dayalı karar",
 gorsel=cubuk(["Gaziantep", "Kahramanmaraş", "Şanlıurfa"], [24, 18, 9], "Öğrenci sayısı", baslik="Unvanının nedeni bilinen şehirler", ylim=(0, 30)),
 baz="grafik", cizim=dict(tur="sütun grafiği", tarif="24-18-9", sizdirma="Yok", durum="cizildi", cizen="matplotlib")))

set_yaz(K, 5, S)
