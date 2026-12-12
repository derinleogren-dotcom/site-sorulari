from s5_3_2_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = vv("V01", bant={0: "Evler bitişik, girişler damdan"})
S.append(Q("Görselde Anadolu'daki ilk yerleşim yerlerinden birinin canlandırması verilmiştir. Bu yerleşimde evler birbirine bitişiktir, duvarlarda kapı yoktur ve evlere damdaki merdivenlerle girilmektedir.\n\nGörseldeki özelliklere sahip yerleşim yeri aşağıdakilerden hangisidir?",
           ["Çatalhöyük", "Göbeklitepe", "Hacılar", "Çayönü"], "A", "kolay", "Tip4a", "görselli + kavram", "resim", f"gorseller/{T}_01.svg", "a",
           "Çatalhöyük'te evler bitişik yapılmış, girişler damdan sağlanmıştır.", "Bitişik evler, kapısız duvarlar ve damdan girilen evler Konya'daki Çatalhöyük'ün en bilinen özelliğidir. Cevap A.",
           {"B": "Göbeklitepe T biçimli dikilitaşlarıyla tanınır.", "C": "Hacılar boyalı çanak çömlekleriyle tanınır.", "D": "Çayönü ızgara planlı yapılarıyla tanınır."}, cizim=cz("sahne", "Bitişik kerpiç evler (V01)")))

G[f"{T}_02"] = vv("V02", bant={0: "Dairesel dizilmiş T biçimli dikilitaşlar"})
S.append(Q("Görselde Şanlıurfa'daki Göbeklitepe'nin canlandırması verilmiştir. Burada T biçimli büyük dikilitaşlar dairesel bir düzende sıralanmıştır. Taşların üzerinde tilki, yaban domuzu ve yılan gibi hayvan kabartmaları vardır.\n\nBu bilgilere göre Göbeklitepe ile ilgili ileri sürülebilecek en uygun varsayım aşağıdakilerden hangisidir?",
           ["Ürünlerin satıldığı bir pazar yeridir.", "İnsanların inanç amacıyla toplandığı bir yerdir.", "Düşmanlara karşı yapılmış bir kaledir.", "Tarlaları sulamak için yapılmış bir settir."], "B", "orta", "Tip3c", "görselli + varsayım", "resim", f"gorseller/{T}_02.svg", "a",
           "Kabartmalı büyük dikilitaşlar ve ortak alan oluşturan dairesel düzen, toplanma ve inançla ilişkilendirilir.", "Dairesel düzende dizilmiş, hayvan kabartmalı büyük taşlar burada insanların bir araya gelip inançlarıyla ilgili törenler yaptığını düşündürür. Göbeklitepe bu yüzden bilinen en eski inanç merkezlerinden biri kabul edilir. Cevap B.",
           {"A": "Görselde alışverişe dair bir ipucu yoktur.", "C": "Dairesel taş düzeni savunma duvarı değildir.", "D": "Görselde su ya da tarla yoktur."}, cizim=cz("sahne", "T biçimli dikilitaşlar (V02)")))

G[f"{T}_03"] = vv("V03", bant=V03K)
S.append(Q("Görselde bir arkeolog, kazı alanında ortaya çıkan çömlek, yaprak biçimli taş balta ve siyah obsidyen gibi buluntuları Emre ile Elif'e göstermektedir. Anadolu'daki ilk yerleşim yerlerinde yaşayan insanlar yazıyı bilmiyordu.\n\nBuna rağmen bu toplumların sosyal hayatı hakkında bilgi edinebilmemizin temel nedeni aşağıdakilerden hangisidir?",
           ["O döneme ait yazılı belgelerin okunması", "Dönemin insanlarıyla yapılan söyleşiler", "O dönemde çizilmiş ülke haritaları", "Kazılarda bulunan eşya ve yapı kalıntıları"], "D", "kolay", "Tip3h", "görselli + kaynak", "resim", f"gorseller/{T}_03.svg", "a",
           "Yazının olmadığı dönemler, kazılarda bulunan eşya ve yapı kalıntılarından öğrenilir.", "O dönemde yazı yoktu. Bu yüzden arkeologların kazılarda bulduğu çömlek, alet, ev kalıntısı gibi buluntular en önemli kaynaktır. Cevap D.",
           {"A": "O dönemde yazı kullanılmıyordu.", "B": "O dönemin insanlarıyla konuşmak mümkün değildir.", "C": "O döneme ait ülke haritaları yoktur."}, cizim=cz("sahne", "Kazı alanı (V03)")))

