"""FB.6.4.3 Aynalar, ikinci grup: P04 P09 P21 P53"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
R = {}; _n = [0]
def kirp(ic, sekil): _n[0] += 1; i = f"q{_n[0]}"; return f'<clipPath id="{i}">{sekil}</clipPath><g clip-path="url(#{i})">{ic}</g>'
# ---- önden görülen taşıtlar (taban y=0)
def on_motor(x, y, b=1): return g(golge(0, 2, 60) + dik(-13, -62, 26, 62, "#2b323a", 12, k=4) + yol("M-8-100V-34M8-100V-34", c="#aab4bc", k=6) + yol("M-34-96Q-30-60-16-54H16Q30-60 34-96L20-128H-20z", "#f2c53d", k=4) + el(0, -104, 15, renk="#fff7c0", k=4) + yol("M-66-146Q-40-136-20-128H20Q40-136 66-146", c=K, k=12) + yol("M-66-146Q-40-136-20-128H20Q40-136 66-146", c="#59636e", k=5) + yol("M-46-150Q-52-206-30-216H30Q52-206 46-150L26-130H-26z", "#c9504b", k=4) + kn("M-38-200L-58-150M38-200L58-150", "#c9504b", 14, 3) + yol("M-30-60L-48-96M30-60L48-96", c="#39455e", k=16) + el(0, -246, 30, 33, "#f4f6f8", K, 4) + yol("M-24-254Q0-262 24-254L20-234Q0-226-20-234z", "#39455e", k=3) + "".join(cizgi(t * 52, -148, t * 74, -172, K, 4) + el(t * 78, -178, 11, 8, "#59636e", K, 3) for t in (-1, 1)), x, y, b)
def on_kamyon(x, y, b=1): return g(golge(0, 2, 130) + "".join(dik(t * 88 - 20, -40, 40, 40, "#2b323a", 7, k=4) for t in (-1, 1)) + dik(-124, -300, 248, 250, "#dfe6eb", 6, k=5) + dik(-110, -232, 220, 196, "#2f6fd0", 16, k=5) + yol("M-92-214H92L98-136H-98z", "#cfeafa", k=4) + yol("M-60-206L-80-150M-34-206L-54-150", c="#fff", k=6, op=.8) + "".join(cizgi(-52, z, 52, z, "#1f4f9a", 6) for z in (-116, -100, -84)) + "".join(el(t * 82, -96, 17, renk="#fff7c0", k=4) + dik(t * 130 - 11, -208, 22, 56, "#2b323a", 6, k=3.5) for t in (-1, 1)) + dik(-116, -62, 232, 24, "#59636e", 6, k=4), x, y, b)
def on_minibus(x, y, b=1): return g(golge(0, 2, 90) + "".join(dik(t * 62 - 15, -30, 30, 30, "#2b323a", 6, k=4) for t in (-1, 1)) + yol("M-84-24V-104L-66-190Q-62-204-44-204H44Q62-204 66-190L84-104V-24z", "#ffffff", k=5) + yol("M-54-188H54L68-112H-68z", "#bfe0f2", k=4) + "".join(el(t * 62, -72, 15, 12, "#fff7c0", K, 3.5) for t in (-1, 1)) + dik(-34, -80, 68, 18, "#59636e", 5, k=3) + dik(-88, -40, 176, 16, "#8b98a4", 6, k=3.5), x, y, b)
def on_araba(x, y, b=1, renk="#d9302a"): return g(golge(0, 2, 84) + "".join(dik(t * 60 - 13, -24, 26, 24, "#2b323a", 5, k=4) for t in (-1, 1)) + yol("M-80-18V-66Q-78-82-60-86L-46-126Q-42-136-30-136H30Q42-136 46-126L60-86Q78-82 80-66V-18z", renk, k=5) + yol("M-36-126H36L48-88H-48z", "#cfeafa", k=4) + "".join(el(t * 60, -60, 13, 10, "#fff7c0", K, 3.5) for t in (-1, 1)) + dik(-34, -64, 68, 14, "#2b323a", 5, k=3) + dik(-84, -34, 168, 14, "#8b98a4", 5, k=3), x, y, b)
def on_bisiklet(x, y, b=1, c="#3fa65a"): return g(golge(0, 2, 34) + dik(-6, -66, 12, 66, "#2b323a", 6, k=3) + yol("M-20-60L-14-104M20-46L14-104", c="#39455e", k=15) + yol("M-22-108Q-30-168-14-172H14Q30-168 22-108z", c, k=4) + kn("M-20-160L-34-122M20-160L34-122", c, 10, 3) + yol("M-44-120H44", c=K, k=8) + el(0, -192, 19, 21, TEN, K, 3.5) + yol("M-21-194Q-20-218 0-218T21-194z", "#e08a3c", k=3.5) + el(-7, -188, 2.6, renk=K, c="none", k=0) + el(7, -188, 2.6, renk=K, c="none", k=0), x, y, b)
def yaya(x, y, c, b=.3, kiz=False): return g(kisi(c, kiz=kiz, b=b), x, y)
def tugla(x0, y0, w, h, renk="#d6a77c", c="#b98a60"): return dik(x0, y0, w, h, renk, c="none", k=0) + "".join(cizgi(x0, y0 + 34 * j, x0 + w, y0 + 34 * j, c, 3) + "".join(cizgi(x0 + t + 38 * (j % 2), y0 + 34 * j, x0 + t + 38 * (j % 2), y0 + 34 * j + 34, c, 3) for t in range(20, int(w), 76)) for j in range(int(h // 34) + 1))
def p04(tumsek):
    w, h = 880, 860; s = gok(w, h, 400, "#8cc8ee", "#e2f2fb", "#9aa1a8") + bulut(150, 70, .6)
    s += "".join(agac(x, 196, 170, "#5b9a4b") for x in (90, 760)) + kirp(tugla(0, 170, w, 350), dik(0, 170, w, 350)) + dik(-10, 150, w + 20, 26, "#c0563f", 3, k=4) + cizgi(0, 520, w, 520, K, 4)
    s += dik(0, 520, w, 340, "#8d949b", c="none", k=0) + dik(0, 520, w, 22, "#c9ced2", 0, k=3) + cizgi(0, 660, w, 660, "#f3f5f6", 9, "56 40")
    for t in (0, 1):   # sürücünün iki yanındaki yüksek duvarlar
        X = lambda x: x if not t else w - x
        s += cokgen([(X(-10), 60), (X(150), 128), (X(150), 700), (X(-10), 870)], "#c4946a", k=5) + "".join(cizgi(X(0), 64 + i * 90, X(150), 130 + i * 62, "#a87a52", 3) for i in range(1, 9)) + cokgen([(X(-10), 34), (X(168), 112), (X(168), 136), (X(-10), 66)], "#c0563f", k=4)
    s += dik(430, 320, 20, 250, "#8b98a4", 2, k=5) + el(440, 570, 46, 13, "#6b7680", K, 4)
    cx, cy, r = 440, 296, 206
    if tumsek:
        d, u = grad("#8cc8ee", "#e2f2fb"); m = d + dik(230, 80, 420, 190, u, c="none", k=0) + yol("M220 268Q330 232 440 250T660 268V300H220z", "#7fae6c", "none", 0) + yol("M220 520H660V268H220z", "#8d949b", "none", 0)
        m += yol("M220 210Q340 214 410 256L410 272Q320 330 220 420z", "#d6a77c", K, 4) + yol("M660 210Q540 214 470 256L470 272Q560 330 660 420z", "#c4946a", K, 4) + "".join(yol(p, c="#b98a60", k=2.5) for p in ("M220 280Q330 266 410 262M220 340Q330 296 410 267", "M660 280Q550 266 470 262M660 340Q550 296 470 267"))
        m += yol("M440 274Q438 370 420 510", c="#fff", k=7, ek='stroke-dasharray="26 18"') + on_araba(482, 356, .5) + on_bisiklet(398, 372, .5, "#3f86d0") + yaya(338, 404, "#e0a030", .19) + yaya(372, 412, "#8b6fb0", .19, True)
    else:
        m = tugla(230, 80, 420, 270, "#d6a77c") + dik(230, 80, 420, 46, "#8cc8ee", c="none", k=0) + dik(230, 122, 420, 30, "#c0563f", 0, k=4) + dik(230, 350, 420, 20, "#c9ced2", 0, k=4) + dik(230, 370, 420, 150, "#8d949b", c="none", k=0) + cizgi(230, 446, 650, 446, "#f3f5f6", 9, "56 40")
    s += el(cx + 6, cy + 10, r + 22, renk="#000", c="none", k=0, op=.2) + el(cx, cy, r + 20, renk="#f07a1f", k=5) + kirp(m, el(cx, cy, r)) + el(cx, cy, r, renk="none", k=5)
    return s + yol(f"M{cx-r*.82:.0f} {cy-r*.34:.0f}Q{cx-r*.66:.0f} {cy-r*.72:.0f} {cx-r*.3:.0f} {cy-r*.86:.0f}", c="#fff", k=11, op=.8)
R["P04"] = paneller([p04(0), p04(1)], 880, 860)
def azi(x, y, b=1, curuk=False, don=0):  # azı dişi, kök çizgisi y=0
    s = yol("M-60 10C-74-40-72-96-54-116C-40-130-24-116-10-108C4-118 26-130 44-120C70-108 74-40 60 10z", "#fffdf4", "#8b8f8a", 4.5) + yol("M-40-104Q-22-84-8-94Q10-82 38-104", c="#c9c4b2", k=4) + yol("M-56-20Q-62-60-52-92", c="#fff", k=8)
    if curuk: s += yol(leke(14, -58, 10, 8, 3, 9, .2), "#3a2a1e", "#6b4a34", 2)
    return g(s, x, y, b, don)
def p09():
    W, H = 1700, 1100; s = dik(0, 0, W, H, "#f0c9a8", c="none", k=0)
    s += yol("M60 560C160 250 430 120 640 150Q800 176 850 170Q900 176 1060 150C1270 120 1540 250 1640 560C1500 900 1180 1040 850 1040S200 900 60 560z", "#d9827c", "#a8524e", 6)
    ag = "M190 560C300 340 520 262 660 276Q800 292 850 288Q900 292 1040 276C1180 262 1400 340 1510 560C1390 800 1120 900 850 900S310 800 190 560z"; ic = dik(0, 0, W, H, "#5b1f26", c="none", k=0)
    ic += yol("M430 760C450 560 640 500 850 500S1250 560 1270 760V900H430z", "#e58a8a", "#b0585c", 5) + yol("M850 520Q844 640 850 760", c="#c96a6e", k=6)
    ic += yol("M170 600C260 760 520 850 850 850S1440 760 1530 600V1000H170z", "#ea9a98", "#b0585c", 5)
    # alt dişler: ortada kesiciler, yanlarda büyüyen azılar
    ic += azi(1378, 706, .98, don=-15) + azi(322, 706, .98, don=15) + azi(446, 772, .92, don=12) + azi(1254, 772, .92, don=-12) + azi(560, 812, .8, don=7) + azi(1140, 812, .8, don=-7)
    ic += "".join(yol(f"M{x-38} {y+12}C{x-44} {y-40} {x-36} {y-88} {x-28} {y-94}Q{x} {y-104} {x+28} {y-94}C{x+36} {y-88} {x+44} {y-40} {x+38} {y+12}z", "#fffdf4", "#8b8f8a", 4.5) for x, y in ((640, 834), (724, 846), (808, 852), (892, 852), (976, 846), (1060, 834)))
    ic += yol("M180 640C300 790 520 846 850 850S1400 790 1520 640V1000H180z", "#ea9a98", "none", 0) + yol("M250 716Q520 846 850 852T1450 716", c="#b0585c", k=5)
    s += kirp(ic, yol(ag)) + yol(ag, "none", "#a8524e", 6) + yol("M420 942Q850 1016 1280 942", c="#f0aaa4", k=16, op=.8) + yol("M420 214Q560 172 700 196", c="#f0aaa4", k=14, op=.8)
    # diş aynası: sağdaki en arka dişin hemen arkasında
    cx, cy, r = 1290, 452, 158; s += kn(f"M{cx+110} {cy-116}L1560 150L1720 20", "#c4ccd3", 20, 4)
    s += el(cx, cy, r + 14, renk="#aab4bc", k=6) + kirp(dik(cx - r, cy - r, 2 * r, 2 * r, "#8a4a50", c="none", k=0) + dik(cx - r, cy + 98, 2 * r, 90, "#ea9a98", c="none", k=0) + azi(cx, cy + 118, 1.72, True), el(cx, cy, r)) + el(cx, cy, r, renk="none", k=5) + yol(f"M{cx-128} {cy-40}Q{cx-104} {cy-104} {cx-46} {cy-130}", c="#fff", k=11, op=.85)
    # eldivenli el (sapı kalem gibi tutar)
    m, k2 = "#7fc4e0", "#3f86a5"; s += yol("M1700 40L1650 96Q1600 130 1572 112Q1556 98 1580 78L1640 20L1650-10H1710z", m, K, 6) + yol("M1700 250Q1620 262 1560 214Q1508 180 1496 172Q1486 150 1514 146Q1556 150 1600 172L1700 150z", m, K, 6) + yol("M1700 160Q1620 178 1580 140Q1552 120 1570 104Q1590 96 1620 116L1700 96z", m, K, 6) + yol("M1610 196Q1650 212 1700 206", c=k2, k=5)
    return W, H, s
R["P09"] = p09()
def yol_manz(x0, y0, w, h, ufuk):  # ayna içi manzara: gök ve çayır
    d, u = grad("#8cc8ee", "#e6f4fb"); return d + dik(x0, y0, w, h, u, c="none", k=0) + dik(x0, ufuk, w, h, "#8cbf6a", c="none", k=0)
def dis_ayna(cx, cy, w, h, ic):  # sürücü kapısı aynası gövdesi
    s = yol(f"M{cx-w/2-30} {cy-h/2+40}Q{cx-w/2-26} {cy-h/2-34} {cx-w/2+60} {cy-h/2-36}H{cx+w/2-30}Q{cx+w/2+36} {cy-h/2-30} {cx+w/2+34} {cy-h/2+40}V{cy+h/2-20}Q{cx+w/2+30} {cy+h/2+36} {cx+w/2-40} {cy+h/2+36}H{cx-w/2+50}Q{cx-w/2-30} {cy+h/2+32} {cx-w/2-30} {cy+h/2-30}z", "#d9483a", K, 6)
    ck = f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="44"/>'
    return s + kirp(ic, ck) + dik(cx - w / 2, cy - h / 2, w, h, "none", 44, k=7) + yol(f"M{cx-w/2+26} {cy-h/2+90}Q{cx-w/2+30} {cy-h/2+28} {cx-w/2+96} {cy-h/2+24}", c="#fff", k=9, op=.8)
def p21(tumsek):
    w, h = 900, 860; s = gok(w, h, 330, "#8cc8ee", "#e2f2fb", "#9aa1a8") + yol("M0 330V280Q200 236 430 286T900 270V330z", "#8cbf6a", "#5b8a42", 3)
    s += dik(0, 330, w, 80, "#8cbf6a", c="none", k=0) + cokgen([(0, 410), (900, 410), (900, 860), (0, 860)], "#8d949b", "none", 0) + cizgi(0, 430, 900, 430, "#f3f5f6", 8)
    s += yol("M640 0L900 0V860H0V730Q300 660 560 640L700 610z", "#2b323a", K, 6) + yol("M0 742Q320 676 580 656L900 640V860H0z", "#d9483a", K, 6) + yol("M0 800Q320 740 900 716", c="#a8301f", k=6) + dik(660, 756, 170, 38, "#2b323a", 14, k=5) + kn("M400 560L450 700", "#59636e", 44, 5)
    cx, cy, W_, H_ = 400, 330, 620, 400; x0, y0 = cx - W_ / 2, cy - H_ / 2
    if not tumsek:   # yalnız büyük motosiklet
        m = yol_manz(x0, y0, W_, H_, cy - 60) + yol(f"M{x0} {y0+H_}V{cy-60}H{x0+W_}V{y0+H_}z", "#8d949b", "none", 0) + cizgi(x0, cy - 60, x0 + W_, cy - 60, K, 3) + on_motor(cx, y0 + H_ - 4, 1.3)
    else:
        uf = cy - 50; m = yol_manz(x0, y0, W_, H_, uf) + yol(f"M{cx+60} {uf}H{cx+118}L{x0+W_+120} {y0+H_}H{x0+90}z", "#8d949b", K, 3) + yol(f"M{cx+92} {uf}L{cx+120} {y0+H_}", c="#fff", k=8, ek='stroke-dasharray="34 24"') + cizgi(x0, uf, x0 + W_, uf, "#5b8a42", 3)
        m += "".join(agac(x, y, hh, "#4f8f3f") for x, y, hh in ((cx + 18, uf + 8, 70), (cx - 40, uf + 34, 110), (cx - 130, uf + 84, 170), (cx - 250, uf + 150, 250))) + on_motor(cx + 192, uf + 192, .52) + on_minibus(cx + 32, uf + 176, .62)
    return s + dis_ayna(cx, cy, W_, H_, m)
R["P21"] = paneller([p21(0), p21(1)], 900, 860)
def p53():
    W, H = 1840, 1180; d, u = grad("#7cc3ee", "#e2f2fb"); s = d + dik(0, 0, W, H, u, c="none", k=0) + yol("M0 560V500Q300 440 700 500T1300 480T1840 500V560z", "#8cbf6a", "#5b8a42", 3) + dik(0, 555, W, 500, "#8cbf6a", c="none", k=0) + yol("M930 555H1030L1700 900H300z", "#8d949b", K, 4) + yol("M980 560V900", c="#fff", k=10, ek='stroke-dasharray="40 30"') + bulut(1350, 200, 1)
    # ön direk, tavan, kapı
    s += yol("M0 0H1840V96Q1100 150 520 128L380 760L300 770L430 120Q200 110 0 90z", "#59636e", K, 6) + yol("M1840 60Q1760 90 1740 110L1800 760H1840z", "#59636e", K, 6) + yol("M0 800Q180 770 330 772L300 1180H0z", "#4a5560", K, 6)
    s += yol("M300 800Q700 700 1100 730T1840 780V1180H280z", "#2b323a", K, 6) + yol("M340 830Q720 744 1100 768T1840 818", c="#4a5560", k=7) + dik(1010, 830, 230, 150, "#15181c", 12, "#59636e", 5) + "".join(dik(x, 846, 130, 50, "#1f252b", 10, "#59636e", 4) for x in (1300, 1640)) + yol("M430 860Q620 740 810 860z", "#1b2026", "#59636e", 5) + "".join(el(x, 850, 40, renk="#101316", c="#8b98a4", k=4) for x in (560, 680))
    s += el(620, 1060, 236, 226, "none", K, 50) + el(620, 1060, 236, 226, "none", "#3a434d", 40) + kn("M392 1050H848M620 1060V1180", "#3a434d", 40, 5) + el(620, 1060, 74, 66, "#4a5560", K, 5) + yol("M416 980Q470 860 580 840", c="#7d8790", k=8)
    # dikiz aynası
    x, y, w, h = 830, 150, 600, 250; s += kn("M1130 116V160", "#2b323a", 30, 5) + dik(x - 20, y - 20, w + 40, h + 40, "#2b323a", 44, k=6)
    m = yol_manz(x, y, w, h, y + 120) + yol(f"M{x+240} {y+120}H{x+360}L{x+w+60} {y+h}H{x-60}z", "#8d949b", "none", 0) + on_kamyon(x + 300, y + h - 8, .76); s += kirp(m, f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30"/>') + dik(x, y, w, h, "none", 30, k=5) + yol(f"M{x+26} {y+80}Q{x+28} {y+26} {x+84} {y+22}", c="#fff", k=9, op=.8)
    # yan ayna (sürücü camının dışında)
    cx, cy, w, h = 208, 520, 330, 300; x0, y0 = cx - w / 2, cy - h / 2; uf = cy - 40
    m = yol_manz(x0, y0, w, h, uf) + yol(f"M{cx+44} {uf}H{cx+84}L{x0+w+110} {y0+h}H{x0+20}z", "#8d949b", K, 2.5) + yol(f"M{cx+66} {uf}L{cx+62} {y0+h}", c="#fff", k=6, ek='stroke-dasharray="24 18"') + "".join(agac(a, b_, hh, "#4f8f3f") for a, b_, hh in ((cx + 20, uf + 6, 50), (cx - 30, uf + 30, 84), (cx - 110, uf + 70, 130)))
    m += on_kamyon(cx + 112, uf + 128, .32) + on_bisiklet(cx + 6, uf + 146, .5, "#e0a030"); s += kn("M352 660L380 750", "#59636e", 34, 5) + dis_ayna(cx, cy, w, h, m)
    return W, H, s
R["P53"] = p53()
bas(__file__, R)
