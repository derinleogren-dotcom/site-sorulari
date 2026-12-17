from o835 import *
S = []

# 1 · H1 · harita · zor
S.append(Q("H1", "zor", "şema",
 "Büyük Taarruz'un kazanılmasından sonra İtilaf devletleri ateşkes istemiş, imzalanan ateşkesle bir bölge savaş yapılmadan Türk yönetimine bırakılmıştır.\n\n"
 "<b>Savaş yapılmadan kurtarılan bölge ile ateşkesin imzalandığı yer, haritada sırasıyla hangi numaralarla gösterilmiştir?</b>",
 ["I · II", "III · II", "III · I", "IV · II"], "B",
 "Mudanya Ateşkesi (11 Ekim 1922) ile Doğu Trakya (Edirne çevresi) savaşsız kurtarılmıştır.",
 "I İzmir · II Mudanya · III Edirne · IV Kars.",
 "III · II. Cevap B.",
 {"A": "Yer hatası: İzmir savaşla kurtarılmıştır.", "C": "Yer hatası: Ateşkes İzmir'de değil Mudanya'da imzalanmıştır.",
  "D": "Yer hatası: Kars, 1921'de Kars Antlaşması ile ilgilidir."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita(TR, [("I", S_["İzmir"]), ("II", S_["Mudanya"]), ("III", S_["Edirne"]), ("IV", S_["Kars"])],
               yazilar=[("Karadeniz", (34.5, 42.0), 36), ("Akdeniz", (31.0, 36.15), 36)]), baz="harita:tr"))

# 2 · K1 · öncüllü · kolay
S.append(Q("K1", "kolay", "metin",
 "Sakarya Meydan Muharebesi boyunca Mustafa Kemal cephedeki karargâhında kaldı. Birliklerden gelen haberleri anlık olarak izledi, "
 "durum değiştikçe yeni emirler verdi ve savaşın en zor günlerinde bile cepheden ayrılmadı.\n\n"
 "Bu bilgilere göre,\nI. Mustafa Kemal savaşı bizzat yönetmiştir.\nII. Kararlar cephedeki gelişmelere göre verilmiştir.\n"
 "III. Savaşın yönetimi Ankara'daki Meclise bırakılmıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B",
 "Mustafa Kemal Sakarya'yı Başkomutan olarak cepheden yönetmiştir.",
 "I: 'karargâhında kaldı, cepheden ayrılmadı'. II: 'durum değiştikçe yeni emirler'. III: Metinle çelişir.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: Kararların gelişmelere göre verildiği de açıktır.", "C": "Çelişen yargı: Yönetim cephededir.",
  "D": "Çelişen yargı: III metinle çelişir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · orta
S.append(Q("K2", "orta", "resim",
 "Yukarıdaki görselde iki farklı savunma anlayışı şematik olarak gösterilmiştir. Mustafa Kemal Sakarya'da bu anlayışlardan birini uygulatmıştır.\n\n"
 "<b>Mustafa Kemal'in uygulattığı anlayışın savaşa etkisi aşağıdakilerden hangisidir?</b>",
 ["Bir savunma hattı düşse bile ordu dağılmadan direnişi sürdürmüştür.", "Ordu tek bir hatta toplanarak düşmanı ilk günde durdurmuştur.",
  "Birlikler savaşmadan Ankara'ya çekilmiştir.", "Savunma yerine hemen taarruza geçilmiştir."], "A",
 "Alan (satıh) savunmasında bir hattın düşmesi savaşın kaybı sayılmaz; birlikler yeni noktada direnir.",
 "Panel 2 (alan savunması) Sakarya'da uygulanmıştır.",
 "Cevap A.",
 {"B": "Ters anlayış: Tek hat, hat savunmasıdır.", "C": "Tarihî gerçeğe aykırı: Ordu savaşarak direnmiştir.",
  "D": "Nitelik hatası: Sakarya bir savunma savaşıdır."},
 kalip="görselli", beceri="görsel yorumlama", uzun=True,
 gorsel=hat("1. anlayış", "2. anlayış", fs=36), baz="ITA835_hat"))

# 4 · K3 · olumsuz · zor · uzun
S.append(Q("K3", "zor", "metin",
 "Sakarya zaferi, Mustafa Kemal'in hem ordu hem Meclis hem de yabancı devletler gözündeki konumunu güçlendirmiştir.\n\n"
 "<b>Aşağıdakilerden hangisi bu yargıyı destekleyen gelişmelerden biri değildir?</b>",
 ["TBMM'nin Mustafa Kemal'e Mareşal rütbesi ve Gazi unvanı vermesi", "Fransa'nın Ankara Antlaşması ile TBMM Hükûmeti'ni muhatap alması",
  "Ordunun savunmadan taarruz dönemine geçmeye hazırlanması", "Mustafa Kemal'in Sakarya'dan hemen sonra Başkomutanlık görevinden ayrılması"], "D",
 "Mustafa Kemal Başkomutanlık görevini sürdürmüş, Büyük Taarruz'u da Başkomutan olarak yönetmiştir.",
 "A Meclis · B yabancı devlet · C ordu gözündeki güven artışına örnektir.",
 "Cevap D.",
 {"A": "Destekler: Meclisin takdirini gösterir.", "B": "Destekler: Yabancı devletlerin TBMM'yi tanımasıdır.",
  "C": "Destekler: Ordunun özgüveni artmıştır."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · çizgi grafik · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki grafikte 1921 yılında Yunan ordusunun ön birliklerinin Ankara'ya yaklaşık uzaklığı temsilî olarak gösterilmiştir.\n\n"
 "<b>Grafiğe göre Yunan ordusunun Ankara'ya en çok yaklaştığı dönem ve bu dönemde Mustafa Kemal'in uyguladığı savunma anlayışı aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["Eylül başı · Alan (satıh) savunması", "Temmuz sonu · Hat savunması", "Eylül sonu · Alan (satıh) savunması", "Haziran · Taarruz"], "A",
 "Yunan ordusu Sakarya'da Ankara'ya en çok yaklaşmış; Mustafa Kemal alan savunmasıyla düşmanı durdurmuştur.",
 "En düşük değer: Eylül başı (yaklaşık 60 km). Eylül sonunda uzaklık yeniden artmıştır (Yunan ordusu geri çekilmiştir).",
 "Cevap A.",
 {"B": "Grafik okuma hatası: Temmuz sonunda uzaklık daha fazladır; hat savunması uygulanmamıştır.", "C": "Grafik okuma hatası: Eylül sonunda düşman geri çekilmiştir.",
  "D": "Grafik ve nitelik hatası: Haziran'da uzaklık en fazladır."},
 kalip="grafikli", beceri="grafik okuma", uzun=True,
 gorsel=cizgi(["Haziran", "Temmuz sonu", "Eylül başı", "Eylül sonu"], [("Ankara'ya uzaklık (km)", [330, 230, 60, 230])],
              ybas="km (yaklaşık)", baslik="Yunan ön birliklerinin Ankara'ya uzaklığı (1921, temsilî)", ylim=(0, 380)), baz="grafik"))

# 6 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda Mustafa Kemal'in aldığı görev, unvan ve verdiği bir emir; sağda ise bunların zamanı verilmiştir. Sağdaki seçeneklerden biri açıkta kalacaktır.\n\n"
 "<b>Eşleştirme aşağıdakilerin hangisinde doğru yapılmıştır?</b>",
 ["1-b, 2-a, 3-c", "1-a, 2-b, 3-c", "1-a, 2-c, 3-d", "1-b, 2-c, 3-d"], "B",
 "Başkomutanlık: Sakarya öncesi (5 Ağustos 1921) · Mareşal-Gazi: Sakarya sonrası (19 Eylül 1921) · 'İlk hedefiniz Akdeniz'dir': 1 Eylül 1922.",
 "1 → a · 2 → b · 3 → c · d açıkta.",
 "1-a, 2-b, 3-c. Cevap B.",
 {"A": "Kronoloji: Başkomutanlık Sakarya'dan önce verilmiştir.", "C": "Kronoloji: Unvan 1921'de verilmiştir; emir Mudanya'dan öncedir.",
  "D": "Kronoloji: Üç eşleştirme de hatalıdır."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=eslestir(["Başkomutanlık görevi", "Mareşal rütbesi ve Gazi unvanı", "“İlk hedefiniz Akdeniz'dir.” emri"],
                 ["Sakarya'dan önce (Ağustos 1921)", "Sakarya'dan sonra (Eylül 1921)", "Başkomutan Meydan Muharebesi'nden sonra (Eylül 1922)", "Mudanya Ateşkesi'nden sonra (Ekim 1922)"], fs=32), baz="eslestir"))

# 7 · K7 · sıralama · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki kartlarda Mustafa Kemal'in 1921-1922 yıllarında aldığı kararlar ve kazandığı unvanlar karışık olarak verilmiştir.\n\n"
 "<b>Bunların zaman sırası aşağıdakilerden hangisidir?</b>",
 ["II - IV - I - III", "IV - II - I - III", "II - IV - III - I", "II - I - IV - III"], "A",
 "Çekilme kararı (Temmuz 1921) → Başkomutanlık (5 Ağustos 1921) → Gazi unvanı (19 Eylül 1921) → Kocatepe'den taarruz (26 Ağustos 1922).",
 "II → IV → I → III.",
 "II - IV - I - III. Cevap A.",
 {"B": "Kronoloji: Başkomutanlık, çekilme kararından sonradır.", "C": "Kronoloji: Gazi unvanı taarruzdan öncedir.",
  "D": "Kronoloji: Gazi unvanı, Sakarya'dan ve Başkomutanlıktan sonradır."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=kartlar(["Gazi unvanını aldı.", "Ordunun çekilmesine karar verdi.", "Kocatepe'den taarruzu yönetti.", "Başkomutan oldu."], fs=42), baz="kartlar"))

# 8 · K9 · D/Y notlar · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki not kâğıdında Büyük Taarruz ile ilgili ifadeler verilmiştir.\n\n"
 "<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - D - D", "Y - Y - D - D", "D - Y - D - D", "D - Y - Y - D"], "C",
 "Taarruz 26 Ağustos 1922'de başladı; Başkomutan Meydan Muharebesi Dumlupınar'da yapıldı; ordu 9 Eylül'de İzmir'e girdi; ardından Mudanya Ateşkesi imzalandı.",
 "I D · II Y (Dumlupınar) · III D · IV D.",
 "D - Y - D - D. Cevap C.",
 {"A": "Yer hatası: Başkomutan Meydan Muharebesi Sakarya'da yapılmamıştır.", "B": "Hatalı değerlendirme: Taarruz 26 Ağustos'ta başlamıştır.",
  "D": "Hatalı değerlendirme: İzmir 9 Eylül'de kurtarılmıştır."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=notlar("Büyük Taarruz", ["Taarruz 26 Ağustos 1922'de başladı.", "Başkomutan Meydan Muharebesi Sakarya'da yapıldı.",
                                 "Türk ordusu 9 Eylül'de İzmir'e girdi.", "Taarruzun ardından Mudanya Ateşkesi imzalandı."]), baz="notlar"))

