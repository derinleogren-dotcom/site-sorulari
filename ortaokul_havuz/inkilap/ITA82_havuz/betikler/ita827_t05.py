from arac import *
from ita827_ortak import *
S = []
# 1 K2 V19 · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada bazı yerler numaralarla gösterilmiştir (1 Samsun, 2 Trabzon, 3 Maraş, 4 Kars).\n\n<b>1 ve 2 numaralı yerlerin bulunduğu kıyı bölgesinde devlet kurmak amacıyla TBMM'ye karşı ayaklanan topluluk aşağıdakilerden hangisidir?</b>",
 ["Ermeniler", "Pontus Rumları", "Çapanoğulları", "Koçgiri aşireti"],
 ["Karıştırılan bölge: Ermeniler Doğu Anadolu ve Maraş çevresinde faaliyet göstermiştir.", "Karıştırılan bölge: Çapanoğulları Yozgat'ta ayaklanmıştır.", "Karıştırılan bölge: Koçgiri ayaklanması Sivas-Zara çevresinde çıkmıştır."],
 "Pontus Rumları Karadeniz kıyılarında (Samsun-Trabzon çevresi) bir Rum devleti kurmak amacıyla çeteler oluşturup ayaklanmıştır.", "Karadeniz → Pontus.", cevap="B",
 g=("ust", "V19", [], ["1", "2", "3", "4"], 44), beceri="harita okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Aşağıda 1920 yılındaki bazı faaliyetler verilmiştir:\n\nI. Şeyhülislama Kuvâ-yı Millîye aleyhine fetva yayımlatmak\nII. Kuvâ-yı İnzibatiye'yi kurmak\nIII. Anadolu Ajansı'nı kurmak\nIV. Mustafa Kemal ve arkadaşları hakkında idam kararı verdirmek\n\n"
 "<b>Bunlardan hangileri İstanbul hükûmetinin Millî Mücadele'ye karşı yaptığı faaliyetlerdendir?</b>",
 ["I ve II", "I ve III", "I, II ve IV", "II, III ve IV"],
 ["Eksik değerlendirme: IV de İstanbul hükûmetinin faaliyetidir.", "Karıştırılan taraf: Anadolu Ajansı Millî Mücadele yanlılarınca kurulmuştur.", "Karıştırılan taraf: III Ankara'nın faaliyetidir; I de eksik bırakılmıştır."],
 "İstanbul hükûmeti fetva yayımlatmış, Kuvâ-yı İnzibatiye'yi kurmuş ve Divan-ı Harp'te Mustafa Kemal ile arkadaşlarını idama mahkûm ettirmiştir. Anadolu Ajansı ise Ankara'da Millî Mücadele için kurulmuştur.", "I, II ve IV.", cevap="C",
 beceri="ayırt etme"))

# 3 K3 kart5 · kolay
S.append(q("görselli", "kolay", "K3",
 "Numaralı kartlara 1920 yılındaki bazı gelişmeler yazılmıştır.\n\n<b>Hangi numaralı karttaki gelişme, Millî Mücadele yanlılarının ayaklanmalara karşı aldığı tedbirlerden biri değildir?</b>",
 ["2", "3", "4", "5"],
 ["Doğru bilgi: İstiklal Mahkemelerini TBMM kurmuştur.", "Doğru bilgi: Kuvâ-yı Seyyare TBMM'ye bağlıdır.", "Doğru bilgi: Ankara fetvası Millî Mücadele'yi desteklemek için yayımlanmıştır."],
 "Kuvâ-yı İnzibatiye, İstanbul hükûmetinin Kuvâ-yı Millîye'ye karşı kurduğu ordudur; diğer kartlardakiler Millî Mücadele yanlılarının ayaklanmalara karşı aldığı tedbirlerdir.", "4 → İstanbul hükûmeti.", cevap="C",
 g=("ust", "V12", ["Hıyanet-i Vataniye Kanunu çıkarıldı.", "İstiklal Mahkemeleri kuruldu.", "Ayaklanmalara Kuvâ-yı Seyyare gönderildi.",
                   "Kuvâ-yı İnzibatiye kuruldu.", "İstanbul fetvasına karşı Ankara fetvası yayımlandı."], [], 28, kart_ek(5)),
 kok_tipi="olumsuz", beceri="sınıflama"))

