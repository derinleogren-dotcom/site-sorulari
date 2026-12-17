from o832 import *
from ita83 import _yz, _dl
S = []

def meclis_tartisma(m1, m2, pano, fs=32):
    s = _dl(meclis_ic(balonlu=True), [m1, m2], fs)
    s.ekle(_yz(520, 280, 560, 95, pano, 36, KOYU, True))
    return s

# 1 · H1 · harita · orta
S.append(Q("H1", "orta", "şema",
 "Yukarıdaki haritada Batı Cephesi'ndeki bazı şehirler numaralandırılmıştır.\n\n"
 "<b>Temmuz 1921'deki Kütahya-Eskişehir Savaşları sonucunda kaybedilen şehirler hangi numaralarla gösterilmiştir?</b>",
 ["I ve II", "II ve III", "II, III ve IV", "I, II, III ve IV"], "C",
 "Kütahya-Eskişehir Savaşları'nda Kütahya, Afyon ve Eskişehir kaybedilmiş; Ankara hiçbir zaman düşmemiştir.",
 "II Kütahya, III Afyon, IV Eskişehir kaybedildi; I Ankara TBMM'nin merkezidir ve düşmemiştir.",
 "II, III ve IV. Cevap C.",
 {"A": "Tarihî hata: Ankara düşmemiştir; Afyon ve Eskişehir eksik.", "B": "Eksik bilgi: Eskişehir de bu savaşlarda kaybedilmiştir.",
  "D": "Tarihî hata: Ankara düşman eline geçmemiştir."},
 kalip="görselli", beceri="harita okuma", sira_sabit=True,
 gorsel=bati([("I", S_["Ankara"], "Ankara"), ("II", S_["Kütahya"], "Kütahya"), ("III", S_["Afyon"], "Afyon"), ("IV", S_["Eskişehir"], "Eskişehir")], bbox=(28.6, 38.2, 33.8, 40.6)), baz="harita:bati"))

# 2 · K1 · öncüllü · zor
S.append(Q("K1", "zor", "metin",
 "Mondros'tan sonra İtilaf devletleri, Yunan işgalinin ilerleyebileceği sınırı Milne Hattı ile belirlemişti. Haziran 1920'de Yunan ordusu, İngiltere'nin onayıyla bu hattı aşarak genel saldırıya geçti. "
 "Amaç, hazırlanmakta olan Sevr Antlaşması'nı Türklere kabul ettirmekti.\n\n"
 "Bu bilgilere göre,\nI. İngiltere Yunan saldırısını onaylamıştır.\nII. İtilaf devletleri daha önce koydukları sınırlamayı kendi çıkarları için kaldırmıştır.\n"
 "III. Sevr Antlaşması'nın kabul ettirilmesi askerî baskıyla desteklenmiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D",
 "Yunan genel saldırısı İngiltere'nin onayıyla Milne Hattı aşılarak yapılmış; amacı Sevr'i kabul ettirmektir.",
 "I: 'İngiltere'nin onayıyla'. II: Kendi koydukları hattın aşılmasına izin. III: 'Amaç Sevr'i kabul ettirmekti'.",
 "I, II ve III. Cevap D.",
 {"A": "Eksik çıkarım: Hattın aşılmasına izin II'yi, amaç cümlesi III'ü destekler.", "B": "Eksik çıkarım: Amaç cümlesi III'ü destekler.",
  "C": "Eksik çıkarım: 'İngiltere'nin onayıyla' ifadesi I'i doğrudan verir."},
 kalip="öncüllü", kok_tipi="öncüllü"))

