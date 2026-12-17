from o835 import *
S = []

# 1 · H1 · harita · orta
S.append(Q("H1", "orta", "şema",
 "Bir öğrenci, Mustafa Kemal'in önderliğinde 1921-1922 yıllarında Batı Cephesi'nde yaşanan gelişmeleri şu sırayla not etmiştir:\n"
 "• Ordunun geri çekilmesine karar verildi.\n• Alan (satıh) savunması uygulandı.\n• Taarruz başladı.\n• Şehir kurtarıldı, savaş sona erdi.\n\n"
 "<b>Bu gelişmelerin yaşandığı yerler, yukarıdaki haritada sırasıyla hangi numaralarla gösterilmiştir?</b>",
 ["IV - I - II - III", "I - IV - II - III", "IV - II - I - III", "II - I - IV - III"], "A",
 "Kütahya-Eskişehir sonrası çekilme kararı → Sakarya'da satıh savunması → Kocatepe'den taarruz → İzmir'in kurtuluşu.",
 "IV Eskişehir · I Polatlı (Sakarya) · II Kocatepe · III İzmir.",
 "IV - I - II - III. Cevap A.",
 {"B": "Yer karışıklığı: Çekilme kararı Eskişehir çevresindeki yenilgiden sonra alınmıştır.", "C": "Yer karışıklığı: Satıh savunması Sakarya'da, taarruz Kocatepe'den yapılmıştır.",
  "D": "Yer karışıklığı: Kocatepe taarruzun başladığı yerdir, çekilmenin değil."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=harita((26.0, 37.4, 33.8, 41.0), [("I", S_["Polatlı"]), ("II", S_["Kocatepe"]), ("III", S_["İzmir"]), ("IV", S_["Eskişehir"])],
               noktalar=[S_["Ankara"]], yazilar=[("Ankara", (33.25, 40.15), 30), ("Marmara D.", (28.0, 40.7), 30), ("Ege D.", (26.4, 38.6), 30)]), baz="harita:bati"))

# 2 · K1 · öncüllü · kolay
S.append(Q("K1", "kolay", "metin",
 "Büyük Taarruz başlamadan önceki günlerde Mustafa Kemal'in Ankara'da bir çay daveti vereceği duyuruldu. Oysa Mustafa Kemal gizlice cepheye gitmişti. "
 "Taarruzun yapılacağı gün yalnızca birkaç komutan tarafından biliniyordu.\n\n"
 "Bu bilgilere göre,\nI. Düşmanın yanıltılması amaçlanmıştır.\nII. Taarruzun tarihi TBMM'de açıkça tartışılarak belirlenmiştir.\n"
 "III. Hazırlıklarda gizliliğe önem verilmiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C",
 "Taarruz hazırlıkları gizli tutulmuş, düşman yanıltılarak baskın etkisi sağlanmıştır.",
 "I: Çay daveti haberi düşmanı yanıltır. III: Tarihi yalnız birkaç komutan bilir. II: Metinle çelişir.",
 "I ve III. Cevap C.",
 {"A": "Eksik çıkarım: Gizliliğe önem verildiği de açıktır.", "B": "Çelişen yargı: Tarih gizli tutulmuştur.",
  "D": "Çelişen yargı: II metinle çelişir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde Büyük Taarruz'un başladığı sabah Kocatepe'deki komuta yeri temsilî olarak canlandırılmıştır.\n\n"
 "<b>Görselde yansıtılan durum, Mustafa Kemal'in Büyük Taarruz'daki rolüyle ilgili hangi yargıyı destekler?</b>",
 ["Savaşı cepheden bizzat yönetmiştir.", "Savaşı Ankara'dan telgrafla izlemiştir.",
  "Taarruz kararını savaş bittikten sonra açıklamıştır.", "Ordunun komutasını başka bir devlete bırakmıştır."], "A",
 "Mustafa Kemal, 26 Ağustos 1922'de taarruzu Kocatepe'den bizzat yönetmiştir.",
 "Görsel: Kocatepe, sabah, komuta yeri, dürbünle cephe izleniyor.",
 "Cevap A.",
 {"B": "Görselle çelişir: Komuta yeri cephededir.", "C": "Kronoloji hatası: Taarruz kararı savaştan önce verilmiştir.",
  "D": "Tarihî gerçeğe aykırı: Komuta Türk ordusundadır."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=kocatepe("Kocatepe, 26 Ağustos 1922 sabahı"), baz="ITA835_kocatepe"))

# 4 · K3 · olumsuz · zor · uzun şıklı
S.append(Q("K3", "zor", "metin",
 "Büyük Taarruz kısa sürede kesin bir zaferle sonuçlanmış, bu başarıda Mustafa Kemal'in Başkomutan olarak aldığı kararlar belirleyici olmuştur.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in Büyük Taarruz'un başarılı olmasındaki rollerinden biri değildir?</b>",
 ["Taarruz hazırlıklarını düşmana sezdirmeden gizlilik içinde yürütmesi", "Taarruzu Kocatepe'den bizzat yönetmesi",
  "Yenilen düşmanın toparlanmasını önlemek için orduyu Akdeniz hedefine yöneltmesi", "Savaştan sonra Mudanya'da ateşkes görüşmelerini Türk heyetinin başında bizzat yürütmesi"], "D",
 "Mudanya görüşmelerinde Türk heyetine İsmet Paşa başkanlık etmiştir; ayrıca bu görüşmeler savaşın başarısında bir rol değil, sonucudur.",
 "A, B, C taarruzun hazırlanması ve yürütülmesiyle ilgilidir.",
 "Cevap D.",
 {"A": "Rolüdür: Gizlilik baskın etkisi sağlamıştır.", "B": "Rolüdür: Taarruz cepheden yönetilmiştir.",
  "C": "Rolüdür: 'İlk hedefiniz Akdeniz'dir' emri takibi hızlandırmıştır."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · çubuk grafik · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki grafikte iki savaşın yaklaşık süreleri gösterilmiştir. Büyük Taarruz için taarruzun başlamasından İzmir'in kurtuluşuna kadar geçen süre alınmıştır.\n\n"
 "<b>Grafikteki bilgiler ve savaşların niteliği birlikte değerlendirildiğinde aşağıdaki yargılardan hangisine ulaşılır?</b>",
 ["Sakarya'da uzun bir direnişle düşman durdurulmuş, Büyük Taarruz'da ise kısa sürede kesin sonuç alınmıştır.",
  "Büyük Taarruz, Sakarya'dan daha uzun sürdüğü için daha zor kazanılmıştır.",
  "İki savaş da aynı sürede tamamlanmıştır.", "Sakarya bir saldırı savaşı olduğu için uzun sürmüştür."], "A",
 "Sakarya 22 gün 22 gece süren bir savunma savaşıdır; Büyük Taarruz yaklaşık iki haftada İzmir'e ulaşan bir saldırı savaşıdır.",
 "Grafik: Sakarya 22 gün · Büyük Taarruz 14 gün.",
 "Cevap A.",
 {"B": "Grafik okuma hatası: Büyük Taarruz daha kısa sürmüştür.", "C": "Grafik okuma hatası: Süreler farklıdır.",
  "D": "Nitelik hatası: Sakarya bir savunma savaşıdır."},
 kalip="grafikli", beceri="grafik okuma", uzun=True,
 gorsel=cubuk(["Sakarya Meydan\nMuharebesi", "Büyük Taarruz\n(İzmir'e kadar)"], [22, 14], ybas="Gün", baslik="Savaşların yaklaşık süreleri", ylim=(0, 26)), baz="grafik"))

# 6 · K6 · eşleştirme · orta
S.append(Q("K6", "orta", "şema",
 "Yukarıda solda Mustafa Kemal'in Sakarya ve Büyük Taarruz sürecinde aldığı bazı kararlar, sağda ise bu kararların amaçları verilmiştir.\n\n"
 "<b>Kararlar ile amaçlar aşağıdakilerin hangisinde doğru eşleştirilmiştir?</b>",
 ["1-b, 2-c, 3-a", "1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-c, 2-b, 3-a"], "A",
 "Çekilme zaman kazandırır ve düşmanı yıpratır; Başkomutanlık yetkisi orduyu hızla toparlar; gizlilik düşmanı habersiz yakalar.",
 "1 Sakarya'nın doğusuna çekilme → b · 2 Başkomutanlık yetkisi istemesi → c · 3 Hazırlıkları gizli tutma → a.",
 "1-b, 2-c, 3-a. Cevap A.",
 {"B": "Eşleştirme hatası: Çekilme baskın etkisi için yapılmamıştır.", "C": "Eşleştirme hatası: Gizlilik orduyu toparlamak için değil, düşmanı yanıltmak içindir.",
  "D": "Eşleştirme hatası: Çekilme orduyu toparlama yetkisiyle karıştırılmıştır."},
 kalip="görselli", beceri="ilişkilendirme", sira_sabit=True,
 gorsel=eslestir(["Ordunun Sakarya'nın doğusuna çekilmesi", "Meclisten Başkomutanlık yetkisi alması", "Taarruz hazırlıklarını gizli tutması"],
                 ["Düşmanı habersiz yakalamak", "Zaman kazanmak, düşmanı yıpratmak", "Orduyu hızla toparlamak"], fs=34), baz="eslestir"))

# 7 · K8 · kavram boşluk · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki kavram haritasında Büyük Taarruz'un sonuçlarından bazıları verilmiş, bir sonuç soru işaretiyle gösterilmiştir.\n\n"
 "<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Yunan ordusu Anadolu'dan çıkarıldı.", "Kars Antlaşması imzalandı.", "Mustafa Kemal'e Gazi unvanı verildi.", "TBMM açıldı."], "A",
 "Büyük Taarruz ile Yunan ordusu Anadolu'dan çıkarılmış, ardından Mudanya Ateşkesi imzalanmıştır.",
 "Kavram haritası: İzmir'in kurtuluşu · Mudanya Ateşkesi · ?",
 "Cevap A.",
 {"B": "Kronoloji: Kars Antlaşması Sakarya'nın sonucudur (1921).", "C": "Kronoloji: Gazi unvanı Sakarya'dan sonra verilmiştir.",
  "D": "Kronoloji: TBMM 1920'de açılmıştır."},
 kalip="görselli", beceri="neden-sonuç",
 gorsel=kavram("Büyük Taarruz", ["İzmir'in kurtuluşu", "Mudanya Ateşkesi", "?"], fs=44), baz="kavram"))

# 8 · K9 · D/Y kartlar · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki kartlarda Başkomutanlık Kanunu ile ilgili ifadeler verilmiştir.\n\n"
 "<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - Y - D - Y", "D - D - D - Y", "Y - Y - D - Y", "D - Y - Y - D"], "A",
 "Kanun 5 Ağustos 1921'de çıkarıldı; yetki üç ay süreyle verildi; Tekâlif-i Millîye Emirleri bu yetkiye dayanır; kanun Sakarya'dan önce çıkarıldı.",
 "I D · II Y (süreli) · III D · IV Y (Sakarya'dan önce).",
 "D - Y - D - Y. Cevap A.",
 {"B": "Hatalı değerlendirme: Yetki süresiz verilmemiştir.", "C": "Hatalı değerlendirme: Kanun 5 Ağustos 1921'de çıkarılmıştır.",
  "D": "Hatalı değerlendirme: Kanun Büyük Taarruz'dan çok önce çıkarılmıştır."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=kartlar(["Kanun 5 Ağustos 1921'de çıkarıldı.", "Meclis yetkilerini süresiz olarak devretti.",
                 "Tekâlif-i Millîye Emirleri bu yetkiyle yayımlandı.", "Kanun Büyük Taarruz'dan sonra çıkarıldı."], fs=38), baz="kartlar"))

