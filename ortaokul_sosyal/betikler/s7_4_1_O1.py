from s7_4_1_ortak import *
G = {}; S = []; T = "O1"
g = lambda n: f"gorseller/{T}_{n:02d}.svg"

G[f"{T}_01"] = kartlar([("Durum A", "Seçmenler oylarını kabinde, kimseye göstermeden kullanır.", {}), ("Durum B", "Devlet hastanesinde yaşlılara ücretsiz evde bakım hizmeti verilir.", {}), ("Durum C", "Bir kişi, belediyenin haksız bulduğu cezasını mahkemede iptal ettirir.", {}), ("Durum D", "Farklı inançtan öğrenciler aynı sınıfta eşit haklarla eğitim görür.", {})], sutun=2, baslik="Günlük hayattan durumlar")
S.append(OQ2("Kartlarda günlük hayattan dört durum verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
    [("a", "Her durumu Türkiye Cumhuriyeti'nin ilgili niteliğiyle eşleştiriniz.", "A demokratik, B sosyal, C hukuk, D laik devlet; her doğru eşleştirme 2 puan.", "Her doğru eşleştirme 2 puan; örneğin 3 doğru eşleştirme 6 puan.", 8, "b"),
     ("b", "Durumlardan BİRİNİ seçiniz ve bu durumun gerçekleşmemesi hâlinde toplumda ortaya çıkabilecek bir sorunu yazınız.", "Seçilen durumla tutarlı bir sorun: A, oyların baskı altında kullanılması; B, yaşlıların bakımsız kalması; C, haksızlıkların giderilememesi; D, inanç nedeniyle ayrımcılık ve toplumsal huzursuzluk.", "Sorun yazılmış ama seçilen durumla ilişkisi açıklanmamışsa 2 puan.", 4, "c")],
    "orta", "K5 + K18", g(1), "kart", "Nitelikler günlük hayattaki somut uygulamalarla tanınır.", "", cizim=cz("kartlar", "Durumlar", "kod (svg)")))

G[f"{T}_02"] = tablo_svg(["Nitelik", "Anlamı", "Örnek"], [["Demokratik devlet", "Egemenlik millete aittir", "Gizli oy, açık sayım"], ["Laik devlet", "Devlet herkese ücretsiz eğitim verir", "Din ve vicdan özgürlüğü"], ["Sosyal devlet", "Devlet vatandaşın refahını gözetir", "Bağımsız mahkemeler"], ["Hukuk devleti", "Herkes hukuk kurallarına bağlıdır", "Anayasa Mahkemesi denetimi"]], genis=[230, 400, 370], ust="Zeynep'in özet tablosu")
S.append(OQ2("Zeynep, Türkiye Cumhuriyeti'nin niteliklerini özetleyen bir tablo hazırlamıştır. Tabloda İKİ hata bulunmaktadır.\n\nAşağıdaki soruyu cevaplayınız.",
    [("a", "Tablodaki iki hatayı bulunuz ve her birinin doğrusunu yazınız.", "Laik devletin anlamı yanlış; doğrusu din ve devlet işlerinin ayrı olması, devletin bütün inançlara eşit uzaklıkta durması. Sosyal devletin örneği yanlış; doğrusu sağlık, eğitim, sosyal yardım gibi hizmetler. Her hata: bulma 3 + düzeltme 3.", "Hata bulunmuş ama doğrusu yazılmamışsa o hata için 3 puan. Doğru hücreyi yanlış gösteren her işaret için 2 puan düşülür; puan 0'ın altına inmez.", 12, "a")],
    "orta", "K1", g(2), "tablo", "Niteliklerin anlamları ve örnekleri birbirinden ayırt edilir.", "", cizim=cz("tablo", "Zeynep'in tablosu", "kod (svg)")))

