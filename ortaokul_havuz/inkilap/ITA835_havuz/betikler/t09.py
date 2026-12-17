from o835 import *
S = []

# 1 · H1 · harita · zor
S.append(Q("H1", "zor", "şema",
 "Yukarıdaki haritada Başkomutan Meydan Muharebesi'nden sonra Türk birliklerinin ilerleyiş yönleri oklarla gösterilmiştir.\n\n"
 "<b>Haritaya göre Türk ordusunun ilerleyiş yönleri ve bu ilerleyişin gösterdiği amaç aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["Doğuya ve güneye · Ankara'yı savunmak", "Yalnızca kuzeye · İstanbul'u kurtarmak",
  "Batıya ve kuzeybatıya · Düşmanı toparlanmadan Anadolu'dan çıkarmak", "Batıya ve kuzeybatıya · Ateşkes için zaman kazanmak"], "C",
 "Muharebeden sonra Türk ordusu bir kolla İzmir'e (batı), bir kolla Bursa'ya (kuzeybatı) ilerlemiş; düşman toparlanamadan Anadolu'dan çıkarılmıştır.",
 "Oklar Dumlupınar'dan İzmir'e ve Bursa'ya uzanır.",
 "Cevap C.",
 {"A": "Yön hatası: Oklar batıya yönelir; savunma Sakarya'ya aittir.", "B": "Yön ve amaç hatası: Haritada İstanbul'a giden ok yoktur.",
  "D": "Amaç hatası: Ordu durmadan ilerlemiştir; ateşkesi İtilaf devletleri istemiştir."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita((26.0, 37.4, 33.8, 41.0), [],
               oklar=[([S_["Dumlupınar"], (28.8, 38.6), (27.5, 38.45)], ANA, False), ([S_["Dumlupınar"], (29.9, 39.6), (29.3, 40.05)], ANA, False)],
               noktalar=[S_["İzmir"], S_["Bursa"], S_["Dumlupınar"], S_["Ankara"]], yazilar=[("Dumlupınar", (30.0, 38.95), 30), ("Ankara", (33.25, 40.15), 30), ("İzmir", (27.15, 38.2), 30), ("Bursa", (29.06, 40.4), 30), ("Ege D.", (26.4, 38.9), 30)]), baz="harita:bati"))

# 2 · K1 · öncüllü · kolay
S.append(Q("K1", "kolay", "metin",
 "Büyük Taarruz'dan önce Mustafa Kemal, Akşehir'deki Batı Cephesi karargâhında cephe ve ordu komutanlarıyla toplantılar yaptı. "
 "Taarruz planını komutanlarla birlikte inceledi ve onların görüşlerini aldı.\n\n"
 "Bu bilgilere göre,\nI. Taarruz kararı komutanlarla birlikte değerlendirilmiştir.\nII. Plan hazırlanırken danışmaya önem verilmiştir.\n"
 "III. Taarruz kararı TBMM'nin açık oturumunda alınmıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız II", "I ve II", "II ve III"], "C",
 "Mustafa Kemal taarruz planını komutanlarıyla birlikte hazırlamış ve gizliliğe önem vermiştir.",
 "I ve II: 'komutanlarla birlikte inceledi, görüşlerini aldı'. III: Toplantı cephe karargâhındadır.",
 "I ve II. Cevap C.",
 {"A": "Eksik çıkarım: Danışma da açıktır.", "B": "Eksik çıkarım: Kararın birlikte değerlendirildiği de açıktır.",
  "D": "Çelişen yargı: Karar cephe karargâhında değerlendirilmiştir."},
 kalip="öncüllü", kok_tipi="öncüllü", sira_sabit=True))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde Ekim 1922'de Mudanya'da yapılan ateşkes görüşmeleri temsilî olarak canlandırılmıştır.\n\n"
 "<b>Bu görüşmelerin yapılmasını sağlayan askerî başarı ve bu başarıda Mustafa Kemal'in rolü aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["Büyük Taarruz · Taarruzu planlayıp cepheden yönetmesi", "Sakarya · Alan savunmasını uygulatması",
  "Kütahya-Eskişehir · Ordunun çekilmesine karar vermesi", "Büyük Taarruz · Mudanya'da Türk heyetine başkanlık etmesi"], "A",
 "Büyük Taarruz'un kazanılması üzerine İtilaf devletleri ateşkes istemiştir; taarruzu Mustafa Kemal planlayıp yönetmiştir.",
 "Görsel: ateşkes masası, Ekim 1922.",
 "Cevap A.",
 {"B": "Kronoloji: Sakarya'dan sonra ateşkes yapılmamıştır.", "C": "Kronoloji: Kütahya-Eskişehir bir yenilgidir.",
  "D": "Kişi hatası: Türk heyetine İsmet Paşa başkanlık etmiştir."},
 kalip="görselli", beceri="görsel yorumlama", uzun=True,
 gorsel=masa("Mudanya, Ekim 1922"), baz="ITA835_masa"))