# 9 · K10 · hata (Venn) · zor
S.append(Q("K10", "zor", "şema",
 "Bir öğrenci Sakarya Meydan Muharebesi ile Büyük Taarruz'u karşılaştırmak için yukarıdaki şemayı hazırlamıştır. "
 "Her savaşa özgü bilgileri kendi alanına, iki savaşta ortak olanları ise kesişim alanına yazmıştır.\n\n"
 "<b>Öğrencinin şemada yanlış alana yazdığı bilgi aşağıdakilerden hangisidir?</b>",
 ["Yunan ordusu Anadolu'dan çıkarıldı.", "Alan (satıh) savunması uygulandı.", "Mustafa Kemal cepheden yönetti.", "Taarruz Kocatepe'den başladı."], "A",
 "Yunan ordusu Anadolu'dan Büyük Taarruz ile çıkarılmıştır; bu bilgi Sakarya alanına değil Büyük Taarruz alanına yazılmalıdır.",
 "Sakarya alanı: satıh savunması, Yunan ordusu Anadolu'dan çıkarıldı (yanlış) · Ortak: cepheden yönetim · Büyük Taarruz: Kocatepe.",
 "Cevap A.",
 {"B": "Doğru yerde: Satıh savunması Sakarya'ya özgüdür.", "C": "Doğru yerde: İki savaşı da Mustafa Kemal cepheden yönetmiştir.",
  "D": "Doğru yerde: Kocatepe Büyük Taarruz'a özgüdür."},
 kalip="görselli", beceri="hata bulma",
 gorsel=venn("Sakarya", "Büyük Taarruz", "Alan (satıh) savunması uygulandı.\n\nYunan ordusu Anadolu'dan çıkarıldı.",
             "Mustafa Kemal cepheden yönetti.", "Taarruz Kocatepe'den başladı.", fs=32), baz="venn"))

