from s6_2_3_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = vv("V01", isaret=N(6), bant={0: ""}, isaret_ok=V01_OK)
S.append(Q("Haritada Türkiye ve bazı Türk devletleri numaralarla gösterilmiştir.\n\nBaşkenti Bakü olan ve Türkiye ile Nahçıvan bölgesi üzerinden kara sınırı bulunan Türk devleti hangi numarayla gösterilmiştir?",
           ["2", "3", "5", "6"], "A", "orta", "Tip2b", "görselli + kodlama", "harita", f"gorseller/{T}_01.svg", "a",
           "Azerbaycan'ın başkenti Bakü'dür; Türkiye ile Nahçıvan üzerinden kara sınırı vardır.", "2 numaralı ülke Azerbaycan'dır. Başkenti Bakü'dür ve Türkiye'ye komşudur. Cevap A.",
           {"B": "3 numara Kazakistan'dır; başkenti Astana'dır.", "C": "5 numara Özbekistan'dır; başkenti Taşkent'tir.", "D": "6 numara Türkmenistan'dır; başkenti Aşkabat'tır."}, cizim=cz("harita", "Türk devletleri (V01)")))

G[f"{T}_02"] = vv("V04", isaret=N(6), bant={i: "" for i in range(6)})
S.append(Q("Görseldeki kartlarda Türk dünyasında ortak olan bazı kültür unsurları gösterilmiştir.\n\nKartlardaki unsurlardan hangileri ortak el sanatlarıyla ilgilidir?",
           ["1 ve 2", "3 ve 4", "4 ve 6", "2 ve 5"], "A", "kolay", "Tip3g", "görselli + sınıflama", "kart", f"gorseller/{T}_02.svg", "a",
           "Halı ve kilim dokumacılığı Türk dünyasının ortak el sanatlarındandır.", "1 numaralı kartta halı, 2 numaralı kartta kilim dokunan tezgâh vardır. İkisi de el sanatıdır. Cevap A.",
           {"B": "3 müzik aleti, 4 kitaptır.", "C": "4 kitap, 6 otağ (çadır) gösterir.", "D": "5 çay takımıdır; el sanatı dokuması değildir."}, cizim=cz("kartlar", "Ortak kültür unsurları (V04)")))

