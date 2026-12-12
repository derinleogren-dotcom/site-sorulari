from s5_3_1_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = vv("V02", bant={0: "Öğretmen", 1: "Elif", 2: "Ali", 3: "Defne"})
S.append(Q("Görselde öğretmenleriyle birlikte tarihî bir kervansarayı gezen öğrenciler verilmiştir.\n\nÖğretmenin öğrencilere anlattığı bilgilerden hangisi kervansarayların geçmişteki işleviyle ilgilidir?",
           ["Ticaret yolları üzerinde tüccarların ve kervanların konaklamasını sağlardı.", "Şehirleri düşman saldırılarına karşı korumak için yapılırdı.", "Çocukların eğitim gördüğü okullar olarak kullanılırdı.", "Hastaların tedavi edildiği yerlerdi."], "A", "kolay", "Tip4c", "görselli + bilgi", "resim", f"gorseller/{T}_01.svg", "a",
           "Kervansaraylar ticaret yolları üzerinde konaklama yerleriydi.", "Kervansaraylar, ticaret yolları üzerinde belirli aralıklarla yapılmış; tüccarlar, yolcular ve hayvanları burada dinlenmiştir. Cevap A.",
           {"B": "Bu, kalelerin işlevidir.", "C": "Bu, medreselerin işlevidir.", "D": "Bu, darüşşifaların işlevidir."}, cizim=cz("sahne", "Kervansaray gezisi (V02)")))

G[f"{T}_02"] = vv("V04", bant={0: "Kale", 1: "Çini tabak", 2: "Davul zurna", 3: "Kilim dokumacılığı", 4: "İlimizin mirası"})
S.append(Q("Görselde bir öğrencinin ilindeki miras ögeleriyle ilgili hazırladığı şema verilmiştir.\n\nŞemadaki dallardan hangileri somut olmayan kültürel mirasa örnektir?",
           ["Kale ve çini tabak", "Davul zurna ve kilim dokumacılığı", "Kale ve davul zurna", "Çini tabak ve kilim dokumacılığı"], "B", "orta", "Tip2c", "görselli + sınıflama", "şema", f"gorseller/{T}_02.svg", "a",
           "Müzik gelenekleri ve el sanatı becerileri somut olmayan kültürel mirastır.", "Davul zurna ile yapılan geleneksel müzik ve kilim dokuma becerisi kuşaktan kuşağa aktarılan, somut olmayan miras ögeleridir. Kale ve çini (eşya) ise somut mirastır. Cevap B.",
           {"A": "Kale ve çini somut mirastır.", "C": "Kale somut mirastır.", "D": "Çini tabak somut mirastır."}, cizim=cz("şema", "İlimizin mirası (V04)")))

G[f"{T}_03"] = vv("V06", bant={0: ["Sultanhanı Kervansarayı", "Selçuklular döneminde", "yapıldı."], 1: ["Kütahya çinisi", "lale ve karanfil", "desenleriyle süslenir."], 2: ["Ebru sanatı,", "su üzerine serpilen", "boyalarla yapılır."]}, zemin={0, 1, 2})
S.append(Q("Görselde bir öğrencinin ortak miras ögelerini tanıtmak için hazırladığı üç bölümlü broşür verilmiştir.\n\nBroşürün hangi bölümünde somut olmayan kültürel miras ögesi tanıtılmaktadır?",
           ["1. bölüm", "2. bölüm", "3. bölüm", "Hiçbiri"], "C", "orta", "Tip4b", "görselli + ürün inceleme", "belge", f"gorseller/{T}_03.svg", "b",
           "Ebru gibi sanatlar, kuşaktan kuşağa aktarılan somut olmayan miras ögeleridir.", "1. bölümde kervansaray (yapı), 2. bölümde çini (eşya) tanıtılmıştır; bunlar somut mirastır. 3. bölümdeki ebru sanatı ise somut olmayan mirastır. Cevap C.",
           {"A": "Kervansaray somut mirastır.", "B": "Çini tabak somut mirastır.", "D": "3. bölümde somut olmayan miras vardır."}, cizim=cz("broşür", "Üç bölümlü broşür (V06)")))

