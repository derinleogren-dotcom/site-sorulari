from arac import *
S = []
AM = [("Almanlar", 23), ("Macarlar", 20), ("Çekler", 13), ("Polonyalılar", 10), ("Ukraynalılar", 8), ("Rumenler", 6), ("Hırvatlar", 5), ("Diğerleri", 15)]
# 1 K2 pasta · orta
S.append(q("grafikli", "orta", "K2",
 "Grafikte 1910 yılında Avusturya-Macaristan İmparatorluğu'nun nüfusunun milletlere göre yaklaşık dağılımı verilmiştir.\n\n"
 "<b>Grafik, Fransız İhtilali'nin yaydığı fikirlerle birlikte değerlendirildiğinde aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Milliyetçilik akımı, imparatorluğun dağılma tehlikesini artırmıştır.", "İmparatorlukta nüfusun yarıdan fazlası tek bir milletten oluşmaktadır.",
  "Macarlar, imparatorluktaki en kalabalık topluluktur.", "İmparatorluk, Slav halklarını Rusya'ya karşı koruyan bir güç olarak görülmüştür."],
 ["Veri okuma: En büyük topluluk %23'tür.", "Veri okuma: En kalabalık topluluk Almanlardır.", "Kavram yanılgısı: Rusya, Avusturya'daki Slavları kışkırtmıştır."],
 "Fransız İhtilali'nin yaydığı milliyetçilik, çok uluslu imparatorlukları parçalanma tehlikesiyle karşı karşıya bırakmıştır.",
 "Hiçbir millet %25'i geçmiyor; çok uluslu yapı + milliyetçilik → dağılma tehlikesi.",
 g=("pasta", "Avusturya-Macaristan nüfusu, 1910 (yaklaşık)", AM), beceri="grafik yorumlama"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü + bağlam", "orta", "K1",
 "1905 ve 1911 yıllarında Almanya, Fransa'nın Kuzey Afrika'daki Fas'ı kendi denetimine alma girişimlerine karşı çıktı. İki kriz de savaşın eşiğine gelinerek atlatıldı. "
 "Her iki krizde İngiltere, Fransa'yı destekledi; sonunda Fas, Fransa'nın denetimine girdi.\n\n"
 "Bu bilgilere göre,\nI. Sömürge toprakları büyük devletler arasında gerginliğe yol açmıştır.\nII. İngiltere ile Fransa arasındaki yakınlaşma güçlenmiştir.\n"
 "III. Almanya, Fas'ı sömürgesi hâline getirmiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "I, II ve III"],
 ["Eksik adım: İngiltere'nin Fransa'yı desteklemesi II'yi gösterir.", "Metinle çelişir: Fas Fransa'nın denetimine girmiştir.", "Metinle çelişir: III yanlıştır."],
 "Fas krizleri, sömürge rekabetinin bloklaşmayı nasıl güçlendirdiğinin örneğidir.", "Kriz → I; İngiltere Fransa'yı destekledi → II; Fas Fransa'ya → III Y.",
 cevap="C", sabit=True))

# 3 K7 sıralama · zor (olay kartları)
S.append(q("görselli", "zor", "K7",
 "Yukarıdaki kartlarda Birinci Dünya Savaşı'nın genişlemesi sürecindeki bazı gelişmeler karışık olarak verilmiştir.\n\n"
 "<b>Kartlardaki gelişmelerin eskiden yeniye doğru sıralanışı aşağıdakilerden hangisidir?</b>",
 ["I - II - III - IV", "II - I - III - IV", "I - III - II - IV", "I - II - IV - III"],
 ["Kronoloji: Belçika işgali (Ağustos 1914) Osmanlı'nın savaşa girişinden (Kasım 1914) öncedir.",
  "Kronoloji: Osmanlı 1914'te, İtalya 1915'te savaşa girmiştir.", "Kronoloji: ABD 1917'de, İtalya 1915'te savaşa katılmıştır."],
 "Savaş 1914 yazında Avrupa'da başladı, katılımlar 1914, 1915, 1916 ve 1917'de genişledi.",
 "Belçika işgali Ağu 1914 → Osmanlı Kas 1914 → İtalya May 1915 → ABD Nis 1917.",
 g=("gk", "olay_kartlari", ["Almanya, Fransa'ya ulaşmak için Belçika'yı işgal etti.", "Osmanlı Devleti, İttifak devletlerinin yanında savaşa girdi.",
                            "İtalya, İtilaf devletlerinin yanında savaşa katıldı.", "ABD, Almanya'ya savaş ilan etti."]), kok_tipi="sıralama", beceri="kronoloji"))

