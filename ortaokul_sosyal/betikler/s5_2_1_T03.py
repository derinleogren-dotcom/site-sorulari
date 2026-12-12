from s5_2_1_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = vg("SB.5.2.1_V11", bant={0: "Liman", 1: "Dağlar", 2: "Havalimanı", 3: "Demir yolu", 4: "Kızılırmak"}, zemin={4})
S.append(Q("Görselde, Samsun'un göreceli konumunu tanıtmak için hazırlanmış bir kart verilmiştir.\n\nKarttaki özelliklerden hangisi Samsun'un denize göre konumuyla doğrudan ilgilidir?",
           ["Demir yolu", "Havalimanı", "Liman", "Dağlar"], "C", "kolay", "Tip4d", "görselli", "şema", f"gorseller/{T}_01.svg", "a",
           "Kıyıda yer alan iller liman kurarak denizden yararlanır.", "Liman, gemilerin yanaştığı kıyı yapısıdır; Samsun'un Karadeniz kıyısında olmasıyla ilgilidir. Cevap C.",
           {"A": "Demir yolu kara ulaşımıdır.", "B": "Havalimanı hava ulaşımıdır.", "D": "Dağlar yer şeklidir."}, cizim=cz("konum kartı", "Samsun ve 5 özellik (V11)")))

G[f"{T}_02"] = vg("SB.5.2.1_V14", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görseldeki numaralı haritaların her birinde Konya turuncu renkle, başka bir il ise sarı renkle gösterilmiştir.\n\nHangi haritalarda sarı renkle gösterilen il Konya'nın komşusu <u>değildir</u>?",
           ["1 ve 2", "1 ve 3", "2 ve 3", "2 ve 4"], "D", "orta", "Tip3a", "görselli + olumsuz", "harita", f"gorseller/{T}_02.svg", "a",
           "İki ilin komşu olması için ortak bir sınırlarının bulunması gerekir.", "1 ve 3'te sarı il Konya'ya değmektedir. 2 ve 4'te sarı il ile Konya arasında başka iller vardır. Cevap D.",
           {"A": "1'de sarı il Konya'ya değer.", "B": "1 ve 3'te iller komşudur.", "C": "3'te sarı il Konya'ya değer."}, kok_tipi="olumsuz", cizim=cz("4 harita", "Konya ile dört il (V14)")))

S.append(Q("Kayseri'de yaşayan Zeynep, ilini şöyle anlatmıştır:\n\nI. Kayseri, İç Anadolu'da yer alır.\nII. Kayseri, Erciyes Dağı'nın eteklerinde kurulmuştur.\nIII. Kayseri'nin kuzeyinde Yozgat, güneyinde Adana vardır.\nIV. Kayseri mantısı ülke genelinde çok ünlüdür.\n\nZeynep'in anlattıklarından hangileri Kayseri'nin göreceli konumuyla ilgilidir?",
           ["I ve IV", "II ve IV", "II, III ve IV", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + bağlam", "metin", None, "a",
           "Bölge, dağlar ve komşu iller göreceli konum bilgisidir; yöresel yemekler konum bilgisi değildir.", "I bölgeye, II dağa, III komşu illere göre konumu anlatır. IV yemekle ilgilidir. Cevap D.",
           {"A": "IV konum bilgisi değildir.", "B": "IV konum bilgisi değildir.", "C": "IV konum bilgisi değildir; I konum bilgisidir."}))

G[f"{T}_04"] = vk("V16", "Y", bant={5: "1", 4: "2", 1: "3", 3: "4", 6: "Kayseri"}, bant_kalin=True)
S.append(Q("Haritada Kayseri ve komşu illeri gösterilmiş, dört komşu il numaralandırılmıştır. Aşağıda bu illerin Kayseri'ye göre yönleri verilmiştir.\n\na) Kuzeydoğusunda\nb) Güneybatısında\nc) Kuzeyinde\nd) Güneydoğusunda\n\nNumaralı iller ile yönler aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-c, 3-d, 4-b", "1-c, 2-a, 3-d, 4-b", "1-c, 2-a, 3-b, 4-d", "1-c, 2-d, 3-a, 4-b"], "B", "orta", "Tip2c", "görselli + eşleştirme", "harita", f"gorseller/{T}_04.svg", "a",
           "Komşu illerin yönü, pusula gülüne göre belirlenir.", "1 kuzeyde (c), 2 kuzeydoğuda (a), 3 güneydoğuda (d), 4 güneybatıdadır (b). Cevap B.",
           {"A": "1 kuzeyde, 2 kuzeydoğudadır.", "C": "3 güneydoğuda, 4 güneybatıdadır.", "D": "2 kuzeydoğuda, 3 güneydoğudadır."}, cizim=cz("yakın harita", "Kayseri ve komşuları (V16)")))

