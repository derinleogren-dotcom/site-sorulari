import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import *; from seker import *
from svciz import _id
R = {}
R4 = dict(k="#e04848", m="#3f7fd0", y="#4caf50", s="#f3c623")
def sogan(x, y, b=1, don=0, tohum=1):
    """Kuru kabuklu kahverengi soğan; (x,y) kök tablasının altı."""
    d, u = grad("#f1b878", "#a8602b", "r", "#d18a45"); c = _id(); p = "M0 0C-34-2-96-30-98-92C-98-150-46-176-20-206C-14-222-14-240-20-262C-8-256-2-262 6-270C8-258 18-262 24-256C16-238 16-222 22-206C48-176 98-150 98-92C96-30 34-2 0 0z"
    s = d + yol(p, u, K, 4) + f'<clipPath id="{c}"><path d="{p}"/></clipPath><g clip-path="url(#{c})">'
    s += "".join(yol(f"M{a*.16:.0f} 0C{a*1.05:.0f}-20 {a*1.15:.0f}-130 {a*.16:.0f}-222", c="#8a4a1e", k=2.6, op=.6) for a in (-84, -52, -22, 14, 46, 78)) + yol("M-66-128C-60-150-46-162-36-172", c="#fff", k=9, op=.55) + '</g>'
    return g(s + el(0, -3, 25, 8, "#cdb38a", K, 3) + "".join(cizgi(a, -4, a, 2, "#8a6a42", 2) for a in (-14, -5, 4, 13)), x, y, b, don)

# ---------- P24 yapı tuğlaları (yandan)
def tugla(x, y, renk, w=84, h=66, don=0, cik=True):  # (x,y) sol alt
    s = "".join(dik(9 + i * (w - 18 - 18) / 2, -h - 11, 18, 14, renk, 3, k=3) + cizgi(13 + i * (w - 36) / 2, -h - 6, 13 + i * (w - 36) / 2, -h - 2, "#fff", 3, op=.6) for i in range(3)) if cik else ""
    return g(s + dik(0, -h, w, h, renk, 4, k=3.5) + cizgi(9, -h + 9, w - 10, -h + 9, "#fff", 4, op=.5) + dik(0, -14, w, 14, "#000", 4, "none", 0, .1), x, y, 1, don)
UST, ALT = "kmsymksy", "ymkkmysm"
def p24a():
    s = ust(780, 620, "#eef1f3") + el(390, 422, 370, 18, "#000", "none", 0, .13)
    return s + "".join(tugla(34 + i * 89, 418, R4[a], 89, 84) for i, a in enumerate(ALT)) + "".join(tugla(34 + i * 89, 334, R4[a], 89, 84) for i, a in enumerate(UST))
def p24b():
    s = ust(780, 620, "#eef1f3") + el(390, 366, 370, 16, "#000", "none", 0, .13)
    s += "".join(tugla(34 + i * 89, 362, R4[a], 89, 84) for i, a in enumerate(ALT)) + "".join(tugla(34 + i * 89, 146, R4[a], 89, 84) for i, a in enumerate(UST)) + el(390, 588, 330, 18, "#000", "none", 0, .13)
    for x, y, c, d in [(80, 584, "k", 0), (190, 584, "s", 0), (300, 584, "m", 0), (412, 584, "y", 0), (524, 584, "m", 0), (636, 584, "s", 0), (128, 506, "y", -9), (250, 506, "m", 7), (362, 504, "k", -5), (478, 508, "s", 8), (590, 504, "k", -8), (250, 584, "y", 0)][:11]: s += tugla(x, y, R4[c], 86, 66, d)
    return s
R["P24"] = paneller([p24a(), p24b()], 780, 620)

