import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import *
from ortak import _koyu, _acik, _kap
R = {}
IPR = "#8a3b2a"
# ---- P01 iki makara, bilyeli kaplar
def kap(x, y, n):  # (x,y): ipin bağlandığı üst halka
    w, h = 104, 104; T = y + 40; s = yol(f"M{x-w/2} {T}L{x} {y}L{x+w/2} {T}", c=K, k=3) + f'<path d="M{x-w/2} {T}L{x-w/2+8} {T+h}H{x+w/2-8}L{x+w/2} {T}z" {CAM}/>'
    yer = {2: [(-21, 0), (21, 0)], 3: [(-21, 0), (21, 0), (0, -35)], 4: [(-21, 0), (21, 0), (-21, -41), (21, -41)]}[n]
    s += "".join(bilye(x + a, T + h - 24 + b, 20, "#3fa06a") for a, b in yer)
    return s + yol(f"M{x-w/2} {T}L{x-w/2+8} {T+h}H{x+w/2-8}L{x+w/2} {T}", k=4) + el(x, T, w / 2, 6, "none", K, 3)
def p01(a, b):
    W, H, y = 620, 600, 280; s = duvar(W, H, "#f3efe6") + dik(0, 548, W, 52, "#d9cdb8", c="none", k=0) + cizgi(0, 548, W, 548, K, 2)
    s += tahta(136, 484, y, ayak=548, renk="#c99a6b", ic=52); hy = 30
    m1, x1, y1 = makara_masa(136, y, 24, -1, hy=hy); m2, x2, y2 = makara_masa(484, y, 24, 1, hy=hy); s += m1 + m2
    s += ip([(222, y - hy), (x1, y - hy)], c=IPR) + ip([(398, y - hy), (x2, y - hy)], c=IPR) + yol(f"M{x1} {y-hy}A24 24 0 0 0 {x1-24} {y1}V{y+90}M{x2} {y-hy}A24 24 0 0 1 {x2+24} {y2}V{y+90}", c=IPR, k=4)
    s += kap(x1 - 24, y + 90, a) + kap(x2 + 24, y + 90, b) + araba(310, y, 180, "#3f86d0")
    return s + parmak(304, y - 86, 90, .82, "#d98a3a", 200)
R["P01"] = paneller([p01(3, 3), p01(4, 2), p01(2, 2)], 620, 600)

# ---- P03 dört düzenek
def p03(n, zemin, yuk):
    W, H, y = 470, 600, 330; s = duvar(W, H, "#e8f0f2") + dik(0, 560, W, 40, "#b9c4ca", c="none", k=0); hy = 36
    s += tahta(-20, 356, y, 38, "#d3a070", 560, 30, 60); m, mx, my = makara_masa(356, y, 25, 1, "#8fa3b3", 38, hy)
    s += m; yc = y
    if zemin:
        r = random.Random(3); yc = y - 12; s += dik(0, y - 12, 326, 14, "#2f6e42", k=2)
        s += "".join(el(a, y - 13, 9, 10, r.choice(["#3a8a52", "#4da267", "#63b57c"]), "#235c37", 2) for a in range(4, 330, 13)) + dik(0, y - 10, 332, 12, "#3a8a52", 3, "#235c37", 2.5) + "".join(cizgi(330, y - 8 + q * 4, 342, y - 8 + q * 4, "#235c37", 2) for q in range(3))
    ya = y - hy; s += ip([(248, ya), (mx, ya)], c=IPR) + yol(f"M{mx} {ya}A25 25 0 0 1 {mx+25} {my}V{y+60}", c=IPR, k=4) + pullar(mx + 25, y + 60, n, 78, 22, 40)
    tug = "" if not yuk else "".join(dik(a, b, 58, 62, "#b5533c", 3) + "".join(el(a + 13 + 16 * q, b + 15, 4.5, renk="#7c3020", c="none", k=0) for q in range(3)) + cizgi(a + 6, b + 6, a + 50, b + 6, "#e09a80", 3) for a, b in ((-60, -82), (3, -82)))
    if yuk: tug = g(tug, 0, 14)
    return s + oyuncak_kamyon(142, yc, 214, "#3f77b0", tug)
R["P03"] = paneller([g(p03(*t), 0, -90) for t in ((1, 0, 0), (3, 0, 0), (3, 1, 0), (3, 0, 1))], 470, 510)

