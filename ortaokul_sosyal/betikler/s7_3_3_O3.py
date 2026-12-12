from s7_3_3_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = v04()
S.append(OQ("Görselde Ali, Zeynep ve Emre bir gölge oyunu izlemektedir. Osmanlı'da Karagöz ve Hacivat gibi gölge oyunları kahvehanelerde, bayramlarda ve ramazan gecelerinde oynatılırdı. Zeynep şöyle demiştir:\n\n\"Gölge oyunu, Osmanlı'da insanları hem eğlendiren hem de düşündüren bir sanattı.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Gölge oyununun insanları eğlendirdiğine ilişkin bir gerekçe yazınız.", "Uygun gerekçe (6): esprili konuşmalar ve karakterlerin komik hâlleri; bayramlarda, ramazan gecelerinde, kahvehanelerde oynatılması; farklı tiplerin taklit edilmesi.", 6, "a"),
             ("b", "Gölge oyununun insanları düşündürdüğüne ilişkin bir gerekçe yazınız.", "Uygun gerekçe (8): toplumdaki aksaklıkları ve dönemin olaylarını eleştirmesi; Karagöz ile Hacivat'ın farklı bakış açılarını temsil etmesi; oyunlardan ahlaki dersler çıkarılması; halkın günlük dilinin kullanılması. Gerekçe düşündürme yönünü açıklamazsa 4 puan.", 8, "a")],
            "orta", "K13", f"gorseller/{T}_01.svg", "resim", "Halk eğlenceleri toplumun düşüncelerini de yansıtır.", "", cizim=cz("sahne", "Gölge oyunu (V04)")))

G[f"{T}_02"] = v08()
S.append(OQ("Grafikte bir sınıfta Osmanlı kültürüyle ilgili hazırlanacak ürün türü için yapılan anketin sonuçları gösterilmiştir. Sütunların altındaki simgeler soldan sağa pano, cami maketi, dijital sunum, kitapçık ve video ürünlerini göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "En çok seçilen ürünü gösteren sütunu daire içine alınız. Bu ürünü kaç öğrencinin seçtiğini yazınız.", "Pano sütunu işaretlenmiş (2), 9 öğrenci (2).", 4, "a"),
             ("b", "Sınıf yalnızca iki ürün hazırlayabilecektir. Anket sonuçlarına göre hangi iki ürünü seçmelidir? Seçtiğiniz ürünlerden birini nasıl paylaşacağınızı açıklayınız.", "Pano ve cami maketi (4); en çok oyu bu ikisi almıştır. Paylaşma açıklaması (6): pano okul koridorunda sergilenir ve diğer sınıflar görür; maket okul sergisinde bilgi kartıyla tanıtılır, ziyaretçilerin soruları cevaplanır; geri bildirim alınır. Paylaşma yolu belirtilip nasıl yapılacağı açıklanmazsa 3 puan.", 10, "c")],
            "orta", "K15", f"gorseller/{T}_02.svg", "grafik", "Ürün kararları kanıtlara dayanarak verilir ve ürün uygun yolla paylaşılır.", "", cizim=cz("sütun grafik", "Ürün anketi (V08)")))

G[f"{T}_03"] = v05()
S.append(OQ("Görselde Osmanlı mehter takımında kullanılan bazı çalgılar gösterilmiştir. Bir öğrenci şöyle demiştir:\n\nRüzgâr: \"Mehter takımı yalnızca düğünlerde çalan bir müzik topluluğuydu; savaşla hiçbir ilgisi yoktu.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Rüzgâr'ın sözündeki hatayı belirtiniz ve düzeltiniz.", "Hata (3): mehterin savaşla ilgisi olmadığını söylemesi. Düzeltme (5): mehter Osmanlı ordusunun askerî bandosudur; savaşlarda ordunun önünde çalarak askerlerin moralini yükseltir, düşmanda korku uyandırırdı; törenlerde de çalardı. Mehterin düğün ve şenliklerde de çalması doğrudur; bu kısmı yanlış diye düzelten öğrenciden 2 puan düşülür.", 8, "a"),
             ("b", "Görseldeki çalgılardan birini seçiniz ve bu çalgının mehterdeki görevine ilişkin bir çıkarım yazınız.", "Çalgı (1) + uygun çıkarım (5). Kös: çok büyük ve güçlü sesiyle uzaktan duyulur, ordunun varlığını ve gücünü gösterir. Davul: ritim tutar, askerlerin uyum içinde yürümesini sağlar. Zurna: ezgiyi çalar, coşku verir. Zil: ritmi güçlendirir, sesi parlak hâle getirir.", 6, "a")],
            "orta", "K2", f"gorseller/{T}_03.svg", "resim", "Mehter, Osmanlı ordusunun askerî bandosudur.", "", cizim=cz("resim", "Mehter çalgıları (V05)")))