# 3 · K2 · en uygun başlık (üçlü pano) · orta
S.append(Q("K2", "orta", "şema",
 "Yukarıdaki panolarda Batı Cephesi'ndeki üç gelişme tarih sırasıyla verilmiştir.\n\n<b>Panolar için en uygun başlık aşağıdakilerden hangisidir?</b>",
 ["Kuvayımilliye'den düzenli orduya geçiş ve ilk başarı", "Doğu Cephesi'nde Ermenilere karşı mücadele",
  "İtilaf devletlerinin Anadolu'dan çekilme süreci", "Lozan Barış Antlaşması'na giden diplomatik süreç"], "A",
 "1920 yazında Kuvayımilliye yetersiz kalmış, Kasım 1920'de düzenli ordu kurulmuş, Ocak 1921'de ilk zafer kazanılmıştır.",
 "Pano 1 Kuvayımilliye döneminin başarısızlığı, Pano 2 düzenli ordu, Pano 3 ilk başarı.",
 "Cevap A.",
 {"B": "Karıştırılan cephe: Panolar Batı Cephesi'ne aittir.", "C": "Kapsam dışı: Panolarda İtilaf devletlerinin çekilmesi yoktur.",
  "D": "Kapsam dışı: Panolar askerî gelişmelerdir; Lozan 1923'tedir."},
 kalip="görselli + uzun şıklı", beceri="başlık belirleme", uzun=True,
 gorsel=panel3(["Yaz 1920", "Kasım 1920", "Ocak 1921"], ["Yunan ordusu Bursa'yı aldı.", "Düzenli ordu kuruldu.", "Yunan ordusu İnönü'de durduruldu."], fs=44), baz="panel3"))

# 4 · K3 · olumsuz · kolay
S.append(Q("K3", "kolay", "metin",
 "Kasım 1920'den itibaren TBMM, Kuvayımilliye birliklerini düzenli ordu içinde topladı.\n\n<b>Aşağıdakilerden hangisi düzenli ordu için söylenemez?</b>",
 ["Disiplinli bir askerî yapıya sahiptir.", "Tek merkezden yönetilir.", "Komutanları TBMM Hükûmeti tarafından atanır.", "Yalnız bulunduğu bölgeyi savunmak amacıyla kurulmuştur."], "D",
 "Düzenli ordu ülke genelinde TBMM'ye bağlı, disiplinli ve merkezî bir güçtür. Bölgesel olma özelliği Kuvayımilliye'ye aittir.",
 "A, B, C düzenli ordunun özellikleridir; D Kuvayımilliye'nin özelliğidir.",
 "D. Cevap D.",
 {"A": "Söylenebilir: Disiplin düzenli ordunun temel özelliğidir.", "B": "Söylenebilir: Ordu TBMM'ye bağlıdır.",
  "C": "Söylenebilir: Komutanlar Hükûmetçe atanır."},
 kalip="", kok_tipi="olumsuz"))

# 5 · K4 · grafik hesaplama · zor
S.append(Q("K4", "zor", "grafik",
 "Yukarıdaki grafikte Batı Cephesi'nde 1921 yılında yapılan savaşların yaklaşık süreleri verilmiştir.\n\n"
 "<b>Grafiğe göre Sakarya Meydan Muharebesi, I. ve II. İnönü savaşlarının toplam süresinden kaç gün daha uzun sürmüştür?</b>",
 ["5", "7", "12", "17"], "B",
 "I. İnönü 5, II. İnönü 10, Sakarya 22 gün sürmüştür.",
 "5 + 10 = 15 · 22 - 15 = 7.",
 "7 gün. Cevap B.",
 {"A": "İşlem hatası: 22 - 15 çıkarması yanlış yapılmış.", "C": "Yanlış işlem: Sakarya'dan yalnız II. İnönü çıkarılmış.",
  "D": "Yanlış işlem: Sakarya'dan yalnız I. İnönü çıkarılmış."},
 kalip="grafikli", beceri="grafik okuma", sira_sabit=True,
 gorsel=cubuk(["I. İnönü", "II. İnönü", "Kütahya-Eskişehir", "Sakarya"], [5, 10, 15, 22], "Süre (gün, yaklaşık)", baslik="1921'de Batı Cephesi'nde savaşların süresi", ylim=(0, 25)), baz="grafik"))

