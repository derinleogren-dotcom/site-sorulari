from o833 import *
S = []

# 1 · H1 · harita · orta
S.append(Q("H1", "orta", "şema",
 "Maarif Kongresi 16 Temmuz 1921'de toplandığında Batı Cephesi'nde Kütahya-Eskişehir Savaşları sürüyordu.\n\n"
 "<b>Yukarıdaki haritada numaralandırılan yerlerden hangisi kongrenin toplandığı şehri, hangileri o günlerde savaşların sürdüğü yerleri göstermektedir?</b>",
 ["Kongre: I · Savaş bölgesi: II, III ve IV", "Kongre: II · Savaş bölgesi: I, III ve IV", "Kongre: I · Savaş bölgesi: yalnız II", "Kongre: IV · Savaş bölgesi: I ve II"], "A",
 "Kongre Ankara'da toplandı. Aynı günlerde Kütahya-Eskişehir Savaşları'nda Afyon, Kütahya ve Eskişehir çevresinde çarpışmalar oluyordu.",
 "I Ankara · II Eskişehir · III Kütahya · IV Afyon. Kütahya-Eskişehir Savaşları bu üç şehrin bulunduğu bölgede yapıldı.",
 "Kongre I; savaş bölgesi II, III ve IV. Cevap A.",
 {"B": "Yer hatası: Kongre Eskişehir'de değil, Ankara'da toplanmıştır.", "C": "Eksik bilgi: Kütahya ve Afyon da bu savaşların yapıldığı bölgededir.",
  "D": "Yer hatası: Ankara savaş bölgesi değildir; kongre Ankara'da toplanmıştır."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=cephe_haritasi([("I", S_["Ankara"], "Ankara"), ("II", S_["Eskişehir"], "Eskişehir"), ("III", S_["Kütahya"], "Kütahya"), ("IV", S_["Afyon"], "Afyon")]), baz="harita:yakin"))

# 2 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "Maarif Kongresi, Yunan ordusunun Batı Cephesi'nde ilerlediği günlerde toplanacaktı. Bazı yöneticiler kongrenin ertelenmesini önerdi. "
 "Mustafa Kemal ise kongrenin ertelenmesine izin vermedi ve cepheden gelerek kongrenin açılış konuşmasını yaptı.\n\n"
 "Bu bilgilere göre,\nI. Mustafa Kemal eğitimi savaş kadar önemli bir alan olarak görmüştür.\nII. Kongrede alınan kararlar cephedeki savaşın sonucunu doğrudan belirlemiştir.\n"
 "III. Mustafa Kemal Millî Mücadele'yi yalnızca askerî bir mücadele olarak görmemiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C",
 "Kongrenin savaşın en zor günlerinde ertelenmeden toplanması, Mustafa Kemal'in eğitime verdiği önemi ve mücadelenin kültürel boyutunu gösterir.",
 "I: Ertelenmeye izin verilmemesi. III: Askerî mücadele sürerken eğitim için kongre toplanması. II: Metinde kongrenin savaşı etkilediğine dair bilgi yok.",
 "I ve III. Cevap C.",
 {"A": "Eksik çıkarım: III de metinden çıkarılabilir.", "B": "Desteklenmeyen yargı: Kongrenin savaşın sonucunu belirlediğine dair bilgi yoktur.",
  "D": "Desteklenmeyen yargı: II metinden çıkarılamaz; I seçilmemiş."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde, Anadolu'nun çeşitli yerlerinden gelen kadın ve erkek öğretmenlerin katıldığı bir toplantı temsilî olarak canlandırılmıştır. "
 "Toplantıda millî bir eğitim programının nasıl olması gerektiği görüşülmüştür.\n\n<b>Görselde canlandırılan toplantı aşağıdakilerden hangisidir?</b>",
 ["Maarif Kongresi", "Sivas Kongresi", "Erzurum Kongresi", "İzmir İktisat Kongresi"], "A",
 "Maarif Kongresi Temmuz 1921'de Ankara'da öğretmenlerin katılımıyla toplanmış, eğitim konularını görüşmüştür.",
 "Görsel: Ankara · Temmuz 1921; kürsü, bayrak, kadın ve erkek öğretmenler.",
 "Cevap A.",
 {"B": "Kronoloji ve konu: Sivas Kongresi 1919'da toplanmış, Millî Mücadele'nin siyasi kararlarını almıştır.",
  "C": "Kronoloji ve konu: Erzurum Kongresi 1919'da Doğu Anadolu temsilcileriyle toplanmıştır.",
  "D": "Kronoloji ve konu: İzmir İktisat Kongresi 1923'te ekonomi konularını görüşmüştür."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=kongre("Ankara · Temmuz 1921"), baz="ITA833_V01"))

# 4 · K3 · olumsuz · zor · uzun şıklı
S.append(Q("K3", "zor", "metin",
 "Mustafa Kemal, Yunan ordusunun Ankara'ya doğru ilerlediği Temmuz 1921'de Maarif Kongresi'ni toplamış ve açılış konuşmasında millî bir eğitim programının gerekliliğini anlatmıştır.\n\n"
 "<b>Bu durum Mustafa Kemal ile ilgili aşağıdakilerden hangisini göstermez?</b>",
 ["Eğitimi, kalıcı bağımsızlık için gerekli bir alan olarak gördüğünü", "Millî Mücadele'yi kültürel alanda da sürdürmek istediğini",
  "Cephedeki savaşı ikinci plana bırakarak bütün gücünü eğitime ayırdığını", "Yeni devletin eğitim anlayışını savaş sürerken belirlemeye başladığını"], "C",
 "Mustafa Kemal askerî mücadeleyi sürdürürken eğitimi de ihmal etmemiştir; kongre savaşın yerine değil, savaşla birlikte yürütülen bir çalışmadır.",
 "A, B, D kongreden çıkarılabilir. C 'savaşı ikinci plana bırakma' anlamı taşır; Mustafa Kemal cepheden gelip yeniden cepheyle ilgilenmiştir.",
 "C. Cevap C.",
 {"A": "Gösterir: Eğitim geleceğe yönelik bir bağımsızlık meselesi olarak görülmüştür.", "B": "Gösterir: Mücadelenin kültürel boyutu vardır.",
  "D": "Gösterir: Eğitim programı savaş sürerken tartışılmıştır."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · grafik hesaplama · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki zaman çubuklarında 1921 yazındaki bazı gelişmeler gösterilmiştir.\n\n"
 "<b>Grafiğe göre Maarif Kongresi'nin açılışından Sakarya Meydan Muharebesi'nin başlamasına kadar yaklaşık kaç hafta geçmiştir?</b>",
 ["1", "3", "5", "8"], "C",
 "Maarif Kongresi 16 Temmuz 1921'de açıldı; Sakarya Meydan Muharebesi 23 Ağustos 1921'de başladı.",
 "16 Temmuz → 23 Ağustos: 15 + 23 = 38 gün ≈ 5 hafta.",
 "5 hafta. Cevap C.",
 {"A": "Yanlış aralık: Kongre ile Kütahya-Eskişehir'in sonu arası alınmış.", "B": "Hesap hatası: Ay sonları eksik sayılmış.",
  "D": "Yanlış aralık: Sakarya'nın bitişi (13 Eylül) alınmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=gantt(["Kütahya-Eskişehir\n(10-24 Tem)", "Maarif Kongresi\naçılışı (16 Tem)", "Sakarya\n(23 Ağu-13 Eyl)"],
              [(yil(7, 10), yil(7, 24)), (yil(7, 16), yil(7, 17.5)), (yil(8, 23), yil(9, 13))],
              [(yil(7, 1), "1 Tem"), (yil(7, 15), "15 Tem"), (yil(8, 1), "1 Ağu"), (yil(8, 15), "15 Ağu"), (yil(9, 1), "1 Eyl"), (yil(9, 15), "15 Eyl")],
              baslik="1921 yazında gelişmeler"), baz="grafik"))

# 6 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda Maarif Kongresi ile ilgili sorular, sağda bilgiler verilmiştir. Sağdaki bilgilerden biri açıkta kalacaktır.\n\n<b>Sorular ile bilgiler nasıl eşleştirilmelidir?</b>",
 ["1-a, 2-b, 3-c", "1-d, 2-b, 3-c", "1-a, 2-c, 3-b", "1-b, 2-a, 3-c"], "A",
 "Maarif Kongresi 16 Temmuz 1921'de Ankara'da kadın ve erkek öğretmenlerin katılımıyla toplanmıştır.",
 "1 Nerede? → a Ankara · 2 Ne zaman? → b 16 Temmuz 1921 · 3 Kimler katıldı? → c Kadın ve erkek öğretmenler · d Sivas açıkta.",
 "Cevap A.",
 {"B": "Yer hatası: Sivas, 1919'daki kongrenin yeridir.", "C": "Kayma: Tarih ile katılımcılar yer değiştirmiş.", "D": "Kayma: Yer ile tarih yer değiştirmiş."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Nerede toplandı?", "Ne zaman toplandı?", "Kimler katıldı?"], ["Ankara", "16 Temmuz 1921", "Kadın ve erkek öğretmenler", "Sivas"]), baz="ITA833_V15"))

# 7 · K7 · sıralama · orta
S.append(Q("K7", "orta", "metin",
 "I. Maarif Kongresi'nin toplanması\nII. I. İnönü Savaşı\nIII. Sakarya Meydan Muharebesi\nIV. TBMM'nin açılması\n\n"
 "<b>Yukarıdaki gelişmelerin kronolojik sıralanışı aşağıdakilerden hangisidir?</b>",
 ["IV - II - I - III", "II - IV - I - III", "IV - I - II - III", "IV - II - III - I"], "A",
 "TBMM 23 Nisan 1920'de açıldı; I. İnönü Ocak 1921, Maarif Kongresi Temmuz 1921, Sakarya Ağustos-Eylül 1921'dedir.",
 "Nisan 1920 → Ocak 1921 → Temmuz 1921 → Ağustos 1921.",
 "Cevap A.",
 {"B": "Kronoloji: I. İnönü TBMM'nin açılmasından sonradır.", "C": "Kronoloji: Maarif Kongresi I. İnönü'den sonradır.",
  "D": "Kronoloji: Maarif Kongresi Sakarya'dan önce toplanmıştır."},
 kalip="", beceri="kronoloji", sira_sabit=True))

# 8 · K8 · kavram haritası boşluk · orta
S.append(Q("K8", "orta", "şema",
 "Yukarıdaki kavram haritasında Mustafa Kemal'in savunduğu eğitim anlayışının özellikleri verilmiş, biri soru işaretiyle boş bırakılmıştır.\n\n"
 "<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Hayata ve uygulamaya dönük bilgi verir.", "Yalnızca ezbere dayalı öğretim yapar.", "Eğitimi toplumun bir kesimine ayırır.", "Eski devrin boş inançlarını korur."], "A",
 "Millî ve çağdaş eğitim; millî kültüre dayanır, bilimi esas alır, hayata dönük ve uygulamalıdır.",
 "Diğer dallar: tarih-kültür (millî), bilim-akıl (çağdaş), yabancı etkilerden uzak (millî). Eksik dal çağdaş eğitimin bir özelliği olmalı.",
 "Cevap A.",
 {"B": "Ters özellik: Ezbere dayalı eğitim eski yöntemlerin özelliğidir.", "C": "Ters özellik: Çağdaş eğitim herkese açıktır.",
  "D": "Ters özellik: Mustafa Kemal boş inançlardan uzak bir eğitim istemiştir."},
 kalip="görselli", beceri="kavram",
 gorsel=kavram("Millî ve çağdaş eğitim", ["Tarihe ve kültüre dayanır.", "Bilim ve akıl esastır.", "?", "Yabancı etkilerden uzaktır."], fs=40), baz="ITA833_V09"))

# 9 · K9 · D/Y · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki not kâğıdında Maarif Kongresi ile ilgili ifadeler verilmiştir.\n\n<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - Y - D - Y", "D - D - D - Y", "D - Y - D - D", "Y - Y - D - Y"], "A",
 "Kongre 16 Temmuz 1921'de Ankara'da toplandı; kadın ve erkek öğretmenler katıldı; açılışı Mustafa Kemal yaptı; Sakarya'dan önce toplandı.",
 "I D · II Y (kadın öğretmenler de katıldı) · III D · IV Y (Sakarya Ağustos 1921'de başladı).",
 "D - Y - D - Y. Cevap A.",
 {"B": "Hatalı değerlendirme: Kongreye kadın öğretmenler de katılmıştır.", "C": "Kronoloji: Kongre Sakarya'dan önce toplanmıştır.",
  "D": "Hatalı değerlendirme: Kongrenin yeri ve tarihi doğrudur."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=notlar("Maarif Kongresi", ["16 Temmuz 1921'de Ankara'da toplandı.", "Kongreye yalnızca erkek öğretmenler katıldı.",
                                   "Açılış konuşmasını Mustafa Kemal yaptı.", "Kongre, Sakarya zaferinden sonra toplandı."]), baz="notlar"))

# 10 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "2", "4", "6"], "B",
 "Kongre Ankara'da, Yunan ordusu ilerlerken toplandı. Mustafa Kemal kongrenin ertelenmesine izin vermedi.",
 "Kök D → sol kutu 'Yunan ordusu ilerlerken toplandı.' D → a kutusu 'Mustafa Kemal ertelenmesini istedi.' Y → 2.",
 "2 numaralı çıkış. Cevap B.",
 {"A": "Hatalı değerlendirme: Mustafa Kemal'in kongreyi ertelemek istediği doğru sanılmış.",
  "C": "Hatalı değerlendirme: Kongrenin savaş sürerken toplandığı yanlış sanılmış.",
  "D": "Hatalı başlangıç: Kongrenin Ankara'da toplandığı yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Maarif Kongresi Ankara'da toplanmıştır.",
             ["Kongre, Yunan ordusu ilerlerken toplanmıştır.", "Kongre, İstanbul Hükûmeti'nin çağrısıyla toplanmıştır."],
             ["Mustafa Kemal kongrenin ertelenmesini istemiştir.", "Kongrede eğitim konuları görüşülmüştür.",
              "Kongreye öğretmenler katılmıştır.", "Kongre 1923'te toplanmıştır."]), baz="ITA833_V14"))

