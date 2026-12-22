import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *; from svciz import _id
R = {}
rnd = random.Random
FAS = "M20 -118C-60 -130 -100 -60 -98 5C-96 75 -55 125 10 118C55 112 62 70 42 45C28 28 26 -25 42 -42C66 -66 62 -112 20 -118z"
KES = "M-90 -60C-60 -92 60 -92 90 -60C126 -20 110 50 40 86Q20 98 18 112H-18Q-20 98 -40 86C-110 50 -126 -20 -90 -60z"
KIR, KIRK, MAV, MAVK, SARI, SARIK = "#e2474b", "#8e1c22", "#5b86d6", "#24407f", "#f6d978", "#a8842a"

def kirp(d, ic, tr=""):
    i = _id(); return f'<clipPath id="{i}"><path d="{d}" transform="{tr}"/></clipPath><g clip-path="url(#{i})">{ic}</g>'
def kalin(d, w, renk, c=K, k=3.5, uc="butt", parla=0):
    f = lambda q, r, o=1: f'<path d="{d}" fill="none" stroke="{r}" stroke-width="{q}" stroke-linejoin="round" stroke-linecap="{uc}" opacity="{o}"/>'
    return f(w+2*k, c) + f(w, renk) + (f(w*.22, "#fff", parla) if parla else "")
def don_(s, x, y, b=1, yon=1, a=0): return f'<g transform="translate({x},{y}) rotate({a}) scale({yon*b},{b})">{s}</g>'
def bobrek(x, y, b=1, yon=1):   # yon=1: çukur sağda
    d, u = grad("#c9805f", "#8a4632", "r", "#ad6247")
    return don_(d + yol(FAS, u, "#5a2a1c", 4/b) + yol("M42 45C28 28 26 -25 42 -42Q14 -30 12 0Q14 32 42 45z", "#6b3324", "none", 0, .75) + yol("M-66 -40C-52 -78 -28 -96 0 -98", c="#fff", k=9, op=.4) + yol("M-78 14C-74 50 -56 78 -30 92", c="#5a2a1c", k=3, op=.35), x, y, b, yon)
def sunger(x, y, b=1, yon=1, a=0, renk="#c08a4e", tohum=1):
    t = rnd(tohum); ic = ""
    for _ in range(75):
        q = t.uniform(2.5, 8); X, Y = t.uniform(-98, 58), t.uniform(-120, 120); ic += el(round(X, 1), round(Y, 1), round(q, 1), round(q*t.uniform(.6, .95), 1), "#8a5c2b", "none", 0, .75) + el(round(X+1, 1), round(Y+q*.35, 1), round(q*.6, 1), round(q*.35, 1), "#5f3c17", "none", 0, .6)
    return don_(don_(yol(FAS, "#000", "none", 0, .16), 9, 11) + yol(FAS, renk, "none", 0) + kirp(FAS, ic) + yol(FAS, c="#5f3c17", k=4) + yol("M-80 -30C-70 -76 -40 -104 0 -106", c="#fff", k=7, op=.35), x, y, b, yon, a)
def pipet(d, w=20, renk="#e9f4f9", serit=None, c="#5f8496"):
    s = f'<path d="{d}" fill="none" stroke="#000" stroke-width="{w+4}" opacity=".13" transform="translate(7,9)"/>' + kalin(d, w, renk, c, 3, parla=.8)
    if serit: s += f'<path d="{d}" fill="none" stroke="{serit}" stroke-width="{w*.9}" stroke-dasharray="9 17"/>'
    return s
def ybalon(x, y, r, renk="#ffd23e", a=0):
    d, u = grad("#fff3b0", "#e0a21a", "r", renk)
    return don_(d + el(8, 10, r, r*.96, "#000", "none", 0, .15) + yol(f"M-13 {r+18}L-9 {r*.9}H9L13 {r+18}z", "#e0a21a", K, 3) + yol(f"M0 {-r}C{r*.75} {-r} {r} {-r*.4} {r} {r*.02}C{r} {r*.6} {r*.45} {r*.92} 12 {r+3}H-12C{-r*.45} {r*.92} {-r} {r*.6} {-r} {r*.02}C{-r} {-r*.4} {-r*.75} {-r} 0 {-r}z", u, "#7d5a10", 3.5) + yol(f"M{-r*.62} {-r*.12}Q{-r*.55} {-r*.58} {-r*.12} {-r*.68}", c="#fff", k=9, op=.85), x, y, 1, 1, a)
def damla(x, y, b, renk="#ffd23e", c="#a8842a"): return g(yol(f"M0 {-b}C{b*.25} {-b*.45} {b*.62} {-b*.1} {b*.62} {b*.28}A{b*.62} {b*.62} 0 0 1 {-b*.62} {b*.28}C{-b*.62} {-b*.1} {-b*.25} {-b*.45} 0 {-b}z", renk, c, 3) + yol(f"M{-b*.34} {b*.3}Q{-b*.3} {b*.6} 0 {b*.66}", c="#fff", k=max(2, b*.1), op=.8), x, y)
def kese(x, y, b=1):
    d, u = grad("#fdeeb4", "#eec25c", "r", "#f6da86"); return g(d + yol(KES, u, "#a8842a", 4/b) + yol("M-82 -26Q-74 -56 -40 -62", c="#fff", k=8, op=.7) + yol("M-60 40Q-20 66 40 54M-30 70Q0 82 34 70", c="#c79c3c", k=3, op=.7), x, y, b)

# ---------- P01 (üstten, açık okul masası)
W, H = 1600, 900
s = dik(0, 0, W, H, "#f3f1ec", c="none", k=0) + "".join(yol(f"M0 {y}Q400 {y-14} 800 {y}T1600 {y-6}", c="#e4e0d6", k=4) for y in range(60, 900, 105))
s += pipet("M540 300C600 330 640 420 690 500C710 540 722 556 736 572", 22, "#7ec8a6", c="#2f6b50") + pipet("M1060 300C1000 330 960 420 910 500C890 540 878 556 864 572", 22, "#7ec8a6", c="#2f6b50")
s += pipet("M800 740V880", 30, "#dff0f7") + ybalon(800, 640, 104) + dik(780, 744, 40, 16, "#c0563f", 4, k=2.5)
s += sunger(490, 250, 1.35, 1, 0, tohum=3) + sunger(1110, 250, 1.35, -1, 0, tohum=8)
s += isaret("yildiz", 180, 250, 420, 250, 32) + isaret("ucgen", 1230, 560, 948, 442, 32) + isaret("daire", 430, 690, 735, 650, 30) + isaret("kare", 1120, 830, 806, 830, 30)
R["P01"] = (W, H, s)

# ---------- P03
def org_K():
    s = kalin("M60 -10C62 60 78 130 128 190", 22, SARI, SARIK, 3.5, parla=.5) + kalin("M360 -10C358 60 342 130 292 190", 22, SARI, SARIK, 3.5, parla=.5) + kalin("M210 400V500", 34, "#f3c0b2", "#a3604f", 3.5)
    return s + el(210, 500, 17, 5, "#7b2f36", "#a3604f", 3) + kese(210, 270, 1.4)
def org_L():
    s = kalin("M430 232H215", 32, KIR, KIRK, 3.5, parla=.4) + kalin("M430 296C340 296 290 288 215 282", 38, MAV, MAVK, 3.5, parla=.4)
    return s + kalin("M212 316C262 330 270 400 262 530", 17, SARI, SARIK, 3) + bobrek(182, 262, 1.72)
