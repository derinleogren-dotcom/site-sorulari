import sys; sys.path.insert(0, "/home/claude/fw/standart/araclar")
from hv import *
import gkit as G
from grafik import Grafik, Y_
KL = "ITA811/T04"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
S = []

# 1 venn · orta
b, h = G.venn("Tanzimat Fermanı (1839)", "Islahat Fermanı (1856)",
              ["Herkesin can, mal ve namus güvenliği sağlanacak."], ["?"],
              ["Gayrimüslimler memur olabilecek, okul ve kilise açabilecek."])
G.save(g / "1.svg", b, h)
S.append(Q(1, "görselli", "orta", "şema",
 "Yukarıdaki şemada Osmanlı Devleti'nin 19. yüzyılda ilan ettiği iki fermanın kendine özgü birer özelliği yazılmış, iki fermanın ortak "
 "özelliğinin yazılacağı kesişim bölümü ise boş bırakılmıştır.\n\n<b>Şemadaki “?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Halkın seçtiği temsilcilerden oluşan bir meclisin açılmasını sağlamıştır.",
  "Avrupa devletlerinin Osmanlı'nın iç işlerine karışmasını önlemeyi amaçlamıştır.",
  "Padişahın yetkilerini bir anayasa ile sınırlandırmıştır.",
  "Osmanlı Devleti'nin dış borçlarını ödemek için ilan edilmiştir."],
 "B", "Tanzimat ve Islahat fermanlarının ortak amacı, Avrupa'nın müdahalesini önleyip devletin dağılmasını engellemektir.",
 "Kesişime iki fermanın ortak özelliği yazılır: Avrupa müdahalesini önleme.", "Cevap B.",
 {"A": "Karıştırılan kavram: Meclis 1876'da Kanun-i Esasi ile açılmıştır.",
  "C": "Karıştırılan kavram: Anayasa 1876'da ilan edilmiştir.",
  "D": "Karıştırılan kavram: Fermanlar borçla ilgili değildir; ilk borç 1854'tedir."},
 beceri="karşılaştırma", cizim=ciz("küme şeması", "İki kesişen küme; kesişim boş."), gorsel="gorseller/1.svg"))

# 2 sütun grafiği (yaklaşık) · orta
gr = Grafik((0, 4), (0, 250), "Yıl", "Toplam dış borç (milyon sterlin, yaklaşık)", yt=[(y, str(y)) for y in range(0, 251, 50)], W=330, H=225, altb=40)
for i, (k, v) in enumerate([("1854", 3), ("1860", 25), ("1870", 120), ("1875", 200)]):
    x = gr.X(i + .5) - 18
    gr.on += f'<rect x="{x:.1f}" y="{gr.Y(v):.1f}" width="36" height="{gr.b[3]-gr.Y(v):.1f}" fill="#8cc3ea" stroke="#0b6fb8" stroke-width="1"/>'
    gr.yazi += Y_(x + 18, gr.Y(v) - 5, str(v), 10.5, kalin=True) + Y_(gr.X(i + .5), gr.b[3] + 14.5, k, 10.5)
