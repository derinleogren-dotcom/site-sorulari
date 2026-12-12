import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.1.2"; OC = "SB.5.1.2 Kültürel özelliklere saygı duymanın birlikte yaşamaya etkisini yorumlayabilme"
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vg("SB.5.1.2_V15", bant={0: "Elif", 1: "Kerem", 2: "Ece", 3: "Yusuf"})
S.append(OQ("Yusuf, Hakkâri'den okulunuza yeni gelmiştir. Görselde teneffüste Yusuf'un bir sandalyede tek başına oturduğu, Elif, Kerem ve Ece'nin ise kendi aralarında konuştuğu görülmektedir.\n\nGörsele göre aşağıdaki soruları cevaplayınız.",
            [("a", "Elif'in Yusuf'u aralarına katmak için söyleyebileceği bir cümleyi yazınız.", "Örnek: \"Merhaba Yusuf, bizimle oynamak ister misin?\" / \"Bize Hakkâri'yi anlatır mısın?\" Yusuf'u davet eden, ilgi gösteren her cümle kabul edilir.", 4, "c"),
             ("b", "Yusuf'un yalnız oturmasının nedeni olabilecek bir durum yazınız.", "Okulda kimseyi tanımaması, yeni gelmiş olması, farklı karşılanmaktan çekinmesi, arkadaşlarının onu yanlarına çağırmaması gibi cevaplar kabul edilir.", 4, "a"),
             ("c", "Sınıfın, Yusuf'un yöresinin kültürünü tanımak için yapabileceği iki etkinlik yazınız.", "Yusuf'tan yöresinin yemeklerini, oyunlarını, türkülerini anlatmasını istemek; Hakkâri'yi tanıtan pano hazırlamak; yöresel bir oyunu birlikte oynamak vb. Her doğru etkinlik 2 puan.", 4, "b")],
            "kolay", "K7 + K4", f"gorseller/{T}_01.svg", "resim", "Yeni gelenin kültürünü tanımaya istekli olmak, onun gruba katılmasını kolaylaştırır.", "", cizim=cz("resim", "V15: yalnız oturan yeni öğrenci")))

G[f"{T}_02"] = vg("SB.5.1.2_V17", bant={0: "Halı", 1: "Çömlek vazo", 2: "Tezhip", 3: "Ahşap ev", 4: "Kağnı", 5: "Çay takımı"}, isaret={i: str(i + 1) for i in range(6)})
S.append(OQ("Görseldeki kartlarda kültürümüze ait bazı ögeler verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kartlardaki ögeleri numaralarıyla aşağıdaki tabloya yerleştiriniz.\n\nEl sanatı: ______\nGeleneksel yapı ve ulaşım: ______\nMutfak ve ikram kültürü: ______", "El sanatı: 1, 2, 3 · Geleneksel yapı ve ulaşım: 4, 5 · Mutfak ve ikram kültürü: 6. Her doğru yerleştirme 1 puan.", 6, "a"),
             ("b", "Bu ögelerden birini seçerek farklı yörelerden insanların birlikte yaşamasına nasıl katkı sağlayabileceğini yazınız.", "Örnek: Çay takımı; misafire çay ikramı komşuları bir araya getirir. Halı; farklı yörelerin desenleri sergilenince insanlar birbirinin kültürünü tanır. Ögeyle ilişkili, birlikte yaşamaya katkıyı açıklayan her cevap kabul edilir.", 6, "c")],
            "orta", "K3 + K7", f"gorseller/{T}_02.svg", "resim", "Kültürel ögeler sınıflandırılarak incelenir ve birlikte yaşamaya katkısı yorumlanır.", "", cizim=cz("kartlar", "V17: altı kültürel öge")))

