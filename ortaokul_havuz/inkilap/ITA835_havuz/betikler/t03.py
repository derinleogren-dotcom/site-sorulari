from o835 import *
S = []

# 1 · H1 · harita · zor
S.append(Q("H1", "zor", "şema",
 "Sakarya zaferinden sonra TBMM Hükûmeti, Ekim 1921'de iki önemli antlaşma imzaladı: Kafkas cumhuriyetleriyle Kars Antlaşması ve Fransa ile Ankara Antlaşması.\n\n"
 "<b>Bu antlaşmalarla güvence altına alınan cephelerin bulunduğu bölgeler yukarıdaki haritada hangi numaralarla gösterilmiştir?</b>",
 ["I ve II", "I ve III", "II ve III", "Yalnız III"], "A",
 "Kars Antlaşması ile doğu sınırı, Ankara Antlaşması ile güney sınırı büyük ölçüde belirlenmiş; Fransızlar güneyden çekilmiştir.",
 "I Kars (doğu) · II Antep-Adana çevresi (güney) · III İzmir (batı, hâlâ Yunan işgalinde).",
 "I ve II. Cevap A.",
 {"B": "Yer hatası: İzmir çevresi Batı Cephesi'dir; Yunan ordusu 1922'ye kadar buradadır.", "C": "Eksik/yanlış: Doğu (Kars) dâhil edilmemiş, batı eklenmiş.",
  "D": "Yer hatası: Batı Cephesi ancak Büyük Taarruz ile kurtarılmıştır."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita(TR, [("I", S_["Kars"]), ("II", S_["Antep"]), ("III", S_["İzmir"])], yazilar=[("Karadeniz", (34.5, 42.0), 36), ("Akdeniz", (31.0, 36.15), 36)]), baz="harita:tr"))

# 2 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "Sakarya Meydan Muharebesi'nde Mustafa Kemal, “Hat savunması yoktur, alan savunması vardır.” anlayışını uygulattı. Bu anlayışa göre çekilmek zorunda kalan bir birlik, "
 "durabildiği ilk noktada yeniden savunma kuracak ve direnişini sürdürecekti.\n\n"
 "Bu bilgilere göre,\nI. Savunma esnek bir anlayışla yapılmıştır.\nII. Ordunun dağılmadan direnmesi amaçlanmıştır.\n"
 "III. Birliklerin geri çekilmesi hiçbir durumda kabul edilmemiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B",
 "Alan savunmasında bir hattın düşmesi savaşın kaybı sayılmamış, birlikler yeni noktada savunmayı sürdürmüştür.",
 "I: 'durabildiği ilk noktada yeniden savunma'. II: 'direnişini sürdürecekti'. III: Metinde çekilmek zorunda kalan birlikten söz edilir.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: Direnişin sürdürülmesi II'yi destekler.", "C": "Çelişen yargı: Metin çekilmenin olabileceğini kabul eder.",
  "D": "Çelişen yargı: III metinle çelişir; I seçilmemiştir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki iki panelde iki farklı savunma anlayışı şematik olarak gösterilmiştir. Mavi oklar düşman saldırısını, kırmızı çizgi ve alan savunan birlikleri temsil etmektedir.\n\n"
 "<b>Mustafa Kemal'in Sakarya Meydan Muharebesi'nde uyguladığı savunma anlayışını gösteren panel ve bu anlayışın özelliği aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["II · Bütün vatan toprağı savunulacak alandır.", "I · Yalnızca tek bir hat savunulur.",
  "I · Hat düşerse savaş kaybedilmiş sayılır.", "II · Ordu savaşmadan geri çekilir."], "A",
 "Satıh (alan) savunması anlayışında savunulacak yer bütün vatandır; bir hattın düşmesi savunmanın sonu değildir.",
 "Panel I: tek çizgi (hat) · Panel II: geniş alan ve dağılmış birlikler (satıh).",
 "Cevap A.",
 {"B": "Ters anlayış: Mustafa Kemal hat savunmasını reddetmiştir.", "C": "Ters anlayış: Bu, hat savunmasının zayıflığıdır.",
  "D": "Yanlış özellik: Alan savunmasında direniş sürer."},
 kalip="görselli", beceri="görsel yorumlama", uzun=True, sira_sabit=True,
 gorsel=hat("I", "II", fs=40), baz="ITA835_hat"))

