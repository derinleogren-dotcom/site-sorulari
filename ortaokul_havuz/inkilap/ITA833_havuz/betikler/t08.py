from o833 import *
S = []

# 1 · K1 · öncüllü (belge) · orta
S.append(Q("K1", "orta", "belge",
 "Yukarıdaki belgede Mustafa Kemal'in 1922'de TBMM'de yaptığı bir konuşmada eğitimle ilgili söylediklerinin anlamı sadeleştirilerek aktarılmıştır.\n\n"
 "Bu belgeye göre,\nI. O dönemde okuma yazma bilmeyenlerin sayısı fazladır.\nII. Eğitimin halkın tamamına yayılması hedeflenmiştir.\n"
 "III. Eğitim yabancı okullara bırakılmıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B",
 "Mustafa Kemal eğitimin halkın bütününe yayılmasını ve okuma yazma bilmeyenlerin azaltılmasını istemiştir.",
 "I: 'okuma yazma bilmeyenlerin sayısını azaltmalıyız' · II: 'halkın tamamına yaymalıyız' · III: Belgede yok.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: II de belgeden çıkarılabilir.", "C": "Belgede yok: Eğitimin yabancı okullara bırakıldığına dair bilgi yoktur.",
  "D": "Belgede yok: III çıkarılamaz; I seçilmemiş."},
 kalip="öncüllü", kok_tipi="öncüllü",
 gorsel=belge_("eski", ["Konuşmanın özeti (1922, TBMM): Eğitim halkın tamamına yayılmalı, okuma yazma bilmeyenlerin sayısı azaltılmalıdır. Eğitim işleri hükûmetin en önemli görevidir."], fs=36), baz="ITA833_V08"))

# 2 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde bir müzede sergilenen 1920'li yıllara ait eğitim araçları canlandırılmıştır. Müze rehberi ziyaretçilere şunu söylemiştir: "
 "“Bu araçlar, savaş yıllarında bile eğitime verilen önemin tanıklarıdır.”\n\n"
 "<b>Rehberin bu sözüyle en çok ilişkilendirilebilecek gelişme aşağıdakilerden hangisidir?</b>",
 ["Maarif Kongresi'nin toplanması", "Sivas Kongresi'nin toplanması", "Mudanya Ateşkes Antlaşması'nın imzalanması", "Londra Konferansı'na katılınması"], "A",
 "Maarif Kongresi savaş sürerken eğitim konularını görüşmek için toplanmıştır.",
 "Söz 'savaş yıllarında eğitime verilen önem' vurgusu taşıyor.",
 "Cevap A.",
 {"B": "Konu dışı: Sivas Kongresi siyasi kararlar almıştır.", "C": "Konu dışı: Mudanya savaşı bitiren bir ateşkestir.",
  "D": "Konu dışı: Londra Konferansı diplomatik bir gelişmedir."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=masa("Müze · 1920'ler"), baz="ITA833_V04"))

