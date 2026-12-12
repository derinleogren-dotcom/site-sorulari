from s5_3_1_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = vv("V01", bant={0: "Rehber öğretmen", 1: "Zeynep", 2: "Emre", 3: "Can"})
S.append(Q("Görselde öğrencilerin gezdiği bir müzede vitrinlerde sergilenen çini tabak, eski bir vazo ve el yazması bir kitap görülmektedir.\n\nVitrinlerde sergilenen eserler aşağıdakilerden hangisine örnektir?",
           ["Somut kültürel miras", "Somut olmayan kültürel miras", "Doğal miras", "Sözlü gelenek"], "A", "kolay", "Tip4a", "görselli + kavram", "resim", f"gorseller/{T}_01.svg", "a",
           "Elle tutulup gözle görülebilen kültürel eserler somut kültürel mirastır.", "Çini tabak, vazo ve kitap elle tutulabilen, gözle görülebilen eserlerdir. Bunlar somut kültürel mirasa örnektir. Cevap A.",
           {"B": "Somut olmayan miras gelenek, sanat ve bilgi birikimidir.", "C": "Doğal miras dağ, göl gibi doğal güzelliklerdir.", "D": "Sözlü gelenek masal, destan gibi anlatılardır."}, cizim=cz("sahne", "Müze gezisi (V01)")))

G[f"{T}_02"] = vv("V03", isaret=N8, bant=V03B)
S.append(Q("Görselde bazı kültürel miras ögeleri numaralandırılmıştır.\n\nBu ögelerden somut olmayan kültürel mirasa örnek olanlar hangi numaralarla gösterilmiştir?",
           ["1, 3, 5, 7", "2, 4, 6, 8", "1, 2, 7, 8", "3, 4, 5, 6"], "B", "orta", "Tip2b", "görselli + sınıflama", "resim", f"gorseller/{T}_02.svg", "a",
           "Gelenekler, sanatlar, müzik ve el becerileri somut olmayan kültürel mirastır.", "Davul zurna müziği (2), ebru sanatı (4), çay ikramı geleneği (6) ve hat sanatı (8) bilgi ve beceriye dayanan, kuşaktan kuşağa aktarılan ögelerdir. Kervansaray, kale, çini tabak ve cami ise somut mirastır. Cevap B.",
           {"A": "Bunlar yapı ve eşyalardır; somut mirastır.", "C": "1 ve 7 yapıdır, somut mirastır.", "D": "3 ve 5 somut mirastır."}, cizim=cz("sınıflandırma", "8 miras ögesi (V03)")))

G[f"{T}_03"] = vv("V05", bant={0: "Önce", 1: "Sonra"})
S.append(Q("Görselde tarihî bir kalenin iki farklı zamandaki durumu verilmiştir. İlk görselde kalenin çevresine iskele kurulmuş ve işçiler çalışmaktadır.\n\nİlk görseldeki çalışmanın amacı aşağıdakilerden hangisidir?",
           ["Kaleyi yıkıp yerine aynı yerde modern ve yeni bir yapı yapmak", "Kalenin yalnızca duvarlarının rengini baştan sona değiştirmek", "Kaleyi aslına uygun onararak gelecek kuşaklara aktarmak", "Kaleyi ziyaretçilere ve rehberli gezilere tamamen kapatmak"], "C", "kolay", "Tip3e", "görselli + neden", "resim", f"gorseller/{T}_03.svg", "a",
           "Tarihî yapılar aslına uygun onarılarak (restorasyon) korunur.", "İlk görselde kale onarılmakta, ikinci görselde ise ziyaretçilere açık hâlde görülmektedir. Bu çalışma kalenin korunarak gelecek kuşaklara aktarılması içindir. Cevap C.",
           {"A": "Kale yıkılmamış, korunmuştur.", "B": "Onarım yalnızca renk değişikliği değildir.", "D": "Sonraki görselde ziyaretçiler kaleyi gezmektedir."}, cizim=cz("önce/sonra", "Kale restorasyonu (V05)")))

