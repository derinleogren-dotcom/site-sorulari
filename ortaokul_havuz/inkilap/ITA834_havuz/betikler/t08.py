from o834 import *
S = []

# 1 · H1 · harita · orta
S.append(Q("H1", "orta", "şema",
 "Tekâlif-i Millîye Emirleri yayımlandığında Kütahya-Eskişehir Savaşları yeni sona ermiş, bu savaşların yapıldığı bölge Yunan ordusunun eline geçmişti.\n\n"
 "<b>Yukarıdaki haritada numaralandırılan şehirlerden hangisi Ağustos 1921'de Yunan ordusunun elindeydi?</b>",
 ["I", "II", "III", "IV"], "B",
 "Kütahya-Eskişehir Savaşları'ndan sonra Eskişehir, Kütahya ve Afyon Yunan ordusunun eline geçmişti.",
 "I Ankara · II Eskişehir · III Konya · IV Kayseri.",
 "II. Cevap B.",
 {"A": "Bilgi hatası: Ankara TBMM'nin merkeziydi.", "C": "Bilgi hatası: Konya TBMM Hükûmeti'nin denetimindeydi.",
  "D": "Bilgi hatası: Kayseri TBMM Hükûmeti'nin denetimindeydi."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita((28.6, 36.8, 37.0, 41.6), [("I", S_["Ankara"]), ("II", S_["Eskişehir"]), ("III", S_["Konya"]), ("IV", S_["Kayseri"])], yazilar=[("Tuz Gölü", (33.4, 38.45), 30), ("Karadeniz", (33.5, 41.45), 34), ("Marmara D.", (29.45, 40.68), 26)]), baz="harita:orta"))

# 2 · K1 · öncüllü · zor
S.append(Q("K1", "zor", "metin",
 "Tekâlif-i Millîye döneminde Anadolu kadını evinde çorap örüp çamaşır dikmiş, erkeklerin cephede olduğu köylerde tarlaları işlemiş ve kağnılarla cepheye malzeme taşımıştır.\n\n"
 "Bu bilgilere göre,\nI. Kadınlar Millî Mücadele'de cephe gerisinde etkin rol üstlenmiştir.\nII. Kadınlar bu dönemde seçme ve seçilme hakkı kazanmıştır.\n"
 "III. Halkın mücadeleye katılımında kadın-erkek ayrımı gözetilmemiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C",
 "Kadınlar cephe gerisinde üretim ve taşımada görev almış; mücadeleye herkes katılmıştır.",
 "I: çorap, çamaşır, tarla, taşıma. III: Erkekler cephede, kadınlar cephe gerisinde. II: Siyasi haklar metinde yoktur (1930 ve 1934'te verilmiştir).",
 "I ve III. Cevap C.",
 {"A": "Eksik çıkarım: Herkesin mücadeleye katıldığı da metinden çıkarılabilir.", "B": "Desteklenmeyen yargı: Metinde siyasi haklarla ilgili bilgi yoktur.",
  "D": "Desteklenmeyen yargı: II çıkarılamaz; I seçilmemiştir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde Ağustos 1921'de ordu için çorap hazırlayan iki kadın temsilî olarak canlandırılmıştır.\n\n"
 "<b>Bu görsel Tekâlif-i Millîye uygulamalarının aşağıdaki özelliklerinden hangisini yansıtmaktadır?</b>",
 ["Kadınların da emekleriyle mücadeleye katıldığını", "Ordunun ihtiyaçlarının yurt dışından karşılandığını",
  "Emirlerin yalnızca şehirlerde uygulandığını", "Kadınların cephede savaştığını"], "A",
 "Her evden istenen çorap ve çamaşırı büyük ölçüde kadınlar hazırlamıştır.",
 "Görsel: ev ortamı, çorap ören kadınlar.",
 "Cevap A.",
 {"B": "Görselde yok: Çoraplar evde örülmektedir.", "C": "Görselde yok: Yer bilgisi şehir ya da köy ayrımı göstermez.",
  "D": "Görselde yok: Kadınlar evde çalışmaktadır."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=dikis("Cephe gerisinde"), baz="ITA834_dikis"))

# 4 · K3 · olumsuz · orta · uzun şıklı
S.append(Q("K3", "orta", "metin",
 "Bir öğrenci Tekâlif-i Millîye Emirleri ile ilgili dört bilgi kartı hazırlamış, öğretmeni kartlardan birinin yanlış olduğunu söylemiştir.\n\n"
 "<b>Aşağıdakilerden hangisi öğrencinin hazırladığı yanlış bilgidir?</b>",
 ["Emirler ordunun ihtiyaçlarını gidermek için yayımlanmıştır.", "Emirler Mustafa Kemal tarafından Başkomutan sıfatıyla yayımlanmıştır.",
  "Emirlerin uygulanmasında her ilçede kurulan komisyonlardan yararlanılmıştır.", "Emirler İstanbul'daki Osmanlı Hükûmeti tarafından da desteklenmiştir."], "D",
 "İstanbul Hükûmeti Millî Mücadele'ye karşı bir tutum izlemiştir; emirler TBMM'nin verdiği yetkiyle yayımlanmıştır.",
 "A, B, C doğrudur. D yanlıştır.",
 "D. Cevap D.",
 {"A": "Doğru bilgi: Amaç ordunun ihtiyaçlarıdır.", "B": "Doğru bilgi: Başkomutanlık Kanunu'na dayanır.", "C": "Doğru bilgi: Komisyonlar kurulmuştur."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · grafik hesap · zor
S.append(Q("K4", "zor", "grafik",
 "Yukarıdaki grafikte bir tüccarın Tekâlif-i Millîye Emirleri uygulanmadan önce deposunda bulunan mallar gösterilmiştir.\n\n"
 "<b>Emirler uygulandıktan sonra bu tüccarın deposunda kalan bez ve kumaş toplam kaç top olur?</b>",
 ["60", "90", "120", "150"], "B",
 "Tüccarın elindeki bez, kumaş, deri gibi malların %40'ı orduya verilmiş, %60'ı tüccarda kalmıştır.",
 "Bez + kumaş = 60 + 90 = 150 top. Kalan %60 = 90 top. (Deri adetle sayıldığı için toplama katılmaz.)",
 "90 top. Cevap B.",
 {"A": "Ters hesap: Orduya verilen kısım (%40) bulunmuş.", "C": "Oran hatası: Hayvan ve taşıtlar için geçerli %20 düşülmüş.",
  "D": "Eksik işlem: Bez ve kumaşın toplamı verilmiş, oran uygulanmamış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=cubuk(["Bez (top)", "Deri (adet)", "Kumaş (top)"], [60, 150, 90], ybas="Miktar", baslik="Tüccarın deposu (emirlerden önce)"), baz="grafik"))

# 6 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda 1921 yazına ait bazı tarihler, sağda gelişmeler verilmiştir. Sağdaki gelişmelerden biri açıkta kalacaktır.\n\n"
 "<b>Tarihler ile gelişmeler nasıl eşleştirilmelidir?</b>",
 ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-d, 2-b, 3-c", "1-a, 2-c, 3-b"], "A",
 "5 Ağustos Başkomutanlık Kanunu · 7-8 Ağustos Tekâlif-i Millîye · 23 Ağustos Sakarya'nın başlaması · Maarif Kongresi 16 Temmuz (açıkta).",
 "1 → a · 2 → b · 3 → c.",
 "Cevap A.",
 {"B": "Kayma: Kanun ile emirlerin tarihleri yer değiştirmiş.", "C": "Kronoloji: Maarif Kongresi 16 Temmuz 1921'de açılmıştır.",
  "D": "Kayma: Emirler ile Sakarya'nın tarihleri yer değiştirmiş."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["5 Ağustos 1921", "7-8 Ağustos 1921", "23 Ağustos 1921"],
                 ["Başkomutanlık Kanunu", "Tekâlif-i Millîye Emirleri", "Sakarya Meydan Muharebesi başladı.", "Maarif Kongresi açıldı."]), baz="eslestir"))

# 7 · K7 · sıralama · orta
S.append(Q("K7", "orta", "metin",
 "I. Sakarya Meydan Muharebesi'nin kazanılması\nII. Tekâlif-i Millîye Emirleri'nin yayımlanması\nIII. Büyük Taarruz\nIV. Mudanya Ateşkes Antlaşması\n\n"
 "<b>Yukarıdaki gelişmelerin kronolojik sıralanışı aşağıdakilerden hangisidir?</b>",
 ["I - II - III - IV", "II - I - IV - III", "II - I - III - IV", "II - III - I - IV"], "C",
 "Tekâlif Ağustos 1921 · Sakarya Eylül 1921 · Büyük Taarruz Ağustos 1922 · Mudanya Ekim 1922.",
 "II → I → III → IV.",
 "Cevap C.",
 {"A": "Kronoloji: Emirler Sakarya'dan önce yayımlanmıştır.", "B": "Kronoloji: Mudanya Ateşkesi Büyük Taarruz'dan sonradır.",
  "D": "Kronoloji: Büyük Taarruz Sakarya'dan bir yıl sonradır."},
 kalip="", beceri="kronoloji", sira_sabit=True))

# 8 · K8 · kavram boşluk · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki kavram haritasında Tekâlif-i Millîye'ye katkı veren toplum kesimleri verilmiş, biri soru işaretiyle boş bırakılmıştır.\n\n"
 "<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Kadınlar", "Yunan askerleri", "İtilaf temsilcileri", "İstanbul Hükûmeti"], "A",
 "Köylüler, tüccarlar, ustalar ve kadınlar Tekâlif-i Millîye'ye katkı vermiştir.",
 "Eksik dal: çorap ve çamaşır hazırlayan kadınlar.",
 "Cevap A.",
 {"B": "Mantık hatası: Yunan ordusu düşman ordusudur.", "C": "Mantık hatası: İtilaf Devletleri Millî Mücadele'ye karşıydı.",
  "D": "Bilgi hatası: İstanbul Hükûmeti Millî Mücadele'ye karşıydı."},
 kalip="görselli", beceri="kavram",
 gorsel=kavram("Katkı verenler", ["Köylüler", "Tüccarlar", "Ustalar", "?"], fs=46), baz="kavram"))

# 9 · K9 · D/Y notlar · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki not kâğıdında Tekâlif-i Millîye Emirleri ile ilgili ifadeler verilmiştir.\n\n"
 "<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - D - Y", "D - Y - D - Y", "Y - Y - D - Y", "D - Y - Y - Y"], "B",
 "Emirler halk ile orduyu bütünleştirdi; halktan çoğunlukla mal ve emek istendi; Sakarya'ya hazırlık sürecinde uygulandı; Büyük Taarruz'dan bir yıl önce yayımlandı.",
 "I D · II Y · III D · IV Y.",
 "D - Y - D - Y. Cevap B.",
 {"A": "Hatalı değerlendirme: Emirlerde esas olan mal ve emek katkısıdır, para vergisi değildir.", "C": "Hatalı değerlendirme: Emirler halk ile orduyu bütünleştirmiştir.",
  "D": "Hatalı değerlendirme: Emirler Sakarya'ya hazırlık sürecinde uygulanmıştır."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=notlar("Tekâlif-i Millîye", ["Halk ile ordunun bütünleşmesini sağladı.", "Halktan yalnızca para vergisi toplanması esas alındı.",
                                    "Sakarya'ya hazırlık sürecinde uygulandı.", "Büyük Taarruz'dan sonra yayımlandı."]), baz="notlar"))

# 10 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["2", "3", "4", "6"], "C",
 "Emirler ordunun ihtiyaçları için yayımlandı; hayvanların tamamı değil %20'si alındı; emirler Ankara'da yayımlandı.",
 "Kök D → sol kutu 'bütün hayvanlar alındı' Y → b kutusu 'İstanbul'da yayımlandı' Y → 4.",
 "4 numaralı çıkış. Cevap C.",
 {"A": "Hatalı değerlendirme: Bütün hayvanların alındığı doğru sanılmış.", "B": "Hatalı değerlendirme: Emirlerin İstanbul'da yayımlandığı doğru sanılmış.",
  "D": "Hatalı başlangıç: Emirlerin ordunun ihtiyaçları için yayımlandığı yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Emirler ordunun ihtiyaçları için yayımlanmıştır.",
             ["Emirlerle halkın bütün hayvanları alınmıştır.", "Emirler 1923'te yayımlanmıştır."],
             ["Çorap istenmiştir.", "Emirler İstanbul'da yayımlanmıştır.",
              "Ordu Sakarya'da yenilmiştir.", "Komisyon kurulmuştur."]), baz="agac"))

