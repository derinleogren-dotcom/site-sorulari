import sys; sys.path.insert(0, "/home/claude/fw/standart/araclar")
from hv import *
import gkit as G
KL = "ITA811/T02"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
S = []

# 1 akış şeması · kolay
b, h = G.akis(["1789 Fransız İhtilali ile milliyetçilik fikri ortaya çıktı.",
               "Bu fikir, farklı milletlerin bir arada yaşadığı imparatorluklara yayıldı.",
               "?",
               "Osmanlı Devleti, Balkanlarda toprak kaybetmeye başladı."])
G.save(g / "1.svg", b, h)
S.append(Q(1, "görselli", "kolay", "şema",
 "Fransız İhtilali'nin ortaya çıkardığı fikirler, yalnızca Fransa'yı değil, farklı dinlerden ve dillerden toplulukları yöneten "
 "büyük imparatorlukları da etkiledi. Bir öğrenci, bu etkinin Osmanlı Devleti'ne ulaşma sürecini yukarıdaki akış şemasıyla göstermiş, "
 "ancak bir basamağı boş bırakmıştır.\n\n<b>Buna göre akış şemasındaki “?” ile gösterilen basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Avrupa devletleri, ham madde bulmak için Asya ve Afrika'da sömürge yarışına girdi.",
  "Osmanlı Devleti'ndeki farklı milletler, bağımsız devlet kurmak için isyan etti.",
  "Osmanlı Devleti'nde dokuma tezgâhlarının yerini büyük fabrikalar aldı.",
  "Osmanlı Devleti, halkın seçtiği temsilcilerden oluşan bir meclis açtı."],
 "B", "Milliyetçilik, çok uluslu devletlerde bağımsızlık isyanlarına yol açmıştır.",
 "Şemada milliyetçiliğin yayılması ile toprak kaybı arasında eksik halka: azınlık isyanları.",
 "Boş basamak, milliyetçiliğin toprak kaybına dönüştüğü isyanlardır. Cevap B.",
 {"A": "Karıştırılan kavram: Sömürge yarışı Sanayi İnkılabı'nın sonucudur.",
  "C": "Ters ilişki: Osmanlı'da fabrikalaşma olmamış, el tezgâhları gerilemiştir.",
  "D": "Doğru ama ilgisiz: Meclis açılması bir çözüm arayışıdır, toprak kaybına yol açmaz."},
 beceri="neden-sonuç", cizim=ciz("akış şeması", "Dört basamaklı akış; 3. basamak boş."), gorsel="gorseller/1.svg"))

# 2 grafik (temsilî) · orta
from grafik import Grafik, Y_
gr = Grafik((0, 4), (0, 100), "Yıl", "Miktar (temsilî)", yt=[(y, str(y)) for y in range(0, 101, 20)], W=340, H=225, altb=40)
gr.egri([(0.5, 95), (1.5, 70), (2.5, 42), (3.5, 25)], "kirmizi", isaret="daire")
gr.egri([(0.5, 10), (1.5, 32), (2.5, 60), (3.5, 82)], "mavi", isaret="kare", kes="kesik")
for i, k in enumerate(["1820", "1840", "1860", "1880"]): gr.yazi += Y_(gr.X(i + .5), gr.b[3] + 14.5, k, 10.5)
gr.on += '<rect x="186" y="20" width="11" height="3" fill="#c8201a"/><rect x="186" y="36" width="11" height="3" fill="#0b6fb8"/>'
gr.yazi += Y_(201, 26, "Yerli dokuma tezgâhı sayısı", 10, "start") + Y_(201, 42, "Avrupa'dan gelen kumaş", 10, "start")
open(g / "2.svg", "w").write(gr.svg("çizgi grafiği").replace('<svg class="g"', '<svg xmlns="http://www.w3.org/2000/svg" class="g"', 1))
S.append(Q(2, "grafikli", "orta", "grafik",
 "Bir tarih kulübü, 19. yüzyılda Bursa ve çevresindeki dokuma üretimini araştırmış, bulgularını temsilî bir çizgi grafiğe dönüştürmüştür. "
 "Grafikte, bölgedeki yerli dokuma tezgâhlarının sayısı ile Avrupa'dan getirilen kumaş miktarının yıllara göre değişimi gösterilmiştir.\n\n"
 "<b>Tarih kulübü bu grafiği aşağıdaki araştırma sorularından hangisine kanıt olarak kullanmalıdır?</b>",
 ["Fransız İhtilali'nin yaydığı fikirler Balkan milletlerini nasıl etkiledi?",
  "Osmanlı Devleti meşrutiyet yönetimine neden geçti?",
  "Osmanlı Devleti ilk dış borcunu neden aldı?",
  "Sanayi İnkılabı Osmanlı'daki yerli üretimi nasıl etkiledi?"],
 "D", "Sanayi İnkılabı'ndan sonra fabrikada seri üretilen ucuz mallar Osmanlı el sanatlarını geriletmiştir.",
 "Tezgâh sayısı azalırken Avrupa kumaşı artıyor: yerli üretim ithal mala yenik düşüyor.",
 "Grafik, Sanayi İnkılabı'nın yerli üretime etkisini gösterir. Cevap D.",
 {"A": "Karıştırılan kavram: Milliyetçilik siyasi bir konudur; grafik üretim verisi içerir.",
  "B": "Doğru ama ilgisiz: Grafikte yönetim biçimiyle ilgili veri yoktur.",
  "C": "Kapsam: Grafikte borç verisi yoktur; yalnızca üretim ve ithalat vardır."},
 beceri="karar verme", mantik="Tip3k", cizim=ciz("çizgi grafiği", "1820–1880 temsilî iki çizgi: tezgâh 95→25, ithal kumaş 10→82.", "grafik.py"),
 gorsel="gorseller/2.svg"))

