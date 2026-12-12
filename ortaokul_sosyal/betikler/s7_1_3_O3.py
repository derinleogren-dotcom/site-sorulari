from s7_1_3_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = v04()
S.append(OQ("Görselde bir okulun bahçesinde deprem bölgesi için kurulan bağış standı gösterilmiştir. Can ile Defne kampanya hakkında konuşmaktadır:\n\nCan: \"Bu kampanya yalnızca deprem bölgesindekilere yarar.\"\nDefne: \"Bu kampanya bize ve okulumuza da bir şeyler kazandırır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Defne'nin yorumunu destekleyen İKİ gerekçe yazınız.", "Her uygun gerekçe 4 puan: öğrenciler yardımlaşma ve sorumluluk değerlerini kazanır; empati kurmayı öğrenir; öğrenciler, öğretmenler ve veliler ortak bir amaç için bir araya gelir; okulda birlik duygusu güçlenir.", 8, "d"),
             ("b", "Bu kampanyanın deprem bölgesindeki öğrenciler için önemini açıklayınız.", "Uygun açıklama (6): ihtiyaçlarının karşılanması (3) ve yalnız olmadıklarını, ülkenin her yerinden insanların yanlarında olduğunu hissetmeleri (3).", 6, "d")],
            "orta", "K13", f"gorseller/{T}_01.svg", "resim", "Dayanışma hem yardım edene hem yardım alana kazandırır.", "", cizim=cz("sahne", "Bağış standı (V04)")))

G[f"{T}_02"] = vv("V05", bant={0: "Kırmızı alan ve oklar"})
S.append(OQ("Haritada 6 Şubat 2023 Kahramanmaraş merkezli depremlerle ilgili bilgiler gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Haritadaki kırmızı alanın ve okların neyi gösterdiğini yazınız.", "Kırmızı alan: depremlerden etkilenen iller (2). Oklar: farklı illerden bölgeye gönderilen yardımlar (2).", 4, "b"),
             ("b", "Okların ülkenin farklı yönlerinden gelmesi Türk toplumunun hangi tutumunu gösterir? Açıklayınız.", "Ülke çapında dayanışma (2): afet yalnızca etkilenen illerin değil, bütün toplumun ortak meselesi olarak görülmüş, her yerden yardım gönderilmiştir (2).", 4, "d"),
             ("c", "Bu kadar geniş bir alana ulaşan yardımların düzenli dağıtılması için İKİ öneri yazınız.", "Her uygun öneri 3 puan: ihtiyaç listelerinin yetkili kurumlarca duyurulması, yardımların merkezlerde toplanıp ayrılması, gönüllülerin eğitim alması, dağıtımın bölgelere göre planlanması.", 6, "ç")],
            "orta", "K15", f"gorseller/{T}_02.svg", "harita", "Büyük afetler ülke çapında dayanışma gerektirir.", "", cizim=cz("harita", "2023 depremleri (V05)")))

G[f"{T}_03"] = vv("V08")
S.append(OQ("Görselde bir millî bayram gününde bayraklarla süslenmiş evler gösterilmiştir. Aynı gün bir mahallede şu davranışlar gözlenmiştir:\n\n1) Evlere bayrak asılması\n2) Meydandaki törene katılınması\n3) Saygı duruşu sırasında yüksek sesle konuşulması\n4) İstiklal Marşı'nın hep birlikte okunması\n5) Bayrağın yere atılmış olarak bırakılması\n6) Yaşlı komşuların da törene götürülmesi\n\nKural: Davranış toplumsal birlikteliği güçlendiriyorsa (+), zayıflatıyorsa (−) ile kodlanır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her davranışın numarasının yanına kurala uygun kodu yazınız.", "1 (+), 2 (+), 3 (−), 4 (+), 5 (−), 6 (+) (her doğru kod 1 puan).", 6, "c"),
             ("b", "(−) ile kodladığınız davranışların yerine yapılması gerekenleri yazınız.", "3: saygı duruşunda sessiz ve saygılı durmak (4). 5: bayrağı yerden kaldırıp saygıyla asmak ya da saklamak (4). a'da başka bir davranışı (−) kodlayan öğrenci, o davranış için yazdığı düzeltme uygunsa puan alır; ancak (+) davranışlar için düzeltme puan almaz.", 8, "ç")],
            "orta", "K9", f"gorseller/{T}_03.svg", "resim", "Millî günlerdeki ortak davranışlar birlikteliği güçlendirir.", "", cizim=cz("sahne", "Bayraklı evler (V08)")))

G[f"{T}_04"] = v11()
S.append(OQ("Görselde Emre, Elif ve bir itfaiye eri, yangında zarar gören ağaçların kesildiği bir alanda fidan dikmektedir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Orman yangınlarına karşı toplumun yapabileceği ÜÇ davranış yazınız: biri yangından önce, biri yangın sırasında, biri yangından sonra yapılmalıdır.", "Her doğru davranış 4 puan. Önce: ormanda ateş yakmamak, cam şişe ve çöp bırakmamak. Sırasında: dumanı hemen 112'ye bildirmek, yetkililerin uyarılarına uymak, söndürme çalışmalarına yetkililerin izin verdiği biçimde destek olmak. Sonra: fidan bağışlamak ve dikmek, yangından etkilenenlere yardım etmek. Davranış yanlış aşamaya yazılırsa 2 puan.", 12, "ç")],
            "orta", "K7", f"gorseller/{T}_04.svg", "resim", "Orman yangınları bütün toplumun ortak meselesidir.", "", cizim=cz("sahne", "Fidan dikimi (V11)")))

