from s5_3_1_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = vv("V04", bant={0: "Kale", 1: "Çini", 2: "Davul zurna", 3: "Kilim dokumacılığı", 4: "İlimizin mirası"})
S.append(Q("Görselde bir öğrencinin ilindeki miras ögeleriyle ilgili hazırladığı şema verilmiştir. Öğrenci şemasına \"Tarihî taş köprü\" ögesini de eklemek istemektedir.\n\nTarihî taş köprü, kültürel miras türü bakımından şemadaki hangi ögeyle aynı gruptadır?",
           ["Kale", "Davul zurna", "Kilim dokumacılığı", "Hiçbiri"], "A", "kolay", "Tip3f", "görselli + sınıflama", "şema", f"gorseller/{T}_01.svg", "a",
           "Tarihî yapılar somut kültürel mirastır.", "Taş köprü elle tutulup gözle görülebilen bir yapıdır; somut kültürel mirastır. Şemada aynı gruptaki yapı kaledir. Davul zurna ve kilim dokumacılığı somut olmayan mirastır. Cevap A.",
           {"B": "Davul zurna müziği somut olmayan mirastır.", "C": "Kilim dokuma becerisi somut olmayan mirastır.", "D": "Kale ile aynı gruptadır."}, cizim=cz("şema", "İlimizin mirası (V04)")))

G[f"{T}_02"] = vv("V06")
S.append(Q("Görselde bir öğrencinin kervansaray, çini ve ebruyu tanıtmak için hazırladığı broşürün taslağı verilmiştir. Satırlar henüz boştur.\n\nBroşürün ortak mirasın önemini açıklayan bir ürün olması için satırlara öncelikle ne yazılmalıdır?",
           ["Öğrencinin en sevdiği renkler ve bu renkleri neden sevdiği", "Broşürün hangi matbaada ve kaç liraya basıldığı", "Her ögenin geçmişimiz ve kimliğimiz için neden önemli olduğu", "Broşürü hazırlarken yardım eden sınıf arkadaşlarının adları"], "C", "orta", "Tip4b", "görselli + ürün oluşturma", "belge", f"gorseller/{T}_02.svg", "b",
           "Ürün, yapılan çıkarımlara dayanarak ortak mirasın önemini açıklamalıdır.", "Broşürün amacı miras ögelerinin önemini anlatmaktır. Bu nedenle satırlara her ögenin geçmişimiz ve kimliğimiz için neden önemli olduğu yazılmalıdır. Cevap C.",
           {"A": "Renk tercihi ortak mirasın önemini açıklamaz.", "B": "Basım ücreti ürünün amacıyla ilgili değildir.", "D": "Arkadaş adları mirası tanıtmaz."}, cizim=cz("broşür", "Boş broşür taslağı (V06)")))

G[f"{T}_03"] = vv("V09", bant={0: "Zeynep", 1: "Emre", 2: "Baba", 3: "Anne", 4: "Ece"})
S.append(Q("Görselde öğrencilerin ilindeki miras ögelerini tanıtan posterlerini velilere sunduğu bir okul sergisi verilmiştir.\n\nSergiye velilerin de katılması, ürünü paylaşma açısından hangi yararı sağlar?",
           ["Posterlerin daha çabuk ve az malzemeyle hazırlanmasını", "Ortak mirasın öneminin okul dışındaki kişilere de ulaşmasını", "Sergi salonunun daha temiz ve düzenli olmasını", "Öğrencilerin okulda geçirdiği ders saatinin uzamasını"], "B", "kolay", "Tip3e", "görselli + yarar", "resim", f"gorseller/{T}_03.svg", "c",
           "Ürün ne kadar çok kişiyle paylaşılırsa ortak miras o kadar çok kişiye tanıtılır.", "Veliler okul dışından gelen ziyaretçilerdir. Sergiyi gezmeleri, ortak mirasın öneminin daha geniş bir kesime ulaşmasını sağlar. Cevap B.",
           {"A": "Posterler zaten hazırlanmıştır.", "C": "Temizlik paylaşımla ilgili değildir.", "D": "Ders süresiyle ilgili değildir."}, cizim=cz("sahne", "Okul sergisi (V09)")))

