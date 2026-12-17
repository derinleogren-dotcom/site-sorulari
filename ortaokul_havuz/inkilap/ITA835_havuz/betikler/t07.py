from o835 import *
S = []

# 1 · H1 · harita · orta
S.append(Q("H1", "orta", "şema",
 "Yukarıdaki haritada kesikli oklar, Eylül 1921'de Yunan ordusunun yaptığı bir hareketi göstermektedir.\n\n"
 "<b>Haritadaki hareket hangi gelişmenin sonucudur ve Türk ordusu için hangi dönemi başlatmıştır?</b>",
 ["Kütahya-Eskişehir yenilgisi · Geri çekilme dönemi", "Sakarya zaferi · Taarruz (saldırı) dönemi",
  "Büyük Taarruz · Ateşkes dönemi", "Sakarya zaferi · Geri çekilme dönemi"], "B",
 "Sakarya'da yenilen Yunan ordusu Eskişehir-Afyon hattına çekilmiş; Türk ordusu savunmadan taarruz dönemine geçmiştir.",
 "Oklar Sakarya'dan batıya, Eskişehir ve Afyon yönüne uzanır.",
 "Cevap B.",
 {"A": "Yön hatası: Kütahya-Eskişehir'den sonra doğuya çekilen Türk ordusudur.", "C": "Kronoloji: Büyük Taarruz 1922'dedir ve Yunan ordusu Anadolu'dan çıkarılmıştır.",
  "D": "Sonuç hatası: Sakarya'dan sonra Türk ordusu geri çekilmemiştir."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=sakarya_haritasi(oklar=[([(31.95, 39.5), (31.2, 39.7), (30.7, 39.75)], YUN, True), ([(31.9, 39.4), (31.2, 39.05), (30.75, 38.85)], YUN, True)],
                         noktalar=[(S_["Eskişehir"], "Eskişehir"), (S_["Afyon"], "Afyon"), (S_["Ankara"], "Ankara")]), baz="harita:sakarya"))

# 2 · K1 · öncüllü · zor
S.append(Q("K1", "zor", "metin",
 "Sakarya zaferinden sonra Fransa ile Ankara Antlaşması imzalandı ve Fransa, TBMM Hükûmeti'ni resmen muhatap alan ilk İtilaf devleti oldu. "
 "Aynı dönemde İtalya da Anadolu'daki askerlerini çekmeye başladı.\n\n"
 "Bu bilgilere göre,\nI. Sakarya zaferi İtilaf devletleri arasındaki birliği zayıflatmıştır.\nII. Sakarya zaferi TBMM'nin uluslararası alanda güç kazanmasına katkı sağlamıştır.\n"
 "III. İngiltere, Sakarya'dan hemen sonra TBMM'yi resmen tanımıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız II", "I ve II", "I, II ve III"], "C",
 "Sakarya zaferi askerî olduğu kadar siyasi sonuçlar da doğurmuş; İtilaf devletleri ayrı ayrı TBMM ile ilişki kurmuştur.",
 "I: Fransa ve İtalya ayrı hareket etmiştir. II: Fransa TBMM'yi muhatap almıştır. III: Metinde İngiltere'den söz edilmez.",
 "I ve II. Cevap C.",
 {"A": "Eksik çıkarım: TBMM'nin uluslararası alanda güç kazandığı da açıktır.", "B": "Eksik çıkarım: İtilaf birliğinin zayıfladığı da çıkarılabilir.",
  "D": "Metin dışı yargı: İngiltere'ye ilişkin bilgi yoktur."},
 kalip="öncüllü", kok_tipi="öncüllü", sira_sabit=True))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde Büyük Taarruz'un başlangıcı temsilî olarak canlandırılmıştır. Mustafa Kemal, taarruzun şafak vakti topçu ateşiyle başlamasını emretmişti.\n\n"
 "<b>Taarruzun bu şekilde başlatılmasının temel amacı aşağıdakilerden hangisidir?</b>",
 ["Düşmanı habersiz ve hazırlıksız yakalamak", "Düşmana ateşkes teklif etmek", "Ordunun geri çekilmesine zaman kazandırmak", "Savaşı Meclisten yönetmek"], "A",
 "Büyük Taarruz, gizlilik içinde hazırlanmış ve şafakta bir baskın olarak başlamıştır.",
 "Görsel: Kocatepe, şafak, top · Metin: şafak vakti topçu ateşi.",
 "Cevap A.",
 {"B": "Amaç hatası: Taarruz bir saldırıdır.", "C": "Nitelik hatası: Geri çekilme Sakarya öncesine aittir.",
  "D": "Görselle çelişir: Mustafa Kemal cephededir."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=kocatepe("Şafak · 26 Ağustos 1922"), baz="ITA835_kocatepe"))

