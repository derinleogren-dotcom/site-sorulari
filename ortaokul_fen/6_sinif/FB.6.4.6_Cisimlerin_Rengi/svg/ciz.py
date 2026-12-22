import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *; from svciz import _id
R = {}
KIR, YES, MAV = "#e53935", "#35a24a", "#2563d9"
Y7 = ["#e53935", "#fb8c00", "#fdd835", "#43a047", "#5cc8f5", "#1e3fa8", "#8e24aa"]
def tara(renk="#7d8894", zemin="#d5dade", ara=16, k=4, aci=45):
    i = _id(); return (f'<pattern id="{i}" width="{ara}" height="{ara}" patternUnits="userSpaceOnUse" patternTransform="rotate({aci})"><rect width="{ara}" height="{ara}" fill="{zemin}"/><line x1="0" y1="0" x2="0" y2="{ara}" stroke="{renk}" stroke-width="{k}"/></pattern>', f"url(#{i})")
def cark(x, y, rx, ry=None, renk=Y7, don=0, k=3, c=K):
    ry = ry or rx; n = len(renk); s = ""
    f = lambda a: (round(x + rx * math.cos(a), 1), round(y + ry * math.sin(a), 1))
    for i, r in enumerate(renk):
        a, b = (math.radians(don - 90 + 360 * j / n) for j in (i, i + 1)); p, q = f(a), f(b)
        s += yol(f"M{x} {y}L{p[0]} {p[1]}A{rx} {ry} 0 0 1 {q[0]} {q[1]}z", r, c, k)
    return s
def yay_(x, y, rx, ry, a1, a2, c="#5b6b7a", k=6):
    a, b = math.radians(a1), math.radians(a2); return yol(f"M{x+rx*math.cos(a):.1f} {y+ry*math.sin(a):.1f}A{rx} {ry} 0 0 1 {x+rx*math.cos(b):.1f} {y+ry*math.sin(b):.1f}", c=c, k=k)
def beyazdisk(x, y, rx, ry=None):
    ry = ry or rx; d, u = grad("#ffffff", "#f1efe6", "r")
    return d + el(x, y, rx, ry, u) + "".join(yay_(x, y, rx * t, ry * t, a, a + 70, "#e3dfd0", 3) for t, a in ((.82, 200), (.62, 20), (.42, 250), (.72, 80)))
def fener(x, y, renk, don=0, acik=False, b=1, ters=False):
    """(x,y) = cam ağzının ortası, +x yönüne bakar."""
    s = dik(-212, -23, 158, 46, renk, 9) + yol("M-58-23L-30-37H-4V37H-30L-58 23z", renk) + dik(-210, 6, 154, 15, "#000", 6, "none", 0, .14)
    s += cizgi(-198, -13, -70, -13, "#fff", 6, op=.5) + "".join(cizgi(-196 + i * 11, -20, -196 + i * 11, 20, "#000", 3, op=.3) for i in range(5)) + dik(-122, -30, 36, 11, "#39434e", 4, k=2.5)
    s += dik(-12, -40, 13, 80, "#aab4bc", 4) + el(3, 0, 9, 35, "#fffbe0" if acik else "#7e8a95")
    return g(s, x, y, b, don)
def spot(x, y, aci, renk, kirik=False, b=1, acik=False, ry=15):
    """(x,y) asma noktası; aci=0 düz aşağı; cam ortası yerel (0,150)."""
    s = dik(-14, -14, 28, 30, "#4a5560", 4) + yol("M-52 74V28Q-52 16-40 16H40Q52 16 52 28V74", c=K, k=13) + yol("M-52 74V28Q-52 16-40 16H40Q52 16 52 28V74", c="#8b98a4", k=7)
    s += g(yol("M-30 34Q-34 24-22 22H22Q34 24 30 34L48 144H-48z", renk) + yol("M10 24H22Q34 24 30 34L48 144H20z", "#000", "none", 0, .14) + cizgi(-20, 36, -33, 130, "#fff", 6, op=.5) + "".join(cizgi(-20, 40 + i * 11, 20, 40 + i * 11, "#000", 4, op=.35) for i in range(3)) + dik(-54, 138, 108, 14, "#4a5560", 4) + el(0, 153, 48, ry, "#fffbe0" if acik else ("#aebac4" if not kirik else "#d7e0e6")) + (yol("M4 150L-4 140L-1 127M4 150L22 142L30 131M4 150L26 156L42 152M4 150L10 164L4 178M4 150L-14 160L-22 174M4 150L-18 148L-46 156M-9 144L-26 134M15 158L28 170", c="#1f2933", k=2.6) + cokgen([(4, 150), (-18, 148), (-13, 159)], "#39434e", K, 1.5) + cokgen([(4, 150), (17, 144), (20, 154)], "#39434e", K, 1.5) if kirik else ""), 0, 0, 1, aci) + el(-52, 74, 9, renk="#39434e") + el(52, 74, 9, renk="#39434e")
    return g(s, x, y, b)
def spotcam(x, y, aci, b=1, dx=0):
    a = math.radians(aci); px, py = dx, 153; return (x + b * (px * math.cos(a) - py * math.sin(a)), y + b * (px * math.sin(a) + py * math.cos(a)))
def spotaci(x, y, tx, ty): return math.degrees(math.atan2(-(tx - x), ty - y))
def kalem(x, y, L=300, don=0, renk="#f5b82e", w=26):
    """Kurşun kalem: uç (0,0), gövde +x."""
    h = w / 2; return g(yol(f"M0 0L{w*1.5} {-h}V{h}z", "#f3d9b0") + yol(f"M0 0L{w*.5} {-h*.34}V{h*.34}z", "#2b2f36") + dik(w * 1.5, -h, L - w * 2.9, w, renk) + dik(w * 1.5, h * .3, L - w * 2.9, h * .7, "#000", 0, "none", 0, .13) + cizgi(w * 1.7, -h * .35, L - w * 1.6, -h * .35, "#fff", 4, op=.55) + dik(L - w * 1.4, -h, w * .6, w, "#b8c2ca") + dik(L - w * .8, -h, w * .8, w, "#ee8f94", 5), x, y, 1, don)
def keceli(x, y, renk, don=0, L=330, kapak=True):
    """Keçeli kalem: (0,0) uç/kapak ucu, gövde +x."""
    s = dik(105, -20, L - 105, 40, "#f4f6f7", 6) + dik(L - 34, -20, 34, 40, renk, 6) + dik(130, -20, 60, 40, renk, 0) + dik(105, 6, L - 107, 12, "#000", 4, "none", 0, .1)
    s += (dik(0, -23, 112, 46, renk, 9) + dik(30, -31, 84, 11, renk, 4) + cizgi(12, -9, 98, -9, "#fff", 6, op=.5)) if kapak else (yol("M105-17L48-10V10L105 17z", "#d5dce1") + yol("M48-8L22-4Q6 0 22 4L48 8z", renk))
    return g(s, x, y, 1, don)
