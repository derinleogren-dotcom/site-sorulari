from s6_3_3_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vv("V01", isaret=N(6), bant={0: ""})
S.append(OQ("Haritada Türk-İslam tarihinde önemli bazı şehirler numaralarla, bir savaşın yapıldığı yer ise kırmızı daireyle gösterilmiştir. 1 Kaşgar ve 2 Balasagun, Karahanlıların merkezleridir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kırmızı daireyle gösterilen yerde 751 yılında yapılan savaşın adını ve bu savaşın hangi iki taraf arasında yapıldığını yazınız.", "Talas Savaşı (2). Abbasiler ile Çin arasında yapılmıştır (2).", 4, "a"),
             ("b", "Haritadaki 5 numaralı şehir Gazne'dir. Bu şehri merkez yapan Türk-İslam devletini ve bu devletin Hindistan seferleriyle tanınan hükümdarını yazınız.", "Gazneliler (2), Gazneli Mahmut (2).", 4, "a"),
             ("c", "Bu savaştan sonra Türkler ile Araplar arasındaki ilişkilerin nasıl değiştiğini açıklayınız.", "Türklerin de yardımıyla Abbasiler kazanmış, Türk-Arap ilişkileri dostça bir yöne girmiş (2), Türkler İslamiyet'i daha yakından tanımaya ve kabul etmeye başlamıştır (2).", 4, "b")],
            "orta", "K5", f"gorseller/{T}_01.svg", "harita", "Harita, olayların ve devletlerin yerini gösterir.", "", cizim=cz("harita", "Merkezler (V01)")))

G[f"{T}_02"] = v07(["Türkler eski geleneklerinin hepsini bıraktı.", "Bazı gelenekler sürdü, bazı alanlar değişti.", "Yalnızca ibadetler değişti."])
S.append(OQ("Görselde Zeynep, Emre ve Defne, İslamiyet'in kabulünden sonra Türklerin hayatındaki değişimle ilgili yorumlarını kısaca söylemektedir. Yorumların tamamı şöyledir:\n\nZeynep: \"Türkler İslamiyet'i kabul edince eski geleneklerinin hepsini bıraktı.\"\nEmre: \"Türkler bazı geleneklerini sürdürdü, bazı alanlarda ise değişim oldu.\"\nDefne: \"İslamiyet Türklerin yalnızca ibadetlerini etkiledi.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi öğrencinin yorumu tarihsel bilgilerle desteklenir? Nedenini açıklayınız.", "Emre (2). Türkler misafirperverlik, büyüklere saygı gibi gelenekleri sürdürmüş; yazı, mezar, mimari gibi alanlarda ise değişim yaşanmıştır (2).", 4, "ç"),
             ("b", "Zeynep ve Defne'nin yorumlarını çürüten birer örnek yazınız.", "Zeynep için sürdürülen bir gelenek (4): misafirperverlik, ata binicilik, büyüklere saygı, kümbetlerin çadırı andırması. Defne için ibadet dışında bir değişim (4): Arap alfabesi, Hicri takvim, kümbet, medrese, kervansaray, sultan unvanı, Arapça ve Farsça kelimeler.", 8, "ç")],
            "orta", "K13", f"gorseller/{T}_02.svg", "konuşma", "Değişim ve süreklilik birlikte değerlendirilir.", "", cizim=cz("sınıf sahnesi", "Üç yorum (V07)")))

G[f"{T}_03"] = vv("V04", bant={0: "1040", 1: "Talas Savaşı", 2: "1069", 3: "Divanü Lügati't-Türk yazıldı", 4: "1088", 5: "İsfahan Ulu Camii kubbesi", 6: "1114", 7: "Ribat-ı Şerif Kervansarayı"})
S.append(OQ("Can, Türk-İslam tarihine ait bazı olaylarla bir zaman şeridi hazırlamıştır. Can'ın zaman şeridinde iki hata vardır. Hatalardan biri bir yılda, diğeri bir eser adındadır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Zaman şeridindeki iki hatayı bulunuz ve her birinin doğrusunu yazınız.", "Talas Savaşı 1040'ta değil 751'de yapılmıştır (4). 1069'da yazılan eser Divanü Lügati't-Türk değil Kutadgu Bilig'dir (4); \"Divanü Lügati't-Türk 1069'da değil 1072-1074'te yazılmıştır\" biçimindeki düzeltme de tam puan alır. Hatayı bulup doğrusunu yazmayan cevap her hata için 2 puan alır.", 8, "a"),
             ("b", "1069 yılında yazılan eserin yazarını ve konusunu yazınız.", "Yusuf Has Hacib (2); devlet yönetimi, iyi bir yönetici ve mutluluğa ulaşmanın yolları (2).", 4, "a")],
            "orta", "K1", f"gorseller/{T}_03.svg", "şema", "Zaman şeridindeki bilgiler kaynaklarla kontrol edilir.", "", cizim=cz("zaman şeridi", "Can'ın şeridi (V04)")))

G[f"{T}_04"] = vv("V11", isaret=N(4), bant={0: "İftar sofrası", 1: "Bayram şekeri", 2: "Ramazan pidesi", 3: "Cami"})
S.append(OQ("Görselde numaralı dört resim verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Resimlerden ibadet yeri olanın numarasını yazınız. Bu yapının İslamiyet'ten sonra Türk şehirlerindeki işlevini açıklayınız.", "4 numara, cami (2). İbadet yeri olmasının yanında insanların bir araya geldiği, çevresinde medrese, çarşı gibi yapıların kurulduğu, şehrin merkezini oluşturan yapıdır (4).", 6, "ç"),
             ("b", "Diğer üç resimdeki geleneklerin ortak noktasını yazınız. Bu geleneklerden birinin günümüzde nasıl yaşatıldığını ve topluma etkisini açıklayınız.", "Ortak nokta: Ramazan ayı ve Ramazan Bayramı ile ilgilidir; İslamiyet'in kabulüyle Türk kültürüne girmiştir (2). Günümüz örneği ve etkisi (4): iftar sofralarında aile ve komşuların bir araya gelmesi, bayramda büyüklerin ziyaret edilip şeker ikram edilmesi; dayanışmayı ve aile bağlarını güçlendirir.", 6, "c")],
            "orta", "K15", f"gorseller/{T}_04.svg", "resim", "İslamiyet'in kabulüyle oluşan gelenekler günümüzde de yaşamaktadır.", "", cizim=cz("görsel dizi", "Ramazan gelenekleri (V11)")))

