from s5_2_3_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V02", bant={0: "Öğretmen", 1: "Ali", 2: "Zeynep", 3: "Defne", 4: "Can"})
S.append(OQ("Görselde bir tatbikat sırasında öğrencilerin toplanma alanına gidişi verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Yeşil tabelanın gösterdiği yerin adını ve bu yerin ne işe yaradığını yazınız.", "Toplanma alanı. Afetten sonra insanların güvenle toplandığı, yoklama alınan ve yardım beklenen açık alandır. Ad 2, görev 2 puan.", 4, "b"),
             ("b", "Toplanma alanına giderken uyulması gereken İKİ kural yazınız.", "Koşmamak, itişmemek, sırayla yürümek, görevlilerin yönlendirmesine uymak, geri dönmemek vb. Her doğru kural 2 puan.", 4, "b"),
             ("c", "Bir toplanma alanının taşıması gereken bir özelliği yazınız.", "Açık ve geniş olmalı; binalardan, elektrik direklerinden ve ağaçlardan uzak olmalı; herkesin kolayca ulaşabileceği yerde olmalı.", 4, "a")],
            "kolay", "K15", f"gorseller/{T}_01.svg", "görsel", "Toplanma alanları afet sonrası güvenli buluşma yerleridir.", "", cizim=cz("sahne", "Tahliye (V02)")))

G[f"{T}_02"] = vv("V04", bant={0: "", 1: "", 2: "", 3: ""})
S.append(OQ("Görselde başlığı ve mesajları boş bırakılmış bir farkındalık afişi verilmiştir. Öğretmen, afişin simgelere uygun doldurulmasını istemiştir. Örnek olarak ilk mesajı şöyle yazmıştır:\n\nDeprem çantası simgesi → \"Çantanı hazırla: su, fener, düdük, ilk yardım malzemesi.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Afiş için konuya uygun bir başlık yazınız.", "Örnek: Afetlere Hazırlıklı Olalım. Üç simgeyi de kapsayan başlık tam puan; yalnızca birini kapsayan başlık 1 puan.", 3, "b"),
             ("b", "Öğretmenin örneğini model alarak, toplanma alanı ve yangın söndürücü simgeleri için siz de birer mesaj yazınız.", "Örnek: Toplanma alanını öğren, afetten sonra orada buluş. / Yangın söndürücünün yerini öğren, küçük yangında kullan. Simgeye uygun her mesaj 4 puan.", 8, "b"),
             ("c", "Bu afişin okulda nereye asılması en uygundur? Gerekçesiyle yazınız.", "Giriş kapısı, koridor, kantin gibi çok kişinin geçtiği bir yer; böylece çok kişi görür.", 3, "a")],
            "orta", "K18 + K7", f"gorseller/{T}_02.svg", "belge", "Afiş mesajları kısa, anlaşılır ve simgelerle uyumlu olmalıdır.", "", cizim=cz("afiş", "Boş afiş (V04)")))

G[f"{T}_03"] = vv("V07", isaret=N4, bant={0: "Deprem", 1: "Sel", 2: "Heyelan", 3: "Orman yangını"})
S.append(OQ("Görselde dört afet numaralandırılmıştır.\n\nAşağıdaki tabloyu görselden yararlanarak doldurunuz.\n\nNo · Bu afete karşı alınabilecek bir önlem · Bu afetle ilgili yapılabilecek bir farkındalık etkinliği\n1 · ______ · ______\n2 · ______ · ______\n3 · ______ · ______\n4 · ______ · ______",
            [("a", "Tablonun ikinci sütununu doldurunuz.", "1: dayanıklı bina, eşyaları sabitleme · 2: dere yataklarına ev yapmamak · 3: yamaçları ağaçlandırmak · 4: ormanda ateş yakmamak. Her doğru önlem 2 puan.", 8, "a"),
             ("b", "Tablonun üçüncü sütununda istediğiniz iki satırı doldurunuz.", "Örnek: deprem tatbikatı, sel broşürü, fidan dikimi, yangın söndürücü eğitimi, afiş, sunum. Afete uygun her etkinlik 3 puan.", 6, "a")],
            "orta", "K3", f"gorseller/{T}_03.svg", "görsel", "Her afet için farklı önlemler alınır ve farklı etkinlikler planlanır.", "", cizim=cz("2×2", "Afet türleri (V07)")))

G[f"{T}_04"] = vv("V08", bant={0: "1. durum", 1: "2. durum"}, bant_kalin=True)
S.append(OQ("Görselde bir odadaki kitaplığın iki farklı durumu verilmiştir. 2. durumda kitaplığın üst köşelerine, kitaplığı duvara bağlayan metal parçalar takılmıştır. Bir öğrenci şöyle demiştir:\n\n\"2. durumdaki küçük bir önlem, deprem sırasında hayat kurtarabilir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kitaplığın üst köşelerine takılan parçalar ne işe yarar?", "Kitaplığı duvara sabitler, devrilmesini önler.", 3, "b"),
             ("b", "Öğrencinin görüşünü İKİ gerekçeyle destekleyiniz.", "Sabitlenmiş kitaplık devrilmez, yanındaki kişileri yaralamaz; devrilen eşyalar kapı ve koridorları kapatmaz, kaçış yolu açık kalır. Her gerekçe 3 puan.", 6, "c"),
             ("c", "Evlerde duvara sabitlenmesi gereken başka bir eşya yazınız.", "Dolap, buzdolabı, televizyon, ayna, raf, şofben vb.", 3, "a")],
            "kolay", "K13", f"gorseller/{T}_04.svg", "görsel", "Eşyaları sabitlemek depremden önce alınabilecek basit bir önlemdir.", "", cizim=cz("önce/sonra", "Kitaplık (V08)")))