def makas(x, y, don=0, b=1, renk="#e0562f", aci=16):
    s = ""
    for t in (1, -1):
        h = yol("M-14-13Q60-20 215 4L-6 13z", "#d5dde3") + cizgi(10, -3, 170, 1, "#fff", 4) + yol("M0-12C-50-16-70-2-96 14L-86 32C-60 14-30 14 0 12z", renk) + f'<g transform="rotate(-18 -140 40)">' + el(-140, 40, 62, 42, renk) + el(-140, 40, 40, 23, "ZEMIN") + '</g>'
        s += f'<g transform="rotate({-aci*t}) scale(1,{t})">{h}</g>'
    return g(s + el(0, 0, 11, renk="#8b98a4"), x, y, b, don)

def elma(x, y, r, renk, yap="#4f9a45", c=K, yb=1):
    """(x,y) taban ortası."""
    s = yol("M0-150C-22-172-90-166-90-100C-90-40-52 0-22 0C-10 0-8-5 0-5C8-5 10 0 22 0C52 0 90-40 90-100C90-166 22-172 0-150z", renk, c, 4) + yol("M-62-124C-60-140-46-148-34-148", c="#fff", k=9, op=.45 if renk != SIY else .14) + yol("M-22-146Q0-130 22-146", c=c, k=3, op=.7) + yol("M0-140Q0-170 12-190", c="#5e3f27" if renk != SIY else SIY, k=8)
    return g(s + g(yol("M0 0C22-36 70-40 98-14C70 16 26 20 0 0z", yap, "#2b4f2a" if yap != SIY else "#000", 3) + yol("M4 0Q50-14 88-14M36-8L50-24M42-8L58 6M62-12L74-24", c="#2b4f2a" if yap != SIY else "#3a3a40", k=2.5), 8, -168, yb), x, y, r / 90)
SIY = "#121316"
def armut(x, y, b, renk, c=K):
    return g(yol("M-4-196C-34-196-36-156-46-128C-58-100-84-82-82-42C-80-6-44 0 0 0C44 0 80-6 82-42C84-82 58-100 46-128C36-156 34-196-4-196z", renk, c, 4) + yol("M-58-62C-58-86-40-98-34-116", c="#fff", k=9, op=.45 if renk != SIY else .14) + yol("M-2-194Q0-216 14-232", c="#5e3f27" if renk != SIY else SIY, k=8), x, y, b)
def kutu(x, y, b, renk, c=K):
    p = "#000" if renk != SIY else "#fff"; o = .16
    return g(golge(0, 3, 95) + dik(-80, -140, 160, 140, renk, 4, c, 4) + dik(-90, -170, 180, 36, renk, 5, c, 4) + dik(-14, -168, 28, 166, p, 0, "none", 0, o) + yol("M0-172C-20-222-78-218-70-188C-64-170-20-170 0-172C20-170 64-170 70-188C78-218 20-222 0-172z", renk, c, 4) + yol("M-14-178C-30-200-54-200-54-190M14-178C30-200 54-200 54-190", c=c if renk != SIY else "#3a3a40", k=3), x, y, b)
def kupa(x, y, b, renk, c=K):
    return g(golge(0, 3, 80) + yol("M62-120C120-128 124-34 58-36", c=c, k=26) + yol("M62-120C120-128 124-34 58-36", c=renk, k=18) + yol("M-68-150L-60-14Q-58 0-44 0H44Q58 0 60-14L68-150z", renk, c, 4) + el(0, -150, 68, 14, renk, c, 4) + el(0, -148, 56, 9, "#000", "none", 0, .16) + yol("M-46-122L-41-26", c="#fff", k=9, op=.6) + yol("M34-130L28-6H44Q56-4 58-20L66-130z", "#000", "none", 0, .07), x, y, b)
def lamba(x, y0, y, renk, yanik=False, b=1):
    """Tavandan sarkan lamba; y = abajur alt kenarı."""
    s = (el(0, 8, 190, 150, "#fff3b0", "none", 0, .3) + el(0, 8, 120, 95, "#fff3b0", "none", 0, .45)) if yanik else ""
    return cizgi(x, y0, x, y - 100 * b, K, 6) + g(s + el(0, 4, 30, 30, "#ffe36b" if yanik else "#dfe6ea") + dik(-14, -116, 28, 24, "#59636e", 4) + yol("M-26-96H26C40-60 84-50 96 0H-96C-84-50-40-60-26-96z", renk, K, 4) + yol("M-20-80C-32-50-64-44-74-14", c="#fff", k=7, op=.5), x, y, b)

# ---- P02
def otobus(x, y, b=1):
    s = golge(0, 2, 130) + dik(-130, -150, 260, 132, KIR, 20, k=4) + "".join(dik(-112 + j * 58, -128, 46, 48, "#cfe9f6", 6) for j in range(3)) + dik(66, -128, 50, 96, "#cfe9f6", 6) + cizgi(91, -128, 91, -32, K, 3) + dik(-128, -62, 188, 12, "#fff", c="none", k=0, op=.75) + dik(116, -46, 18, 16, "#ffe27a", 4) + dik(-136, -28, 272, 12, "#b8b8bd", 5)
    return g(s + "".join(el(w, -18, 26, renk="#39434e") + el(w, -18, 11, renk="#cfd6dc") for w in (-74, 40)), x, y, b)
def dino(x, y, b=1):
    s = golge(0, 2, 120) + "".join(yol(f"M{a} {c}l{d} {e}l{f} {h}z", "#2c7f3d", k=3) for a, c, d, e, f, h in ((-84, -158, 18, -18, 6, 34), (-68, -122, 24, -14, 0, 34), (-40, -100, 12, -28, 24, 22), (0, -108, 16, -28, 22, 28), (44, -104, 22, -24, 16, 32), (88, -86, 26, -16, 8, 32)))
    s += dik(-66, -50, 32, 48, "#2c8a40", 8) + dik(34, -56, 32, 54, "#2c8a40", 8) + yol("M-118-184C-152-192-164-162-142-150L-114-146C-102-116-106-76-90-52V-6Q-90 0-84 0H-60Q-54 0-54-6V-28C-30-20-10-20 12-30V-6Q12 0 18 0H44Q50 0 50-6V-50C86-54 116-46 156-14C140-66 104-96 44-106C0-112-36-106-56-92C-70-122-72-154-92-176C-100-184-110-186-118-184z", YES, k=4)
    return g(s + el(-118, -168, 5, renk=K) + yol("M-146-156Q-134-150-122-154", k=3) + el(-26, -72, 9, renk="#6cc77e", c="none", k=0) + el(4, -84, 7, renk="#6cc77e", c="none", k=0) + el(22, -66, 10, renk="#6cc77e", c="none", k=0), x, y, b)
def top_(x, y, r, renk, koyu):
    return golge(x, y + 2, r) + el(x, y - r, r, renk=renk, k=4) + yol(f"M{x-r*.94:.0f} {y-r*1.3:.0f}Q{x} {y-r*.75:.0f} {x+r*.94:.0f} {y-r*1.3:.0f}M{x-r*.94:.0f} {y-r*.7:.0f}Q{x} {y-r*.15:.0f} {x+r*.94:.0f} {y-r*.7:.0f}", c=koyu, k=5) + el(x - r * .38, y - r * 1.5, r * .2, r * .13, "#fff", "none", 0, .7)
