from s6_2_1_ortak import *
G = {}; S = []; T = "T03"
V06B = {0: "40° B", 1: "20° B", 2: "0°", 3: "20° D", 4: "40° D", 5: "40° K", 6: "20° K", 7: "0°", 8: "20° G", 9: "40° G"}

G[f"{T}_01"] = vv("V01", isaret=N11)
S.append(Q("Dünya haritasında kıtalar ve okyanuslar numaralandırılmıştır.\n\nAfrika'nın doğusunda, Asya'nın güneyinde ve Okyanusya'nın batısında yer alan okyanus hangi numarayla gösterilmiştir?",
           ["9", "8", "7", "4"], "A", "kolay", "Tip2b", "görselli + kodlama", "harita", f"gorseller/{T}_01.svg", "a",
           "Okyanusların göreceli konumu çevresindeki kıtalara göre belirlenir.", "9 numara Afrika ile Okyanusya arasında, Asya'nın güneyindeki Hint Okyanusu'dur. Cevap A.",
           {"B": "8 numara Atlas Okyanusu'dur; Afrika'nın batısındadır.", "C": "7 numara Pasifik Okyanusu'dur; Amerika'nın batısındadır.", "D": "4 numara Afrika kıtasıdır."}, cizim=cz("harita", "Dünya haritası (V01)")))

G[f"{T}_02"] = vv("V06", bant=V06B)
S.append(Q("Görseldeki koordinat ağında kırmızı yatay çizgi Ekvator'u, kırmızı dikey çizgi Başlangıç meridyenini göstermektedir. Ağ üzerinde dört renkli nokta vardır.\n\nHem kuzey hem doğu yarım kürede bulunan nokta hangisidir?",
           ["Yeşil nokta", "Sarı nokta", "Mor nokta", "Turuncu nokta"], "A", "orta", "Tip3b", "görselli + koordinat", "şema", f"gorseller/{T}_02.svg", "a",
           "Ekvator'un üstü kuzey, altı güney; Başlangıç meridyeninin sağı doğu, solu batı yarım küredir.", "Yeşil nokta Ekvator'un üstünde (20° K) ve Başlangıç meridyeninin sağında (20° D) bulunur. Cevap A.",
           {"B": "Sarı nokta kuzey ve batı yarım kürededir.", "C": "Mor nokta güney ve doğu yarım kürededir.", "D": "Turuncu nokta güney ve batı yarım kürededir."}, cizim=cz("koordinat ağı", "Dört nokta (V06)")))

G[f"{T}_03"] = vv("V09", isaret={i: str(i + 1) for i in range(6)}, bant={0: ""})
S.append(Q("Haritada Türkiye'yi çevreleyen denizler ve boğazlar numaralandırılmıştır.\n\nTürkiye'nin batısındaki deniz ile Marmara Denizi'ni bu denize bağlayan boğaz hangi numaralarla gösterilmiştir?",
           ["3 ve 5", "2 ve 6", "3 ve 6", "4 ve 5"], "A", "orta", "Tip2a", "görselli + harita", "harita", f"gorseller/{T}_03.svg", "a",
           "Çanakkale Boğazı Marmara Denizi'ni Ege Denizi'ne bağlar.", "Türkiye'nin batısındaki 3 numara Ege Denizi'dir. Marmara'yı Ege'ye bağlayan 5 numara Çanakkale Boğazı'dır. Cevap A.",
           {"B": "2 numara Akdeniz, 6 numara İstanbul Boğazı'dır.", "C": "6 numara İstanbul Boğazı'dır; Karadeniz'e açılır.", "D": "4 numara Marmara Denizi'dir."}, cizim=cz("harita", "Denizler ve boğazlar (V09)")))

