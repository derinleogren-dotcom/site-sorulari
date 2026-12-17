from o834 import *
S = []

# 1 · H1 · harita · zor
S.append(Q("H1", "zor", "şema",
 "Tekâlif-i Millîye Emirleri, TBMM Hükûmeti'nin denetimindeki yerlerde kurulan komisyonlar aracılığıyla uygulanmıştır. "
 "Ağustos 1921'de Batı Anadolu'nun bir bölümü Yunan işgali altındaydı.\n\n"
 "<b>Yukarıdaki haritada numaralandırılan şehirlerden hangilerinde o günlerde Tekâlif-i Millîye komisyonları çalışabilirdi?</b>",
 ["I ve II", "I ve III", "III ve IV", "II ve IV"], "C",
 "Ağustos 1921'de İzmir ve Bursa Yunan işgali altındaydı; Konya ve Sivas TBMM Hükûmeti'nin denetimindeydi.",
 "I İzmir (işgal, Mayıs 1919) · II Bursa (işgal, Temmuz 1920) · III Konya · IV Sivas.",
 "III ve IV. Cevap C.",
 {"A": "Bilgi hatası: İzmir ve Bursa işgal altındaydı.", "B": "Kısmi hata: İzmir işgal altındaydı.",
  "D": "Kısmi hata: Bursa işgal altındaydı."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita(TR, [("I", S_["İzmir"]), ("II", S_["Bursa"]), ("III", S_["Konya"]), ("IV", S_["Sivas"])]), baz="harita:tr"))

# 2 · K1 · öncüllü · orta
S.append(Q("K1", "orta", "metin",
 "Tekâlif-i Millîye Emirleri uygulanırken Anadolu'nun farklı bölgelerinde yaşayan köylü ve kentli, kadın ve erkek, genç ve yaşlı herkes ordunun ihtiyaçları için elindekini verdi.\n\n"
 "Bu bilgiye göre,\nI. Millî birlik ve beraberlik duygusu güçlenmiştir.\nII. Mücadele yalnızca cephede değil, cephe gerisinde de sürdürülmüştür.\n"
 "III. Halkın tamamı askere alınmıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B",
 "Toplumun her kesiminin katkısı millî birliği güçlendirmiş, cephe gerisi de mücadelenin parçası olmuştur.",
 "I: 'herkes'. II: Köylerde ve kasabalarda verilen destek. III: Metin askere almadan değil, malzeme katkısından söz eder.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: Cephe gerisindeki katkı da anlatılmıştır.", "C": "Desteklenmeyen yargı: Halkın askere alındığına dair bilgi yoktur.",
  "D": "Desteklenmeyen yargı: III çıkarılamaz; I seçilmemiştir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde bir Tekâlif-i Millîye komisyonunda görevlinin halkın getirdiği eşyaları deftere kaydetmesi temsilî olarak canlandırılmıştır.\n\n"
 "<b>Görevlinin getirilen eşyaları kaydetmesinin amacı aşağıdakilerden hangisi olabilir?</b>",
 ["Toplanan malların düzenli olarak takip edilmesini sağlamak", "Halkın seçimlerde oy kullanmasını sağlamak",
  "Yabancı devletlere ordunun gücü hakkında bilgi vermek", "Ailelerin çocuklarını okula kaydettirmek"], "A",
 "Komisyonlar teslim alınan malları kayda geçirerek düzenli bir toplama ve dağıtım sağlamıştır.",
 "Görsel: masa, açık defter, eşya getiren halk, kağnı.",
 "Cevap A.",
 {"B": "İlgisiz: Komisyonun görevi seçim değildir.", "C": "Mantık hatası: Ordunun durumu düşmana bildirilmez.",
  "D": "İlgisiz: Komisyon eğitimle ilgili değildir."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=komisyon("Komisyon kaydı"), baz="ITA834_komisyon"))

# 4 · K3 · olumsuz · orta · uzun şıklı
S.append(Q("K3", "orta", "metin",
 "Tekâlif-i Millîye Emirleri ile halktan ordunun ihtiyaçları için mal, hayvan, taşıt ve emek desteği istenmiştir.\n\n"
 "<b>Aşağıdakilerden hangisi Tekâlif-i Millîye Emirleri ile halktan istenenler arasında yer almaz?</b>",
 ["Halkın evlerini ordu karargâhı olarak kullanılmak üzere tümüyle boşaltması", "Demirci, marangoz gibi ustaların ordu için çalışması",
  "Sahibi olmayan mallara el konulması", "Halkın taşıtlarıyla ayda bir kez 100 km askerî taşıma yapması"], "A",
 "Emirlerde evlerin boşaltılması gibi bir hüküm yoktur.",
 "B, C, D emirlerde yer alır.",
 "A. Cevap A.",
 {"B": "Emirlerde var: Ustalar ordu için çalışmıştır.", "C": "Emirlerde var: Sahipsiz mallara el konulmuştur.",
  "D": "Emirlerde var: Taşıtlar ayda bir 100 km taşıma yapmıştır."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · gruplu grafik · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki grafikte üç köyün Ağustos 1921'deki buğday miktarı ile bu köylerin orduya verdiği buğday miktarı gösterilmiştir.\n\n"
 "<b>Grafiğe göre hangi köy, Tekâlif-i Millîye Emirleri'nde erzak için belirlenen oranda buğday vermiştir?</b>",
 ["Yalnız X", "Yalnız Y", "X ve Z", "Y ve Z"], "A",
 "Emirlere göre erzakın %40'ı orduya verilecekti.",
 "X: 400/1000 = %40 · Y: 450/1500 = %30 · Z: 400/800 = %50.",
 "Yalnız X. Cevap A.",
 {"B": "Yanlış oran: Y köyü %30 vermiştir.", "C": "Yanlış oran: Z köyü %50 vermiştir; verilen miktarların eşitliğine bakılmış.",
  "D": "Yanlış okuma: Y ve Z belirlenen orana uymamıştır."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=cubuk(["X köyü", "Y köyü", "Z köyü"], None, ybas="Buğday (kg)", baslik="Köylerin buğdayı ve orduya verilen buğday",
              seri=[("Köydeki buğday", [1000, 1500, 800]), ("Orduya verilen", [400, 450, 400])]), baz="grafik"))

# 6 · K6 · eşleştirme (sahne) · kolay
S.append(Q("K6", "kolay", "resim",
 "Yukarıdaki görselde bir komisyonda toplanan eşyalar numaralandırılmıştır (I çoraplar, II çamaşırlar, III erzak çuvalları, IV at nalı). Aşağıda ise Tekâlif-i Millîye Emirleri'nden bazı hükümler verilmiştir.\n"
 "a) Her evden bir çift istenmiştir.\nb) Yüzde kırkı orduya verilmiştir.\nc) Ustalar ordu için üretmiştir.\n\n"
 "<b>Numaralı eşyalar ile hükümler nasıl eşleştirilmelidir?</b>",
 ["I-b, III-a, IV-c", "I-a, III-c, IV-b", "I-a, III-b, IV-c", "I-c, III-b, IV-a"], "C",
 "Çorap her evden istenmiş; erzakın %40'ı alınmış; nal gibi ürünleri demirciler ordu için yapmıştır.",
 "I çoraplar → a · III erzak çuvalları → b · IV nal → c.",
 "Cevap C.",
 {"A": "Kayma: Çorap ile erzak hükümleri yer değiştirmiş.", "B": "Kayma: Erzak ile nal hükümleri yer değiştirmiş.",
  "D": "Kayma: Çorap ile nal hükümleri yer değiştirmiş."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=esya("Komisyon ambarı", halkalar=list(zip(ESYA_HALKA, ["I", "II", "III", "IV"]))), baz="ITA834_esya"))

# 7 · K7 · sıralama · orta
S.append(Q("K7", "orta", "metin",
 "I. Eşyaların komisyonlara teslim edilmesi\nII. Komisyonların ilçelerde kurulması\nIII. Eşyaların kağnılarla cepheye taşınması\nIV. Emirlerin Başkomutan tarafından yayımlanması\n\n"
 "<b>Tekâlif-i Millîye uygulamasıyla ilgili yukarıdaki aşamaların oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - IV - I - III", "IV - I - II - III", "IV - II - III - I", "IV - II - I - III"], "D",
 "Önce emirler yayımlanmış, ilçelerde komisyonlar kurulmuş, halk eşyaları teslim etmiş ve eşyalar cepheye taşınmıştır.",
 "IV → II → I → III.",
 "Cevap D.",
 {"A": "Mantık hatası: Komisyonlar emirlere dayanılarak kurulmuştur.", "B": "Mantık hatası: Eşyalar komisyonlar kurulduktan sonra teslim edilmiştir.",
  "C": "Mantık hatası: Eşyalar teslim edilmeden taşınamaz."},
 kalip="", beceri="süreç sıralama", sira_sabit=True))

# 8 · K8 · panel3 boşluk · orta
S.append(Q("K8", "orta", "şema",
 "Yukarıdaki panellerde 1921 yazında birbirini izleyen gelişmeler verilmiş, ortadaki panel soru işaretiyle boş bırakılmıştır.\n\n"
 "<b>Neden-sonuç ilişkisine göre soru işaretli panele aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Ordunun halkın katkısıyla donatılması", "Londra Konferansı'nın toplanması", "Saltanatın kaldırılması", "Mudanya Ateşkesi'nin imzalanması"], "A",
 "Kütahya-Eskişehir yenilgisinden sonra ordu Tekâlif-i Millîye ile donatılmış ve Sakarya'da zafer kazanılmıştır.",
 "Temmuz: yenilgi → Ağustos: ? → Eylül: Sakarya zaferi.",
 "Cevap A.",
 {"B": "Kronoloji: Londra Konferansı Şubat-Mart 1921'de toplanmıştır.", "C": "Kronoloji: Saltanat Kasım 1922'de kaldırılmıştır.",
  "D": "Kronoloji: Mudanya Ateşkesi Ekim 1922'dedir."},
 kalip="görselli", beceri="neden-sonuç",
 gorsel=panel3(["Temmuz 1921", "Ağustos 1921", "Eylül 1921"], ["Kütahya-Eskişehir yenilgisi", "?", "Sakarya zaferi"], fs=42), baz="panel3"))

# 9 · K9 · D/Y kartlar · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki kartlarda Başkomutanlık Kanunu ve Tekâlif-i Millîye Emirleri ile ilgili ifadeler verilmiştir.\n\n"
 "<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - D - D", "D - Y - Y - D", "D - D - Y - D", "Y - D - Y - D"], "C",
 "Kanun 5 Ağustos 1921'de çıkarıldı ve yetkiler üç ay süreyle verildi; emirler kanundan sonra, Sakarya'ya hazırlık için yayımlandı.",
 "I D · II D · III Y · IV D.",
 "D - D - Y - D. Cevap C.",
 {"A": "Kronoloji: Emirler kanundan sonra yayımlanmıştır.", "B": "Hatalı değerlendirme: Yetkiler üç ay süreyle verilmiştir.",
  "D": "Hatalı değerlendirme: Kanunun tarihi doğrudur."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=kartlar(["Başkomutanlık Kanunu 5 Ağustos 1921'de çıkarıldı.", "Kanunla TBMM'nin yetkileri üç ay süreyle Mustafa Kemal'e verildi.",
                 "Tekâlif-i Millîye Emirleri bu kanundan önce yayımlandı.", "Emirler Sakarya'ya hazırlık amacı taşıyordu."], fs=36), baz="kartlar"))

# 10 · K10 · tablo hata · zor
S.append(Q("K10", "zor", "şema",
 "Yukarıdaki tabloda bir öğrencinin Tekâlif-i Millîye Emirleri'nin bazı hükümleriyle ilgili hazırladığı özet verilmiştir. Tablodaki bilgilerden biri yanlıştır.\n\n"
 "<b>Yanlış bilginin bulunduğu satır ve bu bilginin doğrusu aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["III · %20", "III · %10", "I · %20", "IV · 3 ay"], "A",
 "Binek ve yük hayvanları ile taşıtların %20'si orduya verilecekti.",
 "I erzak %40 D · II ticari mallar %40 D · III hayvanlar %40 Y (%20) · IV silah 3 gün D.",
 "Cevap A.",
 {"B": "Yanlış düzeltme: Oran %10 değil %20'dir.", "C": "Doğru bilgiyi bozma: Erzakın %40'ı alınmıştır.",
  "D": "Doğru bilgiyi bozma: Silahlar için süre üç gündür."},
 kalip="görselli", beceri="hata bulma",
 gorsel=tablo(["Mal", "Orduya verilecek kısım"],
              [["I. Yiyecek (erzak)", "%40"], ["II. Bez, kumaş, deri", "%40"], ["III. Binek ve yük hayvanları", "%40"], ["IV. Silah ve cephane", "3 gün içinde teslim"]], fs=40), baz="tablo"))

# 11 · K13 · görüş · kolay
S.append(Q("K13", "kolay", "şema",
 "Yukarıdaki balonlarda üç öğrencinin halkın Tekâlif-i Millîye Emirleri'ne neden destek verdiğiyle ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Can ve Elif", "Yalnız Emre", "Elif ve Emre", "Can ve Emre"], "D",
 "Halk ordunun yenilmesinin vatanın işgali demek olduğunu biliyor ve vatanını koruma bilinciyle hareket ediyordu.",
 "Can (D) · Elif (Y: ödül verildiğine dair bilgi yok) · Emre (D).",
 "Can ve Emre. Cevap D.",
 {"A": "Hatalı değerlendirme: Elif'in görüşü yanlıştır.", "B": "Eksik değerlendirme: Can'ın görüşü de doğrudur.",
  "C": "Hatalı değerlendirme: Elif'in görüşü yanlıştır."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["can", "elif", "emre"], ["Ordu yenilirse yurdun işgal edileceğini biliyordu.",
                                             "Emirlere uyanlara para ödülü verildiği için katıldı.", "Vatanını koruma bilinciyle hareket etti."], fs=34), baz="ogrenciler"))

