import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import *
R = {}
def saat_cami(x, y, w, ic=""): return tabak(x, y, w, "#ffffff", ic, .2)
# P12 — demir + kükürt
def _talas(n=46, t=2):
    r = random.Random(t); s = ""
    for ux in (-57, 57):
        for i in range(n):
            a = r.uniform(.05, math.pi - .05); b = r.uniform(10, 34); x0 = ux + math.cos(a) * 20 + r.uniform(-6, 6); y0 = r.uniform(-16, 4)
            s += cizgi(round(x0, 1), round(y0, 1), round(x0 + math.cos(a) * b * .8, 1), round(y0 + math.sin(a) * b, 1), r.choice(["#58636d", "#7b8791", "#454f58"]), 4)
    return s
def _karisim(x, y, w, h, t=4):
    r = random.Random(t); s = yigin(x, y, w, h, "#f2df7c", "#cdb544", 60, t, renk2="#f8ecab", kon="#8c7a2c")
    for _ in range(26):
        u = r.uniform(-.75, .75); s += el(round(x + w / 2 * u, 1), round(y - h * (1 - abs(u) ** 1.2) * r.uniform(.05, .8), 1), r.uniform(2.5, 4.5), renk="#6b7782", c="none", k=0)
    return s
def _p12(i):
    W, H = 600, 640; s = masa(W, H, 560, "#e3e7ea", "#eaf0f4")
    if i == 1:
        s = masa(W, H, 560, "#e3e7ea", "#e2ebe6") + bek(330, 608, 210, ah=110)
        ic = '<g>' + yol("M-34-128Q0-140 34-128V-37A37 37 0 0 1-37-37z", "#8a5a2c", "none", 0) + yol("M-36-100Q0-112 36-100V-37A37 37 0 0 1-36-37z", "#e8481c", "none", 0) + el(0, -46, 30, 34, "#ff9a2e", "none", 0, .9) + el(0, -40, 17, 20, "#ffe27a", "none", 0, .9) + "".join(el(a, b, 4, renk=c, c="none", k=0) for a, b, c in ((-20, -118, "#f2df7c"), (-4, -124, "#5b6670"), (14, -114, "#f2df7c"), (24, -122, "#5b6670"), (-26, -104, "#5b6670"), (4, -108, "#f2df7c"))) + '</g>'
        s += "".join(el(330, 262, a, a, "#ff8a3a", "none", 0, .1) for a in (70, 95, 120)) + tup(330, 292, 80, 330, 0, ic=ic, don=-32)
        # ahşap maşa + destek
        s += dik(474, 60, 14, 530, "#aab4bc", 3) + dik(410, 590, 150, 20, "#4a5560", 5)
        return s + g(dik(-62, -13, 220, 14, "#c9975f", 4) + dik(-62, 5, 220, 14, "#b98650", 4) + dik(20, -20, 12, 46, "#7b8791", 4), 0, 0) .replace("translate(0,0)", "translate(228,132)") .replace('rotate(0)', 'rotate(0)') + dik(382, 118, 100, 12, "#8b98a4", 3) + dik(466, 108, 30, 34, "#4a5560", 4)
    s += dik(70, 40, 14, 540, "#aab4bc", 3) + dik(30, 584, 160, 20, "#4a5560", 5) + golge(110, 606, 90) + dik(70, 78, 260, 12, "#8b98a4", 3) + dik(60, 66, 34, 36, "#4a5560", 4)
    if i == 0: s += saat_cami(350, 500, 430, _karisim(350, 512, 230, 48)) + miknatis(350, 330, 1.25, _talas())
    else:
        t = yol("M262 506C250 470 280 452 300 440C322 418 356 428 380 432C414 436 420 460 440 476C452 496 440 510 420 514C370 526 300 524 262 506z", "#3b3f44", "#17191c", 4) + yol("M284 486L306 456L338 468L326 500M338 468L378 446L410 470L396 502M378 446L372 434", c="#6b7178", k=3) + "".join(el(a, b, 4, 3, "#17191c", "none", 0) for a, b in ((300, 496), (352, 486), (370, 500), (420, 494), (346, 448)))
        s += saat_cami(350, 500, 430, t) + miknatis(350, 330, 1.25)
    return s + dik(330, 60, 40, 46, "#6b7782", 6)
