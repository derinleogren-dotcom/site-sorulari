import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *
from svciz import _id
R = {}
cos, sin, pi = math.cos, math.sin, math.pi
D = "#141a26"  # karanlık odada dış çizgi

# ---------------- ortak parçalar
def oda(W, H, y, ust="#33405a", alt="#4a5872", tabla="#7c5a40", on="#5d4230"):
    d, u = grad(ust, alt); e, v = grad(tabla, on); return d + e + dik(0, 0, W, y, u, c="none", k=0) + dik(0, y, W, H - y, v, c="none", k=0) + dik(0, y, W, 9, "#fff", c="none", k=0, op=.12) + cizgi(0, y, W, y, D, 4)
def dam(x, y, w, h, c, n=4, tohum=1):
    q = random.Random(tohum); return "".join(yol(f"M{x+q.uniform(0,.15)*w:.0f} {y+h*(i+.5)/n:.0f}q{w*.2:.0f}{q.choice(['-7',' 7'])} {w*.42:.0f} 0t{w*.4:.0f} 2", c=c, k=2.5, op=.6) for i in range(n))
def fener(x, y, s=1, renk="#5f6b77", yanik=True, don=0):
    """(x,y) camın ortası; ışık sağa. Boy ~200*s, cam yarıçapı 42*s."""
    a = dik(-196, -25, 142, 50, renk, 9, D, 3.5) + dik(-206, -20, 14, 40, "#39434e", 5, D, 3) + "".join(cizgi(xx, -17, xx, 17, "#39434e", 4) for xx in (-180, -168, -156, -94, -82, -70)) + dik(-138, -33, 30, 12, "#d5442f", 4, D, 3) + cizgi(-185, -16, -66, -16, "#fff", 4, op=.35)
    a += yol("M-56-25L-14-42V42L-56 25z", renk, D, 3.5) + dik(-16, -46, 16, 92, "#aab4bc", 4, D, 3.5) + el(2, 0, 9, 41, "#fff6bf" if yanik else "#c9d2d9", D, 3)
    return g(a, x, y, s, don)
def isik(x0, y0, a, x1, y1u, y1a, o1=.8, o2=.38, c="#ffe470"):
    """x0'da ±a yarı yükseklikle çıkan, x1'de y1u..y1a arasını dolduran ışık."""
    i = _id(); return f'<linearGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{o1}"/><stop offset="1" stop-color="{c}" stop-opacity="{o2}"/></linearGradient><polygon points="{x0},{y0-a} {x1},{y1u} {x1},{y1a} {x0},{y0+a}" fill="url(#{i})"/>'
def golge_bant(x0, u0, a0, x1, u1, a1, renk="#39455e", op=.86): return f'<polygon points="{x0},{u0} {x1},{u1} {x1},{a1} {x0},{a0}" fill="{renk}" opacity="{op}"/>'
def top(x, y, r, renk, ic="", don=0, hal="yari", k=None, koyu=.62):
    """hal: yari = ışığa (soldan, don derece) bakan yarı aydınlık; karanlik = hiç ışık yok; acik = gölgesiz."""
    c, i, j = _id(), _id(), _id(); s = f'<clipPath id="{c}"><circle r="{r}"/></clipPath><g clip-path="url(#{c})">' + el(0, 0, r + 1, renk=renk, c="none", k=0) + ic
    if hal == "yari": s += f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{-r}" x2="{r}" y1="0" y2="0" gradientTransform="rotate({don})"><stop offset="0" stop-color="#fffbe0" stop-opacity=".42"/><stop offset=".4" stop-color="#fffbe0" stop-opacity="0"/><stop offset=".52" stop-color="#0c1220" stop-opacity=".12"/><stop offset=".72" stop-color="#0c1220" stop-opacity="{koyu}"/><stop offset="1" stop-color="#0c1220" stop-opacity="{koyu+.1}"/></linearGradient>' + dik(-r, -r, 2 * r, 2 * r, f"url(#{i})", c="none", k=0)
    if hal == "karanlik": s += el(0, 0, r + 1, renk="#0c1220", c="none", k=0, op=.6)
    if hal == "acik": s += f'<radialGradient id="{j}" cx=".3" cy=".36" r=".85"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#0c1220" stop-opacity=".38"/></radialGradient>' + el(0, 0, r + 1, renk=f"url(#{j})", c="none", k=0)
    return g(s + '</g>' + el(0, 0, r, renk="none", c=D, k=k or (4 if r > 40 else 3)), x, y)
def leke(r, b, t=.8, op=.92):  # topun ışığa bakan (sol) yüzünde küçük yuvarlak gölge; b: gölge yarıçapı
    i = _id(); return f'<radialGradient id="{i}"><stop offset=".72" stop-color="#0c0f16" stop-opacity="{op}"/><stop offset="1" stop-color="#0c0f16" stop-opacity="0"/></radialGradient>' + el(-r * t, 0, b * math.sqrt(1 - t * t) * 1.25, b * 1.15, f"url(#{i})", "none", 0)
def deliksiz_kopuk(r, tohum=3, c="#8d9aa6"):
    q = random.Random(tohum); s = ""
    for _ in range(int(r / 3)): a, z = q.random() * 6.28, r * math.sqrt(q.random()); s += yol(f"M{z*cos(a)-4:.0f} {z*sin(a):.0f}q4-4 8 0", c=c, k=1.8, op=.6)
    return s
def hamurdip(x, y, w, h, c="#c9574a"): return yol(f"M{x-w/2} {y}C{x-w*.55} {y-h*.8} {x-w*.2} {y-h} {x} {y-h}S{x+w*.55} {y-h*.8} {x+w/2} {y}z", c, D, 3.5) + yol(f"M{x-w*.28} {y-h*.5}q{w*.1}-{h*.24} {w*.24}-{h*.26}", c="#fff", k=4, op=.4)
def kitap(x, y, w, h, c): return dik(x, y, w, h, c, 5, D, 3.5) + dik(x + w - 26, y + 8, 28, h - 16, "#f2ead6", 0, D, 2.5) + "".join(cizgi(x + w - 24, y + 8 + i * (h - 16) / 4, x + w, y + 8 + i * (h - 16) / 4, "#bcae8c", 2) for i in (1, 2, 3)) + dik(x + 26, y, 12, h, "#fff", c="none", k=0, op=.35) + dik(x + 52, y, 5, h, "#fff", c="none", k=0, op=.35)
def cubuk(x, y0, y1, w=8, c="#d3a673"): return dik(x - w / 2, y0, w, y1 - y0, c, 2, D, 2.5)

