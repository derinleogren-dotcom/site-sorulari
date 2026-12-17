from arac import *
from ita827_ortak import *
S = []
# 1 K2 gazete bant · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 1921 yazında Ankara'da yayımlanan gazeteler canlandırılmıştır. Gazetelerde, Sivas'ın Zara çevresinde İngilizlerin kışkırtmasıyla çıkan bir ayaklanmanın bastırıldığı haberi yer almaktadır.\n\n<b>Haberde sözü edilen ayaklanma aşağıdakilerden hangisidir?</b>",
 ["Koçgiri ayaklanması", "Delibaş Mehmet ayaklanması", "Çapanoğulları ayaklanması", "Anzavur ayaklanması"],
 ["Karıştırılan yer: Delibaş Mehmet Konya'da ayaklanmıştır.", "Karıştırılan yer: Çapanoğulları Yozgat'ta ayaklanmıştır.", "Karıştırılan yer: Anzavur Balıkesir-Biga çevresinde ayaklanmıştır."],
 "Koçgiri ayaklanması 1921'de Sivas'ın Zara ilçesi çevresinde İngilizlerin kışkırtmasıyla çıkmış ve TBMM kuvvetlerince bastırılmıştır.", "Zara → Koçgiri.", cevap="A",
 g=("ust", "V24", ["Ankara gazeteleri, 1921 (temsilî)"], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Hıyanet-i Vataniye Kanunu ile ilgili şunlar söylenmiştir:\n\nI. TBMM'nin çıkardığı ilk kanunlardandır.\nII. Meclisin meşruluğunu korumayı amaçlamıştır.\nIII. Bu kanunla saltanat kaldırılmıştır.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız II", "I ve II", "I ve III", "II ve III"],
 ["Eksik değerlendirme: I de doğrudur.", "Kronoloji: Saltanat 1922'de ayrı bir kararla kaldırılmıştır.", "Kronoloji: III yanlıştır; I eksik bırakılmıştır."],
 "Hıyanet-i Vataniye Kanunu 29 Nisan 1920'de, meclis açıldıktan altı gün sonra kabul edilmiş ilk kanunlardandır ve meclisin meşruluğuna karşı çıkanları vatan haini saymıştır. Saltanat ise 1 Kasım 1922'de kaldırılmıştır.", "I ve II.", cevap="B",
 beceri="ayırt etme"))

# 3 K3 mahkeme bant · kolay
S.append(q("görselli", "kolay", "K3",
 "Görselde TBMM'nin 1920'de kurduğu İstiklal Mahkemelerinden birinde görülen bir dava canlandırılmıştır.\n\n<b>Aşağıdakilerden hangisi İstiklal Mahkemelerinin özelliklerinden biri değildir?</b>",
 ["Üyeleri TBMM üyeleri arasından seçilmiştir.", "Kararları kesin olup hemen uygulanmıştır.",
  "Askerlikten kaçanları yargılamıştır.", "Üyeleri padişah tarafından atanmıştır."],
 ["Doğru bilgi: Üyeler milletvekilleri arasından seçilmiştir.", "Doğru bilgi: Kararlar kesindir.", "Doğru bilgi: Firariler bu mahkemelerde yargılanmıştır."],
 "İstiklal Mahkemelerinin üyelerini TBMM kendi üyeleri arasından seçmiştir; padişahın bu mahkemelerle bir ilgisi yoktur.", "Padişah atamamıştır.", cevap="D",
 g=("ust", "V25", ["İstiklal Mahkemesi, 1920 (temsilî)"], [], 40), kok_tipi="olumsuz", beceri="kavram bilgisi"))

