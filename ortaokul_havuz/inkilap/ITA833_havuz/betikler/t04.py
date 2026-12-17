from o833 import *
S = []

# 1 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "Maarif Kongresi'ne Anadolu'nun uzak illerinden gelen öğretmenler de katıldı. O yıllarda demir yolu ağı sınırlıydı; "
 "pek çok yolculuk at arabası ya da kağnıyla günlerce sürüyordu. Üstelik ülke savaş hâlindeydi.\n\n"
 "Bu bilgilere göre,\nI. Öğretmenler zor koşullara rağmen millî eğitim çalışmalarına katılmıştır.\nII. Kongreye yalnızca Ankara çevresinden katılım olmuştur.\n"
 "III. O dönemde ulaşım hızlı ve kolaydır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız II", "I ve III", "II ve III"], "A",
 "Öğretmenler savaş ve zor ulaşım koşullarına rağmen kongreye katılmıştır.",
 "I: 'uzak illerden', 'günlerce'. II: Uzak illerden katılım var. III: Ulaşım zordu.",
 "Yalnız I. Cevap A.",
 {"B": "Ters çıkarım: Uzak illerden de öğretmen gelmiştir.", "C": "Ters çıkarım: Ulaşım zordu.", "D": "Ters çıkarım: İki yargı da metinle çelişir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 2 · K2 · sahne (bugünün sınıfı) · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde günümüzde bir sınıf canlandırılmıştır. Kız ve erkek öğrenciler aynı sınıfta, bilimsel yöntemlerle eğitim görmektedir.\n\n"
 "<b>Görseldeki durum, Maarif Kongresi'nde ortaya konan hangi anlayışın bugüne yansımasıdır?</b>",
 ["Eğitimin herkese açık ve bilime dayalı olması", "Eğitimin yabancı devletlerin programlarına göre düzenlenmesi",
  "Eğitimin yalnızca savaş dönemine özgü olması", "Eğitimin ezbere dayanması"], "A",
 "Mustafa Kemal'in savunduğu çağdaş eğitim bilime dayanır ve toplumun bütün kesimlerini kapsar.",
 "Görsel: Bugün · kız ve erkek öğrenciler aynı sınıfta.",
 "Cevap A.",
 {"B": "Ters anlam: Yabancı etkilerden uzak bir eğitim istenmiştir.", "C": "Ters anlam: Görsel günümüzü gösterir; eğitim anlayışı kalıcıdır.",
  "D": "Ters anlam: Çağdaş eğitim ezbere dayanmaz."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=sinif("Bugün"), baz="ITA833_V05"))

