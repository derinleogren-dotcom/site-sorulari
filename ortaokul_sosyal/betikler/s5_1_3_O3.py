from s5_1_3_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = vg("SB.5.1.3_V18", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(OQ("Görseldeki numaralı resimlerde farklı dayanışma örnekleri verilmiştir. 1. resimde bir müşteri bakkala, ihtiyaç sahibi biri için fazladan bir ekmeğin parasını ödemekte, 2. resimde köylüler bir komşunun evinin çatısını birlikte onarmak için toplanmakta, 3. resimde öğrenciler sınıf kumbarasında para biriktirmekte, 4. resimde depremden etkilenen bölgeye yardım ulaştırılmaktadır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her resimde gösterilen dayanışma örneğini adlandırınız.", "1: Askıda ekmek · 2: İmece · 3: Sınıf kumbarası / para biriktirme · 4: Afet yardımı. Her doğru ad 2 puan.", 8, "a"),
             ("b", "1. resimdeki uygulamanın, yardım alan kişinin onurunu nasıl koruduğunu açıklayınız.", "Ekmeği alan kişi, parasını kimin ödediğini bilmez; yardım eden ile yardım alan karşılaşmaz; kimse ihtiyacını başkalarına açıklamak zorunda kalmaz.", 7, "a")],
            "orta", "K7 + K4", f"gorseller/{T}_01.svg", "resim", "Geleneksel dayanışma uygulamaları yardım alanın onurunu korur.", "", cizim=cz("resim 2×2", "V18")))

G[f"{T}_02"] = vg("SB.5.1.3_V12", bant={0: "Kütüphaneci", 1: "Ece", 2: "Kerem", 3: "Zeynep"})
S.append(OQ("Görselde, öğrencilerin okul kütüphanesine kitap bağışladığı gün verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bağışlanacak kitaplar seçilirken dikkat edilmesi gereken İKİ ölçütü yazınız.", "Kitapların sağlam ve temiz olması, öğrencilerin yaşına uygun olması, sayfalarının eksiksiz olması, farklı türlerde olması vb. Her ölçüt 3 puan.", 6, "a"),
             ("b", "Bağışlanan kitapların daha çok öğrenciye ulaşması için bir öneri yazınız.", "Kitapları tanıtan bir pano hazırlamak, okuma saati düzenlemek, sınıflar arasında kitap değişimi yapmak vb.", 5, "ç"),
             ("c", "Kitap bağışı yapan öğrencilerin bu davranışıyla gösterdiği bir değeri yazınız.", "Paylaşma, yardımseverlik, duyarlılık, sorumluluk.", 4, "c")],
            "kolay", "K7", f"gorseller/{T}_02.svg", "resim", "Bilgi ve kitap paylaşımı da bir dayanışma biçimidir.", "", cizim=cz("resim", "V12: kütüphaneye kitap bağışı")))

G[f"{T}_03"] = vg("SB.5.1.3_V19", bant={0: "Dede", 1: "Zeynep", 2: "Nine", 3: "Emre"})
S.append(OQ("Görselde, bayramın ilk günü dedesini ve ninesini ziyaret eden Zeynep ile Emre verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bayram ziyaretlerinin toplumsal birliğe İKİ katkısını yazınız.", "Aile ve akraba bağlarının güçlenmesi, yaşlıların yalnızlığının azalması, küslerin barışması, sevgi ve saygının artması vb. Her katkı 3 puan.", 6, "b"),
             ("b", "Bayramda ziyaretine gidemediğiniz yaşlı bir komşunuz için neler yapabileceğinizi yazınız.", "Telefonla ya da görüntülü arayarak bayramını kutlamak, kapısına ikram bırakmak, bir kart yazmak vb.", 4, "ç"),
             ("c", "Siz de kendi ailenizde ya da çevrenizde bayramlarda sürdürülen bir paylaşma geleneğini yazınız.", "Öğrencinin çevresinden ikram, ziyaret, harçlık, kurban eti paylaşımı, ortak sofra gibi gerçekçi her örnek.", 5, "e")],
            "kolay", "K7 + K18", f"gorseller/{T}_03.svg", "resim", "Bayram gelenekleri sevgi, saygı ve dayanışma bağlarını güçlendirir.", "", cizim=cz("resim", "V19: bayram ziyareti")))

