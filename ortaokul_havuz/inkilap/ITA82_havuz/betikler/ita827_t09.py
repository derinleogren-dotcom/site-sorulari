from arac import *
from ita827_ortak import *
S = []
# 1 K2 V19 · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada bazı yerler numaralarla gösterilmiştir (1 Samsun, 2 Trabzon, 3 Maraş, 4 Kars).\n\n<b>Millî Mücadele yıllarında 3 numaralı yer çevresinde Fransızların desteğiyle Türk halkına saldırılar düzenleyen topluluk aşağıdakilerden hangisidir?</b>",
 ["Pontus Rumları", "Ermeniler", "Çapanoğulları", "Koçgiri aşireti"],
 ["Karıştırılan bölge: Pontus Rumları Karadeniz kıyılarında faaliyet göstermiştir.", "Karıştırılan bölge: Çapanoğulları Yozgat'ta ayaklanmıştır.", "Karıştırılan bölge: Koçgiri ayaklanması Sivas-Zara çevresindedir."],
 "Maraş çevresinde Ermeniler, bölgeyi işgal eden Fransızların desteğiyle Türk halkına saldırılar düzenlemiştir.", "Maraş → Ermeniler.", cevap="B",
 g=("ust", "V19", [], ["1", "2", "3", "4"], 44), beceri="harita okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "TBMM'nin ayaklanmalar karşısındaki tutumuyla ilgili şunlar söylenmiştir:\n\nI. Ayaklanmaları yalnızca askerî yolla değil, hukuki yollarla da önlemeye çalışmıştır.\nII. Ayaklanmaları bastırmak için İstanbul hükûmetinden yardım istemiştir.\nIII. Halkın doğru bilgilendirilmesine önem vermiştir.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Eksik değerlendirme: III de doğrudur.", "Ters bilgi: İstanbul hükûmeti ayaklanmaları kışkırtan taraftır.", "Ters bilgi: II yanlıştır; I eksik bırakılmıştır."],
 "TBMM kanun ve mahkeme gibi hukuki tedbirlerle, Kuvâ-yı Seyyare gibi askerî tedbirlerle ve Anadolu Ajansı'yla halkı bilgilendirerek ayaklanmalarla mücadele etmiştir; İstanbul hükûmeti ise ayaklanmaları kışkırtmıştır.", "I ve III.", cevap="C",
 beceri="genelleme"))

# 3 K3 · kolay
S.append(q("bağlam", "kolay", "K3",
 "TBMM'ye karşı çıkan ayaklanmalar Millî Mücadele'yi çeşitli yönlerden etkilemiştir.\n\n<b>Aşağıdakilerden hangisi bu ayaklanmaların sonuçlarından biri değildir?</b>",
 ["Misakımillî'nin kabul edilmesi", "Düzenli ordu ihtiyacının anlaşılması", "Can ve mal kaybının yaşanması", "Yunan ordusunun ilerlemesinin kolaylaşması"],
 ["Doğru sonuç: Ayaklanmalar düzenli ordu ihtiyacını göstermiştir.", "Doğru sonuç: Ayaklanmalarda can ve mal kaybı yaşanmıştır.", "Doğru sonuç: Kuvvetler bölündüğü için Yunan ilerleyişi kolaylaşmıştır."],
 "Misakımillî Ocak 1920'de, ayaklanmaların çoğundan önce Son Osmanlı Mebusan Meclisi'nde kabul edilmiştir; ayaklanmaların sonucu değildir.", "Misakımillî → önce.", cevap="A",
 kok_tipi="olumsuz", beceri="neden-sonuç"))

