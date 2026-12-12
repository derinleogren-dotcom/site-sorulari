from s6_1_2_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = vv("V01")
S.append(Q("Görselde bir okulda 29 Ekim Cumhuriyet Bayramı için yapılan tören gösterilmiştir. Öğrenciler, öğretmenler ve okul müdürü bayrağın önünde sıraya girmiştir.\n\nBu tür törenlerin toplumsal birliğe en önemli katkısı aşağıdakilerden hangisidir?",
           ["Öğrencilerin ders sürelerini kısaltması", "Yalnızca öğretmenleri bir araya getirmesi", "İnsanları ortak değerler etrafında buluşturması", "Okulların bina düzenini değiştirmesi"], "C", "kolay", "Tip3l", "görselli + genelleme", "resim", f"gorseller/{T}_01.svg", "a",
           "Millî bayramlar ve törenler insanları ortak değerler etrafında birleştirir.", "Törende farklı yaş ve görevlerden insanlar bayrağın önünde aynı duyguyu paylaşmaktadır. Bu, ortak değerler etrafında birliği güçlendirir. Cevap C.",
           {"A": "Törenin amacı ders süresiyle ilgili değildir.", "B": "Törene öğrenciler ve müdür de katılmıştır.", "D": "Tören bina düzenini değiştirmez."}, cizim=cz("sahne", "Cumhuriyet Bayramı töreni (V01)")))

G[f"{T}_02"] = vv("V03", bant={0: "Dil", 1: "Bayramlar", 2: "Gelenekler", 3: "Ortak tarih"})
S.append(Q("Şemanın merkezinde Türk bayrağı, dallarda ise toplumu bir arada tutan bazı kültürel bağlar verilmiştir.\n\n\"Kurtuluş Savaşı'nda Anadolu'nun her yöresinden insanların birlikte mücadele etmesi\" şemadaki hangi dala örnek olarak yazılmalıdır?",
           ["Dil", "Bayramlar", "Gelenekler", "Ortak tarih"], "D", "kolay", "Tip4c", "görselli + sınıflama", "şema", f"gorseller/{T}_02.svg", "a",
           "Ortak tarih, bir milletin birlikte yaşadığı olayların oluşturduğu kültürel bağdır.", "Kurtuluş Savaşı milletin birlikte yaşadığı tarihî bir olaydır; ortak tarih dalına yazılır. Cevap D.",
           {"A": "Dil dalına Türkçe gibi örnekler yazılır.", "B": "Bayramlar dalına millî ve dinî bayramlar yazılır.", "C": "Gelenekler dalına düğün, kına gecesi gibi örnekler yazılır."}, cizim=cz("şema", "Kültürel bağlar (V03)")))

G[f"{T}_03"] = vv("V06", bant={0: "Depremden sonra Malatya'ya yardım gönderen iller"})
S.append(Q("Haritada bir depremden sonra Türkiye'nin farklı illerinden Malatya'ya gönderilen yardımlar oklarla gösterilmiştir.\n\nHaritadan çıkarılabilecek en doğru yargı aşağıdakilerden hangisidir?",
           ["Farklı illerde yaşayan insanlar zor günde dayanışma göstermiştir.", "Yardımlar yalnızca komşu illerden gönderilmiştir.", "Malatya diğer illere yardım göndermiştir.", "Yardım gönderen iller yalnızca kıyı bölgelerindedir."], "A", "kolay", "Tip3b", "görselli + harita", "harita", f"gorseller/{T}_03.svg", "a",
           "Zor günlerde yardımlaşma, millî birlik ve beraberliğin göstergesidir.", "Oklar ülkenin batısından, kuzeyinden, doğusundan ve güneyinden Malatya'ya yönelmiştir. Farklı illerde yaşayanlar dayanışma göstermiştir. Cevap A.",
           {"B": "Oklar uzak illerden de gelmektedir.", "C": "Okların yönü Malatya'ya doğrudur.", "D": "İç bölgelerden de yardım gelmiştir."}, cizim=cz("harita", "Yardım okları (V06)")))

