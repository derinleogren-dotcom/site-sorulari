from s5_1_3_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vg("SB.5.1.3_V16", bant={0: "Ömer Dede", 1: "Ayşe Hanım", 2: "Murat Bey", 3: "Kerem"})
S.append(OQ("Görselde, Ramazan ayında bir mahallenin parkında farklı evlerde oturan komşuların birlikte kurduğu iftar sofrası verilmiştir. Her komşu evinden bir yemek getirmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görselde gösterilen paylaşma geleneğini adlandırınız.", "Ortak (mahalle) iftar sofrası / iftar sofrası paylaşımı. Benzer anlamdaki cevaplar kabul edilir.", 3, "a"),
             ("b", "Bu sofranın komşuluk ilişkilerine İKİ katkısını yazınız.", "Komşuların birbirini tanıması, paylaşmanın artması, yalnız yaşayanların sofraya katılması, güvenin ve dostluğun güçlenmesi vb. Her doğru katkı 3 puan.", 6, "b"),
             ("c", "Ramazan dışında komşuların bir araya gelip dayanışma gösterebileceği bir etkinlik öneriniz.", "Mahalle temizliği, park onarımı, kermes, fidan dikimi, bayram ziyareti, yaşlılara yardım günü vb.", 4, "ç")],
            "kolay", "K7", f"gorseller/{T}_01.svg", "resim", "Ortak sofralar paylaşmayı ve komşuluk bağlarını güçlendirir.", "", cizim=cz("resim", "V16: parkta iftar sofrası")))

G[f"{T}_02"] = vg("SB.5.1.3_V11")
S.append(OQ("Görselde, bir yardım kampanyası için hazırlanmış boş bir afiş şablonu verilmiştir. Afişin üstünde başlık alanı, altında ise dört satır bulunmaktadır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Okulunuzda düzenlenecek bir yardım kampanyası için afişin başlığını yazınız. Dört satıra da kampanyada neler toplanacağını, bağışların nereye bırakılacağını, kampanyanın ne zaman yapılacağını ve kimlerin katılabileceğini yazınız.", "Başlık 2 puan; her satır 2 puan. Bilgiler birbiriyle tutarlı ve gerçekçi olmalıdır.", 10, "e"),
             ("b", "Afişe yardım alacak kişilerin adlarının neden yazılmaması gerektiğini açıklayınız.", "Yardım alanların onurunu korumak, onları incitmemek için. Benzer anlamdaki cevaplar kabul edilir.", 3, "a")],
            "orta", "K7 + K8", f"gorseller/{T}_02.svg", "belge", "Kampanya duyurusu açık bilgi verir; yardım alanların onuru korunur.", "", cizim=cz("afiş şablonu", "V11: boş başlık ve dört satır")))

G[f"{T}_03"] = vg("SB.5.1.3_V22", bant={0: "Öğretmen", 1: "Ayşe", 2: "Yusuf"})
S.append(OQ("Görselde, okul bahçesinde kurulan oyuncak ve kitap bağış standı verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Toplanan oyuncakların ve kitapların ulaştırılabileceği İKİ yer ya da grup öneriniz.", "Hastanede tedavi gören çocuklar, köy okulları, afet bölgesindeki çocuklar, çocuk esirgeme kurumları, ihtiyaç sahibi aileler vb. Her doğru öneri 2 puan.", 4, "ç"),
             ("b", "Bağışlanacak oyuncakların taşıması gereken İKİ özelliği yazınız.", "Temiz, sağlam, kullanılabilir, güvenli, parçaları eksiksiz olmak vb. Her doğru özellik 2 puan.", 4, "a"),
             ("c", "Toplanan oyuncakların ihtiyaç sahiplerine ulaştırılması için hangi kişi ya da kurumlarla iş birliği yapılabileceğini yazınız.", "Hastane yönetimi, köy okulunun öğretmeni, muhtarlık, belediye, Kızılay, veliler vb. İş birliğinin nasıl yapılacağını da belirten cevap tam puan.", 4, "b")],
            "orta", "K7", f"gorseller/{T}_03.svg", "resim", "Bağışlar ihtiyaca uygun ve kullanılabilir olmalıdır; görev paylaşımı çalışmayı düzenler.", "", cizim=cz("resim", "V22: bağış standı")))

