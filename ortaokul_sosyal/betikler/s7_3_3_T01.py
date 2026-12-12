from s7_3_3_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = v01()
S.append(Q("Görselde bir Osmanlı külliyesinin yukarıdan görünüşü temsilî olarak çizilmiştir. Numaralı yapılar şunlardır: 1 cami, 2 medrese, 3 imaret, 4 darüşşifa, 5 hamam, 6 çarşı.\n\nKülliyedeki yapılardan yola çıkarak aşağıdaki çıkarımlardan hangisi yapılabilir?",
           ["Külliyeler ibadet, eğitim, sağlık ve beslenme gibi pek çok ihtiyacı bir arada karşılardı.", "Külliyeler yalnızca ibadet için yapılan ve tek binadan oluşan yapılardı.", "Külliyelerde ticaret yapılmaz, alışveriş için başka şehirlere gidilirdi.", "Külliyelerde hastalara hizmet verilmez, yalnızca öğrenciler barınırdı."], "A", "orta", "Tip2c", "görselli + ilişki", "kroki", f"gorseller/{T}_01.svg", "a",
           "Külliyeler, şehir hayatının merkezinde yer alan yapı topluluklarıdır.", "Külliyede cami (ibadet), medrese (eğitim), darüşşifa (sağlık), imaret (yemek), hamam (temizlik) ve çarşı (ticaret) bir aradadır. Cevap A.",
           {"B": "Külliye birçok yapıdan oluşur.", "C": "Külliyede çarşı (6) vardır.", "D": "Külliyede darüşşifa (4) vardır."}, cizim=cz("kroki", "Külliye (V01)")))

G[f"{T}_02"] = v02()
S.append(Q("Kartlarda Osmanlı sanatına ait bazı eserler numaralarla gösterilmiştir: 1 hat levhası için süslenmiş çerçeve, 2 tezhip deseni, 3 ebru, 4 çini tabak, 5 halı, 6 vazo.\n\nKartlardaki eserlerden hangileri kâğıt üzerinde yapılan sanatlarla ilgilidir?",
           ["1, 2 ve 3", "4, 5 ve 6", "1, 4 ve 5", "3, 4 ve 6"], "A", "orta", "Tip2b", "görselli + sınıflama", "kart", f"gorseller/{T}_02.svg", "a",
           "Hat, tezhip ve ebru kâğıt üzerinde yapılan geleneksel sanatlardır.", "Hat, tezhip ve ebru kâğıt üzerinde yapılır. Çini pişmiş topraktan, halı iplikten, vazo ise topraktan yapılır. Cevap A.",
           {"B": "Çini, halı ve vazo kâğıt üzerinde yapılmaz.", "C": "Çini tabak ve halı kâğıt üzerinde yapılmaz.", "D": "Çini tabak ve vazo kâğıt üzerinde yapılmaz."}, cizim=cz("kartlar", "Sanat eserleri (V02)")))

G[f"{T}_03"] = v03()
S.append(Q("Ece, Osmanlı'da vakıfların topluma sunduğu hizmetleri araştırmaktadır. Kartlarda bazı vakıf eserleri gösterilmiştir: 1 çeşme, 2 sadaka taşı, 3 kervansaray, 4 şadırvan.\n\nEce, ticaret yollarında yolculuk edenlere sunulan hizmet hakkında bilgi toplamak için hangi numaralı eseri incelemelidir?",
           ["3", "1", "2", "4"], "A", "kolay", "Tip2d", "görselli + bilgi toplama", "kart", f"gorseller/{T}_03.svg", "a",
           "Kervansaraylar, ticaret yolları üzerinde yolcuların konakladığı yapılardır.", "Kervansaray (3), ticaret yollarında yolcuların ve tüccarların güvenle konakladığı yapıdır. Cevap A.",
           {"B": "Çeşme halkın su ihtiyacını karşılar.", "C": "Sadaka taşı ihtiyaç sahiplerine yardım içindir.", "D": "Şadırvan abdest almak için kullanılır."}, cizim=cz("kartlar", "Vakıf eserleri (V03)")))