G[f"{T}_04"] = vv("V08", bant={0: ["= 10 öğrenci", "yarım simge = 5"]})
S.append(Q("Resimli grafikte bir ortaokulda \"Bizi bir arada tutan en önemli değer\" sorusuna verilen cevaplar gösterilmiştir. Satırlar yukarıdan aşağıya bayramlar, Türkçe, gelenekler ve yardımlaşmayı göstermektedir. Yarım simge 5 öğrenciyi gösterir.\n\nGrafikteki bilgiyi doğru biçimde ifade eden cümle aşağıdakilerden hangisidir?",
           ["En çok seçilen değer bayramlardır ve 50 öğrenci seçmiştir.", "Türkçeyi seçen 60 öğrenci ile en çok seçilen değer olmuştur.", "Gelenekleri seçen öğrenci sayısı yardımlaşmayı seçenlerden fazladır.", "Yardımlaşmayı seçen öğrenci sayısı 40'tır."], "B", "zor", "Tip5a", "grafikli + yeniden ifade", "grafik", f"gorseller/{T}_04.svg", "b",
           "Grafikteki bilgi, anlamı değiştirilmeden cümleye dönüştürülebilir.", "Türkçe satırında 6 simge vardır: 6 × 10 = 60 öğrenci; en uzun satırdır. Bayramlar 50, gelenekler 30, yardımlaşma 45 öğrencidir. Cevap B.",
           {"A": "Bayramlar 50 öğrenciyle ikinci sıradadır.", "C": "Gelenekler 30, yardımlaşma 45'tir.", "D": "Yarım simge de sayılmalıdır: 45."}, cizim=cz("resimli grafik", "Ortak değer anketi (V08)")))

G[f"{T}_05"] = vv("V12", isaret=N4)
S.append(Q("Görselde dört gelenek numaralandırılmıştır. Aşağıda ise bu geleneklerin adları harflerle verilmiştir.\n\na) Askere giden gencin otobüs başında bayraklarla uğurlanması\nb) Bayramda büyüklerin elinin öpülmesi\nc) Köy düğününde davul zurna çalınması\nç) Bayram sabahı komşularla bayramlaşma\n\nNumaralı görseller ile gelenekler aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-c, 3-b, 4-ç", "1-b, 2-ç, 3-a, 4-c", "1-b, 2-c, 3-a, 4-ç", "1-ç, 2-c, 3-a, 4-b"], "C", "kolay", "Tip2c", "görselli + eşleştirme", "resim", f"gorseller/{T}_05.svg", "a",
           "Gelenekler kuşaktan kuşağa aktarılan kültürel bağlardır.", "1'de çocuk ninesinin elini öper (b), 2'de köyde davul zurna vardır (c), 3'te otobüs başında bayraklarla asker uğurlanır (a), 4'te cami önünde bayramlaşılır (ç). Cevap C.",
           {"A": "1 ile 3 yer değiştirmiştir.", "B": "2 ile 4 yer değiştirmiştir.", "D": "1 ile 4 yer değiştirmiştir."}, cizim=cz("2×2", "Dört gelenek (V12)")))

G[f"{T}_06"] = tablo_svg(["Başlık", "Bilgi"], [["Yer", "Rize"], ["Etkinlik", "Çay hasadında yardımlaşma"], ["Katılan", "40 aile"], ["Süre", "15 gün"]], genis=[350, 650], ust="Haberden hazırlanan tablo")
S.append(Q("Bir gazetede şu haber yer almıştır:\n\n\"Rize'de çay hasadı döneminde komşular sırayla birbirlerinin bahçelerinde çalıştı. Etkinliğe 40 aile katıldı ve hasat 5 günde tamamlandı.\"\n\nBir öğrenci bu haberi görseldeki tabloya dönüştürmüştür.\n\nHaberdeki bilgilerden hangisi tabloya yanlış aktarılmıştır?",
           ["Yer", "Etkinlik", "Katılan", "Süre"], "D", "orta", "Tip3d", "görselli + dönüştürme", "tablo", f"gorseller/{T}_06.svg", "b",
           "Bilgi başka bir biçime dönüştürülürken anlamı ve ayrıntıları korunmalıdır.", "Haberde hasadın 5 günde tamamlandığı yazmaktadır; tabloda 15 gün yazılmıştır. Cevap D.",
           {"A": "Yer doğru aktarılmıştır.", "B": "Etkinlik doğru aktarılmıştır.", "C": "Katılan aile sayısı doğrudur."}, cizim=cz("tablo", "Haberden tablo", "kod (svg)")))

S.append(Q("Aşağıda bazı ögeler verilmiştir:\n\nI. Türk bayrağı\nII. İstiklal Marşı\nIII. Bir futbol kulübünün renkleri\n\nBu ögelerden hangileri bütün milletin ortak millî değerlerindendir?",
           ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "kolay", "Tip1", "öncüllü + kavram", "metin", None, "a",
           "Bayrak ve İstiklal Marşı millî birliğimizin sembolleridir.", "Türk bayrağı ve İstiklal Marşı bütün milletin ortak millî değerleridir. Bir kulübün renkleri yalnızca o kulübü tutanlar için anlam taşır. Cevap A.",
           {"B": "İstiklal Marşı da millî değerdir.", "C": "Kulüp renkleri millî değer değildir.", "D": "Kulüp renkleri millî değer değildir."}))