# 3 öncüllü metin · orta
S.append(Q(3, "öncüllü", "orta", "metin",
 "1839 yılında Gülhane Parkı'nda okunan Tanzimat Fermanı ile şu ilkeler duyurulmuştur:\n"
 "• Bütün halkın can, mal ve namus güvenliği devletin güvencesi altında olacaktır.\n"
 "• Vergiler, herkesin gelirine göre adil biçimde toplanacaktır.\n"
 "• Hiç kimse mahkemede yargılanmadan cezalandırılmayacaktır.\n"
 "• Bu ilkeler, din farkı gözetilmeden bütün tebaaya uygulanacaktır.\n\n"
 "Ferman, padişahın da bu kurallara uyacağına söz vermesiyle sona ermiştir.\n\n"
 "Buna göre,\nI. Kanunların üstünlüğü anlayışına doğru önemli bir adım atılmıştır.\n"
 "II. Halk, seçtiği temsilcilerle ülke yönetimine katılma hakkı kazanmıştır.\n"
 "III. Müslüman ve gayrimüslim halk kanun önünde eşit sayılmıştır.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "Yalnız II", "I ve III", "II ve III"],
 "C", "Tanzimat Fermanı hukukun üstünlüğü ve kanun önünde eşitlik ilkelerini getirmiştir; meclis 1876'da açılmıştır.",
 "Padişahın kurallara uyma sözü → kanun üstünlüğü (I). Din farkı gözetmeme → eşitlik (III). Seçim ve meclis yok (II).",
 "I ve III'e ulaşılır. Cevap C.",
 {"A": "Eksik adım: Din farkı gözetilmemesinin eşitlik anlamına geldiği görülmemiş.",
  "B": "Karıştırılan kavram: Yönetime katılma Kanun-i Esasi (1876) ile gelmiştir.",
  "D": "Karıştırılan kavram: Tanzimat ile I. Meşrutiyet karıştırılmış."},
 kok_tipi="öncüllü"))