G[f"{T}_05"] = tablo_svg(["İl", "Denize kıyısı", "Komşu il sayısı"], [["Samsun", "Var", "5"], ["Konya", "Yok", "9"], ["Trabzon", "Var", "4"], ["Kırşehir", "Yok", "5"]],
                         genis=[300, 350, 350], ust="Bazı illerin göreceli konum özellikleri")
S.append(Q("Tabloda bazı illerin denize kıyısının olup olmadığı ve komşu il sayıları verilmiştir.\n\nTabloya göre denize kıyısı olmayan iller içinde komşu sayısı en fazla olan il ile denize kıyısı olan iller içinde komşu sayısı en az olan il aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Kırşehir", "Samsun"], ["Konya", "Samsun"], ["Konya", "Trabzon"], ["Kırşehir", "Trabzon"]], "C", "zor", "Tip5b", "tablolu + sütunlu", "tablo", f"gorseller/{T}_05.svg", "a",
           "Tablolar, illerin göreceli konum özelliklerini karşılaştırmayı kolaylaştırır.", "Kıyısı olmayanlar Konya (9) ve Kırşehir (5): en fazla Konya. Kıyısı olanlar Samsun (5) ve Trabzon (4): en az Trabzon. Cevap C.",
           {"A": "Kırşehir'in komşusu Konya'dan azdır; Samsun'un komşusu Trabzon'dan fazladır.", "B": "Samsun'un komşusu Trabzon'dan fazladır.", "D": "Kırşehir'in komşusu Konya'dan azdır."}, sutun=["Kıyısı yok, komşusu en fazla", "Kıyısı var, komşusu en az"], cizim=cz("tablo", "4 il × kıyı ve komşu sayısı", "kod (svg)")))

G[f"{T}_06"] = vk("V18", "Y", bant={4: "Trabzon"}, bant_kalin=True)
S.append(Q("Haritada Trabzon ve komşu illeri gösterilmiştir.\n\nHaritaya göre Trabzon'un kuzeyinde ne bulunur?",
           ["Karadeniz", "Akdeniz", "Ege Denizi", "Başka bir il"], "A", "kolay", "Tip4c", "görselli", "harita", f"gorseller/{T}_06.svg", "a",
           "Kıyı illerinin göreceli konumu belirlenirken kıyısında bulunduğu deniz belirtilir.", "Haritada Trabzon'un kuzeyinde mavi renkli deniz, yani Karadeniz vardır. Cevap A.",
           {"B": "Akdeniz ülkenin güneyindedir.", "C": "Ege Denizi ülkenin batısındadır.", "D": "Trabzon'un kuzeyinde il yoktur, deniz vardır."}, cizim=cz("yakın harita", "Trabzon ve komşuları (V18)")))

G[f"{T}_07"] = vk("V20", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Haritada Eskişehir turuncu renkle gösterilmiş, dört il numaralandırılmıştır.\n\nNumaralı illerin Eskişehir'e göre yönleriyle ilgili aşağıdakilerden hangisi doğrudur?",
           ["1 numaralı il Eskişehir'in güneydoğusundadır.", "2 numaralı il Eskişehir'in güneyindedir.", "3 numaralı il Eskişehir'in kuzeybatısındadır.", "4 numaralı il Eskişehir'in kuzeyindedir."],
           "B", "orta", "Tip3e", "görselli + yön", "harita", f"gorseller/{T}_07.svg", "a",
           "Yön belirlenirken pusula gülü esas alınır.", "1 kuzeybatıda, 2 güneyde, 3 kuzeydoğuda, 4 güneydoğudadır. Cevap B.",
           {"A": "1 kuzeybatıdadır.", "C": "3 kuzeydoğudadır.", "D": "4 güneydoğudadır."}, cizim=cz("harita", "Eskişehir ve 4 işaret (V20)")))

