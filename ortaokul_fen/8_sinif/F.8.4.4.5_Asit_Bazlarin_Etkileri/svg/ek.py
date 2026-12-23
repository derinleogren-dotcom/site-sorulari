"""Bu klasördeki çizimlerin ortak ek nesneleri (svciz kitaplığına ek). (x,y): ayakta duranlarda taban ortası, yatıklarda merkez."""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *
from svciz import _id
def tezgah(W, H, y, renk="#e6eaed", arka="#cfe0e6", kenar=46, koyu="#000"):
    """Hafif yukarıdan görülen tezgâh: y'den aşağısı üst yüzey, en altta ön kenar."""
    return duvar(W, H, arka) + dik(0, y, W, H - y, renk, c="none", k=0) + cizgi(0, y, W, y, K, 3) + dik(0, H - kenar, W, kenar, renk, c="none", k=0) + dik(0, H - kenar, W, kenar, koyu, c="none", k=0, op=.14) + cizgi(0, H - kenar, W, H - kenar, K, 2, op=.5)
def damar(W, y0, y1, n=7, c="#8d6239", tohum=3):
    r = random.Random(tohum); s = ""
    for i in range(n):
        y = y0 + (y1 - y0) * (i + .5) / n; s += yol(f"M0 {y:.0f}C{W*.25:.0f} {y+r.randint(-9,9)} {W*.5:.0f} {y+r.randint(-9,9)} {W} {y+r.randint(-6,6)}", c=c, k=2, op=.35)
    return s
def fayans(W, y, b=90, renk="#f4f1e8", c="#d9d3c3"):
    s = dik(0, 0, W, y, renk, c="none", k=0)
    for j in range(int(y / (b / 2)) + 1):
        s += cizgi(0, j * b / 2, W, j * b / 2, c, 2)
        s += "".join(cizgi(i * b + (b / 2 if j % 2 else 0), j * b / 2, i * b + (b / 2 if j % 2 else 0), (j + 1) * b / 2, c, 2) for i in range(int(W / b) + 1))
    return f'<svg x="0" y="0" width="{W}" height="{y}">{s}</svg>'
def kirp(s, x, y, w, h, r=0):
    i = _id(); return f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath><g clip-path="url(#{i})">{s}</g>'
def kirpyol(s, d):
    i = _id(); return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">{s}</g>'
def yat(s, x, y, olcek=1, don=0, bas=.62, gl=0):
    """Tezgâha yatırılmış (hafif yukarıdan basık) nesne; gl: gölge yarıçapı."""
    return (el(x + 4, y + 8, gl, gl * .5, "#000", "none", 0, .13) if gl else "") + f'<g transform="translate({x},{y}) scale({olcek},{olcek*bas}) rotate({don})">{s}</g>'
def parca(x0, y0, x1, y1, b=26, renk=("#eaf7fd", "#d5edf9", "#c2e3f4"), c="#7fb2ce", tohum=1, k=2, tumsek=0):
    """Kırık buz / kristal yığını. tumsek: ortada yükselme payı."""
    r = random.Random(tohum); s = dik(x0, y0 + b * .4, x1 - x0, y1 - y0 - b * .4, renk[-1], c="none", k=0); y = y1; j = 0
    while y > y0 - tumsek:
        x = x0 + (b * .4 if j % 2 else 0)
        while x < x1 + b * .3:
            m = (x0 + x1) / 2; ust = y0 - tumsek * (1 - ((x - m) / ((x1 - x0) / 2)) ** 2)
            if y > ust:
                n = r.randint(5, 6); a0 = r.random() * 6; p = []
                cx, cy = x + r.uniform(-.15, .15) * b, y + r.uniform(-.15, .15) * b
                for i in range(n):
                    a = a0 + i * 2 * math.pi / n; q = b * r.uniform(.46, .72); p.append((round(cx + q * math.cos(a), 1), round(cy + q * math.sin(a), 1)))
                s += cokgen(p, r.choice(renk), c, k)
            x += b * .85
        y -= b * .7; j += 1
    return s
