import sys; sys.path.insert(0, "/home/claude/fw/standart/araclar")
from hv import *
import gkit as G
from grafik import Grafik, Y_
KL = "ITA811/T05"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
S = []

# 1 K12 · zor
b, h = G.agac(["Sanayi İnkılabı ilk olarak İngiltere'de başlamıştır.",
               "Sanayi İnkılabı, fabrikalarda çalışan işçi sınıfının ortaya çıkmasına yol açmıştır.",
               "Sanayi İnkılabı'ndan sonra Avrupa devletlerinin ham madde ve pazar ihtiyacı azalmıştır."])
G.save(g / "1.svg", b, h)
S.append(Q(1, "görselli", "zor", "şema",
 "18. yüzyılın ikinci yarısında başlayan Sanayi İnkılabı, Avrupa'nın ekonomik ve sosyal yapısını kısa sürede değiştirdi. Yukarıdaki "
 "etkinlikte bu gelişmeyle ilgili üç yargı (Y1, Y2, Y3) verilmiştir. Öğrenci her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirip "
 "okları izleyerek bir çıkışa ulaşacaktır.\n\n<b>Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?</b>",
 ["1", "2", "4", "6"],
 "B", "Sanayi İnkılabı İngiltere'de başlamış, işçi sınıfını doğurmuş, ham madde ve pazar ihtiyacını artırmıştır.",
 "Y1 D → Y2 D → Y3 Y (ihtiyaç artmıştır) → 2. çıkış.", "Cevap B.",
 {"A": "Kavram yanılgısı: Ham madde ve pazar ihtiyacının azaldığı sanılmış.",
  "C": "Kavram yanılgısı: İşçi sınıfının bu dönemde doğduğu bilinmiyor.",
  "D": "Kavram yanılgısı: Sanayi İnkılabı'nın İngiltere'de başladığı bilinmiyor."},
 beceri="değerlendirme", mantik="K12", cizim=ciz("dallanmış ağaç", "Y1–Y3 ve 8 çıkış."), gorsel="gorseller/1.svg"))

# 2 K5 · orta
S.append(Q(2, "bağlam", "orta", "metin",
 "19. yüzyılda Avrupa'da milliyetçilik fikri hızla güçlendi. Bu dönemde İtalya, birçok küçük krallığa ve şehir devletine bölünmüş durumdaydı; "
 "Almanlar da otuzdan fazla devlet hâlinde yaşıyordu. Osmanlı Devleti ve Avusturya İmparatorluğu ise farklı dillerden ve dinlerden pek çok "
 "topluluğu tek bir yönetim altında tutuyordu.\n\n"
 "<b>Milliyetçilik fikrinin bu devletler üzerindeki etkisi aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["İtalya ve Almanya: Siyasi birliğini kurdu. · Osmanlı ve Avusturya: Dağılma sürecine girdi.",
  "İtalya ve Almanya: Daha fazla parçalandı. · Osmanlı ve Avusturya: Dağılma sürecine girdi.",
  "İtalya ve Almanya: Siyasi birliğini kurdu. · Osmanlı ve Avusturya: Birliğini güçlendirdi.",
  "İtalya ve Almanya: Daha fazla parçalandı. · Osmanlı ve Avusturya: Birliğini güçlendirdi."],
 "A", "Milliyetçilik parçalı ulusları birleştirmiş (İtalya 1870, Almanya 1871), çok uluslu imparatorlukları parçalamıştır.",
 "Aynı ulustan parçalı devletler → birlik. Farklı uluslar tek devlette → ayrılık.", "Cevap A.",
 {"B": "Ters ilişki: Milliyetçilik aynı ulusun parçalarını birleştirir.",
  "C": "Ters ilişki: Çok uluslu yapılarda milliyetçilik ayrılığa yol açar.",
  "D": "Ters ilişki: İki etki de ters verilmiş."}, baglam=True, beceri="karşılaştırma", mantik="K5"))

# 3 K13 · orta
b, h = G.kartlar([("Ali", "Kapitülasyonlar nedeniyle yerli üreticiler, ucuz Avrupa mallarına karşı korunamadı.", 0),
                  ("Ece", "Fabrika kuracak yeterli sermaye ve makineleri çalıştıracak teknik bilgi yoktu.", 1),
                  ("Kaan", "Osmanlı topraklarında fabrikalarda işlenecek hiçbir ham madde bulunmuyordu.", 2)])
