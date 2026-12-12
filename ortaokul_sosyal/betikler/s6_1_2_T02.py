from s6_1_2_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = vv("V02", bant={0: "Öğretmen", 1: "Defne", 2: "Can", 3: "Zeynep"})
S.append(Q("Görselde öğretmenleriyle birlikte şehitler anıtını ziyaret eden öğrenciler gösterilmiştir. Anıtın önüne çiçekler bırakılmıştır.\n\nBu tür ziyaretlerin toplumsal birliğe en önemli katkısı aşağıdakilerden hangisidir?",
           ["Öğrencilerin ders yükünü azaltması", "Ortak tarih bilincini ve vatan sevgisini güçlendirmesi", "Anıtların bakımının yalnızca öğrencilere bırakılması", "Öğrencilerin yalnızca kendi sınıflarını tanıması"], "B", "kolay", "Tip3j", "görselli + sonuç", "resim", f"gorseller/{T}_01.svg", "a",
           "Anıtlar ortak tarihimizi hatırlatır ve millî bilinci güçlendirir.", "Şehitler anıtı, vatan için hayatını kaybedenleri hatırlatır. Ziyaretler ortak tarih bilincini ve vatan sevgisini güçlendirir. Cevap B.",
           {"A": "Ziyaretin amacı ders yükü değildir.", "C": "Anıtların bakımı herkesin sorumluluğundadır; ziyaretin amacı bu değildir.", "D": "Ziyaret ortak tarihle ilgilidir."}, cizim=cz("sahne", "Anıt ziyareti (V02)")))

G[f"{T}_02"] = vv("V04")
S.append(Q("Görselde bir mahallenin sakinleri parkta kurdukları ortak sofrada bir araya gelmiştir. Sofrada yaşlılar, yetişkinler, çocuklar ve mahallenin esnafı birlikte oturmaktadır.\n\nGörselden çıkarılabilecek en doğru yargı aşağıdakilerden hangisidir?",
           ["Ortak gelenekler farklı yaş ve meslekten komşuları bir araya getirir.", "Mahalle sofralarına yalnızca yaşlılar katılabilir.", "Komşular yalnızca bayramlarda görüşmektedir.", "Esnaf mahalle sakinleriyle hiç bir araya gelmez."], "A", "kolay", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_02.svg", "a",
           "Ortak sofralar gibi gelenekler komşuluk bağlarını ve toplumsal birliği güçlendirir.", "Sofrada farklı yaşlardan komşular ve önlüklü esnaf birlikte oturmaktadır. Ortak gelenek, farklı kişileri bir araya getirmiştir. Cevap A.",
           {"B": "Sofrada çocuklar ve yetişkinler de vardır.", "C": "Görselden yalnızca bayramlarda görüştükleri anlaşılmaz.", "D": "Esnaf da sofradadır."}, cizim=cz("sahne", "Mahalle sofrası (V04)")))

G[f"{T}_03"] = vv("V07", bant={6: "Dede"})
S.append(Q("Görselde bir okul şenliğinde halk oyunu gösterisi için sıraya girmiş öğrenciler ve yanlarında davul zurnasıyla bekleyen bir dede gösterilmiştir.\n\nÖğrencilerin birlikte sergileyeceği halk oyunu en çok hangi değeri simgeler?",
           ["Yarışma", "Bireysellik", "Birlik ve beraberlik", "Tasarruf"], "C", "kolay", "Tip4a", "görselli + simge", "resim", f"gorseller/{T}_03.svg", "a",
           "Halk oyunları birlikte hareket etmeyi ve dayanışmayı simgeleyen kültürel ögelerdir.", "Halk oyunlarında oyuncular el ele tutuşup aynı ritimde hareket eder; öğrenciler de gösteri için birlikte sıraya girmiştir. Bu, birlik ve beraberliği simgeler. Cevap C.",
           {"A": "Oyunda kimse yarışmamaktadır.", "B": "Oyun herkesin birlikte hareket etmesini gerektirir.", "D": "Tasarrufla ilgisi yoktur."}, cizim=cz("sahne", "Halk oyunu (V07)")))

