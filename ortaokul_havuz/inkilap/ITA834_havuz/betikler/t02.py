from o834 import *
S = []

# 1 · H1 · harita · orta
S.append(Q("H1", "orta", "şema",
 "Ağustos 1921'de Tekâlif-i Millîye komisyonlarında toplanan çorap, çarık ve erzak, Ankara'daki ambarlardan kağnılarla cepheye gönderiliyordu. "
 "O günlerde Türk ordusu, Yunan ordusunu karşılamak için Sakarya Nehri çevresinde mevzilenmişti.\n\n"
 "<b>Yukarıdaki haritada numaralandırılan yerlerden hangisi, Ankara'dan çıkan kağnı kollarının yöneldiği cephe bölgesidir?</b>",
 ["I", "II", "III", "IV"], "A",
 "Sakarya Nehri ve Polatlı çevresi Ankara'nın batısındadır; cephe bu bölgedeydi.",
 "I Polatlı (Ankara'nın batısı) · II Kayseri · III Samsun · IV Sivas.",
 "I. Cevap A.",
 {"B": "Yön hatası: Kayseri Ankara'nın güneydoğusundadır; cephe batıdaydı.", "C": "Yön hatası: Samsun Karadeniz kıyısındadır.",
  "D": "Yön hatası: Sivas Ankara'nın doğusundadır."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita((28.6, 36.8, 37.8, 42.4), [("I", S_["Polatlı"]), ("II", S_["Kayseri"]), ("III", S_["Samsun"]), ("IV", S_["Sivas"])],
               noktalar=[S_["Ankara"]], yazilar=[("Ankara", (S_["Ankara"][0], S_["Ankara"][1] - 0.35), 34), ("Karadeniz", (33.4, 42.15), 36)]), baz="harita:orta"))

# 2 · K1 · öncüllü · zor
S.append(Q("K1", "zor", "metin",
 "TBMM 5 Ağustos 1921'de Başkomutanlık Kanunu'nu kabul ederek Mustafa Kemal'i Başkomutan seçti ve Meclisin yetkilerini üç ay süreyle ona verdi. "
 "Mustafa Kemal bu yetkiye dayanarak iki gün sonra Tekâlif-i Millîye Emirleri'ni yayımladı.\n\n"
 "Bu bilgilere göre,\nI. Tekâlif-i Millîye Emirleri'nin yasal dayanağı Başkomutanlık Kanunu'dur.\nII. Mustafa Kemal'e verilen yetki süresizdir.\n"
 "III. O günlerde hızlı karar alınmasına ihtiyaç duyulmuştur.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C",
 "Başkomutanlık Kanunu, Meclisin yetkilerini geçici olarak Mustafa Kemal'e vererek hızlı karar alınmasını sağlamıştır.",
 "I: 'bu yetkiye dayanarak'. III: Yetkiler tek kişiye verilmiş, emirler iki gün içinde çıkmıştır. II: Yetki üç ay süreliydi.",
 "I ve III. Cevap C.",
 {"A": "Eksik çıkarım: Yetkinin tek kişiye verilmesi ve iki gün içinde emir çıkması III'ü destekler.",
  "B": "Hatalı yargı: Yetki üç ay süreyle verilmiştir.", "D": "Hatalı yargı: II yanlıştır; I seçilmemiştir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde Ağustos 1921'de bir ilçe komisyonunda toplanan eşyalar temsilî olarak gösterilmiş ve numaralandırılmıştır: I çoraplar, II katlanmış çamaşırlar, III erzak çuvalları, IV at nalı.\n\n"
 "<b>Numaralı eşyalardan hangileri Tekâlif-i Millîye Emirleri'ne göre her evden istenen eşyalardandır?</b>",
 ["I ve II", "Yalnız III", "III ve IV", "Yalnız IV"], "A",
 "Emirlere göre her ev birer kat çamaşır, birer çift çorap ve çarık verecekti.",
 "I çoraplar · II çamaşır yığını · III erzak çuvalları · IV nal. Her evden istenenler I ve II.",
 "I ve II. Cevap A.",
 {"B": "Oran karışıklığı: Erzakın %40'ı alınmıştır; her evden belirli bir sayıda istenmemiştir.",
  "C": "Kapsam hatası: Erzak ve nal gibi mallar oranla alınmıştır; her evden sayıyla istenen giyim eşyasıdır.",
  "D": "Kapsam hatası: Nal, tüccarın ve ustaların elindeki mallardandır."},
 kalip="görselli", beceri="görsel yorumlama", sira_sabit=True,
 gorsel=esya("Toplanan eşyalar", halkalar=list(zip(ESYA_HALKA, ["I", "II", "III", "IV"]))), baz="ITA834_esya"))

# 4 · K3 · olumsuz · orta · uzun şıklı
S.append(Q("K3", "orta", "metin",
 "Tekâlif-i Millîye Emirleri, ordunun Kütahya-Eskişehir Savaşları'ndan sonra Sakarya Nehri'nin doğusuna çekildiği günlerde yayımlanmıştır.\n\n"
 "<b>Aşağıdakilerden hangisi bu emirlerin yayımlanmasını gerektiren durumlardan biri değildir?</b>",
 ["Ordunun geri çekilme sırasında silah ve malzeme kaybetmesi", "TBMM Hükûmeti'nin ordunun bütün ihtiyaçlarını karşılayacak parasının olmaması",
  "Yunan ordusunun Ankara'ya doğru yeni bir saldırıya hazırlanması", "Mudanya Ateşkes Antlaşması ile Doğu Trakya'nın savaşsız kurtarılması"], "D",
 "Mudanya Ateşkesi Ekim 1922'de, emirlerden yaklaşık bir yıl sonra imzalanmıştır.",
 "A, B, C emirlerin yayımlandığı Ağustos 1921'in koşullarıdır. D sonraki bir gelişmedir.",
 "D. Cevap D.",
 {"A": "Gerektiren durum: Geri çekilme ordunun eksiklerini artırmıştır.", "B": "Gerektiren durum: İhtiyaçlar halkın katkısıyla karşılanmıştır.",
  "C": "Gerektiren durum: Yaklaşan savaş için ordunun hazırlanması gerekiyordu."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · grafik hesaplama · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki grafikte Ağustos 1921'de bir köydeki binek ve yük hayvanlarının sayısı gösterilmiştir.\n\n"
 "<b>Tekâlif-i Millîye Emirleri'ne göre bu köyden orduya toplam kaç hayvan verilmesi gerekir?</b>",
 ["5", "10", "20", "25"], "B",
 "Emirlere göre binek ve yük hayvanları ile taşıtların %20'si orduya verilecekti.",
 "Toplam 10 + 30 + 10 = 50 hayvan. %20'si = 10.",
 "10 hayvan. Cevap B.",
 {"A": "Oran hatası: %10 alınmış.", "C": "Oran hatası: Erzak için geçerli olan %40 uygulanmış.", "D": "Oran hatası: Hayvanların yarısı alınmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=cubuk(["At", "Öküz", "Katır"], [10, 30, 10], ybas="Hayvan sayısı", baslik="Köydeki binek ve yük hayvanları"), baz="grafik"))

# 6 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda Tekâlif-i Millîye döneminde orduya katkı veren bazı kişiler, sağda bu kişilerin yaptığı işler verilmiştir. Sağdaki işlerden biri açıkta kalacaktır.\n\n"
 "<b>Kişiler ile işler nasıl eşleştirilmelidir?</b>",
 ["1-b, 2-a, 3-c", "1-a, 2-b, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d"], "B",
 "Ustalar ordu için çalışmış, evlerde kadınlar çorap ve çamaşır hazırlamış, kağnı sahipleri askerî taşıma yapmıştır.",
 "1 Demirci → a nal ve mıh · 2 Evlerdeki kadınlar → b çorap, çamaşır · 3 Kağnı sahibi → c cepheye taşıma · d açıkta.",
 "Cevap B.",
 {"A": "Kayma: Demirci ile kadınların işleri yer değiştirmiş.", "C": "Kayma: Kadınlar ile kağnı sahibinin işleri yer değiştirmiş.",
  "D": "Yanlış bilgi: Silahlar yurt dışından değil, halkın elinden toplanmıştır."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Demirci", "Evlerdeki kadınlar", "Kağnı sahibi"],
                 ["Nal ve mıh yapar.", "Çorap örer, çamaşır diker.", "Cepheye malzeme taşır.", "Yurt dışından silah alır."]), baz="eslestir"))

# 7 · K8 · zaman şeridi boşluk · orta
S.append(Q("K8", "orta", "şema",
 "Yukarıdaki zaman şeridinde 1921 yazındaki bazı gelişmeler verilmiş, biri soru işaretiyle boş bırakılmıştır.\n\n"
 "<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Başkomutanlık Kanunu", "Misakımillî'nin kabulü", "Mudanya Ateşkesi", "Saltanatın kaldırılması"], "A",
 "5 Ağustos 1921'de Başkomutanlık Kanunu kabul edilmiş, iki gün sonra emirler yayımlanmıştır.",
 "Temmuz: K-E yenilgisi → 5 Ağustos ? → 7-8 Ağustos Tekâlif → 23 Ağustos Sakarya.",
 "Cevap A.",
 {"B": "Kronoloji: Misakımillî Ocak 1920'de kabul edilmiştir.", "C": "Kronoloji: Mudanya Ateşkesi Ekim 1922'dedir.",
  "D": "Kronoloji: Saltanat Kasım 1922'de kaldırılmıştır."},
 kalip="görselli", beceri="kronoloji",
 gorsel=zaman(["Temmuz 1921\nK.-Eskişehir", "5 Ağu. 1921\n?", "7-8 Ağu. 1921\nTekâlif", "23 Ağu. 1921\nSakarya"], fs=42), baz="zaman"))

# 8 · K9 · D/Y kartlar · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki kartlarda Tekâlif-i Millîye Emirleri ile ilgili ifadeler verilmiştir.\n\n<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - Y - Y", "Y - D - D - Y", "Y - D - D - D", "Y - Y - D - Y"], "B",
 "Emirler giyimden taşımaya kadar pek çok ihtiyacı kapsar; sahipsiz mallara el konmuş, taşıtlar ayda bir 100 km taşıma yapmıştır. TBMM 1920'de açılmıştı.",
 "I Y (yalnız silah değil) · II D · III D · IV Y (TBMM Nisan 1920'de açıldı).",
 "Y - D - D - Y. Cevap B.",
 {"A": "Hatalı değerlendirme: Emirler yalnız silah ihtiyacını kapsamaz.", "C": "Kronoloji: Emirler TBMM açıldıktan sonra yayımlanmıştır.",
  "D": "Hatalı değerlendirme: Sahipsiz mallara el konulmuştur."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=kartlar(["Emirlerle yalnızca ordunun silah ihtiyacı karşılandı.", "Sahibi olmayan mallara el konuldu.",
                 "Taşıtlar ayda bir kez 100 km askerî taşıma yaptı.", "Emirler TBMM açılmadan önce yayımlandı."], fs=36), baz="kartlar"))

# 9 · K10 · hata bulma · zor
S.append(Q("K10", "zor", "şema",
 "Yukarıda bir öğrencinin Tekâlif-i Millîye Emirleri ile ilgili tuttuğu notlar verilmiştir. Öğretmen, notlardan birinde bir bilginin hatalı olduğunu söylemiştir.\n\n"
 "<b>Hatalı not ve bu notun doğru hâli aşağıdakilerden hangisinde birlikte verilmiştir?</b>",
 ["III · Erzak ve ticari malların yüzde kırkı orduya verildi.", "III · Erzak ve ticari malların tamamı orduya verildi.",
  "I · Emirler Sakarya zaferinden sonra yayımlandı.", "II · Komisyonlar yalnızca il merkezlerinde kuruldu."], "A",
 "Emirlere göre yiyecek ve ticari malların %40'ı orduya verilecekti.",
 "I D · II D · III Y (%20 değil %40) · IV D.",
 "Cevap A.",
 {"B": "Yanlış düzeltme: Malların tamamı değil %40'ı alınmıştır.", "C": "Doğru notu bozma: I doğrudur; emirler Sakarya'dan önce yayımlanmıştır.",
  "D": "Doğru notu bozma: Komisyonlar her ilçede kurulmuştur."},
 kalip="görselli", beceri="hata bulma",
 gorsel=notlar("Notlarım: Tekâlif-i Millîye", ["Kütahya-Eskişehir yenilgisinden sonra yayımlandı.", "Her ilçede bir komisyon kuruldu.",
                                               "Erzak ve ticari malların yüzde yirmisi orduya verildi.", "Demirci, marangoz gibi ustalar ordu için çalıştı."]), baz="notlar"))

# 10 · K13 · görüş · kolay
S.append(Q("K13", "kolay", "şema",
 "Yukarıdaki balonlarda üç öğrencinin Tekâlif-i Millîye Emirleri ile ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Zeynep ve Elif", "Zeynep ve Can", "Yalnız Can", "Zeynep, Can ve Elif"], "B",
 "Emirler halk ile orduyu birbirine bağlamış, halkın mücadeleye inancını göstermiştir. Ordunun dış yardımdan tümüyle bağımsız kaldığı söylenemez.",
 "Zeynep (D) · Can (D) · Elif (Y: 'hiç' genellemesi; emirler dış yardımla ilgili bilgi vermez).",
 "Zeynep ve Can. Cevap B.",
 {"A": "Hatalı değerlendirme: Elif'in 'hiç' genellemesi desteklenmez.", "C": "Eksik değerlendirme: Zeynep'in görüşü de doğrudur.",
  "D": "Hatalı değerlendirme: Elif'in görüşü yanlıştır."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["zeynep", "can", "elif"], ["Emirler, halk ile orduyu birbirine bağladı.", "Emirler, halkın mücadeleye inandığını gösterir.",
                                               "Bu emirler sayesinde ordu hiçbir dış yardıma ihtiyaç duymadı."], fs=34), baz="ogrenciler"))

# 11 · Tip3c · bağlam/ek bilgi · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir tarihçi şu yargıya ulaşmıştır: “Tekâlif-i Millîye Emirleri, Sakarya Meydan Muharebesi'nin kazanılmasına önemli katkı sağlamıştır.”\n\n"
 "<b>Tarihçinin bu yargıya ulaşabilmesi için aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["Emirlerle toplanan malzemenin, kısa süre sonra başlayan Sakarya Meydan Muharebesi'nde ordunun ihtiyaçlarını karşıladığını",
  "Emirlerin her ilçede kurulan komisyonlarca uygulandığını", "Emirleri Mustafa Kemal'in Başkomutan sıfatıyla yayımladığını",
  "Silah ve cephanenin teslimi için halka üç gün süre verildiğini"], "A",
 "Yargı emirler ile Sakarya arasında bağ kurar; bu bağ için toplanan malzemenin Sakarya'da kullanıldığının bilinmesi gerekir.",
 "B, C, D doğrudur ama emirleri Sakarya'ya bağlamaz.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Uygulama biçimi Sakarya ile bağ kurmaz.", "C": "Doğru ama ilgisiz: Emri verenin kim olduğu sonuçla bağ kurmaz.",
  "D": "Doğru ama yetersiz: Süre bilgisi malzemenin Sakarya'da kullanıldığını göstermez."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True, uzun=True))