KRIS = ("#ffffff", "#f6f4ee", "#e8e6df")
def kristal(x0, y0, x1, y1, b=13, tohum=1, tumsek=0): return parca(x0, y0, x1, y1, b, KRIS, "#a39f94", tohum, 1.4, tumsek)
def kup(x, y, b=40, don=0, op=1, renk=("#f1fbff", "#cdeaf8", "#b0daef"), c="#5f9dc0"):
    a = b * .8
    s = cokgen([(0, -b * .95), (a, -b * .52), (0, -b * .1), (-a, -b * .52)], renk[0], c, 2.5) + cokgen([(-a, -b * .52), (0, -b * .1), (0, b * .82), (-a, b * .4)], renk[1], c, 2.5) + cokgen([(a, -b * .52), (0, -b * .1), (0, b * .82), (a, b * .4)], renk[2], c, 2.5)
    return g(s + cizgi(-a * .72, -b * .22, -a * .72, b * .2, "#fff", 5, op=.9) + cizgi(-a * .35, -b * .6, a * .1, -b * .78, "#fff", 4, op=.9), x, y, 1, don, op)
def kronometre(x, y, r=62, renk="#e2a32c", basik=1, don=0):
    s = "".join(g(dik(-9, -r - 20, 18, 24, "#5b6670", 4, k=3), 0, 0, 1, a) for a in (-36, 0, 36))
    s += el(0, 0, r, renk=renk, k=4) + el(0, 0, r * .84, renk="#2f3b46", k=2) + dik(-r * .62, -r * .32, r * 1.24, r * .6, "#cfe0cf", 6, k=3) + yol(f"M{-r*.5} {-r*.2}H{r*.1}", c="#fff", k=4, op=.8) + yol(f"M{-r*.92} {-r*.1}A{r*.92} {r*.92} 0 0 1 {-r*.3} {-r*.87}", c="#fff", k=4, op=.6)
    return el(x + 5, y + r * basik * .95, r * 1.02, r * .22, "#000", "none", 0, .15) + f'<g transform="translate({x},{y}) scale(1,{basik}) rotate({don})">{s}</g>'
def gozluk(x, y, w=250, renk="#5aa5c9", kayis="#3b4654", don=0, basik=.85):
    s = yol("M-104-26C-176-62-150-132 0-128C150-132 176-62 104-26", c=K, k=22) + yol("M-104-26C-176-62-150-132 0-128C150-132 176-62 104-26", c=kayis, k=16)
    s += yol("M-112-36Q-114-58-88-61Q0-72 88-61Q114-58 112-36L105 20Q100 50 70 52H42Q22 52 14 32Q8 18 0 18Q-8 18-14 32Q-22 52-42 52H-70Q-100 50-105 20z", renk, k=4)
    s += yol("M-94-34Q-94-45-80-47Q0-56 80-47Q94-45 94-34L88 14Q84 36 66 37H48Q36 36 29 22Q18 2 0 2Q-18 2-29 22Q-36 36-48 37H-66Q-84 36-88 14z", "#e8f6fb", k=3, op=.95)
    s += yol("M-76 14L-58-34M-60 20L-42-32M52 16L66-28", c="#fff", k=7) + "".join(el(sx * 101, yy, 3.5, renk="#2f3b46", c="none", k=0) for sx in (-1, 1) for yy in (-18, -4))
    return el(x, y + 50 * w / 250, w * .45, w * .07, "#000", "none", 0, .13) + f'<g transform="translate({x},{y}) scale({w/250},{w/250*basik}) rotate({don})">{s}</g>'
def eldiven(x, y, b=1, renk="#f3cf3c", don=0, koyu="#c9a31e", uzun=70):
    """Lastik eldiven, parmaklar yukarı; (x,y) konç ucu ortası."""
    d = f"M-40 0L-34 {-uzun}C-40 {-uzun-24}-46 {-uzun-40}-50 {-uzun-60}L-84 {-uzun-96}C-96 {-uzun-112}-76 {-uzun-128}-64 {-uzun-114}L-44 {-uzun-92}V{-uzun-168}C-44 {-uzun-188}-20 {-uzun-188}-20 {-uzun-168}V{-uzun-190}C-20 {-uzun-210} 4 {-uzun-210} 4 {-uzun-190}V{-uzun-178}C4 {-uzun-198} 27 {-uzun-198} 27 {-uzun-176}V{-uzun-146}C28 {-uzun-164} 49 {-uzun-162} 48 {-uzun-142}L46 {-uzun-60}C44 {-uzun-30} 36 {-uzun-20} 36 {-uzun}L42 0z"
    s = yol(d, renk, k=3.5) + yol(f"M-20 {-uzun-168}V{-uzun-104}M4 {-uzun-178}V{-uzun-104}M27 {-uzun-146}V{-uzun-100}", c=K, k=2.5) + yol(f"M-41 -14H43M-36 {-uzun+8}H37", c=koyu, k=4) + yol(f"M-32 {-uzun-160}V{-uzun-120}M-28 {-uzun-10}V-24", c="#fff", k=5, op=.6)
    return g(s, x, y, b, don)
