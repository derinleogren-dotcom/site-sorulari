from s5_3_3_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vv("V06", isaret={0: "1", 1: "2", 2: "3", 8: "4"})
S.append(Q("Haritada Anadolu (turuncu) ve Mezopotamya (yeşil) ile bazı eski şehirler gösterilmiştir. Dört şehir numaralandırılmıştır.\n\nNumaralı şehirlerden hangisi Anadolu'dadır?",
           ["1", "2", "3", "4"], "D", "kolay", "Tip4b", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "b",
           "Haritada turuncu alan Anadolu'yu, yeşil alan Mezopotamya'yı gösterir.", "1 (Ur), 2 (Babil) ve 3 (Asur) Mezopotamya'dadır. 4 numara Kayseri'deki Kültepe'dir ve Anadolu'dadır. Cevap D.",
           {"A": "1 numara Mezopotamya'daki Ur'dur.", "B": "2 numara Mezopotamya'daki Babil'dir.", "C": "3 numara Mezopotamya'daki Asur'dur."}, cizim=cz("harita", "Eski şehirler (V06)")))

G[f"{T}_02"] = vv("V01", bant={0: "Sümer ziguratı"})
S.append(Q("Görselde Sümerlerin yaptığı bir zigurat verilmiştir. Ziguratlar tapınak olarak kullanılmanın yanında ürünlerin saklandığı ambar, gökyüzünün gözlendiği yer ve okul olarak da kullanılmıştır.\n\nBu bilgilere göre ileri sürülebilecek en uygun varsayım aşağıdakilerden hangisidir?",
           ["Ziguratlar Sümer şehir hayatının merkezinde yer almış olabilir.", "Ziguratlar yalnızca kralların oturduğu saraylar olabilir.", "Ziguratlar şehirlerden uzak, kimsenin gitmediği yerlerdi.", "Ziguratlar yalnızca savaş zamanında kullanılmış olabilir."], "A", "orta", "Tip3c", "görselli + varsayım", "resim", f"gorseller/{T}_02.svg", "a",
           "Birçok işlevi olan yapılar toplum hayatının merkezidir.", "Ziguratlar dinî, ekonomik ve eğitimle ilgili birçok işe ev sahipliği yapmıştır. Bu, şehir hayatının merkezinde olduklarını düşündürür. Cevap A.",
           {"B": "Ziguratlar tapınak, ambar, okul olarak kullanılmıştır.", "C": "Pek çok kişinin gittiği yerlerdir.", "D": "Gündelik hayatta kullanılmıştır."}, cizim=cz("sahne", "Zigurat (V01)")))

G[f"{T}_03"] = vv("V03", bant={0: "Sümerlerin tekerlekli arabası"})
S.append(Q("Görselde Sümerlerin kullandığı tekerlekli bir araba verilmiştir. Sümerler tekerleği yalnızca arabalarda değil, çömlek yapımında kullanılan çarklarda da kullanmıştır. Bugün tekerlek otomobillerden saatlere kadar pek çok araçta vardır.\n\nBu bilgilerden ulaşılabilecek en kapsamlı yargı aşağıdakilerden hangisidir?",
           ["Tekerlek yalnızca ulaşımda kullanılmıştır.", "Sümerler çömlek yapmayı bilmiyordu.", "Bir buluş farklı alanlarda kullanılarak gelişebilir.", "Tekerlek bugün artık kullanılmamaktadır."], "C", "orta", "Tip3l", "görselli + genelleme", "resim", f"gorseller/{T}_03.svg", "a",
           "Buluşlar farklı alanlara uyarlanarak gelişir ve yayılır.", "Tekerlek arabada, çömlekçi çarkında ve bugün pek çok araçta kullanılmıştır. Bu, bir buluşun farklı alanlarda kullanılarak gelişebileceğini gösterir. Cevap C.",
           {"A": "Çömlekçi çarkında da kullanılmıştır.", "B": "Sümerler çömlek yapmıştır.", "D": "Tekerlek bugün de yaygındır."}, cizim=cz("sahne", "Tekerlekli araba (V03)")))