# 9 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "5", "6", "8"], "B",
 "Sakarya bir savunma savaşıdır (kök Y); alan savunması uygulanmıştır (D); savaş 22 gün 22 gece sürmüştür (D).",
 "Kök Y → sağ kutu 'alan savunması' D → c kutusu '22 gün 22 gece' D → 5.",
 "5 numaralı çıkış. Cevap B.",
 {"A": "Hatalı başlangıç: Türk ordusunun Sakarya'da taarruz ettiği doğru sanılmış.", "C": "Hatalı değerlendirme: Savaşın süresi yanlış sanılmış.",
  "D": "Hatalı değerlendirme: Alan savunmasının uygulandığı yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Sakarya'da Türk ordusu taarruz etmiştir.",
             ["Savaş 1922'de yapılmıştır.", "Savaşta alan savunması uygulanmıştır."],
             ["Savaş Kocatepe'den yönetilmiştir.", "Savaştan sonra İzmir kurtarılmıştır.",
              "Savaş 22 gün 22 gece sürmüştür.", "Savaşı İsmet Paşa yönetmiştir."]), baz="agac"))

# 10 · K13 · görüş · kolay
S.append(Q("K13", "kolay", "resim",
 "Yukarıdaki görselde üç öğrencinin Büyük Taarruz'un başarısıyla ilgili görüşleri verilmiştir.\n\n"
 "<b>Hangi öğrencinin görüşü Mustafa Kemal'in rolüne ilişkin değildir?</b>",
 ["Ali", "Emre", "Elif", "Ali ve Elif"], "B",
 "Cephaneyi kağnılarla taşıyan halktır; bu, halkın katkısıdır.",
 "Ali: planı Başkomutan hazırladı · Emre: halk cephane taşıdı · Elif: gizlilik kararı düşmanı şaşırttı.",
 "Emre. Cevap B.",
 {"A": "Rolüdür: Taarruz planı Başkomutanın yönetiminde hazırlanmıştır.", "C": "Rolüdür: Gizlilik Mustafa Kemal'in kararıdır.",
  "D": "Rolüdür: İki görüş de Mustafa Kemal'le ilgilidir."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["ali", "emre", "elif"], ["Taarruz planını Başkomutan hazırladı.", "Halk, cephaneyi kağnılarla cepheye taşıdı.",
                                             "Gizlilik kararı düşmanı şaşırttı."], fs=38), baz="ogrenciler"))

