from o834 import *
S = []
C_ = dict(S_, Kastamonu=(33.78, 41.38), İnebolu=(33.76, 41.98))

# 1 · H1 · harita · zor
S.append(Q("H1", "zor", "şema",
 "Yukarıdaki haritada Millî Mücadele döneminde cepheye malzeme ulaştırmak için kullanılan bir yol kesikli oklarla gösterilmiştir. "
 "Bu yolda yükler, halkın kağnıları ve hayvanlarıyla taşınıyordu.\n\n"
 "<b>Bu yolda kağnısıyla yük taşıyan bir köylünün yerine getirdiği Tekâlif-i Millîye yükümlülüğü ve taşımanın yönü aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["Yükümlülük: Ayda bir kez 100 km askerî taşıma · Yön: Kıyıdan iç bölgeye", "Yükümlülük: Silahları üç gün içinde teslim etme · Yön: İç bölgeden kıyıya",
  "Yükümlülük: Ayda bir kez 100 km askerî taşıma · Yön: İç bölgeden kıyıya", "Yükümlülük: Erzakın yüzde kırkını verme · Yön: Kıyıdan iç bölgeye"], "A",
 "Halkın taşıtları ayda bir kez 100 km askerî taşıma yapmıştır. Oklar Karadeniz kıyısındaki İnebolu'dan Kastamonu üzerinden Ankara'ya yönelir.",
 "I İnebolu (kıyı) → II Kastamonu → III Ankara (iç bölge).",
 "Cevap A.",
 {"B": "Yükümlülük ve yön hatası: Kağnıyla taşıma silah teslimi değildir; oklar kıyıdan içeri yönelir.",
  "C": "Yön hatası: Okların ucu Ankara'ya, yani iç bölgeye yönelir.", "D": "Yükümlülük hatası: Taşıma yapmak erzak vermek değildir."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True, uzun=True,
 gorsel=harita((31.4, 39.3, 36.0, 42.3), [("I", C_["İnebolu"]), ("II", C_["Kastamonu"]), ("III", S_["Ankara"])],
               oklar=[([C_["İnebolu"], C_["Kastamonu"]], "#2d5f8b", True), ([C_["Kastamonu"], (33.3, 40.5), S_["Ankara"]], "#2d5f8b", True)],
               yazilar=[("Karadeniz", (32.6, 42.05), 36)]), baz="harita:kuzey"))

# 2 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "TBMM'nin çıkardığı Başkomutanlık Kanunu ile yetki alan Mustafa Kemal, ordunun ihtiyaçlarını tek tek belirletmiş ve bu ihtiyaçları halkın katkısıyla karşılamak için "
 "Tekâlif-i Millîye Emirleri'ni yayımlamıştır.\n\n"
 "Bu bilgilere göre,\nI. Mustafa Kemal halkın gücüne güvenmiştir.\nII. Mustafa Kemal ordunun ihtiyaçlarını planlı biçimde karşılamaya çalışmıştır.\n"
 "III. Mustafa Kemal, millet adına TBMM'nin verdiği yetkiyi kullanmıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D",
 "Mustafa Kemal ihtiyaçları belirletip halkın katkısına başvurmuş; bunu TBMM'nin kanunla verdiği yetkiye dayanarak yapmıştır.",
 "I: Halkın katkısına başvurma. II: İhtiyaçların tek tek belirlenmesi. III: Başkomutanlık Kanunu.",
 "I, II ve III. Cevap D.",
 {"A": "Eksik çıkarım: II ve III de metinde dayanağı olan yargılardır.", "B": "Eksik çıkarım: Yetkinin TBMM'den alındığı da belirtilmiştir.",
  "C": "Eksik çıkarım: Halkın katkısına başvurulması I'i destekler."},
 kalip="öncüllü", kok_tipi="öncüllü", sira_sabit=True))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde bir ilçe komisyonunun ambarında toplanan eşyalar temsilî olarak gösterilmiştir.\n\n"
 "<b>Görseldeki III numaralı çuvallarda bulunan erzakla ilgili Tekâlif-i Millîye hükmü aşağıdakilerden hangisidir?</b>",
 ["Halkın ve tüccarın elindeki erzakın yüzde kırkı orduya verilir.", "Erzakın yüzde yirmisi orduya verilir.",
  "Erzakın tamamı orduya verilir.", "Erzak üç gün içinde yurt dışına satılır."], "A",
 "Emirlere göre yiyecek maddelerinin %40'ı orduya verilecekti.",
 "III numara: erzak çuvalları.",
 "Cevap A.",
 {"B": "Oran karışıklığı: %20 hayvanlar ve taşıtlar içindir.", "C": "Oran hatası: Erzakın tamamı alınmamıştır.",
  "D": "Yanlış bilgi: Erzak orduya verilmiştir."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=esya("Ambar", halkalar=list(zip(ESYA_HALKA, ["I", "II", "III", "IV"]))), baz="ITA834_esya"))

