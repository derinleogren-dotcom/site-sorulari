import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bezelye import *
from svciz import _id
R = {}
# ---------- P27 iki bakla
def p27(renk, b): return ust(800, 460, "#f1ede6") + el(405, 306, 330, 26, "#000", "none", 0, .12) + bakla(40, 232, 690, renk, b, -90, 6)
R["P27"] = paneller([p27("yesil", False), p27("sari", True)], 800, 460)

# ---------- P48 tohum ve çiçek
def yigin(renk, t):
    q = random.Random(t); s = duvar(440, 500, "#ffffff") + el(226, 424, 200, 26, "#000", "none", 0, .13); L = []
    for k, (n, y) in enumerate([(4, 318), (3, 262), (2, 206)]): L += [(220 + (i - (n - 1) / 2) * 88 + q.uniform(-7, 7), y + q.uniform(-6, 6)) for i in range(n)]
    L += [(220 + (i - 2) * 82 + q.uniform(-5, 5), 380 + q.uniform(-5, 5)) for i in range(5)] + [(220 + (i - 1) * 86 + (0 if t == 2 else 20), 330) for i in range(3)]
    return s + "".join(tohum(x, y, 43, renk) for x, y in L)
def tek_cicek(renk, don):
    s = duvar(440, 500, "#ffffff") + yol(f"M220 330C226 400 200 440 214 486", c=YES_K, k=17) + yol(f"M220 330C226 400 200 440 214 486", c="#7cc05f", k=10) + yap(210, 440, 1 if don > 0 else -1, 1.15)
    return s + cicek(220, 346, 1.98, renk, don)
R["P48"] = paneller([yigin("sari", 2), tek_cicek("mor", 6), yigin("yesil", 5), tek_cicek("beyaz", -6)], 440, 500)

# ---------- P55 model oyunu malzemeleri (üstten)
def torba(x, y, renk, koyu, don):
    s = yol("M-58-96C-150-60-176 60-140 130Q-120 164 0 166T140 130C176 60 150-60 58-96z", "#000", "none", 0, .14, 'transform="translate(9,13)"')
    s += yol("M-52-104C-150-60-176 60-140 130Q-120 164 0 166T140 130C176 60 150-60 52-104z", renk, K, 4) + yol("M-52-104C-84-140-92-168-74-190Q-50-176-34-190T4-188T40-190T76-188C92-166 84-140 52-104z", renk, K, 4) + yol("M-30-92C-60-30-66 30-52 90M4-90C6-30 4 10 10 60M34-92C70-40 82 10 76 70M-40-116Q-52-146-46-172M6-116Q2-146 6-170M38-116Q54-146 48-172", c=koyu, k=4.5, op=.8)
    s += yol("M-106 40C-112-10-96-50-74-70", c="#fff", k=9, op=.35) + yol("M-56-108Q0-88 56-108", c="#6d5333", k=13) + yol("M-56-108Q0-88 56-108", c="#ecd9a6", k=8) + "".join(yol(d, c="#6d5333", k=9) + yol(d, c="#ecd9a6", k=5) for d in ("M52-106C96-104 116-76 150-84", "M52-104C88-92 92-54 128-40"))
    return g(s + el(152, -84, 8, renk="#ecd9a6") + el(130, -39, 8, renk="#ecd9a6"), x, y, 1, don)
def kursun(x, y, L, renk, don): return g(dik(4, 0, L, 24, "#000", 4, "none", 0, .15) + dik(0, -12, L - 50, 24, renk, 2) + cizgi(4, -4, L - 54, -4, "#fff", 3, op=.5) + cokgen([(L - 50, -12), (L - 50, 12), (L, 0)], "#f0d9b5") + cokgen([(L - 16, -4), (L - 16, 4), (L, 0)], "#333", k=1) + dik(-34, -12, 24, 24, "#d98c8c", 5) + dik(-14, -13, 18, 26, "#b9c2c9", 0, k=2), x, y, 1, don)
def p55():
    W, H = 1800, 820; s = ust(W, H, "#f4e6c4", "#e0cd9d"); q = random.Random(1)
    s += torba(215, 250, "#3f7fd0", "#22508c", -8) + torba(590, 270, "#d8443f", "#8f1f22", 7)
    for i, (x, y, c) in enumerate([(1000, 235, "#8e4fb5"), (1420, 235, "#ffffff")]): s += kase_ust(x, y, 172, "#9fc3b5", "".join(boncuk(x + a, y + b, 33, c) for a, b in serp(12, 106, 67, 7 + i)))
    for d in ("M90 560q90-60 170 10t190-20", "M110 640q80 50 170 0t180 30", "M80 740q110-60 200-6t190-10"): s += yol(d, c="#000", k=9, op=.1, ek='transform="translate(4,7)"') + yol(d, c="#7d6a55", k=9) + yol(d, c="#e8dcc0", k=5.5)
    for i in range(5): s += g(dik(5, 8, 380, 240, "#000", 5, "none", 0, .1) + dik(0, 0, 380, 240, "#ffffff", 5, "#8b98a4", 3), 690 + i * 7, 510 - i * 7, 1, [-4, 2, -2, 3, -1][i])
    return W, H, s + kursun(1230, 540, 480, "#e0b13e", 10) + kursun(1250, 720, 480, "#4caf7a", -3) 
