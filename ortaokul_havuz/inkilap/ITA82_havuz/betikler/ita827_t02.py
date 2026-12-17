from arac import *
from ita827_ortak import *
S = []
# 1 K2 meclis bant · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde TBMM'nin 29 Nisan 1920'de bir kanun kabul ettiği gün canlandırılmıştır. Bu kanunla meclise karşı çıkanlar vatan haini sayılmıştır.\n\n<b>Bu kanun aşağıdakilerden hangisidir?</b>",
 ["Teşkilat-ı Esasiye Kanunu", "Hıyanet-i Vataniye Kanunu", "Tekâlif-i Millîye Emirleri", "Takrir-i Sükûn Kanunu"],
 ["Kronoloji: Teşkilat-ı Esasiye 1921'de kabul edilmiştir.", "Kronoloji: Tekâlif-i Millîye 1921'dedir.", "Kronoloji: Takrir-i Sükûn 1925'tedir."],
 "TBMM, 29 Nisan 1920'de Hıyanet-i Vataniye Kanunu'nu kabul ederek meclise karşı çıkanları vatan haini saymıştır.", "Hıyanet-i Vataniye.", cevap="B",
 g=("ust", "V22", ["TBMM, 29 Nisan 1920 (temsilî)"], [], 40), beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "TBMM'ye karşı çıkan ayaklanmaların sonuçlarıyla ilgili şunlar söylenmiştir:\n\nI. Düzenli ordunun kurulması gerektiği anlaşılmıştır.\nII. Yunan ordusu ilerleme fırsatı bulmuştur.\nIII. Misakımillî'den vazgeçilmiştir.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "Yalnız II", "I ve II", "I, II ve III"],
 ["Eksik değerlendirme: II de sonuçtur.", "Eksik değerlendirme: I de sonuçtur.", "Ters bilgi: Misakımillî'den vazgeçilmemiştir."],
 "Ayaklanmalar düzensiz kuvvetlerin yetersizliğini göstermiş, düzenli ordu ihtiyacını ortaya koymuş; TBMM kuvvetleri bölündüğü için Yunanlar ilerleme fırsatı bulmuştur. Misakımillî'den ise vazgeçilmemiştir.", "I ve II.", cevap="C",
 beceri="neden-sonuç"))