# 4 K4 bar · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte 1920'de çıkan bazı ayaklanmaların sürdüğü gün sayısı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre Çapanoğulları ayaklanması, Delibaş Mehmet ayaklanmasından kaç gün daha uzun sürmüştür?</b>",
 ["15", "20", "30", "45"],
 ["Okuma hatası: Düzce ile Çapanoğulları karşılaştırılmış.", "Hesap hatası: Çıkarma yanlış yapılmış.", "Okuma hatası: Düzce değeri alınmış."],
 "Ayaklanmalar kısa sürede bastırılsa da TBMM'nin kuvvetlerini cepheden çekmesine yol açmıştır.", "60 − 30 = 30.", cevap="C",
 g=("bar", "Ayaklanmaların süresi (temsilî)", SURE[0], SURE[1], "gün"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda TBMM'nin 1920'de karşılaştığı bazı sorunlar ve bu sorunlara karşı aldığı tedbirler verilmiştir.\n\n<b>Tablodaki bilgilerden aşağıdakilerden hangisine ulaşılamaz?</b>",
 ["Tedbirler 1920 yılı içinde alınmıştır.", "TBMM farklı sorunlara farklı tedbirlerle karşılık vermiştir.",
  "Bu tedbirler sayesinde Sakarya Savaşı kazanılmıştır.", "Firarilik sorununa karşı yargı yoluna başvurulmuştur."],
 ["Tablodan çıkar: Tarih sütunundaki bütün tarihler 1920'dir.", "Tablodan çıkar: Her soruna ayrı bir tedbir alınmıştır.", "Tablodan çıkar: Firarilik İstiklal Mahkemeleriyle karşılanmıştır."],
 "Tabloda Sakarya Savaşı'yla ilgili hiçbir bilgi yoktur; bu nedenle bu yargıya tablodan ulaşılamaz.", "Sakarya tabloda yok.", cevap="C",
 g=("gk", "tablo_svg", ["Tarih", "Sorun", "Alınan tedbir"],
    [["Nisan 1920", "İstanbul fetvası", "Ankara fetvası"], ["29 Nisan 1920", "Meclise karşı çıkanlar", "Hıyanet-i Vataniye Kanunu"],
     ["Eylül 1920", "Askerlikten kaçma", "İstiklal Mahkemeleri"]], [100, 130, 158]),
 kok_tipi="olumsuz", beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada TBMM'ye karşı çıkan bazı ayaklanmalar ve çıktıkları yerler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-a, II-b, III-c", "I-a, II-c, III-b", "I-b, II-c, III-a", "I-c, II-a, III-b"],
 ["Karıştırılan yer: Pontus Rumları Karadeniz kıyılarında ayaklanmıştır.", "Karıştırılan yer: Koçgiri ayaklanması Sivas-Zara çevresindedir.", "Karıştırılan yer: Koçgiri Karadeniz kıyısında değildir."],
 "Koçgiri ayaklanması Sivas-Zara çevresinde, Pontus Rumlarının ayaklanması Karadeniz kıyılarında, Delibaş Mehmet ayaklanması Konya'da çıkmıştır.", "I-a, II-c, III-b.", cevap="B",
 g=("gk", "eslestir", [("I", "Koçgiri ayaklanması"), ("II", "Pontus Rum ayaklanmaları"), ("III", "Delibaş Mehmet ayaklanması")],
    [("a", "Sivas-Zara çevresi"), ("b", "Konya"), ("c", "Karadeniz kıyıları")], "Ayaklanma", "Yer"),
 kok_tipi="eşleştirme", beceri="harita bilgisi"))

# 7 K7 sıralama · orta
S.append(q("öncüllü", "orta", "K7",
 "Aşağıda Millî Mücadele dönemindeki bazı gelişmeler karışık olarak verilmiştir:\n\nI. Koçgiri ayaklanmasının bastırılması\nII. Birinci Anzavur ayaklanmasının çıkması\nIII. Kuvâ-yı İnzibatiye'nin kurulması\nIV. Delibaş Mehmet ayaklanmasının çıkması\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - III - IV - I", "III - II - IV - I", "II - IV - III - I", "II - III - I - IV"],
 ["Kronoloji: Birinci Anzavur ayaklanması (1919) Kuvâ-yı İnzibatiye'den (Nisan 1920) öncedir.", "Kronoloji: Kuvâ-yı İnzibatiye (Nisan 1920) Delibaş Mehmet ayaklanmasından (Ekim 1920) öncedir.", "Kronoloji: Koçgiri 1921'de bastırılmıştır, en sondadır."],
 "Birinci Anzavur ayaklanması Ekim 1919'da çıkmış, Kuvâ-yı İnzibatiye Nisan 1920'de kurulmuş, Delibaş Mehmet Ekim 1920'de ayaklanmış, Koçgiri ayaklanması ise 1921'de bastırılmıştır.", "II → III → IV → I.", cevap="A",
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram4 · kolay
S.append(q("görselli", "kolay", "K8",
 "Kavram haritasının merkezine “Delibaş Mehmet ayaklanması” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Pontus devleti kurmayı amaçladı", "TBMM kuvvetlerince bastırıldı", "Çerkez Ethem tarafından çıkarıldı", "Doğu Anadolu'da görüldü"],
 ["Karıştırılan ayaklanma: Pontus devleti Rumların amacıdır.", "Karıştırılan ayaklanma: Çerkez Ethem Kütahya'da ayrı bir ayaklanma çıkarmıştır.", "Karıştırılan yer: Delibaş Mehmet Konya'da ayaklanmıştır."],
 "Delibaş Mehmet, İstanbul hükûmetinin kışkırtmasıyla Ekim 1920'de Konya'da ayaklanmış, ayaklanma TBMM kuvvetlerince bastırılmıştır.", "TBMM bastırdı.", cevap="B",
 g=("ust", "V15", ["Konya'da çıktı", "Ekim 1920", "İstanbul hükûmetince kışkırtıldı", "?", "Delibaş Mehmet ayaklanması"], [], 28),
 beceri="sınıflama"))

