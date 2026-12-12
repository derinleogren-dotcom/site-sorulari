import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.1.2"; OC = "SB.5.1.2 Kültürel özelliklere saygı duymanın birlikte yaşamaya etkisini yorumlayabilme"
G = {}; S = []; T = "T02"

# 1 · K · A · Tip3j (görselli neden)
G[f"{T}_01"] = vg("SB.5.1.2_V02", bant={0: "Annesi", 1: "Elif", 2: "Nazmiye Nine"})
S.append(Q("Görselde Elif ile annesi, Erzurum'dan mahallelerine yeni taşınan Nazmiye Nine'ye hoş geldin ikramı götürmektedir.\n\nElif ile annesinin bu davranışının birlikte yaşamaya en önemli katkısı aşağıdakilerden hangisidir?",
           ["Yeni gelen komşunun mahalleye uyum sağlamasını kolaylaştırması", "Nazmiye Nine'nin kendi yöresinin geleneklerini bırakmasını sağlaması",
            "Mahalledeki evlerin sayısını artırması", "Mahallede yalnızca tek bir yörenin geleneklerinin yaşamasını sağlaması"], "A", "kolay", "Tip3j", "görselli", "resim", f"gorseller/{T}_01.svg", "a",
           "Komşuluk ilişkileri ve ikram gelenekleri, farklı yörelerden insanların kaynaşmasını kolaylaştırır.", "İkram, yeni komşuyu kabul edildiğini hissettirir ve uyumu kolaylaştırır. Cevap A.",
           {"B": "Saygı, kişinin kendi geleneklerini bırakmasını istemez.", "C": "İkram ev sayısını etkilemez.", "D": "Birlikte yaşamak farklı geleneklerin bir arada yaşamasıdır."}, cizim=cz("resim", "Komşuya ikram (V02)")))

