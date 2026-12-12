from s5_2_1_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vk("V24", "Y", bant={3: "İzmir"}, bant_kalin=True)
S.append(Q("Haritada İzmir turuncu renkle, komşu illeri ise farklı renklerle gösterilmiştir.\n\nHaritaya göre İzmir'in komşu il sayısı ve kıyısında bulunduğu deniz aşağıdakilerin hangisinde doğru verilmiştir?",
           [["3", "Ege Denizi"], ["3", "Karadeniz"], ["4", "Ege Denizi"], ["4", "Akdeniz"]], "A", "kolay", "Tip3f", "görselli + sayma", "harita", f"gorseller/{T}_01.svg", "a",
           "Komşu iller ve kıyısında bulunulan deniz, bir ilin göreceli konumunu anlatır.", "İzmir'in çevresinde üç renkli il vardır. İzmir'in batısındaki deniz Ege Denizi'dir. Cevap A.",
           {"B": "Karadeniz ülkenin kuzeyindedir.", "C": "Komşu sayısı 3'tür.", "D": "Komşu sayısı 3'tür; Akdeniz güneydedir."}, sutun=["Komşu il sayısı", "Kıyısındaki deniz"], cizim=cz("yakın harita", "İzmir ve komşuları (V24)")))

G[f"{T}_02"] = vk("V26", "Y", bant={0: "Ağrı", 1: "Ardahan", 2: "Artvin", 3: "Bayburt", 4: "Bingöl", 5: "Erzincan", 6: "Kars", 7: "Muş", 8: "Rize", 9: "Erzurum"}, bant_boy=30)
S.append(Q("Haritada Erzurum ve komşu illeri gösterilmiştir.\n\nHaritaya göre Erzurum'un komşu illerinden hangileri bir denize kıyısı olan illerdir?",
           ["Bayburt ve Erzincan", "Kars ve Ardahan", "Artvin ve Rize", "Muş ve Bingöl"], "C", "orta", "Tip4c", "görselli + harita okuma", "harita", f"gorseller/{T}_02.svg", "a",
           "Bir ilin denize kıyısı olmasa da komşularından bazıları kıyı ili olabilir.", "Haritada mavi denize değen komşular, kuzeydeki Artvin ve Rize'dir. Cevap C.",
           {"A": "Bayburt ve Erzincan iç kesimdedir.", "B": "Kars ve Ardahan'ın denize kıyısı yoktur.", "D": "Muş ve Bingöl güneydedir, kıyıları yoktur."}, cizim=cz("yakın harita", "Erzurum ve 9 komşusu (V26)")))

G[f"{T}_03"] = vk("V29", "Y", bant={0: "Ağrı", 1: "Bitlis", 2: "Hakkari", 3: "Siirt", 4: "Şırnak", 5: "Van"}, yazi=[(1250, 640, "İRAN", 40), (650, 470, "Van Gölü", 30)])
S.append(Q("Van'da yaşayan Deniz, haritaya bakarak ilini şöyle anlatmıştır:\n\nI. Van'ın doğusunda İran vardır.\nII. Van'ın kuzeyinde Ağrı vardır.\nIII. Van'ın batısında Hakkari vardır.\n\nHaritaya göre Deniz'in ifadelerinden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "orta", "Tip4a", "öncüllü + bağlam", "harita", f"gorseller/{T}_03.svg", "a",
           "Komşu ülkeler ve komşu iller, bir ilin göreceli konumunu belirlemede kullanılır.", "Van'ın doğusunda İran (I), kuzeyinde Ağrı (II) vardır. Hakkari batıda değil, güneydedir; batıda Bitlis vardır. Cevap B.",
           {"A": "II de doğrudur.", "C": "Hakkari güneydedir.", "D": "Hakkari güneydedir."}, cizim=cz("yakın harita", "Van ve komşuları, doğuda İran (V29)")))

