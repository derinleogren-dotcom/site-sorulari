from s5_3_1_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = vv("V18", bant={0: "Elif", 1: "Emre"})
S.append(Q("Görselde Elif ve Emre, ilindeki tarihî ahşap evleri ve camiyi tanıtan bir sergi hazırlamak için fotoğraf çekmektedir.\n\nElif ve Emre'nin şu anda yaptığı çalışma aşağıdakilerden hangisidir?",
           ["Ürünü ziyaretçilerle paylaşma", "Ürün için görsel malzeme toplama", "Tarihî yapıları onarma", "Sergiyi değerlendirme"], "B", "kolay", "Tip3i", "görselli + aşama", "resim", f"gorseller/{T}_01.svg", "b",
           "Ürün oluşturmadan önce gerekli bilgi ve görseller toplanır.", "Elif ve Emre sergi için fotoğraf çekmektedir. Bu, ürün için görsel malzeme toplamaktır. Sergi henüz hazırlanmamış ve paylaşılmamıştır. Cevap B.",
           {"A": "Sergi henüz hazırlanmamıştır.", "C": "Görselde onarım yoktur.", "D": "Sergi henüz yapılmamıştır."}, cizim=cz("sahne", "Tarihî sokak (V18)")))

G[f"{T}_02"] = vv("V07", bant={0: "Nine", 1: "Elif"})
S.append(Q("Görselde ninesi Elif'e ebru sanatını öğretmektedir. Elif, öğrendiklerini okulundaki arkadaşlarıyla paylaşmak istemektedir.\n\nElif'in bu amaçla yapabileceği en uygun çalışma aşağıdakilerden hangisidir?",
           ["Yaptığı ebru kâğıtlarını kimseye göstermeden saklamak", "Ebru yapmayı yalnızca kendisi için sürdürmek", "Sınıfında ebru yapımını adım adım gösterdiği bir etkinlik düzenlemek", "Ebru malzemelerini satın alıp evde biriktirmek"], "C", "orta", "Tip3h", "görselli + karar", "resim", f"gorseller/{T}_02.svg", "c",
           "Somut olmayan miras, öğrenilip başkalarıyla paylaşıldıkça yaşar.", "Elif'in ebru yapımını sınıfta göstermesi, öğrendiklerini arkadaşlarıyla paylaşmasıdır. Diğer seçeneklerde paylaşım yoktur. Cevap C.",
           {"A": "Saklamak paylaşmak değildir.", "B": "Yalnızca kendisi için yapmak paylaşmak değildir.", "D": "Malzeme biriktirmek paylaşım değildir."}, cizim=cz("sahne", "Nine ebru öğretiyor (V07)")))

G[f"{T}_03"] = vv("V14", bant={0: "Usta", 1: "Can"})
S.append(Q("Görselde Can, bir hat atölyesinde ustasından hat sanatını öğrenmektedir.\n\nUsta ile Can arasındaki bu öğrenme biçimi aşağıdakilerden hangisidir?",
           ["Usta-çırak ilişkisi", "Uzaktan eğitim", "Kitaptan kendi kendine öğrenme", "Müze gezisi"], "A", "kolay", "Tip4a", "görselli + kavram", "resim", f"gorseller/{T}_03.svg", "a",
           "Geleneksel sanatlar usta-çırak ilişkisiyle kuşaktan kuşağa aktarılır.", "Can, ustasının yanında çalışarak hat sanatını öğrenmektedir. Bu, geleneksel sanatların aktarıldığı usta-çırak ilişkisidir. Cevap A.",
           {"B": "Can ustasıyla aynı ortamdadır.", "C": "Can ustasından öğrenmektedir.", "D": "Görselde müze yoktur, atölye vardır."}, cizim=cz("sahne", "Hat atölyesi (V14)")))

