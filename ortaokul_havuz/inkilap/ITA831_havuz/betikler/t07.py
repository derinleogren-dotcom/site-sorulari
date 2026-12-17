import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA83_ortak")
from ita83 import *
K = "İTA.8.3.1"; S = []
DOGU = (39.5, 38.8, 46.0, 42.0); GUNEY = (33.8, 35.6, 40.2, 38.4); SK = (42.59, 40.33)

# 1 · H1 · harita · zor
S.append(Q("H1", "zor", "şema",
 "Yukarıdaki haritada Fransız işgaline uğrayan bazı yerler numaralandırılmıştır.\n\n"
 "<b>Bu yerlerden hangileri, Ankara Antlaşması'ndan sonra Fransızların bölgeden çekilmesiyle işgalden kurtulmuştur?</b>",
 ["I ve II", "II ve III", "III ve IV", "I, II ve IV"], "A",
 "Mersin (3 Ocak 1922) ve Adana (5 Ocak 1922) Ankara Antlaşması'ndan sonra kurtulmuştur. Maraş 1920'de halk direnişiyle kurtulmuş, Hatay ise sınır dışında kalmıştır.",
 "I Mersin · II Adana · III Maraş · IV Hatay.", "I ve II. Cevap A.",
 {"B": "Karıştırılan yol: Maraş 1920'de halkın direnişiyle kurtulmuştur.", "C": "Karıştırılan yol: Hatay antlaşmayla sınır dışında kalmış, 1939'da katılmıştır.",
  "D": "Karıştırılan yol: Hatay Ankara Antlaşması'ndan sonra kurtulmamıştır."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita(GUNEY, [("I", SEHIR["Mersin"], "Mersin"), ("II", SEHIR["Adana"], "Adana"), ("III", SEHIR["Maraş"], "Maraş"), ("IV", SEHIR["Hatay"], "Hatay")], yazilar=[("Akdeniz", (34.6, 36.0), 40)]),
 baz="ITA831_V02"))

# 2 · K2 · sahne (Kars kalesi, 2. kullanım) · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde Millî Mücadele Dönemi'nde alınarak üzerine Türk bayrağı dikilen bir kale ve Türk askerleri canlandırılmıştır.\n\n"
 "<b>Görselde canlandırılan gelişme aşağıdaki antlaşmalardan hangisinin imzalanmasına zemin hazırlamıştır?</b>",
 ["Gümrü Antlaşması", "Ankara Antlaşması", "Mudanya Ateşkes Antlaşması", "Sevr Antlaşması"], "A",
 "Kars'ın alınmasından sonra Ermenistan barış istemiş, Gümrü Antlaşması imzalanmıştır.",
 "Doğu Cephesi + Ekim 1920 + kale (Kars) → Gümrü Antlaşması (Aralık 1920).", "Cevap A.",
 {"B": "Karıştırılan cephe: Ankara Antlaşması Güney'e aittir.", "C": "Karıştırılan cephe: Mudanya Batı'ya aittir.",
  "D": "Ters ilişki: Sevr, harekâttan önce imzalanmış ve harekâtın nedenlerinden biridir."},
 kalip="görselli", beceri="neden-sonuç", gorsel=sahne("ITA.8.3.1", "kars_kale", yazilar=[((900, 60, 620, 90), "Kars · 30 Ekim 1920", 40)]), baz="ITA831_V06"))

