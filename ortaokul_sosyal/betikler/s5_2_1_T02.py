from s5_2_1_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = vk("V23")
S.append(Q("Haritada turuncu renkle Bursa, sarı renkle Bursa'nın komşu illeri gösterilmiştir.\n\nHaritaya göre Bursa'nın kuzeyinde hangi deniz bulunur?",
           ["Karadeniz", "Marmara Denizi", "Ege Denizi", "Akdeniz"], "B", "kolay", "Tip4d", "görselli", "harita", f"gorseller/{T}_01.svg", "a",
           "Bir ilin denizlere göre konumu, göreceli konum özelliğidir.", "Bursa'nın hemen kuzeyinde, Türkiye'nin içinde kalan Marmara Denizi vardır. Cevap B.",
           {"A": "Karadeniz ülkenin kuzeyindedir, Bursa'ya kıyısı yoktur.", "C": "Ege Denizi batıdadır.", "D": "Akdeniz güneydedir."}, cizim=cz("harita", "Bursa ve komşuları (V23)")))

G[f"{T}_02"] = vk("V15", "Y", bant={2: "1", 3: "2", 0: "3", 1: "4", 5: "Samsun"}, bant_kalin=True)
S.append(Q("Haritada Samsun ve komşu illeri gösterilmiş, bazı komşular numaralandırılmıştır. Aşağıda bu illerin Samsun'a göre yönleri harflerle verilmiştir.\n\na) Batısında\nb) Güneybatısında\nc) Güneyinde\nd) Doğusunda\n\nNumaralı iller ile yönler aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-d, 3-c, 4-b", "1-d, 2-b, 3-c, 4-a", "1-d, 2-a, 3-b, 4-c", "1-d, 2-a, 3-c, 4-b"], "D", "orta", "Tip2c", "görselli + eşleştirme", "harita", f"gorseller/{T}_02.svg", "a",
           "Komşu illerin yönleri, pusula gülüne bakılarak belirlenir.", "1 doğuda (d), 2 batıda (a), 3 güneyde (c), 4 güneybatıda (b) yer alır. Cevap D.",
           {"A": "1 doğudadır, 2 batıdadır.", "B": "2 batıda, 4 güneybatıdadır.", "C": "3 güneyde, 4 güneybatıdadır."}, cizim=cz("yakın harita", "Samsun ve komşuları (V15)")))

S.append(Q("Aşağıdakilerden hangisi Samsun'un göreceli konumuyla ilgili <u>yanlış</u> bir bilgidir?",
           ["Akdeniz kıyısında yer alır.", "Kuzeyinde Karadeniz bulunur.", "Doğusunda Ordu ili vardır.", "Batısında Sinop ili vardır."], "A", "kolay", "Tip3a", "olumsuz", "metin", None, "a",
           "Samsun, Karadeniz kıyısında bir ildir.", "Samsun Karadeniz kıyısındadır; Akdeniz'e kıyısı yoktur. Cevap A.",
           {"B": "Doğru bir bilgidir.", "C": "Doğru bir bilgidir.", "D": "Doğru bir bilgidir."}, kok_tipi="olumsuz", baglam=False))

S.append(Q("Konya'nın denize kıyısı yoktur. Sınıfta öğretmen, öğrencilerden \"Konya bir deniz kıyısında olsaydı ne değişirdi?\" sorusunu düşünmelerini istemiştir.\n\nKonya'nın bir deniz kıyısında yer aldığı varsayılırsa aşağıdakilerden hangisinin gerçekleşmesi beklenir?",
           ["Konya'nın hiç komşu ili kalmazdı.", "Konya'nın yüzölçümü kendiliğinden küçülürdü.", "Konya'da liman kurulabilir, deniz yoluyla ticaret yapılabilirdi.", "Konya ülkenin tam ortasında yer alırdı."], "C", "orta", "Tip3c", "varsayım + bağlam", "metin", None, "a",
           "Denize kıyısı olan illerde liman ve deniz yolu ulaşımı gelişebilir.", "Kıyı illerinde limanlar kurulur ve deniz yoluyla ticaret yapılır. Cevap C.",
           {"A": "Kıyı illerinin de komşu illeri vardır.", "B": "Kıyıda olmak yüzölçümünü değiştirmez.", "D": "Kıyıda olmak ülkenin ortasında olmak değildir."}, kok_tipi="varsayım"))