open(g / "2.svg", "w").write(gr.svg("sütun grafiği").replace('<svg class="g"', '<svg xmlns="http://www.w3.org/2000/svg" class="g"', 1))
S.append(Q(2, "grafikli", "kolay", "grafik",
 "Osmanlı Devleti ilk dış borcunu Kırım Savaşı sırasında, 1854 yılında aldı. Yukarıdaki grafikte, devletin toplam dış borcunun sonraki "
 "yıllarda nasıl değiştiği yaklaşık değerlerle gösterilmiştir. 1875 yılında devlet, borçların faizini bile ödeyemeyeceğini açıkladı.\n\n"
 "Öğretmen, sürecin nasıl sonuçlandığını göstermek için grafiğin yanına 1881 yılına ait bir not eklemek istemektedir.\n\n"
 "<b>Öğretmenin ekleyeceği not aşağıdakilerden hangisi olmalıdır?</b>",
 ["Avrupalı alacaklıların temsilcilerinden oluşan Düyun-ı Umumiye İdaresi kurulmuştur.",
  "Gayrimüslimlere yeni haklar tanıyan Islahat Fermanı ilan edilmiştir.",
  "Yabancı tüccarlara tanınan kapitülasyonlar tamamen kaldırılmıştır.",
  "Osmanlı Devleti'nde makineli üretim yapan büyük fabrikalar yaygınlaşmıştır."],
 "A", "Ödenemeyen borçlar nedeniyle 1881'de Düyun-ı Umumiye İdaresi kurulmuş, bazı gelirler alacaklılara bırakılmıştır.",
 "Borç 3'ten 200'e çıkıyor; 1875'te ödeme durduruluyor.", "Sonuç Düyun-ı Umumiye'dir. Cevap A.",
 {"B": "Kronoloji: Islahat Fermanı 1856'dadır ve borçla ilgili değildir.",
  "C": "Kronoloji: Kapitülasyonlar 1923'te Lozan'da kaldırılmıştır.",
  "D": "Kavram yanılgısı: Borçlar sanayileşmeye harcanmamış, Osmanlı sanayileşememiştir."},
 beceri="grafik yorumlama", cizim=ciz("sütun grafiği", "1854 3, 1860 25, 1870 120, 1875 200 (yaklaşık).", "grafik.py"), gorsel="gorseller/2.svg"))

# 3 kartlar · kolay
b, h = G.kartlar([("Deniz", "Vatanı sevmek imandandır. Vatan için çalışan her vatandaş özgür olmalıdır.", 1),
                  ("Arda", "Padişah tek başına karar vermemeli; halkın seçtiği vekillerden oluşan bir meclis kurulmalıdır.", 0)])
G.save(g / "3.svg", b, h)
S.append(Q(3, "bağlam", "kolay", "şema",
 "Okulun tarih şenliğinde Deniz ve Arda, 19. yüzyılın ikinci yarısında yaşamış Genç Osmanlılar adlı aydın grubunun üyelerini "
 "canlandırmıştır. Öğrencilerin canlandırma sırasında söyledikleri yukarıda verilmiştir.\n\n"
 "<b>Buna göre Genç Osmanlıların ülke yönetimi için önerdiği yönetim biçimi aşağıdakilerden hangisidir?</b>",
 ["Mutlak monarşi", "Meşrutiyet", "Cumhuriyet", "Teokrasi"],
 "B", "Genç Osmanlılar, padişahın yanında halkın seçtiği meclisin bulunduğu meşrutiyeti savunmuştur.",
 "Padişah var ama tek başına karar vermiyor + seçilmiş meclis = meşrutiyet.", "Cevap B.",
 {"A": "Ters ilişki: Mutlak monarşide padişah tek başına karar verir.",
  "C": "Kavram yanılgısı: Padişah yönetimde kalmaktadır; cumhuriyette hükümdar yoktur.",
  "D": "Karıştırılan kavram: Teokrasi din kurallarına dayalı yönetimdir; kartlarda meclis önerilmektedir."},
 baglam=True, beceri="kavram tanıma", cizim=ciz("görüş kartları", "İki öğrenci figürü ve balon."), gorsel="gorseller/3.svg"))

