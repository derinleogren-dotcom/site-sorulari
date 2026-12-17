import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
KL = "ITA811/T10"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
S = []

# 1 K3 Bağdat Demiryolu haritası · orta
h = I.Harita((26.0, 28.5, 50.5, 42.5), 1600).kara()
h.ok([(29.02, 41.0), (30.52, 39.78), (32.49, 37.87), (35.32, 37.0), (37.16, 36.2), (43.13, 36.34), (44.36, 33.31), (47.78, 30.5)], renk="#D9574F")
for (lo, la), r in (((29.02, 41.0), "1"), ((32.49, 37.87), "2"), ((37.16, 36.2), "3"), ((44.36, 33.31), "4"), ((47.78, 30.5), "5")):
    x, y = h.xy(lo, la); h.ham(I.halka_yazi(x, y, r, r=60, fs=54))
s = h.sahne(0)
S.append(Q(1, "görselli", "orta", "resim",
 "Almanya, 1903'te Osmanlı Devleti'nden Bağdat Demiryolu'nu yapma imtiyazını almıştır. Yukarıdaki haritada bu demiryolunun planlanan güzergâhı ve bazı durakları numaralarla gösterilmiştir. "
 "1 İstanbul (Haydarpaşa), 2 Konya, 3 Halep, 4 Bağdat, 5 Basra'dır.\n\n"
 "<b>Harita ve verilen bilgilere göre aşağıdakilerden hangisine ulaşılamaz?</b>",
 ["Hattın tamamının 1903 yılında bitirilerek işletmeye açıldığına", "Hattın Anadolu'yu Mezopotamya'ya bağlamayı amaçladığına",
  "Almanya'nın Osmanlı topraklarında ekonomik çıkar edindiğine", "Hattın Basra Körfezi'ne kadar uzanmasının planlandığına"],
 "A", "1903 imtiyazın alındığı yıldır; hattın ne zaman bitirildiği haritada ve metinde yer almaz (hat ancak 1940'ta tamamlanmıştır).", "İmtiyaz yılı ≠ bitiş yılı.", "Cevap: hattın 1903'te bitirildiği.",
 {"B": "Hat Konya'dan Bağdat'a uzanmaktadır.", "C": "İmtiyazı Almanya almıştır.", "D": "Son durak Basra'dır."},
 beceri="harita okuma", mantik="K3", gorsel=kay(s, 1), cizim=ciz("harita", "Anadolu-Irak kara haritası; demiryolu güzergâhı ve beş numaralı halka.", "Claude (vektorkit harita)")))

# 2 K2 Yunan isyanı · orta
S.append(Q(2, "bağlam", "orta", "metin",
 "Fransız İhtilali'nin yaydığı milliyetçilik fikirlerinden etkilenen Mora'daki Rumlar 1821'de ayaklandı. Osmanlı Devleti isyanı bastırmak üzereyken İngiltere, Fransa ve Rusya isyancıların yanında yer aldı. "
 "1827'de bu devletlerin donanmaları Navarin'de Osmanlı donanmasını yaktı. 1830'da Yunanistan bağımsızlığını kazanarak Osmanlı Devleti'nden ayrılan ilk millet oldu.\n\n"
 "<b>Bu bilgilere göre aşağıdaki yargılardan hangisine ulaşılabilir?</b>",
 ["Milliyetçi ayaklanmaların başarıya ulaşmasında büyük Avrupa devletlerinin desteği etkili olmuştur.", "Osmanlı Devleti Yunan isyanını kendi gücüyle sona erdirmiştir.",
  "Milliyetçilik fikri Osmanlı Devleti'ndeki topluluklar arasında hiç yayılmamıştır.", "Avrupa devletleri Osmanlı'nın toprak bütünlüğünü korumak için birlikte hareket etmiştir."],
 "A", "Yunan isyanı Avrupa devletlerinin askerî desteğiyle başarıya ulaşmıştır.", "İsyan + Avrupa desteği → bağımsızlık.", "Cevap: Avrupa devletlerinin desteği etkili olmuştur.",
 {"B": "Avrupa devletleri müdahale etmiş, Yunanistan bağımsız olmuştur.", "C": "İsyan milliyetçilikten etkilenmiştir.", "D": "Avrupa devletleri isyancıları desteklemiştir."},
 beceri="çıkarım", mantik="K2", baglam=True))