G[f"{T}_04"] = vv("V08", bant=V08B)
S.append(Q("Tabloda Mezopotamya ve Anadolu medeniyetlerinin bazı alanlardaki katkıları resimlerle gösterilmiştir. Ekonomi satırında Mezopotamya için tekerlekli araba, Anadolu için sikke resmi vardır.\n\nEkonomi satırına göre iki bölgenin katkıları arasındaki farklılık aşağıdakilerden hangisidir?",
           ["İki bölge de ilk madenî parayı kullanmıştır.", "Mezopotamya taşımayı, Anadolu alışverişi kolaylaştırmıştır.", "İki bölgenin ekonomi alanında hiçbir katkısı yoktur.", "Anadolu tekerleği, Mezopotamya parayı bulmuştur."], "B", "orta", "Tip3f", "görselli + farklılık", "tablo", f"gorseller/{T}_04.svg", "c",
           "Tekerlek taşımacılığı, para alışverişi kolaylaştıran katkılardır.", "Mezopotamya'daki tekerlek yük ve insan taşımayı, Anadolu'daki para ise alışverişi kolaylaştırmıştır. Cevap B.",
           {"A": "Madenî parayı yalnız Lidyalılar ilk kullanmıştır.", "C": "Tabloda iki bölgenin de katkısı vardır.", "D": "Tekerlek Mezopotamya'nın, para Anadolu'nun katkısıdır."}, cizim=cz("tablo", "Katkılar tablosu (V08)")))

G[f"{T}_05"] = vv("V09")
S.append(Q("Görselde Zeynep, müzede üzeri yazılarla dolu büyük bir taş steli incelemektedir. Stelin üzerinde \"göze göz, dişe diş\" anlayışıyla yazılmış kanunlar bulunmaktadır.\n\nSteldeki kanunlar hangi medeniyete aittir?",
           ["Sümerler", "Babilliler", "Hititler", "Lidyalılar"], "B", "kolay", "Tip4a", "görselli + kavram", "resim", f"gorseller/{T}_05.svg", "a",
           "\"Göze göz, dişe diş\" anlayışı Babil Kralı Hammurabi'nin kanunlarıyla bilinir.", "Hammurabi Kanunları Babillilere aittir ve büyük bir taş stel üzerine yazılmıştır. Cevap B.",
           {"A": "Sümerler yazıyı bulmuştur ama bu kanunlar Babillilere aittir.", "C": "Hitit kanunlarında tazminat öne çıkar.", "D": "Lidyalılar parayla tanınır."}, cizim=cz("sahne", "Kanun steli (V09)")))

G[f"{T}_06"] = vv("V13", bant={0: "Bilim ve düşünceyi simgeleyen nesneler"})
S.append(Q("Görselde bilim ve düşünceyi simgeleyen bugünkü bazı nesneler verilmiştir. Milet gibi İyon şehirlerinde yaşayan düşünürler, doğa olaylarının nedenlerini masallarla değil, gözlem ve akıl yürütmeyle açıklamaya çalışmıştır.\n\nİyon düşünürlerinin bu çalışmalarının bugüne en önemli etkisi aşağıdakilerden hangisidir?",
           ["Bilimsel düşüncenin temellerini atmaları", "Yazıyı bulmaları", "İlk madenî parayı basmaları", "Ziguratları yapmaları"], "A", "orta", "Tip3j", "görselli + sonuç", "resim", f"gorseller/{T}_06.svg", "a",
           "Gözlem ve akılla açıklama, bilimsel düşüncenin temelidir.", "Doğa olaylarını gözlem ve akılla açıklamaya çalışmak bilimsel düşüncenin temelidir. Cevap A.",
           {"B": "Yazıyı Sümerler bulmuştur.", "C": "Madenî parayı Lidyalılar kullanmıştır.", "D": "Ziguratları Sümerler yapmıştır."}, cizim=cz("nesne", "Bilim ve düşünce (V13)")))

