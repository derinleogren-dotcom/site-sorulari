from o833 import *
S = []

# 1 · H1 · harita · orta
S.append(Q("H1", "orta", "şema",
 "Maarif Kongresi'nin toplanmasından yaklaşık bir ay sonra Yunan ordusu, Kütahya-Eskişehir Savaşları'nın ardından haritada gösterilen yerlerden birine, Sakarya Nehri kıyısına kadar ilerlemiştir.\n\n"
 "<b>Yunan ordusunun ulaştığı yer ve bu durumun kongrenin toplandığı ortam hakkında gösterdiği aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
 ["II · Kongrenin, düşmanın Ankara'ya yaklaştığı bir dönemde toplandığı", "III · Kongrenin, Ankara düşman eline geçtikten sonra toplandığı",
  "I · Kongrenin, savaşın sona erdiği bir dönemde toplandığı", "II · Kongrenin, barış antlaşması imzalandıktan sonra toplandığı"], "A",
 "Yunan ordusu Ağustos 1921'de Sakarya Nehri kıyısına (Polatlı) kadar ilerlemiştir. Kongre bu tehlikenin büyüdüğü günlerde toplanmıştır.",
 "I Eskişehir · II Polatlı (Sakarya) · III Ankara. Ankara düşmemiştir; savaş sürmektedir.",
 "Cevap A.",
 {"B": "Tarihî hata: Ankara düşman eline geçmemiştir.", "C": "Yer ve yorum hatası: Savaş sona ermemiştir; ordu Eskişehir'in ötesine geçmiştir.",
  "D": "Yorum hatası: O dönemde barış antlaşması yoktur."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=cephe_haritasi([("I", S_["Eskişehir"], "Eskişehir"), ("II", S_["Polatlı"], "Polatlı"), ("III", S_["Ankara"], "Ankara")]), baz="harita:yakin"))

# 2 · K1 · öncüllü · kolay
S.append(Q("K1", "kolay", "metin",
 "TBMM, 1920 yılında kurduğu ilk hükûmette eğitim işlerinden sorumlu bir Maarif Vekâleti oluşturdu. "
 "Bir yıl sonra, savaş bütün şiddetiyle sürerken Ankara'da Maarif Kongresi toplandı.\n\n"
 "Bu bilgilere göre,\nI. TBMM eğitimi devlet işlerinden biri olarak görmüştür.\nII. Eğitim alanındaki çalışmalar savaşın bitmesi beklenmeden başlatılmıştır.\n"
 "III. TBMM eğitim işlerini İstanbul Hükûmeti'ne bırakmıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B",
 "TBMM Hükûmeti eğitim işlerini kendi vekâletiyle yürütmüş; kongreyi savaş sürerken toplamıştır.",
 "I: Maarif Vekâleti · II: 'savaş bütün şiddetiyle sürerken' · III: TBMM kendi vekâletini kurmuştur.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: II de metinden çıkarılabilir.", "C": "Ters çıkarım: TBMM eğitim işlerini kendisi üstlenmiştir.",
  "D": "Ters çıkarım: III yanlıştır."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Bir öğretmen, Mustafa Kemal'in Maarif Kongresi'nde anlattığı eğitim anlayışını tanıtmak için masasına yukarıdaki araçları koymuştur: "
 "Türk tarihi kitapları (I), Türkçe okuma kitabı (II), Anadolu haritası (III) ve yazı takımı (IV).\n\n"
 "<b>Öğretmenin bu araçlarla en çok vurgulamak istediği düşünce aşağıdakilerden hangisidir?</b>",
 ["Eğitimin millî tarih, dil ve kültüre dayanması", "Eğitimin yabancı dilde yapılması",
  "Eğitimin yalnızca askerî konulara ayrılması", "Eğitimin savaş sonrasına ertelenmesi"], "A",
 "Mustafa Kemal millî karaktere ve tarihe uygun bir eğitim programı istemiştir.",
 "Türk tarihi, Türkçe ve Anadolu haritası millî eğitimin temel öğeleridir.",
 "Cevap A.",
 {"B": "Ters anlam: Araçlar Türkçe ve Türk tarihiyle ilgilidir.", "C": "Görselde yok: Askerî bir araç yoktur.",
  "D": "Ters anlam: Mustafa Kemal eğitimi ertelememiştir."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=masa("Öğretmenin masası", halkalar=list(zip(MASA_HALKA, ROMA[:4]))), baz="ITA833_V04"))

# 4 · K3 · olumsuz · zor · uzun şıklı
S.append(Q("K3", "zor", "metin",
 "Maarif Kongresi, Yunan ordusunun Kütahya ve Eskişehir yönünde ilerlediği 16 Temmuz 1921'de Ankara'da açılmıştır.\n\n"
 "<b>Kongrenin toplanma zamanı dikkate alındığında aşağıdakilerden hangisine ulaşılamaz?</b>",
 ["Mustafa Kemal'in eğitimi ertelenemez bir ihtiyaç olarak gördüğüne", "Millî Mücadele'nin kültürel bir boyutunun da bulunduğuna",
  "Kongrenin cephedeki tehlikenin sürdüğü bir dönemde toplandığına", "Kongrede alınan kararlarla Yunan ordusunun ilerleyişinin durdurulduğuna"], "D",
 "Kongre eğitim konularını görüşmüştür; Yunan ilerleyişi Sakarya Meydan Muharebesi'nde ordu tarafından durdurulmuştur.",
 "A, B, C zamanlamadan çıkarılabilir. D kongreye askerî bir sonuç yüklüyor.",
 "D. Cevap D.",
 {"A": "Ulaşılabilir: Savaşa rağmen ertelenmemiştir.", "B": "Ulaşılabilir: Eğitim de mücadelenin parçası sayılmıştır.",
  "C": "Ulaşılabilir: Kütahya-Eskişehir Savaşları sürmektedir."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · grafik · zor
S.append(Q("K4", "zor", "grafik",
 "Yukarıdaki grafikte bazı gelişmelerin, Maarif Kongresi'nin açılışından (16 Temmuz 1921) kaç gün sonra yaşandığı gösterilmiştir.\n\n"
 "<b>Grafiğe göre Sakarya Meydan Muharebesi yaklaşık kaç gün sürmüştür?</b>",
 ["8", "21", "38", "59"], "B",
 "Sakarya Meydan Muharebesi 23 Ağustos-13 Eylül 1921 arasında yapılmıştır.",
 "Bitiş 59 - başlangıç 38 = 21 gün.",
 "21 gün. Cevap B.",
 {"A": "Yanlış çubuk: Kütahya-Eskişehir'in bitişi alınmış.", "C": "Yanlış çubuk: Yalnızca başlangıç değeri alınmış.",
  "D": "Yanlış çubuk: Yalnızca bitiş değeri alınmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=cubuk(["Kütahya-Eskişehir\nSavaşlarının sonu", "Sakarya\nbaşlangıcı", "Sakarya\nsonu"], [8, 38, 59], "Kongrenin açılışından sonra geçen gün",
              baslik="Maarif Kongresi'nden sonraki gelişmeler", ylim=(0, 68)), baz="grafik"))

# 6 · K7 · merdiven sıralama · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki basamaklara eğitim alanındaki bazı gelişmeler harflerle karışık olarak yerleştirilmiştir.\n\n<b>Bu gelişmelerin kronolojik sıralanışı aşağıdakilerden hangisidir?</b>",
 ["R - T - P - S", "T - R - P - S", "R - T - S - P", "R - P - T - S"], "A",
 "Maarif Vekâleti 1920'de kuruldu; Maarif Kongresi 1921'de toplandı; Tevhid-i Tedrisat 1924'te, Harf İnkılabı 1928'de yapıldı.",
 "R (1920) → T (1921) → P (1924) → S (1928).",
 "Cevap A.",
 {"B": "Kronoloji: Maarif Vekâleti kongreden önce kurulmuştur.", "C": "Kronoloji: Tevhid-i Tedrisat Harf İnkılabı'ndan öncedir.",
  "D": "Kronoloji: Tevhid-i Tedrisat kongreden sonradır."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=merdiven_(["S. Harf İnkılabı", "R. TBMM Hükûmeti'nde Maarif Vekâleti", "P. Tevhid-i Tedrisat Kanunu", "T. Maarif Kongresi"], fs=30), baz="merdiven"))

# 7 · K8 · dallanma boşluk · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki şemada Maarif Kongresi'nin önemi gösterilmiş, kutulardan biri soru işaretiyle boş bırakılmıştır.\n\n<b>Soru işaretli kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Millî Mücadele'nin kültürel bir boyutu olduğu vurgulandı.", "Saltanat kaldırıldı.", "Sakarya zaferi kazanıldı.", "Halifelik kaldırıldı."], "A",
 "Kongre eğitimin önemini göstermiş, millî eğitim anlayışını ortaya koymuş ve mücadelenin kültürel yönünü vurgulamıştır.",
 "Boş kutu kongrenin doğrudan bir sonucu/önemi olmalı; diğer seçenekler başka gelişmelerdir.",
 "Cevap A.",
 {"B": "Kronoloji ve konu: Saltanat 1922'de kaldırılmıştır.", "C": "Konu: Sakarya askerî bir zaferdir.", "D": "Kronoloji ve konu: Halifelik 1924'te kaldırılmıştır."},
 kalip="görselli", beceri="neden-sonuç",
 gorsel=dallan("Maarif Kongresi (1921)", ["Eğitime verilen önemi gösterdi.", "Millî eğitim anlayışını ortaya koydu.", "?"], fs=38), baz="ITA833_V16"))

# 8 · K9 · tablo D/Y · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki tabloda Mustafa Kemal'in eğitim anlayışıyla ilgili ifadeler verilmiştir.\n\n<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - Y - D - D", "D - Y - Y - D", "D - D - D - D", "Y - Y - D - D"], "A",
 "Millî eğitim tarih ve kültüre dayanır; çağdaş eğitim bilim ve akla dayanır, ezbere değil. Mustafa Kemal yabancı etkilerden uzak bir eğitim istemiş, eski yöntemleri eleştirmiştir.",
 "I D · II Y · III D · IV D.",
 "D - Y - D - D. Cevap A.",
 {"B": "Hatalı değerlendirme: III doğrudur.", "C": "Hatalı değerlendirme: Çağdaş eğitim ezbere dayanmaz.", "D": "Hatalı değerlendirme: I doğrudur."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=tablo(["İfade", "D / Y"], [["I. Millî eğitim, milletin kendi tarih ve kültürüne dayanır.", "?"], ["II. Çağdaş eğitim, ezberi ve boş inançları esas alır.", "?"],
                                   ["III. Eğitim, yabancı etkilerden uzak olmalıdır.", "?"], ["IV. Eski eğitim yöntemleri geri kalmanın nedenlerindendir.", "?"]], fs=32), baz="ITA833_V11"))

# 9 · K10 · Venn hata · orta
S.append(Q("K10", "orta", "şema",
 "Bir öğrenci millî eğitim ile çağdaş eğitimin özelliklerini yukarıdaki şemada göstermeye çalışmıştır.\n\n<b>Öğrenci hangi numaralı bilgiyi yanlış yere yazmıştır?</b>",
 ["1", "2", "3", "4"], "D",
 "Türkçeyi ve millî kültürü yaşatmak millî eğitimin özelliğidir; 'Çağdaş eğitim' bölümüne yazılmamalıdır.",
 "1 millî · 2 ortak (ikisi de kongrede savunuldu) · 3 çağdaş · 4 millî olmalı.",
 "4. Cevap D.",
 {"A": "Doğru yer: Türk tarihini öğretmek millî eğitimin özelliğidir.", "B": "Doğru yer: İki anlayış da kongrede savunulmuştur.",
  "C": "Doğru yer: Bilim ve akıl çağdaş eğitimin özelliğidir."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=venn("Millî eğitim", "Çağdaş eğitim", "1. Türk tarihini öğretir.", "2. Maarif Kongresi'nde savunuldu.",
             "3. Bilimi ve aklı esas alır.\n4. Türkçeyi ve millî kültürü yaşatır.", fs=32), baz="ITA833_V10"))

# 10 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "3", "4", "5"], "B",
 "Mustafa Kemal eski yöntemleri eleştirmiş, yabancı programlara göre değil millî esaslara göre bir eğitim istemiş; eğitimin çağdaş olmasını savunmuştur.",
 "Kök D → sol kutu 'yabancı programlara göre yapılmasını istedi' Y → b kutusu 'eğitim çağdaş olmalıdır' D → 3.",
 "3 numaralı çıkış. Cevap B.",
 {"A": "Hatalı değerlendirme: Yabancı programların istendiği doğru sanılmış.", "C": "Hatalı değerlendirme: Eğitimin çağdaş olması gerektiği yanlış sanılmış.",
  "D": "Hatalı başlangıç: Eski yöntemlerin eleştirildiği yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Mustafa Kemal kongrede eski eğitim yöntemlerini eleştirmiştir.",
             ["Mustafa Kemal eğitimin yabancı programlara göre yapılmasını istemiştir.", "Kongrede yalnızca askerî konular görüşülmüştür."],
             ["Kongre 1923'te toplanmıştır.", "Mustafa Kemal'e göre eğitim çağdaş olmalıdır.",
              "Kongreye milletvekilleri katılmıştır.", "Kongre Sivas'ta toplanmıştır."]), baz="ITA833_V14"))