def org_M():
    s = golge(0, 0, 0) + yol("M150 118C158 160 176 176 178 212V398H242V212C244 176 262 160 270 118z", "#f6c9c0", "#a3604f", 4) + el(210, 118, 60, 15, "#c9706f", "#a3604f", 4) + el(210, 398, 32, 11, "#7b2f36", "#a3604f", 4)
    return s + yol("M192 220V376", c="#fff", k=8, op=.65) + yol("M226 214V380", c="#d98d83", k=4)
def org_N():
    d = "M196 14C150 90 180 160 214 236C250 316 262 400 226 506"
    return kalin(d, 24, SARI, SARIK, 4, parla=.6) + el(196, 14, 12, 5, "#8a6a1c", SARIK, 3) + el(226, 506, 12, 5, "#8a6a1c", SARIK, 3)
R["P03"] = paneller([org_K(), org_L(), org_M(), org_N()], 420, 520, zemin="#fcfbf7")

# ---------- P06
W, H = 1600, 880
s = duvar(W, H, "#f4f7ef")
s += kalin("M1390 -10V890", 104, KIR, KIRK, 4, parla=.25) + kalin("M1390 300C1240 300 900 296 585 366", 62, KIR, KIRK, 4) + dik(1342, 260, 60, 80, KIR, c="none", k=0) + dik(1379, 255, 23, 90, "#e97578", c="none", k=0)
s += kalin("M1180 -10V890", 122, MAV, MAVK, 4, parla=.25) + kalin("M1180 520C1000 520 850 500 585 470", 74, MAV, MAVK, 4) + dik(1123, 476, 72, 90, MAV, c="none", k=0) + dik(1167, 470, 26, 102, "#84a5e0", c="none", k=0)
s += kalin("M585 540C740 570 770 680 760 890", 36, SARI, SARIK, 4, parla=.6)
s += bobrek(520, 430, 3.05)
s += ok(1080, 300, 900, 308, "#ffffff", 13) + ok(870, 502, 1050, 518, "#ffffff", 13)
s += isaret("yildiz", 880, 110, 850, 296, 32) + isaret("ucgen", 960, 740, 900, 520, 32)
R["P06"] = (W, H, s)

# ---------- P08 (mavi masa örtüsü, mandallı)
W, H = 1600, 900
s = dik(0, 0, W, H, "#cfe0ea", c="none", k=0) + "".join(cizgi(x, 0, x, H, "#bfd3df", 14) for x in range(40, W, 110)) + "".join(cizgi(0, y, W, y, "#bfd3df", 14, op=.7) for y in range(40, H, 110))
s += dik(260, 40, 1080, 830, "#000", 14, c="none", k=0, op=.12) + dik(245, 26, 1080, 830, "#ffffff", 14, k=3)
s += pipet("M540 280C640 330 640 430 670 500C684 535 700 552 716 566", 24, "#eaf5fa") + pipet("M1040 280C940 330 940 430 910 500C896 535 880 552 864 566", 24, "#eaf5fa")
s += pipet("M790 710V840", 32, "#eaf5fa") + ybalon(790, 620, 92, "#ffd84f") + sunger(505, 235, 1.28, 1, 8, "#b67a44", 21) + sunger(1075, 235, 1.28, -1, -8, "#b67a44", 14)
def mandal(x, y, a):
    kol = lambda sg, c: yol(f"M-150 {sg*46}L-150 {sg*26}L-20 {sg*3}H70Q76 {sg*3} 76 {sg*9}L72 {sg*18}Q60 {sg*30} 34 {sg*27}Q20 {sg*20} 6 {sg*27}Q-8 {sg*32} -30 {sg*31}z", c, "#6e1712", 4)
    q = g(kol(-1, "#000") + kol(1, "#000"), 6, 9, op=.15) + kol(-1, "#e4574b") + kol(1, "#cf3a2f")
    q += "".join(cizgi(-138+i*14, sg*(42-i*1.6), -138+i*14, sg*(29-i*2.4), "#8f1f18", 3) for i in range(5) for sg in (-1, 1)) + yol("M-20 -34V34M-10 -34V34M0 -32V32", c=K, k=8) + yol("M-20 -34V34M-10 -34V34M0 -32V32", c="#c3ccd2", k=4.5)
    return don_(q, x, y, 1.15, 1, a)
s += yol("M632 404Q650 412 666 402M640 440Q656 434 672 440", c="#5f8496", k=3) + mandal(590, 436, -14)
R["P08"] = (W, H, s)