# ---------- P43 soğan kökleri
def p43(uzun):
    W, H = 780, 760; s = masa(W, H, 690, "#8fa9a0", "#f4f0e4") + dik(70, 60, 640, 470, "#dcecf4", 6, "#b9a98c", 10) + cizgi(390, 60, 390, 530, "#b9a98c", 9) + el(660, 470, 0) + yol("M76 440Q230 380 386 430M394 430Q560 370 704 436", c="#a8c99a", k=16, op=.6)
    x, T, D = 390, 330, 712; q = random.Random(7); s += golge(x, D + 2, 150)
    s += f'<path d="M{x-92} {T}V{T+26}Q{x-140} {T+44} {x-140} {T+84}V{D-22}Q{x-140} {D} {x-116} {D}H{x+116}Q{x+140} {D} {x+140} {D-22}V{T+84}Q{x+140} {T+44} {x+92} {T+26}V{T}z" fill="#e8f3f8" fill-opacity=".85"/>'
    s += yol(f"M{x-135} {T+68}V{D-24}Q{x-135} {D-5} {x-114} {D-5}H{x+114}Q{x+135} {D-5} {x+135} {D-24}V{T+68}z", "#9dd3f0", "none", 0, .72)
    yy = T + 52; k = ""
    if uzun:
        for i in range(17):
            a = -40 + i * 5; e = a * 2.35 + q.uniform(-8, 8); L = q.uniform(220, 288) - abs(a) * 1.1; d = egri([(x + a * .7, yy), (x + a * 1.5 + q.uniform(-6, 6), yy + L * .33), (x + e * .95 + q.uniform(-13, 13), yy + L * .68), (x + e, yy + L)]); k += yol(d, c="#8e8a72", k=9.5) + yol(d, c="#fdfcf2", k=6)
    else: k = "".join(yol(f"M{x-24+i*8} {yy}v{16 + i * 5 % 7}", c="#8e8a72", k=9.5) + yol(f"M{x-24+i*8} {yy}v{15 + i * 5 % 7}", c="#fdfcf2", k=6) for i in range(7))
    s += k + yol(f"M{x-137} {T+68}Q{x} {T+82} {x+137} {T+68}", c="#fff", k=4) + sogan(x, yy + 3, 1.18)
    s += yol(f"M{x-92} {T}V{T+26}Q{x-140} {T+44} {x-140} {T+84}V{D-22}Q{x-140} {D} {x-116} {D}H{x+116}Q{x+140} {D} {x+140} {D-22}V{T+84}Q{x+140} {T+44} {x+92} {T+26}V{T}", k=4.5) + dik(x - 104, T - 4, 208, 15, "#dfeef5", 7, k=3.5, op=.75) + cizgi(x - 118, T + 100, x - 118, D - 40, "#fff", 9, op=.7)
    return s
R["P43"] = paneller([p43(True), p43(False)], 780, 760)

# ---------- P51 eşlenme modeli malzemeleri
def p51():
    W, H = 1800, 820; s = ust(W, H, "#cfe0ea", "#b3cad8"); q = random.Random(4)
    for y in (100, 160): s += meyan(720, y + 5, 1720, y - 12, "#6b3f24", "#3a1f10", "#a87350", 42)
    s += meyan(90, 720, 830, 748, "#f08c2e", "#b35a10", "#ffc58a", 42) + meyan(110, 646, 850, 662, "#f08c2e", "#b35a10", "#ffc58a", 42)
    for i, c in enumerate("kmys"): s += kase_ayi(*[(200, 440), (540, 380), (880, 440), (1220, 380)][i], 152, R4[c], "#fbf3e2", 12, 11 + i, .9)
    s += kase_ust(1560, 610, 132, "#c98f8f", "".join(marsmelov(1560 + a, 610 + b, 27, q.randint(-70, 70)) for a, b in serp(8, 78, 54, 4))) + kurdan_kutu(110, 40, 260, 170, "#d98a3d", 4, 9) + kurdan(450, 120, 660, 90, 9) + kurdan(1010, 700, 1210, 740, 9) + kurdan(1050, 650, 1250, 655, 9)
    return W, H, s
R["P51"] = p51()

# ---------- P54 soğan deneyi malzemeleri
def kavanoz_bos(x, y): return kavanoz(x, y, 190, 236, 0, kapak=None)
def surahi(x, y):
    s = golge(x, y + 2, 120) + yol(f"M{x+94} {y-250}C{x+190} {y-270} {x+190} {y-70} {x+92} {y-76}", c=K, k=30) + yol(f"M{x+94} {y-250}C{x+190} {y-270} {x+190} {y-70} {x+92} {y-76}", c="#dcecf5", k=22)
    p = f"M{x-128} {y-318}Q{x-96} {y-300} {x-94} {y-270}L{x-104} {y-20}Q{x-104} {y} {x-80} {y}H{x+80}Q{x+104} {y} {x+104} {y-20}L{x+92} {y-312}z"
    return s + yol(p, "#e4f1f7", K, 4.5) + yol(f"M{x-94} {y-218}L{x-99} {y-20}Q{x-99} {y-5} {x-80} {y-5}H{x+80}Q{x+99} {y-5} {x+99} {y-20}L{x+91} {y-218}z", "#8fcdf0", "none", 0, .8) + el(x - 1, y - 218, 92, 11, "#b5e0f7", "#fff", 2) + cizgi(x - 74, y - 280, x - 80, y - 30, "#fff", 9, op=.65)
def damlalik(x, y):
    return golge(x, y + 2, 52) + dik(x - 46, y - 116, 92, 116, "#9a6238", 14, k=4) + dik(x - 40, y - 66, 80, 60, "#6e3f1f", 10, c="none", k=0) + yol(f"M{x-46} {y-104}Q{x-40} {y-128} {x-20} {y-134}H{x+20}Q{x+40} {y-128} {x+46} {y-104}z", "#9a6238", K, 4) + dik(x - 24, y - 164, 48, 34, "#2f3b4a", 4) + "".join(cizgi(x - 14 + i * 9, y - 158, x - 14 + i * 9, y - 136, "#7b8791", 2.5) for i in range(4)) + yol(f"M{x-15} {y-164}C{x-22} {y-196} {x-17} {y-222} {x} {y-222}S{x+22} {y-196} {x+15} {y-164}z", "#e2574c", K, 4) + cizgi(x - 32, y - 96, x - 32, y - 24, "#fff", 7, op=.5)
