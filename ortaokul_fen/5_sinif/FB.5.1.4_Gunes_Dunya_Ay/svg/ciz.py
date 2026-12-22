"""FB.5.1.4 Güneş, Dünya, Ay modelleri"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gokcisim import *
R = {}
SARI, YESIL, MAVI, KIRMIZI, TURUNCU = "#f2b705", "#2e9e4f", "#2f6fd0", "#d32f2f", "#ef7d1a"
def hamur(x, y, r, c1, c2, c3, t=1, k=4, iz=False):
    q = random.Random(t); d, u = kureg(c1, c2, c3); s = ""
    for a, b, o in ((-.3, .35, 20), (.35, -.15, -30), (.25, .55, 60)) if iz else ():
        s += g("".join(el(0, 0, r * .035 * j, r * .05 * j, "none", c3, 1.6, .5) for j in range(1, 4)), x + a * r, y + b * r, 1, o)
    return d + el(x, y, r, renk=u, k=k) + kirp(x, y, r, s) + yol(f"M{x-r*.7} {y-r*.32}A{r*.78} {r*.78} 0 0 1 {x-r*.28} {y-r*.7}", c="#fff", k=max(4, r * .055), op=.7)
GS, DN, AYR = ("#fff0a0", "#ffcf33", "#dc9a12"), ("#a8d3fb", "#3f8fe0", "#1f569e"), ("#f1f3f4", "#b4bbc1", "#7c858d")
# ---- P05
def p05():
    w, h = 440, 560; yy = 470; z = lambda c, m: dik(0, 0, w, h, c, c="none", k=0) + dik(0, yy, w, 90, m, c="none", k=0) + cizgi(0, yy, w, yy); L = []
    # topaç
    d, u = grad("#e8a35c", "#a8642c", "x", "#f6c98e"); s = z("#eef3f6", "#dfe5e8") + golge(220, 474, 90) + d + dik(209, 170, 22, 96, u, 8) + yol("M100 318C100 262 180 256 220 256S340 262 340 318C340 372 262 408 232 454Q220 474 208 454C178 408 100 372 100 318z", u, k=4)
    s += yol("M101 306Q220 356 339 306L340 324Q220 378 100 324z", "#d64545", K, 2.5) + yol("M112 352Q220 404 328 352L318 368Q220 414 122 368z", "#3f8fd0", K, 2.5) + yol("M206 452Q220 476 234 452L228 440H212z", "#8b98a4", K, 2.5) + yol("M130 288Q160 270 200 268", c="#fff", k=8, op=.7)
    s += yay_ok(220, 214, 128, 34, -62, 242, k=12, uc=38) + dik(209, 172, 22, 66, u, 8, "none", 0) + cizgi(209, 180, 209, 242) + cizgi(231, 180, 231, 242)
    L.append(s)
    # tren
    s = z("#f3efe4", "#cfe3bd").replace("", ""); s = dik(0, 0, w, h, "#e2efd6", c="none", k=0)
    cx, cy, rx, ry = 220, 350, 158, 104; s += el(cx, cy, rx + 26, ry + 24, "#d9c7a5", K, 2.5) + el(cx, cy, rx - 24, ry - 22, "#cfe6bb", K, 2.5)
    for i in range(40):
        a = 2 * math.pi * i / 40; s += cizgi(cx + (rx - 15) * math.cos(a), cy + (ry - 14) * math.sin(a), cx + (rx + 16) * math.cos(a), cy + (ry + 15) * math.sin(a), "#8a5a36", 6)
    s += el(cx, cy, rx + 9, ry + 8, "none", "#56616c", 5) + el(cx, cy, rx - 9, ry - 8, "none", "#56616c", 5) + golge(cx, 366, 50) + agac(cx, 366, 190)
    d1, u1 = grad("#e25a4e", "#b8322a"); lok = d1 + dik(-6, -58, 86, 42, u1, 10) + dik(-52, -92, 54, 76, "#3f8fd0", 5) + dik(-42, -82, 32, 28, "#d9eefa", 3) + dik(-60, -100, 70, 12, "#2f5f9e", 4) + dik(46, -86, 18, 30, "#4a5560", 3) + dik(40, -94, 30, 11, "#4a5560", 4) + el(84, -37, 8, renk="#ffe27a") + "".join(el(a, -10, 15, renk="#f2c14a") + el(a, -10, 4, renk=K) for a in (-34, 14, 58))
    vag = dik(-46, -52, 92, 34, "#f2b04a", 5) + "".join(cizgi(-46 + 23 * i, -52, -46 + 23 * i, -18, "#b87a22", 2) for i in range(1, 4)) + "".join(el(a, -10, 14, renk="#f2c14a") + el(a, -10, 4, renk=K) for a in (-26, 26))
    s += cizgi(170, 440, 210, 440, K, 6) + g(vag, 142, 452, .82, 8) + g(lok, 250, 466, .9, -3)
    s += yay_ok(cx, cy - 6, rx + 48, ry + 48, 12, -168, k=12, uc=38)
    L.append(s)
    # salıncak (boş koltuklu oyuncak)
    s = z("#eaf1f8", "#d9b98a") + golge(220, 474, 170) + cizgi(96, 180, 58, yy, K, 18) + cizgi(96, 180, 58, yy, "#b9824f", 12) + cizgi(344, 180, 382, yy, K, 18) + cizgi(344, 180, 382, yy, "#b9824f", 12) + cizgi(96, 180, 134, yy, K, 18) + cizgi(96, 180, 134, yy, "#cf9a63", 12) + cizgi(344, 180, 306, yy, K, 18) + cizgi(344, 180, 306, yy, "#cf9a63", 12) + dik(76, 164, 288, 22, "#cf9a63", 6)
    s = z("#eaf1f8", "#d9b98a") + golge(220, 474, 170) + cizgi(220, 176, 66, yy - 4, K, 20) + cizgi(220, 176, 66, yy - 4, "#cf9a63", 14) + cizgi(220, 176, 374, yy - 4, K, 20) + cizgi(220, 176, 374, yy - 4, "#cf9a63", 14) + dik(126, 316, 188, 14, "#b9824f", 4) + el(220, 172, 22, renk="#b9824f")
    s = s.replace(dik(126, 316, 188, 14, "#b9824f", 4), "")
    s += g(yol("M0 0V210", c=K, k=7) + yol("M0 0V210", c="#f2c14a", k=3, ek='stroke-dasharray="9 5"') + yol("M-50 196H50Q56 212 44 220H-44Q-56 212-50 196z", "#d64545") + yol("M-46 196V160H-34V196z", "#3f8fd0") , 220, 176, 1, 0) + el(220, 172, 8, renk="#4a5560")
    s += g("", 0, 0) + yay_ok(220, 176, 262, 262, 90, 54, k=12, uc=38).replace("", "") + yay_ok(220, 176, 262, 262, 90, 126, k=12, uc=38)
    L.append(s)
    # araba
    s = dik(0, 0, w, h, "#f6efe6", c="none", k=0) + dik(0, 420, w, 140, "#cfe3bd", c="none", k=0) + dik(0, 420, w, 88, "#7b8791") + "".join(dik(24 + 112 * i, 459, 62, 9, "#fff", 2, "none", 0) for i in range(4))
    s += golge(210, 446, 170) + yol("M50 420V356Q50 330 82 328L118 324L160 268Q168 256 186 256H268Q286 256 296 268L330 322L366 332Q388 338 388 362V420z", "#e8a33d", k=4) + yol("M140 324L172 280H216V324z", "#cfe9f6") + yol("M230 324V280H268L302 324z", "#cfe9f6") + cizgi(223, 330, 223, 414, "#a8691c", 3) + yol("M64 352Q160 344 210 344", c="#fff", k=7, op=.6) + dik(50, 386, 338, 14, "#c97a1f", 0, "none", 0) + el(378, 358, 9, renk="#ffe9a0") + dik(236, 350, 26, 7, "#8a5a1c", 3, k=1.5)
    s += "".join(el(a, 418, 40, renk="#3b4654", k=4) + el(a, 418, 22, renk="#d3a070") + el(a, 418, 6, renk=K) for a in (122, 316)) + ok(96, 208, 352, 208, "#d32f2f", 12, uc=38)
    L.append(s)
    L = [a + isaret(t, 56, 60, b=34, renk=c) for a, t, c in zip(L, ("yildiz", "ucgen", "kare", "daire"), (SARI, YESIL, MAVI, TURUNCU))]
    return paneller(L, w, h)
R["P05"] = p05()
# ---- P06: r sarı = 2 x r mavi, mavi = gri
def p06():
    W, H, y = 1650, 620, 540; s = duvar(W, H, "#e3ebf0") + dik(0, 500, W, 120, "#fbfcfd", c="none", k=0) + cizgi(0, 500, W, 500) + dik(0, 588, W, 32, "#cbd4da", c="none", k=0) + cizgi(0, 588, W, 588, "#8b98a4", 2)
    for x, r, c, t in ((275, 236, GS, 1), (825, 118, DN, 2), (1375, 118, AYR, 3)): s += golge(x + r * .1, y, r * .95, .2) + hamur(x, y - r, r, *c, t, iz=True)
    return W, H, s
R["P06"] = p06()
# ---- P11
def p11():
    W, H, y = 1700, 760, 640; d, u = grad("#2b3550", "#4a587a"); s = d + dik(0, 0, W, H, u, c="none", k=0); r = 47; Y = 330
    i = yid(); s += f'<radialGradient id="{i}"><stop offset="0" stop-color="#ffe88a" stop-opacity=".85"/><stop offset=".5" stop-color="#ffd76a" stop-opacity=".3"/><stop offset="1" stop-color="#ffd76a" stop-opacity="0"/></radialGradient>' + el(300, Y, 470, renk=f"url(#{i})", c="none", k=0)
    s += dik(0, y, W, H - y, "#9a6d45", c="none", k=0) + cizgi(0, y, W, y) + cizgi(0, y + 34, W, y + 34, "#000", 2, op=.2) + el(330, y + 40, 330, 40, "#ffe08a", "none", 0, .28)
    s += "".join(cizgi(300 + 76 * math.cos(a), Y + 76 * math.sin(a), 300 + 118 * math.cos(a), Y + 118 * math.sin(a), "#ffd34d", 7) for a in [i * math.pi / 6 for i in range(12) if i not in (3,)])
    b = Y + r * 1.95; s += golge(300, y + 26, 110) + dik(292, b + 10, 16, y - b - 40, "#8b98a4", 2) + yol(f"M206 {y+24}Q210 {y-54} 270 {y-60}H330Q390 {y-54} 394 {y+24}z", "#dfe5e8") + dik(276, b - 6, 48, 24, "#4a5560", 4) + ampul(300, b, r, True)
    X, Rr = 860, 188; s += golge(X, y + 26, 170) + dik(X - 9, Y + Rr - 6, 18, 80, "#8b98a4", 2) + yol(f"M{X-130} {y+24}Q{X-124} {y-54} {X-40} {y-60}H{X+40}Q{X+124} {y-54} {X+130} {y+24}z", "#dfe5e8")
    s += dunya(X, Y, Rr, 30, 14, bulut=False, hac=.1) + yarimgolge(X, Y, Rr, .5, "sol", .62, 16)
    x2 = 1370; s += golge(x2, y + 26, 90) + dik(x2 - 5, Y + 40, 10, y - Y - 90, "#e8d2a0", 2) + yol(f"M{x2-94} {y+24}Q{x2-90} {y-54} {x2-30} {y-60}H{x2+30}Q{x2+90} {y-54} {x2+94} {y+24}z", "#dfe5e8")
    d, u = kureg("#b9c0c6", "#8f979e", "#626a72"); s += d + el(x2, Y, r, renk=u, k=3.5)
    s += isaret("yildiz", 300, y - 16, b=26, renk=SARI) + isaret("ucgen", X, y - 12, b=26, renk=YESIL) + isaret("daire", x2, y - 16, b=24, renk=KIRMIZI)
    return W, H, s
R["P11"] = p11()
# ---- P17
def p17():
    W, H, y = 1720, 700, 590; s = duvar(W, H, "#e9eef2") + dik(0, y, W, 54, "#ffffff") + dik(0, y + 54, W, 60, "#d3dbe0", c="none", k=0) + dik(0, 0, W, 34, "#ffffff") + dik(0, 34, W, 12, "#c9d3d9", c="none", k=0)
    for i, (dolu, t, c) in enumerate(((1 / 3, "yildiz", SARI), (.93, "ucgen", YESIL), (.035, "daire", KIRMIZI))):
        x = 222 + 573 * i; d, u = grad("#cfd8de", "#7f8d99", "x", "#eef3f6"); top_ = y - 360
        s += golge(x, y + 3, 140) + yol(f"M{x-150} {top_+8}C{x-176} {top_-120} {x+176} {top_-120} {x+150} {top_+8}", c=K, k=9) + yol(f"M{x-150} {top_+8}C{x-176} {top_-120} {x+176} {top_-120} {x+150} {top_+8}", c="#aab4bc", k=4)
        d2, u2 = grad("#e3eaee", "#8d9aa5"); s += d2 + yol(f"M{x+138} {top_+20}L{x+228} {top_+44}L{x+226} {top_+66}L{x+134} {top_+64}z", u2, k=3.5)
        s += d + yol(f"M{x-152} {top_}H{x+152}L{x+112} {y-8}Q{x} {y+10} {x-112} {y-8}z", u, k=4) + "".join(yol(f"M{x-152+a} {top_+b}Q{x} {top_+b+22} {x+152-a} {top_+b}", c="#6b7782", k=3, op=.7) for a, b in ((12, 100), (34, 300)))
        s += el(x, top_, 152, 20, "#dfe6ea", K, 4) + el(x, top_ + 1, 141, 15, "#7cc3ee", "#ffffff", 2)
        s += yol(f"M{x-122} {top_+44}L{x-94} {y-40}", c="#fff", k=9, op=.7) + isaret(t, x, top_ + 200, b=46, renk=c)
        s += bardak(x + 262, y, 128, 200, dolu, "#6cbcf0")
    return W, H, s
R["P17"] = p17()
# ---- P26
def p26():
    W, H = 1760, 600; q = random.Random(8); s = dik(0, 0, W, H, "#e6c9c4", c="none", k=0) + "".join(el(a, b, 5, renk="#f5e4e0", c="none", k=0) for b in range(20, 600, 46) for a in range(20 + (b // 46 % 2) * 23, W, 46))
    y = 224
    def kurabiye(x, r, c):
        return el(x + 4, y + 8, r * 1.09, renk="#000", c="none", k=0, op=.16) + yol(leke(x, y, r * 1.1, r * 1.1, 3, 9, .012), "#d9a05c") + yol(leke(x, y, r * .95, r * .95, 5, 9, .015), c[1], c[2], 2.5) + yol(f"M{x-r*.66} {y-r*.3}Q{x-r*.5} {y-r*.62} {x-r*.16} {y-r*.7}", c="#fff", k=max(4, r * .1), op=.75)
    for i, (rs, t, c) in enumerate((((50, 72, 28), "yildiz", SARI), ((72, 50, 28), "ucgen", YESIL), ((72, 28, 50), "daire", KIRMIZI), ((50, 50, 50), "kare", MAVI))):
        x = 222 + 439 * i; s += el(x + 8, y + 14, 206, renk="#000", c="none", k=0, op=.15) + el(x, y, 206, renk="#ffffff", k=4) + el(x, y, 172, renk="#f6f8f9", c="#c6d0d7", k=2.5)
        top_ = 2 * sum(rs) * 1.1; bos = (342 - top_) / 2 if top_ < 330 else 4; bos = min(bos, 10); a = x - (top_ + 2 * bos) / 2
        for r, ck in zip(rs, (GS, DN, AYR)): s += kurabiye(a + r * 1.1, r, ck); a += 2.2 * r + bos
        s += dik(x - 62 + 5, 462 + 7, 124, 112, "#000", 6, "none", 0, .15) + dik(x - 62, 462, 124, 112, "#fffdf6", 6) + isaret(t, x, 520, b=34, renk=c)
    return W, H, s
R["P26"] = p26()
# ---- P29 pirinç düzenek
def pirinc(yon="y"): return grad("#f3d98c", "#a8792a", yon, "#d9ad4e")
def p29():
    W, H, y = 1600, 860, 760; s = duvar(W, H, "#e9e2d6") + dik(0, 0, W, H, "#5b4a3f", c="none", k=0, op=.06) + dik(0, 700, W, 160, "#7d5a3e", c="none", k=0) + cizgi(0, 700, W, 700)
    cx = 800; d, u = pirinc("x"); d2, u2 = pirinc("y"); s += d + d2 + golge(cx, 812, 420, .25)
    s += yol(f"M{cx-380} 722H{cx+380}L{cx+410} 806H{cx-410}z", "#8a5230", k=4) + el(cx, 722, 380, 40, "#a8693f", K, 4) + cizgi(cx - 392, 772, cx + 392, 772, "#5f351d", 3) + el(cx, 716, 150, 20, u, K, 3)
    # dişli + krank
    s += "".join(g(dik(-8, -8, 16, 16, "#c79a3c", 2, k=2), cx + 118 * math.cos(a), 700 + 16 * math.sin(a)) for a in [i * math.pi / 12 for i in range(24)]) + el(cx, 698, 116, 15, u, K, 3)
    s += dik(cx + 396, 746, 92, 16, u2, 3) + el(cx + 400, 754, 12, 22, u) + dik(cx + 476, 748, 16, 74, u, 4) + dik(cx + 466, 806, 66, 22, "#3b2a20", 9)
    # direk
    s += dik(cx - 15, 316, 30, 384, u, 4, k=3.5) + el(cx, 690, 40, 12, u)
    # uzun çubuk (sağ, alçak): mavi küre
    s += dik(cx, 566, 560, 17, u2, 6) + dik(cx + 536, 430, 15, 150, u, 4) + dik(cx - 34, 548, 68, 54, u, 8, k=3.5) + el(cx, 575, 9, renk="#6b4a17") + cizgi(cx - 34, 560, cx + 34, 560, "#8a6420", 2) + cizgi(cx - 34, 590, cx + 34, 590, "#8a6420", 2)
    s += dunya(cx + 544, 374, 78, 20, 15, bulut=False).replace("", "") if False else hamur(cx + 544, 374, 78, *DN, 4)
    # kısa çubuk (sol, yüksek): gri küre
    s += dik(cx - 330, 440, 330, 17, u2, 6) + dik(cx - 328, 372, 13, 80, u, 4) + dik(cx - 34, 422, 68, 54, u, 8, k=3.5) + el(cx, 449, 9, renk="#6b4a17") + cizgi(cx - 34, 434, cx + 34, 434, "#8a6420", 2) + cizgi(cx - 34, 464, cx + 34, 464, "#8a6420", 2)
    s += hamur(cx - 321, 340, 36, *AYR, 5, 3.5)
    i = yid(); s += f'<radialGradient id="{i}"><stop offset=".35" stop-color="#ffe88a" stop-opacity=".9"/><stop offset="1" stop-color="#ffe88a" stop-opacity="0"/></radialGradient>' + el(cx, 190, 250, renk=f"url(#{i})", c="none", k=0) + dik(cx - 40, 300, 80, 34, u, 5) + dik(cx - 28, 290, 56, 14, u, 3)
    dl, ul = kureg("#fffdf0", "#ffe98c", "#f5b93a"); s += dl + el(cx, 190, 116, renk=ul, c="#b97d1a", k=4) + yol(f"M{cx-80} 150Q{cx-60} 104 {cx-14} 94", c="#fff", k=10)
    return W, H, s
R["P29"] = p29()
# ---- P31 tavan süsü
def kitaplik(w, h, t):
    q = random.Random(t); s = dik(0, 0, w, h, "#b48a62", c="none", k=0)
    for j in range(5):
        yy = 40 + j * 150; s += dik(0, yy, w, 126, "#8a6242", c="none", k=0); x = 4
        while x < w:
            b, hh = q.randint(18, 36), q.randint(74, 112); s += dik(x, yy + 126 - hh, b, hh, q.choice(["#a9564a", "#4f7fa8", "#6f9a68", "#c79a4a", "#8a6a9a", "#c9b99a"]), 2, "none", 0); x += b + 4
    return bulanik(s, 7) + dik(-5, -5, w + 10, h + 10, "#f3f0ea", c="none", k=0, op=.62)
def p31():
    w, h = 800, 600; L = []; ip = lambda x, y1, y2: cizgi(x, y1, x, y2, "#4a5560", 3)
    kol = lambda x1, x2, y: dik(min(x1, x2) - 10, y - 7, abs(x2 - x1) + 20, 14, "#c79a3c", 7) + el(x1, y, 11, renk="#8f6a1f")
    rs, rm, ra = 92, 52, 24
    for i, sari_orta in enumerate((False, True)):
        s = kitaplik(w, h, 3) + dik(0, 0, w, 26, "#ffffff", k=3) + el(400, 26, 30, 9, "#aab4bc")
        cx, Y = 400, 400; ox = 660 if not sari_orta else 655
        def dunya_ay(x, yk, ust):
            """mavi küre + kısa kolla bağlı gri küre + küçük ok"""
            return yay_ok(x, Y, 112, 38, 205, 335, "#d32f2f", 7, 24) + hamur(x, Y, rm, *DN, 2) + yol(f"M{x-rm+4} {Y+10}L{x-104} {Y+10}", c=K, k=12) + yol(f"M{x-rm+4} {Y+10}L{x-104} {Y+10}", c="#c79a3c", k=6) + hamur(x - 118, Y + 10, ra, *AYR, 5, 3.5) + yay_ok(x, Y, 112, 38, 28, 146, "#d32f2f", 7, 24)
        rx, ry = abs(ox - cx), 118; big = (rx, ry)
        s += yay_ok(cx, Y, rx, ry, 206, 338 if sari_orta else 318, "#d32f2f", 10, 34)
        s += ip(cx, 26, 150) + kol(cx, ox, 150)
        if sari_orta: s += ip(cx, 150, Y - rs) + hamur(cx, Y, rs, *GS, 1) + ip(ox, 157, Y - rm) + dunya_ay(ox, 0, 0)
        else: s += ip(cx, 150, Y - rm) + dunya_ay(cx, 0, 0) + ip(ox, 157, Y - rs) + hamur(ox, Y, rs, *GS, 1)
        s += yay_ok(cx, Y, rx, ry, 52, 172, "#d32f2f", 10, 34)
        L.append(s + isaret(("yildiz", "ucgen")[i], 70, 92, b=40, renk=(SARI, YESIL)[i]))
    return paneller(L, w, h)
R["P31"] = p31()
# ---- P33 kum tepsisi
def p33():
    W, H = 1500, 860; q = random.Random(6); s = dik(0, 0, W, H, "#7f9aa6", c="none", k=0) + dik(38, 44, W - 60, H - 60, "#000", 14, "none", 0, .22)
    s += dik(24, 22, W - 48, H - 44, "#b9824f", 14, k=4) + "".join(yol(f"M{a} {b}q60-7 120 0t120 2", c="#96693c", k=2) for a, b in ((90, 40), (480, 46), (900, 38), (1160, 48), (200, 826), (640, 832), (1050, 824))) + cizgi(24, 22, 70, 66, K, 3) + cizgi(W - 24, 22, W - 70, 66, K, 3) + cizgi(24, H - 22, 70, H - 66, K, 3) + cizgi(W - 24, H - 22, W - 70, H - 66, K, 3)
    s += dik(70, 66, W - 140, H - 132, "#f0dcae", 4, k=3.5) + dik(72, 68, W - 144, 16, "#000", 0, "none", 0, .13) + dik(72, 68, 14, H - 136, "#000", 0, "none", 0, .1) + "".join(el(q.randint(80, W - 80), q.randint(80, H - 80), round(q.uniform(1.2, 2.4), 1), renk=q.choice(["#cbb07a", "#fff5d8", "#b99c63"]), c="none", k=0) for _ in range(900))
    def oluk(x, y, rx, ry, k): return el(x + 2, y + 3, rx, ry, "none", "#fff3cf", k * 1.7) + el(x, y, rx, ry, "none", "#c9a969", k) + el(x - 1.5, y - 2, rx, ry, "none", "#9d7f45", k * .35)
    cx, cy, r = 700, 430, 300; a = math.radians(-32); mx, my = cx + r * math.cos(a), cy + r * math.sin(a); s += oluk(cx, cy, r, r, 24) + oluk(mx, my, 104, 104, 13)
    tas = lambda x, y, r, c, t: el(x + r * .1, y + r * .16, r * 1.02, renk="#000", c="none", k=0, op=.22) + (lambda d, u: d + yol(leke(x, y, r, r, t, 14, .035), u, K, 3.5))(*kureg(*c)) + yol(f"M{x-r*.64} {y-r*.36}Q{x-r*.5} {y-r*.62} {x-r*.2} {y-r*.7}", c="#fff", k=max(3, r * .08), op=.6)
    s += tas(cx, cy, 124, ("#fbeeb0", "#e8c65a", "#b48c2c"), 2) + "".join(el(cx + b, cy + c, e, e * .7, "#c9a23f", "none", 0, .6) for b, c, e in ((-40, 30, 9), (30, 50, 7), (50, -20, 10), (-10, -50, 6), (10, 8, 5), (-70, -10, 6)))
    b2 = math.radians(38); s += tas(mx, my, 56, DN, 4) + tas(mx + 104 * math.cos(b2), my + 104 * math.sin(b2), 21, ("#eceef0", "#a9b1b7", "#737c84"), 7)
    return W, H, s
R["P33"] = p33()
# ---- P35 kutu
def p35():
    W, H = 1700, 800; s = duvar(W, H, "#f1e9dc") + dik(0, 690, W, 110, "#c99a6b", c="none", k=0) + cizgi(0, 690, W, 690) + golge(850, 744, 820)
    L, T, RR, Bt = 110, 60, 1590, 740; iL, iT, iR, iB = 190, 118, 1510, 690
    s += dik(L, T, RR - L, Bt - T, "#c49a63", 4, k=4) + cokgen([(L, T), (RR, T), (iR, iT), (iL, iT)], "#1a2850") + cokgen([(L, T), (iL, iT), (iL, iB), (L, Bt)], "#22336a") + cokgen([(RR, T), (iR, iT), (iR, iB), (RR, Bt)], "#1d2c5c") + cokgen([(L, Bt), (iL, iB), (iR, iB), (RR, Bt)], "#2b3f7c") + dik(iL, iT, iR - iL, iB - iT, "#16224a")
    q = random.Random(5); s += "".join(el(q.randint(iL + 12, iR - 12), q.randint(iT + 12, iB - 12), round(q.uniform(2, 4.5), 1), renk="#ffffff", c="none", k=0, op=.9) for _ in range(70)) + yol(f"M{L} {T}H{RR}V{Bt}H{L}z", c="#e0bd8a", k=9) + yol(f"M{L-5} {T-5}H{RR+5}V{Bt+5}H{L-5}z", c=K, k=3)
    cx, Y, a1, a2 = 830, 420, 285, 520
    for a, b in ((a1, 112), (a2, 214)): s += el(cx, Y, a, b, "none", "#ffffff", 5, .95, 'stroke-dasharray="20 14"')
    ip = lambda x, y: cizgi(x, 92, x, y, "#f3ead6", 3) + el(x, 92, 5, renk="#f3ead6", c="none", k=0)
    s += ip(cx, Y - 42) + hamur(cx, Y, 44, *GS, 1, 3) + ip(cx - a1, Y - 76) + dunya(cx - a1, Y, 78, -80, 15, bulut=False) + ip(cx + a2, Y - 118) + hamur(cx + a2, Y, 122, *AYR, 3)
    return W, H, s
R["P35"] = p35()
# ---- P38 park (çocuk 1 m = 250 px)
def cocuk(x, y, h=250):
    """Ayakta, önden, düz vektör çocuk; tam boyu h."""
    ten, sac = "#f0c39c", "#5a3a24"; s = yol("M-26-104L-24-14H-6L-1-84H1L6-14H24L26-104z", "#3f6fae", K, 2.6) + yol("M-25-14H-5V-4Q-6 0-12 0H-30Q-36-2-25-14zM25-14H5V-4Q6 0 12 0H30Q36-2 25-14z", "#d64545", K, 2.6)
    s += yol("M-30-164Q-46-152-46-122L-47-98", c=K, k=17) + yol("M30-164Q46-152 46-122L47-98", c=K, k=17) + yol("M-30-164Q-46-152-46-122L-47-98", c=ten, k=12) + yol("M30-164Q46-152 46-122L47-98", c=ten, k=12) + yol("M-29-165Q-44-154-45-134M29-165Q44-154 45-134", c=K, k=22) + yol("M-29-165Q-44-154-45-134M29-165Q44-154 45-134", c="#f2b632", k=17)
    s += dik(-8, -186, 16, 20, ten, 3, k=2.6) + yol("M-32-172Q-18-180-9-178Q0-168 9-178Q18-180 32-172L29-98Q0-92-29-98z", "#f2b632", K, 2.6) + yol("M-31-138H31M-30-124H30", c="#fff", k=6)
    s += el(-31, -212, 6, 8, ten, K, 2.4) + el(31, -212, 6, 8, ten, K, 2.4) + yol("M-30-216C-32-190-16-180 0-180S32-190 30-216C30-240 16-248 0-248S-30-240-30-216z", ten, K, 2.6)
    s += yol("M-32-212C-36-240-20-250 2-250S36-238 32-212Q28-224 22-230Q4-222-14-230Q-26-226-32-212z", sac, K, 2.4) + el(-11, -209, 3, 4, K, "none", 0) + el(11, -209, 3, 4, K, "none", 0) + yol("M-9-194Q0-187 9-194", c="#9c4a3a", k=2.6) + yol("M-2-203q2 2 4 0", c="#c98f68", k=2) + el(-19, -199, 4.5, 3, "#eea58c", "none", 0, .8) + el(19, -199, 4.5, 3, "#eea58c", "none", 0, .8)
    return golge(x, y + 2, 50) + g(s, x, y, h / 250)
def p38():
    W, H, y = 1720, 760, 660; s = gok(W, H, 560, yer="#9ccc74") + bulut(880, 74, .7) + bulut(1480, 120, 1) + yol("M0 560Q240 510 520 548T1060 536T1720 540V560z", "#86b96a", "none", 0) + agac(1660, 580, 250) + agac(1330, 572, 170) + agac(1500, 568, 130)
    s += yol(f"M0 {y+40}Q860 {y+10} 1720 {y+44}V{y+84}Q860 {y+50} 0 {y+80}z", "#e5d3a8", "#b9a273", 2.5)
    bet = lambda x, r, c, t: golge(x + r * .1, y + 2, r * .8, .22) + (lambda d, u: d + el(x, y - r, r, renk=u, k=4))(*kureg(*c)) + kirp(x, y - r, r, "".join(el(round(x + m * math.cos(a)), round(y - r + m * math.sin(a)), round(q_.uniform(1.5, 3.6), 1), renk="#000", c="none", k=0, op=.13) for q_ in [random.Random(t)] for a, m in [(q_.uniform(0, 6.28), r * math.sqrt(q_.random())) for _ in range(int(r * .5))])) + yol(f"M{x-r*.68} {y-r*1.36}A{r*.78} {r*.78} 0 0 1 {x-r*.28} {y-r*1.72}", c="#fff", k=max(4, r * .05), op=.55)
    s += bet(290, 250, GS, 1) + bet(850, 250, DN, 2) + cocuk(1240, y, 250) + bet(1450, 62.5, AYR, 3)
    r = random.Random(3); s += "".join(yol(f"M{a} {b}q-3-12-8-16M{a} {b}q1-14 0-20M{a} {b}q4-10 9-14", c="#6fa550", k=3) for a, b in [(r.randint(20, 1700), r.randint(600, 640)) for _ in range(22)] if a > 1110 and not 1180 < a < 1530)
    return W, H, s
R["P38"] = p38()
# ---- P40 malzeme kutusu (üstten)
def p40():
    W, H = 1760, 840; q = random.Random(4); s = dik(0, 0, W, H, "#7fb0a4", c="none", k=0) + "".join(cizgi(0, 60 * i, W, 60 * i, "#74a398", 5) for i in range(1, 14)) + dik(26, 26, W - 52, H - 52, "none", 14, "#e9f2ef", 5)
    sh = lambda x, y, r: el(x + r * .08, y + r * .12, r, renk="#000", c="none", k=0, op=.2)
    # açık kutu (boşaltılmış)
    s += dik(76, 86, 420, 300, "#000", 4, "none", 0, .18) + cokgen([(60, 130), (100, 70), (440, 70), (480, 130)], "#d9b27a") + cokgen([(60, 310), (100, 372), (440, 372), (480, 310)], "#d9b27a") + dik(60, 130, 420, 180, "#a87c48") + dik(78, 146, 384, 150, "#8a6337", c="#6b4a26", k=2) + dik(78, 146, 384, 26, "#6b4a26", c="none", k=0, op=.6) + cizgi(270, 172, 270, 296, "#6b4a26", 3)
    # deniz topu r=160
    x, y, r = 700, 232, 164; d, u = kureg("#fff3a0", "#ffd42a", "#d99d10"); s += sh(x, y, r) + d + el(x, y, r, renk=u, k=4) + kirp(x, y, r, "".join(yol(f"M{x-22} {y-40}Q{x-22+r*.62*math.cos(a)-r*.3*math.sin(a)} {y-40+r*.62*math.sin(a)+r*.3*math.cos(a)} {x+r*1.05*math.cos(a+.25)} {y+r*1.05*math.sin(a+.25)}", c="#b9820c", k=4) for a in [i * math.pi / 3 + .2 for i in range(6)])) + el(x - 22, y - 40, 18, renk="#fff6c4", c="#b9820c", k=3) + yol(f"M{x-118} {y-52}Q{x-96} {y-106} {x-46} {y-126}", c="#fff", k=11, op=.85)
    # basketbol r=116
    x, y, r = 1050, 214, 118; d, u = kureg("#f7a45c", "#e07a2a", "#a34d12"); s += sh(x, y, r) + d + el(x, y, r, renk=u, k=4) + kirp(x, y, r, yol(f"M{x-r} {y+20}Q{x} {y-34} {x+r} {y+6}M{x-26} {y-r}Q{x+24} {y} {x-6} {y+r}M{x-96} {y-80}Q{x-6} {y-30} {x-74} {y+96}M{x+70} {y-100}Q{x+20} {y+10} {x+92} {y+82}", c="#3a2414", k=5)) + yol(f"M{x-84} {y-40}Q{x-70} {y-74} {x-36} {y-90}", c="#fff", k=8, op=.55)
    # masa tenisi topu r=28, boncuk r=7
    x, y = 1290, 150; s += sh(x, y, 28) + hamur(x, y, 28, *DN, 2, 3) + sh(1292, 276, 7) + el(1292, 276, 7, renk="#9aa3ab", k=2.5) + el(1290, 274, 2, renk="#fff", c="none", k=0)
    # delikli taban
    s += dik(1402, 92, 290, 240, "#000", 8, "none", 0, .18) + dik(1390, 76, 290, 240, "#cf9a63", 8, k=3.5) + "".join(yol(f"M{1404+a} {b}q50-7 110 0t110 2", c="#a8713f", k=2) for a, b in ((0, 108), (20, 144), (6, 182), (26, 236), (0, 276), (22, 300))) + el(1535, 196, 17, renk="#4a3018", k=3.5)
    # teller, çubuk, bant
    tel = lambda d_: yol(d_, "none", "#000", 9, .18, 'transform="translate(6,10)"') + yol(d_, c=K, k=10) + yol(d_, c="#c3ccd3", k=5)
    s += tel("M90 520Q420 500 900 516") + tel("M90 640Q200 632 330 640")
    s += g(dik(6, 14, 640, 24, "#000", 12, "none", 0, .18) + dik(0, 0, 640, 24, "#ecd09c", 12) + cizgi(18, 7, 620, 7, "#fff", 4, op=.6) + yol("M80 16q80-6 170 0M340 16q70-5 190 0", c="#b9935a", k=2), 440, 712, 1, -5)
    x, y = 1370, 590; s += sh(x, y, 116) + yol(f"M{x+60} {y+96}Q{x+190} {y+124} {x+262} {y+76}l-6 30l14 14Q{x+170} {y+176} {x-6} {y+114}z", "#f1e2b3", K, 3) + el(x, y, 116, renk="#f1e2b3", k=4) + "".join(el(x, y, a, renk="none", c="#cdb87c", k=2) for a in (104, 94, 84)) + el(x, y, 74, renk="#c79a63", k=3) + el(x, y, 62, renk="#7fb0a4", k=3)
    return W, H, s
R["P40"] = p40()
# ---- P42
def p42():
    w, h, y = 560, 600, 486; L = []
    for a in (-56, 0, 56):   # etiketin görünen yüzdeki yeri; küre onunla birlikte döner
        s = dik(0, 0, w, h, "#ece6f2", c="none", k=0) + dik(0, y, w, h - y, "#b98a5a", c="none", k=0) + cizgi(0, y, w, y) + cizgi(0, y + 30, w, y + 30, "#000", 2, op=.15)
        i = yid(); s += f'<radialGradient id="{i}"><stop offset="0" stop-color="#ffe88a" stop-opacity=".8"/><stop offset="1" stop-color="#ffe88a" stop-opacity="0"/></radialGradient>' + el(74, 256, 230, renk=f"url(#{i})", c="none", k=0)
        s += lamba(74, y + 44, 274, 44) + okulkuresi(338, y + 50, 150, 20 - a, 0, etiket=20, boy=1.5)
        L.append(s)
    return paneller(L, w, h)
R["P42"] = p42()
bas(__file__, R)