G[f"{T}_04"] = vv("V09", bant=N4)
S.append(Q("Görseldeki akışta numaralı dört kutu vardır: bayrak, yardım kolisi, çay takımı ve ortak sofra. Akış, ortak değerlerin toplumsal birliğe nasıl dönüştüğünü anlatmaktadır. Aşağıda kutulara yazılacak ifadeler karışık verilmiştir.\n\nI. Toplumsal birlik güçlenir.\nII. İnsanlar ortak değerlerde buluşur.\nIII. İnsanlar zor günde yardımlaşır.\nIV. İnsanlar bir araya gelip vakit geçirir.\n\nKutulara 1'den 4'e doğru yazılması gereken ifadeler sırasıyla aşağıdakilerden hangisidir?",
           ["I, II, III, IV", "II, IV, III, I", "III, II, IV, I", "II, III, IV, I"], "D", "zor", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_04.svg", "b",
           "Ortak değerler yardımlaşmayı ve bir arada olmayı, bunlar da birliği güçlendirir.", "1 bayrak ortak değerleri (II), 2 yardım kolisi yardımlaşmayı (III), 3 çay bir arada olmayı (IV), 4 ortak sofra güçlenen birliği (I) simgeler. Cevap D.",
           {"A": "Birlik akışın sonucudur, başı değildir.", "B": "Koli yardımlaşmayı, çay bir arada olmayı simgeler.", "C": "Bayrak ortak değerleri simgeler; ilk kutudur."}, cizim=cz("akış", "Bayrak → koli → çay → sofra (V09)")))

G[f"{T}_05"] = vv("V11", bant={0: "Dede", 1: "Zeynep", 2: ["Gençliğimde bayramda", "bütün akraba bizde toplanırdı."], 3: ["Şimdi uzaktaki akrabalarla", "görüntülü konuşarak bayramlaşıyoruz."]})
S.append(Q("Görselde dede ile torunu Zeynep'in bayramlaşma hakkındaki konuşmaları verilmiştir.\n\nBu konuşmalardan nesnel olarak çıkarılabilecek yargı aşağıdakilerden hangisidir?",
           ["Görüntülü konuşmak bayramlaşmanın en güzel yoludur.", "Bayramlaşma geleneği sürmekte, ancak biçimi değişmektedir.", "Eskiden insanlar bayramları hiç kutlamazdı.", "Bugün akrabalar bayramlaşmayı tamamen bırakmıştır."], "B", "orta", "Tip3e", "görselli + nesnel yargı", "resim", f"gorseller/{T}_05.svg", "c",
           "Gelenekler sürerken yaşama biçimleri değişebilir; nesnel yargı kişisel beğeni içermez.", "Dede eskiden akrabaların bir araya geldiğini, Zeynep bugün görüntülü bayramlaşıldığını anlatır. İkisinde de bayramlaşma vardır; değişen biçimidir. Cevap B.",
           {"A": "\"En güzel\" kişisel bir yargıdır.", "C": "Dede bayramların kutlandığını anlatır.", "D": "Zeynep bayramlaştıklarını söyler."}, cizim=cz("görüş balonları", "Dede ve Zeynep (V11)")))

G[f"{T}_06"] = sutun_grafik("Bizi bir arada tutan değer anketi", ["Bayramlar", "Türkçe", "Yardımlaşma"], [50, 30, 40], eksen="Öğrenci sayısı", ymax=60, adim=10, deger_yaz=True)
S.append(Q("Bir okulda yapılan anketin sonucu şöyle yazılmıştır:\n\n\"Ankete katılan 120 öğrenciden 50'si bayramları, 40'ı Türkçeyi, 30'u yardımlaşmayı bizi bir arada tutan en önemli değer olarak seçti.\"\n\nBir öğrenci bu bilgileri görseldeki grafiğe dönüştürmüştür.\n\nGrafikle ilgili aşağıdakilerden hangisi doğrudur?",
           ["Bütün değerler doğru aktarılmıştır.", "Yalnızca bayramlar yanlış aktarılmıştır.", "Türkçe ile yardımlaşmanın değerleri yer değiştirmiştir.", "Grafikte toplam öğrenci sayısı 150 olmuştur."], "C", "zor", "Tip5b", "grafikli + dönüştürme", "grafik", f"gorseller/{T}_06.svg", "b",
           "Metin grafiğe dönüştürülürken sayılar doğru yerlere aktarılmalıdır.", "Metne göre Türkçe 40, yardımlaşma 30 olmalıdır; grafikte Türkçe 30, yardımlaşma 40 çizilmiştir. Bayramlar doğrudur. Toplam yine 120'dir. Cevap C.",
           {"A": "İki değer yanlış aktarılmıştır.", "B": "Bayramlar doğru (50) aktarılmıştır.", "D": "50 + 30 + 40 = 120'dir."}, cizim=cz("sütun grafiği", "Hatalı aktarım 50-30-40", "kod (svg)")))