# ---------- P12
W, H = 1600, 900
y0 = 780; s = masa(W, H, y0, "#dfe4e6", "#f6f1e6") + "".join(cizgi(x, 0, x, y0-2, "#ece4d3", 3) for x in range(130, W, 160)) + "".join(cizgi(0, y, W, y, "#ece4d3", 3) for y in range(110, y0, 160)) + cizgi(0, y0, W, y0, K, 3)
fx, ut = 640, 520       # huninin ucu
ERL = erlen(fx, y0, 300, 330, .38, "#cfe9f5", bogaz=84)
s += statif(1150, y0, 640, 210, 562, -1) + ERL
ka = f"M{fx-128} {ut-262}L{fx} {ut-104}L{fx+128} {ut-262}z"
s += huni(fx, ut, 290, 250) + yol(f"M{fx-138} {ut-272}L{fx} {ut-100}L{fx+138} {ut-272}z", "#ffffff", "#9aa6b0", 3)
t = rnd(4); kum = f"M{fx-86} {ut-206}Q{fx-20} {ut-226} {fx+88} {ut-208}L{fx} {ut-104}z"
ic = yol(kum, "#d9b679", "none", 0) + "".join(el(t.randint(fx-90, fx+90), t.randint(ut-226, ut-100), 2.4, renk=t.choice(["#a87f42", "#f0d9a8", "#8f6a34"]), c="none", k=0) for _ in range(260))
s += yol(f"M{fx-116} {ut-244}H{fx+116}L{fx+86} {ut-206}H{fx-86}z", "#e2d3b4", "none", 0, .9) + kirp(ka, ic) + yol(kum, c="#8f6a34", k=2.5)
B = ["#d8404a", "#2f8fd0", "#3fa65a", "#e88a1c", "#8a55b8"]
for i, (dx, dy) in enumerate(((-62, -204), (-34, -214), (-6, -206), (24, -216), (54, -204), (-40, -182), (-12, -178), (18, -184), (44, -178), (-18, -152), (14, -150), (0, -126))): s += el(fx+dx, ut+dy, 13, renk=B[i % 5], k=2.5) + el(fx+dx-4, ut+dy-4, 3.5, renk="#fff", c="none", k=0, op=.8)
s += el(fx, ut-272, 138, 12, "none", "#9aa6b0", 3) + yol(f"M{fx-145} {ut-250}L{fx-9} {ut-112}M{fx+145} {ut-250}L{fx+9} {ut-112}", c=K, k=3.5) + el(fx, ut-250, 145, 9, "none", K, 3)
s += damla(fx-4, ut+28, 13, "#9fd3ea", "#4f8296") + damla(fx-4, ut+84, 13, "#9fd3ea", "#4f8296")
# devrik beher: dudak huninin üstünde
bx, by, aa, bw, bh = 915, 206, -65, 170, 215
ca, sa = math.cos(math.radians(aa)), math.sin(math.radians(aa)); lip = (bx+ca*(-bw/2)-sa*(-bh), by+sa*(-bw/2)+ca*(-bh))
gv = f"M{-bw/2} {-bh}V-16Q{-bw/2} 0 {-bw/2+16} 0H{bw/2-16}Q{bw/2} 0 {bw/2} -16V{-bh}z"; tr = f"translate({bx},{by}) rotate({aa})"
s += f'<g transform="{tr}"><path d="{gv}" {CAM}/></g>'
ic = dik(500, lip[1]+3, 600, 300, "#d9c69c", c="none", k=0, op=.92) + cizgi(500, lip[1]+3, 1100, lip[1]+3, "#fff", 4) + "".join(el(t.randint(700, 960), t.randint(int(lip[1])+8, 298), 2.4, renk="#a87f42", c="none", k=0) for _ in range(120)) + "".join(el(x, y+48, 13, renk=B[i % 5], k=2.5) for i, (x, y) in enumerate(((770, 172), (812, 186), (852, 200), (886, 212), (840, 170), (882, 180))))
s += kirp(gv, ic, tr) + f'<g transform="{tr}">' + yol(f"M{-bw/2-10} {-bh-8}Q{-bw/2} {-bh-4} {-bw/2} {-bh+10}V-16Q{-bw/2} 0 {-bw/2+16} 0H{bw/2-16}Q{bw/2} 0 {bw/2} -16V{-bh+8}Q{bw/2} {-bh-4} {bw/2+6} {-bh-8}", c=K, k=4) + el(0, -bh-6, bw/2+7, 10, "none", K, 3) + cizgi(bw/2-18, -bh+30, bw/2-18, -30, "#fff", 7, op=.6) + '</g>'
lx, ly = lip
s += yol(f"M{lx-6:.0f} {ly-4:.0f}C{lx-34:.0f} {ly+2:.0f} {lx-44:.0f} {ly+34:.0f} {lx-44:.0f} {ut-262}H{lx-20:.0f}C{lx-20:.0f} {ly+44:.0f} {lx-14:.0f} {ly+22:.0f} {lx+6:.0f} {ly+10:.0f}z", "#d9c69c", "#a08552", 2.5) + el(lx-31, ly+52, 9, renk=B[1], k=2)
s += dik(930, 194, 30, 50, "#6b7782", 6)
# tuzluk + kaşık
s += golge(280, y0+4, 80) + yol(f"M222 {y0}L238 {y0-150}H322L338 {y0}z", "#eef5f9", K, 4) + yol(f"M230 {y0-6}L240 {y0-92}Q280 {y0-104} 320 {y0-92}L330 {y0-6}z", "#ffffff", "#c3ced6", 2.5) + yol(f"M236 {y0-150}Q238 {y0-206} 280 {y0-208}Q322 {y0-206} 324 {y0-150}z", "#aab4bc", K, 4) + "".join(el(x, y0-y, 4, renk=K, c="none", k=0) for x, y in ((262, 180), (280, 188), (298, 180), (271, 168), (289, 168)))
s += golge(1330, y0+62, 150, .13) + yol(f"M1210 {y0+42}C1230 {y0+24} 1290 {y0+26} 1312 {y0+42}L1500 {y0+38}Q1512 {y0+46} 1500 {y0+54}L1312 {y0+52}C1290 {y0+70} 1226 {y0+68} 1210 {y0+42}z", "#c6cfd6", K, 3.5) + el(1258, y0+46, 32, 12, "#eef2f5", "#8b98a4", 2.5)
R["P12"] = (W, H, s)

# ---------- P21 (kuş bakışı)
W, H = 1700, 920
s = dik(0, 0, W, H, "#b9d59a", c="none", k=0)
t = rnd(6); s += "".join(el(t.randint(0, W), t.randint(0, 640), t.randint(30, 80), t.randint(16, 40), "#a9c988", "none", 0, .6) for _ in range(40))
s += yol("M-20 760C250 690 480 790 780 760S1300 690 1720 770V940H-20z", "#74bfe6", "#4d8fb5", 5) + "".join(yol(f"M{x} {y}q40 -14 80 0t80 0", c="#d5eefa", k=5) for x, y in ((80, 830), (420, 860), (760, 830), (1010, 880), (1420, 850), (250, 890), (1240, 810)))
s += dik(410, 110, 1130, 470, "#d9dcd8", 16, c="#8b98a4", k=4)
def ev(x, y, w, h, c): return dik(x+8, y+10, w, h, "#000", 3, c="none", k=0, op=.18) + dik(x, y, w, h, c, 3) + cizgi(x, y+h/2, x+w, y+h/2, K, 3) + dik(x, y, w, h/2, "#fff", 3, c="none", k=0, op=.2)
for x, y, w, h, c in ((30, 40, 120, 84, "#c96f4a"), (190, 50, 100, 90, "#b8584a"), (40, 170, 96, 96, "#d08a55"), (176, 186, 130, 80, "#a9604a"), (30, 460, 118, 84, "#c0563f"), (190, 470, 110, 90, "#d08a55"), (40, 590, 110, 80, "#b8584a")): s += ev(x, y, w, h, c)
s += dik(0, 296, 330, 34, "#a9b0b5", c="none", k=0) + "".join(cizgi(x, 313, x+26, 313, "#fff", 4) for x in range(10, 320, 52))
s += "".join(el(x, y, r, renk="#5b9a4b", c="#35683a", k=3) + el(x-r*.25, y-r*.25, r*.4, renk="#fff", c="none", k=0, op=.2) for x, y, r in ((340, 60, 26), (330, 660, 26), (1620, 90, 34), (1640, 200, 26), (1600, 620, 32), (900, 50, 26), (980, 60, 20), (560, 650, 24)))
def boru(d, w, c, ck): return f'<path d="{d}" fill="none" stroke="#000" stroke-width="{w}" opacity=".15" transform="translate(6,9)"/>' + kalin(d, w, c, ck, 4, parla=.35)
s += boru("M-10 385H520", 50, "#6b5138", "#33261a") + "".join(dik(x, 353, 16, 64, "#8b98a4", 4) for x in (150, 330))
s += boru("M560 330V175H690", 24, "#3c3029", "#1e1712")
s += boru("M690 385H780M930 385H1010M1170 385H1270", 34, "#8b98a4", "#3d4852")
def tank(x, y, r, c, kol=True): return el(x+8, y+10, r+16, renk="#000", c="none", k=0, op=.16) + el(x, y, r+16, renk="#c3c9cc", k=4) + el(x, y, r, renk=c, c="#5b6670", k=3) + (g(dik(-r, -7, 2*r, 14, "#eef1f3", 3, k=2.5) + el(0, 0, 16, renk="#8b98a4"), x, y, 1, 28) if kol else "")
s += tank(600, 385, 105, "#7a5f42") + "".join(el(600+x, 385+y, q, renk="#4b3826", c="none", k=0, op=.7) for x, y, q in ((-60, 40, 9), (-20, 62, 12), (40, 52, 8), (62, -18, 10), (-46, -52, 8), (12, -64, 11)))
s += dik(788, 298, 170, 190, "#000", 8, c="none", k=0, op=.16) + dik(778, 285, 170, 200, "#c3c9cc", 8, k=4) + dik(794, 301, 138, 168, "#b8a878", 4, c="#5b6670") + "".join(dik(794+(0 if i % 2 else 30), 322+i*34, 108, 9, "#eef1f3", 2, k=2) for i in range(4))
s += dik(1020, 298, 170, 190, "#000", 8, c="none", k=0, op=.16) + dik(1010, 285, 170, 200, "#c3c9cc", 8, k=4) + dik(1026, 301, 138, 168, "#a9d0cf", 4, c="#5b6670") + "".join(el(t.randint(1034, 1156), t.randint(309, 461), 3, renk="#d9b679", c="none", k=0) for _ in range(90)) + "".join(cizgi(1026, 343+i*42, 1164, 343+i*42, "#5b6670", 3) for i in range(3))
s += boru("M1360 440V760", 44, "#8fd6f5", "#1f6d94") + tank(1360, 385, 92, "#8fd6f5", False) + yol("M1310 360q24 -12 48 0t48 0M1318 404q22 -12 44 0t44 0", c="#fff", k=5)
s += el(1360, 772, 24, 9, "#2f6f90", "#1f4d66", 4) + yol("M1330 800q30 22 60 0M1310 826q50 34 100 0", c="#fff", k=6)
s += dik(700, 138, 190, 100, "#000", 8, c="none", k=0, op=.2) + dik(690, 125, 190, 100, "#e0a030", 8, k=4) + dik(700, 135, 170, 80, "#f0b648", 5, k=3) + cizgi(785, 135, 785, 215, K, 3) + dik(764, 166, 42, 18, "#5b6670", 5) + dik(682, 155, 20, 40, "#8b98a4", 4) + "".join(yol(f"M{700+i*24} 225l12 -10", c=K, k=4) for i in range(8))
s += isaret("daire", 366, 560, 366, 385, 30) + isaret("yildiz", 1560, 690, 1362, 640, 32) + isaret("ucgen", 1060, 60, 850, 150, 32)
R["P21"] = (W, H, s)

