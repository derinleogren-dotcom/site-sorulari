from arac import *
S = []
DON = [("İngiltere", 24), ("İtalya", 15), ("Fransa", 15), ("Yunanistan", 6)]

# 1 K2 İskenderun haritası · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada Kasım 1918'de İngilizlerin asker çıkarmak istediği İskenderun'a yönelen ok ile çevredeki bazı yerler gösterilmiştir (1 Adana, 2 İskenderun, 3 Antep, 4 Halep). "
 "O sırada Yıldırım Orduları Grubu Komutanı olan Mustafa Kemal bu bölgedeydi.\n\n<b>Mustafa Kemal'in bu çıkarma girişimi karşısındaki tutumu aşağıdakilerden hangisidir?</b>",
 ["Çıkarmanın ateşkese aykırı olduğunu belirterek karşı konulmasını istemiştir.", "Çıkarmanın kolaylaştırılması için askerlerini geri çekmiştir.",
  "Bölgeyi İngilizlere teslim etmek için İstanbul'dan izin istemiştir.", "Çıkarmanın Paris Barış Konferansı'nda görüşülmesini beklemiştir."],
 ["Ters tutum: Mustafa Kemal çıkarmaya karşı çıkmıştır.", "Ters tutum: Teslim değil direniş istemiştir.", "Karıştırılan tutum: Bekleme tutumu İstanbul hükûmetine aittir."],
 "Mustafa Kemal İskenderun'a yapılacak çıkarmanın ateşkese aykırı olduğunu bildirmiş, çıkarmaya karşı konulması emrini vermiştir.", "İskenderun → Mustafa Kemal karşı çıktı.",
 g=("ust", "V21", [], ["1", "2", "3", "4"], 44), beceri="harita okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Mondros Ateşkes Antlaşması'nın bazı maddeleri şunlardır:\n\n"
 "I. İtilaf devletleri güvenliklerini tehdit eden bir durum olursa herhangi bir stratejik noktayı işgal edebilecek.\n"
 "II. Altı vilayette karışıklık çıkarsa İtilaf devletleri bu vilayetlerin herhangi bir kısmını işgal edebilecek.\n"
 "III. Osmanlı topraklarındaki Alman ve Avusturyalı askerler ülkeyi terk edecek.\n"
 "IV. Toros tünelleri İtilaf devletlerince işgal edilecek.\n\n"
 "<b>Bu maddelerden hangileri İtilaf devletlerine Anadolu'da işgal yapma imkânı vermiştir?</b>",
 ["I, II ve IV", "I ve II", "II ve III", "III ve IV"],
 ["Eksik değerlendirme: Toros tünellerinin işgali de bir işgal maddesidir.", "Ters bilgi: III. madde işgal maddesi değildir.", "Ters bilgi: III. madde işgal maddesi değildir."],
 "7. madde, 24. madde ve Toros tünelleriyle ilgili madde İtilaf devletlerine işgal yolunu açmıştır.", "I, II, IV işgal; III çekilme.", cevap="A", beceri="sınıflama"))

# 3 K8 merdiven · kolay
S.append(q("görselli", "kolay", "K8",
 "Basamak şemasında Mondros'tan sonraki bazı gelişmeler alttan üste doğru tarih sırasıyla verilmiş, bir basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["İzmir'in Yunanlar tarafından işgal edilmesi", "Amasya Genelgesi'nin yayımlanması", "Sivas Kongresi'nin toplanması", "Mondros Ateşkes Antlaşması'nın imzalanması"],
 ["Kronoloji: Amasya Genelgesi Haziran 1919'dadır, mitingden sonradır.", "Kronoloji: Sivas Kongresi Eylül 1919'dadır.", "Kronoloji: Mondros ilk basamaktadır."],
 "Mondros (Ekim 1918), donanmanın İstanbul'a gelişi (Kasım 1918), Meclis-i Mebusan'ın kapatılması (Aralık 1918), İzmir'in işgali (15 Mayıs 1919), Sultanahmet mitingi (23 Mayıs 1919).", "Aralık 1918 ile Sultanahmet mitingi arası → İzmir'in işgali.",
 g=("ust", "V30", ["Ekim 1918 · Mondros imzalandı", "Kasım 1918 · İtilaf donanması İstanbul'a geldi", "Aralık 1918 · Meclis-i Mebusan kapatıldı", "?",
                   "23 Mayıs 1919 · İşgali protesto eden Sultanahmet mitingi"], [], 32), beceri="kronoloji"))