# 11 · K13 · görüş · kolay
S.append(Q("K13", "kolay", "şema",
 "Yukarıdaki balonlarda üç öğrencinin Maarif Kongresi ile ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Elif ve Zeynep", "Yalnız Elif", "Can ve Zeynep", "Elif, Can ve Zeynep"], "A",
 "Kongre savaş sürerken toplanmış; eğitimin önemini göstermiştir. Kadın öğretmenlerin de katılması dikkat çekicidir.",
 "Elif (D) · Can (Y: Kongre savaş sürerken toplandı) · Zeynep (D).",
 "Elif ve Zeynep. Cevap A.",
 {"B": "Eksik değerlendirme: Zeynep'in görüşü de doğrudur.", "C": "Hatalı değerlendirme: Can'ın görüşü yanlıştır.",
  "D": "Hatalı değerlendirme: Kongre savaş bitmeden toplanmıştır."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["elif", "can", "zeynep"], ["Kongre, eğitimin savaş kadar önemli görüldüğünü gösterir.",
                                               "Kongre, savaş bittikten sonra toplanmıştır.", "Kongreye kadın öğretmenlerin de katılması dikkat çekicidir."], fs=34), baz="ITA833_V12"))

# 12 · Tip3c · bağlam/ek bilgi · zor
S.append(Q("Tip3c", "zor", "metin",
 "Maarif Kongresi 16 Temmuz 1921'de Ankara'da açıldı. Bir öğrenci bu bilgiden yola çıkarak şu yorumu yaptı: "
 "“Mustafa Kemal, Millî Mücadele'nin en tehlikeli günlerinde bile eğitim çalışmalarını ertelememiştir.”\n\n"
 "<b>Öğrencinin bu yoruma ulaşabilmesi için aşağıdakilerden hangisini de bilmesi gerekir?</b>",
 ["Kongrenin toplandığı günlerde Yunan ordusunun Kütahya-Eskişehir'de ilerlediğini", "Kongreye kadın öğretmenlerin de katıldığını",
  "TBMM Hükûmeti'nde 1920'den itibaren bir Maarif Vekâleti bulunduğunu", "Ankara'nın TBMM'nin bulunduğu şehir olduğunu"], "A",
 "Yorumun anahtarı 'en tehlikeli günler'dir; bu da kongrenin Kütahya-Eskişehir Savaşları sürerken toplandığının bilinmesini gerektirir.",
 "Metinde yalnız yer ve tarih var; tarihin savaşla çakıştığı bilinmeli.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Katılımcılar yorumdaki 'tehlikeli günler' vurgusunu açıklamaz.",
  "C": "Doğru ama ilgisiz: Vekâletin varlığı kongrenin zamanlamasını açıklamaz.", "D": "Doğru ama ilgisiz: Ankara'nın önemi tehlikeli dönemi göstermez."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 13 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir öğrenci araştırma ödevinde şu sonuca ulaşmıştır: “Mustafa Kemal, eğitimin millî değerlere dayanmasını istemiştir.”\n\n"
 "<b>Aşağıdakilerden hangisi öğrencinin bu sonucunu destekleyen bir kanıttır?</b>",
 ["Kongrede millî tarih ve kültürle uyumlu bir eğitim programı hazırlanması gerektiğini söylemesi", "Kongrenin Ankara'da toplanması",
  "Kongrenin Temmuz 1921'de toplanması", "Kongreye Anadolu'nun farklı yerlerinden öğretmenlerin gelmesi"], "A",
 "Mustafa Kemal kongrede millî karakter ve tarihle uyumlu bir eğitim programı istemiştir.",
 "Sonuç eğitimin içeriğiyle ilgilidir; kanıt da içerikle ilgili olmalıdır.",
 "Cevap A.",
 {"B": "İlgisiz: Kongrenin yeri eğitimin içeriğini göstermez.", "C": "İlgisiz: Tarih bilgisi eğitim anlayışını göstermez.",
  "D": "İlgisiz: Katılımcıların geldiği yerler eğitimin millî içeriğini kanıtlamaz."},
 kalip="", beceri="kanıt değerlendirme"))