# ---- P10 saksı
def p10(k):
    W, H = 820, 860; s = gok(W, 730, 560, "#a9d8f0", "#eef8fc", "#a9cf95") + bulut(170, 220, .8) + bulut(690, 300, .6) + agac(80, 640, 210) + agac(760, 640, 240)
    s += dik(-10, 0, W + 20, 78, "#e0d3bd", k=4) + dik(-10, 78, W + 20, 14, "#c9b795", k=3)
    s += "".join(dik(20 + i * 66, 500, 14, 220, "#6b7782", 5, k=2.5) for i in range(12)) + dik(-10, 482, W + 20, 24, "#4a5560", 6)
    s += dik(-10, 716, W + 20, 150, "#d6a77c", c="none", k=0) + cizgi(0, 716, W, 716) + "".join(cizgi(a, 716, a + (a - 410) * .3, 860, "#b07c50", 2.5) for a in range(10, 820, 100)) + cizgi(0, 772, W, 772, "#b07c50", 2.5)
    x = 410; s += dik(x - 30, 88, 60, 14, "#8b98a4", 3) + yol(f"M{x} 102v10a11 11 0 1 1-11 11", c=K, k=11) + yol(f"M{x} 102v10a11 11 0 1 1-11 11", c="#aab4bc", k=5)
    # minder
    s += golge(x, 812, 190) + yol(f"M{x-170} 756Q{x-196} 742 {x-178} 736Q{x} 716 {x+178} 736Q{x+196} 742 {x+170} 756Q{x+184} 790 {x+176} 808Q{x} 826 {x-176} 808Q{x-184} 790 {x-170} 756z", "#7d9fd0", k=4) + yol(f"M{x-168} 760Q{x} 744 {x+168} 760", c="#56749f", k=3) + yol(f"M{x-140} 742Q{x} 728 {x+130} 740", c="#fff", k=5, op=.5) + "".join(el(x + a, 782, 6, 5, "#56749f", k=2) for a in (-90, 0, 90))
    def saks(y):  # y: saksı ağzı
        t = yol(f"M{x-78} {y+8}L{x} {y-120}L{x+78} {y+8}", c="#7a5230", k=6) + yol(f"M{x-78} {y+8}L{x} {y-120}L{x+78} {y+8}", c="#d9b27c", k=3)
        return t + el(x, y, 76, 13, "#5b2f1e") + yol(f"M{x-74} {y+20}L{x-52} {y+130}Q{x} {y+142} {x+52} {y+130}L{x+74} {y+20}z", "#c96f4a", k=4) + yol(f"M{x-82} {y-4}Q{x} {y+22} {x+82} {y-4}V{y+26}Q{x} {y+50} {x-82} {y+26}z", "#d98560", k=4) + yol(f"M{x-54} {y+52}l12 60", c="#fff", k=8, op=.35) + el(x, y - 120, 8, renk="#d9b27c")
    def halat(d): return yol(d, c="#7a5230", k=12) + yol(d, c="#d9b27c", k=7) + yol(d, c="#a87846", k=3, ek='stroke-dasharray="4 9"')
    if k == 1: s += halat(f"M{x-4} 132V300") + saks(412)
    else: s += halat(f"M{x-4} 132V176") + yol(f"M{x-9} 178l-4 9M{x-2} 178l2 10", c="#a87846", k=3) + makas(x, 196, 1.05, 180, 14) + halat(f"M{x} 412C{x+40} 380 {x-34} 350 {x+22} 318C{x+46} 300 {x+58} 330 {x+40} 350") + saks(540)
    return s
R["P10"] = paneller([p10(1), p10(2)], 820, 860)