# ---------------- P01 fener, masa tenisi topu, basketbol topu
W, H = 1700, 740; ty, ax = 590, 420; X, r = 1400, 156; xs, b = 830, 26
s = oda(W, H, ty) + dam(0, 620, W, 110, "#3f2b1f", 4)
s += isik(376, ax, 38, X - 60, ax - 142, ax + 142) + golge_bant(xs, ax - b, ax + b, X - r + 8, ax - 29, ax + 29, "#3d4a64")
s += kitap(110, 528, 330, 62, "#3d7fb0") + kitap(138, 466, 280, 62, "#b9553f") + fener(372, ax, 1.0)
s += el(X, ty + 14, 150, 16, "#000", "none", 0, .3)
dik_ = "".join(yol(p, c="#4a2412", k=5) for p in (f"M{-r} 0H{r}", f"M0 {-r}V{r}", f"M{-r*.62} {-r}C{-r*.1} {-r*.5} {-r*.1} {r*.5} {-r*.62} {r}", f"M{r*.62} {-r}C{r*.1} {-r*.5} {r*.1} {r*.5} {r*.62} {r}"))
q = random.Random(1); nokta = "".join(el(q.uniform(-r, r), q.uniform(-r, r), 1.8, renk="#b8581c", c="none", k=0) for _ in range(240))
s += top(X, ax, r, "#ee8a34", nokta + dik_ + leke(r, 36, .8)) + yol(f"M{X-125} {ty-46}Q{X-108} {ty+12} {X-60} {ty+14}H{X+60}Q{X+108} {ty+12} {X+125} {ty-46}Q{X} {ty-12} {X-125} {ty-46}z", "#7fb6a8", D, 4)
s += el(xs, ty + 8, 58, 8, "#000", "none", 0, .3) + cubuk(xs, ax + b - 2, ty - 30) + hamurdip(xs, ty + 6, 96, 46) + top(xs, ax, b, "#fbfbf7")
R["P01"] = (W, H, s)

# ---------------- P03 masa lambası, tenis topu, biraz büyük mavi top
W, H = 1640, 760; ty, ax = 640, 360
s = oda(W, H, ty, "#2c3a4c", "#465a6a", "#5d6e78", "#435059")
L = (404, ax); xt, rt, xm, rm = 960, 118, 1232, 138
eg = math.asin(rt / (xt - L[0])); u = lambda x, a: (x - L[0]) * math.tan(a)
s += isik(L[0] + 6, ax, 60, W, ax - 430, ax + 330, .72, .16)
t1 = (xt - rt * sin(eg), rt * cos(eg)); s += f'<polygon points="{t1[0]:.0f},{ax-t1[1]:.0f} {W},{ax-u(W,eg):.0f} {W},{min(ty,ax+u(W,eg)):.0f} {t1[0]:.0f},{ax+t1[1]:.0f}" fill="#33424f" opacity=".95"/>' + dik(0, ty, W, H - ty, "none", c="none", k=0)
e, v = grad("#5d6e78", "#435059"); s += e + dik(0, ty, W, H - ty, v, c="none", k=0) + cizgi(0, ty, W, ty, D, 4)
# lamba
s += el(170, ty + 26, 130, 20, "#000", "none", 0, .28) + yol(f"M60 {ty+22}Q66 {ty-14} 170 {ty-16}Q274 {ty-14} 280 {ty+22}z", "#c94f3c", D, 4)
for p in ("M170 624L108 420L250 214L300 300",): s += yol(p, c=D, k=22) + yol(p, c="#c2cbd2", k=14)
s += el(108, 420, 19, renk="#7b8791", c=D, k=3.5) + el(250, 214, 19, renk="#7b8791", c=D, k=3.5)
s += yol(f"M268 {ax-38}C300 {ax-60} 330 {ax-70} 400 {ax-104}V{ax+104}C330 {ax+70} 300 {ax+60} 268 {ax+38}Q250 {ax} 268 {ax-38}z", "#c94f3c", D, 4.5) + yol(f"M290 {ax-36}Q340 {ax-62} 384 {ax-78}", c="#fff", k=7, op=.4) + el(400, ax, 20, 104, "#fff3b0", D, 4) + el(405, ax, 30, 42, "#fffbe0", "#e3b23a", 3)
# toplar
s += dik(xm - 46, ax + rm - 8, 92, ty + 22 - ax - rm + 8, "#8d6a4c", 5, D, 4) + el(xm, ty + 24, 80, 9, "#000", "none", 0, .3)
s += top(xm, ax, rm, "#3f86d0", yol("M-150-40Q-60-70 20-44T150-54M-150 40Q-50 20 30 46T150 30", c="#2f6bab", k=6) + deliksiz_kopuk(rm, 4, "#1f4f86"), hal="karanlik")
s += cizgi(xt, 0, xt, ax - rt, "#e9edf0", 5) + el(xt, ax - rt + 2, 9, renk="#8b98a4", c=D)
q = random.Random(2); tuy = "".join(yol(f"M{q.uniform(-115,115):.0f} {q.uniform(-115,115):.0f}l{q.uniform(-7,7):.0f} {q.uniform(-7,7):.0f}", c="#a9b92a", k=2.5) for _ in range(120))
s += top(xt, ax, rt, "#cfe04a", tuy + yol(f"M-70-120C-10-60-10 60-70 120M74-118C24-60 24 60 74 118", c="#fbfbf4", k=11))
R["P03"] = (W, H, s)