# ---------- P22
def kese_kesit(dolu):
    s = dik(0, 0, 800, 780, "#f6f3f8", c="none", k=0); DV, DK, IC = "#e08f86", "#8f3f3c", "#fbe3da"
    if dolu:
        dis = "M400 120C590 110 690 230 680 370C672 520 560 600 436 634Q424 640 424 660H376Q376 640 364 634C240 600 128 520 120 370C110 230 210 110 400 120z"
        ice = "M400 138C578 128 672 238 662 368C654 504 548 584 426 616Q408 622 406 660H394Q392 622 374 616C252 584 146 504 138 368C128 238 222 128 400 138z"
        ur = [("M70 -10C76 100 96 180 150 262", "M150 262l14 12"), ("M730 -10C724 100 704 180 650 262", "")]; s0 = 180
    else:
        dis = "M400 372C492 366 548 410 546 478C544 548 490 600 442 622Q430 630 428 660H372Q370 630 358 622C310 600 256 548 254 478C252 410 308 366 400 372z"
        ice = "M330 440Q344 418 362 436Q376 414 398 432Q418 412 436 434Q456 418 470 440Q494 446 484 470Q502 488 480 502Q482 526 458 526Q452 550 432 548Q424 566 412 578Q406 588 406 660H394Q394 588 388 578Q376 566 368 548Q348 550 342 526Q318 526 320 502Q298 488 316 470Q306 446 330 440z"
        ur = [("M70 -10C80 160 150 330 282 436", ""), ("M730 -10C720 160 650 330 518 436", "")]; s0 = 520
    for d, _ in ur: s += kalin(d, 26, "#f6d58a", SARIK, 4, parla=.5)
    s += kalin("M400 640V800", 46, "#e9a79e", DK, 4)
    s += yol(dis, DV, DK, 5)
    if not dolu: s += yol("M290 440C276 470 280 520 312 552M272 450C262 490 272 530 300 566M510 440C524 470 520 520 488 552M528 450C538 490 528 530 500 566M330 398Q400 382 470 398M320 412Q400 396 480 412", c="#b8625b", k=4)
    s += yol(ice, IC, DK, 3.5)
    L = dik(0, s0 if dolu else 520, 800, 300, "#f5c93a", c="none", k=0)
    if dolu: L = dik(0, 0, 800, 780, "#f5c93a", c="none", k=0) + yol("M190 330Q196 220 300 180", c="#fff", k=14, op=.55)
    else: L += cizgi(0, 520, 800, 520, "#c99a1a", 4)
    s += kirp(ice, L + dik(380, 628, 40, 40, "#f3b9ae", c="none", k=0)) + yol(ice, c=DK, k=3.5)
    # kapalı büzücü + üretra kanalı
    s += dik(394, 640, 12, 150, "#fbe3da", c="none", k=0) + cizgi(394, 640, 394, 790, DK, 3) + cizgi(406, 640, 406, 790, DK, 3)
    for sg in (-1, 1): s += el(400+sg*22, 652, 17, 24, "#c9605a", DK, 4)
    if dolu: s += yol("M150 262q16 10 22 26", c="#7a5a10", k=6) + yol("M650 262q-16 10 -22 26", c="#7a5a10", k=6)
    else: s += yol("M282 436L322 470M518 436L478 470", c="#7a5a10", k=6)
    return s
R["P22"] = paneller([kese_kesit(False), kese_kesit(True)], 800, 780)

# ---------- P25
W, H = 1700, 880
s = duvar(W, H, "#f1f6f8"); LUM, DM = "#f9c9c6", "#c0343a"
s += kalin("M1390 560C1466 600 1480 720 1470 890", 30, SARI, SARIK, 4, parla=.6)
s += kalin("M230 250C340 250 380 330 560 350", 92, LUM, DM, 8) + kalin("M820 400C980 440 1090 380 1330 420", 92, LUM, DM, 8)
# dokular
t = rnd(3)
for x, y, r in ((90, 110, 74), (215, 130, 66), (70, 250, 70), (190, 262, 78), (90, 390, 72), (222, 398, 66)): s += yol(f"M{x-r} {y}C{x-r} {y-r*.7} {x-r*.5} {y-r} {x} {y-r*.95}S{x+r} {y-r*.6} {x+r*.98} {y+6}S{x+r*.5} {y+r} {x} {y+r*.96}S{x-r} {y+r*.6} {x-r} {y}z", "#f7dcb9", "#b98a52", 4) + el(x+8, y+6, 20, renk="#c79ab8", c="#7a5480", k=3)
d, u = grad("#b8634a", "#7a3426", "r", "#9a4a36")
s += d + yol("M430 330C420 200 520 110 680 108C860 104 1010 150 1050 220C1070 262 1010 300 940 340C860 390 840 470 760 560C700 630 600 690 520 660C440 620 436 460 430 330z", u, "#4a1c12", 5) + yol("M800 114C790 210 800 290 850 398", c="#4a1c12", k=5, op=.7) + yol("M480 300C480 220 540 160 640 146", c="#fff", k=13, op=.35)
s += bobrek(1370, 420, 1.75, -1)
uc = lambda x, y, a: g(cokgen([(0, -17), (16, 12), (-16, 12)], "#5b2a78", "#2f1242", 3), x, y, 1, a)
yv = lambda x, y: el(x, y, 13, renk="#ffd23e", c="#8f6a12", k=3) + el(x-4, y-4, 4, renk="#fff", c="none", k=0, op=.8)
for x, y, a in ((58, 80, 10), (240, 92, 40), (50, 290, -20), (150, 300, 15), (118, 434, 30), (262, 420, -10)): s += uc(x, y, a)
for x, y, a in ((292, 240, 10), (322, 274, 50), (352, 258, -20), (376, 300, 30), (398, 278, 80), (278, 268, 60)): s += uc(x, y, a)
for x, y in ((908, 438), (940, 408), (980, 436), (1014, 400), (1052, 424), (1090, 392), (1124, 420), (1160, 388), (1192, 418), (1226, 392)): s += yv(x, y)
s += ok(296, 166, 404, 226, "#26313c", 14) + ok(990, 505, 1140, 485, "#26313c", 14)
R["P25"] = (W, H, s)

