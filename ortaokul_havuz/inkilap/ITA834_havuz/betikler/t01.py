from o834 import *
S = []

# 1 · H1 · harita · orta
S.append(Q("H1", "orta", "şema",
 "Tekâlif-i Millîye Emirleri Ağustos 1921'in başında yayımlandığında Türk ordusu, Kütahya-Eskişehir Savaşları'ndan sonra geri çekilmiş ve yeni bir savunma hattı kurmuştu.\n\n"
 "<b>Yukarıdaki haritada numaralandırılan yerlerden hangisi ordunun o günlerde savunma hattı kurduğu bölgeyi, hangisi emirlerin yayımlandığı TBMM merkezini göstermektedir?</b>",
 ["Savunma hattı: IV · TBMM merkezi: I", "Savunma hattı: I · TBMM merkezi: III", "Savunma hattı: III · TBMM merkezi: II", "Savunma hattı: II · TBMM merkezi: III"], "D",
 "Ordu Kütahya-Eskişehir yenilgisinden sonra Sakarya Nehri'nin doğusuna çekildi; TBMM ve Başkomutanlık Ankara'daydı.",
 "I Eskişehir · II Sakarya Nehri çevresi (Polatlı) · III Ankara · IV Afyon.",
 "Savunma hattı II, TBMM merkezi III. Cevap D.",
 {"B": "Kronoloji hatası: Eskişehir, savaşların kaybedildiği ve geride bırakılan yerdir.",
  "C": "Yer karışıklığı: Ankara ile Sakarya hattı yer değiştirmiş.",
  "A": "Yer hatası: Afyon o günlerde Yunan ordusunun elindeydi; TBMM Eskişehir'de değil Ankara'daydı."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=cephe_haritasi([("I", S_["Eskişehir"]), ("II", S_["Polatlı"]), ("III", S_["Ankara"]), ("IV", S_["Afyon"])], yazilar=[("Tuz Gölü", (33.4, 38.75), 30)]), baz="harita:yakin"))

# 2 · K1 · öncüllü · zor
S.append(Q("K1", "zor", "metin",
 "Tekâlif-i Millîye Emirleri ile her ilçede bir komisyon kuruldu. Halk elindeki yiyecek, giyecek ve taşıtların belirli bir kısmını bu komisyonlara teslim etti. "
 "Alınan bazı malların bedelinin daha sonra ödeneceği bildirildi.\n\n"
 "Bu bilgilere göre,\nI. Ordunun ihtiyaçları halkın katkısıyla karşılanmaya çalışılmıştır.\nII. TBMM Hükûmeti'nin o günlerdeki mali imkânları sınırlıdır.\n"
 "III. Halk bu dönemde her türlü yükümlülükten muaf tutulmuştur.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B",
 "Emirler halkın elindeki imkânları orduya aktarmıştır; bedelin sonra ödenecek olması hükûmetin parasının yetmediğini gösterir.",
 "I: Mallar komisyonlara teslim edildi. II: Bedel hemen değil daha sonra ödenecekti. III: Tam tersine halka yeni yükümlülükler getirildi.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: Bedelin sonraya bırakılması II'yi de destekler.", "C": "Ters yargı: Emirler halka yükümlülük getirmiştir.",
  "D": "Ters yargı: III yanlıştır; I seçilmemiştir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde bir ilçede kurulan komisyona halkın çorap, erzak ve kağnısıyla geldiği temsilî olarak canlandırılmıştır. "
 "Komisyon getirilen eşyaları deftere kaydedip orduya göndermektedir.\n\n<b>Görselde canlandırılan uygulama aşağıdakilerden hangisidir?</b>",
 ["Tekâlif-i Millîye Emirleri", "Amasya Genelgesi", "Misakımillî", "Hıyanet-i Vataniye Kanunu"], "A",
 "Tekâlif-i Millîye Emirleri ile her ilçede komisyon kurulmuş, halkın elindeki malların bir kısmı orduya verilmiştir.",
 "Görsel: Ağustos 1921 · komisyon masası, defter, çorap getiren kadın, kağnı.",
 "Cevap A.",
 {"B": "Konu farkı: Amasya Genelgesi 1919'da millî egemenliğe dayalı mücadele kararını duyurmuştur.",
  "C": "Konu farkı: Misakımillî 1920'de millî sınırları belirleyen kararlardır.",
  "D": "Konu farkı: Hıyanet-i Vataniye Kanunu, TBMM'ye karşı ayaklanmaları önlemeye yöneliktir."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=komisyon("Ağustos 1921"), baz="ITA834_komisyon"))

# 4 · K3 · olumsuz · zor · uzun şıklı
S.append(Q("K3", "zor", "metin",
 "Mustafa Kemal, Başkomutan olarak 7-8 Ağustos 1921'de Tekâlif-i Millîye Emirleri'ni yayımlamış ve ordunun ihtiyaçlarının halktan karşılanmasını istemiştir.\n\n"
 "<b>Aşağıdakilerden hangisi bu emirler doğrultusunda yapılan uygulamalardan biri değildir?</b>",
 ["Her evden birer kat çamaşır, birer çift çorap ve çarık toplanması", "Halkın elindeki silah ve cephanenin üç gün içinde orduya teslim edilmesi",
  "Tüccarın elindeki bez ve kumaşın tamamına karşılıksız olarak el konulması", "Binek ve yük hayvanları ile taşıt araçlarının yüzde yirmisine el konulması"], "C",
 "Emirler tüccarın elindeki bez, kumaş, deri gibi malların %40'ının orduya verilmesini istemiştir; tamamına el konulmamıştır.",
 "A, B ve D emirlerde yer alır. C'de oran ve 'tamamı' ifadesi yanlıştır.",
 "C. Cevap C.",
 {"A": "Emirlerde var: Her ev giyim eşyası vermiştir.", "B": "Emirlerde var: Silah ve cephane üç gün içinde teslim edilmiştir.",
  "D": "Emirlerde var: Hayvan ve taşıtların %20'si orduya verilmiştir."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · grafik hesaplama · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki grafikte bir kasabada ticaret yapan bir tüccarın deposundaki mallar gösterilmiştir.\n\n"
 "<b>Tekâlif-i Millîye Emirleri'ne göre bu tüccarın deposundaki bez, kumaş ve çuhadan orduya toplam kaç top verilmesi gerekir?</b>",
 ["20", "40", "60", "100"], "B",
 "Emirlere göre tüccarın elindeki bez, kumaş ve benzeri malların %40'ı orduya verilecekti.",
 "Toplam 50 + 30 + 20 = 100 top. %40'ı = 40 top.",
 "40 top. Cevap B.",
 {"A": "Oran hatası: %20 alınmış (hayvan ve taşıtların oranı).", "C": "Ters oran: Tüccarda kalan kısım (%60) hesaplanmış.",
  "D": "Oran hatası: Depodaki malların tamamı alınmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=cubuk(["Bez", "Kumaş", "Çuha"], [50, 30, 20], ybas="Miktar (top)", baslik="Tüccarın deposundaki mallar (Ağustos 1921)"), baz="grafik"))

# 6 · K5 · çok sütunlu · orta
S.append(Q("K5", "orta", "metin",
 "Kütahya-Eskişehir Savaşları'ndan sonra ordunun giyim, silah, yiyecek ve taşıma gibi pek çok eksiği vardı. Tekâlif-i Millîye Emirleri bu eksikleri gidermek için yayımlandı.\n\n"
 "<b>Aşağıdakilerin hangisinde ordunun bir ihtiyacı ile bu ihtiyaca yönelik uygulama doğru eşleştirilmiştir?</b>",
 ["İhtiyaç: Taşıma · Uygulama: Taşıtların ayda bir kez 100 km askerî taşıma yapması", "İhtiyaç: Giyim · Uygulama: Halkın silah ve cephaneyi teslim etmesi",
  "İhtiyaç: Silah · Uygulama: Her evden birer çift çorap toplanması", "İhtiyaç: Yiyecek · Uygulama: Binek hayvanlarının %20'sinin alınması"], "A",
 "Taşıma ihtiyacı için halkın taşıtları ayda bir kez 100 km'lik askerî taşımada kullanılmıştır.",
 "Giyim → çamaşır, çorap, çarık · Silah → silah ve cephane teslimi · Yiyecek → erzakın %40'ı · Taşıma → hayvan/taşıt %20 ve 100 km.",
 "Cevap A.",
 {"B": "Yanlış eşleştirme: Silah teslimi giyim ihtiyacını karşılamaz.", "C": "Yanlış eşleştirme: Çorap giyim ihtiyacına yöneliktir.",
  "D": "Yanlış eşleştirme: Hayvanlar taşıma ihtiyacına yöneliktir; yiyecek için erzakın %40'ı alınmıştır."},
 kalip="", beceri="ilişkilendirme", sira_sabit=True))

# 7 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda Tekâlif-i Millîye Emirleri'nde adı geçen bazı mallar, sağda bu mallarla ilgili hükümler verilmiştir. Sağdaki hükümlerden biri açıkta kalacaktır.\n\n"
 "<b>Mallar ile hükümler nasıl eşleştirilmelidir?</b>",
 ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-d, 2-b, 3-c"], "A",
 "Silah ve cephane üç gün içinde teslim edilecek; binek ve yük hayvanlarının %20'si, erzakın %40'ı orduya verilecekti.",
 "1 Silah ve cephane → a · 2 Hayvanlar → b %20 · 3 Erzak → c %40 · d 'tamamı bedelsiz' açıkta.",
 "Cevap A.",
 {"B": "Kayma: Silah ile hayvan hükümleri yer değiştirmiş.", "C": "Oran karışıklığı: %20 ile %40 yer değiştirmiş.",
  "D": "Yanlış hüküm: Emirlerde malların tamamının bedelsiz alınması yoktur."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Silah ve cephane", "Binek ve yük hayvanları", "Yiyecek (erzak)"],
                 ["Üç gün içinde teslim edilir.", "Yüzde yirmisi orduya verilir.", "Yüzde kırkı orduya verilir.", "Tamamı bedelsiz alınır."]), baz="eslestir"))

# 8 · K7 · sıralama · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki kartlarda 1921 yazındaki bazı gelişmeler verilmiştir.\n\n<b>Bu gelişmelerin kronolojik sıralanışı aşağıdakilerden hangisidir?</b>",
 ["IV - II - I - III", "II - I - IV - III", "II - IV - I - III", "II - IV - III - I"], "C",
 "Kütahya-Eskişehir yenilgisi (Temmuz) → Başkomutanlık Kanunu (5 Ağustos) → Tekâlif-i Millîye (7-8 Ağustos) → Sakarya (23 Ağustos).",
 "II Temmuz · IV 5 Ağustos · I 7-8 Ağustos · III 23 Ağustos.",
 "Cevap C.",
 {"A": "Kronoloji: Başkomutanlık Kanunu yenilgiden sonra çıkarılmıştır.",
  "B": "Kronoloji: Emirleri Başkomutan sıfatıyla yayımlamak için önce Başkomutanlık Kanunu çıkmalıdır.",
  "D": "Kronoloji: Emirler Sakarya Meydan Muharebesi'nden önce yayımlanmıştır."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=kartlar(["Tekâlif-i Millîye Emirleri yayımlandı.", "Kütahya-Eskişehir Savaşları kaybedildi.",
                 "Sakarya Meydan Muharebesi başladı.", "Mustafa Kemal Başkomutan oldu."], fs=38), baz="kartlar"))

# 9 · K8 · kavram haritası boşluk · orta
S.append(Q("K8", "orta", "şema",
 "Yukarıdaki kavram haritasında Tekâlif-i Millîye Emirleri'nin bazı sonuçları verilmiş, biri soru işaretiyle boş bırakılmıştır.\n\n"
 "<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Millî birlik ve dayanışma güçlendi.", "Saltanat kaldırıldı.", "İtilaf Devletleri Anadolu'dan çekildi.", "Ordu dış borçla donatıldı."], "A",
 "Emirler halkın her kesiminin orduya destek vermesini sağlamış, millî birlik ve dayanışmanın örneği olmuştur.",
 "Diğer dallar: ihtiyaçlar karşılandı, halk-ordu bağı, Sakarya'ya hazırlık. Eksik dal emirlerin toplumsal sonucudur.",
 "Cevap A.",
 {"B": "Kronoloji/konu: Saltanat 1922'de TBMM kararıyla kaldırılmıştır.", "C": "Konu farkı: Bu, emirlerin doğrudan sonucu değildir.",
  "D": "Ters bilgi: Emirler halkın kendi imkânlarına dayanır."},
 kalip="görselli", beceri="kavram",
 gorsel=kavram("Sonuçlar", ["Eksikler giderildi.", "?", "Halk-ordu bağı güçlendi.", "Sakarya'ya hazırlık hızlandı."], fs=44), baz="kavram"))

# 10 · K9 · D/Y · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki not kâğıdında Tekâlif-i Millîye Emirleri ile ilgili ifadeler verilmiştir.\n\n<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - Y - D - D", "D - D - D - D", "D - Y - Y - D", "Y - Y - D - D"], "A",
 "Emirleri Mustafa Kemal Başkomutan olarak yayımladı; Sakarya'dan önce çıkarıldı; her ilçede komisyon kuruldu; silahlar üç günde teslim edilecekti.",
 "I D · II Y (Sakarya'dan önce) · III D · IV D.",
 "D - Y - D - D. Cevap A.",
 {"B": "Kronoloji: Emirler Sakarya'dan önce yayımlanmıştır.", "C": "Hatalı değerlendirme: Komisyonlar her ilçede kurulmuştur.",
  "D": "Hatalı değerlendirme: Emirleri Başkomutan olarak Mustafa Kemal yayımlamıştır."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=notlar("Tekâlif-i Millîye Emirleri", ["Mustafa Kemal, Başkomutan sıfatıyla yayımladı.", "Sakarya Meydan Muharebesi kazanıldıktan sonra yayımlandı.",
                                              "Her ilçede bir Tekâlif-i Millîye Komisyonu kuruldu.", "Halkın elindeki silahlar üç gün içinde teslim edilecekti."]), baz="notlar"))

# 11 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["2", "3", "4", "6"], "B",
 "Emirler Ağustos 1921'de Mustafa Kemal tarafından Başkomutan olarak yayımlandı; her evden çorap ve çarık istendi.",
 "Kök D → sol kutu 'İsmet Paşa yayımlamıştır.' Y → b kutusu 'Her evden çorap ve çarık istenmiştir.' D → 3.",
 "3 numaralı çıkış. Cevap B.",
 {"A": "Hatalı değerlendirme: Emirleri İsmet Paşa'nın yayımladığı doğru sanılmış.",
  "C": "Hatalı değerlendirme: Her evden çorap ve çarık istendiği yanlış sanılmış.",
  "D": "Hatalı başlangıç: Emirlerin Ağustos 1921'de yayımlandığı yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Tekâlif-i Millîye Emirleri Ağustos 1921'de yayımlanmıştır.",
             ["Emirleri İsmet Paşa yayımlamıştır.", "Emirler 1923'te yayımlanmıştır."],
             ["Halk vergiden muaf tutulmuştur.", "Her evden çorap ve çarık istenmiştir.",
              "Komisyonlar kurulmuştur.", "Ordu Sakarya'da yenilmiştir."]), baz="agac"))

