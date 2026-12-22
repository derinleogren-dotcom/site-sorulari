KOD="FB.6.4.5"; AD="Beyaz ışığın tüm ışık renklerinin bileşiminden oluştuğuna ilişkin bilimsel çıkarım yapabilme"
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../_arac")); from ciz import *
from matplotlib.patches import Ellipse, Polygon, FancyBboxPatch
CIZ, GEM, T, O = {}, {}, [], []
def q(tip, kalip, kurgu, z, k, s, cel, coz, g=None, islev=None, d=None, **a):
    """d verilirse şık sırası sabittir ve d doğru şıkkın sırasıdır; cel yalnız üç çeldiricinin gerekçesidir."""
    c = [None] + cel if d is None else cel[:d] + [None] + cel[d:]
    x = dict(tip=tip, kalip=kalip, kurgu=kurgu, z=z, k=k, s=s, cel=c, coz=coz, **a)
    if d is not None: x.update(sira=True, dogru=s[d])
    if g: x.update(g=g, islev=islev)
    T.append(x)
def o(tip, z, k, p, g=None, islev=None):
    x = dict(tip=tip, z=z, k=k, p=p)
    if g: x.update(g=g, islev=islev)
    O.append(x)
def _sade(ax): ax.spines[["top", "right"]].set_visible(False)
def tabl(bas, sat, w=5.6, pay=None):
    """Hücreleri metin uzunluğuna göre genişleyen veri tablosu."""
    ns = [max(str(c).count("\n") + 1 for c in r) for r in [bas] + sat]; H = sum(.16 + .2 * n for n in ns)
    def f(ax):
        ax.set_xlim(-.005, 1.005); ax.set_ylim(H + .01, -.01); ax.axis("off")
        u = pay or [max(max(len(p) for p in str(r[j]).split("\n")) for r in [bas] + sat) + 3 for j in range(len(bas))]
        u = np.array(u) / sum(u); x = np.r_[0, np.cumsum(u)]; y = 0
        for i, r in enumerate([bas] + sat):
            b = .16 + .2 * ns[i]
            for j, c in enumerate(r):
                ax.add_patch(Rectangle((x[j], y), u[j], b, fc="#dbe8f5" if i == 0 else ("#f4f7fa" if j == 0 else "white"), ec="#5f7387", lw=.9))
                ax.text(x[j] + u[j] / 2, y + b / 2, str(c), ha="center", va="center", fontsize=9.3, weight="bold" if i == 0 or j == 0 else "normal")
            y += b
    return (f, (w, H + .2))
def cub(ad, seri, yl, w=5, h=3, etik=None, ust=None, xl=None, yatay=False, renk=("#7ea6cf", "#f1c27d", "#a9c99a")):
    """seri: liste ya da gruplu sütun için listeler listesi."""
    ss = seri if isinstance(seri[0], (list, tuple)) else [seri]
    def f(ax):
        n = len(ss); b = .74 / n; X = np.arange(len(ad)); M = max(map(max, ss))
        for i, s in enumerate(ss):
            p = X + (i - (n - 1) / 2) * b
            (ax.barh if yatay else ax.bar)(p, s, b * .94, color=renk[i], ec="#333", hatch=("", "//", "..")[i], label=etik[i] if etik else None)
            for a, v in zip(p, s):
                t = f"{v:g}".replace(".", ",")
                if yatay: ax.text(v + M * .015, a, t, va="center", fontsize=9.5)
                else: ax.text(a, v + M * .015, t, ha="center", va="bottom", fontsize=9.5)
        if yatay: ax.set_yticks(X, ad, fontsize=9.5); ax.set_xlabel(yl, fontsize=9.5); ax.invert_yaxis(); ax.set_xlim(0, ust or M * 1.15)
        else: ax.set_xticks(X, ad, fontsize=9.5); ax.set_ylabel(yl, fontsize=9.5); ax.set_ylim(0, ust or M * 1.18)
        if xl: ax.set_xlabel(xl, fontsize=9.5)
        if etik: ax.legend(fontsize=9, frameon=False, ncol=n, loc="lower center", bbox_to_anchor=(.5, 1))
        _sade(ax)
    return (f, (w, h))
def cizg(x, ys, ad, xl, yl, w=5.2, h=3, alt=None, ust=None, dikey=None):
    st = [("-o", "#1f4e79"), ("--s", "#b5651d"), (":^", "#3d7a4b"), ("-.D", "#6a4c93")]
    def f(ax):
        for y, a, (s, c) in zip(ys, ad, st): ax.plot(x, y, s, color=c, label=a, lw=1.8, ms=5)
        if alt is not None: ax.set_ylim(alt, ust)
        ax.set_xticks(x); ax.set_xlabel(xl, fontsize=9.5); ax.set_ylabel(yl, fontsize=9.5); ax.grid(alpha=.35)
        if dikey: ax.axvline(dikey[0], color="#555", ls="--", lw=1); ax.text(dikey[0], ax.get_ylim()[1], dikey[1], fontsize=9, ha="center", va="bottom")
        if len(ad) > 1: ax.legend(fontsize=9)
        _sade(ax)
    return (f, (w, h))
def termo(ad, de, lo, hi, adim, w=5, h=3):
    def f(ax):
        n = len(ad); ax.set_xlim(-.45, n - .45); ax.set_ylim(-.34, 1.1); ax.axis("off")
        for i, (a, v) in enumerate(zip(ad, de)):
            Y = lambda t: .06 + .9 * (t - lo) / (hi - lo)
            ax.add_patch(Rectangle((i - .07, 0), .14, 1.02, fc="white", ec="#444")); ax.add_patch(Rectangle((i - .035, 0), .07, Y(v), fc="#c0392b", ec="none")); ax.add_patch(Ellipse((i, -.04), .24, .15, fc="#c0392b", ec="#444"))
            for t in range(lo, hi + 1):
                b = (t - lo) % adim == 0; ax.plot([i + .09, i + (.18 if b else .13)], [Y(t)] * 2, color="#444", lw=.9)
                if b: ax.text(i + .21, Y(t), f"{t}", fontsize=9, va="center")
            ax.text(i, -.16, a, ha="center", va="top", fontsize=10.5, weight="bold")
        ax.text(-.42, 1.04, "°C", fontsize=9.5)
    return (f, (w, h))
def isin(durum, w=5.6, h=2.4):
    """durum: [(etiket, gelen, yansıyan, geçen)]; her ok eşit miktarda ışıktır."""
    def f(ax):
        n = len(durum); ax.set_xlim(0, 4 * n); ax.set_ylim(-1.2, 2.7); ax.axis("off")
        for i, (e, g, y, _) in enumerate(durum):
            m = 4 * i + 2; ax.add_patch(Rectangle((m - 1.45, -.4), 2.9, .38, fc="#d5d8dc", ec="#444"))
            for j in range(g): ax.annotate("", (m - 1.0 + j * .17, 0), (m - 1.8 + j * .17, 2.0), arrowprops=dict(arrowstyle="-|>", color="#d08700", lw=1.3))
            for j in range(y): ax.annotate("", (m + .9 + j * .17, 2.0), (m + .1 + j * .17, 0), arrowprops=dict(arrowstyle="-|>", color="#1f4e79", lw=1.3, ls="--"))
            ax.text(m, -1.1, e, ha="center", fontsize=10, weight="bold"); ax.text(m - 1.25, 2.25, "gelen", fontsize=9, ha="center"); ax.text(m + 1.2, 2.25, "yansıyan", fontsize=9, ha="center")
    return (f, (w, h))
def kart(baslik, sat, w=5.4, renk="#fffdf2"):
    """Defter sayfası / not kartı."""
    H = .62 + sum(.2 * (s.count("\n") + 1) + .12 for s in sat)
    def f(ax):
        ax.set_xlim(0, w); ax.set_ylim(H, 0); ax.axis("off"); ax.add_patch(Rectangle((.04, .04), w - .08, H - .08, fc=renk, ec="#777")); ax.text(.2, .27, baslik, fontsize=10.3, weight="bold", va="center"); ax.plot([.15, w - .15], [.46, .46], color="#c0392b", lw=1); y = .54
        for s in sat: b = .2 * (s.count("\n") + 1) + .12; ax.text(.2, y + b / 2, s, fontsize=9.4, va="center", linespacing=1.3); y += b
    return (f, (w, H))
def agac(kok, dal, w=5.8, h=3):
    """dal: iki soru ve ikişer çıkış; evet solda, hayır sağda."""
    def f(ax):
        ax.set_xlim(0, 12); ax.set_ylim(0, 6.2); ax.axis("off")
        def kutu(x, y, t, c): ax.text(x, y, t, ha="center", va="center", fontsize=9.3, bbox=dict(boxstyle="round,pad=.35", fc=c, ec="#555"))
        def yol(x, y, t): ax.text(x, y, t, fontsize=9, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=1))
        for x, (s, cik) in zip((3, 9), dal):
            ax.plot([6, x], [5.5, 3.2], color="#555", zorder=0)
            for xx, t in zip((x - 1.6, x + 1.6), cik): ax.plot([x, xx], [3.2, .6], color="#555", zorder=0); kutu(xx, .5, t, "#eaf4e6")
            kutu(x, 3.2, s, "#fff3d6"); yol(x - 1, 1.6, "Evet"); yol(x + 1, 1.6, "Hayır")
        kutu(6, 5.5, kok, "#dbe8f5"); yol(4.3, 4.35, "Evet"); yol(7.7, 4.35, "Hayır")
    return (f, (w, h))
def kutular(adim, w=5.8, h=1.3, oklu=True, renk="#fff3d6"):
    def f(ax):
        n = len(adim); ax.set_xlim(0, n); ax.set_ylim(0, 1); ax.axis("off"); b = .8 if oklu else .92
        for i, a in enumerate(adim):
            ax.add_patch(Rectangle((i + .04, .04), b, .92, fc=renk, ec="#555")); ax.text(i + .04 + b / 2, .5, a, ha="center", va="center", fontsize=9.2)
            if oklu and i < n - 1: ax.annotate("", (i + 1.05, .5), (i + .83, .5), arrowprops=dict(arrowstyle="-|>", lw=1.6, color="#333"))
    return (f, (w, h))
# ---- bu kazanımın çizimleri (renk adları yazıyla verilir; karışım bölgeleri bilerek renksizdir)
R7 = dict(kırmızı="#ef7b74", turuncu="#f9b25e", sarı="#fbe36a", yeşil="#8fcf92", mavi="#82bdf0", lacivert="#8f9bd6", mor="#c79ad3", siyah="#4a4a4a", beyaz="#ffffff")
def diskler(liste, w=5.8, h=2.5, fs=9):
    """liste: [(etiket, [(renk adı, pay), ...])]"""
    def f(ax):
        n = len(liste); ax.set_xlim(0, 2.6 * n); ax.set_ylim(-1.6, 1.25); ax.set_aspect("equal"); ax.axis("off")
        for i, (e, dl) in enumerate(liste):
            m = 2.6 * i + 1.3; t = 90; top = sum(p for _, p in dl)
            for ad, p in dl:
                a = 360 * p / top; ax.add_patch(Wedge((m, 0), 1.2, t - a, t, fc=R7[ad], ec="#333", lw=.9)); o_ = np.radians(t - a / 2); r = .76
                ac = np.degrees(o_); ac = (ac + 90) % 180 - 90; yz = a < 75
                ax.text(m + r * np.cos(o_), r * np.sin(o_), ad, fontsize=fs, ha="center", va="center", rotation=ac if yz else 0, color="white" if ad == "siyah" else "#111"); t -= a
            ax.add_patch(Circle((m, 0), .07, fc="#333")); ax.text(m, -1.5, e, ha="center", fontsize=10.5, weight="bold")
    return (f, (w, h))
def daireler(liste, isaret, xl, yl, w=5, h=3):
    """liste: [(ad, x, y, r, yazı x, yazı y)]; isaret: [(etiket, x, y)]"""
    def f(ax):
        ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off")
        for (ad, x, y, r, tx, ty), ls in zip(liste, ("-", "--", "-.", ":")): ax.add_patch(Circle((x, y), r, fc="#8a8a8a", alpha=.13, ec="none")); ax.add_patch(Circle((x, y), r, fill=False, ec="#333", lw=1.7, ls=ls)); ax.text(tx, ty, ad, fontsize=9.8, ha="center", va="center", weight="bold")
        for e, x, y in isaret: ax.text(x, y, e, fontsize=11, ha="center", va="center", weight="bold", bbox=dict(boxstyle="circle,pad=.2", fc="white", ec="#333"))
    return (f, (w, h))
def pikseller(liste, w=5.8, h=1.9):
    """liste: [(etiket, (kırmızı, yeşil, mavi yanıyor mu))]"""
    def f(ax):
        n = len(liste); ax.set_xlim(0, 4 * n); ax.set_ylim(-.9, 3.2); ax.axis("off")
        for i, (e, du) in enumerate(liste):
            for j, (ad, d) in enumerate(zip(("kırmızı", "yeşil", "mavi"), du)):
                x = 4 * i + .35 + 1.1 * j; ax.add_patch(Rectangle((x, 0), 1.0, 3, fc=R7[ad] if d else "#555", ec="#222")); ax.text(x + .5, 1.5, ad + ("" if d else " (kapalı)"), rotation=90, ha="center", va="center", fontsize=9.3, color="#111" if d else "white")
            ax.text(4 * i + 2, -.55, e, ha="center", fontsize=10.5, weight="bold", va="center")
    return (f, (w, h))