# 4 · K3 · olumsuz · kolay · uzun şıklı
S.append(Q("K3", "kolay", "metin",
 "Tekâlif-i Millîye Emirleri ile ordunun farklı alanlardaki eksiklerinin giderilmesi amaçlanmıştır.\n\n"
 "<b>Aşağıdakilerden hangisi Tekâlif-i Millîye Emirleri'nin amaçları arasında yer almaz?</b>",
 ["Ordunun giyim ihtiyacını karşılamak", "Ordunun ulaşım ve taşıma sorununu çözmek",
  "Ordunun silah ve cephane eksiğini gidermek", "Halktan toplanan mallarla dış ticaret yaparak gelir elde etmek"], "D",
 "Toplanan mallar orduya verilmiştir; dış ticaret amacı yoktur.",
 "A çamaşır-çorap-çarık · B taşıtlar · C silah teslimi · D emirlerde yok.",
 "D. Cevap D.",
 {"A": "Amaç: Giyim eşyası her evden istenmiştir.", "B": "Amaç: Taşıtlar orduya hizmet etmiştir.", "C": "Amaç: Silahlar toplanmıştır."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · yatay çubuk · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki grafikte dört kağnı sahibinin Eylül 1921'de yaptığı askerî taşıma mesafeleri gösterilmiştir.\n\n"
 "<b>Tekâlif-i Millîye Emirleri'ndeki taşıma yükümlülüğüne göre, bu ay yükümlülüğünü tam olarak yerine getirmeyen kağnı sahipleri hangileridir?</b>",
 ["Yalnız 2", "1 ve 3", "2 ve 4", "2, 3 ve 4"], "C",
 "Halkın taşıtları ayda bir kez 100 km askerî taşıma yapacaktı.",
 "1: 120 ✓ · 2: 60 ✗ · 3: 100 ✓ · 4: 80 ✗.",
 "2 ve 4. Cevap C.",
 {"A": "Eksik okuma: 4 numaralı kağnı sahibi de 100 km'ye ulaşmamıştır.", "B": "Ters okuma: Yükümlülüğü yerine getirenler seçilmiş.",
  "D": "Sınır hatası: 100 km taşıyan yükümlülüğünü yerine getirmiştir."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=cubuk(["1. kağnı sahibi", "2. kağnı sahibi", "3. kağnı sahibi", "4. kağnı sahibi"], [120, 60, 100, 80], xbas="Taşıma mesafesi (km)",
              baslik="Eylül 1921'de yapılan askerî taşımalar", yatay=True), baz="grafik"))

# 6 · K5 · çok sütunlu · orta
S.append(Q("K5", "orta", "metin",
 "1921 yazında yaşanan gelişmeler arasında neden-sonuç ilişkileri vardır.\n\n"
 "<b>Aşağıdakilerin hangisinde neden ile sonuç doğru olarak verilmiştir?</b>",
 ["Neden: Kütahya-Eskişehir Savaşları'nın kaybedilmesi · Sonuç: Başkomutanlık Kanunu ve Tekâlif-i Millîye Emirleri",
  "Neden: Tekâlif-i Millîye Emirleri · Sonuç: Kütahya-Eskişehir Savaşları'nın kaybedilmesi",
  "Neden: Sakarya Meydan Muharebesi'nin kazanılması · Sonuç: Tekâlif-i Millîye Emirleri",
  "Neden: Tekâlif-i Millîye Emirleri · Sonuç: Lozan Antlaşması'nın hemen imzalanması"], "A",
 "Kütahya-Eskişehir yenilgisinden sonra Mustafa Kemal Başkomutan olmuş ve emirleri yayımlamıştır.",
 "B ve C'de neden ile sonuç yer değiştirmiştir; D'de sonuç emirlerle doğrudan ilgili değildir.",
 "Cevap A.",
 {"B": "Ters ilişki: Yenilgi emirlerden önce yaşanmıştır.", "C": "Ters ilişki: Emirler Sakarya'dan önce yayımlanmıştır.",
  "D": "Kronoloji: Lozan 1923'te imzalanmıştır; emirlerin doğrudan sonucu değildir."},
 kalip="", beceri="neden-sonuç", uzun=True))

# 7 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda bazı kavramlar, sağda açıklamalar verilmiştir. Sağdaki açıklamalardan biri açıkta kalacaktır.\n\n<b>Kavramlar ile açıklamalar nasıl eşleştirilmelidir?</b>",
 ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-d, 3-c", "1-c, 2-b, 3-a"], "A",
 "Tekâlif-i Millîye 'millî yükümlülükler' anlamına gelir; Başkomutan ordunun en yüksek komutanıdır; komisyonlar emirleri ilçede uygulamıştır.",
 "1 → a · 2 → b · 3 → c · d (Meclis Başkanı) açıkta.",
 "Cevap A.",
 {"B": "Kayma: Tekâlif-i Millîye ile Başkomutan yer değiştirmiş.", "C": "Kavram karışıklığı: Başkomutan ile Meclis Başkanı aynı görev değildir.",
  "D": "Kayma: Tekâlif-i Millîye ile komisyon yer değiştirmiş."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["Tekâlif-i Millîye", "Başkomutan", "Komisyon"],
                 ["Millî yükümlülükler", "Ordunun en yüksek komutanı", "Emirleri ilçede uygulayan kurul", "Meclisin başkanı"]), baz="eslestir"))