# 4 · K3 · olumsuz · orta · uzun
S.append(Q("K3", "orta", "metin",
 "Sakarya zaferinden Büyük Taarruz'a kadar geçen yaklaşık bir yıllık dönem, Mustafa Kemal'in yönetiminde taarruz hazırlıklarıyla geçmiştir.\n\n"
 "<b>Aşağıdakilerden hangisi bu hazırlık döneminde yapılanlardan biri değildir?</b>",
 ["Ordunun eksik silah, cephane ve hayvanlarının tamamlanması", "Taarruz planının komutanlarla birlikte hazırlanması",
  "Birliklerin yerlerinin düşmana sezdirilmeden değiştirilmesi", "Ordunun Sakarya Nehri'nin doğusuna çekilmesi"], "D",
 "Sakarya'nın doğusuna çekilme Temmuz 1921'de, Sakarya'dan önce yapılmıştır.",
 "A, B, C 1921 sonu - 1922 yazı arasındaki hazırlıklardır.",
 "Cevap D.",
 {"A": "Hazırlıktır: Ordu güçlendirilmiştir.", "B": "Hazırlıktır: Plan birlikte hazırlanmıştır.", "C": "Hazırlıktır: Gizlilik sağlanmıştır."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · daire grafik · orta
S.append(Q("K4", "orta", "grafik",
 "8/A sınıfı öğrencileri, 30 Ağustos panosu için birer konu seçmiştir. Yukarıdaki grafikte konuların seçilme oranları verilmiştir.\n\n"
 "<b>Grafiğe göre öğrencilerin yüzde kaçı Mustafa Kemal'in Büyük Taarruz'daki kendi rolüyle ilgili bir konu seçmiştir?</b>",
 ["40", "60", "65", "85"], "C",
 "Taarruzu Kocatepe'den yönetmesi ve hazırlıkları gizli yürütmesi Mustafa Kemal'in rolüdür; cephane taşıyan halk ve Mudanya'daki heyet onun rolü değildir.",
 "%40 (Kocatepe'den yönetim) + %25 (gizli hazırlık) = %65.",
 "%65. Cevap C.",
 {"A": "Eksik toplama: Yalnız en büyük dilim alınmış.", "B": "Hesap hatası: Dilimler yanlış toplanmış.",
  "D": "Fazla toplama: Halkın katkısı da Mustafa Kemal'in rolü sayılmış."},
 kalip="grafikli", beceri="grafik okuma",
 gorsel=daire(["Taarruzu Kocatepe'den\nyönetmesi", "Hazırlıkları gizli\nyürütmesi", "Halkın cephane\ntaşıması", "Mudanya\ngörüşmeleri"], [40, 25, 20, 15],
              baslik="Pano konularının seçilme oranı (%)"), baz="grafik"))

# 6 · K6 · eşleştirme · orta
S.append(Q("K6", "orta", "şema",
 "Yukarıda solda Mustafa Kemal'in bazı liderlik özellikleri, sağda ise Sakarya ve Büyük Taarruz sürecinden örnekler verilmiştir. Sağdaki örneklerden biri açıkta kalacaktır.\n\n"
 "<b>Eşleştirme aşağıdakilerin hangisinde doğru yapılmıştır?</b>",
 ["1-a, 2-b, 3-c", "1-c, 2-a, 3-b", "1-b, 2-a, 3-d", "1-c, 2-d, 3-b"], "B",
 "Çekilme kararı ileri görüşlülük · yaralıyken cephede kalma kararlılık · bir yıl bekleyip hazırlanma sabır ve planlılıktır.",
 "1 → c · 2 → a · 3 → b · d (Kars Antlaşması) Mustafa Kemal'in kişisel bir davranışı değildir.",
 "1-c, 2-a, 3-b. Cevap B.",
 {"A": "Eşleştirme hatası: Yaralıyken cephede kalmak ileri görüşlülük değil kararlılıktır.", "C": "Eşleştirme hatası: Kars Antlaşması bir liderlik örneği olarak verilmemiştir.",
  "D": "Eşleştirme hatası: Kararlılık, antlaşmayla eşleştirilmiştir."},
 kalip="görselli", beceri="ilişkilendirme", sira_sabit=True,
 gorsel=eslestir(["İleri görüşlülük", "Kararlılık", "Sabır ve planlılık"],
                 ["Yaralanmasına rağmen cepheden ayrılmaması", "Taarruz için ordunun hazır olmasını beklemesi",
                  "Sakarya'nın doğusuna çekilme kararı", "Kars Antlaşması'nın imzalanması"], fs=32), baz="eslestir"))

# 7 · K7 · sıralama · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in aldığı görev, unvan ve verdiği emirler karışık olarak verilmiştir.\n\n<b>Bunların zaman sırası aşağıdakilerden hangisidir?</b>",
 ["IV - II - I - III", "II - IV - I - III", "IV - I - II - III", "IV - II - III - I"], "A",
 "Başkomutanlık (5 Ağustos 1921) → Sakarya'da alan savunması emri (Ağustos-Eylül 1921) → Gazi unvanı (19 Eylül 1921) → Akdeniz emri (1 Eylül 1922).",
 "IV → II → I → III.",
 "IV - II - I - III. Cevap A.",
 {"B": "Kronoloji: Alan savunması emri Başkomutan olarak verilmiştir.", "C": "Kronoloji: Gazi unvanı Sakarya'dan sonradır.",
  "D": "Kronoloji: Akdeniz emri 1922'dedir."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=kartlar(["Gazi unvanını aldı.", "“Hat savunması yoktur, alan savunması vardır.” dedi.", "“Ordular! İlk hedefiniz Akdeniz'dir.” emrini verdi.", "Başkomutan oldu."], fs=36), baz="kartlar"))

# 8 · K8 · boşluk · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in ordunun Sakarya'nın doğusuna çekilmesi kararının sonuçları verilmiş, bir sonuç soru işaretiyle gösterilmiştir.\n\n"
 "<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Ordu dağılmaktan kurtuldu.", "İzmir kurtarıldı.", "Mudanya Ateşkesi imzalandı.", "TBMM açıldı."], "A",
 "Çekilme kararı zaman kazandırmış, düşmanın ikmal hatlarını uzatmış ve ordunun dağılmasını önlemiştir.",
 "Diğer dallar: zaman kazanıldı · düşmanın ikmal hatları uzadı.",
 "Cevap A.",
 {"B": "Kronoloji: 1922'dedir.", "C": "Kronoloji: Ekim 1922'dedir.", "D": "Kronoloji: 1920'dedir."},
 kalip="görselli", beceri="neden-sonuç",
 gorsel=dallan("Sakarya'nın doğusuna çekilme kararı", ["Zaman kazanıldı.", "Düşmanın ikmal hatları uzadı.", "?"], fs=40), baz="dallan"))