# 4 K4 pasta · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte 13 Kasım 1918'de İstanbul'a gelen 60 gemilik İtilaf donanmasının devletlere göre dağılımı temsilî olarak verilmiştir.\n\n"
 "<b>Grafiğe göre İngiliz gemilerinin sayısı Yunan gemilerinin sayısından kaç fazladır?</b>",
 ["12", "15", "18", "24"],
 ["Hesap hatası: Yunan gemi sayısının iki katı alınmış.", "Hesap hatası: İtalyan gemi sayısı alınmış.", "Hesap hatası: Yalnız İngiliz gemi sayısı yazılmış."],
 "İtilaf donanmasının İstanbul'a gelmesi Mondros'un Boğazları İtilaf'a açan maddesinin sonucudur.", "60 × %40 = 24; 60 × %10 = 6; 24 − 6 = 18.", cevap="C",
 g=("pasta", "İstanbul'a gelen İtilaf gemileri (temsilî)", DON), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Mondros'tan sonra farklı kesimlerin antlaşmaya bakışı ve uyguladıkları yöntemler verilmiştir.\n\n<b>Tabloya göre aşağıdakilerden hangisine ulaşılamaz?</b>",
 ["Osmanlı yönetimi ile halk işgallere karşı aynı yöntemleri kullanmıştır.", "Mustafa Kemal ile halkın tutumu işgallere karşı çıkma yönünde benzerlik gösterir.",
  "Osmanlı yönetimi İtilaf devletleriyle çatışmaktan kaçınmıştır.", "Halk, tepkisini hem silahsız hem silahlı yollarla göstermiştir."],
 ["Doğru çıkarım: İkisi de işgallere karşıdır.", "Doğru çıkarım: Yönetim iyi geçinmeyi seçmiştir.", "Doğru çıkarım: Miting ve silahlı direniş birliktedir."],
 "Osmanlı yönetimi uzlaşmayı, Mustafa Kemal ve halk ise direnişi seçmiştir.", "Yönetim uzlaşma ≠ halk direniş.",
 g=("gk", "tablo_svg", ["Kesim", "Mondros'a bakışı", "Yöntemi"],
    [["Osmanlı yönetimi", "Maddelere uyulmalı", "İtilaf ile iyi geçinme"], ["Mustafa Kemal", "Haksız uygulamalara karşı çıkılmalı", "Silahları koruma, direnişe hazırlık"],
     ["Halk", "İşgaller kabul edilemez", "Miting, cemiyet, silahlı direniş"]], [104, 140, 144]),
 kok_tipi="olumsuz", beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda bazı kişiler, sağ sütununda Mondros'tan sonraki faaliyetleri karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-c, 2-b, 3-d, 4-a", "1-b, 2-c, 3-d, 4-a", "1-c, 2-b, 3-a, 4-d", "1-c, 2-d, 3-b, 4-a"],
 ["Karıştırılan kişi: Meclis'i padişah kapatmıştır.", "Karıştırılan kişi: Mitingde Halide Edip konuşmuştur.", "Karıştırılan kişi: İskenderun'a karşı çıkan Mustafa Kemal'dir."],
 "Vahdettin Meclis-i Mebusan'ı kapatmış, Damat Ferit İtilaf ile uzlaşmacı hükûmetlere başkanlık etmiş, Mustafa Kemal İskenderun çıkarmasına karşı çıkmış, Halide Edip Sultanahmet mitinginde konuşmuştur.", "1-c, 2-b, 3-d, 4-a.",
 g=("ust", "V34", ["Vahdettin", "Damat Ferit Paşa", "Mustafa Kemal", "Halide Edip",
                   "Sultanahmet mitinginde halka seslendi.", "İtilaf ile uzlaşmacı hükûmetin başında bulundu.", "Meclis-i Mebusan'ı kapattı.", "İskenderun çıkarmasına karşı çıktı."], [], 34, eslestir_ek(4)),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 7 K9 D/Y Karadeniz · orta