# 4 öncüllü metin · zor
S.append(Q(4, "öncüllü", "zor", "metin",
 "19. yüzyılın başında Anadolu ve Rumeli'de ayan denilen yerel güçler, kendi askerlerini besleyecek kadar güçlenmişti. II. Mahmut, "
 "1808'de bu ayanlarla Sened-i İttifak adlı bir belge imzaladı. Belgeye göre ayanlar padişaha sadık kalacak, padişah da ayanların "
 "haklarını ve topraklarını tanıyacaktı.\n\n"
 "Buna göre,\nI. Padişahın yetkileri ilk kez yazılı bir belgeyle sınırlandırılmıştır.\n"
 "II. Halk, seçtiği temsilciler aracılığıyla yönetime katılmıştır.\n"
 "III. Bu dönemde merkezî otorite zayıflamıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız II", "I ve III", "II ve III"],
 "C", "Sened-i İttifak padişahın yetkilerini ilk kez sınırlayan belgedir; ayanların gücü merkezî otoritenin zayıflığını gösterir.",
 "Padişah ayanların haklarını tanıyor → yetki sınırı (I). Ayan kendi askerini besliyor → merkez zayıf (III). Ayan seçilmiş halk temsilcisi değil (II).",
 "I ve III. Cevap C.",
 {"A": "Eksik adım: Ayanların güçlenmesinin merkezin zayıflığı olduğu görülmemiş.",
  "B": "Kavram yanılgısı: Ayanlar halkın seçtiği temsilciler değildir.",
  "D": "Kavram yanılgısı: II yanlıştır; I göz ardı edilmiş."}, kok_tipi="öncüllü"))

# 5 zaman şeridi + uzun şıklı · orta
b, h = G.zaman([("1831", "İlk resmî gazete Takvim-i Vekayi yayımlandı."), ("1860", "İlk özel gazete Tercüman-ı Ahval çıkarıldı."),
                ("1862", "Şinasi, Tasvir-i Efkâr gazetesini kurdu."), ("1908", "II. Meşrutiyet'le sansür kalktı; yüzlerce yeni gazete ve dergi çıktı.")])
G.save(g / "5.svg", b, h)
S.append(Q(5, "görselli", "orta", "şema",
 "Yukarıdaki zaman şeridinde Osmanlı Devleti'nde basın hayatıyla ilgili bazı gelişmeler verilmiştir. Bu şeride bakan bir öğrenci şu yargıları yazmıştır:\n\n"
 "• Osmanlı Devleti'nde gazetecilik, devletin resmî yayınıyla başlamıştır.\n"
 "• II. Meşrutiyet'ten önce basın üzerinde devlet denetimi vardı.\n"
 "• İlk özel gazete, Tanzimat Fermanı ilan edilmeden önce çıkarılmıştır.\n\n"
 "<b>Yargılar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D - D - Y", "D - Y - D", "Y - D - Y", "D - D - D"],
 "A", "Osmanlı basını resmî gazeteyle başlamış; Tanzimat (1839) sonrasında özel gazeteler çıkmış; 1908'de sansür kalkmıştır.",
 "1 D (1831 resmî). 2 D ('sansür kalktı' → öncesinde sansür vardı). 3 Y (1860, Tanzimat 1839'dan sonra).", "Cevap A.",
 {"B": "Eksik adım: 'Sansür kalktı' ifadesinden önceki baskı çıkarılamamış.",
  "C": "Veri okuma: İlk gazete resmî gazetedir.", "D": "Kronoloji: Tanzimat Fermanı 1839'da, ilk özel gazeteden önce ilan edilmiştir."},
 beceri="değerlendirme", mantik="K9", cizim=ciz("zaman şeridi", "1831, 1860, 1862, 1908 basın gelişmeleri."), gorsel="gorseller/5.svg"))

# 6 akış · zor
b, h = G.akis(["Milliyetçilik fikrinin etkisiyle İtalya (1870) ve Almanya (1871) siyasi birliklerini kurdu.",
               "Sanayileşen Almanya, ham madde ve pazar bulmak için sömürge arayışına girdi.",
               "Ancak Afrika ve Asya'nın büyük bölümü İngiltere ile Fransa tarafından çoktan paylaşılmıştı.", "?"])
