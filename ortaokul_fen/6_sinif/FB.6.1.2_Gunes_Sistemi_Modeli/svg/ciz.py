import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *
from svciz import _id
R = {}
cos, sin, pi = math.cos, math.sin, math.pi

# ---------------- gezegen topları
RENK = dict(merkur="#a3a8ad", venus="#f0dc9c", dunya="#3f9fd0", mars="#c4552f", jupiter="#ecd3a6", saturn="#f3dd96", uranus="#b5e6ec", neptun="#2f55b5")
def _golgelik(r, op=.34):
    i = _id(); return f'<radialGradient id="{i}" cx=".34" cy=".3" r=".82"><stop offset="0" stop-color="#fff" stop-opacity=".42"/><stop offset=".35" stop-color="#fff" stop-opacity="0"/><stop offset=".62" stop-color="#1a2436" stop-opacity="0"/><stop offset="1" stop-color="#1a2436" stop-opacity="{op}"/></radialGradient>' + el(0, 0, r, renk=f"url(#{i})", c="none", k=0)
def gez(ad, x, y, r, halka=None, k=None, renk=None, don=0):
    """Gezegen topu, merkezi (x,y)."""
    k = k or (2.5 if r < 30 else 3); c = _id(); b = renk or RENK[ad]; u = r / 100; ic = ""
    if ad == "merkur":
        for a, d, q in ((-40, -20, 22), (25, -50, 15), (30, 25, 26), (-25, 45, 16), (65, -10, 12), (-5, 5, 9), (-70, 25, 11)): ic += el(a, d, q, q * .9, "#868c93", "#70767d", 3)+ el(a + 3, d + 4, q * .7, q * .6, "#979da3", "none", 0)
    if ad == "venus":
        ic += yol("M-110-45Q-40-75 20-45T110-50V-20Q50-5 0-22T-110-14z", "#e2c479", "none", 0, .8) + yol("M-110 30Q-50 10 10 32T110 22V45Q40 66-20 48T-110 55z", "#e2c479", "none", 0, .8) + yol("M-60 78Q0 62 60 76", c="#d9b968", k=7)
    if ad == "dunya":
        ic += yol("M-72-62C-40-88-8-80-12-58C-14-42-34-44-32-26C-30-12-52-8-58-20C-66-36-92-40-72-62z", "#5aa85a", "#3f8547", 2.5) + yol("M-36 2C-14-6 2 10-2 28C-6 46-20 52-22 76C-34 72-44 44-46 28C-48 14-46 6-36 2z", "#5aa85a", "#3f8547", 2.5) + yol("M24-60C44-76 84-60 92-40C84-28 66-34 64-20C74-8 82 12 66 34C58 50 46 40 44 22C40 6 20 6 22-10C24-22 34-26 30-38C22-44 16-52 24-60z", "#5aa85a", "#3f8547", 2.5)
        ic += yol("M-88-14Q-50 0-16-14T40-6M-50 58Q-10 44 30 58T84 50M-20-78Q20-66 50-82", c="#fff", k=9, op=.9)
    if ad == "mars":
        ic += yol("M-90-10Q-50-40-10-18T60-20Q90-10 70 10Q30 26-10 12T-90-10z", "#9f3f22", "none", 0, .7) + yol("M-50 50Q-10 36 30 52Q10 70-30 66z", "#9f3f22", "none", 0, .6) + el(4, -96, 34, 14, "#f7efe8", "none", 0)
    if ad == "jupiter":
        for y0, h, q in ((-84, 12, "#c99b6b"), (-62, 18, "#a9693f"), (-32, 10, "#dcb482"), (-12, 24, "#b0734a"), (24, 12, "#d3a273"), (46, 18, "#a9693f"), (76, 12, "#c99b6b")):
            ic += yol(f"M-104 {y0}Q-60 {y0-6} -20 {y0}T60 {y0}T104 {y0-2}V{y0+h}Q60 {y0+h+6} 20 {y0+h}T-60 {y0+h}T-104 {y0+h}z", q, "none", 0)
        ic += el(38, 33, 21, 13, "#c65a3a", "#8f3d26", 3)
    if ad == "saturn":
        for y0, h, q in ((-66, 14, "#e2c273"), (-34, 10, "#e9cc84"), (30, 14, "#dcb966"), (62, 12, "#e2c273")): ic += dik(-104, y0, 208, h, q, c="none", k=0)
    if ad == "uranus": ic += yol("M-104-34Q0-22 104-34V-14Q0-2-104-14zM-104 34Q0 46 104 34V48Q0 60-104 48z", "#a0dae2", "none", 0, .8)
    if ad == "neptun": ic += yol("M-70-34Q-20-24 26-36M-20 34Q24 46 74 32", c="#8fb2f0", k=8, op=.9) + el(-24, 6, 24, 13, "#1f3d8c", "none", 0) + yol("M-104 60Q0 74 104 58V74Q0 90-104 76z", "#274aa3", "none", 0)
    s = f'<clipPath id="{c}"><circle r="{r}"/></clipPath>' + el(0, 0, r, renk=b, c="none", k=0) + f'<g clip-path="url(#{c})">' + g(ic, 0, 0, u, don or (-8 if ad != "dunya" else 0)) + '</g>' + _golgelik(r) + el(0, 0, r, renk="none", k=k)
    if halka is None: halka = ad == "saturn"
    if halka: s = halkali(s, r)
    return g(s, x, y)
def halkali(top, r, c1="#d8b46c", c2="#b98f4b", egim=-12):
    i = _id(); a, b, w = r * 1.62, r * .4, r * .3
    h = el(0, 0, a, b, "none", K, w + 6) + el(0, 0, a, b, "none", c1, w) + el(0, 0, a * 1.02, b * 1.02, "none", c2, w * .16) + el(0, 0, a * .94, b * .9, "none", "#f0d9a0", w * .1)
    return g(h, 0, 0, 1, egim) + top + f'<g transform="rotate({egim})"><clipPath id="{i}"><rect x="{-3*r}" y="0" width="{6*r}" height="{2*r}"/></clipPath><g clip-path="url(#{i})">{h}</g></g>'
def sari(x, y, r, c="#e39a12"):
    d, u = grad("#fff2a8", "#f7a81b", "r", "#ffd34a"); return d + el(x, y, r, renk=u, c=c, k=3)
def yarim_gunes(x, y, r, isin=False):
    """Düz yüzü solda x'te duran yarım küre."""
    d, u = grad("#ffe88a", "#f7a81b", "r"); return d + yol(f"M{x} {y-r}A{r} {r} 0 0 1 {x} {y+r}z", u, "#c9820c", 3) + yol(f"M{x+r*.25} {y-r*.7}A{r*.75} {r*.75} 0 0 1 {x+r*.66} {y-r*.2}", c="#fff", k=max(4, r * .06), op=.7)
def tas(x, y, b, q):
    n = q.randint(6, 8); a0 = q.random() * 6; f = q.uniform(.7, 1)
    p = [(round(x + b * q.uniform(.78, 1.1) * cos(a0 + i * 2 * pi / n), 1), round(y + f * b * q.uniform(.78, 1.1) * sin(a0 + i * 2 * pi / n), 1)) for i in range(n)]
    r = q.choice(["#9a9187", "#8a8580", "#b3a797", "#7d7a78", "#a68f78"]); t = min(p, key=lambda z: z[0] + z[1]); 
    return cokgen(p, r, K, 1.6 if b < 9 else 2.6) + cokgen([t, p[(p.index(t) + 1) % n], (round(x, 1), round(y, 1)), p[(p.index(t) - 1) % n]], "#fff", "none", 0, .22)
def kusak(cx, cy, rx, ry, n, b=(4, 8), sap=6, tohum=3):
    q = random.Random(tohum); s = ""; L = [2 * pi * (i + q.uniform(-.25, .25)) / n for i in range(n)]
    for a in sorted(L, key=lambda t: sin(t)):
        d = q.uniform(-sap, sap); s += tas(cx + (rx + d) * cos(a), cy + (ry + d * ry / rx) * sin(a), q.uniform(*b), q)
    return s
def tas_bant(x0, y0, x1, y1, n, b=(4, 9), tohum=2):
    q = random.Random(tohum); return "".join(tas(q.uniform(x0, x1), y0 + (y1 - y0) * (i + .5) / n, q.uniform(*b), q) for i in range(n))
def yigin(x, y, w, h, n, b, tohum=1):
    """Tabanı (x,y) olan taş yığını; arkadan öne, yukarıdan aşağı."""
    q = random.Random(tohum); L = []
    for i in range(n):
        t = i / (n - 1); yy = y - h * (1 - t); g2 = w / 2 * (.18 + .82 * t); L.append((x + q.uniform(-g2, g2), yy, q.uniform(*b)))
    return "".join(tas(a, d, c, q) for a, d, c in L)