# 4 · K3 · olumsuz · kolay
S.append(Q("K3", "kolay", "metin",
 "Büyük Taarruz'un kazanılması Millî Mücadele'nin askerî safhasını büyük ölçüde sona erdirmiştir.\n\n"
 "<b>Aşağıdakilerden hangisi Büyük Taarruz'un sonuçlarından biri değildir?</b>",
 ["İzmir'in kurtarılması", "Mudanya Ateşkesi'nin imzalanması", "Doğu Trakya'nın savaş yapılmadan alınması", "Mustafa Kemal'e Gazi unvanı verilmesi"], "D",
 "Gazi unvanı Sakarya zaferinden sonra, 19 Eylül 1921'de verilmiştir.",
 "A, B, C 1922'de Büyük Taarruz'un ardından gerçekleşmiştir.",
 "Cevap D.",
 {"A": "Sonucudur: 9 Eylül 1922.", "B": "Sonucudur: 11 Ekim 1922.", "C": "Sonucudur: Mudanya Ateşkesi ile."},
 kalip="", kok_tipi="olumsuz"))

# 5 · K4 · çubuk · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki grafikte Büyük Taarruz sırasında yaşanan gelişmeler arasında geçen süreler gün olarak gösterilmiştir.\n\n"
 "<b>Grafiğe göre “İlk hedefiniz Akdeniz'dir.” emrinden kaç gün sonra hedefe ulaşılmıştır ve bu durum neyi gösterir?</b>",
 ["8 · Düşmanın takibinin hızla yapıldığını", "4 · Taarruzun uzun sürdüğünü", "14 · Ordunun hareketsiz kaldığını", "2 · Emrin hiç uygulanmadığını"], "A",
 "1 Eylül 1922'de verilen emirden sonra ordu 9 Eylül'de İzmir'e girmiştir.",
 "Çubuklar: taarruz → Başkomutan Meydan Muharebesi 4 gün · muharebe → emir 2 gün · emir → İzmir 8 gün.",
 "8 gün. Cevap A.",
 {"B": "Grafik okuma hatası: 4 gün, taarruzun başlangıcından muharebeye kadardır.", "C": "Toplama hatası: Taarruz başlangıcından İzmir'e kadar geçen süredir.",
  "D": "Grafik okuma hatası: 2 gün, muharebe ile emir arasıdır."},
 kalip="grafikli", beceri="grafik okuma", uzun=True,
 gorsel=cubuk(["Taarruz →\nBaşkomutan\nMeydan Muh.", "Muharebe →\n“İlk hedefiniz\nAkdeniz'dir.”", "Emir →\nİzmir'e giriş"], [4, 2, 8],
              ybas="Gün", baslik="Büyük Taarruz'da gelişmeler arası süre (1922)", ylim=(0, 10)), baz="grafik"))

# 6 · K5 · çok sütunlu · orta
S.append(Q("K5", "orta", "metin",
 "Bir öğrenci, iki savaşla ilgili bilgileri “Savaş · Yer · Mustafa Kemal'in sözü/emri” biçiminde düzenlemektedir.\n\n"
 "<b>Aşağıdakilerden hangisi doğru düzenlenmiştir?</b>",
 ["Büyük Taarruz · Dumlupınar · “Hat savunması yoktur, alan savunması vardır.”", "Sakarya · Kocatepe · “Ordular! İlk hedefiniz Akdeniz'dir.”",
  "Sakarya · Polatlı · “Hat savunması yoktur, alan savunması vardır.”", "Büyük Taarruz · Mudanya · “Ordular! İlk hedefiniz Akdeniz'dir.”"], "C",
 "Sakarya Meydan Muharebesi Polatlı çevresinde yapılmış, alan savunması emri burada verilmiştir.",
 "Üç sütunun üçü de doğru olmalıdır.",
 "Cevap C.",
 {"A": "Söz hatası: Bu söz Sakarya'ya aittir.", "B": "Yer ve söz hatası: Kocatepe ve Akdeniz emri Büyük Taarruz'a aittir.",
  "D": "Yer hatası: Mudanya'da ateşkes imzalanmıştır; emir cephede verilmiştir."},
 kalip="uzun şıklı", beceri="ilişkilendirme", uzun=True, sira_sabit=True))

