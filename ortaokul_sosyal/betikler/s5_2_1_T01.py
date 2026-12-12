from s5_2_1_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = vk("V01")
S.append(Q("Haritada turuncu renkle Konya, sarı renkle bazı iller gösterilmiştir.\n\nSarı renkle gösterilen iller, Konya için aşağıdakilerden hangisidir?",
           ["Komşu illeri", "Kıyı illeri", "Sınır kapısı olan illeri", "Bölge merkezleri"], "A", "kolay", "Tip4d", "görselli", "harita", f"gorseller/{T}_01.svg", "a",
           "Bir ilin sınır komşusu olan iller, o ilin göreceli konumunu belirlemede kullanılır.", "Sarı iller Konya ile ortak sınıra sahiptir; Konya'nın komşu illeridir. Cevap A.",
           {"B": "Sarı illerin çoğunun denize kıyısı yoktur.", "C": "Sınır kapısı ülke sınırında olur.", "D": "Harita bölge merkezlerini göstermez."}, cizim=cz("harita", "Konya ve komşuları (V01)")))

G[f"{T}_02"] = vk("V02", isaret={0: "2", 1: "3", 2: "1", 3: "4"})
S.append(Q("Haritada Kayseri turuncu renkle gösterilmiş, çevresindeki dört il numaralandırılmıştır.\n\nNumaralı illerin Kayseri'ye göre yönleriyle ilgili aşağıdakilerden hangisi doğrudur?",
           ["1 numaralı il Kayseri'nin güneydoğusundadır.", "2 numaralı il Kayseri'nin güneybatısındadır.", "3 numaralı il Kayseri'nin güneybatısındadır.", "4 numaralı il Kayseri'nin kuzeybatısındadır."],
           "C", "orta", "Tip3e", "görselli + yön", "harita", f"gorseller/{T}_02.svg", "a",
           "Göreceli konum belirlenirken çevredeki yerlerin ana ve ara yönleri kullanılır.", "1 kuzeybatıda, 2 kuzeydoğuda, 3 güneybatıda, 4 güneydoğudadır. Cevap C.",
           {"A": "1 kuzeybatıdadır.", "B": "2 kuzeydoğudadır.", "D": "4 güneydoğudadır."}, cizim=cz("harita", "Kayseri ve 4 işaret (V02)")))

G[f"{T}_03"] = sutun_grafik("Ankara'dan bazı illere kara yolu uzaklığı", ["Kırıkkale", "Eskişehir", "Konya", "Samsun"], [75, 235, 260, 410], eksen="Uzaklık (km)", ymax=450, adim=50)
S.append(Q("Grafikte Ankara'dan bazı illere olan yaklaşık kara yolu uzaklıkları verilmiştir.\n\nGrafiğe göre Ankara'ya en yakın il ile en uzak il aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Eskişehir", "Samsun"], ["Kırıkkale", "Samsun"], ["Kırıkkale", "Konya"], ["Konya", "Eskişehir"]], "B", "kolay", "Tip5d", "grafikli", "grafik", f"gorseller/{T}_03.svg", "a",
           "Bir ilin başka illere uzaklığı da göreceli konum bilgisidir.", "En kısa sütun Kırıkkale (75 km), en uzun sütun Samsun'dur (410 km). Cevap B.",
           {"A": "Eskişehir en yakın değildir.", "C": "En uzak il Samsun'dur.", "D": "Konya ve Eskişehir orta uzaklıktadır."}, sutun=["En yakın", "En uzak"], cizim=cz("sütun grafiği", "75, 235, 260, 410", "kod (svg)")))