# 9 · K9 · D/Y notlar · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki not kâğıdında Mustafa Kemal'e verilen görev, rütbe ve unvanlarla ilgili ifadeler yer almaktadır.\n\n"
 "<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - D - Y", "Y - Y - D - Y", "D - Y - Y - Y", "D - Y - D - Y"], "D",
 "Mareşal rütbesini TBMM verdi; Gazi unvanı Sakarya'dan sonra verildi; Başkomutanlık Meclis kararıyla verildi; Başkomutanlık ilk olarak üç ay süreyle verildi.",
 "I D · II Y · III D · IV Y.",
 "D - Y - D - Y. Cevap D.",
 {"A": "Kronoloji: Gazi unvanı Büyük Taarruz'dan önce verilmiştir.", "B": "Hatalı değerlendirme: Mareşal rütbesini TBMM vermiştir.",
  "C": "Hatalı değerlendirme: Başkomutanlık Meclis kararıyla verilmiştir."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=notlar("Görev, rütbe ve unvanlar", ["Mareşal rütbesi TBMM tarafından verildi.", "Gazi unvanı Büyük Taarruz'dan sonra verildi.",
                                           "Başkomutanlık görevi Meclis kararıyla verildi.", "Başkomutanlık ilk olarak süresiz verildi."]), baz="notlar"))