def p02():
    s = dik(0, 0, 840, 620, "#f4e9d2", c="none", k=0) + "".join(cizgi(x, 0, x, 540, "#eadcbd", 10) for x in range(30, 840, 60)) + dik(0, 540, 840, 80, "#b98a5e") + dik(0, 526, 840, 16, "#fff", k=2)
    s += dik(560, 60, 220, 220, "#8a5f3c", 4) + dik(574, 74, 192, 192, "#1e2a52") + yildizlar(192, 192, 14, 3).replace("<circle", "<circle").join(['<g transform="translate(574,74)">', "</g>"]) + cizgi(670, 74, 670, 266, "#8a5f3c", 9) + cizgi(574, 170, 766, 170, "#8a5f3c", 9) + dik(540, 278, 260, 16, "#a9744a", 4)
    s += dik(545, 30, 250, 34, "#a7b3bc", 6) + "".join(cizgi(552, y, 788, y, "#7b8791", 3) for y in (41, 52))
    s += lamba(300, 0, 125, "#7aa7a0", True, .9)
    s += dik(70, 440, 700, 22, "#a9744a", 3) + dik(84, 462, 22, 130, "#8a5f3c") + dik(734, 462, 22, 130, "#8a5f3c") + dik(106, 520, 628, 14, "#a9744a") + "".join(dik(130 + j * 40, 520 - q, 34, q, r) for j, (q, r) in enumerate(((50, "#b7a78c"), (44, "#8f9aa3"), (52, "#cdbb9a"), (46, "#a39788")))) + dik(430, 474, 250, 46, "#cdbb9a", 6) + dik(530, 488, 50, 12, "#8a5f3c", 6)
    return s + otobus(195, 440, .86) + dino(458, 440, .85) + top_(684, 440, 66, MAV, "#1b4aa8")
R["P02"] = paneller([p02(), dik(0, 0, 840, 620, "#000", c="none", k=0)], 840, 620)

# ---- P04 çiçekler
def lale(x, y, b=1): return g(yol("M0 0C-54-6-62-58-54-112L-28-78L0-122L28-78L54-112C62-58 54-6 0 0z", KIR) + yol("M0-122C34-84 34-30 0 0C-34-30-34-84 0-122z", "#f0544f") + yol("M-10-86Q-20-56-10-30", c="#fff", k=5, op=.5), x, y, b)
def papatya(x, y, b=1): return g("".join(g(yol("M0-12C-19-30-17-66 0-72C17-66 19-30 0-12z", "#ffffff", "#8b98a4", 2.5), 0, 0, 1, a) for a in range(0, 360, 30)) + el(0, 0, 20, renk="#ffffff", c="#8b98a4") + "".join(el(8 * math.cos(q), 8 * math.sin(q), 2.4, renk="#c3cbd2", c="none", k=0) for q in range(6)), x, y - 50, b)
def peygamber(x, y, b=1): return g(yol("M-16 6Q-24-26-10-36H10Q24-26 16 6Q0 16-16 6z", "#4c8b47") + yol("M-14-12L0-22L14-12M-16 0L0-10L16 0", c="#2f6233", k=2.5) + "".join(g(yol("M-6 0L-24-58L-12-50L-7-70L0-54L7-70L12-50L24-58L6 0z", MAV, "#173e94", 2.5), 0, -34, 1, a) for a in (-100, 100, -64, 64, -32, 32, 0)) + "".join(g(yol("M-4 0L-9-30L0-24L9-30L4 0z", "#1c4bb0", "#173e94", 2), 0, -36, 1, a) for a in (-70, -35, 0, 35, 70)), x, y, b)
def p04():
    W, H = 1800, 860; s = gok(W, H, 560, "#a9d8f3", "#eef8fc", "#8fc26d") + bulut(250, 110, 1.0) + bulut(1450, 90, .8)
    s += dik(588, 150, 24, 520, "#59636e") + yol("M600 190V130", c="#59636e", k=16) + g(yol("M-70-60H50L86-84V84L50 60H-70Q-92 40-92 0Q-92-40-70-60z", "#6b7782", k=4) + "".join(cizgi(-60 + j * 18, -46, -60 + j * 18, 46, "#39434e", 5) for j in range(4)) + el(88, 0, 20, 86, "#c3ccd3", k=4) + yol("M80-50Q74-20 76 10", c="#fff", k=6), 596, 104, .92, 40)
    s += el(900, 742, 880, 104, "#9aa3aa", k=4) + el(900, 726, 850, 92, "#6d4c36", k=3) + "".join(yol(f"M{900+870*math.cos(a):.0f} {742+100*math.sin(a):.0f}l{10*math.cos(a):.0f} {24*abs(math.sin(a))+6:.0f}", c="#6b7782", k=4) for a in [j * math.pi / 22 for j in range(1, 22)])
    P = [(-190, 380, 712), (-95, 310, 770), (0, 400, 720), (95, 320, 772), (190, 375, 714)]
    for cx, f, br in ((310, lale, 1.05), (900, papatya, 1.12), (1490, peygamber, 1.15)):
        for dx, h, y in P:
            x = cx + dx; t = y - h; s += yol(f"M{x} {y}Q{x+10} {y-h/2} {x} {t}", c="#2f6233", k=13) + yol(f"M{x} {y}Q{x+10} {y-h/2} {x} {t}", c="#4f9a45", k=7)
            if f is lale: s += yol(f"M{x} {y}C{x-60} {y-60} {x-56} {y-150} {x-38} {y-190}C{x-24} {y-130} {x-14} {y-60} {x} {y}C{x+50} {y-50} {x+54} {y-110} {x+44} {y-150}C{x+24} {y-110} {x+10} {y-60} {x} {y}z", "#5fa653", "#2f6233")
            elif f is papatya: s += yaprak(x + 3, y - 40, 74, 58) + yaprak(x + 3, y - 80, 66, -58) + yaprak(x + 4, y - 130, 54, 52)
            else: s += "".join(yol(f"M{x+3} {y-q}Q{x+d*22} {y-q-34} {x+d*30} {y-q-86}Q{x+d*8} {y-q-46} {x+3} {y-q}z", "#5fa653", "#2f6233", 2.5) for q, d in ((20, 1), (60, -1), (105, 1), (145, -1)))
            s += f(x, t, br)
    return W, H, s
R["P04"] = p04()

