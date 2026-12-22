# FB.7.1.1 Uzay teknolojileri · 50 test + 15 OYSS (v3, 22.12.2026)
from ciz import *
import matplotlib, numpy as np
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch
KOD = "FB.7.1.1"
AD = "Uzay araştırmaları için geliştirilen teknolojileri karşılaştırabilme"
SON = " No text, letters or numbers anywhere. Do NOT draw any empty box, frame or blank band under the panels; panels fill the image width."
CIZ, GEM = {}, {}

# ---------- yardımcı çizimler
def venn3():
    def f(ax):
        for (x, y), c, t, (tx, ty) in (((-.75, .55), "#bbdefb", "Uzay istasyonu", (-1.6, 2.45)), ((.75, .55), "#ffe0b2", "Hubble Uzay Teleskobu", (1.75, 2.45)), ((0, -.75), "#c8e6c9", "Mars'taki gezgin araç", (0, -2.65))):
            ax.add_patch(Circle((x, y), 1.55, fc=c, ec="none", alpha=.45)); ax.add_patch(Circle((x, y), 1.55, fc="none", ec="#333", lw=1.4))
            ax.text(tx, ty, t, ha="center", va="center", fontsize=10.5, weight="bold")
        for n, x, y in ((1, -1.5, .95), (2, 0, 1.3), (3, 1.5, .95), (4, 0, .1), (5, -.95, -.35), (6, .95, -.35), (7, 0, -1.6)):
            ax.text(x, y, str(n), ha="center", va="center", fontsize=13, weight="bold")
        ax.set_xlim(-3.6, 3.9); ax.set_ylim(-2.95, 2.75); ax.set_aspect("equal"); ax.axis("off")
    return (f, (5.2, 4))
def yukseklik():
    def f(ax):
        for x, y, s, e in (([0, .3, 14], [0, 680, 680], "-", "K"), ([0, .3, 11.7, 12, 14], [0, 330, 330, 0, 0], "--", "L"), ([0, 14], [4, 4], ":", "M")):
            ax.plot(x, y, s, lw=2.6, color="#263238")
        for x, y, t in ((7, 712, "K"), (6, 362, "L"), (7, 36, "M")): ax.text(x, y, t, fontsize=13, weight="bold", ha="center")
        ax.set_xticks(range(0, 15, 2)); ax.set_xlim(0, 14); ax.set_ylim(0, 800); ax.set_xlabel("Geçen süre (gün)", fontsize=10); ax.set_ylabel("Yerden yükseklik (km)", fontsize=10)
        ax.grid(alpha=.3); ax.spines[["top", "right"]].set_visible(False)
    return (f, (5.2, 3.2))
def zaman():
    Z = [("2011", "RASAT\n(gözlem uydusu)"), ("2012", "Göktürk-2\n(gözlem uydusu)"), ("Nisan 2023", "İMECE\n(gözlem uydusu)"), ("Ocak 2024", "Alper Gezeravcı\n(uzay istasyonuna\ninsanlı görev)"), ("Temmuz 2024", "Türksat 6A\n(haberleşme uydusu)")]
    def f(ax):
        ax.annotate("", (5.35, 0), (-.5, 0), arrowprops=dict(arrowstyle="-|>", lw=2, color="#37474f"))
        for i, (y, t) in enumerate(Z):
            s = 1 if i % 2 == 0 else -1
            ax.add_patch(Circle((i, 0), .07, fc="#ff9800", ec="#333", zorder=3)); ax.plot([i, i], [0, .42 * s], c="#777", lw=1)
            ax.text(i, -.2 * s, y, ha="center", va="center", fontsize=10, weight="bold")
            ax.text(i, .8 * s, t, ha="center", va="center", fontsize=9.5, bbox=dict(boxstyle="round,pad=.35", fc="#e3f2fd", ec="#1565c0"))
        ax.set_xlim(-.85, 5.4); ax.set_ylim(-1.35, 1.3); ax.axis("off")
    return (f, (6, 3))
def iki_zincir(R):
    def f(ax):
        for r, (ad, ks) in enumerate(R):
            y = -r * 1.5; ax.text(-.1, y, ad, fontsize=13, weight="bold", ha="center", va="center")
            for i, t in enumerate(ks):
                x = .35 + i * 2.05; ax.add_patch(Rectangle((x, y - .45), 1.65, .9, fc="#fffde7", ec="#444", lw=1.2)); ax.text(x + .825, y, t, ha="center", va="center", fontsize=9.5)
                if i < len(ks) - 1: ax.annotate("", (x + 2.03, y), (x + 1.67, y), arrowprops=dict(arrowstyle="-|>", lw=1.5, color="#444"))
        ax.set_xlim(-.4, 8.3); ax.set_ylim(-(len(R) - 1) * 1.5 - .55, .55); ax.axis("off")
    return (f, (6, 2.2))
def aylik():
    ay_ = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]
    def f(ax):
        ax.plot(ay_, [29, 28, 29, 28, 29, 29, 28, 29, 29, 29, 28, 29], "-o", c="#263238", ms=4); ax.plot(ay_, [9, 10, 12, 14, 18, 24, 27, 27, 23, 17, 12, 8], "--s", c="#263238", ms=4)
        ax.text(1.5, 30.3, "K", fontsize=13, weight="bold"); ax.text(1.5, 12.7, "L", fontsize=13, weight="bold")
        ax.set_ylim(0, 34); ax.set_ylabel("Gözlem yapılan gün sayısı", fontsize=10); ax.grid(alpha=.3); ax.spines[["top", "right"]].set_visible(False)
    return (f, (5.6, 3.2))
def ikili(kat, a, b, ea, eb, yl):
    def f(ax):
        x = np.arange(len(kat)); ax.bar(x - .2, a, .38, fc="#b0bec5", ec="#333", label=ea); ax.bar(x + .2, b, .38, fc="#fff", ec="#333", hatch="///", label=eb)
        for i in range(len(kat)):
            ax.text(i - .2, a[i] + .12, str(a[i]), ha="center", fontsize=10); ax.text(i + .2, b[i] + .12, str(b[i]), ha="center", fontsize=10)
        ax.set_xticks(x); ax.set_xticklabels(kat, fontsize=10); ax.set_ylabel(yl, fontsize=10); ax.set_ylim(0, max(a + b) * 1.25); ax.legend(fontsize=9.5, frameon=False, ncol=2, loc="upper center"); ax.spines[["top", "right"]].set_visible(False)
    return (f, (5.2, 3.1))
def grid6(h, w=21):
    def f(ax):
        for i, t in enumerate(h):
            r, c = divmod(i, 3); ax.add_patch(Rectangle((c, 1 - r), 1, 1, fc="#f5f9ff", ec="#37474f", lw=1.4))
            ax.text(c + .07, 1 - r + .85, str(i + 1), fontsize=11, weight="bold", va="center"); ax.text(c + .5, 1 - r + .42, sm_sar(t, w), ha="center", va="center", fontsize=9.5)
        ax.set_xlim(-.01, 3.01); ax.set_ylim(-.02, 2.02); ax.axis("off")
    return (f, (6, 2.5))

# ---------- kodla çizilenler
CIZ["P02"] = sm_tablo(["Özellik", "K", "L", "M", "N"], [["Dünya'nın çevresinde dolanır", "✓", "✓", "✗", "✗"], ["İçinde insan yaşar", "✓", "✗", "✗", "✗"], ["Gök cisimlerini gözler", "✗", "✓", "✓", "✗"], ["Başka bir gök cisminin yüzeyinde gezer", "✗", "✗", "✗", "✓"]], [4.4, 1, 1, 1, 1], (5.6, 2.8), 10.5)
CIZ["P04"] = cubuk(["Haberleşme", "Gözlem", "Konum\nbelirleme", "Hava\ntahmini"], [16, 12, 7, 5], "Uydu sayısı", "#90a4ae")
_f4 = CIZ["P04"][0]
CIZ["P04"] = (lambda ax: (_f4(ax), ax.set_yticks(range(0, 17, 4)), ax.set_ylim(0, 18)), (5, 3))
CIZ["P05"] = sm_tablo(["Uydu", "Görevi", "Uzaya gönderildiği yıl", "Ayırt edebildiği en küçük ayrıntı"], [["RASAT", "Yeryüzünü gözleme", "2011", "7,5 m"], ["Göktürk-2", "Yeryüzünü gözleme", "2012", "2,5 m"], ["İMECE", "Yeryüzünü gözleme", "2023", "1 m'den küçük"], ["Türksat 6A", "Haberleşme", "2024", "Yer görüntüsü almaz"]], [1.7, 2.2, 1.8, 2.3], (6, 3), 9.5)
CIZ["P09"] = sm_tablo(["Araç", "Yerden yükseklik (yaklaşık)", "Bir turunun süresi (yaklaşık)"], [["Uzay istasyonu", "400 km", "92 dakika"], ["RASAT uydusu", "700 km", "98 dakika"], ["Konum uydusu", "20 200 km", "12 saat"], ["Türksat 6A", "35 786 km", "24 saat"]], [2, 2.3, 2.3], (5.8, 2.6), 10)
CIZ["P14"] = sm_anahtar([("Yeryüzünde mi çalışır?", "Evet", "Yer teleskobu"), ("İçinde insan yaşar mı?", "Evet", "Uzay istasyonu"), ("Dünya'nın çevresinde mi dolanır?", "Evet", "Gezgin araç")], "Haberleşme uydusu", (6, 4.2), 30, 18, "Uzay teknolojisi")
CIZ["P15"] = sm_is_cizelgesi([("Roketin\n1. kademesi", [(0, 3, "m")]), ("Roketin\n2. kademesi", [(3, 35, "m")]), ("Uydu", [(35, 60, "u")])], [(0, "0"), (3, "3"), (15, "15"), (35, "35"), (60, "60\n(dakika)")], {"m": ("Motoru çalışıyor", "#cfd8dc", ""), "u": ("Yörüngede kendi başına dolanıyor", "#fff", "///")}, (6, 3))
CIZ["P17"] = sm_tablo(["Gezgin araç", "Mars'a iniş yılı", "Kütlesi (yaklaşık)", "Enerji kaynağı"], [["Sojourner", "1997", "11 kg", "Güneş paneli"], ["Opportunity", "2004", "185 kg", "Güneş paneli"], ["Curiosity", "2012", "899 kg", "Nükleer pil"], ["Perseverance", "2021", "1025 kg", "Nükleer pil"]], [2, 1.8, 2, 2], (6, 2.6), 10)
CIZ["P18"] = venn3()
CIZ["P21"] = sm_tablo(["Uzay sondası", "Hedefi", "Hedefin Güneş'e yakınlık sırası", "Hedefe varış süresi (yaklaşık)"], [["Voyager 1", "Satürn", "Jüpiter'den uzak", "3 yıl"], ["Juno", "Jüpiter", "Dördü içinde en yakın", "5 yıl"], ["Cassini", "Satürn", "Jüpiter'den uzak", "7 yıl"], ["New Horizons", "Plüton", "Dördü içinde en uzak", "9,5 yıl"]], [2, 1.3, 2.3, 2.1], (6, 3), 9.5)
CIZ["P24"] = sm_kart([("K", "Dünya'yı 90 dakikada dolanır; laboratuvarı ve uyku bölmeleri vardır."), ("L", "1977'de yola çıktı; Jüpiter ve Satürn'ün yanından geçip uzaklaştı."), ("M", "Roket gibi kalktı, planör gibi piste indi; koltukları ve yük bölümü vardı."), ("N", "Mars'ta altı tekerleğiyle ilerler; komutlarını Dünya'dan alır.")], (6, 2.9), 32)
CIZ["P27"] = sm_tablo(["Ortam", "Cisimler havada süzülür mü?", "Bir görevin süresi", "Araştırmacı bulunur mu?"], [["Uzay istasyonu", "Evet", "Aylarca", "Evet"], ["Uzay mekiği", "Evet", "En çok 18 gün", "Evet"], ["Gözlem uydusu", "Evet", "Yıllarca", "Hayır"], ["Okul laboratuvarı", "Hayır", "Yıllarca", "Evet"]], [2, 2.1, 1.7, 2], (6, 2.8), 9.5)
CIZ["P28"] = cubuk(["Dünya", "Mars", "Jüpiter", "Satürn"], [100, 43, 4, 1], "Aynı panelin ürettiği\nelektrik (Dünya = 100)", "#ffcc80")
CIZ["P30"] = sm_tablo(["No", "Bölüm", "Yusuf'un yazdığı"], [["1", "Benzerlik", "İkisinin de içinde insan bulunmaz."], ["2", "Benzerlik", "İkisi de topladığı veriyi Dünya'ya gönderir."], ["3", "Farklılık", "Gezgin araç yüzeyde ilerler, gözlem uydusu yörüngede dolanır."], ["4", "Farklılık", "Gözlem uydusu roketle gönderilir, gezgin araç uzaya kendi motoruyla çıkar."]], [.7, 1.6, 5.4], (6, 2.9), 10)
CIZ["P31"] = yukseklik()
CIZ["P33"] = zaman()
CIZ["P34"] = sm_tablo(["Roket", "400 km yüksekliğe taşıyabildiği en büyük yük", "36 000 km yüksekliğe taşıyabildiği en büyük yük"], [["K", "8000 kg", "2500 kg"], ["L", "14 000 kg", "4000 kg"], ["M", "17 000 kg", "5500 kg"], ["N", "23 000 kg", "8000 kg"]], [1, 3, 3], (5.8, 2.7), 10)
CIZ["P39"] = iki_zincir([("K", ["Bulutlar", "Uydu", "Yer istasyonu", "Hava haritası"]), ("L", ["Televizyon\nstüdyosu", "Uydu", "Çanak anten", "Televizyon"])])
CIZ["P41"] = aylik()
CIZ["P43"] = sm_tablo(["Uçuş", "Uçuş yüksekliği", "Takılan kamera", "Ayırt edilen en küçük çizgi"], [["1", "20 m", "A", "3 cm"], ["2", "40 m", "A", "6 cm"], ["3", "20 m", "B", "1 cm"], ["4", "40 m", "B", "2 cm"]], [1, 2, 2, 2.4], (5.6, 2.5), 10)
CIZ["P46"] = sm_tablo(["Teleskop", "Bulunduğu yer", "Ana aynasının çapı"], [["RTT150", "Antalya, Bakırlıtepe (2500 m)", "1,5 m"], ["DAG", "Erzurum, Karakaya Tepeleri (3170 m)", "4 m"], ["Hubble", "Dünya'nın çevresinde yörünge", "2,4 m"], ["James Webb", "Dünya'dan 1,5 milyon km uzakta", "6,5 m"]], [1.8, 3.6, 2], (5.8, 2.7), 10)
CIZ["P47"] = sm_tablo(["Araç ya da gök cismi", "Dünya'dan uzaklığı (yaklaşık)"], [["Uzay istasyonu", "400 km"], ["Hubble Uzay Teleskobu", "550 km"], ["Uzay mekiğinin çıkabildiği en uzak yer", "600 km"], ["Ay", "384 000 km"], ["James Webb Uzay Teleskobu", "1 500 000 km"]], [3.6, 2.6], (5.4, 2.7), 10)
CIZ["P49"] = sm_tablo(["Seçenek", "Görebildiği en küçük ayrıntı", "Görebildiği yüzey", "Toplam süre", "İçinde insan var mı?"], [["K: Yanından geçen sonda", "0,5 km", "%20", "5 yıl", "Yok"], ["L: Çevresinde dolanan sonda", "0,5 km", "%95", "9 yıl", "Yok"], ["M: İnsanlı uzay aracı", "0,1 km", "%95", "8 yıl", "Var"], ["N: Uzay teleskobu", "150 km", "%95", "1 yıl", "Yok"]], [2.7, 1.8, 1.5, 1.2, 1.4], (6, 3.1), 9.5)
CIZ["P50"] = sm_tablo(["1. grup", "2. grup", "Henüz yerleştirilmeyenler"], [["Uzay istasyonu", "Haberleşme uydusu", "Hubble Uzay Teleskobu"], ["Uzay mekiği", "Uzay sondası", "İstasyona astronot götüren kapsül"], ["", "Gezgin araç", ""]], [2, 2.1, 2.8], (5.8, 2.1), 10)
CIZ["P52"] = sm_tablo(["Teknoloji", "Görev yeri", "İçinde insan yaşar mı?", "Başlıca görevi"], [["Uzay istasyonu", "Dünya'nın yörüngesi", "K", "Uzun süreli deneyler yapmak"], ["Haberleşme uydusu", "L", "Hayır", "Yayın ve görüşme aktarmak"], ["Gezgin araç", "Bir gök cisminin yüzeyi", "Hayır", "M"], ["Yer teleskobu", "Gözlemevi", "Hayır", "Gök cisimlerini gözlemek"]], [2, 2.2, 1.7, 2.4], (6, 3), 9.5)
CIZ["P55"] = ikili(["Haberleşme", "Yeryüzü gözlemi", "Bilimsel araştırma"], [4, 1, 1], [6, 5, 2], "2010", "2020", "Uydu sayısı")
CIZ["P58"] = sm_tablo(["Sıra", "Ortak özellikleri", "Farklı özellikleri"], [["1", "İkisi de insansızdır.", "Uydu Dünya'nın çevresinde dolanır, sonda uzak gök cisimlerine gider."], ["2", "İkisi de uzaya roketle taşınır.", "Uydu Dünya ile haberleşir, sonda veri göndermeyi bırakıp yalnız kayıt tutar."], ["3", "İkisi de yalnız gökyüzündeki cisimleri inceler.", "Haberleşme uydusu yayın aktarır, sonda yayın aktarmak için kullanılmaz."]], [.8, 3, 4], (6, 3.1), 10)
CIZ["P60"] = cubuk(["Ay", "Mars", "Jüpiter", "Satürn"], [0.02, 12, 43, 79], "Komutun varış süresi (dakika)", "#b0bec5")
CIZ["P62"] = grid6(["Dünya'nın çevresinde dolanır.", "İçinde astronotlar yaşar.", "Başka gezegenlerin yakınına gider.", "İçinde insan bulunmaz.", "Verilerini Dünya'ya gönderir.", "Görevine gözlemevinde devam eder."])
CIZ["P64"] = sm_tablo(["Araç", "Venüs'te bulunacağı yer", "Karşılaştığı koşul", "Beklenen çalışma süresi"], [["Yörünge aracı", "Bulutların çok üstü", "Kalın bulutlar yüzeyi örter; radarla görür.", "Yıllarca"], ["Balon", "Bulutların içi (55 km)", "Sıcaklık Dünya'daki sıcak bir güne yakındır.", "Haftalarca"], ["Yüzeye inen araç", "Gezegenin yüzeyi", "Yüzey yaklaşık\n465 °C sıcaklıktadır.", "Birkaç saat"]], [1.7, 2, 3, 1.7], (6, 3.1), 9.5)

