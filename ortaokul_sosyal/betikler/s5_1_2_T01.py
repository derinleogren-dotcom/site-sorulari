import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.1.2"; OC = "SB.5.1.2 Kültürel özelliklere saygı duymanın birlikte yaşamaya etkisini yorumlayabilme"
G = {}; S = []; T = "T01"

# 1 · K · A · Tip4d (görsel kavram)
G[f"{T}_01"] = vg("SB.5.1.2_V01", bant={0: "Elif", 1: "Kerem", 2: "Zeynep", 3: "Emre", 4: "Ece", 5: "Öğretmen"})
S.append(Q("Görselde, okulun şenliğinde öğrencilerin hazırladığı stantlar verilmiştir.\n\nÖğrencilerin stantlarda tanıttığı ögeler aşağıdakilerden hangisine örnektir?",
           ["Kültürel özelliklere", "Doğal güzelliklere", "Teknolojik buluşlara", "Tarım ürünlerine"], "A", "kolay", "Tip4d", "görselli", "resim", f"gorseller/{T}_01.svg", "a",
           "Çini, ebru, davul-zurna ve çay ikramı toplumun kültürel özellikleridir.", "Stantlarda çini tabak, ebru, davul-zurna ve çay takımı vardır; hepsi kültürel ögedir. Cevap A.",
           {"B": "Doğal güzellik insan eliyle yapılmaz.", "C": "Ögeler buluş değil, gelenekle aktarılan ürünlerdir.", "D": "Tarım ürünü yoktur."},
           cizim=cz("resim", "Kültür şenliği stantları (V01)")))

# 2 · O · C · Tip1 (öncüllü, bağlam)
S.append(Q("Gaziantep'ten İzmir'e taşınan Selin'in ailesi, yeni komşularına yöresel yemeklerinden ikram etmiştir. Komşuları da onları kendi yörelerine özgü bir düğüne davet etmiştir. İki aile zamanla birbirlerinin bayram geleneklerine de katılmaya başlamıştır.\n\nBuna göre,\nI. Farklı kültürel özellikleri tanımak insanlar arasındaki bağları güçlendirir.\nII. Birlikte yaşamak için insanların kendi kültürel özelliklerinden vazgeçmesi gerekir.\nIII. Kültürel özelliklere saygı, karşılıklı paylaşımı artırır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "Yalnız II", "I ve III", "II ve III"], "C", "orta", "Tip1", "öncüllü + bağlam", "metin", None, "a",
           "Kültürel farklılıklara saygı, paylaşımı ve komşuluk bağını güçlendirir.", "Aileler ikramlaşmış, düğün ve bayramlara katılmıştır (I, III). Hiçbir aile kendi geleneğini bırakmamıştır (II çıkmaz). Cevap C.",
           {"A": "III de metinden çıkar.", "B": "Aileler kendi geleneklerini sürdürmüştür.", "D": "II metinle çelişir."}))

# 3 · K · B · Tip2c (eşleştirme, 2x2)
G[f"{T}_03"] = vg("SB.5.1.2_V13", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görseldeki numaralı resimlerde bazı öğrencilerin davranışları verilmiştir. Bu davranışlar aşağıda harflerle açıklanmıştır.\n\na) Büyüklerin anlattığı eski bayram geleneklerini dikkatle dinlemek\nb) Komşu ninenin evinde yöresel yemeklerini tanımak\nc) Mahalledeki esnafa ikramda bulunmak\nd) Geleneksel bir sanat olan ebruyu incelemek\n\nResimler ile açıklamalar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-b, 3-d, 4-c", "1-b, 2-a, 3-d, 4-c", "1-b, 2-d, 3-a, 4-c", "1-c, 2-a, 3-d, 4-b"], "B", "kolay", "Tip2c", "görselli", "resim", f"gorseller/{T}_03.svg", "a",
           "Kültürel özelliklere saygı; dinleme, tanıma, ikram ve inceleme gibi davranışlarla gösterilir.", "1: nine ve sofra (b), 2: dedeyi dinleyen çocuklar (a), 3: sınıfta ebru (d), 4: esnafa şeker ikramı (c). Cevap B.",
           {"A": "1 ve 2 yer değiştirmiş.", "C": "2 ve 3 yer değiştirmiş.", "D": "1 ve 4 yer değiştirmiş."}, cizim=cz("resim 2×2", "Dört saygı davranışı (V13)")))

