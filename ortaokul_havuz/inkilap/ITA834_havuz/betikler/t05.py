from o834 import *
S = []

# 1 · H1 · harita · orta
C_ = dict(S_, Kastamonu=(33.78, 41.38))
S.append(Q("H1", "orta", "şema",
 "Yukarıdaki haritada Ağustos 1921'de Tekâlif-i Millîye komisyonlarında toplanan malzemenin bazı şehirlerden cepheye gönderilişi temsilî olarak oklarla gösterilmiştir.\n\n"
 "<b>Haritadaki bilgiler aşağıdaki yargılardan hangisini destekler?</b>",
 ["Anadolu'nun farklı yerlerinden toplanan malzeme ortak bir amaç için cepheye ulaştırılmıştır.",
  "Ordunun ihtiyaçları yalnızca Ankara'dan karşılanmıştır.",
  "Toplanan malzeme deniz yoluyla yurt dışına gönderilmiştir.",
  "Cephe Doğu Anadolu'da bulunmaktadır."], "A",
 "Tekâlif-i Millîye bütün Anadolu'da uygulanmış, farklı bölgelerden gelen malzeme batıdaki cepheye ulaştırılmıştır.",
 "Oklar Kastamonu, Sivas, Kayseri ve Konya'dan batıdaki cephe bölgesine yönelir.",
 "Cevap A.",
 {"B": "Ters bilgi: Oklar dört ayrı şehirden çıkmaktadır.", "C": "Haritada yok: Oklar iç bölgeden cepheye yönelir.",
  "D": "Yön hatası: Okların ucu batıdadır."},
 kalip="görselli", beceri="harita okuma", uzun=True,
 gorsel=harita((28.6, 36.6, 38.4, 42.3), [], noktalar=[C_[k] for k in ("Kastamonu", "Sivas", "Kayseri", "Konya")] + [S_["Polatlı"]],
               oklar=[([C_["Kastamonu"], (32.6, 40.5), (32.2, 39.85)], "#2d5f8b", True), ([C_["Sivas"], (35.0, 39.95), (32.4, 39.65)], "#2d5f8b", True),
                      ([C_["Kayseri"], (34.0, 39.2), (32.35, 39.45)], "#2d5f8b", True), ([C_["Konya"], (32.3, 38.6), (32.05, 39.3)], "#2d5f8b", True)],
               yazilar=[("Kastamonu", (33.78, 41.62), 32), ("Sivas", (37.02, 39.5), 32), ("Kayseri", (35.48, 38.48), 32), ("Konya", (32.48, 37.62), 32),
                        ("Cephe", (31.2, 39.35), 36)]), baz="harita:orta"))