# 3 · K1 · öncüllü · zor
S.append(Q("K1", "zor", "metin",
 "Heyet-i Temsiliye, 1919 sonlarında Güney'deki direnişi örgütlemek için bölgeye subaylar gönderdi. Bu subaylardan Kılıç Ali Bey, Antep ve Maraş çevresinde "
 "halkı bir araya getirerek Kuvayımilliye birlikleri kurdu. TBMM açıldıktan sonra da bölgedeki direnişe silah ve cephane desteği verilmeye çalışıldı.\n\n"
 "Bu bilgilere göre,\nI. Güney'deki direniş, Anadolu'daki millî merkezle bağlantılı olarak yürütülmüştür.\n"
 "II. Güney'de düzenli ordu birlikleri cepheye sürülmüştür.\nIII. Millî Mücadele'nin önderleri bölgesel direnişleri tek merkezden desteklemeye çalışmıştır.\n\n"
 "<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve III", "II ve III", "I, II ve III"], "B",
 "Güney'deki halk direnişi, Heyet-i Temsiliye ve TBMM tarafından örgütlenip desteklenmiştir; ancak bölgeye düzenli ordu gönderilmemiştir.",
 "I: subay gönderilmesi, merkezle bağlantı. II: Metin subay ve silah desteğinden söz eder, düzenli ordudan değil. III: silah-cephane desteği.", "Cevap B.",
 {"A": "Eksik adım: Silah ve cephane desteği III'ü destekler.", "C": "Aşırı çıkarım: Subay göndermek düzenli ordu sürmek değildir.",
  "D": "Aşırı çıkarım: II metinle desteklenmez."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 4 · K3 · olumsuz · orta
S.append(Q("K3", "orta", "metin",
 "Mayıs 1920'de Fransız yetkilileri Ankara'ya gelerek TBMM Hükûmeti ile görüştü ve Güney'de 20 günlük bir ateşkes yapıldı. Bu, TBMM'nin bir İtilaf devletiyle "
 "yaptığı ilk resmî görüşmeydi. Ateşkes kısa sürdü, ancak Fransa'nın TBMM'yi bir muhatap olarak görmeye başladığını gösterdi.\n\n"
 "<b>Bu metne dayanarak aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
 ["Fransa, Güney'deki direniş karşısında görüşme yoluna başvurmuştur.", "TBMM, kuruluşundan kısa süre sonra diplomatik temaslar kurmaya başlamıştır.",
  "Bu ateşkesle Güney Cephesi kesin olarak kapanmıştır.", "Fransa, TBMM'yi Anadolu'da söz sahibi bir güç olarak görmeye başlamıştır."], "C",
 "1920 ateşkesi kısa sürmüş; Güney Cephesi ancak 1921'de Ankara Antlaşması ile kapanmıştır.",
 "Metin: 'Ateşkes kısa sürdü'.", "Cevap C.",
 {"A": "Metinde var: Fransız yetkilileri Ankara'ya gelmiştir.", "B": "Metinde var: TBMM Nisan 1920'de açılmış, Mayıs'ta görüşme yapılmıştır.",
  "D": "Metinde var: 'muhatap olarak görmeye başladığını gösterdi'."},
 kalip="metin", beceri="metin yorumlama", kok_tipi="olumsuz"))

# 5 · K4 · hesaplama (zaman şeridi) · orta
S.append(Q("K4", "orta", "şema",
 "Yukarıdaki zaman şeridinde 1920 yılında yaşanan bazı gelişmeler verilmiştir.\n\n"
 "<b>Buna göre Sevr Antlaşması'nın imzalanmasından, bu antlaşmanın doğu ile ilgili hükümlerinin geçersiz sayıldığı antlaşmaya kadar yaklaşık kaç ay geçmiştir?</b>",
 ["2", "4", "6", "8"], "B",
 "Sevr 10 Ağustos 1920'de imzalanmış, Ermenistan Gümrü Antlaşması (3 Aralık 1920) ile Sevr'den vazgeçmiştir.",
 "Ağustos 1920 → Aralık 1920 ≈ 4 ay.", "Cevap B.",
 {"A": "Hesap hatası: Sevr'den Eylül'deki harekât başlangıcına ya da Kars'a kadar olan süre alınmış.",
  "C": "Hesap hatası: TBMM'nin açılışından (Nisan 1920) itibaren hesaplanmış.", "D": "Hesap hatası: Haziran'daki harekât kararından değil, yıl başından itibaren hesaplanmış."},
 kalip="görselli", beceri="hesaplama", sira_sabit=True,
 gorsel=zaman(["23 Nisan 1920\nTBMM açıldı", "10 Ağustos 1920\nSevr imzalandı", "30 Ekim 1920\nKars alındı", "3 Aralık 1920\nGümrü Antlaşması"]), baz="ITA831_V15"))

# 6 · K6 · eşleştirme (madalya: unvan) · kolay
S.append(Q("K6", "kolay", "resim",
 "Yukarıdaki madalyaların altında şehirlere sonradan verilen unvanlar yazılıdır.\n\n<b>Madalyalardaki unvanlar soldan sağa doğru hangi şehirlerle eşleşir?</b>",
 ["Antep - Maraş - Urfa", "Maraş - Antep - Urfa", "Urfa - Antep - Maraş", "Antep - Urfa - Maraş"], "A",
 "Gazi: Antep (1921) · Kahraman: Maraş (1973) · Şanlı: Urfa (1984).", "Gazi → Antep · Kahraman → Maraş · Şanlı → Urfa.", "Cevap A.",
 {"B": "Karıştırılan unvan: Gazi ve Kahraman unvanları yer değiştirmiş.", "C": "Karıştırılan unvan: Sıra tersten okunmuş.",
  "D": "Karıştırılan unvan: Kahraman ve Şanlı unvanları yer değiştirmiş."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True, gorsel=madalya_(["GAZİ", "KAHRAMAN", "ŞANLI"], fs=46), baz="ITA831_V04"))

# 7 · K7 · sıralama (metin, 4 öğe) · zor
S.append(Q("K7", "zor", "metin",
 "I. Maraş'ın Fransız işgalinden kurtulması\nII. Gümrü Antlaşması'nın imzalanması\nIII. Antep'in teslim olmak zorunda kalması\nIV. Kars'ın alınması\n\n"
 "<b>Yukarıdaki gelişmelerin eskiden yeniye doğru sıralanışı aşağıdakilerden hangisidir?</b>",
 ["I - IV - II - III", "IV - I - II - III", "I - II - IV - III", "IV - II - I - III"], "A",
 "Maraş (Şubat 1920) → Kars (Ekim 1920) → Gümrü (Aralık 1920) → Antep'in teslimi (Şubat 1921).",
 "I → IV → II → III. İki cephenin olayları iç içe sıralanır.", "Cevap A.",
 {"B": "Kronoloji: Maraş Şubat 1920'de, Kars'tan önce kurtulmuştur.", "C": "Kronoloji: Kars, Gümrü Antlaşması'ndan önce alınmıştır.",
  "D": "Kronoloji: Maraş'ın kurtuluşu Doğu harekâtından öncedir."},
 kalip="metin", beceri="kronoloji", sira_sabit=True))

# 8 · K8 · üç panel (Batı-Doğu-Güney) · orta
S.append(Q("K8", "orta", "şema",
 "Yukarıdaki panellerde Millî Mücadele'nin üç cephesi tanıtılmış, ortadaki panelin bilgisi boş bırakılmıştır.\n\n<b>Ortadaki panele aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Fransızlar ve Ermeni birliklerine karşı halkın Kuvayımilliye ile direnişi · Ankara Antlaşması", "Ermenistan'a karşı düzenli ordu · Gümrü Antlaşması",
  "Yunanlılara karşı düzenli ordu · Mudanya Ateşkes Antlaşması", "İngilizlere karşı halk direnişi · Lozan Antlaşması"], "A",
 "Doğu: Ermenistan/düzenli ordu/Gümrü · Güney: Fransız-Ermeni/halk/Ankara · Batı: Yunan/düzenli ordu/Mudanya.",
 "Panel 1 Doğu, panel 3 Batı dolu; ortadaki Güney.", "Cevap A.",
 {"B": "Tekrar: Bu bilgi Doğu paneline aittir.", "C": "Tekrar: Bu bilgi Batı paneline aittir.",
  "D": "Karıştırılan devlet: Güney'de İngilizlerle savaşılmamış, Lozan cephe antlaşması değildir."},
 kalip="görselli + uzun şıklı", beceri="karşılaştırma", uzun=True,
 gorsel=panel3(["Doğu Cephesi", "Güney Cephesi", "Batı Cephesi"], ["Ermenistan'a karşı düzenli ordu. Gümrü Antlaşması ile kapandı.", "?",
               "Yunanlılara karşı düzenli ordu. Mudanya Ateşkes Antlaşması ile sona erdi."]), baz="panel3"))

# 9 · K9 · D/Y · kolay
S.append(Q("K9", "kolay", "metin",
 "• Doğu Cephesi, Batı Cephesi'nden önce kapanmıştır.\n• Güney Cephesi'nde Yunanlılara karşı savaşılmıştır.\n• Gümrü Antlaşması Ermenistan ile imzalanmıştır.\n\n"
 "<b>Yukarıdaki yargılar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D - Y - D", "D - D - D", "Y - Y - D", "D - Y - Y"], "A",
 "Doğu 1920'de, Batı 1922'de kapanmıştır. Güney'de Fransızlarla savaşılmıştır.", "1 D · 2 Y · 3 D.", "Cevap A.",
 {"B": "Karıştırılan devlet: Güney'de Fransızlarla savaşılmıştır.", "C": "Kronoloji: Doğu Cephesi Batı'dan önce kapanmıştır.",
  "D": "Bilgi hatası: Gümrü Ermenistan ile imzalanmıştır."},
 kalip="metin", beceri="doğru-yanlış", sira_sabit=True))

# 10 · K10 · notlar · zor
S.append(Q("K10", "zor", "şema",
 "Ali, Ankara Antlaşması ile ilgili yukarıdaki notları hazırlamıştır. Öğretmeni notlardan birinin hatalı olduğunu söylemiştir.\n\n<b>Hatalı not hangisidir?</b>",
 ["I", "II", "III", "IV"], "D",
 "Ankara Antlaşması Sakarya Zaferi'nden sonra, Ekim 1921'de imzalanmıştır; Büyük Taarruz 1922'dedir.",
 "I Fransa TBMM'yi tanıdı (doğru) · II Güney Cephesi kapandı (doğru) · III Hatay'da özel yönetim (doğru) · IV 'Büyük Taarruz'dan sonra imzalandı' (hatalı).", "Cevap D.",
 {"A": "Doğru bilgi: Fransa TBMM'yi tanıyan ilk İtilaf devletidir.", "B": "Doğru bilgi: Güney Cephesi bu antlaşmayla kapanmıştır.",
  "C": "Doğru bilgi: Hatay için özel yönetim kabul edilmiştir."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=notlar("Ali'nin notları · Ankara Antlaşması", ["Fransa, TBMM Hükûmeti'ni tanıyan ilk İtilaf devleti oldu.", "Güney Cephesi'ndeki savaş sona erdi.",
   "Hatay'daki Türkler için özel bir yönetim kurulması kabul edildi.", "Antlaşma, Büyük Taarruz'un kazanılmasından sonra imzalandı."]), baz="ITA831_V07"))

# 11 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["5", "6", "7", "8"], "B",
 "Maraş'a 'Kahraman' unvanı 1973'te verilmiştir; Urfa direnişinin önderi Ali Saip Bey'dir; Adana bir unvan almamıştır.",
 "Kök 'Maraş'a Kahraman unvanı 1921'de verildi.' Y → sağ kutu 'Urfa direnişinin önderi Ali Saip Bey'dir.' D → c kutusu 'Adana Şanlı unvanını aldı.' Y → 6.",
 "6 numaralı çıkış. Cevap B.",
 {"A": "Hatalı değerlendirme: Adana'nın Şanlı unvanı aldığı sanılmış (unvan Urfa'nındır).", "C": "Hatalı değerlendirme: Ali Saip Bey yargısı yanlış sayılmış, d kutusu doğru sayılmış.",
  "D": "Hatalı değerlendirme: Ali Saip Bey yargısı yanlış sayılmış ve d kutusu da yanlış değerlendirilmiş."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Maraş'a 'Kahraman' unvanı 1921'de verildi.", ["Sütçü İmam Antep'te savaştı.", "Urfa direnişinin önderi Ali Saip Bey'dir."],
             ["Antep 1920'de kurtuldu.", "Şahin Bey Antep'te şehit oldu.", "Adana 'Şanlı' unvanını aldı.", "Antep 'Kahraman' unvanını aldı."]), baz="ITA831_V13"))

