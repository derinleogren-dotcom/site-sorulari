from arac import *
from ita826_ortak import *
S = []
# 1 K2 meclis içi · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde TBMM'nin ilk oturumlarından birinde milletvekillerinin konuşmaları canlandırılmıştır.\n\n<b>Konuşmalarda öne çıkan ilke aşağıdakilerden hangisidir?</b>",
 ["Laiklik", "Ulusal egemenlik", "Devletçilik", "Halkçılık"],
 ["Yanlış ilke: Konuşmalarda din-devlet ilişkisinden söz edilmez.", "Yanlış ilke: Konuşmalarda ekonomiden söz edilmez.", "Yanlış ilke: Konuşmalarda sınıf eşitliğinden söz edilmez."],
 "“Meclisin üstünde bir güç yoktur.” ifadesi, yönetme yetkisinin milletin temsilcilerinde olduğunu, yani ulusal egemenliği vurgular.", "Meclis üstün → ulusal egemenlik.", cevap="B",
 g=("ust", "V04", ["Hükûmet kurmak zorunludur.", "Meclisin üstünde bir güç yoktur."], [], 32), beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Son Osmanlı Mebusan Meclisi ile ilgili şu bilgiler verilmiştir:\n\nI. Toplanması için seçim yapılması Amasya Görüşmeleri'nde kabul edilmiştir.\nII. Seçimleri büyük ölçüde Millî Mücadele taraftarları kazanmıştır.\nIII. Meclis Ankara'da toplanmıştır.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "Yalnız II", "I ve II", "I, II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Eksik değerlendirme: I de doğrudur.", "Ters bilgi: Mebusan Meclisi İstanbul'da toplanmıştır."],
 "Amasya Görüşmeleri'nde seçim yapılması kabul edilmiş, seçimleri Millî Mücadele taraftarları kazanmıştır. Meclis ise Ocak 1920'de İstanbul'da toplanmıştır.", "I ve II.", cevap="C",
 beceri="ayırt etme"))