# 2 · K1 · öncüllü · zor
S.append(Q("K1", "zor", "metin",
 "Tekâlif-i Millîye Emirleri ile toplanan malzeme sayesinde ordunun eksikleri büyük ölçüde giderildi. Kısa süre sonra Türk ordusu, Sakarya Meydan Muharebesi'nde Yunan ordusunu durdurdu.\n\n"
 "Bu bilgilere göre,\nI. Halkın desteği askerî başarıyı etkilemiştir.\nII. Sakarya zaferi yalnızca halkın desteği sayesinde kazanılmıştır.\n"
 "III. Ordu ile halk arasında güçlü bir bağ kurulmuştur.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C",
 "Halkın katkısı zaferin önemli etkenlerinden biridir ama tek etkeni değildir.",
 "I: Eksikler giderildi, ardından zafer geldi. III: Halk ordunun ihtiyaçlarını karşıladı. II: 'yalnızca' ifadesi komuta, askerlerin kahramanlığı gibi etkenleri yok sayar.",
 "I ve III. Cevap C.",
 {"A": "Eksik çıkarım: Halk ile ordu arasındaki bağ da metinden çıkarılabilir.", "B": "Aşırı genelleme: 'Yalnızca' ifadesi metinle desteklenmez.",
  "D": "Aşırı genelleme: II çıkarılamaz; I seçilmemiştir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde Ağustos 1921'de evinde ordu için çorap hazırlayan kadınlar temsilî olarak canlandırılmıştır.\n\n"
 "<b>Görseldeki kadınların yaptığı iş, Tekâlif-i Millîye Emirleri'nin hangi hükmüyle ilgilidir?</b>",
 ["Her evden birer kat çamaşır, birer çift çorap ve çarık istenmesi", "Silah ve cephanenin üç gün içinde teslim edilmesi",
  "Binek ve yük hayvanlarının yüzde yirmisinin alınması", "Sahibi olmayan mallara el konulması"], "A",
 "Her ev birer kat çamaşır, birer çift çorap ve çarık verecekti; çorapları evlerde kadınlar örmüştür.",
 "Görsel: çorap ören iki kadın, örülmüş çoraplar.",
 "Cevap A.",
 {"B": "İlgisiz hüküm: Görselde silah yoktur.", "C": "İlgisiz hüküm: Görselde hayvan yoktur.", "D": "İlgisiz hüküm: Kadınlar kendi emekleriyle üretmektedir."},
 kalip="görselli", beceri="görsel yorumlama", uzun=True,
 gorsel=dikis("Evde hazırlık"), baz="ITA834_dikis"))

# 4 · K3 · olumsuz · zor · uzun şıklı
S.append(Q("K3", "zor", "metin",
 "Tekâlif-i Millîye Emirleri, Türk milletinin millî birlik, beraberlik ve dayanışmasının önemli örneklerinden biri olarak gösterilir.\n\n"
 "<b>Aşağıdakilerden hangisi bu değerlendirmenin dayanakları arasında yer almaz?</b>",
 ["Yoksulundan zenginine toplumun her kesiminin katkı vermesi", "Kadınların ve ustaların emeğiyle mücadeleye katılması",
  "Halkın kendi ihtiyacından kısarak orduya mal vermesi", "Ordunun ihtiyaçlarının yabancı devletlerden alınan borçlarla karşılanması"], "D",
 "Tekâlif-i Millîye'nin dayanışma örneği sayılması, ihtiyaçların halkın kendi imkânlarıyla karşılanmasındandır.",
 "A, B, C halkın ortak çabasını gösterir. D emirlerin içeriğinde yoktur ve dayanışmayla ilgili değildir.",
 "D. Cevap D.",
 {"A": "Dayanak: Her kesimin katkısı birliği gösterir.", "B": "Dayanak: Kadınlar ve ustalar da emek vermiştir.",
  "C": "Dayanak: Halkın fedakârlığı dayanışmayı gösterir."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · çizgi grafik hesap · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki grafikte 2400 hanenin bulunduğu bir ilçede, Tekâlif-i Millîye komisyonuna haftalara göre teslim edilen çorap sayısı gösterilmiştir. Her hane bir çift çorap teslim etmiştir.\n\n"
 "<b>Dördüncü haftanın sonunda çorabını henüz teslim etmemiş kaç hane kalmıştır?</b>",
 ["200", "400", "500", "700"], "B",
 "Emirlere göre her ev bir çift çorap verecekti.",
 "300 + 500 + 700 + 500 = 2000 çift → 2400 − 2000 = 400 hane.",
 "400 hane. Cevap B.",
 {"A": "Hesap hatası: Toplamda bir hafta eksik ya da fazla sayılmış.", "C": "Yanlış okuma: Son haftanın değeri verilmiş.",
  "D": "Yanlış okuma: En yüksek haftanın değeri verilmiş."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=cizgi(["1. hafta", "2. hafta", "3. hafta", "4. hafta"], [("Teslim edilen çorap (çift)", [300, 500, 700, 500])],
              ybas="Çorap (çift)", baslik="İlçe komisyonuna teslim edilen çoraplar", ylim=(0, 800)), baz="grafik"))

# 6 · K5 · çok sütunlu · orta
S.append(Q("K5", "orta", "metin",
 "Tekâlif-i Millîye Emirleri'nin hükümleri toplumun farklı kesimlerini kapsıyordu.\n\n"
 "<b>Aşağıdakilerin hangisinde bir hüküm ile bu hükmün kapsadığı kesim doğru eşleştirilmiştir?</b>",
 ["Hüküm: Birer kat çamaşır, birer çift çorap ve çarık · Kapsadığı kesim: Bütün haneler",
  "Hüküm: Bez, kumaş ve derinin yüzde kırkı · Kapsadığı kesim: Yalnızca köylüler",
  "Hüküm: Ordu için atölyelerde çalışmak · Kapsadığı kesim: Yalnızca kadınlar",
  "Hüküm: Silah ve cephaneyi teslim etmek · Kapsadığı kesim: Yalnızca askerler"], "A",
 "Giyim eşyası her evden, ticari mallar tüccardan istenmiş; atölyelerde demirci, marangoz gibi ustalar çalışmış; silahlar halkın elinden toplanmıştır.",
 "Hane → giyim · tüccar → ticari mal · usta → atölye · halk → silah.",
 "Cevap A.",
 {"B": "Yanlış kesim: Bez ve kumaş tüccarın elindeki mallardır.", "C": "Yanlış kesim: Atölyelerde ustalar çalışmıştır.",
  "D": "Yanlış kesim: Silahlar halkın elinden toplanmıştır."},
 kalip="", beceri="ilişkilendirme", uzun=True))

# 7 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda 1921 yazındaki bazı gelişmeler, sağda bu gelişmelerin etkileri verilmiştir. Sağdaki etkilerden biri açıkta kalacaktır.\n\n"
 "<b>Gelişmeler ile etkileri nasıl eşleştirilmelidir?</b>",
 ["1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d", "1-a, 2-b, 3-c"], "D",
 "Yenilgi ordunun eksiklerini ortaya çıkardı; Başkomutanlık Kanunu Mustafa Kemal'e geniş yetki verdi; Tekâlif-i Millîye halkın imkânlarını orduya aktardı.",
 "1 → a · 2 → b · 3 → c · d açıkta (Yunan ordusu Sakarya'da durduruldu, kesin yenilgi 1922'dedir).",
 "Cevap D.",
 {"A": "Kayma: Yenilgi ile kanunun etkileri yer değiştirmiş.", "B": "Kayma: Kanun ile emirlerin etkileri yer değiştirmiş.",
  "C": "Kronoloji: Yunan ordusu 1921 yazında kesin olarak yenilmemiştir."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Kütahya-Eskişehir yenilgisi", "Başkomutanlık Kanunu", "Tekâlif-i Millîye Emirleri"],
                 ["Ordunun eksiklerini ortaya çıkardı.", "Mustafa Kemal'e geniş yetki verdi.", "Halkın imkânlarını orduya aktardı.", "Yunan ordusunu kesin olarak yendi."]), baz="eslestir"))

# 8 · K8 · kavram boşluk · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki kavram haritasında Tekâlif-i Millîye Emirleri'ne göre her evden istenen eşyalar verilmiş, biri soru işaretiyle boş bırakılmıştır.\n\n"
 "<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Çarık", "Tüfek", "Kağnı", "Para"], "A",
 "Her ev birer kat çamaşır, birer çift çorap ve birer çift çarık verecekti.",
 "Çamaşır · Çorap · ? → çarık.",
 "Cevap A.",
 {"B": "Yanlış hüküm: Silahlar ayrı bir hükümle, elinde bulunanlardan toplanmıştır.", "C": "Yanlış hüküm: Taşıtların %20'si alınmıştır; her evden istenmemiştir.",
  "D": "Yanlış hüküm: Emirlerde her evden para istenmemiştir."},
 kalip="görselli", beceri="kavram",
 gorsel=kavram("Her evden", ["Bir kat çamaşır", "Bir çift çorap", "?"], fs=46), baz="kavram"))