G[f"{T}_04"] = vv("V04", bant={0: "Önce", 1: "Sonra"})
S.append(Q("Görselde insanların yaşayışında meydana gelen bir değişim verilmiştir. İlk görselde insanlar mağarada barınıp taş aletlerle avlanmaktadır. İkinci görselde kerpiç evler, buğday demetleri, koyun ve çömlek görülmektedir.\n\nBu değişimin temel nedeni aşağıdakilerden hangisidir?",
           ["Yazının icat edilip kullanılması", "Madenlerin işlenip silah yapılması", "Tarım ve hayvancılığın başlaması", "Paranın alışverişte kullanılmaya başlanması"], "C", "orta", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_04.svg", "a",
           "Tarım ve hayvancılık, insanların bir yere yerleşmesini sağlamıştır.", "İkinci görseldeki buğday ve koyun, insanların besinlerini kendilerinin üretmeye başladığını gösterir. Tarlalarının başında kalmak isteyen insanlar evler yaparak yerleşik hayata geçmiştir. Cevap C.",
           {"A": "Görselde yazıyla ilgili bir öge yoktur.", "B": "Görselde maden ya da silah yoktur.", "D": "Para çok sonraki dönemlerde kullanılmıştır."}, cizim=cz("önce/sonra", "Mağaradan kerpiç eve (V04)")))

G[f"{T}_05"] = vv("V05", bant={0: "Taş aletler", 1: "Ateşin kullanılması", 2: "?", 3: "Yerleşik hayat", 4: "Çanak çömlek"})
S.append(Q("Görselde insanlık tarihindeki bazı gelişmeler, oluş sırasına göre bir zaman şeridinde gösterilmiştir. Üçüncü durağın altındaki kutuya henüz bir şey yazılmamıştır.\n\nSoru işaretli kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Tarımın başlaması", "Yazının bulunması", "Paranın kullanılması", "Demirin işlenmesi"], "A", "orta", "Tip3i", "görselli + sıralama", "resim", f"gorseller/{T}_05.svg", "b",
           "İnsanlar tarımla birlikte yerleşik hayata geçmiştir.", "Üçüncü durakta buğday demeti vardır. Hemen ardından yerleşik hayat gelir. Yerleşik hayata geçişi sağlayan gelişme tarımın başlamasıdır. Cevap A.",
           {"B": "Yazı, yerleşik hayattan çok sonra bulunmuştur.", "C": "Para çok sonra kullanılmıştır.", "D": "Demir çok sonra işlenmiştir."}, cizim=cz("zaman şeridi", "Beş gelişme (V05)")))

G[f"{T}_06"] = vv("V06", isaret=N4)
S.append(Q("Görselde Çatalhöyük'teki bir evin içi kesit olarak verilmiştir. Evdeki bazı yerler numaralandırılmıştır.\n\nNumaralı yerler ile bu yerlerin kullanım amaçlarına yönelik eşleştirmelerden hangisi doğrudur?",
           ["1 – Eve girip çıkma", "2 – Hayvanların barındırılması", "3 – Isınma ve yemek pişirme", "4 – Buğdayın depolanması"], "C", "orta", "Tip2c", "görselli + eşleştirme", "resim", f"gorseller/{T}_06.svg", "a",
           "Ev içindeki ögeler, insanların gündelik hayatına ışık tutar.", "3 numara ocaktır; ısınmak ve yemek pişirmek için kullanılır. 1 numarada buğday depolanmıştır, 2 numarada çömlek ve heykelcik vardır, 4 numara eve damdan girip çıkmayı sağlayan merdivendir. Cevap C.",
           {"A": "1 numarada buğday vardır.", "B": "2 numarada çömlek ve heykelcik vardır, hayvan yoktur.", "D": "4 numara merdivendir."}, cizim=cz("kesit", "Çatalhöyük evi içi (V06)")))

G[f"{T}_07"] = vv("V07", isaret=N4, bant={0: "Anadolu'da ilk yerleşim yerleri"})
S.append(Q("Haritada Anadolu'daki dört ilk yerleşim yeri numaralandırılmıştır.\n\nŞanlıurfa sınırları içinde yer alan ve T biçimli dikilitaşlarıyla tanınan yerleşim yeri hangi numarayla gösterilmiştir?",
           ["1", "2", "3", "4"], "C", "orta", "Tip4b", "görselli + harita", "harita", f"gorseller/{T}_07.svg", "b",
           "Göbeklitepe, Şanlıurfa'dadır.", "1 Hacılar (Burdur), 2 Çatalhöyük (Konya), 3 Göbeklitepe (Şanlıurfa), 4 Çayönü (Diyarbakır) yerleşimidir. T biçimli dikilitaşlar Göbeklitepe'dedir. Cevap C.",
           {"A": "1 numara Burdur'daki Hacılar'dır.", "B": "2 numara Konya'daki Çatalhöyük'tür.", "D": "4 numara Diyarbakır'daki Çayönü'dür."}, cizim=cz("harita", "Dört ilk yerleşim (V07)")))