# 12 · Tip3d · düzeltme · zor
S.append(Q("Tip3d", "zor", "metin",
 "“Tekâlif-i Millîye Emirleri, Mustafa Kemal'e TBMM'nin yetkilerini <u>süresiz olarak</u> veren Başkomutanlık Kanunu'na dayanılarak yayımlanmıştır.”\n\n"
 "Bu cümlede altı çizili bölümde bir bilgi hatası vardır.\n\n<b>Cümlenin doğru olması için altı çizili bölüm yerine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["üç ay süreyle", "bir yıl süreyle", "savaş bitene kadar", "Sakarya Meydan Muharebesi'nden sonra"], "A",
 "Başkomutanlık Kanunu Mustafa Kemal'e Meclisin yetkilerini üç ay süreyle vermiştir; süre daha sonra uzatılmıştır.",
 "Kanun 5 Ağustos 1921 · yetki 3 ay.",
 "Cevap A.",
 {"B": "Süre hatası: Yetki bir yıl için verilmemiştir.", "C": "Süre hatası: Kanunda belirli bir süre (üç ay) vardır.",
  "D": "Kronoloji: Kanun Sakarya'dan önce çıkarılmıştır."},
 kalip="", beceri="hata düzeltme"))

# 13 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “Tekâlif-i Millîye Emirleri uygulanırken halkın geçimini sürdürebilmesi de gözetilmiştir.”\n\n"
 "<b>Aşağıdakilerden hangisi öğrencinin bu sonucunu destekleyen bir kanıttır?</b>",
 ["Erzak ve hayvanların tamamının değil, belirli bir kısmının alınması", "Silah ve cephanenin üç gün içinde teslim edilmesi",
  "Emirlerin Başkomutan tarafından yayımlanması", "Ustaların ordu için çalıştırılması"], "A",
 "Erzakın %40'ı, hayvanların %20'si alınmış; kalan kısım halkta bırakılmıştır.",
 "Sonuç 'halkın geçimi' ile ilgilidir; kanıt halkta bırakılan payı göstermelidir.",
 "Cevap A.",
 {"B": "İlgisiz: Teslim süresi halkın geçimini göstermez.", "C": "İlgisiz: Emri verenin kim olduğu bu sonucu desteklemez.",
  "D": "Ters yönde: Ustaların ordu için çalışması halktan istenen bir fedakârlıktır."},
 kalip="", beceri="kanıt değerlendirme"))

