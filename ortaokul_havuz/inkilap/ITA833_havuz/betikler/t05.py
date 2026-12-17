from o833 import *
S = []

# 1 · H1 · harita · kolay
S.append(Q("H1", "kolay", "şema",
 "Yukarıdaki haritada 1921 yazında Yunan ordusunun ilerleyiş yönü kesikli oklarla gösterilmiştir. Okların yöneldiği şehirde, aynı günlerde bir eğitim kongresi toplanmıştır.\n\n"
 "<b>Bu kongrenin toplandığı şehir haritada hangi numarayla gösterilmiştir?</b>",
 ["I", "II", "III", "IV"], "A",
 "Maarif Kongresi Temmuz 1921'de Ankara'da toplanmıştır; Yunan ordusunun hedefi Ankara'ydı.",
 "Oklar Afyon ve Kütahya'dan Eskişehir'e, oradan Ankara (I) yönüne uzanıyor.",
 "I. Cevap A.",
 {"B": "Harita okuma: Eskişehir okların geçtiği yerdir; kongre burada toplanmamıştır.", "C": "Harita okuma: Afyon okların başladığı yerlerdendir.",
  "D": "Harita okuma: Konya okların yöneldiği yer değildir."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=cephe_haritasi([("I", S_["Ankara"], "Ankara"), ("II", S_["Eskişehir"], "Eskişehir"), ("III", S_["Afyon"], "Afyon"), ("IV", S_["Konya"], "Konya")],
                       oklar=[([S_["Afyon"], S_["Kütahya"], S_["Eskişehir"]], "#2f6496", True), ([(30.75, 39.6), (31.6, 39.7), (32.4, 39.85)], "#2f6496", True)],
                       bbox=(28.6, 37.5, 34.0, 40.7)), baz="harita:yakin"))

# 2 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "Mustafa Kemal, eğitimin öğrencilere yalnızca bilgi yüklemekle yetinmemesini; onları hayatta başarılı, üretken ve çalışkan bireyler olarak yetiştirmesini istemiştir.\n\n"
 "Bu görüşe göre,\nI. Eğitimin hayata ve uygulamaya dönük olması istenmiştir.\nII. Ezbere dayalı eğitim desteklenmiştir.\n"
 "III. Eğitim, ülkenin kalkınmasıyla ilişkilendirilmiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C",
 "Hayatta başarılı ve üretken bireyler yetiştirmek uygulamalı eğitimi ve kalkınmayı amaçlar.",
 "I: 'yalnızca bilgi yüklemekle yetinmemesi' · III: 'üretken bireyler' · II: Görüşle çelişir.",
 "I ve III. Cevap C.",
 {"A": "Eksik çıkarım: III de çıkarılabilir.", "B": "Ters çıkarım: Ezber desteklenmemiştir.", "D": "Ters çıkarım: II yanlıştır; I seçilmemiş."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · iki panel · orta
S.append(Q("K2", "orta", "resim",
 "Yukarıdaki görselde Millî Mücadele yıllarında iki farklı görev alanı canlandırılmış, panellerin altına bu görevler yazılmıştır. Sağdaki panelin yazısı tamamlanmamıştır.\n\n"
 "<b>Mustafa Kemal'in eğitim ve öğretmenlerle ilgili görüşleri dikkate alındığında soru işaretli yere aşağıdakilerden hangisi yazılabilir?</b>",
 ["Vatanın geleceğini kurar.", "Cepheye silah taşır.", "Yabancı eğitim programlarını uygular.", "Savaş bitince göreve başlar."], "A",
 "Mustafa Kemal öğretmenleri yeni nesli yetiştiren, askerî zaferi kalıcı kılacak kişiler olarak görmüştür.",
 "Sol: Asker · vatanı korur. Sağ: Öğretmen · ? → geleceği kurar.",
 "Cevap A.",
 {"B": "Görev karışıklığı: Öğretmenin görevi cepheye silah taşımak değildir.", "C": "Ters anlam: Yabancı etkilerden uzak bir eğitim istenmiştir.",
  "D": "Ters anlam: Eğitim savaş sırasında da sürdürülmüştür."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=cephe_okul("Asker · vatanı korur.", "Öğretmen · ?"), baz="ITA833_V02"))

# 4 · K3 · olumsuz · zor · uzun şıklı
S.append(Q("K3", "zor", "metin",
 "Maarif Kongresi'ne erkek öğretmenlerle birlikte kadın öğretmenler de katılmıştır.\n\n<b>Bu durumla ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["Kadınların eğitim hayatındaki yerine önem verildiğinin bir göstergesidir.", "Kadın öğretmenlerin millî eğitim çalışmalarına katkı sağladığını gösterir.",
  "Kongrenin eğitim çalışanlarını bir araya getirdiğini gösterir.", "Kadınlara seçme ve seçilme hakkının bu kongrede tanındığını gösterir."], "D",
 "Kadın öğretmenlerin katılımı eğitimde kadına verilen önemi gösterir; siyasi haklar ise 1930 ve 1934'te tanınmıştır.",
 "A, B, C katılımla ilgilidir. D siyasi haklarla ilgilidir ve kongreyle ilgisi yoktur.",
 "D. Cevap D.",
 {"A": "Söylenebilir: Kadınların eğitimdeki yeri önemsenmiştir.", "B": "Söylenebilir: Kadın öğretmenler çalışmalara katılmıştır.",
  "C": "Söylenebilir: Kadın ve erkek öğretmenler bir araya gelmiştir."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · grafik · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki zaman grafiğinde eğitim alanındaki bazı gelişmelerin gerçekleştiği yıllar gösterilmiştir.\n\n"
 "<b>Grafiğe göre Maarif Kongresi'nden sonra gerçekleşen iki gelişme arasında kaç yıl vardır?</b>",
 ["1", "3", "4", "7"], "C",
 "Tevhid-i Tedrisat 1924'te, Harf İnkılabı 1928'de gerçekleşmiştir.",
 "Kongreden (1921) sonraki iki gelişme: 1924 ve 1928 → 4 yıl.",
 "4 yıl. Cevap C.",
 {"A": "Yanlış çubuk: Maarif Vekâleti ile kongre arası alınmış.", "B": "Yanlış çubuk: Kongre ile Tevhid-i Tedrisat arası alınmış.",
  "D": "Yanlış çubuk: Kongre ile Harf İnkılabı arası alınmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=gantt(["Maarif Vekâleti", "Maarif Kongresi", "Tevhid-i Tedrisat", "Harf İnkılabı"], [(1919.85, 1920.15), (1920.85, 1921.15), (1923.85, 1924.15), (1927.85, 1928.15)],
              [(y, str(y)) for y in range(1919, 1931)], baslik="Eğitim alanındaki bazı gelişmeler"), baz="grafik"))

# 6 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda bazı kavramlar, sağda bu kavramlarla ilgili açıklamalar verilmiştir. Sağdaki açıklamalardan biri açıkta kalacaktır.\n\n<b>Kavramlar ile açıklamalar nasıl eşleştirilmelidir?</b>",
 ["1-b, 2-a, 3-c", "1-a, 2-b, 3-c", "1-b, 2-a, 3-d", "1-c, 2-a, 3-b"], "A",
 "Millî eğitim tarih ve kültüre, çağdaş eğitim bilim ve akla dayanır; Maarif Kongresi'nde eğitimin esasları savaş sırasında tartışılmıştır.",
 "1 → b · 2 → a · 3 → c · d açıkta.",
 "Cevap A.",
 {"B": "Ters eşleşme: Millî ve çağdaş eğitimin açıklamaları yer değiştirmiş.", "C": "Hatalı eşleşme: Kongrede yabancı programlara bağlanma savunulmamıştır.",
  "D": "Kayma: Millî eğitim ile kongre yer değiştirmiş."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Millî eğitim", "Çağdaş eğitim", "Maarif Kongresi"], ["Bilim ve akla dayalı öğretim", "Türk tarihi ve kültürüne dayalı öğretim",
                                                                    "Eğitimin esaslarının savaş sırasında tartışılması", "Eğitimin yabancı programlara bağlanması"], fs=32), baz="ITA833_V15"))