# 4 K3 olumsuz harita · orta
S.append(q("görselli", "orta", "K3",
 "Haritada Almanya'nın, Osmanlı Devleti'nden aldığı izinle yapımına başlanan demiryolunun güzergâhı gösterilmiştir. 1 numara Berlin'i, 2 numara İstanbul'u, 3 numara Bağdat'ı göstermektedir.\n\n"
 "<b>Bu demiryolu projesiyle ilgili aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
 ["Rusya'nın Boğazlardan sıcak denizlere inmesini kolaylaştırmak amacı taşımaktadır.", "Almanya ile Osmanlı Devleti arasındaki yakınlaşmayı göstermektedir.",
  "Almanya'nın Orta Doğu'nun ham maddelerine ulaşma isteğini yansıtmaktadır.", "Bölgede çıkarları olan İngiltere'yi rahatsız etmiştir."],
 ["Doğru yargı: Proje iki devletin iş birliğidir.", "Doğru yargı: Hat ham madde ve pazar bölgesine uzanır.", "Doğru yargı: İngiltere'nin Hindistan yoluna yaklaşır."],
 "Berlin-Bağdat demiryolu Almanya'nın ekonomik yayılma projesiydi; Rusya ile ilgisi yoktur, Rusya ve İngiltere'yi kaygılandırmıştır.",
 "Hat Almanya'dan Bağdat'a; Rusya'ya fayda sağlamaz.", g=("ust", "V03", [], ["1", "2", "3"]), beceri="harita okuma"))

# 5 K13 görüş · kolay (balonlar)
S.append(q("görselli", "kolay", "K13",
 "Öğretmen, “Bu savaşa neden dünya savaşı denmiştir?” diye sormuş; soldan sağa Ali, Defne ve Emre'nin cevabı yukarıda verilmiştir.\n\n<b>Hangi öğrencinin cevabı hatalıdır?</b>",
 ["Yalnız Defne", "Yalnız Ali", "Ali ve Emre", "Defne ve Emre"],
 ["Kavram yanılgısı: Sömürgeler yoluyla yayılma doğrudur.", "Kavram yanılgısı: İki doğru cevap hatalı sanılmış.", "Eksik adım: Emre'nin cevabı doğrudur."],
 "Savaş, sömürgeler ve bloklar nedeniyle birçok kıtaya yayılmış; Japonya ve ABD gibi Avrupa dışı devletler de katılmıştır.",
 "Defne hatalı: Japonya ve ABD de savaşmıştır.",
 g=("ust", "V11", ["Savaş sömürgeler yoluyla başka kıtalara yayıldı.", "Savaşa yalnız Avrupa devletleri katıldı.", "Bloklar yüzünden çok sayıda devlet savaşa girdi."], [], 54),
 beceri="değerlendirme"))

