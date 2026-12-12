from s6_2_1_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = v10_adlar(["Arda", "Elif", "Öğretmen", ""])
S.append(OQ("Görselde öğretmen küre başında Türkiye'nin konumunu anlatmaktadır. Öğrencilerden ikisi şunları söylemiştir:\n\nArda: \"Türkiye'nin konumunu anlatmak için derece değerlerini söylemek yeter. Hangi denizlere ya da ülkelere yakın olduğunu söylemeye gerek yoktur.\"\nElif: \"Bu iki tür bilgi birbirini tamamlar; ikisi de gereklidir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi öğrencinin görüşüne katılıyorsunuz? Gerekçesiyle açıklayınız.", "Elif (2). Gerekçe: mutlak konum yerin kesin yerini verir ama çevresiyle ilişkisini (denizlere kıyı, komşular, kıtalar arası olma) anlatmaz; göreceli konum bu ilişkiyi anlatır (4).", 6, "b"),
             ("b", "Türkiye'nin göreceli konumunun ulaşım ya da ticaret bakımından bir yararını yazınız.", "Örnek: üç tarafının denizlerle çevrili olması deniz ticaretini kolaylaştırır; Asya ile Avrupa arasında olması kara ve deniz yollarının Türkiye'den geçmesini sağlar. Yarar 3, gerekçe 3.", 6, "c"),
             ("c", "Küre üzerinde Türkiye'nin yerini bulmak için hangi iki hayalî çizgiden yararlanılacağını yazınız.", "Paraleller ve meridyenler (2 + 2); Ekvator ve Başlangıç meridyeni yazan öğrenciye de tam puan verilir.", 4, "a")],
            "orta", "K13", f"gorseller/{T}_01.svg", "resim", "Mutlak ve göreceli konum bilgileri birbirini tamamlar.", "", cizim=cz("sahne", "Sınıfta küre (V10)")))

G[f"{T}_02"] = yatay_grafik("Türkiye'nin kara sınırlarının yaklaşık uzunluğu", ["Suriye", "İran", "Irak", "Ermenistan", "Gürcistan", "Bulgaristan", "Yunanistan", "Azerbaycan"], [910, 560, 380, 330, 275, 270, 210, 18], eksen="Kilometre", xmax=1000, adim=200)
S.append(OQ("Grafikte Türkiye'nin kara komşularıyla olan sınırlarının yaklaşık uzunlukları verilmiştir. Azerbaycan ile sınır, Nahçıvan Özerk Cumhuriyeti üzerindendir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Türkiye'nin 300 km'den uzun kara sınırı olan komşularını yazınız.", "Suriye, İran, Irak, Ermenistan. Her biri 1 puan.", 4, "a"),
             ("b", "Bu komşulardan Türkiye'nin doğusunda olanları ve güneyinde ya da güneydoğusunda olanları ayrı ayrı yazınız.", "Doğu: İran, Ermenistan (2). Güneydoğu / güney: Suriye, Irak (2).", 4, "b"),
             ("c", "Türkiye'nin Avrupa kıtasındaki kara komşularını yazınız ve bu komşularla olan toplam sınır uzunluğunu hesaplayınız. Bu komşuların Türkiye'nin hangi yönünde olduğunu yazınız.", "Bulgaristan ve Yunanistan (2 + 2). 270 + 210 = 480 km (2). Kuzeybatı / batı (2).", 8, "c")],
            "orta", "K10", f"gorseller/{T}_02.svg", "grafik", "Komşu ülkeler Türkiye'nin göreceli konumunu oluşturan unsurlardandır.", "", cizim=cz("çubuk grafik", "Kara sınırları", "kod (svg)")))

