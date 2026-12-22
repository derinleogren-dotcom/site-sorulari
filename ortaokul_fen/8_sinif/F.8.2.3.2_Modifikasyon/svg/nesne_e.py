"""svciz.py üstüne ek nesneler (biyoloji/deney malzemeleri). (x, y) = taban ortası; yatık nesnelerde merkez."""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *
import random, math
def tezgah(W, H, y, renk="#dfe4e8", arka="#cfe0ea", on=46, onrenk=None, damar=False):
    """Hafif yukarıdan bakış: y'den aşağısı tabla yüzeyi, en altta ön kenar."""
    s = duvar(W, H, arka) + dik(0, y, W, H - y, renk, c="none", k=0)
    if damar:
        r = random.Random(7)
        for i in range(12):
            yy = y + 18 + i * (H - on - y - 20) / 12; s += yol(f"M0 {yy:.0f}q{W*.2:.0f} {r.randint(-9,9)} {W*.45:.0f} 0t{W*.6:.0f} {r.randint(-6,6)}", c="#000", k=2, op=.09)
    s += dik(0, y, W, 9, "#fff", c="none", k=0, op=.35) + cizgi(0, y, W, y, K, 3)
    return s + dik(0, H - on, W, on, onrenk or renk, c="none", k=0) + dik(0, H - on, W, on, "#000", c="none", k=0, op=.17) + cizgi(0, H - on, W, H - on, K, 2.5)
def kirpy(R, y0, y1):
    """(W,H,svg) görselini düşeyde kırp."""
    return R[0], y1 - y0, g(R[2], 0, -y0)
def sil(L, renk, k=3, c=K):
    """Birleşik siluet: L içinde path d ya da (d, kalınlık) çizgisi."""
    a = b = ""
    for z in L:
        if isinstance(z, tuple):
            a += yol(z[0], c=c, k=z[1] + 2 * k); b += yol(z[0], c=renk, k=z[1])
        else: a += yol(z, c, c, 2 * k); b += yol(z, renk, "none", 0)
    return a + b
def _cap(x, y, r): return f"M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0z"
def oval(x, y, a, b): return f"M{x-a} {y}a{a} {b} 0 1 0 {2*a} 0a{a} {b} 0 1 0 {-2*a} 0z"
def makas(x, y, b=1, don=0, renk="#d9583c", ac=11):
    def y1(q): return yol("M-9 14L4-132Q12-140 16-128L13 12z", "#c9d2d9") + cizgi(9, -118, 6, 0, "#fff", 3, op=.8) + yol("M-9 8L13 8Q10 34-14 52L-30 46Q-12 30-9 8z", q) + el(-34, 82, 23, 35, "none", K, 17) + el(-34, 82, 23, 35, "none", q, 11)
    return g(g(y1(renk), 0, 0, 1, ac) + ayna(g(y1(renk), 0, 0, 1, ac), 0) + el(0, 0, 7, renk="#8b98a4"), x, y, b, don)
def cimbiz(x, y, b=1, don=0, ac=1):
    """(x,y) uçların ortası; gövde yukarı."""
    A = f"M0-230C-26-200-24-110-{4+4*ac} 0"; B = f"M0-230C26-200 24-110 {4+4*ac} 0"
    return g(sil([(A, 9), (B, 9), ("M0-232V-196", 15)], "#c3ccd3", 2.5) + yol("M-17-170Q-19-110-9-40", c="#fff", k=2.5) + yol("M-15-140h-5m6 12h-5m6 12h-5M15-140h5m-6 12h5m-6 12h5", c=K, k=2), x, y, b, don)
def damlalik(x, y, b=1, don=0, dolu=0, renk="#e8d98a"):
    """(x,y) uç; yukarı doğru."""
    s = yol("M-4 0L-9-34V-150H9V-34L4 0z", "#e6f1f7") + (yol("M-3-3L-7-34V-90H7V-34L3-3z", renk, "none", 0) if dolu else "")
    return g(s + dik(-13, -162, 26, 16, "#a93a30", 4) + yol("M-11-160C-20-190-18-228 0-228S20-190 11-160z", "#cf4d3f") + cizgi(-5, -210, -6, -180, "#fff", 4, op=.5), x, y, b, don)