# 14 · S1 · belge · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıdaki belgede Mustafa Kemal'in Maarif Kongresi'nin açılışında yaptığı konuşmadan sadeleştirilmiş bir bölüm verilmiştir.\n\n"
 "<b>Bu konuşmaya göre Mustafa Kemal'in eğitim anlayışıyla ilgili aşağıdakilerden hangisi söylenebilir?</b>",
 ["Eğitimin millî değerlere dayanmasını istediği", "Eski eğitim yöntemlerinin korunmasını istediği",
  "Eğitimin yabancı devletlerin programlarına göre düzenlenmesini istediği", "Eğitim çalışmalarının savaş sonrasına bırakılmasını istediği"], "A",
 "Mustafa Kemal eski yöntemleri geri kalmanın nedeni saymış, millî karaktere ve tarihe uygun bir eğitim istemiştir.",
 "Belgede: 'millî karakterimize ve tarihimize uygun', 'yabancı etkilerden uzak'.",
 "Cevap A.",
 {"B": "Ters anlam: Eski yöntemler eleştirilmiştir.", "C": "Ters anlam: Yabancı etkilerden uzak durulması istenmiştir.",
  "D": "Belgede yok: Kongre zaten savaş sürerken toplanmıştır."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("eski", ["“Şimdiye kadar izlenen eğitim yöntemlerinin, milletimizin geri kalmasında en önemli etkenlerden biri olduğu kanaatindeyim. "
                        "Millî bir eğitim programı derken; eski devrin boş inançlarından ve yabancı etkilerden uzak, millî karakterimize ve tarihimize uygun bir kültürü kastediyorum.”"], fs=34), baz="ITA833_V08"))