# 12 · K13 · diyalog (metin) · orta
S.append(Q("K13", "kolay", "metin",
 "Sınıfta Doğu Cephesi'nin TBMM'ye katkıları tartışılırken öğrenciler şunları söylemiştir:\n\n"
 "Elif: “TBMM bu cephede kazandığı başarıyla iç isyanlara karşı da güçlendi, halkın moralini yükseltti.”\n"
 "Can: “Bu cephenin kapanması, Batı'daki Yunan ilerleyişinin hemen durmasını sağladı.”\n"
 "Zeynep: “Doğu'nun güvenliği sağlanınca Sovyet Rusya ile ilişkiler kolaylaştı.”\n\n<b>Hangi öğrencilerin söylediği Doğu Cephesi'nin sonuçlarıyla uyumludur?</b>",
 ["Elif ve Zeynep", "Yalnız Can", "Can ve Zeynep", "Elif, Can ve Zeynep"], "A",
 "Doğu'daki başarı TBMM'nin moralini ve gücünü artırmış, Sovyet Rusya ile ilişkileri kolaylaştırmıştır. Yunan ilerleyişi Batı'daki savaşlarla durdurulmuştur.",
 "Elif uyumlu · Can uyumsuz (Yunan ilerleyişi İnönü ve Sakarya'da durduruldu) · Zeynep uyumlu.", "Cevap A.",
 {"B": "Ters değerlendirme: Can'ın söylediği, Doğu'nun doğrudan sonucu değildir.", "C": "Hatalı değerlendirme: Can'ın söylediği yanlıştır, Elif'in söylediği doğrudur.",
  "D": "Aşırı genelleme: Can'ın söylediği Batı Cephesi'ndeki savaşların sonucudur."},
 kalip="bağlam", beceri="görüş değerlendirme", baglam=True))

