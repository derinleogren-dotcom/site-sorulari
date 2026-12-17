from arac import *
from ita826_ortak import *
S = []
# 1 K2 istasyon · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde İstanbul'dan ayrılarak Ankara'ya ulaşan milletvekillerini karşılamaya gelen halk canlandırılmıştır.\n\n<b>Bu milletvekillerinin İstanbul'dan ayrılmasının temel nedeni aşağıdakilerden hangisidir?</b>",
 ["İstanbul'un işgaliyle Mebusan Meclisi'nin çalışamaz hâle gelmesi", "Saltanatın kaldırılması", "Sevr Antlaşması'nın onaylanması", "Erzurum Kongresi'ne katılma isteği"],
 ["Kronoloji: Saltanat 1922'de kaldırılmıştır.", "Kronoloji: Sevr Ağustos 1920'de imzalanmıştır.", "Kronoloji: Erzurum Kongresi 1919'dadır."],
 "İstanbul'un 16 Mart 1920'de işgal edilmesi ve Mebusan Meclisi'nin dağıtılmasıyla bazı milletvekilleri Ankara'ya geçerek TBMM'ye katılmıştır.", "İşgal → Ankara'ya geçiş.", cevap="A",
 g=("ust", "V28", ["Ankara, Nisan 1920 (temsilî)"], [], 40), beceri="neden-sonuç"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Misakımillî'de yer alan bazı kararlar şunlardır:\n\nI. Kapitülasyonlar kaldırılmalıdır.\nII. Siyasi, adli ve mali gelişmemizi engelleyen sınırlamalar kabul edilemez.\nIII. Batı Trakya'nın durumu halk oylamasıyla belirlenmelidir.\n\n"
 "<b>Bunlardan hangileri doğrudan tam bağımsızlık ilkesiyle ilgilidir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Eksik değerlendirme: II de bağımsızlıkla ilgilidir.", "Karıştırılan ilke: Halk oylaması halkın iradesiyle ilgilidir.", "Karıştırılan ilke: III bağımsızlıkla doğrudan ilgili değildir."],
 "Kapitülasyonların ve gelişmeyi engelleyen sınırlamaların reddi, devletin siyasi, adli ve ekonomik alanda kimsenin denetiminde olmamasını, yani tam bağımsızlığı amaçlar.", "I ve II.", cevap="B",
 beceri="ilişkilendirme"))