# 4 K4 bar · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte 1920-1921 yıllarında bazı İstiklal Mahkemelerinde yargılanan kişi sayısı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre Ankara'da yargılananlar, grafikteki toplam yargılanan sayısının yüzde kaçıdır?</b>",
 ["30", "40", "50", "60"],
 ["Hesap hatası: Konya'nın payı hesaplanmış.", "Hesap hatası: Toplam yanlış alınmış.", "Hesap hatası: Ankara ve Eskişehir birlikte alınmış."],
 "İstiklal Mahkemeleri ayaklanmaların ve firarilerin yoğun olduğu bölgelerde kurulmuştur.", "300 ÷ 600 × 100 = 50.", cevap="C",
 g=("bar", "Yargılanan kişi sayısı (temsilî)", YARGI[0], YARGI[1], "kişi"), beceri="hesaplama"))

# 5 K5 venn · orta
S.append(q("görselli", "orta", "K5",
 "Şemada Millî Mücadele dönemindeki iki silahlı kuvvetin özellikleri karşılaştırılmış, ortak alan boş bırakılmıştır.\n\n<b>Ortak alana aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Ayaklanmaları bastırmıştır.", "Halife adına savaştığını ileri sürmüştür.", "Sevr Antlaşması'nı imzalamıştır.", "1920 yılında faaliyet göstermiştir."],
 ["Yalnız bir tarafa ait: Ayaklanmaları Kuvâ-yı Seyyare bastırmıştır.", "Yalnız bir tarafa ait: Halife adına savaştığını Kuvâ-yı İnzibatiye ileri sürmüştür.", "İkisine de ait değil: Sevr'i İstanbul hükûmetinin temsilcileri imzalamıştır."],
 "Kuvâ-yı İnzibatiye İstanbul hükûmetine, Kuvâ-yı Seyyare TBMM'ye bağlıdır; ikisinin ortak özelliği 1920 yılında faaliyet göstermiş silahlı kuvvetler olmalarıdır.", "1920'de faaliyet.", cevap="D",
 g=("gk", "venn", "Kuvâ-yı İnzibatiye", "Kuvâ-yı Seyyare", ["İstanbul hükûmetine bağlı", "Kuvâ-yı Millîye ile savaştı"], ["?"], ["TBMM'ye bağlı", "Gezici bir kuvvetti"]),
 beceri="karşılaştırma"))

