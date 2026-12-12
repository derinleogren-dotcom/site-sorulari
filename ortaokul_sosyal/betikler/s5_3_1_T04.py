from s5_3_1_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vv("V02", bant={0: "Öğretmen", 1: "Elif", 2: "Ali", 3: "Defne"})
S.append(Q("Görselde öğrencilerin öğretmenleriyle birlikte ilindeki tarihî kervansarayı gezdiği an verilmiştir. Öğretmen, gezinin sonunda öğrencilerden kervansarayın önemini başkalarına anlatan bir ürün hazırlamalarını istemiştir.\n\nAşağıdakilerden hangisi bu amaca en uygun üründür?",
           ["Kervansarayın önünde arkadaşlarla birlikte çekilen bir hatıra fotoğrafı", "Gezi sırasında yenen yemeklerin ve içeceklerin listesi", "Gezi gününe ait sıcaklık ve hava durumu kaydı", "Kervansarayın maketi ve önemini anlatan tanıtım kartı"], "D", "kolay", "Tip3k", "görselli + ürün seçimi", "resim", f"gorseller/{T}_01.svg", "b",
           "Ürün, miras ögesinin önemini başkalarına anlatmalıdır.", "Maket ve tanıtım kartı, kervansarayı ve önemini başkalarına anlatır. Hatıra fotoğrafı, yemek listesi ve hava durumu kervansarayın önemini anlatmaz. Cevap D.",
           {"A": "Hatıra fotoğrafı tek başına önemi anlatmaz.", "B": "Yemek listesi mirasla ilgili değildir.", "C": "Hava durumu mirasla ilgili değildir."}, cizim=cz("sahne", "Kervansaray gezisi (V02)")))

G[f"{T}_02"] = vv("V03", isaret=N8, bant=V03B)
S.append(Q("Görselde bazı kültürel miras ögeleri numaralandırılmıştır.\n\nBu ögelerden somut kültürel miras olan yapılar hangi numaralarla gösterilmiştir?",
           ["1, 3, 7", "1, 5, 7", "2, 3, 6", "3, 4, 8"], "A", "orta", "Tip2b", "görselli + sınıflama", "resim", f"gorseller/{T}_02.svg", "a",
           "Kervansaray, kale ve cami gibi tarihî yapılar somut kültürel mirastır.", "Kervansaray (1), kale (3) ve cami (7) yapıdır ve somut kültürel mirastır. Çini tabak (5) somut mirastır ama bir yapı değil eşyadır. 2, 4, 6 ve 8 somut olmayan mirastır. Cevap A.",
           {"B": "Çini tabak yapı değildir.", "C": "2 ve 6 somut olmayan mirastır.", "D": "4 ve 8 somut olmayan mirastır."}, cizim=cz("sınıflandırma", "8 miras ögesi (V03)")))

G[f"{T}_03"] = vv("V05", bant={0: "Önce", 1: "Sonra"})
S.append(Q("Görselde tarihî bir kalenin onarım sırasındaki ve onarımdan sonraki durumu verilmiştir.\n\nİkinci görselde kalenin ziyaretçilerle dolu olması aşağıdakilerden hangisini gösterir?",
           ["Kalenin artık hiçbir amaçla kullanılmadığını ve terk edildiğini", "Kalenin bakımsız kaldığını ve yıkılmak üzere olduğunu", "Korunan mirasın insanlarca tanınmaya ve ziyaret edilmeye devam ettiğini", "Kalede yeni ve büyük onarım çalışmalarına başlandığını"], "C", "orta", "Tip4d", "görselli + çıkarım", "resim", f"gorseller/{T}_03.svg", "a",
           "Korunan miras ögeleri gelecek kuşaklarca tanınmaya devam eder.", "Onarılan kale ziyaretçilere açılmış, farklı yaşlardan insanlar kaleyi gezmektedir. Bu, korunan mirasın yaşamaya ve tanınmaya devam ettiğini gösterir. Cevap C.",
           {"A": "Ziyaretçiler kaleyi gezmektedir.", "B": "Kale onarılmıştır.", "D": "İkinci görselde iskele yoktur."}, cizim=cz("önce/sonra", "Kale restorasyonu (V05)")))

