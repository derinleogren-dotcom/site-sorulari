from s6_1_3_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = vv("V12", bant={0: "Arda", 1: "Can", 2: "Ayşe Hanım", 3: "Ece", 4: "Selin", 5: "", 6: ""})
S.append(OQ("Görselde bir sınıfta \"Teneffüslerde okul bahçesinde top oynanmalı mı?\" konusunda yapılan müzakere gösterilmiştir. Soldaki grup top oynanmasını, sağdaki grup ise oynanmamasını savunmaktadır. Balonlar boş bırakılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Müzakereyi yöneten kişiyi daire içine alınız ve bu kişinin müzakerede yapması gereken İKİ görevi yazınız.", "Ortadaki öğretmen (Ayşe Hanım) işaretlenir (2). Görevler: iki gruba eşit söz hakkı vermek, sırayla konuşmayı sağlamak, saygılı bir ortam sağlamak, görüşleri özetlemek. Her görev 2 puan.", 6, "ç"),
             ("b", "Boş balonlara iki grubun görüşünü birer gerekçeyle yazınız.", "Sol: \"Top oynansın; çocuklar hareket etmeli, enerji atmalı.\" Sağ: \"Oynanmasın; küçük öğrencilere top çarpıyor, kazalar oluyor.\" Her gerekçeli görüş 2 puan.", 4, "b"),
             ("c", "İki grubun görüşünü dikkate alan bir uzlaşı önerisi yazınız.", "Örnek: bahçenin bir bölümü top alanı olarak ayrılsın ya da top yalnızca belirli teneffüslerde ve belirli sınıflarca oynansın. 4 puan.", 4, "ç")],
            "orta", "K15", f"gorseller/{T}_01.svg", "resim", "Müzakerede taraflar eşit dinlenir ve uzlaşı aranır.", "", cizim=cz("sahne", "Sınıfta müzakere (V12)")))

G[f"{T}_02"] = vv("V03", bant={0: "Önce", 1: "Sonra"})
S.append(OQ("Görselde bir parkın düzenlemeden önceki ve sonraki hâli gösterilmiştir.\n\nBir öğrenci şu yorumu yapmıştır: \"Parktaki sorun çözülürken çevreye duyarlı bir yol seçilmiştir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu yorumu destekleyen İKİ kanıtı görselden yazınız.", "Önceki hâlde çöp torbaları yere bırakılmıştır, sonraki hâlde yoktur; çöpler için üç ayrı renkte geri dönüşüm kutusu konmuştur; kutuların renklerinin farklı olması atıkların türüne göre ayrıştırıldığını gösterir. Bunlardan herhangi ikisi, her kanıt 4 puan.", 8, "a"),
             ("b", "Bu parkta çöp dışında ele alınması gereken başka bir sorun olabilir mi? Görsellerden yararlanarak bir sorun yazınız ve bu sorun için bir öneri getiriniz.", "Örnek: önceki görseldeki sahipsiz kedinin bakımı (mama-su noktası, sahiplendirme); çöp atılmasını önleyecek uyarı levhası olmaması (levha, bilgilendirme); geri dönüşüm kutularının nasıl kullanılacağının bilinmemesi (kutuların üzerine açıklama). Görsele dayanan uygun her sorun kabul. Sorun 2, öneri 4 puan.", 6, "c")],
            "orta", "K13", f"gorseller/{T}_02.svg", "resim", "Bir sorun çözülürken çevredeki başka sorunlar da gözden kaçırılmamalıdır.", "", cizim=cz("önce/sonra", "Park (V03)")))

G[f"{T}_03"] = tablo_svg(["Sorun", "Kampanyada önerilen çözüm"], [["Sınıflarda ışıklar boşuna yanıyor.", "Son çıkan ışığı kapatsın kartları"], ["Kantinde plastik bardak çok kullanılıyor.", "Kantine yeni bir buzdolabı alınması"], ["Musluklar açık unutuluyor.", "Lavabolara hatırlatma etiketi"], ["Bahçede kâğıt çöpler var.", "Okulda sınav sayısının azaltılması"]], genis=[520, 480], ust="Çevre kulübünün kampanya planı")
S.append(OQ("Okulun çevre kulübü bir kampanya planı hazırlamıştır. Kulüp danışmanı öğretmen, planda iki çözümün sorunla ilgili olmadığını söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Sorunla ilgili olmayan iki çözümü belirleyiniz ve gerekçesini yazınız.", "Plastik bardak – buzdolabı (bardak kullanımını azaltmaz); bahçedeki kâğıtlar – sınav sayısını azaltmak (çöp sorunuyla ilgisi yok). Her satırı bulma 2, gerekçe 2 puan.", 8, "c"),
             ("b", "Bu iki sorun için uygun birer çözüm önerisi yazınız.", "Örnek: kendi bardağını/matarasını getirme, cam ya da porselen bardak kullanma; bahçeye kâğıt atık kutusu, sınıfların sırayla bahçe nöbeti. Her öneri 3 puan.", 6, "c")],
            "orta", "K1", f"gorseller/{T}_03.svg", "tablo", "Çözüm önerisi sorunun kendisine ve nedenine yönelik olmalıdır.", "", cizim=cz("tablo", "Hatalı kampanya planı", "kod (svg)")))

