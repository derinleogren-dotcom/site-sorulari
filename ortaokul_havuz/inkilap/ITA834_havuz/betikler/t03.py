from o834 import *
S = []

# 1 · H1 · harita · orta
S.append(Q("H1", "orta", "şema",
 "Yukarıdaki haritada Temmuz 1921'de Kütahya-Eskişehir Savaşları'ndan sonra Yunan ordusunun ilerleme yönü oklarla gösterilmiştir.\n\n"
 "<b>Haritadaki gelişmenin ortaya çıkardığı tehlike ve bu tehlikeye karşı Ağustos 1921'de alınan önlem aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["Tehlike: TBMM'nin bulunduğu Ankara'nın tehdit altına girmesi · Önlem: Tekâlif-i Millîye Emirleri",
  "Tehlike: İstanbul'un işgal edilmesi · Önlem: TBMM'nin açılması",
  "Tehlike: Doğu sınırının tehdit altına girmesi · Önlem: Gümrü Antlaşması",
  "Tehlike: İzmir'in işgal edilmesi · Önlem: Kuvayımilliye birliklerinin kurulması"], "A",
 "Yunan ordusu Eskişehir ve Kütahya'dan sonra Ankara'ya yönelmişti; ordunun ihtiyaçları için Tekâlif-i Millîye Emirleri yayımlandı.",
 "Okların ucu Ankara yönündedir · tarih Temmuz-Ağustos 1921.",
 "Cevap A.",
 {"B": "Kronoloji: İstanbul'un işgali ve TBMM'nin açılışı 1920'dedir.", "C": "Yer ve zaman hatası: Haritada doğu cephesi yoktur; Gümrü 1920'dedir.",
  "D": "Kronoloji: İzmir'in işgali ve Kuvayımilliye 1919'dadır."},
 kalip="görselli", beceri="harita okuma", uzun=True,
 gorsel=harita(YAKIN, [], noktalar=[S_["Ankara"], S_["Eskişehir"], S_["Kütahya"]], oklar=[([S_["Kütahya"], (31.4, 39.55), (32.0, 39.65)], "#9b1b30", False), ([S_["Eskişehir"], (31.4, 39.75), (32.0, 39.75)], "#9b1b30", False)],
                       yazilar=[("Ankara", (S_["Ankara"][0], S_["Ankara"][1] + 0.25), 36), ("Eskişehir", (S_["Eskişehir"][0], S_["Eskişehir"][1] + 0.22), 32),
                                ("Kütahya", (S_["Kütahya"][0], S_["Kütahya"][1] - 0.25), 32)]), baz="harita:yakin"))

# 2 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "Tekâlif-i Millîye Emirleri ile demirci, marangoz, dökümcü gibi ustaların ve atölyelerin ordu için çalışması istendi.\n\n"
 "Bu uygulamaya bakılarak,\nI. Ordunun ihtiyaçları yalnızca hazır mallarla değil, üretimle de karşılanmak istenmiştir.\nII. Ustaların emeği de mücadelenin bir parçası sayılmıştır.\n"
 "III. Ülkede ordunun bütün ihtiyacını karşılayan gelişmiş bir sanayi vardır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B",
 "Ustaların ve atölyelerin orduya çalışması, eksiklerin üretimle giderilmesini ve emeğin mücadeleye katılmasını gösterir.",
 "I: Atölyelerde üretim. II: Ustalardan emek istenmesi. III: Gelişmiş sanayi olsaydı ustalara bu şekilde başvurulmazdı.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: Ustaların emeği de mücadeleye katılmıştır.", "C": "Ters yargı: Sanayi yetersiz olduğu için ustalara başvurulmuştur.",
  "D": "Ters yargı: III yanlıştır; I seçilmemiştir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde Ağustos 1921'de atölyesinde çalışan bir usta temsilî olarak canlandırılmıştır.\n\n"
 "<b>Tekâlif-i Millîye Emirleri doğrultusunda bu ustanın orduya yapabileceği katkı aşağıdakilerden hangisidir?</b>",
 ["Ordunun hayvanları için nal ve mıh yapması", "Askerlere okuma yazma öğretmesi",
  "Komisyon başkanı olarak emirleri yayımlaması", "Yabancı devletlerle silah anlaşması yapması"], "A",
 "Emirlerle demirci gibi ustaların ordu için çalışması istenmiştir.",
 "Görsel: ocak, örs, önlüklü usta → demirci.",
 "Cevap A.",
 {"B": "İlgisiz: Bu bir demircinin işi değildir.", "C": "Hatalı bilgi: Emirleri Başkomutan Mustafa Kemal yayımlamıştır.",
  "D": "İlgisiz: Bu bir devlet görevidir; ustanın katkısı emeğiyle olmuştur."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=demirci("Ağustos 1921"), baz="ITA834_demirci"))