def kronometre(x, y, r=62):
    s = dik(-9, -r - 26, 18, 22, "#8b98a4", 3) + dik(-15, -r - 36, 30, 14, "#c0392b", 4) + g(dik(-6, -r - 16, 12, 14, "#8b98a4", 2), 0, 0, 1, 42) + el(0, 0, r, renk="#5b6770", k=3.5) + el(0, 0, r * .8, renk="#fdfdfb", k=2)
    s += "".join(cizgi(r * .74 * math.sin(a), -r * .74 * math.cos(a), r * (.58 if i % 5 == 0 else .67) * math.sin(a), -r * (.58 if i % 5 == 0 else .67) * math.cos(a), K, 3 if i % 5 == 0 else 1.2) for i in range(60) for a in [i * math.pi / 30])
    return g(el(6, 10, r, renk="#000", c="none", k=0, op=.13) + s + cizgi(0, 0, 0, -r * .55, "#c62828", 4) + el(0, 0, 5, renk="#c62828", c="none", k=0), x, y)
def dijital(x, y, w=150, h=104, renk="#f4f6f8", don=0):
    """Ekranı boş dijital zamanlayıcı/kronometre; (x,y) taban ortası."""
    return g(golge(0, 3, w * .52) + dik(-w / 2, -h, w, h, renk, 16, k=3.5) + dik(-w * .39, -h * .85, w * .78, h * .42, "#a9bcae", 5) + cizgi(-w * .33, -h * .76, -w * .1, -h * .76, "#fff", 4, op=.6) + "".join(el(w * q, -h * .2, h * .1, renk=c) for q, c in ((-.26, "#d9583c"), (0, "#5b6770"), (.26, "#3f8fe0"))), x, y, 1, don)
def gozluk(x, y, b=1, don=0):
    p = "M-92-26Q-92-46-70-46H70Q92-46 92-26V6Q92 40 56 40H38Q22 40 14 20Q0 2-14 20Q-22 40-38 40H-56Q-92 40-92 6z"
    return g(yol("M-90-14C-150-60-110-92 0-92S150-60 90-14", c=K, k=17) + yol("M-90-14C-150-60-110-92 0-92S150-60 90-14", c="#3f6fb0", k=11) + yol(p, "#5f9fd6", k=3.5) + g(yol(p, "#e4f4fb", k=2.5), 0, -1, .82) + yol("M-58-22L-34 14M-42-26L-26-2M34-24L56 12", c="#fff", k=6), x, y, b, don)
def bantrulo(x, y, r=52, renk="#e8d59a", ic="#f7f3e6"):
    """Yatık bant rulosu, hafif yukarıdan."""
    return g(golge(0, r * .62 + 4, r) + yol(f"M{-r} 0V{r*.45}A{r} {r*.55} 0 0 0 {r} {r*.45}V0z", renk) + el(0, 0, r, r * .55, renk) + el(0, 0, r * .66, r * .36, "#b98d5c") + el(0, 4, r * .56, r * .27, ic, K, 2) + yol(f"M{r-3} 6l26 16 -4 {r*.42} -24-12z", renk), x, y)
def folyorulo(x, y, w=210, r=34, renk="#cfd7dd", koyu="#9fabb4", acik=70, don=0):
    d, u = grad("#ffffff", koyu, "y", renk)
    s = golge(0, r + 4, w * .56) + d + yol(f"M{-w/2} {-r}H{w/2}A{r*.42} {r} 0 0 1 {w/2} {r}H{-w/2}z", u) + yol(f"M{-w/2} {r-6}L{-w/2-16} {r+acik}H{w/2-16}L{w/2} {r-6}z", renk) + yol(f"M{-w*.3} {r+acik*.3}l40 8M{-w*.05} {r+acik*.62}l50-7M{w*.18} {r+acik*.35}l38 9", c="#fff", k=4)
    return g(s + el(-w / 2, 0, r * .42, r, renk) + el(-w / 2, 0, r * .2, r * .48, "#b98d5c"), x, y, 1, don)