# 4 Tip3d düzeltme · zor
S.append(Q(4, "bağlam", "zor", "metin",
 "Zeynep, aile büyüklerinden dinlediği bir hikâyeyi sınıfta şöyle anlatmıştır: “Büyük dedemin ailesi, <u>Trablusgarp Savaşı'ndan sonra</u> Tuna kıyısındaki "
 "köyünden ayrılmak zorunda kalmış. Köyleri yeni kurulan bir devletin sınırları içinde kalınca binlerce aile gibi onlar da yanlarına alabildikleri "
 "kadar eşyayla yola çıkmış. Dedem, yola çıktıklarında Osmanlı'da ilk anayasanın ilan edilmesinin üzerinden henüz iki yıl geçtiğini anlatırmış. "
 "Aylarca süren yolculuktan sonra Eskişehir'e yerleşmişler.”\n\n"
 "Öğretmen, Zeynep'in anlatımındaki altı çizili bölümün tarihsel olarak hatalı olduğunu söylemiştir.\n\n"
 "<b>Altı çizili bölüm aşağıdakilerden hangisiyle değiştirilirse anlatım doğru olur?</b>",
 ["1877-1878 Osmanlı-Rus Savaşı'ndan sonra", "Kırım Savaşı'ndan sonra", "Balkan Savaşları'ndan sonra", "Birinci Dünya Savaşı'ndan sonra"],
 "A", "1877-1878 Osmanlı-Rus Savaşı (93 Harbi) ve Berlin Antlaşması sonrası Balkanlardan büyük göç yaşanmıştır.",
 "İlk anayasa 1876 + iki yıl = 1878; Tuna kıyısında yeni devlet (Bulgaristan Prensliği) → 93 Harbi.",
 "Doğru ifade 1877-1878 Osmanlı-Rus Savaşı'dır. Cevap A.",
 {"B": "Kronoloji: Kırım Savaşı (1853-1856) anayasadan öncedir.",
  "C": "Kronoloji: Balkan Savaşları 1912-1913'tedir; Tuna kıyısı 1878'den beri Bulgaristan'daydı.",
  "D": "Kronoloji: I. Dünya Savaşı 1914'te başlamıştır."},
 baglam=True, beceri="düzeltme", mantik="Tip3d"))

# 5 harita · orta
body = (isaret(420, 548, "I") + isaret(468, 372, "II") + isaret(625, 412, "III") + isaret(690, 600, "IV")
        + '<rect x="10" y="10" width="420" height="62" rx="8" fill="#fff" stroke="#5e0f22" stroke-width="2.5"/>'
        + '<text x="220" y="53" font-size="36" font-weight="bold" fill="#5e0f22" text-anchor="middle">Osmanlı Devleti (1908)</text>'
        + '<rect x="10" y="676" width="330" height="62" rx="6" fill="#fff" stroke="#888" stroke-width="2"/><rect x="24" y="688" width="40" height="38" fill="#9b1c1c"/>'
        + '<text x="76" y="718" font-size="34" fill="#1d2a33">Osmanlı Devleti</text>')
open(g / "5.svg", "w").write(harita("/mnt/project-files/gemini_kuyruk/inkilap/ITA811_LGS_10.png", 1000, body))
S.append(Q(5, "görselli", "orta", "şema",
 "Yukarıdaki haritada Osmanlı Devleti'nin 1908 yılındaki sınırları gösterilmiş ve dört bölge numaralandırılmıştır. 20. yüzyılın başında "
 "Osmanlı Devleti, bir yandan Avrupa devletlerinin sömürge yarışıyla, bir yandan da milliyetçilik fikrinin etkisiyle kurulan Balkan "
 "devletleriyle mücadele etmek zorunda kalmıştır. 1911-1913 yılları arasında yapılan savaşlar bu mücadelenin en ağır sonuçlarını doğurmuştur.\n\n"
 "<b>Buna göre haritada numaralandırılan bölgelerden hangileri 1911-1913 yılları arasında yapılan savaşlar sonucunda Osmanlı Devleti'nin elinden çıkmıştır?</b>",
 ["I ve II", "I ve III", "II ve IV", "III ve IV"],
 "A", "Trablusgarp Savaşı (1911-1912) ile Trablusgarp, Balkan Savaşları (1912-1913) ile Rumeli'nin büyük bölümü kaybedilmiştir.",
 "I = Trablusgarp (İtalya'ya), II = Makedonya-Arnavutluk (Balkan Savaşları). III Anadolu, IV Hicaz bu tarihte kaybedilmedi.",
 "I ve II kaybedilmiştir. Cevap A.",
 {"B": "Eksik adım: Balkan Savaşları'nın Rumeli'yi kopardığı bilinmiyor.",
  "C": "Karıştırılan kavram: Hicaz'ın kaybı I. Dünya Savaşı dönemine aittir.",
  "D": "Veri okuma: Anadolu ve Hicaz bu savaşlarda kaybedilmemiştir."},
 beceri="harita okuma", cizim=ciz("tarihî harita", "1908 Osmanlı haritası (Gemini, yazısız) + I–IV işaretleri: Trablusgarp, Makedonya, Anadolu, Hicaz.",
 "Gemini (yazısız) + Claude vektör etiket"), gorsel="gorseller/5.svg"))