# ---- P14 drone
def p14():
    W, H = 1640, 920; s = gok(W, H, 800, "#7fc1ea", "#e8f5fb", "#93c572") + bulut(230, 170, 1.1) + bulut(1420, 130, .9) + bulut(1260, 420, .6)
    s += yol("M0 800C200 740 420 770 640 800z", "#7fb163", "none", 0) + yol("M900 800C1100 750 1400 740 1640 790V800z", "#7fb163", "none", 0) + "".join(yol(f"M0 {830+i*30}Q820 {812+i*34} 1640 {834+i*30}", c="#78a95b", k=3) for i in range(3)) + agac(330, 850, 330) + agac(1400, 830, 210)
    x, y = 820, 330
    def per(a, b, r, arka):
        t = dik(a - 7, b, 14, 34, "#56616c", 3) + dik(a - 17, b + 26, 34, 30, "#3b4654", 6)
        return t + el(a, b - 2, r, r * .13, "#c5d6e0", "#7f95a3", 2, .75) + el(a, b - 2, r * .66, r * .08, "#eef5f9", "none", 0, .8) + yol(f"M{a} {b-2}L{a-r*.9} {b-9}M{a} {b-2}L{a+r*.9} {b+5}", c="#5b6670", k=5, op=.55) + el(a, b - 3, 9, 7, "#d9443a")
    s += per(x - 215, y - 104, 118, 1) + per(x + 215, y - 104, 118, 1) + yol(f"M{x-215} {y-64}L{x-70} {y-14}M{x+215} {y-64}L{x+70} {y-14}", c=K, k=22) + yol(f"M{x-215} {y-64}L{x-70} {y-14}M{x+215} {y-64}L{x+70} {y-14}", c="#9aa7b1", k=14)
    s += yol(f"M{x-86} {y+46}L{x-128} {y+122}H{x-164}M{x+86} {y+46}L{x+128} {y+122}H{x+164}", c=K, k=14) + yol(f"M{x-86} {y+46}L{x-128} {y+122}H{x-164}M{x+86} {y+46}L{x+128} {y+122}H{x+164}", c="#8b98a4", k=7)
    s += yol(f"M{x-326} {y-8}L{x-90} {y+20}M{x+326} {y-8}L{x+90} {y+20}", c=K, k=28) + yol(f"M{x-326} {y-8}L{x-90} {y+20}M{x+326} {y-8}L{x+90} {y+20}", c="#e8edf0", k=20) + per(x - 330, y - 56, 150, 0) + per(x + 330, y - 56, 150, 0)
    d, u = grad("#ffffff", "#c5ced5"); s += d + yol(f"M{x-136} {y+6}C{x-120} {y-52} {x-60} {y-66} {x} {y-66}S{x+120} {y-52} {x+136} {y+6}C{x+130} {y+50} {x+80} {y+60} {x} {y+60}S{x-130} {y+50} {x-136} {y+6}z", u, k=5) + yol(f"M{x-104} {y-22}Q{x} {y-56} {x+104} {y-22}", c="#2f78b7", k=10) + el(x, y + 18, 28, renk="#2b333c", k=4) + el(x, y + 18, 16, renk="#6fa9c9") + el(x - 5, y + 12, 5, renk="#fff", c="none", k=0) + el(x - 84, y + 20, 7, renk="#e53935", k=2) + el(x + 84, y + 20, 7, renk="#43c465", k=2)
    # kıskaç ve paket
    s += dik(x - 26, y + 58, 52, 22, "#4a5560", 4) + dik(x - 9, y + 78, 18, 30, "#8b98a4")
    P = y + 150; s += dik(x - 110, P, 220, 160, "#cf9a66", 4, k=5) + cokgen([(x - 110, P), (x - 84, P - 26), (x + 84, P - 26), (x + 110, P)], "#e2b784", k=4) + cokgen([(x - 20, P - 26), (x + 20, P - 26), (x + 25, P), (x - 25, P)], "#f0dcae", k=2) + dik(x - 25, P, 50, 66, "#f0dcae", k=2) + dik(x + 42, P + 98, 52, 42, "#fff", 3, k=2) + "".join(cizgi(x + 50, P + 108 + i * 11, x + 86 - i * 6, P + 108 + i * 11, "#8b98a4", 3) for i in range(3))
    for q in (-1, 1): s += yol(f"M{x+q*14} {y+102}L{x+q*122} {y+118}V{P+38}L{x+q*104} {P+50}", c=K, k=17) + yol(f"M{x+q*14} {y+102}L{x+q*122} {y+118}V{P+38}L{x+q*104} {P+50}", c="#8b98a4", k=9)
    return W, H, s
R["P14"] = p14()

# ---- P18 halka mıknatıslar
def p18():
    W, H = 1500, 880; s = masa(W, H, 700, "#8fa9b8", "#f6efe2"); x = 750
    def halka(y, arka):  # y: alt yüzeyin ortası; kalınlık 74
        rx, ry, t, ix, iy = 205, 40, 74, 46, 9; d, u = grad("#3a3f45", "#4a5058", "x", "#7d868e")
        if arka: return ""
        return d + yol(f"M{x-rx} {y-t}V{y}A{rx} {ry} 0 0 0 {x+rx} {y}V{y-t}z", u, "#1f252b", 4) + el(x, y - t, rx, ry, "#6b737b", "#1f252b", 4) + el(x, y - t, ix, iy, "#23292f", "#1f252b", 3) + yol(f"M{x-rx+30} {y-t+6}A{rx-22} {ry-10} 0 0 1 {x-40} {y-t-28}", c="#c5ced5", k=6, op=.7) + yol(f"M{x-rx+26} {y-t+44}v40", c="#fff", k=9, op=.3)
    tb = 700  # taban
    s += golge(x, 768, 330) + cokgen([(x - 290, 660), (x - 230, 612), (x + 230, 612), (x + 290, 660)], "#dcb07d", k=4) + dik(x - 290, 660, 580, 100, "#c99a6b", 4, k=5) + yol(f"M{x-260} 690q130-16 270 0t250 2M{x-262} 726q120 12 240 0t270-4", c="#a87846", k=3)
    def kalem(y1, y2): return dik(x - 24, y1, 48, y2 - y1, "#f2b52a", c="none", k=0) + dik(x - 24, y1, 14, y2 - y1, "#ffd774", c="none", k=0) + dik(x + 9, y1, 15, y2 - y1, "#cf8f12", c="none", k=0) + cizgi(x - 24, y1, x - 24, y2, K, 4) + cizgi(x + 24, y1, x + 24, y2, K, 4)
    # aralık: 3 kalınlık (222 px)
    alt = 634; ust = alt - 74 - 222
    s += halka(alt, 0) + kalem(ust - 20, alt - 74 + 6) + yol(f"M{x-24} {alt-74+5}Q{x} {alt-74+13} {x+24} {alt-74+5}", "#cf8f12", K, 3)
    s += halka(ust, 0) + kalem(130, ust - 74 + 6) + yol(f"M{x-24} {ust-74+5}Q{x} {ust-74+13} {x+24} {ust-74+5}", "#cf8f12", K, 3)
    s += cokgen([(x - 24, 130), (x, 40), (x + 24, 130)], "#f0d3a4", k=4) + cokgen([(x - 8, 70), (x, 40), (x + 8, 70)], "#3b4654", k=3)
    return W, H, s