# 4 · O · D · Tip5d (resimli grafik)
G[f"{T}_04"] = vg("SB.5.1.2_V08", bant={1: "5/A sınıfında en sevilen kültürel etkinlik", 0: "= 2 öğrenci"}, bant_kalin=True)
S.append(Q("5/A sınıfındaki her öğrenci, kültür haftasındaki etkinliklerden en sevdiği yalnız birini seçmiştir. Sonuçlar resimli grafikte verilmiştir. Grafikteki etkinlikler yukarıdan aşağıya davul-zurna gösterisi, ebru atölyesi, çay ikramı ve kilim dokuma gösterisidir.\n\nBuna göre 5/A sınıfında kaç öğrenci vardır?",
           ["12", "18", "22", "24"], "D", "orta", "Tip5d", "grafikli", "grafik", f"gorseller/{T}_04.svg", "a",
           "Resimli grafikte her simge belirli sayıda kişiyi gösterir; yarım simge yarısıdır.", "Simgeler: 5 + 3,5 + 2 + 1,5 = 12. 12 × 2 = 24 öğrenci. Cevap D.",
           {"A": "Simge sayısı öğrenci sayısı sanılmış.", "B": "Yarım simgeler sayılmamış ve 2 ile çarpılmamış ya da eksik sayılmış.", "C": "Yarım simgeler tam sayılmamış (11 × 2)."},
           cizim=cz("resimli grafik", "5; 3,5; 2; 1,5 simge (V08)")))

# 5 · Z · C · Tip3k (uzun şıklı)
S.append(Q("Kars'tan Antalya'ya taşınan Baran, yeni sınıfında konuşurken bazı kelimeleri yöresine özgü biçimde söylediği için birkaç arkadaşı gülmüştür. Baran ertesi gün derste söz almak istememiştir.\n\nSınıf başkanı Deniz'in bu durumda yapabileceği en uygun davranış ve gerekçesi aşağıdakilerin hangisinde verilmiştir?",
           ["Arkadaşlarının gülmesini görmezden gelmek; çünkü sınıf başkanı yalnızca derslerle ilgili konulardan sorumlu olduğu için bu durum onu ilgilendirmez.",
            "Baran'a arkadaşları gibi konuşmasını önermek; çünkü herkesin tamamen aynı biçimde konuşması sınıftaki anlaşmazlıkların hepsini ortadan kaldırır.",
            "Arkadaşlarına farklı söyleyişlerin yöresel bir zenginlik olduğunu anlatmak; çünkü farklılıklara saygı herkesin sınıfta kendini değerli hissetmesini sağlar.",
            "Baran'ın başka bir sınıfa geçmesi için öğretmene başvurmak; çünkü farklı yörelerden gelen öğrencilerin aynı sınıfta olması her zaman sorun yaratır."],
           "C", "zor", "Tip3k", "uzun şıklı + bağlam", "metin", None, "c",
           "Kültürel farklılıklara saygı, birlikte yaşamanın ve grup uyumunun temelidir.", "Deniz farklılığı zenginlik olarak anlatırsa alay biter, Baran kendini kabul edilmiş hisseder. Cevap C.",
           {"A": "Sınıf başkanı sınıftaki uyumdan da sorumludur.", "B": "Farklılıkları yok saymak saygı değildir.", "D": "Farklılıklar sorun değil zenginliktir; ayırmak dışlamadır."}))

# 6 · O · A · Tip4c (görsel yargı)
G[f"{T}_06"] = vg("SB.5.1.2_V06", bant={0: "Ahmet", 1: "Ayla", 2: "Hasan", 3: "Hatice", 4: "Zeynep"})
S.append(Q("Ahmet Bey ile Ayla Hanım Trabzon'dan, Hasan Bey ile annesi Hatice Nine Mardin'den gelip aynı apartmanda oturmaktadır. Zeynep, Hasan Bey'in kızıdır. Görselde iki ailenin buluşması verilmiştir.\n\nGörsele ve verilen bilgilere göre aşağıdaki yorumlardan hangisi yapılabilir?",
           ["Farklı yörelerden gelen iki aile, aynı sofrada buluşarak komşuluk bağlarını güçlendirmektedir.", "İki aile yemeklerini ayrı sofralarda yemeyi tercih etmektedir.",
            "Buluşmaya yalnızca yetişkinler katılmıştır.", "Aileler bir lokantada bir araya gelmiştir."], "A", "orta", "Tip4c", "görselli", "resim", f"gorseller/{T}_06.svg", "a",
           "Ortak sofra, farklı kültürlerden insanları bir araya getiren bir paylaşım biçimidir.", "Görselde herkes ev ortamında, tek bir sofranın çevresindedir; Zeynep de oradadır. Cevap A.",
           {"B": "Görselde tek sofra vardır.", "C": "Zeynep bir çocuktur.", "D": "Ortam bir ev salonudur."}, cizim=cz("resim", "İki aile ortak sofrada (V06)")))

