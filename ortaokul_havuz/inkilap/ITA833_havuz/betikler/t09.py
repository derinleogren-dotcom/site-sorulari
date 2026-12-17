from o833 import *
S = []

# 1 · H1 · harita yön · kolay
S.append(Q("H1", "kolay", "şema",
 "Yukarıdaki haritada Maarif Kongresi'nin toplandığı şehir (I) ile Temmuz 1921'de Kütahya-Eskişehir Savaşları'nın yapıldığı yerler (II ve III) numaralandırılmıştır.\n\n"
 "<b>Haritaya göre kongre toplandığında savaşların sürdüğü bölge, kongrenin toplandığı şehrin hangi yönündeydi?</b>",
 ["Doğusunda", "Batısında", "Kuzeyinde", "Güneydoğusunda"], "B",
 "Kongre Ankara'da toplanmış; Kütahya ve Eskişehir Ankara'nın batısındadır.",
 "I Ankara doğuda; II Eskişehir ve III Kütahya batıda.",
 "Batısında. Cevap B.",
 {"A": "Yön hatası: Savaş bölgesi Ankara'nın doğusunda değildir.", "C": "Yön hatası: Kuzeyde Karadeniz kıyıları vardır.",
  "D": "Yön hatası: Güneydoğu yönünde savaş yoktur."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=cephe_haritasi([("I", S_["Ankara"], "Ankara"), ("II", S_["Eskişehir"], "Eskişehir"), ("III", S_["Kütahya"], "Kütahya")]), baz="harita:yakin"))

# 2 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "Temmuz 1921'de Mustafa Kemal bir yandan cephedeki gelişmeleri yakından izliyor, bir yandan da Ankara'da Maarif Kongresi'ni açarak eğitimin geleceğine yön veriyordu.\n\n"
 "Bu bilgiye göre Mustafa Kemal ile ilgili,\nI. Askerî ve kültürel konuları birlikte düşünmüştür.\nII. Yalnızca askerî konularla ilgilenmiştir.\n"
 "III. Bugünün sorunlarıyla uğraşırken geleceği de planlamıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve III", "II ve III", "I, II ve III"], "B",
 "Mustafa Kemal savaşı yönetirken eğitimin geleceğini de planlamıştır.",
 "I: cephe + kongre · III: 'eğitimin geleceğine yön' · II: Metinle çelişir.",
 "I ve III. Cevap B.",
 {"A": "Eksik çıkarım: III de çıkarılabilir.", "C": "Ters çıkarım: II metinle çelişir.", "D": "Ters çıkarım: II yanlıştır."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · iki panel · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde Millî Mücadele yıllarına ait iki ayrı alan canlandırılmıştır.\n\n"
 "<b>Mustafa Kemal'in görüşleri dikkate alındığında bu iki panel, onun hangi iki hedefini birlikte temsil eder?</b>",
 ["Askerî zaferle bağımsızlığı kazanmak, eğitimle bu bağımsızlığı kalıcı kılmak", "Orduyu dağıtmak, okulları kapatmak",
  "Öğretmenleri cepheye göndermek, askerleri okula almak", "Savaşı sürdürmek, eğitimi barışa kadar ertelemek"], "A",
 "Mustafa Kemal askerî zafer ile eğitimin birbirini tamamladığını düşünmüştür.",
 "Sol: cephe (asker) · Sağ: okul (öğretmen) · aynı dönem.",
 "Cevap A.",
 {"B": "Ters anlam: İki alan da güçlendirilmiştir.", "C": "Görev karışıklığı: Görselde böyle bir yer değiştirme yoktur.",
  "D": "Ters anlam: Eğitim ertelenmemiştir."},
 kalip="görselli", beceri="görsel yorumlama", uzun=True,
 gorsel=cephe_okul("1921 · Cephe", "1921 · Okul"), baz="ITA833_V02"))

# 4 · K3 · olumsuz · orta
S.append(Q("K3", "orta", "metin",
 "<b>Aşağıdakilerden hangisi Maarif Kongresi'nde savunulan eğitim anlayışıyla çelişir?</b>",
 ["Eğitimde bilimin esas alınması", "Millî tarihin ve kültürün öğretilmesi", "Eğitimin boş inançlara dayandırılması", "Öğretmenlerin görüşlerine önem verilmesi"], "C",
 "Mustafa Kemal eski devrin boş inançlarından uzak bir eğitim istemiştir.",
 "A çağdaş, B millî, D kongrenin yapısıyla uyumlu; C çelişir.",
 "C. Cevap C.",
 {"A": "Uyumlu: Çağdaş eğitim bilime dayanır.", "B": "Uyumlu: Millî eğitim tarih ve kültüre dayanır.", "D": "Uyumlu: Kongreye öğretmenler katılmış, görüş bildirmiştir."},
 kalip="", kok_tipi="olumsuz"))

