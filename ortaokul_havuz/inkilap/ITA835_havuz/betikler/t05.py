from o835 import *
S = []

# 1 · H1 · harita · orta
S.append(Q("H1", "orta", "şema",
 "Kütahya-Eskişehir Muharebeleri'nden sonra Mustafa Kemal, ordunun yeni bir savunma bölgesine çekilmesine karar verdi. Haritada bu karar için düşünülebilecek iki bölge I ve II ile gösterilmiştir.\n\n"
 "<b>Mustafa Kemal'in savunma için seçtiği bölge ve bu seçimin amacı aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["I · Eskişehir'i elde tutmak", "II · Nehri doğal bir engel olarak kullanıp Ankara'yı korumak",
  "I · Düşmanın ikmal hatlarını kısaltmak", "II · İzmir'e kolayca taarruz edebilmek"], "B",
 "Ordu Sakarya Nehri'nin doğusuna çekilmiş; nehir ve arazi savunmaya yardımcı olmuş, Ankara ve TBMM korunmuştur.",
 "I nehrin batısında, Eskişehir'e yakın · II nehrin doğusunda, Ankara'ya yakın.",
 "II · Nehri doğal bir engel olarak kullanıp Ankara'yı korumak. Cevap B.",
 {"A": "Yer hatası: Eskişehir bırakılmış, ordu doğuya çekilmiştir.", "C": "Yer ve amaç hatası: Çekilme düşmanın ikmal hatlarını uzatmıştır.",
  "D": "Amaç hatası: Sakarya'da savunma yapılmıştır; İzmir hedefi 1922'dedir."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=sakarya_haritasi([("I", (30.95, 39.62)), ("II", (32.45, 39.62))], noktalar=[(S_["Eskişehir"], "Eskişehir"), (S_["Ankara"], "Ankara")],
                         yazilar=[("Tuz Gölü", (33.4, 38.8), 30)]), baz="harita:sakarya"))

# 2 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "Sakarya zaferinden sonra ordunun eksikleri giderildi; yeni birlikler kuruldu, silah ve cephane toplandı. Mustafa Kemal cepheyi sık sık denetledi, "
 "komutanlarla taarruz planını ayrıntılı biçimde hazırladı ve birliklere tatbikatlar yaptırdı. Bu hazırlıklar yaklaşık bir yıl sürdü.\n\n"
 "Bu bilgilere göre,\nI. Taarruz plana dayalı olarak hazırlanmıştır.\nII. Ordu taarruz için güçlendirilmiştir.\n"
 "III. Taarruz Sakarya zaferinin hemen ardından başlatılmıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız II", "I ve II", "II ve III"], "C",
 "Büyük Taarruz uzun ve planlı bir hazırlık döneminin ardından yapılmıştır.",
 "I: 'taarruz planını ayrıntılı biçimde hazırladı'. II: 'eksikleri giderildi, yeni birlikler'. III: 'yaklaşık bir yıl sürdü' ile çelişir.",
 "I ve II. Cevap C.",
 {"A": "Eksik çıkarım: Ordunun güçlendirildiği de açıktır.", "B": "Eksik çıkarım: Planlı hazırlık da açıktır.",
  "D": "Çelişen yargı: Hazırlık bir yıl sürmüştür."},
 kalip="öncüllü", kok_tipi="öncüllü", sira_sabit=True))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde Türk ordusunun İzmir'e girişi temsilî olarak canlandırılmıştır.\n\n"
 "<b>Görseldeki olay, Mustafa Kemal'in verdiği hangi emrin hedefine ulaşıldığını gösterir?</b>",
 ["“Ordular! İlk hedefiniz Akdeniz'dir. İleri!”", "“Hat savunması yoktur, alan savunması vardır.”",
  "“Ya istiklal ya ölüm!”", "“Egemenlik kayıtsız şartsız milletindir.”"], "A",
 "1 Eylül 1922'de verilen emirle ordu Akdeniz'e (İzmir'e) yöneltilmiş, 9 Eylül'de İzmir'e girilmiştir.",
 "Görsel: İzmir rıhtımı, Türk süvarileri, 9 Eylül 1922.",
 "Cevap A.",
 {"B": "Savaş karışıklığı: Bu söz Sakarya'ya aittir.", "C": "Dönem farkı: Kongreler dönemine ait bir parolalardır.",
  "D": "Konu farkı: Egemenlik ilkesiyle ilgilidir."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=izmir("İzmir, 9 Eylül 1922"), baz="ITA835_izmir"))