# 6 dallanmış ağaç · zor
b, h = G.agac(["Tanzimat Fermanı ile padişah, kanunlara uyacağına söz vererek kendi yetkilerini sınırlandırmıştır.",
               "Islahat Fermanı yalnızca Müslüman halka yeni haklar tanımıştır.",
               "Kanun-i Esasi, Osmanlı Devleti'nin ilk anayasasıdır."])
G.save(g / "6.svg", b, h)
S.append(Q(6, "görselli", "zor", "şema",
 "Osmanlı Devleti, 19. yüzyılda Avrupa'daki gelişmelerin etkisiyle yaşadığı sorunlara çözüm bulmak için yönetim ve hukuk alanında "
 "bazı düzenlemeler yaptı. Yukarıdaki etkinlikte bu düzenlemelerle ilgili üç yargı (Y1, Y2, Y3) verilmiştir. Öğrenci her yargıyı doğru (D) "
 "ya da yanlış (Y) olarak değerlendirip okları izleyerek bir çıkışa ulaşacaktır.\n\n"
 "<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "3", "4", "7"],
 "B", "Tanzimat padişahın yetkisini sınırlar; Islahat gayrimüslimlere hak tanır; Kanun-i Esasi ilk anayasadır.",
 "Y1 D → Y2 Y (Islahat gayrimüslimlere hak tanır) → Y3 D → 3. çıkış.", "Cevap B.",
 {"A": "Kavram yanılgısı: Islahat Fermanı'nın Müslümanlara hak tanıdığı sanılmış.",
  "C": "Kavram yanılgısı: Kanun-i Esasi'nin ilk anayasa olduğu bilinmiyor.",
  "D": "Kavram yanılgısı: Tanzimat'ın padişahın yetkisini sınırladığı bilinmiyor."},
 beceri="değerlendirme", mantik="K12", cizim=ciz("dallanmış ağaç", "Y1–Y3 yargıları ve 8 çıkışlı D/Y ağacı."), gorsel="gorseller/6.svg"))

# 7 görüş kartları (vektör figürlü) · orta
b, h = G.kartlar([("Ayşe", "Balkan Savaşları'nda, yüzyıllarca Osmanlı tebaası olan Hristiyan milletler devlete karşı birlikte savaştı.", 1),
                  ("Can", "1912'de nüfusunun çoğu Müslüman olan Arnavutlar da Osmanlı'dan ayrılarak bağımsızlığını ilan etti.", 0)])
G.save(g / "7.svg", b, h)
S.append(Q(7, "bağlam", "orta", "şema",
 "Ayşe ve Can, “Osmanlı aydınlarının düşünceleri neden değişti?” sorusunu araştırmış ve buldukları iki gelişmeyi yukarıdaki gibi sınıfa "
 "anlatmıştır. Öğretmenleri, bu gelişmelerin bazı aydınları “devleti kurtarmak için yeni bir birlik temeli bulmalıyız” düşüncesine "
 "götürdüğünü söylemiştir.\n\n<b>Buna göre Ayşe ve Can'ın anlattığı gelişmelerden sonra hangi fikir akımı güç kazanmıştır?</b>",
 ["Osmanlıcılık", "İslamcılık", "Türkçülük", "Batıcılık"],
 "C", "Osmanlıcılık (Hristiyan unsurlar) ve İslamcılık (Arnavut isyanı) başarısız olunca Türkçülük güçlenmiştir.",
 "Ayşe: Hristiyan milletler ayrıldı → Osmanlıcılık zayıfladı. Can: Müslüman Arnavutlar ayrıldı → İslamcılık zayıfladı.",
 "Geriye Türkleri temel alan Türkçülük kalır. Cevap C.",
 {"A": "Ters ilişki: Ayşe'nin anlattığı gelişme Osmanlıcılığı zayıflatmıştır.",
  "B": "Ters ilişki: Can'ın anlattığı gelişme İslamcılığı zayıflatmıştır.",
  "D": "Doğru ama ilgisiz: Batıcılık bir birlik temeli değil, Batı'yı örnek alma önerisidir."},
 baglam=True, beceri="kavram ilişkilendirme", cizim=ciz("görüş kartları", "İki vektör öğrenci figürü ve konuşma balonu."), gorsel="gorseller/7.svg"))

