from o834 import *
S = []

# 1 · H1 · harita · zor
S.append(Q("H1", "zor", "şema",
 "Yukarıdaki haritada Millî Mücadele'nin cephelerinin bulunduğu bölgeler numaralarla gösterilmiştir.\n\n"
 "<b>Ağustos 1921'de Tekâlif-i Millîye ile toplanan malzemenin büyük kısmının gönderildiği cephe ve bunun gerekçesi aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["I · Yunan ordusunun Ankara'ya doğru ilerlemesi en büyük tehlikeydi.", "II · Doğu Cephesi'nde Ermenilerle savaş yeni başlamıştı.",
  "III · Güney Cephesi'nde büyük bir meydan muharebesi yapılıyordu.", "I · Batı Cephesi'nde savaş tamamen sona ermişti."], "A",
 "Ağustos 1921'de en büyük tehlike Batı Cephesi'ndeydi; Yunan ordusu Sakarya'ya ilerliyordu. Doğu Cephesi Aralık 1920'de Gümrü Antlaşması ile kapanmıştı.",
 "I Batı (Polatlı) · II Doğu (Kars) · III Güney (Antep).",
 "Cevap A.",
 {"B": "Kronoloji: Doğu Cephesi Gümrü Antlaşması (Aralık 1920) ile kapanmıştı.", "C": "Bilgi hatası: Güney Cephesi'nde büyük bir meydan muharebesi yapılmıyordu.",
  "D": "Ters bilgi: Batı Cephesi'nde en büyük savaş yaklaşıyordu."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True, uzun=True,
 gorsel=harita(TR, [("I", S_["Polatlı"]), ("II", S_["Kars"]), ("III", S_["Antep"])], noktalar=[S_["Ankara"]],
               yazilar=[("Ankara", (S_["Ankara"][0] + 0.2, S_["Ankara"][1] + 0.45), 34)]), baz="harita:tr"))

# 2 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "Mustafa Kemal, Tekâlif-i Millîye Emirleri'ni yayımladıktan sonra uygulamayı yakından izlemiş, emirlerin her ilçede kurulan komisyonlar aracılığıyla eksiksiz uygulanmasını istemiştir.\n\n"
 "Bu bilgilere göre,\nI. Emirler yalnızca Ankara çevresinde uygulanmıştır.\nII. Uygulamada ilçe düzeyinde örgütlenmeye gidilmiştir.\n"
 "III. Mustafa Kemal uygulamanın sonuçlarını takip etmiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "C",
 "Emirler her ilçede kurulan komisyonlarla uygulanmış, Mustafa Kemal uygulamayı izlemiştir.",
 "II: 'her ilçede komisyon'. III: 'yakından izlemiş'. I: Metinde 'her ilçe' denmektedir.",
 "II ve III. Cevap C.",
 {"A": "Ters yargı: Emirler her ilçede uygulanmıştır.", "B": "Hatalı yargı: I yanlıştır.", "D": "Hatalı yargı: I metinle çelişir."},
 kalip="öncüllü", kok_tipi="öncüllü", sira_sabit=True))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde Ağustos 1921'de atölyesinde ordu için çalışan bir usta temsilî olarak canlandırılmıştır.\n\n"
 "<b>Bu görsel, Tekâlif-i Millîye'de hangi toplum kesiminin katkısını temsil etmektedir?</b>",
 ["Esnaf ve zanaatkârların", "Tüccarların", "Kadınların", "Kağnı sahiplerinin"], "A",
 "Emirlerle demirci, marangoz gibi ustaların ordu için çalışması istenmiştir.",
 "Görsel: ocak, örs, önlüklü demirci ustası.",
 "Cevap A.",
 {"B": "İlgisiz kesim: Tüccarlar ellerindeki malların %40'ını vermiştir.", "C": "İlgisiz kesim: Görselde çorap ören kadınlar yoktur.",
  "D": "İlgisiz kesim: Görselde kağnı yoktur."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=demirci("Usta atölyesi"), baz="ITA834_demirci"))

