from s5_2_2_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = vv("V04", isaret={0: "1", 1: "2", 2: "3"}, bant={0: "1. dönem", 1: "2. dönem", 2: "3. dönem"})
S.append(OQ("Görselde bir gölün ve çevresindeki evlerin üç farklı dönemdeki durumu gösterilmiştir. Mavi alan gölü, turuncu kutular evleri göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her dönemdeki ev sayısını yazınız.\n\n1. dönem: ____  2. dönem: ____  3. dönem: ____", "1. dönem: 2 · 2. dönem: 5 · 3. dönem: 9. Her doğru sayı 2 puan.", 6, "b"),
             ("b", "Dönemler ilerledikçe gölde nasıl bir değişim olmuştur?", "Göl küçülmüş, alanı daralmıştır.", 3, "b"),
             ("c", "Ev sayısındaki değişim ile göldeki değişim arasındaki ilişkiyi bir neden-sonuç cümlesiyle yazınız.", "Ev sayısı ve nüfus arttıkça gölün suyu daha çok kullanılmış (içme, sulama), bu yüzden göl küçülmüştür. Neden ve sonuç doğru bağlanmışsa tam puan.", 4, "ç"),
             ("ç", "Gölün küçülmesini önlemek için bir öneri yazınız.", "Suyu tasarruflu kullanmak, damla sulamaya geçmek, göl çevresine yapılaşmayı sınırlamak vb.", 3, "c")],
            "orta", "K10 + K13", f"gorseller/{T}_01.svg", "görsel", "Beşerî faaliyetler doğal unsurların zamanla değişmesine yol açabilir.", "", cizim=cz("üç dönem", "Göl küçülüyor, evler artıyor (V04)")))

G[f"{T}_02"] = vv("V08", bant={0: "Dede", 1: "Can"})
S.append(OQ("Görselde Can, dedesinin eski evlerinin fotoğrafına bakarak dedesiyle konuşmaktadır. Can ve ailesi bugün kentte bir apartman dairesinde yaşamaktadır. Can, ilindeki değişimi öğrenmek için dedesine şu soruyu sormuştur:\n\n\"Dede, sen çocukken bu evin çevresinde neler vardı, şimdi neler var?\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Can'ın sorusunu örnek alarak siz de yaşadığınız ildeki değişimi öğrenmek için büyüklerinize sorabileceğiniz ÜÇ soru yazınız.", "Değişimi (geçmiş-bugün karşılaştırması, neden veya sonuç) soran her uygun soru 2 puan. Örnek: Eskiden ilimize nasıl ulaşılırdı? Mahallemizde eskiden tarla var mıydı? Fabrikalar ne zaman kuruldu?", 6, "c"),
             ("b", "Fotoğraftaki evle bugün Can'ın yaşadığı ev arasındaki bir farkı yazınız.", "Fotoğraftaki ev taştan yapılmış, az katlı bir köy evidir; Can ise kentte çok katlı bir apartmanda yaşamaktadır. Doğru fark 3 puan.", 3, "b"),
             ("c", "Büyüklerden bilgi almanın, ildeki değişimi öğrenmeye nasıl katkı sağlayacağını açıklayınız.", "Büyükler geçmişi yaşadıkları için eski durumu anlatabilir; böylece geçmiş ve bugün karşılaştırılarak değişim ve nedenleri öğrenilir.", 5, "c")],
            "kolay", "K18 + K7", f"gorseller/{T}_02.svg", "görsel", "Değişimi öğrenmek için sözlü kaynaklardan (büyüklerin anlattıklarından) yararlanılabilir.", "", cizim=cz("sahne", "Dede ve Can, eski ev fotoğrafı (V08)")))