# ---------------- P13 telefonla çekim
w, h = 860, 590; ty, ax = 480, 270
s = oda(w, h, ty, "#3b3550", "#5a5273", "#8a6a50", "#6b4f3b")
s += isik(150, ax, 78, 700, ax - 133, ax + 133, .6, .22) + golge_bant(385, ax - 36, ax + 36, 575, ax - 22, ax + 22, "#4a4362", .85)
s += el(150, ax, 135, renk="#ffe98a", c="none", k=0, op=.22) + el(150, ty + 18, 74, 11, "#000", "none", 0, .3) + dik(140, ax + 80, 20, ty - ax - 72, "#aab4bc", 3, D, 3) + yol(f"M88 {ty+18}Q92 {ty-4} 150 {ty-8}Q208 {ty-4} 212 {ty+18}z", "#aab4bc", D, 3.5) + dik(122, ax + 74, 56, 22, "#7b8791", 5, D, 3.5)
d, u = grad("#ffffff", "#ffe07a", "r", "#fff4c2"); s += d + el(150, ax, 84, renk=u, c="#c98a12", k=4)
s += el(385, ty + 14, 48, 8, "#000", "none", 0, .3) + cubuk(385, ax + 34, ty) + dik(345, ty - 8, 80, 22, "#c79a6b", 4, D, 3.5) + top(385, ax, 37, "#20242c", el(-14, -13, 8, 6, "#8d97a5", "none", 0, .8))
s += el(700, ty + 18, 90, 12, "#000", "none", 0, .3) + yol(f"M648 {ax+130}H752L768 {ty+16}H632z", "#c79a6b", D, 4) + top(700, ax, 135, "#3f86d0", deliksiz_kopuk(135, 5, "#2a62a3"))
s += dik(548, ax - 66, 19, 132, "#1f2630", 6, D, 3.5) + dik(543, ax - 8, 8, 16, "#8fb7d6", 3, D, 2.5) + "".join(yol(f"M{552} {yy}H{590}V{yy+20}H552z", "#e9e2c4", D, 2.5, .95) for yy in (ax - 50, ax + 30))
p1 = s
s = dik(0, 0, w, h, "#cfd8df", c="none", k=0) + dik(0, 520, w, 70, "#a9835f", c="none", k=0) + cizgi(0, 520, w, 520) + el(430, 552, 230, 18, "#000", "none", 0, .2)
s += dik(262, 26, 336, 530, "#232a34", 46, k=5) + dik(268, 32, 324, 518, "none", 42, c="#5b6670", k=3) + dik(283, 48, 294, 486, "#080b14", 28, c="#000", k=2) + dik(384, 62, 92, 22, "#232a34", 11, c="none", k=0) + el(454, 73, 6, renk="#3f5f86", c="none", k=0) + dik(595, 150, 8, 80, "#232a34", 3)
i = _id(); s += f'<radialGradient id="{i}"><stop offset=".78" stop-color="#ffe9a0" stop-opacity=".75"/><stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/></radialGradient>' + el(430, 298, 140, renk=f"url(#{i})", c="none", k=0) + el(430, 298, 114, renk="#fff7d2", c="none", k=0) + el(430, 298, 103, renk="#000000", c="none", k=0) + dik(370, 510, 120, 7, "#e9edf0", 4, c="none", k=0, op=.8)
s += cokgen([(292, 60), (380, 60), (292, 250)], "#fff", "none", 0, .06)
R["P13"] = paneller([p1, s], w, h, 20)

# ---------------- P16 ayakkabı kutusu kesiti
W, H = 1760, 680; ax = 340; x0, x1, y0, y1 = 420, 1690, 96, 584
s = duvar(W, H, "#dbe4e6") + dik(0, 600, W, 80, "#a9b9a0", c="none", k=0) + cizgi(0, 600, W, 600) + dik(x0 + 8, 598, x1 - x0, 18, "#000", 6, "none", 0, .16)
d, u = grad("#6f5a48", "#574536"); s += d + dik(x0, y0, x1 - x0, y1 - y0, u, k=4) 
s += f'<polygon points="380,{ax-40} {x1-210},{ax-46} {x1-210},{ax+46} 380,{ax+40}" fill="#ffe25e" opacity=".85"/>' + f'<polygon points="380,{ax-14} {x1-210},{ax-18} {x1-210},{ax+18} 380,{ax+14}" fill="#fff6bf" opacity=".7"/>'
# duvarlar (kesit)
kar = "#d3a26a"
s += dik(x0 - 22, y0 - 20, 28, ax - 56 - y0 + 20, kar, 2, k=4) + dik(x0 - 22, ax + 56, 28, y1 - ax - 56 + 12, kar, 2, k=4) + dik(x1 - 6, y0 - 20, 28, y1 - y0 + 32, kar, 2, k=4) + dik(x0 - 22, y1 - 14, x1 - x0 + 44, 28, kar, 2, k=4)
s += dik(x0 - 38, y0 - 34, x1 - x0 + 76, 30, "#b9824c", 3, k=4) + dik(x0 - 38, y0 - 8, 16, 46, "#b9824c", 2, k=3.5) + dik(x1 + 22, y0 - 8, 16, 46, "#b9824c", 2, k=3.5)
s += "".join(yol(f"M{x} {y1-10}l8 9l8-9l8 9", c="#a87846", k=2) for x in range(x0, x1 - 30, 38)) + "".join(yol(f"M{x} {y0-28}l8 9l8-9l8 9", c="#8a5f36", k=2) for x in range(x0 - 20, x1 + 20, 38))
bx, br = x1 - 185, 128
s += yol(f"M{bx-40} {y1-14}V{ax+br-6}H{bx+40}V{y1-14}z", "#d5442f", k=4) + "".join(cizgi(bx - 32 + i * 9, ax + br + 12, bx - 32 + i * 9, y1 - 20, "#8f1d18", 2.5) for i in range(8)) 
q = random.Random(7); kir = "".join(yol(f"M{q.uniform(-br,br):.0f} {q.uniform(-br,br):.0f}l{q.uniform(-40,40):.0f} {q.uniform(-34,34):.0f}l{q.uniform(-34,34):.0f} {q.uniform(-34,34):.0f}", c="#2a62a3", k=2.5, op=.8) for _ in range(22))
c = _id(); par = f'<clipPath id="{c}"><path d="M{-br} -46H-30Q-52 0 -30 46H{-br}z"/></clipPath>' + el(-br, 0, 104, 47, "#fff3a6", "none", 0, .75)
s += top(bx, ax, br, "#3f86d0", kir + par, hal="acik")
fx, fy, fr = 985, 160, 34; q = random.Random(4); s += cizgi(fx, y0 - 4, fx, fy - fr, "#f7f1e4", 4) + top(fx, fy, fr, "#c3cad0", "".join(yol(f"M{q.uniform(-34,34):.0f} {q.uniform(-34,34):.0f}l{q.uniform(-18,18):.0f} {q.uniform(-14,14):.0f}l{q.uniform(-14,14):.0f} {q.uniform(-18,18):.0f}", c=c2, k=2.5) for c2 in ("#ffffff", "#7b8791") for _ in range(11)), hal="acik")
s += dik(130, ax + 46, 220, 24, "#c9574a", 4) + dik(150, ax + 70, 180, 190, "#8fb3c7", 4) + cizgi(166, ax + 90, 166, 580, "#fff", 6, op=.4) + fener(372, ax, 1.12, "#d9a62b")
R["P16"] = (W, H, s)