CIZ.update({
 "P01": diskler([("K çarkı", [("kırmızı", 1), ("turuncu", 1)]), ("L çarkı", [(r, 1) for r in list(R7)[:7]]), ("M çarkı", [("siyah", 1), ("mavi", 1)])]),
 "P03": daireler([("kırmızı ışık", 0, .75, 1.15, -2.1, 1.5), ("yeşil ışık", -.68, -.45, 1.15, -2.7, -.9), ("mavi ışık", .68, -.45, 1.15, 2.65, -.9)], [("1", 0, 1.35), ("2", -.88, .28), ("3", 0, -.02), ("4", 1.25, -.85)], (-3.5, 3.5), (-1.7, 2)),
 "P04": tabl(["Deneme", "Kırmızı lamba", "Yeşil lamba", "Mavi lamba"], [["1", "açık", "açık", "kapalı"], ["2", "açık", "kapalı", "açık"], ["3", "kapalı", "açık", "açık"], ["4", "açık", "açık", "açık"], ["5", "kapalı", "kapalı", "açık"]]),
 "P06": pikseller([("K", (1, 1, 1)), ("L", (1, 1, 0)), ("M", (0, 0, 0)), ("N", (0, 0, 1))]),
 "P07": cizg([0, 5, 10, 15, 20, 25], [[0, 2, 5, 8, 9, 9]], ["Yedi renkli çark"], "Çarkın dönme hızı (saniyedeki tur sayısı)", "Beyaza yakınlık puanı", alt=0, ust=10.5),
 "P08": cub(["kırmızı\nturuncu", "kırmızı\nyeşil\nmavi", "gökkuşağının\nyedi rengi", "sarı\nturuncu\nkırmızı\nmor"], [1, 8, 9, 3], "Beyaza yakınlık puanı", w=5.4, h=3.2, ust=10),
})
GEM.update({
 "P02": ("Two panels side by side, each showing the same wooden spinning top seen from above at a slight angle on a plain floor. The round upper face of the top is divided into seven equal wedge-shaped sectors coloured red, orange, yellow, green, light blue, dark blue and violet. Panel 1: the top is spinning, shown by two thin curved motion lines; its upper face looks like one uniform very light, almost white disc with no visible sectors. Panel 2: the top leans on its side at rest, all seven coloured sectors are sharply visible. Same top size in both panels, no hands, no string.", ["1", "2"]),
 "P05": ("A dark room seen from the side at a slight angle. Three identical hand torches are fixed on a shelf at the left, one above another, all aimed at the same spot on a white wall at the right. The top torch has a red body, the middle torch a green body, the bottom torch a blue body. The top and middle torches are switched on and their beams (drawn as pale hatched cones with no colour) meet on one single circle on the wall. The bottom torch is switched off and has no beam. The circle on the wall is filled only with a neutral grey diagonal hatch so its colour is not given away. No people.", ["üst: kırmızı fener", "orta: yeşil fener", "alt: mavi fener"]),
 "P09": ("Three home-made colour wheels lying in a row on a table, seen from directly above. Each is a cardboard disc of the same size with seven equal coloured sectors (red, orange, yellow, green, light blue, dark blue, violet) and a pencil pushed through it as an axle. Disc 1: the pencil goes exactly through the centre. Disc 2: the pencil goes through a point close to the rim, far from the centre. Disc 3: the pencil goes exactly through the centre, but almost half of the disc is covered by a pasted sheet of black paper hiding three sectors. No hands, no motion lines.", ["1. çark", "2. çark", "3. çark"]),
 "P10": ("A two-by-two grid of four small daytime scenes separated by thin lines. Star scene (upper left): a girl waters the garden with a hose, the sun is behind her, and in the fine water spray in front of her a small arc of rainbow colours appears. Triangle scene (upper right): a tree casts a dark shadow on the grass. Circle scene (lower left): a boy holds a hand mirror and a bright white spot of light appears on a wall. Square scene (lower right): a car headlight at dusk lights a white road line. Each scene has its marker symbol in the top left corner.", ["yıldız", "üçgen", "daire", "kare"]),
 "P11": ("Two panels showing the same compact disc held upright on a small stand on a table near a white wall. Panel 1: a white desk lamp shines on the disc, and a broad band of many colours (red, orange, yellow, green, blue, violet) falls on the white wall. Panel 2: in the same arrangement a torch with a red body emits a red beam onto the disc, and on the wall there is only one patch, plain red. Everything else identical, dark room, no people.", ["beyaz ışık: çok renk", "kırmızı ışık: tek renk"]),
})
q("karar_verme", "görselli", "KG8", "kolay", "Bir öğrenci, bilim şenliği için karton çarklar hazırlıyor. Çarklardan birini hızla döndürüp ziyaretçilere beyaza yakın bir görüntü göstermek istiyor.\n\n**Öğrenci hangi çarkı kullanmalıdır?**",
 ["L çarkını, çünkü bütün ışık renklerini içerir.", "K çarkını, çünkü yalnız parlak renkler içerir.", "M çarkını, çünkü siyah bölüm rengi açar.", "Üç çarkı da, çünkü dönen her çark beyaz görünür."],
 ["Parlaklığı yeterli sanır; kırmızı ve turuncu birleşince beyaz elde edilmez.", "Siyah bölümden göze çok az ışık gelir; siyah görüntüyü açmaz, koyulaştırır.", "Beyaz görüntüyü dönmenin tek başına oluşturduğunu sanır; çarktaki renkler belirleyicidir."],
 "Beyaz ışık bütün ışık renklerinin bileşiminden oluşur. Çark hızla dönünce renkler göze birlikte ulaşır gibi algılanır. L çarkında yedi rengin hepsi vardır, bu yüzden beyaza yakın görünür. K'de iki yakın renk, M'de siyah ve mavi vardır.", "P01", "Öğrenci çarklardaki renkleri yalnız görselden okur.")
q("gozlem_yorumlama", "görselli", "KG6", "kolay", "Emir, üst yüzü yedi renge boyanmış tahta topacıyla oynuyor. Topacın iki farklı andaki görüntüsünü çizip arkadaşına gösteriyor.\n\n**Çizimlere göre topaç hangi anda hızla dönmektedir ve bu nasıl anlaşılır?**",
 ["1. çizimde; renkler ayrı ayrı seçilmeyip beyaza yakın görünmektedir.", "2. çizimde; yedi rengin hepsi ayrı ayrı görünmektedir.", "1. çizimde; topacın yüzü yeniden beyaza boyanmıştır.", "2. çizimde; renkler parlak olduğu için hareket fark edilmektedir."],
 ["Renklerin ayrı seçilmesini hız belirtisi sanır; renkler topaç durunca ayrı görünür.", "Topacın boyası değişmemiştir; değişen, renklerin göze ulaşma biçimidir.", "Parlaklık hareketi göstermez; 2. çizimde topaç yan yatmış durmaktadır."],
 "Topaç hızla dönünce göz renkleri tek tek seçemez, hepsini birlikte algılar. Bütün renkler birleşince görüntü beyaza yaklaşır. 1. çizimde yüz beyaza yakın görünür; topaç o anda hızla dönmektedir.", "P02", "Öğrenci topacın iki andaki görünüşünü yalnız görselden karşılaştırır.")
q("model_okuma", "görselli", "KG3", "kolay", "Karanlık odada beyaz bir perdeye aynı parlaklıkta kırmızı, yeşil ve mavi ışık tutuluyor. Öğretmen, ışıkların düştüğü yerleri tahtaya renksiz çizip dört bölgeyi numaralandırıyor.\n\n**Çizimde hangi numaralı bölge beyaz görünür?**",
 ["1", "2", "3", "4"],
 ["Bu bölgeye yalnız kırmızı ışık düşer; bölge kırmızı görünür.", "Bu bölgeye kırmızı ve yeşil ışık düşer, mavi ışık düşmez; bölge sarı görünür.", "Bu bölgeye yalnız mavi ışık düşer; bölge mavi görünür."],
 "Kırmızı, yeşil ve mavi ışık aynı yerde birleşince beyaz görünür. Üç dairenin ortak bölgesi 3 numaralı yerdir. 1 ve 4 numaralı bölgelere tek renk, 2 numaralı bölgeye iki renk düşer.", "P03", "Öğrenci her bölgeye hangi ışıkların düştüğünü çizimden bulur.", d=2)
q("veri_yorumlama", "tablolu", "KG15", "kolay", "Bir sınıf, üç renkli lambayı aynı beyaz perdeye tutuyor. Her denemede lambaların bazılarını açıp bazılarını kapatıyor. Lambaların parlaklığı eşittir.\n\n**Tabloya göre perde hangi denemede beyaz görünmüştür?**",
 ["1", "3", "4", "5"],
 ["Mavi lamba kapalıdır; kırmızı ve yeşil ışık birleşince sarı görünür.", "Kırmızı lamba kapalıdır; yeşil ve mavi ışık birleşince beyaz oluşmaz.", "Yalnız mavi lamba açıktır; perde mavi görünür."],
 "Perdenin beyaz görünmesi için kırmızı, yeşil ve mavi ışığın birlikte düşmesi gerekir. Üç lambanın da açık olduğu tek deneme 4. denemedir. Diğerlerinde en az bir ışık rengi eksiktir.", "P04", "Öğrenci hangi lambaların açık olduğunu tablodan okur.", d=2)
q("tahmin", "görselli", "KG5", "orta", "Bir ışık atölyesinde üç özdeş el feneri duvarın aynı noktasına çevriliyor. Fenerlerin gövde rengi, verdikleri ışığın rengiyle aynıdır. Görevli bazı fenerleri açıyor ve ziyaretçilerden duvardaki rengi tahmin etmelerini istiyor.\n\n**Duvardaki aydınlık bölge hangi renkte görünür?**",
 ["Sarı", "Beyaz", "Kahverengi", "Macenta (pembemsi mor)"],
 ["Üç fenerin de yandığını sanır; oysa mavi fener kapalıdır.", "Işıkların boyalar gibi karıştığını düşünür; ışıklar birleşince koyulaşmaz.", "Kırmızı ile mavinin birleştiğini düşünür; burada kırmızı ile yeşil yanmaktadır."],
 "Yalnız kırmızı ve yeşil fenerler açıktır. Bu iki ana ışık rengi aynı yerde birleşince ara renk olan sarı görünür. Beyaz görünmesi için kapalı olan mavi fenerin de yanması gerekirdi.", "P05", "Öğrenci hangi fenerlerin yandığını yalnız görselden görür.")
q("eslestirme", "görselli", "KG7", "orta", "Bir telefon ekranındaki her nokta; kırmızı, yeşil ve mavi üç küçük ışıktan oluşur. Bu ışıkların hepsi, bazıları ya da hiçbiri yanabilir. Bir teknisyen ekranın dört noktasını büyüteçle inceliyor.\n\n**Çizime göre bu noktalar uzaktan hangi renkte görünür?**",
 ["K: beyaz — L: sarı — M: siyah — N: mavi", "K: siyah — L: sarı — M: beyaz — N: mavi", "K: beyaz — L: turuncu — M: siyah — N: beyaz", "K: beyaz — L: mavi — M: siyah — N: sarı"],
 ["Üç ışık birden yanınca siyah oluştuğunu sanır; bu, boyaların karışımına benzer.", "N'de yalnız mavi ışığın yandığını atlar; tek renk beyaz görünmez.", "L ile N'yi karıştırır; mavi ışık L'de kapalı, N'de açıktır."],
 "K'de üç ışık da yanar ve nokta beyaz görünür. L'de kırmızı ile yeşil yanar, birleşince sarı görünür. M'de hiçbiri yanmadığı için nokta siyahtır. N'de yalnız mavi ışık yanar, nokta mavi görünür.", "P06", "Öğrenci her noktada hangi ışıkların yandığını görselden okur.")
q("tanim_uygulama", "bağlam", "KG12", "kolay", "Bir çocuk dergisi, \"Beyaz ışık neye benzer?\" yarışması düzenliyor. Kazanan benzetme, beyaz ışığın yapısını en doğru anlatan olacaktır.\n\n**Hangi benzetme yarışmayı kazanmalıdır?**",
 ["Farklı seslerin birlikte duyulduğu bir koro", "İçine hiçbir şey konmamış boş bir kutu", "Tek bir notayı çalan küçük bir düdük", "Sesi tamamen kapatılmış bir radyo"],
 ["Beyaz ışığın renk içermediğini düşünür; oysa bütün renkleri içerir.", "Beyaz ışığı tek renkli sanır; tek nota tek renge benzer.", "Sessizlik karanlığa benzer; beyaz ışık ışıksızlık değildir."],
 "Beyaz ışık, bütün ışık renklerinin bileşiminden oluşur. Koroda da farklı sesler birlikte tek bir müzik oluşturur. Boş kutu ve kapalı radyo içinde hiçbir şey olmayan durumları, tek nota ise tek bir rengi anlatır.")
q("grafik_okuma", "grafikli", "KG3", "orta", "Bir grup, yedi renkli çarkı farklı hızlarda döndürüyor. İzleyiciler görüntünün beyaza ne kadar yakın olduğuna 0 ile 10 arasında puan veriyor.\n\n**Grafikten hangi sonuç çıkarılabilir?**",
 ["Hız 20 tura kadar arttıkça görüntü beyaza yaklaşmış, sonra değişmemiştir.", "Hız her arttığında puan aynı miktarda artmış, artış hiç durmamıştır.", "Çark dururken de görüntü beyaza yakın bulunmuş, hız etkisiz kalmıştır.", "Hız 15 turu geçince renkler yeniden ayrı ayrı görünmeye başlamıştır."],
 ["Puan 5 turdan 10 tura 3 artar, 15 turdan 20 tura yalnız 1 artar; sonra değişmez.", "Çark dururken puan 0'dır; hız arttıkça puan yükselmiştir.", "15 turdan sonra puan düşmez; 9'a çıkar ve orada kalır."],
 "Çark dururken puan 0'dır, renkler ayrı görünür. Hız 5, 10, 15 ve 20 tura çıktıkça puan 2, 5, 8 ve 9 olur. 25 turda da puan 9'dur. Yani 20 turdan sonra hızın artması görüntüyü değiştirmemiştir.", "P07", "Öğrenci hıza karşılık gelen puanları grafikten okur.")
