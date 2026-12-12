import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.1.2"; OC = "SB.5.1.2 Kültürel özelliklere saygı duymanın birlikte yaşamaya etkisini yorumlayabilme"
G = {}; S = []; T = "O3"

G[f"{T}_01"] = vg("SB.5.1.2_V17", isaret={i: str(i + 1) for i in range(6)})
S.append(OQ("Okulunuzda bir \"Kültür Müzesi\" köşesi açılacaktır. Görseldeki numaralı ögeler müzede sergilenecektir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ögelerden ikisini seçerek her biri için ögenin adını ve ne işe yaradığını anlatan birer cümlelik tanıtım kartı yazınız.", "Örnek: 1 Halı: Evlerin zeminini süsler ve ısıtır; desenleri yöreden yöreye değişir. 5 Kağnı: Eskiden köylerde yük taşımak için kullanılan öküz arabasıdır. Her doğru kart 4 puan.", 8, "b"),
             ("b", "Bu müze köşesinin farklı yörelerden gelen öğrencilerin birlikte yaşamasına bir katkısını yazınız.", "Öğrencilerin birbirinin kültürünü tanıması, ortak mirası fark etmesi, saygının artması vb.", 6, "c")],
            "orta", "K7", f"gorseller/{T}_01.svg", "resim", "Kültürel ögeler tanıtım kartı gibi ürünlere dönüştürülür.", "", cizim=cz("kartlar", "V17, adlar yazılmamış")))

G[f"{T}_02"] = vg("SB.5.1.2_V16", bant={0: "Ayla", 1: "Hasan", 2: "Hatice", 3: "Osman", 4: "Ahmet", 5: "Defne"})
S.append(OQ("Görselde mahalle şenliği görülmektedir. Gelecek yıl şenliğe çok daha fazla aile katılacaktır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Şenlikte herkesin kendini rahat ve değerli hissetmesi için uyulması gereken iki kural yazınız.", "Hiçbir yörenin yemeği, kıyafeti ya da konuşması küçümsenmez; her aile kendi kültürünü tanıtma fırsatı bulur; sıra ve düzen korunur vb. Her doğru kural 3 puan.", 6, "b"),
             ("b", "Şenliğe eklenebilecek ve farklı yörelerden insanları kaynaştıracak bir etkinlik öneriniz.", "Ortak halay ve horon gösterisi, yöresel oyun yarışması, büyüklerin masal anlattığı köşe, el sanatları atölyesi vb.", 7, "b")],
            "orta", "K7", f"gorseller/{T}_02.svg", "resim", "Birlikte yaşamayı güçlendiren etkinlikler kurallar ve katılımla planlanır.", "", cizim=cz("resim", "V16")))

G[f"{T}_03"] = vg("SB.5.1.2_V18", bant={0: "1. resim", 1: "2. resim"})
S.append(OQ("Görseldeki iki resim aynı sokakta çekilmiş iki farklı anı göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi resimdeki gibi bir sokakta yaşamak istediğinizi seçiniz ve iki gerekçe yazınız.\n\nSeçimim: ______\nGerekçelerim: ______", "Seçim: 2. resim. Gerekçeler: Komşular birbirini tanır; paylaşma ve yardımlaşma vardır; çocuklar yalnız kalmaz; farklı yörelerin yemekleri tanınır. Seçim 2, her gerekçe 3 puan.", 8, "c"),
             ("b", "1. resimdeki sokağın 2. resimdeki gibi olması için çocukların yapabileceği bir şey yazınız.", "Komşu çocuklarını oyuna çağırmak, ailelerine komşu ziyareti önermek, sokak şenliği fikri vermek vb.", 6, "b")],
            "kolay", "K4", f"gorseller/{T}_03.svg", "resim", "Seç ve gerekçelendir; birlikte yaşamanın yararlarını ifade etme.", "", cizim=cz("önce/sonra", "V18")))

G[f"{T}_04"] = vg("SB.5.1.2_V19", bant={0: "Elif", 1: "Kerem", 2: ["Kültürlerimiz", "zenginliğimizdir"]}, bant_boy=60, zemin=True)
S.append(OQ("Elif ile Kerem, panoya hazırladıkları \"Kültürlerimiz zenginliğimizdir\" afişini dijital bir ürüne de dönüştürmek istemektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Afişi dijital bir ürüne dönüştürmek için izlenebilecek üç adımı sırasıyla yazınız.", "Örnek: 1. Afişteki bilgileri ve resimleri toplamak, 2. Bilgisayarda sunum ya da kısa video hazırlamak, 3. Okulun internet sitesinde ya da sınıf ekranında paylaşmak. Mantıklı sırayla her adım 3 puan.", 9, "b"),
             ("b", "Dijital ürünün afişe göre bir üstünlüğünü yazınız.", "Daha çok kişiye ulaşması, ses ve hareket içerebilmesi, uzun süre saklanabilmesi vb.", 5, "b")],
            "zor", "K16 + K7", f"gorseller/{T}_04.svg", "resim", "Kültürel özellikler farklı türde ürünlere dönüştürülebilir.", "", cizim=cz("resim", "V19, pano başlıklı")))