G.save(g / "6.svg", b, h)
S.append(Q(6, "görselli", "zor", "şema",
 "Yukarıdaki akış şemasında 19. yüzyılın sonlarında Avrupa'da yaşanan bazı gelişmeler sıralanmış, bu gelişmelerin Osmanlı Devleti'ne "
 "yansıyan sonucu ise boş bırakılmıştır.\n\n<b>Akış şemasındaki “?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Almanya, Osmanlı Devleti ile yakınlaşarak Bağdat Demiryolu gibi projelerle Osmanlı topraklarında ekonomik nüfuz kurmaya çalıştı.",
  "Almanya, Balkanlardaki Slav halkları Osmanlı Devleti'ne karşı ayaklandırarak Panslavizm politikasını uygulamaya başladı.",
  "Almanya, Hindistan yolunu güvence altına almak için Osmanlı Devleti'nin Mısır topraklarını işgal etti.",
  "Almanya, Osmanlı Devleti'nin Kuzey Afrika'daki Trablusgarp topraklarına saldırarak bölgeyi sömürgesi hâline getirdi."],
 "A", "Sömürge yarışına geç katılan Almanya, Osmanlı ile yakınlaşarak ekonomik nüfuz (Bağdat Demiryolu) kurmaya yönelmiştir.",
 "Sömürge alanı kalmayan Almanya → Osmanlı'ya dostça yaklaşıp ekonomik nüfuz.", "Cevap A.",
 {"B": "Karıştırılan kavram: Panslavizm Rusya'nın politikasıdır.",
  "C": "Karıştırılan kavram: Mısır'ı 1882'de Hindistan yolu için İngiltere işgal etmiştir.",
  "D": "Karıştırılan kavram: Trablusgarp'ı 1911'de İtalya işgal etmiştir."},
 beceri="neden-sonuç", cizim=ciz("akış şeması", "4 basamak; son basamak boş."), gorsel="gorseller/6.svg"))

# 7 hata bulma · kolay
b, h = G.numarali("Kapitülasyonlar (Arda'nın notları)", ["Başlangıçta dost devletlere iyi niyet göstergesi olarak verildi.",
    "1740'ta sürekli hâle getirilerek her padişah döneminde geçerli oldu.", "Yabancı tüccarlara vergi ve gümrük ayrıcalığı sağladı.",
    "1856'da ilan edilen Islahat Fermanı ile tamamen kaldırıldı."])
G.save(g / "7.svg", b, h)
S.append(Q(7, "görselli", "kolay", "şema",
 "Arda, Osmanlı Devleti'nin ekonomisini zayıflatan kapitülasyonlar hakkında yukarıdaki notları hazırlamıştır. Öğretmeni notları "
 "incelediğinde bilgilerden birinin hatalı olduğunu söylemiştir.\n\n<b>Arda'nın notlarındaki numaralı bilgilerden hangisi hatalıdır?</b>",
 ["1", "2", "3", "4"],
 "D", "Kapitülasyonlar 1923'te Lozan Antlaşması ile kaldırılmıştır.",
 "1, 2, 3 doğru. 4: Islahat Fermanı gayrimüslimlere hak tanır, kapitülasyonları kaldırmaz.", "Cevap D.",
 {"A": "Kavram yanılgısı: Kapitülasyonların başta dostluk için verildiği bilinmiyor.",
  "B": "Kavram yanılgısı: 1740'ta sürekli hâle getirildiği bilinmiyor.",
  "C": "Kavram yanılgısı: Kapitülasyonların ticari ayrıcalık olduğu bilinmiyor."},
 beceri="hata bulma", mantik="K10", cizim=ciz("numaralı not kartı", "Başlık + 4 numaralı bilgi."), gorsel="gorseller/7.svg"))