# 9 · K9 · D/Y notlar · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki not kâğıdında Tekâlif-i Millîye Emirleri'nin sonuçlarıyla ilgili ifadeler verilmiştir.\n\n"
 "<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["Y - D - D - D", "D - D - D - D", "Y - D - Y - D", "Y - Y - D - D"], "A",
 "Emirler ordunun ihtiyaçlarını büyük ölçüde karşılamış, dayanışmanın örneği olmuş, Sakarya'ya hazırlıkta etkili olmuş, kadınlar da katkı vermiştir.",
 "I Y · II D · III D · IV D.",
 "Y - D - D - D. Cevap A.",
 {"B": "Hatalı değerlendirme: Emirler etkisiz kalmamıştır.", "C": "Hatalı değerlendirme: Emirler Sakarya'ya hazırlıkta etkili olmuştur.",
  "D": "Hatalı değerlendirme: Emirler millî dayanışmanın örneğidir."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=notlar("Tekâlif-i Millîye'nin sonuçları", ["Emirler ordunun ihtiyaçlarını karşılamada etkisiz kaldı.", "Emirler millî dayanışmanın bir örneği oldu.",
                                                  "Emirler Sakarya'ya hazırlıkta etkili oldu.", "Kadınlar da bu çabaya katkı verdi."]), baz="notlar"))