# 3 K3 azınlık haritası · orta
S.append(q("görselli", "orta", "K3",
 "Haritada bazı yerler numaralarla gösterilmiştir (1 Samsun, 2 Trabzon, 3 Maraş, 4 Kars).\n\n<b>Bu yerlerle ilgili aşağıdakilerden hangisi yanlıştır?</b>",
 ["1 ve 2 numaralı yerlerin bulunduğu bölgede Pontus Rumları ayaklanmıştır.", "3 numaralı yer çevresinde Ermeniler Fransız desteğiyle saldırılar düzenlemiştir.",
  "4 numaralı yer Ermeni saldırılarına uğrayan Doğu bölgesindedir.", "1 ve 2 numaralı yerlerdeki ayaklanmaları Çerkez Ethem çıkarmıştır."],
 ["Doğru bilgi: Pontus Rumları Karadeniz'de ayaklanmıştır.", "Doğru bilgi: Maraş çevresinde Ermeniler Fransızlarla birlikte hareket etmiştir.", "Doğru bilgi: Kars Ermeni saldırılarına uğramıştır."],
 "Karadeniz'deki ayaklanmaları Pontus Rumları çıkarmıştır; Çerkez Ethem Batı Anadolu'da, Kütahya çevresinde ayaklanmıştır.", "Karadeniz → Pontus.", cevap="D",
 g=("ust", "V19", [], ["1", "2", "3", "4"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 pasta · kolay
S.append(q("grafikli", "kolay", "K4",
 "Grafikte TBMM'ye karşı çıkan ayaklanmaların bölgelere göre dağılımı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre Marmara ve İç Anadolu bölgelerindeki ayaklanmaların toplam oranı yüzde kaçtır?</b>",
 ["55", "60", "65", "70"],
 ["Hesap hatası: Toplama eksik yapılmış.", "Okuma hatası: Karadeniz ile karıştırılmış.", "Hesap hatası: Sonuç yuvarlanmış."],
 "Ayaklanmaların büyük bölümü, İstanbul'a yakın ve TBMM'nin merkezini tehdit eden bölgelerde çıkmıştır.", "30 + 35 = 65.", cevap="C",
 g=("pasta", "Ayaklanmaların bölgelere dağılımı", BOLGE7), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda İstanbul hükûmetinin bazı girişimleri ve TBMM'nin bunlara karşı aldığı tedbirler verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["TBMM, İstanbul hükûmetinin girişimlerine karşı aynı alanlarda karşı tedbirler almıştır.", "TBMM yalnızca askerî tedbirlere başvurmuştur.",
  "İstanbul hükûmeti TBMM'nin tedbirlerini desteklemiştir.", "TBMM dinî alanda hiçbir tedbir almamıştır."],
 ["Tablo okuma hatası: Fetva ve haber alanında da tedbir alınmıştır.", "Tablo okuma hatası: İki taraf karşı karşıyadır.", "Tablo okuma hatası: Ankara fetvası dinî tedbirdir."],
 "Şeyhülislam fetvasına Ankara fetvasıyla, Kuvâ-yı İnzibatiye'ye Kuvâ-yı Seyyare ile, İstanbul basınına Anadolu Ajansı ile karşılık verilmiştir.", "Aynı alanda karşı tedbir.", cevap="A",
 g=("gk", "tablo_svg", ["Alan", "İstanbul hükûmetinin girişimi", "TBMM'nin tedbiri"],
    [["Din", "Şeyhülislam fetvası", "Ankara müftülerinin fetvası"], ["Askerlik", "Kuvâ-yı İnzibatiye", "Kuvâ-yı Seyyare"], ["Haberleşme", "İstanbul gazeteleri", "Anadolu Ajansı"]], [90, 150, 148]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada TBMM'ye karşı çıkan bazı ayaklanmalar ve nedenleri verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-b, II-c, III-a", "I-a, II-c, III-b", "I-c, II-b, III-a", "I-b, II-a, III-c"],
 ["Karıştırılan neden: Anzavur'u İstanbul hükûmeti kışkırtmıştır.", "Karıştırılan neden: Anzavur ile Çerkez Ethem yer değiştirmiş.", "Karıştırılan neden: Çerkez Ethem ile Pontus yer değiştirmiş."],
 "Anzavur İstanbul hükûmetinin kışkırtmasıyla, Çerkez Ethem düzenli orduya katılmak istemediği için, Pontus Rumları ayrılıkçı istekleri nedeniyle ayaklanmıştır.", "I-b, II-c, III-a.", cevap="A",
 g=("gk", "eslestir", [("I", "Anzavur Ayaklanması"), ("II", "Çerkez Ethem Ayaklanması"), ("III", "Pontus Rum ayaklanmaları")],
    [("a", "Azınlıkların ayrılıkçı istekleri"), ("b", "İstanbul hükûmetinin kışkırtması"), ("c", "Düzenli orduya katılmak istememe")], "Ayaklanma", "Nedeni"),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 7 K7 zaman 5 · orta
S.append(q("görselli", "orta", "K7",
 "Zaman şeridinde 1920 yılındaki bazı gelişmeler verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Sevr Antlaşması'nın imzalanması", "Misakımillî'nin kabulü", "Hıyanet-i Vataniye Kanunu'nun kabulü", "Saltanatın kaldırılması"],
 ["Kronoloji: Sevr Ağustos 1920'dedir.", "Kronoloji: Misakımillî Ocak 1920'dedir.", "Kronoloji: Saltanat 1922'de kaldırılmıştır."],
 "Anadolu Ajansı 6 Nisan'da kurulmuş, Hıyanet-i Vataniye Kanunu 29 Nisan'da kabul edilmiş, İstanbul'daki Divan-ı Harp ise Mustafa Kemal hakkındaki idam kararını 11 Mayıs 1920'de vermiştir.", "Nisan → Hıyanet-i Vataniye.", cevap="C",
 g=("ust", "V16", ["6 Nisan 1920 · Anadolu Ajansı", "?", "11 Mayıs 1920 · Divan-ı Harp idam kararı", "Eylül 1920 · İstiklal Mahkemeleri", "Aralık 1920 · Çerkez Ethem ayaklandı"], [], 28),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 boşluk · kolay
S.append(q("bağlam", "kolay", "K8",
 "İstanbul hükûmetinin Kuvâ-yı Millîye ile savaşmak için Nisan 1920'de kurduğu orduya ---- denir.\n\n<b>Bu cümledeki boşluğa aşağıdakilerden hangisi getirilmelidir?</b>",
 ["Kuvâ-yı Seyyare", "Kuvâ-yı İnzibatiye", "Kuvâ-yı Millîye", "düzenli ordu"],
 ["Karıştırılan kavram: Kuvâ-yı Seyyare TBMM'yi destekleyen gezici kuvvettir.", "Karıştırılan kavram: Kuvâ-yı Millîye millî direniş kuvvetleridir.", "Karıştırılan kavram: Düzenli ordu TBMM'nin ordusudur."],
 "İstanbul hükûmeti, halk arasında Hilafet Ordusu olarak da bilinen Kuvâ-yı İnzibatiye'yi kurarak Kuvâ-yı Millîye'ye karşı göndermiştir.", "Kuvâ-yı İnzibatiye.", cevap="B",
 beceri="kavram bilgisi"))

# 9 K9 D/Y Marmara · zor
S.append(q("görselli", "zor", "K9",
 "Haritada bazı yerler numaralarla gösterilmiştir (1 İstanbul, 2 Hendek, 3 Bolu, 4 Ankara). Kesik ok, 1920'de İstanbul'dan bölgeye gönderilen kuvvetleri göstermektedir.\n\n"
 "I. Ok, İstanbul hükûmetinin kurduğu Kuvâ-yı İnzibatiye'nin bölgeye gönderilmesini gösterebilir.\nII. 2 ve 3 numaralı yerlerde TBMM'ye karşı ayaklanmalar çıkmıştır.\n"
 "III. 4 numaralı yerdeki meclis bu ayaklanmaları desteklemiştir.\nIV. 1 numaralı yerdeki hükûmet ayaklanmaları kışkırtmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - D", "D - D - D - D", "D - Y - Y - D", "Y - D - Y - D"],
 ["Ters bilgi: TBMM ayaklanmaları bastırmıştır.", "Bilgi eksikliği: Hendek ve Bolu'da ayaklanmalar çıkmıştır.", "Bilgi eksikliği: Kuvâ-yı İnzibatiye İzmit-Adapazarı çevresine gönderilmiştir."],
 "İstanbul hükûmeti ayaklanmaları kışkırtmış ve Kuvâ-yı İnzibatiye'yi bölgeye göndermiştir; Hendek ve Bolu'da ayaklanmalar çıkmıştır. Ankara'daki TBMM ise bu ayaklanmaları bastırmıştır.", "D, D, Y, D.", cevap="A",
 g=("ust", "V20", [], ["1", "2", "3", "4"], 44), beceri="harita okuma"))

# 10 K10 kart6 · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara ayaklanmalar ve alınan tedbirlerle ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["2", "3", "4", "5"],
 ["Doğru kart: Kuvâ-yı İnzibatiye İstanbul hükûmetince kurulmuştur.", "Doğru kart: Ankara fetvası Rifat Börekçi öncülüğünde verilmiştir.", "Doğru kart: İstiklal Mahkemeleri TBMM üyelerinden oluşmuştur."],
 "Hıyanet-i Vataniye Kanunu İstanbul hükûmetince değil, TBMM tarafından 29 Nisan 1920'de çıkarılmıştır.", "5. kart yanlış.", cevap="D",
 g=("ust", "V31", ["Anzavur Ayaklanması Balıkesir-Biga çevresinde çıktı.", "Kuvâ-yı İnzibatiye İstanbul hükûmetince kuruldu.", "Ankara fetvası Rifat Börekçi'nin öncülüğünde verildi.",
                   "İstiklal Mahkemeleri TBMM üyelerinden oluşuyordu.", "Hıyanet-i Vataniye Kanunu İstanbul hükûmetince çıkarıldı.", "Ayaklanmalar düzenli ordu ihtiyacını gösterdi."], [], 26, kart_ek(6)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Çerkez Ethem düzenli orduya katılmayı kabul etmemiştir.", "Kavram yanılgısı: Çerkez Ethem düzenli orduya katılmayı kabul etmemiştir.", "Kavram yanılgısı: Çerkez Ethem İstanbul hükûmetinin kışkırtmasıyla ayaklanmamıştır."],
 "Çerkez Ethem Kuvâ-yı Millîye liderlerindendir (D). Düzenli orduya katılmayı kabul etmemiştir (Y). Ayaklanması İstanbul hükûmetinin kışkırtmasıyla değil, kendi gücünü korumak istemesiyle çıkmıştır (Y).", "D → Y → Y = 4.", cevap="D",
 g=("gk", "agac", ["Çerkez Ethem Kuvâ-yı Millîye'nin liderlerindendir.", "Çerkez Ethem düzenli orduya katılmayı kabul etti.", "Çerkez Ethem İstanbul hükûmetinin kışkırtmasıyla ayaklandı."]),
 beceri="değerlendirme"))

# 12 H1 belge · zor
S.append(q("bağlam + uzun şıklı", "zor", "H1",
 "Belgede Nisan 1920'de Ankara'da verilen fetvadan bir bölüm verilmiştir.\n\n<b>Bu fetvanın verilmesinin temel amacı aşağıdakilerden hangisidir?</b>",
 ["Halifeliği kaldırmak", "İstanbul'dan verilen fetvanın halk üzerindeki etkisini kırmak",
  "İtilaf devletleriyle anlaşma yapmak", "Kuvâ-yı Millîye'yi dağıtmak"],
 ["Kronoloji: Halifelik 1924'te kaldırılmıştır.", "İlgisiz amaç: Fetva anlaşmayla ilgili değildir.", "Ters yorum: Fetva millî mücadeleyi destekler."],
 "Ankara fetvası, halifenin düşman elinde esir olduğunu ve baskı altında verilen fetvanın geçersiz olduğunu belirterek İstanbul fetvasının etkisini kırmayı amaçlamıştır.", "İstanbul fetvasına karşı.", cevap="B",
 g=("ust", "V33", [FETVA_ANK], [], 30), kok_tipi="kaynak", beceri="kaynak yorumlama"))

# 13 K13 görüş · orta
S.append(q("görselli", "orta", "K13",
 "Görseldeki öğrenciler (soldan sağa Emre, Zeynep ve Can) ayaklanmalara karşı alınan tedbirler hakkında konuşmaktadır.\n\n<b>Hangi öğrencinin söylediği doğrudur?</b>",
 ["Emre", "Zeynep", "Can", "Hiçbiri"],
 ["Yanlış görüş: Kuvâ-yı İnzibatiye İstanbul hükûmetinin ordusudur.", "Yanlış görüş: Hıyanet-i Vataniye Kanunu meclise karşı çıkanları cezalandırır.", "Eksik değerlendirme: Zeynep'in söylediği doğrudur."],
 "Ankara fetvası, halkın dinî duygularla TBMM'ye karşı kışkırtılmasını önlemiş ve halkın meclise bağlılığını artırmıştır.", "Zeynep doğru.", cevap="B",
 g=("ust", "V34", ["Kuvâ-yı İnzibatiye TBMM'nin ordusudur.", "Ankara fetvası halkın TBMM'ye bağlılığını artırdı.", "Hıyanet-i Vataniye Kanunu azınlıklara yeni haklar tanıdı."], [], 30),
 kok_tipi="görüş", beceri="değerlendirme"))

O = [
 oy("Haritada bazı ayaklanmaların yerleri türlerine göre renklendirilmiştir. Mavi noktalar İstanbul hükûmetinin kışkırtmasıyla çıkan ayaklanmaları, turuncu nokta İngilizlerin kışkırtmasıyla çıkan Koçgiri Ayaklanması'nı, yeşil nokta ise Kuvâ-yı Millîye'den çıkan bir ayaklanmayı göstermektedir; kırmızı nokta Ankara'dır.",
    [("Yeşil noktadaki ayaklanmanın liderini yazınız.", 5, "Çerkez Ethem."),
     ("Mavi noktaların çok olmasının TBMM için anlamını açıklayınız.", 10, "İstanbul hükûmeti TBMM'yi tanımamış ve halkı ona karşı kışkırtmıştır; TBMM hem işgalcilerle hem de içerideki ayaklanmalarla mücadele etmek zorunda kalmıştır.")],
    g=("ust", "V02", [], [], 40)),
 oy("Görselde 1920'de Ankara'da telgraf ve gazetelerle haber hazırlayan bir görevli canlandırılmıştır.",
    [("6 Nisan 1920'de kurulan haber kuruluşunun adını yazınız.", 5, "Anadolu Ajansı."),
     ("Bu kuruluşun İstanbul hükûmetinin propagandasına karşı önemini açıklayınız.", 10, "Millî Mücadele'yle ilgili doğru haberleri yurda ve dünyaya duyurmuş, İstanbul hükûmetinin yanlış haberlerinin etkisini azaltmıştır.")],
    g=("ust", "V23", ["Anadolu Ajansı, Ankara, 1920 (temsilî)"], [], 40)),
 oy("Şemada TBMM'ye karşı çıkan ayaklanmaların bazı sonuçları verilmiş, bir kutu boş bırakılmıştır.",
    [("Boş kutuya yazılabilecek bir sonuç yazınız.", 5, "Düzenli ordunun kurulması gerektiği anlaşıldı / Yunan ilerleyişi kolaylaştı."),
     ("Ayaklanmaların Millî Mücadele'yi nasıl etkilediğini açıklayınız.", 10, "TBMM'nin askerî gücü ayaklanmalarla uğraşmak zorunda kalmış, düşmana karşı mücadele zayıflamış; can ve mal kaybı yaşanmıştır.")],
    g=("ust", "V09", ["TBMM'ye karşı ayaklanmalar", "Kardeş kavgası yaşandı.", "Can ve mal kaybı oldu.", "Sevr'in imzalanması kolaylaştı.", "?"], [], 28)),
 oy("Grafikte 1920 yılında ordudan kaçan (firari) asker sayısı temsilî olarak verilmiştir. İstiklal Mahkemeleri Eylül 1920'de kurulmuştur.",
    [("Haziran ile Ekim arasında firari sayısının kaç azaldığını yazınız.", 5, "1500."),
     ("İstiklal Mahkemelerinin firari sayısına etkisini açıklayınız.", 10, "Mahkemeler firarileri hızla yargılayıp cezalandırdığı için caydırıcı olmuş, ordudan kaçışlar belirgin biçimde azalmıştır.")],
    g=("cizgi", "Firari asker sayısı (1920)", FIRAR[0], [("Firari", FIRAR[1], 1)], "kişi")),
]
if __name__ == "__main__": set_kaydet("7", 2, S, O, tohum=2)