def defter(w=190, h=230, renk="#ffffff", tur="cizgi", kapak="#3f7fb0"):
    s = dik(-w / 2 - 5, -h / 2 - 5, w + 14, h + 14, kapak, 6) + dik(-w / 2, -h / 2, w, h, renk, 3)
    if tur == "kare": s += "".join(cizgi(-w / 2 + i * 19, -h / 2 + 22, -w / 2 + i * 19, h / 2, "#8fb9d4", 1.5) for i in range(1, int(w / 19) + 1)) + "".join(cizgi(-w / 2, -h / 2 + 22 + j * 19, w / 2, -h / 2 + 22 + j * 19, "#8fb9d4", 1.5) for j in range(int((h - 22) / 19) + 1))
    else: s += "".join(cizgi(-w / 2 + 16, -h / 2 + 40 + i * 24, w / 2 - 14, -h / 2 + 40 + i * 24, "#a9bccb", 2) for i in range(int((h - 50) / 24)))
    return s + "".join(yol(f"M{-w/2+14+i*(w-28)/8:.0f} {-h/2+12}v-20", c="#5b6670", k=5) for i in range(9))
def kalem(L=170, renk="#e8a22b"):
    return dik(-L / 2, -8, L - 26, 16, renk, 2, k=2.5) + cizgi(-L / 2 + 16, -2, L / 2 - 28, -2, "#fff", 3, op=.5) + dik(-L / 2 - 14, -8, 16, 16, "#e58a8a", 4, k=2.5) + cokgen([(L / 2 - 26, -8), (L / 2, 0), (L / 2 - 26, 8)], "#f0d9b5", K, 2.5) + cokgen([(L / 2 - 9, -3), (L / 2, 0), (L / 2 - 9, 3)], K, K, 1)
def makas(renk="#d4553f"):
    s = yol("M0 0L-14 -128Q-2 -128 12 -6z", "#d3dbe1", k=3) + yol("M0 0L14 -128Q2 -128 -12 -6z", "#e6ecf0", k=3)
    return s + yol("M-4 -4C-14 20-20 26-26 34M4 -4C14 20 20 26 26 34", c=K, k=17) + yol("M-4 -4C-14 20-20 26-26 34M4 -4C14 20 20 26 26 34", c=renk, k=11) + el(-34, 62, 21, 31, "none", K, 17) + el(34, 62, 21, 31, "none", K, 17) + el(-34, 62, 21, 31, "none", renk, 11) + el(34, 62, 21, 31, "none", renk, 11) + el(0, -8, 6, renk="#6b7782")
def bant(r=56):
    return el(0, 0, r, renk="#dcebf2", k=3.5) + el(0, 0, r * .84, renk="none", c="#a9c3d1", k=2) + el(0, 0, r * .66, renk="#c79a6a", k=3) + el(0, 0, r * .55, renk="#e6eaed", k=3) + yol(f"M{r*.98} 4L{r*1.35} {r*.5}l-14 16L{r*.72} {r*.72}", "#dcebf2", k=3, op=.9)
def phmetre(x, y, b=1, renk="#2f8f8a", sonda=True):
    """Yatan el tipi pH metre; kablosuyla sonda sağda."""
    s = golge(0, 74, 62) + dik(-46, -80, 92, 156, renk, 16, k=4) + dik(-34, -64, 68, 50, "#cfe0cf", 6) + cizgi(-26, -54, 4, -54, "#fff", 4) + el(-18, 12, 11, renk="#e9edf0") + el(18, 12, 11, renk="#e9edf0") + el(0, 44, 13, renk="#e08a2c")
    if sonda: s += yol("M0 -80C0 -140 124 -146 124 -78", c=K, k=9) + yol("M0 -80C0 -140 124 -146 124 -78", c="#56616c", k=5) + g(dik(-13, -62, 26, 44, "#3b4654", 5) + dik(-9, -18, 18, 92, "#dcecf5", 5) + cizgi(0, -12, 0, 60, "#8b98a4", 3) + el(0, 78, 10, 12, "#a7d8ee"), 124, -18, 1, 0)
    return g(s, x, y, b)