G[f"{T}_04"] = vk("V05", "V05")
S.append(Q("Haritada turuncu renkle Eskişehir, farklı renklerle Eskişehir'in bazı komşu illeri gösterilmiştir. Selin, Eskişehir'in komşularını şöyle anlatmıştır: \"Eskişehir'in kuzeybatısında Bilecik, batısında Kütahya, güneybatısında Afyonkarahisar, güneydoğusunda Konya, doğusunda ise Ankara bulunur.\"\n\nBuna göre haritada yeşil ve mor renkle gösterilen iller aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Kütahya", "Ankara"], ["Ankara", "Bilecik"], ["Konya", "Kütahya"], ["Ankara", "Kütahya"]], "D", "zor", "Tip3f", "görselli + harita okuma", "harita", f"gorseller/{T}_04.svg", "a",
           "Yön bilgisi ve harita birlikte kullanılarak komşu iller belirlenir.", "Yeşil il Eskişehir'in doğusundadır: Ankara. Mor il batısındadır: Kütahya. Cevap D.",
           {"A": "Yeşil ve mor yer değiştirmiştir.", "B": "Mor il batıdadır, Bilecik kuzeybatıdadır.", "C": "Yeşil il doğudadır, Konya güneydoğudadır."}, sutun=["Yeşil", "Mor"], cizim=cz("yakın harita", "Eskişehir ve komşuları (V05)")))

S.append(Q("Trabzon'da yaşayan Elif, ilini sınıfta şöyle tanıtmıştır: \"İlim Karadeniz kıyısındadır. Batısında Giresun, doğusunda Rize bulunur. İlimizdeki liman sayesinde deniz yoluyla ticaret yapılır.\"\n\nElif'in bu tanıtımında,\nI. İlinin denize göre konumu\nII. İlinin komşu illere göre konumu\nIII. İlinin ulaşım olanaklarıyla ilgili konumu\n\nbilgilerinden hangilerine yer verilmiştir?",
           ["I ve II", "I ve III", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + bağlam", "metin", None, "c",
           "Göreceli konum; denizlere, komşu illere ve ulaşım yollarına göre konumu kapsar.", "Karadeniz kıyısı (I), Giresun ve Rize (II), liman ve deniz yolu (III) bilgileri vardır. Cevap D.",
           {"A": "Liman bilgisi de vardır.", "B": "Komşu iller de belirtilmiştir.", "C": "Denize göre konum da belirtilmiştir."}))

G[f"{T}_06"] = vk("V03")
S.append(Q("Haritada turuncu renkle Samsun, mor renkle Kırşehir gösterilmiştir.\n\nHaritaya göre Samsun'u Kırşehir'den ayıran göreceli konum özelliği aşağıdakilerden hangisidir?",
           ["Doğu Anadolu'da yer alması", "Denize kıyısının olması", "Hiç komşu ilinin olmaması", "Ülkenin başkenti olması"], "B", "kolay", "Tip4c", "görselli + karşılaştırma", "harita", f"gorseller/{T}_06.svg", "a",
           "Bir ilin denize kıyısının olup olmaması önemli bir göreceli konum özelliğidir.", "Samsun Karadeniz kıyısındadır; Kırşehir'in denize kıyısı yoktur. Cevap B.",
           {"A": "Samsun Karadeniz kıyısındadır.", "C": "Samsun'un komşu illeri vardır.", "D": "Başkent Ankara'dır."}, cizim=cz("harita", "Samsun ve Kırşehir (V03)")))

G[f"{T}_07"] = vk("V04")
S.append(Q("Haritada Ankara'dan farklı illere uzanan ulaşım yolları şematik olarak gösterilmiştir.\n\nAnkara'dan birçok ile kara yolu ve demir yoluyla kolayca ulaşılabilmesinin temel nedeni aşağıdakilerden hangisidir?",
           ["Ülkenin ortasında yer alması ve ulaşım yollarının burada kesişmesi", "Denize kıyısının bulunması", "Yüksek dağlarla çevrili olması", "Ülkenin en doğusunda yer alması"], "A", "orta", "Tip3j", "görselli + neden", "harita", f"gorseller/{T}_07.svg", "a",
           "Ulaşım yollarının kesiştiği yerde bulunmak, bir ilin göreceli konumunu önemli kılar.", "Ankara ülkenin ortasındadır; yollar dört bir yana buradan uzanır. Cevap A.",
           {"B": "Ankara'nın denize kıyısı yoktur.", "C": "Dağlar ulaşımı kolaylaştırmaz.", "D": "Ankara ülkenin ortasındadır."}, cizim=cz("harita", "Ankara merkezli ulaşım hatları (V04)")))

G[f"{T}_08"] = vk("V12", isaret={0: "1", 1: "2", 2: "3", 3: "4", 4: "5"})
S.append(Q("Ali, ailesiyle otobüsle Ankara'dan Samsun'a gidecektir. Haritada yolculuğun güzergâhı gösterilmiştir. 1 numaralı durak Ankara, 2 numaralı durak Kırıkkale, 3 numaralı durak Çorum, 4 numaralı durak Amasya, 5 numaralı durak Samsun'dur.\n\nAli'nin Çorum'dan sonra geçeceği il ile Samsun'un Ankara'ya göre yönü aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Kırıkkale", "Kuzeybatı"], ["Amasya", "Güneydoğu"], ["Amasya", "Kuzeydoğu"], ["Kırıkkale", "Kuzeydoğu"]], "C", "zor", "Tip3i", "görselli + güzergâh", "harita", f"gorseller/{T}_08.svg", "a",
           "Güzergâh haritaları, iller arasındaki göreceli konumu gösterir.", "Çorum'dan (3) sonra Amasya (4) gelir. Samsun, Ankara'nın sağ üstünde, yani kuzeydoğusundadır. Cevap C.",
           {"A": "Kırıkkale Çorum'dan öncedir; yön de yanlıştır.", "B": "Samsun kuzeydoğudadır.", "D": "Kırıkkale Çorum'dan öncedir."}, sutun=["Çorum'dan sonra", "Samsun'un yönü"], cizim=cz("harita", "Ankara–Samsun güzergâhı (V12)")))