# 12 · Tip3c · bağlam/ek bilgi · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğrenci şu yorumu yapmıştır: “Tekâlif-i Millîye Emirleri olmasaydı Türk ordusu Sakarya Meydan Muharebesi'ne yeterli malzemeyle giremeyebilirdi.”\n\n"
 "<b>Öğrencinin bu yoruma ulaşabilmesi için aşağıdakilerden hangisini de bilmesi gerekir?</b>",
 ["Ordunun Kütahya-Eskişehir'den çekilirken önemli miktarda silah ve malzeme kaybettiğini", "Emirlerin 7-8 Ağustos 1921'de yayımlandığını",
  "Komisyonların teslim alınan malları deftere kaydettiğini", "Mustafa Kemal'in Sakarya'dan sonra Mareşal rütbesi aldığını"], "A",
 "Yorum ordunun malzeme eksiğine dayanır; çekilme sırasında yaşanan kayıplar bu eksiği açıklar.",
 "Yorumda 'yeterli malzeme' vurgusu var; eksikliğin nedeni bilinmelidir.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Tarih eksikliği göstermez.", "C": "Doğru ama ilgisiz: Kayıt işlemi ordunun eksiğini açıklamaz.",
  "D": "Doğru ama ilgisiz: Sakarya'dan sonraki bir gelişmedir."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 13 · Tip3d · düzeltme · zor