S.append(q("görselli", "orta", "K9",
 "Haritada Doğu Karadeniz ve çevresindeki bazı yerler gösterilmiştir (1 Samsun, 2 Trabzon, 3 Batum, 4 Kars, 5 Erzurum).\n\n"
 "I. 1 numaralı yere Mart 1919'da İngiliz askerleri çıkmıştır.\nII. Bu bölgede Rumlar, Pontus Rum Cemiyeti'ni kurarak bir Rum devleti oluşturmaya çalışmıştır.\n"
 "III. 5 numaralı yer, Mondros'un 24. maddesinde sözü edilen altı vilayetten biridir.\nIV. 3 numaralı yer Mondros'tan sonra İtalyanlar tarafından işgal edilmiştir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - Y", "D - D - Y - Y", "D - Y - D - Y", "Y - D - D - D"],
 ["Bilgi eksikliği: Erzurum altı vilayetten biridir.", "Kavram yanılgısı: Pontus cemiyeti bölgede faaliyet göstermiştir.", "Kavram yanılgısı: Batum'u İngilizler işgal etmiştir."],
 "Samsun'a İngiliz askerleri çıkmış, bölgede Pontus cemiyeti çalışmış; Erzurum altı vilayettendir; Batum İngiliz işgaline uğramıştır.", "D, D, D, Y.", cevap="A",
 g=("ust", "V23", [], ["1", "2", "3", "4", "5"], 44), beceri="harita okuma"))

# 8 K13 halk görüşleri · orta
S.append(q("görselli", "orta", "K13",
 "Görselde soldan sağa yaşlı bir adam, bir kadın ve bir esnaf, 1919'da işgallere karşı ne yapılması gerektiğini konuşmaktadır.\n\n<b>Hangi kişilerin görüşü millî direniş anlayışıyla uyumludur?</b>",
 ["Yaşlı adam ve esnaf", "Yalnız esnaf", "Kadın ve esnaf", "Yaşlı adam ve kadın"],
 ["Eksik değerlendirme: Yaşlı adamın görüşü de uyumludur.", "Ters tutum: Manda düşüncesi bağımsızlıktan vazgeçmektir.", "Ters tutum: Kadının görüşü manda yanlısıdır."],
 "Millî cemiyet kurma ve mitinglerle tepki gösterme millî direnişe, manda isteği ise uzlaşmacı anlayışa uygundur.", "Yaşlı adam D, kadın Y, esnaf D.",
 g=("ust", "V07", ["Bir Müdafaa-i Hukuk cemiyeti kurup hakkımızı arayalım.", "Büyük bir devletin mandasına girersek kurtuluruz.", "Dükkânı kapatıp işgali protesto mitingine gidelim."], [], 36),
 kok_tipi="görüş", beceri="değerlendirme"))