# ---------- P28 (poster)
W, H = 1600, 980
AKC = "M22 -150C44 -178 80 -160 104 -110C138 -48 160 40 166 112C168 148 140 150 110 130C80 112 46 110 22 132C4 144 -6 122 0 82C5 44 12 4 6 -40C2 -92 4 -130 22 -150z"
s = dik(0, 0, W, H, "#d8e4d6", c="none", k=0) + dik(0, 900, W, 80, "#9db59a", c="none", k=0) + cizgi(0, 900, W, 900, K, 3)
s += dik(112, 44, 1400, 860, "#000", 6, c="none", k=0, op=.2) + dik(100, 30, 1400, 860, "#fffdf6", 6, k=4)
cel = [(130, 60, "#e4f1f8"), (810, 60, "#fdeadd"), (130, 470, "#fdf5d6"), (810, 470, "#e9f3e2")]
for x, y, c in cel: s += dik(x, y, 660, 390, c, 12, c="#b9c2c9", k=3)
# akciğer
d, u = grad("#fbd3cd", "#e99a96", "x"); q = d + yol(AKC, u, "#b9605f", 4) + yol("M10 -10C50 -5 100 10 146 40", c="#b9605f", k=3)
s += kalin("M400 170V262", 30, "#dceaf0", "#6f93a5", 4) + "".join(cizgi(386, 184+i*15, 414, 184+i*15, "#6f93a5", 4) for i in range(5)) + don_(q, 424, 316, .82) + don_(q, 376, 316, .82, -1) + yol("M400 256L362 296M400 256L438 296", c="#6f93a5", k=28) + yol("M400 250V256L362 296M400 256L438 296", c="#dceaf0", k=20)
s += bulut(410, 128, .72, "#c3ccd2", "#7f8d97") + bulut(520, 118, .4, "#d3dade", "#7f8d97")
# deri
s += yol("M930 240L1010 160H1410L1330 240z", "#f7d3b4", K, 4) + yol("M1330 240L1410 160V330L1330 415z", "#d99a78", K, 4) + dik(930, 240, 400, 175, "#f0b795", k=4)
s += yol("M930 280Q960 262 990 280T1050 280T1110 280T1170 280T1230 280T1290 280T1330 278V415H930z", "#e58f86", K, 3) + yol("M930 360Q990 346 1050 360T1170 360T1330 358V415H930z", "#f7dc8e", K, 3) + "".join(yol(f"M{x} 206C{x-4} 260 {x-10} 300 {x-6} 330q14 12 20 -2C{x+12} 296 {x+4} 250 {x} 206", "none", "#6b4430", 3) + yol(f"M{x} 206Q{x+4} 160 {x+26} 128", c="#4a2f20", k=5) for x in (1010, 1150, 1290))
s += "".join(yol(f"M{x} 240V320q-16 6 -8 16t14 8t-10 10", c="#4f8296", k=4) for x in (1080, 1225)) + "".join(damla(x, y, b, "#8fd0ef", "#2f6f90") for x, y, b in ((1080, 198, 24), (1225, 192, 26), (1340, 190, 19), (965, 214, 18), (1180, 222, 15), (1385, 172, 15), (1110, 168, 14)))
# böbrek
s += kalin("M392 640C440 660 440 710 444 760", 13, SARI, SARIK, 3) + kalin("M528 640C480 660 480 710 476 760", 13, SARI, SARIK, 3) + bobrek(350, 625, 1.12) + bobrek(570, 625, 1.12, -1) + damla(460, 800, 40)
# kalın bağırsak
D = "M1010 800V690C1002 600 1010 570 1050 556C1110 540 1180 590 1240 548C1290 536 1306 580 1298 640C1296 700 1310 740 1262 760Q1222 770 1222 822"
s += kalin(D, 62, "#f2a9a4", "#a84c4c", 5, "round") + f'<path d="{D}" fill="none" stroke="#a84c4c" stroke-width="58" stroke-dasharray="4 36" opacity=".55"/>' + f'<path d="{D}" fill="none" stroke="#fff" stroke-width="10" stroke-dasharray="20 20" stroke-dashoffset="-12" stroke-linecap="round" opacity=".5" transform="translate(-10,-10)"/>'
s += yol("M1258 838C1254 822 1280 814 1300 818C1310 802 1342 804 1346 820C1366 822 1366 842 1350 844H1270Q1258 844 1258 838z", "#7d5230", "#3e2613", 4) + yol("M1286 826q14 -6 28 0", c="#b98a5e", k=4)
for x, y in ((130, 48), (1470, 48)): s += el(x+3, y+4, 14, renk="#000", c="none", k=0, op=.2) + el(x, y, 13, renk="#d63a2f") + el(x-4, y-4, 4, renk="#fff", c="none", k=0, op=.8)
R["P28"] = (W, H, s)