q("genelleme_sinama", "grafikli", "KG10", "zor", "Kaan, \"Bir çarkta renk sayısı ne kadar fazlaysa görüntü beyaza o kadar yakındır.\" diyor. Öğretmeni, aynı hızda dönen dört çarkın puanlarını sütun grafiğiyle gösteriyor.\n\n**Kaan'ın sözünü çürüten karşılaştırma hangisidir?**",
 ["Üç renkli çark 8 puan alırken dört renkli çarkın 3 puan alması", "Yedi renkli çark 9 puan alırken üç renkli çarkın 8 puan alması", "Yedi renkli çark 9 puan alırken iki renkli çarkın 1 puan alması", "Dört renkli çark 3 puan alırken iki renkli çarkın 1 puan alması"],
 ["Renk sayısı çok olan çark yüksek puan almıştır; söze uyar.", "Yedi renk iki renkten çoktur ve puanı yüksektir; söze uyar.", "Dört renk iki renkten çoktur ve puanı yüksektir; söze uyar."],
 "Söze göre renk sayısı artınca puan da artmalıdır. Kırmızı, yeşil ve maviden oluşan üç renkli çark 8 puan, dört renkli çark ise 3 puan almıştır. Az renkli çarkın yüksek puan alması sözü çürütür. Önemli olan ana ışık renklerinin bulunmasıdır.", "P08", "Öğrenci çarkların renklerini ve puanlarını grafikten karşılaştırır.")
q("hata_bulma", "görselli", "KG4", "orta", "Üç grup, karton çarklarına birer kalem geçirip hızla döndürüyor. Yalnız bir grubun çarkı düzgün dönüyor ve beyaza yakın görünüyor.\n\n**Diğer iki çarkta neyin düzeltilmesi gerekir?**",
 ["2'de kalem çarkın merkezine geçirilmeli, 3'te siyah kâğıt kaldırılmalıdır.", "1'de kalem çarkın kenarına geçirilmeli, 3'te siyah kâğıt kaldırılmalıdır.", "2'de çarkın renkleri azaltılmalı, 3'te siyah kâğıt büyütülmelidir.", "1'de renkler yeniden boyanmalı, 2'de çarkın boyu küçültülmelidir."],
 ["1. çarkta kalem zaten merkezdedir; kenara geçirilirse çark sallanır.", "Renk azaltmak ve siyah alanı büyütmek görüntüyü beyazdan uzaklaştırır.", "1. çarkta sorun yoktur; 2. çarkta sorun boy değil, kalemin yeridir."],
 "1. çark doğru hazırlanmıştır. 2. çarkta kalem kenara yakın geçirildiği için çark sallanır, renkler düzgün birleşmez. 3. çarkta siyah kâğıt üç rengi kapatır; göze bütün renkler ulaşmaz. Kalem merkeze alınmalı, siyah kâğıt kaldırılmalıdır.", "P09", "Öğrenci kalemin yerini ve kapatılan bölümü görselden fark eder.")
q("siniflandirma", "görselli", "KG18", "kolay", "Zümra, güneş ışığının farklı renklerden oluştuğunu gösteren bir fotoğraf arıyor. Defterinde ışıkla ilgili dört çizim vardır.\n\n**Zümra'nın aradığı kanıt hangi işaretli çizimdedir?**",
 ["Yıldız", "Üçgen", "Daire", "Kare"],
 ["Gölge, ışığın önünün kesildiğini gösterir; ışığın renkleri hakkında bilgi vermez.", "Aynadan yansıyan leke yine beyazdır; ışık renklere ayrılmamıştır.", "Far yolu aydınlatır; ışık yine beyazdır, renkler görünmez."],
 "Yıldızlı çizimde güneş ışığı su damlacıklarından geçince farklı renkler görünmektedir. Bu renkler suyun rengi değildir, güneş ışığından gelir. Diğer çizimlerde ışığın renkleri ayrı ayrı görünmez.", "P10", "Öğrenci renklerin göründüğü olayı dört çizim arasından bulur.")
q("deney_yorumlama", "uzun şıklı", "KG3", "orta", "Asel, bir CD'ye önce beyaz, sonra kırmızı ışık tutuyor. İki durumda da duvara düşen görüntüyü inceliyor. CD'nin ve lambaların yeri aynıdır.\n\n**Asel'in gözlemi hangi sonucu destekler?**",
 ["Renkler CD'den değil beyaz ışıktan gelir; çünkü kırmızı ışıkta başka renk çıkmaz.", "Renkler CD'nin boyasından gelir; çünkü iki ışıkta da aynı renkler görünür.", "Kırmızı ışık bütün renklerden oluşur; çünkü duvarda yalnız kırmızı görünür.", "Beyaz ışık tek renklidir; çünkü CD ona gelen her ışığa renk ekler."],
 ["İki ışıkta görüntü aynı değildir; CD boyalı olsaydı kırmızı ışıkta da izler görülürdü.", "Bütün renklerden oluşsaydı duvarda birden çok renk görünürdü.", "CD renk ekleseydi kırmızı ışıkta da başka renkler çıkardı."],
 "Beyaz ışıkta duvarda birçok renk, kırmızı ışıkta yalnız kırmızı görünür. CD aynı olduğuna göre fark gelen ışıktan kaynaklanır. Beyaz ışık bu renklerin hepsini içerir, kırmızı ışık içermez.", "P11", "Öğrenci iki ışıkta duvarda oluşan renkleri görselden karşılaştırır.")
def _serit(ax):
    ax.set_xlim(0, 12.6); ax.set_ylim(0, 4.6); ax.axis("off")
    for x0, x1, y, ad in ((1.6, 7.6, 3.6, "1. lamba"), (3.6, 9.6, 2.6, "2. lamba"), (5.6, 11.6, 1.6, "3. lamba")): ax.add_patch(Rectangle((x0, y - .3), x1 - x0, .6, fc="#e6e9ec", ec="#333")); ax.text((x0 + x1) / 2, y, ad + "nın aydınlattığı bölüm", ha="center", va="center", fontsize=9.2)
    ax.plot([1, 12.2], [.9, .9], color="#333", lw=3); ax.text(.2, .9, "perde", fontsize=9.2, va="center", ha="center")
    for x in (1.6, 3.6, 5.6, 7.6, 9.6, 11.6): ax.plot([x, x], [.9, 4.1], ls=":", color="#777", lw=1, zorder=0)
    for e, x in zip("KLMNP", (2.6, 4.6, 6.6, 8.6, 10.6)): ax.text(x, .35, e, fontsize=10.5, ha="center", va="center", weight="bold")
def _zaman(ax):
    for y, ad, ar, h in ((2, "kırmızı", ((0, 6),), "//"), (1, "yeşil", ((2, 6),), ".."), (0, "mavi", ((4, 5),), "xx")): ax.broken_barh(ar, (y - .3, .6), fc="#dfe5ea", ec="#333", hatch=h)
    ax.set_yticks([2, 1, 0], ["kırmızı\nlamba", "yeşil\nlamba", "mavi\nlamba"], fontsize=9.5); ax.set_xticks(range(0, 11)); ax.set_xlabel("Süre (saniye)", fontsize=9.5); ax.grid(axis="x", alpha=.5); ax.set_xlim(0, 10); ax.set_ylim(-.6, 2.6); _sade(ax)
def _bagla(ax):
    ax.set_xlim(0, 10); ax.set_ylim(0, 4.4); ax.axis("off")
    for i, (a, b) in enumerate((("1. kırmızı + yeşil", "a. macenta"), ("2. kırmızı + mavi", "b. beyaz"), ("3. yeşil + mavi", "c. sarı"), ("4. kırmızı + yeşil + mavi", "d. camgöbeği (turkuaz)"))):
        y = 3.85 - i * 1.05
        for x, t, c in ((.2, a, "#eef4fa"), (5.9, b, "#fdf4e3")): ax.add_patch(Rectangle((x, y - .36), 3.9, .72, fc=c, ec="#555")); ax.text(x + .2, y, t, fontsize=9.5, va="center")
CIZ.update({
 "P13": daireler([("1. ışık: kırmızı", -1.7, 0, 1.2, -2.3, 1.5), ("2. ışık: mavi", -.3, 0, 1.2, .1, 1.5), ("3. ışık: yeşil", 2.7, 0, 1.2, 2.7, 1.5)], [("K", -2.3, 0), ("L", -1.0, 0), ("M", 2.7, 0)], (-3.7, 4.2), (-1.35, 1.8), w=5, h=2.1),
 "P14": (_serit, (5.9, 2.4)),
 "P15": kart("Efe'nin defterinden", ["1. Beyaz ışık, ışık renklerinin bileşiminden oluşur.", "2. Işığın ana renkleri kırmızı, yeşil ve mavidir.", "3. Kırmızı ışık ile yeşil ışık birleşince mavi görünür.", "4. Üç ana ışık rengi birleşince beyaz görünür."], w=5.2),
 "P16": tabl(["Deneme", "Çarktaki renkler", "Çarkın çapı", "Dönme hızı"], [["1", "yedi renk", "12 cm", "5 tur/saniye"], ["2", "yedi renk", "12 cm", "15 tur/saniye"], ["3", "yedi renk", "12 cm", "25 tur/saniye"]]),
 "P17": diskler([("K", [(r, 1) for r in ("kırmızı", "turuncu", "sarı", "yeşil", "mavi", "lacivert")]), ("L", [("kırmızı", 7)] + [(r, 1) for r in ("turuncu", "sarı", "yeşil", "mavi", "lacivert", "mor")]), ("M", [(r, 1) for r in ("mavi", "kırmızı", "mor", "sarı", "lacivert", "turuncu", "yeşil")])], w=5.9, h=2.55, fs=9),
 "P20": tabl(["Karıştırılanlar", "Boyalarla yapılan\ndeneme", "Işıklarla yapılan\ndeneme"], [["kırmızı + yeşil", "koyu kahverengi", "sarı"], ["kırmızı + mavi", "koyu mor", "macenta (pembemsi mor)"], ["kırmızı + yeşil + mavi", "siyaha yakın", "beyaz"]], w=5.9),
 "P21": agac("Perdeye birden çok\nışık mı düşüyor?", (("Kırmızı, yeşil ve\nmavi birlikte mi?", ("1", "2")), ("Perde kırmızı\ngörünüyor mu?", ("3", "4")))),
 "P23": (_zaman, (5.6, 2.6)),
 "P25": cub(["K", "L", "M", "N"], [[100, 100, 0, 100], [100, 100, 100, 0], [100, 0, 100, 0]], "Işığın parlaklığı (%)", etik=["Kırmızı", "Yeşil", "Mavi"], w=5.8, h=3, ust=120, renk=("#ef7b74", "#8fcf92", "#82bdf0")),
 "P26": (_bagla, (5.4, 2.4)),
 "P28": cub(["1. grup", "2. grup", "3. grup", "4. grup", "5. grup"], [9, 4, 8, 7, 2], "Beyaza yakınlık puanı", w=5.4, h=2.6, yatay=True, ust=10),
 "P30": tabl(["Çark", "Renkli bölümler", "Dönme hızı", "Görünen renk"], [["1", "kırmızı, yeşil, mavi", "20 tur/saniye", "beyaza yakın"], ["2", "kırmızı, mavi", "20 tur/saniye", "macenta"], ["3", "kırmızı, mavi", "10 tur/saniye", "macenta"], ["4", "kırmızı, yeşil, mavi", "2 tur/saniye", "renkler ayrı ayrı"]], w=5.9),
})
GEM.update({
 "P12": ("One horizontal thick rope drawn close-up on a white background. The left third of the rope is tightly twisted and drawn as a single plain white rope. From the middle toward the right the rope is unravelled into seven separate thin threads that fan out, each thread one flat colour from top to bottom: red, orange, yellow, green, light blue, dark blue, violet. At the point where the rope opens, two hands gently pull the threads apart. Exactly seven threads.", []),
 "P18": ("A close-up of a tablet computer lying on a school desk, its screen showing an empty plain white page. A round magnifying glass with a handle is held over one part of the white screen. Inside the lens an enlarged piece of the same white area is seen: a tidy grid of small upright rectangles repeating in groups of three, one red, one green, one blue, all three lit equally bright. Outside the lens the screen is plain white. One child's hand holds the magnifier. No icons on the screen.", ["mercekte: kırmızı, yeşil ve mavi ışıklar"]),
 "P19": ("One wide optical bench scene in a dark room, straight side view, objects in a row from left to right. At the left a white torch sends one narrow white beam to the right into a small glass prism standing on a stand. Behind the prism the light spreads as a fan of seven coloured beams (red, orange, yellow, green, blue, dark blue, violet). This fan enters a large convex glass lens, and behind the lens the coloured beams come together and meet at one single point on a white screen at the far right, where a small plain white spot is seen. Exactly one prism, one lens, one screen.", ["beyaz ışık", "üçgen cam", "mercek", "beyaz leke"]),
 "P22": ("Four separate step pictures for making a colour wheel, in mixed order, arranged in one row, each with a marker symbol above it. Circle picture: two hands spin a finished disc on a pencil like a top, curved motion lines, the disc looks nearly white. Star picture: a child's hands cut a plain white circle out of cardboard with scissors. Square picture: a hand pushes a pencil through the centre of the disc that already has seven coloured sectors. Triangle picture: a hand colours the seven equal sectors of the round card with felt pens, four sectors already coloured and three still white.", ["daire", "yıldız", "kare", "üçgen"]),
 "P24": ("A window sill scene shown in two panels. In both panels an identical clear glass full of water stands on the sill above a sheet of white paper on the floor. Panel 1: bright sun outside, a sunbeam passes through the glass of water, and a small strip of rainbow colours lies on the paper. Panel 2: heavy dark curtains are fully closed, the room is dim, there is no sunbeam and the paper is plain without any colours. Same glass, same water level, same paper position. No people.", ["perde açık", "perde kapalı"]),
 "P27": ("Three panels side by side showing one and the same hand-held cardboard colour wheel on a string, front view, at three moments. Panel 1: the wheel is at rest, seven coloured sectors clearly visible. Panel 2: the wheel spins fast, curved motion lines around it, the disc looks like a uniform nearly white disc. Panel 3: the wheel is at rest again, and exactly the same seven coloured sectors with the same colours and sharp borders are visible, not smeared or mixed. Two hands hold the string ends in each panel.", ["önce", "dönerken", "sonra"]),
 "P29": ("Three panels, each showing a small dark puppet stage from the front with three spotlights hanging from the ceiling bar: the left lamp housing is red, the middle one green, the right one blue. All lamps are on and their beams are drawn with thin outlines only. Panel 1: the three beams point straight down and light three separate circles next to each other on the floor. Panel 2: all three beams are aimed at one common circle in the centre of the floor. Panel 3: the red and green beams meet on one circle at the left, the blue beam lights a separate circle at the right. All circles on the floor are filled with the same neutral light grey, no colours shown. No puppets, no people.", ["1", "2", "3"]),
 "P31": ("A quiet street at night, front view, with four light sources clearly separated from left to right, each with a marker symbol floating above it. Star: a tall street lamp giving plain white light, white light cone. Triangle: a traffic light with only its red lamp on. Circle: a pharmacy-style cross sign glowing plain green. Square: a parked ambulance with only its blue roof light on. Each source has a pale halo in its own colour. No writing on any sign, no people, no moon.", ["★ beyaz", "▲ kırmızı", "● yeşil", "■ mavi"]),
 "P32": ("Two panels showing the same playground merry-go-round seen from directly above, its round floor divided into six equal sectors painted in the repeating order red, green, blue, red, green, blue. Panel 1: standing still, all sectors sharp, one child stands beside it. Panel 2: turning very fast, circular motion lines, its floor looks like one uniform nearly white disc with no visible sector lines, the child stands beside it at a safe distance. No child rides on it.", ["kırmızı–yeşil–mavi", "dönerken"]),
})
q("model_benzetme", "görselli", "KG12", "orta", "Öğretmen, beyaz ışığın yapısını anlatmak için derse bir ip getiriyor. İpin bir ucunu sınıfın önünde yavaşça açıyor ve öğrencilerden modeli yorumlamalarını istiyor.\n\n**Modelin açılmamış ve açılmış bölümleri neyi temsil eder?**",
 ["Açılmamış bölüm beyaz ışığı, iplikler onu oluşturan renkleri temsil eder.", "Açılmamış bölüm renksiz havayı, iplikler ışık yapan lambaları temsil eder.", "Açılmamış bölüm tek renkli ışığı, iplikler ona sonradan katılan renkleri temsil eder.", "Açılmamış bölüm siyah cismi, iplikler onun soğurduğu renkleri temsil eder."],
 ["İplikler ipin kendi parçalarıdır; ipin dışındaki bir kaynağı göstermez.", "İplikler sonradan eklenmemiştir, ip açılınca ortaya çıkmıştır; beyaz ışık tek renkli değildir.", "Model bir cismi değil, bir araya gelmiş renkleri anlatır; ip beyaz görünmektedir."],
 "Bükülü ip tek parça ve beyaz görünür, açılınca yedi renkli iplik ortaya çıkar. Beyaz ışık da tek renk gibi görünür ama bütün ışık renklerinin bileşimidir. İplikler bu renkleri, bükülü bölüm beyaz ışığı temsil eder.", "P12", "Öğrenci ipin açılınca kaç renge ayrıldığını görselden görür.")