# ---------------- P18 saydam top
W, H = 1640, 700; ty, ax = 560, 330; X, r = 1330, 168; xs, b = 820, 42
s = oda(W, H, ty, "#243b3f", "#3f5f62", "#c3cbd0", "#97a2a9")
s += isik(336, ax, 40, X - 50, ax - 150, ax + 150)
s += dik(110, ax + 28, 250, ty - ax - 20, "#6d8f5a", 6, D, 4) + dik(126, ax + 28, 12, ty - ax - 20, "#fff", c="none", k=0, op=.25) + fener(332, ax, 1.05, "#3f6fb5")
s += el(xs, ty + 10, 62, 9, "#000", "none", 0, .28) + yol(f"M{xs-46} {ty+8}L{xs-18} {ax+b+8}H{xs+18}L{xs+46} {ty+8}z", "#e0a93a", D, 3.5) + el(xs, ax + b + 6, 24, 7, "#f3cf7a", D, 3)
s += el(xs, ax, b, renk="#eaf7ff", c="none", k=0, op=.3) + el(xs, ax, b, renk="none", c="#eaf7ff", k=5) + el(xs, ax, b + 2.5, renk="none", c=D, k=1.8) + yol(f"M{xs-28} {ax-8}A30 30 0 0 1 {xs-4} {ax-29}", c="#fff", k=6) + yol(f"M{xs+29} {ax+8}A31 31 0 0 1 {xs+10} {ax+29}", c="#fff", k=4, op=.8) + yol(f"M{xs-41} {ax+2}Q{xs} {ax+14} {xs+41} {ax+2}", c="#dff1fa", k=2, op=.8)
s += el(X, ty + 14, 110, 13, "#000", "none", 0, .28) + yol(f"M{X-70} {ax+148}H{X+70}L{X+88} {ty+12}H{X-88}z", "#7b8791", D, 4)
s += top(X, ax, r, "#f7f9fa", deliksiz_kopuk(r, 6) + el(-r * .74, 0, 24, 46, "none", "#8f9aa5", 5, .55), hal="acik")
R["P18"] = (W, H, s)

# ---------------- P24 dört hamur modeli
def pan(duz):
    w, h = 450, 450; ty, ax = 356, 205; s = oda(w, h, ty, "#454d63", "#6a7288", "#e6e9eb", "#c3cacf"); B, S = 62, 15.5
    def ayk(x, r, c="#c79a6b"): return el(x, ty + 12, 30, 5, "#000", "none", 0, .25) + cubuk(x, ax + r - 3, ty + 4, 9) + dik(x - 26, ty - 4, 52, 14, c, 3, D, 3)
    def blok(x): return dik(x - 92, ax + 16, 70, ty - ax - 8, "#c9574a", 4, D, 3) + dik(x - 82, ax + 16, 7, ty - ax - 8, "#fff", c="none", k=0, op=.3)
    m, gr = "#3f7fd6", "#b4babf"
    if duz == 1: s += isik(112, ax, 21, 345, ax - 60, ax + 60) + golge_bant(205, ax - S, ax + S, 300, ax - S, ax + S, "#5a6279") + blok(112) + fener(112, ax, .5) + ayk(205, S) + top(205, ax, S, gr) + ayk(345, B) + top(345, ax, B, m)
    if duz == 2: s += isik(236, ax, 21, 360, ax - 60, ax + 60) + blok(236) + fener(236, ax, .5) + ayk(66, S) + top(66, ax, S, gr, hal="karanlik") + ayk(360, B) + top(360, ax, B, m)
    if duz == 3: s += isik(112, ax, 21, 245, ax - 70, ax + 70) + isik(245, ax, 70, 446, ax - 118, ax + 118, .5, .26) + golge_bant(245, ax - B, ax + B, 446, ax - B, ax + B, "#5a6279", .97) + blok(112) + fener(112, ax, .5) + ayk(245, B) + top(245, ax, B, m) + ayk(385, S) + top(385, ax, S, gr, hal="karanlik")
    if duz == 4: s += isik(112, ax, 21, 345, ax - 160, ax + 60, .8, .34) + blok(112) + fener(112, ax, .5) + dik(345 - 4, 60, 8, 100, "#d3a673", 2, D, 2.5) + ayk(345, B) + top(345, ax, B, m) + top(345, 60, S, gr, don=25)
    return s
R["P24"] = paneller([pan(i) for i in (1, 2, 3, 4)], 450, 450)

# ---------------- P27 malzemeler (üstten, ışık kaynağı yok)
W, H = 1760, 840
s = dik(0, 0, W, H, "#c4935f", c="none", k=0) + "".join(dik(0, i * 150, W, 150, ("#c99a68", "#c08d58", "#cda070")[i % 3], k=2.5) + dam(0, i * 150 + 8, W * .55, 134, "#a07040", 3, i) + dam(W * .5, i * 150 + 8, W * .5, 134, "#a07040", 3, i + 9) for i in range(6))
def sg(d, x=8, y=11): return f'<g transform="translate({x},{y})" opacity=".2">{d}</g>'
s += sg(dik(0, 0, 420, 300, "#000", 3, "none", 0).replace("<rect", '<rect transform="translate(1260,60) rotate(-4)"')) + g(dik(0, 0, 420, 300, "#262b33", 3) + yol("M14 14H406V286", c="#4a5260", k=3), 1260, 60, 1, -4)
def kopuktop(x, y, r):
    d, u = grad("#ffffff", "#ccd6dc", "r", "#f4f7f9"); return el(x + r * .1, y + r * .14, r, renk="#000", c="none", k=0, op=.2) + d + el(x, y, r, renk=u, k=4 if r > 60 else 3) + g(deliksiz_kopuk(r * .9, 5), x, y)
