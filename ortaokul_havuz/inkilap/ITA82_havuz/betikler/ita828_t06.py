from arac import *
from ita828_ortak import *
S = []
# 1 K2 boğazlar · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada Marmara çevresindeki bazı yerler numaralarla gösterilmiştir (1 Çanakkale, 2 İstanbul, 3 Edirne). Taralı alan Sevr Antlaşması'nda özel olarak düzenlenen bölgeyi göstermektedir.\n\n<b>Sevr'e göre taralı alanın yönetimi kime bırakılmıştır?</b>",
 ["Yunanistan", "İtalya", "Uluslararası Boğazlar Komisyonu", "Osmanlı Devleti"],
 ["Karıştırılan taraf: Yunanistan'a Doğu Trakya ve İzmir bırakılmıştır.", "Karıştırılan taraf: İtalya'ya Antalya çevresi bırakılmıştır.", "Ters bilgi: Boğazlar Türklerin denetiminden çıkarılmıştır."],
 "Sevr'e göre Boğazlar bölgesi, İtilaf devletlerinin denetimindeki uluslararası bir komisyonun yönetimine bırakılmıştır.", "Boğazlar Komisyonu.", cevap="C",
 g=("ust", "V19", [], ["1", "2", "3"], 44), beceri="harita okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Sevr Antlaşması'nın askerî hükümleriyle ilgili şunlar söylenmiştir:\n\nI. Zorunlu askerlik kaldırılacaktı.\nII. Ağır silah, savaş uçağı ve savaş gemisi bulundurulamayacaktı.\nIII. Türk ordusu Boğazların savunmasıyla görevlendirilecekti.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız II", "I ve II", "I ve III", "I, II ve III"],
 ["Eksik değerlendirme: I de doğrudur.", "Ters bilgi: Boğazlar komisyona bırakıldığı için Türk ordusuna böyle bir görev verilmemiştir.", "Ters bilgi: III yanlıştır."],
 "Sevr'e göre zorunlu askerlik kaldırılacak, Türkler ağır silah, savaş uçağı ve savaş gemisi bulunduramayacaktı; Boğazlar ise uluslararası komisyona bırakılmıştı.", "I ve II.", cevap="B",
 beceri="ayırt etme"))