# 10 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["4", "5", "7", "8"], "D",
 "Emirler TBMM açıldıktan sonra yayımlandı; silahlar için üç gün süre verildi; hayvanların %40'ı değil %20'si alındı.",
 "Kök Y → sağ kutu 'silahlar bir yılda' Y → d kutusu 'hayvanların %40'ı' Y → 8.",
 "8 numaralı çıkış. Cevap D.",
 {"A": "Hatalı başlangıç: Emirlerin TBMM açılmadan önce yayımlandığı doğru sanılmış.",
  "B": "Hatalı değerlendirme: Silahlar için bir yıl süre verildiği doğru sanılmış.",
  "C": "Hatalı değerlendirme: Hayvanların %40'ının alındığı doğru sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Emirler TBMM açılmadan önce yayımlanmıştır.",
             ["Komisyonlar kurulmamıştır.", "Silahların bir yılda teslimi istenmiştir."],
             ["Çorap istenmiştir.", "Ordu yalnız dış yardımla donatılmıştır.",
              "Erzakın yüzde kırkı alınmıştır.", "Hayvanların yüzde kırkı alınmıştır."]), baz="agac"))

# 11 · K13 · görüş · orta
S.append(Q("K13", "orta", "şema",
 "Yukarıdaki balonlarda üç öğrencinin Tekâlif-i Millîye Emirleri'nin zamanıyla ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Defne ve Can", "Defne ve Ali", "Yalnız Ali", "Ali ve Can"], "B",
 "Maarif Kongresi 16 Temmuz 1921'de, emirler 7-8 Ağustos 1921'de yayımlandı; Sakarya 23 Ağustos'ta başladı. Büyük Taarruz 1922'dedir.",
 "Defne (D) · Ali (D: yaklaşık 15 gün) · Can (Y).",
 "Defne ve Ali. Cevap B.",
 {"A": "Kronoloji: Büyük Taarruz Ağustos 1922'dedir.", "C": "Eksik değerlendirme: Defne'nin görüşü de doğrudur.",
  "D": "Kronoloji: Can'ın görüşü yanlıştır."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["defne", "ali", "can"], ["Emirlerden kısa süre önce Maarif Kongresi toplanmıştı.",
                                             "Emirler Sakarya'dan yaklaşık iki hafta önce yayımlandı.", "Emirler Büyük Taarruz'dan hemen sonra yayımlandı."], fs=34), baz="ogrenciler"))

# 12 · Tip3c · bağlam/ek bilgi · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğrenci şu yorumu yapmıştır: “Anadolu halkının Tekâlif-i Millîye'ye verdiği destek, büyük bir fedakârlıktır; çünkü halk zaten çok zor koşullar altında yaşıyordu.”\n\n"
 "<b>Öğrencinin yorumundaki “zor koşullar” ifadesini açıklayabilmek için aşağıdakilerden hangisinin bilinmesi gerekir?</b>",
 ["Halkın Balkan Savaşları ve I. Dünya Savaşı nedeniyle yıllardır yoksulluk ve kayıplar yaşadığının", "Emirlerin her ilçede komisyonlarca uygulandığının",
  "Silahların teslimi için üç gün süre verildiğinin", "Emirlerin Başkomutanlık Kanunu'na dayandığının"], "A",
 "Uzun savaş yılları Anadolu halkını yoksullaştırmış, pek çok aile kayıplar vermişti.",
 "Yorum halkın koşullarına dayanır; halkın önceki savaşlardan kalan yoksulluğu bilinmelidir.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Uygulama biçimi halkın koşullarını açıklamaz.", "C": "Doğru ama ilgisiz: Süre bilgisi halkın yoksulluğunu açıklamaz.",
  "D": "Doğru ama ilgisiz: Emirlerin dayanağı halkın koşullarıyla ilgili değildir."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 13 · Tip3k · kanıt (görselli) · kolay