G[f"{T}_04"] = tablo_svg(["Dayanışma uygulaması", "Geleneksel mi?", "Kime yönelik?"],
                         [["İmece", "Evet", "Hayvanlara"], ["Askıda ekmek", "Hayır", "İhtiyaç sahiplerine"], ["Barınağa mama", "Hayır", "Hayvanlara"], ["Fidan dikimi", "Hayır", "Çevreye"]],
                         genis=[360, 280, 360], ust="Selin'in hazırladığı tablo")
S.append(OQ("Selin, ödevi için bazı dayanışma uygulamalarını gösteren bir tablo hazırlamıştır. Öğretmeni tabloda İKİ hücrenin yanlış olduğunu söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Tablodaki yanlış iki hücreyi bulunuz ve doğrusunu yazınız.", "İmece satırında \"Hayvanlara\" yanlıştır; doğrusu \"Köy halkına / komşulara\". Askıda ekmek satırında \"Hayır\" yanlıştır; doğrusu \"Evet\". Her doğru düzeltme 4 puan.", 8, "a"),
             ("b", "Tabloya kendi seçtiğiniz bir dayanışma uygulamasını üç sütunu da doldurarak ekleyiniz.", "Örnek: Sadaka taşı · Evet · İhtiyaç sahiplerine. / Kan bağışı · Hayır · Hastalara. Üç sütunu tutarlı satır.", 4, "ç")],
            "zor", "K1 + K3", f"gorseller/{T}_04.svg", "tablo", "Dayanışma uygulamaları geleneksel ya da günümüze ait olabilir; insanlara, hayvanlara veya çevreye yönelebilir.", "", cizim=cz("tablo", "Hatalı dayanışma tablosu", "kod (svg)")))

G[f"{T}_05"] = vg("SB.5.1.3_V17", bant={0: "Defne", 1: "Kerem"})
S.append(OQ("Görselde, parktaki sokak hayvanlarıyla ilgilenen ve onlar için yiyecek kolisi getiren Defne ve Kerem verilmiştir. Görseli inceleyen iki öğrenci şu yorumları yapmıştır:\n\nOğuz: \"Defne ve Kerem'in yaptığı yalnızca hayvanları ilgilendirir, toplumla bir ilgisi yoktur.\"\nNisa: \"Hayvanlara yardım etmek de toplumsal sorumluluğun bir parçasıdır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi öğrencinin yorumunu destekliyorsunuz? Nedenini açıklayınız.", "Nisa. Hayvanlar da yaşadığımız çevrenin parçasıdır; onlara sahip çıkmak toplumun ortak sorumluluğudur ve duyarlılığı artırır. Gerekçeli cevap tam puan.", 7, "a"),
             ("b", "Mahallenizde sokak hayvanları için birlikte yapılabilecek İKİ çalışma yazınız.", "Mama ve su kapları yerleştirmek, kulübe yapmak, barınağa bağış toplamak, belediyeyle iş birliği yapmak vb. Her doğru çalışma 3 puan.", 6, "ç")],
            "orta", "K13", f"gorseller/{T}_05.svg", "resim", "Dayanışma bütün canlılara yönelik olabilir.", "", cizim=cz("resim", "V17: parkta sokak hayvanları")))

G[f"{T}_06"] = sutun_grafik("Mahalle aşevinde bir günde hazırlanan yemek sayısı", ["1. hafta\n(5 gönüllü)", "2. hafta\n(10 gönüllü)", "3. hafta\n(15 gönüllü)", "4. hafta\n(20 gönüllü)"],
                            [50, 100, 150, 200], eksen="Yemek sayısı", ymax=250, adim=50)
