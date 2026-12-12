from s6_1_3_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V04", bant={0: ["1. Hayvanlar sahipleri", "tarafından bırakılıyor."], 1: ["2. Mahallede barınak", "yok."], 2: ["3. Kısırlaştırma", "yapılmıyor."]})
S.append(OQ("Görselde muhtarlıkta sahipsiz sokak hayvanları sorunu için yapılan toplantı gösterilmiştir. Katılımcılar sorunun nedenleri hakkında balonlardaki görüşleri dile getirmiştir.\n\nBir öğrenci şu yorumu yapmıştır: \"Toplantıdakiler sorunun nedenlerine farklı açılardan bakmaktadır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu yorumu destekleyen İKİ kanıtı görselden yazınız.", "Birinci görüş insanların davranışını (hayvanların bırakılması), ikinci görüş barınak eksikliğini, üçüncü görüş kısırlaştırma yapılmamasını neden olarak gösterir. Farklı açıları gösteren her kanıt 4 puan.", 8, "b"),
             ("b", "Üç görüşü birlikte dikkate alan bir çözüm önerisi yazınız.", "Örnek: hayvan sahiplerini bilinçlendirme kampanyası, belediyeyle iş birliğiyle barınak kurulması ve kısırlaştırma çalışması. Her görüşe yönelik bölüm 2 puan.", 6, "ç")],
            "orta", "K13", f"gorseller/{T}_01.svg", "resim", "Farklı görüşleri birlikte dikkate alan öneriler daha kapsamlıdır.", "", cizim=cz("sahne", "Muhtarlık toplantısı (V04)")))

G[f"{T}_02"] = vv("V11", isaret={0: "1", 1: "2", 2: "3", 3: "4", 4: "5"})
S.append(OQ("Görselde bir mahallenin krokisi verilmiştir. Krokinin üst sırasında soldan sağa okul, park ve market; alt sırasında apartman, hastane ve cami bulunur. Sağ üst köşedeki ok kuzeyi gösterir; numaralar yalnızca yer bulmaya yardım eder. Mahallede şu sorunlar fark edilmiştir:\n\n• Okulun önündeki yoldan araçlar hızlı geçiyor.\n• Parkta çöp kutusu yok.\n• Hastaneye gelenler, hastanenin batısındaki yola gelişigüzel park ediyor.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her sorun için bir çözüm önerisi yazınız ve önerinin uygulanacağı yeri kroki üzerinde bir çarpı (X) ile işaretleyiniz.", "Örnek: okul önüne yaya geçidi ya da hız kesici (okulun güneyindeki yatay yolda ya da doğusundaki dikey yolda X); parka çöp kutusu (parkta X); hastane yanına otopark ya da park yasağı levhası (hastanenin batısındaki yolda, 1 numara çevresinde X). Her öneri 2, doğru yer 2 puan.", 12, "c")],
            "orta", "K5", f"gorseller/{T}_02.svg", "harita", "Çözüm önerileri sorunun yaşandığı yere göre planlanır.", "", cizim=cz("kroki", "Mahalle krokisi (V11)")))

G[f"{T}_03"] = vv("V08", bant={0: "Dilek-Öneri Kutusu", 1: ["1. Top oynayacak", "yer yok."], 2: ["2. Bahçede", "gölge yok."], 3: ["3. Kantin sırası", "çok uzun."], 4: ["4. Bahçede bank", "az."]})
S.append(OQ("Görselde bir okulun dilek-öneri kutusundan çıkan dört kart gösterilmiştir. Öğrenci meclisi bu kartları okul yönetimine düzenli bir öneri olarak sunacaktır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kartları konularına göre iki gruba ayırınız ve her gruba bir başlık veriniz.", "Bahçe düzeni: 1, 2, 4; kantin: 3. Doğru gruplama 4, başlıklar 2 puan.", 6, "ç"),
             ("b", "Bahçeyle ilgili kartları birleştirerek okul yönetimine sunulacak tek bir öneri cümlesi yazınız.", "Örnek: \"Bahçenin bir bölümüne top oynama alanı ayrılmasını, oturma alanına gölgelik ve yeni banklar konmasını öneriyoruz.\" Üç kartı da içeren öneri 6 puan; iki kart 4, bir kart 2.", 6, "ç")],
            "orta", "K8", f"gorseller/{T}_03.svg", "belge", "Benzer öneriler birleştirilerek düzenli bir öneri hâline getirilir.", "", cizim=cz("belge", "Dilek-öneri kartları (V08)")))