def sunger(x, y, w=170, h=62, d=54, renk="#f6d04d", tohum=1):
    r = random.Random(tohum); s = golge(d * .3, 2, w * .62) + dik(-w / 2, -h, w, h, renk, 6) + cokgen([(-w / 2 + 3, -h), (-w / 2 + d, -h - d * .62), (w / 2 + d, -h - d * .62), (w / 2 - 1, -h)], "#fbe184") + cokgen([(w / 2, -h), (w / 2 + d, -h - d * .62), (w / 2 + d, -d * .62), (w / 2, -4)], "#d9ae2e")
    for _ in range(26): s += el(r.uniform(-w * .44, w * .44), r.uniform(-h * .86, -h * .12), r.uniform(2, 5), r.uniform(2, 4), "#c99a22", "none", 0)
    for _ in range(18): t = r.uniform(.12, .88); s += el(-w / 2 + d * t + r.uniform(8, w - 14), -h - d * .62 * t, r.uniform(2, 6), 2, "#d9ae2e", "none", 0)
    return g(s, x, y)
def tabak(x, y, rx=95, renk="#fbfcfd"):
    return g(el(4, 14, rx * 1.02, rx * .34, "#000", "none", 0, .15) + yol(f"M{-rx} 0C{-rx*.8} {rx*.34} {rx*-.4} {rx*.36} 0 {rx*.36}S{rx*.8} {rx*.34} {rx} 0z", "#dfe5e9") + el(0, 0, rx, rx * .3, renk) + el(0, 3, rx * .62, rx * .17, "#eef2f4", "#aab6bf", 2), x, y)
def surahi(x, y, w=150, h=200, su=.65, renk="#8fcdf0", olcu=True):
    a = w / 2; b = a * .84; e = lambda t: b + (a - b) * t; yb = -10 - (h - 34) * su; q = -yb / h
    s = golge(8, 2, w * .62) + yol(f"M{a-4} {-h*.84}C{a+62} {-h*.9} {a+62} {-h*.24} {b+4} {-h*.24}", c=K, k=19) + yol(f"M{a-4} {-h*.84}C{a+62} {-h*.9} {a+62} {-h*.24} {b+4} {-h*.24}", c="#e4eef4", k=12)
    s += f'<path d="M{-a} {-h}L{-b} -10Q{-b} 0 {-b+12} 0H{b-12}Q{b} 0 {b} -10L{a} {-h}z" fill="#e4f0f7" fill-opacity=".8"/>'
    if su > 0: s += f'<path d="M{-e(q)+4} {yb}L{-b+4} -12Q{-b+4} -5 {-b+14} -5H{b-14}Q{b-4} -5 {b-4} -12L{e(q)-4} {yb}z" fill="{renk}" opacity=".78"/>' + el(0, yb, e(q) - 4, w * .055, renk, "#fff", 2)
    s += yol(f"M{-a-20} {-h-8}Q{-a} {-h+6} {-a} {-h+22}L{-b} -10Q{-b} 0 {-b+12} 0H{b-12}Q{b} 0 {b} -10L{a} {-h}", k=4) + yol(f"M{-a-20} {-h-8}Q0 {-h-22} {a} {-h}Q0 {-h+18} {-a-20} {-h-8}z", "#f3f9fc", k=3)
    if olcu: s += "".join(cizgi(-b + 22, -h * .14 - i * h * .11, -b + (52 if i % 2 == 0 else 40), -h * .14 - i * h * .11, "#c0392b", 3) for i in range(7))
    return g(s + cizgi(a - 20, -h + 34, b - 16, -26, "#fff", 6, op=.7), x, y)
