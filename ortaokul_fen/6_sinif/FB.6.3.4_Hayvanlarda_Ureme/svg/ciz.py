import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *
R = {}
def _bez(P, kapali=True):
    n = len(P); q = lambda i: P[i % n] if kapali else P[max(0, min(n - 1, i))]
    return [(q(i), tuple(q(i)[j] + (q(i+1)[j] - q(i-1)[j]) / 6 for j in (0, 1)), tuple(q(i+1)[j] - (q(i+2)[j] - q(i)[j]) / 6 for j in (0, 1)), q(i+1)) for i in range(n if kapali else n - 1)]
def eg(P, renk="none", c=K, k=3, op=1, kapali=True, ek=""):
    """Noktalardan geçen yumuşak eğri."""
    B = _bez(P, kapali); d = f"M{B[0][0][0]:.1f} {B[0][0][1]:.1f}" + "".join(f"C{b[0]:.1f} {b[1]:.1f} {e[0]:.1f} {e[1]:.1f} {f[0]:.1f} {f[1]:.1f}" for _, b, e, f in B)
    return yol(d + ("z" if kapali else ""), renk, c, k, op, ek)
def ornek(P, adim=12, kapali=True):
    """Eğri boyunca (x, y, normal açısı) örnekleri."""
    L = []
    for a, b, c, d in _bez(P, kapali):
        m = max(1, round(math.dist(a, d) / adim))
        for i in range(m):
            t = i / m; u = 1 - t
            x, y = (u**3*a[j] + 3*u*u*t*b[j] + 3*u*t*t*c[j] + t**3*d[j] for j in (0, 1))
            dx, dy = (3*u*u*(b[j]-a[j]) + 6*u*t*(c[j]-b[j]) + 3*t*t*(d[j]-c[j]) for j in (0, 1)); L.append((x, y, math.atan2(dy, dx) - math.pi / 2))
    return L
def icinde(P, x, y):
    s = False; n = len(P)
    for i in range(n):
        (a, b), (c, d) = P[i], P[i - 1]
        if (b > y) != (d > y) and x < (c - a) * (y - b) / (d - b) + a: s = not s
    return s
def benek(P, n, tohum=1, r=(2, 5), renk="#000", op=.2, pay=.9):
    """Kapalı şeklin içine rastgele tanecik."""
    q = random.Random(tohum); X = [a for a, b in P]; Y = [b for a, b in P]; cx, cy = sum(X) / len(X), sum(Y) / len(Y); s = ""
    I = [(cx + (a - cx) * pay, cy + (b - cy) * pay) for a, b in P]
    while n:
        x, y = q.uniform(min(X), max(X)), q.uniform(min(Y), max(Y))
        if icinde(I, x, y): s += el(round(x), round(y), round(q.uniform(*r), 1), renk=renk, c="none", k=0, op=op); n -= 1
    return s
def kirp(P, ic):
    i = _id2(); B = _bez(P); d = f"M{B[0][0][0]:.1f} {B[0][0][1]:.1f}" + "".join(f"C{b[0]:.1f} {b[1]:.1f} {e[0]:.1f} {e[1]:.1f} {f[0]:.1f} {f[1]:.1f}" for _, b, e, f in B)
    return f'<clipPath id="{i}"><path d="{d}z"/></clipPath><g clip-path="url(#{i})">{ic}</g>'
_m = [0]
def _id2(): _m[0] += 1; return f"k{_m[0]}"

def uzuv(P, k, renk, c=K, ek=3): return eg(P, c=c, k=k + 2 * ek, kapali=False) + eg(P, c=renk, k=k, kapali=False)
def yay_ok(cx, cy, rx, ry, a, b, c="#5b6b52", k=10):
    """a'dan b'ye (derece, saat yönünde) elips üzerinde ok."""
    f = lambda t: (round(cx + rx * math.cos(math.radians(t)), 1), round(cy + ry * math.sin(math.radians(t)), 1)); n = 40; Q = [f(a + (b - a) * i / n) for i in range(n + 1)]
    return yol("M" + "L".join(f"{x} {y}" for x, y in Q[:-3]), c=c, k=k) + ok(*Q[-5], *Q[-1], c, k)
# ---- kurbağa evreleri
def yumurtalar(b=1, su=True, n=16, t=3):
    q = random.Random(t); s = el(0, 30, 128, 74, "#a9d8ee", "#6fa9c9", 3) if su else ""; L = []
    for _ in range(900):
        x, y = q.uniform(-88, 88), q.uniform(-58, 60)
        if (x / 92)**2 + (y / 64)**2 < 1 and all(math.dist((x, y), p) > 31 for p in L): L.append((x, y))
        if len(L) == n: break
    for x, y in sorted(L, key=lambda p: p[1]): s += el(round(x), round(y), 23, renk="#e4f3f5", c="#7fa9b8", k=2.5, op=.92) + el(round(x), round(y) + 1, 8.5, renk="#22262b", c="none", k=0) + el(round(x) - 9, round(y) - 11, 5, 3.5, "#fff", "none", 0, .95)
    return g(s, 0, 0, b)
def iribas(b=1, don=0, renk="#2f353c", koyu="#15181c", arka=False):
    """Sola bakan iribaş, yandan/üstten; gövde (0,0)."""
    s = eg([(30,-14),(62,-34),(108,-34),(150,-20),(178,2),(150,16),(108,30),(62,28),(30,14)], "#59616a", koyu, 2.5, .95) + eg([(24,-14),(70,-10),(120,-3),(168,2),(120,7),(70,13),(24,14)], renk, "none", 0)
    d, u = grad("#525b65", renk, "r"); s += d + eg([(-52,0),(-40,-26),(-8,-36),(26,-26),(42,0),(26,26),(-8,35),(-40,25)], u, koyu, 3)
    return g(s + el(-30, -13, 7.5, renk="#fff", c=koyu, k=2) + el(-32, -13, 3.6, renk="#111", c="none", k=0) + yol("M-49 6Q-42 14-34 12", c="#8a949e", k=2.5) + el(-8, -20, 12, 5, "#fff", "none", 0, .25), 0, 0, b, don)
