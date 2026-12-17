from arac import *
from ita826_ortak import *
S = []
# 1 K2 gazete · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 24 Nisan 1920 tarihli Hâkimiyet-i Milliye gazetesi canlandırılmıştır.\n\n<b>Gazetenin bu sayısında TBMM'nin aldığı aşağıdaki kararlardan hangisi duyurulmuş olabilir?</b>",
 ["Meclisin üstünde bir güç bulunmadığı", "Saltanatın kaldırıldığı", "Cumhuriyetin ilan edildiği", "Halifeliğin kaldırıldığı"],
 ["Kronoloji: Saltanat 1922'de kaldırılmıştır.", "Kronoloji: Cumhuriyet 1923'te ilan edilmiştir.", "Kronoloji: Halifelik 1924'te kaldırılmıştır."],
 "TBMM 24 Nisan 1920'de meclisin üstünde bir güç bulunmadığını kabul etmiştir; diğer gelişmeler daha sonraki yıllardadır.", "24 Nisan → meclis üstün.", cevap="A",
 g=("ust", "V24", ["Hâkimiyet-i Milliye, 24 Nisan 1920 (temsilî)"], [], 40), beceri="kronoloji"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Mustafa Kemal'in 19 Mart 1920 genelgesiyle ilgili şunlar söylenmiştir:\n\nI. Yeni meclis için seçim yapılması istenmiştir.\nII. İstanbul'dan ayrılabilen Mebusan Meclisi üyelerinin de yeni meclise katılabileceği belirtilmiştir.\nIII. Yeni meclisin İstanbul'da toplanacağı duyurulmuştur.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "Yalnız II", "I ve II", "I, II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Eksik değerlendirme: I de doğrudur.", "Ters bilgi: Meclis Ankara'da toplanacaktır."],
 "Genelgede Ankara'da toplanacak olağanüstü yetkili meclis için seçim yapılması istenmiş, İstanbul'dan ayrılabilen Mebusan Meclisi üyelerinin de katılabileceği belirtilmiştir.", "I ve II.", cevap="C",
 beceri="ayırt etme"))

