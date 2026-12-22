"""Bu kazanımın ek nesneleri (svciz üstüne)."""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *
import random, math
SU = "#bfe0f2"      # renksiz sıvı
def civi(x, y, L=150, don=0, pas=False, w=12, tohum=3):
    """(x,y) sivri uç; gövde yukarı."""
    r = random.Random(tohum); d, u = grad("#7f8b96", "#6f7b86", "x", "#f4f8fa") if not pas else grad("#8a451e", "#7a3a18", "x", "#cf7a35")
    h = w / 2; s = d + yol(f"M{-h} {-L+6}V{-w*1.9}L0 0L{h} {-w*1.9}V{-L+6}z", u, k=2.5) + dik(-w * 1.15, -L, w * 2.3, w * .75, u, w * .2, k=2.5)
    s += "".join(cizgi(-h + 2, -L + w * (1.5 + .5 * i), h - 2, -L + w * (1.5 + .5 * i), K, 1.4, op=.6) for i in range(3))
    if pas:
        for i in range(int(L / w * 9)):
            yy = r.uniform(-L + 4, -w * 1.5); xx = r.uniform(-h, h); b = r.uniform(w * .08, w * .27)
            s += el(round(xx, 1), round(yy, 1), round(b, 1), round(b * r.uniform(.6, 1.2), 1), r.choice(["#d9803a", "#a9521f", "#e39a4f", "#7a3a18", "#c2682a"]), "#7a3a18", 1)
    return g(s, x, y, 1, don)
def tipa(x, y, w=60, h=54, renk="#7c5a4a"):
    """(x,y) alt orta; üst geniş."""
    a, b = w / 2 * 1.22, w / 2 * .9; return yol(f"M{x-a} {y-h}L{x-b} {y}Q{x} {y+w*.1} {x+b} {y}L{x+a} {y-h}z", renk) + el(x, y - h, a, w * .13, "#997363")
def pamuk(x, y, w=80, h=50, tohum=1):
    r = random.Random(tohum); P = [(math.cos(a) * w * .36, math.sin(a) * h * .3, w * r.uniform(.15, .2)) for a in (i * 2 * math.pi / 10 for i in range(10))]
    s = "".join(el(round(x + a), round(y + b), round(c), renk="#fff", c="#8d9aa5", k=5) for a, b, c in P) + "".join(el(round(x + a), round(y + b), round(c), renk="#fdfeff", c="none", k=0) for a, b, c in P) + el(x, y, w * .36, h * .36, "#fdfeff", "none", 0)
    for i in range(6):
        a, b = x + r.uniform(-w * .34, w * .3), y + r.uniform(-h * .3, h * .3); s += yol(f"M{a:.0f} {b:.0f}q{w*.08:.0f}-{h*.12:.0f} {w*.16:.0f} 0", c="#c6d0d8", k=2.5)
    return s
def yigin(x, y, w=140, h=50, renk="#fdfdfd", koyu="#c3ccd3", n=40, tohum=1, kristal=False, renk2=None, kon=K):
    r = random.Random(tohum); a = w / 2
    s = yol(f"M{x-a} {y}C{x-a*.75} {y-h*.15} {x-a*.45} {y-h*.95} {x} {y-h}C{x+a*.4} {y-h*.98} {x+a*.72} {y-h*.2} {x+a} {y}Q{x} {y+h*.22} {x-a} {y}z", renk, kon, 2.5)
    for i in range(n):
        t = r.uniform(-.82, .82); up = h * (1 - abs(t) ** 1.25) * r.uniform(.02, .86); q = r.uniform(w * .014, w * .026); c = r.choice([koyu, renk2 or renk])
        s += (g(dik(-q * 1.5, -q * 1.5, q * 3, q * 3, "#ffffff" if i % 2 else renk, 1, koyu, 1.8), round(x + a * t, 1), round(y - up, 1), 1, r.randint(0, 80)) if kristal else el(round(x + a * t, 1), round(y - up, 1), round(q, 1), renk=c, c="none", k=0))
    return s
