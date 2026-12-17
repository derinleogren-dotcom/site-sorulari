from arac import *
from ita826_ortak import *
S = []
# 1 K2 terazi · kolay
S.append(q("görselli", "kolay", "K2",
 "Görseldeki terazinin kefelerinde “yabancı ayrıcalıklar” ve “tam bağımsızlık” yazmaktadır; ağır basan kefe tam bağımsızlıktır.\n\n<b>Misakımillî'nin aşağıdaki kararlarından hangisi bu durumu en iyi açıklar?</b>",
 ["Halk oylaması yapılması", "Kapitülasyonların kaldırılması", "Boğazların ticarete açılması", "Azınlık haklarının düzenlenmesi"],
 ["İlgisiz karar: Halk oylaması halkın iradesiyle ilgilidir.", "Eksik ilişki: Boğazlar kararı güvenlikle ilgilidir.", "Eksik ilişki: Azınlık hakları karşılıklılıkla ilgilidir."],
 "Kapitülasyonların kaldırılmasının istenmesi, yabancı ayrıcalıkların reddedildiğini ve tam bağımsızlığın üstün tutulduğunu gösterir.", "Kapitülasyonlar → tam bağımsızlık.", cevap="B",
 g=("ust", "V05", ["Yabancı ayrıcalıklar", "Tam bağımsızlık"], [], 28), beceri="ilişkilendirme"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Aşağıda bazı anlayışlar verilmiştir:\n\nI. Millî iradenin esas alınması\nII. Bağımsızlığın vazgeçilmez sayılması\nIII. Padişahın yetkilerinin artırılması\n\n"
 "<b>Bunlardan hangileri hem Misakımillî'de hem de TBMM'nin açılışında görülür?</b>",
 ["Yalnız I", "Yalnız II", "I ve II", "I, II ve III"],
 ["Eksik değerlendirme: Bağımsızlık da ortaktır.", "Eksik değerlendirme: Millî irade de ortaktır.", "Ters bilgi: Padişahın yetkileri artırılmamıştır."],
 "Misakımillî millet temsilcilerince kabul edilmiş ve tam bağımsızlığı esas almış; TBMM de millet iradesine dayanmış ve hiçbir gücü üstünde tanımamıştır.", "I ve II.", cevap="C",
 beceri="karşılaştırma"))