G[f"{T}_04"] = sutun_grafik("İzmir'den bazı illere kara yolu uzaklığı", ["Manisa", "Aydın", "Balıkesir", "Denizli"], [35, 125, 175, 225], eksen="Uzaklık (km)", ymax=250, adim=25)
S.append(Q("Grafikte İzmir'den bazı illere olan yaklaşık kara yolu uzaklıkları verilmiştir. İzmir'in komşu illeri Manisa, Aydın ve Balıkesir'dir.\n\nGrafiğe ve verilen bilgiye göre aşağıdakilerden hangisi söylenebilir?",
           ["Balıkesir, İzmir'e en yakın komşu ildir.", "Aydın'a uzaklık, Manisa'ya uzaklığın dört katından fazladır.", "Grafikteki bütün illere uzaklık 100 km'den fazladır.", "Grafikte İzmir'e en uzak il, komşu olmayan ildir."], "D", "zor", "Tip5c", "grafikli", "grafik", f"gorseller/{T}_04.svg", "a",
           "İller arasındaki uzaklık da göreceli konum bilgisidir; komşu iller genellikle daha yakındır.", "En uzun sütun Denizli'dir (225 km) ve Denizli İzmir'in komşusu değildir. Cevap D.",
           {"A": "En yakın komşu Manisa'dır (35 km).", "B": "4 × 35 = 140 > 125; dört katından azdır.", "C": "Manisa'ya uzaklık 35 km'dir."}, cizim=cz("sütun grafiği", "35, 125, 175, 225", "kod (svg)")))

G[f"{T}_05"] = vk("V28", "Y", bant={0: "Çanakkale", 1: "Kırklareli", 2: "Tekirdağ", 3: "Edirne"}, bant_boy=28, yazi=[(290, 85, "BULGARİSTAN", 34), (230, 445, "YUNANİSTAN", 34)])
S.append(Q("Haritada Edirne ve çevresi gösterilmiştir.\n\nHaritaya göre Edirne'nin göreceli konumunu Kırklareli, Tekirdağ ve Çanakkale'den farklı kılan özellik aşağıdakilerden hangisidir?",
           ["Ülkenin en güneyinde yer alması", "Hiçbir komşu ilinin bulunmaması", "Hem batısında hem kuzeyinde komşu ülke bulunması", "Ülkenin doğusundaki ülkelerle sınırı olması"], "C", "orta", "Tip3j", "görselli + karşılaştırma", "harita", f"gorseller/{T}_05.svg", "a",
           "Komşu ülkelere göre konum, sınır illerinin göreceli konumunu belirler.", "Edirne'nin batısında Yunanistan, kuzeyinde Bulgaristan vardır. Haritadaki diğer illerin iki ülkeyle birden sınırı yoktur. Cevap C.",
           {"A": "Edirne ülkenin kuzeybatısındadır.", "B": "Edirne'nin üç komşu ili vardır.", "D": "Edirne ülkenin batısındadır."}, cizim=cz("yakın harita", "Edirne, komşu iller ve ülkeler (V28)")))

G[f"{T}_06"] = vk("V25", "Y", bant={0: "Burdur", 1: "Isparta", 2: "Karaman", 3: "Konya", 4: "Mersin", 5: "Muğla", 6: "Antalya"}, bant_boy=32)
S.append(Q("Haritada Antalya ve komşu illeri gösterilmiştir.\n\nHaritaya göre Antalya'nın göreceli konumuyla ilgili aşağıdakilerden hangisi <u>yanlıştır</u>?",
           ["Güneyinde Akdeniz vardır.", "Batısında Muğla vardır.", "Kuzeyinde Isparta vardır.", "Doğusunda Burdur vardır."], "D", "orta", "Tip3e", "görselli + olumsuz", "harita", f"gorseller/{T}_06.svg", "a",
           "Komşu illerin yönleri pusula gülüne göre belirlenir.", "Burdur, Antalya'nın doğusunda değil kuzeybatısındadır. Antalya'nın doğusunda Mersin vardır. Cevap D.",
           {"A": "Güneyde deniz vardır; doğrudur.", "B": "Muğla batıdadır; doğrudur.", "C": "Isparta kuzeydedir; doğrudur."}, kok_tipi="olumsuz", cizim=cz("yakın harita", "Antalya ve 6 komşusu (V25)")))