YE, YK = "#79b356", "#35683a"
def yavru(b=1, kuyruk=170, don=0):
    """Üstten: baş yukarıda, dört bacaklı, kuyruklu yavru kurbağa."""
    L = kuyruk; s = eg([(-17,56),(-24,56+L*.35),(-16,56+L*.7),(4,56+L),(18,56+L*.68),(22,56+L*.33),(17,56)], "#5f7d57", YK, 3) + eg([(-9,50),(-9,56+L*.4),(-2,56+L*.85),(8,56+L*.4),(9,50)], "#4d6b48", "none", 0)
    for f in (-1, 1):
        s += uzuv([(f*28,40),(f*66,22),(f*82,46),(f*52,72),(f*78,96)], 16, YE, YK) + "".join(cizgi(f*78, 96, f*78 + dx, 96 + dy, YK, 8) + cizgi(f*78, 96, f*78 + dx, 96 + dy, YE, 4) for dx, dy in ((f*26, 6), (f*18, 20), (f*2, 26)))
        s += uzuv([(f*32,-18),(f*62,-10),(f*68,-38)], 13, YE, YK) + "".join(cizgi(f*68, -38, f*68 + dx, -38 + dy, YK, 7) + cizgi(f*68, -38, f*68 + dx, -38 + dy, YE, 3.5) for dx, dy in ((f*18, -10), (f*6, -20), (-f*10, -16)))
    d, u = grad("#9ccc6c", YE, "r"); s += d + eg([(0,-88),(-30,-76),(-44,-48),(-40,-14),(-46,22),(-30,56),(0,66),(30,56),(46,22),(40,-14),(44,-48),(30,-76)], u, YK, 3.5)
    s += "".join(el(f*27, -64, 12, 13, "#f0e38a", YK, 3) + el(f*29, -64, 4.5, 7, "#111", "none", 0) for f in (-1, 1)) + "".join(el(x, y, r, r * .8, "#4f8a3f", "none", 0, .85) for x, y, r in ((-14, -26, 7), (16, -12, 8), (-20, 12, 8), (12, 24, 6), (-2, 44, 5), (24, 38, 5))) + yol("M-6-80h2M6-80h-2", c=YK, k=4)
    return g(s, 0, 0, b, don)
def kurbaga(b=1, tas=True):
    """Önden oturan ergin kurbağa; taban y=0."""
    s = golge(0, 34, 150) + eg([(-150,6),(-120,-22),(-40,-30),(50,-28),(124,-20),(154,8),(130,34),(20,42),(-110,36)], "#aeb6ba", "#5b6670", 4) + yol("M-100 0q30-12 60-8M40 10q30-8 60-2M-60 22q30 6 60 2", c="#8b959b", k=3) if tas else ""
    for f in (-1, 1):
        s += eg([(f*40,-20),(f*70,-86),(f*112,-84),(f*122,-40),(f*92,-8),(f*56,-4)], YE, YK, 4) + yol(f"M{f*62} -16C{f*70} -44 {f*88} -58 {f*108} -56", c=YK, k=3, op=.7) + "".join(uzuv([(f*84,-8),(f*(84+dx),4),(f*(84+dx*1.6),9)], 9, YE, YK) for dx in (32, 18, 2))
    d, u = grad("#9ccc6c", YE, "r"); s += d + eg([(0,-196),(-54,-184),(-86,-146),(-74,-104),(-70,-50),(-40,-10),(0,-4),(40,-10),(70,-50),(74,-104),(86,-146),(54,-184)], u, YK, 4)
    s += eg([(0,-118),(-50,-114),(-54,-60),(-30,-16),(0,-10),(30,-16),(54,-60),(50,-114)], "#e8efc0", "none", 0) + yol("M-70-138Q0-96 70-138", c=YK, k=4.5) + el(-10, -168, 3, 3, YK, "none", 0) + el(10, -168, 3, 3, YK, "none", 0)
    for f in (-1, 1):
        s += uzuv([(f*46,-84),(f*52,-44),(f*40,-8)], 19, YE, YK) + "".join(uzuv([(f*40,-8),(f*(40+dx),8)], 7, YE, YK, 2.5) for dx in (-14, 2, 18))
        s += el(f*46, -196, 26, 26, YE, YK, 4) + el(f*46, -198, 17, 17, "#f4d34c", YK, 3) + el(f*46, -198, 12, 6, "#111", "none", 0) + el(f*46 - 5, -204, 4, 3, "#fff", "none", 0)
    s += "".join(el(f*x, y, r, r * .8, "#4f8a3f", "none", 0, .8) for f, x, y, r in ((-1, 98, -58, 7), (1, 96, -52, 8), (-1, 24, -184, 5), (1, 22, -180, 6), (-1, 66, -124, 5), (1, 68, -126, 5)))
    return g(s, 0, 0, b)

# ---------------------------------------------------------------- P07 tabak modeli
W, H = 1640, 900; cx, cy, r = 820, 450, 418
s = duvar(W, H, "#e9dcc6") + el(cx + 12, cy + 18, r + 6, renk="#000", c="none", k=0, op=.16) + el(cx, cy, r, renk="#fdfdfb", c="#8f9aa2", k=4) + "".join(cizgi(cx + (r - 34) * math.cos(a), cy + (r - 34) * math.sin(a), cx + (r - 4) * math.cos(a), cy + (r - 4) * math.sin(a), "#d5dbdf", 3) for a in (i * math.pi / 48 for i in range(96))) + el(cx, cy, r - 38, renk="#ffffff", c="#cdd5da", k=3)
s += cizgi(cx, cy - r + 38, cx, cy + r - 38, "#7b8791", 4) + cizgi(cx - r + 38, cy, cx + r - 38, cy, "#7b8791", 4)
for a in (-90, 0, 90, 180): s += yay_ok(cx, cy, r - 64, r - 64, a - 15, a + 15, "#4f7f99", 9)
def kagityaprak(b, don): return g(yol("M0 118C-92 78-96-54 0-128C96-54 92 78 0 118z", "#86bf6a", "#4d7f38", 4) + yol("M0 112V-112M0 60L-50 24M0 60L50 24M0 6L-54-34M0 6L54-34M0-44L-36-74M0-44L36-74", c="#4d7f38", k=3) + yol("M0 118V146", c="#4d7f38", k=9), 0, 0, b, don)
s += g(kagityaprak(1.02, 38) + "".join(g(el(0, 0, 25, 9.5, "#fffdf4", "#9c9478", 3) + cizgi(-14, -2, 10, -2, "#e3dcc4", 2.5), x, y, 1, a) for x, y, a in ((-22, -22, 20), (30, -40, -30), (4, 14, 50), (46, 10, 10), (-28, 34, -15), (12, 52, -40))), cx + 168, cy - 172)
def burgu():
    t = golge(0, 60, 0)
    for i in range(9): t += g(yol("M-26-34C-4-40 26-14 26 30C24 42 10 44 2 38C2 4-14-16-28-20C-34-24-34-32-26-34z", "#eec46c", "#9a6b20", 3.5) + yol("M-18-28C4-22 16 4 14 34", c="#fbe3a6", k=5), -112 + i * 27, 0)
    return t