# ---- P06 levha
def p06():
    W, H = 1700, 880; s = dik(0, 0, W, H, "#dfe9ee", c="none", k=0) + dik(0, 770, W, 110, "#b9c0c4", c="none", k=0) + dik(0, 770, W, 22, "#d7dcdf") + "".join(cizgi(x, 792, x - 30, 880, "#98a2a8", 3) for x in range(80, 1800, 190))
    x, y, r = 540, 325, 292; s += golge(x, 800, 90) + dik(x - 17, 560, 34, 240, "#8b98a4") + cizgi(x - 7, 560, x - 7, 796, "#fff", 6, op=.5) + el(x, y, r, renk="#c9d0d5", k=4) + el(x, y, r - 11, renk=KIR, c=K, k=3) + dik(x - 215, y - 47, 430, 94, "#ffffff", 5) + yay_(x, y, r - 38, r - 38, 200, 245, "#fff", 9).replace('opacity="1"', 'opacity=".45"')
    x = 1420; s += golge(x, 800, 80) + dik(x - 13, 150, 26, 650, "#7b8791") + dik(x - 34, 730, 68, 70, "#59636e", 5) + yol(f"M{x} 160Q{x} 96 {x-90} 96H{x-150}", c=K, k=26) + yol(f"M{x} 160Q{x} 96 {x-90} 96H{x-150}", c="#7b8791", k=19)
    lx = x - 290; s += yol(f"M{lx+150} 78C{lx+60} 48 {lx-90} 62 {lx-140} 150H{lx+150}z", YES, k=4) + yol(f"M{lx-104} 130C{lx-70} 94 {lx-10} 82 {lx+60} 82", c="#fff", k=8, op=.5) + yol(f"M{lx-122} 152C{lx-90} 206 {lx+90} 206 {lx+122} 152z", "#cfd8de", k=4) + yol(f"M{lx-84} 166Q{lx-40} 184 {lx+10} 184", c="#fff", k=6) + dik(lx - 146, 142, 302, 16, "#2a7d3a", 5)
    return W, H, s
R["P06"] = p06()

# ---- P07 raf
def p07(i):
    ren = ("#ffffff", KIR, "#5fb74e", MAV) if i == 1 else (KIR, KIR, SIY, SIY); c = K if i == 1 else "#050506"
    W, H = 860, 560; s = dik(0, 0, W, H, "#d9e2e6" if i == 1 else "#838087", c="none", k=0) + "".join(cizgi(0, y, W, y, "#c4cfd5" if i == 1 else "#747178", 3) for y in range(70, 460, 78)) + "".join(cizgi(x, y0, x, y0 + 78, "#c4cfd5" if i == 1 else "#747178", 3) for q, y0 in enumerate(range(-8, 440, 78)) for x in range(60 + 70 * (q % 2), 860, 140))
    s += (lamba(430, 0, 112, "#8b98a4", True, .75) if i == 1 else cizgi(430, 0, 430, 60, "#1a1a1d", 7).replace("60", "64"))
    s += dik(20, 462, 820, 28, "#b98a5e" if i == 1 else "#3d3033", 4, k=4) + yol("M90 490V540H130L150 490zM770 490V540H730L710 490z", "#8a5f3c" if i == 1 else "#2b2225", k=3)
    lf = "#4f9a45" if i == 1 else SIY
    return s + kupa(98, 462, 1.05, ren[0], c) + golge(334, 463, 80) + elma(334, 462, 88, ren[1], lf, c, .7) + golge(540, 463, 80) + armut(540, 462, 1.02, ren[2], c) + kutu(740, 462, .98, ren[3], c)
R["P07"] = paneller([p07(1), p07(2)], 860, 560)

# ---- P10 kart
def p10():
    W, H = 1700, 900; s = dik(0, 0, W, H, "#c4ccd1", c="none", k=0) + "".join(yol(f"M0 {y}Q500 {y+14} 1700 {y-8}", c="#b4bdc3", k=3) for y in range(60, 900, 120))
    s += dik(172, 74, 1380, 580, "#000", 10, "none", 0, .18) + dik(150, 50, 1400, 580, "#ffffff", 10, k=4)
    p = [(490 + (205 if j % 2 == 0 else 84) * math.sin(j * math.pi / 5), 350 - (205 if j % 2 == 0 else 84) * math.cos(j * math.pi / 5)) for j in range(10)]
    s += cokgen([(round(a), round(b)) for a, b in p], KIR, k=4) + cokgen([(1210, 160), (1395, 492), (1025, 492)], YES, k=4)
    return W, H, s + g(dik(-300, -30, 310, 60, "#000", 20, "none", 0, .16), 1120, 780) + fener(1110, 762, KIR, -4, False, 1.75)
R["P10"] = p10()

# ---- P15 düzenek
def p15():
    W, H = 1700, 920; s = dik(0, 0, W, H, "#e8e4d6", c="none", k=0) + dik(0, 640, W, 280, "#a9744a", c=K) + "".join(cizgi(0, y, W, y, "#8a5f3c", 3) for y in (720, 820)) + dik(0, 640, W, 12, "#fff", c="none", k=0, op=.3)
    # pencere
    s += dik(1120, 60, 440, 480, "#f7f7f2", 5, k=4) + dik(1146, 86, 388, 428, "#a9dcf6") + gunes(1450, 170, 42) + bulut(1260, 330, .8) + cizgi(1340, 86, 1340, 514, "#f7f7f2", 18) + cizgi(1146, 300, 1534, 300, "#f7f7f2", 18) + dik(1090, 536, 500, 24, "#f7f7f2", 4)
    s += dik(1040, 28, 600, 16, "#8a5f3c", 7)
    for m in (0, 1):
        p = yol("M1056 44H1150C1146 200 1130 380 1140 600H1050C1060 400 1050 200 1056 44z", "#5f86a8") + "".join(yol(f"M{x} 48C{x-6} 220 {x-4} 400 {x-6} 596", c="#41637f", k=4) for x in (1082, 1106, 1128)); s += p if m == 0 else ayna(p, 1340)
    s += lamba(420, 0, 150, "#c9a25a", True, 1.1)
    # kutu: önü açık
    X0, X1, Y0, Y1 = 560, 1080, 330, 800
    s += golge(820, Y1 + 6, 330, .25) + dik(X0, Y0, X1 - X0, Y1 - Y0, "#26292f", 4, k=5) + cokgen([(X0 + 14, Y0 + 14), (X1 - 14, Y0 + 14), (X1 - 78, Y0 + 70), (X0 + 78, Y0 + 70)], "#33373e", k=2) + cokgen([(X0 + 14, Y0 + 14), (X0 + 78, Y0 + 70), (X0 + 78, Y1 - 100), (X0 + 14, Y1 - 14)], "#3a3f47", k=2) + cokgen([(X1 - 14, Y0 + 14), (X1 - 78, Y0 + 70), (X1 - 78, Y1 - 100), (X1 - 14, Y1 - 14)], "#30343b", k=2) + cokgen([(X0 + 14, Y1 - 14), (X1 - 14, Y1 - 14), (X1 - 78, Y1 - 100), (X0 + 78, Y1 - 100)], "#4c525b", k=2) + dik(X0 + 78, Y0 + 70, X1 - X0 - 156, Y1 - Y0 - 170, "#1b1d21", k=2)
    s += cokgen([(X0, Y0), (X1, Y0), (X1 + 46, Y0 - 44), (X0 - 46, Y0 - 44)], "#3a3f47", k=4)
    bx, by = 830, 655; s += el(bx, by + 92, 92, 14, "#000", "none", 0, .45)
    lx, ly = 420, 760; t = math.atan2(by - ly, bx - lx); nx, ny = -math.sin(t) * 44, math.cos(t) * 44
    s += cokgen([(lx + nx, ly + ny), (lx - nx, ly - ny), (bx - 30, by - 80), (bx - 20, by + 86)], "#4ade6a", "none", 0, .38)
    d, u = grad("#ff8a80", "#d32f2f", "r", KIR); s += d + el(bx, by, 88, renk=u, k=4)
    for j in range(6):
        ex, ey = bx + 20 + j * 15, by - 88 + j * 20; q = (1210 + j * 26 - ex); s += ok(ex + 420, ey - 330, ex, ey, "#e0a100", 9, uc=24) + cizgi(ex + 420, ey - 330, ex + 24, ey - 19, "#ffe98a", 4)
    return W, H, s + golge(lx - 130, ly + 90, 170) + fener(lx, ly, YES, math.degrees(t), True, 1.35)