G[f"{T}_04"] = v11(kutu=("Kaynak:", "Hazırlayan:"), fs=40)
S.append(OQ("Görselde bir afiş şablonu verilmiştir. Şablonda en üstte başlık alanı, ortada cami ve çini tabak resimleri, altta bilgi satırları ile \"Kaynak\" ve \"Hazırlayan\" kutuları bulunmaktadır. Bir öğrenci başka bir konu için şu modeli hazırlamıştır:\n\nModel: Konu: Osmanlı çeşmeleri → Başlık: \"Suyun Hayrı: Çeşmelerimiz\" → Bilgi cümlesi: \"Çeşmeler vakıflarca yaptırılır, herkes buradan ücretsiz su alırdı.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de modele uygun olarak şablondaki resimlerle uyumlu bir başlık ve iki bilgi cümlesi yazınız. Alttaki iki kutuya neler yazacağınızı da belirtiniz.", "Başlık resimlerle (cami ve çini) uyumlu (4). Her doğru bilgi cümlesi 4 puan; örnek: Osmanlı camilerinin duvarları İznik çinileriyle süslenirdi; çinilerde lale, karanfil gibi çiçek motifleri kullanılırdı; Selimiye Camii Edirne'dedir. Kutular (3): uygun bir kaynak (ders kitabı, müze sitesi, ansiklopedi vb.) (2) ve hazırlayanın adı (1). Resimlerle ilgisiz başlık 1 puan.", 15, "b")],
            "orta", "K18", f"gorseller/{T}_04.svg", "şablon", "Üründe başlık, görsel ve bilgi birbiriyle uyumlu olmalıdır.", "", cizim=cz("şablon", "Afiş şablonu (V11)")))

G[f"{T}_05"] = kartlar([("Kural", "Bir kanıttan çıkarım yaparken şu kalıp kullanılır: \"Bu kanıt, ... olduğunu gösterir; çünkü ...\"", {}), ("1. kanıt", "Osmanlı'da hamamlar yıkanmanın yanında buluşma, sohbet ve düğün öncesi eğlence yeri olarak da kullanılırdı.", {}), ("2. kanıt", "Osmanlı'da saray mutfağında geliştirilen lokum ve baklava zamanla halk arasında da yaygınlaştı.", {})], sutun=1, numara=False, baslik="Kural kartı")
S.append(OQ("Kartta kanıttan çıkarım yapmaya ilişkin bir kural ve iki kanıt verilmiştir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Kurala uygun olarak 1. ve 2. kanıt için birer cümle yazınız.", "Her cümle 7 puan: uygun çıkarım (4) + kanıta dayanan gerekçe (3). Örnek 1: \"Bu kanıt, Osmanlı'da hamamların sosyal hayatın önemli mekânlarından olduğunu gösterir; çünkü insanlar burada buluşup sohbet eder, eğlenirdi.\" Örnek 2: \"Bu kanıt, kültür unsurlarının saraydan halka yayıldığını gösterir; çünkü sarayda ortaya çıkan tatlılar halk arasında da yaygınlaşmıştır.\" Kalıp kullanılmadan doğru çıkarım yazılırsa en çok 4 puan.", 14, "a")],
            "orta", "K17", f"gorseller/{T}_05.svg", "kart", "Kanıtlara dayanarak kültürün özellikleri hakkında çıkarım yapılır.", "", cizim=cz("kartlar", "Kural kartı", "kod (svg)")))

S.append(OQ("Osmanlı kültürüyle ilgili bir ürün hazırlayıp sınıfta paylaşacağınızı düşününüz.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Ürününüzle ilgili planınızı ÜÇ maddede yazınız: (1) konu ve kullanacağınız bir kanıt, (2) ürünün türü ve içeriği, (3) paylaşma yolu ve geri bildirim alma biçimi.", "Her madde 5 puan. (1) Osmanlı kültürüne ait konu (2) + uygun kanıt ya da kaynak (3). (2) Ürün türü (2) + içerik açıklaması (3). (3) Paylaşma yolu (2) + geri bildirim alma biçimi (3); örnek: sunum sonunda soru-cevap, görüş kâğıdı, oylama. Maddeler birbiriyle tutarsızsa toplamdan 2 puan düşülür.", 15, "c")],
            "zor", "K7", None, "metin", "Ürün kanıtlara dayanarak oluşturulur ve planlı biçimde paylaşılır.", ""))

G[f"{T}_07"] = kartlar([("1. yol", "Ürünü okul panosunda sergilemek", {}), ("2. yol", "Ürünü sınıfta sunum yaparak tanıtmak", {}), ("3. yol", "Ürünü okul dergisinde yazı ve fotoğrafla yayımlamak", {})], sutun=1, numara=False, baslik="Paylaşma yolları")
S.append(OQ("Bir öğrenci Osmanlı ebru sanatıyla ilgili hazırladığı ebru çalışmasını paylaşmak istemektedir. Kartlarda ürünü paylaşabileceği üç yol verilmiştir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Bu ürün için kartlardaki yollardan birini seçiniz ve seçiminizi İKİ gerekçeyle açıklayınız. Seçtiğiniz yolla ilgili bir sınırlılığı da belirtiniz.\nSeçimim: ______", "Seçim (2). Her uygun gerekçe 4 puan; gerekçe ebru çalışmasının özelliğiyle (renk, desen, el emeği) ve seçilen yolla bağlantılı olmalıdır. Örnek: panoda herkes eseri yakından görür; sunumda ebrunun yapılış aşamalarını anlatabilirim; dergide daha çok kişiye ulaşır. Sınırlılık (4): panoda soru sorulamaz; sunumda yalnızca sınıf görür; dergide renkler ve dokular iyi görünmeyebilir.", 14, "c")],
            "orta", "K4", f"gorseller/{T}_07.svg", "kart", "Ürün, özelliğine ve amaca uygun yolla paylaşılır.", "", cizim=cz("kartlar", "Paylaşma yolları", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