G.save(g / "3.svg", b, h)
S.append(Q(3, "bağlam", "orta", "şema",
 "İnkılap Tarihi dersinde öğretmen, “Osmanlı Devleti, Avrupa'daki Sanayi İnkılabı'na neden ayak uyduramadı?” diye sormuştur. "
 "Üç öğrencinin verdiği cevaplar yukarıda verilmiştir.\n\n<b>Buna göre hangi öğrencilerin açıklaması doğrudur?</b>",
 ["Yalnız Ali", "Yalnız Kaan", "Ali ve Ece", "Ece ve Kaan"],
 "C", "Kapitülasyonlar, sermaye ve teknik bilgi eksikliği Osmanlı'nın sanayileşememesinin nedenleridir; Osmanlı ham madde ihraç ediyordu.",
 "Ali ve Ece doğru. Kaan yanlış: Osmanlı pamuk, ipek, tütün gibi ham maddeleri Avrupa'ya satıyordu.", "Cevap C.",
 {"A": "Eksik adım: Sermaye ve teknik bilgi eksikliği göz ardı edilmiş.",
  "B": "Kavram yanılgısı: Osmanlı ham madde satan bir ülkeydi.",
  "D": "Kavram yanılgısı: Kaan'ın yanlış açıklaması doğru sanılmış."},
 baglam=True, beceri="değerlendirme", mantik="K13", cizim=ciz("görüş kartları", "Üç öğrenci ve balon."), gorsel="gorseller/3.svg"))

# 4 grafik · zor
gr = Grafik((0, 3), (0, 1200), "Dönem", "Gelen göçmen (bin kişi, temsilî)", yt=[(y, str(y)) for y in range(0, 1201, 300)], W=330, H=225, altb=40)
for i, (k, v) in enumerate([("1856-1876", 300), ("1877-1878", 1000), ("1912-1913", 400)]):
    x = gr.X(i + .5) - 20
    gr.on += f'<rect x="{x:.1f}" y="{gr.Y(v):.1f}" width="40" height="{gr.b[3]-gr.Y(v):.1f}" fill="#cfe8c8" stroke="#2e8b3d" stroke-width="1"/>'
    gr.yazi += Y_(x + 20, gr.Y(v) - 5, str(v), 10.5, kalin=True) + Y_(gr.X(i + .5), gr.b[3] + 14.5, k, 10.5)
open(g / "4.svg", "w").write(gr.svg("sütun grafiği").replace('<svg class="g"', '<svg xmlns="http://www.w3.org/2000/svg" class="g"', 1))
S.append(Q(4, "grafikli", "zor", "grafik",
 "Yukarıdaki temsilî grafikte, Osmanlı Devleti'nin kaybettiği topraklardan Anadolu'ya gelen Müslüman göçmenlerin sayısı üç dönem için "
 "gösterilmiştir. Göçlerin büyük bölümü, savaşlardan sonra toprakların başka devletlerin eline geçmesiyle yaşanmıştır.\n\n"
 "Bir öğrenci grafiğe bakarak “En büyük göç dalgası, Balkanlarda yeni devletlerin kurulmasıyla yaşandı.” sonucuna varmıştır.\n\n"
 "<b>Öğrencinin bu sonuca ulaşabilmesi için grafikteki bilgilere ek olarak aşağıdakilerden hangisini bilmesi gerekir?</b>",
 ["Kırım Savaşı'nın 1853-1856 yılları arasında yapıldığını", "1877-1878 savaşının ardından Sırbistan, Karadağ ve Romanya'nın bağımsız olduğunu",
  "Trablusgarp'ın 1912'de İtalya'ya bırakıldığını", "Tanzimat Fermanı'nın 1839'da ilan edildiğini"],
 "B", "93 Harbi (1877-1878) ve Berlin Antlaşması'yla Balkanlarda büyük kayıplar yaşanmış, en büyük göç dalgası gelmiştir.",
 "En yüksek sütun 1877-1878 (1000 bin).", "Cevap B.",
 {"A": "Doğru ama ilgisiz: Kırım Savaşı en yüksek sütunla ilgili değildir.",
  "C": "Doğru ama ilgisiz: 1912-1913 sütunu en yüksek değildir; Trablusgarp Balkanlarda değildir.",
  "D": "Doğru ama ilgisiz: Tanzimat bir göç nedeni değildir."}, beceri="varsayım", mantik="Tip3c",
 cizim=ciz("sütun grafiği", "1856-1876 300, 1877-1878 1000, 1912-1913 400 (temsilî).", "grafik.py"), gorsel="gorseller/4.svg"))