R["P15"] = p15()

# ---- P18 piyano
def p18():
    W, H = 1750, 940; s = dik(0, 0, W, H, "#dbe7ee", c="none", k=0) + dik(40, 370, 1670, 560, "#5a3b2a", 14, k=5) + dik(70, 390, 1610, 22, "#a83232", k=2); X, w, Y, Hh = 87, 225, 412, 488
    s += "".join(dik(X + j * w, Y, w, Hh, "#fdfdf9", 8, k=4) + dik(X + j * w + 10, Y + Hh - 22, w - 20, 12, "#000", 5, "none", 0, .08) for j in range(7))
    for j in (1, 2, 4, 5, 6): x = X + j * w; s += dik(x - 70, Y, 150, 300, "#000", 8, "none", 0, .15) + dik(x - 72, Y, 144, 292, "#1d2025", 8, k=4) + dik(x - 56, Y + 6, 112, 254, "#30343b", 6, "none", 0) + cizgi(x - 44, Y + 18, x - 44, Y + 238, "#5a606a", 5)
    def demet(hx, hy, dx, dy, n, kk=6):
        q = ""
        for j in range(kk): a = hx + (j - (kk - 1) / 2) * 21; q += ok(a - dx, hy - dy, a, hy, "#e08600", 6, uc=21)
        for j in ([2.5] if n == 1 else range(n)): a = hx + (j - (kk - 1) / 2) * 21; q += ok(a, hy, a + dx, hy - dy, "#e08600", 6, uc=21)
        return q
    s += demet(X + 1.5 * w, 815, 260, 770, 6) + demet(X + 5 * w, 600, 270, 555, 1)
    return W, H, s
R["P18"] = p18()

# ---- P21 pelerinler
def pelerin(x, y, renk):
    k = "#000"; s = yol("M0-4V-64Q0-88 18-84Q34-78 24-62", c=K, k=7)
    s += yol("M-58 78C-84-46 84-46 58 78Q0 112-58 78z", renk, k=4) + yol("M-34 74C-48-6 48-6 34 74Q0 92-34 74z", k, K, 3, .45)
    s += yol("M-56 74C-104 92-126 128-134 190L-160 540Q-120 562-80 544T0 548T80 544Q120 562 160 540L134 190C126 128 104 92 56 74Q0 116-56 74z", renk, k=4)
    s += "".join(yol(d, c=k, k=5, op=.2) for d in ("M-104 200C-108 330-118 440-116 536", "M-62 170C-60 330-70 440-64 536", "M104 200C108 330 118 440 116 536", "M62 170C60 330 70 440 64 536")) + yol("M0 100V546", c=K, k=3) + yol("M118 150L134 190L160 540Q120 562 100 548z", k, "none", 0, .08)
    return g(s + el(0, 108, 13, renk="#d9b25a"), x, y)
def p21():
    W, H = 1850, 860; s = dik(0, 0, W, H, "#ead9c6", c="none", k=0) + dik(0, 740, W, 120, "#9c6b3f") + "".join(cizgi(x, 740, x - 40, 860, "#7d5232", 3) for x in range(80, 1900, 150))
    s += "".join(cizgi(x, 772, x, 92, K, 24) + cizgi(x, 770, x, 94, "#aab4bc", 16) + dik(x - 70, 760, 140, 20, "#59636e", 9) for x in (30 + 26, 1590)) + cizgi(40, 100, 1606, 100, K, 26) + cizgi(42, 100, 1604, 100, "#aab4bc", 18)
    for x, c in zip((240, 630, 1020, 1400), (KIR, YES, "#ffffff", MAV)): s += golge(x, 790, 130, .12) + pelerin(x, 186, c)
    s += yol("M1650 190H1850V812C1820 826 1800 800 1770 814S1710 802 1690 814S1660 806 1648 812C1660 600 1642 380 1650 190z", "#17181c", k=4) + "".join(yol(f"M{x} 200C{x-8} 400 {x+8} 600 {x-2} 804", c="#3b3e46", k=5) for x in (1682, 1718, 1756, 1794, 1830)) + dik(1630, 176, 220, 20, "#8a5f3c", 5)
    s += dik(1600, 0, 250, 14, "#59636e", 3) + spot(1735, 14, 12, YES, False, 1.0, False, 18)
    return W, H, s
R["P21"] = p21()

# ---- P23 natürmort
def masalambasi(x, y, renk, b=1):
    s = golge(0, 2, 90) + yol("M-80 0Q-78-26-24-30H24Q78-26 80 0z", "#59636e", k=4) + yol("M0-28L-52-190L20-330", c=K, k=19) + yol("M0-28L-52-190L20-330", c="#aab4bc", k=12) + el(-52, -190, 13, renk="#59636e")
    return g(s + g(el(0, 78, 26, 28, "#dfe6ea") + dik(-20, -34, 40, 30, "#59636e", 5) + yol("M-28-8H28C38 30 74 44 88 84H-88C-74 44-38 30-28-8z", renk, K, 4) + yol("M-24 10C-34 40-60 50-68 72", c="#fff", k=7, op=.55), 24, -330, 1, -12), x, y, b)
def p23():
    W, H = 1700, 900; s = dik(0, 0, W, H, "#cfe0da", c="none", k=0) + dik(0, 430, W, 470, "#c99a6b", c=K) + "".join(yol(f"M0 {y}Q600 {y+10} 1700 {y-6}", c="#b2845a", k=3) for y in (470, 505, 560, 640))
    for x, c in zip((220, 545, 1155, 1480), ("#ffffff", KIR, YES, MAV)): s += masalambasi(x, 510, c, 1.05)
    s += cokgen([(330, 560), (1370, 560), (1640, 900), (60, 900)], "#1b1c20", k=4) + "".join(yol(d, c="#3b3e46", k=4) for d in ("M420 580Q380 720 260 890", "M1280 580Q1330 720 1450 890", "M560 850Q760 880 900 868"))
    x, y = 850, 850; s += el(x, y, 210, 24, "#000", "none", 0, .5) + el(x, 640, 262, 46, "#1d4eb0", k=4) + elma(x, 760, 158, KIR, "#4caf45", K, 1.05)
    s += yol(f"M{x-262} 640C{x-250} 770 {x-150} 838 {x-96} 842L{x-90} 862H{x+90}L{x+96} 842C{x+150} 838 {x+250} 770 {x+262} 640A262 46 0 0 1 {x-262} 640z", MAV, k=4) + yol(f"M{x-218} 706C{x-200} 760 {x-160} 798 {x-124} 812", c="#fff", k=11, op=.5) + yol(f"M{x+262} 640C{x+250} 770 {x+150} 838 {x+96} 842C{x+160} 790 {x+190} 730 {x+196} 670z", "#000", "none", 0, .12)
    return W, H, s
