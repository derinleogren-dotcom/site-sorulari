from s5_1_1_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vv("V04", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(OQ("Görselde Elif'in bir gününden dört an numaralandırılmıştır: 1 mutfakta annesiyle, 2 sınıfta öğretmeniyle, 3 parkta arkadaşı Defne'yle, 4 salonda dedesiyle.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her numaralı anda Elif'in dâhil olduğu grubu ve bu gruptaki rolünü yazınız.", "1 aile – kız (evlat); 2 okul/sınıf – öğrenci; 3 arkadaş grubu – arkadaş; 4 aile – torun. Her doğru grup-rol çifti 2 puan.", 8, "a"),
             ("b", "Hangi iki numaralı anda Elif aynı gruptadır? Bu iki anda rolünün neden farklı olduğunu açıklayınız.", "1 ve 4 (aile) (2). Aynı grupta farklı kişilerle farklı ilişkileri vardır: annesine göre kızı, dedesine göre torunudur (2).", 4, "b")],
            "orta", "K10", f"gorseller/{T}_01.svg", "resim", "Kişi gün içinde farklı gruplarda farklı roller üstlenir; aynı grupta da birden fazla rolü olabilir.", "", cizim=cz("4 panel", "Elif'in günü (V04)")))

G[f"{T}_02"] = vv("V05", bant={0: "Aile", 1: "Okul", 2: "Futbol takımı", 3: "Kitap kulübü"})
S.append(OQ("Şemada Elif'in dâhil olduğu dört grup gösterilmiştir.\n\nŞemaya bakarak aşağıdaki tabloyu doldurunuz.\n\nGrup | Elif'in bu gruptaki rolü | Elif bu gruba nasıl dâhil olmuştur? (doğuştan / zorunlu olarak / kendi isteğiyle)",
            [("a", "Tablonun dört satırını doldurunuz.", "Aile – kız (evlat; kardeşi varsa abla/kardeş da kabul) – doğuştan; Okul – öğrenci – zorunlu olarak; Futbol takımı – oyuncu (sporcu) – kendi isteğiyle; Kitap kulübü – üye – kendi isteğiyle. Her satır 2 puan (rol 1, dâhil olma yolu 1).", 8, "a"),
             ("b", "Elif bu gruplardan hangilerinden kendi kararıyla ayrılabilir? Nedenini açıklayınız.", "Futbol takımı ve kitap kulübü (2); bu gruplara kendi isteğiyle katılmıştır, aileden ve okuldan (zorunlu eğitim) kendi kararıyla ayrılamaz (2).", 4, "c")],
            "orta", "K3", f"gorseller/{T}_02.svg", "şema", "Kişi bazı gruplara doğuştan ya da zorunlu olarak, bazılarına kendi isteğiyle dâhil olur.", "", cizim=cz("kavram haritası", "Elif'in grupları (V05)")))

G[f"{T}_03"] = vv("V13")
S.append(OQ("Tabloda üç öğrencinin dâhil olduğu gruplar ✓ ile işaretlenmiştir. Satırlar yukarıdan aşağıya Ali (turuncu tişörtlü), Zeynep (mavi kazaklı) ve Emre (çizgili tişörtlü); sütunlar soldan sağa aile, okul, futbol takımı ve resim kursudur.\n\nKural: Kişinin doğuştan ya da zorunlu olarak dâhil olduğu gruplar \"Z\", kendi isteğiyle katıldığı gruplar \"İ\" harfiyle kodlanır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kurala göre her öğrencinin gruplarını kodlayınız.", "Ali: aile Z, okul Z, futbol İ · Zeynep: aile Z, okul Z, resim İ · Emre: aile Z, okul Z, futbol İ, resim İ. Her öğrenci 2 puan.", 6, "a"),
             ("b", "Üç öğrencinin ortak olarak dâhil olduğu gruplar hangileridir? Bu grupların kodları neden aynıdır?", "Aile ve okul (2). Bu gruplara herkes doğuştan ya da zorunlu olarak dâhil olur (2).", 4, "b"),
             ("c", "Emre'nin diğerlerinden fazla rol üstlenmesinin bir nedenini yazınız.", "Kendi isteğiyle daha fazla gruba (hem futbol hem resim) katılmıştır. 2 puan.", 2, "b")],
            "orta", "K9", f"gorseller/{T}_03.svg", "tablo", "Gruplara katılma yolu, kişinin o gruptaki rolüyle ilişkilidir.", "", cizim=cz("işaret tablosu", "Üç öğrenci × dört grup (V13)")))