# 2 · K · B · Tip3g (bilgi öncüllü)
S.append(Q("Kültürel özelliklerle ilgili,\nI. Dil, gelenekler, el sanatları ve yemekler kültürel özelliklerdendir.\nII. Kültürel özellikler yöreden yöreye farklılık gösterebilir.\nIII. Kültürel özellikler hiçbir zaman değişmez ve başka kültürlerden etkilenmez.\n\nifadelerinden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "kolay", "Tip3g", "öncüllü", "yok", None, "a",
           "Kültür; dil, gelenek, sanat ve yemekleri kapsar, yöreye göre farklılaşır ve etkileşimle değişebilir.", "I ve II doğrudur. Kültürler birbirini etkiler ve zamanla değişebilir (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}, baglam=False, kok_tipi="öncüllü"))

# 3 · O · C · Tip4a (görselli öncüllü)
G[f"{T}_03"] = vg("SB.5.1.2_V03", bant={0: "Dedesi", 1: "Ninesi", 2: "Ali", 3: "Ayşe", 4: "Babası"})
S.append(Q("Görselde Ali'nin ailesinin bayram sabahı dedesiyle ninesini ziyareti verilmiştir.\n\nGörsele göre,\nI. Ali, büyüklerine saygı göstermektedir.\nII. Bayramlarda ikramda bulunma geleneği sürdürülmektedir.\nIII. Ailede bayramlarda büyükler ziyaret edilmemektedir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "Yalnız III", "I ve II", "II ve III"], "C", "orta", "Tip4a", "görselli öncüllü", "resim", f"gorseller/{T}_03.svg", "a",
           "Bayram ziyareti, el öpme ve ikram, kuşaklar arası bağı güçlendiren kültürel özelliklerdir.", "Ali büyüklerine doğru eğilmiştir (I), sehpada şeker kâsesi vardır (II). Görsel bir ziyareti gösterir (III yanlış). Cevap C.",
           {"A": "Şeker kâsesi ikramı gösterir (II).", "B": "III görselle çelişir.", "D": "III görselle çelişir."}, kok_tipi="öncüllü", cizim=cz("resim", "Bayram ziyareti (V03)")))

# 4 · Z · B · Tip5c (daire grafiği yargı)
G[f"{T}_04"] = daire_grafik("5/C sınıfındaki öğrencilerin ailelerinin geldiği bölgeler", ["Karadeniz: 8 öğrenci", "İç Anadolu: 6 öğrenci", "Doğu Anadolu: 4 öğrenci", "Ege: 6 öğrenci"], [8, 6, 4, 6])
S.append(Q("Öğretmen, sınıfta farklı kültürel özelliklerin bir arada bulunduğunu göstermek için öğrencilerin ailelerinin geldiği bölgeleri grafiğe dönüştürmüştür.\n\nGrafiğe göre aşağıdakilerden hangisi doğrudur?",
           ["Sınıftaki öğrencilerin yarısından fazlasının ailesi Karadeniz Bölgesi'nden gelmiştir.", "Ailesi Ege'den ve İç Anadolu'dan gelen öğrenci sayıları eşittir.",
            "Ailesi Doğu Anadolu'dan gelen öğrenciler sınıfta en kalabalık gruptur.", "Sınıftaki öğrencilerin hepsinin ailesi aynı bölgeden gelmiştir."], "B", "zor", "Tip5c", "grafikli", "grafik", f"gorseller/{T}_04.svg", "a",
           "Bir sınıfta farklı yörelerden gelen öğrenciler, farklı kültürel özellikleri bir araya getirir.", "Toplam 24; Karadeniz 8 (yarısı 12'den az). Ege 6 = İç Anadolu 6. Doğu Anadolu 4 ile en az. Dört bölge vardır. Cevap B.",
           {"A": "8, 24'ün yarısı olan 12'den azdır.", "C": "Doğu Anadolu en az öğrencili bölgedir.", "D": "Dört farklı bölge vardır."}, cizim=cz("daire grafiği", "8, 6, 4, 6", "kod (svg)")))

# 5 · O · D · Tip3l (sözel sütunlu)
S.append(Q("1. Komşusunun yöresel yemeğini tadıp tarifini sormak\n2. Farklı yöreden gelen arkadaşının kıyafetiyle dalga geçmek\n3. Başka bir yöreden olan arkadaşının düğün geleneğine katılmak\n4. Bir arkadaşının yöresel söyleyişlerini taklit edip gülmek\n5. Yöresel bir türküyü öğrenip sınıfta arkadaşlarıyla söylemek\n\nYukarıdaki davranışlar, kültürel özelliklere saygı içerip içermemesine göre aşağıdakilerin hangisinde doğru sınıflandırılmıştır?",
           [["1, 3", "2, 4, 5"], ["1, 5", "2, 3, 4"], ["3, 5", "1, 2, 4"], ["1, 3, 5", "2, 4"]], "D", "orta", "Tip3l", "sütunlu", "yok", None, "a",
           "Merak etmek, katılmak ve paylaşmak saygıdır; alay etmek ve küçümsemek saygısızlıktır.", "1, 3, 5 saygı; 2 ve 4 alaydır. Cevap D.",
           {"A": "5 saygılı bir davranıştır.", "B": "3 saygılı bir davranıştır.", "C": "1 saygılı bir davranıştır."}, sutun=["Saygı içeren", "Saygı içermeyen"], baglam=False))

# 6 · K · A · Tip4c (görsel yargı)
G[f"{T}_06"] = vg("SB.5.1.2_V09", bant={0: "Öğretmen", 1: "Zeynep", 2: "Kerem", 3: "Elif"})
S.append(Q("Görselde, tarihî bir camiyi gezmeye giden öğrenciler görülmektedir. Öğretmen gezi öncesinde öğrencilerden ibadet edenleri rahatsız etmemelerini istemiştir.\n\nGörsele göre öğrencilerle ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Sıra hâlinde ve sessizce bekleyerek ziyaret ettikleri yerin kurallarına uymaktadırlar.", "Camiye öğretmenleri olmadan girmişlerdir.",
            "Caminin önünde koşarak oyun oynamaktadırlar.", "Her biri farklı yöne dağılarak gezmektedir."], "A", "kolay", "Tip4c", "görselli", "resim", f"gorseller/{T}_06.svg", "a",
           "İnançlara ve kutsal mekânlara saygı, kültürel özelliklere saygının bir parçasıdır.", "Öğrenciler öğretmenin yanında, sıra hâlinde ve sakin durmaktadır. Cevap A.",
           {"B": "Öğretmen yanlarındadır.", "C": "Koşan öğrenci yoktur.", "D": "Öğrenciler sıra hâlindedir."}, cizim=cz("resim", "Cami önünde bekleyen öğrenciler (V09)")))

# 7 · K · C · Tip3h (kavram / örnek)
G[f"{T}_07"] = vg("SB.5.1.2_V10", bant={0: "Defne", 1: "Ali", 2: "Ece", 3: "Emre"})
S.append(Q("Defne, Kütahyalı dedesinin hediye ettiği çini tabağı sınıfa getirmiştir. Görselde Defne'nin tabağın nasıl yapıldığını ve dedesinin yöresindeki önemini arkadaşlarına anlatması görülmektedir.\n\nDefne'nin bu çalışması, kültürel bir özelliği aşağıdakilerden hangisine dönüştürmesine örnektir?",
           ["Dijital bir oyuna", "Resimli bir kitaba", "Sözlü bir sunuma", "Bir haber videosuna"], "C", "kolay", "Tip3h", "görselli", "resim", f"gorseller/{T}_07.svg", "b",
           "Kültürel özellikler sözlü, yazılı, görsel ya da dijital ürünlerle paylaşılabilir.", "Defne tabağı göstererek sınıfa anlatmaktadır: sözlü sunum. Cevap C.",
           {"A": "Bilgisayar ya da tablet kullanılmamıştır.", "B": "Yazılı bir ürün hazırlanmamıştır.", "D": "Kayıt yapılmamıştır."}, cizim=cz("resim", "Defne çini tabağı tanıtıyor (V10)")))

# 8 · Z · D · Tip3b (uzun şıklı çıkarım)
G[f"{T}_08"] = vg("SB.5.1.2_V14", bant={0: "Fadime Nine", 1: "Zeynep", 2: "Ali", 3: "Öğretmen"})
S.append(Q("Okul gezisinde öğrenciler bir köyde kilim dokuyan Fadime Nine'yi izlemiştir. Fadime Nine öğrencilere şunları anlatmıştır: \"Kilimdeki desenleri annemden öğrendim. Köyümüze başka yörelerden gelin gelen komşularım da kendi desenlerini bana öğretti. Şimdi kilimlerimde iki yörenin desenleri bir arada.\"\n\nFadime Nine'nin anlattıklarından aşağıdaki sonuçlardan hangisine ulaşılabilir?",
           ["Kilim dokumacılığı yalnızca tek bir yöreye özgü olduğu için başka yörelerden gelen insanlar bu sanatı hiçbir zaman öğrenememektedir.",
            "Köye başka yörelerden gelen insanlar, kendi desenlerini bırakıp yalnızca köyün eski desenlerini kullanmak zorunda kalmıştır.",
            "Kilimlerdeki desenlerin dokuyan kişinin yöresiyle hiçbir ilişkisi olmadığı için bu desenler kültürel özellik sayılmamaktadır.",
            "Farklı yörelerden insanların kültürel özelliklerini paylaşması, ortak ürünler ortaya çıkararak birlikte yaşamı zenginleştirir."],
           "D", "zor", "Tip3b", "görselli + uzun şıklı", "resim", f"gorseller/{T}_08.svg", "c",
           "Kültürel özelliklerin paylaşılması, kültürlerin birbirini zenginleştirmesini sağlar.", "Komşular desenlerini öğretmiş, iki yörenin desenleri aynı kilimde birleşmiştir. Cevap D.",
           {"A": "Komşular kilim dokumayı biliyor ve öğretiyor.", "B": "Gelin gelen komşular kendi desenlerini öğretmiştir.", "C": "Desenler yöreye özgüdür; bu yüzden 'iki yörenin desenleri' denmiştir."}, cizim=cz("resim", "Kilim dokuyan nine (V14)")))

# 9 · O · A · Tip5b (tablo sütunlu)
S.append(Q("Kültür gününde her öğrenci, ailesinin geldiği yörenin halk oyununu sınıfa tanıtacaktır. Öğrencilerin ailelerinin geldiği iller tabloda verilmiştir.\n\nBuna göre öğrencilerin tanıtacağı halk oyunları aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Horon", "Zeybek", "Halay"], ["Zeybek", "Horon", "Halay"], ["Halay", "Zeybek", "Horon"], ["Horon", "Halay", "Zeybek"]], "A", "orta", "Tip5b", "tablo + sütunlu", "tablo", None, "a",
           "Halk oyunları yörelerin kültürel özelliklerindendir.", "Trabzon (Karadeniz) horon, Aydın (Ege) zeybek, Diyarbakır (Güneydoğu Anadolu) halay. Cevap A.",
           {"B": "Horon ile zeybek karıştırılmış.", "C": "Halay ile horon karıştırılmış.", "D": "Zeybek ile halay karıştırılmış."}, sutun=["Deniz", "Ayşe", "Rojin"],
           tablo={"baslik": ["Öğrenci", "Ailesinin geldiği il", "Bölge"], "satirlar": [["Deniz", "Trabzon", "Karadeniz"], ["Ayşe", "Aydın", "Ege"], ["Rojin", "Diyarbakır", "Güneydoğu Anadolu"]]}))