# 7 · K · D · Tip3a (olumsuz)
S.append(Q("Aşağıdakilerden hangisi kültürel özelliklere saygı duymaya örnek <u>değildir</u>?",
           ["Farklı yöreden gelen arkadaşına yöresel kıyafetini merakla sormak", "Komşusunun bayram geleneğine davet edildiğinde katılmak",
            "Başka bir yöreye ait türküyü sınıf etkinliğinde birlikte söylemek", "Arkadaşının yöresel söyleyişlerini taklit ederek alay etmek"], "D", "kolay", "Tip3a", "olumsuz", "yok", None, "a",
           "Saygı; merak etmek, katılmak ve paylaşmakla gösterilir; alay etmek saygısızlıktır.", "Alay etmek farklılığı küçümsemektir. Cevap D.",
           {"A": "Merak etmek tanımaya yöneliktir.", "B": "Davete katılmak saygı göstergesidir.", "C": "Birlikte söylemek paylaşmadır."}, kok_tipi="olumsuz", baglam=False))

# 8 · Z · B · Tip5a (öncüllü + grafik)
G[f"{T}_08"] = sutun_grafik("Farklı yörelerden arkadaşıyla oyun oynayan öğrenci sayısı", ["1. hafta", "2. hafta", "3. hafta", "4. hafta"], [6, 10, 15, 20], ymax=22, adim=2)
S.append(Q("Bir okulda 2. haftadan itibaren her hafta bir \"kültür tanıtım günü\" düzenlenmiştir. Bu günlerde öğrenciler kendi yörelerinin oyunlarını, yemeklerini ve türkülerini tanıtmıştır. Grafikte teneffüslerde farklı yörelerden arkadaşıyla oyun oynayan öğrenci sayısı verilmiştir.\n\nGrafiğe göre,\nI. Kültür tanıtım günleri başladıktan sonra öğrenci sayısı her hafta artmıştır.\nII. 4. haftadaki öğrenci sayısı, 1. haftadakinin üç katından fazladır.\nIII. Okuldaki bütün öğrenciler farklı yörelerden gelmektedir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "zor", "Tip5a", "öncüllü + grafikli", "grafik", f"gorseller/{T}_08.svg", "a",
           "Kültürleri tanıma etkinlikleri farklı yörelerden öğrencilerin kaynaşmasını artırır.", "10 → 15 → 20 artmıştır (I). 6 × 3 = 18 < 20 (II). Bütün öğrencilerin yöresi hakkında bilgi yoktur (III). Cevap B.",
           {"A": "II de hesapla doğrulanır.", "C": "III'e ulaşılamaz.", "D": "III'e ulaşılamaz."}, cizim=cz("sütun grafiği", "6, 10, 15, 20", "kod (svg)")))

# 9 · Z · C · Tip3c (varsayım, önce/sonra)
G[f"{T}_09"] = vg("SB.5.1.2_V04", bant={0: "Kulübün ilk günü", 1: "Tanıtım etkinliğinden sonra"})
S.append(Q("Başka bir şehirden yeni gelen Can, kültür kulübünün ilk gününde arkadaşlarından uzakta oturmuştur. Kulüp öğretmeni, her öğrencinin kendi yöresinden bir ögeyi tanıtacağı bir etkinlik düzenlemiştir. Can bu etkinlikte davul-zurnayı tanıtmış ve arkadaşları büyük ilgi göstermiştir. Görselde Can'ın etkinlikten önceki ve sonraki durumu verilmiştir.\n\nArkadaşları, Can'ın tanıttığı ögeyle alay etseydi aşağıdakilerden hangisinin gerçekleşmesi beklenirdi?",
           ["Can'ın gruba uyum sağlaması kolaylaşırdı.", "Kulüpteki arkadaşlık bağları güçlenirdi.", "Can kendini gruptan dışlanmış hissetmeye devam ederdi.", "Kulüp etkinliklerine katılım artardı."],
           "C", "zor", "Tip3c", "görselli", "resim", f"gorseller/{T}_09.svg", "c",
           "Kültürel özelliklere saygı, kişinin gruba katılmasını ve birlikte yaşamayı kolaylaştırır; saygısızlık dışlanmaya yol açar.", "Görselde ilgi görünce Can grubun ortasına geçmiştir. Alay edilseydi ilk resimdeki gibi uzak kalmayı sürdürürdü. Cevap C.",
           {"A": "Alay uyumu zorlaştırır.", "B": "Alay bağları zayıflatır.", "D": "Dışlanan öğrenci katılmaktan kaçınır."}, cizim=cz("önce/sonra", "Can grubun dışında / grubun ortasında (V04)")))

