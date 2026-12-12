from s6_2_1_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vv("V02", bant={**PAR, **MER}, isaret={i: str(i + 1) for i in range(4)})
S.append(OQ("Görselde Türkiye haritası üzerinde bazı paraleller (mavi) ve meridyenler (kırmızı) gösterilmiştir. Türkiye'nin en batı, en doğu, en kuzey ve en güney uç noktaları numaralarla işaretlenmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "En batı ve en doğu uç noktaların hangi meridyene, en kuzey ve en güney uç noktaların hangi paralele yakın olduğunu numaralarıyla birlikte yazınız.", "1: 26° doğu meridyeni (en batı), 2: 44°–45° doğu meridyeni (en doğu; haritadaki son çizgi 44°, gerçek değer yaklaşık 45°, ikisi de kabul), 3: 42° kuzey paraleli (en kuzey), 4: 36° kuzey paraleli (en güney). Her doğru değer 2 puan; yön (kuzey/doğu) yazılmazsa o değer için 1 puan.", 8, "a"),
             ("b", "Bu bilgileri kullanarak Türkiye'nin mutlak konumunu bir cümleyle yazınız.", "Türkiye 36°–42° kuzey paralelleri ile 26°–45° doğu meridyenleri arasında yer alır (haritaya dayanarak 26°–44° yazan öğrenciye de tam puan). Paralel aralığı 3, meridyen aralığı 3 puan.", 6, "c")],
            "orta", "K5", f"gorseller/{T}_01.svg", "harita", "Mutlak konum, bir yerin paralel ve meridyenlere göre yeridir.", "", cizim=cz("harita", "Türkiye paralel-meridyen (V02)")))

G[f"{T}_02"] = vv("V07", isaret={i: str(i + 1) for i in range(6)})
S.append(OQ("Görseldeki kartlarda Antarktika dışındaki altı kıtanın biçimi numaralarla verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "1–6 numaralı kartlardaki kıtaların adlarını yazınız.", "1 Asya, 2 Afrika, 3 Kuzey Amerika, 4 Güney Amerika, 5 Avrupa, 6 Okyanusya. Her doğru ad 1 puan.", 6, "a"),
             ("b", "Türkiye topraklarının bulunduğu iki kıtanın kartlarını daire içine alınız. Türkiye'nin Anadolu ve Trakya topraklarının hangi kıtada olduğunu yazınız.", "1 (Asya) ve 5 (Avrupa) daire içine alınır (2). Anadolu Asya'da (2), Trakya Avrupa'dadır (2).", 6, "b")],
            "kolay", "K15", f"gorseller/{T}_02.svg", "kart", "Türkiye'nin toprakları iki kıtada yer alır.", "", cizim=cz("kartlar", "Kıta biçimleri (V07)")))

G[f"{T}_03"] = tablo_svg(["Okyanus", "Selin'in yazdığı göreceli konum"], [["Atlas", "Amerika kıtaları ile Avrupa ve Afrika arasında"], ["Hint", "Asya'nın kuzeyinde, Afrika ile Amerika arasında"], ["Pasifik", "Asya ve Okyanusya ile Amerika kıtaları arasında"], ["Arktik", "Afrika'nın güneyinde, Ekvator çevresinde"]], genis=[230, 770], ust="Selin'in tablosu")
S.append(OQ("Selin okyanusların göreceli konumlarını bir tabloya yazmıştır. Öğretmeni tabloda İKİ satırın hatalı olduğunu söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hatalı iki satırı belirleyiniz ve her birinin doğrusunu yazınız.", "Hint: Asya'nın güneyinde, Afrika ile Okyanusya arasındadır. Arktik: Kuzey Kutbu çevresindedir ya da Asya, Avrupa ve Kuzey Amerika'nın kuzeyindedir (biri yeterli). Her satır için hatayı bulma 2, düzeltme 3 puan.", 10, "a"),
             ("b", "Tabloda yer almayan Güney Okyanusu'nun göreceli konumunu yazınız.", "Güney Okyanusu Antarktika kıtasının çevresindedir (4).", 4, "c")],
            "orta", "K1", f"gorseller/{T}_03.svg", "tablo", "Okyanusların konumu çevresindeki kıtalara göre anlatılır.", "", cizim=cz("tablo", "Hatalı okyanus tablosu", "kod (svg)")))

G[f"{T}_04"] = vv("V05", bant={0: "1. harita", 1: "Ekvator", 2: "2. harita", 3: "Başlangıç meridyeni"})
S.append(OQ("Görseldeki 1. haritada Ekvator'a, 2. haritada Başlangıç meridyenine göre birer yarım küre gölgelendirilmiştir. Türkiye kırmızı noktayla gösterilmiştir.\n\nAli: \"Türkiye yalnızca kuzey yarım kürededir; başka bir yarım kürede yer almaz.\"\nNil: \"Türkiye hem kuzey hem doğu yarım kürededir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Haritalar hangi öğrencinin görüşünü destekler? Her iki haritayı kullanarak gerekçesiyle açıklayınız.", "Nil'in görüşünü destekler (2). Türkiye 1. haritada Ekvator'un kuzeyindeki gölgeli alanda, 2. haritada Başlangıç meridyeninin doğusundaki gölgeli alandadır (2 + 2). Bir yer aynı anda hem kuzey-güney hem doğu-batı yarım kürelerinden birinde bulunur (2).", 8, "b"),
             ("b", "Ekvator'un ve Başlangıç meridyeninin Dünya'yı hangi yarım kürelere ayırdığını yazınız.", "Ekvator: kuzey ve güney yarım küreler (2). Başlangıç meridyeni: doğu ve batı yarım küreler (2).", 4, "a")],
            "orta", "K13", f"gorseller/{T}_04.svg", "harita", "Her yer hem kuzey-güney hem doğu-batı yarım kürelerinden birinde bulunur.", "", cizim=cz("2 harita", "Yarım küreler (V05)")))