# 9 Tip3d gazete düzeltme · kolay
S.append(q("görselli", "kolay", "Tip3d",
 "Görselde bir öğrencinin hazırladığı temsilî gazete sayfası verilmiştir. Öğretmen, manşetteki bilginin yanlış olduğunu söylemiştir.\n\n<b>Manşet nasıl düzeltilmelidir?</b>",
 ["MECLİS-İ MEBUSAN PADİŞAH VAHDETTİN TARAFINDAN KAPATILDI", "MECLİS-İ MEBUSAN MUSTAFA KEMAL TARAFINDAN KAPATILDI",
  "MECLİS-İ MEBUSAN HALKIN İSTEĞİYLE KAPATILDI", "MECLİS-İ MEBUSAN YUNANLAR TARAFINDAN KAPATILDI"],
 ["Karıştırılan kişi: Mustafa Kemal millî iradeyi savunmuştur.", "Dayanaksız: Halkın böyle bir isteği olmamıştır.", "Karıştırılan devlet: Yunanların bu karar ile ilgisi yoktur."],
 "Padişah Vahdettin, Aralık 1918'de Meclis-i Mebusan'ı kapatarak yönetimi tek başına kullanmak istemiştir.", "İtilaf → Vahdettin.",
 g=("ust", "V28", ["MECLİS-İ MEBUSAN İTİLAF DEVLETLERİNCE KAPATILDI", "21 Aralık 1918 (temsilî)", ""], [], 36), kok_tipi="düzeltme", beceri="düzeltme"))

# 10 K12 ağaç · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "3", "4", "7"],
 ["Kavram yanılgısı: Sultanahmet mitingi işgalden sonradır.", "Kavram yanılgısı: Hasan Tahsin ilk kurşunu atan gazetecidir.", "Kavram yanılgısı: İzmir'in işgali Paris'te alınan kararla olmuştur."],
 "İzmir'in Yunanlara verilmesi Paris Barış Konferansı'nda kararlaştırılmıştır (D). Sultanahmet mitingi işgalden sonradır (Y). Hasan Tahsin ilk kurşunu atmıştır (D).", "D → Y → D = 3.", cevap="B",
 g=("gk", "agac", ["İzmir'in işgali, Paris Barış Konferansı'nda alınan bir kararla gerçekleşti.", "Sultanahmet mitingi İzmir'in işgalinden önce yapıldı.",
                   "Hasan Tahsin, İzmir'de işgalcilere ilk kurşunu atan gazetecidir."]), beceri="değerlendirme"))

# 11 Tip3c varsayım · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3c",
 "ABD Başkanı Wilson'ın ilkelerinden biri, Osmanlı Devleti'nde Türklerin çoğunlukta olduğu bölgelerin Türklere bırakılmasını öngörüyordu. Ancak Paris Barış Konferansı'nda bu ilkeye uyulmadı.\n\n"
 "<b>Bu ilke Paris'te uygulansaydı aşağıdakilerden hangisinin gerçekleşmesi beklenirdi?</b>",
 ["İzmir gibi Türk nüfusunun çoğunlukta olduğu yerlerin işgal edilmesine izin verilmezdi.",
  "Osmanlı Devleti Birinci Dünya Savaşı'nın galibi sayılırdı.",
  "Osmanlı Devleti'nin bütün sömürgeleri kendisine geri verilirdi.",
  "Mondros Ateşkes Antlaşması'nın bütün maddeleri yürürlükten kalkardı."],
 ["Dayanaksız: İlke savaşın sonucunu değiştirmez.", "Aşırı genelleme: İlke yalnız Türk çoğunluklu bölgelerle ilgilidir.", "Aşırı genelleme: İlke ateşkes maddelerini kaldırmaz."],
 "Wilson İlkeleri'ne uyulmaması, İtilaf devletlerinin Türk yurdunu paylaşma amacını açıkça göstermiştir.", "Türk çoğunluklu bölge → işgal edilmezdi.", kok_tipi="varsayım", beceri="varsayım"))