# 5 K9 · kolay
S.append(Q(5, "bağlam", "kolay", "metin",
 "Osmanlı Devleti'nin son döneminde aydınlar, devleti kurtarmak için farklı fikir akımları ortaya attı. Bir öğrenci bu akımlarla ilgili şu yargıları yazmıştır:\n\n"
 "• Osmanlıcılık, din ve dil farkı gözetmeden bütün halkı ortak bir kimlikte birleştirmeyi amaçlar.\n"
 "• İslamcılık, II. Abdülhamit döneminde devletin politikası hâline gelmiştir.\n"
 "• Türkçülük, Tanzimat döneminde devletin en güçlü fikir akımıdır.\n\n"
 "<b>Yargılar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D - D - D", "D - Y - Y", "Y - D - Y", "D - D - Y"],
 "D", "Tanzimat döneminde Osmanlıcılık öndeydi; Türkçülük Balkan Savaşları'ndan sonra güçlenmiştir.",
 "1 D, 2 D, 3 Y.", "Cevap D.",
 {"A": "Kronoloji: Türkçülük 20. yüzyılda güçlenmiştir.", "B": "Kavram yanılgısı: II. Abdülhamit'in İslamcılık politikası bilinmiyor.",
  "C": "Kavram yanılgısı: Osmanlıcılığın tanımı bilinmiyor."}, baglam=True, beceri="değerlendirme", mantik="K9"))

# 6 K10 · kolay
b, h = G.numarali("Fransız İhtilali (Mert Can'ın notları)".replace("Mert Can", "Yusuf"), ["1789 yılında Fransa'da başladı.",
    "İngiltere'de buhar makinesinin üretimde kullanılmasıyla başladı.", "Egemenliğin millete ait olduğu fikrini yaydı.",
    "Milliyetçilik fikrinin bütün Avrupa'ya yayılmasını sağladı."])
G.save(g / "6.svg", b, h)
S.append(Q(6, "görselli", "kolay", "şema",
 "Yusuf, Avrupa'da 18. yüzyılın sonunda yaşanan ve Osmanlı Devleti'ni de derinden etkileyen Fransız İhtilali hakkında yukarıdaki notları almıştır. "
 "Öğretmeni notlardan birinin başka bir gelişmeye ait olduğunu söylemiştir.\n\n<b>Yusuf'un notlarındaki numaralı bilgilerden hangisi hatalıdır?</b>",
 ["1", "2", "3", "4"],
 "B", "Fransız İhtilali siyasi bir devrimdir; buhar makinesiyle başlayan Sanayi İnkılabı'dır.",
 "2 numaralı bilgi Sanayi İnkılabı'na aittir.", "Cevap B.",
 {"A": "Kavram yanılgısı: İhtilal'in tarihi bilinmiyor.", "C": "Kavram yanılgısı: Millî egemenlik fikrinin İhtilal'den geldiği bilinmiyor.",
  "D": "Kavram yanılgısı: Milliyetçiliğin İhtilal'le yayıldığı bilinmiyor."},
 beceri="hata bulma", mantik="K10", cizim=ciz("numaralı not kartı", "Başlık + 4 bilgi."), gorsel="gorseller/6.svg"))

# 7 K7 · orta
b, h = G.olay_kartlari(["Bulgaristan bağımsızlığını ilan etti.", "Yunanistan bağımsız bir devlet oldu.",
                        "Arnavutluk bağımsızlığını ilan etti.", "Sırbistan, Karadağ ve Romanya bağımsızlık kazandı."])