R["P12"] = paneller([_p12(i) for i in range(3)], 600, 640)
# P15 — magnezyum
def _p15(i):
    W, H = 600, 640; s = dik(0, 0, W, H, "#46566a" if i == 1 else "#5d6f84", c="none", k=0) + dik(0, 470, W, 170, "#33404d", c="none", k=0) + cizgi(0, 470, W, 470, K, 3)
    ic = ""
    if i == 2: ic = yigin(330, 552, 170, 44, "#ffffff", "#cfd8de", 50, 3)
    if i == 1: s += '<radialGradient id="mg"><stop offset="0" stop-color="#ffffff"/><stop offset=".3" stop-color="#ffffff" stop-opacity=".85"/><stop offset="1" stop-color="#e8f2ff" stop-opacity="0"/></radialGradient>'
    if i == 1: s += yol("M400 170C370 130 430 100 396 50S420-6 400-20M440 180C420 140 474 120 448 70", c="#eef3f7", k=16, op=.5)
    s += dik(66, 60, 16, 530, "#aab4bc", 3) + dik(24, 588, 170, 20, "#222b34", 5)
    s += tabak(330, 535, 440, "#fbfcfd", ic, .2)
    def m(d): return d
    # maşa (destekle tutulan)
    s += yol("M96 246C150 214 210 226 262 250L286 262L282 272L254 264C206 246 150 240 100 262z", "#c3ccd3") + yol("M96 288C150 318 210 304 262 284L286 270L282 262L254 268C206 288 150 294 100 272z", "#aab4bc") + el(112, 267, 15, renk="#8b98a4") + dik(56, 246, 44, 42, "#4a5560", 5)
    d, u = grad("#aeb9c2", "#8f9ca7", "y", "#f7fafc")
    if i == 0: s += d + yol("M268 256C340 244 400 276 470 262S540 254 556 258V282C520 280 500 284 470 288S340 270 268 278z", u, k=3) + yol("M300 262C350 256 400 284 460 274", c="#fff", k=4)
    if i == 1:
        s += d + yol("M268 256C320 250 350 258 380 262V284C350 280 320 276 268 278z", u, k=3)
        cx, cy = 410, 266; r = random.Random(3); s += el(cx, cy, 240, 230, "url(#mg)", "none", 0)
        s += cokgen([(round(cx + (q := (r.uniform(120, 190) if j % 2 else 48)) * math.cos(j * math.pi / 16), 1), round(cy + q * math.sin(j * math.pi / 16), 1)) for j in range(32)], "#ffffff", "#fff7c9", 3) + el(cx, cy, 52, renk="#ffffff", c="none", k=0)
    return s
