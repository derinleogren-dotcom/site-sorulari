"""FB.6.3.2 Bitkilerde üreme, ikinci grup: P02 P03 P05 P06 P14 P17 P19 P44 P48 P53 P59 P61"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
C = al("FB.6.3.2"); AR = al("FB.6.3.4"); eg = C.eg; R = {}
def ari(x, y, b=1, yon=1): return g(f'<g transform="scale({yon},1)">{AR.ari(34, 13, 44)}</g>', x, y, b)
def kir(w, h, z, ust="#bfe3f5", alt="#f3f9ec", yer="#8cbf6a", t=1):
    q = random.Random(t); return gok(w, h, z, ust, alt, yer) + yol(f"M0 {z}Q{w*.3:.0f} {z-46} {w*.6:.0f} {z-16}T{w} {z-26}V{z+4}H0z", "#a9cf8a", "none", 0) + "".join(ot(q.randint(0, w), q.randint(z + 24, h), 20, 3, "#5f9e48", i) for i in range(int(w * (h - z) / 4200)))
def egrelti(x, y, L, don):
    s = yol(f"M0 0Q{L*.05:.0f} {-L*.6:.0f} {L*.22:.0f} {-L}", c="#3f6f2f", k=5)
    for i in range(3, 21):
        f = i / 21; X = L * .22 * f * f + L * .03 * f; Y = -L * f; l = L * .3 * math.sin(math.pi * min(.94, f * .82 + .16)) ** .8 
        s += "".join(yp_(X, Y, l, l * .3, t * 72 + 14 * f, "#4f9440" if t < 0 else "#62a850", damar=False) for t in (-1, 1))
    return g(s, x, y, 1, don)
def p02():
    w, h = 440, 600; L = []; q = random.Random(3)
    a = dik(0, 0, w, h, "#4f7355", c="none", k=0) + "".join(dik(x, -10, b, 460, c, 4, "#2f4034", 3) for x, b, c in ((20, 46, "#5d4a3a"), (130, 30, "#4e4034"), (300, 38, "#54453a"), (390, 60, "#5d4a3a"))) + yol("M0 430Q200 396 440 430V600H0z", "#4a4a2c", "#2f3a20", 3) + "".join(ot(q.randint(0, w), q.randint(470, 600), 16, 3, "#6b7a3c", i) for i in range(20))
    a += "".join(egrelti(220, 520, l, d_) for l, d_ in ((290, -84), (290, 58), (340, -58), (340, 34), (390, -34), (390, 10), (410, -12))); L.append(a)
    b = dik(0, 0, w, h, "#cfe0d4", c="none", k=0) + yol("M0 180Q160 130 440 176V600H0z", "#a9c4a4", "none", 0) + yol("M20 600Q-10 380 110 330Q240 270 370 340Q460 400 430 600z", "#8d9298", "#4a5057", 5) + yol("M60 500q60 30 130 6M260 540q60-20 110 6", c="#6b7178", k=4) + yol("M50 440C30 350 90 320 130 326C150 280 220 276 246 300C290 270 350 300 350 336C410 340 420 410 396 440C340 470 300 430 250 450C200 474 150 440 120 456C90 466 60 460 50 440z", "#5f9e3f", "#35642a", 5)
    for i in range(420):
        x, y = q.randint(56, 392), q.randint(296, 444)
        if ((x - 222) / 172) ** 2 + ((y - 384) / 74) ** 2 < 1: b += yol(f"M{x} {y}l{q.randint(-5,5)} {-q.randint(8,15)}", c=q.choice(["#8fc75a", "#78b54a", "#4f8f36", "#a8d873"]), k=3)
    b += "".join(yol(f"M{x} {y}q4-20 0-34", c="#a8703c", k=2.4) + el(x, y - 38, 4, 6, "#c98a4c", "#6d4420", 1.6) for x, y in ((130, 330), (170, 306), (214, 298), (262, 300), (306, 304), (346, 330))) + "".join(el(x, y, r, r * .8, "#e6f5fb", "#6fa9c9", 2) for x, y, r in ((96, 500, 6), (330, 490, 7), (200, 520, 5))); L.append(b)
    c = kir(w, h, 330, t=5) + "".join(cic(x, y, 15, "#fffdf6", 9, "#f2c53d", w=.34) for x, y in ((70, 380), (380, 372), (330, 420)))
    for x, H_, e in ((220, 330, 0), (120, 230, -24), (322, 240, 22)): c += kn(f"M220 540Q{(220+x)/2:.0f} {540-H_*.5:.0f} {x} {540-H_}", "#6fa84e", 7, 2.2) + cic(x, 540 - H_, 62 if x == 220 else 44, "#ffffff", 16, "#f2c53d", don=e, ic=.34, w=.3)
    c += "".join(yp_(220, 544, 110, 40, d_, "#4f9440", dis=7) for d_ in (-78, 78, -48, 50)); L.append(c)
    d = kir(w, h, 400, t=7) + yol("M194 520Q206 420 196 330L160 250M206 360L262 260M204 400Q212 330 222 240", c=K, k=30) + yol("M194 520Q206 420 196 330L160 250M206 360L262 260M204 400Q212 330 222 240", c="#8a6242", k=22) + yol("M168 524Q196 510 196 460H212Q212 510 240 524z", "#8a6242", k=3)
    for i in range(210):
        a_ = q.uniform(0, 6.28); r = q.random() ** .5; x, y = 214 + 176 * r * math.cos(a_), 200 + 140 * r * math.sin(a_); d += cic(round(x), round(y), q.randint(15, 20), q.choice(["#ffffff", "#fde3ec", "#f9cfde"]), 5, "#f2d86b", c="#c98aa2", don=q.randint(0, 70)) if q.random() < .8 else yp_(round(x), round(y), 26, 14, q.randint(0, 360), "#7fbf6a", damar=False)
    L.append(d); return paneller(L, w, h)
R["P02"] = p02()
def p03():
    w, h = 860, 720; a = gok(w, h, 900, "#d3ebf6", "#f3f9ec"); q = random.Random(6)
    for x, e in ((90, -30), (180, 20), (560, 30)): a += yol(f"M{x+60} 740Q{x+20} 460 {x+e*3} 260Q{x+60} 480 {x+92} 740z", "#7fb65a", "#3f6f2f", 3)
    a += kn("M330 740Q330 500 350 130", "#8fb865", 14, 3)
    for i in range(7):
        y = 170 + i * 74; t = 1 if i % 2 else -1; X = 348 - i * 2; tx = X + t * 62
        a += g(yol("M0 0C-26-20-30-80 0-116C30-80 26-20 0 0z", "#a9cf7a", "#4f7f3a", 3.5) + yol("M0 0C-14-22-20-70-22-98M0 0C14-22 20-70 22-98", c="#4f7f3a", k=2), X, y, 1, t * 48)
        for dx, dy in ((26, 58), (54, 48), (84, 24)): a += yol(f"M{X+t*56} {y-46}Q{X+t*(70+dx)} {y-30} {X+t*(60+dx)} {y+dy-22}", c="#d9d3b0", k=3) + g(el(-6, 0, 7, 22, "#f2c53d", "#8a6a10", 2.5) + el(6, 0, 7, 22, "#f7d767", "#8a6a10", 2.5), X + t * (60 + dx), y + dy, 1, -14)
    a += "".join(el(x, y, r, renk="#e8c34a", c="#b98a1c", k=.8, op=.9) for x, y, r in ((round(430 + 400 * q.random() ** .8), round(60 + 480 * q.random()), q.uniform(2, 4.4)) for _ in range(170))) + "".join(yol(f"M{x} {y}q70-24 140 0t110-4", c="#a9c4d2", k=5) for x, y in ((520, 60), (560, 620), (500, 340)))
    b = dik(0, 0, w, h, "#e8f3df", c="none", k=0) + "".join(yp_(x, y, l, l * .42, d_, "#7fb65a") for x, y, l, d_ in ((430, 640, 330, -74), (430, 640, 330, 72))) + kn("M430 740V600", "#6fa84e", 26, 4)
    for d_, l, wd in ((-88, 330, 230), (88, 330, 230), (-52, 370, 240), (52, 370, 240), (-18, 400, 240), (18, 400, 240)): b += C.tac(l, wd, "#a855c8", "#d9a3ea", "#5b2378", x=430, y=560, don=d_, damar=6)
    b += yol("M330 560Q340 640 430 646Q520 640 530 560Q430 500 330 560z", "#8fc06f", "#35683a", 5) + el(430, 552, 96, 38, "#6d2a8c", "#4a1a62", 4)
    for dx, l in ((-66, 74), (-34, 100), (34, 100), (66, 74)): b += kn(f"M{430+dx*.6:.0f} 560L{430+dx} {560-l}", "#fffdf3", 11, 2.5) + C.bascik(430 + dx, 560 - l - 12, dx * .3, .82) + "".join(el(430 + dx + u, 560 - l - 16 + v, 8, renk="#f7b52c", c="#9a6a10", k=2) for u, v in ((-10, 8), (9, -8)))
    b += yol("M418 556Q422 500 418 470H442Q438 500 442 556z", "#b9d98f", "#35683a", 3.5) + el(430, 466, 22, 11, "#d7dc78", "#35683a", 3.5) + C.eg([(396, 572), (430, 560), (466, 572), (456, 598), (430, 604), (404, 598)], "#ffd977", "#c98a1c", 3) + el(418, 578, 10, 6, "#fff", "none", 0, .9)
    return paneller([a, b], w, h)
R["P03"] = p03()
def bezelye(x, y, h, n, cicekli=0, bakla=0, kuru=False, uc=True):
    ye, sp = ("#5fa653", "#6fa84e") if not kuru else ("#b99a5c", "#a8844a"); s = kn(f"M{x} {y}Q{x+18} {y-h*.33:.0f} {x} {y-h*.6:.0f}T{x+4} {y-h}", sp, 7, 2.2)
    for i in range(n):
        f = .16 + .8 * i / max(1, n - 1) if n > 1 else .8; t = -1 if i % 2 else 1; X = x + 9 * math.sin(f * 6.28); Y = y - h * f
        s += cizgi(X, Y, X + t * 70, Y - 24, K, 7) + cizgi(X, Y, X + t * 70, Y - 24, sp, 4) + "".join(el(X + t * a, Y - 24 * a / 70 + v, 19, 12, ye, "#2f6b2a" if not kuru else "#6d5226", 2.5) for a, v in ((30, -16), (34, 12), (62, -18), (66, 6)))
        if uc and not kuru: s += yol(f"M{X+t*70:.0f} {Y-24:.0f}q{t*22}-6 {t*18}-22t{t*14} 4", c="#4f9440", k=2.5)
        if cicekli and i >= n - cicekli:
            CX, CY = X + t * 34, Y - 56; s += yol(f"M{X:.0f} {Y:.0f}Q{X+t*10:.0f} {Y-34:.0f} {CX:.0f} {CY+14:.0f}", c="#4f9440", k=4) + yol(f"M{CX-26} {CY-2}C{CX-34} {CY-40} {CX+34} {CY-40} {CX+26} {CY-2}Q{CX} {CY+20} {CX-26} {CY-2}z", "#ffffff", k=3) + yol(f"M{CX-13} {CY+2}Q{CX} {CY-20} {CX+13} {CY+2}Q{CX} {CY+20} {CX-13} {CY+2}z", "#f3f0dc", k=2.5)
        if bakla and i >= n - bakla:
            CX, CY = X + t * 30, Y - 4; s += g(yol("M0 0Q-26 40-16 92Q-8 112 6 122Q20 90 20 56Q18 20 0 0z", "#8fc76a", "#35683a", 3.5) + "".join(yol(f"M{-6+j} {30+j*24}q10-10 18 0", c="#5b8f45", k=3) for j in range(3)) + yol("M4 118q-6 14-16 12M6 120q2 14 12 14M6 120l-2 18", c="#c9b28a", k=4), CX, CY, .95, -t * 14)
    return s + (yol(f"M{x+4} {y-h}q-4-24 12-32t10-16", c="#4f9440", k=2.5) if uc and not kuru else "")
def p05():
    w, h, z = 440, 620, 480
    def zm(t): return gok(w, h, z, "#cfeaf7", "#f6fbee", "#7a5438") + "".join(dik(x, 250, 26, 232, "#f3ead6", 3, "#b9a98a", 3) for x in range(10, w, 58)) + dik(0, 300, w, 16, "#f3ead6", 0, "#b9a98a", 3) + toprak(0, z, w, h, t) + yol(f"M0 {z}Q110 {z-12} 220 {z}T{w} {z}V{z+16}H0z", "#7a5438", "none", 0)
    k_ = zm(1) + kn(f"M196 {z}V60", "#c9a26e", 8, 2.5) + bezelye(220, z, 390, 8, 4)
    l = zm(2) + bezelye(110, z, 220, 5, kuru=True, uc=False) + g(yol("M-120 6Q-60-54 60-46Q116-40 136-8Q60-16 0-4Q-70 4-120 6z", "#b98a4c", "#5b3b16", 4.5) + yol("M-120 6Q-40 60 60 44Q116 34 136-8Q90 20 20 20Q-60 20-120 6z", "#d9b277", "#5b3b16", 4.5) + "".join(el(x, y, 13, renk="#c9a85a", c="#6d4d1c", k=3) for x, y in ((-46, 10), (-8, 8), (32, 4))) + yol("M136-8q14-8 22 0", c="#5b3b16", k=5), 262, 300, 1.05, 16) + "".join(el(x, y, 13, renk="#c9a85a", c="#6d4d1c", k=3) for x, y in ((230, 390), (300, 424), (206, 474), (262, 500), (322, 480), (360, 506)))
    m = zm(3) + kn(f"M196 {z}V240", "#c9a26e", 8, 2.5) + bezelye(220, z, 130, 3)
    n = zm(4) + kn(f"M196 {z}V60", "#c9a26e", 8, 2.5) + bezelye(220, z, 390, 8, 0, 5)
    return paneller([k_, l, m, n], w, h)
R["P05"] = p05()
def kabakc(x, y, b=1, kapa=False):  # açık kabak çiçeği, hafif önden; (x,y) ortası
    s = kn("M0 60Q-4 100 0 190", "#7fae55", 16, 3) + "".join(yp_(t * 6, 78, 60, 24, t * 128, "#6da552") for t in (-1, 1)) + yol("M-40 50Q-20 96 0 100Q20 96 40 50z", "#8fc06f", "#35683a", 4)
    s += "".join(g(yol("M0 0C-44-26-50-84 0-128C50-84 44-26 0 0z", "#f7b52c", "#a8690c", 4) + yol("M0-14V-104", c="#c9820f", k=3), 0, 0, 1, a) for a in range(0, 360, 72)) + el(0, 0, 34, renk="#e8901c", c="#a8690c", k=3) + "".join(el(16 * math.cos(t), 13 * math.sin(t), 13, 11, "#ffe07a", "#a8690c", 3) for t in (.5, 2.6, 4.7)); return g(s, x, y, b)
def balk(x, y, b=1):
    d, u = grad("#ffb04c", "#d9691a", "r"); s = d + golge(0, 0, 150) + "".join(el(a, -84, r, 84, u, "#8a3f0c", 4) for a, r in ((-92, 50), (92, 50), (-52, 56), (52, 56), (0, 56))) + yol("M-14-160Q-18-196-40-206L-22-222Q8-204 14-160z", "#7fae55", "#35683a", 4); return g(s, x, y, b)
def file_(x, y, b=1, acik=False):
    s = f"M-150 {-130}Q-160-190-60-200H60Q160-190 150-130L140 120Q60 160 20 168H-20Q-60 160-140 120z"; i = yid(); return g(f'<clipPath id="{i}"><path d="{s}"/></clipPath><g clip-path="url(#{i})">' + dik(-170, -210, 340, 400, "#fff", c="none", k=0, op=.42) + "".join(cizgi(a, -210, a, 180, "#8f9aa3", 1.6) + cizgi(-170, a, 170, a, "#8f9aa3", 1.6) for a in range(-204, 200, 15)) + '</g>' + yol(s, "none", "#6b7782", 4) + kn("M-26 164H26", "#c0563f", 8, 2.5), x, y, b)
def p06():
    w, h = 560, 900; L = []
    for i in range(3):
        s = dik(0, 0, w, 450, "#dff0f5", c="none", k=0) + "".join(yp_(x, 470, 230, 190, d_, "#5b9a4b") for x, d_ in ((60, -14), (500, 14))) + dik(0, 450, w, 450, "#e9f3dc", c="none", k=0) + dik(0, 760, w, 140, "#7a5438", c="none", k=0) + "".join(ot(x, 772, 26, 4, "#5f9e48", x) for x in range(12, w, 44))
        s += kabakc(280, 224, 1.0)
        if i == 0: s += ari(420, 118, 1.0, -1)
        elif i == 1: s += file_(280, 236) + ari(92, 90, .95, 1)
        else:
            s += g(yol("M-150-40L-140 120Q-60 160-20 168H20Q60 160 140 120L150-40Q80-6 0-10T-150-40z", "#fff", "#6b7782", 4, .5) + "".join(cizgi(a, -14 - abs(a) * .1, a, 150 - abs(a) * .25, "#8f9aa3", 1.6) for a in range(-135, 140, 15)) + "".join(cizgi(-146, a, 146, a, "#8f9aa3", 1.6) for a in range(0, 118, 15)) + kn("M-26 164H26", "#c0563f", 8, 2.5) + yol("M-150-40Q-80-4 0-10T150-40", c="#6b7782", k=7), 280, 236)
            s += kn("M298 212L420 130", "#c9843c", 10, 3) + yol("M286 226Q284 206 296 196L318 212Q306 228 286 226z", "#f7d24c", "#8a6a10", 3) + "".join(el(x, y, 4, renk="#f7d24c", c="#8a6a10", k=1) for x, y in ((272, 232), (284, 242), (296, 236), (268, 216))) + tutel(404, 142, -34, .95, "#5b8fd0")
        if i != 1: s += kn("M60 770Q150 700 246 640", "#7fae55", 12, 3) + yp_(110, 740, 110, 90, -30, "#5b9a4b") + balk(300, 800, 1.0)
        else: s += kn("M280 770Q276 700 290 640Q298 600 330 610", "#a8844a", 11, 3) + yp_(250, 780, 120, 90, -66, "#5b9a4b") + yp_(310, 780, 120, 90, 66, "#5b9a4b") + g("".join(yol(f"M0 0Q{a} 20 {a*1.4:.0f} 56Q{a*.6:.0f} 60 0 0z", "#b98a4c", "#5b3b16", 3) for a in (-24, -8, 10, 26)) + el(0, 0, 14, renk="#a3a05a", c="#5b3b16", k=3), 334, 610, 1.15, -20)
        s += cizgi(0, 450, w, 450, K, 5); L.append(s)
    return paneller(L, w, h)
R["P06"] = p06()
def p14():
    w, h = 860, 760; L = []
    for i in (0, 1):
        s = duvar(w, h, "#f3ead9") + dik(-20, 60, 200, 440, "#cfeaf7", 0, k=6) + gunes(86, 190, 40, 10) + cizgi(-20, 290, 180, 290, "#fff", 12) + dik(166, 48, 24, 464, "#fff", 3, k=4) + dik(-20, 500, 226, 22, "#fff", 3, k=4) + yol("M186 90L620 640H186z", "#fff2a8", "none", 0, .4) + dik(0, 640, w, 120, "#c99a6b", c="none", k=0) + cizgi(0, 640, w, 640, K, 4) + golge(500, 690, 150, .2)
        yon = -1 if i == 0 else 1; b = kn("M0 0C0-120 10-170 60-250S150-330 176-338", "#6fa84e", 13, 3)
        for X, Y, l, d_ in ((6, -120, 96, -64), (12, -150, 96, 84), (52, -238, 100, -30), (72, -262, 100, 108), (128, -318, 92, 10), (134, -318, 92, 122), (176, -338, 84, 58), (170, -338, 66, 96)): b += yp_(X, Y, l, l * .66, d_, "#5fa653")
        s += g(f'<g transform="scale({yon},1)">{b}</g>', 500, 560) + saksi(500, 690, 190, 150) + el(500 + (-56 if i == 0 else 56), 628, 13, renk="#d9342f", k=3)
        if i: s += tutel(598, 616, 12, 1.05, "#5b8fd0")
        L.append(s)
    return paneller(L, w, h)
R["P14"] = p14()
def cam(x, y, h, renk="#3f7a4a", gur=1, k=3):
    s = dik(x - h * .035, y - h * .3, h * .07, h * .3, "#7a5438", 1, k=k)
    for j in range(4): 
        u = y - h * (.2 + j * .19); e = h * .3 * (1 - j * .19) * gur; s += yol(f"M{x-e:.0f} {u:.0f}L{x-e*.6:.0f} {u-h*.03:.0f}L{x-e*.3:.0f} {u+h*.015:.0f}L{x} {u-h*.02:.0f}L{x+e*.3:.0f} {u+h*.015:.0f}L{x+e*.6:.0f} {u-h*.03:.0f}L{x+e:.0f} {u:.0f}L{x} {u-h*.33:.0f}z", renk, k=k)
    return s
def cilizcam(x, y, h): return kn(f"M{x} {y}Q{x+4} {y-h*.5:.0f} {x} {y-h}", "#a08a5a", 4, 1.6) + "".join(yol(f"M{x+1} {y-h*f:.0f}l{t*h*.26*(1.15-f):.0f} {-h*.12:.0f}", c="#b5c77a", k=4) for f in (.4, .56, .7, .84) for t in (-1, 1)) + yol(f"M{x} {y-h}v{-h*.12:.0f}", c="#b5c77a", k=4)
def p17():
    W, H, z = 1900, 980, 720; q = random.Random(4); s = gok(W, H, 900, "#a9d8f2", "#e6f0dc") + dik(0, 0, 1130, H, "#23402f", c="none", k=0, op=.55)
    s += "".join(dik(x, 190, 26, 540, "#54453a", c="#2f2a22", k=3) for x in range(30, 1120, 116)) + "".join(dik(x, 230, 24, 480, "#6b5a48", c="#4a3d30", k=3) for x in (1740, 1830))
    s += yol(f"M1180 0H1480L1660 {z+60}H1210z", "#fff4a8", "none", 0, .62)
    s += dik(0, z - 20, W, H, "#6b5236", c="none", k=0) + yol(f"M0 {z-20}Q500 {z-44} 1000 {z-18}T{W} {z-30}V{z+30}H0z", "#6b5236", "none", 0) + dik(0, z - 30, 1150, 290, "#1f2f22", c="none", k=0, op=.35) + yol(f"M1210 {z-22}H1640L1700 {z+120}H1230z", "#fff4a8", "none", 0, .35)
    s += yol(f"M0 {z+150}Q300 {z+110} 700 {z+160}T1300 {z+140}T{W} {z+156}V{z+212}Q1500 {z+180} 1200 {z+206}T600 {z+214}T0 {z+206}z", "#5fb0da", "#2f7ba6", 4) + "".join(yol(f"M{x} {z+176}q18-8 36 0t36 0", c="#d8f0fb", k=4) for x in range(80, W, 210))
    for x in (70, 270, 470, 680, 880, 1070): s += yol(f"M{x-34} {z+30}Q{x-22} {z-20} {x-22} 150H{x+22}Q{x+22} {z-20} {x+36} {z+30}z", "#7a5c42", "#3a2c20", 4) + "".join(yol(f"M{x+a} {y}q4 24 0 48", c="#54402e", k=3) for a, y in ((-8, 340), (8, 430), (-6, 540), (10, 620)))
    s += "".join(el(x, y, r, r * .62, c, "#17301f", 3) for x, y, r, c in sorted(((q.randint(-30, 1110), q.randint(0, 210), q.randint(80, 120), q.choice(["#2f6b3f", "#285c36", "#37784a"])) for _ in range(46)), key=lambda t: t[1])) + cam(1720, z + 14, 640, "#2f6b3f") + cam(1850, z + 34, 700, "#37784a")
    s += "".join(cilizcam(x, y, h) for x, y, h in ((170, z + 50, 74), (370, z + 60, 66), (570, z + 46, 78), (780, z + 60, 70), (975, z + 50, 72)))
    # devrilen ağaç
    s += g(dik(-40, -26, 330, 52, "#8a6242", 8, "#3a2c20", 4) + el(290, 0, 14, 26, "#d9b27c", "#3a2c20", 4) + el(290, 0, 6, 13, "none", "#8a6242", 2.5) + "".join(yol(f"M-40 {a}q-40 {b}-66 {c}", c="#54402e", k=8) for a, b, c in ((-14, -10, -40), (0, 0, 4), (14, 14, 40))), 1420, z + 96)
    return W, H, s + cam(1270, z + 30, 270, "#2f7a45", 1.25) + cam(1420, z + 20, 300, "#2a703e", 1.25) + cam(1570, z + 36, 280, "#2f7a45", 1.25)
R["P17"] = p17()
def p19():
    W, H = 1500, 1160; s = dik(0, 0, W, H, "#d9b27c", c="none", k=0) + "".join(yol(f"M0 {y}Q400 {y+14} 800 {y}T1500 {y+6}", c="#c0955c", k=3) for y in range(50, H, 90)); X, Y = 750, 450
    s += kn(f"M{X} {Y+110}V1130", "#5fae4f", 34, 5) + "".join(cizgi(X - 17, y, X + 17, y - 16, "#3f7f35", 4) for y in range(720, 1130, 40))
    s += "".join(g(yol("M0 0L-46-90L0-330L46-90z", "#6cb84f", "#2f6b2a", 5) + cizgi(0, -200, 0, -320, "#2f6b2a", 3), X, Y, 1, a) for a in range(36, 396, 72))
    s += "".join(g(yol("M0-10C-120-120-150-300-40-352Q0-372 40-352C150-300 120-120 0-10z", "#000", "none", 0, .13), X + 9, Y + 12, 1, a) + g(yol("M0-10C-120-120-150-300-40-352Q0-372 40-352C150-300 120-120 0-10z", "#d9342f", "#7d1212", 5) + yol("M0-120V-320M-34-150L-60-280M34-150L60-280", c="#a81f1c", k=4), X, Y, 1, a) for a in range(0, 360, 60))
    s += el(X, Y, 78, renk="#fbf6e8", c="#8a7a5a", k=5)   # boş orta: karton daire
    for a in range(30, 390, 60):
        t = math.radians(a); x1, y1, x2, y2 = X + 66 * math.cos(t), Y + 66 * math.sin(t), X + 200 * math.cos(t), Y + 200 * math.sin(t); s += kn(f"M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}", "#ffffff", 13, 3.5); q = random.Random(a)
        s += "".join(yol(f"M{x2:.0f} {y2:.0f}l{36*math.cos(u):.0f} {36*math.sin(u):.0f}", c=q.choice(["#f2c53d", "#ffdc6b", "#d9a520"]), k=9) for u in (j * math.pi / 14 for j in range(28))) + el(x2, y2, 22, renk="#f7cf4c", c="none", k=0)
    return W, H, s
R["P19"] = p19()
def domf(x, y, h):  # domates fidesi
    s = kn(f"M{x} {y}Q{x+6} {y-h*.5:.0f} {x} {y-h}", "#6fa84e", 11, 3)
    for f, t, l in ((.34, 1, 110), (.44, -1, 116), (.62, 1, 104), (.74, -1, 96), (.9, 1, 74), (.94, -1, 70)):
        Y = y - h * f; X2, Y2 = x + t * l, Y - l * .3; s += kn(f"M{x+2} {Y:.0f}Q{x+t*l*.5:.0f} {Y-l*.28:.0f} {X2} {Y2:.0f}", "#6fa84e", 5, 2) + "".join(yp_(x + t * l * a, Y - l * .3 * a - 3, l * .42, l * .28, t * d_, "#4f9440", dis=5) for a, d_ in ((.45, 20), (.5, 140), (.76, 24), (.8, 136), (1, 82)))
    return s
def p44():
    w, h, m = 820, 960, 800; L = []
    for i in (0, 1):
        s = masa(w, h, m - 40, "#d3a070", "#eef3e6") + golge(330, m, 150, .2); tp = m - 190; T = tp - 330
        s += domf(330, tp + 6, 336) + yol(f"M204 {m-216}H456V{m-172}H444L408 {m}H252L216 {m-172}H204z", "#c96f4a", k=5) + cizgi(216, m - 172, 444, m - 172, K, 4) + el(330, m - 214, 126, 13, "#5d3f2a", K, 4) + kn(f"M330 {tp-4}V{tp-40}", "#6fa84e", 11, 3)
        # cetvel: solda toprak yüzeyinden, sağda masadan
        alt = tp - 22 if i == 0 else m; ust = T - 60; X = 430 if i == 0 else 500
        s += dik(X, ust, 58, alt - ust, "#f3d27a", 3, k=4) + "".join(cizgi(X, y, X + (30 if (alt - y) % 100 == 0 else 17), y, K, 3.5 if (alt - y) % 100 == 0 else 2.2) for y in range(alt, ust, -20))
        s += cizgi(330, T, X + 58, T, "#c62828", 4, "12 9") + tutel(X + 34, ust + 150, 12, 1.1, "#5b8fd0" if i == 0 else "#e58a4c", 240)
        L.append(s)
    return paneller(L, w, h)
R["P44"] = p44()
def misir(x, y, h, t=1):  # rüzgâr soldan sağa
    s = kn(f"M{x} {y}Q{x} {y-h*.6:.0f} {x+16} {y-h}", "#6fa84e", 16, 3); 
    for f, d_, l in ((.12, 1, 190), (.22, -1, 170), (.4, 1, 210), (.52, -1, 150), (.66, 1, 200), (.78, -1, 130), (.86, 1, 150)):
        X = x + 16 * f * f; Y = y - h * f; s += (yol(f"M{X:.0f} {Y+10:.0f}Q{X+l*.4:.0f} {Y-90:.0f} {X+l:.0f} {Y-10:.0f}Q{X+l*.42:.0f} {Y-50:.0f} {X:.0f} {Y-14:.0f}z", "#5fa653", "#2f6b2a", 3.5) if d_ > 0 else yol(f"M{X:.0f} {Y+10:.0f}Q{X-l*.34:.0f} {Y-110:.0f} {X-l*.5:.0f} {Y-116:.0f}Q{X-l*.2:.0f} {Y-66:.0f} {X:.0f} {Y-16:.0f}z", "#529447", "#2f6b2a", 3.5))
    KX, KY = x + 14, y - h * .46; s += g("".join(yol(f"M0-120q{10+a} -14 {24+a*2} {-2+a*3}t{16+a} 26", c="#e0a85a", k=3) for a in range(-2, 12, 2)) + yol("M-6 4C-34-20-30-90 0-124C32-90 34-20 8 4z", "#8fc76a", "#35683a", 4) + yol("M-2-4Q-16-60 0-116M4-4Q18-60 2-110", c="#35683a", k=2.5), KX, KY, .9, 24)
    return s + "".join(yol(f"M{x+16} {y-h+8:.0f}q{a*.6:.0f}-40 {a+10} {-b}", c="#7d5a2c", k=9) + yol(f"M{x+16} {y-h+8:.0f}q{a*.6:.0f}-40 {a+10} {-b}", c="#c99a5a", k=5, ek='stroke-dasharray="7 4"') for a, b in ((-20, 74), (0, 92), (22, 90), (44, 76), (62, 56)))
def p48():
    W, H, z = 1900, 1000, 820; q = random.Random(9); s = gok(W, H, z, "#bfe3f5", "#f6f8e4", "#8a6242") + "".join(yol(f"M{x} {y}q90-26 180 0t150-4", c="#a9c4d2", k=6) for x, y in ((60, 70), (760, 40), (1300, 80))) + toprak(0, z, W, H, 2, "#8a6242") + "".join(yol(f"M0 {y}Q480 {y-14} 950 {y}T1900 {y}", c="#6b4a30", k=5) for y in (z + 50, z + 110))
    XS = [120, 430, 740, 1050, 1360, 1670]; s += g("".join(misir(x + 150, z - 6, 520) for x in XS[:-1]), 0, 0, 1, 0, .62) + "".join(misir(x, z + 40, 640) for x in XS)
    P = ""
    for x0 in XS:
        for _ in range(54):
            t = q.random(); x, y, r = x0 + 60 + t * 330, z - 650 + t * 330 + q.uniform(-60, 60), q.uniform(2.2, 4.4)
            if x < W - 6: P += el(round(x), round(y), r, renk="#e8b93c", c="#a87c14", k=.8, op=.95)
    return W, H, s + P
R["P48"] = p48()
def aycic(x, y, h, b=1, solgun=False):
    if not solgun:
        s = kn(f"M{x} {y}Q{x+10} {y-h*.5:.0f} {x} {y-h}", "#5b9a4b", 26, 4) + "".join(yp_(x + t * 10, y - h * f, 170, 140, t * 66, "#3f8a3a", dis=6) for f, t in ((.16, 1), (.28, -1), (.42, 1), (.55, -1), (.7, 1)))
        Y = y - h; s += "".join(g(yol("M0-60C-26-90-22-150 0-172C22-150 26-90 0-60z", "#f7c52c", "#a8780f", 3.5), x, Y, 1, a) for a in range(0, 360, 20)) + el(x, Y, 82, renk="#6b4428", c="#3a2214", k=5); return s + "".join(el(x + 7.6 * math.sqrt(i) * math.cos(i * 2.4), Y + 7.6 * math.sqrt(i) * math.sin(i * 2.4), 4.6, renk="#a8744a", c="#3a2214", k=1.5) for i in range(98))
    s = kn(f"M{x} {y}Q{x-6} {y-h*.5:.0f} {x+4} {y-h}", "#a9c47a", 11, 3) + "".join(yp_(x + t * 4, y - h * f, 84, 54, t * 72, "#c3d68a", "#7d8f4a", dis=5) for f, t in ((.3, 1), (.5, -1), (.72, 1))); Y = y - h
    return s + el(x + 4, Y - 8, 24, 27, "#a9c47a", "#6b7d3a", 3.5) + "".join(yol(f"M{x+4+a} {Y+12}Q{x+4+a*1.5:.0f} {Y-16} {x+4+a*.5:.0f} {Y-42}Q{x+4+a*.2:.0f} {Y-10} {x+4+a} {Y+12}z", "#8fb05a", "#6b7d3a", 3) for a in (-18, 0, 18))
def p53():
    w, h, z = 820, 1060, 880; q = random.Random(2); L = []
    direk = lambda x: dik(x, 150, 34, z - 150, "#ffffff", 2, k=4) + "".join(dik(x, z - 73 * (j + 1), 34, 36.5, "#d9342f", 0, k=2.5) for j in range(0, 10))
    a = gok(w, h, z, "#8ec9ee", "#f3f9ec", "#7a5438") + gunes(690, 130, 62, 14) + yol(f"M0 {z}Q260 {z-90} 520 {z-40}T{w} {z-60}V{z}H0z", "#c9d37a", "none", 0) + toprak(0, z, w, h, 2, "#6b4a30") + direk(120) + aycic(450, z + 6, 640); L.append(a)
    b = gok(w, h, z, "#8ec9ee", "#f3f9ec", "#7a5438") + gunes(700, 80, 46, 12) + dik(620, 170, 220, z - 170, "#c98f6a", 0, k=5)   # Güneş duvarın arkasında
    for r_ in range(16):
        y = 170 + r_ * 44.4; b += cizgi(620, y, 830, y, "#8a5a3c", 3) + "".join(cizgi(x, y, x, y + 44.4, "#8a5a3c", 3) for x in range(666 + (r_ % 2) * 45, 830, 90))
    b += toprak(0, z, w, h, 2, "#6b4a30") + direk(120) + aycic(420, z + 6, 270, solgun=True) + yol(f"M620 170H830V{h}H190V{z}z", "#1f2937", "none", 0, .42); L.append(b)
    return paneller(L, w, h)
R["P53"] = p53()
def bina(x, y, w, h, renk, n, m): return dik(x, y - h, w, h, renk, 0, k=5) + dik(x - 8, y - h - 14, w + 16, 20, "#8d9299", 0, k=4) + "".join(dik(x + w * (c + .5) / n - 22, y - h + 34 + r * (h - 60) / m, 44, 54, "#a9c9da", 2, k=3.5) for c in range(n) for r in range(m))
def bank(x, y): return golge(x, y + 4, 90) + "".join(dik(x + t * 64 - 6, y - 40, 12, 44, "#5f6b77", k=3) for t in (-1, 1)) + dik(x - 84, y - 84, 168, 14, "#b98450", 3, k=3.5) + dik(x - 84, y - 64, 168, 14, "#b98450", 3, k=3.5) + dik(x - 90, y - 44, 180, 13, "#a8713f", 3, k=3.5)
def p59():
    W, H = 1900, 1060; q = random.Random(3); s = gok(W, H, 380, "#cfe3ee", "#eef3f4", "#b9bec3") + gunes(1650, 90, 46, 12)
    s += bina(-30, 430, 330, 380, "#d9cdb8", 4, 4) + bina(320, 430, 300, 320, "#c4b0a0", 3, 3) + bina(640, 430, 360, 410, "#cfd4d8", 4, 4) + bina(1020, 430, 280, 300, "#e0c9a8", 3, 3) + bina(1320, 430, 240, 260, "#b9c4bd", 3, 3)
    s += yol("M0 430H1900V1060H0z", "#c4c8cc", k=4) + "".join(cizgi(950 + (x - 950) * .62, 430, x * 1.0 + (x - 950) * .5, 1060, "#a3a9af", 3) for x in range(-600, 2600, 190)) + "".join(cizgi(0, y, W, y, "#a3a9af", 3) for y in (486, 560, 660, 790, 950))
    # güneşli boş toprak köşe
    s += yol("M1460 720H1900V1010H1540z", "#b98a5c", "#6d4a2c", 5) + yol("M1476 734H1900V996H1552z", "#c99a6b", "none", 0) + "".join(el(q.randint(1560, 1890), q.randint(745, 985), q.uniform(3, 9), q.uniform(2, 5), q.choice(["#8a6242", "#e0b98a", "#7a5438"]), "none", 0) for _ in range(90))
    # kısa biçilmiş dar çim şerit + tek genç ağaç
    s += yol("M560 700H1240L1250 756H548z", "#8cbf6a", "#4f7f3a", 5) + "".join(yol(f"M{x} {q.randint(716,748)}v-8", c="#5f9e48", k=3) for x in range(566, 1240, 11)) + golge(900, 736, 60) + kn("M900 734V560", "#8a6242", 11, 3) + el(900, 520, 62, 70, "#6fae5a", "#35642a", 4) + el(884, 500, 26, 24, "#8fc67a", "none", 0)
    A_ = al("FB.6.2.1", "ortak.py")
    s += A_.araba(210, 640, 240, "#3f86d0") + A_.araba(1240, 620, 230, "#d9443a", -1) + A_.araba(1560, 630, 230, "#e6ebef") + A_.araba(240, 930, 300, "#4f9d5b") + bank(690, 900) + bank(1090, 900)
    return W, H, s
R["P59"] = p59()
def orkide(x, y, b=1, don=0):  # soluk yeşil vanilya çiçeği
    s = "".join(g(yol("M0 0C-24-30-26-100 0-140C26-100 24-30 0 0z", "#d3e6a0", "#6b8a3a", 4) + yol("M0-16V-116", c="#9ab85f", k=2.5), 0, 0, 1, a) for a in (0, 66, -66, 128, -128)) + yol("M-34 0Q-44 50-30 86Q-14 104 0 90Q14 104 30 86Q44 50 34 0Q0-24-34 0z", "#f0f3c4", "#6b8a3a", 4) + yol("M-22 78Q0 60 22 78", c="#c9a83c", k=4) + el(0, 16, 15, 21, "#fbfbe6", "#6b8a3a", 3) + el(0, 4, 9, 7, "#f2c53d", "#a87c14", 2.5); return g(s, x, y, b, don)
def p61():
    w, h = 860, 860; L = []
    for i in (0, 1):
        s = dik(0, 0, w, h, "#dff0ee", c="none", k=0) + "".join(cizgi(x, 0, x, h, "#a9c4c0", 7) for x in range(80, w, 200)) + "".join(cizgi(0, y, w, y, "#a9c4c0", 7) for y in (120, 420, 720))
        s += dik(120, -10, 60, 900, "#a8804c", c="#5b3b20", k=4) + "".join(yol(f"M{130+q%30} {q*31%860}q6 26 0 50", c="#7d5a34", k=3) for q in range(24)) + kn("M210 880C60 760 260 620 140 480S230 240 150 120T220 -20", "#6fa84e", 24, 4) + "".join(yp_(x, y, 230, 84, d_, "#4f9a4b") for x, y, d_ in ((170, 740, 84), (130, 700, -60), (190, 300, 60), (140, 200, -50), (170, 120, 76)))
        s += kn("M160 500Q300 470 420 500T640 430", "#7fb65a", 14, 3)
        if not i:
            s += kn("M420 500Q424 550 430 590", "#7fb65a", 12, 3) + orkide(436, 660, 1.0, 0) + kn("M640 430V390", "#7fb65a", 12, 3) + orkide(644, 300, .9, 0)
            s += kn("M452 676L590 640", "#d9b277", 9, 3) + el(452, 676, 8, renk="#f7d24c", c="#8a6a10", k=2.5) + tutel(560, 648, -8, 1.05, "#4f9d8a", 220)
        else:
            s += g(yol("M-10 0C-30 80-26 230-6 300Q4 316 12 298C28 220 26 80 12 0z", "#6cb84f", "#2f6b2a", 5) + yol("M-2 14C-14 90-10 210 0 286", c="#a9d88a", k=6), 424, 502) + yol("M640 430q14-16 8-34", c="#8a7a4c", k=9)
            s += golge(660, 826, 80) + g("".join(yol(f"M0 0Q{a} 26 {a*1.5:.0f} 62Q{a*.5:.0f} 66 0 0z", "#b99a5c", "#5b4a20", 3.5) for a in (-44, -20, 6, 30, 50)) + kn("M0 0Q6-20 20-26", "#8a7a4c", 7, 2), 650, 766, 1.1, -12)
        L.append(s)
    return paneller(L, w, h)
R["P61"] = p61()
bas(__file__, R)
