from arac import *
S = []
BOL = (["Batı Anadolu", "Doğu Anadolu", "Güney", "Trakya", "Karadeniz"], [12, 6, 5, 4, 3])
PAR = ["Wilson İlkeleri'ne uyulmadı.", "İzmir'in Yunanlara verilmesi kararlaştırıldı.", "Gizli antlaşmalardaki bölgeler İtilaf'a bırakıldı.", "Paris'te Osmanlı topraklarının paylaşımı sürdü."]

# 1 K2 cemiyet panosu · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde 1919'da bir Anadolu şehrinde toplanan bir Müdafaa-i Hukuk cemiyetinin üyeleri ve panoya astıkları amaç yazısı canlandırılmıştır.\n\n<b>Bu cemiyet ile ilgili aşağıdakilerden hangisi söylenebilir?</b>",
 ["Halkın işgallere karşı kurduğu yararlı (millî) bir cemiyettir.", "Azınlıkların kurduğu zararlı bir cemiyettir.",
  "Manda yönetimini savunan bir cemiyettir.", "İstanbul hükûmetinin kurduğu resmî bir kurumdur."],
 ["Ters bilgi: Amacı bölgeyi korumaktır.", "Ters bilgi: Cemiyet bağımsızlığı savunur.", "Dayanaksız: Cemiyeti halk kurmuştur."],
 "Müdafaa-i Hukuk cemiyetleri, halkın yaşadığı bölgeyi işgale ve ilhaka karşı korumak için kurduğu millî cemiyetlerdir.", "Bölgeyi işgale karşı korumak → millî cemiyet.",
 g=("ust", "V27", ["Amacımız: Bölgemizi işgale ve başka bir devlete katılmaya karşı korumaktır. (temsilî)"], [], 36),
 beceri="görsel okuma"))