G[f"{T}_04"] = vv("V08", bant={0: "= 2 öğrenci"})
S.append(Q("Resimli grafikte bir sınıftaki öğrencilerin ortak miras projesinde tanıttıkları ögeler verilmiştir. Grafikte bir simge 2 öğrenciyi göstermektedir.\n\nGrafiğe göre kervansarayı tanıtan öğrenci sayısı, kaleyi tanıtan öğrenci sayısından kaç fazladır?",
           ["2", "4", "6", "8"], "B", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_04.svg", "b",
           "Resimli grafikte simge sayısı, anahtardaki değerle çarpılır.", "Kervansaray 6 simge (12 öğrenci), kale 4 simge (8 öğrenci). 12 − 8 = 4. Cevap B.",
           {"A": "Bu, simge sayıları arasındaki farktır.", "C": "Hesaplama hatalıdır.", "D": "Bu, kaleyi tanıtanların sayısıdır."}, cizim=cz("resimli grafik", "Tanıtılan miras ögeleri (V08)")))

G[f"{T}_05"] = vv("V10", isaret=N4)
S.append(Q("Haritada dört ilimiz raptiyelerle gösterilmiştir. Bu iller Kütahya, Uşak, Aksaray ve İstanbul'dur. Haritanın altında bu illerle özdeşleşmiş miras ögeleri numaralandırılmıştır.\n\nKütahya ve Uşak ile özdeşleşen ögeler sırasıyla hangi numaralarla gösterilmiştir?",
           ["3 ve 4", "1 ve 3", "2 ve 4", "1 ve 2"], "D", "orta", "Tip2a", "görselli + eşleştirme", "harita", f"gorseller/{T}_05.svg", "a",
           "Kütahya çinisiyle, Uşak halısıyla tanınır.", "Kütahya çinisiyle (1), Uşak halı ve kilim dokumacılığıyla (2) tanınır. Cevap D.",
           {"A": "3 kervansaray (Aksaray), 4 ebru (İstanbul) ile ilgilidir.", "B": "3 kervansaraydır.", "C": "4 ebrudur."}, cizim=cz("harita", "İller ve miras ögeleri (V10)")))

G[f"{T}_06"] = vv("V12", isaret=N4)
S.append(Q("Görselde öğrencilerin tarihî bir kaleyi ziyaret ederken yaptıkları davranışlar numaralandırılmıştır.\n\n3 numaralı görseldeki davranışın ortak miras açısından en önemli katkısı aşağıdakilerden hangisidir?",
           ["Kalenin tarihini ve önemini öğrenmeyi sağlar.", "Kalenin duvarlarını onarır.", "Kalenin çevresini temizler.", "Kaleye yeni bölümler eklenmesini sağlar."], "A", "kolay", "Tip3e", "görselli + neden", "resim", f"gorseller/{T}_06.svg", "a",
           "Mirası tanımak, onu korumanın ilk adımıdır.", "3 numaralı görselde öğrenci, rehber öğretmeni dinlemektedir. Bu davranış kalenin tarihini ve önemini öğrenmeyi sağlar. Cevap A.",
           {"B": "Onarım uzmanlarca yapılır.", "C": "Temizlik 1 numaralı görseldedir.", "D": "Tarihî yapılara yeni bölüm eklenmez."}, cizim=cz("2×2", "Kale ziyaretinde davranışlar (V12)")))

G[f"{T}_07"] = vv("V15", bant={0: "Defne", 1: "Ali", 2: "Elif", 3: "Can"})
S.append(Q("Görselde Defne, ilindeki kervansarayı tanıtan sunumunu yapmaktadır. Sunumun sonunda arkadaşlarına \"Kervansaray hakkında neler öğrendiniz?\" diye sormuştur.\n\nDefne'nin bu soruyu sormasının amacı aşağıdakilerden hangisidir?",
           ["Sunumu uzatmak", "Ürününün arkadaşlarınca anlaşılıp anlaşılmadığını görmek", "Arkadaşlarına not vermek", "Sunumu başka bir konuya getirmek"], "B", "orta", "Tip3b", "görselli + amaç", "resim", f"gorseller/{T}_07.svg", "c",
           "Ürünü paylaşan kişi, ürününün etkisini geri bildirimle öğrenebilir.", "Defne arkadaşlarının ne öğrendiğini sorarak sunumunun anlaşılıp anlaşılmadığını görmek istemektedir. Cevap B.",
           {"A": "Soru, sunumu uzatmak için sorulmamıştır.", "C": "Defne öğretmen değildir; not vermez.", "D": "Soru aynı konuyla ilgilidir."}, cizim=cz("sahne", "Sınıfta sunum (V15)")))