# 8 resim (Gemini) · orta
S.append(Q(8, "görselli", "orta", "resim",
 "Yukarıdaki görselde 1789 yılında Paris'te halkın, kralın sınırsız gücünün simgesi sayılan Bastil Hapishanesi'ne saldırısı canlandırılmıştır. "
 "Bu olayla başlayan Fransız İhtilali'nin ortaya çıkardığı fikirler kısa sürede bütün Avrupa'ya yayılmıştır.\n\n"
 "<b>Görselde canlandırılan olayla başlayan sürecin ardından Avrupa'da “mutlak krallıkların gücü” ile “çok uluslu imparatorlukların birliği” nasıl değişmiştir?</b>",
 ["Mutlak krallıkların gücü arttı; imparatorlukların birliği güçlendi.", "Mutlak krallıkların gücü arttı; imparatorlukların birliği zayıfladı.",
  "Mutlak krallıkların gücü azaldı; imparatorlukların birliği zayıfladı.", "Mutlak krallıkların gücü azaldı; imparatorlukların birliği güçlendi."],
 "C", "Fransız İhtilali egemenliğin millete ait olduğu fikriyle mutlak krallıkları, milliyetçilikle çok uluslu imparatorlukları sarsmıştır.",
 "Egemenlik millete → mutlak krallık zayıflar. Milliyetçilik → çok uluslu yapı parçalanır.", "Cevap C.",
 {"A": "Ters ilişki: İki nicelik de ters yönde verilmiş.",
  "B": "Ters ilişki: İhtilal kralların sınırsız gücüne karşı yapılmıştır.",
  "D": "Ters ilişki: Milliyetçilik çok uluslu yapıları parçalamıştır."},
 beceri="neden-sonuç", mantik="K5",
 cizim=ciz("resim", "1789 Bastil baskını: kale kapısında kalabalık, bayraklar (yazısız). Kaynak istem: gemini_kuyruk/inkilap/ITA811_T04_08.txt",
 "Gemini (yazısız)", durum="bekliyor"), gorsel="gorseller/8.svg"))

# 9 D/Y düzeltme · orta
S.append(Q(9, "öncüllü", "orta", "tablo",
 "20. yüzyılın başında Avrupa'nın büyük devletleri, Osmanlı Devleti'ne yönelik farklı politikalar izliyordu. Öğretmen, bu politikalarla "
 "ilgili yargıları tabloda vermiş, Elif de her yargıyı doğru (D) ya da yanlış (Y) olarak işaretlemiştir.\n\n"
 "<b>Elif hangi yargılarda yanlış işaretleme yapmıştır?</b>",
 ["Yalnız I", "Yalnız II", "I ve III", "II ve III"],
 "D", "Rusya Panslavizm ve sıcak denizler, İngiltere Hindistan yolu, Almanya ekonomik nüfuz politikası izlemiştir.",
 "I doğru, Elif D → doğru işaret. II doğru, Elif Y → hatalı. III yanlış (Panslavizm Rusya'nın), Elif D → hatalı.", "Cevap D.",
 {"A": "Kavram yanılgısı: I doğru bir yargıdır ve doğru işaretlenmiştir.",
  "B": "Eksik adım: III'teki Panslavizm'in Rusya'ya ait olduğu görülmemiş.",
  "C": "Kavram yanılgısı: I doğru işaretlenmiştir; II gözden kaçmıştır."},
 beceri="değerlendirme", kok_tipi="olumlu", mantik="K9",
 tablo={"baslik": ["", "Yargı", "Elif'in işareti"],
        "satirlar": [["I", "Rusya, Balkanlardaki Slavları kışkırtarak sıcak denizlere inmek istemiştir.", "D"],
                     ["II", "İngiltere, Hindistan'a giden ticaret yolunun güvenliğini önemsemiştir.", "Y"],
                     ["III", "Almanya, Balkanlardaki Slavları birleştirerek Osmanlı'ya karşı ayaklandırmıştır.", "D"]]}))

