import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/7_sinif/FB.7.2.1_Fiziksel_Is/svg")
from ortak_fb72 import *; from svciz import _id
R = {}
# ---- P42 su/kum tepsisi, lamba, tütsü
W, H = 1700, 880; y = 760; s = masa(W, H, y, "#8a6248", "#46586a"); cx = W / 2
d, u = grad("#ffeaa0", "#ffeaa0"); i = _id()
s += f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe88a" stop-opacity=".62"/><stop offset="1" stop-color="#ffe88a" stop-opacity=".16"/></linearGradient><path d="M{cx-105} 196H{cx+105}L{cx+640} 590H{cx-640}z" fill="url(#{i})"/>'
s += dik(70, y - 700, 20, 684, "#aab4bc", 4, k=4) + dik(20, y - 20, 130, 20, "#2b3743", 5) + yol(f"M80 76C90 24 200 34 {cx-60} 42Q{cx} 44 {cx} 84", c=K, k=20) + yol(f"M80 76C90 24 200 34 {cx-60} 42Q{cx} 44 {cx} 84", c="#aab4bc", k=12)
s += g(ampul(0, 0, 40), cx, 128, 1, 180) + yol(f"M{cx-34} 76H{cx+34}L{cx+52} 112Q{cx+104} 136 {cx+118} 200H{cx-118}Q{cx-104} 136 {cx-52} 112z", "#d9483b", k=5) + cizgi(cx - 62, 134, cx - 92, 176, "#fff", 7, op=.5)
def tep(x, renk, ust_):
    a = 380; return golge(x, y + 3, a) + yol(f"M{x-a} {y-120}L{x-a+26} {y}H{x+a-26}L{x+a} {y-120}z", "#aab6bf", k=5) + cizgi(x - a + 24, y - 92, x + a - 24, y - 92, "#fff", 6, op=.5) + yol(f"M{x-a} {y-120}L{x-a+44} {y-196}H{x+a-44}L{x+a} {y-120}z", "#c9d3da", k=5) + yol(f"M{x-a+26} {y-128}L{x-a+60} {y-186}H{x+a-60}L{x+a-26} {y-128}z", renk, k=3) + ust_
r = random.Random(3)
s += tep(cx - 382, "#5fb0e0", "".join(yol(f"M{cx-382+a} {y-b}q22-9 44 0t44 0", c="#fff", k=4, op=.8) for a, b in ((-270, 146), (-120, 168), (20, 142), (150, 166), (-200, 172), (230, 144))))
s += tep(cx + 382, "#a07a4a", "".join(el(cx + 382 + r.randint(-318, 318), y - r.randint(134, 180), r.choice([2, 3, 4]), renk=r.choice(["#6f5230", "#c9a068", "#5b4124"]), k=0) for _ in range(330)))
# tütsü: iki tepsinin birleştiği çizgide
tx, ty = cx, 470
s += dik(cx - 34, y - 26, 68, 26, "#d2a63c", 6, k=4) + cizgi(cx, y - 26, tx, ty, K, 12) + cizgi(cx, y - 26, tx, ty, "#7a4a34", 7) + el(tx, ty, 8, 11, "#ff7a2f", "#b3341c", 3)
for k_, w_, c, o in ((0, 30, "#c3ccd4", .55), (1, 20, "#dfe5ea", .75), (2, 9, "#f4f7f9", .9)):
    e = k_ * 5 - 5; s += yol(f"M{tx+4} {ty-10+e/3}C{tx+70} {ty-44+e} {tx+150} {ty+8+e} {tx+240} {ty-12+e}S{tx+390} {ty-6+e} {tx+430} {ty-70+e}C{tx+470} {ty-140} {tx+390+e} {ty-190} {tx+440+e} {ty-260}S{tx+430+e} {ty-350} {tx+480+e} {ty-400}", c=c, k=w_, op=o)