# 3 K3 Misak harita · orta
S.append(q("görselli", "orta", "K3",
 "Haritada Misakımillî'de adı geçen bazı yerler numaralarla gösterilmiştir (1 Batum, 2 Musul, 3 Batı Trakya, 4 Hatay, 5 Kars).\n\n<b>Bu yerlerle ilgili aşağıdaki ifadelerden hangisi Misakımillî kararlarına göre yanlıştır?</b>",
 ["2 numaralı yer, Mondros'ta ordularımızın elinde bulunduğu için millî sınırlar içinde sayılmıştır.", "1 ve 5 numaralı yerler için gerekirse halk oylaması yapılabilecektir.",
  "3 numaralı yerin Yunanistan'a bırakılması kabul edilmiştir.", "4 numaralı yer millî sınırlar içinde sayılmıştır."],
 ["Doğru bilgi: Musul millî sınırlar içindedir.", "Doğru bilgi: Kars ve Batum için halk oylaması öngörülmüştür.", "Doğru bilgi: Hatay millî sınırlar içindedir."],
 "Misakımillî'de Batı Trakya'nın durumunun halk oylamasıyla belirlenmesi istenmiş, hiçbir yerin bir devlete bırakılması kabul edilmemiştir.", "Batı Trakya → halk oylaması.", cevap="C",
 g=("ust", "V01", [], [str(i) for i in range(1, 6)], 40), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 bar · kolay
S.append(q("grafikli", "kolay", "K4",
 "Grafikte 1920'de TBMM için yapılan seçimlerde bazı sancaklardan seçilen temsilci sayıları temsilî olarak verilmiştir.\n\n<b>Grafiğe göre en çok temsilci seçilen sancak ile en az temsilci seçilen sancak arasındaki fark kaçtır?</b>",
 ["2", "3", "4", "5"],
 ["Okuma hatası: Konya ile Sivas karşılaştırılmış.", "Okuma hatası: Ankara değeri ile karıştırılmış.", "Okuma hatası: Ankara değeri fark sanılmış."],
 "Seçimlerin farklı sancaklarda yapılması, TBMM'nin yurdun bütün bölgelerini temsil etmesini sağlamıştır.", "8 − 5 = 3.", cevap="B",
 g=("bar", "Seçilen temsilciler (1920)", SANCAK[0], SANCAK[1], "kişi"), beceri="hesaplama"))

# 5 K5 ikonlu tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda Millî Mücadele'nin hazırlık ve örgütlenme döneminde toplanan bazı kurullar verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Bütün kurullar aynı şehirde toplanmıştır.", "Misakımillî Büyük Millet Meclisi'nde kabul edilmiştir.",
  "Millî iradeye dayanan önemli kararlar farklı şehirlerde alınmıştır.", "Cemiyetler Ankara'da birleştirilmiştir."],
 ["Tablo okuma hatası: Kurullar farklı şehirlerde toplanmıştır.", "Tablo okuma hatası: Misakımillî Mebusan Meclisi'nde kabul edilmiştir.", "Tablo okuma hatası: Cemiyetler Sivas'ta birleştirilmiştir."],
 "Tabloda Sivas, İstanbul ve Ankara'da toplanan kurulların millî iradeye dayanan önemli kararlar aldığı görülmektedir.", "Farklı şehirler, millî kararlar.", cevap="C",
 g=("gk", "tablo_svg", ["Kurul", "Toplandığı yer", "Önemli kararı"],
    [["Sivas Kongresi", "Sivas", "Cemiyetler birleştirildi."], ["Mebusan Meclisi", "İstanbul", "Misakımillî kabul edildi."], ["Büyük Millet Meclisi", "Ankara", "Meclisin üstünde güç yoktur."]], [120, 98, 170]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda Misakımillî'de ele alınan bazı konular, sağ sütununda bu konularla ilgili kararlar karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-b, 3-d, 4-a", "1-b, 2-c, 3-d, 4-a", "1-c, 2-d, 3-b, 4-a", "1-c, 2-b, 3-a, 4-d"],
 ["Karıştırılan karar: Türk yurdu bölünmez, Arap çoğunluklu yerlerde halk oylaması vardır.", "Karıştırılan karar: Boğazlar ticarete açılır, Arap çoğunluklu yerlerde halk oylaması vardır.", "Karıştırılan karar: Kapitülasyonlar kaldırılmalı, Boğazlar ticarete açılmalıdır."],
 "Mondros'ta elimizdeki Türk yurdu bölünmez, Arap çoğunluklu yerlerin geleceği halk oylamasıyla belirlenir, Boğazlar güvenlik şartıyla ticarete açılır, kapitülasyonlar kaldırılmalıdır.", "1-c, 2-b, 3-d, 4-a.", cevap="A",
 g=("ust", "V14", ["Mondros'ta elimizdeki Türk yurdu", "Arap çoğunluklu yerler", "Boğazlar", "Kapitülasyonlar",
                   "Kaldırılmalıdır.", "Halk oylamasıyla belirlenir.", "Bölünmez bir bütündür.", "Güvenlik şartıyla ticarete açılır."], [], 30, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 zaman 6 · orta
S.append(q("görselli", "orta", "K7",
 "Zaman şeridinde Ekim 1919 ile Nisan 1920 arasındaki bazı gelişmeler verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Sivas Kongresi'nin toplanması", "TBMM'nin açılması", "Malta sürgünü", "Misakımillî'nin dünyaya ilan edilmesi"],
 ["Kronoloji: Sivas Kongresi Eylül 1919'dadır.", "Kronoloji: TBMM Nisan 1920'de açılmıştır.", "Kronoloji: Malta sürgünü işgalden sonradır."],
 "Misakımillî 28 Ocak 1920'de kabul edilmiş, 17 Şubat 1920'de ilan edilmiş, İstanbul 16 Mart'ta işgal edilmiştir.", "Kabul → ilan → işgal.", cevap="D",
 g=("ust", "V30", ["Ekim 1919 · Amasya Görüşmeleri", "Ocak 1920 · Mebusan Meclisi toplandı", "28 Ocak 1920 · Misakımillî kabul edildi", "?",
                   "16 Mart 1920 · İstanbul'un işgali", "23 Nisan 1920 · TBMM açıldı"], [], 26),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram 6 · kolay
S.append(q("görselli", "kolay", "K8",
 "Kavram haritasının merkezine “İlk TBMM” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Padişahın onayıyla karar alır", "Yürütme yetkisi padişahtadır", "Kuvvetler ayrılığını uygular", "Meclisin üstünde güç yoktur"],
 ["Ters bilgi: TBMM padişahın onayına bağlı değildir.", "Ters bilgi: Yürütme meclistedir.", "Ters bilgi: TBMM güçler birliğini uygular."],
 "İlk TBMM olağanüstü yetkili, güçler birliğini uygulayan ve üstünde hiçbir güç tanımayan bir meclistir.", "Meclis üstün.", cevap="D",
 g=("ust", "V08", ["Olağanüstü yetkili", "Güçler birliği", "Yeni devletin kurucusu", "Hükûmeti kendi seçer", "?", "Millet iradesine dayanır", "İlk TBMM"], [], 28),
 beceri="sınıflama"))

# 9 K9 D/Y sandık · zor
S.append(q("görselli", "zor", "K9",
 "Görselde 1920 yılında Anadolu'da bir sancakta yapılan seçim canlandırılmıştır.\n\n"
 "I. Görseldeki seçim ulusal egemenlik ilkesinin bir uygulamasıdır.\nII. 1920'de Ankara'da toplanacak meclis için seçimler yapılmıştır.\n"
 "III. Bu seçimlere yalnızca İstanbul halkı katılmıştır.\nIV. Seçilen temsilciler padişahın onayı olmadan göreve başlayamamıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - Y", "D - D - D - Y", "D - Y - Y - Y", "Y - D - Y - D"],
 ["Ters bilgi: Seçimler bütün sancaklarda yapılmıştır.", "Bilgi eksikliği: Ankara'daki meclis için seçim yapılmıştır.", "Ters bilgi: Seçim ulusal egemenliğin uygulamasıdır ve padişah onayı aranmamıştır."],
 "Halkın temsilcilerini seçmesi ulusal egemenliğin uygulamasıdır. 19 Mart genelgesiyle her sancakta seçim yapılmış, seçilenler padişahın onayı aranmadan Ankara'ya gelmiştir.", "D, D, Y, Y.", cevap="A",
 g=("ust", "V06", [], [], 40), beceri="değerlendirme"))

# 10 K10 kart4 · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara TBMM'nin açılışıyla ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru kart: TBMM açıldığında İstanbul işgal altındaydı.", "Doğru kart: TBMM'nin açılmasıyla Temsil Heyeti'nin görevi sona ermiştir.", "Doğru kart: Mustafa Kemal 24 Nisan'da başkan seçilmiştir."],
 "TBMM'nin açılış oturumu İstanbul'da değil, 23 Nisan 1920'de Ankara'da yapılmıştır.", "1. kart yanlış.", cevap="A",
 g=("ust", "V12", ["TBMM'nin açılış oturumu İstanbul'da yapıldı.", "TBMM açıldığında İstanbul işgal altındaydı.",
                   "TBMM'nin açılmasıyla Temsil Heyeti'nin görevi sona erdi.", "Mustafa Kemal 24 Nisan 1920'de TBMM Başkanı seçildi."], [], 30, kart_ek(4)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 H1 belge · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Belgede Mustafa Kemal'in 19 Mart 1920 genelgesinden bir bölüm verilmiştir.\n\n<b>Bu belgeye göre aşağıdakilerden hangisine önem verildiği söylenebilir?</b>",
 ["Meclis üyelerinin padişah tarafından atanmasına", "Meclisin yurdun her yerinden serbestçe seçilen temsilcilerle oluşmasına",
  "Seçimlerin savaş bitene kadar ertelenmesine", "Meclisin İstanbul'da toplanmasına"],
 ["Ters yorum: Üyeler seçimle belirlenecektir.", "Ters yorum: Seçimler en kısa sürede yapılacaktır.", "Ters yorum: Seçilenler Ankara'ya gönderilecektir."],
 "Genelgede her sancaktan beşer üyenin serbestçe ve hızla seçilmesi istenmiştir; bu, meclisin bütün yurdu temsil eden, halkın seçtiği üyelerden oluşmasını amaçlar.", "Her sancaktan seçim.", cevap="B",
 g=("ust", "V33", MART19B, [], 32), kok_tipi="kaynak", beceri="kaynak yorumlama"))

# 12 K11 hipotez-kanıt · zor
S.append(q("bağlam + uzun şıklı", "zor", "K11",
 "Bir öğrenci “Misakımillî, İtilaf devletlerinin Türk yurdunu paylaşma planlarına karşı bir tepkidir.” hipotezini kanıtlamak istemektedir.\n\n<b>Aşağıdakilerden hangisi bu hipotezi en güçlü biçimde destekler?</b>",
 ["Misakımillî'nin İstanbul'da toplanan bir mecliste kabul edilmesi", "Misakımillî'nin kabulünden sonra TBMM'nin açılması",
  "Misakımillî'de azınlık haklarının düzenlenmesi", "Misakımillî'de Türk ve Müslüman çoğunluğun yaşadığı yerlerin bölünemeyeceğinin belirtilmesi"],
 ["Zayıf kanıt: Kabul edildiği yer tepkiyi göstermez.", "İlgisiz kanıt: Sonraki gelişme hipotezi kanıtlamaz.", "Zayıf kanıt: Azınlık hakları paylaşma planına doğrudan karşılık değildir."],
 "Türk yurdunun bölünemeyeceğinin ilan edilmesi, İtilaf devletlerinin paylaşma planlarına doğrudan karşı çıkıldığını gösterir.", "Bölünmezlik → paylaşmaya tepki.", cevap="D",
 kok_tipi="hipotez", beceri="kanıt değerlendirme"))

O = [
 oy("Şemada TBMM'nin açılması ve bazı sonuçları verilmiş, bir kutu boş bırakılmıştır.",
    [("Boş kutuya yazılabilecek bir sonuç yazınız.", 5, "Temsil Heyeti'nin görevi sona erdi / İcra Vekilleri Heyeti kuruldu."),
     ("TBMM'nin açılmasının İstanbul hükûmetiyle ilişkiler açısından anlamını açıklayınız.", 10, "Millet iradesi Ankara'da temsil edilmeye başlanmış, İstanbul hükûmeti millet adına karar alan bir yönetim olmaktan çıkmıştır.")],
    g=("ust", "V17", ["TBMM'nin açılması", "Mücadele tek merkezden yönetildi.", "Millet egemenliği güçlendi.", "?"], [], 30)),
 oy("Görselde Ankara'da 1920'de yayımlanan Hâkimiyet-i Milliye gazetesi canlandırılmıştır.",
    [("Gazetenin adının anlamını yazınız.", 5, "Millî egemenlik."),
     ("Gazetenin TBMM'nin açılışını halka duyurmasının önemini açıklayınız.", 10, "Halk meclisin açıldığını ve kendi iradesinin temsil edildiğini öğrenmiş, Millî Mücadele'ye desteği artmıştır.")],
    g=("ust", "V24", ["Hâkimiyet-i Milliye, Nisan 1920 (temsilî)"], [], 40)),
 oy("Görselde 23 Nisan 1920'de açılan meclisin binası önünde toplanan halk ve askerler canlandırılmıştır.",
    [("Meclisin ilk başkanını yazınız.", 5, "Mustafa Kemal."),
     ("Meclis başkanının aynı zamanda hükûmetin de başkanı olmasını güçler birliği ilkesiyle ilişkilendiriniz.", 10, "Yürütme işlerini yapan kurul meclisten seçilmiş ve meclis başkanına bağlanmıştır; bu, yasama ile yürütmenin mecliste toplandığını gösterir.")],
    g=("ust", "V02", [], [], 40)),
 oy("Grafikte 1920'de TBMM için yapılan seçimlerde bazı sancaklardan seçilen temsilci sayıları temsilî olarak verilmiştir.",
    [("Grafikteki sancaklardan seçilen toplam temsilci sayısını yazınız.", 5, "26."),
     ("Her sancaktan temsilci seçilmesinin önemini açıklayınız.", 10, "Meclis yurdun bütün bölgelerinin iradesini yansıtmış, kararlar bütün milleti temsil etmiştir.")],
    g=("bar", "Seçilen temsilciler (1920)", SANCAK[0], SANCAK[1], "kişi")),
]
if __name__ == "__main__": set_kaydet("6", 7, S, O, tohum=7)
