from arac import *
from ita826_ortak import *
S = []
# 1 K2 kale · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 23 Nisan 1920'de Büyük Millet Meclisinin açılışını kutlayan halk canlandırılmıştır.\n\n<b>Meclisin açıldığı gün bugün hangi bayram olarak kutlanmaktadır?</b>",
 ["Ulusal Egemenlik ve Çocuk Bayramı", "Cumhuriyet Bayramı", "Zafer Bayramı", "Atatürk'ü Anma, Gençlik ve Spor Bayramı"],
 ["Karıştırılan tarih: Cumhuriyet Bayramı 29 Ekim'dir.", "Karıştırılan tarih: Zafer Bayramı 30 Ağustos'tur.", "Karıştırılan tarih: 19 Mayıs Samsun'a çıkışın yıl dönümüdür."],
 "TBMM'nin açıldığı 23 Nisan, millet egemenliğinin simgesi olarak Ulusal Egemenlik ve Çocuk Bayramı adıyla kutlanır.", "23 Nisan → Ulusal Egemenlik ve Çocuk Bayramı.", cevap="A",
 g=("ust", "V23", ["Ankara, 23 Nisan 1920 (temsilî)"], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "İlk TBMM ile ilgili şu bilgiler verilmiştir:\n\nI. Yasama ve yürütme yetkilerini üstlenmiştir.\nII. Hükûmeti kendi üyeleri arasından seçmiştir.\nIII. Bütün üyeleri İstanbul'daki meclisten gelmiştir.\n\n"
 "<b>Bunlardan hangileri TBMM'nin olağanüstü yetkili bir meclis olduğunu gösterir?</b>",
 ["Yalnız I", "Yalnız II", "I ve II", "I, II ve III"],
 ["Eksik değerlendirme: Hükûmeti seçmesi de yetkiyi gösterir.", "Eksik değerlendirme: Yasama ve yürütmeyi üstlenmesi de yetkiyi gösterir.", "Ters bilgi: Üyelerin çoğu yeni seçilmiştir; III yetkiyle ilgili değildir."],
 "TBMM yasama ve yürütme yetkilerini üstlenmiş, hükûmeti kendi içinden seçmiştir. Üyelerinin çoğu ise yeni seçilmiştir.", "I ve II.", cevap="C",
 beceri="ayırt etme"))