S.append(Q("Toplumsal birlik, insanların birbirine saygı göstermesi ve ortak değerlere sahip çıkmasıyla güçlenir.\n\nAşağıdakilerden hangisi toplumsal birliği güçlendiren bir davranış DEĞİLDİR?",
           ["Bayramlarda yaşlı komşuları ziyaret etmek", "Farklı yöreden gelen bir arkadaşın konuşmasıyla alay etmek", "Afet bölgesi için yardım kampanyasına katılmak", "Millî bayram törenlerine katılmak"], "B", "kolay", "Tip3a", "olumsuz + davranış", "metin", None, "a",
           "Farklılıklara saygı, birliğin temelidir.", "Bir arkadaşın yöresel konuşmasıyla alay etmek kırıcıdır ve insanları birbirinden uzaklaştırır. Diğer davranışlar birliği güçlendirir. Cevap B.",
           {"A": "Ziyaretler bağları güçlendirir.", "C": "Yardımlaşma dayanışmadır.", "D": "Törenler ortak duyguları paylaşmayı sağlar."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = kartlar([("1", "Yeni taşınan komşuya hoş geldin çorbası götürmek", {}), ("2", "Bayramda büyükleri ziyaret etmek", {}), ("3", "Hasta komşunun alışverişini yapmak", {})], sutun=3, numara=False, baslik="Mahallemizden davranışlar")
S.append(Q("Görseldeki kartlarda bir mahallede sık görülen üç davranış verilmiştir.\n\nBu davranışların ortak özelliği aşağıdakilerden hangisidir?",
           ["Yalnızca bayramlarda yapılmaları", "Komşuluk ve dayanışma bağlarını güçlendirmeleri", "Para kazanmak amacıyla yapılmaları", "Yalnızca okullarda öğretilmeleri"], "B", "orta", "Tip3h", "görselli + ortak nokta", "kart", f"gorseller/{T}_09.svg", "a",
           "Komşuluk ve yardımlaşma gelenekleri toplumsal birliği güçlendirir.", "Üç davranışta da insanlar karşılık beklemeden birbirine ilgi gösterir ve yardım eder. Bu, komşuluk ve dayanışma bağlarını güçlendirir. Cevap B.",
           {"A": "Yalnızca 2. kart bayramla ilgilidir.", "C": "Karşılık beklenmeden yapılır.", "D": "Bu davranışlar ailede ve mahallede öğrenilir."}, cizim=cz("kartlar", "Üç davranış", "kod (svg)")))

S.append(Q("Bir ülkede yaşayan insanlar ortak bir dili konuşur.\n\nBu insanların ortak bir dili olmasaydı aşağıdakilerden hangisinin yaşanması beklenirdi?",
           ["Bayramların daha kalabalık kutlanması", "Farklı yörelerden insanların daha kolay anlaşması", "Birbirini anlamanın ve birlikte iş yapmanın zorlaşması", "Bütün geleneklerin aynı kalması"], "C", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Ortak dil, toplumu bir arada tutan en güçlü kültürel bağlardandır.", "Dil, insanların anlaşmasını, duygu ve düşüncelerini paylaşmasını sağlar. Ortak dil olmasaydı anlaşmak ve birlikte iş yapmak zorlaşırdı. Cevap C.",
           {"A": "Ortak dil olmaması kalabalığı artırmaz.", "B": "Ortak dil olmasaydı anlaşmak kolaylaşmaz, zorlaşırdı.", "D": "Gelenekler de dil yoluyla aktarılır; aktarım zorlaşırdı."}))

S.append(Q("Çanakkale Şehitler Abidesi'nin yakınındaki şehitliklerde, Çanakkale Savaşı'nda hayatını kaybeden askerlerin memleketleri de yazılıdır. Bu listelerde Anadolu'nun dört bir yanından, Rumeli'den ve başka bölgelerden gelen askerlerin adları yan yana yer almaktadır.\n\nBu bilgiden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Çanakkale Savaşı'na yalnızca Çanakkale'de yaşayanlar katılmıştır.", "Askerler yalnızca kendi doğdukları bölgeyi savunmak için savaşa katılmıştır.", "Şehitliklerde yalnızca komutanların adları bulunmaktadır.", "Ortak vatan sevgisi, farklı yörelerden insanları aynı amaçta birleştirmiştir."], "D", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "a",
           "Ortak tarih ve vatan sevgisi toplumsal birliğin temelidir.", "Farklı yörelerden gelen askerler aynı cephede vatanı savunmuştur. Bu, ortak vatan sevgisinin insanları birleştirdiğini gösterir. Cevap D.",
           {"A": "Listelerde farklı yörelerden askerler vardır.", "B": "Kendi bölgelerinden uzakta savaşmışlardır.", "C": "Bütün askerlerin adları yer almaktadır."}))

S.append(Q("Köylerde bir ailenin tarlasını ekmek, evini yapmak gibi işler, köylülerin hep birlikte ve karşılık beklemeden çalışmasıyla yapılır. Bu gelenek, köyde dayanışmayı ve birlik duygusunu güçlendirir.\n\nMetinde anlatılan gelenek aşağıdakilerden hangisidir?",
           ["İmece", "Kermes", "Ahilik", "Vakıf"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "İmece, bir işin herkesin katılımıyla karşılık beklenmeden yapılmasıdır.", "Köylülerin bir ailenin işini hep birlikte, karşılıksız yapmasına imece denir. Cevap A.",
           {"B": "Kermes, bir amaç için yiyecek ve eşya satışıdır.", "C": "Ahilik, esnaf ve zanaatkârların teşkilatıdır.", "D": "Vakıf, bir hizmet için mal ya da para ayırarak kurulan kuruluştur."}))

G[f"{T}_13"] = kartlar([("Gazetedeki cümle", "Millî bayramlarımız, farklı yaş ve meslekten insanları aynı coşkuda buluşturur.", {})], sutun=1, numara=False)
S.append(Q("Görselde bir gazetede yer alan cümle verilmiştir.\n\nBu cümleyi anlamını değiştirmeden ve kişisel yorum eklemeden yeniden ifade eden cümle aşağıdakilerden hangisidir?",
           ["Millî bayramlara yalnızca öğrenciler katılır.", "Millî bayramlarda farklı yaş ve meslekten insanlar aynı coşkuyu paylaşır.", "Millî bayramlar insanları yaşlarına göre birbirinden ayırır.", "Millî bayramları en güzel yalnızca yaşlılar kutlar."], "B", "orta", "Tip3e", "görselli + yeniden ifade", "kart", f"gorseller/{T}_13.svg", "c",
           "Bir bilgi yeniden ifade edilirken anlamı korunmalı, kişisel yorum eklenmemelidir.", "Doğru seçenek cümledeki bilgileri (farklı yaş ve meslek, aynı coşku) koruyarak başka sözcüklerle anlatır. Diğerleri anlamı değiştirir ya da kişisel yargı ekler. Cevap B.",
           {"A": "Cümlede farklı yaşlardan söz edilir.", "C": "Cümle birleştirmeden söz eder.", "D": "\"En güzel\" kişisel bir yargıdır; anlam değişmiştir."}, cizim=cz("alıntı kartı", "Gazete cümlesi", "kod (svg)")))

G[f"{T}_14"] = sutun_grafik("Okul kermesine katkı veren kişi sayısı", ["Öğrenciler", "Veliler", "Öğretmenler", "Mahalle esnafı"], [180, 90, 30, 20], eksen="Kişi sayısı", ymax=200, adim=40, deger_yaz=True)
S.append(Q("Bir okulda, köy okullarına kitap göndermek için kermes düzenlenmiştir. Grafikte kermese katkı veren kişi sayıları gösterilmiştir.\n\nGrafiğe dayanarak aşağıdakilerden hangisi söylenebilir?",
           ["Kermese yalnızca öğrenciler katkı vermiştir.", "Mahalle esnafı kermese hiç katılmamıştır.", "Toplumun farklı kesimleri ortak bir amaç için bir araya gelmiştir.", "Veliler öğrencilerden daha fazla katkı vermiştir."], "C", "orta", "Tip5d", "grafikli + yorum", "grafik", f"gorseller/{T}_14.svg", "b",
           "Ortak bir amaç için yapılan yardımlaşma, toplumun farklı kesimlerini birleştirir.", "Kermese öğrenciler, veliler, öğretmenler ve esnaf katılmıştır. Farklı kesimler köy okullarına yardım amacıyla bir araya gelmiştir. Cevap C.",
           {"A": "Dört grup da katkı vermiştir.", "B": "Esnaftan 20 kişi katılmıştır.", "D": "Öğrenciler 180, veliler 90 kişidir."}, cizim=cz("sütun grafiği", "180-90-30-20", "kod (svg)")))

anahtar(S, "CADBDACBDBCADB")
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