# 10 · O · B · Tip3c (varsayım)
S.append(Q("Bir mahallede herkesin yalnızca kendi kültürel özelliklerini doğru kabul ettiğini ve komşularının geleneklerini küçümsediğini düşünelim.\n\nBöyle bir mahallede aşağıdakilerden hangisinin yaşanması beklenir?",
           ["Komşuluk ilişkilerinin güçlenmesi", "İnsanlar arasında kırgınlık ve anlaşmazlıkların artması", "Ortak etkinliklere katılımın artması", "Farklı kültürlerin daha iyi tanınması"],
           "B", "orta", "Tip3c", "varsayım", "metin", None, "c",
           "Kültürel farklılıklara saygı gösterilmeyen yerde birlikte yaşama zorlaşır.", "Küçümseme kırgınlık doğurur; ilişkiler zayıflar. Cevap B.",
           {"A": "Küçümseme ilişkileri zayıflatır.", "C": "Katılım azalır.", "D": "Küçümseyen kişi tanımaya çalışmaz."}))

# 11 · K · C · Tip2d (kartlar eşleştirme)
G[f"{T}_11"] = kartlar([("Horon", "Karadeniz'de kemençe eşliğinde, el ele tutuşularak oynanır.", None), ("Keşkek", "Düğünlerde dövülmüş buğday ve etle kazanlarda pişirilir.", None), ("Karagöz", "Işıklı bir perdenin arkasında deriden tasvirler oynatılır.", None), ("Ebru", "Su yüzeyine serpilen boyalarla kâğıda desen aktarılır.", None)], 2)
S.append(Q("Görseldeki numaralı kartlarda bazı kültürel ögeler verilmiştir. Aşağıda ise bu ögelerin türleri harflerle sıralanmıştır.\n\na) Geleneksel gölge oyunu\nb) Halk oyunu\nc) Geleneksel süsleme sanatı\nd) Yöresel yemek\n\nKartlardaki ögeler ile türleri aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-b, 2-c, 3-a, 4-d", "1-a, 2-d, 3-b, 4-c", "1-b, 2-d, 3-a, 4-c", "1-d, 2-b, 3-a, 4-c"], "C", "kolay", "Tip2d", "görselli + eşleştirme", "şema", f"gorseller/{T}_11.svg", "a",
           "Kültürel özellikler oyun, yemek, sanat gibi farklı alanlarda görülür.", "Horon halk oyunu, keşkek yöresel yemek, Karagöz gölge oyunu, ebru süsleme sanatıdır. Cevap C.",
           {"A": "Keşkek yemektir, ebru süsleme sanatıdır.", "B": "Horon halk oyunu, Karagöz gölge oyunudur.", "D": "Horon yemek değildir."}, kok_tipi="eşleştirme", cizim=cz("kartlar", "Dört kültürel öge", "kod (svg)")))

