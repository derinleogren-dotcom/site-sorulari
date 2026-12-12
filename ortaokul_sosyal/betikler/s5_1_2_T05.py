import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.1.2"; OC = "SB.5.1.2 Kültürel özelliklere saygı duymanın birlikte yaşamaya etkisini yorumlayabilme"
G = {}; S = []; T = "T05"

S.append(Q("Birlikte yaşama kültürüyle ilgili aşağıdakilerden hangisi doğrudur?",
           ["Yalnızca aynı yöreden gelen insanlar arasında gelişir.", "Farklılıkların tamamen ortadan kalkmasıyla oluşur.", "Yalnızca yetişkinlerin sorumluluğundadır.", "Farklılıklara saygı ve paylaşımla güçlenir."],
           "D", "kolay", "Tip3e", "bilgi", "yok", None, "c",
           "Birlikte yaşama, farklılıkların korunarak saygı ve paylaşımla bir arada yaşanmasıdır.", "Saygı ve paylaşım birlikte yaşamayı güçlendirir. Cevap D.",
           {"A": "Farklı yörelerden insanlar da birlikte yaşar.", "B": "Farklılıklar korunur.", "C": "Çocuklar da sorumluluk alır."}, baglam=False))

G[f"{T}_02"] = vg("SB.5.1.2_V13", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görseldeki numaralı resimlerde kültürel özelliklerin farklı biçimlerde yaşatıldığı anlar verilmiştir.\n\na) Sözlü kültürün büyüklerden küçüklere aktarılması\nb) Mutfak kültürünün tanınması\nc) Geleneksel bir sanatın öğrenilmesi\nd) İkram geleneğinin sürdürülmesi\n\nResimler ile açıklamalar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-b, 2-c, 3-a, 4-d", "1-d, 2-a, 3-c, 4-b"], "B", "orta", "Tip2c", "görselli + eşleştirme", "resim", f"gorseller/{T}_02.svg", "a",
           "Kültür; yemek, sözlü anlatım, sanat ve ikram gibi yollarla yaşatılır.", "1 sofra ve nine (b), 2 dedeyi dinleyen çocuklar (a), 3 ebru (c), 4 şeker ikramı (d). Cevap B.",
           {"A": "1 ve 2 yer değiştirmiş.", "C": "2 ve 3 karışmış.", "D": "1 ve 4 yer değiştirmiş."}, kok_tipi="eşleştirme", cizim=cz("resim 2×2", "V13")))

G[f"{T}_03"] = vg("SB.5.1.2_V08", bant={1: "Kültür gezisinde en beğenilen etkinlik", 0: "= 3 öğrenci"}, bant_kalin=True)
S.append(Q("Kültür gezisine katılan öğrencilerin en beğendiği etkinlik resimli grafikte verilmiştir. Etkinlikler yukarıdan aşağıya davul-zurna gösterisi, ebru atölyesi, çay ikramı ve kilim dokuma gösterisidir.\n\nBuna göre davul-zurna gösterisini ya da çay ikramını en çok beğenen öğrencilerin toplam sayısı kaçtır?",
           ["7", "14", "21", "28"], "C", "kolay", "Tip5d", "grafikli", "grafik", f"gorseller/{T}_03.svg", "a",
           "Resimli grafikte simge sayısı anahtar değeriyle çarpılır.", "(5 + 2) × 3 = 21. Cevap C.",
           {"A": "Simge sayısı öğrenci sayısı sanılmış.", "B": "Anahtar 2 öğrenci okunmuş.", "D": "Anahtar 4 öğrenci okunmuş."}, cizim=cz("resimli grafik", "Anahtar 3 (V08)")))