G[f"{T}_07"] = kartlar([("1", "Hattuşa", {}), ("2", "Sardes", {}), ("3", "Tuşpa", {}), ("4", "Gordion", {})], sutun=2, numara=False, baslik="Anadolu medeniyetlerinin başkentleri")
S.append(Q("Görseldeki kartlarda dört Anadolu medeniyetinin başkenti yazılmıştır.\n\nVan Gölü çevresinde kurulan Urartuların başkenti hangi kartta yazılıdır?",
           ["1", "2", "3", "4"], "C", "orta", "Tip2c", "görselli + eşleştirme", "kart", f"gorseller/{T}_07.svg", "b",
           "Hititler Hattuşa, Lidyalılar Sardes, Urartular Tuşpa, Frigler Gordion.", "Urartuların başkenti Van'daki Tuşpa'dır (3). Hattuşa Hititlerin, Sardes Lidyalıların, Gordion Friglerin başkentidir. Cevap C.",
           {"A": "Hattuşa Hititlerin başkentidir.", "B": "Sardes Lidyalıların başkentidir.", "D": "Gordion Friglerin başkentidir."}, cizim=cz("kartlar", "Dört başkent", "kod (svg)")))

S.append(Q("Urartularla ilgili şu bilgiler verilmiştir:\n\nI. Van Gölü çevresinde yaşamışlardır.\nII. Tarlalara su taşıyan kanallar yapmışlardır.\nIII. Madenleri işlemede ustalaşmışlardır.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Urartular Van çevresinde yaşamış; su kanalları, kaleler ve madencilikle tanınmıştır.", "Üç bilgi de Urartular için doğrudur. Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "III de doğrudur.", "C": "I de doğrudur."}))

G[f"{T}_09"] = sutun_grafik("Sınıfın hazırladığı afiş sayısı", ["Sümerler", "Babilliler", "Hititler", "Lidyalılar"], [12, 8, 14, 6], eksen="Afiş sayısı", ymax=16, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir sınıfın medeniyetleri tanıtmak için hazırladığı afişlerin sayısı verilmiştir.\n\nGrafiğe göre Anadolu medeniyetleri için hazırlanan afiş sayısı, Mezopotamya medeniyetleri için hazırlananlardan kaç fazladır?",
           ["0 (eşittir)", "2", "4", "6"], "A", "zor", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_09.svg", "b",
           "Önce medeniyetler bölgelerine göre ayrılır, sonra toplanır.", "Mezopotamya: Sümerler 12 + Babilliler 8 = 20. Anadolu: Hititler 14 + Lidyalılar 6 = 20. Fark 0'dır; sayılar eşittir. Cevap A.",
           {"B": "Hititler ile Sümerlerin farkıdır.", "C": "Babilliler ile Sümerlerin farkıdır.", "D": "Hititler ile Babillilerin farkıdır."}, cizim=cz("sütun grafiği", "12-8-14-6", "kod (svg)")))

S.append(Q("Hititler ile Mısırlılar uzun yıllar savaştıktan sonra Kadeş Antlaşması'nı imzalamıştır. Bu antlaşma bilinen en eski yazılı barış antlaşmalarından biridir. Antlaşmanın bir benzeri bugün Birleşmiş Milletler binasında sergilenmektedir.\n\nBu bilgilerden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Kadeş Antlaşması yalnızca Hititler için önemli bir antlaşmadır.", "Hititler hiçbir zaman başka devletlerle savaşmamıştır.", "Kadeş Antlaşması barışın önemine dair evrensel bir örnektir.", "Antlaşmalar yalnızca günümüzde yapılmaya başlanmıştır."], "C", "zor", "Tip3e", "uzun şıklı + bağlam", "metin", None, "a",
           "Ortak miras ögeleri tüm insanlık için değer taşır.", "Antlaşmanın Birleşmiş Milletler binasında sergilenmesi, onun barış için tüm insanlığa örnek kabul edildiğini gösterir. Cevap C.",
           {"A": "Bütün dünyaya örnek gösterilmektedir.", "B": "Antlaşma uzun savaşlardan sonra yapılmıştır.", "D": "Kadeş Antlaşması binlerce yıl önce yapılmıştır."}))

S.append(Q("Ali, Mezopotamya ve Anadolu medeniyetleri arasındaki farklılıkları listelemek istemektedir.\n\nAli'nin listesine yazabileceği farklılık aşağıdakilerden hangisidir?",
           ["İki bölgede de tarım yapılması", "Mezopotamya'da zigurat, Anadolu'da aslanlı kapı gibi farklı yapılar yapılması", "İki bölgede de çivi yazısının kullanılması", "İki bölgede de çok tanrılı inancın görülmesi"], "B", "orta", "Tip4c", "bilgi + sınıflama", "metin", None, "c",
           "Farklılık, bir bölgede olup diğerinde olmayan özelliktir.", "Zigurat Mezopotamya'ya, aslanlı kapı Anadolu'ya özgü yapılardır; bu bir farklılıktır. Diğer seçenekler iki bölgenin benzerlikleridir. Cevap B.",
           {"A": "Bu bir benzerliktir.", "C": "Bu bir benzerliktir.", "D": "Bu bir benzerliktir."}))