# 13 · Tip3c · venn · orta
S.append(Q("Tip3c", "orta", "şema",
 "Yukarıdaki Venn şemasında Gümrü ve Ankara antlaşmalarının bazı özellikleri gösterilmiştir. Bir öğrenci şemaya bakarak “Her iki antlaşma da TBMM'nin "
 "bir cephede askerî başarı kazanmasının ardından imzalanmıştır.” sonucuna varmıştır.\n\n"
 "<b>Öğrencinin bu sonuca ulaşabilmesi için şemaya ek olarak aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["Ankara Antlaşması'nın Sakarya Zaferi'nden sonra imzalandığını", "Gümrü Antlaşması'nın Ermenistan ile imzalandığını",
  "Ankara Antlaşması ile Hatay'da özel yönetim kurulduğunu", "Her iki antlaşmanın da bir cepheyi kapattığını"], "A",
 "Gümrü Doğu'daki askerî başarının, Ankara Antlaşması ise Sakarya Zaferi'nin ardından imzalanmıştır.",
 "Şemada Gümrü'nün Kars'ın alınmasından sonra imzalandığı yazıyor; Ankara Antlaşması için askerî başarı bilgisi yok.", "Cevap A.",
 {"B": "Şemada zaten var: Taraf bilgisi sonucu desteklemez.", "C": "Şemada zaten var ve ilgisiz.", "D": "Şemada zaten var (ortak alan); askerî başarı bilgisini vermez."},
 kalip="görselli", beceri="ek bilgi belirleme",
 gorsel=venn("Gümrü (1920)", "Ankara (1921)", "Ermenistan ile\nKars'ın alınmasından sonra", "Bir cepheyi kapattı.\nTBMM imzaladı.", "Fransa ile\nHatay'a özel yönetim"),
 baz="ITA831_V09"))

