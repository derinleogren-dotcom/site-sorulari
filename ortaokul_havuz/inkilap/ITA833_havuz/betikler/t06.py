from o833 import *
S = []

# 1 · K1 · öncüllü (belge) · orta
S.append(Q("K1", "orta", "belge",
 "Yukarıda, Maarif Kongresi'ne katılan bir öğretmenin günlüğüne yazdığı düşünülen temsilî bir bölüm verilmiştir.\n\n"
 "Bu bölüme göre,\nI. Kongre cepheden olumsuz haberler gelirken açılmıştır.\nII. Kongre öğretmenlerin moralini olumlu etkilemiştir.\n"
 "III. Açılış konuşmasında eski eğitim yöntemleri savunulmuştur.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B",
 "Kongre Kütahya-Eskişehir Savaşları sürerken açılmış; açılışta eski yöntemler eleştirilmiş, millî eğitim savunulmuştur.",
 "I: 'Cepheden kötü haberler geliyor' · II: 'umut verdi' · III: 'eski usuller bizi geri bıraktı' → savunulmamış.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: II de belgeden çıkarılabilir.", "C": "Ters çıkarım: Eski yöntemler eleştirilmiştir.", "D": "Ters çıkarım: III yanlış; I seçilmemiş."},
 kalip="öncüllü", kok_tipi="öncüllü",
 gorsel=belge_("eski", ["“Ankara'ya vardık. Cepheden kötü haberler geliyor; yine de kongre açıldı. Açılışta Paşa, eğitimimizin millî olması gerektiğini, "
                        "eski usullerin bizi geri bıraktığını söyledi. Bu sözler hepimize umut verdi.”"], fs=36), baz="ITA833_V08"))

# 2 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde günümüzde bir sınıf canlandırılmıştır. Bu sınıftaki öğrenciler Türkçe ve Türk tarihi derslerinin yanında fen derslerinde deney ve gözlem yaparak öğrenmektedir.\n\n"
 "<b>Bu durum, Maarif Kongresi'nde savunulan eğitim anlayışının hangi iki özelliğini bir arada yansıtır?</b>",
 ["Millî ve çağdaş", "Dinî ve askerî", "Yabancı ve ezberci", "Yerel ve geleneksel"], "A",
 "Türkçe ve Türk tarihi millî, deney ve gözlem çağdaş eğitimin özelliğidir.",
 "Türkçe, Türk tarihi → millî · deney, gözlem → çağdaş.",
 "Cevap A.",
 {"B": "Konu dışı: Derslerde dinî ya da askerî bir vurgu yoktur.", "C": "Ters anlam: Yabancı etkiler ve ezber istenmemiştir.",
  "D": "Hatalı kavram: Bilimsel yöntem geleneksel eğitimin değil, çağdaş eğitimin özelliğidir."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=sinif("Bugün · Türkçe, Türk tarihi, fen"), baz="ITA833_V05"))