# 3 K7 toprak kayıpları sıralama · zor
b, hh = G.olay_kartlari(["Tunus Fransa tarafından işgal edildi.", "Cezayir Fransa tarafından işgal edildi.", "Trablusgarp İtalya'ya bırakıldı.",
                         "Mısır İngiltere tarafından işgal edildi.", "Avusturya-Macaristan Bosna-Hersek'i topraklarına kattı."])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "zor", "şema",
 "Yukarıdaki kartlarda, sömürgecilik yarışına giren Avrupa devletlerinin Osmanlı topraklarını ele geçirmesiyle ilgili bazı gelişmeler karışık olarak verilmiştir.\n\n<b>Bu gelişmelerin oluş sırası aşağıdakilerden hangisidir?</b>",
 ["II - IV - I - V - III", "I - II - IV - III - V", "II - I - V - IV - III", "II - I - IV - V - III"],
 "D", "Cezayir 1830, Tunus 1881, Mısır 1882, Bosna-Hersek 1908, Trablusgarp 1912.", "II → I → IV → V → III.", "Cevap II - I - IV - V - III.",
 {"A": "Tunus (1881) Mısır'dan (1882) öncedir.", "B": "Cezayir (1830) ilk kayıptır.", "C": "Mısır (1882) Bosna-Hersek'ten (1908) öncedir."},
 beceri="kronoloji", mantik="K7", gorsel="gorseller/3.svg", cizim=ciz("olay kartları", "Beş numaralı kart.")))

# 4 K8 kavram Islahat Fermanı · kolay
b, hh = G.kavram("", ["1856'da ilan edildi.", "Gayrimüslimlere geniş haklar tanıdı.",
                      "Avrupa'nın iç işlere karışmasını önlemek amaçlandı.", "Kırım Savaşı sonrasındaki barış görüşmeleri öncesinde ilan edildi."], merkez_q=True)
G.save(g / "4.svg", b, hh)
S.append(Q(4, "görselli", "kolay", "şema",
 "Yukarıdaki kavram haritasının merkezinde “?” ile gösterilen belgeyle ilgili bazı bilgiler verilmiştir.\n\n<b>“?” ile gösterilen belge aşağıdakilerden hangisidir?</b>",
 ["Islahat Fermanı", "Tanzimat Fermanı", "Kanun-ı Esasi", "Sened-i İttifak"],
 "A", "1856'da gayrimüslimlere geniş haklar tanıyan belge Islahat Fermanı'dır.", "1856 + gayrimüslim hakları → Islahat.", "Cevap: Islahat Fermanı.",
 {"B": "1839'da ilan edilmiştir.", "C": "1876'da ilan edilen anayasadır.", "D": "1808'de ayanlarla imzalanmıştır."},
 beceri="kavram tanıma", mantik="K8", gorsel="gorseller/4.svg", cizim=ciz("kavram haritası", "Merkez '?' ve dört bilgi.")))

