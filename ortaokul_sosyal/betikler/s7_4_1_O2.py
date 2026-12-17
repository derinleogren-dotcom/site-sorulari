from s7_4_1_ortak import *
G = {}; S = []; T = "O2"
g = lambda n: f"gorseller/{T}_{n:02d}.svg"

G[f"{T}_01"] = kavram("Türkiye Cumhuriyeti", [("Demokratik devlet", "?"), ("Laik devlet", "?"), ("Sosyal devlet", "?"), ("Hukuk devleti", "?")])
S.append(OQ2("Kavram haritasında Türkiye Cumhuriyeti'nin dört temel niteliği verilmiş, her niteliğin altındaki açıklama yeri boş bırakılmıştır.\n\nAşağıdaki soruyu cevaplayınız.",
    [("a", "Her niteliğin altına o niteliği özetleyen birer kısa açıklama yazınız.", "Her doğru açıklama 3 puan. Demokratik: egemenlik millete aittir, yöneticiler seçimle belirlenir. Laik: din ve devlet işleri ayrıdır, din ve vicdan özgürlüğü vardır. Sosyal: devlet vatandaşın refahını, sağlık ve eğitimini gözetir. Hukuk: herkes, yöneticiler dâhil, hukuka bağlıdır; yargı bağımsızdır.", "Açıklama nitelikle ilgili ama eksik ya da yalnız bir örnekse (\"sandık\") o nitelik için 1 puan.", 12, "a")],
    "orta", "K18", g(1), "kavram haritası", "Nitelikler kısa ve doğru açıklamalarla özetlenir.", "", cizim=cz("kavram haritası", "Nitelikler", "kod (svg)")))

G[f"{T}_02"] = kartlar([("1", "Engelli bireylere ücretsiz ulaşım kartı", {}), ("2", "Milletvekili seçimleri", {}), ("3", "Hâkimlerin görevden alınamaması güvencesi", {}), ("4", "Okullarda ücretsiz ders kitabı", {}), ("5", "Din ve vicdan özgürlüğü", {}), ("6", "Siyasi parti kurma hakkı", {}), ("7", "Anayasa Mahkemesi denetimi", {})], sutun=2, baslik="Uygulama kartları")
S.append(OQ2("Kartlarda numaralarla yedi uygulama verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
    [("a", "Kartları demokratik, laik, sosyal ve hukuk devleti niteliklerine göre sınıflandırınız.", "Demokratik: 2, 6. Laik: 5. Sosyal: 1, 4. Hukuk: 3, 7. Her doğru yerleştirilen kart 1 puan.", "Her doğru kart 1 puan; yanlış yerleştirilen kart puan almaz.", 7, "b"),
     ("b", "Sınıflandırmanıza göre hangi niteliğe ait kart sayısının en az olduğunu belirtiniz ve bu niteliğe kartlarda olmayan bir örnek daha yazınız.", "Laik devlet (1 kart) belirtilmiş (3) + uygun yeni örnek (6): kimse ibadete zorlanamaz, kimse inancından dolayı kınanamaz, devlet inançlara eşit uzaklıktadır.", "Nitelik doğru belirtilmiş, örnek yoksa ya da kartlardaki örnek tekrar edilmişse 3 puan.", 9, "b")],
    "orta", "K13", g(2), "kart", "Uygulamalar ilgili olduğu niteliğe göre gruplanır.", "", cizim=cz("kartlar", "Uygulama kartları", "kod (svg)")))