G[f"{T}_04"] = vv("V19", bant={0: "Nine", 1: "Zeynep", 2: ["Bu desenler neyi anlatıyor?", "Ben de öğrenip", "tanıtmak istiyorum."]})
S.append(Q("Görselde Zeynep, kilim dokuyan ninesine sorular sormaktadır. Zeynep, öğrendiklerini kullanarak kilim dokuma geleneğini tanıtan bir ürün hazırlamak istemektedir.\n\nAşağıdaki ürünlerden hangisi bu geleneği en iyi tanıtır?",
           ["Evdeki bütün eşyaların ve mobilyaların listesini içeren bir defter", "Kilimin yalnızca satış fiyatını ve ölçülerini gösteren bir etiket", "Ninesinin hiç yer almadığı, pazardan alınacakları gösteren bir liste", "Ninesiyle yaptığı görüşmeyi ve kilim desenlerinin anlamlarını içeren bir tanıtım videosu"], "D", "orta", "Tip3k", "görselli + ürün seçimi", "resim", f"gorseller/{T}_04.svg", "b",
           "Ürün, miras ögesini ve önemini anlatan bilgileri içermelidir.", "Görüşme ve desenlerin anlamları, kilim dokuma geleneğini ve önemini anlatır; video da bunu başkalarına ulaştırır. Diğer seçenekler geleneği tanıtmaz. Cevap D.",
           {"A": "Eşya listesi geleneği tanıtmaz.", "B": "Fiyat etiketi geleneği anlatmaz.", "C": "Alışveriş listesi mirasla ilgili değildir."}, cizim=cz("sahne", "Kilim dokuma (V19)")))

G[f"{T}_05"] = vv("V20", isaret=N4, bant={0: "Geleneksel Sanatlarımız Sergisi", 1: "Halı dokuma", 2: "Tezhip", 3: "Ebru", 4: "Hat"})
S.append(Q("Görselde okul panosunda hazırlanan bir sergi verilmiştir.\n\nSergideki dört eserin ortak özelliği aşağıdakilerden hangisidir?",
           ["Hepsi tarihî yapılardır.", "Hepsi kuşaktan kuşağa aktarılan geleneksel sanatlarla ilgilidir.", "Hepsi yalnızca bir ilimizde yapılır.", "Hepsi doğal miras ögesidir."], "B", "orta", "Tip4d", "görselli + ortak özellik", "resim", f"gorseller/{T}_05.svg", "a",
           "Halı dokuma, tezhip, ebru ve hat geleneksel Türk sanatlarıdır.", "Sergideki eserler halı dokuma, tezhip, ebru ve hat sanatlarına aittir. Bu sanatların bilgi ve becerisi kuşaktan kuşağa aktarılır. Cevap B.",
           {"A": "Eserlerin hiçbiri yapı değildir.", "C": "Bu sanatlar birçok ilde yapılır.", "D": "Bunlar kültürel mirastır, doğal miras değildir."}, cizim=cz("pano", "Sanatlar sergisi (V20)")))

G[f"{T}_06"] = kavram("Kale tanıtım projemiz", [("Konu", "Tarihî kale"), ("Çıkarım", "Geçmişimizi anlatır"), ("Ürün", "Tanıtım videosu"), ("Paylaşım", "Okul internet sitesi")])
S.append(Q("Görselde bir öğrenci grubunun ortak miras projesini özetleyen kavram haritası verilmiştir.\n\nHaritadaki hangi dal, grubun oluşturduğu ürünü başkalarına ulaştırma çalışmasını göstermektedir?",
           ["Konu", "Çıkarım", "Ürün", "Paylaşım"], "D", "kolay", "Tip4b", "görselli + aşama", "şema", f"gorseller/{T}_06.svg", "c",
           "Ürünü paylaşmak, onu başkalarına ulaştırmaktır.", "Paylaşım dalında videonun okul internet sitesinde yayımlanacağı yazmaktadır; bu, ürünün başkalarına ulaştırılmasıdır. Cevap D.",
           {"A": "Konu, seçilen miras ögesidir.", "B": "Çıkarım, mirasın önemine dair yargıdır.", "C": "Ürün, hazırlanan çalışmadır."}, cizim=cz("kavram haritası", "Kale projesi", "kod (svg)")))

G[f"{T}_07"] = tablo_svg(["Miras ögesi", "Bulunduğu il"], [["Safranbolu evleri", "Karabük"], ["Sümela Manastırı", "Trabzon"], ["Selimiye Camii", "Edirne"], ["Ani Ören Yeri", "Kars"]], genis=[520, 480], ust="Somut miras ögeleri ve illeri")
S.append(Q("Tabloda bazı somut kültürel miras ögeleri ve bulundukları iller verilmiştir.\n\nTablodaki miras ögelerinden hangisi Karadeniz kıyısında bulunan bir ilimizdedir?",
           ["Safranbolu evleri", "Selimiye Camii", "Sümela Manastırı", "Ani Ören Yeri"], "C", "orta", "Tip5d", "tablolu + bilgi", "tablo", f"gorseller/{T}_07.svg", "a",
           "Trabzon, Karadeniz kıyısındaki bir ilimizdir.", "Sümela Manastırı Trabzon'dadır ve Trabzon Karadeniz kıyısındadır. Karabük'ün denize kıyısı yoktur; Edirne ve Kars Karadeniz kıyısında değildir. Cevap C.",
           {"A": "Karabük'ün denize kıyısı yoktur.", "B": "Edirne Karadeniz kıyısında değildir.", "D": "Kars'ın denize kıyısı yoktur."}, cizim=cz("tablo", "Miras ögeleri ve iller", "kod (svg)")))