R["P15"] = paneller([_p15(i) for i in range(3)], 600, 640)
# P21 — açık kapta tepkime, tartı
def _p21(son):
    W, H = 800, 720; s = masa(W, H, 600, "#c99a6b", "#f1ede4"); y = 680
    s += golge(400, y + 2, 330) + yol(f"M70 {y}L96 {y-94}H704L730 {y}z", "#eef1f4") + dik(90, y - 118, 620, 26, "#c6cfd6", 8) + dik(310, y - 74, 180, 52, "#26323d", 6) + el(560, y - 48, 13, renk="#8b98a4") + el(610, y - 48, 13, renk="#8b98a4")
    t = y - 119; ic = ""
    if son: ic = kabar(-130, -84, 130, -16, 34, 4, (5, 11)) + kopuk(-108, 108, -88, 26, 56, 2, (9, 17)) + kopuk(-70, 70, -114, 44, 44, 5, (8, 16)) + kopuk(-28, 28, -160, 130, 34, 7, (6, 13))
    s += erlen(290, t, 320, 380, .36, SU if not son else "#dcecf2", ic, 92)
    if son: s += kabarcik(240, 60, 340, 172, 16, 5, (6, 14), "#7fa9c0")
    # kâğıt bardak
    if not son: s += yigin(570, t - 144, 118, 30, "#ffffff", "#c3ccd3", 26, 2)
    s += yol(f"M500 {t-150}L522 {t-4}Q570 {t+6} 618 {t-4}L640 {t-150}z", "#f2e4c8") + yol(f"M504 {t-118}Q570 {t-104} 635 {t-118}L630 {t-84}Q570 {t-70} 510 {t-84}z", "#7fb58a", K, 2)
    if son: s += el(570, t - 150, 70, 13, "#d9c8a4") + el(570, t - 147, 56, 8, "#b9a67c", "none", 0)
    else: s += yol(f"M500 {t-150}Q570 {t-124} 640 {t-150}", c=K, k=4)
    return s
R["P21"] = paneller([_p21(0), _p21(1)], 800, 720)
# P28 — klor + sodyum / tuz
def _p28a():
    W, H = 820, 660; s = masa(W, H, 520, "#4a5560", "#dfe7ec"); d, u = grad("#e6ea8a", "#c9d65a", "r", "#d8e06e")
    s += golge(240, 566, 120) + dik(150, 524, 180, 40, "#8a5a36", 12) + d + yol("M200 80V210C70 240 50 390 120 480C170 560 310 560 360 480C430 390 410 240 280 210V80z", u, k=5, op=.95)
    s += yol("M110 350C150 310 200 380 250 340S340 330 380 360M130 440C190 400 240 460 330 420M212 250C240 220 260 270 276 230", c="#f2f5b4", k=9, op=.7) + yol("M100 330C108 290 130 262 164 244", c="#fff", k=11, op=.7) + dik(192, 76, 96, 14, "#eaf3f8", 6) + tipa(240, 92, 86, 70)
    # sodyum + bıçak
    s += tabak(610, 520, 370, "#fbfcfd", "", .22)
    d1, u1 = grad("#eef3f6", "#93a0aa"); s += d1 + yol("M500 504C492 462 512 436 560 432H626V516C580 528 520 526 500 504z", u1, k=3.5) + yol("M626 432L640 440V508L626 516z", "#ffffff", k=3) + yol("M516 470C530 450 560 446 600 446", c="#fff", k=7)
    s += yol("M668 446C690 438 716 446 722 470C726 500 700 516 672 514z", u1, k=3.5) + yol("M668 446L660 452V508L672 514z", "#ffffff", k=2.5)
    s += g(yol("M-9 0L-7-210H9L9-8z", "#dfe6eb") + yol("M-4-14L-2-196", c="#fff", k=4) + dik(-17, -330, 36, 124, "#5a3d2b", 10) + el(1, -300, 5, renk="#c9d2d9", k=2) + el(1, -240, 5, renk="#c9d2d9", k=2), 650, 514, 1, 6)
    return s
