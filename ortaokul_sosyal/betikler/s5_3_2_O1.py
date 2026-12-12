from s5_3_2_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vv("V01", bant={0: "Çatalhöyük (Konya)"})
S.append(OQ("Görselde Konya'daki Çatalhöyük yerleşiminin canlandırması verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görseldeki evlerin İKİ yapı özelliğini yazınız.", "Evler bitişiktir; dış duvarlarda kapı ve pencere yoktur; girişler damdan merdivenle yapılır; evler kerpiçtendir; evler arasında sokak yoktur. Her doğru özellik 2 puan.", 4, "a"),
             ("b", "Evlerin bu biçimde yapılmasının nedenlerine ilişkin İKİ varsayım yazınız.", "Örnekler: yabani hayvanlardan korunmak; dış tehlikelere ve sellere karşı güvenlik; ısının korunması; yerleşimin sıkışık olması ve dayanışma; ortak duvarla malzemeden tasarruf. Akla yatkın, görsele dayanan her varsayım 4 puan.", 8, "c")],
            "orta", "K15", f"gorseller/{T}_01.svg", "görsel", "Yapı biçimleri, toplumların ihtiyaçlarını ve yaşayışını yansıtır.", "", cizim=cz("sahne", "Çatalhöyük evleri (V01)")))

G[f"{T}_02"] = vv("V02", bant={0: "Göbeklitepe (Şanlıurfa)"})
S.append(OQ("Görselde Şanlıurfa'daki Göbeklitepe'nin canlandırması verilmiştir. Zeynep bu görsele bakarak şöyle demiştir:\n\n\"Göbeklitepe, insanların inanç amacıyla bir araya geldiği bir yer olmalı.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görselde Zeynep'in yorumunu destekleyen İKİ ipucu yazınız.", "Taşların dairesel düzende dizilip ortak bir alan oluşturması; T biçimli büyük dikilitaşlar; taşlardaki hayvan kabartmaları; ortadaki iki büyük dikilitaş. Her ipucu 3 puan.", 6, "a"),
             ("b", "Göbeklitepe tarım yaygınlaşmadan önce avcı-toplayıcılar tarafından yapılmıştır. Bu bilginin tarihe bakışımızı nasıl değiştirdiğini açıklayınız.", "Önceden büyük yapıların yerleşik toplumlarca yapıldığı düşünülüyordu; Göbeklitepe avcı-toplayıcıların da büyük yapılar yapabildiğini, inancın insanları bir araya getirdiğini gösterdi. Yeni buluntuların bilgilerimizi değiştirebileceği vurgusu tam puan alır.", 6, "c")],
            "zor", "K13", f"gorseller/{T}_02.svg", "görsel", "Yeni buluntular geçmişe ilişkin bakış açısını değiştirebilir.", "", cizim=cz("sahne", "Göbeklitepe (V02)")))

G[f"{T}_03"] = vv("V03", bant=V03K)
S.append(OQ("Görselde bir arkeolog, kazı alanındaki buluntuları Emre ile Elif'e göstermektedir. Izgaradaki üçgen uçlu mala ve yerdeki fırça arkeoloğun aletleridir; buluntu değildir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kazı alanındaki ızgarada görülen ÜÇ buluntuyu yazınız.", "Çömlek, taş balta (yaprak biçimli taş alet), obsidyen (siyah, keskin taş). \"Siyah taş\", \"taş alet\" gibi ifadeler kabul edilir. Her doğru öge 1 puan.", 3, "a"),
             ("b", "Yazdığınız buluntuların her birinin o dönemin yaşayışıyla ilgili verdiği birer bilgiyi yazınız.", "Çömlek: yiyecek saklama ve pişirme, zanaat. Taş balta: ağaç kesme, toprak işleme, avlanma. Obsidyen: kesici alet yapımı, değiş tokuş. Her doğru bilgi 2 puan.", 6, "a"),
             ("c", "Yazının bulunmadığı bir dönemi öğrenmede arkeolojinin önemini bir cümleyle açıklayınız.", "Yazılı belge olmadığı için o dönemin bilgileri ancak kazılarda bulunan eşya ve yapı kalıntılarından öğrenilebilir.", 3, "a")],
            "kolay", "K7", f"gorseller/{T}_03.svg", "görsel", "Yazı öncesi dönemler arkeolojik buluntularla öğrenilir.", "", cizim=cz("sahne", "Kazı alanı (V03)")))

G[f"{T}_04"] = vv("V04", bant={0: "1", 1: "2"})
S.append(OQ("Görselde insanların iki farklı dönemdeki yaşayışı 1 ve 2 numarayla verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi görsel yerleşik hayatı göstermektedir? Aşağıdaki gibi cevaplayınız.\n\nTahminim: ________\nDayandığım İKİ ipucu: ________", "Tahmin: 2 numaralı görsel (2). İpuçları: kerpiç evler, buğday demetleri (tarım), koyun (hayvancılık), çömlek. Her ipucu 2 puan.", 6, "a"),
             ("b", "İnsanların 1 numaralı görseldeki yaşayıştan 2 numaralı görseldeki yaşayışa geçmesinin nedenini açıklayınız.", "Tarım ve hayvancılığın başlaması (3). Ekilen ürünün bakımı ve hasadı için insanlar toprağın yakınında kalmış, evler yaparak yerleşmiştir (3).", 6, "b")],
            "orta", "K4", f"gorseller/{T}_04.svg", "görsel", "Tarım ve hayvancılık yerleşik hayata geçişi sağlamıştır.", "", cizim=cz("önce/sonra", "İki yaşam biçimi (V04)")))