S.append(Q("Konya'dan İstanbul'a taşınan Selin, eski sınıf arkadaşlarına yeni yaşadığı ilin göreceli konumunu anlatan bir mektup yazacaktır.\n\nSelin'in mektubuna yazabileceği en uygun açıklama aşağıdakilerden hangisidir?",
           ["İstanbul'da nüfus çok kalabalıktır; trafik sabahları ve akşamları çok yoğun olur.",
            "İstanbul'da yüzyıllar önce yapılmış saraylar, camiler, kuleler ve müzeler gibi pek çok tarihî eser vardır.",
            "İstanbul'da yazlar sıcak ve nemli geçer, kışın ise zaman zaman kar yağar.",
            "İstanbul, Karadeniz ile Marmara arasında, Asya ve Avrupa'yı ayıran boğazın iki yakasındadır."], "D", "zor", "Tip3k", "uzun şıklı + bağlam", "metin", None, "c",
           "Göreceli konum açıklaması, bir yerin denizlere, kıtalara ve çevresine göre durumunu anlatır.", "D'de İstanbul'un denizlere, kıtalara ve boğaza göre konumu anlatılmıştır. Cevap D.",
           {"A": "Nüfus ve trafik konum bilgisi değildir.", "B": "Tarihî eserler konum bilgisi değildir.", "C": "İklim konum bilgisi değildir."}))

G[f"{T}_09"] = vk("V06", "V06", bant=KROKI, bant_boy=30)
S.append(Q("Görselde bir mahallenin krokisi verilmiştir.\n\nKrokiye göre okulun hemen batısındaki yapı ile hemen doğusundaki yapı aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Cami", "Hastane"], ["Hastane", "Market"], ["Hastane", "Cami"], ["Orman", "Cami"]], "C", "kolay", "Tip3i", "görselli + kroki", "kroki", f"gorseller/{T}_09.svg", "a",
           "Krokide yönler pusula gülüne göre belirlenir: sol batı, sağ doğudur.", "Okul üst sıranın ortasındadır. Solunda hastane, sağında cami vardır. Cevap C.",
           {"A": "Sütunlar yer değiştirmiştir.", "B": "Market okulun doğusunda değil, güneydoğusundadır.", "D": "Orman okulun güneybatısındadır."}, sutun=["Batısında", "Doğusunda"], cizim=cz("kroki", "Mahalle krokisi (V06)")))

G[f"{T}_10"] = vk("V12", isaret={0: "1", 1: "2", 2: "3", 3: "4", 4: "5"})
S.append(Q("Haritada Ankara'dan Samsun'a otobüsle yapılan bir yolculuğun güzergâhı gösterilmiştir. 1 numaralı durak Ankara, 2 numaralı durak Kırıkkale, 3 numaralı durak Çorum, 4 numaralı durak Amasya, 5 numaralı durak Samsun'dur.\n\nHaritaya ve verilen bilgilere göre aşağıdakilerden hangisi doğrudur?",
           ["Samsun'a varmadan önce geçilen son il Amasya'dır.", "Yolculuk boyunca yalnızca bir il geçilmiştir.", "Yolculuk Akdeniz kıyısında sona ermiştir.", "Yolculuk boyunca hep güneye doğru gidilmiştir."], "A", "orta", "Tip3b", "görselli + güzergâh", "harita", f"gorseller/{T}_10.svg", "a",
           "Güzergâh haritaları illerin birbirine göre konumunu gösterir.", "4 numaralı durak Amasya'dır ve 5'ten (Samsun) hemen öncedir. Cevap A.",
           {"B": "Kırıkkale, Çorum ve Amasya geçilmiştir.", "C": "Samsun Karadeniz kıyısındadır.", "D": "Yolculuk kuzeydoğuya doğrudur."}, cizim=cz("harita", "Ankara–Samsun güzergâhı (V12)")))

G[f"{T}_11"] = sutun_grafik("Bazı illerin komşu il sayısı", ["Konya", "Erzurum", "Samsun", "Trabzon"], [9, 9, 5, 4], eksen="Komşu il sayısı", ymax=10, adim=1)
S.append(Q("Grafikte bazı illerin komşu il sayıları verilmiştir. Samsun ve Trabzon Karadeniz kıyısındadır; Konya ve Erzurum'un denize kıyısı yoktur.\n\nGrafiğe ve verilen bilgilere göre,\nI. Konya ile Erzurum'un komşu il sayıları eşittir.\nII. Samsun'un komşu il sayısı, Trabzon'unkinden bir fazladır.\nIII. Komşu il sayısı en az olan il, denize kıyısı olmayan bir ildir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "zor", "Tip5a", "öncüllü + grafikli", "grafik", f"gorseller/{T}_11.svg", "a",
           "Komşu il sayısı, bir ilin göreceli konumunu anlatan bilgilerdendir.", "Konya ve Erzurum 9'ar (I). 5 − 4 = 1 (II). En az komşu Trabzon'dadır, Trabzon kıyı ilidir (III yanlış). Cevap B.",
           {"A": "II de grafikten çıkar.", "C": "III yanlıştır.", "D": "III yanlıştır."}, cizim=cz("sütun grafiği", "9, 9, 5, 4", "kod (svg)")))