# 4 · K3 · olumsuz · zor · uzun şıklı
S.append(Q("K3", "zor", "metin",
 "Sakarya Meydan Muharebesi'nin kazanılması Türk milletinin hem askerî hem siyasi alanda güç kazanmasını sağlamıştır.\n\n"
 "<b>Aşağıdakilerden hangisi Sakarya zaferinin sonuçlarından biri değildir?</b>",
 ["Kafkas cumhuriyetleriyle Kars Antlaşması'nın imzalanması", "Fransa ile Ankara Antlaşması'nın imzalanması",
  "Mustafa Kemal'e Mareşal rütbesi ve Gazi unvanı verilmesi", "Yunan ordusunun Anadolu'dan tamamen çıkarılması"], "D",
 "Yunan ordusu Anadolu'dan ancak Büyük Taarruz (1922) ile tamamen çıkarılmıştır.",
 "A, B, C Sakarya'dan sonra (1921) gerçekleşmiştir. D Büyük Taarruz'un sonucudur.",
 "D. Cevap D.",
 {"A": "Sonucudur: Ekim 1921.", "B": "Sonucudur: Ekim 1921.", "C": "Sonucudur: 19 Eylül 1921."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · gantt · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki zaman çubuklarında Sakarya Meydan Muharebesi ile Büyük Taarruz gösterilmiştir.\n\n"
 "<b>Grafiğe göre Sakarya Meydan Muharebesi'nin sona ermesinden Büyük Taarruz'un başlamasına kadar yaklaşık kaç ay geçmiştir?</b>",
 ["6", "9", "11", "14"], "C",
 "Sakarya 13 Eylül 1921'de bitti; Büyük Taarruz 26 Ağustos 1922'de başladı.",
 "13 Eylül 1921 → 13 Ağustos 1922: 11 ay; ardından yaklaşık 2 hafta daha. Yaklaşık 11 ay.",
 "Yaklaşık 11 ay. Cevap C.",
 {"A": "Yanlış okuma: Ara dönemin yarısı alınmış.", "B": "Hesap hatası: Aylar eksik sayılmış.",
  "D": "Hesap hatası: Bir yıldan uzun süre hesaplanmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=gantt(["Sakarya\n(23 Ağu-13 Eyl 1921)", "Büyük Taarruz\n(26 Ağu-9 Eyl 1922)"],
              [(yil(8, 23), yil(9, 13)), (yil(8, 26, 1922), yil(9, 9, 1922))],
              [(yil(8, 1), "Ağu 1921"), (yil(11, 1), "Kas 1921"), (yil(2, 1, 1922), "Şub 1922"), (yil(5, 1, 1922), "May 1922"), (yil(8, 1, 1922), "Ağu 1922"), (yil(10, 1, 1922), "Eki 1922")],
              baslik="1921-1922"), baz="grafik"))

# 6 · K5 · çok sütunlu · orta
S.append(Q("K5", "orta", "metin",
 "Mustafa Kemal'in Sakarya Meydan Muharebesi'nde ve Büyük Taarruz'da üstlendiği roller farklıdır.\n\n"
 "<b>Aşağıdakilerin hangisinde savaş ile Mustafa Kemal'in o savaştaki rolü doğru eşleştirilmiştir?</b>",
 ["Savaş: Sakarya · Rolü: Satıh savunması anlayışını uygulatması", "Savaş: Sakarya · Rolü: Taarruzu Kocatepe'den yönetmesi",
  "Savaş: Büyük Taarruz · Rolü: Ordunun Sakarya'nın doğusuna çekilmesini emretmesi", "Savaş: Büyük Taarruz · Rolü: “Hat savunması yoktur” emrini vermesi"], "A",
 "Sakarya'da satıh savunması uygulanmış; Büyük Taarruz Kocatepe'den yönetilmiştir.",
 "Sakarya → savunma, çekilme, satıh savunması · Büyük Taarruz → Kocatepe, gizlilik, 'İlk hedefiniz Akdeniz'dir'.",
 "Cevap A.",
 {"B": "Yanlış eşleştirme: Kocatepe Büyük Taarruz'la ilgilidir.", "C": "Yanlış eşleştirme: Çekilme kararı Sakarya öncesidir.",
  "D": "Yanlış eşleştirme: Bu emir Sakarya'da verilmiştir."},
 kalip="", beceri="ilişkilendirme", uzun=True))

# 7 · K7 · sıralama · kolay
S.append(Q("K7", "kolay", "şema",
 "Yukarıdaki kartlarda Büyük Taarruz'a ait gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - IV - III - I", "II - III - IV - I", "IV - II - III - I", "II - IV - I - III"], "A",
 "26 Ağustos taarruz → 30 Ağustos Başkomutan Meydan Muharebesi → 1 Eylül 'İlk hedefiniz Akdeniz'dir' emri → 9 Eylül İzmir.",
 "II → IV → III → I.",
 "Cevap A.",
 {"B": "Kronoloji: Emir, Başkomutan Meydan Muharebesi'nden sonra verilmiştir.", "C": "Kronoloji: Muharebe taarruzun başlamasından sonradır.",
  "D": "Kronoloji: İzmir'e giriş en son gerçekleşmiştir."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=kartlar(["Türk ordusu İzmir'e girdi.", "Kocatepe'den taarruz başladı.", "“İlk hedefiniz Akdeniz'dir.” emri verildi.", "Başkomutan Meydan Muharebesi kazanıldı."], fs=38), baz="kartlar"))

# 8 · K8 · akış boşluk · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki şemada bazı etkenler ve bu etkenlerin sonucunda gerçekleşen bir gelişme verilmiş, gelişme soru işaretiyle gösterilmiştir.\n\n"
 "<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Sakarya zaferi", "Mudanya Ateşkesi", "Lozan Antlaşması", "Saltanatın kaldırılması"], "A",
 "Satıh savunması, Tekâlif-i Millîye ile toplanan malzeme ve Mustafa Kemal'in cepheden yönetimi Sakarya zaferini getirmiştir.",
 "Üç etken de 1921 yazına aittir.",
 "Cevap A.",
 {"B": "Kronoloji: Mudanya Ekim 1922'dedir.", "C": "Kronoloji: Lozan 1923'tedir.", "D": "Konu farkı: Saltanatın kaldırılması siyasi bir karardır."},
 kalip="görselli", beceri="neden-sonuç",
 gorsel=akis(["Satıh savunması", "Tekâlif-i Millîye", "Cepheden yönetim"], "?", fs=42), baz="akis"))