# 14 · Tip3k · grafik (iki seri, temsilî) · zor
S.append(Q("Tip3k", "orta", "grafik",
 "Yukarıdaki temsilî grafikte, Antep savunması sırasında şehre aylık olarak ulaşabilen erzak miktarı gösterilmiştir.\n\n"
 "<b>Bu grafik, Antep savunmasıyla ilgili aşağıdaki yargılardan hangisini desteklemek için kullanılabilir?</b>",
 ["Kuşatma uzadıkça şehrin erzak durumu ağırlaşmıştır.", "Antep'e 'Gazi' unvanı TBMM tarafından verilmiştir.",
  "Antep'teki direnişin önderlerinden biri Şahin Bey'dir.", "Fransızlar Antep'ten Ankara Antlaşması gereği çekilmiştir."], "A",
 "Grafik yalnız erzak miktarındaki değişimi gösterir.",
 "Erzak miktarı aylar ilerledikçe azalıyor.", "Cevap A.",
 {"B": "Doğru ama grafikte yok.", "C": "Doğru ama grafikte yok.", "D": "Doğru ama grafikte yok."},
 kalip="grafikli", beceri="kanıt seçme",
 gorsel=cizgi(["Mayıs 1920", "Ağustos 1920", "Kasım 1920", "Ocak 1921"], [("Şehre ulaşan erzak (ton, temsilî)", [100, 70, 35, 10])], "Erzak (ton, temsilî)",
              baslik="Antep'e ulaşan erzak (temsilî)", ylim=(0, 120)),
 baz="grafik", cizim=dict(tur="çizgi grafik", tarif="100-70-35-10 temsilî.", sizdirma="Yok", durum="cizildi", cizen="matplotlib")))

