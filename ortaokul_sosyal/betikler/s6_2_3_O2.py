from s6_2_3_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V08", isaret=N(5), bant={0: ""}, isaret_ok=V08_OK)
S.append(OQ("Görselde Türkiye'den yapılan bir televizyon yayınının numaralarla gösterilen Türk devletlerine ulaştığı gösterilmiştir. Ekranda davul ve zurna çalınmaktadır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "1 ve 3 numaralı ülkelerin adlarını yazınız.", "1 Azerbaycan (2), 3 Kırgızistan (2).", 4, "a"),
             ("b", "Görseldeki çalışma hangi iş birliği alanına girer? Nedenini yazınız.", "Yayın (2); televizyon aracılığıyla Türk dünyasının müziğini ve kültürünü tanıtır (2).", 4, "a"),
             ("c", "Görseldeki yayının numaralı ülkelerdeki izleyicilere İKİ katkısını yazınız.", "Her doğru katkı 3 puan. Örnek: Türk dünyasının müziğini tanıma, haberlerden ve kültürden haberdar olma, ortak kelimeleri fark etme, halklar arasında yakınlık.", 6, "b")],
            "kolay", "K5", f"gorseller/{T}_01.svg", "harita", "Ortak yayınlar halkların birbirinin kültürünü tanımasını sağlar.", "", cizim=cz("ekran + harita", "Ortak yayın (V08)")))

G[f"{T}_02"] = tablo_svg(["Çalışma", "Başlangıç yılı", "Alanı"], [["TRT Avaz", "", ""], ["Büyük Öğrenci Projesi", "", ""], ["TÜRKSOY", "", ""]], genis=[420, 260, 300], ust="Merve'nin tablosu")
S.append(OQ("Merve, Türk Dünyası Kulübü için şu notları almıştır:\n\n\"Büyük Öğrenci Projesi 1992'de başladı; Türk devletlerinden gelen gençlere Türkiye'de okuma olanağı sağladı. TÜRKSOY 1993'te kuruldu; Türk dünyasının ortak mirasını koruyup tanıtıyor. TRT Avaz 2009'da yayına başladı; Türk dünyasına yönelik televizyon yayını yapıyor.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Merve'nin notlarındaki bilgileri görseldeki tabloya aktarınız.", "Büyük Öğrenci Projesi: 1992, eğitim. TÜRKSOY: 1993, kültür ve sanat. TRT Avaz: 2009, yayın. Her doğru hücre 1,5 puan.", 9, "b"),
             ("b", "Tablodaki çalışmaları başlangıç yılına göre eskiden yeniye sıralayınız.", "Büyük Öğrenci Projesi, TÜRKSOY, TRT Avaz (3).", 3, "a")],
            "kolay", "K3", f"gorseller/{T}_02.svg", "tablo", "Bilgiler bağlamından kopmadan tabloya dönüştürülebilir.", "", cizim=cz("boş tablo", "İş birlikleri", "kod (svg)")))

G[f"{T}_03"] = yatay_grafik("Kültür başkenti etkinliklerine katılan sanatçılar", ["Azerbaycan", "Kazakistan", "Kırgızistan", "Özbekistan", "Türkmenistan"], [45, 30, 25, 35, 20], eksen="Sanatçı sayısı", xmax=50, adim=10)
S.append(OQ("Grafikte Türkiye'deki bir şehrin Türk Dünyası Kültür Başkenti olduğu yıl, etkinliklere bazı Türk devletlerinden katılan sanatçıların sayısı verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Etkinliklere 25'ten fazla, 40'tan az sanatçı gönderen ülkeleri yazınız.", "Kazakistan (30) ve Özbekistan (35). Her biri 2 puan; koşulu sağlamayan her ülke için 1 puan düşülür (en az 0).", 4, "a"),
             ("b", "En çok sanatçı gönderen ülke ile en az sanatçı gönderen ülke arasındaki fark kaçtır? İşleminizi gösteriniz.", "Azerbaycan 45 − Türkmenistan 20 = 25 (işlem 2, sonuç 2).", 4, "a"),
             ("c", "Grafikteki veriyi, kültür başkenti etkinliğinin Türk dünyasına katkısını anlatan bir cümleye dönüştürünüz.", "Örnek: \"Kültür başkenti etkinliklerine beş Türk devletinden yüzlerce sanatçı katılarak ortak kültürü birlikte tanıttı.\" Veriyle tutarlı (2), katkıyı belirten (2).", 4, "b")],
            "orta", "K10", f"gorseller/{T}_03.svg", "grafik", "Grafikteki veriler koşullara göre karşılaştırılır.", "", cizim=cz("yatay sütun grafik", "Sanatçı sayıları", "kod (svg)")))