# 6 · K6 · eşleştirme · kolay
S.append(Q("K6", "kolay", "şema",
 "Yukarıda solda 1921 yılına ait tarihler, sağda gelişmeler verilmiştir.\n\n<b>Tarihler ile gelişmeler nasıl eşleştirilmelidir?</b>",
 ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-a, 3-b, 4-d", "1-c, 2-d, 3-a, 4-b"], "A",
 "20 Ocak: Teşkilat-ı Esasiye · 21 Şubat: Londra Konferansı açıldı · 12 Mart: İstiklal Marşı kabul edildi · 1 Nisan: II. İnönü zaferi.",
 "1 → c · 2 → a · 3 → d · 4 → b.",
 "Cevap A.",
 {"B": "Yer değiştirme: Ocak ve Şubat gelişmeleri karıştırılmış.", "C": "Yer değiştirme: Mart ve Nisan gelişmeleri karıştırılmış.",
  "D": "Kayma: Şubat ve Mart gelişmeleri karıştırılmış."},
 kalip="görselli", beceri="eşleştirme", sira_sabit=True,
 gorsel=eslestir(["20 Ocak 1921", "21 Şubat 1921", "12 Mart 1921", "1 Nisan 1921"],
                 ["Londra Konferansı açıldı.", "II. İnönü zaferi kazanıldı.", "Teşkilat-ı Esasiye kabul edildi.", "İstiklal Marşı kabul edildi."]), baz="ITA832_V17"))

# 7 · K7 · sıralama (merdiven) · orta
S.append(Q("K7", "orta", "şema",
 "Yukarıdaki basamaklarda Temmuz-Ağustos 1921'de yaşanan gelişmeler harflerle karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin neden-sonuç ilişkisine göre doğru sıralanışı aşağıdakilerden hangisidir?</b>",
 ["B - D - A - C", "D - B - A - C", "B - A - D - C", "B - D - C - A"], "A",
 "Kütahya-Eskişehir yenilgisi → Sakarya'nın doğusuna çekilme → TBMM'de eleştiriler → Mustafa Kemal'in ordunun başına geçmesinin istenmesi.",
 "B (yenilgi) → D (çekilme) → A (eleştiriler) → C (başkomutanlık isteği).",
 "Cevap A.",
 {"B": "Neden-sonuç: Çekilme yenilgiden sonradır.", "C": "Neden-sonuç: Eleştiriler çekilmeden sonra yoğunlaşmıştır.",
  "D": "Neden-sonuç: Eleştiriler, Mustafa Kemal'in ordunun başına geçmesinin istenmesinden öncedir."},
 kalip="görselli", beceri="neden-sonuç", sira_sabit=True,
 gorsel=merdiven_(["C. Mustafa Kemal'in ordunun başına geçmesi istendi", "A. TBMM'de eleştiriler arttı", "D. Sakarya'nın doğusuna çekilme", "B. Kütahya-Eskişehir yenilgisi"], fs=28), baz="ITA832_V19"))

# 8 · K8 · eksik (tablo) · kolay
S.append(Q("K8", "kolay", "şema",
 "Yukarıdaki tabloda iki savaş ve bu savaşlardan sonra yaşanan birer gelişme verilmiş, bir hücre boş bırakılmıştır.\n\n<b>Soru işaretli hücreye aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Londra Konferansı toplandı.", "İtalyanlar çekilmeye başladı.", "Mudanya Ateşkesi imzalandı.", "Ordu Sakarya'nın doğusuna çekildi."], "A",
 "I. İnönü'den sonra Londra Konferansı toplanmış, II. İnönü'den sonra İtalyanlar çekilmeye başlamıştır.",
 "Satır 1 (I. İnönü, Ocak 1921) için sonraki gelişme aranıyor.",
 "Cevap A.",
 {"B": "Yanlış satır: İtalyanların çekilmesi II. İnönü'den sonradır.", "C": "Kronoloji: Mudanya 1922'dedir.",
  "D": "Ters ilişki: Çekilme Kütahya-Eskişehir yenilgisinden sonradır."},
 kalip="görselli", beceri="tablo tamamlama",
 gorsel=tablo(["Savaş", "Tarih", "Sonrasında"], [["I. İnönü", "Ocak 1921", "?"], ["II. İnönü", "Mart-Nisan 1921", "İtalyanlar çekilmeye başladı."]], fs=34), baz="ITA832_V12"))