# 12 H1 Halide Edip · zor
S.append(q("uzun şıklı", "zor", "H1",
 "23 Mayıs 1919'da Sultanahmet mitinginde konuşan Halide Edip şöyle demiştir:\n\n“Hükûmetler düşmanımız, milletler dostumuz, kalplerimiz ise tek kuvvetimizdir.”\n\n"
 "<b>Bu sözlerden aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Halide Edip, mücadelenin dayanağı olarak hükûmetleri değil milletin kararlılığını görmektedir.",
  "Halide Edip, İstanbul hükûmetinin İtilaf ile uzlaşma politikasını desteklemektedir.",
  "Halide Edip, kurtuluşun büyük bir devletin mandasına girmekle mümkün olduğunu düşünmektedir.",
  "Halide Edip, İzmir'in işgalinin barışçıl bir gelişme olduğunu savunmaktadır."],
 ["Ters bilgi: Hükûmetleri düşman saymaktadır.", "Dayanaksız: Sözlerde manda görüşü yoktur.", "Ters bilgi: Miting işgali protesto için yapılmıştır."],
 "Sultanahmet mitingi, halkın işgalleri kabul etmediğini ve millî bilincin güçlendiğini göstermiştir.", "Kalplerimiz tek kuvvetimiz → milletin kararlılığı.",
 beceri="kaynak yorumlama"))

O = [
 oy("Haritada Kasım 1918'de İngilizlerin asker çıkarmak istediği İskenderun'a yönelen ok ile çevredeki bazı yerler gösterilmiştir (1 Adana, 2 İskenderun, 3 Antep, 4 Halep).",
    [("Mustafa Kemal'in bu çıkarma girişimine verdiği tepkiyi yazınız.", 5, "Çıkarmanın ateşkese aykırı olduğunu bildirdi ve karşı konulmasını istedi."),
     ("Bu tepkinin, Osmanlı yönetiminin Mondros karşısındaki tutumundan farkını açıklayınız.", 10, "Osmanlı yönetimi İtilaf ile iyi geçinmeyi seçip işgallere ses çıkarmazken Mustafa Kemal haksız işgallere direnilmesi gerektiğini savundu.")],
    g=("ust", "V21", [], ["1", "2", "3", "4"], 44)),
 oy("Grafikte 13 Kasım 1918'de İstanbul'a gelen 60 gemilik İtilaf donanmasının devletlere göre dağılımı temsilî olarak verilmiştir.",
    [("Grafiğe göre İtalyan gemilerinin sayısını hesaplayınız.", 5, "60 × %25 = 15."),
     ("İtilaf donanmasının İstanbul'a gelmesinin halkta yarattığı etkiyi açıklayınız.", 10, "Başkentin düşman gemileriyle kuşatılması halkı üzdü ve kaygılandırdı; işgallere karşı millî bilinç ve direnme isteği güçlendi.")],
    g=("pasta", "İstanbul'a gelen İtilaf gemileri (temsilî)", DON)),
 oy("Halide Edip, 23 Mayıs 1919'da Sultanahmet mitinginde “Hükûmetler düşmanımız, milletler dostumuzdur.” demiştir.",
    [("Sultanahmet mitinginin düzenlenme nedenini yazınız.", 5, "İzmir'in Yunanlar tarafından işgal edilmesi."),
     ("Kadınların mitinglere katılmasının Millî Mücadele açısından önemini açıklayınız.", 10, "Direnişin bütün toplumu kapsadığını gösterdi; halkın birlik ve dayanışmasını güçlendirdi; işgallere tepkinin yaygınlaştığını dünyaya duyurdu.")]),
 oy("Padişah Vahdettin 21 Aralık 1918'de Meclis-i Mebusan'ı kapattı.",
    [("Meclis-i Mebusan'ın kapatılmasının hangi kesimin tutumunu yansıttığını yazınız.", 5, "Osmanlı yönetiminin (padişah ve İstanbul hükûmetinin) tutumunu."),
     ("Meclisin kapatılmasının halkın sesinin duyulmasına etkisini açıklayınız.", 10, "Halkın temsilcileri devre dışı kaldı; yönetim padişahın ve hükûmetin elinde toplandı; halk kendi haklarını korumak için millî cemiyetler kurmaya yöneldi.")]),
]
if __name__ == "__main__": set_kaydet("3", 5, S, O, tohum=2)