R["P18"] = p18()

# ---- P24 malzemeler (kronometre yok)
def p24():
    W, H = 1740, 800; s = dik(0, 0, W, H, "#5f7f86", c="none", k=0) + dik(0, 0, W, 40, "#4d6a71", c="none", k=0) + "".join(cizgi(0, 40 + i * 76, W, 40 + i * 76, "#67888f", 2) for i in range(1, 10))
    s += araba(270, 300, 380, "#d9443a")
    # ip makarası
    s += golge(720, 304, 110) + el(720, 282, 92, 22, "#d3a070", k=4) + yol("M662 120V280Q720 306 778 280V120z", "#f7f3ea", k=4) + "".join(yol(f"M662 {134+i*12}Q720 {154+i*12} 778 {134+i*12}", c="#b3a78e", k=2.2) for i in range(12)) + el(720, 110, 92, 22, "#e2b784", k=4) + el(720, 108, 20, 6, "#5d4433") + yol("M776 250C850 262 830 300 900 296S960 262 1000 288", c="#f7f3ea", k=5)
    # masa makarası (mengeneli)
    s += golge(1210, 306, 120) + yol("M1130 130H1250V160H1166V270H1250V300H1130z", "#8b98a4", k=4) + dik(1220, 200, 18, 72, "#c5ced5", 3) + dik(1196, 192, 66, 14, "#4a5560", 4) + dik(1222, 296, 14, 0) + yol("M1240 145L1330 145", c=K, k=22) + yol("M1240 145L1330 145", c="#aab4bc", k=14) + makara(1354, 145, 62)
    # kanca + 5 pul
    s += pullar(1590, 96, 5, 110, 28, 60)
    # katlanır metre (düz)
    r = [(90, 470), (400, 470), (710, 470), (1020, 470)]
    s += dik(96, 520, 1290, 46, "#000", 6, "none", 0, .15)
    for i in range(4):
        a = 90 + i * 316; yy = 484 if i % 2 == 0 else 496; s += dik(a, yy, 346, 56, "#f3d27a", 8, k=4) + "".join(cizgi(a + 18 + j * 15.5, yy + 2, a + 18 + j * 15.5, yy + (24 if j % 5 == 0 else 14), K, 2) for j in range(21))
    for i in range(1, 4): s += el(90 + i * 316 + 15, 518, 13, renk="#aab4bc") + el(90 + i * 316 + 15, 518, 4, renk=K, k=0)
    # kırmızı bant şeridi
    s += g(dik(5, 8, 720, 50, "#000", 0, "none", 0, .15) + yol("M0 0H720l-9 8 9 9-9 8 9 9-9 8 9 8H0l9-8-9-8 9-9-9-8 9-9z", "#e0403a") + cizgi(16, 11, 700, 11, "#fff", 5, op=.4), 330, 660, 1, -1.5)
    return W, H, s
R["P24"] = p24()

# ---- P31 makarada kovalar
def para(x, y, r=19): return el(x, y, r, renk="#f2c23a", c="#8a6412", k=3) + el(x, y, r * .66, renk="#f8d976", c="#c0901e", k=2) + yol(f"M{x-r*.4} {y-r*.3}A{r*.5} {r*.5} 0 0 1 {x+r*.1} {y-r*.5}", c="#fff", k=2.5)
def kova(x, y, n):  # (x,y) kulpun tepesi
    T = y + 78; w, h = 190, 176; s = yol(f"M{x-w/2+4} {T+6}Q{x-w/2+6} {y} {x} {y}T{x+w/2-4} {T+6}", c=K, k=7)
    s += yol(f"M{x-w/2} {T}L{x-w/2+26} {T+h}Q{x} {T+h+12} {x+w/2-26} {T+h}L{x+w/2} {T}z", "#d9443a", k=4.5) + yol(f"M{x-66} {T+34}L{x-54} {T+h-12}H{x+54}L{x+66} {T+34}z", "#f7ece6", "#7c1f19", 3.5) + dik(x - w / 2 - 6, T - 8, w + 12, 20, "#e8655b", 9, k=4)
    q = [(-20, 0), (20, 0), (-20, -40), (20, -40)] if n == 4 else [(-41 + 2, 0), (0, 0), (39, 0), (-39, -39), (0, -39), (39, -39), (0, -78)]
    return s + "".join(para(x + a, T + h - 33 + b) for a, b in q)