def _p28b():
    W, H = 820, 660; r = random.Random(5); s = masa(W, H, 330, "#d9a878", "#f4efe4")
    # salata kâsesi
    s += golge(590, 420, 190); s += el(590, 270, 190, 44, "#eaf3f8")
    for _ in range(34):
        a = r.uniform(-150, 150); b = -r.uniform(0, 70) * (1 - (a / 190) ** 2); s += g(yol("M0 26C-34 18-38-12-20-24C-10-38 12-36 20-24C38-14 32 16 0 26zM0 22C-2 4 0-10 2-26", r.choice(["#7dbb55", "#5fa653", "#9ccc6a", "#6bae4d"]), "#35683a", 2), round(590 + a), round(268 + b), 1, r.randint(-80, 80))
    for a, b in ((500, 232), (590, 206), (672, 238)): s += el(a, b, 26, 23, "#e0483c", "#8f1f24", 3) + el(a - 8, b - 8, 7, 5, "#fff", "none", 0, .6)
    for a, b in ((548, 250), (630, 256)): s += el(a, b, 27, 15, "#d6ecb4", "#5b8f45", 3) + el(a, b, 17, 8, "#eff8dc", "none", 0)
    s += yol("M400 270C404 370 470 430 590 430S776 370 780 270C760 330 420 330 400 270z", "#4f8fb8", k=4) + yol("M426 334C450 380 500 404 560 410", c="#fff", k=7, op=.5)
    # tuzluk
    s += golge(190, 452, 90) + yol("M124 200L108 432Q110 450 130 450H250Q270 450 272 432L256 200z", "#fdfefe", k=4) + yol("M124 200C124 130 256 130 256 200z", "#b9c4cc", k=4) + "".join(el(a, b, 5, 4, "#2f3b4a", "none", 0) for a, b in ((160, 176), (190, 164), (220, 176), (174, 186), (206, 186))) + yol("M136 230L126 410", c="#dfe7ec", k=9) + yol("M140 320Q190 334 244 320", c="#4f8fb8", k=9)
    # koyu tabakta iri tuz
    s += tabak(380, 545, 480, "#38495a", "", .22).replace("#eef2f5", "#2c3a48") + yigin(380, 560, 270, 76, "#ffffff", "#9fb0bc", 90, 7, True)
    s += "".join(g(dik(-7, -7, 14, 14, "#fff", 1, "#9fb0bc", 2), a, b, 1, c) for a, b, c in ((226, 552, 20), (250, 570, 50), (520, 556, 35), (545, 542, 10), (500, 574, 60)))
    return s
R["P28"] = paneller([_p28a(), _p28b()], 820, 660)
# P30 — suyun elektrolizi
def _p30(son):
    W, H = 780, 800; s = masa(W, H, 740, "#c99a6b", "#e9eef2"); XL, XR = 270, 510; yt, yb = 90, 470
    # kap
    s += golge(390, 612, 290, .1) + dik(110, 600, 560, 20, "#8b98a4", 4) + dik(130, 620, 20, 150, "#8b98a4", 3) + dik(630, 620, 20, 150, "#8b98a4", 3)
    s += f'<path d="M120 330V580Q120 600 140 600H640Q660 600 660 580V330z" {CAM}/>' + dik(124, 370, 532, 226, "#b7dcf0", 14, "none", 0, .85) + el(390, 370, 266, 13, "#cbe7f5", "#fff", 2)
    for X, ge in ((XL, 2 / 3), (XR, 1 / 3)):
        r = 46; hh = yb - yt; yg = yt + hh * ge * .98 if son else yt
        s += f'<path d="M{X-r} {yb}V{yt+r}A{r} {r} 0 0 1 {X+r} {yt+r}V{yb}z" fill="#a9d5ee"/>'
        if son: s += f'<path d="M{X-r} {yg:.0f}V{yt+r}A{r} {r} 0 0 1 {X+r} {yt+r}V{yg:.0f}z" fill="#f4f8fa"/>' + el(X, round(yg), r - 1, 7, "#d5ecf8", "#5f97b8", 2)
        # elektrot
        s += yol(f"M{X} 560V430", c=K, k=20) + yol(f"M{X} 560V430", c="#9aa6b0", k=14) + dik(X - 20, 558, 40, 42, "#4a5560", 4)
        if son: s += kabar(X - 32, int(yg) + 14, X + 32, 450, 30 if X == XL else 17, X, (4, 9))
        s += yol(f"M{X-r} {yb}V{yt+r}A{r} {r} 0 0 1 {X+r} {yt+r}V{yb}", c=K, k=5) + cizgi(X - r + 13, yt + 44, X - r + 13, yb - 20, "#fff", 6, op=.7) + dik(X - r - 6, yb - 4, 2 * r + 12, 10, "#eaf3f8", 4)
    s += yol("M106 322Q120 326 120 344V580Q120 600 140 600H640Q660 600 660 580V344Q660 326 674 322", c=K, k=5) + cizgi(140, 380, 140, 570, "#fff", 8, op=.6)
    s += yol(f"M{XL} 600C{XL} 700 250 722 310 722", c=K, k=12) + yol(f"M{XL} 600C{XL} 700 250 722 310 722", c="#3a4048", k=7) + yol(f"M{XR} 600C{XR} 700 540 722 480 722", c=K, k=12) + yol(f"M{XR} 600C{XR} 700 540 722 480 722", c="#d63a2f", k=7)
    s += golge(395, 762, 110) + pil(392, 760, 170, 76)
    return s + cizgi(322, 722, 340, 722, "#fff", 6) + cizgi(438, 722, 458, 722, "#fff", 6) + cizgi(448, 712, 448, 732, "#fff", 6)