# 11 · Tip3c · bağlam · zor
S.append(Q("Tip3c", "zor", "metin",
 "Ayşe'nin büyük dedesi Sakarya Meydan Muharebesi'nde savaşmıştır. Ailede kuşaktan kuşağa anlatılan hatırasında şöyle der: "
 "“Bize, ‘Bu tepeyi tutamazsanız bir sonrakinde durun ve yeniden savunun.’ dediler. Tepeler birer birer el değiştirdi ama biz hiç dağılmadık.”\n\n"
 "<b>Ayşe bu hatıradan yola çıkarak aşağıdaki çıkarımlardan hangisine ulaşabilir?</b>",
 ["Mustafa Kemal'in alan savunması anlayışı cephedeki askerlere kadar ulaşmış ve uygulanmıştır.", "Savaş tek bir savunma hattında kazanılmıştır.",
  "Askerler komutanlardan bağımsız olarak kendi kararlarını vermiştir.", "Türk ordusu savaşa taarruzla başlamıştır."], "A",
 "Alan (satıh) savunması emri birliklere iletilmiş; bir mevzi düşünce yenisinde savunma sürdürülmüştür.",
 "Anahtar ifadeler: 'bir sonrakinde durun', 'hiç dağılmadık'.",
 "Cevap A.",
 {"B": "Çelişir: Tepeler el değiştirmiştir; tek hat yoktur.", "C": "Çelişir: Askerlere emir verilmiştir ('dediler').",
  "D": "Nitelik hatası: Sakarya savunma savaşıdır."},
 kalip="bağlam", beceri="bağlamdan çıkarım", baglam=True, uzun=True))