# 12 · K13 · görüş · kolay
S.append(Q("K13", "kolay", "şema",
 "Yukarıdaki balonlarda üç öğrencinin Tekâlif-i Millîye Emirleri ile ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Ali ve Emre", "Yalnız Ali", "Defne ve Emre", "Ali, Defne ve Emre"], "A",
 "Emirler bütün halkı kapsamış, kadınlar da çorap ve çamaşır hazırlayarak katkı vermiştir.",
 "Ali (D) · Defne (Y: her evden katkı istendi) · Emre (D).",
 "Ali ve Emre. Cevap A.",
 {"B": "Eksik değerlendirme: Emre'nin görüşü de doğrudur.", "C": "Hatalı değerlendirme: Defne'nin görüşü yanlıştır.",
  "D": "Hatalı değerlendirme: Emirler yalnızca zenginleri kapsamamıştır."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["ali", "defne", "emre"], ["Emirler, halkın orduya desteğini düzenli hâle getirdi.",
                                              "Emirler yalnızca zengin tüccarları kapsadı.", "Kadınlar da çorap örerek bu çabaya katıldı."], fs=34), baz="ogrenciler"))

# 13 · Tip3c · bağlam/ek bilgi · zor
S.append(Q("Tip3c", "zor", "metin",
 "Mustafa Kemal 7-8 Ağustos 1921'de Tekâlif-i Millîye Emirleri'ni yayımladı. Bir öğrenci bu bilgiden yola çıkarak şu yorumu yaptı: "
 "“Bu emirler, ordunun çok yakında yapılacak büyük bir savaşa hazırlanması için çıkarılmıştır.”\n\n"
 "<b>Öğrencinin bu yoruma ulaşabilmesi için aşağıdakilerden hangisini de bilmesi gerekir?</b>",
 ["Yunan ordusunun o günlerde Ankara'ya doğru ilerlemeye hazırlandığını", "Emirlerin her ilçede kurulan komisyonlarca uygulandığını",
  "Kadınların ordu için çorap ve çamaşır hazırladığını", "Emirlerde silah ve cephanenin teslimi için üç gün süre verildiğini"], "A",
 "Yorumun anahtarı 'yakında yapılacak büyük savaş'tır; bunun için Yunan ordusunun Ankara'ya ilerleme hazırlığının bilinmesi gerekir.",
 "Metinde yalnızca emirlerin tarihi var; o günlerdeki askerî durum bilinmeli.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Uygulama biçimi yaklaşan savaşı göstermez.", "C": "Doğru ama ilgisiz: Halkın katkısı savaşın yakınlığını açıklamaz.",
  "D": "Doğru ama yetersiz: Süre bilgisi tek başına yaklaşan savaşı göstermez."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 14 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir öğrenci araştırma ödevinde şu sonuca ulaşmıştır: “Tekâlif-i Millîye Emirleri toplumun her kesiminden fedakârlık beklemiştir.”\n\n"
 "<b>Aşağıdakilerden hangisi öğrencinin bu sonucunu destekleyen bir kanıttır?</b>",
 ["Her evden giyim eşyası, tüccardan mal, ustalardan emek istenmesi", "Emirlerin Ağustos 1921'de yayımlanması",
  "Emirleri Mustafa Kemal'in Başkomutan sıfatıyla yayımlaması", "Ordunun savunma hattını Sakarya Nehri'nin doğusunda kurması"], "A",
 "Emirler köylüden tüccara, kadınlardan ustalara kadar herkesi kapsamıştır.",
 "Sonuç 'her kesim' vurgusu taşır; kanıt da farklı kesimleri göstermelidir.",
 "Cevap A.",
 {"B": "İlgisiz: Tarih, kimlerin fedakârlık yaptığını göstermez.", "C": "İlgisiz: Emri verenin kim olduğu halkın kapsamını göstermez.",
  "D": "İlgisiz: Askerî bir bilgidir; halkın fedakârlığını kanıtlamaz."},
 kalip="", beceri="kanıt değerlendirme"))