# 12 · Z · B · Tip3e (doğru yargı, bağlam)
S.append(Q("Bir apartmanda yaşayan aileler bir toplantı yapmıştır. Toplantıda her ay bir ailenin kendi yöresinin yemeğini ikram etmesi, çocukların bahçede yöresel oyunları birlikte oynaması ve düğünlerde komşuların birbirine yardım etmesi kararlaştırılmıştır. Toplantıya katılamayan Aksoy ailesi ise kararlarda kendi yörelerinin hiçbir geleneğine yer verilmediğini öğrenince üzülmüştür.\n\nBuna göre aşağıdakilerden hangisi doğrudur?",
           ["Kararlar, apartmandaki bütün ailelerin kültürel özelliklerini kapsayacak biçimde alınmıştır.", "Birlikte yaşamayı güçlendiren kararların herkesin katılımıyla alınması dışlanma duygusunu önleyebilir.",
            "Toplantıda alınan kararlarda paylaşmaya hiç yer verilmemiştir.", "Toplantıda yöresel oyunların yalnızca yetişkinlerle oynanması kararlaştırılmıştır."], "B", "zor", "Tip3e", "bağlam", "metin", None, "c",
           "Birlikte yaşamada herkesin kültürel özelliklerine yer vermek, kimsenin kendini dışlanmış hissetmemesini sağlar.", "Aksoy ailesi katılamadığı için gelenekleri kararlarda yoktur ve üzülmüştür; herkesin katılımı bunu önleyebilirdi. Cevap B.",
           {"A": "Aksoy ailesinin gelenekleri yer almamıştır.", "C": "İkram ve yardımlaşma paylaşmadır.", "D": "Oyunları çocuklar oynayacaktır."}))