# 9 · K9 · D/Y · kolay
S.append(Q("K9", "kolay", "metin",
 "I. İsmet Bey'e I. İnönü'den sonra paşalık (generallik) rütbesi verildi.\nII. İsmet Paşa, II. İnönü Savaşı'nda da Batı Cephesi'nin komutanıydı.\n"
 "III. İsmet Paşa, Londra Konferansı'nda TBMM heyetine başkanlık etti.\nIV. İsmet Paşa, Doğu Cephesi komutanıydı.\n\n"
 "<b>Yukarıdaki ifadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?</b>",
 ["D - D - Y - Y", "D - Y - Y - Y", "D - D - D - Y", "Y - D - Y - Y"], "A",
 "İsmet Bey I. İnönü'den sonra paşa oldu ve II. İnönü'de de komutandı. Londra'da başkan Bekir Sami Bey, Doğu'da komutan Kâzım Karabekir'dir.",
 "I D · II D · III Y · IV Y.",
 "D - D - Y - Y. Cevap A.",
 {"B": "Hatalı değerlendirme: II. İnönü'deki komutanlığı yanlış sanılmış.", "C": "Hatalı değerlendirme: Londra'daki heyet başkanı İsmet Paşa sanılmış.",
  "D": "Hatalı değerlendirme: Rütbe bilgisi yanlış sanılmış."},
 kalip="", beceri="doğru-yanlış", sira_sabit=True))

# 10 · K10 · hata (öğrenciler) · zor
S.append(Q("K10", "zor", "şema",
 "Yukarıdaki balonlarda iki öğrencinin 1921 yılı başındaki gelişmelerle ilgili verdiği bilgiler yer almaktadır. Öğrencilerden biri hatalı bilgi vermiştir.\n\n"
 "<b>Hatalı bilgiyi veren öğrenci ve bilginin doğrusu aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
 ["Ali — Tevfik Paşa, İstanbul Hükûmeti heyetinin başkanıdır.", "Defne — Teşkilat-ı Esasiye'nin ilk maddesi saltanatı esas alır.",
  "Ali — TBMM heyetinin başkanı İsmet Paşa'dır.", "Defne — Teşkilat-ı Esasiye, Londra Konferansı'nda kabul edilmiştir."], "A",
 "Teşkilat-ı Esasiye millî egemenliği esas alır (Defne doğru). Londra'da TBMM heyetinin başkanı Bekir Sami Bey, İstanbul heyetinin başkanı Tevfik Paşa'dır (Ali hatalı).",
 "Ali, İstanbul heyetinin başkanını TBMM heyetinin başkanı sanmıştır.",
 "Cevap A.",
 {"B": "Yanlış öğrenci: Defne'nin bilgisi doğrudur; ilk madde millî egemenliktir.", "C": "Doğru öğrenci, yanlış düzeltme: TBMM heyetinin başkanı Bekir Sami Bey'dir.",
  "D": "Yanlış öğrenci: Teşkilat-ı Esasiye TBMM'de kabul edilmiştir."},
 kalip="görselli", beceri="hata bulma", uzun=True,
 gorsel=ogrenciler(["defne", "ali"], ["Teşkilat-ı Esasiye'nin ilk maddesi millî egemenliği esas alır.",
                                      "Londra Konferansı'nda TBMM heyetinin başkanı Tevfik Paşa'dır."], fs=38), baz="ogrenciler"))