# 7 · K6 · eşleştirme · orta
S.append(Q("K6", "orta", "şema",
 "Yukarıda solda üç savaş, sağda ise bu savaşların sonrasında yaşanan gelişmeler verilmiştir. Sağdaki gelişmelerden biri açıkta kalacaktır.\n\n"
 "<b>Eşleştirme aşağıdakilerin hangisinde doğru yapılmıştır?</b>",
 ["1-a, 2-b, 3-c", "1-c, 2-b, 3-a", "1-b, 2-c, 3-d", "1-b, 2-c, 3-a"], "D",
 "Sakarya'dan sonra Mareşal-Gazi; Büyük Taarruz'dan sonra Mudanya; Kütahya-Eskişehir'den sonra Sakarya'nın doğusuna çekilme.",
 "1 → b · 2 → c · 3 → a · d (TBMM'nin açılması) açıkta.",
 "1-b, 2-c, 3-a. Cevap D.",
 {"A": "Eşleştirme hatası: Çekilme Sakarya'dan sonra değil öncedir.", "B": "Eşleştirme hatası: Sakarya ile Kütahya-Eskişehir yer değiştirmiştir.",
  "C": "Kronoloji: TBMM 1920'de açılmıştır."},
 kalip="görselli", beceri="neden-sonuç", sira_sabit=True,
 gorsel=eslestir(["Sakarya Meydan Muharebesi", "Büyük Taarruz", "Kütahya-Eskişehir Muharebeleri"],
                 ["Ordu Sakarya'nın doğusuna çekildi.", "Mareşal rütbesi ve Gazi unvanı verildi.", "Mudanya Ateşkesi imzalandı.", "TBMM açıldı."], fs=34), baz="eslestir"))

# 8 · K8 · boşluk · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in Büyük Taarruz'daki rolleri verilmiş, bir rol soru işaretiyle gösterilmiştir.\n\n"
 "<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Orduyu Akdeniz hedefine yöneltti.", "Alan savunmasını uygulattı.", "Tekâlif-i Millîye Emirleri'ni yayımladı.", "Mudanya'da Türk heyetine başkanlık etti."], "A",
 "Büyük Taarruz'da Mustafa Kemal hazırlıkları gizli yürütmüş, taarruzu Kocatepe'den yönetmiş ve 1 Eylül'de orduyu Akdeniz'e yöneltmiştir.",
 "Diğer dallar: gizli hazırlık · Kocatepe'den yönetim.",
 "Cevap A.",
 {"B": "Savaş karışıklığı: Sakarya'ya aittir.", "C": "Savaş karışıklığı: Sakarya öncesine aittir.",
  "D": "Kişi hatası: Heyete İsmet Paşa başkanlık etmiştir."},
 kalip="görselli", beceri="kavram",
 gorsel=dallan("Mustafa Kemal'in Büyük Taarruz'daki rolü", ["Hazırlıkları gizli yürüttü.", "Taarruzu Kocatepe'den yönetti.", "?"], fs=40), baz="dallan"))

# 9 · K9 · D/Y kartlar · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in Sakarya Meydan Muharebesi'ndeki durumu ile ilgili ifadeler verilmiştir.\n\n"
 "<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - D - Y", "D - Y - Y - Y", "Y - Y - D - Y", "D - Y - D - Y"], "D",
 "Başkomutan olarak savaştaydı; ordunun Sakarya'nın doğusuna çekilmesini istedi; yaralanmasına rağmen cepheden ayrılmadı; Cumhurbaşkanlığı 1923'tedir.",
 "I D · II Y · III D · IV Y.",
 "D - Y - D - Y. Cevap D.",
 {"A": "Hatalı değerlendirme: Ordu Sakarya'nın batısına değil doğusuna çekilmiştir.", "B": "Hatalı değerlendirme: Yaralanmasına rağmen cephede kalmıştır.",
  "C": "Hatalı değerlendirme: Başkomutan olarak savaşın başındaydı."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=kartlar(["Savaşta Başkomutan olarak bulundu.", "Ordunun Sakarya'nın batısında kalmasını istedi.",
                 "Attan düşüp yaralanmasına rağmen cepheden ayrılmadı.", "Savaştan sonra Cumhurbaşkanı seçildi."], fs=36), baz="kartlar"))