G[f"{T}_04"] = v10_adlar(["Kaan", "Zeynep", "Öğretmen", "Emre"])
S.append(Q("Görselde öğretmen küre başında Türkiye'nin konumunu anlatmakta ve öğrencilerden Türkiye'nin konumunu özetlemelerini istemektedir. Öğrenciler şunları söylemiştir:\n\nKaan: \"Türkiye üç tarafı denizlerle çevrili, Asya ile Avrupa arasında bir ülkedir.\"\nZeynep: \"Türkiye 36°–42° kuzey paralelleri ve 26°–45° doğu meridyenleri arasındadır.\"\nEmre: \"Türkiye kuzey yarım kürededir ve Afrika'ya yakındır.\"\n\nHangi öğrencinin özeti yalnızca mutlak konum bilgisi içermektedir?",
           ["Zeynep", "Kaan", "Emre", "Kaan ve Emre"], "A", "orta", "Tip3k", "görselli + özetleme", "resim", f"gorseller/{T}_04.svg", "c",
           "Mutlak konum paralel ve meridyenlerle, göreceli konum çevreye göre belirtilir.", "Zeynep yalnızca paralel ve meridyen değerlerini söylemiştir; bu mutlak konumdur. Kaan göreceli konum, Emre hem mutlak (kuzey yarım küre) hem göreceli (Afrika'ya yakın) bilgi vermiştir. Cevap A.",
           {"B": "Kaan yalnızca göreceli konum bilgisi vermiştir.", "C": "Emre'nin \"Afrika'ya yakın\" bilgisi göreceli konumdur.", "D": "İkisi de göreceli konum bilgisi içerir."}, cizim=cz("sahne", "Sınıfta küre (V10)")))

G[f"{T}_05"] = vv("V11", isaret={7: "1", 8: "2", 1: "1", 2: "2", 3: "3", 4: "4", 5: "5", 6: "6"}, bant={0: "", 1: ["1 Karadeniz · 2 Akdeniz · 3 Ege Denizi", "4 Bulgaristan · 5 Suriye · 6 Irak"]}, kutu=[(560, 222, 130, 46, "39° K", True, 34), (410, 440, 130, 46, "35° D", True, 34)])
S.append(Q("Görselde Türkiye'nin konumu iki farklı biçimde gösterilmiştir. 1. haritada Türkiye'nin üzerinde 39° kuzey paraleli ile 35° doğu meridyeninin kesiştiği nokta işaretlenmiştir. 2. haritada ise Türkiye çevresindeki numaralı denizler ve komşu ülkelerle birlikte gösterilmiştir.\n\nBu iki harita sırasıyla hangi kavramları görselleştirmektedir?",
           ["1: Mutlak konum · 2: Göreceli konum", "1: Göreceli konum · 2: Mutlak konum", "1: Yön · 2: Ölçek", "1: Göreceli konum · 2: Göreceli konum"], "A", "orta", "Tip3e", "görselli + kavram", "harita", f"gorseller/{T}_05.svg", "b",
           "Mutlak konum koordinatlarla, göreceli konum çevredeki yerlerle gösterilir.", "1. harita bir noktayı paralel ve meridyen değerleriyle gösterir; mutlak konumdur. 2. harita Türkiye'yi denizlere ve komşularına göre gösterir; göreceli konumdur. Cevap A.",
           {"B": "Kavramlar yer değiştirmiştir.", "C": "Haritalar yön ya da ölçek göstermek için hazırlanmamıştır.", "D": "1. harita koordinat kullanır; mutlak konumdur."}, cizim=cz("2 panel", "Mutlak ve göreceli konum (V11)")))

