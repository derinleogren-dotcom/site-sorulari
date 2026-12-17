from arac import *
from ita826_ortak import *
S = []
# 1 K2 işgal bant · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde İstanbul kıyısı canlandırılmıştır. İtilaf devletleri 16 Mart 1920'de İstanbul'u resmen işgal etmiştir.\n\n<b>Bu işgalin doğrudan sonuçlarından biri aşağıdakilerden hangisidir?</b>",
 ["Misakımillî'nin kabul edilmesi", "Mondros Ateşkes Antlaşması'nın imzalanması", "Son Osmanlı Mebusan Meclisi'nin dağıtılması", "Temsil Heyeti'nin kurulması"],
 ["Kronoloji: Misakımillî işgalden önce kabul edilmiştir.", "Kronoloji: Mondros 1918'de imzalanmıştır.", "Kronoloji: Temsil Heyeti 1919'da kurulmuştur."],
 "İtilaf devletleri Misakımillî'ye tepki olarak İstanbul'u resmen işgal etmiş, Mebusan Meclisi'ni basmış ve meclis çalışamaz hâle gelmiştir.", "İşgal → Mebusan dağıldı.", cevap="C",
 g=("ust", "V26", ["İstanbul, 16 Mart 1920 (temsilî)"], [], 40), beceri="neden-sonuç"))

# 2 K1 öncüllü · kolay
S.append(q("öncüllü", "kolay", "K1",
 "İtilaf devletlerinin Misakımillî'ye tepkisiyle ilgili şunlar söylenmiştir:\n\nI. İstanbul'u resmen işgal etmişlerdir.\nII. Bazı milletvekillerini ve aydınları Malta'ya sürgün etmişlerdir.\nIII. Mondros Ateşkes Antlaşması'nı imzalamışlardır.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Eksik değerlendirme: Malta sürgünü de bu tepkinin parçasıdır.", "Kronoloji: Mondros Misakımillî'den önce imzalanmıştır.", "Kronoloji: III yanlıştır."],
 "İtilaf devletleri Misakımillî'nin kabulü üzerine İstanbul'u resmen işgal etmiş, bazı milletvekillerini ve aydınları Malta'ya sürmüştür. Mondros ise 1918'de imzalanmıştır.", "I ve II.", cevap="B",
 beceri="neden-sonuç"))