def p31(n2, cet):
    W, H = 840, 800; s = masa(W, H, 716, "#c9b18f", "#e6eef0"); x = 420; r = 92; cy = 176
    s += golge(x, 744, 230) + dik(x - 190, 722, 380, 24, "#4a5560", 6, k=4) + dik(x - 11, 46, 22, 680, "#aab4bc", 4, k=3.5) + dik(x - 30, 34, 60, 22, "#4a5560", 5)
    a, b = x - r, x + r; ky = 330
    # kovalar r'den geniş: ip makaradan iki yana iner
    s += makara(x, cy, r, "#8fa3b3")
    s += yol(f"M{a} {ky}V{cy}A{r} {r} 0 0 1 {b} {cy}V{ky}", c="#6e4a30", k=8) + yol(f"M{a} {ky}V{cy}A{r} {r} 0 0 1 {b} {cy}V{ky}", c="#e2b783", k=4)
    s += kova(a - 4, ky, 4) + kova(b + 4, ky, n2)
    if cet: s += cetvel(196, ky + 78 + 176 + 10, 500, 44, 50, "#f3d27a") + yumruk(700, ky + 78 + 176 + 34, 1, .95, "#4f7fb8", 160)
    return s
R["P31"] = paneller([p31(4, 0), p31(7, 1)], 840, 800)