G[f"{T}_03"] = vv("V06", bant=V06B)
S.append(Q("Bir okulda düzenlenen Türk Dünyası Haftası'nda öğrencilerin katıldığı etkinlikler resimli grafikte gösterilmiştir.\n\nGrafiğe göre etkinliklere katılan toplam öğrenci sayısı kaçtır?",
           ["130", "125", "13", "140"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_03.svg", "a",
           "Resimli grafikte simge sayısı anahtardaki değerle çarpılır.", "Halk müziği 30, yemek ve çay 35, otağ sergisi 25, kitap okuma 40 öğrencidir. Toplam 30 + 35 + 25 + 40 = 130'dur. Cevap A.",
           {"B": "Yarım simgelerden biri hesaba katılmamıştır.", "C": "Simge sayısı 10 ile çarpılmamıştır.", "D": "Yarım simgeler tam simge sayılmıştır."}, cizim=cz("resimli grafik", "Türk Dünyası Haftası (V06)")))

G[f"{T}_04"] = v03_adlar(["Dede", "Ali", "Elif", "Anne"])
S.append(Q("Görselde Ali, Elif, anneleri ve dedeleri parkta bir bayramı kutlamaktadır. Bu bayram Türkiye'nin yanı sıra Azerbaycan, Kazakistan ve Kırgızistan gibi Türk devletlerinde de kutlanmaktadır.\n\nGörseldeki ipuçlarına göre kutlanan bayram aşağıdakilerden hangisidir?",
           ["Nevruz", "Cumhuriyet Bayramı", "Zafer Bayramı", "Çocuk Bayramı"], "A", "kolay", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_04.svg", "a",
           "Nevruz, Türk dünyasında ilkbaharın gelişini kutlayan ortak bir bayramdır.", "Görselde yakılan ateş, çalınan davul ve zurna ile bayramın birçok Türk devletinde kutlanması Nevruz'u gösterir. Cevap A.",
           {"B": "Cumhuriyet Bayramı 29 Ekim'de kutlanır; ilkbaharla ilgili değildir.", "C": "Zafer Bayramı 30 Ağustos'ta kutlanır.", "D": "23 Nisan Ulusal Egemenlik ve Çocuk Bayramı Türkiye'ye özgüdür."}, cizim=cz("sahne", "Nevruz (V03)")))

G[f"{T}_05"] = vv("V07", bant=V07B)
S.append(Q("Görseldeki şeritte Türkiye'nin Türk dünyasıyla yaptığı bazı kültürel iş birlikleri gösterilmiştir. 1993'te Türk dünyasının kültür ve sanatını korumak ve tanıtmak amacıyla bir kültür teşkilatı kurulmuştur.\n\nBu teşkilat aşağıdakilerden hangisidir?",
           ["TÜRKSOY", "TRT Avaz", "Büyük Öğrenci Projesi", "Türk Dil Kurumu"], "A", "orta", "Tip3e", "görselli + kavram", "şema", f"gorseller/{T}_05.svg", "a",
           "TÜRKSOY, 1993'te Türk dünyasının kültür ve sanatını tanıtmak için kurulmuştur.", "1993'te kurulan uluslararası kültür teşkilatı TÜRKSOY'dur. Cevap A.",
           {"B": "TRT Avaz bir televizyon kanalıdır.", "C": "Büyük Öğrenci Projesi 1992'de başlayan bir eğitim iş birliğidir.", "D": "Türk Dil Kurumu 1932'de kurulmuş Türkiye'nin kurumudur."}, cizim=cz("zaman şeridi", "İş birlikleri (V07)")))

G[f"{T}_06"] = kartlar([("1", "Büyük Öğrenci Projesi → Eğitim", {}), ("2", "TRT Avaz → Yayın", {}), ("3", "TÜRKSOY → Kültür ve sanat", {}), ("4", "Nevruz kutlamaları → Sanayi", {})], sutun=2, numara=False, baslik="İş birliği → Alanı")
S.append(Q("Görseldeki kartlarda Türkiye'nin Türk dünyasıyla iş birliklerinden örnekler ve bu örneklerin ilgili olduğu alanlar eşleştirilmiştir.\n\nHangi kartta yanlış bir eşleştirme yapılmıştır?",
           ["4", "1", "2", "3"], "A", "orta", "Tip3h", "görselli + hata bulma", "kart", f"gorseller/{T}_06.svg", "a",
           "Kültürel iş birlikleri eğitim, yayın, kültür-sanat ve gelenekler gibi alanlarda yapılır.", "Nevruz kutlamaları ortak bir gelenektir; kültür alanıyla ilgilidir, sanayi ile ilgili değildir. Cevap A.",
           {"B": "Büyük Öğrenci Projesi eğitim alanındadır.", "C": "TRT Avaz bir yayın kuruluşudur.", "D": "TÜRKSOY kültür ve sanat alanında çalışır."}, cizim=cz("kartlar", "İş birliği alanları", "kod (svg)")))

S.append(Q("Aşağıda bazı çalışmalar verilmiştir:\n\nI. Türk devletlerinden gelen öğrencilere Türkiye'de burs verilmesi\nII. Türk dünyasına yönelik ortak televizyon yayınları yapılması\nIII. İki ülke arasında sınır kapılarının kapatılması\n\nBu çalışmalardan hangileri Türkiye'nin Türk dünyasıyla kültürel iş birliğine örnektir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "orta", "Tip1", "öncüllü + kavram", "metin", None, "a",
           "Kültürel iş birlikleri eğitim, yayın, sanat gibi alanlarda ortak çalışmalardır.", "Burs (I) eğitim, ortak yayın (II) kültür alanında iş birliğidir. Sınır kapısını kapatmak (III) iş birliği değildir. Cevap B.",
           {"A": "II de kültürel iş birliğidir.", "C": "III iş birliği değildir.", "D": "III iş birliği değildir."}))

S.append(Q("Türk dünyasındaki halkların ortak geçmişten gelen birçok kültür unsuru vardır.\n\nAşağıdakilerden hangisi Türk dünyasında ortak olan kültür unsurlarından biri DEĞİLDİR?",
           ["Ortak bir para birimi kullanılması", "Nevruz'un kutlanması", "Dede Korkut hikâyelerinin bilinmesi", "Halı ve kilim dokunması"], "A", "kolay", "Tip3a", "olumsuz + kavram", "metin", None, "a",
           "Ortak kültür unsurları gelenekler, destanlar, el sanatları gibi değerlerdir.", "Türk devletlerinin her biri kendi para birimini kullanır; para birimi ortak kültür unsuru değildir. Cevap A.",
           {"B": "Nevruz birçok Türk devletinde kutlanır.", "C": "Dede Korkut hikâyeleri ortak edebî mirastır.", "D": "Halı ve kilim dokumacılığı ortak el sanatıdır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Elif", "Okulumuza Kırgızistan'dan gelen Aybek ile birlikte Dede Korkut hikâyelerini okuduk. Dillerimizde pek çok ortak kelime olduğunu fark ettik.", dict(kiz=True, giysi=PAL[1], sac=2))])
S.append(Q("Görselde Elif'in bir deneyimini anlattığı konuşma verilmiştir.\n\nElif'in anlattıklarını anlamını değiştirmeden en iyi özetleyen ifade aşağıdakilerden hangisidir?",
           ["Türk dünyası halklarının dil ve edebiyatta ortak yönleri vardır.", "Kırgızca ile Türkiye Türkçesi tamamen aynı dildir.", "Dede Korkut hikâyeleri yalnızca Türkiye'de bilinir.", "Aybek ile Elif yalnızca spor yapmak için buluşmuştur."], "A", "orta", "Tip3k", "görselli + özetleme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Bir metin özetlenirken anlamı değiştirilmemeli, abartılmamalıdır.", "Elif ortak hikâyeler okuduklarını ve dillerde ortak kelimeler bulduklarını söylemiştir. Bu, dil ve edebiyatta ortak yönleri gösterir. Cevap A.",
           {"B": "Elif ortak kelimelerden söz etmiştir; dillerin tamamen aynı olduğunu söylememiştir.", "C": "Kırgızistan'dan gelen Aybek de bu hikâyeleri okumuştur.", "D": "Elif kitap okuduklarını anlatmıştır."}, cizim=cz("konuşma balonu", "Elif'in deneyimi", "kod (svg)")))

S.append(Q("Türkiye 1992'den beri Büyük Öğrenci Projesi gibi programlarla Türk devletlerinden gelen gençlere Türkiye'de okuma olanağı sağlamaktadır.\n\nBu tür programlar hiç olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Türk dünyasından gençlerin birbirini tanıma fırsatlarının azalması", "Türk devletleriyle bütün ilişkilerin tamamen kesilmesi", "Türkiye'de okuyan Türk dünyası öğrencilerinin sayısının artması", "Türk devletlerinde ortak bayramların kutlanmaması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "b",
           "Eğitim iş birlikleri gençlerin birbirini ve birbirinin kültürünü tanımasını sağlar.", "Öğrenci programları gençleri bir araya getirir. Bu programlar olmasaydı gençlerin birbirini tanıma fırsatları azalırdı. Cevap A.",
           {"B": "Öğrenci programları ilişkilerin yalnızca bir parçasıdır; bütün ilişkiler kesilmez.", "C": "Programlar olmasaydı bu sayı artmaz, azalırdı.", "D": "Ortak bayramlar öğrenci programlarından çok önce de kutlanıyordu."}))

S.append(Q("TRT Avaz, 2009 yılında Türk dünyasına yönelik yayın yapmak üzere kurulmuş bir televizyon kanalıdır.\n\nTRT Avaz'ın kuruluş amacını en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Türk dünyasındaki halkların birbirlerinin müziğini, haberlerini ve kültürünü tanımasını sağlayarak kültürel bağları güçlendirmek.", "Yalnızca Türkiye'nin haberlerini Türk dünyasına duyurarak Türkiye'deki gelişmeleri her gün diğer ülkelere hızla ulaştırmak.", "Türk dünyasındaki ülkelerin ekonomik anlaşmalarını duyurarak aralarındaki ticareti artırmak.", "Türk dünyasının yalnızca geçmişteki geleneklerini tanıtarak eski kültürü belgesellerde saklamak."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "b",
           "Ortak yayınlar halkların birbirini tanımasını sağlayan kültürel iş birlikleridir.", "TRT Avaz Türk dünyasının müziğini, haberlerini ve kültürünü farklı Türk dillerinde tanıtır; kültürel bağları güçlendirir. Cevap A.",
           {"B": "Kanal yalnızca Türkiye'yi değil, bütün Türk dünyasını tanıtır.", "C": "Kanalın kuruluş amacı ekonomik değil kültüreldir.", "D": "Kanal güncel haber, müzik ve kültür yayınları da yapar."}))

S.append(Q("Farklı ülkelerin eğitim, kültür ve sanat gibi alanlarda ortak bir amaç için birlikte çalışmasına bir ad verilir.\n\nBu ad aşağıdakilerden hangisidir?",
           ["İş birliği", "Rekabet", "Ticaret", "Bağımsızlık"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "İş birliği, ortak bir amaç için birlikte çalışmaktır.", "Ülkelerin ortak amaç için birlikte çalışmasına iş birliği denir. Cevap A.",
           {"B": "Rekabet, yarışmaktır.", "C": "Ticaret mal ve hizmet alışverişidir; eğitim ve sanat alanlarını kapsamaz.", "D": "Bağımsızlık, bir devletin kendi kararlarını kendisinin vermesidir."}))

G[f"{T}_13"] = yatay_grafik("Bir üniversitedeki Türk dünyası öğrencileri", ["Azerbaycan", "Kazakistan", "Kırgızistan", "Türkmenistan", "Özbekistan"], [120, 80, 60, 90, 50], eksen="Öğrenci sayısı", xmax=140, adim=20)
S.append(Q("Grafikte bir üniversitede okuyan Türk dünyası öğrencilerinin geldikleri ülkelere göre sayıları verilmiştir.\n\nEn çok öğrencinin geldiği ülke ile en az öğrencinin geldiği ülke arasındaki fark kaçtır?",
           ["70", "60", "40", "30"], "A", "kolay", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Grafikte en büyük ve en küçük değer bulunup çıkarılır.", "En çok öğrenci Azerbaycan'dan (120), en az Özbekistan'dan (50) gelmiştir. 120 − 50 = 70. Cevap A.",
           {"B": "120 − 60 yapılmıştır; en az değer 50'dir.", "C": "120 − 80 yapılmıştır.", "D": "Türkmenistan ile Kırgızistan arasındaki farktır."}, cizim=cz("çubuk grafik", "Üniversite öğrencileri", "kod (svg)")))

G[f"{T}_14"] = kavram("Kültürel iş birlikleri", [("Eğitim", "?"), ("Yayın", "TRT Avaz"), ("Kültür ve sanat", "TÜRKSOY"), ("Ortak bayram", "Nevruz")])
S.append(Q("Görseldeki kavram haritasında Türkiye'nin Türk dünyasıyla kültürel iş birliklerinden örnekler verilmiştir. \"Eğitim\" dalı boş bırakılmıştır.\n\nBu dala aşağıdakilerden hangisi yazılmalıdır?",
           ["Öğrenci değişim programları", "Ortak askerî tatbikatlar", "Gümrük vergisi anlaşmaları", "Petrol boru hatları"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "a",
           "Eğitim alanındaki iş birlikleri öğrenci değişimi ve burslardır.", "Öğrenci değişim programları eğitim alanında kültürel iş birliğidir. Cevap A.",
           {"B": "Askerî tatbikat kültürel değil askerî bir iş birliğidir.", "C": "Gümrük anlaşmaları ekonomik iş birliğidir.", "D": "Boru hatları ekonomik iş birliğidir."}, cizim=cz("kavram haritası", "İş birliği alanları", "kod (svg)")))

anahtar_s(S, 2301, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