G[f"{T}_04"] = vv("V09", bant={0: "Zeynep", 1: "Emre", 2: "Baba", 3: "Anne", 4: "Ece"})
S.append(Q("Görselde öğrencilerin ilindeki miras ögeleriyle ilgili hazırladıkları posterleri okulda velilere tanıttığı bir etkinlik verilmiştir.\n\nÖğrenciler ürünlerini hangi yolla paylaşmaktadır?",
           ["Sergi düzenleyerek", "Gazeteye yazı yazarak", "Radyo programı yaparak", "Mektup göndererek"], "A", "kolay", "Tip4a", "görselli + paylaşma", "resim", f"gorseller/{T}_04.svg", "c",
           "Ürünler sergi, sunum, yayın gibi yollarla paylaşılır.", "Posterler duvara asılmış, veliler gezerek incelemektedir. Bu bir sergidir. Cevap A.",
           {"B": "Görselde gazete yoktur.", "C": "Görselde radyo yoktur.", "D": "Görselde mektup yoktur."}, cizim=cz("sahne", "Okul sergisi (V09)")))

G[f"{T}_05"] = vv("V11", bant={0: "Dede", 1: "Ali", 2: "Ece", 3: "Kerem", 4: ["Bir varmış, bir yokmuş...", "Benim dedem de bu masalı", "bana anlatırdı."]})
S.append(Q("Görselde bir dedenin torunlarına masal anlattığı an verilmiştir.\n\nDedenin balondaki sözlerine göre bu durum aşağıdakilerden hangisine örnektir?",
           ["Somut miras ögesinin onarılmasına", "Bir yapının korunmasına", "Ürünün sergilenmesine", "Somut olmayan mirasın kuşaktan kuşağa aktarılmasına"], "D", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_05.svg", "a",
           "Masallar, sözlü anlatım yoluyla aktarılan somut olmayan miras ögeleridir.", "Dede, kendi dedesinden dinlediği masalı torunlarına anlatmaktadır. Masal somut olmayan bir mirastır ve kuşaktan kuşağa aktarılmaktadır. Cevap D.",
           {"A": "Masal elle tutulur bir eser değildir.", "B": "Görselde yapı yoktur.", "C": "Görselde sergi yoktur."}, cizim=cz("sahne", "Dede masal anlatıyor (V11)")))

G[f"{T}_06"] = vv("V13", bant=V13B)
S.append(Q("Görselde bir öğrencinin miras ögelerini sınıflandırdığı tablo verilmiştir. Tablonun dördüncü satırı, misafirlere çay ikram etme geleneğini göstermektedir ve henüz işaretlenmemiştir.\n\nBu satırın hangi sütuna işaretlenmesi gerektiği ve nedeni aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["Somut kültürel miras", "Çay takımı elle tutulabildiği için"], ["Somut olmayan kültürel miras", "Kuşaktan kuşağa aktarılan bir gelenek olduğu için"], ["Somut kültürel miras", "Her evde bulunduğu için"], ["Somut olmayan kültürel miras", "Yalnızca bayramlarda yapıldığı için"]], "B", "orta", "Tip3f", "görselli + tamamlama + sütunlu", "tablo", f"gorseller/{T}_06.svg", "a",
           "Gelenek ve görenekler somut olmayan kültürel mirastır.", "Satır, çay takımını değil çay ikram etme geleneğini göstermektedir. Gelenek, kuşaktan kuşağa aktarılan somut olmayan mirastır. Cevap B.",
           {"A": "Sınıflandırılan şey eşya değil gelenektir.", "C": "Gelenek somut miras değildir.", "D": "Çay ikramı yalnızca bayramlarda yapılmaz; neden yanlıştır."}, sutun=["Sütun", "Neden"], cizim=cz("tablo", "Sınıflandırma tablosu (V13)")))

G[f"{T}_07"] = vv("V16", isaret=N4)
S.append(Q("Görselde öğrencilerin ortak miras ögelerini tanıtmak için hazırladıkları dört farklı ürün numaralandırılmıştır: broşür (1), sınıf sunumu (2), kalede çekilen tanıtım videosu (3) ve pano sergisi (4).\n\nBaşka bir şehirde yaşayan akrabalarının da ürününü izleyebilmesini isteyen bir öğrenci için en uygun ürün hangisidir?",
           ["1", "2", "3", "4"], "C", "orta", "Tip3h", "görselli + karar", "resim", f"gorseller/{T}_07.svg", "c",
           "Dijital ürünler internet yoluyla uzaktaki kişilerle paylaşılabilir.", "3 numaralı görselde kalede video çekilmektedir. Video internet üzerinden uzaktaki kişilere kolayca ulaştırılabilir. Broşür, sınıf sunumu ve pano sergisi için o mekânda bulunmak gerekir. Cevap C.",
           {"A": "Basılı broşür uzaktaki kişilere kolayca ulaşmaz.", "B": "Sınıf sunumu yalnızca sınıftakilere ulaşır.", "D": "Pano sergisi okula gelenlere ulaşır."}, cizim=cz("2×2", "Ürün türleri (V16)")))

