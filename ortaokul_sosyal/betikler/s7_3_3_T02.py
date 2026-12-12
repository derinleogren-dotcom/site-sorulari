from s7_3_3_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = v04()
S.append(Q("Görselde Ali, Zeynep ve Emre bir gölge oyunu izlemektedir. Osmanlı'da Karagöz ve Hacivat gibi gölge oyunları kahvehanelerde, konaklarda, bayramlarda ve ramazan gecelerinde oynatılırdı.\n\nBu bilgiye dayanarak aşağıdakilerden hangisi söylenebilir?",
           ["Gölge oyunları Osmanlı'da halkın eğlence kültürünün bir parçasıydı.", "Gölge oyunları yalnızca padişahın sarayında oynatılırdı.", "Gölge oyunları için perdeye ve ışığa gerek duyulmazdı.", "Gölge oyunları yalnızca yazılı metinden okunarak izlenirdi."], "A", "kolay", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_01.svg", "a",
           "Gölge oyunu, Osmanlı halk eğlencelerinin önemli bir örneğidir.", "Gölge oyunlarının kahvehanelerde, bayramlarda ve ramazan gecelerinde oynatılması, halkın eğlence kültürünün parçası olduğunu gösterir. Cevap A.",
           {"B": "Kahvehanelerde ve konaklarda da oynatılırdı.", "C": "Görselde ve gölge oyununda perde ile ışık kullanılır.", "D": "Gölge oyunu perdede izlenir, okunmaz."}, cizim=cz("sahne", "Gölge oyunu (V04)")))

G[f"{T}_02"] = v06(("Konuyu belirle, araştır", "?", "Ürünü oluştur", "Ürünü paylaş"))
S.append(Q("Görseldeki akışta Osmanlı kültürüyle ilgili bir ürün hazırlama süreci simgelerle gösterilmiştir. Kitap simgesinin altındaki ikinci adım boş bırakılmıştır.\n\nİkinci adıma aşağıdakilerden hangisi yazılmalıdır?",
           ["Kaynaklardan bilgi topla", "Ürünü sergide göster", "Ürünü sınıfta oylat", "Afişin rengini seç"], "A", "kolay", "Tip5c", "görselli + süreç", "akış", f"gorseller/{T}_02.svg", "b",
           "Ürün oluşturmadan önce güvenilir kaynaklardan bilgi toplanır.", "Konu belirlenip araştırmaya başlandıktan sonra kitap gibi kaynaklardan bilgi toplanır, sonra ürün oluşturulur. Cevap A.",
           {"B": "Ürünü sergilemek son adımdır.", "C": "Oylama ürün paylaşıldıktan sonra yapılır.", "D": "Afişin rengini seçmek ürün oluşturma adımına aittir."}, cizim=cz("akış", "Ürün süreci (V06)")))

G[f"{T}_03"] = v07()
S.append(Q("Görselde Elif ve Can'ın sınıflarında açtıkları sergi gösterilmiştir. Sergide 1 numaralı cami maketi, 2 numaralı çini tabak ve 3 numaralı ebru bulunmaktadır.\n\nAşağıdaki sorulardan hangisinin cevabı bu sergideki eserlere bakılarak bulunabilir?",
           ["Sergide Osmanlı sanatının hangi dallarına ait örnekler vardır?", "Sergideki eserleri kaç öğrenci hazırlamıştır?", "Eserlerin hazırlanması kaç gün sürmüştür?", "Sergiyi bugüne kadar kaç ziyaretçi gezmiştir?"], "A", "kolay", "Tip3h", "görselli + soru sorma", "resim", f"gorseller/{T}_03.svg", "c",
           "Bir kaynaktan yalnızca o kaynağın gösterdiği bilgilerle cevaplanabilen sorulara cevap bulunur.", "Sergide mimari (cami maketi), çini ve ebru örnekleri görülmektedir. Bu soru sergiye bakılarak cevaplanabilir. Cevap A.",
           {"B": "Görselde eserleri kimlerin hazırladığı gösterilmemiştir.", "C": "Görselde hazırlık süresi yoktur.", "D": "Görselde ziyaretçi sayısı yoktur."}, cizim=cz("sahne", "Sınıf sergisi (V07)")))