# 4 · K3 · olumsuz · kolay
S.append(Q("K3", "kolay", "metin",
 "Sakarya Meydan Muharebesi'nde Mustafa Kemal, Başkomutan olarak savaşın her aşamasında belirleyici kararlar almıştır.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in Sakarya Meydan Muharebesi'ndeki rollerinden biri değildir?</b>",
 ["Ordunun Sakarya'nın doğusuna çekilmesine karar vermesi", "Alan (satıh) savunması anlayışını uygulatması",
  "Savaşı cepheden bizzat yönetmesi", "Taarruzu Kocatepe'den başlatması"], "D",
 "Kocatepe'den başlatılan taarruz Büyük Taarruz'dur (26 Ağustos 1922).",
 "A, B, C Sakarya'ya aittir.",
 "Cevap D.",
 {"A": "Rolüdür: Çekilme kararı Sakarya'dan öncedir.", "B": "Rolüdür: Satıh savunması Sakarya'da uygulanmıştır.",
  "C": "Rolüdür: Savaş cepheden yönetilmiştir."},
 kalip="", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · çubuk · zor
S.append(Q("K4", "zor", "grafik",
 "Yukarıdaki grafikte Sakarya ve Büyük Taarruz sürecindeki bazı gelişmeler arasında geçen süreler gün olarak gösterilmiştir.\n\n"
 "<b>Grafikteki bilgilere dayanarak aşağıdaki yargılardan hangisine ulaşılabilir?</b>",
 ["TBMM, Sakarya zaferinden kısa süre sonra Mustafa Kemal'i Mareşal rütbesi ve Gazi unvanıyla ödüllendirmiştir.",
  "Mudanya Ateşkesi, İzmir'in kurtuluşundan önce imzalanmıştır.",
  "Mustafa Kemal, yetki aldıktan sonra savaşa hazırlanmak için bir yıl beklemiştir.",
  "Gazi unvanı, Büyük Taarruz'dan sonra verilmiştir."], "A",
 "Sakarya 13 Eylül 1921'de bitti; 19 Eylül 1921'de Mareşal rütbesi ve Gazi unvanı verildi.",
 "I: Kanun → Sakarya'nın başlaması 18 gün · II: Sakarya'nın bitişi → Gazi unvanı 6 gün · III: İzmir'in kurtuluşu → Mudanya 32 gün.",
 "Cevap A.",
 {"B": "Grafik okuma hatası: Mudanya İzmir'den 32 gün sonradır.", "C": "Grafik okuma hatası: Kanun'dan Sakarya'ya 18 gün geçmiştir.",
  "D": "Grafik okuma hatası: Unvan Sakarya'dan 6 gün sonra verilmiştir."},
 kalip="grafikli", beceri="grafik okuma", uzun=True,
 gorsel=cubuk(["Başkomutanlık\nKanunu →\nSakarya'nın\nbaşlaması", "Sakarya'nın\nbitişi →\nGazi unvanı", "İzmir'in\nkurtuluşu →\nMudanya\nAteşkesi"], [18, 6, 32],
              ybas="Gün", baslik="Gelişmeler arasında geçen süre", ylim=(0, 36)), baz="grafik"))

# 6 · K5 · çok sütunlu · zor
S.append(Q("K5", "zor", "metin",
 "Bir öğrenci, Mustafa Kemal'in Sakarya ve Büyük Taarruz sürecindeki rollerini “Tarih · Gelişme · Mustafa Kemal'in rolü” başlıklı bir tabloya yazmaktadır.\n\n"
 "<b>Aşağıdaki satırlardan hangisi doğru doldurulmuştur?</b>",
 ["19 Eylül 1921 · Sakarya zaferi sonrası · Cumhurbaşkanı seçildi.", "5 Ağustos 1921 · Başkomutanlık Kanunu · Meclisin yetkilerini üç ay süreyle üstlendi.",
  "26 Ağustos 1922 · Büyük Taarruz · Taarruzu Ankara'dan telgrafla yönetti.", "11 Ekim 1922 · Mudanya Ateşkesi · Ateşkes görüşmelerinde Türk heyetine başkanlık etti."], "B",
 "Başkomutanlık Kanunu 5 Ağustos 1921'de çıkarılmış, Meclisin yetkileri üç ay süreyle Mustafa Kemal'e verilmiştir.",
 "Üç sütunun üçü de doğru olmalıdır.",
 "Cevap B.",
 {"A": "Rol hatası: 19 Eylül 1921'de Mareşal rütbesi ve Gazi unvanı verilmiştir; Cumhurbaşkanlığı 1923'tedir.",
  "C": "Rol hatası: Taarruz Kocatepe'den yönetilmiştir.", "D": "Rol hatası: Mudanya'da Türk heyetine İsmet Paşa başkanlık etmiştir."},
 kalip="uzun şıklı", beceri="ilişkilendirme", uzun=True, sira_sabit=True))

# 7 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda bazı yer adları, sağda ise bu yerlerde yaşanan gelişmeler verilmiştir. Sağdaki gelişmelerden biri açıkta kalacaktır.\n\n"
 "<b>Yer adları ile gelişmeler aşağıdakilerin hangisinde doğru eşleştirilmiştir?</b>",
 ["1-a, 2-c, 3-d", "1-b, 2-c, 3-a", "1-c, 2-a, 3-d", "1-c, 2-d, 3-b"], "D",
 "Kocatepe: taarruzun yönetildiği yer · Dumlupınar: Başkomutan Meydan Muharebesi · Polatlı: Sakarya Meydan Muharebesi.",
 "1 Kocatepe → c · 2 Dumlupınar → d · 3 Polatlı → b · a (Mudanya Ateşkesi) açıkta.",
 "1-c, 2-d, 3-b. Cevap D.",
 {"A": "Eşleştirme hatası: Kocatepe'de ateşkes imzalanmamıştır.", "B": "Eşleştirme hatası: Kocatepe ile Polatlı karıştırılmıştır.",
  "C": "Eşleştirme hatası: Dumlupınar'da ateşkes imzalanmamıştır."},
 kalip="görselli", beceri="ilişkilendirme", sira_sabit=True,
 gorsel=eslestir(["Kocatepe", "Dumlupınar", "Polatlı"],
                 ["Ateşkes imzalandı.", "Sakarya Meydan Muharebesi yapıldı.", "Taarruz buradan yönetildi.", "Başkomutan Meydan Muharebesi kazanıldı."], fs=36), baz="eslestir"))