# 8 · K7 · sıralama · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki kartlarda bir çift çarığın Tekâlif-i Millîye döneminde askere ulaşma yolculuğunun aşamaları karışık olarak verilmiştir.\n\n"
 "<b>Bu aşamaların oluş sırası aşağıdakilerden hangisidir?</b>",
 ["I - II - IV - III", "II - I - IV - III", "II - IV - I - III", "II - I - III - IV"], "B",
 "Çarık evde hazırlanmış, komisyona teslim edilmiş, kağnıyla cepheye taşınmış ve askere dağıtılmıştır.",
 "II hazırlama → I teslim → IV taşıma → III dağıtım.",
 "Cevap B.",
 {"A": "Mantık hatası: Çarık hazırlanmadan teslim edilemez.", "C": "Mantık hatası: Çarık komisyona teslim edilmeden taşınmaz.",
  "D": "Mantık hatası: Çarık cepheye taşınmadan askere dağıtılamaz."},
 kalip="görselli", beceri="süreç sıralama", sira_sabit=True,
 gorsel=kartlar(["Köylü çarıkları komisyona teslim etti.", "Evlerde çarık ve çorap hazırlandı.",
                 "Çarıklar askerlere dağıtıldı.", "Çarıklar kağnılarla cepheye taşındı."], fs=40), baz="kartlar"))

# 9 · K8 · Venn boşluk · orta
S.append(Q("K8", "orta", "şema",
 "Yukarıdaki Venn şemasında Tekâlif-i Millîye Emirleri ile Maarif Kongresi'nin bazı özellikleri verilmiş, ortak alan soru işaretiyle boş bırakılmıştır.\n\n"
 "<b>Ortak alana aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Sakarya Meydan Muharebesi'nden önce gerçekleşti.", "Eğitim konularını ele aldı.", "Halktan mal toplandı.", "Saltanat kaldırıldı."], "A",
 "Maarif Kongresi 16 Temmuz 1921'de, Tekâlif-i Millîye 7-8 Ağustos 1921'de; ikisi de Sakarya'dan (23 Ağustos) öncedir.",
 "B yalnız Maarif Kongresi'ne, C yalnız Tekâlif-i Millîye'ye aittir; D ikisine de ait değildir.",
 "Cevap A.",
 {"B": "Yalnız birine ait: Eğitim konuları Maarif Kongresi'ne aittir.", "C": "Yalnız birine ait: Mal toplama Tekâlif-i Millîye'ye aittir.",
  "D": "İkisine de ait değil: Saltanat 1922'de kaldırılmıştır."},
 kalip="görselli", beceri="karşılaştırma",
 gorsel=venn("Tekâlif-i Millîye", "Maarif Kongresi", "Ordunun ihtiyaçları için halktan destek", "?", "Millî eğitim programı tartışıldı", fs=34), baz="venn"))

