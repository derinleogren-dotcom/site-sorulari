from s7_3_3_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = v09()
S.append(OQ("Görselde bir Osmanlı çeşmesinin bölümleri 1, 2, 3 ve 4 numaralarla işaretlenmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Çeşmenin yapım tarihinin yazıldığı bölümü daire içine, akan suyun biriktiği bölümü kare içine alınız. Bu iki bölümün adlarını yazınız.", "1 numaralı bölüm daire içinde (1), adı kitabe (2). 4 numaralı bölüm kare içinde (1), adı yalak (2). 'Yazı levhası' ve 'su teknesi' gibi ifadeler de kabul edilir.", 6, "a"),
             ("b", "Çeşmenin ön yüzündeki yazı levhasında yer alan bilgilerin bir tarihçi için neden önemli bir kanıt olduğunu İKİ yönden açıklayınız.", "Her yön 4 puan: eserin ne zaman ve kim tarafından yaptırıldığını göstermesi, eserin tarihlendirilmesini sağlaması; dönemin yazı ve süsleme anlayışını yansıtması; yaptıranın hayır anlayışını ve vakıf geleneğini göstermesi.", 8, "a")],
            "orta", "K15", f"gorseller/{T}_01.svg", "resim", "Mimari eserlerdeki kitabeler tarihî kanıt niteliğindedir.", "", cizim=cz("detay", "Çeşme (V09)")))

G[f"{T}_02"] = v03()
S.append(OQ("Kartlarda Osmanlı'ya ait bazı vakıf eserleri gösterilmiştir: 1 çeşme, 2 sadaka taşı, 3 kervansaray, 4 şadırvan. Bir öğrenci şöyle demiştir:\n\nYusuf: \"Osmanlı'da vakıflar toplumun farklı kesimlerine hizmet ederdi.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Kartlardaki eserlerden İKİSİNİ kanıt olarak kullanarak Yusuf'un görüşünü destekleyiniz. Her eserin hangi kesime hizmet ettiğini belirtiniz.", "Her eser 6 puan: eser (1) + hizmet ettiği kesim (2) + hizmet (3). Çeşme: mahallede yaşayan herkes, su ihtiyacı. Sadaka taşı: yoksullar, ihtiyaç sahipleri, gizli yardım. Kervansaray: tüccarlar ve yolcular, güvenli konaklama. Şadırvan: cami cemaati, abdest ve temizlik.", 12, "a")],
            "orta", "K13", f"gorseller/{T}_02.svg", "kart", "Vakıf eserleri toplumun farklı kesimlerinin ihtiyaçlarını karşılamıştır.", "", cizim=cz("kartlar", "Vakıf eserleri (V03)")))

G[f"{T}_03"] = v07()
S.append(OQ("Görselde Elif ve Can'ın sınıflarında açtıkları sergi gösterilmiştir. Sergide 1 numaralı cami maketi, 2 numaralı çini tabak ve 3 numaralı ebru bulunmaktadır. Elif ve Can sergiye bir eser daha eklemek istemektedir. Seçenekleri şunlardır: mehter davulunun maketi, Karagöz ve Hacivat figürleri, hat levhası. Sergi, okulun bütün öğrencilerine açılacaktır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Sergiye eklenecek eseri seçiniz ve bu eserin, sergiyi gezen öğrencilere Osmanlı kültürünü tanıtmaya katkısını İKİ gerekçeyle açıklayınız.\nSeçimim: ______", "Seçim (2). Her uygun gerekçe 5 puan. Mehter davulu ya da Karagöz-Hacivat: sergide henüz müzik ya da halk eğlencesi alanından örnek yoktur, sergi çeşitlenir; ziyaretçilerin ilgisini çeker; Osmanlı kültürünün farklı bir yönünü tanıtır. Hat levhası: kitap ve süsleme sanatlarını temsil eder; ebru ile birlikte kâğıt sanatlarını gösterir; cami süslemesiyle bağlantılıdır. Gerekçe seçilen eserle ilgili olmalıdır.", 12, "c")],
            "orta", "K4", f"gorseller/{T}_03.svg", "resim", "Ürün, kültürün farklı yönlerini yansıtacak biçimde düzenlenir.", "", cizim=cz("sahne", "Sınıf sergisi (V07)")))