G[f"{T}_08"] = daire_grafik("Öğrencilerin seçtiği ürün türleri (24 öğrenci)", ["Broşür: 10", "Sunum: 6", "Maket: 4", "Video: 4"], [10, 6, 4, 4])
S.append(Q("Grafikte bir okuldaki 24 öğrencinin ortak miras ögelerini tanıtmak için seçtiği ürün türleri verilmiştir.\n\nGrafiğe göre maket ve video hazırlayan öğrencilerin toplamı, sunum hazırlayan öğrencilerden kaç fazladır?",
           ["0", "2", "4", "6"], "B", "orta", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_08.svg", "b",
           "Grafikteki değerler toplanıp karşılaştırılır.", "Maket (4) ve video (4) toplam 8 öğrencidir. Sunum hazırlayan 6 öğrencidir. 8 − 6 = 2. Cevap B.",
           {"A": "Toplam alınmadan maket ile video karşılaştırılmıştır.", "C": "Bu, maket seçenlerin sayısıdır.", "D": "Bu, sunum seçenlerin sayısıdır."}, cizim=cz("daire grafiği", "10-6-4-4", "kod (svg)")))

G[f"{T}_09"] = akis([("1", "Miras ögesini seç."), ("2", "Bilgi topla."), ("3", "Ürünü hazırla."), ("4", "Ürünü paylaş.")])
S.append(Q("Görselde ortak miras ögesini tanıtan bir ürün hazırlamanın adımları verilmiştir.\n\nBir öğrencinin 3. adımda yapacağı çalışma aşağıdakilerden hangisi olabilir?",
           ["Topladığı bilgilerle tarihî köprüyü tanıtan bir afiş tasarlamak", "İlindeki miras ögelerinden tarihî köprüyü seçmek", "Afişini okul panosuna asıp arkadaşlarına anlatmak", "Köprüyle ilgili bilgileri belediyenin sitesinden okumak"], "A", "kolay", "Tip3i", "görselli + aşama", "şema", f"gorseller/{T}_09.svg", "b",
           "Ürün hazırlama: öge seçme, bilgi toplama, ürünü hazırlama ve paylaşma.", "3. adım ürünü hazırlamaktır. Afiş tasarlamak bu adıma örnektir. Diğerleri sırasıyla 1., 4. ve 2. adımlardır. Cevap A.",
           {"B": "Bu, 1. adımdır.", "C": "Bu, 4. adımdır.", "D": "Bu, 2. adımdır."}, cizim=cz("akış", "Ürün hazırlama adımları", "kod (svg)")))

S.append(Q("Bir öğrenci, Türkiye'deki bazı kültürel miras ögelerini aşağıdaki gibi listelemiştir:\n\nI. Âşıklık geleneği\nII. Ani Ören Yeri\nIII. Nevruz kutlamaları\n\nBu ögelerden hangileri somut olmayan kültürel mirasa örnektir?",
           ["Yalnız I", "Yalnız II", "I ve III", "II ve III"], "C", "orta", "Tip1", "öncüllü + sınıflama", "metin", None, "a",
           "Gelenekler ve kutlamalar somut olmayan, ören yerleri somut kültürel mirastır.", "Âşıklık geleneği (I) ve Nevruz kutlamaları (III) somut olmayan mirastır. Ani Ören Yeri (II) ise kalıntıları görülebilen somut bir mirastır. Cevap C.",
           {"A": "III de somut olmayan mirastır.", "B": "Ani Ören Yeri somut mirastır.", "D": "Ani Ören Yeri somut mirastır."}))

S.append(Q("Öğrenciler, mahallelerindeki tarihî bir çeşmeyi incelemiş ve ortak mirasın önemiyle ilgili çıkarımlar yapmıştır.\n\nAşağıdakilerden hangisi ortak mirasın önemiyle ilgili yapılmış bir çıkarımdır?",
           ["Tarihî çeşme, mahallenin girişindeki küçük meydanın tam ortasında bulunmaktadır.", "Tarihî çeşme, geçmişte insanların nasıl yaşadığını anlamamızı ve mahalleye bağlılığımızı sağlar.", "Tarihî çeşmenin üzerindeki kitabede çeşmenin yapılış tarihine ait eski bir yazı bulunmaktadır.", "Tarihî çeşmenin taşları gri ve beyaz renkli mermerden özenle oyularak yapılmıştır."], "B", "orta", "Tip3c", "uzun şıklı + çıkarım", "metin", None, "a",
           "Çıkarım, gözlenen bilgilerden yola çıkarak varılan yargıdır.", "Çeşmenin geçmişi anlamamızı ve mahalleye bağlılığımızı sağladığını söylemek, ortak mirasın önemine dair bir çıkarımdır. Diğer seçenekler çeşmeyi betimleyen gözlemlerdir. Cevap B.",
           {"A": "Bu, konumla ilgili bir gözlemdir.", "C": "Bu, kitabeyle ilgili bir gözlemdir.", "D": "Bu, malzemeyle ilgili bir gözlemdir."}))

