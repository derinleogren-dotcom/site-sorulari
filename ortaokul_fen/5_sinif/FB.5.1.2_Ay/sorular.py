from ciz import *
KOD = "FB.5.1.2"
AD = "Ay’ın özellikleri, dönme ve dolanma hareketleri ile ilgili bilimsel çıkarım yapabilme"

# ---- kodla çizilen görseller
def _tab(baslik, satir, gen, w, h=.17, fs=9.5):
    """Hücre içinde satır sonu kullanılabilen tablo; w: sütun genişlikleri (toplam 1)."""
    def f(ax):
        ax.axis("off"); ax.set_xlim(-.005, 1.005); n = len(satir) + 1; ax.set_ylim(-.03, n + .04)
        for i, r in enumerate([baslik] + satir):
            x = 0
            for t, g in zip(r, w):
                ax.add_patch(Rectangle((x, n - 1 - i), g, 1, fc="#dfe7ee" if i == 0 else "white", ec="#444", lw=1))
                ax.text(x + g / 2, n - .5 - i, t, ha="center", va="center", fontsize=fs, weight="bold" if i == 0 else "normal"); x += g
    return (f, gen)
def _don(ax, x, y, r, saat=False, c="#222", b=25, u=300):
    """Merkez çevresinde kavisli ok; saat=True saat yönü."""
    t = np.radians(np.linspace(b, b + u, 80)); t = t if not saat else t[::-1]
    xs, ys = x + r * np.cos(t), y + r * np.sin(t); ax.plot(xs, ys, c=c, lw=1.5)
    ax.add_patch(FancyArrowPatch((xs[-4], ys[-4]), (xs[-1], ys[-1]), arrowstyle="-|>", mutation_scale=13, color=c, lw=1.5))
def _bayrak(ax, x, y, r, yon, L=.75):
    t = np.radians(yon); ax.plot([x + r * np.cos(t), x + (1 + L) * r * np.cos(t)], [y + r * np.sin(t), y + (1 + L) * r * np.sin(t)], c="#c62828", lw=3.5, solid_capstyle="butt")
def _yer(ax, x, y, r, ad=True):
    dunya(ax, x, y, r)
    if ad: ax.text(x, y - r - .06, "Dünya", ha="center", va="top", fontsize=9)

def c02(ax):
    x = range(4); ax.plot(x, [12, 28, 20, 10], "-o", c="#333"); ax.plot(x, [-140, 120, -30, -120], "--s", c="#333")
    ax.text(3.1, 10, "K", weight="bold", fontsize=12, va="center"); ax.text(3.1, -120, "L", weight="bold", fontsize=12, va="center")
    ax.set_xticks(x); ax.set_xticklabels(["Gün\ndoğumu", "Öğle", "Gün\nbatımı", "Gece\nyarısı"]); ax.set_xlim(-.3, 3.4)
    ax.set_yticks(range(-150, 151, 50)); ax.set_ylabel("Yüzey sıcaklığı (°C)"); ax.grid(alpha=.35); ax.spines[["top", "right"]].set_visible(False)
def c04(ax):
    bos(ax, (0, 10), (0, 6)); ax.add_patch(Rectangle((0, 0), 10, 6, fc="#d5d5d5", ec="#666"))
    for x, y, r, e in ((3.3, 3.7, 1.45, "L"), (5.6, 2.8, 1.95, "M"), (7.2, 3.9, .85, "K")):
        ax.add_patch(Circle((x, y), r, fc="#eeeeee", ec="#444", lw=1.6)); ax.add_patch(Circle((x, y), r * .8, fc="#aaaaaa", ec="#777", lw=1))
        ax.text(x - (.35 if e == "L" else 0), y, e, ha="center", va="center", fontsize=14, weight="bold")
    for x, y in ((1, 1), (9, 1), (8.8, 5.3), (1.1, 5.3)): ax.add_patch(Circle((x, y), .2, fc="#bbb", ec="#777"))
def c10(ax):
    bos(ax, (0, 10), (0, 5)); ax.add_patch(Rectangle((0, 0), 10, 5, fc="#263238"))
    px = [0, 2.2, 2.7, 3.7, 6.3, 7.4, 7.9, 10, 10, 0]; py = [2.4, 2.5, 3.0, .8, .8, 3.0, 2.5, 2.4, 0, 0]
    ax.fill(px, py, fc="#bdbdbd", ec="#eee", lw=1.4)
    for y0 in (3.15, 3.5, 3.9): 
        y1 = y0 - .11 * 7.2; x1 = 7.2 if y0 < 3.6 else 9.5
        ok(ax, (.2, y0 + .28), (x1 if y0 > 3.2 else 7.08, (y0 + .28) - .11 * ((x1 if y0 > 3.2 else 7.08) - .2)), c="#ffd54f")
    ax.text(1.6, 4.55, "Güneş ışınları", color="#ffe082", fontsize=10, ha="center")
    for x, y, e in ((1.2, 2.45, "K"), (5, .8, "L"), (7.15, 2.45, "M"), (9.2, 2.43, "N")):
        ax.add_patch(Circle((x, y), .1, fc="k")); ax.text(x + (.0 if e != "M" else .28), y - .42 if e != "M" else y - .2, e, ha="center", va="center", fontsize=12, weight="bold")
def c12(ax):
    bos(ax, (0, 12), (0, 6.4))
    def kutu(x, y, t, w=4.6): ax.add_patch(Rectangle((x - w / 2, y - .62), w, 1.24, fc="#f5f5f5", ec="#444")); ax.text(x, y, t, ha="center", va="center", fontsize=9.5)
    kutu(6, 5.6, "Ay, Dünya'nın\ndoğal uydusudur."); kutu(3, 3.2, "Ay, kendi ışığını\nüretir."); kutu(9, 3.2, "Ay'ın yüzeyinde\nkraterler vardır.")
    for a, b, h, s in (((4.8, 4.98), (3.2, 3.84), "D", -1), ((7.2, 4.98), (8.8, 3.84), "Y", 1), ((2.2, 2.58), (1.4, 1.1), "D", -1), ((3.8, 2.58), (4.6, 1.1), "Y", 1), ((8.2, 2.58), (7.4, 1.1), "D", -1), ((9.8, 2.58), (10.6, 1.1), "Y", 1)):
        ok(ax, a, b); ax.text((a[0] + b[0]) / 2 + .35 * s, (a[1] + b[1]) / 2 + .1, h, fontsize=11, weight="bold", ha="center")
    for i, x in enumerate((1.4, 4.6, 7.4, 10.6)): ax.add_patch(Circle((x, .55), .5, fc="white", ec="#444", lw=1.5)); ax.text(x, .55, str(i + 1), ha="center", va="center", fontsize=12, weight="bold")
def c13(ax):
    bos(ax, (-1.6, 8), (-.2, 6.9)); gri = "#757575"
    for i, t in enumerate(("Önden", "Yandan", "Üstten")): ax.text(-.75, 5 - i * 2, t, ha="center", va="center", fontsize=10)
    for j, e in enumerate("KLMN"):
        x = 1 + j * 2; ax.text(x, 6.3, e, ha="center", fontsize=13, weight="bold")
        ax.add_patch(Circle((x, 5), .75, fc=gri))
        if e == "K": ax.add_patch(Rectangle((x - .08, 2.25), .16, 1.5, fc=gri)); ax.add_patch(Rectangle((x - .75, .92), 1.5, .16, fc=gri))
        if e == "L": ax.add_patch(Rectangle((x - .6, 2.25), 1.2, 1.5, fc=gri)); ax.add_patch(Rectangle((x - .75, .4), 1.5, 1.2, fc=gri))
        if e == "M": ax.add_patch(Circle((x, 3), .75, fc=gri)); ax.add_patch(Circle((x, 1), .75, fc=gri))
        if e == "N": ax.add_patch(Wedge((x - .35, 3), .75, -90, 90, fc=gri)); ax.add_patch(Wedge((x, .65), .75, 0, 180, fc=gri))
    for y in (2, 4): ax.plot([-1.5, 8], [y, y], c="#ccc", lw=.8)
def c16(ax):
    bos(ax, (-4.6, 4.6), (-3, 3)); ax.add_patch(Circle((0, 0), .65, fc="#fdd835", ec="#b8860b")); ax.text(0, 0, "N", ha="center", va="center", fontsize=12, weight="bold")
    t = np.linspace(0, 2 * np.pi, 200)
    for r in (1.6, 3.2): ax.plot(1.35 * r * np.cos(t), .85 * r * np.sin(t), "--", c="#999", lw=1)
    a = np.radians(35); x, y = 1.35 * 3.2 * np.cos(a), .85 * 3.2 * np.sin(a)
    ax.add_patch(Circle((x, y), .36, fc="#cfd8dc", ec="#444")); ax.text(x, y, "K", ha="center", va="center", fontsize=11, weight="bold")
    ax.plot(x + .9 * np.cos(t), y + .9 * np.sin(t), "--", c="#999", lw=1); ax.add_patch(Circle((x - .64, y + .64), .13, fc="#cfd8dc", ec="#444")); ax.text(x - .95, y + .9, "L", ha="center", va="center", fontsize=11, weight="bold")
    b = np.radians(215); u, v = 1.35 * 1.6 * np.cos(b), .85 * 1.6 * np.sin(b); ax.add_patch(Circle((u, v), .28, fc="#cfd8dc", ec="#444")); ax.text(u, v, "M", ha="center", va="center", fontsize=10, weight="bold")
def _yol(ax, cx, cy, R): t = np.linspace(0, 2 * np.pi, 200); ax.plot(cx + R * np.cos(t), cy + R * np.sin(t), "--", c="#888", lw=1)
def c21(ax):
    bos(ax, (-1.5, 7.9), (-1.95, 1.45))
    for i, e in enumerate("KLM"):
        cx = i * 3.2; _yol(ax, cx, 0, 1); dunya(ax, cx, 0, .25)
        for a in (0, 90, 180, 270):
            r = np.radians(a); x, y = cx + np.cos(r), np.sin(r); ax.add_patch(Circle((x, y), .19, fc="#cfcfcf", ec="#555"))
            _bayrak(ax, x, y, .19, {"K": 0, "L": a + 180, "M": a}[e], .9)
        ax.text(cx, -1.85, e, ha="center", fontsize=13, weight="bold")
def c22(ax):
    bos(ax, (-3.2, 3.2), (-2.5, 2.5)); ax.add_patch(Rectangle((-2.5, -1.95), 5, 3.9, fc="#fafafa", ec="#444", lw=3))
    for x, y, t, r in ((0, 2.2, "TAHTA", 0), (2.8, 0, "PENCERE", 270), (0, -2.2, "DOLAP", 0), (-2.8, 0, "KAPI", 90)): ax.text(x, y, t, ha="center", va="center", rotation=r, fontsize=10, weight="bold")
    _yol(ax, 0, 0, 1.25); ax.add_patch(Circle((0, 0), .28, fc="#90caf9", ec="#333")); ax.text(0, -.38, "Asel", ha="center", va="top", fontsize=9)
    for i, a in enumerate((0, 90, 180, 270)):
        r = np.radians(a); x, y = 1.25 * np.cos(r), 1.25 * np.sin(r); ax.add_patch(Circle((x, y), .24, fc="#ffcc80", ec="#333"))
        ax.fill([x - .36 * np.cos(r), x - .2 * np.cos(r) - .1 * np.sin(r), x - .2 * np.cos(r) + .1 * np.sin(r)], [y - .36 * np.sin(r), y - .2 * np.sin(r) + .1 * np.cos(r), y - .2 * np.sin(r) - .1 * np.cos(r)], c="#333")
        ax.text(x, y, str(i + 1), ha="center", va="center", fontsize=10, weight="bold")
    for a in (45, 135, 225): 
        r = np.radians(a - 9); s = np.radians(a + 9); ok(ax, (1.25 * np.cos(r), 1.25 * np.sin(r)), (1.25 * np.cos(s), 1.25 * np.sin(s)))
def c23(ax):
    bos(ax, (-1.5, 8.7), (-1.75, 1.6))
    for i, (e, d, o) in enumerate((("K", True, True), ("L", True, False), ("M", False, False), ("N", False, True))):
        cx = i * 2.4; dunya(ax, cx, 0, .22); _yol(ax, cx, 0, .85); y = -.85
        ax.add_patch(Circle((cx, y), .14, fc="#cfcfcf", ec="#555")); _don(ax, cx, y, .3, saat=d)
        t = np.radians(np.linspace(55, 125, 40)); t = t[::-1] if o else t; xs, ys = cx + 1.08 * np.cos(t), 1.08 * np.sin(t); ax.plot(xs, ys, c="#c62828", lw=2)
        ax.add_patch(FancyArrowPatch((xs[-4], ys[-4]), (xs[-1], ys[-1]), arrowstyle="-|>", mutation_scale=15, color="#c62828", lw=2)); ax.text(cx, -1.68, e, ha="center", fontsize=13, weight="bold")
def c24(ax):
    bos(ax, (0, 11.6), (0, 3.4))
    for i, a in enumerate((90, 0, 270, 180)):
        x0 = .1 + i * 2.9; cx, cy = x0 + 1.35, 1.95; ax.add_patch(Rectangle((x0, .6), 2.7, 2.7, fc="#fafafa", ec="#333", lw=1.5)); _yol(ax, cx, cy, .95); dunya(ax, cx, cy, .25)
        r = np.radians(a); x, y = cx + .95 * np.cos(r), cy + .95 * np.sin(r); ax.add_patch(Circle((x, y), .17, fc="#cfcfcf", ec="#555")); ax.text(cx, .2, f"{i+1}. kare", ha="center", va="center", fontsize=10)
def c25(ax):
    ax.plot([0, 27, 54, 81], [0, 1, 2, 3], "-o", c="#333"); ax.set_xticks([0, 27, 54, 81]); ax.set_yticks(range(4)); ax.set_xlabel("Geçen süre (gün, yaklaşık)"); ax.set_ylabel("Dünya çevresindeki\ndolanma sayısı")
    ax.grid(alpha=.35); ax.spines[["top", "right"]].set_visible(False)