# 4 K4 pasta · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte 1920-1921 yıllarında İstiklal Mahkemelerinde görülen davaların suç türlerine göre dağılımı temsilî olarak verilmiştir.\n\n<b>Bu dönemde toplam 400 dava görüldüğüne göre ayaklanmaya katılma suçundan kaç dava görülmüştür?</b>",
 ["60", "80", "100", "120"],
 ["Hesap hatası: Casusluk ile karıştırılmış.", "Hesap hatası: Yüzde yanlış hesaplanmış.", "Hesap hatası: Yüzde 30 alınmış."],
 "Grafiğe göre davaların büyük çoğunluğu firarilikle ilgilidir; ayaklanmaya katılma ikinci sıradadır. Bu durum mahkemelerin hem orduda disiplini hem de iç düzeni sağlamayı amaçladığını gösterir.", "400 × 25 ÷ 100 = 100.", cevap="C",
 g=("pasta", "Dava türleri (temsilî)", DAVA_TUR), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda 1920 yılında kurulan iki silahlı kuvvet karşılaştırılmıştır.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenemez?</b>",
 ["İki kuvvet de aynı yönetim tarafından kurulmuştur.", "Kuvâ-yı İnzibatiye millî kuvvetlere karşı başarısız olmuştur.",
  "Kuvâ-yı Seyyare iç düzenin sağlanmasında kullanılmıştır.", "İki kuvvetin amaçları birbirine karşıttır."],
 ["Tabloda yer alır: Kuvâ-yı İnzibatiye'nin dağıldığı yazılıdır.", "Tabloda yer alır: Kuvâ-yı Seyyare ayaklanmaları bastırmıştır.", "Tablodan çıkarılır: Biri millî kuvvetleri dağıtmak, öteki ayaklanmaları bastırmak için kurulmuştur."],
 "Tabloya göre Kuvâ-yı İnzibatiye'yi İstanbul hükûmeti, Kuvâ-yı Seyyare'yi ise TBMM kullanmıştır; iki kuvvet farklı yönetimlere bağlıdır.", "Kuranlar farklı.", cevap="A",
 g=("gk", "tablo_svg", ["Kuvvet", "Bağlı olduğu", "Amacı", "Sonucu"],
    [["Kuvâ-yı İnzibatiye", "İstanbul hükûmeti", "Kuvâ-yı Millîye'yi dağıtmak", "Yenilip dağıldı"],
     ["Kuvâ-yı Seyyare", "TBMM", "Ayaklanmaları bastırmak", "Ayaklanmaları bastırdı"]], [92, 80, 104, 112]),
 kok_tipi="olumsuz", beceri="tablo okuma"))