G[f"{T}_03"] = zaman([("1920", "TBMM açıldı", ""), ("1923", "Cumhuriyet ilan edildi", ""), ("1924", "Teşkilât-ı Esasiye Kanunu kabul edildi", ""), ("1934", "Kadınlara milletvekili seçme ve seçilme hakkı verildi", ""), ("1937", "Laiklik ilkesi anayasaya girdi", "")], baslik="Cumhuriyet'in nitelikleri yolunda adımlar")
S.append(OQ2("Zaman şeridinde Cumhuriyet'in niteliklerinin yerleşmesine ilişkin bazı gelişmeler verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
    [("a", "Şeritteki gelişmelerden İKİSİNİ seçiniz ve her birini ilgili olduğu nitelikle eşleştiriniz.", "Her doğru eşleştirme 3 puan. 1920 TBMM: millî egemenlik, demokratik. 1923: cumhuriyet. 1924: hukuk devleti, anayasa. 1934: demokratik (genel oy). 1937: laik.", "Gelişme doğru seçilmiş ama nitelik yanlışsa 0; nitelik doğru ama gerekçesi çelişkiliyse 2 puan.", 6, "b"),
     ("b", "Şeride bakarak Cumhuriyet'in niteliklerinin nasıl yerleştiğini yorumlayınız.", "Nitelikler tek seferde değil, yıllar içinde aşama aşama yapılan düzenlemelerle yerleşmiştir (6).", "\"Zamanla oldu\" gibi gerekçesiz cevap 2 puan; bir örnek yılla desteklenmişse 4 puan.", 6, "c")],
    "orta", "K5", g(3), "zaman şeridi", "Nitelikler bir süreç içinde yerleşmiştir.", "", cizim=cz("zaman şeridi", "Adımlar", "kod (svg)")))

G[f"{T}_04"] = balonlar([("Ece", "Sosyal devlet demek, devletin her şeyi bedava yapması demek; vatandaşın hiçbir sorumluluğu yoktur.", dict(kiz=True, giysi=PAL[1], sac=2))])
S.append(OQ2("Görselde Ece'nin sosyal devletle ilgili düşüncesi verilmiştir. Ece'nin düşüncesinde yanlışlık vardır.\n\nAşağıdaki soruyu cevaplayınız.",
    [("a", "Ece'nin düşüncesindeki yanlışlığı açıklayınız ve sosyal devletin sürmesi için vatandaşların yerine getirmesi gereken İKİ sorumluluğu yazınız.", "Yanlışlık (4): sosyal devlet her şeyi bedava yapmak değil, ihtiyaç sahiplerini gözetmek ve temel hizmetleri sunmaktır; hizmetlerin kaynağı vatandaşların vergileridir. Her sorumluluk 4 puan: vergi ödemek, kamu malını korumak, hizmetleri amacına uygun kullanmak, dayanışmaya katılmak.", "Yanlışlık yalnızca \"yanlış\" diye belirtilip açıklanmamışsa 1 puan; sorumluluk genel ve belirsizse (\"iyi vatandaş olmak\") 1 puan.", 12, "c")],
    "orta", "K2", g(4), "konuşma", "Sosyal devlet, vatandaşların sorumluluklarıyla sürdürülür.", "", cizim=cz("konuşma balonu", "Ece'nin düşüncesi", "kod (svg)")))

G[f"{T}_05"] = tablo_svg(["Ülke", "Yönetici nasıl belirlenir?", "Mahkemeler", "İnanç"], [["P", "Seçimle", "Bağımsız", "Herkes özgür"], ["R", "Babadan oğula", "Hükümdara bağlı", "Tek inanç zorunlu"]], genis=[110, 330, 260, 300], ust="Hayalî iki ülke")
S.append(OQ2("Tabloda hayalî iki ülkenin yönetim özellikleri verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
    [("a", "R ülkesinde eksik olan Türkiye Cumhuriyeti niteliklerinden ÜÇÜNÜ tablodaki kanıtlarla yazınız.", "Her nitelik + kanıt 3 puan: cumhuriyet ya da demokratik (babadan oğula), hukuk (mahkemeler bağımsız değil), laik (tek inanç zorunlu).", "Nitelik doğru, kanıt yoksa 1 puan.", 9, "a"),
     ("b", "P ülkesinde yaşayan bir vatandaşın sahip olduğu BİR hakkı yazınız.", "Seçme ve seçilme hakkı, hak arama hakkı, din ve vicdan özgürlüğü vb. (3).", "Kısmi puan yoktur.", 3, "a")],
    "orta", "K13", g(5), "tablo", "Nitelikler, olmadıkları durumla karşılaştırıldığında daha iyi anlaşılır.", "", cizim=cz("tablo", "Hayalî ülkeler", "kod (svg)")))