# 8 kavram haritası · kolay
b, h = G.kavram("Sanayi İnkılabı", ["Ham madde ihtiyacının artması", "Yeni pazar arayışı", "?", "İşçi sınıfının ortaya çıkması"])
G.save(g / "8.svg", b, h)
S.append(Q(8, "görselli", "kolay", "şema",
 "18. yüzyılın ikinci yarısında İngiltere'de buhar gücünün üretimde kullanılmasıyla başlayan Sanayi İnkılabı, kısa sürede bütün Avrupa'ya yayıldı. "
 "Bir öğrenci, bu gelişmenin sonuçlarını yukarıdaki kavram haritasında göstermiş, ancak bir kutuyu boş bırakmıştır.\n\n"
 "<b>Kavram haritasındaki “?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Seri üretimle malların daha ucuza üretilmesi", "Milliyetçilik fikrinin ortaya çıkması",
  "Mutlak krallıkların güçlenmesi", "Tanzimat Fermanı'nın ilan edilmesi"],
 "A", "Sanayi İnkılabı makineyle seri ve ucuz üretimi başlatmıştır.",
 "Diğer üç kutu Sanayi İnkılabı'nın ekonomik-sosyal sonuçlarıdır; seri üretim de öyledir.",
 "Boş kutuya seri üretim yazılır. Cevap A.",
 {"B": "Karıştırılan kavram: Milliyetçilik Fransız İhtilali'nin sonucudur.",
  "C": "Ters ilişki: Bu dönemde mutlak krallıklar zayıflamıştır.",
  "D": "Kapsam: Tanzimat bir Osmanlı düzenlemesidir, Sanayi İnkılabı'nın doğrudan sonucu sayılmaz."},
 beceri="kavram ilişkilendirme", cizim=ciz("kavram haritası", "Merkez Sanayi İnkılabı, 4 dal, biri boş."), gorsel="gorseller/8.svg"))

# 9 tablo öncüllü · kolay
S.append(Q(9, "öncüllü", "kolay", "tablo",
 "19. yüzyılda sanayileşen Avrupa devletleri, ham madde ve pazar bulmak için Osmanlı Devleti'nin Kuzey Afrika'daki topraklarına yöneldi. "
 "Tabloda bu bölgede yaşanan bazı toprak kayıpları verilmiştir.\n\n"
 "Buna göre,\nI. Kuzey Afrika'daki toprak kayıpları sömürgecilikle ilişkilidir.\n"
 "II. Osmanlı Devleti, Kuzey Afrika topraklarını Balkan devletlerine kaptırmıştır.\n"
 "III. Fransa, Kuzey Afrika'da birden fazla bölgeyi ele geçirmiştir.\n\n<b>yargılarından hangileri doğrudur?</b>",
 ["Yalnız I", "I ve III", "II ve III", "I, II ve III"],
 "B", "Kuzey Afrika toprakları sömürgeci Avrupa devletlerine kaptırılmıştır.",
 "Tablo: Fransa Cezayir ve Tunus, İngiltere Mısır, İtalya Trablusgarp. Balkan devleti yok.",
 "I ve III doğrudur. Cevap B.",
 {"A": "Veri okuma: Fransa'nın iki bölge aldığı görülmemiş.",
  "C": "Karıştırılan kavram: Balkan devletleri Kuzey Afrika'da toprak almamıştır.",
  "D": "Karıştırılan kavram: II yanlıştır."},
 kok_tipi="öncüllü", tablo={"baslik": ["Bölge", "Ele geçiren devlet", "Yıl"],
 "satirlar": [["Cezayir", "Fransa", "1830"], ["Tunus", "Fransa", "1881"], ["Mısır", "İngiltere", "1882"], ["Trablusgarp", "İtalya", "1911-1912"]]}))

