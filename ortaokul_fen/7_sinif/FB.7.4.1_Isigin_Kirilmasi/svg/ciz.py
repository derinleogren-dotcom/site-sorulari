import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svciz import *; from svciz import _id
R = {}
RENK = ["#e53935", "#fb8c00", "#fdd835", "#43a047", "#29b6f6", "#3949ab", "#8e24aa"]
def kirp(s, x, y, w, h): i = _id(); return f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{i})">{s}</g>'
def kirik(s, ys, h, buyut=1.3, kay=0):
    """Eğik cismi su yüzeyinde (ys, yerel eksi) kır: alt parça yatayda büyür ve kayar."""
    return kirp(s, -400, ys - 900, 800, 900) + kirp(f'<g transform="translate({kay},0) scale({buyut},1)">{s}</g>', -400, ys, 800, h)

# ---------------- P05 bardak + kalem
def cubuk(x1, y1, x2, y2, ic):
    a = math.degrees(math.atan2(y2 - y1, x2 - x1)); return g(ic(math.hypot(x2 - x1, y2 - y1)), x1, y1, 1, a)
def kalem(L):
    return dik(46, -14, L - 100, 28, "#f2b632", k=3) + dik(47, -5, L - 102, 10, "#ffd768", c="none", k=0) + yol("M46-14L10-4L0 0L10 4L46 14z", "#efd3a4") + yol("M14-5L0 0L14 5z", "#2b333b", K, 1) + dik(L - 56, -14, 22, 28, "#b9c2c9") + dik(L - 34, -13, 32, 26, "#e88a98", 5)
def p05(sulu):
    w, h = 800, 700; s = duvar(w, h, "#e8f1ea") + "".join(cizgi(x, 0, x, 560, "#d6e4d9", 2) for x in range(50, 800, 100)) + dik(0, 560, w, 140, "#ffffff", c="none", k=0) + cizgi(0, 560, w, 560)
    a, H = 150, 470; ys = -H * .667; k = cubuk(-.70 * a, -22, 1.18 * a, -H - 82, kalem)
    b = golge(0, 4, a * 1.1) + dik(-a, -H, 2 * a, H, "#dcecf5", 8, c="none", k=0, op=.35)
    if sulu: b += dik(-a + 6, ys, 2 * a - 12, -ys - 14, "#9fd6f2", 4, c="none", k=0, op=.75) + el(0, ys, a - 6, 9, "#bfe5f7", "#ffffff", 2.5)
    b += kirp(k, -400, ys - 900, 800, 900) + kirp(f'<g transform="translate(8,0) scale(1.24,1)">{k}</g>', -a + 6, ys, 2 * a - 12, 330) if sulu else k
    if sulu: b += dik(-a + 6, ys, 2 * a - 12, -ys - 14, "#9fd6f2", 4, c="none", k=0, op=.28) + yol(f"M{-a+6} {ys}A{a-6} 9 0 0 0 {a-6} {ys}", c="#4a90b8", k=3)
    b += yol(f"M{-a} {-H}V-10Q{-a} 0 {-a+12} 0H{a-12}Q{a} 0 {a} -10V{-H}", k=4) + yol(f"M{-a+6} -14H{a-6}", c="#8fa9b8", k=3) + el(0, -H, a, 14, "none", K, 3.5) + cizgi(-a + 20, -H + 34, -a + 20, -40, "#fff", 8, op=.7)
    return s + g(b, 380, 630)
R["P05"] = paneller([p05(0), p05(1)], 800, 700)