# 6 K6 eşleştirme · orta
S.append(q("görselli", "orta", "K6",
 "Şemada 1920 yılında önemli rol oynayan bazı kişiler ve bu kişilerin rolleri karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-a, II-b, III-c", "I-b, II-c, III-a", "I-c, II-b, III-a", "I-c, II-a, III-b"],
 ["Karıştırılan kişi: Dürrizade Ankara müftüsü değil İstanbul'daki şeyhülislamdır.", "Karıştırılan kişi: Dürrizade ayaklanma çıkarmamış, fetva vermiştir.", "Karıştırılan kişi: Rifat Börekçi ayaklanmamış, fetva yayımlamıştır."],
 "Dürrizade Abdullah Efendi Kuvâ-yı Millîye aleyhine fetva veren şeyhülislamdır; Rifat Börekçi bu fetvaya karşı fetva yayımlayan Ankara müftüsüdür; Anzavur Ahmet Balıkesir-Biga çevresinde ayaklanmıştır.", "I-c, II-a, III-b.", cevap="D",
 g=("gk", "eslestir", [("I", "Dürrizade Abdullah Efendi"), ("II", "Rifat Börekçi"), ("III", "Anzavur Ahmet")],
    [("a", "İstanbul fetvasına karşı fetva yayımlayan Ankara müftüsü"), ("b", "Balıkesir-Biga çevresinde ayaklanan kişi"), ("c", "Kuvâ-yı Millîye aleyhine fetva veren şeyhülislam")], "Kişi", "Rolü"),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 zaman5 · kolay
S.append(q("görselli", "kolay", "K7",
 "Zaman şeridinde bazı gelişmeler oluş sırasına göre verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Sivas Kongresi toplandı.", "TBMM açıldı.", "Sakarya Savaşı kazanıldı.", "Saltanat kaldırıldı."],
 ["Kronoloji: Sivas Kongresi 1919'dadır, Misakımillî'den öncedir.", "Kronoloji: Sakarya Savaşı 1921 yazındadır.", "Kronoloji: Saltanat 1922'de kaldırılmıştır."],
 "Misakımillî Ocak 1920'de kabul edilmiş, TBMM 23 Nisan 1920'de açılmış, Hıyanet-i Vataniye Kanunu 29 Nisan 1920'de çıkarılmıştır.", "23 Nisan 1920 → TBMM.", cevap="B",
 g=("ust", "V16", ["Ocak 1920 · Misakımillî", "?", "29 Nisan 1920 · Hıyanet-i Vataniye Kanunu", "Eylül 1920 · İstiklal Mahkemeleri", "Ocak 1921 · Çerkez Ethem yenildi"], [], 28),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 boşluk · kolay
S.append(q("bağlam", "kolay", "K8",
 "1920'de İstanbul'da toplanan ----, Mustafa Kemal ve bazı arkadaşlarını gıyaplarında idama mahkûm etmiştir. Bu karar Anadolu'da Millî Mücadele'ye duyulan bağlılığı azaltmamıştır.\n\n<b>Bu metindeki boşluğa aşağıdakilerden hangisi getirilmelidir?</b>",
 ["Divan-ı Harp", "İstiklal Mahkemesi", "Heyet-i Temsiliye", "Büyük Millet Meclisi"],
 ["Karıştırılan kurum: İstiklal Mahkemeleri TBMM'nin mahkemeleridir.", "Karıştırılan kurum: Heyet-i Temsiliye Millî Mücadele'yi yöneten kuruldur.", "Karıştırılan kurum: TBMM Ankara'dadır ve Mustafa Kemal'in başkanlığındadır."],
 "İstanbul hükûmetinin kurduğu Divan-ı Harp (savaş mahkemesi), Mayıs 1920'de Mustafa Kemal ve arkadaşları hakkında idam kararı vermiştir.", "Divan-ı Harp.", cevap="A",
 kok_tipi="boşluk", beceri="kavram bilgisi"))

# 9 K9 D/Y renkli harita · zor
S.append(q("görselli", "zor", "K9",
 "Haritada TBMM'ye karşı çıkan bazı ayaklanmalar, çıkış nedenlerine göre farklı renklerle gösterilmiştir. Kırmızı küçük nokta Ankara'yı, turuncu nokta Zara'yı, yeşil nokta Kütahya'yı, mavi noktalar ise Biga, Hendek, Bolu, Yozgat ve Bozkır'ı göstermektedir.\n\n"
 "I. Turuncu noktadaki ayaklanmada İngilizlerin kışkırtması etkili olmuştur.\nII. Yeşil noktadaki ayaklanmayı Kuvâ-yı Millîye'den ayrılan bir lider çıkarmıştır.\n"
 "III. Yeşil noktadaki ayaklanma İstanbul hükûmetinin kışkırtmasıyla çıkmıştır.\nIV. Mavi noktalar ayaklanmaların çoğunun aynı nedenle çıktığını göstermektedir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - Y - D - D", "D - D - Y - D", "Y - D - Y - D", "D - D - Y - Y"],
 ["Kavram yanılgısı: Çerkez Ethem İstanbul'un kışkırtmasıyla değil, düzenli orduya katılmak istemediği için ayaklanmıştır.", "Bilgi eksikliği: Koçgiri ayaklanmasında İngilizlerin kışkırtması etkilidir.", "Okuma hatası: Mavi noktalar haritadaki ayaklanmaların çoğunluğunu oluşturur."],
 "Zara'daki Koçgiri ayaklanmasında İngiliz kışkırtması etkilidir (D). Kütahya'daki ayaklanmayı Çerkez Ethem çıkarmıştır (D) ve bu ayaklanma İstanbul'un kışkırtmasıyla çıkmamıştır (Y). Beş mavi nokta aynı nedenden (İstanbul hükûmetinin kışkırtması) çıkan ayaklanmalardır ve çoğunluktadır (D).", "D, D, Y, D.", cevap="B",
 g=("ust", "V02", [], [], 40), beceri="harita okuma"))

# 10 K10 hata kart6 · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara TBMM'ye karşı çıkan ayaklanmalarla ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["2", "3", "5", "6"],
 ["Doğru bilgi: Delibaş Mehmet Konya'da ayaklanmıştır.", "Doğru bilgi: Anzavur Balıkesir-Biga çevresinde ayaklanmıştır.", "Doğru bilgi: Çapanoğulları Yozgat'ta ayaklanmıştır."],
 "Karadeniz kıyılarında devlet kurmak isteyenler Ermeniler değil, Pontus Rumlarıdır; Ermeniler Doğu Anadolu ve Maraş çevresinde faaliyet göstermiştir.", "6 yanlış.", cevap="D",
 g=("ust", "V31", ["Koçgiri ayaklanması Sivas-Zara çevresinde çıktı.", "Delibaş Mehmet Konya'da ayaklandı.", "Anzavur Balıkesir-Biga çevresinde ayaklandı.",
                   "Bozkır ayaklanması Konya yakınlarında çıktı.", "Çapanoğulları Yozgat'ta ayaklandı.", "Ermeniler Karadeniz kıyısında devlet kurmak istedi."], [], 26, kart_ek(6)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 Tip3d düzeltme · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3d",
 "Bir öğrenci defterine şu cümleyi yazmıştır: “Ayaklanmaları önlemek ve firarileri yargılamak için İstanbul hükûmeti, kararları kesin olan İstiklal Mahkemelerini kurmuştur.”\n\n<b>Bu cümlenin doğru olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“firarileri” yerine “İtilaf askerlerini” yazılmalıdır.", "“kesin” yerine “İstanbul'un onayına bağlı” yazılmalıdır.",
  "“İstiklal Mahkemelerini” yerine “Divan-ı Harbi” yazılmalıdır.", "“İstanbul hükûmeti” yerine “TBMM” yazılmalıdır."],
 ["Yanlış düzeltme: Mahkemeler firarileri yargılamıştır, bu bölüm zaten doğrudur.", "Yanlış düzeltme: Kararlar kesindir, bu bölüm zaten doğrudur.", "Yanlış düzeltme: Divan-ı Harp İstanbul'un mahkemesidir ama ayaklanmaları önlemek için değil, millîcileri cezalandırmak için kullanılmıştır."],
 "İstiklal Mahkemelerini Eylül 1920'de TBMM kurmuştur; cümledeki tek yanlış, kurumu kuran tarafın İstanbul hükûmeti olarak yazılmasıdır.", "İstanbul hükûmeti → TBMM.", cevap="D",
 kok_tipi="düzeltme", beceri="hata düzeltme"))

