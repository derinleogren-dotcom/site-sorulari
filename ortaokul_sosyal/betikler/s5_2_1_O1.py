from s5_2_1_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vk("V17", "Y", bant={0: "Afyon", 1: "Aksaray", 2: "Ankara", 3: "Antalya", 4: "Eskişehir", 5: "Isparta", 6: "Karaman", 7: "Mersin", 8: "Niğde", 9: "Konya"}, bant_boy=28)
S.append(OQ("Haritada Konya ve komşu illeri gösterilmiştir.\n\nHaritayı inceleyerek aşağıdaki soruları cevaplayınız.",
            [("a", "Konya'nın kaç komşu ili vardır?", "9 komşu il.", 3, "a"),
             ("b", "Konya'nın kuzeyindeki ve güneybatısındaki komşu illeri yazınız.\n\nKuzeyinde: ______  Güneybatısında: ______", "Kuzeyinde: Ankara · Güneybatısında: Antalya. Her doğru cevap 2 puan.", 4, "a"),
             ("c", "Konya'nın denize kıyısı yoktur. Konya'dan Akdeniz kıyısına ulaşmak isteyen biri, Konya'nın hangi komşu illerinden geçebilir? İki il yazınız.", "Antalya veya Mersin. İkisi de yazılırsa tam puan; biri yazılırsa 2 puan.", 4, "a"),
             ("ç", "Haritadan yararlanarak Konya'nın göreceli konumunu iki cümleyle özetleyiniz.", "Örnek: Konya'nın denize kıyısı yoktur ve 9 komşu ili vardır. Kuzeyinde Ankara, güneyinde Karaman ve Mersin bulunur. Konum bilgisi içeren her doğru cümle 2 puan.", 4, "c")],
            "orta", "K5 + K10", f"gorseller/{T}_01.svg", "harita", "Bir ilin göreceli konumu; komşu illeri, yönleri ve denizlere uzaklığıyla anlatılır.", "", cizim=cz("yakın harita", "Konya ve 9 komşusu (V17)")))

G[f"{T}_02"] = vk("V10", "V10", bant={0: ["Bursa'nın göreceli konumu", "", "1. Kuzeyinde Marmara Denizi vardır.", "", "2. Batısında Balıkesir ili vardır.", "", "3. Doğusunda Bilecik ili bulunur.", "", "4. Güneyinde Kütahya ili vardır."]}, bant_boy=34)
S.append(OQ("Görselde, Can'ın Bursa'nın göreceli konumunu anlatmak için hazırladığı defter sayfası verilmiştir. Öğretmeni, Can'ın yazdıklarının doğru olduğunu söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Can, Bursa'yı anlatırken hangi iki tür bilgiden yararlanmıştır?", "Denize göre konum (Marmara Denizi) ve komşu illere göre konum (Balıkesir, Bilecik, Kütahya). Her doğru tür 2 puan.", 4, "a"),
             ("b", "Can'ın sayfasını örnek alarak siz de yaşadığınız ilin göreceli konumunu anlatan EN AZ DÖRT cümle yazınız.", "Öğrencinin ili için yön ve komşu il / deniz / göl / dağ / ulaşım yolu bilgisi içeren her doğru cümle 2 puan. Konum dışı bilgiler (yemek, nüfus, iklim) puan almaz.", 8, "c"),
             ("c", "İlinizi ortaya yazarak çevresindeki iki yeri (il, deniz, göl, dağ vb.) doğru yönlerine yerleştirdiğiniz basit bir şema çiziniz.", "İl ortada, kuzey yukarıda; iki yer doğru yönde gösterilmişse tam puan. Her doğru yerleştirilen yer 1 puan, yön oku veya K harfi 1 puan.", 3, "b")],
            "orta", "K18 + K7", f"gorseller/{T}_02.svg", "belge", "Göreceli konum; yön bilgisi ile denizler ve komşu iller kullanılarak anlatılır.", "", cizim=cz("defter sayfası", "Bursa (V10)")))

