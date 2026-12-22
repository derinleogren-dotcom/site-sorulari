import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import *
R = {}
def _p14():
    W, H, y = 1850, 860, 600; s = masa(W, H, 480, "#dfe5e6", "#c8dcd3"); X = [185 + 370 * i for i in range(5)]; w, h, su = 250, 300, .56
    yb = y - 6 - (h - 20) * su
    # 1 limon suyu
    s += beher(X[0], y, w, h, su, "#f3e58c", True, limon_kesit(X[0] - 12, yb + 2, 62, 22) + "".join(el(X[0] + a, yb + b, 5, 3, "#fffbe0", "none", 0, .8) for a, b in ((-80, 60), (50, 90), (10, 50), (-40, 110), (80, 40), (-10, 130), (60, 130))))
    # 2 sirke, arkasında üzüm resimli koyu şişe
    d, u = grad("#3f5a35", "#2f4528", "x", "#6c8a5b")
    s += g(d + yol("M-20-400V-340C-20-300-62-300-62-250V-12Q-62 0-50 0H50Q62 0 62-12V-250C62-300 20-300 20-340V-400z", u, k=4) + yol("M-46-240V-30", c="#fff", k=7, op=.4) + dik(-26, -424, 52, 36, "#7d3f98", 6) + dik(-62, -246, 124, 130, "#f6f2e6", c=K, k=2.5) + "".join(el(a, b - 180, 14, renk="#7d3f98", c="#4b2260", k=2) for a, b in ((-26, -14), (0, -18), (26, -14), (-13, 6), (13, 6), (0, 27))) + yol("M0-206q-6-16 10-24q26 2 22 18z", "#5fa653", "#35683a", 2), X[1] + 84, 545, 1)
    s += beher(X[1] - 26, y, w, h, su, "#cfe6f1")
    # 3 sabunlu su
    s += beher(X[2], y, w, h, su, "#dbe9ee", True, kabar(X[2] - 105, int(yb) + 14, X[2] + 105, y - 24, 26, 5, (4, 9)) + kopuk(X[2] - 104, X[2] + 104, int(yb) + 4, 62, 80, 3, (10, 21)))
    # 4 tuzlu su
    s += beher(X[3] - 34, y, w, h, su, "#cfe6f1") + yigin(X[3] + 145, y + 8, 124, 52, "#ffffff", "#9fb0bc", 40, 4, True)
    # 5 kola
    s += beher(X[4], y, w, h, su, "#4a2413", True, kabarcik(X[4] - 105, int(yb) + 12, X[4] + 105, y - 24, 44, 7, (3, 7), "#c9a184") + kopuk(X[4] - 108, X[4] + 108, int(yb) + 3, 6, 30, 5, (5, 9))).replace('opacity=".72"', 'opacity=".95"')
    # turnusol şeritleri + damlalık
    for x, c, a in ((330, MAV, -9), (640, MAV, 5), (960, KIR, -6), (1270, KIR, 8)): s += g(dik(-126, -21, 260, 52, "#000", 3, "none", 0, .13) + dik(-130, -26, 260, 52, c, 3), x, 745, 1, a)
    return W, H, s + golge(1610, 772, 150) + g(damlalik(0, 0, 210, 84), 1450, 760, 1.6)
R["P14"] = _p14()
bas(__file__, R)