S.append(Q("Aşağıdakilerden hangisi bir ilin göreceli konum özelliklerinden biri <u>değildir</u>?",
           ["Komşu illeri", "Kıyısında bulunduğu deniz", "Araç plakalarındaki il kodu", "Önemli ulaşım yollarına yakınlığı"], "C", "kolay", "Tip3a", "olumsuz", "metin", None, "a",
           "Göreceli konum, bir yerin çevresindeki yerlere göre durumudur.", "Plaka kodu çevredeki yerlerle ilgili bir konum bilgisi değildir. Cevap C.",
           {"A": "Komşu iller göreceli konumdur.", "B": "Denize göre konum göreceli konumdur.", "D": "Ulaşım yollarına yakınlık göreceli konumdur."}, kok_tipi="olumsuz", baglam=False))

G[f"{T}_10"] = vk("V08", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Haritada Ankara turuncu renkle gösterilmiş, dört il numaralandırılmıştır.\n\nNumaralı illerin, haritada Ankara'nın sol (batı) tarafında ve sağ (doğu) tarafında kalanlar olarak gruplandırılması aşağıdakilerin hangisinde doğru verilmiştir?",
           [["1, 2", "3, 4"], ["1, 4", "2, 3"], ["2, 4", "1, 3"], ["1, 3", "2, 4"]], "D", "orta", "Tip4b", "görselli + sütunlu", "harita", f"gorseller/{T}_10.svg", "a",
           "Haritada yönler pusula gülüne göre belirlenir: sağ doğu, sol batıdır.", "1 ve 3 Ankara'nın solunda (batı), 2 ve 4 sağında (doğu) kalır. Cevap D.",
           {"A": "2 doğudadır, 3 batıdadır.", "B": "4 doğudadır, 3 batıdadır.", "C": "Sütunlar yer değiştirmiştir."}, sutun=["Ankara'nın batısında", "Ankara'nın doğusunda"], cizim=cz("harita", "Ankara ve 4 işaret (V08)")))

S.append(Q("Konya'da yaşayan Kerem'den ilinin göreceli konumunu kısaca özetlemesi istenmiştir.\n\nKerem'in yazdığı aşağıdaki özetlerden hangisi bu isteğe en uygundur?",
           ["Konya İç Anadolu'dadır, denize kıyısı yoktur. Ankara, Antalya ve Mersin gibi dokuz ille komşudur.",
            "Konya'nın en ünlü yemeği etli ekmektir. Halkı misafirperverdir ve şehirde birçok tarihî eser vardır.",
            "Konya Karadeniz kıyısındadır. Batısında Ege Denizi bulunur ve yalnızca iki ille komşudur.",
            "Konya'nın nüfusu kalabalıktır. Yazları sıcak ve kurak, kışları ise soğuk ve kar yağışlıdır."], "A", "zor", "Tip3k", "uzun şıklı", "metin", None, "c",
           "Göreceli konum özeti; bölge, denizlere uzaklık ve komşu iller gibi bilgileri içerir.", "A'da bölge, denize kıyısının olmaması ve komşu iller vardır. Cevap A.",
           {"B": "Yemek ve tarihî eserler konum bilgisi değildir.", "C": "Bilgiler yanlıştır; Konya iç ildir.", "D": "Nüfus ve iklim konum bilgisi değildir."}, baglam=False))