# ---------------- P37 ince belli çay bardağı
def cay(x, y, dolu, b=1.75):
    p = "M-34 0C-58-8-68-44-64-92C-60-140-42-160-42-206C-42-250-58-290-62-322H62C58-290 42-250 42-206C42-160 60-140 64-92C68-44 58-8 34 0z"; i = _id(); ys = -215
    kas = lambda L: el(20, 0, 27, 12, "#c3ccd3", K, 2.2) + el(20, 0, 19, 7, "#a9b4bc", "#8b98a4", 1.2) + dik(44, -3.6, L - 58, 7.2, "#d3dade", 3, k=2.2) + el(L - 6, 0, 16, 8, "#d3dade", K, 2.2)
    k = cubuk(-36, -20, 78, -400, kas)
    s = golge(0, 14, 138) + el(0, 6, 132, 24, "#ffffff", K, 2.4) + el(0, 2, 92, 14, "#f3e4e0", "#c9544a", 2.4) + "".join(el(114 * math.cos(t), 7 + 18 * math.sin(t), 6, 3.4, "#c9544a", "none", 0) for t in (j * math.pi / 8 for j in range(16)))
    s += f'<path d="{p}" fill="#e6f1f6" fill-opacity=".55"/><clipPath id="{i}"><path d="{p}"/></clipPath>'
    if dolu:
        dg, u = grad("#d9772a", "#a83f12", "x", "#c55a1b"); s += dg + f'<g clip-path="url(#{i})">' + dik(-80, ys, 160, 211, u, c="none", k=0, op=.86) + el(0, ys, 42, 5, "#e8954a", "#ffd9ad", 1.5) + '</g>'
        s += kirp(k, -200, ys - 400, 400, 400) + f'<g clip-path="url(#{i})">' + kirp(f'<g transform="translate(9,0) scale(1.2,1)">{k}</g>', -100, ys, 200, 220) + dik(-80, ys, 160, 211, "#c55a1b", c="none", k=0, op=.32) + '</g>' + yol(f"M-42 {ys}A42 5 0 0 0 42 {ys}", c="#ffd9ad", k=2.4)
    else: s += k
    s += yol(p, k=2.8) + el(0, -322, 62, 7, "none", K, 2.2) + yol("M-50-100C-48-140-32-160-32-200", c="#fff", k=5, op=.75) + yol("M-52-60q0 26 10 42", c="#fff", k=5, op=.75) + yol("M-40-9H40", c="#8fa9b8", k=2)
    if dolu: s += "".join(yol(f"M{a} -338q-10-14 0-28t0-28", c="#b8c6d0", k=4, op=.6) for a in (-34, -8))
    return g(s, x, y, b)
def p37():
    W, H = 1600, 860; dg, u = grad("#cfe8f2", "#e6f3e2"); q = random.Random(3)
    s = dg + dik(0, 0, W, H, u, c="none", k=0) + "".join(el(q.randint(0, W), q.randint(20, 470), q.randint(50, 110), q.randint(40, 80), q.choice(["#b9dba6", "#a5cf95", "#c9e4bb"]), "none", 0, .6) for _ in range(26))
    s += dik(0, 560, W, 300, "#a9683c", c="none", k=0) + "".join(cizgi(0, y, W, y, "#7f4a27", 3, op=.6) for y in (640, 740)) + "".join(yol(f"M{a} {b}q80-8 160 0t170-2", c="#8a5330", k=2.5, op=.6) for a, b in ((60, 600), (620, 610), (1180, 598), (300, 690), (900, 700), (1300, 680), (30, 800), (700, 810), (1100, 790))) + cizgi(0, 560, W, 560)
    return W, H, s + cay(400, 780, True) + cay(1200, 780, False)
R["P37"] = p37()

# ---------------- P09, P39 prizma ve ışık (gerçek yönlerle: prizma içinde yatay, tabana doğru sapma)
def prizma_isin(P, a, giris, cikisler, perde_x, renkli, beyaz=True):
    """P: tepe/sol/sağ köşe; giris: (x0,y0)->sol yüz noktası; cikisler: [(renk, çıkış noktası, perde noktası1, perde noktası2)]."""