S.append(Q("Mardin'de farklı dillerin konuşulduğu bir mahallede komşular düğünlerde birbirlerinin türkülerini söylemekte, bayramlarda birbirlerini ziyaret etmektedir. Bu mahallede büyüyen çocuklar birkaç dili anlayabilmektedir.\n\nÇocukların birden fazla dili anlayabilmesinin temel nedeni aşağıdakilerden hangisidir?",
           ["Farklı dilleri konuşan komşuların birbirinin kültürüne saygı gösterip sürekli iletişim kurması, çocukların bu dilleri doğal yolla öğrenmesini sağlamıştır.",
            "Mahalledeki komşular birbirleriyle hiç konuşmadığı için çocuklar bu dilleri yalnızca okuldaki ders kitaplarından tek başlarına öğrenmek zorunda kalmıştır.",
            "Mahallede herkes aynı dili konuştuğu için çocukların başka dilleri duyma fırsatı olmamış, bu diller de zamanla kendiliğinden öğrenilmiştir.",
            "Çocuklar, ailelerinin isteğine karşı çıkarak komşularıyla gizlice görüşmüş ve bu sayede onların dillerini anlamaya başlamışlardır."],
           "A", "zor", "Tip3j", "uzun şıklı + bağlam", "metin", None, "c",
           "Kültürel farklılıklara saygı ve sürekli iletişim, insanların birbirinin kültürünü öğrenmesini sağlar.", "Komşular düğünlerde ve bayramlarda bir aradadır; çocuklar dilleri bu iletişimde öğrenir. Cevap A.",
           {"B": "Komşular sürekli iletişim içindedir.", "C": "Mahallede farklı diller konuşulur.", "D": "Aileler birbirini ziyaret eder; gizlilik yoktur."}))

G[f"{T}_05"] = vg("SB.5.1.2_V06", bant={0: "Ahmet", 1: "Ayla", 2: "Hasan", 3: "Hatice", 4: "Zeynep"})
S.append(Q("Görselde, aynı apartmanda oturan iki ailenin kendi yöresel yemekleriyle kurduğu ortak sofra görülmektedir.\n\nGörseldeki durumu en iyi anlatan atasözü aşağıdakilerden hangisidir?",
           ["Komşu komşunun külüne muhtaçtır.", "Damlaya damlaya göl olur.", "Ağaç yaşken eğilir.", "Sakla samanı, gelir zamanı."], "A", "orta", "Tip4d", "görselli + atasözü", "resim", f"gorseller/{T}_05.svg", "c",
           "Komşuluk ilişkileri ve paylaşım birlikte yaşamanın temelidir.", "Görselde komşular sofrayı paylaşmaktadır; atasözü komşuların birbirine ihtiyaç duyduğunu anlatır. Cevap A.",
           {"B": "Az az biriktirmeyi anlatır.", "C": "Eğitimin küçük yaşta verilmesini anlatır.", "D": "Tutumluluğu anlatır."}, cizim=cz("resim", "Ortak sofra (V06)")))

G[f"{T}_06"] = vg("SB.5.1.2_V04", bant={0: "Kulübün ilk günü", 1: "Tanıtım etkinliğinden sonra"})
S.append(Q("Görselde, başka bir şehirden gelen Can'ın kültür kulübündeki ilk günü ve kendi yöresinin davul-zurnasını tanıttığı etkinlikten sonraki durumu verilmiştir.\n\nGörseldeki değişimden aşağıdaki sonuçlardan hangisine ulaşılabilir?",
           ["Farklı yörelerden gelen öğrenciler bir gruba hiçbir zaman uyum sağlayamaz.", "Bir grupta yer almak için kişinin kendi kültürünü gizlemesi gerekir.",
            "Kültürel özelliklere ilgi ve saygı gösterilmesi, kişinin gruba katılımını kolaylaştırır.", "Kulüp etkinlikleri öğrenciler arasındaki ilişkileri etkilemez."], "C", "orta", "Tip3b", "görselli", "resim", f"gorseller/{T}_06.svg", "c",
           "Saygı ve ilgi, farklı kültürden gelenlerin gruba katılımını artırır.", "Can kendi kültürünü tanıtıp ilgi görünce grubun ortasına geçmiştir. Cevap C.",
           {"A": "Can grupla kaynaşmıştır.", "B": "Can kültürünü tanıtarak kaynaşmıştır.", "D": "Etkinlik ilişkileri değiştirmiştir."}, cizim=cz("önce/sonra", "V04")))

