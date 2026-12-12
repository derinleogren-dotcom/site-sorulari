from s6_2_1_ortak import *
G = {}; S = []; T = "T06"
V06B = {0: "40° B", 1: "20° B", 2: "0°", 3: "20° D", 4: "40° D", 5: "40° K", 6: "20° K", 7: "0°", 8: "20° G", 9: "40° G"}

G[f"{T}_01"] = vv("V04", isaret={i: str(i + 1) for i in range(6)})
S.append(Q("Haritada Türkiye turuncu renkle gösterilmiş, çevresindeki kıtalar ve denizler numaralandırılmıştır.\n\nAsya ile Avrupa kıtaları arasında bulunan ve okyanuslarla hiçbir bağlantısı olmayan deniz hangi numarayla gösterilmiştir?",
           ["6", "5", "4", "2"], "A", "orta", "Tip2a", "görselli + kodlama", "harita", f"gorseller/{T}_01.svg", "a",
           "Hazar Denizi okyanuslarla bağlantısı olmayan kapalı bir denizdir.", "6 numara Türkiye'nin doğusunda, Asya ile Avrupa arasındaki Hazar Denizi'dir; okyanuslarla bağlantısı yoktur. Cevap A.",
           {"B": "5 numara Karadeniz'dir; boğazlarla Akdeniz'e bağlanır.", "C": "4 numara Akdeniz'dir; Atlas Okyanusu'na bağlanır.", "D": "2 numara Asya kıtasıdır."}, cizim=cz("harita", "Üç kıta arasında Türkiye (V04)")))

G[f"{T}_02"] = vv("V06", bant=V06B)
S.append(Q("Görseldeki koordinat ağında kırmızı yatay çizgi Ekvator'u, kırmızı dikey çizgi Başlangıç meridyenini göstermektedir.\n\nSarı ve mor noktaların bulunduğu yarım küreler aşağıdakilerin hangisinde doğru verilmiştir?",
           ["Sarı: kuzey ve batı · Mor: güney ve doğu", "Sarı: kuzey ve doğu · Mor: güney ve batı", "Sarı: güney ve batı · Mor: kuzey ve doğu", "Sarı: kuzey ve batı · Mor: kuzey ve doğu"], "A", "orta", "Tip3b", "görselli + koordinat", "şema", f"gorseller/{T}_02.svg", "a",
           "Ekvator'un üstü kuzey, altı güney; Başlangıç meridyeninin sağı doğu, solu batı yarım küredir.", "Sarı nokta Ekvator'un üstünde ve Başlangıç meridyeninin solundadır (kuzey-batı). Mor nokta Ekvator'un altında ve sağındadır (güney-doğu). Cevap A.",
           {"B": "Doğu ve batı yer değiştirmiştir.", "C": "Kuzey ve güney yer değiştirmiştir.", "D": "Mor nokta Ekvator'un altındadır."}, cizim=cz("koordinat ağı", "Dört nokta (V06)")))

G[f"{T}_03"] = vv("V08", bant={0: "0", 1: "30", 2: "60", 3: "90", 4: "120", 5: "150", 6: "180", 7: "Pasifik", 8: "Atlas", 9: "Hint", 10: "Güney", 11: "Arktik"})
S.append(Q("Grafikte okyanusların yaklaşık alanları milyon km² olarak gösterilmiştir.\n\nAtlas Okyanusu'nun alanı yaklaşık kaç milyon km²'dir?",
           ["105", "165", "70", "135"], "A", "orta", "Tip5c", "grafikli + okuma", "grafik", f"gorseller/{T}_03.svg", "a",
           "Grafik okunurken sütun yüksekliği eksendeki değerlerle karşılaştırılır.", "Atlas sütunu 90 ile 120 arasında, ikisinin ortasına yakındır; yaklaşık 105 milyon km²'dir. Cevap A.",
           {"B": "165 Pasifik'in alanıdır.", "C": "70 Hint Okyanusu'nun alanıdır.", "D": "Atlas sütunu 120'nin altındadır."}, cizim=cz("sütun grafiği", "Okyanus alanları (V08)")))