G[f"{T}_04"] = vv("V08", bant={0: "= 2 öğrenci"})
S.append(Q("Resimli grafikte bir sınıftaki öğrencilerin ortak miras projesinde tanıttıkları ögeler verilmiştir. Grafikte bir simge 2 öğrenciyi göstermektedir.\n\nGrafiğe göre çini tabağı tanıtan öğrenci sayısı kaçtır?",
           ["3", "5", "6", "7"], "D", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_04.svg", "b",
           "Resimli grafikte yarım simge, bir simgenin gösterdiği değerin yarısıdır.", "Çini tabak satırında 3 tam ve 1 yarım simge vardır. 3 × 2 = 6, yarım simge 1 öğrencidir. Toplam 7 öğrenci. Cevap D.",
           {"A": "Bu, tam simge sayısıdır.", "B": "Yarım simge yanlış hesaplanmıştır.", "C": "Yarım simge hesaba katılmamıştır."}, cizim=cz("resimli grafik", "Tanıtılan miras ögeleri (V08)")))

G[f"{T}_05"] = vv("V10", isaret=N4)
S.append(Q("Haritada dört ilimiz raptiyelerle gösterilmiştir. Bu iller Kütahya, Uşak, Aksaray ve İstanbul'dur. Haritanın altında bu illerle özdeşleşmiş miras ögeleri numaralandırılmıştır.\n\nAksaray'daki Sultanhanı ile özdeşleşen miras ögesi hangi numarayla gösterilmiştir?",
           ["1", "2", "3", "4"], "C", "orta", "Tip4b", "görselli + eşleştirme", "harita", f"gorseller/{T}_05.svg", "a",
           "Her il, kendine özgü miras ögeleriyle tanınır.", "Aksaray'daki Sultanhanı, Selçuklu döneminden kalma bir kervansaraydır. Kervansaray 3 numarada gösterilmiştir. 1 çini (Kütahya), 2 halı (Uşak), 4 ebru (İstanbul) ile ilgilidir. Cevap C.",
           {"A": "Çini Kütahya ile özdeşleşir.", "B": "Halı Uşak ile özdeşleşir.", "D": "Ebru İstanbul ile özdeşleşir."}, cizim=cz("harita", "İller ve miras ögeleri (V10)")))

G[f"{T}_06"] = vv("V12", isaret=N4)
S.append(Q("Görselde öğrencilerin tarihî bir kaleyi ziyaret ederken yaptıkları davranışlar numaralandırılmıştır. 1 numaralı görselde Emre yerdeki çöpleri toplamaktadır.\n\nNumaralı davranışlardan hangisi ortak mirası korumaya yönelik DEĞİLDİR?",
           ["1", "2", "3", "4"], "B", "kolay", "Tip3a", "görselli + olumsuz", "resim", f"gorseller/{T}_06.svg", "a",
           "Tarihî yapılara zarar vermek ortak mirasın yok olmasına yol açar.", "2 numaralı görselde kalenin duvarına karalama yapılmıştır. Bu davranış kaleye zarar verir. Çöp toplamak, rehberi dinlemek ve fotoğraf çekmek mirası korumaya ve tanımaya yöneliktir. Cevap B.",
           {"A": "Çöp toplamak çevreyi ve kaleyi korur.", "C": "Rehberi dinlemek mirası tanımaya yöneliktir.", "D": "Fotoğraf çekmek kaleye zarar vermez."}, kok_tipi="olumsuz", cizim=cz("2×2", "Kale ziyaretinde davranışlar (V12)")))

G[f"{T}_07"] = vv("V15", bant={0: "Defne", 1: "Ali", 2: "Elif", 3: "Can"})
S.append(Q("Görselde Defne, ilindeki kervansarayla ilgili hazırladığı sunumu sınıfta arkadaşlarına anlatmaktadır.\n\nDefne'nin bu çalışması aşağıdakilerden hangisine örnektir?",
           ["Ortak mirasla ilgili oluşturduğu ürünü paylaşma", "Kervansarayı onarma çalışması", "Miras ögesi hakkında ilk bilgileri toplama", "Kervansarayın çevresini temizleme"], "A", "kolay", "Tip3i", "görselli + aşama", "resim", f"gorseller/{T}_07.svg", "c",
           "Hazırlanan ürünler sunum, sergi, broşür gibi yollarla başkalarıyla paylaşılır.", "Defne hazırladığı sunumu arkadaşlarına anlatmaktadır. Bu, oluşturduğu ürünü paylaşmasıdır. Cevap A.",
           {"C": "Defne bilgileri toplamış ve ürününü hazırlamıştır; şimdi sunmaktadır.", "B": "Sınıfta onarım yapılmaz.", "D": "Görselde temizlik çalışması yoktur."}, cizim=cz("sahne", "Sınıfta sunum (V15)")))