# 3 K3 dört şehir · orta
S.append(q("görselli", "orta", "K3",
 "Haritada bazı yerler numaralarla gösterilmiştir (1 Erzurum, 2 Sivas, 3 Ankara, 4 İstanbul).\n\n<b>Bu yerlerle ilgili aşağıdaki ifadelerden hangisi yanlıştır?</b>",
 ["1 ve 2 numaralı yerlerde 1919'da kongreler toplanmıştır.", "3 numaralı yer 1920'de Millî Mücadele'nin yönetim merkezi olmuştur.",
  "4 numaralı yer 1920'de İtilaf devletlerince resmen işgal edilmiştir.", "Misakımillî 2 numaralı yerde toplanan bir mecliste kabul edilmiştir."],
 ["Doğru bilgi: Erzurum ve Sivas'ta kongreler toplanmıştır.", "Doğru bilgi: Ankara yönetim merkezi olmuştur.", "Doğru bilgi: İstanbul 16 Mart 1920'de işgal edilmiştir."],
 "Misakımillî Sivas'ta değil, İstanbul'da (4) toplanan Son Osmanlı Mebusan Meclisi'nde kabul edilmiştir.", "Misakımillî → 4 İstanbul.", cevap="D",
 g=("ust", "V19", [], ["1", "2", "3", "4"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 bar · kolay
S.append(q("grafikli", "kolay", "K4",
 "Grafikte ilk TBMM'ye bazı bölgelerden katılan milletvekili sayıları temsilî olarak verilmiştir.\n\n<b>Grafiğe göre İç Anadolu'dan katılanlar Batı'dan katılanlardan kaç fazladır?</b>",
 ["20", "30", "40", "50"],
 ["Okuma hatası: Karadeniz ile Batı karşılaştırılmış.", "Okuma hatası: Karadeniz ile Doğu karşılaştırılmış.", "Okuma hatası: Batı değeri fark sanılmış."],
 "Milletvekillerinin yurdun her bölgesinden gelmesi, TBMM'nin bütün milleti temsil ettiğini gösterir.", "90 − 50 = 40.", cevap="C",
 g=("bar", "Bölgelere göre milletvekilleri", BOLGE[0], BOLGE[1], "kişi"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda 1920 yılındaki iki meclisin yasama ve yürütme yetkileri bakımından durumu verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["TBMM'de yasama ve yürütme yetkileri aynı organda toplanmıştır.", "Mebusan Meclisi yürütme yetkisini kendisi kullanmıştır.",
  "İki meclis de yalnızca yasama yetkisine sahiptir.", "TBMM'de yürütme yetkisi padişaha bırakılmıştır."],
 ["Tablo okuma hatası: Mebusan Meclisi'nde yürütme yoktur.", "Tablo okuma hatası: TBMM'de yürütme de vardır.", "Tablo okuma hatası: TBMM'de yürütme meclistedir."],
 "TBMM yasama ve yürütme yetkilerini kendinde toplamıştır (güçler birliği); Mebusan Meclisi'nde ise yürütme padişaha bağlı hükûmetteydi.", "TBMM → güçler birliği.", cevap="A",
 g=("gk", "tablo_svg", ["Meclis", "Yasama yetkisi", "Yürütme yetkisi"],
    [["Son Osmanlı Mebusan Meclisi", "Var", "Yok (padişahın hükûmetinde)"], ["Büyük Millet Meclisi", "Var", "Var (Meclis'te)"]], [130, 98, 160]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada 1920 yılına ait bazı tarihler ve gelişmeler verilmiştir.\n\n<b>Tarihler ile gelişmelerin doğru eşleştirilmesi aşağıdakilerden hangisidir?</b>",
 ["I-a, II-b, III-c", "I-b, II-c, III-a", "I-c, II-b, III-a", "I-b, II-a, III-c"],
 ["Kronoloji: 28 Ocak Misakımillî'dir.", "Kronoloji: 28 Ocak Misakımillî, 16 Mart işgaldir.", "Kronoloji: 16 Mart işgal, 23 Nisan TBMM'dir."],
 "Misakımillî 28 Ocak 1920'de kabul edilmiş, İstanbul 16 Mart 1920'de işgal edilmiş, TBMM 23 Nisan 1920'de açılmıştır.", "I-b, II-c, III-a.", cevap="B",
 g=("gk", "eslestir", [("I", "28 Ocak 1920"), ("II", "16 Mart 1920"), ("III", "23 Nisan 1920")],
    [("a", "TBMM'nin açılışı"), ("b", "Misakımillî'nin kabulü"), ("c", "İstanbul'un resmen işgali")], "Tarih", "Gelişme"),
 kok_tipi="eşleştirme", beceri="kronoloji"))

# 7 K7 merdiven · kolay
S.append(q("görselli", "kolay", "K7",
 "Basamaklara 1920 yılındaki gelişmeler oluş sırasına göre yazılmış, son basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Amasya Görüşmeleri yapıldı.", "Mustafa Kemal Ankara'da meclis toplanması için genelge yayımladı.", "Sivas Kongresi toplandı.", "Temsil Heyeti Ankara'ya geldi."],
 ["Kronoloji: Amasya Görüşmeleri 1919'dadır.", "Kronoloji: Sivas Kongresi 1919'dadır.", "Kronoloji: Temsil Heyeti Aralık 1919'da Ankara'ya gelmiştir."],
 "İstanbul'un 16 Mart 1920'de işgalinden sonra Mustafa Kemal 19 Mart'ta Ankara'da meclis toplanması için genelge yayımlamıştır.", "İşgal → 19 Mart genelgesi.", cevap="B",
 g=("ust", "V29", ["Mebusan Meclisi toplandı", "Misakımillî kabul edildi", "Misakımillî ilan edildi", "İstanbul işgal edildi", "?"], [], 32),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 boşluk · orta
S.append(q("bağlam", "orta", "K8",
 "Misakımillî'de ülkemizdeki azınlıkların haklarının, komşu ülkelerdeki ---- tanınan haklar ölçüsünde düzenleneceği belirtilmiştir.\n\n<b>Bu cümledeki boşluğa aşağıdakilerden hangisi getirilmelidir?</b>",
 ["Müslümanlara", "Hristiyanlara", "İtilaf devletlerinin vatandaşlarına", "yabancı elçiliklere"],
 ["Ters bilgi: Karşılıklılık komşu ülkelerdeki Müslümanlar içindir.", "İlgisiz: İtilaf vatandaşları azınlık değildir.", "İlgisiz: Elçilikler azınlık hakkıyla ilgili değildir."],
 "Misakımillî'de azınlık hakları karşılıklılık esasına bağlanmış; komşu ülkelerdeki Müslümanlara tanınan haklar ölçüsünde düzenleneceği belirtilmiştir.", "Karşılıklılık → Müslümanlar.", cevap="A",
 beceri="kavram bilgisi"))

# 9 K9 D/Y güney · zor
S.append(q("görselli", "zor", "K9",
 "Haritada güneydeki bazı yerler numaralarla gösterilmiştir (1 Hatay, 2 Halep, 3 Antep, 4 Musul).\n\n"
 "I. 1 numaralı yer Misakımillî sınırları içinde sayılmıştır.\nII. 2 numaralı yer Mondros imzalandığında Türk ordusunun elinde değildi.\n"
 "III. 4 numaralı yer Mondros'tan sonra İngilizler tarafından işgal edilmiştir.\nIV. 3 numaralı yerin geleceği Misakımillî'de halk oylamasına bırakılmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - Y", "D - Y - D - Y", "Y - D - D - Y", "D - D - D - Y"],
 ["Bilgi eksikliği: Musul Mondros'tan sonra İngilizlerce işgal edilmiştir.", "Bilgi eksikliği: Halep Mondros'ta Türk ordusunun elinde değildi.", "Bilgi eksikliği: Hatay millî sınırlar içindedir."],
 "Hatay millî sınırlar içindedir; Halep Mondros'tan önce elden çıkmıştır; Musul Mondros'tan sonra İngilizlerce işgal edilmiştir. Antep ise millî sınırlar içinde sayılmış, halk oylamasına bırakılmamıştır.", "D, D, D, Y.", cevap="D",
 g=("ust", "V21", [], ["1", "2", "3", "4"], 44), beceri="harita okuma"))

# 10 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Mustafa Kemal Mebusan Meclisi'ne katılmamıştır.", "Kavram yanılgısı: Mustafa Kemal Mebusan Meclisi'ne katılmamıştır.", "Kavram yanılgısı: Mustafa Kemal TBMM Başkanı seçilmiştir."],
 "Mustafa Kemal Erzurum milletvekili seçilmiştir (D). Ancak İstanbul'a gitmemiş, Mebusan Meclisi'ne katılmamıştır (Y). 24 Nisan 1920'de TBMM Başkanı seçilmiştir (D).", "D → Y → D = 3.", cevap="C",
 g=("gk", "agac", ["Mustafa Kemal Son Osmanlı Mebusan Meclisi'ne Erzurum milletvekili seçildi.", "Mustafa Kemal Mebusan Meclisi'nin toplantılarına İstanbul'da katıldı.", "Mustafa Kemal 1920'de TBMM Başkanı seçildi."]),
 beceri="değerlendirme"))

# 11 H1 kaynak türü · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Bir tarih kitabında şu ifade yer almaktadır: “TBMM'nin açılışı, Türk milletinin kendi geleceğini kendisinin belirleyeceğini bütün dünyaya gösteren en önemli adımlardan biridir.”\n\n<b>Bu ifade için aşağıdakilerden hangisi söylenebilir?</b>",
 ["Olayı yaşayan birinin o gün tuttuğu birincil bir kaynaktır.", "Olaydan sonra yazılmış, yorum içeren ikincil bir kaynaktır.",
  "TBMM'nin kabul ettiği bir kanun metnidir.", "İtilaf devletleriyle yapılmış bir antlaşma metnidir."],
 ["Yanlış kaynak türü: Metin bir tarih kitabından alınmıştır.", "Yanlış kaynak türü: Metin kanun değildir.", "Yanlış kaynak türü: Metin antlaşma değildir."],
 "Tarih kitabındaki bu ifade olaydan sonra yazılmış ve “en önemli adımlardan biri” gibi bir değerlendirme içerir; bu nedenle yorum içeren ikincil bir kaynaktır.", "Tarih kitabı + yorum → ikincil kaynak.", cevap="B",
 kok_tipi="kaynak", beceri="kaynak değerlendirme"))

# 12 K13 görüş · orta
S.append(q("görselli", "orta", "K13",
 "Görseldeki öğrenciler (soldan sağa Elif, Ali ve Defne) İstanbul'un 16 Mart 1920'de resmen işgal edilmesi hakkında konuşmaktadır.\n\n<b>Hangi öğrencinin söylediği doğrudur?</b>",
 ["Elif", "Ali", "Defne", "Hiçbiri"],
 ["Yanlış görüş: Mebusan Meclisi dağıtılmıştır.", "Yanlış görüş: TBMM işgalden sonra açılmıştır.", "Yanlış görüş: Mondros 1918'de imzalanmıştır."],
 "İşgalden sonra Mebusan Meclisi dağıtılmış, TBMM ise işgalden sonra açılmıştır; Mondros 1918'de imzalanmıştır. Bu nedenle öğrencilerin hiçbiri doğru söylememiştir.", "Hiçbiri.", cevap="D",
 g=("ust", "V34", ["İşgalden sonra Mebusan Meclisi Ankara'da çalışmalarını sürdürdü.", "İşgalle birlikte TBMM kapatıldı.", "İşgal, Mondros Ateşkes Antlaşması'nın imzalanmasına yol açtı."], [], 30),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Görselde İstanbul kıyısı canlandırılmıştır. İtilaf devletleri 16 Mart 1920'de İstanbul'u resmen işgal etmiştir.",
    [("İşgalden sonra dağıtılan meclisin adını yazınız.", 5, "Son Osmanlı Mebusan Meclisi."),
     ("İşgalin Mustafa Kemal'in Ankara'da meclis açma kararına etkisini açıklayınız.", 10, "İstanbul'da millî irade serbestçe temsil edilemeyeceği için Mustafa Kemal yeni meclisin işgalden uzak Ankara'da toplanmasını istemiştir.")],
    g=("ust", "V26", ["İstanbul, Mart 1920 (temsilî)"], [], 40)),
 oy("Görselde 1920 yılında Ankara'daki telgrafhane canlandırılmıştır.",
    [("Telgrafın Millî Mücadele'deki bir işlevini yazınız.", 5, "Genelgelerin ve kararların yurda hızla duyurulması."),
     ("Ankara'nın telgraf bağlantısının meclisin burada toplanmasına etkisini açıklayınız.", 10, "Ankara'dan yurdun her yeriyle hızlı haberleşme sağlanabildiği için meclis buradan ülkeyi yönetebilmiştir.")],
    g=("ust", "V25", ["Ankara, 1920 (temsilî)"], [], 40)),
 oy("Grafikte ilk TBMM'ye bazı bölgelerden katılan milletvekili sayıları temsilî olarak verilmiştir.",
    [("Grafikteki toplam milletvekili sayısını yazınız.", 5, "270."),
     ("Her bölgeden milletvekili bulunmasını ulusal egemenlikle ilişkilendiriniz.", 10, "Yurdun her yerindeki halk kendi temsilcisini seçerek yönetime katılmış, egemenliği milletin bütünü kullanmıştır.")],
    g=("bar", "Bölgelere göre milletvekilleri", BOLGE[0], BOLGE[1], "kişi")),
 oy("Şemada 1920 yılında toplanan iki meclisin bazı özellikleri verilmiş, ortak alan boş bırakılmıştır.",
    [("Ortak alana yazılabilecek bir özellik yazınız.", 5, "Milletvekillerinden oluşması / Millî Mücadele'yi desteklemesi."),
     ("Mebusan Meclisi'nin dağıtılmasının TBMM'nin açılmasına etkisini açıklayınız.", 10, "Millet iradesini temsil edecek bir meclis kalmadığı için Ankara'da olağanüstü yetkili yeni bir meclis açılmıştır.")],
    g=("gk", "venn", "Mebusan Meclisi", "TBMM", ["İstanbul'da toplandı", "Misakımillî'yi kabul etti"], ["?"], ["Ankara'da açıldı", "Güçler birliği"])),
]
if __name__ == "__main__": set_kaydet("6", 9, S, O, tohum=9)