s += g(kagityaprak(1.05, 62), cx + 172, cy + 160) + g(burgu(), cx + 172, cy + 162, 1, -24)
# dalda asılı kabuk makarna
s += g(uzuv([(-140, -78), (-60, -92), (20, -84), (118, -104)], 15, "#8d6546", "#4d3421") + uzuv([(-70, -90), (-96, -120)], 9, "#8d6546", "#4d3421") + uzuv([(60, -90), (88, -66)], 8, "#8d6546", "#4d3421") + cizgi(-6, -86, -6, -56, "#7a6a4a", 5)
  + yol("M-6-60C40-56 62-6 48 44C38 82 14 100-6 100C-26 100-50 82-60 44C-74-6-52-56-6-60z", "#eec46c", "#9a6b20", 4) + "".join(yol(f"M-6-54C{-6+k_*.9:.0f}-30 {-6+k_} 40 {-6+k_*.4:.0f} 94", c="#b98530", k=3.5) for k_ in (-46, -30, -15, 15, 30, 46)) + yol("M-6-44C14-10 14 50-6 86C-26 50-26-10-6-44z", "#7f5518", "#5e3d10", 3) + yol("M-6-44C14-10 14 50-6 86", c="#f7dc9c", k=6), cx - 176, cy + 176)
def fiyonk():
    z = lambda x, f: "".join(f"L{x + (9*f if i % 2 else 0)} {-60 + i * 12}" for i in range(11))
    t = ""
    for f in (-1, 1): t += yol(f"M0-15C{f*30}-24 {f*60}-50 {f*92}-60" + z(f * 92, f)[0:] + f"C{f*60} 50 {f*30} 24 0 15z", "#eec46c", "#9a6b20", 4) + yol(f"M{f*20} 0H{f*78}M{f*20}-8C{f*44}-20 {f*60}-32 {f*80}-38M{f*20} 8C{f*44} 20 {f*60} 32 {f*80} 38", c="#c0903c", k=3.5)
    return t + yol("M-16-18Q0-26 16-18Q24 0 16 18Q0 26-16 18Q-24 0-16-18z", "#f7d98e", "#9a6b20", 4) + yol("M-6-16V16M6-16V16", c="#b98530", k=3)
def kagitcicek(): return "".join(g(yol("M0 0C-34-24-32-66 0-74C32-66 34-24 0 0z", "#e58bb0", "#96456a", 3.5), 0, 0, 1, a) for a in range(0, 360, 60)) + el(0, 0, 21, renk="#f7d24c", c="#a8780f", k=3.5)
s += g(uzuv([(0, 20), (14, 84), (-4, 132)], 8, "#86bf6a", "#4d7f38", 2.5) + kagitcicek(), cx - 250, cy - 128, .82) + g(fiyonk(), cx - 118, cy - 196, 1.02, -18)
s += isaret("yildiz", 1520, 90, cx + 172, cy - 158, 36) + isaret("ucgen", 1530, 800, cx + 236, cy + 134, 36) + isaret("daire", 110, 790, cx - 214, cy + 200, 32) + isaret("kare", 120, 110, cx - 176, cy - 186, 32)
R["P07"] = (W, H, s)

# ---------------------------------------------------------------- P11 arı gelişimi
def ari(L=82, w=30, kan=100, b=1, don=0):
    """Sağa bakan arı; göğüs (0,0). L karın uzunluğu, kan kanat uzunluğu."""
    s = "".join(uzuv(P, 4.5, "#5e3a1c", "#2a1a0e", 1.5) for P in ([(8,18),(20,40),(12,58),(20,66)], [(-4,20),(-10,44),(-24,56),(-20,68)], [(-14,18),(-34,38),(-50,50),(-50,66)]))
    P = [(-14,-10),(-34,-w*.92),(-34-L*.35,-w),(-34-L*.75,-w*.66),(-30-L,2),(-34-L*.75,w*.7),(-34-L*.35,w),(-34,w*.86),(-14,12)]; d, u = grad("#f6bf45", "#d18a1c"); s += d + eg(P, u, K, 3.5)
    s += kirp(P, "".join(yol(f"M{-40-L*t:.0f} -60Q{-28-L*t:.0f} 0 {-40-L*t:.0f} 60", c="#3f2a18", k=max(8, L * .1)) for t in (.08, .3, .52, .74, .94))) + eg(P, "none", K, 3.5)
    s += yol(f"M-26-{w*.7:.0f}C-46-{w:.0f} {-40-L*.4:.0f} -{w*.9:.0f} {-40-L*.6:.0f} -{w*.62:.0f}", c="#fff", k=4, op=.45)
    d2, u2 = grad("#d79a4a", "#8a5526", "r"); s += d2 + el(0, 0, 29, 27, u2, K, 3.5) + "".join(cizgi(round(27*math.cos(a)), round(25*math.sin(a)), round(34*math.cos(a)), round(32*math.sin(a)), "#8a5526", 2.5) for a in (i * math.pi / 9 for i in range(18)))
    s += "".join(g(eg([(0,0),(kan*.4,-kan*.2),(kan*.85,-kan*.17),(kan,-kan*.02),(kan*.75,kan*.1),(kan*.3,kan*.06)], "#e4f1f7", "#6b7f8c", 2.8, .82) + yol(f"M6 -1L{kan*.86:.0f} {-kan*.06:.0f}M{kan*.4:.0f} {-kan*.04:.0f}L{kan*.68:.0f} {-kan*.14:.0f}", c="#6b7f8c", k=2), -4, -20, k_, a) for a, k_ in ((-158, .8), (-146, 1)))
    s += uzuv([(44,-12),(58,-34),(74,-34)], 3, "#2a1a0e", "#2a1a0e", 1) + uzuv([(48,-8),(66,-24),(82,-20)], 3, "#2a1a0e", "#2a1a0e", 1) + el(40, 2, 19, 21, "#5e3a1c", K, 3.5) + el(45, -3, 7, 11, "#1d1410", "#000", 1.5) + el(43, -7, 2.2, 3.4, "#fff", "none", 0) + yol("M50 18l8 10", c="#2a1a0e", k=5)
    return g(s, 0, 0, b, don)