G[f"{T}_08"] = tablo_svg(["Öğrenci ve ürün", "Bilgiler doğru mu?", "Kaynak var mı?", "Görsel var mı?"], [["Ece · Afiş", "Evet", "Evet", "Evet"], ["Ali · Broşür", "Evet", "Hayır", "Evet"], ["Can · Sunum", "Evet", "Evet", "Hayır"]], genis=[300, 240, 230, 230], ust="Ürün değerlendirme tablosu")
S.append(Q("Tabloda öğretmenin üç öğrencinin ortak miras ürünlerini değerlendirdiği sonuçlar verilmiştir.\n\nTabloya göre ürününe kaynak eklemesi gereken öğrenci ve ürünü aşağıdakilerden hangisidir?",
           ["Ece · Afiş", "Can · Sunum", "Ali · Broşür", "Ali · Broşür ve Can · Sunum"], "C", "kolay", "Tip5d", "tablolu + değerlendirme", "tablo", f"gorseller/{T}_08.svg", "b",
           "Ürünlerde kullanılan bilgilerin kaynağı belirtilir.", "\"Kaynak var mı?\" sütununda yalnızca Ali'nin broşürü \"Hayır\" almıştır. Can'ın sunumunda eksik olan görseldir. Cevap C.",
           {"A": "Ece'nin ürünü tüm ölçütleri karşılar.", "B": "Can'ın eksiği görseldir.", "D": "Can'ın sunumunda kaynak vardır."}, cizim=cz("tablo", "Ürün değerlendirme", "kod (svg)")))

G[f"{T}_09"] = sutun_grafik("Miras atölyelerine katılan kişi sayısı", ["Ebru", "Hat", "Çini", "Halı dokuma"], [18, 12, 15, 10], eksen="Katılımcı sayısı", ymax=20, adim=2)
S.append(Q("Bir belediye, somut olmayan kültürel mirası yaşatmak için geleneksel sanat atölyeleri açmıştır. Grafikte atölyelere katılan kişi sayıları verilmiştir.\n\nGrafiğe göre katılımcı sayıları toplamı 27 olan iki atölye aşağıdakilerden hangisidir?",
           ["Hat ve çini", "Ebru ve halı dokuma", "Ebru ve hat", "Çini ve halı dokuma"], "A", "orta", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_09.svg", "b",
           "Grafikteki değerler okunup toplanır.", "Hat (12) + çini (15) = 27. Ebru + halı = 28, ebru + hat = 30, çini + halı = 25. Cevap A.",
           {"B": "18 + 10 = 28.", "C": "18 + 12 = 30.", "D": "15 + 10 = 25."}, cizim=cz("sütun grafiği", "18-12-15-10", "kod (svg)")))

G[f"{T}_10"] = karsilastir(("Elif'in ürün planı", ["Konu: Ebru sanatı", "Ürün: Video", "Paylaşım: Okul internet sitesi", "Kaynak: Ebru ustasıyla görüşme"]), ("Yusuf'un ürün planı", ["Konu: Tarihî köprü", "Ürün: Afiş", "Paylaşım: Belirlenmedi", "Kaynak: Belediyenin sitesi"]))
S.append(Q("Görselde Elif ve Yusuf'un ortak miras ögelerini tanıtmak için hazırladıkları ürün planları verilmiştir.\n\nYusuf'un planını tamamlamak için öncelikle neye karar vermesi gerekir?",
           ["Ürünün konusuna", "Ürünün türüne", "Bilgilerin kaynağına", "Ürününü nerede ve kimlerle paylaşacağına"], "D", "orta", "Tip3d", "görselli + karşılaştırma", "şema", f"gorseller/{T}_10.svg", "c",
           "Bir ürün planında konu, ürün türü, kaynak ve paylaşım yolu yer alır.", "Yusuf'un planında paylaşım satırında \"Belirlenmedi\" yazmaktadır. Yusuf, ürününü nerede ve kimlerle paylaşacağına karar vermelidir. Cevap D.",
           {"A": "Konu belirlenmiştir: tarihî köprü.", "B": "Ürün türü belirlenmiştir: afiş.", "C": "Kaynak belirlenmiştir: belediyenin sitesi."}, cizim=cz("karşılaştırma", "İki ürün planı", "kod (svg)")))