# 11 · Tip3c · bağlam · orta
S.append(Q("Tip3c", "orta", "metin",
 "Bir öğrenci, Maarif Kongresi ile ilgili şu yorumu yapmıştır: “Bu kongre, Millî Mücadele'nin yalnızca askerî değil, kültürel bir bağımsızlık mücadelesi olduğunu da gösterir.”\n\n"
 "<b>Öğrencinin bu yorumu yapabilmesi için aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["Mustafa Kemal'in tam bağımsızlığı siyasi, askerî, ekonomik ve kültürel alanları kapsayan bir bütün olarak gördüğünü", "Kongrenin Ankara'da toplandığını",
  "Yunan Kralı'nın 1921 yazında cepheye geldiğini", "Kongreye Anadolu'nun farklı yerlerinden öğretmenler katıldığını"], "A",
 "Tam bağımsızlık anlayışı kültürel bağımsızlığı da içerir; eğitim bu alanın temelidir.",
 "Yorumun anahtarı 'kültürel bağımsızlık'; bunun için tam bağımsızlığın kapsamı bilinmelidir.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Yer bilgisi bağımsızlığın kapsamını açıklamaz.", "C": "Doğru ama ilgisiz: Askerî bir bilgidir.",
  "D": "Doğru ama ilgisiz: Katılımcıların çeşitliliği kültürel bağımsızlık kavramını açıklamaz."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 12 · Tip3d · düzeltme · zor
S.append(Q("Tip3d", "zor", "metin",
 "Bir öğrenci defterine şu cümleyi yazmıştır: “Mustafa Kemal Maarif Kongresi'nde, Batı'daki eğitim programlarının olduğu gibi alınmasını istemiştir.”\n\n"
 "<b>Bu cümlenin doğru olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“Batı'daki eğitim programlarının olduğu gibi alınmasını” yerine “millî karakterimize ve tarihimize uygun bir eğitim programı hazırlanmasını” yazılmalıdır.",
  "“Mustafa Kemal” yerine “İstanbul Hükûmeti” yazılmalıdır.", "“Maarif Kongresi'nde” yerine “Sivas Kongresi'nde” yazılmalıdır.",
  "“Batı'daki” yerine “Doğu'daki” yazılmalıdır."], "A",
 "Mustafa Kemal, Doğu'dan ve Batı'dan gelen yabancı etkilerden uzak, millî karaktere ve tarihe uygun bir eğitim programı istemiştir.",
 "Hata eğitim programının niteliğinde; kişi ve kongre doğru.",
 "Cevap A.",
 {"B": "Yeni hata: Kongrede konuşan Mustafa Kemal'dir.", "C": "Yeni hata: Sivas Kongresi eğitim kongresi değildir.",
  "D": "Hata sürer: Doğu'dan gelen yabancı etkiler de istenmemiştir."},
 kalip="uzun şıklı", beceri="düzeltme", uzun=True))