G[f"{T}_04"] = v03_adlar(["Dede", "Ali", "Elif", "Anne"])
S.append(OQ("Görselde bir aile parkta Nevruz'u kutlamaktadır.\n\nAli: \"Nevruz yalnızca Türkiye'de kutlanan bir bayramdır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ali'nin sözündeki hatayı yazınız ve sözü düzeltiniz.", "Hata: Nevruz yalnızca Türkiye'de kutlanmaz (2). Düzeltme: Nevruz'un başka Türk devletlerinde / Türk dünyasında da kutlanan ortak bir bayram olduğunu belirten cümle (4). Örnek: \"Nevruz Azerbaycan, Kazakistan ve Kırgızistan gibi Türk devletlerinde de kutlanır.\"", 6, "c"),
             ("b", "Dedenin, Ali'ye Nevruz'un ortak bir bayram olduğunu göstermek için verebileceği bir kanıt yazınız.", "Örnek: başka Türk devletlerinde de ateş yakılıp kutlanması, televizyonda farklı ülkelerin kutlamalarının gösterilmesi, Nevruz'un birden çok ülkenin ortak mirası sayılması (4).", 4, "a")],
            "kolay", "K2", f"gorseller/{T}_04.svg", "resim", "Nevruz Türk dünyasının ortak bayramıdır.", "", cizim=cz("sahne", "Nevruz (V03)")))

G[f"{T}_05"] = v11_adlar(["Ece", "Burak"])
S.append(OQ("Görselde okul bahçesinde düzenlenen Türk Dünyası Festivali'ni Ece ve Burak gezmektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görselde Türk dünyasının ortak kültür unsuru olan İKİ öğeyi daire içine alınız. Her birinin hangi alana (yaşam biçimi, el sanatı) örnek olduğunu yazınız.", "Otağ: yaşam biçimi (işaretleme 2 + alan 2). Kilim tezgâhı / kilim: el sanatı (işaretleme 2 + alan 2). Bayrak, okul binası ya da ağaç işaretlenirse puan verilmez.", 8, "a"),
             ("b", "Festivale eklenebilecek ortak bir kültür unsuru önerip nasıl sergileneceğini yazınız.", "Örnek: davul-zurna ile konser, çay ikramı köşesi, Dede Korkut hikâyesi anlatımı, Nevruz gösterisi (unsur 2, sergileme biçimi 2).", 4, "b")],
            "orta", "K15", f"gorseller/{T}_05.svg", "resim", "Okul etkinlikleri ortak kültürü tanıtmanın bir yoludur.", "", cizim=cz("sahne", "Okul festivali (V11)")))

S.append(OQ("TRT Avaz, Türk dünyasına yönelik yayın yapan bir televizyon kanalıdır. Kanal, Türk dünyasını tanıtan yeni programlar hazırlamak istemektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu kanal için İKİ program fikri yazınız. Her programın hangi ortak kültür unsurunu tanıtacağını belirtiniz.", "Her program fikri 2, tanıtacağı ortak unsur 2 puan. Örnek: Türk dünyası mutfağı programı (yemek ve çay kültürü), destan anlatıcıları programı (Dede Korkut, Manas), halk müziği yarışması (davul-zurna, kopuz).", 8, "b"),
             ("b", "Programlarınızdan birinin adını ve izleyiciyi davet eden kısa bir tanıtım cümlesini yazınız.", "Program adı (1), konuya uygun, ortak kültürü vurgulayan tanıtım cümlesi (3).", 4, "b")],
            "orta", "K7", None, "metin", "Ortak yayınlar Türk dünyasının kültürünü tanıtır.", ""))