G[f"{T}_04"] = v05()
S.append(Q("Görselde Osmanlı mehter takımında kullanılan bazı çalgılar gösterilmiştir. Mehter takımı savaşlarda ordunun önünde yürüyerek çalardı.\n\nMehter takımının savaşlarda çalmasının amacı aşağıdakilerden hangisidir?",
           ["Askerlerin moralini yükseltmek ve düşmanda korku uyandırmak", "Askerlere her gün yemek saatlerini duyurmak", "Savaş alanında düğün ve şenlikler düzenlemek", "Askerlere gidecekleri yolu tarif etmek"], "A", "kolay", "Tip2a", "görselli + amaç", "resim", f"gorseller/{T}_04.svg", "a",
           "Mehter, Osmanlı ordusunun askerî bandosudur.", "Mehterin güçlü davul, kös ve zurna sesleri askerlerin moralini yükseltir, düşmanda korku uyandırırdı. Cevap A.",
           {"B": "Mehter savaşta ordunun önünde çalardı; yemek duyurusu amacı yoktur.", "C": "Savaş alanında şenlik düzenlenmez.", "D": "Çalgılar yol tarif etmek için kullanılmaz."}, cizim=cz("resim", "Mehter çalgıları (V05)")))

G[f"{T}_05"] = tablo_svg(["", "Sanat dalı", "Tanımı"], [["1", "Hat", "Yazıyı güzel ve kurallı yazma sanatı"], ["2", "Ebru", "Su üzerine serpilen boyaların kâğıda aktarılması"], ["3", "Tezhip", "Kumaş üzerine renkli ipliklerle desen işleme"], ["4", "Çini", "Desenli ve sırlı pişmiş toprak levha ya da kap"]], genis=[50, 180, 650], ust="Mete'nin tablosu")
S.append(Q("Mete, Osmanlı sanat dallarını ve tanımlarını tabloya yazmıştır. Öğretmeni bir satırda yanlış bilgi olduğunu söylemiştir.\n\nTablodaki hangi numaralı satırda yanlış bilgi vardır?",
           ["3", "1", "2", "4"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "a",
           "Sanat dallarının özellikleri kanıtlara dayanarak ayırt edilir.", "Tezhip, kitap sayfalarını ve levhaları altın ve boyalarla süsleme sanatıdır. Kumaşa iplikle desen işlemek nakıştır. 3. satır yanlıştır. Cevap A.",
           {"B": "Hat, güzel yazı sanatıdır.", "C": "Ebru, su üzerindeki boyaların kâğıda aktarılmasıdır.", "D": "Çini, desenli pişmiş topraktır."}, cizim=cz("tablo", "Mete'nin tablosu", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. kaynak", "Bir imaretin günlük yemek listesini ve harcamalarını gösteren vakıf belgesi (vakfiye)", {}), ("2. kaynak", "Günümüzde çekilmiş bir çini tabak fotoğrafı", {}), ("3. kaynak", "Bir mehter konserinin videosu", {})], sutun=1, baslik="Kaynak kartları")
S.append(Q("Bir öğrenci, Osmanlı imaretlerinde hangi yemeklerin pişirildiğini araştırmaktadır. Kartlarda ulaşabileceği bazı kaynaklar verilmiştir.\n\nÖğrencinin araştırması için en uygun kaynak hangisidir?",
           ["1. kaynak", "2. kaynak", "3. kaynak", "2. ve 3. kaynak"], "A", "kolay", "Tip3k", "görselli + kaynak seçme", "kart", f"gorseller/{T}_06.svg", "a",
           "Kanıt, araştırılan konuyla doğrudan ilgili olmalıdır.", "İmaretin yemek listesini ve harcamalarını gösteren vakfiye, hangi yemeklerin pişirildiğini doğrudan gösterir. Cevap A.",
           {"B": "Çini tabak fotoğrafı yemeklerle ilgili bilgi vermez.", "C": "Mehter konseri yemeklerle ilgili değildir.", "D": "Bu iki kaynak konuyla ilgili değildir."}, cizim=cz("kartlar", "Kaynaklar", "kod (svg)")))

S.append(Q("Osmanlı kültür ve medeniyetiyle ilgili şu bilgiler verilmiştir:\n\nI. Mimar Sinan'ın yaptığı Süleymaniye Külliyesi İstanbul'dadır.\nII. Karagöz ve Hacivat bir gölge oyunudur.\nIII. İznik ve Kütahya çinicilikle tanınan şehirlerdir.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Osmanlı kültür mirası mimari, sanat ve eğlence alanlarında günümüze ulaşmıştır.", "Süleymaniye Külliyesi İstanbul'dadır (I). Karagöz ve Hacivat bir gölge oyunudur (II). İznik ve Kütahya çinicilikle tanınır (III). Üçü de doğrudur. Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "III de doğrudur.", "C": "I de doğrudur."}))

S.append(Q("Aşağıdakilerden hangisi Osmanlı'da vakıfların sunduğu hizmetlerden biri değildir?",
           ["Halktan vergi toplayıp hazineye göndermek", "Yoksullara ücretsiz yemek dağıtmak", "Hastaları ücretsiz tedavi etmek", "Medreselerde öğrencilere eğitim vermek"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Vakıflar, topluma karşılıksız hizmet sunan hayır kurumlarıdır.", "Vakıflar yemek, sağlık, eğitim gibi hizmetleri ücretsiz sunardı. Vergi toplamak devletin işidir, vakıf hizmeti değildir. Cevap A.",
           {"B": "İmaretlerde yoksullara yemek dağıtılırdı.", "C": "Darüşşifalarda hastalar tedavi edilirdi.", "D": "Medreseler vakıflarca yaşatılırdı."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Kaan", "Osmanlı'da sanat yalnızca sarayda yaşayanlar için yapılırdı; halk sanatla hiç ilgilenmezdi.", dict(kiz=False, giysi=PAL[0], sac=1))])
S.append(Q("Görselde Kaan'ın düşüncesi verilmiştir. Kaan'ın düşüncesi yanlıştır.\n\nKaan'ın düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Halı, kilim ve çini gibi sanatlar halk arasında da yapılıp kullanılırdı.", "Osmanlı'da sanat eserleri yalnızca Avrupa'dan satın alınırdı.", "Saray da sanatla hiç ilgilenmez, sanatçıları desteklemezdi.", "Osmanlı'da hiçbir sanat dalı gelişmemiş, eser üretilmemişti."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "a",
           "Osmanlı sanatı saraydan halka kadar toplumun her kesiminde yaşamıştır.", "Halı, kilim, çini ve ebru gibi sanatlar halk arasında da yaygındı; çeşme ve cami gibi eserleri herkes kullanırdı. Cevap A.",
           {"B": "Osmanlı sanatçıları kendi eserlerini üretmiştir.", "C": "Saray, sanatçıları desteklemiştir.", "D": "Osmanlı'da birçok sanat dalı gelişmiştir."}, cizim=cz("konuşma balonu", "Kaan'ın düşüncesi", "kod (svg)")))

S.append(Q("Osmanlı'da vakıflar çeşme, imaret ve darüşşifa gibi hizmetleri ücretsiz sunardı. Bu hizmetlerin giderleri, vakfa bağışlanan dükkân ve tarlaların gelirleriyle karşılanırdı.\n\nVakıflar olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Yoksulların yiyecek, su ve sağlık ihtiyaçlarını karşılaması zorlaşırdı.", "Yoksullar daha fazla ücretsiz hizmetten yararlanırdı.", "Şehirlerde çeşmelerin sayısı artardı.", "Darüşşifalarda daha çok hasta tedavi edilirdi."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Vakıflar toplumsal yardımlaşmanın temelidir.", "Vakıflar olmasaydı ücretsiz yemek, su ve sağlık hizmetleri sunulamaz, yoksullar zor durumda kalırdı. Cevap A.",
           {"B": "Vakıf olmasaydı ücretsiz hizmet azalırdı.", "C": "Çeşmelerin çoğu vakıflarca yaptırılmıştır.", "D": "Darüşşifalar vakıf gelirleriyle yaşatılırdı."}))

S.append(Q("\"Mimar Sinan'ın Edirne'de yaptığı Selimiye Camii'nin kubbesi çok geniştir ve dört minaresi vardır. Sinan bu eseri 'ustalık eserim' olarak nitelemiştir. Cami, 2011'de UNESCO Dünya Mirası Listesi'ne alınmıştır.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Selimiye Camii, Osmanlı mimarisinin dünya çapında önemli kabul edilen eserlerindendir.", "Selimiye Camii'ni bugün yalnızca Edirne'de yaşayanlar ziyaret etmektedir.", "Sinan başka hiçbir cami yapmamış olabilir; çünkü Selimiye'yi ustalık eseri saymıştır.", "Selimiye Camii'nin kubbesi küçüktür ve tek minaresi bulunmaktadır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "a",
           "UNESCO listesine alınan eserler bütün insanlığın ortak mirası sayılır.", "Eserin UNESCO Dünya Mirası Listesi'ne alınması, dünya çapında önemli kabul edildiğini gösterir. Cevap A.",
           {"B": "Metinde ziyaretçilerle ilgili bilgi yoktur; dünya mirası olması bunun tersini düşündürür.", "C": "Metinde Sinan'ın başka eserlerinden söz edilmez. Bu ihtimal metne dayanmaz.", "D": "Metinde kubbenin çok geniş olduğu ve dört minare bulunduğu yazmaktadır."}))

S.append(Q("Osmanlı'da aynı meslekten esnaf ve zanaatkârların oluşturduğu, ürünlerin kalitesini ve fiyatlarını denetleyen örgüte ne ad verilir?",
           ["Lonca", "Vakıf", "Külliye", "Mehter"], "A", "kolay", "Tip4a", "kavram", "metin", None, "a",
           "Loncalar, Osmanlı'da üretimin düzenini sağlamıştır.", "Aynı meslekten esnafın oluşturduğu ve üretimi denetleyen örgüt loncadır. Cevap A.",
           {"B": "Vakıf, hayır amaçlı kurulan kurumdur.", "C": "Külliye, bir arada yapılmış yapı topluluğudur.", "D": "Mehter, askerî bandodur."}))

G[f"{T}_13"] = sutun_grafik("Okul sergisindeki eserler", ["Hat", "Ebru", "Çini", "Minyatür"], [6, 9, 5, 4], eksen="Eser sayısı", ymax=10, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir okulun Osmanlı sanatları sergisinde yer alan eserlerin sayısı gösterilmiştir.\n\nEbru ve çini eserlerinin toplamı, hat ve minyatür eserlerinin toplamından kaç fazladır?",
           ["4", "3", "10", "14"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Grafikteki veriler gruplanarak karşılaştırılabilir.", "Ebru + çini = 9 + 5 = 14. Hat + minyatür = 6 + 4 = 10. 14 − 10 = 4. Cevap A.",
           {"B": "Ebru ile hat arasındaki farktır.", "C": "Hat ve minyatürün toplamıdır.", "D": "Ebru ve çininin toplamıdır."}, cizim=cz("sütun grafik", "Sergi eserleri", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Konu seçilir: Osmanlı çeşmeleri"), ("2", "Kaynaklardan bilgi ve görsel toplanır"), ("3", "?"), ("4", "Ürün sınıfta sergilenir")], yon='yatay')
S.append(Q("Görseldeki akışta, bir öğrencinin Osmanlı kültürüyle ilgili ürün hazırlama adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Toplanan bilgilerle afiş hazırlanır", "Araştırılacak konu belirlenir", "Arkadaşların görüşleri alınır", "Kaynak kitaplar kütüphaneden alınır"], "A", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "b",
           "Ürün, toplanan bilgilere dayanarak oluşturulur, sonra paylaşılır.", "Bilgi ve görseller toplandıktan sonra bunlarla ürün (afiş) hazırlanır; ardından sergilenir. Cevap A.",
           {"B": "Konu 1. adımda belirlenmiştir.", "C": "Görüşler ürün paylaşıldıktan sonra alınır.", "D": "Kaynak bulmak bilgi toplama adımının içindedir."}, cizim=cz("akış", "Ürün hazırlama", "kod (svg)")))

anahtar_s(S, 3761, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