# 10 · K10 · hata (üç panel) · zor
S.append(Q("K10", "zor", "şema",
 "Bir öğrenci, Mustafa Kemal'in 1921-1922 yıllarındaki rolünü yukarıdaki üç panelle özetlemiştir. Panellerden birinde bir bilgi yanlışı vardır.\n\n"
 "<b>Yanlış bilginin bulunduğu panel ve bu bilginin doğrusu aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["III · Taarruz Kocatepe'den yönetildi.", "I · Ordu Sakarya'nın batısına çekildi.", "II · Savaşta hat savunması uygulandı.", "III · Taarruz Ankara'dan yönetildi."], "A",
 "Büyük Taarruz Kocatepe'den yönetilmiştir; Duatepe Sakarya Meydan Muharebesi'ne ait bir yerdir.",
 "I: Temmuz 1921 çekilme kararı (doğru) · II: Sakarya'da alan savunması (doğru) · III: 'Duatepe'den taarruz' (yanlış).",
 "Cevap A.",
 {"B": "Doğru paneli bozar: Ordu Sakarya'nın doğusuna çekilmiştir.", "C": "Doğru paneli bozar: Alan savunması uygulanmıştır.",
  "D": "Yanlış düzeltme: Taarruz cepheden yönetilmiştir."},
 kalip="görselli", beceri="hata bulma", sira_sabit=True,
 gorsel=panel3(["I · Temmuz 1921", "II · Ağu.-Eyl. 1921", "III · Ağustos 1922"],
               ["Ordunun Sakarya'nın doğusuna çekilmesine karar verdi.", "Sakarya'da alan savunmasını uygulattı.", "Taarruzu Duatepe'den yönetti."], fs=40), baz="panel3"))

# 11 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["3", "6", "7", "8"], "C",
 "Mudanya, Büyük Taarruz'dan sonradır (kök Y); Başkomutan Meydan Muharebesi Dumlupınar'da yapılmıştır (Y); taarruz 26 Ağustos 1922'de başlamıştır (D).",
 "Kök Y → sağ kutu 'İzmir'de yapılmıştır' Y → d kutusu '26 Ağustos 1922' D → 7.",
 "7 numaralı çıkış. Cevap C.",
 {"A": "Hatalı başlangıç: Mudanya'nın taarruzdan önce imzalandığı doğru sanılmış.", "B": "Hatalı değerlendirme: Muharebenin İzmir'de yapıldığı doğru sanılmış.",
  "D": "Hatalı değerlendirme: Taarruzun başlangıç tarihi yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Büyük Taarruz'dan önce Mudanya Ateşkesi imzalanmıştır.",
             ["Ateşkes İzmir'de imzalanmıştır.", "Başkomutan Meydan Muharebesi İzmir'de yapılmıştır."],
             ["Doğu Trakya savaşsız alınmıştır.", "Ateşkesten sonra Sakarya yapılmıştır.",
              "Muharebeyi İsmet Paşa yönetmiştir.", "Taarruz 26 Ağustos 1922'de başlamıştır."]), baz="agac"))

# 12 · K13 · görüş (Meclis) · orta
S.append(Q("K13", "orta", "resim",
 "Yukarıdaki görselde Eylül 1921'de TBMM'de yapılan konuşmalar temsilî olarak canlandırılmıştır.\n\n"
 "<b>İki milletvekilinin görüşleri birlikte değerlendirildiğinde aşağıdaki yargılardan hangisine ulaşılır?</b>",
 ["Sakarya zaferinde hem Mustafa Kemal'in liderliği hem de ordu ve milletin fedakârlığı etkili olmuştur.",
  "Sakarya zaferi yalnızca Mustafa Kemal'in başarısıdır.", "Milletvekilleri zaferin önemini kabul etmemiştir.", "Mustafa Kemal'in görevden alınması istenmiştir."], "A",
 "TBMM, Mustafa Kemal'e Mareşal rütbesi ve Gazi unvanı vermiş; zafer aynı zamanda milletin ortak eseri olarak görülmüştür.",
 "Sol: Başkomutan ödüllendirilmelidir · Sağ: zafer ordunun ve milletin ortak eseridir.",
 "Cevap A.",
 {"B": "Tek yanlı: Sağdaki görüşü yok sayar.", "C": "Görüşlerle çelişir: İkisi de zaferi önemser.", "D": "Görüşlerle çelişir: Ödüllendirme önerilir."},
 kalip="görselli", beceri="görüş değerlendirme", uzun=True,
 gorsel=meclis("Başkomutan ödüllendirilmelidir.", "Zafer, ordunun ve milletin ortak eseridir.", fs=38), baz="ITA835_meclis"))

