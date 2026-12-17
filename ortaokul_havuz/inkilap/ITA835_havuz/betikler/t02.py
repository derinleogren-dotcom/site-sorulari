from o835 import *
S = []
TAARRUZ_OK = [([S_["Kocatepe"], (30.1, 38.8), S_["Dumlupınar"]], ANA, False), ([S_["Dumlupınar"], (28.8, 38.5), (27.8, 38.45), S_["İzmir"]], ANA, False)]

# 1 · H1 · harita · orta
S.append(Q("H1", "orta", "şema",
 "Yukarıdaki haritada Büyük Taarruz sırasında Türk ordusunun ilerleyişi oklarla gösterilmiştir.\n\n"
 "<b>Haritaya göre taarruzun başladığı yer ve Türk ordusunun ulaştığı kıyı şehri aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["Başlangıç: I · Kıyı şehri: III", "Başlangıç: II · Kıyı şehri: III", "Başlangıç: III · Kıyı şehri: I", "Başlangıç: I · Kıyı şehri: II"], "A",
 "Büyük Taarruz Kocatepe'den başladı, Dumlupınar'da Başkomutan Meydan Muharebesi yapıldı, ordu 9 Eylül 1922'de İzmir'e girdi.",
 "I Kocatepe · II Dumlupınar · III İzmir. Okların başı I'de, ucu III'te.",
 "Başlangıç I, kıyı şehri III. Cevap A.",
 {"B": "Yer hatası: Dumlupınar taarruzun ikinci aşamasıdır.", "C": "Yön hatası: Oklar İzmir'e doğru ilerler.",
  "D": "Yer hatası: Dumlupınar bir iç bölge yeridir."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita(BATI, [("I", S_["Kocatepe"]), ("II", S_["Dumlupınar"]), ("III", S_["İzmir"])], oklar=TAARRUZ_OK,
               yazilar=[("Ege Denizi", (26.6, 38.9), 34)]), baz="harita:bati"))

# 2 · K1 · öncüllü · zor
S.append(Q("K1", "zor", "metin",
 "Sakarya zaferinden sonra TBMM'de bazı milletvekilleri taarruzun gecikmesini eleştirdi. Mustafa Kemal ise ordu hazır olmadan saldırıya geçmenin büyük bir felakete yol açabileceğini söyleyerek "
 "hazırlıkları yaklaşık bir yıl sabırla sürdürdü.\n\n"
 "Bu bilgilere göre,\nI. Mustafa Kemal kararlarında baskılardan çok askerî gerçekleri esas almıştır.\nII. TBMM'de ordunun ve komutanın kararları eleştirilebilmiştir.\n"
 "III. Taarruz hazırlıkları birkaç gün içinde tamamlanmıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B",
 "Mustafa Kemal eleştirilere rağmen ordu hazır olana kadar beklemiştir; Mecliste eleştiri yapılabilmesi Meclisin denetim gücünü gösterir.",
 "I: eleştiriye rağmen hazırlığı sürdürmesi. II: milletvekillerinin eleştirisi. III: hazırlık yaklaşık bir yıl sürmüştür.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: Eleştirilerin yapılabilmesi II'yi destekler.", "C": "Ters yargı: Hazırlıklar yaklaşık bir yıl sürmüştür.",
  "D": "Ters yargı: III yanlıştır; I seçilmemiştir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde 9 Eylül 1922'de Türk askerlerinin bir liman şehrine girişi ve halkın onları karşılaması temsilî olarak canlandırılmıştır.\n\n"
 "<b>Görselde canlandırılan olay hangi askerî harekâtın sonucudur?</b>",
 ["Büyük Taarruz", "Sakarya Meydan Muharebesi", "II. İnönü Savaşı", "Çanakkale Savaşları"], "A",
 "Büyük Taarruz sonunda Türk ordusu 9 Eylül 1922'de İzmir'e girmiştir.",
 "Görsel: liman, bayraklar, yürüyen askerler, karşılayan halk · 9 Eylül 1922.",
 "Cevap A.",
 {"B": "Kronoloji: Sakarya 1921'de yapılmış bir savunma savaşıdır.", "C": "Kronoloji: II. İnönü Mart-Nisan 1921'dedir.",
  "D": "Kronoloji: Çanakkale Savaşları 1915'te yapılmıştır."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=izmir("9 Eylül 1922"), baz="ITA835_izmir"))

# 4 · K3 · olumsuz · orta · uzun şıklı
S.append(Q("K3", "orta", "metin",
 "Büyük Taarruz'un başarısında Başkomutan Mustafa Kemal'in planlaması ve liderliği belirleyici olmuştur.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in Büyük Taarruz'daki rolüne örnek gösterilemez?</b>",
 ["Taarruz hazırlıklarını gizlilik içinde yürütmesi", "Taarruzu Kocatepe'den bizzat yönetmesi",
  "Orduya “İlk hedefiniz Akdeniz'dir.” emrini vermesi", "Taarruzdan önce Londra Konferansı'na katılarak barış yapması"], "D",
 "Londra Konferansı 1921'in başında toplanmıştır; Mustafa Kemal katılmamış, konferanstan barış da çıkmamıştır.",
 "A, B, C Büyük Taarruz'daki rolüdür; D kronolojik ve olgusal olarak yanlıştır.",
 "D. Cevap D.",
 {"A": "Örnek: Gizlilik taarruzun başarısında etkili olmuştur.", "B": "Örnek: Taarruz Kocatepe'den yönetilmiştir.",
  "C": "Örnek: Bu emir 1 Eylül 1922'de verilmiştir."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · gantt · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki zaman çubuklarında Büyük Taarruz'un bazı aşamaları gösterilmiştir.\n\n"
 "<b>Grafiğe göre taarruzun başlamasından İzmir'in kurtarılmasına kadar kaç gün geçmiştir?</b>",
 ["4", "10", "14", "22"], "C",
 "Büyük Taarruz 26 Ağustos 1922'de başladı; İzmir 9 Eylül 1922'de kurtarıldı.",
 "26 Ağustos → 31 Ağustos: 5 gün + 9 gün = 14 gün.",
 "14 gün. Cevap C.",
 {"A": "Yanlış aralık: Taarruzun başlangıcı ile Başkomutan Meydan Muharebesi arası alınmış.",
  "B": "Yanlış aralık: Başkomutan Meydan Muharebesi ile İzmir arası alınmış.", "D": "Karışıklık: Sakarya'nın süresi verilmiş."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=gantt(["Taarruzun\nbaşlaması (26 Ağu)", "Başkomutan Meydan\nMuharebesi (30 Ağu)", "İzmir'e giriş\n(9 Eyl)"],
              [(yil(8, 26, 1922), yil(8, 27, 1922)), (yil(8, 30, 1922), yil(8, 31, 1922)), (yil(9, 9, 1922), yil(9, 10, 1922))],
              [(yil(8, 20, 1922), "20 Ağu"), (yil(9, 1, 1922), "1 Eyl"), (yil(9, 10, 1922), "10 Eyl"), (yil(9, 20, 1922), "20 Eyl")], baslik="Büyük Taarruz (1922)"), baz="grafik"))

# 6 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda bazı kavramlar, sağda açıklamalar verilmiştir. Sağdaki açıklamalardan biri açıkta kalacaktır.\n\n<b>Kavramlar ile açıklamalar nasıl eşleştirilmelidir?</b>",
 ["1-b, 2-a, 3-c", "1-a, 2-b, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d"], "B",
 "Satıh savunması bütün vatanın savunulmasıdır; Başkomutan Meydan Muharebesi 30 Ağustos 1922'de yapılmıştır; Gazi unvanı Sakarya'dan sonra verilmiştir.",
 "1 → a · 2 → b · 3 → c · d açıkta.",
 "Cevap B.",
 {"A": "Kayma: Satıh savunması ile Başkomutan Meydan Muharebesi yer değiştirmiş.", "C": "Kayma: Muharebe ile unvan yer değiştirmiş.",
  "D": "Yanlış açıklama: Saltanatın kaldırılması Gazi unvanıyla ilgili değildir."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Satıh savunması", "Başkomutan Meydan Muharebesi", "Gazi"],
                 ["Bütün vatan toprağının savunulması", "30 Ağustos 1922'de yapılan savaş", "Sakarya'dan sonra verilen unvan", "Saltanatın kaldırılması"]), baz="eslestir"))

# 7 · K8 · zaman boşluk · orta
S.append(Q("K8", "orta", "şema",
 "Yukarıdaki zaman şeridinde 1922 yılındaki bazı gelişmeler verilmiş, biri soru işaretiyle boş bırakılmıştır.\n\n"
 "<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Başkomutan Meydan Muharebesi", "Sakarya Meydan Muharebesi", "I. İnönü Savaşı", "Kütahya-Eskişehir Savaşları"], "A",
 "30 Ağustos 1922'de Dumlupınar'da Başkomutan Meydan Muharebesi yapılmış ve kazanılmıştır.",
 "26 Ağu taarruz → 30 Ağu ? → 9 Eyl İzmir → 11 Eki Mudanya.",
 "Cevap A.",
 {"B": "Kronoloji: Sakarya 1921'dedir.", "C": "Kronoloji: I. İnönü Ocak 1921'dedir.", "D": "Kronoloji: Kütahya-Eskişehir Temmuz 1921'dedir."},
 kalip="görselli", beceri="kronoloji",
 gorsel=zaman(["26 Ağu. 1922\nTaarruz", "30 Ağu. 1922\n?", "9 Eyl. 1922\nİzmir", "11 Eki. 1922\nMudanya"], fs=42), baz="zaman"))

# 8 · K9 · D/Y kartlar · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki kartlarda Büyük Taarruz ile ilgili ifadeler verilmiştir.\n\n<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - D - D", "D - Y - D - D", "Y - Y - D - D", "D - Y - Y - D"], "B",
 "Hazırlıklar gizli yürütüldü; taarruz Sakarya'dan yaklaşık bir yıl sonra başladı; 'İlk hedefiniz Akdeniz'dir' emri verildi; İzmir 9 Eylül 1922'de kurtarıldı.",
 "I D · II Y · III D · IV D.",
 "D - Y - D - D. Cevap B.",
 {"A": "Kronoloji: Taarruz Sakarya'dan bir yıl sonra başlamıştır.", "C": "Hatalı değerlendirme: Hazırlıklar gizli tutulmuştur.",
  "D": "Hatalı değerlendirme: 'İlk hedefiniz Akdeniz'dir' emri verilmiştir."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=kartlar(["Taarruz hazırlıkları gizli tutuldu.", "Taarruz Sakarya'dan bir hafta sonra başladı.",
                 "“İlk hedefiniz Akdeniz'dir.” emri verildi.", "İzmir 9 Eylül 1922'de kurtarıldı."], fs=38), baz="kartlar"))

