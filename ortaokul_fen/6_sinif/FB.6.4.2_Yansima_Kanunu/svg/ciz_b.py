"""FB.6.4.2 Yansıma kanunu, ikinci grup: P37"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
R = {}; W, H = 620, 700; Y = 112
def atis(i):
    s = dik(0, 0, W, H, "#dcc7a0", c="none", k=0) + "".join(cizgi(x, Y, x, H, "#c9b285", 3) for x in range(62, W, 62)) + "".join(cizgi(0, y, W, y, "#c9b285", 3) for y in range(174, H, 62)) + dik(0, 0, W, Y - 14, "#b5654a", 0, k=5) + "".join(cizgi(x + 30 * (j % 2), 24 * j, x + 30 * (j % 2), 24 * j + 24, "#8a4632", 3) for j in range(4) for x in range(30, W + 30, 60)) + "".join(cizgi(0, 24 * j, W, 24 * j, "#8a4632", 3) for j in (1, 2, 3)) + dik(0, Y - 16, W, 16, "#e9e2d6", 0, k=4)
    yt = Y + 16                                    # topun duvara değdiği anda merkezi
    x1, y1, x2, y2 = ((130, 560, 490, 560), (310, 560, 310, 560), (158, 214, 462, 214))[i]; xm = (x1 + x2) / 2
    a = math.degrees(math.atan2(yt - y1, xm - x1)) + 90
    def nok(p, q): n = max(2, int(math.dist(p, q) / 21)); return "".join(el(p[0] + (q[0] - p[0]) * t / n, p[1] + (q[1] - p[1]) * t / n, 5, renk="#1f2933", c="none", k=0) for t in range(n + 1))
    def cocuk(x, y, d, c, sac, sapka): x -= 74 * math.sin(math.radians(d)); y += 74 * math.cos(math.radians(d)); return el(x + 5, y + 8, 60, 44, "#000", "none", 0, .15) + g(cocuk_ust(c, sac, sapka=sapka), x, y, 1, d - 90)
    s += nok((x1, y1), (xm, yt)) + cocuk(x1, y1, a, "#4f9d8a", "#3a2418", "#d9302a")
    if i != 1: s += nok((xm, yt), (x2, y2)) + cocuk(x2, y2, -a, "#3f6fb5", "#3a2a1e", None)
    bx, by = xm + (x2 - xm) * .55, yt + (y2 - yt) * .55
    return s + el(bx + 3, by + 5, 17, renk="#000", c="none", k=0, op=.18) + el(bx, by, 17, renk="#ffd21f", k=4) + el(bx - 5, by - 6, 5, renk="#fff6c0", c="none", k=0)
R["P37"] = paneller([atis(i) for i in range(3)], W, H)
bas(__file__, R)
