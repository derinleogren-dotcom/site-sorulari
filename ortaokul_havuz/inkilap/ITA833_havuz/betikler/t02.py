from o833 import *
S = []

# 1 · H1 · harita · kolay
S.append(Q("H1", "kolay", "şema",
 "Yukarıdaki haritada, Maarif Kongresi'ne katılan öğretmenlerin geldiği yerlerden bazıları ve kongrenin toplandığı şehre yolculukları temsilî olarak oklarla gösterilmiştir.\n\n"
 "<b>Haritaya göre Maarif Kongresi ile ilgili aşağıdakilerden hangisi söylenebilir?</b>",
 ["Kongreye Anadolu'nun farklı bölgelerinden katılım olmuştur.", "Kongre İstanbul'da toplanmıştır.",
  "Kongreye yalnızca Ankara'daki öğretmenler katılmıştır.", "Kongre, Batı Anadolu'daki bir şehirde toplanmıştır."], "A",
 "Kongreye Anadolu'nun dört bir yanından gelen kadın ve erkek öğretmenler katılmıştır.",
 "Oklar Karadeniz, Doğu ve İç Anadolu'dan Ankara'ya yöneliyor.",
 "Cevap A.",
 {"B": "Harita okuma: Okların ulaştığı şehir Ankara'dır.", "C": "Harita okuma: Oklar farklı şehirlerden geliyor.",
  "D": "Harita okuma: Ankara İç Anadolu'dadır."},
 kalip="görselli", beceri="harita okuma",
 gorsel=ankaraya(["Kastamonu", "Erzurum", "Konya"]), baz="harita:tr"))

