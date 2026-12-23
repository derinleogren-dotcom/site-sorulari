"""FB.5.3.2 Hücreden organizmaya, ikinci grup: P05 P28 P40 P47 P56 P64"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
S = al("FB.6.3.6", "parca.py"); R = {}
# ---- sindirim organları; insan() ile aynı yerel koordinat (x orta 0)
def yemekborusu(): return kn("M2 126C4 180-2 240 6 300Q10 318 20 324", "#e58a7a", 11, 2.5) + yol("M0 150V290", c="#fff", k=3, op=.4)
def mide():
    d, u = grad("#f4a79a", "#d96a5e", "r", "#e98679"); m = "M12 318C20 300 40 306 58 318C80 334 78 372 52 386C32 396 4 396-12 384C-20 378-14 368-4 370C14 374 24 362 20 344C18 332 8 328 12 318z"; return d + yol(m, u, K, 3) + yol("M44 326Q62 346 46 368M32 330Q46 350 30 372", c="#b04a40", k=2.2, op=.7)
def karaciger(): return yol("M-70 316C-62 290-10 288 16 300C28 306 20 322 4 330C-10 340-20 366-46 372C-70 376-78 344-70 316z", "#a8513e", K, 3) + yol("M-10 294Q-14 318-6 334", c="#7c3426", k=2.5) + yol("M-60 316Q-48 302-28 300", c="#fff", k=4, op=.4)
def ince():
    p = "M-10 392C-30 400-36 412-20 416H22C38 418 38 432 22 432H-22C-38 434-38 448-22 448H22C38 450 38 464 22 464H-18C-32 466-32 478-18 480H10"; return kn(p, "#f2a98a", 12, 2.2) + yol(p, c="#fff", k=3, op=.35)
def kalin():
    p = "M-26 482C-56 488-58 470-55 450V412C-56 394-44 392-30 396C-10 402 14 402 32 394C50 390 58 398 56 414V470C56 494 34 490 22 498C8 506 4 514 3 532"; return kn(p, "#c9788c", 17, 2.5) + f'<path d="{p}" fill="none" stroke="#8f4a60" stroke-width="17" stroke-dasharray="2.5 13" opacity=".75"/>' + yol(p, c="#fff", k=3, op=.3)
def agiz(): return el(0, 114, 17, 8, "#c9504b", K, 2.5) + yol("M-13 112Q0 108 13 112", "#fff", K, 1.8)
def p05():
    W, H = 1500, 1010; s = duvar(W, H, "#fbfaf4"); b = 1.72; X, Y = 700, 20
    yuz = "".join(el(t * 20, 72, 5, 6, "#7b8791", "none", 0) for t in (-1, 1)) + yol("M-2 80q-6 14 4 16", c="#7b8791", k=3)
    s += g(S.insan("#dfe4e8", "#8b98a4", 3) + yuz + yemekborusu() + ince() + kalin() + karaciger() + mide() + agiz(), X, Y, b)
    s += dik(0, 985, W, 40, "#fbfaf4", c="none", k=0)
    x = 1130; y1, y2 = Y + 104 * b, Y + 536 * b; s += yol(f"M{x-34} {y1:.0f}H{x}V{y2:.0f}H{x-34}M{x} {(y1+y2)/2:.0f}H{x+50}", c="#1f2933", k=6) + sem("ucgen", x + 100, (y1 + y2) / 2 + 4, 36)
    s += isaret("yildiz", 1010, 470, X + 60 * b, Y + 352 * b, b=36, renk="#1f2933")
    return W, H, s
R["P05"] = p05()
def tacyaprak(r1, r2, c="#e03a2c"): return yol(f"M0 0C{-r2*.5} {-r1*.1} {-r2*1.05} {-r1*.7} {-r2*.62} {-r1}Q{-r2*.3} {-r1*1.1} 0 {-r1*.98}Q{r2*.36} {-r1*1.12} {r2*.64} {-r1*.98}C{r2*1.05} {-r1*.7} {r2*.5} {-r1*.1} 0 0z", c, K, 3.5) + "".join(yol(f"M0 {-r1*.18}Q{a*.5} {-r1*.6} {a} {-r1*.88}", c="#a8201a", k=2.2, op=.7) for a in (-r2 * .5, -r2 * .22, r2 * .08, r2 * .36))
def gelincik(b=1): return g("".join(g(tacyaprak(120, 104, c), 0, 0, 1, a) for a, c in ((0, "#d1301f"), (180, "#d1301f"), (92, "#ea4a38"), (268, "#ea4a38"))) + "".join(g(yol("M0 0C-12-14-14-32 0-44C14-32 12-14 0 0z", "#2a1a22", "none", 0, .85), 0, 0, 1, a) for a in (0, 90, 180, 270)) + "".join(cizgi(20 * math.cos(t), 20 * math.sin(t), 40 * math.cos(t), 40 * math.sin(t), "#1f1720", 2.5) + el(43 * math.cos(t), 43 * math.sin(t), 4.5, renk="#1f1720", c="none", k=0) for t in (i * math.pi / 9 for i in range(18))) + el(0, 0, 21, renk="#8fbf6a", k=3) + "".join(cizgi(0, 0, 17 * math.cos(t), 17 * math.sin(t), "#3f6a34", 2.5) for t in (i * math.pi / 4 for i in range(8))), 0, 0, b)
def gyaprak(L=190):
    P = [(0, 0), (12, -.12), (52, -.2), (20, -.3), (64, -.42), (24, -.5), (58, -.64), (18, -.7), (34, -.84), (0, -1)]
    Q = [(x, y * L) for x, y in P] + [(-x, y * L) for x, y in reversed(P[1:-1])]; return yol(yum(Q, t=.1), "#6aa85a", "#2f6a34", 3.5) + yol(f"M0 0V{-L*.92}" + "".join(f"M0 {-L*v}L{t*w} {-L*(v+.12)}" for v, w in ((.08, 38), (.3, 46), (.52, 42)) for t in (-1, 1)), c="#2f6a34", k=3)
def p28():
    W, H = 1700, 980; q = random.Random(5); s = dik(0, 0, W, H, "#b98457", c="none", k=0) + "".join(yol(f"M0 {y}Q{W/3} {y+q.randint(-12,12)} {W/2} {y}T{W} {y}", c="#a06f42", k=3) for y in range(30, H, 54)) + dik(66, 48, 1590, 900, "#000", 4, "none", 0, .2) + dik(52, 34, 1590, 900, "#fffdf5", 4, k=4) + "".join(el(q.randint(70, 1620), q.randint(50, 920), q.uniform(1, 2.5), renk="#d9cfb4", c="none", k=0) for _ in range(160))
    # ayrılmış parçalar: kök, gövde, yapraklar, çiçek
    s += g(kn("M0 0C-6 60 8 130-2 250", "#e6d3a4", 24, 4, "#8a6a3a") + kok(0, 60, 240, 7, 110, 3, k=7), 220, 330) + el(220, 330, 15, 8, "#f3e6cc", "#8a6a3a", 3)
    s += kn("M430 760C424 600 446 420 436 250", "#6aa85a", 17, 4, "#2f6a34") + "".join(yol(f"M{428+(i%3)*4} {740-i*34}l{-14 if i%2 else 14}-5", c="#2f6a34", k=2) for i in range(14)) + el(430, 762, 11, 6, "#cfe6b8", "#2f6a34", 3)
    s += g(gyaprak(210), 620, 520, 1, -24) + g(gyaprak(230), 700, 800, 1, 6) + g(gyaprak(200), 810, 610, 1, 24) 
    s += g(gelincik(1.05), 1085, 290, 1, 10)
    # bütün bitki
    X = 1400; s += kn(f"M{X} 700C{X-10} 740 {X+6} 790 {X-2} 880", "#e6d3a4", 19, 4, "#8a6a3a") + kok(X, 712, 180, 7, 96, 4, k=6) + kn(f"M{X} 716C{X-12} 600 {X+14} 420 {X+2} 250", "#6aa85a", 15, 4, "#2f6a34") + g(gyaprak(200), X - 4, 690, 1, -58) + g(gyaprak(210), X, 610, 1, 54) + g(gyaprak(170), X + 2, 500, 1, -46) + g(gelincik(1), X + 2, 210, 1, 14)
    return W, H, s
R["P28"] = p28()
def akciger(x, y, b=1):
    d, u = grad("#f6b8b4", "#d9777a", "r", "#ec9a99"); s = ""
    for t in (-1, 1): s += f'<g transform="scale({t},1)">' + yol("M26-70C44-130 92-150 122-96C156-34 168 60 150 120C140 146 92 122 " + ("50 116C30 112 34 80 36 50C40 20 22 6 26-70z" if t > 0 else "52 126C30 124 28 70 26 30z"), u, K, 4) + (yol("M36 40Q90 0 152 40", c="#a84a50", k=4) if t > 0 else yol("M30 0Q90-30 148 0M30 60Q80 40 156 72", c="#a84a50", k=4)) + '</g>'
    br = "M0-60Q30-44 56-20M56-20Q86-14 104 14M56-20Q70 16 84 56M56-20Q64-50 88-72"; s += "".join(f'<g transform="scale({t},1)">' + kn(br, "#f3ead2", 7, 2.5) + '</g>' for t in (-1, 1)) + dik(-17, -190, 34, 134, "#f3ead2", 10, k=4) + "".join(yol(f"M-15 {v}Q0 {v+7} 15 {v}", c="#b9a272", k=4) for v in range(-176, -64, 18))
    return d + g(s, x, y, b)
def goz(x, y, b=1):
    d, u = grad("#ffffff", "#cfd8de", "r", "#f3f6f8"); s = kn("M118 14Q180 34 250 30", "#f0d59a", 34, 4) + d
    s += "".join(kn(p, "#c9504b", 30, 4) + yol(p, c="#8f2a28", k=3, op=.6) for p in ("M-20-110Q80-150 200-70", "M-20 112Q80 156 200 96")) + el(0, 0, 128, renk=u, k=5) + yol("M-84-46Q-10-60 150-12L156 26Q0 36-70 36z", "#d9645c", K, 4) + "".join(yol(p, c="#8f2a28", k=2.5, op=.6) for p in ("M-70-30Q20-40 150 0", "M-70-8Q20-14 152 10", "M-64 16Q20 12 152 18"))
    s += "".join(yol(p, c="#d9544a", k=2.2) for p in ("M20-122q-10 30-40 44M60-108q-6 20-30 34", "M30 120q-14-30-44-40M70 104q-10-18-34-26")) + yol("M-104-74Q-172 0-104 74Q-126 0-104-74z", "#dff0f7", K, 4, .95) + yol("M-108-60Q-80 0-108 60Q-128 0-108-60z", "#4a7f5c", K, 4) + yol("M-116-26Q-100 0-116 26Q-126 0-116-26z", "#16191d", K, 2) + yol("M-134-24Q-142-6-138 10", c="#fff", k=6)
    return g(s, x, y, b)
def p40():
    w, h = 440, 430; c = ""; q = random.Random(4); n = 5; G = [[(18 + (w - 36) * i / n + (0 if i in (0, n) else q.uniform(-14, 14)), 18 + (h - 36) * j / n + (0 if j in (0, n) else q.uniform(-13, 13))) for i in range(n + 1)] for j in range(n + 1)]
    for j in range(n):
        for i in range(n):
            P = [G[j][i], ((G[j][i][0] + G[j][i + 1][0]) / 2, (G[j][i][1] + G[j][i + 1][1]) / 2 + (7 if (i + j) % 2 else -7) * (j > 0)), G[j][i + 1], G[j + 1][i + 1], ((G[j + 1][i][0] + G[j + 1][i + 1][0]) / 2, (G[j + 1][i][1] + G[j + 1][i + 1][1]) / 2 + (7 if (i + j + 1) % 2 else -7) * (j < n - 1)), G[j + 1][i]]
            P = [(round(a, 1), round(b, 1)) for a, b in P]; X, Y = sum(a for a, _ in P) / 6, sum(b for _, b in P) / 6; c += cokgen(P, "#f9d7cf", "#b0605a", 5) + "".join(el(round(X + q.uniform(-26, 26)), round(Y + q.uniform(-24, 24)), 2, renk="#d98f86", c="none", k=0) for _ in range(9)) + el(round(X), round(Y), 13, 12, "#8e63b5", "#5f3a86", 3)
    return paneller([duvar(w, h, "#ffffff") + o for o in (S.beyin_yan(214, 200, 1.75), akciger(220, 246, 1.18), c, goz(180, 215, 1.05))], w, h)
R["P40"] = p40()
def p47():
    w, h = 520, 720; L = []; s = dik(0, 0, 1680, 800, "#dfe8ec", c="none", k=0); W, H = 1680, 800
    for i, o in enumerate((yemekborusu(), mide(), ince() + kalin())):
        X = 290 + i * 550; T = f"M{X-240} 60H{X+240}Q{X+256} 60 {X+256} 76V724Q{X+256} 740 {X+240} 740H{X-240}Q{X-256} 740 {X-256} 724V76Q{X-256} 60 {X-240} 60z"
        s += yol(T, "#000", "none", 0, .13, 'transform="translate(10,12)"') + yol(T, "#fbfeff", k=4.5, op=.97) + kirpyol(T, g(S.insan("#eef2f4", "#a9b5be", 3) + o, X, -4 , 1.28)) + yol(T, k=4.5) + "".join(el(X + a, 100, 21, renk="#dfe8ec", k=4) for a in (-190, 190)) + yol(f"M{X-226} 700L{X-120} 560M{X-226} 660L{X-160} 572", c="#fff", k=9, op=.9)
    return W, H, s
R["P47"] = p47()
def p56():
    W, H = 1500, 1000; s = dik(0, 0, W, H, "#dcb27a", c="none", k=0) + "".join(cizgi(0, y, W, y, "#c4955a", 2.5) for y in range(0, H, 40)) + yol(f"M60 60H{W-60}V{H-60}H60z", c="#fff", k=8, op=.85) + yol(f"M60 300H260V700H60M{W-60} 300H{W-260}V700H{W-60}", c="#3f7fb5", k=8, op=.6)
    X, Y = 750, 500; ip_ = yum([(380, 150), (750, 100), (1120, 150), (1235, 420), (1080, 780), (750, 900), (420, 780), (265, 420)]); s += yol(ip_, c="#000", k=16, op=.14, ek='transform="translate(5,9)"') + yol(ip_, c=K, k=19) + yol(ip_, c="#fffdf5", k=13) + yol(ip_, c="#b9b09a", k=13, op=.8, ek='stroke-dasharray="3 12"')
    sac = ["#5a3a22", "#2f2620", "#8a5a2c", "#3f2a1c"]; r = 122
    for k_, (cx, cy, u) in enumerate(((490, 370, "#d9443a"), (1010, 370, "#3f7fd0"), (750, 660, "#f2c02e"))):
        for i in range(4):
            a = i * 90 + 45 * (k_ == 2) + (0 if k_ != 2 else 0); t = math.radians(a); s += g(cocuk_ust(u, sac[(i + k_) % 4], (i + k_) % 2 == 1, "acik", .88), round(cx + r * math.cos(t), 1), round(cy + r * math.sin(t), 1), 1, a + 180)
    return W, H, s
R["P56"] = p56()
def p64():
    W, H = 1700, 820; s = duvar(W, H, "#f4f6ef"); kb = "#f0c39c"
    # kolun dış biçimi: omuz solda, dirsek ~x=1010, el bileği sağ üstte
    kol = "M-20 250C160 190 380 200 560 230C720 256 860 300 960 330C1060 330 1180 290 1300 236C1440 176 1560 130 1720 90V290C1580 330 1440 400 1310 470C1200 530 1100 590 1010 600C900 610 760 570 600 560C380 548 160 600-20 610z"
    s += yol(kol, "#000", "none", 0, .1, 'transform="translate(8,18)"') + yol(kol, kb, "#8a5a3a", 6)
    ac = "M470 214C560 226 700 250 800 276C880 300 940 328 1000 330C1090 326 1200 280 1296 238C1330 300 1300 380 1346 450C1240 516 1100 590 1010 598C900 606 740 566 560 556C510 500 540 440 480 380C440 320 500 270 470 214z"
    ic = dik(0, 0, W, H, "#f7e3cf", c="none", k=0)
    # kemikler: pazı kemiği + dirsek + ön kol kemikleri
    dk, uk = grad("#fffdf0", "#e0cf9c"); ic += dk
    ic += yol("M400 392C600 372 780 396 900 412C940 398 990 404 1004 436C1016 470 990 500 960 500C920 504 900 480 880 470C740 448 560 436 400 448z", uk, "#8a7444", 5)
    ic += yol("M1000 540C980 520 1000 486 1036 486C1130 470 1260 400 1420 310L1440 350C1300 430 1150 520 1060 552C1030 562 1010 556 1000 540z", uk, "#8a7444", 5) + yol("M1012 448C1010 420 1046 410 1068 424C1160 400 1290 330 1420 262L1436 296C1300 372 1170 440 1076 470C1040 484 1016 474 1012 448z", uk, "#8a7444", 5)
    # üç başlı (altta) ve iki başlı kas (üstte), kirişler
    dm, um = grad("#e5736a", "#a83232", "y", "#cf4e48"); ic += dm + yol("M380 470C520 476 700 490 800 530C860 556 930 556 1000 540L1006 560C940 588 840 592 760 574C640 548 500 548 380 552z", um, "#6d1c1c", 5)
    ic += yol("M820 372C900 380 990 398 1100 424L1096 440C990 420 900 416 812 404z", "#f4ecd6", "#9a8a62", 4)
    ic += yol("M380 232C480 214 640 236 740 290C790 318 830 352 852 380C860 398 836 408 812 404C700 404 540 380 380 380z", um, "#6d1c1c", 5) + "".join(yol(f"M390 {250+i*22}C520 {238+i*22} 680 {270+i*20} 816 {372+i*5}", c="#8a2424", k=3, op=.65) for i in range(6)) + yol("M430 250C540 240 640 260 720 306", c="#fff", k=9, op=.35) + "".join(yol(f"M400 {490+i*18}C540 {494+i*18} 680 {512+i*18} 780 {548+i*7}", c="#8a2424", k=3, op=.65) for i in range(3))
    s += kirpyol(ac, ic) + yol(ac, c="#8a5a3a", k=6) + yol("M470 214C500 270 440 320 480 380C540 440 510 500 560 556", c="#fbe3cf", k=16) + yol("M1296 238C1330 300 1300 380 1346 450", c="#fbe3cf", k=16) + yol("M480 214C510 270 450 320 490 380C550 440 520 500 570 556M1286 242C1320 304 1290 384 1336 454", c="#b5785a", k=4)
    s += isaret("yildiz", 250, 90, 270, 330, b=36, renk="#1f2933") + isaret("ucgen", 760, 100, 650, 306, b=36, renk="#1f2933") + isaret("daire", 1080, 720, 950, 456, b=34, renk="#1f2933")
    return W, H, s
R["P64"] = p64()
bas(__file__, R)