G[f"{T}_03"] = vk("V28", "Y", bant={0: "Çanakkale", 1: "Kırklareli", 2: "Tekirdağ", 3: "Edirne"}, bant_boy=28, yazi=[(290, 85, "BULGARİSTAN", 34), (230, 445, "YUNANİSTAN", 34)])
S.append(OQ("Haritada Edirne ve çevresi gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Edirne'nin kuzeyinde ve batısında hangi ülkeler vardır?\n\nKuzeyinde: ______  Batısında: ______", "Kuzeyinde: Bulgaristan · Batısında: Yunanistan. Her doğru cevap 2 puan.", 4, "a"),
             ("b", "Edirne'nin doğusundaki iki komşu ili yazınız.", "Kırklareli ve Tekirdağ. Her doğru il 2 puan.", 4, "a"),
             ("c", "Edirne'nin iki ülkeye sınır olmasının Edirne'de yaşayan insanların hayatına iki etkisini yazınız.", "Sınır kapılarından ticaret yapılması, yabancı turistlerin gelmesi, taşımacılığın gelişmesi, iş imkânlarının artması vb. Her doğru etki 2 puan.", 4, "c")],
            "orta", "K5 + K13", f"gorseller/{T}_03.svg", "harita", "Komşu ülkelere göre konum, sınır illerinde ticaret ve ulaşımı etkiler.", "", cizim=cz("yakın harita", "Edirne ve komşuları (V28)")))

G[f"{T}_04"] = vk("V18", "Y", bant={0: "Bayburt", 1: "Giresun", 2: "Gümüşhane", 3: "Rize", 4: "Trabzon"}, bant_boy=27)
S.append(OQ("Haritada Trabzon ve komşu illeri gösterilmiştir. Elif, Trabzon'un göreceli konumunu aşağıdaki gibi yazmıştır:\n\nKuzeyinde: Akdeniz\nDoğusunda: Rize\nBatısında: Gümüşhane\nGüneydoğusunda: Bayburt\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Elif'in yazdıklarında İKİ hata vardır. Hataları bulup doğrularını yazınız.", "Kuzeyinde Akdeniz değil Karadeniz vardır. Batısında Gümüşhane değil Giresun vardır (Gümüşhane güneydedir). Her hata ve doğrusu 4 puan.", 8, "a"),
             ("b", "Trabzon'un güneyindeki komşu ili yazınız.", "Gümüşhane.", 2, "a"),
             ("c", "Düzeltilmiş bilgileri kullanarak Trabzon'un göreceli konumunu üç cümleyle özetleyiniz.", "Kuzeyinde Karadeniz vardır. Doğusunda Rize, batısında Giresun bulunur. Güneyinde Gümüşhane, güneydoğusunda Bayburt vardır. Her doğru cümle yaklaşık 1–2 puan.", 4, "c")],
            "orta", "K1 + K5", f"gorseller/{T}_04.svg", "harita", "Göreceli konum, harita ile karşılaştırılarak doğru yönlerle yazılmalıdır.", "", cizim=cz("yakın harita", "Trabzon ve komşuları (V18)")))

S.append(OQ("Sınıfta Elif şöyle söylemiştir:\n\n\"Bir ilin göreceli konumu hep aynı cümleyle anlatılır. Örneğin Kayseri, hangi ile göre bakarsak bakalım, her zaman güneydedir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Elif'in görüşü doğru mudur? Gerekçesiyle yazınız.", "Doğru değildir. Göreceli konum, karşılaştırılan yere göre değişir. Kayseri bazı illerin güneyinde, bazı illerin kuzeyindedir. Gerekçeli cevap tam puan.", 6, "a"),
             ("b", "Kayseri'nin Yozgat'a göre ve Adana'ya göre yönünü yazınız.\n\nYozgat'a göre: ______  Adana'ya göre: ______", "Yozgat'a göre güneyde · Adana'ya göre kuzeyde. Her doğru cevap 2 puan.", 4, "a")],
            "orta", "K2", None, "metin", "Göreceli konum, bir yerin başka bir yere göre durumudur.", ""))

