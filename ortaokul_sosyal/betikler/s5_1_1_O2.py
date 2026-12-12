from s5_1_1_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V01", bant=V01K)
S.append(OQ("Görselde Ali'nin ailesi evlerinin salonunda bir aradadır. Kerem, Ali'nin küçük kardeşidir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ali'nin görseldeki kişilere göre üstlendiği ÜÇ rolü, ilgili kişilerin adlarını yazarak gösteriniz.", "Anne ve babaya göre oğul (evlat), dedeye göre torun, Kerem'e göre ağabey. Her rol-kişi çifti 2 puan.", 6, "a"),
             ("b", "Dedenin bu ailedeki İKİ rolünü, kimlere göre olduğunu belirterek yazınız.", "Ali ile Kerem'e göre dede (3); Ali'nin anne ya da babasına göre baba (kayınpeder de kabul) (3).", 6, "b")],
            "orta", "K15", f"gorseller/{T}_01.svg", "resim", "Kişinin ailedeki rolü, diğer aile üyeleriyle ilişkisine göre belirlenir.", "", cizim=cz("sahne", "Salonda aile (V01)")))

G[f"{T}_02"] = vv("V02", bant=V02K)
S.append(OQ("Görselde 5/A sınıfında bir ders anı verilmiştir. Zeynep'in kazağındaki kırmızı rozet sınıf başkanlığını göstermektedir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Zeynep'in sınıf başkanlığı rolünü nasıl edindiğini tahmin ediniz.\n\nTahminim: ________\nİpucu: Sınıf başkanı olmak isteyen öğrenciler yıl başında aday olur.\nGerekçem: ________", "Tahmin: seçimle (4). Gerekçe: adaylar arasından sınıf arkadaşlarının oylarıyla belirlenir (4). Tahmin doğru, gerekçe yoksa 4 puan.", 8, "a"),
             ("b", "Sınıf başkanı Zeynep'in Emre, Elif ve Can'dan farklı olan bir sorumluluğunu yazınız.", "Sınıfın isteklerini öğretmene/okul yönetimine iletmek, öğretmen yokken sınıfın düzenine yardım etmek vb. 4 puan.", 4, "b")],
            "kolay", "K4", f"gorseller/{T}_02.svg", "resim", "Seçimle edinilen roller grup üyelerinin oylarıyla belirlenir.", "", cizim=cz("sahne", "Sınıf ve sınıf başkanı (V02)")))

G[f"{T}_03"] = vv("V03", bant=V03K)
S.append(OQ("Görselde okul futbol takımı antrenmandadır. Emre'nin kolundaki sarı bant kaptanlığı göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görseldeki kişilerin takımdaki rollerini yazınız.", "Antrenör – antrenör (takımı çalıştırır); Emre – kaptan ve oyuncu; Can, Defne, Ali – oyuncu. Antrenör 1, Emre 2, oyuncular 1 puan.", 4, "a"),
             ("b", "Emre'nin kaptan olarak diğer oyunculardan farklı İKİ sorumluluğunu yazınız.", "Takımı temsil etmek, maçta hakemle konuşmak, arkadaşlarını yönlendirmek/motive etmek, antrenörle oyuncular arasında iletişim kurmak. Her sorumluluk 2 puan.", 4, "b"),
             ("c", "Maç sırasında Emre sakatlanıp oyundan çıkarsa takım ne yapmalıdır? Nedeniyle yazınız.", "Kaptanlık rolü (kol bandı) başka bir oyuncuya verilmelidir; yerine yedek oyuncu girmesi ya da antrenöre haber verilmesi de 2 puan kabul edilir (2). Gerekçe: rolün sorumlulukları sahipsiz kalmamalıdır / takım eksik kalmamalıdır (2).", 4, "c")],
            "orta", "K10", f"gorseller/{T}_03.svg", "resim", "Bir kişi aynı grupta birden fazla rol üstlenebilir.", "", cizim=cz("sahne", "Futbol takımı (V03)")))

G[f"{T}_04"] = vv("V12", bant={0: "Futbol", 1: "Kitap", 2: "Resim", 3: "Müzik"})
S.append(OQ("Grafik, 24 öğrencili bir sınıfta öğrencilerin üye olduğu kulüpleri göstermektedir. Her öğrenci yalnızca bir kulübe üyedir ve müzik kulübünün 2 üyesi vardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Grafikten yararlanarak \"Kulüp | Üye sayısı\" başlıklı bir tablo hazırlayınız. (Resim kulübünün üye sayısını diğerlerinden yararlanarak bulunuz.)", "Futbol 12 (yarısı), kitap 6 (dörtte biri), müzik 2 (verilen), resim 24 − 12 − 6 − 2 = 4. Her doğru satır 2 puan.", 8, "a"),
             ("b", "Müzik kulübü başkan, sekreter ve sözcü olmak üzere üç rol belirlemek istemektedir. Bu rollerin üyelere nasıl dağıtılabileceğini açıklayınız.", "Üye sayısı (2) rol sayısından (3) azdır (2); bu nedenle bir öğrenci birden fazla rol üstlenmelidir (2).", 4, "c")],
            "orta", "K3", f"gorseller/{T}_04.svg", "grafik", "Grubun büyüklüğü rollerin dağılımını etkiler.", "", cizim=cz("daire grafik", "Kulüp üyelikleri (V12)")))