# 9 K9 D/Y ajans ağı · zor
S.append(q("görselli", "zor", "K9",
 "Görselde Anadolu Ajansı'nın 1920'deki haber ağı temsilî olarak gösterilmiştir.\n\n"
 "I. Ajans TBMM açılmadan önce kurulmuştur.\nII. Haberleri telgraf hatlarıyla Anadolu'nun farklı yerlerine ulaştırmıştır.\n"
 "III. Ajans İstanbul hükûmetinin yayın organı olarak çalışmıştır.\nIV. Millî Mücadele'yi dünya kamuoyuna duyurmayı da amaçlamıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - D", "D - Y - Y - D", "Y - D - Y - D", "D - D - D - Y"],
 ["Bilgi eksikliği: Ajans haberleri telgrafla iletmiştir.", "Kronoloji: Ajans 6 Nisan 1920'de, TBMM'den önce kurulmuştur.", "Kavram yanılgısı: Ajans Millî Mücadele'nin sesidir, İstanbul'un yayın organı değildir."],
 "Anadolu Ajansı 6 Nisan 1920'de, TBMM'den önce kurulmuştur (D). Haberleri telgrafla yaymıştır (D). İstanbul hükûmetinin değil, Millî Mücadele'nin yayın organıdır (Y). Millî Mücadele'yi dünyaya duyurmayı da amaçlamıştır (D).", "D, D, Y, D.", cevap="A",
 g=("ust", "V05", [], [], 40), beceri="değerlendirme"))

