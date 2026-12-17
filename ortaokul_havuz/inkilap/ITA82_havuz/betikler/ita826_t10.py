from arac import *
from ita826_ortak import *
S = []
# 1 K2 istasyon · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Nisan 1920'de Ankara'ya gelen milletvekillerini karşılayan halk canlandırılmıştır. Bu milletvekilleri olağanüstü yetkili bir meclise katılacaktır.\n\n<b>Meclisin olağanüstü yetkilerle toplanmasının nedeni aşağıdakilerden hangisidir?</b>",
 ["Padişahın bu yetkileri meclise devretmesi", "Savaş ve işgal koşullarında hızlı karar alınması gerekmesi", "İtilaf devletlerinin bu yetkileri onaylaması", "Mebusan Meclisi'nin çalışmalarını sürdürmesi"],
 ["Ters bilgi: Yetki padişahtan alınmamıştır.", "Ters bilgi: İtilaf devletleri meclise karşıdır.", "Ters bilgi: Mebusan Meclisi dağıtılmıştır."],
 "Ülke işgal altında olduğu ve savaş sürdüğü için meclis yasama ve yürütme yetkilerini kendinde toplayarak hızlı karar almayı amaçlamıştır.", "Savaş koşulları → olağanüstü yetki.", cevap="B",
 g=("ust", "V28", ["Ankara, Nisan 1920 (temsilî)"], [], 40), beceri="neden-sonuç"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Misakımillî ile ilgili şu yorumlar yapılmıştır:\n\nI. Millî Mücadele'nin hedeflerini belirlemiştir.\nII. Halk oylaması kararlarıyla halkın iradesine önem vermiştir.\nIII. Yabancı devletlerin ekonomik ayrıcalıklarını kabul etmiştir.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "Yalnız II", "I ve II", "I, II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Eksik değerlendirme: I de doğrudur.", "Ters yorum: Misakımillî kapitülasyonları reddeder."],
 "Misakımillî Millî Mücadele'nin hedeflerini belirlemiş, halk oylamasıyla halkın iradesine önem vermiştir; kapitülasyonları ise reddetmiştir.", "I ve II.", cevap="C",
 beceri="yorumlama"))

# 3 K3 olumsuz · orta
S.append(q("bağlam", "orta", "K3",
 "TBMM 24 Nisan 1920'de, yeni yönetimin temel esaslarını belirleyen bazı kararlar almıştır.\n\n<b>Aşağıdakilerden hangisi bu kararlardan biri değildir?</b>",
 ["Hükûmet kurmak zorunludur.", "Meclisin üstünde bir güç yoktur.", "Geçici bir hükûmet başkanı tanımak doğru değildir.", "Yürütme yetkisi padişaha aittir."],
 ["Doğru karar: Hükûmet kurmak zorunlu sayılmıştır.", "Doğru karar: Meclisin üstünde güç tanınmamıştır.", "Doğru karar: Geçici hükûmet başkanı reddedilmiştir."],
 "24 Nisan kararlarına göre yasama ve yürütme yetkisi meclistedir; yürütme yetkisi padişaha bırakılmamıştır.", "Yürütme → Meclis'te.", cevap="D",
 kok_tipi="olumsuz", beceri="ayırt etme"))