G[f"{T}_07"] = kavram("Sinop'un göreceli konumu", [("Kuzeyinde", "Karadeniz"), ("Doğusunda", "Samsun"), ("Batısında", "Kastamonu"), ("Ayrıca", "?")])
S.append(Q("Görselde, Sinop'un göreceli konumunu anlatan bir kavram haritası verilmiştir. Haritadaki son kutuya Sinop'un göreceli konumuyla ilgili bir bilgi daha yazılacaktır.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılabilir?",
           ["Ülkenin en kuzey ucu bu ildedir.", "İlde balıkçılık yaygındır.", "İlde tarihî bir cezaevi vardır.", "İlin nüfusu azdır."], "A", "kolay", "Tip3c", "görselli + tamamlama", "şema", f"gorseller/{T}_07.svg", "c",
           "Göreceli konum; denizlere, komşu illere ve ülke içindeki yere göre anlatılır.", "Sinop'ta Türkiye'nin en kuzey noktası bulunur; bu, ülkeye göre konum bilgisidir. Diğerleri ekonomi, tarih ve nüfusla ilgilidir. Cevap A.",
           {"B": "Balıkçılık ekonomik faaliyettir.", "C": "Cezaevi tarihî bir yapıdır.", "D": "Nüfus konum bilgisi değildir."}, cizim=cz("kavram haritası", "Sinop ve 4 dal", "kod (svg)")))

G[f"{T}_08"] = vk("V27", "Y", bant={0: "Adana", 1: "Antalya", 2: "Karaman", 3: "Konya", 4: "Niğde", 5: "Mersin"}, bant_boy=32)
S.append(Q("Mersin'de yaşayan Ece, haritaya bakarak ilinin göreceli konumunu bir paragrafla özetlemek istemektedir.\n\nHaritaya göre Ece'nin yazdığı paragraf aşağıdakilerden hangisi olmalıdır?",
           ["Mersin, Karadeniz kıyısında yer alır; batısında Antalya, doğusunda ise Adana bulunur.",
            "Mersin, Akdeniz kıyısında yer alır; batısında Antalya, doğusunda ise Adana bulunur.",
            "Mersin'in denize kıyısı yoktur; kuzeyinde Konya, doğusunda ise Adana bulunur.",
            "Mersin, Akdeniz kıyısında yer alır; batısında Adana, doğusunda ise Antalya bulunur."], "B", "zor", "Tip3k", "uzun şıklı + görselli", "harita", f"gorseller/{T}_08.svg", "c",
           "Göreceli konum özetlenirken denizler ve komşu iller doğru yönleriyle yazılmalıdır.", "Mersin güneyde Akdeniz kıyısındadır; batısında Antalya, doğusunda Adana vardır. Cevap B.",
           {"A": "Mersin Karadeniz'e değil Akdeniz'e kıyıdır.", "C": "Mersin'in denize kıyısı vardır.", "D": "Adana ile Antalya'nın yönleri ters yazılmıştır."}, cizim=cz("yakın harita", "Mersin ve komşuları (V27)")))

G[f"{T}_09"] = balonlar([("Ayşe", "İlimin batısında Ege Denizi, kuzeyinde Balıkesir vardır.", dict(kiz=True, giysi=PAL[2])),
                         ("Can", "İlimin kuzeyinde Karadeniz, doğusunda Rize, batısında Giresun vardır.", dict(giysi=PAL[0])),
                         ("Yusuf", "İlimin doğusunda İran, kuzeyinde ise Ağrı vardır.", dict(giysi=PAL[1], gozluk=True))])