# 13 · O · D · Tip3d (akış düzeltme)
G[f"{T}_13"] = akis([("1", "Konuyu belirleme"), ("2", "Broşürü hazırlama"), ("3", "Bilgi ve resim toplama"), ("4", "Broşürü panoda paylaşma")])
S.append(Q("Ege, \"Yöremizin kültürel özellikleri\" konulu bir broşür hazırlamak için görseldeki çalışma planını yapmıştır. Öğretmeni, plandaki iki basamağın yerinin yanlış olduğunu söylemiştir.\n\nPlanın doğru olması için hangi iki basamak yer değiştirmelidir?",
           ["1 ve 2", "1 ve 4", "3 ve 4", "2 ve 3"], "D", "orta", "Tip3d", "görselli + düzeltme", "şema", f"gorseller/{T}_13.svg", "b",
           "Bir ürün hazırlanırken önce konu belirlenir, sonra bilgi toplanır, ürün hazırlanır ve paylaşılır.", "Bilgi toplanmadan broşür hazırlanamaz; 2 ile 3 yer değiştirmelidir. Cevap D.",
           {"A": "Konu ilk basamaktır.", "B": "Paylaşma son basamaktır.", "C": "Paylaşma son basamak olarak doğru yerdedir."}, cizim=cz("akış şeması", "Broşür planı, 2 ve 3 ters", "kod (svg)")))

# 14 · Z · A · Tip3k (karar, karşılaştırma)
G[f"{T}_14"] = karsilastir(("1. plan", ["Her öğrenci kendi yöresini tek başına araştırır.", "Çalışmasını yalnızca öğretmene teslim eder.", "Sergi yapılmaz."]),
                          ("2. plan", ["Farklı yörelerden öğrenciler karma gruplar kurar.", "Her grup üyelerinin yörelerini tanıtan bir stant hazırlar.", "Stantlar ailelere de açık bir sergide sunulur."]))
S.append(Q("Okul yönetimi \"Kültür haftası\" için görseldeki iki plandan birini seçecektir.\n\nKültürel özelliklere saygının birlikte yaşamaya etkisini göstermek için hangi plan seçilmelidir ve bunun gerekçesi nedir?",
           ["2. plan; farklı yörelerden öğrencileri ortak bir çalışmada buluşturup kültürlerin paylaşılmasını sağlar.", "1. plan; her öğrenci kendi kültürünü en iyi bildiği için başka kültürleri tanımasına gerek yoktur.",
            "1. plan; çalışmaların yalnızca öğretmene teslim edilmesi herkesin kültürlerini tanımasını sağlar.", "2. plan; öğrencilerin kendi yörelerini tanıtmalarını yasaklayarak herkesi aynı kültürde birleştirir."], "A", "zor", "Tip3k", "görselli + karar", "şema", f"gorseller/{T}_14.svg", "b",
           "Kültürlerin paylaşıldığı ortak etkinlikler birlikte yaşamayı güçlendirir.", "2. planda karma gruplar ve aileler de katılır; kültürler paylaşılır. Cevap A.",
           {"B": "Başka kültürleri tanımak birlikte yaşamanın temelidir.", "C": "Yalnızca öğretmene teslim paylaşım sağlamaz.", "D": "2. plan yörelerin tanıtılmasını içerir, yasaklamaz."}, cizim=cz("karşılaştırma", "İki etkinlik planı", "kod (svg)")))

yaz_set(KAZ, T, "Sosyal Bilgiler 5 · SB.5.1.2 Kültürel Özelliklere Saygı · Test 02", OC, S, G)