G[f"{T}_07"] = vg("SB.5.1.2_V11", bant={0: "Bir araya gelme", 1: "Paylaşma", 2: "Tanıma", 3: "Birlikte yaşama"}, bant_kalin=True)
S.append(Q("Bir öğrenci, kültürel özelliklere saygının birlikte yaşamaya etkisini görseldeki şemayla göstermiştir. Öğretmeni, kutuların altındaki yazılardan ikisinin, resimlere göre yer değiştirmesi gerektiğini söylemiştir.\n\nŞemanın doğru olması için soldan kaçıncı kutuların altındaki yazılar yer değiştirmelidir?",
           ["1 ve 2", "1 ve 3", "2 ve 3", "3 ve 4"], "B", "orta", "Tip3d", "görselli + düzeltme", "şema", f"gorseller/{T}_07.svg", "c",
           "Kültürleri tanımak paylaşmayı, paylaşmak bir araya gelmeyi sağlar.", "Kitap resmi tanımayı, sofra resmi bir araya gelmeyi gösterir; 1 ve 3 yer değiştirmelidir. Cevap B.",
           {"A": "Çay takımı paylaşmayı gösterir, doğru yerdedir.", "C": "Paylaşma doğru yerdedir.", "D": "Birlikte yaşama doğru yerdedir."}, cizim=cz("akış şeması", "V11, 1 ve 3 ters")))

G[f"{T}_08"] = vg("SB.5.1.2_V05", bant={0: "1", 1: "2", 2: "3", 3: "4", 4: "5", 5: "Kültürümüz"}, bant_kalin=True)
S.append(Q("Öğretmen, görseldeki kavram haritasına geleneksel kültürümüze ait bir öge daha eklenmesini istemiştir.\n\nAşağıdakilerden hangisi bu haritaya eklenmeye uygun <u>değildir</u>?",
           ["Halay", "Keşkek", "Hat sanatı", "Akıllı telefon"], "D", "kolay", "Tip3a", "görselli + olumsuz", "şema", f"gorseller/{T}_08.svg", "a",
           "Geleneksel kültür ögeleri kuşaktan kuşağa aktarılan oyun, yemek ve sanatlardır.", "Akıllı telefon günümüz teknolojisinin ürünüdür. Cevap D.",
           {"A": "Halay halk oyunudur.", "B": "Keşkek yöresel yemektir.", "C": "Hat geleneksel sanattır."}, kok_tipi="olumsuz", cizim=cz("kavram haritası", "V05")))

G[f"{T}_09"] = vg("SB.5.1.2_V12", bant={0: ["Ali:", "Farklı yemekleri", "tatmak, komşularımızı", "tanımamızı sağlar."],
                                       1: ["Zeynep:", "Ortak sofrada herkes", "yalnızca kendi", "yöresinin yemeğini", "yemeli."],
                                       2: ["Emre:", "Ortak sofralar,", "komşular arasındaki", "dayanışmayı artırır."]})
S.append(Q("Öğretmen, mahallede kurulan ortak sofralarla ilgili öğrencilerin görüşlerini almıştır. Görüşler görselde verilmiştir.\n\nHangi öğrencilerin görüşü, kültürel özelliklere saygının birlikte yaşamaya etkisiyle uyumludur?",
           ["Ali ve Emre", "Yalnız Zeynep", "Zeynep ve Emre", "Ali, Zeynep ve Emre"], "A", "zor", "Tip4a", "görselli + görüş", "belge", f"gorseller/{T}_09.svg", "c",
           "Farklı kültürel ögeleri paylaşmak tanışmayı ve dayanışmayı artırır.", "Ali tanımayı, Emre dayanışmayı vurgular. Zeynep'in görüşü paylaşmayı engeller. Cevap A.",
           {"B": "Zeynep'in görüşü paylaşmaya kapalıdır.", "C": "Zeynep'in görüşü uyumsuzdur.", "D": "Zeynep'in görüşü uyumsuzdur."}, cizim=cz("konuşma balonları", "V12")))