# 14 · S1 · belge · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıda Tekâlif-i Millîye günlerini yaşamış bir köylünün anlattıklarından yola çıkılarak yazılmış temsilî bir hatıra verilmiştir.\n\n"
 "<b>Bu hatırada asıl vurgulanan düşünce aşağıdakilerden hangisidir?</b>",
 ["Halkın kendi geleceğini ordunun başarısına bağladığı", "Halkın emirlere karşı çıktığı",
  "Ordunun ihtiyaçlarının yurt dışından karşılandığı", "Kağnıların yalnızca ticaret için kullanıldığı"], "A",
 "Hatıra halkın fedakârlığını ve ordunun başarısını kendi kurtuluşu olarak gördüğünü anlatır.",
 "Hatırada: 'herkes elindekini getirdi', 'Ordu ayakta kalırsa biz de ayakta kalırız.'",
 "Cevap A.",
 {"B": "Ters anlam: Hatırada istekli bir katılım anlatılır.", "C": "Hatırada yok: Eşyalar köyden toplanmıştır.",
  "D": "Ters bilgi: Kağnı cepheye malzeme taşımak için komisyona yazdırılmıştır."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("eski", ["“O yaz köyümüzde herkes elindekini getirdi. Annem gece demeden çorap ördü, babam kağnımızı cepheye malzeme taşımak için komisyona yazdırdı. "
                        "Babam hep, ‘Ordu ayakta kalırsa biz de ayakta kalırız.’ derdi.”"], fs=36), baz="belge"))