G[f"{T}_12"] = vk("V03")
S.append(Q("Haritada turuncu renkle Samsun, mor renkle Kırşehir gösterilmiştir.\n\nHaritaya göre,\nI. Turuncu il Karadeniz kıyısındadır.\nII. Mor ilin denize kıyısı yoktur.\nIII. Mor il, turuncu ilin kuzeyindedir.\n\nifadelerinden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "kolay", "Tip4a", "görselli + öncüllü", "harita", f"gorseller/{T}_12.svg", "a",
           "Harita okunarak illerin denizlere ve birbirine göre konumu belirlenir.", "Turuncu il kuzey kıyısındadır (I). Mor il iç kesimdedir (II). Mor il turuncu ilin güneybatısındadır (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "Mor il güneybatıdadır.", "D": "III yanlıştır."}, cizim=cz("harita", "Samsun ve Kırşehir (V03)")))

G[f"{T}_13"] = kartlar([("1", "Kayseri, Erciyes Dağı'nın eteklerinde kurulmuştur.", None), ("2", "Samsun'un doğusunda Ordu ili bulunur.", None),
                        ("3", "Bursa'nın kuzeyinde Marmara Denizi vardır.", None), ("4", "Eskişehir, hızlı tren hattı üzerindedir.", None)], 2, numara=False,
                       baslik="Göreceli konum kartları")
S.append(Q("Görseldeki kartlarda bazı illerin göreceli konum özellikleri verilmiştir. Aşağıda bu özelliklerin türleri harflerle gösterilmiştir.\n\nK: Denize göre konum\nL: Ulaşım yollarına göre konum\nM: Yer şekillerine göre konum\nN: Komşu illere göre konum\n\nKartlar ile türler aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-K, 2-N, 3-M, 4-L", "1-M, 2-L, 3-K, 4-N", "1-M, 2-N, 3-K, 4-L", "1-N, 2-M, 3-K, 4-L"], "C", "orta", "Tip2b", "görselli + eşleştirme", "belge", f"gorseller/{T}_13.svg", "c",
           "Göreceli konum; denizlere, ulaşım yollarına, yer şekillerine ve komşu illere göre belirlenebilir.", "1 dağa (M), 2 komşu ile (N), 3 denize (K), 4 ulaşım yoluna (L) göredir. Cevap C.",
           {"A": "1 dağ, 3 denizle ilgilidir.", "B": "2 komşu il, 4 ulaşımla ilgilidir.", "D": "1 ve 2 yer değiştirmiştir."}, cizim=cz("kartlar", "Dört göreceli konum özelliği", "kod (svg)")))

G[f"{T}_14"] = vk("V08", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Haritada Ankara turuncu renkle gösterilmiş, dört il numaralandırılmıştır. Ahmet, numaralı illerin Ankara'ya göre yönlerini şöyle yazmıştır:\n\n1: Kuzeybatı · 2: Kuzeydoğu · 3: Güneydoğu · 4: Doğu\n\nÖğretmeni, Ahmet'in bir ilin yönünü yanlış yazdığını söylemiştir. Ahmet'in yanlış yazdığı il ve bu ilin doğru yönü aşağıdakilerin hangisinde verilmiştir?",
           [["3", "Güneybatı"], ["2", "Kuzeybatı"], ["4", "Batı"], ["1", "Güneydoğu"]], "A", "zor", "Tip3d", "görselli + düzeltme", "harita", f"gorseller/{T}_14.svg", "a",
           "Ara yönler, iki ana yönün arasında kalan yönlerdir.", "3 numaralı il Ankara'nın sol altında, yani güneybatısındadır. Diğerleri doğrudur. Cevap A.",
           {"B": "2 kuzeydoğudadır; doğru yazılmıştır.", "C": "4 doğudadır; doğru yazılmıştır.", "D": "1 kuzeybatıdadır; doğru yazılmıştır."}, sutun=["Yanlış yazılan il", "Doğru yön"], cizim=cz("harita", "Ankara ve 4 işaret (V08)")))

yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