R["P30"] = paneller([_p30(0), _p30(1)], 780, 800)
# P35 — bakır tozu
def _p35(son):
    W, H = 780, 700; s = masa(W, H, 620, "#8f9ba5", "#f1efe8"); y = 672
    s += sacayak(390, y, 460, 350) + bek(390, y + 4, 200, not son, 110)
    t = y - 366; r = random.Random(2); a, b, c = ("#c9632f", "#e88a52", "#a3481c") if not son else ("#26282b", "#3d4146", "#121315")
    s += yol(f"M150 {t-88}C160 {t-20} 240 {t} 390 {t}S620 {t-20} 630 {t-88}z", "#fbfcfd", k=4) + yol(f"M176 {t-56}C200 {t-26} 250 {t-14} 310 {t-10}", c="#d7dfe5", k=7) + el(390, t - 88, 240, 48, "#fbfcfd", k=4) + el(390, t - 80, 200, 33, a, K, 3)
    s += "".join(el(round(390 + 186 * q * math.cos(w), 1), round(t - 80 + 27 * q * math.sin(w), 1), r.uniform(2, 4.5), 2.4, r.choice([b, c, b if not son else a]), "none", 0) for q, w in ((math.sqrt(r.random()), r.uniform(0, 6.28)) for _ in range(190)))
    if not son: s += "".join(yol(f"M{x} {yy}l5-9l5 9l-5 9z", "#ffe2c4", "none", 0) for x, yy in ((280, t - 88), (350, t - 70), (430, t - 92), (490, t - 74), (390, t - 60)))
    return s + yol(f"M640 {t-60}l70-26q18-4 20 10t-14 18l-70 16z", "#fbfcfd", k=3.5) * 0
R["P35"] = paneller([_p35(0), _p35(1)], 780, 700)
# P38 — çelik yünü terazide
def _yun(son):
    r = random.Random(4); k = .82 if son else 1; s = el(0, -46 * k, 66 * k, 46 * k, "#2b2320" if son else "#9aa6b0", "none", 0, .9); C = ["#4a3a33", "#1b1614", "#6b4c3c", "#30271f"] if son else ["#5f6b76", "#c3ccd3", "#7b8791", "#e3e9ed"]
    for _ in range(95):
        a = r.uniform(0, 6.28); q = math.sqrt(r.random()); x, y = 62 * k * q * math.cos(a), -46 * k + 42 * k * q * math.sin(a); f = lambda m: r.uniform(-m, m) * k
        s += yol(f"M{x:.0f} {y:.0f}q{f(30):.0f} {f(24):.0f} {f(34):.0f} {f(16):.0f}t{f(26):.0f} {f(16):.0f}", c=r.choice(C), k=2.4)
    return s
