from o835 import *
S = []

# 1 · H1 · harita · orta
S.append(Q("H1", "orta", "şema",
 "Kütahya-Eskişehir Savaşları'ndan sonra Mustafa Kemal, Türk ordusunun Sakarya Nehri'nin doğusuna çekilmesine karar verdi. Yukarıdaki haritada Yunan ordusunun ilerleyişi kesikli okla gösterilmiştir.\n\n"
 "<b>Haritaya göre Türk ordusunun savunma yaptığı bölge ile bu savunmayla korunmak istenen TBMM merkezi aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["Savunma bölgesi: II · TBMM merkezi: III", "Savunma bölgesi: III · TBMM merkezi: I", "Savunma bölgesi: I · TBMM merkezi: III", "Savunma bölgesi: I · TBMM merkezi: II"], "C",
 "Türk ordusu Sakarya Nehri'nin doğusunda, Polatlı çevresinde savunma yaptı; TBMM Ankara'daydı.",
 "I Polatlı (nehrin doğusu) · II Eskişehir (Yunan ordusunun çıkış yeri) · III Ankara.",
 "Savunma I, TBMM III. Cevap C.",
 {"A": "Yer hatası: Eskişehir Yunan ordusunun elindeydi.", "B": "Yer karışıklığı: Ankara ile savunma bölgesi yer değiştirmiş.",
  "D": "Yer hatası: TBMM Eskişehir'de değil Ankara'daydı."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=sakarya_haritasi([("I", S_["Polatlı"]), ("II", S_["Eskişehir"]), ("III", S_["Ankara"])], oklar=[([S_["Eskişehir"], (31.3, 39.55), (31.85, 39.42)], YUN, True)],
                         yazilar=[("Tuz Gölü", (33.4, 38.8), 30)]), baz="harita:sakarya"))

# 2 · K1 · öncüllü · zor
S.append(Q("K1", "zor", "metin",
 "Kütahya-Eskişehir yenilgisinden sonra Mustafa Kemal, ordunun Sakarya Nehri'nin doğusuna kadar çekilmesini emretti. Bu karar bazı milletvekillerince eleştirildi. "
 "Mustafa Kemal ise geri çekilmenin ordunun yeniden toparlanmasına zaman kazandıracağını, Yunan ordusunun da ikmal hatlarından uzaklaşacağını belirtti.\n\n"
 "Bu bilgilere göre,\nI. Mustafa Kemal askerî kararlarını uzun vadeli hesaplara dayandırmıştır.\nII. Mustafa Kemal'in kararları TBMM'de tartışılabilmiştir.\n"
 "III. Geri çekilme kararıyla savaş kesin olarak kazanılmıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B",
 "Geri çekilme bir yenilgi değil, zaman ve mekân kazanmaya yönelik stratejik bir karardı; karar Mecliste eleştirilmişti.",
 "I: zaman kazanma, ikmal hatlarının uzaması. II: milletvekillerinin eleştirisi. III: Metinde savaşın sonucu yoktur.",
 "I ve II. Cevap B.",
 {"A": "Eksik çıkarım: Kararın Mecliste eleştirilmesi II'yi destekler.", "C": "Desteklenmeyen yargı: Geri çekilme tek başına savaşı kazandırmamıştır.",
  "D": "Desteklenmeyen yargı: III çıkarılamaz; I seçilmemiştir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · sahne · kolay
S.append(Q("K2", "kolay", "resim",
 "Yukarıdaki görselde 26 Ağustos 1922 sabahı, bir tepede topçu ateşiyle başlayan bir saldırının ilk anları temsilî olarak canlandırılmıştır. "
 "Mustafa Kemal bu saldırıyı Afyon yakınlarındaki bu tepeden yönetmiştir.\n\n<b>Görselde canlandırılan askerî harekât aşağıdakilerden hangisidir?</b>",
 ["Büyük Taarruz", "Sakarya Meydan Muharebesi", "I. İnönü Savaşı", "Kütahya-Eskişehir Savaşları"], "A",
 "Büyük Taarruz 26 Ağustos 1922'de Kocatepe'den başlamıştır.",
 "Görsel: şafak, tepede topçu ve askerler · tarih 26 Ağustos 1922.",
 "Cevap A.",
 {"B": "Kronoloji: Sakarya 1921'de yapılmış bir savunma savaşıdır.", "C": "Kronoloji: I. İnönü Ocak 1921'dedir.",
  "D": "Kronoloji: Kütahya-Eskişehir Temmuz 1921'dedir."},
 kalip="görselli", beceri="görsel yorumlama",
 gorsel=kocatepe("26 Ağustos 1922"), baz="ITA835_kocatepe"))

# 4 · K3 · olumsuz · zor · uzun şıklı
S.append(Q("K3", "zor", "metin",
 "Sakarya Meydan Muharebesi'nde Mustafa Kemal savaşı cepheden bizzat yönetmiş; ordunun kararlılığını artıran emirler vermiştir.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in Sakarya Meydan Muharebesi'nin kazanılmasındaki rolüne örnek gösterilemez?</b>",
 ["Savaştan önce ordunun Sakarya'nın doğusuna çekilmesine karar vermesi", "Tek bir hattı değil, bütün vatan toprağını savunma anlayışını benimsetmesi",
  "Başkomutan olarak savaşı cepheden yönetmesi", "Savaştan sonra Mudanya Ateşkes Antlaşması'nı Yunanistan ile bizzat imzalaması"], "D",
 "Mudanya Ateşkesi Ekim 1922'de, Büyük Taarruz'dan sonra imzalanmıştır; Sakarya ile ilgili değildir.",
 "A, B, C Sakarya'daki rolüdür. D hem kronolojik hem içerik olarak yanlıştır.",
 "D. Cevap D.",
 {"A": "Örnek: Çekilme kararı ordunun toparlanmasını sağlamıştır.", "B": "Örnek: Satıh savunması anlayışı Sakarya'da uygulanmıştır.",
  "C": "Örnek: Mustafa Kemal savaşı cepheden yönetmiştir."},
 kalip="uzun şıklı", kok_tipi="olumsuz", uzun=True))

# 5 · K4 · gantt · orta
S.append(Q("K4", "orta", "grafik",
 "Yukarıdaki zaman çubuklarında 1921 yılındaki bazı gelişmeler gösterilmiştir.\n\n"
 "<b>Grafiğe göre Başkomutanlık Kanunu'nun kabulünden Sakarya Meydan Muharebesi'nin sona ermesine kadar yaklaşık kaç gün geçmiştir?</b>",
 ["18", "22", "39", "53"], "C",
 "Başkomutanlık Kanunu 5 Ağustos, Sakarya'nın bitişi 13 Eylül 1921'dir.",
 "5 Ağustos → 31 Ağustos: 26 gün + 13 gün = 39 gün.",
 "39 gün. Cevap C.",
 {"A": "Yanlış aralık: Kanun ile Sakarya'nın başlangıcı arası alınmış.", "B": "Yanlış aralık: Sakarya'nın süresi alınmış.",
  "D": "Yanlış aralık: Sakarya'nın sonundan üç aylık yetkinin bitişine kadar olan süre alınmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=gantt(["Başkomutanlık\nKanunu (5 Ağu)", "Tekâlif-i Millîye\n(7-8 Ağu)", "Sakarya\n(23 Ağu-13 Eyl)"],
              [(yil(8, 5), yil(8, 6.5)), (yil(8, 7), yil(8, 9)), (yil(8, 23), yil(9, 13))],
              [(yil(8, 1), "1 Ağu"), (yil(8, 15), "15 Ağu"), (yil(9, 1), "1 Eyl"), (yil(9, 15), "15 Eyl")], baslik="Ağustos-Eylül 1921"), baz="grafik"))

# 6 · K5 · çok sütunlu · orta
S.append(Q("K5", "orta", "metin",
 "Sakarya Meydan Muharebesi ile Büyük Taarruz, Türk ordusunun farklı nitelikteki iki büyük savaşıdır.\n\n"
 "<b>Aşağıdakilerin hangisinde iki savaşın niteliği doğru olarak verilmiştir?</b>",
 ["Sakarya: Deniz savaşı · Büyük Taarruz: Savunma savaşı", "Sakarya: Saldırı savaşı · Büyük Taarruz: Savunma savaşı",
  "Sakarya: Saldırı savaşı · Büyük Taarruz: Deniz savaşı", "Sakarya: Savunma savaşı · Büyük Taarruz: Saldırı (taarruz) savaşı"], "D",
 "Sakarya'da Türk ordusu Yunan saldırısını durdurmuş; Büyük Taarruz'da ise Türk ordusu saldırıya geçmiştir.",
 "Sakarya → son savunma savaşı · Büyük Taarruz → kesin sonuçlu saldırı.",
 "Cevap D.",
 {"B": "Ters eşleştirme: Nitelikler yer değiştirmiş.", "A": "Bilgi hatası: Sakarya bir kara savaşıdır; Büyük Taarruz saldırıdır.",
  "C": "Bilgi hatası: İki savaş da kara savaşıdır; Sakarya savunmadır."},
 kalip="", beceri="karşılaştırma", sira_sabit=True, uzun=True))

# 7 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda bazı tarihler, sağda gelişmeler verilmiştir. Sağdaki gelişmelerden biri açıkta kalacaktır.\n\n<b>Tarihler ile gelişmeler nasıl eşleştirilmelidir?</b>",
 ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-d, 2-b, 3-c"], "A",
 "Sakarya 23 Ağustos 1921'de başladı; Büyük Taarruz 26 Ağustos 1922'de başladı; İzmir 9 Eylül 1922'de kurtarıldı.",
 "1 → a · 2 → b · 3 → c · d (TBMM'nin açılışı, 1920) açıkta.",
 "Cevap A.",
 {"B": "Kayma: Sakarya ile Büyük Taarruz'un tarihleri yer değiştirmiş.", "C": "Kayma: Büyük Taarruz ile İzmir'in kurtuluşu yer değiştirmiş.",
  "D": "Kronoloji: TBMM 23 Nisan 1920'de açılmıştır."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["23 Ağustos 1921", "26 Ağustos 1922", "9 Eylül 1922"],
                 ["Sakarya Meydan Muharebesi başladı.", "Büyük Taarruz başladı.", "İzmir kurtarıldı.", "TBMM açıldı."]), baz="eslestir"))

# 8 · K7 · sıralama · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki kartlarda Millî Mücadele'nin askerî gelişmeleri karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin kronolojik sıralanışı aşağıdakilerden hangisidir?</b>",
 ["III - I - IV - II", "I - III - IV - II", "III - I - II - IV", "III - IV - I - II"], "A",
 "Kütahya-Eskişehir (Temmuz 1921) → Sakarya (Ağustos-Eylül 1921) → Büyük Taarruz (Ağustos 1922) → İzmir'in kurtuluşu (9 Eylül 1922).",
 "III → I → IV → II.",
 "Cevap A.",
 {"B": "Kronoloji: Kütahya-Eskişehir Sakarya'dan önce yapılmıştır.", "C": "Kronoloji: İzmir Büyük Taarruz'un sonunda kurtarılmıştır.",
  "D": "Kronoloji: Büyük Taarruz Sakarya'dan bir yıl sonradır."},
 kalip="görselli", beceri="kronoloji", sira_sabit=True,
 gorsel=kartlar(["Sakarya Meydan Muharebesi", "İzmir'in kurtuluşu", "Kütahya-Eskişehir Savaşları", "Büyük Taarruz"], fs=42), baz="kartlar"))