R["P23"] = p23()

# ---- P27 oyun tahtası
def p27():
    W, H = 1650, 900; s = dik(0, 0, W, H, "#7fa39a", c="none", k=0) + "".join(cizgi(x, 0, x, H, "#739890", 18) for x in range(20, 1650, 60)); q, X, Y = 196, 433, 58
    s += dik(X - 18, Y - 10, 4 * q + 60, 4 * q + 60, "#000", 10, "none", 0, .2) + dik(X - 34, Y - 34, 4 * q + 68, 4 * q + 68, "#9c6b3f", 10, k=5)
    s += "".join(dik(X + b * q, Y + a * q, q, q, "#1e2025" if (a + b) % 2 == 0 else "#fbfaf5", k=2) for a in range(4) for b in range(4))
    for a, b, c in ((0, 0, KIR), (2, 2, KIR), (1, 3, "#ffffff"), (0, 3, KIR), (2, 1, "#ffffff"), (3, 0, "#ffffff")):
        x, y = X + (b + .5) * q, Y + (a + .5) * q; o = "#8b98a4" if (a + b) % 2 == 0 else K
        s += el(x + 5, y + 8, 76, renk="#000", c="none", k=0, op=.25) + el(x, y, 76, renk=c, c=o, k=4) + el(x, y, 58, renk="none", c="#000", k=3, op=.3) + el(x, y, 36, renk="none", c="#000", k=3, op=.3) + yay_(x, y, 66, 66, 200, 250, "#fff", 5)
    s += g(dik(-398, -42, 390, 84, "#000", 18, "none", 0, .18), 1454, 304, 1, -82) + fener(1440, 290, KIR, -82, False, 1.9)
    x, y = 205, 330; s += el(x + 10, y + 14, 126, renk="#000", c="none", k=0, op=.18) + dik(x - 158, y - 22, 70, 44, "#e7d9b8", 18, k=4) + el(x, y, 122, renk="#e7d9b8", k=4) + el(x, y, 104, renk="#a9652f") + yay_(x, y, 84, 84, 200, 250, "#d59a5e", 7)
    return W, H, s
R["P27"] = p27()

# ---- P28 defterler
def p28(i):
    W, H = 840, 620; s = dik(0, 0, W, H, "#d3ab7c", c="none", k=0) + "".join(yol(f"M0 {y}Q300 {y-14} 840 {y+6}", c="#bd9365", k=3) for y in range(40, 620, 84)) + el(400, 300, 520, 380, "#fff6cf", "none", 0, .28) + el(400, 300, 340, 250, "#fff6cf", "none", 0, .3)
    pg, ln = ("#ffffff", "#cfd8de") if i == 1 else ("#131417", "#131417")
    s += dik(92, 62, 560, 530, "#000", 14, "none", 0, .2) + dik(70, 40, 562, 536, "#3d6f8f", 14, k=4) + dik(82, 58, 538, 508, pg, 6, k=3)
    s += "".join(el(110 + j * 34.5, 74, 7, renk="#59636e", c=K, k=2) + yol(f"M{110+j*34.5} 74C{96+j*34.5} 50 {100+j*34.5} 24 {112+j*34.5} 28", c="#cfd6dc" if i == 2 else "#6b7782", k=5) for j in range(15))
    if i == 1:
        r = random.Random(5)
        for a in range(5):
            y = 160 + a * 84; x = 125; d = ""; son = (600, 540, 600, 570, 420)[a]
            while x < son:
                n = r.randint(3, 6)
                if x + n * 22 > min(son + 10, 600): break
                d += f"M{x} {y}"
                for _ in range(n): h = r.choice([22, 26, 44, 24]); d += f"q6 {-h} 12 {-h//2}t10 {h//2}"; x += 22
                x += 22
            s += cizgi(105, y + 14, 600, y + 14, "#cbd9e2", 2) + yol(d, c="#17181c", k=5)
    pen = dik(-24, -20, 48, 270, "#1b1d21", 14, k=4) + dik(-24, -30, 48, 100, "#2b2f36", 10, k=4) + dik(20, -26, 11, 84, "#8b98a4", 4) + dik(-24, 62, 48, 12, "#aab4bc", 2) + yol("M-22 246L-6 292H6L22 246z", "#aab4bc") + yol("M-6 290L0 308L6 290z", "#17181c") + cizgi(-11, 90, -11, 232, "#fff", 6, op=.35)
    return s + g(dik(-20, -24, 52, 320, "#000", 14, "none", 0, .18), 742, 176, 1, 9) + g(pen, 734, 166, 1, 9)
R["P28"] = paneller([p28(1), p28(2)], 840, 620)

# ---- P34 dondurma
def p34():
    W, H = 1700, 940; s = dik(0, 0, W, H, "#e6eef2", c="none", k=0) + "".join(dik(x, 0, 85, H, "#dce6eb", c="none", k=0) for x in range(0, 1700, 170))
    s += "".join(yol(f"M{x} 0H{x+100}V74Q{x+50} 122 {x} 74z", "#fbf3df" if j % 2 else "#a98765") for j, x in enumerate(range(0, 1700, 100)))
    s += dik(0, 760, W, 180, "#b98a5e", k=4) + dik(0, 740, W, 34, "#d3a878", 4, k=4) + "".join(dik(x, 800, 360, 110, "#c79a6c", 8) for x in (50, 460, 880, 1290))
    s += "".join(dik(x, 610, 26, 132, "#aab4bc", 4) for x in (110, 550, 1124, 1564))
    s += dik(60, 210, 1580, 532, "#d3ebf6", 10, "#6b8796", 5, .55)
    def kulah(x, renk, golg):
        i = _id(); c = f"M{x-72} 478L{x} 728L{x+72} 478z"
        q = yol(c, "#e3b06b", k=4) + f'<clipPath id="{i}"><path d="{c}"/></clipPath><g clip-path="url(#{i})">' + "".join(cizgi(x - 160 + j * 30, 470, x - 60 + j * 30, 740, "#b67f3c", 4) + cizgi(x + 160 - j * 30, 470, x + 60 - j * 30, 740, "#b67f3c", 4) for j in range(9)) + '</g>'
        top = yol(f"M{x-116} 470C{x-150} 300 {x-70} 230 {x} 230S{x+150} 300 {x+116} 470C{x+110} 506 {x+76} 500 {x+64} 482C{x+48} 512 {x+18} 510 {x+4} 486C{x-14} 514 {x-46} 508 {x-56} 484C{x-76} 504 {x-112} 500 {x-116} 470z", renk, k=4)
        return q + top + yol(f"M{x-84} 350Q{x-70} 286 {x-20} 268", c="#fff" if renk != "#ffffff" else "#dfe5e8", k=13, op=.6) + "".join(yol(f"M{x+a} {b}q16 12 34 2", c="#000", k=5, op=.13) for a, b in ((20, 320), (-60, 400), (44, 400), (-10, 440)))
    for x, c in ((283, "#ffffff"), (850, KIR), (1417, "#4fae4a")): s += kulah(x, c, 0) + f'<path d="M{x-58} 600A58 14 0 0 0 {x+58} 600" fill="none" stroke="{K}" stroke-width="5"/>'
    s += "".join(dik(a, 598, b - a, 30, "#cfd6dc", 5, k=4) for a, b in ((90, 1610),))
    s += cizgi(500, 560, 660, 330, "#fff", 16, op=.6) + cizgi(560, 570, 690, 384, "#fff", 8, op=.6) + cizgi(1500, 700, 1610, 560, "#fff", 12, op=.5)
    return W, H, s + lamba(570, 0, 190, YES, False, 1.15)