S.append(OQ("Bir mahallede ihtiyaç sahiplerine sıcak yemek veren aşevine her hafta daha fazla gönüllü katılmıştır. Grafikte haftalara göre gönüllü sayıları ve bir günde hazırlanan yemek sayıları verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Gönüllü sayısı ile hazırlanan yemek sayısı arasındaki ilişkiyi yazınız.", "Gönüllü sayısı arttıkça hazırlanan yemek sayısı da artmıştır; her 5 gönüllü 50 yemek daha demektir.", 5, "a"),
             ("b", "5. haftada gönüllü sayısı 25 olursa bir günde kaç yemek hazırlanabileceğini tahmin ediniz ve nasıl bulduğunuzu açıklayınız.", "250 yemek. Her 5 gönüllüde 50 yemek arttığı için 200 + 50 = 250 ya da her gönüllü 10 yemek: 25 × 10 = 250.", 4, "e"),
             ("c", "Grafikten dayanışma ile ilgili hangi sonuca ulaşılabileceğini yazınız.", "Dayanışmaya katılan kişi sayısı arttıkça daha çok insana yardım ulaşır / birlikten kuvvet doğar.", 3, "c")],
            "zor", "K10 + K4", f"gorseller/{T}_06.svg", "grafik", "Dayanışmaya katılım arttıkça ulaşılan kişi sayısı da artar.", "", cizim=cz("sütun grafiği", "50, 100, 150, 200", "kod (svg)")))

S.append(OQ("Sınıf başkanı Ayla, okulun kitap kampanyası için şu planı hazırlamıştır:\n\n\"Kampanyayı ben yürüteceğim. Herkes bana para getirsin, kitapları ben alacağım. Kitapları hangi okula göndereceğimize de ben karar vereceğim.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ayla'nın planında grup çalışmasına ve dayanışmaya uygun olmayan İKİ durumu yazınız.", "Bütün işleri ve kararları tek başına üstlenmesi; arkadaşlarının fikrini almaması; katkıyı yalnızca parayla sınırlaması (kitap bağışı, emek gibi katkıları dışlaması). Her doğru durum 3 puan.", 6, "c"),
             ("b", "Ayla'nın planını, görev paylaşımı ve ortak karar içerecek biçimde yeniden yazınız.", "Örnek: Önce sınıfça hangi okula yardım edeceğimizi oylayalım. Bir grup kitap toplasın, bir grup afiş hazırlasın, bir grup kolileri hazırlasın; isteyen kitap, isteyen emek versin. Görev paylaşımı ve ortak karar içeren plan tam puan.", 7, "d")],
            "zor", "K2 + K1", None, "metin", "Grup çalışmasında görevler paylaşılır, kararlar birlikte alınır.", ""))

G[f"{T}_08"] = vg("SB.5.1.3_V20", zemin=True, bant={1: "Elif", 2: "Can", 3: ["GÖREV PANOSU", "Örnek:", "Elif: Afiş hazırlama", "", ""]})
S.append(OQ("Görselde, öğretmenin sınıfta bir dayanışma faaliyeti için hazırladığı görev panosu verilmiştir. Panoda yalnızca bir örnek görev yazılıdır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Sınıfınızda yapılacak bir dayanışma faaliyeti seçiniz. Panodaki örneğe benzer biçimde en az DÖRT kişilik bir görev dağılımı yazınız.", "Faaliyet adı 2 puan; birbirinden farklı ve faaliyetle tutarlı her görev 1,5 puan (4 görev 6 puan).", 8, "c"),
             ("b", "Görev dağılımı yaparken dikkat ettiğiniz İKİ ölçütü yazınız.", "Herkesin bir görev alması, kişinin ilgi ve becerisine uygunluk, işin adil paylaşılması, görevlerin açık yazılması vb. Her ölçüt 2 puan.", 4, "c")],
            "orta", "K18 + K7", f"gorseller/{T}_08.svg", "resim", "Görev paylaşımı grup dinamiğini güçlendirir.", "", cizim=cz("resim + pano", "V20: görev panosu")))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