# 9 · K10 · hata · zor
S.append(Q("K10", "zor", "şema",
 "Yukarıda bir öğrencinin Mustafa Kemal'in Sakarya ve Büyük Taarruz'daki rolüyle ilgili tuttuğu notlar verilmiştir. Notlardan birinde bilgi hatası vardır.\n\n"
 "<b>Hatalı not ve doğru hâli aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["III · Büyük Taarruz'u Kocatepe'den yönetti.", "I · Ordunun Eskişehir'de beklemesine karar verdi.",
  "II · Sakarya'da yalnızca tek bir hattı savundurdu.", "IV · Taarruz hazırlıklarını gazetelerle duyurdu."], "A",
 "Mustafa Kemal Büyük Taarruz'u Afyon yakınlarındaki Kocatepe'den yönetmiştir.",
 "I D · II D · III Y (Meclis binasından değil Kocatepe'den) · IV D.",
 "Cevap A.",
 {"B": "Doğru notu bozma: Ordu Sakarya'nın doğusuna çekilmiştir.", "C": "Doğru notu bozma: Satıh savunması uygulanmıştır.",
  "D": "Doğru notu bozma: Hazırlıklar gizli tutulmuştur."},
 kalip="görselli", beceri="hata bulma",
 gorsel=notlar("Notlarım: Mustafa Kemal'in rolü", ["Sakarya öncesi ordunun nehrin doğusuna çekilmesine karar verdi.", "Sakarya'da satıh (alan) savunmasını uygulattı.",
                                                    "Büyük Taarruz'u Ankara'daki Meclis binasından yönetti.", "Taarruz hazırlıklarını gizli yürüttü."]), baz="notlar"))

