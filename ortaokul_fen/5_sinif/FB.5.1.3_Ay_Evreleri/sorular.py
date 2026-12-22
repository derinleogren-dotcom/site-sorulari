from ciz import *
KOD = "FB.5.1.3"
AD = "Ay’ın evrelerini temsil eden bilimsel model oluşturabilme"

# ---- kodla çizilen görseller
def _tab(baslik, satir, gen, w, fs=9.5):
    def f(ax):
        ax.axis("off"); ax.set_xlim(-.005, 1.005); n = len(satir) + 1; ax.set_ylim(-.03, n + .04)
        for i, r in enumerate([baslik] + satir):
            x = 0
            for t, g in zip(r, w):
                ax.add_patch(Rectangle((x, n - 1 - i), g, 1, fc="#ece7dc" if i == 0 else "white", ec="#444", lw=1))
                ax.text(x + g / 2, n - .5 - i, t, ha="center", va="center", fontsize=fs, weight="bold" if i == 0 else "normal"); x += g
    return (f, gen)
Y, HB, ID, SB, DO, SK, SD, HK = (0, True), (.2, True), (.5, True), (.8, True), (1, True), (.8, False), (.5, False), (.2, False)
def _ev(ax, x, y, r, e): evre_ciz(ax, x, y, r, *e); ax.add_patch(Circle((x, y), r, fc="none", ec="#555", lw=1))
def _yol(ax, R=1, x=0, y=0): t = np.linspace(0, 2 * np.pi, 200); ax.plot(x + R * np.cos(t), y + R * np.sin(t), "--", c="#888", lw=1)
def _yari(ax, x, y, r, gun):
    """Uzaydan görünüş: gun yönüne (derece) bakan yarısı aydınlık."""
    ax.add_patch(Circle((x, y), r, fc="#2b2b2b", ec="#555")); ax.add_patch(Wedge((x, y), r, gun - 90, gun + 90, fc="#f3f0d8", ec="#555", lw=.8))
def _ccw(ax, a, R=1, d=9):
    p, s = np.radians(a - d), np.radians(a + d); ok(ax, (R * np.cos(p), R * np.sin(p)), (R * np.cos(s), R * np.sin(s)))

def c01(ax):
    bos(ax, (0, 9.6), (-.6, 2.2))
    for i, e in enumerate((DO, HB, SD, ID)): _ev(ax, 1.2 + 2.4 * i, 1.1, .9, e); ax.text(1.2 + 2.4 * i, -.3, "KLMN"[i], ha="center", va="center", fontsize=13, weight="bold")
def c03(ax):
    bos(ax, (-1.6, 5.9), (-1.6, 1.6)); _yol(ax); dunya(ax, 0, 0, .24); ax.text(0, -.32, "Dünya", ha="center", va="top", fontsize=9)
    for a, e in ((45, "K"), (135, "L"), (225, "M"), (315, "N")):
        r = np.radians(a); _yari(ax, np.cos(r), np.sin(r), .16, 0); ax.text(1.38 * np.cos(r), 1.38 * np.sin(r), e, ha="center", va="center", fontsize=12, weight="bold")
    _ccw(ax, 90)
    for y in (-.8, 0, .8): ok(ax, (2.75, y), (1.7, y), c="#e09b00")
    ax.text(2.2, 1.2, "Güneş ışınları", ha="center", fontsize=9)
    ax.add_patch(Rectangle((3.6, -1.45), 2.2, 2.9, fc="#f7f7f7", ec="#444")); _ev(ax, 4.7, .2, .75, SK); ax.text(4.7, -1.05, "Gözlenen görünüm", ha="center", va="center", fontsize=9)
def c04(ax):
    bos(ax, (-2.5, 2.5), (-2.45, 2.45)); ax.add_patch(Circle((0, 0), 2.4, fc="#eceff1", ec="#90a4ae", lw=2))
    for i, (f, s) in enumerate((Y, HB, ID, SB, DO, HK, SD, SK)):
        a = np.radians(90 - 45 * i); x, y = 1.75 * np.cos(a), 1.75 * np.sin(a); evre_ciz(ax, x, y, .5, f, s); ax.add_patch(Circle((x, y), .5, fc="none", ec="#5d4037", lw=3)); ax.text(.98 * np.cos(a), .98 * np.sin(a), str(i + 1), ha="center", va="center", fontsize=12, weight="bold")
    t = np.radians(np.linspace(110, -160, 80)); ax.plot(.5 * np.cos(t), .5 * np.sin(t), c="#333", lw=1.6); ax.add_patch(FancyArrowPatch((.5 * np.cos(t[-3]), .5 * np.sin(t[-3])), (.5 * np.cos(t[-1]), .5 * np.sin(t[-1])), arrowstyle="-|>", mutation_scale=14, color="#333"))
def c05(ax):
    x = np.linspace(1, 30, 200); g = lambda v: 50 * (1 + np.cos(2 * np.pi * (v - 3) / 29.5)); ax.plot(x, g(x), c="#333"); p = np.array([3, 10, 18, 25]); ax.plot(p, [100, 50, 0, 50], "o", c="#333")
    ax.set_xticks(p); ax.set_yticks([0, 50, 100]); ax.set_ylim(-5, 108); ax.set_xlabel("Gün"); ax.set_ylabel("Görünen yüzün\naydınlık kısmı (%)"); ax.grid(alpha=.4); ax.spines[["top", "right"]].set_visible(False)
def c06(ax):
    bos(ax, (0, 7), (-.1, 5.6)); ax.text(3.5, 5.28, "KASIM", ha="center", va="center", fontsize=12, weight="bold")
    for d in range(30):
        x, y = d % 7, 4 - d // 7; ax.add_patch(Rectangle((x, y), 1, 1, fc="white", ec="#666")); ax.text(x + .08, y + .92, str(d + 1), ha="left", va="top", fontsize=9)
        if d + 1 in (8, 15): _ev(ax, x + .6, y + .4, .3, DO if d == 7 else SD)
def c07(ax):
    bos(ax, (-4, 3.6), (-2.1, 1.9))
    for y in (-1, 0, 1): ok(ax, (-3.8, y), (-2.4, y), c="#e09b00")
    ax.text(-3.1, 1.4, "Güneş ışınları", ha="center", fontsize=9.5); ax.fill([0, 3.4, 3.4, 0], [.5, .3, -.3, -.5], c="#bdbdbd"); ax.text(2.4, .5, "Dünya'nın gölgesi", ha="center", fontsize=9.5)
    _yol(ax, 1.45); dunya(ax, 0, 0, .5); ax.text(-.6, .62, "Dünya", ha="right", va="center", fontsize=9.5); _yari(ax, 0, -1.45, .27, 180); ax.text(.45, -1.8, "Ay", fontsize=10, ha="left")
def c10(ax):
    bos(ax, (0, 11.2), (-.1, 2.7))
    for i, e in enumerate((HB, ID, None, DO, SK)):
        x = .1 + 2.2 * i; ax.add_patch(Rectangle((x, .1), 2, 2.5, fc="white", ec="#444", lw=1.4)); ax.text(x + 1, .38, f"{i+1}. sayfa", ha="center", va="center", fontsize=9.5)
        if e: _ev(ax, x + 1, 1.6, .75, e)
def c11(ax):
    bos(ax, (-2.5, 9.6), (-.9, 4.3)); ax.text(-1.4, 2.9, "Uzaydan\n(kuzeyden)", ha="center", va="center", fontsize=9.5); ax.text(-1.4, .9, "Dünya'dan", ha="center", va="center", fontsize=9.5)
    for i, e in enumerate((Y, ID, DO, SD)): _yari(ax, 1 + 2.4 * i, 2.9, .75, 180); _ev(ax, 1 + 2.4 * i, .9, .75, e); ax.text(1 + 2.4 * i, -.45, f"{i+1}. durum", ha="center", va="center", fontsize=9.5)
    ax.plot([-2.4, 9.5], [1.9, 1.9], c="#bbb", lw=.8); ax.text(4.6, 4.05, "Güneş solda", ha="center", va="center", fontsize=9.5)
def c12(ax):
    bos(ax, (-4.4, 2.6), (-2.5, 2.5)); ax.add_patch(Rectangle((-1.7, -1.7), 3.4, 3.4, fc="#f5efe3", ec="#5d4037", lw=4)); ax.add_patch(Circle((0, 0), .5, fc="white", ec="#333")); ax.text(0, 0, "top", ha="center", va="center", fontsize=10)
    ax.add_patch(Rectangle((-4.2, .32), 1.2, .5, fc="#90a4ae", ec="#333")); ax.fill([-3, -2.6, -2.6, -3], [.32, .16, .98, .82], fc="#90a4ae", ec="#333"); ax.text(-3.5, 1.2, "El feneri", ha="center", fontsize=9.5)
    for y in (.75, .57, .38): ok(ax, (-2.5, y), (-.55 if y < .6 else -.45, y * .5), c="#e09b00")
    ax.plot([-1.7, -1.7], [.25, .9], c="white", lw=6)
    for x, y, e, u, v in ((-1.7, -.6, "K", -2.05, -.75), (0, 1.7, "L", 0, 2.1), (1.7, 0, "M", 2.1, 0), (0, -1.7, "N", 0, -2.1)): ax.add_patch(Circle((x, y), .15, fc="white", ec="#333", lw=1.4, zorder=5)); ax.text(u, v, e, ha="center", va="center", fontsize=13, weight="bold")
def c13(ax):
    bos(ax, (-2.2, 2.2), (-2.1, 2.75)); 
    for i, (f, s) in enumerate((HB, ID, SB, DO, SK, SD, HK, Y)):
        a = 90 - 45 * i; ax.add_patch(Wedge((0, 0), 2, a - 22.5, a + 22.5, fc="#fff8e1", ec="#8d6e63")); r = np.radians(a); evre_ciz(ax, 1.42 * np.cos(r), 1.42 * np.sin(r), .38, f, s)
    ax.add_patch(Rectangle((-.55, .93), 1.1, 1.02, fc="none", ec="#c62828", lw=3)); ax.text(0, 2.4, "Pencere", ha="center", va="center", fontsize=10, weight="bold")
    t = np.radians(np.linspace(-30, 230, 80)); ax.plot(.55 * np.cos(t), .55 * np.sin(t), c="#333", lw=1.8); ax.add_patch(FancyArrowPatch((.55 * np.cos(t[-3]), .55 * np.sin(t[-3])), (.55 * np.cos(t[-1]), .55 * np.sin(t[-1])), arrowstyle="-|>", mutation_scale=15, color="#333"))
def c17(ax):
    bos(ax, (0, 11.6), (-.1, 3.1))
    for i, (d, e) in enumerate((("6 Haziran", HB), ("9 Haziran", ID), ("20 Haziran", None), ("24 Haziran", SD))):
        x = .1 + 2.9 * i; ax.add_patch(Rectangle((x, .05), 2.7, 2.95, fc="#fffdf5", ec="#444", lw=1.3)); ax.text(x + 1.35, 2.7, d, ha="center", va="center", fontsize=10, weight="bold")
        if e: _ev(ax, x + 1.35, 1.35, .85, e)
        else:
            for u, v, r in ((.85, 1.35, .38), (1.3, 1.6, .5), (1.85, 1.35, .4), (1.35, 1.2, .4)): ax.add_patch(Circle((x + u, v), r, fc="#b0bec5", ec="none"))
            ax.text(x + 1.35, .42, "Bulutlu", ha="center", va="center", fontsize=10)
def c18(ax):
    bos(ax, (-2.3, 2.3), (-1.6, 2.75))
    for x in (-1.2, 0, 1.2): ok(ax, (x, 2.3), (x, 1.45), c="#e09b00")
    ax.text(0, 2.52, "Güneş ışınları", ha="center", va="center", fontsize=10); _yol(ax, 1.2); dunya(ax, 0, 0, .3); ax.text(0, -.4, "Dünya", ha="center", va="top", fontsize=9.5); _yari(ax, -1.2, 0, .22, 90); ax.text(-1.75, 0, "Ay", ha="center", va="center", fontsize=11, weight="bold")
def c19(ax):
    bos(ax, (-2.1, 2.1), (-2.9, 1.75)); _yol(ax, 1.15); dunya(ax, 0, 0, .26)
    for i, (a, g) in enumerate(((0, 270), (90, 270), (180, 0), (270, 90))):
        r = np.radians(a); _yari(ax, 1.15 * np.cos(r), 1.15 * np.sin(r), .24, g); ax.text(1.62 * np.cos(r), 1.6 * np.sin(r), str(i + 1), ha="center", va="center", fontsize=12, weight="bold")
    for x in (-1.1, -.5, .5, 1.1): ok(ax, (x, -2.6), (x, -1.85), c="#e09b00")
    ax.text(0, -2.78, "Güneş ışınları", ha="center", va="center", fontsize=9.5)
def c25(ax):
    bos(ax, (0, 9), (0, 4.4)); L = [(1, ID), (2, "Dolunaydan yaklaşık\nbir hafta sonra\ngörülür."), (3, SD), (4, "Bir sonraki ana evre\nyeni aydır."), (5, HB), (6, "Dolunaydan yaklaşık\nbir hafta önce\ngörülür.")]
    for i, e in L:
        x, y = (i - 1) % 3 * 3, 2.2 - (i - 1) // 3 * 2.2; ax.add_patch(Rectangle((x + .05, y + .05), 2.9, 2.1, fc="white", ec="#444", lw=1.3)); ax.text(x + .2, y + 1.98, str(i), ha="left", va="top", fontsize=11, weight="bold")
        if isinstance(e, tuple): _ev(ax, x + 1.5, y + 1.05, .75, e)
        else: ax.text(x + 1.5, y + .95, e, ha="center", va="center", fontsize=9)