def kase(x, y, w=200, h=90, renk="#f7f9fa", dolgu="#fff", ic="", ry=.2, serit=None):
    a = w / 2; b = a * .42; d, u = grad("#ffffff", "#c3cdd4" if renk == "#f7f9fa" else renk, "x", renk)
    s = golge(4, 3, b * 1.5) + dik(-b, -12, 2 * b, 12, renk, 3) + d + yol(f"M{-a} {-h}C{-a} {-h*.35} {-b*1.3} -8 {-b} -8H{b}C{b*1.3} -8 {a} {-h*.35} {a} {-h}z", u)
    if serit: s += yol(f"M{-a+3} {-h+20}Q0 {-h+20+a*ry*1.5} {a-3} {-h+20}", c=serit, k=7)
    return g(s + el(0, -h, a, a * ry, renk) + el(0, -h + 3, a * .9, a * ry * .8, dolgu, "#8b98a4", 2) + ic, x, y)
def tencere(x, y, w=190, h=120, renk="#c4ccd3", ic=None):
    a = w / 2; d, u = grad("#eef2f5", "#8f9ba5", "x", renk); ry = a * .2
    s = golge(0, 6, a * 1.15) + "".join(yol(f"M{q*(a-2)} {-h*.8}h{q*30}q{q*10} 0 {q*10} 12t{-q*10} 12h{-q*30}", "#4a5560") for q in (-1, 1))
    s += d + yol(f"M{-a} {-h}V-10Q{-a} {ry*.9} 0 {ry*.9}T{a} -10V{-h}z", u) + cizgi(-a + 22, -h + 34, -a + 22, -14, "#fff", 9, op=.7)
    return g(s + el(0, -h, a + 5, ry + 3, "#dde3e8") + el(0, -h + 2, a - 5, ry - 3, ic or "#77838d", K, 2.5) + ("" if ic else yol(f"M{-a*.7} {-h+ry*.35}Q0 {-h+ry*.95} {a*.7} {-h+ry*.35}", c="#a7b2bb", k=5)), x, y)
def teneke(x, y, w=130, h=160):
    a = w / 2; d, u = grad("#f2f5f7", "#8d99a3", "x", "#c2cbd2"); s = golge(4, 6, a * 1.1) + d + yol(f"M{-a} {-h}V-8Q{-a} {a*.28} 0 {a*.28}T{a} -8V{-h}z", u)
    for i in range(4): yy = -h * .3 - i * h * .14; s += yol(f"M{-a+1} {yy}Q0 {yy+a*.5} {a-1} {yy}", c="#7b8791", k=2.5)
    return g(s + el(0, -h, a + 3, a * .3, "#e6ebee") + el(0, -h + 2, a - 7, a * .22, "#6b7782", K, 2.5) + cizgi(-a + 18, -h + 40, -a + 18, -20, "#fff", 7, op=.7), x, y)
def kettle(x, y, h=230, renk="#d9583c"):
    s = golge(0, 4, 100) + dik(-76, -20, 152, 20, "#4a5560", 7) + yol("M58-180C130-190 130-60 66-50", c=K, k=25) + yol("M58-180C130-190 130-60 66-50", c="#4a5560", k=17)
    d, u = grad("#f08a6c", "#a93a30", "x", renk); s += d + yol("M-52-196L-100-176L-62-120z", renk) + yol("M-54-198H54L72-20H-72z", u) + yol("M-54-198Q0-232 54-198z", "#4a5560") + dik(-12, -228, 24, 14, "#4a5560", 5) + dik(-14, -160, 24, 108, "#dcecf5", 10) + dik(-9, -110, 14, 54, "#8fcdf0", 5, "none", 0) + cizgi(-40, -176, -50, -44, "#fff", 8, op=.45)
    return g(s, x, y, h / 230)
def kagittorba(x, y, w=150, h=170, renk="#d8b487", ic="", dolgu="#fff"):
    """Ağzı açık kâğıt torba, içi dolgu."""
    a = w / 2; return g(golge(4, 3, a * 1.1) + yol(f"M{-a} {-h}L{-a*.94} 0H{a*.94}L{a} {-h}z", renk) + yol(f"M{-a*.5} {-h+20}L{-a*.42} -4M{a*.62} {-h+16}L{a*.55} -4M{-a*.1} {-h*.5}l26 18", c="#000", k=2, op=.18) + el(0, -h, a, a * .24, "#b98d5c") + yol(f"M{-a*.88} {-h+2}Q{-a*.4} {-h-34} 0 {-h-30}T{a*.88} {-h+2}Q0 {-h+a*.32} {-a*.88} {-h+2}z", dolgu, k=2.5) + ic + yol(f"M{-a} {-h}q{a*.2} {a*.26} {a*.5} {a*.2}t{a*.5} {a*.05}t{a*.5}-{a*.05}t{a*.5}-{a*.2}L{a-2} {-h+34}q{-a*.5} {a*.24}-{a} {a*.22}T{-a+2} {-h+34}z", renk), x, y)