# 7 · K7 · sıralama · zor
S.append(Q("K7", "zor", "metin",
 "I. Mustafa Kemal'e Başkomutanlık yetkisi verildi.\nII. Maarif Kongresi Ankara'da açıldı.\nIII. Kütahya-Eskişehir Savaşları başladı.\n"
 "IV. Türk ordusu Sakarya Nehri'nin doğusuna çekildi.\n\n<b>Yukarıdaki gelişmelerin kronolojik sıralanışı aşağıdakilerden hangisidir?</b>",
 ["III - II - IV - I", "II - III - IV - I", "III - II - I - IV", "III - IV - II - I"], "A",
 "Kütahya-Eskişehir 10 Temmuz'da başladı; kongre 16 Temmuz'da açıldı; savaşların sonunda ordu Sakarya'nın doğusuna çekildi; 5 Ağustos 1921'de Başkomutanlık Kanunu çıkarıldı.",
 "10 Temmuz → 16 Temmuz → Temmuz sonu → 5 Ağustos.",
 "Cevap A.",
 {"B": "Kronoloji: Kongre, savaşlar başladıktan sonra açılmıştır.", "C": "Kronoloji: Başkomutanlık çekilmeden sonradır.",
  "D": "Kronoloji: Çekilme kongreden sonradır."},
 kalip="", beceri="kronoloji", sira_sabit=True))

