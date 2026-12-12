from s6_2_3_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = vv("V01", isaret=N(6), bant={0: ""}, isaret_ok=V01_OK)
S.append(Q("Haritada numaralarla gösterilen ülkelerin tamamı, 1993'te kurulan Türk kültür teşkilatı TÜRKSOY'un kurucu üyeleridir.\n\nBu ülkelerden başkenti Taşkent olan ülke hangi numarayla gösterilmiştir?",
           ["5", "3", "4", "6"], "A", "orta", "Tip2a", "görselli + tanıma", "harita", f"gorseller/{T}_01.svg", "a",
           "Özbekistan'ın başkenti Taşkent'tir.", "5 numaralı ülke Özbekistan'dır; başkenti Taşkent'tir. Cevap A.",
           {"B": "3 numara Kazakistan'dır; başkenti Astana'dır.", "C": "4 numara Kırgızistan'dır; başkenti Bişkek'tir.", "D": "6 numara Türkmenistan'dır; başkenti Aşkabat'tır."}, cizim=cz("harita", "Türk devletleri (V01)")))

G[f"{T}_02"] = vv("V04", isaret=N(6), bant={i: "" for i in range(6)})
S.append(Q("Görseldeki kartlarda Türk dünyasında ortak olan bazı kültür unsurları gösterilmiştir.\n\nKartlardan hangisi Türk dünyasında konuklara ikram edilen ve sohbet sırasında içilen ortak bir içeceğe ait unsuru göstermektedir?",
           ["5", "1", "3", "6"], "A", "kolay", "Tip4c", "görselli + yorum", "kart", f"gorseller/{T}_02.svg", "a",
           "Çay ikramı Türk dünyasında konukseverliğin ortak bir simgesidir.", "5 numaralı kartta çay takımı vardır. Çay ikramı konuk ağırlama ve sohbet geleneğinin parçasıdır. Cevap A.",
           {"B": "1 numaralı kartta halı vardır; el sanatıdır.", "C": "3 numaralı kartta davul ve zurna vardır; müzikle ilgilidir.", "D": "6 numaralı kartta otağ vardır; konut ve yaşam biçimiyle ilgilidir."}, cizim=cz("kartlar", "Ortak kültür unsurları (V04)")))

G[f"{T}_03"] = vv("V02", isaret=N(5), bant={0: ""})
S.append(Q("Haritada Ankara'dan Türk devletlerinin başkentlerine uzanan uçuş çizgileri gösterilmiştir.\n\nBu harita Türkiye'nin Türk dünyasıyla hangi iş birliğini anlatan bir sunumda kullanılmaya en uygundur?",
           ["Öğrencilerin ve sanatçıların karşılıklı ziyaretleri", "Türk devletleri arasındaki ortak televizyon yayınları", "Türk devletlerinde ortak ders kitaplarının hazırlanması", "Türk devletleri arasında kara yoluyla yük taşımacılığı"], "A", "orta", "Tip3e", "görselli + dönüştürme", "harita", f"gorseller/{T}_03.svg", "b",
           "Bir görsel, anlattığı bağlamdan kopmadan farklı bir sunuma uyarlanabilir.", "Haritada başkentler arasındaki uçuşlar gösterilmiştir. Bu, insanların karşılıklı ziyaretlerini, örneğin öğrenci ve sanatçı değişimini anlatmaya uygundur. Cevap A.",
           {"B": "Haritadaki çizgiler uçuşları gösterir; yayınlar uçakla taşınmaz.", "C": "Ders kitabı hazırlığı uçuş haritasıyla anlatılmaz.", "D": "Çizgiler hava yolunu gösterir; kara yolu değildir."}, cizim=cz("harita", "Uçuş yayları (V02)")))