S.append(Q("Bir öğrenci, ilindeki tarihî kaleyi tanıtan bir sunum hazırlamış ve sunumu okul internet sitesinde paylaşacaktır.\n\nÖğrencinin ürününü paylaşırken aşağıdakilerden hangisini yapması YANLIŞ olur?",
           ["Sunumda kullandığı bilgilerin kaynaklarını yazmak", "Sunumda kalenin önemini anlaşılır bir dille anlatmak", "Sunumu paylaşmadan önce öğretmenine göstermek", "Başkasına ait fotoğrafları izin almadan ve kaynak göstermeden kullanmak"], "D", "kolay", "Tip3g", "olumsuz + bağlam", "metin", None, "c",
           "Başkalarının emeği kaynak gösterilerek ve izin alınarak kullanılır.", "Başkasına ait fotoğrafları izin almadan kullanmak emeğe saygısızlıktır. Diğer davranışlar ürünü doğru ve güvenilir biçimde paylaşmayı sağlar. Cevap D.",
           {"A": "Kaynak yazmak doğrudur.", "B": "Anlaşılır anlatım doğrudur.", "C": "Öğretmene göstermek doğrudur."}, kok_tipi="olumsuz"))

S.append(Q("Ebru sanatı, 2014 yılında UNESCO tarafından İnsanlığın Somut Olmayan Kültürel Mirası listesine alınmıştır. Bugün dünyanın birçok ülkesinde ebru sanatını öğrenmek isteyenler için kurslar açılmaktadır.\n\nBu bilgilerden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Ebru sanatı, korunması gereken ve dünyanın ilgisini çeken ortak bir mirastır.", "Ebru sanatı yalnızca bir şehirde yapılabilir.", "Ebru sanatı somut kültürel mirastır.", "Ebru sanatı artık hiç uygulanmamaktadır."], "A", "orta", "Tip3j", "bağlam + sonuç çıkarma", "metin", None, "a",
           "Ortak miras ögeleri korunarak gelecek kuşaklara ve tüm insanlığa aktarılır.", "Ebru'nun UNESCO listesine alınması ve birçok ülkede öğretilmesi, korunması gereken ve dünyanın ilgisini çeken bir miras olduğunu gösterir. Cevap A.",
           {"B": "Birçok ülkede kurs açılmaktadır.", "C": "Ebru somut olmayan mirastır.", "D": "Ebru bugün de öğretilmektedir."}))

G[f"{T}_14"] = balonlar([("Ayşe", "Afişimi okulun giriş panosuna asacağım.", dict(kiz=True)), ("Yusuf", "Videomuzu okulun internet sitesinde yayımlayacağız.", dict(kiz=False)), ("Kerem", "Maketimi kimseye göstermeden odamda saklayacağım.", dict(kiz=False))])
S.append(Q("Görselde ortak miras ögeleriyle ilgili ürün hazırlayan üç öğrencinin ürünleriyle ilgili düşünceleri verilmiştir.\n\nHangi öğrenci oluşturduğu ürünü paylaşmamaktadır?",
           ["Ayşe", "Yusuf", "Kerem", "Ayşe ve Yusuf"], "C", "kolay", "Tip4d", "görselli + değerlendirme", "konuşma", f"gorseller/{T}_14.svg", "c",
           "Ürünün amacı, ortak mirasın önemini başkalarına anlatmaktır.", "Kerem maketini kimseye göstermeden saklayacaktır; ürününü paylaşmamaktadır. Ayşe afişini panoda, Yusuf videosunu internet sitesinde paylaşacaktır. Cevap C.",
           {"A": "Ayşe afişini panoda paylaşacaktır.", "B": "Yusuf videosunu internette paylaşacaktır.", "D": "İkisi de ürününü paylaşmaktadır."}, cizim=cz("konuşma balonları", "Üç öğrenci", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