# 4 · K3 · olumsuz · zor · uzun şıklı
S.append(Q("K3", "zor", "metin",
 "Tekâlif-i Millîye Emirleri ile köylüden tüccara, kadınlardan ustalara kadar halkın her kesimi ordunun ihtiyaçlarını karşılamak için seferber olmuştur.\n\n"
 "<b>Bu bilgiye dayanarak Tekâlif-i Millîye Emirleri ile ilgili aşağıdaki yargılardan hangisine ulaşılamaz?</b>",
 ["Millî Mücadele'nin bütün toplumun katılımıyla yürütüldüğüne", "Ordu ile halk arasındaki dayanışmanın güçlendiğine",
  "Halkın kendi imkânlarını ortak amaç için kullandığına", "Emirlerin yayımlanmasıyla Kurtuluş Savaşı'nın hemen sona erdiğine"], "D",
 "Emirlerden sonra Sakarya Meydan Muharebesi ve 1922'de Büyük Taarruz yapılmıştır; savaş hemen bitmemiştir.",
 "A, B, C halkın seferberliğinden çıkarılabilir. D bilgide yoktur ve yanlıştır.",
 "D. Cevap D.",
 {"A": "Ulaşılır: Her kesimin katılımı vurgulanmıştır.", "B": "Ulaşılır: Halk ordunun ihtiyaçları için seferber olmuştur.",
  "C": "Ulaşılır: Halk elindekini ortak amaç için vermiştir."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · grafik hesaplama · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki daire grafiğinde, Tekâlif-i Millîye Emirleri uygulandıktan sonra bir köyün buğdayının nasıl paylaşıldığı gösterilmiştir. Köyde kalan buğday 1200 kilogramdır.\n\n"
 "<b>Buna göre bu köyden orduya kaç kilogram buğday verilmiştir?</b>",
 ["480", "800", "1200", "2000"], "B",
 "Emirlere göre erzakın %40'ı orduya verilmiş, %60'ı halkta kalmıştır.",
 "%60 = 1200 kg → %10 = 200 kg → %40 = 800 kg.",
 "800 kg. Cevap B.",
 {"A": "Hesap hatası: Köyde kalan miktarın %40'ı alınmış.", "C": "Yanlış okuma: Köyde kalan miktar verilmiş.",
  "D": "Yanlış okuma: Köyün toplam buğdayı verilmiş."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=daire(["Orduya verilen", "Köyde kalan"], [40, 60], baslik="Bir köyün buğdayının paylaşımı (Ağustos 1921)"), baz="grafik"))

# 6 · K5 · çok sütunlu · orta
S.append(Q("K5", "orta", "metin",
 "Tekâlif-i Millîye Emirleri'ndeki her hüküm, ordunun bir eksiğini gidermeye ya da kaynakların boşa gitmesini önlemeye yönelikti.\n\n"
 "<b>Aşağıdakilerin hangisinde Tekâlif-i Millîye'ye ait bir uygulama ile bu uygulamanın amacı doğru eşleştirilmiştir?</b>",
 ["Uygulama: Halkın elindeki silahların toplanması · Amaç: Halkın ticaretini artırmak",
  "Uygulama: Sahipsiz mallara el konulması · Amaç: Hiçbir kaynağın kullanılmadan kalmaması",
  "Uygulama: Taşıtların askerî taşıma yapması · Amaç: Köylerde okul açmak",
  "Uygulama: Her evden çorap ve çarık istenmesi · Amaç: Ordunun cephane eksiğini gidermek"], "B",
 "Sahibi olmayan mallara el konularak bütün kaynaklar ordunun hizmetine verilmiştir.",
 "Silah → ordunun silah eksiği · taşıtlar → ulaşım · çorap, çarık → giyim · sahipsiz mal → kaynakların değerlendirilmesi.",
 "Cevap B.",
 {"A": "Yanlış amaç: Silahlar ordunun silah ihtiyacı için toplanmıştır.", "C": "Yanlış amaç: Taşıtlar ordunun ulaşım ihtiyacı için kullanılmıştır.",
  "D": "Yanlış amaç: Çorap ve çarık giyim ihtiyacına yöneliktir."},
 kalip="", beceri="ilişkilendirme", uzun=True))

# 7 · K7 · sıralama · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki kartlarda 1921 yazındaki bazı gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin kronolojik sıralanışı aşağıdakilerden hangisidir?</b>",
 ["I - III - II - IV", "III - II - I - IV", "III - I - II - IV", "III - I - IV - II"], "C",
 "Ordu Temmuz'da Sakarya'nın doğusuna çekildi; 5 Ağustos'ta Mustafa Kemal Başkomutan oldu; ardından halktan malzeme toplandı; Sakarya'da Yunan ordusu durduruldu.",
 "III → I → II → IV.",
 "Cevap C.",
 {"A": "Kronoloji: Başkomutanlık geri çekilmeden sonradır.", "B": "Kronoloji: Malzeme toplanması Başkomutanlık yetkisiyle çıkan emirlere dayanır.",
  "D": "Kronoloji: Malzeme Sakarya'dan önce toplanmıştır."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=kartlar(["Mustafa Kemal Başkomutan oldu.", "Halktan ordu için malzeme toplandı.",
                 "Ordu Sakarya'nın doğusuna çekildi.", "Sakarya'da Yunan ordusu durduruldu."], fs=40), baz="kartlar"))

# 8 · K8 · akış boşluk · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki şemada Ağustos 1921'deki bazı durumlar ve bu durumların sonucunda alınan bir karar verilmiş, karar soru işaretiyle gösterilmiştir.\n\n"
 "<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Tekâlif-i Millîye Emirleri", "Maarif Kongresi", "Saltanatın kaldırılması", "Lozan Antlaşması"], "A",
 "Ordunun eksikleri, hükûmetin kaynak yetersizliği ve yaklaşan Yunan saldırısı Tekâlif-i Millîye Emirleri'nin nedenleridir.",
 "Nedenler → sonuç: halktan destek.",
 "Cevap A.",
 {"B": "Konu farkı: Maarif Kongresi eğitimle ilgilidir.", "C": "Kronoloji/konu: Saltanat 1922'de kaldırılmıştır.",
  "D": "Kronoloji/konu: Lozan 1923'te imzalanmış bir barış antlaşmasıdır."},
 kalip="görselli", beceri="neden-sonuç",
 gorsel=akis(["Ordunun eksikleri", "Hükûmetin parası yetersiz", "Yunan saldırısı yakın"], "?", fs=42), baz="akis"))

