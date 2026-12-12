from s5_3_3_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = vv("V05", bant={0: "?", 1: "Bugünkü madenî paralar"})
S.append(Q("Görselin solunda Anadolu'da Manisa yakınlarındaki Sardes'te kullanılan ilk madenî paralar (sikkeler), sağında ise bugünkü madenî paralar verilmiştir.\n\nGörseldeki ilk sikkeleri kullanan medeniyet aşağıdakilerden hangisidir?",
           ["Sümerler", "Lidyalılar", "Urartular", "Asurlular"], "B", "kolay", "Tip4a", "görselli + kavram", "resim", f"gorseller/{T}_01.svg", "a",
           "Madenî parayı ilk kullanan medeniyet Lidyalılardır; başkentleri Sardes'tir.", "Sardes Lidyalıların başkentidir. Madenî parayı ilk kullananlar Lidyalılardır. Cevap B.",
           {"A": "Sümerler yazı ve tekerlekle tanınır.", "C": "Urartular su kanallarıyla tanınır.", "D": "Asurlular ticaret ve kütüphaneyle tanınır."}, cizim=cz("karşılaştırma", "İlk sikke ve bugünkü para (V05)")))

G[f"{T}_02"] = vv("V04", bant={0: "Hattuşa · Aslanlı Kapı"})
S.append(Q("Görselde Hititlerin başkenti Hattuşa'daki Aslanlı Kapı'nın canlandırması ve yanında Ali verilmiştir. Gerçek kapının iki yanında taştan oyulmuş aslan heykelleri bulunur; görselde bunlar yuvarlak kabartmalarla gösterilmiştir.\n\nGörseldeki hangi özellik Hititlerin taş işçiliğinde usta olduğuna kanıt olarak gösterilebilir?",
           ["Kapının bir şehirde bulunması", "Ali'nin kapının önünde durması", "Büyük taşlardan yapılması ve aslan kabartmaları", "Kapının üstünde gökyüzünün görünmesi"], "C", "orta", "Tip3k", "görselli + kanıt", "resim", f"gorseller/{T}_02.svg", "a",
           "Büyük taş yapılar ve kabartmalar taş işçiliği becerisini gösterir.", "Kapının büyük taş bloklardan yapılması ve üzerindeki aslan kabartmaları, Hititlerin taşı işlemede usta olduğunu gösterir. Cevap C.",
           {"A": "Bulunduğu yer ustalığı göstermez.", "B": "Ali ölçek için görseldedir.", "D": "Gökyüzü yapıyla ilgili değildir."}, cizim=cz("sahne", "Aslanlı Kapı (V04)")))

G[f"{T}_03"] = vv("V07", bant=V07B)
S.append(Q("Görseldeki şemada Mezopotamya dairesinde zigurat ve kanun steli, Anadolu dairesinde aslanlı kapı ve sikke, kesişim alanında kil tablet ve buğday vardır. Şemada her buluş, onu ilk ortaya koyan medeniyetin bölgesine yerleştirilmiştir. Arda şemaya \"tekerleğin icadı\" bilgisini eklemek istemektedir.\n\nArda bu bilgiyi şemanın hangi bölümüne eklemelidir?",
           ["Mezopotamya bölümüne", "Anadolu bölümüne", "Kesişim (ortak) bölümüne", "Şemanın dışına"], "A", "orta", "Tip4c", "görselli + sınıflama", "şema", f"gorseller/{T}_03.svg", "a",
           "Tekerlek Sümerlerin, yani Mezopotamya'nın katkısıdır.", "Tekerleği Mezopotamya'daki Sümerler icat etmiştir. Bu nedenle Mezopotamya bölümüne eklenmelidir. Cevap A.",
           {"B": "Tekerlek Anadolu'da icat edilmemiştir.", "C": "Şemada katkıyı yapan bölgeye göre yerleştirme yapılmıştır.", "D": "Tekerlek ortak mirasın önemli bir parçasıdır."}, cizim=cz("Venn", "Mezopotamya ve Anadolu (V07)")))

