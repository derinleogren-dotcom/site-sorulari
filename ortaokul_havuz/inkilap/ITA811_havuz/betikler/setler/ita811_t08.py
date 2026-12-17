import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
KL = "ITA811/T08"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S = []

# 1 K3 bloklar haritası · orta
h = I.Harita((-8.0, 36.0, 42.0, 62.0), 1600).kara()
for (lo, la), r in (((-0.13, 51.51), "1"), ((2.35, 48.86), "2"), ((13.40, 52.52), "3"), ((16.37, 48.21), "4"), ((30.32, 59.94), "5"), ((12.50, 41.90), "6")):
    x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=66, fs=60))
s = h.sahne(0)
S.append(Q(1, "görselli", "orta", "resim",
 "Yukarıdaki haritada I. Dünya Savaşı öncesinde Avrupa'daki bazı devletlerin başkentleri numaralarla gösterilmiştir. 20. yüzyılın başında Avrupa devletleri, birbirine rakip iki blok oluşturmuştu.\n\n"
 "<b>Üçlü İtilaf'ı oluşturan devletlerin başkentleri haritada hangi numaralarla gösterilmiştir?</b>",
 ["1, 2 ve 5", "3, 4 ve 6", "1, 3 ve 5", "2, 4 ve 6"],
 "A", "Üçlü İtilaf İngiltere (Londra 1), Fransa (Paris 2) ve Rusya (St. Petersburg 5) arasında kurulmuştur; Almanya, Avusturya-Macaristan ve İtalya Üçlü İttifak'tadır.", "1, 2, 5.", "Cevap 1, 2 ve 5.",
 {"B": "Üçlü İttifak devletleridir.", "C": "3 Berlin'dir; Almanya İttifak'tadır.", "D": "Paris dışındakiler İttifak'tadır."},
 beceri="harita okuma", mantik="K3", gorsel=kay(s, 1), cizim=ciz("harita", "Avrupa kara haritası; altı numaralı halka.", "Claude (vektorkit harita)")))

# 2 K2 Süveyş yolu haritası · orta
h = I.Harita((-12.0, 5.0, 78.0, 56.0), 1600).kara()
h.ok([(-0.13, 51.51), (-9.5, 43.0), (-6.0, 36.0), (12.0, 37.0), (32.3, 31.3), (33.0, 28.0), (43.5, 12.5), (60.0, 15.0), (72.8, 19.0)])
for (lo, la), r in (((-0.13, 51.51), "L"), ((32.3, 30.6), "S"), ((72.8, 19.0), "H")):
    x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=60, fs=52))
s = h.sahne(0)
S.append(Q(2, "görselli", "orta", "resim",
 "Yukarıdaki haritada İngiltere'den (L) Süveyş Kanalı (S) üzerinden Hindistan'a (H) uzanan deniz yolu gösterilmiştir. Süveyş Kanalı 1869'da açılınca İngiltere'nin en önemli sömürgesi Hindistan'a giden yol büyük ölçüde kısaldı. "
 "İngiltere 1882'de Mısır'ı işgal ederek kanalın çevresini denetimi altına aldı.\n\n"
 "<b>Bu bilgilere göre aşağıdaki yargılardan hangisine ulaşılabilir?</b>",
 ["Önemli ulaşım yollarının denetimi, büyük devletlerin dış politikasında belirleyici olmuştur.", "Süveyş Kanalı Osmanlı Devleti'nin ekonomisini güçlendirmiştir.",
  "İngiltere, Hindistan ile ticaretini tamamen bırakmıştır.", "Mısır, kanalın açılmasından sonra bağımsız bir devlet olmuştur."],
 "A", "Kanal açılınca İngiltere yolun güvenliği için Mısır'ı işgal etmiştir; ulaşım yolları dış politikayı yönlendirmiştir.", "Kısalan yol → Mısır'ın işgali.", "Cevap: ulaşım yollarının denetimi belirleyicidir.",
 {"B": "Metinde böyle bir bilgi yoktur.", "C": "Yol kısaldığı için ticaret artmıştır.", "D": "Mısır işgal edilmiştir."},
 beceri="çıkarım", mantik="K2", gorsel=kay(s, 2), cizim=ciz("harita", "Londra–Süveyş–Hindistan deniz yolu oku.", "Claude (vektorkit harita)")))

