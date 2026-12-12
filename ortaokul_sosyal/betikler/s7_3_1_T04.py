from s7_3_1_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = v01()
S.append(Q("Haritada Osmanlı Devleti'nin topraklarının genişleme aşamaları renklerle temsilî olarak gösterilmiştir. Yeşil alanlar 3. dönemde Osmanlı topraklarına katılan Macaristan ile Mısır, Suriye ve Irak çevresini göstermektedir.\n\nHaritaya göre 3. dönemde Osmanlı topraklarına katılan yerler hangi kıtalarda bulunmaktadır?",
           ["Avrupa, Asya ve Afrika", "Yalnızca Avrupa", "Yalnızca Asya", "Amerika ve Avrupa"], "A", "orta", "Tip3j", "harita + okuma", "harita", f"gorseller/{T}_01.svg", "c",
           "Haritadan bilgi toplanırken renkler ve konumlar birlikte okunur.", "Macaristan Avrupa'da, Suriye ve Irak Asya'da, Mısır Afrika'dadır. Cevap A.",
           {"B": "Mısır Afrika'da, Suriye ve Irak Asya'dadır.", "C": "Macaristan Avrupa'da, Mısır Afrika'dadır.", "D": "Haritada Amerika kıtası yoktur."}, cizim=cz("harita", "Genişleme (V01)")))

G[f"{T}_02"] = v03()
S.append(Q("Haritada oklar Anadolu'dan Rumeli'ye yapılan göçleri, ok uçlarındaki evler yeni kurulan köyleri göstermektedir. 1 numaralı nokta Edirne'yi, 2 numaralı nokta Bursa'yı göstermektedir.\n\nBu haritayı inceleyen bir öğrencinin, gösterilen politika hakkında sorabileceği en uygun soru aşağıdakilerden hangisidir?",
           ["Osmanlı Devleti Anadolu'dan Rumeli'ye neden aileler yerleştirmiştir?", "Bursa'nın bugünkü nüfusu kaçtır?", "Edirne'de hangi yemekler meşhurdur?", "Karadeniz'in en derin noktası neresidir?"], "A", "kolay", "Tip2a", "harita + soru sorma", "harita", f"gorseller/{T}_02.svg", "b",
           "Kaynağa dayanarak sorulan soru, kaynağın gösterdiği konuyla ilgili olmalıdır.", "Harita iskân politikasını göstermektedir. Bu politikanın nedenini sormak, kaynağa dayanan en uygun sorudur. Cevap A.",
           {"B": "Bugünkü nüfus haritadaki politikayla ilgili değildir.", "C": "Yemekler haritadaki politikayla ilgili değildir.", "D": "Haritada Karadeniz'in derinliğiyle ilgili bir bilgi yoktur."}, cizim=cz("harita", "İskân (V03)")))

G[f"{T}_03"] = v06()
S.append(Q("Haritada Osmanlı topraklarından geçen İpek yolu ve Baharat yolu ile bu yollar üzerindeki kervansaraylar gösterilmiştir.\n\nTicaret yolları üzerinde kervansaraylar yapılmasının en önemli sonucu aşağıdakilerden hangisidir?",
           ["Tüccarların güvenle konaklayabilmesi ve ticaretin canlanması", "Ticaret yollarının tamamen kapanması", "Tüccarların bu yolları kullanmaktan vazgeçmesi", "Şehirlerde tarımın sona ermesi"], "A", "kolay", "Tip3b", "harita + sonuç", "harita", f"gorseller/{T}_03.svg", "d",
           "Kervansaraylar ticaret yollarının güvenliğini ve canlılığını artırmıştır.", "Kervansaraylar tüccarların ve hayvanlarının konakladığı, mallarının korunduğu yerlerdir. Bu, ticaretin gelişmesini sağlamıştır. Cevap A.",
           {"B": "Kervansaraylar yolları canlandırır.", "C": "Güvenli konaklama tüccarları yollara çeker.", "D": "Kervansaraylar tarımla ilgili değildir."}, cizim=cz("harita", "Ticaret yolları (V06)")))