# 10 · O · A · Tip3i (sıralama, akış)
G[f"{T}_10"] = vg("SB.5.1.2_V11")
S.append(Q("Öğretmen, kültürel özelliklere saygının birlikte yaşamaya etkisini görseldeki akış şemasıyla anlatacaktır. Şemadaki boş kutulara aşağıdaki ifadeler yazılacaktır.\n\nK: Ortak sofralarda bir araya gelme\nL: Farklı kültürleri okuyarak ve dinleyerek tanıma\nM: Farklılıklarla birlikte huzur içinde yaşama\nN: İkramlarla paylaşımda bulunma\n\nKutulardaki resimler dikkate alındığında ifadelerin soldan sağa doğru sıralaması aşağıdakilerden hangisidir?",
           ["L, N, K, M", "N, L, K, M", "L, K, N, M", "K, L, N, M"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_10.svg", "b",
           "Tanıma paylaşmayı, paylaşma bir araya gelmeyi, bu da birlikte yaşamayı sağlar.", "Kitap → tanıma (L), çay takımı → ikram (N), sofra → ortak sofra (K), kilim → birlikte yaşama (M). Cevap A.",
           {"B": "Kitap tanımayı gösterir, ilk kutudur.", "C": "Çay takımı ikramdır, sofradan önce gelir.", "D": "Ortak sofra üçüncü kutudadır."}, kok_tipi="sıralama", cizim=cz("akış şeması", "Kitap → çay → sofra → kilim (V11)")))

# 11 · Z · D · Tip4b (sütunlu sınıflama)
G[f"{T}_11"] = vg("SB.5.1.2_V05", bant={0: "1", 1: "2", 2: "3", 3: "4", 4: "5", 5: "Kültürümüz"}, bant_kalin=True)
S.append(Q("Görseldeki kavram haritasında kültürümüze ait bazı ögeler numaralandırılmıştır.\n\nNumaralı ögelerin el sanatları, mutfak kültürü ve müzik olarak sınıflandırılması aşağıdakilerin hangisinde doğru verilmiştir?",
           [["2, 3", "1, 4", "5"], ["3, 5", "1", "2, 4"], ["1, 5", "3, 4", "2"], ["3, 5", "1, 4", "2"]], "D", "zor", "Tip4b", "görselli + sütunlu", "şema", f"gorseller/{T}_11.svg", "a",
           "Kültür; el sanatları, mutfak ve müzik gibi farklı alanlarda ortaya çıkar.", "1 çay takımı ve 4 sofra mutfak kültürü; 3 ebru ve 5 kilim tezgâhı el sanatı; 2 davul-zurna müziktir. Cevap D.",
           {"A": "Davul-zurna el sanatı değil müziktir; kilim tezgâhı müzik değildir.", "B": "Sofra mutfak kültürüdür, müzik değildir.", "C": "Çay takımı el sanatı, ebru mutfak kültürü değildir."},
           sutun=["El sanatları", "Mutfak kültürü", "Müzik"], cizim=cz("kavram haritası", "Kilim merkezli beş öge (V05)")))

# 12 · K · B · K13 (görüş değerlendirme)
G[f"{T}_12"] = vg("SB.5.1.2_V12", bant={0: ["Ali:", "Herkes aynı", "gelenekleri yaşarsa", "farklılıklar sorun", "çıkarmaz."],
                                       1: ["Zeynep:", "Farklı kültürlere", "saygı gösterirsek", "birbirimizi tanır,", "uyum içinde yaşarız."],
                                       2: ["Emre:", "Bir yörenin kültürü", "yalnızca o yöreden", "olanları ilgilendirir."]})
S.append(Q("Sosyal bilgiler dersinde öğrenciler, \"Kültürel özelliklere saygı birlikte yaşamayı nasıl etkiler?\" sorusuna görseldeki cevapları vermiştir.\n\nHangi öğrencinin görüşü, kültürel özelliklere saygının birlikte yaşamaya etkisini doğru ifade etmektedir?",
           ["Ali", "Zeynep", "Emre", "Ali ve Zeynep"], "B", "kolay", "K13", "görselli + görüş", "belge", f"gorseller/{T}_12.svg", "c",
           "Farklılıklara saygı, insanların birbirini tanımasını ve uyum içinde yaşamasını sağlar.", "Ali farklılıkların ortadan kalkmasını, Emre kültürü tanımamayı savunur. Zeynep saygının uyumu artırdığını söyler. Cevap B.",
           {"A": "Birlikte yaşamak farklılıkları yok etmek değildir.", "C": "Kültürleri tanımak herkes için önemlidir.", "D": "Ali'nin görüşü yanlıştır."}, cizim=cz("konuşma balonları", "Üç görüş (V12)")))

# 13 · O · A · Tip3b (belge, afiş)
G[f"{T}_13"] = kartlar([("Yer ve zaman", "Mahalle parkı, cumartesi 18.00", None), ("Sofra", "Her aile kendi yöresinden bir yemek getirecek.", None),
                        ("Eğlence", "Yöresel oyunlar ve türküler birlikte öğrenilecek.", None), ("Süsleme", "Pankartlara her yörenin \"Hoş geldiniz\" söyleyişi yazılacak.", None)],
                       2, numara=False, baslik="Mahallemizde Kültür Akşamı")
S.append(Q("Görselde bir mahallede düzenlenecek etkinliğin afişi verilmiştir.\n\nAfişe göre bu etkinliği düzenleyenlerin asıl amacı aşağıdakilerden hangisidir?",
           ["Farklı yörelerden gelen komşuların birbirini tanıyarak kaynaşmasını sağlamak", "Mahallede yalnızca tek bir yörenin yemeklerini tanıtmak",
            "Mahalle parkının yeniden düzenlenmesi için para toplamak", "En iyi yemeği yapan aileyi seçip ödüllendirmek"], "A", "orta", "Tip3b", "görselli + belge", "belge", f"gorseller/{T}_13.svg", "a",
           "Kültürel özellikleri paylaşma etkinlikleri birlikte yaşamayı güçlendirir.", "Her aile kendi yöresinin yemeğini getirir, oyunlar birlikte öğrenilir, her yörenin söyleyişi yazılır: amaç tanışma ve kaynaşmadır. Cevap A.",
           {"B": "Her aile kendi yöresinden yemek getirir.", "C": "Para toplamaktan söz edilmez.", "D": "Yarışma ya da ödül yoktur."}, cizim=cz("afiş", "Kültür akşamı afişi", "kod (svg)")))

# 14 · O · C · Tip3d (düzeltme, pano)
G[f"{T}_14"] = vg("SB.5.1.2_V07", zemin=True, bant={0: ["Kilim:", "İpler tezgâhta", "dokunarak", "yapılır."], 1: ["Çini:", "Desenli, sırlı,", "fırında pişmiş", "seramiktir."],
                                       2: ["Hat:", "Kamış kalemle", "yazılan güzel", "yazı sanatı"], 3: ["Ebru:", "Su üzerine", "serpilen boyayla", "desen sanatı"]})
S.append(Q("Elif, \"Kültürümüzü tanıyalım, birbirimizi anlayalım\" başlıklı bir pano hazırlamıştır. Panodaki kartlarda resimler ve açıklamalar vardır. Öğretmeni, iki kartta açıklamaların yanlış resmin yanına yazıldığını söylemiştir.\n\nPanonun doğru olması için aşağıdakilerden hangisi yapılmalıdır?",
           ["Kilim tezgâhı ile çini tabak resimlerinin yanındaki açıklamalar yer değiştirmelidir.", "Çini tabak ile ebru resimlerinin yanındaki açıklamalar yer değiştirmelidir.",
            "Ebru ile hat kalemi resimlerinin yanındaki açıklamalar yer değiştirmelidir.", "Kilim tezgâhı ile hat kalemi resimlerinin yanındaki açıklamalar yer değiştirmelidir."], "C", "orta", "Tip3d", "görselli + düzeltme", "belge", f"gorseller/{T}_14.svg", "b",
           "Kültürel ögeler doğru tanınarak ürüne (pano) dönüştürülür.", "Ebru resminin yanında hat, hat kalemi resminin yanında ebru açıklaması vardır. Cevap C.",
           {"A": "Kilim ve çini açıklamaları doğru yerdedir.", "B": "Çini açıklaması doğrudur.", "D": "Kilim açıklaması doğrudur."}, cizim=cz("pano", "Dört el sanatı kartı (V07)")))

yaz_set(KAZ, T, "Sosyal Bilgiler 5 · SB.5.1.2 Kültürel Özelliklere Saygı · Test 01", OC, S, G)