G[f"{T}_04"] = vg("SB.5.1.3_V03", bant={0: "Veli", 1: "Nine"})
S.append(OQ("Görselde, ihtiyaç sahibi öğrencilere kırtasiye almak için düzenlenen okul kermesi verilmiştir. Kermeste satılan ürünlerden bazılarının fiyatları şöyledir: kek dilimi 10 TL, sandviç 15 TL, meyve suyu 5 TL. Gün sonunda bu ürünlerden 20 kek dilimi, 12 sandviç ve 30 meyve suyu satılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu üç üründen elde edilen toplam geliri işlemle gösteriniz.", "20 × 10 = 200 TL, 12 × 15 = 180 TL, 30 × 5 = 150 TL; toplam 530 TL. Her doğru çarpım 1,5 puan, doğru toplam 1,5 puan.", 6, "e"),
             ("b", "Okul, gelire bağış kutusundaki 70 TL'yi de eklemiştir. Tanesi 50 TL olan kırtasiye setlerinden kaç tane alınabileceğini bulunuz.", "530 + 70 = 600 TL; 600 ÷ 50 = 12 set.", 4, "e"),
             ("c", "Kermes gelirinin nasıl harcandığının velilere ve öğrencilere duyurulmasının neden önemli olduğunu yazınız.", "Güven oluşturmak, bağış yapanların paranın amacına ulaştığını bilmesi, bir sonraki dayanışma etkinliğine katılımı artırmak. Yardım alanların adları duyurulmaz.", 5, "a")],
            "zor", "K8 + K10", f"gorseller/{T}_04.svg", "resim", "Dayanışma etkinliklerinin geliri amacına uygun ve açık biçimde kullanılmalıdır.", "", cizim=cz("resim", "V03: okul kermesi")))

G[f"{T}_05"] = kavram("Dayanışma", [("Ailede", "............"), ("Okulda", "............"), ("Mahallede", "............"), ("Afetlerde", "............")])
S.append(OQ("Görselde, \"Dayanışma\" kavramının merkezde olduğu bir şema verilmiştir. Şemanın her kolunda dayanışmanın görüldüğü bir yer ya da durum yazılıdır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Şemadaki noktalı yerlere, o yer ya da durumla ilgili birer dayanışma örneği yazınız.", "Ailede: ev işlerini paylaşmak, hasta aile bireyine bakmak · Okulda: kitap kampanyası, arkadaşa ders anlatmak · Mahallede: ortak sofra, yaşlı komşuya alışveriş · Afetlerde: yardım kolisi, kan bağışı, gönüllülük. Her doğru örnek 2 puan.", 8, "a"),
             ("b", "Yazdığınız örneklerden birini seçerek siz yapsaydınız nasıl uygulayacağınızı iki adımda yazınız.", "Seçilen örnekle tutarlı, sıralı iki uygulama adımı (örneğin 1. adım: arkadaşlarımla ihtiyaç listesi çıkarırım, 2. adım: kolileri hazırlayıp muhtarlığa teslim ederiz).", 6, "e")],
            "orta", "K3 + K7", f"gorseller/{T}_05.svg", "şema", "Dayanışma hayatın her alanında görülür.", "", cizim=cz("kavram şeması", "Dayanışma ve dört boş kol", "kod (svg)")))

G[f"{T}_06"] = vg("SB.5.1.3_V08")
S.append(OQ("Görselde, depremden sonra bir toplanma alanına gelen ailenin karşılandığı an verilmiştir. Görselde bir itfaiyeci, çadırlar, gıda kolisi ve yardım kamyonu bulunmaktadır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görseldeki itfaiyecinin ve yardım kamyonunun afet sonrasındaki görevlerini birer cümleyle yazınız.", "İtfaiyeci: insanları güvenli alana yönlendirmek, kurtarma çalışması yapmak. Kamyon: gıda, battaniye gibi yardımları bölgeye ulaştırmak. İtfaiyeci 4, kamyon 3 puan.", 7, "a"),
             ("b", "Afetten önce aile olarak dayanışma ve hazırlık için yapabileceğiniz İKİ şey yazınız.", "Deprem çantası hazırlamak, toplanma alanını öğrenmek, aile buluşma planı yapmak, komşularla iletişim listesi oluşturmak vb. Her doğru cevap 3 puan.", 6, "ç")],
            "orta", "K15 + K7", f"gorseller/{T}_06.svg", "resim", "Afetlerde dayanışma, hazırlık ve iş birliğiyle güçlenir.", "", cizim=cz("resim", "V08: toplanma alanı")))

S.append(OQ("5/A sınıfı, dönem sonunda yalnızca bir dayanışma faaliyeti yapabilecektir. İki seçenek vardır:\n\n1. seçenek: Köy okulundaki öğrencilere mektup yazıp kitap göndermek\n2. seçenek: Mahalledeki yaşlılar için huzurevinde bir gösteri hazırlamak\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi seçeneği tercih edersiniz? Tercihinizi ve gerekçenizi yazınız.\n\nTercihim: ______\nGerekçem: ______", "İki seçenek de kabul edilir. Seçenekle tutarlı, dayanışmanın yararına dayanan gerekçe (ör. kitaplar uzun süre kullanılır / yaşlıların yalnızlığı azalır) tam puan.", 7, "a"),
             ("b", "Sınıfta sizden farklı seçeneği savunan arkadaşlarınızla ortak bir karara varmak için ne yaparsınız?", "Gerekçeleri dinlemek, artı ve eksileri birlikte yazmak, oylama yapmak, iki seçeneği birleştirmeyi önermek (ör. mektuplarla birlikte yaşlılara da kart göndermek) vb.", 6, "d")],
            "orta", "K4", None, "metin", "Fikirlerin gerekçelendirilmesi ve müzakere, ortak kararın temelidir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