G[f"{T}_04"] = v08(("1", "2", "3"))
S.append(Q("Görselde Osmanlı Devleti'ndeki loncalarda meslek eğitiminin basamakları numaralarla gösterilmiştir. Mesleğe yeni başlayan kişi 1 numaralı basamakta, mesleğin en deneyimli kişisi 3 numaralı basamaktadır.\n\n2 numaralı basamaktaki kişiye ne ad verilir?",
           ["Kalfa", "Çırak", "Usta", "Sipahi"], "A", "kolay", "Tip2b", "görselli + bilgi", "resim", f"gorseller/{T}_04.svg", "c",
           "Lonca düzeninde meslek çıraklıktan kalfalığa, kalfalıktan ustalığa ilerler.", "1 numaralı basamak çırak, 2 numaralı basamak kalfa, 3 numaralı basamak ustadır. Cevap A.",
           {"B": "Çırak 1 numaralı basamaktadır.", "C": "Usta 3 numaralı basamaktadır.", "D": "Sipahi tımar sistemindeki atlı askerdir."}, cizim=cz("basamak", "Çırak-kalfa-usta (V08)")))

G[f"{T}_05"] = kartlar([("Tanım", "Esnaf ve zanaatkârların meslek kurallarını belirleyen, üretimin kalitesini ve fiyatları denetleyen örgüt", {})], sutun=1, numara=False, baslik="Kavram kartı")
S.append(Q("Görseldeki kartta Osmanlı Devleti'nin ekonomik ve toplumsal hayatıyla ilgili bir kavramın tanımı verilmiştir.\n\nBu tanım aşağıdaki kavramlardan hangisine aittir?",
           ["Lonca", "Tımar", "Divan", "Donanma"], "A", "kolay", "Tip4b", "görselli + kavram", "kart", f"gorseller/{T}_05.svg", "c",
           "Loncalar Osmanlı'da esnafın örgütlenmesini sağlamıştır.", "Esnaf ve zanaatkârları düzenleyen örgüt loncadır. Cevap A.",
           {"B": "Tımar, toprak gelirlerinin sipahilere verilmesidir.", "C": "Divan, devlet işlerinin görüşüldüğü meclistir.", "D": "Donanma, savaş gemilerinin bütünüdür."}, cizim=cz("kart", "Kavram kartı", "kod (svg)")))

G[f"{T}_06"] = tablo_svg(["", "İfade"], [["1", "Bursa 1326 yılında Osmanlılar tarafından alınmıştır."], ["2", "Osmanlı'nın en başarılı padişahı Fatih Sultan Mehmet'tir."], ["3", "Preveze Deniz Savaşı 1538 yılında yapılmıştır."], ["4", "Osmanlı dönemi tarihin en güzel dönemidir."], ["5", "Mohaç Meydan Muharebesi 1526 yılında yapılmıştır."]], genis=[50, 760], ust="Öğrencinin notları")
S.append(Q("Bir öğrenci Osmanlı tarihiyle ilgili notlarını tabloya yazmıştır. Öğrenci, notlarını \"kaynaklarla doğrulanabilen bilgi\" ve \"kişisel görüş\" olarak ayırmak istemektedir.\n\nHangi numaralı ifadeler kaynaklarla doğrulanabilen bilgidir?",
           ["1, 3 ve 5", "2 ve 4", "1, 2 ve 3", "3, 4 ve 5"], "A", "orta", "Tip3e", "tablolu + sınıflama", "tablo", f"gorseller/{T}_06.svg", "ç",
           "Bilgi kanıtla doğrulanabilir; görüş kişiden kişiye değişir.", "Bursa'nın alınma yılı, Preveze ve Mohaç'ın tarihleri kaynaklarla doğrulanabilir. \"En başarılı\" ve \"en güzel\" ifadeleri kişisel görüştür. Cevap A.",
           {"B": "2 ve 4 kişisel görüştür.", "C": "2 kişisel görüştür.", "D": "4 kişisel görüştür."}, cizim=cz("tablo", "Notlar", "kod (svg)")))