# 10 · K13 · görüş · kolay
S.append(Q("K13", "kolay", "şema",
 "Yukarıdaki balonlarda üç öğrencinin Sakarya ile Büyük Taarruz arasındaki bir yıllık süreyle ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Ali ve Defne", "Ali ve Emre", "Yalnız Emre", "Ali, Defne ve Emre"], "B",
 "Ordu bir yıl boyunca taarruza hazırlanmış; Mustafa Kemal taarruz zamanını ordunun hazır olduğu ana göre belirlemiştir.",
 "Ali (D) · Defne (Y) · Emre (D).",
 "Ali ve Emre. Cevap B.",
 {"A": "Hatalı değerlendirme: Taarruz aceleyle yapılmamıştır.", "C": "Eksik değerlendirme: Ali'nin görüşü de doğrudur.",
  "D": "Hatalı değerlendirme: Defne'nin görüşü yanlıştır."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["ali", "defne", "emre"], ["Bir yıllık bekleyiş, taarruz için hazırlık gerektiğindendi.",
                                              "Büyük Taarruz hazırlıksız ve aceleyle yapıldı.", "Taarruz zamanı ordunun hazır olduğu ana göre seçildi."], fs=34), baz="ogrenciler"))

# 11 · Tip3c · bağlam · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğrenci şu yorumu yapmıştır: “Sakarya zaferi, TBMM Hükûmeti'nin yalnızca askerî alanda değil, diplomatik alanda da elini güçlendirmiştir.”\n\n"
 "<b>Öğrencinin bu yoruma ulaşabilmesi için aşağıdakilerden hangisini de bilmesi gerekir?</b>",
 ["Sakarya'dan sonra Fransa ile Ankara Antlaşması'nın imzalandığını", "Sakarya'nın 22 gün sürdüğünü",
  "Mustafa Kemal'in savaşı cepheden yönettiğini", "Yunan ordusunun Eskişehir yönünden ilerlediğini"], "A",
 "Sakarya'dan sonra Kars Antlaşması (Ekim 1921) ve Fransa ile Ankara Antlaşması (Ekim 1921) imzalanmıştır.",
 "Yorumda 'diplomatik alan' vurgusu vardır; zaferden sonraki antlaşmalar bilinmelidir.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Süre diplomasiyle ilgili değildir.", "C": "Doğru ama ilgisiz: Askerî bir bilgidir.",
  "D": "Doğru ama ilgisiz: Savaş öncesi askerî durumdur."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 12 · Tip3d · düzeltme · zor