# 3 K3 renkli harita · kolay
S.append(q("görselli", "kolay", "K3",
 RENK + ".\n\n<b>Bu haritaya göre aşağıdakilerden hangisi söylenemez?</b>",
 ["Ege kıyısının bir bölümü Yunanistan'a bırakılmıştır.", "Doğu Anadolu'da Ermenilere bölge ayrılmıştır.",
  "Akdeniz kıyısında İtalya ve Fransa'ya bölge ayrılmıştır.", "Karadeniz kıyısının tamamı Yunanistan'a bırakılmıştır."],
 ["Söylenebilir: İzmir ve çevresi mavi renklidir.", "Söylenebilir: Doğu Anadolu kırmızı renklidir.", "Söylenebilir: Akdeniz kıyısında yeşil ve mor bölgeler vardır."],
 "Haritada Karadeniz kıyısı renklendirilmemiştir; Sevr'e göre Karadeniz kıyısının bir bölümü Türklere bırakılmıştır.", "Karadeniz Yunan değil.", cevap="D",
 g=("ust", "V01", ["Sevr Antlaşması'na göre paylaşım (temsilî)"], [], 40), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 bar · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Sevr'in imzalanmasından sonraki aylarda halkın TBMM'ye yaptığı bağışlar temsilî olarak verilmiştir.\n\n<b>Grafiğe göre Ağustos-Kasım arasında yapılan toplam bağış kaç bin liradır?</b>",
 ["300", "350", "400", "450"],
 ["Hesap hatası: Kasım değeri eksik toplanmış.", "Hesap hatası: Bir ay yanlış okunmuş.", "Hesap hatası: Bir değer iki kez toplanmış."],
 "Sevr'den sonra halkın Millî Mücadele'ye maddi desteği her ay artmıştır.", "50 + 80 + 110 + 160 = 400.", cevap="C",
 g=("bar", "TBMM'ye yapılan bağışlar (temsilî)", BAGIS[0], BAGIS[1], "bin lira"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("bağlam + uzun şıklı", "orta", "K5",
 "Tabloda Sevr Antlaşması'nın bazı hükümleri ve bu hükümlerin etkilediği alanlar verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Sevr yalnızca askerî alanda düzenlemeler getirmiştir.", "Sevr ekonomik bağımsızlığı güçlendirmiştir.",
  "Sevr'in hükümleri yalnızca Boğazlarla ilgilidir.", "Sevr, Türk egemenliğini siyasi, askerî ve ekonomik alanlarda sınırlamıştır."],
 ["Tablo okuma hatası: Tabloda siyasi ve ekonomik hükümler de vardır.", "Tablo okuma hatası: Kapitülasyonlar ve mali denetim ekonomik bağımsızlığı yok eder.", "Tablo okuma hatası: Tabloda farklı konular vardır."],
 "Tabloda Boğazlar (siyasi), ordu (askerî), kapitülasyonlar ve maliye (ekonomik) hükümleri yer almaktadır; Sevr egemenliği her alanda sınırlamıştır.", "Çok yönlü sınırlama.", cevap="D",
 g=("gk", "tablo_svg", ["Hüküm", "Etkilediği alan"],
    [["Boğazlar komisyona bırakılacak", "Siyasi"], ["Ordu küçültülecek", "Askerî"], ["Kapitülasyonlar genişletilecek", "Ekonomik"], ["Maliye denetim altına alınacak", "Ekonomik"]], [238, 150]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada Sevr Antlaşması'nın imzalanma sürecinde adı geçen bazı kişiler ve bu kişilerin rolleri karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-a, II-b, III-c", "I-c, II-b, III-a", "I-b, II-c, III-a", "I-b, II-a, III-c"],
 ["Karıştırılan rol: Topçu Rıza Paşa padişah değildir.", "Karıştırılan rol: Topçu Rıza Paşa antlaşmayı imzalamamış, karşı çıkmıştır.", "Karıştırılan rol: Hadi Paşa şuraya başkanlık etmemiştir."],
 "Topçu Rıza Paşa Saltanat Şurası'nda imzaya karşı çıkan tek üyedir; Hadi Paşa Sevr'i imzalayan heyettedir; Vahdettin ise şuraya başkanlık eden padişahtır.", "I-b, II-c, III-a.", cevap="C",
 g=("gk", "eslestir", [("I", "Topçu Rıza Paşa"), ("II", "Hadi Paşa"), ("III", "Vahdettin")],
    [("a", "Saltanat Şurası'na başkanlık eden padişah"), ("b", "Şurada imzaya karşı çıkan tek üye"), ("c", "Sevr'i imzalayan heyetin üyesi")], "Kişi", "Rolü"),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 merdiven · orta
S.append(q("görselli", "orta", "K7",
 "Basamaklara 1920 yılındaki bazı gelişmeler oluş sırasına göre yazılmış, bir basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Yunan ordusu Batı Anadolu'da yeni bir ileri harekâta başladı.", "Lozan Antlaşması imzalandı.", "Mondros Ateşkesi imzalandı.", "Mudanya Ateşkesi imzalandı."],
 ["Kronoloji: Lozan 1923'tedir.", "Kronoloji: Mondros 1918'dedir.", "Kronoloji: Mudanya 1922'dedir."],
 "TBMM Nisan 1920'de açılmış, Yunan ordusu Haziran 1920'de İtilaf devletlerinin onayıyla Batı Anadolu'da ileri harekâta başlamış, Sevr 10 Ağustos 1920'de imzalanmış, TBMM de ardından imzalayanları vatan haini ilan etmiştir. Bu Yunan ilerleyişi, Sevr'i kabul ettirmek için bir baskı aracı olarak da kullanılmıştır.", "Haziran 1920 → Yunan taarruzu.", cevap="A",
 g=("ust", "V28", ["Mart 1920 · İstanbul işgal edildi", "Nisan 1920 · TBMM açıldı", "?", "10 Ağustos 1920 · Sevr imzalandı", "Ağustos 1920 · TBMM imzalayanları vatan haini ilan etti"], [], 26),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 boşluk · kolay
S.append(q("bağlam", "kolay", "K8",
 "Sevr Antlaşması'na göre İzmir ve çevresi Yunan yönetimine bırakılacak, beş yıl sonra bölgede ---- yapılarak bölgenin kime ait olacağına karar verilecekti.\n\n<b>Bu cümledeki boşluğa aşağıdakilerden hangisi getirilmelidir?</b>",
 ["halkoylaması", "seçim", "nüfus sayımı", "nüfus mübadelesi"],
 ["Karıştırılan kavram: Seçim yönetici belirlemek içindir.", "Karıştırılan kavram: Nüfus sayımı bir karar yöntemi değildir.", "Karıştırılan kavram: Nüfus mübadelesi Lozan'da gündeme gelmiştir."],
 "Sevr'e göre İzmir ve çevresinde beş yıl sonra halkoylaması yapılması öngörülmüştü; işgal altında yapılacak bu oylama bölgenin Yunanistan'a bağlanmasının yolunu açıyordu.", "halkoylaması.", cevap="A",
 kok_tipi="boşluk", beceri="kavram bilgisi"))

# 9 K9 D/Y meclis balon · zor
S.append(q("görselli", "zor", "K9",
 "Görselde 1920'de TBMM'de Sevr Antlaşması'nın görüşüldüğü bir oturum canlandırılmıştır. Balonlarda iki milletvekilinin sözleri verilmiştir.\n\n"
 "I. Konuşmacılar İstanbul hükûmetinin meşruluğunu sorgulamaktadır.\nII. Konuşmacılar millî egemenliği esas almaktadır.\n"
 "III. Konuşmacılar kurtuluş için İtilaf devletlerinden yardım beklemektedir.\nIV. Sağdaki söz Amasya Genelgesi'ndeki bir ilkeyle benzerlik göstermektedir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - D", "D - D - Y - D", "D - Y - Y - D", "Y - D - Y - D"],
 ["Okuma hatası: Konuşmacılar kurtuluşu milletin kararlılığında görür.", "Bilgi eksikliği: Sözler milletin iradesini esas alır.", "Okuma hatası: Soldaki söz İstanbul hükûmetinin meşruluğunu sorgular."],
 "Soldaki söz İstanbul hükûmetinin milleti temsil edemeyeceğini söyler (D); iki söz de milletin iradesini esas alır (D). Kurtuluş İtilaf devletlerinde değil milletin kararlılığında görülür (Y). Sağdaki söz, Amasya Genelgesi'ndeki “Milletin bağımsızlığını yine milletin azim ve kararı kurtaracaktır.” ilkesine benzer (D).", "D, D, Y, D.", cevap="B",
 g=("ust", "V04", ["Sevr'i kabul eden İstanbul hükûmeti milletin iradesini temsil edemez.", "Milletin kurtuluşu yine milletin azim ve kararlılığına bağlıdır."], [], 28),
 beceri="değerlendirme"))

# 10 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "5"],
 ["Kavram yanılgısı: Sevr'e göre Boğazlar Türklerin denetiminden çıkarılmıştır.", "Kavram yanılgısı: Sevr'e göre Türk ordusu sınırlandırılmıştır.", "Kavram yanılgısı: Sevr'e göre Doğu Trakya Yunanistan'a bırakılmıştır."],
 "Doğu Trakya Yunanistan'a bırakılmıştır (D). Türk ordusu sınırlandırılmıştır (D). Boğazlar Türklerin denetiminde kalmamış, uluslararası komisyona verilmiştir (Y).", "D → D → Y = 2.", cevap="B",
 g=("ust", "V12", ["Sevr'e göre Doğu Trakya Yunanistan'a bırakıldı.", "Sevr'e göre Türk ordusu sınırlandırıldı.", "Sevr'e göre Doğu Anadolu Türklere bırakıldı.",
                   "Sevr'e göre Boğazlar Türklerin denetiminde kaldı.", "Sevr'i TBMM onayladı.",
                   "Sevr'e göre kapitülasyonlar kaldırıldı.", "Sevr'i Mebusan Meclisi onayladı."], [], 26, agac_ek()),
 beceri="değerlendirme"))

# 11 Tip3d düzeltme · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3d",
 "Bir öğrenci defterine şu cümleyi yazmıştır: “Sevr Antlaşması'nı Ankara hükûmeti adına bir heyet imzalamış, İstanbul hükûmeti ise antlaşmayı tanımayarak imzalayanları vatan haini ilan etmiştir.”\n\n<b>Bu cümlenin doğru olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“Ankara hükûmeti” ile “İstanbul hükûmeti” ifadelerinin yerleri değiştirilmelidir.", "“imzalamış” yerine “reddetmiş” yazılmalıdır.",
  "“Sevr Antlaşması'nı” yerine “Lozan Antlaşması'nı” yazılmalıdır.", "“vatan haini” yerine “kahraman” yazılmalıdır."],
 ["Yetersiz düzeltme: Bu durumda heyet antlaşmayı reddetmiş olur, cümle yine yanlış kalır.", "Yanlış düzeltme: Lozan'ı imzalayanlar vatan haini ilan edilmemiştir.", "Yanlış düzeltme: Bu değişiklik cümleyi daha da yanlış yapar."],
 "Sevr'i İstanbul hükûmetinin heyeti imzalamış, TBMM (Ankara) antlaşmayı tanımayarak imzalayanları vatan haini ilan etmiştir; iki yönetimin yerleri değiştirilince cümle doğru olur.", "Yer değiştirme.", cevap="A",
 kok_tipi="düzeltme", beceri="hata düzeltme"))