def tabak(x, y, w=260, renk="#fbfcfd", ic="", der=.26):
    """Hafif üstten görünen sığ tabak; (x,y) merkez."""
    a = w / 2; b = a * der; return golge(x, y + b * .95, a * .9) + yol(f"M{x-a} {y}C{x-a*.85} {y+b*1.6} {x-a*.4} {y+b*1.9} {x} {y+b*1.9}S{x+a*.85} {y+b*1.6} {x+a} {y}z", renk) + el(x, y, a, b, renk) + el(x, y + b * .08, a * .78, b * .72, "#eef2f5", "#b4c0c9", 2) + ic
def gozluk(x, y, b=1, renk="#4a90c2"):
    s = golge(0, 52, 150) + yol("M-142-8C-190-30-206 6-186 34C-176 46-160 30-146 18M142-8C190-30 206 6 186 34C176 46 160 30 146 18", "none", "#38444f", 13)
    s += yol("M-146-30Q-150-58-116-60H116Q150-58 146-30L138 24Q134 52 102 52H46C28 52 24 22 0 22S-28 52-46 52H-102Q-134 52-138 24z", renk) + yol("M-126-28Q-128-44-108-44H108Q128-44 126-28L120 18Q117 36 98 36H54C38 36 30 6 0 6S-38 36-54 36H-98Q-117 36-120 18z", "#dff1fa", K, 2.5)
    return g(s + yol("M-104 20L-72-32M-84 24L-56-22M46 18L76-32", c="#fff", k=7), x, y, b)
def damlalik(x, y, L=190, don=0, sivi=None):
    """(x,y) uç; yukarı doğru uzar."""
    s = f'<path d="M-3 0L-5 {-L*.2}Q-12 {-L*.26} -12 {-L*.32}V{-L*.68}H12V{-L*.32}Q12 {-L*.26} 5 {-L*.2}L3 0z" fill="#e6f2f8" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
    if sivi: s += yol(f"M-2-3L-3 {-L*.2}Q-9 {-L*.27} -9 {-L*.33}V{-L*.5}H9V{-L*.33}Q9 {-L*.27} 3 {-L*.2}L2-3z", sivi, "none", 0)
    return g(s + yol(f"M-15 {-L*.66}H15V{-L*.73}C24 {-L*.8} 21 {-L} 0 {-L}S-24 {-L*.8} -15 {-L*.73}z", "#b9473c") + yol(f"M-8 {-L*.8}Q-9 {-L*.9} -2 {-L*.94}", c="#fff", k=4, op=.6), x, y, 1, don)
def serit(x, y, w=44, h=190, ust="#5279cf", alt=None, oran=.5, don=0):
    """Turnusol kâğıdı; (x,y) üst orta. alt: alt bölümün rengi."""
    s = dik(-w / 2, 0, w, h, ust, 3, K, 3)
    if alt: s += yol(f"M{-w/2+1.5} {h*(1-oran)}q{w*.25}-6 {w*.5} 0t{w*.5-3} 0V{h-1.5}H{-w/2+1.5}z", alt, "none", 0) + dik(-w / 2, 0, w, h, "none", 3, K, 3)
    return g(s, x, y, 1, don)
def balon_sonuk(x, y, b=33, renk="#dc3a3a", toz=False, yon=1, o=1):
    """(x,y) ağız ortası; yana sarkar."""
    s = yol(f"M{-b} 22V-8C{-b}-46-8-66 26-62C74-58 104-30 118 14C132 40 164 62 160 104C156 152 74 158 62 112C54 78 80 58 74 30C68 6 54-14 {b}-10V22z", renk) + yol(f"M-14-34C10-52 52-44 74-22M4 10C8-14 26-28 44-24M96 6C100 18 100 30 96 42M{-b+12} 8V-6", c="#8f1f24", k=3, op=.7) + yol("M132 58C146 72 150 86 148 98", c="#fff", k=6, op=.45)
    if toz: s += yol("M66 104Q104 84 157 98C158 146 80 152 66 104z", "#fff6f4", "#a8353a", 2, .92) + "".join(el(a, c, 2.5, renk="#d9b9b6", c="none", k=0) for a, c in ((84, 108), (98, 118), (112, 102), (126, 114), (92, 128), (112, 130), (142, 108), (134, 126)))
    s += dik(-b - 5, 14, 2 * b + 10, 13, renk, 6); t = g(s, 0, 0, o); return f'<g transform="translate({x},{y}) scale({yon},1)">{t}</g>'