S.append(Q("Görselde, üç öğrencinin yaşadıkları ilin göreceli konumunu anlattıkları konuşmalar verilmiştir.\n\nBuna göre Ayşe, Can ve Yusuf'un yaşadığı iller sırasıyla aşağıdakilerin hangisinde doğru verilmiştir?",
           ["İzmir, Trabzon, Van", "Balıkesir, Rize, Van", "İzmir, Giresun, Ağrı", "Manisa, Trabzon, Hakkari"], "A", "orta", "Tip2a", "görselli + bağlam", "konuşma", f"gorseller/{T}_09.svg", "a",
           "Bir ilin göreceli konumu bilinirse o il haritada bulunabilir.", "Batısı Ege, kuzeyi Balıkesir olan il İzmir'dir. Rize ile Giresun arasındaki kıyı ili Trabzon'dur. Doğusu İran, kuzeyi Ağrı olan il Van'dır. Cevap A.",
           {"B": "Balıkesir ve Rize, anlatılan illerin komşularıdır.", "C": "Giresun ve Ağrı, anlatılan illerin komşularıdır.", "D": "Manisa'nın kıyısı yoktur; Hakkari'nin kuzeyinde Van vardır."}, cizim=cz("konuşma balonları", "3 öğrenci", "kod (svg)")))

G[f"{T}_10"] = vk("V31", isaret={0: "3", 1: "1", 2: "4", 3: "2"})
S.append(Q("Haritada Erzurum turuncu renkle gösterilmiş, dört il numaralandırılmıştır.\n\nNumaralı illerden Erzurum'un güneybatısında kalan il ile kuzeybatısında kalan il aşağıdakilerin hangisinde doğru verilmiştir?",
           [["1", "2"], ["1", "4"], ["2", "3"], ["2", "4"]], "B", "orta", "Tip4b", "görselli + yön", "harita", f"gorseller/{T}_10.svg", "a",
           "Ara yönler, iki ana yön arasında kalan yönlerdir.", "1 numaralı il Erzurum'un sol altında (güneybatı), 4 numaralı il sol üstündedir (kuzeybatı). Cevap B.",
           {"A": "2 güneydoğudadır.", "C": "2 güneydoğuda, 3 batıdadır.", "D": "2 güneydoğudadır."}, sutun=["Güneybatısında", "Kuzeybatısında"], cizim=cz("harita", "Erzurum ve 4 işaret (V31)")))

G[f"{T}_11"] = tablo_svg(["İl", "Kıyısındaki deniz", "Sınır komşusu ülke"], [["Edirne", "Ege Denizi", "Yunanistan, Bulgaristan"], ["Van", "Yok", "İran"], ["Trabzon", "Karadeniz", "Yok"], ["Hatay", "Akdeniz", "Suriye"]],
                         genis=[220, 330, 450], ust="Bazı illerin göreceli konum özellikleri")
S.append(Q("Tabloda bazı illerin kıyısında bulunduğu deniz ve sınır komşusu olan ülkeler verilmiştir.\n\nTabloya göre hem bir denize kıyısı hem de sınır komşusu bir ülkesi olan iller aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["Edirne ve Van", "Edirne ve Hatay", "Trabzon ve Hatay", "Van ve Trabzon"], "B", "orta", "Tip5b", "tablolu", "tablo", f"gorseller/{T}_11.svg", "a",
           "Tablolar, illerin göreceli konum özelliklerini karşılaştırmayı kolaylaştırır.", "Edirne'nin hem denizi hem komşu ülkeleri vardır. Hatay'ın da Akdeniz kıyısı ve Suriye sınırı vardır. Cevap B.",
           {"A": "Van'ın denize kıyısı yoktur.", "C": "Trabzon'un komşu ülkesi yoktur.", "D": "Van'ın denizi, Trabzon'un komşu ülkesi yoktur."}, cizim=cz("tablo", "4 il × deniz ve komşu ülke", "kod (svg)")))