G[f"{T}_03"] = balonlar([("Burak", "Laiklik, devletin dine karşı olması demektir.", dict(kiz=False, giysi=PAL[0], sac=1))])
S.append(OQ2("Görselde Burak'ın laiklikle ilgili düşüncesi verilmiştir. Burak'ın düşüncesi yanlıştır.\n\nAşağıdaki soruyu cevaplayınız.",
    [("a", "Burak'ın düşüncesini düzeltiniz ve düzeltmenizi Anayasa'daki bir hak ya da özgürlükle destekleyiniz.", "Düzeltme (6): Laiklik dine karşıtlık değildir; din ve devlet işlerinin ayrılması, devletin bütün inançlara eşit uzaklıkta durmasıdır. Destek (6): din ve vicdan özgürlüğü; kimse ibadete zorlanamaz, inancından dolayı kınanamaz.", "Yalnızca \"Burak yanlış söylüyor\" denmişse 0; düzeltme doğru ama destek yoksa 6 puan; destek doğru ama düzeltme eksikse 3 puan.", 12, "c")],
    "orta", "K2", g(3), "konuşma", "Laiklik din ve vicdan özgürlüğünün güvencesidir.", "", cizim=cz("konuşma balonu", "Burak'ın düşüncesi", "kod (svg)")))

G[f"{T}_04"] = sutun_grafik("Mahalle anketi: En çok ihtiyaç duyulan hizmet", ["Park", "Kütüphane", "Sağlık ocağı", "Spor salonu"], [45, 30, 80, 25], eksen="Kişi sayısı", ymax=100, adim=20, deger_yaz=True)
S.append(OQ2("Grafikte bir mahallede yapılan ankete göre en çok ihtiyaç duyulan hizmetler gösterilmiştir. Belediye, anket sonucuna göre bir hizmeti öncelikli olarak yapacaktır.\n\nAşağıdaki soruları cevaplayınız.",
    [("a", "Belediyenin öncelikli yapması gereken hizmeti grafikten belirleyiniz.", "Sağlık ocağı (80 kişi).", "Kısmi puan yoktur.", 3, "a"),
     ("b", "Belediyenin mahalleliye anket yapmasını ve bu hizmeti yapmasını Türkiye Cumhuriyeti'nin iki niteliğiyle ilişkilendirerek açıklayınız.", "Anket yapmak, vatandaşın görüşünü almak ve yönetime katılmak demokratik devlet (5). Sağlık hizmeti sunmak sosyal devlet (5). Her nitelik: adı 2 + ilişki 3.", "Nitelik adları doğru yazılmış ama ilişkisi açıklanmamışsa her biri için 2 puan.", 10, "c")],
    "orta", "K5", g(4), "grafik", "Demokratik ve sosyal devlet nitelikleri yerel yönetimlerde de görülür.", "", cizim=cz("sütun grafik", "Mahalle anketi", "kod (svg)")))

G[f"{T}_05"] = akis([("1", "Konu seç: Bir nitelik"), ("2", "Kanıt topla: Anayasa maddesi, haber, fotoğraf"), ("3", "?"), ("4", "Sınıfta sun")], yon='yatay')
S.append(OQ2("Akışta, Türkiye Cumhuriyeti'nin bir niteliğini özetleyen bir pano hazırlama süreci gösterilmiştir. Üçüncü adım boş bırakılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
    [("a", "Üçüncü adımda ne yapılması gerektiğini yazınız.", "Toplanan kanıtlarla nitelik özetlenir, pano tasarlanır ve hazırlanır (başlık, kısa açıklama, örnekler).", "Yalnızca \"pano yapılır\" yazılmışsa 2 puan.", 4, "b"),
     ("b", "Panonuz için bir nitelik seçiniz ve bu niteliği özetleyen TEK cümlelik bir pano başlığı ile İKİ örnek yazınız.", "Başlık niteliğin özünü doğru vermeli (4); her doğru örnek 3 puan. Örnek: \"Hukuk devleti: Kurallar herkes için geçerlidir.\" Örnekler: bağımsız mahkemeler, Anayasa Mahkemesi denetimi.", "Başlık nitelikle ilgili ama özü yansıtmıyorsa 2 puan; örneklerden yalnız biri doğruysa 3 puan.", 10, "b")],
    "orta", "K15 + K7", g(5), "şema", "Bir nitelik, anlamı ve örnekleriyle özetlenir.", "", cizim=cz("akış", "Pano süreci", "kod (svg)")))