def piset(x, y, h=220, su=.7):
    s = golge(0, 2, 56) + yol(f"M-48 -10Q-48 0-38 0H38Q48 0 48 -10V{-h*.62}Q48 {-h*.75} 22 {-h*.78}H-22Q-48 {-h*.75}-48 {-h*.62}z", "#eef6fa", k=4) + dik(-44, -h * .62 * su, 88, h * .62 * su - 5, "#a9d8f2", 6, c="none", k=0, op=.85) + cizgi(-44, -h * .62 * su, 44, -h * .62 * su, "#fff", 3)
    s += dik(-24, -h * .78 - 26, 48, 28, "#2f78b7", 5) + yol(f"M0 {-h*.78-26}V{-h*.98}Q0 {-h*1.08} 24 {-h*1.05}L92 {-h*.86}", c=K, k=13) + yol(f"M0 {-h*.78-26}V{-h*.98}Q0 {-h*1.08} 24 {-h*1.05}L92 {-h*.86}", c="#eef6fa", k=7) + cizgi(-32, -h * .58, -32, -26, "#fff", 7, op=.8)
    return g(s + damla(12, -h * .28, 24, "#4aa3d9"), x, y)
def damla(x, y, h=20, renk="#5fb4e6", c=K, k=2, op=1):
    r = h * .36; return g(yol(f"M0 {-h*.62}C{r*.4} {-h*.2} {r} 0 {r} {h*.06}A{r} {r} 0 0 1 {-r} {h*.06}C{-r} 0 {-r*.4} {-h*.2} 0 {-h*.62}z", renk, c, k) + el(-r * .35, h * .04, r * .22, r * .32, "#fff", "none", 0, .8), x, y, 1, 0, op)
def limon(x, y, r=30, don=-20):
    return g(yol(f"M{-r*1.35} 0C{-r*1.1} {-r*.2} {-r} {-r*.95} 0 {-r*.95}S{r*1.1} {-r*.2} {r*1.4} 0C{r*1.1} {r*.2} {r} {r*.95} 0 {r*.95}S{-r*1.1} {r*.2} {-r*1.35} 0z", "#f7d93b", "#a8861a", 3) + yol(f"M{-r*.6} {-r*.4}Q{-r*.2} {-r*.7} {r*.2} {-r*.66}", c="#fff", k=5, op=.7), x, y, 1, don)
def surahi(x, y, w=150, h=220, su=.7, renk="#a9d8f2", cam="#dcecf5", ic=""):
    a = w / 2; f = f"M{-a*.62} {-h}Q{-a*.66} {-h*.72} {-a} {-h*.4}Q{-a*1.05} {-h*.05} {-a*.72} 0H{a*.72}Q{a*1.05} {-h*.05} {a} {-h*.4}Q{a*.66} {-h*.72} {a*.62} {-h}z"
    s = golge(0, 2, a) + yol(f"M{a*.68} {-h*.9}C{a*1.7} {-h*.95} {a*1.75} {-h*.35} {a*.98} {-h*.3}", c=K, k=17) + yol(f"M{a*.68} {-h*.9}C{a*1.7} {-h*.95} {a*1.75} {-h*.35} {a*.98} {-h*.3}", c="#dcecf5", k=10)
    s += yol(f, cam, "none", 0, .7) + kirpyol(dik(-a * 1.1, -h * su, w * 1.1, h * su - 5, renk, c="none", k=0, op=.85) + el(0, -h * su, a * .78 if su > .55 else a * .95, 8, renk, "#fff", 2), f) + ic + yol(f, k=4) + yol(f"M{-a*.62} {-h}L{-a*.86} {-h-14}Q0 {-h+8} {a*.62} {-h}", "#eef6fa", k=3.5) + yol(f"M{-a*.74} {-h*.42}Q{-a*.8} {-h*.2} {-a*.62} {-h*.08}", c="#fff", k=7, op=.8)
    return g(s, x, y)
def damsise(x, y, w=64, h=96, cam="#9a5a2c", renk=None, lastik="#3b4654"):
    a = w / 2; s = golge(0, 2, a * 1.1) + yol(f"M{-a} -8Q{-a} 0 {-a+8} 0H{a-8}Q{a} 0 {a} -8V{-h*.7}Q{a} {-h*.9} {a*.42} {-h}H{-a*.42}Q{-a} {-h*.9} {-a} {-h*.7}z", cam, k=3.5)
    if renk: s += dik(-a + 4, -h * .58, w - 8, h * .58 - 5, renk, 5, c="none", k=0, op=.9) + cizgi(-a + 5, -h * .58, a - 5, -h * .58, "#fff", 2.5)
    s += dik(-a * .5, -h - 20, a, 22, "#e9edf0", 3) + "".join(cizgi(-a * .5 + a * i / 5, -h - 18, -a * .5 + a * i / 5, -h - 1, "#8b98a4", 1.5) for i in range(1, 5)) + yol(f"M{-a*.3} {-h-20}C{-a*.5} {-h-46}{-a*.36} {-h-62} 0 {-h-62}S{a*.5} {-h-46} {a*.3} {-h-20}z", lastik) + cizgi(-a + 11, -h * .66, -a + 11, -18, "#fff", 5, op=.55)
    return g(s, x, y)