# 9 · K8 · kavram boşluk · orta
S.append(Q("K8", "orta", "şema",
 "Yukarıdaki kavram haritasında Sakarya Meydan Muharebesi'nin sonuçları verilmiş, biri soru işaretiyle boş bırakılmıştır.\n\n"
 "<b>Soru işaretli yere aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Mustafa Kemal'e Mareşal rütbesi ve Gazi unvanı verildi.", "Saltanat kaldırıldı.", "Cumhuriyet ilan edildi.", "Lozan Barış Antlaşması imzalandı."], "A",
 "Sakarya zaferinden sonra TBMM Mustafa Kemal'e Mareşal rütbesi ve Gazi unvanı vermiştir (19 Eylül 1921).",
 "Diğer dallar: Kars Antlaşması, Ankara Antlaşması, Türk ordusunun savunmadan taarruza geçmesi.",
 "Cevap A.",
 {"B": "Kronoloji: Saltanat Kasım 1922'de kaldırılmıştır.", "C": "Kronoloji: Cumhuriyet 1923'te ilan edilmiştir.",
  "D": "Kronoloji: Lozan 1923'te imzalanmıştır."},
 kalip="görselli", beceri="kavram",
 gorsel=kavram("Sakarya zaferi", ["Kars Antlaşması", "?", "Ankara Antlaşması", "Taarruz dönemi"], fs=44), baz="kavram"))