# 10 resim (Gemini kuyruğu) · orta
S.append(Q(10, "görselli", "orta", "resim",
 "Yukarıdaki görsellerde 19. yüzyılın sonlarında İstanbul'da günlük hayattan iki kesit verilmiştir. Bu dönemde Osmanlı aydınları "
 "özgürlük, eşitlik ve meşrutiyet gibi konulardaki düşüncelerini halka ulaştırmanın yollarını arıyordu.\n\n"
 "<b>Görsellerde yansıtılan gelişmelerin Osmanlı toplumuna etkisi aşağıdakilerden hangisidir?</b>",
 ["Avrupa'dan gelen ucuz malların Osmanlı pazarına girmesi kolaylaşmıştır.", "Halkın seçtiği temsilcilerle meclis çalışmaya başlamıştır.",
  "Bilgi yalnızca okuma yazma bilenler arasında paylaşılır olmuştur.", "Yeni fikirlerin halk arasında yayılması kolaylaşmıştır."],
 "D", "Matbaa ve gazete, Avrupa kaynaklı fikirlerin Osmanlı toplumuna yayılmasını sağlamıştır.",
 "I: basım (çok sayıda gazete). II: okuma bilmeyen de dinleyerek öğreniyor → fikir yayılımı.",
 "Gazete yeni fikirleri halka ulaştırmıştır. Cevap D.",
 {"A": "Karıştırılan kavram: Matbaa ve gazete ticaretle değil fikir yayılımıyla ilgilidir.",
  "B": "Doğru ama ilgisiz: Meclis Kanun-i Esasi ile açılmıştır; görsellerde meclis yoktur.",
  "C": "Ters ilişki: II. görselde okuma bilmeyenler de dinleyerek bilgi ediniyor."},
 beceri="görsel yorumlama",
 cizim=ciz("iki panelli resim", "I: 19. yy matbaası, gazete basan işçiler. II: kahvehanede gazete okuyan ve dinleyen halk. Kaynak istem: gemini_kuyruk/inkilap/ITA811_T02_10.txt",
 "Gemini (yazısız) + Claude vektör etiket", durum="bekliyor"), gorsel="gorseller/10.svg"))

# 11 neden-sonuç akışı · zor · uzun şıklı
b, h = G.akis(["Kapitülasyonlarla yabancı tüccarlara gümrük ayrıcalıkları tanındı.",
               "Yerli üreticiler, ucuz Avrupa mallarıyla rekabet edemedi.",
               "Devletin vergi gelirleri azaldı, giderleri arttı.",
               "Osmanlı Devleti 1854'ten itibaren dış borç almaya başladı.",
               "Borçlar ödenemeyince 1881'de Düyun-ı Umumiye İdaresi kuruldu."])
G.save(g / "11.svg", b, h)
S.append(Q(11, "uzun şıklı + görselli", "zor", "şema",
 "Yukarıdaki akış şemasında Osmanlı Devleti'nin 19. yüzyılda yaşadığı ekonomik sorunların birbirini nasıl etkilediği gösterilmiştir. "
 "Bu süreçte Osmanlı Devleti'ne borç veren Avrupalı alacaklılar, alacaklarını güvenceye almak için harekete geçmiştir.\n\n"
 "<b>Şemadaki sürecin sonunda kurulan Düyun-ı Umumiye İdaresi'nin Osmanlı Devleti'ne etkisi aşağıdakilerden hangisidir?</b>",
 ["Bazı vergi gelirlerinin yabancı alacaklıların denetimine geçmesiyle Osmanlı Devleti'nin ekonomik bağımsızlığı zedelenmiştir.",
  "Yabancı alacaklıların yaptığı yatırımlarla yerli üreticiler güçlenmiş ve Avrupa mallarıyla rekabet edebilir hâle gelmiştir.",
  "Kapitülasyonlar kaldırılmış, yabancı tüccarlar Osmanlı pazarında yerli üreticilerle eşit şartlarda çalışmaya başlamıştır.",
  "Osmanlı Devleti yeni borç almayı bırakmış ve giderlerini yalnızca kendi vergi gelirleriyle karşılamaya başlamıştır."],
 "A", "Dış borçlar ve Düyun-ı Umumiye, Osmanlı'nın ekonomik bağımsızlığını zedelemiştir.",
 "Şema: ayrıcalık → yerli üretim çöker → gelir azalır → borç → borç ödenemez → Düyun-ı Umumiye.",
 "Vergilerin yabancılarca toplanması ekonomik bağımsızlığı zedeler. Cevap A.",
 {"B": "Ters ilişki: İdare yatırım yapmamış, vergi toplamıştır; yerli üretim gerilemeyi sürdürmüştür.",
  "C": "Kronoloji: Kapitülasyonlar 1923'te Lozan ile kaldırılmıştır.",
  "D": "Kavram yanılgısı: Osmanlı borçlanmayı sürdürmüştür; idare gelirin bir kısmını almıştır."}, beceri="neden-sonuç", cizim=ciz("akış şeması", "Beş basamaklı ekonomik neden-sonuç zinciri."), gorsel="gorseller/11.svg"))