# 3 K3 dört şehir · orta
S.append(q("görselli", "orta", "K3",
 "Haritada bazı yerler numaralarla gösterilmiştir (1 Erzurum, 2 Sivas, 3 Ankara, 4 İstanbul).\n\n<b>Aşağıdaki eşleştirmelerden hangisi yanlıştır?</b>",
 ["4 – Misakımillî'nin kabul edildiği yer", "3 – Büyük Millet Meclisinin açıldığı yer",
  "2 – Bütün cemiyetlerin birleştirildiği kongrenin toplandığı yer", "1 – 19 Mart 1920 genelgesinin yayımlandığı yer"],
 ["Doğru eşleştirme: Misakımillî İstanbul'da kabul edilmiştir.", "Doğru eşleştirme: TBMM Ankara'da açılmıştır.", "Doğru eşleştirme: Cemiyetler Sivas'ta birleştirilmiştir."],
 "19 Mart 1920 genelgesi, Temsil Heyeti'nin merkezi olan Ankara'dan (3) yayımlanmıştır; Erzurum (1) ile ilgisi yoktur.", "Genelge → 3 Ankara.", cevap="D",
 g=("ust", "V19", [], ["1", "2", "3", "4"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 çizgi · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte TBMM'ye yurdun çeşitli yerlerinden gönderilen destek telgraflarının sayısı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre Temmuz ayındaki telgraf sayısı Nisan ayındakinin kaç katıdır?</b>",
 ["2", "3", "4", "5"],
 ["Hesap hatası: Bölme yanlış yapılmış.", "Hesap hatası: Fark ile kat karıştırılmış.", "Hesap hatası: Bölme yanlış yapılmış."],
 "Destek telgraflarının artması, halkın TBMM'yi millet iradesinin temsilcisi olarak benimsediğini gösterir.", "120 ÷ 40 = 3.", cevap="B",
 g=("cizgi", "TBMM'ye gelen destek telgrafları (1920)", TELG[0], [("Telgraf", TELG[1], 1)], "telgraf"), beceri="hesaplama"))

# 5 K5 tablo · kolay
S.append(q("bağlam + uzun şıklı", "kolay", "K5",
 "Tabloda Ankara'nın bazı özellikleri ve bu özelliklerin meclis için önemi verilmiştir.\n\n<b>Tabloya göre aşağıdakilerden hangisi Ankara'nın meclis merkezi olarak seçilmesinde etkili olan özelliklerden biri değildir?</b>",
 ["Denize kıyısı olması", "Demiryolu bağlantısının bulunması", "İşgal altında olmaması", "Batı Cephesi'ne yakın olması"],
 ["Tabloda var: Demiryolu ulaşımı sağlar.", "Tabloda var: Güvenlik sağlar.", "Tabloda var: Savunmanın yönetimini kolaylaştırır."],
 "Ankara iç bölgede, denizden uzak bir şehirdir; demiryolu, telgraf, güvenlik ve cepheye yakınlık özellikleri nedeniyle seçilmiştir.", "Deniz kıyısı → tabloda yok.", cevap="A",
 g=("gk", "tablo_svg", ["Ankara'nın özelliği", "Meclis için önemi"],
    [["Demiryolu bağlantısı", "Ulaşım kolaylığı"], ["Telgraf hattı", "Hızlı haberleşme"], ["İşgal altında olmaması", "Güvenlik"], ["Batı Cephesi'ne yakınlık", "Savunmanın yönetimi"]], [194, 194]),
 kok_tipi="olumsuz", beceri="tablo okuma"))

# 6 K6 eşleştirme 5+5 · orta
S.append(q("görselli", "orta", "K6",
 "Şemanın sol sütununda bazı kavramlar, sağ sütununda bu kavramların 1920'deki karşılıkları karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-a, 2-c, 3-b, 4-e, 5-d", "1-c, 2-a, 3-e, 4-b, 5-d", "1-c, 2-b, 3-a, 4-e, 5-d", "1-c, 2-a, 3-b, 4-e, 5-d"],
 ["Karıştırılan kavram: Vatanın bütünlüğü sınırlarla ilgilidir.", "Karıştırılan kavram: Ulusal egemenlik meclisin üstünlüğüyle, güçler birliği yetkilerin toplanmasıyla ilgilidir.", "Karıştırılan kavram: Tam bağımsızlık kapitülasyonlarla ilgilidir."],
 "Millî sınırların bölünmezliği vatanın bütünlüğü, kapitülasyonların reddi tam bağımsızlık, meclisin üstünde güç olmaması ulusal egemenlik, yetkilerin mecliste toplanması güçler birliği, savaşta her alanda karar alabilme olağanüstü yetkidir.", "1-c, 2-a, 3-b, 4-e, 5-d.", cevap="D",
 g=("ust", "V32", ["Vatanın bütünlüğü", "Tam bağımsızlık", "Ulusal egemenlik", "Güçler birliği", "Olağanüstü yetki",
                   "Kapitülasyonların reddi", "Meclisin üstünde güç olmaması", "Millî sınırların bölünmezliği",
                   "Savaşta her alanda karar alabilme", "Yasama, yürütme ve yargının mecliste toplanması"], [], 26, eslestir_ek(5)),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 merdiven · kolay
S.append(q("görselli", "kolay", "K7",
 "Basamaklara Eylül 1919 ile Mart 1920 arasındaki gelişmeler oluş sırasına göre yazılmış, bir basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Temsil Heyeti Ankara'ya geldi.", "TBMM açıldı.", "Havza Genelgesi yayımlandı.", "Erzurum Kongresi toplandı."],
 ["Kronoloji: TBMM Nisan 1920'de açılmıştır.", "Kronoloji: Havza Genelgesi Mayıs 1919'dadır.", "Kronoloji: Erzurum Kongresi Sivas'tan öncedir."],
 "Sivas Kongresi'nden (Eylül 1919) sonra Temsil Heyeti Aralık 1919'da Ankara'ya gelmiş, Ocak 1920'de Mebusan Meclisi İstanbul'da toplanmıştır.", "Sivas → Temsil Heyeti Ankara'da → Mebusan.", cevap="A",
 g=("ust", "V29", ["Sivas Kongresi toplandı", "?", "Mebusan Meclisi toplandı", "Misakımillî kabul edildi", "İstanbul işgal edildi"], [], 32),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 boşluk · kolay
S.append(q("bağlam", "kolay", "K8",
 "Misakımillî'de ---- tarihte ordularımızın elinde bulunan ve Türk çoğunluğun yaşadığı yerler millî sınırlar olarak kabul edilmiştir.\n\n<b>Bu cümledeki boşluğa aşağıdakilerden hangisi getirilmelidir?</b>",
 ["Sivas Kongresi'nin toplandığı", "Mondros Ateşkes Antlaşması'nın imzalandığı", "TBMM'nin açıldığı", "İstanbul'un işgal edildiği"],
 ["Yanlış ölçüt: Sınırlar kongre tarihine göre belirlenmemiştir.", "Kronoloji: TBMM Misakımillî'den sonra açılmıştır.", "Kronoloji: İşgal Misakımillî'den sonradır."],
 "Misakımillî'de millî sınırlar, 30 Ekim 1918'de Mondros Ateşkes Antlaşması imzalandığında ordularımızın elinde bulunan yerlere göre belirlenmiştir.", "Mondros tarihi.", cevap="B",
 beceri="kavram bilgisi"))

# 9 K9 D/Y terazi · zor
S.append(q("görselli", "zor", "K9",
 "Görseldeki terazinin kefelerinde “padişah egemenliği” ve “ulusal egemenlik” yazmaktadır; ağır basan kefe ulusal egemenliktir.\n\n"
 "I. TBMM'nin açılmasıyla ağır basan kefedeki anlayış güç kazanmıştır.\nII. 24 Nisan 1920 kararları hafif kalan kefedeki anlayışı desteklemektedir.\n"
 "III. Meclis üyelerinin seçimle gelmesi ağır basan kefedeki anlayışın göstergesidir.\nIV. Misakımillî'deki halk oylaması kararı ağır basan kefedeki anlayışla ilişkilidir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - D", "D - Y - Y - D", "D - Y - D - D", "Y - Y - D - D"],
 ["Ters yorum: 24 Nisan kararları padişah egemenliğini desteklemez.", "Bilgi eksikliği: Seçim ulusal egemenliğin göstergesidir.", "Bilgi eksikliği: TBMM ulusal egemenliği güçlendirmiştir."],
 "TBMM ve seçimle gelen temsilciler ulusal egemenliği güçlendirmiş, halk oylaması da halkın iradesine dayanır. 24 Nisan kararlarında meclisin üstünde güç tanınmadığı için bu kararlar padişah egemenliğini desteklemez.", "D, Y, D, D.", cevap="C",
 g=("ust", "V05", ["Padişah egemenliği", "Ulusal egemenlik"], [], 28), beceri="değerlendirme"))

# 10 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Azınlıklara komşu ülkelerdeki Müslümanlardan fazla hak tanınmamıştır.", "Kavram yanılgısı: Arap çoğunluklu yerler için halk oylaması öngörülmüştür.", "Kavram yanılgısı: Arap çoğunluklu yerler için halk oylaması öngörülmüştür."],
 "Misakımillî 17 Şubat 1920'de ilan edilmiştir (D). Arap çoğunluğun yaşadığı yerler için halk oylaması öngörülmüştür (D). Azınlık hakları, komşu ülkelerdeki Müslümanlara tanınan haklar ölçüsünde tanınmıştır (Y).", "D → D → Y = 2.", cevap="B",
 g=("gk", "agac", ["Misakımillî 17 Şubat 1920'de ilan edildi.", "Misakımillî'de Arap çoğunluğun yaşadığı yerler için halk oylaması öngörüldü.",
                   "Misakımillî'de azınlıklara, komşu ülkelerdeki Müslümanlardan daha fazla hak tanındı."]),
 beceri="değerlendirme"))

# 11 Tip3d düzeltme · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3d",
 "Bir öğrenci defterine şu cümleyi yazmıştır: “İlk TBMM'de kuvvetler ayrılığı ilkesi uygulanmış; yasama yetkisi meclise, yürütme yetkisi padişaha verilmiştir.”\n\n<b>Bu cümlenin doğru hâle gelmesi için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“Yasama yetkisi” yerine “yargı yetkisi” yazılmalıdır.", "“Meclise” yerine “Temsil Heyeti'ne” yazılmalıdır.",
  "“Padişaha” yerine “İtilaf devletlerine” yazılmalıdır.", "“Kuvvetler ayrılığı” yerine “güçler birliği” yazılmalı ve yürütme yetkisinin de meclise ait olduğu belirtilmelidir."],
 ["Yetersiz düzeltme: Asıl hata ilkenin adı ve yürütmenin sahibidir.", "Yanlış düzeltme: Yasama yetkisi meclistedir.", "Yanlış düzeltme: Yürütme yetkisi meclistedir."],
 "İlk TBMM'de güçler birliği ilkesi uygulanmış; yasama, yürütme ve yargı yetkileri mecliste toplanmıştır. Yürütme, meclisin seçtiği İcra Vekilleri Heyeti eliyle yapılmıştır.", "Güçler birliği + yürütme mecliste.", cevap="D",
 kok_tipi="düzeltme", beceri="hata düzeltme"))

