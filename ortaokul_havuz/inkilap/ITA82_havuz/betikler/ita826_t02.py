from arac import *
from ita826_ortak import *
S = []
# 1 K2 meclis bant · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 23 Nisan 1920'de açılan Büyük Millet Meclisinin binası canlandırılmıştır.\n\n<b>Bu meclisin başkanlığına aşağıdakilerden hangisi seçilmiştir?</b>",
 ["Rauf Bey", "Mustafa Kemal", "Kâzım Karabekir", "Ali Fuat Paşa"],
 ["Karıştırılan kişi: Rauf Bey Malta'ya sürgün edilmiştir.", "Karıştırılan kişi: Kâzım Karabekir Doğu'da komutandı.", "Karıştırılan kişi: Ali Fuat Paşa Batı Cephesi komutanıydı."],
 "Mustafa Kemal 24 Nisan 1920'de TBMM Başkanı seçilmiştir; meclis başkanı aynı zamanda hükûmetin de başkanıdır.", "Başkan → Mustafa Kemal.", cevap="B",
 g=("ust", "V22", ["Ankara, 23 Nisan 1920 (temsilî)"], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · kolay
S.append(q("öncüllü", "kolay", "K1",
 "Bir öğrenci ilk TBMM'nin özellikleriyle ilgili şunları yazmıştır:\n\nI. Olağanüstü yetkilere sahiptir.\nII. Yasama ve yürütme yetkilerini kendinde toplamıştır.\nIII. Padişaha bağlı bir danışma kuruludur.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "Yalnız II", "I ve II", "I, II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Eksik değerlendirme: I de doğrudur.", "Ters bilgi: TBMM padişaha bağlı değildir."],
 "TBMM olağanüstü yetkilerle toplanmış, yasama ve yürütme yetkilerini kendinde toplamıştır; meclisin üstünde bir güç tanınmamıştır.", "I ve II.", cevap="C",
 beceri="ayırt etme"))

# 3 K3 trakya olumsuz · orta
S.append(q("görselli", "orta", "K3",
 "Haritada Trakya ve Boğazlar çevresindeki bazı yerler numaralarla gösterilmiştir (1 Gümülcine, 2 Edirne, 3 Çanakkale, 4 İstanbul).\n\n"
 "<b>Bu yerlerle ilgili aşağıdaki ifadelerden hangisi Misakımillî kararlarına göre yanlıştır?</b>",
 ["1 numaralı yerin bulunduğu Batı Trakya'da gerekirse halk oylaması yapılabilecektir.", "3 ve 4 numaralı yerlerin güvenliği sağlanırsa Boğazlar dünya ticaretine açılabilecektir.",
  "4 numaralı yerin ve Marmara Denizi'nin güvenliği her türlü tehlikeden korunmalıdır.", "2 numaralı yer millî sınırların dışında bırakılmıştır."],
 ["Doğru bilgi: Batı Trakya için halk oylaması öngörülmüştür.", "Doğru bilgi: Boğazlar güvenlik şartıyla ticarete açılacaktır.", "Doğru bilgi: İstanbul ve Marmara'nın güvenliği esastır."],
 "Edirne, Mondros'ta ordularımızın elinde bulunan ve Türk çoğunluğun yaşadığı bir yer olduğu için millî sınırlar içindedir.", "Edirne → sınır içinde.", cevap="D",
 g=("ust", "V20", [], ["1", "2", "3", "4"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 pasta · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte ilk TBMM üyelerinin mesleklere göre dağılımı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre memurların oranı ile askerlerin oranı arasındaki fark kaç puandır?</b>",
 ["10", "15", "20", "25"],
 ["Hesap hatası: Çıkarma eksik yapılmış.", "Okuma hatası: Asker oranı memur oranı sanılmış.", "Okuma hatası: Diğer meslekler ile asker karşılaştırılmış."],
 "İlk TBMM'de farklı meslek gruplarından temsilciler bulunması, meclisin toplumun bütün kesimlerini temsil ettiğini gösterir.", "35 − 20 = 15.", cevap="B",
 g=("pasta", "İlk TBMM üyelerinin meslekleri", MESLEK), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda 1920 yılında toplanan iki meclis hakkında bilgiler verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Meclisin üstünde bir güç bulunmadığı kararı Ankara'da toplanan meclis tarafından alınmıştır.", "Misakımillî Ankara'da toplanan meclis tarafından kabul edilmiştir.",
  "Büyük Millet Meclisi, Mebusan Meclisi'nden önce toplanmıştır.", "İki meclis de aynı şehirde toplanmıştır."],
 ["Tablo okuma hatası: Misakımillî İstanbul'daki mecliste kabul edilmiştir.", "Tablo okuma hatası: Mebusan Meclisi Ocak'ta toplanmıştır.", "Tablo okuma hatası: Meclisler farklı şehirlerde toplanmıştır."],
 "Son Osmanlı Mebusan Meclisi İstanbul'da Misakımillî'yi kabul etmiş, Ankara'daki TBMM ise meclisin üstünde güç olmadığını kabul ederek ulusal egemenliği esas almıştır.", "Ankara → meclis üstün.", cevap="A",
 g=("gk", "tablo_svg", ["Meclis", "Yer ve tarih", "Önemli kararı"],
    [["Son Osmanlı Mebusan Meclisi", "İstanbul, Ocak 1920", "Misakımillî'yi kabul etti."], ["Büyük Millet Meclisi", "Ankara, Nisan 1920", "Meclisin üstünde güç olmadığını kabul etti."]], [130, 100, 158]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme · orta
S.append(q("görselli", "orta", "K6",
 "Şemada bazı ilkeler ile 1920 yılındaki gelişmeler verilmiştir.\n\n<b>İlkeler ile gelişmelerin doğru eşleştirilmesi aşağıdakilerden hangisidir?</b>",
 ["I-a, II-b, III-c", "I-c, II-a, III-b", "I-b, II-a, III-c", "I-b, II-c, III-a"],
 ["Karıştırılan ilke: Vatanın bütünlüğü sınırlarla ilgilidir.", "Karıştırılan ilke: Ulusal egemenlik seçimle ilgilidir.", "Karıştırılan ilke: Tam bağımsızlık kapitülasyonlarla ilgilidir."],
 "Millî sınırların bölünmez sayılması vatanın bütünlüğünü, kapitülasyonların reddi tam bağımsızlığı, meclis üyelerinin halkça seçilmesi ulusal egemenliği gösterir.", "I-b, II-a, III-c.", cevap="C",
 g=("gk", "eslestir", [("I", "Vatanın bütünlüğü"), ("II", "Tam bağımsızlık"), ("III", "Ulusal egemenlik")],
    [("a", "Kapitülasyonların reddedilmesi"), ("b", "Millî sınırların bölünmez sayılması"), ("c", "Meclis üyelerinin halkça seçilmesi")], "İlke", "Gelişme"),
 kok_tipi="eşleştirme", beceri="ilişkilendirme"))

# 7 K7 zaman şeridi · kolay
S.append(q("görselli", "kolay", "K7",
 "Zaman şeridinde Aralık 1919 ile Mayıs 1920 arasındaki bazı gelişmeler verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Erzurum Kongresi", "Amasya Genelgesi", "Sevr Antlaşması'nın imzalanması", "İstanbul'un resmen işgali"],
 ["Kronoloji: Erzurum Kongresi 1919 yazındadır.", "Kronoloji: Amasya Genelgesi Haziran 1919'dadır.", "Kronoloji: Sevr Ağustos 1920'dedir."],
 "Misakımillî'nin kabulünden (Ocak 1920) sonra İtilaf devletleri 16 Mart 1920'de İstanbul'u resmen işgal etmiş, ardından TBMM açılmıştır.", "Mart 1920 → İstanbul'un işgali.", cevap="D",
 g=("ust", "V16", ["Aralık 1919 · Temsil Heyeti Ankara'da", "Ocak 1920 · Misakımillî", "?", "Nisan 1920 · TBMM açıldı", "Mayıs 1920 · Hükûmet kuruldu"], [], 30),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 boşluk · kolay
S.append(q("bağlam", "kolay", "K8",
 "TBMM'nin 24 Nisan 1920'de aldığı kararlarda “Meclisin üstünde bir güç yoktur.” denilerek ---- ilkesi benimsenmiştir.\n\n<b>Bu cümledeki boşluğa aşağıdakilerden hangisi getirilmelidir?</b>",
 ["ulusal egemenlik", "laiklik", "devletçilik", "inkılapçılık"],
 ["Yanlış ilke: Laiklik din ve devlet işlerinin ayrılmasıdır.", "Yanlış ilke: Devletçilik ekonomiyle ilgilidir.", "Yanlış ilke: İnkılapçılık yeniliklerin korunmasıdır."],
 "Meclisin üstünde güç tanınmaması, yönetme yetkisinin millete ve onun temsilcilerine ait olduğunu, yani ulusal egemenliği gösterir.", "Meclis üstün → ulusal egemenlik.", cevap="A",
 beceri="kavram bilgisi"))

# 9 K9 D/Y taşınma · zor
S.append(q("görselli", "zor", "K9",
 "Görselde 1920 yılında İstanbul'da (solda) ve Ankara'da (sağda) toplanan iki meclis gösterilmiştir.\n\n"
 "I. Soldaki meclis Misakımillî'yi kabul etmiştir.\nII. Soldaki meclis İstanbul'un işgalinden sonra dağıtılmıştır.\n"
 "III. Sağdaki meclis padişahın izniyle toplanmıştır.\nIV. Sağdaki meclise soldaki meclisin hiçbir üyesi katılmamıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - Y", "D - D - D - Y", "D - Y - Y - Y", "Y - D - Y - D"],
 ["Ters bilgi: TBMM padişahın izniyle toplanmamıştır.", "Bilgi eksikliği: Mebusan Meclisi işgalden sonra dağıtılmıştır.", "Ters bilgi: Misakımillî Mebusan Meclisi'nde kabul edilmiş, dağıtılan meclisin üyeleri TBMM'ye katılmıştır."],
 "Mebusan Meclisi Misakımillî'yi kabul etmiş ve işgalden sonra dağıtılmıştır. TBMM, padişahın izniyle değil millet iradesiyle toplanmış; İstanbul'dan kaçabilen mebuslar da TBMM'ye katılmıştır.", "D, D, Y, Y.", cevap="A",
 g=("ust", "V03", ["İstanbul", "Ankara"], [], 34), beceri="değerlendirme"))

# 10 K10 kart6 · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara ilk TBMM ile ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["3", "4", "5", "6"],
 ["Doğru kart: TBMM'de güçler birliği uygulanmıştır.", "Doğru kart: Yürütme işleri Meclis'in seçtiği kurulca yapılmıştır.", "Doğru kart: Mebusan Meclisi'nden gelen üyeler TBMM'ye katılmıştır."],
 "TBMM, İtilaf devletlerinin onayıyla değil, onların İstanbul'u işgal etmesine karşı millet iradesiyle açılmıştır.", "6. kart yanlış.", cevap="D",
 g=("ust", "V31", ["TBMM 23 Nisan 1920'de açıldı.", "Mustafa Kemal TBMM Başkanı seçildi.", "TBMM'de güçler birliği ilkesi uygulandı.",
                   "Yürütme işlerini Meclis'in seçtiği bir kurul yaptı.", "Mebusan Meclisi'nden gelen üyeler de TBMM'ye katıldı.", "TBMM İtilaf devletlerinin onayıyla açıldı."], [], 28, kart_ek(6)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: TBMM'nin açılmasıyla saltanat kaldırılmamıştır.", "Kavram yanılgısı: TBMM'nin açılmasıyla saltanat kaldırılmamıştır.", "Kavram yanılgısı: Batı Trakya için halk oylaması öngörülmüştür."],
 "Misakımillî'de Boğazların ticarete açılması İstanbul'un güvenliği şartına bağlanmıştır (D). Saltanat 1922'de kaldırılmıştır (Y). Batı Trakya için halk oylaması öngörülmüştür (D).", "D → Y → D = 3.", cevap="C",
 g=("gk", "agac", ["Misakımillî'de Boğazların ticarete açılması İstanbul'un güvenliği şartına bağlandı.", "TBMM'nin açılmasıyla saltanat kaldırıldı.", "Misakımillî'de Batı Trakya için halk oylaması öngörüldü."]),
 beceri="değerlendirme"))

# 12 H1 belge · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Belgede Mustafa Kemal'in İstanbul'un işgalinden sonra yayımladığı genelgeden bir bölüm verilmiştir.\n\n<b>Bu belgeden aşağıdakilerden hangisi çıkarılabilir?</b>",
 ["İstanbul'daki meclisin çalışmalarını sürdüreceği", "Ankara'da toplanacak meclisin olağanüstü yetkilere sahip olacağı",
  "Yeni meclise yalnızca ordu temsilcilerinin katılacağı", "Meclisin padişahın çağrısıyla toplanacağı"],
 ["Ters yorum: Mebusan Meclisi dağıtılmıştır.", "Dayanaksız yorum: Belgede bütün millet temsilcilerinden söz edilir.", "Dayanaksız yorum: Belgede padişahtan söz edilmez."],
 "Genelgede İstanbul'un işgali üzerine millet temsilcilerinin olağanüstü yetkilerle Ankara'da toplanacak meclise katılması istenmiştir.", "Olağanüstü yetkili meclis.", cevap="B",
 g=("ust", "V33", MART19, [], 32), kok_tipi="kaynak", beceri="kaynak yorumlama"))

# 13 K13 görüş · orta
S.append(q("görselli", "orta", "K13",
 "Görseldeki öğrenciler (soldan sağa Elif, Ali ve Defne) Misakımillî hakkında konuşmaktadır.\n\n<b>Hangi öğrencinin söylediği doğrudur?</b>",
 ["Elif", "Ali", "Defne", "Hiçbiri"],
 ["Yanlış görüş: Misakımillî İstanbul'da kabul edilmiştir.", "Yanlış görüş: Misakımillî manda ve himayeyi reddeder.", "Eksik değerlendirme: Elif'in söylediği doğrudur."],
 "Misakımillî ile Türk yurdunun sınırları ilk kez belirlenmiş, vatanın bütünlüğü ilkesi açıkça ortaya konmuştur.", "Elif doğru.", cevap="A",
 g=("ust", "V34", ["Misakımillî ile millî sınırlar ilk kez belirlendi.", "Misakımillî Ankara'da kabul edildi.", "Misakımillî'de manda kabul edildi."], [], 32),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Görseldeki terazinin kefelerinde “tek kişinin iradesi” ve “millet iradesi” yazmaktadır; ağır basan kefe millet iradesidir.",
    [("TBMM'nin hangi kefeyi esas aldığını yazınız.", 5, "Millet iradesi."),
     ("TBMM'nin bu tercihini 24 Nisan 1920 kararlarından bir örnekle açıklayınız.", 10, "“Meclisin üstünde bir güç yoktur.” kararıyla yönetme yetkisi milletin temsilcilerine verilmiş, ulusal egemenlik esas alınmıştır.")],
    g=("ust", "V05", ["Tek kişinin iradesi", "Millet iradesi"], [], 30)),
 oy("Haritada güneydeki bazı yerler numaralarla gösterilmiştir (1 Hatay, 2 Halep, 3 Antep, 4 Musul).",
    [("Misakımillî'ye göre millî sınırlar içinde kalan iki yeri yazınız.", 5, "Hatay, Antep, Musul (ikisi)."),
     ("Misakımillî'de Arap çoğunluğun yaşadığı yerlerle ilgili kararı açıklayınız.", 10, "Bu yerlerin geleceği halkın serbestçe vereceği oyla belirlenecektir; bu karar halkın iradesine saygıyı gösterir.")],
    g=("ust", "V21", [], ["1", "2", "3", "4"], 44)),
 oy("Belgede Misakımillî'nin ilk maddesi verilmiştir.",
    [("Maddede vurgulanan esası yazınız.", 5, "Vatanın bütünlüğü."),
     ("Bu maddenin İtilaf devletlerinin paylaşma planlarına karşı anlamını açıklayınız.", 10, "Türk ve Müslüman çoğunluğun yaşadığı yerlerin bölünemeyeceği ilan edilerek işgal ve paylaşma planları reddedilmiş, millî sınırlar dünyaya duyurulmuştur.")],
    g=("ust", "V07", MISAK1, [], 32)),
 oy("Grafikte ilk TBMM üyelerinin mesleklere göre dağılımı temsilî olarak verilmiştir.",
    [("Grafikte oranı en yüksek meslek grubunu yazınız.", 5, "Memur."),
     ("Mecliste farklı meslek gruplarının bulunmasının önemini açıklayınız.", 10, "Meclis toplumun farklı kesimlerini temsil etmiş, alınan kararlar bütün milletin iradesini yansıtmıştır.")],
    g=("pasta", "İlk TBMM üyelerinin meslekleri", MESLEK)),
]
if __name__ == "__main__": set_kaydet("6", 2, S, O, tohum=2)