# 11 · K13 · görüş · orta
S.append(Q("K13", "orta", "şema",
 "Yukarıdaki balonlarda üç öğrencinin Tekâlif-i Millîye Emirleri ile ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencinin ya da öğrencilerin görüşü doğrudur?</b>",
 ["Can ve Ali", "Yalnız Zeynep", "Yalnız Ali", "Zeynep ve Ali"], "C",
 "Emirler halkın elindekinin bir kısmını isteyerek ordunun ihtiyaçlarını karşılamış; kadınlar da katkı vermiş; zor günlerde birlik sağlanmıştır.",
 "Can (Y: amaç ordunun ihtiyaçlarıdır) · Zeynep (Y: kadınlar da katkı verdi) · Ali (D).",
 "Yalnız Ali. Cevap C.",
 {"A": "Hatalı değerlendirme: Emirlerin amacı halkı yoksullaştırmak değildir.", "B": "Hatalı değerlendirme: Kadınlar da katkı vermiştir.",
  "D": "Hatalı değerlendirme: Zeynep'in görüşü yanlıştır."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["can", "zeynep", "ali"], ["Emirler halkı yoksul bırakmak için çıkarıldı.",
                                              "Emirler yalnızca erkeklerin katkısına dayandı.", "Emirler, zor günlerde milletin birlik olduğunu gösterdi."], fs=34), baz="ogrenciler"))

