from s7_1_2_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = v03()
S.append(OQ("Görselde bazı erişilebilirlik simgeleri numaralı kartlarda verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bir alışveriş merkezinde rampa, asansör ve işitme yetersizliği olanlara yönelik destek bulunmaktadır. Bu ÜÇ düzenlemeyi ayrı ayrı gösteren kartların numaralarını yazınız.", "6 (rampa) (2), 5 (asansör) (2), 3 (işitme) (2). Fazladan 1 numaralı kart yazılırsa puan düşülmez; 2 veya 4 yazılırsa 2 puan düşülür.", 6, "b"),
             ("b", "Görme yetersizliği olan bireylere yönelik düzenlemeleri gösteren İKİ kartın numarasını yazınız ve simgelerin ne anlattığını açıklayınız.", "2: bastonla yürüyen kişi, görme yetersizliği olan bireylere yönelik hizmet (3). 4: kabartma (Braille) yazı, dokunarak okunabilen bilgi (3).", 6, "b")],
            "orta", "K15", f"gorseller/{T}_01.svg", "kart", "Erişilebilirlik simgeleri hizmetleri herkese duyurur.", "", cizim=cz("kartlar", "Simgeler (V03)")))

G[f"{T}_02"] = v07()
S.append(OQ("Görseldeki sınıfa tekerlekli sandalye kullanan Arda katılacaktır. İki öğrencinin yorumu şöyledir:\n\nAli: \"Arda beden eğitimi derslerine katılamaz.\"\nZeynep: \"Oyunlar uyarlanırsa Arda da beden eğitimi derslerine katılabilir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi öğrencinin yorumu fırsat eşitliğine uygundur?", "Zeynep (4).", 4, "a"),
             ("b", "Seçiminizi açıklayınız ve Arda'nın da katılabileceği biçimde uyarlanmış bir oyun örneği yazınız.", "Açıklama (4): uygun düzenlemelerle özel gereksinimli öğrenciler de etkinliklere katılabilir; dışlanmaları fırsat eşitliğine aykırıdır. Örnek (4): oturarak oynanan voleybol, top atma yarışması, basket atışı, sandalye basketbolu gibi uyarlamalar.", 8, "c")],
            "orta", "K13", f"gorseller/{T}_02.svg", "resim", "Etkinlikler herkesin katılımına uygun hâle getirilebilir.", "", cizim=cz("sahne", "Sınıf (V07)")))

G[f"{T}_03"] = vv("V09", isaret={0: "1", 1: "2", 2: "3"})
S.append(OQ("Görselde bir binanın kesiti gösterilmiştir. Bir öğrenci numaraların açıklamasını şöyle yazmıştır:\n\n1: Asansör · 2: Merdiven · 3: Rampa\n\nAncak öğrenci iki numaranın açıklamasını yer değiştirmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Yer değiştirmesi gereken iki açıklamayı bulunuz ve doğru biçimde yazınız.", "1 ve 2 yer değiştirmelidir (2): 1 merdiven (2), 2 asansör (2).", 6, "b"),
             ("b", "Bu binayı görme yetersizliği olan bireyler için de erişilebilir yapacak İKİ düzenleme yazınız.", "Her uygun düzenleme 3 puan: asansörde sesli kat anonsu, kabartma yazılı asansör düğmeleri, merdiven başlarında hissedilebilir yüzey, kabartma yazılı kat ve kapı tabelaları.", 6, "c")],
            "orta", "K1", f"gorseller/{T}_03.svg", "kesit", "Binalar farklı gereksinimlere göre düzenlenmelidir.", "", cizim=cz("kesit", "Bina (V09)")))

G[f"{T}_04"] = vv("V10", isaret={0: "1", 1: "2", 2: "3"})
S.append(OQ("Görselde bir yaya geçidindeki trafik ışığı ve çevresindeki düzenlemeler gösterilmiştir. 1 numara ışığın renklerini, 2 numara ışıktan çıkan sesli uyarıyı, 3 numara direğin dibindeki sarı yüzeyi göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "2 ve 3 numaralı düzenlemelerin görme yetersizliği olan bir yayaya nasıl yardımcı olduğunu ayrı ayrı yazınız.", "2: geçiş zamanını sesle bildirir (3). 3: yaya geçidinin ve ışık direğinin yerini dokunarak bulmayı sağlar (3).", 6, "a"),
             ("b", "Bu yaya geçidini daha da erişilebilir yapmak için İKİ yeni fikir yazınız.", "Her uygun fikir 3 puan: kaldırım kenarının rampalı/alçaltılmış yapılması, geçiş süresini gösteren sayaç, yeşil ışık süresinin uzatılması, ışık düğmesinin tekerlekli sandalyeden uzanılabilecek yükseklikte olması, titreşimli uyarı.", 6, "c")],
            "orta", "K7", f"gorseller/{T}_04.svg", "resim", "Ulaşımda erişilebilirlik bağımsız yaşamı destekler.", "", cizim=cz("sahne", "Sesli trafik ışığı (V10)")))