G[f"{T}_08"] = sutun_grafik("Ailesinden gelenek öğrenen öğrenci sayısı", ["Masal", "Türkü", "Yöresel yemek", "El sanatı"], [12, 8, 15, 5], eksen="Öğrenci sayısı", ymax=16, adim=2)
S.append(Q("Bir okulda öğrencilere ailelerinden hangi geleneği öğrendikleri sorulmuştur. Grafikte sonuçlar verilmiştir. Okul yönetimi, en az öğrenilen gelenek türünü yaşatmak için bir etkinlik düzenleyecektir.\n\nGrafiğe göre okul yönetiminin düzenlemesi en uygun olan etkinlik aşağıdakilerden hangisidir?",
           ["Yaşlı ustaların öğrencilere geleneksel el sanatlarını öğrettiği bir atölye", "Okulda bir masal anlatma yarışması", "Yöresel yemeklerin tanıtıldığı bir şenlik", "Türkü söyleme gecesi"], "A", "orta", "Tip5c", "grafikli + karar", "grafik", f"gorseller/{T}_08.svg", "c",
           "Grafikteki en düşük değer, en çok desteklenmesi gereken alanı gösterir.", "En az öğrenilen gelenek el sanatıdır (5 öğrenci). Bu nedenle el sanatlarını öğreten bir atölye en uygun etkinliktir. Cevap A.",
           {"B": "Masal 12 öğrenciyle çok öğrenilmiştir.", "C": "Yöresel yemek en çok öğrenilendir.", "D": "Türkü en az öğrenilen değildir."}, cizim=cz("sütun grafiği", "12-8-15-5", "kod (svg)")))

G[f"{T}_09"] = akis([("1", "İlimizdeki mirası seç."), ("2", "Çıkarım yap."), ("3", "Ürünü oluştur."), ("4", "Ürünü paylaş.")])
S.append(Q("Görselde ortak miras ürünü hazırlamanın adımları verilmiştir. Selin, mahallesindeki tarihî çeşmeyi seçmiş ve \"Bu çeşme eski mahalle yaşamını gösteriyor.\" demiştir. Ardından çeşmeyi tanıtan bir afiş hazırlamış ama afişi çantasında unutmuştur.\n\nSelin'in tamamlamadığı adım hangisidir?",
           ["1", "2", "3", "4"], "D", "kolay", "Tip3f", "görselli + eksik adım", "şema", f"gorseller/{T}_09.svg", "c",
           "Hazırlanan ürün paylaşılmadan çalışma tamamlanmaz.", "Selin mirası seçmiş (1), çıkarım yapmış (2) ve afişi hazırlamıştır (3). Afiş çantada kaldığı için ürünü paylaşmamıştır (4). Cevap D.",
           {"A": "Selin çeşmeyi seçmiştir.", "B": "Selin çıkarım yapmıştır.", "C": "Selin afişi hazırlamıştır."}, cizim=cz("akış", "Ürün adımları", "kod (svg)")))

S.append(Q("Bir öğrenci, somut olmayan kültürel miras ögelerine örnekler yazmıştır:\n\nI. Nevruz kutlamaları\nII. Hıdrellez şenlikleri\nIII. Galata Kulesi\n\nBu örneklerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + sınıflama", "metin", None, "a",
           "Kutlama ve şenlikler somut olmayan, yapılar somut kültürel mirastır.", "Nevruz (I) ve Hıdrellez (II) geleneksel kutlamalardır; somut olmayan mirastır. Galata Kulesi (III) bir yapıdır; somut mirastır. Cevap B.",
           {"A": "II de somut olmayan mirastır.", "C": "Galata Kulesi somut mirastır.", "D": "Galata Kulesi somut mirastır."}))