def isik(x1, y1, x2, y2, c, k=9): return cizgi(x1, y1, x2, y2, c, k * 2.4, op=.22) + cizgi(x1, y1, x2, y2, c, k)
def bant(P, Q1, Q2, op=.9, c="#fff"): return cokgen([tuple(round(v, 1) for v in p) for p in (P, Q1, Q2)], c, "none", 0, op)
def p09(kirmizi):
    w, h = 860, 620; s = dik(0, 0, w, h, "#2b3642", c="none", k=0) + dik(0, 0, w, 500, "#34424f", c="none", k=0) + dik(560, 60, 230, 6, "#465564", c="none", k=0) + dik(0, 500, w, 120, "#171d23", c="none", k=0) + cizgi(0, 500, w, 500, "#0f1418", 3) + dik(0, 500, w, 8, "#fff", c="none", k=0, op=.12)
    # perde (hafif eğik bakış)
    px = lambda t: 705 + 70 * t; s += dik(728, 500 - 6, 24, 50, "#8b98a4", 2) + dik(690, 536, 100, 14, "#6b7782", 4) + cokgen([(705, 120), (775, 96), (775, 516), (705, 500)], "#fbfbf8" if True else "", K, 4)
    # prizma sehpası
    s += dik(330, 350, 180, 18, "#8b98a4", 4) + dik(408, 368, 24, 140, "#aab4bc", 3) + dik(360, 506, 120, 16, "#6b7782", 5)
    A, L, Rr = (420, 150), (305, 349), (535, 349); y0 = 250; gx = 420 - (y0 - 150) * 115 / 199; cx = 420 + (y0 - 150) * 115 / 199
    t = math.radians(19.5); bx = 150; by = y0 + (gx - bx) * math.tan(t)
    # ışık kutusu
    s += dik(70, by + 60, 24, 500 - by - 40, "#8b98a4", 3) + dik(40, 512, 90, 16, "#6b7782", 5)
    kutu = dik(-140, -38, 132, 76, "#7b8a98", 7, k=4) + dik(-8, -12, 10, 24, "#2b333b", 2) + "".join(cizgi(-120 + i * 16, -24, -120 + i * 16, -6, "#4a5560", 5) for i in range(5)) + el(-32, 20, 6, renk="#e53935", k=2) + dik(-126, 8, 60, 16, "#5b6874", 3, k=2)
    c0 = "#ffffff" if not kirmizi else "#ff4336"
    s += isik(bx, by, gx, y0, c0, 8)
    n = 7; aci = [15.5 + i * 1.75 for i in range(8)]; yc = lambda j: y0 - 6 + 12 * j / 7
    X = lambda y: 420 + (y - 150) * 115 / 199
    hedef = lambda j, x: (x, yc(j) + (x - X(yc(j))) * math.tan(math.radians(aci[j])))
    if not kirmizi:
        ic = "".join(cokgen([(round(gx, 1), round(y0 + (-3 + 6 * i / 7), 1)), (round(X(yc(i)), 1), round(yc(i), 1)), (round(X(yc(i + 1)), 1), round(yc(i + 1), 1)), (round(gx, 1), round(y0 - 3 + 6 * (i + 1) / 7, 1))], RENK[i], "none", 0, .9) for i in range(7))
        s += "".join(cokgen([tuple(round(v, 1) for v in p) for p in ((X(yc(i)), yc(i)), hedef(i, 740), hedef(i + 1, 740), (X(yc(i + 1)), yc(i + 1)))], RENK[i], "none", 0, .85) for i in range(7))
        s += "".join(cokgen([(722, round(hedef(i, 740)[1], 1)), (760, round(hedef(i, 740)[1] - 3, 1)), (760, round(hedef(i + 1, 740)[1] - 3, 1)), (722, round(hedef(i + 1, 740)[1], 1))], RENK[i], RENK[i], 1) for i in range(7))
    else:
        m = hedef(0, 740); m2 = hedef(1, 740); ym = (m[1] + m2[1]) / 2; ye = (yc(0) + yc(1)) / 2
        ic = cizgi(gx, y0, X(ye), ye, "#ff4336", 8); s += isik(X(ye), ye, 738, ym, "#ff4336", 8) + el(741, ym, 17, 14, "#ff4336", "#b71c1c", 2)
    s += cokgen([A, L, Rr], "#cfe9f5", K, 4, .38) + ic + cokgen([A, L, Rr], "none", "#e6f4fa", 4) + yol("M408 190L344 300", c="#fff", k=7, op=.55)
    s += g(kutu, bx, by, 1, -19.5)
    if kirmizi: s += g(dik(6, -46, 12, 92, "#e53935", 3, "#7f1d1d", 3, .85) + yol("M-8-46H18M-8 46H18", c="#d3dade", k=6), bx, by, 1, -19.5)
    return s
R["P09"] = paneller([p09(0), p09(1)], 860, 620)