# 9 · K9 · D/Y metin · kolay
S.append(Q("K9", "kolay", "metin",
 "I. Tekâlif-i Millîye Emirleri Ağustos 1921'de yayımlandı.\nII. Halkın taşıtları her hafta 100 km askerî taşıma yaptı.\n"
 "III. Sahibi olmayan mallara el konuldu.\nIV. Emirler yalnızca Ankara'da uygulandı.\n\n"
 "<b>Yukarıdaki ifadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - D - Y", "D - Y - D - Y", "D - Y - Y - Y", "Y - Y - D - D"], "B",
 "Taşıtlar ayda bir kez 100 km taşıma yapmıştır; emirler bütün ilçelerde uygulanmıştır.",
 "I D · II Y (ayda bir) · III D · IV Y (her ilçede komisyon).",
 "D - Y - D - Y. Cevap B.",
 {"A": "Hatalı değerlendirme: Taşıma ayda bir kez yapılmıştır.", "C": "Hatalı değerlendirme: Sahipsiz mallara el konulmuştur.",
  "D": "Hatalı değerlendirme: Emirler bütün ilçelerde uygulanmıştır."},
 kalip="", beceri="doğru-yanlış", sira_sabit=True))

# 10 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["2", "5", "6", "7"], "C",
 "Emirler Sakarya'dan önce yayımlandı; her ilçede komisyon kuruldu; malların tamamına değil belirli bir kısmına el konuldu.",
 "Kök Y → sağ kutu 'her ilçede komisyon' D → c kutusu 'malların tamamına el konuldu' Y → 6.",
 "6 numaralı çıkış. Cevap C.",
 {"A": "Hatalı başlangıç: Emirlerin Sakarya'dan sonra yayımlandığı doğru sanılmış.",
  "B": "Hatalı değerlendirme: Malların tamamına el konulduğu doğru sanılmış.",
  "D": "Hatalı değerlendirme: Komisyonların her ilçede kurulduğu yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Emirler Sakarya Meydan Muharebesi'nden sonra yayımlanmıştır.",
             ["Emirler 1919'da yayımlanmıştır.", "Emirlerle her ilçede komisyon kurulmuştur."],
             ["Halk silahlarını tutmuştur.", "Ordu Sakarya'da yenilmiştir.",
              "Malların tamamına el konulmuştur.", "Ustalar ordu için çalışmıştır."]), baz="agac"))

