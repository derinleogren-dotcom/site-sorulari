from s5_3_1_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = vv("V15", bant={0: "Defne", 1: "Ali", 2: "Elif", 3: "Can"})
S.append(OQ("Görselde Defne, ilindeki kervansarayı tanıtan sunumunu sınıfta yapmaktadır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Defne'nin ürününü paylaşmak için kullandığı teknolojik aracı yazınız.", "Akıllı tahta (ekran, projeksiyon) ile sunum.", 2, "c"),
             ("b", "Defne'nin sunumunu daha etkili hâle getirmesi için ÜÇ öneri yazınız.", "Kısa ve anlaşılır cümleler kullanmak, görsellerle desteklemek, kervansarayın önemini vurgulamak, arkadaşlarına soru sormak, kaynak göstermek, maket ya da video eklemek vb. Her öneri 3 puan.", 9, "c"),
             ("c", "Defne'nin sunum sonunda arkadaşlarından geri bildirim almak için sorabileceği bir soru yazınız.", "Örnek: \"Kervansarayın neden önemli olduğunu bir cümleyle söyler misiniz?\"", 3, "c")],
            "kolay", "K15", f"gorseller/{T}_01.svg", "görsel", "Ürünü paylaşan kişi geri bildirimle ürününü geliştirebilir.", "", cizim=cz("sahne", "Sınıfta sunum (V15)")))

G[f"{T}_02"] = vv("V16", isaret=N4)
S.append(OQ("Görselde ortak miras ögelerini tanıtmak için hazırlanan dört ürün numaralandırılmıştır: broşür (1), sınıf sunumu (2), video (3), pano sergisi (4).\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Mahalledeki yaşlılara ulaşmak isteyen bir öğrenci hangi ürünü seçmelidir? Gerekçesini yazınız.", "Geçerli gerekçesi olan her seçim kabul edilir. Örnek: 1 (broşür; muhtarlık panosu, kapı kapı dağıtım; internet kullanmayanlara da ulaşır) ya da 4 (mahallede pano sergisi). Seçim 2, gerekçe 4 puan.", 6, "c"),
             ("b", "Başka şehirlerdeki akrabalarına ulaşmak isteyen bir öğrenci hangi ürünü seçmelidir? Gerekçesini yazınız.", "Geçerli gerekçesi olan her seçim kabul edilir. En uygun: 3 (video; internetle uzaktaki kişilere kolayca ulaşır). Broşürün postayla ya da fotoğrafının internetle gönderilmesi de gerekçesiyle kabul edilir. Seçim 2, gerekçe 4 puan.", 6, "c"),
             ("c", "Siz de yaşadığınız ildeki bir miras ögesi için ürün planı yapınız: konu, ürün türü ve paylaşım yeri.", "Konu 2, ürün türü 2, paylaşım yeri 2 puan.", 6, "b")],
            "orta", "K4", f"gorseller/{T}_02.svg", "görsel", "Ürün türü ve paylaşım yeri, ulaşılmak istenen kişilere göre seçilir.", "", cizim=cz("2×2", "Ürün türleri (V16)")))

G[f"{T}_03"] = vv("V17", bant={0: "Dede", 1: "Nine", 2: "Ali", 3: "Zeynep"})
S.append(OQ("Görselde bayramda büyüklerini ziyaret eden Ali ve Zeynep verilmiştir. Zeynep şöyle demiştir:\n\n\"Bayramlaşma geleneği hepimizin ortak mirasıdır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Zeynep'in görüşünü destekleyen İKİ gerekçe yazınız.", "Gelenek kuşaktan kuşağa aktarılır; ülkenin her yerinde yaşatılır; aile ve toplum bağlarını güçlendirir; büyüklere saygıyı ve paylaşmayı öğretir. Her gerekçe 4 puan.", 8, "a"),
             ("b", "Bayramlaşma geleneğini tanıtmak için bir ürün öneriniz ve nasıl paylaşacağınızı yazınız.", "Örnek: aile büyükleriyle görüşmelerden oluşan video, eski bayram fotoğrafları sergisi, afiş. Ürün 2, paylaşım 2 puan.", 4, "b")],
            "kolay", "K13", f"gorseller/{T}_03.svg", "görsel", "Gelenekler toplumun ortak mirasıdır.", "", cizim=cz("sahne", "Bayram ziyareti (V17)")))