# 10 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "3", "4", "7"], "C",
 "Büyük Taarruz Kocatepe'den yönetilmiştir (D); taarruz 1922'de başlamıştır (Y); Kars Antlaşması Sakarya'dan sonra, 1921'de imzalanmıştır (Y).",
 "Kök D → sol kutu '1921'de başlamıştır' Y → b kutusu 'Kars Antlaşması' Y → 4.",
 "4 numaralı çıkış. Cevap C.",
 {"A": "Hatalı değerlendirme: Taarruzun 1921'de başladığı doğru sanılmış.", "B": "Hatalı değerlendirme: Kars Antlaşması'nın Büyük Taarruz'dan sonra imzalandığı doğru sanılmış.",
  "D": "Hatalı başlangıç: Kök yargı yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Büyük Taarruz Kocatepe'den yönetilmiştir.",
             ["Taarruz 1921 yılında başlamıştır.", "Hazırlıklar gizli yürütülmüştür."],
             ["İzmir 9 Eylül'de kurtarılmıştır.", "Taarruzdan sonra Kars Antlaşması imzalanmıştır.",
              "Ordu Akdeniz'e yöneltilmiştir.", "Taarruz Sakarya'dan önce yapılmıştır."]), baz="agac"))

# 11 · K13 · görüş · orta
S.append(Q("K13", "orta", "resim",
 "Yukarıdaki görselde üç öğrencinin Sakarya Meydan Muharebesi ile ilgili görüşleri verilmiştir.\n\n"
 "<b>Hangi öğrencinin görüşü, aşırı genelleme içerdiği için tarihsel olarak savunulamaz?</b>",
 ["Zeynep", "Can", "Defne", "Can ve Defne"], "A",
 "Sakarya zaferinde Mustafa Kemal'in yönetimi belirleyici olmuş; ancak ordunun fedakârlığı ve halkın Tekâlif-i Millîye ile desteği de zaferi sağlamıştır.",
 "Can: çekilme zaman kazandırdı (geçerli) · Zeynep: 'ordunun ve halkın hiçbir payı yoktur' (aşırı genelleme) · Defne: satıh savunması dağılmayı önledi (geçerli).",
 "Zeynep. Cevap A.",
 {"B": "Geçerli görüş: Çekilme zaman kazandırmıştır.", "C": "Geçerli görüş: Satıh savunması ordunun dağılmasını önlemiştir.",
  "D": "Geçerli görüşler: İkisi de kanıta dayanır."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["can", "zeynep", "defne"], ["Sakarya'nın doğusuna çekilme kararı orduya zaman kazandırdı.",
                                                 "Zaferde ordunun ve halkın hiçbir payı yoktur.",
                                                 "Alan savunması ordunun dağılmasını önledi."], fs=34), baz="ogrenciler"))