G[f"{T}_04"] = vv("V10", bant={0: "Asur kralının kil tablet kütüphanesi"})
S.append(Q("Görselde Asurlu bir kralın Ninova'da kurdurduğu kütüphane canlandırılmıştır. Kral, ülkesinin farklı yerlerindeki tabletlerin kopyalarını yaptırarak bu kütüphanede toplatmıştır.\n\nBu bilgilere dayanarak ileri sürülebilecek en uygun varsayım aşağıdakilerden hangisidir?",
           ["Asurlular yazıyı hiç kullanmamış olabilir.", "Asurlular kil tabletleri yalnızca süs için yapmış olabilir.", "Asurlular kitapları kâğıda basmış olabilir.", "Asurlular bilgiyi toplamaya ve korumaya önem vermiş olabilir."], "D", "orta", "Tip3c", "görselli + varsayım", "resim", f"gorseller/{T}_04.svg", "a",
           "Kütüphaneler bilgiyi toplamak ve korumak için kurulur.", "Tabletlerin kopyalanıp bir yerde toplanması, Asurluların bilgiyi toplamaya ve korumaya önem verdiğini düşündürür. Cevap D.",
           {"A": "Tabletler yazılıdır.", "B": "Tabletlerde bilgi vardır.", "C": "O dönemde kâğıt ve matbaa yoktu."}, cizim=cz("sahne", "Tablet kütüphanesi (V10)")))

G[f"{T}_05"] = vv("V11", isaret={0: "1", 1: "2"})
S.append(Q("Haritada 1 numara Mezopotamya'daki Asur şehrini, 2 numara Kayseri'deki Kültepe'yi göstermektedir.\n\nHaritaya göre Kültepe, Asur şehrinin hangi yönündedir?",
           ["Kuzeybatı", "Güneydoğu", "Güney", "Doğu"], "A", "orta", "Tip4b", "görselli + yön", "harita", f"gorseller/{T}_05.svg", "b",
           "Harita üzerinde yön, pusula gülüne göre belirlenir.", "Kültepe, Asur şehrinin hem kuzeyinde hem batısındadır; yani kuzeybatısındadır. Cevap A.",
           {"B": "Bu, Kültepe'ye göre Asur'un yönüdür.", "C": "Kültepe daha kuzeydedir.", "D": "Kültepe batıdadır."}, cizim=cz("harita", "Asur-Kültepe yolu (V11)")))

G[f"{T}_06"] = vv("V02")
S.append(Q("Görselde Sümerlerin kullandığı kil tablet ve kalem verilmiştir. Araştırmacılar, Sümerlerin yazıyı ilk olarak tapınaklara getirilen buğday, hayvan gibi ürünlerin kaydını tutmak için kullandığını düşünmektedir.\n\nBuna göre yazının ortaya çıkmasında aşağıdakilerden hangisinin etkisi olmuştur?",
           ["Savaşların tamamen sona ermesi", "İnsanların göçebe hayata dönmesi", "Ekonomik hayatın gelişip kayıt tutma ihtiyacının doğması", "Tekerleğin kullanılmaz hâle gelmesi"], "C", "orta", "Tip3e", "görselli + neden", "resim", f"gorseller/{T}_06.svg", "a",
           "İhtiyaçlar buluşların ortaya çıkmasını sağlar.", "Ürünlerin artması, bunların kaydını tutma ihtiyacını doğurmuştur. Yazı bu ihtiyaçtan ortaya çıkmıştır. Cevap C.",
           {"A": "Metinde savaştan söz edilmez.", "B": "Sümerler yerleşik bir toplumdur.", "D": "Tekerlek kullanılmaya devam etmiştir."}, cizim=cz("nesne", "Kil tablet (V02)")))