G[f"{T}_08"] = tablo_svg(["Somut kültürel miras", "Somut olmayan kültürel miras"], [["Safranbolu evleri", "Âşıklık geleneği"], ["Sultanhanı Kervansarayı", "Nevruz kutlamaları"], ["Karagöz gösterisi", "Kahve kültürü"], ["Sümela Manastırı", "Ebru sanatı"]], genis=[500, 500], ust="Arda'nın sınıflandırması")
S.append(Q("Tabloda Arda'nın bazı kültürel miras ögelerini sınıflandırması verilmiştir. Öğretmeni bir ögenin yanlış sütuna yazıldığını söylemiştir.\n\nYanlış sütuna yazılan öge aşağıdakilerden hangisidir?",
           ["Safranbolu evleri", "Nevruz kutlamaları", "Ebru sanatı", "Karagöz gösterisi"], "D", "orta", "Tip3d", "tablolu + düzeltme", "tablo", f"gorseller/{T}_08.svg", "a",
           "Gösteri, gelenek ve sanatlar somut olmayan kültürel mirastır.", "Karagöz bir gölge oyunu geleneğidir; somut olmayan kültürel mirastır. Arda bunu somut miras sütununa yazmıştır. Cevap D.",
           {"A": "Safranbolu evleri yapıdır; doğru sütundadır.", "B": "Nevruz bir gelenektir; doğru sütundadır.", "C": "Ebru bir sanattır; doğru sütundadır."}, cizim=cz("tablo", "Sınıflandırma", "kod (svg)")))

G[f"{T}_09"] = sutun_grafik("Okul sergisini ziyaret eden kişi sayısı", ["Pazartesi", "Salı", "Çarşamba", "Perşembe"], [40, 60, 80, 120], eksen="Ziyaretçi sayısı", ymax=140, adim=20)
S.append(Q("Bir sınıf, ilindeki miras ögelerini tanıttığı ürünlerini okulda sergilemiştir. Sergiyi duyurmak için Salı akşamı okulun girişine afişler asılmıştır. Grafikte sergiyi ziyaret eden kişi sayıları verilmiştir.\n\nAfişlerden sonraki iki günün toplam ziyaretçi sayısı, önceki iki günün toplamından kaç fazladır?",
           ["40", "60", "100", "200"], "C", "zor", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_09.svg", "c",
           "Ürünün duyurulması, daha çok kişiye ulaşmasını sağlar.", "Önceki iki gün: 40 + 60 = 100. Sonraki iki gün: 80 + 120 = 200. Fark 200 − 100 = 100. Cevap C.",
           {"A": "Bu, Perşembe ile Çarşamba arasındaki farktır.", "B": "Bu, Perşembe ile Salı arasındaki farktır.", "D": "Bu, sonraki iki günün toplamıdır."}, cizim=cz("sütun grafiği", "40-60-80-120", "kod (svg)")))