def balon_sisik(x, y, R=130, b=33, renk="#dc3a3a"):
    d, u = grad("#ff9a90", renk, "r", renk); H = -R - 74
    return g(d + yol(f"M{-b} 22V-10C{-b}-44 {-R} {H*.42:.0f} {-R} {H}A{R} {R*1.06:.0f} 0 0 1 {R} {H}C{R} {H*.42:.0f} {b}-44 {b}-10V22z", u) + dik(-b - 5, 14, 2 * b + 10, 13, renk, 6) + yol(f"M{-R*.68:.0f} {H-R*.1:.0f}Q{-R*.62:.0f} {H-R*.6:.0f} {-R*.2:.0f} {H-R*.76:.0f}", c="#fff", k=12, op=.7), x, y)
def kopuk(x0, x1, y, h=40, n=40, tohum=1, r=(8, 20)):
    q = random.Random(tohum); P = sorted([(q.uniform(x0, x1), y - q.uniform(0, h), q.uniform(*r)) for _ in range(n)], key=lambda p: p[1])
    return "".join(el(round(a), round(b), round(c), renk="#ffffff", c="#9fc0d3", k=2, op=.95) + el(round(a - c * .3), round(b - c * .3), round(c * .22, 1), renk="#dceef7", c="none", k=0) for a, b, c in P)
def kabar(x0, y0, x1, y1, n=20, tohum=1, r=(4, 9)):  # suda belirgin kabarcık
    return kabarcik(x0, y0, x1, y1, n, tohum, r, "#5f97b8")
def bek(x, y, h=150, yan=True, ah=80):
    """Bunzen beki; alev dahil üst y-h-ah."""
    s = golge(x, y + 2, 70) + yol(f"M{x-58} {y}Q{x-54} {y-20} {x-20} {y-24}H{x+20}Q{x+54} {y-20} {x+58} {y}z", "#5f6b76") + dik(x + 14, y - 50, 56, 12, "#8b98a4", 4) + dik(x - 13, y - h, 26, h - 22, "#aab4bc", 3) + dik(x - 18, y - 62, 36, 26, "#c79a3c", 4) + dik(x - 16, y - h - 4, 32, 10, "#8b98a4", 3)
    return (alev(x, y - h - 2, ah) if yan else "") + s
def miknatis(x, y, o=1, demir=""):
    """At nalı mıknatıs, uçları AŞAĞI; (x,y) uçların ortası. demir: tutunan tozlar için SVG (yerel)."""
    s = demir + yol("M-80 0V-110A80 80 0 0 1 80-110V0H34V-110A34 34 0 0 0-34-110V0z", "#d63a3a") + yol("M-80 0V-38H-34V0zM34 0V-38H80V0z", "#d5dce1") + yol("M-64-52V-110A64 64 0 0 1-30-166", c="#fff", k=7, op=.5)
    return g(s, x, y, o)
def kibrit_kutusu(x, y, b=1, don=0):
    s = yol("M-90-20L-60-62H100L72-20z", "#d9a441") + yol("M-90-20H72V26H-90z", "#c0563f") + yol("M72-20L100-62V-18L72 26z", "#8a5a36") + yol("M-60-28L-42-54H76L60-28z", "#f3e2b0", K, 2) + yol("M-22-32l12-18l6 14l10-16l4 20z", "#e07b2a", "#a34a1c", 2)
    return g(golge(0, 28, 96) + s, x, y, b, don)
def rulo(x, y, w=120, h=190):
    a = w / 2; s = golge(x, y + 4, a * 1.2) + yol(f"M{x-a} {y-h}V{y}A{a} {a*.3} 0 0 0 {x+a} {y}V{y-h}z", "#fbfcfd") + el(x, y - h, a, a * .3, "#f1f4f6") + el(x, y - h, a * .34, a * .11, "#b98a5e")
    s += yol(f"M{x+a} {y-h+4}q46 6 50 40V{y-8}q-20 10-50 12", "#ffffff") + "".join(cizgi(x - a + 12, y - h * t + 14, x + a - 10, y - h * t + 14, "#d7dfe5", 2, "4 9") for t in (.3, .55, .8)); return s