# 15 · S1 · belge · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıda Ağustos 1921'de bir ilçede halka duyurulduğu düşünülen temsilî bir komisyon duyurusu verilmiştir.\n\n"
 "<b>Bu duyuruya göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Ordunun giyim ihtiyacı halkın katkısıyla karşılanmaya çalışılmıştır.", "Ordu için gereken giyim eşyası yurt dışından satın alınmıştır.",
  "Eşya vermek yalnızca isteyen ailelere bırakılmıştır.", "Duyuru, savaş sona erdikten sonra yapılmıştır."], "A",
 "Tekâlif-i Millîye ile her evden çamaşır, çorap ve çarık istenmiştir.",
 "Duyuruda: 'her hane', 'teslim edecektir', 'ordumuzun ihtiyacı'.",
 "Cevap A.",
 {"B": "Belgede yok: Eşya halktan toplanmaktadır.", "C": "Ters anlam: 'Her hane ... teslim edecektir' zorunluluk bildirir.",
  "D": "Ters bilgi: Duyuru savaş sürerken, ordunun ihtiyacı için yapılmıştır."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("resmi", ["Tekâlif-i Millîye Komisyonu Duyurusu",
                         "Ordumuzun ihtiyacı için ilçemizdeki her hane birer kat çamaşır, birer çift çorap ve birer çift çarık hazırlayarak "
                         "en kısa sürede komisyonumuza teslim edecektir. Teslim edilen eşyalar deftere kaydedilecektir."], fs=34), baz="belge"))

set_yaz(K, 1, S)
