from s6_2_1_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = vv("V01", isaret=N11)
S.append(Q("Dünya haritasında kıtalar ve okyanuslar numaralandırılmıştır.\n\nKuzey Amerika kıtasının batısında yer alan okyanus hangi numarayla gösterilmiştir?",
           ["7", "8", "9", "6"], "A", "orta", "Tip2b", "görselli + kodlama", "harita", f"gorseller/{T}_01.svg", "a",
           "Okyanusların göreceli konumu çevresindeki kıtalara göre belirlenir.", "7 numara Kuzey Amerika'nın batısındaki Pasifik (Büyük) Okyanusu'dur. Bu okyanus Asya'nın doğusuna kadar uzanır. Cevap A.",
           {"B": "8 numara Atlas Okyanusu'dur; Amerika'nın doğusundadır.", "C": "9 numara Hint Okyanusu'dur; Afrika ile Avustralya arasındadır.", "D": "6 numara bir kıtadır (Okyanusya)."}, cizim=cz("harita", "Dünya haritası (V01)")))

G[f"{T}_02"] = vv("V02", bant={**PAR, **MER})
S.append(Q("Görselde Türkiye haritası üzerinde bazı paraleller (mavi) ve meridyenler (kırmızı) gösterilmiştir.\n\nHaritaya göre Türkiye'nin mutlak konumu aşağıdakilerin hangisinde doğru verilmiştir?",
           ["36°–42° kuzey paralelleri ile 26°–45° doğu meridyenleri arasındadır.", "26°–45° kuzey paralelleri ile 36°–42° doğu meridyenleri arasındadır.", "36°–42° güney paralelleri ile 26°–45° batı meridyenleri arasındadır.", "36°–42° kuzey paralelleri ile 26°–45° batı meridyenleri arasındadır."], "A", "kolay", "Tip4c", "görselli + mutlak konum", "harita", f"gorseller/{T}_02.svg", "a",
           "Mutlak konum, bir yerin paralel ve meridyen değerleriyle belirtilmesidir.", "Türkiye en güneyde 36°, en kuzeyde 42° kuzey paralellerine; en batıda 26°, en doğuda 45° doğu meridyenlerine ulaşır. Cevap A.",
           {"B": "Paralel ve meridyen değerleri yer değiştirmiştir.", "C": "Türkiye kuzey ve doğu yarım kürededir.", "D": "Meridyenler doğu meridyenleridir."}, cizim=cz("harita", "Türkiye paralel-meridyen ağı (V02)")))

G[f"{T}_03"] = vv("V05", bant={0: "Kuzey yarım küre", 1: "", 2: "", 3: "Doğu yarım küre"})
S.append(Q("Görseldeki üst haritada Ekvator'un kuzeyinde kalan yarım küre, alt haritada Başlangıç meridyeninin doğusunda kalan yarım küre gölgelendirilmiştir. Türkiye kırmızı noktayla gösterilmiştir.\n\nBu haritalara göre aşağıdakilerden hangisi doğrudur?",
           ["Türkiye hem kuzey hem doğu yarım kürededir.", "Türkiye hem güney hem batı yarım kürededir.", "Türkiye kuzey ve batı yarım kürededir.", "Türkiye güney ve doğu yarım kürededir."], "A", "kolay", "Tip3b", "görselli + çıkarım", "harita", f"gorseller/{T}_03.svg", "a",
           "Ekvator dünyayı kuzey ve güney, Başlangıç meridyeni doğu ve batı yarım kürelerine ayırır.", "Kırmızı nokta üst haritada gölgeli kuzey yarım kürede, alt haritada gölgeli doğu yarım kürededir. Cevap A.",
           {"B": "Nokta Ekvator'un kuzeyinde ve Başlangıç meridyeninin doğusundadır.", "C": "Nokta Başlangıç meridyeninin doğusundadır.", "D": "Nokta Ekvator'un kuzeyindedir."}, cizim=cz("2 harita", "Yarım küreler (V05)")))

