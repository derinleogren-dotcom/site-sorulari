from s6_1_2_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V03", bant={0: "D: Dil", 1: "B: Bayramlar", 2: "G: Gelenekler", 3: "T: Ortak tarih"})
S.append(OQ("Şemanın merkezinde Türk bayrağı, dallarda ise toplumu bir arada tutan kültürel bağlar verilmiştir. Her dalın başında bir harf kodu vardır.\n\nÖrnekler: Malazgirt Meydan Muharebesi · Kurban Bayramı · Türkçe ninni ve maniler · Kına gecesi · Ulusal Egemenlik ve Çocuk Bayramı · Çanakkale Savaşı\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her örneği ait olduğu dalın harf koduyla kodlayınız.", "Malazgirt T; Kurban Bayramı B; Türkçe ninni ve maniler D (gelenek G de kabul); kına gecesi G; Ulusal Egemenlik ve Çocuk Bayramı B; Çanakkale T. Her doğru kod 1 puan.", 6, "a"),
             ("b", "G dalına kendi yörenizden bir örnek ekleyiniz ve bu örneğin insanları nasıl bir araya getirdiğini yazınız.", "Uygun bir gelenek (düğün, asker uğurlama, imece, Hıdrellez vb.) 3, bir araya getirme açıklaması 3 puan.", 6, "a")],
            "kolay", "K9", f"gorseller/{T}_01.svg", "şema", "Dil, bayramlar, gelenekler ve ortak tarih toplumu bir arada tutan kültürel bağlardır.", "", cizim=cz("şema", "Kültürel bağlar (V03)")))

G[f"{T}_02"] = vv("V04")
S.append(OQ("Görselde bir mahallenin parkında kurulan ortak sofra gösterilmiştir.\n\nBir öğrenci şu yorumu yapmıştır: \"Ortak sofralar farklı yaşlardan insanları bir araya getirir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu yorumu destekleyen İKİ kanıtı görselden yazınız.", "Sofranın çevresinde yaşlılar (dede, nine), yetişkinler ve küçük bir çocuk bir aradadır; önlüklü bir esnaf da sofraya katılmıştır; yemekler ortak sofrada paylaşılmaktadır. Her kanıt 4 puan.", 8, "a"),
             ("b", "Bu tür sofraların komşuluk bağlarına bir etkisini yazınız.", "Örnek: Komşular birbirini daha yakından tanır, dayanışma artar, yalnız yaşayanlar topluluğa katılır. 4 puan.", 4, "a")],
            "orta", "K13", f"gorseller/{T}_02.svg", "resim", "Ortak sofralar komşuluk ve dayanışma bağlarını güçlendirir.", "", cizim=cz("sahne", "Mahalle sofrası (V04)")))

G[f"{T}_03"] = v10("Cumhuriyet Kardeşlik Sofrası", "29 Ekim, saat 18.00", "Okul bahçesi")
S.append(OQ("Görselin solunda okul gazetesindeki bir haber, sağında ise bu haberden hazırlanan afiş taslağı gösterilmiştir. Haberin metni şöyledir:\n\n\"Okulumuzda 29 Ekim akşamı saat 18.00'de okul bahçesinde Cumhuriyet Kardeşlik Sofrası kurulacak. Sofrada öğrenciler şiir okuyacak, koro İstiklal Marşı'nı söyleyecek. Bütün veliler davetlidir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Haberde olup afişe aktarılmayan İKİ bilgiyi yazınız.", "Şenlikte yapılacaklar (şiir, koro, İstiklal Marşı); velilerin davetli olduğu. Her bilgi 3 puan.", 6, "b"),
             ("b", "Afişe eklenmek üzere, haberin anlamını değiştirmeyen kısa bir davet cümlesi yazınız.", "Örnek: \"Şiirler ve koromuzla kutlayacağımız sofraya bütün velilerimiz davetlidir.\" Haberdeki bilgiyle uyumlu, yeni bilgi eklemeyen cümle 4 puan.", 4, "b"),
             ("c", "Bu etkinliğin velileri ve öğrencileri ortak bir değerde nasıl buluşturduğunu yazınız.", "Örnek: Cumhuriyet'in ilanını birlikte kutlamak, farklı ailelerden insanlara ortak bir sevinç yaşatır. 4 puan.", 4, "a")],
            "orta", "K8", f"gorseller/{T}_03.svg", "belge", "Bilgi bir biçimden ötekine aktarılırken anlamı ve önemli ayrıntıları korunmalıdır.", "", cizim=cz("dönüştürme", "Haber → afiş (V10)")))

G[f"{T}_04"] = balonlar([("Elif", "Edirne'de yaşıyorum. Hıdrellez'de baharın gelişini komşularla birlikte kutlarız.", dict(kiz=True, giysi=PAL[1], sac=2)),
                         ("Arda", "Gaziantepliyim. Bayram sabahı bütün mahalle birbirini ziyaret eder.", dict(giysi=PAL[0], sac=1)),
                         ("Zeynep", "Erzurum'da şenliklerde atlı cirit oyununu bütün şehir birlikte izler.", dict(kiz=True, giysi=PAL[2], sac=3))])