# 3 · K3 · olumsuz · zor · uzun şıklı
S.append(Q("K3", "zor", "metin",
 "<b>Maarif Kongresi'nin önemiyle ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["Savaş ortamında bile eğitimin ihmal edilmediğini gösterir.", "Yeni Türk devletinin eğitim anlayışının ilk adımlarından biridir.",
  "Millî kültüre dayalı bir eğitim anlayışını ortaya koyar.", "Eğitimde birliği kongrenin hemen ardından tamamen sağlamıştır."], "D",
 "Eğitimde birlik 1924'te Tevhid-i Tedrisat Kanunu ile sağlanmıştır; kongre bu anlayışın temelini atmıştır.",
 "A, B, C kongrenin önemidir. D zamanlama bakımından yanlıştır.",
 "D. Cevap D.",
 {"A": "Söylenebilir: Kongre savaş sürerken toplanmıştır.", "B": "Söylenebilir: Kongre eğitim anlayışının temelini atmıştır.",
  "C": "Söylenebilir: Millî eğitim savunulmuştur."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 4 · K4 · grafik · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki grafikte bazı gelişmelerin, Maarif Kongresi'nin açılışından (16 Temmuz 1921) kaç gün sonra yaşandığı gösterilmiştir.\n\n"
 "<b>Grafiğe göre Başkomutanlık Kanunu'nun çıkarılması ile Sakarya Meydan Muharebesi'nin başlaması arasında kaç gün vardır?</b>",
 ["2", "18", "20", "38"], "B",
 "Başkomutanlık Kanunu 5 Ağustos 1921'de çıkarılmış; Sakarya Meydan Muharebesi 23 Ağustos 1921'de başlamıştır.",
 "38 - 20 = 18 gün.",
 "18 gün. Cevap B.",
 {"A": "Yanlış çubuk: Başkomutanlık ile Tekâlif-i Millîye Emirleri arası alınmış.", "C": "Yanlış değer: Başkomutanlık Kanunu'nun değeri alınmış.",
  "D": "Yanlış değer: Sakarya'nın değeri alınmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=cubuk(["Başkomutanlık\nKanunu", "Tekâlif-i Millîye\nEmirleri", "Sakarya\nbaşlangıcı"], [20, 22, 38], "Kongrenin açılışından sonra geçen gün",
              baslik="Maarif Kongresi'nden sonraki gelişmeler (1921)", ylim=(0, 45)), baz="grafik"))

# 5 · K5 · çok sütunlu · orta · bağlam
S.append(Q("K5", "orta", "metin",
 "Bir okulda “Maarif Kongresi” konulu bir canlandırma hazırlanmaktadır. Öğretmen, sahne dekorunun ve oyunda söylenecek sözlerin tarihî gerçeklere uygun olmasını istemektedir.\n\n"
 "<b>Aşağıdakilerin hangisinde dekor ve oyunda Mustafa Kemal'e söyletilecek düşünce tarihe uygun olarak birlikte verilmiştir?</b>",
 ["Dekor: 1921 yazında Ankara'da bir salon · Düşünce: Millî karaktere ve tarihe uygun bir eğitim",
  "Dekor: 1923'te İstanbul'da bir saray · Düşünce: Yabancı programların aynen alınması",
  "Dekor: 1919'da Sivas'ta bir okul · Düşünce: Manda ve himayenin kabul edilmesi",
  "Dekor: 1921 yazında Ankara'da bir salon · Düşünce: Eğitimin savaş sonrasına ertelenmesi"], "A",
 "Kongre 1921 yazında Ankara'da toplanmış; Mustafa Kemal millî karaktere ve tarihe uygun bir eğitim istemiştir.",
 "Hem dekor hem düşünce doğru olmalı.",
 "Cevap A.",
 {"B": "İki yönden hatalı: Yer, tarih ve düşünce yanlıştır.", "C": "İki yönden hatalı: Sivas 1919 siyasi kongredir; manda reddedilmiştir.",
  "D": "Düşünce hatalı: Mustafa Kemal eğitimi ertelememiştir."},
 kalip="bağlam", beceri="sınıflama", baglam=True, sira_sabit=True, uzun=True))

# 6 · K7 · merdiven · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki basamaklara 1921 yazında yaşanan gelişmeler harflerle karışık olarak yerleştirilmiştir.\n\n<b>Bu gelişmelerin kronolojik sıralanışı aşağıdakilerden hangisidir?</b>",
 ["R - P - T - S", "P - R - T - S", "R - T - P - S", "R - P - S - T"], "A",
 "Kütahya-Eskişehir Savaşları 10 Temmuz'da başladı; Maarif Kongresi 16 Temmuz, Başkomutanlık Kanunu 5 Ağustos, Sakarya 23 Ağustos 1921.",
 "R → P → T → S.",
 "Cevap A.",
 {"B": "Kronoloji: Kongre, Kütahya-Eskişehir Savaşları başladıktan sonra açılmıştır.", "C": "Kronoloji: Başkomutanlık Kanunu kongreden sonradır.",
  "D": "Kronoloji: Başkomutanlık Kanunu Sakarya'dan öncedir."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=merdiven_(["T. Başkomutanlık Kanunu", "S. Sakarya Meydan Muharebesi", "R. Kütahya-Eskişehir Savaşları'nın başlaması", "P. Maarif Kongresi"], fs=30), baz="merdiven"))

