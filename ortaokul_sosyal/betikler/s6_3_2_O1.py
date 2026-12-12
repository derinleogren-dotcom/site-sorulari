from s6_3_2_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = v11({}, merkez="İslam medeniyeti")
S.append(OQ("Görseldeki kavram haritasında simgeler alanları göstermektedir: kitap eğitim, usturlap bilim, terazi hukuk, hat çerçevesi sanat, cami mimari.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her simgenin yanındaki boş kutuya, İslam medeniyetinin o alandaki bir katkısını (eser, kurum ya da çalışma) yazınız. Simgede gösterilen nesneden farklı bir katkı yazmalısınız.", "Her doğru örnek 2 puan. Eğitim: medrese, Nizamiye Medreseleri, kütüphane, icazet. Bilim: rasathane, cebir (Harezmi), El-Kanun (İbn Sina), Beytülhikme. Hukuk: kadılık, yazılı hukuk kurallarına göre yargılama, kadı sicilleri. Sanat: tezhip, çini, minyatür. Mimari: kervansaray, darüşşifa, kubbe, Kubbetü's-Sahra. Simgenin kendisini (kitap, usturlap, terazi, hat, cami) yazan cevap puan almaz. Beytülhikme gibi birden fazla alana girebilen örnek, uygun bir alana yazılmışsa kabul edilir.", 10, "a"),
             ("b", "Yazdığınız örneklerden birinin neden o alanla ilişkili olduğunu bir cümleyle açıklayınız.", "Örnekle alan arasında doğru bir bağ (2). Örnek: Rasathanede gökyüzü gözlemleri yapıldığı için bilimle ilişkilidir.", 2, "b")],
            "orta", "K14", f"gorseller/{T}_01.svg", "şema", "İslam medeniyetinin katkıları farklı alanlarla ilişkilendirilebilir.", "", cizim=cz("kavram haritası", "Alanlar (V11)")))

G[f"{T}_02"] = vv("V09")
S.append(OQ("Görselde bir masanın üzerinde terazi, kitap ve bir belge bulunmaktadır. Bu görsel İslam medeniyetinin hukuk alanındaki katkılarını tanıtan bir panoda kullanılacaktır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "İslam medeniyetinde davalara bakıp karar veren görevlinin adını yazınız. Bu görevlinin işinin hukuk alanına katkısını görseldeki terazi simgesiyle ilişkilendirerek açıklayınız.", "Kadı (2). Kadı tarafları eşit tutarak, terazinin iki kefesi gibi adaletli karar vermeye çalışırdı; bu, adalet anlayışının gelişmesine katkıdır (4).", 6, "b"),
             ("b", "Bu görevlilerin davalara nasıl baktığını, görseldeki kitap ve belgeyle ilişkilendirerek açıklayınız.", "Kararlarını yazılı hukuk kurallarına (kitap: fıkıh kitapları, yazılı kurallar) dayandırır (3), verdikleri kararları belgeye (kadı sicili, mühürlü belge) yazıp kayıt altına alırdı (3).", 6, "c")],
            "orta", "K15", f"gorseller/{T}_02.svg", "resim", "Yazılı kurallar ve kayıt, adaletli yargının temelidir.", "", cizim=cz("kompozisyon", "Hukuk (V09)")))

G[f"{T}_03"] = vv("V02")
S.append(OQ("Görselde İslam bilginlerinin geliştirdiği usturlap gösterilmiştir.\n\nAli: \"Usturlap, İslam medeniyetinde bilimin günlük yaşamı kolaylaştırmak için de kullanıldığını gösterir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ali'nin yorumunu destekleyen İKİ kullanım alanı yazınız.", "Her doğru kullanım 3 puan: günün saatini belirleme, namaz vakitlerini belirleme, yön (kıble) bulma, yolcuların bulundukları yerin enlemini ve yönünü belirlemesi.", 6, "c"),
             ("b", "Günümüzde usturlabın yaptığı işlerden birini yapan bir araç yazınız ve bu iki araç arasında nasıl bir bağ kurulabileceğini açıklayınız.", "Araç (2): saat, pusula, GPS / navigasyon cihazı, açıölçer, gökyüzü haritası uygulaması. Bağ (4): ikisi de zaman, yön ya da konum belirlemeye yarar; eski bilim çalışmaları günümüz araçlarına temel olmuştur.", 6, "c")],
            "orta", "K13", f"gorseller/{T}_03.svg", "resim", "Bilimsel buluşlar günlük yaşamın ihtiyaçlarını karşılar.", "", cizim=cz("çizim", "Usturlap (V02)")))