# 3 K7 olay kartları dünya · orta
b, hh = G.olay_kartlari(["Süveyş Kanalı açıldı.", "Fransız İhtilali gerçekleşti.", "Trablusgarp Savaşı başladı.", "Japonya, Rusya'yı yendi.", "Almanya siyasi birliğini kurdu."])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "orta", "şema",
 "Yukarıdaki kartlarda dünyada yaşanan bazı gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - I - V - IV - III", "II - V - I - IV - III", "I - II - V - IV - III", "II - I - IV - V - III"],
 "A", "Fransız İhtilali 1789, Süveyş 1869, Alman birliği 1871, Rus-Japon Savaşı 1905, Trablusgarp 1911.", "II → I → V → IV → III.", "Cevap II - I - V - IV - III.",
 {"B": "Süveyş (1869) Alman birliğinden (1871) öncedir.", "C": "Fransız İhtilali en eskidir.", "D": "Alman birliği Rus-Japon Savaşı'ndan öncedir."},
 beceri="kronoloji", mantik="K7", gorsel="gorseller/3.svg", cizim=ciz("olay kartları", "Beş numaralı kart.")))

# 4 K8 kavram kapitülasyonlar · kolay
b, hh = G.kavram("", ["Yabancı tüccarlara tanınan ticari ayrıcalıklardır.", "Başlangıçta ticareti canlandırmak için verilmiştir.",
                      "Zamanla yerli üretimi ve devlet gelirlerini olumsuz etkilemiştir.", "Lozan Barış Antlaşması ile tamamen kaldırılmıştır."], merkez_q=True)
G.save(g / "4.svg", b, hh)
S.append(Q(4, "görselli", "kolay", "şema",
 "Yukarıdaki kavram haritasının merkezinde “?” ile gösterilen kavramla ilgili bazı bilgiler verilmiştir.\n\n<b>“?” ile gösterilen kavram aşağıdakilerden hangisidir?</b>",
 ["Kapitülasyonlar", "Düyun-ı Umumiye", "Kanun-ı Esasi", "Tanzimat Fermanı"],
 "A", "Yabancı tüccarlara verilen ve Lozan'da kaldırılan ayrıcalıklar kapitülasyonlardır.", "Ticari ayrıcalık + Lozan'da kaldırıldı → kapitülasyon.", "Cevap: Kapitülasyonlar.",
 {"B": "Borçların denetimi için kurulan idaredir.", "C": "İlk Osmanlı anayasasıdır.", "D": "1839'da ilan edilen fermandır."},
 beceri="kavram tanıma", mantik="K8", gorsel="gorseller/4.svg", cizim=ciz("kavram haritası", "Merkez '?' ve dört bilgi.")))

