from s6_2_1_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = vv("V01", isaret=N11)
S.append(Q("Dünya haritasında kıtalar ve okyanuslar numaralandırılmıştır. Bazı okyanuslar haritada birden fazla yerde numaralandırılmıştır.\n\nAynı okyanusu gösteren iki numara aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["7 ve 10", "7 ve 8", "9 ve 10", "8 ve 9"], "A", "orta", "Tip2b", "görselli + kodlama", "harita", f"gorseller/{T}_01.svg", "a",
           "Pasifik (Büyük) Okyanusu Amerika kıtalarının batısından Asya ve Okyanusya'nın doğusuna kadar uzanır.", "7 numara Kuzey Amerika'nın, 10 numara Güney Amerika'nın batısındadır; ikisi de Pasifik Okyanusu'dur. Cevap A.",
           {"B": "8 numara Atlas Okyanusu'dur.", "C": "9 numara Hint Okyanusu'dur.", "D": "Atlas ve Hint farklı okyanuslardır."}, cizim=cz("harita", "Dünya haritası (V01)")))

G[f"{T}_02"] = vv("V03", bant={0: "Ekvator", 1: "?", 2: ""})
S.append(Q("Görseldeki kürede Türkiye turuncu renkle gösterilmiştir. Kırmızı çizgi Ekvator'dur. Üstteki okla gösterilen mavi çizginin adı soru işaretiyle bırakılmıştır.\n\nMavi çizginin adı ve Türkiye'nin bu çizgiye göre konumu aşağıdakilerin hangisinde doğru verilmiştir?",
           ["Başlangıç meridyeni · Türkiye bu çizginin doğusundadır.", "Başlangıç meridyeni · Türkiye bu çizginin batısındadır.", "Ekvator · Türkiye bu çizginin güneyindedir.", "Yengeç Dönencesi · Türkiye bu çizginin kuzeyindedir."], "A", "kolay", "Tip4b", "görselli + yorum", "küre", f"gorseller/{T}_02.svg", "a",
           "Başlangıç meridyeni Dünya'yı doğu ve batı yarım kürelere ayırır.", "Kutuplardan geçen mavi çizgi Başlangıç meridyenidir. Türkiye bu çizginin sağında, yani doğusundadır. Cevap A.",
           {"B": "Türkiye çizginin sağında, yani doğusundadır.", "C": "Ekvator kırmızı çizgidir; Türkiye onun kuzeyindedir.", "D": "Yengeç Dönencesi bir paraleldir; mavi çizgi ise kutupları birleştiren bir meridyendir."}, cizim=cz("küre", "Başlangıç meridyeni (V03)")))

G[f"{T}_03"] = vv("V07", isaret={i: str(i + 1) for i in range(6)}, bant={i: "" for i in range(6)})
S.append(Q("Görseldeki kartlarda Antarktika dışındaki altı kıtanın biçimi numaralarla verilmiştir.\n\nTürkiye'nin güneyinde, Akdeniz'in karşı kıyısında yer alan kıta hangi kartta gösterilmiştir?",
           ["2", "1", "4", "5"], "A", "kolay", "Tip4c", "görselli + tanıma", "harita", f"gorseller/{T}_03.svg", "a",
           "Türkiye'nin güneyinde Akdeniz'in karşısında Afrika kıtası vardır.", "2. kart Afrika kıtasıdır; Akdeniz'in güneyinde, Türkiye'nin güneyinde yer alır. Cevap A.",
           {"B": "1. kart Asya'dır; Türkiye'nin doğusundadır.", "C": "4. kart Güney Amerika'dır; Atlas'ın batısındadır.", "D": "5. kart Avrupa'dır; Türkiye'nin batısındadır."}, cizim=cz("kartlar", "Kıta biçimleri (V07)")))