# ---------- üretilen görseller
GEM["P01"] = ("Four equal panels in one row, each showing a solid black silhouette on a plain pale-grey background, like shadow-puppet cards. Panel 1: a six-wheeled planetary rover in side view with a tall camera mast and a robotic arm. Panel 2: a slim multi-stage rocket standing upright with small fins at the bottom and a pointed nose, no wings. Panel 3: a large space station seen from the front, long truss with eight big rectangular solar wings and several cylindrical modules in the centre. Panel 4: a winged space shuttle orbiter in side view, three landing wheels lowered, tail fin clearly visible, nose slightly up as if landing. All four silhouettes about the same height. Do not show ground, planets, people or flames." + SON, ["K", "L", "M", "N"])
GEM["P03"] = ("Two equal wide panels side by side, dark space background with the curved blue-green edge of the Earth and its thin atmosphere at the bottom of both panels. Panel 1 (left): a small box-shaped satellite with two solar wings; its camera lens points DOWN to the Earth and a faint transparent cone of view reaches the land surface. Panel 2 (right): a cylindrical space telescope with two solar wings, its open tube pointing UP and away from the Earth toward a distant spiral galaxy, a faint transparent cone of view opening toward the galaxy. Both craft float at the same height, clearly above the atmosphere. Both have solar panels of similar size. No astronauts, no rocket, no other satellites." + SON, ["K", "L"])
GEM["P06"] = ("Four equal panels in one row, each showing one adult at work. Panel 1: a woman floating inside a space-station module in a blue flight suit, feet off the floor, holding a small transparent box with a green seedling, round window behind her showing the Earth. Panel 2: a woman technician in a white clean-room suit and hair cover, standing on the floor and fastening a solar wing to a satellite in a bright assembly hall. Panel 3: a man in a warm sweater at night inside an open observatory dome, looking at a computer screen that shows a star cluster, a large telescope behind him pointing to the starry opening. Panel 4: a man with a headset sitting at a control-room desk with several screens showing a world map with a curved orbit line. Friendly, realistic textbook style, correct hands." + SON, ["K", "L", "M", "N"])
GEM["P08"] = ("One wide landscape in side view, day sky fading into dark space at the top. Far left on flat ground: a small broadcasting building with a large dish antenna pointing up. In the middle: a very high, broad, snow-capped mountain that completely separates the two sides. Far right behind the mountain: a small village house with a dish antenna on its roof pointing up. High above in dark space: one box-shaped satellite with two solar wings. Two signal paths drawn as arrows: a dashed RED straight arrow leaves the left dish horizontally and STOPS at the mountain slope with a small red cross; a solid GREEN arrow goes from the left dish up to the satellite and a second solid GREEN arrow goes from the satellite down to the village dish. No other antennas or towers." + SON, [])
GEM["P10"] = ("Six equal panels in one single row, dark starry background in each, one object centred per panel, all drawn at the same size. Panel 1: a rocket lifting off with flames under it. Panel 2: a box-shaped artificial satellite with two solar wings and a dish antenna. Panel 3: a large space station with several modules and many solar wings. Panel 4: a cylindrical space telescope with an open tube and two solar wings. Panel 5: a ground telescope on a tripod standing on the ground. Panel 6: a six-wheeled planetary rover with a camera mast. No people, no planets." + SON, ["1", "2", "3", "4", "5", "6"])
GEM["P11"] = ("Three equal panels in one row, each with the curved blue-green surface of the Earth at the bottom, dark starry space above and one identical satellite with two solar wings at the top centre. Panel 1: two thin dotted signal lines connect the satellite with the roof dishes of two small houses standing far apart. Panel 2: a wide transparent light cone goes from the satellite down to a dashed rectangle marked on the land; no houses, no clouds. Panel 3: a big white cloud group floats above the Earth right under the satellite and three small curved wave marks are between the satellite and the clouds; no houses." + SON, ["K", "L", "M"])
GEM["P12"] = ("One wide scene: the curved blue-green surface of the Earth fills the bottom, dark starry space above. One large smartphone stands upright at the centre of the Earth's surface. Three identical satellites with two solar wings are high in space: one upper left, one top centre, one upper right, all at clearly different distances from the phone. A thin dotted straight signal line runs from EACH of the three satellites to the same phone, and a thin dashed circle arc is drawn around each satellite passing through the phone. No house, no dish antenna, no people." + SON, [])
GEM["P13"] = ("Two equal wide panels side by side. Panel 1 (left): the whole reddish planet Mars seen from space with a small unmanned spacecraft with two solar wings flying around it on a thin dashed circular orbit; a wide transparent strip of view covers a long band of the planet's surface. Panel 2 (right): a close view of the reddish rocky ground of Mars with a six-wheeled rover; its robotic arm touches a single rock and makes a small round drill hole with a little dust; wheel tracks behind it. No people, no flags, no Earth." + SON, ["K", "L"])
GEM["P16"] = ("Two equal wide panels side by side, daytime. Panel 1 (left): a winged space shuttle orbiter just above a long concrete runway, nose slightly raised, landing wheels lowered, a small drag parachute not yet open, dry flat land around. Panel 2 (right): a small cone-shaped space capsule with a dark scorched bottom and no wings, hanging under three large round striped parachutes, just about to touch the surface of a calm sea; only water to the horizon. No ships, no people." + SON, ["K", "L"])
GEM["P19"] = ("Two rows. Top row: one single wide panel showing a box-shaped satellite in dark space whose whole body is wrapped in shiny, slightly wrinkled gold-silver foil, sunlight reflecting strongly from the foil. Bottom row: four equal panels. Panel 1: a mountaineer sitting in the snow wrapped up to the neck in a thin shiny silver foil blanket. Panel 2: a hand holding a smartphone with a simple map and a location pin. Panel 3: a small garden lamp with a flat solar cell on top. Panel 4: a photo camera with a round lens. The four bottom panels are the same size and fill the full width." + SON, ["K", "L", "M", "N"])
GEM["P23"] = ("Three equal panels in one row showing exactly the same balcony view of a night city roof from the same position. On the roof stands one round dish antenna, always pointing in exactly the same direction. In the dark sky there are the same few stars at the same places in all three panels. One bright white point of light (a craft reflecting sunlight, no blinking coloured lights) moves: in panel 1 it is low at the left side of the sky, in panel 2 it is high in the middle, in panel 3 it is low at the right side. Its position is the only difference between the panels. Above each panel's roof line show a small round analogue wall clock on the wall with hands moved only about three minutes from panel to panel. No Moon, no aeroplane." + SON, ["22.00", "22.03", "22.06"])
GEM["P29"] = ("Two equal wide panels side by side, each showing a craft floating in dark space cut open lengthwise so that the inside is visible. Panel 1 (left): a cylindrical space-station module; inside from left to right: a vertical wall sleeping bag, a treadmill with straps, a food table with packed food, a rack with laboratory boxes, an air-cleaning unit with a fan; no people. Panel 2 (right): a cylindrical space telescope with an open front end; inside only a large round concave mirror at the back, a small mirror near the front and a box-shaped camera behind the big mirror, narrow empty tube between them. Both craft have two solar wings outside." + SON, ["K", "L"])
GEM["P32"] = ("One wide scene in dark starry space. In the centre the round Earth. Around it two dashed elliptical orbits: a small inner orbit very close to the Earth and a much larger outer orbit. On the inner orbit one large space station with many solar wings, at the right side. On the outer orbit one box-shaped satellite with two solar wings, at the top. No rocket, no Moon, no people." + SON, [])
GEM["P40"] = ("One wide scene: the curved blue-green edge of the Earth fills the bottom. Two identical satellites with two solar wings are above it. The LEFT satellite is very low, close to the Earth, and its transparent light cone covers only one tiny patch of land with a few green fields. The RIGHT satellite is about six times higher and its transparent light cone covers almost the whole visible side of the Earth, including a big spiral storm cloud. The two cones do not overlap. No houses, no rocket, no people." + SON, ["K", "L"])
GEM["P42"] = ("Four equal panels in one row, each looking like a photo print. Panel 1: a huge white spiral storm cloud over a blue ocean and a coastline seen straight from above. Panel 2: a reddish stony plain under a pale pink sky, two parallel wheel tracks leading away and the long shadow of a mast with a square camera head lying on the ground in front. Panel 3: a very close view of the wide bright rings of Saturn with the pale-yellow planet filling half of the picture, black space. Panel 4: a round window seen from inside a cabin, a gloved-free human hand holding a floating pen at the side, the blue curve of the Earth outside the window." + SON, ["1", "2", "3", "4"])
GEM["P44"] = ("Two equal tall panels side by side. Each shows the same big two-stage rocket standing on a launch pad; the nose section is cut open so that the load inside is visible and is enlarged. Panel 1 (left): inside the nose is a folded box-shaped satellite with its solar wings folded like an accordion. Panel 2 (right): on top of the rocket is a cone-shaped capsule, cut open, with three astronauts in white suits sitting in reclined seats. The rocket bodies, engines and launch towers are identical in both panels." + SON, ["K", "L"])
GEM["P51"] = ("Two equal wide panels side by side on the same grey, cratered surface of the Moon under a black sky. Panel 1 (left): an open four-wheeled Moon car with two seats, a steering lever and a small umbrella-shaped antenna; one astronaut in a white space suit is driving it, a tool rack at the back. Panel 2 (right): a six-wheeled unmanned rover of similar size with a flat solar panel on top, a camera mast with two lenses and a dish antenna, no seats, no people near it. Both leave wheel tracks in the dust." + SON, ["K", "L"])
GEM["P53"] = ("One wide scene in dark space above the curved blue edge of the Earth. A large space station with long solar wings and several cylindrical modules is on the right. A winged space shuttle orbiter is attached to one end of the station, nose toward it; its long cargo bay doors are open and one big cylindrical station module is being lifted out of the bay by a robotic arm. Two astronauts in white suits work next to the arm. No text or flags on the vehicles." + SON, [])
GEM["P56"] = ("Two equal panels side by side showing exactly the same small town from straight above, as in a satellite photo. Panel 1 (left): intact streets, about twenty roofs, one bridge over a river, one road going out to the north, a football field. Panel 2 (right): the same town after an earthquake: five buildings in the north-east quarter are collapsed into grey rubble, the bridge is broken in the middle, a landslide of brown soil covers the northern road, the football field is empty and undamaged. Same scale and orientation, no people visible, no flames." + SON, ["Depremden önce", "Depremden sonra"])
GEM["P59"] = ("Two equal panels side by side. Panel 1 (left): a transparent growth box standing on a table in a normal laboratory, three green seedlings in soil pads, all stems grow straight up and all roots grow straight down, a lamp on the lid, a water drop falls from a pipette. Panel 2 (right): an identical growth box fastened with straps to the wall of a space-station module, round window with the Earth behind; three seedlings of the same age in the same pads, stems bend toward the same lamp on the lid, roots spread in all directions; a round water ball floats next to the box. Boxes, lamps, pads and number of seedlings are identical." + SON, ["Yeryüzü", "Uzay istasyonu"])
GEM["P61"] = ("Four equal panels in one row, each showing one everyday product in use. Panel 1: an adult holding a small ear thermometer to a child's ear. Panel 2: hands holding a smartphone in landscape position taking a photo of a flower. Panel 3: a house roof with six dark-blue solar panels in sunlight. Panel 4: the dashboard of a car with a small navigation screen that shows only a simple road map and an arrow. Correct hands and fingers." + SON, ["K", "L", "M", "N"])
GEM["P65"] = ("Two equal square panels side by side showing the same piece of land from straight above: a river, a small lake, a road and about twelve rectangular crop fields. Panel 1 (left): the picture is made of big visible square blocks, only the river, the lake and coloured field patches can be recognised. Panel 2 (right): the same area very sharp and detailed: single trees, a tractor on the road and rows inside the fields are visible, and ONE field in the lower right corner has a clear round yellow-brown sick spot. In panel 1 that field shows only a uniform green block." + SON, ["K", "L"])
T = [
# 1
dict(tip="eşleştirme", kalip="görselli", kurgu="KG12", z="kolay", g="P01", islev="Öğrenci araçların biçimini yalnız gölge kartlarından görür.",
 k="Bilim merkezinin gölge oyununda rehber, bir uzay aracını şöyle anlatıyor: \"Roket gibi fırlatılırdı. Görevi bitince uçak gibi piste iner, sonra yeniden kullanılırdı.\"\n\n**Rehberin anlattığı araç hangi gölge kartındadır?**",
 s=["K", "L", "M", "N"], sira=True, dogru="N",
 cel=["K'deki araç tekerlekleriyle bir gök cisminin yüzeyinde gezer; fırlatılıp piste inen araç değildir.", "L'deki roketin kanadı yoktur; uçak gibi süzülerek piste inemez.", "M'deki uzay istasyonudur; yörüngede kalır, piste inmez.", None],
 coz="Anlatımdaki belirleyici özellik uçak gibi piste inmektir. Bunun için kanat ve iniş tekerleği gerekir. Kanatları, kuyruğu ve açılmış iniş tekerlekleri olan araç N kartındaki uzay mekiğidir. Roket de fırlatılır ama kanatsızdır."),
# 2
dict(tip="sınıflandırma", kalip="tablolu", kurgu="KG15", z="kolay", g="P02", islev="Dört aracın özellikleri yalnız tablodadır.",
 k="Astronomi kulübündeki Azra, dört uzay teknolojisinin adını gizleyip yalnız özelliklerini işaretledi. Arkadaşından uzay teleskobunu bulmasını istiyor.\n\n**Azra'nın tablosunda uzay teleskobu hangi sütundadır?**",
 s=["K", "L", "M", "N"], sira=True, dogru="L",
 cel=["K sütununda \"içinde insan yaşar\" işaretlidir; bu özellik uzay istasyonuna aittir.", None, "M gök cisimlerini gözler ama Dünya'nın çevresinde dolanmaz; bu yer teleskobudur.", "N başka bir gök cisminin yüzeyinde gezer; bu gezgin araçtır."],
 coz="Uzay teleskobu hem Dünya'nın çevresinde dolanır hem gök cisimlerini gözler, içinde de insan yaşamaz. Bu üç koşulu birden sağlayan sütun L'dir. M de gözlem yapar ama yörüngede değildir; bu yüzden yer teleskobudur."),
# 3
dict(tip="karşılaştırma", kalip="görselli", kurgu="KG2", z="kolay", g="P03", islev="Araçların nereye baktığı ve ortak parçaları yalnız görselden anlaşılır.",
 k="Fen dergisi için resim altı yazısı hazırlayan Poyraz, aynı yükseklikte dolanan iki uzay aracını yan yana koydu. Yazısında iki aracı birbirinden ayıran özelliği belirtecek.\n\n**Poyraz resmin altına hangi farkı yazmalıdır?**",
 s=["K yeryüzünü, L uzaydaki cisimleri görüntüler.", "K atmosferin içinde, L atmosferin dışındadır.", "K güneş paneli kullanır, L güneş paneli kullanmaz.", "K insansız çalışır, L'nin içinde astronot yaşar."],
 cel=[None, "İki araç da görselde atmosferin üstünde, aynı yükseklikte çizilmiştir; bu bir fark değildir.", "Görselde iki aracın da iki güneş paneli vardır; bu ortak özelliktir.", "İki araçta da insan ya da yaşam bölmesi görünmez; ikisi de insansızdır."],
 coz="Görselde iki aracın yüksekliği ve panelleri aynıdır; bunlar benzerliktir. Fark, baktıkları yöndedir: K'nin kamerası yeryüzüne, L'nin açık ucu uzaktaki bir galaksiye dönüktür. K bir gözlem uydusu, L bir uzay teleskobudur."),
# 4
dict(tip="veri yorumlama", kalip="grafikli", kurgu="KG3", z="orta", g="P04", islev="Uydu sayıları yalnız grafiktedir.",
 k="Yedinci sınıf öğrencileri, internetten seçtikleri 40 yapay uyduyu görevlerine göre gruplayıp sayılarını sütun grafiğine aktardı. Gözlem ve hava tahmini uydularının ikisi de Dünya'yı görüntüleyerek çalışmaktadır.\n\n**Grafiğe göre öğrencilerin listesi için hangisi doğrudur?**",
 s=["Dünya'yı görüntüleyen uydular haberleşme uydularından fazladır.", "Haberleşme uyduları listedeki uyduların yarısından fazladır.", "Konum belirleme uyduları hava tahmini uydularından azdır.", "Grafikteki en uzun sütun gözlem uydularına aittir."],
 cel=[None, "40 uydunun yarısı 20'dir; haberleşme uydusu 16 tanedir, yarıdan azdır.", "Sütunların sırası karıştırılmıştır; konum belirleme 7, hava tahmini 5'tir.", "Gözlem uydusu 12'dir; en uzun sütun 16 ile haberleşmeye aittir."],
 coz="Dünya'yı görüntüleyen uydular iki sütunun toplamıdır: 12 gözlem + 5 hava tahmini = 17. Haberleşme uyduları 16 tanedir. 17, 16'dan büyük olduğu için ilk grup daha kalabalıktır. Tek tek bakan öğrenci en uzun sütuna aldanabilir."),
# 5
dict(tip="karar", kalip="tablolu", kurgu="KG8", z="zor", g="P05", islev="Uydunun görevi, yılı ve ayrıntı gücü yalnız tablodadır.",
 k="Bir ilçe belediyesi, 2014 yazında 4 m genişliğindeki köy yollarının nerelerden geçtiğini bulmak istiyor. Bunun için o yaz çekilmiş uydu görüntülerine bakacak.\n\n**Tablodaki uydulardan hangisinin görüntüleri belediyenin işine yarar?**",
 s=["Göktürk-2", "RASAT", "İMECE", "Türksat 6A"],
 cel=[None, "RASAT 2014'te görevdeydi ama en az 7,5 m'lik ayrıntıyı seçebilir; 4 m'lik yol görünmez.", "İMECE yolu kolayca seçer ama 2023'te gönderilmiştir; 2014 görüntüsü yoktur.", "Türksat 6A haberleşme uydusudur; yeryüzünün görüntüsünü almaz, 2014'te de yoktu."],
 coz="İki koşul birlikte sağlanmalıdır: uydu 2014'ten önce gönderilmiş olmalı ve 4 m'den küçük ayrıntıyı seçebilmelidir. 2014'ten önce gönderilenler RASAT ve Göktürk-2'dir. RASAT'ın 7,5 m'lik ayrıntısı yetmez, Göktürk-2'nin 2,5 m'lik ayrıntısı yeterlidir."),
# 6
dict(tip="eşleştirme", kalip="görselli", kurgu="KG12", z="kolay", g="P06", islev="Kişilerin çalıştığı ortam yalnız görseldedir.",
 k="Okulun meslek gününde uzay alanında çalışan dört kişinin fotoğrafı asıldı. Ziyaretçiler, gök cisimlerini araştıran astronomun fotoğrafını bulmaya çalışıyor.\n\n**Astronom hangi fotoğraftadır?**",
 s=["K", "L", "M", "N"], sira=True, dogru="M",
 cel=["K'deki kişi uzay istasyonunda havada süzülerek deney yapar; bu kişi astronottur.", "L'deki kişi uydunun parçalarını birleştirir; bu bir teknisyenin işidir.", None, "N'deki kişi uydunun yolunu ekrandan izler; gök cismi araştırmaz, görev kontrolünde çalışır."],
 coz="Astronom, gök cisimlerini inceleyen bilim insanıdır ve çoğunlukla gözlemevinde çalışır. M'deki kişi kubbenin içinde, teleskobun aldığı yıldız kümesi görüntüsünü inceler. K'deki kişi uzaya gitmiştir; ona astronot denir."),
# 7
dict(tip="öncüllü çıkarım", kalip="öncüllü", kurgu="KG1", z="kolay",
 k="Uzay müzesini gezen bir öğrenci, uzay mekiği ile tek kullanımlık roketi karşılaştırıp defterine üç not yazdı:\n\nI. İkisi de uzaya yük taşımak için kullanılmıştır.\nII. Mekik görev sonunda Dünya'ya inip yeniden uçmuştur.\nIII. İkisi de yıllarca yörüngede kalan bir laboratuvardır.\n\n**Öğrencinin notlarından hangileri doğrudur?**",
 s=["Yalnız I", "I ve II", "II ve III", "I, II ve III"], sira=True, dogru="I ve II",
 cel=["Mekiğin piste inip yeniden kullanıldığını gözden kaçırır; ikinci not da doğrudur.", None, "Roketin de yük taşıdığını atlar, üçüncü nottaki istasyon özelliğini mekiğe verir.", "Yıllarca yörüngede kalma özelliğini uzay istasyonu yerine taşıma araçlarına verir."],
 coz="Roket de uzay mekiği de taşıma aracıdır, bu yüzden birinci not doğrudur. Mekik kanatlarıyla piste iner ve yeniden kullanılırdı; ikinci not da doğrudur. Yıllarca yörüngede kalan laboratuvar uzay istasyonudur, üçüncü not yanlıştır."),
# 8
dict(tip="neden-sonuç", kalip="görselli", kurgu="KG17", z="orta", g="P08", islev="Sinyalin nerede engellendiği yalnız görselden anlaşılır.",
 k="Bir televizyon kanalı, yayınını köye ulaştırmak için iki yol denedi. Kırmızı ok birinci yolu, yeşil oklar ikinci yolu gösteriyor. Kanal ikinci yolda karar kıldı.\n\n**İkinci yolun köye yayın ulaştırabilmesinin nedeni nedir?**",
 s=["Uydu, sinyali yüksekten alıp dağın arkasındaki alıcıya indirir.", "Uydu, sinyali güçlendirip dağın içinden geçecek duruma getirir.", "Uydu, televizyon programını kendisi hazırlayıp köye gönderir.", "Uydu, çanakları döndürüp sinyali dağın çevresinden dolaştırır."],
 cel=[None, "Yeşil ok dağın içinden geçmez; dağın çok üstünden dolaşır.", "Program soldaki stüdyodan çıkar; uydu yalnız gelen yayını aktarır.", "Yeşil oklar dağın çevresini dolaşmaz; uzaydaki uyduya çıkıp oradan köye iner."],
 coz="Görselde kırmızı sinyal yüksek dağa çarpıp durur. Yeşil yolda yayın önce uzaydaki uyduya çıkar, oradan dağın öbür yanındaki çanağa iner. Uydu yüksekte olduğu için arada engel kalmaz; yayını kendisi üretmez, yalnız aktarır."),
# 9
dict(tip="genelleme", kalip="tablolu", kurgu="KG14", z="orta", g="P09", islev="Yükseklik ile tur süresi arasındaki ilişki yalnız tablodan bulunur.",
 k="Yörünge araçlarını inceleyen Kuzey, dört aracın yüksekliğini ve Dünya'nın çevresindeki bir turunun süresini yan yana yazdı. Şimdi 500 km yükseklikteki bir gözlem uydusunun tur süresini tahmin edecek.\n\n**Tablodaki ilişkiye en uygun tahmin hangisidir?**",
 s=["92 ile 98 dakika arasında", "92 dakikadan kısa", "98 dakika ile 12 saat arasında", "24 saatten uzun"],
 cel=[None, "Yükseklik artınca turun kısalacağını düşünür; tabloda tam tersi görülür.", "500 km'yi RASAT'ın 700 km'sinden büyük sayar; oysa 500 km daha alçaktır.", "En yüksek aracın üstünde olduğunu varsayar; 500 km, 35 786 km'den çok küçüktür."],
 coz="Tabloda yükseklik arttıkça tur süresi de uzar. 500 km, 400 km ile 700 km arasındadır. Öyleyse süre de bu iki aracın süreleri arasında, 92 ile 98 dakika arasında olmalıdır."),
# 10
dict(tip="sınıflandırma", kalip="görselli", kurgu="KG8", z="orta", g="P10", islev="Araçların numarası ve türü yalnız görseldedir.",
 k="Fen laboratuvarındaki kart oyununda kural şu: Bir kartı alabilmek için kartın üstündeki araç hem Dünya'nın çevresinde dolanmalı hem de içinde insan bulunmamalıdır.\n\n**Bu kurala göre hangi kartlar alınabilir?**",
 s=["2 ve 4", "2 ve 3", "3 ve 4", "4 ve 6"],
 cel=[None, "3 numaralı istasyon yörüngede dolanır ama içinde astronotlar yaşar.", "3 numaralı istasyonu insansız sayar; ayrıca 2 numaralı uyduyu gözden kaçırır.", "6 numaralı gezgin araç insansızdır ama yörüngede değil, yüzeyde çalışır."],
 coz="Yörüngede dolananlar 2 (yapay uydu), 3 (uzay istasyonu) ve 4 (uzay teleskobu) numaralı araçlardır. İstasyonda astronot yaşadığı için 3 elenir. Geriye iki ölçütü de sağlayan 2 ve 4 kalır."),
# 11
dict(tip="eşleştirme", kalip="görselli", kurgu="KG18", z="orta", g="P11", islev="Uyduların ne yaptığı yalnız görseldeki işaretlerden anlaşılır.",
 k="Bir haber bülteninde art arda üç haber okundu:\n• Yanan orman alanının büyüklüğü uzaydan ölçüldü.\n• Dağ köyündeki okul, uydu bağlantısıyla derse katıldı.\n• Kıyıya yaklaşan fırtına bir gün önceden bildirildi.\n\n**Haberlerde sözü edilen uydular sırasıyla hangileridir?**",
 s=["L – K – M", "K – L – M", "M – K – L", "L – M – K"],
 cel=[None, "Yanan alanı ölçme işini iki evi birbirine bağlayan uyduya verir.", "Bulutları izleyen uydunun orman alanını, alanı görüntüleyenin fırtınayı izlediğini sanır.", "Derse bağlanmayı bulut izleyen uyduya, fırtınayı haberleşme uydusuna verir."],
 coz="Yanan alanı ölçmek için yeryüzünün bir bölgesini görüntüleyen L gerekir. Okulun derse katılması iki yeri birbirine bağlayan K ile olur. Fırtına, bulutları izleyen M ile önceden görülür. Sıra L – K – M'dir."),
# 12
dict(tip="karşılaştırma", kalip="görselli", kurgu="KG1", z="orta", g="P12", islev="Telefonun kaç uydudan sinyal aldığı yalnız görseldedir.",
 k="Çatıdaki televizyon çanağı tek bir haberleşme uydusuna dönük durur. Elif, dedesine telefonun yerini nasıl bulduğunu gösteren bir çizim yapıp iki sistemi karşılaştırıyor.\n\n**Elif'in çizimine göre konum bulmanın televizyon yayınından farkı nedir?**",
 s=["Birden çok uydunun sinyali birlikte kullanılır.", "Uydular telefonun yukarıdan fotoğrafını çeker.", "Yalnız telefona en yakın uydunun sinyali kullanılır.", "Sinyaller telefona yer istasyonundan kabloyla gelir."],
 cel=[None, "Çizimde kamera görüşü yoktur; uydulardan telefona sinyal çizgileri iner.", "Çizimde üç uydunun da telefona sinyal çizgisi vardır; yalnız en yakını seçilmemiştir.", "Çizimde yer istasyonu ya da kablo bulunmaz; sinyal doğrudan uydulardan gelir."],
 coz="Çizimde üç farklı uydudan aynı telefona sinyal gelir. Telefon, uydulara olan uzaklıklarını birlikte değerlendirerek yerini bulur. Çanak ise yayını tek uydudan alır. Fark, kullanılan uydu sayısı ve sinyalin ne için kullanıldığıdır."),
# 13
dict(tip="karar", kalip="görselli", kurgu="KG8", z="kolay", g="P13", islev="Araçların Mars'a göre konumu ve yaptığı iş yalnız görseldedir.",
 k="Mars'ı araştıran bir ekibin iki işi var: gezegenin tamamının haritasını çıkarmak ve bir kayanın içindeki maddeleri belirlemek. Ekip, K ve L araçlarına birer iş verecek.\n\n**Ekip işleri nasıl paylaştırmalıdır?**",
 s=["Haritayı K, kaya incelemesini L yapmalıdır.", "Haritayı L, kaya incelemesini K yapmalıdır.", "İki işi de L yapmalı, K yedekte beklemelidir.", "İki işi de K yapmalı, L yedekte beklemelidir."],
 cel=[None, "Yüzeydeki aracın gezegenin tamamını, yüksekteki aracın kayanın içini görebileceğini sanır.", "Yüzeydeki aracın kısa yollar gittiğini, bütün gezegeni dolaşamayacağını düşünmez.", "Yörüngedeki aracın kayaya dokunup onu delemeyeceğini hesaba katmaz."],
 coz="K, Mars'ın çevresinde dolanır ve geniş bir şeridi yukarıdan görür; bütün gezegeni haritalayabilir. L ise yüzeydedir ve robot koluyla kayayı delmektedir. Yakından inceleme L'nin, geniş alan görüntüleme K'nin üstünlüğüdür."),
# 14
dict(tip="hata bulma", kalip="görselli", kurgu="KG4", z="zor", g="P14", islev="Anahtardaki soru sırası ve araçların yeri yalnız şemadadır.",
 k="Sınıf panosu için bir ayırt etme anahtarı hazırlayan Berra, dört teknolojiyi kutulara yerleştirdi. Öğretmeni anahtarı denedi ve iki aracın yanlış kutuya ulaştığını söyledi.\n\n**Anahtarı düzeltmek için hangi değişiklik yeterlidir?**",
 s=["Son sorunun ulaştığı iki aracın yerini değiştirmek", "Yer teleskobu ile uzay istasyonunun yerini değiştirmek", "Birinci soru ile ikinci sorunun yerini değiştirmek", "Son soruyu \"Güneş paneli var mı?\" diye değiştirmek"],
 cel=[None, "Yer teleskobu yeryüzünde çalışır, istasyonda insan yaşar; bu ikisi zaten doğru yerdedir.", "Soruların yeri değişse de gezgin araç yörüngedeymiş gibi görünmeye devam eder.", "İki araçta da güneş paneli bulunabilir; bu soru onları birbirinden ayırmaz."],
 coz="Anahtar izlenince ilk iki soru doğru araçları ayırır. Son soruda \"Evet\" yanıtı gezgin araca gider; oysa Dünya'nın çevresinde dolanan, haberleşme uydusudur. Gezgin araç başka bir gök cisminin yüzeyindedir. İkisinin yeri değişince anahtar düzelir."),
# 15
dict(tip="veri yorumlama", kalip="grafikli", kurgu="KG3", z="kolay", g="P15", islev="Parçaların çalıştığı zaman aralıkları yalnız çizelgededir.",
 k="Bir uydunun uzaya gönderilişini izleyen Toprak, kalkıştan sonraki ilk bir saati zaman çizelgesine döktü. Çizelgede roketin iki kademesi ile uydunun durumu yer alıyor.\n\n**Çizelgeden roket ve uydu için hangi sonuç çıkar?**",
 s=["Uydu, 2. kademenin işi bitince tek başına dolanmaya başlar.", "İki kademenin motoru kalkışta aynı anda çalışmaya başlar.", "1. kademe, uyduyla birlikte yörüngede dolanmayı sürdürür.", "Uydu, kalkıştan başlayarak bir saat boyunca tek başına dolanır."],
 cel=[None, "2. kademe 3. dakikada, 1. kademe durunca çalışmaya başlar; aynı anda değil.", "1. kademenin çubuğu 3. dakikada biter; yörüngede olduğunu gösteren işaret yoktur.", "Uydunun çubuğu 35. dakikada başlar; ondan önce uyduyu roket taşır."],
 coz="Çizelgede 1. kademe 0–3, 2. kademe 3–35. dakikalarda çalışır. Uydunun çubuğu tam 35. dakikada başlar. Demek ki roket taşıma işini bitirir, uydu da görevine ondan sonra tek başına devam eder."),
# 16
dict(tip="karşılaştırma", kalip="uzun şıklı", kurgu="KG1", z="orta", g="P16", islev="Araçların kanadı ve indiği yer yalnız görseldedir.",
 k="Uzaydan dönen iki araçtan birinin mürettebatını almak için bölgeye bir kurtarma gemisi gönderilecek. Görev merkezi, araçların dönüş biçimlerini karşılaştırıyor.\n\n**Gemi hangi araç için gönderilmelidir ve bunun gerekçesi nedir?**",
 s=["L için; kanadı olmadığı için paraşütle yavaşlayıp suya iner.", "L için; kanatları küçük olduğu için piste kadar süzülemez.", "K için; kanatları olduğu için suyun üstünde süzülerek durur.", "K için; paraşütü küçük olduğu için karaya inmesi tehlikelidir."],
 cel=[None, "Doğru aracı seçer ama gerekçesi yanlıştır; L'nin küçük de olsa kanadı yoktur.", "K'nin kanatlı olduğunu görür ama altında su değil, uzun bir pist olduğunu kaçırır.", "K iniş tekerleklerini açmıştır ve piste iner; paraşütle inmesi gerekmez."],
 coz="K kanatlıdır, tekerleklerini açmış ve piste yaklaşmıştır; gemiye gerek yoktur. L koni biçimli bir kapsüldür, kanadı bulunmaz ve üç paraşütle denize inmektedir. Bu yüzden gemi L için gönderilir."),
# 17
dict(tip="öncüllü çıkarım", kalip="öncüllü", kurgu="KG3", z="zor", g="P17", islev="Araçların kütlesi, yılı ve enerji kaynağı yalnız tablodadır.",
 k="Mars'a inen dört gezgin aracı karşılaştıran bir öğrenci grubu, tablosuna bakarak üç yargı yazdı:\n\nI. Yılı daha yeni olan her araç, öncekinden daha ağırdır.\nII. Kütle, bir araçtan sonrakine hep aynı miktarda artmıştır.\nIII. En ağır iki araç, Güneş ışığı olmadan da elektrik elde edebilir.\n\n**Tablo grubun hangi yargılarını destekler?**",
 s=["Yalnız I", "I ve II", "I ve III", "II ve III"], sira=True, dogru="I ve III",
 cel=["Curiosity ve Perseverance'ın nükleer pil kullandığını tablodan okumaz.", "Kütlelerin yalnız arttığına bakar; 174, 714 ve 126 kg'lık artışların farklı olduğunu görmez.", None, "Artış miktarlarını eşit sanır ve kütlelerin yıllara göre büyüdüğünü atlar."],
 coz="Kütleler 11, 185, 899 ve 1025 kg olarak her seferinde büyür; birinci yargı doğrudur. Artışlar 174, 714 ve 126 kg'dır, eşit değildir; ikinci yargı yanlıştır. En ağır iki araç nükleer pil kullanır ve Güneş ışığına bağlı değildir; üçüncü yargı doğrudur."),
# 18
dict(tip="sınıflandırma", kalip="görselli", kurgu="KG7", z="zor", g="P18", islev="Bölgelerin hangi araçlara ait olduğu yalnız şemadan okunur.",
 k="Üç teknolojiyi tek şemada karşılaştıran Nehir, şu özellikleri uygun bölgelere yazacak:\n• Dünya'nın çevresinde dolanır.\n• İçinde insan yaşamadan çalışır.\n• Dünya'dan uzaya taşınmıştır.\n\n**Özelliklerin yazılacağı bölgeler sırasıyla hangileridir?**",
 s=["2 – 6 – 4", "2 – 5 – 4", "4 – 6 – 2", "1 – 7 – 4"],
 cel=[None, "5. bölge istasyonu da kapsar; istasyonda insan yaşadığı için ikinci özellik oraya yazılamaz.", "Üçünün ortak bölgesine yörünge özelliğini yazar; gezgin araç Dünya'nın çevresinde dolanmaz.", "İki araçta birden bulunan özellikleri tek araca ait bölgelere yazar."],
 coz="Dünya'nın çevresinde istasyon ve Hubble dolanır; ikisinin kesişimi 2'dir. İçinde insan yaşamayanlar Hubble ve gezgin araçtır; kesişimleri 6'dır. Üçü de Dünya'dan uzaya taşınmıştır; ortak bölge 4'tür."),
# 19
dict(tip="eşleştirme", kalip="görselli", kurgu="KG12", z="kolay", g="P19", islev="Uydunun örtüsü ve ürünler yalnız görseldedir.",
 k="Uyduların dışındaki parlak örtü ısıyı yansıtarak aracı aşırı ısınmaktan ve soğumaktan korur. Derya, aynı işi yapan bir ürünün günlük hayatta da kullanıldığını öğrendi ve alt sıradaki ürünlere baktı.\n\n**Uydunun örtüsüyle aynı görevi yapan ürün hangisidir?**",
 s=["K", "L", "M", "N"], sira=True, dogru="K",
 cel=[None, "L'de konum bulan bir telefon vardır; uydudan gelen sinyali kullanır, ısıyı yansıtmaz.", "M'deki lamba güneş ışığından elektrik elde eder; ısı korumak için yapılmamıştır.", "N'deki kamera ışığı toplayıp görüntü oluşturur; ısı yalıtımıyla ilgisi yoktur."],
 coz="Örtünün görevi ısıyı yansıtmaktır. K'de karda oturan dağcı, aynı tür ince ve parlak bir battaniyeye sarılmıştır. Battaniye vücudundan çıkan ısıyı geri yansıtır ve onu soğuktan korur. Öteki ürünler başka görevler yapar."),
# 20
dict(tip="karar", kalip="uzun şıklı", kurgu="KG8", z="orta",
 k="Bir göl araştırmacısı, Tuz Gölü'nün yüzey alanının 20 yılda nasıl değiştiğini izlemek istiyor. Gölün tamamını her ay aynı yükseklikten görmesi gerekiyor.\n\n**Araştırmacı için en uygun teknoloji ve gerekçesi hangisidir?**",
 s=["Gözlem uydusu; aynı bölgenin üstünden yıllarca düzenli geçer.", "Uzay teleskobu; atmosferin dışından en keskin görüntüyü alır.", "Konum uydusu; gölün kıyısını sinyal göndererek ölçer.", "Uzay sondası; uzun yıllar insansız görev yapabilir."],
 cel=[None, "Keskin görüntü gerçek bir üstünlüktür ama teleskop gökyüzüne yöneltilir, göle değil.", "Konum uydusu yer bulmak için sinyal yollar; gölün görüntüsünü almaz.", "Sonda uzun süre çalışır ama Dünya'dan uzaklaşıp başka gök cisimlerine gider."],
 coz="İş, yeryüzündeki bir gölü uzun yıllar ve düzenli aralıklarla görüntülemektir. Gözlem uydusu Dünya'nın çevresinde dolandığı için aynı yerin üstünden tekrar tekrar geçer. Teleskop ve sonda da veri toplar ama hedefleri Dünya'nın yüzeyi değildir."),
# 21
dict(tip="hipotez sınama", kalip="tablolu", kurgu="KG10", z="zor", g="P21", islev="Sondaların hedefi ve varış süresi yalnız tablodadır.",
 k="Uzay sondaları üzerine sunum hazırlayan Onur şöyle bir genelleme yaptı: \"Hedefi daha uzak olan sonda, hedefine her zaman daha uzun sürede varır.\" Öğretmeni ondan tabloya yeniden bakmasını istedi.\n\n**Onur'un genellemesini hangi iki sonda çürütür?**",
 s=["Voyager 1 ile Juno", "Juno ile Cassini", "Juno ile New Horizons", "Cassini ile New Horizons"],
 cel=[None, "Satürn Jüpiter'den uzaktır ve Cassini daha uzun sürede varmıştır; genellemeye uyar.", "Plüton daha uzaktır ve New Horizons daha geç varmıştır; genellemeyi destekler.", "Plüton Satürn'den uzaktır, süre de daha uzundur; bu ikili genellemeyle çelişmez."],
 coz="Genellemeyi çürütmek için hedefi daha uzak ama süresi daha kısa bir sonda bulunmalıdır. Voyager 1, Jüpiter'den uzak olan Satürn'e 3 yılda vardı. Juno ise daha yakındaki Jüpiter'e 5 yılda ulaştı. Öteki ikililerde uzak hedefe daha geç varılmıştır."),
# 22
dict(tip="görüş değerlendirme", kalip="bağlam", kurgu="KG2", z="kolay",
 k="Akşam yemeğinde Ay'ı gören üç kardeş konuşuyor.\nAslı: Ay da Dünya'nın çevresinde dolanır, öyleyse o da bir uydudur.\nBora: Ay uydu olamaz, çünkü onu insanlar yapmadı.\nCeyda: Ay ile Türksat 6A'nın hiçbir ortak yanı yoktur.\n\n**Hangi kardeşlerin söylediği doğrudur?**",
 s=["Yalnız Aslı", "Yalnız Bora", "Aslı ile Ceyda", "Bora ile Ceyda"],
 cel=[None, "İnsan yapımı olmak yalnız yapay uyduların özelliğidir; Ay doğal bir uydudur.", "Ceyda yanılır; Ay da Türksat 6A da Dünya'nın çevresinde dolanır.", "İkisi de uydu olmayı insan yapımı olmaya bağlar; doğal uyduları unutur."],
 coz="Bir gök cisminin çevresinde dolanan cisimlere uydu denir. Ay Dünya'nın doğal uydusu, Türksat 6A ise yapay uydusudur. İkisinin ortak yanı Dünya'nın çevresinde dolanmaları, farkı ise birinin insan yapımı olmasıdır. Bu yüzden yalnız Aslı doğru söyler."),
# 23
dict(tip="akıl yürütme", kalip="görselli", kurgu="KG15", z="zor", g="P23", islev="Işıklı noktanın yer değiştirmesi ve çanağın sabit kalışı yalnız görseldedir.",
 k="Balkondan gökyüzünü izleyen Hakan, altı dakika içinde aynı yerin üç fotoğrafını çekti. Çatıdaki çanak antenin aldığı televizyon yayını bu sırada hiç kesilmedi.\n\n**Fotoğraflara göre ışıklı nokta ile çanağın yöneldiği araç hangileri olabilir?**",
 s=["Nokta uzay istasyonu, çanağın yöneldiği araç Türksat 6A", "Nokta Türksat 6A, çanağın yöneldiği araç uzay istasyonu", "İkisi de uzay istasyonu; çanak onun hareketini izler", "İkisi de Türksat 6A; uydu hızla yer değiştirir"],
 cel=[None, "Türksat 6A yerden bakınca sabit görünür; altı dakikada gökyüzünü geçmez.", "Çanağın yönü üç fotoğrafta da aynıdır; hareket eden bir aracı izlemez.", "Nokta yer değiştirirken çanak dönmemiştir; ikisi aynı araç olamaz."],
 coz="Işıklı nokta birkaç dakikada gökyüzünün bir ucundan ötekine geçer. Bu, Dünya'yı yaklaşık 90 dakikada dolanan alçaktaki uzay istasyonuna uyar. Çanağın yönü değişmediği hâlde yayın sürer; yöneldiği uydu Dünya'nın dönüşüyle aynı sürede dolanan ve gökte sabit görünen haberleşme uydusudur."),
# 24
dict(tip="sınıflandırma", kalip="tablolu", kurgu="KG8", z="kolay", g="P24", islev="Araçların özellikleri yalnız bilgi kartlarındadır.",
 k="\"Ben kimim?\" oyunu için dört bilgi kartı hazırlandı. Oyunu yöneten Sude, içinde insan bulunan teknolojilerin kartlarını bir yana ayırmak istiyor.\n\n**Sude hangi kartları ayırmalıdır?**",
 s=["K ve M", "K ve L", "L ve N", "M ve N"],
 cel=[None, "L 1977'den beri uzaklaşan bir sondadır; içinde insan bulunmaz.", "İki kart da insansız araçları anlatır; biri sonda, öteki gezgin araçtır.", "N komutlarını Dünya'dan alır; bu, içinde sürücü olmadığını gösterir."],
 coz="K'de uyku bölmesi, M'de koltuklar vardır; bunlar insan için yapılmıştır. K uzay istasyonu, M uzay mekiğidir. L gezegenlerin yanından geçip giden bir sonda, N ise uzaktan yönetilen bir gezgin araçtır; ikisi de insansızdır."),
# 25
dict(tip="öncüllü çıkarım", kalip="öncüllü", kurgu="KG2", z="orta",
 k="Haberleşme, konum belirleme ve hava tahmini uydularını inceleyen bir grup, üçünde de bulunan özellikleri arıyor. Listelerine şunları yazdılar:\n\nI. Dünya'nın çevresinde dolanır.\nII. Yeryüzüne sinyal gönderir.\nIII. Bulutların görüntüsünü çeker.\n\n**Listedeki özelliklerden hangileri üç uydu türünde de vardır?**",
 s=["Yalnız I", "Yalnız III", "I ve II", "I, II ve III"], sira=True, dogru="I ve II",
 cel=["Yayın, konum bilgisi ve görüntülerin yeryüzüne sinyalle geldiğini düşünmez.", "Yalnız hava tahmini uydusunun yaptığı işi bütün uydulara yükler.", None, "Bulut görüntüsü almanın hava tahmini uydusunun görevi olduğunu gözden kaçırır."],
 coz="Üç uydu da yörüngede dolanır, birinci özellik ortaktır. Yayın, konum sinyali ve bulut görüntüsü yeryüzüne sinyalle ulaşır; ikinci özellik de ortaktır. Bulutları görüntülemek ise yalnız hava tahmini uydusunun görevidir."),
]
T += [
# 26
dict(tip="akıl yürütme", kalip="bağlam", kurgu="KG9", z="orta",
 k="Uzay müzesindeki yarışmada bir aracın maketi örtüyle kapatılmıştır. Yarışmacı Tolga, maketin yapay uydu mu yoksa uzay sondası mı olduğunu tek soruyla bulmak istiyor.\n\n**Tolga'nın hangi soruyu sorması gerekir?**",
 s=["\"Dünya'nın çevresinde dolanmak için mi yapıldı?\"", "\"Uzaya bir roketle mi gönderildi?\"", "\"Yeryüzüne veri gönderen bir anteni var mı?\"", "\"İçinde insan olmadan mı çalışıyor?\""],
 cel=[None, "Uydu da sonda da roketle taşınır; yanıt iki araç için aynıdır.", "İki araç da anteniyle veri yollar; bu soru onları ayırmaz.", "İkisi de insansızdır; \"evet\" yanıtı aracı belirlemeye yetmez."],
 coz="Ayırt edici soru, iki araçta farklı yanıt alan sorudur. Yapay uydu Dünya'nın çevresinde dolanır, sonda ise başka gök cisimlerini incelemek için uzaklaşır. Roketle gönderilme, anten ve insansız olma iki aracın ortak özelliğidir."),
# 27
dict(tip="karar", kalip="tablolu", kurgu="KG8", z="kolay", g="P27", islev="Ortamların süresi ve koşulları yalnız tablodadır.",
 k="Bir biyolog, cisimlerin havada süzüldüğü bir ortamda fasulye yetiştirecek. Deney 60 gün sürecek ve bitkileri her gün bir araştırmacı ölçecek. Biyolog, tabloya bakarak uzay mekiğini listeden çıkardı.\n\n**Uzay mekiğinin elenmesinin nedeni hangisidir?**",
 s=["Görevi deneyden daha kısa sürmektedir.", "İçinde araştırmacı bulunmamaktadır.", "Cisimler içinde havada süzülmemektedir.", "Dünya'dan çok uzağa gitmektedir."],
 cel=[None, "Tabloda mekikte araştırmacı bulunduğu yazar; bu koşul sağlanmaktadır.", "Mekikte de cisimler süzülür; süzülmeyen ortam okul laboratuvarıdır.", "Tabloda uzaklık bilgisi yoktur; ayrıca biyoloğun koşulları arasında uzaklık geçmez."],
 coz="Üç koşul vardır: süzülme, 60 gün ve her gün ölçüm yapacak bir araştırmacı. Mekik birinci ve üçüncü koşulu sağlar. Ancak görevi en çok 18 gün sürer; 60 günlük deney yarım kalır. Koşulların hepsini uzay istasyonu sağlar."),
# 28
dict(tip="neden-sonuç", kalip="uzun şıklı", kurgu="KG3", z="zor", g="P28", islev="Panelin her gezegende ürettiği elektrik yalnız grafiktedir.",
 k="Satürn'e gidecek bir sondanın enerji kaynağını seçen mühendisler, aynı güneş panelinin farklı gezegenlerin yakınında ne kadar elektrik ürettiğini karşılaştırdı.\n\n**Grafiğe göre mühendislerin verebileceği en uygun karar hangisidir?**",
 s=["Nükleer pil takmak; çünkü panel orada Dünya'dakinin yüzde biri kadar elektrik üretir.", "Aynı paneli takmak; çünkü panel Güneş ışığı ulaştığı sürece aynı elektriği üretir.", "Yarısı kadar panel takmak; çünkü panelin verimi Güneş'ten uzaklaştıkça artar.", "Mars'taki panelin aynısını takmak; çünkü iki gezegende üretilen elektrik yakındır."],
 cel=[None, "Işığın ulaşmasını yeterli sayar; grafikte üretim 100'den 1'e düşmektedir.", "Grafiği ters okur; Güneş'ten uzaklaştıkça sütunlar kısalmaktadır.", "Mars'ta 43, Satürn'de 1 birim üretilir; değerler birbirine yakın değildir."],
 coz="Grafikte panel Dünya'nın yakınında 100, Mars'ta 43, Jüpiter'de 4, Satürn'de 1 birim elektrik üretir. Güneş'ten uzaklaştıkça üretim çok azalır. Satürn'de panel yetersiz kalacağı için Güneş ışığına bağlı olmayan nükleer pil uygundur."),
# 29
dict(tip="karşılaştırma", kalip="görselli", kurgu="KG17", z="kolay", g="P29", islev="Araçların içindeki bölmeler yalnız kesit görselinde vardır.",
 k="Uzay araçlarının kesit çizimlerini boyayan Melisa, iki aracın içinin birbirine hiç benzemediğini fark etti. İki araç da Dünya'nın çevresinde dolanmaktadır.\n\n**Kesitlerdeki farkın asıl nedeni hangisidir?**",
 s=["K'nin insanların uzun süre yaşaması için yapılmış olması", "K'nin Dünya'ya L'den daha uzak bir yerde dolanması", "L'nin elektrik elde etmek için panel kullanmaması", "L'nin astronotların deneylerini yaptığı yer olması"],
 cel=[None, "Kesitlerde yükseklik bilgisi yoktur; uyku tulumunun nedeni uzaklık değildir.", "Çizimde iki aracın da dışında güneş panelleri görülmektedir.", "Deney rafı K'dedir; L'nin içinde yalnız aynalar ve kamera vardır."],
 coz="K'nin içinde uyku tulumu, koşu bandı, yemek masası ve hava temizleme birimi vardır. Bunlar insanın yaşaması içindir; K uzay istasyonudur. L'de büyük ayna ve kamera bulunur, insana yer ayrılmamıştır; L uzay teleskobudur."),
# 30
dict(tip="hata bulma", kalip="tablolu", kurgu="KG4", z="kolay", g="P30", islev="Yusuf'un yazdıkları yalnız tablodadır.",
 k="Ödevinde Mars'taki gezgin araç ile Dünya'nın çevresindeki gözlem uydusunu karşılaştıran Yusuf, bulduklarını bir çizelgeye yazdı. Öğretmeni satırlardan birinin yanlış olduğunu söyledi.\n\n**Yusuf hangi satırı düzeltmelidir?**",
 s=["1", "2", "3", "4"], sira=True, dogru="4",
 cel=["Gezgin araç da gözlem uydusu da insansızdır; birinci satır doğrudur.", "İki araç da ölçümlerini ve görüntülerini Dünya'ya yollar; ikinci satır doğrudur.", "Biri yüzeyde, öteki yörüngede çalışır; üçüncü satırdaki fark doğrudur.", None],
 coz="Gezgin aracın uzaya çıkacak güçte bir motoru yoktur. O da uydu gibi roketle gönderilir, sonra Mars'ın yüzeyine indirilir. Bu yüzden dördüncü satırdaki fark yanlıştır; roketle gönderilme benzerlikler bölümüne yazılmalıdır."),
# 31
dict(tip="veri yorumlama", kalip="grafikli", kurgu="KG7", z="zor", g="P31", islev="Yüksekliğin zamanla değişimi yalnız grafiktedir.",
 k="İki hafta boyunca izlenen gözlem uydusu, uzay mekiği ve yer teleskobunun yerden yüksekliği aynı grafikte gösterildi. Grafiği hazırlayan kişi araçların adını yazmayı unuttu.\n\n**Grafikteki çizgiler hangi araçlara aittir?**",
 s=["K: gözlem uydusu, L: uzay mekiği, M: yer teleskobu", "K: uzay mekiği, L: gözlem uydusu, M: yer teleskobu", "K: gözlem uydusu, L: yer teleskobu, M: uzay mekiği", "K: yer teleskobu, L: uzay mekiği, M: gözlem uydusu"],
 cel=[None, "L çizgisi 12. günde yere döner; gözlem uydusu görevi boyunca yörüngede kalır.", "M çizgisi hep sıfıra yakındır; mekik ise yörüngeye çıkıp geri iner.", "K çizgisi 680 km'de sürer; yer teleskobu yükselmez, gözlemevinde kalır."],
 coz="Uydu fırlatıldıktan sonra yörüngede kalır; K çizgisi 680 km'de düz devam eder. Mekik görev sonunda Dünya'ya döner; L çizgisi 12. günde sıfıra iner. Yer teleskobu hiç uzaya çıkmaz; M çizgisi baştan sona yere yakındır."),
# 32
dict(tip="varsayım", kalip="görselli", kurgu="KG5", z="orta", g="P32", islev="İstasyonun iç yörüngede olduğu yalnız görseldedir.",
 k="Uzay istasyonuna birkaç ayda bir yeni astronotlar, yiyecek ve yedek parça gönderilir. Dünya'nın çevresindeki iki yörüngeyi inceleyen Mina, istasyonun yerinin değişmesi durumunda neler olacağını düşünüyor.\n\n**İstasyon dış yörüngeye taşınsaydı ne olurdu?**",
 s=["Yük ve astronot taşıyan araçlar daha uzun yol giderdi.", "Yük ve astronot taşıyan araçlar daha kısa yol giderdi.", "İstasyon bir turunu eskisinden daha kısa sürede atardı.", "İstasyondakiler Dünya'yı eskisinden daha yakından görürdü."],
 cel=[None, "Dış yörüngenin Dünya'ya daha yakın olduğunu sanır; görselde daha uzaktadır.", "Dış yörünge daha uzundur; yükseldikçe tur süresi kısalmaz, uzar.", "Dış yörüngede Dünya'dan uzaklaşılır; yüzey daha uzaktan görülür."],
 coz="Görselde istasyon, Dünya'ya yakın olan iç yörüngededir. Dış yörüngeye taşınırsa Dünya'dan uzaklaşır. Her taşıma aracı daha uzun yol gitmek ve daha çok yakıt kullanmak zorunda kalır. İnsanlı istasyonların alçakta dolanmasının önemli bir yararı budur."),
# 33
dict(tip="öncüllü çıkarım", kalip="öncüllü", kurgu="KG15", z="orta", g="P33", islev="Olayların tarihi ve görev türü yalnız zaman çizelgesindedir.",
 k="Türkiye'nin uzay çalışmalarını araştıran bir sınıf, seçtiği olaylardan bir zaman çizelgesi yaptı ve şu yargıları yazdı:\n\nI. Çizelgedeki uyduların hepsi aynı görevi yapar.\nII. İnsanlı görev, İMECE ile Türksat 6A arasında gerçekleşmiştir.\nIII. RASAT ile İMECE'nin görevi benzer, gönderildikleri yıl farklıdır.\n\n**Sınıfın yargılarından hangileri doğrudur?**",
 s=["Yalnız II", "I ve II", "II ve III", "I, II ve III"], sira=True, dogru="II ve III",
 cel=["RASAT ile İMECE'nin ikisinin de gözlem uydusu olduğunu okumaz.", "Türksat 6A'nın haberleşme uydusu olduğunu gözden kaçırır.", None, "Bütün uyduları gözlem uydusu sayar; birinci yargı yanlıştır."],
 coz="Çizelgede üç gözlem, bir haberleşme uydusu vardır; birinci yargı yanlıştır. İnsanlı görev Ocak 2024'tedir, İMECE'den (Nisan 2023) sonra, Türksat 6A'dan (Temmuz 2024) öncedir. RASAT ve İMECE gözlem uydusudur ama 2011 ve 2023'te gönderilmiştir."),
# 34
dict(tip="karar", kalip="tablolu", kurgu="KG13", z="zor", g="P34", islev="Roketlerin iki yükseklikte taşıyabildiği yük yalnız tablodadır.",
 k="Bir şirket, kütlesi 4250 kg olan haberleşme uydusunu yaklaşık 36 000 km yükseklikte dolandıracak. Elindeki roketlerden işi yapabilen en küçüğünü seçecek; tabloda roketler küçükten büyüğe sıralıdır.\n\n**Şirket hangi roketi seçmelidir?**",
 s=["K", "L", "M", "N"], sira=True, dogru="M",
 cel=["400 km sütununa bakar; K oraya 8000 kg taşır ama 36 000 km'ye yalnız 2500 kg çıkarır.", "4000 kg'ı yeterli sayar; uydunun kütlesi 250 kg fazladır.", None, "N de uyduyu taşır ama M'den büyüktür; şirket en küçük uygun roketi istiyor."],
 coz="Uydu yaklaşık 36 000 km'ye çıkacağı için son sütuna bakılır. K 2500 kg, L 4000 kg taşır; ikisi de 4250 kg için yetersizdir. M 5500 kg, N 8000 kg taşıyabilir. Bunların küçüğü M'dir."),
# 35
dict(tip="görüş değerlendirme", kalip="bağlam", kurgu="KG18", z="kolay",
 k="Sınıftaki tartışmada Kerim, \"Güçlü uzay teleskoplarımız varken Mars'a gezgin araç göndermeye gerek yok.\" dedi. Arkadaşları bu görüşe karşı kanıt arıyor.\n\n**Kerim'in görüşüne karşı en uygun kanıt hangisidir?**",
 s=["Gezgin araç, toprağı kazıp içindeki maddeleri inceleyebilir.", "Gezgin araç, Mars'a ulaşmak için aylarca yol gider.", "Uzay teleskobu, görüntülerini Dünya'ya sinyalle gönderir.", "Uzay teleskobu, atmosferin dışında gözlem yapabilir."],
 cel=[None, "Doğru bir bilgidir ama gezgin aracın gerekli olduğunu göstermez; zorluğunu anlatır.", "Gezgin araç da verilerini sinyalle yollar; bu bilgi bir üstünlük göstermez.", "Teleskobun üstünlüğünü anlatır; Kerim'in görüşünü çürütmek yerine güçlendirir."],
 coz="Kerim'in görüşünü çürütmek için teleskobun yapamadığı bir iş gösterilmelidir. Teleskop Mars'ı uzaktan görür, toprağına dokunamaz. Gezgin araç ise yüzeyde kazı yapar ve örneği yerinde inceler. İki teknoloji birbirinin yerini tutmaz."),
# 36
dict(tip="olumsuz kök", kalip="bağlam", kurgu="KG1", z="orta",
 k="Uzay haftası için afiş hazırlayan bir ekip, teknolojileri ikişer ikişer karşılaştıran cümleler yazdı. Cümlelerden biri basılmadan önce düzeltilmelidir.\n\n**Ekibin hangi karşılaştırması <u>yanlıştır</u>?**",
 s=["Uzay teleskobunda astronotlar yaşar, uzay istasyonunda yaşamaz.", "Roket yükü uzaya taşır, uydu taşındığı yörüngede görev yapar.", "Yer teleskobu bulutlu gecede çalışamaz, uzay teleskobu çalışır.", "Sonda uzak gök cisimlerine gider, istasyon Dünya'yı dolanır."],
 cel=[None, "Roketin taşıyıcı, uydunun görevli araç olduğunu doğru anlatır.", "Uzay teleskobu bulutların üstünde dolandığı için bulutlardan etkilenmez; cümle doğrudur.", "Sonda Dünya'dan uzaklaşır, istasyon ise yörüngede kalır; cümle doğrudur."],
 coz="Astronotların yaşadığı yer uzay istasyonudur; uzay teleskobu insansız çalışır. Bu cümlede iki teknolojinin özelliği yer değiştirmiştir. Öteki cümlelerde taşıma ile görev, bulutların etkisi ve gidilen yer doğru karşılaştırılmıştır."),
# 37
dict(tip="karşılaştırma", kalip="uzun şıklı", kurgu="KG1", z="orta",
 k="Prof. Dr. Nüzhet Gökdoğan, Türkiye'nin ilk kadın astronomudur; Güneş ve yıldızlar üzerine çalışmıştır. Alper Gezeravcı ise 2024'te Uluslararası Uzay İstasyonu'na giden ilk Türk uzay yolcusudur; orada 13 deney yapmıştır.\n\n**Bu iki kişinin çalışmaları nasıl karşılaştırılabilir?**",
 s=["Gökdoğan gök cisimlerini araştırmış, Gezeravcı uzayda deneyler yapmıştır.", "Gökdoğan uzayda deneyler yapmış, Gezeravcı gök cisimlerini araştırmıştır.", "İkisi de uzay istasyonunda çalışmış, ama farklı yıllarda görev almıştır.", "İkisi de astronottur; biri Güneş'e, öteki uzay istasyonuna gitmiştir."],
 cel=[None, "İki kişinin işini birbiriyle değiştirir; istasyona giden kişi Gezeravcı'dır.", "Metinde istasyona gittiği söylenen yalnız Gezeravcı'dır; Gökdoğan bir astronomdur.", "Güneş üzerine çalışmayı Güneş'e gitmek sanır; astronom ile astronotu karıştırır."],
 coz="Astronom gök cisimlerini inceler, bunun için uzaya gitmesi gerekmez. Gökdoğan bu işi yapmıştır. Gezeravcı ise uzay istasyonunda bulunmuş ve oradaki koşullarda deneyler yapmıştır. İkisi de uzay alanına katkı sağlar ama çalışma yerleri ve işleri farklıdır."),
# 38
dict(tip="karşılaştırma", kalip="bağlam", kurgu="KG2", z="kolay", baglam=False,
 k="Haberlerde uzaya giden kişiler için astronot, kozmonot ve taykonot sözcükleri kullanılır.\n\n**Bu üç sözcük için hangisi söylenebilir?**",
 s=["Üçü de uzayda görev yapar; ad, ülkelere göre değişir.", "Üçü de gözlemevinde çalışır; ad, teleskoba göre değişir.", "Üçü farklı işler yapar; yalnız astronot uzaya gider.", "Üçü farklı araç kullanır; yalnız kozmonot istasyonda kalır."],
 cel=[None, "Gözlemevinde gök cisimlerini inceleyen kişi astronomdur; bu sözcüklerle karıştırılır.", "Kozmonot ve taykonot da uzaya gider; sözcükler farklı işi göstermez.", "Astronot ve taykonotlar da uzay istasyonlarında kalır; ad, araca göre verilmez."],
 coz="Üç sözcük de uzayda çalışan kişiyi anlatır. Amerika'da astronot, Rusya'da kozmonot, Çin'de taykonot adı kullanılır. Yaptıkları iş benzerdir; fark yalnız adlandırmadadır. Gök cisimlerini inceleyen bilim insanına ise astronom denir."),
# 39
dict(tip="akıl yürütme", kalip="görselli", kurgu="KG17", z="zor", g="P39", islev="Uydunun zincirdeki yeri ve öncesi yalnız akış şemasındadır.",
 k="Aynı evde önce hava durumu, sonra uydudan yayımlanan bir çizgi film izleniyor. Bilgisayar öğretmeni, iki yayın hazırlanırken uydunun hangi basamakta yer aldığını iki akış şemasıyla gösterdi.\n\n**K ve L akışlarında uydunun yaptığı iş nasıl karşılaştırılır?**",
 s=["K'de veriyi kendisi toplar, L'de kendisine gönderileni aktarır.", "K'de kendisine gönderileni aktarır, L'de veriyi kendisi toplar.", "İki akışta da veriyi kendisi toplar ve yeryüzüne gönderir.", "İki akışta da yalnız yeryüzünden gönderilen yayını aktarır."],
 cel=[None, "L'de uydudan önce stüdyo vardır; yayını uydu toplamaz, stüdyo gönderir.", "L'deki çizgi filmi stüdyo hazırlar; uydunun topladığı bir veri değildir.", "K'de uydudan önce bir verici yoktur; bulutları uydunun kendisi görüntüler."],
 coz="K akışında uydudan önce bulutlar vardır. Bulutlar sinyal göndermez; uydu onları görüntüleyip veriyi kendisi toplar. L akışında ise uydudan önce stüdyo bulunur. Uydu, stüdyonun yolladığı yayını çanak antenlere aktarır."),
# 40
dict(tip="karar", kalip="görselli", kurgu="KG1", z="orta", g="P40", islev="Uyduların yüksekliği ve gördüğü alan yalnız görseldedir.",
 k="Bir tarım bakanlığı iki soruya yanıt arıyor: Kasırga hangi ülkelere yayılıyor? Küçük bir köyün tarlalarında ekinler nasıl gelişiyor? Elinde kameraları aynı güçte olan K ve L uyduları var.\n\n**Uydular bu sorular için nasıl kullanılmalıdır?**",
 s=["Kasırga için L, tarlalar için K", "Kasırga için K, tarlalar için L", "İki soru için de yalnız K", "İki soru için de yalnız L"],
 cel=[None, "Alçaktaki uydunun geniş alanı gördüğünü sanır; K'nin gördüğü alan küçüktür.", "K'nin gördüğü küçük alana kasırganın tamamı sığmaz.", "L tarlaların bulunduğu bölgeyi de görür ama çok uzaktan baktığı için ayrıntı kaybolur."],
 coz="L çok yüksektedir, görüş alanı kasırganın tamamını kapsar. K alçaktadır ve küçük bir alanı yakından görür; tarlaların ayrıntısı için uygundur. Kameralar aynı olduğundan farkı uyduların yüksekliği oluşturur."),
# 41
dict(tip="veri yorumlama", kalip="grafikli", kurgu="KG7", z="orta", g="P41", islev="Gözlem yapılan gün sayılarının değişimi yalnız grafiktedir.",
 k="Bir araştırmacı, dağdaki bir gözlemevi ile yörüngedeki uzay teleskobunun bir yıl boyunca kaç gün gözlem yapabildiğini kaydetti. Çizgilere K ve L adını verdi.\n\n**Uzay teleskobuna ait çizgi ve gerekçesi hangisidir?**",
 s=["K; gözlemi hava durumuna göre değişmez.", "K; yazın bulutsuz gecelerden yararlanır.", "L; yazın Dünya'ya daha çok yaklaşır.", "L; kışın yalnız gündüzleri gözlem yapar."],
 cel=[None, "Doğru çizgiyi seçer ama gerekçe yer teleskobuna uyar; K çizgisi yazın artmaz.", "Uzay teleskobunun yaza göre yaklaştığını sanır; L'deki değişimi bulutlu geceler açıklar.", "Kışın azalan gün sayısını teleskobun çalışma saatine bağlar; bunun nedeni hava koşullarıdır."],
 coz="K çizgisi yıl boyunca 28–29 gün civarında kalır. L ise kışın 8–10 güne iner, yazın 27 güne çıkar. Bulutlar yalnız yerdeki teleskobu engeller. Atmosferin dışındaki uzay teleskobu bundan etkilenmediği için K çizgisi ona aittir."),
# 42
dict(tip="akıl yürütme", kalip="görselli", kurgu="KG6", z="zor", g="P42", islev="Fotoğrafların nereden çekildiği yalnız görseldeki ipuçlarından bulunur.",
 k="Uzay arşivinde çalışan Lara, dört fotoğrafın etiketini kaybetti. Fotoğrafların her biri farklı bir teknolojiyle çekilmiştir. Lara, fotoğraftaki ipuçlarına bakarak etiketleri yeniden yazacak.\n\n**1'den 4'e kadar fotoğrafları çeken teknolojiler sırasıyla hangileridir?**",
 s=["Gözlem uydusu, gezgin araç, sonda, uzay istasyonu", "Uzay istasyonu, sonda, gezgin araç, gözlem uydusu", "Gözlem uydusu, sonda, gezgin araç, uzay istasyonu", "Sonda, gezgin araç, gözlem uydusu, uzay istasyonu"],
 cel=[None, "4. fotoğrafta insan eli ve pencere vardır; bu fotoğraf insansız uydudan çekilemez.", "Tekerlek izi olan 2. fotoğrafı sondaya, halkaların yakınından çekileni yüzey aracına verir.", "Dünya'daki fırtınayı sondaya, Satürn'ün halkalarını Dünya'yı izleyen uyduya verir."],
 coz="1'de Dünya'daki fırtına yukarıdan görülür: gözlem uydusu. 2'de tekerlek izi ve kamera gölgesi vardır: gezgin araç. 3'te Satürn çok yakındadır: sonda. 4'te pencere, kalem tutan bir insan eli vardır: uzay istasyonu."),
# 43
dict(tip="deney tasarımı", kalip="tablolu", kurgu="KG11", z="zor", g="P43", islev="Uçuşların yüksekliği ve kamerası yalnız tablodadır.",
 k="Gözlem uydularının neden farklı ayrıntılar gördüğünü merak eden bir grup, bir drona kamera takıp yerdeki çizgili kâğıdın fotoğrafını çekti. Grup, yalnız kamera türünün etkisini göstermek istiyor.\n\n**Grup hangi iki uçuşu karşılaştırmalıdır?**",
 s=["1 ve 3", "1 ve 2", "3 ve 4", "1 ve 4"],
 cel=[None, "İki uçuşta da A kamerası vardır; bu ikili yüksekliğin etkisini gösterir.", "İkisinde de B kamerası kullanılmıştır; değişen yalnız yüksekliktir.", "Hem yükseklik hem kamera değişmiştir; sonucun nedeni ayırt edilemez."],
 coz="Yalnız kameranın etkisini görmek için yükseklik aynı, kamera farklı olmalıdır. 1. ve 3. uçuşlar 20 m'de yapılmış, birinde A, ötekinde B kullanılmıştır. Ayrıntı 3 cm'den 1 cm'ye inmiştir; bu fark kameradan gelir."),
# 44
dict(tip="karşılaştırma", kalip="görselli", kurgu="KG2", z="kolay", g="P44", islev="Roketlerin taşıdığı yükler yalnız kesit görselinde vardır.",
 k="Fırlatma alanını gezen öğrenciler, aynı türden iki roketin burun bölümünü gösteren kesit çizimlerine bakıyor. Rehber onlardan bir benzerlik ve bir fark söylemelerini istiyor.\n\n**K ve L roketleri için hangi karşılaştırma doğrudur?**",
 s=["İkisi de taşıyıcıdır; K uydu, L astronot taşır.", "İkisi de taşıyıcıdır; K astronot, L uydu taşır.", "İkisi de insansızdır; K uydu, L sonda taşır.", "İkisi de insanlıdır; K az, L çok astronot taşır."],
 cel=[None, "Yükleri ters okur; koltuklarda oturan astronotlar L'nin burnundadır.", "L'nin kapsülünde üç astronot vardır; bu roket insansız değildir.", "K'nin burnunda insan değil, panelleri katlanmış bir uydu bulunur."],
 coz="İki roketin gövdesi, motoru ve kulesi aynıdır; ikisi de yükünü uzaya taşır. Fark yüktedir: K'nin burnunda panelleri katlanmış bir uydu, L'nin tepesindeki kapsülde ise üç astronot vardır. Aynı tür roket farklı görevlerde kullanılabilir."),
# 45
dict(tip="hipotez sınama", kalip="bağlam", kurgu="KG10", z="kolay",
 k="Bir öğrenci sunumunda şöyle dedi: \"Uzay araştırmaları için geliştirilen bütün araçlar Dünya'nın çevresinde dolanır.\" Dinleyenler bu cümleyi bozan örnekler arıyor.\n\n**Cümleyi çürüten örnekler hangi seçenekte birlikte verilmiştir?**",
 s=["Uzay sondası ve Mars'taki gezgin araç", "Haberleşme uydusu ve uzay istasyonu", "Uzay istasyonu ve Hubble Teleskobu", "Hava tahmini uydusu ve konum uydusu"],
 cel=[None, "İkisi de Dünya'nın çevresinde dolanır; cümleyi bozmaz, ona uyar.", "İnsanlı ve insansız iki örnektir ama ikisi de Dünya'nın yörüngesindedir.", "Görevleri farklıdır ama ikisi de Dünya'nın çevresinde dolanır."],
 coz="\"Bütün\" diyen bir cümleyi çürütmek için ona uymayan örnek yeterlidir. Sonda Dünya'dan uzaklaşıp başka gök cisimlerine gider. Gezgin araç Mars'ın yüzeyinde çalışır. Uydular, uzay istasyonu ve Hubble ise Dünya'nın çevresinde dolanır."),
# 46
dict(tip="öncüllü çıkarım", kalip="öncüllü", kurgu="KG1", z="zor", g="P46", islev="Teleskopların yeri ve ayna çapı yalnız tablodadır.",
 k="Türkiye'deki iki teleskop ile uzaydaki iki teleskobu yan yana inceleyen Umay şu yargıları yazdı:\n\nI. Uzaydaki her teleskobun aynası, yerdekilerin hepsinden büyüktür.\nII. Hubble ve James Webb, ışığı atmosferden geçmeden alır.\nIII. Yerdeki teleskoplardan yüksekte olanın aynası daha büyüktür.\n\n**Tabloya göre Umay'ın hangi yargıları doğrudur?**",
 s=["Yalnız II", "I ve II", "II ve III", "I, II ve III"], sira=True, dogru="II ve III",
 cel=["3170 m'deki DAG'ın 4 m'lik aynasını, 2500 m'deki RTT150'ninkiyle karşılaştırmaz.", "Yalnız James Webb'e bakıp genelleme yapar; Hubble'ın aynası DAG'ınkinden küçüktür.", None, "Hubble'ın 2,4 m'lik aynasının DAG'ın 4 m'lik aynasından küçük olduğunu görmez."],
 coz="Hubble'ın aynası 2,4 m, DAG'ınki 4 m'dir; birinci yargı yanlıştır. Hubble ve James Webb atmosferin dışındadır, ışık onlara atmosferden geçmeden ulaşır. DAG 3170 m'de ve 4 m aynalı, RTT150 2500 m'de ve 1,5 m aynalıdır; üçüncü yargı doğrudur."),
# 47
dict(tip="neden-sonuç", kalip="uzun şıklı", kurgu="KG15", z="zor", g="P47", islev="Araçların uzaklıkları yalnız tablodadır.",
 k="Hubble bozulduğunda astronotlar uzay mekiğiyle yanına gidip onu onardı. James Webb için ise böyle bir onarım yolculuğu planlanmadı. Bir öğrenci bunun nedenini uzaklıklara bakarak açıklamak istiyor.\n\n**Tablodaki uzaklıklar hangi açıklamayı destekler?**",
 s=["Hubble mekiğin çıkabildiği uzaklıktaydı, James Webb ise bu sınırın çok ötesindedir.", "Hubble uzay istasyonundan alçaktaydı, James Webb ise istasyonla aynı yüksekliktedir.", "İkisi de mekiğin sınırı içindeydi, ama yalnız Hubble'ın parçaları değiştirilebiliyordu.", "İkisi de mekiğin sınırı dışındaydı, ama yalnız Hubble Ay'a yakın bir yerdeydi."],
 cel=[None, "Hubble 550 km ile istasyondan yüksektedir; James Webb ise 1,5 milyon km uzaktadır.", "James Webb'in uzaklığını okumaz; 1 500 000 km, 600 km'lik sınırın çok dışındadır.", "Hubble 550 km'dedir; 600 km'lik sınırın içindedir ve Ay'a yakın değildir."],
 coz="Mekik en çok yaklaşık 600 km'ye çıkabiliyordu. Hubble yaklaşık 550 km'de olduğu için astronotlar ona ulaşabildi. James Webb 1 500 000 km uzaktadır; bu, Ay'dan bile daha uzaktır. Onarım farkını tablodaki uzaklıklar açıklar."),
# 48
dict(tip="akıl yürütme", kalip="bağlam", kurgu="KG6", z="orta",
 k="Açık denizdeki bir teknede kaptan uydu telefonuyla karayla konuşabiliyor, uydudan gelen bulut haritasını da görebiliyor. Ancak ekrandaki deniz haritasında teknesinin yeri gösterilemiyor. Teknedeki cihazların hepsi sağlamdır.\n\n**Kaptan hangi uydulardan sinyal <u>alamamaktadır</u>?**",
 s=["Konum belirleme uyduları", "Haberleşme uyduları", "Hava tahmini uyduları", "Bilimsel araştırma uyduları"],
 cel=[None, "Uydu telefonu çalışmaktadır; haberleşme uydularından sinyal gelmektedir.", "Bulut haritası ekranda görünmektedir; hava tahmini uydularının verisi ulaşmaktadır.", "Teknenin yerini bulmak bu uyduların işi değildir; soruna yol açamaz."],
 coz="Çalışan hizmetler elenerek ilerlenir. Telefon görüşmesi haberleşme uydularının, bulut haritası hava tahmini uydularının çalıştığını gösterir. Eksik olan bilgi teknenin yeridir. Yer bilgisini konum belirleme uydularından gelen sinyaller sağlar."),
# 49
dict(tip="karar", kalip="tablolu", kurgu="KG8", z="zor", g="P49", islev="Seçeneklerin özellikleri yalnız tablodadır.",
 k="Jüpiter'in buzlu uydusu Europa'yı inceleyecek ekip dört koşul belirledi: 1 km'den küçük ayrıntılar görülmeli, yüzeyin en az %90'ı görüntülenmeli, görev 10 yılda bitmeli, hiçbir insan tehlikeye atılmamalı. Tabloda ekibin tahminleri var.\n\n**Ekip hangi seçeneği kullanmalıdır?**",
 s=["K", "L", "M", "N"], sira=True, dogru="L",
 cel=["Süresi kısadır ve insansızdır; ancak yüzeyin yalnız %20'sini görebilir.", None, "Ayrıntı, alan ve süre uygundur; ama içinde insan vardır, son koşulu sağlamaz.", "En hızlı seçenektir; ancak 150 km'den küçük ayrıntıları göremez."],
 coz="Koşullar sırayla uygulanır. 1 km'den küçük ayrıntı için N elenir. Yüzeyin en az %90'ı için K elenir. İnsansız olma koşulu M'yi eler. Geriye 0,5 km ayrıntı, %95 yüzey ve 9 yıl ile çevresinde dolanan sonda (L) kalır."),
# 50
dict(tip="genelleme", kalip="tablolu", kurgu="KG14", z="zor", g="P50", islev="Gruplardaki araçlar yalnız tablodadır.",
 k="Uzay araçlarını bir kurala göre iki gruba ayıran Emir, kuralını kimseye söylemedi. Arkadaşları önce kuralı bulacak, sonra kalan iki aracı yerleştirecek.\n\n**Emir'in kuralı ve kalan araçların grubu hangi seçenekte doğrudur?**",
 s=["Kural: İnsan taşıma. Kapsül 1. gruba, Hubble 2. gruba girer.", "Kural: İnsan taşıma. Hubble 1. gruba, kapsül 2. gruba girer.", "Kural: Dünya'nın çevresinde dolanma. İkisi de 1. gruba girer.", "Kural: Roketle gönderilme. İkisi de 2. gruba girer."],
 cel=[None, "Kuralı doğru bulur ama yanlış uygular; Hubble insansızdır, kapsülde astronot vardır.", "Haberleşme uydusu da Dünya'yı dolanır ama 2. gruptadır; kural bu olamaz.", "1. gruptaki araçlar da roketle uzaya gönderilmiştir; bu özellik grupları ayırmaz."],
 coz="1. gruptaki istasyonda ve mekikte insan bulunur; 2. gruptaki uydu, sonda ve gezgin araç insansızdır. Kural insan taşımadır. Kapsül astronot götürdüğü için 1. gruba, insansız çalışan Hubble 2. gruba girer. Haberleşme uydusu 2. grupta olduğundan kural yörünge olamaz."),
]
O = [
dict(tip="benzerlik-farklılık listeleme", z="kolay", g="P51",
 k="Ay'da kullanılan araçları tanıtan bir sergide iki aracın çizimi yan yana duruyor. İkisi de Ay'ın yüzeyinde çalışmak için yapılmıştır.",
 p=[("**Çizimlerden yararlanarak iki aracın iki benzerliğini yazınız.**", "İkisi de tekerleklidir ve Ay'ın yüzeyinde ilerler. İkisinde de Dünya ile haberleşmek için anten vardır. (İkisinin de uzaya roketle taşınması da kabul edilir.)", 2, "Her doğru benzerlik 1 puandır; \"ikisi de araçtır\" gibi çizimdeki bir özelliğe dayanmayan yanıta puan verilmez."),
    ("**İki aracın kim tarafından ve nasıl yönetildiğindeki farkı açıklayınız.**", "K aracını üstünde oturan astronot sürer. L aracında insan yoktur; Dünya'dan gönderilen komutlarla ve kendi kameralarıyla ilerler.", 3, "Yalnız \"K insanlı, L insansız\" yazan 1 puan alır; K'yi astronotun sürdüğünü ekleyen 2 puan alır, L'nin komutlarını Dünya'dan aldığını da yazan tam puana ulaşır."),
    ("**Ay'da üç yıl sürecek bir araştırma için hangi aracın uygun olduğunu gerekçesiyle yazınız.**", "L uygundur; çünkü içinde yiyecek, su ve havaya ihtiyaç duyan insan yoktur, güneş paneliyle uzun süre çalışabilir.", 3, "Yalnız L'yi seçen 1 puan alır; gerekçede insanın yaşam ihtiyaçlarından ya da güneş panelinden birini söyleyen 3 puan alır, \"daha gelişmiş\" gibi genel gerekçe ek puan getirmez.")]),
dict(tip="belirleme", z="kolay", g="P52",
 k="Ders kitabındaki karşılaştırma tablosunu bilgisayara geçiren İpek, üç kutuyu boş bırakıp yerlerine K, L ve M yazdı.",
 p=[("**K, L ve M yerine gelmesi gereken bilgileri yazınız.**", "K: Evet. L: Dünya'nın yörüngesi. M: Yüzeyde dolaşıp kaya ve toprak incelemek (fotoğraf çekmek, ölçüm yapmak da kabul edilir).", 3, "K, L ve M'nin her biri için 1 puan verilir; L'ye yalnız \"uzay\" yazan bu kutudan puan alamaz, çünkü gezgin araç da uzaydadır."),
    ("**Tabloda ortak bir özelliği bulunan iki teknolojiyi, bu özelliği belirterek yazınız.**", "Uzay istasyonu ile haberleşme uydusu: ikisinin de görev yeri Dünya'nın yörüngesidir. Ya da insansız olan iki teknoloji (örneğin gezgin araç ile yer teleskobu): ikisinde de insan yaşamaz.", 3, "Teknoloji çiftini doğru yazıp ortak bilgiyi belirtmeyen 1 puan alır; ortak bilgiyi yazıp teknolojilerden birini yanlış yazan da 1 puan alır.")]),
dict(tip="görev bölümü açıklama", z="orta", g="P53",
 k="Uluslararası Uzay İstasyonu'nun büyük bölümleri uzaya parça parça taşındı. Bir belgeselin afişinde bu çalışmadan bir an canlandırılıyor.",
 p=[("**Afişe göre uzay mekiğinin istasyonun kurulmasında yaptığı iki işi yazınız.**", "Yük bölümünde istasyonun yeni parçasını taşımıştır. Parçayı yerine takacak astronotları da getirmiştir. (Robot kolla parçayı çıkarmak da kabul edilir.)", 2, "Parça taşıma ve astronot getirme (ya da robot kolla yerleştirme) işlerinin her biri 1 puandır; \"istasyona yardım etmiştir\" yanıtı puan almaz."),
    ("**Uzay istasyonu ile uzay mekiğini, uzayda kalma süresi ve görevi bakımından karşılaştırınız.**", "İstasyon yıllarca yörüngede kalır; içinde yaşanır ve deney yapılır. Mekik birkaç gün ya da hafta kalıp Dünya'ya döner; görevi insan ve yük taşımaktır.", 4, "Süre karşılaştırması 2 puan, görev karşılaştırması 2 puandır; bir ölçütte yalnız tek aracı anlatan yanıt o ölçütten 1 puan alır."),
    ("**Mekikler bugün uçmadığına göre istasyona astronotların nasıl gönderildiğini açıklayınız.**", "Astronotlar, roketlerin taşıdığı kapsüllerle istasyona gönderilir; kapsül görev sonunda onları Dünya'ya geri getirir.", 2, "Yalnız \"roketle\" yazan 1 puan alır; astronotların roketin ucundaki kapsülde yolculuk ettiğini ekleyen tam puan alır.")]),
dict(tip="iddia sınama", z="zor",
 k="Okul gazetesinin \"İnsan mı, robot mu?\" köşesinde iki yazı yayımlandı.\nSelim: \"Uzak gezegenleri yalnız insansız araçlarla araştırmalıyız. Araçlar yemek yemez, yorulmaz ve geri dönmeleri gerekmez.\"\nPınar: \"İnsan, beklenmedik bir durumda hemen karar verir ve bozulan parçayı onarır. Robot ise önceden hazırlanmadığı bir işi yapamaz.\"",
 p=[("**Selim'in düşüncesini destekleyen gerçek bir uzay teknolojisini örnek göstererek açıklayınız.**", "Voyager 1 gibi uzay sondaları on yıllarca insansız yol alıp Jüpiter ve Satürn'ü incelemiştir. (Mars gezgini Perseverance gibi örnekler de kabul edilir.)", 3, "Yalnız \"sonda\" ya da \"gezgin araç\" yazan 1 puan alır; örneğin insansız olmasıyla Selim'in gerekçesi arasında bağ kuran 3 puan alır."),
    ("**Pınar'ın düşüncesini destekleyen bir uzay görevini örnek vererek açıklayınız.**", "Hubble Uzay Teleskobu bozulunca astronotlar uzay mekiğiyle gidip onu onarmıştır; bu işi insanlar yapmıştır. (İstasyondaki deney ve onarımlar da kabul edilir.)", 3, "Yalnız \"astronotlar onarım yapar\" yazan 1 puan alır; hangi araçta ya da görevde olduğunu da belirten 3 puan alır."),
    ("**Neptün'e gönderilecek ilk araç için hangi yazarın görüşünün uygun olduğuna karar verip bir gerekçe yazınız.**", "Selim'in görüşü uygundur; Neptün'e yolculuk yıllar sürer, insan için yiyecek, hava ve geri dönüş sağlamak çok zordur.", 2, "Selim'i seçip gerekçe yazmayan 1 puan alır; Pınar'ı seçen yanıt, yolculuk süresi ve yaşam ihtiyaçları sorununa çözüm önerdiyse 1 puan alır.")]),
dict(tip="veri yorumlama", z="orta", g="P55",
 k="Bir ülkenin görevdeki uyduları 2010 ve 2020 yıllarında sayıldı. Uzay ajansı, sonuçları görev türlerine göre bir rapora koydu.",
 p=[("**Sayısı en çok artan uydu türünü, artış miktarlarını hesaplayarak belirleyiniz.**", "Haberleşme 6 − 4 = 2, yeryüzü gözlemi 5 − 1 = 4, bilimsel araştırma 2 − 1 = 1. En çok artan yeryüzü gözlem uydularıdır.", 3, "Yalnız uydu türünü doğru yazan 1 puan alır; farklardan en az ikisini doğru hesaplayıp türü yanlış seçen 1 puan, üç farkı bulup türü yazmayan 2 puan alır."),
    ("**Her iki yılda da en kalabalık olan uydu türünün günlük yaşamda sağladığı bir kolaylığı yazınız.**", "Haberleşme uydularıdır. Televizyon yayını izlemeyi, uzak yerlerle görüşmeyi ya da internete bağlanmayı sağlar.", 2, "Haberleşme uydusunu belirleyip kullanım örneği vermeyen 1 puan alır; örneği konum bulma ya da hava tahmininden seçen yanıt örnek puanını alamaz."),
    ("**Artan gözlem uydularının ülkenin hangi sorununu çözmesine yardım edebileceğini bir örnekle açıklayınız.**", "Orman yangınlarını erken fark edebilir; uydular aynı bölgeyi sık sık görüntüleyip dumanı ve yanan alanı gösterir. (Sel, kuraklık, tarım, kaçak yapı örnekleri de kabul edilir.)", 3, "Yalnız sorunun adını yazan 1 puan alır; uydunun görüntü alarak bu soruna nasıl yardım ettiğini söyleyen 3 puan alır.")]),
dict(tip="duruma uygulama", z="orta", g="P56",
 k="Gece olan bir depremden sonra kasabanın telefon direkleri devrildi. Sabah, arama kurtarma merkezine kasabanın yukarıdan çekilmiş iki görüntüsü ulaştı.",
 p=[("**Görüntüleri sağlayan uydu türünü yazınız.**", "Gözlem uydusu (yer gözlem uydusu).", 1, "Kısmi puan yoktur; \"uydu\" yanıtı türü belirtmediği için puan almaz."),
    ("**İki görüntüyü karşılaştırarak kurtarma ekiplerinin yolunu etkileyecek iki değişikliği yazınız.**", "Irmağın üstündeki köprü ortasından kırılmıştır. Kuzeye giden yol toprak kaymasıyla kapanmıştır.", 2, "Kırılan köprü 1 puan, toprakla kapanan yol 1 puandır; yıkılan binaları yazan yanıt ekiplerin yolunu etkilemediği için puan almaz."),
    ("**Kasabayla yeniden haberleşmek ve ekiplerin yerini izlemek için gereken iki uydu türünü, sağladıkları yararla birlikte yazınız.**", "Haberleşme uydusu: direkler devrilse de uydu telefonuyla görüşme sağlar. Konum belirleme uydusu: ekiplerin haritadaki yerini gösterir.", 4, "Her uydu türü 1 puan, ona uygun yarar 1 puandır; iki uydunun yararını birbiriyle değiştiren yanıt yalnız tür puanlarını alır.")]),
dict(tip="uydu tasarlama", z="zor",
 k="Uydu tasarımı üzerine açılan bir öğrenci yarışmasının görevi şudur: \"Van Gölü'ndeki kirliliğin yayılmasını beş yıl boyunca her hafta izleyecek bir uydu öneriniz.\"",
 p=[("**Uydunuzda bulunması gereken üç parçayı, her birinin görevini belirterek yazınız.**", "Kamera: gölün görüntüsünü alır. Güneş paneli: beş yıl boyunca elektrik sağlar. Anten: görüntüleri Dünya'ya gönderir. (Pil, bilgisayar, yön ayarlayan motor da kabul edilir.)", 3, "Göreviyle birlikte yazılan her parça 1 puandır; parçaları sıralayıp görevlerini yazmayan yanıt en çok 1 puan alır. Kamera ya da ölçüm aracı yoksa 2 puan geçilmez."),
    ("**Uydunuzu İMECE ve Türksat 6A ile görevi bakımından karşılaştırarak hangisine daha çok benzediğini açıklayınız.**", "İMECE'ye daha çok benzer; çünkü İMECE de yeryüzünü görüntüleyen bir gözlem uydusudur. Türksat 6A ise yayın ve görüşme aktaran bir haberleşme uydusudur.", 3, "Yalnız İMECE'yi yazan 1 puan alır; İMECE'nin gözlem görevini söyleyen 2 puan, Türksat 6A'nın farkını da yazan 3 puan alır."),
    ("**Bu iş için yer teleskobunun neden kullanılamayacağını açıklayınız.**", "Yer teleskobu yeryüzünden gökyüzüne bakar; gölü yukarıdan ve bütün olarak görüntüleyemez.", 2, "\"Uygun değildir\" deyip teleskobun gök cisimlerini gözlediğini yazan 1 puan alır; gölün yukarıdan görülmesi gerektiğini ekleyen 2 puan alır.")]),
dict(tip="hata düzeltme", z="orta", g="P58",
 k="Yapay uydu ile uzay sondasını karşılaştıran Tarkan, ödevini üç satırlık bir çizelgeye yazdı. Öğretmeni çizelgede iki yanlış bilgi olduğunu, bunların farklı satırlarda bulunduğunu söyledi.",
 p=[("**Yanlış bilgilerin bulunduğu satırları ve sütunları yazınız.**", "2. satırın \"farklı özellikleri\" sütunu ve 3. satırın \"ortak özellikleri\" sütunu.", 2, "Her yanlış bilginin satırı ve sütunu birlikte doğruysa 1 puan verilir; yalnız satır numaralarını (2 ve 3) yazan 1 puan alır."),
    ("**İki yanlış bilgiyi doğru biçimde yeniden yazınız.**", "Sonda da topladığı verileri Dünya'ya gönderir. Uyduların hepsi gökyüzünü incelemez; birçoğu yeryüzünü görüntüler ya da haberleşme sağlar.", 4, "Sondanın veri gönderdiğini yazmak 2 puan, uyduların yalnız gökyüzünü incelemediğini örnekle yazmak 2 puandır; örnek vermeden \"hepsi incelemez\" yazan bu bölümden 1 puan alır."),
    ("**Çizelgeye eklenebilecek yeni bir fark yazınız.**", "Uydu Dünya'ya yakın kalır, sonda ile haberleşmek ise uzaklık yüzünden daha uzun sürer. (Sondaların güneşten uzakta nükleer pil kullanabilmesi de kabul edilir.)", 2, "Farkın yalnız bir aracı anlatan yarısını yazan 1 puan alır; çizelgede zaten bulunan bir farkı yineleyen yanıt puan almaz.")]),
dict(tip="deney tasarlama", z="zor", g="P59",
 k="Uzay istasyonunda bitki yetiştiren astronotlar, aynı yaştaki fidelerin yeryüzündekilerden farklı büyüdüğünü bildirdi. Bir üniversite, iki ortamdaki büyütme kutularını çizerek öğrencilere gönderdi.",
 p=[("**Köklerin uzama yönünü iki ortam için karşılaştırınız.**", "Yeryüzünde köklerin hepsi aşağıya doğru uzamıştır. İstasyonda kökler belirli bir yöne değil, farklı yönlere yayılmıştır.", 2, "Yalnız bir ortamdaki kökleri doğru anlatan 1 puan alır; gövdeyi anlatan yanıt kök puanı almaz."),
    ("**Bu karşılaştırmada iki kutuda aynı tutulan üç özelliği yazınız.**", "Fide sayısı, ışığın yeri (kapaktaki lamba) ve kutunun türü aynıdır. (Fidelerin yaşı ve yetiştirme pedi de kabul edilir.)", 3, "Aynı tutulan her özellik 1 puandır; \"ortam\" ya da \"suyun biçimi\" yazan yanıt, bunlar iki kutuda farklı olduğu için o maddeden puan alamaz."),
    ("**Fidelerin istasyondaki ışığa nasıl tepki verdiğini araştıracak bir deneyi, değiştirilen ve ölçülen özelliği belirterek planlayınız.**", "İstasyonda özdeş iki kutu alınır; birinde lamba kapakta, ötekinde yan duvarda olur (değiştirilen: ışığın yeri). Bir hafta sonra gövdelerin eğildiği yön ve açı ölçülür. Su, fide sayısı ve süre aynı tutulur.", 4, "Işığın yerini ya da miktarını değiştirmek 2 puan, gövdenin yönünü ya da boyunu ölçmek 1 puan, öteki koşulları eşit tutmak 1 puandır. İki özelliği birden değiştiren plan değiştirme bölümünden 1 puan alır.")]),
dict(tip="hesaplama-açıklama", z="zor", g="P60",
 k="Uzay araçlarına komutlar radyo sinyaliyle gönderilir. Bir görev merkezi, Dünya'dan yollanan komutun farklı gök cisimlerindeki araçlara yaklaşık varış sürelerini grafiğe döktü. Ay için süre yalnız 1 saniye kadardır.",
 p=[("**Mars'taki bir araca komut gönderip \"aldım\" yanıtını duymanın en az kaç dakika sürdüğünü hesaplayınız.**", "Komut 12 dakikada gider, yanıt 12 dakikada döner: 12 + 12 = 24 dakika.", 2, "Yalnız gidişi hesaplayıp 12 dakika yazan 1 puan alır; 12 + 12 işlemini kurup toplamada hata yapan da 1 puan alır."),
    ("**Mars'taki gezgin aracın önüne çıkan bir çukuru kendi başına fark edip durabilmesinin neden gerekli olduğunu açıklayınız.**", "Dünya'daki ekip çukuru gördüğünde araç çoktan ilerlemiş olur; \"dur\" komutu da 12 dakika sonra ulaşır. Araç bu sürede çukura düşebilir.", 3, "\"Sinyal geç gider\" yazan 1 puan alır; gecikme süresince aracın ilerlemeyi sürdüreceğini belirten 3 puan alır."),
    ("**Uzay istasyonundaki astronotların Dünya ile neden karşılıklı konuşabildiğini, Mars'taki araçla karşılaştırarak açıklayınız.**", "İstasyon yaklaşık 400 km yüksektedir, Ay'dan bile çok yakındır. Sinyal bir saniyeden kısa sürede gider; Mars'taki araca ise dakikalar sonra ulaşır.", 3, "Yalnız istasyonun yakın olduğunu yazan 1 puan alır; sinyalin çok kısa sürede ulaştığını ekleyen 2 puan, Mars'taki dakikalarca gecikmeyle karşılaştıran 3 puan alır.")]),
dict(tip="günlük yaşamla ilişkilendirme", z="kolay", g="P61",
 k="Uzay çalışmaları için geliştirilen bazı teknolojiler zamanla evlerimize girdi. Teknoloji tarihi dersinde öğrencilere dört ürünün kullanımını gösteren kartlar dağıtıldı. K'deki ürün, kulaktan yayılan ısıyı algılayarak çalışır.",
 p=[("**L, M ve N'deki ürünlerin her biriyle ilgili uzay teknolojisini yazınız.**", "L: uzay araçlarındaki kameralar için geliştirilen kamera algılayıcısı (uydu ya da uzay teleskobu kamerası da kabul edilir). M: uyduların elektrik elde ettiği güneş paneli. N: konum belirleme uyduları.", 3, "Her ürün için doğru teknoloji 1 puandır; N için yalnız \"uydu\" yazan, uydunun türünü belirtmediği için puan alamaz."),
    ("**K'deki ürün ile yıldızların sıcaklığını ölçen uzay araçları arasındaki benzerliği açıklayınız.**", "İkisi de cisme dokunup beklemeden, cismin yaydığı ısı ışınlarını (kızılötesi) algılayarak sıcaklığı belirler.", 3, "\"İkisi de sıcaklık ölçer\" yazan 1 puan alır; yayılan ısının uzaktan algılandığını söyleyen 3 puan alır."),
    ("**M'deki panelin evde ve uyduda kullanılması arasındaki bir farkı yazınız.**", "Evdeki panel bulutlu havada ve gece az ya da hiç elektrik üretmez; uydudaki panel bulutlardan etkilenmez. (Uyduda başka elektrik kaynağına bağlanamama, panellerin katlanarak taşınması da kabul edilir.)", 2, "Yalnız bir kullanım yerini anlatıp ötekiyle karşılaştırmayan 1 puan alır; \"biri evde, biri uzayda\" yanıtı puan almaz.")]),
dict(tip="sınıflandırma", z="orta", g="P62",
 k="Yapılandırılmış grid etkinliğinde altı özellik kutulara yazıldı. Öğrenciler bu kutuları kullanarak uzay istasyonunu, haberleşme uydusunu ve uzay sondasını karşılaştıracak.",
 p=[("**Uzay istasyonuna ait özelliklerin kutu numaralarını yazınız.**", "1, 2 ve 5.", 3, "Her doğru numara 1 puandır; 3, 4 ya da 6'yı da ekleyen yanıttan her yanlış numara için 1 puan düşülür, puan sıfırın altına inmez."),
    ("**Üç teknolojide de bulunan özelliğin kutu numarasını, nedenini belirterek yazınız.**", "5. İstasyon, uydu ve sonda topladıkları ya da aktardıkları bilgiyi Dünya'ya sinyalle gönderir.", 2, "Yalnız 5 yazan 1 puan alır; 1 yazan yanıt, sonda Dünya'nın çevresinde kalmadığı için puan almaz."),
    ("**Uydu ile sondayı birbirinden ayıran iki kutuyu yazıp nedenini açıklayınız.**", "1 ve 3. Uydu Dünya'nın çevresinde dolanır (1); sonda ise başka gezegenlerin yakınına gider (3).", 3, "İki numarayı açıklamasız yazan 1 puan, tek numarayı doğru açıklamasıyla yazan 2 puan alır; 4 yazan yanıt, iki araç da insansız olduğu için o numaradan puan alamaz.")]),
dict(tip="metinden çıkarım", z="orta",
 k="Alper Gezeravcı, 2024'te bir kapsülle Uluslararası Uzay İstasyonu'na gitti ve orada Türk bilim insanlarının hazırladığı 13 deneyi yaptı. Görev armasında Türk bayrağı, turkuaz renkli Türkiye haritası, Cumhuriyetin 100. yılını anlatan \"100\" sayısı ve 16 yıldız bulunuyordu.",
 p=[("**Deneylerin bir gözlem uydusunda değil, uzay istasyonunda yapılmasının iki nedenini yazınız.**", "İstasyonda deneyi yapacak ve sonuçları izleyecek insan bulunur. İstasyonda laboratuvar araçları ve insanın yaşayabileceği hava vardır; gözlem uydusu ise insansızdır. (Deney örneklerinin astronotlarla Dünya'ya getirilebilmesi de kabul edilir; yalnız 'ağırlıksız ortam' yeterli değildir, uyduda da aynı ortam vardır.)", 4, "Her neden 2 puandır; \"istasyon daha büyüktür\" yazan yanıt, bunu insan ya da laboratuvarla ilişkilendirmediyse 1 puan alır."),
    ("**Armadaki iki simgeyi, neyi anlattığını belirterek yazınız.**", "\"100\" sayısı Cumhuriyetin 100. yılını, turkuaz harita Türkiye'yi anlatır. (Bayrağın ülkemizi temsil ettiği de kabul edilir.)", 2, "Simgeyi anlamıyla birlikte yazmak 1 puandır; yalnız simgeleri sıralayan yanıt puan almaz."),
    ("**Uzay istasyonunda araştırılabilecek, ölçüm yapmaya uygun bir soru yazınız.**", "Örnek: Uzay istasyonunda kalan bir kişinin kas gücü 14 günde nasıl değişir? (Uzay ortamında ölçülebilen her soru kabul edilir.)", 2, "Konu adı yazıp soru kurmayan ya da ölçülemeyen bir soru yazan 1 puan alır (örnek: \"Uzay güzel midir?\" puan almaz)."),]),
dict(tip="görev tasarlama", z="zor", g="P64",
 k="Venüs, yüzeyi Güneş Sistemi'ndeki en sıcak gezegendir ve kalın bulutlarla kaplıdır. Bir araştırma ekibi, Venüs'e gönderebileceği üç aracın özelliklerini tabloda karşılaştırıyor.",
 p=[("**Yüzeyin tamamının haritasını çıkaracak aracı, tablodaki iki bilgiye dayanarak seçiniz.**", "Yörünge aracı. Yıllarca çalışır ve radarıyla bulutların altını görebilir.", 3, "Aracı doğru seçip tek bilgi kullanan 2 puan, gerekçe yazmayan 1 puan alır."),
    ("**Yüzeye inen aracın Mars'taki gezgin araçlardan neden çok daha kısa çalıştığını açıklayınız.**", "Venüs'ün yüzeyi yaklaşık 465 °C'tur; bu sıcaklık aracın elektronik parçalarını kısa sürede bozar. Mars'ın yüzeyi bu kadar sıcak değildir.", 2, "Yalnız \"Venüs sıcaktır\" yazan 1 puan alır; sıcaklığın araç parçalarına etkisini belirten 2 puan alır."),
    ("**Üç aracın en az ikisini birlikte kullanan bir Venüs görevi tasarlayınız ve araçların işlerini belirtiniz.**", "Örnek: Önce yörünge aracı yüzeyin haritasını çıkarır ve inilecek düz bir yer bulur. Sonra yüzeye inen araç birkaç saat içinde toprağı inceleyip ölçümlerini yörünge aracına yollar. Yörünge aracı verileri Dünya'ya iletir.", 4, "İki aracın her birine tabloya uygun bir iş vermek 1'er puan, işleri doğru sıraya koymak 1 puan, araçların birbirine nasıl yardım ettiğini yazmak 1 puandır. Yüzey aracına yıllarca sürecek iş veren tasarım o aracın puanını alamaz.")]),
dict(tip="karşılaştırıp karar verme", z="kolay", g="P65",
 k="Bir ziraat mühendisine, aynı bölgenin aynı gün çekilmiş iki uydu görüntüsü geldi. Görüntüleri iki farklı gözlem uydusu göndermişti.",
 p=[("**İki görüntüde de seçilebilen iki yeryüzü şeklini yazınız.**", "Irmak ve göl. (Tarlaların renk parçaları da kabul edilir.)", 2, "Irmak ve gölün her biri 1 puandır; ağaç, traktör ya da ekin sırası yazan yanıt, bunlar yalnız L'de göründüğü için o maddeden puan almaz."),
    ("**Hastalanan ekini bulmak için hangi görüntünün kullanılması gerektiğini, görüntülerdeki farkı belirterek açıklayınız.**", "L kullanılmalıdır. Sağ alttaki tarlada bulunan sarı kahverengi leke yalnız L'de görülür; K'de ayrıntılar büyük karelere karıştığı için tarla düz yeşil görünür.", 3, "Yalnız L yazan 1 puan, \"L daha net\" diyen 2 puan alır; hasta lekenin K'de görünmediğini belirten tam puan alır."),
    ("**Bölgedeki bütün göllerin yerini gösteren büyük bir harita için K görüntüsünün yeterli olup olmadığını gerekçesiyle belirtiniz.**", "Yeterlidir; göl K'de de açıkça seçilir. Bu iş için traktör ya da ağaç gibi küçük ayrıntılar gerekmez.", 2, "\"Yeterlidir\" yazıp gerekçe vermeyen 1 puan alır; \"yetersizdir\" yanıtı, gölün K'de göründüğünü fark etmediği için puan almaz.")]),
]