def damlalik(L=170, renk="#c4503f"):  # yatay, uç sağda
    return yol(f"M{-L/2+50} -8H{L/2-34}L{L/2} -2V2L{L/2-34} 8H{-L/2+50}z", "#dff0f8", k=3) + yol(f"M{-L/2+52} -11C{-L/2+20} -20 {-L/2} -14 {-L/2} 0S{-L/2+20} 20 {-L/2+52} 11z", renk, k=3) + yol(f"M{-L/2+12} -6Q{-L/2+22} -11 {-L/2+36} -8", c="#fff", k=3, op=.7)
def pamuk(x, y, r=36, renk="#ffffff", c="#a9b4bc", tohum=1, n=9):
    q = random.Random(tohum); P = [(x + r * .72 * math.cos(i * 2 * math.pi / n), y + r * .62 * math.sin(i * 2 * math.pi / n), r * q.uniform(.36, .46)) for i in range(n)]
    s = "".join(el(round(a, 1), round(b, 1), round(z, 1), renk=renk, c=c, k=3) for a, b, z in P) + el(x, y, r * .84, r * .74, renk, "none", 0)
    return s + yol(f"M{x-r*.4} {y-r*.2}q{r*.2}-{r*.2} {r*.4} 0M{x} {y+r*.25}q{r*.2} {r*.2} {r*.4}-{r*.05}M{x-r*.5} {y+r*.3}q{r*.12} {r*.12} {r*.3} 0", c=c, k=2)
def fan(x, y, b=1, renk="#5f9fb8", yan=False, yon=1):
    if yan:  # yandan, yon yönüne üfler
        s = golge(0, 2, 80) + yol("M-70 0Q-66-22-16-24H16Q66-22 70 0z", renk) + dik(-9, -130, 18, 108, "#8b98a4", 3) + dik(-58, -226, 74, 62, renk, 16) + yol("M16 -300Q62 -290 62 -195Q62 -100 16 -90Q2 -195 16 -300z", "#eef4f7", k=4) + "".join(yol(f"M16 -300Q{16+i*11} -195 16 -90", c="#6b7782", k=2) for i in range(1, 5)) + yol("M22 -200Q34 -280 40 -262Q46 -220 30 -192M22 -190Q34 -110 40 -128Q46 -170 30 -196", "#a9cfdd", k=2, op=.8) + el(34, -195, 10, 15, renk)
        return g(s, x, y, b) if yon == 1 else ayna(g(s, x, y, b), x)
    s = golge(0, 2, 84) + yol("M-74 0Q-70-24-18-26H18Q70-24 74 0z", renk) + el(0, -13, 8, 6, "#e9edf0") + dik(-10, -92, 20, 68, "#8b98a4", 3) + el(0, -190, 104, renk="#eef4f7", k=6)
    s += "".join(g(yol("M0 0C-34 -20 -44 -74 -8 -88C30 -90 34 -40 0 0z", "#a9cfdd", k=2.5), 0, -190, 1, a) for a in (0, 120, 240)) + "".join(cizgi(20 * math.cos(a), -190 + 20 * math.sin(a), 100 * math.cos(a), -190 + 100 * math.sin(a), "#6b7782", 1.8) for a in (i * math.pi / 12 for i in range(24))) + el(0, -190, 66, renk="none", c="#6b7782", k=2) + el(0, -190, 20, renk=renk) + el(-5, -196, 6, 4, "#fff", "none", 0, .7)
    return g(s, x, y, b)
def karton(x, y, w=270, h=120, d=46, renk="#c99763", kapak="#dcae79"):
    """Kapaklı ayakkabı kutusu; (x,y) ön yüz taban ortası."""
    a = w / 2; s = golge(d * .4, 3, a * 1.12) + dik(-a, -h, w, h, renk) + cokgen([(a, 0), (a + d, -d * .7), (a + d, -h - d * .7), (a, -h)], "#ab7c4b")
    s += dik(-a - 7, -h - 8, w + 14, 40, kapak, 2) + cokgen([(a + 7, 32 - h), (a + d + 8, 32 - h - d * .7), (a + d + 8, -h - 8 - d * .7), (a + 7, -h - 8)], "#bd8d58") + cokgen([(-a - 7, -h - 8), (-a + d - 6, -h - 8 - d * .7), (a + d + 8, -h - 8 - d * .7), (a + 7, -h - 8)], "#ecc696")
    return g(s + yol(f"M{-a+26} -30h{w*.3}M{-a+26} -46h{w*.18}", c="#a87846", k=2, op=.6), x, y)