# 3 · K3 · olumsuz · kolay · uzun şıklı
S.append(Q("K3", "kolay", "metin",
 "<b>Maarif Kongresi ile ilgili aşağıdaki bilgilerden hangisi yanlıştır?</b>",
 ["Kongre, Millî Mücadele sürerken Ankara'da toplanmıştır.", "Kongreye kadın ve erkek öğretmenler birlikte katılmıştır.",
  "Kongrenin açılış konuşmasını Mustafa Kemal yapmıştır.", "Kongre, Misakımillî'nin kabul edildiği toplantıdır."], "D",
 "Misakımillî 1920'de son Osmanlı Mebusan Meclisi'nde kabul edilmiştir; Maarif Kongresi bir eğitim kongresidir.",
 "A, B, C doğru. D başka bir toplantıya aittir.",
 "D. Cevap D.",
 {"A": "Doğru bilgi: Kongre Temmuz 1921'de Ankara'da toplanmıştır.", "B": "Doğru bilgi: Kadın ve erkek öğretmenler katılmıştır.",
  "C": "Doğru bilgi: Açılışı Mustafa Kemal yapmıştır."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 4 · K4 · daire grafik · zor
S.append(Q("K4", "zor", "grafik",
 "Bir sınıftaki 40 öğrenci, “Mustafa Kemal ve eğitim” konulu bir ödev için üç konudan birini seçmiştir. Seçimlerin dağılımı yukarıdaki grafikte gösterilmiştir.\n\n"
 "<b>Grafiğe göre “Millî eğitim” konusunu seçen öğrenci sayısı, “Öğretmenin rolü” konusunu seçenlerden kaç fazladır?</b>",
 ["4", "6", "10", "16"], "B",
 "Yüzdeler öğrenci sayısına çevrilerek karşılaştırılır.",
 "Millî eğitim %40 → 16 öğrenci · Öğretmenin rolü %25 → 10 öğrenci · 16 - 10 = 6.",
 "6. Cevap B.",
 {"A": "Yanlış dilim: Çağdaş eğitim (14) ile öğretmenin rolü (10) arası alınmış.", "C": "Yanlış değer: Öğretmenin rolünü seçenlerin sayısı alınmış.",
  "D": "Yanlış değer: Millî eğitimi seçenlerin sayısı alınmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=daire(["Millî eğitim", "Çağdaş eğitim", "Öğretmenin rolü"], [40, 35, 25], baslik="Ödev konusu seçimleri (40 öğrenci)"), baz="grafik"))

# 5 · K5 · çok sütunlu · orta
S.append(Q("K5", "orta", "metin",
 "<b>Aşağıdakilerin hangisinde Maarif Kongresi'nden önce ve sonra gerçekleşen birer gelişme doğru olarak verilmiştir?</b>",
 ["Önce: I. İnönü Savaşı · Sonra: Sakarya Meydan Muharebesi", "Önce: Sakarya Meydan Muharebesi · Sonra: I. İnönü Savaşı",
  "Önce: Büyük Taarruz · Sonra: Londra Konferansı", "Önce: Sakarya Meydan Muharebesi · Sonra: Büyük Taarruz"], "A",
 "I. İnönü Ocak 1921, kongre Temmuz 1921, Sakarya Ağustos-Eylül 1921'dedir.",
 "Kongre (Temmuz 1921) ölçüt alınır.",
 "Cevap A.",
 {"B": "Ters sıralama: İki gelişmenin yeri değişmiş.", "C": "Kronoloji: Büyük Taarruz 1922'de, Londra Konferansı Şubat-Mart 1921'dedir.",
  "D": "Kronoloji: Sakarya kongreden sonradır."},
 kalip="", beceri="kronoloji", sira_sabit=True))

# 6 · K6 · eşleştirme · zor
S.append(Q("K6", "zor", "şema",
 "Yukarıda solda bazı tarihler, sağda eğitim alanındaki gelişmeler verilmiştir. Sağdaki gelişmelerden biri açıkta kalacaktır.\n\n<b>Tarihler ile gelişmeler nasıl eşleştirilmelidir?</b>",
 ["1-b, 2-a, 3-c", "1-a, 2-b, 3-c", "1-b, 2-a, 3-d", "1-c, 2-a, 3-b"], "A",
 "Maarif Vekâleti TBMM'nin ilk hükûmetiyle (Mayıs 1920) kuruldu; Maarif Kongresi Temmuz 1921'de toplandı; Tevhid-i Tedrisat Mart 1924'te kabul edildi.",
 "1 → b · 2 → a · 3 → c · d (Harf İnkılabı, 1928) açıkta.",
 "Cevap A.",
 {"B": "Kayma: Vekâlet ile kongre yer değiştirmiş.", "C": "Kronoloji: Harf İnkılabı 1928'dedir.", "D": "Kronoloji: Tevhid-i Tedrisat 1920'de değil, 1924'tedir."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Mayıs 1920", "Temmuz 1921", "Mart 1924"], ["Maarif Kongresi", "Maarif Vekâleti'nin kurulması", "Tevhid-i Tedrisat Kanunu", "Harf İnkılabı"]), baz="ITA833_V15"))

# 7 · K8 · kavram boşluk · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki kavram haritasında Maarif Kongresi ile ilgili bilgiler verilmiş, biri soru işaretiyle boş bırakılmıştır.\n\n<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Kadın ve erkek öğretmenler", "Heyet-i Temsiliye", "Misakımillî", "Saltanatın kaldırılması"], "A",
 "Kongreye Anadolu'nun çeşitli yerlerinden kadın ve erkek öğretmenler katılmıştır.",
 "Dallar: tarih, yer, gündem; eksik dal katılımcılar.",
 "Cevap A.",
 {"B": "Konu dışı: Heyet-i Temsiliye Sivas Kongresi'nde oluşturulmuştur.", "C": "Konu dışı: Misakımillî Mebusan Meclisi'nde kabul edilmiştir.",
  "D": "Kronoloji: Saltanat 1922'de kaldırılmıştır."},
 kalip="görselli", beceri="kavram",
 gorsel=kavram("Maarif Kongresi", ["16 Temmuz 1921", "Ankara", "?", "Millî eğitim programı"], fs=40), baz="ITA833_V09"))

# 8 · K9 · D/Y · kolay
S.append(Q("K9", "kolay", "metin",
 "I. Türk tarihinin okullarda öğretilmesi millî eğitime örnektir.\nII. Fen derslerinde deney yapılması çağdaş eğitime örnektir.\n"
 "III. Boş inançların okullarda öğretilmesi çağdaş eğitime örnektir.\nIV. Türkçenin öğretim dili olması millî eğitime örnektir.\n\n"
 "<b>Yukarıdaki ifadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - Y - D", "D - Y - Y - D", "D - D - D - D", "Y - D - Y - D"], "A",
 "Millî eğitim tarih, dil ve kültüre; çağdaş eğitim bilim ve akla dayanır. Boş inançlar çağdaş eğitimle bağdaşmaz.",
 "I D · II D · III Y · IV D.",
 "D - D - Y - D. Cevap A.",
 {"B": "Hatalı değerlendirme: Deney yapmak çağdaş eğitime örnektir.", "C": "Hatalı değerlendirme: Boş inançlar çağdaş eğitime aykırıdır.",
  "D": "Hatalı değerlendirme: Türk tarihinin öğretilmesi millî eğitime örnektir."},
 kalip="", beceri="doğru-yanlış", sira_sabit=True))

# 9 · K10 · kartlar hata · orta
S.append(Q("K10", "orta", "şema",
 "Bir öğrenci “Mustafa Kemal'in eğitim anlayışı” başlıklı panosu için yukarıdaki kartları hazırlamıştır.\n\n<b>Hangi numaralı kart bu panoya uygun değildir?</b>",
 ["I", "II", "III", "IV"], "C",
 "Mustafa Kemal ezberci eğitimi eski yöntemlerin bir kusuru saymıştır.",
 "I millî · II çağdaş · III ezber → uygun değil · IV millî (yabancı etkilerden uzak).",
 "III. Cevap C.",
 {"A": "Uygun: Millî kültüre dayanmak millî eğitimin özelliğidir.", "B": "Uygun: Bilimi esas almak çağdaş eğitimin özelliğidir.",
  "D": "Uygun: Yabancı etkilerden uzak durmak istenmiştir."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=kartlar(["Millî kültüre dayanır.", "Bilimi esas alır.", "Ezberi temel alır.", "Yabancı etkilerden uzaktır."], fs=44), baz="ITA833_V13"))

# 10 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "4", "5", "7"], "C",
 "Kongre Ankara'da toplanmış; Anadolu'nun farklı yerlerinden öğretmenler katılmış; Mustafa Kemal millî bir eğitim istemiştir.",
 "Kök Y → sağ kutu 'farklı yerlerden öğretmenler katıldı' D → c kutusu 'millî eğitim istedi' D → 5.",
 "5 numaralı çıkış. Cevap C.",
 {"A": "Hatalı değerlendirme: Kongrenin İstanbul'da ve 1920'de toplandığı doğru sanılmış.", "B": "Hatalı başlangıç: Kongrenin İstanbul'da toplandığı doğru sanılmış.",
  "D": "Hatalı değerlendirme: Öğretmenlerin farklı yerlerden geldiği yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Maarif Kongresi İstanbul'da toplanmıştır.",
             ["Kongre 1920'de toplanmıştır.", "Kongreye Anadolu'nun farklı yerlerinden öğretmenler katılmıştır."],
             ["Kongreye Sultan katılmıştır.", "Kongre Sevr'i görüşmüştür.",
              "Mustafa Kemal eğitimin millî olmasını istemiştir.", "Kongre savaş bittikten sonra toplanmıştır."]), baz="ITA833_V14"))

# 11 · K13 · görüş · orta
S.append(Q("K13", "orta", "şema",
 "Yukarıdaki balonlarda üç öğrencinin, Maarif Kongresi'nin bugünkü eğitime yansımalarıyla ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Can ve Emre", "Can ve Zeynep", "Yalnız Emre", "Can, Zeynep ve Emre"], "A",
 "Bugün okullarda Türkçe ve Türk tarihi okutulması millî, bilimsel yöntemlerin kullanılması çağdaş eğitim anlayışıyla ilişkilidir.",
 "Can (D) · Zeynep (Y) · Emre (D).",
 "Can ve Emre. Cevap A.",
 {"B": "Hatalı değerlendirme: Zeynep'in görüşü yanlıştır.", "C": "Eksik değerlendirme: Can'ın görüşü de doğrudur.",
  "D": "Hatalı değerlendirme: Kongrenin anlayışı bugünkü eğitimi etkilemiştir."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["can", "zeynep", "emre"], ["Türkçe ve Türk tarihi okutulması millî eğitimle ilgilidir.",
                                              "Kongrenin bugünkü eğitimle hiçbir bağı yoktur.", "Bilimsel yöntem kullanılması çağdaş eğitimle ilgilidir."], fs=36), baz="ITA833_V12"))

# 12 · Tip3c · bağlam · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğrenci şu yorumu yapmıştır: “Maarif Kongresi'nde savunulan millî eğitim anlayışı, Misakımillî'deki tam bağımsızlık anlayışıyla uyumludur.”\n\n"
 "<b>Öğrencinin bu yorumu yapabilmesi için aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["Misakımillî'de, millî gelişmeyi engelleyecek her türlü kısıtlamanın reddedildiğini", "Misakımillî'nin son Osmanlı Mebusan Meclisi'nde kabul edildiğini",
  "Kongrenin Ankara'da toplandığını", "Mustafa Kemal'in Sakarya'dan önce Başkomutan olduğunu"], "A",
 "Misakımillî tam bağımsızlığı esas alır; millî eğitim de kültürel alanda yabancı etkilerden uzak, bağımsız bir eğitimi amaçlar.",
 "Yorum iki şeyi karşılaştırıyor; Misakımillî'nin bağımsızlık anlayışının içeriği bilinmeli.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Kabul edildiği yer içeriği açıklamaz.", "C": "Doğru ama ilgisiz: Kongrenin yeri uyumu açıklamaz.",
  "D": "Doğru ama ilgisiz: Askerî bir bilgidir."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 13 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “TBMM Hükûmeti, eğitime kuruluşundan itibaren önem vermiştir.”\n\n<b>Aşağıdakilerden hangisi bu sonucu destekleyen bir kanıttır?</b>",
 ["TBMM'nin 1920'de kurduğu ilk hükûmette Maarif Vekâleti'nin yer alması", "Kongreye kadın öğretmenlerin katılması",
  "Yunan Kralı'nın 1921 yazında cepheye gelmesi", "Londra Konferansı'na TBMM heyetinin katılması"], "A",
 "TBMM'nin ilk hükûmetinde eğitimden sorumlu bir vekâlet bulunuyordu.",
 "Sonuç 'kuruluşundan itibaren' diyor; kanıt 1920'ye ait olmalı.",
 "Cevap A.",
 {"B": "İlgisiz: Kuruluş dönemini göstermez.", "C": "İlgisiz: Askerî bir gelişmedir.", "D": "İlgisiz: Diplomatik bir gelişmedir."},
 kalip="", beceri="kanıt değerlendirme"))

# 14 · S1 · gazete · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıda 1921 yazına ait temsilî bir gazete haberi verilmiştir.\n\n<b>Bu haberden aşağıdakilerden hangisi çıkarılabilir?</b>",
 ["Kongrede öğretmenlerin görüşlerine yer verildiği", "Kongrenin süresiz ertelendiği",
  "Kongreye yalnızca erkek öğretmenlerin katıldığı", "Kongrede barış antlaşmasının görüşüldüğü"], "A",
 "Haberde kadın ve erkek öğretmenlerin eğitim programını tartıştığı, görüşlerini sunduğu anlatılıyor.",
 "Manşet: 'Kongrede öğretmenlerin sesi' · 'görüşlerini sunuyor'.",
 "Cevap A.",
 {"B": "Habere aykırı: Kongre toplanmıştır.", "C": "Habere aykırı: Kadın öğretmenler de vardır.", "D": "Haberde yok: Gündem eğitimdir."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=gazete(["KONGREDE ÖĞRETMENLERİN SESİ", "Kadın ve erkek öğretmenler eğitim programını tartışıyor",
                "Öğretmenler, Anadolu çocuklarının millî ve çağdaş bir eğitim alması için görüşlerini sunuyor."], parca_adi="kitap_acik", yukseklik=160), baz="belge:gazete"))