G[f"{T}_06"] = sutun_grafik("Trabzon'dan bazı illere kara yolu uzaklığı", ["Rize", "Gümüşhane", "Giresun", "Erzurum"], [75, 105, 130, 300], eksen="Uzaklık (km)", ymax=350, adim=50)
S.append(OQ("Grafikte Trabzon'dan bazı illere olan yaklaşık kara yolu uzaklıkları verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Grafiğe göre Trabzon'a en yakın ve en uzak illeri yazınız.", "En yakın: Rize (75 km) · En uzak: Erzurum (300 km). Her doğru cevap 2 puan.", 4, "a"),
             ("b", "Trabzon'dan Erzurum'a olan uzaklık, Rize'ye olan uzaklıktan kaç km fazladır? İşlemle gösteriniz.", "300 − 75 = 225 km. İşlem 2, sonuç 2 puan.", 4, "a"),
             ("c", "Grafikteki illerden biri Trabzon'un komşusu değildir. Bu ilin hangisi olduğunu grafikten bir kanıtla destekleyiniz.", "Erzurum. Diğer illere göre çok uzaktadır (300 km); komşu iller genellikle daha yakındır. Kanıtlı cevap tam puan.", 4, "c")],
            "orta", "K10 + K13", f"gorseller/{T}_06.svg", "grafik", "İller arası uzaklık da göreceli konum bilgisidir.", "", cizim=cz("sütun grafiği", "75, 105, 130, 300", "kod (svg)")))

G[f"{T}_07"] = vk("V29", "Y", bant={0: "Ağrı", 1: "Bitlis", 2: "Hakkari", 3: "Siirt", 4: "Şırnak", 5: "Van"}, yazi=[(1250, 640, "İRAN", 40), (650, 470, "Van Gölü", 30)])
S.append(OQ("Haritada Van ve çevresi gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Van'ın kuzeyindeki ve batısındaki komşu illeri yazınız.", "Kuzeyinde Ağrı · Batısında Bitlis. Her doğru cevap 2 puan.", 4, "a"),
             ("b", "Van'ın sınır komşusu olan ülkeyi ve bu ülkenin Van'a göre yönünü yazınız.", "İran · doğusunda. Her doğru cevap 2 puan.", 4, "a"),
             ("c", "Van'ın göreceli konumunu iki cümleyle özetleyiniz.", "Örnek: Van'ın doğusunda İran vardır. Van Gölü'nün kıyısında yer alır. Kuzeyinde Ağrı, batısında Bitlis, güneyinde Hakkari bulunur. Her doğru cümle 2 puan.", 4, "c")],
            "kolay", "K5", f"gorseller/{T}_07.svg", "harita", "Sınır illerinin göreceli konumu anlatılırken komşu ülkeler de belirtilir.", "", cizim=cz("yakın harita", "Van ve komşuları (V29)")))

G[f"{T}_08"] = vk("V08", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(OQ("Haritada Ankara turuncu renkle gösterilmiş, dört il numaralandırılmıştır. Bir öğrenci, illerin Ankara'ya göre yönlerini harflerle kodlamaktadır:\n\nK: kuzey · G: güney · D: doğu · B: batı\nÖrneğin Ankara'nın kuzeydoğusundaki bir il KD, güneybatısındaki bir il GB ile gösterilir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Haritadaki numaralı illerin Ankara'ya göre kodlarını yazınız.\n\n1: ____  2: ____  3: ____  4: ____", "1: KB · 2: KD · 3: GB · 4: D. İşaret ana yöne çok yakınsa yakın kod da kabul edilir (2: D, 3: G, 4: GD). Her doğru kod 2 puan.", 8, "b"),
             ("b", "Ankara'ya göre kodu G olacak bir il bulmak isteyen öğrenci, haritada Ankara'dan hangi yöne bakmalıdır? Açıklayınız.", "Ankara'nın aşağısına, yani güneyine bakmalıdır; pusula gülünde aşağı yön güneydir.", 2, "a")],
            "orta", "K9", f"gorseller/{T}_08.svg", "harita", "Ana ve ara yönler, illerin birbirine göre konumunu kısaca göstermeyi sağlar.", "", cizim=cz("harita", "Ankara ve 4 işaret (V08)")))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
