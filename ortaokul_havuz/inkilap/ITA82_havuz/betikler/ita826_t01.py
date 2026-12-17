from arac import *
from ita826_ortak import *
S = []
# 1 K2 açılış · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 23 Nisan 1920'de Ankara'da açılan meclisin binası önünde toplanan halk ve askerler canlandırılmıştır.\n\n<b>Bu meclisin açılmasıyla aşağıdakilerden hangisi gerçekleşmiştir?</b>",
 ["Millet egemenliğine dayanan yeni bir yönetim kurulmuştur.", "Osmanlı Mebusan Meclisi yeniden toplanmıştır.", "Saltanat ve halifelik kaldırılmıştır.", "İtilaf devletleri İstanbul'dan çekilmiştir."],
 ["Karıştırılan kurum: Mebusan Meclisi İstanbul'da dağıtılmıştı.", "Kronoloji: Saltanat 1922'de, halifelik 1924'te kaldırılmıştır.", "Kronoloji: İstanbul 1923'te boşaltılmıştır."],
 "TBMM'nin açılmasıyla millet iradesine dayanan yeni bir yönetim kurulmuş, Millî Mücadele tek merkezden yönetilmeye başlanmıştır.", "TBMM → millet egemenliği.", cevap="A",
 g=("ust", "V02", [], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · kolay
S.append(q("öncüllü", "kolay", "K1",
 "Misakımillî ile ilgili şu bilgiler verilmiştir:\n\nI. Son Osmanlı Mebusan Meclisi'nde kabul edilmiştir.\nII. 28 Ocak 1920'de kabul edilmiştir.\nIII. TBMM tarafından hazırlanıp ilan edilmiştir.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: Kabul tarihi de doğrudur.", "Kronoloji: TBMM Misakımillî'den sonra açılmıştır.", "Kronoloji: III yanlıştır."],
 "Misakımillî, 28 Ocak 1920'de İstanbul'da toplanan Son Osmanlı Mebusan Meclisi'nde kabul edilmiştir; TBMM ise Nisan 1920'de açılmıştır.", "I ve II.", cevap="B",
 beceri="ayırt etme"))