G[f"{T}_05"] = sutun_grafik("Bir ilçede erişilebilir hâle getirilen yapılar", ["Okul", "Hastane", "Park", "Kütüphane", "Spor salonu"], [12, 4, 6, 2, 5], eksen="Yapı sayısı", ymax=14, adim=2, deger_yaz=True)
S.append(OQ("Grafikte bir ilçede rampa, asansör ve hissedilebilir yüzey gibi düzenlemelerle erişilebilir hâle getirilen yapıların türlerine göre sayısı gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "En çok ve en az erişilebilir hâle getirilen yapı türlerini yazınız.", "En çok: okul (2); en az: kütüphane (2).", 4, "b"),
             ("b", "Belediye, en az 5 yapısı erişilebilir hâle getirilen türler için bir ödül verecektir. Hangi yapı türleri ödül alır?", "Okul (12), park (6), spor salonu (5) Üç tür doğru 4 puan, iki tür doğru 2 puan, bir tür doğru 1 puan; fazladan yanlış tür yazılırsa 1 puan düşülür (en az 0).", 4, "b"),
             ("c", "En az erişilebilir hâle getirilen yapı türü için bir fikir yazınız ve bu fikrin kimlere yarar sağlayacağını açıklayınız.", "Kütüphaneler için uygun bir fikir (3): girişe rampa, sesli ve kabartma kitap bölümü, işaret dili bilen görevli. Yararlanacak grup (1) ve nasıl yarar sağladığı (2). a'da en azı yanlış belirlese de seçtiği türe uygun fikir puan alır.", 6, "c")],
            "orta", "K10", f"gorseller/{T}_05.svg", "grafik", "Veriler incelenerek eksik alanlar için fikir üretilir.", "", cizim=cz("sütun grafik", "Erişilebilir yapılar", "kod (svg)")))

G[f"{T}_06"] = kartlar([("ŞEHİR MÜZESİ ZİYARETÇİ BİLGİSİ", "Giriş ücreti: 100 TL · Özel gereksinimli ziyaretçiler ve bir refakatçisi ücretsizdir. · Sesli rehber cihazları girişte ücretsiz verilir. · Tekerlekli sandalye ödünç alınabilir. · Pazartesi günleri müze kapalıdır.", {})], sutun=1, numara=False, baslik="Müze bilgi kartı")
S.append(OQ("Görselde bir şehir müzesinin ziyaretçi bilgi kartı verilmiştir. Tekerlekli sandalye kullanan Arda, annesiyle birlikte bir cumartesi günü müzeyi ziyaret edecektir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Arda ile annesi müzeye girmek için toplam kaç TL öder? Gerekçesini yazınız.", "0 TL (2). Özel gereksinimli ziyaretçi ve bir refakatçisi ücretsizdir (2).", 4, "b"),
             ("b", "Bilgi kartındaki İKİ hizmetin hangi ziyaretçilere yönelik olduğunu yazınız.", "Her doğru eşleştirme 3 puan: sesli rehber görme yetersizliği olan ziyaretçilere (ve bilgi almak isteyen herkese); ödünç tekerlekli sandalye yürümekte zorlanan ziyaretçilere; ücretsiz giriş özel gereksinimli ziyaretçilere ve bir refakatçisine.", 6, "b")],
            "kolay", "K8", f"gorseller/{T}_06.svg", "belge", "Hizmet belgeleri dikkatle okunarak bilgi edinilir.", "", cizim=cz("belge", "Müze bilgi kartı", "kod (svg)")))

S.append(OQ("Öğretmen, özel gereksinimli bireyler için yapılan düzenlemeleri sormuştur. Deniz şöyle cevap vermiştir:\n\nDeniz: \"Bu düzenlemeler yalnızca az sayıda kişinin işine yaradığı için gereksizdir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Deniz'in düşüncesi doğru mudur? Gerekçenizle açıklayınız.", "Hayır (2). Her birey eğitim, sağlık ve ulaşım gibi haklardan eşit yararlanmalıdır; bu düzenlemeler fırsat eşitliği için gereklidir; ayrıca yaşlılık, kaza gibi durumlarda herkes bunlara ihtiyaç duyabilir (4).", 6, "a"),
             ("b", "Bu düzenlemelerin özel gereksinimli bireyler dışında kimlere yarar sağladığını İKİ örnekle açıklayınız.", "Her uygun örnek 3 puan: rampa bebek arabalı ailelere ve yaşlılara, asansör ağır yük taşıyanlara, sesli anons dikkati dağılan yolculara, altyazı gürültülü ortamda izleyenlere yarar.", 6, "a")],
            "orta", "K2", None, "metin", "Erişilebilir düzenlemeler toplumun tamamına yarar.", ""))

S.append(OQ("Aşağıda bir öğrencinin yaptığı gözlem model olarak verilmiştir.\n\nModel: Yer: Okul kantini · Kimler zorlanıyor? Görme yetersizliği olan öğrenciler · Neden? Menü ve fiyatlar yalnızca yazılı · Fikrim: Kantine kabartma yazılı menü konması\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de modele uygun olarak okulunuzda ya da mahallenizde İKİ farklı yer için \"Yer · Kimler zorlanıyor? · Neden? · Fikrim\" yazınız. Modeldeki yeri kullanmayınız.", "Her şema 8 puan: yer (1), zorlanan grup (2), nedenin açıklanması (2), soruna uygun uygulanabilir fikir (3). Örnek: Yer: Okul tiyatrosu · Kimler: işitme yetersizliği olanlar · Neden: konuşmalar yalnızca sesli · Fikrim: işaret dili tercümanı ya da ekranda altyazı. Modeldeki yeri kullanan şema puan almaz.", 16, "c")],
            "zor", "K18", None, "metin", "Fikir üretmek için önce sorun ve nedeni belirlenir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