# 10 · K9 · D/Y notlar · kolay
S.append(Q("K9", "kolay", "şema",
 "Yukarıdaki not kâğıdında Sakarya Meydan Muharebesi ile ilgili ifadeler verilmiştir.\n\n"
 "<b>İfadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - Y - D", "D - D - D - D", "D - Y - Y - D", "Y - D - Y - D"], "A",
 "Sakarya 22 gün 22 gece sürdü; Mustafa Kemal savaşı Başkomutan olarak yönetti; Türk ordusu savunma yaptı; savaştan sonra Gazi unvanı verildi.",
 "I D · II D · III Y (Türk ordusu savunma yaptı) · IV D.",
 "D - D - Y - D. Cevap A.",
 {"B": "Hatalı değerlendirme: Sakarya'da Türk ordusu saldırıya geçmemiş, savunma yapmıştır.", "C": "Hatalı değerlendirme: Mustafa Kemal savaşı yönetmiştir.",
  "D": "Hatalı değerlendirme: Savaşın süresi doğrudur."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=notlar("Sakarya Meydan Muharebesi", ["22 gün 22 gece sürdü.", "Mustafa Kemal savaşı Başkomutan olarak yönetti.",
                                             "Türk ordusu bu savaşta saldırıya geçerek İzmir'e ulaştı.", "Savaştan sonra Mustafa Kemal'e Gazi unvanı verildi."]), baz="notlar"))