S.append(OQ2("Okulunuzda \"Cumhuriyet'in Nitelikleri\" konulu bir bilgi yarışması düzenlenecektir. Yarışmada sorulacak soruları siz hazırlayacaksınız.\n\nAşağıdaki soruyu cevaplayınız.",
    [("a", "Yarışma için İKİ farklı niteliğe ait birer soru ve doğru cevaplarını yazınız.", "Her soru 6 puan: soru nitelikle ilgili ve açık (3) + cevap doğru (3). Örnek: \"Kimsenin ibadete zorlanamaması hangi niteliğin gereğidir?\" Cevap: laik devlet.", "Soru doğru ama cevabı yanlış ya da eksikse 3 puan; iki soru aynı niteliğe aitse ikincisi 2 puan.", 12, "b")],
    "orta", "K7", None, "metin", "Bilgiyi soru hâline getirmek konuyu özetlemeyi gerektirir.", ""))

G[f"{T}_07"] = sutun_grafik("Anket: \"Seçimlerde oy kullanmak önemlidir\"", ["Katılıyorum", "Kararsızım", "Katılmıyorum"], [70, 20, 10], eksen="Öğrenci (%)", ymax=80, adim=20, deger_yaz=True)
S.append(OQ2("Grafikte bir okulda yapılan ankete göre öğrencilerin \"Seçimlerde oy kullanmak önemlidir.\" ifadesine katılma oranları gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
    [("a", "Katılmayan ve kararsız öğrencilerin toplam yüzdesini yazınız.", "%30.", "Kısmi puan yoktur.", 3, "a"),
     ("b", "Kararsız öğrencileri ikna etmek için oy kullanmanın demokrasi açısından önemini anlatan İKİ cümle yazınız.", "Her cümle 5 puan: oy, yöneticileri belirleme ve yönetime katılma yoludur; katılım yüksek olursa seçilenler toplumun çoğunluğunu temsil eder; oy kullanmayan, kararlar üzerinde söz hakkını kullanmamış olur.", "Cümle ikna edici ama demokrasiyle ilişkisi kurulmamışsa 2 puan.", 10, "c")],
    "orta", "K5", g(7), "grafik", "Seçimlere katılım demokrasiyi güçlendirir.", "", cizim=cz("sütun grafik", "Anket", "kod (svg)")))

G[f"{T}_08"] = akis([("Sorun", "Okul bahçesi bakımsız"), ("1", "?"), ("2", "Öğrenci meclisi oylar"), ("3", "Okul yönetimi kararı uygular")], yon='yatay')
S.append(OQ2("Akışta bir okuldaki sorunun demokratik yollarla çözüm süreci gösterilmiştir. Birinci adım boş bırakılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
    [("a", "Birinci adımda öğrencilerin ne yapması gerektiğini yazınız.", "Öğrenciler sorunu ve çözüm önerilerini öğrenci meclisine dilekçe ya da öneri olarak iletir (5).", "\"Şikâyet ederler\" gibi kime ve nasıl iletileceği belirtilmemiş cevap 2 puan.", 5, "c"),
     ("b", "Bu sürecin Türkiye Cumhuriyeti'nin demokratik devlet niteliğiyle benzerliğini açıklayınız.", "Vatandaşın sorunu temsilcilerine iletmesi, temsilcilerin oylayarak karar alması ve kararın uygulanması demokratik yönetimin işleyişine benzer (6).", "Yalnızca \"oylama var\" yazılmışsa 3 puan.", 6, "c")],
    "zor", "K15", g(8), "şema", "Demokrasi okul hayatında da uygulanır.", "", cizim=cz("akış", "Okul sorunu", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