G[f"{T}_04"] = vv("V11", bant={0: "Dede", 1: "Ali", 2: "Ece", 3: "Kerem", 4: ["Bu türküyü bana", "annem söylerdi.", "Şimdi siz de öğrenin."]})
S.append(Q("Görselde bir dedenin torunlarına türkü öğrettiği an verilmiştir.\n\nDedenin balondaki sözüne göre türküler gibi ögeler nasıl yaşatılmaktadır?",
           ["Müzelerde vitrinlerde saklanarak", "Yalnızca kitaplara yazılarak", "Tarihî yapılarda onarım yapılarak", "Kuşaktan kuşağa sözlü olarak aktarılarak"], "D", "orta", "Tip4c", "görselli + aktarım", "resim", f"gorseller/{T}_04.svg", "a",
           "Türkü, masal, ninni gibi ögeler sözlü aktarımla yaşar.", "Dede, annesinden öğrendiği türküyü torunlarına öğretmektedir. Türkü kuşaktan kuşağa sözlü olarak aktarılmaktadır. Cevap D.",
           {"A": "Türkü bir eşya değildir.", "B": "Dede türküyü sözlü olarak öğrenmiştir.", "C": "Türkü bir yapı değildir."}, cizim=cz("sahne", "Dede türkü öğretiyor (V11)")))

G[f"{T}_05"] = vv("V13", bant=V13B)
S.append(Q("Görselde bir öğrencinin miras ögelerini sınıflandırdığı tablo verilmiştir. Dördüncü satır henüz işaretlenmemiştir.\n\nTablodaki işaretlere göre aşağıdakilerden hangisi doğrudur?",
           ["Tabloda iki somut, üç somut olmayan öge işaretlenmiştir.", "Kale somut olmayan miras olarak işaretlenmiştir.", "Tabloda üç somut, iki somut olmayan öge işaretlenmiştir.", "Ebru somut miras olarak işaretlenmiştir."], "C", "orta", "Tip5d", "görselli + tablo okuma", "tablo", f"gorseller/{T}_05.svg", "a",
           "Tablolar bilgileri düzenli ve karşılaştırılabilir biçimde gösterir.", "Somut sütununda kale, çini tabak ve kervansaray (3); somut olmayan sütununda davul zurna ve ebru (2) işaretlenmiştir. Cevap C.",
           {"A": "Sayılar ters verilmiştir.", "B": "Kale somut sütunundadır.", "D": "Ebru somut olmayan sütunundadır."}, cizim=cz("tablo", "Sınıflandırma tablosu (V13)")))

G[f"{T}_06"] = vv("V16", isaret=N4)
S.append(Q("Görselde öğrencilerin ortak miras ögelerini tanıtmak için hazırladıkları dört farklı ürün numaralandırılmıştır.\n\nHangi ürün, hazırlayan öğrencinin arkadaşlarının karşısında konuşarak sunmasını gerektirir?",
           ["1", "2", "3", "4"], "B", "kolay", "Tip3k", "görselli + ürün türü", "resim", f"gorseller/{T}_06.svg", "c",
           "Sunum, ürünün dinleyicilere sözlü olarak anlatılmasıdır.", "2 numaralı görselde Zeynep, ekrandaki kale görselini arkadaşlarına anlatmaktadır; bu bir sunumdur. Broşür okunur, video izlenir, pano sergisi gezilir. Cevap B.",
           {"A": "Broşür okunarak incelenir.", "C": "Video izlenir; sunanın orada olması gerekmez.", "D": "Pano sergisi gezilerek incelenir."}, cizim=cz("2×2", "Ürün türleri (V16)")))

G[f"{T}_07"] = vv("V17", bant={0: "Dede", 1: "Nine", 2: "Ali", 3: "Zeynep"})
S.append(Q("Görselde bayramda büyüklerini ziyaret eden Ali ile Zeynep verilmiştir.\n\nGörseldeki bayramlaşma geleneğinin kültürel miras türü ve bunun nedeni aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["Somut olmayan kültürel miras", "Kuşaktan kuşağa aktarılan bir gelenek olduğu için"], ["Somut kültürel miras", "Bayram şekeri elle tutulabildiği için"], ["Somut kültürel miras", "Evde yapıldığı için"], ["Somut olmayan kültürel miras", "Yalnızca büyükler tarafından yapıldığı için"]], "A", "orta", "Tip2c", "görselli + sınıflama + sütunlu", "resim", f"gorseller/{T}_07.svg", "a",
           "Gelenekler somut olmayan kültürel mirastır.", "Bayramlaşma, nesilden nesile aktarılan bir gelenektir; somut olmayan kültürel mirastır. Şekerin elle tutulması geleneğin türünü değiştirmez. Cevap A.",
           {"B": "Sınıflandırılan şey şeker değil gelenektir.", "C": "Gelenekler somut miras değildir.", "D": "Bayramlaşmaya çocuklar da katılır."}, sutun=["Miras türü", "Neden"], cizim=cz("sahne", "Bayram ziyareti (V17)")))