G[f"{T}_05"] = sutun_grafik("Mahallelere göre afetlere hazırlık eğitimine katılanlar", ["Çınar", "Lale", "Gül", "Papatya"], [60, 35, 80, 45], eksen="Kişi sayısı", ymax=90, adim=10, deger_yaz=True)
S.append(OQ("Grafikte bir ilçenin dört mahallesinde afetlere hazırlık eğitimine katılanların sayısı gösterilmiştir. Belediye, katılımı 50 kişinin altında kalan mahallelerde eğitimi yeniden düzenleyecektir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Eğitimin yeniden düzenleneceği mahalleleri yazınız.", "Lale (35) ve Papatya (45) (her biri 2 puan; yanlış bir mahalle eklenirse 1 puan düşülür).", 4, "b"),
             ("b", "Dört mahallede eğitime katılanların toplam sayısını bulunuz.", "60 + 35 + 80 + 45 = 220 (4).", 4, "b"),
             ("c", "Katılımın düşük olduğu mahallelerde daha çok kişinin eğitime katılması için İKİ öneri yazınız.", "Her uygun öneri 3 puan: eğitimi hafta sonu ya da akşam saatlerinde yapmak, okullar ve muhtarlıkla duyurmak, aileleri çocuklarıyla birlikte davet etmek, tatbikatla eğlenceli hâle getirmek.", 6, "ç")],
            "orta", "K10", f"gorseller/{T}_05.svg", "grafik", "Afetlere hazırlık toplumun ortak sorumluluğudur.", "", cizim=cz("sütun grafik", "Hazırlık eğitimi", "kod (svg)")))

G[f"{T}_06"] = tablo_svg(["Olay", "Yıl", "Halkın katkısı"], [["", "", ""], ["", "", ""], ["", "", ""]], genis=[300, 120, 460], ust="Halkın katkıları tablosu")
S.append(OQ("Aşağıdaki metni okuyunuz.\n\n\"Kurtuluş Savaşı yıllarında, 1921'de yayımlanan Tekâlif-i Milliye Emirleri ile halk elindeki yiyecek, giyecek ve taşıma araçlarının bir kısmını orduya verdi. Savaştan sonra 1925'te kurulan Türk Tayyare Cemiyeti, ordu için uçak alınmasını halktan topladığı bağışlarla sağladı. 1999 Marmara Depremi'nden sonra ise ülkenin dört bir yanından gönüllüler arama kurtarma çalışmalarına katıldı.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Metindeki üç olayı, yıllarını ve halkın her olaydaki katkısını tabloya yazınız.", "Tekâlif-i Milliye Emirleri · 1921 · yiyecek, giyecek ve taşıma araçlarını orduya verme. Türk Tayyare Cemiyeti · 1925 · uçak alımı için bağış. Marmara Depremi · 1999 · gönüllü arama kurtarma. Her satır 4 puan: olay 1, yıl 1, katkı 2.", 12, "b")],
            "kolay", "K3", f"gorseller/{T}_06.svg", "tablo", "Halk farklı dönemlerde farklı biçimlerde katkı sağlamıştır.", "", cizim=cz("tablo", "Halkın katkıları", "kod (svg)")))

S.append(OQ("Aşağıda, gelecekte oluşabilecek bir millî mesele için yapılmış bir varsayım model olarak verilmiştir.\n\nModel: Mesele: Ülkenin bazı bölgelerinde uzun süren kuraklık · Toplum ne yapabilir? Su tasarrufu kampanyalarına katılır, kuraklıktan etkilenen çiftçilere destek olur. · Bu tutum birlikteliği nasıl etkiler? Farklı bölgelerdeki insanlar ortak bir sorun için birlikte hareket eder.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de modele uygun olarak gelecekte oluşabilecek, birbirinden farklı türde (ör. afet, salgın, çevre sorunu) İKİ millî mesele için \"Mesele · Toplum ne yapabilir? · Bu tutum birlikteliği nasıl etkiler?\" yazınız. Modeldeki meseleyi kullanmayınız.", "Her varsayım 10 puan: gerçekçi bir millî mesele (2), geçmişteki tutumlarla uyumlu, uygulanabilir bir tutum (4), toplumsal birlikteliğe etkisinin açıklanması (4). Örnek: Mesele: büyük bir sel felaketi · Toplum: bağış ve gönüllü çalışmayla bölgeye destek olur · Etki: afetzedeler yalnız kalmaz, dayanışma güçlenir. Modeldeki meseleyi kullanan varsayım puan almaz; iki varsayım aynı türden olursa ikincisi en çok 5 puan alır.", 20, "a")],
            "zor", "K18", None, "metin", "Geçmiş deneyimlere dayanarak gelecekle ilgili varsayımlar yapılabilir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