G[f"{T}_05"] = sutun_grafik("Samsun'dan bazı illere kara yolu uzaklığı", ["Amasya", "Ordu", "Ankara", "İstanbul"], [130, 160, 410, 740], eksen="Uzaklık (km)", ymax=800, adim=100)
S.append(Q("Grafikte Samsun'dan bazı illere olan yaklaşık kara yolu uzaklıkları verilmiştir. Amasya ve Ordu, Samsun'un komşu illeridir.\n\nGrafiğe göre,\nI. Samsun'a komşu iller, grafikteki diğer illerden daha yakındır.\nII. İstanbul'un uzaklığı, Ankara'nın uzaklığının iki katından fazladır.\nIII. Ordu, Samsun'a Amasya'dan 30 km daha uzaktır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "zor", "Tip5a", "öncüllü + grafikli", "grafik", f"gorseller/{T}_05.svg", "a",
           "Komşu iller genellikle bir ile en yakın illerdir; uzaklık da göreceli konum bilgisidir.", "130 ve 160 en kısa uzaklıklardır (I). 2 × 410 = 820 > 740 olduğu için II yanlıştır. 160 − 130 = 30 (III). Cevap C.",
           {"A": "III de grafikten çıkar.", "B": "II yanlıştır.", "D": "II yanlıştır."}, cizim=cz("sütun grafiği", "130, 160, 410, 740", "kod (svg)")))

G[f"{T}_06"] = vg("SB.5.2.1_V13", bant={0: "Öğretmen", 1: "Ali", 2: "Defne", 3: "Emre"})
S.append(Q("Görselde, sosyal bilgiler dersinde öğretmenin duvardaki Türkiye haritasında turuncu renkle bir il gösterdiği an verilmiştir.\n\nHaritaya göre turuncu renkle gösterilen ilin göreceli konumuyla ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Karadeniz kıyısında yer alır.", "Ülkenin en doğusunda yer alır.", "Ege Denizi kıyısında yer alır.", "Denize kıyısı yoktur, ülkenin orta kesimindedir."], "D", "kolay", "Tip4c", "görselli + harita", "harita", f"gorseller/{T}_06.svg", "a",
           "Harita, bir ilin ülke içindeki yerini ve denizlere uzaklığını gösterir.", "Turuncu il haritanın ortasındadır ve hiçbir denize değmez. Cevap D.",
           {"A": "İl kuzey kıyıda değildir.", "B": "İl ortadadır.", "C": "İl batı kıyısında değildir."}, cizim=cz("resim + harita", "Sınıfta Türkiye haritası (V13)")))

G[f"{T}_07"] = vg("SB.5.2.1_V22", bant={0: "Hızlı tren", 1: "Porsuk Çayı", 2: "Havalimanı", 3: "Üniversiteler", 4: "Dağlar"}, zemin={4})
S.append(Q("Görselde, Eskişehir'in göreceli konumunu tanıtmak için hazırlanmış bir kart verilmiştir. Eskişehir, İstanbul ile Ankara arasındaki hızlı tren hattı üzerinde yer alır.\n\nKarta ve verilen bilgiye göre Eskişehir'in göreceli konumuyla ilgili aşağıdaki yargılardan hangisi doğrudur?",
           ["İki büyük şehir arasında, ulaşım bakımından önemli bir yerdedir.", "Hiçbir ulaşım yoluna yakın değildir.", "Bir deniz kıyısında kurulmuştur.", "Ülkenin en doğusundaki ildir."], "A", "orta", "Tip3b", "görselli + çıkarım", "şema", f"gorseller/{T}_07.svg", "c",
           "Bir ilin ulaşım yollarına göre konumu, göreceli konumunun önemli bir parçasıdır.", "Hızlı tren hattı ve havalimanı, Eskişehir'in ulaşım bakımından önemli bir yerde olduğunu gösterir. Cevap A.",
           {"B": "Hızlı tren ve havalimanı vardır.", "C": "Kartta deniz yoktur; akarsu vardır.", "D": "Eskişehir ülkenin batısındadır."}, cizim=cz("konum kartı", "Eskişehir ve 5 özellik (V22)")))