# 5 · K4 · grafik yüzde · zor
S.append(Q("K4", "zor", "grafik",
 "Bir öğrenci, sınıfındaki 40 arkadaşına “Maarif Kongresi'nin en önemli mesajı sence nedir?” diye sormuş ve cevapları yukarıdaki grafikte göstermiştir.\n\n"
 "<b>Grafiğe göre “Eğitim savaşla birlikte sürdürülmeli” cevabını verenler, sınıfın yüzde kaçıdır?</b>",
 ["%16", "%25", "%40", "%60"], "C",
 "Bir grubun yüzdesi, grup sayısının toplama oranıyla bulunur.",
 "Toplam 10 + 8 + 6 + 16 = 40 · 16 ÷ 40 = %40.",
 "%40. Cevap C.",
 {"A": "Yanlış yorum: Öğrenci sayısı yüzde sanılmış.", "B": "Yanlış çubuk: Millî eğitim (10) alınmış.", "D": "Tümleme hatası: Diğer cevapları verenlerin yüzdesi alınmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=cubuk(["Millî\neğitim", "Çağdaş\neğitim", "Öğretmenin\nrolü", "Eğitim savaşla\nbirlikte sürdürülmeli"], [10, 8, 6, 16], "Öğrenci sayısı",
              baslik="“Kongrenin en önemli mesajı” anketi (40 öğrenci)", ylim=(0, 20)), baz="grafik"))

# 6 · K6 · eşleştirme · orta
S.append(Q("K6", "orta", "şema",
 "Yukarıda solda Mustafa Kemal'in Maarif Kongresi'ndeki konuşmasında geçen bazı kavramlar, sağda bu kavramların eğitimdeki yeri verilmiştir. Sağdaki ifadeler birden fazla kez kullanılabilir.\n\n"
 "<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-b, 2-b, 3-a", "1-a, 2-b, 3-b", "1-b, 2-a, 3-a", "1-c, 2-b, 3-a"], "A",
 "Mustafa Kemal eğitimin boş inançlardan ve yabancı etkilerden uzak, millî karakter ve tarihe dayalı olmasını istemiştir.",
 "1 boş inançlar → b · 2 yabancı etkiler → b · 3 millî karakter ve tarih → a.",
 "Cevap A.",
 {"B": "Ters eşleşme: Boş inançlar eğitimin temeli değildir.", "C": "Hatalı eşleşme: Yabancı etkiler eğitimin temeli sayılmamıştır.",
  "D": "Hatalı eşleşme: Boş inançlar eğitimin ertelenme nedeni değildir; eğitim ertelenmemiştir."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Eski devrin boş inançları", "Doğu'dan ve Batı'dan gelen yabancı etkiler", "Millî karakter ve tarih"],
                 ["Eğitimin dayanacağı temel", "Eğitimden uzak tutulacak unsur", "Eğitimin ertelenme nedeni"], fs=32), baz="ITA833_V15"))

# 7 · K8 · iki panel boşluk · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki iki panelde eski eğitim anlayışı ile Maarif Kongresi'nde savunulan yeni anlayış karşılaştırılmış, sağ paneldeki bir özellik soru işaretiyle boş bırakılmıştır.\n\n"
 "<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Akıl ve deney", "Yabancı etkiler", "Ezber", "Boş inançlar"], "A",
 "Çağdaş eğitim bilime, akla ve deneye dayanır.",
 "Sol: ezber · boş inançlar · dağınık programlar → Sağ: bilim · ? · millî program.",
 "Cevap A.",
 {"B": "Ters özellik: Yabancı etkilerden uzak durulmuştur.", "C": "Ters özellik: Ezber eski anlayışın özelliğidir.", "D": "Ters özellik: Boş inançlar eski anlayışın özelliğidir."},
 kalip="görselli", beceri="karşılaştırma",
 gorsel=panel2("Eski anlayış", "Yeni anlayış", "Ezber\nBoş inançlar\nDağınık programlar", "Bilim\n?\nMillî program", fs=44), baz="panel2"))

# 8 · K9 · D/Y · kolay
S.append(Q("K9", "kolay", "metin",
 "I. Maarif Kongresi, TBMM açıldıktan sonra toplanmıştır.\nII. Maarif Kongresi, Teşkilat-ı Esasiye Kanunu'ndan önce toplanmıştır.\n"
 "III. Maarif Kongresi, Mudanya Ateşkes Antlaşması'ndan önce toplanmıştır.\nIV. Maarif Kongresi, Lozan Antlaşması'ndan sonra toplanmıştır.\n\n"
 "<b>Yukarıdaki ifadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - D - Y", "D - Y - Y - Y", "D - Y - D - Y", "Y - Y - D - Y"], "C",
 "TBMM Nisan 1920, Teşkilat-ı Esasiye Ocak 1921, Maarif Kongresi Temmuz 1921, Mudanya Ekim 1922, Lozan Temmuz 1923.",
 "I D · II Y · III D · IV Y.",
 "D - Y - D - Y. Cevap C.",
 {"A": "Kronoloji: Teşkilat-ı Esasiye kongreden öncedir.", "B": "Kronoloji: Kongre Mudanya'dan öncedir.", "D": "Kronoloji: Kongre TBMM açıldıktan sonra toplanmıştır."},
 kalip="", beceri="kronoloji", sira_sabit=True))