def etiketli_sise(x, y, w=110, h=290, su=.66, renk=SU, kapak="#2f78b7", tur="damla", cam="#dcecf5", er="#f6f2e6"):
    """Etiketinde resim olan şişe: tur = damla | uzum | yok."""
    s = sise(x, y, w, h, su, renk, kapak, cam, er if tur != "yok" else None); cy = y - h * .37; q = w / 110
    if tur == "damla": s += g(yol("M0-26C10-8 20 2 20 13A20 20 0 0 1-20 13C-20 2-10-8 0-26z", "#4a9ad6", K, 2), x, cy, q)
    if tur == "uzum": s += g("".join(el(a, b, 9, renk="#7d3f98", c="#4b2260", k=1.5) for a, b in ((-16, -8), (0, -10), (16, -8), (-8, 4), (8, 4), (0, 17))) + yol("M0-18q-4-10 6-14q14 0 12 10z", "#5fa653", "#35683a", 1.5), x, cy, q)
    if tur == "zeytin": s += g(el(-10, 4, 13, 17, "#8ea03a", K, 2) + el(12, 6, 12, 15, "#6f8130", K, 2) + yol("M-22-20Q0-30 22-18", c="#4c6b2c", k=4), x, cy, q)
    return s
KIR, MAV = "#e2566a", "#4f7fd8"     # turnusol renkleri
def cinko(x, y, b=22, tohum=1):
    r = random.Random(tohum); p = [(round(x + b * r.uniform(.75, 1.1) * math.cos(a), 1), round(y + b * .72 * r.uniform(.75, 1.1) * math.sin(a), 1)) for a in (i * 2 * math.pi / 8 for i in range(8))]
    return cokgen(p, "#8f9aa4", K, 2.5) + yol(f"M{x-b*.5:.1f} {y-b*.1:.1f}L{x-b*.1:.1f} {y-b*.42:.1f}L{x+b*.4:.1f} {y-b*.25:.1f}", c="#e3e9ed", k=max(2, b * .14)) + yol(f"M{x-b*.1:.1f} {y-b*.4:.1f}L{x+b*.1:.1f} {y+b*.2:.1f}L{x+b*.6:.1f} {y+b*.2:.1f}", c="#626d77", k=max(1.5, b * .09))
def eldiven(x, y, b=1, don=0, renk="#e9b23a", ay=False):
    """(x,y) bilek ortası; parmaklar yukarı."""
    P = [(-46, -150, -62, -262, 34), (-14, -160, -18, -296, 35), (20, -160, 26, -288, 35), (50, -150, 66, -250, 32), (-40, -80, -112, -150, 36)]
    av = "M-52 0C-50-40-66-90-62-160H66C70-100 52-50 52 0z"
    s = "".join(cizgi(a, c, d, e, K, w + 6) for a, c, d, e, w in P) + yol(av, renk, K, 6) + "".join(cizgi(a, c, d, e, renk, w) for a, c, d, e, w in P) + yol(av, renk, "none", 0)
    s += yol("M-30-150V-130M4-156V-132M36-150V-130M-40-60Q-10-90 10-60", c="#000", k=3, op=.25) + dik(-60, -14, 120, 26, renk, 10) + "".join(cizgi(a - 6, c + 6, d - 6, e + 4, "#fff", 5, op=.35) for a, c, d, e, w in P[:4])
    return g(f'<g transform="scale({-1 if ay else 1},1)">{s}</g>', x, y, b, don)
def klips(x, y, don=0, renk="#c62828"):
    """Timsah klips; ağız ucu (x,y), kablo yukarıda."""
    return g(yol("M0 0L-9-26L-11-66H11L9-26z", "#c3ccd3", k=2.5) + yol("M0-4V-26M-5-14l5 4l5-4M-6-24l6 4l6-4", c=K, k=2) + yol("M-12-52Q-14-96-6-104H6Q14-96 12-52z", renk, k=2.5), x, y, 1, don)