G[f"{T}_03"] = vv("V11", bant={0: "Geçmiş", 1: "Bugün"}, bant_kalin=True, yazi=KUZEY)
S.append(OQ("Görselde bir kasabanın geçmişteki ve bugünkü planı kuşbakışı gösterilmiştir. Turuncu kutular evleri, yeşil daireler ağaçları, mavi çizgi akarsuyu, gri şeritler yolları göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Akarsu kasabanın hangi kesiminden geçmektedir? Yön okundan yararlanarak yazınız.", "Güney kesiminden.", 3, "b"),
             ("b", "Kasabanın kuzeybatısındaki (sol üst) bölümde yaşanan değişimi yazınız.", "Ev sayısı artmış, ağaçların çoğu yok olmuştur.", 4, "b"),
             ("c", "Kasabada ev sayısının artmasının iki nedenini yazınız.", "Nüfusun artması, göç, iş imkânlarının artması, yol yapılması vb. Her doğru neden 2 puan.", 4, "a"),
             ("ç", "Bugün akarsuya çok yakın evler yapılmıştır. Bunun kasaba için doğurabileceği bir tehlikeyi yazınız.", "Akarsu taştığında evler sel ve taşkından zarar görebilir; akarsu kirlenebilir.", 3, "c")],
            "orta", "K5", f"gorseller/{T}_03.svg", "harita", "Planlar ve kuşbakışı çizimler, bir yerdeki değişimi karşılaştırmayı sağlar.", "", cizim=cz("kuşbakışı plan", "Kasaba geçmiş-bugün (V11)")))

G[f"{T}_04"] = vv("V15", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True)
S.append(OQ("Görselde bir ilin kıyı kesiminin önceki ve sonraki durumu verilmiştir. İlin belediye başkanı bu değişimle ilgili şöyle demiştir:\n\n\"Kıyımız artık ilimizin ekonomisine çok daha fazla katkı sağlıyor.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Belediye başkanının görüşünü görselden bir kanıtla destekleyiniz.", "Kıyıya liman (iskele) yapılmış, yük gemisi gelmektedir; deniz ticareti yapılmaktadır. Doğru kanıt tam puan.", 5, "c"),
             ("b", "Bu değişimin kıyıdaki doğal çevreye İKİ olumsuz etkisini yazınız.", "Kıyının doğal görünümü bozulmuş, kayalık ve kumsal alanlar azalmış, deniz kirlenebilir, deniz canlıları zarar görebilir. Her doğru etki 3 puan.", 6, "c"),
             ("c", "Kıyıdaki değişimden etkilenen bir meslek grubunu yazınız ve nasıl etkilendiğini açıklayınız.", "Örnek: Liman işçileri ve şoförler (iş imkânı arttı), balıkçılar (kirlilik nedeniyle av azalabilir). Meslek 2, açıklama 2 puan.", 4, "c")],
            "orta", "K13", f"gorseller/{T}_04.svg", "görsel", "Kıyı kesimlerindeki yapılaşma ekonomik olarak yarar sağlarken doğal çevreyi değiştirebilir.", "", cizim=cz("önce-sonra", "Kıyı → liman ve apartmanlar (V15)")))

G[f"{T}_05"] = vv("V19", bant={0: "Geçmişte", 1: "Bugün"}, bant_kalin=True)
S.append(OQ("Görselde bir köyde tarımın geçmişteki ve bugünkü durumu verilmiştir. Köyde yaşayan iki kişi bu değişimi şöyle yorumlamıştır:\n\nAyşe Hanım: \"Traktör sayesinde tarlalar daha kısa sürede sürülüyor, ürünler kamyonla hızla pazara gidiyor.\"\nOsman Bey: \"Makineler gelince tarlada çalışacak kişiye daha az ihtiyaç oldu, bazı gençler iş için kente gitti.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görseldeki değişime neden olan unsuru yazınız.", "Tarımda makine (traktör, kamyon) kullanılmaya başlanması / teknolojinin gelişmesi.", 3, "a"),
             ("b", "Ayşe Hanım ve Osman Bey'in yorumlarından hangisi değişimin olumlu, hangisi olumsuz sonucunu vurgulamaktadır? Gerekçesiyle yazınız.", "Ayşe Hanım olumlu (zaman kazanılır, ürün hızlı taşınır) · Osman Bey olumsuz (iş gücüne ihtiyaç azalır, göç olur). Her doğru eşleşme ve gerekçe 3 puan.", 6, "ç"),
             ("c", "Hangi yoruma daha çok katılıyorsunuz? Bir gerekçeyle açıklayınız.", "Gerekçeli her seçim kabul edilir.", 4, "c")],
            "orta", "K4", f"gorseller/{T}_05.svg", "görsel", "Teknolojik değişimler hem olumlu hem olumsuz sonuçlar doğurabilir.", "", cizim=cz("önce-sonra", "Kağnı → traktör, kamyon (V19)")))