# 11 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "2", "4", "6"], "B",
 "Büyük Taarruz 26 Ağustos 1922'de başladı; Mustafa Kemal taarruzu Kocatepe'den yönetti; savaş Sakarya'da bitmedi, İzmir'e kadar sürdü.",
 "Kök D → sol kutu 'Kocatepe'den yönetti' D → a kutusu 'taarruz Sakarya'da sona erdi' Y → 2.",
 "2 numaralı çıkış. Cevap B.",
 {"A": "Hatalı değerlendirme: Taarruzun Sakarya'da sona erdiği doğru sanılmış.",
  "C": "Hatalı değerlendirme: Taarruzun Kocatepe'den yönetildiği yanlış sanılmış.",
  "D": "Hatalı başlangıç: Taarruzun 1922'de başladığı yanlış sanılmış."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Büyük Taarruz 26 Ağustos 1922'de başlamıştır.",
             ["Mustafa Kemal taarruzu Kocatepe'den yönetmiştir.", "Taarruz 1921'de başlamıştır."],
             ["Taarruz Sakarya'da sona ermiştir.", "Taarruzu İsmet Paşa başlatmıştır.",
              "İzmir kurtarılmıştır.", "Ordu yenilmiştir."]), baz="agac"))

# 12 · K13 · görüş · kolay
S.append(Q("K13", "kolay", "şema",
 "Yukarıdaki balonlarda üç öğrencinin Mustafa Kemal'in Sakarya Meydan Muharebesi'ndeki rolüyle ilgili görüşleri verilmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Elif ve Zeynep", "Yalnız Elif", "Can ve Zeynep", "Elif, Can ve Zeynep"], "A",
 "Mustafa Kemal savaşı cepheden yönetmiş, satıh savunması anlayışını uygulatmıştır. Savaş sırasında Ankara'dan ayrılmadığı söylenemez.",
 "Elif (D) · Can (Y) · Zeynep (D).",
 "Elif ve Zeynep. Cevap A.",
 {"B": "Eksik değerlendirme: Zeynep'in görüşü de doğrudur.", "C": "Hatalı değerlendirme: Can'ın görüşü yanlıştır.",
  "D": "Hatalı değerlendirme: Mustafa Kemal savaşı cepheden yönetmiştir."},
 kalip="görselli", beceri="görüş değerlendirme", sira_sabit=True,
 gorsel=ogrenciler(["elif", "can", "zeynep"], ["Mustafa Kemal savaşı cepheden yönetti.",
                                               "Mustafa Kemal savaş boyunca Ankara'dan hiç çıkmadı.", "Bütün vatanı savunma anlayışını uygulattı."], fs=34), baz="ogrenciler"))