# 10 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["4", "6", "7", "8"], "D",
 "Sakarya cepheden yönetilmiştir (kök Y); Sakarya'dan sonra Cumhurbaşkanlığı verilmemiştir (Y); Büyük Taarruz Sakarya'dan sonradır (Y).",
 "Kök Y → sağ kutu 'Cumhurbaşkanlığı' Y → d kutusu 'Büyük Taarruz Sakarya'dan önce' Y → 8.",
 "8 numaralı çıkış. Cevap D.",
 {"A": "Hatalı başlangıç: Sakarya'nın Ankara'dan yönetildiği doğru sanılmış.", "B": "Hatalı değerlendirme: Cumhurbaşkanlığının verildiği doğru sanılmış.",
  "C": "Hatalı değerlendirme: Büyük Taarruz'un Sakarya'dan önce yapıldığı doğru sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Mustafa Kemal Sakarya'yı Ankara'dan yönetmiştir.",
             ["Savaş 22 gün 22 gece sürmüştür.", "Sakarya'dan sonra Cumhurbaşkanlığı verilmiştir."],
             ["Alan savunması uygulanmıştır.", "Savaş 1922'de yapılmıştır.",
              "Mareşal rütbesi verilmiştir.", "Büyük Taarruz Sakarya'dan önce yapılmıştır."]), baz="agac"))

# 11 · K13 · görüş/olgu · kolay
S.append(Q("K13", "kolay", "resim",
 "Yukarıdaki görselde üç öğrencinin Büyük Taarruz ile ilgili ifadeleri verilmiştir.\n\n"
 "<b>Hangi öğrencinin ifadesi bir olgu değil, kişisel görüş (yorum) bildirmektedir?</b>",
 ["Defne", "Emre", "Zeynep", "Defne ve Zeynep"], "B",
 "Olgular kanıtlanabilir bilgilerdir; 'en parlak başarı' gibi değerlendirmeler yorumdur.",
 "Defne: tarih (olgu) · Emre: 'en parlak' (yorum) · Zeynep: tarih ve yer (olgu).",
 "Emre. Cevap B.",
 {"A": "Olgudur: Taarruzun başlangıç tarihi kanıtlanabilir.", "C": "Olgudur: İzmir'e giriş tarihi kanıtlanabilir.",
  "D": "İkisi de olgudur."},
 kalip="görselli", beceri="olgu-görüş", sira_sabit=True,
 gorsel=ogrenciler(["defne", "emre", "zeynep"], ["Büyük Taarruz 26 Ağustos 1922'de başladı.", "Büyük Taarruz, en parlak askerî başarımızdır.",
                                                 "Türk ordusu 9 Eylül 1922'de İzmir'e girdi."], fs=36), baz="ogrenciler"))

# 12 · Tip3c · bağlam · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir gazetenin 30 Ağustos sayısında “Bugün Sakarya Meydan Muharebesi'nin kazanılışının yıl dönümünü kutluyoruz.” cümlesi yer almıştır. "
 "Bir okur, gazeteye bu cümlenin hatalı olduğunu belirten bir mektup yazmak istemektedir.\n\n"
 "<b>Okurun mektubunda kullanması gereken bilgi aşağıdakilerden hangisidir?</b>",
 ["30 Ağustos, Mustafa Kemal'in yönettiği Başkomutan Meydan Muharebesi'nin kazanıldığı gündür.", "30 Ağustos, Sakarya Meydan Muharebesi'nin başladığı gündür.",
  "30 Ağustos, Mudanya Ateşkesi'nin imzalandığı gündür.", "30 Ağustos, Mustafa Kemal'e Gazi unvanının verildiği gündür."], "A",
 "30 Ağustos 1922'de Dumlupınar'da Başkomutan Meydan Muharebesi kazanılmıştır; Sakarya 13 Eylül 1921'de sona ermiştir.",
 "İki savaşın da ağustos sonunda başlaması karışıklığa yol açabilir.",
 "Cevap A.",
 {"B": "Tarih hatası: Sakarya 23 Ağustos 1921'de başlamıştır.", "C": "Tarih hatası: Mudanya 11 Ekim 1922'dedir.",
  "D": "Tarih hatası: Gazi unvanı 19 Eylül 1921'de verilmiştir."},
 kalip="bağlam", beceri="bağlamdan çıkarım", baglam=True, uzun=True))