G[f"{T}_08"] = vk("V17", "Y")
S.append(Q("Haritada turuncu renkle Konya, farklı renklerle Konya'nın bütün komşu illeri gösterilmiştir.\n\nHaritaya göre Konya'nın komşu sayısı ve bu komşulardan denize kıyısı olanların sayısı aşağıdakilerin hangisinde doğru verilmiştir?",
           [["8", "1"], ["8", "2"], ["9", "1"], ["9", "2"]], "D", "zor", "Tip3f", "görselli + sayma", "harita", f"gorseller/{T}_08.svg", "a",
           "Bir ilin komşuları ve komşularının denize kıyısı, göreceli konumu belirlemede kullanılır.", "Turuncu ilin çevresinde 9 renkli il vardır. Bunlardan güneydeki ikisi (Antalya ve Mersin) Akdeniz kıyısındadır. Cevap D.",
           {"A": "Komşu sayısı 9'dur.", "B": "Komşu sayısı 9'dur.", "C": "Güneydeki iki il de denize kıyıdır."}, sutun=["Komşu sayısı", "Kıyısı olan komşu"], cizim=cz("yakın harita", "Konya ve 9 komşusu (V17)")))

S.append(Q("Trabzon, Karadeniz kıyısında bir liman şehridir. Tarih boyunca İran'dan ve Doğu Anadolu'dan gelen ticaret yolları Trabzon'da denize ulaşmıştır. Bugün de Trabzon Limanı'ndan birçok ülkeye ürün gönderilmektedir.\n\nBu bilgilere göre,\nI. Trabzon'un kıyıda olması ticaretini olumlu etkilemiştir.\nII. Trabzon, ticaret yollarının denizle buluştuğu bir yerdedir.\nIII. Trabzon'un ticareti yalnızca kara yoluyla yapılır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "zor", "Tip3g", "öncüllü + bilgi metni", "metin", None, "c",
           "Bir ilin göreceli konumu, o ilin ekonomik etkinliklerini etkiler.", "Liman ve deniz ticareti kıyının yararını gösterir (I). Ticaret yolları Trabzon'da denize ulaşmıştır (II). Limandan ürün gönderildiği için III yanlıştır. Cevap B.",
           {"A": "II de metinden çıkar.", "C": "III metinle çelişir.", "D": "III metinle çelişir."}))

G[f"{T}_10"] = vk("V19", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Haritada Kayseri turuncu renkle gösterilmiş, dört il numaralandırılmıştır.\n\nKayseri'den batıya doğru giden bir yolcunun ulaşabileceği il ile kuzeydoğuya doğru giden bir yolcunun ulaşabileceği il aşağıdakilerin hangisinde doğru verilmiştir?",
           [["2", "1"], ["1", "2"], ["3", "4"], ["2", "4"]], "A", "orta", "Tip2a", "görselli + yön", "harita", f"gorseller/{T}_10.svg", "a",
           "Yön bulmada pusula gülü kullanılır: yukarısı kuzey, sağ doğu, sol batıdır.", "2 numaralı il Kayseri'nin solunda (batı), 1 numaralı il sağ üstünde (kuzeydoğu) kalır. Cevap A.",
           {"B": "Sütunlar yer değiştirmiştir.", "C": "3 güneyde, 4 doğudadır.", "D": "4 doğudadır, kuzeydoğuda değildir."}, sutun=["Batıya giden", "Kuzeydoğuya giden"], cizim=cz("harita", "Kayseri ve 4 işaret (V19)")))

S.append(Q("Bir firma, ürettiği ürünleri gemilerle başka ülkelere göndermek için yeni bir fabrika kuracaktır. Fabrikanın kurulacağı il için dört il değerlendirilmektedir.\n\nAşağıdakilerden hangisi bu amaca en uygun seçim ve gerekçesidir?",
           ["Kırşehir; çünkü ülkenin ortasında yer alır ve bütün denizlere aynı uzaklıktadır.",
            "Nevşehir; çünkü peribacaları gibi doğal güzellikleri vardır ve turist sayısı fazladır.",
            "Samsun; çünkü Karadeniz kıyısındadır, limanı ve demir yolu bağlantısı bulunur.",
            "Yozgat; çünkü denizden uzakta olduğu için gemilerin ulaşması daha kolaydır."], "C", "zor", "Tip3k", "uzun şıklı + karar", "metin", None, "c",
           "Bir faaliyetin yeri seçilirken illerin denizlere ve ulaşım yollarına göre konumu dikkate alınır.", "Gemiyle ürün göndermek için liman gerekir; Samsun kıyıda ve limanlıdır. Cevap C.",
           {"A": "Kırşehir'in denize kıyısı ve limanı yoktur.", "B": "Turizm, gemiyle ürün göndermeyle ilgili değildir.", "D": "Gemiler denizden uzak yere ulaşamaz."}))