G[f"{T}_07"] = karsilastir(("Asurlular", ["Kültepe'de ticaret merkezi kurdu.", "Anadolu'ya kumaş ve kalay sattı.", "Anlaşmaları tabletlere yazdı."]), ("Lidyalılar", ["Madenî parayı kullandı.", "Ticaret yollarını geliştirdi.", "Sardes'i ticaret şehri yaptı."]))
S.append(Q("Görselde Asurlular ve Lidyalılarla ilgili bazı bilgiler verilmiştir.\n\nBu bilgilere göre iki medeniyetin benzer yönü aşağıdakilerden hangisidir?",
           ["İkisinin de madenî para basması", "İkisinin de Anadolu'da kurulması", "İkisinin de zigurat yapması", "İkisinin de ticarete önem vermesi"], "D", "orta", "Tip3f", "görselli + benzerlik", "kart", f"gorseller/{T}_07.svg", "b",
           "Benzerlik, iki tarafta da ortak olan özelliktir.", "Asurlular ticaret merkezi kurmuş, Lidyalılar ticaret yollarını geliştirip parayı kullanmıştır. İkisi de ticarete önem vermiştir. Cevap D.",
           {"A": "Madenî parayı yalnız Lidyalılar kullanmıştır.", "B": "Asurlular Mezopotamya'da kurulmuştur.", "C": "Zigurat Sümerlere aittir."}, cizim=cz("karşılaştırma", "Asurlular ve Lidyalılar", "kod (svg)")))

S.append(Q("Kayseri'deki Kültepe ile ilgili şu bilgiler verilmiştir:\n\nI. Asurlu tüccarların ticaret merkezlerinden biridir.\nII. Anadolu'nun en eski yazılı belgeleri burada bulunmuştur.\nIII. Sümerlerin en büyük ziguratı buradadır.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "b",
           "Kültepe, Asur ticaret kolonilerinin merkezidir; tabletleri Anadolu'nun en eski yazılı belgeleridir.", "I ve II doğrudur. Ziguratlar Mezopotamya'dadır (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

G[f"{T}_09"] = sutun_grafik("Müze gezisinde en çok fotoğraflanan eser", ["Aslanlı Kapı", "Sümer tableti", "Lidya sikkesi", "Zigurat maketi"], [14, 10, 8, 6], eksen="Fotoğraf sayısı", ymax=16, adim=2, deger_yaz=True)
S.append(Q("Bir sınıf müze gezisinde eserlerin fotoğraflarını çekmiştir. Grafikte her eserin kaç kez fotoğraflandığı verilmiştir.\n\nGrafiğe göre Anadolu medeniyetlerine ait eserlerin toplam fotoğraf sayısı kaçtır?",
           ["14", "22", "24", "38"], "B", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_09.svg", "b",
           "Aslanlı Kapı Hititlere, sikke Lidyalılara aittir; tablet ve zigurat Sümerlerindir.", "Anadolu eserleri: Aslanlı Kapı (14) ve Lidya sikkesi (8). 14 + 8 = 22. Cevap B.",
           {"A": "Yalnız Aslanlı Kapı alınmıştır.", "C": "Aslanlı Kapı ile Sümer tableti toplanmıştır.", "D": "Bu, bütün fotoğrafların sayısıdır."}, cizim=cz("sütun grafiği", "14-10-8-6", "kod (svg)")))

S.append(Q("Hititler, savaşta yendikleri ya da ilişki kurdukları toplumların tanrılarını da kendi tanrıları arasına almıştır. Bu nedenle \"bin tanrılı halk\" olarak anılmışlardır.\n\nBu bilgilerden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Hititler farklı kültürlere karşı hoşgörülü davranmıştır.", "Hititler başka toplumlarla hiçbir ilişki kurmamıştır.", "Hititler yalnızca tek bir tanrıya inanmıştır.", "Hititler yendikleri toplumların inançlarını yasaklamıştır."], "A", "zor", "Tip3j", "uzun şıklı + bağlam", "metin", None, "a",
           "Başka toplumların inançlarını kabul etmek hoşgörünün göstergesidir.", "Hititlerin başka toplumların tanrılarını da kabul etmesi, farklı kültürlere hoşgörüyle yaklaştıklarını gösterir. Cevap A.",
           {"B": "Başka toplumlarla ilişki kurmuşlardır.", "C": "Çok tanrılıdırlar.", "D": "İnançları yasaklamamış, benimsemişlerdir."}))

S.append(Q("Lidyalıların madenî parayı neden kullanmaya başladığı konusunda iki tarihçi farklı düşünmektedir. Birinci tarihçiye göre amaç ticareti kolaylaştırmaktır. İkinci tarihçiye göre amaç askerlere ve memurlara ödeme yapmaktır.\n\nBu durumdan çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Tarihçilerden biri mutlaka yalan söylemektedir.", "Lidyalılar madenî para kullanmamıştır.", "Paranın hiçbir işe yaramadığı anlaşılmaktadır.", "Aynı tarihî gelişme farklı biçimlerde yorumlanabilir."], "D", "orta", "Tip3g", "bağlam + bakış açısı", "metin", None, "c",
           "Tarihî olaylar farklı bakış açılarıyla yorumlanabilir.", "İki tarihçi aynı gelişmeyi farklı nedenlerle açıklamıştır. Bu, tarihî gelişmelerin farklı yorumlanabileceğini gösterir. Cevap D.",
           {"A": "Farklı yorum yapmak yalan söylemek değildir.", "B": "İki tarihçi de Lidyalıların para kullandığını kabul etmektedir.", "C": "İki görüşte de paranın işe yaradığı söylenmektedir."}))

