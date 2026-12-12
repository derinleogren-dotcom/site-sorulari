from s5_1_3_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vg("SB.5.1.3_V14")
S.append(OQ("Ali, Zeynep, Emre ve Elif bir yardım kampanyasında dört farklı görev üstlenecektir: kumbarayı takip etmek, koli hazırlamak, afiş boyamak ve kolileri dağıtmak. Her öğrenci yalnız bir görev alacaktır. Tablodaki satırlar yukarıdan aşağıya Ali, Zeynep, Emre ve Elif'i; sütunlar soldan sağa kumbara, koli, afiş ve dağıtım görevlerini gösterir. ✓ öğrencinin o görevi aldığını, ✗ almadığını belirtir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Tabloya göre her öğrencinin üstleneceği görevi yazınız.\n\nAli: ______  Zeynep: ______  Emre: ______  Elif: ______", "Ali: kumbarayı takip etmek · Zeynep: kolileri dağıtmak · Emre: koli hazırlamak · Elif: afiş boyamak. Her doğru eşleştirme 2 puan.", 8, "c"),
             ("b", "Görevlerin bu şekilde paylaştırılmasının grup çalışmasına bir yararını yazınız.", "İşlerin karışmaması, herkesin sorumluluk alması, işin daha hızlı ve düzenli bitmesi, kimsenin dışarıda kalmaması vb.", 4, "c")],
            "orta", "K10 + K7", f"gorseller/{T}_01.svg", "tablo", "Grup çalışmasında görevler, herkesin bir işi üstleneceği biçimde paylaştırılır.", "", cizim=cz("mantık tablosu", "V14")))

G[f"{T}_02"] = vg("SB.5.1.3_V09")
S.append(OQ("Görselde, sınıflarında yapılacak yardım kampanyasını planlamak için toplanan dört öğrenci verilmiştir. Öğrencilerin konuşma balonları boş bırakılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Balonlara, sınıfınızda yapılabilecek DÖRT farklı yardım kampanyası önerisi yazınız.", "Kitap toplama, gıda kolisi, sokak hayvanlarına mama, huzurevi ziyareti, fidan dikimi, kırtasiye yardımı, oyuncak toplama vb. Birbirinden farklı her uygun öneri 2 puan.", 8, "ç"),
             ("b", "Bu önerilerden hangisinin uygulanacağına karar vermek için grubun izleyebileceği bir yol yazınız.", "Herkesin gerekçesini dinleyip oylama yapmak, önerileri birleştirmek, ihtiyacı en çok olan konuyu seçmek, öğretmene danışmak vb. Ortak karara götüren her yol kabul edilir.", 5, "d")],
            "kolay", "K7 + K4", f"gorseller/{T}_02.svg", "resim", "Fikir üretme ve ortak karar verme dayanışma faaliyetlerinin başlangıcıdır.", "", cizim=cz("konuşma balonları", "V09: dört boş balon")))

G[f"{T}_03"] = vg("SB.5.1.3_V05")
S.append(OQ("Görseldeki akış şemasında bir yardım kampanyasının aşamaları resimlerle gösterilmiştir. Resimlerin altındaki kutular boş bırakılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her resmin altındaki boş kutuya, o aşamada yapılan işi yazınız.", "1 ampul: kampanya fikrini bulma · 2 defter: plan / görev dağılımı · 3 koli: bağışları toplama ve kolileme · 4 kamyon: ihtiyaç sahiplerine ulaştırma · 5 hediye: teşekkür ve değerlendirme. Her doğru kutu 2 puan. Anlamca uygun ifadeler kabul edilir (2. kutu: plan, araştırma ya da kayıt; 4. kutu: taşıma, teslim; 5. kutu: teşekkür, sevinç, değerlendirme).", 10, "e"),
             ("b", "Bu aşamalardan biri atlanırsa kampanyanın amacına ulaşamayacağını düşündüğünüz aşamayı gerekçesiyle yazınız.", "Örnek: Dağıtım; yardım ulaştırılmazsa toplanan bağışlar işe yaramaz. / Plan; görevler belirlenmezse iş karışır. Gerekçeli her uygun cevap kabul edilir.", 3, "a")],
            "orta", "K3 + K4", f"gorseller/{T}_03.svg", "şema", "Bir dayanışma fikri, planlı aşamalarla eyleme dönüştürülür.", "", cizim=cz("akış şeması", "V05: beş boş kutu")))

G[f"{T}_04"] = vg("SB.5.1.3_V21", bant={0: "Depremden hemen sonra", 1: "Yardımlar ulaştıktan sonra"})
S.append(OQ("Görselde, depremde evi hasar gören bir babayla kızının depremden hemen sonraki ve yardımlar ulaştıktan sonraki durumu verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "İki resim arasındaki değişimi bir cümleyle yazınız.", "Önce hasarlı binanın önünde çaresiz bekleyen aile, sonra çadıra, gıda kolisine ve yardım kamyonuna kavuşmuştur. Benzer anlamdaki cevaplar kabul edilir.", 4, "a"),
             ("b", "Bu değişimde rol oynayan iki kişi ya da kurum yazınız.", "AFAD, Kızılay, belediye, gönüllüler, komşular, okullar, yardım gönderen vatandaşlar vb. Her doğru cevap 2 puan.", 4, "b"),
             ("c", "Depremden etkilenen insanlara destek olmak için okulunuzda yapılabilecek bir çalışma öneriniz.", "Yardım kolisi kampanyası, moral mektupları yazma, kırtasiye ve oyuncak toplama, kumbara açma vb.", 4, "ç")],
            "kolay", "K13 + K7", f"gorseller/{T}_04.svg", "resim", "Afetlerde dayanışma insanların temel ihtiyaçlarını karşılar.", "", cizim=cz("önce/sonra", "V21")))