R["P55"] = p55()

# ---------- P58 uzun / kısa bezelye
def p58(k):
    W, H = 800, 900; s = duvar(W, H, "#dff0f7") + yol("M0 640Q200 590 420 640T800 620V900H0z", "#b9d99a", "none", 0) + "".join(dik(40 + i * 122, 430, 62, 380, "#f6f1e6", 0, "#c9bfa8", 3) + cokgen([(40 + i * 122, 430), (71 + i * 122, 396), (102 + i * 122, 430)], "#f6f1e6", "#c9bfa8", 3) for i in range(7)) + dik(0, 520, W, 30, "#efe8d8", 0, "#c9bfa8", 3) + dik(0, 690, W, 30, "#efe8d8", 0, "#c9bfa8", 3)
    return s + dik(0, 800, W, 100, "#9a8468", c="none", k=0) + cizgi(0, 800, W, 800, K, 3) + k
R["P58"] = paneller([p58(saksili(400, 865, 640, 1.0, 190, 130, cic="mor", bak="yesil", yb=1.15, cb=.52, bL=138, dugum=8, bs=3, tepe=False)), p58(saksili(400, 865, 310, 1.0, 190, 130, cic="beyaz", bak="sari", bogum=True, uc=True, yb=1.15, cb=.52, bL=138, dugum=4, bs=2))], 800, 900)

# ---------- P36 mor x mor, sekiz yavru
def raf(W, H, ys, duv, rk):
    s = duvar(W, H, duv)
    for y in ys: s += dik(0, y, W, 26, rk, c=K, k=3) + dik(0, y + 26, W, 12, "#000", c="none", k=0, op=.1)
    return s