S.append(Q("Toplumu bir arada tutan bazı kültürel bağlar şunlardır:\n\nI. Ortak dil\nII. Ortak gelenek ve görenekler\nIII. Herkesin aynı mesleği seçmesi\n\nBunlardan hangileri toplumu bir arada tutan kültürel bağlardandır?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + kavram", "metin", None, "a",
           "Dil ve gelenekler toplumu bir arada tutan kültürel bağlardır; meslek seçimi kişiseldir.", "Ortak dil anlaşmayı, ortak gelenekler birlikte yaşamayı sağlar. Herkesin aynı mesleği seçmesi kültürel bir bağ değildir; meslek kişisel bir tercihtir. Cevap B.",
           {"A": "Ortak gelenekler de kültürel bağdır.", "C": "Meslek seçimi kültürel bağ değildir.", "D": "Meslek seçimi kültürel bağ değildir."}))

S.append(Q("Millî bayramlarımız ülkemizin tamamında coşkuyla kutlanır.\n\nAşağıdakilerden hangisi millî bayramlarımızdan biri DEĞİLDİR?",
           ["1 Ocak Yılbaşı", "23 Nisan Ulusal Egemenlik ve Çocuk Bayramı", "30 Ağustos Zafer Bayramı", "29 Ekim Cumhuriyet Bayramı"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Millî bayramlar millî tarihimizin önemli olaylarıyla ilgilidir.", "23 Nisan, 30 Ağustos ve 29 Ekim millî bayramlarımızdır. 1 Ocak yılbaşıdır; millî bayram değildir. Cevap A.",
           {"B": "23 Nisan millî bayramdır.", "C": "30 Ağustos millî bayramdır.", "D": "29 Ekim millî bayramdır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = kartlar([("1", "Öğrenciler köy okullarına 2 bin kitap gönderdi.", {}), ("2", "Şehrin girişine yeni bir alışveriş merkezi açıldı.", {}), ("3", "Yarın hava sıcaklıkları 5 derece artacak.", {}), ("4", "Akşam saatlerinde trafik yoğunluğu yaşandı.", {})], sutun=2, numara=False, baslik="Yerel gazete başlıkları")
S.append(Q("Görselde yerel bir gazetenin dört haber başlığı verilmiştir.\n\nBu başlıklardan hangisi toplumsal dayanışmaya örnektir?",
           ["2", "3", "1", "4"], "C", "kolay", "Tip4b", "görselli + örnek seçme", "kart", f"gorseller/{T}_09.svg", "a",
           "Dayanışma, insanların karşılık beklemeden birbirine destek olmasıdır.", "Öğrencilerin köy okullarına kitap göndermesi, karşılık beklemeden yapılan bir yardımdır. Diğer başlıklar günlük olaylarla ilgilidir. Cevap C.",
           {"A": "Alışveriş merkezi açılması dayanışma değildir.", "B": "Hava durumu haberidir.", "D": "Trafik haberidir."}, cizim=cz("kartlar", "Dört başlık", "kod (svg)")))

S.append(Q("Türk bayrağı ve İstiklal Marşı, milletimizin bağımsızlığını ve birliğini simgeleyen ortak değerlerimizdir.\n\nBöyle ortak semboller olmasaydı aşağıdakilerden hangisinin yaşanması beklenirdi?",
           ["Millî bayram törenlerinin daha coşkulu geçmesi", "Milletin ortak duygularını birlikte ifade etmesinin zorlaşması", "Milletin ortak duygularının daha kolay paylaşılması", "Geleneklerin hiç değişmeden sürmesi"], "B", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Millî semboller milletin ortak duygu ve düşüncelerini temsil eder.", "Bayrak ve İstiklal Marşı, törenlerde ve önemli günlerde milletin ortak duygularını birlikte ifade etmesini sağlar. Bunlar olmasaydı bu ortak ifade zorlaşırdı. Cevap B.",
           {"A": "Bayrak ve marş olmadan törenlerin coşkusu artmaz.", "C": "Ortak semboller olmasaydı paylaşmak kolaylaşmaz, zorlaşırdı.", "D": "Gelenekler sembollerden bağımsız olarak değişebilir."}))

S.append(Q("Ahilik, Anadolu'da esnaf ve zanaatkârların oluşturduğu bir teşkilattır. Ahiler dürüst ticaret yapmayı, çırakları usta yanında yetiştirmeyi, işsiz kalan ya da hastalanan esnafa yardım etmeyi kural olarak benimsemiştir.\n\nMetne göre Ahiliğin toplumsal birliğe katkısı aşağıdakilerden hangisidir?",
           ["Esnaf arasında güveni ve dayanışmayı güçlendirmesi", "Ticareti yalnızca büyük şehirlerdeki pazarlarla sınırlaması", "Çırakların hiçbir eğitim almadan hemen çalışması", "Esnafın birbirine yardım etmesini yasaklaması"], "A", "orta", "Tip3f", "uzun şıklı + bağlam", "metin", None, "a",
           "Ahilik, ahlaklı ticaret ve yardımlaşma ilkeleriyle toplumda güveni artırmıştır.", "Dürüst ticaret güveni; zor durumdaki esnafa yardım ise dayanışmayı güçlendirmiştir. Cevap A.",
           {"B": "Metinde böyle bir sınırlamadan söz edilmez.", "C": "Çıraklar usta yanında yetiştirilir.", "D": "Yardımlaşma kural olarak benimsenmiştir."}))

G[f"{T}_12"] = kartlar([("1", "Türkçe", {}), ("2", "Kına gecesi", {}), ("3", "Malazgirt Meydan Muharebesi", {}), ("4", "Türk bayrağı", {})], sutun=4, numara=False, baslik="Ögeler")
S.append(Q("Görseldeki kartlarda dört öge numaralandırılmıştır. Aşağıda ise kültürel bağ ve millî değer türleri harflerle verilmiştir.\n\na) Ortak tarih\nb) Ortak dil\nc) Millî sembol\nç) Gelenek\n\nKartlar ile türler aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-b, 2-a, 3-ç, 4-c", "1-c, 2-ç, 3-a, 4-b", "1-b, 2-c, 3-a, 4-ç", "1-b, 2-ç, 3-a, 4-c"], "D", "kolay", "Tip2c", "görselli + eşleştirme", "kart", f"gorseller/{T}_12.svg", "a",
           "Kültürel bağlar dil, gelenek, tarih gibi farklı türlerde olabilir.", "Türkçe ortak dildir (b), kına gecesi gelenektir (ç), Malazgirt ortak tarihtir (a), Türk bayrağı millî semboldür (c). Cevap D.",
           {"A": "Kına gecesi ile Malazgirt yer değiştirmiştir.", "B": "Türkçe ile bayrak yer değiştirmiştir.", "C": "Kına gecesi ile bayrak yer değiştirmiştir."}, cizim=cz("kartlar", "Dört öge", "kod (svg)")))

S.append(Q("\"Deprem bölgesine ülkenin dört bir yanından gönüllüler geldi. Kimi sıcak yemek pişirdi, kimi çadır kurdu, kimi de çocuklarla oyunlar oynadı.\"\n\nBu metni anlamını değiştirmeden en iyi özetleyen cümle aşağıdakilerden hangisidir?",
           ["Deprem bölgesine yalnızca aşçılar yardıma gitti.", "Gönüllüler deprem bölgesinde yalnızca çadır kurdu.", "Farklı yerlerden gelen gönüllüler farklı işlerle yardımlaştı.", "Deprem bölgesindeki çocuklar oyun oynamak istemedi."], "C", "orta", "Tip3l", "bağlam + özetleme", "metin", None, "c",
           "Özet, metindeki bilgileri anlamı değiştirmeden ve kısaltarak verir.", "Metinde gönüllülerin ülkenin her yerinden geldiği ve yemek, çadır, oyun gibi farklı işlerle yardım ettiği anlatılır. C bunu anlamı değiştirmeden özetler. Cevap C.",
           {"A": "Yalnızca aşçılardan söz edilmez.", "B": "Yemek ve oyun da vardır.", "D": "Metinde böyle bir bilgi yoktur."}))

G[f"{T}_14"] = sutun_grafik("Afet yardım kampanyasına katılanlar", ["Öğrenciler", "Esnaf", "Dernekler", "Sporcular"], [300, 150, 200, 100], eksen="Kişi sayısı", ymax=350, adim=50, deger_yaz=True)
S.append(Q("Grafikte bir ilçede düzenlenen afet yardım kampanyasına katılan kişilerin gruplara göre sayısı verilmiştir.\n\nGrafiğe göre aşağıdakilerden hangisi söylenebilir?",
           ["Toplumun farklı kesimleri ortak bir amaç için kampanyaya katılmıştır.", "Kampanyaya yalnızca öğrenciler katılmıştır.", "Sporcular kampanyaya en çok katılan gruptur.", "Esnaf ile dernekler eşit sayıda katılmıştır."], "A", "orta", "Tip5d", "grafikli + yorum", "grafik", f"gorseller/{T}_14.svg", "a",
           "Zor günlerde farklı kesimlerin dayanışması toplumsal birliği güçlendirir.", "Öğrenciler, esnaf, dernekler ve sporcular aynı kampanyada yer almıştır. Bu, farklı kesimlerin ortak amaçta birleştiğini gösterir. Cevap A.",
           {"B": "Dört grup da katılmıştır.", "C": "Sporcular en az katılan gruptur.", "D": "Esnaf 150, dernekler 200'dür."}, cizim=cz("sütun grafiği", "300-150-200-100", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