def goz11(ic, dolgu="#f7e3ab"):
    """Mumdan petek gözü kesiti; iç genişlik 180, taban y=0, ağız y=-190; komşu gözlerin duvarı görünür."""
    s = f'<path d="M-236 44H236V-190H202V-24Q202 -4 182 -4H146Q124 -4 124 -24V-190H92V-26Q92 0 66 0H-66Q-92 0 -92 -26V-190H-124V-24Q-124 -4 -146 -4H-182Q-202 -4 -202 -24V-190H-236z" fill="#e5a93c" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>'
    return f'<path d="M-92 -190V-26Q-92 0 -66 0H66Q92 0 92 -26V-190z" fill="{dolgu}"/><path d="M-202 -190V-24Q-202 -4 -182 -4H-146Q-124 -4 -124 -24V-190zM202 -190V-24Q202 -4 182 -4H146Q124 -4 124 -24V-190z" fill="#f3d790"/>' + s + yol("M-216-176V20H216", c="#f9d27a", k=6, op=.8) + ic
def larva():
    P = [(-46,-4),(-58,-34),(-48,-70),(-14,-90),(26,-84),(54,-56),(52,-22),(34,-10),(18,-24),(24,-44),(8,-58),(-14,-54),(-24,-36),(-18,-12),(-28,0)]; d, u = grad("#ffffff", "#e6dcc4", "r")
    s = d + eg(P, u, "#8d8264", 4) + "".join(yol(p, c="#c2b797", k=3) for p in ("M-56-30L-26-32", "M-50-56L-22-46", "M-32-80L-14-55", "M-2-90L0-58", "M28-84L14-56", "M48-62L24-46", "M54-34L24-34"))
    return s + el(34, -17, 4, 3.4, "#8a6a35", "none", 0)
def hucre(k):
    if k == 0: return goz11(yol("M-7 0C-15-22-12-56-2-62C10-60 14-26 7 0z", "#ffffff", "#8d8264", 3.5) + yol("M-4-14C-8-30-6-44-2-52", c="#dcd5bf", k=3))
    if k == 1: ic = yol("M-88-46Q-60-54-30-47T34-48T88-46V-26Q88-4 66-4H-66Q-88-4-88-26z", "#fbfaf3", "#b9b3a0", 3) + g(larva(), 0, -40) + yol("M-76-30q20 7 40 0M10-22q24 7 48 0", c="#dcd8ca", k=4)
    else: ic = eg([(-86,-5),(-84,-24),(-66,-34),(-50,-20),(-40,-5)], "#f0b92c", "#9a6b10", 3) + "".join(el(x, y, 6, renk="#f8d568", c="#9a6b10", k=1.5) for x, y in ((-76, -14), (-64, -24), (-60, -10), (-72, -27))) + g(larva(), 18, -5)
    damlaci = yol("M4-214C14-196 20-186 20-176A16 16 0 0 1-12-176C-12-186-6-196 4-214z", "#fbfaf3", "#a39c86", 3) if k == 1 else "".join(el(x, y, 8, renk="#f0b92c", c="#9a6b10", k=2) for x, y in ((0, -196), (12, -190), (4, -180), (-7, -186)))
    return goz11(ic) + g(ari(82, 30, 96, .92, 58), -34, -262) + damlaci
W, H = 1720, 960
s = duvar(W, H, "#eef4f0") + dik(20, 18, W - 40, 452, "#fdf9ec", 18, c="#d9cfae") + dik(20, 490, W - 40, 452, "#fdf9ec", 18, c="#d9cfae")
for j in (0, 1):
    y = 420 + j * 472; s += g(hucre(0), 290, y - 10) + g(hucre(1 + j), 850, y - 10) + ok(560, y - 130, 604, y - 130, "#5b6b52", 11) + ok(1120, y - 130, 1172, y - 130, "#5b6b52", 11)
s += g(ari(168, 33, 92, 1.3), 1510, 254) + g(ari(82, 30, 96, 1.3), 1470, 726)
R["P11"] = (W, H, s)

# ---------------------------------------------------------------- P12 afiş (karışık döngü)
W, H = 1640, 920; cx, cy, rx, ry, rr = 820, 460, 500, 272, 164
s = duvar(W, H, "#8fb3c4") + dik(40, 30, W - 72, H - 50, "#000", 6, c="none", k=0, op=.16) + dik(30, 20, W - 60, H - 44, "#fdfdf9", 6, c="#aab4ba") + "".join(el(x, y, 13, renk="#d9583c", k=3) + el(x - 4, y - 4, 4, renk="#fff", c="none", k=0, op=.7) for x, y in ((62, 52), (W - 62, 52), (62, H - 56), (W - 62, H - 56)))
yer = [(cx, cy - ry), (cx + rx, cy), (cx, cy + ry), (cx - rx, cy)]
def res(x, y, ic, z):
    i = _id2(); return f'<clipPath id="{i}"><circle cx="{x}" cy="{y}" r="{rr}"/></clipPath><g clip-path="url(#{i})">' + dik(x - rr, y - rr, 2 * rr, 2 * rr, z, c="none", k=0) + g(ic, x, y) + '</g>' + el(x, y, rr, renk="none", c="#4f7f99", k=6)
dal = "".join(yol(f"M{a} {b}q18-8 36 0t36 0", c="#ffffff", k=4, op=.8) for a, b in ((-130, -84), (40, -110), (-120, 104), (50, 92), (-40, 134)))
s += res(*yer[0], dal + yumurtalar(1.24, False, 18), "#9fd3ea") + res(*yer[1], yol("M-170 60Q-60 30 20 66T170 60V170H-170z", "#c9b183", "#8d7648", 3) + g(yavru(.86, 180, 26), 32, -62), "#cfe8d2") + res(*yer[2], dal + g(iribas(1.24, -8), -76, 14), "#9fd3ea") + res(*yer[3], dik(-170, 80, 340, 100, "#9fd3ea", c="none", k=0) + g(kurbaga(1.04), 0, 104), "#e3f0d6")
s += yay_ok(cx, cy, rx + 26, ry + 40, -66, -33, k=12) + yay_ok(cx, cy, rx + 26, ry + 40, 33, 66, k=12) + yay_ok(cx, cy, rx + 26, ry + 40, 114, 147, k=12) + yay_ok(cx, cy, rx + 26, ry + 40, 213, 246, k=12)
s += isaret("yildiz", cx - 222, cy - ry - 60, b=34) + isaret("ucgen", cx + rx, cy + rr + 62, b=34) + isaret("daire", cx + 218, cy + ry + 66, b=30) + isaret("kare", cx - rx, cy - rr - 58, b=30)
R["P12"] = (W, H, s)