G[f"{T}_04"] = vv("V05")
S.append(Q("Görselde Türk devletlerini temsil eden renkli bayrakçıkların bulunduğu bir masanın çevresinde temsilciler bir araya gelmiştir. Toplantıda, bir yıl boyunca Türk dünyasının kültür ve sanat etkinliklerine ev sahipliği yapacak şehrin belirlenmesi konuşulmaktadır.\n\nBu toplantıyı düzenleyen kuruluş aşağıdakilerden hangisi olabilir?",
           ["TÜRKSOY", "TRT Avaz", "Büyük Öğrenci Projesi", "Türk Hava Kurumu"], "A", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_04.svg", "a",
           "TÜRKSOY her yıl bir şehri Türk Dünyası Kültür Başkenti seçer.", "Türk Dünyası Kültür Başkenti seçimini TÜRKSOY yapar; örneğin 2013'te Eskişehir seçilmiştir. Cevap A.",
           {"B": "TRT Avaz bir televizyon kanalıdır; şehir seçmez.", "C": "Büyük Öğrenci Projesi bir eğitim programıdır.", "D": "Türk Hava Kurumu havacılıkla ilgili bir kurumdur."}, cizim=cz("sahne", "Toplantı (V05)")))

G[f"{T}_05"] = vv("V08", isaret={i: "" for i in range(5)}, bant={0: ""})
S.append(Q("Görselde Türkiye'den yapılan bir televizyon yayınının Türk devletlerine ulaştığı gösterilmiştir. Ekranda davul ve zurna çalınmaktadır.\n\nBu yayının Türk dünyasına en önemli katkısı aşağıdakilerden hangisidir?",
           ["Halkların birbirinin müziğini ve kültürünü tanıması", "Türk devletlerinin ortak bir dil kullanmaya başlaması", "Bütün ülkelerde aynı yemeklerin yapılması", "Ülkeler arasındaki ticaretin artması"], "A", "kolay", "Tip4d", "görselli + değerlendirme", "resim", f"gorseller/{T}_05.svg", "b",
           "Ortak yayınlar halkların birbirinin kültürünü tanımasına katkı sağlar.", "Yayında Türk dünyasının müziği tanıtılmaktadır. Bu, halkların birbirinin kültürünü tanımasını sağlar. Cevap A.",
           {"B": "Yayın dilleri yakınlaştırabilir ama tek bir ortak dil getirmez.", "C": "Yayın yemek kültürünü tanıtabilir ama her ülkede aynı yemek yapılmasını sağlamaz.", "D": "Ekranda müzik yayını vardır; ticaretle ilgili değildir."}, cizim=cz("ekran + harita", "Ortak yayın (V08)")))

G[f"{T}_06"] = tablo_svg(["No", "Ülke", "Başkent"], [["1", "Azerbaycan", "Bakü"], ["2", "Kazakistan", "Astana"], ["3", "Kırgızistan", "Taşkent"], ["4", "Türkmenistan", "Aşkabat"]], genis=[100, 450, 450], ust="Kaan'ın tablosu")
S.append(Q("Kaan, TÜRKSOY üyesi bazı ülkeleri ve başkentlerini bir tabloya yazmıştır.\n\nTablonun hangi satırında hata yapılmıştır?",
           ["3", "1", "2", "4"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_06.svg", "a",
           "Kırgızistan'ın başkenti Bişkek, Özbekistan'ın başkenti Taşkent'tir.", "Kırgızistan'ın başkenti Bişkek'tir; Taşkent Özbekistan'ın başkentidir. Cevap A.",
           {"B": "Azerbaycan'ın başkenti Bakü'dür.", "C": "Kazakistan'ın başkenti Astana'dır.", "D": "Türkmenistan'ın başkenti Aşkabat'tır."}, cizim=cz("tablo", "Ülke-başkent", "kod (svg)")))

S.append(Q("Dede Korkut hikâyeleriyle ilgili şu ifadeler verilmiştir:\n\nI. Türk dünyasının ortak edebî eserlerindendir.\nII. Yalnızca Türkiye'de bilinir ve okunur.\nIII. Türk dünyasının ortak kültürel mirasının bir parçasıdır.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I ve III"], "D", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Dede Korkut hikâyeleri Türk dünyasının ortak mirasıdır.", "Dede Korkut hikâyeleri ortak edebî eserdir (I) ve ortak kültürel mirasın parçasıdır (III). Bu hikâyeler Azerbaycan, Kazakistan ve diğer Türk devletlerinde de bilinir; II yanlıştır. Cevap D.",
           {"A": "III de doğrudur.", "B": "II yanlıştır.", "C": "II yanlıştır."}))