# 8 · K8 · üç panel boşluk · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki panellerde eğitim alanındaki gelişmeler sırasıyla verilmiş, ortadaki panel boş bırakılmıştır.\n\n<b>Ortadaki panele aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Tevhid-i Tedrisat Kanunu: Öğretim birleştirildi.", "Sivas Kongresi: Heyet-i Temsiliye seçildi.",
  "Sakarya Meydan Muharebesi: Yunan ilerleyişi durduruldu.", "Mudanya Ateşkesi: Savaş sona erdi."], "A",
 "1924'te Tevhid-i Tedrisat Kanunu ile bütün okullar tek bir bakanlığa bağlanmıştır.",
 "Paneller eğitimle ilgili: 1921 kongre → 1924 ? → 1928 Harf İnkılabı.",
 "Cevap A.",
 {"B": "Konu ve kronoloji: Sivas Kongresi 1919'dadır ve siyasidir.", "C": "Konu: Askerî bir gelişmedir.", "D": "Konu ve kronoloji: 1922'dedir ve askerî-diplomatiktir."},
 kalip="görselli", beceri="kronoloji",
 gorsel=panel3(["1921", "1924", "1928"], ["Maarif Kongresi: Millî eğitim anlayışı ortaya kondu.", "?", "Harf İnkılabı: Okuma yazma kolaylaştı."], fs=38), baz="panel3"))

# 9 · K9 · kartlar D/Y · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal ile ilgili ifadeler verilmiştir.\n\n<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - Y - D", "Y - D - Y - D", "Y - D - D - D", "Y - Y - Y - D"], "B",
 "Mustafa Kemal kongrenin ertelenmesine izin vermemiş, açılış konuşmasını yapmış, millî bir program istemiş ve eğitimi devletin en önemli görevlerinden saymıştır.",
 "I Y · II D · III Y · IV D.",
 "Y - D - Y - D. Cevap B.",
 {"A": "Hatalı değerlendirme: Ertelemeye izin verilmemiştir.", "C": "Hatalı değerlendirme: Batı'nın programlarının aynen alınması istenmemiştir.",
  "D": "Hatalı değerlendirme: Açılış konuşmasını Mustafa Kemal yapmıştır."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=kartlar(["Kongrenin ertelenmesi önerisini kabul etti.", "Kongrenin açılış konuşmasını yaptı.",
                 "Batı'nın eğitim programlarının aynen alınmasını istedi.", "Eğitimi devletin en önemli görevlerinden saydı."], fs=40), baz="ITA833_V13"))