G[f"{T}_07"] = tablo_svg(["Kavram", "Açıklama"], [["Nevruz", "Kışın başlangıcını kutlayan ortak bayram"], ["Manas", "Kazak Türklerinin destanı"], ["Otağ", "Hükümdarların kullandığı büyük, süslü çadır"], ["TÜRKSOY", "Türk dünyasının ortak kültür ve sanat teşkilatı"]], genis=[220, 700], ust="Defne'nin tablosu")
S.append(OQ("Defne, Türk dünyasının ortak kültürüyle ilgili bazı kavramları açıklayan bir tablo hazırlamıştır. Tabloda iki hata vardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Tablodaki iki hatayı bulunuz ve doğrusunu yazınız.", "Nevruz kışın değil ilkbaharın gelişini kutlayan ortak bayramdır (4). Manas Kazak değil, Kırgız Türklerinin destanıdır (4).", 8, "a"),
             ("b", "Tabloya \"Dede Korkut\" için doğru bir açıklama satırı ekleyiniz.", "Türk dünyasının ortak destan/hikâye mirası; 2018'de Azerbaycan, Kazakistan ve Türkiye'nin ortak başvurusuyla UNESCO listesine alınan hikâyeler (4).", 4, "c")],
            "orta", "K1", f"gorseller/{T}_07.svg", "tablo", "Kavramlar nesnel ve doğru biçimde açıklanmalıdır.", "", cizim=cz("hatalı tablo", "Kavramlar", "kod (svg)")))

G[f"{T}_08"] = balonlar([("Defne", "Kaynaktaki bilgi: \"TÜRKSOY her yıl bir şehri Türk Dünyası Kültür Başkenti seçer.\" Benim cümlem: \"Türk Dünyası Kültür Başkenti olacak şehir, her yıl TÜRKSOY tarafından belirlenir.\"", dict(kiz=True, giysi=PAL[1], sac=2))])
S.append(OQ("Görselde Defne, kaynaktaki bir bilgiyi anlamını değiştirmeden kendi cümlesiyle yeniden yazmıştır. Bu bir model örnektir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Siz de aşağıdaki bilgiyi anlamını değiştirmeden kendi cümlenizle yazınız:\n\"1992'de başlatılan Büyük Öğrenci Projesi, Türk devletlerinden gelen gençlere Türkiye'de yükseköğrenim olanağı sağlamıştır.\"", "Örnek: \"Türk devletlerinden gelen gençler, 1992'de başlayan Büyük Öğrenci Projesi sayesinde Türkiye'de yükseköğrenim görebilmiştir.\" Anlam korunmuş (5), kendi sözcükleri ve cümle yapısı (3). Bilgi eksiltilir ya da abartılırsa (\"bütün gençler\") en çok 3.", 8, "c"),
             ("b", "Yazdığınız cümlenin anlamı değiştirmediğini nasıl kontrol ettiğinizi bir cümleyle açıklayınız.", "Örnek: iki cümledeki kim, ne, nerede bilgilerini karşılaştırdım; bilgi ekleyip çıkarmadım (4).", 4, "c"),
             ("c", "Şu bilgiyi bir afiş sloganına dönüştürünüz: \"TRT Avaz, Türk dünyasının müziğini ve kültürünü tanıtır.\"", "Örnek: \"Türk dünyasının sesi ve kültürü TRT Avaz'da!\" Anlamı koruyan, kısa ve slogan biçiminde (4).", 4, "b")],
            "orta", "K18", f"gorseller/{T}_08.svg", "konuşma", "Bir bilgi yeniden ifade edilirken anlamı korunmalıdır.", "", cizim=cz("konuşma balonu", "Model aktarma", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