G[f"{T}_12"] = vg("SB.5.2.1_V07", bant={0: "Öğretmen", 1: "Ece", 2: "Kerem", 3: "Zeynep"})
S.append(Q("Görselde, öğretmenleriyle doğa gezisine çıkan öğrenciler verilmiştir.\n\nGörsele göre,\nI. Ece'nin yanında bir pusula vardır.\nII. Yerde katlanmış bir harita bulunmaktadır.\nIII. Öğrenciler sınıfta ders yapmaktadır.\n\nifadelerinden hangileri söylenebilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "kolay", "Tip4a", "görselli + öncüllü", "resim", f"gorseller/{T}_12.svg", "b",
           "Pusula ve harita, yön ve konum belirlemede kullanılan araçlardır.", "Ece'nin yanında pusula (I), yerde harita (II) vardır. Gezi açık havadadır (III yanlış). Cevap B.",
           {"A": "II de görselde vardır.", "C": "Gezi açık havadadır.", "D": "III görselle çelişir."}, cizim=cz("resim", "Doğa gezisinde pusula (V07)")))

G[f"{T}_13"] = vg("SB.5.2.1_V09", isaret={0: "1", 1: "2", 2: "3"})
S.append(Q("Görselin üst kısmında üç ilin şekli numaralandırılmış, alt kısmındaki haritada ise bu illerin yerleri aynı renklerle gösterilmiştir.\n\na) Akdeniz kıyısında yer alan il\nb) Karadeniz kıyısında yer alan ve doğusunda Rize bulunan il\nc) Denize kıyısı olmayan, ülkenin doğusundaki il\n\nNumaralı iller ile açıklamalar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-b, 2-c, 3-a", "1-c, 2-b, 3-a"], "C", "orta", "Tip2c", "görselli + eşleştirme", "harita", f"gorseller/{T}_13.svg", "a",
           "İllerin denizlere ve komşu illere göre konumu harita üzerinde belirlenir.", "Mavi il (1) Karadeniz kıyısındadır (b). Sarı il (2) iç kesimdedir (c). Yeşil il (3) Akdeniz kıyısındadır (a). Cevap C.",
           {"A": "1 Karadeniz kıyısındadır.", "B": "2'nin denize kıyısı yoktur.", "D": "1 ve 2 yer değiştirmiştir."}, cizim=cz("il şekilleri + harita", "Trabzon, Erzurum, Antalya (V09)")))

G[f"{T}_14"] = vk("V10", "V10", bant={0: ["Bursa'nın göreceli konumu", "", "1. Kuzeyinde Marmara Denizi vardır.", "", "2. Batısında Ege Denizi vardır.", "", "3. Doğusunda Bilecik ili bulunur.", "", "4. Güneydoğusunda Kütahya ili vardır."]}, bant_boy=34)
S.append(Q("Görselde, Can'ın Bursa'nın göreceli konumunu anlatmak için hazırladığı defter sayfası verilmiştir. Sol sayfada Bursa turuncu renkle, komşu illeri ise açık renkle çizilmiştir. Öğretmeni, sağ sayfadaki maddelerden birinin yanlış olduğunu söylemiştir.\n\nCan'ın düzeltmesi gereken madde hangisidir?",
           ["1. madde", "2. madde", "3. madde", "4. madde"], "B", "zor", "Tip3d", "görselli + düzeltme", "belge", f"gorseller/{T}_14.svg", "b",
           "Göreceli konum, harita ile karşılaştırılarak doğru biçimde yazılmalıdır.", "Haritada Bursa'nın batısında deniz değil, kara (komşu il) vardır. Bursa'nın batısında Balıkesir bulunur. Cevap B.",
           {"A": "Bursa'nın kuzeyinde Marmara Denizi vardır.", "C": "Bilecik Bursa'nın doğusundadır.", "D": "Kütahya Bursa'nın güneydoğusundadır."}, cizim=cz("defter", "Bursa haritası ve 4 madde (V10)")))

yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