def p36():
    a = raf(840, 880, [790], "#eaf4ec", "#c99a6b") + "".join(saksili(x, 792, 500, 1, 170, 125, cic="mor", yb=1.12, cb=.62, dugum=5, tohum_=t) for x, t in ((225, 1), (610, 4)))
    b = raf(840, 880, [408, 826], "#eaf4ec", "#c99a6b") + "".join(saksili(108 + (i % 4) * 208, 410 + 418 * (i // 4), 205, 1, 112, 80, cic="beyaz" if i in (2, 6) else "mor", yb=.78, cb=.52, dugum=3, tohum_=i + 1) for i in range(8))
    W, H, s = paneller([a, b], 840, 880); return W, H, s + ok_orta(W / 2, 440)
def ok_orta(x, y): return el(x, y, 46, renk="#ffffff", c="#9aa6b0", k=3) + ok(x - 28, y, x + 32, y, "#56616c", 11)
R["P36"] = p36()

# ---------- P64 yeşil baklalı bitki ve altı yavrusu
def cam_sera(W, H, y):
    s = duvar(W, H, "#e3f1f7") + dik(0, y, W, H - y, "#c4ccd0", c="none", k=0) + cizgi(0, y, W, y, K, 3)
    return "".join([s] + [cizgi(x, 0, x, y, "#ffffff", 12) for x in range(105, W, 210)] + [cizgi(0, 230, W, 230, "#ffffff", 12)])
def p64():
    a = cam_sera(840, 800, 690) + saksili(420, 760, 520, 1, 200, 135, "#5f86a8", bak="yesil", yb=1.3, bL=165, dugum=5, bs=4)
    b = duvar(840, 800, "#e3f1f7") + "".join(cizgi(x, 0, x, 800, "#ffffff", 12) for x in range(140, 840, 280)) + "".join(dik(0, y, 840, 24, "#c4ccd0", c=K, k=3) for y in (366, 750))
    b += "".join(saksili(140 + (i % 3) * 280, 368 + 384 * (i // 3), 215, 1, 122, 80, "#5f86a8", bak="sari" if i in (1, 4) else "yesil", yb=.85, bL=100, dugum=3, bs=2, tohum_=i + 2) for i in range(6))
    W, H, s = paneller([a, b], 840, 800); return W, H, s + ok_orta(W / 2, 400)
R["P64"] = p64()

# ---------- P40 kazınmış duvar
def p40():
    W, H = 1700, 900; q = random.Random(5); s = dik(0, 0, W, 740, "#8e5bb0", c="none", k=0)
    for _ in range(70): x, y = q.randint(0, W), q.randint(0, 720); s += yol(f"M{x} {y}q{q.randint(20,70)} {q.randint(-8,8)} {q.randint(90,180)} 0", c=q.choice(["#9d6cbe", "#7f4ea1"]), k=7, op=.35)
    s += dik(0, 690, W, 56, "#f3efe6", c=K, k=3) + cizgi(0, 704, W, 704, "#cfc7b6", 3) + dik(0, 746, W, 160, "#c99a6b", c="none", k=0) + cizgi(0, 746, W, 746, K, 3) + "".join(cizgi(x, 746, x + (x - 850) * .35, 900, "#8a5f38", 3, op=.6) for x in range(-200, 2000, 150)) + cizgi(0, 815, W, 815, "#8a5f38", 2, op=.4)
    P = []; n = 34; cx, cy = 850, 330
    for i in range(n): a = 2 * math.pi * i / n; rr = q.uniform(.8, 1.1); P.append((round(cx + 178 * rr * math.cos(a)), round(cy + 128 * rr * math.sin(a))))
    s += cokgen([(x + 3, y - 5) for x, y in P], "#5e3780", "none", 0) + cokgen(P, "#fbfaf4", "#5e3780", 4)
    c = _id(); s += f'<clipPath id="{c}"><polygon points="{" ".join(f"{a},{b}" for a, b in P)}"/></clipPath><g clip-path="url(#{c})">' + "".join(yol(f"M{cx-190+q.randint(0,60)} {cy-120+i*22}q{q.randint(80,160)} {q.randint(-12,12)} {q.randint(210,330)} {q.randint(-14,14)}", c="#d8d4c6", k=3) for i in range(12)) + '</g>'
    for _ in range(9): a = q.uniform(0, 6.28); x, y = cx + 158 * math.cos(a) * q.uniform(.5, .8), cy + 105 * math.sin(a) * q.uniform(.5, .8); s += cokgen([(round(x + q.uniform(-15, 15)), round(y + q.uniform(-10, 10))) for _ in range(5)], "#8e5bb0", "#5e3780", 2)
    for _ in range(16): x, y = q.gauss(850, 110), q.uniform(770, 850); s += cokgen([(round(x - 15), round(y)), (round(x - 2), round(y - 7)), (round(x + 14), round(y - 2)), (round(x + 5), round(y + 7))], q.choice(["#8e5bb0", "#a477c2", "#8e5bb0", "#7f4ea1"]), "#5e3780", 2)
    sp = dik(6, 14, 430, 50, "#000", 10, "none", 0, .16) + yol("M0-70L120-34V34L0 70Q-10 0 0-70z", "#d5dde2", K, 4) + cizgi(4, -56, 4, 56, "#ffffff", 5) + dik(118, -17, 60, 34, "#aab4bc", 3, k=4) + yol("M176-26Q290-40 400-28Q428 0 400 28Q290 40 176 26z", "#d98a3d", K, 4) + el(394, 0, 9, renk="#5b3410") + cizgi(200, -14, 370, -18, "#fff", 6, op=.45)
    s += g(sp, 1140, 806, 1, 7)
    s += dik(1350, 470, 124, 124, "#fbfaf6", 14, k=4) + dik(1366, 486, 92, 92, "#f1efe8", 10, "#b9b4a6", 3) + el(1412, 532, 34, renk="#e6e3d9", c="#8b98a4", k=3) + el(1399, 532, 5, renk=K) + el(1425, 532, 5, renk=K)   # priz
    return W, H, s
R["P40"] = p40()
if __name__ == "__main__": bas(__file__, R)