# 5 K1 öncüllü Rus-Japon · zor
S.append(Q(5, "öncüllü", "zor", "metin",
 "1904–1905 yıllarında Japonya ile Rusya arasında bir savaş yapıldı. Savaşı Japonya kazandı. Böylece modern dönemde ilk kez bir Asya devleti büyük bir Avrupa devletini yenmiş oldu. Bu yenilgi Rusya'da iç karışıklıklara yol açtı.\n\n"
 "<b>Bu bilgilere göre aşağıdaki yargılardan hangilerine ulaşılabilir?</b>\n\n"
 "I. Avrupa devletlerinin yenilmez olmadığı görülmüştür.\n"
 "II. Japonya bu savaştan sonra Osmanlı Devleti'ne savaş açmıştır.\n"
 "III. Osmanlı aydınları bu savaşı büyük bir ilgiyle izlemiştir.",
 ["Yalnız I", "Yalnız II", "I ve III", "II ve III"],
 "A", "Bir Asya devletinin Rusya'yı yenmesi Avrupa'nın yenilmezliği düşüncesini sarsmıştır (I); II yanlış, III ise metinde yer almaz.", "I ✓, II ✗, III metinde yok.", "Cevap Yalnız I.",
 {"B": "II yanlıştır.", "C": "III metinden çıkarılamaz.", "D": "II yanlış, III metinde yoktur."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 6 S1 sömürge alanları · orta
fig, ax = plt.subplots(figsize=(6.2, 3.4), dpi=280)
ul = ["İngiltere", "Fransa", "Almanya", "İtalya"]; km = [33.5, 10.6, 2.9, 2.5]
bars = ax.bar(ul, km, color=["#5b7db1", "#5b7db1", "#c0504d", "#c0504d"], width=0.6)
for bb, v in zip(bars, km): ax.text(bb.get_x() + bb.get_width() / 2, v + 0.5, f"{v:g}".replace(".", ","), ha="center", fontsize=12)
ax.set_ylabel("Milyon km² (yaklaşık)", fontsize=11); ax.set_ylim(0, 38); ax.tick_params(axis="x", labelsize=12); [ax.spines[k].set_visible(False) for k in ("top", "right")]
ax.set_title("1914'te bazı Avrupa devletlerinin sömürge alanları", fontsize=12)
fig.savefig(g / "6.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(6, "grafikli", "orta", "grafik",
 "Yukarıdaki grafikte 1914 yılında bazı Avrupa devletlerinin sahip olduğu sömürge alanları yaklaşık olarak gösterilmiştir.\n\n<b>Grafik ve dönemin gelişmeleri birlikte değerlendirildiğinde aşağıdakilerden hangisi söylenebilir?</b>",
 ["Siyasi birliğini geç kuran Almanya ve İtalya, sömürge yarışında İngiltere ve Fransa'nın gerisinde kalmıştır.", "Almanya, en geniş sömürge alanına sahip devlettir.",
  "İtalya ile Almanya'nın sömürge alanları toplamı Fransa'nınkinden fazladır.", "İngiltere'nin sömürge alanı Fransa'nınkinin iki katından azdır."],
 "A", "1870–1871'de birliğini kuran Almanya ve İtalya geç kalmış, sömürgelerin çoğu paylaşılmıştı.", "Kırmızı çubuklar kısa + geç birlik.", "Cevap: geç birlik → az sömürge.",
 {"B": "En geniş İngiltere'dir.", "C": "5,4 < 10,6'dır.", "D": "33,5, 10,6'nın üç katından fazladır."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/6.png", cizim=ciz("sütun grafik", "Dört devletin sömürge alanı.", "matplotlib")))

# 7 K13 kartlar fikir akımları · kolay
b, hh = G.kartlar([("Elif", "Osmanlıcılık, farklı milletleri Osmanlı kimliği altında birleştirmeyi amaçlar.", 1),
                   ("Can", "İslamcılık, gayrimüslim tebaayı devlete bağlamayı amaçlar.", 0),
                   ("Defne", "Batıcılık, Avrupa'nın bilim ve teknolojisinin alınmasını savunur.", 3)])
G.save(g / "7.svg", b, hh)
S.append(Q(7, "görselli", "kolay", "şema",
 "Öğrenciler, Osmanlı Devleti'nin son döneminde ortaya çıkan fikir akımlarıyla ilgili yukarıdaki yorumları yapmıştır.\n\n<b>Hangi öğrencilerin yorumu doğrudur?</b>",
 ["Yalnız Elif", "Elif ve Can", "Elif ve Defne", "Can ve Defne"],
 "C", "İslamcılık Müslüman tebaayı birleştirmeyi amaçlar; Elif ve Defne doğrudur.", "Elif ✓, Can ✗, Defne ✓.", "Cevap Elif ve Defne.",
 {"A": "Defne de doğrudur.", "B": "Can yanlıştır.", "D": "Can yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/7.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci yorumu.")))

# 8 Tip3c ittifak arayışı · zor
S.append(Q(8, "bağlam", "zor", "metin",
 "Osmanlı Devleti 1911'de Trablusgarp'ta İtalya'ya, 1912–1913'te Balkan Savaşları'nda Balkan devletlerine karşı savaştı ve önemli topraklar kaybetti. Bu savaşlarda Avrupa devletlerinden hiçbiri Osmanlı Devleti'ne destek vermedi. "
 "I. Dünya Savaşı öncesinde Osmanlı yöneticileri, bloklardan birine katılmanın yollarını aradı.\n\n"
 "<b>Osmanlı yöneticilerinin bu arayışının temel nedeni aşağıdakilerden hangisidir?</b>",
 ["Siyasi yalnızlıktan kurtularak kalan topraklarını koruyabilecek güçlü bir müttefik bulmak istemeleri", "Avrupa'daki sömürge yarışına katılarak yeni sömürgeler edinmek istemeleri",
  "Kapitülasyonları daha da genişletmek istemeleri", "Meşrutiyet yönetimini kaldırmak istemeleri"],
 "A", "Yalnız kalınan savaşlardaki kayıplar, müttefik arayışını doğurmuştur.", "Kayıp + destek yok → müttefik arayışı.", "Cevap: yalnızlıktan kurtulup toprakları korumak.",
 {"B": "Osmanlı sömürge yarışında değildi.", "C": "Kapitülasyonlar kaldırılmak istenmiştir.", "D": "Metinle ilgisi yoktur."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 9 K12 ağaç D-Y-D · orta
b, hh = G.agac(["II. Meşrutiyet 1908'de ilan edilmiştir.", "Düyun-ı Umumiye İdaresi, Tanzimat Fermanı ile kurulmuştur.", "Trablusgarp, Uşi Antlaşması ile İtalya'ya bırakılmıştır."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "orta", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "3", "5", "7"], "B", "II. Meşrutiyet 1908'dir; Düyun-ı Umumiye 1881'de Muharrem Kararnamesi ile kurulmuştur; Trablusgarp Uşi ile bırakılmıştır.", "D → Y → D.", "Cevap 3. çıkış.",
 {"A": "Y2 doğru sanılmış.", "C": "Y1 yanlış, Y2 doğru sanılmış.", "D": "Y1 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/9.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 10 K9 D/Y Sanayi İnkılabı · kolay
b, hh = G.numarali("Defne'nin notları: Sanayi İnkılabı'nın sonuçları", ["Avrupa'da ham madde ihtiyacı arttı.", "Şehirlerin nüfusu azaldı.",
                   "Sömürgecilik yarışı hızlandı.", "İşçi sınıfı ortaya çıktı."])
G.save(g / "10.svg", b, hh)
S.append(Q(10, "görselli", "kolay", "şema",
 "Defne, Sanayi İnkılabı'nın sonuçlarıyla ilgili yukarıdaki notları almıştır.\n\n<b>Notlar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D, Y, D, D", "D, D, D, D", "Y, Y, D, D", "D, Y, Y, D"],
 "A", "Fabrikalar çevresinde şehirler büyümüş, nüfus artmıştır; diğerleri doğrudur.", "D, Y, D, D.", "Cevap D, Y, D, D.",
 {"B": "2. not yanlıştır.", "C": "1. not doğrudur.", "D": "3. not doğrudur."},
 beceri="bilgi değerlendirme", mantik="K9", gorsel="gorseller/10.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 11 K10 hata bulma Balkan Savaşları · kolay
b, hh = G.numarali("Emre'nin notları: Balkan Savaşları", ["I. Balkan Savaşı 1912'de başladı.", "Osmanlı Devleti, Selanik'i II. Balkan Savaşı'nda geri aldı.",
                   "Edirne, II. Balkan Savaşı'nda geri alındı.", "II. Balkan Savaşı'nda Bulgaristan komşularıyla savaştı."])
G.save(g / "11.svg", b, hh)
S.append(Q(11, "görselli", "kolay", "şema",
 "Emre, Balkan Savaşları ile ilgili yukarıdaki notları almıştır.\n\n<b>Emre'nin notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"], "B", "Selanik geri alınamamıştır; II. Balkan Savaşı'nda geri alınan şehir Edirne'dir.", "2 yanlış.", "Cevap 2.",
 {"A": "Doğru bilgi.", "C": "Doğru bilgi.", "D": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", gorsel="gorseller/11.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 12 K4 olumsuz uzun Fransız İhtilali etkileri · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "1789 Fransız İhtilali'nin yaydığı fikirler, kısa sürede Avrupa sınırlarını aşarak çok uluslu devletleri de etkilemiştir.\n\n"
 "<b>Aşağıdakilerden hangisi Fransız İhtilali'nin Osmanlı Devleti üzerindeki etkileri arasında gösterilemez?</b>",
 ["Milliyetçilik düşüncesinin etkisiyle Balkanlardaki bazı toplulukların bağımsızlık için ayaklanması",
  "Osmanlı aydınlarının özgürlük, eşitlik ve anayasal yönetim gibi kavramları tartışmaya başlaması",
  "Devletin farklı milletleri bir arada tutabilmek için Osmanlıcılık gibi düşüncelere yönelmesi",
  "Osmanlı Devleti'nin sanayileşmesini tamamlayarak Avrupa'nın en güçlü sanayi devletlerinden biri hâline gelmesi"],
 "D", "Osmanlı sanayileşememiştir; bu durum Fransız İhtilali'nin etkisi de değildir.", "D gerçek değildir.", "Cevap: güçlü sanayi devleti olması.",
 {"A": "Milliyetçiliğin etkisidir.", "B": "İhtilal fikirlerinin etkisidir.", "C": "Milliyetçiliğe karşı alınan önlemdir."},
 beceri="neden-sonuç", mantik="K4", kok_tipi="olumsuz"))

# 13 H1 anakronizm 1880 günlüğü · kolay
S.append(Q(13, "bağlam", "kolay", "metin",
 "Ali, 1880 yılında İstanbul'da yaşayan bir kişinin ağzından şu günlüğü yazmıştır:\n\n"
 "I. Sabah, Selanik'teki kardeşime telgrafla haber gönderdim.\n"
 "II. Öğleden sonra uçakla Selanik'e gidip akşam geri döndüm.\n"
 "III. Kahvehanede gazete okuyan bir grubun sohbetine katıldım.\n"
 "IV. Limanda buharlı bir geminin yük boşaltmasını izledim.\n\n"
 "<b>Ali'nin günlüğündeki hangi numaralı cümle dönemin koşullarına uygun değildir?</b>",
 ["I", "II", "III", "IV"],
 "B", "1880'de uçak yoktur; ilk motorlu uçuş 1903'te yapılmıştır.", "II anakronizm.", "Cevap II.",
 {"A": "Telgraf kullanılıyordu.", "C": "Gazete ve kahvehane vardı.", "D": "Buharlı gemiler kullanılıyordu."},
 beceri="dönem bağlamını değerlendirme", mantik="H1", baglam=True))

# 14 Tip3k analoji kapitülasyon · zor
S.append(Q(14, "uzun şıklı", "zor", "metin",
 "Kapitülasyonlar nedeniyle yabancı tüccarlar Osmanlı ülkesinde daha az vergi ödüyordu. Bu nedenle yerli üreticiler, yabancı malların ucuzluğu karşısında rekabet edemez hâle geldi.\n\n"
 "<b>Aşağıdakilerden hangisi bu duruma en çok benzemektedir?</b>",
 ["Bir mahalledeki esnafın, vergiden muaf tutulan büyük bir yabancı mağazanın düşük fiyatları karşısında müşteri kaybetmesi",
  "Bir esnafın, kaliteli ürün satarak yabancı mağazalarla rahatça rekabet etmesi",
  "Bütün mağazaların aynı oranda vergi ödediği bir çarşıda fiyatların eşit olması",
  "Bir yabancı mağazanın, yerli esnaftan daha fazla vergi ödemesi"],
 "A", "Eşit olmayan vergi yükü yerli üreticiyi rekabet dışı bırakır.", "Vergi ayrıcalığı → yerli kaybeder.", "Cevap: vergiden muaf yabancı mağaza karşısında esnaf.",
 {"B": "Eşitsizlik yoktur.", "C": "Ayrıcalık yoktur.", "D": "Durumun tersidir."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 15 K5 Venn I. ve II. Meşrutiyet · orta
b, hh = G.venn("I. Meşrutiyet", "II. Meşrutiyet", ["1876", "93 Harbi bahanesiyle meclis kapatıldı"], ["?"], ["1908", "İttihat ve Terakki etkili oldu"])
G.save(g / "15.svg", b, hh)
S.append(Q(15, "görselli", "orta", "şema",
 "Yukarıdaki şemada Osmanlı Devleti'ndeki iki meşrutiyet dönemiyle ilgili bazı bilgiler verilmiş, ortak özellik “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Padişahın yanında seçimle oluşan bir meclisin yönetime katılması", "Padişahlığın kaldırılması",
  "Cumhuriyet yönetimine geçilmesi", "Kadınlara milletvekili seçme hakkı tanınması"],
 "A", "Her iki dönemde de Kanun-ı Esasi yürürlükte, seçimle oluşan meclis vardır.", "Ortak: meclisli yönetim.", "Cevap: seçimle oluşan meclis.",
 {"B": "Saltanat 1922'de kaldırılmıştır.", "C": "Cumhuriyet 1923'tedir.", "D": "1934'tedir."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/15.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

for n, hd in [(1, "B"), (3, "C"), (6, "C"), (10, "C"), (12, "D"), (14, "D"), (15, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, "İTA.8.1.1", "Avrupa'daki Gelişmeler ve Osmanlı", 8, S, eski=True)