def c27(ax):
    bos(ax, (0, 12), (0, 7.2)); _ev(ax, 1.2, 6, .9, SD); ax.text(1.2, 4.75, "Gözlem", ha="center", fontsize=9.5)
    def kutu(x, y, t): ax.add_patch(Rectangle((x - 2.05, y - .6), 4.1, 1.2, fc="#f5f5f5", ec="#444")); ax.text(x, y, t, ha="center", va="center", fontsize=9.5)
    kutu(6.4, 6.2, "Tam yarısı mı\naydınlık?"); kutu(3.4, 3.4, "Sağ yarısı mı\naydınlık?"); kutu(9.4, 3.4, "Yarısından fazlası\nmı aydınlık?")
    for a, b, h, s in (((5.4, 5.6), (3.8, 4), "Evet", -1), ((7.4, 5.6), (9, 4), "Hayır", 1), ((2.7, 2.8), (1.8, 1.3), "Evet", -1), ((4.1, 2.8), (5, 1.3), "Hayır", 1), ((8.7, 2.8), (7.8, 1.3), "Evet", -1), ((10.1, 2.8), (11, 1.3), "Hayır", 1)): ok(ax, a, b); ax.text((a[0] + b[0]) / 2 + .62 * s, (a[1] + b[1]) / 2 + .1, h, fontsize=9.5, ha="center")
    for i, x in enumerate((1.7, 5.1, 7.7, 11.1)): ax.add_patch(Circle((x, .65), .55, fc="white", ec="#444", lw=1.5)); ax.text(x, .65, str(i + 1), ha="center", va="center", fontsize=12, weight="bold")
def c28(ax):
    bos(ax, (0, 10), (0, 3.4)); ok(ax, (.3, .8), (9.8, .8))
    for x, d, e in ((2.3, "8 Mayıs", SB), (7.4, "16 Mayıs", SK)): ax.plot([x, x], [.65, .95], c="k", lw=1.6); ax.text(x, .3, d, ha="center", va="center", fontsize=10.5, weight="bold"); _ev(ax, x, 2.2, .95, e)
def c32(ax):
    bos(ax, (0, 6), (-.6, 2.5))
    for x, e, n in ((1.4, HK, "1"), (4.6, HB, "2")): ax.add_patch(Rectangle((x - 1.2, 0), 2.4, 2.4, fc="#5c6b7a", ec="#333")); evre_ciz(ax, x, 1.2, .9, *e); ax.text(x, -.32, n, ha="center", va="center", fontsize=13, weight="bold")
def c33(ax):
    bos(ax, (-3, 6), (-2.6, 2.7)); ax.add_patch(Circle((0, .7), .42, fc="white", ec="#333")); ax.text(.0, .7, "top", ha="center", va="center", fontsize=9)
    ax.add_patch(Circle((0, -1), .42, fc="#ffcc80", ec="#333")); ax.fill([-.12, .12, 0], [-.6, -.6, -.38], c="#ffcc80", ec="#333"); ax.text(.55, -1.05, "Öğrenci", ha="left", va="center", fontsize=9.5)
    for x, y, e in ((-2.4, .7, "K"), (2.4, .7, "L"), (0, -2.2, "M"), (0, 2.3, "N")): ax.add_patch(Circle((x, y), .3, fc="white", ec="#c62828", lw=1.8)); ax.text(x, y, e, ha="center", va="center", fontsize=11, weight="bold")
    ax.add_patch(Rectangle((3.4, -1.3), 2.5, 3.1, fc="#f7f7f7", ec="#444")); _ev(ax, 4.65, .55, .85, ID); ax.text(4.65, -.83, "Öğrencinin\ngördüğü top", ha="center", va="center", fontsize=9)
def c40(ax):
    bos(ax, (0, 9.6), (-.7, 2.2))
    for i, e in enumerate((SK, HB, HK, SB)): ax.add_patch(Rectangle((.15 + 2.4 * i, .05), 2.1, 2.1, fc="#37474f", ec="#222")); evre_ciz(ax, 1.2 + 2.4 * i, 1.1, .8, *e); ax.text(1.2 + 2.4 * i, -.35, f"{i+1}. fotoğraf", ha="center", va="center", fontsize=9.5)
def c41(ax):
    bos(ax, (-3.9, 2), (-1.75, 1.75))
    for y in (-1, 0, 1): ok(ax, (-3.7, y), (-2.2, y), c="#e09b00")
    ax.text(-2.95, 1.4, "Güneş ışınları", ha="center", fontsize=9.5); _yol(ax, 1.2); dunya(ax, 0, 0, .28); ax.text(0, -.36, "Dünya", ha="center", va="top", fontsize=9)
    for a, e in ((180, "X"), (270, "Y"), (0, "Z")): r = np.radians(a); _yari(ax, 1.2 * np.cos(r), 1.2 * np.sin(r), .2, 180); ax.text(1.2 * np.cos(r) + (0 if a != 270 else .4), 1.2 * np.sin(r) + (.42 if a != 270 else -.2), e, ha="center", va="center", fontsize=12, weight="bold")
    _ccw(ax, 45, 1.2)
def c42(ax):
    x = np.linspace(0, 60, 400); ax.plot(x, 50 * (1 - np.cos(2 * np.pi * (x - 5) / 29.5)), c="#333"); ax.set_xticks(range(0, 61, 5)); ax.set_yticks([0, 25, 50, 75, 100]); ax.set_xlabel("Gün"); ax.set_ylabel("Görünen yüzün\naydınlık kısmı (%)"); ax.grid(alpha=.4); ax.spines[["top", "right"]].set_visible(False)
def c44(ax):
    v = [2, 25, 60, 90, 20, 88, 58, 26]; ax.bar(range(8), v, color="#bdbdbd", ec="#333", width=.62)
    for i, a in enumerate(v): ax.text(i, a + 2, a, ha="center", fontsize=9.5)
    ax.set_xticks(range(8)); ax.set_xticklabels([1, 5, 8, 12, 15, 19, 22, 26]); ax.set_ylim(0, 105); ax.set_xlabel("Gözlem günü"); ax.set_ylabel("Kaydedilen\naydınlık kısım (%)"); ax.spines[["top", "right"]].set_visible(False)

CIZ = {
 "P01": (c01, (5.6, 1.8)), "P03": (c03, (5.8, 2.6)), "P04": (c04, (3.8, 3.7)), "P05": (c05, (5.2, 3)), "P06": (c06, (4.8, 3.9)), "P07": (c07, (5.6, 3)), "P10": (c10, (5.9, 1.55)), "P11": (c11, (5.8, 2.6)), "P12": (c12, (5, 3.6)), "P13": (c13, (3.7, 4.1)),
 "P14": _tab(["Tarih", "Ay'ın evresi", "Hava"], [["4 Eylül", "Dolunay", "Açık"], ["12 Eylül", "Son dördün", "Açık"], ["19 Eylül", "Yeni ay", "Açık"], ["20 Eylül", "Yeni ay", "Bulutlu"]], (4.8, 2.4), (.33, .37, .3)),
 "P17": (c17, (5.9, 1.75)), "P18": (c18, (4, 3.8)), "P19": (c19, (3.8, 4.1)),
 "P24": _tab(["Öğrenci", "Tarih", "Saat", "Gözlem yeri", "Ay'ın çizimi"], [["K", "Yazılmış", "Yazılmış", "Yazılmış", "Boş"], ["L", "Yazılmış", "Yazılmış", "Yazılmış", "Çizilmiş"], ["M", "Boş", "Yazılmış", "Yazılmış", "Çizilmiş"], ["N", "Boş", "Boş", "Yazılmış", "Çizilmiş"]], (5.7, 2.4), (.17, .19, .19, .23, .22)),
 "P25": (c25, (5.7, 2.9)), "P27": (c27, (5.8, 3.6)), "P28": (c28, (5.4, 2)),
 "P29": _tab(["Ay", "Dolunay tarihi (2026)", "Önceki dolunaydan\nsonra geçen gün"], [["Nisan", "2 Nisan", "30"], ["Mayıs", "1 Mayıs", "29"], ["Mayıs", "31 Mayıs", "30"], ["Haziran", "30 Haziran", "30"], ["Temmuz", "29 Temmuz", "29"]], (5.4, 2.8), (.24, .4, .36)),
 "P31": _tab(["Grup", "İlk model", "Yeni kanıt", "Modelde yapılan\ndeğişiklik"], [["K", "Topun tamamı\nsarıya boyanmış.", "Ay'ın yalnız bir\nyarısı ışık alır.", "Topun bir yarısı\nsiyaha boyandı."], ["L", "Top, lambanın yanında\nhiç kımıldamıyor.", "Ay, Dünya'nın\nçevresinde dolanır.", "Top, Dünya'nın\nçevresinde dolaştırıldı."], ["M", "Evreler 12 saatte\ntamamlanıyor.", "Evreler yaklaşık 29,5\ngünde yinelenir.", "Evrelerin süresi 24\nsaate çıkarıldı."]], (6, 2.9), (.1, .31, .29, .3), 9),
 "P32": (c32, (4.4, 2.3)), "P33": (c33, (5.4, 3.3)),
 "P40": (c40, (5.8, 1.8)), "P41": (c41, (5, 3)), "P42": (c42, (5.6, 3)),
 "P43": _tab(["Yıl", "Ramazan ayının\nbaşlangıcı", "Önceki yıldan bu yana\ngeçen gün"], [["2025", "1 Mart", "355"], ["2026", "19 Şubat", "355"], ["2027", "8 Şubat", "354"]], (5, 2.2), (.2, .4, .4)),
 "P44": (c44, (5.4, 3)),
}

GEM = {
 "P02": ("One panel, side view in a dark classroom with closed dark curtains: on the left a table lamp without a shade, switched on, shines toward the right; on the right a girl stands facing the lamp and holds a white foam ball on a stick in front of her at arm's length, slightly above her head. The half of the ball facing the lamp is bright, the other half is dark. Three small red markers: a STAR above the lamp, a TRIANGLE above the ball, a CIRCLE beside the girl's head. No globe, no other objects.", []),
 "P08": ("Two panels side by side in the same dark room, side view, each with the same boy looking at a ball on a stick. Left panel: the ball is a translucent plastic ball with a small light bulb inside; the whole ball glows evenly on every side; there is no other lamp in the room. Right panel: the ball is a plain white opaque ball without a bulb; a desk lamp far on the left shines on it, only the half facing the lamp is bright and the other half is dark. No arrows, no windows.", ["İlk model", "Yenilenmiş model"]),
 "P09": ("Two panels side by side, each a top view of a round table area in a dark room, drawn straight from above. In both panels a boy's head is at the centre. Left panel: the lamp stands still at the left edge and shines to the right; a white ball moves on a dashed circle around the boy's head, shown by one curved arrow on that circle. Right panel: the white ball stands still at the right side of the boy's head and the lamp moves on a dashed circle around the boy and the ball, shown by one curved arrow behind the lamp. No other objects.", ["K düzeneği", "L düzeneği"]),
 "P15": ("One scene: a Turkish school yard in bright daylight, clear light-blue sky, sunlit school building and trees with fairly long morning shadows, four pupils in plain clothes looking up; one of them points at the sky. At middle height in the blue sky a pale whitish half Moon is clearly visible, its left half is lit and the right half fades into the blue sky. The Sun is outside the picture. No clouds, no stars, no aeroplane, no flag.", []),
 "P16": ("Three equal panels side by side showing exactly the same small town street with the same tree and the same roof line at night, on the same evening. In all three panels the Moon has exactly the same shape: a half Moon whose right half is lit, same size. Only its place changes: panel 1 high in the sky on the left side, panel 2 at middle height in the centre, panel 3 low above the roofs on the right side. Lit windows become fewer from panel 1 to panel 3. No people, no clouds, no clocks.", ["20.00", "22.00", "24.00"]),
 "P20": ("Top view of a classroom floor: a boy sits on a stool in the centre of a large chalk circle. Eight identical balls on short stands are placed evenly on the circle around him. Every ball is painted half white and half black, and on every ball the white half points in exactly the same direction, toward the left wall, where there is a large bright window. No lamp, no arrows, no other children, no furniture on the circle.", []),
 "P21": ("Two panels side by side showing the same classroom, the same lamp switched on at the left and the same white ball on a stick held by the same girl. Left panel: curtains are fully open, strong daylight fills the room, ceiling lights are on; the whole ball looks almost equally white on all sides, no visible dark half. Right panel: curtains are closed, ceiling lights are off, the room is dark; one half of the ball toward the lamp is bright and the other half is clearly dark. No arrows.", ["K", "L"]),
 "P22": ("Two panels side by side, side view in a dark room, each with a lamp on the left at the height of the head of a boy who stands with his back to the lamp and holds a white ball in front of him to the right at arm's length. Left panel: the ball is exactly at head height, so the shadow of the boy's head falls on the ball and the ball is completely dark. Right panel: the boy holds the ball higher than the top of his head, the light passes over his head and the side of the ball facing him is completely bright. Light rays are drawn as thin straight yellow lines. No other objects.", ["1. deneme", "2. deneme"]),
 "P23": ("Four equal panels in a 2 by 2 grid, night scenes with the same child holding a notebook. Panel top left: a narrow street between tall apartment blocks under a bright street lamp, only a thin strip of sky. Panel top right: inside a dense forest, tree crowns cover nearly all of the sky. Panel bottom left: an open hilltop meadow with a wide free sky down to the horizon, a parent standing next to the child. Panel bottom right: a brightly lit indoor room, the child looks through a window with a curtain that half covers it, a wall opposite. The Moon is not shown in any panel.", []),
 "P30": ("Top view of a dark stage with three pupils on one straight line: at the far left a pupil in a yellow cape holds a large torch that shines to the right; in the middle a pupil in a blue cape stands and looks to the right; at the right a pupil in a grey cape holds up a big white balloon. A dashed circle around the blue pupil passes through the grey pupil. The half of the balloon toward the torch is bright; the light passes above the blue pupil. No other people, no arrows, no scenery.", []),
 "P34": ("Three panels side by side, each showing one school project on a table. Panel 1: a cardboard poster on which eight Moon pictures are glued in a row. Panel 2: a small lamp fixed at one end of a wooden board, a small globe in the middle and a white ball on a movable arm that can turn around the globe; one half of the ball is lit by the lamp. Panel 3: a wall calendar page on which a few round Moon stickers are stuck in some of the empty day boxes. No people, no numbers.", ["K", "L", "M"]),
 "P35": ("Top view of a breakfast table with three identical dark-blue plates in a row. On the left plate one round golden flat bread, a complete circle. On the middle plate one thin curved yellow banana, shaped like a thin crescent. On the right plate exactly one half of a round slice of orange, a half circle with a straight cut edge. Red markers under the plates: STAR under the left plate, TRIANGLE under the middle plate, CIRCLE under the right plate. No other food, no hands, no cutlery.", []),
 "P36": ("One outdoor daytime scene seen from behind a girl standing in a meadow. The Sun is low outside the picture on the right; long shadows of the girl and a fence fall to the left. The girl stretches her arm and holds a white ball on a stick up so that it appears next to the pale Moon in the light-blue sky. Both the ball and the Moon show the same shape: the right half is bright and the left half is darker. No lamp, no clouds, no arrows, no second person.", []),
 "P45": ("One panel, neat view of a table with model-making materials, slightly from above: one desk lamp without a shade, one white foam ball, one long thin wooden stick, one small classroom globe, one roll of black paper, one pair of scissors, one plain notebook and a pencil. Everything is separate and nothing is assembled. No people, no painted ball, no torch.", []),
 "P46": ("One panel, side view of a home-made cardboard model on a base plate: at the left end a small lit bulb stands for the Sun; in the middle a small globe; directly at the right of the globe a ball is glued firmly to the base plate with a thick lump of glue, so that it can never move. The left half of the ball is lit by the bulb, a little higher than the globe. A pupil's hand tries to push the ball but it is fixed. No arm, no string, no rail, no arrows.", []),
 "P47": ("Top view of a dark room: in the centre a big white ball hangs from the ceiling. At the left edge a spotlight shines to the right, so the left half of the ball is bright and the right half is dark. Three pupils stand around the ball at equal distance, all looking at it: a pupil with a red STAR on the shirt at the left, just beside the spotlight; a pupil with a red TRIANGLE at the top of the picture; a pupil with a red SQUARE at the right. No other objects, no arrows.", []),
 "P48": ("Three equal panels in a row showing a two-disc paper toy, front view: a yellow round paper disc and a black round paper disc of the same size. Panel 1: the black disc covers about half of the yellow disc, sliding from the left side. Panel 2: the black disc covers only a small part at the left edge. Panel 3: the black disc has been moved away completely, the whole yellow disc is visible. A child's hand holds the black disc by a paper tab. No lamp, no ball, no arrows.", ["1", "2", "3"]),
 "P49": ("Two panels side by side, the same village square at night with the same child looking up. Left panel: the sky is completely covered with thick grey clouds, no stars and no Moon visible. Right panel: the sky is perfectly clear and full of stars, but there is no Moon anywhere. No street lamps, no buildings blocking the sky, no other people.", ["K gecesi", "L gecesi"]),
}
def t(tip, kalip, kurgu, z, k, s, cel, coz, g=None, islev=None, dogru=None, baglam=True):
    x = dict(tip=tip, kalip=kalip, kurgu=kurgu, z=z, k=k, s=s, cel=cel, coz=coz, baglam=baglam)
    if g: x.update(g=g, islev=islev)
    if dogru is not None: x.update(sira=True, dogru=dogru)
    else: x["cel"] = [None] + cel
    return x