# 9 · K9 · D/Y notlar · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki not kâğıdında Sakarya Meydan Muharebesi'nin sonuçlarıyla ilgili ifadeler verilmiştir.\n\n"
 "<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - D - D", "D - Y - Y - D", "D - D - Y - D", "Y - D - Y - D"], "C",
 "Kars Antlaşması imzalandı; ordu savunmadan taarruz dönemine geçti; Yunan ordusu İzmir'den 1922'de çıkarıldı; Ankara Antlaşması ile güney sınırı belirlendi.",
 "I D · II D · III Y · IV D.",
 "D - D - Y - D. Cevap C.",
 {"A": "Kronoloji: Yunan ordusu İzmir'den 1922'de çıkarılmıştır.", "B": "Hatalı değerlendirme: Ordu taarruz dönemine geçmiştir.",
  "D": "Hatalı değerlendirme: Kars Antlaşması Sakarya'dan sonra imzalanmıştır."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=notlar("Sakarya zaferinden sonra", ["Kars Antlaşması imzalandı.", "Türk ordusu savunmadan taarruz dönemine geçti.",
                                            "Yunan ordusu hemen İzmir'den çıkarıldı.", "Fransa ile Ankara Antlaşması imzalandı."]), baz="notlar"))

# 10 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["2", "5", "6", "7"], "C",
 "Sakarya bir savunma savaşıdır; savaştan sonra Gazi unvanı verildi; savaş 1921'de yapıldı.",
 "Kök Y → sağ kutu 'Gazi unvanı' D → c kutusu '1922'de yapıldı' Y → 6.",
 "6 numaralı çıkış. Cevap C.",
 {"A": "Hatalı başlangıç: Türk ordusunun Sakarya'da saldırı yaptığı doğru sanılmış.", "B": "Hatalı değerlendirme: Sakarya'nın 1922'de yapıldığı doğru sanılmış.",
  "D": "Hatalı değerlendirme: Gazi unvanının verildiği yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Sakarya'da Türk ordusu saldırı savaşı yapmıştır.",
             ["Savaşı İsmet Paşa yönetmiştir.", "Savaştan sonra Gazi unvanı verilmiştir."],
             ["İzmir kurtarılmıştır.", "Ordu çekilmiştir.",
              "Savaş 1922'de yapılmıştır.", "Kars Antlaşması imzalanmıştır."]), baz="agac"))