G[f"{T}_03"] = kavram("Türkiye'nin göreceli konumu", [("Kıtalar", "Asya ile Avrupa arası"), ("Denizler", "Kuzeyinde Akdeniz"), ("Paraleller", "36°–42° kuzey"), ("Boğazlar", "İstanbul ve Çanakkale")])
S.append(OQ("Burak, Türkiye'nin göreceli konumu için görseldeki kavram haritasını hazırlamıştır. Öğretmeni haritada İKİ dalın hatalı olduğunu söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hatalı iki dalı belirleyiniz ve neden hatalı olduklarını açıklayınız.", "Denizler dalı: Türkiye'nin kuzeyinde Akdeniz değil Karadeniz vardır; Akdeniz güneydedir (4). Paraleller dalı: paralel değerleri mutlak konum bilgisidir, göreceli konum haritasına yazılamaz (4).", 8, "a"),
             ("b", "Hatalı dalların yerine yazılabilecek doğru bilgileri yazınız.", "Denizler: \"Kuzeyinde Karadeniz\" yazılması tam puan (3). Paraleller dalı yerine herhangi bir doğru göreceli konum dalı (3); örnek: Komşular – Yunanistan, Gürcistan, İran.", 6, "c")],
            "orta", "K1", f"gorseller/{T}_03.svg", "şema", "Göreceli konum çevredeki kıta, deniz, boğaz ve komşularla anlatılır.", "", cizim=cz("kavram haritası", "Hatalı göreceli konum haritası", "kod (svg)")))

G[f"{T}_04"] = kartlar([("1", "İstanbul Boğazı'nın iki yakasında kurulmuştur.", {}), ("2", "41° kuzey paraleline yakındır.", {}), ("3", "Marmara Denizi kıyısındadır.", {}), ("4", "29° doğu meridyenine yakındır.", {}), ("5", "Toprakları hem Asya'da hem Avrupa'dadır.", {}), ("6", "Kuzey yarım kürededir.", {})], sutun=3, numara=False, baslik="İstanbul'un konumu")
S.append(OQ("Görseldeki kartlarda İstanbul'un konumuyla ilgili bilgiler verilmiştir.\n\nKural: Mutlak konum bilgisi veren karta M, göreceli konum bilgisi veren karta G yazılır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kurala göre her kartı kodlayınız.", "1 G, 2 M, 3 G, 4 M, 5 G, 6 M. Her doğru kod 1 puan.", 6, "a"),
             ("b", "Kartlardaki bilgilerden yararlanarak İstanbul'un konumunu özetleyen, içinde hem M hem G bilgisi bulunan tek bir cümle yazınız.", "Örnek: İstanbul 41° kuzey paraleline yakın, toprakları hem Asya'da hem Avrupa'da olan bir şehirdir. M bilgisi 3, G bilgisi 3.", 6, "c")],
            "kolay", "K9", f"gorseller/{T}_04.svg", "kart", "Bir yerin konumu mutlak ve göreceli bilgilerle birlikte özetlenebilir.", "", cizim=cz("kartlar", "İstanbul'un konumu", "kod (svg)")))

G[f"{T}_05"] = balonlar([("Selim", "Pasifik Okyanusu, Avrupa ile Amerika kıtaları arasındadır. Atlas Okyanusu ise Asya ile Amerika kıtaları arasındadır.", dict(giysi=PAL[0], sac=1))])
S.append(OQ("Görselde Selim'in okyanuslarla ilgili söyledikleri verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Selim'in söyledikleri doğru mudur? Gerekçesiyle açıklayınız.", "Doğru değildir (2). Selim iki okyanusun konumunu karıştırmıştır: Avrupa ile Amerika arasında Atlas, Asya ile Amerika arasında Pasifik vardır (4).", 6, "b"),
             ("b", "Selim'in cümlelerini doğru biçimde yeniden yazınız ve Pasifik Okyanusu'nun diğer okyanuslardan farkını belirten bir bilgi ekleyiniz.", "Atlas Okyanusu Avrupa ve Afrika ile Amerika kıtaları arasındadır; Pasifik Okyanusu Asya ve Okyanusya ile Amerika kıtaları arasındadır (2 + 2). Pasifik en büyük okyanustur; \"en derin okyanustur\" da kabul (2).", 6, "c")],
            "kolay", "K2", f"gorseller/{T}_05.svg", "konuşma", "Okyanusların göreceli konumu çevresindeki kıtalara göre belirlenir.", "", cizim=cz("konuşma balonu", "Selim'in hatası", "kod (svg)")))