# 3 K3 harita olumsuz · orta
S.append(q("görselli", "orta", "K3",
 "Haritada Misakımillî'de adı geçen bazı yerler numaralarla gösterilmiştir (1 Batum, 2 Musul, 3 Batı Trakya, 4 Hatay, 5 Kars).\n\n"
 "<b>Numaralı yerlerden hangisi Misakımillî'de gerekirse halk oylaması yapılabileceği belirtilen yerlerden biri değildir?</b>",
 ["1", "3", "4", "5"],
 ["Doğru bilgi: Batum için halk oylaması öngörülmüştür.", "Doğru bilgi: Batı Trakya için halk oylaması öngörülmüştür.", "Doğru bilgi: Kars için halk oylaması öngörülmüştür."],
 "Misakımillî'de Kars, Ardahan, Batum ile Batı Trakya için gerekirse halk oylaması yapılabileceği belirtilmiştir. Hatay ise Mondros'ta ordularımızın elinde bulunan, millî sınırlar içindeki yerlerdendir.", "Hatay → halk oylaması yok.", cevap="C",
 g=("ust", "V01", [], [str(i) for i in range(1, 6)], 40), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 bar · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte ilk TBMM'nin üyelerinin geldikleri yer temsilî olarak verilmiştir.\n\n<b>Grafiğe göre TBMM'nin toplam üye sayısı kaçtır?</b>",
 ["320", "330", "340", "350"],
 ["Hesap hatası: Toplama eksik yapılmış.", "Hesap hatası: Onlar basamağında hata yapılmış.", "Hesap hatası: Sonuç yuvarlanmış."],
 "TBMM'ye hem yeni seçilen temsilciler hem de dağıtılan Mebusan Meclisi'nden gelen üyeler katılmıştır; bu durum meclisin millet iradesini yansıtmasını sağlamıştır.", "240 + 90 = 330.", cevap="B",
 g=("bar", "TBMM üyeleri", UYE[0], UYE[1], "üye"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda 1920 yılının ilk aylarındaki bazı gelişmeler verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Misakımillî TBMM açıldıktan sonra kabul edilmiştir.", "İstanbul'un işgali Misakımillî'nin kabulünden önce gerçekleşmiştir.",
  "TBMM açıldıktan sonra Mebusan Meclisi dağıtılmıştır.", "Mebusan Meclisi'nin dağıtılması Ankara'da yeni bir meclis açılması sürecini başlatmıştır."],
 ["Tablo okuma hatası: Misakımillî Ocak 1920'de kabul edilmiştir.", "Tablo okuma hatası: İşgal Mart 1920'dedir.", "Tablo okuma hatası: Mebusan Meclisi Mart'ta dağıtılmıştır."],
 "İstanbul'un işgaliyle Mebusan Meclisi dağıtılınca Mustafa Kemal 19 Mart 1920'de Ankara'da olağanüstü yetkili bir meclis toplanacağını duyurmuş, TBMM 23 Nisan'da açılmıştır.", "Dağıtılma → yeni meclis.", cevap="D",
 g=("gk", "tablo_svg", ["Gelişme", "Tarih", "Sonuç"],
    [["Misakımillî", "28 Ocak 1920", "Millî sınırlar belirlendi."], ["İstanbul'un işgali", "16 Mart 1920", "Mebusan Meclisi dağıtıldı."],
     ["Mustafa Kemal'in genelgesi", "19 Mart 1920", "Ankara'da meclis istendi."], ["TBMM'nin açılışı", "23 Nisan 1920", "Yeni meclis çalışmaya başladı."]], [128, 96, 164]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda 1920 yılındaki bazı gelişmeler, sağ sütununda bu gelişmelerin sonuçları karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-d, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-b, 2-d, 3-a, 4-c", "1-d, 2-c, 3-a, 4-b"],
 ["Karıştırılan gelişme: İşgal ile genelge yer değiştirmiş.", "Karıştırılan gelişme: Misakımillî ile TBMM yer değiştirmiş.", "Karıştırılan gelişme: Misakımillî ile işgal yer değiştirmiş."],
 "Misakımillî ile millî sınırlar belirlenmiş, İstanbul'un işgaliyle Mebusan Meclisi dağıtılmış, 19 Mart genelgesiyle Ankara'da meclis toplanacağı duyurulmuş, TBMM'nin açılışıyla ulusal egemenliğe dayalı yeni devletin temeli atılmıştır.", "1-c, 2-d, 3-a, 4-b.", cevap="A",
 g=("ust", "V14", ["Misakımillî'nin kabulü", "İstanbul'un işgali", "19 Mart 1920 genelgesi", "TBMM'nin açılışı",
                   "Ankara'da olağanüstü yetkili meclis istendi.", "Ulusal egemenliğe dayalı devletin temeli atıldı.", "Millî sınırlar belirlendi.", "Mebusan Meclisi dağıtıldı."], [], 30, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="neden-sonuç"))

# 7 K7 sıralama · kolay
S.append(q("bağlam", "kolay", "K7",
 "Aşağıda 1920 yılı başındaki bazı gelişmeler verilmiştir:\n\nI. TBMM'nin açılması\nII. Misakımillî'nin kabulü\nIII. İstanbul'un resmen işgali\nIV. Son Osmanlı Mebusan Meclisi'nin toplanması\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - IV - III - I", "IV - III - II - I", "IV - II - I - III", "IV - II - III - I"],
 ["Kronoloji: Misakımillî Mebusan Meclisi'nde kabul edilmiştir.", "Kronoloji: Misakımillî işgalden önce kabul edilmiştir.", "Kronoloji: TBMM işgalden sonra açılmıştır."],
 "Mebusan Meclisi Ocak 1920'de toplanmış, 28 Ocak'ta Misakımillî'yi kabul etmiş, İstanbul 16 Mart'ta işgal edilmiş, TBMM 23 Nisan 1920'de açılmıştır.", "IV → II → III → I.", cevap="D",
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram · orta
S.append(q("görselli", "orta", "K8",
 "Kavram haritasının merkezine “Misakımillî” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["İstanbul'un güvenliği sağlanarak Boğazlar ticarete açılacaktır.", "Saltanat kaldırılacaktır.", "Bir büyük devletin mandası kabul edilecektir.", "Kapitülasyonlar sürdürülecektir."],
 ["Kronoloji: Saltanat 1922'de kaldırılmıştır.", "Ters bilgi: Misakımillî tam bağımsızlığı esas alır.", "Ters bilgi: Misakımillî kapitülasyonları reddeder."],
 "Misakımillî'de İstanbul ve Marmara'nın güvenliği sağlanmak şartıyla Boğazların dünya ticaretine açılacağı belirtilmiştir.", "Boğazlar → güvenlik şartıyla ticarete açık.", cevap="A",
 g=("ust", "V08", ["Millî sınırlar bölünmez", "Kars, Ardahan, Batum'da halk oylaması", "Batı Trakya'da halk oylaması", "Kapitülasyonlar kabul edilmez", "?",
                   "Azınlık hakları karşılıklılık esasına göre", "Misakımillî"], [], 28),
 beceri="sınıflama"))

# 9 K9 D/Y · zor
S.append(q("görselli", "zor", "K9",
 "Haritada 1920 yılındaki iki önemli yer numaralarla gösterilmiştir (1 İstanbul, 2 Ankara).\n\n"
 "I. 1 numaralı yerin Mart 1920'de işgal edilmesiyle Mebusan Meclisi dağıtılmıştır.\nII. 2 numaralı yerde açılan meclis olağanüstü yetkilere sahiptir.\n"
 "III. 1 numaralı yerde toplanan Mebusan Meclisi Misakımillî'yi kabul etmiştir.\nIV. 2 numaralı yerdeki meclis padişahın çağrısıyla açılmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - Y", "D - Y - D - Y", "D - D - D - Y", "D - D - D - D"],
 ["Bilgi eksikliği: Misakımillî İstanbul'daki Mebusan Meclisi'nde kabul edilmiştir.", "Bilgi eksikliği: TBMM olağanüstü yetkilidir.", "Ters bilgi: TBMM Mustafa Kemal'in çağrısıyla açılmıştır."],
 "İstanbul'un işgaliyle Mebusan Meclisi dağıtılmış, Misakımillî bu meclisçe kabul edilmiştir. Ankara'daki TBMM olağanüstü yetkilerle Mustafa Kemal'in çağrısıyla açılmıştır.", "D, D, D, Y.", cevap="C",
 g=("ust", "V18", [], ["1", "2"], 44), beceri="harita okuma"))

# 10 K10 kartlar · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara 1920 yılındaki gelişmelerle ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru kart: Misakımillî Mebusan Meclisi'nde kabul edilmiştir.", "Doğru kart: İstanbul 16 Mart 1920'de resmen işgal edilmiştir.", "Doğru kart: TBMM 23 Nisan 1920'de açılmıştır."],
 "TBMM'nin başkanı padişah tarafından atanmamış, meclis üyelerince seçilmiştir; Mustafa Kemal 24 Nisan 1920'de TBMM Başkanı seçilmiştir.", "4. kart yanlış.", cevap="D",
 g=("ust", "V12", ["Misakımillî Son Osmanlı Mebusan Meclisi'nde kabul edildi.", "İtilaf devletleri İstanbul'u resmen işgal etti.", "TBMM 23 Nisan 1920'de Ankara'da açıldı.",
                   "TBMM'nin başkanı padişah tarafından atandı."], [], 30, kart_ek(4)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Misakımillî TBMM'de değil, Mebusan Meclisi'nde kabul edilmiştir.", "Kavram yanılgısı: Misakımillî TBMM'de değil, Mebusan Meclisi'nde kabul edilmiştir.", "Kavram yanılgısı: TBMM'de yasama ve yürütme yetkisi Meclis'te toplanmıştır."],
 "TBMM 23 Nisan 1920'de açılmıştır (D). Misakımillî TBMM'de değil, Son Osmanlı Mebusan Meclisi'nde kabul edilmiştir (Y). TBMM'de yasama ve yürütme yetkileri Meclis'te toplanmıştır (D).", "D → Y → D = 3.", cevap="C",
 g=("ust", "V13", ["TBMM 23 Nisan 1920'de Ankara'da açıldı.", "Misakımillî TBMM'de kabul edildi.", "TBMM İstanbul'da toplandı.",
                   "Misakımillî'de manda kabul edildi.", "TBMM'de yasama ve yürütme yetkisi Meclis'te toplandı.",
                   "Mebusan Meclisi Ankara'da toplandı.", "İstanbul 1920'de işgal edildi."], [], 30, agac_ek()),
 beceri="değerlendirme"))

# 12 H1 belge · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Belgede Misakımillî'nin maddelerinden biri verilmiştir.\n\n<b>Bu madde aşağıdaki ilkelerden hangisiyle doğrudan ilişkilidir?</b>",
 ["Ulusal egemenlik, çünkü yönetimin millete ait olduğu belirtilmektedir.", "Tam bağımsızlık, çünkü devletin siyasi, adli ve mali alanlarda hiçbir sınırlamayı kabul etmeyeceği belirtilmektedir.",
  "Laiklik, çünkü din ve devlet işlerinin ayrılması istenmektedir.", "Halkçılık, çünkü toplumdaki sınıf ayrıcalıkları reddedilmektedir."],
 ["Yanlış ilke: Maddede yönetimin kaynağından söz edilmez.", "Yanlış ilke: Maddede din işlerinden söz edilmez.", "Yanlış ilke: Maddede sınıf ayrıcalığından söz edilmez."],
 "Madde, kapitülasyonlar gibi siyasi, adli ve mali gelişmeyi engelleyen sınırlamaların reddedildiğini gösterir; bu, tam bağımsızlık ilkesinin açık ifadesidir.", "Sınırlamaların reddi → tam bağımsızlık.", cevap="B",
 g=("ust", "V07", MISAK6, [], 32), kok_tipi="kaynak", beceri="kaynak yorumlama"))