def p39():
    W, H = 1700, 920; q = random.Random(4)
    s = dik(0, 0, W, H, "#3a4350", c="none", k=0) + dik(0, 780, W, 140, "#2a313b", c="none", k=0) + cizgi(0, 780, W, 780, "#1b2027", 4)
    # pencere perdesi (koyu), yarıktan ışık
    s += dik(0, 0, 262, 800, "#1f3350", c="none", k=0) + "".join(yol(f"M{x} 40C{x+12} 260 {x-12} 520 {x+6} 806", c=c, k=k, op=.8) for x, c, k in ((24, "#16253b", 14), (62, "#2e4a70", 12), (104, "#16253b", 16), (150, "#2e4a70", 12), (192, "#16253b", 15), (236, "#2e4a70", 11))) + yol("M262 40C274 260 250 520 266 806", c="#0f1826", k=4) + yol("M0 806" + "q22 16 44 0" * 6, "#1f3350", "#0f1826", 4) + dik(-10, 24, 300, 18, "#a9713f", 8) + el(292, 33, 16, renk="#a9713f") + "".join(el(x, 44, 8, 11, "none", "#d3a070", 4) for x in range(20, 262, 40))
    y0 = 235; s += dik(120, y0 - 34, 10, 68, "#fff7d0", 3, "#fff", 2) + el(125, y0, 40, 62, "#fff3b0", "none", 0, .25)
    # sıra ve kıskaçlı destek
    s += golge(560, 838, 330, .3) + dik(330, 640, 480, 26, "#b9804e", 4, k=4) + dik(350, 666, 440, 60, "#9a6638", 2, k=4) + dik(362, 726, 24, 110, "#6b7782", 3) + dik(754, 726, 24, 110, "#6b7782", 3)
    s += dik(400, 622, 150, 18, "#59646e", 5) + dik(436, 290, 12, 334, "#aab4bc", 3) + dik(436, 330, 100, 12, "#8b98a4", 3) + dik(424, 320, 36, 32, "#59646e", 4)
    don = 17; r = 128; mx, my = 590, 262
    kose = [(mx + r * math.sin(math.radians(a + don)), my - r * math.cos(math.radians(a + don))) for a in (0, 240, 120)]; A, L, Rr = kose
    def kes(P, Q, y): t = (y - P[1]) / (Q[1] - P[1]); return P[0] + (Q[0] - P[0]) * t
    s += g(dik(-34, -14, 68, 34, "#6b7782", 6), 563, 322, 1, 17)
    gx = kes(A, L, y0); s += isik(130, y0, gx, y0, "#ffffff", 9)
    # prizma içinde ışın 17° aşağı; çıkış noktası sağ yüzde
    def cik(a):
        m = math.tan(math.radians(a)); lo, hi = 0, 1
        for _ in range(40):
            t = (lo + hi) / 2; x, y = A[0] + (Rr[0] - A[0]) * t, A[1] + (Rr[1] - A[1]) * t
            if y - (y0 + (x - gx) * m) < 0: lo = t
            else: hi = t
        return x, y
    C = [cik(15.2 + .55 * j) for j in range(8)]; aci = [29.5 + 1.25 * j for j in range(8)]; hed = lambda j, x: (x, C[j][1] + (x - C[j][0]) * math.tan(math.radians(aci[j])))
    # beyaz perde (ekran)
    s += golge(1290, 868, 190, .3) + dik(1130, 780, 16, 92, "#8b98a4", 3) + dik(1444, 700, 16, 150, "#8b98a4", 3) + cokgen([(1100, 120), (1480, 60), (1480, 760), (1100, 846)], "#fbfbf7", K, 5) + cokgen([(1100, 120), (1480, 60), (1480, 84), (1100, 146)], "#d3dade", K, 3)
    X = 1290; s += "".join(cokgen([tuple(round(v, 1) for v in p) for p in (C[i], hed(i, X), hed(i + 1, X), C[i + 1])], RENK[i], "none", 0, .72) for i in range(7))
    s += "".join(cokgen([(1240, round(hed(i, X)[1] + 6, 1)), (1345, round(hed(i, X)[1] - 9, 1)), (1345, round(hed(i + 1, X)[1] - 9, 1)), (1240, round(hed(i + 1, X)[1] + 6, 1))], RENK[i], RENK[i], 1) for i in range(7))
    P = [(round(a, 1), round(b, 1)) for a, b in kose]; s += cokgen(P, "#cfe9f5", K, 4, .4) + "".join(cokgen([(round(gx, 1), y0 - 4 + 8 * i / 7), tuple(round(v, 1) for v in C[i]), tuple(round(v, 1) for v in C[i + 1]), (round(gx, 1), y0 - 4 + 8 * (i + 1) / 7)], RENK[i], "none", 0, .75) for i in range(7)) + cokgen(P, "none", "#eaf6fb", 5)
    s += "".join(el(q.randint(270, 520), y0 + q.randint(-9, 9), 2, renk="#fff", c="none", k=0, op=.8) for _ in range(16))
    return W, H, s
R["P39"] = p39()