S.append(Q("Bir öğretmen öğrencilerinden ortak mirasın önemiyle ilgili çıkarımlarını yazmalarını istemiştir. Öğrencilerin yazdıkları şunlardır:\n\nI. Ortak miras, geçmişimizle bağ kurmamızı sağlar.\nII. Ortak miras, toplumu bir arada tutan değerleri yaşatır.\nIII. Ortak miras yalnızca turistler için önemlidir.\n\nBu çıkarımlardan hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + çıkarım", "metin", None, "a",
           "Ortak miras toplumun geçmişini, kimliğini ve birlikteliğini yaşatır.", "Ortak miras geçmişle bağ kurmamızı sağlar (I) ve toplumu bir arada tutar (II). Yalnızca turistler için değil, o toplumda yaşayan herkes için önemlidir (III yanlış). Cevap B.",
           {"A": "II de doğru bir çıkarımdır.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

S.append(Q("Öğrenciler, yaşadıkları ildeki ortak miras ögelerinin önemini anlatan ürünler oluşturmaktadır.\n\nAşağıdakilerden hangisi ortak mirasla ilgili bir ürün oluşturmaya örnektir?",
           ["İlindeki tarihî çeşmenin fotoğraflarını ve hikâyesini içeren bir broşür hazırlamak", "Hafta sonu ailesiyle birlikte ilindeki tarihî kaleyi ziyaret edip gezmek", "Kütüphanede ilindeki kervansarayla ilgili bir kitabı baştan sona okumak", "Dedesinin anlattığı eski bayram geleneklerini dikkatle dinlemek"], "A", "orta", "Tip3c", "uzun şıklı + bağlam", "metin", None, "b",
           "Ürün; broşür, afiş, sunum, maket, video gibi bilgileri başkalarına aktaran çalışmalardır.", "Broşür hazırlamak, öğrenilenleri başkalarına aktaran bir ürün oluşturmaktır. Gezmek, okumak ve dinlemek bilgi edinme çalışmalarıdır. Cevap A.",
           {"B": "Gezmek bilgi edinmedir, ürün değildir.", "C": "Kitap okumak bilgi edinmedir.", "D": "Dinlemek bilgi edinmedir."}))

S.append(Q("Edirne'de yüzyıllardır düzenlenen Kırkpınar Yağlı Güreşleri'ni her yıl farklı illerden ve ülkelerden binlerce kişi izlemeye gelmektedir. Güreşlerde yapılan törenler ve davul zurna eşliğindeki gelenekler kuşaktan kuşağa aktarılmaktadır.\n\nBu bilgilerden ortak mirasla ilgili çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Ortak miras ögeleri yalnızca bir ilde yaşayanları ilgilendirir.", "Ortak miras ögeleri farklı yerlerden insanları bir araya getirir.", "Gelenekler zamanla mutlaka unutulur.", "Spor etkinlikleri kültürel miras sayılmaz."], "B", "orta", "Tip3j", "bağlam + sonuç çıkarma", "metin", None, "a",
           "Ortak miras ögeleri insanları ortak değerlerde buluşturur.", "Kırkpınar'ı farklı illerden ve ülkelerden insanlar izlemektedir; gelenekler kuşaktan kuşağa aktarılmaktadır. Bu durum ortak mirasın insanları bir araya getirdiğini gösterir. Cevap B.",
           {"A": "Farklı illerden insanlar da ilgilenmektedir.", "C": "Gelenekler yüzyıllardır yaşatılmaktadır.", "D": "Kırkpınar geleneksel bir kültürel mirastır."}))

G[f"{T}_13"] = kartlar([("Ürün 1", "Kervansaray maketi", {}), ("Ürün 2", "Ebru sanatını anlatan video", {}), ("Ürün 3", "Dedelerin anlattığı masallardan oluşan kitapçık", {})], sutun=3, baslik="5-C sınıfının ürünleri")
S.append(Q("Görselde 5-C sınıfındaki öğrencilerin ortak miras ögelerini tanıtmak için hazırladıkları ürünler verilmiştir.\n\nBu ürünlerden hangileri somut olmayan kültürel miras ögelerini tanıtmaktadır?",
           ["Yalnız 1", "1 ve 2", "2 ve 3", "1, 2 ve 3"], "C", "orta", "Tip4c", "görselli + sınıflama", "kart", f"gorseller/{T}_13.svg", "b",
           "Sanatlar ve sözlü anlatılar somut olmayan kültürel mirastır.", "Ebru sanatı (2) ve masallar (3) somut olmayan kültürel mirastır. Kervansaray (1) ise somut bir yapıdır. Cevap C.",
           {"A": "Kervansaray somut mirastır.", "B": "Kervansaray somut mirastır.", "D": "Kervansaray somut mirastır."}, cizim=cz("kartlar", "Üç ürün", "kod (svg)")))

S.append(Q("Ece, ilindeki tarihî hamamı tanıtan bir broşür hazırlamıştır. Ece, broşürünün yalnızca sınıf arkadaşlarına değil, mahallesindeki herkese ulaşmasını istemektedir.\n\nEce'nin ürününü paylaşmak için yapabileceği en uygun çalışma aşağıdakilerden hangisidir?",
           ["Broşürü yalnızca kendi defterinde saklamak", "Broşürü evdeki çekmecesine koymak", "Broşürü yalnızca öğretmenine teslim etmek", "Broşürü muhtarlık panosuna ve kütüphaneye bırakmak"], "D", "kolay", "Tip3h", "bağlam + karar", "metin", None, "c",
           "Ürün, hedeflenen kişilerin ulaşabileceği yerlerde paylaşılır.", "Muhtarlık panosu ve kütüphane mahalledeki herkesin ulaşabileceği yerlerdir. Diğer seçeneklerde broşür mahalleye ulaşmaz. Cevap D.",
           {"A": "Defterde kalan broşür kimseye ulaşmaz.", "C": "Yalnızca öğretmen görür.", "B": "Çekmecede kalan broşür paylaşılmamış olur."}))

yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