# 5 K1 öncüllü Almanya-İtalya birliği · zor
S.append(Q(5, "öncüllü", "zor", "metin",
 "19. yüzyılda milliyetçilik fikri, birçok küçük devlete bölünmüş olan İtalyanları ve Almanları bir araya getirdi. İtalya 1870'te, Almanya 1871'de siyasi birliğini tamamladı. "
 "Bu iki devlet sömürge yarışına geç katıldı ve İngiltere ile Fransa'nın elindeki sömürgelere karşı yeni topraklar arayarak farklı ittifaklar kurmaya yöneldi.\n\n"
 "<b>Bu bilgilere göre,</b>\n\n"
 "I. Milliyetçilik, bazı topluluklar için birleştirici bir etki yapmıştır.\n"
 "II. Almanya ve İtalya, sömürge yarışında İngiltere'yi geride bırakmıştır.\n"
 "III. Avrupa'da yeni güç dengeleri ve ittifak arayışları ortaya çıkmıştır.\n\n"
 "<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 "C", "Milliyetçilik İtalya ve Almanya'yı birleştirmiştir (I); yeni ittifak arayışı güç dengesini değiştirmiştir (III); iki devlet yarışa geç katılmıştır (II ✗).", "I ✓, II ✗, III ✓.", "Cevap I ve III.",
 {"A": "III de doğrudur.", "B": "II yanlıştır.", "D": "II yanlıştır."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 6 S1 çizgi grafik Balta Limanı · orta
yil = [1820, 1830, 1838, 1850, 1860, 1870, 1880]
mal = [10, 12, 15, 35, 55, 70, 80]; tez = [100, 98, 95, 70, 45, 30, 20]
fig, ax = plt.subplots(figsize=(6.6, 3.6), dpi=280)
ax.plot(yil, mal, marker="o", color="#c0504d", lw=2.4, label="Gelen İngiliz kumaşı miktarı")
ax.plot(yil, tez, marker="s", color="#4f6fa5", lw=2.4, label="Çalışan yerli dokuma tezgâhı")
ax.axvline(1838, color="#555", ls="--", lw=1.2); ax.text(1838.6, 104, "1838", fontsize=11)
ax.set_ylim(0, 112); ax.set_yticks([]); ax.set_xticks(yil); ax.tick_params(axis="x", labelsize=10)
[ax.spines[k].set_visible(False) for k in ("top", "right", "left")]
ax.legend(fontsize=10, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=2)
ax.set_title("Osmanlı Devleti'nde kumaş ticareti (temsilî)", fontsize=12)
fig.savefig(g / "6.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(6, "grafikli", "orta", "grafik",
 "Yukarıdaki temsilî grafikte, 19. yüzyılda Osmanlı Devleti'ne gelen İngiliz kumaşı miktarı ile Osmanlı'da çalışan yerli dokuma tezgâhı sayısındaki değişim gösterilmiştir.\n\n"
 "<b>Grafikte 1838'den sonra görülen değişimin başlamasında aşağıdakilerden hangisi etkili olmuştur?</b>",
 ["Balta Limanı Ticaret Antlaşması ile İngiliz tüccarlara düşük gümrük vergisi ve serbest ticaret ayrıcalığı tanınması",
  "Düyun-ı Umumiye İdaresi'nin kurularak bazı vergi gelirlerinin yabancı alacaklılara bırakılması",
  "Islahat Fermanı ile gayrimüslimlere geniş haklar tanınması",
  "Kanun-ı Esasi'nin ilan edilerek Meclis-i Mebusan'ın açılması"],
 "A", "1838 Balta Limanı Antlaşması İngiliz mallarının ucuza girmesini sağlamış, yerli dokuma gerilemiştir.", "1838 → İngiliz malı ↑, yerli tezgâh ↓.", "Cevap: Balta Limanı Ticaret Antlaşması.",
 {"B": "1881'dedir, değişim daha önce başlamıştır.", "C": "Siyasi-hukuki bir düzenlemedir.", "D": "1876'dadır ve siyasi bir gelişmedir."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/6.png", cizim=ciz("çizgi grafik", "İki seri, 1838 kesikli çizgi.", "matplotlib")))

# 7 K13 kartlar Fransız İhtilali etkileri · kolay
b, hh = G.kartlar([("Elif", "Milliyetçilik fikri, Osmanlı'daki farklı milletleri etkiledi.", 1),
                   ("Can", "İhtilalden hemen sonra Osmanlı'da padişahlık kaldırıldı.", 0),
                   ("Defne", "İhtilal, Osmanlı'nın toprak bütünlüğünü güçlendirdi.", 3),
                   ("Emre", "Sırplar 1804'te Osmanlı yönetimine karşı ayaklandı.", 2)])
G.save(g / "7.svg", b, hh)
S.append(Q(7, "görselli", "kolay", "şema",
 "Öğrenciler, Fransız İhtilali'nin Osmanlı Devleti'ne etkileriyle ilgili yukarıdaki bilgileri paylaşmıştır.\n\n<b>Hangi öğrencilerin paylaştığı bilgi doğrudur?</b>",
 ["Elif ve Emre", "Elif ve Can", "Can ve Defne", "Defne ve Emre"],
 "A", "Milliyetçilik Osmanlı'daki milletleri etkilemiş, ilk isyanlardan biri 1804 Sırp isyanıdır; saltanat 1922'de kalkmış, ihtilal toprak bütünlüğünü zayıflatmıştır.", "Elif ✓, Can ✗, Defne ✗, Emre ✓.", "Cevap Elif ve Emre.",
 {"B": "Saltanat 1922'de kaldırılmıştır.", "C": "İkisi de yanlıştır.", "D": "Defne yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/7.svg", cizim=ciz("öğrenci kartları", "Dört öğrenci bilgisi.")))

# 8 Tip3c 1908 gelişmeleri · zor
S.append(Q(8, "bağlam", "zor", "metin",
 "1908 yılında II. Meşrutiyet ilan edildikten kısa süre sonra Osmanlı Devleti'nde siyasi tartışmalar ve karışıklıklar arttı. Aynı yıl Bulgaristan bağımsızlığını ilan etti, "
 "Avusturya-Macaristan yönetimindeki Bosna-Hersek'i topraklarına kattığını duyurdu, Girit ise Yunanistan'a bağlandığını açıkladı.\n\n"
 "<b>Bu üç gelişmenin ortak nedeni olarak aşağıdakilerden hangisi gösterilebilir?</b>",
 ["Osmanlı'da yaşanan siyasi karışıklıktan yararlanılmak istenmesi", "Osmanlı Devleti'nin Trablusgarp Savaşı'nda yenilmesi",
  "Osmanlı Devleti'nin I. Dünya Savaşı'na girmesi", "Kanun-ı Esasi'nin ilk kez ilan edilmesi"],
 "A", "Meşrutiyetin ilanı sonrası iç karışıklık, Balkan devletleri ve Avusturya için fırsat olmuştur.", "1908 iç karışıklık → fırsatçı adımlar.", "Cevap: siyasi karışıklıktan yararlanma.",
 {"B": "Trablusgarp Savaşı 1911'dedir.", "C": "1914'tedir.", "D": "Kanun-ı Esasi ilk kez 1876'da ilan edilmiştir."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 9 K12 ağaç Y-D-Y · orta
b, hh = G.agac(["Osmanlı ilk dış borcunu Düyun-ı Umumiye kurulduktan sonra almıştır.", "Islahat Fermanı 1856'da ilan edilmiştir.", "Mısır 1882'de Rusya tarafından işgal edilmiştir."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "orta", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "4", "6", "8"], "C", "İlk dış borç 1854, Düyun-ı Umumiye 1881'dir (Y); Islahat 1856 (D); Mısır'ı İngiltere işgal etmiştir (Y).", "Y → D → Y.", "Cevap 6. çıkış.",
 {"A": "Y1 doğru sanılmış.", "B": "Y1 doğru, Y2 yanlış sanılmış.", "D": "Y2 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/9.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 10 K9 D/Y Berlin Antlaşması · orta
b, hh = G.numarali("Ali'nin notları: Berlin Antlaşması (1878)", ["Paris'te imzalandı.", "Bulgaristan tam bağımsızlık kazandı.",
                   "Sırbistan, Karadağ ve Romanya bağımsız oldu.", "Kars, Ardahan ve Batum Rusya'ya bırakıldı."])
G.save(g / "10.svg", b, hh)
S.append(Q(10, "görselli", "orta", "şema",
 "Ali, 1877-1878 Osmanlı-Rus Savaşı'ndan sonra imzalanan Berlin Antlaşması ile ilgili yukarıdaki notları almıştır.\n\n<b>Notlar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["D, Y, D, D", "Y, Y, D, D", "Y, D, D, D", "Y, Y, D, Y"],
 "B", "Antlaşma Berlin'de imzalanmış, Bulgaristan özerk prenslik olmuştur; Sırbistan, Karadağ, Romanya bağımsız olmuş, Kars-Ardahan-Batum Rusya'ya bırakılmıştır.", "Y, Y, D, D.", "Cevap Y, Y, D, D.",
 {"A": "Antlaşma Berlin'de imzalanmıştır.", "C": "Bulgaristan yalnızca özerklik kazanmıştır.", "D": "Kars, Ardahan ve Batum Rusya'ya bırakılmıştır."},
 beceri="bilgi değerlendirme", mantik="K9", gorsel="gorseller/10.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 11 K10 hata bulma Sanayi İnkılabı · kolay
b, hh = G.numarali("Emre'nin notları: Sanayi İnkılabı", ["İlk olarak Fransa'da başladı.", "Buhar gücü üretimde kullanılmaya başlandı.",
                   "Kırsaldan şehirlere göç arttı.", "Ham madde ve pazar ihtiyacı arttı."])
G.save(g / "11.svg", b, hh)
S.append(Q(11, "görselli", "kolay", "şema",
 "Emre, 18. yüzyılın ikinci yarısında başlayan Sanayi İnkılabı ile ilgili yukarıdaki notları almıştır.\n\n<b>Emre'nin notlarındaki bilgi hatası hangi numaralı cümlededir?</b>",
 ["1", "2", "3", "4"], "A", "Sanayi İnkılabı İngiltere'de başlamıştır.", "1 yanlış.", "Cevap 1.",
 {"B": "Doğru bilgi.", "C": "Doğru bilgi.", "D": "Doğru bilgi."},
 beceri="hata bulma", mantik="K10", gorsel="gorseller/11.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 12 K4 olumsuz denge politikası · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "19. yüzyılda gücü azalan Osmanlı Devleti, büyük Avrupa devletleri arasındaki çıkar çatışmalarından yararlanmaya, bir devleti diğerine karşı kullanarak varlığını korumaya çalıştı. Bu politikaya “denge politikası” denir.\n\n"
 "<b>Aşağıdakilerden hangisi Osmanlı Devleti'nin denge politikasına örnek gösterilemez?</b>",
 ["Borçlarını ödeyemeyince alacaklı devletlerin temsilcilerinden oluşan Düyun-ı Umumiye İdaresi'nin kurulmasını kabul etmek zorunda kalması",
  "Kırım Savaşı'nda Rusya'ya karşı İngiltere ve Fransa'nın desteğini alarak savaştan kazançlı çıkmaya çalışması",
  "Mısır Valisi Mehmet Ali Paşa'nın isyanı karşısında Rusya'dan yardım isteyerek isyanı durdurmaya çalışması",
  "20. yüzyılın başında İngiltere ve Fransa'nın baskısına karşı Almanya ile yakınlaşarak ona demiryolu imtiyazı vermesi"],
 "A", "Düyun-ı Umumiye bir devleti diğerine karşı kullanma değil, borç nedeniyle mali denetimi kabul etmedir.", "A çatışmadan yararlanma değildir.", "Cevap: Düyun-ı Umumiye'nin kabulü.",
 {"B": "Rusya'ya karşı İngiltere-Fransa kullanılmıştır.", "C": "Mehmet Ali'ye karşı Rusya'dan yararlanılmıştır.", "D": "İngiltere-Fransa'ya karşı Almanya'ya yaklaşılmıştır."},
 beceri="kavram uygulama", mantik="K4", kok_tipi="olumsuz"))

# 13 H1 gazete manşetleri · kolay
manset = [("I", "Kırım'da müttefik ordular Sivastopol önünde!"), ("II", "Kanun-ı Esasi ilan edildi, ilk meclis toplanıyor!"),
          ("III", "Hürriyet ilan edildi, Meclis yeniden açılıyor!"), ("IV", "Trablusgarp'a İtalyan çıkarması!")]
fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=260); ax.set_xlim(0, 2); ax.set_ylim(0, 2); ax.axis("off")
for i, (r, t) in enumerate(manset):
    x0, y0 = (i % 2) * 1.0 + 0.04, (1 - i // 2) * 1.0 + 0.05
    ax.add_patch(FancyBboxPatch((x0, y0), 0.92, 0.88, boxstyle="round,pad=0.0,rounding_size=0.03", fc="#f6efdc", ec="#6b5a3a", lw=1.6))
    ax.add_patch(FancyBboxPatch((x0 + 0.03, y0 + 0.66), 0.86, 0.17, boxstyle="square,pad=0", fc="#6b5a3a", ec="none"))
    ax.text(x0 + 0.46, y0 + 0.745, f"GAZETE  {r}", color="white", ha="center", va="center", fontsize=12, weight="bold")
    import textwrap
    ax.text(x0 + 0.46, y0 + 0.35, "\n".join(textwrap.wrap(t, 24)), ha="center", va="center", fontsize=12.5, weight="bold", color="#2b2416")
fig.savefig(g / "13.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(13, "görselli", "kolay", "resim",
 "Defne, Osmanlı Devleti'nin son döneminde yayımlanmış olabilecek gazete manşetlerini canlandırarak yukarıdaki etkinliği hazırlamıştır.\n\n<b>Bu manşetlerden hangisi 1876 yılında yayımlanmış olabilir?</b>",
 ["I", "II", "III", "IV"], "B", "Kanun-ı Esasi 1876'da ilan edilmiş, I. Meşrutiyet başlamıştır.", "1876 = Kanun-ı Esasi → II.", "Cevap II.",
 {"A": "Kırım Savaşı 1853-1856'dır.", "C": "II. Meşrutiyet 1908'dedir.", "D": "Trablusgarp Savaşı 1911'dedir."},
 beceri="kronoloji", mantik="H1", gorsel="gorseller/13.png", cizim=ciz("gazete manşetleri", "Dört temsilî gazete kutusu.", "matplotlib")))

# 14 Tip3k analoji milliyetçilik · orta
S.append(Q(14, "uzun şıklı", "orta", "metin",
 "Öğretmen şu benzetmeyi yapmıştır: “Çok sayıda ailenin yüzyıllarca birlikte yaşadığı büyük bir konak düşünün. Bir gün ailelerden biri ‘Kendi evimizi kurmak istiyoruz.’ diyerek konaktan ayrılıyor. "
 "Ardından diğer aileler de aynı isteği dile getiriyor ve konak giderek boşalıyor.”\n\n"
 "<b>Öğretmenin bu benzetmeyle anlattığı gelişme aşağıdakilerden hangisidir?</b>",
 ["Fransız İhtilali ile yayılan milliyetçilik düşüncesinin, çok uluslu Osmanlı Devleti'ndeki toplulukları bağımsızlık arayışına yöneltmesi",
  "Sanayi İnkılabı'ndan sonra Osmanlı ülkesinin Avrupa'da üretilen ucuz malların satıldığı bir açık pazar hâline gelmesi",
  "Kapitülasyonlar nedeniyle yabancı tüccarların Osmanlı ülkesinde yerli tüccarlardan daha ayrıcalıklı duruma gelmesi",
  "Düyun-ı Umumiye İdaresi ile Osmanlı Devleti'nin bazı vergi gelirlerinin yabancı alacaklıların denetimine geçmesi"],
 "A", "Konaktan ayrılan aileler, milliyetçilikle bağımsızlık isteyen toplulukları anlatır.", "Konak = çok uluslu devlet, ayrılan aile = bağımsızlık.", "Cevap: milliyetçilik.",
 {"B": "Ekonomik etkidir; ayrılma yoktur.", "C": "Ticari ayrıcalıktır.", "D": "Mali denetimdir."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 15 K5 Venn İttifak-İtilaf · kolay
b, hh = G.venn("Üçlü İttifak", "Üçlü İtilaf", ["Almanya", "Avusturya-", "Macaristan", "İtalya"], ["?"], ["İngiltere", "Fransa", "Rusya"])
G.save(g / "15.svg", b, hh)
S.append(Q(15, "görselli", "kolay", "şema",
 "Yukarıdaki şemada I. Dünya Savaşı öncesinde Avrupa'da kurulan iki bloğun üyeleri verilmiş, iki bloğun ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Ham madde, pazar ve sömürge rekabeti içinde olmak", "I. Dünya Savaşı'nda Osmanlı Devleti ile aynı safta savaşmak",
  "Siyasi birliğini 19. yüzyılın sonunda kurmuş olmak", "Hiçbir sömürgeye sahip olmamak"],
 "A", "İki blok da sanayileşmiş, sömürge ve pazar için rekabet eden devletlerden oluşur.", "Ortak: sömürge-pazar rekabeti.", "Cevap: sömürge rekabeti.",
 {"B": "Yalnız İttifak'taki Almanya ve Avusturya-Macaristan Osmanlı ile aynı safta savaşmıştır.", "C": "Yalnız Almanya ve İtalya için geçerlidir.", "D": "İngiltere ve Fransa geniş sömürgelere sahiptir."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/15.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

for n, hd in [(1, "B"), (4, "C"), (6, "D"), (8, "C"), (12, "D"), (15, "B")]: tasi(S[n - 1], hd)
set_yaz(KL, "İTA.8.1.1", "Avrupa'daki Gelişmeler ve Osmanlı", 10, S, eski=True)
