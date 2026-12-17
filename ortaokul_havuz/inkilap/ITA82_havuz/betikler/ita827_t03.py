from arac import *
from ita827_ortak import *
S = []
# 1 K2 cami · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Nisan 1920'de Ankara'da, İstanbul'dan verilen fetvaya karşı yayımlanan fetvayı dinleyen halk canlandırılmıştır.\n\n<b>Bu fetvayı yayımlayan müftülere öncülük eden kişi aşağıdakilerden hangisidir?</b>",
 ["Dürrizade Abdullah Efendi", "Rifat Börekçi", "Mehmet Akif Ersoy", "Hamdullah Suphi"],
 ["Karıştırılan kişi: Dürrizade İstanbul'daki şeyhülislamdır.", "Karıştırılan kişi: Mehmet Akif vaazlarıyla destek vermiştir ama fetvaya öncülük etmemiştir.", "Karıştırılan kişi: Hamdullah Suphi bir milletvekili ve yazardır."],
 "Ankara Müftüsü Rifat Börekçi öncülüğünde Anadolu'daki müftüler, İstanbul fetvasının geçersiz olduğunu bildiren bir fetva yayımlamıştır.", "Rifat Börekçi.", cevap="B",
 g=("ust", "V26", ["Ankara, Nisan 1920 (temsilî)"], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "İstiklal Mahkemeleriyle ilgili şunlar söylenmiştir:\n\nI. TBMM üyelerinden oluşmuştur.\nII. Kararları kesindir ve hemen uygulanmıştır.\nIII. İstanbul hükûmetine bağlı olarak çalışmıştır.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Ters bilgi: Mahkemeler TBMM'ye bağlıdır.", "Ters bilgi: III yanlıştır."],
 "İstiklal Mahkemeleri TBMM üyelerinden oluşmuş, kararları kesin olmuş ve hemen uygulanmıştır; İstanbul hükûmetiyle bir bağı yoktur.", "I ve II.", cevap="B",
 beceri="ayırt etme"))