# 10 · K10 · hata bulma · zor
S.append(Q("K10", "zor", "şema",
 "Yukarıda bir öğrencinin Tekâlif-i Millîye Emirleri için hazırladığı bilgi kartı verilmiştir. Karttaki bilgilerden biri yanlıştır.\n\n"
 "<b>Yanlış bilgi ve doğru hâli aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["III · Ordunun Sakarya öncesi ihtiyaçlarını karşılamak için", "I · TBMM Başkanvekili tarafından",
  "II · 23 Nisan 1920'de", "IV · Yalnızca Ankara'da kurulan bir komisyonla"], "A",
 "Emirler, Sakarya Meydan Muharebesi öncesinde ordunun ihtiyaçlarını karşılamak için yayımlanmıştır.",
 "I D · II D · III Y (Sakarya'yı kutlamak değil, Sakarya'ya hazırlanmak) · IV D.",
 "Cevap A.",
 {"B": "Doğru bilgiyi bozma: Emirleri Başkomutan Mustafa Kemal yayımlamıştır.", "C": "Doğru bilgiyi bozma: 23 Nisan 1920 TBMM'nin açılış tarihidir.",
  "D": "Doğru bilgiyi bozma: Komisyonlar her ilçede kurulmuştur."},
 kalip="görselli", beceri="hata bulma",
 gorsel=notlar("Bilgi kartı: Tekâlif-i Millîye", ["Kim yayımladı? Başkomutan Mustafa Kemal", "Ne zaman? 7-8 Ağustos 1921",
                                                 "Neden? Sakarya zaferini kutlamak için", "Nasıl? Her ilçede kurulan komisyonlarla"]), baz="notlar"))

# 11 · K13 · görüş · kolay
S.append(Q("K13", "kolay", "şema",
 "Yukarıdaki balonlarda üç öğrencinin Tekâlif-i Millîye Emirleri'nde Mustafa Kemal'in rolüyle ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Elif ve Defne", "Yalnız Elif", "Defne ve Emre", "Elif, Defne ve Emre"], "A",
 "Mustafa Kemal emirleri, TBMM'nin Başkomutanlık Kanunu ile verdiği yetkiye dayanarak Başkomutan sıfatıyla yayımlamıştır.",
 "Elif (D) · Defne (D) · Emre (Y: İstanbul Hükûmeti Millî Mücadele'ye karşıydı).",
 "Elif ve Defne. Cevap A.",
 {"B": "Eksik değerlendirme: Defne'nin görüşü de doğrudur.", "C": "Hatalı değerlendirme: Emre'nin görüşü yanlıştır.",
  "D": "Hatalı değerlendirme: Emirler İstanbul Hükûmeti'nin onayıyla yayımlanmamıştır."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["elif", "defne", "emre"], ["Emirleri Başkomutan olarak yayımladı.",
                                               "Mustafa Kemal, TBMM'nin verdiği yetkiye dayandı.", "Emirler İstanbul Hükûmeti'nin onayıyla yayımlandı."], fs=34), baz="ogrenciler"))

