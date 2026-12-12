from s5_3_2_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = vv("V08", isaret=N6)
S.append(Q("Görselde Anadolu'daki ilk yerleşim yerlerinde yapılan kazılarda bulunan altı eser numaralandırılmıştır. Bunlar sırasıyla obsidyen, çömlek, buğday, kemik iğne, kilden heykelcik ve damga mühürdür.\n\nNumaralı eserlerden hangisi bu toplumların giysi diktiğine kanıt olarak gösterilebilir?",
           ["1", "2", "4", "5"], "C", "kolay", "Tip3k", "görselli + kanıt", "resim", f"gorseller/{T}_01.svg", "a",
           "Buluntular, bir toplumun gündelik hayatıyla ilgili kanıt sunar.", "4 numaradaki kemik iğne, deri ve kumaş parçalarını dikmek için kullanılmıştır. Bu da insanların giysi diktiğini gösterir. Cevap C.",
           {"A": "Obsidyen kesici alet yapımında kullanılmıştır.", "B": "Çömlek, yiyecek saklamak ve pişirmek içindir.", "D": "Heykelcik inançla ilişkilendirilir."}, cizim=cz("kartlar", "Altı buluntu (V08)")))

G[f"{T}_02"] = vv("V09", bant=V09K)
S.append(Q("Görselde öğretmen, müzedeki bir yerleşim maketini öğrencilere anlatmaktadır. Öğretmen şöyle demiştir:\n\n\"Bu yerleşim yaklaşık 9 bin yıl önce kurulmuş. Evler bitişik, girişler damdan. Duvarlarda resimler var.\"\n\nMaketi tanıtılan yerleşim yeri hangi ilimizin sınırları içindedir?",
           ["Burdur", "Konya", "Şanlıurfa", "Diyarbakır"], "B", "orta", "Tip4b", "görselli + konum", "resim", f"gorseller/{T}_02.svg", "b",
           "Çatalhöyük, Konya'nın Çumra ilçesindedir.", "Bitişik evleri, damdan girişleri ve duvar resimleriyle tanınan yerleşim Çatalhöyük'tür. Çatalhöyük Konya'dadır. Cevap B.",
           {"A": "Burdur'da Hacılar vardır.", "C": "Şanlıurfa'da Göbeklitepe vardır.", "D": "Diyarbakır'da Çayönü vardır."}, cizim=cz("sahne", "Müzede maket (V09)")))

G[f"{T}_03"] = vv("V10", bant={0: "Avcılık ve toplayıcılık", 1: "Tarım", 2: "Yerleşik hayat", 3: "?", 4: "Değiş tokuş"})
S.append(Q("Görselde insanların yaşayışındaki değişim, ok yönüne göre sıralanmıştır. Dördüncü kutuda bir çömlek resmi vardır ama altına bir şey yazılmamıştır.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Çanak çömlek gibi zanaatların gelişmesi", "Yazının bulunup kayıt tutulması", "Mağaralara geri dönülmesi", "Paranın basılıp kullanılması"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_03.svg", "b",
           "Yerleşik hayatla birlikte zanaatlar gelişmiş, artan ürünler değiş tokuş edilmiştir.", "Yerleşik hayata geçen insanlar çömlek yapma, dokuma gibi zanaatlarla uğraşmıştır. Fazla ürünler değiş tokuş edilmiştir. Dördüncü kutudaki çömlek de bunu gösterir. Cevap A.",
           {"B": "Yazı çok daha sonra bulunmuştur.", "C": "Yerleşik hayattan sonra mağaraya dönülmemiştir.", "D": "Para çok daha sonra kullanılmıştır."}, cizim=cz("akış", "Avcılıktan değiş tokuşa (V10)")))

G[f"{T}_04"] = vv("V11", bant=V11N)
S.append(Q("Görselde bir kazı alanındaki toprak katmanları kesit olarak verilmiştir. Katmanlar yukarıdan aşağıya numaralandırılmıştır. En alttaki 5. katmanda hiç buluntu yoktur.\n\nBu kesitte en eski buluntular hangi katmandadır?",
           ["1", "2", "3", "4"], "D", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_04.svg", "b",
           "Toprak katmanları üst üste birikir; alttaki katman daha önce oluşmuştur.", "Buluntu içeren en derin katman 4. katmandır; burada taş balta ve obsidyen vardır. 5. katmanda buluntu yoktur. Bu nedenle en eski buluntular 4. katmandadır. Cevap D.",
           {"A": "1. katman en üsttedir; en yeni buluntular buradadır.", "B": "2. katmandaki top mermisi yakın dönemlere aittir.", "C": "3. katman, 4. katmandan daha yenidir."}, cizim=cz("kesit", "Toprak katmanları (V11)")))