G.save(g / "7.svg", b, h)
S.append(Q(7, "görselli", "orta", "şema",
 "Fransız İhtilali'nin yaydığı milliyetçilik fikri, Osmanlı Devleti'nin yönetimindeki Balkan topluluklarını bağımsızlık mücadelesine yöneltti. "
 "Yukarıdaki kartlarda bu sürecin bazı aşamaları karışık olarak verilmiştir.\n\n"
 "<b>Kartlardaki gelişmelerin eskiden yeniye doğru sıralanışı aşağıdakilerin hangisinde doğru verilmiştir?</b>",
 ["II - IV - I - III", "II - I - IV - III", "IV - II - I - III", "II - IV - III - I"],
 "A", "Yunanistan 1830, Sırbistan-Karadağ-Romanya 1878, Bulgaristan 1908, Arnavutluk 1912.",
 "II (1830) → IV (1878) → I (1908) → III (1912).", "Cevap A.",
 {"B": "Kronoloji: Bulgaristan'ın bağımsızlığı 1878'den sonradır.", "C": "Kronoloji: Yunanistan ilk ayrılan devlettir.",
  "D": "Kronoloji: Arnavutluk en son (1912) ayrılmıştır."}, beceri="kronoloji", mantik="K7",
 cizim=ciz("olay kartları", "Tarihsiz 4 kart."), gorsel="gorseller/7.svg"))

# 8 K8 kavram · kolay
b, h = G.kavram("", ["Padişah yönetimde kalır.", "Halkın seçtiği bir meclis vardır.", "Devlet bir anayasaya göre yönetilir.",
                     "Avrupa'daki özgürlük fikirlerinden etkilenir."], merkez_q=True)
G.save(g / "8.svg", b, h)
S.append(Q(8, "görselli", "kolay", "şema",
 "19. yüzyılda Avrupa'dan yayılan özgürlük ve millî egemenlik fikirleri, Osmanlı aydınlarını yeni bir yönetim biçimi aramaya yöneltti. "
 "Bir öğrenci bu yönetim biçiminin özelliklerini yukarıdaki kavram haritasında toplamış, adını ise yazmamıştır.\n\n"
 "<b>Kavram haritasının merkezine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Mutlak monarşi", "Cumhuriyet", "Meşrutiyet", "Tanzimat"],
 "C", "Meşrutiyet, padişahın yanında seçilmiş meclisin ve anayasanın bulunduğu yönetimdir.",
 "Padişah + seçilmiş meclis + anayasa.", "Cevap C.",
 {"A": "Ters ilişki: Mutlak monarşide meclis ve anayasa yoktur.", "B": "Kavram yanılgısı: Cumhuriyette padişah yoktur.",
  "D": "Karıştırılan kavram: Tanzimat bir yönetim biçimi değil, fermandır."}, beceri="kavram tanıma", mantik="K8",
 cizim=ciz("kavram haritası", "Merkez boş."), gorsel="gorseller/8.svg"))

# 9 K3 tablo · orta
S.append(Q(9, "bağlam", "orta", "tablo",
 "Tabloda II. Meşrutiyet'in ilanından sonraki beş yılda Osmanlı Devleti'nde yaşanan bazı gelişmeler verilmiştir.\n\n"
 "<b>Tablodaki bilgilere göre bu dönemle ilgili aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
 ["Meclisli yönetime yeniden geçilmiştir.", "Osmanlı Devleti, Trablusgarp'ı İtalya'ya bırakmak zorunda kalmıştır.",
  "Balkan Savaşları sonunda Osmanlı Devleti, Avrupa'daki bütün topraklarını kaybetmiştir.", "Savaşlar ve iç karışıklıklar devletin zayıflamasını hızlandırmıştır."],
 "C", "Balkan Savaşları'ndan sonra Doğu Trakya ve Edirne Osmanlı'da kalmıştır.",
 "Tabloda Edirne'nin geri alındığı yazıyor; Osmanlı'nın Avrupa'da toprağı kalmıştır.", "Cevap C.",
 {"A": "Doğru yargı: 1908.", "B": "Doğru yargı: 1911-1912 satırı.", "D": "Doğru yargı: 31 Mart, iki savaş."},
 kok_tipi="olumsuz", baglam=True, beceri="çıkarım", mantik="K3",
 tablo={"baslik": ["Yıl", "Gelişme"],
        "satirlar": [["1908", "II. Meşrutiyet ilan edildi, meclis yeniden açıldı."], ["1909", "İstanbul'da 31 Mart Olayı adıyla bilinen ayaklanma çıktı."],
                     ["1911-1912", "Trablusgarp Savaşı sonunda Trablusgarp İtalya'ya bırakıldı."],
                     ["1912-1913", "Balkan Savaşları'nda Rumeli'nin büyük bölümü kaybedildi; Edirne ise geri alındı."]]}))