# 15 · S2 · analoji · orta
S.append(Q("S2", "orta", "metin",
 "Bir okul takımı, il şampiyonasında ilk maçını kazanınca hem oyuncuların kendine güveni arttı hem de daha önce takımla ilgilenmeyen sponsorlar takıma destek vermek için görüşme istedi.\n\n"
 "<b>Bu durum Millî Mücadele Dönemi'ndeki hangi gelişmenin sonuçlarına benzer?</b>",
 ["Doğu Cephesi'ndeki başarının TBMM'nin hem iç hem dış itibarını artırması", "Güney'de halkın düzenli ordu olmadan Kuvayımilliye kurması",
  "İngilizlerin güneydeki şehirleri Fransızlara bırakması", "Antep halkının açlık nedeniyle şehri teslim etmek zorunda kalması"], "A",
 "İlk askerî başarı (Doğu) TBMM'ye halkın güvenini artırmış, dış dünyada muhatap alınmasını kolaylaştırmıştır.",
 "İlk maç ↔ ilk askerî başarı; güven ↔ iç destek; sponsorlar ↔ dış destek (Sovyet Rusya ile ilişkiler).", "Cevap A.",
 {"B": "Benzerlik yok: Örgütlenme bir başarının sonucu değildir.", "C": "Benzerlik yok: İşgalci devletler arasındaki devirdir.",
  "D": "Ters durum: Teslim olmak bir başarı değildir."},
 kalip="bağlam + uzun şıklı", beceri="analoji", baglam=True, uzun=True))

set_yaz(K, 7, S)