# 13 · Tip3c · bağlam · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğrenci, yaşadığı şehirde “Gazi Mustafa Kemal Bulvarı” adlı bir cadde görmüştür. Öğrenci, cadde adındaki “Gazi” sözcüğünün nereden geldiğini sınıf arkadaşlarına açıklamak istemektedir.\n\n"
 "<b>Öğrencinin bu açıklama için kullanması gereken bilgi aşağıdakilerden hangisidir?</b>",
 ["TBMM'nin Sakarya zaferinden sonra Mustafa Kemal'e Gazi unvanı vermesi", "TBMM'nin Büyük Taarruz'dan sonra Mustafa Kemal'e Gazi unvanı vermesi",
  "Başkomutanlık Kanunu ile Mustafa Kemal'e Gazi unvanı verilmesi", "Mudanya Ateşkesi'nde Mustafa Kemal'in Gazi olarak anılmaya başlanması"], "A",
 "Gazi unvanı, 19 Eylül 1921'de Sakarya zaferinden sonra TBMM tarafından verilmiştir.",
 "Unvan ile zafer arasındaki bağ doğru kurulmalıdır.",
 "Cevap A.",
 {"B": "Yaygın yanılgı: Unvan Büyük Taarruz'dan önce verilmiştir.", "C": "Kavram hatası: Kanun Başkomutanlık yetkisi verir.",
  "D": "Kronoloji: Unvan 1921'de verilmiştir."},
 kalip="bağlam", beceri="bağlamdan çıkarım", baglam=True, uzun=True))

# 14 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “Mustafa Kemal'in planladığı Büyük Taarruz, düşmana toparlanma fırsatı vermeden kısa sürede sonuca ulaşmıştır.”\n\n"
 "<b>Aşağıdakilerden hangisi bu sonucu destekleyen en güçlü kanıttır?</b>",
 ["Taarruzun başlamasından yalnızca dört gün sonra Başkomutan Meydan Muharebesi'nin kazanılması", "Sakarya'dan sonra Gazi unvanının verilmesi",
  "Başkomutanlık Kanunu'nun çıkarılması", "Kars Antlaşması'nın imzalanması"], "A",
 "26 Ağustos'ta başlayan taarruz, 30 Ağustos'ta düşman ordusunun büyük kısmının yenilmesiyle sonuçlanmıştır.",
 "Sonucun anahtarı 'kısa sürede'dir.",
 "Cevap A.",
 {"B": "İlgisiz: Sakarya'ya aittir.", "C": "İlgisiz: 1921'e aittir.", "D": "İlgisiz: Doğu sınırıyla ilgilidir."},
 kalip="", beceri="kanıt değerlendirme", uzun=True))

# 15 · S2 · analoji · kolay
S.append(Q("S2", "kolay", "metin",
 "Bir orkestrada her müzisyen kendi notasını çalsaydı ortaya bir karmaşa çıkardı. Şef, bütün müzisyenleri tek elden yöneterek uyum sağlar.\n\n"
 "<b>Bu durum, 1921'de yapılan hangi düzenlemeyle en çok benzerlik gösterir?</b>",
 ["Başkomutanlık Kanunu ile yetkilerin Mustafa Kemal'de toplanması", "Mudanya Ateşkesi'nin imzalanması",
  "Kars Antlaşması'nın imzalanması", "Ordunun Sakarya'nın doğusuna çekilmesi"], "A",
 "Başkomutanlık Kanunu, ordunun yönetimi ve ihtiyaçlarının karşılanmasında yetkiyi tek elde toplamıştır.",
 "Şef ↔ Başkomutan · müzisyenler ↔ ordu ve kurumlar · uyum ↔ hızlı ve düzenli yönetim.",
 "Cevap A.",
 {"B": "Benzerlik yok: Savaşın bitişidir.", "C": "Benzerlik yok: Sınır antlaşmasıdır.", "D": "Benzerlik yok: Askerî harekettir."},
 kalip="", beceri="analoji"))

set_yaz(K, 7, S)