# 10 metin bağlam + uzun şıklı · zor
S.append(Q(10, "bağlam + uzun şıklı", "zor", "metin",
 "Temmuz 1908'de II. Meşrutiyet'in ilan edilmesi İstanbul'da büyük sevinçle karşılandı. Ancak birkaç ay içinde art arda kötü haberler geldi: "
 "Ekim 1908'de Bulgaristan bağımsızlığını ilan etti, Avusturya-Macaristan aynı günlerde Bosna-Hersek'i kendi topraklarına kattığını duyurdu, "
 "Girit de Yunanistan'a bağlandığını açıkladı.\n\n<b>Bu gelişmelerden hareketle aşağıdaki yargılardan hangisine ulaşılabilir?</b>",
 ["Meşrutiyet'in ilanı, Osmanlı Devleti'nin içinde bulunduğu karışıklıktan yararlanmak isteyen devletlerin toprak koparmasını tek başına engelleyememiştir.",
  "Bu toprak kayıplarının temel nedeni, Osmanlı Devleti'nin sanayileşerek Balkanlarda kendi sömürgelerini kurmak istemesine Avrupa'nın tepki göstermesidir.",
  "Bulgaristan, Bosna-Hersek ve Girit'te yaşanan gelişmeler, Osmanlı Devleti'nin Trablusgarp Savaşı'nda İtalya'ya yenilmesinin doğrudan sonucudur.",
  "Avrupa devletleri, Osmanlı'da meşrutiyetin ilan edilmesini Fransız İhtilali'nin ilkelerine aykırı bulduğu için bu bölgelerin ayrılmasını desteklemiştir."],
 "A", "II. Meşrutiyet, Osmanlı'nın dağılmasını durduramamış; iç karışıklık dönemlerinde toprak kayıpları sürmüştür.",
 "Meşrutiyet ilanından birkaç ay sonra üç bölge elden çıkıyor.", "Cevap A.",
 {"B": "Kavram yanılgısı: Osmanlı sanayileşememiş, sömürge kurma girişimi olmamıştır.",
  "C": "Kronoloji: Trablusgarp Savaşı 1911'de, bu gelişmelerden sonra başlamıştır.",
  "D": "Ters ilişki: Meşrutiyet, Fransız İhtilali'nin yaydığı fikirlerle uyumludur."}, baglam=True))

# 11 metin olumsuz · kolay
S.append(Q(11, "bağlam", "kolay", "metin",
 "1769'da James Watt'ın geliştirdiği buhar makinesi, önce İngiltere'deki dokuma fabrikalarında kullanılmaya başlandı. Makineler, yüzlerce "
 "işçinin elle yapabileceği işi kısa sürede yapıyordu. Kısa süre sonra buhar gücüyle çalışan lokomotifler ve gemiler de üretildi; ham madde "
 "ve mallar uzak yerlere daha hızlı taşınmaya başlandı.\n\n<b>Bu metne göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
 ["Üretimde makine gücü kullanılmaya başlanmıştır.", "Ulaşım araçlarında yeni bir enerji kaynağı kullanılmıştır.",
  "Kısa sürede daha fazla ürün elde edilmiştir.", "Buhar makinesi ilk olarak tarım alanında kullanılmıştır."],
 "D", "Sanayi İnkılabı buhar makinesinin üretim ve ulaşımda kullanılmasıyla başlamıştır.",
 "Metne göre buhar makinesi önce dokuma fabrikalarında kullanılmıştır.", "Cevap D.",
 {"A": "Doğru yargı.", "B": "Doğru yargı: lokomotif ve gemi.", "C": "Doğru yargı: yüzlerce işçinin işini kısa sürede yapıyor."},
 kok_tipi="olumsuz", baglam=True, beceri="metin yorumlama"))