G[f"{T}_05"] = vv("V13", isaret=N4, bant={0: "Bahçede bekleme", 1: "Sıranın yanında korunma", 2: "Evde hazırlık", 3: "Sınıftan sırayla çıkış"})
S.append(OQ("Görselde bir depremle ilgili dört durum numaralandırılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Durumları oluş sırasına göre yazınız.", "3 – 2 – 4 – 1. Tamamen doğru sıra 4 puan; iki durum yer değiştirmişse 2 puan.", 4, "b"),
             ("b", "Her durumun depremden önce mi, deprem anında mı, depremden sonra mı yaşandığını yazınız.\n\n1: ____  2: ____  3: ____  4: ____", "1: sonra · 2: an · 3: önce · 4: sonra. Her doğru cevap 2 puan.", 8, "b")],
            "kolay", "K10", f"gorseller/{T}_05.svg", "görsel", "Afetlere karşı önce, an ve sonra yapılacaklar farklıdır.", "", cizim=cz("4 panel", "V13")))

G[f"{T}_06"] = vv("V16", bant={0: "Anne", 1: "Ali", 2: ["Çantamızı birlikte", "hazırlayalım. Her nesnenin", "bir görevi var."]})
S.append(OQ("Görselde Ali ve annesinin evde deprem çantası hazırladığı an verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Deprem çantasına konulacak BEŞ malzemeyi ve her birinin görevini yazınız.", "Örnek: su (içmek), fener (karanlıkta görmek), düdük (yerini bildirmek), ilk yardım malzemesi (yaraları temizlemek), radyo (haber dinlemek), pil, battaniye, kuru yiyecek. Her doğru malzeme 1, görevi 1 puan; en fazla 10 puan.", 10, "a"),
             ("b", "Çantanın evde nerede saklanması gerektiğini yazınız.", "Herkesin bildiği, kolay ulaşılan bir yerde; örneğin kapının yanında.", 2, "a")],
            "kolay", "K7", f"gorseller/{T}_06.svg", "görsel", "Deprem çantasındaki her malzemenin bir görevi vardır.", "", cizim=cz("sahne", "Evde çanta (V16)")))

G[f"{T}_07"] = vv("V21", isaret=N4, bant={0: "Afiş hazırlama", 1: "Tatbikat", 2: "Sunum", 3: "Fidan dikimi"})
S.append(OQ("Görselde dört farkındalık etkinliği numaralandırılmıştır. Bir sınıf, okulun anasınıfındaki 5 yaşındaki çocuklara depremde yapılacakları öğretmek istemektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu hedef kitle için en uygun etkinliği seçiniz ve İKİ gerekçeyle açıklayınız.", "2 (tatbikat). Küçük çocuklar okuma bilmez; uygulayarak ve oyunla daha iyi öğrenir; çök-kapan-tutun hareketini bizzat yapar. Seçim 2, her gerekçe 3 puan. Gerekçeli başka seçimler (resimli afiş vb.) gerekçe puanı alır.", 8, "a"),
             ("b", "Seçtiğiniz etkinliği küçük çocuklar için daha eğlenceli hâle getirmek için bir öneri yazınız.", "Şarkı, oyun, kukla, resimli kartlar kullanmak vb.", 4, "b")],
            "orta", "K4", f"gorseller/{T}_07.svg", "görsel", "Etkinlik türü hedef kitlenin yaşına uygun seçilir.", "", cizim=cz("2×2", "Etkinlik türleri (V21)")))

S.append(OQ("Bir öğrenci, farkındalık etkinliğindeki çalışmaları aşağıdaki kurala göre kodlamaktadır:\n\nP: Planlama · U: Uygulama · D: Değerlendirme\nÖrnek: \"Etkinliğin amacını belirlemek\" → P\n\n1. Hedef kitleyi belirlemek\n2. Mahallede broşür dağıtmak\n3. Katılanlara anket uygulamak\n4. Okulda tatbikat yapmak\n5. Görevleri paylaştırmak\n6. Anket sonuçlarına göre eksikleri yazmak\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Altı çalışmayı kurala göre kodlayınız.", "1: P · 2: U · 3: D · 4: U · 5: P · 6: D. Her doğru kod 1,5 puan.", 9, "a"),
             ("b", "Kodu \"D\" olacak yeni bir çalışma örneği yazınız.", "Görüş panosu hazırlamak, katılanlarla görüşme yapmak, hedefe ulaşılıp ulaşılmadığını karşılaştırmak vb.", 3, "c")],
            "orta", "K9", None, "metin", "Etkinlik çalışmaları ait oldukları aşamaya göre sınıflandırılabilir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
