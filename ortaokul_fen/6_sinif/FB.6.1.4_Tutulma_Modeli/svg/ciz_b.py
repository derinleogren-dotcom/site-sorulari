"""FB.6.1.4 Tutulma modeli, ikinci grup: P09 P20 P28"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
T = al("FB.6.1.4"); A = al("FB.6.1.3", "ciz_b.py"); R = {}
def p09():
    W, H = 1760, 960; s = duvar(W, H, "#fbf4e2") + dik(0, 700, W, 260, "#e6cda3", c="none", k=0) + cizgi(0, 700, W, 700, K, 3)
    for x in (150, 990):
        s += dik(x, 90, 520, 400, "#fffdf0", 4, k=6) + dik(x + 14, 104, 492, 372, "#d6effb", 0, k=3) + el(x + 380, 180, 46, renk="#fff6c0", c="#f2c53d", k=4) + "".join(cizgi(x + 380 + 60 * math.cos(t), 180 + 60 * math.sin(t), x + 380 + 84 * math.cos(t), 180 + 84 * math.sin(t), "#f2c53d", 6) for t in (i * math.pi / 5 for i in range(10))) + yol(f"M{x+14} 420Q{x+150} 380 {x+300} 416T{x+506} 400V476H{x+14}z", "#a9cf8a", k=2.5) + cizgi(x + 260, 104, x + 260, 476, "#fff", 12) + cizgi(x + 260, 104, x + 260, 476, K, 2) + dik(x - 16, 486, 552, 18, "#fff", 3, k=4)
        s += cizgi(x - 90, 66, x + 610, 66, "#8a5a36", 12) + "".join(yol(f"M{a} 66H{a+78}Q{a+66} 300 {a+84} 560H{a-6}Q{a+10} 300 {a} 66z", "#6fa8c9", k=4) + yol(f"M{a+24} 74Q{a+30} 300 {a+20} 552M{a+52} 74Q{a+50} 300 {a+56} 552", c="#3f7897", k=3, op=.7) for a in (x - 84, x + 526))
        i = yid(); s += f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6b8" stop-opacity=".75"/><stop offset="1" stop-color="#fff6b8" stop-opacity=".12"/></linearGradient>' + yol(f"M{x+14} 104H{x+506}L{x+430} 960H{x-240}z", f"url(#{i})", "none", 0)
    y = 520
    s += dik(150, 740, 1240, 34, "#c08a57", 5, k=5) + "".join(dik(x, 774, 34, 190, "#8a5c38", 2, k=4) for x in (200, 1310))
    s += dik(272, 640, 130, 100, "#8b5fa8", 4, k=4) + dik(260, 572, 150, 68, "#d9a441", 4, k=4) + T.isik(474, y, 38, 1090, y - 150, y + 150, .34, .06) + T.fener(470, y, 1.05)
    s += dik(716, 560, 10, 168, "#d3a673", 2, k=3) + yol("M680 740Q684 712 721 710Q758 712 762 740z", "#8d9aa6", k=4) + el(721, y, 40, renk="#c99a62", k=4) + "".join(el(721 + a, y + b, 4, 3, "#8a5f34", "none", 0) for a, b in ((-18, -12), (6, -22), (18, 4), (-8, 14), (20, -14), (-24, 6), (4, 26)))
    s += yol("M1100 740L1118 646H1212L1230 740z", "#7d8790", k=4) + T.top(1165, y, 134, "#4caf6a", hal="acik")
    s += kisi("#e2894a", "#3d4b66", "#4a3426", sol=(-52, 40), sag=(30, 148), bakis=-1, b=1.36).join(['<g transform="translate(1490,940)">', '</g>']) + kisi("#5b7fc0", "#5a4a6a", "#2f2018", kiz=True, sol=(-18, 150), sag=(24, 146), bakis=-1, b=1.3).join(['<g transform="translate(1656,950)">', '</g>'])
    return W, H, s
R["P09"] = p09()
def disli(x, y, r, n, renk="#c99a62"):
    p = []; 
    for i in range(n):
        for f, a in ((r, -.32), (r * 1.16, -.18), (r * 1.16, .18), (r, .32)): t = (i + a) * 2 * math.pi / n; p.append((round(x + f * math.cos(t), 1), round(y + f * math.sin(t), 1)))
    return cokgen(p, renk, k=4) + el(x, y, r * .72, renk="none", c="#8a5f34", k=3) + "".join(el(x + r * .44 * math.cos(t), y + r * .44 * math.sin(t), r * .13, renk="#8a5f34", k=2.5) for t in (i * math.pi / 2.5 for i in range(5))) + el(x, y, r * .15, renk="#6b4428", k=3)
def p20():
    W, H = 1600, 1040; s = kose(W, H, .74, "#e9eef0", "#a87a50") + "".join(cizgi(0, y, W, y, "#8a6040", 2.5, op=.6) for y in (830, 900, 980))
    s += "".join(g(a, x, 90) for a, x in ((dik(-7, 0, 14, 130, "#c98f55", 4, k=3) + dik(-44, 120, 88, 38, "#7d8790", 5, k=4), 240), (yol("M-16 0h32v90l16 80h-64l16-80z", "#d9443a", k=4) + dik(-24, 168, 48, 18, "#c4ccd3", 2, k=3), 400), (dik(-60, 30, 120, 90, "#9aa4ad", 3, k=4) + dik(-20, 0, 40, 34, "#8a5a36", 5, k=4), 1330)))
    s += golge(720, 940, 560, .2) + yol("M240 800H1190L1260 940H170z", "#d3a070", k=5) + yol("M170 940H1260V984H170z", "#a8713f", k=5) + yol("M300 820H1150M270 860H1190M230 904H1220", c="#b98450", k=3)
    # dişliler (ön yüzde), kol
    s += dik(690, 560, 26, 270, "#a8713f", 3, k=4) + disli(703, 830, 92, 16) + disli(880, 830, 62, 11, "#e0b47c")
    s += kn("M942 830H1330", "#8b98a4", 14, 4) + kn("M1330 830V700", "#8b98a4", 14, 4) + kn("M1330 700H1400", "#d9443a", 24, 4)
    # el
    s += kn("M1590 640L1440 690", "#4f8fc0", 74, 5) + kn("M1470 680L1420 694", TEN, 52, 4) + "".join(kn(f"M{1410-i*2} {674+i*15}Q{1356} {676+i*15} {1368} {704+i*9}", TEN, 15, 3) for i in range(4)) + kn("M1424 716Q1380 744 1352 726", TEN, 15, 3)
    # yatay kol + ampul
    s += kn("M640 560H1070", "#b98450", 24, 4) + el(703, 560, 22, renk="#6b4428", k=4) + dik(672, 470, 62, 78, "#aab4bc", 4, k=4) + "".join(cizgi(674, y, 732, y + 6, "#6b7782", 4) for y in (486, 504, 522))
    s += el(703, 372, 190, renk="#ffe36b", c="none", k=0, op=.28) + el(703, 372, 138, renk="#ffe36b", c="none", k=0, op=.3) + yol("M676 470Q672 440 640 420A92 92 0 1 1 766 420Q734 440 730 470z", "#ffe97a", k=5) + yol("M690 466L684 390l10 12 9-12 10 12 10-12-7 76", c="#c77d1a", k=4) + yol("M650 330Q668 304 694 300", c="#fff", k=9)
    # küre + eğik halka + boncuk
    X, Y, r = 1050, 372, 84; hal = lambda on: g(yol("M-158 0A158 36 0 0 %d 158 0" % (0 if on else 1), c=K, k=11) + yol("M-158 0A158 36 0 0 %d 158 0" % (0 if on else 1), c="#c4ccd3", k=5), X, Y, 1, -14)
    s += dik(X - 6, Y + 70, 12, 120, "#aab4bc", 2, k=3) + hal(0) + dunya(X, Y, r, 20, 15, bulut=False, k=4) + hal(1)
    t = math.radians(52); bx, by = 158 * math.cos(t), 36 * math.sin(t); c_, s_ = math.cos(math.radians(-14)), math.sin(math.radians(-14)); bx, by = X + bx * c_ - by * s_, Y + bx * s_ + by * c_
    return W, H, s + el(bx, by, 21, renk="#ffffff", k=4) + el(bx - 6, by - 6, 5, renk="#dfe5e9", c="none", k=0)
R["P20"] = p20()
def p28():
    W, H = 1500, 1080; X, Y, r = 750, 540, 420; q = random.Random(4); s = dik(0, 0, W, H, "#a8713f", c="none", k=0) + "".join(dik(0, y, W, 120, ("#b07a48", "#a56e3e", "#b98450")[i % 3], c="#6b4428", k=4) + "".join(yol(f"M{q.randint(0,W)} {y+q.randint(20,100)}q{q.randint(60,140)}-10 {q.randint(180,300)} 0", c="#7d5230", k=3, op=.55) for _ in range(5)) for i, y in enumerate(range(0, H, 120)))
    i = yid(); ic = A.gece(W, H, "#0a1130", "#2f3f70", 120, 9) + A.aytut(760, 400, 205, 2.7, 2.42, -.42)
    ic += yol("M0 800L300 640L420 730L600 600L760 740L900 650L1100 780L1260 660L1500 800V1080H0z", "#6f7fae", "#1c2747", 4) + yol("M300 640L240 672L290 690L320 668L350 700L372 694zM600 600L528 653L580 668L606 640L640 676L690 678zM900 650L840 684L890 700L920 680L968 690zM1260 660L1200 705L1250 716L1290 690z", "#f4f8ff", "none", 0) + yol("M0 900Q360 800 760 880T1500 850V1080H0z", "#dfe8f8", "#1c2747", 3) + "".join(yol(f"M{x} {y-h}l{h*.3:.0f} {h*.85:.0f}h{-h*.6:.0f}z", "#1e3340", "#0f1a24", 3) for x, y, h in ((430, 900, 90), (500, 920, 120), (980, 900, 100), (1060, 890, 80), (900, 930, 70)))
    s += f'<clipPath id="{i}"><circle cx="{X}" cy="{Y}" r="{r}"/></clipPath><g clip-path="url(#{i})">{ic}</g>' + el(X, Y, r + 34, renk="none", c=K, k=78) + el(X, Y, r + 34, renk="none", c="#d3a070", k=68) + el(X, Y, r + 16, renk="none", c="#8a5c38", k=5) + el(X, Y, r + 50, renk="none", c="#e6bd8e", k=5) + "".join(el(X + (r + 34) * math.cos(t), Y + (r + 34) * math.sin(t), 13, renk="#c4ccd3", k=4) for t in (j * math.pi / 4 + .4 for j in range(8)))
    return W, H, s
R["P28"] = p28()
bas(__file__, R)