G[f"{T}_05"] = vg("SB.5.1.2_V20", bant={0: "Osman Dede", 1: "Emre", 2: "Zeynep"})
S.append(OQ("Görselde Emre ile Zeynep, Osman Dede ile röportaj yapmaktadır. Osman Dede şunları anlatmıştır:\n\n\"Gençliğimde köyümüzde düğünler üç gün sürerdi. Düğün evinin yemeğini bütün komşular birlikte pişirir, misafirler köydeki evlerde ağırlanırdı.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Osman Dede'nin anlattığı düğün geleneğinde birlikte yaşamayı güçlendiren bir davranış yazınız.", "Komşuların yemeği birlikte pişirmesi ya da misafirleri evlerinde ağırlaması.", 7, "a"),
             ("b", "Günümüzde çevrenizde görülen benzer bir dayanışma örneği yazınız.", "Düğün ya da cenazelerde komşuların yardım etmesi, hastaya yemek götürülmesi, taşınan komşuya yardım edilmesi vb.", 8, "c")],
            "kolay", "K7", f"gorseller/{T}_05.svg", "resim", "Gelenekler dayanışma yoluyla birlikte yaşamayı güçlendirir.", "", cizim=cz("resim", "V20")))

G[f"{T}_06"] = vg("SB.5.1.2_V21", bant={0: "Ayşe", 1: "Can", 2: "Defne"})
S.append(OQ("Görseldeki parkta bir \"oyun günü\" düzenlenecektir. Ayşe, Can ve Defne kendi yörelerinden birer oyun öğretecektir. Oyun günü sırasında çocuklar arasında \"Hangi oyunun kuralı doğru?\" diye bir tartışma çıkabileceğini düşünen Defne endişelenmektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Oyun gününün çocuklara iki yararını yazınız.", "Yeni oyunlar öğrenme, arkadaşlık, birbirinin kültürünü tanıma, birlikte eğlenme vb. Her doğru yarar 3 puan.", 6, "c"),
             ("b", "Defne'nin endişelendiği tartışmayı önlemek için bir çözüm öneriniz.", "Her oyunu tanıtan kişinin kendi yöresindeki kuralları anlatması ve oyunun o kurallarla oynanması; farklı kuralların bir zenginlik olarak kabul edilmesi vb.", 8, "b")],
            "zor", "K7 + K4", f"gorseller/{T}_06.svg", "resim", "Farklılıklardan doğabilecek anlaşmazlıklar saygı ve uzlaşmayla çözülür.", "", cizim=cz("resim", "V21")))

G[f"{T}_07"] = kavram("Birlikte yaşamayı güçlendiren davranışlar", [("Komşuya hoş geldin", "ziyareti yapmak"), ("Bayramlarda", "ikramlaşmak"), ("Farklı söyleyişleri", "taklit edip gülmek"), ("Yöresel oyunları", "birlikte oynamak")])
S.append(OQ("Bir öğrenci görseldeki kavram haritasını hazırlamıştır. Öğretmeni haritadaki dallardan birinin yanlış olduğunu söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Yanlış olan dalı yazınız ve neden yanlış olduğunu açıklayınız.", "\"Farklı söyleyişleri taklit edip gülmek\" yanlıştır; alay etmektir, kültürel özelliklere saygısızlıktır ve birlikte yaşamayı zayıflatır. Dal 4, açıklama 6 puan.", 10, "a"),
             ("b", "Yanlış dalın yerine yazılabilecek doğru bir davranış yazınız.", "Farklı yöreden gelen arkadaşına yöresini sormak, yöresel yemekleri tatmak, türkü öğrenmek vb.", 6, "c")],
            "orta", "K1", f"gorseller/{T}_07.svg", "şema", "Hatalı kavram haritasını düzeltme.", "", cizim=cz("kavram haritası", "Bir dalı hatalı", "kod (svg)")))

yaz_set(KAZ, T, "Sosyal Bilgiler 5 · SB.5.1.2 Kültürel Özelliklere Saygı · OYSS 3", OC, S, G, oyss=True)