# 15 · S3 · harf kodu · orta
S.append(Q("S3", "orta", "şema",
 "Yukarıdaki tabloda her ifadenin başında bir harf verilmiştir. Doğru olan ifadelerin harfleri, tablodaki sırayla yan yana yazılacaktır.\n\n<b>Buna göre aşağıdakilerden hangisi elde edilir?</b>",
 ["KALEM", "KAZLEM", "KALE", "AZLEM"], "A",
 "Kongre 1921'de toplandı; açılışı Mustafa Kemal yaptı; Sakarya'dan önce toplandı; millî eğitim savunuldu; kadın öğretmenler katıldı; eski yöntemler eleştirildi.",
 "K (D) · A (D) · Z (Y) · L (D) · E (D) · M (D) → KALEM.",
 "KALEM. Cevap A.",
 {"B": "Hatalı değerlendirme: Kongrenin Sakarya'dan sonra toplandığı doğru sanılmış.", "C": "Hatalı değerlendirme: Son ifade yanlış sanılmış.",
  "D": "Hatalı değerlendirme: İlk ifade yanlış, üçüncü ifade doğru sanılmış."},
 kalip="görselli", beceri="kodlama", sira_sabit=True,
 gorsel=tablo(["Harf", "İfade"], [["K", "Kongre 1921'de toplandı."], ["A", "Kongrenin açılışını Mustafa Kemal yaptı."], ["Z", "Kongre Sakarya zaferinden sonra toplandı."],
                                  ["L", "Kongrede millî eğitim anlayışı savunuldu."], ["E", "Kongreye kadın öğretmenler de katıldı."],
                                  ["M", "Mustafa Kemal eski eğitim yöntemlerini eleştirdi."]], fs=32), baz="ITA833_V11"))

set_yaz(K, 6, S)