S.append(OQ2("Anayasa'nın 4. maddesine göre, devletin niteliklerini belirleyen ilk üç maddenin değiştirilmesi teklif dahi edilemez.\n\nAşağıdaki soruyu cevaplayınız.",
    [("a", "Bu kuralın Türkiye Cumhuriyeti'nin geleceği için önemini İKİ gerekçeyle açıklayınız.", "Her gerekçe 6 puan. Örnekler: devletin temel yapısı ve rejimi güvence altına alınır; cumhuriyet, demokrasi, laiklik gibi kazanımlar geçici çoğunlukların kararıyla kaldırılamaz; ülke ve milletin bütünlüğü korunur; toplumun huzuru ve istikrarı sağlanır.", "Gerekçe var ama genel ve açıklamasızsa (\"önemli olduğu için\") her biri 2 puan.", 12, "c")],
    "zor", "K4", None, "metin", "Değiştirilemez maddeler devletin temel niteliklerini korur.", ""))

G[f"{T}_07"] = karsilastir(("Cumhuriyet", ["Egemenlik millete aittir", "Devlet başkanı seçimle gelir", "?"]), ("Saltanat", ["Egemenlik hükümdara aittir", "Hükümdar babadan oğula geçer", "Hükümdar ömür boyu görevde kalır"]))
S.append(OQ2("Görselde cumhuriyet ve saltanat yönetimleri karşılaştırılmıştır. Cumhuriyet sütunundaki son madde boştur.\n\nAşağıdaki soruları cevaplayınız.",
    [("a", "Boş maddeyi saltanat sütunundaki karşılığına uygun olarak tamamlayınız.", "Devlet başkanı belirli bir süre için görev yapar.", "\"Seçim yapılır\" gibi karşılığı tam vermeyen cevap 2 puan.", 4, "b"),
     ("b", "Cumhuriyet yönetiminin vatandaşlara sağladığı BİR avantajı yazınız ve bir örnekle açıklayınız.", "Avantaj (4) + örnek (5): yöneticilerini seçme, başarısız yöneticiyi seçimle değiştirme, yönetime katılma, eşitlik. Örnek: her seçimde oy kullanmak, aday olmak.", "Avantaj doğru, örnek yoksa 4 puan.", 9, "c")],
    "orta", "K18", g(7), "şema", "Cumhuriyette egemenlik millete aittir.", "", cizim=cz("karşılaştırma", "Cumhuriyet-saltanat", "kod (svg)")))

G[f"{T}_08"] = kartlar([("Öneri 1", "Sınıf kurallarını öğretmen tek başına belirlesin.", {}), ("Öneri 2", "Kuralları sınıf birlikte tartışıp oylasın; kurallar herkese, başkana da uygulansın.", {}), ("Öneri 3", "Kurallar yalnızca sınıf başkanı dışındaki öğrencilere uygulansın.", {})], sutun=1, baslik="Sınıf kuralı önerileri")
S.append(OQ2("Kartlarda bir sınıfın kurallarını belirlemek için yapılan üç öneri verilmiştir.\n\nAşağıdaki soruyu cevaplayınız.",
    [("a", "Hangi önerinin Türkiye Cumhuriyeti'nin niteliklerine en uygun olduğunu belirleyiniz. Seçiminizi İKİ nitelikle ilişkilendirerek gerekçelendiriniz.\nSeçimim: ______", "Seçim: Öneri 2 (2). Gerekçe 1 (5): tartışma ve oylama demokratik devlet. Gerekçe 2 (5): kuralların başkan dâhil herkese uygulanması hukuk devleti.", "Öneri 2 seçilmiş, tek nitelikle gerekçelendirilmişse 7 puan; başka öneri seçilmişse 0.", 12, "c")],
    "orta", "K4", g(8), "kart", "Demokrasi ve hukukun üstünlüğü okul hayatında da uygulanır.", "", cizim=cz("kartlar", "Öneriler", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
