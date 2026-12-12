from s5_2_1_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = vg("SB.5.2.1_V07", bant={0: "Öğretmen", 1: "Ece", 2: "Kerem", 3: "Zeynep"})
S.append(Q("Görselde, doğa gezisindeki öğrenciler verilmiştir. Ece, pusulayla kuzey yönünü bulmuş ve yüzünü kuzeye dönerek durmuştur.\n\nBu durumda Ece'nin sağ kolu hangi yönü gösterir?",
           ["Batı", "Doğu", "Güney", "Kuzeydoğu"], "B", "kolay", "Tip4d", "görselli + yön", "resim", f"gorseller/{T}_01.svg", "a",
           "Kuzeye dönen kişinin sağı doğu, solu batı, arkası güneydir.", "Yüzü kuzeye dönük olan Ece'nin sağ kolu doğuyu gösterir. Cevap B.",
           {"A": "Batı sol koldur.", "C": "Güney arkada kalır.", "D": "Kuzeydoğu ara yöndür, sağ kol tam doğuyu gösterir."}, cizim=cz("sahne", "Pusulalı öğrenciler (V07)")))

G[f"{T}_02"] = vk("V21", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Haritada dört il farklı renklerle gösterilmiş ve numaralandırılmıştır.\n\nGöreceli konumu \"Batısında Ege Denizi bulunur.\" cümlesiyle anlatılabilecek il hangi numarayla gösterilmiştir?",
           ["1", "2", "3", "4"], "C", "kolay", "Tip3f", "görselli", "harita", f"gorseller/{T}_02.svg", "a",
           "Ege Denizi Türkiye'nin batısındadır; bu denize kıyısı olan illerin batısında deniz bulunur.", "3 numaralı il ülkenin batı kıyısındadır; batısında Ege Denizi vardır. Cevap C.",
           {"A": "1 Karadeniz kıyısındadır.", "B": "2 Akdeniz kıyısındadır.", "D": "4'ün denize kıyısı yoktur."}, cizim=cz("harita", "Dört il ve denizler (V21)")))

S.append(Q("Konya'nın komşuları Afyonkarahisar, Aksaray, Ankara, Antalya, Eskişehir, Isparta, Karaman, Mersin ve Niğde'dir. Kayseri'nin komşuları ise Adana, Kahramanmaraş, Nevşehir, Niğde, Sivas ve Yozgat'tır.\n\nBuna göre aşağıdaki illerden hangisi hem Konya'nın hem de Kayseri'nin komşusudur?",
           ["Aksaray", "Sivas", "Niğde", "Karaman"], "C", "orta", "Tip3g", "bağlam + ortak özellik", "metin", None, "a",
           "Komşu iller listelenerek iki ilin ortak komşusu bulunabilir.", "Niğde her iki listede de yer alır. Aksaray ve Karaman yalnız Konya'nın, Sivas yalnız Kayseri'nin komşusudur. Cevap C.",
           {"A": "Aksaray yalnız Konya'nın komşusudur.", "B": "Sivas yalnız Kayseri'nin komşusudur.", "D": "Karaman yalnız Konya'nın komşusudur."}))

G[f"{T}_04"] = sutun_grafik("Bazı illerin sınır komşusu olan ülke sayısı", ["Iğdır", "Edirne", "Hatay", "Van", "Konya"], [3, 2, 1, 1, 0], eksen="Ülke sayısı", ymax=4, adim=1)
S.append(Q("Grafikte bazı illerin sınır komşusu olan ülke sayıları verilmiştir.\n\nGrafiğe göre,\nI. Grafikteki bütün iller başka bir ülkeyle sınır komşusudur.\nII. Iğdır'ın sınır komşusu olan ülke sayısı Edirne'ninkinden fazladır.\nIII. Hatay ile Van'ın sınır komşusu olan ülke sayıları eşittir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "Yalnız II", "I ve III", "II ve III"], "D", "orta", "Tip5a", "öncüllü + grafikli", "grafik", f"gorseller/{T}_04.svg", "a",
           "Komşu ülkeler, sınır illerinin göreceli konumunu belirleyen özelliklerdendir.", "Konya'nın sınır komşusu ülkesi yoktur (I yanlış). 3 > 2 (II). Hatay ve Van birer ülkeyle sınırdır (III). Cevap D.",
           {"A": "Konya'nın değeri 0'dır.", "B": "III de doğrudur.", "C": "I yanlıştır."}, cizim=cz("sütun grafiği", "3, 2, 1, 1, 0", "kod (svg)")))