G[f"{T}_04"] = v10_adlar(["Ali", "Defne", "Öğretmen", "Can"])
S.append(Q("Görselde öğretmen küre başında Türkiye'nin konumunu anlatmakta ve öğrencilerden Türkiye'nin konumunu tek cümleyle özetlemelerini istemektedir.\n\nAşağıdaki özetlerden hangisi hem mutlak hem göreceli konum bilgisi içermektedir?",
           ["Türkiye kuzey yarım kürede, Asya ile Avrupa arasında yer alır.", "Türkiye Asya ile Avrupa arasında, üç tarafı denizlerle çevrili bir ülkedir.", "Türkiye 36°–42° kuzey paralelleri ve 26°–45° doğu meridyenleri arasındadır.", "Türkiye'nin kuzeyinde Karadeniz, güneyinde Akdeniz bulunur."], "A", "orta", "Tip3k", "görselli + özetleme", "resim", f"gorseller/{T}_04.svg", "c",
           "Mutlak konum paralel-meridyen sistemine, göreceli konum çevreye göre belirtilir.", "\"Kuzey yarım kürede\" Ekvator'a göre verilen mutlak konum, \"Asya ile Avrupa arasında\" göreceli konum bilgisidir. Cevap A.",
           {"B": "Yalnızca göreceli konum içerir.", "C": "Yalnızca mutlak konum içerir.", "D": "Yalnızca göreceli konum içerir."}, cizim=cz("sahne", "Sınıfta küre (V10)")))

G[f"{T}_05"] = vv("V11", isaret={7: "A", 8: "B", 1: "1", 2: "2", 3: "3", 4: "4", 5: "5", 6: "6"}, bant={0: "", 1: ""})
S.append(Q("Görselde Türkiye'nin konumu iki haritada gösterilmiştir. B haritasında Türkiye turuncu renkle verilmiş, çevresindeki bazı yerler numaralandırılmıştır.\n\nB haritasında Türkiye'nin batısındaki deniz hangi numarayla gösterilmiştir?",
           ["3", "1", "2", "4"], "A", "kolay", "Tip2b", "görselli + harita", "harita", f"gorseller/{T}_05.svg", "a",
           "Türkiye'nin batısında Ege Denizi bulunur.", "3 numara Türkiye'nin batı kıyısındaki Ege Denizi'dir. Cevap A.",
           {"B": "1 numara kuzeydeki Karadeniz'dir.", "C": "2 numara güneydeki Akdeniz'dir.", "D": "4 numara kuzeybatıdaki kara parçasıdır (Balkanlar)."}, cizim=cz("2 panel", "Mutlak ve göreceli konum (V11)")))

G[f"{T}_06"] = tablo_svg(["Kıta", "Türkiye'ye göre yönü"], [["Avrupa", "Kuzeybatı ve batı"], ["Afrika", "Kuzey"], ["Asya", "Doğu"]], genis=[400, 600], ust="Kaan'ın tablosu")
S.append(Q("Kaan, Türkiye'nin çevresindeki kıtaların Türkiye'ye göre yönlerini görseldeki tabloya yazmıştır.\n\nTablodaki hangi bilgi yanlıştır?",
           ["Afrika", "Avrupa", "Asya", "Bilgilerin hepsi doğrudur."], "A", "kolay", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_06.svg", "a",
           "Türkiye'nin batısında ve kuzeybatısında Avrupa, güneyinde Afrika, doğusunda Asya vardır.", "Afrika, Akdeniz'in karşı kıyısında, Türkiye'nin güneyinde (güneybatısında) yer alır; kuzeyinde değildir. Cevap A.",
           {"B": "Avrupa Türkiye'nin batı ve kuzeybatısındadır.", "C": "Asya kıtasının büyük bölümü Türkiye'nin doğusundadır.", "D": "Afrika satırı yanlıştır."}, cizim=cz("tablo", "Kıtaların yönleri", "kod (svg)")))