# 12 · Tip3d · düzeltme · orta
S.append(Q("Tip3d", "orta", "metin",
 "Bir öğrencinin sunumunda şu cümle yer almaktadır:\n“26 Ağustos 1922 sabahı Mustafa Kemal, Büyük Taarruz'u <u>Duatepe'den</u> bizzat yönetmiştir.”\n\n"
 "<b>Cümlenin tarihsel olarak doğru olması için altı çizili bölüm aşağıdakilerden hangisiyle değiştirilmelidir?</b>",
 ["Kocatepe'den", "Ankara'dan", "Mudanya'dan", "İzmir'den"], "A",
 "Büyük Taarruz Afyon yakınlarındaki Kocatepe'den yönetilmiştir.",
 "Duatepe, Sakarya Meydan Muharebesi'ne ait bir yerdir.",
 "Cevap A.",
 {"B": "Yer hatası: Mustafa Kemal cephededir.", "C": "Yer hatası: Mudanya ateşkesin imzalandığı yerdir.", "D": "Yer hatası: İzmir taarruzun hedefidir."},
 kalip="", beceri="düzeltme"))

# 13 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “Mustafa Kemal, Büyük Taarruz'da düşmanın hazırlıksız yakalanmasını amaçlamıştır.”\n\n"
 "<b>Aşağıdakilerden hangisi bu sonucu destekleyen en güçlü kanıttır?</b>",
 ["Birliklerin geceleri yürüyüp gündüzleri gizlenerek taarruz bölgesine taşınması", "Taarruzun 1922 yılında yapılması",
  "Ordunun İzmir'e girmesi", "Mudanya Ateşkesi'nin imzalanması"], "A",
 "Birlikler düşmana görünmeden yer değiştirmiş; taarruz baskın şeklinde başlamıştır.",
 "Sonucun anahtarı 'hazırlıksız yakalama'dır.",
 "Cevap A.",
 {"B": "İlgisiz: Tarih bilgisidir.", "C": "İlgisiz: Sonuçtur.", "D": "İlgisiz: Savaş sonrasıdır."},
 kalip="", beceri="kanıt değerlendirme"))