# 6 K5 çok sütunlu grafik · zor
S.append(q("grafikli + bağlam", "zor", "K5",
 "İngiltere, 1889'dan itibaren büyük savaş gemisi sayısının, kendisinden sonra gelen en güçlü iki devletin toplamından fazla olmasını hedefliyordu. "
 "Grafikte 1914'te bazı devletlerin büyük zırhlı savaş gemisi sayıları temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre İngiltere'nin hedefi için gereken gemi sayısı ve hedefin gerçekleşip gerçekleşmediği aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["21'den fazla · Gerçekleşmiştir", "17'den fazla · Gerçekleşmemiştir", "25'ten fazla · Gerçekleşmemiştir", "21'den fazla · Gerçekleşmemiştir"],
 ["Eksik adım: Yalnız Almanya alınmış ve sonuç yanlış yorumlanmış.", "İşlem hatası: İkinci güç yanlış seçilmiş; 29 > 25 olduğu için hedef yine de gerçekleşir.",
  "Veri okuma: 29 > 21 olduğu için hedef gerçekleşmiştir."],
 "İngiltere, Almanya'nın donanma atılımına karşın deniz üstünlüğünü korumak için yarışa girmiştir.",
 "En güçlü iki: Almanya 17 + Fransa 4 (ya da Rusya 4) = 21 → 29 > 21.", cevap="A", sabit=True,
 g=("bar", "Büyük zırhlı savaş gemisi sayısı, 1914 (temsilî)", ["İngiltere", "Almanya", "Fransa", "Rusya"], [29, 17, 4, 4], "gemi sayısı"),
 beceri="grafik yorumlama"))

# 7 K12 ağaç · orta
S.append(q("görselli", "orta", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "1", "4", "6"],
 ["Kavram yanılgısı: Y3 doğru sanılmış (D-D-D).", "Kavram yanılgısı: Y2 yanlış sanılmış (D-Y-Y).", "Kavram yanılgısı: Y1 yanlış sanılmış (Y-D-Y)."],
 "Alsas-Loren Fransa-Almanya sorunudur (D). Pan-Slavizm Rusya'nın politikasıdır (D). Üçlü İttifak 1882'de kurulmuştur; 1914 suikastından sonra değil (Y).",
 "D → D → Y = 2. çıkış.", cevap="B", sabit=True,
 g=("gk", "agac", ["Alsas-Loren sorunu, Fransa ile Almanya arasında düşmanlığa yol açtı.", "Rusya, Balkanlardaki Slavları Pan-Slavizm politikasıyla destekledi.",
                   "Üçlü İttifak, Saraybosna suikastından sonra kuruldu."]), beceri="değerlendirme"))
S[-1]["_siklar"] = ["1", "2", "4", "6"]
S[-1]["_celd"] = ["Kavram yanılgısı: Y3 doğru sanılmış (D-D-D).", "Kavram yanılgısı: Y2 yanlış sanılmış (D-Y-Y).", "Kavram yanılgısı: Y1 yanlış sanılmış (Y-D-Y)."]

# 8 Tip3c varsayım uzun şıklı · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3c",
 "20. yüzyılın başında Avusturya-Macaristan; Alman, Macar, Çek, Polonyalı, Hırvat, Sırp, Rumen ve daha birçok milletten oluşan bir imparatorluktu. "
 "Bu milletlerin birçoğu kendi bağımsız devletini kurmak istiyordu.\n\n"
 "<b>Avusturya-Macaristan tek bir milletten oluşan bir devlet olsaydı aşağıdakilerden hangisi beklenirdi?</b>",
 ["Milliyetçilik akımı devletin bütünlüğü için daha az tehlike oluşturur, Balkanlardaki Slav hareketleri devleti bu kadar kaygılandırmazdı.",
  "Devlet sanayi üretimini artırmak için hiçbir zaman ham madde ve pazar aramazdı.",
  "Avrupa'daki bloklaşma tamamen ortadan kalkar ve silahlanma yarışı hiç yaşanmazdı.",
  "Devlet, Fransız İhtilali'nin fikirlerinden etkilenerek kısa sürede dağılırdı."],
 ["İlgisiz: Ham madde arayışı nüfus yapısına bağlı değildir.", "Aşırı genelleme: Bloklaşmanın başka sebepleri de vardı.",
  "Ters ilişki: Tek milletli yapı dağılma tehlikesini azaltır."],
 "Milliyetçilik, çok uluslu imparatorlukları parçalayıcı etki yaratmıştır.", "Varsayım çok uluslu yapıyı kaldırır → milliyetçiliğin tehdidi azalır.",
 beceri="varsayım"))