def damar(x, y, w, h, renk="#a87846", n=6, tohum=1, op=.55):
    q = random.Random(tohum); s = ""
    for i in range(n):
        yy = y + h * (i + .5) / n; s += yol(f"M{x+6} {yy:.0f}C{x+w*.3:.0f} {yy+q.uniform(-9,9):.0f} {x+w*.65:.0f} {yy+q.uniform(-9,9):.0f} {x+w-6} {yy+q.uniform(-5,5):.0f}", c=renk, k=2, op=op)
    return s
def P(cx, cy, r, der, ry=None):  # der: sağdan saat yönünün tersine
    a = math.radians(der); return cx + r * cos(a), cy - (r if ry is None else ry) * sin(a)

# ---------------- P01 tabaklarda hamur
def tabak(x, y, r):
    return el(x + 8, y + 12, r, renk="#000", c="none", k=0, op=.16) + el(x, y, r, renk="#fdfdfb", k=4) + el(x, y, r * .97, renk="none", c="#dfe5e8", k=5) + el(x, y, r * .82, renk="#f6f8f8", c="#ccd5da", k=3)
def ekose(w, h, a, b, n):
    q = w / n; return dik(0, 0, w, h, a, c="none", k=0) + "".join(dik(i * q * 2, 0, q, h, b, c="none", k=0, op=.35) for i in range(n)) + "".join(dik(0, i * q * 2, w, q, b, c="none", k=0, op=.35) for i in range(n))
def hamur(ad, x, y, r): return el(x + r * .16, y + r * .2, r * 1.02, renk="#000", c="none", k=0, op=.2) + gez(ad, x, y, r)
B = 178  # Jüpiter; ötekiler gerçek oranla
R["P01"] = paneller([ekose(450, 450, "#fbeede", "#e8a990", 9) + tabak(225, 222, 208) + hamur(a, 225, 222, r) for a, r in (("dunya", B / 11), ("jupiter", B), ("merkur", 7.5), ("neptun", B / 11 * 3.9))], 450, 450)

# ---------------- P08 malzemeler
def ip_kangal(x, y, r):
    s = el(x + 8, y + 14, r + 14, (r + 14) * .97, "#000", "none", 0, .16)
    for i in range(6):
        q = r - i * 27
        if q < 20: break
        s += el(x, y, q, q * .96, "none", K, 29) + el(x, y, q, q * .96, "none", "#d9b880", 23)
        n = int(q * .42)
        for j in range(n):
            a = 2 * pi * j / n; s += cizgi(round(x + (q - 10) * cos(a), 1), round(y + (q - 10) * .96 * sin(a), 1), round(x + (q + 10) * cos(a + 9 / q), 1), round(y + (q + 10) * .96 * sin(a + 9 / q), 1), "#a77f45", 3)
    d = f"M{x+r*.98} {y+20}C{x+r+6} {y+r*.6} {x+r*.9} {y+r} {x+r*.62} {y+r*1.16}"
    return s + yol(d, c=K, k=30) + yol(d, c="#d9b880", k=24) + yol(d, c="#a77f45", k=20, ek='style="stroke-dasharray:3 9;stroke-linecap:butt"')
def bilye(x, y, r):
    d, u = grad("#e9fbff", "#4fa7bf", "r", "#9ddbe8"); return el(x + 4, y + r * .95, r * .9, r * .28, "#000", "none", 0, .18) + d + el(x, y, r, renk=u, k=3) + yol(f"M{x-r*.45} {y+r*.4}Q{x-r*.1} {y-r*.5} {x+r*.5} {y-r*.35}Q{x+r*.2} {y+r*.1} {x-r*.45} {y+r*.4}z", "#2f78a8", "none", 0, .75) + el(x - r * .35, y - r * .42, r * .2, r * .14, "#fff", "none", 0, .95)
def kopuk(x, y, r, tohum=4):
    q = random.Random(tohum); d, u = grad("#ffffff", "#cfd9df", "r", "#f4f8fa"); s = el(x + r * .12, y + r * .93, r * .85, r * .16, "#000", "none", 0, .15) + d + el(x, y, r, renk=u, k=4)
    for _ in range(46):
        a, t = q.random() * 6.28, r * .9 * math.sqrt(q.random()); s += yol(f"M{x+t*cos(a)-5:.0f} {y+t*sin(a):.0f}q5-5 10 0", c="#b7c4cc", k=2)
    return s
fon = lambda c, w=440, h=440: dik(0, 0, w, h, c, c="none", k=0)
R["P08"] = paneller([fon("#f4efe6") + el(220, 352, 190, 30, "#000", "none", 0, .14) + yigin(220, 350, 340, 200, 62, (11, 40), 7), fon("#e9f1f5") + kopuk(220, 215, 165), fon("#f1f0ea") + ip_kangal(212, 205, 160), fon("#eef2ea") + "".join(bilye(38 + 52 * i, 220, 24.5) for i in range(8))], 440, 440)

# ---------------- P14 yiyecekler
def karpuz(x, y, r):
    c = _id(); b = r * .93; s = golge(x, y + 3, r * 1.02) + f'<clipPath id="{c}"><ellipse cx="{x}" cy="{y-b}" rx="{r}" ry="{b}"/></clipPath>' + el(x, y - b, r, b, "#79b556", "none", 0) + f'<g clip-path="url(#{c})">'
    for i, t in enumerate((-.86, -.5, 0, .5, .86)):
        xx = x + r * t; w = r * (.2 if abs(t) < .6 else .13); q = t * r * .42
        p = [(xx + q * -abs(j / 5) * 1.0 + (w * (.75 if j % 2 else 1.1)) * (1 - abs(j / 6)), y - b + j / 6 * b * 1.04) for j in range(-6, 7)]; p2 = [(xx + q * -abs(j / 5) * 1.0 - (w * (.75 if j % 2 else 1.1)) * (1 - abs(j / 6)), y - b + j / 6 * b * 1.04) for j in range(6, -7, -1)]
        s += cokgen([(round(a, 1), round(d, 1)) for a, d in p + p2], "#2f6b35", "none", 0)
    s += '</g>' + g(_golgelik(1, .3), x, y - b, 1).replace('rx="1" ry="1"', f'rx="{r}" ry="{b}"') + el(x, y - b, r, b, "none", k=4)
    return s + yol(f"M{x} {y-2*b+2}q-2-16 12-24", c=K, k=11) + yol(f"M{x} {y-2*b+2}q-2-16 12-24", c="#8a9a4a", k=6)
def kiraz(x, y, r=27):
    d, u = grad("#f0606a", "#9c1226", "r", "#cf2338"); return golge(x, y + 2, r) + yol(f"M{x+2} {y-2*r+7}Q{x+4} {y-3.4*r} {x+r*.9} {y-4.3*r}", c="#4f7d3a", k=5) + d + yol(f"M{x} {y-2*r+7}C{x+r*.5} {y-2.3*r} {x+r*1.1} {y-1.9*r} {x+r} {y-r*.95}C{x+r*.95} {y-r*.2} {x+r*.4} {y} {x} {y}C{x-r*.4} {y} {x-r*.95} {y-r*.2} {x-r} {y-r*.95}C{x-r*1.1} {y-1.9*r} {x-r*.5} {y-2.3*r} {x} {y-2*r+7}z", u) + el(x - r * .42, y - r * 1.35, r * .2, r * .28, "#fff", "none", 0, .85)
def mercimek(x, y): return golge(x, y + 1, 12) + el(x, y - 6, 11, 6.5, "#c98a3d", k=2.5) + yol(f"M{x-6} {y-8}q5-3 9-1", c="#f0c98a", k=2.5)
def m14(L, ortu):
    s = masa(450, 420, 322, ortu, "#f7f3ea") + "".join(dik(i * 50 + (25 if j % 2 else 0) - 25, j * 40, 50, 40, "none", c="#e6dfd0", k=2) for i in range(11) for j in range(5)) + dik(0, 200, 450, 122, "#f7f3ea", c="none", k=0, op=0)
    for f, x in L: s += f(x, 372)
    return s
kz = lambda x, y: karpuz(x, y, 122)
R["P14"] = paneller([m14([(mercimek, 50), (kiraz, 130), (kz, 308)], "#b9d3c4"), m14([(kiraz, 55), (mercimek, 135), (kz, 308)], "#b9d3c4"), m14([(kiraz, 90), (kiraz, 225), (kiraz, 360)], "#b9d3c4"), m14([(kz, 142), (kiraz, 318), (mercimek, 400)], "#b9d3c4")], 450, 420)