# 9 · K10 · tablo hata · orta
S.append(Q("K10", "orta", "şema",
 "Bir öğrenci millî ve çağdaş eğitime örnekler bulmuş ve yukarıdaki tabloyu hazırlamıştır.\n\n<b>Tablonun hangi satırında hata yapılmıştır?</b>",
 ["I", "II", "III", "IV"], "D",
 "Ezber, çağdaş eğitimin değil eski eğitim anlayışının özelliğidir.",
 "I millî-Türk tarihi ✓ · II çağdaş-deney ✓ · III millî-Türkçe ✓ · IV çağdaş-ezber ✗.",
 "IV. Cevap D.",
 {"A": "Doğru satır: Türk tarihinin öğretilmesi millî eğitime örnektir.", "B": "Doğru satır: Deney çağdaş eğitime örnektir.",
  "C": "Doğru satır: Türkçe öğretim millî eğitime örnektir."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=tablo(["Satır", "Eğitim anlayışı", "Örnek"], [["I", "Millî", "Türk tarihinin öğretilmesi"], ["II", "Çağdaş", "Fen derslerinde deney yapılması"],
                                                    ["III", "Millî", "Öğretimin Türkçe yapılması"], ["IV", "Çağdaş", "Bilgilerin ezberletilmesi"]], fs=34), baz="ITA833_V11"))

# 10 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "2", "3", "5"], "A",
 "Kongre 1921'de Ankara'da toplanmış; kadın öğretmenler de katılmıştır.",
 "Kök D → sol kutu 'Ankara'da toplandı' D → a kutusu 'kadın öğretmenler de katıldı' D → 1.",
 "1 numaralı çıkış. Cevap A.",
 {"B": "Hatalı değerlendirme: Kadın öğretmenlerin katıldığı yanlış sanılmış.", "C": "Hatalı değerlendirme: Kongrenin Ankara'da toplandığı yanlış sanılmış.",
  "D": "Hatalı başlangıç: Kongrenin 1921'de toplandığı yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Maarif Kongresi 1921'de toplanmıştır.",
             ["Kongre Ankara'da toplanmıştır.", "Kongre Lozan'da toplanmıştır."],
             ["Kongreye kadın öğretmenler de katılmıştır.", "Kongrede savaş planı yapılmıştır.",
              "Kongre 1923'te toplanmıştır.", "Kongreyi Sultan açmıştır."]), baz="ITA833_V14"))

# 11 · K13 · görüş · orta
S.append(Q("K13", "orta", "şema",
 "Yukarıdaki balonlarda üç öğrencinin, Maarif Kongresi'nin Ankara'da toplanmasının nedeniyle ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Emre ve Elif", "Emre ve Can", "Yalnız Elif", "Emre, Elif ve Can"], "A",
 "Ankara TBMM'nin bulunduğu şehirdi ve Millî Mücadele buradan yönetiliyordu. Ankara bir liman kenti değildir.",
 "Emre (D) · Elif (D) · Can (Y).",
 "Emre ve Elif. Cevap A.",
 {"B": "Hatalı değerlendirme: Can'ın görüşü yanlıştır.", "C": "Eksik değerlendirme: Emre'nin görüşü de doğrudur.",
  "D": "Hatalı değerlendirme: Ankara bir liman kenti değildir."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["emre", "elif", "can"], ["TBMM Ankara'da olduğu için kongre burada toplandı.", "Millî Mücadele İstanbul'dan değil Ankara'dan yönetiliyordu.",
                                            "Ankara bir liman kenti olduğu için seçildi."], fs=34), baz="ITA833_V12"))