# 9 K10 hata tablo · kolay
S.append(q("görselli", "kolay", "K10",
 "Yukarıdaki tabloda Birinci Dünya Savaşı'na katılan bazı devletlerin yer aldığı bloklar ve savaşa giriş yılları verilmiştir. Tablonun bir satırında hata yapılmıştır.\n\n"
 "<b>Hata hangi devletin satırındadır?</b>",
 ["Bulgaristan", "Almanya", "Japonya", "ABD"],
 ["Kavram yanılgısı: Almanya satırı doğrudur.", "Kavram yanılgısı: Japonya 1914'te İtilaf yanında girmiştir.", "Kavram yanılgısı: ABD 1917'de İtilaf yanında girmiştir."],
 "Bulgaristan 1915'te İttifak devletlerinin yanında savaşa girmiştir.", "Bulgaristan satırında blok yanlış.",
 g=("gk", "tablo_svg", ["Devlet", "Blok", "Savaşa giriş"], [["Almanya", "İttifak", "1914"], ["Japonya", "İtilaf", "1914"], ["Bulgaristan", "İtilaf", "1915"], ["ABD", "İtilaf", "1917"]]),
 beceri="hata bulma"))

# 10 K6 harita eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Haritada 1914'te bazı Avrupa başkentleri numaralarla gösterilmiştir.\n\n"
 "<b>Almanya'nın Fransa'ya ulaşmak için işgal ettiği ülkenin başkenti ile 1915'te taraf değiştirerek İtilaf devletlerinin yanında savaşa giren ülkenin başkenti hangi numaralarla gösterilmiştir?</b>",
 ["7 ve 3", "7 ve 6", "5 ve 3", "8 ve 2"],
 ["Konum: 6 Petersburg'dur; Rusya zaten İtilaf'taydı.", "Konum: 5 Paris'tir; Fransa işgal edilen tarafsız ülke değildir.",
  "Konum: 8 İstanbul, 2 Viyana'dır."],
 "Almanya Belçika'yı (Brüksel) işgal etti; İtalya (Roma) 1915'te İtilaf'a katıldı.", "Brüksel 7, Roma 3.",
 g=("ust", "V21", [], ["1", "2", "3", "4", "5", "6", "7", "8"]), beceri="harita okuma"))

# 11 H1 belge (telgraf) · orta
S.append(q("görselli + bağlam", "orta", "H1",
 "Yukarıda, 31 Temmuz 1914'te gönderilen bir telgraf metni canlandırılmıştır.\n\n<b>Telgrafa göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Almanya, müttefiki Avusturya-Macaristan'ı korumak için Rusya ile savaşı göze almıştır.", "Rusya ile Almanya aynı blokta yer almaktadır.",
  "Almanya, Sırbistan'ı korumak için Avusturya-Macaristan'ı uyarmıştır.", "Rusya, Avusturya-Macaristan'ın yanında savaşa girmeye hazırlanmaktadır."],
 ["Belgeyle çelişir: İki devlet karşı karşıyadır.", "Belgeyle çelişir: Uyarı Rusya'ya yapılmıştır.", "Belgeyle çelişir: Rusya'nın seferberliği Avusturya'ya karşıdır."],
 "Bloklar nedeniyle Avusturya-Sırbistan krizi Almanya-Rusya savaşına dönüşmüştür.", "Almanya, Rusya'dan Avusturya'ya karşı seferberliği durdurmasını istiyor.",
 g=("ust", "V33", ["BERLİN · 31 TEMMUZ 1914", "Rusya Hükûmetine:", "Rusya, Avusturya-Macaristan'a karşı başlattığı", "seferberliği 12 saat içinde durdurmazsa", "Almanya da seferberlik ilan edecektir.", "", "Almanya Dışişleri"], [], 40),
 beceri="kaynak yorumlama"))

