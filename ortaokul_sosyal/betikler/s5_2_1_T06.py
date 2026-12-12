from s5_2_1_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = vk("V01")
S.append(Q("Haritada turuncu renkle Konya, sarı renkle Konya'nın komşu illeri gösterilmiştir.\n\nHaritaya göre Konya'nın göreceli konumuyla ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Komşu il sayısı fazladır ve denize kıyısı yoktur.", "Karadeniz kıyısında yer alır.", "Hiçbir komşu ili bulunmaz.", "Ülkenin en doğu ucunda yer alır."], "A", "kolay", "Tip4c", "görselli", "harita", f"gorseller/{T}_01.svg", "a",
           "Komşu il sayısı ve denize kıyısı olup olmaması, göreceli konum özelliğidir.", "Konya'nın çevresinde çok sayıda sarı il vardır ve Konya hiçbir denize değmez. Cevap A.",
           {"B": "Konya iç kesimdedir.", "C": "Haritada çok sayıda komşu vardır.", "D": "Konya ülkenin orta kesimindedir."}, cizim=cz("harita", "Konya ve komşuları (V01)")))

G[f"{T}_02"] = vk("V16", "Y", bant={0: "Adana", 1: "K.Maraş", 2: "Nevşehir", 3: "Niğde", 4: "Sivas", 5: "Yozgat", 6: "Kayseri"}, bant_boy=30)
S.append(Q("Haritada Kayseri ve komşu illeri gösterilmiştir. Kayseri'den yola çıkan bir aile, Akdeniz kıyısına ulaşmak için güneye doğru yolculuk yapacaktır.\n\nAilenin Kayseri'den çıktıktan sonra gireceği ilk il aşağıdakilerden hangisidir?",
           ["Sivas", "Yozgat", "Adana", "Nevşehir"], "C", "kolay", "Tip3i", "görselli + güzergâh", "harita", f"gorseller/{T}_02.svg", "a",
           "Yolculuk yönü, komşu illerin yönlerine bakılarak belirlenir.", "Kayseri'nin güneyindeki komşu il Adana'dır; Adana Akdeniz kıyısındadır. Cevap C.",
           {"A": "Sivas kuzeydoğudadır.", "B": "Yozgat kuzeydedir.", "D": "Nevşehir batıdadır."}, cizim=cz("yakın harita", "Kayseri ve komşuları (V16)")))