q("oncul_degerlendirme", "öncüllü", "KG2", "kolay", "Mercan, fen günlüğüne beyaz ışıkla ilgili üç cümle yazıyor. Yazdıklarını gökkuşağında ve renk çarkında gördükleriyle karşılaştırıyor.\n\nI. Beyaz ışık farklı ışık renklerini içerir.\nII. Beyaz ışığı oluşturan renkler birbirinden ayrılabilir.\nIII. Beyaz ışık yalnız sarı ve mavi ışıktan oluşur.\n\n**Mercan'ın cümlelerinden hangileri doğrudur?**",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Gökkuşağında renklerin ayrı ayrı göründüğünü göz önüne almaz; II de doğrudur.", "Gökkuşağında yalnız sarı ve mavi değil, başka renkler de görülür; III yanlıştır.", "Beyaz ışığı iki renge indirger; oysa bütün ışık renklerini içerir."],
 "I doğrudur: renkli çark dönünce renkler birleşip beyaza yakın görünür. II doğrudur: gökkuşağında güneş ışığının renkleri ayrılmış olarak görülür. III yanlıştır: beyaz ışık bütün ışık renklerinin bileşiminden oluşur.", d=1)
q("oncul_degerlendirme", "öncüllü", "KG15", "orta", "Bir ışık gösterisinin provasında üç renkli ışık karanlık duvara düşürülüyor. Teknisyen, dairelerin yerini renksiz çizip üç nokta işaretliyor.\n\nI. K noktası kırmızı görünür.\nII. L noktası beyaz görünür.\nIII. M noktası yeşil görünür.\n\n**Çizime göre bu ifadelerden hangileri doğrudur?**",
 ["Yalnız I", "I ve II", "I ve III", "I, II ve III"],
 ["M noktasına yalnız yeşil ışık düştüğünü gözden kaçırır.", "L'ye kırmızı ve mavi düşer ama yeşil düşmez; bu yüzden beyaz görünmez.", "İki ışığın birleşmesini beyaz için yeterli sanır; L'de yeşil ışık eksiktir."],
 "K'ye yalnız kırmızı ışık düşer, kırmızı görünür. L'ye kırmızı ve mavi ışık düşer; bu iki renk birleşince ara renk olan macenta görünür, beyaz görünmez. M'ye yalnız yeşil ışık düşer, yeşil görünür. Doğru olanlar I ve III'tür.", "P13", "Öğrenci K, L ve M noktalarına düşen ışıkları çizimden bulur.", d=2)
q("cikarim", "görselli", "KG6", "zor", "Kırmızı, yeşil ve mavi ışık veren üç lamba bir perdenin farklı bölümlerini aydınlatıyor. Lambaların hangisinin hangi renk olduğu bilinmiyor. Perdede K kırmızı, L sarı, M beyaz görünüyor.\n\n**Çizime göre 1, 2 ve 3. lambaların renkleri sırasıyla hangisidir?**",
 ["Kırmızı, yeşil, mavi", "Kırmızı, mavi, yeşil", "Yeşil, kırmızı, mavi", "Mavi, yeşil, kırmızı"],
 ["2. lamba mavi olsaydı L noktasında sarı değil macenta görünürdü.", "1. lamba yeşil olsaydı K noktası yeşil görünürdü.", "1. lamba mavi olsaydı K noktası mavi görünürdü."],
 "K'yi yalnız 1. lamba aydınlatır ve K kırmızıdır; 1. lamba kırmızıdır. L'ye 1 ve 2. lambaların ışığı düşer. Kırmızı ile birleşince sarı veren ışık yeşildir; 2. lamba yeşildir. M'de üç ışık birleşip beyaz oluşturur; 3. lamba mavidir.", "P14", "Öğrenci her noktayı hangi lambaların aydınlattığını çizimden bulur.")
q("hata_bulma", "görselli", "KG4", "kolay", "Efe, ışığın renkleri konusunu çalışırken defterine dört cümle yazıyor. Ablası cümleleri okuyunca birinin yanlış olduğunu söylüyor.\n\n**Efe'nin hangi cümlesi yanlıştır ve doğrusu nedir?**",
 ["3. cümle; kırmızı ışık ile yeşil ışık birleşince sarı görünür.", "1. cümle; beyaz ışık yalnız bir ışık renginden oluşur.", "2. cümle; ışığın ana renkleri sarı, mor ve turuncudur.", "4. cümle; üç ana ışık rengi birleşince siyah görünür."],
 ["1. cümle doğrudur; beyaz ışık tek renkten değil, renklerin bileşiminden oluşur.", "2. cümle doğrudur; ışığın ana renkleri kırmızı, yeşil ve mavidir.", "4. cümle doğrudur; siyaha yakın görüntü ışıklarda değil boyalarda oluşur."],
 "Efe'nin 1, 2 ve 4. cümleleri doğrudur. 3. cümlede kırmızı ile yeşil ışığın birleşince mavi göründüğü yazılmıştır. Mavi bir ana renktir, başka ışıkların birleşmesiyle oluşmaz. Kırmızı ile yeşil ışık birleşince sarı görünür.", "P15", "Öğrenci dört cümleyi yalnız defter sayfasından okur.")
q("arastirma_sorusu", "tablolu", "KG11", "orta", "Beren, Newton çarkıyla üç deneme yapıyor ve denemelerin koşullarını tabloya yazıyor. Arkadaşı tabloya bakınca Beren'in hangi soruyu araştırdığını anlıyor.\n\n**Beren'in araştırma sorusu hangisidir?**",
 ["Dönme hızı, çarkın beyaza yakın görünmesini etkiler mi?", "Çarkın çapı, çarkın beyaza yakın görünmesini etkiler mi?", "Renk sayısı, çarkın beyaza yakın görünmesini etkiler mi?", "Dönme hızı, çarktaki renklerin sayısını etkiler mi?"],
 ["Çap üç denemede de 12 cm'dir; değiştirilmeyen bir özelliğin etkisi araştırılamaz.", "Üç denemede de yedi renk vardır; renk sayısı değiştirilmemiştir.", "Renk sayısı deneyin sonucu değildir; çark hazırlanırken belirlenmiştir."],
 "Tabloda çarkın renkleri ve çapı üç denemede de aynıdır. Değişen tek koşul dönme hızıdır: 5, 15 ve 25 tur. Bu yüzden Beren, hızın görüntüye etkisini araştırmaktadır.", "P16", "Öğrenci hangi koşulun değiştirildiğini tablodan bulur.")
q("karsilastirma", "görselli", "KG8", "orta", "Atölyedeki üç çark aynı büyüklükte ve aynı hızda dönecektir. Beyaza en yakın görüntü için gökkuşağının yedi rengi de bulunmalı ve renkler eşit yer kaplamalıdır.\n\n**Çarkların uygunluğu için hangisi doğrudur?**",
 ["Yalnız M uygundur; K'de bir renk eksik, L'de kırmızı çok geniştir.", "Yalnız L uygundur; K'de bir renk eksik, M'de renklerin sırası karışıktır.", "K ve M uygundur; ikisinde de bölümler eşittir, yalnız L uygun değildir.", "L ve M uygundur; ikisinde de yedi renk vardır, yalnız K uygun değildir."],
 ["Renklerin sırasını koşul sanır; istenen, renklerin bulunması ve eşit yer kaplamasıdır.", "K'nin bölümleri eşittir ama mor renk yoktur; altı renk bulunur.", "L'de yedi renk vardır ama kırmızı çarkın yarısını kaplar; görüntü kırmızıya kayar."],
 "K'de altı renk vardır, mor eksiktir. L'de yedi renk vardır ama kırmızı bölüm çok geniştir. M'de yedi renk de vardır ve bölümler eşittir. Renklerin sırası görüntüyü değiştirmez; bu yüzden yalnız M uygundur.", "P17", "Öğrenci çarkların renklerini ve bölümlerin büyüklüğünü görselden okur.")
q("gozlem_yorumlama", "görselli", "KG3", "kolay", "Derin, tabletinin boş beyaz sayfasına büyüteçle bakıyor. Gördüğü şey onu şaşırtıyor, çünkü çıplak gözle bakınca sayfa bembeyazdır.\n\n**Derin'in gözleminden hangi sonuç çıkar?**",
 ["Beyaz görüntü, çok küçük renkli ışıkların birlikte algılanmasıyla oluşur.", "Beyaz görüntü, ekrandaki ışıkların tümü kapatıldığında oluşur.", "Büyüteç, beyaz ışığın içine kırmızı, yeşil ve mavi renk katar.", "Beyaz sayfa, ekrana sürülmüş beyaz boyanın görünmesidir."],
 ["Işıklar kapalı olsaydı ekran siyah görünürdü; mercekte üç ışık da yanmaktadır.", "Büyüteç renk üretmez, yalnız var olan küçük noktaları büyük gösterir.", "Mercekte beyaz boya değil, yan yana yanan üç renkli ışık görülmektedir."],
 "Büyütecin içinde kırmızı, yeşil ve mavi küçük ışıklar birlikte yanmaktadır. Bu ışıklar çok küçük ve yakın olduğu için göz onları ayırmaz. Üç ana ışık rengi birlikte algılanınca sayfa beyaz görünür.", "P18", "Öğrenci beyaz bölgenin büyütülmüş hâlini yalnız görselden görür.")
q("gorus_degerlendirme", "görselli", "KG18", "zor", "Bir bilim merkezinde beyaz ışık demeti üçgen cam parçasından geçirilip renklerine ayrılıyor. Ayrılan ışıklar daha sonra büyük bir mercekle toplanıyor. Ziyaretçiler deneyi izleyip yorum yapıyor.\nOğuz: \"Üçgen cam ışığa renk katıyor.\"\nFeride: \"Renkler beyaz ışığın içinde zaten vardı.\"\nSarp: \"Mercek renkleri yok ediyor.\"\n\n**Perdede oluşan görüntü hangi yorumu destekler?**",
 ["Yalnız Feride'nin", "Yalnız Oğuz'un", "Oğuz ve Sarp'ın", "Feride ve Sarp'ın"],
 ["Renkler sonradan katılsaydı bir araya gelince ilk beyaz ışık yeniden elde edilmezdi.", "Renkler ne camdan gelmiş ne de mercekte yok olmuştur; birleşip beyaz görünmüştür.", "Mercek renkleri yok etmez; hepsini aynı noktada birleştirir."],
 "Üçgen camdan çıkan renkler mercekle aynı noktada buluşunca perdede yeniden beyaz leke oluşmuştur. Renkli ışıklar birleşince beyaz ışık elde edildiğine göre renkler zaten beyaz ışığın içindedir. Bu sonuç yalnız Feride'nin yorumuna uyar.", "P19", "Öğrenci birleşen renklerin perdede beyaz leke yaptığını görselden görür.")
q("karsilastirma", "tablolu", "KG10", "orta", "Resim dersinde bütün boyaları karıştıran Ada, \"Renkler birleşince hep koyulaşır.\" diyor. Fen öğretmeni aynı renklerle hem boya hem ışık denemesi yaptırıyor ve sonuçları tabloya yazdırıyor.\n\n**Ada'nın sözü için hangi değerlendirme doğrudur?**",
 ["Boyalarda doğrudur, ışıklarda doğru değildir.", "Işıklarda doğrudur, boyalarda doğru değildir.", "Hem boyalarda hem ışıklarda doğrudur.", "Ne boyalarda ne ışıklarda doğrudur."],
 ["Sütunları karıştırır; ışıklarla yapılan denemede sonuç koyulaşmamış, beyaz olmuştur.", "Üç ışık birleşince beyaz görünmüştür; ışıklarda koyulaşma yoktur.", "Üç boya karışınca siyaha yakın bir renk oluşmuştur; boyalarda koyulaşma vardır."],
 "Boya karışımlarında sonuçlar koyu kahverengi, koyu mor ve siyaha yakındır. Işıklarda ise sarı, macenta ve beyaz elde edilmiştir. Üç ışık birleşince en açık renk olan beyaz görünür. Ada'nın sözü yalnız boyalar için geçerlidir.", "P20", "Öğrenci boya ve ışık denemelerinin sonuçlarını tablodan karşılaştırır.")