s += kopuktop(690, 250, 172) + kopuktop(980, 160, 43)
def ipyumagi(x, y, r):
    i = _id(); s = el(x + 9, y + 13, r, renk="#000", c="none", k=0, op=.2) + f'<clipPath id="{i}"><circle r="{r}"/></clipPath><g transform="translate({x},{y})"><g clip-path="url(#{i})">' + el(0, 0, r, renk="#ead7ae", c="none", k=0)
    for don, a, z in ((0, -1.1, 1.1), (62, -.15, 1.1), (118, .25, 1.1)): s += g(dik(-r * 1.2, r * a + 6 if a > -1 else -r * 1.2, r * 2.4, r * 2.4, "#ead7ae", c="none", k=0) + "".join(yol(f"M{-r*1.1} {r*a+j*11+10:.0f}Q0 {r*a+j*11-14:.0f} {r*1.1} {r*a+j*11+10:.0f}", c="#a98a55", k=2.8) for j in range(int(r * (z - a) / 11) + 2)), 0, 0, 1, don)
    return s + '</g>' + el(0, 0, r, renk="none", k=4) + '</g>' + yol(f"M{x+r*.8} {y+r*.6}C{x+r*1.5} {y+r*1.2} {x+r*1.7} {y+r*.1} {x+r*2.2} {y+r*.7}", c=K, k=9) + yol(f"M{x+r*.8} {y+r*.6}C{x+r*1.5} {y+r*1.2} {x+r*1.7} {y+r*.1} {x+r*2.2} {y+r*.7}", c="#ead7ae", k=5)
s += ipyumagi(1030, 395, 100)
for i, (x, y, d) in enumerate(((520, 580, 1), (485, 660, -1), (530, 735, 1))): t = yol("M0-8H640L676 0L640 8H0z", "#e8c78f", k=3); s += g(sg(yol("M0-8H640L676 0L640 8H0z", "#000", "none", 0)) + t, x, y, 1, d)
# mavi boya şişesi (yatık) ve fırça
s += g(sg(dik(-80, -160, 160, 290, "#000", 26, "none", 0)) + dik(-80, -160, 160, 290, "#2f6fd0", 26, k=4) + dik(-80, -90, 160, 130, "#f4f7f9", 0, k=3) + yol("M-40-30C-40-60 0-84 0-84C0-84 40-60 40-30A40 40 0 0 1-40-30z", "#2f6fd0", k=3).replace("-84", "-76") + dik(-46, -184, 92, 26, "#2a5ca6", 4, k=3.5) + dik(-54, -246, 108, 64, "#e9edf0", 9, k=4) + "".join(cizgi(-40 + j * 16, -238, -40 + j * 16, -190, "#aab4bc", 4) for j in range(6)) + cizgi(-60, -140, -60, 100, "#fff", 8, op=.45), 200, 330, 1, -12)
fir = dik(-9, 0, 18, 270, "#d5442f", 8, k=3.5) + dik(-13, -46, 26, 50, "#c7cfd5", 3, k=3) + cizgi(-13, -28, 13, -28, K, 2) + yol("M-13-46C-20-80-8-104 0-124C8-104 20-80 13-46z", "#5a3a26", k=3) + yol("M-14-84C-8-104-4-112 0-124C6-108 12-98 14-84Q0-74-14-84z", "#2f6fd0", k=2.5)
s += g(sg(dik(-9, 0, 18, 270, "#000", 8, "none", 0)) + fir, 410, 350, 1, 18)
# makas (küt uçlu)
def makas(renk):
    a = g(yol("M-10 10C-34-60-30-150-14-196Q-4-214 6-196C14-150 14-60 12 12z", "#d3dbe0"), 0, 0, 1, 24) + yol("M-12 6C-20 50-46 60-50 84", c=K, k=26) + yol("M-12 6C-20 50-46 60-50 84", c=renk, k=20) + el(-62, 126, 38, 48, "none", K, 22) + el(-62, 126, 38, 48, "none", renk, 16)
    return a + ayna(a, 0) + el(0, 0, 10, renk="#8b98a4")
s += g(sg(makas("#000").replace(K, "#000")) + makas("#7a4fb0"), 1470, 625, 1.05, -62)
R["P27"] = (W, H, s)

# ---------------- P30 kollu kâğıt model (üstten)
W, H = 1600, 880; cx, cy, r = 800, 440, 412
s = dik(0, 0, W, H, "#6a4b36", c="none", k=0) + "".join(cizgi(0, i * 176, W, i * 176, "#4c3425", 4) + dam(0, i * 176 + 8, W * .5, 160, "#553a29", 3, i) + dam(W * .5, i * 176 + 8, W * .5, 160, "#553a29", 3, i + 7) for i in range(5))
s += el(cx + 10, cy + 14, r, renk="#000", c="none", k=0, op=.3) + el(cx, cy, r, renk="#1b1f27", c="#000", k=4) + el(cx, cy, r - 10, renk="none", c="#39404d", k=2)
kol = 262; s += f'<circle cx="{cx+10}" cy="{cy}" r="{kol}" fill="none" stroke="#e9edf0" stroke-width="5" stroke-dasharray="1 17" stroke-linecap="round"/>'
# yarım güneş (sol kenar) — diskle hizalı düz kâğıt
sx = cx - r + 8; c = _id(); s += f'<clipPath id="{c}"><rect x="{sx}" y="0" width="400" height="{H}"/></clipPath><g clip-path="url(#{c})">' + cokgen([(round(sx + (q2) * cos(a), 1), round(cy + q2 * sin(a), 1)) for a, q2 in ((i * pi / 16, 128 if i % 2 else 100) for i in range(32))], "#f3a51f", k=3.5) + el(sx, cy, 92, renk="#ffd23f", k=3.5) + '</g>' + cizgi(sx, cy - 100, sx, cy + 100, K, 4)
px = cx + 10
s += el(px + 5, cy + 7, 98, renk="#000", c="none", k=0, op=.4) + el(px, cy, 98, renk="#4a9ae0", k=4)
s += dik(px - 30, cy - 21, kol + 62, 42, "#dff1fa", 21, c="#f4fbff", k=3, op=.42) + dik(px - 30, cy - 21, kol + 62, 42, "none", 21, c="#e6f4fb", k=3) + cizgi(px - 6, cy - 11, px + kol + 10, cy - 11, "#fff", 4, op=.7)
s += el(px + kol + 3, cy + 5, 29, renk="#000", c="none", k=0, op=.4) + el(px + kol, cy, 29, renk="#b9c0c6", k=3.5)
d, u = grad("#fff0b8", "#b57f22", "r", "#e0b04a"); s += d + el(px, cy, 17, renk=u, k=3) + el(px, cy, 7, renk="none", c="#8f6410", k=2)
s += g(dik(6, 9, 78, 640, "#000", 4, "none", 0, .25) + cetvel(0, 0, 640, 78, 30, "#f3d27a").replace("<g ", "<g ", 1), 0, 0) * 0 + g(cetvel(0, 0, 640, 74, 30, "#f3d27a"), 190, 120, 1, 90)
s += g(dik(-150, -13, 270, 26, "#3f9a5a", 3) + cizgi(-148, 0, 118, 0, "#2c7342", 3) + cokgen([(120, -13), (164, 0), (120, 13)], "#f1d9b0") + cokgen([(150, -4), (164, 0), (150, 4)], K) + dik(-176, -13, 28, 26, "#e58a9a", 5), 1420, 420, 1, 80)
s += "".join(cokgen([(x, y), (x + 34, y + 9), (x + 22, y + 32)], c2, k=2.5) for x, y, c2 in ((1300, 770, "#4a9ae0"), (1390, 800, "#ffd23f"), (300, 800, "#b9c0c6"), (1300, 70, "#ffd23f"), (1460, 110, "#4a9ae0")))
R["P30"] = (W, H, s)