# 12 bağlam metin · D/Y dizisi · zor
S.append(Q(12, "bağlam", "zor", "metin",
 "19. yüzyılın sonlarında İstanbul'da yaşayan iki çocuk düşünelim. Mehmet, sabahları mahallesindeki sıbyan mektebine, ardından medreseye "
 "gidiyor ve din bilgisi ağırlıklı dersler alıyor. Komşusu Agop ise Ermeni cemaatinin açtığı okulda kendi dilinde okuyor; ağabeyi de "
 "Amerikalıların kurduğu Robert Kolej'de İngilizce eğitim görüyor. Bu dönemde devlet de Batı tarzı derslerin okutulduğu rüştiye ve "
 "idadiler açmaktadır.\n\n"
 "• Osmanlı Devleti'nde eğitim alanında birlik yoktur.\n"
 "• Farklı okullarda yetişen gençlerin ortak bir kültürde buluşması zorlaşmıştır.\n"
 "• Yabancı okullar yalnızca Müslüman öğrencileri kabul etmiştir.\n\n"
 "<b>Yukarıdaki yargılar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D - D - Y", "D - Y - Y", "Y - D - D", "D - D - D"],
 "A", "Eğitimdeki çok başlılık toplumda ortak kültür ve millî birliğin oluşmasını zorlaştırmıştır.",
 "Dört farklı okul türü → birlik yok (D), ortak kültür zorlaşır (D). Yabancı okul Agop'un ağabeyini kabul ediyor → 3. yargı Y.",
 "D - D - Y. Cevap A.",
 {"B": "Eksik adım: Çok başlılığın ortak kültürü zayıflattığı görülmemiş.",
  "C": "Kavram yanılgısı: Okul çeşitliliği eğitimde birlik sanılmış.",
  "D": "Veri okuma: Gayrimüslim Agop'un ağabeyi Robert Kolej'de okuyor."},
 baglam=True, beceri="değerlendirme", mantik="K9"))

# 13 metin · olumsuz · kolay
S.append(Q(13, "bağlam", "kolay", "metin",
 "23 Temmuz 1908'de II. Abdülhamit, İttihat ve Terakki Cemiyetinin baskısıyla Kanun-i Esasi'yi yeniden yürürlüğe koydu ve II. Meşrutiyet ilan "
 "edildi. Otuz yıldır kapalı olan Meclis-i Mebusan için seçimler yapıldı; gazeteler sansür olmadan yayımlanmaya başladı; sokaklarda "
 "“Hürriyet, Müsavat, Uhuvvet, Adalet” yazılı pankartlar taşındı.\n\n<b>Bu metne göre II. Meşrutiyet ile ilgili aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
 ["Meclis, uzun bir aradan sonra yeniden açılmıştır.", "Basın üzerindeki baskı kaldırılmıştır.",
  "Fransız İhtilali'nin yaydığı fikirlerden etkilenilmiştir.", "Osmanlı Devleti'nde meşrutiyet yönetimine ilk kez geçilmiştir."],
 "D", "Osmanlı'da meşrutiyete ilk kez 1876'da geçilmiş, 1908'de yeniden dönülmüştür.",
 "'Yeniden yürürlüğe koydu', 'otuz yıldır kapalı meclis' → I. Meşrutiyet (1876) önceden var. Sloganlar Fransız İhtilali ilkeleri.",
 "Meşrutiyete ilk kez 1876'da geçilmiştir, D söylenemez. Cevap D.",
 {"A": "Doğru yargı: 'Otuz yıldır kapalı olan meclis için seçim'.",
  "B": "Doğru yargı: 'Sansür olmadan yayımlanmaya başladı'.",
  "C": "Doğru yargı: Pankarttaki kavramlar Fransız İhtilali'nin ilkeleridir."},
 kok_tipi="olumsuz", baglam=True, beceri="metin yorumlama"))

for n, h in [(8, "C"), (11, "C")]: tasi(S[n-1], h)
M = {1: "K8", 3: "K1", 5: "H1", 7: "K13", 8: "K8", 9: "K1", 10: "K2", 11: "K2", 13: "K3"}
for q in S: q.setdefault("mantik", M.get(q["no"]))
set_yaz(KL, "İTA.8.1.1", "Avrupa'daki Gelişmeler ve Osmanlı", 2, S, eski=True)