q("dallanmis_agac", "görselli", "KG15", "orta", "Bir öğrenci karanlık odada perdeye yalnız yeşil ve mavi ışığı aynı yere düşürüyor. Gözlemini şemadaki sorularla sınıflandırıyor.\n\n**Bu gözlem ağaç şemasında hangi numaralı çıkışa ulaşır?**",
 ["1", "2", "3", "4"],
 ["Üç ana rengin birlikte olduğunu kabul eder; oysa kırmızı ışık yoktur.", "Perdeye tek ışık düştüğünü sanır; oysa iki ışık birlikte düşmektedir.", "Tek ışık düşen yola gider; yeşil ve mavi iki ayrı ışıktır."],
 "Perdeye iki ışık düştüğü için ilk soruda \"Evet\" yoluna gidilir. Kırmızı, yeşil ve mavi birlikte değildir; kırmızı eksiktir. Bu yüzden ikinci soruda \"Hayır\" yolu izlenir ve 2. çıkışa varılır.", "P21", "Öğrenci soruları ve çıkış numaralarını yalnız şemadan okur.", d=1)
q("surec_siralama", "görselli", "KG17", "kolay", "Kerem, evde renk çarkı yapıyor ve her adımın fotoğrafını çekiyor. Fotoğrafları albüme koyarken sıraları karışıyor.\n\n**Çarkın yapılış sırası hangi seçenekte doğru verilmiştir?**",
 ["Yıldız, üçgen, kare, daire", "Yıldız, kare, üçgen, daire", "Üçgen, yıldız, daire, kare", "Kare, yıldız, üçgen, daire"],
 ["Karede çark yedi renge boyanmış durumdadır; boyama daha önce yapılmıştır.", "Karton kesilmeden bölümleri boyanmış daire olmaz; kalem takılmadan da döndürülemez.", "Kalem, kesilmiş ve boyanmış çarkın ortasından geçirilir; ilk adım olamaz."],
 "Önce karton daire biçiminde kesilir (yıldız). Sonra bölümler yedi renge boyanır (üçgen). Boyanan çarkın ortasından kalem geçirilir (kare). Son olarak çark hızla döndürülür ve beyaza yakın görünür (daire).", "P22", "Öğrenci her işaretin hangi adıma ait olduğunu görselden bulur.")
q("grafik_okuma", "grafikli", "KG13", "zor", "Bir gösteride beyaz perdenin aynı yerine kırmızı, yeşil ve mavi ışık veren üç lamba tutuluyor. Lambaların açık kaldığı süreler bir çizelgeye işleniyor. Gösteri 10 saniye sürüyor.\n\n**Perde toplam kaç saniye beyaz görünür?**",
 ["2", "4", "5", "6"],
 ["Kırmızı ile yeşilin birlikte yandığı 2-6. saniyeleri alır; ilk 2 saniyede mavi kapalıdır.", "Mavi lambanın açık kaldığı süreyi alır; 6. saniyeden sonra kırmızı kapanmıştır.", "Kırmızı lambanın açık kaldığı süreyi alır; başta yeşil ve mavi yanmamaktadır."],
 "Perdenin beyaz görünmesi için üç lamba birlikte yanmalıdır. Kırmızı 0-6, yeşil 2-8, mavi 4-9. saniyelerde açıktır. Üçünün ortak zamanı 4. saniyeden 6. saniyeye kadardır. Bu süre 6 − 4 = 2 saniyedir.", "P23", "Öğrenci lambaların açılıp kapanma zamanlarını çizelgeden okur.", d=0)
q("neden_sonuc", "görselli", "KG5", "kolay", "Melis, pencerenin önündeki su dolu bardağın altına beyaz kâğıt koyuyor. Perdeyi açık ve kapalı tutarak kâğıdı iki kez inceliyor.\n\n**Perde kapanınca kâğıttaki renklerin kaybolmasının nedeni nedir?**",
 ["Renkleri oluşturan güneş ışığının bardağa ulaşmaması", "Bardaktaki suyun renginin karanlıkta solması", "Kâğıdın karanlıkta renkleri içine çekip saklaması", "Bardağın yalnız gündüz renkli ışık üretmesi"],
 ["Su renksizdir; kâğıttaki renkler sudan gelmez, güneş ışığından gelir.", "Kâğıt renkleri saklamaz; kâğıda ışık düşmediği için renk görünmez.", "Bardak ışık kaynağı değildir; ancak üzerine gelen ışığı geçirir."],
 "Perde açıkken güneş ışığı su dolu bardaktan geçer ve kâğıtta renklere ayrılmış olarak görünür. Perde kapanınca bardağa güneş ışığı gelmez. Renklerin kaynağı güneş ışığı olduğu için kâğıtta renk kalmaz.", "P24", "Öğrenci iki durumda kâğıtta renk olup olmadığını görselden görür.")
q("temsil_degistirme", "grafikli", "KG7", "zor", "Bir grafik tasarımcı, ekranda dört nokta oluşturuyor. Her nokta için kırmızı, yeşil ve mavi ışığın parlaklığını ayarlıyor ve ayarları grafikle gösteriyor.\n\n**Grafiğe göre beyaz ve sarı görünen noktalar hangileridir?**",
 ["Beyaz: K — Sarı: L", "Beyaz: L — Sarı: M", "Beyaz: K — Sarı: N", "Beyaz: M — Sarı: L"],
 ["L'de mavi ışık yoktur, beyaz oluşmaz; M'de yeşil ile mavi birleşir, sarı oluşmaz.", "N'de yalnız kırmızı ışık vardır; sarı için kırmızı ile yeşil birlikte gerekir.", "M'de kırmızı ışık yoktur; beyaz için üç ışık da gereklidir."],
 "Beyaz için üç ışığın da yanması gerekir; bu yalnız K'de vardır. Sarı, kırmızı ile yeşil ışığın birleşmesiyle oluşur; bu ikisi L'de açık, mavi ise kapalıdır. M'de yeşil ve mavi, N'de yalnız kırmızı ışık vardır.", "P25", "Öğrenci her noktadaki ışıkların parlaklığını grafikten okur.")
q("eslestirme", "görselli", "KG14", "kolay", "Işığın ana renkleri kırmızı, yeşil ve mavidir. İkisi birleşince ara renkler oluşur. Tuna, sol kutudaki ışıkları sağ kutudaki görünen renklerle eşleştirecektir.\n\n**Doğru eşleştirme hangisidir?**",
 ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-d, 3-a, 4-b", "1-b, 2-a, 3-d, 4-c"],
 ["Kırmızı-yeşil ile kırmızı-mavi karışımlarını yer değiştirir; macenta için mavi gerekir.", "Macenta ile camgöbeğini karıştırır; camgöbeğinde kırmızı ışık yoktur.", "İki rengin beyaz, üç rengin sarı oluşturduğunu düşünür; beyaz için üç ana renk gerekir."],
 "Kırmızı ile yeşil sarıyı, kırmızı ile mavi macentayı, yeşil ile mavi camgöbeğini oluşturur. Üç ana ışık rengi birlikte beyaz görünür. Eşleştirme 1-c, 2-a, 3-d, 4-b olur.", "P26", "Öğrenci eşleştirilecek numara ve harfleri görselden okur.")
q("kanit_secme", "görselli", "KG18", "orta", "Can, renk çarkı dönerken \"Boyalar birbirine karışıp beyaz boya oldu.\" diyor. Kardeşi çarkın üç anını çizip bu düşüncenin yanlış olduğunu göstermek istiyor.\n\n**Kardeşi hangi kanıtı kullanmalıdır?**",
 ["Çark durunca aynı yedi rengin ayrı ayrı görünmesi", "Çark dönerken yüzünün beyaza yakın görünmesi", "Çarkın dönmeden önce yedi renkli olması", "Çarkın üç çizimde de aynı ipe takılı olması"],
 ["Can da bunu gözlemlemiştir; bu görüntü onun düşüncesini çürütmez.", "Yalnız başlangıcı gösterir; boyaların sonradan karışıp karışmadığını anlatmaz.", "İpin aynı olması çarkın boyası hakkında bilgi vermez."],
 "Boyalar gerçekten karışsaydı çark durduktan sonra renkler geri gelmezdi. Üçüncü çizimde aynı yedi renk keskin sınırlarla görünmektedir. Demek ki boyalar karışmamış, dönme sırasında renkler göze birlikte ulaşmıştır.", "P27", "Öğrenci çarkın durduktan sonraki görüntüsünü yalnız görselden görür.")
q("veri_yorumlama", "grafikli", "KG13", "kolay", "Beş grup, yaptığı renk çarkını sınıfta döndürüyor. Jüri görüntünün beyaza yakınlığına 10 üzerinden puan veriyor. Puanı en az 8 olan çarklar sergiye katılacaktır.\n\n**Grafiğe göre sergiye katılacak gruplar hangileridir?**",
 ["1 ve 3. gruplar", "Yalnız 1. grup", "1, 3 ve 4. gruplar", "2 ve 5. gruplar"],
 ["\"En az 8\" koşulunu 8'den büyük diye okur; 3. grubun 8 puanı da yeterlidir.", "4. grubun 7 puanı sınırın altındadır; bu grup sergiye katılamaz.", "Puanı en düşük grupları seçer; bu çarklar beyazdan en uzak görünenlerdir."],
 "\"En az 8\" koşulu 8 ve üstü puanları kapsar. 1. grup 9, 3. grup 8 puan almıştır. 4. grup 7, 2. grup 4, 5. grup 2 puanla sınırın altındadır. Sergiye 1 ve 3. gruplar katılır.", "P28", "Öğrenci grupların puanlarını grafikten okur.")
q("tasarim", "görselli", "KG8", "orta", "Kukla tiyatrosunda beyaz lamba bozuluyor. Tavanda soldan sağa kırmızı, yeşil ve mavi ışık veren üç spot vardır. Ekip, sahnenin ortasında tek bir beyaz aydınlık alan oluşturmak istiyor.\n\n**Hangi yerleşim uygundur ve neden?**",
 ["2; üç ana ışık rengi aynı yerde birleşir.", "1; üç ana ışık rengi yan yana dizilir.", "3; iki ışık rengi birleşince beyaz oluşur.", "1 ve 2; ikisinde de üç spot yanmaktadır."],
 ["Yan yana düşen ışıklar birleşmez; üç ayrı renkte daire görünür.", "Kırmızı ile yeşil birleşince sarı görünür; mavi ışık ayrı yere düşmektedir.", "Spotların yanması yetmez; 1. yerleşimde ışıklar aynı yere düşmez."],
 "Beyaz görüntü için kırmızı, yeşil ve mavi ışık aynı yere düşmelidir. Bu yalnız 2. yerleşimde sağlanır. 1. yerleşimde üç ayrı renkli daire oluşur. 3. yerleşimde solda sarı, sağda mavi alan görünür.", "P29", "Öğrenci ışıkların sahnede nereye düştüğünü görselden görür.")
q("deney_tasarimi", "tablolu", "KG11", "zor", "Lara, renk çarkında yeşil bölümün beyaz görüntü için gerekli olup olmadığını merak ediyor. Elinde daha önce yapılmış dört denemenin kayıtları vardır.\n\n**Lara tablodaki hangi iki denemeyi karşılaştırmalıdır?**",
 ["1 ve 2", "1 ve 3", "2 ve 4", "1 ve 4"],
 ["Yeşilin yanında dönme hızı da değişmiştir; fark yalnız yeşile bağlanamaz.", "Hem yeşil bölüm hem hız (20 ve 2 tur) farklıdır; karşılaştırma adil olmaz.", "İki çarkta da yeşil vardır; değişen yalnız dönme hızıdır."],
 "Yeşilin etkisini görmek için yalnız yeşil bölüm farklı olmalıdır. 1. çarkta yeşil vardır, 2. çarkta yoktur; ikisinin hızı da 20 turdur. Yeşil varken görüntü beyaza yakın, yokken macentadır. Diğer çiftlerde hız da değişir ya da yeşil iki çarkta da vardır.", "P30", "Öğrenci çarkların renklerini ve hızlarını tablodan karşılaştırır.")
q("siniflandirma", "görselli", "KG15", "kolay", "Akşam yürüyüşüne çıkan bir aile, sokakta dört farklı ışık kaynağı görüyor. Çocuk, bu kaynaklardan hangisinin ışığının bütün ışık renklerini içerdiğini merak ediyor.\n\n**Çocuğun aradığı ışık kaynağı hangi işaretle gösterilmiştir?**",
 ["Yıldız", "Üçgen", "Daire", "Kare"],
 ["Trafik lambası tek renk ışık verir; kırmızı ışık bütün renkleri içermez.", "Yeşil ışık bir ana renktir; diğer ışık renklerini içermez.", "Mavi ışık bir ana renktir; kırmızı ve yeşil ışığı içermez."],
 "Bütün ışık renklerinin bileşiminden oluşan ışık beyazdır. Yıldızla gösterilen sokak lambası beyaz ışık verir. Diğer kaynaklar kırmızı, yeşil ve mavi olmak üzere birer renk ışık verir.", "P31", "Öğrenci kaynakların verdiği ışığın rengini görselden görür.")
q("cikarim", "görselli", "KG14", "zor", "Parktaki döner platformun zemini altı bölüme ayrılıp boyanıyor. Mühendis, boyaların ışık gibi parlak seçildiğini söylüyor. Deneme sırasında platform boşken çok hızlı döndürülüyor.\n\n**Mühendis mavi bölümlerin yerine de yeşil boya sürseydi dönen platform nasıl görünürdü?**",
 ["Sarıya yakın", "Beyaza yakın", "Maviye yakın", "Macentaya yakın"],
 ["Beyaza yakın görüntü için kırmızı, yeşil ve mavi birlikte gerekir; mavi artık yoktur.", "Mavi bölümler kaldırılmıştır; göze mavi renk ulaşmaz.", "Macenta için kırmızı ile mavi gerekir; burada kırmızı ile yeşil kalmıştır."],
 "Platformda kırmızı, yeşil ve mavi bölümler varken dönünce beyaza yakın görünür. Maviler de yeşile boyanırsa yalnız kırmızı ve yeşil kalır. Kırmızı ile yeşil ışık birlikte algılanınca sarı görünür. Bu yüzden platform sarıya yakın görünür.", "P32", "Öğrenci platformdaki bölümlerin renklerini görselden alır.")