# ---------------- P18 tavana asılı süs
W, H = 1800, 760
s = dik(0, 0, W, H, "#e6eef7", c="none", k=0) + "".join(dik(i * 120, 0, 60, H, "#dbe6f2", c="none", k=0) for i in range(15)) + dik(0, 0, W, 26, "#fbfbf8") 
s += "".join(cizgi(x, y, x, 150, "#7b8791", 4) for x, y in ((420, 26), (1420, 26))) + el(420, 26, 16, 8, "#aab4bc") + el(1420, 26, 16, 8, "#aab4bc")
s += dik(90, 142, 1690, 22, "#c99a6b", 10) + damar(110, 143, 1650, 20, n=2)
for (ad, r), i, ip in zip((("merkur", 15), ("venus", 34), ("dunya", 36), ("jupiter", 108), ("saturn", 60), ("uranus", 48), ("neptun", 46)), range(7), (250, 235, 260, 215, 250, 235, 260)):
    x = 345 + 226 * i; s += cizgi(x, 164, x, 164 + ip, "#5b6670", 3) + dik(x - 7, 138, 14, 30, "#8a6242", 4, k=2) + gez(ad, x, 164 + ip + r, r)
s += sari(110, 153, 96)
# beşik parmaklığı
s += dik(-10, 684, W + 20, 20, "#f7f1e4", 8) + "".join(dik(30 + i * 87, 704, 16, 70, "#f7f1e4", 4) for i in range(21))
R["P18"] = (W, H, s)

# ---------------- P21 okul bahçesi (üstten)
W, H = 1560, 860; cx, cy = 780, 430
s = dik(0, 0, W, H, "#d9d3c6", c="none", k=0) + "".join(cizgi(0, i * 86, W, i * 86, "#c8c1b2", 2) for i in range(1, 10)) + "".join(cizgi(i * 104, 0, i * 104, H, "#c8c1b2", 2) for i in range(1, 15))
s += dik(-5, -5, 190, H + 10, "#93c078") + dik(W - 185, -5, 190, H + 10, "#93c078")
q = random.Random(5)
def agac_ust(x, y, r, c="#4f9047"):
    s = el(x + 10, y + 14, r, renk="#000", c="none", k=0, op=.16); p = []
    d = "".join(("M" if i == 0 else "") + (f"{x+r*.88*cos(i*pi/5):.0f} {y+r*.88*sin(i*pi/5):.0f}" if i == 0 else "") + f"A{r*.34:.0f} {r*.34:.0f} 0 0 1 {x+r*.88*cos((i+1)*pi/5):.0f} {y+r*.88*sin((i+1)*pi/5):.0f}" for i in range(10))
    return s + yol(d + "z", c) + "".join(yol(f"M{x+r*a:.0f} {y+r*b:.0f}q{r*.12:.0f}-{r*.16:.0f} {r*.26:.0f} 0", c="#356b33", k=3) for a, b in ((-.5, -.2), (0, -.4), (.2, .1), (-.3, .3), (.1, .5), (-.1, 0))) + el(x - r * .3, y - r * .35, r * .3, r * .2, "#fff", "none", 0, .14)
s += agac_ust(85, 110, 74) + agac_ust(70, 400, 60, "#5b9a4b") + agac_ust(95, 720, 82) + agac_ust(W - 85, 200, 80, "#5b9a4b") + agac_ust(W - 80, 480, 58) + agac_ust(W - 95, 760, 72)
for x, y in ((250, 70), (1310, 790)): s += dik(x - 60 + 5, y - 20 + 8, 120, 42, "#000", 5, "none", 0, .15) + "".join(dik(x - 60, y - 20 + j * 14, 120, 12, "#b9814f", 3, k=2) for j in range(3))
RR = (150, 235, 315, 392)
s += "".join(el(cx, cy, r, renk="none", c="#ffffff", k=8) + el(cx, cy, r, renk="none", c="#b9c0c6", k=1.5) for r in RR) + el(cx + 8, cy + 12, 76, renk="#000", c="none", k=0, op=.2) + sari(cx, cy, 74) + yol(f"M{cx-74} {cy}Q{cx} {cy-34} {cx+74} {cy}M{cx} {cy-74}Q{cx+34} {cy} {cx} {cy+74}", c="#e39a12", k=3)
def ogrenci(x, y, yon, sapka, kazak):  # üstten: omuzlar + şapka; yon: yürüme yönü (ekran derecesi)
    s = el(4, 8, 25, 42, "#000", "none", 0, .16) + el(12, -30, 13, 8, "#f0c9a4", k=2.5) + el(-6, 32, 13, 8, "#f0c9a4", k=2.5) + el(0, 0, 21, 39, kazak) + el(3, 0, 27, 27, sapka) + el(3, 0, 17, 17, sapka) + el(-3, -6, 7, 5, "#fff", "none", 0, .4)
    return g(s, x, y, 1, yon)
def yay_ok(r, a0, a1):  # derece, saat yönünün tersi artar
    (x0, y0), (x1, y1) = P(cx, cy, r, a0), P(cx, cy, r, a1); t = math.radians(a1); L = 34
    tx, ty = -sin(t), -cos(t); nx, ny = cos(t), -sin(t)
    return yol(f"M{x0:.1f} {y0:.1f}A{r} {r} 0 0 0 {x1:.1f} {y1:.1f}", c="#111", k=11, ek='style="stroke-linecap:butt"') + cokgen([(round(x1 + tx * L, 1), round(y1 + ty * L, 1)), (round(x1 + nx * 19, 1), round(y1 + ny * 19, 1)), (round(x1 - nx * 19, 1), round(y1 - ny * 19, 1))], "#111", "#111", 1)
for r, a, sp, kz2, don in ((RR[0], 300, "#2f6fd0", "#e8ecef", 1), (RR[1], 160, "#d5342c", "#e8ecef", 1), (RR[3], 35, "#f08a1d", "#e8ecef", 1)):
    x, y = P(cx, cy, r, a); f = math.degrees(math.atan2(-cos(math.radians(a)), -sin(math.radians(a)))); s += yay_ok(r, a + 34 * 80 / r, a + 34 * 80 / r + 100 * 57.3 / r) + ogrenci(x, y, f, sp, kz2)
a = 235; x, y = P(cx, cy, RR[2], a); x1, y1 = P(cx, cy, RR[2] - 46, a); x2, y2 = P(cx, cy, 92, a)
s += ok(x1, y1, x2, y2, "#111", 11, uc=38) + ogrenci(x, y, math.degrees(math.atan2(cy - y, cx - x)), "#3a9a44", "#e8ecef")
R["P21"] = (W, H, s)

# ---------------- P27 ayakkabı kutusu
def kutu(w, h, ic, arka="#e9d2ae"):
    a = 34; return dik(0, 0, w, h, "#eef3f6", c="none", k=0) + dik(0, h - 46, w, 46, "#b98a5e", c="none", k=0) + cizgi(0, h - 46, w, h - 46) + golge(w / 2, h - 16, w * .47) + dik(18, 22, w - 36, h - 42, "#c99a63", 3, k=4) + dik(18 + a, 22 + a, w - 36 - 2 * a, h - 42 - 2 * a, arka) + cokgen([(18, 22), (w - 18, 22), (w - 18 - a, 22 + a), (18 + a, 22 + a)], "#b98549") + cokgen([(18, h - 20), (w - 18, h - 20), (w - 18 - a, h - 20 - a), (18 + a, h - 20 - a)], "#dcb27c") + cokgen([(18, 22), (18 + a, 22 + a), (18 + a, h - 20 - a), (18, h - 20)], "#cf9f66") + cokgen([(w - 18, 22), (w - 18 - a, 22 + a), (w - 18 - a, h - 20 - a), (w - 18, h - 20)], "#cf9f66") + ic
w, h = 880, 480; my = 236
def gri(x, y, r):
    d, u = grad("#f2f4f5", "#9aa3aa", "r", "#c6ccd1"); return d + el(x, y, r, renk=u)
ic1 = yarim_gunes(52, my, 92) + "".join(cizgi(192 + i * 82, 40, 192 + i * 82, my - 28, "#6b7782", 2.5) + gri(192 + i * 82, my, 28) for i in range(8))
ic2 = yarim_gunes(52, my, 92); 
for ad, x, r in (("merkur", 168, 9), ("venus", 206, 17), ("dunya", 254, 18), ("mars", 298, 13), ("jupiter", 436, 72), ("saturn", 584, 44), ("uranus", 694, 29), ("neptun", 772, 28)): ic2 += cizgi(x, 40, x, my - r, "#6b7782", 2.5) + gez(ad, x, my, r)
ic2 += tas_bant(326, 80, 354, 395, 24, (4, 9))
R["P27"] = paneller([kutu(w, h, ic1), kutu(w, h, ic2)], w, h, 24)