G[f"{T}_10"] = vg("SB.5.1.2_V07", zemin=True, bant={0: ["Kilim:", "İpler tezgâhta", "dokunarak", "yapılır."], 1: ["Çini:", "Desenli, sırlı,", "fırında pişmiş", "seramiktir."], 2: ["Ebru:", "Su üzerine", "serpilen boyayla", "desen sanatı"], 3: "?"}, bant_boy=90)
S.append(Q("Görseldeki panoda el sanatları tanıtılmaktadır. Kartlardan birinin açıklaması henüz yazılmamıştır.\n\nSoru işareti yerine aşağıdakilerden hangisi yazılmalıdır?",
           ["Kilim: İpler tezgâhta dokunarak yapılır.", "Çini: Desenli, sırlı, fırında pişmiş seramiktir.", "Hat: Kamış kalemle yazılan güzel yazı sanatıdır.", "Ebru: Su üzerine serpilen boyayla yapılan desen sanatıdır."],
           "C", "kolay", "Tip3h", "görselli + belge", "belge", f"gorseller/{T}_10.svg", "b",
           "Ürün hazırlanırken her görsel doğru açıklamayla eşleşmelidir.", "Boş kartta kamış kalem ve mürekkep hokkası vardır: hat. Cevap C.",
           {"A": "Kilim kartı doludur.", "B": "Çini kartı doludur.", "D": "Ebru kartı doludur."}, cizim=cz("pano", "V07, son kart boş")))

G[f"{T}_11"] = sutun_grafik("Mahalle kültür şenliğine katılan aile sayısı", ["2022", "2023", "2024", "2025"], [15, 20, 30, 45], eksen="Aile sayısı", ymax=50, adim=5)
S.append(Q("Bir mahallede her yıl farklı yörelerden ailelerin katıldığı bir kültür şenliği düzenlenmektedir.\n\nGrafiğe göre,\nI. Şenliğe katılan aile sayısı her yıl artmıştır.\nII. 2025'te katılan aile sayısı, 2022'dekinin üç katıdır.\nIII. 2025'te mahalledeki bütün aileler şenliğe katılmıştır.\n\nyargılarından hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "Yalnız III", "I ve II"], "D", "zor", "Tip5a", "öncüllü + grafikli", "grafik", f"gorseller/{T}_11.svg", "a",
           "Grafikte artış ve katlar hesaplanır; grafikte olmayan bilgiye ulaşılamaz.", "15 → 20 → 30 → 45 artmıştır (I). 15 × 3 = 45 (II). Mahalledeki aile sayısı verilmemiştir (III). Cevap D.",
           {"A": "II de doğrudur.", "B": "I de doğrudur.", "C": "III'e ulaşılamaz."}, kok_tipi="öncüllü", cizim=cz("sütun grafiği", "15, 20, 30, 45", "kod (svg)")))

S.append(Q("Okulun kültür şenliğinde dört şubenin her biri üç farklı yöresel yemek getirecektir. Her yemekten 12 porsiyon hazırlanacaktır.\n\nBuna göre şenlikte toplam kaç porsiyon yemek olacaktır?",
           ["120", "144", "156", "168"], "B", "orta", "Tip3f", "problem", "metin", None, "b",
           "Ortak sofra etkinlikleri planlanırken ihtiyaç hesaplanır.", "4 × 3 = 12 yemek; 12 × 12 = 144 porsiyon. Cevap B.",
           {"A": "10 yemek sayılmış.", "C": "13 yemek sayılmış.", "D": "14 yemek sayılmış."}))

G[f"{T}_13"] = vg("SB.5.1.2_V10", bant={0: "Defne", 1: "Ali", 2: "Ece", 3: "Emre"})
S.append(Q("Görselde Defne, Kütahyalı dedesinin yaptığı çini tabağı sınıfa tanıtmaktadır. Defne, bu tanıtımı okuldaki bütün öğrencilere ve ailelere de ulaştırmak istemektedir.\n\nDefne'nin amacına en uygun yol aşağıdakilerden hangisidir?",
           ["Sunumunu videoya kaydedip okulun internet sitesinde paylaşmak", "Tabağı evde saklayıp kimseye göstermemek", "Sunumu yalnızca öğretmenine anlatmak", "Tabağın resmini yalnızca kendi defterine çizmek"],
           "A", "zor", "Tip3k", "görselli + karar", "resim", f"gorseller/{T}_13.svg", "b",
           "Dijital ürünler kültürel özelliklerin çok kişiye ulaşmasını sağlar.", "Okulun internet sitesi bütün öğrencilere ve ailelere ulaşır. Cevap A.",
           {"B": "Saklamak paylaşmak değildir.", "C": "Yalnız bir kişiye ulaşır.", "D": "Defter yalnızca Defne'dedir."}, cizim=cz("resim", "V10")))

yaz_set(KAZ, T, "Sosyal Bilgiler 5 · SB.5.1.2 Kültürel Özelliklere Saygı · Test 05", OC, S, G)