def ampul_yuva(x, y, r=46, yanik=False, w=150):
    return golge(x, y + 2, w * .55) + ampul(x, y - 34, r, yanik) + dik(x - r * .62, y - 52, r * 1.24, 34, "#38444f", 5) + dik(x - w / 2, y - 22, w, 22, "#d3a070", 5) + el(x - w * .4, y - 24, 7, 5, "#c79a3c", K, 2) + el(x + w * .4, y - 24, 7, 5, "#c79a3c", K, 2)
def pil_yuva(x, y, w=170, h=60, yon=1):
    return golge(x, y + 2, w * .66) + pil(x, y - 12, w, h, yon) + yol(f"M{x-w*.62} {y-h*.95}V{y}H{x+w*.62}V{y-h*.95}H{x+w*.62-12}V{y-14}H{x-w*.62+12}V{y-h*.95}z", "#5f6b76", k=3)
def mermer(x, y, b=30, tohum=1):
    r = random.Random(tohum); n = 7; p = [(round(x + b * r.uniform(.85, 1.15) * math.cos(a), 1), round(y + b * .78 * r.uniform(.85, 1.15) * math.sin(a), 1)) for a in (i * 2 * math.pi / n + .3 for i in range(n))]
    return cokgen(p, "#f5f6f7", K, 3) + yol(f"M{x-b*.6:.0f} {y-b*.1:.0f}q{b*.4:.0f} {b*.1:.0f} {b*.6:.0f} {b*.3:.0f}t{b*.5:.0f}-{b*.1:.0f}M{x-b*.1:.0f} {y-b*.5:.0f}q{b*.1:.0f} {b*.3:.0f} {b*.5:.0f} {b*.3:.0f}", c="#a9b3bb", k=2.5)
def limon_kesit(x, y, r=60, ry=None, don=0, kabuk=True):
    """Limonun kesik yüzü (daire ya da elips)."""
    k = (ry or r) / r; s = el(0, 0, r, renk="#f6d02f", k=3.5) + el(0, 0, r * .89, renk="#fdf8df", c="none", k=0)
    for i in range(9):
        a, b = i * 2 * math.pi / 9 + .06, (i + 1) * 2 * math.pi / 9 - .06; f = lambda t, q: f"{r*q*math.cos(t):.1f} {r*q*math.sin(t):.1f}"
        s += yol(f"M{f((a+b)/2, .1)}L{f(a, .74)}Q{f((a+b)/2, .92)} {f(b, .74)}z", "#fbe56b", "#e2bd2a", 2)
    return f'<g transform="translate({x},{y}) rotate({don}) scale(1,{k})">{s}</g>'
def limon_yarim(x, y, r=60, don=0):
    """Yandan yarım limon; kesik yüz üstte/önde."""
    return g(yol(f"M{-r} 0C{-r} {r*.75} {-r*.4} {r*1.0} {-r*.12} {r*1.05}Q0 {r*1.25} {r*.12} {r*1.05}C{r*.4} {r} {r} {r*.75} {r} 0z", "#f6d02f", k=3.5) + yol(f"M{-r*.7} {r*.45}Q{-r*.5} {r*.75} {-r*.25} {r*.86}", c="#fff", k=5, op=.6) + limon_kesit(0, 0, r, r * .36), x, y, 1, don)
def tam_limon(x, y, r=60, don=0):
    return g(yol(f"M{-r*1.35} 0C{-r*1.2} {-r*.2} {-r*1.1} {-r*.9} 0 {-r*.9}S{r*1.2} {-r*.2} {r*1.4} {-r*.04}C{r*1.2} {r*.2} {r*1.1} {r*.9} 0 {r*.9}S{-r*1.2} {r*.2} {-r*1.35} 0z", "#f6d02f", k=3.5) + yol(f"M{-r*.7} {-r*.4}Q{-r*.3} {-r*.74} {r*.2} {-r*.7}", c="#fff", k=7, op=.6) + "".join(el(a * r, b * r, 2.5, renk="#d9ae1f", c="none", k=0) for a, b in ((.1, .2), (.4, -.1), (-.3, .3), (.5, .3), (-.1, -.2), (-.6, .1), (.2, .6))), x, y, 1, don)
