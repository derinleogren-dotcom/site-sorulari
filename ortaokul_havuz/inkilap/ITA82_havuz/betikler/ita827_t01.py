from arac import *
from ita827_ortak import *
S = []
# 1 K2 mahkeme · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde TBMM'nin 1920'de kurduğu, kararları kesin olan ve hemen uygulanan bir mahkeme canlandırılmıştır.\n\n<b>Görselde canlandırılan mahkeme aşağıdakilerden hangisidir?</b>",
 ["İstiklal Mahkemeleri", "Divan-ı Harp", "Anayasa Mahkemesi", "Uluslararası Adalet Divanı"],
 ["Karıştırılan kurum: Divan-ı Harp İstanbul hükûmetinin askerî mahkemesidir.", "Kronoloji: Anayasa Mahkemesi 1961'de kurulmuştur.", "İlgisiz kurum: Uluslararası bir mahkemedir."],
 "TBMM, ayaklanmaları önlemek ve firarileri yargılamak için Eylül 1920'de İstiklal Mahkemelerini kurmuştur.", "İstiklal Mahkemeleri.", cevap="A",
 g=("ust", "V03", [], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · kolay
S.append(q("öncüllü", "kolay", "K1",
 "TBMM'ye karşı çıkan ayaklanmaların nedenleriyle ilgili şunlar söylenmiştir:\n\nI. İstanbul hükûmeti halkı TBMM'ye karşı kışkırtmıştır.\nII. İtilaf devletleri ayaklanmaları desteklemiştir.\nIII. TBMM halkı bütün vergilerden muaf tutmuştur.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Eksik değerlendirme: İtilaf kışkırtması da nedendir.", "Ters bilgi: TBMM halkı vergilerden muaf tutmamıştır.", "Ters bilgi: III yanlıştır."],
 "Ayaklanmalar İstanbul hükûmetinin ve İtilaf devletlerinin kışkırtmalarıyla çıkmıştır. TBMM'nin halkı vergiden muaf tutması diye bir durum yoktur.", "I ve II.", cevap="B",
 beceri="neden-sonuç"))