G[f"{T}_05"] = vk("V25", "Y", bant={5: "1", 0: "2", 3: "3", 4: "4", 6: "Antalya"}, bant_kalin=True)
S.append(Q("Haritada Antalya ve komşu illeri gösterilmiş, dört komşu il numaralandırılmıştır. Bir öğrenci, bir ili şu ipuçlarıyla anlatmıştır:\n\n• Antalya'nın komşusuyum.\n• Benim de denize kıyım var.\n• Antalya'nın doğusundayım.\n\nÖğrencinin anlattığı il hangi numarayla gösterilmiştir?",
           ["1", "2", "3", "4"], "D", "orta", "Tip2b", "görselli + ipucu", "harita", f"gorseller/{T}_05.svg", "a",
           "Birden çok göreceli konum bilgisi birlikte kullanılarak bir il bulunabilir.", "Denize kıyısı olan komşular 1 ve 4'tür. Bunlardan Antalya'nın doğusunda kalan 4'tür. Cevap D.",
           {"A": "1 kıyı ilidir ama batıdadır.", "B": "2'nin denize kıyısı yoktur.", "C": "3'ün denize kıyısı yoktur."}, cizim=cz("yakın harita", "Antalya ve komşuları (V25)")))

S.append(Q("Sınıfta Kayseri'nin göreceli konumu konuşulurken Zehra \"Kayseri, Ankara'nın güneydoğusundadır.\" demiştir. Emir ise \"Kayseri, Adana'nın kuzeyindedir.\" demiştir. Öğretmen, iki öğrencinin de doğru söylediğini belirtmiştir.\n\nBu durumdan aşağıdaki sonuçlardan hangisine ulaşılabilir?",
           ["Bir yerin göreceli konumu, hangi yere göre anlatıldığına bağlı olarak değişir.", "Kayseri'nin haritadaki yeri yıllar içinde değişmiştir.", "Yönler, her ilde farklı adlarla söylenir.", "Kayseri'nin hiçbir komşu ili yoktur."], "A", "orta", "Tip3b", "bağlam + çıkarım", "metin", None, "c",
           "Göreceli konum, bir yerin başka yerlere göre durumudur; karşılaştırılan yer değişince anlatım da değişir.", "Kayseri yerinden oynamamıştır; Ankara'ya göre güneydoğuda, Adana'ya göre kuzeydedir. Anlatım, karşılaştırılan yere göre değişir. Cevap A.",
           {"B": "İllerin yeri değişmez.", "C": "Yönlerin adları her yerde aynıdır.", "D": "Adana Kayseri'nin komşusudur."}))

G[f"{T}_07"] = vg("SB.5.2.1_V22", bant={0: "Hızlı tren", 1: "Porsuk Çayı", 2: "Havalimanı", 3: "Üniversiteler", 4: "Dağlar"}, zemin={4})
S.append(Q("Görselde Arda'nın Eskişehir'in göreceli konumunu tanıtmak için hazırladığı kart verilmiştir. Öğretmeni, kartta Eskişehir'in çevresindeki illere göre konumunu gösteren bilginin eksik olduğunu söylemiştir.\n\nArda'nın kartına eklemesi gereken bilgi aşağıdakilerden hangisidir?",
           ["Eskişehir'den geçen hızlı tren hattı", "Eskişehir'deki havalimanı", "Eskişehir'in içinden geçen akarsu", "Eskişehir'in komşu illeri ve bu illerin yönleri"], "D", "orta", "Tip3c", "görselli + tamamlama", "şema", f"gorseller/{T}_07.svg", "c",
           "Bir ilin göreceli konumu anlatılırken komşu illeri ve yönleri de belirtilir.", "Kartta tren, akarsu, havalimanı, üniversite ve dağlar vardır; komşu iller yoktur. Cevap D.",
           {"A": "Hızlı tren kartta vardır.", "B": "Havalimanı kartta vardır.", "C": "Porsuk Çayı kartta vardır."}, cizim=cz("konum kartı", "Eskişehir kartı (V22)")))