# 13 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “TBMM, Sakarya zaferinden sonra da Mustafa Kemal'in Başkomutanlığına güvenmeye devam etmiştir.”\n\n"
 "<b>Aşağıdakilerden hangisi bu sonucu destekleyen en güçlü kanıttır?</b>",
 ["Başkomutanlık yetkisinin Sakarya'dan sonra Meclis tarafından uzatılması", "Başkomutanlık Kanunu'nun 5 Ağustos 1921'de çıkarılması",
  "Sakarya'nın 22 gün 22 gece sürmesi", "Kars Antlaşması'nın imzalanması"], "A",
 "Üç ay süreyle verilen Başkomutanlık yetkisi Sakarya'dan sonra Meclis tarafından uzatılmıştır.",
 "Sonuç 'Sakarya'dan sonra' ve 'Meclisin güveni' içerir; kanıt ikisini de karşılamalıdır.",
 "Cevap A.",
 {"B": "Zaman ölçütüne uymaz: Sakarya'dan öncedir.", "C": "İlgisiz: Savaşın süresidir.", "D": "İlgisiz: Diplomatik bir gelişmedir."},
 kalip="", beceri="kanıt değerlendirme", uzun=True))

# 14 · S2 · analoji · orta
S.append(Q("S2", "orta", "metin",
 "Bir futbol takımı, önemli bir maç öncesinde antrenmanlarını kapalı yapar ve oyun planını basına açıklamaz. Maçta rakip, beklemediği bir taktikle karşılaşır.\n\n"
 "<b>Bu durum, Mustafa Kemal'in hangi uygulamasıyla en çok benzerlik gösterir?</b>",
 ["Büyük Taarruz hazırlıklarını gizli tutması", "Sakarya'da alan savunmasını uygulatması",
  "Başkomutanlık yetkisini üç ay süreyle alması", "Ordunun Sakarya'nın doğusuna çekilmesine karar vermesi"], "A",
 "Büyük Taarruz hazırlıkları gizli tutulmuş, düşman baskına uğramıştır.",
 "Kapalı antrenman ↔ gizli hazırlık · beklenmedik taktik ↔ baskın.",
 "Cevap A.",
 {"B": "Benzerlik yok: Savunma anlayışıdır.", "C": "Benzerlik yok: Yönetimle ilgilidir.", "D": "Yüzeysel benzerlik: Çekilme gizli bir hazırlık değildir."},
 kalip="", beceri="analoji"))

# 15 · S3 · kodlama · zor
S.append(Q("S3", "zor", "şema",
 "Yukarıdaki tabloda her ifadenin yanında bir puan verilmiştir. Bir öğrenci yalnızca doğru ifadelerin puanlarını toplayacaktır.\n\n"
 "<b>Bütün ifadeleri doğru değerlendiren öğrencinin bulacağı toplam puan kaçtır?</b>",
 ["7", "10", "14", "17"], "C",
 "Büyük Taarruz Kocatepe'den yönetildi (D, 2) · Sakarya 1921'de yapıldı, ifade yanlış (3) · İzmir 9 Eylül'de kurtarıldı (D, 5) · Gazi unvanı Sakarya'dan sonra verildi (D, 7).",
 "2 + 5 + 7 = 14.",
 "14. Cevap C.",
 {"A": "Eksik toplama: Yalnız 7 puanlık ifade doğru sayılmış.", "B": "Hatalı değerlendirme: 2 puanlık ifade yanlış, 3 puanlık ifade doğru sanılmış (3 + 7).",
  "D": "Fazla toplama: Bütün ifadeler doğru sayılmış."},
 kalip="görselli", beceri="kodlama", sira_sabit=True,
 gorsel=tablo(["İfade", "Puan"], [["Büyük Taarruz Kocatepe'den yönetildi.", "2"], ["Sakarya Meydan Muharebesi 1922'de yapıldı.", "3"],
                                  ["Türk ordusu 9 Eylül'de İzmir'e girdi.", "5"], ["Gazi unvanı Sakarya'dan sonra verildi.", "7"]], fs=40), baz="tablo"))

set_yaz(K, 9, S)