# 3 K3 güney harita · zor
S.append(q("görselli", "zor", "K3",
 "Haritada güneydeki bazı yerler numaralarla gösterilmiştir (1 Hatay, 2 Halep, 3 Antep, 4 Musul). Misakımillî'de, Mondros Ateşkes Antlaşması imzalandığında ordularımızın elinde bulunan yerler millî sınırlar içinde sayılmıştır.\n\n"
 "<b>Buna göre numaralı yerlerden hangisi Misakımillî sınırları içinde sayılan yerlerden biri değildir?</b>",
 ["1", "2", "3", "4"],
 ["Doğru bilgi: Hatay millî sınırlar içindedir.", "Doğru bilgi: Antep millî sınırlar içindedir.", "Doğru bilgi: Musul Mondros'ta ordularımızın elindeydi."],
 "Halep, Mondros imzalanmadan önce İngilizlerin eline geçmişti; Hatay, Antep ve Musul ise Mondros sırasında Türk ordusunun elindeydi ve Misakımillî sınırları içindedir.", "Halep → sınır dışında.", cevap="B",
 g=("ust", "V21", [], ["1", "2", "3", "4"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 bar · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte TBMM'nin açıldığı ilk aylarda kabul ettiği kanun sayıları temsilî olarak verilmiştir.\n\n<b>Grafiğe göre Mayıs, Haziran ve Temmuz aylarında toplam kaç kanun kabul edilmiştir?</b>",
 ["24", "26", "28", "30"],
 ["Hesap hatası: Toplama eksik yapılmış.", "Hesap hatası: Nisan da eklenmiş.", "Hesap hatası: Sonuç yuvarlanmış."],
 "TBMM açıldığı andan itibaren kanun yaparak yasama yetkisini kullanmıştır.", "6 + 9 + 11 = 26.", cevap="B",
 g=("bar", "TBMM'nin kabul ettiği kanunlar (1920)", KANUN[0], KANUN[1], "kanun"), beceri="hesaplama"))

# 5 K5 tablo · kolay
S.append(q("bağlam + uzun şıklı", "kolay", "K5",
 "Tabloda 1920 yılındaki bazı gelişmeler tarihleriyle verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Hükûmet (İcra Vekilleri Heyeti) TBMM açıldıktan sonra kurulmuştur.", "İstanbul TBMM açıldıktan sonra işgal edilmiştir.",
  "Misakımillî İstanbul'un işgalinden sonra kabul edilmiştir.", "Hükûmet Misakımillî'den önce kurulmuştur."],
 ["Tablo okuma hatası: İşgal Mart'ta, TBMM Nisan'dadır.", "Tablo okuma hatası: Misakımillî Ocak'tadır.", "Tablo okuma hatası: Hükûmet Mayıs'ta kurulmuştur."],
 "TBMM 23 Nisan 1920'de açılmış, yürütme işlerini yapmak için 3 Mayıs 1920'de Meclis içinden İcra Vekilleri Heyeti seçilmiştir.", "Hükûmet → TBMM'den sonra.", cevap="A",
 g=("gk", "tablo_svg", ["Tarih", "Gelişme"],
    [["28 Ocak 1920", "Misakımillî kabul edildi."], ["16 Mart 1920", "İstanbul resmen işgal edildi."], ["23 Nisan 1920", "TBMM açıldı."], ["3 Mayıs 1920", "İcra Vekilleri Heyeti kuruldu."]], [120, 268]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda bazı kurumlar, sağ sütununda bu kurumlarla ilgili gelişmeler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-a, 2-b, 3-c, 4-d", "1-b, 2-d, 3-c, 4-a", "1-b, 2-c, 3-d, 4-a", "1-c, 2-b, 3-d, 4-a"],
 ["Karıştırılan kurum: İşgal İtilaf devletlerince yapılmıştır.", "Karıştırılan kurum: TBMM Nisan'da açılmış, Temsil Heyeti Aralık'ta Ankara'ya gelmiştir.", "Karıştırılan kurum: Misakımillî Mebusan Meclisi'nde kabul edilmiştir."],
 "Mebusan Meclisi Misakımillî'yi kabul etmiş, TBMM 23 Nisan'da açılmış, Temsil Heyeti Aralık 1919'da Ankara'ya gelmiş, İtilaf devletleri İstanbul'u resmen işgal etmiştir.", "1-b, 2-c, 3-d, 4-a.", cevap="C",
 g=("ust", "V14", ["Son Osmanlı Mebusan Meclisi", "Büyük Millet Meclisi", "Temsil Heyeti", "İtilaf devletleri",
                   "İstanbul'u resmen işgal etti.", "Misakımillî'yi kabul etti.", "23 Nisan 1920'de açıldı.", "Aralık 1919'da Ankara'ya geldi."], [], 30, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 zaman 6 · orta
S.append(q("görselli", "orta", "K7",
 "Zaman şeridinde Eylül 1919 ile Nisan 1920 arasındaki bazı gelişmeler verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Amasya Görüşmeleri", "Mustafa Kemal'in TBMM Başkanı seçilmesi", "Sevr Antlaşması'nın imzalanması", "Misakımillî'nin kabulü"],
 ["Kronoloji: Amasya Görüşmeleri Ekim 1919'dadır.", "Kronoloji: Başkanlık seçimi Nisan 1920'dedir.", "Kronoloji: Sevr Ağustos 1920'dedir."],
 "Mebusan Meclisi Ocak 1920'de toplanmış, 28 Ocak'ta Misakımillî'yi kabul etmiş, İstanbul Mart'ta işgal edilmiştir.", "Mebusan → Misakımillî → işgal.", cevap="D",
 g=("ust", "V30", ["Eylül 1919 · Sivas Kongresi", "Aralık 1919 · Temsil Heyeti Ankara'da", "Ocak 1920 · Mebusan Meclisi toplandı", "?",
                   "Mart 1920 · İstanbul'un işgali", "Nisan 1920 · TBMM açıldı"], [], 28),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 boşluk · kolay
S.append(q("bağlam", "kolay", "K8",
 "İlk TBMM'de yasama, yürütme ve yargı yetkilerinin Meclis'te toplanmasına ---- denir.\n\n<b>Bu cümledeki boşluğa aşağıdakilerden hangisi getirilmelidir?</b>",
 ["kuvvetler ayrılığı", "meşrutiyet", "güçler birliği", "cumhuriyet"],
 ["Ters kavram: Kuvvetler ayrılığında yetkiler farklı organlardadır.", "Karıştırılan kavram: Meşrutiyette padişahın yanında meclis bulunur.", "Karıştırılan kavram: Cumhuriyet 1923'te ilan edilmiştir."],
 "Olağanüstü bir dönemde hızlı karar alabilmek için TBMM bütün yetkileri kendinde toplamıştır; buna güçler birliği denir.", "Güçler birliği.", cevap="C",
 beceri="kavram bilgisi"))

# 9 K9 D/Y gazete · orta
S.append(q("görselli", "orta", "K9",
 "Görselde 1920 yılında Ankara'da yayımlanan Hâkimiyet-i Milliye gazetesi canlandırılmıştır.\n\n"
 "I. Gazetenin adı “millî egemenlik” anlamına gelir.\nII. Gazete Millî Mücadele'yi halka duyurmak amacıyla çıkarılmıştır.\n"
 "III. Gazete İtilaf devletlerinin görüşlerini yaymak için çıkarılmıştır.\nIV. Gazete Sivas'ta yayımlanmaya başlamıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - Y - Y - Y", "Y - D - Y - Y", "D - D - Y - Y"],
 ["Ters bilgi: Gazete İtilaf devletlerinin görüşlerini yaymamıştır.", "Bilgi eksikliği: Gazete Millî Mücadele'yi duyurmuştur.", "Bilgi eksikliği: Hâkimiyet-i Milliye millî egemenlik demektir."],
 "Hâkimiyet-i Milliye “millî egemenlik” demektir; Ocak 1920'de Ankara'da Millî Mücadele'yi halka duyurmak için çıkarılmıştır.", "D, D, Y, Y.", cevap="D",
 g=("ust", "V24", ["Hâkimiyet-i Milliye, Ankara, 1920 (temsilî)"], [], 40), beceri="değerlendirme"))

# 10 K11 hipotez-kanıt · orta
S.append(q("görselli", "orta", "K11",
 "Bir öğrenci “İlk TBMM ulusal egemenliği esas almıştır.” hipotezini kanıtlamak istemektedir.\n\n<b>Aşağıdakilerden hangisi bu hipotezi en güçlü biçimde destekler?</b>",
 ["Meclisin Ankara'da toplanması", "Meclisin Mebusan Meclisi'nden sonra açılması", "Meclis üyelerinin halk tarafından seçilmesi", "Açılışta binaya bayraklar asılması"],
 ["Zayıf kanıt: Toplanma yeri egemenliğin kaynağını göstermez.", "Zayıf kanıt: Açılış sırası egemenliği göstermez.", "İlgisiz kanıt: Bayrak asılması egemenliğin kaynağını göstermez."],
 "Üyelerin halk tarafından seçilmesi, yönetme yetkisinin kaynağının millet olduğunu gösterir; bu da ulusal egemenliğin kanıtıdır.", "Seçim → egemenlik millette.", cevap="C",
 g=("ust", "V06", [], [], 40), kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 11 Tip3c varsayım · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3c",
 "Misakımillî'de Boğazların dünya ticaretine açılması, İstanbul ve Marmara Denizi'nin güvenliğinin sağlanması şartına bağlanmıştır.\n\n"
 "<b>Bu şart konmasaydı aşağıdakilerden hangisinin gerçekleşmesi en olası olurdu?</b>",
 ["Boğazlardan geçen ticaret gemileri tamamen durdurulurdu.", "Misakımillî'de halk oylaması kararları kaldırılırdı.",
  "Kapitülasyonlar kendiliğinden sona ererdi.", "Boğazlar yabancı devletlerin denetimine girerek başkentin güvenliği tehlikeye düşebilirdi."],
 ["Dayanaksız varsayım: Şart ticareti durdurmaz.", "İlgisiz sonuç: Halk oylaması Boğazlarla ilgili değildir.", "Dayanaksız varsayım: Kapitülasyonlar Boğazlarla ilgili değildir."],
 "İstanbul'un güvenliği şartı, Boğazların yabancı denetimine girerek başkentin tehdit altında kalmasını önlemek için konmuştur.", "Şart yoksa → güvenlik tehlikede.", cevap="D",
 kok_tipi="varsayım", beceri="varsayım"))

# 12 K13 görüş · zor
S.append(q("görselli", "zor", "K13",
 "Görseldeki öğrenciler (soldan sağa Elif, Ali ve Defne) TBMM'nin 24 Nisan 1920'de aldığı kararlar hakkında konuşmaktadır.\n\n<b>Hangi öğrencinin söylediği doğrudur?</b>",
 ["Elif", "Ali", "Defne", "Hiçbiri"],
 ["Yanlış görüş: Hükûmet kurmak zorunlu sayılmıştır.", "Yanlış görüş: Meclisin üstünde güç tanınmamıştır.", "Eksik değerlendirme: Elif'in söylediği doğrudur."],
 "24 Nisan kararlarında hükûmet kurmanın zorunlu olduğu, padişahın yerine vekil koymanın doğru olmadığı ve meclisin üstünde güç bulunmadığı belirtilmiştir.", "Elif doğru.", cevap="A",
 g=("ust", "V34", ["Padişahın yerine bir vekil atanmasını reddettiler.", "Hükûmet kurmayı gereksiz gördüler.", "Meclisin üstünde padişahın yetkisi olduğunu kabul ettiler."], [], 30),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Görselde 23 Nisan 1920'de açılan meclisin binası önünde toplanan halk ve askerler canlandırılmıştır.",
    [("Bu meclisin adını yazınız.", 5, "Büyük Millet Meclisi (TBMM)."),
     ("Bu meclisin açılmasının Millî Mücadele'nin yönetimi açısından önemini açıklayınız.", 10, "Mücadele tek merkezden, millet adına karar alan bir meclisle yönetilmeye başlanmış; Temsil Heyeti'nin görevi meclise geçmiştir.")],
    g=("ust", "V02", [], [], 40)),
 oy("Kavram haritasının merkezine “Ulusal egemenlik” yazılmış, dallardan biri boş bırakılmıştır.",
    [("Boş dala yazılabilecek bir örnek yazınız.", 5, "Meclis üyelerinin halk tarafından seçilmesi."),
     ("Ulusal egemenlik ile padişah egemenliği arasındaki farkı açıklayınız.", 10, "Ulusal egemenlikte yönetme yetkisi milletindir ve seçilmiş temsilcilerle kullanılır; padişah egemenliğinde yetki tek kişidedir ve babadan oğula geçer.")],
    g=("ust", "V08", ["Meclisin üstünde güç yok", "Millet iradesi", "Temsilciler seçimle gelir", "Kararlar Meclis'te alınır", "?", "Hâkimiyet-i Milliye gazetesi", "Ulusal egemenlik"], [], 28)),
 oy("Grafikte TBMM'nin açıldığı ilk aylarda kabul ettiği kanun sayıları temsilî olarak verilmiştir.",
    [("Kanun sayısının en çok arttığı iki ay arasını yazınız.", 5, "Nisan–Mayıs (4 artış)."),
     ("TBMM'nin kanun yapmasının hangi yetkiyi kullandığını gösterdiğini açıklayınız.", 10, "Kanun yapma yasama yetkisidir; TBMM bu yetkiyi kullanarak millet adına karar almış ve egemenliği uygulamaya koymuştur.")],
    g=("bar", "TBMM'nin kabul ettiği kanunlar (1920)", KANUN[0], KANUN[1], "kanun")),
 oy("Numaralı kartlara Misakımillî'nin bazı kararları yazılmıştır.",
    [("Tam bağımsızlık ilkesiyle ilgili kartın numarasını yazınız.", 5, "3."),
     ("1 numaralı kartın vatanın bütünlüğü ilkesiyle ilişkisini açıklayınız.", 10, "Türk ve Müslüman çoğunluğun yaşadığı yerlerin bölünmez olduğu ilan edilerek yurdun parçalanmasına karşı çıkılmıştır.")],
    g=("ust", "V12", ["Türk ve Müslüman çoğunluğun yaşadığı yerler bölünmez bir bütündür.", "Batı Trakya'nın durumu halk oylamasıyla belirlenir.",
                      "Kapitülasyonlar kaldırılmalıdır.", "Azınlık hakları karşılıklılık esasına göre tanınır."], [], 30, kart_ek(4))),
]
if __name__ == "__main__": set_kaydet("6", 4, S, O, tohum=4)