T = [
t("surec_siralama", "görselli", "KG17", "kolay", "Yeni aydan başlayarak bir ay boyunca Ay'ı çizen Tuna, dört çizimini masada karıştırıyor. Gözlemlerini Türkiye'den yapmıştır.\n\n**Tuna'nın çizimlerinin gözlem sırası nasıl olmalıdır?**",
 ["L – N – K – M", "L – M – K – N", "K – M – L – N", "M – K – N – L"],
 ["İlk dördün ile son dördünü karıştırır; ilk dördünde sağ yarı aydınlıktır.", "Sıralamayı dolunaydan başlatır; gözlem ise yeni aydan başlamıştır.", "Sırayı ters kurar; aydınlık kısmın önce küçüldüğünü düşünür."],
 "Yeni aydan sonra sağ taraftan ince bir hilal görünür (L). Ardından sağ yarının aydınlık olduğu ilk dördün (N) ve dolunay (K) gelir. Dolunaydan sonra aydınlık kısım küçülür ve sol yarının aydınlık olduğu son dördün (M) görülür.", "P01", "Öğrenci hangi harfin hangi evre olduğunu yalnız çizimlerden belirler."),
t("model_benzetme", "görselli", "KG12", "kolay", "Karanlık sınıfta kurulan evre modelinde Ecrin, elindeki topa bakarak kendi çevresinde yavaşça dönüyor. Modelin parçaları üç işaretle gösterilmiştir.\n\n**İşaretlerin temsil ettiği gök cisimleri hangi seçenekte doğru verilmiştir?**",
 ["Yıldız: Güneş, üçgen: Ay, daire: Dünya", "Yıldız: Güneş, üçgen: Dünya, daire: Ay", "Yıldız: Ay, üçgen: Güneş, daire: Dünya", "Yıldız: Dünya, üçgen: Ay, daire: Güneş"],
 ["Topu Dünya sanır; oysa evreleri gözlenen ve çevrede dolaşan cisim toptur.", "Işık veren lambayı Ay'a benzetir; Ay kendi ışığını üretmez.", "Öğrencinin başını ışık kaynağı yerine koyar; baş, gözlemcinin yerini gösterir."],
 "Yıldız lambayı, üçgen topu, daire öğrencinin başını gösteriyor. Işık veren lamba Güneş'i temsil eder. Başın çevresinde dolaşan ve evreleri gözlenen top Ay'dır; gözlemin yapıldığı baş ise Dünya'dır.", "P02", "Öğrenci işaretlerin hangi parçada olduğunu yalnız görselden görür."),
t("model_benzetme", "görselli", "KG7", "zor", "Ay'ın Dünya çevresindeki yolu kuzeyden bakılarak çizilmiş, yanına bir gece Türkiye'den gözlenen Ay görünümü eklenmiştir. Ay, ok yönünde ilerlemektedir.\n\n**Bu görünüm, Ay hangi konumdayken gözlenmiştir?**",
 ["K", "L", "M", "N"],
 ["Ay bu konumda Güneş ile Dünya'nın arasına yakındır; sağı aydınlık bir hilal görülür.", "Aydınlık kısmın büyüklüğü uyar ama bu konumda sağ taraf daha aydınlıktır.", None, "Aydınlık kısmın solda olması uyar ama bu konumda yalnız ince bir hilal görülür."],
 "Gözlenen görünümde yarıdan fazlası aydınlıktır ve sol taraf parlaktır; bu, küçülen şişkin aydır. Bu evre dolunaydan sonra görülür. Dolunay, Güneş'in ters tarafında, L ile M arasındadır; ok yönünde bundan sonra gelen konum M'dir.", "P03", "Öğrenci konumu ve gözlenen evreyi yalnız çizimden okur.", dogru="M"),
t("hata_bulma", "görselli", "KG4", "orta", "Bilim şenliği için kremalı bisküvilerle evre tabağı hazırlayan Derya, yeni aydan başlayıp ok yönünde ilerliyor. Arkadaşı iki bisküvinin yer değiştirdiğini fark ediyor.\n\n**Tabaktaki sıranın düzelmesi için hangi iki bisküvi yer değiştirmelidir?**",
 ["6 ile 8", "2 ile 4", "3 ile 7", "2 ile 6"],
 ["Yeni aydan sonra şişkin ayın geleceğini sanır; önce ince hilal görülmelidir.", "İlk dördün ile son dördünün yerini karıştırır; sağı aydınlık olan önce gelir.", "İki hilalin yönünü ters düşünür; sağı aydınlık hilal yeni aydan hemen sonradır."],
 "Dolunaydan (5) sonra aydınlık kısım yavaş yavaş küçülmelidir. Tabakta 6 numara ince hilal, 8 numara şişkin aydır; oysa önce şişkin ay, sonra son dördün, en son hilal gelir. 6 ile 8 yer değiştirince sıra düzelir.", "P04", "Öğrenci bisküvilerdeki evreleri ve sırayı yalnız tabaktan görür."),
t("veri_yorumlama", "grafikli", "KG3", "orta", "Gözlem sitesinden aldığı verileri grafiğe dönüştüren Ömer, Ay'ın bize dönük yüzünün ne kadarının aydınlık göründüğünü bir ay boyunca izliyor.\n\n**Ömer'in grafiğine göre ilk dördün kaçıncı günde görülmüştür?**",
 ["3", "10", "18", "25"],
 ["Aydınlık kısmın en çok olduğu günü seçer; %100 dolunayı gösterir.", "Yarısı aydınlıktır ama aydınlık kısım azalmaktadır; bu gün son dördündür.", "Aydınlık kısmın sıfır olduğu günü seçer; bu gün yeni aydır.", None],
 "İlk dördünde görünen yüzün yarısı aydınlıktır ve aydınlık kısım artmaktadır. Grafikte %50 değeri 10 ve 25. günlerdedir. 10. günde çizgi düşer, 25. günde yükselir; ilk dördün yeni aydan sonra gelen 25. gündedir.", "P05", "Öğrenci aydınlık kısmın arttığı günü yalnız grafikten bulur.", dogru="25"),
t("varsayim", "görselli", "KG15", "kolay", "Mahalledeki astronomi topluluğu, Ay'ın görünmediği bir gecede toplanacaktır. Topluluğun duvar takviminde o ay yapılan iki gözlem çizilidir.\n\n**Takvime göre toplantı için en uygun tarih hangisidir?**",
 ["1 Kasım", "11 Kasım", "22 Kasım", "30 Kasım"],
 ["Dolunaydan bir hafta öncesini seçer; bu tarihte ilk dördün görülür.", "Dolunay ile son dördün arasındadır; Ay'ın yarıdan fazlası aydınlıktır.", None, "Son dördünden iki hafta sonrasını seçer; bu tarihte yine ilk dördün görülür."],
 "Takvimde 8 Kasım'da dolunay, 15 Kasım'da son dördün çizilidir. Bir ana evreden sonrakine yaklaşık 7 gün geçer. Ay'ın görünmediği evre yeni aydır ve son dördünden yaklaşık 7 gün sonra, 22 Kasım dolayında gelir.", "P06", "Öğrenci gözlem tarihlerini ve evreleri yalnız takvimden okur.", dogru="22 Kasım"),
t("kanit_secme", "görselli", "KG18", "zor", "Mustafa, \"Ay'ın bir kısmı karanlık görünüyor, çünkü Dünya'nın gölgesi üzerine düşüyor.\" diyor. Öğretmeni, Ay'ın ilk dördündeki durumunu gösteren çizimi inceletiyor.\n\n**Çizimdeki hangi bilgi Mustafa'nın açıklamasını çürütür?**",
 ["Ay, gölgenin dışında olduğu hâlde bir yarısı karanlıktır.", "Ay, gölgenin içinde olduğu için bir yarısı karanlıktır.", "Dünya'nın Güneş'e bakan yarısı ışık almaktadır.", "Dünya'nın gölgesi Ay'ın yolunu kesmektedir."],
 ["Ay'ın yerini gölgeyle karıştırır; çizimde Ay gölgeden uzaktadır.", "Doğru bir bilgidir ama Ay'ın karanlık kısmının nedeni hakkında bir şey söylemez.", "Gölgenin yolu kesmesi bu görüşü destekler gibi görünür; Ay ise o sırada orada değildir."],
 "Çizimde gölge Dünya'nın sağındadır, Ay ise altta ve gölgenin dışındadır. Buna karşın Ay'ın yalnız Güneş'e bakan yarısı aydınlıktır. Demek ki karanlık kısım Dünya'nın gölgesi değil, Ay'ın Güneş ışığı almayan yarısıdır.", "P07", "Öğrenci Ay'ın gölgeye göre yerini yalnız çizimden görür."),
t("model_yenileme", "görselli", "KG5", "orta", "İki arkadaş hazırladıkları ilk modelde evreleri bir türlü gözleyemiyor. Araştırma yaptıktan sonra modeli yeniliyor ve evreleri gözlüyorlar.\n\n**Modelin yenilenmesini sağlayan bilgi hangisidir?**",
 ["Ay ışık üretmez, Güneş'ten gelen ışığı yansıtır.", "Ay, Dünya'dan daha küçük bir gök cismidir.", "Ay'ın yüzeyinde çok sayıda krater vardır.", "Ay, kendi ışığını her yöne eşit olarak yayar."],
 ["Modellerde topun büyüklüğü değişmemiştir; bu bilgi değişikliği açıklamaz.", "Topun yüzeyine krater eklenmemiştir; değişen, ışığın kaynağıdır.", "Bu düşünce ilk modele uyar; içi ampullü top her yönden aynı görünür."],
 "İlk modelde ışık topun içinden gelir ve top hep bütünüyle parlaktır. Yenilenen modelde ampul çıkarılmış, topa dışarıdan lamba tutulmuştur. Bu değişiklik, Ay'ın kendi ışığını üretmediği ve Güneş ışığını yansıttığı bilgisine dayanır.", "P08", "Öğrenci iki modeldeki ışık kaynağının yerini yalnız görselden görür."),
t("karar", "görselli", "KG8", "kolay", "Kerem ile Esma, ortada duran çocuğun Dünya'yı temsil ettiği iki düzenek kuruyor. Modelleri, Ay'ın gerçek hareketine uygun olmalıdır.\n\n**Evreleri doğru temsil eden düzenek hangisidir ve bunun nedeni nedir?**",
 ["K; çünkü Ay, Dünya'nın çevresinde dolanır.", "L; çünkü Güneş, Dünya'nın çevresinde dolanır.", "K; çünkü Güneş, Ay'ın çevresinde dolanır.", "L; çünkü Ay, gökyüzünde hiç yer değiştirmez."],
 ["Güneş'in gökyüzündeki görünen hareketini gerçek sanır; Güneş Dünya'nın çevresinde dolanmaz.", "Doğru düzeneği seçer ama K'de lamba, yani Güneş sabittir.", "Ay'ın sabit olduğunu düşünür; evreler Ay'ın dolanmasıyla ortaya çıkar."],
 "K düzeneğinde lamba durur, top çocuğun başının çevresinde dolaşır. L'de ise top durur, lamba dolaştırılır. Gerçekte Ay, Dünya'nın çevresinde dolandığı için evreleri doğru temsil eden düzenek K'dir.", "P09", "Öğrenci hangi düzenekte neyin hareket ettiğini yalnız görselden görür."),
t("kavram", "bağlam", "KG14", "kolay", "Türk bayrağındaki beyaz Ay şeklini inceleyen bir öğrenci, gökyüzünde de Ay'ın bazı gecelerde buna benzediğini söylüyor. Öğretmeni, bu şeklin iki ana evre arasında görülen bir ara evreye benzediğini ekliyor.\n\n**Öğrencinin söz ettiği görünümün adı nedir?**",
 ["Hilal", "Şişkin ay", "İlk dördün", "Dolunay"],
 ["Şişkin ay da ara evredir ama yarısından fazlası aydınlık görünür.", "İlk dördünde görünen yüzün yarısı aydınlıktır; ayrıca bu bir ana evredir.", "Dolunay tam daire biçimindedir ve ana evrelerden biridir."],
 "Bayraktaki Ay, ince ve kıvrık bir şekildir. Ay'ın bize dönük yüzünün yalnız ince bir kısmı aydınlık göründüğünde bu görünüme hilal denir. Hilal, yeni aydan hemen sonra ve yeni aydan hemen önce görülen bir ara evredir."),
t("surec_siralama", "görselli", "KG17", "kolay", "Sayfaları hızla çevrilince Ay'ın değişimini gösteren bir defter yapan Zeynep, üçüncü sayfayı boş bırakmıştır.\n\n**Zeynep'in defterinde boş sayfaya nasıl bir Ay çizilmelidir?**",
 ["Solda ince karanlık bir kısım kalan, sağı geniş aydınlık Ay", "Sağda ince karanlık bir kısım kalan, solu geniş aydınlık Ay", "Yalnız sol kenarında ince aydınlık bir kısım bulunan Ay", "Hiçbir aydınlık kısmı bulunmayan, tümüyle karanlık Ay"],
 ["Bu çizim 5. sayfadakiyle aynıdır; dolunaydan sonra görülen şişkin aydır.", "Bu, yeni aydan önce görülen hilaldir; 2 ile 4. sayfaların arasına uymaz.", "Bu yeni aydır; ilk dördün ile dolunay arasında görülmez."],
 "2. sayfada sağ yarısı aydınlık ilk dördün, 4. sayfada dolunay vardır. İkisinin arasında aydınlık kısım sağdan sola doğru büyür. Bu yüzden boş sayfaya sağı geniş aydınlık, solunda ince karanlık bir kısım kalan şişkin ay çizilir.", "P10", "Öğrenci boş sayfadan önceki ve sonraki evreleri yalnız defterden görür."),
t("karsilastirma", "uzun şıklı", "KG2", "zor", "Hazırladıkları modeli hem uzaydan bakan hem de Dünya'da duran birinin gözünden çizen grup, Ay'ın dört durumunu karşılaştırıyor.\n\n**Grubun çizelgesinden Ay'ın evreleriyle ilgili hangi sonuç çıkarılır?**",
 ["Ay'ın yarısı hep aydınlıktır; değişen, bu yarının Dünya'dan görülen kısmıdır.", "Ay'ın aydınlık kısmı büyüyüp küçülür; Dünya'dan görülen de bu değişimdir.", "Ay'ın yarısı hep aydınlıktır; Dünya'dan da her zaman bu yarının tümü görülür.", "Ay'ın aydınlanan yarısı uzaydan değişir; Dünya'dan görülen kısmı ise aynı kalır."],
 ["Dünya'dan görülen değişimi Ay'ın gerçekten az ya da çok aydınlanması sanır.", "Çizelgenin alt sırasına bakmaz; bu durumda her gece dolunay görülmesi gerekirdi.", "Çizelgenin iki sırasını birbirine karıştırır; uzaydan görünüş değişmemektedir."],
 "Çizelgenin üst sırasında dört durumda da Ay'ın Güneş'e bakan yarısı aydınlıktır. Alt sırada ise Dünya'dan görünen aydınlık kısım değişir. Demek ki evreler, hep aydınlık olan yarının Dünya'dan farklı miktarlarda görülmesidir.", "P11", "Öğrenci iki bakışın farkını yalnız çizelgeden görür."),
t("model_benzetme", "görselli", "KG16", "zor", "Bir öğrenci kapalı bir karton kutunun ortasına beyaz bir top asıyor. Topu el feneriyle aydınlatıp kutunun dört yanındaki deliklerden sırayla bakıyor. Kutunun üstten görünüşü çizilmiştir.\n\n**Öğrenci, topun dolunaya en çok benzeyen görünümünü hangi delikten görür?**",
 ["K", "L", "M", "N"],
 [None, "Bu delikten topun yarısı aydınlık, yarısı karanlık görülür; dördün evrelerine benzer.", "Fenerin karşısında ışığın en çok görüleceğini düşünür; buradan topun karanlık yanı görülür.", "Bu delikten bakınca da topun ancak yarısı aydınlık görünür."],
 "Fener topun sol yanını aydınlatır. Aydınlık yanın tamamını görmek için fenerle aynı taraftan, yani K'den bakmak gerekir. M'den topun karanlık yanı, L ve N'den ise yarısı aydınlık görülür.", "P12", "Öğrenci deliklerin fenere göre yerini yalnız çizimden görür.", dogru="K"),
t("veri_yorumlama", "bağlam", "KG13", "zor", "Orman kampı düzenleyen Volkan, gece yürüyüşünü Ay'ın en parlak olduğu evrede yapmak istiyor. Bu gece son dördün gözleniyor ve bir ana evreden ötekine yaklaşık 7 gün geçiyor.\n\n**Volkan yürüyüş için yaklaşık en az kaç gün beklemelidir?**",
 ["7", "15", "22", "29"],
 ["Son dördünden sonra dolunayın geldiğini sanır; bir hafta sonra yeni ay olur.", "Yeni aydan sonra dolunayın geldiğini düşünür; 15 gün sonra ilk dördün görülür.", None, "Bir tam dönemi bekler; bu sürenin sonunda yine son dördün görülür."],
 "En parlak evre dolunaydır. Son dördünden sonra sırayla yeni ay, ilk dördün ve dolunay gelir; yani üç ara geçmelidir. Her ara yaklaşık 7 gün olduğundan süre 3 haftayı biraz geçer; şıklardaki uygun değer 22 gündür.", dogru="22"),
t("oncullu", "öncüllü", "KG18", "zor", "Uluğ Bey'in öğrencisi olan Ali Kuşçu, Ay'ın farklı şekillerde görünmesini açıklayan bir eser yazmıştır. Bu konuyu araştıran öğrenciler üç not alıyor.\n\nI. Yeni ayda, Ay'ın Güneş'e bakan yarısı da karanlıktır.\nII. Dolunayda Dünya, Güneş ile Ay'ın arasında yer alır.\nIII. İlk dördünde, Ay'ın aydınlık yarısının bir bölümü Dünya'dan görülmez.\n\n**Öğrencilerin hangi notları doğrudur?**",
 ["Yalnız II", "I ve II", "II ve III", "I, II ve III"],
 ["III'ü yanlış sayar; Dünya'dan aydınlık yarının yalnız bir bölümünün göründüğünü düşünmez.", "Yeni ayda Ay'ın hiç ışık almadığını sanır; aydınlık yarı yalnızca bize dönük değildir.", None, "I'i de doğru kabul eder; Ay'ın bir yarısı her evrede Güneş ışığı alır."],
 "I yanlıştır; yeni ayda da Güneş'e bakan yarı aydınlıktır ama Dünya'dan görülmez. II doğrudur; bu sıralanışta aydınlık yarının tamamı bize dönüktür. III doğrudur; ilk dördünde aydınlık yarının yalnız bir bölümü bize dönüktür, kalanı görülmez.", dogru="II ve III"),
t("model_benzetme", "görselli", "KG16", "orta", "Kartondan yapılan evre çarkı sekiz eşit dilime ayrılmıştır. Çark ok yönünde her çevrilişinde bir dilim ilerliyor, pencere ise yerinde duruyor. Pencerede şu anda ince bir hilal vardır.\n\n**Çark ok yönünde üç kez çevrilirse pencerede hangi evre görünür?**",
 ["Dolunay", "Şişkin ay", "Son dördün", "Yeni ay"],
 ["Yalnız iki dilim ilerletir ya da başlangıç dilimini de sayar.", "Çarkı okun ters yönünde çevirir; üç dilim geride son dördün vardır.", "Çarkı ters yönde yalnız bir dilim çevirir; pencerenin solundaki dilime bakar."],
 "Ok, çarkın saat yönünün tersine döndüğünü gösterir; pencereye sağdaki dilimler sırayla gelir. Birinci çevirmede ilk dördün, ikincide şişkin ay, üçüncüde dolunay pencerede görünür. Bu sıra evrelerin gerçek sırasıyla aynıdır.", "P13", "Öğrenci dilimlerin sırasını ve dönme yönünü yalnız çarktan görür."),
t("karar", "tablolu", "KG8", "kolay", "Yıldız fotoğrafçısı Halil, sönük yıldızları çekebilmek için Ay'ın gökyüzünü aydınlatmadığı ve bulutsuz bir gece arıyor. Dört gecenin bilgilerini tabloya yazıyor.\n\n**Halil'in seçmesi gereken tarih hangisidir?**",
 ["4 Eylül", "12 Eylül", "19 Eylül", "20 Eylül"],
 ["Hava açıktır ama dolunay gökyüzünü çok aydınlatır, sönük yıldızlar seçilemez.", "Hava açıktır ama Ay'ın yarısı aydınlık görünür; gökyüzü yeterince karanlık olmaz.", None, "Ay görünmez ama hava bulutludur; bulutlar yıldızları kapatır."],
 "İki koşul birlikte aranır: Ay ışığı olmamalı ve hava açık olmalıdır. Ay'ın görünmediği evre yeni aydır; tabloda 19 ve 20 Eylül bu evrededir. Bunlardan havası açık olan 19 Eylül'dür.", "P14", "Öğrenci evre ve hava bilgisini yalnız tablodan okur.", dogru="19 Eylül"),
t("kanit_secme", "görselli", "KG10", "kolay", "Teneffüste gökyüzüne bakan öğrenciler ilginç bir şey görüyor ve okul gazetesi için bu anın resmini çiziyor.\n\n**Öğrencilerin gözlemi hangi düşüncenin yanlış olduğunu gösterir?**",
 ["Ay gökyüzünde yalnız geceleri görülebilir.", "Ay, Güneş'ten gelen ışığı yansıtır.", "Ay'ın görünen şekli zamanla değişir.", "Ay, Dünya'nın çevresinde dolanır."],
 ["Ay'ın yarısının parlak görünmesi bu bilgiye uyar; gözlem onu çürütmez.", "Tek bir andaki görünüm değişimi göstermez; bu bilgi zaten doğrudur.", "Resimde Ay'ın gündüz görülmesi dolanma hareketiyle çelişmez."],
 "Resimde hava aydınlıktır ve gökyüzünde yarısı parlak Ay görülmektedir. Bu gözlem \"Ay yalnız gece görülür.\" düşüncesine uymaz. Bazı evrelerde Ay gündüz de ufkun üstünde olduğu için görülebilir.", "P15", "Öğrenci Ay'ın gündüz göründüğünü yalnız resimden anlar."),
t("karsilastirma", "görselli", "KG2", "orta", "Balkondan aynı gece üç kez gökyüzüne bakan Yağmur, her seferinde gördüğünü çiziyor. Annesi \"Ay'ın evresi bu gece üç kez değişti.\" diyor.\n\n**Yağmur'un çizimleri annesinin sözüyle ilgili ne gösterir?**",
 ["Söz yanlıştır; Ay'ın gökyüzündeki yeri değişmiş, evresi aynı kalmıştır.", "Söz doğrudur; Ay'ın gökyüzündeki yeri değişince evresi de değişmiştir.", "Söz yanlıştır; Ay'ın hem gökyüzündeki yeri hem de evresi aynı kalmıştır.", "Söz doğrudur; Ay'ın yeri aynı kalmış, aydınlık kısmı küçülmüştür."],
 ["Yer değişikliğini evre değişikliği sanır; üç çizimde de Ay'ın sağ yarısı aydınlıktır.", "Evrenin aynı kaldığını görür ama Ay'ın çatılara doğru alçaldığını gözden kaçırır.", "Çizimlerdeki iki bilgiyi de ters okur; değişen yerdir, aydınlık kısım değildir."],
 "Üç çizimde de Ay'ın sağ yarısı aydınlıktır, yani evre aynıdır. Ay önce yüksekte, sonra çatılara yakın görünür; bu, Dünya'nın dönmesi nedeniyle oluşan yer değişikliğidir. Evrenin fark edilir biçimde değişmesi için günler geçmelidir.", "P16", "Öğrenci Ay'ın yerini ve şeklini yalnız çizimleri karşılaştırarak görür."),
t("veri_yorumlama", "görselli", "KG15", "zor", "Haziran boyunca Ay'ı gözleyen Batuhan, 20 Haziran'da hava bulutlu olduğu için gözlem yapamıyor. Defterindeki öteki çizimleri kullanarak o gecenin evresini tahmin etmek istiyor.\n\n**20 Haziran'da bulutların arkasında hangi evre vardı?**",
 ["Dolunay ile son dördün arasındaki şişkin ay", "İlk dördün ile dolunay arasındaki şişkin ay", "Dolunay evresi, yani tam aydınlık Ay", "Son dördün ile yeni ay arasındaki hilal"],
 ["Dolunayın 24 Haziran'a yakın olduğunu sanır; dolunay 16-17 Haziran dolayındadır.", "İki dördünün ortasını hesaplamadan dolunayı yazar; ortadaki tarih 16-17 Haziran'dır.", "24 Haziran'dan sonraki evreyi yazar; aranan tarih son dördünden öncedir."],
 "Defterde ilk dördün 9 Haziran, son dördün 24 Haziran'dadır. Dolunay bunların ortasında, 16-17 Haziran dolayında olur. 20 Haziran dolunaydan sonra ve son dördünden öncedir; bu yüzden küçülen şişkin ay vardır.", "P17", "Öğrenci dördünlerin tarihlerini yalnız defterden okur."),
t("karsilastirma", "bağlam", "KG2", "kolay", "Aynı akşam Edirne'deki Sude, Ankara'daki Eren ve Kars'taki Duygu görüntülü konuşurken gökyüzündeki Ay'ı birbirine gösteriyor.\n\n**Üç arkadaşın gördüğü Ay evreleriyle ilgili hangisi beklenir?**",
 ["Üçü de Ay'ı aynı evrede görür.", "Yalnız Sude ile Eren aynı evreyi görür.", "Her biri Ay'ı farklı bir evrede görür.", "Kars'ta dolunay, Edirne'de yeni ay görülür."],
 ["Yakın şehirlerde aynı, uzak şehirlerde farklı evre görüldüğünü düşünür.", "Evreyi bulunulan şehre bağlar; evreyi Güneş, Dünya ve Ay'ın konumu belirler.", "Doğu ile batıda zıt evreler olduğunu sanır; evre bir şehirden ötekine değişmez."],
 "Ay'ın evresi, Güneş, Dünya ve Ay'ın birbirine göre konumuna bağlıdır. Aynı akşam bu konum Türkiye'nin her yeri için hemen hemen aynıdır. Bu yüzden Edirne, Ankara ve Kars'ta aynı evre görülür."),
t("varsayim", "görselli", "KG5", "zor", "Çizimde Ay, Dünya'nın çevresindeki yolunda kuzeyden gösterilmiştir. Yavuz, \"Ay ilerlemeyi bırakıp Güneş ile Dünya'ya göre hep bu konumda kalsaydı ne olurdu?\" diye soruyor.\n\n**Çizimdeki duruma göre Dünya'dan Ay nasıl görülürdü?**",
 ["Her zaman yarısı aydınlık görülürdü.", "Her zaman tamamı aydınlık görülürdü.", "Evreler eskisi gibi değişmeyi sürdürürdü.", "Hiçbir zaman aydınlık kısmı görülmezdi."],
 ["Ay'ın Güneş'in ters tarafında olduğunu sanır; Ay çizimde Dünya'nın yanındadır.", "Evrelerin Dünya'nın dönmesiyle oluştuğunu düşünür; evreler Ay'ın konumu değişince değişir.", "Ay'ı Güneş ile Dünya'nın arasında sayar; ışınlar yukarıdan gelirken Ay soldadır."],
 "Işınlar yukarıdan gelir, Ay ise Dünya'nın solundadır. Bu konumda Dünya'dan Ay'ın aydınlık yarısının ancak bir bölümü görülür ve Ay yarım görünür. Konum hiç değişmeseydi evre de değişmez, Ay hep yarısı aydınlık görülürdü.", "P18", "Öğrenci Ay'ın Güneş ışınlarına göre yerini yalnız çizimden görür."),
t("hata_bulma", "görselli", "KG4", "orta", "Evre posteri hazırlayan Gökçe, dört konumdaki Ay'ın aydınlık ve karanlık yarılarını boyuyor. Öğretmeni, Güneş ışınlarının yönüne dikkat etmesini istiyor.\n\n**Gökçe'nin posterinde hangi konumlardaki Ay yanlış boyanmıştır?**",
 ["1 ve 2", "1 ve 4", "2 ve 3", "3 ve 4"],
 ["Aydınlık yarının Dünya'nın ters yönüne bakması gerektiğini sanır.", "4'ü doğru bulur ama 1'i yanlış sayar; 1'in aydınlık yarısı ışınlara dönüktür.", "3'ü doğru bulur ama 2'yi yanlış sayar; 2'nin aydınlık yarısı da aşağıya, ışınlara bakar.", None],
 "Ay hangi konumda olursa olsun Güneş'e bakan yarısı aydınlıktır. Işınlar aşağıdan geldiği için aydınlık yarılar aşağıya bakmalıdır. 1 ve 2 doğrudur; 3 ve 4'te aydınlık yarı Dünya'ya bakacak biçimde boyandığı için yanlıştır.", "P19", "Öğrenci aydınlık yarıların yönünü yalnız posterden görür.", dogru="3 ve 4"),
t("model_benzetme", "görselli", "KG12", "kolay", "Lamba bulamayan bir sınıf, evre modelini yarısı beyaz, yarısı siyah boyanmış toplarla kuruyor. Ortadaki öğrenci çevresindeki toplara sırayla bakıyor.\n\n**Topların beyaz yarılarının hep pencereye dönük olması neyi temsil eder?**",
 ["Ay'ın hep Güneş'e bakan yarısının aydınlık olmasını", "Ay'ın hep Dünya'ya bakan yarısının aydınlık olmasını", "Ay'ın kendi ışığını yalnız bir yöne göndermesini", "Ay'ın yüzeyinin yarısının beyaz kayalarla kaplı olmasını"],
 ["Beyaz yarıların ortadaki öğrenciye değil, pencereye baktığını gözden kaçırır.", "Beyaz boyayı ışık üretmek olarak yorumlar; Ay ışığı yalnız yansıtır.", "Boyayı yüzeyin gerçek rengi sanır; modelde beyaz, ışık alan yarıyı gösterir."],
 "Modelde pencere Güneş'in bulunduğu yönü gösterir. Bütün topların beyaz yarısı bu yöne bakar, çünkü Ay hangi konumda olursa olsun Güneş'e bakan yarısı aydınlıktır. Ortadaki öğrenci ise beyaz kısmı topun yerine göre az ya da çok görür.", "P20", "Öğrenci beyaz yarıların aynı yöne baktığını yalnız görselden görür."),
t("deney_yorumlama", "görselli", "KG11", "kolay", "İki farklı günde aynı lamba ve topla evre modeli kuran Nehir, birinci gün hiç evre göremiyor, ikinci gün evreleri açıkça görüyor.\n\n**Nehir'in iki denemesi arasındaki hangi fark bu sonuca yol açmıştır?**",
 ["Odanın karanlık olup olmaması", "Topun büyük ya da küçük olması", "Lambanın açık ya da kapalı olması", "Topun boyalı ya da boyasız olması"],
 ["İki denemede aynı top kullanılmıştır; büyüklük değişmemiştir.", "Görselde lamba iki denemede de açıktır; fark perdelerdedir.", "Top iki denemede de beyazdır; üzerine boya sürülmemiştir."],
 "K'de perdeler ve tavan lambaları açıktır; ışık topa her yönden geldiği için karanlık yarı seçilmez. L'de oda karanlıktır ve topu yalnız lamba aydınlatır. Böylece topun aydınlık ve karanlık yarıları görülür.", "P21", "Öğrenci perdelerin ve ışığın durumunu yalnız görselden görür."),
t("model_yenileme", "görselli", "KG4", "orta", "Lambaya sırtını dönen Poyraz, topa bakınca dolunay görmeyi bekliyor ama ilk denemede topu kapkaranlık görüyor. İkinci denemede istediği görünümü elde ediyor.\n\n**Poyraz ikinci denemede modelinde neyi düzeltmiştir?**",
 ["Topu, başının gölgesinden çıkacak kadar yukarı kaldırmıştır.", "Topu, lambaya daha yakın olan tarafa geçirmiştir.", "Lambanın yerine daha güçlü bir ışık kaynağı koymuştur.", "Topu, ışık üreten başka bir topla değiştirmiştir."],
 ["Top iki denemede de Poyraz'ın lambaya uzak olan tarafındadır; değişen yüksekliğidir.", "Lamba aynıdır; ne kadar güçlü olursa olsun baş ışığı kesmeyi sürdürürdü.", "Top aynı beyaz toptur; parlak görünmesi lambanın ışığını yansıtmasındandır."],
 "İlk denemede top başla aynı yüksekliktedir ve başın gölgesinde kalır. İkinci denemede top daha yukarıdadır; ışık başın üstünden geçip topa ulaşır. Gerçekte de Ay dolunayda çoğu zaman Dünya'nın gölgesinin dışından geçer.", "P22", "Öğrenci topun yüksekliğini ve ışınların yolunu yalnız görselden görür."),
t("karar", "görselli", "KG8", "kolay", "Bir ay boyunca Ay'ı gözleyecek olan Miray, ailesiyle birlikte her akşam gidebileceği dört yeri inceliyor. Gökyüzünün geniş ve ışıksız olduğu bir yer istiyor.\n\n**Miray'ın gözlemi için en uygun yer hangisidir?**",
 ["Sol alttaki yer", "Sol üstteki yer", "Sağ üstteki yer", "Sağ alttaki yer"],
 ["Yüksek binalar gökyüzünün çoğunu kapatır, sokak lambası da gözü kamaştırır.", "Karanlıktır ama ağaçların dalları gökyüzünü neredeyse bütünüyle örter.", "Oda aydınlıktır; perde ve karşıdaki duvar gökyüzünü kapatır."],
 "Ay'ın gökyüzündeki yeri her gün değiştiği için geniş bir görüş alanı gerekir. Açık tepede ne bina ne ağaç ne de güçlü ışık vardır; ayrıca yanında bir yetişkin bulunur. Öteki üç yerde gökyüzünün büyük kısmı kapalıdır.", "P23", "Öğrenci yerlerin gökyüzünü ne kadar gösterdiğini yalnız görselden görür."),
t("deney_yorumlama", "tablolu", "KG9", "kolay", "Dört öğrenci bir hafta boyunca Ay'ı gözleyip birer form dolduruyor. Öğretmen, formlardan yararlanarak Ay'ın görünümünün günlere göre değişimini gösteren bir pano hazırlayacaktır.\n\n**Tablodaki öğrencilerden hangisinin formu panoda kullanılabilir?**",
 ["L", "K", "M", "N"],
 ["Tarih ve saat vardır ama Ay'ın görünümü çizilmediği için değişim gösterilemez.", "Çizim vardır ama tarih yazılmadığından çizimler günlere göre sıralanamaz.", "Hem tarih hem saat eksiktir; çizimlerin hangi güne ait olduğu bilinmez."],
 "Değişimi göstermek için Ay'ın çizimi ve bu çizimin tarihi birlikte gerekir. Tabloda ikisi de bulunan tek form L'nindir. K'de çizim, M ve N'de tarih eksiktir.", "P24", "Öğrenci formlardaki eksikleri yalnız tablodan okur."),
t("oncullu", "görselli", "KG15", "orta", "Kutucuk oyununda oyuncular, söylenen evreye ait bütün kutucukları bulmaya çalışıyor. Çizimler Türkiye'den görünüme göredir. Sıra Ferhat'a geldiğinde \"son dördün\" deniyor.\n\n**Ferhat hangi numaralı kutucukları seçmelidir?**",
 ["2, 3 ve 4", "1, 2 ve 4", "1 ve 6", "3, 5 ve 6"],
 ["Yazılı kutucukları doğru bulur ama sağ yarısı aydınlık ilk dördünü son dördün sanır.", "İlk dördüne ait çizim ile bilgiyi seçer; iki dördünü karıştırır.", "Çizimi doğru bulur ama dolunaydan önceki bilgiyi ve hilali de ekler."],
 "Son dördünde Ay'ın sol yarısı aydınlık görünür (3). Bu evre dolunaydan yaklaşık bir hafta sonra gelir (2) ve sonraki ana evre yeni aydır (4). 1 ve 6 ilk dördüne aittir, 5 ise bir hilaldir.", "P25", "Öğrenci kutucuklardaki çizim ve bilgileri yalnız görselden okur."),
t("veri_yorumlama", "bağlam", "KG15", "orta", "Ay takviminde her ay, yeni aydan hemen sonra hilalin görülmesiyle başlar. Ramazan ayı da bu takvime göre belirlenir ve 29 ya da 30 gün sürer.\n\n**Ramazan'ın 14. gecesinde gökyüzüne bakan biri Ay'ı hangi evreye yakın görür?**",
 ["Dolunay", "Yeni ay", "İlk dördün", "Son dördün"],
 ["Ramazan'ın başını ve sonunu düşünür; yeni ay, ayın değiştiği günlere yakındır.", "Bir hafta sonrasını hesaplar; ilk dördün yaklaşık 7. gecede görülür.", "Üç hafta sonrasını hesaplar; son dördün yaklaşık 22. gecede görülür."],
 "Ay takviminde ayın başı yeni aydan hemen sonradır. Yeni aydan dolunaya yaklaşık 15 gün geçer. 14. gece bu sürenin sonuna denk geldiği için Ay dolunaya çok yakın görünür."),
t("model_yenileme", "bağlam", "KG9", "orta", "Bir grup, evrelerin kaç günde yinelendiğini modeline eklemek istiyor. Grubun elinde şu bilgiler vardır: Ay'ın rengi, iki dolunay arasındaki gün sayısı, Dünya'nın büyüklüğü ve lambanın gücü.\n\n**Grubun modelini yenilemek için kullanacağı bilgi hangisidir?**",
 ["İki dolunay arasındaki gün sayısı", "Ay yüzeyinin görünen rengi", "Dünya'nın Ay'a göre büyüklüğü", "Modeldeki lambanın ışık gücü"],
 ["Renk, modelin görünüşünü değiştirir; evrelerin süresi hakkında bilgi vermez.", "Büyüklük, modelin ölçülerini etkiler; evrelerin ne zaman yinelendiğini göstermez.", "Işığın gücü modeli daha parlak yapar ama zamanla ilgili bilgi içermez."],
 "Aynı evrenin yeniden görülmesi için geçen süre, evrelerin yinelenme süresidir. İki dolunay arasındaki gün sayısı doğrudan bunu verir ve yaklaşık 29,5 gündür. Öteki bilgiler süre içermediği için bu amaca hizmet etmez."),
t("veri_yorumlama", "bağlam", "KG6", "zor", "Selma, \"Bu gece Ay hiç görünmüyor, çünkü yeni ay evresindeyiz. Kardeşim 22 gün önce doğmuştu.\" diyor. Bir ana evreden ötekine yaklaşık 7 gün geçiyor.\n\n**Selma'nın kardeşi doğduğunda Ay hangi evreye en yakındı?**",
 ["İlk dördün", "Son dördün", "Dolunay", "Yeni ay"],
 ["Yalnız bir hafta geriye gider; son dördün 7 gün önce görülmüştür.", "İki hafta geriye gider; dolunay yaklaşık 15 gün önce görülmüştür.", "Tam bir dönem geriye gider; önceki yeni ay yaklaşık 29 gün öncedir."],
 "Geriye gidilince evreler ters sırada bulunur. Yeni aydan yaklaşık 7 gün önce son dördün, 15 gün önce dolunay, 22 gün önce ilk dördün vardır. Kardeşi ilk dördün dolayında doğmuştur."),
t("olumsuz_kok", "bağlam", "KG12", "zor", "Bir masa lambası, pinpon topu ve bir çocuğun başıyla kurulan evre modelinde top, çocuğun kolunun ucunda dolaştırılıyor. Model evreleri iyi gösterse de gerçeğin her yönünü yansıtamıyor.\n\n**Bu model hangi bilgiyi doğru olarak <u>gösteremez</u>?**",
 ["Gök cisimlerinin aralarındaki uzaklıkların oranını", "Ay'ın yalnız bir yarısının Güneş'ten ışık almasını", "Ay'ın Dünya'nın çevresinde dolanmasını", "Ay'ın aydınlık kısmının farklı miktarlarda görülmesini"],
 ["Lamba topun yalnız kendine bakan yarısını aydınlatır; model bunu gösterir.", "Top çocuğun başının çevresinde dolaşır; model bu hareketi gösterir.", "Top yer değiştirdikçe çocuk aydınlık kısmı az ya da çok görür."],
 "Modelde lamba birkaç metre, top ise bir kol boyu uzaktadır. Gerçekte Güneş, Dünya'ya Ay'dan yaklaşık 400 kat daha uzaktır; model bu oranı veremez. Aydınlanma, dolanma ve evrelerin görünüşü ise modelde gözlenebilir."),
t("dy_dizisi", "bağlam", "KG18", "orta", "Çıkış bileti hazırlayan öğretmen, dört cümlenin karşısına D (doğru) ya da Y (yanlış) yazılmasını istiyor.\n• Yeni ayda Ay, Güneş ile Dünya'nın arasındadır.\n• Dolunaydan sonra aydınlık kısım büyür.\n• İlk dördün, dolunaydan önce görülür.\n• Evreler yaklaşık 12 günde bir yinelenir.\n\n**Cümlelerin karşısına sırasıyla ne yazılmalıdır?**",
 ["D – Y – D – Y", "Y – D – D – Y", "D – D – Y – D", "Y – Y – D – D"],
 ["Yeni ay ile dolunaydaki konumları karıştırır; dolunaydan sonra ise aydınlık kısım küçülür.", "İlk dördün ile son dördünü karıştırır ve süreyi 12 gün kabul eder.", "Konumu yanlış bilir, süreyi de bir yıldaki 12 ayla karıştırır."],
 "Birinci cümle doğrudur; bu yüzden aydınlık yarı bize dönük değildir. İkincisi yanlıştır; dolunaydan sonra aydınlık kısım küçülür. Üçüncüsü doğrudur. Dördüncüsü yanlıştır; evreler yaklaşık 29,5 günde bir yinelenir."),
t("dallanmis_agac", "görselli", "KG15", "orta", "Ay gözlemcileri için hazırlanan tanıma anahtarında sorular \"Evet\" ya da \"Hayır\" diye yanıtlanarak ilerleniyor. İdil, Türkiye'den gözlediği görünümü anahtarla tanımak istiyor.\n\n**İdil hangi çıkışa ulaşır ve gözlediği evre hangisidir?**",
 ["2. çıkış; son dördün", "1. çıkış; ilk dördün", "2. çıkış; ilk dördün", "3. çıkış; şişkin ay"],
 ["Sağ ile sol yarıyı karıştırır; gözlemde aydınlık olan sol yarıdır.", "Çıkışı doğru bulur ama sol yarının aydınlık olduğu evreyi ilk dördün sanır.", "İlk soruya \"Hayır\" der; oysa Ay'ın tam yarısı aydınlık görünmektedir."],
 "Gözlemde Ay'ın tam yarısı aydınlıktır; ilk sorunun yanıtı \"Evet\"tir. Aydınlık olan sol yarıdır; ikinci sorunun yanıtı \"Hayır\"dır ve 2. çıkışa gidilir. Türkiye'den sol yarısı aydınlık görünen evre son dördündür.", "P27", "Öğrenci gözlemi ve anahtarın yollarını yalnız görselden okur."),
t("veri_yorumlama", "görselli", "KG13", "orta", "Mayıs ayında yalnız iki gece gözlem yapabilen Rüzgâr, çizimlerini zaman çizgisine yerleştiriyor. Bu ay dolunayı kaçırdığını düşünüyor.\n\n**Çizimlere göre dolunay hangi tarihte görülmüş olabilir?**",
 ["5 Mayıs", "12 Mayıs", "19 Mayıs", "26 Mayıs"],
 ["Aydınlık kısmın 8 Mayıs'ta hâlâ büyüdüğünü gözden kaçırır; dolunay daha sonra olmalıdır.", None, "16 Mayıs'ta aydınlık kısmın küçülmeye başladığını görmez; dolunay geçmiştir.", "Dolunayı ayın sonuna yerleştirir; bu tarih yeni aya yakındır."],
 "8 Mayıs'taki çizimde sağ taraf geniş aydınlıktır; Ay dolunaya doğru gidiyor. 16 Mayıs'ta ise sol taraf geniş aydınlıktır; dolunay geçmiştir. Dolunay bu iki tarihin arasında olmalıdır; şıklarda yalnız 12 Mayıs bu aralıktadır.", "P28", "Öğrenci iki gözlemin evresini ve tarihini yalnız çizimden okur.", dogru="12 Mayıs"),
t("veri_yorumlama", "tablolu", "KG14", "orta", "Dolunay fotoğrafları çeken Asya, 2026 yılının bazı dolunay tarihlerini bir gözlemevinin sayfasından tabloya geçiriyor. Tablodaki düzeni kullanarak bir sonraki çekimini planlıyor.\n\n**Asya'nın bir sonraki dolunay çekimi hangi tarihe yakın olmalıdır?**",
 ["5 Ağustos", "13 Ağustos", "28 Ağustos", "12 Eylül"],
 ["Bir hafta ekler; bu tarihte son dördün görülür.", "Yaklaşık iki hafta ekler; bu tarihte yeni aya ulaşılır.", None, "Yaklaşık altı hafta ekler; araya bir dolunayı kaçırmış olur."],
 "Tabloda iki dolunay arasında hep 29 ya da 30 gün vardır. 29 Temmuz'a 29-30 gün eklenince 27-28 Ağustos bulunur. Evreler düzenli yinelendiği için bir sonraki dolunay 28 Ağustos'a yakındır.", "P29", "Öğrenci dolunaylar arasındaki süreyi yalnız tablodan bulur.", dogru="28 Ağustos"),
t("gorus_degerlendirme", "bağlam", "KG18", "kolay", "Akşam yemeğinde Ay'ın neden farklı göründüğü konuşuluyor.\nDede: \"Bulutlar Ay'ın bir kısmını örter.\"\nTorun: \"Ay dolandıkça aydınlık yarısını farklı miktarda görürüz.\"\nTeyze: \"Ay bazı günler daha az ışık üretir.\"\n\n**Ay'ın evrelerini kimler doğru açıklamıştır?**",
 ["Yalnız torun", "Yalnız dede", "Dede ve teyze", "Torun ve teyze"],
 ["Evreleri hava olayına bağlar; bulutsuz gecelerde de Ay hilal görünebilir.", "İki yanlış açıklamayı birden seçer; Ay ışık üretmez, bulut da evre oluşturmaz.", "Torunun açıklaması doğrudur ama Ay'ın ışık ürettiği düşüncesi yanlıştır."],
 "Ay'ın Güneş'e bakan yarısı hep aydınlıktır. Ay, Dünya'nın çevresinde dolandıkça bu yarının bize dönük kısmı değişir; torunun söylediği budur. Bulutlar yalnız görmeyi engeller, Ay ise kendi ışığını üretmez."),
t("model_benzetme", "görselli", "KG7", "kolay", "Okul tiyatrosunda üç öğrenci Güneş, Dünya ve Ay'ı canlandırıyor. Güneş'i oynayan öğrenci fener, Ay'ı oynayan öğrenci ise beyaz balon tutuyor. Sahne üstten görünmektedir.\n\n**Mavi pelerinli öğrenci bu anda balona bakınca hangi evreye benzer bir görünüm görür?**",
 ["Dolunay", "Yeni ay", "İlk dördün", "Hilal"],
 ["Ay'ın Güneş ile Dünya'nın arasında olduğunu sanır; ortada mavi pelerinli öğrenci vardır.", "Üçünün aynı doğru üzerinde olduğunu gözden kaçırır; ilk dördünde Ay yan tarafta olurdu.", "Aydınlık yarının ancak ince bir kısmının görüleceğini düşünür; burada tamamı görülür."],
 "Fenerli öğrenci solda, mavi pelerinli öğrenci ortada, balonlu öğrenci sağdadır. Balonun aydınlık yarısı fenere, yani aynı zamanda mavi pelerinli öğrenciye dönüktür. Aydınlık yarının tamamı görüldüğü için görünüm dolunaya benzer.", "P30", "Öğrenci oyuncuların sırasını yalnız sahneden görür."),
t("model_yenileme", "tablolu", "KG4", "zor", "Evre modellerini araştırma yaptıktan sonra yenileyen üç grup, çalışmalarını bir tabloda özetliyor. Öğretmen, yapılan değişikliğin yeni kanıta uyup uymadığını denetliyor.\n\n**Hangi grupların değişikliği, buldukları yeni kanıta uygun <u>değildir</u>?**",
 ["Yalnız M", "Yalnız L", "K ve L", "K ve M"],
 ["L'de top sabitken Dünya'nın çevresinde dolaştırılmıştır; bu, kanıta tam uyar.", "İki grup da kanıtın söylediği değişikliği yapmıştır; asıl uyumsuzluk M'dedir.", "M'yi doğru bulur ama K'yi de ekler; yarının siyaha boyanması kanıta uygundur."],
 "K, Ay'ın bir yarısının ışık aldığını öğrenip topun öteki yarısını siyaha boyamıştır; uygundur. L, topu Dünya'nın çevresinde dolaştırmıştır; uygundur. M ise sürenin 29,5 gün olduğunu bulduğu hâlde 24 saat yazmıştır; bu değişiklik kanıta uymaz.", "P31", "Öğrenci her grubun kanıtını ve değişikliğini yalnız tablodan okur."),
t("karsilastirma", "görselli", "KG1", "zor", "Türkiye'den farklı gecelerde çekilen iki fotoğrafta Ay hilal biçimindedir. Arkeolog Oya, fotoğrafların hangisinin yeni aydan önce çekildiğini bulmaya çalışıyor.\n\n**Fotoğraflardan sonraki iki gecede Ay'ın görünen aydınlık kısmı nasıl değişir?**",
 ["1'de küçülür, 2'de büyür.", "1'de büyür, 2'de küçülür.", "İkisinde de büyür.", "İkisinde de küçülür."],
 ["Aydınlık tarafın yönünü ters yorumlar; sağı aydınlık hilal büyümektedir.", "Her hilalin dolunaya doğru gittiğini sanır; solu aydınlık hilal yeni aya gider.", "Her hilalin yeni aydan önce görüldüğünü düşünür; 2 yeni aydan sonradır."],
 "1. fotoğrafta sol kenar aydınlıktır; bu hilal son dördünden sonra görülür ve yeni aya doğru küçülür. 2. fotoğrafta sağ kenar aydınlıktır; bu hilal yeni aydan sonra görülür ve ilk dördüne doğru büyür.", "P32", "Öğrenci hilallerin hangi kenarının aydınlık olduğunu yalnız fotoğraflardan görür."),
t("bilgi_secme", "bağlam", "KG9", "orta", "Kuzeni, İzmir'den Can'a \"Bu gece Ay'ın tam yarısı aydınlık.\" diye mesaj atıyor. Can, evrenin ilk dördün mü son dördün mü olduğunu anlamak için kuzenine bir soru soracaktır.\n\n**Can'ın evreyi belirlemesini sağlayacak soru hangisidir?**",
 ["\"Ay'ın hangi yarısı aydınlık görünüyor?\"", "\"Ay'ın üzerindeki lekeler görünüyor mu?\"", "\"Bu gece gökyüzünde bulut var mı?\"", "\"Ay sana ne kadar büyük görünüyor?\""],
 ["Lekeler iki dördünde de görülebilir; evreyi ayırt ettirmez.", "Bulut, Ay'ın görülmesini etkiler ama hangi evrede olduğunu göstermez.", "Ay'ın görünen büyüklüğü iki dördünde de hemen hemen aynıdır."],
 "İlk ve son dördünde Ay'ın yarısı aydınlık görünür; fark, hangi yarının aydınlık olduğudur. Türkiye'den bakınca ilk dördünde sağ yarı, son dördünde sol yarı aydınlıktır. Bu yüzden gereken bilgi aydınlık yarının yönüdür."),
t("model_benzetme", "görselli", "KG6", "zor", "Karanlık odadaki model üstten çizilmiştir. Öğrenci topa bakınca topu yandaki gibi görüyor. Lamba K, L, M ve N ile gösterilen yerlerden birindedir.\n\n**Öğrencinin gördüğü görünüme göre lamba nerededir?**",
 ["K", "L", "M", "N"],
 ["Aydınlık yarının lambanın ters yönünde olacağını sanır; ışık geldiği tarafı aydınlatır.", None, "Lamba öğrencinin arkasında olsaydı topun bize bakan yüzünün tamamı aydınlık olurdu.", "Lamba topun arkasında olsaydı öğrenci topun karanlık yanını görürdü."],
 "Öğrenci topun sağ yarısını aydınlık görüyor. Bir cismin lambaya bakan yarısı aydınlanır; demek ki lamba öğrencinin sağındadır. Çizimde öğrenci yukarıya, topa baktığı için sağ tarafındaki yer L'dir.", "P33", "Öğrenci topun hangi yarısının aydınlık olduğunu ve yerleri yalnız çizimden görür.", dogru="L"),
t("karar", "görselli", "KG8", "orta", "Bilim kulübü, ziyaretçilere evrelerin nasıl oluştuğunu hareketle gösterebilecek bir çalışma seçecektir. Üç öğrenci grubu K, L ve M çalışmalarını sunuyor.\n\n**Kulübün amacına en uygun çalışma ve gerekçesi hangisidir?**",
 ["L; ışık alan top, Dünya'nın çevresinde döndürülebilir.", "K; sekiz evrenin tümü aynı anda görülebilir.", "M; evrelerin hangi günlerde görüldüğü anlaşılabilir.", "K; evreler oluş sırasına göre dizilebilir."],
 ["Evreleri tanıtır ama Güneş, Dünya ve Ay'ı içermediği için nasıl oluştuklarını göstermez.", "Zamanı gösterir ama evrelerin oluşmasını sağlayan ışığı ve hareketi göstermez.", "Sıralamak evrelerin nedenini açıklamaz; resimler hareket ettirilerek denenemez."],
 "Evrelerin oluşumunu göstermek için ışık kaynağı, Dünya ve onun çevresinde dolanan Ay gerekir. Bunların üçü de yalnız L'de vardır ve kol döndürülebilir. K evrelerin resimlerini, M ise günlerini gösterir.", "P34", "Öğrenci çalışmaların parçalarını yalnız görselden görür."),
t("surec_siralama", "görselli", "KG17", "kolay", "Kahvaltıda tabaklara bakan Alya, yiyecekleri Ay'ın evrelerine benzetiyor. Yeni aydan sonra dolunaya kadar görülen sırayı tabaklarla göstermek istiyor.\n\n**Alya'nın tabakları hangi sırayla dizmesi gerekir?**",
 ["Üçgen – daire – yıldız", "Yıldız – daire – üçgen", "Daire – üçgen – yıldız", "Üçgen – yıldız – daire"],
 ["Sırayı dolunaydan başlatır; aydınlık kısım büyümek yerine küçülür.", "Yarım görünümü hilalden önce koyar; yeni aydan sonra önce hilal görülür.", "Dolunayı ilk dördünden önce koyar; aydınlık kısım yavaş yavaş artmalıdır."],
 "Muz ince bir hilale, yarım portakal dilimi ilk dördüne, yuvarlak ekmek dolunaya benzer. Yeni aydan dolunaya giderken görünen aydınlık kısım büyür. Bu yüzden sıra muz (üçgen), portakal (daire), ekmek (yıldız) olmalıdır.", "P35", "Öğrenci hangi işaretin hangi biçime ait olduğunu yalnız görselden görür."),
t("kanit_secme", "görselli", "KG14", "zor", "Güneşli bir öğleden sonra Ay'ı gören Işıl, elindeki beyaz topu Ay'ın hemen yanında görünecek biçimde havaya kaldırıyor ve ikisini karşılaştırıyor.\n\n**Işıl'ın gördüğü benzerlik neyi destekler?**",
 ["Ay'ın aydınlık görünen kısmını Güneş'in konumu belirler.", "Ay'ın aydınlık görünen kısmını Dünya'nın gölgesi belirler.", "Ay ile topun büyüklükleri birbirine eşittir.", "Ay da top da gündüzleri kendi ışığını üretir."],
 ["Topun üzerinde Dünya'nın gölgesi yoktur, yine de yarısı Ay'daki gibi karanlıktır.", "Yan yana görünmeyi büyüklük eşitliği sanır; Ay çok uzakta olduğu için küçük görünür.", "Topun parlak yarısı Güneş'ten gelen ışığı yansıtır; top ışık üretmez."],
 "Güneş sağdadır ve hem topun hem Ay'ın sağ yarısı aydınlıktır. İkisini aynı ışık aynı yönden aydınlattığı için görünümleri benzer. Öyleyse Ay'ın aydınlık görünen kısmı, Güneş ışığının geldiği yöne ve bizim bakışımıza bağlıdır.", "P36", "Öğrenci top ile Ay'ın aynı yarısının parlak olduğunu yalnız görselden görür."),
t("hipotez_sinama", "bağlam", "KG11", "zor", "Tarık'ın hipotezi şöyle: \"Topun lambaya göre konumu değişirse topun görünen aydınlık kısmı da değişir.\" Bunu karanlık bir odada lamba, top ve kendi gözlemiyle sınayacaktır.\n\n**Tarık'ın hipotezini sınamak için hangi planı uygulaması gerekir?**",
 ["Lambayı ve topu aynı bırakıp yalnız topun yerini değiştirmek", "Topun yerini aynı bırakıp yalnız lambanın gücünü değiştirmek", "Topun yerini, büyüklüğünü ve lambayı birlikte değiştirmek", "Lambayı kapatıp topun yerini değiştirmek ve topa bakmak"],
 ["Işık gücünün etkisini araştırır; hipotezdeki değişken topun konumudur.", "Birden çok şey değiştiği için sonucun hangisinden kaynaklandığı anlaşılamaz.", "Işık olmayınca topun aydınlık kısmı oluşmaz; hipotez sınanamaz."],
 "Hipotezde değiştirilen etken topun konumu, gözlenen sonuç ise görünen aydınlık kısımdır. Adil bir denemede yalnız topun yeri değişmeli; lamba ve top aynı kalmalıdır. Ötekiler ya başka bir etkeni araştırır ya da sonucu belirsiz bırakır."),
t("kavram", "bağlam", "KG17", "kolay", "**Ay'ın hangi hareketi evrelerinin oluşmasını sağlar?**",
 ["Dünya'nın çevresinde dolanması", "Kendi ekseni çevresinde dönmesi", "Güneş'e yaklaşıp uzaklaşması", "Gece doğudan batıya kayması"],
 ["Dönmek hangi yarının aydınlandığını değiştirmez; Güneş'e bakan yarı hep aydınlıktır.", "Uzaklık görünen aydınlık kısmı belirlemez; önemli olan üç gök cisminin konumudur.", "Bu, Dünya'nın dönmesi nedeniyle görülen günlük harekettir; bir gecede evre değişmez."],
 "Ay, Dünya'nın çevresinde dolanırken Güneş'e ve Dünya'ya göre konumu değişir. Bu yüzden aydınlık yarısının Dünya'dan görülen kısmı da değişir ve evreler oluşur. Ay'ın kendi çevresinde dönmesi evreleri oluşturmaz.", baglam=False),
t("oncullu", "öncüllü", "KG10", "orta", "Bir öğrenci, evrelerle ilgili araştırmasında üç genelleme yazıyor ve her biri için kendi gözlem defterinden kanıt arıyor.\n\nI. Evreler her ay aynı sırayla yinelenir.\nII. Ay, her gece yarısı mutlaka görülür.\nIII. İki ana evre arasında yaklaşık bir hafta vardır.\n\n**Hangi genellemeler doğrudur?**",
 ["Yalnız I", "I ve II", "I ve III", "II ve III"],
 ["Yaklaşık 29,5 günlük sürenin dört ana evreye bölündüğünü düşünmez, III'ü yanlış sayar.", "Yeni ayda Ay'ın görülmediğini unutur ve II'yi doğru kabul eder.", None, "II'yi doğru, düzenli yinelenmeyi ise yanlış sayar; oysa evreler periyodiktir."],
 "I doğrudur; sıra hep yeni ay, ilk dördün, dolunay ve son dördündür. II yanlıştır; yeni ayda Ay görülmez, bu tek örnek genellemeyi çürütür. III doğrudur; yaklaşık 29,5 gün dört aralığa bölününce her biri yaklaşık bir haftadır.", dogru="I ve III"),
t("varsayim", "bağlam", "KG5", "zor", "Bilim kurgu öyküsü yazan Selin, Ay'ın her yanının kendi ışığını eşit parlaklıkta ürettiği bir dünya düşlüyor. Öteki hareketlerin hepsi gerçektekiyle aynıdır.\n\n**Selin'in öyküsündeki insanlar Ay'ı bir ay boyunca nasıl görür?**",
 ["Göründüğü her zaman tam daire biçiminde", "Bugünkü gibi sırayla değişen evrelerle", "Göründüğü her zaman ince bir hilal olarak", "Yalnız dolunay ve yeni ay evreleriyle"],
 ["Evrelerin yalnız dolanmaya bağlı olduğunu sanır; Güneş'in aydınlatması da gereklidir.", "Işığın yalnız bir kenardan çıkacağını düşünür; öyküde her yan eşit parlaktır.", "Ay'ın bazen sönük olacağını düşünür; öyküde Ay ışığını sürekli üretmektedir."],
 "Gerçekte evreler, Ay'ın yalnız Güneş'e bakan yarısının aydınlık olmasından ileri gelir. Öyküde Ay'ın her yanı parlaktır; karanlık yarısı yoktur. Bu yüzden Ay hangi konumda olursa olsun tam daire biçiminde görünür."),
]
def o(tip, z, k, *p, g=None):
    x = dict(tip=tip, z=z, k=k, p=list(p))
    if g: x["g"] = g
    return x