# 7 · K8 · Venn boşluk · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki şemada Maarif Kongresi ile Sivas Kongresi karşılaştırılmış, ortak özellik soru işaretiyle boş bırakılmıştır.\n\n<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Millî Mücadele döneminde toplanmıştır.", "İstanbul'da toplanmıştır.", "Öğretmenler katılmıştır.", "1921 yılında toplanmıştır."], "A",
 "İki kongre de Millî Mücadele döneminde toplanmıştır; Sivas 1919, Maarif 1921'dedir.",
 "Ortak alan iki kongre için de doğru olmalı.",
 "Cevap A.",
 {"B": "Hatalı: İkisi de İstanbul'da toplanmamıştır.", "C": "Yalnız Maarif Kongresi'ne aittir.", "D": "Yalnız Maarif Kongresi'ne aittir; Sivas 1919'dadır."},
 kalip="görselli", beceri="karşılaştırma",
 gorsel=venn("Maarif Kongresi", "Sivas Kongresi", "Eğitim konuları görüşüldü.", "?", "Heyet-i Temsiliye seçildi.", fs=34), baz="ITA833_V10"))

# 8 · K9 · notlar D/Y · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki not kâğıdında Mustafa Kemal'in öğretmenler ve eğitimle ilgili görüşleri hakkında ifadeler verilmiştir.\n\n<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - Y - Y", "D - Y - Y - D", "D - D - D - Y", "Y - D - Y - Y"], "A",
 "Mustafa Kemal yeni nesli öğretmenlerin eseri saymış, askerî zaferin asıl zafere zemin hazırladığını söylemiştir; öğretmenleri cepheye çağırmamış, eğitimi en önemli görev saymıştır.",
 "I D · II D · III Y · IV Y.",
 "D - D - Y - Y. Cevap A.",
 {"B": "Hatalı değerlendirme: II doğru, IV yanlıştır.", "C": "Hatalı değerlendirme: Öğretmenlerin cepheye gitmesi istenmemiştir.",
  "D": "Hatalı değerlendirme: I doğrudur."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=notlar("Mustafa Kemal ve öğretmenler", ["Yeni neslin öğretmenlerin eseri olacağını söyledi.", "Askerî zaferin asıl zafere zemin hazırladığını söyledi.",
                                                "Öğretmenlerin cepheye gitmesini istedi.", "Eğitimi devletin önemsiz işlerinden saydı."]), baz="notlar"))