# 10 resim (Gemini) · orta
S.append(Q(10, "görselli", "orta", "resim",
 "Yukarıdaki görselde 19. yüzyılda Selanik'te bir çarşı canlandırılmıştır. Çarşıda Türk, Rum, Bulgar, Yahudi ve Arnavut esnaf yan yana "
 "ticaret yapmakta, farklı dillerde konuşmakta ve farklı ibadethanelere gitmektedir.\n\n"
 "<b>Görselde yansıtılan toplum yapısı, 19. yüzyılda yayılan aşağıdaki fikirlerden hangisi karşısında Osmanlı Devleti'ni en çok zor durumda bırakmıştır?</b>",
 ["Sömürgecilik", "Milliyetçilik", "Merkeziyetçilik", "Kapitalizm"],
 "B", "Çok uluslu yapı, milliyetçilik karşısında dağılma tehlikesi doğurmuştur.",
 "Farklı milletler bir arada → milliyetçilikle ayrılma isteği.", "Cevap B.",
 {"A": "Karıştırılan kavram: Sömürgecilik dış tehdittir; toplum yapısıyla ilgili değildir.",
  "C": "Ters ilişki: Merkeziyetçilik devleti bir arada tutmaya yöneliktir.",
  "D": "Doğru ama ilgisiz: Kapitalizm ekonomik bir sistemdir."}, beceri="görsel yorumlama", mantik="K2",
 cizim=ciz("resim", "19. yy Selanik çarşısı; farklı kıyafetli esnaf, arka planda cami, kilise ve sinagog silüeti. Kaynak istem: gemini_kuyruk/inkilap/ITA811_T05_10.txt",
 "Gemini (yazısız)", durum="bekliyor"), gorsel="gorseller/10.svg"))

# 11 K1 · zor
S.append(Q(11, "öncüllü", "zor", "metin",
 "19. yüzyılın ikinci yarısında Namık Kemal ve Ziya Paşa gibi aydınların kurduğu Genç Osmanlılar, gazetelerde vatan, hürriyet ve meşrutiyet "
 "kavramlarını savundu. 20. yüzyılın başında ise İttihat ve Terakki Cemiyeti, Makedonya'daki subayların da desteğini alarak padişah üzerinde "
 "baskı kurdu.\n\n"
 "Buna göre,\nI. Genç Osmanlılar, I. Meşrutiyet'in ilan edilmesinde etkili olmuştur.\n"
 "II. II. Meşrutiyet, İttihat ve Terakki Cemiyetinin baskısıyla ilan edilmiştir.\n"
 "III. İttihat ve Terakki Cemiyeti, 1908'de saltanatı kaldırarak cumhuriyeti ilan etmiştir.\n\n"
 "<b>yargılarından hangileri doğrudur?</b>",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 "C", "I. Meşrutiyet Genç Osmanlıların, II. Meşrutiyet İttihat ve Terakki'nin etkisiyle ilan edilmiştir; saltanat 1922'de kaldırılmıştır.",
 "I D, II D (alan bilgisi), III Y (Cumhuriyet 1923, saltanat 1922).", "Cevap C.",
 {"A": "Eksik adım: II. Meşrutiyet'in İttihat ve Terakki baskısıyla ilan edildiği bilinmiyor.",
  "B": "Kronoloji: Cumhuriyet 1923'te ilan edilmiştir.", "D": "Kronoloji: III yanlıştır."}, kok_tipi="öncüllü", mantik="K1"))