G[f"{T}_03"] = vg("SB.5.1.2_V18", bant={0: "Bir yıl önce", 1: "Bugün"})
S.append(OQ("Görselde Ali'nin oturduğu sokağın bir yıl önceki ve bugünkü hâli verilmiştir. Bu sokakta farklı yörelerden gelen aileler yaşamaktadır.\n\nGörsele göre aşağıdaki soruları cevaplayınız.",
            [("a", "İki resim arasındaki değişimi bir cümleyle yazınız.", "Bir yıl önce Ali sokakta yalnızken bugün komşular ortak sofrada bir araya gelmiştir. Benzer anlamdaki cevaplar kabul edilir.", 4, "a"),
             ("b", "Bugünkü durumun komşuluk ilişkilerine iki etkisini yazınız.", "Komşular birbirini tanır; yardımlaşma artar; farklı yörelerin yemekleri ve gelenekleri öğrenilir; çocuklar arkadaş olur; güven artar. Her doğru etki 2 puan.", 4, "c"),
             ("c", "Ali, \"Sokağımız eskisinden daha huzurlu.\" demiştir. Görsele göre Ali'nin bu yorumunu destekleyen bir kanıt yazınız.", "Komşuların aynı sofrada oturup paylaşması, Ali'nin artık yalnız olmaması gibi görselden alınan kanıtlar kabul edilir.", 4, "c")],
            "orta", "K13 + K7", f"gorseller/{T}_03.svg", "resim", "Kültürel paylaşım komşuluk bağını ve huzuru artırır.", "", cizim=cz("önce/sonra", "V18")))

S.append(OQ("Kerem, sınıfta şöyle bir görüş öne sürmüştür:\n\n\"Başka bir yöreden gelen biri, bizim gibi konuşmalı, bizim yemeklerimizi yemeli ve bizim gibi giyinmelidir. Yoksa birlikte yaşayamayız.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kerem'in görüşüne katılıyor musunuz? Gerekçesiyle yazınız.", "Katılmıyorum. Birlikte yaşamak herkesin aynı olması değil, farklılıklara saygı göstermektir; farklılıklar toplumu zenginleştirir. Gerekçesi saygı ve zenginlik vurgusu taşıyan cevaplar tam puan.", 7, "c"),
             ("b", "Kerem'e, farklı yörelerden gelen arkadaşlarıyla birlikte yaşamayı kolaylaştıracak bir davranış öneriniz.", "Arkadaşlarının yörelerini merak edip sormak, onların geleneklerine katılmak, kendi kültürünü de paylaşmak vb.", 6, "b")],
            "orta", "K2", None, "metin", "Birlikte yaşamak farklılıkları yok etmek değil, onlara saygı duymaktır.", ""))

G[f"{T}_05"] = kartlar([("Ne zaman, nerede?", "Pazar günü saat 14.00, mahalle parkı", None), ("Sofra", "Her aile kendi yöresinden bir tatlı getirecek.", None),
                        ("Oyun köşesi", "Çocuklar büyüklerinden öğrendikleri yöresel oyunları birbirlerine öğretecek.", None), ("Müzik", "Farklı yörelerin türküleri birlikte söylenecek.", None)],
                       2, numara=False, baslik="Mahalle Kültür Buluşması")
S.append(OQ("Görselde bir mahallede düzenlenecek etkinliğin afişi verilmiştir.\n\nAfişe göre aşağıdaki soruları cevaplayınız.",
            [("a", "Afişte yer alan iki kültürel ögeyi yazınız.", "Yöresel tatlılar, yöresel oyunlar, türküler (herhangi ikisi).", 4, "a"),
             ("b", "Bu etkinliğin mahallede birlikte yaşamaya bir katkısını yazınız.", "Komşuların birbirini tanıması, farklı kültürlerin paylaşılması, kaynaşma ve dostluk vb.", 4, "c"),
             ("c", "Afişe eklenebilecek, kültürel özellikleri tanıtan yeni bir etkinlik öneriniz.", "Yöresel kıyafet gösterisi, el sanatları sergisi, büyüklerin masal anlatması, fotoğraf sergisi vb.", 4, "b")],
            "kolay", "K8 + K7", f"gorseller/{T}_05.svg", "belge", "Kültürel etkinlikler birlikte yaşamayı güçlendirir.", "", cizim=cz("afiş", "Kültür buluşması afişi", "kod (svg)")))