# 9 · K10 · kavram hata · kolay
S.append(Q("K10", "kolay", "şema",
 "Bir öğrenci Maarif Kongresi ile ilgili yukarıdaki kavram haritasını hazırlamıştır.\n\n<b>Kavram haritasındaki bilgilerden hangisi yanlıştır?</b>",
 ["Tarih: 1921", "Yer: Ankara", "Katılanlar: öğretmenler", "Sonuç: Saltanat kaldırıldı"], "D",
 "Saltanat 1 Kasım 1922'de TBMM kararıyla kaldırılmıştır; Maarif Kongresi'nin sonucu değildir.",
 "Tarih, yer ve katılanlar doğru; sonuç dalı yanlış.",
 "Cevap D.",
 {"A": "Doğru bilgi: Kongre 1921'de toplanmıştır.", "B": "Doğru bilgi: Kongre Ankara'da toplanmıştır.", "C": "Doğru bilgi: Kongreye öğretmenler katılmıştır."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=kavram("Maarif Kongresi", ["Tarih: 1921", "Yer: Ankara", "Katılanlar: öğretmenler", "Sonuç: Saltanat kaldırıldı"], fs=36), baz="ITA833_V09"))

# 10 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["2", "3", "4", "6"], "C",
 "Kongre Millî Mücadele yıllarında toplanmış; Sevr'i onaylamamış; Mustafa Kemal ezbere dayalı eğitimi istememiştir.",
 "Kök D → sol kutu 'Sevr'i onayladı' Y → b kutusu 'ezbere dayalı eğitim istedi' Y → 4.",
 "4 numaralı çıkış. Cevap C.",
 {"A": "Hatalı değerlendirme: Kongrenin Sevr'i onayladığı doğru sanılmış.", "B": "Hatalı değerlendirme: Ezbere dayalı eğitimin istendiği doğru sanılmış.",
  "D": "Hatalı başlangıç: Kongrenin Millî Mücadele yıllarında toplandığı yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Maarif Kongresi Millî Mücadele yıllarında toplanmıştır.",
             ["Kongre Sevr Antlaşması'nı onaylamıştır.", "Kongre Cumhuriyet'in ilanından sonra toplanmıştır."],
             ["Kongre İstanbul'da toplanmıştır.", "Mustafa Kemal ezbere dayalı eğitimi istemiştir.",
              "Kongre 1930'da toplanmıştır.", "Kongreye yabancılar katılmıştır."]), baz="ITA833_V14"))

# 11 · Tip3c · bağlam · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğrenci şu yorumu yapmıştır: “Maarif Kongresi'nin toplanması, TBMM Hükûmeti'nin yalnızca bir savaş yönetimi gibi değil, bir devlet gibi hareket ettiğini gösterir.”\n\n"
 "<b>Öğrencinin bu yorumu yapabilmesi için aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["Eğitim gibi kamu hizmetlerinin bir devletin temel görevleri arasında yer aldığını", "Kongrenin 16 Temmuz 1921'de açıldığını",
  "Kongreye Anadolu'nun çeşitli yerlerinden öğretmenlerin geldiğini", "Yunan ordusunun 1921 yazında Eskişehir'i aldığını"], "A",
 "Bir yönetimin eğitim gibi kamu hizmetlerini düzenlemesi, onun devlet niteliği taşıdığını gösterir.",
 "Yorumun anahtarı 'devlet gibi'; devletin görevleri bilinmeli.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Tarih bilgisi devlet niteliğini açıklamaz.", "C": "Doğru ama ilgisiz: Katılımcılarla ilgilidir.",
  "D": "Doğru ama ilgisiz: Askerî bir bilgidir."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 12 · Tip3d · düzeltme · kolay
S.append(Q("Tip3d", "kolay", "metin",
 "Bir öğrenci defterine şu cümleyi yazmıştır: “Maarif Kongresi'nin açılış konuşmasını İsmet Paşa yapmıştır.”\n\n<b>Bu cümlenin doğru olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“İsmet Paşa” yerine “Mustafa Kemal” yazılmalıdır.", "“açılış” yerine “kapanış” yazılmalıdır.",
  "“Maarif Kongresi'nin” yerine “Sivas Kongresi'nin” yazılmalıdır.", "“İsmet Paşa” yerine “Kâzım Karabekir” yazılmalıdır."], "A",
 "Maarif Kongresi'nin açılış konuşmasını Mustafa Kemal yapmıştır.",
 "Hata konuşmayı yapan kişide.",
 "Cevap A.",
 {"B": "Hata sürer: Kişi yine yanlıştır.", "C": "Yeni hata: Cümle başka bir kongreye kayar.", "D": "Hata sürer: Kâzım Karabekir Doğu Cephesi komutanıdır."},
 kalip="", beceri="düzeltme"))

