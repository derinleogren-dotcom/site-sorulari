KOD="FB.6.4.6"; AD="Cisimlerin siyah, beyaz ve renkli görünmesini bilimsel olarak gözlemleyebilme"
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
# ---- bu kazanımın çizimleri (renkler hem boya hem yazıyla verilir)
RC = dict(kırmızı="#c0392b", yeşil="#2e8b57", mavi="#2b6cb0", beyaz="#777777")
RF = dict(kırmızı="#ef7b74", yeşil="#8fcf92", mavi="#82bdf0", beyaz="#ffffff", siyah="#444444")
def yuzeyler(liste, w=5.8, h=2.3, sutun=None):
    """liste: [(etiket, gelen renkler, yansıyan renkler)]; cisim sağdaki gri bloktur."""
    st = sutun or len(liste); sr = -(-len(liste) // st)
    def f(ax):
        ax.set_xlim(0, 5 * st); ax.set_ylim(-5.9 * sr, .5); ax.axis("off"); STL = dict(kırmızı="-", yeşil="--", mavi=":", beyaz="-")
        for i, (e, gel, yan) in enumerate(liste):
            x = 5 * (i % st) + .1; y = -5.9 * (i // st)
            ax.add_patch(Rectangle((x + 4.0, y - 4.6), .6, 4.6, fc="#bfc5cb", ec="#333")); ax.text(x, y - .15, "gelen", fontsize=9, style="italic", va="center"); ax.text(x, y - 2.75, "yansıyan", fontsize=9, style="italic", va="center")
            for j, c in enumerate(gel): yy = y - .8 - .62 * j; ax.text(x, yy, c, fontsize=9.3, va="center", weight="bold"); ax.annotate("", (x + 3.95, yy), (x + 1.75, yy), arrowprops=dict(arrowstyle="-|>", color=RC[c], lw=1.6, ls=STL[c]))
            for j, c in enumerate(yan): yy = y - 3.35 - .62 * j; ax.text(x, yy, c, fontsize=9.3, va="center", weight="bold"); ax.annotate("", (x + 1.75, yy), (x + 3.95, yy), arrowprops=dict(arrowstyle="-|>", color=RC[c], lw=1.6, ls=STL[c]))
            if not yan: ax.text(x, y - 3.35, "yok", fontsize=9.3, va="center")
            ax.text(x + 2.4, y - 5.2, e, fontsize=10.5, ha="center", va="center", weight="bold")
    return (f, (w, h))
def izgara(h, n, w=4.2, yk=2.6, no=False, bosluk=0):
    """Karelere renk adı yazılan ızgara."""
    m = -(-len(h) // n)
    def f(ax):
        ax.set_xlim(0, n); ax.set_ylim(m, 0); ax.axis("off")
        for i, c in enumerate(h):
            x, y = i % n, i // n; t = c.split()[-1]; ax.add_patch(Rectangle((x + bosluk, y + bosluk), 1 - 2 * bosluk, 1 - 2 * bosluk, fc=RF.get(t, "#fff"), ec="#333", lw=1.1)); ax.text(x + .5, y + .5, (f"{i+1}\n" if no else "") + c, fontsize=9.3, ha="center", va="center", color="white" if t == "siyah" else "#111")
    return (f, (w, yk))
def _gorme(ax):
    ax.set_xlim(0, 15); ax.set_ylim(-.3, 4.3); ax.axis("off")
    def k(a, b): ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color="#b9770e", lw=2))
    for i, e in enumerate("KLM"):
        x = 5 * i; ax.add_patch(Circle((x + .9, 3.5), .38, fc="#ffe48a", ec="#333")); ax.text(x + 1.45, 3.75, "lamba", fontsize=9)
        ax.add_patch(Rectangle((x + 1.9, .5), 1, .7, fc="#d5d8dc", ec="#333")); ax.text(x + 2.4, .22, "kitap", fontsize=9, ha="center", va="center")
        ax.add_patch(Ellipse((x + 4.1, 2.9), .85, .5, fc="white", ec="#333")); ax.add_patch(Circle((x + 4.1, 2.9), .15, fc="#333")); ax.text(x + 4.1, 3.35, "göz", fontsize=9, ha="center")
        a, b, c = (x + 1.15, 3.05), (x + 2.25, 1.28), (x + 3.8, 2.6)
        if e == "K": k(a, b); k((x + 2.55, 1.28), c)
        if e == "L": k(a, b); k(c, (x + 2.55, 1.28))
        if e == "M": k((x + 1.35, 3.4), (x + 3.6, 2.95)); k(c, (x + 2.55, 1.28))
        ax.text(x + 2.4, -.2, e, fontsize=11, ha="center", va="center", weight="bold")
def _serit(ax):
    S = [("kırmızı\nışıkta", ("kırmızı", "kırmızı", "siyah")), ("yeşil\nışıkta", ("siyah", "yeşil", "yeşil")), ("mavi\nışıkta", ("siyah", "mavi", "siyah"))]
    ax.set_xlim(-.85, 3); ax.set_ylim(3.7, -.02); ax.axis("off")
    for j, e in enumerate(("1. kalem", "2. kalem", "3. kalem")): ax.text(-.08, 1.1 + j, e, fontsize=9.5, ha="right", va="center", weight="bold")
    for i, (b, r) in enumerate(S):
        ax.text(i + .5, .27, b, fontsize=9.5, ha="center", va="center", weight="bold")
        for j, c in enumerate(r): ax.add_patch(Rectangle((i + .05, .65 + j), .9, .9, fc=RF.get(c, "#fff"), ec="#333")); ax.text(i + .5, 1.1 + j, c, fontsize=9.5, ha="center", va="center", color="white" if c == "siyah" else "#111")
def _esle(ax):
    ax.set_xlim(0, 10); ax.set_ylim(0, 3.4); ax.axis("off")
    for i, (a, b) in enumerate((("1. Beyaz önlük", "a. Işık renklerinin hepsini soğurur."), ("2. Siyah tahta silgisi", "b. Yalnız maviyi yansıtır."), ("3. Mavi defter kabı", "c. Işık renklerinin hepsini yansıtır."))):
        y = 2.8 - i * 1.1
        for x, u, t, c in ((.1, 3.6, a, "#eef4fa"), (4.7, 5.2, b, "#fdf4e3")): ax.add_patch(Rectangle((x, y - .36), u, .75, fc=c, ec="#555")); ax.text(x + .15, y, t, fontsize=9.4, va="center")
def _kutucuk(ax):
    ax.set_xlim(0, 3); ax.set_ylim(2, 0); ax.axis("off")
    for i, (a, c) in enumerate((("kiraz", "kırmızı"), ("çimen", "yeşil"), ("kar", "beyaz"), ("kömür", "siyah"), ("kiremit", "kırmızı"), ("bilye", "mavi"))):
        x, y = i % 3, i // 3; ax.add_patch(Rectangle((x + .04, y + .05), .92, .9, fc=RF[c], ec="#333")); ax.text(x + .12, y + .2, str(i + 1), fontsize=10.5, weight="bold", va="center", color="white" if c == "siyah" else "#111"); ax.text(x + .5, y + .55, f"{a}\n({c})", fontsize=9.6, ha="center", va="center", color="white" if c == "siyah" else "#111")
Y3 = ("kırmızı", "yeşil", "mavi")
CIZ.update({
 "P01": yuzeyler([("K", Y3, ("yeşil",)), ("L", Y3, Y3), ("M", Y3, ())]),
 "P03": tabl(["Kumaş", "Beyaz ışıkta", "Kırmızı ışıkta", "Yeşil ışıkta"], [["1", "beyaz", "kırmızı", "yeşil"], ["2", "kırmızı", "kırmızı", "siyah"], ["3", "yeşil", "yeşil", "yeşil"], ["4", "siyah", "siyah", "siyah"]]),
 "P05": cub(["kırmızı", "yeşil", "mavi"], [86, 7, 5], "Yansıtılan bölüm (%)", w=4.4, h=2.8, ust=100, renk=("#b9c4ce",)),
 "P08": (_gorme, (5.9, 2.1)),
 "P09": agac("Kırmızı ışıkta\nkırmızı mı görünüyor?", (("Yeşil ışıkta yeşil\nmi görünüyor?", ("1. cisim", "2. cisim")), ("Yeşil ışıkta yeşil\nmi görünüyor?", ("3. cisim", "4. cisim"))), w=5.9),
 "P12": kart("İki farklı düşünce", ["1. düşünce: Göz, cisimlere ışın gönderir. Işınlar\ncisme çarpınca cismi görürüz.", "2. düşünce (İbnülheysem): Cisimlerden gelen ışık\ngöze ulaşınca cismi görürüz."], w=5.2),
 "P13": (_kutucuk, (4.8, 2.4)),
 "P14": tabl(["Deneme", "Cisim", "Işığın rengi", "Görünen renk"], [["1", "yeşil küp", "beyaz", "yeşil"], ["2", "yeşil küp", "yeşil", "yeşil"], ["3", "yeşil küp", "kırmızı", "siyah"], ["4", "yeşil küp", "mavi", "siyah"]]),
 "P16": (_serit, (4.8, 3)),
 "P19": yuzeyler([("K", Y3, ("kırmızı", "mavi")), ("L", Y3, ("yeşil",)), ("M", Y3, Y3), ("N", ("yeşil",), Y3)], w=5, h=4, sutun=2),
 "P22": (_esle, (5.6, 2)),
 "P24": kart("Ilgın'ın gözlem raporu", ["1. Karanlık odada yalnız mavi ışığı yaktım.", "2. Beyaz kâğıt mavi, kırmızı kâğıt siyah göründü.", "3. Beyaz kâğıt mavi ışığı yansıttı.", "4. Kırmızı kâğıt da mavi ışığı yansıttı."], w=5),
 "P26": cub(["K duvarı", "L duvarı", "M duvarı"], [[91, 45, 4], [90, 46, 5], [92, 44, 4]], "Yansıtılan bölüm (%)", etik=["Kırmızı", "Yeşil", "Mavi"], w=5.4, h=3, ust=110, renk=("#ef7b74", "#8fcf92", "#82bdf0")),
 "P30": izgara(["kırmızı", "mavi", "beyaz", "kırmızı", "yeşil", "kırmızı", "siyah", "beyaz", "beyaz", "kırmızı", "mavi", "kırmızı"], 4, w=4.6, yk=2.3),
})
GEM.update({
 "P02": ("Two panels of the same child's bedroom seen from the same angle. Panel 1: the ceiling lamp is on; on a shelf stand a red toy bus, a green dinosaur and a blue ball, all in clear colours. Panel 2: the lamp is off and the window shutters are fully closed, so no light enters; this whole panel is one plain black rectangle in which nothing can be recognised. No people, no night light, no glowing objects.", ["lamba açık", "lamba kapalı, kepenk inik"]),
 "P04": ("A round flower bed in daylight seen from the front, containing exactly three kinds of flowers in clearly separated groups: at the left five red tulips, in the middle five white daisies with completely white petals and white centres, at the right five blue cornflowers. All stems and leaves are green. Behind the bed stands one garden spotlight on a pole, switched off. Plain white background, no people, no insects.", ["kırmızı lale", "beyaz papatya", "mavi peygamber çiçeği"]),
 "P06": ("One round no-entry road sign on a grey pole, front view, drawn large in daylight colours: the whole disc is plain red with one thick horizontal white bar across its centre and no writing. Next to it a street lamp with a green lamp housing, switched off. Flat plain background, no cars, no other signs.", ["levha: kırmızı zemin, beyaz şerit"]),
 "P07": ("Two panels showing the same shelf with the same four objects in the same order from left to right: a cup, an apple, a pear and a gift box. Panel 1, white light: the cup is white, the apple red, the pear green, the box blue. Panel 2, the shelf lit by one unknown coloured lamp: the cup looks plain red, the apple looks red, the pear looks black, the box looks black. The lamp itself is not shown in panel 2, only a hanging lamp cable leaving the picture at the top. Same shelf, same sizes.", ["beyaz, kırmızı, yeşil, mavi", "kırmızı, kırmızı, siyah, siyah"]),
 "P10": ("A single white rectangular greeting card lying flat, front view, on a light grey table. On the white card are drawn exactly two filled symbols of equal size: on the left half a plain red star, on the right half a plain green triangle. Nothing else on the card, no border pattern. Beside the card lies a torch with a red body, switched off.", ["kırmızı yıldız", "yeşil üçgen"]),
})
GEM.update({
 "P11": ("A toy shop window seen from the front in the evening. In the middle sits one large completely white plush rabbit with a black button nose. Above it hang three spotlights whose housings are red, green and blue, from left to right. Only the blue one (right) has thin light-ray outlines coming out toward the rabbit; the other two are switched off with no rays. The rabbit is drawn plain white so that the expected colour under the lamp is not given away. No people, no hands.", ["kapalı: kırmızı", "kapalı: yeşil", "açık: mavi"]),
 "P15": ("A school colour experiment with one clear mistake. On a table stands a large black cardboard box open at the front; inside it lies a red ball. A torch with a green body, switched on, points into the box from the left. Directly behind the table the classroom window curtain is wide open and strong white daylight falls through the window straight into the open box, shown by several thin parallel rays. The ceiling lamp above the table is switched on too. The ball is drawn plain red. No people.", []),
 "P17": ("Two panels showing the same butcher shop window with the same tray: three pieces of raw red meat at the left and one bunch of green parsley at the right. Panel 1: an ordinary white lamp hangs above the tray; the meat is medium red, the parsley is clearly green. Panel 2: a lamp with a red shade hangs above the tray; the meat looks bright uniform red, the parsley looks almost black. Same tray, same positions, no people, no price tags.", ["beyaz lamba", "kırmızı lamba"]),
 "P18": ("A close front view of one octave of a piano keyboard in daylight: exactly seven long white keys and exactly five shorter black keys in the correct piano pattern (two black keys, then three black keys). Thin arrows show light: a bundle of six thin parallel light rays comes from the upper left onto one white key and six rays leave it to the upper right; the same bundle of six rays reaches one black key and only one ray leaves it. No hands, no music notes, no letters.", []),
 "P21": ("A costume rack of a school theatre with exactly four hooded cloaks hanging side by side, front view, all the same cut and size: from left to right plain red, plain green, plain white, plain blue. To the right of the rack stands a plain black stage curtain, and above it one spotlight with a green housing, switched off. No people, no patterns on the cloaks.", ["kırmızı", "yeşil", "beyaz", "mavi"]),
 "P23": ("Still life on a table in daylight: one red apple with a single green leaf on its stem lies in a blue bowl; the bowl stands on a black tablecloth. The leaf is large and clearly visible. Four small unlit desk lamps stand in a row behind the table, their shades white, red, green and blue from left to right. No people, no other fruit.", ["elma: kırmızı, yaprak: yeşil, kâse: mavi, örtü: siyah"]),
 "P25": ("Two panels showing the same girl holding up the same knitted sweater in front of her. Panel 1: inside a clothes shop, all ceiling lamps have orange-red shades; the sweater, which is white, looks light red, and the white wall behind it also looks light red. Panel 2: outside the shop door in daylight; the sweater looks pure white, the wall behind is white too. Same pose, same sweater pattern, no writing on the shop, no price tag.", ["mağazada: kırmızımsı", "gün ışığında: beyaz"]),
 "P27": ("Top view of one quarter of a board-game board: four by four squares, alternating black and white, starting with a black square in the upper left corner. Exactly six round pieces lie on it: three plain red pieces and three plain white pieces. Two red pieces and one white piece lie on black squares; one red piece and two white pieces lie on white squares. Every piece has a thin outline. No crowns or marks on the pieces, no hands.", ["taşlar: kırmızı ve beyaz, kareler: siyah ve beyaz"]),
 "P28": ("Two open notebooks lying side by side, seen from above under a bright white lamp. Left notebook: white pages with five lines of black squiggle strokes that imitate handwriting, clearly visible. Right notebook: completely black pages, on which a hand with a black pen has just been writing; the strokes cannot be seen, the page looks plain black. The same black pen lies in both pictures. No real letters, only wavy strokes.", ["beyaz sayfa", "siyah sayfa"]),
 "P31": ("Four separate close-up pictures in one row, all in bright sunlight, each showing a single thing filling most of its frame. Star: a pile of black coal lumps. Triangle: a freshly fallen heap of white snow. Circle: one ripe red tomato. Square: one large green vine leaf. Marker symbol above each picture, thin frames, no people, no tools.", ["★ siyah kömür", "▲ beyaz kar", "● kırmızı domates", "■ yeşil yaprak"]),
})
q("model_okuma", "görselli", "KG3", "kolay", "Bir öğrenci K, L ve M cisimlerine kırmızı, yeşil ve mavi ışığı birlikte gönderiyor. Cisimlerden yansıyan ışıkları oklarla gösteriyor ve cisimlerin rengini yazmayı arkadaşına bırakıyor.\n\n**Şemaya göre K, L ve M hangi renkte görünür?**",
 ["K: yeşil — L: beyaz — M: siyah", "K: yeşil — L: siyah — M: beyaz", "K: kırmızı — L: beyaz — M: siyah", "K: siyah — L: beyaz — M: yeşil"],
 ["Hepsini yansıtan cismi siyah, hiçbirini yansıtmayan cismi beyaz sanır.", "K'nin soğurduğu kırmızıyı cismin rengi sayar; göze yalnız yeşil ışık ulaşır.", "Yalnız bir rengi yansıtan ile hiç yansıtmayan cismi karıştırır."],
 "Cisim, yansıttığı ışığın renginde görünür. K yalnız yeşili yansıtır, yeşil görünür. L üç rengi de yansıtır, beyaz görünür. M hiçbir rengi yansıtmaz, hepsini soğurur ve siyah görünür.", "P01", "Öğrenci cisimlerden yansıyan ışık renklerini yalnız şemadan okur.")
q("neden_sonuc", "görselli", "KG17", "kolay", "Atlas, odasındaki oyuncakların renklerini lamba açıkken kolayca sayıyor. Gece kepengi indirip lambayı kapatınca hiçbirini göremiyor.\n\n**Atlas'ın oyuncakların rengini görememesinin nedeni hangisidir?**",
 ["Oyuncaklardan gözüne yansıyan ışık olmaması", "Oyuncakların karanlıkta boyalarını yitirmesi", "Gözünden çıkan ışınların karanlıkta zayıflaması", "Oyuncakların karanlıkta kendi ışığını söndürmesi"],
 ["Boya karanlıkta değişmez; lamba açılınca aynı renkler yeniden görünür.", "Göz ışın yaymaz; görmek için cisimden göze ışık gelmesi gerekir.", "Oyuncaklar ışık kaynağı değildir; üzerlerine düşen ışığı yansıtır."],
 "Oyuncaklar kendiliğinden ışık yaymaz. Lamba açıkken üzerlerine düşen ışığı yansıtırlar ve bu ışık göze ulaşır. Lamba kapanıp kepenk inince odaya ışık girmez, yansıyacak ışık olmaz. Bu yüzden renkler görülmez.", "P02", "Öğrenci odanın ışıklı ve ışıksız görünüşünü görselden karşılaştırır.")
q("hata_bulma", "tablolu", "KG4", "orta", "Bir grup, dört kumaşı üç farklı ışıkta inceleyip gördüğü renkleri tabloya yazıyor. Tablo sınıfa sunulunca öğretmen bir hücrenin yanlış doldurulduğunu söylüyor.\n\n**Hangi gözlem yanlıştır ve doğrusu ne olmalıdır?**",
 ["3. kumaş kırmızı ışıkta siyah görünmelidir.", "1. kumaş kırmızı ışıkta beyaz görünmelidir.", "2. kumaş yeşil ışıkta kırmızı görünmelidir.", "4. kumaş yeşil ışıkta yeşil görünmelidir."],
 ["Beyaz kumaş gelen ışığı yansıtır; yalnız kırmızı ışık gelirse kırmızı görünür.", "Kırmızı kumaş yeşil ışığı soğurur; yansıtacak kırmızı ışık olmadığı için siyah görünür.", "Siyah kumaş yeşil ışığı da soğurur; hangi ışıkta olursa olsun siyah görünür."],
 "3. kumaş beyaz ışıkta yeşil göründüğüne göre yeşil ışığı yansıtır, diğerlerini soğurur. Kırmızı ışıkta yansıtacağı yeşil ışık bulunmaz ve kumaş siyah görünür. Tabloda ise \"yeşil\" yazılmıştır. Diğer kumaşların gözlemleri doğrudur.", "P03", "Öğrenci kumaşların üç ışıktaki renklerini tablodan okur.")
q("tahmin", "görselli", "KG5", "kolay", "Belediye bahçıvanı, çiçek tarhını gece aydınlatmak için yalnız kırmızı ışık veren bir projektör takıyor. Gündüz çiçeklerin hepsi kendi renginde görünmektedir.\n\n**Gece projektör yanınca çiçekler nasıl görünür?**",
 ["Lale ve papatya kırmızı, peygamber çiçeği siyah görünür.", "Lale kırmızı, papatya beyaz, peygamber çiçeği mavi görünür.", "Lale siyah, papatya kırmızı, peygamber çiçeği mavi görünür.", "Lale, papatya ve peygamber çiçeği kırmızı görünür."],
 ["Renklerin ışıktan etkilenmediğini sanır; gece çiçeklere yalnız kırmızı ışık düşer.", "Lale kırmızı ışığı yansıtır, siyah görünmez; mavi çiçek ise kırmızıyı soğurur.", "Mavi çiçeğin kırmızı ışığı yansıttığını düşünür; mavi çiçek onu soğurur."],
 "Kırmızı lale kırmızı ışığı yansıtır ve kırmızı görünür. Beyaz papatya gelen her ışığı yansıtır; yalnız kırmızı ışık geldiği için kırmızı görünür. Mavi peygamber çiçeği kırmızı ışığı soğurur, göze ışık gelmez ve siyah görünür.", "P04", "Öğrenci tarhtaki çiçeklerin renklerini görselden alır.")
q("grafik_okuma", "grafikli", "KG7", "orta", "Bir laboratuvarda beyaz ışık altındaki X kumaşının kırmızı, yeşil ve mavi ışığı ne kadar yansıttığı ölçülüyor. Kumaş daha sonra yalnız yeşil ışık bulunan bir odaya götürülüyor.\n\n**Grafiğe göre X kumaşı beyaz ışıkta ve yeşil ışıkta nasıl görünür?**",
 ["Beyaz ışıkta kırmızı, yeşil ışıkta siyaha yakın", "Beyaz ışıkta kırmızı, yeşil ışıkta yeşil", "Beyaz ışıkta siyaha yakın, yeşil ışıkta kırmızı", "Beyaz ışıkta beyaz, yeşil ışıkta yeşil"],
 ["Kumaşın gelen her ışığın rengini aldığını sanır; yeşilin yalnız %7'si yansır.", "Yeşil ışıkta kırmızı ışık yoktur; kumaş olmayan rengi yansıtamaz.", "Üç rengin de çok yansıdığını sanır; bu durum yalnız beyaz kumaşta görülür."],
 "Kumaş kırmızı ışığın %86'sını, yeşilin %7'sini, mavinin %5'ini yansıtır. Beyaz ışıkta göze en çok kırmızı ulaşır ve kumaş kırmızı görünür. Yeşil ışıkta ise gelen ışığın çoğu soğurulur, kumaş siyaha yakın görünür.", "P05", "Öğrenci yansıtma yüzdelerini grafikten okur.")
q("tahmin", "görselli", "KG15", "orta", "Bir sokakta çalışma nedeniyle geçici olarak yalnız yeşil ışık veren lambalar kullanılıyor. Gece sokağa giren bir sürücü, \"girişi olmayan yol\" levhasını bu lambaların altında görüyor.\n\n**Levha sürücüye nasıl görünür?**",
 ["Siyah zemin üzerinde yeşil şerit", "Kırmızı zemin üzerinde yeşil şerit", "Yeşil zemin üzerinde siyah şerit", "Siyah zemin üzerinde beyaz şerit"],
 ["Zeminin rengini koruduğunu sanır; kırmızı zemin yeşil ışığı soğurur.", "Zemin ile şeridi karıştırır; yeşil ışığı yansıtan bölüm beyaz şerittir.", "Beyaz şeridin rengini koruduğunu sanır; şeride yalnız yeşil ışık düşmektedir."],
 "Kırmızı zemin yalnız kırmızı ışığı yansıtır; yeşil ışığı soğurduğu için siyah görünür. Beyaz şerit üzerine gelen her ışığı yansıtır; yalnız yeşil ışık geldiği için yeşil görünür. Levha siyah zemin üzerinde yeşil şerit gibi görünür.", "P06", "Öğrenci levhanın zemin ve şerit renklerini görselden alır.")
q("cikarim", "görselli", "KG6", "orta", "Bir gece bekçisi, müze deposundaki rafı önce beyaz lambayla, sonra rengi bilinmeyen bir lambayla aydınlatıyor. Raftaki dört eşyanın iki ışıkta farklı göründüğünü fark ediyor.\n\n**İkinci lambanın ışığı hangi renktir?**",
 ["Kırmızı", "Yeşil", "Mavi", "Beyaz"],
 ["Yeşil ışıkta armut yeşil görünürdü; oysa siyah görünmüştür.", "Mavi ışıkta kutu mavi görünürdü; oysa siyah görünmüştür.", "Beyaz ışıkta dört eşya da ilk çizimdeki renginde görünürdü."],
 "Beyaz bardak gelen her ışığı yansıttığı için lambanın renginde görünür; bardak kırmızı görünmüştür. Kırmızı elmanın kırmızı, yeşil armut ile mavi kutunun siyah görünmesi de bunu doğrular. İkinci lamba kırmızı ışık vermektedir.", "P07", "Öğrenci dört eşyanın iki ışıktaki renklerini görselden karşılaştırır.")
q("temsil_degistirme", "görselli", "KG7", "kolay", "Üç öğrenci, lambayla aydınlanan bir kitabı nasıl gördüğümüzü oklarla anlatıyor. Oklar ışığın izlediği yolu göstermektedir.\n\n**Kitabın görülmesini hangi çizim doğru anlatır?**",
 ["Yalnız K", "Yalnız L", "Yalnız M", "K ve L"],
 ["L'de ikinci ok gözden kitaba gider; göz ışık yaymaz.", "M'de ışık lambadan doğrudan göze gelir, gözden de kitaba gider; kitaptan yansıma yoktur.", "L'de lambadan kitaba giden ok doğrudur ama gözden çıkan ok yanlıştır."],
 "Lambadan çıkan ışık kitaba çarpar, kitap bu ışığın bir bölümünü yansıtır ve yansıyan ışık göze gelir. Okların yönü lambadan kitaba, kitaptan göze olmalıdır. Bu sırayı yalnız K çizimi gösterir.", "P08", "Öğrenci okların yönünü yalnız çizimden okur.")
q("dallanmis_agac", "görselli", "KG15", "zor", "Dört cisim önce yalnız kırmızı, sonra yalnız yeşil ışıkta inceleniyor. Gözlemler ağaç şemasıyla ayrılıyor. Cisimlerin birinin beyaz, birinin kırmızı, birinin yeşil, birinin de mavi olduğu biliniyor.\n\n**Şemaya göre mavi olan hangisidir?**",
 ["1. cisim", "2. cisim", "3. cisim", "4. cisim"],
 ["İki ışıkta da gelen ışığın renginde görünür; böyle görünen cisim beyazdır.", "Kırmızı ışığı yansıtır, yeşili yansıtmaz; bu cisim kırmızıdır.", "Yalnız yeşil ışığı yansıtır; bu cisim yeşildir."],
 "Mavi cisim kırmızı ışığı da yeşil ışığı da soğurur. Bu yüzden iki soruya da \"Hayır\" cevabı verilir ve 4. cisme ulaşılır. 1. cisim beyaz, 2. cisim kırmızı, 3. cisim yeşildir.", "P09", "Öğrenci cisimlere ulaşan evet-hayır yollarını şemadan izler.", d=3)
q("cikarim", "görselli", "KG16", "zor", "Yaren, doğum günü için sürprizli bir kart hazırlıyor. Kartı karanlık odada, yalnız kırmızı ışık veren fenerle aydınlatınca kartta tek bir şekil seçilebiliyor.\n\n**Kırmızı ışıkta kart nasıl görünür?**",
 ["Kırmızı zeminde siyah üçgen seçilir, yıldız zeminden ayırt edilmez.", "Kırmızı zeminde siyah yıldız seçilir, üçgen zeminden ayırt edilmez.", "Beyaz zeminde kırmızı yıldız seçilir, üçgen zeminden ayırt edilmez.", "Siyah zeminde kırmızı yıldız seçilir, üçgen zeminden ayırt edilmez."],
 ["Şekilleri karıştırır; kırmızı yıldız kırmızı ışığı yansıtır, siyah görünmez.", "Kart zeminine yalnız kırmızı ışık düşer; beyaz zemin beyaz görünmez.", "Beyaz kart kırmızı ışığı yansıtır; zemin siyah değil kırmızı görünür."],
 "Beyaz kart kırmızı ışığı yansıtır ve kırmızı görünür. Kırmızı yıldız da kırmızı ışığı yansıttığı için zeminle aynı renktedir, seçilemez. Yeşil üçgen kırmızı ışığı soğurur ve siyah görünür. Seçilen tek şekil üçgendir.", "P10", "Öğrenci karttaki şekillerin ve zeminin renklerini görselden alır.")
q("tahmin", "görselli", "KG2", "kolay", "Oyuncakçının vitrinindeki peluş tavşan, üç spottan yalnız biriyle aydınlatılıyor. Tavşanın kürkü gün ışığında bembeyazdır.\n\n**Vitrine bakanlar tavşanın kürkünü ve burnunu hangi renkte görür?**",
 ["Kürk mavi, burun siyah", "Kürk beyaz, burun siyah", "Kürk mavi, burun mavi", "Kürk siyah, burun mavi"],
 ["Beyaz kürkün her ışıkta beyaz kaldığını sanır; ona yalnız mavi ışık düşer.", "Siyah burnun mavi ışığı yansıttığını düşünür; siyah, gelen ışığı soğurur.", "Beyaz ile siyahın davranışını ters çevirir; ışığı yansıtan beyaz kürktür."],
 "Yalnız mavi spot yanmaktadır. Beyaz kürk gelen her ışığı yansıttığı için mavi görünür. Siyah burun mavi ışığı soğurur, göze ışık göndermez ve siyah görünür.", "P11", "Öğrenci hangi spotun yandığını ve tavşanın renklerini görselden görür.")
q("gorus_degerlendirme", "görselli", "KG18", "kolay", "Yaklaşık bin yıl önce yaşayan İbnülheysem, görmeyi deneylerle açıklamıştır. Öğretmen onun düşüncesini daha eski bir düşünceyle yan yana yazıyor.\n\n**Hangi gözlem 1. düşünceyle açıklanamaz ama İbnülheysem'in düşüncesiyle açıklanır?**",
 ["Göz açık olduğu hâlde tamamen karanlık odada cisimlerin görülmemesi", "Göz kapalıyken aydınlık odadaki cisimlerin görülmemesi", "Aydınlık odadaki bir cismin iki kişi tarafından görülmesi", "Bir cismin rengini değiştirmek için boya kullanılması"],
 ["Göz kapalıyken iki düşünceye göre de görme olmaz; bu gözlem onları ayırmaz.", "İki düşünceyle de açıklanabilir; ışığın nereden geldiğini göstermez.", "Boyama cismin rengini değiştirir, görmenin nasıl olduğunu açıklamaz."],
 "Göz ışın gönderseydi karanlıkta da cisimleri görürdük. Karanlık odada göz açıkken hiçbir şey görülmez, çünkü cisimlerden göze ışık gelmez. Bu gözlem, İbnülheysem'in \"cisimden göze ışık gelir\" düşüncesine uyar.", "P12", "Öğrenci iki düşünceyi yalnız karttan okuyup karşılaştırır.")
q("yapilandirilmis_grid", "görselli", "KG8", "orta", "Öğretmen altı kutucuğa farklı varlıklar yazıyor ve gün ışığındaki renklerini ekliyor. Sınıf bu varlıkları yalnız mavi ışık altında düşünüyor.\n\n**Mavi ışıkta siyah görünenlerin kutucuk numaraları hangisidir?**",
 ["1, 2, 4 ve 5", "1, 2 ve 5", "Yalnız 4", "1, 2, 3 ve 5"],
 ["Kömürü unutur; siyah kömür mavi ışığı da soğurur ve siyah görünür.", "Yalnız siyah varlığın siyah görüneceğini sanır; kırmızı ve yeşil de maviyi soğurur.", "Karı siyah sayar, kömürü unutur; kar mavi ışığı yansıtıp mavi görünür."],
 "Kırmızı kiraz ve kiremit ile yeşil çimen mavi ışığı soğurur, siyah görünür. Siyah kömür de mavi ışığı soğurur. Beyaz kar ve mavi bilye ise mavi ışığı yansıtır ve mavi görünür. Siyah görünenler 1, 2, 4 ve 5'tir.", "P13", "Öğrenci varlıkların kutucuk numaralarını ve renklerini görselden okur.")
q("deney_degiskenleri", "tablolu", "KG11", "kolay", "Ayaz, karanlık bir kutunun içine koyduğu küpü farklı ışıklarla aydınlatıyor. Her denemede küpü aynı delikten inceliyor ve gördüğü rengi yazıyor.\n\n**Tabloya göre Ayaz'ın değiştirdiği ve gözlemlediği özellikler hangisidir?**",
 ["Değiştirdiği: ışığın rengi — Gözlemlediği: küpün görünen rengi", "Değiştirdiği: küpün görünen rengi — Gözlemlediği: ışığın rengi", "Değiştirdiği: küpün boyası — Gözlemlediği: küpün görünen rengi", "Değiştirdiği: ışığın rengi — Gözlemlediği: küpün büyüklüğü"],
 ["Neden ile sonucu ters çevirir; ışığın rengini Ayaz seçmiştir.", "Küp dört denemede de aynı yeşil küptür; boyası değiştirilmemiştir.", "Küpün büyüklüğüyle ilgili bir kayıt yoktur; tabloya görünen renk yazılmıştır."],
 "Tabloda cisim hep aynı yeşil küptür. Işığın rengi beyaz, yeşil, kırmızı ve mavi olarak değiştirilmiştir. Son sütunda her ışıkta küpün hangi renkte göründüğü kaydedilmiştir. Değiştirilen ışığın rengi, gözlemlenen küpün görünen rengidir.", "P14", "Öğrenci denemeler arasında neyin değiştiğini tablodan bulur.")
q("deney_tasarimi", "görselli", "KG4", "orta", "Utku, kırmızı topun yalnız yeşil ışıkta nasıl göründüğünü inceliyor. Topun siyah görünmesini beklerken top ona kırmızı görünüyor.\n\n**Utku beklediği sonucu görmek için düzenekte ne yapmalıdır?**",
 ["Kutuya beyaz ışık girmesini önlemelidir.", "Yeşil feneri kutuya daha çok yaklaştırmalıdır.", "Kırmızı topun yerine yeşil bir top koymalıdır.", "Siyah kutunun yerine beyaz bir kutu kullanmalıdır."],
 ["Fener yaklaşınca da pencereden gelen beyaz ışık topa düşmeyi sürdürür.", "Top değişirse kırmızı topun yeşil ışıkta nasıl göründüğü incelenemez.", "Beyaz kutu gelen ışığı topa yansıtır; dışarıdan giren beyaz ışık sorunu sürer."],
 "Top, açık perdeden gelen gün ışığını ve tavan lambasının ışığını da almaktadır. Beyaz ışığın içinde kırmızı bulunduğu için top onu yansıtıp kırmızı görünür. Perde ve lamba kapatılırsa topa yalnız yeşil ışık düşer, top siyah görünür.", "P15", "Öğrenci kutuya başka ışıkların da girdiğini görselden fark eder.")
q("cikarim", "görselli", "KG6", "zor", "Karanlık odada üç kalem sırayla kırmızı, yeşil ve mavi ışıkla aydınlatılıyor. Kalemlerin görünen renkleri bir çizelgeye işleniyor.\n\n**Kalemler gün ışığında hangi renkte görünür?**",
 ["1: kırmızı, 2: beyaz, 3: yeşil", "1: kırmızı, 2: siyah, 3: yeşil", "1: siyah, 2: beyaz, 3: mavi", "1: kırmızı, 2: mavi, 3: beyaz"],
 ["Her ışıkta o ışığın renginde görünen kalem siyah olamaz; siyah hiçbir ışığı yansıtmaz.", "1. kalem kırmızı ışığı, 3. kalem yeşil ışığı yansıtmıştır; siyah ve mavi değildirler.", "2. kalem yalnız maviyi değil, üç ışığı da yansıtmıştır; 3. kalem yalnız yeşili yansıtır."],
 "1. kalem yalnız kırmızı ışıkta renkli görünür, kırmızıdır. 2. kalem üç ışıkta da gelen ışığın renginde görünür; bütün renkleri yansıttığı için beyazdır. 3. kalem yalnız yeşil ışığı yansıtır, yeşildir.", "P16", "Öğrenci kalemlerin üç ışıktaki renklerini çizelgeden okur.")
q("gunluk_yasam", "uzun şıklı", "KG17", "orta", "Bir kasap, tezgâhın üzerine kırmızı ışık veren bir lamba takıyor. Müşterisi tepsideki etlerin eskisinden daha kırmızı, maydanozun ise neredeyse siyah göründüğünü söylüyor.\n\n**Kırmızı lambada maydanozun koyu görünmesinin nedeni nedir?**",
 ["Yeşil maydanoz kırmızı ışığı soğurur ve göze çok az ışık yansıtır.", "Yeşil maydanoz kırmızı ışığı yansıtır ve göze çok az ışık soğurur.", "Kırmızı lamba maydanozu ısıtarak yapraklarının rengini değiştirir.", "Kırmızı etler maydanozdan yansıyan yeşil ışığın hepsini soğurur."],
 ["Soğurma ile yansımayı yer değiştirir; maydanoz kırmızıyı yansıtsaydı kırmızı görünürdü.", "Beyaz lambada maydanoz yine yeşildir; yaprakların kendisi değişmemiştir.", "Kırmızı lambada yeşil ışık bulunmaz; etlerin soğuracağı yansımış yeşil ışık yoktur."],
 "Maydanoz yeşil görünür, çünkü yeşil ışığı yansıtır ve diğer renkleri soğurur. Kırmızı lambanın ışığında yeşil yoktur. Maydanoz gelen kırmızı ışığı soğurur, göze çok az ışık ulaşır ve koyu görünür.", "P17", "Öğrenci tepsinin iki ışıktaki görünüşünü görselden karşılaştırır.")
q("karsilastirma", "görselli", "KG1", "kolay", "Piyano kursunda öğretmen, bir beyaz ve bir siyah tuşa aynı miktarda ışık gönderildiğini gösteren bir çizim yapıyor. Çizgilerin her biri eşit miktarda ışığı temsil ediyor.\n\n**Çizime göre tuşların farklı görünmesinin nedeni nedir?**",
 ["Beyaz tuş ışığı yansıtır, siyah tuş ışığın çoğunu soğurur.", "Beyaz tuş ışığı soğurur, siyah tuş ışığın çoğunu yansıtır.", "Beyaz tuşa siyah tuştan daha çok ışık gelmektedir.", "Beyaz tuş ışık üretir, siyah tuş ışık üretmez."],
 ["Yansıyan çizgileri ters okur; siyah tuştan yalnız bir çizgi yansımaktadır.", "İki tuşa da altışar çizgi gelmektedir; gelen ışık eşittir.", "Tuşlar ışık kaynağı değildir; üzerlerine gelen ışıkla görülürler."],
 "Beyaz tuşa gelen altı çizginin altısı da yansır; göze bütün renkler ulaşır ve tuş beyaz görünür. Siyah tuşta altı çizgiden yalnız biri yansır, diğerleri soğurulur. Göze çok az ışık geldiği için tuş siyah görünür.", "P18", "Öğrenci tuşlardan yansıyan ışık miktarını görselden sayar.")
q("temsil_degistirme", "görselli", "KG7", "orta", "Bir öğrenci, gün ışığında yeşil görünen bir çam dalına kırmızı, yeşil ve mavi ışığın birlikte geldiğini düşünüyor. Dört arkadaşı bu durumu çizmeye çalışıyor.\n\n**Çam dalını hangi çizim doğru gösterir?**",
 ["K", "L", "M", "N"],
 ["Yeşili soğurup diğerlerini yansıtan bir yüzeydir; dal bu durumda yeşil görünmez.", "Üç rengi de yansıtan yüzey beyaz görünür, yeşil görünmez.", "Yüzeye yalnız yeşil gelirken üç renk yansımaktadır; cisim gelmeyen rengi yansıtamaz."],
 "Yeşil görünen cisim yeşil ışığı yansıtır, kırmızı ve maviyi soğurur. Üç renk gelip yalnız yeşilin yansıdığı çizim L'dir. K'de soğurulan ve yansıyan renkler ters çizilmiştir, M beyaz bir cismi anlatır.", "P19", "Öğrenci gelen ve yansıyan renkleri dört çizimden okur.", d=1)
q("karar_verme", "görselli", "KG8", "zor", "Okul oyununda bir karakterin sahnede kaybolmuş gibi görünmesi isteniyor. Sahnenin arkasında siyah perde vardır ve o anda yalnız yeşil ışık yanacaktır. Askıda farklı renkte dört pelerin bulunuyor.\n\n**Karakter hangi pelerinleri giyerse perdenin önünde seçilmesi zorlaşır?**",
 ["Kırmızı ya da mavi", "Yeşil ya da beyaz", "Yalnız yeşil", "Beyaz ya da mavi"],
 ["Bu pelerinler yeşil ışığı yansıtır; siyah perde önünde yeşil görünüp seçilir.", "Işıkla aynı renkteki pelerinin gizleneceğini sanır; perde siyahtır, pelerin yeşil parlar.", "Mavi pelerin siyah görünür ama beyaz pelerin yeşil ışığı yansıtır ve seçilir."],
 "Siyah perde önünde gizlenmek için pelerin de siyah görünmelidir. Kırmızı ve mavi pelerinler yeşil ışığı soğurur, siyah görünür. Yeşil ve beyaz pelerinler yeşil ışığı yansıttığı için perdeden ayırt edilir.", "P21", "Öğrenci askıdaki pelerin renklerini görselden alır.")
q("eslestirme", "görselli", "KG14", "kolay", "Öğretmen, sınıftaki üç eşya ile bu eşyaların ışık karşısındaki davranışını iki sütuna yazıyor. Öğrenciler sütunları gün ışığını düşünerek eşleştirecektir.\n\n**Doğru eşleştirme hangi seçenekte verilmiştir?**",
 ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c"],
 ["Beyaz ile siyahı ters eşleştirir; hepsini soğuran siyah, hepsini yansıtan beyazdır.", "Siyah silginin maviyi yansıttığını düşünür; yansıtsaydı mavi görünürdü.", "Beyaz önlüğün yalnız maviyi yansıttığını düşünür; o zaman önlük mavi görünürdü."],
 "Beyaz önlük bütün ışık renklerini yansıtır. Siyah silgi bütün ışık renklerini soğurur. Mavi defter kabı yalnız maviyi yansıtır, diğerlerini soğurur. Eşleştirme 1-c, 2-a, 3-b olur.", "P22", "Öğrenci eşleştirilecek numara ve harfleri görselden okur.")
q("karar_verme", "görselli", "KG13", "orta", "Bir fotoğrafçı, masadaki düzenlemenin fotoğrafını karanlık odada çekecektir. Fotoğrafta yalnız yaprağın renkli, geri kalan her şeyin siyah görünmesini istiyor. Dört lambadan yalnız birini yakacaktır.\n\n**Fotoğrafçı hangi lambayı seçmelidir?**",
 ["Yeşil", "Kırmızı", "Mavi", "Beyaz"],
 ["Kırmızı ışıkta elma kırmızı görünür, yaprak ise siyah olur.", "Mavi ışıkta kâse mavi görünür, yaprak ise siyah olur.", "Beyaz ışıkta elma, yaprak ve kâse kendi renginde görünür."],
 "Yaprak yeşil ışığı yansıtır. Yeşil lambada elma ve kâse gelen ışığı soğurur, siyah görünür. Siyah örtü de ışığı soğurur. Böylece yalnız yaprak yeşil görünür.", "P23", "Öğrenci düzenlemedeki eşyaların renklerini görselden alır.")
q("hata_bulma", "görselli", "KG4", "zor", "Ilgın, renkli ışık deneyini dört cümleyle anlatıyor. Gözlemlerini doğru yazmış ama açıklamalarının birinde yanılmıştır.\n\n**Ilgın'ın raporundaki yanlış cümle ve düzeltmesi hangisidir?**",
 ["4. cümle; kırmızı kâğıt mavi ışığı soğurmuştur.", "3. cümle; beyaz kâğıt mavi ışığı soğurmuştur.", "2. cümle; kırmızı kâğıt mavi ışıkta kırmızı görünür.", "1. cümle; deney aydınlık bir odada yapılmalıdır."],
 ["Beyaz kâğıt mavi görünmüştür; mavi ışığı soğursaydı siyah görünürdü.", "Odada kırmızı ışık yoktur; kırmızı kâğıt yansıtacak kırmızı ışık bulamaz.", "Aydınlık odada beyaz ışık da kâğıtlara düşer ve yalnız mavi ışığın etkisi görülmez."],
 "Kırmızı kâğıt siyah göründüğüne göre göze ışık yansıtmamıştır. Demek ki mavi ışığı soğurmuştur. 4. cümlede ise yansıttığı yazılmıştır; bu, 2. cümledeki gözlemle çelişir. Beyaz kâğıt mavi göründüğü için 3. cümle doğrudur.", "P24", "Öğrenci dört cümleyi yalnız rapordan okur.")
q("neden_sonuc", "görselli", "KG3", "orta", "Beliz, mağazada gördüğü kazağı alıp dışarı çıkınca renginin farklı olduğunu fark ediyor. Satıcı, kazağın aynı kazak olduğunu söylüyor.\n\n**Beliz'in gördüğü farkı hangi açıklama karşılar?**",
 ["Kazak beyazdır; mağazadaki kırmızımsı ışığı yansıttığı için öyle görünmüştür.", "Kazak kırmızıdır; gün ışığı kırmızı rengi içermediği için beyaz görünmüştür.", "Kazak beyazdır; mağazadaki kırmızımsı ışığı soğurduğu için öyle görünmüştür.", "Kazak kırmızıdır; dışarıda hızla soğuduğu için rengini kaybetmiştir."],
 ["Gün ışığı beyazdır, kırmızıyı da içerir; kazak kırmızı olsaydı dışarıda da kırmızı görünürdü.", "Işığı soğursaydı göze ışık gelmez, kazak koyu görünürdü.", "Kısa sürede soğumak kazağın rengini değiştirmez; değişen, üzerine düşen ışıktır."],
 "Kazak gün ışığında beyaz görünür; gelen bütün ışık renklerini yansıtır. Mağazada üzerine kırmızımsı ışık düşer, kazak bu ışığı yansıtır ve kırmızımsı görünür. Arkadaki beyaz duvarın da öyle görünmesi bunu destekler.", "P25", "Öğrenci kazağın ve duvarın iki ışıktaki rengini görselden görür.")
q("veri_yorumlama", "grafikli", "KG15", "zor", "Bir mimar, beyaz ışık altında üç duvarın yansıttığı ışığı ölçtürüyor. Duvarlardan biri beyaz, biri gri, biri siyah boyalıdır.\n\n**Grafiğe göre duvarların renkleri için hangi çıkarım doğrudur?**",
 ["L gridir; üç rengi birbirine yakın ama K'den daha az yansıtır.", "L beyazdır; üç rengi birbirine yakın oranda yansıtır.", "M beyazdır; üç rengin çoğunu soğurup azını yansıtır.", "K siyahtır; üç rengin çoğunu yansıtıp azını soğurur."],
 ["Yalnız oranların yakınlığına bakar; beyaz duvar ışığın çoğunu yansıtır, bu da K'dir.", "Işığın çoğunu soğuran yüzey beyaz değil, siyah görünür.", "Işığın çoğunu yansıtan yüzey siyah değil, beyaz görünür."],
 "K üç rengin yaklaşık %90'ını yansıtır, beyazdır. M yalnız %5 dolayını yansıtır, siyahtır. L üç rengi de yaklaşık %45 oranında yansıtır. Renkler dengeli ama daha az olduğu için L gri görünür.", "P26", "Öğrenci duvarların üç renkteki yansıtma oranlarını grafikten okur.")
q("tahmin", "görselli", "KG16", "zor", "Elektrik kesilince iki kardeş, oyunlarını yalnız kırmızı ışık veren bir fenerle sürdürmek istiyor. Tahtada kırmızı ve beyaz taşlar vardır.\n\n**Kırmızı ışıkta oynarken hangi sorunla karşılaşırlar?**",
 ["Taşların hepsi kırmızı görünür, iki takım ayırt edilemez.", "Taşların hepsi siyah görünür, iki takım ayırt edilemez.", "Kırmızı taşlar siyah görünür, siyah karelerde seçilemez.", "Beyaz taşlar siyah görünür, siyah karelerde seçilemez."],
 ["İki tür taş da kırmızı ışığı yansıtır; hiçbiri siyah görünmez.", "Kırmızı taş kırmızı ışığı soğurmaz, yansıtır; siyah karelerde kırmızı görünür.", "Beyaz taş gelen kırmızı ışığı yansıtır; siyah değil kırmızı görünür."],
 "Kırmızı taşlar kırmızı ışığı yansıtır. Beyaz taşlar her ışığı yansıttığı için kırmızı ışıkta kırmızı görünür. Böylece iki takımın taşları aynı renkte görünür ve karışır. Siyah kareler ise siyah kalır.", "P27", "Öğrenci taşların ve karelerin renklerini görselden alır.")
q("neden_sonuc", "görselli", "KG9", "kolay", "Rana, siyah kalemiyle önce beyaz, sonra siyah sayfaya yazıyor. İkinci sayfadaki yazıyı lamba yandığı hâlde okuyamıyor.\n\n**Siyah sayfadaki yazının seçilememesinin nedeni hangisidir?**",
 ["Yazının da sayfanın da gelen ışığın çoğunu soğurması", "Yazının da sayfanın da gelen ışığın çoğunu yansıtması", "Yazının ışığı soğurması, sayfanın ise yansıtması", "Lambanın siyah sayfaya hiç ışık gönderememesi"],
 ["Işığın çoğunu yansıtan yüzey beyaz ya da açık renkli görünür; sayfa siyahtır.", "Bu durum beyaz sayfada vardır; o sayfada yazı kolayca okunur.", "Lamba iki sayfayı da aydınlatır; siyah sayfa gelen ışığı soğurur."],
 "Bir yazıyı görmek için yazı ile zeminden göze farklı miktarda ışık gelmelidir. Beyaz sayfa ışığı yansıtır, siyah yazı soğurur ve yazı seçilir. Siyah sayfada ikisi de ışığın çoğunu soğurur, aralarında fark kalmaz.", "P28", "Öğrenci iki sayfada yazının seçilip seçilmediğini görselden görür.")
q("karsilastirma", "görselli", "KG13", "orta", "Halk eğitim kursunda yapılan bir mozaik, renkli camlarla değil boyalı taşlarla döşenmiştir. Mozaik karanlık salonda sırayla kırmızı, yeşil ve mavi ışıkla aydınlatılacaktır.\n\n**Hangi ışıkta en az sayıda taş siyah görünür ve bu sayı kaçtır?**",
 ["Kırmızı ışıkta, 4 taş", "Yeşil ışıkta, 8 taş", "Mavi ışıkta, 7 taş", "Kırmızı ışıkta, 3 taş"],
 ["Yeşil ışıkta yalnız 1 yeşil ve 3 beyaz taş seçilir; bu, en çok siyah taşın görüldüğü durumdur.", "Mavi ışıkta 2 mavi ve 3 beyaz taş seçilir; 7 taş siyah görünür, kırmızı ışıkta bu sayı daha azdır.", "Siyah taşı saymaz; mavi ve yeşil taşlarla birlikte siyah taş da siyah görünür."],
 "Mozaikte 5 kırmızı, 3 beyaz, 2 mavi, 1 yeşil ve 1 siyah taş vardır. Kırmızı ışıkta 5 kırmızı ile 3 beyaz taş seçilir, 4 taş siyah görünür. Yeşil ışıkta 8, mavi ışıkta 7 taş siyah görünür. En az sayı 4'tür.", "P30", "Öğrenci mozaikteki her renkten kaç taş olduğunu görselden sayar.")
q("siniflandirma", "görselli", "KG1", "kolay", "Güneşli bir günde dört varlığın yakından çizimi yapılıyor. Bir öğrenci bunlardan birinin, üzerine gelen bütün ışık renklerini yansıttığını söylüyor.\n\n**Öğrencinin sözünü ettiği varlık hangi işaretle gösterilmiştir?**",
 ["Üçgen", "Yıldız", "Daire", "Kare"],
 ["Kömür gelen ışık renklerinin çoğunu soğurur; bu yüzden siyah görünür.", "Domates kırmızıyı yansıtır, diğer renkleri soğurur.", "Yaprak yeşili yansıtır, diğer renkleri soğurur."],
 "Bütün ışık renklerini yansıtan varlık beyaz görünür. Üçgenle gösterilen kar beyazdır. Kömür renkleri soğurduğu için siyah, domates kırmızıyı yansıttığı için kırmızı, yaprak yeşili yansıttığı için yeşil görünür.", "P31", "Öğrenci işaretlerin hangi varlığa ait olduğunu görselden bulur.")
CIZ.update({
 "P20": yuzeyler([("K", ("kırmızı", "mavi"), ("kırmızı", "mavi")), ("L", ("kırmızı", "mavi"), ("mavi",)), ("M", ("kırmızı", "mavi"), ())]),
 "P32": tabl(["Cisim ve ışık", "Alara'nın tahmini", "Gözlem"], [["beyaz bardak, yeşil ışık", "yeşil", "yeşil"], ["kırmızı biber, mavi ışık", "mor", "siyah"], ["mavi kapak, kırmızı ışık", "siyah", "siyah"], ["siyah kutu, yeşil ışık", "yeşil", "siyah"]], w=5.7),
})
GEM.update({
 "P29": ("A dark country road at night seen from the driver's seat of a car, with the headlights on; the white light cone covers the right roadside evenly. Three pedestrians of equal size walk in single file on the right edge inside the light cone, all at the same distance from each other and seen from behind. The first wears a completely black coat and trousers and is hardly distinguishable from the dark background, the second wears a dark navy-blue coat and is only slightly visible, the third wears a completely white coat and trousers and stands out clearly. No other cars, no street lamps, no reflective strips, no faces.", ["siyah giysi", "lacivert giysi", "beyaz giysi"]),
})
q("yorum_sinirlama", "görselli", "KG9", "zor", "Bir araştırmacı üç cisme yalnız kırmızı ve mavi ışık gönderiyor. Yeşil ışık hiç kullanılmıyor. Araştırmacı yansıyan ışıklara bakarak cisimlerin gün ışığındaki renklerini tartışıyor.\n\n**Şemaya göre aşağıdaki yargılardan hangisine ulaşılabilir?**",
 ["M cismi gün ışığında yeşil ya da siyah görünebilir.", "M cismi gün ışığında kesinlikle siyah görünür.", "K cismi gün ışığında kesinlikle siyah görünür.", "L cismi gün ışığında kırmızı ya da beyaz görünebilir."],
 ["Yeşil ışığın denenmediğini unutur; M yeşili yansıtıyorsa yeşil görünür.", "K gelen iki rengi de yansıtmıştır; ışık yansıtan cisim siyah görünmez.", "L kırmızı ışığı soğurmuştur; kırmızı ya da beyaz cisim kırmızı ışığı yansıtırdı."],
 "M kırmızı ve maviyi soğurur ama yeşil ışıkta ne yapacağı denenmemiştir. Yeşili de soğuruyorsa siyah, yansıtıyorsa yeşil görünür. L kırmızıyı soğurduğu için kırmızı ya da beyaz olamaz. K ışık yansıttığı için siyah değildir.", "P20", "Öğrenci cisimlerin hangi ışıkları yansıttığını şemadan okur.")
q("karar_verme", "görselli", "KG8", "kolay", "Trafik polisi, gece yolda yürüyenlerin giysi seçimi için okulda eğitim veriyor. Eğitimde sürücünün gözünden çizilmiş bir gece yolu gösteriyor.\n\n**Sürücünün en kolay fark ettiği yaya hangisidir ve bunun nedeni nedir?**",
 ["Beyaz giysili; far ışığının çoğunu yansıtır.", "Siyah giysili; far ışığının çoğunu soğurur.", "Lacivert giysili; far ışığının çoğunu yansıtır.", "Beyaz giysili; karanlıkta kendi ışığını yayar."],
 ["Soğurulan ışık sürücünün gözüne ulaşmaz; siyah giysili yaya zor seçilir.", "Lacivert giysi far ışığının çoğunu soğurur; çizimde de zor seçilmektedir.", "Yaya doğrudur ama giysi ışık yaymaz, farın ışığını yansıtır."],
 "Üç yayaya da aynı far ışığı düşer. Beyaz giysi bütün ışık renklerini yansıttığı için sürücünün gözüne en çok ışık ondan gelir. Siyah ve lacivert giysiler ışığın çoğunu soğurur, bu yüzden zor görülür.", "P29", "Öğrenci yayaların giysi renklerini ve seçilme durumunu görselden görür.")
q("tahmin_gozlem", "tablolu", "KG10", "orta", "Alara, karanlık odadaki gözlemden önce tahminlerini, sonra gördüklerini yazıyor. Öğretmen, yanlış çıkan tahminlerin ortak nedenini soruyor.\n\n**Alara'nın yanılmasına yol açan düşünce hangisidir?**",
 ["Her cismin, üzerine düşen ışığın rengini kendine kattığını düşünmesi", "Beyaz cisimlerin, üzerine düşen ışığın renginde göründüğünü düşünmesi", "Mavi cisimlerin, kırmızı ışıkta siyah göründüğünü düşünmesi", "Cisimlerin, ışık olmadan da renkli göründüğünü düşünmesi"],
 ["Beyaz bardak tahmini doğru çıkmıştır; bu düşünce yanılmasına yol açmamıştır.", "Mavi kapak tahmini doğru çıkmıştır; gözlem de siyahtır.", "Her denemede bir ışık yanmaktadır; tabloda ışıksız ortam bulunmaz."],
 "Yanlış tahminler kırmızı biber ile siyah kutudadır. Alara biberin rengi ile mavi ışığın karışıp mor, siyah kutunun da yeşil görüneceğini sanmıştır. Oysa kırmızı biber mavi ışığı, siyah kutu yeşil ışığı soğurur; ikisi de siyah görünür.", "P32", "Öğrenci tahminlerle gözlemleri tabloda karşılaştırır.")
q("oncul_degerlendirme", "öncüllü", "KG2", "kolay", "Çağan, masasının üstündeki kırmızı kalemliğe bakıyor. Oda beyaz ışık veren bir lambayla aydınlanıyor.\n\nI. Lambanın ışığında kırmızı renk de vardır.\nII. Kalemlik kırmızı ışığı yansıtır.\nIII. Kalemlik yeşil ve mavi ışığı büyük ölçüde soğurur.\n\n**Kalemliğin kırmızı görünmesiyle ilgili ifadelerden hangileri doğrudur?**",
 ["Yalnız II", "I ve II", "II ve III", "I, II ve III"],
 ["Beyaz ışığın kırmızıyı içerdiğini ve diğer renklerin soğurulduğunu atlar.", "Yeşil ve mavi de yansısaydı kalemliğin beyaz görüneceğini düşünmez.", "Beyaz ışık kırmızıyı içermeseydi kalemlik kırmızı ışık yansıtamazdı; I de doğrudur."],
 "I doğrudur: beyaz ışık bütün ışık renklerini içerir. II doğrudur: kırmızı görünen cisim kırmızı ışığı yansıtır. III doğrudur: yeşil ve mavi ışık soğurulduğu için göze yalnız kırmızı ulaşır.", d=3)
q("neden_sonuc", "bağlam", "KG17", "kolay", "Mardin'de eski bir taş atölyesini gezen turistler, siyah bazalttan yapılmış bir havan görüyor. Rehber, \"Bu taş, üzerine gelen ışık renklerinin neredeyse hepsine aynı şeyi yapar.\" diyor.\n\n**Rehberin sözünü ettiği durum hangisidir?**",
 ["Taşın bütün ışık renklerini soğurması", "Taşın bütün ışık renklerini yansıtması", "Taşın bütün ışık renklerini geçirmesi", "Taşın yalnız siyah ışığı yansıtması"],
 ["Bütün renkleri yansıtan cisim beyaz görünür; bazalt havan siyahtır.", "Taş saydam değildir; ışık içinden geçip arkaya ulaşmaz.", "Siyah renkte bir ışık yoktur; siyah, göze ışık gelmemesiyle algılanır."],
 "Siyah görünen cisimler üzerlerine gelen ışık renklerinin neredeyse hepsini soğurur. Göze çok az ışık yansıdığı için cisim siyah algılanır. Bazalt havanın siyah görünmesinin nedeni de budur.")
q("varsayim", "bağlam", "KG5", "kolay", "Gelincik tarlasında gün ışığında çiçekler kırmızı, yapraklar yeşil görünüyor. Bir yazar, hikâyesinde Güneş'in bir günlüğüne yalnız yeşil ışık gönderdiğini hayal ediyor.\n\n**Hikâyedeki o günde tarla nasıl görünürdü?**",
 ["Çiçekler siyah, yapraklar yeşil", "Çiçekler kırmızı, yapraklar yeşil", "Çiçekler yeşil, yapraklar siyah", "Çiçekler yeşil, yapraklar yeşil"],
 ["Çiçeklerin rengini koruduğunu sanır; yansıtacakları kırmızı ışık yoktur.", "Işıkla aynı renkteki yaprakların siyah olacağını düşünür; yapraklar yeşili yansıtır.", "Kırmızı çiçeğin yeşil ışığı yansıttığını sanır; çiçek yeşil ışığı soğurur."],
 "Yeşil yapraklar yeşil ışığı yansıtır ve yeşil görünür. Kırmızı gelincikler yeşil ışığı soğurur. Gelen ışıkta kırmızı bulunmadığı için yansıtacakları ışık kalmaz ve çiçekler siyah görünürdü.")
q("dogru_yanlis", "bağlam", "KG10", "kolay", "Bir radyo programında çocuklara renklerle ilgili üç cümle okunuyor. Çocuklar doğru cümleye \"D\", yanlış cümleye \"Y\" diyecektir.\n\n(  ) Beyaz cisimler bütün ışık renklerini yansıtır.\n(  ) Yeşil cisimler yalnız yeşil ışığı soğurur.\n(  ) Cisimlerin görünen rengi, üzerlerine düşen ışığa göre değişebilir.\n\n**Doğru cevap sıralaması hangisidir?**",
 ["D, Y, D", "D, D, D", "Y, D, D", "D, Y, Y"],
 ["Cismin göründüğü rengi soğurduğunu sanır; yeşil cisim yeşil ışığı yansıtır.", "Beyaz ile siyahı karıştırır; bütün renkleri soğuran siyah cisimdir.", "Rengin hiç değişmediğini sanır; beyaz kâğıt mavi ışıkta mavi görünür."],
 "Birinci cümle doğrudur; beyaz cisim bütün renkleri yansıtır. İkinci cümle yanlıştır; yeşil cisim yeşili yansıtır, diğer renkleri soğurur. Üçüncü cümle doğrudur; aynı cisim farklı ışıklarda farklı renkte görünebilir.")
q("kavram", "bağlam", "KG14", "kolay", "Gün ışığında mavi görünen bir cisim düşünülüyor.\n\n**Bu cismin mavi görünmesini sağlayan olay hangisidir?**",
 ["Mavi ışığı yansıtıp diğer renkleri soğurması", "Mavi ışığı soğurup diğer renkleri yansıtması", "Bütün ışık renklerini aynı oranda yansıtması", "Gün ışığını içinde maviye dönüştürmesi"],
 ["Göze soğurulan değil, yansıyan ışık ulaşır; cisim yansıttığı renkte görünür.", "Bütün renkleri yansıtan cisim beyaz görünür, mavi görünmez.", "Cisim ışığın rengini dönüştürmez; gün ışığında mavi zaten vardır."],
 "Gün ışığı bütün renkleri içerir. Mavi cisim bu renklerden maviyi yansıtır, diğerlerini büyük ölçüde soğurur. Göze mavi ışık ulaştığı için cisim mavi görünür.", baglam=False)
q("gunluk_yasam", "uzun şıklı", "KG18", "orta", "Bir gözlükçü, vitrindeki siyah ve beyaz çerçeveleri aynı beyaz ışıkla aydınlatıyor. Müşterisi \"İki çerçeveye de aynı ışık düşüyor, neden biri siyah?\" diye soruyor.\n\n**Gözlükçünün hangi cevabı bilimsel olarak doğrudur?**",
 ["Siyah çerçeve gelen renkleri soğurur, beyaz çerçeve ise hepsini yansıtır.", "Siyah çerçeve gelen renkleri yansıtır, beyaz çerçeve ise hepsini soğurur.", "Siyah çerçeve ışığı geri çevirir, beyaz çerçeve ise ışığı içinden geçirir.", "Siyah çerçeve siyah ışık yayar, beyaz çerçeve ise beyaz ışık yayar."],
 ["İki davranışı ters söyler; bütün renkleri yansıtan çerçeve beyaz görünür.", "Işığı geri çevirmek yansıtmaktır; siyah cisim ışığın azını yansıtır.", "Çerçeveler ışık kaynağı değildir; üzerlerine düşen ışıkla görünür."],
 "İki çerçeveye de bütün ışık renkleri gelir. Beyaz çerçeve bu renklerin hepsini yansıtır, göze hepsi ulaşır. Siyah çerçeve renklerin neredeyse hepsini soğurur, göze çok az ışık gelir. Farkı oluşturan, yansıyan ışıktır.")
q("oncul_degerlendirme", "öncüllü", "KG15", "orta", "Yalnız mavi ışık veren lambayla aydınlatılan bir odada beyaz havlu, kırmızı sabunluk ve mavi diş fırçası bulunuyor.\n\nI. Havlu ile diş fırçası aynı renkte görünür.\nII. Sabunluk siyah görünür.\nIII. Havlu beyaz görünür.\n\n**Bu oda için yazılanlardan hangileri doğrudur?**",
 ["Yalnız II", "I ve II", "II ve III", "I, II ve III"],
 ["Beyaz havlunun mavi ışıkta mavi göründüğünü, yani fırçayla aynı renkte olduğunu atlar.", "Havluya yalnız mavi ışık düşer; yansıttığı ışık da mavidir, beyaz görünmez.", "I ile III birlikte doğru olamaz; havlu hem mavi hem beyaz görünemez."],
 "Beyaz havlu gelen mavi ışığı yansıtır, mavi görünür. Mavi diş fırçası da maviyi yansıtır; I doğrudur. Kırmızı sabunluk mavi ışığı soğurup siyah görünür; II doğrudur. Havlu mavi göründüğü için III yanlıştır.", d=1)
q("bilgi_yeterliligi", "bağlam", "KG9", "orta", "Sahne arkasında yalnız kırmızı ışık yanıyor. Kostüm görevlisi Hale, askıda siyah görünen bir şal buluyor. Şalın gün ışığında hangi renkte olduğunu bilmek istiyor.\n\n**Hale şalın rengini anlamak için ne yapmalıdır?**",
 ["Şala beyaz ışık altında bakmalıdır.", "Şala daha parlak kırmızı ışıkta bakmalıdır.", "Şalı tartıp diğer şallarla karşılaştırmalıdır.", "Şala bakmadan siyah olduğunu yazmalıdır."],
 ["Kırmızı ışık parlaklaşsa da mavi, yeşil ve siyah şallar yine siyah görünür.", "Şalın ağırlığı hangi ışık renklerini yansıttığını göstermez.", "Mavi ya da yeşil şal da kırmızı ışıkta siyah görünür; şal siyah olmayabilir."],
 "Kırmızı ışıkta siyah görünen şal; siyah, mavi ya da yeşil olabilir. Bu şalların hepsi kırmızı ışığı soğurur. Beyaz ışık bütün renkleri içerdiği için şal kendi yansıttığı renkte görünür ve rengi anlaşılır.")
q("hipotez_sinama", "bağlam", "KG11", "orta", "Doruk'un hipotezi şudur: \"Bir cismin görünen rengi, üzerine düşen ışığın rengine bağlıdır.\" Doruk'un karanlık bir kutusu, renkli fenerleri ve farklı renkte küpleri vardır.\n\n**Doruk hipotezini sınamak için hangi yolu izlemelidir?**",
 ["Aynı küpü sırayla farklı renkte ışıklarla aydınlatmalıdır.", "Farklı renkte küpleri aynı beyaz ışıkla aydınlatmalıdır.", "Her küpü farklı renkte bir ışıkla aydınlatmalıdır.", "Aynı küpü sırayla farklı kutularda aydınlatmalıdır."],
 ["Burada küpün rengi değişir, ışık değişmez; ışığın etkisi görülmez.", "Küp ile ışık birlikte değişir; farkın hangisinden geldiği anlaşılmaz.", "Işığın rengi değiştirilmediği için hipotezdeki neden sınanmaz."],
 "Hipotezde etkisi araştırılan özellik ışığın rengidir. Bu yüzden yalnız ışığın rengi değiştirilmeli, küp ve kutu aynı kalmalıdır. Aynı küp farklı ışıklarda farklı görünürse hipotez desteklenir.")
q("surec_siralama", "uzun şıklı", "KG17", "zor", "Gün ışığı alan mutfakta bir dilim karpuza bakan Eylül, kırmızı bölümü nasıl gördüğünü adım adım anlatmak istiyor.\n\n**Olayların doğru sırası hangi seçenekte verilmiştir?**",
 ["Karpuza bütün renkler gelir, kırmızı dışındakiler soğurulur, kırmızı göze ulaşır.", "Karpuza yalnız kırmızı gelir, kırmızı soğurulur, diğer renkler göze ulaşır.", "Gözden karpuza ışık gider, kırmızı soğurulur, kırmızı renk göze geri döner.", "Karpuza bütün renkler gelir, yalnız kırmızı soğurulur, diğerleri göze ulaşır."],
 ["Gün ışığında yalnız kırmızı değil bütün renkler vardır; kırmızı da soğurulmaz.", "Göz ışık göndermez; ışık pencereden gelip karpuza çarpar.", "Kırmızı soğurulsaydı göze kırmızı ulaşmaz, karpuz kırmızı görünmezdi."],
 "Gün ışığı bütün ışık renklerini karpuza taşır. Karpuzun kırmızı bölümü yeşil ve mavi gibi renkleri soğurur, kırmızıyı yansıtır. Yansıyan kırmızı ışık Eylül'ün gözüne ulaşır ve o bölüm kırmızı görünür.")
q("genelleme_sinama", "bağlam", "KG10", "zor", "Serkan, yeşil ışıkta yeşil görünen iki kâğıt inceliyor ve \"Yeşil ışıkta yeşil görünen her kâğıt, gün ışığında da yeşildir.\" sonucuna varıyor.\n\n**Hangi kâğıt Serkan'ın genellemesini çürütür?**",
 ["Gün ışığında beyaz görünen kâğıt", "Gün ışığında siyah görünen kâğıt", "Gün ışığında kırmızı görünen kâğıt", "Gün ışığında yeşil görünen kâğıt"],
 ["Siyah kâğıt yeşil ışıkta siyah görünür; genellemenin anlattığı duruma girmez.", "Kırmızı kâğıt yeşil ışıkta siyah görünür; yeşil görünmediği için örnek olmaz.", "Bu kâğıt genellemeye uyar; onu çürütmek yerine destekler."],
 "Genellemeyi çürütmek için yeşil ışıkta yeşil görünen ama gün ışığında yeşil olmayan bir kâğıt gerekir. Beyaz kâğıt gelen yeşil ışığı yansıtır ve yeşil görünür. Gün ışığında ise beyazdır. Bu yüzden beyaz kâğıt aykırı örnektir.")
q("cikarim", "bağlam", "KG13", "zor", "Bir kutuda biri beyaz, biri kırmızı, biri yeşil, biri siyah dört düğme vardır. Berna düğmelerin renklerini, karanlık odada tek tek yaktığı kırmızı ve yeşil fenerlerle bulmak istiyor.\n\n**Berna dört düğmenin rengini kesin olarak bulmak için ne yapmalıdır?**",
 ["Düğmelere hem yalnız kırmızı hem yalnız yeşil ışıkta bakmalıdır.", "Düğmelere yalnız kırmızı ışıkta bir kez bakması yeterlidir.", "Düğmelere yalnız yeşil ışıkta bir kez bakması yeterlidir.", "Düğmelere fenerleri kapatıp karanlıkta da bakmalıdır."],
 ["Kırmızı ışıkta beyaz ile kırmızı aynı, yeşil ile siyah aynı görünür.", "Yeşil ışıkta beyaz ile yeşil aynı, kırmızı ile siyah aynı görünür.", "Karanlıkta hiçbir düğme görünmez; bu bakış yeni bilgi vermez."],
 "Kırmızı ışıkta beyaz ve kırmızı düğme kırmızı, diğerleri siyah görünür. Yeşil ışıkta beyaz ve yeşil düğme yeşil, diğerleri siyah görünür. İki ışıkta da renkli görünen beyaz, hiçbirinde görünmeyen siyahtır. İki gözlem birlikte dört rengi ayırır.")
q("gorus_degerlendirme", "bağlam", "KG18", "zor", "Mavi bir şapka kırmızı ışıkta siyah görünüyor. Üç arkadaş nedenini tartışıyor.\nCansu: \"Kırmızı ışık şapkanın mavi boyasını siyaha çevirdi.\"\nTaha: \"Şapka gelen kırmızı ışığı soğurdu, göze ışık ulaşmadı.\"\nEsma: \"Şapkaya mavi ışık gelseydi mavi görünürdü.\"\n\n**Şapka beyaz ışığa çıkarılınca yeniden mavi göründüğüne göre hangi görüşler doğrudur?**",
 ["Taha ve Esma", "Yalnız Taha", "Cansu ve Esma", "Cansu ve Taha"],
 ["Esma'nın görüşünü atlar; mavi şapka mavi ışığı yansıtır ve mavi görünür.", "Boya değişseydi şapka beyaz ışıkta yeniden mavi görünmezdi; Cansu yanılır.", "Şapkanın boyası değişmemiştir; Cansu'nun görüşü son gözlemle çelişir."],
 "Şapka beyaz ışıkta yeniden mavi göründüğüne göre boyası değişmemiştir; Cansu yanılır. Mavi şapka kırmızı ışığı soğurur ve siyah görünür; Taha doğru söyler. Mavi ışık gelseydi onu yansıtıp mavi görünürdü; Esma da doğru söyler.")
q("tasarim", "bağlam", "KG8", "zor", "Bir müze, beyaz duvara iki katmanlı bir yazı hazırlatacaktır. Karanlık salonda kırmızı ışık yanınca yalnız birinci yazı, yeşil ışık yanınca yalnız ikinci yazı siyah olarak okunmalıdır.\n\n**Yazılar hangi renkte boyanmalıdır?**",
 ["Birinci yazı yeşil, ikinci yazı kırmızı", "Birinci yazı kırmızı, ikinci yazı yeşil", "Birinci yazı siyah, ikinci yazı beyaz", "Birinci yazı mavi, ikinci yazı siyah"],
 ["Yazının kendi rengindeki ışıkta okunacağını sanır; o yazı duvarla aynı görünür.", "Siyah yazı iki ışıkta da okunur, beyaz yazı ise hiçbir ışıkta duvardan ayrılmaz.", "Mavi ve siyah yazılar iki ışıkta da siyah görünür; ikisi birden okunur."],
 "Beyaz duvar kırmızı ışıkta kırmızı görünür. Kırmızı yazı duvarla aynı görünüp kaybolur, yeşil yazı ise siyah görünür. Yeşil ışıkta durum tersine döner: yeşil yazı kaybolur, kırmızı yazı siyah görünür. Bu yüzden birinci yazı yeşil, ikinci yazı kırmızı olmalıdır.")
q("oncul_degerlendirme", "öncüllü", "KG5", "zor", "Yalnız yeşil ışıkla aydınlanan bir serada kırmızı domatesler, yeşil yapraklar ve beyaz saksılar bulunuyor. Bakıcı, tavana bir de kırmızı lamba takıp iki lambayı birlikte yakıyor.\n\nI. Domatesler siyah görünürken kırmızı görünmeye başlar.\nII. Yapraklar yeşil görünürken siyah görünmeye başlar.\nIII. Saksılara gelen ışığın rengi değiştiği için saksıların görünen rengi de değişir.\n\n**Kırmızı lamba da yanınca bu değişikliklerden hangileri gerçekleşir?**",
 ["Yalnız I", "I ve II", "I ve III", "I, II ve III"],
 ["Beyaz saksının gelen her ışığı yansıttığını ve renginin buna göre değiştiğini atlar.", "Yeşil lamba hâlâ yanmaktadır; yapraklar yeşil ışığı yansıtmayı sürdürür.", "Yeni lambanın yaprakları siyahlaştırdığını sanır; yapraklara yeşil ışık gelmeye devam eder."],
 "I gerçekleşir: domatesler artık yansıtabilecekleri kırmızı ışığı alır. II gerçekleşmez: yeşil lamba yandığı için yapraklar yeşil görünmeyi sürdürür. III gerçekleşir: beyaz saksı önce yalnız yeşil, sonra yeşil ile kırmızı ışığı birlikte yansıtır; görünen rengi değişir.", d=2)
q("karsilastirma", "uzun şıklı", "KG12", "zor", "Bir öğretmen elek ve bilyelerle model kuruyor. Kırmızı, yeşil ve mavi bilyeler ışık renklerini temsil ediyor. Üzerinde yapışkan bulunan bir levha, yalnız yeşil bilyeleri geri sıçratıyor, diğerlerini tutuyor.\n\n**Bu levha hangi cismi temsil eder ve modelin gösteremediği nedir?**",
 ["Yeşil bir cismi temsil eder; yansıyan ışığın göze ulaşıp görüldüğünü göstermez.", "Kırmızı bir cismi temsil eder; yansıyan ışığın göze ulaşıp görüldüğünü göstermez.", "Yeşil bir cismi temsil eder; bazı ışık renklerinin cisimde tutulduğunu göstermez.", "Beyaz bir cismi temsil eder; bazı ışık renklerinin cisimde tutulduğunu göstermez."],
 ["Tutulan bilyelerin rengini cismin rengi sanır; cisim geri sıçrayan renkte görünür.", "Yapışıp kalan bilyeler soğurulan renkleri gösterir; model bunu göstermektedir.", "Beyaz cisim bütün bilyeleri geri sıçratırdı; levha yalnız yeşili sıçratmaktadır."],
 "Geri sıçrayan bilye yansıyan ışığı, levhaya yapışan bilyeler soğurulan ışığı temsil eder. Yalnız yeşili yansıtan cisim yeşil görünür. Modelde göz bulunmadığı için yansıyan ışığın göze ulaşması ve görme olayı gösterilmez.")
q("tahmin", "bağlam", "KG6", "zor", "Bir sihirbaz, seyirciye kırmızı mendil gösterip ışıkları değiştiriyor. Mendil bu kez siyah görünüyor. Aynı anda sihirbazın beyaz eldivenleri de mavi görünüyor. Sihirbaz mendili hiç değiştirmemiştir.\n\n**Sihirbazın yeşil papyonu aynı anda hangi renkte görünür?**",
 ["Siyah", "Yeşil", "Mavi", "Camgöbeği"],
 ["Papyonun rengini koruduğunu sanır; sahnede yeşil ışık yoktur.", "Papyonun mavi ışığı yansıttığını düşünür; yeşil cisim maviyi soğurur.", "Yeşil ile mavinin karıştığını sanır; papyon mavi ışığı yansıtmaz."],
 "Beyaz eldivenler gelen ışığın renginde görünür; mavi göründüklerine göre sahnede yalnız mavi ışık vardır. Kırmızı mendilin siyah görünmesi de buna uyar. Yeşil papyon mavi ışığı soğurur, göze ışık yansıtmaz ve siyah görünür.")
q("neden_sonuc", "bağlam", "KG3", "orta", "Bir ressam, tablosunu akşam sarımsı ışık veren lambanın altında boyuyor. Sabah gün ışığında baktığında renklerin düşündüğünden farklı göründüğünü anlıyor. Tablo gece boyunca aynı yerde durmuştur.\n\n**Ressam bundan sonra renkleri doğru seçmek için ne yapmalıdır?**",
 ["Beyaz ışık veren bir lamba altında çalışmalıdır.", "Sarımsı lambayı tabloya daha çok yaklaştırmalıdır.", "Boyaları tuvale daha kalın sürmelidir.", "Tabloyu bitirince karanlıkta bekletmelidir."],
 ["Lamba yaklaşınca ışık artar ama ışığın rengi yine sarımsı kalır.", "Boyanın kalın olması üzerine düşen ışığın rengini değiştirmez.", "Karanlıkta bekletmek boyanın yansıttığı renkleri değiştirmez."],
 "Tablo değişmemiş, üzerine düşen ışık değişmiştir. Sarımsı ışıkta bazı renkler az bulunduğu için boyalar farklı görünür. Beyaz ışık bütün ışık renklerini içerir; bu ışıkta boyalar gün ışığındakine yakın görünür.")
# ---- açık uçlu
def _arti(ax):
    ax.set_xlim(0, 5); ax.set_ylim(5, 0); ax.set_aspect("equal"); ax.axis("off")
    for i in range(25): x, y = i % 5, i // 5; b = (x == 2 and 0 < y < 4) or (y == 2 and 0 < x < 4); ax.add_patch(Rectangle((x, y), 1, 1, fc="#d3d3d3" if b else "#ffffff", ec="#444")); ax.text(x + .5, y + .52, "b" if b else "a", fontsize=11, ha="center", va="center")
def _basamak(ax):
    ax.step([0, 10, 20, 30, 40], [30, 29, 2, 3, 3], where="post", color="#1f4e79", lw=2.2); ax.set_ylim(0, 42); ax.set_xlim(0, 40); ax.set_xticks([0, 10, 20, 30, 40]); ax.set_xlabel("Süre (saniye)", fontsize=9.5); ax.set_ylabel("Çiçekten yansıyan\nışık (birim)", fontsize=9.5)
    for x, t in ((5, "beyaz ışık"), (15, "kırmızı ışık"), (25, "yeşil ışık"), (35, "mavi ışık")): ax.text(x, 38, t, ha="center", va="center", fontsize=9.3, weight="bold")
    for x in (10, 20, 30): ax.axvline(x, color="#777", ls="--", lw=.9)
    _sade(ax)
CIZ.update({
 "P33": tabl(["Cisim (gün ışığında)", "Yansıttığı ışık", "Soğurduğu ışık"], [["Beyaz tebeşir", "kırmızı, yeşil, mavi", "yok denecek kadar az"], ["Mavi kalem", "?", "?"], ["Siyah tahta", "?", "?"]], w=5.7),
 "P35": yuzeyler([("Sude'nin çizimi:\nkırmızı top", Y3, ("yeşil", "mavi")), ("Sude'nin çizimi:\nsiyah top", Y3, ())], w=4.8, h=2.6),
 "P37": cub(["A kumaşı", "B kumaşı"], [[88, 6], [85, 90], [87, 5]], "Yansıtılan bölüm (%)", etik=["Kırmızı", "Yeşil", "Mavi"], w=4.8, h=3, ust=110, renk=("#ef7b74", "#8fcf92", "#82bdf0")),
 "P39": izgara(["A1\nsiyah", "A2\nmavi", "A3\nsiyah", "B1\nmavi", "B2\nsiyah", "B3\nmavi"], 3, w=4.4, yk=2.2, bosluk=.05),
 "P41": (_basamak, (5.4, 2.9)),
 "P43": (_arti, (2.8, 2.7)),
})
GEM.update({
 "P34": ("An ice-cream seller's glass counter seen from the front in white light, with exactly three single-scoop cones standing in a holder side by side: the left scoop plain white, the middle scoop plain red, the right scoop plain green, all cones the same size. Above the counter hangs one lamp with a green shade, switched off. No people, no price signs, no toppings.", ["vanilyalı: beyaz", "çilekli: kırmızı", "fıstıklı: yeşil"]),
 "P36": ("A tall lighthouse on a small rock by the sea at dusk, front view. The tower is painted with exactly six equal horizontal stripes, alternating red and white, starting with red at the bottom. On the shore beside it stand two large unlit floodlights aimed at the tower, one with a red glass front ring, one with a blue front ring. The lighthouse's own lamp is off. No ships, no people.", ["kule: kırmızı-beyaz çizgili", "projektörler: kırmızı, mavi"]),
 "P38": ("Materials for a home experiment on a wooden table, seen from slightly above: one closed shoebox with two holes, a small round peephole in the front and a larger hole in the lid; three small torches with red, green and blue bodies standing upright beside the box; three equal wooden cubes painted white, red and black lying in front. Nothing is switched on, the box is empty. No people, no notebook.", ["kutu", "fenerler", "küpler"]),
 "P40": ("Two identical tree trunks side by side in daylight, close-up. Left trunk: smooth birch bark that is almost completely white. Right trunk: a trunk covered with black soot, almost completely black. On each trunk rest exactly two moths of the same size and shape, wings spread flat: one white moth and one black moth. On the white trunk the white moth is hard to notice while the black moth stands out; on the black trunk the black moth is hard to notice while the white moth stands out. No birds, no leaves.", ["beyaz gövde", "siyah gövde"]),
 "P42": ("An old-style photographer's darkroom lit only by one red lamp on the wall. On the work table four objects in a row seen in this red light: a sheet of paper that looks red, a pair of tongs that looks black, a tray that looks red and a bottle that looks black. Everything else in the room is dark. The colours shown are exactly the colours as seen in red light. No people, no window, no photos.", ["kâğıt: kırmızı", "maşa: siyah", "tepsi: kırmızı", "şişe: siyah"]),
})
o("tablo_tamamlama", "kolay", "Bir öğrenci sınıftaki üç eşyanın gün ışığındaki davranışını kırmızı, yeşil ve mavi ışık renklerini düşünerek tabloya yazıyor. İlk satırı doldurup diğerlerini arkadaşlarına bırakıyor.",
 [("**Tablonun mavi kalem ve siyah tahta satırlarını doldurunuz.**", "Mavi kalem: yansıttığı mavi; soğurduğu kırmızı ve yeşil. Siyah tahta: yansıttığı yok denecek kadar az; soğurduğu kırmızı, yeşil ve mavi.", 4, "Doğru doldurulan her kutu 1 puandır; mavi kalemin yansıttığı ile soğurduğunu yer değiştiren cevap o satırdan puan alamaz."),
  ("**Tebeşir ile tahtanın farklı görünmesinin nedenini tablodaki bilgileri kullanarak açıklayınız.**", "Tebeşir üç rengi de yansıtır, göze hepsi ulaşır ve beyaz görünür. Tahta bu renkleri soğurur, göze çok az ışık gelir ve siyah görünür.", 2, "Yalnız birinin davranışını açıklayan cevap 1 puan alır.")], "P33", "Öğrenci verilen örnek satırı ve boş kutuları tablodan okur.")
o("tahmin", "kolay", "Dondurmacı, yaz gecesinde tezgâhını yalnız yeşil ışık veren bir lambayla aydınlatmayı deneyecektir. Müşteriler üç dondurmayı bu ışıkta görecektir.",
 [("**Her dondurmanın yeşil ışıkta hangi renkte görüneceğini yazınız.**", "Vanilyalı yeşil, çilekli siyah, fıstıklı yeşil görünür.", 3, "Her doğru renk 1 puandır."),
  ("**Vanilyalı ile fıstıklı dondurmanın karıştırılmasının nedenini açıklayınız.**", "Beyaz dondurma gelen her ışığı, yeşil dondurma yeşil ışığı yansıtır. İkisine de yalnız yeşil ışık geldiği için ikisi de yeşil görünür.", 2, "Yalnız birinin yeşili yansıttığını yazan cevap 1 puan alır.")], "P34", "Öğrenci dondurmaların renklerini görselden alır.")
o("hatayi_duzeltme", "orta", "Sude, beyaz ışık altındaki kırmızı ve siyah topu çiziyor. Beyaz ışığı kırmızı, yeşil ve mavi oklarla gösteriyor. Çizimlerinden biri doğru, diğeri yanlıştır.",
 [("**Yanlış çizimi belirleyiniz. Hatanın ne olduğunu yazınız.**", "Kırmızı topun çizimi yanlıştır. Kırmızı ışık yansıması gerekirken yeşil ve mavi yansıtılmış, kırmızı soğurulmuş gösterilmiştir.", 3, "Yalnız yanlış çizimi belirten cevap 1 puan; yansıyan renklerin yanlış olduğunu yazıp doğru rengi söylemeyen cevap 2 puan alır."),
  ("**Yanlış çizilen topun doğru çiziminde hangi okların bulunacağını yazınız.**", "Gelen oklar: kırmızı, yeşil, mavi. Yansıyan ok: yalnız kırmızı.", 2, "Gelen okları eksik yazıp yansıyan oku doğru yazan cevap 1 puan alır.")], "P35", "Öğrenci gelen ve yansıyan okları çizimden okur.")
o("karsilastirma", "orta", "Çizgili bir deniz feneri kulesi, gece balıkçılara yol göstersin diye projektörle aydınlatılacaktır. Kule çizgilerinin uzaktan seçilmesi istenmektedir. Her seferinde yalnız bir projektör yakılabilir.",
 [("**Kulenin kırmızı projektörle ve mavi projektörle aydınlatıldığında nasıl görüneceğini yazınız.**", "Kırmızı projektörde bütün çizgiler kırmızı görünür. Mavi projektörde kırmızı çizgiler siyah, beyaz çizgiler mavi görünür.", 4, "Doğru anlatılan her projektör 2 puandır; mavi ışıkta yalnız bir çizgi rengini doğru yazan cevap o bölümden 1 puan alır."),
  ("**Çizgilerin seçilebilmesi için hangi projektörün uygun olduğunu nedeniyle belirleyiniz.**", "Mavi projektör uygundur; çünkü siyah ve mavi çizgiler birbirinden ayırt edilir. Kırmızı ışıkta çizgilerin hepsi aynı renkte görünür.", 2, "Yalnız projektörü yazan cevap 1 puan alır.")], "P36", "Öğrenci kulenin çizgi renklerini ve projektörleri görselden alır.")
o("grafik_yorumlama", "zor", "Bir perde firması, A ve B kumaşlarının beyaz ışık altında üç ışık rengini ne kadar yansıttığını ölçüyor.",
 [("**Kumaşların gün ışığında hangi renkte görüneceğini grafikteki değerleri kullanarak açıklayınız.**", "A beyaz görünür; üç rengin de %85-88'ini yansıtır. B yeşil görünür; yeşilin %90'ını yansıtır, kırmızının %6'sını, mavinin %5'ini yansıtır.", 4, "Her kumaş için doğru renk 1, değerlerle açıklama 1 puandır."),
  ("**Yalnız hangi renkte ışık yanarsa iki kumaşın aynı renkte görüneceğini yazınız.**", "Yeşil ışıkta; iki kumaş da yeşil ışığın çoğunu yansıtır ve yeşil görünür.", 2, "Işığı doğru yazıp nedenini belirtmeyen cevap da tam puan alır; \"kırmızı\" ya da \"mavi\" yazan cevaba puan verilmez.")], "P37", "Öğrenci yansıtma yüzdelerini grafikten okur.")
o("deney_tasarimi", "zor", "Evdeki malzemelerle, ışığın renginin cisimlerin görünen rengine etkisi araştırılacaktır. Masada kırmızı, yeşil ve mavi üç fener ile beyaz, kırmızı ve siyah üç küp vardır. Deneyde kutunun içine yalnız fenerin ışığı girmelidir.",
 [("**Deneyin yapılışını eldeki malzemeleri kullanarak adım adım yazınız.**", "Beyaz küp kutuya konur, kapak kapatılır. Kapaktaki delikten sırayla kırmızı, yeşil ve mavi fener tutulur. Ön delikten bakılıp küpün rengi yazılır. Aynı işlem kırmızı ve siyah küple yinelenir.", 4, "Küpü kutuya koyup kapatma 1, fenerleri sırayla kullanma 1, delikten gözlem 1, diğer küplerle yineleme 1 puandır."),
  ("**Kırmızı küpün üç fenerde hangi renkte görünmesini beklediğinizi yazınız.**", "Kırmızı ışıkta kırmızı, yeşil ışıkta siyah, mavi ışıkta siyah.", 3, "Her doğru beklenti 1 puandır.")], "P38", "Öğrenci kutunun deliklerini, fenerleri ve küpleri görselden görür.")
o("cikarim", "kolay", "Yalnız mavi lambalarla aydınlatılan bir otoparkta Fikret Bey, gün ışığında kırmızı olan arabasını arıyor. Güvenlik görevlisi, altı park yerindeki arabaların o anda görünen renklerini plana yazıyor.",
 [("**Fikret Bey'in arabasının bulunabileceği park yerlerini nedeniyle yazınız.**", "A1, A3 ya da B2. Kırmızı araba mavi ışığı soğurur, göze ışık yansıtmaz ve siyah görünür.", 3, "Park yerlerini doğru yazan 1, kırmızı arabanın mavi ışığı soğurduğunu yazan 2 puan alır."),
  ("**Fikret Bey'in arabasını bu üç araba arasından ayırt edebilmesi için ışığın nasıl değiştirilmesi gerektiğini açıklayınız.**", "Beyaz (ya da kırmızı) ışık yakılmalıdır. Kırmızı araba kırmızı ışığı yansıtır ve kırmızı görünür.", 2, "Uygun ışığı yazıp nedenini belirtmeyen cevap 1 puan alır.")], "P39", "Öğrenci arabaların mavi ışıktaki renklerini plandan okur.")
o("gozlem_aciklama", "orta", "Bir doğa gözlemcisi, biri beyaz biri isle kararmış iki ağaç gövdesinde aynı türden beyaz ve siyah kelebekler görüyor. Kuşlar kolay fark ettikleri kelebekleri avlamaktadır.",
 [("**Her gövdede kuşların kolay fark edeceği kelebeğin rengini yazınız.**", "Beyaz gövdede siyah kelebek, siyah gövdede beyaz kelebek kolay fark edilir.", 2, "Her doğru kelebek 1 puandır."),
  ("**Siyah kelebeğin siyah gövdede zor görülmesini ışığın yansıması ve soğurulmasıyla açıklayınız.**", "Siyah gövde de siyah kelebek de ışık renklerinin çoğunu soğurur. İkisinden de göze çok az ışık yansıdığı için aralarında fark görülmez.", 3, "Yalnız kelebeğin ya da yalnız gövdenin ışığı soğurduğunu yazan cevap 2 puan; \"renkleri aynı\" deyip ışıktan söz etmeyen cevap 1 puan alır.")], "P40", "Öğrenci kelebeklerin gövdelerdeki görünüşünü görselden karşılaştırır.")
o("veri_yorumlama", "orta", "Bir botanik laboratuvarında, rengi yazılmamış bir çiçeğin üzerine düşen ışık her 10 saniyede bir değiştiriliyor. Algılayıcı, çiçekten yansıyan ışığın miktarını sürekli ölçüyor.",
 [("**Çiçeğin gün ışığındaki rengini grafikteki verileri kullanarak belirleyiniz.**", "Çiçek kırmızıdır. Kırmızı ışıkta 29 birim ışık yansır; yeşil ve mavi ışıkta yalnız 2-3 birim yansır. Yani çiçek kırmızıyı yansıtır, yeşil ve maviyi soğurur.", 4, "Rengi doğru yazan 1, kırmızı ışıktaki yüksek değeri kullanan 1, yeşil ve mavideki düşük değerleri kullanıp soğurmayla açıklayan 2 puan alır."),
  ("**Aynı ölçüm beyaz bir çiçekle yapılsaydı grafiğin yeşil ve mavi ışık bölümlerinin nasıl değişeceğini açıklayınız.**", "Bu bölümlerde de yansıyan ışık yüksek çıkardı; çünkü beyaz çiçek yeşil ve mavi ışığı da yansıtır.", 2, "Yalnız \"yükselirdi\" diyen cevap 1 puan alır.")], "P41", "Öğrenci her ışıkta yansıyan miktarı grafikten okur.")
o("olasilik_degerlendirme", "zor", "Eski bir fotoğraf stüdyosunda yalnız kırmızı lamba yanıyor. Masadaki dört eşyanın bu ışıkta görünen renkleri not ediliyor. Eşyaların gün ışığındaki rengi bilinmiyor.",
 [("**Kâğıdın gün ışığında hangi renklerde olabileceğini iki örnekle yazınız.**", "Kâğıt beyaz ya da kırmızı olabilir; ikisi de kırmızı ışığı yansıtır ve kırmızı ışıkta kırmızı görünür.", 3, "Yalnız bir olasılık yazan cevap 1 puan; iki rengi yazıp nedenini belirtmeyen cevap 2 puan alır."),
  ("**Birisi \"Maşa kesinlikle siyahtır.\" derse bu sözün doğru olup olmadığını gerekçesiyle değerlendiriniz.**", "Kesin doğru değildir. Mavi ya da yeşil bir maşa da kırmızı ışığı soğurur ve siyah görünür. Rengini anlamak için beyaz ışıkta bakılmalıdır.", 4, "Kesin olmadığını yazan 1, başka bir renk örneği veren 2, beyaz ışıkta bakılması gerektiğini yazan 1 puan alır.")], "P42", "Öğrenci eşyaların kırmızı ışıktaki görünüşünü görselden alır.")
o("tasarim", "zor", "Bir sınıf, karolarla sürprizli bir pano yapacaktır. Panoda a ve b harfli karolar iki ayrı renkte olacaktır. Ortadaki artı şekli gün ışığında görünecek, kırmızı ışıkta ise tümüyle kaybolacaktır.",
 [("**a ve b karoları için uygun iki renk seçiniz. Seçiminizin nedenini yazınız.**", "a beyaz, b kırmızı (ya da a kırmızı, b beyaz) seçilir. Gün ışığında renkleri farklıdır. Kırmızı ışıkta ikisi de kırmızı ışığı yansıtır, aynı görünür ve şekil kaybolur. (Mavi ile siyah gibi kırmızı ışıkta ikisi de siyah görünen çiftler de kabul edilir.)", 4, "Uygun çift 2, gün ışığındaki farkı belirtme 1, kırmızı ışıktaki aynılığı açıklama 1 puandır."),
  ("**Seçtiğiniz panonun yeşil ışıkta nasıl görüneceğini yazınız.**", "Beyaz-kırmızı seçimde: beyaz karolar yeşil, kırmızı karolar siyah görünür; artı şekli seçilir. (Mavi-siyah seçimde hepsi siyah görünür.)", 2, "Kendi seçimine uygun olarak yalnız bir karonun rengini doğru yazan cevap 1 puan alır.")], "P43", "Öğrenci a ve b karolarının yerini panonun planından görür.")
o("iddia_sinama", "orta", "Bir öğrenci, sunumunda \"Limon gün ışığında sarı görünür, çünkü limon sarı rengi soğurur ve içinde saklar.\" diyor.",
 [("**Bu açıklamanın bilimsel olarak doğru olup olmadığını gerekçesiyle değerlendiriniz.**", "Doğru değildir. Cisim soğurduğu değil, yansıttığı ışığın renginde görünür. Soğurulan ışık göze ulaşmaz.", 3, "Yalnız \"yanlıştır\" yazan cevap 1 puan; yansımadan söz edip soğurulan ışığın göze ulaşmadığını belirtmeyen cevap 2 puan alır."),
  ("**Öğrencinin cümlesini doğru biçimde yeniden yazınız.**", "\"Limon gün ışığında sarı görünür, çünkü sarı ışığı yansıtır, diğer renklerin çoğunu soğurur.\"", 2, "Yalnız yansıtma bölümünü düzelten cevap 1 puan alır.")])
o("bilim_tarihi", "orta", "Ali Kuşçu ve İbnülheysem, renk ile ışık arasındaki ilişkiyi incelemiş bilim insanlarıdır. İbnülheysem çalışmalarını karanlık odalarda gözlem yaparak yürütmüştür.",
 [("**Renk ile ışık ilişkisini incelemek için karanlık odanın neden uygun olduğunu açıklayınız.**", "Karanlık odada başka ışık yoktur. İçeri yalnız istenen ışık alınır ve cismin görünen rengine etkisi tek başına gözlenir.", 3, "Yalnız \"karanlıkta ışık daha iyi görünür\" diyen cevap 1 puan; başka ışığın karışmadığını yazan cevap 3 puan alır."),
  ("**Karanlık odada kırmızı bir elmayı görmek için odaya nasıl bir ışık alınması gerektiğini yazınız.**", "Kırmızıyı içeren bir ışık, yani beyaz ya da kırmızı ışık alınmalıdır; elma kırmızı ışığı yansıtır ve göze ulaşır.", 2, "Yalnız \"ışık alınmalıdır\" diyen cevap 1 puan alır.")])
o("bilgi_transferi", "kolay", "Bir hastane, ameliyathanelerde çok parlak beyaz ışık kullanıyor. Doktorlar, dokuların rengini doğru görmenin hastalar için çok önemli olduğunu söylüyor.",
 [("**Bu odada renkli değil beyaz ışık kullanılmasının nedenini açıklayınız.**", "Beyaz ışık bütün ışık renklerini içerir; her doku kendi rengini yansıtır ve doğru renkte görünür. Renkli ışıkta bazı dokular farklı ya da siyah görünür.", 3, "Beyaz ışığın bütün renkleri içerdiğini yazan 1, cisimlerin kendi rengini yansıttığını yazan 1, renkli ışıkta görünen rengin değişeceğini yazan 1 puan alır."),
  ("**Günlük hayattan renklerin doğru görülmesinin önemli olduğu bir iş daha yazınız.**", "Örnek: ressamlık, kumaş boyama, diş dolgusunun renginin seçilmesi, meyve ayıklama.", 1, "Bu bölümde kısmi puan yoktur; renkle ilgisi olmayan işlere puan verilmez.")])
o("arastirma_sorusu", "zor", "Koray, ağabeyinin siyah tişörtünün hem mavi ışıklı odada hem kırmızı ışıklı odada siyah göründüğünü fark ediyor. Beyaz tişörtün rengi ise her odada değişiyor.",
 [("**Koray'ın fark ettiği iki durumu yansıma ve soğurmayla açıklayınız.**", "Siyah tişört gelen bütün ışık renklerini soğurur, bu yüzden her ışıkta siyah görünür. Beyaz tişört gelen bütün renkleri yansıtır, bu yüzden gelen ışığın renginde görünür.", 4, "Doğru açıklanan her tişört 2 puandır; yalnız görünen rengi yazan cevap o tişörtten 1 puan alır."),
  ("**Kırmızı bir tişört için bu iki odada deneyle sınanabilecek bir araştırma sorusu yazınız.**", "\"Kırmızı bir tişörtün görünen rengi, odadaki ışık mavi ya da kırmızı olduğunda nasıl değişir?\"", 2, "Işığın rengini ya da görünen rengi içermeyen soru 1 puan alır.")])