# 11 · K13 · görüş (Meclis) · orta
S.append(Q("K13", "orta", "resim",
 "Yukarıdaki görselde Ağustos 1921'in başında TBMM'de yapılan bir tartışma temsilî olarak canlandırılmıştır. Balonlarda iki milletvekilinin görüşleri yer almaktadır.\n\n"
 "<b>Tartışmanın sonunda kabul edilen aşağıdaki düzenlemelerden hangisi iki milletvekilinin görüşünü de dikkate almıştır?</b>",
 ["Meclisin yetkilerinin Mustafa Kemal'e üç ay süreyle verilmesi", "Meclisin kapatılarak bütün yetkinin orduya bırakılması",
  "Mustafa Kemal'e hiçbir yetki verilmemesi", "Meclisin yetkilerinin süresiz olarak Mustafa Kemal'e verilmesi"], "A",
 "Başkomutanlık Kanunu ile yetki Mustafa Kemal'e verilmiş (birinci görüş), ama süreyle sınırlandırılmıştır (ikinci görüş).",
 "Sol: geniş yetki, hızlı toparlanma · Sağ: süresiz yetki Meclis denetimini zayıflatır → süreli geniş yetki.",
 "Cevap A.",
 {"B": "İki görüşe de aykırı: Meclis kapatılmamıştır.", "C": "Birinci görüşe aykırı: Yetki verilmiştir.",
  "D": "İkinci görüşe aykırı: Yetki süreyle sınırlandırılmıştır."},
 kalip="görselli", beceri="görüş değerlendirme",
 gorsel=meclis("Mustafa Kemal'e geniş yetki verilmeli, ordu hızla toparlanmalı.", "Yetki süresiz verilirse Meclisin denetimi zayıflar.", fs=32), baz="ITA835_meclis"))

# 12 · Tip3c · bağlam · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğrenci şu yorumu yapmıştır: “Ordunun Sakarya'nın doğusuna çekilmesi, savaşta Türk tarafına önemli bir üstünlük sağlamıştır.”\n\n"
 "<b>Öğrencinin bu yoruma ulaşabilmesi için aşağıdakilerden hangisini de bilmesi gerekir?</b>",
 ["Yunan ordusunun ilerledikçe erzak ve cephane getirdiği ikmal hatlarının uzayıp zayıfladığını", "Sakarya'nın 22 gün sürdüğünü",
  "Mustafa Kemal'in Başkomutan seçildiğini", "Tekâlif-i Millîye komisyonlarının her ilçede kurulduğunu"], "A",
 "Geri çekilme Yunan ordusunu üslerinden uzaklaştırmış, ikmal hatlarını uzatarak zayıflatmıştır.",
 "Yorumun anahtarı 'üstünlük'tür; çekilmenin düşmana etkisi bilinmelidir.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Süre üstünlüğü açıklamaz.", "C": "Doğru ama ilgisiz: Görev bilgisi çekilmenin etkisini açıklamaz.",
  "D": "Doğru ama ilgisiz: Cephe gerisiyle ilgilidir; çekilmenin etkisini açıklamaz."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 13 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “Mustafa Kemal, Sakarya'da askerlerine savundukları toprağın değerini hatırlatarak onları direnmeye yöneltmiştir.”\n\n"
 "<b>Aşağıdakilerden hangisi bu sonucu destekleyen en güçlü kanıttır?</b>",
 ["“Vatanın her karış toprağı, vatandaşın kanıyla ıslanmadıkça terk olunamaz.” sözü", "Savaştan sonra kendisine Mareşal rütbesi verilmesi",
  "Savaşın 23 Ağustos'ta başlaması", "Savaştan sonra Kars Antlaşması'nın imzalanması"], "A",
 "Bu söz, askerlere her karış toprağın vazgeçilmez olduğunu hatırlatır.",
 "Sonuç askerlere yöneltilen bir mesajdır; kanıt da bu mesajı içermelidir.",
 "Cevap A.",
 {"B": "İlgisiz: Zafer sonrası bir ödüldür.", "C": "İlgisiz: Tarih bilgisidir.", "D": "İlgisiz: Diplomatik bir sonuçtur."},
 kalip="", beceri="kanıt değerlendirme", uzun=True))