# 3 K3 harita · orta
S.append(q("görselli", "orta", "K3",
 f"Haritada TBMM'ye karşı ayaklanmaların çıktığı bazı yerler numaralarla gösterilmiştir {HARITA7}.\n\n<b>Aşağıdaki eşleştirmelerden hangisi yanlıştır?</b>",
 ["1 – Anzavur Ayaklanması'nın çıktığı bölge", "4 – Çapanoğulları Ayaklanması'nın çıktığı yer", "7 – Çerkez Ethem Ayaklanması'nın yaşandığı bölge", "6 – Pontus Rumlarının ayaklandığı yer"],
 ["Doğru eşleştirme: Anzavur Biga-Balıkesir çevresinde ayaklanmıştır.", "Doğru eşleştirme: Çapanoğulları Yozgat'ta ayaklanmıştır.", "Doğru eşleştirme: Çerkez Ethem Kütahya çevresinde ayaklanmıştır."],
 "Pontus Rumları Karadeniz kıyılarında ayaklanmıştır; Bozkır (6) ise İstanbul hükûmetinin kışkırtmasıyla çıkan Bozkır Ayaklanması'nın yeridir.", "Pontus → Karadeniz.", cevap="D",
 g=("ust", "V01", [], [str(i) for i in range(1, 8)], 36), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 bar · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte TBMM'ye karşı çıkan ayaklanmaların nedenlerine göre sayıları temsilî olarak verilmiştir.\n\n<b>Grafiğe göre İstanbul hükûmeti ve İtilaf devletlerinin kışkırtmasıyla çıkan ayaklanmalar, diğer iki türün toplamından kaç fazladır?</b>",
 ["3", "4", "5", "6"],
 ["Hesap hatası: Toplama eksik yapılmış.", "Hesap hatası: Çıkarma yanlış yapılmış.", "Hesap hatası: Yalnızca azınlık ayaklanmaları çıkarılmış."],
 "Ayaklanmaların büyük bölümü İstanbul hükûmeti ve İtilaf devletlerinin kışkırtmasıyla çıkmıştır.", "12 − (5 + 2) = 5.", cevap="C",
 g=("bar", "Ayaklanmaların nedenleri", AYK[0], AYK[1], "ayaklanma"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda TBMM'nin ayaklanmalara karşı aldığı bazı tedbirler verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Ayaklanmalara karşı hukuki, dinî ve haberleşmeyle ilgili tedbirler birlikte alınmıştır.", "Tedbirlerin hepsi TBMM açılmadan önce alınmıştır.",
  "Tedbirler yalnızca askerî alanda alınmıştır.", "İstiklal Mahkemeleri bütün tedbirlerden önce kurulmuştur."],
 ["Tablo okuma hatası: Anadolu Ajansı dışındakiler TBMM'den sonradır.", "Tablo okuma hatası: Tabloda askerî tedbir yoktur.", "Tablo okuma hatası: İstiklal Mahkemeleri en son kurulmuştur."],
 "Tabloda kanun ve mahkeme (hukuki), fetva (dinî) ve ajans (haberleşme) tedbirleri bir arada görülmektedir.", "Çok yönlü tedbirler.", cevap="A",
 g=("gk", "tablo_svg", ["Tedbir", "Tarih", "Amacı"],
    [["Anadolu Ajansı", "Nisan 1920", "Halkı doğru bilgilendirmek"], ["Hıyanet-i Vataniye Kanunu", "Nisan 1920", "Meclise karşı çıkanları cezalandırmak"],
     ["Ankara müftülerinin fetvası", "Nisan 1920", "İstanbul fetvasının etkisini kırmak"], ["İstiklal Mahkemeleri", "Eylül 1920", "Kararları hızla uygulamak"]], [130, 84, 174]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme 3+3 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda TBMM'nin aldığı bazı tedbirler, sağ sütununda bu tedbirlerin amaçları karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-a, 2-c, 3-b", "1-c, 2-a, 3-b", "1-b, 2-a, 3-c", "1-c, 2-b, 3-a"],
 ["Karıştırılan tedbir: Fetva dinî etkiyi kırmak içindir.", "Karıştırılan tedbir: Kanun meclise karşı çıkanlarla ilgilidir.", "Karıştırılan tedbir: Fetva ile mahkeme yer değiştirmiş."],
 "Hıyanet-i Vataniye Kanunu meclise karşı çıkanları vatan haini saymış, Ankara fetvası İstanbul fetvasının etkisini azaltmış, İstiklal Mahkemeleri kararları hızla uygulamıştır.", "1-c, 2-a, 3-b.", cevap="B",
 g=("ust", "V14", ["Hıyanet-i Vataniye Kanunu", "Ankara müftülerinin fetvası", "İstiklal Mahkemeleri",
                   "İstanbul'daki fetvanın etkisini azaltmak", "Kararları hızlı ve kesin uygulamak", "Meclise karşı çıkanları vatan haini saymak"], [], 30, eslestir_ek(3)),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 sıralama · kolay
S.append(q("bağlam", "kolay", "K7",
 "Aşağıda 1920 yılındaki bazı gelişmeler verilmiştir:\n\nI. İstiklal Mahkemelerinin kurulması\nII. TBMM'nin açılması\nIII. Hıyanet-i Vataniye Kanunu'nun kabulü\nIV. Anadolu Ajansı'nın kurulması\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - IV - III - I", "IV - II - I - III", "II - III - IV - I", "IV - II - III - I"],
 ["Kronoloji: Anadolu Ajansı TBMM'den önce kurulmuştur.", "Kronoloji: Kanun mahkemelerden öncedir.", "Kronoloji: Ajans TBMM'den ve kanundan öncedir."],
 "Anadolu Ajansı 6 Nisan, TBMM 23 Nisan, Hıyanet-i Vataniye Kanunu 29 Nisan 1920'de; İstiklal Mahkemeleri ise Eylül 1920'de kurulmuştur.", "IV → II → III → I.", cevap="D",
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram 4 · orta
S.append(q("görselli", "orta", "K8",
 "Kavram haritasının merkezine “Ayaklanmaların nedenleri” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Saltanatın kaldırılması", "Cumhuriyetin ilan edilmesi", "Bazı Kuvâ-yı Millîye birliklerinin düzenli orduya katılmak istememesi", "Lozan Antlaşması'nın imzalanması"],
 ["Kronoloji: Saltanat 1922'de kaldırılmıştır.", "Kronoloji: Cumhuriyet 1923'te ilan edilmiştir.", "Kronoloji: Lozan 1923'te imzalanmıştır."],
 "Çerkez Ethem gibi bazı Kuvâ-yı Millîye liderleri düzenli orduya katılmak istemeyerek TBMM'ye karşı ayaklanmıştır.", "Kuvâ-yı Millîye'den çıkanlar.", cevap="C",
 g=("ust", "V15", ["İstanbul hükûmetinin kışkırtması", "İtilaf devletlerinin kışkırtması", "Azınlıkların ayrılıkçı istekleri", "?", "Ayaklanmaların nedenleri"], [], 28),
 beceri="sınıflama"))

# 9 K9 D/Y fetva · zor
S.append(q("görselli", "zor", "K9",
 "Görselde 1920'de verilen iki fetva temsil edilmiştir. Soldaki fetva İstanbul'da, sağdaki fetva Ankara'da verilmiştir.\n\n"
 "I. Soldaki fetva ayaklanmaları kışkırtmıştır.\nII. Sağdaki fetva Millî Mücadele'yi desteklemek amacıyla verilmiştir.\n"
 "III. İki fetva da İstanbul hükûmetince yayımlanmıştır.\nIV. Sağdaki fetva Ankara müftüsünün öncülüğünde verilmiştir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - D", "D - Y - Y - D", "Y - D - Y - D", "D - D - Y - D"],
 ["Ters bilgi: Ankara fetvası İstanbul hükûmetince yayımlanmamıştır.", "Bilgi eksikliği: Ankara fetvası Millî Mücadele'yi desteklemiştir.", "Bilgi eksikliği: İstanbul fetvası ayaklanmaları kışkırtmıştır."],
 "Şeyhülislamın fetvası halkı TBMM'ye karşı kışkırtmış; Ankara Müftüsü Rifat Börekçi öncülüğündeki müftüler buna karşı Millî Mücadele'yi destekleyen bir fetva yayımlamıştır.", "D, D, Y, D.", cevap="D",
 g=("ust", "V04", ["İstanbul, Nisan 1920", "Ankara, Nisan 1920", "Kuvâ-yı Millîye ile savaşmak dinî görevdir.", "Halife esirdir; ondan alınan fetva geçersizdir."], [], 26),
 beceri="değerlendirme"))

# 10 K10 kartlar · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara TBMM'ye karşı ayaklanmalar ve alınan tedbirlerle ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["2", "3", "4", "5"],
 ["Doğru kart: İstiklal Mahkemelerinin kararları kesindi.", "Doğru kart: Anadolu Ajansı TBMM'den önce kurulmuştur.", "Doğru kart: Pontus Rumları bağımsız devlet istemiştir."],
 "Çerkez Ethem, İstanbul hükûmetinin kışkırtmasıyla değil, düzenli orduya katılmak istemediği için TBMM'ye karşı ayaklanmıştır.", "4. kart yanlış.", cevap="C",
 g=("ust", "V12", ["Hıyanet-i Vataniye Kanunu TBMM'nin ilk kanunlarındandır.", "İstiklal Mahkemelerinin kararları kesindi.", "Anadolu Ajansı TBMM açılmadan önce kuruldu.",
                   "Çerkez Ethem İstanbul hükûmetinin kışkırtmasıyla ayaklandı.", "Pontus Rumları Karadeniz'de devlet kurmak istedi."], [], 28, kart_ek(5)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: İstiklal Mahkemelerini TBMM kurmuştur.", "Kavram yanılgısı: İstiklal Mahkemelerini TBMM kurmuştur.", "Kavram yanılgısı: Hıyanet-i Vataniye Kanunu meclise karşı çıkanları vatan haini saymıştır."],
 "Anadolu Ajansı Nisan 1920'de kurulmuştur (D). İstiklal Mahkemelerini İstanbul hükûmeti değil TBMM kurmuştur (Y). Hıyanet-i Vataniye Kanunu meclise karşı çıkanları vatan haini saymıştır (D).", "D → Y → D = 3.", cevap="C",
 g=("ust", "V13", ["Anadolu Ajansı Nisan 1920'de kuruldu.", "İstiklal Mahkemeleri İstanbul hükûmetince kuruldu.", "Çerkez Ethem TBMM'ye bağlı kaldı.",
                   "Ankara fetvası ayaklanmaları destekledi.", "Hıyanet-i Vataniye Kanunu meclise karşı çıkanları vatan haini saydı.",
                   "Anzavur TBMM'yi destekledi.", "Ayaklanmalar Yunan ilerleyişini durdurdu."], [], 28, agac_ek()),
 beceri="değerlendirme"))

# 12 H1 belge · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Belgede TBMM'nin 1920'de kabul ettiği bir kanundan bir bölüm verilmiştir.\n\n<b>Bu kanunun çıkarılmasının temel amacı aşağıdakilerden hangisidir?</b>",
 ["İtilaf devletleriyle barış görüşmelerini başlatmak", "TBMM'nin otoritesini korumak ve ona karşı çıkan hareketleri önlemek",
  "Saltanatı kaldırarak cumhuriyeti ilan etmek", "Kapitülasyonları yeniden yürürlüğe koymak"],
 ["İlgisiz amaç: Kanun barış görüşmeleriyle ilgili değildir.", "Kronoloji: Saltanat ve cumhuriyet daha sonraki gelişmelerdir.", "Ters yorum: TBMM kapitülasyonlara karşıdır."],
 "Hıyanet-i Vataniye Kanunu, meclise karşı çıkanları vatan haini sayarak TBMM'nin otoritesini korumayı ve ayaklanmaları önlemeyi amaçlamıştır.", "Meclisin otoritesi.", cevap="B",
 g=("ust", "V06", HIYANET, [], 30), kok_tipi="kaynak", beceri="kaynak yorumlama"))