S.append(OQ("Mert, sınıfta şöyle söylemiştir:\n\n\"Ben daha çocuğum, harçlığım da çok az. Bu yüzden yardımlaşma ve dayanışma faaliyetlerine katkı sağlayamam.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Mert'in görüşü doğru mudur? Gerekçesiyle yazınız.", "Doğru değildir. Dayanışmaya yalnızca parayla değil zaman, emek ve bilgiyle de katkı sağlanabilir; çocuklar da gücü ölçüsünde katılabilir. Gerekçeli cevap tam puan.", 7, "a"),
             ("b", "Mert'in para harcamadan katkı sağlayabileceği İKİ yol yazınız.", "Afiş hazırlamak, kolileri taşımak, arkadaşına ders anlatmak, yaşlı komşunun alışverişine yardım etmek, fidan dikmek, huzurevi ziyaretine katılmak vb. Her doğru yol 3 puan.", 6, "ç")],
            "orta", "K2", None, "metin", "Herkes gücü ölçüsünde, zamanı ve emeğiyle dayanışmaya katılabilir.", ""))

G[f"{T}_06"] = vg("SB.5.1.3_V10", bant={0: "= 15 TL"}, bant_kalin=True)
S.append(OQ("Ali, Zeynep, Emre ve Can, köy okuluna kitap almak için sınıflarının kumbarasına para atmıştır. Resimli grafikte satırlar yukarıdan aşağıya Ali, Zeynep, Emre ve Can'a aittir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her öğrencinin kumbaraya attığı parayı yazınız.\n\nAli: ____ TL  Zeynep: ____ TL  Emre: ____ TL  Can: ____ TL", "Ali 4 × 15 = 60 TL · Zeynep 6 × 15 = 90 TL · Emre 3 × 15 = 45 TL · Can 5 × 15 = 75 TL. Her doğru cevap 1 puan.", 4, "e"),
             ("b", "Kumbaradaki parayla tanesi 45 TL olan kitaplardan en çok kaç tane alınabileceğini işlemle gösteriniz.", "Toplam 60 + 90 + 45 + 75 = 270 TL (2 puan). 270 ÷ 45 = 6 kitap (2 puan).", 4, "e"),
             ("c", "Kumbaraya farklı miktarlarda para atılmıştır. Bu durumu dayanışma açısından değerlendiriniz.", "Herkes gücü ölçüsünde katkı sağlar; katkının miktarı değil katılmak önemlidir; küçük katkılar birleşince büyük bir yardım olur.", 4, "c")],
            "zor", "K9 + K10", f"gorseller/{T}_06.svg", "grafik", "Küçük katkıların toplamı büyük bir dayanışmaya dönüşür.", "", cizim=cz("resimli grafik", "V10: 4, 6, 3, 5 simge")))

G[f"{T}_07"] = vg("SB.5.1.3_V13", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(OQ("Görseldeki numaralı resimlerde öğrencilerin yaptığı bazı yardım davranışları verilmiştir: 1 markette yaşlı komşuya yardım, 2 sınıfta arkadaşa ders anlatma, 3 yoldaki kediye yardım, 4 parka dikilen fidanla ilgilenme.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Resimlerden hangilerinin insanlara, hangilerinin doğaya ya da hayvanlara yönelik olduğunu numaralarıyla yazınız.", "İnsanlara: 1, 2 · Doğaya ya da hayvanlara: 3, 4. Her doğru grup 2 puan.", 4, "a"),
             ("b", "Resimlerden birini seçiniz. Resimdeki çocuğun yardımını sürdürmek için bir sonraki adımda ne yapabileceğini yazınız.", "Örnek: 1. resim; nineyi evine kadar geçirip haftalık alışverişine yardım etmek. 4. resim; fidanı düzenli sulamak. Seçilen resimle tutarlı her cevap.", 4, "ç"),
             ("c", "Resimlerdeki davranışlardan biri yapılmasaydı ortaya çıkabilecek bir sorunu yazınız.", "Örnek: 1. resim; yaşlı komşu ağır yükü taşırken zorlanır ya da düşebilir. 2. resim; arkadaş dersten geri kalır. 3. resim; kedi trafikte zarar görebilir. Seçilen resimle tutarlı her sorun.", 5, "a")],
            "orta", "K15 + K4", f"gorseller/{T}_07.svg", "resim", "Yardımlaşma insanlara, hayvanlara ve doğaya yönelik olabilir.", "", cizim=cz("resim 2×2", "V13")))

S.append(OQ("Ece, bir hafta boyunca yaptığı dayanışma davranışlarını günlüğüne şöyle yazmıştır:\n\nPazartesi: Komşumuz Fatma Teyze'nin ekmeğini aldım.\nÇarşamba: Matematikte zorlanan arkadaşıma konuyu anlattım.\nCumartesi: Sokaktaki kedilere su koydum.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Siz de Ece'nin günlüğüne benzer biçimde, üç gün için yapabileceğiniz üç farklı dayanışma davranışını yazınız.", "Öğrencinin gerçekçi, birbirinden farklı üç dayanışma davranışı; her biri 2 puan (gün ve davranış birlikte).", 6, "e"),
             ("b", "Yazdığınız davranışlardan hangisinin en çok kişiye yarar sağlayacağını gerekçesiyle yazınız.", "Seçimle tutarlı gerekçe (örneğin kampanya ya da ortak alan temizliği daha çok kişiye ulaşır).", 6, "a")],
            "kolay", "K18", None, "metin", "Model örnekten yola çıkarak kendi dayanışma planını yazmak, öğrenmeyi eyleme dönüştürür.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