G[f"{T}_04"] = kartlar([("1", "Okul anketine katılan 120 öğrencinin 90'ı bu öneriyi destekliyor.", {}), ("2", "Bence bu öneri harika, herkes kabul etmeli.", {}), ("3", "Geçen yıl benzer uygulama yapan okulda israf yarıya indi.", {}), ("4", "Bunu sınıfın en çalışkan öğrencisi önerdi.", {}), ("5", "Kantin görevlisinin kayıtlarına göre her gün 40 ekmek atılıyor.", {}), ("6", "Herkes zaten böyle düşünüyor.", {})], sutun=3, numara=False, baslik="Bir öneriyi savunurken söylenenler")
S.append(OQ("Görselde okul meclisinde \"Kantinde isteyen öğrenciye yarım ekmek verilsin\" önerisini savunurken söylenen cümleler verilmiştir.\n\nKural: Veriye, kayda ya da örneğe dayanan gerekçeye G, kanıt içermeyen ifadeye X yazılır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kurala göre her kartı kodlayınız.", "1 G, 2 X, 3 G, 4 X, 5 G, 6 X. Her doğru kod 1 puan.", 6, "d"),
             ("b", "X ile kodladığınız kartlardan birini, öneriyi destekleyen kanıtlı bir gerekçeye dönüştürerek yeniden yazınız.", "Örnek: 2 → \"Öneri uygulanırsa kantindeki israf azalır; geçen ayki kayıtlara göre günde 40 ekmek atılıyor.\" Öneriyle ilgili bir gerekçe (4) ve bu gerekçeyi destekleyen veri, kayıt ya da örnek (4).", 8, "d")],
            "orta", "K9", f"gorseller/{T}_04.svg", "kart", "Öneriler veri, kayıt ve örneklerle savunulur.", "", cizim=cz("kartlar", "Altı ifade", "kod (svg)")))

G[f"{T}_05"] = balonlar([("Muhtar", "Mahallede gürültü var; çünkü bazı iş yerleri gece geç saate kadar açık. Kapanış saati belirlensin.", dict(yetiskin=True, giysi=PAL[0], sac=1)),
                         ("Öğretmen", "Gürültünün nedeni sürücülerin gereksiz korna çalması. Korna yasağı levhaları konsun.", dict(kiz=True, yetiskin=True, giysi=PAL[1], sac=2)),
                         ("Defne", "Binalarda ses yalıtımı yok. Yeni binalar yalıtımlı yapılsın.", dict(kiz=True, giysi=PAL[2], sac=3))])
S.append(OQ("Görselde mahalledeki gürültü sorunu hakkında üç kişinin görüşü verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görüşleri \"Kişi · Gördüğü neden · Önerdiği çözüm\" başlıklı bir tabloya aktarınız.", "Muhtar – iş yerlerinin geç saate kadar açık olması – kapanış saati; Öğretmen – gereksiz korna – korna yasağı levhası; Defne – ses yalıtımının olmaması – yeni binaların yalıtımlı yapılması. Her doğru satır 3 puan.", 9, "b"),
             ("b", "Üç görüşü karşılaştırarak hangi çözümün en kısa sürede uygulanabileceğini gerekçesiyle yazınız.", "Korna yasağı levhaları (ya da kapanış saati) kısa sürede uygulanabilir; yalıtım yalnızca yeni binalarda ve uzun sürede etkili olur. Seçim 2, gerekçe 5 puan.", 7, "ç")],
            "orta", "K3", f"gorseller/{T}_05.svg", "konuşma", "Farklı bakış açıları karşılaştırılarak çözümler düzenlenir.", "", cizim=cz("konuşma balonları", "Üç görüş", "kod (svg)")))

S.append(OQ("Sınıfınızda bir sorun müzakere edilecektir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Müzakerede uyulması gereken ÜÇ kural yazınız ve her kuralın neden önemli olduğunu birer cümleyle açıklayınız.", "Örnek kurallar: söz alarak konuşmak, karşıdakinin sözünü kesmemek, farklı görüşlere saygı göstermek, görüşü gerekçeyle desteklemek, kişiyi değil fikri eleştirmek, alınan karara uymak. Her kural 2, açıklama 2 puan (12). Kurallardan en az biri farklı görüşleri dinleme ya da saygı gösterme ile ilgiliyse 2 puan.", 14, "ç")],
            "orta", "K7", None, "metin", "Müzakere kurallara uyularak yapılır.", ""))

S.append(OQ("Zeynep'in okul meclisinde yaptığı konuşma aşağıda verilmiştir:\n\n\"Okul bahçesine su çeşmesi yapılmasını öneriyorum. Teneffüste su içmek için 200 öğrenci binaya giriyor ve koridorlar çok kalabalık oluyor. Ayrıca yaz aylarında bahçede susayan öğrenciler başının ağrıdığını söylüyor. Bazı arkadaşlarım çeşmenin pahalı olacağını söylüyor; ama okul-aile birliği masrafın yarısını karşılayabileceğini bildirdi.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de okulunuz ya da mahalleniz için bir öneri seçiniz ve aynı düzende bir savunma konuşması yazınız. Konuşmanızda öneri, İKİ gerekçe, bir karşı görüş ve bu karşı görüşe cevabınız yer almalıdır.", "Öneri (2), birinci gerekçe (3), ikinci gerekçe (3), karşı görüş (3), karşı görüşe uygun cevap (3).", 14, "d")],
            "zor", "K18", None, "metin", "Bir öneri gerekçelerle ve karşı görüşlere cevap verilerek savunulur.", ""))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