def balon(x, y, r=80, boyun=110, su=0, renk="#a9d8f2"):
    """Yuvarlak dipli balon; (x,y) dip."""
    i = _id(); b = r * .26; d = f"M{-b} {-2*r-boyun}V{-2*r+6}A{r} {r} 0 1 0 {b} {-2*r+6}V{-2*r-boyun}z"
    s = f'<path d="{d}" fill="#dcecf5" fill-opacity=".6"/>' + (kirpyol(dik(-r, -2 * r * su, 2 * r, 2 * r * su, renk, c="none", k=0), d) if su else "") + yol(d, k=4) + dik(-b - 6, -2 * r - boyun - 8, 2 * b + 12, 12, "#eaf3f8", 5) + yol(f"M{-r*.72} {-r*1.2}A{r*.76} {r*.76} 0 0 1 {-r*.3} {-r*1.68}", c="#fff", k=8)
    return g(s, x, y)
def manto(x, y, w=210, h=130):
    a = w / 2; return golge(x, y + 2, a) + g(dik(-a, -h + 22, w, h - 22, "#d6dde2", 14, k=4) + el(0, -h + 24, a * .96, 26, "#e9edf0", K, 3.5) + el(0, -h + 24, a * .72, 18, "#8a939b", K, 3) + yol(f"M{-a*.6} {-h+20}Q0 {-h+52} {a*.6} {-h+20}M{-a*.45} {-h+16}Q0 {-h+36} {a*.45} {-h+16}", c="#5b6670", k=2.5) + el(-a * .4, -36, 20, renk="#4a5560") + cizgi(-a * .4, -36, -a * .4 - 9, -48, "#fff", 4) + el(a * .4, -36, 8, renk="#8a949c", k=2.5), x, y)
# ---- mutfak
def gazocak(x, y, w=230, al=34, n=9):
    """Gaz ocağı gözü; ızgara üstü y-74. al: alev boyu."""
    a = w / 2; s = golge(0, 2, a) + yol(f"M{-a*.62} 0Q{-a*.6} -20 {-a*.34} -22H{a*.34}Q{a*.6} -20 {a*.62} 0z", "#4a5560") + dik(-a * .4, -32, a * .8, 12, "#7b8791", 4)
    if al: s += "".join(alev(-a * .38 + a * .76 * i / (n - 1), -30, al * (1.06 if i % 2 else .94)) for i in range(n))
    return g(s + yol(f"M{-a} 0V-70M{a} 0V-70", c=K, k=9) + dik(-a - 8, -74, w + 16, 10, "#3b4654", 4), x, y)
def tencere(x, y, w=300, h=190, su=.8, ic="", kesit=True, renk="#ccd5db", sivi="#9fd3f2", kulp=True):
    """su kesitte doluluk. ic: yerel koordinat (iç taban 0,-12)."""
    a = w / 2; s = ""
    if kulp: s += "".join(yol(f"M{q*a} {-h*.78}h{q*30}v{h*.17}h{-q*30}", c=K, k=17) + yol(f"M{q*a} {-h*.78}h{q*30}v{h*.17}h{-q*30}", c="#5b6670", k=10) for q in (-1, 1))
    d, u = grad("#aab5bd", "#b3bdc5", "x", "#eef2f5"); D = f"M{-a} {-h}V-22Q{-a} 0 {-a+22} 0H{a-22}Q{a} 0 {a} -22V{-h}z"; s += d + yol(D, u, k=4)
    if kesit:
        i = f"M{-a+12} {-h}V-24Q{-a+12} -12 {-a+24} -12H{a-24}Q{a-12} -12 {a-12} -24V{-h}z"; yb = -12 - (h - 12) * su
        s += yol(i, "#eef4f7", k=3) + kirpyol(dik(-a, yb, w, -yb, sivi, c="none", k=0, op=.85) + cizgi(-a, yb, a, yb, "#fff", 4) + ic, i) + yol(i, k=3)
    else: s += el(0, -h, a, 13, "#e3e9ed", K, 4) + el(0, -h + 1, a - 12, 8, "#8b98a4", K, 2) + cizgi(-a * .68, -h + 34, -a * .68, -30, "#fff", 12, op=.7) + cizgi(-a, -h + 26, a, -h + 26, K, 1.5, op=.4)
    return g(s, x, y)