G[f"{T}_03"] = vk("V27", "Y", bant={0: "Adana", 1: "Antalya", 2: "Karaman", 3: "Konya", 4: "Niğde", 5: "Mersin"}, bant_boy=32)
S.append(Q("Haritada Mersin ve komşu illeri gösterilmiştir.\n\nHaritaya göre,\nI. Mersin'in kuzeybatısında Karaman vardır.\nII. Mersin'in doğusunda Adana vardır.\nIII. Mersin'in kuzeyinde Ege Denizi vardır.\n\nifadelerinden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "orta", "Tip4a", "görselli + öncüllü", "harita", f"gorseller/{T}_03.svg", "a",
           "Komşu illerin ve denizlerin yönü, pusula gülüne göre belirlenir.", "Karaman sol üstte (kuzeybatı), Adana sağda (doğu) yer alır. Mersin'in kuzeyinde deniz değil, Konya ve Karaman vardır; deniz güneydedir. Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}, cizim=cz("yakın harita", "Mersin ve komşuları (V27)")))

G[f"{T}_04"] = vk("V19", isaret={0: "1", 1: "3", 2: "4", 3: "2"})
S.append(Q("Haritada Kayseri turuncu renkle gösterilmiş, dört il numaralandırılmıştır.\n\nNumaralı illerden hangisi hem Kayseri'nin güneyinde hem de Akdeniz kıyısında yer alır?",
           ["1", "2", "3", "4"], "D", "orta", "Tip3f", "görselli + iki koşul", "harita", f"gorseller/{T}_04.svg", "a",
           "İllerin yönü ve kıyısında bulunduğu deniz harita üzerinden belirlenir.", "4 numaralı il Kayseri'nin altında, yani güneyindedir ve Akdeniz kıyısındadır. Cevap D.",
           {"A": "1 kuzeydoğuda, Karadeniz kıyısındadır.", "B": "2 doğudadır, kıyısı yoktur.", "C": "3 batıda, Ege kıyısındadır."}, cizim=cz("harita", "Kayseri ve 4 işaret (V19)")))

G[f"{T}_05"] = vk("V20", isaret={0: "2", 1: "3", 2: "4", 3: "1"})
S.append(Q("Haritada Eskişehir turuncu renkle gösterilmiş, dört il numaralandırılmıştır. Eskişehir'de yaşayan Burak, tatilde numaralı illerden birine gidecektir. Burak'ın gideceği ilin denize kıyısı yoktur.\n\nBurak'ın gideceği il hangi numarayla gösterilmiştir?",
           ["1", "2", "3", "4"], "A", "kolay", "Tip2a", "görselli + bağlam", "harita", f"gorseller/{T}_05.svg", "a",
           "Haritada denize değmeyen iller iç kesimdeki illerdir.", "2, 3 ve 4 numaralı iller deniz kıyısındadır. 1 numaralı il güneydoğudadır ve denize değmez. Cevap A.",
           {"B": "2 Marmara ve Karadeniz kıyısındadır.", "C": "3 Akdeniz kıyısındadır.", "D": "4 Karadeniz kıyısındadır."}, cizim=cz("harita", "Eskişehir ve 4 işaret (V20)")))

G[f"{T}_06"] = vk("V05", "V05", bant={0: "Afyon", 1: "Ankara", 2: "Bilecik", 3: "Konya", 4: "Kütahya", 5: "Eskişehir"}, bant_boy=30)
S.append(Q("Haritada Eskişehir ve bazı komşu illeri gösterilmiştir. Kütahya'dan Ankara'ya kara yoluyla giden bir yolcu Eskişehir'in içinden geçecektir.\n\nBu yolcu Eskişehir'den geçerken hangi yöne doğru ilerler?",
           ["Batıya", "Doğuya", "Güneye", "Kuzeye"], "B", "orta", "Tip3e", "görselli + yön", "harita", f"gorseller/{T}_06.svg", "a",
           "Bir ilin batısındaki ilden doğusundaki ile giden kişi doğuya ilerler.", "Kütahya Eskişehir'in batısında, Ankara doğusundadır. Yolcu batıdan doğuya, yani doğuya doğru ilerler. Cevap B.",
           {"A": "Batı, yolcunun geldiği yöndür.", "C": "Güneyde Afyon ve Konya vardır.", "D": "Kuzeybatıda Bilecik vardır."}, cizim=cz("yakın harita", "Eskişehir ve komşuları (V05)")))

G[f"{T}_07"] = kavram("Bursa", [("Kuzeyinde", "Ege Denizi"), ("Doğusunda", "Bilecik"), ("Batısında", "Balıkesir"), ("Güneyinde", "Kütahya")])
S.append(Q("Görselde, Can'ın Bursa'nın göreceli konumunu göstermek için çizdiği şema verilmiştir. Öğretmeni, şemadaki bir bilginin yanlış olduğunu söylemiştir.\n\nŞemadaki yanlış bilgi ve doğrusu aşağıdakilerin hangisinde verilmiştir?",
           [["Batısında Balıkesir", "Batısında Bilecik"], ["Güneyinde Kütahya", "Güneyinde Antalya"], ["Doğusunda Bilecik", "Doğusunda Balıkesir"], ["Kuzeyinde Ege Denizi", "Kuzeyinde Marmara Denizi"]], "D", "orta", "Tip3d", "görselli + düzeltme", "şema", f"gorseller/{T}_07.svg", "b",
           "Göreceli konumu gösteren şemalarda denizler ve komşu iller doğru yönlere yerleştirilmelidir.", "Bursa'nın kuzeyinde Ege Denizi değil, Marmara Denizi vardır. Diğer bilgiler doğrudur. Cevap D.",
           {"A": "Balıkesir batıdadır; doğrudur.", "B": "Kütahya güneydedir; doğrudur.", "C": "Bilecik doğudadır; doğrudur."}, sutun=["Yanlış bilgi", "Doğrusu"], cizim=cz("kavram şeması", "Bursa ve 4 yön", "kod (svg)")))

G[f"{T}_08"] = vk("V26", "Y", bant={0: "Ağrı", 1: "Ardahan", 2: "Artvin", 3: "Bayburt", 4: "Bingöl", 5: "Erzincan", 6: "Kars", 7: "Muş", 8: "Rize", 9: "Erzurum"}, bant_boy=30)
S.append(Q("Haritada Erzurum ve komşu illeri gösterilmiştir.\n\nHaritaya göre Erzurum'un güneyindeki komşu il aşağıdakilerden hangisidir?",
           ["Artvin", "Erzincan", "Muş", "Kars"], "C", "kolay", "Tip4d", "görselli + yön", "harita", f"gorseller/{T}_08.svg", "a",
           "Pusula gülünde aşağı yön güneydir.", "Erzurum'un hemen altında Muş vardır. Cevap C.",
           {"A": "Artvin kuzeydedir.", "B": "Erzincan batıdadır.", "D": "Kars doğu-kuzeydoğudadır."}, cizim=cz("yakın harita", "Erzurum ve komşuları (V26)")))

G[f"{T}_09"] = vk("V30", isaret={0: "3", 1: "2", 2: "4", 3: "1"})
S.append(Q("Haritada Antalya turuncu renkle gösterilmiş, dört il numaralandırılmıştır. Antalya'da yaşayan Elif, yaz tatilinde bir ile gidecektir. Elif'in gideceği il Antalya'nın kuzeyinde ve Karadeniz kıyısındadır.\n\nElif'in gideceği il hangi numarayla gösterilmiştir?",
           ["1", "2", "3", "4"], "B", "orta", "Tip2b", "görselli + bağlam", "harita", f"gorseller/{T}_09.svg", "a",
           "Yön ve deniz bilgisi birlikte kullanılarak bir il bulunabilir.", "Karadeniz kıyısındaki numaralı il 2'dir ve Antalya'nın kuzeyindedir. Cevap B.",
           {"A": "1 Ege kıyısındadır.", "C": "3 kuzeybatıdadır, Karadeniz kıyısında değildir.", "D": "4 doğudadır, kıyısı yoktur."}, cizim=cz("harita", "Antalya ve 4 işaret (V30)")))

G[f"{T}_10"] = vg("SB.5.2.1_V11", bant={0: "Liman", 1: "Dağlar", 2: "Havalimanı", 3: "Demir yolu", 4: "Kızılırmak"}, zemin={4})
S.append(Q("Görselde, Samsun'un göreceli konumunu tanıtmak için hazırlanmış bir kart verilmiştir.\n\nKarttaki özelliklerden hangileri Samsun'un ulaşım yollarına göre konumunu anlatır?",
           ["Liman, havalimanı ve demir yolu", "Dağlar, Kızılırmak ve havalimanı", "Liman, Kızılırmak ve dağlar", "Demir yolu, dağlar ve Kızılırmak"], "A", "orta", "Tip1", "görselli + sınıflandırma", "şema", f"gorseller/{T}_10.svg", "a",
           "Ulaşım yolları; kara, deniz, hava ve demir yollarıdır.", "Liman deniz, havalimanı hava, demir yolu ise demir yolu ulaşımıdır. Dağlar ve Kızılırmak doğal özelliklerdir. Cevap A.",
           {"B": "Dağlar ve Kızılırmak ulaşım yolu değildir.", "C": "Kızılırmak ve dağlar doğal özelliklerdir.", "D": "Dağlar ve Kızılırmak ulaşım yolu değildir."}, cizim=cz("konum kartı", "Samsun kartı (V11)")))

G[f"{T}_11"] = tablo_svg(["Yön", "Rize'ye göre"], [["Kuzeyinde", "Karadeniz"], ["Doğusunda", "Artvin"], ["Batısında", "Trabzon"], ["Güneyinde", "Erzurum"]], genis=[450, 550], ust="Rize'nin göreceli konumu")
S.append(Q("Tabloda Rize'nin göreceli konumuyla ilgili bilgiler verilmiştir.\n\nTablodaki bilgileri doğru biçimde özetleyen cümle aşağıdakilerden hangisidir?",
           ["Rize, Karadeniz kıyısında olup doğusunda Trabzon, batısında Artvin, güneyinde Erzurum bulunur.",
            "Rize, Akdeniz kıyısında olup doğusunda Artvin, batısında Trabzon, güneyinde Erzurum bulunur.",
            "Rize, Karadeniz kıyısında olup doğusunda Artvin, batısında Trabzon, güneyinde Erzurum bulunur.",
            "Rize'nin denize kıyısı olmayıp doğusunda Artvin, batısında Trabzon, güneyinde Erzurum bulunur."], "C", "zor", "Tip3k", "uzun şıklı + tablolu", "tablo", f"gorseller/{T}_11.svg", "c",
           "Göreceli konum özetlenirken tablodaki bütün bilgiler doğru yönleriyle aktarılmalıdır.", "C'de deniz ve üç komşu il tablodaki yönleriyle doğru verilmiştir. Cevap C.",
           {"A": "Artvin ile Trabzon'un yönleri ters yazılmıştır.", "B": "Rize Karadeniz kıyısındadır.", "D": "Rize'nin kuzeyinde deniz vardır."}, cizim=cz("tablo", "Rize'ye göre 4 yön", "kod (svg)")))

G[f"{T}_12"] = sutun_grafik("Okula bazı yerlerin uzaklığı", ["Park", "Cami", "Market", "Kütüphane"], [300, 150, 450, 250], eksen="Uzaklık (m)", ymax=500, adim=50)
S.append(Q("Elif'in okulunun kuzeyinde park, doğusunda cami, güneyinde market, batısında kütüphane vardır. Grafikte bu yerlerin okula olan uzaklıkları verilmiştir.\n\nGrafiğe ve verilen bilgilere göre okula en yakın yer, okulun hangi yönündedir?",
           ["Batı", "Güney", "Kuzey", "Doğu"], "D", "orta", "Tip5d", "grafikli + bağlam", "grafik", f"gorseller/{T}_12.svg", "a",
           "Bir yerin konumu, çevresindeki yerlere göre yön ve uzaklık bilgisiyle anlatılabilir.", "En kısa sütun camidir (150 m); cami okulun doğusundadır. Cevap D.",
           {"A": "Batıdaki kütüphane 250 m'dir.", "B": "Güneydeki market en uzaktır.", "C": "Kuzeydeki park 300 m'dir."}, cizim=cz("sütun grafiği", "300, 150, 450, 250", "kod (svg)")))

G[f"{T}_13"] = vk("V02", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Haritada Kayseri turuncu renkle gösterilmiş, çevresindeki dört il numaralandırılmıştır.\n\nKayseri'ye göre birbirinin tam ters yönünde bulunan iki il aşağıdakilerin hangisinde verilmiştir?",
           ["1 ve 2", "1 ve 3", "2 ve 3", "2 ve 4"], "A", "zor", "Tip3g", "görselli + ters yön", "harita", f"gorseller/{T}_13.svg", "a",
           "Kuzeydoğunun tersi güneybatı, kuzeybatının tersi güneydoğudur.", "1 numaralı il kuzeydoğuda, 2 numaralı il güneybatıdadır; bu yönler birbirinin tersidir. Cevap A.",
           {"B": "1 kuzeydoğu, 3 kuzeybatıdır.", "C": "2 güneybatı, 3 kuzeybatıdır.", "D": "2 güneybatı, 4 güneydoğudur."}, cizim=cz("harita", "Kayseri ve 4 işaret (V02)")))

yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