S.append(OQ("Türkiye'nin göreceli konumu çevresindeki kıtalar, denizler, boğazlar ve komşu ülkeler kullanılarak anlatılabilir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Türkiye'nin göreceli konumunu anlatan DÖRT cümle yazınız. Cümlelerinizden birinde bir kıta, birinde bir deniz, birinde bir boğaz, birinde de bir komşu ülke adı geçmelidir.", "Örnek: Türkiye Asya ile Avrupa kıtaları arasındadır. Kuzeyinde Karadeniz bulunur. Türkiye'deki İstanbul ve Çanakkale boğazları Karadeniz'i Ege Denizi'ne bağlar. Doğusunda İran vardır. Her öğe (kıta, deniz, boğaz, komşu) için doğru cümle 3 puan; aynı öğe türü tekrar ederse yalnız biri puanlanır. Paralel-meridyen değeri içeren cümle (mutlak konum) puan almaz.", 12, "c")],
            "kolay", "K7", None, "metin", "Göreceli konum bir yerin çevresindeki yerlere göre konumudur.", ""))

G[f"{T}_06"] = vv("V12", bant={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(OQ("Görseldeki dört harita, Ankara'nın konumunu genelden özele doğru göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "1, 2, 3 ve 4 numaralı haritalarda gösterilen alanların adlarını yazınız.", "1 Dünya, 2 Türkiye ve çevresi (Avrupa, Asya ve Afrika'nın birleştiği yer / Akdeniz çevresi da kabul), 3 Türkiye, 4 Ankara ili. Her doğru ad 1 puan.", 4, "a"),
             ("b", "Yaşadığınız ilçenin konumunu genelden özele gösteren dört kutulu bir akış şeması çiziniz.", "Örnek: Türkiye → Ege Bölgesi → İzmir → Bornova (Dünya ya da kıta ile başlayan diziler de kabul). Birbirini kapsayan gerçek alanlarla dört kutu (4), doğru sıra (2), okların doğru yönde çizilmesi (2).", 8, "b"),
             ("c", "Bu tür bir diziyi hazırlamanın konumu anlatmaya nasıl katkı sağladığını yazınız.", "Bir yerin önce büyük alandaki yeri, sonra çevresiyle ilişkisi adım adım görülür; konum daha kolay anlaşılır (2).", 2, "c")],
            "orta", "K14", f"gorseller/{T}_06.svg", "dizi", "Bir yerin konumu büyük alandan küçük alana doğru görselleştirilebilir.", "", cizim=cz("dizi", "Yakınlaştırma (V12)")))

G[f"{T}_07"] = kartlar([("Ankara", "40° kuzey · 33° doğu", {}), ("Rio de Janeiro", "23° güney · 43° batı", {}), ("New York", "41° kuzey · 74° batı", {}), ("Sidney", "34° güney · 151° doğu", {})], sutun=2, numara=False, baslik="Şehirlerin yaklaşık koordinatları")
S.append(OQ("Görselde dört şehrin yaklaşık paralel ve meridyen değerleri verilmiştir.\n\nKural: Her şehir, bulunduğu yarım kürelere göre iki harfle kodlanır. Önce kuzey (K) ya da güney (G), sonra doğu (D) ya da batı (B) yazılır. Örnek: KD.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kurala göre dört şehri kodlayınız.", "Ankara KD, Rio de Janeiro GB, New York KB, Sidney GD. Her doğru kod 2 puan.", 8, "a"),
             ("b", "Her iki harfi de karşıt olan (K↔G ve D↔B) İKİ şehir çiftini yazınız.", "Ankara (KD) – Rio de Janeiro (GB); New York (KB) – Sidney (GD). Her çift 2 puan.", 4, "a")],
            "orta", "K9", f"gorseller/{T}_07.svg", "kart", "Kuzey-güney bilgisi paralelden, doğu-batı bilgisi meridyenden anlaşılır.", "", cizim=cz("kartlar", "Şehir koordinatları", "kod (svg)")))

S.append(OQ("Turistler için hazırlanan bir broşüre Türkiye'yi tanıtan yalnızca bir konum bilgisi yazılacaktır. İki öneri vardır; bunlardan istediğinizi seçebilirsiniz:\n\n1. öneri: \"Türkiye 36°–42° kuzey paralelleri ile 26°–45° doğu meridyenleri arasındadır.\"\n2. öneri: \"Türkiye Asya ile Avrupa'yı birbirine bağlayan, üç tarafı denizlerle çevrili bir ülkedir.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Seçtiğim öneri: ________\nBu önerinin konum türü (mutlak/göreceli): ________\nSeçimimin gerekçesi: ________", "Seçim puanlanmaz. Konum türünü doğru yazma 4 puan (1. öneri mutlak, 2. öneri göreceli). Gerekçe 6 puan: örnek 2. öneri için \"turist Türkiye'yi bildiği kıta ve denizlerle ilişkilendirir\", 1. öneri için \"Türkiye'nin yerini kesin olarak gösterir\". Gerekçesiz ya da konumla ilgisiz gerekçe 0.", 10, "c")],
            "orta", "K4", None, "metin", "Mutlak konum kesin yeri, göreceli konum çevreyle ilişkiyi anlatır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