# 11 · K13 · görüş · kolay
S.append(Q("K13", "kolay", "şema",
 "Yukarıdaki balonlarda üç öğrencinin Millî Mücadele'de kadınların katkısıyla ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Ali ve Zeynep", "Yalnız Ali", "Zeynep ve Defne", "Ali, Zeynep ve Defne"], "A",
 "Kadınlar evlerde ordu için çorap ve çamaşır hazırlamış, kağnılarla cepheye malzeme taşımıştır.",
 "Ali (D) · Zeynep (D) · Defne (Y).",
 "Ali ve Zeynep. Cevap A.",
 {"B": "Eksik değerlendirme: Zeynep'in görüşü de doğrudur.", "C": "Hatalı değerlendirme: Defne'nin görüşü yanlıştır.",
  "D": "Hatalı değerlendirme: Kadınlar mücadeleye büyük katkı vermiştir."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["ali", "zeynep", "defne"], ["Kadınlar evlerde ordu için çorap ve çamaşır hazırladı.",
                                                "Kadınlar kağnılarla cepheye malzeme taşıdı.", "Kadınların bu mücadeleye bir katkısı olmadı."], fs=34), baz="ogrenciler"))

# 12 · Tip3c · bağlam/ek bilgi · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğretmen derste şu yorumu yapmıştır: “Tekâlif-i Millîye Emirleri, halkın TBMM Hükûmeti'ni benimsediğini ve ona güvendiğini gösterir.”\n\n"
 "<b>Bu yoruma ulaşabilmek için aşağıdakilerden hangisinin de bilinmesi gerekir?</b>",
 ["Halkın emirlere büyük ölçüde uyarak elindekini komisyonlara teslim ettiğinin", "Emirlerin 7-8 Ağustos 1921'de yayımlandığının",
  "Taşıtların ayda bir kez 100 km askerî taşıma yapacağının", "Mustafa Kemal'in Başkomutanlık Kanunu ile yetki aldığının"], "A",
 "Halkın emirlere istekle uyması, TBMM Hükûmeti'ne duyduğu güvenin göstergesidir.",
 "Yorum halkın tutumuyla ilgilidir; halkın emirlere nasıl karşılık verdiği bilinmelidir.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Tarih halkın tutumunu göstermez.", "C": "Doğru ama ilgisiz: Hükmün içeriği halkın uyup uymadığını göstermez.",
  "D": "Doğru ama ilgisiz: Yetkinin kaynağı halkın güvenini göstermez."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 13 · Tip3k · kanıt (görselli) · orta