# 8 · K7 · sıralama · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki kartlarda 1921 yazında yaşanan gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["III - I - IV - II", "I - III - IV - II", "III - IV - I - II", "III - I - II - IV"], "A",
 "Kütahya-Eskişehir yenilgisi (Temmuz) → Başkomutanlık Kanunu (5 Ağustos) → Tekâlif-i Millîye (7-8 Ağustos) → Sakarya'nın başlaması (23 Ağustos).",
 "III → I → IV → II.",
 "III - I - IV - II. Cevap A.",
 {"B": "Kronoloji: Kanun, Kütahya-Eskişehir yenilgisinden sonra çıkarılmıştır.", "C": "Kronoloji: Tekâlif-i Millîye, Başkomutanlık yetkisine dayanır; ondan sonradır.",
  "D": "Kronoloji: Sakarya, Tekâlif-i Millîye'den sonra başlamıştır."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=kartlar(["Başkomutanlık Kanunu çıkarıldı.", "Sakarya Meydan Muharebesi başladı.", "Kütahya-Eskişehir Muharebeleri kaybedildi.", "Tekâlif-i Millîye Emirleri yayımlandı."], fs=38), baz="kartlar"))

# 9 · K8 · boşluk (iki panel) · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki iki panelde Mustafa Kemal'in Sakarya'da (1921) ve Büyük Taarruz'da (1922) yönetim anlayışı özetlenmiş, boş bırakılan yerler noktalarla gösterilmiştir.\n\n"
 "<b>Panellerdeki boşluklara sırasıyla aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["alan (satıh) · gizlilik", "hat · gizlilik", "alan (satıh) · ateşkes", "hat · seferberlik"], "A",
 "Sakarya'da alan (satıh) savunması uygulanmış, Büyük Taarruz'da hazırlıklar gizli tutularak düşman habersiz yakalanmıştır.",
 "I: '........ savunması' · II: '........ ile baskın'.",
 "Cevap A.",
 {"B": "Ters anlayış: Mustafa Kemal hat savunmasını reddetmiştir.", "C": "Kavram hatası: Ateşkes taarruzdan sonradır.",
  "D": "Ters anlayış ve kavram hatası: Hat savunması uygulanmamıştır."},
 kalip="görselli", beceri="kavram",
 gorsel=panel2("I · Sakarya", "II · B. Taarruz", "Savunma:\n“........ savunması”", "Taarruz:\n“........ ile baskın”", fs=46, ok=False), baz="panel2"))