G[f"{T}_04"] = vv("V09", isaret={i: str(i + 1) for i in range(6)}, bant={0: ""})
S.append(Q("Bir öğrenci, Türkiye'nin \"üç tarafı denizlerle çevrilidir\" özelliğini görseldeki haritada göstermek istemektedir. Haritada denizler ve boğazlar numaralandırılmıştır.\n\nÖğrenci bu özelliği göstermek için hangi numaralı yerleri boyamalıdır?",
           ["1, 2 ve 3", "1, 4 ve 5", "2, 3 ve 6", "3, 4 ve 6"], "A", "orta", "Tip3e", "görselli + görselleştirme", "harita", f"gorseller/{T}_04.svg", "b",
           "Türkiye'nin kuzeyinde Karadeniz, güneyinde Akdeniz, batısında Ege Denizi vardır.", "1 Karadeniz (kuzey), 2 Akdeniz (güney), 3 Ege Denizi (batı) Türkiye'yi üç taraftan çevreler. Cevap A.",
           {"B": "4 Marmara, 5 Çanakkale Boğazı'dır; iç denizdir ve boğazdır.", "C": "6 İstanbul Boğazı'dır; Karadeniz eksiktir.", "D": "Karadeniz ve Akdeniz eksiktir."}, cizim=cz("harita", "Denizler (V09)")))

G[f"{T}_05"] = tablo_svg(["Uç nokta", "Bulunduğu yer", "Yaklaşık değer"], [["En kuzey", "Sinop", "42° kuzey paraleli"], ["En güney", "Hatay", "36° kuzey paraleli"], ["En batı", "Gökçeada", "26° doğu meridyeni"], ["En doğu", "Iğdır", "45° doğu meridyeni"]], genis=[260, 300, 440], ust="Türkiye'nin uç noktaları")
S.append(Q("Görseldeki tabloda Türkiye'nin uç noktalarının yaklaşık paralel ve meridyen değerleri verilmiştir.\n\nTabloya göre Türkiye'nin en kuzeyi ile en güneyi arasındaki paralel farkı ve en doğusu ile en batısı arasındaki meridyen farkı kaç derecedir?",
           ["6° · 19°", "6° · 26°", "7° · 20°", "19° · 6°"], "A", "orta", "Tip5c", "tablolu + işlem", "tablo", f"gorseller/{T}_05.svg", "a",
           "Uç noktaların değerleri farkı Türkiye'nin kuzey-güney ve doğu-batı yönündeki genişliğini gösterir.", "42° − 36° = 6°; 45° − 26° = 19°. Cevap A.",
           {"B": "Meridyen farkı 45 − 26 = 19'dur.", "C": "Uç değerler arasındaki farklar 6 ve 19'dur.", "D": "Değerler yer değiştirmiştir."}, cizim=cz("tablo", "Uç nokta değerleri", "kod (svg)")))

G[f"{T}_06"] = karsilastir(("Türkiye", ["Kuzey ve doğu yarım kürede", "Asya ile Avrupa arasında", "Üç tarafı denizlerle çevrili"]), ("Avustralya", ["Güney ve doğu yarım kürede", "Hint ve Pasifik okyanusları arasında", "Dört tarafı denizlerle çevrili"]))
S.append(Q("Görselde Türkiye ile Avustralya'nın konum özellikleri karşılaştırılmıştır.\n\nBu karşılaştırmayı en iyi özetleyen cümle aşağıdakilerden hangisidir?",
           ["İki ülke de doğu yarım kürededir; ancak Türkiye kuzey, Avustralya güney yarım kürededir.", "İki ülke de güney yarım kürededir ve okyanuslar arasında yer alır.", "İki ülke de Asya ile Avrupa arasında bulunur ve üç tarafı denizlerle çevrilidir.", "Türkiye batı yarım kürede, Avustralya doğu yarım kürede yer almaktadır."], "A", "orta", "Tip3d", "görselli + karşılaştırma", "kart", f"gorseller/{T}_06.svg", "c",
           "Konum özellikleri karşılaştırılarak benzerlik ve farklar özetlenebilir.", "İki ülkenin de doğu yarım kürede olduğu ortak noktadır; Türkiye kuzey, Avustralya güney yarım kürededir. Cevap A.",
           {"B": "Türkiye kuzey yarım kürededir.", "C": "Avustralya Asya ile Avrupa arasında değildir.", "D": "Türkiye doğu yarım kürededir."}, cizim=cz("karşılaştırma", "Türkiye-Avustralya", "kod (svg)")))

S.append(Q("Aşağıda bazı ülkeler verilmiştir:\n\nI. Gürcistan\nII. Ukrayna\nIII. İran\n\nBu ülkelerden hangileri Türkiye'nin kara komşusudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "kolay", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Türkiye'nin kara komşuları Yunanistan, Bulgaristan, Gürcistan, Ermenistan, Azerbaycan (Nahçıvan), İran, Irak ve Suriye'dir.", "Gürcistan kuzeydoğu, İran doğu komşumuzdur. Ukrayna ile aramızda Karadeniz vardır; kara sınırımız yoktur. Cevap C.",
           {"A": "İran da kara komşumuzdur.", "B": "Ukrayna ile kara sınırı yoktur.", "D": "Ukrayna ile kara sınırı yoktur."}))