# ---- P34 şerit metre
def p34():
    W, H = 1720, 800; s = ""
    for y0, hh, on, son in ((0, 330, 340, 0), (346, 454, 1290, 1)):
        c = dik(0, 0, W, hh, "#e9e2d3", c="none", k=0) + "".join(cizgi(0, a, W, a, "#d3c8b2", 2) for a in range(56, hh, 80)) + "".join(cizgi(b + (a // 80 % 2) * 120, a, b + (a // 80 % 2) * 120, min(a + 80, hh), "#d3c8b2", 2) for a in range(56, hh, 80) for b in range(60, W, 240))
        T = 214; c += araba(on - 150, T - 16, 300, "#d9443a") + dik(346, T + 8, 1330, 58, "#000", 3, "none", 0, .12) + dik(340, T, 1330, 58, "#f6d64e", 2, k=3.5) + dik(326, T - 6, 16, 70, "#aab4bc", 2, k=3) + "".join(cizgi(340 + i * 13, T + 1, 340 + i * 13, T + (36 if i % 10 == 0 else 26 if i % 5 == 0 else 16), K, 3 if i % 10 == 0 else 2) for i in range(0, 102))
        if son: c += parmak(990, T + 42, -90, .95, "#4f9d5b", 200)
        s += f'<g transform="translate(0,{y0})">{c}</g>' + dik(1, y0 + 1, W - 2, hh - 2, "none", 0, "#9aa6b0", 3)
    return W, H, s
R["P34"] = p34()

# ---- P37 yemlik
def p37(kus):
    W, H = 800, 860; s = gok(W, H, 760, "#cfe8d9", "#f4faf2", "#a9cf95") + el(120, 640, 210, 170, "#b9d9ae", "none", 0) + el(690, 660, 230, 180, "#b9d9ae", "none", 0)
    s += yol("M-10 96C120 70 300 108 470 84S700 92 810 56V20C660 60 560 44 430 48S140 20-10 48z", "#8a5a36", k=5) + yol("M20 74C160 56 300 86 440 66M520 66q120 4 230-24", c="#5d3a20", k=3) + yol("M640 82C660 130 700 140 730 176", c=K, k=15) + yol("M640 82C660 130 700 140 730 176", c="#8a5a36", k=9)
    s += "".join(yaprak(a, b, 78, d) for a, b, d in ((90, 90, 150), (140, 92, 205), (240, 90, 170), (580, 80, 160), (560, 84, 215), (728, 172, 120), (722, 170, 200), (690, 140, 80), (60, 40, 20), (300, 40, -30), (660, 50, 25)))
    x = 400; y1 = 104; L = 280 if kus else 130; y2 = y1 + L
    s += yol(f"M{x-24} 40Q{x-34} 104 {x} 106Q{x+34} 104 {x+24} 40", c=K, k=9) + yol(f"M{x-24} 40Q{x-34} 104 {x} 106Q{x+34} 104 {x+24} 40", c="#d9b27c", k=5) + yay(x, y1, y2, 74, 9, 7, "#b7c1c9")
    ty = y2 + 210; s += el(x, y2 + 6, 9, renk="none", k=5) + yol(f"M{x-220} {ty}L{x} {y2+12}L{x+220} {ty}", c=K, k=6) + yol(f"M{x-220} {ty}L{x} {y2+12}L{x+220} {ty}", c="#d9b27c", k=2.5)
    s += dik(x - 236, ty, 472, 30, "#c99a6b", 5, k=4.5) + dik(x - 236, ty - 18, 20, 48, "#b98352", 4, k=3.5) + dik(x + 216, ty - 18, 20, 48, "#b98352", 4, k=3.5) + yol(f"M{x-200} {ty+18}q100-9 200 0t196-2", c="#8f5b30", k=2.5)
    if kus: s += serce(x - 104, ty, 1.12, 1) + serce(x + 108, ty, 1.12, -1)
    return s
R["P37"] = paneller([p37(0), p37(1)], 800, 860)

# ---- P44 üç kulvar (üstten)
def p44():
    W, H = 1720, 780; s = dik(0, 0, W, H, "#9cc182", c="none", k=0) + dik(0, 40, W, 700, "#c4694a", k=4); r = random.Random(1)
    s += "".join(el(r.randint(5, 1715), r.randint(46, 734), r.choice([2, 3]), renk=r.choice(["#a9543a", "#d98a6c"]), c="none", k=0) for _ in range(500))
    s += "".join(dik(0, y - 5, W, 10, "#fff", c="none", k=0) for y in (52, 275, 505, 728)) + dik(352, 52, 22, 676, "#fff", c="none", k=0)
    for y, on, c in ((163, 363, "#d9443a"), (390, 363 + 330, "#f2c21c"), (616, 363 + 660, "#3f86d0")): s += araba_ust(on - 135, y, 270, c)
    return W, H, s
R["P44"] = p44()

# ---- P49 dinamometre - araba - ağırlık
def p49():
    W, H, y = 1740, 780, 430; hy = 52; ya = y - hy; s = duvar(W, H, "#eef2ea") + dik(0, 720, W, 60, "#cbbfa8", c="none", k=0) + cizgi(0, 720, W, 720, K, 2.5)
    s += dik(-4, 0, 90, 720, "#d98f6c", k=4) + "".join(cizgi(0, 48 * i, 86, 48 * i, "#f3dccb", 4) + cizgi(43 if i % 2 else 22, 48 * i, 43 if i % 2 else 22, 48 * i + 48, "#f3dccb", 4) + (cizgi(66, 48 * i, 66, 48 * i + 48, "#f3dccb", 4) if i % 2 == 0 else "") for i in range(15))
    s += tahta(120, 1380, y, 40, "#c99a6b", 720, 40, 70); m, mx, my = makara_masa(1380, y, 34, 1, "#d9a441", 40, hy); s += m
    s += dik(84, ya - 26, 14, 52, "#6b7782", 3) + yol(f"M96 {ya}h12", c=K, k=9); x0 = 100
    s += dino(x0, ya, 270, .6, 1, "#f1c40f", 54, 16); u = x0 + dino_uc(270, .6, 16)
    s += ip([(u - 4, ya), (742, ya)], 5, IPR) + el(u - 4, ya, 6, renk=IPR) + ip([(998, ya), (mx, ya)], 5, IPR) + yol(f"M{mx} {ya}A34 34 0 0 1 {mx+34} {my}V552", c=IPR, k=5) + araba(870, y, 270, "#4f9d5b")
    ax = mx + 34; d, u2 = grad("#8b98a4", "#6b7782", "x", "#e3e9ed"); s += el(ax, 556, 11, renk="none", k=6) + d + dik(ax - 13, 566, 26, 20, "#8b98a4") + dik(ax - 56, 582, 112, 110, u2, 10, k=4.5)
    s += makas(652, ya - 62, 1.15, 64, 17)
    return W, H, s
R["P49"] = p49()

# ---- P53 otobüs düzeneği
def p53():
    W, H, y = 1600, 800, 450; s = duvar(W, H, "#f4eef6") + dik(0, 740, W, 60, "#b9b2c4", c="none", k=0) + cizgi(0, 740, W, 740, K, 2.5) + dik(180, 50, 760, 150, "#3f6b57", 6, "#8a5a36", 12)
    s += tahta(120, 1300, y, 42, "#e2c49a", 740, 42, 80); hy = 52; ya = y - hy; m, mx, my = makara_masa(1300, y, 36, 1, "#7d9fd0", 42, hy); s += m
    x = 690; s += golge(x, y + 3, 200) + yol(f"M{x-190} {y-26}V{y-176}Q{x-190} {y-200} {x-166} {y-200}H{x+150}Q{x+178} {y-200} {x+184} {y-170}L{x+194} {y-80}V{y-26}z", "#f5c518", k=5) + dik(x - 188, y - 80, 380, 12, "#3b4654", k=2) + "".join(dik(x - 172 + i * 62, y - 174, 50, 62, "#cfe8f4", 7, k=3.5) + yol(f"M{x-164+i*62} {y-126}l22-36", c="#fff", k=5) for i in range(4)) + dik(x + 84, y - 178, 44, 146, "#cfe8f4", 5, k=3.5) + cizgi(x + 106, y - 178, x + 106, y - 32) + yol(f"M{x+140} {y-174}H{x+160}L{x+176} {y-112}H{x+140}z", "#cfe8f4", k=3.5) + dik(x + 178, y - 66, 16, 20, "#fff2b8", 3, k=2.5) + dik(x - 192, y - 66, 10, 20, "#d9443a", 2, k=2) + cizgi(x - 160, y - 189, x + 144, y - 189, "#fff", 6, op=.55)
    for a in (-116, 40, ): s += teker(x + a, y - 34, 34)
    s += teker(x + 150, y - 34, 34) if 0 else ""
    s += ip([(x + 194, ya), (mx, ya)], 5, IPR) + yol(f"M{mx} {ya}A36 36 0 0 1 {mx+36} {my}V540", c=IPR, k=5) + pullar(mx + 36, 540, 2, 130, 38, 60)
    s += cokgen([(x + 72, y), (x + 166, y), (x + 166, y - 30), (x + 96, y - 30)], "#8a5a36", k=4) + yol(f"M{x+100} {y-14}q26-6 54 0", c="#5d3a20", k=2.5)
    return W, H, s
R["P53"] = p53()

# ---- P56 iki grubun arabaları
def p56(t):
    W, H, y = 920, 600, 440; r = random.Random(6)
    if t == 1:
        s = duvar(W, H, "#f1f5f7") + dik(0, y, W, 160, "#d5e6ee", c="none", k=0) + cizgi(0, y, W, y, K, 3) + "".join(cizgi(a, y, a + (a - 460) * .5, 600, "#8fb0c4", 3) for a in range(-200, 1200, 110)) + "".join(cizgi(0, b, W, b, "#8fb0c4", 3) for b in (478, 530)) + yol("M80 458h90M540 500h140", c="#fff", k=6)
        s += araba(200, y, 190, "#f28a3a"); xa, ya, d = 293, y - 30, .2
    else:
        s = gok(W, H, y, "#bfe0f0", "#eef7fb", "#a89c8a")
        s += "".join(el(r.randint(0, 920), r.randint(446, 596), r.randint(9, 20), r.randint(6, 12), r.choice(["#8d8274", "#c4b9a8", "#776d60", "#b0a593"]), "#5b5348", 2) for _ in range(190))
        yy = y - 6; X = 212; s += golge(X, y + 2, 200)
        for a, b, q, c in ((-128, -128, 34, "#8d959c"), (-66, -134, 40, "#a9b0b6"), (0, -130, 36, "#7d858c"), (-98, -176, 34, "#a9b0b6"), (-30, -180, 36, "#8d959c")): s += yol(f"M{X+a-q} {yy+b+q*.7}L{X+a-q*.9} {yy+b-q*.2}L{X+a-q*.2} {yy+b-q*.8}L{X+a+q*.7} {yy+b-q*.5}L{X+a+q} {yy+b+q*.3}L{X+a+q*.6} {yy+b+q*.8}z", c, k=3.5) + yol(f"M{X+a-q*.5} {yy+b-q*.2}l{q*.5} {-q*.3}", c="#fff", k=4, op=.6)
        s += yol(f"M{X-190} {yy-122}H{X+42}V{yy-44}H{X-180}z", "#3f77b0", k=5) + "".join(cizgi(X - 160 + i * 40, yy - 112, X - 160 + i * 40, yy - 54, "#2b5480", 4) for i in range(5)) + yol(f"M{X+50} {yy-36}V{yy-196}Q{X+50} {yy-208} {X+62} {yy-208}H{X+116}Q{X+130} {yy-208} {X+138} {yy-190}L{X+158} {yy-124}Q{X+184} {yy-118} {X+184} {yy-96}V{yy-36}z", "#d9443a", k=5) + yol(f"M{X+70} {yy-190}H{X+112}L{X+134} {yy-126}H{X+70}z", "#cfe8f4", k=3.5) + dik(X - 186, yy - 52, 372, 22, "#4a5560", 4) + dik(X + 166, yy - 96, 18, 20, "#fff2b8", 3, k=2.5)
        for a in (-124, 116): s += teker(X + a, yy - 38, 40)
        xa, ya, d = X + 186, yy - 42, .4
    L, ck = 220, 12; u = dino_uc(L, d, ck); hx = xa + u + 8
    s += yol(f"M{xa-2} {ya}h12", c=K, k=9) + el(xa + 14, ya, 9, renk="none", k=5)
    return s + dino(hx + 10, ya, L, d, -1, "#f1c40f", 54, ck) + yumruk(hx + 2, ya, 1, .95, "#7d5ba6" if t == 1 else "#4f9d5b", 420)
R["P56"] = paneller([g(p56(1), 0, -90), g(p56(2), 0, -90)], 920, 510)

# ---- P65 rampada kitap arabası
def p65():
    W, H = 1720, 940; s = duvar(W, H, "#eef0e4") + dik(0, 0, W, 34, "#d9d6c3", c="none", k=0); a = 11; ta = math.tan(math.radians(a)); x0, y0 = 170, 500; f = lambda x: y0 + max(0, x - x0) * ta
    s += "".join(dik(q, 90, 300, 200, "#fbfbf5", 6, "#8a5a36", 8) + dik(q + 24, 114, 110, 70, c1, 3, k=2) + dik(q + 160, 130, 110, 110, c2, 3, k=2) for q, c1, c2 in ((1000, "#f3d27a", "#9cc3dc"), (1360, "#c5dfb4", "#f0b7a8")))
    s += cokgen([(0, y0), (x0, y0), (W, f(W)), (W, H), (0, H)], "#cfc6b4", k=5) + cokgen([(0, y0), (x0, y0), (W, f(W)), (W, f(W) + 26), (x0, y0 + 26), (0, y0 + 26)], "#8fa0a8", k=4) + "".join(yol(f"M{x} {f(x)+7:.0f}l22 {22*ta:.0f}", c="#dfe7ea", k=4) for x in range(200, 1700, 60))
    s += dik(0, 850, W, 90, "#b9a98c", c="none", k=0) + cizgi(0, 850, W, 850, K, 3)
    # duvar kancası
    s += g(dik(64, 236, 60, 96, "#8b98a4", 6, k=4) + el(94, 252, 6, renk="#5b6670", k=2) + el(94, 316, 6, renk="#5b6670", k=2) + yol("M94 284h34a24 24 0 1 1-24 26", c=K, k=18) + yol("M94 284h34a24 24 0 1 1-24 26", c="#c5ced5", k=10), 0, 128)
    # araba (yerel, rampaya dik)
    w, h = 400, 410; r = random.Random(12); t = dik(-w / 2, -h, 16, h - 50, "#8a5a36", 3, k=4) + dik(w / 2 - 16, -h, 16, h - 50, "#8a5a36", 3, k=4)
    for ty in (-h + 170, -64):
        q = -w / 2 + 20
        while q < w / 2 - 44:
            bw, bh = r.randint(22, 36), r.randint(108, 140); c = r.choice(["#c0563f", "#3f77b0", "#5b9a4b", "#d9a441", "#7d5ba6", "#2f8f8a", "#a83a5b"]); t += dik(q, ty - bh, bw, bh, c, 2, k=2.5) + cizgi(q + 6, ty - bh + 20, q + bw - 6, ty - bh + 20, "#fff", 4, op=.7) + cizgi(q + 6, ty - 22, q + bw - 6, ty - 22, "#fff", 3, op=.5); q += bw
        t += dik(-w / 2 - 4, ty, w + 8, 18, "#b98352", 3, k=4)
    t += "".join(dik(q - 12, -52, 24, 22, "#6b7782") + teker(q, -26, 26, "#c5ced5") for q in (-150, 150)) + yol(f"M{-w/2+4} {-h+60}H{-w/2-52}V{-h+170}H{-w/2+4}", c=K, k=18) + yol(f"M{-w/2+4} {-h+60}H{-w/2-52}V{-h+170}H{-w/2+4}", c="#8b98a4", k=10)
    t += yumruk(-w / 2 - 52, -h + 116, -1, 1.15, "#4f7fb8", 420)
    X = 720; s += g(t, X, round(f(X), 1), 1, a)
    # halat, takozlar
    hx, hy = 640, 860; s += golge(hx, 894, 130) + "".join(el(hx, 880 - i * 13, 112 - i * 3, 24, "#d9b27c", "#7a5230", 4) for i in range(4)) + el(hx, 838, 62, 12, "#b9a98c", "#7a5230", 4) + yol(f"M{hx+100} 880C{hx+150} 900 {hx+180} 870 {hx+224} 892", c="#7a5230", k=17) + yol(f"M{hx+100} 880C{hx+150} 900 {hx+180} 870 {hx+224} 892", c="#d9b27c", k=11)
    for q in (1090, 1300): s += golge(q + 70, 906, 84) + cokgen([(q, 902), (q + 150, 902), (q + 150, 826)], "#d3a070", k=4.5) + yol(f"M{q+50} 890q40-8 86 0M{q+92} 868q20-6 46-2", c="#a87846", k=3)
    return W, H, s
R["P65"] = p65()
if __name__ == "__main__": bas(__file__, R)