s += yol(f"M{tx+250} {ty-14}C{tx+350} {ty-6} {tx+500} {ty+10} {tx+540} {ty-60}C{tx+580} {ty-130} {tx+510} {ty-170} {tx+560} {ty-240}S{tx+560} {ty-310} {tx+590} {ty-340}", c="#dfe5ea", k=13, op=.6)
R["P42"] = (W, H, s)
# ---- P19 liman (rüzgâr batıdan/soldan)
W, H = 1800, 860; q = 610
s = gok(W, H, q, "#9cc7e2", "#eaf4fa", "#a9b3ba") + bulut(420, 80, .7) + bulut(930, 120, .95) + yol("M-10 520Q200 440 460 500T900 490T1400 470T1810 500V612H-10z", "#a8c4a0", "#7f9f78", 3)
s += dik(0, q, W, 76, "#c7cdd1", c="none", k=0) + cizgi(0, q, W, q, K, 3) + dik(0, 676, W, 30, "#8f9aa3", 0, k=4) + "".join(dik(80 + i * 230, 688, 26, 90, "#6b5138", 3) for i in range(8))
s += dik(0, 742, W, 120, "#3f8fc4", c="none", k=0) + "".join(yol(f"M{-60+(j%2)*50} {752+j*30}" + "".join("q25-20 50 0t50 0" for _ in range(20)), c="#d5ecf8" if j != 1 else "#8cc4e6", k=5) for j in range(4))
# bayrak
fx = 200; s += golge(fx, 640, 60) + dik(fx - 44, 622, 88, 18, "#6b7782", 4) + dik(fx - 7, 90, 14, 534, "#dfe5e9", 4) + el(fx, 84, 13, renk="#d2a63c")
by = lambda o: f"C{fx+90} {o-34} {fx+170} {o+40} {fx+260} {o+2}S{fx+320} {o-18} {fx+350} {o-2}"
s += yol(f"M{fx+7} 108{by(108)}L{fx+344} 262C{fx+310} 250 {fx+290} 252 {fx+255} 266S{fx+90} 232 {fx+7} 268z", "#f0932b", k=4) + yol(f"M{fx+7} 162C{fx+90} 128 {fx+170} 200 {fx+260} 166S{fx+320} 146 {fx+348} 158L{fx+346} 210C{fx+320} 198 {fx+290} 206 {fx+260} 218S{fx+90} 180 {fx+7} 214z", "#fff", k=2.5)
# rüzgâr çorabı
wx = 670; s += golge(wx, 640, 46) + dik(wx - 34, 624, 68, 16, "#6b7782", 4) + dik(wx - 5, 296, 10, 330, "#8b98a4", 3); n = 5; a0 = 46; L = 250
for i in range(n):
    x1, x2 = wx + 14 + L * i / n, wx + 14 + L * (i + 1) / n; h1, h2 = a0 - 26 * i / n, a0 - 26 * (i + 1) / n; y1, y2 = 332 + 3 * i, 332 + 3 * (i + 1)
    s += cokgen([(x1, y1 - h1), (x2, y2 - h2), (x2, y2 + h2), (x1, y1 + h1)], "#e53935" if i % 2 == 0 else "#ffffff", k=3.5)
s += el(wx + 14, 332, 13, a0, "#a92a26", k=4) + cizgi(wx, 300, wx + 14, 288, K, 3) + cizgi(wx, 364, wx + 14, 376, K, 3) + cizgi(wx + 40, 306, wx + 240, 330, "#fff", 5, op=.4)
# fabrika
s += yol("M1010 626V470L1074 430V470L1138 430V470L1202 430V470H1300V626z", "#c98a6a", k=5) + "".join(dik(1032 + i * 64, 500, 36, 42, "#cfe6f3", 2) for i in range(4)) + dik(1108, 562, 60, 64, "#6b4a32", 2) + yol("M1238 470L1246 236H1282L1290 470z", "#b5604a", k=5) + dik(1240, 226, 48, 18, "#8f4636", 3) + yol("M1244 296H1284L1285 326H1243z", "#fff", k=3)
sm = "M1250 224C1246 190 1262 168 1290 160C1300 128 1346 118 1370 134C1400 100 1452 104 1470 128C1510 98 1570 108 1580 136C1630 112 1690 124 1700 146C1740 130 1810 140 1830 160V222C1790 238 1740 224 1720 214C1680 236 1620 224 1604 206C1560 226 1500 218 1486 200C1440 222 1390 212 1374 196C1336 200 1300 206 1280 224z"
s += yol(sm, "#a9b2b9", "#75828c", 4) + yol("M1320 172Q1350 152 1380 168M1430 158Q1470 138 1500 160M1560 168Q1600 146 1640 168M1690 186Q1730 164 1770 182", c="#8b969f", k=5)
# kavak: gövde altta düz, tepe sağa eğik
s += golge(1540, 640, 70) + yol("M1524 632C1528 540 1530 470 1544 400C1552 360 1570 330 1600 306L1606 316C1580 344 1566 380 1562 420C1552 490 1552 560 1558 632z", "#7a5436", k=4)
s += yol("M1534 574C1488 540 1488 470 1504 410C1518 350 1560 306 1616 284C1650 272 1694 276 1716 290C1690 296 1676 310 1664 326C1682 324 1692 328 1698 334C1660 346 1638 380 1626 420C1614 480 1606 545 1566 576C1556 584 1544 582 1534 574z", "#5b9a4b", k=4)
s += yol("M1524 540Q1520 480 1536 430M1552 560Q1556 480 1576 420M1586 520Q1590 460 1608 400M1560 390Q1590 340 1640 316M1600 372Q1624 336 1656 322M1532 400Q1552 350 1590 324", c="#3f7a34", k=4) + "".join(yaprak(x, yy, 26, d_) for x, yy, d_ in ((1712, 380, 84), (1750, 330, 100), (1690, 450, 96)))
# bağlı tekne
s += g(yol("M-150-44H150Q134 16 100 20H-108Q-140 10-150-44z", "#2f6f9f", k=5) + yol("M-146-26H146", c="#fff", k=6) + dik(-66, -108, 104, 64, "#f4f7f9", 5, k=4) + dik(-52, -96, 32, 28, "#a9d3ea", 3) + dik(-8, -96, 32, 28, "#a9d3ea", 3) + dik(-76, -118, 124, 12, "#d9483b", 3), 1010, 800, .82) + yol("M870 806q30-16 60 0t60 0t60 0t60 0t60 0", c="#d5ecf8", k=6)
R["P19"] = (W, H, s)
bas(__file__, R)