G[f"{T}_04"] = v04_adlar()
S.append(OQ("Görselde Elif ve Can kütüphanede çalışmaktadır. Elif, bir katkıyı şu şemayla anlatmıştır. Bu bir model örnektir.\n\nKatkı: Rasathanelerdeki gözlemler → Alan: Bilim → Sonuç: Gök cisimleri düzenli gözlenmiş, takvimler ve yön bulma daha doğru yapılmıştır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de Elif'in modeline uygun olarak, bilim dışındaki alanlardan ve birbirinden farklı İKİ katkı için \"Katkı → Alan → Sonuç\" şeması yazınız.", "Her şema 6 puan: katkı (2), doğru alan (2), katkıyla tutarlı sonuç (2). Örnek: Nizamiye Medreseleri → Eğitim → Düzenli eğitim verildi, bilginler yetişti. Kervansaraylar → Mimari → Ticaret ve yolculuk güvenli hâle geldi. Elif'in örneğini tekrarlayan ya da bilim alanından olan şema puan almaz.", 12, "b")],
            "orta", "K18", f"gorseller/{T}_04.svg", "resim", "Katkılar alanlarıyla ve sonuçlarıyla birlikte değerlendirilir.", "", cizim=cz("sahne", "Kütüphane (V04)")))

G[f"{T}_05"] = tablo_svg(["Bilgin", "Alan", "Tanınan çalışması"], [["Harezmi", "Matematik", "Cebir alanındaki kitabı"], ["İbn Sina", "Mimari", "El-Kanun fi't-Tıb"], ["Biruni", "Astronomi, coğrafya", "Dünya'nın büyüklüğünü hesaplaması"], ["Farabi", "Felsefe, müzik", "Kubbetü's-Sahra'yı yapması"]], genis=[200, 300, 480], ust="Burak'ın tablosu")
S.append(OQ("Burak, İslam medeniyetinde yetişen bazı bilginlerle ilgili bir tablo hazırlamıştır. Tabloda iki hata vardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Tablodaki iki hatayı bulunuz ve her birinin doğrusunu yazınız.", "İbn Sina'nın alanı mimari değil tıp (ve felsefe)dir (4). Farabi Kubbetü's-Sahra'yı yapmamıştır; Farabi felsefe ve müzik eserleriyle tanınır / Kubbetü's-Sahra bir Emevi yapısıdır (4). Hatayı bulup düzeltmeyen cevap her hata için 2 puan alır.", 8, "a"),
             ("b", "Tablodaki bilginlerden birinin çalışmasının günümüze bir etkisini yazınız.", "Uygun etki (4): cebir bugün de okullarda öğretilir, \"algoritma\" sözcüğü Harezmi'den gelir; El-Kanun Avrupa'da yüzyıllarca okutulmuştur; Biruni'nin ölçümleri coğrafya ve astronomiye temel olmuştur.", 4, "c")],
            "orta", "K1", f"gorseller/{T}_05.svg", "tablo", "Bilgiler doğru bilgin ve alanla ilişkilendirilmelidir.", "", cizim=cz("hatalı tablo", "Burak'ın tablosu", "kod (svg)")))