# 10 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["4", "6", "7", "8"], "D",
 "Kongre Sakarya'dan önce toplanmış; kongreye öğretmenler katılmış; Mustafa Kemal yabancı etkilerden uzak bir eğitim istemiştir.",
 "Kök Y → sağ kutu 'yalnızca milletvekilleri katıldı' Y → d kutusu 'yabancı etkileri savunmuştur' Y → 8.",
 "8 numaralı çıkış. Cevap D.",
 {"A": "Hatalı başlangıç: Kongrenin Sakarya'dan sonra toplandığı doğru sanılmış.", "B": "Hatalı değerlendirme: Kongreye milletvekillerinin katıldığı doğru sanılmış.",
  "C": "Hatalı değerlendirme: Yabancı etkilere açık eğitim istendiği doğru sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Maarif Kongresi, Sakarya zaferinden sonra toplanmıştır.",
             ["Kongre Ankara'da toplanmıştır.", "Kongreye yalnızca milletvekilleri katılmıştır."],
             ["Kongrenin açılışını Mustafa Kemal yapmıştır.", "Kongre 1921'de toplanmıştır.",
              "Kongrede eğitim konuşulmuştur.", "Mustafa Kemal yabancı etkileri savunmuştur."]), baz="ITA833_V14"))

# 11 · K13 · görüş · orta
S.append(Q("K13", "orta", "şema",
 "Yukarıdaki balonlarda üç öğrencinin, Maarif Kongresi'nin savaş sırasında toplanmasıyla ilgili yorumları verilmiştir.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Defne", "Defne ve Ali", "Ali ve Elif", "Defne ve Elif"], "A",
 "Kongre savaş sonrasının da düşünüldüğünü gösterir. Savaş durdurulmamış; kongrede eğitim konuları görüşülmüştür.",
 "Defne (D) · Ali (Y) · Elif (Y).",
 "Yalnız Defne. Cevap A.",
 {"B": "Hatalı değerlendirme: Cephedeki savaş durdurulmamıştır.", "C": "Hatalı değerlendirme: İki yorum da yanlıştır.",
  "D": "Hatalı değerlendirme: Kongrede savaş taktikleri değil eğitim konuşulmuştur."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["defne", "ali", "elif"], ["Kongre, savaştan sonra yapılacakların da düşünüldüğünü gösterir.", "Kongre toplanınca cephedeki savaş durdurulmuştur.",
                                             "Öğretmenler kongrede savaş taktiklerini görüşmüştür."], fs=34), baz="ITA833_V12"))

# 12 · Tip3c · bağlam · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğrenci, Maarif Kongresi ile ilgili şu yorumu yapmıştır: “Kongreye kadın öğretmenlerin de katılması, dönemine göre önemli bir gelişmedir.”\n\n"
 "<b>Öğrencinin bu yorumu yapabilmesi için aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["O dönemde kadınların mesleki ve toplumsal hayatta sınırlı yer bulabildiğini", "Kongrenin Ankara'da toplandığını",
  "Kongrenin Kütahya-Eskişehir Savaşları sürerken toplandığını", "Mustafa Kemal'in kongrenin açılış konuşmasını yaptığını"], "A",
 "'Dönemine göre önemli' yargısı, dönemin kadınlar için koşullarının bilinmesini gerektirir.",
 "Yorumun anahtarı 'dönemine göre' ifadesi.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Yer bilgisi yorumu desteklemez.", "C": "Doğru ama ilgisiz: Savaşla ilgilidir, kadınların durumuyla değil.",
  "D": "Doğru ama ilgisiz: Açılışla ilgilidir."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 13 · Tip3d · düzeltme · orta · uzun şıklı