S.append(OQ("Görselde üç öğrencinin yaşadıkları yerdeki gelenekleri anlattığı konuşmalar verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Konuşmalardaki bilgileri \"Öğrenci · Yöre · Gelenek ya da etkinlik\" başlıklı bir tabloya aktarınız.", "Elif – Edirne – Hıdrellez; Arda – Gaziantep – bayramlaşma (bayram ziyaretleri); Zeynep – Erzurum – atlı cirit. Her doğru satır 3 puan.", 9, "b"),
             ("b", "Üç geleneğin toplumsal birliğe ortak katkısını bir cümleyle yazınız.", "Örnek: Üçü de insanları aynı yerde ve aynı duyguda buluşturarak aralarındaki bağı güçlendirir. 5 puan.", 5, "a")],
            "orta", "K3", f"gorseller/{T}_04.svg", "konuşma", "Yöresel gelenekler farklı yerlerde yaşasa da insanları ortak duygularda buluşturur.", "", cizim=cz("konuşma balonları", "Üç öğrenci", "kod (svg)")))

S.append(OQ("Bir dergide şu cümle yer almıştır:\n\n\"Türkiye'nin her bölgesinde düğünlerde halk oyunları oynanır ve davul zurna çalınır.\"\n\nKaan bu cümleyi şöyle yeniden yazmıştır:\n\n\"Türkiye'deki düğünlerin en güzeli Karadeniz düğünleridir; çünkü orada halk oyunları oynanır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kaan'ın yeniden yazdığı cümlede yaptığı İKİ hatayı belirleyiniz.", "Kişisel yargı eklemiştir (\"en güzeli\"); anlamı değiştirmiş, \"her bölgede\" bilgisini tek bir bölgeye indirmiştir; davul zurna bilgisini atlamıştır; \"çünkü orada halk oyunları oynanır\" diyerek halk oyunlarını yalnızca Karadeniz'e özgüymüş gibi göstermiştir. Herhangi iki hata, her biri 3 puan.", 6, "c"),
             ("b", "Dergideki cümleyi anlamını değiştirmeden ve kişisel yorum eklemeden yeniden yazınız.", "Örnek: \"Ülkemizin bütün bölgelerindeki düğünlerde davul zurna eşliğinde halk oyunları oynanır.\" Bilgilerin tamamı 4, yorum olmaması 2 puan.", 6, "c")],
            "orta", "K2", None, "metin", "Yeniden ifadede anlam korunur, kişisel yorum eklenmez.", ""))

G[f"{T}_06"] = sutun_grafik("Okul kütüphanesine bağışlanan Türkçe kitap sayısı", ["Ekim", "Kasım", "Aralık", "Ocak"], [60, 90, 120, 150], eksen="Kitap sayısı", ymax=160, adim=20, deger_yaz=True)
S.append(OQ("Bir okulda \"Türkçemizi Okuyoruz\" kampanyası düzenlenmiş, öğrenciler ve veliler kütüphaneye kitap bağışlamıştır. Grafikte aylara göre bağışlanan kitap sayıları verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bağış sayısının her ay ne kadar arttığını bulunuz ve bu artış sürerse şubat ayında kaç kitap bağışlanacağını hesaplayınız.", "Her ay 30 artmıştır (3); şubat: 150 + 30 = 180 kitap (3).", 6, "a"),
             ("b", "Grafikteki bilgiyi kişisel yorum eklemeden bir cümleyle ifade ediniz.", "Örnek: Bağışlanan kitap sayısı ekimden ocağa her ay 30 artarak 60'tan 150'ye çıkmıştır. Sayıya dayanan ve yorum içermeyen cümle 3 puan.", 3, "c"),
             ("c", "Ortak dilimizde yazılmış kitapları paylaşmanın toplumsal birliğe bir katkısını yazınız.", "Örnek: Türkçe kitaplar ortak dilimizi güçlendirir, insanların aynı eserleri okuyup birbirini anlamasını kolaylaştırır. 3 puan.", 3, "a")],
            "orta", "K10", f"gorseller/{T}_06.svg", "grafik", "Ortak dil toplumu bir arada tutan en güçlü bağlardandır.", "", cizim=cz("sütun grafiği", "60-90-120-150", "kod (svg)")))

S.append(OQ("Sınıfınızdaki öğrencilerin farklı illerden geldiğini düşününüz.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Sınıfınızda toplumsal birliği güçlendirmek için ÜÇ etkinlik önerisi yazınız. Her önerinin hangi kültürel bağa ya da millî değere dayandığını belirtiniz.", "Örnek: yöresel yemek günü (gelenek), millî bayramda birlikte gösteri hazırlama (millî bayram/ortak tarih), sınıf kitaplığı ve okuma saati (ortak dil), ihtiyaç sahibine yardım kampanyası (yardımlaşma). Her öneri 2, dayandığı bağ 2 puan.", 12, "a")],
            "zor", "K7", None, "metin", "Farklılıklar ortak değerlerle birleşince toplumsal birlik güçlenir.", ""))

S.append(OQ("Aşağıdaki iki durumdan birini seçiniz:\n\n1. Mahallenize yeni taşınan bir aile\n2. Başka bir ilden sınıfınıza gelen yeni bir öğrenci\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Seçimim: ________\nBu kişilerin kendilerini topluluğa ait hissetmesi için yapabileceğim İKİ davranış: ________\nBu davranışların dayandığı gelenek ya da değer: ________\nBu davranışlar yapılmazsa ne olabilir? ________", "Seçim puanlanmaz. İki uygun davranış, örneğin hoş geldin ziyareti, okulu gezdirme, oyuna katma (3 + 3); dayandığı gelenek ya da değer, örneğin komşuluk, misafirperverlik, yardımlaşma (3); olası sonuç, örneğin yalnız ve dışlanmış hissetme (3).", 12, "a")],
            "orta", "K4", None, "metin", "Komşuluk ve misafirperverlik gelenekleri yeni gelenleri topluluğa katar.", ""))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