def c26(ax):
    bos(ax, (-2.3, 2.3), (-2.3, 2.3)); _yol(ax, 0, 0, 1.45); _yer(ax, 0, 0, .3)
    for i, a in enumerate((0, 90, 180, 270)):
        r = np.radians(a); x, y = 1.45 * np.cos(r), 1.45 * np.sin(r); ax.add_patch(Circle((x, y), .42, fc="#eeeeee", ec="#333"))
        ax.plot([x - .3, x + .3], [y - .3, y + .3], c="#999", lw=.8); ax.plot([x - .3, x + .3], [y + .3, y - .3], c="#999", lw=.8)
        for e, dx, dy in (("K", .27, 0), ("L", 0, .27), ("M", -.27, 0), ("N", 0, -.27)): ax.text(x + dx, y + dy, e, ha="center", va="center", fontsize=9, weight="bold")
        ax.text(2.08 * np.cos(r), 2.08 * np.sin(r), f"{i+1}.", ha="center", va="center", fontsize=11, weight="bold")
    for a in (45, 135, 225):
        p, s = np.radians(a - 8), np.radians(a + 8); ok(ax, (1.45 * np.cos(p), 1.45 * np.sin(p)), (1.45 * np.cos(s), 1.45 * np.sin(s)))
def c27(ax):
    bos(ax, (-1.6, 1.6), (-1.45, 1.35)); _yol(ax, 0, 0, 1); _yer(ax, 0, 0, .22)
    t = np.radians(np.linspace(9, 258, 150)); ax.plot(np.cos(t), np.sin(t), c="#333", lw=2.2); ax.add_patch(FancyArrowPatch((np.cos(t[-4]), np.sin(t[-4])), (np.cos(t[-1]), np.sin(t[-1])), arrowstyle="-|>", mutation_scale=17, color="#333"))
    for a, e in ((0, "P"), (270, "R")):
        r = np.radians(a); ax.add_patch(Circle((np.cos(r), np.sin(r)), .13, fc="#cfcfcf", ec="#555")); ax.text(1.3 * np.cos(r), 1.3 * np.sin(r), e, ha="center", va="center", fontsize=12, weight="bold")
def c28(ax):
    bos(ax, (0, 9.6), (-.6, 2.4)); L = [(-.35, .4, .3), (.05, .5, .18), (.45, .2, .16), (-.45, -.15, .2), (.15, -.6, .1)]
    for i, (e, t) in enumerate((("5 Ocak", 1), ("3 Mart", 1), ("30 Haziran", 0), ("23 Ekim", 1))):
        x = 1.2 + i * 2.4; ax.add_patch(Circle((x, 1.2), 1, fc="#ececec", ec="#444", lw=1.4))
        for a, b, r in (L if t else [(-.1, -.45, .3), (.45, -.1, .2), (-.5, .1, .14), (.2, .55, .22), (-.35, .6, .1)]): ax.add_patch(Circle((x + a, 1.2 + b), r, fc="#8d8d8d", ec="none"))
        ax.text(x, -.3, "KLMN"[i], ha="center", fontsize=13, weight="bold", va="center")
def c29(ax):
    bos(ax, (0, 10), (0, 4))
    for y in (1.1, 2, 2.9): ok(ax, (.3, y), (2.6, y), c="#e09b00")
    ax.text(1.4, 3.45, "Güneş ışınları", ha="center", fontsize=10)
    ax.add_patch(Wedge((4.6, 2), 1.15, 90, 270, fc="#f6f2dc", ec="#444")); ax.add_patch(Wedge((4.6, 2), 1.15, -90, 90, fc="#424242", ec="#444"))
    ax.text(4.05, 2, "K", ha="center", va="center", fontsize=14, weight="bold"); ax.text(5.15, 2, "L", ha="center", va="center", fontsize=14, weight="bold", color="white"); ax.text(4.6, .45, "Ay", ha="center", fontsize=10)
    dunya(ax, 8.4, 2, .95); ax.text(8.4, .45, "Dünya", ha="center", fontsize=10); ax.text(5, 3.75, "(Uzaklıklar ve büyüklükler ölçekli değildir.)", ha="left", va="center", fontsize=9)
def c30(ax):
    bos(ax, (0, 10), (0, 4.4)); dunya(ax, 1.6, 2.1, 1.1); ax.text(1.6, .55, "Dünya", ha="center", fontsize=10); ax.add_patch(Circle((7.2, 2.1), 1.25, fc="#cfcfcf", ec="#555")); ax.text(7.2, 2.1, "Ay", ha="center", va="center", fontsize=11)
    for a, e in ((180, "K"), (140, "L"), (0, "M")):
        r = np.radians(a); x, y = 7.2 + 1.25 * np.cos(r), 2.1 + 1.25 * np.sin(r); ax.plot([x, x + .35 * np.cos(r)], [y, y + .35 * np.sin(r)], c="#333", lw=2)
        ax.add_patch(Circle((x + .42 * np.cos(r), y + .42 * np.sin(r)), .13, fc="#ef6c00", ec="#333")); ax.text(x + .85 * np.cos(r), y + .85 * np.sin(r), e, ha="center", va="center", fontsize=13, weight="bold")
def c31(ax):
    x = [0, 14.75, 14.75, 29.5, 29.5, 44]; ax.plot(x, [1, 1, 0, 0, 1, 1], c="#333", lw=2); ax.set_yticks([0, 1]); ax.set_yticklabels(["Yok", "Var"]); ax.set_ylim(-.2, 1.3); ax.set_xticks([0, 5, 10, 15, 20, 25, 30, 35, 40, 45])
    ax.set_xlabel("Geçen süre (Dünya günü)"); ax.set_ylabel("Güneş panelinde\nelektrik üretimi"); ax.grid(alpha=.35); ax.spines[["top", "right"]].set_visible(False)
def c41(ax):
    bos(ax, (0, 10), (0, 6.2)); ax.add_patch(Rectangle((.1, .1), 9.8, 6, fc="#fffdf5", ec="#444", lw=2)); ay(ax, 1.5, 4.9, .75); ax.text(5.8, 4.95, "AY'I TANIYALIM", ha="center", va="center", fontsize=13, weight="bold")
    for i, t in enumerate(("1. Dünya'nın doğal uydusudur.", "2. Kendi ışığını üretir.", "3. Kendi ekseni çevresinde yaklaşık 27 günde döner.", "4. Dünya çevresinde yaklaşık 1 günde dolanır.", "5. Yüzeyinde kraterler ve dağlar bulunur.")): ax.text(.5, 3.6 - i * .72, t, fontsize=10, va="center")
def c42(ax):
    bos(ax, (-1.9, 1.9), (-1.6, 1.6)); _yol(ax, 0, 0, 1.05); _yer(ax, 0, 0, .22)
    for i, a in enumerate((90, 180, 270, 0)):
        r = np.radians(a); x, y = 1.05 * np.cos(r), 1.05 * np.sin(r); ax.add_patch(Circle((x, y), .24, fc="#e0e0e0", ec="#555"))
        if i == 0: ax.plot(x, y - .15, marker="*", ms=11, c="#c62828")
        ax.text(1.5 * np.cos(r), 1.46 * np.sin(r), f"{i+1}.", ha="center", va="center", fontsize=11, weight="bold")
    p, s = np.radians(128), np.radians(145); ok(ax, (1.05 * np.cos(p), 1.05 * np.sin(p)), (1.05 * np.cos(s), 1.05 * np.sin(s)))
def c43(ax):
    v = [46, 18, 7, 2]; ax.bar(range(4), v, color="#9e9e9e", ec="#333", width=.6)
    for i, a in enumerate(v): ax.text(i, a + 1, a, ha="center", fontsize=10)
    ax.set_xticks(range(4)); ax.set_xticklabels(["1-5", "6-20", "21-50", "50'den\nbüyük"]); ax.set_xlabel("Krater çapı (km)"); ax.set_ylabel("Krater sayısı"); ax.set_ylim(0, 54); ax.spines[["top", "right"]].set_visible(False)

CIZ = {
 "P02": (c02, (5.4, 3.3)), "P04": (c04, (4.8, 2.9)),
 "P05": _tab(["Deneme", "Bilyenin\nçapı (cm)", "Bırakma\nyüksekliği (cm)", "Çukurun\ngenişliği (cm)"], [["1", "2", "30", "5"], ["2", "2", "60", "7"], ["3", "4", "60", "11"], ["4", "3", "90", "10"]], (5.4, 2.6), (.19, .25, .3, .26)),
 "P06": _tab(["Tasarım", "Solunacak hava", "Dış duvar", "Dışarıdaki ekiple\nhaberleşme"], [["K", "Pencereden\nalınıyor", "Kalın ve\nyalıtımlı", "Telsiz"], ["L", "Tanklardan\nveriliyor", "Kalın ve\nyalıtımlı", "Telsiz"], ["M", "Tanklardan\nveriliyor", "Tek kat\nince kumaş", "Telsiz"], ["N", "Tanklardan\nveriliyor", "Kalın ve\nyalıtımlı", "Hoparlör"]], (5.8, 3.2), (.17, .29, .25, .29)),
 "P09": _tab(["Kutudaki cisim", "El feneri kapalıyken", "El feneri açıkken"], [["Işıklı oyuncak", "Parlıyor", "Parlıyor"], ["Beyaz top", "Görünmüyor", "Parlak görünüyor"], ["Siyah kadife", "Görünmüyor", "Güçlükle seçiliyor"]], (5.6, 2.1), (.3, .35, .35)),
 "P10": (c10, (5.4, 2.8)),
 "P11": _tab(["Bölge", "Görünen\nrenk", "Sıvı su", "Yüzeydeki madde"], [["Sakinlik Denizi", "Koyu", "Yok", "Koyu renkli kaya, toz"], ["Yağmurlar Denizi", "Koyu", "Yok", "Koyu renkli kaya, toz"], ["Toros Dağları", "Açık", "Yok", "Açık renkli kaya, toz"]], (5.8, 2.3), (.3, .17, .15, .38)),
 "P12": (c12, (5.8, 3.3)), "P13": (c13, (5, 3.7)), "P16": (c16, (5, 3.3)),
 "P20": _tab(["Uydu", "Kendi ekseni çevresinde\nbir tur (gün)", "Gezegeni çevresinde\nbir tur (gün)"], [["K", "4", "8"], ["L", "12", "12"], ["M", "30", "15"], ["N", "7", "7"]], (5.4, 2.5), (.16, .42, .42)),
 "P21": (c21, (5.9, 2.2)), "P22": (c22, (5, 3.9)), "P23": (c23, (6, 2.1)), "P24": (c24, (6, 1.9)), "P25": (c25, (5, 3)), "P26": (c26, (4.2, 4.2)), "P27": (c27, (4, 3.5)),
 "P28": (c28, (5.8, 1.95)), "P29": (c29, (5.6, 2.4)), "P30": (c30, (5.4, 2.5)), "P31": (c31, (5.4, 2.6)),
 "P40": _tab(["Bölge", "En düşük ve en\nyüksek sıcaklık", "Güneş alma\ndurumu", "Yer altında\nbuz"], [["K", "−130 °C / 120 °C", "2 hafta ışık,\n2 hafta karanlık", "Yok"], ["L", "−60 °C / −10 °C", "Neredeyse\nsürekli ışık", "Yakınında var"], ["M", "−230 °C / −220 °C", "Hiç ışık\nalmıyor", "Var"]], (5.8, 2.8), (.13, .32, .3, .25)),
 "P41": (c41, (5.2, 3.3)), "P42": (c42, (4.2, 3.6)), "P43": (c43, (5, 3)),
}