q("neden_sonuc", "bağlam", "KG17", "kolay", "Yağmur dinerken bulutların arasından Güneş çıkıyor. Lina balkondan gökkuşağını görüyor ve \"Bu renkler nereden geldi?\" diye soruyor. Havadaki su damlacıkları renksizdir.\n\n**Lina'nın sorusuna hangi cevap verilmelidir?**",
 ["Güneş'in beyaz ışığı, su damlacıklarında renklerine ayrılmıştır.", "Yağmur damlaları, bulutlardan renkli boya taşımıştır.", "Su damlacıkları, kendi renkli ışıklarını yaymıştır.", "Bulutlar, Güneş'in beyaz ışığını boyamıştır."],
 ["Damlacıklar renksizdir; gökkuşağındaki renkler bir boyadan gelmez.", "Su damlacıkları ışık kaynağı değildir; Güneş yokken gökkuşağı görülmez.", "Bulut ışığa renk katmaz; renkler Güneş'in beyaz ışığında zaten vardır."],
 "Güneş ışığı beyazdır ve bütün ışık renklerinden oluşur. Bu ışık su damlacıklarından geçerken renklerine ayrılır. Renksiz su damlacıkları renk üretmez, yalnız ışıktaki renklerin ayrı ayrı görünmesini sağlar.")
q("dogru_yanlis", "bağlam", "KG10", "kolay", "Sınıf panosundaki \"Doğru mu, yanlış mı?\" köşesine bu hafta ışığın renkleriyle ilgili üç cümle asılıyor.\n\n(  ) Sarı, ışığın ana renklerinden biridir.\n(  ) Kırmızı ve mavi ışık birleşince macenta görünür.\n(  ) Beyaz ışığın içinde yeşil ışık da vardır.\n\n**Cümlelerin yanına sırasıyla hangi harfler yazılmalıdır?**",
 ["Y, D, D", "D, D, Y", "Y, Y, D", "D, Y, D"],
 ["Boyalardaki ana renkleri düşünür, ayrıca beyaz ışığın yeşili içermediğini sanır.", "Kırmızı ile mavi ışığın birleşmesiyle macenta oluştuğunu bilmez.", "Sarıyı ana renk sanır; ışıkta sarı, kırmızı ile yeşilden oluşan ara renktir."],
 "Birinci cümle yanlıştır; ışığın ana renkleri kırmızı, yeşil ve mavidir, sarı ara renktir. İkinci cümle doğrudur; kırmızı ile mavi ışık macentayı oluşturur. Üçüncü cümle doğrudur; beyaz ışık bütün ışık renklerini içerir.")
q("kavram", "bağlam", "KG2", "kolay", "Işığın renkleri ana ve ara renkler olarak ikiye ayrılır.\n\n**Aşağıdakilerden hangisinde ışığın yalnız ana renkleri verilmiştir?**",
 ["Kırmızı, yeşil, mavi", "Kırmızı, sarı, mavi", "Sarı, macenta, camgöbeği", "Beyaz, yeşil, mavi"],
 ["Resim dersindeki boya renklerini yazar; ışıkta sarı bir ara renktir.", "Ara renkleri yazar; bunların her biri iki ana ışık renginden oluşur.", "Beyazı ana renk sanır; beyaz ışık bütün renklerin bileşimidir."],
 "Işığın ana renkleri kırmızı, yeşil ve mavidir. Bu renkler başka ışıkların birleştirilmesiyle elde edilmez. İkisi birleşince sarı, macenta ve camgöbeği gibi ara renkler, üçü birleşince beyaz görünür.", baglam=False)
q("neden_sonuc", "uzun şıklı", "KG17", "orta", "Bir televizyon fabrikasını gezen öğrenciler, ekranda yalnız kırmızı, yeşil ve mavi ışık veren küçük parçalar bulunduğunu öğreniyor. Buna rağmen ekranda karlı bir dağ bembeyaz görünüyor.\n\n**Ekranda ayrıca beyaz ışık veren bir parça gerekmemesi nasıl açıklanır?**",
 ["Üç ana ışık rengi birlikte yandığında göz bu bölgeyi beyaz algılar.", "Üç ana ışık rengi birlikte söndüğünde göz bu bölgeyi beyaz algılar.", "Karlı dağ görüntüsünde yalnız mavi ışık yandığı için göz bölgeyi beyaz algılar.", "Kırmızı ışık çok parlak yandığı için göz bu bölgeyi beyaz algılar."],
 ["Işıkların hepsi sönünce o bölge siyah görünür, beyaz görünmez.", "Yalnız mavi ışık yanan bölge mavi görünür; beyaz için üç ana renk gerekir.", "Tek bir rengin parlaklığı artınca renk beyaza dönmez, daha parlak kırmızı görünür."],
 "Kırmızı, yeşil ve mavi ışığın ana renkleridir. Ekranın bir bölgesinde üçü birlikte yandığında ışıklar gözde birleşir ve o bölge beyaz görünür. Bu nedenle ekranda ayrı bir beyaz ışık parçasına gerek yoktur.")
q("varsayim", "bağlam", "KG5", "orta", "Bir bilim kurgu hikâyesinde uzak bir gezegen, yalnız kırmızı ışık yayan bir yıldızın çevresinde dolanıyor. Gezegende yağmur yağıyor ve yağmurdan sonra yıldız yeniden görünüyor.\n\n**Bu gezegende gökkuşağına benzer bir yay oluşsaydı nasıl görünürdü?**",
 ["Yay yalnız kırmızı renkte görünürdü.", "Yay Dünya'daki gibi çok renkli görünürdü.", "Yay bütünüyle beyaz renkte görünürdü.", "Yayda kırmızı dışındaki bütün renkler görünürdü."],
 ["Renklerin su damlalarından geldiğini sanır; renkler gelen ışığın içindedir.", "Beyaz için bütün ışık renkleri gerekir; yıldız yalnız kırmızı ışık yaymaktadır.", "Damlaların kırmızıyı başka renklere çevirdiğini sanır; olmayan renk ortaya çıkmaz."],
 "Dünya'da gökkuşağı çok renklidir, çünkü Güneş'in beyaz ışığı bütün renkleri içerir. Hikâyedeki yıldızın ışığında yalnız kırmızı vardır. Su damlaları yeni renk oluşturmaz; bu yüzden yay yalnız kırmızı görünürdü.")
q("oncul_degerlendirme", "öncüllü", "KG9", "orta", "Deniz, kendi yaptığı renk çarkının dönerken beyaza yakın görünmesini istiyor. Arkadaşları ona üç öneride bulunuyor.\n\nI. Çarkta kırmızı, yeşil ve mavi bölümler bulunsun.\nII. Bölümler birbirine yakın büyüklükte olsun.\nIII. Çark, renkler tek tek seçilecek kadar yavaş dönsün.\n\n**Deniz hangi önerilere uymalıdır?**",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Bir renk çok geniş yer kaplarsa görüntünün o renge kaydığını atlar.", "Renkler tek tek seçilirse gözde birleşmez; III beyaz görüntüyü engeller.", "Ana ışık renklerinden biri eksik kalırsa beyaza yakın görüntü oluşmaz; I de gereklidir."],
 "I uygundur: üç ana ışık rengi birlikte beyazı oluşturur. II uygundur: bölümler benzer büyüklükte olunca bir renk öne çıkmaz. III uygun değildir: çark yavaş dönerse göz renkleri ayrı ayrı görür, birleşme olmaz.", d=1)
q("bilgi_yeterliligi", "bağlam", "KG9", "orta", "Pelin, bir sahne spotunun beyaz görünen ışığını iki farklı lambayla elde ettiğini söylüyor. Lambalardan birinin sarı ışık verdiği biliniyor. Arkadaşı bunun mümkün olup olmadığını anlamak istiyor.\n\n**Arkadaşının öncelikle neyi öğrenmesi gerekir?**",
 ["Diğer lambanın hangi renk ışık verdiğini", "Lambaların hangi fabrikada üretildiğini", "Spotun sahneden kaç metre yüksekte olduğunu", "Lambaların kaç saattir açık olduğunu"],
 ["Üretim yeri lambaların hangi renk ışık verdiğini göstermez.", "Yükseklik aydınlanan alanı değiştirir, birleşen ışıkların rengini belirlemez.", "Yanma süresi birleşen ışıkların hangi rengi oluşturduğunu göstermez."],
 "Hangi rengin görüneceğini birleşen ışıkların renkleri belirler. Sarı ışık, kırmızı ve yeşil ışığın birleşimidir. Beyaz için geriye mavi kalır. Bu yüzden diğer lambanın mavi ışık verip vermediği öğrenilmelidir.")
q("cikarim", "bağlam", "KG6", "zor", "Bir kutuda A, B ve C lambaları vardır. Lambaların biri kırmızı, biri yeşil, biri mavi ışık vermektedir. A ile B aynı yere tutulunca sarı, B ile C aynı yere tutulunca macenta görünüyor.\n\n**A ile C aynı yere tutulursa hangi renk görünür?**",
 ["Camgöbeği (turkuaz)", "Beyaz", "Sarı", "Kırmızı"],
 ["Beyaz için üç lambanın birlikte yanması gerekir; burada yalnız ikisi yanar.", "Sarı, A ile B'nin sonucudur; C kırmızı ya da yeşil değildir.", "Kırmızı ışık veren B'dir; A ile C birlikteyken B kullanılmaz."],
 "Sarı kırmızı ile yeşilden, macenta kırmızı ile maviden oluşur. İki karışımda da bulunan B kırmızıdır. Öyleyse A yeşil, C mavidir. Yeşil ile mavi ışık birleşince camgöbeği görünür.")
q("hata_bulma", "bağlam", "KG4", "zor", "Batu, renk çarkı deneyinden sonra şöyle düşünüyor: \"Çarkta yedi renk var. Çark hızlanınca beyaza yakın görünüyor. Öyleyse çark dönerken beyaz ışık üretiyor. Beyaz ışık da renklerin birleşmesiyle algılanır.\"\n\n**Batu'nun düşüncesinde hatalı olan bölüm hangisidir?**",
 ["Çarkın dönerken beyaz ışık ürettiğini söylemesi", "Çarkta yedi renk bulunduğunu söylemesi", "Çark hızlanınca beyaza yakın göründüğünü söylemesi", "Beyazın renklerin birleşmesiyle algılandığını söylemesi"],
 ["Bu bir gözlemdir; Newton çarkı gökkuşağının yedi rengiyle boyanabilir.", "Bu, deneyde görülen sonuçtur; çark hızlanınca renkler ayrı seçilmez.", "Bu doğru bilgidir; beyaz ışık bütün ışık renklerinin bileşimidir."],
 "Çark bir ışık kaynağı değildir; karanlık odada döndürülse görünmezdi. Çark, üzerine gelen ışığı göze yansıtır. Hızla dönünce farklı renkler göze birlikte ulaşıyor gibi algılanır. Hatalı bölüm, çarkın ışık ürettiğinin söylenmesidir.")
q("karsilastirma", "uzun şıklı", "KG1", "zor", "Bir sınıfta iki etkinlik yapılıyor. Birinci etkinlikte güneş ışığı su dolu kaptan geçirilip duvarda renkler görülüyor. İkinci etkinlikte kırmızı, yeşil ve mavi fenerler aynı noktaya tutulup beyaz leke elde ediliyor.\n\n**İki etkinlik birlikte düşünüldüğünde hangi sonuca ulaşılır?**",
 ["Birincisi beyaz ışığın renklere ayrıldığını, ikincisi renklerin beyazı oluşturduğunu gösterir.", "Birincisi renklerin beyazı oluşturduğunu, ikincisi beyaz ışığın renklere ayrıldığını gösterir.", "İki etkinlik de suyun ve fenerlerin beyaz ışığa yeni renkler kattığını gösterir.", "İki etkinlik de beyaz ışığın tek renkli olduğunu, başka renk içermediğini gösterir."],
 ["Etkinliklerin sonuçlarını yer değiştirir; renklere ayrılma su dolu kaptadır.", "Su renk katmaz; ikinci etkinlikte ise beyaz ışığa renk eklenmemiş, renkler birleşmiştir.", "İki etkinlik de beyaz ışığın birden çok renkle ilişkili olduğunu gösterir."],
 "Su dolu kapta beyaz güneş ışığı renklerine ayrılmıştır. Fenerlerde ise üç renkli ışık birleşip beyazı oluşturmuştur. Biri ayırma, diğeri birleştirmedir. İkisi birlikte beyaz ışığın ışık renklerinden oluştuğunu destekler.")
q("karar_verme", "bağlam", "KG13", "zor", "Bir konser sahnesinde aynı noktaya çevrilmiş altı spot yanıyor: üçü kırmızı, biri yeşil, ikisi mavi ışık vermektedir. Spotlar tek tek kapatılabiliyor. Işıkçı bu noktanın camgöbeği (turkuaz) görünmesini istiyor.\n\n**Işıkçı en az kaç spotu kapatmalıdır?**",
 ["1", "2", "3", "4"],
 ["Yeşili kapatır; geriye kırmızı ve mavi kalır, macenta görünür.", "Mavileri kapatır; geriye kırmızı ve yeşil kalır, sarı görünür.", "Kırmızılarla birlikte bir mavi spotu da kapatır; oysa mavinin kapanması gerekmez."],
 "Camgöbeği, yeşil ile mavi ışığın birleşmesiyle oluşur. Kırmızı ışık noktaya hiç düşmemelidir. Kırmızı ışık veren üç spotun hepsi kapatılır. Yeşil ve mavi spotlar açık kalır. En az üç spot kapatılmalıdır.", d=2)