# 10 · K10 · hata (tablo) · zor
S.append(Q("K10", "zor", "şema",
 "Bir öğrenci, yukarıdaki tabloda her ifadenin doğru ya da yanlış olduğunu (X) ile işaretlemiştir.\n\n"
 "<b>Öğrencinin yaptığı işaretlemelerden kaç tanesi doğrudur?</b>",
 ["1", "2", "3", "4"], "C",
 "I doğru (Sakarya savunmadır) · II yanlış (BT 1922) · III doğru (Mareşal-Gazi 1921) · IV yanlış (Mudanya'ya İsmet Paşa).",
 "Öğrencinin işaretleri: I Doğru (isabetli) · II Doğru (hatalı) · III Doğru (isabetli) · IV Yanlış (isabetli).",
 "3 işaretleme doğrudur. Cevap C.",
 {"A": "Sayım hatası: Yalnızca bir işaretleme doğru sanılmış.", "B": "Değerlendirme hatası: IV'ün yanlış olduğu fark edilmemiş.",
  "D": "Değerlendirme hatası: II'nin yanlış olduğu fark edilmemiş."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=tablo(["İfade", "Doğru", "Yanlış"], [["I. Sakarya bir savunma savaşıdır.", "X", ""],
                                           ["II. Büyük Taarruz 1921'de yapılmıştır.", "X", ""],
                                           ["III. Mareşal rütbesi Sakarya'dan sonra verilmiştir.", "X", ""],
                                           ["IV. Mudanya'da Türk heyetine Mustafa Kemal başkanlık etmiştir.", "", "X"]], fs=36), baz="tablo"))

# 11 · K13 · görüş (Meclis) · orta
S.append(Q("K13", "orta", "resim",
 "Yukarıdaki görselde 1922 baharında TBMM'de yapılan bir tartışma temsilî olarak canlandırılmıştır.\n\n"
 "<b>İki milletvekilinin görüşlerinin ortak noktası aşağıdakilerden hangisidir?</b>",
 ["Yunan ordusunun Anadolu'dan çıkarılması gerektiği", "Taarruzun hemen yapılması gerektiği",
  "Ordunun daha fazla hazırlanması gerektiği", "Savaşın barış görüşmeleriyle bitirilmesi gerektiği"], "A",
 "Tartışma taarruzun zamanı üzerinedir; iki taraf da düşmanın yurttan çıkarılmasını amaçlar.",
 "Sol: ordu hazır olmadan taarruz edilmemeli · Sağ: taarruz geciktikçe düşman güçlenir.",
 "Cevap A.",
 {"B": "Yalnız sağdakinin görüşü.", "C": "Yalnız soldakinin görüşü.", "D": "İki görüşte de yok."},
 kalip="görselli", beceri="görüş değerlendirme",
 gorsel=meclis("Ordu tam hazır olmadan taarruz edilmemeli.", "Taarruz geciktikçe düşman güçleniyor.", fs=34), baz="ITA835_meclis"))

# 12 · Tip3c · bağlam · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir müze rehberi, ziyaretçilere bir tepenin üzerinde şunları anlatmıştır: “Bir ağustos sabahı Başkomutan, taarruzu buradan kendi gözleriyle izledi. "
 "Ordu yaklaşık iki hafta sonra denize ulaştı.”\n\n"
 "<b>Rehberin anlattıklarına göre ziyaret edilen yer ve bu yerin Mustafa Kemal'in rolü açısından anlamı aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["Kocatepe · Büyük Taarruz'u cepheden bizzat yönetmesi", "Duatepe · Sakarya'da alan savunmasını uygulatması",
  "Mudanya · Ateşkes görüşmelerini yürütmesi", "Polatlı · Ordunun geri çekilmesine karar vermesi"], "A",
 "Büyük Taarruz 26 Ağustos 1922 sabahı Kocatepe'den yönetilmiş; ordu 9 Eylül'de İzmir'e girmiştir.",
 "İpuçları: ağustos sabahı · taarruz · iki hafta sonra deniz (İzmir).",
 "Cevap A.",
 {"B": "Nitelik hatası: Duatepe savunma savaşının yapıldığı yerdir; rehber taarruzdan söz eder.", "C": "Yer hatası: Mudanya kıyıdadır ve ateşkesle ilgilidir.",
  "D": "Nitelik hatası: Polatlı, Sakarya savunmasıyla ilgilidir."},
 kalip="bağlam", beceri="bağlamdan çıkarım", baglam=True, uzun=True))