# ---------------------------------------------------------------- P14 tırtıl kutuları
W, H = 1700, 860; T = 720
def tirtil(x, y, b=1, don=0):
    P = [(-52,0),(-36,-5),(-19,-14),(0,-19),(19,-14),(36,-5)]; s = "".join(cizgi(a, c + 10, a, c + 20, "#35683a", 4) for a, c in (P[0], P[1], P[4], P[5]))
    s += "".join(el(a, c, 13, 14, "#8fcf55" if i % 2 else "#7abf45", "#35683a", 3) + el(a, c - 7, 4, renk="#f3e36b", c="none", k=0) for i, (a, c) in enumerate(P))
    return g(s + el(54, 0, 14, 14, "#e3a13b", "#7d4a12", 3) + el(59, -3, 3.4, renk="#111", c="none", k=0) + yol("M52-12l-3-11M59-11l5-10", c="#7d4a12", k=2.5), x, y, b, don)
yapr = lambda x, y, a, b=1: g(yol("M0 0C-44-22-46-86 0-124C46-86 44-22 0 0z", "#6fb352", "#35683a", 3.5) + yol("M0 14V-104M0-28L-24-48M0-28L24-48M0-60L-20-78M0-60L20-78", c="#35683a", k=2.5), x, y, b, a)
def kutu14(cx, cok):
    s = golge(cx, T + 4, 370) + dik(cx - 360, T - 28, 720, 28, "#c2563f", 8, k=4) + "".join(yol(f"M{cx-330+i*44} {T-14}q11-9 22 0t22 0", c="#f2b19a", k=4) for i in range(15)) + yol(f"M{cx+356} {T-14}C{cx+392} {T-14} {cx+384} {T+44} {cx+404} {T+56}", c=K, k=7)
    # arkadaki lamba
    s = yol(f"M{cx+250} {T}V170Q{cx+250} 110 {cx+180} 110H{cx+30}", c=K, k=20) + yol(f"M{cx+250} {T}V170Q{cx+250} 110 {cx+180} 110H{cx+30}", c="#aab4bc", k=13) + yol(f"M{cx-94} 166L{cx-220} 330H{cx+220}L{cx+94} 166z", "#fff2a0", "none", 0, .6) + el(cx, 166, 46, 26, "#fffbe0", K, 3) + yol(f"M{cx-32} 84H{cx+32}L{cx+96} 166H{cx-96}z", "#4f7f99", K, 4) + yol(f"M{cx-18} 98L{cx-60} 152", c="#a9cbdc", k=8) + s
    B, tp = T - 28, 352; L = cx - 330; s += dik(L, tp, 660, B - tp, "#e3f1f8", 12, c="none", k=0, op=.62) + dik(L + 6, B - 12, 648, 9, "#f4efe0", 3, c="none", k=0)
    if cok:
        for x, y, a in ((-232,-10,-60),(-178,-12,20),(-130,-8,-38),(-70,-10,48),(-20,-12,-20),(44,-8,62),(-206,-62,72),(-150,-74,-14),(-92,-66,-70),(-34,-70,30),(-164,-122,54),(-92,-130,-28)): s += yapr(cx + x, B + y, a, .92)
        TR = [(-250,-88,-24),(-120,-172,4),(36,-86,12),(150,-24,0),(262,-24,0)]
    else:
        s += yapr(cx - 220, B - 12, -58, .92) + yapr(cx - 130, B - 10, 52, .92); TR = [(-262,-24,0),(-56,-24,0),(52,-24,0),(158,-24,0),(264,-24,0)]
    s += "".join(tirtil(cx + x, B + y + 2, .76, a) for x, y, a in TR)
    s += dik(L, tp, 660, B - tp, "none", 12, k=5) + cizgi(L + 20, tp + 30, L + 20, B - 36, "#fff", 9, op=.8) + dik(L - 14, tp - 30, 688, 40, "#cfe0e9", 8, k=4) + "".join(el(cx - 270 + i * 60, tp - 10, 13, 5, "#4a5560", "none", 0) for i in range(10))
    return s
s = masa(W, H, T - 30, "#dfe3e6", "#eef0e6"); s += kutu14(430, True) + kutu14(1270, False)
R["P14"] = (W, H, s)

# ---------------------------------------------------------------- P19 yumurta içi
EG = [(0,-262),(-74,-236),(-138,-160),(-184,-50),(-194,60),(-160,166),(-88,232),(0,252),(88,232),(160,166),(194,60),(184,-50),(138,-160),(74,-236)]
def yumurta(ic):
    s = duvar(540, 620, "#e6eef0") + el(276, 568, 180, 20, "#000", "none", 0, .16) + yol("M120 560C130 604 410 604 420 560C400 590 140 590 120 560z", "#c9a06a", K, 3)
    a = [(x * 1.075, y * 1.055) for x, y in EG]; d, u = grad("#fffef6", "#ecefe4", "r")
    return s + g(eg(a, "#fdfcf6", "#6b6a60", 5) + d + eg(EG, u, "#b9b6a4", 3) + ic + yol("M-150-60C-138-120-112-170-78-202", c="#fff", k=11, op=.85), 270, 312)
def sari(x, y, rx, ry):
    d, u = grad("#ffdf6a", "#f2ab22", "r"); return d + el(x, y, rx, ry, u, "#b8780f", 4)