# 12 K8 boşluk sahne · kolay
S.append(q("görselli", "kolay", "K8",
 "Görselde 19. yüzyılın sonunda Avrupa'daki bir sanayi limanı canlandırılmıştır. Bir öğrenci görselle ilgili şu cümleyi yazmıştır:\n\n"
 "“Sanayi İnkılabı ile üretimi artan Avrupa devletleri, fabrikalarına ucuz (1) ……… sağlamak ve ürettikleri malları satabilecekleri (2) ……… bulmak için sömürge arayışına girdi.”\n\n"
 "<b>Cümledeki boşluklara sırasıyla aşağıdakilerden hangileri yazılmalıdır?</b>",
 ["ham madde - pazar", "pazar - ham madde", "asker - toprak", "işçi - silah"],
 ["Ters ilişki: Kavramlar yer değiştirmiş.", "İlgisiz: Sanayi ile ilgili ihtiyaç değildir.", "İlgisiz: Cümledeki ihtiyaç ekonomiktir."],
 "Sanayi İnkılabı ham madde ve pazar ihtiyacını, bu da sömürgeciliği doğurmuştur.", "Fabrikaya ham madde; mallar için pazar.",
 g=("ust", "V04", []), beceri="kavram"))

O = [
 oy("Grafikte 1910 yılında Avusturya-Macaristan nüfusunun milletlere göre dağılımı verilmiştir.",
    [("Grafiğe göre imparatorluğun en kalabalık iki topluluğunu yazınız.", 5, "Almanlar ve Macarlar."),
     ("Bu nüfus yapısının milliyetçilik akımı karşısında devleti nasıl etkilediğini açıklayınız.", 15,
      "Çok uluslu yapı nedeniyle milletler bağımsızlık istedi; isyan ve ayrılık hareketleri devletin bütünlüğünü tehdit etti (çok uluslu yapı 5, bağımsızlık isteği 5, dağılma tehlikesi 5).")],
    g=("pasta", "Avusturya-Macaristan nüfusu, 1910 (yaklaşık)", AM)),
 oy("1905 ve 1911'de Almanya, Fransa'nın Fas'ı denetimi altına almasına karşı çıktı. Krizler savaşın eşiğinden dönülerek çözüldü; İngiltere iki krizde de Fransa'nın yanında yer aldı.",
    [("Fas krizlerinin Birinci Dünya Savaşı'nın hangi sebebine örnek olduğunu yazınız.", 5, "Sömürgecilik / sömürge rekabeti."),
     ("İngiltere'nin bu krizlerdeki tutumunun bloklaşmaya etkisini açıklayınız.", 10, "İngiltere ile Fransa yakınlaştı, Almanya'ya karşı dayanışma güçlendi; Üçlü İtilaf pekişti.")]),
 oy("31 Temmuz 1914'te Almanya, Rusya'dan Avusturya-Macaristan'a karşı başlattığı seferberliği durdurmasını istedi; Rusya bunu kabul etmeyince 1 Ağustos'ta Almanya Rusya'ya savaş ilan etti.",
    [("Almanya'nın Avusturya-Macaristan'ı desteklemesinin nedenini yazınız.", 5, "İki devlet aynı blokta (Üçlü İttifak) müttefikti."),
     ("Rusya'nın Sırbistan'ı desteklemesinin nedenini açıklayınız.", 10, "Pan-Slavizm politikası gereği Slav Sırbistan'ı korumak, Balkanlarda Avusturya'nın yayılmasını engellemek istiyordu.")]),
 oy("Birinci Dünya Savaşı'na 1914'te Avrupa devletleri, Osmanlı Devleti ve Japonya; 1915'te İtalya ve Bulgaristan; 1916'da Romanya; 1917'de ABD ve Yunanistan katıldı.",
    [("Bu savaşın neden “dünya savaşı” olarak adlandırıldığını iki gerekçeyle açıklayınız.", 15,
      "Farklı kıtalardan çok sayıda devlet katıldı; sömürgeler yoluyla savaş Asya ve Afrika'ya yayıldı; bloklar savaşı genişletti (her gerekçe 7-8 puan).")]),
]
if __name__ == "__main__": set_kaydet("1", 4, S, O, tohum=0)