GEM = {
 "P01": ("Four equal panels in a 2 by 2 grid. Top row: the same single astronaut boot print seen from above in fine grey Moon dust, with parallel ridges of the sole; the top-left and the top-right print are both perfectly crisp and identical, small pebbles unchanged. Bottom row: the same single sports shoe print seen from above in yellow beach sand; in the bottom-left panel it is crisp, in the bottom-right panel it is almost erased, with a blurred outline, wind ripples and drifted sand grains covering it. Between the left and the right panel of each row a thin plain grey arrow pointing right (time passing). No people, no shoes, no sea waves, no rain drops visible.", ["İlk gün", "Uzun süre sonra"]),
 "P03": ("Two panels side by side, side view, same scale. Left panel: a strip of green land at the bottom, a light-blue layer of air above it; a small rock coming from the upper left is glowing with a bright fiery trail inside the blue layer and is shrinking to tiny sparks far above the ground; the ground is flat and undamaged. Right panel: a strip of grey dusty Moon ground at the bottom, plain black sky directly above it with no coloured layer; an identical rock coming from the upper left along the same path has no fire and no trail and is about to touch the ground, and the ground already has three bowl-shaped craters of different sizes. No spacecraft, no people.", ["Dünya", "Ay"]),
 "P07": ("One wide scene: a film set showing the surface of the Moon. Black sky, grey dusty ground. Four separate elements far apart from left to right: (1) a bowl-shaped crater with a raised rim, a small red STAR marker next to it; (2) a narrow blue flowing stream with ripples, a small red CIRCLE marker next to it; (3) a grey rocky hill, a small red TRIANGLE marker next to it; (4) a white rain cloud with falling drops, a small red SQUARE marker next to it. A film camera on a tripod and a clapperboard without writing in the right foreground. No astronaut, no Earth in the sky, no flag.", []),
 "P08": ("One panel: an astronaut in a white space suit standing on the grey dusty Moon surface next to a small four-legged landing vehicle. The sky is completely black. The ground and the front of the suit are brightly lit by sunlight coming from the left; the astronaut and the vehicle both cast long, sharp-edged dark shadows toward the right. A few boot prints and one small crater in the ground. A small blue-white Earth low in the black sky. The Sun itself is outside the picture. No lamps, no stars, no flag.", []),
 "P14": ("One large front view of a single standing astronaut in a complete white Moon suit, arms slightly away from the body. Four small plain red marker shapes, each connected with a thin line to a part: a STAR to the antenna and microphone unit on top of the backpack beside the helmet; a TRIANGLE to a round cut-away window on the upper arm that clearly shows the suit fabric made of many thin layers; a CIRCLE to the thick ridged sole of the boot; a SQUARE to the hose that runs from the big backpack tank to the helmet. White background, no Moon landscape.", []),
 "P15": ("Two panels side by side, each showing a spacecraft of identical body and size coming down over the grey cratered Moon surface under a black sky. Left panel: the craft hangs under a large open round red-and-white parachute with straight lines, its engine is off, no flame. Right panel: the craft has no parachute; a rocket engine under it blows a bright flame downward toward the ground, four folding legs are open. The craft are at the same height. No motion lines, no people, no crash.", ["K", "L"]),
 "P17": ("Four clay models of balls on identical small wooden stands in one row, all balls the same size, front view. Ball 1: blue and green patches with white swirling clouds. Ball 2: light and dark grey dry-looking surface with many round bowl-shaped dents of different sizes and a few raised hills. Ball 3: bright orange-yellow with flame-like tongues sticking out all around and a few dark spots. Ball 4: tan and cream horizontal stripes with a wide flat ring around it. Plain white background, no other objects.", ["K", "L", "M", "N"]),
 "P18": ("One night scene on a dark country road, side view, four light-related objects well separated from left to right: a glowing street lamp (red STAR marker above it); a parked bicycle whose round rear reflector shines brightly because the headlight beam of a car coming from the right edge falls on it (red TRIANGLE marker above the bicycle); a small glowing firefly in the grass (red CIRCLE marker above it); a burning candle inside a glass lantern on a stone wall (red SQUARE marker above it). The car headlight beam is clearly drawn as a light cone that reaches the bicycle reflector. No Moon, no stars, no people.", []),
 "P19": ("Four rock samples in one row inside a museum showcase, each on an identical small grey pedestal, all about the same size, close-up. Sample 1: a flat beige stone with a clear leaf fossil imprint. Sample 2: a smooth, rounded, egg-shaped river pebble with green moss on one side. Sample 3: an angular dark grey dry rock with sharp edges and many tiny round impact pits on its surface. Sample 4: a pale stone in which small sea shells are embedded. No labels, no people.", ["K", "L", "M", "N"]),
 "P32": ("Two panels side by side in an amusement park. Left panel: a round merry-go-round seen slightly from above; a man stands still exactly at the centre column; four identical horses are fixed on the turning platform around him, every horse pointing along the circle so that the same left side of each horse always faces the man; a girl rides one horse. Right panel: a Ferris wheel seen from the front, with a lamp at its hub and four identical cabins at the top, right, bottom and left; all cabins hang upright, so the top cabin turns its floor to the hub and the bottom cabin turns its roof to the hub. A thin curved arrow shows the turning direction in each panel. No other rides.", ["Atlıkarınca", "Dönme dolap"]),
 "P33": ("Three panels side by side, each seen from above at an angle in an empty school gym, each with the same boy in a yellow T-shirt and the same girl in a blue T-shirt. Panel 1: the girl sits on a stool; the boy stands on one spot beside her and spins around himself, shown by a small circular arrow around his feet. Panel 2: the girl sits on a stool in the centre; the boy walks on a large circle drawn on the floor around her, shown by a long curved arrow along that circle. Panel 3: the girl and the boy walk side by side along a straight line, shown by one straight arrow. No ball, no lamp, no other children.", ["1", "2", "3"]),
 "P34": ("Two panels side by side, aerial view at an angle, same scale. Left panel: a sharp-rimmed, bowl-shaped crater in grey dusty ground, clear raised rim, several smaller craters around it, no plants, black sky at the horizon. Right panel: an old, worn, round crater on Earth; its rim is low and rounded and partly missing, a lake with a small stream fills its bottom, trees and grass grow on the slopes, blue sky with clouds. No buildings, no people, no falling rock.", ["K", "L"]),
 "P35": ("One panel, neat front view of a white laboratory table with materials for one experiment: two identical transparent glass jars with lids, a kettle with warm water, two identical glass thermometers without numbers, a roll of bubble wrap, one measuring cup without marks, and one plain stopwatch without digits. Everything is separate, nothing is assembled. No people, no ice, no fire.", []),
 "P36": ("One panel in a classroom: a girl holds a grey styrofoam ball at arm's length; one red star sticker is on the ball. A classroom globe stands on a table in the middle. A dashed circle is drawn on the floor around the table and the girl stands on this circle. The star sticker on the ball faces the globe. A boy sits behind the globe at the centre of the circle and looks at the ball. No lamp, no other balls, no arrows.", []),
 "P37": ("One wide scene on the grey cratered Moon surface under a black sky, side view. In the centre a large sealed transparent dome with a thick double wall and a small airlock door; inside the dome there are green tomato plants in soil beds, an air tank with a pipe, a water tank with a hose and a glowing heater. Outside the dome, on the bare grey ground, one identical flower pot with a completely dried, brown, collapsed plant. No astronaut, no Earth, no flag, no solar panels.", []),
 "P38": ("Two panels side by side, each showing one full grey Moon disc of the same size on a black background, evenly lit. Left disc: large connected dark smooth patches cover nearly the upper half and the left side, few big craters, one bright rayed crater near the bottom. Right disc: almost completely light grey, crowded with hundreds of craters of many sizes, only two very small dark patches. No spacecraft, no stars, no Earth.", ["1. fotoğraf", "2. fotoğraf"]),
 "P39": ("One close-up scene on the grey Moon surface under a black sky: a plain orange cloth flag without any symbol on a vertical metal pole. A second thin horizontal metal rod is attached at the top of the pole and runs through the upper hem of the cloth, so the cloth hangs open like a small curtain with a few still wrinkles. Boot prints around the pole. The horizontal rod must be clearly visible. No wind lines, no astronaut, no other flag, no Earth.", []),
 "P44": ("Two spheres of the same drawn size side by side on a plain dark background, both seen from space, both lit from the left so that the right third is dark. Left sphere: Earth with blue oceans, green and brown land, white cloud swirls and a thin light-blue glowing air layer around its edge. Right sphere: the Moon, light and dark grey, many craters, a sharp edge with no layer around it, no clouds, no blue. No spacecraft, no stars.", ["Dünya", "Ay"]),
}
def t(tip, kalip, kurgu, z, k, s, cel, coz, g=None, islev=None, dogru=None, baglam=True):
    x = dict(tip=tip, kalip=kalip, kurgu=kurgu, z=z, k=k, s=s, cel=cel, coz=coz, baglam=baglam)
    if g: x.update(g=g, islev=islev)
    if dogru is not None: x.update(sira=True, dogru=dogru)
    else: x["cel"] = [None] + cel
    return x