# 3 K3 dört şehir · orta
S.append(q("görselli", "orta", "K3",
 "Haritada bazı yerler numaralarla gösterilmiştir (1 Erzurum, 2 Sivas, 3 Ankara, 4 İstanbul).\n\n<b>Bu yerlerle ilgili aşağıdaki ifadelerden hangisi yanlıştır?</b>",
 ["1 numaralı yerden milletvekili seçilen Mustafa Kemal, 4 numaralı yerdeki Mebusan Meclisi'ne katılmamıştır.", "3 numaralı yer Aralık 1919'dan itibaren Temsil Heyeti'nin merkezi olmuştur.",
  "4 numaralı yerde toplanan meclis Misakımillî'yi kabul etmiştir.", "2 numaralı yerde Büyük Millet Meclisi açılmıştır."],
 ["Doğru bilgi: Mustafa Kemal Erzurum milletvekili seçilmiş ancak İstanbul'a gitmemiştir.", "Doğru bilgi: Temsil Heyeti Aralık 1919'da Ankara'ya gelmiştir.", "Doğru bilgi: Misakımillî İstanbul'da kabul edilmiştir."],
 "Büyük Millet Meclisi Sivas'ta değil, 23 Nisan 1920'de Ankara'da (3) açılmıştır.", "TBMM → 3 Ankara.", cevap="D",
 g=("ust", "V19", [], ["1", "2", "3", "4"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 çizgi · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte 1920 yılında Ankara'ya ulaşan milletvekili sayısının aylara göre değişimi temsilî olarak verilmiştir.\n\n<b>Grafiğe göre Mayıs ile Temmuz arasında milletvekili sayısı kaç artmıştır?</b>",
 ["60", "100", "120", "180"],
 ["Okuma hatası: Yalnızca bir aylık artış hesaplanmış.", "Hesap hatası: Çıkarma yanlış yapılmış.", "Okuma hatası: Nisan değeri alınmış."],
 "Milletvekillerinin Ankara'ya ulaşması zaman almış; meclis zamanla güçlenmiştir.", "300 − 180 = 120.", cevap="C",
 g=("cizgi", "Ankara'ya ulaşan milletvekilleri (1920)", GELEN[0], [("Milletvekili", GELEN[1], 0)], "kişi"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda Misakımillî'nin bazı kararları verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Bazı bölgelerin geleceğinin orada yaşayan halkın oyuyla belirlenmesi istenmiştir.", "Boğazların hiçbir şartla ticarete açılmayacağı belirtilmiştir.",
  "Yabancılara tanınan ayrıcalıkların süreceği kabul edilmiştir.", "Bütün bölgelerin sınır dışında bırakılması kararlaştırılmıştır."],
 ["Tablo okuma hatası: Boğazlar güvenlik şartıyla ticarete açılacaktır.", "Tablo okuma hatası: Kapitülasyonların kaldırılması istenmiştir.", "Tablo okuma hatası: Tabloda böyle bir karar yoktur."],
 "Kars, Ardahan, Batum, Batı Trakya ve Arap çoğunluklu yerler için halk oylaması öngörülmesi, halkın iradesine saygıyı gösterir.", "Halk oylaması → halkın iradesi.", cevap="A",
 g=("gk", "tablo_svg", ["Konu", "Misakımillî kararı"],
    [["Kars, Ardahan, Batum", "Gerekirse halk oylaması yapılır."], ["Batı Trakya", "Halk oylaması yapılır."], ["Arap çoğunluklu yerler", "Halk oylaması yapılır."],
     ["Boğazlar", "Güvenlik şartıyla ticarete açılır."], ["Kapitülasyonlar", "Kaldırılmalıdır."]], [150, 238]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme 5+5 · orta
S.append(q("görselli", "orta", "K6",
 "Şemanın sol sütununda 1920 yılındaki bazı gelişmeler, sağ sütununda bunlarla ilgili bilgiler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-a, 3-b, 4-e, 5-d", "1-c, 2-b, 3-a, 4-e, 5-d", "1-c, 2-b, 3-a, 4-d, 5-e", "1-e, 2-b, 3-a, 4-c, 5-d"],
 ["Karıştırılan gelişme: İşgal ile Malta sürgünü yer değiştirmiş.", "Karıştırılan gelişme: Genelge ile TBMM'nin açılışı yer değiştirmiş.", "Karıştırılan gelişme: Misakımillî ile genelge yer değiştirmiş."],
 "Misakımillî ile millî sınırlar belirlenmiş, işgalle Mebusan Meclisi çalışamaz hâle gelmiş, bazı milletvekilleri Malta'ya sürülmüş, 19 Mart genelgesiyle Ankara'da meclis toplanacağı duyurulmuş, TBMM'nin açılışıyla yeni devletin temeli atılmıştır.", "1-c, 2-b, 3-a, 4-e, 5-d.", cevap="B",
 g=("ust", "V32", ["Misakımillî", "İstanbul'un işgali", "Malta sürgünü", "19 Mart genelgesi", "TBMM'nin açılışı",
                   "Milletvekilleri ve aydınlar adaya gönderildi.", "Mebusan Meclisi çalışamaz hâle geldi.", "Millî sınırlar belirlendi.",
                   "Yeni bir devletin temeli atıldı.", "Ankara'da meclis toplanacağı duyuruldu."], [], 28, eslestir_ek(5)),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 merdiven · kolay
S.append(q("görselli", "kolay", "K7",
 "Basamaklara Ocak–Nisan 1920 arasındaki gelişmeler oluş sırasına göre yazılmış, bir basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Amasya Genelgesi yayımlandı.", "Sivas Kongresi toplandı.", "Mustafa Kemal Ankara'da olağanüstü yetkili bir meclis toplanacağını duyurdu.", "Sevr Antlaşması imzalandı."],
 ["Kronoloji: Amasya Genelgesi 1919'dadır.", "Kronoloji: Sivas Kongresi 1919'dadır.", "Kronoloji: Sevr Ağustos 1920'dedir."],
 "İstanbul'un işgalinden (16 Mart) sonra Mustafa Kemal 19 Mart 1920'de Ankara'da olağanüstü yetkili bir meclis toplanacağını duyurmuş, TBMM 23 Nisan'da açılmıştır.", "İşgal → 19 Mart genelgesi → TBMM.", cevap="C",
 g=("ust", "V29", ["Mebusan Meclisi toplandı", "Misakımillî kabul edildi", "İstanbul işgal edildi", "?", "TBMM açıldı"], [], 32),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram 5 · orta
S.append(q("görselli", "kolay", "K8",
 "Kavram haritasının merkezine “İlk TBMM'nin özellikleri” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Padişaha bağlı olma", "Halkın seçtiği temsilcilerden oluşma", "Kuvvetler ayrılığını uygulama", "Yalnızca İstanbul'dan gelen üyelerle toplanma"],
 ["Ters bilgi: TBMM padişaha bağlı değildir.", "Ters bilgi: TBMM güçler birliğini uygulamıştır.", "Ters bilgi: Yeni seçilen üyeler de katılmıştır."],
 "İlk TBMM halkın seçtiği temsilcilerden oluşmuş, olağanüstü yetkilere sahip olmuş ve güçler birliği ilkesini uygulamıştır.", "Seçilmiş temsilciler.", cevap="B",
 g=("ust", "V35", ["Olağanüstü yetkili", "Güçler birliği", "Meclisin üstünde güç yok", "?", "Yürütme Meclis'in seçtiği kurulda", "İlk TBMM'nin özellikleri"], [], 28),
 beceri="sınıflama"))

# 9 K9 D/Y kale · zor
S.append(q("görselli", "zor", "K9",
 "Görselde Büyük Millet Meclisinin açılış gününde Ankara'da toplanan halk canlandırılmıştır.\n\n"
 "I. Meclis işgal altında olmayan bir şehirde açılmıştır.\nII. Meclisin açılışı halk tarafından sevinçle karşılanmıştır.\n"
 "III. Meclis yalnızca askerî konularda karar alabilmiştir.\nIV. Meclis seçimle gelen temsilcilerden oluşmuştur.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - D", "D - Y - Y - D", "Y - D - Y - D", "D - D - Y - D"],
 ["Ters bilgi: TBMM her alanda karar alabilmiştir.", "Bilgi eksikliği: Açılış sevinçle karşılanmıştır.", "Bilgi eksikliği: Ankara işgal altında değildi."],
 "Ankara işgal altında değildi; açılış halkça coşkuyla karşılanmıştır. TBMM yasama ve yürütme yetkilerini üstlenmiş, her alanda karar almış; üyeleri seçimle gelmiştir.", "D, D, Y, D.", cevap="D",
 g=("ust", "V23", ["Ankara, Nisan 1920 (temsilî)"], [], 40), beceri="değerlendirme"))

# 10 K10 iraksak hata · orta
S.append(q("görselli", "orta", "K10",
 "Şemada İstanbul'un 16 Mart 1920'deki resmî işgali ve bu olaya bağlanan bazı sonuçlar verilmiştir.\n\n<b>Şemadaki sonuçlardan hangisi bu olaya bağlanamaz?</b>",
 ["Misakımillî kabul edildi.", "Mebusan Meclisi dağıtıldı.", "Bazı milletvekilleri Malta'ya sürüldü.", "Hepsi bağlanabilir."],
 ["Doğru sonuç: Meclis işgalden sonra çalışamamıştır.", "Doğru sonuç: Malta sürgünü işgalle birlikte yapılmıştır.", "Eksik değerlendirme: Misakımillî işgalden önce kabul edilmiştir."],
 "Misakımillî Ocak 1920'de kabul edilmiş, işgal bu kararın sonucudur; bu nedenle Misakımillî işgalin sonucu olamaz.", "Misakımillî → işgalden önce.", cevap="A",
 g=("ust", "V17", ["İstanbul'un resmî işgali", "Mebusan Meclisi dağıtıldı.", "Bazı milletvekilleri Malta'ya sürüldü.", "Misakımillî kabul edildi."], [], 30),
 kok_tipi="hata", beceri="neden-sonuç"))

# 11 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Mebusan Meclisi Ankara'ya taşınmamıştır.", "Kavram yanılgısı: Mebusan Meclisi Ankara'ya taşınmamıştır.", "Kavram yanılgısı: TBMM'nin ilk başkanı Mustafa Kemal'dir."],
 "İstanbul 16 Mart 1920'de resmen işgal edilmiştir (D). Mebusan Meclisi Ankara'ya taşınmamış, dağıtılmıştır (Y). TBMM'nin ilk başkanı Kâzım Karabekir değil Mustafa Kemal'dir (Y).", "D → Y → Y = 4.", cevap="D",
 g=("ust", "V13", ["İstanbul 16 Mart 1920'de resmen işgal edildi.", "Mebusan Meclisi işgalden sonra Ankara'ya taşındı.", "Misakımillî Ankara'da kabul edildi.",
                   "Malta'ya sürgün edilen yoktur.", "TBMM'nin ilk başkanı Kâzım Karabekir'dir.",
                   "TBMM Sivas'ta açıldı.", "Temsil Heyeti İstanbul'a taşındı."], [], 30, agac_ek()),
 beceri="değerlendirme"))

# 12 H1 belge · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Belgede TBMM'nin açıldıktan sonra aldığı ilk kararlardan bir bölüm verilmiştir.\n\n<b>Bu belgeye göre TBMM aşağıdakilerden hangisini reddetmiştir?</b>",
 ["Bir hükûmet kurulmasını", "Meclisin yasama yetkisini kullanmasını", "Padişahın yerine bir vekil atanmasını ya da geçici bir hükûmet başkanı tanınmasını", "Millet temsilcilerinin karar almasını"],
 ["Ters yorum: Hükûmet kurmak zorunlu sayılmıştır.", "Ters yorum: Meclisin üstünde güç tanınmamıştır.", "Ters yorum: Karar yetkisi meclistedir."],
 "Kararda hükûmet kurmanın zorunlu olduğu, ancak geçici bir hükûmet başkanı tanımanın ya da padişahın yerine vekil koymanın doğru olmadığı belirtilmiştir; böylece yetki meclise verilmiştir.", "Vekil/geçici başkan reddedildi.", cevap="C",
 g=("ust", "V33", NISAN24, [], 32), kok_tipi="kaynak", beceri="kaynak yorumlama"))

# 13 K13 görüş · orta
S.append(q("görselli", "orta", "K13",
 "Görseldeki öğrenciler (soldan sağa Emre, Zeynep ve Can) Misakımillî kararlarını yorumlamaktadır.\n\n<b>Hangi öğrencinin yorumu doğrudur?</b>",
 ["Emre", "Zeynep", "Can", "Hiçbiri"],
 ["Yanlış yorum: Halk oylaması vatanın bütünlüğünden vazgeçmek değildir.", "Yanlış yorum: Boğazlar kararı İstanbul'un güvenliğini şart koşar.", "Eksik değerlendirme: Emre'nin yorumu doğrudur."],
 "Kapitülasyonların kaldırılması istenerek ekonomik ve hukuki alanda yabancı ayrıcalıkları reddedilmiş, tam bağımsızlık ilkesi vurgulanmıştır.", "Emre doğru.", cevap="A",
 g=("ust", "V11", ["Kapitülasyonların kaldırılmasının istenmesi tam bağımsızlıkla ilgilidir.", "Halk oylaması kararı vatanın bütünlüğünden vazgeçildiğini gösterir.", "Boğazlar kararı İstanbul'un güvenliğini önemsemez."], [], 30),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Görselde 19 Mart 1920'de Ankara'da bir telgrafhanede görevli canlandırılmıştır.",
    [("Mustafa Kemal'in bu tarihte yayımladığı genelgeyle ne istediğini yazınız.", 5, "Ankara'da olağanüstü yetkili bir meclis toplanmasını."),
     ("Bu genelgenin İstanbul'un işgaliyle ilişkisini açıklayınız.", 10, "İşgalle Mebusan Meclisi dağıtılmış, millet iradesini temsil edecek bir meclis kalmamıştı; genelge yeni meclisin Ankara'da toplanmasını sağlamıştır.")],
    g=("ust", "V25", ["Ankara, 19 Mart 1920 (temsilî)"], [], 40)),
 oy("Görselde masada Misakımillî sınırlarını gösteren bir harita bulunmaktadır.",
    [("Misakımillî'nin kabul edildiği meclisi yazınız.", 5, "Son Osmanlı Mebusan Meclisi."),
     ("Misakımillî'nin tam bağımsızlık ilkesiyle ilişkisini bir kararıyla açıklayınız.", 10, "Siyasi, adli ve mali gelişmeyi engelleyen sınırlamaların (kapitülasyonların) kaldırılması istenmiş, yabancı denetimi reddedilmiştir.")],
    g=("ust", "V27", ["Misakımillî sınırları, 1920 (temsilî)"], [], 40)),
 oy("Grafikte ilk TBMM'nin üyelerinin geldikleri yer temsilî olarak verilmiştir.",
    [("Yeni seçilen üyelerin İstanbul'dan gelenlerden kaç fazla olduğunu yazınız.", 5, "150."),
     ("Dağıtılan Mebusan Meclisi üyelerinin TBMM'ye katılmasının önemini açıklayınız.", 10, "Meclisin meşruluğunu ve millet iradesini temsil gücünü artırmış, İstanbul'daki millî temsilin Ankara'da sürmesini sağlamıştır.")],
    g=("bar", "TBMM üyeleri", UYE[0], UYE[1], "üye")),
 oy("Şemada TBMM'nin açılmasına yol açan nedenler verilmiş, bir kutu boş bırakılmıştır.",
    [("Boş kutuya yazılabilecek bir neden yazınız.", 5, "Mustafa Kemal'in 19 Mart 1920 genelgesi / İstanbul hükûmetinin İtilaf devletleriyle iş birliği."),
     ("TBMM'nin açılmasının ulusal egemenlik açısından önemini açıklayınız.", 10, "Millet kendi seçtiği temsilcilerle yönetime katılmış, yönetme yetkisi padişahtan millete geçmeye başlamıştır.")],
    g=("ust", "V15", ["İstanbul'un işgali", "Mebusan Meclisi'nin dağıtılması", "?", "Millet iradesini temsil edecek meclis ihtiyacı", "TBMM'nin açılması"], [], 30)),
]
if __name__ == "__main__": set_kaydet("6", 3, S, O, tohum=3)