G[f"{T}_05"] = vv("V12", bant={0: ["Göbeklitepe'yi", "avcı-toplayıcılar", "yapmıştır."], 1: ["Kabartmalar onların", "doğayla iç içe", "yaşadığını gösteriyor."], 2: ["Göbeklitepe'yi", "büyük şehirlerde", "yaşayanlar yapmıştır."]})
S.append(Q("Görselde soldan sağa Ali, Zeynep ve Emre, Göbeklitepe'deki dikilitaşların modellerini inceledikten sonra düşüncelerini söylemektedir.\n\nHangi öğrencinin söylediği, Göbeklitepe ile ilgili bilgilerle desteklenemez?",
           ["Ali", "Zeynep", "Emre", "Ali ve Zeynep"], "C", "orta", "Tip3d", "görselli + hata bulma", "resim", f"gorseller/{T}_05.svg", "c",
           "Bir görüş, kaynaklardaki bilgilerle desteklendiğinde geçerlidir.", "Göbeklitepe tarım yaygınlaşmadan önce avcı-toplayıcılar tarafından yapılmıştır (Ali). Hayvan kabartmaları doğayla iç içe yaşadıklarını gösterir (Zeynep). O dönemde büyük şehirler yoktu; Emre'nin söylediği desteklenemez. Cevap C.",
           {"A": "Ali'nin söylediği bilgilerle uyumludur.", "B": "Zeynep'in görüşü kabartmalarla desteklenir.", "D": "İki öğrencinin söylediği de desteklenir."}, cizim=cz("görüş balonları", "Üç öğrenci (V12)")))

G[f"{T}_06"] = vv("V13", bant=V13B)
S.append(Q("Tabloda ilk yerleşimlerde kullanılan bazı ögeler ile bugün aynı ihtiyaç için kullanılan ögeler yan yana verilmiştir: kerpiç ev ve apartman, buğday demeti ve market rafı, taş balta ve traktör, çömlek ve konserve kutusu.\n\nBu tablo ile ulaşılabilecek en kapsamlı yargı aşağıdakilerden hangisidir?",
           ["Barınma, beslenme gibi ihtiyaçlar sürmüş, karşılanma yolları değişmiştir.", "İlk yerleşimlerde insanların barınma ve beslenme ihtiyaçları hiç karşılanmamıştır.", "Bugün kullandığımız apartman, traktör gibi eşyalar ilk yerleşimlerde de vardı.", "İnsanların temel ihtiyaçları geçmişten bugüne tamamen değişip başkalaşmıştır."], "A", "zor", "Tip3l", "görselli + genelleme", "tablo", f"gorseller/{T}_06.svg", "c",
           "İnsanların temel ihtiyaçları değişmez; bu ihtiyaçları karşılama yolları değişir.", "Tablodaki her satırda aynı ihtiyacın (barınma, beslenme, üretim, saklama) geçmişte ve bugün farklı araçlarla karşılandığı görülür. Cevap A.",
           {"B": "Kerpiç ev, çömlek gibi ögeler ihtiyaçların karşılandığını gösterir.", "C": "Apartman, traktör gibi ögeler o dönemde yoktu.", "D": "İhtiyaçlar aynı kalmıştır."}, cizim=cz("tablo", "Geçmiş ve bugün (V13)")))