# 3 K3 orta Anadolu · kolay
S.append(q("görselli", "kolay", "K3",
 "Haritada İç Anadolu'daki bazı yerler numaralarla gösterilmiştir (1 Ankara, 2 Yozgat, 3 Zile, 4 Konya).\n\n<b>Numaralı yerlerden hangisinde 1920'de TBMM'ye karşı bir ayaklanma çıkmamıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru bilgi: Yozgat'ta Çapanoğulları ayaklanmıştır.", "Doğru bilgi: Zile'de ayaklanma çıkmıştır.", "Doğru bilgi: Konya'da Delibaş Mehmet ayaklanmıştır."],
 "Ankara TBMM'nin merkeziydi; Yozgat, Zile ve Konya'da ise TBMM'ye karşı ayaklanmalar çıkmıştır.", "Ankara → merkez.", cevap="A",
 g=("ust", "V21", [], ["1", "2", "3", "4"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 çizgi · kolay
S.append(q("grafikli", "kolay", "K4",
 "Grafikte 1920 yılında ordudan kaçan (firari) asker sayısı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre Ağustos'tan Ekim'e firari asker sayısı kaç azalmıştır?</b>",
 ["600", "800", "1000", "1200"],
 ["Okuma hatası: Yalnızca Eylül-Ekim farkı alınmış.", "Hesap hatası: Çıkarma yanlış yapılmış.", "Hesap hatası: Temmuz değeri alınmış."],
 "Eylül 1920'de kurulan İstiklal Mahkemeleri firarileri caydırmış, firari sayısı hızla azalmıştır.", "1500 − 500 = 1000.", cevap="C",
 g=("cizgi", "Firari asker sayısı (1920)", FIRAR[0], [("Firari", FIRAR[1], 1)], "kişi"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda TBMM'ye karşı çıkan bazı ayaklanmaların tarihleri ve yerleri verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Ayaklanmaların hepsi aynı ayda çıkmıştır.", "Ayaklanmalar yalnızca Karadeniz'de görülmüştür.",
  "Ayaklanmalar 1919 sonundan 1920 sonuna kadar Anadolu'nun farklı yerlerinde görülmüştür.", "Çerkez Ethem Ayaklanması tablodaki ilk ayaklanmadır."],
 ["Tablo okuma hatası: Tarihler farklıdır.", "Tablo okuma hatası: Yerler farklı bölgelerdedir.", "Tablo okuma hatası: Çerkez Ethem Ayaklanması en sondadır."],
 "Tabloda Anzavur'dan Çerkez Ethem'e kadar ayaklanmaların farklı tarihlerde ve farklı bölgelerde çıktığı görülmektedir.", "Farklı zaman, farklı yer.", cevap="C",
 g=("gk", "tablo_svg", ["Ayaklanma", "Tarih", "Yer"],
    [["Anzavur", "1919-1920", "Balıkesir-Biga"], ["Düzce", "Nisan 1920", "Düzce"], ["Çapanoğulları", "Haziran 1920", "Yozgat"],
     ["Delibaş Mehmet", "Ekim 1920", "Konya"], ["Çerkez Ethem", "Aralık 1920", "Kütahya"]], [136, 112, 140]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme 4+4 · orta
S.append(q("görselli", "orta", "K6",
 "Şemanın sol sütununda TBMM'ye karşı ayaklananlar, sağ sütununda ayaklanmaların çıktığı yerler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-a, 2-d, 3-b, 4-c", "1-d, 2-b, 3-a, 4-c", "1-d, 2-a, 3-c, 4-b", "1-d, 2-a, 3-b, 4-c"],
 ["Karıştırılan yer: Anzavur Balıkesir-Biga'da ayaklanmıştır.", "Karıştırılan yer: Çapanoğulları Yozgat'ta ayaklanmıştır.", "Karıştırılan yer: Delibaş Mehmet Konya'da ayaklanmıştır."],
 "Anzavur Balıkesir-Biga'da, Çapanoğulları Yozgat'ta, Delibaş Mehmet Konya'da, Demirci Mehmet Efe Denizli-Nazilli çevresinde ayaklanmıştır.", "1-d, 2-a, 3-b, 4-c.", cevap="D",
 g=("ust", "V32", ["Anzavur", "Çapanoğulları", "Delibaş Mehmet", "Demirci Mehmet Efe",
                   "Yozgat", "Konya", "Denizli-Nazilli çevresi", "Balıkesir-Biga"], [], 30, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="harita bilgisi"))

# 7 K7 merdiven · kolay
S.append(q("görselli", "kolay", "K7",
 "Basamaklara Millî Mücadele dönemindeki bazı gelişmeler oluş sırasına göre yazılmış, bir basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Misakımillî kabul edildi.", "Sivas Kongresi toplandı.", "İstiklal Mahkemeleri kuruldu.", "Saltanat kaldırıldı."],
 ["Kronoloji: Misakımillî Ocak 1920'dedir.", "Kronoloji: Sivas Kongresi 1919'dadır.", "Kronoloji: Saltanat 1922'de kaldırılmıştır."],
 "Hıyanet-i Vataniye Kanunu'ndan (Nisan 1920) sonra İstiklal Mahkemeleri Eylül 1920'de kurulmuş, Çerkez Ethem ayaklanması ise Ocak 1921'de bastırılmıştır.", "Eylül 1920 → İstiklal Mahkemeleri.", cevap="C",
 g=("ust", "V29", ["Anadolu Ajansı kuruldu", "TBMM açıldı", "Hıyanet-i Vataniye Kanunu çıkarıldı", "?", "Çerkez Ethem ayaklanması bastırıldı"], [], 30),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram 6 · orta
S.append(q("görselli", "orta", "K8",
 "Kavram haritasının merkezine “TBMM'nin aldığı tedbirler” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["Düzenli ordunun kurulması", "Kuvâ-yı İnzibatiye'nin kurulması", "Şeyhülislam fetvası", "Mebusan Meclisi'nin açılması"],
 ["Karıştırılan taraf: Kuvâ-yı İnzibatiye İstanbul hükûmetinindir.", "Karıştırılan taraf: Şeyhülislam fetvası Millî Mücadele'ye karşıdır.", "İlgisiz: Mebusan Meclisi İstanbul'da, TBMM'den önce açılmıştır."],
 "Ayaklanmalar düzensiz kuvvetlerin yetersizliğini gösterdiği için TBMM düzenli ordu kurma kararı almıştır.", "Düzenli ordu.", cevap="A",
 g=("ust", "V35", ["Hıyanet-i Vataniye Kanunu", "İstiklal Mahkemeleri", "Ankara fetvası", "Anadolu Ajansı", "?", "Kuvâ-yı Seyyare", "TBMM'nin aldığı tedbirler"], [], 28),
 beceri="sınıflama"))

# 9 K9 D/Y gazete · zor
S.append(q("görselli", "zor", "K9",
 "Görselde 1920'de yayımlanan bir gazete haberi canlandırılmıştır.\n\n"
 "I. Haber TBMM'nin aldığı hukuki bir tedbiri duyurmaktadır.\nII. Haberdeki kanun ayaklanmaları önlemeyi amaçlamaktadır.\n"
 "III. Haberdeki kanun İstanbul hükûmetini güçlendirmiştir.\nIV. Haber TBMM'nin yasama yetkisini kullandığını gösterir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - D", "D - Y - Y - D", "Y - D - Y - D", "D - D - Y - D"],
 ["Ters yorum: Kanun İstanbul hükûmetini güçlendirmemiştir.", "Bilgi eksikliği: Kanun ayaklanmaları önlemeyi amaçlar.", "Bilgi eksikliği: Kanun hukuki bir tedbirdir."],
 "Hıyanet-i Vataniye Kanunu TBMM'nin yasama yetkisiyle çıkardığı hukuki bir tedbirdir ve ayaklanmaları önlemeyi amaçlar; İstanbul hükûmetini değil TBMM'yi güçlendirmiştir.", "D, D, Y, D.", cevap="D",
 g=("ust", "V07", ["Hıyanet-i Vataniye Kanunu kabul edildi", "TBMM, 29 Nisan 1920", "Meclise karşı çıkanlar vatan haini sayılacak ve cezalandırılacaktır."], [], 30),
 beceri="değerlendirme"))

# 10 K10 hata · orta
S.append(q("bağlam", "orta", "K10",
 "Bir öğrenci defterine şu bilgileri yazmıştır:\n\nI. Ayaklanmaların bastırılmasında Kuvâ-yı Seyyare'den yararlanıldı.\nII. Ayaklanmalar TBMM'nin otoritesini sarstı.\nIII. Ayaklanmalar Sevr Antlaşması'nın imzalanmasını kolaylaştırdı.\nIV. Pontus Rumları Batı Anadolu'da ayaklandı.\n\n"
 "<b>Numaralanmış bilgilerden hangisi yanlıştır?</b>",
 ["I", "II", "III", "IV"],
 ["Doğru bilgi: Kuvâ-yı Seyyare ayaklanmaları bastırmada kullanılmıştır.", "Doğru bilgi: Ayaklanmalar TBMM'nin otoritesini sarsmıştır.", "Doğru bilgi: Ayaklanmalar Sevr'i kolaylaştırmıştır."],
 "Pontus Rumları Batı Anadolu'da değil, Karadeniz kıyılarında ayaklanmıştır.", "IV yanlış.", cevap="D",
 kok_tipi="hata", beceri="hata bulma"))

# 11 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Ankara fetvasını İstanbul hükûmeti vermemiştir.", "Kavram yanılgısı: Ankara fetvası İstanbul fetvasının etkisini azaltmak için verilmiştir.", "Kavram yanılgısı: Ankara fetvası İstanbul fetvasının etkisini azaltmak için verilmiştir."],
 "Şeyhülislam fetvası ayaklanmaları kışkırtmıştır (D). Ankara fetvasıyla bu etki azaltılmaya çalışılmıştır (D). Ankara fetvasını İstanbul hükûmeti değil, Ankara'daki müftüler vermiştir (Y).", "D → D → Y = 2.", cevap="B",
 g=("ust", "V13", ["Şeyhülislam fetvası TBMM'ye karşı ayaklanmaları kışkırttı.", "Ankara fetvasıyla bu fetvanın etkisi azaltılmaya çalışıldı.", "Anzavur TBMM'ye bağlı kaldı.",
                   "Ankara fetvası İstanbul hükûmetince verildi.", "Kuvâ-yı İnzibatiye TBMM'yi destekledi.",
                   "İstiklal Mahkemeleri İstanbul'da kuruldu.", "Pontus Rumları TBMM'yi destekledi."], [], 28, agac_ek()),
 beceri="değerlendirme"))

# 12 H1 anı · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Görselde 1920'de bir Anadolu köyü canlandırılmıştır. Bu köyde yaşayan birinin anılarında şunlar yer almaktadır: “Köyümüze gelen bazı kişiler Ankara'daki meclise vergi vermememizi söylediler. Sonra İstanbul'dan gelen haberlerin doğru olmadığını Ajans'ın haberlerinden öğrendik.” (temsilî)\n\n"
 "<b>Bu anıya göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Anadolu Ajansı halkın doğru bilgilenmesine katkı sağlamıştır.", "Köy halkı İstanbul hükûmetinin haberlerine sonuna kadar güvenmiştir.",
  "Köyde TBMM'nin hiçbir haberi duyulmamıştır.", "Ajans İstanbul hükûmetinin görüşlerini yaymıştır."],
 ["Ters yorum: Halk İstanbul haberlerinin doğru olmadığını öğrenmiştir.", "Ters yorum: Ajans haberleri köye ulaşmıştır.", "Ters yorum: Ajans TBMM'nin haberlerini yaymıştır."],
 "Anı, halkın İstanbul'dan gelen yanlış haberlerle kışkırtıldığını, Anadolu Ajansı'nın ise doğru haberlerle bu etkiyi azalttığını göstermektedir.", "Ajans → doğru bilgi.", cevap="A",
 g=("ust", "V28", ["Bir Anadolu köyü, 1920 (temsilî)"], [], 40), kok_tipi="kaynak", beceri="kaynak yorumlama"))

# 13 K13 görüş · orta
S.append(q("görselli", "orta", "K13",
 "Görseldeki öğrenciler (soldan sağa Defne, Ali ve Elif) ayaklanmaların sonuçları hakkında konuşmaktadır.\n\n<b>Hangi öğrencinin söylediği doğrudur?</b>",
 ["Defne", "Ali", "Elif", "Hiçbiri"],
 ["Yanlış görüş: Ayaklanmalar Millî Mücadele'yi zayıflatmıştır.", "Yanlış görüş: Ayaklanmaların çoğunu İstanbul hükûmeti kışkırtmıştır.", "Eksik değerlendirme: Elif'in söylediği doğrudur."],
 "Ayaklanmalar düzensiz kuvvetlerin yetersizliğini göstermiş, düzenli orduya geçişi hızlandırmıştır.", "Elif doğru.", cevap="C",
 g=("ust", "V11", ["Ayaklanmalar Millî Mücadele'yi güçlendirdi.", "Ayaklanmaların hepsini İtilaf devletleri çıkardı.", "Ayaklanmalarla uğraşmak düzenli orduya geçişi hızlandırdı."], [], 30),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Şemada TBMM'ye karşı ayaklanmalara yol açan nedenler verilmiş, bir kutu boş bırakılmıştır.",
    [("Boş kutuya yazılabilecek bir neden yazınız.", 5, "Azınlıkların ayrılıkçı istekleri / bazı Kuvâ-yı Millîye liderlerinin düzenli orduya katılmak istememesi."),
     ("Şeyhülislam fetvasının ayaklanmalar üzerindeki etkisini açıklayınız.", 10, "Fetva, halkın dinî duygularını kullanarak Kuvâ-yı Millîye ve TBMM'ye karşı savaşmayı dinî bir görev gibi göstermiş, ayaklanmaları yaygınlaştırmıştır.")],
    g=("ust", "V08", ["İstanbul hükûmetinin kışkırtması", "Şeyhülislam fetvası", "İtilaf devletlerinin desteği", "?", "TBMM'ye karşı ayaklanmalar"], [], 28)),
 oy("Görselde 1920'de bir karargâh önündeki askerler canlandırılmıştır. TBMM ayaklanmaları bastırmak için gezici kuvvetlerden yararlanmıştır.",
    [("Ayaklanmaların bastırılmasında yararlanılan gezici kuvvetin adını yazınız.", 5, "Kuvâ-yı Seyyare."),
     ("Ayaklanmaların bastırılmasının ardından düzenli ordunun kurulmasının neden zorunlu görüldüğünü açıklayınız.", 10, "Düzensiz kuvvetler disiplinsiz hareket edebiliyor ve bazı liderler TBMM'ye karşı çıkabiliyordu; düzenli ordu hem iç düzeni hem de düşmana karşı başarıyı sağlayacaktı.")],
    g=("ust", "V27", ["Karargâh, 1920 (temsilî)"], [], 40)),
 oy("Zaman şeridinde 1920 yılındaki bazı gelişmeler verilmiş, kesik çizgili kutu boş bırakılmıştır.",
    [("İstanbul fetvasına karşı Ankara'da yapılan ve boş kutuya yazılması gereken gelişmeyi yazınız.", 5, "Ankara müftülerinin karşı fetvası (Nisan 1920)."),
     ("Bu gelişmenin ayaklanmaları önlemedeki rolünü açıklayınız.", 10, "İstanbul fetvasının geçersiz olduğunu bildirerek halkın dinî gerekçelerle kışkırtılmasını önlemiş, halkın TBMM'ye desteğini artırmıştır.")],
    g=("ust", "V30", ["Mart 1920 · İstanbul işgal edildi", "6 Nisan 1920 · Anadolu Ajansı", "11 Nisan 1920 · Şeyhülislam fetvası", "?",
                      "23 Nisan 1920 · TBMM açıldı", "29 Nisan 1920 · Hıyanet-i Vataniye Kanunu"], [], 26)),
 oy("Grafikte TBMM'ye karşı çıkan ayaklanmaların nedenlerine göre sayıları temsilî olarak verilmiştir.",
    [("Grafikteki toplam ayaklanma sayısını yazınız.", 5, "19."),
     ("Ayaklanmaların çoğunun İstanbul hükûmeti ve İtilaf kışkırtmasıyla çıkmasının nedenini açıklayınız.", 10, "İstanbul hükûmeti TBMM'yi tanımamış, İtilaf devletleri de Millî Mücadele'yi içeriden zayıflatmak istemiştir; bu nedenle halkı TBMM'ye karşı kışkırtmışlardır.")],
    g=("bar", "Ayaklanmaların nedenleri", AYK[0], AYK[1], "ayaklanma")),
]
if __name__ == "__main__": set_kaydet("7", 3, S, O, tohum=3)