# 4 · K3 · olumsuz · orta · uzun şıklı
S.append(Q("K3", "orta", "metin",
 "Tekâlif-i Millîye Emirleri ile toplanan malzeme, Sakarya Meydan Muharebesi'nde Türk ordusunun önemli bir dayanağı olmuştur.\n\n"
 "<b>Aşağıdakilerden hangisi Tekâlif-i Millîye'nin Sakarya Meydan Muharebesi'ne etkileri arasında gösterilemez?</b>",
 ["Ordunun giyim ve yiyecek eksiğinin azalması", "Cepheye malzeme taşınmasının kolaylaşması",
  "Askerlerin halkın desteğini hissederek moral bulması", "Yunan ordusunun savaşmadan geri çekilmesi"], "D",
 "Sakarya Meydan Muharebesi 22 gün süren çetin bir savaştır; Yunan ordusu savaşmadan çekilmemiştir.",
 "A, B, C emirlerin etkileridir. D yanlış bir bilgidir.",
 "D. Cevap D.",
 {"A": "Etkisi: Giyim ve erzak toplanmıştır.", "B": "Etkisi: Halkın taşıtları kullanılmıştır.", "C": "Etkisi: Halkın desteği askerlerin moralini yükseltmiştir."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · daire grafik · kolay
S.append(Q("K4", "kolay", "grafik",
 "Yukarıdaki daire grafiğinde bir ilçe komisyonunda toplanan toplam 2000 parça giyim eşyasının türlere göre dağılımı gösterilmiştir.\n\n"
 "<b>Grafiğe göre bu komisyonda kaç parça çarık toplanmıştır?</b>",
 ["250", "500", "600", "900"], "B",
 "Her ev birer kat çamaşır, birer çift çorap ve çarık verecekti.",
 "2000 × %25 = 500.",
 "500. Cevap B.",
 {"A": "Hesap hatası: Oranın yarısı alınmış.", "C": "Yanlış dilim: Çamaşırın sayısı (%30) bulunmuş.", "D": "Yanlış dilim: Çorabın sayısı (%45) bulunmuş."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=daire(["Çorap", "Çamaşır", "Çarık"], [45, 30, 25], baslik="Komisyonda toplanan giyim eşyası (2000 parça)"), baz="grafik"))

# 6 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda Tekâlif-i Millîye'deki bazı yükümlülükler, sağda toplum kesimleri verilmiştir. Sağdaki kesimlerden biri açıkta kalacaktır.\n\n"
 "<b>Yükümlülükler ile kesimler nasıl eşleştirilmelidir?</b>",
 ["1-a, 2-c, 3-b", "1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-d, 2-b, 3-c"], "B",
 "Erzak ve ticari malları halk ve tüccarlar vermiş; atölyelerde ustalar çalışmış; taşımayı kağnı ve araba sahipleri yapmıştır.",
 "1 → a · 2 → b · 3 → c · d (cephedeki askerler) açıkta.",
 "Cevap B.",
 {"A": "Kayma: Ustalar ile kağnı sahiplerinin yükümlülükleri yer değiştirmiş.", "C": "Kayma: Erzak ile atölye çalışması yer değiştirmiş.",
  "D": "Yanlış kesim: Yükümlülükler cephe gerisindeki halk içindir."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Erzak ve ticari malların %40'ını vermek", "Atölyede ordu için çalışmak", "Ayda bir 100 km taşıma yapmak"],
                 ["Çiftçiler ve tüccarlar", "Demirci, marangoz gibi ustalar", "Kağnı ve araba sahipleri", "Cephedeki askerler"]), baz="eslestir"))

# 7 · K7 · sıralama · orta
S.append(Q("K7", "orta", "metin",
 "I. Tekâlif-i Millîye Emirleri'nin yayımlanması\nII. Başkomutanlık Kanunu'nun kabul edilmesi\nIII. Mustafa Kemal'e Mareşal rütbesi ve Gazi unvanı verilmesi\nIV. Sakarya Meydan Muharebesi'nin başlaması\n\n"
 "<b>Yukarıdaki gelişmelerin kronolojik sıralanışı aşağıdakilerden hangisidir?</b>",
 ["I - II - IV - III", "II - IV - I - III", "II - I - III - IV", "II - I - IV - III"], "D",
 "Kanun 5 Ağustos, emirler 7-8 Ağustos, Sakarya 23 Ağustos 1921; Mareşallik ve Gazilik Sakarya zaferinden sonra (19 Eylül 1921) verilmiştir.",
 "II → I → IV → III.",
 "Cevap D.",
 {"A": "Kronoloji: Emirler kanunun verdiği yetkiyle yayımlanmıştır.", "B": "Kronoloji: Emirler Sakarya'dan önce yayımlanmıştır.",
  "C": "Kronoloji: Mareşallik ve Gazilik Sakarya zaferinden sonradır."},
 kalip="", beceri="kronoloji", sira_sabit=True))

# 8 · K8 · kavram boşluk · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki kavram haritasında Tekâlif-i Millîye uygulamalarında öne çıkan değerler verilmiş, biri soru işaretiyle boş bırakılmıştır.\n\n"
 "<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Birlik ve beraberlik", "Bencillik", "Kayıtsızlık", "Bölünmüşlük"], "A",
 "Tekâlif-i Millîye millî birlik, beraberlik ve dayanışmanın örneğidir.",
 "Dayanışma · Fedakârlık · Vatan sevgisi · ? → birlik ve beraberlik.",
 "Cevap A.",
 {"B": "Ters değer: Halk elindekini paylaşmıştır.", "C": "Ters değer: Halk mücadeleye istekle katılmıştır.",
  "D": "Ters değer: Toplumun bütün kesimleri birleşmiştir."},
 kalip="görselli", beceri="kavram",
 gorsel=kavram("Değerler", ["Dayanışma", "Fedakârlık", "Vatan sevgisi", "?"], fs=46), baz="kavram"))