# ---------------- P31 dokunsal model
W, H = 1900, 620; by, my = 500, 270
s = duvar(W, H, "#dfe9e3") + dik(0, 540, W, 80, "#8fa79a", c="none", k=0) + cizgi(0, 540, W, 540)
s += dik(34, 552, W - 48, 18, "#000", 6, "none", 0, .16) + dik(24, by, W - 48, 58, "#c08a57", 8, k=4) + damar(40, by + 4, W - 80, 50, n=4)
def bej(x, y, r, kum, tohum=1, halka=False):
    d, u = grad("#fbf0dc", "#c9ad82", "r", "#ead3ab"); t = d + el(0, 0, r, renk=u, k=3); q = random.Random(tohum)
    if kum:
        n = int(26 + r * r / 9)
        for _ in range(n):
            a, z = q.random() * 6.283, (r - 1.5) * math.sqrt(q.random()); t += el(round(z * cos(a), 1), round(z * sin(a), 1), round(q.uniform(1.5, 3.1), 1), renk=q.choice(["#8a6a3e", "#a5824f", "#f8e9c6", "#6f5530"]), c="none", k=0)
        m = int(2 * pi * r / 6); t += "".join(el(round((r + 1) * cos(i * 2 * pi / m), 1), round((r + 1) * sin(i * 2 * pi / m), 1), q.uniform(1.8, 3.2), renk=q.choice(["#8a6a3e", "#a5824f", "#6f5530"]), c="none", k=0) for i in range(m))
    else: t += el(-r * .38, -r * .42, r * .26, r * .16, "#fff", "none", 0, .95, f'transform="rotate(-38 {-r*.38} {-r*.42})"') + yol(f"M{r*.3} {r*.78}A{r*.84} {r*.84} 0 0 0 {r*.8} {r*.26}", c="#fff", k=max(2.5, r * .06), op=.75)
    if halka: t = halkali(t, r, "#e0c79c", "#b89a6a")
    return g(t, x, y)
for i, (x, r) in enumerate(((265, 26), (365, 42), (485, 44), (590, 33), (790, 142), (1160, 104), (1460, 72), (1680, 70))):
    s += dik(x - 6, my + r - 4, 12, by - my - r + 4, "#8b98a4", 3, k=2.5) + el(x, by, 20, 6, "#6b7782") + bej(x, my, r, i < 3, i + 2, i == 5)
s += dik(48, my + 60, 20, by - my - 60, "#8b98a4") + yarim_gunes(40, my, 158)
R["P31"] = (W, H, s)

# ---------------- P34 karanlık odada ampul
W, H = 1700, 800
d, u = grad("#5b5236", "#1b2230", "r"); d = d.replace('cx=".36" cy=".32" r=".75"', 'cx=".5" cy=".42" r=".62"')
s = d + dik(0, 0, W, H, u, c="none", k=0); d, u = grad("#8a6a48", "#3b2f2a"); s += d + dik(0, 600, W, 200, u, c="none", k=0) + cizgi(0, 600, W, 600, "#12161f", 4)
bx, byy = 850, 300
def ay_dik(x, y, r, hx, hy, acik="#f5ecd6", koyu="#2b3240"):  # yalnız (hx,hy) yönü aydınlık
    a = math.degrees(math.atan2(hy - y, hx - x)); i, j = _id(), _id()
    return g(f'<clipPath id="{i}"><circle r="{r}"/></clipPath><linearGradient id="{j}" x1="0" x2="1" y1="0" y2="0"><stop offset=".40" stop-color="{koyu}"/><stop offset=".56" stop-color="{acik}"/><stop offset="1" stop-color="#fffbea"/></linearGradient>' + el(0, 0, r, renk=f"url(#{j})", c="#0f131b", k=3.5), x, y, 1, a)
def cubuk(x, y, r, ty): return el(x, ty, r * .75, r * .17, "#000", "none", 0, .35) + dik(x - 6, y + r - 3, 12, ty - y - r, "#c79a6b", 3, c="#12161f") + el(x, ty, r * .5, r * .15, "#6b5138", "#12161f", 3)
s += "".join(cizgi(bx + 150 * cos(a), byy + 150 * sin(a), bx + 205 * cos(a), byy + 205 * sin(a), "#ffe9a0", 6, op=.55) for a in (i * pi / 8 for i in range(16)) if not sin(a) > .8)
s += cubuk(220, 330, 78, 640) + ay_dik(220, 330, 78, bx, byy) + cubuk(1480, 330, 78, 640) + ay_dik(1480, 330, 78, bx, byy)
s += el(bx, 668, 120, 22, "#4a5560", "#12161f", 4) + dik(bx - 13, 470, 26, 198, "#7b8791", 4, c="#12161f") + dik(bx - 40, 436, 80, 44, "#4a5560", 8, c="#12161f") + el(bx, byy, 230, renk="#ffe36b", c="none", k=0, op=.18) + ampul(bx, 446, 74)
s += cubuk(520, 470, 92, 742) + ay_dik(520, 470, 92, bx, byy)
x, y, r = 1180, 470, 92; s += cubuk(x, y, r, 742) + el(x, y, 175, renk="#fff1a8", c="none", k=0, op=.22) + el(x, y, 135, renk="#fff1a8", c="none", k=0, op=.3) + "".join(cizgi(x + 112 * cos(a), y + 112 * sin(a), x + 165 * cos(a), y + 165 * sin(a), "#ffe27a", 7) for a in (i * pi / 8 for i in range(16)))
d, u = grad("#ffffff", "#ffd75e", "r", "#fff3b8"); s += d + el(x, y, r, renk=u, c="#c98a12", k=3.5) + g(ampul(0, 0, 24), x, y + 34)
R["P34"] = (W, H, s)

# ---------------- P37 pasta (üstten)
W, H = 1640, 920; cx, cy = 820, 460
s = dik(0, 0, W, H, "#f7d9de", c="none", k=0) + "".join(el(x * 80 + (40 if y % 2 else 0), y * 80 + 30, 7, renk="#fff", c="none", k=0, op=.8) for x in range(21) for y in range(12))
def catal(x, y): return dik(x - 7, y, 14, 200, "#cfd7dc", 7) + yol(f"M{x-24} {y-100}V{y-40}Q{x-24} {y+8} {x} {y+8}Q{x+24} {y+8} {x+24} {y-40}V{y-100}M{x-8} {y-100}V{y-40}M{x+8} {y-100}V{y-40}", c=K, k=13) + yol(f"M{x-24} {y-100}V{y-40}Q{x-24} {y+4} {x} {y+4}Q{x+24} {y+4} {x+24} {y-40}V{y-100}M{x-8} {y-100}V{y-40}M{x+8} {y-100}V{y-40}", c="#cfd7dc", k=7)
s += tabak(165, 250, 130) + tabak(1475, 670, 130) + catal(110, 590) + catal(210, 590) + catal(1430, 200) + catal(1530, 200)
s += el(cx + 10, cy + 14, 448, renk="#000", c="none", k=0, op=.18) + el(cx, cy, 448, renk="#fbfbf7", k=4) + el(cx, cy, 424, renk="#6b3f2a", k=4)
s += "".join(el(round(cx + 416 * cos(i * pi / 36), 1), round(cy + 416 * sin(i * pi / 36), 1), 15, renk="#8a5638", k=2.5) for i in range(72)) + el(cx, cy, 402, renk="#7c4a31", c="none", k=0)
YR = [86 + 43 * i for i in range(8)]
s += "".join(el(cx, cy, r, renk="none", c="#fffaf0", k=6) for r in YR)
q = random.Random(9); rm = (YR[1] + YR[2]) / 2
for i in range(44):
    a = 2 * pi * (i + q.uniform(-.3, .3)) / 44; rr = rm + q.uniform(-8, 8); X, Y = cx + rr * cos(a), cy + rr * sin(a); s += g(yol("M0-9Q7 0 8 6Q0 11-8 6Q-7 0 0-9z", "#2e1a12", "#180c07", 1.5) + el(-2, 0, 1.8, 3, "#8a5a44", "none", 0), round(X, 1), round(Y, 1), 1, q.randint(0, 359))
for r, a, b, c in zip(YR, (70, 200, 325, 130, 20, 245, 100, 170), (11, 13, 13, 12, 20, 19, 17, 17), ("#e55b7a", "#58b3e0", "#7bc460", "#f29a3a", "#a97be0", "#f2d13c", "#4fc2b0", "#e8604a")):
    X, Y = P(cx, cy, r, a); d, u = grad("#fff", c, "r", c); s += d + el(X + 2, Y + 4, b, renk="#000", c="none", k=0, op=.25) + el(X, Y, b, renk=u, k=2.5)
