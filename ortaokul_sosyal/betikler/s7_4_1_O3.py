from s7_4_1_ortak import *
G = {}; S = []; T = "O3"
g = lambda n: f"gorseller/{T}_{n:02d}.svg"

G[f"{T}_01"] = kartlar([("Haber 1", "Yerel seçimlerde katılım oranı %80'i geçti.", {}), ("Haber 2", "Anayasa Mahkemesi, bir kanun maddesini anayasaya aykırı bularak iptal etti.", {}), ("Haber 3", "Depremden etkilenen ailelere devlet tarafından konut yapıldı.", {})], sutun=1, baslik="Gazete haberleri")
S.append(OQ2("Kartlarda bir gazetede yer alan üç haber verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
    [("a", "Her haberin Türkiye Cumhuriyeti'nin hangi niteliğiyle ilgili olduğunu yazınız.", "1 demokratik, 2 hukuk, 3 sosyal devlet; her doğru 3 puan.", "Her doğru eşleştirme 3 puan.", 9, "b"),
     ("b", "Laik devlet niteliğiyle ilgili olabilecek bir haber başlığı yazınız.", "Din ve vicdan özgürlüğünü ya da devletin inançlara eşit uzaklığını yansıtan başlık (7). Örnek: \"Farklı inançlardan vatandaşlar bayramlarını huzur içinde kutladı.\"", "Başlık inançla ilgili ama laikliği yansıtmıyorsa 3 puan.", 7, "b")],
    "orta", "K5", g(1), "kart", "Nitelikler güncel olaylarda görülür.", "", cizim=cz("kartlar", "Haberler", "kod (svg)")))

G[f"{T}_02"] = karsilastir(("Demokratik devlet", ["Yöneticiler seçimle gelir", "Basın özgürdür", "Çok partili yaşam vardır"]), ("Hukuk devleti", ["Kanunlar anayasaya uygundur", "Mahkemeler bağımsızdır", "Herkes kanun önünde eşittir"]))
S.append(OQ2("Görselde demokratik devlet ve hukuk devleti niteliklerinin özellikleri verilmiştir.\n\nAşağıdaki soruyu cevaplayınız.",
    [("a", "Bu iki niteliğin birbirini nasıl tamamladığını bir örnekle açıklayınız.", "Açıklama (6): seçilen yöneticiler de hukuka bağlıdır; mahkemeler seçimlerin ve yöneticilerin işlemlerinin hukuka uygunluğunu denetler. Örnek (6): seçim sonuçlarına itirazın yargı yoluyla incelenmesi; seçilmiş bir yöneticinin kanuna aykırı kararının mahkemece iptal edilmesi.", "İki niteliğin yalnız ayrı ayrı tanımı yazılmışsa 3 puan; açıklama doğru, örnek yoksa 6 puan.", 12, "c")],
    "zor", "K13", g(2), "şema", "Nitelikler birbirini tamamlar.", "", cizim=cz("karşılaştırma", "Demokratik-hukuk", "kod (svg)")))

G[f"{T}_03"] = tablo_svg(["Uygulama", "Nitelik"], [["Ücretsiz aşı kampanyası", ""], ["Okul meclisi seçimi", ""], ["Hâkim güvencesi", ""], ["Kimsenin ibadete zorlanamaması", ""]], genis=[600, 400], ust="Tamamlanacak tablo")
S.append(OQ2("Tabloda bazı uygulamalar verilmiş, ilgili oldukları nitelik sütunu boş bırakılmıştır.\n\nAşağıdaki soruyu cevaplayınız.",
    [("a", "Tablonun nitelik sütununu doldurunuz.", "Ücretsiz aşı: sosyal. Okul meclisi seçimi: demokratik. Hâkim güvencesi: hukuk. İbadete zorlanmama: laik. Her doğru 4 puan.", "Her doğru hücre 4 puan.", 16, "b")],
    "kolay", "K1", g(3), "tablo", "Uygulamalar ilgili nitelikle eşleştirilir.", "", cizim=cz("tablo", "Tamamlanacak tablo", "kod (svg)")))