G[f"{T}_05"] = balonlar([("Burak", "Kaşgarlı Mahmut, Divanü Lügati't-Türk'ü Türklere Arapça öğretmek için yazdı.", dict(kiz=False, giysi=PAL[1], sac=0))])
S.append(OQ("Görselde Burak'ın Divanü Lügati't-Türk ile ilgili söyledikleri verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Burak'ın bilgisi doğru mudur? Gerekçenizle açıklayınız.", "Hayır (2). Eser, Araplara Türkçe öğretmek için yazılmış Türkçe-Arapça bir sözlüktür (4).", 6, "a"),
             ("b", "Böyle bir eserin XI. yüzyılda yazılmasını dönemin koşullarıyla ilişkilendiriniz.", "Selçuklular İslam dünyasında güçlenmiş, Türkler siyasi ve askerî bakımdan önem kazanmıştır (3). Bu nedenle Arapların Türkleri ve Türkçeyi tanıma ihtiyacı artmıştır (3).", 6, "b")],
            "orta", "K2", f"gorseller/{T}_05.svg", "konuşma", "Bir eserin amacı, yazıldığı dönemin koşullarıyla birlikte değerlendirilir.", "", cizim=cz("konuşma balonu", "Burak'ın bilgisi", "kod (svg)")))

S.append(OQ("İslamiyet'in kabulünden sonra Türk şehirlerinde yeni yapı türleri yaygınlaşmıştır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "İslamiyet'in kabulünden sonra yaygınlaşan ÜÇ yapı türü yazınız ve her birinin işlevini bir cümleyle açıklayınız.", "Her yapı 4 puan: yapı adı (2), doğru işlev (2). Cami: ibadet ve toplanma yeri. Medrese: eğitim kurumu. Kervansaray: yolcu ve tüccarların konakladığı yapı. Kümbet / türbe: mezar yapısı. İmaret: yoksullara yemek verilen yer. Darüşşifa: hastane. Çeşme, hamam da kabul edilir.", 12, "ç")],
            "kolay", "K7", None, "metin", "Yeni yapılar yeni ihtiyaçlarla ortaya çıkar.", ""))

G[f"{T}_07"] = kartlar([("Kaynak 1", "Orhun Yazıtları (Kök Türk harfleriyle yazılmış taş yazıtlar)", {}), ("Kaynak 2", "Kutadgu Bilig (Karahanlı döneminde yazılmış eser)", {}), ("Kaynak 3", "Arap harfleriyle yazılmış bir Büyük Selçuklu sikkesi", {})], sutun=3, baslik="Kaynaklar")
S.append(OQ("Elif, Büyük Selçuklularda hükümdarın hangi unvanı kullandığını bir kaynaktan öğrenmek istemektedir. Kartlarda üç kaynak verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Elif'in kullanması gereken kaynağı seçiniz ve seçiminizi gerekçelendiriniz.\nSeçtiğim kaynak: ______  Dayandığım ipucu: ______", "Kaynak 3, Büyük Selçuklu sikkesi (3). Sikkelerde hükümdarın adı ve unvanı (sultan) yazılıdır; kaynak Büyük Selçuklulara aittir (3).", 6, "a"),
             ("b", "Diğer iki kaynağın Elif'in amacına neden uygun olmadığını açıklayınız.", "Orhun Yazıtları Kök Türk dönemine aittir, Selçuklulardan önce yazılmıştır (3). Kutadgu Bilig Karahanlı döneminde yazılmıştır; Büyük Selçuklu hükümdarının unvanını doğrudan göstermez (3).", 6, "a")],
            "orta", "K4", f"gorseller/{T}_07.svg", "kart", "Kaynak, araştırılan dönem ve konuya uygun seçilir.", "", cizim=cz("kaynak kartları", "Elif'in kaynakları", "kod (svg)")))

S.append(OQ("Aşağıda İslamiyet'in kabulüyle Türklerin hayatındaki bir değişim, model olarak verilmiştir.\n\nModel: Mezar geleneği · Önce: Kurgan · Sonra: Kümbet ve türbe\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de modele uygun olarak, mezar geleneği dışındaki İKİ alan için \"Alan · Önce · Sonra\" biçiminde birer değişim yazınız. Her değişimin Türk toplumuna bir etkisini de ekleyiniz.", "Her değişim 8 puan: alan (2), önce (2), sonra (2), etki (2). Örnekler: Yazı · Kök Türk alfabesi · Arap alfabesi (İslam dünyasındaki eserler okunabildi). Takvim · 12 Hayvanlı Türk Takvimi · Hicri takvim de kullanıldı. Unvan · Kağan · Sultan. Eğitim · ailede ve obada eğitim · medrese. Yaşam · çadır, otağ · şehir, kervansaray. Modeldeki mezar örneğini tekrarlayan şema puan almaz.", 16, "ç")],
            "zor", "K18", None, "metin", "Değişim, önceki ve sonraki durumların karşılaştırılmasıyla anlaşılır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