q("yorum_sinirlama", "bağlam", "KG3", "zor", "Naz, yalnız kırmızı ve sarı bölümleri olan bir çark hazırlayıp hızla döndürüyor. Çark turuncuya yakın görünüyor. Naz, \"Demek ki hiçbir renk çarkı beyaza yakın görünmez.\" sonucuna varıyor.\n\n**Naz'ın sonucu için hangi değerlendirme doğrudur?**",
 ["Yanlıştır; denediği çarkta ana ışık renklerinin hepsi yoktur.", "Yanlıştır; çarkı daha yavaş döndürse beyaz görünürdü.", "Doğrudur; dönen çarklar her zaman turuncu görünür.", "Doğrudur; bir çarkı denemek bütün çarklar için yeterlidir."],
 ["Yavaş dönen çarkta renkler ayrı ayrı görünür; eksik renkler hızla tamamlanmaz.", "Turuncu görüntü bu çarkın iki renginden gelir; başka çarklar farklı görünür.", "Tek bir çarktan bütün çarklar için sonuç çıkarılamaz; renkler farklı olabilir."],
 "Naz'ın gözlemi doğrudur ama yalnız kırmızı-sarı çark için geçerlidir. Bu çarkta mavi yoktur, bu yüzden beyaz görüntü oluşmaz. Kırmızı, yeşil ve mavinin ya da yedi rengin bulunduğu çark hızla dönünce beyaza yakın görünür.")
q("hipotez_sinama", "bağlam", "KG18", "zor", "Tarık'ın hipotezi şöyledir: \"Beyaz görüntü elde etmek için yedi ışık renginin hepsi gerekir.\" Tarık, karanlık odada beyaz perdeye ışık tutarak hipotezini sınayacaktır.\n\n**Hangi sonuç Tarık'ın hipotezini çürütür?**",
 ["Yalnız kırmızı, yeşil ve mavi ışık birleşince perdenin beyaz görünmesi", "Yalnız kırmızı ve yeşil ışık birleşince perdenin sarı görünmesi", "Yedi ışık renginin hepsi birleşince perdenin beyaz görünmesi", "Işıkların hepsi kapatılınca perdenin karanlık kalması"],
 ["Bu sonuçta beyaz oluşmamıştır; az renkle beyaz elde edilemediğini düşündürür.", "Bu sonuç hipotezle uyumludur; daha az renkle olup olmayacağını göstermez.", "Işık yokken görüntü oluşmaz; bu durum renk sayısı hakkında bilgi vermez."],
 "Hipotez yedi rengin hepsinin gerektiğini söyler. Üç ana ışık rengiyle beyaz elde edilmesi, yedi rengin ayrı ayrı bulunmasının gerekmediğini gösterir. Böyle bir sonuç hipotezi çürütür. Yedi renkle beyaz görülmesi ise onu çürütmez.")
q("tahmin", "bağlam", "KG2", "zor", "Bir akvaryumda kırmızı, yeşil ve mavi üç lamba vardır. Bakıcı lambaları ikişer ya da üçer yakarak sarı, macenta, camgöbeği ve beyaz görüntüler oluşturuyor. Bir gün mavi lamba bozuluyor.\n\n**Bakıcı, bu görüntülerden hangilerini mavi lamba olmadan da oluşturabilir?**",
 ["Yalnız sarı", "Sarı ve beyaz", "Macenta ve camgöbeği", "Sarı ve macenta"],
 ["Beyaz için üç ana ışık renginin birlikte yanması gerekir; mavi artık yoktur.", "İki ara renk de mavi ışıkla oluşur; mavi olmadan elde edilemez.", "Macenta, kırmızı ile mavi ışığın birleşimidir; mavi olmadan oluşmaz."],
 "Sarı, kırmızı ile yeşil ışıktan oluşur ve mavi gerektirmez. Macentada kırmızı ile mavi, camgöbeğinde yeşil ile mavi, beyazda üç ışık birden bulunur. Mavi lamba bozulunca yalnız sarı görüntü oluşturulabilir.")
q("kural_uygulama", "bağlam", "KG14", "zor", "Bir öğrenci kırmızı ile yeşil ışığın sarı, üç ana ışığın ise beyaz göründüğünü biliyor. Elindeki iki fenerden biri kırmızı ve yeşil ışığın birleşiminden oluşan sarı ışık, diğeri mavi ışık veriyor.\n\n**İki fener aynı noktaya tutulursa hangi renk görünür ve bunun nedeni nedir?**",
 ["Beyaz; çünkü sarı ışık kırmızı ile yeşili içerir, mavi de eklenir.", "Yeşil; çünkü sarı ile mavi karışınca her zaman yeşil oluşur.", "Sarı; çünkü sarı ışık mavi ışıktan her zaman daha parlaktır.", "Siyah; çünkü iki farklı ışık birbirini tamamen yok eder."],
 ["Boya karışımını ışığa uygular; sarı ve mavi boya yeşil verir, ışıklar böyle birleşmez.", "Parlaklığın rengi belirlediğini sanır; mavi ışık da görüntüye katılır.", "Işıklar birleşince birbirini yok etmez; bölge daha aydınlık olur."],
 "Bu fenerin sarı ışığında kırmızı ve yeşil ışık vardır. Üzerine mavi ışık eklenince üç ana ışık rengi aynı noktada birleşir. Üç ana ışık rengi birlikte beyaz görünür.")
q("oncul_degerlendirme", "öncüllü", "KG18", "zor", "Bir öğrenci, \"Beyaz ışık bütün ışık renklerinden oluşur.\" çıkarımını kanıtlarla desteklemek istiyor. Defterinde üç gözlem vardır.\n\nI. Güneş ışığı sabun köpüğünde farklı renkler oluşturmuştur.\nII. Kırmızı, yeşil ve mavi ışık birleşince perde beyaz görünmüştür.\nIII. Beyaz ışık bir kitaba düşünce kitabın gölgesi oluşmuştur.\n\n**Hangi gözlemler öğrencinin çıkarımını destekler?**",
 ["Yalnız II", "I ve II", "I ve III", "I, II ve III"],
 ["Köpükteki renklerin güneş ışığından geldiğini gözden kaçırır; I de kanıttır.", "Gölge, ışığın önünün kesildiğini gösterir; renklerle ilgili değildir.", "III'ü de kanıt sayar; tek renkli ışıkta da gölge oluşur."],
 "I destekler: köpük renksiz olduğu hâlde beyaz güneş ışığında renkler görülür. II destekler: renkli ışıkların birleşmesi beyaz görüntüyü oluşturur. III desteklemez: gölge ışığın engellendiğini gösterir, ışığın içindeki renkler hakkında bilgi vermez.", d=1)
# ---- açık uçlu
def _kupa(ax):
    kal = ["111111111111", "112222222211", "121222222121", "121222222121", "112222222211", "111122221111", "111112211111", "111333333111"]
    ax.set_xlim(0, 12); ax.set_ylim(8, 0); ax.set_aspect("equal"); ax.axis("off")
    for y, s in enumerate(kal):
        for x, c in enumerate(s): ax.add_patch(Rectangle((x, y), 1, 1, fc={"1": "#ffffff", "2": "#dcdcdc", "3": "#a9a9a9"}[c], ec="#666", lw=.7)); ax.text(x + .5, y + .52, c, fontsize=9, ha="center", va="center")
CIZ.update({
 "P33": tabl(["Lambalar", "Perdede görünen renk"], [["kırmızı + yeşil", "sarı"], ["yeşil + mavi", "camgöbeği"], ["kırmızı + mavi", "?"], ["kırmızı + yeşil + mavi", "?"], ["yalnız mavi", "?"]], w=4.6),
 "P35": cizg([0, 4, 8, 12, 16, 20], [[0, 1, 4, 7, 9, 9], [0, 1, 2, 2, 2, 2]], ["K çarkı", "L çarkı"], "Dönme hızı (saniyedeki tur sayısı)", "Beyaza yakınlık puanı", alt=0, ust=10.5),
 "P37": kart("Ziyaretçi defterinden", ["Ayça: Beyaz ışığın içinde hiç renk yoktur, çünkü\nduvarda renk görmüyorum.", "Rüzgâr: Beyaz ışığın içinde renkler vardır, çünkü sabun\nköpüğü güneşte renk renk görünüyor."], w=5.4),
 "P39": daireler([("X ışığı", -.8, 0, 1.25, -1.7, 1.55), ("Y ışığı", .8, 0, 1.25, 1.7, 1.55), ("Z ışığı", 0, -1.3, 1.25, 1.9, -2.1)], [("1", -1.35, .2), ("2", 0, .5), ("3", 0, -.5), ("4", 0, -2)], (-3, 3.2), (-2.65, 1.8), w=4.6, h=3.3),
 "P41": diskler([("1. çark", [("kırmızı", 1), ("yeşil", 1), ("mavi", 1)]), ("2. çark", [("kırmızı", 1), ("yeşil", 1)]), ("3. çark", [("mavi", 1), ("yeşil", 1)])], w=5.8, h=2.5),
 "P43": (_kupa, (4.6, 2.5)),
})
GEM.update({
 "P34": ("A sunny living room corner. A many-sided clear glass bead hangs on a thread in the window. One sunbeam enters through the window, reaches the glass bead, and on the plain light grey wall opposite there are six small oval patches, each showing the same rainbow colour bands. A sleeping cat lies on the rug below. The glass bead itself is completely colourless. No people, no lamp.", []),
 "P36": ("A mistake-filled classroom demonstration in a dark room. Three torches are clamped one above another on a stand at the left: the top one has a red body, the middle one a green body, the bottom one a blue body. The red and the green torch are on and aimed at the same circle on a white screen on the right. The blue torch is on too, but it is aimed upward at the ceiling, where it lights a separate circle. The circles on the screen and on the ceiling are filled only with neutral grey hatching, without giving away colours. Beams drawn as thin outlines. No people.", ["fenerler üstten alta: kırmızı, yeşil, mavi"]),
 "P38": ("Top view of craft materials for one experiment on a table, neatly separated: one white cardboard circle already divided by pencil lines into six equal sectors, three felt pens (red, green, blue) with caps on, one pair of children's scissors, one sharpened pencil, one short piece of string and one stopwatch with a blank dial. Nothing is coloured yet. No hands, no text on the objects.", []),
 "P40": ("Two panels showing the same girl blowing soap bubbles in a garden. Panel 1: bright midday sun, a large soap bubble in front of her shows swirling bands of pink, green, blue and yellow on its surface. Panel 2: the same garden at night, completely lit by one single green lantern, the same large soap bubble shows only green light spots and dark areas, no other colours. Same bubble size and same girl in both panels.", ["pembe, yeşil, mavi, sarı", "yalnız yeşil"]),
 "P42": ("Side view of a school theatre stage with a white back curtain. On the ceiling bar hang five spotlights in a row, each housing painted in the colour of its light: red, green, blue, red, green. The fourth and the fifth spotlights hang with broken bulbs shown as cracked glass, and are switched off. No beams are drawn at all. On the stage stands one empty chair in the middle. No people, no other lamps.", ["kırmızı", "yeşil", "mavi", "kırmızı", "yeşil"]),
})
o("kural_cikarma", "kolay", "Bir öğrenci grubu, karanlık odada beyaz perdeye renkli lambalar tutuyor. Gözlemlerinin yalnız ikisini tabloya yazıyor, üç satırı boş bırakıyor.",
 [("**Tabloda soru işareti bulunan üç satıra gelecek renkleri yazınız.**", "Kırmızı + mavi: macenta (pembemsi mor); kırmızı + yeşil + mavi: beyaz; yalnız mavi: mavi.", 3, "Her doğru renk 1 puandır; macenta yerine \"pembe\" ya da \"mor\" yazan cevap da kabul edilir."),
  ("**Son iki satırdan yararlanarak perdenin beyaz görünmesi için gereken koşulu açıklayınız.**", "Kırmızı, yeşil ve mavi ışığın aynı yere birlikte düşmesi gerekir. Yalnız mavi ışık varken perde beyaz değil mavi görünür.", 2, "Üç rengi sayıp aynı yerde birleşmeleri gerektiğini belirtmeyen cevap 1 puan alır.")], "P33", "Öğrenci denenen ışıkları ve bilinen sonuçları tablodan alır.")
o("gozlem_aciklama", "orta", "Güneşli bir sabah Zerrin, salon duvarında renkli lekeler görüyor. Odada renkli lamba ya da renkli cam yoktur.",
 [("**Renkli lekelerin oluşmasında görev alan iki şeyi çizimden bularak yazınız.**", "Pencereden giren güneş ışığı ve pencerede asılı cam boncuk.", 2, "Her doğru öge 1 puandır; kedi, halı ya da duvar boyası yazana puan verilmez."),
  ("**Cam boncuk renksiz olduğu hâlde duvarda renklerin görünmesinin nedenini açıklayınız.**", "Güneş ışığı beyazdır ve bütün ışık renklerini içerir. Cam boncuktan geçerken renklerine ayrılır. Renkler boncuktan değil güneş ışığından gelir.", 4, "Beyaz ışığın renkleri içerdiğini yazan 2, camdan geçerken ayrıldığını yazan 2 puan alır.")], "P34", "Öğrenci güneş ışığının izlediği yolu ve renksiz boncuğu görselden görür.")
o("grafik_okuma", "zor", "K ve L çarkları aynı büyüklüktedir. Birinde kırmızı, yeşil ve mavi; diğerinde yalnız kırmızı ve mavi bölümler vardır. Çarklar farklı hızlarda döndürülüp görüntüleri puanlanıyor.",
 [("**Üç ana ışık rengini içeren çarkın hangisi olduğunu grafikteki verilerle belirleyiniz.**", "K çarkıdır. Hız 16 tura çıkınca K'nin puanı 9 olur, L'nin puanı ise 2'de kalır. Beyaza yakın görüntü için üç ana renk gerekir.", 3, "Çarkı doğru yazıp veri kullanmayan cevap 1 puan; veriyi yazıp üç ana renkle ilişkilendirmeyen cevap 2 puan alır."),
  ("**L çarkının daha da hızlı döndürülmesi hâlinde puanının nasıl değişeceğini gerekçesiyle tahmin ediniz.**", "Puan 2 dolayında kalır. Grafikte 8 turdan sonra artış olmamıştır; çarkta yeşil bölüm bulunmadığı için hız artsa da beyaz görüntü oluşmaz.", 3, "Yalnız \"değişmez\" diyen cevap 1 puan; gerekçede yalnız grafikteki düz çizgiyi söyleyen cevap 2 puan alır.")], "P35", "Öğrenci çarkların puanlarını grafikten okur.")