# 14 · S1 · belge · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıda Başkomutanlık Kanunu'nun ana hükümlerini sadeleştirerek özetleyen temsilî bir belge verilmiştir.\n\n<b>Bu belgeye göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Meclis, savaş koşullarında yetkilerini geçici olarak devretmiştir.", "Meclis kapatılmıştır.",
  "Yetkiler süresiz olarak verilmiştir.", "Başkomutanlık görevi İsmet Paşa'ya verilmiştir."], "A",
 "Başkomutanlık Kanunu ile Meclisin yetkileri üç ay süreyle Mustafa Kemal'e verilmiştir.",
 "Belgede: 'Meclisin yetkilerini fiilen kullanmak üzere', 'üç ay süreyle'.",
 "Cevap A.",
 {"B": "Belgede yok: Meclis çalışmaya devam etmiştir.", "C": "Belgeyle çelişir: Süre üç aydır.", "D": "Belgeyle çelişir: Görev Mustafa Kemal Paşa'ya verilmiştir."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("resmi", ["Başkomutanlık Kanunu (5 Ağustos 1921) · Özet", "1. Meclisin yetkilerini fiilen kullanmak üzere Başkomutanlık Mustafa Kemal Paşa'ya verilmiştir.\n"
                         "2. Başkomutan, ordunun gücünü artırmak ve yönetmekle yetkilidir.\n3. Bu yetki üç ay süreyle verilmiştir."], fs=34), baz="belge"))

# 15 · S3 · kodlama · orta
S.append(Q("S3", "orta", "şema",
 "Yukarıdaki kartlarda numaralandırılmış ifadeler verilmiştir. Bir öğrenci, yalnızca doğru ifadelerin numaralarını küçükten büyüğe yan yana yazarak bir şifre oluşturacaktır.\n\n"
 "<b>Öğrencinin oluşturacağı şifre aşağıdakilerden hangisidir?</b>",
 ["13", "1345", "34", "134"], "D",
 "1 doğru (22 gün 22 gece) · 2 yanlış (Büyük Taarruz 1922'dedir) · 3 doğru (Kocatepe) · 4 doğru (19 Eylül 1921) · 5 yanlış (İsmet Paşa).",
 "Doğrular: 1, 3, 4.",
 "134. Cevap D.",
 {"A": "Eksik: 4'ün doğru olduğu fark edilmemiş.", "B": "Fazla: Mudanya'da Türk heyetine İsmet Paşa başkanlık etmiştir.",
  "C": "Eksik: 1'in doğru olduğu fark edilmemiş."},
 kalip="görselli", beceri="kodlama", sira_sabit=True,
 gorsel=kartlar(["Sakarya 22 gün 22 gece sürdü.", "Büyük Taarruz 1921'de yapıldı.", "Büyük Taarruz Kocatepe'den yönetildi.",
                 "Gazi unvanı Sakarya'dan sonra verildi.", "Mudanya'da heyeti Mustafa Kemal yönetti."], etiketler=["1", "2", "3", "4", "5"], fs=34), baz="kartlar"))

set_yaz(K, 6, S)