G[f"{T}_12"] = vk("V21", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Haritada dört il farklı renklerle gösterilmiş ve numaralandırılmıştır.\n\nHaritaya göre,\nI. 1 numaralı il Karadeniz kıyısındadır.\nII. 3 numaralı il Akdeniz kıyısındadır.\nIII. 4 numaralı il Ege Denizi kıyısındadır.\n\nifadelerinden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "A", "kolay", "Tip4a", "görselli + öncüllü", "harita", f"gorseller/{T}_12.svg", "a",
           "İllerin hangi denize kıyısı olduğu harita üzerinde belirlenir.", "1 kuzeyde Karadeniz kıyısındadır (I). 3 batıda Ege Denizi kıyısındadır (II yanlış). 4'ün denize kıyısı yoktur (III yanlış). Cevap A.",
           {"B": "3 Ege kıyısındadır.", "C": "4'ün kıyısı yoktur.", "D": "II ve III yanlıştır."}, cizim=cz("harita", "Dört il ve denizler (V21)")))

G[f"{T}_13"] = balonlar([("Ayşe", "Kayseri, Erciyes Dağı'nın eteklerinde kurulmuştur.", dict(kiz=True, giysi=PAL[2])),
                         ("Can", "Kayseri'nin nüfusu bir milyondan fazladır.", dict(giysi=PAL[0])),
                         ("Yusuf", "Kayseri'nin kuzeyinde Yozgat, güneyinde Adana vardır.", dict(giysi=PAL[1]))])
S.append(Q("Görselde, Kayseri'yi tanıtan üç öğrencinin söyledikleri verilmiştir.\n\nBu öğrencilerden hangileri Kayseri'nin göreceli konumuyla ilgili bilgi vermiştir?",
           ["Yalnız Ayşe", "Ayşe ve Can", "Can ve Yusuf", "Ayşe ve Yusuf"], "D", "orta", "K13", "görselli + görüş", "belge", f"gorseller/{T}_13.svg", "a",
           "Bir yerin dağlara ve komşu illere göre konumu göreceli konum bilgisidir.", "Ayşe dağa göre, Yusuf komşu illere göre konumu anlatmıştır. Nüfus konum bilgisi değildir. Cevap D.",
           {"A": "Yusuf da konum bilgisi vermiştir.", "B": "Can'ın bilgisi nüfusla ilgilidir.", "C": "Can'ın bilgisi nüfusla ilgilidir."}, cizim=cz("konuşma balonları", "Üç tanıtım", "kod (svg)")))

G[f"{T}_14"] = vk("V06", "V06", bant=KROKI, bant_boy=30)
S.append(Q("Görselde Elif'in mahallesinin krokisi verilmiştir. Kırmızı işaret Elif'in evini göstermektedir. Krokide her kare bir blok kabul edilmektedir.\n\nElif evinden çıkıp önce doğuya doğru bir blok, sonra kuzeye doğru iki blok yürürse hangi yapının önüne gelir?",
           ["Hastane", "Okul", "Cami", "Market"], "B", "kolay", "Tip3i", "görselli + kroki", "kroki", f"gorseller/{T}_14.svg", "a",
           "Kroki ve yön bilgisi kullanılarak bir yerin diğer yerlere göre konumu belirlenir.", "Doğuya bir blok gidince en alt sıranın ortasına, sonra kuzeye iki blok gidince üst sıranın ortasındaki okula ulaşılır. Cevap B.",
           {"A": "Hastane, evin iki blok kuzeyindedir.", "C": "Cami sağ üst köşededir.", "D": "Market orta sıranın sağındadır."}, cizim=cz("kroki", "Mahalle krokisi (V06)")))

yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