# 12 iki daire grafik · zor
p1, h1 = G.pasta("İhracat (satılan)", [("Tarım ürünü ve ham madde", 80, 2), ("Mamul (işlenmiş) mal", 20, 1)])
p2, h2 = G.pasta("İthalat (alınan)", [("Tarım ürünü ve ham madde", 25, 2), ("Mamul (işlenmiş) mal", 75, 1)])
G.save(g / "12.svg", p1 + f'<g transform="translate(200,0)">{p2}</g>', max(h1, h2) + 4)
S.append(Q(12, "grafikli", "zor", "grafik",
 "Yukarıdaki temsilî daire grafiklerde 20. yüzyılın başında Osmanlı Devleti'nin dış ticaretinde sattığı ve satın aldığı ürünlerin türlerine göre dağılımı gösterilmiştir.\n\n"
 "<b>Grafiklerdeki durumun temel nedeni aşağıdakilerden hangisidir?</b>",
 ["Osmanlı Devleti'nin Sanayi İnkılabı'nı gerçekleştiremeyip Avrupa'nın ham madde kaynağı ve pazarı hâline gelmesi",
  "Osmanlı Devleti'nin kapitülasyonları kaldırarak yerli üreticiyi yabancı mallara karşı koruması",
  "Osmanlı Devleti'nin Avrupa'dan makine alıp kurduğu fabrikalarda tarım ürünlerini işleyerek satması",
  "Avrupa'da tarımın gelişmesiyle Avrupa devletlerinin Osmanlı'dan tarım ürünü almayı bırakması"],
 "A", "Sanayileşemeyen Osmanlı, ham madde satıp mamul mal alan açık pazara dönüşmüştür.",
 "İhracatın %80'i ham madde, ithalatın %75'i mamul mal.", "Cevap A.",
 {"B": "Kronoloji: Kapitülasyonlar 1923'te kaldırılmıştır; ithalatta mamul mal ağırdır.",
  "C": "Ters ilişki: İhracatın büyük bölümü işlenmemiş ham maddedir.",
  "D": "Veri okuma: İhracatın %80'i tarım ürünü ve ham maddedir; Avrupa almaya devam ediyor."},
 beceri="grafik yorumlama", cizim=ciz("daire grafiği", "İhracat: ham madde %80, mamul %20; ithalat: ham madde %25, mamul %75 (temsilî)."),
 gorsel="gorseller/12.svg"))

# 13 sıralama · orta
b, h = G.olay_kartlari(["Islahat Fermanı ilan edildi.", "Sened-i İttifak imzalandı.", "Tanzimat Fermanı ilan edildi.", "Düyun-ı Umumiye İdaresi kuruldu."])
G.save(g / "13.svg", b, h)
S.append(Q(13, "görselli", "orta", "şema",
 "Tarih kulübü, Osmanlı Devleti'nin 19. yüzyılda yaşadığı bazı gelişmeleri yukarıdaki kartlara yazmış, ancak kartları karışık sırayla panoya asmıştır.\n\n"
 "<b>Kartlardaki gelişmelerin eskiden yeniye doğru sıralanışı aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["II - III - I - IV", "III - II - I - IV", "II - I - III - IV", "III - I - IV - II"],
 "A", "Sened-i İttifak 1808, Tanzimat 1839, Islahat 1856, Düyun-ı Umumiye 1881.",
 "II (1808) → III (1839) → I (1856) → IV (1881).", "Cevap A.",
 {"B": "Kronoloji: Sened-i İttifak Tanzimat'tan öncedir.", "C": "Kronoloji: Tanzimat Islahat'tan öncedir.",
  "D": "Kronoloji: Sened-i İttifak 1808'dedir; en eski gelişmedir."},
 beceri="kronoloji", mantik="K7", cizim=ciz("olay kartları", "Tarihsiz 4 olay kartı I–IV."), gorsel="gorseller/13.svg"))

for n, h in [(2, "D"), (10, "D"), (6, "B"), (1, "A"), (12, "B"), (11, "C")]: tasi(S[n-1], h)
M = {1: "K8", 2: "Tip3k", 3: "K13", 4: "K1", 6: "K8", 10: "K2", 11: "K3", 12: "K2"}
for q in S: q.setdefault("mantik", M.get(q["no"]))
set_yaz(KL, "İTA.8.1.1", "Avrupa'daki Gelişmeler ve Osmanlı", 4, S, eski=True)