S.append(Q("Tip3d", "zor", "metin",
 "“Tekâlif-i Millîye Emirleri doğrultusunda halkın elindeki <u>bütün</u> binek ve yük hayvanlarına el konulmuştur.”\n\n"
 "Bu cümlede altı çizili sözcük bilgi hatasına yol açmaktadır.\n\n<b>Cümlenin doğru olması için altı çizili sözcük yerine aşağıdakilerden hangisi getirilmelidir?</b>",
 ["yüzde yirmisi", "yüzde kırkı", "yarısı", "sahipsiz olanlar dışındaki bütün"], "A",
 "Binek ve yük hayvanları ile taşıtların %20'sine el konulmuştur.",
 "Hayvan/taşıt %20 · erzak ve ticari mal %40.",
 "Cevap A.",
 {"B": "Oran karışıklığı: %40 erzak ve ticari mallar içindir.", "C": "Oran hatası: Yarısı alınmamıştır.",
  "D": "Oran hatası: Hayvanların büyük kısmı halkta bırakılmıştır."},
 kalip="", beceri="hata düzeltme"))

# 14 · S1 · belge (olumsuz) · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıda Ağustos 1921'de bir kaymakamın Ankara'ya gönderdiği düşünülen temsilî bir yazı verilmiştir.\n\n"
 "<b>Bu yazıya dayanarak aşağıdakilerden hangisine ulaşılamaz?</b>",
 ["İlçede Tekâlif-i Millîye Komisyonu kurulduğuna", "Halkın uygulamaya istekle katıldığına",
  "İlçede giyim eşyası toplandığına", "Toplanan malzemenin tamamının Sakarya'da kullanıldığına"], "D",
 "Yazıda toplanan malzeme anlatılır; malzemenin nerede kullanıldığı bilgisi yoktur.",
 "Yazıda: komisyon kuruldu · 1200 çift çorap, 800 kat çamaşır, 40 kağnı · halk istekle katılıyor.",
 "D. Cevap D.",
 {"A": "Ulaşılır: 'komisyonumuz kurulmuştur'.", "B": "Ulaşılır: 'büyük bir istekle'.", "C": "Ulaşılır: çorap ve çamaşır toplanmıştır."},
 kalip="görselli", beceri="belge yorumlama", kok_tipi="olumsuz",
 gorsel=belge_("resmi", ["Başkomutanlık Makamına",
                         "İlçemizde Tekâlif-i Millîye Komisyonumuz kurulmuştur. Şimdiye kadar 1200 çift çorap, 800 kat çamaşır toplanmış, 40 kağnı askerî taşıma için yazılmıştır. "
                         "Halkımız büyük bir istekle katılmaktadır. — Kaymakam"], fs=34), baz="belge"))