def tane(x, y, a=9, b=5, don=0, renk="#d9a94e"): return g(el(0, 0, a, b, renk, "#7a5520", 1.8) + cizgi(-a * .6, 0, a * .6, 0, "#7a5520", 1.2), x, y, 1, don)
def kasik(x, y, b=1, don=0, renk="#cfd7dd"):  # yatık, sapı yukarı
    return g(sil([oval(0, 0, 25, 36), ("M0-30V-170", 9), ("M0-150V-190", 15)], renk, 2.5) + el(0, 2, 17, 26, "#aeb9c2", "none", 0) + el(-6, -6, 5, 11, "#fff", "none", 0, .8), x, y, b, don)
def mayapaket(x, y, w=110, h=140, don=0, renk="#e8a23a"):
    zz = lambda yy: f"M{-w/2} {yy}" + "".join(f"l{w/20} {-6 if i%2==0 else 6}" for i in range(20))
    s = golge(3, 3, w * .55) + yol(zz(-h) + f"V0H{-w/2}z", renk) + dik(-w / 2, -h + 10, w, 12, "#fff", c="none", k=0, op=.4) + dik(-w / 2, -16, w, 12, "#fff", c="none", k=0, op=.4)
    s += el(0, -h * .47, w * .34, h * .24, "#fff6e0", K, 2.5); r = random.Random(4)
    for _ in range(26): a = r.uniform(0, 6.3); q = r.uniform(0, 1) ** .5; s += el(w * .27 * q * math.cos(a), -h * .47 + h * .18 * q * math.sin(a), 3.6, 2.6, "#b98a55", "#7a5520", 1)
    return g(s, x, y, 1, don)
def balonsonuk(x, y, renk="#d9443a", b=1, don=0):
    """Şişmemiş, pörsük balon; (x,y) ağız halkası."""
    return g(yol("M0 0C-9-20-7-34-9-48C-26-62-31-92-27-116C-24-138-9-141-4-132C2-142 22-140 26-120C31-94 26-62 9-48C7-34 9-20 0 0z", renk) + yol("M-9-46q9 6 18 0M-7-36q7 5 14 0M-6-54C-16-76-14-100-17-122M2-56C6-80 0-104 4-126M10-58C18-78 16-96 19-114", c="#000", k=2, op=.32) + yol("M-20-84Q-22-104-19-116", c="#fff", k=5, op=.6) + dik(-12, -4, 24, 9, renk, 4), x, y, b, don)
def mezura(x, y, b=1):
    s = golge(0, 50, 80) + sil([("M40 34C110 60 160 20 220 44", 26)], "#f7d95b", 2.5) + "".join(cizgi(70 + i * 12, 40 + (i % 3 == 0) * 3, 70 + i * 12, 50, K, 1.6) for i in range(12)) + dik(214, 28, 12, 30, "#aab4bc", 2) + el(0, 0, 66, 52, "#f7d95b")
    return g(s + "".join(yol(f"M{-66*q} 0A{66*q} {52*q} 0 1 1 {66*q} 0A{66*q} {52*q} 0 1 1 {-66*q} 0", c=K, k=2) for q in (.82, .66, .5, .34)) + el(0, 0, 10, 8, "#fff"), x, y, b)