S.append(Q("Mezopotamya ve Anadolu medeniyetlerinin pek çok katkısı bugün de hayatımızda yer almaktadır.\n\nAşağıdakilerden hangisi bu katkıların günümüzdeki izlerinden biri DEĞİLDİR?",
           ["Yazılı kuralların ve kanunların bulunması", "Madenî paranın kullanılması", "Tekerleğin araçlarda kullanılması", "Kil tabletlerle mektuplaşmanın sürmesi"], "D", "orta", "Tip3a", "bilgi + olumsuz", "metin", None, "a",
           "Kil tablet yerini kâğıda ve dijital araçlara bırakmıştır.", "Yazılı kurallar, madenî para ve tekerlek bugün de kullanılmaktadır. Bugün kil tabletlerle mektuplaşılmamaktadır. Cevap D.",
           {"A": "Yazılı kurallar bugün de vardır.", "B": "Madenî para bugün de kullanılır.", "C": "Tekerlek bugün de kullanılır."}, kok_tipi="olumsuz"))

G[f"{T}_13"] = balonlar([("Ece", "Hitit tarihini öğrenmek için Hattuşa'da bulunan kil tabletlerin çevirilerini incelemeliyiz.", dict(kiz=True, giysi=PAL[2])), ("Kerem", "Hititleri anlatan bir çizgi film izlemek yeterlidir.", dict(kiz=False, giysi=PAL[1])), ("Ali", "Müzedeki eserleri ve uzmanların yazdığı kitapları incelemeliyiz.", dict(kiz=False, giysi=PAL[0]))])
S.append(Q("Görselde üç öğrenci Hititler hakkında doğru bilgi edinmek için ne yapmaları gerektiğini konuşmaktadır.\n\nHangi öğrencilerin önerisi güvenilir kaynaklara yöneliktir?",
           ["Yalnız Kerem", "Ece ve Ali", "Kerem ve Ali", "Ece ve Kerem"], "B", "orta", "Tip3h", "görselli + kaynak", "balon", f"gorseller/{T}_13.svg", "c",
           "Dönemden kalan belgeler, eserler ve uzman çalışmaları güvenilir kaynaktır.", "Hattuşa tabletleri o döneme ait yazılı belgelerdir (Ece). Müzedeki eserler ve uzman kitapları da güvenilirdir (Ali). Çizgi film hayal ürünü öğeler içerebilir (Kerem). Cevap B.",
           {"A": "Çizgi film güvenilir kaynak değildir.", "C": "Kerem'in önerisi güvenilir değildir.", "D": "Kerem'in önerisi güvenilir değildir."}, cizim=cz("konuşma balonları", "Üç öğrenci", "kod (svg)")))

S.append(Q("Asurlu tüccarlar Anadolu'ya kumaş ve kalay getirmiş, karşılığında Anadolu'dan gümüş ve altın götürmüştür.\n\nBu bilgilere göre aşağıdakilerden hangisi söylenebilir?",
           ["Anadolu değerli madenler bakımından zengin bir bölgedir.", "Anadolu'da hiç kumaş kullanılmamıştır.", "Asurlular Anadolu'dan yalnızca buğday almıştır.", "Mezopotamya'da altın çok bol bulunmaktadır."], "A", "orta", "Tip3b", "bilgi + çıkarım", "metin", None, "a",
           "Ticarette bir bölgenin sattığı ürünler, o bölgenin zenginliklerini gösterir.", "Asurlular Anadolu'dan gümüş ve altın götürmüştür. Bu, Anadolu'nun değerli madenler bakımından zengin olduğunu gösterir. Cevap A.",
           {"B": "Anadolu'ya kumaş getirilmiştir.", "C": "Metinde buğdaydan söz edilmez.", "D": "Asurlular altını Anadolu'dan götürmüştür."}))

yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
