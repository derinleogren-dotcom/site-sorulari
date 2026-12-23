"""FB.5.2.2 Dinamometre modeli, ikinci grup: P09"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
P_ = al("FB.5.2.1", "parca.py"); R = {}
def p09():
    w, h = 860, 960; x = 430
    a = duvar(w, h, "#eef3ea") + yol(f"M0 0H{w}V60" + "".join(f"q-43 50-86 0" for _ in range(10)) + "z", "#d9705a", k=4) + dik(0, 0, w, 18, "#8a6242", 0, k=3)
    a += el(x, 118, 30, renk="none", c=K, k=20) + el(x, 118, 30, renk="none", c="#c9a23a", k=11) + dik(x - 13, 142, 26, 30, "#c9a23a", 4, k=4)
    d, u = grad("#f0d58a", "#a87a24", "x", "#d9b04a"); a += d + dik(x - 92, 168, 184, 430, u, 20, k=5) + dik(x - 52, 200, 66, 366, "#4a4032", 8, k=4) + P_.hy(x - 19, 206, 400, 46, 9, 6, "#dfe5ea") + dik(x + 30, 200, 44, 366, "#fffaf0", 4, k=3.5) + "".join(cizgi(x + 34 + (0 if i % 5 == 0 else 12), 216 + i * 16.5, x + 70, 216 + i * 16.5, K, 3) for i in range(21))
    a += cizgi(x - 19, 400, x - 19, 612, "#8b98a4", 9) + dik(x - 44, 396, 112, 12, "#d63a2f", 3, k=3) + dik(x - 40, 598, 44, 18, "#a87a24", 4, k=3.5) + kn(f"M{x-19} 612V640a26 26 0 1 1-26 26", "#8b98a4", 11, 4)
    # soğan filesi
    f_ = f"M{x-34} 690C{x-150} 730 {x-160} 880 {x-100} 920C{x-60} 944 {x+20} 944 {x+60} 920C{x+122} 880 {x+112} 730 {x-4} 690z"; so = lambda X, Y, r: el(X, Y, r, r * .92, "#c97a3a", K, 4) + yol(f"M{X} {Y-r*.92}Q{X-r*.9:.0f} {Y} {X} {Y+r*.92}M{X} {Y-r*.92}Q{X+r*.9:.0f} {Y} {X} {Y+r*.92}M{X} {Y-r*.92}V{Y+r*.92}M{X-4} {Y-r*.92}l4-22 6 20", c="#8a4a1c", k=2.5) + el(X - r * .4, Y - r * .3, r * .16, r * .24, "#fff", "none", 0, .5)
    a += "".join(so(*p) for p in ((x - 74, 800, 46), (x + 26, 796, 46), (x - 24, 866, 50), (x - 98, 872, 38), (x + 58, 872, 38))) + kirpyol(f_, "".join(cizgi(x - 300 + i * 26, 680, x - 40 + i * 26, 940, "#d63a2f", 2.6) + cizgi(x - 300 + i * 26, 940, x - 40 + i * 26, 680, "#d63a2f", 2.6) for i in range(22))) + yol(f_, c="#d63a2f", k=4) + kn(f"M{x-44} 690Q{x-20} 706 {x+6} 690", "#d63a2f", 10, 3)
    for m, mx, my, hx, hy_ in (("yildiz", 110, 270, x - 30, 290), ("ucgen", 110, 402, x - 40, 402), ("daire", 750, 330, x + 60, 330), ("kare", 110, 640, x - 40, 676)): a += cizgi(mx, my, hx, hy_, "#1f6fd0", 4) + el(hx, hy_, 7, renk="#1f6fd0", c="#fff", k=2) + sem(m, mx, my, 36, "#1f6fd0")
    q = random.Random(3); b = duvar(w, h, "#eef1f8") + dik(0, 0, w, 60, "#b98457", 0, k=4) + dik(0, 42, w, 18, "#8a5a36", 0, "none", 0, .4)
    b += dik(x - 118 + 8, 108, 236, 700, "#000", 6, "none", 0, .13) + dik(x - 118, 98, 236, 700, "#e2bd86", 6, k=5) + "".join(yol(f"M{x-100+q.randint(0,120)} {130+i*52}q30-8 60 0t50 0", c="#b98d55", k=2.5) for i in range(13)) + el(x - 46, 130, 13, renk="#8b98a4", k=4)
    # lastik
    e = f"M{x-46} 132C{x-68} 160 {x-64} 380 {x-54} 402C{x-50} 412 {x-42} 412 {x-38} 402C{x-28} 380 {x-24} 160 {x-46} 132z"; b += yol(e, c=K, k=18) + yol(e, c="#58a95a", k=11)
    b += dik(x + 24, 170, 68, 560, "#fffdf6", 2, k=4) + "".join(cizgi(x + 28, 190 + i * 26, x + (74 if i % 5 == 0 else 56), 190 + i * 26, K, 3.5) for i in range(21))
    b += dik(x - 66, 396, 132, 20, "#f59ab5", 9, k=4) + "".join(dik(x - 54 + i * 26, 398, 11, 16, "#fff", 0, "none", 0) for i in range(5)) + yol(f"M{x-52} 416L{x-104} 610M{x-40} 416L{x+12} 610", c="#5a4a3a", k=4)
    b += yol(f"M{x-112} 604H{x+20}L{x+6} 676Q{x-46} 694 {x-98} 676z", "#d63a2f", k=5) + "".join(cizgi(x - 100 + i * 15, 612, x - 94 + i * 14, 676, "#8f1f18", 3) for i in range(9)) + el(x - 46, 604, 66, 13, "#f7e3df", K, 4)
    return paneller([a, b], w, h)
R["P09"] = p09()
bas(__file__, R)