G[f"{T}_06"] = kartlar([("Değişim 1", "Bir ilde yoğun yağışlar sonucu dere taştı, tarlaları su bastı.", {}), ("Değişim 2", "İlin girişine büyük bir alışveriş merkezi yapıldı, yüzlerce kişi iş buldu.", {}), ("Değişim 3", "Kuraklık nedeniyle bir gölün suyu çekildi.", {}), ("Değişim 4", "Köydeki toprak yol asfaltlandı.", {})], sutun=2, baslik="Bir ildeki değişimler")
S.append(OQ("Kartlarda bir ilde yaşanan dört değişim verilmiştir. Bir öğrenci değişimlerin nedenini ve sonucunu aşağıdaki kurala göre kodlamaktadır:\n\nNeden doğal ise D, beşerî ise B yazılır.\nSonuç olumlu ise (+), olumsuz ise (−) yazılır.\nÖrnek: \"Bir köye sağlık ocağı açıldı.\" → B (+)\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Dört değişimi kurala göre kodlayınız.\n\nDeğişim 1: ____  Değişim 2: ____  Değişim 3: ____  Değişim 4: ____", "1: D (−) · 2: B (+) · 3: D (−) · 4: B (+). Her doğru kod 2 puan.", 8, "a"),
             ("b", "Kodu \"B (−)\" olacak yeni bir değişim örneği yazınız.", "Örnek: Ormanlık alana fabrika kuruldu, ağaçlar kesildi. / Dereye atık su verildi. Doğru örnek tam puan.", 6, "ç")],
            "orta", "K9", f"gorseller/{T}_06.svg", "metin", "Değişimin nedeni doğal ya da beşerî, sonucu olumlu ya da olumsuz olabilir.", "", cizim=cz("bilgi kartları", "4 değişim kartı", "kod (svg)")))

G[f"{T}_07"] = karsilastir(("Elif'in notları", ["Değişimin nedeni: Kente yeni bir üniversite açıldı.", "Sonuç 1: Kente gelen öğrenci sayısı arttı.", "Sonuç 2: Kira fiyatları arttı.", "Sonuç 3: Kentin denize kıyısı oluştu."]), ("Öğretmenin uyarısı", ["Bir sonuç, verilen nedenle ilgili değildir.", "Bu sonucu bulup yerine doğru bir sonuç yazınız."]))
S.append(OQ("Görselde Elif'in bir ildeki değişimle ilgili aldığı notlar ve öğretmeninin uyarısı verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Elif'in notlarındaki hatalı sonucu bulup neden hatalı olduğunu açıklayınız.", "Sonuç 3 hatalıdır. Bir kentin denize kıyısı olması doğal konumuyla ilgilidir; üniversite açılması kıyı oluşturmaz. Hata 3, açıklama 3 puan.", 6, "ç"),
             ("b", "Hatalı sonucun yerine yazılabilecek doğru bir sonuç yazınız.", "Kentte yeni yurtlar, kafeler, kırtasiyeler açıldı; toplu taşıma seferleri arttı; esnafın geliri arttı vb.", 4, "ç"),
             ("c", "Üniversitenin açılmasıyla kentte değişen bir beşerî unsuru yazınız.", "Nüfus, konut, ulaşım, ticaret, eğitim imkânları vb.", 4, "b")],
            "orta", "K2", f"gorseller/{T}_07.svg", "belge", "Neden ile sonuç arasında mantıklı bir bağ kurulmalıdır.", "", cizim=cz("karşılaştırma kutusu", "Elif'in notları ve öğretmen uyarısı", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