# ---------------- P18 kupadaki para (kesit)
def goz(x, y, a, b=1):
    """Yandan göz; a: bakış açısı (derece, aşağı +)."""
    s = yol("M46 0C30-34-10-46-48-36C-34-14-34 14-48 34C-10 42 28 32 46 0z", "#ffffff", K, 4) + yol("M40-10Q52 0 40 11C26 14 18 8 18 0S26-13 40-10z", "#6b4a2e", K, 3) + yol("M42-4q5 4 0 8-7 0-7-4t7-4z", "#111", "none", 0) + yol("M52-6C32-46-10-58-54-46", c=K, k=8) + yol("M50-14l16-10M40-28l13-15M24-40l9-17", c=K, k=5) + yol("M44 14C28 38-8 50-46 42", c=K, k=3) + yol("M34-70Q-6-98-62-78", c="#5a3a26", k=12)
    return g(s, x, y, b, a)
def p18(sulu):
    w, h = 800, 660; s = duvar(w, h, "#fbeedd") + dik(0, 560, w, 100, "#c08a57", c="none", k=0) + cizgi(0, 560, w, 560) + dik(0, 560, w, 12, "#fff", c="none", k=0, op=.3)
    L, T, W_, D = 366, 330, 260, 210; yb = T + D; k = 24   # iç sol kenar, ağız, iç genişlik, derinlik
    s += golge(L + W_ / 2, 602, 190) + f'<g transform="translate(0,34)">'
    kl = f"M{L+W_+k-4} {T+44}C{L+W_+112} {T+30} {L+W_+112} {T+176} {L+W_+k-4} {T+158}"; s += yol(kl, c=K, k=32) + yol(kl, c="#4f8f8b", k=24)
    s += dik(L, T, W_, D, "#f4f7f8", 0, c="none", k=0)
    para = el(L + 190, yb - 9, 37, 8, "#d9a520") + el(L + 190, yb - 13, 37, 8, "#f5cc4d") + el(L + 190, yb - 13, 25, 4.5, "none", "#b98a14", 2)
    if sulu: s += dik(L, T + 16, W_, D - 16, "#9fd6f2", 0, c="none", k=0, op=.8) + "".join(yol(f"M{a} {b}q18-7 36 0", c="#fff", k=4, op=.7) for a, b in ((L + 40, T + 60), (L + 130, T + 95), (L + 60, T + 140)))
    s += para
    if sulu: s += dik(L, T + 16, W_, D - 16, "#9fd6f2", 0, c="none", k=0, op=.25) + cizgi(L, T + 16, L + W_, T + 16, "#4a90b8", 5)
    s += yol(f"M{L-k} {T}V{yb+k-12}Q{L-k} {yb+k} {L-k+12} {yb+k}H{L+W_+k-12}Q{L+W_+k} {yb+k} {L+W_+k} {yb+k-12}V{T}Q{L+W_+k/2} {T-14} {L+W_} {T}V{yb-8}Q{L+W_} {yb} {L+W_-8} {yb}H{L+8}Q{L} {yb} {L} {yb-8}V{T}Q{L-k/2} {T-14} {L-k} {T}z", "#4f8f8b", K, 4) + "".join(cizgi(a, b, a + 12, b - 12, "#a9d3cf", 3, op=.7) for a, b in [(L - k + 6, yy) for yy in range(T + 30, yb + 10, 26)] + [(L + W_ + 6, yy) for yy in range(T + 30, yb + 10, 26)] + [(xx, yb + 18) for xx in range(L + 14, L + W_, 26)])
    s += "</g>" + goz(112, 150, 40, 1.35)
    return s
R["P18"] = paneller([p18(0), p18(1)], 800, 660)