S.append(Q("Bir öğrenci, Türkiye'deki bazı kültürel miras ögelerini aşağıdaki gibi listelemiştir:\n\nI. Sümela Manastırı\nII. Karagöz gölge oyunu\nIII. Safranbolu evleri\n\nBu ögelerden hangileri somut kültürel mirasa örnektir?",
           ["Yalnız I", "I ve III", "II ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + sınıflama", "metin", None, "a",
           "Elle tutulup gözle görülebilen yapılar somut kültürel mirastır.", "Sümela Manastırı (I) ve Safranbolu evleri (III) yapıdır; somut mirastır. Karagöz (II) bir gösteri geleneğidir; somut olmayan mirastır. Cevap B.",
           {"A": "III de somut mirastır.", "C": "Karagöz somut olmayan mirastır.", "D": "Karagöz somut olmayan mirastır."}))

S.append(Q("Öğrenciler, ortak miras ögeleriyle ilgili oluşturdukları ürünleri başkalarıyla paylaşmaktadır.\n\nAşağıdakilerden hangisi oluşturulan ürünü paylaşmaya örnektir?",
           ["Kale maketini yaparken kullanacağı kartonları ve yapıştırıcıyı kırtasiyeden satın almak", "Kale hakkında bilgi toplamak için belediyenin internet sitesindeki tanıtım yazılarını dikkatle okuyup not almak", "Hazırladığı kale maketini okulun giriş holündeki sergi alanında herkesin görebileceği yere koymak", "Kalenin hangi yüzyılda ve kim tarafından yapıldığını öğrenmek için kütüphanedeki kitaplara bakmak"], "C", "orta", "Tip3c", "uzun şıklı + bağlam", "metin", None, "c",
           "Ürünü paylaşmak, onu başkalarının görebileceği ve öğrenebileceği bir ortama sunmaktır.", "Maketi herkesin görebileceği sergi alanına koymak ürünü paylaşmaktır. Malzeme almak ürün oluşturma hazırlığıdır; site ve kitap okumak bilgi toplamaktır. Cevap C.",
           {"A": "Bu, ürün oluşturma hazırlığıdır.", "B": "Bu, bilgi toplamadır.", "D": "Bu, bilgi toplamadır."}))

S.append(Q("Türk kahvesi kültürü ve geleneği 2013 yılında UNESCO tarafından İnsanlığın Somut Olmayan Kültürel Mirası listesine alınmıştır. Misafire kahve ikram etmek, kahve eşliğinde sohbet etmek bu geleneğin parçalarıdır.\n\nBu bilgilerden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Günlük yaşamdaki gelenek ve alışkanlıklar da kültürel miras olabilir.", "Kültürel miras yalnızca tarihî yapılardan oluşur.", "Kahve fincanları somut olmayan kültürel mirastır.", "Bu gelenek yalnızca müzelerde yaşatılır."], "A", "orta", "Tip3j", "bağlam + sonuç çıkarma", "metin", None, "a",
           "İkram, sohbet gibi günlük yaşama ait gelenekler de somut olmayan kültürel mirastır.", "Kahve ikram etme ve kahve eşliğinde sohbet günlük yaşama ait geleneklerdir ve UNESCO listesindedir. Bu, günlük alışkanlıkların da kültürel miras olabileceğini gösterir. Cevap A.",
           {"B": "Gelenekler de kültürel mirastır.", "C": "Fincan bir eşyadır; somut mirastır.", "D": "Gelenek günlük yaşamda yaşatılır."}))

S.append(Q("Bir öğretmen, öğrencilerinden ortak miras ögelerini tanıtan etkili ürünler hazırlamalarını istemiştir.\n\nAşağıdakilerden hangisi bir ürünün etkili olması için gerekli DEĞİLDİR?",
           ["Ürünün doğru bilgiler içermesi", "Ürünün anlaşılır bir dille hazırlanması", "Ürünün miras ögesinin önemini anlatması", "Ürünün en pahalı malzemelerle hazırlanması"], "D", "kolay", "Tip3g", "olumsuz + bağlam", "metin", None, "b",
           "Ürünün etkisi içeriğine bağlıdır, malzemenin pahalı olmasına bağlı değildir.", "Doğru bilgi, anlaşılır dil ve mirasın önemini anlatmak ürünü etkili kılar. Pahalı malzeme kullanmak gerekli değildir. Cevap D.",
           {"A": "Doğru bilgi gereklidir.", "B": "Anlaşılır dil gereklidir.", "C": "Önemi anlatmak ürünün amacıdır."}, kok_tipi="olumsuz"))

yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