S.append(Q("Ülkeler eğitim, kültür, sanat ve yayın gibi alanlarda kültürel iş birliği yapabilir.\n\nAşağıdakilerden hangisi kültürel iş birliğine örnek DEĞİLDİR?",
           ["İki ülkenin gümrük vergilerini artırması", "Ortak bir film festivali düzenlenmesi", "Öğrenci değişim programı yapılması", "Ortak bir sözlük hazırlanması"], "A", "kolay", "Tip3a", "olumsuz + kavram", "metin", None, "a",
           "Kültürel iş birlikleri dil, sanat, eğitim ve yayın alanlarındaki ortak çalışmalardır.", "Gümrük vergileri ekonomiyle ilgilidir ve vergileri artırmak iş birliği değildir. Cevap A.",
           {"B": "Film festivali sanat alanında iş birliğidir.", "C": "Öğrenci değişimi eğitim alanında iş birliğidir.", "D": "Ortak sözlük dil alanında iş birliğidir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Can", "Nevruz yalnızca Türkiye'de kutlanan bir bayramdır.", dict(giysi=PAL[0], sac=1)),
                         ("Zeynep", "Nevruz; Azerbaycan, Kazakistan ve Kırgızistan gibi birçok Türk devletinde de kutlanır.", dict(kiz=True, giysi=PAL[1], sac=2))])
S.append(Q("Görselde Can ve Zeynep'in Nevruz hakkında söyledikleri verilmiştir.\n\nHangi öğrencinin ifadesi doğrudur ve bu ifadeden çıkarılabilecek doğru sonuç nedir?",
           ["Zeynep · Türk dünyasının ortak gelenekleri vardır.", "Can · Türk dünyasının ortak gelenekleri vardır.", "Zeynep · Türk devletlerinin bütün gelenekleri tamamen aynıdır.", "Can · Nevruz yalnızca Türkiye'de kutlanır."], "A", "orta", "Tip3k", "görselli + yorum", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Bir bilgiden sonuç çıkarılırken abartıya kaçılmamalıdır.", "Zeynep doğru söylemiştir. Nevruz'un birçok Türk devletinde kutlanması ortak gelenekler olduğunu gösterir. Cevap A.",
           {"B": "Sonuç doğrudur, ancak doğru ifade Can'a değil Zeynep'e aittir.", "C": "Zeynep'in ifadesi doğrudur ama bütün geleneklerin tamamen aynı olduğunu göstermez.", "D": "Can'ın ifadesi yanlıştır."}, cizim=cz("konuşma balonu", "Nevruz görüşleri", "kod (svg)")))

S.append(Q("Türk devletlerinde konuşulan diller aynı dil ailesindendir. Bu yüzden bu dillerde pek çok ortak kelime vardır.\n\nBu diller arasında hiç ortak kelime olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Halkların birbirinin şarkılarını ve hikâyelerini anlamasının zorlaşması", "Ortak destanların her ülkede daha kolay anlaşılması", "Türk devletlerinin bütün ortak geleneklerini hemen unutması", "Ortak yayınların izleyici sayısının artması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "b",
           "Ortak dil, kültürel iletişimi kolaylaştırır.", "Ortak kelimeler halkların birbirini anlamasını kolaylaştırır. Bunlar olmasaydı şarkıları ve hikâyeleri anlamak zorlaşırdı. Cevap A.",
           {"B": "Ortak kelimeler olmasaydı destanları anlamak kolaylaşmaz, zorlaşırdı.", "C": "Gelenekler yalnızca dile bağlı değildir; hepsi hemen unutulmaz.", "D": "Ortak kelime olmasaydı yayınları anlamak zorlaşır, izleyici artmazdı."}))