# 13 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “Mustafa Kemal eğitimi, Millî Mücadele'nin ayrılmaz bir parçası olarak görmüştür.”\n\n<b>Aşağıdakilerden hangisi bu sonucu destekleyen en güçlü kanıttır?</b>",
 ["Savaş sürerken cepheden gelerek Maarif Kongresi'nin açılış konuşmasını yapması", "Kongrenin Ankara'da toplanması",
  "Kongrenin Maarif Vekâleti tarafından düzenlenmesi", "Kongreye kadın öğretmenlerin de katılması"], "A",
 "Mustafa Kemal savaşın ortasında eğitime zaman ayırmış; bu, eğitimi mücadelenin parçası saydığını gösterir.",
 "Kanıt hem savaşı hem eğitimi birlikte içermeli.",
 "Cevap A.",
 {"B": "Zayıf kanıt: Yer bilgisi Mustafa Kemal'in yaklaşımını göstermez.", "C": "Zayıf kanıt: Düzenleyen kurumla ilgilidir.",
  "D": "Zayıf kanıt: Katılımcılarla ilgilidir."},
 kalip="", beceri="kanıt değerlendirme"))

# 14 · S2 · analoji · zor
S.append(Q("S2", "zor", "metin",
 "Bir ilaç hastalığın belirtilerini giderir; aşı ise hastalığın yeniden ortaya çıkmasını önler.\n\n"
 "<b>Mustafa Kemal'in görüşleri dikkate alındığında, bağımsızlığın korunması açısından “aşı”ya benzetilebilecek olan aşağıdakilerden hangisidir?</b>",
 ["Millî ve çağdaş eğitimle bilinçli nesiller yetiştirilmesi", "Düşman ordusunun cepheden çıkarılması",
  "Londra Konferansı'na heyet gönderilmesi", "Ordunun Sakarya'nın doğusuna çekilmesi"], "A",
 "Askerî zafer işgali (hastalığı) giderir; eğitim ise bağımsızlığın kalıcı olmasını sağlar.",
 "İlaç = askerî zafer (bugünkü tehlikeyi giderir) · Aşı = eğitim (geleceği korur).",
 "Cevap A.",
 {"B": "Yanıltıcı benzerlik: Askerî zafer 'ilaç'a benzer; var olan tehlikeyi giderir.", "C": "Benzerlik yok: Diplomatik bir girişimdir.",
  "D": "Benzerlik yok: Askerî bir harekettir."},
 kalip="", beceri="analoji"))

# 15 · S3 · numara toplamı · orta
S.append(Q("S3", "orta", "şema",
 "Yukarıdaki tabloda numaralandırılmış ifadeler verilmiştir. Doğru olan ifadelerin numaraları toplanacaktır.\n\n<b>Buna göre elde edilecek toplam kaçtır?</b>",
 ["4", "8", "9", "13"], "C",
 "Kongre 1921'de Ankara'da toplandı; kadın öğretmenler katıldı; Başkomutanlık Kanunu'ndan (5 Ağustos) önce toplandı; millî eğitim programı görüşüldü.",
 "1 (D) + 2 (Y) + 3 (D) + 4 (Y) + 5 (D) → 1 + 3 + 5 = 9.",
 "9. Cevap C.",
 {"A": "Hatalı değerlendirme: Yalnız 1 ve 3 doğru sanılmış.", "B": "Hatalı değerlendirme: 3 ve 5 doğru, 1 yanlış sanılmış.",
  "D": "Hatalı değerlendirme: 4. ifade de doğru sanılmış."},
 kalip="görselli", beceri="kodlama", sira_sabit=True,
 gorsel=tablo(["No", "İfade"], [["1", "Maarif Kongresi 1921'de toplandı."], ["2", "Kongre İstanbul'da toplandı."], ["3", "Kongreye kadın öğretmenler de katıldı."],
                                ["4", "Kongre, Başkomutanlık Kanunu'ndan sonra toplandı."], ["5", "Kongrede millî eğitim programı görüşüldü."]], fs=32), baz="ITA833_V11"))

set_yaz(K, 8, S)