# 13 K13 görüş · orta
S.append(q("görselli", "orta", "K13",
 "Görseldeki öğrenciler (soldan sağa Emre, Zeynep ve Can) TBMM'nin açılışı hakkında konuşmaktadır.\n\n<b>Hangi öğrencinin söylediği doğrudur?</b>",
 ["Emre", "Zeynep", "Can", "Hiçbiri"],
 ["Yanlış görüş: TBMM yasama, yürütme ve yargı yetkilerini üstlenmiştir.", "Yanlış görüş: TBMM padişahın onayıyla açılmamıştır.", "Eksik değerlendirme: Emre'nin söylediği doğrudur."],
 "TBMM, halkın seçtiği temsilcilerden oluşmuş; egemenliğin millete geçmesinin ilk adımı olmuştur.", "Emre doğru.", cevap="A",
 g=("ust", "V11", ["TBMM'nin açılmasıyla egemenlik millete geçmeye başladı.", "TBMM yalnızca yasa yapma yetkisine sahipti.", "TBMM padişahın onayıyla açıldı."], [], 32),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Görselde halk sandık başında sırayla oy vermektedir.",
    [("Ankara'da açılan meclisin üyelerinin nasıl belirlendiğini yazınız.", 5, "Halkın seçtiği temsilciler ve dağıtılan Mebusan Meclisi'nden gelen üyelerle."),
     ("Seçimle oluşan bir meclisin ulusal egemenlik ilkesiyle ilişkisini açıklayınız.", 10, "Meclis üyelerini halk seçtiği için yönetme yetkisi millete dayanır; bu, egemenliğin bir kişiye değil millete ait olduğunu gösterir.")],
    g=("ust", "V06", [], [], 40)),
 oy("Haritada Misakımillî'de adı geçen bazı yerler numaralarla gösterilmiştir (1 Batum, 2 Musul, 3 Batı Trakya, 4 Hatay, 5 Kars).",
    [("Misakımillî'nin kabul edildiği tarihi ve meclisi yazınız.", 5, "28 Ocak 1920, Son Osmanlı Mebusan Meclisi."),
     ("Misakımillî'nin “vatanın bütünlüğü” esasıyla ilişkisini açıklayınız.", 10, "Mondros'ta ordularımızın elinde bulunan, Türk ve Müslüman çoğunluğun yaşadığı yerlerin bölünmez bir bütün olduğu ilan edilmiş, millî sınırlar belirlenmiştir.")],
    g=("ust", "V01", [], [str(i) for i in range(1, 6)], 40)),
 oy("Grafikte Ankara'ya ulaşan milletvekili sayısının aylara göre değişimi temsilî olarak verilmiştir.",
    [("Nisan ile Temmuz arasında milletvekili sayısının kaç arttığını yazınız.", 5, "180."),
     ("Meclisin İstanbul yerine Ankara'da toplanmasının nedenini açıklayınız.", 10, "İstanbul işgal edilmiş ve Mebusan Meclisi dağıtılmıştı; Ankara işgal altında değildi ve meclis orada millet adına serbestçe karar alabilirdi.")],
    g=("cizgi", "Ankara'ya ulaşan milletvekilleri (1920)", GELEN[0], [("Milletvekili", GELEN[1], 0)], "kişi")),
]
if __name__ == "__main__": set_kaydet("6", 1, S, O, tohum=1)