# 2 · K1 · öncüllü · zor
S.append(Q("K1", "zor", "metin",
 "Mustafa Kemal'in 1922 yılında yaptığı iki konuşmadan sadeleştirilmiş bölümler şunlardır:\n"
 "• “Hükûmetin en verimli ve en önemli görevi eğitim işleridir.” (TBMM'de)\n"
 "• “Ordularımızın kazandığı zafer, asıl zafer için yalnızca zemin hazırlamıştır. Asıl zaferi siz öğretmenler kazanacaksınız.” (Öğretmenlere)\n\n"
 "Bu sözlere göre,\nI. Mustafa Kemal askerî zaferin kalıcı olmasını eğitime bağlamıştır.\nII. Mustafa Kemal'e göre öğretmenler ordunun yerine cephede savaşmalıdır.\n"
 "III. Eğitim, devletin öncelikli görevleri arasında görülmüştür.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "I, II ve III"], "C",
 "Mustafa Kemal eğitimi devletin en önemli görevi saymış; askerî zaferin ancak eğitimle tamamlanacağını söylemiştir.",
 "I: 'zemin hazırlamıştır, asıl zafer' · III: 'en önemli görevi' · II: Öğretmenlerin zaferi cephede değil eğitim alanındadır.",
 "I ve III. Cevap C.",
 {"A": "Eksik çıkarım: III de ilk sözden çıkarılabilir.", "B": "Yanlış yorum: 'Asıl zafer' mecazidir; öğretmenlerin cepheye gitmesi kastedilmemiştir.",
  "D": "Yanlış yorum: II sözlerden çıkarılamaz."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · iki panel · orta
S.append(Q("K2", "orta", "resim",
 "Yukarıdaki görselde aynı günlerde yaşanan iki durum temsilî olarak canlandırılmıştır. Solda cephede nöbet tutan bir asker, sağda Ankara'da bir eğitim toplantısında konuşan bir öğretmen görülmektedir.\n\n"
 "<b>Görseldeki iki durumun aynı günlerde yaşanması Mustafa Kemal'in hangi anlayışını yansıtır?</b>",
 ["Askerî mücadele ile eğitim çalışmalarının birlikte yürütülmesi", "Eğitimin savaş bitene kadar durdurulması",
  "Öğretmenlerin eğitimi bırakıp cepheye gönderilmesi", "Okulların askerî amaçla kullanılması"], "A",
 "Maarif Kongresi Temmuz 1921'de Kütahya-Eskişehir Savaşları sürerken toplanmıştır.",
 "Sol panel: Temmuz 1921 · Cephe. Sağ panel: Temmuz 1921 · Maarif Kongresi. Tarih aynı.",
 "Cevap A.",
 {"B": "Ters yorum: Eğitim durdurulmamış, kongre toplanmıştır.", "C": "Görselde yok: Öğretmen cephede değil, eğitim toplantısındadır.",
  "D": "Görselde yok: Okulun askerî amaçla kullanıldığına dair bir öğe yoktur."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=cephe_okul("Temmuz 1921 · Cephe", "Temmuz 1921 · Maarif Kongresi"), baz="ITA833_V02"))

# 4 · K3 · olumsuz · orta · uzun şıklı
S.append(Q("K3", "orta", "metin",
 "Mustafa Kemal, Maarif Kongresi'nde millî bir eğitim programı hazırlanması gerektiğini söylemiştir.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in savunduğu millî eğitim anlayışının bir özelliği değildir?</b>",
 ["Türk dilini, tarihini ve kültürünü eğitimin merkezine alması", "Milletin kendi değerlerine bağlı nesiller yetiştirmeyi amaçlaması",
  "Eski devrin boş inançlarından uzak bir kültür oluşturmayı hedeflemesi", "Eğitim programlarının yabancı devletlerin isteklerine göre düzenlenmesini öngörmesi"], "D",
 "Millî eğitim, millî karakter ve tarihe uygun, boş inançlardan ve yabancı etkilerden uzak bir eğitimdir.",
 "A, B, C millî eğitimin özelliğidir. D, yabancı etkiye açık olmayı ifade eder.",
 "D. Cevap D.",
 {"A": "Özelliktir: Dil, tarih ve kültür millî eğitimin temelidir.", "B": "Özelliktir: Millî değerlere bağlı nesiller amaçlanmıştır.",
  "C": "Özelliktir: Mustafa Kemal boş inançlardan uzak bir eğitim istemiştir."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · grafik hesaplama · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki grafikte bazı gelişmelerin, TBMM'nin açılışından (Nisan 1920) kaç ay sonra yaşandığı gösterilmiştir.\n\n"
 "<b>Grafiğe göre Maarif Kongresi ile Büyük Taarruz arasında yaklaşık kaç ay vardır?</b>",
 ["1", "7", "13", "15"], "C",
 "Maarif Kongresi Temmuz 1921'de, Büyük Taarruz Ağustos 1922'de yapılmıştır.",
 "Büyük Taarruz 28 - Maarif Kongresi 15 = 13 ay.",
 "13 ay. Cevap C.",
 {"A": "Yanlış çubuk: Kongre ile Sakarya arası alınmış.", "B": "Yanlış çubuk: I. İnönü ile Sakarya arası alınmış.",
  "D": "Yanlış işlem: Kongrenin kendi değeri cevap sanılmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=cubuk(["I. İnönü", "Maarif\nKongresi", "Sakarya", "Büyük\nTaarruz"], [9, 15, 16, 28], "TBMM'nin açılışından sonra geçen ay",
              baslik="TBMM'nin açılışından sonraki bazı gelişmeler", ylim=(0, 32)), baz="grafik"))

# 6 · K5 · çok sütunlu · orta · bağlam
S.append(Q("K5", "orta", "metin",
 "1921 yazında Maarif Kongresi'ne katılan bir öğretmen, kongre dönüşünde okulunda bazı değişiklikler yapmayı planlamıştır. "
 "Öğretmen planını hazırlarken Mustafa Kemal'in kongrede vurguladığı millî ve çağdaş eğitim anlayışını esas almıştır.\n\n"
 "<b>Aşağıdakilerin hangisinde, öğretmenin planına uygun olarak millî ve çağdaş eğitim anlayışına birer örnek doğru verilmiştir?</b>",
 ["Millî: Türk tarihinin öğretilmesi · Çağdaş: Deney ve gözleme dayalı öğretim", "Millî: Deney ve gözleme dayalı öğretim · Çağdaş: Türk tarihinin öğretilmesi",
  "Millî: Ezbere dayalı öğretim · Çağdaş: Türkçenin öğretilmesi", "Millî: Yabancı kültürün öğretilmesi · Çağdaş: Boş inançların öğretilmesi"], "A",
 "Millî eğitim millî tarih ve kültüre, çağdaş eğitim bilim ve akla (deney, gözlem) dayanır.",
 "Millî → tarih, dil, kültür · Çağdaş → bilim, deney, gözlem, uygulama.",
 "Cevap A.",
 {"B": "Yer değiştirme: Örnekler ters sütunlara konmuş.", "C": "Hatalı örnek: Ezber eski yöntemlerin özelliğidir.",
  "D": "Ters örnek: İkisi de Mustafa Kemal'in istemediği uygulamalardır."},
 kalip="bağlam", beceri="sınıflama", baglam=True, sira_sabit=True))

# 7 · K6 · eşleştirme · zor
S.append(Q("K6", "zor", "şema",
 "Yukarıda solda Mustafa Kemal'in eğitimle ilgili sadeleştirilmiş sözleri, sağda bu sözlerin vurguladığı düşünceler verilmiştir. Sağdaki düşüncelerden biri açıkta kalacaktır.\n\n"
 "<b>Sözler ile düşünceler nasıl eşleştirilmelidir?</b>",
 ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-d, 2-a, 3-b"], "A",
 "Öğretmenlerin 'asıl zaferi' kazanacağı sözü öğretmenin rolünü; 'en önemli görev' sözü eğitimin devlet için önceliğini; 'millî karakterimize uygun' sözü millî eğitimi vurgular.",
 "1 → c · 2 → a · 3 → b · d açıkta.",
 "Cevap A.",
 {"B": "Kayma: İlk iki söz yer değiştirmiş.", "C": "Kayma: Son iki söz yer değiştirmiş.",
  "D": "Hatalı eşleşme: Mustafa Kemal eğitimin yalnız şehirlerde yapılmasını savunmamıştır."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["“Asıl zaferi siz öğretmenler kazanacaksınız.”", "“Hükûmetin en önemli görevi eğitim işleridir.”", "“Eğitim programımız millî karakterimize uygun olmalıdır.”"],
                 ["Eğitimin devlet için önceliği", "Millî eğitim", "Öğretmenin toplumdaki rolü", "Eğitimin yalnız şehirlerde yapılması"], fs=32), baz="ITA833_V15"))

# 8 · K8 · zaman şeridi boşluk · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki zaman şeridinde Millî Mücadele dönemine ait bazı gelişmeler verilmiş, eğitimle ilgili bir gelişme soru işaretiyle boş bırakılmıştır.\n\n"
 "<b>Boş bırakılan yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Maarif Kongresi", "Tevhid-i Tedrisat Kanunu", "Harf İnkılabı", "Erzurum Kongresi"], "A",
 "Maarif Kongresi Temmuz 1921'de, I. İnönü ile Sakarya arasında toplanmıştır.",
 "Boşluk Temmuz 1921'de: I. İnönü (Ocak 1921) ile Sakarya (Ağustos 1921) arası.",
 "Cevap A.",
 {"B": "Kronoloji: Tevhid-i Tedrisat 1924'tedir.", "C": "Kronoloji: Harf İnkılabı 1928'dedir.", "D": "Kronoloji ve konu: Erzurum Kongresi 1919'dadır."},
 kalip="görselli", beceri="kronoloji",
 gorsel=zaman(["Nisan 1920\nTBMM açıldı", "Ocak 1921\nI. İnönü", "Temmuz 1921\n?", "Ağustos 1921\nSakarya", "Ağustos 1922\nBüyük Taarruz"], isaretli=2), baz="ITA833_V17"))

# 9 · K9 · kartlar D/Y · orta
S.append(Q("K9", "orta", "şema",
 "Yukarıdaki kartlarda Maarif Kongresi ile ilgili ifadeler verilmiştir.\n\n<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - Y - D", "D - Y - Y - D", "D - D - D - Y", "Y - D - Y - D"], "A",
 "Kongre Ankara'da TBMM Hükûmeti'nin girişimiyle, Kütahya-Eskişehir Savaşları sürerken toplandı; Mustafa Kemal eski eğitim yöntemlerini eleştirdi.",
 "I D · II D · III Y (İstanbul Hükûmeti'nin değil TBMM Hükûmeti'nin girişimi) · IV D.",
 "D - D - Y - D. Cevap A.",
 {"B": "Hatalı değerlendirme: Mustafa Kemal eski yöntemleri eleştirmiştir.", "C": "Ters değerlendirme: III ve IV karıştırılmış.",
  "D": "Hatalı değerlendirme: Kongre Ankara'da toplanmıştır."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=kartlar(["Kongre Ankara'da toplandı.", "Mustafa Kemal açılışta eski eğitim yöntemlerini eleştirdi.",
                 "Kongre İstanbul Hükûmeti'nin izniyle toplandı.", "Kongre Kütahya-Eskişehir Savaşları sürerken toplandı."], fs=40), baz="ITA833_V13"))

# 10 · K10 · hata bulma · kolay
S.append(Q("K10", "kolay", "şema",
 "Bir öğrenci Maarif Kongresi ile ilgili ödev notlarını yukarıdaki gibi hazırlamıştır.\n\n<b>Öğrencinin notlarındaki numaralı bilgilerden hangisi yanlıştır?</b>",
 ["I", "II", "III", "IV"], "D",
 "Harf İnkılabı 1928'de yapılmıştır; kongreden yedi yıl sonradır.",
 "I, II, III doğru. IV: 'hemen sonra' yanlış; 1921 → 1928.",
 "IV. Cevap D.",
 {"A": "Doğru bilgi: Kongre 1921 yazında toplanmıştır.", "B": "Doğru bilgi: Ertelenmesine izin verilmemiştir.",
  "C": "Doğru bilgi: Savunulan anlayış millî ve çağdaştır."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=notlar("Ödev notlarım: Maarif Kongresi", ["Kongre 1921 yazında toplandı.", "Mustafa Kemal kongrenin ertelenmesine izin vermedi.",
                                                  "Kongrede savunulan eğitim anlayışı millî ve çağdaştı.", "Kongreden hemen sonra Harf İnkılabı yapıldı."]), baz="notlar"))

# 11 · K13 · görüş · kolay
S.append(Q("K13", "kolay", "şema",
 "Yukarıdaki balonlarda üç öğrencinin millî ve çağdaş eğitim ile ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Defne ve Emre", "Ali ve Defne", "Yalnız Emre", "Ali, Defne ve Emre"], "A",
 "Çağdaş eğitim akıl ve bilime dayanır; millî eğitim Türk kültürünü yaşatmayı amaçlar. Millî eğitim bilimi dışlamaz.",
 "Ali (Y) · Defne (D) · Emre (D).",
 "Defne ve Emre. Cevap A.",
 {"B": "Hatalı değerlendirme: Ali'nin görüşü yanlıştır.", "C": "Eksik değerlendirme: Defne'nin görüşü de doğrudur.",
  "D": "Hatalı değerlendirme: Millî eğitim bilimi dışlamaz; millî ve çağdaş birlikte savunulmuştur."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["ali", "defne", "emre"], ["Millî eğitim, bilimi dışarıda bırakır.", "Çağdaş eğitim, aklı ve bilimi esas alır.",
                                            "Millî eğitim, Türk kültürünü yaşatmayı amaçlar."], fs=36), baz="ITA833_V12"))

# 12 · Tip3d · düzeltme · zor
S.append(Q("Tip3d", "zor", "metin",
 "Bir öğrenci defterine şu cümleyi yazmıştır: “Maarif Kongresi, Sakarya Meydan Muharebesi sürerken Ankara'da toplanmıştır.”\n\n"
 "<b>Bu cümlenin doğru olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“Sakarya Meydan Muharebesi” yerine “Kütahya-Eskişehir Savaşları” yazılmalıdır.", "“Ankara'da” yerine “Sivas'ta” yazılmalıdır.",
  "“Sakarya Meydan Muharebesi” yerine “I. İnönü Savaşı” yazılmalıdır.", "“sürerken” yerine “sona erdikten sonra” yazılmalıdır."], "A",
 "Kongre 16 Temmuz 1921'de, Kütahya-Eskişehir Savaşları (10-24 Temmuz) sürerken toplanmıştır.",
 "Yer doğru; hata savaşın adında. Sakarya Ağustos-Eylül 1921'dedir.",
 "Cevap A.",
 {"B": "Yeni hata: Kongre Ankara'da toplanmıştır.", "C": "Yeni hata: I. İnönü Ocak 1921'dedir.",
  "D": "Yeni hata: Sakarya Eylül 1921'de bitmiştir; kongre ondan önce toplanmıştır."},
 kalip="", beceri="düzeltme"))

# 13 · Tip3k · kanıt · kolay
S.append(Q("Tip3k", "kolay", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “Maarif Kongresi, kadınların da eğitim hayatında söz sahibi olabildiğini göstermiştir.”\n\n"
 "<b>Aşağıdakilerden hangisi bu sonucu destekleyen bir kanıttır?</b>",
 ["Kongreye kadın öğretmenlerin de katılması", "Kongrenin Ankara'da toplanması",
  "Kongrenin savaş sürerken toplanması", "Kongrede eski eğitim yöntemlerinin eleştirilmesi"], "A",
 "Kongreye kadın ve erkek öğretmenler birlikte katılmıştır.",
 "Sonuç kadınların katılımıyla ilgilidir.",
 "Cevap A.",
 {"B": "İlgisiz: Yer bilgisi kadınların katılımını göstermez.", "C": "İlgisiz: Zamanlama kadınların rolünü göstermez.",
  "D": "İlgisiz: Eğitim anlayışıyla ilgilidir, katılımcılarla değil."},
 kalip="", beceri="kanıt değerlendirme"))

# 14 · S1 · gazete · orta (olumsuz)
S.append(Q("S1", "orta", "belge",
 "Yukarıda 1921 yazına ait temsilî bir gazete haberi verilmiştir.\n\n<b>Bu habere göre aşağıdakilerden hangisi söylenemez?</b>",
 ["Kongrenin savaş sürerken açıldığı", "Kongreye farklı yerlerden öğretmen geldiği",
  "Kongrede eğitim programının görüşüleceği", "Kongre kararlarının bütün okullarda hemen uygulandığı"], "D",
 "Haberde kongrenin açıldığı, katılımcılar ve gündem var; kararların uygulandığına dair bilgi yok.",
 "Manşet: kongre açıldı · alt başlık: öğretmenler Anadolu'nun dört bir yanından · metin: cephede çarpışmalar sürerken, eğitim programı görüşülecek.",
 "D. Cevap D.",
 {"A": "Söylenebilir: 'Cephede çarpışmalar sürerken açılan'.", "B": "Söylenebilir: 'Anadolu'nun dört bir yanından'.",
  "C": "Söylenebilir: 'millî eğitim programı görüşülecek'."},
 kalip="görselli", beceri="belge yorumlama", kok_tipi="olumsuz",
 gorsel=gazete(["ANKARA'DA MAARİF KONGRESİ AÇILDI", "Öğretmenler Anadolu'nun dört bir yanından geldi",
                "Cephede çarpışmalar sürerken açılan kongrede millî eğitim programı görüşülecek."], parca_adi="kitap_yigini", yukseklik=260), baz="belge:gazete"))

# 15 · S3 · kodlama · zor
S.append(Q("S3", "zor", "şema",
 "Yukarıdaki tabloda her ifadenin başında bir harf verilmiştir. Doğru olan ifadelerin harfleri, tablodaki sırayla yan yana yazılacaktır.\n\n"
 "<b>Buna göre aşağıdaki harf dizilerinden hangisi elde edilir?</b>",
 ["OKUL", "OKTUL", "MOKUL", "OKU"], "A",
 "Kongre 1921'de Ankara'da toplandı; kadın öğretmenler de katıldı; açılışı Mustafa Kemal yaptı; ertelenmedi; millî eğitim programı görüşüldü.",
 "O (D) · M (Y: 1921) · K (D) · U (D) · T (Y: ertelenmedi) · L (D) → OKUL.",
 "OKUL. Cevap A.",
 {"B": "Hatalı değerlendirme: Kongrenin ertelendiği doğru sanılmış.", "C": "Hatalı değerlendirme: Kongrenin 1919'da toplandığı doğru sanılmış.",
  "D": "Eksik değerlendirme: Son ifade de doğrudur."},
 kalip="görselli", beceri="kodlama", sira_sabit=True,
 gorsel=tablo(["Harf", "İfade"], [["O", "Maarif Kongresi Ankara'da toplandı."], ["M", "Kongre 1919 yılında toplandı."],
                                  ["K", "Kongreye kadın öğretmenler de katıldı."], ["U", "Kongrenin açılışını Mustafa Kemal yaptı."],
                                  ["T", "Kongre, savaş nedeniyle ertelendi."], ["L", "Kongrede millî eğitim programı görüşüldü."]], fs=32), baz="ITA833_V11"))

set_yaz(K, 2, S)