S.append(Q("Tip3k", "kolay", "resim",
 "Bir öğrenci “Tekâlif-i Millîye'de halkın yalnızca malından değil, emeğinden de yararlanılmıştır.” sonucuna ulaşmıştır. "
 "Yukarıdaki temsilî görsel öğrencinin sunumunda kullandığı bir canlandırmadır.\n\n<b>Aşağıdakilerden hangisi öğrencinin bu sonucunu destekleyen bir kanıttır?</b>",
 ["Demirci gibi ustaların atölyelerinde ordu için çalışması", "Erzakın yüzde kırkının orduya verilmesi",
  "Halkın elindeki silahların teslim edilmesi", "Emirlerin Başkomutan tarafından yayımlanması"], "A",
 "Emirlerle ustaların ordu için çalışması istenmiş, böylece halkın emeği de mücadeleye katılmıştır.",
 "Sonuç 'emek' vurgusu taşır. B ve C mal katkısıdır.",
 "Cevap A.",
 {"B": "Mal katkısı: Erzak bir maldır; emeği göstermez.", "C": "Mal katkısı: Silah teslimi emek katkısı değildir.",
  "D": "İlgisiz: Emri verenin kim olduğu emeği göstermez."},
 kalip="görselli", beceri="kanıt değerlendirme",
 gorsel=demirci("Ordu için çalışan usta"), baz="ITA834_demirci"))

# 14 · S2 · analoji · orta
S.append(Q("S2", "orta", "metin",
 "Fırtınaya yakalanan bir gemide mürettebat, fırtına geçinceye kadar kaptana kimseye danışmadan hızlı karar verme yetkisi tanır. Fırtına geçince gemi eski düzenine döner.\n\n"
 "<b>Millî Mücadele döneminde yaşanan aşağıdaki gelişmelerden hangisi bu duruma benzer?</b>",
 ["Başkomutanlık Kanunu ile TBMM'nin yetkilerinin geçici olarak Mustafa Kemal'e verilmesi", "Saltanatın kaldırılması",
  "Misakımillî'nin kabul edilmesi", "Amasya Genelgesi'nin yayımlanması"], "A",
 "TBMM, zor bir dönemde Meclisin yetkilerini üç ay süreyle Başkomutan'a vermiş; Mustafa Kemal bu yetkiyle Tekâlif-i Millîye Emirleri'ni yayımlamıştır.",
 "Gemi ↔ ordu/ülke · fırtına ↔ Yunan saldırısı · geçici yetki ↔ üç aylık Başkomutanlık yetkisi.",
 "Cevap A.",
 {"B": "Benzerlik yok: Kalıcı bir yönetim değişikliğidir.", "C": "Benzerlik yok: Millî sınırları belirleyen kararlardır.",
  "D": "Benzerlik yok: Mücadelenin amacını ve yöntemini duyuran bir genelgedir."},
 kalip="", beceri="analoji"))

# 15 · S3 · tablo okuma · orta
S.append(Q("S3", "orta", "şema",
 "Yukarıdaki tabloda dört ailenin elindeki buğday ve hayvan miktarı ile bu ailelerin Tekâlif-i Millîye komisyonuna teslim ettiği miktarlar verilmiştir.\n\n"
 "<b>Tabloya göre hangi aileler emirlerde belirtilen oranlara tam olarak uymuştur?</b>",
 ["K ve L", "K ve M", "L ve N", "M ve N"], "B",
 "Erzakın %40'ı, binek ve yük hayvanlarının %20'si orduya verilecekti.",
 "K: 200/500 ✓, 2/10 ✓ · L: 400/1000 ✓, 2/5 ✗ (1 olmalı) · M: 120/300 ✓, 4/20 ✓ · N: 240/800 ✗ (320 olmalı), 3/15 ✓.",
 "K ve M. Cevap B.",
 {"A": "Hatalı hesap: L ailesi hayvanların %40'ını vermiştir.", "C": "Hatalı hesap: L ve N ailelerinin birer miktarı orana uymaz.",
  "D": "Hatalı hesap: N ailesi buğdayın %30'unu vermiştir."},
 kalip="görselli", beceri="tablo okuma", sira_sabit=True,
 gorsel=tablo(["Aile", "Buğday (kg)", "Verilen buğday", "Hayvan", "Verilen hayvan"],
              [["K", "500", "200", "10", "2"], ["L", "1000", "400", "5", "2"], ["M", "300", "120", "20", "4"], ["N", "800", "240", "15", "3"]], fs=38), baz="tablo"))

set_yaz(K, 5, S)