G[f"{T}_08"] = sutun_grafik("Bir kalenin yıllık ziyaretçi sayısı (bin kişi)", ["2022", "2023", "2024", "2025"], [30, 36, 45, 60], eksen="Ziyaretçi (bin)", ymax=70, adim=10)
S.append(Q("Bir ilde öğrenciler 2024 yılından itibaren ildeki tarihî kaleyi tanıtan videolar hazırlayıp internette paylaşmaya başlamıştır. Grafikte kalenin yıllık ziyaretçi sayıları verilmiştir.\n\nGrafiğe göre 2023'ten 2025'e kadar ziyaretçi sayısı kaç bin kişi artmıştır?",
           ["6", "9", "15", "24"], "D", "orta", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_08.svg", "c",
           "Ürünlerin paylaşılması, miras ögesine olan ilgiyi artırabilir.", "2023'te 36 bin, 2025'te 60 bin ziyaretçi vardır. 60 − 36 = 24 bin. Cevap D.",
           {"A": "Bu, 2022-2023 artışıdır.", "B": "Bu, 2023-2024 artışıdır.", "C": "Bu, 2024-2025 artışıdır."}, cizim=cz("sütun grafiği", "30-36-45-60", "kod (svg)")))

G[f"{T}_09"] = tablo_svg(["Ürün", "Paylaşıldığı yer", "Ulaştığı kişi"], [["Afiş", "Okul panosu", "200"], ["Video", "Okulun internet sitesi", "1500"], ["Broşür", "Muhtarlık", "350"], ["Sunum", "Sınıf", "30"]], genis=[250, 450, 300], ust="5-A sınıfının ürünleri")
S.append(Q("Tabloda 5-A sınıfının ortak miras ürünlerinin paylaşıldığı yerler ve ulaştığı kişi sayıları verilmiştir.\n\nTabloya göre en çok ve en az kişiye ulaşan ürünler aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["Broşür", "Afiş"], ["Video", "Afiş"], ["Video", "Sunum"], ["Afiş", "Sunum"]], "C", "kolay", "Tip5b", "tablolu + karşılaştırma + sütunlu", "tablo", f"gorseller/{T}_09.svg", "c",
           "Paylaşım yeri, ürünün ulaşacağı kişi sayısını etkiler.", "En çok kişiye video (1500), en az kişiye sunum (30) ulaşmıştır. Cevap C.",
           {"A": "Broşür en çok kişiye ulaşmamıştır.", "B": "Afiş en az kişiye ulaşmamıştır.", "D": "Afiş en çok kişiye ulaşmamıştır."}, sutun=["En çok", "En az"], cizim=cz("tablo", "Ürün paylaşımı", "kod (svg)")))

G[f"{T}_10"] = balonlar([("Elif", "Kale, atalarımızın şehri nasıl koruduğunu gösteriyor.", dict(kiz=True)), ("Can", "Kale çok büyük ve taştan yapılmış.", dict(kiz=False)), ("Defne", "Kale, şehrimizin geçmişini hatırlatarak bizi birbirimize bağlıyor.", dict(kiz=True))])
S.append(Q("Görselde ilindeki tarihî kaleyi gezen üç öğrencinin kaleyle ilgili söyledikleri verilmiştir.\n\nHangi öğrencilerin sözleri ortak mirasın önemiyle ilgili bir çıkarımdır?",
           ["Elif ve Defne", "Yalnız Can", "Can ve Defne", "Elif, Can ve Defne"], "A", "orta", "Tip3b", "görselli + çıkarım", "konuşma", f"gorseller/{T}_10.svg", "a",
           "Çıkarım, gözlemden yola çıkılarak varılan yargıdır; betimleme çıkarım değildir.", "Elif ve Defne, kalenin geçmişi gösterdiği ve insanları birbirine bağladığı yargısına varmıştır; bunlar önemle ilgili çıkarımlardır. Can ise yalnızca kalenin görünüşünü betimlemiştir. Cevap A.",
           {"B": "Can'ın sözü bir betimlemedir.", "C": "Can'ın sözü çıkarım değildir.", "D": "Can'ın sözü çıkarım değildir."}, cizim=cz("konuşma balonları", "Üç öğrenci", "kod (svg)")))