# 11 · K12 · ağaç · zor
S.append(Q("K12", "zor", "şema",
 "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte ve ilgili oku izleyerek "
 "numaralı çıkışlardan birine ulaşmaktadır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["5", "6", "7", "8"], "B",
 "Londra'da Sevr kaldırılmamıştır; konferans sonuçsuz kalmıştır; konferanstan sonra II. İnönü yapılmıştır.",
 "Kök Y → sağ kutu 'Konferans sonuçsuz kalmıştır.' D → c kutusu 'Konferanstan hemen sonra Kütahya-Eskişehir yapılmıştır.' Y → 6.",
 "6. Cevap B.",
 {"A": "Kronoloji: Konferanstan hemen sonra Kütahya-Eskişehir yapıldığı sanılmış.", "C": "Hatalı değerlendirme: Konferansın sonuçsuz kaldığı yanlış sanılmış.",
  "D": "Hatalı değerlendirme: İkinci ve üçüncü düzeyde yanlış yol izlenmiş."},
 kalip="görselli", beceri="doğru-yanlış", sira_sabit=True,
 gorsel=agac("Londra Konferansı'nda Sevr Antlaşması tamamen kaldırılmıştır.",
             ["Konferansa TBMM çağrılmamıştır.", "Konferans sonuçsuz kalmıştır."],
             ["Konferans Lozan'da toplanmıştır.", "TBMM heyeti Misakımillî'yi savunmuştur.",
              "Konferanstan hemen sonra Kütahya-Eskişehir yapılmıştır.", "Konferansta Türk-Yunan barışı imzalanmıştır."]), baz="ITA832_V16"))

# 12 · K13 · görüş (meclis) · orta
S.append(Q("K13", "orta", "şema",
 "Yukarıdaki görselde, Kütahya-Eskişehir yenilgisinden sonra TBMM'de iki milletvekilinin görüşleri temsilî olarak canlandırılmıştır.\n\n"
 "<b>Görseldeki tartışmadan aşağıdakilerden hangisi çıkarılabilir?</b>",
 ["Yenilgiden sonra TBMM'de izlenecek yol konusunda farklı görüşler ortaya çıkmıştır.", "Milletvekilleri savaşı sona erdirmek için Sevr'i kabul etmeye karar vermiştir.",
  "TBMM Kayseri'ye taşınmış ve Ankara boşaltılmıştır.", "Milletvekillerinin tamamı aynı görüşü savunmuştur."], "A",
 "Yenilgiden sonra mecliste Ankara'nın savunulması ve meclisin taşınması gibi farklı görüşler tartışılmıştır.",
 "Bir milletvekili taşınmayı, diğeri Ankara'da kalmayı savunuyor: görüş ayrılığı.",
 "Cevap A.",
 {"B": "Görselde yok: Sevr'in kabulü söz konusu değildir.", "C": "Tarihî hata: Taşınma yalnızca tartışılmış, meclis Ankara'da kalmıştır.",
  "D": "Görselle çelişki: İki farklı görüş vardır."},
 kalip="görselli + bağlam", beceri="görüş değerlendirme", baglam=True,
 gorsel=meclis_tartisma("Düşman Ankara'ya yaklaşırsa Meclis Kayseri'ye taşınmalıdır.", "Meclis Ankara'dan ayrılmamalı; Ankara sonuna kadar savunulmalıdır.", "TBMM · Ağustos 1921"), baz="meclis_ic"))