# 13 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “Mustafa Kemal, geleceğin şekillenmesinde öğretmenlere büyük bir görev yüklemiştir.”\n\n"
 "<b>Aşağıdakilerden hangisi bu sonucu destekleyen bir kanıttır?</b>",
 ["Cumhuriyet'in ilk yıllarında “Öğretmenler! Yeni nesil sizin eseriniz olacaktır.” demesi", "Maarif Kongresi'nin Ankara'da toplanması",
  "TBMM'nin 23 Nisan 1920'de açılması", "Sakarya Meydan Muharebesi'nden önce başkomutan olması"], "A",
 "Mustafa Kemal yeni neslin yetişmesini öğretmenlere bağlamıştır.",
 "Sonuç öğretmenin rolüyle ilgili; kanıt da doğrudan öğretmenlere yönelik bir söz olmalı.",
 "Cevap A.",
 {"B": "İlgisiz: Yer bilgisi öğretmenin rolünü göstermez.", "C": "İlgisiz: Siyasi bir gelişmedir.", "D": "İlgisiz: Askerî bir görevdir."},
 kalip="", beceri="kanıt değerlendirme"))

# 14 · S2 · analoji · orta
S.append(Q("S2", "orta", "metin",
 "Bir ağacın kökleri toprağın derinliklerine, dalları gökyüzüne uzanır. Kökleri sağlam olmayan ağaç fırtınaya dayanamaz; dalları güneşe uzanmayan ağaç meyve veremez.\n\n"
 "<b>Bu benzetme Mustafa Kemal'in eğitim anlayışına uygulandığında, ağacın kökleri ve dalları aşağıdakilerin hangisiyle eşleşir?</b>",
 ["Kökler: millî eğitim · Dallar: çağdaş eğitim", "Kökler: çağdaş eğitim · Dallar: millî eğitim",
  "Kökler: askerî güç · Dallar: diplomasi", "Kökler: Ankara · Dallar: cephe"], "A",
 "Millî eğitim, milletin tarih ve kültüründeki köklerine; çağdaş eğitim bilim ve ilerlemeye (güneşe) yöneliktir.",
 "Kökler = geçmişe, kültüre bağlılık · Dallar = bilime, geleceğe uzanma.",
 "Cevap A.",
 {"B": "Ters eşleşme: Kökler geçmişe ve kültüre bağlılığı anlatır.", "C": "Konu dışı: Benzetme eğitimle ilgilidir.",
  "D": "Konu dışı: Yer adları benzetmeye uymaz."},
 kalip="", beceri="analoji", sira_sabit=True))