o("hatayi_duzeltme", "orta", "Doruk, üç feneri yakıp perdede beyaz bir daire göstermek istiyor. Perdedeki daire beyaz görünmüyor. Fenerlerin gövde rengi, verdikleri ışığın rengiyle aynıdır.",
 [("**Perdede görünen rengi ve bu rengin oluşma nedenini yazınız.**", "Perdede sarı görünür. Oraya yalnız kırmızı ve yeşil fenerlerin ışığı düşmektedir; bu ikisi birleşince sarı oluşur.", 3, "Yalnız \"sarı\" yazan cevap 1 puan; kırmızı ile yeşilin birleştiğini yazıp rengi yanlış söyleyen cevap 1 puan alır."),
  ("**Beyaz daire elde etmek için yapılması gereken değişikliği açıklayınız.**", "Mavi fener tavandan perdeye çevrilir ve ışığı aynı dairenin üzerine düşürülür. Böylece üç ana ışık rengi birleşir.", 2, "Mavi fenerin çevrilmesi gerektiğini söyleyip aynı yere düşeceğini belirtmeyen cevap 1 puan alır.")], "P36", "Öğrenci mavi fenerin yanlış yöne çevrildiğini görselden görür.")
o("gorus_degerlendirme", "orta", "Bilim merkezindeki ışık sergisinin çıkışında ziyaretçiler düşüncelerini deftere yazıyor. İki ziyaretçinin yazdıkları birbirine uymuyor.",
 [("**Hangi ziyaretçinin düşüncesinin bilimsel olarak doğru olduğunu belirleyiniz.**", "Rüzgâr'ın düşüncesi doğrudur.", 1, "Bu bölümde kısmi puan yoktur."),
  ("**Diğer ziyaretçiyi ikna edecek bir deney önererek deneyde ne görüleceğini açıklayınız.**", "Örnek: Kırmızı, yeşil ve mavi fenerler karanlıkta beyaz duvarın aynı yerine tutulur; duvar beyaz görünür. Ya da yedi renkli çark hızla döndürülür, beyaza yakın görünür. Bu, beyazın renklerin birleşmesiyle oluştuğunu gösterir. (Güneş ışığını üçgen camdan ya da su dolu bardaktan geçirip duvarda renkleri görmek de kabul edilir.)", 4, "Uygun deney 2, beklenen gözlem 1, gözlemin düşünceyle ilişkisi 1 puandır; sabun köpüğünü yineleyen cevap en çok 2 puan alır.")], "P37", "Öğrenci iki ziyaretçinin gerekçesini defter sayfasından okur.")
o("deney_tasarimi", "zor", "Masada duran malzemelerle bir renk çarkı yapılacaktır. Amaç, çarkın dönme hızının görüntüye etkisini araştırmaktır.",
 [("**Çizimdeki malzemelerle çarkın nasıl hazırlanacağını üç adımda yazınız.**", "Altı eşit bölüm sırayla kırmızı, yeşil, mavi, kırmızı, yeşil, mavi olacak biçimde boyanır. Kalemin ucuyla merkezinden delinir. Kalem ya da ip çarkın ortasından geçirilir.", 3, "Her uygun adım 1 puandır; bölümleri tek renge boyayan cevap boyama adımından puan alamaz."),
  ("**Dönme hızını nasıl değiştireceğinizi ve hangi iki koşulu aynı tutacağınızı yazınız.**", "Aynı çark önce yavaş sonra hızlı döndürülür, kronometreyle belirli sürede kaç tur attığı sayılır. Çarkın renkleri ve büyüklüğü (ya da ortamın aydınlığı) aynı tutulur.", 4, "Hızın değiştirilmesi 2, aynı tutulan her koşul 1 puandır.")], "P38", "Öğrenci eldeki malzemeleri ve bölüm sayısını görselden alır.")
o("model_cozumleme", "zor", "Karanlık odada X, Y ve Z lambaları perdeye tutuluyor. Lambalardan biri kırmızı, biri yeşil, biri mavi ışık veriyor. 1 numaralı bölge kırmızı, 2 numaralı bölge macenta görünüyor.",
 [("**X, Y ve Z ışıklarının renklerini nedenleriyle yazınız.**", "1'e yalnız X düşer, X kırmızıdır. 2'ye X ve Y düşer; kırmızı ile birleşip macenta veren ışık mavidir, Y mavidir. Geriye kalan Z yeşildir.", 4, "Yalnız renkleri yazan cevap 2 puan; X'i nedeniyle bulup diğer ikisini karıştıran cevap 1 puan alır."),
  ("**3 ve 4 numaralı bölgelerin renklerini belirleyiniz.**", "3 numaralı bölgeye üç ışık da düşer, beyaz görünür. 4 numaralı bölgeye yalnız Z düşer, yeşil görünür.", 2, "Her doğru renk 1 puandır; birinci bölümde bulduğu renklere uygun ama yanlış sonuç yazan cevap 1 puan alır.")], "P39", "Öğrenci her bölgeye düşen ışıkları çizimden bulur.")
o("karsilastirma", "orta", "Gülce sabun köpükleriyle oynamayı seviyor. Aynı köpüğün gündüz güneşte ve gece yeşil fener ışığında farklı göründüğünü fark ediyor.",
 [("**Köpüğün iki durumdaki görünüşünü renkler bakımından karşılaştırınız.**", "Gündüz köpükte pembe, yeşil, mavi, sarı gibi birçok renk görünür. Yeşil fener ışığında yalnız yeşil ve karanlık bölgeler görünür.", 2, "Yalnız bir durumun renklerini yazan cevap 1 puan alır."),
  ("**Bu farktan yararlanarak güneş ışığı ile yeşil ışığın içerdiği renkleri açıklayınız.**", "Güneş ışığı beyazdır, farklı ışık renklerini içerir; bu yüzden köpükte birçok renk görünür. Yeşil fenerin ışığında başka renk yoktur, köpükte yalnız yeşil görünür.", 4, "Güneş ışığının birçok rengi içerdiğini yazan 2, yeşil ışığın tek renk olduğunu yazan 2 puan alır.")], "P40", "Öğrenci köpüğün iki ışıktaki renklerini görselden görür.")
o("tahmin_genelleme", "kolay", "Bir etkinlikte üç çark aynı hızla döndürülecektir. Bölümler ışık gibi parlak boyalarla boyanmıştır.",
 [("**Her çark dönerken hangi renge yakın görüneceğini tahmin ediniz.**", "1. çark beyaza, 2. çark sarıya, 3. çark camgöbeğine (turkuaza) yakın görünür.", 3, "Her doğru tahmin 1 puandır; boya karışımına göre \"kahverengi\" yazan cevaba o çark için puan verilmez."),
  ("**2. çarkı beyaza yakın göstermek için yapılacak değişikliği nedeniyle yazınız.**", "2. çarka mavi bölüm eklenir. Çünkü kırmızı ile yeşile mavi katılınca üç ana ışık rengi tamamlanır.", 2, "Yalnız \"mavi eklenir\" diyen cevap 1 puan alır.")], "P41", "Öğrenci çarklardaki renkleri görselden okur.")
o("cozum_tasarlama", "zor", "Yıl sonu gösterisinde sahnenin ortasındaki sandalye önce beyaz, sonra sarı ışıkla aydınlatılacaktır. Beş spottan ikisi bozulmuştur ve yeni spot alınamamaktadır. Spotların gövde rengi, verdikleri ışığın rengidir.",
 [("**Çalışan spotlarla iki sahnenin nasıl aydınlatılacağını yazınız.**", "Beyaz sahne için kırmızı, yeşil ve mavi spotlar birlikte sandalyeye çevrilip yakılır. Sarı sahne için mavi spot kapatılır, kırmızı ile yeşil açık kalır.", 4, "Doğru aydınlatılan her sahne 2 puandır; spotların aynı yere çevrileceğini belirtmeyen cevaptan 1 puan düşülür."),
  ("**Mavi spot da bozulsaydı sahnelerden hangisinin yapılamayacağını gerekçesiyle belirleyiniz.**", "Beyaz sahne yapılamaz. Beyaz için üç ana ışık rengi gerekir, sarı için kırmızı ile yeşil yeterlidir.", 3, "Sahneyi doğru yazan 1, gerekçesini açıklayan 2 puan alır.")], "P42", "Öğrenci çalışan spotların renklerini görselden belirler.")
o("ters_tasarim", "kolay", "Bir öğrenci, ışıklı panoda kupa resmi oluşturacaktır. Panodaki her karede kırmızı, yeşil ve mavi üç küçük ışık vardır. Planda 1 numaralı kareler beyaz, 2 numaralılar sarı, 3 numaralılar siyah görünecektir.",
 [("**Her numaradaki karelerde hangi ışıkların yakılacağını yazınız.**", "1: kırmızı, yeşil ve mavi birlikte; 2: kırmızı ve yeşil; 3: hiçbiri.", 3, "Her numara için doğru yazılan ışıklar 1 puandır."),
  ("**Mavi ışıkların tümü bozulursa resmin zemininin nasıl görüneceğini açıklayınız.**", "Zemindeki 1 numaralı karelerde yalnız kırmızı ve yeşil ışık yanar, zemin sarı görünür. Kupa da sarı olduğu için zeminden ayırt edilemez.", 3, "Zeminin sarı görüneceğini yazan 1, nedenini kırmızı ile yeşilin birleşmesiyle açıklayan 2 puan alır; kupanın seçilememesi istenmese de kabul edilir.")], "P43", "Öğrenci zeminin, kupanın ve ayağın kare numaralarını plandan okur.")
o("iddia_sinama", "zor", "Resim yapmayı seven Alya, \"Kırmızı, yeşil ve mavi boyayı karıştırdım, siyaha yakın bir renk çıktı. Demek ki kırmızı, yeşil ve mavi ışık birleşince de siyah olur.\" diyor.",
 [("**Alya'nın çıkarımının doğru olup olmadığını gerekçesiyle değerlendiriniz.**", "Doğru değildir. Boyalar karışınca koyulaşır ama ışıklar birleşince aydınlık artar. Kırmızı, yeşil ve mavi ışık birleşince beyaz görünür.", 3, "Yalnız \"yanlıştır\" diyen cevap 1 puan; beyaz oluştuğunu yazıp boya ile ışık farkına değinmeyen cevap 2 puan alır."),
  ("**Alya'nın bunu kendisinin görebileceği kısa bir deney tarif ediniz.**", "Karanlık odada kırmızı, yeşil ve mavi fenerler beyaz bir kâğıdın aynı noktasına tutulur. Işıkların birleştiği yerin beyaz göründüğü gözlenir.", 3, "Üç ışığın kullanılması 1, aynı noktaya düşürülmesi 1, beklenen sonucun yazılması 1 puandır.")])
o("nedenini_aciklama", "kolay", "Bir trafik görevlisi, geceleyin sis içinde el fenerinin beyaz ışığını kullanıyor. Kızı ona \"Fenerin camı renksiz, ışığı da renksiz.\" diyor.",
 [("**Kızın \"ışığı da renksiz\" sözünü bilimsel olarak düzeltiniz.**", "Fenerin ışığı renksiz değil beyazdır; beyaz ışık bütün ışık renklerinin bileşiminden oluşur.", 2, "Işığın beyaz olduğunu yazıp renkleri içerdiğini belirtmeyen cevap 1 puan alır."),
  ("**Beyaz ışığın renklerine ayrıldığını gösteren günlük hayattan iki örnek yazınız.**", "Gökkuşağı, sabun köpüğündeki renkler, CD yüzeyindeki renkler, su dolu bardağın altındaki renkli lekeler (ikisi yeterlidir).", 2, "Her uygun örnek 1 puandır; boya kalemi, renkli lamba gibi örneklere puan verilmez.")])
o("arastirma_sorusu", "orta", "Ekin, farklı renk çarkları döndürürken bazılarının beyaza yakın, bazılarının ise sarı ya da pembe göründüğünü fark ediyor. Bu farkın nedenini araştırmak istiyor.",
 [("**Ekin'in gözlemine uygun, deneyle cevaplanabilecek bir araştırma sorusu yazınız.**", "\"Çarkta bulunan renkler, çark dönerken görünen rengi nasıl etkiler?\"", 2, "Yalnız çarktaki renkleri ya da yalnız görünen rengi içeren soru 1 puan alır."),
  ("**Bu soruyu cevaplamak için neyi değiştireceğinizi ve neleri aynı tutacağınızı yazınız.**", "Çarktaki renkler değiştirilir. Çarkın büyüklüğü, dönme hızı ve odanın aydınlığı aynı tutulur.", 3, "Değiştirilen özellik 1, aynı tutulan iki özelliğin her biri 1 puandır.")])
o("bilgi_transferi", "orta", "Bir mimar, beyaz ışık veren lambaların yerine; kırmızı, yeşil ve mavi küçük ışıklardan oluşan lambalar kullanıyor. Kumandayla bu küçük ışıkların her biri ayrı ayrı açılıp kapatılabiliyor.",
 [("**Bu lambayla elde edilebilecek dört farklı rengi, hangi ışıkların açık olacağıyla birlikte yazınız.**", "Örnek: üçü açık: beyaz; kırmızı ve yeşil açık: sarı; kırmızı ve mavi açık: macenta; yalnız yeşil açık: yeşil.", 4, "Işıklarıyla birlikte doğru yazılan her renk 1 puandır; yalnız renk adı yazan cevaplar toplam 1 puan alır."),
  ("**Böyle bir lambanın yalnız beyaz ışık veren lambaya göre bir üstünlüğünü açıklayınız.**", "Tek lambayla hem beyaz hem de renkli ışık elde edilir; odanın ışığı isteğe göre değiştirilebilir.", 2, "Üstünlüğü yazıp ışıkların açılıp kapanmasıyla ilişkilendirmeyen cevap 1 puan alır.")])