S.append(Q("Tip3d", "zor", "metin",
 "“Sakarya Meydan Muharebesi'nin kazanılmasından sonra TBMM, Mustafa Kemal'e <u>Başkomutanlık yetkisi</u> vermiştir.”\n\n"
 "Bu cümlede altı çizili bölüm bilgi hatasına yol açmaktadır.\n\n<b>Cümlenin doğru olması için altı çizili bölüm yerine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Mareşal rütbesi ve Gazi unvanı", "Cumhurbaşkanlığı görevi", "Meclis Başkanlığı görevi", "Paşa unvanı"], "A",
 "Başkomutanlık yetkisi Sakarya'dan önce (5 Ağustos 1921) verilmişti; Sakarya'dan sonra Mareşal rütbesi ve Gazi unvanı verildi (19 Eylül 1921).",
 "Başkomutanlık 5 Ağustos 1921 · Mareşal ve Gazi 19 Eylül 1921.",
 "Cevap A.",
 {"B": "Kronoloji: Cumhuriyet 1923'te ilan edilmiştir.", "C": "Bilgi hatası: Mustafa Kemal 1920'den beri Meclis Başkanıydı.",
  "D": "Bilgi hatası: Mustafa Kemal zaten paşaydı."},
 kalip="", beceri="hata düzeltme"))