# 15 · S2 · analoji · zor
S.append(Q("S2", "zor", "metin",
 "Kuraklığın en çetin günlerinde bir çiftçi yalnızca bugünkü ürününü kurtarmaya çalışmaz; gelecek yıllarda da ürün alabilmek için tarlasına fidan diker.\n\n"
 "<b>Millî Mücadele döneminde yapılan aşağıdaki uygulamalardan hangisi, çiftçinin bu davranışına benzer bir anlayışı yansıtır?</b>",
 ["Mustafa Kemal'in savaş sürerken Maarif Kongresi'ni toplaması", "TBMM'nin Kuvayımilliye'yi düzenli ordu içinde toplaması",
  "Londra Konferansı'na TBMM heyetinin gönderilmesi", "Ordunun Kütahya-Eskişehir'den sonra Sakarya'nın doğusuna çekilmesi"], "A",
 "Kongre, savaşın en zor günlerinde bile geleceğin (eğitimin) ihmal edilmediğini gösterir.",
 "Çiftçi = Mustafa Kemal; kuraklık = savaş; fidan = eğitim (geleceğe yatırım).",
 "Cevap A.",
 {"B": "Yüzeysel benzerlik: Düzenli ordu bugünkü askerî ihtiyacı karşılar.", "C": "Benzerlik yok: Diplomatik bir girişimdir.",
  "D": "Yanıltıcı benzerlik: Çekilme, bugünkü ürünü (orduyu) kurtarma çabasıdır; geleceğe fidan dikmek değildir."},
 kalip="", beceri="analoji"))

set_yaz(K, 1, S)