# 13 K13 görüş · orta
S.append(q("görselli", "orta", "K13",
 "Görseldeki öğrenciler (soldan sağa Defne, Ali ve Elif) TBMM'ye karşı ayaklanmalar hakkında konuşmaktadır.\n\n<b>Hangi öğrencinin söylediği doğrudur?</b>",
 ["Defne", "Ali", "Elif", "Hiçbiri"],
 ["Yanlış görüş: Ayaklanmalar TBMM açıldıktan sonra çıkmıştır.", "Yanlış görüş: Ayaklanmaların çoğu İstanbul hükûmeti ve İtilaf kışkırtmasıyla çıkmıştır.", "Eksik değerlendirme: Defne'nin söylediği doğrudur."],
 "Ayaklanmalarla uğraşan TBMM'nin kuvvetleri bölünmüş, bu durum Yunan ordusunun ilerlemesini kolaylaştırmıştır.", "Defne doğru.", cevap="A",
 g=("ust", "V11", ["Ayaklanmalar Yunan ilerleyişini kolaylaştırdı.", "Ayaklanmalar TBMM'nin kurulmasına yol açtı.", "Ayaklanmaların hepsini azınlıklar çıkardı."], [], 30),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Görselde Ankara'daki bir haber merkezinden yurdun dört bir yanına uzanan haber ağı temsil edilmiştir.",
    [("Nisan 1920'de kurulan haber kuruluşunun adını yazınız.", 5, "Anadolu Ajansı."),
     ("Bu kuruluşun ayaklanmalarla mücadeledeki önemini açıklayınız.", 10, "Halka doğru haber ulaştırarak İstanbul hükûmetinin ve İtilaf devletlerinin yanlış propagandasını etkisiz bırakmış, halkın TBMM'ye desteğini artırmıştır.")],
    g=("ust", "V05", [], [], 40)),
 oy("Haritada Batı Anadolu'daki bazı yerler numaralarla gösterilmiştir (1 Biga, 2 Kütahya, 3 Denizli; kırmızı nokta Ankara).",
    [("2 numaralı yer çevresinde TBMM'ye karşı ayaklanan Kuvâ-yı Millîye liderini yazınız.", 5, "Çerkez Ethem."),
     ("Kuvâ-yı Millîye'den çıkan ayaklanmaların nedenini açıklayınız.", 10, "Bazı Kuvâ-yı Millîye liderleri düzenli orduya katılmak ve TBMM'nin emrine girmek istememiş, kendi güç ve yetkilerini korumak için ayaklanmışlardır.")],
    g=("ust", "V18", [], ["1", "2", "3"], 44)),
 oy("Grafikte İstiklal Mahkemelerinde görülen dava sayısı temsilî olarak verilmiştir.",
    [("Eylül'den Aralık'a dava sayısının kaç arttığını yazınız.", 5, "110."),
     ("İstiklal Mahkemelerinin TBMM'nin güçler birliği ilkesiyle ilişkisini açıklayınız.", 10, "Mahkemeler TBMM üyelerinden oluşmuş; yargı yetkisi de meclis tarafından kullanılmış, bu da güçler birliğini gösterir.")],
    g=("cizgi", "İstiklal Mahkemelerinde görülen davalar (1920)", DAVA[0], [("Dava", DAVA[1], 0)], "dava")),
]
if __name__ == "__main__": set_kaydet("7", 1, S, O, tohum=1)
