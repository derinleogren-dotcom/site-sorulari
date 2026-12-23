"""FB.6.3.1 Eşeyli ve eşeysiz üreme, ikinci grup: P03 P05 P10 P15 P19 P20 P26 P30 P38 P43 P53 P58 P61"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
E = al("FB.6.3.1"); eg = E.eg; R = {}
def su(w, h, a="#cfeaf5", b="#8fcbe6"): d, u = grad(a, b); return d + dik(0, 0, w, h, u, c="none", k=0)
def dalyap(x, y, h, n=5, l=90, wy=26, egim=0, c="#6fa84e", govde="#8a7a44", uc=True):  # yapraklı dal; dibi (x,y)
    s = kn(f"M{x} {y}Q{x+egim*.3:.0f} {y-h*.5:.0f} {x+egim} {y-h}", govde, 8, 2.5)
    for i in range(n):
        f = .3 + .66 * i / max(1, n - 1); a = x + egim * f * f; s += yp_(a, y - h * f, l * (1 - .35 * f + .1), wy, (-1 if i % 2 else 1) * (62 - 18 * f), c)
    return s + (yp_(x + egim, y - h, l * .7, wy * .9, 4, c) if uc else "")
def planarya(x, y, L, don=0, bas=True, kuy=True, k=4):
    a = L / 2; b = L * .13; s = f"M{-a} 0" + (f"Q{-a*.6:.0f} {-b} {a*.35:.0f} {-b}" if kuy else f"L{-a} {-b}H{a*.35:.0f}") + (f"L{a*.55:.0f} {-b*2.1:.0f}Q{a:.0f} {-b*.8:.0f} {a} 0Q{a} {b*.8:.0f} {a*.55:.0f} {b*2.1:.0f}L{a*.35:.0f} {b}" if bas else f"H{a}V{b}H{a*.35:.0f}") + (f"Q{-a*.6:.0f} {b} {-a} 0z" if kuy else f"H{-a}z")
    s = yol(s, "#a5764a", "#5b3b20", k) + cizgi(-a * .8 if kuy else -a, 0, a * .5 if bas else a, 0, "#7d5230", 3)
    if bas: s += "".join(el(a * .66, t * b * .55, b * .36, b * .3, "#fff", "none", 0) + el(a * .7, t * b * .42, b * .2, renk="#222", c="none", k=0) for t in (-1, 1))
    return g(s, x, y, 1, don)
def p03():
    w, h = 560, 640; a = su(w, h) + "".join(yol(f"M{x} {y}q18-9 36 0", c="#fff", k=3, op=.7) for x, y in ((40, 70), (430, 110), (60, 300), (470, 420)))
    a += kn("M150 660Q170 420 140 240T170 -20", "#4f9047", 16, 3) + "".join(yp_(150 + (6 if y % 2 else -4), y, 120, 34, t * 66, "#69ad58") for y, t in ((560, 1), (520, -1), (380, -1), (180, 1), (130, -1)))
    a += E.hidra(158, 470, 215, 1.05, 2, w=40, don=58) + g(E.hidra(0, 0, 96, .62, 5, w=36, don=0), 272, 394, 1.0, 8)
    d, u = grad("#ffffff", "#dfeef5", "r"); b = duvar(w, h, "#efe6d4") + d + el(284, 328, 268, 290, "#000", "none", 0, .1) + el(280, 320, 262, 284, "#f3fafd", k=5) + el(280, 320, 236, 258, u, c="#a9c4d2", k=3)
    b += planarya(150, 214, 116, 0, False, True) + g(planarya(0, 0, 96, 0, False, False), 280, 214) + planarya(410, 214, 116, 0, True, False) + "".join(cizgi(x, 158, x, 270, "#c0563f", 4, "9 9") for x in (219, 343))
    b += cizgi(80, 316, 480, 316, "#c4d8e2", 3) + "".join(planarya(x, y, 130, d_) for x, y, d_ in ((158, 410, -12), (396, 396, 10), (276, 490, -4)))
    c = masa(w, h, 520, "#d3a070", "#f4ecdc") + golge(280, 586, 150)
    c += dalyap(280, 500, 430, 8, 140, 28, 16)
    c += bardak(280, 584, 210, 250, .78) + kn("M280 500V440", "#8a7a44", 8, 2.5) + "".join(kokk(280 + i * 3, 470, 80 + (i % 2) * 18, i * 17) for i in (-3, -2, -1, 1, 2, 3))
    return paneller([a, b, c], w, h)
def kokk(x, y, l, dx): return kn(f"M{x} {y}Q{x+dx*.3:.0f} {y+l*.5:.0f} {x+dx} {y+l}", "#fffaf0", 5, 1.8, "#a08a62") + yol(f"M{x+dx*.35:.0f} {y+l*.5:.0f}q{10 if dx>0 else -10} 8 {16 if dx>0 else -16} 20", c="#a08a62", k=2)
R["P03"] = p03()
def cilek(x, y, b=1, n=7, t=1):  # yapraklı çilek bitkisi
    s = ""; A = [-74, 74, -48, 50, -22, 24, 0][:n] if n > 4 else [-52, 50, 0, 24][:n]
    for i, a in enumerate(A):
        L = 150 * (1 - .18 * (abs(a) > 60)); r = math.radians(a); X, Y = L * math.sin(r), -L * math.cos(r); s += kn(f"M0 0Q{X*.3:.0f} {Y*.7:.0f} {X:.0f} {Y:.0f}", "#8bb35f", 6, 2) + "".join(yp_(X, Y, 56, 42, a + k_, ("#5fa653", "#529447")[i % 2], dis=6) for k_ in (-62, 62, 0))
    return g(s, x, y, b)
def p05():
    w, h, z = 860, 640, 400; L = []
    for i in (0, 1):
        s = gok(w, h, z, "#bfe3f5", "#f0f8ee", "#7a5438") + yol(f"M0 {z-30}Q220 {z-70} 430 {z-36}T{w} {z-44}V{z}H0z", "#a9cf8a", "none", 0) + toprak(0, z, w, h, 3) + dik(0, z - 6, w, 16, "#8cbf6a", c="none", k=0) + cizgi(0, z, w, z, "#4f7f3a", 3)
        s += kok(210, z + 6, 170, 8, 110, 2) + (kok(660, z + 6, 74, 5, 40, 5) if not i else kok(690, z + 6, 150, 7, 86, 5))
        s += cilek(210, z, 1.06) + (cilek(660, z, .6, 4) if not i else cilek(690, z, .96, 6))
        if not i: s += kn(f"M226 {z-10}Q440 {z-64} 648 {z-6}", "#c0704a", 9, 2.5)
        else: s += kn(f"M226 {z-10}Q330 {z-46} 402 {z-34}", "#c0704a", 9, 2.5) + kn(f"M484 {z-34}Q580 {z-34} 678 {z-6}", "#b98a5c", 9, 2.5) + makas(446, z + 70, .62, 0)
        L.append(s)
    return paneller(L, w, h)
R["P05"] = p05()
HM = ("#a5d67a", "#4f8f36", "#77b64f")
def hamur(x, y, r, t=1): d, u = grad(HM[0], HM[1], "r", HM[2]); return d + yol(leke(x, y, r, r, t, 12, .035), u, "#2f5f22", 4) + yol(f"M{x-r*.55:.0f} {y-r*.4:.0f}Q{x-r*.35:.0f} {y-r*.7:.0f} {x:.0f} {y-r*.72:.0f}", c="#fff", k=6, op=.5)
def p10():
    w, h = 560, 540; L = []
    for i in range(3):
        s = masa(w, h, 250, "#eef1f3", "#dfe9ee") + el(300, 474, 170, 20, "#000", "none", 0, .13)
        if i == 0: s += hamur(352, 236, 34, 5) + hamur(290, 340, 134)
        elif i == 1: s += hamur(414, 212, 64, 5) + hamur(290, 340, 132) + yol("M352 262Q366 236 390 252Q392 280 380 292Q360 300 346 288z", HM[2], "none", 0)
        else: s += hamur(210, 340, 130) + el(446, 474, 76, 12, "#000", "none", 0, .13) + hamur(446, 402, 70, 5)
        # iki el: solda destekler, sağda çıkıntıyı biçimlendirir
        s += (tutel(154, 372, 172, 1, "#e58a4c") if i < 2 else tutel(76, 392, 172, .9, "#e58a4c")) + (tutel(392, 216, -30, 1, "#e58a4c") if i == 0 else tutel(478, 200, -30, 1, "#e58a4c") if i == 1 else tutel(520, 384, -6, .9, "#e58a4c")); L.append(s)
    return paneller(L, w, h)
R["P10"] = p10()
def yildizb(x, y, L, don=0):  # denizyıldızı; L beş kol uzunluğu
    P = []
    for i, l in enumerate(L):
        a = math.radians(-90 + i * 72)
        for f, o in ((40, -36), (l * .62, -13), (l, -4), (l, 4), (l * .62, 13)): P.append((f * math.cos(a + math.radians(o * (1 if f == 40 else 60 / max(60, l)))), f * math.sin(a + math.radians(o * (1 if f == 40 else 60 / max(60, l))))))
    s = eg(P, "#f08a3c", "#a34a14", 5)
    for i, l in enumerate(L):
        a = math.radians(-90 + i * 72); s += "".join(el(d_ * math.cos(a), d_ * math.sin(a), 5.5 - d_ / 60, renk="#ffd0a0", c="#a34a14", k=1.5) for d_ in range(16, int(l * .85), 21))
    return g(s, x, y, 1, don)
def p15():
    w, h = 860, 580; q = random.Random(3); a = gok(w, h, 300, "#bfe3f5", "#f3f9ec", "#b9ada0") + agac(760, 300, 190)
    for r_ in range(4):
        y = 300 + r_ * 72; x = -30 - (r_ % 2) * 60
        while x < w: b_ = q.randint(120, 180); a += dik(x, y, b_, 72, q.choice(["#c4b8a8", "#b5a898", "#cfc5b6"]), 14, "#7d7266", 4); x += b_
    # kertenkele: baş solda; yenilenen kuyruk ucu açık renkli
    Y = 262; ye, ko = "#7a9a4a", "#3f5526"
    a += golge(430, 304, 280, .2) + kn(f"M560 {Y+4}C650 {Y+6} 700 {Y+44} 790 {Y+20}", "#b9cf8f", 17, 3.5, ko) + yol(f"M520 {Y-24}C600 {Y-20} 650 {Y+4} 690 {Y+17}L684 {Y+32}C630 {Y+26} 580 {Y+28} 520 {Y+28}z", ye, ko, 4) + "".join(kn(p, ye, 17, 3.5, ko) for p in (f"M330 {Y+10}L300 {Y+34}L332 {Y+44}", f"M500 {Y+10}L540 {Y+30}L506 {Y+44}"))
    a += eg([(150, Y - 18), (176, Y - 40), (230, Y - 46), (276, Y - 34), (350, Y - 46), (450, Y - 46), (530, Y - 26), (556, Y + 4), (520, Y + 28), (430, Y + 34), (330, Y + 30), (262, Y + 8), (200, Y + 8), (160, Y)], ye, ko, 4) + "".join(el(x, y, 6, 5, "#4f6b2c", "none", 0) for x, y in ((300, Y - 26), (340, Y - 34), (380, Y - 24), (420, Y - 36), (460, Y - 26), (500, Y - 24), (550, Y - 8), (590, Y - 2), (630, Y + 10), (360, Y - 8), (440, Y - 10))) + el(202, Y - 28, 9, renk="#f2d24c", c=ko, k=3) + el(202, Y - 28, 4, renk="#111", c="none", k=0) + yol(f"M156 {Y-8}Q190 {Y-2} 226 {Y-10}", c=ko, k=3) + "".join(kn(p, "#8bab58", 18, 3.5, ko) for p in (f"M300 {Y+14}L262 {Y+36}L286 {Y+50}", f"M476 {Y+18}L520 {Y+40}L480 {Y+54}")) + "".join(yol(f"M{x} {Y+50}l-16 8M{x} {Y+50}l0 12M{x} {Y+50}l14 8", c=ko, k=5) for x in (284, 482))
    b = su(w, h, "#9ad6ec", "#3f94bf") + yol("M0 250Q200 210 430 246T860 230V580H0z", "#ecd8a8", "#b99a5c", 4) + "".join(el(q.randint(0, w), q.randint(270, h), q.uniform(2, 5), renk=q.choice(["#cfb47c", "#fff3d0", "#b99a5c"]), c="none", k=0) for _ in range(220)) + "".join(kn(f"M{x} 262q{t*22}-50 0-100t{t*10}-{h_}", "#4f9d6a", 11, 2.5) for x, t, h_ in ((60, 1, 60), (100, -1, 30), (800, 1, 70))) + "".join(el(x, y, r, renk="#dff4fb", c="#fff", k=2, op=.6) for x, y, r in ((420, 60, 10), (440, 100, 7), (404, 130, 5)))
    b += el(232, 420, 160, 60, "#000", "none", 0, .1) + yildizb(230, 390, (160, 160, 66, 160, 160), 8) + el(636, 430, 130, 50, "#000", "none", 0, .1) + yildizb(630, 420, (170, 62, 62, 62, 62), -14)
    return paneller([a, b], w, h)
R["P15"] = p15()
def kalpy(x, y, l, don, c="#5fa653"): return g(yol(f"M0 0C{-l*.75:.0f} {l*.1:.0f} {-l*.6:.0f} {-l*.7:.0f} 0 {-l}C{l*.6:.0f} {-l*.7:.0f} {l*.75:.0f} {l*.1:.0f} 0 0z", c, "#2f6b2a", 3) + yol(f"M0 0V{-l*.8:.0f}M0 {-l*.2:.0f}L{-l*.3:.0f} {-l*.45:.0f}M0 {-l*.2:.0f}L{l*.3:.0f} {-l*.45:.0f}", c="#2f6b2a", k=2, op=.6), x, y, 1, don)
def mor(x, y, b=1, n=3):
    s = saksi(0, 0, 118, 96); s += "".join(kn(f"M0 -92Q{a*.3:.0f} {-150} {a} {-h_}", "#6fa84e", 7, 2.2) for a, h_ in ((-58, 214), (58, 210), (0, 262))[:n]) + "".join(kalpy(x_, y_, 62, d_, c) for x_, y_, d_, c in ((-6, -98, -78, "#529447"), (6, -98, 78, "#529447"), (-14, -124, -40, "#5fa653"), (14, -122, 42, "#5fa653"), (0, -160, -66, "#6cb45e"), (0, -168, 62, "#6cb45e")))
    return g(s + "".join(cic(a, -h_, 36, "#5a2a8c", 5, "#f2c53d", "#ffffff", a) for a, h_ in ((-58, 218), (58, 214), (0, 268))[:n]), x, y, b)
def p19():
    W, H = 1900, 860; s = dik(0, 0, W, H, "#e2f1ee", c="none", k=0) + "".join(cizgi(x, 0, x, 560, "#a9c4c0", 7) for x in range(60, W, 230)) + "".join(cizgi(0, y, W, y, "#a9c4c0", 7) for y in (60, 300)) + yol("M0 560Q300 470 700 520T1400 490T1900 520V560H0z", "#c4dfae", "none", 0) + dik(0, 560, W, 300, "#c9bba4", c="none", k=0) + cizgi(0, 560, W, 560, K, 3)
    s += dik(50, 640, 370, 26, "#a8744a", 4, k=5) + "".join(dik(x, 666, 22, 194, "#8a5c38", 2, k=4) for x in (80, 370)) + mor(235, 640, 1.55)
    s += dik(560, 640, 1290, 26, "#c08a57", 4, k=5) + "".join(dik(x, 666, 24, 194, "#8a5c38", 2, k=4) for x in (600, 1180, 1780)) + "".join(mor(660 + i * 216, 640, .98) for i in range(6))
    return W, H, s
R["P19"] = p19()
def yavrub(x, y, b=1, don=0, yer=False): return g("".join(yol(f"M{i*3} 0q{i*4} 12 {i*6} {26+abs(i)*2}", c="#b98a6a" if not yer else "#f3e6cc", k=2.5) for i in (-2, -1, 0, 1, 2)) + "".join(yol(f"M0 0C{t*8} -22 {t*40} -26 {t*40} -8C{t*38} 6 {t*12} 6 0 0z", "#8fc76a", "#3f7a3a", 3) for t in (-1, 1)) + el(0, -4, 6, renk="#6cb45e", c="#3f7a3a", k=2.5), x, y, b, don)
def p20():
    W, H = 1700, 960; s = duvar(W, H, "#f3f0e4") + toprak(0, 760, W, H, 3, "#5d4230") + yol("M0 770Q300 742 700 766T1700 752V800H0z", "#5d4230", "none", 0)
    P = []; n = 9
    # büyük dişli yaprak: sol dipten sağ uca, yatay
    for t in (-1, 1):
        L = []
        for i in range(n):
            f = i / (n - 1); X = 250 + 1130 * f; g_ = 175 * math.sin(math.pi * (.12 + .84 * f)) ** .7; L += [(X, 370 - 60 * math.sin(f * 3) + t * g_), (X + 50, 370 - 60 * math.sin(f * 3) + t * g_ * .84)]
        P.append(L)
    U, A = P; d, u = grad("#8fc76a", "#3f8a45", "y"); s += kn("M-20 470Q120 470 240 392", "#6fa84e", 38, 5) + d + yol("M226 372L" + "L".join(f"{a:.0f} {b:.0f}" for a, b in U) + "L1480 360L" + "L".join(f"{a:.0f} {b:.0f}" for a, b in A[::-1]) + "L226 400z", u, "#2a5f30", 7, ek='stroke-linejoin="round"') + yol("M236 388Q760 240 1450 360", c="#d4ecb4", k=10) + "".join(yol(f"M{x} {388-(x-236)*.16 if x<800 else 306+(x-800)*.05:.0f}q50 {t*50} 110 {t*84}", c="#c0e09c", k=4, op=.8) for x in range(330, 1260, 130) for t in (-1, 1))
    s += "".join(yavrub(U[i][0] - 16, U[i][1] - 6, .95, -8 + i) for i in range(2, 16, 4)) + "".join(yavrub(A[i][0] - 16, A[i][1] + 12, .95, 0) for i in range(1, 16, 4))
    for x, b_ in ((420, 1.5), (860, 1.9), (1280, 1.65)): s += kok(x, 772, 90 * b_ * .7, 5, 40, x, k=4) + kn(f"M{x} 772V{772-46*b_:.0f}", "#8fc76a", 8, 2.5, "#3f7a3a") + yavrub(x, 772 - 20 * b_, b_ * .9) .replace("#b98a6a", "none") + yavrub(x, 772 - 50 * b_, b_ * .66).replace("#b98a6a", "none")
    return W, H, s
R["P20"] = p20()
def gul(x, y, r, c="#d6336c"): return "".join(el(x + r * .5 * math.cos(a), y + r * .5 * math.sin(a), r * .56, renk=c, c="#7d1238", k=3) for a in [i * math.pi / 3 for i in range(6)]) + el(x, y, r * .62, renk="#e8558a", c="#7d1238", k=3) + yol(f"M{x} {y}m{-r*.36:.0f} 0a{r*.36:.0f} {r*.32:.0f} 0 1 1 {r*.6:.0f} {r*.14:.0f}a{r*.24:.0f} {r*.22:.0f} 0 1 1 {-r*.4:.0f} {-r*.2:.0f}a{r*.13:.0f} {r*.12:.0f} 0 0 1 {r*.22:.0f} {r*.04:.0f}", c="#7d1238", k=3)
def guld(x, y, h, egim=0, n=4, cc=None, l=66):  # gül dalı
    s = kn(f"M{x} {y}Q{x+egim*.2:.0f} {y-h*.6:.0f} {x+egim} {y-h}", "#5f8f3f", 10, 2.8)
    for i in range(n):
        f = .3 + .58 * i / max(1, n - 1); t = -1 if i % 2 else 1; X, Y = x + egim * f * f, y - h * f; s += yol(f"M{X:.0f} {Y+18:.0f}l{-t*14} -5l{t*12} -7z", "#a8553a", "#5b2c1c", 2) + "".join(yp_(X + t * 8 * a, Y - 6, l * b_, l * .56, t * d_, "#4f9440", dis=6) for a, b_, d_ in ((1, 1, 74), (1, .8, 30)))
    return s + (gul(x + egim, y - h, cc) if cc else "")
def p26():
    w, h = 560, 660; g0 = lambda: gok(w, h, 500, "#cfeaf7", "#f6fbee", "#8cbf6a"); a = g0() + "".join(ot(x, 520 + (x * 7) % 120, 20, 3, "#5f9e48", x) for x in range(10, w, 40))
    a += guld(200, 580, 380, -110, 5, 44) + guld(210, 580, 300, -10, 4, 38) + guld(222, 580, 430, 60, 5, 48) + guld(232, 580, 320, 150, 4) + makas(410, 365, .95, -112) + tutel(486, 322, 8, .95, "#e58a4c", 120)
    t_ = masa(w, h, 540, "#d3a070", "#f4ecdc")
    def saksik(x, y, W, H_, t): return yol(f"M{x-W/2-12} {y-H_}H{x+W/2+12}V{y-H_+34}H{x+W/2-2}L{x+W*.36} {y}H{x-W*.36}L{x-W/2+2} {y-H_+34}H{x-W/2-12}z", "#c96f4a", k=4) + yol(f"M{x-W/2+16} {y-H_+16}H{x+W/2-16}L{x+W*.36-14} {y-14}H{x-W*.36+14}z", "#5d3f2a", "#3a2618", 3) + "".join(el(q_.uniform(x - W * .32, x + W * .32), q_.uniform(y - H_ + 26, y - 22), 4, 3, "#93694a", "none", 0) for q_ in [random.Random(t)] for _ in range(40))
    b = t_ + golge(280, 606, 150) + saksik(280, 604, 250, 220, 1) + kok(280, 500, 86, 7, 70, 4) + guld(280, 510, 330, 0, 4, l=74)
    c = masa(w, h, 540, "#d3a070", "#f4ecdc") + golge(280, 616, 180) + guld(270, 420, 190, -86, 3) + guld(290, 420, 200, 92, 3) + guld(280, 420, 300, 4, 5, 48) + yol("M122 386H438V424H424L396 612H164L136 424H122z", "#c96f4a", k=5) + cizgi(136, 424, 424, 424, K, 4)
    return paneller([a, b, c], w, h)
R["P26"] = p26()
def zenc(P, t=1): 
    d, u = grad("#ecd2a0", "#b98f56", "r"); return d + eg(P, u, "#6d4d26", 5) + "".join(yol(p, c="#8a6538", k=3, op=.7) for p in ZC)
ZC = []
def p30():
    global ZC
    W, H = 1700, 900; s = duvar(W, H, "#e9f0ee") + dik(0, 500, W, 400, "#d8c9b4", c="none", k=0) + cizgi(0, 500, W, 500, K, 3) + golge(560, 806, 540, .14) + yol("M70 560H1080L1120 780H30z", "#c08a57", k=5) + yol("M30 780H1120V812H30z", "#96653c", k=5) + "".join(yol(f"M{80-i*8} {600+i*44}Q500 {588+i*46} {1086+i*8} {604+i*44}", c="#a87443", k=3) for i in range(4))
    ZC = [f"M{x} {y}q14 {h} 0 {h*2}" for x, y, h in ((250, 610, 22), (330, 600, 26), (420, 596, 32), (520, 600, 30), (610, 610, 26), (700, 600, 30), (800, 604, 26), (890, 616, 18))] + ["M470 520q30 8 58 0", "M668 508q28 8 52 0"]
    s += "".join(kn(f"M{x} {y}q{a} 40 {a*1.6:.0f} 88", "#f3e6cc", 4, 1.6, "#a98f62") for x, y, a in ((300, 670, -10), (420, 690, 8), (560, 690, -8), (720, 684, 10), (840, 670, 12)))
    s += "".join(yol(f"M{x-15} {y}Q{x-20} {y-h_*.5:.0f} {x+4} {y-h_}Q{x+22} {y-h_*.5:.0f} {x+15} {y}z", "#8fc76a", "#3f7a3a", 4) + yol(f"M{x-10} {y-h_*.3:.0f}Q{x+6} {y-h_*.5:.0f} {x+4} {y-h_*.9:.0f}", c="#3f7a3a", k=3) for x, y, h_ in ((498, 506, 120), (694, 494, 84)))
    s += zenc([(180, 634), (196, 590), (250, 574), (320, 584), (390, 566), (440, 560), (450, 516), (494, 490), (540, 510), (546, 560), (600, 576), (646, 560), (654, 508), (694, 484), (734, 506), (738, 560), (800, 566), (860, 584), (930, 580), (962, 620), (940, 656), (870, 662), (800, 668), (764, 712), (700, 716), (660, 680), (580, 676), (520, 690), (440, 684), (400, 716), (340, 706), (316, 668), (240, 668)])
    X, Y = 1400, 830; s += golge(X, Y, 200) + yol(f"M{X-190} {Y-310}H{X+190}V{Y-262}H{X+176}L{X+138} {Y}H{X-138}L{X-176} {Y-262}H{X-190}z", "#c96f4a", k=5) + yol(f"M{X-164} {Y-288}H{X+164}L{X+120} {Y-20}H{X-120}z", "#5d3f2a", "#3a2618", 4) + "".join(el(random.Random(i).uniform(X - 120, X + 120), random.Random(i + 99).uniform(Y - 270, Y - 34), 5, 4, "#93694a", "none", 0) for i in range(60))
    s += kok(X, Y - 130, 88, 6, 80, 3); ZC = [f"M{X-30} {Y-180}q10 18 0 38", f"M{X+20} {Y-182}q10 20 0 40"]; s += kn(f"M{X+4} {Y-180}C{X-4} {Y-360} {X+14} {Y-500} {X+6} {Y-690}", "#6fa84e", 17, 4, "#3f7a3a") + "".join(yp_(X + 6, Y - 330 - i * 58, 190 - i * 10, 38, (-1 if i % 2 else 1) * (66 - i * 5), "#5fa653") for i in range(6)) + yp_(X + 6, Y - 680, 120, 28, 4, "#7fbf6a")
    s += zenc([(X - 74, Y - 160), (X - 50, Y - 192), (X, Y - 196), (X + 56, Y - 190), (X + 72, Y - 156), (X + 40, Y - 124), (X - 20, Y - 126), (X - 62, Y - 132)])
    return W, H, s
R["P30"] = p30()
def yicek(x, y, r, c): return cic(x, y, r, c, 12, None, w=.36) + cic(x, y, r * .7, c, 10, None, don=16, w=.4) + cic(x, y, r * .42, c, 8, "#f2c53d", don=6, ic=.34, w=.42)
def ybit(x, y, h, c, r=46): return kn(f"M{x} {y}Q{x+8} {y-h*.5:.0f} {x} {y-h}", "#5f8f3f", 9, 2.6) + "".join(yp_(x + 3, y - h * f, 72, 36, t * 62, "#4f9440", dis=5) for f, t in ((.2, 1), (.34, -1), (.5, 1), (.64, -1))) + yicek(x, y - h, r, c)
def yumrular(x, y, n=5): return "".join(g(yol("M0 0C-26 14-30 60-14 96Q-4 120 0 132Q6 118 16 96C30 60 26 14 0 0z", "#d9a86a", "#7a5226", 3.5) + yol("M-8 30Q-14 60-6 90", c="#f3d3a0", k=5), x, y, .9, a) for a in ([-64, 64, -34, 34, 0] if n == 5 else [-40, 36, 0]))
def p38():
    w, h, z = 440, 640, 400; g_ = lambda t: gok(w, h, z, "#cfeaf7", "#f6fbee", "#7a5438") + toprak(0, z, w, h, t) + dik(0, z - 4, w, 14, "#8cbf6a", c="none", k=0) + cizgi(0, z, w, z, "#4f7f3a", 3)
    A = al("FB.6.3.4"); a = g_(1) + ybit(86, z, 250, "#d9342f") + ybit(354, z, 250, "#ffffff") + yol("M134 142Q220 70 306 134", c="#5b4a2a", k=3, ek='stroke-dasharray="4 10"') + g(A.ari(34, 13, 44), 222, 100, .55)
    a += "".join(el(x, y, 8, 5, "#3a2a1a", "#120c06", 1.5) for x, y in ((206, 500), (226, 524), (246, 498))) + g(yol("M-46-34H46V34H-46z", "#fffaf0", k=4) + yol("M-46-34L0-6L46-34", c=K, k=3) + cic(0, 14, 15, "#d9342f", 8, "#f2c53d"), 92, 540, 1, 24) + tutel(238, 476, -40, .8, "#6fa05a", 260)
    b = duvar(w, h, "#f4ecdc") + dik(0, 480, w, 160, "#d3a070", c="none", k=0) + cizgi(0, 480, w, 480, K, 3); 
    for x, t in ((130, -1), (310, 1)): b += kn(f"M{x} 336V270", "#5f8f3f", 13, 3) + yumrular(x, 336, 3) + yp_(x, 290, 60, 30, t * 60, "#4f9440", dis=5) + yicek(x, 200, 44, "#d9342f") + kn(f"M{x} 262V240", "#5f8f3f", 9, 2.6)
    b += cizgi(220, 180, 220, 510, "#c0563f", 4, "10 10") + tutel(66, 392, 150, .8, "#6fa05a") + tutel(374, 392, 30, .8, "#6fa05a")
    c = masa(w, h, 520, "#d3a070", "#f4ecdc") + golge(220, 590, 90) + kn("M222 520Q232 300 220 160", "#5f8f3f", 9, 2.6) + "".join(yp_(225, y, 80, 38, t * 58, "#4f9440", dis=5) for y, t in ((330, 1), (290, -1), (240, 1))) + yicek(220, 140, 48, "#d9342f") + "".join(kokk(221 + i * 3, 486, 66, i * 11) for i in (-3, -2, -1, 1, 2, 3)) + bardak(220, 588, 150, 200, .74)
    e = g_(4) + ybit(110, z, 270, "#d9342f") + kn(f"M112 {z-60}C200 {z-90} 210 {z+66} 268 {z+60}S330 {z-60} 344 {z-120}", "#5f8f3f", 9, 2.6) + kok(262, z + 62, 80, 6, 56, 7) + "".join(yp_(x, y, 60, 30, d_, "#4f9440", dis=5) for x, y, d_ in ((160, z - 66, 10), (338, z - 80, 64), (334, z - 60, -50), (344, z - 116, 6))) + yol(f"M196 {z}Q262 {z-46} 326 {z}z", "#7a5438", "#4c3322", 3)
    return paneller([a, b, c, e], w, h)
R["P38"] = p38()
def sakayik(x, y, b=1, wt=1, renk="#f08a3c"):
    q = random.Random(2); s = ""; 
    for i, a in enumerate(range(-80, 81, 10)):
        r = math.radians(a); L = 104 + 20 * (i % 2); x0 = 56 * wt * math.sin(r); s += kn(f"M{x0:.0f} -112Q{x0+L*.6*math.sin(r)*wt+q.uniform(-10,10):.0f} {-112-L*.5*math.cos(r):.0f} {x0+L*math.sin(r)*wt+q.uniform(-14,14):.0f} {-118-L*math.cos(r):.0f}", ("#ffc28a", "#ffad66")[i % 2], 12, 2.4, "#a34a14")
    d, u = grad("#f9a862", "#c9601c", "x", renk); return g(s + d + yol(f"M{-74*wt} 0Q{-50*wt}-50 {-60*wt}-112Q0-138 {60*wt}-112Q{50*wt}-50 {74*wt} 0Q0 18 {-74*wt} 0z", u, "#a34a14", 5) + "".join(yol(f"M{t*wt}-118Q{t*wt*.8:.0f}-60 {t*wt*1.2:.0f} 0", c="#c9601c", k=3, op=.7) for t in (-34, -12, 12, 34)), x, y, b)
def p43():
    w, h = 580, 600; L = []; q = random.Random(4)
    for i in range(3):
        s = su(w, h, "#8fd0ea", "#2f7fae") + "".join(yol(f"M{x} 0L{x-90} 600H{x-20}L{x+40} 0z", "#fff", "none", 0, .1) for x in (170, 330, 500)) + yol("M-10 610V480Q80 440 190 452Q300 430 400 450Q500 440 590 490V610z", "#7d7f8a", "#3a3f4a", 5) + "".join(el(x, y, a, a * .5, "#9a9ca6", "none", 0, .6) for x, y, a in ((90, 540, 44), (300, 570, 60), (490, 540, 50))) + "".join(el(x, y, r, renk="none", c="#fff", k=2.5, op=.7) for x, y, r in ((60, 200, 9), (80, 160, 6), (520, 120, 8), (500, 80, 5))) + kn("M40 490q-20-60 6-110t-4-90", "#3f8f5a", 12, 2.5) + kn("M540 480q22-60-4-110", "#3f8f5a", 12, 2.5)
        if i == 0: s += sakayik(290, 464, 1.2)
        elif i == 1: s += sakayik(216, 464, 1.0) + sakayik(364, 464, 1.0) + yol("M224 466Q290 380 356 466Q290 486 224 466z", "#f08a3c", "none", 0) + yol("M262 440Q290 396 318 440", c="#a34a14", k=5) + yol("M238 474Q290 486 342 474", c="#a34a14", k=5)
        else: s += sakayik(152, 464, .8) + sakayik(428, 464, .8)
        L.append(s)
    return paneller(L, w, h)
R["P43"] = p43()
def koleus(x, y, b=1):
    s = ""; 
    for a, h_ in ((-70, 200), (70, 190), (0, 270)):
        s += kn(f"M0 0Q{a*.2:.0f} {-h_*.6:.0f} {a} {-h_}", "#a8648a", 8, 2.5)
        for f in (.45, .72, 1):
            X, Y = a * f * f, -h_ * f
            for t in ((-1, 1) if f < 1 else (-1, 1, 0)): L = 96 - 22 * f; s += yp_(X, Y, L, L * .72, t * (68 if f < 1 else 52), "#6cb84f", "#35642a", False, 7) + yp_(X + t * 6, Y - (8 if not t else 3), L * .72, L * .46, t * (68 if f < 1 else 52), "#8b2f78", "none", False) + g(yol(f"M0 0V{-L*.62:.0f}", c="#e58ac8", k=4), X, Y, 1, t * (68 if f < 1 else 52))
    return g(s, x, y, b)
def p53():
    W, H = 1700, 940; s = duvar(W, H, "#f3ead9") + dik(130, -20, 1440, 620, "#fff", 4, k=6) + dik(156, 0, 1388, 576, "#cfeaf7", 0, k=3) + yol("M156 470Q500 400 860 456T1544 430V576H156z", "#a9cf8a", k=3) + agac(1320, 480, 190) + agac(420, 470, 150, "#4f9047") + cizgi(850, 0, 850, 576, "#fff", 24) + cizgi(838, 0, 838, 576, K, 3) + cizgi(862, 0, 862, 576, K, 3) + yol("M110 680H1590L1650 800H50z", "#fbf8f0", k=5) + dik(50, 800, 1600, 30, "#e9e2d2", 3, k=5) + dik(70, 830, 1560, 110, "#e6dbc6", c="none", k=0)
    Y = 722; s += golge(320, Y, 150) + koleus(320, Y - 168, 1.35) + yol(f"M206 {Y-190}H434V{Y-150}H424L396 {Y}H244L216 {Y-150}H206z", "#c96f4a", k=5) + cizgi(216, Y - 150, 424, Y - 150, K, 3)
    s += "".join(golge(x, Y, 60) + bardak(x, Y, 112, 170, 0) for x in (620, 760))
    s += golge(985, Y, 100) + yol(f"M1052 {Y-190}q76-10 66 62t-84 66", c=K, k=20) + yol(f"M1052 {Y-190}q76-10 66 62t-84 66", c="#dcecf5", k=12) + yol(f"M900 {Y-236}L1064 {Y-244}Q1050 {Y-120} 1066 {Y}H908Q926 {Y-120} 900 {Y-236}L872 {Y-250}z", "#eaf5fa", k=5, op=.95) + yol(f"M913 {Y-160}H1056Q1053 {Y-70} 1063 {Y-5}H911Q919 {Y-70} 913 {Y-160}z", "#8fcdf0", "#4d8fb8", 3, .85)
    s += golge(1240, Y, 90) + saksi(1240, Y, 170, 140) + makas(1420, Y + 10, .7, 90) + cetvel(520, Y + 24, 460, 40, 20, don=-1)
    return W, H, s
R["P53"] = p53()
def yarat(tur, x, y, b=1):  # kâğıt canlı
    gv, ls = ("#4a90d9", "#dbeafb") if tur == "m" else ("#f2c53d", "#fff6d0"); s = golge(0, 0, 74) + "".join(kn(f"M{t*26}-50L{t*30}-8", gv, 16, 3) + kn(f"M{t*52}-130L{t*92}-96", gv, 15, 3) for t in (-1, 1)) + dik(-56, -166, 112, 124, gv, 18, k=4)
    if tur == "y": s += "".join(el(a, c, 10, renk="#4a90d9", c="none", k=0) for a, c in ((-32, -140), (4, -122), (34, -146), (-24, -92), (26, -88), (0, -62)))
    s += (el(0, -218, 58, renk="#4a90d9" if tur != "s" else gv, k=4) if tur != "s" else dik(-54, -274, 108, 108, gv, 4, k=4)) + "".join(el(t * 20, -224, 11, renk="#fff", k=2.5) + el(t * 20, -222, 5, renk=K, k=0) for t in (-1, 1)) + yol("M-18-196Q0-182 18-196", c=K, k=4); return g(s, x, y, b)
def kase(x, y, renkler, r=74):
    q = random.Random(len(renkler) + int(x)); s = golge(x, y, r) + el(x, y - 58, r, r * .3, "#e6edf2", K, 4); s += "".join(el(x + (i % 6 - 2.5) * r * .27 + q.uniform(-3, 3), y - 62 - (i // 6) * 13 + abs(i % 6 - 2.5) * 2, 11.5, renk=renkler[i % len(renkler)], k=2.5) for i in range(12)); return s + yol(f"M{x-r} {y-58}Q{x-r*.8:.0f} {y} {x-r*.4:.0f} {y}H{x+r*.4:.0f}Q{x+r*.8:.0f} {y} {x+r} {y-58}Q{x} {y-22} {x-r} {y-58}z", "#f7fafc", K, 4)
def p58():
    w, h = 580, 560; z = lambda: masa(w, h, 300, "#d3a070", "#f4ecdc"); M, S_ = "#3f86d0", "#f2c53d"
    a = z() + yarat("m", 150, 400, 1.05) + yarat("s", 430, 400, 1.05) + kase(150, 520, [M]) + kase(430, 520, [S_])
    b = z() + kase(110, 380, [M], 66) + kase(470, 380, [S_], 66) + "".join(el(x, y, 12, renk=c, k=2.5) for x, y, c in ((262, 300, M), (290, 330, S_), (318, 292, S_), (274, 356, M), (308, 366, M), (296, 272, M))) + tutel(286, 262, -62, 1.05, "#c9504b", 160) + kase(290, 510, [M, S_, S_, M, S_], 100)
    c = z() + yarat("y", 200, 480, 1.35) + kase(430, 500, [M, S_, S_, M, S_], 96)
    return paneller([a, b, c], w, h)
R["P58"] = p58()
def kavak(x, y, h, yap="#f2c53d", t=1, cplk=False, arka=False):
    q = random.Random(t); r = h * .19; s = yol(f"M{x-h*.026:.1f} {y}L{x-h*.012:.1f} {y-h*.92:.0f}H{x+h*.012:.1f}L{x+h*.026:.1f} {y}z", "#e9e4d8", "#6d675c", max(2, h / 120)) + "".join(yol(f"M{x-h*.02:.1f} {y-h*f:.0f}q{h*.014:.1f} {h*.008:.1f} {h*.026:.1f} 0", c="#4a453c", k=max(1.5, h / 160)) for f in (.08, .16, .24, .32))
    s += "".join(cizgi(x, y - h * f, x + a * r * 1.1, y - h * (f + .12), "#8d867a", max(2, h / 130)) for f, a in ((.4, 1), (.46, -1), (.58, 1), (.64, -1), (.74, .7), (.8, -.6)))
    n = 24 if cplk else 90; ko = {"#f2c53d": "#d9a520", "#6cb84f": "#4f9440", "#e8862e": "#bf6217"}[yap]
    for _ in range(n):
        f = q.uniform(.34, 1); gen = r * math.sin(math.pi * min(.93, (f - .28) / .76)) ** .7; a = q.uniform(-1, 1) * gen; s += el(x + a, y - h * f, h * .034, h * .031, q.choice([yap, yap, ko]), "#8a6a10" if yap == "#f2c53d" else "none", 1.2 if yap == "#f2c53d" else 0)
    return s
def p61():
    W, H, z = 1800, 980, 640; s = gok(W, H, z, "#bfe0f0", "#f3f4e4", "#a9b56a") + yol(f"M0 {z-90}Q400 {z-150} 900 {z-100}T1800 {z-120}V{z}H0z", "#c4cc8f", "none", 0)
    s += "".join(kavak(x, z - 26, h, c, t, b_) for x, h, c, t, b_ in ((760, 330, "#6cb84f", 3, 0), (980, 350, "#e8862e", 4, 0), (1210, 330, "#f2c53d", 9, 1), (1440, 350, "#6cb84f", 6, 0), (1660, 340, "#e8862e", 7, 1))).replace('fill="#e9e4d8"', 'fill="#cfc9bc"')
    s = s + dik(0, 0, W, z, "#f3f4e4", c="none", k=0, op=.28) + toprak(0, z, W, H, 5, "#7a5438") + dik(0, z - 8, W, 20, "#8ba850", c="none", k=0) + cizgi(0, z, W, z, "#5b6f2c", 3)
    Y = z + 118; s += kn(f"M250 {z}Q256 {Y-40} 330 {Y-6}C700 {Y+36} 1100 {Y-24} 1640 {Y+14}", "#c79a6c", 24, 4, "#5b3b20") + kok(236, z + 10, 220, 6, 150, 3, "#c79a6c", "#5b3b20", 13)
    XS = [(620, 330), (880, 285), (1130, 240), (1370, 200), (1590, 160)]; s += "".join(kn(f"M{x} {Y+6}V{z}", "#c79a6c", 12, 3, "#5b3b20") + yol(f"M{x-8} {Y+16}q-16 30-8 62M{x+8} {Y+16}q18 26 14 54", c="#c79a6c", k=5) for x, _ in XS)
    return W, H, s + kavak(245, z + 4, 600, t=1) + "".join(kavak(x, z + 4, h, t=x) for x, h in XS)
R["P61"] = p61()
bas(__file__, R)