# 12 · Tip3c · bağlam/ek bilgi · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğrenci şu yorumu yapmıştır: “Tekâlif-i Millîye Emirleri, Mustafa Kemal'in yalnızca savaş alanında değil, ülkenin bütün imkânlarını örgütlemede de başarılı olduğunu gösterir.”\n\n"
 "<b>Öğrencinin bu yoruma ulaşabilmesi için aşağıdakilerden hangisini de bilmesi gerekir?</b>",
 ["Emirlerin kısa sürede bütün ilçelerde uygulanarak ordunun ihtiyaçlarının büyük ölçüde karşılandığını", "Emirlerin Ağustos 1921'de yayımlandığını",
  "Emirlerde her evden çorap istendiğini", "Sakarya Nehri'nin Ankara'nın batısında olduğunu"], "A",
 "Örgütleme başarısı, emirlerin geniş bir alanda kısa sürede uygulanıp sonuç vermesiyle anlaşılır.",
 "Yorum 'örgütlemede başarı'ya dayanır; uygulamanın sonucu bilinmelidir.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Tarih başarıyı göstermez.", "C": "Doğru ama yetersiz: Tek bir hüküm uygulamanın başarısını göstermez.",
  "D": "Doğru ama ilgisiz: Coğrafi bilgi örgütleme başarısını göstermez."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 13 · Tip3d · düzeltme · orta