G[f"{T}_12"] = akis([("1", "İlini haritada bul"), ("2", "?"), ("3", "Yönleri belirle"), ("4", "Paragrafla özetle")])
S.append(Q("Görselde, Kerem'in ilinin göreceli konumunu anlatan bir sunum hazırlarken izlediği adımlar verilmiştir. 2. adım silinmiştir.\n\nKerem'in 2. adımda yaptığı iş aşağıdakilerden hangisi olabilir?",
           ["İlinin nüfusunu araştırmak", "İlinin yöresel yemeklerini listelemek", "İlinde yetişen ünlü kişileri yazmak", "İlinin çevresindeki illeri ve denizleri işaretlemek"], "D", "kolay", "Tip3h", "görselli + sıralama", "şema", f"gorseller/{T}_12.svg", "b",
           "Göreceli konum, bir yerin çevresindeki yerlere göre durumudur.", "Yönleri belirlemeden önce çevredeki iller ve denizler işaretlenmelidir. Diğer işler konumla ilgili değildir. Cevap D.",
           {"A": "Nüfus konum bilgisi değildir.", "B": "Yemekler konum bilgisi değildir.", "C": "Ünlü kişiler konum bilgisi değildir."}, cizim=cz("akış şeması", "4 adım, 2. boş", "kod (svg)")))

G[f"{T}_13"] = vk("V30", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Haritada Antalya turuncu renkle gösterilmiş, dört il numaralandırılmıştır. Antalya, Akdeniz kıyısında yer alır.\n\nHaritaya göre numaralı illerden hangisinin denize kıyısı yoktur?",
           ["1", "2", "3", "4"], "C", "kolay", "Tip4d", "görselli", "harita", f"gorseller/{T}_13.svg", "a",
           "Haritada denize değen iller kıyı illeridir.", "1 ve 4 batıda denize, 2 kuzeyde Karadeniz'e değer. 3 numaralı il doğudadır ve hiçbir denize değmez. Cevap C.",
           {"A": "1 deniz kıyısındadır.", "B": "2 Karadeniz kıyısındadır.", "D": "4 Ege Denizi kıyısındadır."}, cizim=cz("harita", "Antalya ve 4 işaret (V30)")))

G[f"{T}_14"] = karsilastir(("Göreceli konum bilgisi", ["Kuzeyinde Karadeniz vardır.", "Doğusunda Ordu vardır.", "Kızılırmak'ın denize döküldüğü yere yakındır."]),
                           ("Diğer bilgiler", ["Pidesi çok ünlüdür.", "Kışları ılık geçer.", "Güneyinde Amasya vardır."]))
S.append(Q("Görselde Melek'in Samsun ile ilgili bilgileri iki gruba ayırdığı tablo verilmiştir. Öğretmeni, bir bilginin yanlış gruba yazıldığını söylemiştir.\n\nYanlış gruba yazılan bilgi aşağıdakilerden hangisidir?",
           ["Güneyinde Amasya vardır.", "Kışları ılık geçer.", "Doğusunda Ordu vardır.", "Pidesi çok ünlüdür."], "A", "orta", "Tip3d", "görselli + düzeltme", "tablo", f"gorseller/{T}_14.svg", "c",
           "Komşu iller ve denizler göreceli konum bilgisidir; iklim ve yemekler değildir.", "Güneyinde Amasya'nın bulunması komşu ile göre konumdur; sol gruba yazılmalıdır. Cevap A.",
           {"B": "İklim konum bilgisi değildir; doğru gruptadır.", "C": "Komşu il bilgisidir; doğru gruptadır.", "D": "Yemek konum bilgisi değildir; doğru gruptadır."}, cizim=cz("karşılaştırma", "İki grup, 6 bilgi", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