# ---------- P31
W, H = 1700, 920
s = gok(W, H, 600) + gunes(1220, 80, 38)
s += yol("M-20 620L-20 170C60 110 150 120 230 190C330 280 420 470 560 640z", "#9aa58c", "#5d6b52", 4) + yol("M1720 620V190C1640 120 1560 130 1480 200C1380 300 1290 480 1150 640z", "#8f9c86", "#5d6b52", 4)
s += yol("M-20 640C300 600 520 560 660 500C740 470 960 470 1040 500C1180 560 1400 610 1720 640V940H-20z", "#8cbf6a", "#4f7a3a", 4) + yol("M-20 760C400 700 1200 720 1720 780V940H-20z", "#a9d184", "none", 0)
s += bulut(470, 90, .9) + bulut(1000, 130, .6)
def kaynak(x, y): return "".join(cokgen([(round(x+a+r*c), round(y+b+r*.75*e)) for c, e in ((-1, .2), (-.6, -.8), (.3, -1), (1, -.2), (.7, .8), (-.5, .9))], "#8b98a4", "#4a5560", 3) for a, b, r in ((-46, 8, 40), (44, 6, 38), (0, -26, 42))) + el(x, y+16, 40, 15, "#74bfe6", "#3f7ea3", 3) + yol(f"M{x-20} {y+14}q10 -6 20 0t20 0", c="#fff", k=4)
P1, P2 = "M190 236C260 250 330 262 420 268L700 270", "M1500 246C1430 258 1370 262 1280 268L1000 270"
for x, y, z in ((330, 262, 600), (520, 270, 580), (1370, 262, 610), (1180, 270, 580)): s += dik(x-7, y, 14, z-y, "#a9b3bb", 2)
for d in (P1, P2): s += kalin(d, 24, "#6fa3c4", "#23475e", 4, parla=.5)
s += kaynak(180, 222) + kaynak(1510, 232)
for x1, x2 in ((716, 660), (984, 1040)): s += cizgi(x1, 420, x2, 640, K, 22) + cizgi(x1, 420, x2, 640, "#a9b3bb", 14)
s += kalin("M850 400V730H1290", 24, "#6fa3c4", "#23475e", 4, parla=.5)
s += cizgi(690, 530, 1010, 530, K, 13) + cizgi(690, 530, 1010, 530, "#a9b3bb", 7) + cizgi(706, 460, 1020, 600, "#7b8791", 5) + cizgi(994, 460, 680, 600, "#7b8791", 5)
s += dik(690, 215, 320, 210, "#c96f4a", 10, k=5) + yol("M672 216Q850 90 1028 216z", "#b0522f", K, 5)
s += yol("M720 240Q850 226 980 240V400H720z", "#e7f3f9", K, 4) + yol("M722 290Q786 280 850 290T978 290V398H722z", "#74bfe6", "#3f7ea3", 3) + yol("M750 336q24 -10 48 0t48 0M860 364q24 -10 48 0t48 0", c="#d5eefa", k=5)
s += yol("M716 262q30 0 32 30M984 262q-30 0 -32 30", c="#4f9fcc", k=9, op=.9) + dik(686, 252, 34, 36, "#4a5560", 5) + dik(980, 252, 34, 36, "#4a5560", 5) + dik(832, 398, 36, 30, "#4a5560", 5) + cizgi(690, 412, 832, 412, K, 3, op=.4)
# çeşme
s += golge(1410, 886, 210) + dik(1290, 610, 230, 270, "#cfc6b4", 6, k=5) + yol("M1276 612Q1405 530 1534 612z", "#b8ab93", K, 5) + "".join(cizgi(1292, y, 1518, y, "#9a8f7a", 3) for y in (668, 722, 776, 830)) + "".join(cizgi(x, y, x, y+54, "#9a8f7a", 3) for y, xs in ((614, (1360, 1450)), (668, (1320, 1400, 1480)), (722, (1360, 1450)), (776, (1320, 1480))) for x in xs)
s += yol("M1300 838H1510V890H1300z", "#b8ab93", K, 5) + dik(1318, 826, 176, 18, "#8f8570", 5, k=4)
s += dik(1396, 686, 20, 34, "#8b98a4", 4) + yol("M1386 716H1436Q1456 716 1456 740V768H1432V748Q1432 742 1424 742H1386z", "#d9b24a", K, 4) + dik(1398, 676, 60, 14, "#d63a2f", 6) + dik(1424, 688, 10, 28, "#8b98a4", 3)
s += agac(330, 800, 220) + agac(560, 770, 150, "#4f8f45") + agac(1620, 800, 190)
for x, c in ((90, "#c96f4a"),): s += dik(x, 700, 130, 110, "#f3e6cf", k=4) + cokgen([(x-18, 704), (x+65, 634), (x+148, 704)], c) + dik(x+46, 750, 38, 60, "#8a6242", k=3) + dik(x+96, 724, 24, 24, "#8fcdf0", k=3)
R["P31"] = (W, H, s)

# ---------- P33
def gosteri(tur):
    y0 = 640; s = masa(800, 760, y0, "#e4ded2", "#eaf2f6"); x = 400
    s += statif(690, y0, 610, 260, 556, -1) 
    if tur == 1:
        d, u = grad("#fff6bf", "#e8b02a", "r", "#ffdc5c"); r = 196; cy = y0-r+6
        s += golge(x, y0+6, 170) + d + yol(f"M{x-34} 196C{x-36} 236 {x-60} 246 {x-104} 272C{x-190} 326 {x-212} 420 {x-196} 500C{x-176} 600 {x-90} {y0} {x} {y0}S{x+176} 600 {x+196} 500C{x+212} 420 {x+190} 326 {x+104} 272C{x+60} 246 {x+36} 236 {x+34} 196z", u, "#8f6a12", 5, .96)
        s += yol(f"M{x-178} 372C{x-216} 480 {x-150} {y0-12} {x} {y0-12}S{x+216} 480 {x+178} 372Q{x+90} 392 {x} 372T{x-178} 372z", "#7cc4e8", "none", 0, .55) + yol(f"M{x-178} 372Q{x-90} 352 {x} 372T{x+178} 372", c="#ffffff", k=5, op=.9)
        s += yol(f"M{x-160} 440Q{x-164} 350 {x-96} 304", c="#fff", k=15, op=.8) + huni(x, 300, 210, 200) + dik(x-40, 190, 80, 18, "#e8b02a", 8, c="#8f6a12", k=4)
    else:
        s += yol(f"M150 {y0+20}C120 {y0+56} 240 {y0+84} 400 {y0+82}S690 {y0+62} 660 {y0+26}C640 {y0+2} 540 {y0+8} 400 {y0+4}S170 {y0} 150 {y0+20}z", "#8fd0ef", "#3f7ea3", 4, .95) + yol(f"M220 {y0+34}Q300 {y0+52} 380 {y0+48}M480 {y0+54}Q560 {y0+52} 600 {y0+36}", c="#fff", k=6, op=.9)
        s += yol(f"M330 {y0-64}H470C476 {y0-16} 500 {y0+16} 560 {y0+34}Q500 {y0+50} 450 {y0+42}T350 {y0+44}Q290 {y0+50} 240 {y0+34}C300 {y0+16} 324 {y0-16} 330 {y0-64}z", "#a6dbf3", "#3f7ea3", 3.5) + yol(f"M350 {y0+2}Q340 {y0+20} 310 {y0+30}M398 {y0-20}V{y0+30}M448 {y0+2}Q458 {y0+20} 488 {y0+30}", c="#fff", k=6, op=.9)
        s += yol(f"M282 212L300 200L318 214L338 200L358 213L380 201L402 214L424 201L446 213L468 200L488 214L506 202L520 212L526 {y0-34}L508 {y0-6}L486 {y0-30}L470 {y0+8}L444 {y0-44}L420 {y0-14}L398 {y0-52}L372 {y0-8}L352 {y0-40}L330 {y0+8}L312 {y0-26}L292 {y0-2}L274 {y0-36}z", "#c4935c", "#5e3f1e", 5)
        s += yol(f"M330 214L322 {y0-60}M476 214L484 {y0-70}M300 330Q360 344 410 326M390 430L470 414M310 480L380 500", c="#94683a", k=4) + yol(f"M278 {y0-150}Q340 {y0-176} 400 {y0-152}T522 {y0-156}L526 {y0-36}L508 {y0-8}L486 {y0-32}L470 {y0+6}L444 {y0-46}L420 {y0-16}L398 {y0-54}L372 {y0-10}L352 {y0-42}L330 {y0+6}L312 {y0-28}L292 {y0-4}L275 {y0-38}z", "#7a5128", "none", 0, .35)
        s += "".join(damla(*q, "#8fd0ef", "#3f7ea3") for q in ((250, y0-6, 13), (548, y0-10, 15), (590, y0+4, 11), (212, y0+6, 10))) + huni(x, 300, 210, 200)
    return s + dik(x-32, 176, 64, 0.1, "none", c="none", k=0)
R["P33"] = paneller([gosteri(1), gosteri(2)], 800, 760)