# ---------------- P51 balkonda atık malzeme modeli
W, H = 1720, 780; ty, ax = 620, 360
d, u = grad("#28305a", "#b0709a", "y", "#5a4a86"); s = d + dik(0, 0, W, ty, u, c="none", k=0) + yildizlar(W, 160, 16, 3)
q = random.Random(5); xx = 0
while xx < W:
    ww, hh = q.randint(80, 150), q.randint(110, 250); s += dik(xx, ty - hh - 40, ww, hh + 60, "#2f2f55", c="none", k=0) + "".join(dik(xx + 14 + i * 26, ty - hh - 22 + j * 34, 11, 15, "#d9b56a", c="none", k=0, op=.55) for i in range((ww - 20) // 26) for j in range(5) if q.random() < .3); xx += ww + q.randint(0, 16)
s += "".join(dik(x, 440, 9, 190, "#1c2036", c="none", k=0) for x in range(20, W, 70)) + dik(0, 424, W, 18, "#1c2036", c="none", k=0)
X, r = 900, 142; xs, b = 1330, 36
s += isik(420, ax, 40, X, ax - 165, ax + 165, .85, .5) + isik(X, ax, 165, W, ax - 330, ax + 258, .5, .2)
s += golge_bant(X, ax - r, ax + r, W, ax - r - 14, ax + r + 14, "#1d2140", .93)
e, v = grad("#d8d2c6", "#aca596"); s += e + dik(0, ty, W, H - ty, v, c="none", k=0) + cizgi(0, ty, W, ty, D, 4) + dik(0, ty + 46, W, 5, "#8f897b", c="none", k=0)
# süt kutusu (yazısız) ve fener
s += el(250, ty + 26, 170, 14, "#000", "none", 0, .28) + dik(120, ax + 44, 250, ty + 22 - ax - 44, "#f4f7f9", 4, D, 4) + yol(f"M120 {ax+190}Q180 {ax+160} 245 {ax+190}T370 {ax+186}V{ty+22}H120z", "#5aa0dc", D, 3) + cokgen([(370, ax + 44), (412, ax + 70), (412, ty + 8), (370, ty + 22)], "#cfd9df", D, 4) + el(180, ax + 100, 26, 20, "#5a4a42", "none", 0) + el(300, ax + 90, 34, 22, "#5a4a42", "none", 0) + el(250, ax + 138, 20, 14, "#5a4a42", "none", 0)
s += fener(420, ax, 1.05, "#c9574a") + dik(262, ax - 40, 36, 104, "#e9dcae", 3, D, 3, .96) + "".join(cizgi(264, y, 296, y, "#c4b27c", 2) for y in range(ax - 28, ax + 60, 14))
# büyük top: folyo + mavi poşet
s += el(X, ty + 26, 130, 14, "#000", "none", 0, .3) + dik(X - 92, ty - 14, 184, 38, "#d9a62b", 7, D, 4) + "".join(cizgi(X - 84 + i * 12, ty - 6, X - 84 + i * 12, ty + 18, "#a87a1a", 3) for i in range(15)) + dik(X - 26, ax + r - 6, 52, ty - 8 - ax - r + 6, "#d9a62b", 3, D, 4)
q = random.Random(9); fol = "".join(cokgen([(round(a + q.uniform(-34, 34)), round(d2 + q.uniform(-34, 34))) for _ in range(3)], q.choice(["#eef2f4", "#a9b4bc", "#d6dde1", "#93a0aa"]), "#8b98a4", 1.5) for a in range(-150, 151, 34) for d2 in range(-150, 151, 34))
pos = yol("M-160-60C-90-110-30-60 30-86S140-90 170-40V20C100-10 60 34 0 10S-110 40-160 4z", "#3f86d0", "#24548c", 3) + yol("M-160 70C-90 50-40 96 20 74S120 60 170 90V150H-160z", "#3f86d0", "#24548c", 3) + yol("M-110-60q20 30 0 66M-40-74q24 40 4 86M40-80q-20 44 6 98M100-74q14 40-6 72M-80 74q10 30-4 60M10 82q14 24 0 56M80 76q-10 24 4 50", c="#24548c", k=3) + yol("M-120-40q26-20 50-14M-60 92q24-10 44 0", c="#a9d2f5", k=6)
s += top(X, ax, r, "#c3cad0", fol + pos)
# mantar top, kürdan
s += el(xs, ty + 16, 40, 7, "#000", "none", 0, .3) + dik(xs - 4, ax + b - 4, 8, ty - ax - b, "#b08a5c", 2, D, 2.5) + yol(f"M{xs-36} {ty+14}Q{xs-34} {ty-14} {xs} {ty-14}T{xs+36} {ty+14}z", "#5f8f6a", D, 3)
q = random.Random(3); s += top(xs, ax, b, "#d9a873", "".join(el(q.uniform(-34, 34), q.uniform(-34, 34), q.uniform(1.5, 4), renk="#8a5f36", c="none", k=0) for _ in range(38)) + el(0, 0, b + 2, renk="#0c1220", c="none", k=0, op=.42), hal="yok", k=4)
R["P51"] = (W, H, s)

# ---------------- P55 Ali'nin ve Banu'nun modelleri
w, h = 860, 600; ax = 300; r = 84
s = oda(w, h, 500, "#3f4a5f", "#5f6b80", "#8c98a3", "#6b7681")
s += isik(222, ax, 38, 690, ax - 82, ax + 82) + golge_bant(420, ax - 22, ax + 22, 640, ax - 20, ax + 20, "#4f5b71")
s += dik(26, 478, 812, 12, "#000", c="none", k=0, op=.0) + dik(24, 444, 812, 58, "#c99a6b", 6, D, 4) + dam(30, 448, 800, 50, "#9a6d42", 3)
s += dik(60, ax + 24, 130, 424 - ax, "#b9824c", 4, D, 3.5) + fener(220, ax, .95) + cubuk(420, ax + 20, 446, 12) + top(420, ax, 22, "#c3cad0") + dik(666, ax + 70, 48, 376 - ax, "#b9824c", 3, D, 3.5) + top(690, ax, r, "#3f86d0", leke(r, 25, .8))
s += "".join(yol(f"M{x-n} 446Q{x-n*.6} 430 {x-n*.3} 434Q{x} 424 {x+n*.3} 434Q{x+n*.6} 430 {x+n} 446Q{x} 454 {x-n} 446z", "#f3e7b0", "#a8965a", 2.5) for x, n in ((125, 84), (420, 32), (690, 48)))
m1 = s; ax = 300
s = oda(w, h, 500, "#4a4a63", "#6b6b86", "#a98058", "#83613f")
X = 510; s += isik(212, ax, 36, X, ax - 92, ax + 92) + isik(X, ax, 92, w, ax - 142, ax + 142, .4, .2) + golge_bant(X, ax - r, ax + r, w, ax - r, ax + r, "#54546d", .97)
s += el(112, 524, 90, 12, "#000", "none", 0, .28) + dik(98, ax + 16, 18, 500 - ax, "#aab4bc", 3, D, 3) + yol("M36 524Q42 498 107 496Q172 498 178 524z", "#4a5560", D, 3.5) + fener(210, ax, .9, "#c9574a")
hr, hb, ea = 300, 62, -26
hoop = el(0, 0, hr, hb, "none", D, 13) + el(0, 0, hr, hb, "none", "#e6c14f", 7)
s += el(X, 524, 100, 13, "#000", "none", 0, .28)
s += g(hoop, X, ax, 1, ea) + dik(X - 13, ax + r - 6, 26, 512 - ax - r, "#8a5a36", 3, D, 3.5) + yol(f"M{X-74} 524Q{X-68} 500 {X} 498Q{X+68} 500 {X+74} 524z", "#8a5a36", D, 3.5) + top(X, ax, r, "#3f86d0")
i = _id(); s += f'<g transform="translate({X},{ax}) rotate({ea})"><clipPath id="{i}"><rect x="-340" y="0" width="680" height="120"/></clipPath><g clip-path="url(#{i})">{hoop}</g></g>'
# halkayı tutan ince teller
t = math.radians(ea); px_, py_ = X + 60 * 0 - hb * -sin(t) * 1, ax + hb * cos(t)
bxx, byy = X + 286 * cos(t) - 18 * sin(t) * -1 * -1, ax + 286 * sin(t) - 18 * cos(t)
s += top(round(bxx, 1), round(byy, 1), 24, "#f4f1e6") + el(bxx, byy, 6, 4, "#8b8674", "none", 0)
R["P55"] = paneller([m1, s], w, h, 20)

# ---------------- P57 döner tabla
W, H = 1720, 800; ty = 470
d, u = grad("#232b40", "#3c475f"); e, v = grad("#6a5142", "#493830"); s = d + e + dik(0, 0, W, ty, u, c="none", k=0) + dik(0, ty, W, H - ty, v, c="none", k=0) + cizgi(0, ty, W, ty, D, 4)
X, Y, r = 860, 400, 122; tx, tyy = 960, 590; bant = Y + r
# ışık
s += isik(372, Y - 18, 62, X, Y - r - 46, Y + r + 66, .85, .55) + f'<polygon points="{X},{Y-r-46} 1400,{Y-r-100} 1400,{Y+r+124} {X},{Y+r+66}" fill="#ffe470" opacity=".0"/>'
# tabla
s += el(tx, tyy + 60, 480, 108, "#000", "none", 0, .3) + yol(f"M{tx-460} {tyy}V{tyy+36}A460 112 0 0 0 {tx+460} {tyy+36}V{tyy}z", "#39434e", D, 4) + el(tx, tyy, 460, 112, "#7e8a96", D, 4) + el(tx, tyy, 420, 100, "none", "#95a1ac", 3) + el(tx, tyy, 330, 78, "none", "#95a1ac", 3)
a1, a2 = _id(), _id()
s += f'<linearGradient id="{a1}"><stop offset="0" stop-color="#ffe470" stop-opacity=".55"/><stop offset="1" stop-color="#ffe470" stop-opacity=".08"/></linearGradient><linearGradient id="{a2}"><stop offset="0" stop-color="#131926" stop-opacity=".92"/><stop offset=".55" stop-color="#131926" stop-opacity=".86"/><stop offset="1" stop-color="#131926" stop-opacity=".45"/></linearGradient>'
s += f'<polygon points="{X},{Y-r-46} {W},{Y-r-150} {W},{Y-r-6} {X},{Y-r}" fill="url(#{a1})"/><polygon points="{X},{bant} {W},{bant+6} {W},{bant+150} {X},{bant+66}" fill="url(#{a1})"/><polygon points="{X},{Y-r} {W},{Y-r-6} {W},{bant+6} {X},{bant}" fill="url(#{a2})"/>'
s += dik(X - 12, Y + r - 8, 24, tyy - Y - r + 14, "#c7cfd5", 3, D, 3.5) + el(X, tyy + 2, 46, 12, "#aab4bc", D, 3.5)
xs, ys, b = 1210, bant, 44
s += yol(f"M{X+30} {tyy+4}Q{X+200} {tyy+44} {xs-16} {tyy+36}Q{xs} {tyy+34} {xs} {ys+b-3}", c=D, k=11) + yol(f"M{X+30} {tyy+4}Q{X+200} {tyy+44} {xs-16} {tyy+36}Q{xs} {tyy+34} {xs} {ys+b-3}", c="#c7cfd5", k=6)
s += top(X, Y, r, "#3f86d0", deliksiz_kopuk(r, 8, "#2a62a3"))
i = _id(); j = _id(); s += f'<clipPath id="{i}"><circle cx="{xs}" cy="{ys}" r="{b}"/></clipPath><linearGradient id="{j}" x1="0" x2="0" y1="0" y2="1"><stop offset=".46" stop-color="#4d566a"/><stop offset=".54" stop-color="#fffdf2"/></linearGradient>' + el(xs, ys, b, renk=f"url(#{j})", c=D, k=4)
# dönme oku yok; spot ve üç ayak
s += "".join(cizgi(230, 470, x, y, D, 15) + cizgi(230, 470, x, y, "#7b8791", 9) for x, y in ((120, 730), (340, 730), (236, 760))) + dik(219, 398, 22, 80, "#7b8791", 3, D, 3.5) + yol(f"M196 {Y-18}V400H264V{Y-18}", c=D, k=9)
s += g(yol("M-160-44Q-176 0-160 44L-40 56V-56z", "#2b3340", D, 4) + yol("M-40-56L0-72V72L-40 56z", "#3f4a5a", D, 4) + "".join(cizgi(xx, -38, xx, 38, "#4c5868", 5) for xx in (-140, -120, -100)) + el(2, 0, 15, 70, "#fffbe0", D, 4) + el(-4, 0, 60, 110, "#ffe98a", "none", 0, .0), 372, Y - 18)
# masanın önünde kronometre ve yazı tahtası (kişiler yerine)
x, y = 560, 700; s += el(x + 6, y + 10, 74, renk="#000", c="none", k=0, op=.3) + dik(x - 10, y - 92, 20, 24, "#aab4bc", 3, D, 3) + dik(x - 18, y - 106, 36, 18, "#8b98a4", 5, D, 3) + el(x, y, 72, renk="#d9dfe3", c=D, k=4) + el(x, y, 58, renk="#fff", c=D, k=3) + "".join(cizgi(x + 52 * cos(i2 * pi / 6), y + 52 * sin(i2 * pi / 6), x + 42 * cos(i2 * pi / 6), y + 42 * sin(i2 * pi / 6), K, 4) for i2 in range(12)) + cizgi(x, y, x + 26, y - 34, "#d5342c", 5) + el(x, y, 6, renk="#d5342c", c=D, k=2)
s += g(dik(6, 10, 250, 170, "#000", 8, "none", 0, .3) + dik(0, 0, 250, 170, "#b9824c", 8, D, 4) + dik(16, 18, 218, 140, "#fbfaf4", 2, D, 2.5) + dik(90, -8, 70, 26, "#aab4bc", 5, D, 3) + "".join(cizgi(32, 44 + i2 * 20, 218, 44 + i2 * 20, "#9fb1c2", 3) for i2 in range(6)) + g(dik(-70, -7, 130, 14, "#f3c33a", 2, D, 2.5) + cokgen([(60, -7), (84, 0), (60, 7)], "#f1d9b0", D, 2.5), 190, 120, 1, -30), 1400, 590, 1, 4)
R["P57"] = (W, H, s)

# ---------------- P62 çalışmayan iki model
w, h = 860, 600; ty = 500; r = 88; b = 22
s = oda(w, h, ty, "#3a4a52", "#5a6e76", "#9c7350", "#765338")
fx, fy = 212, 388; X, Yb = 650, 190; xs, ys = 400, 418
s += isik(fx, fy, 32, X, Yb - r + 3, 560, .85, .42); e, v = grad("#9c7350", "#765338"); s += e + dik(0, ty, w, h - ty, v, c="none", k=0) + cizgi(0, ty, w, ty, D, 4)
s += golge_bant(xs, ys - b, ys + b, X - 60, ys - 2, ys + 46, "#4d6068", .92)
s += dik(56, fy + 22, 112, ty - fy - 6, "#6d8f5a", 4, D, 3.5) + fener(fx, fy, .8)
s += el(xs, ty + 14, 40, 7, "#000", "none", 0, .3) + dik(xs - 24, ys + b - 6, 48, ty + 12 - ys - b + 6, "#d9a873", 5, D, 3.5) + "".join(el(xs + a, ys + b + c2, 3, 2, "#8a5f36", "none", 0) for a, c2 in ((-12, 14), (4, 26), (12, 10), (-6, 40), (10, 48))) + top(xs, ys, b, "#c3cad0", don=0)
s += el(X, ty + 18, 78, 11, "#000", "none", 0, .3) + dik(X - 60, Yb + r - 14, 120, ty + 14 - Yb - r + 14, "#c94f3c", 8, D, 4) + el(X, Yb + r - 12, 60, 10, "#dfe5e9", D, 3.5) + "".join(cizgi(X - 58, y, X + 58, y, "#8f2f22", 3) for y in (Yb + r + 24, ty - 12)) + cizgi(X - 44, Yb + r + 10, X - 44, ty, "#fff", 7, op=.35)
s += el(X - 48, ys + 22, 11, 26, "#0c0f16", "none", 0, .72) + top(X, Yb, r, "#3f86d0", don=-24)
m1 = s
ax = 300; s = oda(w, h, ty, "#2b3338", "#3f4b51", "#7a5a40", "#5a412e")
s += isik(212, ax, 34, 322, ax - 60, ax + 60, .9, .7) + dik(64, ax + 26, 108, ty - ax - 10, "#6d8f5a", 4, D, 3.5) + fener(212, ax, .8)
s += el(338, ty + 16, 46, 7, "#000", "none", 0, .3) + cokgen([(322, 130), (350, 112), (350, 508), (322, 520)], "#c99a63", D, 4) + el(326, ax, 6, 60, "#fff3a6", "none", 0, .8) + cokgen([(306, 520), (322, 486), (352, 486), (372, 512)], "#a9774a", D, 3.5)
s += el(490, ty + 14, 40, 7, "#000", "none", 0, .3) + cubuk(490, ax + b - 4, ty) + dik(462, ty - 8, 56, 20, "#8d6a4c", 4, D, 3.5) + top(490, ax, b, "#c3cad0", hal="karanlik")
s += el(X + 30, ty + 18, 78, 11, "#000", "none", 0, .3) + dik(X - 18, ax + r - 8, 96, ty + 14 - ax - r + 8, "#a8452f", 6, D, 4) + top(X + 30, ax, r, "#3f86d0", hal="karanlik")
R["P62"] = paneller([m1, s], w, h, 20)

bas(__file__, R)