S.append(Q("Aşağıdakilerden hangisi, bir ilin göreceli konumunun o ilde yaşayan insanların hayatını etkilediğine örnektir?",
           ["Edirne'de yaşayan Can'ın ailesi, evlerinin bahçesinde domates, biber ve fasulye yetiştirmektedir.",
            "Edirne, Bulgaristan ve Yunanistan'a sınır olduğu için sınır kapılarında ticaret ve yolculuk canlıdır.",
            "Edirne'de yaşayan Elif, kardeşleriyle birlikte her hafta sonu ilçe kütüphanesine gitmeyi çok sever.",
            "Edirne'de yaşayan Ali'nin dedesi, gençliğinde uzun yıllar öğretmenlik yapmış ve emekli olmuştur."], "B", "zor", "Tip3j", "uzun şıklı", "metin", None, "c",
           "Komşu ülkelere yakınlık gibi göreceli konum özellikleri; ticaret, ulaşım ve geçim kaynaklarını etkiler.", "B'de Edirne'nin iki ülkeye sınır olması, ticaret ve yolculuğu etkilemiştir. Diğerleri kişisel tercihler ve aile bilgileridir. Cevap B.",
           {"A": "Bahçe işleri konumla ilişkilendirilmemiştir.", "C": "Kütüphaneye gitmek kişisel bir tercihtir.", "D": "Meslek bilgisi konumla ilgili değildir."}))

G[f"{T}_09"] = vk("V06", "V06", bant=KROKI, bant_boy=30)
S.append(Q("Görselde Elif'in mahallesinin krokisi verilmiştir. Kırmızı işaret Elif'in evini göstermektedir. Elif, evinin yerini yeni taşınan arkadaşına kısaca tarif edecektir.\n\nKrokiye göre Elif'in yapacağı doğru tarif aşağıdakilerden hangisidir?",
           ["Evimin kuzeyinde orman, doğusunda kütüphane vardır.", "Evimin kuzeyinde market, doğusunda itfaiye vardır.", "Evimin güneyinde orman, batısında kütüphane vardır.", "Evimin kuzeyinde hastane, doğusunda okul vardır."], "A", "orta", "Tip3i", "görselli + kroki", "kroki", f"gorseller/{T}_09.svg", "c",
           "Bir yerin tarifi, çevresindeki yerlere göre yapılır.", "Elif'in evi sol alt köşededir. Hemen kuzeyinde orman, hemen doğusunda kütüphane vardır. Cevap A.",
           {"B": "Market ve itfaiye sağ taraftadır.", "C": "Orman kuzeyde, kütüphane doğudadır.", "D": "Hastane ve okul uzaktadır."}, cizim=cz("kroki", "Mahalle krokisi (V06)")))

G[f"{T}_10"] = vk("V18", "Y", bant={0: "Bayburt", 1: "Giresun", 2: "Gümüşhane", 3: "Rize", 4: "Trabzon"}, bant_boy=27)
S.append(Q("Haritada Trabzon ve komşu illeri gösterilmiştir.\n\nHaritaya göre aşağıdaki illerden hangisi Trabzon'un komşusu <u>değildir</u>?",
           ["Rize", "Giresun", "Gümüşhane", "Artvin"], "D", "kolay", "Tip3a", "görselli + olumsuz", "harita", f"gorseller/{T}_10.svg", "a",
           "Bir ilin komşuları, o ille ortak sınırı olan illerdir.", "Rize, Giresun ve Gümüşhane Trabzon'la sınırdır. Artvin haritada Trabzon'a değmez; Rize'nin doğusundadır. Cevap D.",
           {"A": "Rize doğuda sınırdır.", "B": "Giresun batıda sınırdır.", "C": "Gümüşhane güneyde sınırdır."}, kok_tipi="olumsuz", cizim=cz("yakın harita", "Trabzon ve komşuları (V18)")))