# 15 · S3 · kodlama · orta
S.append(Q("S3", "orta", "şema",
 "Yukarıdaki tabloda Tekâlif-i Millîye Emirleri ile ilgili ifadeler ve her ifade için iki harf verilmiştir. Bir öğrenci, ifade doğruysa “Doğruysa” sütunundaki, "
 "yanlışsa “Yanlışsa” sütunundaki harfi seçip harfleri yukarıdan aşağıya sıralayarak bir kelime oluşturacaktır.\n\n"
 "<b>Bütün ifadeleri doğru değerlendiren öğrenci hangi kelimeyi oluşturur?</b>",
 ["UMUT", "UEUT", "AMOT", "UMUK"], "A",
 "Silahlar üç günde teslim edilecekti (D); erzakın %40'ı alındı (II Y); her ilçede komisyon kuruldu (D); taşıtlar ayda bir 100 km taşıma yaptı (D).",
 "I D → U · II Y → M · III D → U · IV D → T.",
 "UMUT. Cevap A.",
 {"B": "Hatalı değerlendirme: Erzakın %20'sinin alındığı doğru sanılmış.", "C": "Hatalı değerlendirme: I ve III yanlış sanılmış.",
  "D": "Hatalı değerlendirme: 100 km taşıma yükümlülüğü yanlış sanılmış."},
 kalip="görselli", beceri="kodlama", sira_sabit=True,
 gorsel=tablo(["İfade", "Doğruysa", "Yanlışsa"],
              [["I. Silahlar 3 günde teslim edilecekti.", "U", "A"],
               ["II. Erzakın %20'si alınacaktı.", "E", "M"],
               ["III. Her ilçede komisyon kurulacaktı.", "U", "O"],
               ["IV. Taşıtlar ayda bir 100 km taşıma yapacaktı.", "T", "K"]], fs=40), baz="tablo"))

set_yaz(K, 2, S)