# 3 K3 trakya · orta
S.append(q("görselli", "orta", "K3",
 "Haritada Trakya ve Boğazlar çevresindeki bazı yerler numaralarla gösterilmiştir (1 Gümülcine, 2 Edirne, 3 Çanakkale, 4 İstanbul).\n\n<b>Misakımillî'ye göre numaralı yerlerden hangisi millî sınırlar içinde kesin olarak yer alan yerlerden biri değildir?</b>",
 ["1", "2", "3", "4"],
 ["Doğru bilgi: Edirne millî sınırlar içindedir.", "Doğru bilgi: Çanakkale millî sınırlar içindedir.", "Doğru bilgi: İstanbul millî sınırlar içindedir."],
 "Gümülcine'nin bulunduğu Batı Trakya'nın durumunun halk oylamasıyla belirlenmesi istenmiştir; diğer yerler millî sınırlar içinde kabul edilmiştir.", "Batı Trakya → halk oylaması.", cevap="A",
 g=("ust", "V20", [], ["1", "2", "3", "4"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 bar · kolay
S.append(q("grafikli", "kolay", "K4",
 "Grafikte 1920 ilkbaharında Ankara'ya gelen bazı milletvekillerinin kullandığı yollar temsilî olarak verilmiştir.\n\n<b>Grafiğe göre demiryoluyla gelenler toplamın yüzde kaçıdır?</b>",
 ["25", "40", "50", "60"],
 ["Hesap hatası: Oran yanlış hesaplanmış.", "Hesap hatası: Kara yolu ile karıştırılmış.", "Okuma hatası: Sayı ile oran karıştırılmış."],
 "Ankara'nın demiryolu bağlantısı, milletvekillerinin şehre ulaşmasını kolaylaştırmıştır.", "60 ÷ 120 = %50.", cevap="C",
 g=("bar", "Ankara'ya gelen milletvekillerinin yolu", YOL[0], YOL[1], "kişi"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda bazı yerlerin Mondros Ateşkes Antlaşması imzalandığındaki durumu ve Misakımillî'deki kararı verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Mondros'ta Türk ordusunun elinde bulunan yerler millî sınırlar içinde sayılmıştır.", "Bütün yerler için halk oylaması öngörülmüştür.",
  "Mondros'ta elden çıkmış yerler kesin olarak millî sınırlara katılmıştır.", "Musul'un durumu halk oylamasına bırakılmıştır."],
 ["Tablo okuma hatası: Edirne ve Musul için halk oylaması yoktur.", "Tablo okuma hatası: Elden çıkmış yerler için halk oylaması öngörülmüştür.", "Tablo okuma hatası: Musul sınır içindedir."],
 "Tabloda Mondros'ta Türk ordusunun elindeki Edirne ve Musul sınır içinde sayılmış, elden çıkmış yerler için halk oylaması öngörülmüştür.", "Ordunun elindeki yerler → sınır içinde.", cevap="A",
 g=("gk", "tablo_svg", ["Yer", "Mondros'taki durumu", "Misakımillî kararı"],
    [["Edirne", "Türk ordusunun elinde", "Sınır içinde"], ["Musul", "Türk ordusunun elinde", "Sınır içinde"],
     ["Batı Trakya", "Elden çıkmış", "Halk oylaması"], ["Arap çoğunluklu yerler", "Elden çıkmış", "Halk oylaması"]], [126, 140, 122]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada ilk TBMM'nin bazı özellikleri ve açıklamaları verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-a, II-b, III-c", "I-b, II-c, III-a", "I-c, II-b, III-a", "I-b, II-a, III-c"],
 ["Karıştırılan kavram: Güçler birliği yetkilerin toplanmasıdır.", "Karıştırılan kavram: Olağanüstü yetki her konuda karar alabilmektir.", "Karıştırılan kavram: Kurucu meclis yeni devletin temelini atar."],
 "Güçler birliği yasama ve yürütmenin mecliste toplanması, olağanüstü yetki savaşta her konuda karar alabilme, kurucu meclis ise yeni devletin temellerini atmaktır.", "I-b, II-c, III-a.", cevap="B",
 g=("gk", "eslestir", [("I", "Güçler birliği"), ("II", "Olağanüstü yetki"), ("III", "Kurucu meclis")],
    [("a", "Yeni bir devletin temellerini atması"), ("b", "Yasama ve yürütmenin mecliste toplanması"), ("c", "Savaş koşullarında her konuda karar alabilmesi")], "Özellik", "Açıklama"),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 sıralama · orta
S.append(q("bağlam", "orta", "K7",
 "Aşağıda 1920 yılındaki bazı gelişmeler verilmiştir:\n\nI. Misakımillî'nin ilanı\nII. Malta sürgünü\nIII. İcra Vekilleri Heyeti'nin kurulması\nIV. Mebusan Meclisi'nin toplanması\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["I - IV - II - III", "IV - II - I - III", "IV - I - III - II", "IV - I - II - III"],
 ["Kronoloji: Misakımillî Mebusan Meclisi'nde kabul edilmiştir.", "Kronoloji: Malta sürgünü işgalden sonradır.", "Kronoloji: Hükûmet TBMM'den sonra kurulmuştur."],
 "Mebusan Meclisi Ocak 1920'de toplanmış, Misakımillî Şubat'ta ilan edilmiş, işgalden sonra Mart'ta Malta sürgünü yaşanmış, İcra Vekilleri Heyeti Mayıs 1920'de kurulmuştur.", "IV → I → II → III.", cevap="D",
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 boşluk · kolay
S.append(q("bağlam", "kolay", "K8",
 "Misakımillî ile ilk kez Türk yurdunun ---- belirlenmiş ve bu hedef Millî Mücadele boyunca korunmuştur.\n\n<b>Bu cümledeki boşluğa aşağıdakilerden hangisi getirilmelidir?</b>",
 ["sınırları", "başkenti", "anayasası", "yönetim şekli"],
 ["Kronoloji: Ankara 1923'te başkent olmuştur.", "Kronoloji: İlk anayasa 1921'dedir.", "Kronoloji: Cumhuriyet 1923'te ilan edilmiştir."],
 "Misakımillî, Türk yurdunun sınırlarını ilk kez belirleyen belgedir.", "Sınırlar.", cevap="A",
 beceri="kavram bilgisi"))

# 9 K9 D/Y venn · zor
S.append(q("görselli", "zor", "K9",
 "Şemada Misakımillî ve TBMM'nin açılışı ile ilgili bazı bilgiler verilmiştir.\n\n"
 "I. Ortak alandaki bilgi her ikisi için de doğrudur.\nII. Soldaki bilgilerin hepsi Misakımillî için doğrudur.\n"
 "III. Sağdaki bilgilerin hepsi TBMM'nin açılışı için doğrudur.\nIV. “Millî sınırları belirledi.” bilgisi ortak alana taşınabilir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - Y - Y - Y", "D - Y - D - Y", "Y - Y - D - Y"],
 ["Bilgi eksikliği: Misakımillî Ankara'da değil İstanbul'da kabul edilmiştir.", "Bilgi eksikliği: Sağdaki bilgiler doğrudur.", "Bilgi eksikliği: Ortak alandaki bilgi doğrudur."],
 "İkisi de millî iradeye dayanır (D). Misakımillî Ankara'da değil İstanbul'da kabul edilmiştir (Y). TBMM Ankara'da açılmış ve güçler birliğini getirmiştir (D). Sınırları TBMM değil Misakımillî belirlemiştir (Y).", "D, Y, D, Y.", cevap="C",
 g=("gk", "venn", "Misakımillî", "TBMM'nin açılışı", ["Ankara'da kabul edildi", "Millî sınırları belirledi"], ["Millî iradeye dayanır"], ["Ankara'da gerçekleşti", "Güçler birliğini getirdi"]),
 beceri="değerlendirme"))

# 10 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Açılışta saltanat ve halifelik kaldırılmamıştır.", "Kavram yanılgısı: Açılışta saltanat ve halifelik kaldırılmamıştır.", "Kavram yanılgısı: TBMM yürütmeyi İstanbul hükûmetine bırakmamıştır."],
 "Misakımillî Mondros'tan sonraki işgalleri tanımamıştır (D). TBMM'nin açılışında saltanat ve halifelik kaldırılmamıştır (Y). TBMM yürütme yetkisini İstanbul hükûmetine bırakmamış, kendinde tutmuştur (Y).", "D → Y → Y = 4.", cevap="D",
 g=("gk", "agac", ["Misakımillî, Mondros'tan sonra yapılan işgalleri tanımadı.", "TBMM'nin açılışında saltanat ve halifelik kaldırıldı.", "TBMM yürütme yetkisini İstanbul hükûmetine bıraktı."]),
 beceri="değerlendirme"))

# 11 Tip3d düzeltme · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3d",
 "Bir öğrenci defterine şu cümleyi yazmıştır: “Misakımillî 23 Nisan 1920'de TBMM'de kabul edilmiştir.”\n\n<b>Bu cümlenin doğru hâle gelmesi için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["Yalnızca “TBMM” yerine “Temsil Heyeti” yazılmalıdır.", "“23 Nisan 1920” yerine “28 Ocak 1920”, “TBMM” yerine “Son Osmanlı Mebusan Meclisi” yazılmalıdır.",
  "Yalnızca “23 Nisan 1920” yerine “16 Mart 1920” yazılmalıdır.", "“Misakımillî” yerine “Amasya Genelgesi” yazılmalıdır."],
 ["Yanlış düzeltme: Temsil Heyeti Misakımillî'yi kabul etmemiştir.", "Yanlış düzeltme: 16 Mart İstanbul'un işgal tarihidir.", "Yanlış düzeltme: Amasya Genelgesi 1919'dadır."],
 "Misakımillî 28 Ocak 1920'de Son Osmanlı Mebusan Meclisi'nde kabul edilmiştir; 23 Nisan 1920 TBMM'nin açılış tarihidir.", "Tarih ve meclis düzeltilmeli.", cevap="B",
 kok_tipi="düzeltme", beceri="hata düzeltme"))

# 12 K11 hipotez-kanıt · orta
S.append(q("grafikli", "orta", "K11",
 "Bir öğrenci “TBMM'nin açılması halk tarafından benimsenmiştir.” hipotezini kanıtlamak istemektedir. Grafikte TBMM'ye bağlılık bildiren sancak sayısı temsilî olarak verilmiştir.\n\n<b>Aşağıdakilerden hangisi bu hipotezi en güçlü biçimde destekler?</b>",
 ["TBMM'nin Ankara'da açılması", "Meclis binasının önüne bayrak asılması",
  "Misakımillî'nin İstanbul'da kabul edilmesi", "Grafikte TBMM'ye bağlılık bildiren sancak sayısının sürekli artması"],
 ["Zayıf kanıt: Açıldığı yer halkın desteğini göstermez.", "İlgisiz kanıt: Bayrak asılması halkın desteğini göstermez.", "İlgisiz kanıt: Misakımillî TBMM'den öncedir."],
 "TBMM'ye bağlılık bildiren sancakların sürekli artması, halkın meclisi benimsediğini gösteren somut bir kanıttır.", "Artan bağlılık → benimseme.", cevap="D",
 g=("cizgi", "TBMM'ye bağlılık bildiren sancaklar (1920)", BAGLI[0], [("Sancak", BAGLI[1], 0)], "sancak"),
 kok_tipi="hipotez", beceri="kanıt değerlendirme"))

O = [
 oy("Grafikte 1920 ilkbaharında Ankara'ya gelen bazı milletvekillerinin kullandığı yollar temsilî olarak verilmiştir.",
    [("Grafikteki toplam milletvekili sayısını yazınız.", 5, "120."),
     ("Ankara'nın ulaşım olanaklarının meclisin burada toplanmasına etkisini açıklayınız.", 10, "Demiryolu bağlantısı sayesinde milletvekilleri yurdun farklı yerlerinden Ankara'ya ulaşabilmiş, meclis kısa sürede toplanmıştır.")],
    g=("bar", "Ankara'ya gelen milletvekillerinin yolu", YOL[0], YOL[1], "kişi")),
 oy("TBMM 24 Nisan 1920'de “Meclisin üstünde bir güç yoktur.” kararını almıştır.",
    [("Bu kararla vurgulanan ilkeyi yazınız.", 5, "Ulusal egemenlik."),
     ("Bu kararın padişahın yetkileri açısından anlamını açıklayınız.", 10, "Padişahın meclis üzerinde bir yetkisi olmadığı kabul edilmiş, yönetme yetkisi millete ve temsilcilerine geçmeye başlamıştır.")]),
 oy("Misakımillî'de Kars, Ardahan, Batum ve Batı Trakya için gerekirse halk oylaması yapılabileceği belirtilmiştir.",
    [("Halk oylaması öngörülen bir başka bölgeyi yazınız.", 5, "Arap çoğunluğun yaşadığı yerler."),
     ("Halk oylaması kararının hangi anlayışı yansıttığını açıklayınız.", 10, "Bölge halkının geleceğini kendi iradesiyle belirlemesi anlayışını, yani halkın iradesine saygıyı ve egemenliğin halka ait olduğunu yansıtır.")]),
]
if __name__ == "__main__": set_kaydet("6", 11, S, O, tohum=11)