# 12 · Tip3c · bağlam/ek bilgi · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğrenci şu yorumu yapmıştır: “Tekâlif-i Millîye'de halkın taşıtlarının askerî taşımada kullanılması çok önemliydi; çünkü malzemeyi cepheye ulaştırmanın başka bir yolu neredeyse yoktu.”\n\n"
 "<b>Öğrencinin bu yoruma ulaşabilmesi için aşağıdakilerden hangisini de bilmesi gerekir?</b>",
 ["Anadolu'da demir yolu ve kara yolu imkânlarının çok yetersiz olduğunu", "Taşıtların yüzde yirmisine el konulduğunu",
  "Komisyonların teslim alınan malları kaydettiğini", "Emirlerin Ağustos 1921'de yayımlandığını"], "A",
 "Yol ve demir yolu imkânlarının yetersizliği, kağnı ve hayvanla taşımayı vazgeçilmez kılmıştır.",
 "Yorumun gerekçesi 'başka yolun neredeyse olmaması'dır; ulaşım altyapısı bilinmelidir.",
 "Cevap A.",
 {"B": "Doğru ama yetersiz: Oran bilgisi ulaşım imkânlarını açıklamaz.", "C": "Doğru ama ilgisiz: Kayıt işlemi ulaşımla ilgili değildir.",
  "D": "Doğru ama ilgisiz: Tarih ulaşım koşullarını göstermez."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 13 · Tip3k · kanıt · kolay
S.append(Q("Tip3k", "kolay", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “Tekâlif-i Millîye Emirleri planlı ve düzenli bir uygulamadır.”\n\n"
 "<b>Aşağıdakilerden hangisi öğrencinin bu sonucunu destekleyen bir kanıttır?</b>",
 ["Her mal için alınacak oranların ve teslim sürelerinin önceden belirlenmesi", "Emirlerin savaş sürerken yayımlanması",
  "Kadınların evlerde çorap örmesi", "Halkın emirlere istekle katılması"], "A",
 "Oranlar (%40, %20) ve süreler (üç gün, ayda bir 100 km) önceden belirlenmiş; uygulama komisyonlarla yürütülmüştür.",
 "Sonuç 'planlı ve düzenli' vurgusu taşır; kanıt kuralların önceden belirlendiğini göstermelidir.",
 "Cevap A.",
 {"B": "İlgisiz: Zaman bilgisi planlılığı göstermez.", "C": "İlgisiz: Halkın katkısını gösterir, planı göstermez.",
  "D": "İlgisiz: Halkın tutumunu gösterir, uygulamanın düzenini göstermez."},
 kalip="", beceri="kanıt değerlendirme"))

# 14 · S2 · analoji · zor
S.append(Q("S2", "zor", "metin",
 "Bir apartmanda çatının onarılması gerekmektedir. Yönetim, her dairenin büyüklüğüne göre belirlenen oranda katkı vermesini kararlaştırır; böylece büyük daireler daha çok, küçük daireler daha az öder.\n\n"
 "<b>Tekâlif-i Millîye Emirleri'nin hangi özelliği bu uygulamaya en çok benzer?</b>",
 ["Halkın elindeki malın miktarına göre belirli bir oranda katkı vermesi", "Silahların üç gün içinde teslim edilmesi",
  "Emirlerin Başkomutan tarafından yayımlanması", "Komisyonların ilçelerde kurulması"], "A",
 "Erzak ve ticari malların %40'ı, hayvan ve taşıtların %20'si alındığı için çok malı olan çok, az malı olan az katkı vermiştir.",
 "Daire büyüklüğü ↔ eldeki mal miktarı · oran ↔ %40, %20.",
 "Cevap A.",
 {"B": "Benzerlik yok: Süre bilgisi oranlı katkıyla ilgili değildir.", "C": "Yüzeysel benzerlik: Karar veren makam benzer olabilir ama özellik oranlı katkıdır.",
  "D": "Benzerlik yok: Komisyonlar uygulamayı yürüten kuruldur."},
 kalip="", beceri="analoji"))

# 15 · S3 · kodlama · orta
S.append(Q("S3", "orta", "şema",
 "Yukarıdaki numaralı kartlarda Tekâlif-i Millîye Emirleri ile ilgili ifadeler verilmiştir. Bir öğrenci, doğru ifadelerin numaralarını küçükten büyüğe yan yana yazarak bir şifre oluşturacaktır.\n\n"
 "<b>Öğrencinin oluşturacağı şifre aşağıdakilerden hangisidir?</b>",
 ["1346", "1345", "2346", "136"], "A",
 "Her evden çorap istendi, silahlar üç günde teslim edilecekti, sahipsiz mallara el konuldu, ustalar ordu için çalıştı. Erzakın %40'ı, hayvanların %20'si alındı.",
 "1 D · 2 Y · 3 D · 4 D · 5 Y · 6 D.",
 "1346. Cevap A.",
 {"B": "Oran karışıklığı: Hayvanların %40'ının alındığı doğru sanılmış, ustalar atlanmış.", "C": "Hatalı değerlendirme: Erzakın tamamının alındığı doğru sanılmış.",
  "D": "Eksik değerlendirme: Sahipsiz mallara el konulduğu atlanmış."},
 kalip="görselli", beceri="kodlama", sira_sabit=True,
 gorsel=kartlar(["Her ev bir çift çorap verecek.", "Erzakın tamamı alınacak.", "Silahlar üç günde teslim edilecek.",
                 "Sahipsiz mallara el konacak.", "Hayvanların %40'ı alınacak.", "Ustalar ordu için çalışacak."],
                etiketler=["1", "2", "3", "4", "5", "6"], fs=36), baz="kartlar"))

set_yaz(K, 7, S)