G[f"{T}_07"] = vv("V14", bant={0: "Can"})
S.append(Q("Görselde Can, Göbeklitepe'deki dikilitaşların bir benzerinin yanında durmaktadır. Dikilitaşlar Can'dan çok daha uzundur ve tek parça taştan oyulmuştur.\n\nBu bilgilere göre Göbeklitepe'yi yapan topluluklarla ilgili ileri sürülebilecek en uygun varsayım aşağıdakilerden hangisidir?",
           ["Taşları tek başına çalışan bir kişi dikmiştir.", "Çok sayıda insan iş birliği yaparak çalışmıştır.", "Taşları demirden makinelerle taşımışlardır.", "Taşları başka bir kıtadan getirmişlerdir."], "B", "orta", "Tip3c", "görselli + varsayım", "resim", f"gorseller/{T}_07.svg", "a",
           "Büyük taş yapılar, kalabalık grupların birlikte çalışmasını gerektirir.", "Bir insandan çok daha uzun ve ağır taşları oymak, taşımak ve dikmek ancak çok sayıda insanın birlikte çalışmasıyla mümkündür. Cevap B.",
           {"A": "Bu büyüklükteki taşı bir kişi dikemez.", "C": "O dönemde demir ve makine yoktu.", "D": "Taşlar yakındaki kayalıklardan çıkarılmıştır."}, cizim=cz("sahne", "Dikilitaş ve Can (V14)")))