def _agirlik(): return yol("M-30 0V-54Q-30-60-24-60H-12V-68A15 15 0 1 1 12-68V-60H24Q30-60 30-54V0z", "#d9b25a", k=3) + yol("M-20-10V-50", c="#fff3c4", k=6)
def _p38(son):
    W, H = 800, 640; s = masa(W, H, 560, "#5b7a86" if 1 else "", "#f3f0e9")
    return s + g(esitkol(0, 0, 420, 235, -9 if son else 0, _yun(son), _agirlik()), 400, 600, 1.12)
R["P38"] = paneller([_p38(0), _p38(1)], 800, 640)
# P40 — malzemeler
def _p40():
    W, H = 1800, 860; s = masa(W, H, 230, "#d3a673", "#dfe9e4") + "".join(yol(f"M0 {y}q450 {d} 900 0t900 0", c="#b98650", k=2.5, op=.6) for y, d in ((360, 14), (500, -18), (660, 16), (780, -10)))
    s += g(golge(0, 4, 230) + yol("M-230 0L-206-96H206L230 0z", "#eef1f4") + yol("M-206-96L-170-150H170L206-96z", "#c6cfd6") + dik(-80, -72, 160, 46, "#26323d", 6) + el(130, -48, 13, renk="#8b98a4") + el(-130, -48, 13, renk="#8b98a4"), 330, 575, 1.25)
    # kavanoz (ağzı aşağı kapatılacak, boş)
    s += golge(830, 612, 190) + f'<rect x="670" y="120" width="320" height="490" rx="46" {CAM}/>' + dik(670, 120, 320, 490, "none", 46, k=5) + el(830, 134, 140, 22, "#eef6fa", k=4) + el(830, 134, 118, 15, "#dcecf5", "#8fa3ae", 2) + yol("M700 220V540", c="#fff", k=12, op=.7) + yol("M724 200V300", c="#fff", k=7, op=.6) + yol("M700 580Q830 604 960 580", c="#9fb4c2", k=3)
    # tepside kısa mum
    s += tabak(1230, 560, 300, "#aab4bc", "", .24).replace("#eef2f5", "#c9d2d9") + mum(1230, 572, 84, 130, False).replace(golge(1230, 574, 84), "")
    s += kibrit_kutusu(1580, 560, 1.35) + g(dik(0, -6, 170, 12, "#e4c08a", 2, k=2) + el(-4, 0, 13, 10, "#b9302a"), 1440, 690, 1, 8)
    return W, H, s + gozluk(700, 740, 1.15)
R["P40"] = _p40()
# P42 — çivi tartıda
def _p42(pas):
    W, H = 800, 520; s = masa(W, H, 395, "#7f9a86", "#f3f1ec"); y = 478
    s += golge(400, y + 2, 340) + yol(f"M60 {y}L92 {y-130}H708L740 {y}z", "#e9edf0", k=4) + dik(300, y - 104, 200, 66, "#26323d", 8) + el(600, y - 70, 16, renk="#8b98a4") + el(200, y - 70, 16, renk="#8b98a4") + yol(f"M92 {y-130}Q96 {y-150} 120 {y-152}H680Q704 {y-150} 708 {y-130}z", "#c6cfd6", k=4) + yol(f"M120 {y-152}L170 {y-232}H630L680 {y-152}z", "#d9e0e5", k=4)
    s += el(400, y - 176, 220, 9, "#000", "none", 0, .15) + civi(618, y - 186, 440, -90, pas, 30, 5)
    if pas:
        r = random.Random(6); s += "".join(cokgen([(round(x + r.uniform(-9, 9)), round(yy + r.uniform(-4, 4))) for _ in range(4)], r.choice(["#c2682a", "#8f4417", "#e0924c"]), "#7a3a18", 1.5) for x, yy in ((r.uniform(220, 590), r.uniform(y - 172, y - 158)) for _ in range(34)))
    return s
R["P42"] = paneller([_p42(0), _p42(1)], 800, 520)
bas(__file__, R)