G[f"{T}_05"] = vv("V07", bant={0: "Zeynep'in babası", 1: "Bakkal", 2: "Nine", 3: "Dede", 4: "Zeynep"})
S.append(OQ("Görselde bir mahallenin sakinleri, mahallenin parkı hakkında konuşmak için mahalle muhtarlığının önünde toplanmıştır.\n\nBir öğrenci şu yorumu yapmıştır: \"Mahalle de bir gruptur; farklı yaşlardaki üyeleri ortak bir amaç için bir araya gelebilir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu yorumu destekleyen İKİ kanıtı görselden yazınız.", "Çocuk, yetişkin ve yaşlı mahalleliler bir aradadır (3); birlikte toplanmışlardır, biri konuşurken diğerleri dinlemektedir (3).", 6, "b"),
             ("b", "Mahalle grubunda muhtarın rolü nedir? Bu rol nasıl edinilir?", "Mahalleyi temsil eder, sorunları yetkililere iletir (3). Seçimle edinilir (3).", 6, "a")],
            "orta", "K13", f"gorseller/{T}_05.svg", "resim", "Mahalle, ortak yaşam alanını paylaşan insanların oluşturduğu bir gruptur.", "", cizim=cz("sahne", "Muhtarlık önünde toplantı (V07)")))

G[f"{T}_06"] = vv("V09", bant=V09K)
S.append(OQ("Görselde okul tiyatrosunun bir provası verilmiştir. Defne ile Emre sahnededir. Öğretmen kürsünün yanında oturmakta, Ali ise provayı sahnenin merdiveninden izlemektedir.\n\nCan şöyle demiştir: \"Ali sahnede olmadığı için bu tiyatro etkinliğinde hiçbir rolü yoktur.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Can'ın görüşü doğru mudur? Gerekçesiyle açıklayınız.", "Doğru değildir (2). Ali izleyicidir; izleyici de etkinliğin bir parçasıdır ve sessiz kalma, alkışlama gibi sorumlulukları vardır (4). Ali'nin sırasını bekleyen oyuncu ya da yardımcı olduğunu gerekçesiyle yazan da tam puan alır.", 6, "b"),
             ("b", "Öğretmenin bu etkinlikteki rolünü ve bir sorumluluğunu yazınız.", "Yönetmen/danışman öğretmen (3); oyuncuları yönlendirmek, provayı düzenlemek (3).", 6, "a")],
            "kolay", "K2", f"gorseller/{T}_06.svg", "resim", "Bir etkinlikte herkesin bir rolü vardır.", "", cizim=cz("sahne", "Okul tiyatrosu (V09)")))

G[f"{T}_07"] = vv("V15", bant={0: "Nine", 1: "Dede", 2: "Anne", 3: "Ece", 4: "Ali"})
S.append(OQ("Görselde Ali, bayramda annesiyle birlikte ninesini ve dedesini ziyaret etmiştir. Ece, Ali'nin teyzesinin kızıdır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Ali'nin bu sofradaki kişilere göre ÜÇ rolünü yazınız. Ardından geniş ailede rollere bağlı İKİ sorumluluk yazınız.", "Roller: anneye göre oğul, nine ve dedeye göre torun, Ece'ye göre kuzen (3 × 3 = 9). Sorumluluk: büyüklere saygı göstermek, bayramda ziyaret etmek, küçüklere yardım etmek vb. (2,5 + 2,5).", 14, "a")],
            "orta", "K7", f"gorseller/{T}_07.svg", "resim", "Geniş ailede kişi birçok aile rolü üstlenir.", "", cizim=cz("sahne", "Bayram ziyareti (V15)")))

G[f"{T}_08"] = tablo_svg(["Tarih", "Aşama"], [["2-4 Ekim", "Aday başvuruları"], ["7 Ekim", "Adayların kendini tanıtması"], ["9 Ekim", "Gizli oylama"], ["10 Ekim", "Sonuçların duyurulması"]], genis=[320, 680], ust="Sınıf Temsilcisi Seçimi Duyurusu")
S.append(OQ("Görselde bir okulun panosuna asılan duyuru verilmiştir. Duyurunun altında şu not yer almaktadır: \"Seçilen sınıf temsilcisi her ay okul meclisi toplantısına katılır ve sınıfının önerilerini sunar.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Sınıf temsilciliği rolü hangi yolla edinilmektedir? Duyurudan bir kanıt gösteriniz.", "Seçimle (2); gizli oylama yapılması ya da aday başvurusu (2).", 4, "a"),
             ("b", "Sınıf temsilcisinin sınıfı ile okul meclisi arasındaki rolünü açıklayınız.", "Sınıfının görüş ve önerilerini meclise taşır, meclis kararlarını sınıfa iletir; iki grup arasında köprü olur. 5 puan.", 5, "b"),
             ("c", "Aday olmayan bir öğrencinin bu seçimdeki rolü nedir? Bu rolün bir sorumluluğunu yazınız.", "Seçmen / oy veren (2); oyunu kullanmak, adayları dinleyerek bilinçli karar vermek (3).", 5, "c")],
            "orta", "K8", f"gorseller/{T}_08.svg", "belge", "Bir kişi birden fazla gruba dâhil olabilir; temsilci gruplar arasında bağlantı kurar.", "", cizim=cz("duyuru", "Seçim takvimi", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