T = [
t("neden_sonuc", "görselli", "KG17", "kolay", "Deniz, bir belgeselde Ay toprağındaki astronot izi ile kumsaldaki ayakkabı izinin zamanla nasıl değiştiğini karşılaştırıyor.\n\n**Fotoğraflarda izlerin farklı değişmesinin nedeni hangisidir?**",
 ["Ay'da izi silecek rüzgâr ve yağmurun oluşmaması", "Ay'da izi örtecek toz ve toprağın bulunmaması", "Ay yüzeyinin tümüyle sert buzla kaplı olması", "Ay yüzeyine hiç Güneş ışığı ulaşmaması"],
 ["İz zaten tozun üzerinde oluşmuştur; fotoğrafta toz açıkça görülür.", "Buzdaki izi düşünür; oysa yüzey kaya ve tozdan oluşur.", "Ay'ı karanlık bir yer sanır; Ay'ın Güneş'e bakan yarısı ışık alır."],
 "Üst sıradaki Ay izi uzun süre sonra da aynıdır, alt sıradaki kumsal izi ise silinmiştir. Dünya'da izleri rüzgâr ve su bozar. Ay'ın atmosferi yok denecek kadar ince olduğu için orada rüzgâr ve yağmur oluşmaz; iz çok uzun süre kalır.", "P01", "Öğrenci hangi izin bozulduğunu yalnız fotoğraflardan görür."),
t("veri_yorumlama", "grafikli", "KG3", "kolay", "Ölçüm sonuçlarını karşılaştıran bir araştırmacı, Dünya'daki ve Ay'daki birer noktanın yüzey sıcaklığını grafiğe aktarıyor ama gök cisimlerinin adını yazmayı unutuyor.\n\n**Grafikteki K ve L ile ilgili hangi yorum doğrudur?**",
 ["L Ay'dır; ısıyı tutacak bir atmosfer olmadığı için sıcaklık çok değişir.", "K Ay'dır; Dünya'dan küçük olduğu için sıcaklık az değişir.", "L Dünya'dır; Güneş'e yakın olduğu için sıcaklık çok yükselir.", "K Ay'dır; yüzeyi hep karanlık olduğu için sıcaklık az değişir."],
 ["Gök cisminin küçük olmasını az ısınıp soğumaya bağlar; değişimi belirleyen atmosferdir.", "120 °C'yi Dünya için olağan sayar ve sıcaklığı yalnız uzaklıkla açıklar.", "Ay'ın gündüzü olmadığını sanır; oysa Ay'da da gündüz ve gece vardır."],
 "K'nin sıcaklığı 10 °C ile 28 °C arasında, L'ninki −140 °C ile 120 °C arasında değişir. Dünya'nın atmosferi gündüz aşırı ısınmayı, gece aşırı soğumayı önler. Ay'da böyle bir örtü olmadığı için çok büyük fark gösteren L, Ay'a aittir.", "P02", "Öğrenci iki yüzeyin sıcaklık farkını yalnız grafikten okur."),
t("varsayim", "görselli", "KG5", "orta", "Gökyüzü kulübünün hazırladığı iki çizimde, aynı büyüklükteki göktaşları Dünya'ya ve Ay'a yaklaşmaktadır.\n\n**Çizimler dikkate alınırsa Ay'ın Dünya'daki gibi kalın bir atmosferi olsaydı ne olurdu?**",
 ["Yüzeyde yeni oluşan krater sayısı azalırdı.", "Ay'a yaklaşan göktaşı sayısı artardı.", "Yüzeydeki eski kraterler bir anda silinirdi.", "Göktaşları yüzeye daha hızlı çarpardı."],
 ["Atmosferin göktaşlarını çektiğini sanır; atmosfer onların sayısını artırmaz.", "Atmosferin etkisini abartır; eski kraterler ancak çok uzun sürede aşınabilir.", "Havanın göktaşını hızlandırdığını sanır; hava göktaşını yavaşlatır ve ısıtır."],
 "Dünya çiziminde göktaşı havada yanıp küçülüyor, Ay çiziminde ise yüzeye kadar ulaşıyor. Ay'ın kalın bir atmosferi olsaydı küçük göktaşlarının çoğu yanar, yüzeye daha az göktaşı çarpardı. Böylece yeni oluşan krater sayısı azalırdı.", "P03", "Öğrenci göktaşının atmosferde yandığını, Ay'da yüzeye ulaştığını görselden görür."),
t("surec_siralama", "görselli", "KG17", "zor", "Uzay aracının üstten çektiği fotoğrafı inceleyen Ilgaz, kenarları birbirini kesen üç krater görüyor. Yeni oluşan kraterin, altında kalan eski kraterin kenarını bozduğunu biliyor.\n\n**Fotoğrafın çizimine göre kraterlerin eskiden yeniye sıralanışı nasıldır?**",
 ["L – M – K", "M – L – K", "K – M – L", "L – K – M"],
 ["En büyük krateri en eski sanıp büyükten küçüğe sıralar.", "Sırayı ters kurar; yeniden eskiye doğru sıralama yapar.", "K'nin M'nin kenarını bozduğunu gözden kaçırıp K'yi M'den önce sayar."],
 "L'nin sağ kenarı M tarafından bozulmuştur; demek ki M, L'den sonra oluşmuştur. K ise M'nin kenarının üstündedir, yani en son oluşmuştur. Sıralama L, M, K olur; kraterlerin büyüklüğü oluşma sırasını göstermez.", "P04", "Öğrenci hangi kraterin hangisinin kenarını bozduğunu yalnız çizimden belirler."),
t("deney_tasarimi", "tablolu", "KG11", "orta", "Krater oluşumunu araştıran öğrenciler, un dolu bir kaba bilyeler bırakıyor. Her denemede açılan çukurun genişliğini ölçüp tabloya yazıyorlar.\n\n**Çarpan cismin büyüklüğünün çukura etkisini görmek için hangi iki deneme karşılaştırılmalıdır?**",
 ["1 ve 2", "1 ve 4", "2 ve 3", "3 ve 4"],
 ["Bu denemelerde bilyeler aynıdır; yalnız bırakma yüksekliğinin etkisi görülür.", "Bilyenin çapıyla birlikte yükseklik de değişmiştir; etkiler ayrılamaz.", None, "Hem çap hem yükseklik farklıdır; hangisinin etkili olduğu anlaşılamaz."],
 "Bir değişkenin etkisini görmek için yalnız o değiştirilir, ötekiler aynı tutulur. 2 ve 3. denemelerde bırakma yüksekliği 60 cm'dir, bilyelerin çapı 2 cm ve 4 cm'dir. Çukur 7 cm'den 11 cm'ye genişlediği için bu çift büyüklüğün etkisini gösterir.", "P05", "Öğrenci hangi denemede neyin değiştiğini yalnız tablodan okur.", dogru="2 ve 3"),
t("oncullu", "öncüllü", "KG15", "kolay", "Ses, yayılmak için hava gibi bir maddeye ihtiyaç duyar; ışık ve radyo dalgaları ise boşlukta da yayılır. İki astronot, Ay yüzeyinde birbirinden 20 metre uzakta çalışmaktadır.\n\nI. Yüksek sesle bağırmak\nII. El işareti yapmak\nIII. Telsizle konuşmak\n\n**Astronotlar bu yollardan hangileriyle haberleşebilir?**",
 ["Yalnız I", "Yalnız III", "I ve II", "II ve III"],
 ["Dünya'daki alışkanlığı Ay'a taşır; Ay'da sesi iletecek hava yok denecek kadar azdır.", "El işaretinin ışık sayesinde görüldüğünü ve boşlukta da işe yaradığını unutur.", "Telsizin radyo dalgasıyla çalıştığını gözden kaçırır, sesin yayıldığını sanır.", None],
 "Ay'ın atmosferi yok denecek kadar incedir; bu yüzden bağırınca ses arkadaşa ulaşmaz ve I işe yaramaz. El işareti ışık sayesinde görülür, II işe yarar. Telsiz radyo dalgası kullandığı için III de işe yarar.", dogru="II ve III"),
t("karar", "tablolu", "KG8", "orta", "Bir yarışmada öğrenciler Ay'da bir hafta yaşanabilecek üsler tasarlıyor. Jüri, Ay'ın koşullarına her yönüyle uygun olan tasarıma ödül verecektir.\n\n**Tablodaki tasarımlardan hangisi ödülü almalıdır?**",
 ["L", "K", "M", "N"],
 ["Ay'da solunabilecek hava yoktur; pencereyi açmak içerideki havayı da kaybettirir.", "İnce kumaş, gündüz ile gece arasındaki çok büyük sıcaklık farkından korumaz.", "Hoparlörün sesi havasız ortamda dışarıdaki ekibe ulaşmaz."],
 "Ay'da solunacak hava yoktur, sıcaklık çok değişir ve ses yayılmaz. Tabloda hava tankı, yalıtımlı duvar ve telsizi birlikte bulunduran tek tasarım L'dir. K havada, M duvarda, N ise haberleşmede Ay'ın koşullarına uymaz.", "P06", "Öğrenci her tasarımın hangi koşulu karşıladığını yalnız tablodan okur."),
t("hata_bulma", "görselli", "KG4", "kolay", "Yönetmen Sevgi, Ay yüzeyinde geçen bir filmin dekorunu denetliyor. Dekordaki bazı ögelerin yanına işaret konmuştur.\n\n**Bilimsel gerçeklere uymadığı için hangi işaretlerin yanındaki ögeler dekordan çıkarılmalıdır?**",
 ["Daire ve kare", "Yıldız ve üçgen", "Yıldız ve daire", "Üçgen ve kare"],
 ["Krateri ve tepeyi Ay'da olmaz sanır; ikisi de Ay yüzeyinde bulunur.", "Akarsuyu doğru bulur ama krateri de yanlış sayar; kraterler Ay'da çok yaygındır.", "Yağmur bulutunu doğru bulur ama Ay'da tepe ve dağ olmadığını sanır."],
 "Daire akarsuyun, kare yağmur bulutunun yanındadır. Ay yüzeyinde sıvı su akmaz, atmosfer yok denecek kadar ince olduğu için bulut ve yağmur da oluşmaz. Yıldızın yanındaki krater ile üçgenin yanındaki tepe ise Ay'da gerçekten bulunur.", "P07", "Öğrenci hangi işaretin hangi ögeye ait olduğunu yalnız sahneden görür."),
t("kanit_secme", "görselli", "KG18", "zor", "Tolga, Ay'da çekilmiş bir fotoğrafa bakıp \"Gökyüzü simsiyah, demek ki fotoğraf gece çekilmiş.\" diyor. Ablası ise fotoğrafın gündüz çekildiğini söylüyor.\n\n**Fotoğraftaki hangi ayrıntı ablanın görüşünü destekler?**",
 ["Astronotun yere düşen belirgin gölgesi", "Yerdeki ayakkabı izleri ve küçük krater", "Gökyüzünde Dünya'nın görünmesi", "Gökyüzünün tamamen siyah olması"],
 ["Yüzeyin tozlu ve kraterli olduğunu gösterir; çekim zamanı hakkında bilgi vermez.", "Dünya, Ay'dan gündüz de gece de görülebilir; zamanı belirlemez.", "Ay'da gökyüzü gündüz de siyahtır; bu ayrıntı iki görüşü birbirinden ayırmaz."],
 "Gölge, cisme güçlü bir ışık geldiğini gösterir. Aydınlık yer ve keskin gölgeler, Güneş'in o anda Ay'ın o bölgesini aydınlattığının kanıtıdır. Gökyüzünün siyah olması geceyi göstermez; Ay'da ışığı dağıtacak yeterli atmosfer yoktur.", "P08", "Öğrenci gölgeleri ve aydınlık zemini yalnız fotoğrafta görür."),
t("deney_yorumlama", "tablolu", "KG12", "orta", "Karanlık bir kutunun içine sırayla üç cisim konuyor. Pelin, delikten bakıp cisimleri el feneri kapalıyken ve açıkken gözlüyor. El feneri Güneş'i temsil ediyor.\n\n**Tablodaki gözlemlere göre Ay'ı en iyi hangi cisim temsil eder?**",
 ["Beyaz top; çünkü yalnız üzerine ışık gelince parlak görünür.", "Işıklı oyuncak; çünkü ışık gelmese de parlak görünür.", "Siyah kadife; çünkü ışık gelse de güçlükle görünür.", "Işıklı oyuncak; çünkü iki durumda da aynı görünür."],
 ["Ay'ın kendi ışığını ürettiğini sanır; bu davranış Güneş gibi ışık kaynaklarına uyar.", "Ay'ın karanlık bir cisim olduğu için ışığı yansıtmadığını düşünür.", "Ay'ın parlaklığının Güneş'ten bağımsız olduğunu varsayar."],
 "Ay kendi ışığını üretmez, Güneş'ten gelen ışığı yansıtır. Tabloda fener kapalıyken görünmeyip fener açılınca parlayan cisim beyaz toptur. Işıklı oyuncak fener kapalıyken de parladığı için ışık kaynağına örnektir.", "P09", "Öğrenci cisimlerin iki durumdaki görünüşünü yalnız tablodan okur."),
t("veri_yorumlama", "görselli", "KG15", "orta", "Bilim insanları, Ay'ın kutuplarına yakın kraterlerde su buzu bulundu. Buz, Güneş ışığı alan yerlerde kısa sürede yok oluyor. Bu bölgede Güneş ışınları hep alçaktan ve çizimdeki gibi eğik gelir.\n\n**Buz aramak için hangi noktaya sonda göndermek en uygundur?**",
 ["K", "L", "M", "N"],
 ["K noktası kraterin dışındadır; önünde ışığı kesen bir engel yoktur.", None, "M kraterin içinde olsa da ışınlar tam bu duvara ulaşmaktadır.", "N açık alandadır; bölge Güneş ışığından korunmaz."],
 "Buzun kalabilmesi için noktanın Güneş ışığı almaması gerekir. Çizimde ışınlar kraterin sol kenarının üstünden geçip karşı duvara, yani M'ye ulaşır. Tabandaki L noktası ise yüksek kenarın gölgesinde kalır; buz en çok burada korunur.", "P10", "Öğrenci ışınların hangi noktaya ulaşmadığını yalnız çizimden belirler.", dogru="L"),
t("gorus_degerlendirme", "tablolu", "KG18", "kolay", "Zehra, bir Ay haritasında \"Sakinlik Denizi\" adını görünce Ay'ın koyu yerlerinin suyla dolu olduğunu düşünüyor ve bir kaynaktan bilgi topluyor.\n\n**Zehra'nın topladığı bilgilere göre düşüncesi nasıl düzeltilmelidir?**",
 ["Koyu yerler su değil, koyu renkli kaya ve tozla kaplıdır.", "Koyu yerler su değil, hiç ışık almayan çukurlardır.", "Koyu yerler sığ, açık renkli yerler ise derin sulardır.", "Koyu yerler sudur, ancak bu su yaz aylarında kurur."],
 ["Koyuluğu ışık almamaya bağlar; tabloda rengin nedeni kaya ve toz olarak verilmiştir.", "Rengi su derinliğiyle açıklar; tabloda hiçbir bölgede sıvı su yoktur.", "Adın \"deniz\" olmasına güvenir; tablo bu bölgelerde sıvı su olmadığını gösterir."],
 "Tabloda iki \"deniz\"in de sıvı su sütununda \"Yok\" yazar. Bu bölgeler koyu renkli kaya ve toz bulunduğu için koyu görünür. \"Deniz\" adı eskiden verilmiş bir addır; bölgede su olduğunu göstermez.", "P11", "Öğrenci bölgelerdeki su ve kaya bilgisini yalnız tablodan alır."),
t("dallanmis_agac", "görselli", "KG15", "kolay", "Bilgi yarışmasında Koray'dan ilk kutudan başlaması, her cümle için D (doğru) ya da Y (yanlış) yolunu izlemesi isteniyor.\n\n**Hiç hata yapmayan Koray, şemadaki hangi çıkışa ulaşır?**",
 ["1", "2", "3", "4"],
 ["Ay'ın parlak görünmesine bakarak kendi ışığını ürettiğini kabul eder.", None, "Ay'ın Dünya'nın uydusu olmadığını sanıp ilk kutuda Y yoluna girer.", "İlk kutuda yanlış yola girer, sonra da Ay'da krater olmadığını düşünür."],
 "Ay, Dünya'nın doğal uydusudur; ilk kutudan D yoluyla çıkılır. Sonraki kutudaki \"Ay, kendi ışığını üretir.\" cümlesi yanlıştır, çünkü Ay Güneş ışığını yansıtır. Y yolu Koray'ı 2 numaralı çıkışa götürür.", "P12", "Öğrenci cümleleri ve çıkışlara giden yolları yalnız şemadan izler.", dogru="2"),
t("karsilastirma", "görselli", "KG16", "kolay", "Bir uzay aracı Ay'a hangi yönden yaklaşırsa yaklaşsın, karşısında hep daire biçiminde bir gök cismi görüyor. Sınıfta dört cismin üç yönden görünüşü çiziliyor.\n\n**Çizelgedeki cisimlerden hangisi Ay'ın biçimine uygundur?**",
 ["M", "K", "L", "N"],
 ["Yalnız önden görünüşe bakar; yandan bakınca bu cisim ince bir tabak gibidir.", "Önden daire görmeyi yeterli sayar; bu cisim yandan dikdörtgen görünür.", "Bir yüzü düz bir yarım küreyi seçer; yandan görünüşü daire değildir."],
 "Her yönden daire görünen cisim küredir. Çizelgede önden, yandan ve üstten görünüşü daire olan tek cisim M'dir. Ötekiler yalnız önden daire görünür; Ay düz bir tabak ya da yarım küre değildir.", "P13", "Öğrenci cisimlerin üç yönden görünüşünü yalnız çizelgede görür."),
t("karar", "görselli", "KG8", "kolay", "Müzede sergilenen Ay giysisinin dört parçasına işaret konmuştur. Rehber, her parçanın Ay'ın bir özelliği yüzünden gerekli olduğunu anlatıyor.\n\n**Çok sıcak gündüz ve çok soğuk geceden koruyan parça hangi işaretle gösterilmiştir?**",
 ["Üçgen", "Yıldız", "Daire", "Kare"],
 ["Yıldız telsizi gösterir; telsiz sesin yayılmadığı ortamda haberleşmek içindir.", "Daire botun tabanını gösterir; bu parça tozlu yüzeyde yürümeyi kolaylaştırır.", "Kare hava hortumunu gösterir; bu parça solunacak hava olmadığı için gereklidir."],
 "Üçgen, giysinin çok katlı kumaşını göstermektedir. Üst üste katlar ısının geçişini yavaşlatır ve astronotu büyük sıcaklık farkından korur. Telsiz haberleşmeyi, hortum solunumu, bot tabanı ise yürümeyi sağlar.", "P14", "Öğrenci işaretlerin hangi parçaya ait olduğunu yalnız görselden belirler."),
t("karar", "uzun şıklı", "KG8", "orta", "İki mühendis, Ay'a yumuşak iniş yapacak insansız araç için K ve L tasarımlarını öneriyor. Araçların iniş yöntemi dışında bir farkı yoktur.\n\n**Tasarımlardan hangisi seçilmelidir ve bunun gerekçesi nedir?**",
 ["L; Ay'da hava yok denecek kadar az olduğundan paraşüt işe yaramaz, motor aracı yavaşlatabilir.", "K; Ay'da rüzgâr esmediğinden paraşüt savrulmaz, araç istenen yere yavaşça iner.", "L; Ay'daki sert rüzgâr paraşütü koparabileceğinden motorla inmek daha güvenlidir.", "K; Ay Dünya'dan küçük olduğundan küçük bir paraşüt bile aracı yavaşlatmaya yeter."],
 ["Rüzgâr olmadığı doğrudur ama paraşütün çalışması için de hava gerekir.", "Doğru tasarımı seçer ama Ay'da rüzgâr estiğini sanır; hava olmayınca rüzgâr da olmaz.", "Paraşütün işini Ay'ın büyüklüğüne bağlar; paraşütü yavaşlatan havadır."],
 "K paraşütle, L aşağıya alev püskürten motorla iniyor. Paraşüt, havaya çarparak yavaşlatır; Ay'ın atmosferi yok denecek kadar ince olduğu için bu yöntem çalışmaz. Motor havaya ihtiyaç duymadan aracı yavaşlatır, bu yüzden L seçilmelidir.", "P15", "Öğrenci hangi tasarımın paraşüt, hangisinin motor kullandığını yalnız görselden görür."),
t("model_benzetme", "görselli", "KG7", "kolay", "Bir oyun tasarımcısı, Güneş, Dünya ve Ay'dan esinlenerek hayalî bir gök sistemi çiziyor. Kesikli çizgiler gök cisimlerinin izlediği yolları gösteriyor.\n\n**Bu sistemde Ay'ın görevini hangi gök cismi üstlenir?**",
 ["K", "L", "M", "N"],
 ["K ortadaki yıldızın çevresinde dolanır ve bir uydusu vardır; Dünya'ya benzer.", None, "M doğrudan yıldızın çevresinde dolanır ve uydusu yoktur; bir gezegendir.", "N ortadadır ve ötekiler onun çevresinde dolanır; Güneş'e benzer."],
 "Ay bir uydudur, yani bir gezegenin çevresinde dolanır. Çizimde K'nin çevresindeki küçük yolu izleyen cisim L'dir. K ve M ortadaki N'nin çevresinde dolandığı için gezegen, N ise yıldızdır.", "P16", "Öğrenci hangi cismin hangisinin çevresinde dolandığını yalnız çizimden görür.", dogru="L"),
t("model_benzetme", "görselli", "KG12", "kolay", "Oyun hamurundan gök cisimleri yapan dört arkadaş, modellerini aynı büyüklükte hazırlayıp yan yana sergiliyor.\n\n**Ay'ın yüzey özelliklerini gösteren model hangisidir?**",
 ["L", "K", "M", "N"],
 ["Mavi su ve beyaz bulutları Ay'a ait sanır; bu model Dünya'yı gösterir.", "Ay'ı parlak görünce ateşli bir yüzey düşünür; bu model Güneş'i gösterir.", "Halkalı gök cismini Ay sanır; Ay'ın çevresinde halka yoktur."],
 "Ay'ın yüzeyi gri, kuru, tozlu ve kraterlidir; bulutu, denizi ve halkası yoktur. Üzerinde irili ufaklı çanak biçimli çukurlar ve tepeler bulunan gri model L'dir. Mavi yeşil ve bulutlu olan Dünya'ya, alevli olan Güneş'e benzer.", "P17", "Öğrenci modellerin yüzey ayrıntılarını yalnız görselden görür."),
t("model_benzetme", "görselli", "KG12", "orta", "Gece yolculuğu yapan Alper, çevresinde dört parlak nesne görüyor. Bunlardan birinin parlama biçimini Ay'ın parlamasına benzetiyor.\n\n**Alper'in Ay'a benzettiği nesnenin yanında hangi işaret vardır?**",
 ["Üçgen", "Yıldız", "Daire", "Kare"],
 ["Sokak lambası elektrikle kendi ışığını üretir; Ay ise ışık üretmez.", "Ateş böceği küçük ve doğal olsa da ışığını kendi vücudunda üretir.", "Mum yanarken ışık yayar; bu durum Ay'a değil, Güneş'e benzer."],
 "Ay, Güneş'ten gelen ışığı yansıttığı için parlak görünür. Bisikletin reflektörü de ancak otomobilin farı ona ışık gönderince parlar; işareti üçgendir. Sokak lambası, ateş böceği ve mum ise kendi ışığını üretir.", "P18", "Öğrenci reflektöre far ışığı geldiğini ve işaretleri yalnız sahneden görür."),
t("kanit_secme", "görselli", "KG18", "orta", "Doğa tarihi müzesinde etiketleri düşen dört taştan biri Ay'dan getirilmiştir. Görevli, Ay'ın özelliklerini düşünerek bu taşı bulmaya çalışıyor.\n\n**Ay'dan getirilmiş olabilecek taş hangisidir?**",
 ["M", "K", "L", "N"],
 ["Yaprak izi, taşın bitkilerin yaşadığı bir yerde oluştuğunu gösterir.", "Yuvarlak biçimi akarsuyun aşındırmasına, yosunu ise canlılığa işaret eder.", "Deniz kabukları taşın suda, canlıların arasında oluştuğunu gösterir."],
 "Ay'da canlı ve akarsu yoktur, yüzeye ise göktaşları çarpar. M taşı köşeli ve kurudur, üzerinde çarpma çukurcukları vardır. Yaprak izi, deniz kabuğu ve yosun canlılığın; yuvarlanmış biçim akan suyun izidir.", "P19", "Öğrenci taşlardaki izleri yalnız görselden görür."),
t("olumsuz_kok", "bağlam", "KG2", "kolay", "Radyo tiyatrosunda \"Ay İstasyonu Hava Durumu\" bölümü yazılıyor. Metin danışmanı, Ay'ın özelliklerine uymayan cümleyi metinden çıkaracaktır.\n\n**Danışmanın çıkarması gereken, Ay için <u>söylenemeyecek</u> cümle hangisidir?**",
 ["\"Akşama doğru rüzgâr tozları savuracak.\"", "\"Gece yüzey sıcaklığı çok düşecek.\"", "\"Öğle vakti gökyüzü yine siyah olacak.\"", "\"Bu hafta da yağmur beklenmiyor.\""],
 ["Ay'da ısıyı tutacak atmosfer olmadığı için gece çok soğuktur; cümle doğrudur.", "Işığı dağıtacak yeterli hava olmadığından gökyüzü gündüz de siyahtır; cümle uygundur.", "Ay'da bulut ve yağmur oluşmaz; yağmur beklenmemesi gerçeğe uyar."],
 "Rüzgâr, havanın yer değiştirmesidir. Ay'ın atmosferi yok denecek kadar ince olduğu için tozları savuracak rüzgâr esmez. Soğuk gece, siyah gökyüzü ve yağmursuz hava ise bu özelliğin doğal sonuçlarıdır."),
t("oncullu", "öncüllü", "KG17", "zor", "Bir öğrenci, \"Ay'ın atmosferi yok denecek kadar incedir.\" bilgisinden sonuçlar çıkarıp defterine yazıyor.\n\nI. Küçük göktaşları bile yanmadan yüzeye ulaşabilir.\nII. Gündüz ile gece arasındaki sıcaklık farkı büyüktür.\nIII. Ay, Dünya'ya hep aynı yüzünü gösterir.\n\n**Hangi cümleler bu bilginin sonucudur?**",
 ["Yalnız II", "I ve II", "II ve III", "I, II ve III"],
 ["Göktaşlarının atmosferde yandığını hatırlamaz ve I'i ilgisiz sayar.", None, "III'ü de sonuç sayar, I'i ise gözden kaçırır; aynı yüzün nedeni harekettir.", "Üç cümle de doğru olduğu için hepsini atmosfere bağlar; III'ün nedeni başkadır."],
 "I sonuçtur; göktaşını yakacak hava olmayınca taş yüzeye ulaşır. II sonuçtur; ısıyı tutacak bir örtü yoktur. III doğru bir bilgidir ama nedeni atmosfer değil, Ay'ın dönme ve dolanma sürelerinin eşit olmasıdır.", dogru="I ve II"),
t("veri_yorumlama", "tablolu", "KG14", "orta", "Hayalî bir gezegenin dört uydusunun hareket süreleri tabloda verilmiştir. Gezegendeki gözlemciler bazı uyduların, Ay'da olduğu gibi, hep aynı yüzünü görüyor.\n\n**Tablodaki sürelere göre hep aynı yüzü görülen uydular hangileridir?**",
 ["K ve M", "L ve N", "M ve N", "K, L ve N"],
 ["Bir süre ötekinin iki katı olunca hareketler uyumlu sanılır; aynı yüz için süreler eşit olmalıdır.", None, "Yavaş dönen uydunun yüzü değişmez sanılır; M'nin süreleri 30 ve 15 gündür, eşit değildir.", "Kısa sürede dönen K de katılmıştır; K bir dolanmada iki kez döndüğü için farklı yüzleri görülür."],
 "Ay'ın hep aynı yüzünün görülmesi, dönme ve dolanma sürelerinin eşit olmasındandır. Tabloda bu süreler L'de 12 ve 12 gün, N'de 7 ve 7 gündür. K'de 4 ve 8 gün, M'de 30 ve 15 gün olduğundan bu uyduların farklı yüzleri görülür.", "P20", "Öğrenci uyduların iki hareket süresini yalnız tablodan okur.", dogru="L ve N"),
t("model_benzetme", "görselli", "KG7", "orta", "Üç grup, Ay'ın hareketini kuzeyden bakarak çiziyor. Kırmızı çubuk, Dünya'dan her zaman görülebilen bir krateri gösteriyor.\n\n**Grupların çizimlerinden hangileri bu krateri doğru yerleştirmiştir?**",
 ["Yalnız L", "Yalnız K", "K ve M", "L ve M"],
 ["Çubuğun hep sağı göstermesini \"aynı yüz\" sanır; bu durumda Dünya'dan farklı yüzler görülür.", "Çubuğun sayfadaki yönüne bakar; iki çizimde de krater her konumda Dünya'ya dönük değildir.", "M'de çubuk düzenli durduğu için kabul edilir; oysa krater hep Dünya'nın ters yönündedir."],
 "Dünya'dan her zaman görülen bir krater, Ay'ın her konumunda Dünya'ya dönük olmalıdır. Bunu yalnız L çizimi gösterir. K'de çubuk hep sağa, M'de hep dışarıya bakar; M'deki krater Dünya'dan hiç görülmez.", "P21", "Öğrenci çubukların her konumdaki yönünü yalnız çizimlerden görür."),
t("kanit_secme", "görselli", "KG16", "zor", "Rol oynama etkinliğinde Asel ortada durup Dünya'yı, Umut onun çevresinde yürüyüp Ay'ı canlandırıyor. Umut, planda siyah üçgenle gösterilen yüzünü hep Asel'e dönük tutuyor.\n\n**1'den 4'e kadar hangi gözlem, Umut'un kendi çevresinde de döndüğünü kanıtlar?**",
 ["Yüzünün sırayla kapıya, dolaba, pencereye ve tahtaya dönmesi", "Yüzünün her durakta yalnız pencereye dönük kalması", "Yüzünün sırayla pencereye, tahtaya, kapıya ve dolaba dönmesi", "Yüzünün yalnız kapı ile pencere arasında yön değiştirmesi"],
 ["Yüzü hep aynı duvara dönük kalsaydı Umut kendi çevresinde dönmemiş olurdu.", "Umut'un baktığı duvarı değil, sırtına yakın olan duvarı yazar.", "Yalnız 1 ve 3 numaralı duraklara bakar; 2 ve 4'teki yönleri hesaba katmaz."],
 "Planda Umut'un yüzü 1'de kapıya, 2'de dolaba, 3'te pencereye, 4'te tahtaya dönüktür. Dört ayrı duvara dönmesi, bir turda kendi çevresinde de döndüğünü gösterir. Ay da Dünya'ya hep aynı yüzünü gösterirken kendi ekseni çevresinde döner.", "P22", "Öğrenci Umut'un her durakta hangi duvara baktığını yalnız plandan okur."),
t("karsilastirma", "görselli", "KG7", "kolay", "Dört öğrenci, Dünya ile Ay'a kuzeyden bakıldığını düşünerek Ay'ın iki hareketini oklarla gösteriyor. Büyük ok dolanmayı, küçük ok dönmeyi anlatıyor.\n\n**Hangi öğrencinin çizimindeki iki ok da doğru yöndedir?**",
 ["M", "K", "L", "N"],
 ["İki oku da saat yönünde çizer; Ay'ın hareketleri kuzeyden saat yönünün tersinedir.", "Dolanma yönü doğrudur ama dönme oku saat yönünde çizilmiştir.", "Dönme yönü doğrudur ama dolanma oku saat yönünde çizilmiştir."],
 "Kuzeyden bakıldığında Ay hem kendi ekseni çevresinde hem de Dünya'nın çevresinde saat yönünün tersine hareket eder. İki okun da saat yönünün tersini gösterdiği çizim M'dir. K'de iki ok, L ve N'de birer ok yanlıştır.", "P23", "Öğrenci okların yönlerini yalnız çizimlerden okur."),
t("hata_bulma", "görselli", "KG4", "orta", "Bilgisayarda animasyon yapan Oğuz, Ay'ın Dünya çevresindeki hareketini kuzeyden görünen dört kareyle hazırlıyor. Kareler 1'den 4'e doğru oynatılınca öğretmeni yönün yanlış olduğunu söylüyor.\n\n**Animasyonun doğru olması için kareler hangi sırayla oynatılmalıdır?**",
 ["4 – 3 – 2 – 1", "2 – 3 – 4 – 1", "3 – 4 – 1 – 2", "1 – 3 – 2 – 4"],
 ["Yalnız başlangıç karesini değiştirir; Ay yine saat yönünde dolanır.", "Filmi ortadan başlatır; karelerin yönü değişmediği için hata sürer.", "Ay'ı karşıdan karşıya sıçratır; böyle düzenli bir dolanma oluşmaz."],
 "Karelerde Ay önce üstte, sonra sağda, altta ve soldadır; bu, saat yönünde bir harekettir. Ay ise kuzeyden bakıldığında saat yönünün tersine dolanır. Kareler sondan başa oynatılırsa Ay sol, alt, sağ, üst sırasını izler ve yön doğru olur.", "P24", "Öğrenci Ay'ın karelerdeki yerini ve yönünü yalnız görselden belirler."),
t("veri_yorumlama", "grafikli", "KG14", "orta", "Gözlemevindeki ekranda, Ay'ın Dünya çevresindeki dolanma sayısı grafikle gösteriliyor. Nazlı, bu grafiği kullanarak Ay'ın kendi ekseni çevresindeki dönmesi için bir hesap yapıyor.\n\n**Grafiğe göre Ay'ın kendi ekseni çevresinde 5 tur dönmesi yaklaşık kaç gün sürer?**",
 ["5", "27", "108", "135"],
 ["Ay'ın her gün bir tur döndüğünü sanır; bu süre Dünya'nın dönmesine aittir.", "Grafikten yalnız bir turun süresini okur, 5 tur için devam etmez.", "Grafikteki düzeni 4. tura kadar sürdürüp bir tur eksik sayar.", None],
 "Grafikte her dolanma yaklaşık 27 gün sürmektedir. Ay'ın dönme süresi dolanma süresine eşit olduğundan bir dönme de yaklaşık 27 gündür. 5 tur için 5 · 27 = 135 gün gerekir.", "P25", "Öğrenci bir dolanmanın süresini yalnız grafikten okur.", dogru="135"),
t("varsayim", "görselli", "KG16", "zor", "Çizimde \"Ay, Dünya'nın çevresinde dolansa ama kendi çevresinde hiç dönmeseydi\" düşüncesi gösterilmiştir. Bu Ay'ın yüzeyi K, L, M ve N bölgelerine ayrılmıştır.\n\n**Dünya'daki bir gözlemci 1'den 4'e kadar sırasıyla hangi bölgeleri karşısında görürdü?**",
 ["M – N – K – L", "K – L – M – N", "M – M – M – M", "K – N – M – L"],
 ["Dünya'ya dönük bölgeyi değil, Dünya'dan en uzaktaki bölgeyi yazar.", "Gerçek Ay'daki gibi hep aynı yüzün görüleceğini sanır; burada Ay dönmemektedir.", "Yan konumlarda uzak bölgeyi, üst ve alt konumlarda yakın bölgeyi alarak karıştırır."],
 "Her konumda Dünya'ya en yakın bölgeye bakılır. 1'de sol taraftaki M, 2'de alttaki N, 3'te sağdaki K, 4'te üstteki L Dünya'ya dönüktür. Yani Ay kendi çevresinde dönmeseydi Dünya'dan her yüzü görülebilirdi.", "P26", "Öğrenci her konumda Dünya'ya dönük bölgeyi yalnız çizimden belirler."),
t("veri_yorumlama", "görselli", "KG15", "orta", "Kuzeyden bakılarak hazırlanan çizimde Ay, P konumundan yola çıkıp ok yönünde ilerleyerek R konumuna geliyor. Ay'ın bir tam dolanması yaklaşık 27 gündür.\n\n**Bu yolculuğun süresi ve Ay'ın bu sırada kendi çevresinde dönme miktarı nedir?**",
 ["Yaklaşık 20 gün; üç çeyrek tur", "Yaklaşık 20 gün; hiç dönmez", "Yaklaşık 7 gün; çeyrek tur", "Yaklaşık 27 gün; bir tam tur"],
 ["Süreyi doğru bulur ama aynı yüzü görmenin dönmemek demek olduğunu sanır.", "P ile R arasındaki kısa yola bakar; Ay okla gösterilen uzun yolu izlemiştir.", "Başlangıç yerine dönülmüş gibi tam tur hesaplar; Ay henüz P'ye ulaşmamıştır."],
 "Kalın çizgi, Ay'ın yolun dörtte üçünü geçtiğini gösterir. 27 günün dörtte üçü yaklaşık 20 gündür. Dönme ve dolanma süreleri eşit olduğu için Ay bu sırada kendi çevresinde de üç çeyrek tur döner.", "P27", "Öğrenci alınan yolun tam turun ne kadarı olduğunu yalnız çizimden okur."),
t("hata_bulma", "görselli", "KG10", "orta", "Ay'ı teleskopla izleyen Beren, dolunay olan dört gecede gördüğü koyu lekeleri çiziyor. Kardeşi, aralarına hayalinden yaptığı bir çizimi karıştırıyor.\n\n**Çizimlerden hangisi Beren'in gözlemi olamaz?**",
 ["M", "K", "L", "N"],
 ["K'deki leke düzeni öteki iki çizimle aynıdır; gerçek gözlemlerle uyumludur.", "L'de lekelerin yeri değişmemiştir; tarih farklı olsa da aynı yüz görülür.", "N son çizim olduğu için farklı sanılır; lekeleri K ve L ile aynıdır."],
 "Ay, Dünya'ya hep aynı yüzünü gösterdiği için koyu lekelerin düzeni aylar sonra da değişmez. K, L ve N çizimlerinde lekeler aynı yerdedir. M'de lekelerin yeri ve büyüklüğü farklıdır; bu çizim gerçek bir gözlem olamaz.", "P28", "Öğrenci leke düzenlerini yalnız çizimleri karşılaştırarak bulur."),
t("gorus_degerlendirme", "görselli", "KG10", "zor", "İnternette \"Ay'ın Dünya'dan görülmeyen yüzü sürekli karanlıktır.\" cümlesini okuyan Baran, bunu Güneş, Dünya ve Ay'ın bir andaki durumunu gösteren çizimle sınıyor.\n\n**Çizimdeki hangi bilgi bu cümleyi çürütür?**",
 ["K, Dünya'dan görülmeyen yüzdür ve burada ışık almaktadır.", "K, Dünya'dan görülen yüzdür ve burada ışık almaktadır.", "L, Dünya'dan görülmeyen yüzdür ve burada karanlıktır.", "L, Dünya'dan görülen yüzdür ve burada ışık almaktadır."],
 ["Aydınlık yüzü Dünya'dan görülen yüz sanır; K, Dünya'nın ters yönündedir.", "L'nin Dünya'ya dönük olduğunu gözden kaçırır; bu bilgi zaten cümleyi çürütmez.", "L'nin yeri doğrudur ama çizimde bu yüze Güneş ışını ulaşmamaktadır."],
 "Dünya sağdadır, bu yüzden Dünya'dan görülen yüz L, görülmeyen yüz K'dir. Güneş ışınları soldan geldiği için K aydınlıktır. Görülmeyen yüzün aydınlık olduğu tek bir durum bile \"sürekli karanlıktır\" sözünü çürütmeye yeter.", "P29", "Öğrenci hangi yüzün Dünya'ya, hangisinin Güneş'e dönük olduğunu yalnız çizimden görür."),
t("karar", "uzun şıklı", "KG16", "zor", "Ay'a kurulacak üç üsten ikisi Dünya ile doğrudan, biri ise aracı bir uydu yardımıyla haberleşecektir. Radyo dalgaları Ay'ın içinden geçemez.\n\n**Çizimdeki üslerden hangisi aracı uyduya ihtiyaç duyar ve bu durum zamanla değişir mi?**",
 ["M; Ay Dünya'ya hep aynı yüzünü gösterdiği için bu durum değişmez.", "M; Ay yarım tur dolanınca bu üs Dünya'ya döneceği için durum değişir.", "K; Ay Dünya'ya hep aynı yüzünü gösterdiği için bu durum değişmez.", "L; Ay kendi çevresinde döndükçe bu üs yer değiştireceği için durum değişir."],
 ["Doğru üssü bulur ama Ay'ın dolanırken dönmediğini varsayar; dönme sayesinde M hep uzakta kalır.", "K tam Dünya'nın karşısındadır; bu üs Dünya ile doğrudan haberleşebilir.", "L kenara yakındır ama Dünya'ya bakan yarıdadır; dönme onu öteki yarıya götürmez."],
 "K ve L, Ay'ın Dünya'ya bakan yarısındadır; M ise ters taraftadır ve Ay'ın kendisi haberleşmeyi engeller. Ay'ın dönme ve dolanma süreleri eşit olduğundan aynı yarı hep Dünya'ya bakar. Bu yüzden M'nin aracı uydu ihtiyacı sürer.", "P30", "Öğrenci üslerin Dünya'ya göre yerini yalnız çizimden görür."),
t("veri_yorumlama", "grafikli", "KG3", "zor", "Ay'ın ekvatoruna yakın bir yere indirilen araç, elektriğini yalnız Güneş panelinden üretiyor. Aracın sağlam olduğu ve hiç yer değiştirmediği biliniyor.\n\n**Grafikteki kayıttan Ay ile ilgili hangi sonuç çıkarılabilir?**",
 ["Aracın bulunduğu yerde gündüz yaklaşık iki hafta sürer.", "Aracın bulunduğu yerde gündüz yaklaşık yarım gün sürer.", "Ay kendi çevresindeki bir turu yaklaşık iki haftada tamamlar.", "Aracın bulunduğu yer yaklaşık bir ay boyunca hep ışık alır."],
 ["Dünya'daki gündüz süresini Ay'a taşır; yatay eksende birim Dünya günüdür.", "Işıklı süreyi tam tur sanır; bir gündüz ve bir gece birlikte yaklaşık bir ay sürer.", "Üretimin 15 ile 30. günler arasında durduğunu gözden kaçırır."],
 "Panel yalnız Güneş ışığı alınca elektrik üretir. Grafikte üretim yaklaşık 15 gün sürmüş, sonra yaklaşık 15 gün durmuş, ardından yeniden başlamıştır. Demek ki bu yerde gündüz de gece de yaklaşık ikişer hafta sürer.", "P31", "Öğrenci ışıklı ve karanlık sürelerin uzunluğunu yalnız grafikten okur."),
t("karsilastirma", "görselli", "KG1", "zor", "Lunaparkta iki oyuncağın merkezinden bakıldığını düşünen Yaman, bunlardan birini Ay ile Dünya'nın modeli olarak kullanmak istiyor. Merkezdeki göz Dünya'yı, dönen parça Ay'ı temsil edecek.\n\n**Uygun olan oyuncak ve gerekçesi hangisidir?**",
 ["Atlıkarınca; merkezden atın hep aynı yanı görülür.", "Dönme dolap; merkezden kabinin hep aynı yanı görülür.", "Atlıkarınca; merkezden atın sırayla her yanı görülür.", "Dönme dolap; merkezden kabinin sırayla her yanı görülür."],
 ["Kabinler hep dik durduğu için merkeze önce tabanı, sonra başka yanı döner.", "Oyuncağı doğru seçer ama atların platforma sabit olduğunu gözden kaçırır.", "Kabinin farklı yanları görülür; Ay'ın ise Dünya'dan hep aynı yüzü görülür."],
 "Ay, Dünya'ya hep aynı yüzünü gösterir. Atlıkarıncada at platforma sabittir; ortadaki kişi hep atın sol yanını görür. Dönme dolapta kabin dik kaldığı için merkezden bazen tabanı, bazen yanı, bazen çatısı görülür.", "P32", "Öğrenci atların ve kabinlerin merkeze göre duruşunu yalnız görselden görür."),
t("karsilastirma", "görselli", "KG2", "kolay", "Drama dersinde sarı tişörtlü Kaan ile mavi tişörtlü Lale üç hareketi canlandırıyor. Lale Dünya'yı, Kaan Ay'ı temsil ediyor.\n\n**Hangi sahnede yalnız Ay'ın dolanma hareketi canlandırılmıştır?**",
 ["Yalnız 2", "Yalnız 1", "1 ve 2", "2 ve 3"],
 ["Kendi çevresinde dönmeyi dolanma sanır; 1. sahnede Kaan yerinden ayrılmaz.", "Dönme ile dolanmayı aynı hareket sayar; 1. sahne dönmeyi gösterir.", "Yer değiştiren her hareketi dolanma sayar; 3. sahnede düz bir yol izlenir."],
 "Dolanma, bir gök cisminin başka bir gök cisminin çevresinde hareket etmesidir. 2. sahnede Kaan, Lale'nin çevresindeki çizgide yürür. 1. sahnede kendi çevresinde döner, 3. sahnede ise ikisi düz bir çizgide yan yana yürür.", "P33", "Öğrenci sahnelerdeki hareketin biçimini yalnız görselden görür."),
t("gorus_degerlendirme", "bağlam", "KG18", "orta", "Üç arkadaş, Ay'ın neden hep aynı yüzünü gördüğümüzü tartışıyor.\nCeren: \"Ay kendi çevresinde hiç dönmüyor.\"\nHakan: \"Ay'ın dönme ve dolanma süreleri birbirine eşit.\"\nİpek: \"Ay'ın öteki yüzü ışık almadığı için görünmüyor.\"\n\n**Hangi öğrencilerin açıklaması doğrudur?**",
 ["Yalnız Hakan", "Yalnız Ceren", "Ceren ve İpek", "Hakan ve İpek"],
 ["Hep aynı yüzü görmeyi dönmemek sanır; Ay dönmeseydi farklı yüzleri görülürdü.", "Hem dönmeyi hem uzak yüzün ışık almasını yok sayar; iki açıklama da yanlıştır.", "Uzak yüzün hep karanlık olduğuna inanır; oysa bu yüz de Güneş ışığı alır."],
 "Ay, Dünya çevresinde bir tur dolanırken kendi ekseni çevresinde de bir tur döner; bu yüzden aynı yüzü bize dönük kalır. Hakan bunu söyler. Ceren dönmeyi yok sayar, İpek ise uzak yüzün de gündüz yaşadığını bilmez."),
t("bilgi_dogrulama", "bağlam", "KG9", "orta", "Ay'ın hep aynı yüzünü görüp görmediğimizi kendi gözlemiyle sınamak isteyen Eylül, iki ay boyunca kullanacağı bir kayıt çizelgesi hazırlıyor.\n\n**Çizelgede hangi iki sütunun bulunması bu iş için yeterlidir?**",
 ["Gözlem tarihi ve Ay'daki belirgin lekelerin yeri", "Gözlem tarihi ve o gecenin hava sıcaklığı", "Ay'daki lekelerin yeri ve teleskopun fiyatı", "Gözlem yeri ve o gece görülen yıldız sayısı"],
 ["Tarihi doğru seçer ama sıcaklık, Ay'ın hangi yüzünün göründüğünü göstermez.", "Lekeleri doğru seçer ama tarih olmadan gözlemler zamana göre karşılaştırılamaz.", "Gözlemle ilgili görünen bilgiler seçilir; ikisi de Ay'ın yüzü hakkında veri sağlamaz."],
 "Aynı yüzü görüp görmediğimizi anlamak için Ay'daki bir işaretin yeri farklı günlerde karşılaştırılır. Bunun için lekelerin yeri ve gözlem tarihi yazılmalıdır. Sıcaklık, yıldız sayısı ya da fiyat bu soruya yanıt vermez."),
t("hipotez_sinama", "bağlam", "KG10", "zor", "Arda şu hipotezi kuruyor: \"Kendi ekseni çevresinde dönen her gök cismi, yanındaki gök cisminden bakılınca zamanla farklı yüzlerini gösterir.\"\n\n**Hangi bilgi Arda'nın hipotezini çürütür?**",
 ["Ay kendi ekseni çevresinde döner, Dünya'dan hep aynı yüzü görülür.", "Dünya kendi ekseni çevresinde döner, Ay'dan farklı yüzleri görülür.", "Ay kendi ekseni çevresinde döner, Dünya'dan yavaş döner.", "Güneş kendi ekseni çevresinde döner, üzerindeki lekeler yer değiştirir."],
 ["Dünya'nın Ay'dan farklı yüzlerinin görülmesi hipoteze uyar, onu çürütmez.", "Dönme hızını karşılaştırır; hangi yüzün göründüğü hakkında bilgi vermez.", "Lekelerin yer değiştirmesi farklı yüzlerin göründüğünü gösterir ve hipotezi destekler."],
 "Bir hipotezi çürütmek için ona uymayan tek örnek yeter. Ay döner ama Dünya'dan farklı yüzleri görülmez; çünkü dönme süresi dolanma süresine eşittir. Dünya ve Güneş örnekleri ise hipotezin söylediğine uyar."),
t("oncullu", "öncüllü", "KG2", "orta", "Astronomi defterine Ay'ın hareketleriyle ilgili üç not alan Melis, bunları öğretmenine kontrol ettiriyor.\n\nI. Dolanma ve dönme yönleri kuzeyden bakıldığında aynıdır.\nII. Dolanma süresi, dönme süresinden daha uzundur.\nIII. Bir dolanma boyunca Ay kendi çevresinde bir tur döner.\n\n**Melis'in hangi notları doğrudur?**",
 ["Yalnız I", "I ve III", "II ve III", "I, II ve III"],
 ["Bir dolanmada bir dönme olduğunu bilmez ve III'ü yanlış sayar.", None, "Büyük yolun daha uzun süreceğini düşünüp II'yi doğru sayar, yön bilgisini de atlar.", "II'yi de doğru kabul eder; süreler farklı olsaydı III doğru olamazdı."],
 "I doğrudur; iki hareket de saat yönünün tersinedir. II yanlıştır; iki süre eşittir ve yaklaşık 27 gündür. III doğrudur; süreler eşit olduğu için bir dolanmada tam bir dönme tamamlanır.", dogru="I ve III"),
t("karsilastirma", "bağlam", "KG1", "kolay", "Dünya, kendi ekseni çevresindeki bir turunu 1 günde tamamlar. Bir belgeselde, Ay bir tur dönene kadar Dünya'nın kaç kez döndüğü hesaplanıyor.\n\n**Belgeselde verilmesi gereken yaklaşık sayı kaçtır?**",
 ["1", "7", "27", "365"],
 ["Ay ile Dünya'nın aynı hızla döndüğünü sanır; Ay çok daha yavaş döner.", "Bir haftalık süreyi Ay'ın bir turu sanır; bu süre yaklaşık çeyrek turdur.", None, "Dünya'nın Güneş çevresindeki dolanma süresiyle Ay'ın dönmesini karıştırır."],
 "Ay, kendi ekseni çevresindeki bir turunu yaklaşık 27 günde tamamlar. Dünya her gün bir tur döndüğü için bu sürede yaklaşık 27 tur dönmüş olur. 365 sayısı Dünya'nın Güneş çevresinde dolanmasıyla ilgilidir.", dogru="27"),
t("neden_sonuc", "bağlam", "KG17", "orta", "İnsanlar Ay'ı binlerce yıldır izlediği hâlde, Ay'ın uzak yüzünün ilk fotoğrafı ancak 1959'da, Ay'ın arkasından geçen bir uzay aracıyla çekilebildi.\n\n**Bu yüzün Dünya'dan fotoğraflanamamasının nedeni hangisidir?**",
 ["Ay'ın dönme ve dolanma sürelerinin eşit olması", "Uzak yüzün hiçbir zaman Güneş ışığı almaması", "Uzak yüzün kalın bulutlarla örtülü olması", "Ay'ın kendi ekseni çevresinde hiç dönmemesi"],
 ["Uzak yüzü \"karanlık yüz\" sanır; ışık almasaydı uzay aracı da fotoğraf çekemezdi.", "Dünya'daki bulutları düşünür; Ay'da bulut oluşturacak atmosfer yoktur.", "Aynı yüzü görmeyi dönmemeye bağlar; Ay dönmeseydi uzak yüz de zamanla görülürdü."],
 "Ay, Dünya çevresinde dolandığı sürede kendi ekseni çevresinde de bir tur atar. Bu yüzden aynı yüzü hep bize dönüktür, uzak yüzü ise Dünya'dan görülemez. Fotoğraf için aracın Ay'ın öteki tarafına geçmesi gerekmiştir."),
t("bilgi_dogrulama", "bağlam", "KG9", "kolay", "Ali Kuşçu ve Cacabey'in gökyüzü çalışmalarını okuyan Yusuf, bugün Ay'da bulunan su buzu hakkında güncel ve güvenilir bilgi arıyor.\n\n**Yusuf'un öncelikle başvurması gereken kaynak hangisidir?**",
 ["Bir uzay kurumunun Ay araştırmaları sayfası", "Ay'da geçen bir bilim kurgu filminin tanıtımı", "Yazarı belli olmayan bir sosyal medya iletisi", "Elli yıl önce basılmış bir gezi dergisi"],
 ["Film ilgi çekici olsa da olayları kurgudur; bilimsel bilgi kaynağı değildir.", "Çok paylaşılması doğru olduğunu göstermez; yazarı ve dayanağı belli değildir.", "Basılı olması yetmez; eski bir gezi dergisi bu konudaki yeni bulguları içermez."],
 "Güncel ve güvenilir bilgi için konuyu araştıran bilimsel kurumların kaynakları seçilir. Uzay kurumunun sayfası yeni ölçümleri kaynağıyla verir. Film kurgudur, iletinin yazarı belirsizdir, elli yıllık dergi ise güncel değildir."),
t("bilgi_dogrulama", "bağlam", "KG9", "zor", "Hülya \"Ay bir gezegenin çevresinde dolanan başka bir uydu olsaydı, gezegendekiler hep aynı yüzünü görür müydü?\" sorusunu araştırıyor.\n\n**Hülya'nın bu soruyu yanıtlaması için hangi iki bilgiyi bilmesi yeterlidir?**",
 ["Uydunun dönme süresi ve dolanma süresi", "Uydunun büyüklüğü ve yüzeyinin rengi", "Uydunun dönme süresi ve sıcaklığı", "Uydunun gezegene uzaklığı ve büyüklüğü"],
 ["Görünüşle ilgili bilgiler seçilir; hangi yüzün göründüğünü hareketler belirler.", "Dönme süresi gereklidir ama yanında dolanma süresi olmadan karşılaştırma yapılamaz.", "Yakın ya da büyük olmak uydunun hangi yüzünün bize döndüğünü belirlemez."],
 "Hep aynı yüzün görülmesi için bir dolanmada bir kez dönülmesi gerekir. Bunu anlamak için dönme süresi ile dolanma süresi karşılaştırılır. Büyüklük, renk, sıcaklık ve uzaklık bu karşılaştırmanın yerini tutmaz."),
t("veri_yorumlama", "bağlam", "KG6", "zor", "Ay'daki bir krateri simülasyonda izleyen Çınar, Ay'ın kendi ekseni çevresindeki ikinci turunu 24 Haziran'da bitirdiğini görüyor. Bir turu yaklaşık 27 gün kabul ediyor.\n\n**Çınar'ın simülasyonunda Ay birinci tura yaklaşık hangi tarihte başlamıştır?**",
 ["4 Nisan", "1 Mayıs", "28 Mayıs", "22 Haziran"],
 ["İki yerine üç tur sayıp 81 gün geriye gider.", None, "Yalnız bir tur geriye gider; bu tarih ikinci turun başlangıcıdır.", "Ay'ın bir turunu bir gün sanıp iki gün geriye gider."],
 "İki tur 2 · 27 = 54 gün sürer. 24 Haziran'dan 24 gün geri gidilince 31 Mayıs'a, 30 gün daha gidilince 1 Mayıs'a ulaşılır. 28 Mayıs yalnız ikinci turun başladığı tarihtir.", dogru="1 Mayıs"),
t("varsayim", "bağlam", "KG5", "zor", "Bir bilgisayar programında Ay'ın Dünya çevresindeki dolanma süresi değiştirilmeden, kendi ekseni çevresindeki dönme süresi yarıya indiriliyor.\n\n**Programda Dünya'dan Ay'a bakan bir gözlemci nasıl bir değişiklik görür?**",
 ["Zamanla Ay'ın farklı yüzlerini görmeye başlar.", "Yine hep Ay'ın aynı yüzünü görür.", "Ay'ın yalnız uzak yüzünü görmeye başlar.", "Ay'ın gökyüzünde artık hareket etmediğini görür."],
 ["Aynı yüzün her koşulda görüleceğini sanır; bu ancak süreler eşitken olur.", "Yüzlerin yer değiştirip sabit kalacağını düşünür; Ay hızlı döndüğü için yüzler sürekli değişir.", "Dönmenin değişmesini dolanmanın durması sanır; dolanma süresi aynı bırakılmıştır."],
 "Dünya'dan hep aynı yüzün görülmesi için iki süre eşit olmalıdır. Dönme süresi yarıya inince Ay bir dolanmada iki kez döner. Eşitlik bozulduğu için gözlemci zamanla Ay'ın farklı yüzlerini görür."),
t("karsilastirma", "bağlam", "KG1", "kolay", "**Hangi özellik hem Dünya hem de Ay için geçerlidir?**",
 ["Kendi ekseni çevresinde dönmesi", "Yüzeyinde akarsuların bulunması", "Bir gezegenin uydusu olması", "Kalın bir atmosferinin olması"],
 ["Akarsular yalnız Dünya'dadır; Ay yüzeyinde sıvı su akmaz.", "Uydu olan yalnız Ay'dır; Dünya bir gezegendir ve Güneş çevresinde dolanır.", "Kalın atmosfer Dünya'ya aittir; Ay'ınki yok denecek kadar incedir."],
 "Dünya kendi ekseni çevresinde yaklaşık 1 günde, Ay ise yaklaşık 27 günde döner; ikisi de döner. Akarsular ve kalın atmosfer yalnız Dünya'da, uydu olma özelliği ise yalnız Ay'da bulunur.", baglam=False),
t("neden_sonuc", "uzun şıklı", "KG2", "zor", "Dürbünle Ay'a bakan Taylan, iki ay önce gördüğü kraterlerin yerinin hiç değişmediğini fark ediyor. Kitabında ise Ay'ın döndüğü yazıyor.\n\n**Taylan'ın gözlemi ile kitaptaki bilgiyi birlikte açıklayan ifade hangisidir?**",
 ["Ay, bir dolanma süresinde bir kez döndüğü için bize hep aynı yüzü dönüktür.", "Ay, Dünya ile aynı sürede döndüğü için bize hep aynı yüzü dönüktür.", "Ay, çok yavaş döndüğü için iki ayda yüzündeki değişme fark edilmez.", "Ay, yalnız Dünya'nın çevresinde döndüğü için kraterleri yer değiştirmez."],
 ["Ay'ın dönme süresini Dünya'nınkiyle eşit sanır; oysa 27 gün ile 1 gün çok farklıdır.", "Dönmenin zamanla fark edileceğini düşünür; Ay iki ayda zaten ikiden çok tur döner.", "Dolanmayı dönme yerine koyar ve Ay'ın kendi çevresindeki hareketini yok sayar."],
 "Ay'ın dönme ve dolanma süreleri eşittir. Bu yüzden Ay hem döner hem de Dünya'ya hep aynı yüzünü gösterir. İki ayda Ay ikiden çok tur döndüğü hâlde kraterlerin yeri bizim için değişmez."),
t("hata_bulma", "bağlam", "KG4", "orta", "Sunum hazırlayan Defne, Ay ile ilgili düşüncelerini dört adımda yazıyor.\n1. Ay'ın atmosferi yok denecek kadar incedir.\n2. Bu yüzden Ay'da rüzgâr esmez.\n3. Rüzgâr esmediği için yüzeyde toz bulunmaz.\n4. Toz bulunmadığı için ayak izi oluşmaz.\n\n**Defne'nin düşüncesindeki ilk hata hangi adımdadır?**",
 ["1", "2", "3", "4"],
 ["Ay'da Dünya'daki gibi hava olduğunu sanır; birinci adım doğru bir bilgidir.", "Rüzgâr için hava gerektiğini gözden kaçırır; ikinci adım doğru bir sonuçtur.", None, "Bu cümle de yanlıştır ama hata daha önce, tozun yok sayılmasıyla başlamıştır."],
 "İlk iki adım doğrudur; hava olmayınca rüzgâr da esmez. Üçüncü adımda yanlış bir sonuç çıkarılmıştır: Ay'ın yüzeyi, çarpan göktaşlarının ufaladığı ince tozla kaplıdır. Dördüncü adım bu hatanın devamıdır; astronotların izleri bu tozda oluşmuştur.", dogru="3"),
t("surec_siralama", "bağlam", "KG17", "zor", "Emre, Ay'ın hep aynı yüzünü görmemizi bir düşünce zinciriyle anlatıyor: \"Ay, yolunun çeyreğini dolanır. → … → Bu yüzden yine aynı yüzü Dünya'ya bakar.\"\n\n**Zincirdeki boş halkayı hangi cümle doğru tamamlar?**",
 ["Bu sırada kendi çevresinde de çeyrek tur döner.", "Bu sırada kendi çevresinde bir tam tur döner.", "Bu sırada kendi çevresinde hiç dönmeden ilerler.", "Bu sırada kendi çevresinde yarım tur döner."],
 ["Tam turu çeyrek yola sığdırır; tam dönme ancak tam dolanmada tamamlanır.", "Dönmeden ilerleseydi Dünya'ya bakan yüzü değişirdi; zincirin sonu yanlış olurdu.", "Dönmeyi dolanmadan iki kat hızlı sayar; o zaman farklı bir yüz Dünya'ya bakardı."],
 "Ay'ın iki hareketi aynı sürede tamamlanır; yolun ne kadarını giderse kendi çevresinde de o kadar döner. Çeyrek yol gidince çeyrek tur döner. Böylece yön değişikliği dengelenir ve aynı yüz Dünya'ya dönük kalır."),
]
def o(tip, z, k, *p, g=None):
    x = dict(tip=tip, z=z, k=k, p=list(p))
    if g: x["g"] = g
    return x