G[f"{T}_08"] = tablo_svg(["Bulunan eser", "Bize verdiği bilgi"], [["Kemik iğne", "Giysi dikildiği"], ["Buğday taneleri", "Tarım yapıldığı"], ["Uzak bir dağdan gelen obsidyen", "?"], ["Kilden kadın heykelciği", "Bereket ve inançla ilgili olabileceği"]], genis=[500, 500], ust="Çatalhöyük buluntuları")
S.append(Q("Tabloda Çatalhöyük'te bulunan bazı eserler ve bu eserlerin bize verdiği bilgiler yazılmıştır. Obsidyen, Çatalhöyük'ten uzaktaki volkanik dağlardan çıkarılan siyah ve keskin bir taştır.\n\nTablodaki soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Evlerin damdan girildiği", "Halkın yazıyı bildiği", "Ölülerin yakıldığı", "Başka yerlerle değiş tokuş yapıldığı"], "D", "orta", "Tip5b", "tablolu + çıkarım", "tablo", f"gorseller/{T}_08.svg", "a",
           "Yerleşimde bulunmayan bir hammaddenin orada bulunması, değiş tokuş yapıldığını gösterir.", "Obsidyen Çatalhöyük'te çıkmaz; uzak dağlardan gelmiştir. Bu taşın yerleşime ulaşması, başka yerlerle değiş tokuş yapıldığını gösterir. Cevap D.",
           {"A": "Bu bilgi ev kalıntılarından anlaşılır, obsidyenden değil.", "B": "O dönemde yazı yoktu.", "C": "Obsidyen bu konuda bilgi vermez."}, cizim=cz("tablo", "Buluntu ve bilgi", "kod (svg)")))

S.append(Q("Çatalhöyük'teki evlerle ilgili şu bilgiler verilmiştir:\n\nI. Evler birbirine bitişik yapılmıştır.\nII. Evlere damdaki açıklıktan merdivenle girilmiştir.\nIII. Evlerin arasında geniş sokaklar bulunmaktadır.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Çatalhöyük'te evler bitişiktir; sokak yoktur, damlar yol gibi kullanılmıştır.", "Evler bitişiktir (I) ve evlere damdan girilmiştir (II). Evler bitişik olduğu için aralarında sokak yoktur; insanlar damların üzerinden dolaşmıştır (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

G[f"{T}_10"] = sutun_grafik("Bir kazı sezonunda bulunan eser sayısı", ["Çömlek parçası", "Obsidyen alet", "Kemik alet", "Figürin"], [120, 80, 40, 20], eksen="Eser sayısı", ymax=140, adim=20)
S.append(Q("Grafikte arkeologların bir ilk yerleşim yerinde, bir kazı sezonunda buldukları eserlerin sayısı verilmiştir.\n\nGrafiğe göre bulunan obsidyen alet sayısı, figürin sayısının kaç katıdır?",
           ["3", "4", "6", "8"], "B", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_10.svg", "a",
           "Grafikteki değerler karşılaştırılarak kat hesabı yapılır.", "Obsidyen alet 80, figürin 20 tanedir. 80 ÷ 20 = 4. Cevap B.",
           {"A": "Grafik yanlış okunmuştur.", "C": "Çömlek parçası ile figürin karşılaştırılmıştır.", "D": "Bölme işlemi yanlış yapılmıştır."}, cizim=cz("sütun grafiği", "120-80-40-20", "kod (svg)")))

S.append(Q("Arkeologlar Çatalhöyük'te birçok evin üst üste yapıldığını görmüştür. Eski bir ev yıkıldığında yerine, eski evin duvarları üzerine yeni bir ev kurulmuştur. Bu durum yüzlerce yıl boyunca sürmüştür.\n\nBu bilgilerden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Halk, aynı yerde uzun süre yerleşik olarak yaşamayı sürdürmüştür.", "Halk, her yıl başka bir bölgeye göç ederek konar göçer yaşamıştır.", "Evler yalnızca yaz aylarında kısa süreli barınmak için kullanılmıştır.", "Yerleşimde yaşayanlar evlerini yapmak için taş ve demir kullanmıştır."], "A", "zor", "Tip3e", "uzun şıklı + bağlam", "metin", None, "b",
           "Aynı yerde üst üste ev yapılması, uzun süreli yerleşik hayatın kanıtıdır.", "Evlerin yüzlerce yıl boyunca aynı yere üst üste kurulması, insanların bu yerden ayrılmadan uzun süre yaşadığını gösterir. Cevap A.",
           {"B": "Göç eden topluluklar aynı yere üst üste ev yapmaz.", "C": "Yüzlerce yıl süren yapılaşma kısa süreli barınma değildir.", "D": "Evler kerpiçtendir; demir o dönemde kullanılmıyordu."}))

S.append(Q("Göbeklitepe bulunmadan önce birçok bilim insanı, insanların önce tarıma ve yerleşik hayata geçtiğini, büyük inanç yapılarını ise daha sonra yaptığını düşünüyordu. Göbeklitepe'deki araştırmalar, bu büyük yapıların tarım yaygınlaşmadan önce avcı-toplayıcı topluluklarca yapıldığını gösterdi.\n\nBu bilgilerden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Tarihle ilgili bilgiler hiçbir zaman değişmez.", "Avcı-toplayıcılar büyük yapılar yapamaz.", "Göbeklitepe'yi tarımcı köylüler yapmıştır.", "Yeni buluntular tarihe bakışımızı değiştirebilir."], "D", "zor", "Tip3g", "bağlam + bakış açısı", "metin", None, "c",
           "Yeni kaynaklar, geçmişle ilgili görüşlerin yeniden değerlendirilmesini sağlar.", "Göbeklitepe'nin bulunmasıyla bilim insanlarının eski düşüncesi değişmiştir. Bu durum yeni buluntuların tarihe bakışımızı değiştirebileceğini gösterir. Cevap D.",
           {"A": "Örnekte bilgiler değişmiştir.", "B": "Göbeklitepe'yi avcı-toplayıcılar yapmıştır.", "C": "Metne göre Göbeklitepe tarım yaygınlaşmadan önce yapılmıştır."}))

