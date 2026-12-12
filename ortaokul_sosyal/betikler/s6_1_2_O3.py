from s6_1_2_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = vv("V05", bant={0: "Dede", 1: "Baba", 2: "Ali", 3: "Kerem"})
S.append(OQ("Görselde dede, baba ve iki çocuktan oluşan bir aile millî takımın maçını birlikte izlemektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görselde millî duyguyu gösteren ögeyi daire içine alınız ve adını yazınız. Ardından millî maçlarda insanların millî duygularını gösterdiği BAŞKA bir davranış yazınız.", "Duvardaki Türk bayrağı (işaretleme ve ad, 3). Başka davranış: bayrak sallamak, millî takım forması giymek, İstiklal Marşı'nı birlikte söylemek vb. (3).", 6, "a"),
             ("b", "Görseldeki aile üyelerinin farklı kuşaklardan olduğunu göz önünde bulundurarak millî maçların farklı kuşaklar üzerindeki etkisini açıklayınız.", "Dede, baba ve çocuklar farklı kuşaklardandır (2); yaş farkına rağmen aynı takımı birlikte destekler, ortak heyecanı paylaşırlar (4); bu da kuşaklar arasındaki bağı güçlendirir (2).", 8, "a")],
            "kolay", "K15", f"gorseller/{T}_01.svg", "resim", "Millî duygular farklı kuşakları ortak heyecanda birleştirir.", "", cizim=cz("sahne", "Millî maç izleyen aile (V05)")))

G[f"{T}_02"] = vv("V09", bant=N4)
S.append(OQ("Görseldeki akışta, deprem bölgesinden gelen ailelerin yerleştiği bir mahallede yaşananlar dört simgeyle sırasıyla anlatılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Akışı \"Adım · Simge · Simgenin anlattığı durum\" başlıklı bir tabloya aktarınız.", "1 – bayrak – ortak değerlerimiz/millî birlik duygusu; 2 – koli – afetzedelere yardım, yardımlaşma; 3 – çay – komşuların bir araya gelip sohbet etmesi; 4 – sofra – mahallenin birlikte yemek yemesi, toplumsal birlik. Her doğru satır 2 puan.", 8, "b"),
             ("b", "Akıştaki sırayı bozmadan, akışı üç dört cümlelik kısa bir paragraf hâline getiriniz.", "Sıra korunmalı (2), her simgenin anlamı paragrafa yansımalı (2), akışla çelişen bilgi eklenmemeli (2). Simgeleri birbirine bağlayan uygun cümleler (örneğin \"Bunun üzerine komşular...\") kabul edilir.", 6, "b")],
            "orta", "K3", f"gorseller/{T}_02.svg", "şema", "Ortak değerler yardımlaşmayı, yardımlaşma da birliği güçlendirir.", "", cizim=cz("akış", "Bayrak → koli → çay → sofra (V09)")))

G[f"{T}_03"] = tablo_svg(["Millî bayram", "Hatırlattığı olay", "Yıl"], [["23 Nisan", "TBMM'nin açılması", "1920"], ["19 Mayıs", "Atatürk'ün Samsun'a çıkışı", "1919"], ["30 Ağustos", "Cumhuriyetin ilanı", "1922"], ["29 Ekim", "Cumhuriyetin ilanı", "1920"]], genis=[280, 470, 250], ust="Defne'nin tablosu")
S.append(OQ("Defne millî bayramlarımızı ve hatırlattığı olayları bir tabloya yazmıştır. Öğretmeni tabloda İKİ hata olduğunu söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Tablodaki iki hatayı bulunuz ve doğrusunu yazınız.", "30 Ağustos – Başkomutanlık Meydan Muharebesi'nin kazanılması (Büyük Zafer); 29 Ekim – yıl 1923. Her hatayı bulma 2, düzeltme 3 puan.", 10, "a"),
             ("b", "Millî bayramların her yıl hep birlikte kutlanmasının toplumsal birliğe bir katkısını yazınız.", "Örnek: Ortak tarihimizin önemli olaylarını hatırlatır ve bütün milleti aynı gün aynı coşkuda buluşturur. 4 puan.", 4, "a")],
            "orta", "K1", f"gorseller/{T}_03.svg", "tablo", "Millî bayramlar ortak tarihimizi hatırlatır ve birliği güçlendirir.", "", cizim=cz("tablo", "Hatalı bayram tablosu", "kod (svg)")))

G[f"{T}_04"] = balonlar([("Kerem", "Kültürel bağlar yalnızca aynı şehirde yaşayan insanları birleştirir.", dict(giysi=PAL[0], sac=1)),
                         ("Ece", "Bence öyle değil. Bir örnekle açıklayayım.", dict(kiz=True, giysi=PAL[1], sac=2))])