S.append(Q("Tip3k", "orta", "resim",
 "Bir öğrenci “Tekâlif-i Millîye döneminde kadınlar da orduya destek vermiştir.” sonucuna ulaşmak için kaynak araştırması yapmaktadır. "
 "Yukarıdaki görsel, öğrencinin bulduğu kaynaklardan birinden yola çıkılarak hazırlanmış temsilî bir canlandırmadır.\n\n"
 "<b>Öğrencinin sonucunu destekleyen en güçlü kanıt aşağıdakilerden hangisidir?</b>",
 ["Kadınların evlerde ordu için çorap örüp çamaşır dikmesi", "Emirlerin Başkomutan tarafından yayımlanması",
  "Ordunun Sakarya Nehri'nin doğusuna çekilmesi", "Tüccarın elindeki kumaşın %40'ının alınması"], "A",
 "Her evden istenen çorap ve çamaşırı büyük ölçüde kadınlar hazırlamıştır.",
 "Görsel: kilim önünde iki kadın, ordu için hazırlanmış çoraplar.",
 "Cevap A.",
 {"B": "İlgisiz: Kadınların katkısını göstermez.", "C": "İlgisiz: Askerî bir bilgidir.",
  "D": "İlgisiz: Tüccarın katkısını gösterir; kadınlarla ilgili değildir."},
 kalip="görselli", beceri="kanıt değerlendirme",
 gorsel=dikis("Ağustos 1921"), baz="ITA834_dikis"))

# 14 · S1 · gazete · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıda Ağustos 1921'de yayımlandığı düşünülen temsilî bir gazete haberi verilmiştir.\n\n<b>Bu habere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Halk, Tekâlif-i Millîye Emirleri'ne istekle katılmıştır.", "Emirler halkın tepkisi nedeniyle geri alınmıştır.",
  "Komisyonlar yalnızca büyük şehirlerde kurulmuştur.", "Ordunun ihtiyaçları yabancı devletlerden karşılanmıştır."], "A",
 "Tekâlif-i Millîye'de halkın katılımı büyük olmuş, millî dayanışma örneği sergilenmiştir.",
 "Haberde: 'komisyonların önünde uzun kuyruklar', 'yaşlısı genci elindekini getiriyor'.",
 "Cevap A.",
 {"B": "Ters anlam: Haberde yoğun katılım anlatılır.", "C": "Haberde yok: Kasabalardan söz edilir.",
  "D": "Haberde yok: Malzeme halktan toplanmaktadır."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=gazete(["HALK ORDUSUNUN YANINDA", "Komisyonlara yoğun ilgi",
                "Anadolu'nun kasabalarında Tekâlif-i Millîye komisyonlarının önünde uzun kuyruklar oluşuyor. Yaşlısı genci, elindeki çorabı, çarığı ve erzakı getiriyor."], parca_adi="kagni", yukseklik=200, fs=32), baz="gazete"))

# 15 · S2 · analoji · zor
S.append(Q("S2", "zor", "metin",
 "Bir ilçede büyük bir sel felaketinden sonra her aile gücü ölçüsünde battaniye ve yiyecek bağışlamış, marangozlar ve ustalar da yıkılan evleri onarmak için çalışmıştır.\n\n"
 "<b>Bu durum ile Tekâlif-i Millîye uygulamaları arasındaki benzerlik aşağıdakilerden hangisidir?</b>",
 ["Toplumun her kesiminin imkânı ölçüsünde ortak bir amaca katkı vermesi", "Yalnızca devlet kurumlarının çalışmasıyla yürütülmesi",
  "Yabancı devletlerin yardımına dayanması", "Sorun sona erdikten sonra yapılması"], "A",
 "Tekâlif-i Millîye'de de her kesim imkânı ölçüsünde (oranlarla, eşya ve emekle) ortak amaca katkı vermiştir.",
 "Sel: aileler (eşya) + ustalar (emek) → Tekâlif: her ev (eşya) + ustalar (emek).",
 "Cevap A.",
 {"B": "Ters: Her iki durumda da halk katılmıştır.", "C": "Benzerlik yok: İki durumda da yardım içeriden gelmiştir.",
  "D": "Ters: Tekâlif savaş sürerken uygulanmıştır."},
 kalip="", beceri="analoji"))

set_yaz(K, 3, S)