S.append(Q("Tip3d", "orta", "metin",
 "Bir öğrenci defterine şu cümleyi yazmıştır: “Mustafa Kemal Maarif Kongresi'nde eğitimin yalnızca millî olmasını yeterli görmüş, çağdaş olmasına gerek görmemiştir.”\n\n"
 "<b>Bu cümlenin doğru olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“yalnızca millî olmasını yeterli görmüş, çağdaş olmasına gerek görmemiştir” yerine “hem millî hem de çağdaş olması gerektiğini savunmuştur” yazılmalıdır.",
  "“Maarif Kongresi'nde” yerine “Erzurum Kongresi'nde” yazılmalıdır.", "“millî” ile “çağdaş” sözcüklerinin yerleri değiştirilmelidir.",
  "“Mustafa Kemal” yerine “İstanbul Hükûmeti” yazılmalıdır."], "A",
 "Mustafa Kemal eğitimin hem millî hem çağdaş olmasını istemiştir.",
 "Hata eğitim anlayışının yarısının dışlanmasındadır.",
 "Cevap A.",
 {"B": "Yeni hata: Erzurum Kongresi eğitim kongresi değildir.", "C": "Hata sürer: Bu kez millî yön dışlanır.",
  "D": "Yeni hata: Kongrede görüş bildiren Mustafa Kemal'dir."},
 kalip="uzun şıklı", beceri="düzeltme", uzun=True))

# 14 · S1 · belge · orta
S.append(Q("S1", "orta", "belge",
 "Yukarıdaki belgede Mustafa Kemal'in Büyük Taarruz'dan sonra, 1922'de öğretmenlere yaptığı bir konuşmadan sadeleştirilmiş bir bölüm verilmiştir.\n\n"
 "<b>Bu konuşmada öğretmenlere yüklenen görev aşağıdakilerden hangisidir?</b>",
 ["Askerî zaferi eğitimle kalıcı hâle getirmek", "Ordunun yerine cephede savaşmak",
  "Eğitimi askerî zaferden sonra önemsiz saymak", "Yalnızca okuma yazma öğretmekle yetinmek"], "A",
 "Mustafa Kemal ordunun zaferinin asıl zafer için zemin hazırladığını, asıl zaferi öğretmenlerin kazanacağını söylemiştir.",
 "Belgede: 'zemin hazırlamıştır', 'gerçek zaferi siz kazanacak ve yaşatacaksınız'.",
 "Cevap A.",
 {"B": "Yanlış yorum: 'Ordu' sözcüğü mecazdır; cephe kastedilmemiştir.", "C": "Ters anlam: Eğitim zaferin devamı sayılmıştır.",
  "D": "Belgede yok: Görev daha geniştir; zaferi yaşatmaktır."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("eski", ["“Ordularımızın kazandığı zafer, sizin ve sizin ordularınızın zafer kazanması için ancak zemin hazırlamıştır. "
                        "Gerçek zaferi siz kazanacak ve siz yaşatacaksınız.”"], fs=38), baz="ITA833_V08"))

# 15 · S2 · analoji · kolay
S.append(Q("S2", "kolay", "metin",
 "Bir bahçıvanın bahçesinin etrafına çit örmesi bahçeyi korur; ancak bahçeye fide dikmezse bahçe yıllar sonra boş kalır.\n\n"
 "<b>Bu benzetmedeki “çit” ve “fide”, Mustafa Kemal'in görüşlerinde aşağıdakilerin hangisiyle eşleşir?</b>",
 ["Çit: eğitimle yetişen yeni nesil · Fide: askerî zafer", "Çit: eğitim · Fide: yabancı programlar",
  "Çit: askerî zafer · Fide: eğitimle yetişen yeni nesil", "Çit: Ankara · Fide: İstanbul"], "C",
 "Askerî zafer vatanı korur; eğitim ise geleceği yetiştirir.",
 "Çit = koruma (ordu) · Fide = gelecek (eğitim, yeni nesil).",
 "Cevap C.",
 {"A": "Ters eşleşme: Koruyan çit askerî güçtür.", "B": "Hatalı eşleşme: Yabancı programlar istenmemiştir.", "D": "Konu dışı: Yer adları benzetmeye uymaz."},
 kalip="", beceri="analoji", sira_sabit=True))

set_yaz(K, 5, S)