# 15 · S3 · 1-0 kodlama · kolay
S.append(Q("S3", "kolay", "şema",
 "Yukarıdaki kartlarda verilen ifadelerden doğru olanlar için 1, yanlış olanlar için 0 yazılarak kart sırasına göre dört basamaklı bir kod oluşturulacaktır.\n\n"
 "<b>Buna göre oluşturulan kod aşağıdakilerden hangisidir?</b>",
 ["1100", "1101", "1010", "0110"], "A",
 "Kongre Temmuz 1921'de toplandı, açılışı Mustafa Kemal yaptı; Büyük Taarruz'dan (1922) öncedir; Mustafa Kemal ezberci eğitimi eleştirmiştir.",
 "I 1 · II 1 · III 0 · IV 0 → 1100.",
 "1100. Cevap A.",
 {"B": "Hatalı değerlendirme: Mustafa Kemal ezbere dayalı eğitimi savunmamıştır.", "C": "Hatalı değerlendirme: II doğru, III yanlıştır.",
  "D": "Hatalı değerlendirme: I doğrudur."},
 kalip="görselli", beceri="kodlama", sira_sabit=True,
 gorsel=kartlar(["Kongre Temmuz 1921'de toplandı.", "Kongrenin açılış konuşmasını Mustafa Kemal yaptı.",
                 "Kongre Büyük Taarruz'dan sonra toplandı.", "Mustafa Kemal ezbere dayalı eğitimi savundu."], fs=40), baz="ITA833_V13"))

set_yaz(K, 3, S)