G[f"{T}_06"] = tablo_svg(["Okyanus", "Göreceli konumu"], [["Atlas", "Avrupa ve Afrika ile Amerika kıtaları arasında"], ["Hint", "Afrika ile Okyanusya arasında"], ["Pasifik", "Asya ve Okyanusya ile Amerika kıtaları arasında"], ["Arktik", "Antarktika kıtasının çevresinde"]], genis=[260, 740], ust="Zeynep'in tablosu")
S.append(Q("Zeynep okyanusların göreceli konumlarını görseldeki tabloya yazmıştır.\n\nTablodaki hangi bilgi yanlıştır?",
           ["Arktik", "Atlas", "Hint", "Pasifik"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_06.svg", "a",
           "Arktik Okyanusu Kuzey Kutbu çevresinde, Güney Okyanusu Antarktika çevresindedir.", "Arktik Okyanusu Kuzey Kutbu'nun çevresindedir. Antarktika'nın çevresini Güney Okyanusu kuşatır. Cevap A.",
           {"B": "Atlas, Avrupa-Afrika ile Amerika arasındadır.", "C": "Hint, Afrika ile Okyanusya arasındadır.", "D": "Pasifik, Asya-Okyanusya ile Amerika arasındadır."}, cizim=cz("tablo", "Okyanus konumları", "kod (svg)")))

S.append(Q("İstanbul Boğazı ile ilgili bazı bilgiler şunlardır:\n\nI. Karadeniz'i Marmara Denizi'ne bağlar.\nII. Asya ile Avrupa kıtalarını birbirinden ayırır.\nIII. Ege Denizi'ni Akdeniz'e bağlar.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "kolay", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "İstanbul Boğazı Karadeniz ile Marmara arasında, Asya ile Avrupa'yı ayıran su yoludur.", "İstanbul Boğazı Karadeniz'i Marmara'ya bağlar ve iki kıtayı ayırır. Ege ile Akdeniz arasında bir boğaz yoktur; iki deniz doğrudan birleşir. Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

S.append(Q("Türkiye'nin sekiz kara komşusu vardır.\n\nAşağıdaki ülkelerden hangisi Türkiye'nin kara komşusu DEĞİLDİR?",
           ["Mısır", "Bulgaristan", "Irak", "Ermenistan"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Türkiye'nin kara komşuları Yunanistan, Bulgaristan, Gürcistan, Ermenistan, Azerbaycan (Nahçıvan), İran, Irak ve Suriye'dir.", "Mısır Afrika'dadır; Türkiye ile arasında Akdeniz vardır, kara sınırı yoktur. Cevap A.",
           {"B": "Bulgaristan kuzeybatı komşumuzdur.", "C": "Irak güneydoğu komşumuzdur.", "D": "Ermenistan doğu komşumuzdur."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = kartlar([("1", "Ekvator'a paralel olarak çizilir.", {}), ("2", "Kutup noktalarında birleşir.", {}), ("3", "Başlangıç değeri Ekvator'dur (0°).", {}), ("4", "0° olanı Greenwich'ten geçer.", {})], sutun=2, numara=False, baslik="Hayalî çizgiler")
S.append(Q("Görseldeki kartlarda paraleller ve meridyenlerle ilgili bilgiler karışık olarak verilmiştir.\n\nHangi kartlar meridyenlere aittir?",
           ["2 ve 4", "1 ve 3", "1 ve 2", "3 ve 4"], "A", "orta", "Tip3g", "görselli + sınıflama", "kart", f"gorseller/{T}_09.svg", "a",
           "Meridyenler kutuplarda birleşen yarım çemberlerdir; başlangıcı Greenwich'ten geçen meridyendir.", "Kutuplarda birleşmek ve başlangıcın Greenwich'ten geçmesi meridyenlerin özelliğidir. Ekvator'a paralel olmak ve başlangıcın Ekvator olması paralellerin özelliğidir. Cevap A.",
           {"B": "Bunlar paralellerin özellikleridir.", "C": "1. kart paralellere aittir.", "D": "3. kart paralellere aittir."}, cizim=cz("kartlar", "Paralel-meridyen", "kod (svg)")))

S.append(Q("Paralel ve meridyenler Dünya üzerinde çizildiği varsayılan hayalî çizgilerdir. Bir yerin konumu bu çizgilerin kesişimine göre belirtilebilir.\n\nParalel ve meridyenler kullanılmasaydı aşağıdakilerden hangisi zorlaşırdı?",
           ["Bir yerin mutlak konumunu kesin olarak belirtmek", "Bir yerin çevresindeki denizleri saymak", "Kıtaların biçimlerini çizmek", "Bir ülkenin komşularını sıralamak"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Mutlak konum paralel ve meridyenlerle belirtilir.", "Paralel ve meridyenler olmasaydı bir yerin koordinatlarını vermek, yani mutlak konumunu kesin olarak belirtmek zorlaşırdı. Diğerleri göreceli konum ya da harita çizimiyle ilgilidir. Cevap A.",
           {"B": "Denizler paralel-meridyen olmadan da sayılabilir.", "C": "Kıta biçimi çizimi koordinata bağlı değildir.", "D": "Komşular göreceli konumla belirtilir."}))

S.append(Q("Afrika kıtasının kuzeyinde Akdeniz, batısında Atlas Okyanusu, doğusunda Hint Okyanusu ve Kızıldeniz bulunur. Afrika, kuzeydoğuda Süveyş Kanalı ile Asya'dan ayrılır. Ekvator, Afrika'nın orta kesiminden geçer.\n\nBu bilgilere göre aşağıdakilerden hangisi söylenebilir?",
           ["Afrika'nın iki yarım kürede de toprakları vardır ve çevresi büyük ölçüde sularla kuşatılmıştır.", "Afrika'nın bütün toprakları güney yarım kürededir ve kıtanın Asya ile hiçbir bağlantısı bulunmamaktadır.", "Afrika kıtasının batısında Hint Okyanusu, doğusunda ise Atlas Okyanusu yer almaktadır.", "Afrika kıtası Ekvator'dan çok uzakta, Kuzey Kutbu'na yakın bir konumda bulunmaktadır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "c",
           "Kıtaların göreceli konumu çevresindeki okyanus, deniz ve kıtalara göre özetlenir.", "Ekvator Afrika'nın ortasından geçtiği için iki yarım kürede de toprakları vardır. Kuzeyde Akdeniz, batıda Atlas, doğuda Hint Okyanusu ve Kızıldeniz bulunur. Cevap A.",
           {"B": "Ekvator ortasından geçer; Süveyş bölgesinde Asya'ya yakındır.", "C": "Okyanusların yönleri yer değiştirmiştir.", "D": "Ekvator Afrika'dan geçer."}))

S.append(Q("Ekvator'a paralel olarak çizildiği varsayılan ve kutuplara doğru küçülen hayalî çemberlere ne ad verilir?",
           ["Paralel", "Meridyen", "Boğaz", "Kıta"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Paraleller Ekvator'a paralel çizilen hayalî çemberlerdir.", "Ekvator'a paralel çizilen ve kutuplara doğru küçülen hayalî çemberler paralellerdir. Cevap A.",
           {"B": "Meridyenler kutupları birleştiren yarım çemberlerdir.", "C": "Boğaz iki denizi bağlayan dar su yoludur.", "D": "Kıta büyük kara parçasıdır."}))

G[f"{T}_13"] = sutun_grafik("Okyanusların yaklaşık alanı", ["Pasifik", "Atlas", "Hint", "Güney", "Arktik"], [165, 106, 70, 20, 14], eksen="Milyon km²", ymax=180, adim=30, deger_yaz=True)
S.append(Q("Grafikte okyanusların yaklaşık alanları milyon km² olarak verilmiştir.\n\nGrafiğe göre aşağıdakilerden hangisi doğrudur?",
           ["Pasifik Okyanusu'nun alanı, Atlas ile Hint okyanuslarının alanları toplamından azdır.", "Hint Okyanusu, Atlas Okyanusu'ndan büyüktür.", "Arktik Okyanusu en büyük okyanustur.", "Güney Okyanusu ile Arktik Okyanusu'nun alanları eşittir."], "A", "orta", "Tip5a", "grafikli + yorum", "grafik", f"gorseller/{T}_13.svg", "a",
           "Okyanuslar alanlarına göre karşılaştırılabilir.", "Atlas ile Hint okyanuslarının toplamı 106 + 70 = 176 milyon km²'dir; Pasifik 165 milyon km² ile bundan azdır. Cevap A.",
           {"B": "Hint 70, Atlas 106 milyon km²'dir.", "C": "Arktik en küçük okyanustur.", "D": "Güney 20, Arktik 14 milyon km²'dir."}, cizim=cz("sütun grafiği", "Okyanus alanları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Karadeniz"), ("2", "İstanbul Boğazı"), ("3", "?"), ("4", "Çanakkale Boğazı"), ("5", "Ege Denizi")], yon='yatay')
S.append(Q("Görseldeki akışta Karadeniz'den Ege Denizi'ne giden bir geminin geçtiği yerler sırasıyla gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Marmara Denizi", "Akdeniz", "Kızıldeniz", "Hazar Denizi"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "b",
           "Boğazlar ve Marmara Denizi Karadeniz'i Ege Denizi'ne bağlar.", "Gemi İstanbul Boğazı'ndan geçerek Marmara Denizi'ne girer, sonra Çanakkale Boğazı'ndan Ege'ye çıkar. Cevap A.",
           {"B": "Akdeniz Ege'den sonra gelir.", "C": "Kızıldeniz bu yol üzerinde değildir.", "D": "Hazar Denizi kapalı bir denizdir; bu yol üzerinde değildir."}, cizim=cz("akış", "Karadeniz → Ege", "kod (svg)")))

anahtar(S, "CDABCABDBCADAC")
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