G[f"{T}_04"] = v10(("Mimari", "Müzik", "?", "Mutfak"))
S.append(Q("Görselde soldaki kutularda Osmanlı kültürüne ait dört unsur simgelerle gösterilmiştir: cami, davul ve zurna, süslü bir levha çerçevesi ve şeker kâsesi. Sağdaki kutulara bu unsurların ilgili olduğu alanlar yazılmış, biri boş bırakılmıştır.\n\n\"?\" yerine aşağıdakilerden hangisi yazılmalıdır?",
           ["Süsleme sanatları", "Tarım", "Denizcilik", "Ticaret"], "A", "kolay", "Tip2b", "görselli + tamamlama", "eşleştirme", f"gorseller/{T}_04.svg", "a",
           "Kültür unsurları ilgili oldukları alanlara göre gruplandırılabilir.", "Üçüncü simge, hat ve tezhiple süslenen bir levha çerçevesidir. Bu, süsleme sanatlarıyla ilgilidir. Cevap A.",
           {"B": "Süslü çerçeve tarımla ilgili değildir.", "C": "Süslü çerçeve denizcilikle ilgili değildir.", "D": "Süslü çerçeve ticaretle ilgili değildir."}, cizim=cz("eşleştirme", "Kültür unsurları (V10)")))

G[f"{T}_05"] = tablo_svg(["Sanat dalı", "", "Açıklama"], [["I. Ebru", "", "a. Yazıyı güzel ve kurallı yazma sanatı"], ["II. Hat", "", "b. Pişmiş toprak üzerine desen yapma"], ["III. Minyatür", "", "c. Su üzerine serpilen boyaların kâğıda aktarılması"], ["IV. Çini", "", "ç. Küçük boyutlu, renkli resim sanatı"]], genis=[230, 20, 620], ust="Eşleştirme")
S.append(Q("Tablonun sol sütununda Osmanlı sanat dalları, sağ sütununda ise bu dalların açıklamaları karışık olarak verilmiştir.\n\nSanat dalları ve açıklamaları doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?",
           ["I-c, II-a, III-ç, IV-b", "I-a, II-c, III-ç, IV-b", "I-c, II-a, III-b, IV-ç", "I-ç, II-a, III-c, IV-b"], "A", "orta", "Tip4c", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_05.svg", "a",
           "Sanat dalları temel özelliklerine göre ayırt edilir.", "Ebru su üzerindeki boyaların kâğıda aktarılmasıdır (c). Hat güzel yazı sanatıdır (a). Minyatür küçük boyutlu resimdir (ç). Çini pişmiş toprak üzerine desendir (b). Cevap A.",
           {"B": "Ebru ile hat yer değiştirmiştir.", "C": "Minyatür ile çini yer değiştirmiştir.", "D": "Ebru ile minyatür yer değiştirmiştir."}, cizim=cz("tablo", "Eşleştirme", "kod (svg)")))

G[f"{T}_06"] = karsilastir(("Medrese", ["Öğrenciler ders görür ve barınır.", "Külliyenin bir parçası olarak yapılır."]), ("Darüşşifa", ["Hastalar ücretsiz tedavi edilir.", "Hekimler hastalarla ilgilenir."]))
S.append(Q("Görselde Osmanlı külliyelerinde bulunan iki yapı karşılaştırılmıştır.\n\nBu iki yapının ortak özelliği aşağıdakilerden hangisidir?",
           ["İkisi de vakıflarca desteklenen ve topluma hizmet veren yapılardır.", "İkisi de yalnızca ibadet amacıyla kullanılan yapılardır.", "İkisinde de tüccarlar mal alıp satarak ticaret yapar.", "İkisi de yolcuların konaklaması için yapılmış hanlardır."], "A", "orta", "Tip3g", "görselli + karşılaştırma", "karşılaştırma", f"gorseller/{T}_06.svg", "a",
           "Külliyedeki yapılar vakıf sistemiyle topluma hizmet vermiştir.", "İki yapı da külliyelerde yer alır ve giderleri vakıf gelirleriyle karşılanırdı; biri eğitim, diğeri ücretsiz sağlık hizmeti verir. Cevap A.",
           {"B": "Medrese eğitim, darüşşifa sağlık yapısıdır.", "C": "İkisinde de ticaret yapılmaz.", "D": "Yolcuların konakladığı yapı kervansaraydır."}, cizim=cz("karşılaştırma", "Medrese ve darüşşifa", "kod (svg)")))