S.append(Q("Anadolu'daki ilk yerleşim yerlerinde yapılan kazılar bu toplumların sosyal hayatıyla ilgili birçok bilgi vermiştir.\n\nAşağıdakilerden hangisi Anadolu'daki ilk yerleşimleri kuran toplumların sosyal hayatına ait bir özellik DEĞİLDİR?",
           ["Tarım yapmaları", "Hayvanları evcilleştirmeleri", "Çanak çömlek yapmaları", "Yazıyla kayıt tutmaları"], "D", "kolay", "Tip3a", "bilgi + olumsuz", "metin", None, "a",
           "İlk yerleşimlerde yazı henüz bulunmamıştı.", "İlk yerleşimlerde tarım, hayvancılık ve çanak çömlek yapımı vardı. Yazı ise çok daha sonra Mezopotamya'da bulunmuştur. Cevap D.",
           {"A": "Tarım ilk yerleşimlerin temel geçim kaynağıdır.", "B": "Koyun, keçi gibi hayvanlar evcilleştirilmiştir.", "C": "Çanak çömlek yaygın olarak kullanılmıştır."}, kok_tipi="olumsuz"))

G[f"{T}_14"] = karsilastir(("Göbeklitepe", ["Şanlıurfa'dadır.", "T biçimli dikilitaşlar vardır.", "Yaklaşık 12 bin yıl önce yapılmıştır.", "UNESCO Dünya Mirası Listesi'ndedir (2018)."]),
                          ("Çatalhöyük", ["Konya'dadır.", "Bitişik evlere damdan girilir.", "Yaklaşık 9 bin yıl önce kurulmuştur.", "UNESCO Dünya Mirası Listesi'ndedir (2012)."]))
S.append(Q("Görselde Anadolu'daki iki ilk yerleşim yeri hakkında bilgiler verilmiştir.\n\nBu bilgilere göre iki yerleşim yerinin ortak özelliği aşağıdakilerden hangisidir?",
           ["İkisi de aynı ilde bulunur.", "İkisi de damdan girilen evlerden oluşur.", "İkisi de UNESCO Dünya Mirası Listesi'ndedir.", "İkisi de aynı dönemde kurulmuştur."], "C", "kolay", "Tip3f", "görselli + karşılaştırma", "kart", f"gorseller/{T}_14.svg", "b",
           "Karşılaştırmada ortak özellik, iki tarafta da bulunan bilgidir.", "Göbeklitepe 2018'de, Çatalhöyük 2012'de UNESCO Dünya Mirası Listesi'ne girmiştir. Diğer bilgiler iki yerleşimde farklıdır. Cevap C.",
           {"A": "Biri Şanlıurfa'da, diğeri Konya'dadır.", "B": "Damdan girilen evler yalnız Çatalhöyük'tedir.", "D": "Göbeklitepe yaklaşık 3 bin yıl daha eskidir."}, cizim=cz("karşılaştırma", "Göbeklitepe ve Çatalhöyük", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