s += "".join(el(round(cx + 40 * cos(i * pi / 5), 1), round(cy + 40 * sin(i * pi / 5), 1), 14, renk="#ffd34a", c="#d99a17", k=2) for i in range(10)) + sari(cx, cy, 40) + yol(f"M{cx-20} {cy+4}Q{cx} {cy-26} {cx+20} {cy}Q{cx+4} {cy+18} {cx-8} {cy+4}", c="#e39a12", k=4)
R["P37"] = (W, H, s)

# ---------------- P45 park yolu
W, H = 1900, 660
s = gok(W, H, 330, yer="#9bc97c") + bulut(420, 80, .9) + bulut(1330, 95, 1.1) + yol(f"M0 330Q250 262 520 312T1100 296T1900 312V332H0z", "#86b56b", "none", 0)
for x, h in ((330, 250), (560, 215), (860, 270), (1110, 230), (1400, 265), (1610, 225), (1820, 255)): s += agac(x, 366, h, "#5b9a4b" if h % 2 else "#4f8f4a")
s += cokgen([(0, 430), (W, 430), (W, 588), (0, 588)], "#e6d8bd", "none", 0) + cizgi(0, 430, W, 430, "#b7a582", 5) + cizgi(0, 588, W, 588, "#b7a582", 7)
s += "".join(el(x, y, 9, 4, "#d3c29f", "none", 0) for x, y in ((60, 460), (260, 575), (460, 455), (840, 570), (1040, 470), (1180, 560), (1480, 462), (1560, 572), (1850, 480)))
def ayak(x, y, h=130):
    return golge(x + 6, y + 3, 38) + dik(x - 31, y - 16, 62, 16, "#a7adb0", 3) + yol(f"M{x-22} {y-16}L{x-18} {y-h+14}H{x+18}L{x+22} {y-16}z", "#c4c9cb") + dik(x - 27, y - h, 54, 14, "#aeb4b7", 3) + cizgi(x - 11, y - h + 24, x - 13, y - 26, "#fff", 4, op=.6)
def tunc(x, y, r=23):
    d, u = grad("#dff0ea", "#4f8f84", "r", "#86bfb2"); return d + el(x, y, r, renk=u)
AX = [285, 363, 441, 519, 790, 1010, 1320, 1790]
s += golge(118, 556, 105) + dik(58, 522, 120, 34, "#a7adb0", 4) + yol("M88 522L98 470H138L148 522z", "#c4c9cb") 
d, u = grad("#fff6bf", "#c78a12", "r", "#f3c33a"); s += d + el(118, 376, 104, renk=u, c="#8f6410", k=4)
s += "".join(ayak(x, 545) + tunc(x, 393) for x in AX)
q = random.Random(4); L = sorted([(652 + 92 * z * cos(a), 510 + 68 * z * sin(a), q.uniform(5, 20)) for z, a in ((q.random() ** .5, q.random() * 6.283) for _ in range(85))], key=lambda t: t[1]); s += el(652, 512, 108, 74, "#cbb894", "none", 0) + "".join(tas(a, b, c, q) for a, b, c in L)
s += "".join(yol(f"M{x} {y}q-3-16-9-20M{x} {y}q0-18 2-24M{x} {y}q4-14 10-17", c="#5f9a48", k=4) for x, y in ((90, 640), (400, 632), (760, 645), (1090, 630), (1430, 645), (1700, 634)))
R["P45"] = (W, H, s)

# ---------------- P48 iki yıldızlı karton (eğik yörüngeler)
W, H = 1640, 880; cx, cy = 820, 440
s = duvar(W, H, "#e8e2d6") + dik(34, 40, W - 60, H - 64, "#000", 6, "none", 0, .16) + dik(24, 26, W - 48, H - 52, "#1d2f5f", 6, k=5) + dik(42, 44, W - 84, H - 88, "none", 4, c="#5d76b8", k=3)
s += "".join(el(x, y, 15, renk=c, k=3) + el(x - 4, y - 5, 4, 3, "#fff", "none", 0, .8) for x, y, c in ((52, 54, "#d5342c"), (W - 52, 54, "#d5342c"), (52, H - 54, "#d5342c"), (W - 52, H - 54, "#d5342c")))
RX = [175, 240, 305, 370, 515, 590, 660, 728]; RY = [x * .5 for x in RX]
s += "".join(el(cx, cy, a, b, "none", "#ffffff", 3.5) for a, b in zip(RX, RY)) + kusak(cx, cy, 430, 215, 80, (5, 9), 11, 6)
for dx in (-58, 58): s += el(cx + dx, cy, 76, renk="#ffe36b", c="none", k=0, op=.16) + sari(cx + dx, cy, 50)
for ad, i, a, r in (("merkur", 0, 50, 12), ("venus", 1, 205, 18), ("dunya", 2, 330, 19), ("mars", 3, 130, 15), ("jupiter", 4, 12, 52), ("saturn", 5, 200, 44), ("uranus", 6, 310, 32), ("neptun", 7, 150, 31)):
    X, Y = P(cx, cy, RX[i], a, RY[i]); s += gez(ad, X, Y, r)
R["P48"] = (W, H, s)