# ---------- P34
def grup(n):
    s = dik(0, 0, 560, 760, "#f4f5f3", c="none", k=0) + "".join(yol(f"M0 {y}Q140 {y-9} 280 {y}T560 {y-4}", c="#e6e7e2", k=4) for y in range(50, 760, 95))
    col = ("#f2a0a8", "#a34a55"); cc = col[0]; sg = "M168 190C230 240 216 340 244 440"; s2 = "M392 190C330 240 344 340 316 440"
    if n == 1: s += pipet(sg, 19, cc, c=col[1]) + pipet(s2, 19, cc, c=col[1]) + pipet("M280 610V740", 27, "#dff0f7") + ybalon(280, 508, 84) + dik(262, 598, 36, 14, "#c0563f", 4, k=2.5)
    if n == 2: s += pipet("M280 520V740", 34, "#dff0f7") + pipet("M168 190C220 260 262 380 270 540", 19, cc, c=col[1]) + pipet("M392 190C340 260 298 380 290 540", 19, cc, c=col[1]) + dik(256, 516, 48, 30, "#c0563f", 5, k=3)
    if n == 3: s += pipet(sg, 19, cc, c=col[1]) + pipet("M280 610V740", 27, "#dff0f7") + ybalon(280, 508, 84) + dik(262, 598, 36, 14, "#c0563f", 4, k=2.5)
    s += sunger(138, 164, .98, 1, 0, "#b9854a", 5+n)
    if n < 3: s += sunger(422, 164, .98, -1, 0, "#b9854a", 9+n)
    return s
R["P34"] = paneller([grup(1), grup(2), grup(3)], 560, 760)

# ---------- P37 / P47
def sistem(sol=True, b2=1.12, kes=False):
    """Ortası x=0; y: 0-860."""
    s = ""; X = 285; Y = 235; ha = 34*1.12
    yon = ([-1] if sol else []) + [1]
    for sg in yon:   # atardamar (arkada)
        xh = sg*(X-(34*b2 if sg > 0 else ha)); s += kalin(f"M26 190C{sg*60} 192 {sg*130} 200 {xh} 214", 21, KIR, KIRK, 3.5)
    if kes: s += kalin("M26 190C-20 192 -60 196 -112 200", 21, KIR, KIRK, 3.5)
    s += kalin("M30 -10V500", 42, KIR, KIRK, 4, parla=.35) + el(30, 500, 21, 7, "#8f2026", KIRK, 4) + dik(12, 181, 26, 19, KIR, c="none", k=0)
    s += kalin("M-34 -10V500", 48, MAV, MAVK, 4, parla=.35) + el(-34, 500, 24, 8, "#2b4788", MAVK, 4)
    for sg in yon:
        xh = sg*(X-(34*b2 if sg > 0 else ha)); s += kalin(f"M-34 262C{sg*50} 264 {sg*130} 262 {xh} 250", 26, MAV, MAVK, 3.5)
    if kes: s += kalin("M-34 262C-60 264 -80 262 -118 260", 26, MAV, MAVK, 3.5) + "".join(dik(-132, y-22, 13, 44, "#aab4bc", 4, k=3) + cizgi(-140, y, -112, y, K, 3) for y in (200, 260))
    s += dik(-54, 251, 40, 23, MAV, c="none", k=0)
    for sg in yon:
        xh = sg*(X-(34*b2 if sg > 0 else ha)); s += kalin(f"M{xh} 275C{sg*196} 300 {sg*190} 400 {sg*170} 480C{sg*150} 560 {sg*120} 610 {sg*78} 654", 16, SARI, SARIK, 3.5, parla=.5)
        s += bobrek(sg*X, Y, b2 if sg > 0 else 1.12, -sg)
    return s + kalin("M0 780V872", 25, "#f3c0b2", "#a3604f", 3.5) + el(0, 872, 13, 4.5, "#7b2f36", "#a3604f", 3) + kese(0, 696, 1.06)
W, H = 1600, 900
s = duvar(W, H, "#f7f5ee") + g(sistem(), 800, 6)
s += isaret("yildiz", 260, 170, 450, 220, 32) + isaret("ucgen", 340, 520, 630, 486, 32) + isaret("daire", 1190, 640, 868, 690, 30) + isaret("kare", 1120, 840, 806, 846, 30)
R["P37"] = (W, H, s)
R["P47"] = paneller([g(sistem(), 400, 6), g(sistem(False, 1.5, True), 345, 6)], 800, 900, zemin="#f0f5fa")

# ---------- P39
W, H = 1600, 920
s = dik(0, 0, W, H, "#a9784d", c="none", k=0) + "".join(cizgi(0, y, W, y, "#875b36", 4) for y in (150, 330, 510, 690, 860)) + "".join(yol(f"M{x} {y}q130 12 260 0t240 -4", c="#94653d", k=3) for x, y in ((20, 80), (60, 420), (1180, 60), (1300, 250), (10, 600), (1250, 620), (1330, 780), (40, 780)))
s += dik(192, 42, 1240, 850, "#000", 6, c="none", k=0, op=.25) + dik(178, 28, 1240, 850, "#e0bf92", 6, c="#7d5a36", k=4) + "".join(cizgi(x, 32, x, 874, "#d1ad7c", 5) for x in range(206, 1410, 28))
s += dik(560, 40, 0.1, 0.1, "none", c="none", k=0)
def yun(d, c, ck): return kalin(d, 9, c, ck, 2) + f'<path d="{d}" fill="none" stroke="#fff" stroke-width="7" stroke-dasharray="3 9" opacity=".45"/>'
for sg in (-1, 1):
    X = lambda v: 798+sg*v
    s += yun(f"M{X(250)} 215C{X(190)} 180 {X(150)} 260 {X(90)} 200S{X(40)} 130 {X(24)} 90", KIR, KIRK) + yun(f"M{X(250)} 262C{X(190)} 300 {X(150)} 240 {X(100)} 290S{X(50)} 300 {X(30)} 372", MAV, MAVK)
    s += pipet(f"M{X(258)} 300C{X(190)} 360 {X(190)} 460 {X(130)} 580", 24, "#f3fafd")
def koli(x, y, yon):
    t = rnd(7 if yon > 0 else 9); q = don_(yol(FAS, "#000", "none", 0, .2), 8, 10) + yol(FAS, "#a5794e", "#4f3218", 3.5) + kirp(FAS, "".join(cizgi(a, b, a+t.randint(4, 12), b+t.randint(-3, 3), t.choice(["#c69a6c", "#805731"]), 2) for a, b in ((t.randint(-98, 50), t.randint(-118, 118)) for _ in range(170))))
    for a, b in ((-40, -62), (-46, 6), (-28, 72)): q += el(a, b, 34, 29, "#8d6238", "#5f3f20", 3) + el(a-2, b+4, 23, 18, "#6f4a27", "none", 0, .8) + yol(f"M{a-26} {b-10}Q{a-16} {b-25} {a+4} {b-26}", c="#d9b48a", k=4)
    return don_(q, x, y, 1.42, yon)
s += koli(480, 240, 1) + koli(1116, 240, -1)
# yan yatmış şişe
s += kalin("M800 716C800 770 790 800 800 862", 26, "#d63a2f", "#6e1712", 4, parla=.4) + el(800, 862, 13, 5, "#3a0f0c", "#6e1712", 3)
P = "M590 580Q570 580 570 602V696Q570 718 590 718H930C972 718 990 682 1030 676H1062V622H1030C990 616 972 580 930 580z"
s += g(yol(P, "#000", "none", 0, .18), 9, 11) + yol(P, "#ffd95a", "#7d5a10", 4.5, .95) + "".join(yol(f"M{x} 584Q{x-12} 649 {x} 714", c="#c9962a", k=4) for x in (630, 680, 880, 920)) + yol("M600 604H920", c="#fff", k=10, op=.65) + dik(1058, 612, 44, 74, "#3f8fd0", 6, k=4) + "".join(cizgi(1064, y, 1096, y, "#235d8f", 3) for y in (626, 640, 654, 668))
s += "".join(g(dik(-34, -13, 68, 26, "#f7f3df", 2, c="#c9bf95", k=2, op=.85), x, y, 1, a) for x, y, a in ((668, 580, 26), (928, 580, -26), (800, 742, 0)))
R["P39"] = (W, H, s)