S.append(Q("Bir sınıf, ortak mirasla ilgili ürünlerini okulda ve mahallede paylaşmıştır. Öğretmen, öğrencilere bu paylaşımın yararlarını sormuştur:\n\nI. Daha çok kişi ilindeki ortak mirası tanır.\nII. İnsanlar ortak mirası korumaya daha istekli olur.\nIII. Ortak miras yalnızca ürünü hazırlayan öğrencilere ait olur.\n\nBu cevaplardan hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + bağlam", "metin", None, "c",
           "Paylaşılan ürünler ortak mirasın tanınmasını ve korunmasını destekler.", "Paylaşım daha çok kişinin mirası tanımasını (I) ve korumaya istekli olmasını (II) sağlar. Ortak miras herkese aittir (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

S.append(Q("Öğrenciler, yaşadıkları ildeki somut olmayan kültürel miras ögelerini tanıtan ürünler hazırlamaktadır.\n\nAşağıdakilerden hangisi somut olmayan kültürel miras ögesini tanıtan bir üründür?",
           ["İlindeki tarihî kalenin kartondan ve tahtadan özenle yapılmış ölçekli bir maketi", "Şehir merkezindeki eski hanın farklı açılardan çekilmiş fotoğraflarından oluşan bir pano", "Müzedeki çini tabakların renkli resimlerinin ve açıklamalarının yer aldığı bir broşür", "Yöresel düğün geleneklerini anlatan, büyüklerle yapılan görüşmelerden oluşan ses kaydı"], "D", "orta", "Tip3c", "uzun şıklı + bağlam", "metin", None, "b",
           "Düğün gelenekleri somut olmayan kültürel mirastır.", "Düğün gelenekleri kuşaktan kuşağa aktarılan somut olmayan miras ögeleridir; ses kaydı bu ögeyi tanıtır. Kale, han ve çini tabak somut miras ögeleridir. Cevap D.",
           {"A": "Kale somut mirastır.", "B": "Han somut mirastır.", "C": "Çini tabak somut mirastır."}))

S.append(Q("Mardin'deki tarihî taş evler ve dar sokaklar her yıl binlerce yerli ve yabancı turisti ağırlamaktadır. Turistlerin gelmesiyle kentte konaklama, yeme içme ve el sanatları ürünlerinin satışı artmaktadır.\n\nBu bilgilerden ortak mirasla ilgili çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Ortak miras ögeleri il ekonomisine de katkı sağlar.", "Turistler yalnızca yeni yapıları ziyaret eder.", "Tarihî evlerin korunmasına gerek yoktur.", "El sanatları yalnızca turistler için yapılır."], "A", "orta", "Tip3j", "bağlam + sonuç çıkarma", "metin", None, "a",
           "Korunan miras ögeleri turizm yoluyla ekonomiye katkı sağlar.", "Tarihî evler turist çekmekte, bu da kentteki ticareti artırmaktadır. Ortak miras ögeleri il ekonomisine katkı sağlar. Cevap A.",
           {"B": "Turistler tarihî evleri ziyaret etmektedir.", "C": "Evler korunduğu için turist gelmektedir.", "D": "El sanatları yöre halkının geleneğidir."}))

S.append(Q("Bir öğrenci, ilindeki somut olmayan kültürel miras ögelerinin listesini hazırlamaktadır.\n\nAşağıdakilerden hangisinin bu listede yer alması YANLIŞ olur?",
           ["Yöresel halk oyunları", "Geleneksel düğün türküleri", "Eski bir taş köprü", "Yöreye özgü yemek tarifleri"], "C", "kolay", "Tip3a", "olumsuz + sınıflama", "metin", None, "a",
           "Yapılar somut, gelenek ve bilgiler somut olmayan kültürel mirastır.", "Taş köprü bir yapıdır; somut kültürel mirastır. Halk oyunları, türküler ve yemek tarifleri somut olmayan mirastır. Cevap C.",
           {"A": "Halk oyunları somut olmayan mirastır.", "B": "Türküler somut olmayan mirastır.", "D": "Yemek tarifleri ve kültürü somut olmayan mirastır."}, kok_tipi="olumsuz"))

yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