# 13 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “Mustafa Kemal, Sakarya Meydan Muharebesi'nde kişisel zorluklara rağmen görevinin başında kalmıştır.”\n\n"
 "<b>Aşağıdakilerden hangisi bu sonucu destekleyen bir kanıttır?</b>",
 ["Savaştan önce attan düşüp kaburga kemiği kırılmasına rağmen savaşı cepheden yönetmesi", "Savaştan sonra kendisine Gazi unvanı verilmesi",
  "Başkomutan seçilmesi", "Savaştan sonra Ankara Antlaşması'nın imzalanması"], "A",
 "Mustafa Kemal Sakarya öncesinde attan düşerek kaburga kemiğini kırmış, buna rağmen savaşı cepheden yönetmiştir.",
 "Sonuç 'kişisel zorluklara rağmen' vurgusu taşır; kanıt yaşadığı zorluğu ve görevi sürdürdüğünü göstermelidir.",
 "Cevap A.",
 {"B": "İlgisiz: Zaferden sonraki bir ödüldür.", "C": "İlgisiz: Görevin verilmesidir, zorluk göstermez.", "D": "İlgisiz: Diplomatik bir sonuçtur."},
 kalip="", beceri="kanıt değerlendirme"))

# 14 · S1 · belge · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıda Mustafa Kemal'in 1 Eylül 1922'de Türk ordusuna verdiği bir emir verilmiştir.\n\n"
 "<b>Bu emre göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Mustafa Kemal orduya düşmanı Anadolu'dan tamamen çıkarma hedefini göstermiştir.", "Mustafa Kemal ordunun savunmaya geçmesini istemiştir.",
  "Mustafa Kemal ordunun Akdeniz'deki adalara çıkmasını istemiştir.", "Emir Sakarya Meydan Muharebesi sırasında verilmiştir."], "A",
 "“Ordular! İlk hedefiniz Akdeniz'dir. İleri!” emri, Yunan ordusunun Batı Anadolu'dan tamamen çıkarılması hedefini gösterir.",
 "Belgede: 'ilk hedef Akdeniz', 'İleri!'.",
 "Cevap A.",
 {"B": "Ters anlam: 'İleri!' saldırıyı ifade eder.", "C": "Aşırı yorum: Hedef Anadolu kıyılarıdır, adalar değildir.",
  "D": "Kronoloji: Emir 1922'de, Büyük Taarruz sırasında verilmiştir."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("eski", ["“Ordular! İlk hedefiniz Akdeniz'dir. İleri!”", ], fs=48), baz="belge"))

# 15 · S3 · kodlama · orta
S.append(Q("S3", "orta", "şema",
 "Yukarıdaki tabloda ifadeler ve her ifade için iki harf verilmiştir. Bir öğrenci, ifade doğruysa “Doğruysa” sütunundaki, yanlışsa “Yanlışsa” sütunundaki harfi seçip "
 "harfleri yukarıdan aşağıya sıralayarak bir kelime oluşturacaktır.\n\n<b>Bütün ifadeleri doğru değerlendiren öğrenci hangi kelimeyi oluşturur?</b>",
 ["İLERİ", "İLORİ", "ALERİ", "İMERU"], "A",
 "Taarruz Kocatepe'den yönetildi; Sakarya'da satıh savunması uygulandı; İzmir 1922'de kurtarıldı; Sakarya 22 gün sürdü; Mareşallik Sakarya'dan sonra verildi.",
 "I D → İ · II D → L · III Y → E · IV D → R · V D → İ.",
 "İLERİ. Cevap A.",
 {"B": "Hatalı değerlendirme: İzmir'in 1921'de kurtarıldığı doğru sanılmış.", "C": "Hatalı değerlendirme: Taarruzun Kocatepe'den yönetildiği yanlış sanılmış.",
  "D": "Hatalı değerlendirme: Satıh savunması ve Mareşallik yanlış sanılmış."},
 kalip="görselli", beceri="kodlama", sira_sabit=True,
 gorsel=tablo(["İfade", "Doğruysa", "Yanlışsa"],
              [["I. Taarruz Kocatepe'den yönetildi.", "İ", "A"], ["II. Sakarya'da satıh savunması yapıldı.", "L", "M"],
               ["III. İzmir 1921'de kurtarıldı.", "O", "E"], ["IV. Sakarya 22 gün sürdü.", "R", "T"],
               ["V. Sakarya'dan sonra Mareşal oldu.", "İ", "U"]], fs=38), baz="tablo"))

set_yaz(K, 2, S)