# 10 K10 hata kart5 · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara TBMM'ye karşı çıkan ayaklanmaların sonuçları yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["2", "3", "4", "5"],
 ["Doğru bilgi: Ayaklanmalarda can ve mal kaybı yaşanmıştır.", "Doğru bilgi: Ayaklanmalar düzenli ordu ihtiyacını göstermiştir.", "Doğru bilgi: Yunan ilerleyişi kolaylaşmıştır."],
 "Ayaklanmalar TBMM'nin kuvvetlerini bölmüş, Batı Cephesi'ndeki kuvvetlerin azalmasına yol açmıştır; kuvvetlerin artması söz konusu değildir.", "5 yanlış.", cevap="D",
 g=("ust", "V12", ["Kardeş kavgası yaşandı.", "Can ve mal kaybı oldu.", "Düzenli ordu ihtiyacı anlaşıldı.",
                   "Yunan ilerleyişi kolaylaştı.", "Batı Cephesi'ndeki kuvvetler arttı."], [], 28, kart_ek(5)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 K11 hipotez-kanıt · zor
S.append(q("bağlam + uzun şıklı", "zor", "K11",
 "Görselde 1920'de bir camide halkın bilgilendirildiği temsilî olarak canlandırılmıştır. Bir tarihçi şu hipotezi ileri sürmüştür: “İstanbul'da verilen fetva, ayaklanmaların yayılmasında etkili olmuştur.”\n\n<b>Aşağıdakilerden hangisi bu hipotezi destekleyen bir kanıttır?</b>",
 ["Anadolu Ajansı'nın Nisan 1920'de kurulması", "TBMM'nin Ankara'da açılması",
  "Düzenli ordunun 1920 sonunda kurulmaya başlanması", "Ankara fetvası duyurulduktan sonra bazı bölgelerde ayaklanmalara katılımın azalması"],
 ["İlgisiz kanıt: Ajansın kurulması fetvanın etkisini göstermez.", "İlgisiz kanıt: Meclisin açılması fetvanın etkisini göstermez.", "İlgisiz kanıt: Düzenli ordu fetvayla doğrudan ilgili değildir."],
 "İstanbul fetvasına karşı Ankara fetvası duyurulduktan sonra ayaklanmalara katılımın azalması, dinî gerekçeli kışkırtmanın ayaklanmalarda etkili olduğunu gösterir; bu da hipotezi destekler.", "Karşı fetva → katılım azaldı.", cevap="D",
 g=("ust", "V26", ["Bir camide halk, 1920 (temsilî)"], [], 40), kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 12 K13 görüş · zor
S.append(q("görselli", "zor", "K13",
 "Görseldeki öğrenciler (soldan sağa Defne, Ali ve Elif) İstiklal Mahkemeleri hakkında konuşmaktadır.\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
 ["Yalnız Defne", "Defne ve Ali", "Defne ve Elif", "Ali ve Elif"],
 ["Eksik değerlendirme: Elif'in söylediği de doğrudur.", "Hatalı bilgi kabulü: Kararlar kesindir, Divan-ı Harp'e onaylatılmaz.", "Hatalı bilgi kabulü: Ali'nin söylediği yanlıştır."],
 "Milletvekillerinin yargılama da yapması güçler birliğinin bir örneğidir (Defne doğru). Kararlar kesindir ve İstanbul'daki Divan-ı Harp'le ilgisi yoktur (Ali yanlış). Mahkemeler firarileri cezalandırarak orduda disiplini sağlamıştır (Elif doğru).", "Defne ve Elif.", cevap="C",
 g=("ust", "V11", ["Mahkemeler güçler birliği ilkesinin bir örneğidir.", "Kararları İstanbul'daki Divan-ı Harp'e onaylatılırdı.", "Mahkemeler orduda disiplinin sağlanmasına katkı sundu."], [], 30),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Görselde 1920'de İstanbul'da yayımlanan gazeteler canlandırılmıştır. Bu gazetelerin bir kısmı Millî Mücadele aleyhine yayın yapmıştır.",
    [("Millî Mücadele'yi desteklemek için Ocak 1920'de Ankara'da yayın hayatına başlayan gazetenin adını yazınız.", 5, "Hâkimiyet-i Milliye."),
     ("İstanbul basınının olumsuz yayınlarına karşı Anadolu'da yürütülen basın ve haberleşme faaliyetlerinin ayaklanmalarla mücadeleye katkısını açıklayınız.", 10, "Hâkimiyet-i Milliye ve Anadolu Ajansı gibi yayınlar doğru haberleri halka ulaştırmış, İstanbul basınının yanlış haberlerinin etkisini kırmış ve halkın TBMM'ye bağlılığını artırmıştır.")],
    g=("ust", "V24", ["İstanbul gazeteleri, 1920 (temsilî)"], [], 40)),
 oy("Çerkez Ethem, Kuvâ-yı Millîye döneminde Anzavur ve Çapanoğulları ayaklanmalarının bastırılmasında görev almış; ancak 1920 sonunda TBMM'ye karşı ayaklanmıştır.",
    [("Çerkez Ethem'in TBMM'ye karşı ayaklanmasının temel nedenini yazınız.", 5, "Kuvvetlerinin düzenli orduya katılmasını kabul etmemesi / kendi gücünü kaybetmek istememesi."),
     ("Bu ayaklanmanın bastırılmasının TBMM'nin otoritesine etkisini açıklayınız.", 10, "Ayaklanmanın bastırılmasıyla TBMM'nin emirlerine uymayan düzensiz kuvvet kalmamış, bütün kuvvetler düzenli ordu çatısında toplanmış ve TBMM'nin otoritesi güçlenmiştir.")]),
 oy("Grafikte 1920 yılında TBMM'nin askerî gücünün kullanıldığı alanlar temsilî olarak verilmiştir.",
    [("Grafiğe göre iç ayaklanmalara ayrılan payı yazınız.", 5, "%40."),
     ("Askerî gücün önemli bir bölümünün iç ayaklanmalara ayrılmasının Batı Cephesi'ne etkisini açıklayınız.", 10, "Batı Cephesi'ne yeterli kuvvet gönderilememiş, Yunan ordusu 1920 yazında Bursa ve Uşak'a kadar ilerleyebilmiştir.")],
    g=("pasta", "Askerî gücün dağılımı (temsilî)", GUC)),
 oy("Görselde 1920'de TBMM'deki bir oturum canlandırılmıştır. TBMM bu dönemde yasama, yürütme ve yargı yetkilerini kendinde toplamıştır.",
    [("TBMM'nin ayaklanmalara karşı yasama yetkisini kullanarak aldığı bir tedbiri yazınız.", 5, "Hıyanet-i Vataniye Kanunu'nun çıkarılması / Firariler Hakkında Kanun."),
     ("Bütün yetkilerin mecliste toplanmasının olağanüstü savaş koşullarında sağladığı yararı açıklayınız.", 10, "Kararlar hızlı alınıp hemen uygulanabilmiş, kanun çıkarma, uygulama ve yargılama aynı merkezden yürütüldüğü için ayaklanmalara karşı etkili ve çabuk önlem alınabilmiştir.")],
    g=("ust", "V22", ["TBMM, 1920 (temsilî)"], [], 40)),
]
if __name__ == "__main__": set_kaydet("7", 7, S, O, tohum=7)