S.append(OQ("Okulunuzda \"İnsanlığın ortak mirası\" sergisi düzenlenecektir. İslam medeniyetinden yalnızca bir katkı sergilenebilecektir. İki öneri vardır; bunlardan istediğinizi seçebilirsiniz:\n\n1. öneri: Beytülhikme'deki çeviri çalışmaları\n2. öneri: Kâğıt üretiminin Avrupa'ya yayılması\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Seçtiğim öneri: ________\nİlişkili olduğu alan: ________\nİnsanlığın ortak mirasına katkısı: ________\nGerekçem (bu katkının neden insanlığın ortak mirası sayıldığını ve günümüze bir etkisini yazınız):\n________\n________\n________", "Seçim puanlanmaz. Alan (3): çeviriler → bilim/eğitim; kâğıt → eğitim/bilim/kültür. Ortak mirasa katkısı (5): eski bilgilerin korunup geliştirilmesi ve Avrupa'ya ulaşması / kitapların çoğalması, bilginin yayılması. Gerekçe (8): somut bilgi verme (3), katkının neden ortak miras sayıldığını açıklama (3), günümüzle ilişki kurma (2).", 16, "c")],
            "orta", "K4", None, "metin", "İslam medeniyetinin katkıları insanlığın ortak mirasının parçasıdır.", ""))

S.append(OQ("İslam medeniyeti VII-XIII. yüzyıllar arasında pek çok alanda insanlığın ortak mirasına katkı sağlamıştır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Eğitim, bilim, hukuk, sanat ve mimari alanlarından ÜÇ farklı alanı seçiniz. Her alan için, 1. soruda yazdıklarınızdan farklı bir katkı yazınız ve bu katkının günümüzdeki bir izini belirtiniz.", "Her alan 4 puan: doğru katkı (1), günümüzdeki iz (3). Örnek: Eğitim: medreseler → üniversitelere benzer düzenli eğitim; Bilim: cebir → okullarda öğretilen matematik; Hukuk: yazılı kurallara dayalı yargı → mahkemeler; Sanat: hat ve tezhip → günümüzde süren geleneksel sanatlar; Mimari: kubbe, kervansaray → günümüze ulaşan yapılar.", 12, "c")],
            "orta", "K7", None, "metin", "Katkıların izleri günümüzde de görülür.", ""))

G[f"{T}_08"] = tablo_svg(["Eser ya da kurum", "Yüzyıl", "Alan"], [["Kurtuba Ulu Camii", "VIII", "Mimari"], ["Beytülhikme (Me'mun dönemi)", "IX", "Bilim"], ["Harezmi'nin cebir kitabı", "IX", "Bilim"], ["Nizamiye Medreseleri", "XI", "Eğitim"], ["Zehravi'nin cerrahi kitabı", "X", "Bilim (tıp)"], ["Meraga Rasathanesi", "XIII", "Bilim"]], genis=[400, 200, 300], ust="Sergi listesi")
S.append(OQ("Bir sergiye konulacak eser ve kurumlar tabloda verilmiştir. Sergi görevlisi şu kurallara göre seçim yapacaktır:\n\n• Eser ya da kurum IX. yüzyıl ya da sonrasına ait olmalı.\n• Alanı bilim olmalı.\n• Seçilen eser ve kurumların her biri farklı yüzyıla ait olmalı.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kurallara göre sergiye konulabilecek eser ve kurumları yazınız.", "IX. yüzyıldan Beytülhikme YA DA Harezmi'nin cebir kitabı (yalnızca biri), Zehravi'nin cerrahi kitabı (X), Meraga Rasathanesi (XIII). Her doğru seçim 2 puan; IX. yüzyıldan iki eser seçen ya da kurala uymayan seçim yapan öğrenciden her biri için 2 puan düşülür (en az 0).", 6, "b"),
             ("b", "Elenen eser ve kurumların hangi kurala uymadığını yazınız.", "Kurtuba Ulu Camii: VIII. yüzyıla aittir ve alanı mimaridir (2). Nizamiye Medreseleri: alanı eğitimdir (2). Seçilmeyen IX. yüzyıl eseri: aynı yüzyıldan yalnızca bir eser seçilebilir (2).", 6, "b")],
            "orta", "K10", f"gorseller/{T}_08.svg", "tablo", "Katkılar zaman ve alan bakımından sınıflandırılabilir.", "", cizim=cz("tablo", "Sergi listesi", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