halat = lambda f: yol(f"M{f*20} 0", c="none")
y1 = sari(0, 36, 158, 154) + "".join(yol(p, c="#cc3b33", k=k_) for p, k_ in (("M0 20C-34 6-66 20-98-4M-52 14C-70 34-86 40-110 38M-70 8C-82-14-88-26-108-34", 4), ("M4 20C40 8 66 24 98 4M52 18C70 40 88 42 108 44M70 14C84-8 90-20 104-30", 4), ("M0 28C-8 60-30 76-42 108M-20 74C-6 92-4 104-8 124M4 28C14 56 34 70 48 100", 4), ("M-4 0C-14-28-34-42-44-70M4 0C12-26 30-40 42-66M-20-32C-14-50-14-60-18-78", 4)))
y1 += el(0, 14, 40, 32, "#fbe9a6", "#d9983a", 2, .9) + eg([(-20,24),(-24,4),(-10,-10),(12,-10),(22,4),(16,14),(4,8),(-4,14),(2,26),(-8,34)], "#f3b7ab", "#a8544a", 3) + el(9, 0, 4, renk="#2a2320", c="none", k=0)
y2 = sari(34, 142, 82, 72) + yol("M34 84C0 70-10 120 18 176M40 84C70 96 90 124 84 160M36 90C44 120 50 150 44 190", c="#cc3b33", k=3.5) + uzuv([(16, 58), (30, 78), (36, 92)], 11, "#efb0a4", "#a8544a", 3)
y2 += uzuv([(-46, 70), (-34, 110), (-62, 126), (-52, 148)], 13, "#f0b3a7", "#a8544a") + uzuv([(-14, 76), (0, 108), (-22, 128), (-10, 146)], 13, "#f0b3a7", "#a8544a") + "".join(cizgi(x, y, x + a, y + 13, "#a8544a", 5) for x, y in ((-52, 150), (-10, 148)) for a in (-9, 2, 11))
y2 += eg([(-84,34),(-112,-30),(-104,-96),(-70,-138),(-20,-152),(34,-140),(66,-106),(62,-66),(34,-44),(4,-38),(22,-8),(30,34),(10,70),(-30,86),(-66,74)], "#f7c9be", "#a8544a", 4.5) + el(18, -100, 30, 31, "#4a4550", "#2a2320", 4) + el(24, -104, 15, 16, "#17151a", "none", 0) + el(14, -114, 7, 6, "#fff", "none", 0) + yol("M62-94C78-90 86-80 84-72C74-66 62-68 56-70z", "#e9b45e", "#8a5a16", 3.5)
y2 += eg([(-62,-14),(-34,-22),(-6,0),(10,34),(-14,40),(-44,26)], "#f3b7ab", "#a8544a", 3.5) + yol("M-94-20C-100 0-92 24-80 40M-100-60q8 4 14 2M-102-36q8 4 14 2M-98-12q8 4 14 2M-92 12q8 2 13-2M-82 34q8 2 12-4", c="#c97a6c", k=3.5)
def tuy(P): return "".join(yol(f"M{x} {y}q{a} {b} {a*1.4:.0f} {b*2}", c="#b8841a", k=4) for x, y, a, b in P)
gv = [(-60,-196),(-128,-120),(-170,-20),(-176,80),(-140,172),(-60,222),(30,228),(110,194),(158,120),(166,30),(132,-34),(70,-60),(30,-90)]
d, u = grad("#f8d96a", "#dba632", "r"); y3 = d + eg(gv, u, "#8a5f12", 4.5)
y3 += el(34, 206, 40, 22, "#f7a81c", "#a8680c", 4) + yol("M10 200q16-10 34-6", c="#ffdf8a", k=5)
y3 += uzuv([(66, 118), (104, 150), (66, 172), (26, 164)], 15, "#eb9a3c", "#8a5316") + "".join(uzuv([(28, 164), (4, 164 + a)], 9, "#eb9a3c", "#8a5316", 2.5) for a in (-16, 0, 15)) + uzuv([(104, 84), (146, 112), (128, 146), (96, 146)], 14, "#eb9a3c", "#8a5316") + "".join(uzuv([(98, 146), (78, 146 + a)], 8, "#eb9a3c", "#8a5316", 2.5) for a in (-13, 0, 13))
d, u = grad("#fbe48c", "#e2b03c", "r"); y3 += d + eg([(-40,-218),(20,-232),(74,-206),(104,-150),(98,-90),(58,-50),(0,-50),(-48,-84),(-68,-150)], u, "#8a5f12", 4.5)
y3 += el(48, -140, 16, 18, "#1d1814", "#000", 2) + el(42, -148, 5.5, renk="#fff", c="none", k=0) + yol("M88-128L146-104L90-84Q80-104 88-128z", "#ee9a36", "#8a5316", 4) + yol("M90-106L136-104", c="#8a5316", k=3) + el(116, -116, 3, renk="#8a5316", c="none", k=0)
y3 += eg([(-110,-34),(-56,-40),(2,0),(30,62),(4,92),(-54,86),(-104,40)], "#efc556", "#8a5f12", 4) + "".join(yol(p, c="#a8741a", k=3.5) for p in ("M-72 10Q-50 30-26 24", "M-40 50Q-16 62 6 50", "M-78 44Q-56 58-34 54", "M-44 2Q-22 14-6 10")) + tuy([(-140, 70, -6, 9), (-120, 120, -4, 10), (-90, 160, 0, 10), (-50, 186, 4, 9), (-144, 10, -7, 9), (-30, 130, 5, 8), (90, 40, 6, 9), (110, 0, 7, 7), (-20, -180, -7, 8), (-36, -130, -7, 8), (10, -210, -5, 7), (60, 20, 5, 9), (-80, 116, 2, 9)])
R["P19"] = paneller([yumurta(y1), yumurta(y2), yumurta(y3)], 540, 620)

# ---------------------------------------------------------------- P22 hidra tomurcuklanması
def hidra(x, y, h, b=1, w=34, don=0, kol=None, renk="#6fb07a", koyu="#2f6144"):
    s = ""; kol = kol or [(-96,-70,-120,-20),(-70,-110,-96,-150),(-28,-120,-40,-176),(20,-118,34,-178),(66,-106,96,-146),(98,-66,122,-14)]
    for a, c, e, f in kol: t = f"M{a*.12:.0f} {-h}C{a*.5:.0f} {-h+c*.55:.0f} {a:.0f} {-h+c:.0f} {e:.0f} {-h+f:.0f}"; s += yol(t, c=koyu, k=w * .36) + yol(t, c=renk, k=w * .22)
    d, u = grad("#a9d8a4", renk, "x"); G = [(-w*.95,0),(-w*.5,-14),(-w*.42,-h*.3),(-w*.62,-h*.62),(-w*.6,-h*.9),(-w*.42,-h-10),(0,-h-20),(w*.42,-h-10),(w*.6,-h*.9),(w*.62,-h*.62),(w*.42,-h*.3),(w*.5,-14),(w*.95,0),(0,5)]
    return g(s + d + eg(G, u, koyu, 3.5) + yol(f"M{-w*.22} {-h*.88}C{-w*.3} {-h*.6} {-w*.05} {-h*.4} {-w*.1} -26", c="#d3efc9", k=5, op=.85) + el(0, -h - 16, w * .22, 4, koyu, "none", 0), x, y, b, don)
KK = [(-50,-36,-66,-8),(-30,-56,-42,-82),(0,-62,-2,-92),(30,-54,42,-78),(52,-30,64,-6)]
def su22(ic):
    q = random.Random(4); z = "".join(yol(f"M{q.randint(40,440)} {q.randint(30,500)}q14-7 28 0", c="#a9cfe0", k=3) for _ in range(10))
    bitki = uzuv([(-20, 480), (90, 452), (240, 462), (390, 444), (560, 468)], 24, "#8f9f45", "#4d5a22", 4) + "".join(g(yaprak(0, 0, 74, 0, "#9fb24e"), x, y, 1, a) for x, y, a in ((60, 456, -160), (330, 454, 164), (430, 450, 30)))
    return dik(0, 0, 540, 540, "#dfe9e4", c="none", k=0) + mikroskop_alani(270, 270, 256, z + bitki + ic, "#e6f3f6")
