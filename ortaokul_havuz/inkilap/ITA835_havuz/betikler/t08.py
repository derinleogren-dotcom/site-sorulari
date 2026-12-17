from o835 import *
S = []

# 1 · H1 · harita · kolay
S.append(Q("H1", "kolay", "şema",
 "Yukarıdaki haritada Batı Cephesi'ndeki bazı yerler numaralarla gösterilmiştir.\n\n"
 "<b>Mustafa Kemal'in savunma savaşını yönettiği yer ile taarruzu yönettiği yer, haritada sırasıyla hangi numaralarla gösterilmiştir?</b>",
 ["II · I", "I · III", "I · II", "IV · II"], "C",
 "Sakarya Meydan Muharebesi Polatlı çevresinde (I), Büyük Taarruz Kocatepe'den (II) yönetilmiştir.",
 "I Polatlı · II Kocatepe · III İzmir · IV Mudanya.",
 "I · II. Cevap C.",
 {"A": "Ters eşleştirme: Savunma Sakarya'da, taarruz Kocatepe'den yapılmıştır.", "B": "Yer hatası: İzmir taarruzun hedefidir, yönetildiği yer değildir.",
  "D": "Yer hatası: Mudanya ateşkesin imzalandığı yerdir."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita((26.0, 37.4, 33.8, 41.0), [("I", S_["Polatlı"]), ("II", S_["Kocatepe"]), ("III", S_["İzmir"]), ("IV", S_["Mudanya"])],
               noktalar=[S_["Ankara"]], yazilar=[("Ankara", (33.25, 40.15), 30), ("Ege D.", (26.4, 38.6), 30)]), baz="harita:bati"))

# 2 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "30 Ağustos 1922'de Yunan ordusunun büyük bölümü Dumlupınar çevresinde kuşatılarak yenildi. Bu muharebe, Başkomutan Mustafa Kemal tarafından bizzat yönetildiği için "
 "“Başkomutan Meydan Muharebesi” olarak anılır. 30 Ağustos günü günümüzde Zafer Bayramı olarak kutlanmaktadır.\n\n"
 "Bu bilgilere göre,\nI. Muharebenin adı, Mustafa Kemal'in savaştaki rolünü yansıtır.\nII. Muharebe, toplumun ortak belleğinde önemli bir yere sahiptir.\n"
 "III. Muharebe Sakarya Nehri kıyısında yapılmıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B",
 "Başkomutan Meydan Muharebesi Dumlupınar'da yapılmış; 30 Ağustos Zafer Bayramı olarak kutlanmaktadır.",
 "I: 'bizzat yönetildiği için' adı verilmiştir. II: Her yıl bayram olarak kutlanır. III: Metinde Dumlupınar geçer.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: Bayram olarak kutlanması II'yi destekler.", "C": "Çelişen yargı: Muharebe Dumlupınar'da yapılmıştır.",
  "D": "Çelişen yargı: III metinle çelişir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · orta
S.append(Q("K2", "orta", "resim",
 "Yukarıdaki görselde iki farklı savunma anlayışı şematik olarak gösterilmiştir.\n\n"
 "<b>Sakarya'da 1. anlayış uygulansaydı Türk ordusunun karşılaşabileceği en büyük tehlike aşağıdakilerden hangisi olurdu?</b>",
 ["Hat bir noktadan yarıldığında savunmanın çökmesi ve ordunun dağılması", "Ordunun gereğinden fazla alana yayılması",
  "Düşmanın ikmal hatlarının uzaması", "Meclisin Başkomutanlık yetkisini geri alması"], "A",
 "Hat savunmasında bütün güç tek çizgidedir; çizgi yarılırsa arkada savunma kalmaz. Mustafa Kemal bu yüzden alan savunmasını uygulatmıştır.",
 "1. anlayış: tek çizgi (hat) · 2. anlayış: geniş alan (satıh).",
 "Cevap A.",
 {"B": "Ters anlayış: Bu, 2. anlayışın özelliğidir ve tehlike değildir.", "C": "Ters etki: İkmal hatlarının uzaması düşmanın sorunudur.",
  "D": "İlgisiz: Savunma anlayışıyla ilgili değildir."},
 kalip="görselli", beceri="görsel yorumlama", uzun=True,
 gorsel=hat("1. anlayış", "2. anlayış", fs=36), baz="ITA835_hat"))

# 4 · K3 · olumsuz · zor · uzun
S.append(Q("K3", "zor", "metin",
 "Kütahya-Eskişehir Muharebeleri'nden sonra Mustafa Kemal, ordunun Sakarya Nehri'nin doğusuna çekilmesine karar vermiştir.\n\n"
 "<b>Aşağıdakilerden hangisi bu kararın Türk tarafına sağladığı yararlardan biri değildir?</b>",
 ["Ordunun yeniden düzenlenmesi için zaman kazanılması", "Yunan ordusunun ikmal hatlarının uzayıp zayıflaması",
  "Ordunun dağılmadan korunması", "Yunan ordusunun Ankara'ya hiç yaklaşamaması"], "D",
 "Yunan ordusu Sakarya'da Ankara'ya oldukça yaklaşmıştır; çekilme kararı düşmanın ilerlemesini önlemek için değil, ordunun korunması ve düşmanın yıpratılması için alınmıştır.",
 "A, B, C çekilmenin yararlarıdır.",
 "Cevap D.",
 {"A": "Yararıdır: Zaman kazanılmıştır.", "B": "Yararıdır: Düşman üslerinden uzaklaşmıştır.", "C": "Yararıdır: Ordu korunmuştur."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · çubuk · zor
S.append(Q("K4", "zor", "grafik",
 "Yukarıdaki grafikte Türk ordusunun iki büyük savaştan önceki yaklaşık hazırlık süreleri gösterilmiştir.\n\n"
 "<b>Hazırlık sürelerinin bu kadar farklı olmasının en önemli nedeni aşağıdakilerden hangisidir?</b>",
 ["Sakarya'da savaşın zamanını düşman saldırısı belirlemiş, Büyük Taarruz'un zamanını ise Türk tarafı belirlemiştir.",
  "Sakarya'da Mustafa Kemal Başkomutan değildir.", "Büyük Taarruz'dan önce Türk ordusu hiç savaşmamıştır.", "Sakarya için Tekâlif-i Millîye uygulanmamıştır."], "A",
 "Sakarya bir savunma savaşıdır; düşman saldırısı beklenmiş ve kısa sürede hazırlanılmıştır. Büyük Taarruz'da ise Mustafa Kemal ordu tam hazır olana kadar beklemiştir.",
 "Grafik: Sakarya öncesi yaklaşık 1 ay · Büyük Taarruz öncesi yaklaşık 11 ay.",
 "Cevap A.",
 {"B": "Tarihî gerçeğe aykırı: Başkomutanlık Kanunu Sakarya'dan önce çıkarılmıştır.", "C": "Grafikle ilgisiz: Neden olarak geçerli değildir.",
  "D": "Tarihî gerçeğe aykırı: Tekâlif-i Millîye Sakarya'dan önce uygulanmıştır."},
 kalip="grafikli", beceri="grafik yorumlama", uzun=True,
 gorsel=cubuk(["Kütahya-Eskişehir'den\nSakarya'ya", "Sakarya'dan\nBüyük Taarruz'a"], [1, 11], ybas="Ay (yaklaşık)", baslik="Savaş öncesi hazırlık süresi", ylim=(0, 13)), baz="grafik"))

# 6 · K5 · çok sütunlu · orta
S.append(Q("K5", "orta", "metin",
 "Bir öğrenci, Mustafa Kemal'in kararlarını “Karar · Amacı · Sonucu” biçiminde düzenlemektedir.\n\n"
 "<b>Aşağıdakilerden hangisi doğru düzenlenmiştir?</b>",
 ["Alan savunması · Ordunun dağılmasını önlemek · İzmir'in kurtarılması", "Sakarya'nın doğusuna çekilme · Zaman kazanmak · Düşmanın Sakarya'da yıpratılması",
  "Taarruz hazırlıklarını gizleme · Düşmanı yanıltmak · Sakarya'nın kazanılması", "Başkomutanlık yetkisi alma · Ateşkes imzalamak · Mudanya Ateşkesi"], "B",
 "Çekilme kararı zaman kazandırmış ve düşman Sakarya'da yıpratılmıştır.",
 "Üç sütunun üçü de doğru ve birbiriyle tutarlı olmalıdır.",
 "Cevap B.",
 {"A": "Sonuç hatası: Alan savunması Sakarya'yı kazandırmıştır; İzmir 1922'de kurtarılmıştır.", "C": "Sonuç hatası: Gizlilik Büyük Taarruz'a aittir.",
  "D": "Amaç hatası: Başkomutanlık yetkisi orduyu toparlamak için alınmıştır."},
 kalip="", beceri="ilişkilendirme", uzun=True, sira_sabit=True))

# 7 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda üç savaş, sağda ise Mustafa Kemal'in görev ve unvanları verilmiştir. Her savaş, Mustafa Kemal'in o savaş sırasında taşıdığı görev ve unvanla eşleştirilecektir. Sağdakilerden biri açıkta kalacaktır.\n\n"
 "<b>Eşleştirme aşağıdakilerin hangisinde doğru yapılmıştır?</b>",
 ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-d", "1-b, 2-c, 3-d"], "A",
 "Kütahya-Eskişehir'de TBMM Başkanıdır; Sakarya'da Başkomutandır; Büyük Taarruz'da Başkomutan olarak Mareşal rütbesi ve Gazi unvanını da taşımaktadır.",
 "1 → a · 2 → b · 3 → c · d (Cumhurbaşkanı, 1923) açıkta.",
 "1-a, 2-b, 3-c. Cevap A.",
 {"B": "Kronoloji: Başkomutanlık Kütahya-Eskişehir'den sonra verilmiştir.", "C": "Kronoloji: Mareşal rütbesi Sakarya'dan sonra verilmiştir.",
  "D": "Kronoloji: Cumhurbaşkanlığı 1923'tedir."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=eslestir(["Kütahya-Eskişehir (Temmuz 1921)", "Sakarya (Ağu.-Eyl. 1921)", "Büyük Taarruz (Ağustos 1922)"],
                 ["TBMM Başkanı", "TBMM Başkanı ve Başkomutan", "Başkomutan, Mareşal ve Gazi", "Cumhurbaşkanı"], fs=34), baz="eslestir"))

# 8 · K7 · sıralama · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki kartlarda Sakarya zaferinden sonra yaşanan gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["III - I - IV - II", "I - III - IV - II", "III - I - II - IV", "III - IV - I - II"], "A",
 "Gazi unvanı (Eylül 1921) → Ankara Antlaşması (Ekim 1921) → Büyük Taarruz (Ağustos 1922) → Mudanya Ateşkesi (Ekim 1922).",
 "III → I → IV → II.",
 "III - I - IV - II. Cevap A.",
 {"B": "Kronoloji: Gazi unvanı Ankara Antlaşması'ndan öncedir.", "C": "Kronoloji: Mudanya, Büyük Taarruz'dan sonradır.",
  "D": "Kronoloji: Büyük Taarruz 1922'dedir."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=kartlar(["Fransa ile Ankara Antlaşması imzalandı.", "Mudanya Ateşkesi imzalandı.", "Mustafa Kemal'e Gazi unvanı verildi.", "Büyük Taarruz başladı."], fs=38), baz="kartlar"))

# 9 · K8 · boşluk (sahne) · kolay
S.append(Q("K8", "kolay", "resim",
 "Yukarıdaki görselde Büyük Taarruz'un sonunda yaşanan bir olay temsilî olarak canlandırılmış, görselin tarih bilgisi boş bırakılmıştır.\n\n"
 "<b>Boş bırakılan yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["9 Eylül 1922", "30 Ağustos 1922", "13 Eylül 1921", "11 Ekim 1922"], "A",
 "Türk ordusu 9 Eylül 1922'de İzmir'e girmiştir.",
 "Görsel: İzmir rıhtımı, Türk süvarileri.",
 "Cevap A.",
 {"B": "Kronoloji: Başkomutan Meydan Muharebesi'nin tarihidir.", "C": "Kronoloji: Sakarya'nın bitiş tarihidir.", "D": "Kronoloji: Mudanya Ateşkesi'nin tarihidir."},
 kalip="görselli", beceri="kronoloji",
 gorsel=izmir("İzmir, ........"), baz="ITA835_izmir"))

# 10 · K9 · D/Y öğrenciler · kolay
S.append(Q("K9", "kolay", "resim",
 "Yukarıdaki görselde üç öğrencinin Sakarya ve Büyük Taarruz süreciyle ilgili ifadeleri verilmiştir.\n\n"
 "<b>Öğrencilerin ifadeleri sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - D", "D - Y - Y", "D - D - Y", "Y - D - Y"], "C",
 "Sakarya'dan sonra ordu taarruz dönemine geçti; Büyük Taarruz yaklaşık bir yıllık hazırlıktan sonra yapıldı; Başkomutanlık Sakarya'dan önce verildi.",
 "Can D · Elif D · Ali Y.",
 "D - D - Y. Cevap C.",
 {"A": "Kronoloji: Başkomutanlık Sakarya'dan önce verilmiştir.", "B": "Hatalı değerlendirme: Hazırlık yaklaşık bir yıl sürmüştür.",
  "D": "Hatalı değerlendirme: Sakarya'dan sonra taarruz dönemine geçilmiştir."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=ogrenciler(["can", "elif", "ali"], ["Sakarya'dan sonra ordu taarruz dönemine geçti.", "Büyük Taarruz yaklaşık bir yıllık hazırlıktan sonra yapıldı.",
                                            "Başkomutanlık görevi Sakarya'dan sonra verildi."], fs=34), baz="ogrenciler"))

# 11 · K10 · hata (tablo) · zor
S.append(Q("K10", "zor", "şema",
 "Bir öğrenci, Mustafa Kemal'in 1921-1922 yıllarındaki rolüyle ilgili yukarıdaki zaman çizelgesini hazırlamıştır. Çizelgede bir tarih yanlış yazılmıştır.\n\n"
 "<b>Yanlış yazılan tarih hangi satırdadır ve bu yanlışlık neden fark edilebilir?</b>",
 ["III · Gazi unvanı Sakarya zaferinin ödülüdür; Büyük Taarruz'dan önce verilmiştir.", "I · Başkomutanlık Sakarya'dan sonra verilmiştir.",
  "II · Sakarya 1922'de yapılmıştır.", "IV · Büyük Taarruz Sakarya'dan önce yapılmıştır."], "A",
 "Gazi unvanı 19 Eylül 1921'de verilmiştir; çizelgede 1922 yazılmıştır.",
 "I 5 Ağustos 1921 (doğru) · II 23 Ağustos 1921 (doğru) · III 19 Eylül 1922 (yanlış) · IV 26 Ağustos 1922 (doğru).",
 "Cevap A.",
 {"B": "Yanlış gerekçe: Başkomutanlık Sakarya'dan öncedir; I doğrudur.", "C": "Yanlış gerekçe: Sakarya 1921'dedir; II doğrudur.",
  "D": "Yanlış gerekçe: Büyük Taarruz 1922'dedir; IV doğrudur."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=tablo(["Gelişme", "Tarih"], [["I. Başkomutanlık Kanunu", "5 Ağustos 1921"], ["II. Sakarya'nın başlaması", "23 Ağustos 1921"],
                                    ["III. Gazi unvanının verilmesi", "19 Eylül 1922"], ["IV. Büyük Taarruz'un başlaması", "26 Ağustos 1922"]], fs=40), baz="tablo"))

# 12 · K13 · görüş (iki panel) · orta
S.append(Q("K13", "orta", "şema",
 "Yukarıdaki panellerde iki tarihçinin görüşleri verilmiştir.\n\n<b>İki tarihçinin ortak olarak vurguladığı düşünce aşağıdakilerden hangisidir?</b>",
 ["Sakarya zaferi, Büyük Taarruz'a giden süreci başlatmıştır.", "Büyük Taarruz, Sakarya'dan önce planlanmıştır.",
  "Sakarya'da Türk ordusu saldırı savaşı yapmıştır.", "Büyük Taarruz Sakarya'dan bağımsız bir gelişmedir."], "A",
 "Sakarya'dan sonra Türk ordusu bir daha geri çekilmemiş, savunmadan taarruz dönemine geçmiştir.",
 "I: Sakarya son geri çekiliştir; bundan sonra ileri gidilmiştir · II: Büyük Taarruz'un başarısı Sakarya'da kazanılan güvene dayanır.",
 "Cevap A.",
 {"B": "Görüşlerde yok: Plan Sakarya'dan sonra yapılmıştır.", "C": "Nitelik hatası: Sakarya savunma savaşıdır.",
  "D": "Görüşlerle çelişir: İkisi de bağlantı kurar."},
 kalip="görselli", beceri="görüş değerlendirme",
 gorsel=panel2("I. tarihçi", "II. tarihçi", "“Sakarya, ordunun son geri çekilişidir; bundan sonra hep ileri gidilmiştir.”",
               "“Büyük Taarruz'un başarısı, Sakarya'da kazanılan güvene dayanır.”", fs=40, ok=False), baz="panel2"))

# 13 · Tip3c · bağlam · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir belgeselde şu bilgi verilmektedir: “Sakarya Meydan Muharebesi sürerken TBMM'de, düşmanın Ankara'ya ulaşması ihtimaline karşı Meclisin Kayseri'ye taşınması konuşulmuştu.”\n\n"
 "<b>Bu bilgi, Mustafa Kemal'in Sakarya'daki rolüyle ilgili hangi çıkarımı en çok destekler?</b>",
 ["Sakarya'daki savunmanın başarısı, TBMM'nin Ankara'da varlığını sürdürmesi için hayati önemdeydi.", "Mustafa Kemal savaşı Kayseri'den yönetmiştir.",
  "Meclis, Sakarya'dan önce Kayseri'ye taşınmıştır.", "Sakarya'da Türk ordusu taarruz etmiştir."], "A",
 "Sakarya'nın kaybedilmesi Ankara'yı ve Meclisi doğrudan tehdit edecekti; Mustafa Kemal'in yönettiği savunma bu tehlikeyi ortadan kaldırmıştır.",
 "Anahtar: 'ihtimaline karşı ... konuşulmuştu' (taşınma gerçekleşmemiştir).",
 "Cevap A.",
 {"B": "Metinle çelişir: Mustafa Kemal cephededir.", "C": "Metinle çelişir: Yalnızca konuşulmuştur.", "D": "Nitelik hatası: Sakarya savunma savaşıdır."},
 kalip="bağlam", beceri="bağlamdan çıkarım", baglam=True, uzun=True))

# 14 · Tip3d · düzeltme · orta
S.append(Q("Tip3d", "orta", "metin",
 "Bir öğrencinin defterinde şu cümle yer almaktadır:\n“Büyük Taarruz'un ardından imzalanan Mudanya Ateşkesi ile <u>İzmir</u> savaş yapılmadan kurtarılmıştır.”\n\n"
 "<b>Cümlenin tarihsel olarak doğru olması için altı çizili bölüm aşağıdakilerden hangisiyle değiştirilmelidir?</b>",
 ["Doğu Trakya", "Kars", "Adana", "Eskişehir"], "A",
 "Mudanya Ateşkesi ile Doğu Trakya savaş yapılmadan Türk yönetimine bırakılmıştır.",
 "İzmir, Büyük Taarruz sırasında savaşla kurtarılmıştır (9 Eylül 1922).",
 "Cevap A.",
 {"B": "Yer hatası: Kars, 1921 Kars Antlaşması ile ilgilidir.", "C": "Yer hatası: Adana, Ankara Antlaşması ile kurtarılmıştır.",
  "D": "Yer hatası: Eskişehir Büyük Taarruz sırasında kurtarılmıştır."},
 kalip="", beceri="düzeltme"))

# 15 · S1 · belge · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıda Büyük Taarruz'dan sonra Başkomutan tarafından yayımlandığı varsayılan temsilî bir bildiri verilmiştir.\n\n"
 "<b>Bildiriye göre Başkomutan zaferi aşağıdakilerin hangisine bağlamıştır?</b>",
 ["Milletin azmine ve ordunun kahramanlığına", "Yabancı devletlerin desteğine", "Yalnızca kendi planına", "Ateşkes görüşmelerine"], "A",
 "Mustafa Kemal zaferi milletin ve ordunun ortak eseri olarak görmüştür.",
 "Bildiride: 'milletimizin azmi', 'kahraman ordumuzun eseri'.",
 "Cevap A.",
 {"B": "Belgede yok.", "C": "Belgeyle çelişir: Zafer millete ve orduya mal edilmiştir.", "D": "Belgede yok: Ateşkesten söz edilmez."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("eski", ["“Ordumuz düşmanı Dumlupınar'da yenmiş ve takibe başlamıştır. Bu zafer, milletimizin sarsılmaz azminin ve kahraman ordumuzun eseridir.” — Başkomutan"], fs=38), baz="belge"))

set_yaz(K, 8, S)