O = [
o("karsilastirma", "kolay", "İki kraterin havadan çekilmiş görünüşü aynı ölçekte verilmiştir. Kraterlerden biri Ay'da, öteki Dünya'dadır.",
 ("**Hangi kraterin Ay'da olduğunu belirleyip görselden iki kanıt yazınız.**", "K. Zemini gri ve tozludur, bitki ve su yoktur; gökyüzü siyahtır; kenarı keskindir ve çevresinde küçük kraterler vardır (ikisi yeter).", 3, "Yalnız \"K\" yazan cevap 1 puan; K ile birlikte görselden tek kanıt yazan cevap 2 puan alır."),
 ("**L kraterinin kenarlarının K'den daha belirsiz olmasının nedenini açıklayınız.**", "L Dünya'dadır. Rüzgâr, yağmur, akarsu ve bitkiler uzun sürede kenarları aşındırmıştır. Ay'da bunlar olmadığı için K'nin kenarı korunmuştur.", 3, "Yalnız \"aşınmıştır\" yazan 1 puan; aşındıran bir etkeni (rüzgâr, su, bitki) yazıp Ay'da bunların olmadığını belirtmeyen 2 puan alır."), g="P34"),
o("karar", "zor", "Uzay kurumu, Ay'da altı ay çalışacak bir üs için üç bölgeyi inceliyor. Üssün elektriğini Güneş panelleri, suyunu ise eritilecek buz sağlayacaktır.",
 ("**Üs için en uygun bölgeyi seçip tablodan iki veriyle gerekçelendiriniz.**", "L bölgesi. Neredeyse sürekli ışık aldığı için paneller çalışır, yakınında buz olduğu için su elde edilir. Sıcaklık farkının küçük olması da uygundur.", 4, "Yalnız L'yi yazan 1 puan; L'yi yalnız ışık, yalnız buz ya da yalnız sıcaklık verisiyle açıklayan 2 puan; iki veri kullanıp panel ya da su ihtiyacıyla bağ kurmayan 3 puan alır."),
 ("**K bölgesinin gündüz ile gece arasındaki büyük sıcaklık farkının nedenini açıklayınız.**", "Ay'ın atmosferi yok denecek kadar incedir. Gündüz yüzeyi koruyacak, gece ısıyı tutacak bir örtü olmadığı için sıcaklık −130 °C ile 120 °C arasında değişir.", 2, "Nedeni yalnız \"gece çok uzun sürer\" diye açıklayan 1 puan; atmosferin ısıyı tutmasından söz eden tam puan alır."), g="P40"),
o("deney_tasarimi", "orta", "Nisan, \"Dünya'yı saran atmosfer, yüzeyin hızla soğumasını önler.\" bilgisini bir modelle göstermek istiyor. Masasındaki malzemelerden bir kavanoz Dünya'yı, öteki Ay'ı temsil edecektir.",
 ("**Görseldeki malzemeleri kullanarak deneyin nasıl yapılacağını adım adım yazınız.**", "İki kavanoza eşit miktarda, aynı sıcaklıkta ılık su konur. Yalnız biri kabarcıklı örtüyle sarılır. İkisine de termometre yerleştirilir, eşit aralıklarla sıcaklık okunup kaydedilir.", 4, "Kavanozlardan yalnız birini sarmayı yazan 1 puan, su miktarı ve sıcaklığını eşit tutmayı yazan 1 puan, sıcaklığı ölçmeyi yazan 1 puan, ölçümü belli aralıklarla yinelemeyi yazan 1 puan alır."),
 ("**Hangi kavanozun Ay'ı temsil ettiğini nedeniyle açıklayınız.**", "Örtüsüz kavanoz Ay'ı temsil eder. Çünkü Ay'ın ısıyı tutacak kalın bir atmosferi yoktur; örtü atmosferi temsil eder.", 2, "\"Örtüsüz kavanoz\" yazıp örtünün atmosferi temsil ettiğini belirtmeyen cevap 1 puan alır."), g="P35"),
o("hata_bulma", "kolay", "Okul panosu için Ay'ı tanıtan bir bilgi kartı hazırlanmış, ancak karta iki yanlış bilgi yazılmıştır.",
 ("**Karttaki yanlış cümlelerin numaralarını belirleyiniz.**", "2 ve 4.", 2, "2 ve 4'ten yalnız birini yazan 1 puan alır; doğru cümlelerden birini de yanlış sayan cevapta bir doğru numara için 1 puan verilir."),
 ("**Yanlış cümleleri doğru biçimde yeniden yazınız.**", "2. Ay, Güneş'ten aldığı ışığı yansıtır. 4. Ay, Dünya çevresinde yaklaşık 27 günde dolanır.", 4, "Düzeltilen her cümle 2 puandır; 4. cümlede \"1 gün değildir\" deyip süreyi yazmayan ya da 2. cümlede yalnız \"ışık üretmez\" diyen o cümleden 1 puan alır."), g="P41"),
o("model_benzetme", "orta", "Fen dersinde Ay'ın hareketleri canlandırılıyor. Yıldız çıkartması yapıştırılmış topu tutan Gizem, yerdeki çizgi üzerinde yürüyecek; ortada oturan Mete ise topu izleyecektir.",
 ("**Mete'nin yıldızı her zaman görebilmesi için Gizem'in topu nasıl hareket ettirmesi gerektiğini yazınız.**", "Çizgi üzerinde yürürken topu da yavaşça çevirmeli, yıldızı hep küreye (Mete'ye) dönük tutmalıdır. Bir turda top kendi çevresinde de bir tur dönmüş olur.", 3, "Yalnız çizgide yürümeyi yazan 1 puan; yıldızı Mete'ye dönük tutmayı yazıp topun kendi çevresinde döndüğünü belirtmeyen 2 puan alır."),
 ("**Gizem topu hiç çevirmeden yürüseydi Mete'nin ne göreceğini açıklayınız.**", "Yıldız bir süre sonra görünmez olurdu; Mete tur boyunca topun farklı yüzlerini görürdü.", 2, "\"Yıldızı göremezdi\" yazıp farklı yüzlerin görüleceğini belirtmeyen cevap 1 puan alır."), g="P36"),
o("veri_kaydi", "orta", "Teleskopla Ay'a bakan Sarp defterine şunları yazıyor: \"4 Mart gecesi saat 21.00'de koyu büyük leke Ay'ın sol üstündeydi, parlak krater alttaydı. 2 Nisan'da, yine 21.00'de, büyük leke sol üstte, parlak krater alttaydı. 2 Mayıs'ta aynı saatte leke de krater de aynı yerdeydi.\"",
 ("**Sarp'ın notlarını düzenli gösterecek bir tablo çiziniz.**", "Sütunları tarih, saat, büyük lekenin yeri ve parlak kraterin yeri olan; 4 Mart, 2 Nisan ve 2 Mayıs satırlarını içeren tablo. Üç satırda da saat 21.00, leke sol üstte, krater alttadır.", 3, "Uygun sütun başlıklarını yazan 1 puan, üç tarihi ayrı satırlara yerleştiren 1 puan, leke ve kraterin yerini eksiksiz aktaran 1 puan alır."),
 ("**Bu verilerden Ay'ın görünen yüzü ile ilgili çıkan sonucu yazınız.**", "Ay, Dünya'ya hep aynı yüzünü göstermektedir; çünkü üç farklı ayda leke ve krater aynı yerdedir.", 2, "Yalnız \"lekelerin yeri değişmemiş\" diyerek gözlemi yineleyen ama Ay'ın yüzüyle ilgili sonuca varmayan cevap 1 puan alır.")),
o("gorus_degerlendirme", "zor", "Ay'da seracılık yapılıp yapılamayacağını araştıran bir sınıf, bir çizeri konuk ediyor. Çizerin hazırladığı sahnede aynı tür bitkiler kapalı bir kubbenin içinde ve dışında gösterilmiştir.",
 ("**Kubbenin içindeki bitkilerin yaşamasını sağlayan iki koşulu görselden belirleyiniz.**", "Hava tankından gelen hava, su deposundan gelen su, ısıtıcıyla ve kalın duvarla korunan uygun sıcaklık (ikisi yeter).", 2, "Hava, su ve uygun sıcaklıktan yalnız birini yazan 1 puan alır; yalnız \"kubbe\" yazan cevap puan almaz."),
 ("**Dışarıdaki bitkinin kuruma nedenini Ay'ın iki özelliğiyle açıklayınız.**", "Ay'ın atmosferi yok denecek kadar ince olduğu için canlının kullanacağı hava yoktur; yüzeyde sıvı su bulunmaz; sıcaklık çok yükselip çok düşer (ikisi yeter).", 4, "Ay'ın doğru bir özelliğini yazıp bitkiyle ilişkilendiren 2 puan; iki özelliği yalnız sıralayıp bitkiyle bağ kurmayan 2 puan alır."), g="P37"),
o("iddia_sinama", "orta", "Bir forumda iki yorum okunuyor.\nKullanıcı 1: \"Ay'ın Dünya'dan görmediğimiz yüzünde hiç gündüz olmaz.\"\nKullanıcı 2: \"Ay döndüğü için o yüzde de gündüz ve gece yaşanır.\"",
 ("**Hangi kullanıcının haklı olduğunu Ay'ın hareketini kullanarak gerekçelendiriniz.**", "Kullanıcı 2. Ay kendi ekseni çevresinde döndüğü için her bölgesi sırayla Güneş'e döner. Görmediğimiz yüz de ışık alır; orada da gündüz olur.", 3, "Yalnız \"Kullanıcı 2\" yazan 1 puan; Ay'ın döndüğünü söyleyip bunu Güneş ışığı almaya bağlamayan 2 puan alır."),
 ("**\"Ay'ın karanlık yüzü\" sözünün yerine kullanılabilecek doğru bir söz öneriniz.**", "\"Ay'ın uzak yüzü\", \"Ay'ın Dünya'dan görülmeyen yüzü\" ya da aynı anlamı taşıyan başka bir söz.", 1, "Kısmi puan yoktur; ışıksızlığı anlatan sözler (\"siyah yüzü\" gibi) kabul edilmez.")),
o("model_tamamlama", "zor", "Yarım bırakılmış çizim, Ay'ın Dünya çevresindeki yolunu kuzeyden göstermektedir. Yıldız, Ay'daki bir krateri belirtiyor ve yalnız 1. konumda işaretlenmiştir.",
 ("**Krateri 2, 3 ve 4. konumlarda yıldızla işaretleyerek çizimi tamamlayınız.**", "Yıldız her konumda Dünya'ya bakan kenara konur: 2. konumda sağ, 3. konumda üst, 4. konumda sol kenar.", 3, "Doğru işaretlenen her konum 1 puandır; yıldızı üç konumda da alt kenara koyan (Ay'ı dönmeyen bir cisim gibi çizen) cevap puan almaz."),
 ("**Ay'ın 1. konumdan 3. konuma kadar kendi çevresinde ne kadar döndüğünü nedeniyle yazınız.**", "Yarım tur. Ay yolun yarısını dolanmıştır; dönme ve dolanma süreleri eşit olduğu için kendi çevresinde de yarım tur döner.", 3, "Yalnız \"yarım tur\" yazan 1 puan; Ay'ın yolun yarısını aldığını ekleyen ama sürelerin eşitliğine değinmeyen 2 puan alır."), g="P42"),
o("arastirma_sorusu", "orta", "Haber sitesindeki bir yazıda şöyle deniyor: \"Ay'ın güney kutbundaki derin kraterlerde su buzu izlerine rastlandı. Bu buz, gelecekte astronotlara içme suyu sağlayabilir.\" Yazının altında kaynak belirtilmemiştir.",
 ("**Bu haberle ilgili, bilimsel olarak araştırılabilecek bir soru yazınız.**", "Örnek: \"Ay'ın güney kutbundaki kraterlerin hangilerinde buz vardır?\" ya da \"Kraterin ışık alma süresi buz miktarını etkiler mi?\" Ölçüm ya da gözlemle yanıtlanabilen her soru kabul edilir.", 2, "Haberle ilgili olup ölçülerek yanıtlanamayan bir soru (\"Ay'da buz olması güzel mi?\" gibi) 1 puan alır."),
 ("**Haberdeki bilginin doğru olup olmadığını anlamak için yapılacak iki işi yazınız.**", "Uzay kurumlarının ya da üniversitelerin yayınlarına bakmak; aynı bilgiyi en az iki güvenilir kaynakta karşılaştırmak; haberin tarihine ve yazarına bakmak (ikisi yeter).", 2, "Uygun tek iş yazan 1 puan; yalnız \"internete bakarım\" diyen cevap puan almaz.")),
o("kanit_secme", "orta", "Bir planetaryum sergisinde Ay'ın iki yarısına ait fotoğraflar yan yana asılmıştır. Bunlardan biri Dünya'dan görülen yüze, öteki ancak uzay araçlarının görüntüleyebildiği uzak yüze aittir. Rehber, \"Dünya'dan baktığınızda geniş koyu lekeler görürsünüz.\" diyor.",
 ("**Hangi fotoğrafın uzak yüze ait olduğunu iki fotoğrafı karşılaştırarak belirleyiniz.**", "2. fotoğraf. 1. fotoğrafta geniş koyu lekeler vardır, bu Dünya'dan gördüğümüz yüzdür; 2. fotoğrafta neredeyse hiç geniş leke yoktur, yüzey kraterlerle doludur.", 3, "Yalnız \"2. fotoğraf\" yazan 1 puan; yalnız 2. fotoğrafın özelliğini yazıp ötekiyle karşılaştırmayan 2 puan alır."),
 ("**Uzak yüzün Dünya'dan görülememesini Ay'ın hareket süreleriyle açıklayınız.**", "Ay'ın kendi ekseni çevresinde dönme süresi ile Dünya çevresinde dolanma süresi eşittir (yaklaşık 27 gün). Bu yüzden hep aynı yüzü Dünya'ya dönük kalır.", 3, "\"Hep aynı yüzü bize bakar\" diyen 1 puan; iki hareketi yazıp sürelerinin eşit olduğunu belirtmeyen 2 puan alır."), g="P38"),
o("veri_yorumlama", "kolay", "Astronomi kulübü, Ay yüzeyindeki küçük bir bölgenin fotoğrafında kraterleri sayıp büyüklüklerine göre grafiğe geçiriyor.",
 ("**Krater büyüklüğü ile krater sayısı arasındaki ilişkiyi grafikten iki sayı kullanarak yazınız.**", "Krater büyüdükçe sayısı azalır. Örneğin çapı 1-5 km olan 46, 50 km'den büyük olan 2 krater vardır.", 2, "İlişkiyi doğru yazıp sayı kullanmayan 1 puan; yalnız iki sayı yazıp ilişki kurmayan 1 puan alır."),
 ("**Ay'da çok sayıda kraterin bugün hâlâ görülebilmesinin iki nedenini açıklayınız.**", "Atmosfer yok denecek kadar ince olduğundan göktaşları yanmadan yüzeye ulaşır. Rüzgâr ve yağmur olmadığından oluşan kraterler çok yavaş bozulur.", 4, "Göktaşlarının yanmadan ulaştığını yazan 2 puan, kraterlerin aşınmadığını yazan 2 puan alır; yalnız \"atmosferi yok\" deyip sonucu yazmayan 1 puan alır."), g="P43"),
o("neden_sonuc", "orta", "Ay'da görev yapan bir ekip, takım bayrağını yere dikip fotoğrafını çekiyor. Fotoğrafı gören biri \"Bayrak açık duruyor, demek ki Ay'da rüzgâr var.\" diyor.",
 ("**Fotoğraftaki hangi parçanın bayrağı açık tuttuğunu yazıp yorumun doğruluğunu değerlendiriniz.**", "Bayrağın üst kenarındaki yatay çubuk bayrağı açık tutar. Yorum yanlıştır; Ay'da rüzgâr oluşturacak kadar hava yoktur.", 3, "Yalnız yatay çubuğu belirten 1 puan; yorumun yanlış olduğunu belirtip nedenini rüzgâr ya da hava ile açıklayan 2 puan alır."),
 ("**Bu parça olmasaydı bayrağın Ay'da nasıl duracağını nedeniyle tahmin ediniz.**", "Direğin yanından aşağı sarkardı; çünkü onu dalgalandıracak rüzgâr yoktur.", 2, "\"Aşağı sarkar\" yazıp nedenini belirtmeyen cevap 1 puan alır."), g="P39"),
o("cozum_tasarlama", "zor", "Okul bahçesinde Ay'ın dönme ve dolanma hareketlerini anlatan iki dakikalık bir canlandırma yapılacaktır. Oyunda bir \"Dünya\", bir \"Ay\" ve bir \"anlatıcı\" bulunacak, izleyiciler sahneyi kuzeyden bakıyormuş gibi üst kattan izleyecektir.",
 ("**Ay rolündeki oyuncu için üç maddelik bir hareket yönergesi yazınız.**", "1) Dünya'nın çevresinde, üstten bakınca saat yönünün tersine yürü. 2) Yürürken yüzünü hep Dünya'ya dönük tut. 3) Bir turu bitirdiğinde kendi çevrende de tam bir tur dönmüş ol.", 3, "Dolanma yönünü doğru veren 1 puan, yüzün hep Dünya'ya dönük kalmasını yazan 1 puan, bir dolanmada bir dönmeyi yazan 1 puan alır."),
 ("**Anlatıcının sürelerle ilgili söyleyeceği bir cümleyi yazınız.**", "\"Ay hem kendi ekseni çevresindeki dönmesini hem de Dünya çevresindeki dolanmasını yaklaşık 27 günde tamamlar.\"", 2, "Yalnız bir hareketin süresini yazan ya da sürelerin eşit olduğunu söyleyip süreyi vermeyen cevap 1 puan alır.")),
o("karsilastirma", "kolay", "Uzaydan çekilmiş iki fotoğraf, karşılaştırma kolay olsun diye aynı büyüklükte basılmıştır. Fotoğraflarda Dünya ve Ay görülmektedir.",
 ("**Fotoğraflardan yararlanarak Dünya ile Ay arasındaki iki farkı yazınız.**", "Dünya'da su, bulut ve atmosfer görülür, Ay'da görülmez; Ay'ın yüzeyi gri ve kraterlidir, Dünya'nınki mavi, yeşil ve kahverengidir (iki fark yeter).", 2, "Her fark 1 puandır; \"Ay daha küçüktür\" cevabı doğru bir bilgi olsa da fotoğraflardan çıkarılamadığı için puan almaz."),
 ("**İki gök cisminin ortak iki özelliğini yazınız.**", "İkisi de küreye benzer; ikisinin de yalnız Güneş'e bakan yarısı aydınlıktır; ikisi de kendi ışığını üretmez; ikisi de kendi ekseni çevresinde döner (iki özellik yeter).", 2, "Doğru tek ortak özellik yazan cevap 1 puan alır; \"ikisi de gezegendir\" cevabı puan almaz."), g="P44"),
]