def p54():
    W, H = 1840, 820; s = masa(W, H, 280, "#e7ecef", "#e9dfcf") + "".join(cizgi(x, 0, x, 280, "#d8cab2", 3) for x in range(115, W, 230)) + cizgi(0, 140, W, 140, "#d8cab2", 3)
    s += "".join(kavanoz_bos(160 + i * 222, 440) for i in range(4)) + mezur(1080, 430, 80, 380, 0) + damlalik(1270, 430) + surahi(1560, 440)
    s += "".join(golge(180 + i * 235 + 6, 690 + (i % 2) * 26, 90) + sogan(180 + i * 235, 690 + (i % 2) * 26, .92, [-3, 2, -2, 4][i]) for i in range(4))
    kal = dik(0, 8, 300, 34, "#000", 12, "none", 0, .13) + dik(0, -17, 205, 34, "#2f78b7", 10, k=3.5) + dik(185, -20, 110, 40, "#23405c", 10, k=3.5) + cizgi(18, -6, 170, -6, "#fff", 5, op=.5) + dik(-8, -12, 12, 24, "#23405c", 3)
    return W, H, s + cetvel(1070, 590, 680, 62, 30, "#f3d27a", 2) + g(kal, 1240, 730, 1.15, -5)
R["P54"] = p54()

# ---------- P59 kök bölgeleri: K = uç (solda), L = orta, M = yaşlı bölge (sağda)
def p59():
    W, H = 1800, 660; cy = 320; q = random.Random(12); s = ust(W, H, "#dbe5ea") + dik(38, 84, 1740, 500, "#000", 8, "none", 0, .12) + dik(30, 70, 1740, 500, "#f7fbfd", 8, "#8aa3b1", 4) + dik(44, 84, 1712, 472, "none", 4, "#d5e4ec", 3)
    ya = lambda x: 82 * min(1, max(0, (x - 86) / 300)) ** .42 if x < 386 else 82 + (x - 386) * .008
    U = [(x, cy - ya(x)) for x in [86, 92, 102, 120, 150, 190, 240, 300, 386, 600, 900, 1200, 1500, 1722]]; A = [(x, 2 * cy - y) for x, y in U][::-1]; p = egri(U) + "L" + egri(A)[1:] + "z"; c = _id()
    for i in range(13):   # emici tüyler yalnız M bölgesinde
        x = 1228 + i * 37 + q.uniform(-8, 8); L = min(118, 40 + i * 14) * q.uniform(.8, 1.1)
        for t in (1, -1): e = q.uniform(-22, 22); d = f"M{x:.0f} {cy-t*(ya(x)-4):.0f}q{e:.0f} {-t*L*.5:.0f} {e*.4:.0f} {-t*L:.0f}"; s += yol(d, c="#9c9a80", k=8) + yol(d, c="#fbfaf0", k=4.5)
    u = _id(); s += f'<linearGradient id="{u}">' + "".join(f'<stop offset="{o}" stop-color="{k}"/>' for o, k in ((0, "#bfa964"), (.1, "#c9b676"), (.2, "#dccf9c"), (.32, "#f3edd0"), (.5, "#fcfaeb"), (1, "#f6efd9"))) + '</linearGradient>'; u = f"url(#{u})"; s += yol(p, u) + f'<clipPath id="{c}"><path d="{p}"/></clipPath><g clip-path="url(#{c})">'
    x = 80
    while x < 1790:   # hücre uzunluğu uçtan geriye doğru artar
        w = (20 if x < 420 else min(120, 20 + (x - 420) * .16)) * q.uniform(.85, 1.15); n = 9 if x < 420 else 7
        for j in range(n): y = cy - 88 + j * 176 / n; s += dik(round(x + (w / 2 if j % 2 else 0)), round(y), round(w), round(176 / n), "none", 7, "#b3a566", 1.6, .5)
        x += w
    s += yol(f"M150 {cy-90}Q196 {cy} 150 {cy+90}", c="#9c8744", k=4, op=.7) + '</g>' + yol(p) + yol(f"M260 {cy-54}Q700 {cy-62} 1300 {cy-62}", c="#fff", k=9, op=.6)
    for a, b in ((56, 600), (616, 1184), (1200, 1744)): s += yol(f"M{a} 598v22H{b}v-22", c="#56616c", k=5)
    return W, H, s
R["P59"] = p59()
if __name__ == "__main__": bas(__file__, R)