# 12 · Tip3c · bağlam · zor
S.append(Q("Tip3c", "zor", "metin",
 "Okulun tarih kulübü, 30 Ağustos Zafer Bayramı için bir pano hazırlayacaktır. Kulüp, panonun başlığının yalnızca Mustafa Kemal'in Büyük Taarruz'daki rolünü yansıtmasını istemektedir.\n\n"
 "<b>Buna göre kulübün seçmesi gereken başlık aşağıdakilerden hangisidir?</b>",
 ["“Kocatepe'den Akdeniz'e: Başkomutanın gizli planı ve kesin zafer”", "“Hat değil alan savunması: 22 gün 22 gece süren direniş”",
  "“Ordunun ihtiyaçları halktan: Tekâlif-i Millîye Emirleri”", "“Masada kazanılan zafer: Mudanya'da Türk heyeti”"], "A",
 "Büyük Taarruz'da Mustafa Kemal hazırlıkları gizli yürütmüş, taarruzu Kocatepe'den yönetmiş ve orduyu Akdeniz'e yöneltmiştir.",
 "Başlık; savaş (Büyük Taarruz) ve kişi (Mustafa Kemal'in rolü) ölçütlerini birlikte karşılamalıdır.",
 "Cevap A.",
 {"B": "Savaş ölçütüne aykırı: Sakarya'yı anlatır.", "C": "Ölçüte aykırı: Sakarya öncesi cephe gerisi hazırlığıdır.",
  "D": "Kişi ölçütüne aykırı: Mudanya'daki heyete İsmet Paşa başkanlık etmiştir."},
 kalip="bağlam", beceri="ölçüte göre seçme", baglam=True, uzun=True))