R["P34"] = p34()

# ---- P36 deniz feneri
def p36():
    W, H = 1750, 960; s = gok(W, H, 660, "#4b5b8f", "#f3b48c", "#3f6d8c") + "".join(yol(f"M{x} {y}q22-12 44 0t44 0", c="#7fa9c0", k=4) for x, y in ((40, 710), (150, 760), (60, 830), (880, 700), (1030, 690), (1200, 716), (1420, 696), (1600, 720)))
    s += yol("M160 960C190 860 280 838 330 800C420 770 700 762 800 806C900 836 1010 800 1130 806C1330 812 1500 790 1750 800V960z", "#7d7568", k=4) + "".join(yol(d, c="#5d564b", k=4) for d in ("M260 900Q330 860 400 876", "M700 850Q780 846 830 880", "M980 870Q1100 850 1200 872", "M1380 860Q1500 846 1640 868", "M470 910Q560 890 660 916"))
    x, y0, y1, a0, a1 = 520, 806, 296, 150, 92; f = lambda t: a0 + (a1 - a0) * t
    for j in range(6):
        t, u = j / 6, (j + 1) / 6; ya, yb = y0 + (y1 - y0) * t, y0 + (y1 - y0) * u
        s += yol(f"M{x-f(t):.0f} {ya:.0f}Q{x} {ya+26:.0f} {x+f(t):.0f} {ya:.0f}L{x+f(u):.0f} {yb:.0f}Q{x} {yb+26:.0f} {x-f(u):.0f} {yb:.0f}z", KIR if j % 2 == 0 else "#ffffff", k=4)
    s += cokgen([(x + 60, y1 + 14), (x + a1, y1), (x + a0, y0), (x + 96, y0 + 18)], "#000", "none", 0, .1)
    s += dik(x - 122, 270, 244, 28, "#59636e", 5, k=4) + dik(x - 66, 150, 132, 120, "#8fa3b1", 4, k=4) + "".join(cizgi(q, 150, q, 270, K, 4) for q in (x - 22, x + 22)) + el(x, 218, 16, 24, "#6b7782") + yol(f"M{x-84} 152Q{x} 40 {x+84} 152z", "#59636e", k=4) + cizgi(x, 88, x, 44, K, 7) + el(x, 44, 9, renk="#59636e") + "".join(cizgi(q, 270, q, 224, K, 5) for q in (x - 116, x - 90, x + 90, x + 116)) + cizgi(x - 118, 226, x - 66, 226, K, 5) + cizgi(x + 66, 226, x + 118, 226, K, 5)
    def proj(x, y, renk):
        q = golge(x, y + 4, 130, .25) + yol(f"M{x-110} {y}H{x+110}V{y-20}H{x-110}z", "#4a5560", k=4) + yol(f"M{x-84} {y-20}V{y-170}M{x+84} {y-20}V{y-170}", c=K, k=22) + yol(f"M{x-84} {y-20}V{y-170}M{x+84} {y-20}V{y-170}", c="#8b98a4", k=14)
        b = yol("M20-112H84Q130-60 130 0Q130 60 84 112H20z", "#6b7782", k=4) + "".join(cizgi(62 + j * 17, -88 + j * 12, 62 + j * 17, 88 - j * 12, "#39434e", 5) for j in range(3)) + el(16, 0, 60, 122, renk, k=4) + el(12, 0, 42, 94, "#c6d0d7", k=4) + yol("M-8-50Q-20-20-14 14", c="#fff", k=7)
        return q + g(b, x - 26, y - 190, 1, 24) + el(x + 84, y - 172, 13, renk="#39434e")
    return W, H, s + proj(1130, 850, KIR) + proj(1500, 860, MAV)
R["P36"] = p36()

# ---- P38 kutu, fenerler, küpler
def p38():
    W, H = 1850, 860; s = dik(0, 0, W, 250, "#e9eff2", c="none", k=0) + dik(0, 250, W, 610, "#c99a6b") + "".join(yol(f"M0 {y}Q700 {y+14} 1850 {y-8}", c="#b2845a", k=3) for y in (300, 390, 500, 630, 770))
    # kutu
    s += cokgen([(60, 760), (560, 780), (700, 640), (660, 640)], "#000", "none", 0, .16) + dik(70, 440, 460, 320, "#d9b27c", k=4) + cokgen([(530, 440), (650, 320), (650, 630), (530, 760)], "#b98f5b", k=4)
    s += cokgen([(54, 400), (546, 400), (672, 276), (180, 276)], "#efd3a4", k=4) + dik(54, 400, 492, 62, "#e6c48e", k=4) + cokgen([(546, 400), (672, 276), (672, 336), (546, 462)], "#c79d67", k=4)
    s += el(362, 338, 84, 34, "#2b2420", k=4) + yol("M282 346A84 34 0 0 0 442 346", c="#a97f4b", k=5) + el(300, 620, 24, renk="#2b2420", k=4)
    # fenerler
    for x, c in zip((785, 950, 1115), (KIR, YES, MAV)): s += golge(x, 704, 60, .25) + fener(x, 342, c, -90, False, 1.68)
    for x, y, c, u, v in ((1235, 760, "#ffffff", "#ffffff", "#dfe4e7"), (1435, 760, KIR, "#f2655f", "#b92c28"), (1635, 760, "#1d1f24", "#3a3e46", "#0d0e10")):
        s += cokgen([(x, y), (x + 140, y), (x + 200, y - 52), (x + 190, y + 10), (x + 140, y + 18), (x, y + 14)], "#000", "none", 0, .14) + dik(x, y - 140, 140, 140, c, k=4, c="#5a6068" if c == "#1d1f24" else K) + cokgen([(x, y - 140), (x + 140, y - 140), (x + 188, y - 190), (x + 48, y - 190)], u, "#5a6068" if c == "#1d1f24" else K, 4) + cokgen([(x + 140, y - 140), (x + 188, y - 190), (x + 188, y - 50), (x + 140, y)], v, "#5a6068" if c == "#1d1f24" else K, 4)
    return W, H - 110, g(s, 0, -110)
R["P38"] = p38()