# 12 K13 görüş · orta
S.append(q("görselli", "orta", "K13",
 "Görseldeki öğrenciler (soldan sağa Emre, Zeynep ve Can) Misakımillî hakkında konuşmaktadır.\n\n<b>Hangi öğrencinin söylediği doğrudur?</b>",
 ["Emre", "Zeynep", "Can", "Hiçbiri"],
 ["Yanlış görüş: Misakımillî Mebusan Meclisi'nde kabul edilmiştir.", "Yanlış görüş: Boğazlar güvenlik şartıyla ticarete açılacaktır.", "Eksik değerlendirme: Can'ın söylediği doğrudur."],
 "Misakımillî'nin kabulü İtilaf devletlerini tedirgin etmiş, bunun üzerine İstanbul'u resmen işgal etmişlerdir.", "Can doğru.", cevap="C",
 g=("ust", "V11", ["Misakımillî'yi TBMM hazırlamıştır.", "Misakımillî'de Boğazlar bütün gemilere kapatılmıştır.", "Misakımillî İtilaf devletlerini tedirgin etmiştir."], [], 30),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Görselde masada Misakımillî sınırlarını gösteren bir harita bulunmaktadır.",
    [("Misakımillî'nin ilan edildiği tarihi yazınız.", 5, "17 Şubat 1920."),
     ("Misakımillî'de sınırların Mondros tarihine göre belirlenmesinin nedenini açıklayınız.", 10, "Mondros'tan sonra yapılan işgaller haksız sayılmış; ateşkes sırasında ordunun elinde bulunan, Türk çoğunluğun yaşadığı yerler vatan toprağı kabul edilmiştir.")],
    g=("ust", "V27", ["Misakımillî, 17 Şubat 1920 (temsilî)"], [], 40)),
 oy("Görselde İstanbul'dan Ankara'ya gelen milletvekillerini karşılayan halk canlandırılmıştır.",
    [("Bu milletvekillerinin katıldığı meclisin adını yazınız.", 5, "Büyük Millet Meclisi."),
     ("Halkın milletvekillerini karşılamaya gelmesinin ulusal egemenlik açısından anlamını açıklayınız.", 10, "Halk meclisi kendi iradesinin temsilcisi olarak benimsemiş; yönetimin millete ait olduğu anlayışı güçlenmiştir.")],
    g=("ust", "V28", ["Ankara, Nisan 1920 (temsilî)"], [], 40)),
 oy("Şemada İtilaf devletlerinin İstanbul'u resmen işgal etmesine yol açan nedenler verilmiş, bir kutu boş bırakılmıştır.",
    [("Boş kutuya yazılabilecek bir neden yazınız.", 5, "Mebusan Meclisi'nde Millî Mücadele'yi destekleyen milletvekillerinin çoğunlukta olması."),
     ("İşgalin Millî Mücadele'ye etkisini açıklayınız.", 10, "İstanbul'un millî iradeyi temsil edemeyeceği anlaşılmış, Ankara'da TBMM açılarak mücadele tek merkezden yönetilmiştir.")],
    g=("ust", "V15", ["Misakımillî'nin kabulü", "Millî Mücadele'nin güçlenmesi", "?", "Mebusan Meclisi'nin millî iradeyi savunması", "İstanbul'un resmen işgali"], [], 30)),
 oy("Grafikte TBMM'ye yurdun çeşitli yerlerinden gönderilen destek telgraflarının sayısı temsilî olarak verilmiştir.",
    [("Nisan ile Temmuz arasındaki artışı yazınız.", 5, "80."),
     ("Telgrafların artmasının TBMM için önemini açıklayınız.", 10, "Halkın desteği meclisin meşruluğunu güçlendirmiş, TBMM'nin millet adına karar alma gücünü artırmıştır.")],
    g=("cizgi", "TBMM'ye gelen destek telgrafları (1920)", TELG[0], [("Telgraf", TELG[1], 1)], "telgraf")),
]
if __name__ == "__main__": set_kaydet("6", 6, S, O, tohum=6)