S.append(OQ("Görselde Kerem ile Ece'nin konuşması verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kerem'in görüşündeki hatayı açıklayınız.", "Kültürel bağlar farklı şehirlerde, hatta farklı ülkelerde yaşayan insanları da birleştirir; ortak dil, bayramlar ve ortak tarih bütün milleti kapsar. 6 puan (yalnızca \"yanlış\" demek 1).", 6, "a"),
             ("b", "Ece'nin yerine, farklı şehirlerde yaşayan insanları birleştiren kültürel bağlara İKİ örnek veriniz ve her birini açıklayınız.", "Örnek: millî bayramların bütün ülkede aynı gün kutlanması; afetlerde her ilden yardım gönderilmesi; Türkçenin her yerde ortak dil olması; yurt dışındaki Türklerin bayramları kutlaması. Örnek 2, açıklama 2 puan (×2).", 8, "a")],
            "orta", "K2", f"gorseller/{T}_04.svg", "konuşma", "Kültürel bağlar mekân sınırlarını aşarak bütün milleti birleştirir.", "", cizim=cz("konuşma balonları", "Kerem ve Ece", "kod (svg)")))

G[f"{T}_05"] = kartlar([("1", "Türk bayrağı", {}), ("2", "Kına gecesi", {}), ("3", "İstiklal Marşı", {}), ("4", "Bir kulübün renkleri", {}), ("5", "Halk oyunları", {}), ("6", "Market indirim afişi", {})], sutun=3, numara=False, baslik="Kartlar")
S.append(OQ("Görselde altı kart verilmiştir.\n\nKural: Millî değer ya da millî sembol olan karta M, gelenek ya da halk kültürü ögesi olan karta K, bunların hiçbiri olmayan karta X yazılır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kurala göre her kartı kodlayınız.", "1 M, 2 K, 3 M, 4 X, 5 K, 6 X. Her doğru kod 1 puan.", 6, "a"),
             ("b", "M ile kodladığınız kartlardan birinin ve K ile kodladığınız kartlardan birinin toplumsal birliğe katkısını birer cümleyle yazınız.", "Örnek: İstiklal Marşı törenlerde bütün milleti aynı duyguda buluşturur; kına gecesi akraba ve komşuları bir araya getirir. Her uygun cümle 5 puan.", 10, "a")],
            "orta", "K9", f"gorseller/{T}_05.svg", "kart", "Millî değerler ve gelenekler toplumu farklı yollarla bir arada tutar.", "", cizim=cz("kartlar", "Altı kart", "kod (svg)")))

S.append(OQ("Okulunuzda yapılan bir 29 Ekim Cumhuriyet Bayramı kutlamasını düşününüz.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Bu kutlamayı anlatan ÜÇ nesnel cümle yazınız. Ardından kutlamayla ilgili kişisel görüşünüzü bildiren BİR öznel cümle yazınız ve onu öznel yapan sözcüğün altını çiziniz.", "Gözlenebilir ya da doğrulanabilir bilgi veren üç cümle, örneğin \"Tören saat 10.00'da başladı.\", \"Koro İstiklal Marşı'nı söyledi.\" (3 × 3); kişisel görüş bildiren cümle (3) ve \"bence\", \"en güzel\" gibi sözcüğün belirlenmesi (2).", 14, "c")],
            "zor", "K7", None, "metin", "Nesnel ifadeler doğrulanabilir; öznel ifadeler kişisel görüş bildirir.", ""))

S.append(OQ("Bir öğrencinin haberden hazırladığı kısa duyuru örneği aşağıda verilmiştir:\n\nHaber: \"Belediye, 23 Nisan'da Atatürk Parkı'nda çocuklar için uçurtma şenliği düzenleyecek. Şenliğe bütün çocuklar katılabilecek.\"\nDuyuru: \"23 Nisan'da Atatürk Parkı'nda uçurtma şenliği! Bütün çocuklar davetli.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de aşağıdaki haberden aynı düzende kısa bir duyuru hazırlayınız. Ardından haberdeki hangi bilgileri duyurunuza aynen aktardığınızı bir cümleyle yazınız.\n\nHaber: \"Okulumuzun halk oyunları ekibi, 19 Mayıs'ta okul bahçesinde yöresel oyunlar gösterisi yapacak. Gösteriyi bütün veliler izleyebilecek.\"", "Duyuruda tarih (2), yer (2), etkinlik (2) ve kimlerin davetli olduğu (2) yer almalı; yeni ya da çelişen bilgi eklenmemeli (2). Anlamın korunduğunu gösteren açıklama, örneğin \"Haberdeki tarih, yer, etkinlik ve davetliler aynen duyuruda var.\" (4).", 14, "b")],
            "orta", "K18", None, "metin", "Bilgi kısaltılarak dönüştürülürken bağlamı ve anlamı korunmalıdır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