G[f"{T}_04"] = vv("V18", bant={0: "Elif", 1: "Emre"})
S.append(OQ("Görselde Elif ve Emre, ilindeki tarihî yapıları fotoğraflamaktadır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görseldeki somut kültürel miras ögelerini yazınız.", "Tarihî ahşap evler (2), cami (2).", 4, "a"),
             ("b", "Elif ve Emre bu fotoğraflarla hangi ürünü oluşturabilir? Ürünün mirasın önemini nasıl anlatacağını yazınız.", "Fotoğraf sergisi, afiş, broşür, dijital sunum vb. (2). Fotoğrafların altına yapıların geçmişini ve önemini anlatan açıklamalar yazarak (2).", 4, "b"),
             ("c", "Ürünlerini nerede ve kimlerle paylaşabileceklerini yazınız.", "Okul panosu, okul sitesi, mahalle panosu, belediye kültür merkezi vb. (2); öğrenciler, veliler, mahalle halkı, ziyaretçiler (2).", 4, "c"),
             ("d", "Tarihî yapıları fotoğraflarken dikkat edilmesi gereken bir kural yazınız.", "Yapıya zarar vermemek, tırmanmamak, izin gereken yerlerde izin almak, insanların izni olmadan yüzlerini çekmemek vb.", 2, "a")],
            "orta", "K10", f"gorseller/{T}_04.svg", "görsel", "Ürün oluşturma; malzeme toplama, ürünü hazırlama ve paylaşma adımlarından oluşur.", "", cizim=cz("sahne", "Tarihî sokak (V18)")))

G[f"{T}_05"] = vv("V19", bant={0: "Nine", 1: "Zeynep", 2: ["Ninemden öğrendiklerimle", "kilim dokumayı", "tanıtacağım."]})
S.append(OQ("Görselde Zeynep'in ninesi kilim dokumaktadır. Zeynep, ninesinden öğreneceği bilgilerle bir ürün hazırlamak istemektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Zeynep'in ninesine sorabileceği ÜÇ soru yazınız.", "Örnek: Kilim dokumayı kimden öğrendin? Desenler ne anlatıyor? Bir kilim ne kadar sürede dokunur? İplikler nasıl boyanır? Her uygun soru 2 puan.", 6, "a"),
             ("b", "Zeynep'in görüşmeden sonra hazırlayabileceği bir ürünü ve bu ürünü nasıl paylaşabileceğini yazınız.", "Ürün (video, broşür, sergi, sunum vb.) 3; paylaşım yolu 3 puan.", 6, "c")],
            "orta", "K7", f"gorseller/{T}_05.svg", "görsel", "Büyüklerle yapılan görüşmeler somut olmayan mirasın kaynağıdır.", "", cizim=cz("sahne", "Kilim dokuma (V19)")))

G[f"{T}_06"] = vv("V20", isaret=N4, bant={0: "Geleneksel Sanatlarımız Sergisi"})
S.append(OQ("Görselde okul panosunda hazırlanan bir sergi verilmiştir. Eserlerin altındaki etiketler boştur.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Numaralı eserlerin ait olduğu geleneksel sanatları yazınız.", "1 halı (kilim) dokuma · 2 tezhip (\"süsleme\", \"motif\" yazan öğrenciye 0,5 puan) · 3 ebru · 4 hat (kamış kalem ve hokka hat sanatının araçlarıdır). Her biri 1 puan.", 4, "a"),
             ("b", "Bu sanatların bilgi ve becerisi hangi tür kültürel mirastır? Nedenini açıklayınız.", "Somut olmayan kültürel miras (2); kuşaktan kuşağa, usta-çırak ilişkisiyle aktarılan bilgi ve becerilerdir (2).", 4, "a"),
             ("c", "Bu sergiyi okul dışında da paylaşmak için İKİ öneri yazınız.", "Belediye kültür merkezi, halk kütüphanesi, AVM sergi alanı, okul sitesinde sanal sergi, yerel gazete vb. Her öneri 2 puan.", 4, "c")],
            "orta", "K3", f"gorseller/{T}_06.svg", "görsel", "Geleneksel sanatlar somut olmayan mirasımızdır.", "", cizim=cz("pano", "Sanatlar sergisi (V20)")))

S.append(OQ("Arda, ortak miras ödevi hakkında şöyle demiştir:\n\n\"İlimizdeki tarihî köprüyü anlatan afişimi hazırladım ve öğretmenime verdim. Ödevim bitti, afişi başka kimsenin görmesine gerek yok.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Arda'nın düşüncesindeki eksikliği açıklayınız.", "Ürün yalnızca öğretmene verilmiş, paylaşılmamıştır. Ürünün amacı ortak mirasın önemini başkalarına da anlatmaktır.", 6, "c"),
             ("b", "Arda'nın afişini paylaşması için ÜÇ adımlık bir plan yazınız.", "Örnek: 1) Paylaşılacak kişileri belirlemek (öğrenciler, mahalle halkı). 2) Uygun yeri seçmek (okul panosu, muhtarlık, kütüphane). 3) Afişi asıp kısa bir tanıtım yapmak ya da fotoğrafını okul sitesinde paylaşmak. Adımlar 3, 3 ve 2 puan.", 8, "c"),
             ("c", "Arda afişini paylaşırken afişe hangi bilgiyi eklemelidir? Nedenini yazınız.", "Geçerli gerekçesi olan her bilgi kabul edilir. Örnek: bilgilerin kaynağı (güvenilirliği gösterir), hazırlayanın adı, köprünün bulunduğu yer ve yapılış tarihi, köprünün neden önemli olduğu.", 4, "b")],
            "orta", "K2", None, "metin", "Ürün, başkalarıyla paylaşıldığında amacına ulaşır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