# 13 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “Mustafa Kemal, Sakarya Meydan Muharebesi'nden önce savaşın yükünü milletle paylaşmayı amaçlamıştır.”\n\n"
 "<b>Aşağıdakilerden hangisi bu sonucu destekleyen en güçlü kanıttır?</b>",
 ["Başkomutan olarak Tekâlif-i Millîye Emirleri'ni yayımlaması", "Ordunun Sakarya'nın doğusuna çekilmesine karar vermesi",
  "Savaşta alan savunmasını uygulatması", "Savaştan sonra Mareşal rütbesi alması"], "A",
 "Tekâlif-i Millîye Emirleri ile halktan ordu için malzeme toplanmış; halk savaşın yüküne ortak edilmiştir.",
 "Sonucun anahtarı 'milletle paylaşmak'tır.",
 "Cevap A.",
 {"B": "İlgisiz: Askerî bir karardır.", "C": "İlgisiz: Savaş taktiğidir.", "D": "İlgisiz: Zafer sonrası bir ödüldür."},
 kalip="", beceri="kanıt değerlendirme"))

# 14 · S1 · belge · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıda 30 Ağustos 1922 akşamı cepheden Ankara'ya gönderildiği varsayılan temsilî bir telgraf verilmiştir.\n\n<b>Bu telgrafa göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Başkomutan Meydan Muharebesi kazanılmıştır.", "Sakarya Meydan Muharebesi başlamıştır.",
  "Mudanya Ateşkesi imzalanmıştır.", "Türk ordusu geri çekilmektedir."], "A",
 "30 Ağustos 1922'de Dumlupınar'da Başkomutan Meydan Muharebesi kazanılmıştır.",
 "Telgraf: 'Düşman ordusunun büyük kısmı çevrildi ve yenildi; takip sürüyor.'",
 "Cevap A.",
 {"B": "Kronoloji: Sakarya 1921'dedir.", "C": "Kronoloji: Mudanya Ekim 1922'dedir.", "D": "Belgeyle çelişir: Takip sürmektedir."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("resmi", ["Telgraf · 30 Ağustos 1922", "Dumlupınar çevresinde düşman ordusunun büyük kısmı çevrilmiş ve yenilmiştir. "
                         "Ordularımız kaçan düşmanı takip etmektedir. — Başkomutan"], fs=36), baz="belge"))

# 15 · S2 · analoji · orta
S.append(Q("S2", "orta", "metin",
 "Bir kale, tek bir dış duvar yerine iç içe birçok savunma noktasıyla korunmaktadır. Dış duvar yıkılsa bile içerideki noktalar direnmeyi sürdürür; "
 "düşman her adımda yeniden durdurulur.\n\n<b>Bu durum, Mustafa Kemal'in uyguladığı hangi anlayışla en çok benzerlik gösterir?</b>",
 ["Sakarya'daki alan (satıh) savunması", "Büyük Taarruz'daki gizlilik", "Tekâlif-i Millîye ile malzeme toplanması", "Mudanya'daki ateşkes"], "A",
 "Satıh savunmasında bir hat düşse de birlikler durabildikleri ilk noktada savunmayı sürdürür.",
 "Dış duvar ↔ savunma hattı · iç noktalar ↔ yeni savunma noktaları.",
 "Cevap A.",
 {"B": "Benzerlik yok: Gizlilik baskın içindir.", "C": "Benzerlik yok: Cephe gerisi hazırlığıdır.", "D": "Benzerlik yok: Savaşın bitişidir."},
 kalip="", beceri="analoji"))

set_yaz(K, 5, S)