G[f"{T}_04"] = vv("V14", bant=V14K)
S.append(OQ("Görsel, 5/B sınıfının görev panosudur. Görevleri sınıf öğretmeni belirleyip panoya asmıştır. Her kartta bir öğrenci ve o hafta sorumlu olduğu işi gösteren bir nesne vardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Panodaki nesnelere bakarak her öğrencinin bu haftaki görevini yazınız.", "Defne: su/matara (sınıf bitkilerini sulama, su sorumlusu ya da sürahi/şişeleri doldurma); Can: kitaplar (sınıf kitaplığı sorumlusu); Elif: kalemlik (kırtasiye/malzeme sorumlusu); Ali: sabun (temizlik/hijyen sorumlusu). Nesneyle uyumlu her görev 1,5 puan.", 6, "a"),
             ("b", "Bu görevler hangi yolla edinilmiştir? Bu yolla edinilen bir rolün, kendi isteğiyle edinilen bir rolden farkını yazınız.", "Görevlendirmeyle (2). Görevi kişi değil öğretmen belirler; kişi istese de istemese de görevi yerine getirmekle sorumludur (2).", 4, "b"),
             ("c", "Öğrencilerden biri görevini yapmazsa sınıf bundan nasıl etkilenir?", "O iş yapılmaz, sınıfın düzeni bozulur ya da yük başkalarına kalır. 2 puan.", 2, "c")],
            "orta", "K8", f"gorseller/{T}_04.svg", "belge", "Grup içindeki görevler grubun düzenini sağlar.", "", cizim=cz("görev panosu", "Sınıf görev panosu (V14)")))

G[f"{T}_05"] = tablo_svg(["Grup", "Rol", "Rolün edinilme yolu"], [["Aile", "Torun", "Seçimle"], ["Okul meclisi", "Sınıf temsilcisi", "Seçimle"], ["Futbol takımı", "Kaleci", "Doğuştan"], ["Kitap kulübü", "Üye", "Kendi isteğiyle"]], genis=[300, 330, 370], ust="Arda'nın tablosu")
S.append(OQ("Arda, bazı grupları, bu gruplardaki birer rolü ve rollerin edinilme yolunu tabloya yazmıştır. Öğretmeni tabloda iki hata olduğunu söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hatalı iki satırı belirleyiniz ve doğru biçimde yazınız.", "Aile – torun – doğuştan (4); futbol takımı – kaleci – görevlendirmeyle (antrenör belirler) ya da kendi isteğiyle (4). Hatayı bulma 2, düzeltme 2 puan.", 8, "a"),
             ("b", "Okul meclisindeki sınıf temsilcisi rolünün seçimle edinilmesinin sınıfa bir yararını yazınız.", "Sınıf kendi isteklerini en iyi iletecek kişiyi kendisi belirler; temsilci sınıfın görüşlerini taşır. 4 puan.", 4, "b")],
            "kolay", "K1", f"gorseller/{T}_05.svg", "tablo", "Rollerin edinilme yolları farklıdır.", "", cizim=cz("tablo", "Hatalı rol tablosu", "kod (svg)")))

S.append(OQ("Can şöyle demiştir:\n\n\"Bir insan aynı anda yalnızca bir grubun üyesi olabilir. Örneğin ben okula gittiğim için artık yalnızca okulumun üyesiyim.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Can'ın görüşü doğru mudur? Gerekçesiyle açıklayınız.", "Doğru değildir (2). Kişi aynı anda birçok grubun (aile, okul, kulüp, mahalle) üyesidir; okula gitmek aile üyeliğini bitirmez (4).", 6, "b"),
             ("b", "Can'ın aynı anda dâhil olabileceği İKİ grubu ve bu gruplardaki rollerini yazınız.", "Örnek: aile – kardeş/evlat; mahalle – komşu; spor kulübü – sporcu; sınıf – öğrenci. Her grup-rol 3 puan.", 6, "a")],
            "kolay", "K2", None, "metin", "Kişi aynı anda birden fazla grubun üyesidir.", ""))

G[f"{T}_07"] = vv("V06", bant={0: "Evde", 1: "Okulda"})
S.append(OQ("Görselde Ali'nin iki farklı anı gösterilmiştir. Solda evde küçük kardeşi Kerem'e kitap okumakta, sağda sınıfta öğretmenini dinlemektedir.\n\nBir öğrenci şu yorumu yapmıştır: \"Ali'nin rolü ve sorumlulukları bulunduğu gruba göre değişir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu yorumu destekleyen İKİ kanıtı görselden yazınız.", "Evde ağabeydir, kardeşine kitap okuyarak ona yardım eder ve yol gösterir (4). Okulda öğrencidir, öğretmenini dinler ve öğrenir (4).", 8, "b"),
             ("b", "Yorumu destekleyen bir örneği kendi hayatınızdan yazınız.", "Kişinin iki farklı gruptaki iki farklı rolünü ve sorumluluğunu içeren örnek 6 puan (yalnızca grup adı 3).", 6, "c")],
            "orta", "K13", f"gorseller/{T}_07.svg", "resim", "Rol, kişinin grup içindeki yeri ve bu yerin gerektirdiği sorumluluklardır.", "", cizim=cz("karşılaştırma", "Ali evde ve okulda (V06)")))

S.append(OQ("Zeynep'in yazdığı örnek aşağıda verilmiştir:\n\n\"Okulumda sınıf başkanıyım. Bu rolü seçimle edindim. Sorumluluğum, sınıfımızın isteklerini öğretmenimize iletmektir.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de dâhil olduğunuz İKİ farklı grup için aynı düzende üçer cümle yazınız. Ardından bu iki rolden birini yapmazsanız grubunuzun nasıl etkileneceğini bir cümleyle açıklayınız.", "Her grup için: grup ve rol (2), edinilme yolu doğru (2), role uygun sorumluluk (2) → 2 × 6 = 12. Rol yapılmadığında grubun etkilenişi (2).", 14, "c")],
            "zor", "K18", None, "metin", "Her rolün bir edinilme yolu ve sorumlulukları vardır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