# 12 H1 harita + söz · orta
S.append(q("görselli", "orta", "H1",
 "Haritada Sevr'e göre Türklere bırakılan alan koyu renkle temsilî olarak gösterilmiştir. 1920'de bir yabancı gazeteci şöyle yazmıştır: “Sevr, Türkleri Anadolu'nun ortasında küçük bir bölgeye sıkıştırmıştır.” (temsilî)\n\n<b>Harita ve gazetecinin sözü birlikte değerlendirildiğinde aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Sevr, Türklere bütün kıyıları bırakmıştır.", "Sevr, Türk topraklarını genişletmiştir.",
  "Sevr, yalnızca Doğu Anadolu'yu Türklerden almıştır.", "Sevr, Türklerin Ege ve Akdeniz'e açılan kıyılarını ellerinden almıştır."],
 ["Kaynakla çelişir: Haritada Ege ve Akdeniz kıyıları Türklere bırakılmamıştır.", "Kaynakla çelişir: Gazeteci Türklerin küçük bir alana sıkıştırıldığını söyler.", "Kaynakla çelişir: Haritada batı ve güney kıyıları da alanın dışındadır."],
 "Haritada Türklere bırakılan alan Orta Anadolu ve Karadeniz kıyısının bir bölümünden ibarettir; Ege ve Akdeniz kıyıları alanın dışındadır. Gazetecinin sözü de bu sıkıştırılmayı vurgular.", "Ege ve Akdeniz yok.", cevap="D",
 g=("ust", "V03", ["Sevr'e göre Türklere bırakılan alan (temsilî)"], [], 40), kok_tipi="kaynak", beceri="kaynak yorumlama"))