# 12 Tip3k karar · zor
S.append(q("görselli", "zor", "Tip3k",
 "Görselde 1920 sonunda Batı Cephesi'ndeki bir karargâh canlandırılmıştır. Bu dönemde bazı Kuvâ-yı Millîye birliklerinin TBMM'nin emirlerine uymadığı, kendi bölgelerinde vergi topladığı ve ayrı hareket ettiği görülmüştür.\n\n<b>Bu durum karşısında TBMM'nin alması gereken en uygun karar aşağıdakilerden hangisidir?</b>",
 ["Bütün millî kuvvetleri düzenli ordu çatısı altında toplamak", "Kuvâ-yı Millîye birliklerinin sayısını artırmak",
  "İstanbul hükûmetiyle birleşerek ortak bir ordu kurmak", "Batı Cephesi'ni boşaltarak kuvvetleri Ankara'ya çekmek"],
 ["Sorunu büyütür: Düzensiz birlikleri artırmak disiplinsizliği çoğaltır.", "Amaca aykırı: İstanbul hükûmeti Millî Mücadele'ye karşıdır.", "Amaca aykırı: Cepheyi boşaltmak düşmanın ilerlemesine yol açar."],
 "Düzensiz birliklerin merkezden bağımsız hareket etmesi sorununu çözmek için TBMM düzenli orduyu kurmuş ve millî kuvvetleri bu ordunun içinde toplamıştır.", "Düzenli ordu.", cevap="A",
 g=("ust", "V27", ["Batı Cephesi karargâhı, 1920 (temsilî)"], [], 40), kok_tipi="karar", beceri="karar verme"))