S.append(Q("TÜRKSOY her yıl Türk dünyasından bir şehri \"Türk Dünyası Kültür Başkenti\" seçer. Örneğin 2013 yılında Eskişehir bu unvanı almıştır.\n\nBu uygulamanın amacını en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Her yıl bir şehrin tarihini, sanatını ve geleneklerini Türk dünyasına tanıtmak ve kültürel bağları güçlendirmek.", "Her yıl bir şehri seçerek o şehre yeni yollar, köprüler ve büyük alışveriş merkezleri yapılmasını sağlamak.", "Seçilen şehirde Türk devletlerinin ticaret anlaşmalarını imzalayarak aralarındaki ekonomik iş birliğini artırmak.", "Seçilen şehrin yalnızca kendi kültürünü tanıtmasını ve diğer Türk devletlerinin kültürüne yer vermemesini sağlamak."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "b",
           "Kültür başkenti uygulaması şehirlerin kültürünü tanıtarak bağları güçlendirir.", "Seçilen şehirde yıl boyunca kültür ve sanat etkinlikleri yapılır, şehrin tarihi ve gelenekleri Türk dünyasına tanıtılır. Cevap A.",
           {"B": "Unvanın amacı yatırım değil, kültürel tanıtımdır.", "C": "Uygulama ekonomik değil kültürel bir iş birliğidir.", "D": "Etkinliklerde Türk dünyasının farklı kültürleri de yer alır."}))

S.append(Q("Bir toplumun dili, gelenekleri, sanatı ve yaşam biçimi gibi maddi ve manevi değerlerinin bütünü bir kavramla ifade edilir.\n\nBu kavram aşağıdakilerden hangisidir?",
           ["Kültür", "Ekonomi", "Nüfus", "İklim"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Kültür, bir toplumun maddi ve manevi değerlerinin bütünüdür.", "Dil, gelenek, sanat ve yaşam biçimi kültürün ögeleridir. Cevap A.",
           {"B": "Ekonomi, üretim ve tüketimle ilgilidir.", "C": "Nüfus, insan sayısıdır.", "D": "İklim, uzun süreli hava koşullarıdır."}))

G[f"{T}_13"] = sutun_grafik("Türk Dünyası Haftası'nda okunan kitaplar", ["6/A", "6/B", "6/C", "6/D"], [18, 24, 12, 30], eksen="Kitap sayısı", ymax=35, adim=5, deger_yaz=True)
S.append(Q("Grafikte Türk Dünyası Haftası'nda şubelerin okuduğu Türk dünyası hikâye kitaplarının sayısı verilmiştir.\n\nEn çok kitap okuyan şube ile en az kitap okuyan şube arasındaki fark kaçtır?",
           ["18", "12", "6", "30"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Grafikte en büyük ve en küçük değer bulunup çıkarılır.", "En çok 6/D (30), en az 6/C (12) okumuştur. 30 − 12 = 18. Cevap A.",
           {"B": "Bu 6/C'nin okuduğu kitap sayısıdır.", "C": "Bu 6/D ile 6/B arasındaki farktır.", "D": "Bu 6/D'nin okuduğu kitap sayısıdır."}, cizim=cz("sütun grafiği", "Okunan kitaplar", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Ortak geçmiş"), ("2", "Ortak dil ve gelenek"), ("3", "?"), ("4", "Güçlü kültürel bağlar")], yon='yatay')
S.append(Q("Görseldeki akışta Türk dünyasındaki kültürel bağların nasıl güçlendiği gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Kültürel iş birlikleri", "Ortak geçmiş", "Güçlü kültürel bağlar", "Ortak dil ve gelenek"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "b",
           "Ortak geçmiş ve ortak kültür, iş birlikleriyle güçlenir.", "Ortak geçmiş ve ortak dil, kültürel iş birliklerini kolaylaştırır; iş birlikleri de bağları güçlendirir. Cevap A.",
           {"B": "Ortak geçmiş akışın ilk kutusudur.", "C": "Güçlü kültürel bağlar akışın sonucudur; son kutudadır.", "D": "Ortak dil ve gelenek ikinci kutudadır."}, cizim=cz("akış", "Kültürel bağlar", "kod (svg)")))

anahtar_s(S, 2302, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