def pH(x, y, b=1, don=0):
    """pH kâğıdı koçanı + renk kartı (yalnız renkler)."""
    r = ["#d7352b", "#ee7b2a", "#f5b52e", "#f3e04a", "#a9cf4a", "#5fae4e", "#3a9b8c", "#3b72b8", "#5a4a9c"]
    s = golge(0, 78, 120, .1) + dik(-130, -70, 170, 140, "#fff", 6) + "".join(dik(-118 + (i % 3) * 50, -58 + (i // 3) * 40, 42, 34, c, 3, k=2) for i, c in enumerate(r))
    s += "".join(g(dik(0, 0, 13, 108, "#f0c94c", 1, k=2), 62 + i * 17, -66 + i * 3, 1, -4 + i * 4) for i in range(4)) + dik(54, 20, 84, 52, "#2f78b7", 5) + dik(62, 32, 68, 12, "#fff", 3, "none", 0, .6)
    return g(s, x, y, b, don)
def pencere(x, y, w=360, h=330, gun=True, sag=False):
    d, u = grad("#9ed4f3", "#eaf7fd"); s = d + dik(x, y, w, h, u, k=0, c="none")
    if gun: s += gunes(x + w * (.76 if sag else .27), y + h * .28, min(w, h) * .11)
    s += yol(f"M{x} {y+h}V{y+h*.78}Q{x+w*.25} {y+h*.62} {x+w*.5} {y+h*.76}T{x+w} {y+h*.7}V{y+h}z", "#a6cf87", "none", 0)
    return s + dik(x, y, w, h, "none", 3, "#8a6242", 20) + dik(x - 9, y - 9, w + 18, h + 18, "none", 4, K, 3) + dik(x + 10, y + 10, w - 20, h - 20, "none", 2, K, 2.5) + dik(x + w / 2 - 7, y + 10, 14, h - 20, "#8a6242", k=2) + dik(x - 26, y + h + 8, w + 52, 20, "#a87b52", 4)
def isikdemeti(p, op=.4): return cokgen(p, "#ffe98a", "none", 0, op)
def sulamakabi(x, y, b=1, yon=1, renk="#5a9bb8"):
    d, u = grad("#a7d3e6", renk, "x", renk)
    s = golge(0, 3, 78) + yol("M56-96C128-128 116-10 58-22", c=K, k=17) + yol("M56-96C128-128 116-10 58-22", c=renk, k=10) + yol("M-54-46L-128-124L-114-134L-50-78z", renk) + g(yol("M-16-6L16-6L24 8H-24z", "#aab4bc") + el(0, 8, 24, 6, "#dfe5e9", K, 2), -124, -133, 1, 140)
    s += d + yol("M-56-104L-64-6Q-64 2-54 2H54Q64 2 64-6L56-104z", u) + el(0, -104, 56, 12, "#37687f") + yol("M-42-104Q0-168 42-104", c=K, k=13) + yol("M-42-104Q0-168 42-104", c=renk, k=7) + cizgi(-40, -84, -45, -14, "#fff", 6, op=.45)
    s = g(s, 0, 0, b); return g(s, x, y) if yon == 1 else ayna(g(s, x, y), x)
def saksi2(x, y, w=170, h=150, renk="#c96f4a", toprak="#4a3527", kuru=False, ic="", ek=""):
    """Toprağı üstten görünen saksı; toprak düzeyi y-h. ic: toprağın üstüne (y-h merkezli, 0,0) çizilen."""
    a = w / 2; ry = a * .27; d, u = grad("#e39a78" if renk == "#c96f4a" else "#ffffff", "#8f4a30" if renk == "#c96f4a" else renk, "x", renk)
    s = golge(5, 4, a) + d + yol(f"M{-a*.88} {-h+20}L{-a*.64} -6Q0 {ry*.6} {a*.64} -6L{a*.88} {-h+20}z", u) + yol(f"M{-a} {-h}V{-h+30}Q0 {-h+30+ry*1.9} {a} {-h+30}V{-h}z", u)
    s += el(0, -h, a, ry, renk) + el(0, -h + 2, a * .88, ry * .8, "#cdb08a" if kuru else toprak, K, 2.5)
    if kuru: s += yol(f"M{-a*.7} {-h}L{-a*.4} {-h-ry*.3}L{-a*.12} {-h+ry*.1}L{a*.2} {-h-ry*.25}L{a*.68} {-h-ry*.1}M{-a*.12} {-h+ry*.1}L{-a*.2} {-h+ry*.7}M{a*.2} {-h-ry*.25}L{a*.38} {-h+ry*.45}L{a*.7} {-h+ry*.4}M{-a*.4} {-h-ry*.3}L{-a*.3} {-h-ry*.65}M{a*.38} {-h+ry*.45}L{a*.25} {-h+ry*.72}M{-a*.52} {-h+ry*.45}L{-a*.16} {-h+ry*.35}", c="#6d5136", k=3.2)
    else:
        r = random.Random(3); s += "".join(el(a * .75 * q * math.cos(t), -h + ry * .62 * q * math.sin(t), r.uniform(2, 4.5), 2, r.choice(["#6d5140", "#2f2018", "#7a5f4c"]), "none", 0) for _ in range(26) for t, q in [(r.uniform(0, 6.3), r.uniform(0, 1) ** .5)])
    return g(s + g(ic, 0, -h), x, y)
def kalpyaprak(x, y, b=70, don=0, renk="#5fa653", damar="#35683a", ek="", ekb=None):
    """Fasulye yaprağı: geniş, kalp biçimli; (x,y) sap dibi."""
    D = f"M0 0C{b*.1} {-b*.02} {b*.5} {b*.02} {b*.52} {-b*.34}C{b*.52} {-b*.68} {b*.14} {-b*.84} 0 {-b*1.06}C{-b*.14} {-b*.84} {-b*.52} {-b*.68} {-b*.52} {-b*.34}C{-b*.5} {b*.02} {-b*.1} {-b*.02} 0 0z"; s = yol(D, renk, damar, 2.5)
    if ek and ekb:  # ek, ekb boylu yaprağa göre çizilmiş; ölçekle ve yaprağa kırp
        i = "yp" + g.__name__ + str(abs(hash((round(b, 1), x, y, don))) % 10**9)
        ek = f'<clipPath id="{i}"><path d="{D}"/></clipPath><g clip-path="url(#{i})">{g(ek, 0, 0, b / ekb)}</g>' + yol(D, "none", damar, 2.5)
    return g(s + ek + yol(f"M0 0V{-b*.9}M0 {-b*.1}L{b*.34} {-b*.36}M0 {-b*.1}L{-b*.34} {-b*.36}M0 {-b*.38}L{b*.27} {-b*.6}M0 {-b*.38}L{-b*.27} {-b*.6}", c=damar, k=1.8), x, y, 1, don)
def fasulye(x, y, h=260, kat=3, yb=84, renk="#5fa653", sap=None, damar="#35683a", sark=0, ek="", tohum=1, sk=10):
    """Fasulye bitkisi: kat sayısınca karşılıklı saplı yaprak + uç yaprak. sark: yaprakların sarkma açısı."""
    r = random.Random(tohum); sap = sap or renk; s = ""; L = ""
    p = yol(f"M{x} {y}C{x-7} {y-h*.35} {x+8} {y-h*.65} {x} {y-h}", c=damar, k=sk) + yol(f"M{x} {y}C{x-7} {y-h*.35} {x+8} {y-h*.65} {x} {y-h}", c=sap, k=sk * .55)
    for i in range(kat):
        yy = y - h * (.34 + .56 * i / max(1, kat)); q = yb * (1.08 - .13 * i)
        for yon in (-1, 1):
            ex, ey = x + yon * q * .5, yy - q * .28 + (yon > 0) * 7; s += yol(f"M{x} {yy}Q{x+yon*q*.2} {yy-q*.26} {ex} {ey}", c=damar, k=5) + yol(f"M{x} {yy}Q{x+yon*q*.2} {yy-q*.26} {ex} {ey}", c=sap, k=2.2)
            L += kalpyaprak(ex, ey, q, yon * (74 + sark + r.randint(-9, 9)), renk, damar, ek, 100)
    return s + p + L + kalpyaprak(x, y - h + 3, yb * .62, -14, renk, damar, ek, 100) + kalpyaprak(x + 2, y - h + 3, yb * .5, 48, renk, damar, ek, 100)
def solucan(x, y, b=1, don=0, s="M-50 0C-30-26-10 22 12 0S42-18 54 4", renk="#e59a93"):
    return g(yol(s, c="#8f4a45", k=15) + yol(s, c=renk, k=10) + yol(s, c="#c26d66", k=10, ek='').replace('stroke-dasharray', 'x').replace('stroke-linecap="round" opacity', 'stroke-linecap="butt" stroke-dasharray="2 7" opacity') , x, y, b, don)
def petri3(x, y, rx=150, ry=62, h=26, agar="#f3e6b8", ic=""):
    """Yandan-üstten görünen petri kabı (elips). ic yerel."""
    return g(el(5, h + 8, rx * 1.03, ry * 1.03, "#000", "none", 0, .15) + yol(f"M{-rx} 0V{h}A{rx} {ry} 0 0 0 {rx} {h}V0z", "#dcebf3") + el(0, 0, rx, ry, "#eef6fa") + el(0, 4, rx * .92, ry * .88, agar, "#a9b8c2", 2) + ic + yol(f"M{-rx*.84} {-ry*.3}Q{-rx*.6} {-ry*.8} {-rx*.12} {-ry*.86}", c="#fff", k=5, op=.9), x, y)
def koloniler(rx, ry, n=12, tohum=1, renk="#fffdf6", r=(6, 10), basik=.6, c="#b9a877"):
    q = random.Random(tohum); P = []; s = ""
    while len(P) < n:
        a, t = q.uniform(0, 6.283), q.uniform(0, 1) ** .5; p = (rx * .78 * t * math.cos(a), ry * .74 * t * math.sin(a) + 4)
        if all(math.hypot(p[0] - u[0], (p[1] - u[1]) * rx / ry) > rx * .27 for u in P): P.append(p)
    for p in P: k = q.uniform(*r); s += el(round(p[0], 1), round(p[1], 1), round(k, 1), round(k * basik, 1), renk, c, 1.8)
    return s
def mandal(x, y, b=1, don=0):
    a = yol("M-22-86Q-22-94-14-94H-4L-3 86H-14Q-19 40-22-10z", "#dcae74") + yol("M-17-80L-14-10M-10-84V70", c="#a87846", k=1.8)
    return g(g(a, 0, 0, 1, -5) + ayna(g(a, 0, 0, 1, -5), 0) + dik(-24, -14, 48, 9, "#8b98a4", 4, k=2) + dik(-24, -2, 48, 9, "#aab4bc", 4, k=2), x, y, b, don)
def kartonbardak(x, y, w=110, h=140, renk="#fbfbf8", serit="#e07b5a", ic=""):
    a = w / 2; return g(golge(4, 2, a) + ic + yol(f"M{-a} {-h}L{-a*.72} -4Q0 10 {a*.72} -4L{a} {-h}Q0 {-h+26} {-a} {-h}z", renk) + yol(f"M{-a*.93} {-h*.72}Q0 {-h*.72+18} {a*.93} {-h*.72}L{a*.86} {-h*.45}Q0 {-h*.45+16} {-a*.86} {-h*.45}z", serit, "none", 0), x, y)
def defter(x, y, w=170, h=120, renk="#3f6fb0", don=0):
    return g(dik(5, 7, w, h, "#000", 6, "none", 0, .13) + dik(0, 0, w, h, renk, 6) + dik(24, 0, 5, h, "#fff", 0, "none", 0, .4) + "".join(el(10, 12 + i * (h - 24) / 7, 5, renk="#e6ebee", k=2) for i in range(8)) + dik(60, 24, w - 90, 30, "#fff", 4, k=2), x, y, 1, don)
def kalem(x, y, b=1, don=0, renk="#2f3b4a"):  # keçeli, yatay
    return g(dik(-90, -12, 120, 24, "#f2f4f5", 4) + dik(20, -14, 72, 28, renk, 6) + dik(-98, -9, 10, 18, renk, 3) + dik(34, -14, 44, 6, "#fff", 2, "none", 0, .4), x, y, b, don)