G[f"{T}_04"] = v10()
S.append(OQ("Aşağıdaki metni okuyunuz:\n\n\"Camiler Osmanlı mimarisinin en önemli örneklerindendir. Davul ve zurna mehterde ve düğünlerde çalınırdı. Hat ve tezhiple süslenen levhalar süsleme sanatlarının güzel örnekleridir. Akide şekeri ve lokum Osmanlı mutfağının tatlılarındandır.\"\n\nGörselin solundaki kutularda yukarıdan aşağıya cami, davul ve zurna, süslü levha çerçevesi ve şeker kâsesi simgeleri vardır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Sağdaki boş kutulara, karşısındaki simgenin ilgili olduğu alanı ve o alana ait, metinde geçmeyen bir Osmanlı kültür örneğini yazınız.", "Her kutu 3 puan: alan (1) + metinde geçmeyen uygun örnek (2). Cami-mimari (çeşme, kervansaray, külliye, köprü). Davul ve zurna-müzik (kös, zil, mehter marşları). Süslü levha-süsleme sanatları (ebru, minyatür, çini). Şeker kâsesi-mutfak (baklava, Türk kahvesi, şerbet). Metinde geçen örnek tekrar edilirse yalnızca alan puanı verilir.", 12, "a")],
            "kolay", "K3", f"gorseller/{T}_04.svg", "eşleştirme", "Kültür unsurları ilgili oldukları alanlara göre düzenlenebilir.", "", cizim=cz("eşleştirme", "Boş eşleştirme (V10)")))

S.append(OQ("Sınıfınızda \"Osmanlı çeşmeleri\" konulu bir afiş hazırlanacaktır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Afişinizin taslağını çiziniz. Taslakta bir başlık, en az iki görsel alanı (içine ne konacağını yazarak), çeşmelerle ilgili iki bilgi cümlesi ile kaynak ve hazırlayan bilgisi bulunsun.", "Başlık konuyla uyumlu (3). İki görsel alanı ve içerikleri belirtilmiş, konuyla ilgili (2+2). İki doğru bilgi cümlesi (2+2); örnek: çeşmeler vakıflar ve hayırseverlerce yaptırılırdı; kitabede yapım tarihi yazılır; halk suyunu ücretsiz alırdı. Kaynak ve hazırlayan bilgisi (3). Çizim becerisi puanlanmaz.", 14, "b")],
            "orta", "K14", None, "metin", "Ürün, kanıtlara dayanan bilgiler ve uygun bir düzenle oluşturulur.", ""))

G[f"{T}_06"] = tablo_svg(["Ürün", "Hazırlama süresi", "Malzeme maliyeti"], [["Afiş", "2 gün", "30 TL"], ["Cami maketi", "6 gün", "90 TL"], ["Ebru çalışması", "3 gün", "60 TL"], ["Kitapçık", "4 gün", "40 TL"]], genis=[300, 280, 300], ust="Sergi ürünleri (temsilî)")
S.append(OQ("Bir öğrenci grubu okul sergisi için ürün hazırlayacaktır. Tabloda hazırlanabilecek ürünlerin süreleri ve malzeme maliyetleri temsilî olarak verilmiştir. Grubun 7 günü ve 100 TL bütçesi vardır. Her ürün yalnızca bir kez hazırlanabilir ve ürünler sırayla hazırlanır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Grup süreyi ve bütçeyi aşmadan en çok sayıda ürün hazırlamak, bunu da en az maliyetle yapmak istemektedir. Hangi ürünleri seçmelidir? İşlemlerinizi yazınız.", "Üç ürün hiçbir seçimde sığmaz; en az süreli üç ürün bile 2 + 3 + 4 = 9 gün eder (2). İki ürünlük uygun seçimler: afiş + kitapçık (6 gün, 70 TL), afiş + ebru (5 gün, 90 TL), ebru + kitapçık (7 gün, 100 TL) (2). En az maliyetli olan afiş + kitapçık seçilmelidir (2).", 6, "b"),
             ("b", "Grup seçtiği iki ürünü okul sergisinde paylaşacaktır. Ürünleri ziyaretçilere tanıtmak ve onlardan geri bildirim almak için birer yol yazınız.", "Tanıtma yolu (3): ürünlerin yanına bilgi kartı koymak, kısa sunum yapmak, ziyaretçilere ürünü anlatmak. Geri bildirim yolu (3): görüş defteri ya da kâğıtları, kısa anket, oylama, soru-cevap.", 6, "c")],
            "zor", "K10", f"gorseller/{T}_06.svg", "tablo", "Ürün planlanırken zaman ve kaynaklar dikkate alınır.", "", cizim=cz("tablo", "Sergi ürünleri", "kod (svg)")))