# 9 · K10 · tablo hata · zor
S.append(Q("K10", "zor", "şema",
 "Yukarıdaki tabloda bir öğrencinin Tekâlif-i Millîye'de toplum kesimlerinin katkılarıyla ilgili hazırladığı özet verilmiştir. Tablodaki bilgilerden biri yanlıştır.\n\n"
 "<b>Yanlış bilginin bulunduğu satır ve doğru hâli aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["IV · Ordu için atölyelerde çalışma", "I · Silah ve cephane üretme", "II · Mallarının tamamını verme", "III · Haftada bir taşıma yapma"], "A",
 "Emirlerle ustaların ordu için çalışması istenmiştir; %20 oranı hayvanlar ve taşıtlar içindir.",
 "I kadınlar-çorap, çamaşır D · II tüccarlar-%40 D · III kağnı sahipleri-ayda bir 100 km D · IV ustalar-'silahların %20'si' Y.",
 "Cevap A.",
 {"B": "Doğru bilgiyi bozma: Kadınlar giyim eşyası hazırlamıştır.", "C": "Doğru bilgiyi bozma: Tüccarlar mallarının %40'ını vermiştir.",
  "D": "Doğru bilgiyi bozma: Taşıma ayda bir yapılmıştır."},
 kalip="görselli", beceri="hata bulma",
 gorsel=tablo(["Kesim", "Katkısı"], [["I. Kadınlar", "Çorap, çamaşır hazırlama"], ["II. Tüccarlar", "Mallarının %40'ını verme"],
                                     ["III. Kağnı sahipleri", "Ayda bir 100 km taşıma"], ["IV. Ustalar", "Silahlarının %20'sini verme"]], fs=40), baz="tablo"))