O = [
 oy("Görselde 1920'de bir camide halka fetva okunması canlandırılmıştır. 1920'de İstanbul ve Ankara'da birbirine karşıt iki fetva yayımlanmıştır.",
    [("İstanbul'da Kuvâ-yı Millîye aleyhine fetva veren şeyhülislamın adını yazınız.", 5, "Dürrizade Abdullah Efendi."),
     ("Din adamlarının Ankara fetvasıyla Millî Mücadele'yi desteklemesinin halk üzerindeki etkisini açıklayınız.", 10, "Halkın dinî duygularla TBMM'ye karşı kışkırtılması engellenmiş, halk Millî Mücadele'nin dine aykırı olmadığını görerek TBMM'ye daha çok bağlanmıştır.")],
    g=("ust", "V26", ["Fetvanın okunması, 1920 (temsilî)"], [], 40)),
 oy("Görselde 1920'de bir Anadolu köyü canlandırılmıştır. İstanbul hükûmeti köylerde halkı TBMM'ye karşı kışkırtmaya çalışmıştır.",
    [("İstanbul hükûmetinin halkı TBMM'ye karşı kışkırtmak için başvurduğu iki yolu yazınız.", 5, "Şeyhülislama fetva yayımlatmak; ajan ve propagandacı göndermek / Kuvâ-yı İnzibatiye'yi kurmak."),
     ("Halkın bir bölümünün bu kışkırtmalardan etkilenmesinin nedenlerini açıklayınız.", 10, "Uzun savaşların yorgunluğu, padişaha ve halifeye bağlılık, asker toplama ve vergilere duyulan tepki ile haberleşmenin yetersizliği halkın bir bölümünün kışkırtmalardan etkilenmesine yol açmıştır.")],
    g=("ust", "V28", ["Bir Anadolu köyü, 1920 (temsilî)"], [], 40)),
 oy("Grafikte TBMM'ye karşı ayaklanmalara katılanların gruplara göre sayısı temsilî olarak verilmiştir.",
    [("Grafiğe göre azınlıkların çıkardığı ayaklanmalara katılan kişi sayısını yazınız.", 5, "2500."),
     ("Azınlıkların çıkardığı ayaklanmaların amacını açıklayınız.", 10, "Pontus Rumları Karadeniz'de bir Rum devleti, Ermeniler Doğu Anadolu'da bir Ermeni devleti kurmak istemiş; İtilaf devletlerinin desteğiyle Türk yurdunu parçalamaya çalışmışlardır.")],
    g=("bar", "Ayaklanmalara katılanlar (temsilî)", KATILIM[0], KATILIM[1], "kişi")),
 oy("Kavram haritasının merkezine “Ayaklanmaların sonuçları” yazılmış, dallardan biri boş bırakılmıştır.",
    [("Boş dala yazılabilecek bir sonuç yazınız.", 5, "Kardeş kavgası yaşandı / Can ve mal kaybı oldu."),
     ("Ayaklanmaların Sevr Antlaşması'nın imzalanmasını nasıl kolaylaştırdığını açıklayınız.", 10, "TBMM iç ayaklanmalarla uğraşırken düşman ilerlemiş, Millî Mücadele zayıf görünmüştür; İtilaf devletleri bu durumdan yararlanarak İstanbul hükûmetine Sevr'i daha kolay kabul ettirmiştir.")],
    g=("ust", "V35", ["Düzenli ordu ihtiyacı anlaşıldı", "Yunan ilerleyişi kolaylaştı", "TBMM'nin otoritesi sarsıldı", "Kuvvetler bölündü", "?", "Asker kaçakları arttı", "Ayaklanmaların sonuçları"], [], 28)),
]
if __name__ == "__main__": set_kaydet("7", 5, S, O, tohum=5)