G[f"{T}_07"] = kartlar([("Kodlama kuralı", "Her eserin kodu üç bölümden oluşur: alanın baş harfi (M: mimari, S: süsleme, E: eğlence, Y: mutfak) - eserin ait olduğu yüzyıl - o alandaki sıra numarası. Örnek: M-16-1", {})], sutun=1, numara=False, baslik="Sergi eser kodları")
S.append(OQ("Bir okul sergisinde eserlere kartta verilen kurala göre kod verilmektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "16. yüzyıla ait Selimiye Camii maketi, sergideki ikinci mimari eserdir. Bu eserin kodunu yazınız.", "M-16-2 (3). Her yanlış bölüm için 1 puan düşülür.", 3, "b"),
             ("b", "\"S-17-1\" kodunun anlamını yazınız.", "Süsleme alanından, 17. yüzyıla ait, sergideki ilk süsleme eseri (3). Her eksik bölüm için 1 puan düşülür.", 3, "b"),
             ("c", "19. yüzyıla ait Karagöz figürü, sergideki ilk eğlence eseridir. Bu eserin kodunu yazınız ve bu eserin hangi Osmanlı kültür unsurunu temsil ettiğini belirtiniz.", "E-19-1 (2). Gölge oyunu ya da halk eğlencesi (2).", 4, "a")],
            "kolay", "K9", f"gorseller/{T}_07.svg", "kart", "Ürünler düzenli bir sistemle sınıflandırılabilir.", "", cizim=cz("kartlar", "Kodlama kuralı", "kod (svg)")))

G[f"{T}_08"] = kartlar([("Bir vakıf belgesinden (vakfiye) bölüm (temsilî, sadeleştirilmiş)", "Bu vakfın gelirleriyle imarette her gün yoksullara ve medrese öğrencilerine çorba ve ekmek verilsin. Mahalledeki çeşmenin bakımı yapılsın. Medresedeki öğrencilere kitap alınsın. Vakfın gelirleri, şehirdeki on dükkânın kirasından sağlansın.", {})], sutun=1, numara=False, baslik="Vakıf belgesi")
S.append(OQ("Görselde bir Osmanlı vakıf belgesinden bir bölüm temsilî ve sadeleştirilmiş olarak verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Belgeye göre vakfın hizmet verdiği İKİ alanı yazınız.", "Her alan 2 puan: beslenme (yemek yardımı); eğitim (öğrencilere kitap, yemek); su (çeşme bakımı); sosyal yardım.", 4, "a"),
             ("b", "Vakfın gelir kaynağını yazınız ve bu gelirin sürekli olmasının neden önemli olduğunu açıklayınız.", "Gelir kaynağı: on dükkânın kirası (2). Açıklama (3): hizmetlerin yıllarca kesintisiz sürmesi, vakfın kurucusu öldükten sonra da yaşaması için düzenli gelir gerekir.", 5, "a"),
             ("c", "Bu belgeye dayanarak Osmanlı toplumu hakkında bir çıkarım yazınız.", "Uygun çıkarım (5): Osmanlı toplumunda yardımlaşma ve dayanışma önemliydi; eğitim ve sosyal hizmetler vakıflarla karşılanırdı; hayırseverler toplumsal ihtiyaçları karşılamak için mallarını bağışlardı.", 5, "a")],
            "orta", "K8", f"gorseller/{T}_08.svg", "belge", "Vakıf belgeleri Osmanlı'daki sosyal hayata ilişkin kanıtlardır.", "", cizim=cz("belge", "Vakfiye", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