# 10 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["5", "6", "7", "8"], "C",
 "Emirler Mustafa Kemal Başkomutan olduktan sonra yayımlandı; her evden para değil giyim eşyası istendi; ticari malların %40'ı alındı.",
 "Kök Y → sağ kutu 'her evden para' Y → d kutusu 'ticari malların %40'ı' D → 7.",
 "7 numaralı çıkış. Cevap C.",
 {"A": "Hatalı değerlendirme: Her evden para istendiği ve silahların bir yılda teslim edildiği doğru sanılmış.",
  "B": "Hatalı değerlendirme: Her evden para istendiği doğru sanılmış.",
  "D": "Hatalı değerlendirme: Ticari malların %40'ının alındığı yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Emirler, Mustafa Kemal Başkomutan olmadan önce yayımlanmıştır.",
             ["Çorap istenmiştir.", "Emirlerle her evden para istenmiştir."],
             ["Komisyon kurulmuştur.", "Ordu yenilmiştir.",
              "Silahlar bir yılda teslim edilmiştir.", "Ticari malların yüzde kırkı alınmıştır."]), baz="agac"))

# 11 · K13 · görüş · kolay
S.append(Q("K13", "kolay", "şema",
 "Yukarıdaki balonlarda üç öğrencinin Tekâlif-i Millîye Emirleri ile ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Emre ve Defne", "Defne ve Ali", "Emre ve Ali", "Emre, Defne ve Ali"], "C",
 "Emirler ordunun Sakarya'ya hazırlanmasını sağlamış, taşıma sorununu da kapsamıştır; halkın elindeki her şeye el konulmamıştır.",
 "Emre (D) · Defne (Y: belirli oranlar alındı) · Ali (D: taşıtlar ve 100 km).",
 "Emre ve Ali. Cevap C.",
 {"A": "Hatalı değerlendirme: Defne'nin görüşü yanlıştır.", "B": "Hatalı değerlendirme: Defne'nin görüşü yanlıştır.",
  "D": "Hatalı değerlendirme: Halkın elindeki her şeye el konulmamıştır."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["emre", "defne", "ali"], ["Emirler sayesinde ordu Sakarya'ya daha hazırlıklı girdi.",
                                              "Emirlerle halkın elindeki her şeye el konuldu.", "Emirlerde ordunun taşıma sorunu da düşünüldü."], fs=34), baz="ogrenciler"))

# 12 · Tip3c · bağlam/ek bilgi · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğrenci şu yorumu yapmıştır: “Tekâlif-i Millîye Emirleri'nde sahibi olmayan mallardan söz edilmesi, o yıllarda pek çok insanın evini ve malını geride bırakmak zorunda kaldığını gösterir.”\n\n"
 "<b>Öğrencinin bu yoruma ulaşabilmesi için aşağıdakilerden hangisini de bilmesi gerekir?</b>",
 ["Uzun savaş yılları ve işgaller nedeniyle birçok kişinin hayatını kaybettiğini ya da yurdunu terk ettiğini", "Sahipsiz mallara el konulduğunu",
  "Emirlerin Başkomutan tarafından yayımlandığını", "Komisyonların her ilçede kurulduğunu"], "A",
 "Savaşlar ve işgaller nedeniyle pek çok mal sahipsiz kalmıştı; emirler bu malların da orduya kazandırılmasını istedi.",
 "Yorum, malların neden sahipsiz kaldığını açıklar; savaş ve göç koşulları bilinmelidir.",
 "Cevap A.",
 {"B": "Öncülü tekrar eder: Bu bilgi yorumun dayanağıdır, açıklaması değildir.", "C": "Doğru ama ilgisiz: Emri verenin kim olduğu malların neden sahipsiz kaldığını açıklamaz.",
  "D": "Doğru ama ilgisiz: Komisyonlar sahipsiz malların nedenini açıklamaz."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 13 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “Tekâlif-i Millîye ile ülkenin bütün kaynakları ordunun hizmetine verilmeye çalışılmıştır.”\n\n"
 "<b>Aşağıdakilerden hangisi öğrencinin bu sonucunu destekleyen en güçlü kanıttır?</b>",
 ["Erzak ve giyimin yanı sıra hayvan, taşıt, ustaların emeği ve sahipsiz malların da orduya yönlendirilmesi", "Emirlerin kısa sürede yayımlanması",
  "Başkomutanlık yetkisinin ilk olarak üç ay için verilmesi", "Maarif Kongresi'nin aynı yaz toplanması"], "A",
 "Emirler maldan emeğe, hayvandan taşıta kadar her kaynağı kapsamıştır.",
 "Sonuç 'bütün kaynaklar' vurgusu taşır; kanıt kaynakların çeşitliliğini göstermelidir.",
 "Cevap A.",
 {"B": "İlgisiz: Hız, kaynakların kapsamını göstermez.", "C": "İlgisiz: Yetki süresi kaynaklarla ilgili değildir.",
  "D": "İlgisiz: Maarif Kongresi eğitimle ilgilidir."},
 kalip="", beceri="kanıt değerlendirme", uzun=True))