# 13 · Tip3d · düzelt · orta
S.append(Q("Tip3d", "orta", "metin",
 "Bir öğrencinin defterinde şu cümle yer almaktadır: “Londra Konferansı'nda İstanbul Hükûmeti heyetinin başkanı Tevfik Paşa, söz hakkını Yunan heyetine bırakmıştır.”\n\n"
 "<b>Bu cümlenin doğru olması için aşağıdaki düzeltmelerden hangisi yapılmalıdır?</b>",
 ["“Yunan heyetine” yerine “TBMM heyetine” yazılmalıdır.", "“Tevfik Paşa” yerine “Bekir Sami Bey” yazılmalıdır.",
  "“Londra” yerine “Lozan” yazılmalıdır.", "“İstanbul Hükûmeti” yerine “Sovyet Rusya” yazılmalıdır."], "A",
 "Tevfik Paşa sözü TBMM heyetine bırakarak millî iradenin TBMM'de olduğunu kabul etmiştir.",
 "Hatalı öğe sözün bırakıldığı heyettir.",
 "Cevap A.",
 {"B": "Hatalı kişi: Bekir Sami Bey TBMM heyetinin başkanıdır.", "C": "Kronoloji: Lozan 1922-1923'tedir.",
  "D": "Hatalı taraf: Sovyet Rusya konferansta yer almamıştır."},
 kalip="", beceri="hatalı ifade düzeltme"))

# 14 · S2 · analoji · zor
S.append(Q("S2", "zor", "metin",
 "Şiddetli bir fırtına sürerken bir geminin kaptanı, mürettebatla birlikte gemideki görev ve yetkileri belirleyen kuralları yazıya geçirdi ve herkesin bu kurallara uymasını sağladı.\n\n"
 "<b>Bu durum, Batı Cephesi dönemindeki aşağıdaki gelişmelerden hangisine en çok benzemektedir?</b>",
 ["Savaş sürerken Teşkilat-ı Esasiye Kanunu'nun kabul edilmesi", "Kütahya-Eskişehir'den sonra ordunun geri çekilmesi",
  "Londra Konferansı'na heyet gönderilmesi", "Yunan ordusunun Milne Hattı'nı aşması"], "A",
 "TBMM, savaş sürerken devletin temel kurallarını belirleyen ilk anayasayı kabul etmiştir.",
 "Ortak öğeler: Zor koşul (fırtına/savaş) + temel kuralların yazıya geçirilmesi (anayasa).",
 "Cevap A.",
 {"B": "Benzerlik yok: Askerî bir harekettir.", "C": "Benzerlik yok: Dış ilişkilerle ilgilidir.",
  "D": "Benzerlik yok: Kuralın çiğnenmesidir, kural yazılması değildir."},
 kalip="", beceri="analoji"))

# 15 · S3 · şifre (tablo) · orta
S.append(Q("S3", "orta", "şema",
 "Yukarıdaki tabloda Batı Cephesi'ne ait gelişmeler ve her birine verilen harf karışık olarak verilmiştir.\n\n"
 "<b>Gelişmeler oluş sırasına göre dizilip harfleri yan yana yazılırsa hangi kelime oluşur?</b>",
 ["ZAFER", "ZFAER", "AZFER", "ZAFRE"], "A",
 "Düzenli ordu (Kasım 1920) → I. İnönü (Ocak 1921) → Londra (Şubat 1921) → II. İnönü (Mart-Nisan 1921) → Kütahya-Eskişehir (Temmuz 1921).",
 "Z (düzenli ordu) - A (I. İnönü) - F (Londra) - E (II. İnönü) - R (Kütahya-Eskişehir).",
 "ZAFER. Cevap A.",
 {"B": "Kronoloji: Londra, I. İnönü'den önce sanılmış.", "C": "Kronoloji: I. İnönü, düzenli ordunun kuruluşundan önce sanılmış.",
  "D": "Kronoloji: Kütahya-Eskişehir, II. İnönü'den önce sanılmış."},
 kalip="görselli", beceri="kronoloji / kodlama", sira_sabit=True,
 gorsel=tablo(["Gelişme", "Harf"], [["Londra Konferansı toplandı.", "F"], ["Kütahya-Eskişehir Savaşları yapıldı.", "R"], ["Düzenli ordu kuruldu.", "Z"],
                                     ["II. İnönü Savaşı kazanıldı.", "E"], ["I. İnönü Savaşı kazanıldı.", "A"]], fs=34), baz="ITA832_V12"))

set_yaz(K, 8, S)