S.append(Q("Aşağıda bazı su kütleleri verilmiştir:\n\nI. Hint\nII. Arktik\nIII. Hazar\n\nBunlardan hangileri okyanustur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "kolay", "Tip1", "öncüllü + kavram", "metin", None, "a",
           "Okyanuslar: Pasifik, Atlas, Hint, Güney ve Arktik'tir.", "Hint ve Arktik birer okyanustur. Hazar ise okyanuslarla bağlantısı olmayan kapalı bir denizdir. Cevap B.",
           {"A": "Arktik de bir okyanustur.", "C": "Hazar bir denizdir.", "D": "Hazar bir denizdir."}))

S.append(Q("Göreceli konum, bir yerin çevresindeki yerlere göre konumudur.\n\nAşağıdakilerden hangisi Türkiye'nin göreceli konumuyla ilgili bir özellik DEĞİLDİR?",
           ["26°–45° doğu meridyenleri arasında olması", "Asya ile Avrupa arasında köprü olması", "Üç tarafının denizlerle çevrili olması", "Afrika kıtasına yakın olması"], "A", "orta", "Tip3a", "olumsuz + konum", "metin", None, "a",
           "Meridyen değerleri mutlak konumdur.", "26°–45° doğu meridyenleri arasında olmak, meridyen değerleriyle verilen mutlak konumdur. Diğerleri çevredeki kıta ve denizlere göre anlatılan göreceli konum özellikleridir. Cevap A.",
           {"B": "Kıtalara göre konumdur.", "C": "Denizlere göre konumdur.", "D": "Bir kıtaya göre konumdur."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Zeynep", "Ankara 40° kuzey paraleline ve 33° doğu meridyenine yakındır.", dict(kiz=True, giysi=PAL[1], sac=2)),
                         ("Can", "Ankara Türkiye'nin orta kesiminde, İç Anadolu Bölgesi'ndedir.", dict(giysi=PAL[0], sac=1))])
S.append(Q("Görselde Zeynep ve Can'ın Ankara'nın konumunu anlatan cümleleri verilmiştir.\n\nİki öğrencinin Ankara'nın konumunu anlatma biçimleri aşağıdakilerin hangisinde doğru verilmiştir?",
           ["Zeynep: mutlak konum · Can: göreceli konum", "Zeynep: göreceli konum · Can: mutlak konum", "İkisi de mutlak konum", "İkisi de göreceli konum"], "A", "kolay", "Tip3e", "görselli + kavram", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Mutlak konum paralel-meridyenle, göreceli konum çevreye göre anlatılır.", "Zeynep paralel ve meridyen değerlerini kullanmıştır; mutlak konumdur. Can Ankara'yı Türkiye'deki yerine ve bölgesine göre anlatmıştır; göreceli konumdur. Cevap A.",
           {"B": "Kavramlar yer değiştirmiştir.", "C": "Can koordinat kullanmamıştır.", "D": "Zeynep koordinat kullanmıştır."}, cizim=cz("konuşma balonları", "Zeynep ve Can", "kod (svg)")))

S.append(Q("Karadeniz'e kıyısı olan ülkelerin gemileri, İstanbul ve Çanakkale boğazlarından geçerek Akdeniz'e ve oradan dünya denizlerine ulaşır.\n\nBu boğazlar olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Karadeniz'in Akdeniz ile deniz yoluyla bağlantısının kesilmesi", "Karadeniz'in Pasifik Okyanusu'na doğrudan bağlanması", "Türkiye'nin güney yarım küreye geçmesi", "Karadeniz'deki ülkelerin sayısının artması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Boğazlar Karadeniz'i dünya denizlerine bağlayan tek su yoludur.", "Boğazlar olmasaydı Karadeniz Akdeniz'e bağlanamaz; Karadeniz ülkelerinin gemileri dünya denizlerine ulaşamazdı. Cevap A.",
           {"B": "Karadeniz'in Pasifik'le bağlantısı yoktur.", "C": "Yarım küre boğazlarla değişmez.", "D": "Ülke sayısı boğazlara bağlı değildir."}))

S.append(Q("Avrupa kıtasının kuzeyinde Arktik Okyanusu, batısında Atlas Okyanusu, güneyinde Akdeniz bulunur. Avrupa, doğuda Ural Dağları ile Asya'dan ayrılır. Güneydoğuda ise İstanbul ve Çanakkale boğazları Avrupa'yı Asya'dan ayırır.\n\nBu bilgilere göre aşağıdakilerden hangisi söylenebilir?",
           ["Avrupa'nın üç tarafı sularla çevrilidir ve doğuda Asya'ya karadan bağlıdır.", "Avrupa'nın dört tarafı okyanuslarla çevrilidir ve hiçbir kıtayla kara bağlantısı yoktur.", "Avrupa'nın güneyinde Hint Okyanusu, kuzeyinde ise Akdeniz bulunmaktadır.", "Avrupa, doğudaki Ural Dağları ile Afrika kıtasından ayrılmaktadır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "c",
           "Kıtaların göreceli konumu çevresindeki okyanus, deniz ve kıtalara göre özetlenir.", "Avrupa'nın kuzeyi, batısı ve güneyi sularla çevrilidir; doğuda Ural Dağları boyunca Asya ile karadan bağlantılıdır. Cevap A.",
           {"B": "Doğuda Asya ile kara bağlantısı vardır.", "C": "Güneyde Akdeniz, kuzeyde Arktik vardır.", "D": "Ural Dağları Avrupa'yı Asya'dan ayırır."}))

S.append(Q("İki denizi birbirine bağlayan doğal ve dar su yoluna ne ad verilir?",
           ["Boğaz", "Körfez", "Yarımada", "Ada"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Boğaz iki denizi bağlayan dar su yoludur.", "İstanbul ve Çanakkale boğazlarında olduğu gibi iki denizi bağlayan doğal dar su yollarına boğaz denir. Cevap A.",
           {"B": "Körfez denizin karaya doğru sokulduğu yerdir.", "C": "Yarımada üç tarafı sularla çevrili kara parçasıdır.", "D": "Ada dört tarafı sularla çevrili kara parçasıdır."}))

G[f"{T}_13"] = yatay_grafik("Kıtaların yaklaşık yüzölçümü", ["Asya", "Afrika", "Kuzey Amerika", "Güney Amerika", "Antarktika", "Avrupa", "Okyanusya"], [45, 30, 25, 18, 14, 10, 9], eksen="Milyon km²", xmax=50, adim=10)
S.append(Q("Grafikte kıtaların yaklaşık yüzölçümleri milyon km² olarak verilmiştir.\n\nTürkiye'nin güneyindeki kıtanın yüzölçümü, Türkiye'nin batısındaki kıtanın yüzölçümünün yaklaşık kaç katıdır?",
           ["3", "2", "4", "5"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Türkiye'nin güneyinde Afrika, batısında Avrupa vardır.", "Afrika 30, Avrupa 10 milyon km²'dir. 30 ÷ 10 = 3 kat. Cevap A.",
           {"B": "30, 10'un 3 katıdır.", "C": "Asya ile Avrupa karşılaştırılırsa yaklaşık 4,5 kat çıkar; soru Afrika'yı sorar.", "D": "30 ÷ 10 = 3'tür."}, cizim=cz("sütun grafiği", "Kıta yüzölçümleri", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Ege Denizi"), ("2", "Akdeniz"), ("3", "?"), ("4", "Atlas Okyanusu")], yon='yatay')
S.append(Q("Görseldeki akışta Ege Denizi'nden Atlas Okyanusu'na giden bir geminin geçtiği yerler sırasıyla gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Cebelitarık Boğazı", "İstanbul Boğazı", "Süveyş Kanalı", "Marmara Denizi"], "A", "orta", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "b",
           "Akdeniz, Cebelitarık Boğazı ile Atlas Okyanusu'na bağlanır.", "Akdeniz'in batı ucundaki Cebelitarık Boğazı, Akdeniz'i Atlas Okyanusu'na bağlar. Cevap A.",
           {"B": "İstanbul Boğazı Karadeniz ile Marmara arasındadır.", "C": "Süveyş Kanalı Akdeniz'i Kızıldeniz'e bağlar.", "D": "Marmara Denizi Ege'nin kuzeydoğusundadır."}, cizim=cz("akış", "Ege → Atlas", "kod (svg)")))

anahtar(S, "CABDACBADBCDAB")
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