S.append(Q("Göbeklitepe ile ilgili şu bilgiler verilmiştir:\n\nI. Şanlıurfa ilimizin sınırları içindedir.\nII. T biçimli büyük dikilitaşlarıyla tanınır.\nIII. Bitişik evlerden oluşur ve evlere damdan girilir.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + bilgi", "metin", None, "b",
           "Göbeklitepe Şanlıurfa'dadır ve T biçimli dikilitaşlarıyla tanınır.", "I ve II Göbeklitepe için doğrudur. Bitişik evler ve damdan giriş ise Çatalhöyük'ün özelliğidir (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "III Çatalhöyük'e aittir.", "D": "III Çatalhöyük'e aittir."}))

G[f"{T}_09"] = daire_grafik("Kazıda bulunan 200 eserin dağılımı", ["Çömlek parçası (%50)", "Taş alet (%25)", "Kemik alet (%15)", "Figürin (%10)"], [50, 25, 15, 10])
S.append(Q("Daire grafiğinde bir ilk yerleşim yerindeki kazıda bulunan 200 eserin türlerine göre dağılımı verilmiştir.\n\nGrafiğe göre bu kazıda kaç taş alet bulunmuştur?",
           ["100", "75", "50", "25"], "C", "orta", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_09.svg", "a",
           "Yüzdelik dilimin karşılığı, toplam sayının o kadarlık kısmıdır.", "Taş aletler %25'tir. 200'ün %25'i (dörtte biri) 50'dir. Cevap C.",
           {"A": "Bu, çömlek parçası sayısıdır.", "B": "Yüzde hesabı yanlış yapılmıştır.", "D": "Yüzde değeri sayı olarak alınmıştır."}, cizim=cz("daire grafiği", "50-25-15-10", "kod (svg)")))

S.append(Q("Diyarbakır'ın Ergani ilçesindeki Çayönü'nde yapılan kazılarda, alt katmanlarda daha çok yabani hayvan kemikleri bulunmuştur. Üst katmanlara çıkıldıkça koyun, keçi ve domuz gibi evcil hayvanların kemikleri artmıştır.\n\nBu bilgilerden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Halk evcil hayvanları başka ülkelerden satın almıştır.", "Halk zamanla avcılığı bırakıp yalnızca balıkçılık yapmıştır.", "Halk hayvanları yalnızca ibadet için kullanmıştır.", "Halk zamanla hayvanları evcilleştirip beslemeye başlamıştır."], "D", "zor", "Tip3j", "uzun şıklı + çıkarım", "metin", None, "a",
           "Kazı katmanlarındaki değişim, zaman içindeki yaşayış değişimini gösterir.", "Üst katmanlar daha yenidir. Yeni katmanlarda evcil hayvan kemiklerinin artması, insanların zamanla hayvanları evcilleştirip beslemeye başladığını gösterir. Cevap D.",
           {"A": "O dönemde ülkeler ve satın alma yoktu.", "B": "Metinde balıkçılıkla ilgili bilgi yoktur.", "C": "Metinde ibadetle ilgili bilgi yoktur."}))

S.append(Q("Arda, Çatalhöyük'te yaşayan insanların neler yediğini araştırmaktadır.\n\nArda'nın bu konuda başvurabileceği en güvenilir kaynak aşağıdakilerden hangisidir?",
           ["Kazılarda ocakların çevresinde bulunan yanmış tahıl taneleri", "Bir romanda Çatalhöyük'te geçen hayalî bir yemek sahnesi", "İnternette kimin yazdığı belli olmayan bir yazı", "Sınıf arkadaşının bu konudaki tahmini"], "A", "orta", "Tip3h", "bağlam + kaynak", "metin", None, "a",
           "Geçmişle ilgili en güvenilir bilgiler, o döneme ait buluntulardan elde edilir.", "Ocak çevresindeki yanmış tahıl taneleri o dönemden kalmış gerçek kanıtlardır. Roman hayal ürünüdür, kaynağı belirsiz yazı ve tahmin güvenilir değildir. Cevap A.",
           {"B": "Roman hayal ürünü olabilir.", "C": "Yazarı belli olmayan yazı güvenilir değildir.", "D": "Tahmin kanıta dayanmaz."}))

S.append(Q("Kapadokya'daki volkanik dağlardan çıkarılan obsidyenden yapılmış aletler; Çatalhöyük'te ve Anadolu'nun güneyindeki başka yerleşimlerde de bulunmuştur.\n\nBu bilgiden aşağıdakilerden hangisi çıkarılamaz?",
           ["Farklı yerleşimler arasında ilişki vardı.", "Yerleşimler arasında değiş tokuş yapılıyordu.", "Obsidyen değer verilen bir hammaddeydi.", "Her yerleşim obsidyeni kendi toprağından çıkarıyordu."], "D", "orta", "Tip3a", "bağlam + olumsuz", "metin", None, "a",
           "Bir hammaddenin kaynağından uzak yerlerde bulunması, değiş tokuşu gösterir.", "Obsidyen Kapadokya'dan çıkarılmış, başka yerleşimlere taşınmıştır. Bu durum yerleşimler arası ilişkiyi, değiş tokuşu ve obsidyenin değerli olduğunu gösterir. Her yerleşimin kendi toprağından çıkardığı söylenemez. Cevap D.",
           {"A": "Obsidyenin taşınması ilişkiyi gösterir.", "B": "Obsidyen değiş tokuşla ulaşmıştır.", "C": "Uzaklardan getirilmesi değerli olduğunu gösterir."}, kok_tipi="olumsuz"))

G[f"{T}_13"] = kartlar([("1", "Tarlaya buğday ekmek", {}), ("2", "Ok ve mızrakla geyik avlamak", {}), ("3", "Ağılda koyun beslemek", {}), ("4", "Ormandan yabani meyve toplamak", {})], sutun=2, numara=False, baslik="Geçim yolları")
S.append(Q("Kartlarda insanların farklı geçim yolları numaralandırılmıştır.\n\nBu kartlardan hangileri yerleşik hayata geçişle yaygınlaşan besin üretme faaliyetlerine örnektir?",
           ["1 ve 2", "1 ve 3", "2 ve 4", "3 ve 4"], "B", "kolay", "Tip4c", "görselli + sınıflama", "kart", f"gorseller/{T}_13.svg", "a",
           "Tarım ve hayvancılık besin üretmektir; avcılık ve toplayıcılık besin bulmaktır.", "Buğday ekmek (1) ve koyun beslemek (3) besin üretmektir. Avlanmak (2) ve meyve toplamak (4) doğada hazır bulunan besini elde etmektir. Cevap B.",
           {"A": "Avcılık besin üretmek değildir.", "C": "Avcılık ve toplayıcılık besin bulmaktır.", "D": "Meyve toplamak besin üretmek değildir."}, cizim=cz("kartlar", "Dört geçim yolu", "kod (svg)")))

S.append(Q("Toprağın altında kalmış eski yerleşim yerlerini kazı yaparak ortaya çıkaran, buluntuları inceleyerek geçmişteki insanların yaşayışı hakkında bilgi veren bilim insanına ne ad verilir?",
           ["Coğrafyacı", "Mimar", "Arkeolog", "Jeolog"], "C", "kolay", "Tip4a", "kavram + tanım", "metin", None, "a",
           "Arkeologlar kazılarla geçmişin izlerini ortaya çıkarır.", "Eski yerleşim yerlerini kazıp buluntuları inceleyen bilim insanı arkeologdur. Cevap C.",
           {"A": "Coğrafyacı yeryüzünü ve insan-doğa ilişkisini inceler.", "B": "Mimar yapıları tasarlar.", "D": "Jeolog kayaçları ve yer kabuğunu inceler."}))

yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