S.append(Q("Mutlak konum, bir yerin paralel ve meridyenlere göre konumudur.\n\nAşağıdakilerden hangisi Türkiye'nin mutlak konumuyla ilgili bir özellik DEĞİLDİR?",
           ["Asya ile Avrupa kıtaları arasında yer alması", "Kuzey yarım kürede bulunması", "36°–42° kuzey paralelleri arasında yer alması", "Doğu yarım kürede bulunması"], "A", "orta", "Tip3a", "olumsuz + konum", "metin", None, "a",
           "Mutlak konum paralel-meridyen sistemine göre, göreceli konum çevreye göre belirtilir.", "Asya ile Avrupa arasında olmak çevredeki kıtalara göre anlatılan göreceli konumdur. Diğerleri Ekvator, Başlangıç meridyeni ve paralellere göre verilen mutlak konum özellikleridir. Cevap A.",
           {"B": "Ekvator'a göre belirlenir; mutlak konumdur.", "C": "Paralel değeridir; mutlak konumdur.", "D": "Başlangıç meridyenine göre belirlenir; mutlak konumdur."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Selin", "Göreceli konum, bir yerin paralel ve meridyen değerleridir.", dict(kiz=True, giysi=PAL[1], sac=2)),
                         ("Aras", "Göreceli konum, bir yerin çevresindeki kara ve denizlere göre konumudur.", dict(giysi=PAL[0], sac=1)),
                         ("Kaan", "Göreceli konum yalnızca okyanusların yerini anlatmak için kullanılır.", dict(giysi=PAL[2], sac=3))])
S.append(Q("Görselde üç öğrencinin göreceli konumu tanımlayan cümleleri verilmiştir.\n\nGöreceli konumu doğru tanımlayan öğrenci hangisidir?",
           ["Aras", "Selin", "Kaan", "Selin ve Kaan"], "A", "kolay", "Tip4d", "görselli + değerlendirme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Göreceli konum çevredeki yerlere göre belirtilen konumdur.", "Aras göreceli konumu bir yerin çevresindeki kara ve denizlere göre konumu olarak doğru tanımlamıştır. Selin mutlak konumu tanımlamıştır; Kaan'ın cümlesi yanlıştır. Cevap A.",
           {"B": "Selin mutlak konumu anlatmıştır.", "C": "Göreceli konum ülke, kıta, şehir gibi her yer için kullanılır.", "D": "İki cümle de yanlıştır."}, cizim=cz("konuşma balonları", "Üç tanım", "kod (svg)")))

S.append(Q("Ekvator, Dünya'yı kuzey ve güney olmak üzere iki yarım küreye ayıran başlangıç paralelidir.\n\nBöyle bir başlangıç paraleli belirlenmemiş olsaydı aşağıdakilerden hangisi zorlaşırdı?",
           ["Bir yerin kuzey ya da güney yarım kürede olduğunu belirtmek", "Bir ülkenin komşularını sıralamak", "Bir kıtanın biçimini çizmek", "Bir denizin adını söylemek"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Ekvator kuzey ve güney yarım küreleri belirlemenin temelidir.", "Ekvator olmasaydı kuzey ve güney yarım küre ayrımı yapılamaz; bir yerin hangi yarım kürede olduğunu belirtmek zorlaşırdı. Cevap A.",
           {"B": "Komşular göreceli konumla belirtilir; Ekvator'a bağlı değildir.", "C": "Kıta biçimi Ekvator'a bağlı değildir.", "D": "Deniz adları Ekvator'a bağlı değildir."}))

S.append(Q("Panama Kanalı, Orta Amerika'da Kuzey Amerika ile Güney Amerika kıtalarının birleştiği dar kara parçasında açılmıştır. Kanal, Atlas Okyanusu'nu Pasifik Okyanusu'na bağlar. Kanal açılmadan önce iki okyanus arasında yolculuk yapan gemiler Güney Amerika'nın en güney ucunu dolaşmak zorundaydı.\n\nBu bilgilere göre aşağıdakilerden hangisi söylenebilir?",
           ["Panama Kanalı, Atlas ile Pasifik okyanusları arasındaki deniz yolunu kısaltmıştır.", "Panama Kanalı, Hint Okyanusu'nu Akdeniz'e bağlayan bir su yoludur.", "Kanal açıldıktan sonra gemiler Güney Amerika'nın güneyini dolaşmak zorunda kalmıştır.", "Panama Kanalı, Asya ile Avrupa kıtalarını birbirinden ayırmaktadır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "c",
           "Kanallar kıtalar ve okyanuslar arasındaki deniz yollarını kısaltır.", "Kanal açılmadan önce gemiler Güney Amerika'yı dolaşıyordu. Kanal iki okyanusu bağladığı için deniz yolu kısalmıştır. Cevap A.",
           {"B": "Panama Kanalı Atlas ile Pasifik'i bağlar.", "C": "Kanaldan önce dolaşmak zorundaydılar.", "D": "Kanal iki Amerika kıtası arasındadır."}))

S.append(Q("Bir ülkenin topraklarının en kuzeyde, en güneyde, en doğuda ve en batıda kalan noktalarına ne ad verilir?",
           ["Uç noktalar", "Başkentler", "Boğazlar", "Kıtalar"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Uç noktalar bir ülkenin dört yöndeki son noktalarıdır.", "Bir ülkenin dört yöndeki en uç noktalarına uç noktalar denir. Türkiye'de bunlar Sinop, Hatay, Gökçeada ve Iğdır'dadır. Cevap A.",
           {"B": "Başkent ülkenin yönetim merkezidir.", "C": "Boğaz iki denizi bağlayan su yoludur.", "D": "Kıta büyük kara parçasıdır."}))

G[f"{T}_13"] = sutun_grafik("Okyanusların yaklaşık alanı", ["Pasifik", "Atlas", "Hint", "Güney", "Arktik"], [165, 106, 70, 20, 14], eksen="Milyon km²", ymax=180, adim=30, deger_yaz=True)
S.append(Q("Grafikte okyanusların yaklaşık alanları milyon km² olarak verilmiştir.\n\nGüney ve Arktik okyanuslarının alanları toplamı, Hint Okyanusu'nun alanıyla karşılaştırıldığında aşağıdakilerden hangisi doğrudur?",
           ["Toplam, Hint Okyanusu'nun yaklaşık yarısıdır.", "Toplam, Hint Okyanusu'nun yaklaşık iki katıdır.", "Toplam, Hint Okyanusu'na eşittir.", "Toplam, Hint Okyanusu'nun yaklaşık dörtte biridir."], "A", "orta", "Tip5d", "grafikli + karşılaştırma", "grafik", f"gorseller/{T}_13.svg", "a",
           "Grafik verileri işlemle karşılaştırılabilir.", "Güney 20 + Arktik 14 = 34 milyon km²; Hint 70 milyon km²'dir. 34, 70'in yaklaşık yarısıdır. Cevap A.",
           {"B": "34, 70'ten küçüktür.", "C": "34 ile 70 eşit değildir.", "D": "70'in dörtte biri yaklaşık 17'dir."}, cizim=cz("sütun grafiği", "Okyanus alanları", "kod (svg)")))

G[f"{T}_14"] = kavram("Türkiye'nin mutlak konumu", [("Paraleller", "36°–42° kuzey"), ("Meridyenler", "26°–45° doğu"), ("Ekvator'a göre", "Kuzeyinde"), ("Greenwich'e göre", "?")])
S.append(Q("Görseldeki kavram haritasında Türkiye'nin mutlak konum özellikleri verilmiştir. Son dal boş bırakılmıştır.\n\nBu dala aşağıdakilerden hangisi yazılmalıdır?",
           ["Doğusunda", "Batısında", "Asya ile Avrupa arasında", "Afrika'ya yakın"], "A", "kolay", "Tip3g", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "b",
           "Türkiye Başlangıç meridyeninin doğusundadır.", "Türkiye'nin meridyen değerleri doğu meridyenleridir; yani Başlangıç meridyeninin doğusundadır. Cevap A.",
           {"B": "Türkiye doğu meridyenleri arasındadır.", "C": "Bu göreceli konumdur.", "D": "Bu göreceli konumdur."}, cizim=cz("kavram haritası", "Mutlak konum", "kod (svg)")))

anahtar(S, "BCDACDCADBACBD")
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