# ---- P40 kelebekler
def guve(x, y, b, don, renk, ciz, ic):
    q = ""
    for t in (1, -1):
        q += f'<g transform="scale({t},1)">' + yol("M6 10C40 14 92 40 88 84C84 108 58 104 44 92C24 76 10 50 5 34z", renk, ciz) + yol("M5-14C40-60 110-92 150-78C158-50 130 4 96 24C64 40 24 30 5 14z", renk, ciz) + yol("M20-14C60-28 100-50 140-66M24 0C64-8 96-24 128-34M26 12C56 14 84 8 108 2M22 32C44 50 60 70 70 92", c=ic, k=2.5) + yol("M132-28C118-6 104 8 92 14", c=ic, k=5) + el(74, -30, 8, renk=ic, c="none", k=0) + yol("M4-40C14-66 30-78 46-84", c=ciz, k=3) + '</g>'
    return g(q + el(0, 20, 11, 42, renk, ciz) + el(0, -20, 12, 18, renk, ciz) + el(0, -40, 9, 9, renk, ciz) + cizgi(-9, 10, 9, 10, ic, 2.5) + cizgi(-10, 24, 10, 24, ic, 2.5) + cizgi(-8, 38, 8, 38, ic, 2.5), x, y, b, don)
def p40(i):
    W, H = 840, 640; r = random.Random(3 + i); s = dik(0, 0, W, H, "#bcd9c4" if i == 1 else "#c9cdd3", c="none", k=0) + "".join(el(r.randint(0, 840), r.randint(0, 640), r.randint(40, 90), renk="#a8ccb2" if i == 1 else "#b9bec6", c="none", k=0, op=.7) for _ in range(16))
    p = "M96 0C108 160 84 330 98 640H744C756 420 734 200 748 0z"; k = _id()
    if i == 1:
        s += yol(p, "#f3f2ed", k=4) + f'<clipPath id="{k}"><path d="{p}"/></clipPath><g clip-path="url(#{k})">' + dik(690, 0, 70, 640, "#000", c="none", k=0, op=.06) + "".join(yol(f"M{x} {y}q{w/2} {h} {w} 0q{-w/2} {-h*.5} {-w} 0z", "#c9c6bc", "none", 0) for x, y, w, h in [(r.randint(90, 700), r.randint(10, 630), r.randint(30, 90), r.randint(5, 9)) for _ in range(34)]) + '</g>'
    else:
        s += yol(p, "#1f2023", k=4) + f'<clipPath id="{k}"><path d="{p}"/></clipPath><g clip-path="url(#{k})">' + "".join(yol(f"M{x} {y}q{a} 40 0 {h}t{-a} {h}", c="#34363b", k=5) for x, y, a, h in [(r.randint(100, 740), r.randint(-60, 560), r.randint(-14, 14), r.randint(40, 90)) for _ in range(42)]) + '</g>'
    bz = ("#f7f6f1", "#b3afa3" if i == 1 else "#7d7f86", "#dcd9cf"); sy = ("#1b1c1f", "#4b4e55" if i == 2 else "#050506", "#33353b")
    return s + guve(290, 210, 1.05, -14, *bz) + guve(545, 430, 1.05, 12, *sy)
R["P40"] = paneller([p40(1), p40(2)], 840, 640)

# ---- P42 karanlık oda
def p42():
    W, H = 1800, 860; d, u = grad("#7a1f1c", "#1d0708", "r"); s = dik(0, 0, W, H, "#240a0b", c="none", k=0) + "".join(el(900, 170, 1050 * q, 560 * q, "#c0281f", "none", 0, .10) for q in (1, .8, .6, .42, .26))
    s += "".join(dik(x, 210, 430, 18, "#170506", 3, "#0c0203") + "".join(dik(x + 24 + j * 78, 210 - h, 54, h, "#1c0708", 5, "#0c0203") for j, h in enumerate((110, 84, 120, 70, 100))) for x in (60, 1310))
    s += dik(840, 60, 120, 40, "#2c1112", 6, "#0c0203", 4) + dik(818, 94, 164, 130, "#ff3a2a", 14, "#0c0203", 5) + dik(838, 112, 124, 94, "#ff7a66", 8, "none", 0) + "".join(cizgi(q, 96, q, 222, "#4a1210", 5) for q in (860, 900, 940))
    s += dik(0, 470, W, 390, "#a3322a", c="#0c0203", k=4) + dik(0, 800, W, 60, "#5c1a17", c="#0c0203", k=4) + "".join(yol(f"M0 {y}Q800 {y+10} 1800 {y-6}", c="#8c2922", k=3) for y in (530, 600, 680, 750)); c = "#1a0506"
    # kâğıt
    s += cokgen([(66, 742), (150, 552), (414, 552), (386, 742)], "#000", "none", 0, .3) + cokgen([(54, 726), (138, 536), (402, 536), (374, 726)], "#ff5e4c", c, 4) + yol("M374 726L332 726Q352 706 350 684L380 690z", "#ff9482", c, 3)
    # maşa
    m = "".join(f'<g transform="scale(1,{q})">' + yol("M-196-4Q-208-30-176-30C-90-34 40-46 150-66L160-46C50-22-80-8-168-6z", "#0d0304", c, 3) + yol("M142-70L198-78Q208-62 200-46L150-42z", "#1c0809", "#4a1513", 3) + yol("M-168-22C-80-26 40-38 132-55", c="#6b221e", k=4) + '</g>' for q in (1, -1)) + yol("M-190-22Q-216 0-190 22L-168 14Q-180 0-168-14z", "#0d0304", c, 3)
    s += el(690, 690, 180, 20, "#000", "none", 0, .22) + g(m, 670, 650, 1.05, -18)
    # tepsi
    s += cokgen([(930, 760), (990, 580), (1290, 580), (1350, 760)], "#000", "none", 0, .3) + yol("M922 700L978 556Q982 546 994 546H1264Q1276 546 1280 556L1334 700L1324 746Q1322 756 1310 756H946Q934 756 932 746z", "#e0402f", c, 4) + yol("M922 700Q922 712 936 712H1320Q1334 712 1334 700", c=c, k=4) + yol("M962 686L1006 572H1252L1294 686z", "#c93424", c, 3) + yol("M976 672L1012 584H1100", c="#ff8a78", k=5)
    # şişe
    x, y = 1575, 752; s += el(x + 24, y - 2, 110, 16, "#000", "none", 0, .3) + yol(f"M{x-28} {y-330}V{y-292}C{x-32} {y-254} {x-86} {y-256} {x-86} {y-204}V{y-18}Q{x-86} {y} {x-66} {y}H{x+66}Q{x+86} {y} {x+86} {y-18}V{y-204}C{x+86} {y-256} {x+32} {y-254} {x+28} {y-292}V{y-330}z", "#0f0405", "#4a1513", 4) + dik(x - 38, y - 372, 76, 48, "#160607", 8, "#4a1513", 4) + yol(f"M{x-62} {y-196}V{y-34}", c="#7a2a25", k=9) + yol(f"M{x+34} {y-200}V{y-150}", c="#4a1513", k=6)
    return W, H, s
R["P42"] = p42()
bas(__file__, R)