# 14 · S2 · analoji · orta
S.append(Q("S2", "orta", "metin",
 "Zor bir dönemden geçen bir şirkette yönetim, “Herkes kendi alanında katkı verecek.” der: Tasarımcılar tasarım yapar, aracı olanlar dağıtımı üstlenir, deposunda malzeme olanlar bir kısmını ortak kullanıma açar.\n\n"
 "<b>Bu durum Tekâlif-i Millîye'nin hangi özelliğine benzer?</b>",
 ["Herkesin kendi imkânı ve ustalığı ölçüsünde ortak amaca katkı vermesi", "Bütün malların tek merkezde toplanıp halka geri dağıtılması",
  "Katkının tamamen isteğe bırakılması", "Ordunun ihtiyaçları için yabancı uzmanlar getirilmesi"], "A",
 "Tekâlif-i Millîye'de ustalar atölyede, kağnı sahipleri taşımada, kadınlar dikişte, tüccarlar malla katkı vermiştir.",
 "Tasarımcı ↔ usta · aracı olan ↔ kağnı sahibi · depo ↔ tüccarın %40'ı.",
 "Cevap A.",
 {"B": "Benzerlik yok: Mallar halka geri dağıtılmamış, orduya verilmiştir.", "C": "Ters: Emirler belirli yükümlülükler getirmiştir.",
  "D": "Benzerlik yok: Katkı yurt içinden sağlanmıştır."},
 kalip="", beceri="analoji"))

# 15 · S3 · kodlama · orta
S.append(Q("S3", "orta", "şema",
 "Yukarıdaki tabloda Tekâlif-i Millîye Emirleri ile ilgili ifadeler ve her ifade için iki harf verilmiştir. Bir öğrenci, ifade doğruysa “Doğruysa” sütunundaki, "
 "yanlışsa “Yanlışsa” sütunundaki harfi seçip harfleri yukarıdan aşağıya sıralayarak bir kelime oluşturacaktır.\n\n"
 "<b>Bütün ifadeleri doğru değerlendiren öğrenci hangi kelimeyi oluşturur?</b>",
 ["ZAFER", "ZAKER", "SAFER", "ZAFEM"], "A",
 "Emirler 7-8 Ağustos 1921'de yayımlandı; taşıtların %20'si alındı; silahlar üç günde teslim edilecekti; her evden bir çift çorap istendi; erzakın yarısı değil %40'ı alındı.",
 "I D → Z · II D → A · III Y → F · IV D → E · V Y → R.",
 "ZAFER. Cevap A.",
 {"B": "Hatalı değerlendirme: Silahların bir ayda teslim edileceği doğru sanılmış.", "C": "Hatalı değerlendirme: Emirlerin tarihi yanlış sanılmış.",
  "D": "Hatalı değerlendirme: Erzakın yarısının alındığı doğru sanılmış."},
 kalip="görselli", beceri="kodlama", sira_sabit=True,
 gorsel=tablo(["İfade", "Doğruysa", "Yanlışsa"],
              [["I. 7-8 Ağustos 1921'de çıktı.", "Z", "S"], ["II. Taşıtların %20'si alındı.", "A", "E"],
               ["III. Silahlar 1 ayda verilecekti.", "K", "F"], ["IV. Her evden bir çift çorap istendi.", "E", "I"],
               ["V. Erzakın yarısı alındı.", "M", "R"]], fs=40), baz="tablo"))

set_yaz(K, 9, S)