govde = lambda: hidra(210, 452, 210, 1.0, 50)
ek1 = eg([(228,330),(240,312),(258,308),(270,322),(266,340),(248,352),(230,352)], "#8cc68f", "#2f6144", 3.5) + yol("M226 334V350", c="#8cc68f", k=9)
R["P22"] = paneller([su22(ek1 + govde()), su22(hidra(224, 346, 92, .92, 27, 56, KK) + govde()), su22(govde() + hidra(396, 446, 104, 1.0, 28, 6, KK))], 540, 540)

# ---------------------------------------------------------------- P35 varilde sivrisinek
W, H = 1700, 940; Y = 392
s = gok(W, H, 800, "#cfe7f3", "#f2f8f2", "#a9c77e") + "".join(yol(f"M{x} 812q6-40-6-70M{x+12} 812q2-34 14-60M{x+22} 812q8-24 26-40", c="#6f9a45", k=6) for x in (90, 240, 1440, 1580))
s += golge(850, 906, 520) + yol("M330 260C270 440 270 720 340 904H1360C1430 720 1430 440 1370 260z", "#a8744a", K, 5) + yol("M392 262C340 440 340 700 398 872H1302C1360 700 1360 440 1308 262z", "#8a5c38", K, 4)
i = _id2(); d, u = grad("#a9d9ec", "#6fb0cf"); s += f'<clipPath id="{i}"><path d="M392 262C340 440 340 700 398 872H1302C1360 700 1360 440 1308 262z"/></clipPath><g clip-path="url(#{i})">' + dik(330, 260, 1040, 140, "#e9dcc6", c="none", k=0) + "".join(cizgi(x, 262, x, 400, "#cdb794", 4) for x in range(440, 1300, 110)) + d + dik(330, Y, 1040, 500, u, c="none", k=0) + "".join(yol(f"M{a} {b}q26-10 52 0t52 0", c="#fff", k=4, op=.5) for a, b in ((420, 800), (700, 740), (1130, 790), (560, 650), (1180, 640), (930, 830))) + '</g>' + yol("M392 262C340 440 340 700 398 872H1302C1360 700 1360 440 1308 262", c=K, k=4)
for y0, x0, x1 in ((330, 312, 1388), (800, 306, 1394)):
    for a, b in ((x0, 362 if y0 == 330 else 372), (1338 if y0 == 330 else 1328, x1)): s += dik(a, y0, b - a, 34, "#7b8791", 3, k=3.5) + el((a + b) / 2, y0 + 17, 5, renk="#dfe6ea", k=2)
s += cizgi(368, Y, 1332, Y, "#ffffff", 5) + cizgi(368, Y + 4, 1332, Y + 4, "#4d8fb8", 2.5)
def larva35(x, a):
    t = cizgi(0, 0, 9, 40, "#3a2c1c", 13) + cizgi(0, 0, 9, 40, "#8a6d47", 7) + yol("M-9-1L0 5L9-1", c="#3a2c1c", k=4)
    n = 9
    for j in range(n):
        k_ = j / (n - 1); X, Y_ = 10 - 5 * math.sin(k_ * 3), 50 + j * 23; w = 12 + 7 * k_; t += "".join(cizgi(X + f * w, Y_, X + f * (w + 13), Y_ + 7, "#3a2c1c", 2) for f in (-1, 1)) + el(round(X), Y_, w, 14, "#b08f60" if j % 2 else "#9c7b4e", "#3a2c1c", 3)
    t += "".join(cizgi(10 + f * 26, 252 + k_, 10 + f * 44, 258 + k_ * 1.5, "#3a2c1c", 2.5) for f in (-1, 1) for k_ in (-10, 0, 10)) + el(10, 252, 29, 25, "#8a6d47", "#3a2c1c", 3.5) + el(10, 288, 19, 17, "#6e5230", "#3a2c1c", 3.5) + el(-1, 288, 4.5, renk="#111", c="none", k=0) + el(21, 288, 4.5, renk="#111", c="none", k=0) + yol("M0 304l-8 13M6 306l-3 14M14 306l3 14M20 304l8 13", c="#3a2c1c", k=3)
    return g(t, x, Y + 2, 1, a)
def pupa35(x):
    t = uzuv([(-14, 0), (-10, 24)], 5, "#5e4a34", "#1f1812", 2) + uzuv([(18, 0), (12, 24)], 5, "#5e4a34", "#1f1812", 2)
    t += uzuv([(34, 74), (56, 116), (40, 158), (4, 170), (-18, 154)], 23, "#5a4632", "#1f1812", 3) + "".join(cizgi(a, b, c, e, "#1f1812", 3) for a, b, c, e in ((38, 108, 66, 98), (42, 130, 68, 136), (30, 148, 48, 168), (12, 156, 14, 182))) + yol("M-18 142L-40 144L-38 168L-16 166z", "#6b553d", "#1f1812", 3)
    d_, u_ = grad("#7d6448", "#453424", "r"); return g(t + d_ + el(0, 62, 44, 41, u_, "#1f1812", 4) + el(-21, 64, 8, 10, "#120d09", "none", 0) + yol("M4 34C22 52 26 78 14 98M20 34C36 50 40 70 34 88", c="#1f1812", k=3), x, Y + 2)