# 12 · Tip3c · bağlam · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğrenci şu yorumu yapmıştır: “Maarif Kongresi'nde savunulan çağdaş eğitim anlayışı, Atatürk'ün Türk milletini çağdaş uygarlık düzeyine ulaştırma hedefiyle ilişkilidir.”\n\n"
 "<b>Öğrencinin bu yorumu yapabilmesi için aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["Çağdaş eğitimin bilim ve akla dayandığını ve toplumların bu yolla ilerlediğini", "Kongrenin Ankara'da toplandığını",
  "Kongreye Anadolu'nun çeşitli yerlerinden öğretmen geldiğini", "Kongrenin Kütahya-Eskişehir Savaşları sürerken toplandığını"], "A",
 "Çağdaş uygarlık düzeyine ulaşmak bilim ve akla dayalı bir eğitimi gerektirir.",
 "Yorum iki kavramı ilişkilendiriyor; çağdaş eğitimin içeriği bilinmeli.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Yer bilgisi ilişkiyi açıklamaz.", "C": "Doğru ama ilgisiz: Katılımcılarla ilgilidir.", "D": "Doğru ama ilgisiz: Zamanlamayla ilgilidir."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 13 · Tip3k · kanıt · zor
S.append(Q("Tip3k", "zor", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “Mustafa Kemal'in Maarif Kongresi'nde dile getirdiği eğitimi halka yayma düşüncesi, Cumhuriyet döneminde uygulamaya konmuştur.”\n\n"
 "<b>Aşağıdakilerden hangisi bu sonucu destekleyen bir kanıttır?</b>",
 ["1928'de Harf İnkılabı ile okuma yazma öğrenmenin kolaylaştırılması", "Kongrenin 1921'de Ankara'da toplanması",
  "Sakarya Meydan Muharebesi'nin kazanılması", "Kongreye öğretmenlerin katılması"], "A",
 "Harf İnkılabı okuma yazmayı kolaylaştırarak eğitimin halka yayılmasını sağlamıştır.",
 "Sonuç 'Cumhuriyet döneminde uygulama' diyor; kanıt bu döneme ait bir eğitim uygulaması olmalı.",
 "Cevap A.",
 {"B": "İlgisiz: Kongrenin kendisidir, sonraki uygulama değildir.", "C": "İlgisiz: Askerî bir gelişmedir.", "D": "İlgisiz: Kongrenin katılımcılarıdır."},
 kalip="", beceri="kanıt değerlendirme"))

# 14 · S1 · belge · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıdaki belgede Mustafa Kemal'in Cumhuriyet'in ilk yıllarında öğretmenlere yaptığı bir konuşmadan sadeleştirilmiş bir bölüm verilmiştir.\n\n"
 "<b>Bu söz, Maarif Kongresi'nde savunulan eğitim anlayışının en çok hangi yönüyle ilgilidir?</b>",
 ["Çağdaş eğitim", "Askerî eğitim", "Ezbere dayalı eğitim", "Yabancı etkilere dayalı eğitim"], "A",
 "Bilimi yol gösterici sayan anlayış çağdaş eğitimin temelidir.",
 "Belgede: 'en gerçek yol gösterici bilimdir'.",
 "Cevap A.",
 {"B": "Konu dışı: Sözde askerî bir vurgu yoktur.", "C": "Ters anlam: Bilim ezberle değil akıl ve deneyle ilerler.",
  "D": "Ters anlam: Yabancı etkilerden uzak bir eğitim istenmiştir."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("eski", ["“Dünyada her şey için, uygarlık için, yaşam için, başarı için en gerçek yol gösterici bilimdir.”"], fs=42), baz="ITA833_V08"))

# 15 · S3 · kart numarası kodu · orta
S.append(Q("S3", "orta", "şema",
 "Yukarıdaki kartlardan doğru ifade taşıyanların numaraları küçükten büyüğe yan yana yazılarak bir şifre oluşturulacaktır.\n\n<b>Buna göre oluşturulacak şifre aşağıdakilerden hangisidir?</b>",
 ["134", "13", "234", "124"], "A",
 "Kongre Temmuz 1921'de açıldı; Anadolu'nun farklı yerlerinden öğretmen katıldı; Mustafa Kemal yabancı etkilerden uzak bir eğitim istedi; kongre 1924'teki Tevhid-i Tedrisat'tan önce toplandı.",
 "1 (D) · 2 (Y) · 3 (D) · 4 (D) → 134.",
 "134. Cevap A.",
 {"B": "Eksik değerlendirme: 4. kart da doğrudur.", "C": "Hatalı değerlendirme: 1. kart doğru, 2. kart yanlıştır.",
  "D": "Hatalı değerlendirme: 2. kart doğru, 3. kart yanlış sanılmış."},
 kalip="görselli", beceri="kodlama", sira_sabit=True,
 gorsel=kartlar(["Kongre Temmuz 1921'de açıldı.", "Kongreye yalnızca Ankara'dan öğretmen katıldı.",
                 "Mustafa Kemal yabancı etkilerden uzak bir eğitim istedi.", "Kongre Tevhid-i Tedrisat Kanunu'ndan önce toplandı."], etiketler=["1", "2", "3", "4"], fs=38), baz="ITA833_V13"))

set_yaz(K, 9, S)