S.append(Q("Ziguratlar, Mezopotamya'nın en bilinen yapılarıdır.\n\nZiguratlarla ilgili aşağıdakilerden hangisi söylenemez?",
           ["Sümerler tarafından yapılmıştır.", "Hititler tarafından Hattuşa'da yapılmıştır.", "Tapınak olarak kullanılmıştır.", "Gökyüzünü gözlemek için kullanılmıştır."], "B", "kolay", "Tip3a", "bilgi + olumsuz", "metin", None, "a",
           "Ziguratlar Mezopotamya'daki Sümerlere aittir.", "Ziguratları Sümerler yapmış; tapınak, gözlem yeri, ambar ve okul olarak kullanmıştır. Hattuşa'da zigurat yoktur. Cevap B.",
           {"A": "Ziguratları Sümerler yapmıştır.", "C": "Tapınak olarak kullanılmıştır.", "D": "Gözlem yeri olarak da kullanılmıştır."}, kok_tipi="olumsuz"))

G[f"{T}_13"] = akis([("1", "Tüccar kumaşı eşeklere yükledi"), ("2", "?"), ("3", "Kumaşı gümüşle değiştirdi"), ("4", "Anlaşmayı tablete yazdı")])
S.append(Q("Görselde Asurlu bir tüccarın Anadolu ile yaptığı ticaretin aşamaları verilmiştir.\n\nSoru işaretli aşamaya aşağıdakilerden hangisi yazılmalıdır?",
           ["Tabletleri kütüphaneye verdi", "Zigurata çıkıp gökyüzünü izledi", "Kervanla Kültepe'ye yolculuk etti", "Kumaşı Mezopotamya'da sattı"], "C", "kolay", "Tip3i", "görselli + aşama", "şema", f"gorseller/{T}_13.svg", "b",
           "Asurlu tüccarlar kervanlarla Anadolu'ya gelmiştir.", "Yüklenen kumaşın Anadolu'da gümüşle değiştirilebilmesi için önce Kültepe'ye taşınması gerekir. Cevap C.",
           {"A": "Bu, anlaşma yazıldıktan sonra olabilir.", "B": "Ticaretle ilgili değildir.", "D": "Kumaş Anadolu'da değiştirilmiştir."}, cizim=cz("akış", "Asur ticareti aşamaları", "kod (svg)")))

S.append(Q("Öğretmen, Anadolu medeniyetlerini merkezlerinin bulunduğu bugünkü illerle eşleştirmelerini istemiştir.\n\nAşağıdaki eşleştirmelerden hangisi doğrudur?",
           ["Lidyalılar – Van", "Hititler – Çorum", "Urartular – Manisa", "Frigler – Kayseri"], "B", "orta", "Tip2a", "eşleştirme + bilgi", "metin", None, "b",
           "Hattuşa Çorum'da, Sardes Manisa'da, Tuşpa Van'da, Gordion Ankara'dadır.", "Hititlerin başkenti Hattuşa, Çorum'un Boğazkale ilçesindedir. Cevap B.",
           {"A": "Lidyalıların merkezi Sardes, Manisa'dadır.", "C": "Urartuların merkezi Tuşpa, Van'dadır.", "D": "Friglerin merkezi Gordion, Ankara'dadır."}))

yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