# ---------------- P51 malzemeler (üstten)
W, H = 1760, 940
s = dik(0, 0, W, H, "#eceff1", c="none", k=0) + "".join(cizgi(0, i * 157, W, i * 157, "#dde2e5", 3) for i in range(1, 6))
def gl(d): return f'<g transform="translate(8,10)" opacity=".15">{d}</g>'
s += el(228, 268, 178, renk="#000", c="none", k=0, op=.15) + el(220, 256, 178, renk="#7fb0cf", k=4) + "".join(el(220, 256, r, renk="none", c="#5e93b5", k=4) for r in (162, 128, 60)) + yol("M95 190A142 142 0 0 1 170 122", c="#fff", k=9, op=.6)
s += tabak(600, 230, 170); q = random.Random(11); s += "".join(tas(600 + z * cos(a), 230 + z * sin(a), q.uniform(9, 19), q) for z, a in sorted(((112 * math.sqrt(q.random()), q.random() * 6.28) for _ in range(75)), key=lambda t: t[0] * sin(t[1])))
for i, (c, k2) in enumerate((("#f6cf3a", "#d9a91a"), ("#3f7fd6", "#2a5ca6"), ("#8a5a36", "#66401f"), ("#a3abb2", "#7f888f"))):
    x, y = 835 + (i % 2) * 172, 70 + (i // 2) * 176; s += dik(x + 7, y + 9, 150, 150, "#000", 10, "none", 0, .15) + dik(x, y, 150, 150, "#f8fafb", 10, op=1) + "".join(dik(x + 14 + j * 42, y + 14, 38, 122, c, 9, k2, 3) + cizgi(x + 24 + j * 42, y + 28, x + 24 + j * 42, y + 118, "#fff", 5, op=.45) for j in range(3)) + yol(f"M{x+8} {y+60}L{x+60} {y+8}M{x+90} {y+142}L{x+142} {y+90}", c="#fff", k=5, op=.6)
s += g(dik(8, 10, 430, 330, "#000", 2, "none", 0, .15) + dik(0, 0, 430, 330, "#c79c69", 2) + "".join(cizgi(10 + i * 20.5, 6, 10 + i * 20.5, 324, "#b38852", 2, op=.6) for i in range(21)), 1255, 70, 1, 3)
# tahta
s += dik(68, 790, 1640, 96, "#000", 6, "none", 0, .15) + dik(60, 780, 1640, 96, "#cf9f6b", 6, k=4) + damar(70, 784, 1620, 88, n=6)
# çubuklar
for i in range(8): s += g(cizgi(6, 9, 600, 9, "#000", 9, op=.12) + yol("M0-6H575L604 0L575 6H0z", "#e3bf86", k=2.5), 90, 508 + i * 30, 1, (-1, 0, 1, 0, 0, 1, 0, -1)[i] * .4)
# makas (uçları yuvarlak)
def makas(x, y, don=0, renk="#d5442f"):
    b = "M-10 10C-34-60-30-150-14-196Q-4-214 6-196C14-150 14-60 12 12z"
    s = g(yol(b, "#d3dbe0"), 0, 0, 1, 14) + g(yol("M-12 6C-14 50-30 60-34 84", c=K, k=26) + yol("M-12 6C-14 50-30 60-34 84", c=renk, k=20) + el(-44, 124, 36, 46, "none", K, 22) + el(-44, 124, 36, 46, "none", renk, 16), 6, 4, 1)
    s2 = ayna(s, 0); return g(gl(s + s2).replace("<g transform", "<g transform", 1) * 0 + s + s2 + el(0, 0, 10, renk="#8b98a4"), x, y, 1, don)
s += g(makas(0, 0, 0), 905, 612, .84, 18)
# tel makarası
x, y = 1330, 600; s += el(x + 9, y + 12, 134, renk="#000", c="none", k=0, op=.15) + "".join(el(x + (i % 3 - 1) * 4, y + (i % 2) * 4, 70 + i * 9, renk="none", c=K, k=8) + el(x + (i % 3 - 1) * 4, y + (i % 2) * 4, 70 + i * 9, renk="none", c="#c7cfd5" if i % 2 else "#aab4bc", k=4.5) for i in range(7)) + yol(f"M{x+124} {y}C{x+150} {y+90} {x+220} {y+20} {x+290} {y+70}T{x+350} {y+20}", c=K, k=8) + yol(f"M{x+124} {y}C{x+150} {y+90} {x+220} {y+20} {x+290} {y+70}T{x+350} {y+20}", c="#c7cfd5", k=4.5) + g(dik(-16, -36, 32, 72, "#4a5560", 6), x + 6, y - 97, 1, 0)
R["P51"] = (W, H, s)

# ---------------- P53 iki model
w, h = 870, 590
k1 = duvar(w, h, "#f3ecdd") + dik(0, 470, w, 120, "#7d9bb0", c="none", k=0) + cizgi(0, 470, w, 470) + dik(28, 494, 830, 22, "#000", 6, "none", 0, .16) + dik(20, 420, 830, 84, "#c99a6b", 6, k=4) + damar(30, 424, 810, 76, n=4)
k1 += "".join(gez(ad, x, 424 - r, r) for ad, x, r in (("merkur", 178, 11), ("venus", 217, 20), ("dunya", 265, 21), ("mars", 310, 15))) 
k1 += "".join(gez(ad, x, 424 - r, r) for ad, x, r in (("jupiter", 420, 88), ("saturn", 602, 55), ("uranus", 734, 36), ("neptun", 813, 34))) + sari(88, 424 - 68, 68)
cx, cy = 435, 292; k2 = dik(0, 0, w, h, "#b7cdb4", c="none", k=0) + "".join(cizgi(i * 74, 0, i * 74 - 60, h, "#a6bfa3", 4) for i in range(14))
k2 += el(cx + 9, cy + 12, 278, renk="#000", c="none", k=0, op=.16) + el(cx, cy, 278, renk="#e4c493", k=5) + "".join(yol(f"M{cx-math.sqrt(268**2-t*t):.0f} {cy+t}Q{cx} {cy+t+(9 if t%2 else -9)} {cx+math.sqrt(268**2-t*t):.0f} {cy+t}", c="#cfa66d", k=2) for t in range(-240, 250, 41))
B8 = [74 + 26.5 * i for i in range(8)]; k2 += "".join(el(cx, cy, r, renk="none", c="#5b4a36", k=2.5) for r in B8)
for r, a in zip(B8, (80, 215, 350, 125, 260, 35, 170, 305)): X, Y = P(cx, cy, r, a); k2 += cizgi(cx, cy, X, Y, K, 9) + cizgi(cx, cy, X, Y, "#aab4bc", 5)
for r, a in zip(B8, (80, 215, 350, 125, 260, 35, 170, 305)): X, Y = P(cx, cy, r, a); d, u = grad("#ffffff", "#d3dade", "r", "#ffffff"); k2 += d + el(X, Y, 13, renk=u, k=3)
k2 += sari(cx, cy, 44) + el(cx, cy, 8, renk="#8b98a4")
R["P53"] = paneller([k1, k2], w, h, 24)

# ---------------- P55 kumsal
W, H = 1860, 700
d, u = grad("#2f93c4", "#8fd6e2"); s = d + dik(0, 0, W, 190, u, c="none", k=0) + dik(0, 170, W, H - 170, "#f1dba6", c="none", k=0)
def kiyi(y, dx, renk, op): return yol(f"M0 {y}" + "".join(f"q{58} {-24 if (i+dx)%2 else 20} 116 0" for i in range(17)) + f"V0H0z", renk, "none", 0, op)
s += kiyi(222, 0, "#d8c088", .7) + kiyi(208, 0, "#ffffff", 1) + kiyi(192, 0, "#8fd6e2", 1) + kiyi(150, 1, "#5fb9d6", 1) + kiyi(96, 0, "#3a9ccb", 1) + kiyi(42, 1, "#2b84b8", 1)
q = random.Random(3); s += "".join(el(q.randint(0, W), q.randint(250, H), q.choice([2, 3]), renk=q.choice(["#d9bd7c", "#cfae68", "#fff3cf"]), c="none", k=0) for _ in range(330))
s += "".join(yol(f"M{x} {y}q60-16 130 0t130 0", c="#dcc286", k=4) for x, y in ((80, 300), (520, 640), (900, 300), (1300, 650), (1500, 290), (250, 660)))
# deniz topu
s += el(150, 530, 100, 22, "#000", "none", 0, .18) + sari(138, 432, 100) + yol("M138 332C70 370 70 494 138 532M138 332C206 370 206 494 138 532M138 332V532", c="#e39a12", k=4) + el(138, 338, 15, 9, "#fff6c9", "#c9820c", 3) + el(98, 378, 18, 12, "#fff", "none", 0, .75)
for i in range(8):
    x = 138 + 200 * (i + 1); y = 520; s += yol(f"M{x+2} {y}L{x+74} {y+22}", c="#000", k=8, op=.14) + el(x, y, 24, 8, "#e0c485", "#c2a35f", 3) + dik(x - 4, y - 172, 8, 172, "#a9784a", 3, k=2.5) + yol(f"M{x+4} {y-170}Q{x+36} {y-184} {x+62} {y-166}T{x+100} {y-160}L{x+88} {y-128}L{x+100} {y-98}Q{x+80} {y-92} {x+56} {y-104}T{x+4} {y-104}z", "#e8574a")
def yildizbalik(x, y, b, d): return g(yol("".join(("M" if i == 0 else "L") + f"{(b if i%2==0 else b*.42)*sin(i*pi/5):.0f} {-(b if i%2==0 else b*.42)*cos(i*pi/5):.0f}" for i in range(10)) + "z", "#f0925a", "#b85e2c", 8) + yol("".join(("M" if i == 0 else "L") + f"{(b if i%2==0 else b*.42)*sin(i*pi/5):.0f} {-(b if i%2==0 else b*.42)*cos(i*pi/5):.0f}" for i in range(10)) + "z", "#f0925a", "#f0925a", 5) + "".join(el(b * .5 * sin(i * 2 * pi / 5), -b * .5 * cos(i * 2 * pi / 5), 2.5, renk="#fbd0b0", c="none", k=0) for i in range(5)), x, y, 1, d)
def kabuk(x, y, b, d, c="#f7e6dc"): return g(yol(f"M0 {b*.6}L{-b*.9} {-b*.1}Q{-b} {-b*.8} 0 {-b*.85}Q{b} {-b*.8} {b*.9} {-b*.1}z", c, "#a87f6b", 3) + "".join(yol(f"M0 {b*.55}L{b*t} {-b*.72}", c="#cfa28c", k=2) for t in (-.6, -.3, 0, .3, .6)), x, y, 1, d)
s += yildizbalik(420, 630, 36, 14) + kabuk(700, 610, 26, -20) + kabuk(1120, 640, 22, 30, "#fbd9c4") + yildizbalik(1650, 640, 30, -20) + kabuk(330, 285, 20, 10) + kabuk(1290, 275, 24, -12) + yildizbalik(860, 640, 22, 40)
R["P55"] = (W, H, s)

# ---------------- P57 atık eşyalar (gerçek oranlı)
W, H = 1700, 580; ty = 468
s = masa(W, H, ty, "#a9744a", "#dfe7ea") + damar(0, ty + 40, W, 70, "#8a5a36", 3)
def gazete(x, y, r):
    q = random.Random(8); n = 17; p = [(round(x + r * q.uniform(.9, 1.05) * cos(i * 2 * pi / n), 1), round(y - r + r * q.uniform(.89, 1.02) * sin(i * 2 * pi / n), 1)) for i in range(n)]
    c = _id(); s = golge(x, y + 3, r) + cokgen(p, "#e9e6dc", k=4) + f'<clipPath id="{c}"><polygon points="{" ".join(f"{a},{b}" for a, b in p)}"/></clipPath><g clip-path="url(#{c})">'
    ic = [(round(x + r * .58 * q.uniform(.45, 1.2) * cos(i * 2 * pi / 8 + .3 + q.uniform(-.25, .25)), 1), round(y - r + r * .58 * q.uniform(.45, 1.2) * sin(i * 2 * pi / 8 + .3 + q.uniform(-.25, .25)), 1)) for i in range(8)]; m = (x + 38, y - r - 26)
    T = []
    for i in range(8):
        a, b = ic[i], ic[(i + 1) % 8]; T += [(a, b, m)]; o1, o2 = p[(2 * i + 1) % n], p[(2 * i + 3) % n]; T += [(a, b, o2), (a, o1, o2)]
    for i, t in enumerate(T): s += cokgen(t, ("#f3f0e7", "#d9d5c8", "#e6e2d6", "#cbc7ba")[i % 4], "#8d897d", 2.5)
    for i, t in enumerate(T):  # satır izleri
        gx, gy = sum(a for a, b in t) / 3, sum(b for a, b in t) / 3; z = q.randint(0, 179)
        s += g("".join(cizgi(-24, j * 9 - 14, 24 - (j == 3) * 18, j * 9 - 14, "#9b978b", 3) for j in range(4)), gx, gy, .8 if i % 3 == 0 else .62, z)
    s += '</g>'; return s + cokgen(p, "none", k=4) + g(_golgelik(r, .22), x, y - r)
def dugme(x, y, r):
    d, u = grad("#7fd0c4", "#2f8c80", "r"); return golge(x, y + 2, r) + d + el(x, y - r, r, renk=u) + el(x, y - r, r * .72, renk="none", c="#1f6f65", k=2) + "".join(el(x + a * r * .26, y - r + b * r * .26, r * .12, renk="#164f48", c="none", k=0) for a in (-1, 1) for b in (-1, 1))
def kapak(x, y, w=62, h=30): return golge(x, y + 2, w * .55) + yol(f"M{x-w/2} {y}V{y-h+8}Q{x-w/2} {y-h} {x-w/2+8} {y-h}H{x+w/2-8}Q{x+w/2} {y-h} {x+w/2} {y-h+8}V{y}z", "#d5342c") + "".join(cizgi(x - w / 2 + 6 + i * (w - 12) / 9, y - h + 9, x - w / 2 + 6 + i * (w - 12) / 9, y - 5, "#8f1d18", 2) for i in range(10)) + cizgi(x - w / 2 + 9, y - h + 5, x + w / 2 - 9, y - h + 5, "#ff9a90", 2.5)
def yumak(x, y, r, c="#8d6bc0", k="#5f4290"):
    i = _id(); s = golge(x, y + 3, r) + f'<clipPath id="{i}"><circle cx="{x}" cy="{y-r}" r="{r}"/></clipPath>' + el(x, y - r, r, renk=c, c="none", k=0) + f'<g clip-path="url(#{i})">'
    for don, dy in ((-35, 0), (40, 0), (100, 0)):
        t = "".join(yol(f"M{-r*1.1} {j*r*.13+(-r*.95 if don==-35 else (r*.1 if don==40 else r*.35)):.1f}Q0 {j*r*.13+(-r*.95 if don==-35 else (r*.1 if don==40 else r*.35))-r*.32:.1f} {r*1.1} {j*r*.13+(-r*.95 if don==-35 else (r*.1 if don==40 else r*.35)):.1f}", c=k, k=2.6) for j in range(8)); s += g(t, x, y - r, 1, don)
    return s + '</g>' + g(_golgelik(r, .25), x, y - r) + el(x, y - r, r, renk="none", k=3.5) + yol(f"M{x+r*.6} {y-r*.25}C{x+r*1.1} {y+4} {x+r*1.3} {y-14} {x+r*1.7} {y+4}", c=K, k=8) + yol(f"M{x+r*.6} {y-r*.25}C{x+r*1.1} {y+4} {x+r*1.3} {y-14} {x+r*1.7} {y+4}", c=c, k=4)
s += dugme(212, ty + 22, 20) + gazete(637, ty + 28, 205) + kapak(1062, ty + 22, 68, 32) + yumak(1470, ty + 26, 88)
R["P57"] = (W, H, s)

# ---------------- P59 poster ve kollu düzenek
w, h = 870, 600
p1 = duvar(w, h, "#e9ddc9") + dik(0, 540, w, 60, "#b98a5e", c="none", k=0) + dik(0, 528, w, 14, "#fbf6ec") + dik(38, 72, 806, 420, "#000", 3, "none", 0, .14) + dik(30, 60, 806, 420, "#22356b", 3, k=4) + dik(44, 74, 778, 392, "none", 2, "#dbe3f5", 3) + g(yildizlar(770, 380, 45, 7), 48, 78)
i = _id(); p1 += f'<clipPath id="{i}"><rect x="46" y="76" width="774" height="388"/></clipPath><g clip-path="url(#{i})">' + sari(58, 270, 108) + '</g>'
p1 += "".join(gez(a, x, 270, r) for a, x, r in (("merkur", 196, 9), ("venus", 236, 18), ("dunya", 286, 19), ("mars", 330, 13), ("jupiter", 440, 78), ("saturn", 606, 48), ("uranus", 718, 30), ("neptun", 784, 29)))
p1 += "".join(dik(x - 24, y - 12, 48, 24, "#f4e7b8", 2, c="#cdb978", k=2, op=.9, ek=f'transform="rotate({d} {x} {y})"') for x, y, d in ((34, 64, -45), (832, 64, 45), (34, 476, 45), (832, 476, -45)))
def carkli(x, y, r, dis, c="#d9ae4a", oval=.3):
    q = "".join(cokgen([(round(x + rr * cos(a + s), 1), round(y + oval * rr * sin(a + s), 1)) for rr, s in ((r, -.07 * 24 / dis), (r + 11, -.04 * 24 / dis), (r + 11, .04 * 24 / dis), (r, .07 * 24 / dis))], c, K, 2) for a in (j * 2 * pi / dis for j in range(dis)))
    return el(x, y + 13, r + 4, (r + 4) * oval, "#8f6a1f", K, 3) + q + el(x, y, r, r * oval, c, K, 3) + el(x, y, r * .7, r * .7 * oval, "#c2943a", K, 2) + el(x, y, r * .2, r * .2 * oval, "#8f6a1f", K, 2)
cx = 420; p2 = masa(w, h, 520, "#6b4a35", "#dce6ea") + golge(cx, 556, 330) + yol(f"M{cx-250} 556Q{cx-240} 500 {cx-150} 496H{cx+150}Q{cx+240} 500 {cx+250} 556z", "#a87a2c") + dik(cx - 262, 546, 524, 16, "#c2943a", 5)
p2 += carkli(cx + 165, 470, 78, 22) + cizgi(cx + 165, 470, cx + 165, 496, K, 4) + carkli(cx, 484, 128, 32) + dik(cx - 13, 215, 26, 262, "#d9b25a", 4) + carkli(cx, 432, 82, 22) + carkli(cx, 396, 56, 16)
# yandaki el kolu
p2 += dik(cx + 245, 520, 62, 14, "#8b98a4", 4) + dik(cx + 298, 452, 16, 84, "#c2943a", 6) + dik(cx + 304, 436, 66, 26, "#7a3b2a", 10)
top = (("#c9cdd1", 95, -1, 256, 21), ("#e8d7a0", 140, 1, 271, 22), ("#5aa7c9", 190, -1, 286, 23), ("#c9694a", 235, 1, 301, 22), ("#d9b48a", 290, -1, 316, 25), ("#e6cf86", 330, 1, 331, 25), ("#a9dbe2", 380, -1, 346, 24), ("#5474c4", 385, 1, 361, 24))
for c, L, yon, yy, r in top:
    ex = cx + yon * L; p2 += dik(min(cx, ex), yy - 5, L, 10, "#d9b25a", 4, k=2.5) + dik(ex - 4, 205 + r - 3, 8, yy - 205 - r + 7, "#d9b25a", 2, k=2.5) + kure(ex, 205, r, c)
p2 += "".join(dik(cx - 19, yy - 9, 38, 14, "#c2943a", 4, k=2.5) for *_, yy, r in top)
d, u = grad("#fff6bf", "#c78a12", "r", "#f3c33a"); p2 += d + el(cx, 160, 64, renk=u, c="#8f6410", k=4)
# dönme oku
p2 += yol(f"M{cx+150} 116A170 46 0 1 1 {cx+168} 74", c="#c62828", k=9, ek='style="stroke-linecap:butt"') * 0
X0, Y0 = cx, 122
def _e(t): return X0 + 190 * cos(t), Y0 + 62 * sin(t)
pts = [_e(math.radians(a)) for a in range(158, 361 + 18, 4)]
p2 += yol("M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in pts), c="#c62828", k=9, ek='style="stroke-linecap:butt"'); a, b = pts[-1]; t = math.atan2(b - pts[-3][1], a - pts[-3][0])
p2 += cokgen([(round(a + 30 * cos(t), 1), round(b + 30 * sin(t), 1)), (round(a + 17 * sin(t), 1), round(b - 17 * cos(t), 1)), (round(a - 17 * sin(t), 1), round(b + 17 * cos(t), 1))], "#c62828", "#c62828", 1)
R["P59"] = paneller([p1, p2], w, h, 24)

# ---------------- P61 müze vitrini
W, H = 1860, 680
s = duvar(W, H, "#c9b9a0") + dik(0, 0, W, 40, "#8f7a5c", c="none", k=0) + dik(0, 612, W, 68, "#7a5f48", c="none", k=0) + cizgi(0, 612, W, 612)
s += dik(44, 44, W - 88, 40, "#6d4a31", 6, k=4) + dik(60, 84, W - 120, 446, "#14161d", 0, k=5) + cokgen([(60, 530), (W - 60, 530), (W - 60, 440), (60, 440)], "#1d2029", "none", 0) + cizgi(60, 440, W - 60, 440, "#2f3442", 3)
s += "".join(yol(f"M{100+i*140} 88Q{112+i*140} 260 {98+i*140} 436", c="#20242f", k=12) for i in range(13)) + dik(30, 530, W - 60, 58, "#6d4a31", 6, k=4) + dik(30, 588, W - 60, 40, "#573a26", 4, k=4) + "".join(dik(90 + i * 850, 540, 780, 36, "none", 4, "#8f6a4a", 3) for i in range(2)) 
my = 285
def stand(x, r): return dik(x - 4, my + r - 3, 8, 480 - my - r, "#c9a24a", 2, k=2) + el(x, 478, 26 if r > 30 else 16, 7 if r > 30 else 5, "#c9a24a", k=2.5)
d, u = grad("#fff6bf", "#c78a12", "r", "#f3c33a"); s += stand(185, 105) + d + el(185, my, 105, renk=u, c="#8f6410", k=4)
def uydu(x, y, r): d, u = grad("#ffffff", "#b9bdc2", "r", "#e6e8ea"); return d + el(x, y, r, renk=u, k=2)
for ad, x, r in (("merkur", 352, 15), ("venus", 450, 28), ("dunya", 540, 30), ("mars", 632, 21), ("jupiter", 908, 124), ("saturn", 1212, 86), ("uranus", 1465, 54), ("neptun", 1660, 52)): s += stand(x, r) + gez(ad, x, my, r)
def tel(x0, y0, x1, y1): return cizgi(x0, y0, x1, y1, "#d9b25a", 3)
s += tel(362, my - 11, 382, my - 34) + uydu(388, my - 41, 10) + tel(646, my - 15, 664, my - 38) + uydu(669, my - 43, 7) + tel(618, my + 16, 600, my + 40) + uydu(596, my + 45, 7)
s += tas_bant(712, 110, 758, 470, 30, (5, 12), 8)
s += cokgen([(60, 84), (300, 84), (60, 420)], "#fff", "none", 0, .07) + cokgen([(1180, 84), (1300, 84), (980, 530), (860, 530)], "#fff", "none", 0, .06) + dik(60, 84, W - 120, 446, "none", 0, "#a9c4d1", 5)
R["P61"] = (W, H, s)

# ---------------- P63 plastik çemberli tahta (eğik bakış)
W, H = 1760, 900; cx, cy = 880, 430; o = .5
s = dik(0, 0, W, H, "#5f7f8c", c="none", k=0) + "".join(dik(0, i * 150, W, 4, "#54727e", c="none", k=0) for i in range(1, 6))
s += el(cx + 6, cy + 56, 850, 850 * o - 10, "#000", "none", 0, .2) + el(cx, cy + 32, 850, 850 * o - 24, "#a87846", k=4) + el(cx, cy, 850, 850 * o - 24, "#e0bb85", k=4)
q = random.Random(2)
for t in range(-370, 380, 53): xx = 835 * math.sqrt(max(0, 1 - (t / 390) ** 2)); s += yol(f"M{cx-xx:.0f} {cy+t}C{cx-xx*.3:.0f} {cy+t+q.randint(-10,10)} {cx+xx*.3:.0f} {cy+t+q.randint(-10,10)} {cx+xx:.0f} {cy+t}", c="#c99f66", k=2.5)
RX = [165, 245, 325, 405, 545, 632, 715, 795]; o2 = .47
s += "".join(el(cx, cy, r, r * o2, "none", "#4b3a28", 3.5) for r in RX)
s += el(cx + 4, cy + 9, 475, 475 * o2, "none", "#000", 24, .18) + el(cx, cy, 475, 475 * o2, "none", K, 29) + el(cx, cy, 475, 475 * o2, "none", "#9aa3aa", 23) + el(cx, cy - 4, 475, 475 * o2, "none", "#d3d9dd", 6)
T = [("gunes", cx, cy, 78)]
for ad, i, a, r in (("merkur", 0, 215, 13), ("venus", 1, 60, 24), ("dunya", 2, 315, 26), ("mars", 3, 165, 18), ("jupiter", 4, 20, 64), ("saturn", 5, 196, 50), ("uranus", 6, 118, 38), ("neptun", 7, 318, 38)): X, Y = P(cx, cy, RX[i], a, RX[i] * o2); T.append((ad, X, Y, r))
for ad, X, Y, r in sorted(T, key=lambda t: t[2]): s += el(X + r * .25, Y + 2, r * .95, r * .3, "#000", "none", 0, .25) + (sari(X, Y - r + 8, r) if ad == "gunes" else gez(ad, X, Y - r * .85, r))
R["P63"] = (W, H, s)

# ---------------- P65 dağılmış model
W, H = 1860, 800
s = dik(0, 0, W, 250, "#dfe8dc", c="none", k=0) + dik(0, 226, W, 24, "#fbfaf4") + dik(0, 250, W, H - 250, "#d8bd97", c="none", k=0)
for j, y in enumerate((250, 340, 440, 550, 670)): s += cizgi(0, y, W, y, "#bd9f76", 3) + "".join(cizgi(x + (j % 2) * 160, y, x + (j % 2) * 160 - 0, y + (90, 100, 110, 120, 130)[j], "#bd9f76", 3) for x in range(120, W, 330))
s += dik(62, 432, 1762, 26, "#000", 6, "none", 0, .16) + dik(50, 372, 1760, 66, "#b98a5e", 5, k=4) + cokgen([(50, 372), (84, 338), (1776, 338), (1810, 372)], "#cf9f6b", k=4) + damar(60, 376, 1740, 58, "#94683f", 3)
for i in range(8): x = 330 + i * 200; s += el(x, 356, 17, 7, "#4b3420", k=2.5) + dik(x - 5, 168, 10, 188, "#e3bf86", 3, k=2.5) + yol(f"M{x-5} 172L{x} 156L{x+5} 172z", "#e3bf86", k=2.5)
s += dik(52, 330, 26, 30, "#8b98a4", 2) + yarim_gunes(56, 232, 118)
# taş torbası
s += el(1660, 746, 170, 20, "#000", "none", 0, .13)
YB = 690
for ad, x, y, r in (("jupiter", 165, 700, 116), ("merkur", 335, 690, 17), ("neptun", 455, 730, 56), ("mars", 580, 670, 24), ("saturn", 765, 712, 80), ("dunya", 955, 735, 34), ("uranus", 1085, 690, 58), ("venus", 1215, 725, 32)): s += el(x + r * .2, y + 2, r * 1.02, r * .2 + 2, "#000", "none", 0, .2) + gez(ad, x, y - r, r, don=(24 if ad == "jupiter" else 0))
s += yol("M1772 742C1800 700 1806 610 1770 560C1720 540 1640 560 1600 590C1560 600 1530 596 1512 604C1520 640 1524 690 1508 738C1560 752 1700 756 1772 742z", "#c9a06a", k=4) + yol("M1770 560Q1700 600 1712 742M1690 566Q1640 640 1650 748M1610 588Q1590 660 1596 746", c="#a47b45", k=3) + el(1512, 672, 20, 66, "#5f4526", k=4) + yol("M1772 560q26-10 38-34M1772 566q30 4 44-8", c="#8a5a36", k=6)
q = random.Random(12); L = sorted([(1512 - abs(q.gauss(0, 1)) * 85, q.uniform(655, 765), q.uniform(6, 17)) for _ in range(44)], key=lambda t: t[1]); s += "".join(tas(max(a, 1300), b, c, q) for a, b, c in L)
R["P65"] = (W, H, s)

bas(__file__, R)