# 15 · S3 · kodlama · orta
S.append(Q("S3", "orta", "şema",
 "Yukarıdaki tabloda Tekâlif-i Millîye Emirleri'ndeki bazı hükümler ve her hükmün kodu verilmiştir. Bir öğrenci aşağıdaki malların her biri için ilgili hükmün kodunu "
 "sırasıyla yazarak bir şifre oluşturacaktır.\n\nBinek ve yük hayvanları → Erzak → Silah ve cephane → Kağnı ve arabalar (askerî taşıma)\n\n"
 "<b>Öğrencinin oluşturacağı şifre aşağıdakilerden hangisidir?</b>",
 ["2431", "4231", "2341", "4421"], "A",
 "Hayvanların %20'si, erzakın %40'ı orduya verilir; silahlar 3 günde teslim edilir; taşıtlar ayda bir 100 km taşıma yapar.",
 "Hayvanlar 2 · Erzak 4 · Silah 3 · Taşıma 1.",
 "2431. Cevap A.",
 {"B": "Oran karışıklığı: Hayvanlar için %40 alınmış.", "C": "Sıra hatası: Erzak ile silahın kodları yer değiştirmiş.",
  "D": "Hatalı kodlama: Hayvanlar için %40, silah için %20 kodu kullanılmış."},
 kalip="görselli", beceri="kodlama", sira_sabit=True,
 gorsel=tablo(["Hüküm", "Kod"], [["Yüzde kırkı orduya verilir.", "4"], ["Yüzde yirmisi orduya verilir.", "2"],
                                 ["Üç gün içinde teslim edilir.", "3"], ["Ayda bir kez 100 km taşıma yapar.", "1"]], fs=40), baz="tablo"))

set_yaz(K, 4, S)