G[f"{T}_04"] = vv("V08", bant={0: "0", 1: "30", 2: "60", 3: "90", 4: "120", 5: "150", 6: "180", 7: "Pasifik", 8: "Atlas", 9: "Hint", 10: "Güney", 11: "Arktik"})
S.append(Q("Grafikte okyanusların yaklaşık alanları milyon km² olarak gösterilmiştir.\n\nAlanı 100 milyon km²'den küçük, Güney Okyanusu'ndan büyük olan okyanus hangisidir?",
           ["Hint Okyanusu", "Pasifik Okyanusu", "Arktik Okyanusu", "Atlas Okyanusu"], "A", "kolay", "Tip5d", "grafikli + karşılaştırma", "grafik", f"gorseller/{T}_04.svg", "a",
           "Okyanuslar alanlarına göre karşılaştırılabilir.", "Sütunlar büyükten küçüğe Pasifik, Atlas, Hint, Güney ve Arktik'tir. 100 milyon km²'den küçük ve Güney'den (20) büyük olan Hint Okyanusu'dur (70). Cevap A.",
           {"B": "Pasifik en büyük okyanustur.", "C": "Arktik en küçük okyanustur.", "D": "Atlas Okyanusu yaklaşık 106 milyon km² ile 100 milyondan büyüktür."}, cizim=cz("sütun grafiği", "Okyanus alanları (V08)")))