# 13 · Tip3c · bağlam/ek bilgi · zor
S.append(Q("Tip3c", "zor", "metin",
 "Bir öğrenci şu yorumu yapmıştır: “Sakarya Meydan Muharebesi, Türk ordusunun uzun süredir devam eden geri çekilmesine son vermiştir.”\n\n"
 "<b>Öğrencinin bu yoruma ulaşabilmesi için aşağıdakilerden hangisini de bilmesi gerekir?</b>",
 ["Sakarya'dan sonra Türk ordusunun bir daha geri çekilmeyip bir yıl sonra taarruza geçtiğini", "Sakarya'nın 22 gün sürdüğünü",
  "Mustafa Kemal'e savaştan sonra Gazi unvanı verildiğini", "Savaşın Ankara'nın batısında yapıldığını"], "A",
 "Sakarya Türk ordusunun son savunma savaşıdır; ardından ordu Büyük Taarruz ile saldırıya geçmiştir.",
 "Yorum 'geri çekilmeye son' vurgusu taşır; Sakarya'dan sonra ne olduğu bilinmelidir.",
 "Cevap A.",
 {"B": "Doğru ama ilgisiz: Süre bilgisi geri çekilmenin sona erdiğini göstermez.", "C": "Doğru ama ilgisiz: Unvan bilgisi ordunun sonraki durumunu göstermez.",
  "D": "Doğru ama yetersiz: Yer bilgisi tek başına yorumu desteklemez."},
 kalip="bağlam", beceri="ek bilgi belirleme", baglam=True))

# 14 · Tip3k · kanıt · orta
S.append(Q("Tip3k", "orta", "metin",
 "Bir öğrenci şu sonuca ulaşmıştır: “Mustafa Kemal, Büyük Taarruz'un başarılı olması için düşmanı şaşırtmaya önem vermiştir.”\n\n"
 "<b>Aşağıdakilerden hangisi öğrencinin bu sonucunu destekleyen bir kanıttır?</b>",
 ["Taarruz hazırlıklarının gizli yürütülmesi ve birliklerin cepheye geceleri kaydırılması", "Taarruzun Kocatepe'den yönetilmesi",
  "Taarruzdan sonra İzmir'in kurtarılması", "Taarruzun 1922 yazında başlaması"], "A",
 "Büyük Taarruz hazırlıkları büyük bir gizlilikle yapılmış, birlik hareketleri gece yürüyüşleriyle saklanmıştır.",
 "Sonuç 'düşmanı şaşırtma' vurgusu taşır; kanıt gizliliği göstermelidir.",
 "Cevap A.",
 {"B": "İlgisiz: Yönetim yeri gizliliği göstermez.", "C": "İlgisiz: Taarruzun sonucudur.", "D": "İlgisiz: Zaman bilgisi gizliliği göstermez."},
 kalip="", beceri="kanıt değerlendirme"))

# 15 · S1 · belge · kolay
S.append(Q("S1", "kolay", "belge",
 "Yukarıdaki belgede Mustafa Kemal'in Sakarya Meydan Muharebesi sırasında verdiği bir emrin sadeleştirilmiş bölümü verilmiştir.\n\n"
 "<b>Bu emre göre Mustafa Kemal'in savunma anlayışıyla ilgili aşağıdakilerden hangisi söylenebilir?</b>",
 ["Vatanın her karış toprağının savunulmasını istediği", "Savunmayı yalnızca tek bir hatta yapmak istediği",
  "Ordunun gerekirse savaşmadan geri çekilmesini istediği", "Savunmayı yalnızca Ankara şehrinde yapmak istediği"], "A",
 "“Hatt-ı müdafaa yoktur, sath-ı müdafaa vardır. O satıh bütün vatandır.” sözü, satıh (alan) savunması anlayışını anlatır.",
 "Belgede: 'hat savunması yoktur', 'alan savunması vardır', 'bütün vatandır', 'her karış toprağı'.",
 "Cevap A.",
 {"B": "Ters anlam: Belgede hat savunması reddedilir.", "C": "Ters anlam: Toprak, vatandaşın kanıyla ıslanmadıkça terk edilemez.",
  "D": "Ters anlam: Savunulacak alan bütün vatandır."},
 kalip="görselli", beceri="belge yorumlama",
 gorsel=belge_("eski", ["“Hat savunması yoktur, alan (satıh) savunması vardır. O alan bütün vatandır. "
                        "Vatanın her karış toprağı, vatandaşın kanıyla ıslanmadıkça terk olunamaz.”"], fs=38), baz="belge"))

set_yaz(K, 1, S)