def tava(x, y, w=330, h=80, su=0, sivi="#f2c33d", ic="", yon=1, renk="#3a424a"):
    a = w / 2; b = a * .84; yb = -11 - (h - 11) * su
    s = yol(f"M{yon*a*.96} {-h+12}L{yon*(a+165)} {-h-26}", c=K, k=30) + yol(f"M{yon*a*.96} {-h+12}L{yon*(a+165)} {-h-26}", c="#59636c", k=23) + yol(f"M{yon*(a+40)} {-h-4}L{yon*(a+150)} {-h-29}", c="#8b98a4", k=4)
    i = f"M{-a+13} {-h}L{-b+10} -11H{b-10}L{a-13} {-h}z"
    s += yol(f"M{-a} {-h}L{-b} -6Q{-b+2} 0 {-b+10} 0H{b-10}Q{b-2} 0 {b} -6L{a} {-h}z", renk, k=4) + yol(i, "#e9eef1", k=2.5)
    if su: s += kirpyol(dik(-a, yb, w, -yb, sivi, c="none", k=0, op=.92) + cizgi(-a, yb, a, yb, "#fff3b8", 4) + ic, i) + yol(i, k=2.5)
    return g(s, x, y)
def saat(x, y, r=62, renk="#c0563f", s=10, d=10):
    q = lambda a, L, k: cizgi(x, y, x + L * math.sin(a), y - L * math.cos(a), K, k)
    return el(x, y, r, renk=renk, k=4) + el(x, y, r * .84, renk="#fffdf6", k=2) + "".join(cizgi(x + r * .7 * math.sin(i * math.pi / 6), y - r * .7 * math.cos(i * math.pi / 6), x + r * .78 * math.sin(i * math.pi / 6), y - r * .78 * math.cos(i * math.pi / 6), K, 4) for i in range(12)) + q(s * math.pi / 6 + d * math.pi / 360, r * .42, 7) + q(d * math.pi / 30, r * .64, 4) + el(x, y, 6, renk=K)
def pencere(x, y, w, h, manzara, cerceve="#ffffff", acik=False):
    """(x,y) sol üst. manzara: yerel (0,0)-(w,h) SVG."""
    s = kirp(manzara, 0, 0, w, h) + dik(0, 0, w, h, "none", c=K, k=22) + dik(0, 0, w, h, "none", c=cerceve, k=15)
    if not acik: s += cizgi(w / 2, 0, w / 2, h, K, 17) + cizgi(w / 2, 0, w / 2, h, cerceve, 11) + cizgi(0, h * .45, w, h * .45, K, 13) + cizgi(0, h * .45, w, h * .45, cerceve, 8)
    else: s += cokgen([(w, 0), (w + 74, -26), (w + 74, h + 26), (w, h)], cerceve, K, 4) + cokgen([(w + 12, 14), (w + 62, -2), (w + 62, h + 2), (w + 12, h - 14)], "#d5ecf7", K, 3) + cokgen([(0, 0), (-74, -26), (-74, h + 26), (0, h)], cerceve, K, 4) + cokgen([(-12, 14), (-62, -2), (-62, h + 2), (-12, h - 14)], "#d5ecf7", K, 3)
    return g(s + dik(-22, h + 8, w + 44, 20, cerceve, 3), x, y)
def tehlike(x, y, b=60, ic=""):
    k = b * .13; return g(cokgen([(0, -b), (b, 0), (0, b), (-b, 0)], "#ffffff", K, max(2, k * .3)) + cokgen([(0, -b + k), (b - k, 0), (0, b - k), (-b + k, 0)], "#ffffff", "#d62323", k * 1.25) + g(ic, 0, 0, b / 100), x, y)
def korozif():
    """Aşındırıcı simgesi, ~±60 yerel. Solda yenmiş metal çubuk, sağda yenmiş el."""
    B = "#111820"
    s = ""
    s += g(dik(-30, -7, 58, 14, "#fff", 6, c=B, k=4) + dik(-28, 0, 54, 6, B, 3, c="none", k=0) + dik(28, -10, 6, 20, B, 2, c="none", k=0), -22, -44, .82, 158) + g(dik(-30, -7, 58, 14, "#fff", 6, c=B, k=4) + dik(-28, -6, 54, 6, B, 3, c="none", k=0) + dik(28, -10, 6, 20, B, 2, c="none", k=0), 34, -40, .82, 158)
    s += "".join(damla(a, b, 11, B, "none", 0) for a, b in ((-49, -20), (-49, -6), (-49, 7), (7, -16), (7, -2)))
    s += yol("M-76 18H-60C-58 27-53 24-50 30C-47 24-41 29-38 18H-20V31H-76z", B, "none", 0)
    s += yol("M-14 25C-6 17 0 15 6 14C5 21 9 19 11 23C14 18 16 20 18 13C28 13 42 14 58 16L74 14V34C58 42 40 45 22 44L8 41C2 39 3 34 9 34L24 34C16 33 2 31-8 32C-17 33-19 28-14 25z", B, "none", 0)
    return g(s, 1, 4, .74)