S.append(OQ("Aşağıda bir kıtayı anlatan bir bilmece verilmiştir:\n\n\"Ekvator beni ortadan keser, hem kuzeyde hem güneyde topraklarım vardır. Kuzeyimde Akdeniz beni Avrupa'dan ayırır. Batı kıyılarımda Atlas Okyanusu, doğu kıyılarımda Hint Okyanusu bulunur.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Tahminim: ________\nDayandığım İKİ ipucu: ________", "Afrika (2). Her doğru ipucu 2 puan (Akdeniz ile Avrupa'dan ayrılması, Atlas ile Hint arasında olması, Ekvator'un ortasından geçmesi).", 6, "a"),
             ("b", "Siz de bir okyanus için en az ÜÇ ipucu içeren bir bilmece yazınız. İpuçlarından en az biri mutlak, en az biri göreceli konum bilgisi olmalıdır.", "Okyanus adı ve ipuçlarının o okyanusa uyması (4). Mutlak konum ipucu (yarım küre, Ekvator'a göre konum vb.) 2. Göreceli konum ipucu (çevresindeki kıtalar) 2.", 8, "c")],
            "orta", "K4", None, "metin", "Kıta ve okyanuslar mutlak ve göreceli konum ipuçlarıyla tanınabilir.", ""))

G[f"{T}_07"] = tablo_svg(["Ülke", "Kıtası", "Kıyısı olduğu deniz/okyanus", "Yarım küre (K/G)"], [["Mısır", "", "", ""], ["Japonya", "", "", ""], ["Brezilya", "", "", ""]], genis=[220, 220, 330, 230], ust="Elif'in gezi tablosu")
S.append(OQ("Elif gezi günlüğüne şunları yazmıştır:\n\n\"İlk durağım Mısır'dı. Mısır, Afrika kıtasının kuzeydoğusunda, Akdeniz kıyısında bir ülkedir. Sonra Japonya'ya gittim. Japonya, Asya kıtasının doğusunda, Pasifik Okyanusu'ndaki adalardan oluşur. Son durağım Brezilya oldu. Brezilya, Güney Amerika kıtasının doğusunda, Atlas Okyanusu kıyısındadır. Ekvator bu ülkenin kuzey kesiminden geçer.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Günlükteki bilgileri görseldeki tabloya aktarınız. Yarım küre sütununa ülkenin topraklarının bulunduğu yarım küreyi ya da yarım küreleri yazınız.", "Mısır: Afrika, Akdeniz, K. Japonya: Asya, Pasifik Okyanusu, K. Brezilya: Güney Amerika, Atlas Okyanusu, K ve G (topraklarının büyük bölümü G). Günlükteki ya da başka doğru deniz/okyanus adı (Kızıldeniz, Japon Denizi vb.) kabul. Her doğru hücre 1 puan.", 9, "b"),
             ("b", "Japonya ile Brezilya'nın doğu-batı yarım küre bakımından farkını yazınız.", "Japonya doğu yarım kürede (2), Brezilya batı yarım kürededir (2).", 4, "a"),
             ("c", "Mısır'ın Türkiye'ye göre hangi yönde olduğunu ve iki ülke arasında hangi denizin bulunduğunu yazınız.", "Güneyde / güneybatıda (2); Akdeniz (1).", 3, "b")],
            "orta", "K3", f"gorseller/{T}_07.svg", "tablo", "Metindeki konum bilgileri tabloya aktarılarak düzenlenir.", "", cizim=cz("boş tablo", "Gezi tablosu", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