# 12 K2 uzun şıklı · zor
S.append(Q(12, "bağlam + uzun şıklı", "zor", "metin",
 "1840'ta İngiltere'de bir meclis komisyonuna ifade veren on iki yaşındaki bir çocuk şunları anlatmıştır: “Sabah altıda fabrikaya giriyorum, "
 "akşam yedide çıkıyorum. Makinelerin gürültüsünden kulaklarım ağrıyor. Ailem şehre köyden geldi; ailemizde herkes çalışmazsa kirayı "
 "ödeyemiyoruz.”\n\n<b>Bu tür durumların Avrupa'da yol açtığı gelişme aşağıdakilerden hangisidir?</b>",
 ["Avrupa devletleri işçi ihtiyacını karşılamak için sömürgelerden getirdikleri işçileri fabrikalarda çalıştırmaya başlamış ve şehirlerdeki nüfus azalmıştır.",
  "Sanayi üretiminin azalması üzerine Avrupa devletleri ham madde aramaktan vazgeçmiş ve ekonomilerini yeniden tarıma dayandırmaya başlamıştır.",
  "İşçiler haklarını korumak için örgütlenmiş, çalışma saatlerini ve çocuk işçiliğini sınırlayan yasalar çıkarılmaya başlanmıştır.",
  "Fabrikaların köylere taşınmasıyla köyden şehre göç durmuş ve fabrika sahiplerinden oluşan burjuva sınıfı ortadan kalkmıştır."],
 "C", "Sanayi İnkılabı'nın ağır çalışma koşulları işçi örgütlenmesini ve çalışma yasalarını doğurmuştur.",
 "Uzun saat, çocuk işçi, şehre göç → işçi hakları mücadelesi.", "Cevap C.",
 {"A": "Kavram yanılgısı: Şehir nüfusu artmıştır; işçiler köylerden gelmiştir.",
  "B": "Ters ilişki: Sanayi üretimi artmış, ham madde ihtiyacı büyümüştür.",
  "D": "Ters ilişki: Burjuva sınıfı güçlenmiş, şehirleşme sürmüştür."}, baglam=True, mantik="K2"))

# 13 K6 eşleştirme şeması · kolay
o = G.text(100, 20, "Kavram", 16, G.KOYU, True) + G.text(290, 20, "Açıklama", 16, G.KOYU, True)
y = 32
for (k, kv), (h_, av) in zip([("I", "Kapitülasyonlar"), ("II", "Düyun-ı Umumiye"), ("III", "Meşrutiyet")],
                             [("a", "Padişahın yanında halkın seçtiği meclisin bulunduğu yönetim"),
                              ("b", "Yabancı tüccarlara tanınan ticari ayrıcalıklar"),
                              ("c", "Borçları toplamak için alacaklı devletlerin kurduğu idare")]):
    bx, bh = G.tbox(196, y, 198, f"{h_}) {av}", G.PAL[3], G.PAL_K[3], 14, minh=44)
    o += G.box(6, y, 186, bh, G.PAL[1], G.PAL_K[1]) + G.text(99, y + bh / 2 + 5, f"{k}. {kv}", 15, G.YAZI, True) + bx
    y += bh + 10
G.save(g / "13.svg", o, y + 2)
S.append(Q(13, "görselli", "kolay", "şema",
 "Bir öğrenci, Osmanlı Devleti'nin son döneminde siyasi ve ekonomik hayatla ilgili üç kavramı ve bu kavramların açıklamalarını karışık olarak yukarıdaki gibi sıralamıştır.\n\n"
 "<b>Kavramlar ile açıklamaların doğru eşleştirilmesi aşağıdakilerin hangisinde verilmiştir?</b>",
 ["I-a, II-b, III-c", "I-b, II-a, III-c", "I-b, II-c, III-a", "I-c, II-b, III-a"],
 "C", "Kapitülasyon ticari ayrıcalık, Düyun-ı Umumiye borç idaresi, meşrutiyet meclisli yönetimdir.",
 "I-b, II-c, III-a.", "Cevap C.",
 {"A": "Kavram yanılgısı: Sıra eşleştirilmiş, anlam okunmamış.", "B": "Karıştırılan kavram: Düyun-ı Umumiye yönetim biçimi sanılmış.",
  "D": "Karıştırılan kavram: Kapitülasyon ile Düyun-ı Umumiye karıştırılmış."}, beceri="eşleştirme", mantik="K6",
 cizim=ciz("eşleştirme şeması", "Kavram ve açıklama kutuları."), gorsel="gorseller/13.svg"))

for n, h in [(12, "D"), (8, "A"), (10, "D")]: tasi(S[n-1], h)
set_yaz(KL, "İTA.8.1.1", "Avrupa'daki Gelişmeler ve Osmanlı", 5, S, eski=True)