# 2 K1 öncüllü · zor
S.append(q("öncüllü", "zor", "K1",
 "Mustafa Kemal'in 13 Kasım 1918 ile 16 Mayıs 1919 arasında İstanbul'da bulunduğu dönemle ilgili şu bilgiler verilmiştir:\n\n"
 "I. Şişli'deki evinde silah arkadaşlarıyla yurdun durumunu görüştü.\nII. Kuvâ-yı Millîye birliklerini İstanbul'dan yönetti.\n"
 "III. Kurtuluşun Anadolu'da başlatılması gerektiği düşüncesini olgunlaştırdı.\n\n<b>Bunlardan hangileri doğrudur?</b>",
 ["I ve III", "Yalnız I", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: III de doğrudur.", "Kronoloji: Kuvâ-yı Millîye'yi İstanbul'dan yönetmemiştir.", "Kronoloji: II yanlıştır."],
 "Mustafa Kemal İstanbul'da arkadaşlarıyla görüşmüş, kurtuluşun Anadolu'da başlaması gerektiği kararına varmıştır.", "I ve III.", cevap="A", beceri="çıkarım"))

# 3 K3 İskenderun haritası · orta
S.append(q("görselli", "orta", "K3",
 "Haritada Kasım 1918'de İngilizlerin asker çıkarmak istediği İskenderun'a yönelen ok ile çevredeki bazı yerler gösterilmiştir (1 Adana, 2 İskenderun, 3 Antep, 4 Halep).\n\n"
 "<b>Bu bölge ve gelişme ile ilgili aşağıdakilerden hangisi söylenemez?</b>",
 ["İskenderun'a çıkarma girişimi Mustafa Kemal tarafından desteklenmiştir.", "Mustafa Kemal o sırada bölgedeki ordunun komutanıydı.",
  "1 numaralı yer daha sonra Fransızlar tarafından işgal edilmiştir.", "Ok, denizden bir kıyı şehrine yapılmak istenen çıkarmayı gösterir."],
 ["Doğru bilgi: Mustafa Kemal Yıldırım Orduları Grubu Komutanıydı.", "Doğru bilgi: Adana'yı Fransızlar işgal etmiştir.", "Doğru bilgi: Ok Akdeniz'den İskenderun'a yönelir."],
 "Mustafa Kemal İskenderun çıkarmasının ateşkese aykırı olduğunu bildirmiş ve karşı konulmasını istemiştir.", "Destekledi → yanlış.",
 g=("ust", "V21", [], ["1", "2", "3", "4"], 44), kok_tipi="olumsuz", beceri="harita okuma"))

# 4 K4 bar · kolay
S.append(q("grafikli", "kolay", "K4",
 "Grafikte 1919'da kurulan bazı millî cemiyet şubelerinin bölgelere göre sayısı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre şubelerin yüzde kaçı Batı Anadolu'dadır?</b>",
 ["%12", "%30", "%36", "%40"],
 ["Hesap hatası: Şube sayısı yüzde gibi okunmuş.", "Hesap hatası: Toplam 40 alınmış.", "Hesap hatası: Toplam yanlış hesaplanmış."],
 "İzmir'in işgali, Batı Anadolu'da millî cemiyetlerin hızla çoğalmasına yol açmıştır.", "Toplam 30; 12 ÷ 30 = %40.", cevap="D",
 g=("bar", "Millî cemiyet şubeleri (temsilî)", BOL[0], BOL[1], "şube"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda bazı bölgeler, bu bölgeleri tehdit eden tehlikeler ve halkın kurduğu cemiyetler verilmiştir.\n\n<b>Tabloya göre aşağıdakilerden hangisine ulaşılabilir?</b>",
 ["Halk, yaşadığı bölgeyi tehdit eden tehlikeye karşı bölgesel cemiyetler kurmuştur.", "Bütün cemiyetler İstanbul'da kurulmuş ve tek merkezden yönetilmiştir.",
  "Cemiyetlerin tamamı yalnız Yunan tehlikesine karşı kurulmuştur.", "Cemiyetler İtilaf devletlerinin desteğiyle kurulmuştur."],
 ["Ters bilgi: Cemiyetler farklı bölgelerde kurulmuştur.", "Ters bilgi: Tehlikeler farklıdır.", "Dayanaksız: Millî cemiyetler İtilaf desteği almamıştır."],
 "Millî cemiyetler bölgesel nitelikte olup kendi bölgelerini tehdit eden tehlikeye karşı kurulmuştur.", "Her bölge kendi tehlikesine karşı.",
 g=("gk", "tablo_svg", ["Bölge", "Tehlike", "Kurulan cemiyet"],
    [["İzmir", "Yunan işgali", "Redd-i İlhak"], ["Adana", "Fransız işgali", "Kilikyalılar"],
     ["Trabzon", "Rum devleti girişimi", "Muhafaza-i Hukuk-ı Milliye"], ["Erzurum", "Ermeni devleti girişimi", "Şark Vilayetleri Müd. Hukuk"]], [80, 136, 172]),
 beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada Mondros'tan sonra bazı Türklerin kurduğu zararlı cemiyetler ve amaçları verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-b, II-d, III-a, IV-c", "I-d, II-b, III-a, IV-c", "I-b, II-d, III-c, IV-a", "I-b, II-a, III-d, IV-c"],
 ["Karıştırılan cemiyet: Teali-i İslam ile Kürt Teali yer değiştirmiş.", "Karıştırılan cemiyet: İki manda yanlısı cemiyet yer değiştirmiş.", "Karıştırılan cemiyet: Kürt Teali ile Wilson Prensipleri yer değiştirmiş."],
 "Teali-i İslam ümmetçi düşünceyle millî direnişe karşı çıkmış, Kürt Teali ayrılıkçı bir amaç gütmüş, Wilson Prensipleri Amerikan, İngiliz Muhipleri İngiliz himayesini savunmuştur.", "I-b, II-d, III-a, IV-c.",
 g=("gk", "eslestir", [("I", "Teali-i İslam"), ("II", "Kürt Teali"), ("III", "Wilson Prensipleri"), ("IV", "İngiliz Muhipleri")],
    [("a", "Amerikan mandasını savunmak"), ("b", "Ümmetçi düşünceyle millî direnişe karşı çıkmak"), ("c", "İngiliz himayesini savunmak"), ("d", "Doğu'da ayrı bir yönetim kurmak")], "Cemiyet", "Amacı"),
 kok_tipi="eşleştirme", beceri="sınıflama"))

# 7 K7 terazi · orta
S.append(q("görselli", "orta", "K7",
 "Terazinin sol kefesine manda ve himaye yanlılarının, sağ kefesine millî cemiyetlerin kurtuluş için önerdiği yol yazılmıştır.\n\n<b>İki görüşü birbirinden ayıran temel ölçüt aşağıdakilerden hangisidir?</b>",
 ["Tam bağımsızlığa bakışları", "Mondros'tan sonra ortaya çıkmaları", "Devleti kurtarmak istemeleri", "Osmanlı topraklarında faaliyet göstermeleri"],
 ["Ortak özellik: İkisi de Mondros'tan sonra ortaya çıkmıştır.", "Ortak özellik: İkisi de kurtuluş arar.", "Ortak özellik: İkisi de Osmanlı topraklarında faaliyet göstermiştir."],
 "Manda ve himaye yanlıları bağımsızlıktan vazgeçmeyi kabul etmiş, millî cemiyetler ise tam bağımsızlığı savunmuştur.", "Fark → bağımsızlık.",
 g=("ust", "V29", ["Büyük bir devletin korumasına girmek", "Milletin kendi gücüyle direnmek"], [], 34), kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 8 K8 zaman şeridi · kolay
S.append(q("görselli", "kolay", "K8",
 "Zaman şeridinde Mondros'tan sonra halkın işgallere karşı tepkileri tarih sırasıyla verilmiş, kesikli kutu boş bırakılmıştır.\n\n<b>Kesikli kutuya aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Sultanahmet mitingi yapıldı", "Mondros imzalandı", "Meclis-i Mebusan kapatıldı", "Paris Barış Konferansı toplandı"],
 ["Kronoloji ve tutum: Mondros Ekim 1918'dedir, halkın tepkisi değildir.", "Tutum: Meclisi padişah kapatmıştır.", "Tutum: Konferans İtilaf devletlerince toplanmıştır."],
 "23 Mayıs 1919'da Sultanahmet'te İzmir'in işgalini protesto eden büyük bir miting yapılmıştır.", "23 Mayıs 1919 + halkın tepkisi → Sultanahmet mitingi.",
 g=("ust", "V17", ["Aralık 1918 · İzmir Müdafaa-i Hukuk-ı Osmaniye kuruldu", "Mart 1919 · İzmir'de Redd-i İlhak kuruldu", "15 Mayıs 1919 · Hasan Tahsin ilk kurşunu attı",
                   "Mayıs 1919 · Yurt genelinde mitingler başladı", "23 Mayıs 1919 · ?"], [], 28), beceri="kronoloji"))

# 9 K9 D/Y harita · orta
S.append(q("görselli", "orta", "K9",
 "Haritada Mondros'tan sonra işgal edilen bazı yerler numaralarla gösterilmiştir (1 İstanbul, 2 İzmir, 3 Antalya, 4 Konya, 5 Adana, 6 Antep, 7 Urfa, 8 Musul).\n\n"
 "I. 1 numaralı şehirde İtilaf donanması demirlemiştir.\nII. 2 numaralı şehrin Yunanlara verilmesi Paris Barış Konferansı'nda kararlaştırılmıştır.\n"
 "III. 4 numaralı şehir Fransızlar tarafından işgal edilmiştir.\nIV. 8 numaralı şehir, 24. maddede sözü edilen altı vilayetten biridir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - Y", "D - D - D - Y", "D - Y - Y - Y", "D - D - Y - D"],
 ["Kavram yanılgısı: Konya İtalyanların işgal bölgesindedir.", "Bilgi eksikliği: İzmir'in verilmesi Paris'te kararlaştırılmıştır.", "Kavram yanılgısı: Musul altı vilayetten değildir."],
 "İstanbul'a İtilaf donanması gelmiş; İzmir Paris kararıyla Yunanlara verilmiş; Konya İtalyan bölgesidir; Musul altı vilayetten değildir.", "D, D, Y, Y.", cevap="A",
 g=("ust", "V18", [], [str(i) for i in range(1, 9)], 44), beceri="harita okuma"))

# 10 K10 notlar · orta
S.append(q("bağlam", "orta", "K10",
 "Zeynep'in Wilson İlkeleri ile ilgili notları şunlardır:\n\n"
 "1. Wilson İlkeleri ABD Başkanı Wilson tarafından açıklanmıştır.\n2. İlkelerden biri, Osmanlı Devleti'nde Türklerin çoğunlukta olduğu yerlerin Türklere bırakılmasıdır.\n"
 "3. Paris Barış Konferansı'nda bu ilkelere tam olarak uyulmuştur.\n4. Bazı aydınlar bu ilkelere güvenerek Amerikan mandasını savunmuştur.\n\n<b>Zeynep'in hangi numaralı notu yanlıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru not: İlkeler Wilson'a aittir.", "Doğru not: Bu, ilkelerden biridir.", "Doğru not: Wilson Prensipleri Cemiyeti bu düşünceyi savunmuştur."],
 "Paris Barış Konferansı'nda Wilson İlkeleri'ne uyulmamış, İtilaf devletleri paylaşım planlarını sürdürmüştür.", "3. not yanlış.", cevap="C", beceri="hata bulma"))

# 11 K11 yakınsak · zor
S.append(q("görselli", "zor", "K11",
 "Şemada Paris Barış Konferansı'nda yaşanan bazı gelişmeler ve bir öğrencinin bunlardan çıkardığı sonuç verilmiştir.\n\n<b>Öğrencinin vardığı sonucu en güçlü biçimde destekleyen kanıt aşağıdakilerden hangisidir?</b>",
 ["Savaş sırasında gizli antlaşmalarla kararlaştırılan bölgelerin işgal edilmeye başlanması", "Osmanlı ordusunun Mondros'tan önce bazı cephelerde yenilmesi",
  "Halide Edip'in Sultanahmet mitinginde konuşması", "Mustafa Kemal'in İstanbul'a gelmesi"],
 ["İlgisiz kanıt: Bu, konferanstan önceki savaş dönemiyle ilgilidir.", "İlgisiz kanıt: Bu, halkın tepkisidir.", "İlgisiz kanıt: Bu, paylaşım planını göstermez."],
 "Paris Barış Konferansı'nda İtilaf devletleri gizli antlaşmalarla paylaştıkları bölgeleri ele geçirmeye yönelmiştir.", "Gizli antlaşmadaki bölgelerin işgali → paylaşım sürüyor.",
 g=("ust", "V11", PAR, [], 32), kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 12 H1 Nutuk · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde rıhtımdan işgal gemilerini izleyen bir figür ile Mustafa Kemal'in Nutuk'un başında 1919'daki durumu anlattığı sözlerden bir bölüm verilmiştir.\n\n"
 "<b>Bu sözlere göre Mustafa Kemal'in Mondros'u değerlendirişi ile ilgili aşağıdakilerden hangisi söylenebilir?</b>",
 ["Mondros'u, savaştaki yenilginin sonucu olarak imzalanan ve ağır şartlar taşıyan bir ateşkes olarak görmüştür.",
  "Mondros'u, Osmanlı Devleti'nin çıkarlarını koruyan dengeli bir antlaşma olarak görmüştür.",
  "Mondros'un şartlarının hafif olduğunu ve kolayca uygulanabileceğini düşünmüştür.",
  "Osmanlı ordusunun savaştan güçlenerek çıktığını vurgulamıştır."],
 ["Ters bilgi: Şartların ağır olduğu vurgulanır.", "Ters bilgi: Sözlerde “şartları ağır” denmektedir.", "Ters bilgi: Ordunun zedelendiği belirtilir."],
 "Mustafa Kemal Nutuk'ta Mondros'un ağır şartlar taşıdığını ve ordunun her tarafta zedelendiğini belirtmiştir.", "Mağlup + zedelenmiş ordu + ağır mütareke.",
 g=("ust", "V25", ["“Osmanlı ordusu her tarafta zedelenmiş, şartları ağır bir mütareke imzalanmıştı.” (Nutuk)"], [], 38), beceri="kaynak yorumlama"))

O = [
 oy("Grafikte 1919'da kurulan bazı millî cemiyet şubelerinin bölgelere göre sayısı temsilî olarak verilmiştir.",
    [("Grafiğe göre en çok şubenin kurulduğu bölgeyi yazınız.", 5, "Batı Anadolu (12 şube)."),
     ("Bu bölgede şube sayısının fazla olmasının nedenini açıklayınız.", 10, "Bölge İzmir'in Yunanlarca işgaliyle doğrudan tehlikeyle karşılaştı; halk hızla örgütlenerek direnişe hazırlandı.")],
    g=("bar", "Millî cemiyet şubeleri (temsilî)", BOL[0], BOL[1], "şube")),
 oy("Şemada Paris Barış Konferansı'nda yaşanan bazı gelişmeler ve bunların sonucu verilmiştir.",
    [("Paris Barış Konferansı'nın toplandığı tarihi yazınız.", 5, "18 Ocak 1919."),
     ("Konferansta Wilson İlkeleri'ne uyulmamasının Türk halkının tutumuna etkisini açıklayınız.", 10, "Halk İtilaf devletlerinin adaletine güvenilemeyeceğini anladı; manda düşüncesi zayıfladı, millî direniş anlayışı güçlendi.")],
    g=("ust", "V11", PAR, [], 32)),
 oy("Mustafa Kemal Nutuk'ta 1919'daki durumu “Osmanlı ordusu her tarafta zedelenmiş, şartları ağır bir mütareke imzalanmıştı.” sözleriyle anlatır.",
    [("Sözde geçen mütarekenin adını yazınız.", 5, "Mondros Ateşkes Antlaşması (Mütarekesi)."),
     ("Mondros'un ağır şartlarına karşı Osmanlı yönetimi, Mustafa Kemal ve halkın tutumlarını karşılaştırınız.", 10, "Yönetim İtilaf ile iyi geçinip şartlara uydu; Mustafa Kemal haksız uygulamalara karşı çıkıp orduyu korumaya çalıştı; halk cemiyetler, mitingler ve silahlı direnişle tepki gösterdi.")]),
]
if __name__ == "__main__": set_kaydet("3", 11, S, O, tohum=0)