S.append(Q("Mehter ile ilgili şu bilgiler verilmiştir:\n\nI. Mehterde davul, zurna, kös ve zil gibi çalgılar kullanılır.\nII. Mehter, savaşlarda askerlerin moralini yükseltirdi.\nIII. Mehter takımı ilk kez 20. yüzyılda kurulmuştur.\n\nBu bilgilerden hangileri doğrudur?",
           ["I ve II", "Yalnız I", "Yalnız III", "II ve III"], "A", "orta", "Tip1", "öncüllü + doğruluk değerlendirme", "metin", None, "a",
           "Mehter, Türklerin köklü askerî müzik geleneğidir.", "Mehterde davul, zurna, kös ve zil kullanılır (I). Mehter savaşlarda askerlerin moralini yükseltirdi (II). Mehter yüzyıllar önce Osmanlı ordusunda vardı; 20. yüzyılda kurulmamıştır (III yanlış). Cevap A.",
           {"B": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi oluşturulan bir ürünü paylaşma yollarından biri değildir?",
           ["Ürünü kimseye göstermeden dolapta saklamak", "Ürünü sınıfta sunum yaparak tanıtmak", "Ürünü okul panosunda sergilemek", "Ürünü okul gazetesinde yayımlamak"], "A", "kolay", "Tip3a", "olumsuz + paylaşma", "metin", None, "c",
           "Ürün paylaşıldığında başkaları da ondan yararlanır ve geri bildirim verir.", "Ürünü kimseye göstermeden saklamak paylaşmak değildir. Cevap A.",
           {"B": "Sunum bir paylaşma yoludur.", "C": "Pano sergisi bir paylaşma yoludur.", "D": "Okul gazetesi bir paylaşma yoludur."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Mina", "Sadaka taşı, yardım eden ile yardım alanın birbirini görmemesi için kullanılırdı.", dict(kiz=True, giysi=PAL[3], sac=2)),
                         ("Deniz", "Kervansaraylar yalnızca padişahların dinlenmesi için yapılmış saraylardı.", dict(kiz=False, giysi=PAL[1], sac=0))])
S.append(Q("Görselde iki öğrencinin Osmanlı vakıf eserleriyle ilgili söyledikleri verilmiştir.\n\nÖğrencilerin söyledikleri değerlendirildiğinde aşağıdakilerden hangisi doğrudur?",
           ["Yalnız Mina'nın söylediği doğrudur.", "Yalnız Deniz'in söylediği doğrudur.", "İkisinin söylediği de doğrudur.", "İkisinin söylediği de yanlıştır."], "A", "orta", "Tip3k", "görselli + doğruluk değerlendirme", "konuşma", f"gorseller/{T}_09.svg", "a",
           "Vakıf eserleri toplumun yararı için yapılmıştır.", "Sadaka taşı yardımlaşmayı gizli tutmak için kullanılırdı; Mina doğrudur. Kervansaraylar tüccarların ve yolcuların konakladığı yapılardır; Deniz yanlıştır. Cevap A.",
           {"B": "Kervansaraylar yolcular içindir.", "C": "Deniz'in söylediği yanlıştır.", "D": "Mina'nın söylediği doğrudur."}, cizim=cz("konuşma balonu", "Mina ve Deniz", "kod (svg)")))

S.append(Q("Osmanlı'da hat ve tezhip sanatçıları usta-çırak ilişkisiyle yetişirdi. Usta, bildiklerini yıllarca çırağına öğretir; çırak da zamanla usta olup yeni çıraklar yetiştirirdi.\n\nBu yöntem olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Sanat bilgisi ve teknikleri sonraki kuşaklara aktarılmakta zorlanırdı.", "Sanatçıların sayısı hızla artardı.", "Sanat eserleri daha ustaca yapılırdı.", "Çıraklar sanatı daha kısa sürede öğrenirdi."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Usta-çırak ilişkisi, sanatın kuşaktan kuşağa aktarılmasını sağlamıştır.", "Usta-çırak yöntemi olmasaydı sanat bilgisi yeni kuşaklara aktarılamaz, sanat zamanla kaybolabilirdi. Cevap A.",
           {"B": "Öğreten olmayınca sanatçı sayısı azalır.", "C": "Usta desteği olmadan eserlerin kalitesi düşebilir.", "D": "Öğreten usta olmadan öğrenmek zorlaşır."}))

S.append(Q("\"16. yüzyılda İstanbul'a gelen kahve kısa sürede yaygınlaştı. Kahvehaneler açıldı; insanlar burada sohbet eder, haberleşir, gölge oyunu izlerdi. Türk kahvesi kültürü ve geleneği 2013'te UNESCO Somut Olmayan Kültürel Miras Listesi'ne alındı.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Kahvehaneler Osmanlı'da sosyal hayatın önemli mekânlarından biri olmuştur.", "Kahve İstanbul'da yetiştirilmiş olabilir; çünkü kısa sürede yaygınlaşmıştır.", "Kahvehanelerde yalnızca kahve içilir, başka hiçbir şey yapılmazdı.", "Türk kahvesi kültürü bugün tamamen unutulmuş ve kaybolmuştur."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "a",
           "Kahvehaneler Osmanlı toplumunda buluşma ve eğlence yerleriydi.", "Metinde kahvehanelerde sohbet edildiği, haberleşildiği ve gölge oyunu izlendiği anlatılmaktadır. Bu, kahvehanelerin sosyal hayatın önemli mekânları olduğunu gösterir. Cevap A.",
           {"B": "Metin kahvenin İstanbul'a geldiğini söyler; yetiştirildiği yerden söz etmez. Bu ihtimal metne dayanmaz.", "C": "Metinde kahvehanelerde sohbet edildiği ve oyun izlendiği yazmaktadır.", "D": "Kahve kültürünün 2013'te UNESCO listesine alınması yaşadığını gösterir."}))

S.append(Q("Osmanlı'da kahvehanelerde ve meydanlarda hikâyeler anlatan, anlattığı kişilerin konuşmalarını taklit eden halk sanatçısına ne ad verilir?",
           ["Meddah", "Hattat", "Nakkaş", "Mimar"], "A", "kolay", "Tip4a", "kavram", "metin", None, "a",
           "Meddahlık, Osmanlı'da sözlü kültürün önemli bir parçasıdır.", "Hikâye anlatan ve kişileri taklit eden halk sanatçısı meddahtır. Cevap A.",
           {"B": "Hattat, hat sanatçısıdır.", "C": "Nakkaş, minyatür ve süsleme sanatçısıdır.", "D": "Mimar, yapıları tasarlayan kişidir."}))

G[f"{T}_13"] = sutun_grafik("Sınıfın seçtiği proje konuları", ["Mimari", "Mutfak", "Müzik", "El sanatları"], [8, 5, 4, 7], eksen="Öğrenci sayısı", ymax=10, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir sınıfta öğrencilerin Osmanlı kültürüyle ilgili seçtikleri proje konuları gösterilmiştir.\n\nMimari ve el sanatlarını seçenlerin toplamı, mutfak ve müziği seçenlerin toplamından kaç fazladır?",
           ["6", "1", "3", "9"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Grafikteki veriler gruplanarak karşılaştırılabilir.", "Mimari + el sanatları = 8 + 7 = 15. Mutfak + müzik = 5 + 4 = 9. 15 − 9 = 6. Cevap A.",
           {"B": "Mimari ile el sanatları arasındaki farktır.", "C": "El sanatları ile müzik arasındaki farktır.", "D": "Mutfak ve müziğin toplamıdır."}, cizim=cz("sütun grafik", "Proje konuları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Sergi için eserler seçilir"), ("2", "Eserlerin yanına bilgi kartları yazılır"), ("3", "?"), ("4", "Ziyaretçilerin görüşleri alınır")], yon='yatay')
S.append(Q("Görseldeki akışta, öğrencilerin hazırladıkları ürünleri paylaşmak için düzenledikleri serginin adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Sergi açılır, eserler ziyaretçilere tanıtılır", "Sergide kullanılacak konu belirlenir", "Eserler için kaynaklardan bilgi toplanır", "Sergi bitince eserler kaldırılır"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Ürün paylaşılırken tanıtılır ve geri bildirim alınır.", "Bilgi kartları yazıldıktan sonra sergi açılır ve eserler tanıtılır; ardından ziyaretçilerin görüşleri alınır. Cevap A.",
           {"B": "Konu en başta belirlenir.", "C": "Bilgi toplama, bilgi kartları yazılmadan önce yapılır.", "D": "Eserler, görüşler alındıktan sonra kaldırılır."}, cizim=cz("akış", "Sergi adımları", "kod (svg)")))

anahtar_s(S, 3762, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