S.append(Q("Osmanlı Devleti'nin Rumeli'deki politikalarıyla ilgili şu bilgiler verilmiştir:\n\nI. Osmanlı Devleti Rumeli'ye geçtikten sonra iskân politikası uygulamıştır.\nII. Osmanlı Devleti fethettiği yerlerde yerel halkın kendi dinini ve geleneklerini sürdürmesine izin vermiştir.\nIII. Osmanlı Devleti Rumeli'ye Anadolu'dan hiç insan yerleştirmemiştir.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "orta", "Tip1", "öncüllü + doğruluk değerlendirme", "metin", None, "ç",
           "İskân ve istimalet politikaları Rumeli'de birlikte uygulanmıştır.", "Rumeli'de iskân politikası uygulanmıştır (I). Halkın dinine ve geleneklerine saygı gösterilmiştir (II). Anadolu'dan Rumeli'ye Türkmen aileleri yerleştirildiği için III yanlıştır. Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

S.append(Q("Bir öğrenci, Osmanlı Devleti'nin politikalarıyla ilgili bulduğu bir kaynağın güvenilir olup olmadığını değerlendirmektedir.\n\nAşağıdakilerden hangisi öğrencinin bu değerlendirmede sorması gereken sorulardan biri değildir?",
           ["Kaynağın kapağı hangi renktedir?", "Kaynağı kim yazmıştır?", "Kaynak ne zaman yazılmıştır?", "Kaynaktaki bilgiler başka kaynaklarla uyumlu mudur?"], "A", "kolay", "Tip3a", "olumsuz + doğruluk değerlendirme", "metin", None, "ç",
           "Kaynağın güvenilirliği yazarına, zamanına ve diğer kaynaklarla uyumuna bakılarak değerlendirilir.", "Kapağın rengi, kaynaktaki bilginin doğruluğu hakkında hiçbir şey söylemez. Cevap A.",
           {"B": "Yazarın kim olduğu güvenilirliği etkiler.", "C": "Kaynağın yazıldığı zaman önemlidir.", "D": "Bilgilerin diğer kaynaklarla uyumu güvenilirliği gösterir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Defne", "Bu aileler Rumeli'ye yerleştirildiğinde devlet bundan ne kazandı?", dict(kiz=True, giysi=PAL[4], sac=1)), ("Ozan", "Bence o aileler çok mutluydu.", dict(kiz=False, giysi=PAL[0], sac=2)), ("Melis", "Rumeli'de daha önce hiç köy yoktu.", dict(kiz=True, giysi=PAL[2], sac=0))])
S.append(Q("Öğretmen sınıfa şu kaynağı okumuştur: \"Osmanlı Devleti, Rumeli'de fethettiği yerlere Anadolu'dan Türkmen aileleri yerleştirmiştir.\" Görselde üç öğrencinin bu kaynağı dinledikten sonra söyledikleri verilmiştir.\n\nHangi öğrenci kaynağa dayanarak bir araştırma sorusu sormuştur?",
           ["Defne", "Ozan", "Melis", "Ozan ve Melis"], "A", "orta", "Tip3k", "görselli + soru sorma", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Kaynağa dayalı soru, kaynaktaki bilgiden yola çıkarak yeni bilgiye ulaşmayı amaçlar.", "Defne, kaynaktaki yerleştirme bilgisinden yola çıkarak bu politikanın devlete katkısını sormuştur. Ozan görüş bildirmiş, Melis ise dayanaksız bir yargıda bulunmuştur. Cevap A.",
           {"B": "Ozan soru sormamış, görüş bildirmiştir.", "C": "Melis soru sormamış, kaynakta olmayan bir yargı bildirmiştir.", "D": "İkisi de soru sormamıştır."}, cizim=cz("konuşma balonu", "Üç öğrenci", "kod (svg)")))

S.append(Q("Osmanlı Devleti tımar sisteminde, devlete ait toprakların vergi gelirini sipahilere vermiştir. Sipahiler bu gelirle hem geçinmiş hem de savaş için atlı asker yetiştirmiştir.\n\nTımar sistemi uygulanmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Devlet asker yetiştirmek için hazineden çok daha fazla para harcamak zorunda kalırdı.", "Devletin atlı asker sayısı kendiliğinden artardı.", "Köylülerin toprağı işlemesine gerek kalmazdı.", "Devletin hazinesindeki para artardı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "d",
           "Tımar sistemi, devlete hazineden para harcamadan büyük bir ordu sağlamıştır.", "Tımar olmasaydı askerlerin masrafları doğrudan hazineden karşılanmak zorunda kalırdı. Cevap A.",
           {"B": "Sistem olmadan asker yetiştirmek zorlaşırdı.", "C": "Toprağın işlenmesi her durumda gereklidir.", "D": "Asker masrafları hazineden karşılanınca hazine azalır."}))

S.append(Q("\"Akdeniz'de denizcilik yapan Barbaros Hayreddin, 1519'da Cezayir'i Osmanlı Devleti'ne bağladı. Daha sonra Osmanlı donanmasının komutanı oldu ve 1538'de Preveze'de Haçlı donanmasını yendi.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Osmanlı Devleti deneyimli denizcileri devlet hizmetine alarak deniz gücünü artırmıştır.", "Barbaros Hayreddin, Osmanlı'nın bütün kara savaşlarını da tek başına kazanmış ve orduyu yönetmiştir.", "Barbaros Hayreddin'in donanmasındaki gemilerin çoğu Cezayir'de yapılmış olabilir; çünkü Cezayir bir kıyı şehridir.", "Osmanlı Devleti Cezayir'e hiç ilgi göstermemiş, bölgeyi başka bir devlete bırakmıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "d",
           "Deneyimli denizcilerin devlet hizmetine alınması donanmayı güçlendirmiştir.", "Barbaros Hayreddin Cezayir'i Osmanlı'ya bağlamış, donanma komutanı olmuş ve Preveze'de zafer kazanmıştır. Bu, Osmanlı'nın denizcilerden yararlanarak deniz gücünü artırdığını gösterir. Cevap A.",
           {"B": "Metin yalnızca deniz başarılarından söz eder; bu bir abartıdır.", "C": "Metinde gemilerin nerede yapıldığına dair bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Metne göre Cezayir Osmanlı'ya bağlanmıştır."}))

S.append(Q("Savaş gemilerinin yapıldığı ve onarıldığı yere ne ad verilir?",
           ["Tersane", "Kervansaray", "Medrese", "Bedesten"], "A", "kolay", "Tip4a", "kavram", "metin", None, "c",
           "Tersaneler donanmanın güçlenmesini sağlamıştır.", "Gemilerin yapıldığı ve onarıldığı yer tersanedir. Cevap A.",
           {"B": "Kervansaray, tüccarların konakladığı yapıdır.", "C": "Medrese, eğitim yapılan yerdir.", "D": "Bedesten, değerli malların satıldığı kapalı çarşıdır."}))

G[f"{T}_13"] = sutun_grafik("Bir kervansarayda konaklayan kervan sayısı (temsilî)", ["İlkbahar", "Yaz", "Sonbahar", "Kış"], [20, 35, 40, 15], eksen="Kervan sayısı", ymax=45, adim=5, deger_yaz=True)
S.append(Q("Grafikte bir kervansarayda bir yıl boyunca konaklayan kervan sayısı mevsimlere göre temsilî olarak gösterilmiştir.\n\nEn çok kervanın konakladığı mevsim ile en az kervanın konakladığı mevsim arasındaki fark kaçtır?",
           ["25", "40", "15", "20"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Fark, en büyük değerden en küçük değerin çıkarılmasıyla bulunur.", "En çok sonbaharda (40), en az kışın (15) kervan konaklamıştır. 40 − 15 = 25. Cevap A.",
           {"B": "Sonbaharın değeridir.", "C": "Kışın değeridir.", "D": "Sonbahar ile ilkbahar arasındaki farktır."}, cizim=cz("sütun grafik", "Kervanlar", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Boğaza Rumeli Hisarı yaptırılır"), ("2", "Büyük toplar döktürülür"), ("3", "?"), ("4", "Şehir fethedilir")], yon='yatay')
S.append(Q("Görseldeki akışta İstanbul'un fethi için yapılan bazı hazırlıklar ve fetih sırasıyla gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Gemiler karadan yürütülerek Haliç'e indirilir", "Bursa fethedilir", "Preveze Deniz Savaşı yapılır", "Mısır seferi düzenlenir"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Olaylar kronolojik sıraya göre dizilir.", "Rumeli Hisarı ve toplardan sonra kuşatma sırasında gemiler karadan Haliç'e indirilmiş, ardından şehir fethedilmiştir. Cevap A.",
           {"B": "Bursa 1326'da, yani çok daha önce alınmıştır.", "C": "Preveze 1538'de, fetihten sonradır.", "D": "Mısır seferi 1516-1517'de, fetihten sonradır."}, cizim=cz("akış", "Fetih hazırlıkları", "kod (svg)")))

anahtar_s(S, 3744, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