# 6 K6 eşleştir 4+4 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda bazı kavramlar, sağ sütununda bu kavramların anlamları karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-a, 2-d, 3-b, 4-c", "1-b, 2-d, 3-a, 4-c", "1-b, 2-c, 3-a, 4-d", "1-d, 2-b, 3-a, 4-c"],
 ["Karıştırılan anlam: Firari askerlikten kaçan kişidir.", "Karıştırılan anlam: Fetva dinî hükümdür, gıyabi karar ise kişi yokken verilen karardır.", "Karıştırılan anlam: Firari ile fetva karıştırılmıştır."],
 "Firari askerlikten kaçan kişi, fetva dinî konuda verilen hüküm, hıyanet-i vataniye vatana ihanet, gıyabi karar ise kişi mahkemede bulunmadan verilen karardır.", "1-b, 2-d, 3-a, 4-c.", cevap="B",
 g=("ust", "V32", ["Firari", "Fetva", "Hıyanet-i vataniye", "Gıyabi karar",
                   "Vatana ihanet", "Askerlikten kaçan kişi", "Kişi bulunmadan verilen mahkeme kararı", "Dinî konuda verilen hüküm"], [], 30, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 sıralama · orta
S.append(q("öncüllü", "orta", "K7",
 "Aşağıda Millî Mücadele dönemindeki bazı gelişmeler karışık olarak verilmiştir:\n\nI. Koçgiri ayaklanmasının bastırılması\nII. Şeyhülislam fetvasının yayımlanması\nIII. İstiklal Mahkemelerinin kurulması\nIV. Birinci Anzavur ayaklanmasının çıkması\n\n"
 "<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["IV - II - III - I", "II - IV - III - I", "IV - III - II - I", "IV - II - I - III"],
 ["Kronoloji: Birinci Anzavur ayaklanması (Ekim 1919) fetvadan (Nisan 1920) öncedir.", "Kronoloji: Şeyhülislam fetvası (Nisan 1920) İstiklal Mahkemelerinden (Eylül 1920) öncedir.", "Kronoloji: Koçgiri 1921'de bastırılmıştır, en sondadır."],
 "Birinci Anzavur ayaklanması Ekim 1919'da çıkmış, Şeyhülislam fetvası Nisan 1920'de yayımlanmış, İstiklal Mahkemeleri Eylül 1920'de kurulmuş, Koçgiri ayaklanması 1921'de bastırılmıştır.", "IV → II → III → I.", cevap="A",
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 kavram6 · kolay
S.append(q("görselli", "kolay", "K8",
 "Kavram haritasının merkezine “Hıyanet-i Vataniye Kanunu” yazılmış, dallardan biri boş bırakılmıştır.\n\n<b>Boş dala aşağıdakilerden hangisi yazılabilir?</b>",
 ["İstanbul hükûmetince çıkarıldı", "Saltanatı kaldırdı", "Halifeliği kaldırdı", "Ayaklanmaları caydırmayı amaçladı"],
 ["Karıştırılan taraf: Kanunu TBMM çıkarmıştır.", "Kronoloji: Saltanat 1922'de kaldırılmıştır.", "Kronoloji: Halifelik 1924'te kaldırılmıştır."],
 "Hıyanet-i Vataniye Kanunu, meclise karşı çıkanları vatan haini sayarak ayaklanmaları caydırmayı ve meclisin otoritesini korumayı amaçlamıştır.", "Caydırma.", cevap="D",
 g=("ust", "V35", ["29 Nisan 1920", "TBMM'nin ilk kanunlarından", "Meclise karşı çıkan vatan haini sayılır", "Meclisin otoritesini korur", "?", "Yasama yetkisinin kullanılması", "Hıyanet-i Vataniye Kanunu"], [], 28),
 beceri="sınıflama"))

# 9 K9 D/Y gazete · zor
S.append(q("görselli", "zor", "K9",
 "Görselde 1921'de yayımlanan bir gazete haberi canlandırılmıştır.\n\n"
 "I. Haber, düzenli ordunun iç düzenin sağlanmasında da kullanıldığını gösterir.\nII. Ethem'in son durumu, ayaklanmasının düşmanın işine yaradığını gösterir.\n"
 "III. Haberdeki ayaklanma İstanbul hükûmetinin kışkırtmasıyla çıkmıştır.\nIV. Haberdeki gelişme I. İnönü Muharebesi'nin yapıldığı dönemde yaşanmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - D", "D - Y - Y - D", "Y - D - Y - D", "D - D - D - Y"],
 ["Bilgi eksikliği: Ethem'in Yunanlılara sığınması ayaklanmanın düşmana yaradığını gösterir.", "Bilgi eksikliği: Düzenli ordu birlikleri ayaklanmayı bastırmıştır.", "Kavram yanılgısı: Ethem İstanbul'un kışkırtmasıyla değil, düzenli orduya katılmak istemediği için ayaklanmıştır."],
 "Ayaklanmayı düzenli ordu bastırmıştır (D). Ethem'in Yunanlılara sığınması ayaklanmanın düşmanın işine yaradığını gösterir (D). Ayaklanma İstanbul'un kışkırtmasıyla çıkmamıştır (Y). Ocak 1921, I. İnönü Muharebesi'nin yapıldığı dönemdir (D).", "D, D, Y, D.", cevap="A",
 g=("ust", "V07", ["Ethem'in kuvvetleri dağıtıldı", "Kütahya, Ocak 1921", "Düzenli ordu birlikleri, TBMM'ye karşı ayaklanan Ethem'in kuvvetlerini dağıtmış; Ethem Yunan ordusuna sığınmıştır."], [], 30),
 beceri="değerlendirme"))

# 10 K10 hata kart6 · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara TBMM'nin ve Millî Mücadele yanlılarının ayaklanmalara karşı aldığı tedbirlerle ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru bilgi: Anadolu Ajansı haberleri telgrafla yaymıştır.", "Doğru bilgi: Hıyanet-i Vataniye Kanunu 29 Nisan 1920'de kabul edilmiştir.", "Doğru bilgi: Ankara fetvasına Rifat Börekçi öncülük etmiştir."],
 "İstiklal Mahkemeleri Eylül 1920'de kurulmuştur; Sevr Antlaşması ise 10 Ağustos 1920'de imzalanmıştır. Bu nedenle mahkemeler Sevr'den sonra kurulmuştur.", "3 yanlış.", cevap="C",
 g=("ust", "V31", ["Anadolu Ajansı haberleri telgrafla yaydı.", "Hıyanet-i Vataniye Kanunu 29 Nisan 1920'de kabul edildi.", "İstiklal Mahkemeleri Sevr Antlaşması'ndan önce kuruldu.",
                   "Ankara fetvası Rifat Börekçi'nin öncülüğünde verildi.", "Kuvâ-yı Seyyare gezici bir kuvvetti.", "Ankara fetvası halkın Millî Mücadele'ye bağlılığını artırdı."], [], 26, kart_ek(6)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 K13 görüş · zor
S.append(q("görselli", "zor", "K13",
 "Görseldeki öğrenciler (soldan sağa Emre, Zeynep ve Can) Anadolu Ajansı hakkında konuşmaktadır.\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
 ["Yalnız Emre", "Emre ve Can", "Zeynep ve Can", "Emre, Zeynep ve Can"],
 ["Eksik değerlendirme: Can'ın söylediği de doğrudur.", "Hatalı bilgi kabulü: Ajans yalnızca yurt dışına değil, yurt içine de haber vermiştir.", "Hatalı bilgi kabulü: Zeynep'in söylediği yanlıştır."],
 "Ajans doğru haberlerle İstanbul basınının yanlış haberlerinin etkisini azaltmıştır (Emre doğru). Ajans hem yurt içine hem yurt dışına haber vermiştir (Zeynep yanlış). Doğru haber, kışkırtmalara karşı bir mücadele aracı olmuştur (Can doğru).", "Emre ve Can.", cevap="B",
 g=("ust", "V34", ["Ajans, İstanbul basınının yanlış haberlerinin etkisini azalttı.", "Ajans yalnızca yurt dışına haber verdi.", "Doğru haber, ayaklanmalarla mücadelede bir silah gibi kullanıldı."], [], 30),
 kok_tipi="görüş", beceri="değerlendirme"))

# 12 Tip3k karar · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3k",
 "Görselde 1920'de bir Anadolu köyü canlandırılmıştır. Bu köye gelen bazı kişiler “Ankara'daki meclis padişaha karşıdır, ona destek olmak günahtır.” diyerek halkı kararsız bırakmıştır.\n\n<b>TBMM'nin bu köyde halkın güvenini kazanmak için alabileceği en uygun karar aşağıdakilerden hangisidir?</b>",
 ["Köy halkını İstanbul'a göndermek", "Köyle bütün haberleşmeyi kesmek",
  "Köyü süresiz olarak bütün vergilerden muaf tutmak", "Ankara fetvasını ve meclisin amaçlarını köy halkına doğru biçimde duyurmak"],
 ["Amaca aykırı: Halkı İstanbul'a göndermek kışkırtmanın etkisini artırır.", "Amaca aykırı: Haberleşmeyi kesmek yanlış haberlerin düzeltilmesini engeller.", "Sürdürülemez: Savaş koşullarında süresiz vergi muafiyeti ordunun ihtiyaçlarını karşılayamaz ve sorunun kaynağına inmez."],
 "Sorunun kaynağı dinî gerekçeli yanlış bilgidir; bu nedenle en uygun çözüm Ankara fetvası ve meclisin amaçlarının halka doğru biçimde anlatılmasıdır.", "Doğru bilgilendirme.", cevap="D",
 g=("ust", "V28", ["Bir Anadolu köyü, 1920 (temsilî)"], [], 40), kok_tipi="karar", beceri="karar verme"))

O = [
 oy("Haritada TBMM'ye karşı çıkan bazı ayaklanmalar, çıkış nedenlerine göre farklı renklerle gösterilmiştir. Kırmızı küçük nokta Ankara'yı, mavi noktalar Biga, Hendek, Bolu, Yozgat ve Bozkır'ı, turuncu nokta Zara'yı, yeşil nokta Kütahya'yı göstermektedir.",
    [("Mavi noktalarla gösterilen ayaklanmaların ortak çıkış nedenini yazınız.", 5, "İstanbul hükûmetinin kışkırtması."),
     ("Ayaklanmaların büyük kısmının Ankara'ya yakın yerlerde çıkmasının TBMM için yarattığı tehlikeyi açıklayınız.", 10, "Ayaklanmalar meclisin bulunduğu merkezi kuşatmış, Ankara'nın İstanbul ve Batı Cephesi ile bağlantısını kesme tehlikesi doğurmuş, meclisin güvenliğini doğrudan tehdit etmiştir.")],
    g=("ust", "V02", [], [], 40)),
 oy("Bir öğrenci “Ayaklanmalar olmasaydı TBMM düşmana karşı daha erken başarı kazanabilirdi.” görüşünü savunmaktadır.",
    [("Bu görüşü destekleyen bir kanıt yazınız.", 5, "Ayaklanmalar sürerken Yunan ordusunun 1920 yazında Bursa ve Uşak'a kadar ilerlemesi."),
     ("Ayaklanmaların ardından alınan tedbirlerin Millî Mücadele'yi uzun vadede nasıl güçlendirdiğini açıklayınız.", 10, "Ayaklanmalar sonrasında düzenli ordu kurulmuş, TBMM'nin otoritesi yerleşmiş, halk doğru bilgilendirilerek meclise bağlanmıştır; bu gelişmeler sonraki zaferlerin temelini oluşturmuştur.")]),
 oy("Grafikte 1920 yılının bazı aylarında TBMM'ye bağlılık bildiren telgrafların sayısı temsilî olarak verilmiştir.",
    [("Grafiğe göre Nisan'dan Temmuz'a telgraf sayısındaki artışı yazınız.", 5, "160."),
     ("Halkın TBMM'ye bağlılığının bu dönemde artmasının nedenlerini açıklayınız.", 10, "Ankara fetvası dinî kışkırtmanın etkisini kırmış, Anadolu Ajansı doğru haberleri yaymış, Hıyanet-i Vataniye Kanunu ve alınan diğer tedbirler meclisin otoritesini güçlendirmiştir.")],
    g=("bar", "Bağlılık telgrafları (temsilî)", BAGLILIK[0], BAGLILIK[1], "telgraf")),
 oy("Görselde 1920'de Anadolu Ajansı'nın çalışmaları canlandırılmıştır.",
    [("Anadolu Ajansı'nın kuruluş tarihini yazınız.", 5, "6 Nisan 1920."),
     ("Ajansın İstanbul hükûmetinin propagandasına karşı nasıl bir rol üstlendiğini açıklayınız.", 10, "Ajans, Millî Mücadele'ye ilişkin doğru haberleri telgrafla en uzak yerlere ulaştırmış, İstanbul'dan yayılan yanlış haberlerin ve kışkırtmaların etkisini azaltmıştır.")],
    g=("ust", "V23", ["Anadolu Ajansı, 1920 (temsilî)"], [], 40)),
]
if __name__ == "__main__": set_kaydet("7", 9, S, O, tohum=9)