# 4 K4 çizgi · kolay
S.append(q("grafikli", "kolay", "K4",
 "Grafikte Ankara'da yayımlanan Hâkimiyet-i Milliye gazetesinin 1920'deki aylık satış adedi temsilî olarak verilmiştir.\n\n<b>Grafiğe göre Mart'tan Nisan'a satış adedi kaç artmıştır?</b>",
 ["400", "600", "800", "1000"],
 ["Okuma hatası: Şubat-Mart artışı alınmış.", "Hesap hatası: Çıkarma yanlış yapılmış.", "Hesap hatası: Çıkarma yanlış yapılmış."],
 "TBMM'nin açıldığı Nisan ayında gazeteye ilginin artması, halkın meclisin açılışını yakından izlediğini gösterir.", "2000 − 1200 = 800.", cevap="C",
 g=("cizgi", "Hâkimiyet-i Milliye satışları (1920)", GAZ[0], [("Satış", GAZ[1], 2)], "adet"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda Mustafa Kemal'in 1919-1920 yıllarındaki bazı görevleri verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Mustafa Kemal'in görevleri zamanla resmî askerî görevden millet iradesine dayanan görevlere dönüşmüştür.", "Mustafa Kemal bütün görevlerine padişah tarafından atanmıştır.",
  "Mustafa Kemal TBMM Başkanı olmadan önce Temsil Heyeti'nde görev almamıştır.", "Mustafa Kemal'in görevlerinin hepsi askerî niteliktedir."],
 ["Tablo okuma hatası: Temsil Heyeti ve TBMM başkanlığı seçimle gelmiştir.", "Tablo okuma hatası: Temsil Heyeti Başkanlığı TBMM'den öncedir.", "Tablo okuma hatası: Milletvekilliği ve başkanlık askerî görev değildir."],
 "Mustafa Kemal önce padişahın atadığı 9. Ordu Müfettişi olmuş; sonra kongrelerce Temsil Heyeti Başkanı, halkça milletvekili ve meclisçe TBMM Başkanı seçilmiştir.", "Atama → seçim.", cevap="A",
 g=("gk", "tablo_svg", ["Tarih", "Mustafa Kemal'in görevi", "Görevi veren"],
    [["Mayıs 1919", "9. Ordu Müfettişi", "İstanbul hükûmeti"], ["Ağustos 1919", "Temsil Heyeti Başkanı", "Erzurum Kongresi"],
     ["Aralık 1919", "Erzurum milletvekili", "Halk (seçim)"], ["Nisan 1920", "TBMM Başkanı", "TBMM üyeleri"]], [100, 158, 130]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme 5+5 · orta
S.append(q("görselli", "orta", "K6",
 "Şemanın sol sütununda bazı kavramlar, sağ sütununda bu kavramların açıklamaları karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-a, 3-b, 4-e, 5-d", "1-a, 2-c, 3-b, 4-e, 5-d", "1-c, 2-a, 3-d, 4-e, 5-b", "1-c, 2-b, 3-a, 4-e, 5-d"],
 ["Karıştırılan kavram: Misakımillî ile gazete yer değiştirmiş.", "Karıştırılan kavram: Temsil Heyeti ile 19 Mart genelgesi yer değiştirmiş.", "Karıştırılan kavram: Gazete ile Temsil Heyeti yer değiştirmiş."],
 "Misakımillî millî sınırları belirleyen kararlardır; Hâkimiyet-i Milliye Ankara'da yayımlanan gazetedir; Temsil Heyeti kongre kararlarını yürüten kuruldur; Malta milletvekillerinin sürüldüğü adadır; 19 Mart genelgesi Ankara'da seçim çağrısıdır.", "1-c, 2-a, 3-b, 4-e, 5-d.", cevap="A",
 g=("ust", "V32", ["Misakımillî", "Hâkimiyet-i Milliye", "Temsil Heyeti", "Malta", "19 Mart genelgesi",
                   "Ankara'da yayımlanan gazete", "Kongre kararlarını yürüten kurul", "Millî sınırları belirleyen kararlar",
                   "Ankara'da seçim çağrısı", "Milletvekillerinin sürüldüğü ada"], [], 26, eslestir_ek(5)),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 zaman 6 · kolay
S.append(q("görselli", "kolay", "K7",
 "Zaman şeridinde Mayıs 1919 ile Ağustos 1920 arasındaki bazı gelişmeler verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["TBMM'nin açılışı", "Amasya Genelgesi", "Erzurum Kongresi", "Havza Genelgesi"],
 ["Kronoloji: Amasya Genelgesi Haziran 1919'dadır.", "Kronoloji: Erzurum Kongresi 1919 yazındadır.", "Kronoloji: Havza Genelgesi Mayıs 1919'dadır."],
 "Misakımillî (Ocak 1920) ile hükûmetin kurulması (Mayıs 1920) arasında TBMM 23 Nisan 1920'de açılmıştır.", "Ocak → Nisan → Mayıs.", cevap="A",
 g=("ust", "V30", ["Mayıs 1919 · Samsun'a çıkış", "Eylül 1919 · Sivas Kongresi", "Ocak 1920 · Misakımillî", "?", "Mayıs 1920 · Hükûmet kuruldu", "Ağustos 1920 · Sevr"], [], 28),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 boşluk · kolay
S.append(q("bağlam", "kolay", "K8",
 "TBMM'de yürütme işlerini yapmak üzere meclis üyeleri arasından seçilen kurula ---- denir.\n\n<b>Bu cümledeki boşluğa aşağıdakilerden hangisi getirilmelidir?</b>",
 ["Temsil Heyeti", "İcra Vekilleri Heyeti", "Mebusan Meclisi", "Kuvâ-yı Millîye"],
 ["Karıştırılan kurul: Temsil Heyeti kongrelerde seçilmiştir.", "Karıştırılan kurul: Mebusan Meclisi İstanbul'daki meclistir.", "Karıştırılan kavram: Kuvâ-yı Millîye millî kuvvetlerdir."],
 "TBMM, yürütme işleri için 3 Mayıs 1920'de kendi üyeleri arasından İcra Vekilleri Heyeti'ni seçmiştir.", "İcra Vekilleri Heyeti.", cevap="B",
 beceri="kavram bilgisi"))

# 9 K9 D/Y kale · zor
S.append(q("görselli", "zor", "K9",
 "Görselde Büyük Millet Meclisinin açılış gününde Ankara'da toplanan halk canlandırılmıştır.\n\n"
 "I. Meclisin açıldığı şehir aynı zamanda Temsil Heyeti'nin merkeziydi.\nII. Açılıştan sonra Millî Mücadele'yi meclis yönetmiştir.\n"
 "III. Meclis açılmadan önce Misakımillî kabul edilmişti.\nIV. Açılıştan hemen sonra İstanbul hükûmeti TBMM'yi tanımıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - Y", "D - Y - D - Y", "Y - D - D - Y", "D - D - D - Y"],
 ["Kronoloji: Misakımillî TBMM'den önce kabul edilmiştir.", "Bilgi eksikliği: Mücadeleyi meclis yönetmiştir.", "Bilgi eksikliği: Ankara Temsil Heyeti'nin merkeziydi."],
 "Ankara Aralık 1919'dan beri Temsil Heyeti'nin merkeziydi; TBMM açıldıktan sonra mücadeleyi meclis yönetmiş, Misakımillî ise önceden kabul edilmişti. İstanbul hükûmeti TBMM'yi tanımamış, ona karşı çıkmıştır.", "D, D, D, Y.", cevap="D",
 g=("ust", "V23", ["Ankara, 23 Nisan 1920 (temsilî)"], [], 40), beceri="değerlendirme"))

# 10 K10 iraksak hata · orta
S.append(q("görselli", "orta", "K10",
 "Şemada TBMM'nin açılması ve bu olaya bağlanan bazı sonuçlar verilmiştir.\n\n<b>Şemadaki sonuçlarla ilgili aşağıdakilerden hangisi doğrudur?</b>",
 ["Yalnızca “Millî Mücadele tek merkezden yönetildi.” sonucu yanlıştır.", "Yalnızca “Ulusal egemenlik güçlendi.” sonucu yanlıştır.",
  "Şemadaki sonuçların hepsi doğrudur.", "Yalnızca “Temsil Heyeti'nin görevleri artırıldı.” sonucu yanlıştır."],
 ["Doğru sonuç: Mücadele meclis tarafından yönetilmiştir.", "Doğru sonuç: Ulusal egemenlik güçlenmiştir.", "Eksik değerlendirme: Temsil Heyeti'nin görevi sona ermiştir."],
 "TBMM'nin açılmasıyla Temsil Heyeti'nin görevleri artmamış, sona ermiştir; yetkiler meclise geçmiştir.", "Temsil Heyeti → görev sona erdi.", cevap="D",
 g=("ust", "V17", ["TBMM'nin açılması", "Millî Mücadele tek merkezden yönetildi.", "Ulusal egemenlik güçlendi.", "Temsil Heyeti'nin görevleri artırıldı."], [], 30),
 kok_tipi="hata", beceri="neden-sonuç"))

# 11 Tip3c varsayım · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3c",
 "Son Osmanlı Mebusan Meclisi, İstanbul'un işgali üzerine çalışamaz hâle gelmiş ve dağıtılmıştır.\n\n<b>İstanbul işgal edilmeseydi ve Mebusan Meclisi çalışmalarını serbestçe sürdürseydi aşağıdakilerden hangisinin gerçekleşmesi en olası olurdu?</b>",
 ["Misakımillî hiç kabul edilmezdi.", "Ankara'da olağanüstü yetkili yeni bir meclis açılmasına gerek kalmayabilirdi.",
  "İtilaf devletleri Mondros'u imzalamazdı.", "Sivas Kongresi toplanmazdı."],
 ["Kronoloji: Misakımillî işgalden önce kabul edilmişti.", "Kronoloji: Mondros 1918'de imzalanmıştı.", "Kronoloji: Sivas Kongresi 1919'da toplanmıştı."],
 "TBMM, millet iradesini temsil eden Mebusan Meclisi dağıtıldığı için açılmıştır; meclis çalışabilseydi yeni bir meclise ihtiyaç duyulmayabilirdi.", "Meclis çalışsaydı → yeni meclis gerekmezdi.", cevap="B",
 kok_tipi="varsayım", beceri="varsayım"))

# 12 K13 görüş · zor
S.append(q("görselli", "zor", "K13",
 "Görselde TBMM'nin ilk günlerinde iki milletvekilinin önerileri canlandırılmıştır.\n\n<b>TBMM'nin 24 Nisan 1920 kararlarına göre bu önerilerle ilgili aşağıdakilerden hangisi söylenebilir?</b>",
 ["Yalnızca soldaki milletvekilinin önerisi kararlarla uyumludur.", "İki öneri de kararlarla uyumludur.",
  "Yalnızca sağdaki milletvekilinin önerisi kararlarla uyumludur.", "İki öneri de kararlara aykırıdır."],
 ["Ters yorum: Padişahın yerine vekil atanması reddedilmiştir.", "Eksik değerlendirme: Soldaki öneri reddedilmiştir.", "Eksik değerlendirme: Sağdaki öneri kabul edilmiştir."],
 "24 Nisan kararlarında hükûmet kurmanın zorunlu olduğu kabul edilmiş, padişahın yerine vekil koymak ise doğru bulunmamıştır.", "Sağdaki uyumlu.", cevap="C",
 g=("ust", "V04", ["Padişahın yerine bir vekil atanmalıdır.", "Hükûmeti meclis kurmalıdır."], [], 32),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Grafikte Ankara'da yayımlanan Hâkimiyet-i Milliye gazetesinin 1920'deki aylık satış adedi temsilî olarak verilmiştir.",
    [("Ocak'tan Nisan'a satış adedinin kaç arttığını yazınız.", 5, "1500."),
     ("Gazetenin Millî Mücadele'deki önemini açıklayınız.", 10, "Meclisin kararlarını ve cepheden haberleri halka ulaştırmış, halkın mücadeleye desteğini artırmıştır.")],
    g=("cizgi", "Hâkimiyet-i Milliye satışları (1920)", GAZ[0], [("Satış", GAZ[1], 2)], "adet")),
 oy("Şemada yeni meclisin Ankara'da toplanmasının nedenleri verilmiş, bir kutu boş bırakılmıştır.",
    [("Boş kutuya yazılabilecek bir neden yazınız.", 5, "Batı Cephesi'ne yakın olması / telgraf bağlantısı."),
     ("Meclisin işgal altındaki bir şehirde toplanmasının sakıncasını açıklayınız.", 10, "Meclis işgalcilerin baskısı altında serbestçe karar alamaz, üyeleri tutuklanabilir ya da sürgün edilebilirdi.")],
    g=("ust", "V15", ["İşgal altında olmaması", "Demiryolu bağlantısı", "?", "Temsil Heyeti'nin merkezi olması", "Meclisin Ankara'da toplanması"], [], 30)),
 oy("Misakımillî Ocak 1920'de İstanbul'da kabul edilmiş, TBMM Nisan 1920'de Ankara'da açılmıştır.",
    [("TBMM'nin Misakımillî'ye bağlılığını gösteren bir durum yazınız.", 5, "Misakımillî sınırlarını Millî Mücadele'nin hedefi saymıştır."),
     ("Misakımillî ve TBMM'yi “tam bağımsızlık” ilkesiyle ilişkilendiriniz.", 10, "Misakımillî kapitülasyonları ve yabancı denetimini reddetmiş; TBMM de hiçbir yabancı gücü ve padişahı kendi üstünde tanımayarak bu hedefi uygulamaya koymuştur.")]),
]
if __name__ == "__main__": set_kaydet("6", 10, S, O, tohum=10)