# yumurta salı
s += "".join(el(470 + j * 13 + (6 if k_ else 0), Y - 10 + k_ * 9 - abs(j - 5) * .4, 6.5, 13, "#3b3027", "#15100c", 2.5) for k_ in (0, 1) for j in range(11 - k_))
s += larva35(700, 13) + larva35(812, 9) + larva35(920, 12) + pupa35(1036) + pupa35(1160)
# boş pupa kılıfı (yüzeyde, yarık)
s += g(yol("M-50 8C-52-16-24-26 4-20C30-16 44-6 58-12C60 6 38 16 10 16C-14 18-40 20-50 8z", "#efe4cd", "#8a7857", 3.5) + yol("M-34-14L-18 0L-6-12L8 2L20-10", c="#8a7857", k=4), 1254, Y - 6)
# ergin sivrisinek
def sivrisinek():
    b_ = [[(4,14),(34,-26),(66,40),(74,92)], [(0,16),(16,56),(0,96),(14,128)], [(-6,16),(-26,52),(-58,86),(-60,130)], [(-10,12),(-52,2),(-86,46),(-112,52)], [(8,12),(52,2),(92,48),(104,86)], [(-12,8),(-60,-28),(-108,-6),(-132,-26)]]
    t = "".join(eg(P, c="#2f2620", k=4.5, kapali=False) for P in b_)
    t += g(yol("M0 0C-22-30-46-108-24-160C-2-172 16-120 10-60C8-30 6-10 0 0z", "#dfeaf0", "#6b7f8c", 3, .85) + yol("M-2-8C-14-60-20-110-18-146M0-20C6-70 2-110-8-140", c="#6b7f8c", k=2), -4, -12, 1, -38) + g(yol("M0 0C-22-30-46-108-24-160C-2-172 16-120 10-60C8-30 6-10 0 0z", "#eaf3f7", "#6b7f8c", 3, .85) + yol("M-2-8C-14-60-20-110-18-146M0-20C6-70 2-110-8-140", c="#6b7f8c", k=2), 4, -12, 1, -8)
    P = [(-8,-6),(-50,4),(-96,22),(-128,42),(-122,54),(-90,44),(-46,28),(-6,16)]; t += eg(P, "#7d6448", "#2f2620", 3.5) + kirp(P, "".join(cizgi(x, -20, x + 8, 70, "#d9c9a8", 6) for x in (-34, -56, -78, -100)))
    return t + el(4, 2, 24, 21, "#6b5239", "#2f2620", 3.5) + el(34, 12, 14, 14, "#4a3726", "#2f2620", 3) + el(38, 10, 7, 8, "#1a120c", "none", 0) + cizgi(44, 22, 82, 62, "#2f2620", 5) + eg([(42,2),(60,-14),(84,-12)], c="#2f2620", k=3, kapali=False) + "".join(cizgi(x, y, x + 5, y - 11, "#2f2620", 2) for x, y in ((56, -11), (66, -14), (75, -14)))
s += g(sivrisinek(), 1130, 160, .82, -14)
s += isaret("yildiz", 120, 210, 500, Y - 10, 36) + isaret("ucgen", 130, 640, 673, 590, 36) + isaret("daire", 1590, 640, 1192, Y + 62, 32) + isaret("kare", 1560, 110, 1138, 160, 32)
R["P35"] = (W, H, s)

# ---------------------------------------------------------------- P37 üç akvaryum
W, H = 1740, 700; T = 610
s = masa(W, H, T, "#a9774d", "#e4ecf3")
def akv(cx, oran):
    B, tp, L, G_ = T - 8, 190, cx - 250, 500; t = golge(cx, T + 6, 270) + dik(L, tp, G_, B - tp, "#eef6fa", 4, c="none", k=0, op=.85)
    ic = B - tp - 34; yb = B - 34 - ic * oran; d, u = grad("#a3d7ee", "#79bfde"); t += d + dik(L, yb, G_, B - yb, u, c="none", k=0, op=.85) + dik(L, yb - 5, G_, 10, "#cdeaf6", c="none", k=0) + cizgi(L, yb - 5, L + G_, yb - 5, "#5a9dc2", 2.5)
    q = random.Random(6); t += dik(L, B - 28, G_, 28, "#c9b183", c="none", k=0) + "".join(el(L + 10 + q.random() * (G_ - 20), B - 5 - q.random() * 22, q.randint(6, 11), q.randint(4, 7), q.choice(["#a89064", "#e0cda4", "#8f7850", "#d0b98a"]), "#7d6843", 1.5) for _ in range(90))
    for a, l in ((-34, 40), (-16, 62), (0, 70), (16, 60), (34, 42)): t += g(eg([(-5,0),(-6,-l*.5),(0,-l),(6,-l*.5),(5,0)], "#4f9a52", "#2a5c34", 2.5), cx + 190 + a * .4, B - 24, 1, a)
    # su yüksekliğine göre aynı altı iribaş
    alt, ust = B - 46, max(yb + 30, tp)
    K6 = [(-206, .9, 0), (-128, .25, 8), (-46, .8, -6), (28, .15, 5), (86, .85, 0), (-20, .5, -4)]
    if oran < .3: K6 = [(-204, .85, 0), (-128, .1, 0), (-96, .95, 0), (-20, .1, 0), (22, .95, 0), (92, .3, 0)]
    for x, k_, a in K6: t += g(iribas(.42, a), cx + x, alt - (alt - ust) * k_ if False else ust + (alt - ust) * k_)
    return t + dik(L, tp, G_, B - tp, "none", 4, k=6) + dik(L - 8, tp - 12, G_ + 16, 20, "#4a5560", 4, k=3) + dik(L - 8, B - 4, G_ + 16, 14, "#4a5560", 4, k=3) + cizgi(L + 20, tp + 30, L + 20, B - 60, "#fff", 9, op=.7)
s += akv(296, .9) + akv(870, .5) + akv(1444, .25)
R["P37"] = (W, H, s)

# ---------------------------------------------------------------- P46 döner karton model
W, H = 1620, 910; cx, cy, r = 810, 456, 390
s = duvar(W, H, "#3f6d62") + "".join(dik(x, y, 46, 46, "none", c="#ffffff", k=1.2, op=.13) for x in range(0, W, 46) for y in range(0, H, 46))
s += el(cx + 14, cy + 18, r + 46, renk="#000", c="none", k=0, op=.25) + el(cx, cy, r + 46, renk="#e2c08f", c="#8d6640", k=4) + el(cx, cy, r, renk="#fffef8", c="#8d6640", k=4)
renkler = ["#d3ecf6", "#c2e3f1", "#ffffff", "#e2f0d2", "#eef3d2"]
pt = lambda a, rr: (round(cx + rr * math.cos(math.radians(a)), 1), round(cy + rr * math.sin(math.radians(a)), 1))
for i, c in enumerate(renkler):
    a, b = -126 + 72 * i, -54 + 72 * i; p, q_ = pt(a, r - 3), pt(b, r - 3); s += f'<path d="M{cx} {cy}L{p[0]} {p[1]}A{r-3} {r-3} 0 0 1 {q_[0]} {q_[1]}z" fill="{c}" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>'
    s += yay_ok(cx, cy, r + 22, r + 22, b - 17, b + 17, "#a8432f", 9)
M = [pt(-90 + 72 * i, 252) for i in range(5)]
s += g(yumurtalar(1.18, False, 17), *M[0]) + g(iribas(.98, -20), M[1][0] - 60, M[1][1] + 26) + isaret("yildiz", *M[2], b=42) + g(yavru(.86, 62, -10), M[3][0], M[3][1] - 6) + g(kurbaga(.8), M[4][0] - 2, M[4][1] + 78)
d, u = grad("#ffe9a8", "#c08a1e", "r"); s += d + el(cx, cy, 24, renk=u, c="#6b4a10", k=4) + el(cx - 7, cy - 8, 6, 4, "#fff", "none", 0, .9)
R["P46"] = (W, H, s)
bas(__file__, R)