G[f"{T}_04"] = vv("V07", bant={i: f"{i + 1}. adım" for i in range(5)})
S.append(OQ("Görselde bir toplumsal sorunu çözmek için izlenebilecek beş adım simgelerle gösterilmiştir: büyüteç fark etmeyi, konuşma balonu tartışmayı, ampul çözüm üretmeyi, sandık oylamayı, fidan uygulamayı simgeler.\n\n6/D sınıfında şu süreç yaşanmıştır:\n\"Öğrenciler sınıfta çok kâğıt atıldığını gördü. Bunun nedenlerini konuştular; bazıları defter arkalarının kullanılmadığını, bazıları müsvedde kâğıt bulunmadığını söyledi. Sonra 'müsvedde kutusu', 'iki yüzlü kullanım' ve 'dijital ödev' önerileri hazırlandı. Yapılan oylamada müsvedde kutusu kazandı. Ertesi gün sınıfa bir müsvedde kutusu kondu.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Metindeki süreci \"Adım · Simge · 6/D sınıfında yapılan\" başlıklı bir tabloya aktarınız.", "1 büyüteç – kâğıt israfının fark edilmesi; 2 balon – nedenlerin konuşulması; 3 ampul – üç önerinin hazırlanması; 4 sandık – oylama, müsvedde kutusunun kazanması; 5 fidan – kutunun sınıfa konması. Her doğru satır 2 puan.", 10, "ç"),
             ("b", "Uygulamadan bir ay sonra sınıfın yapması gereken bir adım daha öneriniz ve nedenini yazınız.", "Örnek: sonucu değerlendirmek, atılan kâğıt miktarını ölçmek; işe yaramadıysa diğer önerileri denemek. Öneri 2, neden 2 puan.", 4, "c")],
            "orta", "K3", f"gorseller/{T}_04.svg", "şema", "Sorun çözme süreci adım adım ilerler ve sonunda değerlendirilir.", "", cizim=cz("akış", "Beş adım (V07)")))

S.append(OQ("Selin şöyle demiştir:\n\n\"Oylamada kazanan öneri uygulanır. Kaybeden önerileri savunanların görüşlerinin artık hiçbir önemi kalmaz.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Selin'in görüşünün hatalı yönünü açıklayınız.", "Görüşün hatalı olduğunu belirtme (2). Açıklama (4): kaybeden görüşler de değerlidir; kazanan önerinin eksiklerini gidermek ve uygulamayı geliştirmek için kullanılabilir; azınlıktaki kişilerin görüşlerine saygı gösterilir.", 6, "ç"),
             ("b", "Kazanan önerinin uygulanmasında kaybeden görüşlerden nasıl yararlanılabileceğine bir örnek veriniz.", "Örnek: oylamada müsvedde kutusu kazandıysa \"iki yüzlü kullanım\" önerisi de kutunun üstüne hatırlatma olarak yazılabilir. Uygun ve somut örnek 6 puan.", 6, "ç")],
            "orta", "K2", None, "metin", "Çoğunluk kararı uygulanırken farklı görüşler de dikkate alınır.", ""))

G[f"{T}_06"] = sutun_grafik("Okul önünde sabah kaza tehlikesi yaşanan gün sayısı", ["Eylül", "Ekim", "Kasım", "Aralık"], [12, 14, 5, 3], eksen="Gün sayısı", ymax=16, adim=2, deger_yaz=True)
S.append(OQ("Bir okulun önüne kasım ayının başında yaya geçidi çizilmiş ve hız kesici yapılmıştır. Grafikte okul nöbetçilerinin kaydettiği, sabahları kaza tehlikesi yaşanan gün sayıları verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Uygulamadan önceki iki ayda ve sonraki iki ayda kaza tehlikesi yaşanan toplam gün sayılarını hesaplayınız.", "Önce: 12 + 14 = 26 gün (2); sonra: 5 + 3 = 8 gün (2).", 4, "a"),
             ("b", "Yakındaki başka bir okulun önüne de aynı uygulamanın yapılmasını savunan bir konuşma metni yazınız. Metninizde grafikteki verileri kanıt olarak kullanınız.", "Öneri açıkça belirtilmeli (2); veriye dayalı kanıt, örneğin \"26 günden 8 güne düştü\" (4); öğrenci güvenliği gibi bir gerekçe (2).", 8, "d")],
            "orta", "K10", f"gorseller/{T}_06.svg", "grafik", "Uygulamanın sonuçları veriyle gösterilerek öneri savunulur.", "", cizim=cz("sütun grafiği", "12-14-5-3", "kod (svg)")))

S.append(OQ("Mahallenizde sahipsiz sokak hayvanlarının sayısı her yıl artmaktadır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Bu sorun için ÜÇ farklı çözüm önerisi yazınız. Her önerinin yanına, öneriyi kimin ya da hangi kurumun uygulayabileceğini belirtiniz.", "Örnek: barınak kurmak – belediye; kısırlaştırma ve aşı – belediye veterinerleri; mama ve su noktaları – mahalle sakinleri, gönüllüler; sahiplendirme günleri – okul, gönüllü kuruluşlar; hayvanları sokağa bırakmama konusunda bilgilendirme – okul, muhtarlık. Her öneri 2, uygun uygulayıcı 2 puan.", 12, "c")],
            "zor", "K7", None, "metin", "Toplumsal sorunlara farklı kişi ve kurumların katkısıyla çözüm üretilir.", ""))

S.append(OQ("Bir mahallede parkın yanındaki boş arsa için iki öneri vardır:\n\n1. Arsaya otopark yapılması\n2. Arsaya çocuk oyun alanı yapılması\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Desteklediğim öneri: ________\nÖnerimi destekleyen İKİ gerekçe: ________\nKarşı görüştekilerin söyleyebileceği bir itiraz: ________\nBu itiraza vereceğim cevap ya da itirazı dikkate alarak önerimde yapacağım değişiklik: ________", "Seçim puanlanmaz. İki uygun gerekçe (3 + 3); karşı görüşe uygun itiraz (3); itiraza uygun cevap ya da uzlaşmaya yönelik değişiklik (3).", 12, "d")],
            "orta", "K4", None, "metin", "Öneri savunulurken karşı görüşler de dikkate alınır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