S.append(Q("Tip3d", "orta", "metin",
 "“Tekâlif-i Millîye Emirleri'ne göre halkın elindeki taşıtlar <u>haftada bir</u> kez 100 km askerî taşıma yapacaktı.”\n\n"
 "Bu cümlede altı çizili bölümde bir bilgi hatası vardır.\n\n<b>Cümlenin doğru olması için altı çizili bölüm yerine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["ayda bir", "yılda bir", "günde bir", "savaş boyunca her gün"], "A",
 "Halkın taşıtları ayda bir kez 100 km'lik askerî taşıma yapmakla yükümlüydü.",
 "Taşıma yükümlülüğü: ayda bir · 100 km.",
 "Cevap A.",
 {"B": "Süre hatası: Yükümlülük yılda bir değildir.", "C": "Süre hatası: Her gün taşıma istenmemiştir.",
  "D": "Süre hatası: Yükümlülük belirli aralıklarla (ayda bir) tanımlanmıştır."},
 kalip="", beceri="hata düzeltme"))

# 14 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “Tekâlif-i Millîye Emirleri, Sakarya Meydan Muharebesi'ne hazırlık amacıyla yayımlanmıştır.”\n\n"
 "<b>Aşağıdakilerden hangisi öğrencinin bu sonucunu destekleyen en güçlü kanıttır?</b>",
 ["Emirlerin, ordu yeni savunma hattındayken ve Sakarya'dan yaklaşık iki hafta önce yayımlanması", "Kadınların evlerde çorap örmesi",
  "Komisyonların teslim alınan malları kaydetmesi", "Halkın emirlere istekle katılması"], "A",
 "Emirler 7-8 Ağustos'ta, ordu Sakarya hattında beklerken yayımlanmış; muharebe 23 Ağustos'ta başlamıştır.",
 "Sonuç 'Sakarya'ya hazırlık' vurgusu taşır; kanıt zamanlamayı ve ordunun durumunu göstermelidir.",
 "Cevap A.",
 {"B": "İlgisiz: Halkın katkısını gösterir, amacın Sakarya olduğunu göstermez.", "C": "İlgisiz: Uygulamanın düzenini gösterir.",
  "D": "İlgisiz: Halkın tutumunu gösterir."},
 kalip="", beceri="kanıt değerlendirme", uzun=True))

# 15 · S1 · anlatım · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıda Tekâlif-i Millîye günlerini yaşamış yaşlı bir kadının anlattıklarından yola çıkılarak yazılmış temsilî bir anlatım verilmiştir.\n\n"
 "<b>Bu anlatımda öne çıkan duygu aşağıdakilerden hangisidir?</b>",
 ["Vatan sevgisi ve fedakârlık", "Korku ve kaçma isteği", "Kayıtsızlık ve ilgisizlik", "Öfke ve isyan"], "A",
 "Halk, elindekini vererek vatan sevgisini ve fedakârlığını göstermiştir.",
 "Anlatımda: 'elimizde ne varsa verdik', 'yeter ki düşman yurdumuzdan çıksın'.",
 "Cevap A.",
 {"B": "Anlatımda yok: Kaçmaktan değil, vermekten söz edilir.", "C": "Ters anlam: Anlatımda istekli bir katılım vardır.",
  "D": "Anlatımda yok: İsyan değil, destek anlatılır."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("eski", ["“Elimizde ne varsa verdik. Bir bakır kazanımız vardı, onu da askerin aşı pişsin diye gönderdik. "
                        "Kimse ‘Bana ne kalır?’ demedi. Yeter ki düşman yurdumuzdan çıksın.”"], fs=36), baz="belge"))

set_yaz(K, 8, S)