G[f"{T}_05"] = vv("V06", isaret=N4)
S.append(OQ("Görselde Çatalhöyük'teki bir evin içi kesit olarak verilmiştir. 2 numarada bir çömlek ve kilden bir heykelcik görülmektedir.\n\nAşağıdaki kurala göre soruyu cevaplayınız.\n\nKural: Beslenmeyle ilgili ögelere B, eve girip çıkmayla ilgili ögelere G, inançla ilgili ögelere İ harfi yazılacaktır.",
            [("a", "1, 3 ve 4 numaralı ögelerin ve 2 numaradaki heykelciğin yanına kurala uygun harfi yazınız.", "1 buğday: B · 2 heykelcik: İ · 3 ocak: B · 4 merdiven: G. Her doğru harf 2 puan.", 8, "a"),
             ("b", "Bu evdeki ögelerden birinin bugün evlerimizdeki karşılığını yazınız.", "Örnek: ocak – fırın ya da ocak; buğday deposu – kiler ya da dolap; merdiven – kapı ya da merdiven; çömlek – saklama kabı. Doğru eşleştirme 4 puan.", 4, "c")],
            "orta", "K9", f"gorseller/{T}_05.svg", "görsel", "Ev içi ögeler gündelik hayatın kanıtıdır.", "", cizim=cz("kesit", "Çatalhöyük evi içi (V06)")))

G[f"{T}_06"] = vv("V07", isaret=N4, bant={0: "Anadolu'da ilk yerleşim yerleri"})
S.append(OQ("Haritada Anadolu'daki dört ilk yerleşim yeri numaralandırılmıştır. Bu yerleşimler Hacılar (Burdur), Çatalhöyük (Konya), Göbeklitepe (Şanlıurfa) ve Çayönü (Diyarbakır)'dür.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "1, 2, 3 ve 4 numaralı yerleşimlerin adlarını yazınız.", "1 Hacılar, 2 Çatalhöyük, 3 Göbeklitepe, 4 Çayönü. Her doğru ad 1 puan.", 4, "b"),
             ("b", "Haritaya göre Güneydoğu Anadolu'da bulunan iki yerleşimi yazınız.", "Göbeklitepe ve Çayönü. Her biri 2 puan.", 4, "b"),
             ("c", "Göbeklitepe, Çatalhöyük'ün hangi yönündedir? Hacılar, Çatalhöyük'ün hangi yönündedir?", "Göbeklitepe: doğusunda ya da güneydoğusunda (2). Hacılar: batısında (2).", 4, "b")],
            "orta", "K5", f"gorseller/{T}_06.svg", "harita", "Yerleşimlerin konumu tarihsel bağlamın parçasıdır.", "", cizim=cz("harita", "Dört ilk yerleşim (V07)")))

G[f"{T}_07"] = tablo_svg(["Yerleşim", "İl", "Öne çıkan özellik"], [["Çatalhöyük", "Şanlıurfa", "Duvar resimleri, obsidyen ayna"], ["Göbeklitepe", "Konya", "Büyük taş kaplar, hayvan kabartmaları"], ["Hacılar", "Burdur", "Boyalı çanak çömlekler"], ["Çayönü", "Diyarbakır", "Izgara planlı yapılar, bakır boncuklar"]], genis=[300, 250, 450], ust="Arda'nın tablosu")
S.append(OQ("Tabloda Arda'nın Anadolu'daki ilk yerleşimlerle ilgili hazırladığı tablo verilmiştir. Arda iki satırda hata yapmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hatalı iki satırı belirleyiniz ve doğru biçimde yeniden yazınız.", "Çatalhöyük ve Göbeklitepe satırlarında iller yer değiştirmiştir (her satırı bulma 2). Doğrusu: Çatalhöyük – Konya (3); Göbeklitepe – Şanlıurfa (3). Yerleşim adları ile özellikleri birlikte yer değiştirip illeri koruyan düzeltme de tam puan alır.", 10, "b"),
             ("b", "Hacılar'daki boyalı çanak çömleklerden o dönemin insanlarıyla ilgili hangi bilgiyi çıkarabiliriz?", "Çömlekçilikte ustalaştıkları; süslemeye ve sanata önem verdikleri; yiyeceklerini kaplarda sakladıkları; yerleşik yaşadıkları. Gerekçeli bir çıkarım 4 puan.", 4, "a")],
            "orta", "K1", f"gorseller/{T}_07.svg", "tablo", "Bilgiler kaynaklarla karşılaştırılarak düzeltilir.", "", cizim=cz("tablo", "Hatalı tablo", "kod (svg)")))

S.append(OQ("Bir öğrencinin yazdığı günlük örneği aşağıda verilmiştir:\n\n\"Ben Çatalhöyük'te yaşayan bir çocuğum. Sabah damdaki açıklıktan merdivenle çıktım. Annemle birlikte tarladaki buğdayları topladık. Akşam ocağın başında babamın yaptığı çömleği izledim.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de Göbeklitepe'ye törene gelen ya da Çayönü'nde yaşayan bir çocuk olduğunuzu düşünerek DÖRT cümlelik bir günlük yazınız. Günlüğünüzde o yerleşime ait en az İKİ gerçek bilgi kullanınız.", "Dört cümle (4). O yerleşime ait iki gerçek bilgi; Göbeklitepe için T biçimli dikilitaşlar, hayvan kabartmaları, dairesel yapılar, kalabalık toplanmalar; Çayönü için hayvan besleme, dokuma, bakır boncuk, ızgara planlı evler. Her bilgi 3 puan (6). Dönemde olmayan şeylerden (yazı, demir, para, araba) söz etmeme ve tutarlılık (4).", 14, "c")],
            "zor", "K18", None, "metin", "Geçmişi o dönemin koşullarıyla düşünmek bakış açısı geliştirir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