O = [
 oy("Haritada Millî Mücadele'de önemli savaşların yapıldığı bazı yerler numaralarla gösterilmiştir (1 İnönü, 2 Sakarya, 3 Kars, 4 Antep).",
    [("Sevr'den sonra Fransızlara karşı mücadele edilen cepheye ait yerin numarasını yazınız.", 5, "4 (Antep, Güney Cephesi)."),
     ("Güney Cephesi'ndeki mücadelenin Sevr'e karşı tepki olarak önemini açıklayınız.", 10, "Güney'de düzenli ordu yokken halk Kuvâ-yı Millîye birlikleriyle Fransızlara ve Ermenilere karşı direnmiş; bu direniş Fransızların Ankara Antlaşması'yla bölgeden çekilmesini sağlayarak Sevr'in Güney'le ilgili hükmünü ortadan kaldırmıştır.")],
    g=("ust", "V20", [], ["1", "2", "3", "4"], 44)),
 oy("Kavram haritasının merkezine “Sevr'in askerî hükümleri” yazılmış, dallardan biri boş bırakılmıştır.",
    [("Boş dala yazılabilecek bir askerî hüküm yazınız.", 5, "Zorunlu askerlik kaldırılacak / savaş uçağı bulundurulamayacak / savaş gemisi bulundurulamayacak."),
     ("Bu askerî hükümlerle İtilaf devletlerinin neyi amaçladığını açıklayınız.", 10, "Türkleri kendilerini savunamayacak kadar güçsüz bırakmak, böylece paylaşımı kalıcı kılmak ve Türklerin yeniden güçlenip bağımsızlığını kazanmasını engellemek amaçlanmıştır.")],
    g=("ust", "V34", ["Ordu 50.000 kişiyle sınırlanacak", "Ağır silah yasak", "Zorunlu askerlik kaldırılacak", "Savaş uçağı yasak", "?", "Askerî denetim komisyonu", "Sevr'in askerî hükümleri"], [], 26)),
 oy("Şemada Mondros Ateşkes Antlaşması ile Sevr Antlaşması karşılaştırılmış, ortak alan boş bırakılmıştır.",
    [("Ortak alana yazılabilecek bir özellik yazınız.", 5, "İkisi de İtilaf devletleriyle Osmanlı Devleti arasında imzalanmıştır / İkisi de Türk egemenliğini sınırlamıştır."),
     ("Mondros Ateşkesi'nin Sevr'e nasıl zemin hazırladığını açıklayınız.", 10, "Mondros ile ordu terhis edilmiş ve İtilaf devletlerine istedikleri yeri işgal etme hakkı tanınmıştı; bu işgaller sonucunda paylaşım fiilen başlamış, Sevr bu paylaşımı antlaşmayla kesinleştirmeye çalışmıştır.")],
    g=("gk", "venn", "Mondros", "Sevr", ["Ateşkes antlaşması", "1918"], ["?"], ["Barış antlaşması", "1920"])),
 oy("Görselde 1920'de Anadolu'da Sevr'e karşı yazılar yayımlayan gazeteler canlandırılmıştır. Gazetelerde Sevr'i “idam fermanı” olarak niteleyen sözlere yer verilmiştir.",
    [("Sevr'i “idam fermanı” olarak nitelendiren Millî Mücadele liderini yazınız.", 5, "Mustafa Kemal."),
     ("Sevr'in “idam fermanı” olarak nitelendirilmesinin nedenlerini açıklayınız.", 10, "Sevr, Türk yurdunu paylaştırıyor, orduyu güçsüzleştiriyor, kapitülasyonlar ve mali denetimle ekonomik bağımsızlığı yok ediyordu; uygulanması Türk milletinin bağımsız bir devlet olarak varlığının sona ermesi demekti.")],
    g=("ust", "V23", ["Anadolu gazeteleri, 1920 (temsilî)"], [], 40)),
]
if __name__ == "__main__": set_kaydet("8", 6, S, O, tohum=6)