G[f"{T}_06"] = vg("SB.5.1.2_V19", bant={0: "Elif", 1: "Kerem"})
S.append(OQ("Görselde Elif ile Kerem, sınıf panosuna \"Kültürlerimiz zenginliğimizdir\" konulu bir afiş hazırlamak için plan yapmaktadır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Afiş için konuya uygun bir başlık yazınız.", "Örnek: \"Farklıyız, Birlikteyiz\", \"Her Yöre Bir Renk\". Konuyla ilgili özgün başlıklar kabul edilir.", 4, "b"),
             ("b", "Afişe koyulabilecek iki resim ya da öge yazınız.", "Yöresel kıyafetler, halı ve kilim desenleri, yöresel yemekler, halk oyunları, el sanatları vb. Her doğru öge 2 puan.", 4, "b"),
             ("c", "Elif afişi okul koridoruna, Kerem ise videoya dönüştürüp okulun internet sitesine koymayı önermiştir. Hangi önerinin daha çok kişiye ulaşacağını gerekçesiyle yazınız.", "Kerem'in önerisi; internet sitesine okul dışındaki aileler ve başka kişiler de ulaşabilir. (Koridor tercih edilirse okulda herkesin göreceği gerekçesiyle kısmi puan verilir.)", 5, "b")],
            "orta", "K7 + K4", f"gorseller/{T}_06.svg", "resim", "Kültürel özellikler yazılı, görsel ve dijital ürünlere dönüştürülerek paylaşılır.", "", cizim=cz("resim", "V19: boş pano")))

S.append(OQ("Ece, sınıftaki bazı davranışların kültürel özelliklere saygılı olup olmadığını tabloda işaretlemiştir. Öğretmeni tablodaki iki işaretin hatalı olduğunu söylemiştir.\n\nTabloyu inceleyerek aşağıdaki soruları cevaplayınız.",
            [("a", "Hatalı işaretlenmiş iki davranışın numarasını yazınız.", "2 ve 3.", 6, "a"),
             ("b", "Hatalı işaretlenen davranışlardan birinin neden saygılı ya da saygısız olduğunu açıklayınız.", "2: Arkadaşının söyleyişini taklit edip gülmek alay etmektir, saygısızdır. 3: Yöresel bir türküyü birlikte öğrenmek paylaşmadır, saygılıdır. Birinin doğru açıklanması yeterlidir.", 7, "c")],
            "orta", "K1", None, "tablo", "Saygı merak etme ve paylaşmayla, saygısızlık alay ve küçümsemeyle ortaya çıkar.", "",
            tablo={"baslik": ["No", "Davranış", "Saygılı", "Saygısız"], "satirlar": [["1", "Yeni gelen arkadaşına yöresini sormak", "✓", ""], ["2", "Arkadaşının yöresel söyleyişini taklit edip gülmek", "✓", ""],
                                                                                   ["3", "Başka bir yörenin türküsünü sınıfça öğrenmek", "", "✓"], ["4", "Komşusunun yöresel yemeğini tadıp tarifini sormak", "✓", ""]]}))

S.append(OQ("Aşağıda bir öğrencinin çevresinden verdiği örnek yer almaktadır:\n\n\"Komşumuz Gül Teyze Rize'den geldi. Bize kendi yöresinin muhlamasını ikram etti. Biz de onu bayram sofrasına davet ettik.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Siz de kendi çevrenizden, farklı kültürel özellikleri paylaşmaya bir örnek yazınız.", "Öğrencinin çevresinden; ikram, ziyaret, düğün, bayram, oyun, türkü paylaşımı içeren gerçekçi her örnek kabul edilir.", 7, "c"),
             ("b", "Yazdığınız örnekteki paylaşımın birlikte yaşamaya bir yararını yazınız.", "Komşuluk bağının güçlenmesi, birbirini tanıma, dostluk, yardımlaşma vb.", 6, "c")],
            "kolay", "K18", None, "metin", "Kendi yaşantısından örnek vermek ÖÇ'nün ifade etme bileşenini ölçer.", ""))

yaz_set(KAZ, T, "Sosyal Bilgiler 5 · SB.5.1.2 Kültürel Özelliklere Saygı · OYSS 1", OC, S, G, oyss=True)