def yumurta(x, y, a=70, b=90, renk="#fdf8ee", don=90, c=K):
    d, u = grad("#ffffff", renk, "r"); return g(d + yol(f"M0 {-b}C{a*.75} {-b} {a} {-b*.1} {a} {b*.2}A{a} {b*.8} 0 0 1 {-a} {b*.2}C{-a} {-b*.1} {-a*.75} {-b} 0 {-b}z", u, c, 3.5), x, y, 1, don)
def oval(a, b): return f"M0 {-b}C{a*.75} {-b} {a} {-b*.1} {a} {b*.2}A{a} {b*.8} 0 0 1 {-a} {b*.2}C{-a} {-b*.1} {-a*.75} {-b} 0 {-b}z"
def tupic(s, w, h):
    q = w / 2 - 3; return kirpyol(s, f"M{-q} {-h}V{-w/2}A{q} {q} 0 0 0 {q} {-w/2}V{-h}z")
def termrack(x, y, n, ara=70, h=270, dolu=.55, ic=lambda i, xx: ""):
    w = n * ara + 30; s = golge(x, y + 3, w * .55) + dik(x - w / 2, y - 150, 14, 150, "#c08a57", 3) + dik(x + w / 2 - 14, y - 150, 14, 150, "#c08a57", 3) + dik(x - w / 2 - 8, y - 18, w + 16, 18, "#d3a070", 4)
    for i in range(n): xx = x + (i - (n - 1) / 2) * ara; s += termometre(xx, y - 18, h, dolu) + ic(i, xx)
    return s + dik(x - w / 2 - 6, y - 158, w + 12, 22, "#d3a070", 4)
def tarti(x, y, w=360, ekran=""):
    """Dijital tartı, hafif yukarıdan: yuvarlak tabla, büyük boş ekran."""
    a = w / 2; return g(golge(0, 3, a * 1.05) + yol(f"M{-a*.86} -128H{a*.86}L{a} -20Q{a} 0 {a-22} 0H{-a+22}Q{-a} 0 {-a} -20z", "#eef1f3", k=4) + yol(f"M{-a} -34H{a}", c="#aab5bd", k=3) + el(0, -122, a * .74, a * .2, "#8b98a4", K, 3) + el(0, -134, a * .78, a * .21, "#d3dbe0", K, 4) + yol(f"M{-a*.6} -140Q{-a*.3} -162 {a*.1} -164", c="#fff", k=6) + dik(-a * .38, -78, a * .76, 38, "#cfe0cf", 5) + el(a * .62, -58, 11, renk="#e08a2c", k=2.5) + el(-a * .62, -58, 11, renk="#8b98a4", k=2.5), x, y)
def cene(x, y, w=70): return dik(x - w / 2 - 10, y - 17, w + 20, 34, "#6b7782", 8, k=3.5) + cizgi(x - w / 2, y - 7, x + w / 2, y - 7, "#aab4bc", 4)
def kepce(b=1): return yol("M-60 0C-60 34 60 34 60 0L44 -34H-44z", "#c3ccd2", k=3.5) + dik(58, -12, 120, 18, "#3b4654", 8, k=3)
def cubuk(L=330): return dik(-L / 2, -7, L, 14, "#dff0f8", 7, k=3) + cizgi(-L / 2 + 12, -2, L / 2 - 30, -2, "#fff", 3)
def tas(x, y, ic, a=120, renk="#d7ebf4"):  # kâse
    return el(x + 6, y + 4, a * .75, a * .16, "#000", "none", 0, .15) + el(x, y - a * .8, a, a * .26, "#eef7fb", K, 3.5) + ic + yol(f"M{x-a} {y-a*.8}C{x-a*.94} {y-a*.2} {x-a*.5} {y} {x} {y}S{x+a*.94} {y-a*.2} {x+a} {y-a*.8}A{a} {a*.26} 0 0 1 {x-a} {y-a*.8}z", renk, k=4, op=.9) + yol(f"M{x-a*.78} {y-a*.48}Q{x-a*.66} {y-a*.24} {x-a*.42} {y-a*.12}", c="#fff", k=8)