# 3 · K3 · olumsuz · orta · uzun şıklı
S.append(Q("K3", "orta", "metin",
 "Mustafa Kemal, Maarif Kongresi'nde eğitimin çağdaş olması gerektiğini vurgulamıştır.\n\n"
 "<b>Aşağıdakilerden hangisi çağdaş eğitim anlayışına uygun bir uygulama değildir?</b>",
 ["Fen derslerinde öğrencilerin deney ve gözlem yaparak öğrenmesi", "Öğrencilerin soru sorarak ve sorgulayarak bilgiye ulaşması",
  "Bilgilerin anlamı düşünülmeden yalnızca ezberletilmesi", "Meslek bilgilerinin uygulama yapılarak öğretilmesi"], "C",
 "Çağdaş eğitim akıl, bilim, deney ve uygulamaya dayanır; ezberci eğitim eski yöntemlerin özelliğidir.",
 "A, B, D bilime ve uygulamaya dayanır. C ezbercidir.",
 "C. Cevap C.",
 {"A": "Uygundur: Deney ve gözlem bilimsel yöntemdir.", "B": "Uygundur: Sorgulama akla dayalı öğrenmedir.", "D": "Uygundur: Uygulamalı eğitimdir."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 4 · K4 · grafik · orta
S.append(Q("K4", "orta", "grafik",
 "Maarif Kongresi'nde eğitimin milletin bütününe yayılmasının önemi vurgulanmıştır. Yukarıdaki grafikte Türkiye'de okuma yazma bilenlerin oranı yaklaşık olarak gösterilmiştir.\n\n"
 "<b>Grafiğe göre 1927'den günümüze okuma yazma bilenlerin oranı yaklaşık kaç puan artmıştır?</b>",
 ["10", "87", "90", "97"], "B",
 "1927 nüfus sayımında okuma yazma bilenlerin oranı yaklaşık %10'dur; günümüzde bu oran yaklaşık %97'dir.",
 "97 - 10 = 87 puan.",
 "87. Cevap B.",
 {"A": "Yanlış değer: 1927 oranı artış sanılmış.", "C": "Yanlış yorum: 1927'de okuma yazma bilmeyenlerin oranı alınmış.",
  "D": "Yanlış değer: Günümüzdeki oran artış sanılmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=cubuk(["1927", "Günümüz"], [10, 97], "Okuma yazma bilenlerin oranı (%, yaklaşık)", baslik="Türkiye'de okuma yazma bilenlerin oranı", ylim=(0, 110)), baz="grafik"))

# 5 · K5 · çok sütunlu · kolay
S.append(Q("K5", "kolay", "resim",
 "Yukarıdaki görselde 1921 yazında toplanan bir eğitim kongresi temsilî olarak canlandırılmıştır.\n\n"
 "<b>Bu kongrenin toplandığı şehir ve toplandığı sırada cephede süren savaş aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
 ["Şehir: Ankara · Savaş: Kütahya-Eskişehir Savaşları", "Şehir: Sivas · Savaş: Sakarya Meydan Muharebesi",
  "Şehir: Ankara · Savaş: Sakarya Meydan Muharebesi", "Şehir: Eskişehir · Savaş: I. İnönü Savaşı"], "A",
 "Maarif Kongresi 16 Temmuz 1921'de Ankara'da, Kütahya-Eskişehir Savaşları sürerken toplanmıştır.",
 "Görsel: Temmuz 1921 · öğretmenler · kürsü.",
 "Cevap A.",
 {"B": "Yer ve kronoloji: Kongre Ankara'dadır; Sakarya Ağustos 1921'de başlamıştır.", "C": "Kronoloji: Sakarya kongreden sonra başlamıştır.",
  "D": "Yer ve kronoloji: I. İnönü Ocak 1921'dedir."},
 kalip="görselli", beceri="görsel yorumlama", sira_sabit=True,
 gorsel=kongre("Temmuz 1921"), baz="ITA833_V01"))

# 6 · K8 · akış boşluk · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in Maarif Kongresi'nde millî bir eğitim programı istemesinin nedenleri verilmiş, biri soru işaretiyle boş bırakılmıştır.\n\n"
 "<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Millî kültürü yaşatma isteği", "Sevr Antlaşması'nın imzalanması", "Saltanatın kaldırılması", "Londra Konferansı'nın toplanması"], "A",
 "Millî eğitim; eski yöntemlerin zararlarından ve yabancı etkilerden korunmak, millî kültürü yaşatmak için istenmiştir.",
 "Boş kutu millî eğitimin bir nedeni olmalı.",
 "Cevap A.",
 {"B": "İlgisiz: Sevr siyasi bir antlaşmadır.", "C": "Kronoloji: Saltanat 1922'de kaldırılmıştır.", "D": "İlgisiz: Diplomatik bir gelişmedir."},
 kalip="görselli", beceri="neden-sonuç",
 gorsel=akis(["Eski eğitim yöntemleri geri kalmaya yol açtı.", "?", "Yabancı etkilerden korunmak istendi."], "Millî eğitim programı istendi.", fs=36), baz="akis"))

# 7 · K9 · D/Y · orta
S.append(Q("K9", "orta", "metin",
 "I. Mustafa Kemal, eğitim çalışmalarının savaş sonrasına bırakılmasını önermiştir.\n"
 "II. “Öğretmenler! Yeni nesil sizin eseriniz olacaktır.” sözü öğretmenlere söylenmiştir.\n"
 "III. Maarif Kongresi'nde eski eğitim yöntemleri eleştirilmiştir.\nIV. Maarif Kongresi, Büyük Taarruz'dan sonra toplanmıştır.\n\n"
 "<b>Yukarıdaki ifadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["Y - D - D - Y", "D - D - D - Y", "Y - D - Y - Y", "Y - Y - D - D"], "A",
 "Mustafa Kemal eğitimi ertelememiş; öğretmenlere yeni nesli emanet etmiş; kongrede eski yöntemleri eleştirmiştir. Kongre 1921'de, Büyük Taarruz 1922'dedir.",
 "I Y · II D · III D · IV Y.",
 "Y - D - D - Y. Cevap A.",
 {"B": "Hatalı değerlendirme: Mustafa Kemal eğitimi ertelemeyi önermemiştir.", "C": "Hatalı değerlendirme: Eski yöntemler eleştirilmiştir.",
  "D": "Kronoloji: Kongre Büyük Taarruz'dan öncedir."},
 kalip="", beceri="doğru-yanlış", sira_sabit=True))

# 8 · K10 · tablo hata · kolay
S.append(Q("K10", "kolay", "şema",
 "Bir öğrenci bazı gelişmeleri yukarıdaki tabloda tarihleri ve ilgili oldukları alanlarla birlikte göstermiştir.\n\n<b>Tablodaki bilgilerden hangisi yanlıştır?</b>",
 ["Maarif Kongresi'nin tarihi", "Sakarya Meydan Muharebesi'nin alanı", "Tevhid-i Tedrisat Kanunu'nun tarihi", "Tevhid-i Tedrisat Kanunu'nun alanı"], "C",
 "Tevhid-i Tedrisat Kanunu 1924'te kabul edilmiştir.",
 "Maarif Kongresi 1921 · eğitim ✓ · Sakarya 1921 · askerî ✓ · Tevhid-i Tedrisat 1921 ✗ (1924) · eğitim ✓.",
 "Cevap C.",
 {"A": "Doğru bilgi: Kongre 1921'dedir.", "B": "Doğru bilgi: Sakarya askerî bir gelişmedir.", "D": "Doğru bilgi: Tevhid-i Tedrisat eğitimle ilgilidir."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=tablo(["Gelişme", "Tarih", "Alan"], [["Maarif Kongresi", "1921", "Eğitim"], ["Sakarya Meydan Muharebesi", "1921", "Askerî"],
                                            ["Tevhid-i Tedrisat Kanunu", "1921", "Eğitim"]], fs=34), baz="ITA833_V11"))

# 9 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["2", "5", "6", "8"], "C",
 "Kongreye kadın öğretmenler de katılmıştır; kongrede millî eğitim programı konuşulmuş; Mustafa Kemal boş inançlardan uzak bir eğitim istemiştir.",
 "Kök Y → sağ kutu 'millî eğitim programı konuşuldu' D → c kutusu 'boş inançlara yer verilmesini istedi' Y → 6.",
 "6 numaralı çıkış. Cevap C.",
 {"A": "Hatalı başlangıç: Kongreye yalnız erkeklerin katıldığı doğru sanılmış.", "B": "Hatalı değerlendirme: Boş inançlara yer verilmesinin istendiği doğru sanılmış.",
  "D": "Hatalı değerlendirme: Millî eğitim programının konuşulduğu yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Maarif Kongresi'ne yalnızca erkek öğretmenler katılmıştır.",
             ["Kongre İzmir'de toplanmıştır.", "Kongrede millî eğitim programı konuşulmuştur."],
             ["Kongre 1919'da toplanmıştır.", "Kongreyi İstanbul Hükûmeti düzenlemiştir.",
              "Mustafa Kemal boş inançlara yer verilmesini istemiştir.", "Kongrede askerî konular görüşülmüştür."]), baz="ITA833_V14"))

# 10 · K13 · görüş · orta
S.append(Q("K13", "orta", "şema",
 "Yukarıdaki balonlarda üç öğrencinin, Mustafa Kemal'in eğitim ve öğretmenlerle ilgili sözlerinden çıkardıkları sonuçlar verilmiştir.\n\n<b>Hangi öğrencilerin çıkarımı doğrudur?</b>",
 ["Zeynep ve Can", "Emre ve Zeynep", "Yalnız Can", "Emre, Zeynep ve Can"], "A",
 "Mustafa Kemal askerî zaferin eğitimle tamamlanacağını, yeni neslin öğretmenlerin eseri olacağını söylemiştir.",
 "Emre (Y) · Zeynep (D) · Can (D).",
 "Zeynep ve Can. Cevap A.",
 {"B": "Hatalı değerlendirme: Emre'nin çıkarımı yanlıştır.", "C": "Eksik değerlendirme: Zeynep'in çıkarımı da doğrudur.",
  "D": "Hatalı değerlendirme: Mustafa Kemal askerî zaferi tek başına yeterli görmemiştir."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["emre", "zeynep", "can"], ["Mustafa Kemal'e göre askerî zafer tek başına yeterlidir.", "Öğretmenler yeni neslin yetişmesinde temel rol oynar.",
                                              "Eğitim, kalıcı bağımsızlığın güvencesidir."], fs=34), baz="ITA833_V12"))

# 11 · Tip3c · bağlam · zor
S.append(Q("Tip3c", "zor", "metin",
 "Millî Mücadele yıllarında Anadolu'da okul ve öğretmen sayısı çok azdı; okulların bir kısmı savaş nedeniyle kapanmıştı. "
 "Bir öğrenci şu yorumu yapmıştır: “Mustafa Kemal'in savaş sürerken eğitim kongresi toplaması, onun ileri görüşlü bir lider olduğunu gösterir.”\n\n"
 "<b>Öğrencinin bu yorumu yapabilmesi için aşağıdakilerden hangisini de bilmesi gerekir?</b>",
 ["Kongrede, savaştan sonra uygulanacak eğitim anlayışının esaslarının konuşulduğunu", "Kongrenin Ankara'da toplandığını",
  "Kongrenin 16 Temmuz 1921'de açıldığını", "Yunan ordusunun Kral Konstantin'in de katılımıyla saldırdığını"], "A",
 "İleri görüşlülük geleceği planlamakla ilgilidir; kongrede savaş sonrası eğitimin esasları ortaya konmuştur.",
 "Yorumun anahtarı 'ileri görüşlü'; kongrenin geleceğe dönük içeriği bilinmeli.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Yer bilgisi ileri görüşlülüğü göstermez.", "C": "Doğru ama ilgisiz: Tarih tek başına ileri görüşlülüğü açıklamaz.",
  "D": "Doğru ama ilgisiz: Askerî bir bilgidir."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 12 · Tip3k · kanıt · zor
S.append(Q("Tip3k", "zor", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “Maarif Kongresi'nde ortaya konan millî eğitim anlayışı, Cumhuriyet döneminde eğitimde birliğin sağlanmasıyla uygulamaya geçirilmiştir.”\n\n"
 "<b>Aşağıdakilerden hangisi bu sonucu destekleyen bir kanıttır?</b>",
 ["1924'te Tevhid-i Tedrisat Kanunu ile bütün okulların tek bir bakanlığa bağlanması", "Kongrenin Ankara'da toplanması",
  "Kongrenin Kütahya-Eskişehir Savaşları sürerken toplanması", "Kongreye kadın öğretmenlerin de katılması"], "A",
 "Tevhid-i Tedrisat Kanunu (3 Mart 1924) eğitim-öğretimi birleştirmiş, bütün okulları Maarif Vekâleti'ne bağlamıştır.",
 "Sonuç 'Cumhuriyet döneminde eğitimde birlik'; kanıt bu döneme ait bir uygulama olmalı.",
 "Cevap A.",
 {"B": "İlgisiz: Kongrenin yeridir; Cumhuriyet dönemi uygulaması değildir.", "C": "İlgisiz: Kongrenin zamanıdır.",
  "D": "İlgisiz: Kongrenin katılımcılarıdır; eğitimde birlik uygulaması değildir."},
 kalip="", beceri="kanıt değerlendirme"))

# 13 · S1 · belge · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıda, Maarif Kongresi öncesinde hazırlandığı varsayılan temsilî bir resmî yazı verilmiştir.\n\n<b>Bu yazıdan aşağıdakilerden hangisi çıkarılabilir?</b>",
 ["Kongreye farklı vilayetlerden katılım amaçlandığı", "Kongrenin süresiz ertelendiği",
  "Kongrenin İstanbul Hükûmeti tarafından düzenlendiği", "Kongrede askerî konuların görüşüleceği"], "A",
 "Yazıda vilayetlerdeki öğretmenlerin temsilcilerinin kongreye katılması istenmektedir.",
 "Belge: TBMM Hükûmeti Maarif Vekâleti · 'vilayetlerdeki öğretmenlerin temsilcileri' · 'millî eğitim programının esasları'.",
 "Cevap A.",
 {"B": "Belgede yok: Erteleme söz konusu değildir.", "C": "Belgeyle çelişir: Yazı TBMM Hükûmeti'ne aittir.", "D": "Belgeyle çelişir: Eğitim konuları görüşülecektir."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("resmi", ["TBMM HÜKÛMETİ · MAARİF VEKÂLETİ (temsilî)",
                         "Temmuz 1921'de Ankara'da toplanacak Maarif Kongresi'ne vilayetlerdeki öğretmenlerin temsilcilerinin katılması rica olunur. Kongrede millî eğitim programının esasları görüşülecektir."], fs=34), baz="ITA833_V07"))

# 14 · S2 · analoji · zor
S.append(Q("S2", "zor", "metin",
 "Bir pusula gemiyi kendi limanına ulaştırır. Başka gemilerin rotasını olduğu gibi izleyen bir kaptan ise kendi limanına varamaz.\n\n"
 "<b>Bu benzetmedeki “kendi pusulasıyla yol almak” düşüncesi, Mustafa Kemal'in eğitimle ilgili aşağıdaki görüşlerinden hangisine en uygundur?</b>",
 ["Eğitim programının millî karakterimize ve tarihimize göre hazırlanması", "Başka ülkelerin eğitim programlarının olduğu gibi alınması",
  "Ordunun düzenli hâle getirilmesi", "Eğitimin savaş bitene kadar ertelenmesi"], "A",
 "Mustafa Kemal yabancı etkilerden uzak, millî karaktere uygun bir eğitim programı istemiştir.",
 "Pusula = millî eğitim programı · başka gemilerin rotası = yabancı programlar.",
 "Cevap A.",
 {"B": "Ters eşleşme: Benzetmede yanlış olarak gösterilen davranıştır.", "C": "Konu dışı: Askerî bir düzenlemedir.",
  "D": "Konu dışı: Benzetme eğitimin yönüyle ilgilidir, zamanıyla değil."},
 kalip="", beceri="analoji"))

# 15 · S3 · puan kodu · orta
S.append(Q("S3", "orta", "şema",
 "Yukarıdaki tabloda her ifadenin yanında bir puan verilmiştir. Yalnızca doğru ifadelerin puanları toplanacaktır.\n\n<b>Buna göre elde edilecek toplam puan kaçtır?</b>",
 ["7", "10", "12", "14"], "A",
 "Kongre Ankara'da 1921'de toplandı; kadın öğretmenler katıldı; Mustafa Kemal eski yöntemleri eleştirdi.",
 "2 (D) + 3 (Y) + 5 (D) + 7 (Y) → 2 + 5 = 7.",
 "7. Cevap A.",
 {"B": "Hatalı değerlendirme: Kongrenin 1923'te toplandığı doğru sanılmış.", "C": "Hatalı değerlendirme: İlk ifade yanlış, son ifade doğru sanılmış.",
  "D": "Hatalı değerlendirme: Mustafa Kemal'in eski yöntemleri övdüğü doğru sanılmış."},
 kalip="görselli", beceri="kodlama", sira_sabit=True,
 gorsel=tablo(["Puan", "İfade"], [["2", "Maarif Kongresi Ankara'da toplandı."], ["3", "Kongre 1923 yılında toplandı."],
                                  ["5", "Kongreye kadın öğretmenler de katıldı."], ["7", "Mustafa Kemal kongrede eski eğitim yöntemlerini övdü."]], fs=34), baz="ITA833_V11"))

set_yaz(K, 4, S)