# ---------- P71
W, H = 1700, 900
s = masa(W, H, 790, "#8a6a4e", "#eef0ea")
x0, x1, yt, yb = 90, 1060, 246, 784
s += golge(620, 794, 560, .25) + dik(x0, 278, x1-x0, yb-278, "#a9cfae", c="none", k=0, op=.85) + "".join(el(rnd(i).randint(x0+20, x1-20), rnd(i+99).randint(292, 700), rnd(i).choice([2, 3, 4]), renk="#6f8a55", c="none", k=0, op=.6) for i in range(70))
s += yol(f"M{x0} 726Q300 696 520 716T820 706T{x1} 720V{yb}H{x0}z", "#d9b87c", "#8f6a34", 3); t = rnd(5); s += "".join(el(t.randint(x0+8, x1-8), t.randint(732, 778), t.randint(5, 10), t.randint(4, 7), t.choice(["#b98f52", "#efd6a4", "#9aa6b0"]), "#8f6a34", 1.5) for _ in range(90))
def ot(x, h, n, c, t): return "".join(yol(f"M{x+(i-n/2)*13-5} 726C{x+(i-n/2)*24-20} {726-h*.4} {x+(i-n/2)*30+18} {726-h*.7} {x+(i-n/2)*36} {726-h*t.uniform(.8, 1.05):.0f}C{x+(i-n/2)*30+30} {726-h*.6} {x+(i-n/2)*22+4} {726-h*.3} {x+(i-n/2)*13+7} 726z", c, "#2c5f34", 3) for i in range(n))
s += ot(200, 330, 5, "#4f9a4c", rnd(1)) + ot(330, 190, 4, "#7ab648", rnd(2)) + ot(745, 260, 5, "#3f8a57", rnd(3)) + yol("M470 730C466 690 500 668 540 672C590 664 620 700 616 730z", "#8b98a4", K, 3.5)
def balik(x, y, b, yon, c="#f58a2c"):
    d, u = grad("#ffb765", "#e56a17"); q = d + yol("M78 0C110 -34 140 -48 160 -44C146 -16 146 16 160 44C140 48 110 34 78 0z", "#ffb765", K, 3.5) + yol("M-20 -40C0 -78 50 -72 60 -40zM-6 40C6 62 34 64 40 42z", "#ffb765", K, 3.5) + yol("M-96 4C-80 -44 20 -72 92 0C20 72 -76 48 -96 4z", u, K, 4)
    return don_(q + yol("M-44 -38Q-22 0 -44 40", c="#a8480a", k=3.5) + yol("M-30 -6C-8 -22 8 -12 6 6C-6 18 -24 12 -30 -6z", "#ffcf94", "#a8480a", 3) + el(-66, -9, 9, renk="#fff", k=3) + el(-67, -9, 4, renk=K, c="none", k=0) + yol("M16 -26q12 10 0 20M36 -20q10 9 0 18M20 8q12 9 0 18M42 6q9 8 0 15", c="#a8480a", k=2.5) + yol("M-88 12Q-78 18 -70 12", c="#a8480a", k=3), x, y, b, yon)
s += balik(430, 390, 1.0, 1) + balik(620, 570, .8, -1)
s += kabarcik(560, 300, 600, 520, 9, 4, (5, 11), "#6fa39a")
s += cizgi(x0, 278, x1, 278, "#fff", 5) + cizgi(x0+22, 300, x0+22, 690, "#fff", 9, op=.6)
# filtre kutusu
fx0, fx1, ft, fb = 1076, 1600, 196, 560
s += dik(fx0, ft, fx1-fx0, fb-ft, "#f7fbfd", 6, c="none", k=0)
s += dik(1430, 226, fx1-1430, fb-226, "#a9cfae", c="none", k=0) + dik(fx0, 226, 1250-fx0, fb-226, "#bfe6f7", c="none", k=0)
s += "".join(el(rnd(i).randint(1440, 1590), rnd(i+50).randint(240, 548), 4, renk="#6b5138", c="none", k=0, op=.85) for i in range(34))
s += dik(1246, 214, 186, fb-216, "#f2cf4e", 6, c="#8f6a12", k=4); t = rnd(8)
s += "".join(el(t.randint(1258, 1420), t.randint(226, 546), t.randint(3, 7), t.randint(3, 6), "#c9a02c", "none", 0) for _ in range(110)) + "".join(el(round(1424-abs(t.gauss(0, 70)) if False else 1424-min(150, abs(t.gauss(0, 62)))), t.randint(228, 544), t.randint(5, 11), t.randint(4, 8), t.choice(["#5b4027", "#74542f", "#4b3a22"]), "none", 0, .92) for _ in range(95))
s += dik(fx0, ft, fx1-fx0, fb-ft, "none", 6, k=5) + cizgi(fx1-16, ft+30, fx1-16, fb-26, "#fff", 7, op=.7)
s += cizgi(fx0+2, 226, 1244, 226, "#fff", 4)
# akvaryum camı
s += yol(f"M{x0} {yt}V{yb}H{x1}V{yt}", c=K, k=9) + yol(f"M{x0} {yt}V{yb}H{x1}V{yt}", c="#cfe6ef", k=4) + dik(x0-10, yt-8, 40, 16, "#4a5560", 5) + dik(x1-14, 240, 26, 14, "#4a5560", 4)
# temiz su oluğu
s += yol(f"M{fx0+6} 214H1010Q992 214 986 226L1000 240Q1006 232 1020 232H{fx0+6}z", "#bfe6f7", "none", 0) + yol(f"M1000 226C976 232 972 262 976 310C980 340 1000 340 1004 310C1004 268 1004 250 1022 232z", "#d9f2fc", "#5a9cc4", 3) + yol(f"M{fx0+8} 204H1012Q996 206 984 222M{fx0+8} 236H1024L1006 246", c=K, k=5) + dik(fx0-3, 208, 9, 26, "#bfe6f7", c="none", k=0)
s += "".join(yol(f"M{a} {b}q-14 10 -20 26M{a+66} {b}q14 10 20 26", c="#fff", k=5) for a, b in ((956, 284),))
# emme borusu
s += kalin("M880 610V96Q880 60 916 60H1480Q1516 60 1516 96V300", 40, "#b7d8b4", "#3d5a48", 4, parla=.45) + "".join(cizgi(860, y, 900, y, "#3d5a48", 4) for y in (560, 576, 592, 608)) + dik(854, 606, 52, 16, "#4a5560", 5)
A = "#26313c"
s += ok(880, 500, 880, 370, A, 10) + ok(1130, 60, 1290, 60, A, 10) + ok(1516, 130, 1516, 250, A, 10) + ok(1552, 430, 1440, 430, A, 10) + ok(1232, 430, 1120, 430, A, 10) + ok(1150, 330, 1108, 252, A, 10)
R["P71"] = (W, H, s)
if __name__ == "__main__": bas(__file__, R)