# ---------------- P32 malzemeler
def p32():
    W, H = 1800, 860; s = dik(0, 0, W, H, "#f7f5f0", c="none", k=0) + dik(0, 0, W, 90, "#cfdcd6", c="none", k=0) + cizgi(0, 90, W, 90) + "".join(cizgi(x, 0, x - 20, 90, "#b9cac2", 3) for x in range(60, 1900, 150)) + dik(0, 810, W, 50, "#d8d3c8", c="none", k=0) + cizgi(0, 810, W, 810)
    # ışık kutusu
    s += yol("M-10 250C90 210 40 330 130 330S150 270 210 268", c=K, k=13) + yol("M-10 250C90 210 40 330 130 330S150 270 210 268", c="#4a5560", k=7)
    s += el(290, 412, 190, 16, "#000", "none", 0, .15) + cokgen([(130, 300), (180, 236), (460, 236), (430, 300)], "#59646e", K, 4) + cokgen([(430, 300), (460, 236), (460, 340), (430, 412)], "#2b333b", K, 4) + dik(130, 300, 300, 112, "#3f4a54", 3, k=4) + dik(270, 318, 16, 76, "#fff3b0", 2, "#111", 4) + "".join(cizgi(210 + i * 26, 252, 200 + i * 26, 282, "#2b333b", 6) for i in range(7)) + el(166, 384, 8, renk="#e53935", k=2.5) + cizgi(142, 312, 418, 312, "#fff", 4, op=.3)
    # yarım daire: düz yüz bakana doğru
    def yarim(x, y, r, bos):
        b, t = r * .86, 44; yan = f"M{x-r} {y}A{r} {b} 0 0 1 {x+r} {y}V{y+t}H{x-r}z"; q = el(x + 6, y + t + 4, r * 1.05, 14, "#000", "none", 0, .14)
        if not bos:
            return q + yol(yan, "#a9d8e8", K, 4, .9) + yol(f"M{x-r} {y}A{r} {b} 0 0 1 {x+r} {y}z", "#d6f0f7", K, 4) + dik(x - r, y, 2 * r, t, "#8cc9de", k=4, op=.85) + yol(f"M{x-r+30} {y+12}L{x-r+14} {y+t-10}M{x-r+66} {y+12}L{x-r+40} {y+t-10}", c="#fff", k=9, op=.8) + yol(f"M{x-r*.6} {y-b*.55}Q{x} {y-b*.95} {x+r*.4} {y-b*.75}", c="#fff", k=8, op=.8)
        i = 13; return q + yol(yan, "#f3f7f9", K, 4, .55) + yol(f"M{x-r+i} {y-5+t-14}A{r-i} {b-8} 0 0 1 {x+r-i} {y-5+t-14}z", "#e3eaee", "#9fb0bb", 2.5) + yol(f"M{x-r} {y}A{r} {b} 0 0 1 {x+r} {y}zM{x-r+i} {y-5}A{r-i} {b-9} 0 0 1 {x+r-i} {y-5}z", "#ffffff", K, 3.5, .92, 'fill-rule="evenodd"') + yol(f"M{x-r+i} {y-4}V{y+t-20}M{x+r-i} {y-4}V{y+t-20}", c="#9fb0bb", k=2.5) + dik(x - r, y, 2 * r, t, "#eef4f7", k=4, op=.45) + yol(f"M{x-r+34} {y+14}L{x-r+22} {y+t-14}", c="#fff", k=8)
    s += yarim(680, 368, 165, False) + yarim(1080, 368, 165, True) + sise(1390, 420, 130, 330, .86, "#a6d8f2", "#2f78b7") 
    # açıölçerli kâğıt (perspektif yok, üstten)
    kx, ky, r_ = 560, 625, 158; s += g(dik(-268, -172, 536, 344, "#000", c="none", k=0, op=.12), kx + 8, ky + 10) + dik(kx - 268, ky - 172, 536, 344, "#ffffff", 3, k=3.5)
    s += el(kx, ky, r_, renk="#fdfdfb", k=3) + el(kx, ky, r_ - 34, renk="none", c="#8b98a4", k=2) + "".join(cizgi(round(kx + r_ * math.cos(a), 1), round(ky + r_ * math.sin(a), 1), round(kx + (r_ - l) * math.cos(a), 1), round(ky + (r_ - l) * math.sin(a), 1), K, k) for a, l, k in ((math.radians(d), 30 if d % 30 == 0 else 20 if d % 10 == 0 else 11, 3 if d % 30 == 0 else 2) for d in range(0, 360, 5))) + cizgi(kx - r_, ky, kx + r_, ky, K, 2.5) + cizgi(kx, ky - r_, kx, ky + r_, K, 2.5, "10 8") + el(kx, ky, 5, renk=K)
    # kurşun kalem
    s += el(1330, 704, 260, 9, "#000", "none", 0, .13) + g(kursun(500), 1080, 700, 1, -7)
    return W, H, s
def kursun(L):
    return dik(56, -17, L - 116, 34, "#4f9a6b", k=3.5) + dik(58, -6, L - 120, 12, "#7cc295", c="none", k=0) + yol("M56-17L12-4L0 0L12 4L56 17Q48 11 56 6Q46 0 56-6Q48-11 56-17z", "#efd3a4", K, 3.5) + yol("M16-5L0 0L16 5z", "#2b333b", K, 1) + dik(L - 62, -17, 24, 34, "#c9a13c") + dik(L - 38, -16, 38, 32, "#e88a98", 7)
R["P32"] = p32()
bas(__file__, R)