S.append(Q("Ortak miras ögeleri, toplumu oluşturan insanları ortak değerlerde buluşturur.\n\nAşağıdakilerden hangisi ortak mirasın toplumu bir arada tutmasına örnektir?",
           ["Mahallede herkesin birlikte katıldığı geleneksel bir şenlikte komşuların bir araya gelmesi", "Bir öğrencinin tarihî bir kalenin fotoğrafını tek başına çekip telefonunda saklaması", "Bir ailenin eski bir halıyı evinin deposunda yıllarca kimseye göstermeden tutması", "Bir kişinin müzedeki eserleri izlerken kimseyle konuşmadan hızlıca dolaşıp çıkması"], "A", "orta", "Tip3c", "uzun şıklı + bağlam", "metin", None, "a",
           "Ortak gelenekler insanları bir araya getirir ve birlik duygusunu güçlendirir.", "Geleneksel şenlikte komşuların bir araya gelmesi, ortak mirasın insanları buluşturduğunu gösterir. Diğer seçeneklerde bir araya gelme yoktur. Cevap A.",
           {"B": "Tek başına yapılan bir çalışmadır.", "C": "Halı kimseyle paylaşılmamıştır.", "D": "Bir araya gelme yoktur."}))

S.append(Q("Bir öğrenci, ilindeki somut kültürel miras ögelerinin listesini hazırlamaktadır.\n\nAşağıdakilerden hangisinin bu listede yer alması YANLIŞ olur?",
           ["Tarihî çeşme", "Eski bir han", "Kale surları", "Âşıklık geleneği"], "D", "kolay", "Tip3a", "olumsuz + sınıflama", "metin", None, "a",
           "Gelenekler somut olmayan kültürel mirastır.", "Âşıklık, saz eşliğinde şiir söyleme geleneğidir; somut olmayan mirastır. Çeşme, han ve kale surları yapıdır; somut mirastır. Cevap D.",
           {"A": "Çeşme bir yapıdır.", "B": "Han bir yapıdır.", "C": "Kale surları bir yapıdır."}, kok_tipi="olumsuz"))

S.append(Q("Bir ilde bakırcılık yapan ustaların sayısı yıllar içinde azalmıştır. Belediye, bu el sanatının unutulmaması için ustaların eğitmen olduğu ücretsiz kurslar açmıştır. Kurslara katılan gençler bakır işlemeyi öğrenmiş ve ürettikleri eşyaları sergilemiştir.\n\nBu bilgilerden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["El sanatları artık yalnızca makinelerle yapılmalıdır.", "Gençler geleneksel sanatlarla ilgilenmez.", "Somut olmayan miras ögeleri öğretilerek yaşatılabilir.", "Bakırcılık yalnızca bir ilde yapılabilir."], "C", "orta", "Tip3j", "bağlam + sonuç çıkarma", "metin", None, "a",
           "Geleneksel beceriler öğretildikçe yeni kuşaklara aktarılır.", "Ustalar azalınca açılan kurslar sayesinde gençler bakır işlemeyi öğrenmiştir. Bu, somut olmayan mirasın öğretilerek yaşatılabileceğini gösterir. Cevap C.",
           {"A": "Metinde makine kullanımından söz edilmez.", "B": "Gençler kurslara katılmıştır.", "D": "Bakırcılık farklı illerde de yapılır."}))

S.append(Q("Okulunuzda ortak miras ögelerini tanıtan bir sergi düzenlenecektir. Sergiye görme engelli bir arkadaşınız da gelecektir.\n\nÜrününüzün bu arkadaşınıza da ulaşması için yapabileceğiniz en uygun çalışma aşağıdakilerden hangisidir?",
           ["Ürünü sesli anlatımla ve dokunarak incelenebilecek bir maketle desteklemek", "Ürüne yalnızca küçük yazılar eklemek", "Ürünü renkli fotoğraflarla doldurmak", "Arkadaşınızın sergiye gelmemesini istemek"], "A", "orta", "Tip3l", "bağlam + karar", "metin", None, "c",
           "Ürünler herkesin ulaşabileceği biçimde paylaşılmalıdır.", "Sesli anlatım ve dokunarak incelenebilen maket, görme engelli arkadaşın ürünü tanımasını sağlar. Yazı ve fotoğraflar tek başına yeterli olmaz. Cevap A.",
           {"B": "Küçük yazılar görme engelli kişiye ulaşmaz.", "C": "Fotoğraflar görülemez.", "D": "Bu davranış dışlayıcıdır."}))

yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