# 14 · S1 · belge · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıda 19 Eylül 1921'de TBMM'de alınan bir kararın içeriğini yansıtan temsilî bir belge verilmiştir.\n\n<b>Bu belgeye göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["TBMM, Mustafa Kemal'in Sakarya'daki başarısını takdir etmiştir.", "Mustafa Kemal Başkomutanlık görevinden alınmıştır.",
  "Karar Büyük Taarruz'dan sonra alınmıştır.", "Mustafa Kemal'e Cumhurbaşkanlığı görevi verilmiştir."], "A",
 "Sakarya zaferinden sonra TBMM, Mustafa Kemal'e Mareşal rütbesi ve Gazi unvanı vermiştir.",
 "Belgede: 'Sakarya zaferinden dolayı', 'Mareşal rütbesi ve Gazi unvanı'.",
 "Cevap A.",
 {"B": "Belgede yok: Görevden alma söz konusu değildir.", "C": "Kronoloji: Karar 1921'de alınmıştır.", "D": "Kronoloji: Cumhurbaşkanlığı 1923'te başlamıştır."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("resmi", ["TBMM Kararı (19 Eylül 1921)", "Sakarya Meydan Muharebesi'nde kazanılan zaferden dolayı Başkomutan Mustafa Kemal Paşa'ya "
                         "Mareşal rütbesi ve Gazi unvanı verilmesine karar verilmiştir."], fs=36), baz="belge"))

# 15 · S2 · analoji · orta
S.append(Q("S2", "orta", "metin",
 "Bir satranç oyuncusu, rakibi güçlü bir saldırıya geçtiğinde taşlarını bir süre geri çeker. Rakip ilerledikçe taşları dağılır ve zayıflar. "
 "Oyuncu daha sonra hazırlığını tamamlayıp güçlü bir karşı saldırıyla oyunu kazanır.\n\n"
 "<b>Bu durum Millî Mücadele'deki hangi süreçle en çok benzerlik gösterir?</b>",
 ["Ordunun Sakarya'nın doğusuna çekilip Yunan ordusunu yıprattıktan sonra Büyük Taarruz'a geçmesi", "TBMM'nin açılması ve Misakımillî'nin kabulü",
  "Maarif Kongresi'nin toplanması", "Mudanya Ateşkesi ile Doğu Trakya'nın savaşsız kurtarılması"], "A",
 "Geri çekilme → Sakarya'da düşmanın yıpratılması → hazırlık → Büyük Taarruz ile kesin zafer.",
 "Taşları geri çekme ↔ Sakarya'nın doğusuna çekilme · karşı saldırı ↔ Büyük Taarruz.",
 "Cevap A.",
 {"B": "Benzerlik yok: Siyasi gelişmelerdir.", "C": "Benzerlik yok: Eğitimle ilgilidir.", "D": "Yüzeysel benzerlik: Savaşsız kazanımdır; geri çekilme-karşı saldırı yoktur."},
 kalip="", beceri="analoji"))

set_yaz(K, 3, S)