G[f"{T}_11"] = vg("SB.5.2.1_V09", isaret={0: "1", 1: "2", 2: "3"})
S.append(Q("Görselin üst kısmında üç ilin şekli numaralandırılmış, alt kısmındaki haritada bu illerin yerleri aynı renklerle gösterilmiştir. Selin ilini şöyle anlatmıştır: \"İlimin denize kıyısı yoktur. Kuzeyinde Artvin ve Rize vardır.\"\n\nSelin'in yaşadığı ilin numarası ve adı aşağıdakilerin hangisinde doğru verilmiştir?",
           [["1", "Trabzon"], ["2", "Erzurum"], ["2", "Trabzon"], ["3", "Antalya"]], "B", "orta", "Tip2c", "görselli + bağlam", "harita", f"gorseller/{T}_11.svg", "a",
           "İlin denizlere ve komşu illere göre konumu, ili tanımamızı sağlar.", "Denize kıyısı olmayan il sarı renkli 2 numaralı ildir; kuzeyinde Artvin ve Rize bulunan bu il Erzurum'dur. Cevap B.",
           {"A": "1 numaralı il kıyı ilidir.", "C": "Trabzon kıyı ilidir ve 1 numaralıdır.", "D": "3 numaralı il Akdeniz kıyısındadır."}, sutun=["Numara", "İl"], cizim=cz("harita", "Üç il ve yerleri (V09)")))

G[f"{T}_12"] = daire_grafik("Sınıfın yazdığı göreceli konum cümleleri", ["Denizlere göre: 8 cümle", "Komşu illere göre: 7 cümle", "Yer şekillerine göre: 3 cümle", "Ulaşıma göre: 2 cümle"], [8, 7, 3, 2])
S.append(Q("Bir sınıftaki öğrenciler, yaşadıkları ilin göreceli konumunu anlatan cümleler yazmıştır. Grafikte bu cümlelerin türlerine göre dağılımı verilmiştir.\n\nGrafiğe göre en çok yazılan iki türdeki cümle sayısı, diğer iki türdeki cümle sayısının kaç katıdır?",
           ["2", "3", "4", "5"], "B", "zor", "Tip5c", "grafikli", "grafik", f"gorseller/{T}_12.svg", "a",
           "Göreceli konum denizlere, komşu illere, yer şekillerine ve ulaşım yollarına göre anlatılabilir.", "En çok yazılanlar 8 + 7 = 15, diğerleri 3 + 2 = 5 cümledir. 15 ÷ 5 = 3. Cevap B.",
           {"A": "15, 5'in iki katı değildir.", "C": "15, 5'in dört katı değildir.", "D": "15, 5'in beş katı değildir."}, cizim=cz("daire grafiği", "8, 7, 3, 2", "kod (svg)")))

G[f"{T}_13"] = vk("V24", "Y", bant={0: "Aydın", 1: "Balıkesir", 2: "Manisa", 3: "İzmir"}, bant_kalin=True)
S.append(Q("Haritada İzmir ve komşu illeri gösterilmiştir. İzmir'den yola çıkan bir kamyon, İzmir'in doğusundaki komşu ile gidecektir.\n\nKamyonun İzmir'den sonra ulaşacağı il aşağıdakilerden hangisidir?",
           ["Balıkesir", "Aydın", "Manisa", "Muğla"], "C", "kolay", "Tip4c", "görselli + güzergâh", "harita", f"gorseller/{T}_13.svg", "a",
           "Güzergâhlar, illerin birbirine göre konumu kullanılarak belirlenir.", "Haritada İzmir'in doğusundaki komşu il Manisa'dır. Cevap C.",
           {"A": "Balıkesir kuzeydedir.", "B": "Aydın güneydedir.", "D": "Muğla İzmir'in komşusu değildir."}, cizim=cz("yakın harita", "İzmir ve komşuları (V24)")))

G[f"{T}_14"] = vk("V15", "Y", bant={0: "Amasya", 1: "Çorum", 2: "Ordu", 3: "Sinop", 4: "Tokat", 5: "Samsun"}, bant_boy=32)
S.append(Q("Haritada Samsun ve komşu illeri gösterilmiştir.\n\nSamsun'dan Tokat'a gitmek isteyen bir yolcu, Samsun'a göre hangi yönde yolculuk yapar?",
           ["Güneydoğu", "Kuzeybatı", "Batı", "Kuzey"], "A", "kolay", "Tip3e", "görselli + yön", "harita", f"gorseller/{T}_14.svg", "a",
           "Bir ile göre başka bir ilin yönü pusula gülü yardımıyla belirlenir.", "Tokat, Samsun'un sağ alt tarafındadır; yani güneydoğusundadır. Cevap A.",
           {"B": "Kuzeybatıda deniz ve Sinop vardır.", "C": "Batıda Sinop vardır.", "D": "Kuzeyde Karadeniz vardır."}, cizim=cz("yakın harita", "Samsun ve komşuları (V15)")))

yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