# 13 · Tip3d · düzeltme · orta
S.append(Q("Tip3d", "orta", "metin",
 "Bir öğrencinin defterine yazdığı cümle şöyledir:\n“Kütahya-Eskişehir Muharebeleri'nden sonra Mustafa Kemal, ordunun <u>Eskişehir'de kalarak son askerine kadar savaşmasını</u> istemiştir.”\n\n"
 "<b>Cümlenin tarihsel olarak doğru olması için altı çizili bölüm aşağıdakilerden hangisiyle değiştirilmelidir?</b>",
 ["Sakarya Nehri'nin doğusuna çekilmesini", "hemen İzmir'e doğru taarruz etmesini", "Trakya'ya geçerek orada toplanmasını", "silahlarını bırakarak ateşkes istemesini"], "A",
 "Mustafa Kemal, ordunun dağılmasını önlemek ve zaman kazanmak için Sakarya'nın doğusuna çekilmesini istemiştir.",
 "Çekilme kararı → Sakarya'da savunma için zaman ve uygun arazi.",
 "Cevap A.",
 {"B": "Kronoloji: Taarruz 1922'de yapılmıştır.", "C": "Yer hatası: Ordu Ankara yönüne çekilmiştir.", "D": "Tarihî gerçeğe aykırı: Ateşkes istenmemiştir."},
 kalip="", beceri="düzeltme"))

# 14 · S1 · gazete · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıda temsilî bir gazetenin ilk sayfası verilmiştir.\n\n<b>Gazetedeki haberlere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Haberler Büyük Taarruz sürerken yazılmıştır.", "Haberler Sakarya Meydan Muharebesi'nin başladığı gün yazılmıştır.",
  "Mustafa Kemal taarruzu Ankara'dan yönetmektedir.", "Türk ordusu savunma savaşı yapmaktadır."], "A",
 "Başkomutan Meydan Muharebesi 30 Ağustos'ta kazanılmış, ordu ardından İzmir'e doğru ilerlemiştir.",
 "Manşet: 'Başkomutan cephede' · 'Dumlupınar'da düşman çevrildi' · 'İzmir yolunda'.",
 "Cevap A.",
 {"B": "Kronoloji: Dumlupınar ve İzmir 1922'ye aittir.", "C": "Belgeyle çelişir: 'Başkomutan cephede'.", "D": "Nitelik hatası: Haberler bir taarruzu anlatır."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=gazete(["BAŞKOMUTAN CEPHEDE!", "Dumlupınar'da düşman ordusu çevrildi.", "Ordumuz İzmir yolunda ilerliyor."], parca_adi="kagni", fs=36), baz="gazete"))

# 15 · S3 · kodlama · orta
S.append(Q("S3", "orta", "şema",
 "Yukarıdaki tabloda her ifade doğruysa “D” sütunundaki, yanlışsa “Y” sütunundaki harf seçilecektir. Seçilen harfler yukarıdan aşağıya sırayla yan yana yazılacaktır.\n\n"
 "<b>Bütün ifadeleri doğru değerlendiren bir öğrencinin elde edeceği kelime aşağıdakilerden hangisidir?</b>",
 ["GAZİ", "GEZİ", "KAZİ", "GAZU"], "A",
 "Sakarya 1921'de yapıldı (D→G); Büyük Taarruz Kocatepe'den yönetildi, Ankara'dan değil (Y→A); Başkomutanlık Kanunu süreliydi (D→Z); İzmir 9 Eylül 1922'de kurtarıldı (D→İ).",
 "G - A - Z - İ.",
 "GAZİ. Cevap A.",
 {"B": "2. ifade hatası: Taarruzun Ankara'dan yönetildiği doğru sanılmış.", "C": "1. ifade hatası: Sakarya'nın 1921'de yapıldığı yanlış sanılmış.",
  "D": "4. ifade hatası: İzmir'in kurtuluş tarihi yanlış sanılmış."},
 kalip="görselli", beceri="kodlama", sira_sabit=True,
 gorsel=tablo(["İfade", "D", "Y"], [["Sakarya Meydan Muharebesi 1921'de yapılmıştır.", "G", "K"],
                                    ["Büyük Taarruz Ankara'dan yönetilmiştir.", "E", "A"],
                                    ["Başkomutanlık Kanunu süreli çıkarılmıştır.", "Z", "S"],
                                    ["İzmir 9 Eylül 1922'de kurtarılmıştır.", "İ", "U"]], fs=42), baz="tablo"))

set_yaz(K, 4, S)