O = [
o("model_onerme", "orta", "Fen projesi için bir araya gelen grup, Ay'ın evrelerini gösteren bir model yapacaktır. Grubun masasında kullanabileceği malzemeler durmaktadır.",
 ("**Modelde Güneş'i, Dünya'yı ve Ay'ı temsil edecek malzemeleri görselden seçerek yazınız.**", "Güneş: masa lambası. Dünya: küçük yerküre. Ay: beyaz köpük top.", 3, "Doğru eşleştirilen her gök cismi 1 puandır; Ay için çubuğu, Güneş için siyah kâğıdı yazan o eşleştirmeden puan alamaz."),
 ("**Modelin nasıl çalıştırılacağını üç adımda yazınız.**", "1) Oda karartılır, lamba yakılıp yeri sabit tutulur. 2) Çubuğa takılan top, yerkürenin çevresinde dolaştırılır. 3) Her konumda yerkürenin yanından topa bakılır ve görünen aydınlık kısım çizilir.", 3, "Lambayı sabit tutmayı yazan 1 puan, topu yerkürenin çevresinde dolaştırmayı yazan 1 puan, topa yerküreden bakıp görünümü kaydetmeyi yazan 1 puan alır."), g="P45"),
o("siralama", "kolay", "Fotoğraf sergisi hazırlayan Barış, Türkiye'den aynı ay içinde çektiği dört Ay fotoğrafının tarihini not etmeyi unutmuştur. Çekime yeni aydan birkaç gün sonra başladığını hatırlıyor.",
 ("**Fotoğrafları çekiliş sırasına göre diziniz.**", "2 – 4 – 1 – 3.", 2, "Yalnız ilk fotoğrafı (2) ya da yalnız son fotoğrafı (3) doğru yerleştiren cevap 1 puan alır."),
 ("**Barış'ın hangi iki fotoğraf arasında dolunayı kaçırdığını nedeniyle açıklayınız.**", "4 ile 1 arasında. 4. fotoğrafta aydınlık kısım büyümektedir, 1. fotoğrafta küçülmeye başlamıştır; dolunay bu ikisinin arasında olur.", 3, "Yalnız \"4 ile 1\" yazan 1 puan; büyüme ve küçülmeden yalnız birini belirten 2 puan alır."), g="P40"),
o("gorus_degerlendirme", "orta", "Televizyondaki bir programda iki konuk tartışıyor.\nBirinci konuk: \"Evreler, Dünya'nın gölgesi Ay'a düştüğü için oluşur.\"\nİkinci konuk: \"Ay'ın aydınlık yarısını her gün farklı miktarda gördüğümüz için oluşur.\"",
 ("**Hangi konuğun açıklamasının doğru olduğunu gerekçesiyle belirleyiniz.**", "İkinci konuk. Ay'ın Güneş'e bakan yarısı hep aydınlıktır; Ay, Dünya'nın çevresinde dolandıkça bu yarının bize dönük kısmı değişir.", 3, "Yalnız \"ikinci konuk\" yazan 1 puan; aydınlık yarıdan söz edip Ay'ın dolanmasını belirtmeyen 2 puan alır."),
 ("**Öteki konuğa hatasını gösterecek bir gözlem ya da model öneriniz.**", "Örnek: Karanlık odada top, başın gölgesine girmeden yan tarafta tutulur; gölge düşmediği hâlde topun yarısı karanlık görünür. Hilal günlerinde Ay'ın Güneş'le aynı tarafta olması da kabul edilir.", 3, "Gözlem ya da modeli yazıp gölge düşüncesini nasıl çürüttüğünü belirtmeyen 2 puan; yalnız \"model yaparım\" diyen 1 puan alır.")),
o("model_kullanma", "zor", "Kuzeyden bakılarak çizilen modelde Ay, ok yönünde dolanırken üç konumda gösterilmiştir. Efe, bu konumlarda Ay'ın Türkiye'den nasıl göründüğünü bulmak istiyor.",
 ("**X, Y ve Z konumlarında Dünya'dan görülen evrelerin adlarını yazınız.**", "X: yeni ay, Y: ilk dördün, Z: dolunay.", 3, "Doğru yazılan her evre 1 puandır; X ile Z'yi karıştıran öğrenci yalnız Y'den puan alır."),
 ("**Y konumundaki Ay'ın Türkiye'den görünüşünü çizip aydınlık kısmını belirtiniz.**", "Bir daire çizilir; sağ yarısı aydınlık, sol yarısı karanlık bırakılır.", 2, "Ay'ı yarım çizen ama sol yarısını aydınlık gösteren cevap 1 puan alır."), g="P41"),
o("model_yenileme", "orta", "Kartondan evre modeli yapan İrem, Ay'ı temsil eden topu tabana yapıştırmıştır. Arkadaşları modelde evrelerin değişmediğini söylüyor.",
 ("**Modelin evreleri gösterememesinin nedenini açıklayınız.**", "Top yapıştırıldığı için yerkürenin çevresinde dolanamıyor. Ay'ın konumu değişmeyince Dünya'dan hep aynı görünüm elde edilir.", 3, "Yalnız \"top hareket etmiyor\" yazan 1 puan; topun yerkürenin çevresinde dolanması gerektiğini belirtip evreyle bağını kurmayan 2 puan alır."),
 ("**Bu eksiği gideren bir değişiklik tasarlayınız.**", "Örnek: Top bir çubuğun ucuna takılır, çubuk yerkürenin altındaki bir raptiyeye bağlanır; böylece top yerkürenin çevresinde döndürülür, ampul yerinde kalır.", 3, "Topun yerkürenin çevresinde dolanmasını sağlayan ama nasıl yapılacağını anlatmayan 2 puan; ampulü dolaştırmayı öneren cevap 1 puan alır."), g="P46"),
o("veri_yorumlama", "zor", "Bir gözlem uygulaması, iki ay boyunca Ay'ın bize dönük yüzünün ne kadarının aydınlık göründüğünü grafikle veriyor.",
 ("**İki dolunay arasında yaklaşık kaç gün geçtiğini grafikten okuduğunuz günlerle bulunuz.**", "Yaklaşık 29-30 gün. Dolunaylar 20. gün ve 49-50. gün dolayındadır; 49,5 − 20 = 29,5.", 2, "Dolunay günlerini doğru okuyup farkı hesaplamayan ya da yanlış hesaplayan cevap 1 puan alır."),
 ("**Üçüncü dolunayın yaklaşık hangi gün görüleceğini nedeniyle tahmin ediniz.**", "Yaklaşık 79. gün (78-80 kabul edilir). Evreler düzenli olarak yaklaşık 29,5 günde bir yinelendiği için 49-50. güne bu süre eklenir.", 3, "Doğru günü yazıp düzenli yinelenmeden söz etmeyen 2 puan; yinelendiğini söyleyip günü yanlış bulan 1 puan alır."), g="P42"),
o("arastirma_planlama", "orta", "Okulun açık hava günlüğü köşesinde, bir sınıfın Ay'ı 30 gün boyunca gözleyerek evrelerin düzenini ortaya çıkarması isteniyor. Sınıf, işe başlamadan önce bir plan yapacaktır.",
 ("**Bu gözlemle yanıtlanabilecek bir araştırma sorusu yazınız.**", "Örnek: \"Ay'ın görünen aydınlık kısmı 30 gün boyunca nasıl değişir?\" ya da \"Aynı evre kaç gün sonra yeniden görülür?\"", 2, "Ay'la ilgili olup 30 günlük gözlemle yanıtlanamayan bir soru yazan cevap 1 puan alır."),
 ("**Gözlem kayıt tablosunda bulunması gereken üç sütunu gerekçeleriyle yazınız.**", "Tarih: değişimi sıralamak için. Saat: gözlemleri karşılaştırabilmek için. Ay'ın çizimi: evreyi belirlemek için. Hava durumu ya da gözlem yeri de kabul edilir.", 3, "Gerekçesiyle yazılan her uygun sütun 1 puandır; üç sütunu gerekçesiz sıralayan cevap toplam 1 puan alır.")),
o("model_kullanma", "zor", "Karanlık bir spor salonunda beyaz bir top asılmış ve bir projektörle tek yönden aydınlatılmıştır. Üç öğrenci topun çevresinde durup gördüğünü çizecektir. Öğrencilerin tişörtlerinde yıldız, üçgen ve kare işareti vardır.",
 ("**Topu dolunaya ve yeni aya benzer gören öğrencileri nedenleriyle belirleyiniz.**", "Yıldız: projektörle aynı tarafta durduğu için topun aydınlık yarısının tamamını görür, dolunaya benzer. Kare: karşı tarafta olduğu için karanlık yarıyı görür, yeni aya benzer.", 4, "Her öğrenciyi doğru evreyle eşleştirmek 1 puan, nedenini aydınlık yarıya göre açıklamak 1 puandır."),
 ("**Üçgen işaretli öğrencinin topu ince bir hilal gibi görmesi için hangi öğrenciye doğru yürümesi gerektiğini yazınız.**", "Kare işaretli öğrenciye doğru yürümelidir; o tarafa gittikçe topun aydınlık yarısının daha az kısmını görür.", 2, "\"Kareye doğru\" yazıp aydınlık kısmın azaldığını belirtmeyen cevap 1 puan alır."), g="P47"),
o("veri_yorumlama", "zor", "Ay takvimindeki aylar, Ay'ın evrelerine göre başlar ve bir yıl 12 aydan oluşur. Bir öğrenci, Ramazan ayının başladığı tarihleri üç yıl için tabloya yazıyor. Kullandığımız takvimde ise bir yıl 365 gündür.",
 ("**Ramazan'ın 2026'dan 2027'ye kaç gün erkene geldiğini tablodan bulunuz.**", "11 gün; 19 Şubat'tan 8 Şubat'a.", 1, "Kısmi puan yoktur."),
 ("**Ramazan'ın her yıl daha erken başlamasının nedenini iki yılın gün sayılarını karşılaştırarak açıklayınız.**", "Ay takviminde 12 ay, evrelerin yinelenme süresine göre yaklaşık 354-355 gün sürer. Bu, 365 günden 10-11 gün kısadır; bu yüzden Ramazan her yıl daha erken başlar.", 3, "\"Ay yılı daha kısadır\" yazıp gün sayısı kullanmayan 1 puan; iki gün sayısını yazıp farkı Ramazan'ın erken gelmesiyle ilişkilendirmeyen 2 puan alır."), g="P43"),
o("hata_bulma", "orta", "Bir çocuk romanında şunlar yazıyor: \"Pazartesi gecesi dolunay vardı. Salı gecesi incecik bir hilal gördük. Bir hafta sonra Ay hiç görünmedi, yeni ay olmuştu. Yeni aydan bir gün sonra da kocaman bir dolunay ormanı aydınlattı.\"",
 ("**Metindeki bilimsel hatalardan ikisini belirleyiniz.**", "Dolunaydan bir gün sonra hilal görülmez. Dolunaydan bir hafta sonra yeni ay değil, son dördün görülür. Yeni aydan bir gün sonra dolunay olmaz (ikisi yeter).", 2, "Belirlenen her doğru hata 1 puandır; yalnız \"sıra yanlış\" diyen cevap puan almaz."),
 ("**Metni, dolunaydan sonraki iki haftayı doğru anlatacak biçimde yeniden yazınız.**", "Örnek: \"Pazartesi gecesi dolunay vardı. Sonraki gecelerde Ay'ın aydınlık kısmı küçüldü. Bir hafta kadar sonra yarısını gördük; son dördündü. İki hafta kadar sonra Ay hiç görünmedi, yeni ay olmuştu.\"", 3, "Aydınlık kısmın küçüldüğünü yazan 1 puan, bir hafta sonra son dördünü yazan 1 puan, iki hafta sonra yeni ayı yazan 1 puan alır.")),
o("model_degerlendirme", "zor", "Kardeşine evreleri anlatmak isteyen Cemre, sarı bir kâğıt dairenin üzerinde siyah bir daireyi kaydırıyor. Kardeşi, \"Demek ki Ay'ın önüne kara bir şey geliyor.\" diyor.",
 ("**Bu modelin evrelerle ilgili doğru gösterdiği bir özelliği yazınız.**", "Ay'ın bize görünen aydınlık kısmının zamanla değiştiğini, büyüyüp küçüldüğünü gösterir.", 1, "Kısmi puan yoktur."),
 ("**Modelin kardeşi nasıl yanılttığını ve bu yanılgıyı önlemek için modelde neyin değişmesi gerektiğini yazınız.**", "Kardeş, Ay'ın önünün bir cisimle ya da gölgeyle kapandığını sanır. Oysa karanlık kısım Ay'ın ışık almayan yarısıdır. Siyah daire yerine tek yönden ışık alan bir top kullanılmalı, top gözlemcinin çevresinde dolaştırılmalıdır.", 4, "Yanılgıyı açıklayan 2 puan, ışık kaynağı ve top öneren 2 puan alır; önerisinde topu yazıp ışığın tek yönden gelmesini belirtmeyen bu bölümden 1 puan alır."), g="P48"),
o("veri_yorumlama", "orta", "Yeni aydan başlayarak gözlem yapan Kuzey, her gözlemde Ay'ın görünen yüzünün yüzde kaçının aydınlık olduğunu tahmin edip grafiğe işliyor. Kayıtlardan biri öteki gözlemlerle uyuşmuyor.",
 ("**Hatalı olduğunu düşündüğünüz gözlem gününü grafikteki değerleri kullanarak belirleyiniz.**", "15. gün. 12. günde %90, 19. günde %88 aydınlıkken arada %20 olamaz; bu günlerde Ay dolunaya yakındır.", 3, "Yalnız \"15. gün\" yazan 1 puan; komşu günlerden yalnız birinin değerini kullanan 2 puan alır."),
 ("**Bu günün olması gereken yaklaşık değerini nedeniyle yazınız.**", "Yaklaşık %100. Yeni aydan yaklaşık 15 gün sonra dolunay görülür.", 2, "%90'dan büyük bir değer yazıp dolunaydan söz etmeyen cevap 1 puan alır."), g="P44"),
o("karsilastirma", "kolay", "Ay günlüğü tutan Meryem, iki farklı gecede de Ay'ı göremediğini yazıyor. Köy meydanında çektiği iki fotoğrafı günlüğüne yapıştırıyor.",
 ("**K ve L gecelerinde Ay'ın görülememesinin nedenlerini ayrı ayrı açıklayınız.**", "K gecesinde gökyüzü bulutludur; bulutlar Ay'ı kapatmış olabilir. L gecesinde hava açıktır ama Ay yoktur; Ay yeni ay evresinde olabilir (ya da henüz doğmamış veya batmış olabilir).", 4, "Her gece için görseldeki duruma uygun neden 2 puandır; L için yalnız \"Ay yoktu\" yazan o geceden puan almaz."),
 ("**Meryem'in K gecesindeki evreyi tahmin etmek için kullanabileceği bir bilgi yazınız.**", "Birkaç gün önce ve sonra gördüğü evrelerin tarihleri; güvenilir bir Ay takvimi de kabul edilir.", 1, "Kısmi puan yoktur."), g="P49"),
o("varsayim", "zor", "Bir bilgisayar oyununda Ay, Dünya'nın çevresindeki dolanmasını bugünkünün iki katı sürede tamamlayacak biçimde değiştirilebiliyor. Oyuncular bu değişikliğin sonuçlarını tartışıyor.",
 ("**Oyunda iki dolunay arasındaki sürenin nasıl değişeceğini nedeniyle tahmin ediniz.**", "Süre uzar (yaklaşık iki katına çıkar). Evreler Ay'ın dolanmasıyla oluşur; Ay yavaş dolanınca aynı konuma daha geç gelir.", 3, "Yalnız \"uzar\" yazan 1 puan; dolanmanın yavaşladığını yazıp bunu evrelerle ilişkilendirmeyen 2 puan alır."),
 ("**Bu değişikliğin evrelerin sırasını etkileyip etkilemeyeceğini açıklayınız.**", "Etkilemez. Ay aynı yönde dolandığı için yine yeni ay, ilk dördün, dolunay, son dördün sırası görülür; yalnız aradaki süreler uzar.", 2, "\"Etkilemez\" yazıp dolanma yönünün ya da konumların sırasının aynı kaldığını belirtmeyen cevap 1 puan alır.")),
o("model_yenileme", "orta", "Bir grup, evre modelini iki kez yenilemiş ve şu notları tutmuştur.\n1. model: Lamba ve top vardı, Dünya yoktu.\n2. model: Topun çevresinde dolandığı bir yerküre eklendi.\nGrup şimdi modele hangi evrenin ne zaman görüldüğünü anlatan bir bölüm de eklemek istiyor.",
 ("**Birinci modelde yerküre bulunmamasının neden bir eksik olduğunu açıklayınız.**", "Evreler, Ay'ın Dünya'dan görünüşüdür. Yerküre olmayınca topa nereden bakılacağı ve topun neyin çevresinde dolanacağı belli olmaz.", 2, "Yalnız \"Dünya da gereklidir\" diyen cevap 1 puan alır."),
 ("**Üçüncü model için evrelerin zamanını gösteren bir ekleme tasarlayınız.**", "Örnek: Topun yoluna, yeni aydan başlayarak yaklaşık 7'şer gün arayla dört işaret konur; her işarete ana evrenin adı ve yaklaşık günü (0, 7, 15, 22) yazılır, tur yaklaşık 29,5 günde biter.", 4, "Yol üzerine işaret koymayı yazan 1 puan, dört ana evreyi doğru sırayla yazan 1 puan, aralarında yaklaşık bir hafta olduğunu yazan 1 puan, turun yaklaşık 29,5 günde bittiğini yazan 1 puan alır.")),
]