G[f"{T}_04"] = balonlar([("Selim", "Cumhuriyet'in ilanıyla bütün nitelikler hemen ve tamamen yerleşti; sonrasında hiçbir düzenleme yapılmadı.", dict(kiz=False, giysi=PAL[2], sac=0))])
S.append(OQ2("Görselde Selim'in düşüncesi verilmiştir. Soruyu bilgilerinizden yararlanarak cevaplayınız.\n\nAşağıdaki soruyu cevaplayınız.",
    [("a", "Selim'in düşüncesinin neden yanlış olduğunu Cumhuriyet'in ilanından SONRA gerçekleşen İKİ gelişmeyi kanıt göstererek açıklayınız.", "Açıklama (4): nitelikler aşama aşama yerleşmiştir. Her kanıt 4 puan: 1924 anayasa, 1928 resmî din ifadesinin çıkarılması, 1930/1934 kadınlara seçme ve seçilme hakkı, 1937 laikliğin anayasaya girmesi, 1946 çok partili hayata geçiş.", "Kanıt doğru ama yıl ya da nitelik ilişkisi yoksa 2 puan.", 12, "a")],
    "zor", "K2", g(4), "konuşma", "Nitelikler bir süreç içinde yerleşmiştir.", "", cizim=cz("konuşma balonu", "Selim'in düşüncesi", "kod (svg)")))

G[f"{T}_05"] = sutun_grafik("Bir ilçede devlet desteği alan kişiler", ["Yaşlı aylığı", "Engelli aylığı", "Öğrenci bursu", "Kira yardımı"], [300, 200, 450, 150], eksen="Kişi sayısı", ymax=500, adim=100, deger_yaz=True)
S.append(OQ2("Grafikte bir ilçede devlet desteği alan kişi sayıları gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
    [("a", "En çok ve en az kişinin yararlandığı destekleri grafikten yazınız.", "En çok: öğrenci bursu (450); en az: kira yardımı (150). Her biri 2 puan.", "Biri doğruysa 2 puan.", 4, "a"),
     ("b", "Grafikteki desteklerin Türkiye Cumhuriyeti'nin hangi niteliğiyle ilgili olduğunu yazınız ve bu desteklerin toplum için önemini açıklayınız.", "Nitelik: sosyal devlet (3). Önem (6): ihtiyaç sahiplerinin insanca yaşamasını, fırsat eşitliğini ve toplumsal dayanışmayı sağlar.", "Nitelik doğru, önem açıklanmamışsa 3 puan.", 9, "c")],
    "orta", "K5", g(5), "grafik", "Sosyal devlet, ihtiyaç sahiplerini destekler.", "", cizim=cz("sütun grafik", "Destekler", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Model", "Uygulama: Seçmenler oy kabininde oy kullanır. → Nitelik: Demokratik devlet → Gerekçe: Seçmen, baskı altında kalmadan yöneticilerini seçer.", {}), ("Uygulama 1", "Devlet okullarında ders kitapları ücretsiz dağıtılır.", {}), ("Uygulama 2", "Bir vatandaş, devletin kendisine verdiği cezaya mahkemede itiraz eder.", {})], sutun=1, numara=False, baslik="Model ve uygulamalar")
S.append(OQ2("Görselde bir uygulamanın hangi nitelikle ilgili olduğu gerekçesiyle model olarak gösterilmiştir.\n\nAşağıdaki soruyu cevaplayınız.",
    [("a", "Modele uygun olarak Uygulama 1 ve Uygulama 2 için nitelik ve gerekçe yazınız.", "Her uygulama: nitelik 3 + gerekçe 4. 1: sosyal devlet; devlet eğitim hakkını ve fırsat eşitliğini sağlar. 2: hukuk devleti; devletin işlemleri yargı denetimine açıktır, vatandaş hakkını arayabilir.", "Nitelik doğru, gerekçe uygulamayı tekrar ediyorsa o uygulama için 3 puan.", 14, "b")],
    "orta", "K18", g(6), "kart", "Uygulamalar gerekçesiyle niteliklerle ilişkilendirilir.", "", cizim=cz("kartlar", "Model", "kod (svg)")))

S.append(OQ2("Sınıfınızda \"Türkiye Cumhuriyeti'nin Nitelikleri\" konulu bir afiş hazırlayacaksınız. Afiş tek bir sayfada bütün temel nitelikleri özetlemelidir.\n\nAşağıdaki soruyu cevaplayınız.",
    [("a", "Afişinizin tasarımını ÜÇ maddede yazınız: (1) afişin başlığı, (2) her nitelik için kullanacağınız simge, (3) afişin altına yazacağınız ve niteliklerin önemini anlatan tek bir cümle.", "Başlık konuyla ilgili ve anlaşılır (4). Simgeler: demokratik-sandık, laik-farklı ibadethaneler, sosyal-hastane/okul, hukuk-terazi; her doğru simge 2 (8). Cümle niteliklerin önemini yansıtıyor (5).", "Simgelerden yalnız bir kısmı doğruysa her doğru simge 2 puan; cümle genel ve gerekçesizse 2 puan.", 17, "b")],
    "zor", "K7", None, "metin", "Özetleme, temel bilgileri kısa ve anlaşılır biçimde sunmaktır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