G[f"{T}_05"] = tablo_svg(["Uç nokta", "Bulunduğu il"], [["En kuzey", "Sinop"], ["En güney", "Hatay"], ["En batı", "Çanakkale (Gökçeada)"], ["En doğu", "Edirne"]], genis=[400, 600], ust="Can'ın tablosu: Türkiye'nin uç noktaları")
S.append(Q("Can, Türkiye'nin uç noktalarının bulunduğu illeri görseldeki tabloya yazmıştır.\n\nCan'ın tablosunda hangi satır yanlıştır?",
           ["En doğu", "En kuzey", "En güney", "En batı"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "a",
           "Türkiye'nin uç noktaları mutlak konumunu belirlemede kullanılır.", "Türkiye'nin en doğu ucu Iğdır'dadır. Edirne batıda yer alır. Cevap A.",
           {"B": "En kuzey uç Sinop'tadır (İnceburun).", "C": "En güney uç Hatay'dadır.", "D": "En batı uç Çanakkale'nin Gökçeada ilçesindedir."}, cizim=cz("tablo", "Uç noktalar tablosu", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1", "36°–42° kuzey paralelleri arasındadır.", {}), ("2", "Asya ile Avrupa arasında köprü konumundadır.", {}), ("3", "Üç tarafı denizlerle çevrilidir.", {}), ("4", "26°–45° doğu meridyenleri arasındadır.", {})], sutun=2, numara=False, baslik="Türkiye'nin konumu")
S.append(Q("Görseldeki kartlarda Türkiye'nin konumuyla ilgili bilgiler verilmiştir.\n\nBu kartlardan hangileri Türkiye'nin mutlak konumuyla ilgilidir?",
           ["1 ve 4", "1 ve 2", "2 ve 3", "3 ve 4"], "A", "orta", "Tip3g", "görselli + sınıflama", "kart", f"gorseller/{T}_06.svg", "a",
           "Mutlak konum paralel ve meridyenlerle; göreceli konum çevredeki yerlere göre belirtilir.", "1. ve 4. kartlar Türkiye'nin konumunu paralel ve meridyen değerleriyle verir; mutlak konumdur. 2. ve 3. kartlar çevresindeki kıtalara ve denizlere göre konumu anlatır; göreceli konumdur. Cevap A.",
           {"B": "2. kart göreceli konumdur.", "C": "İkisi de göreceli konumdur.", "D": "3. kart göreceli konumdur."}, cizim=cz("kartlar", "Dört konum bilgisi", "kod (svg)")))

S.append(Q("Türkiye'nin konumuyla ilgili bazı bilgiler şunlardır:\n\nI. Asya ile Avrupa kıtalarını birbirine bağlar.\nII. Kuzey yarım kürededir.\nIII. Üç tarafı denizlerle çevrilidir.\n\nBu bilgilerden hangileri Türkiye'nin göreceli konumuyla ilgilidir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "orta", "Tip1", "öncüllü + konum", "metin", None, "a",
           "Göreceli konum bir yerin çevresindeki kara ve denizlere göre konumudur.", "Asya ile Avrupa'yı bağlaması ve üç tarafının denizlerle çevrili olması çevreye göre anlatılan özelliklerdir. Kuzey yarım kürede olmak Ekvator'a göre belirlenen mutlak konum özelliğidir. Cevap C.",
           {"A": "III de göreceli konumdur.", "B": "II mutlak konumla ilgilidir.", "D": "II mutlak konumla ilgilidir."}))

S.append(Q("Türkiye'nin kuzeyinde, batısında ve güneyinde denizler bulunur.\n\nAşağıdakilerden hangisi Türkiye'yi çevreleyen denizlerden biri DEĞİLDİR?",
           ["Kızıldeniz", "Karadeniz", "Ege Denizi", "Akdeniz"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Türkiye'nin kuzeyinde Karadeniz, batısında Ege Denizi, güneyinde Akdeniz vardır.", "Kızıldeniz Afrika ile Arap Yarımadası arasındadır; Türkiye'nin kıyısı yoktur. Cevap A.",
           {"B": "Karadeniz Türkiye'nin kuzeyindedir.", "C": "Ege Denizi Türkiye'nin batısındadır.", "D": "Akdeniz Türkiye'nin güneyindedir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Defne", "Türkiye'nin üç tarafı denizlerle çevrilidir. Asya ile Avrupa arasında yer alır ve boğazlara sahiptir.", dict(kiz=True, giysi=PAL[1], sac=2))])
S.append(Q("Görselde Defne'nin Türkiye'nin konumunu özetlediği konuşma verilmiştir.\n\nDefne özetine Türkiye'nin göreceli konumuyla ilgili bir bilgi daha eklemek isterse aşağıdakilerden hangisini ekleyebilir?",
           ["Afrika kıtasına yakın bir konumdadır.", "36°–42° kuzey paralelleri arasındadır.", "26°–45° doğu meridyenleri arasındadır.", "Ekvator'un kuzeyinde yer alır."], "A", "orta", "Tip3k", "görselli + özetleme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Göreceli konum çevredeki kıta, deniz ve ülkelere göre belirtilir.", "Afrika'ya yakın olmak, Türkiye'nin konumunu çevresindeki bir kıtaya göre anlatır; göreceli konumdur. Diğerleri paralel, meridyen ve Ekvator'a göre verilen mutlak konum bilgileridir. Cevap A.",
           {"B": "Paralel değeri mutlak konumdur.", "C": "Meridyen değeri mutlak konumdur.", "D": "Ekvator'a göre yarım küre bilgisi mutlak konumdur."}, cizim=cz("konuşma balonu", "Defne'nin özeti", "kod (svg)")))

S.append(Q("Türkiye'nin kuzeyinde Karadeniz, batısında Ege Denizi, güneyinde Akdeniz bulunur. İstanbul ve Çanakkale boğazları, Marmara Denizi ile birlikte Karadeniz'i Ege Denizi'ne ve Akdeniz'e bağlar.\n\nTürkiye'nin üç tarafı denizlerle çevrili olmasaydı aşağıdakilerden hangisinin yaşanması beklenirdi?",
           ["Deniz yoluyla diğer ülkelerle ticaret yapmanın zorlaşması", "Türkiye'nin güney yarım küreye geçmesi", "Türkiye'nin paralel ve meridyen değerlerinin değişmesi", "Türkiye'nin Asya ile Avrupa arasındaki konumunun ortadan kalkması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Denizlerle çevrili olmak ulaşım ve ticaret açısından önemli bir göreceli konum özelliğidir.", "Denizler gemilerle ulaşımı ve ticareti kolaylaştırır. Denizler olmasaydı deniz yoluyla ticaret zorlaşırdı. Diğer seçenekler konumun değişmesini gerektirir. Cevap A.",
           {"B": "Yarım küre Ekvator'a göre belirlenir; denizlerle değişmez.", "C": "Paralel ve meridyen değerleri denizlere bağlı değildir.", "D": "Asya ile Avrupa arasındaki konum karalarla ilgilidir; sürerdi."}))

S.append(Q("İstanbul Boğazı Karadeniz'i Marmara Denizi'ne, Çanakkale Boğazı da Marmara Denizi'ni Ege Denizi'ne bağlar. Karadeniz'e kıyısı olan ülkelerin gemileri Akdeniz'e ve oradan dünya denizlerine ulaşmak için bu boğazlardan geçer. Boğazlar aynı zamanda Asya ile Avrupa kıtalarını birbirinden ayırır.\n\nBu bilgilere göre aşağıdakilerden hangisi söylenebilir?",
           ["Boğazlar Türkiye'ye deniz ulaşımı ve kıtalar arası bağlantı bakımından önemli bir konum kazandırır.", "Boğazlar yalnızca Türkiye'de yaşayanların kullandığı ve başka ülkeler için önemi olmayan su yollarıdır.", "Boğazlar Karadeniz'i Hint Okyanusu'na doğrudan bağlayan ve Afrika kıtasını ikiye ayıran su yollarıdır.", "Boğazların Türkiye'nin konumuna bir etkisi yoktur; çünkü boğazlar mutlak konumu belirleyen paralellerdir."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "c",
           "Boğazlar Türkiye'nin göreceli konumunu önemli kılan özelliklerdendir.", "Metne göre boğazlar Karadeniz ülkelerinin dünya denizlerine ulaşmasını sağlar ve Asya ile Avrupa'yı ayırır. Bu, Türkiye'ye önemli bir göreceli konum kazandırır. Cevap A.",
           {"B": "Karadeniz ülkelerinin gemileri de geçer.", "C": "Boğazlar Karadeniz'i Marmara ve Ege üzerinden Akdeniz'e bağlar.", "D": "Boğazlar su yollarıdır, paralel değildir; göreceli konumu etkiler."}))

S.append(Q("Bir yerin Dünya üzerindeki yerinin paralel ve meridyen değerleriyle, yani koordinatlarla belirtilmesine ne ad verilir?",
           ["Mutlak konum", "Göreceli konum", "Yön", "Ölçek"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Mutlak konum koordinatlarla belirtilir.", "Paralel ve meridyen değerleriyle belirtilen konum mutlak (matematik) konumdur. Cevap A.",
           {"B": "Göreceli konum çevredeki yerlere göre belirtilir.", "C": "Yön, bir yerin hangi tarafta olduğunu gösterir.", "D": "Ölçek, haritadaki küçültme oranıdır."}))

G[f"{T}_13"] = yatay_grafik("Kıtaların yaklaşık yüzölçümü", ["Asya", "Afrika", "Kuzey Amerika", "Güney Amerika", "Antarktika", "Avrupa", "Okyanusya"], [45, 30, 25, 18, 14, 10, 9], eksen="Milyon km²", xmax=50, adim=10)
S.append(Q("Grafikte kıtaların yaklaşık yüzölçümleri milyon km² olarak verilmiştir.\n\nGrafiğe göre aşağıdakilerden hangisi doğrudur?",
           ["En büyük kıta Asya, en küçük kıta Okyanusya'dır.", "Avrupa, Afrika'dan büyüktür.", "Antarktika en küçük kıtadır.", "Kuzey Amerika ile Güney Amerika'nın yüzölçümü eşittir."], "A", "kolay", "Tip5a", "grafikli + okuma", "grafik", f"gorseller/{T}_13.svg", "a",
           "Kıtalar yüzölçümlerine göre karşılaştırılabilir.", "Asya 45 milyon km² ile en büyük, Okyanusya 9 milyon km² ile en küçük kıtadır. Cevap A.",
           {"B": "Avrupa 10, Afrika 30 milyon km²'dir.", "C": "Antarktika 14 milyon km² ile Avrupa ve Okyanusya'dan büyüktür.", "D": "Kuzey Amerika 25, Güney Amerika 18 milyon km²'dir."}, cizim=cz("sütun grafiği", "Kıta yüzölçümleri", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Dünya"), ("2", "Asya ile Avrupa arası"), ("3", "?"), ("4", "İç Anadolu"), ("5", "Ankara")], yon='yatay')
S.append(Q("Görseldeki akışta Ankara'nın konumu büyük alandan küçük alana doğru anlatılmaktadır. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Türkiye", "Afrika", "Karadeniz", "Pasifik Okyanusu"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "b",
           "Bir yerin konumu büyük alandan küçük alana doğru sıralanarak gösterilebilir.", "Asya ile Avrupa arasında yer alan ülke Türkiye'dir; İç Anadolu da Türkiye'nin bir bölgesidir. Cevap A.",
           {"B": "Afrika ayrı bir kıtadır.", "C": "Karadeniz bir denizdir; İç Anadolu onun içinde değildir.", "D": "Pasifik bir okyanustur."}, cizim=cz("akış", "Dünya → Ankara", "kod (svg)")))

anahtar(S, "BCADCBCADBDACA")
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
