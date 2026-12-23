import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from ek import *
R = {}
def ickap(x, y, w, h, s):  # beherin iç sınırına kırp
    a = w / 2 - 5; return kirpyol(s, f"M{x-a} {y-h}V{y-18}Q{x-a} {y-5} {x-a+14} {y-5}H{x+a-14}Q{x+a} {y-5} {x+a} {y-18}V{y-h}z")
SU = "#a9dcf4"
# P01: dört araç (tezgâhta yatan, büyük)
w, h = 440, 520; zz = ("#dfe9ee", "#f3ead9", "#dfe9ee", "#f3ead9")
p1 = duvar(w, h, zz[0]) + g(termometre(0, 0, 290, .45), 104, 474, 1.75, 30)
p2 = duvar(w, h, zz[1]) + kronometre(220, 285, 150, "#d4553f")
p3 = duvar(w, h, zz[2]) + g(el(4, 122, 190, 20, "#000", "none", 0, .13) + dik(-180, -170, 360, 290, "#eef1f3", 26, k=4.5) + dik(-150, -148, 300, 190, "#c3ccd2", 14, k=4) + dik(-138, -138, 276, 168, "#dbe2e6", 10, c="#8b98a4", k=2.5) + yol("M-120 -60L-40 -122M-120 -20L10 -122", c="#fff", k=8, op=.8) + dik(-70, 58, 140, 46, "#cfe0cf", 6) + el(-120, 82, 14, renk="#8b98a4") + el(120, 82, 14, renk="#e08a2c"), 220, 290)
ct = dik(-245, -36, 490, 72, "#cfeaf4", 6, k=3.5, op=.92) + "".join(cizgi(-232 + i * 15.47, -36, -232 + i * 15.47, -36 + (30 if i % 5 == 0 else 18), K, 2) for i in range(31)) + yol("M-230 22H150", c="#fff", k=6) + el(222, 14, 9, renk=zz[3], k=2.5)
p4 = duvar(w, h, zz[3]) + g(el(6, 44, 240, 8, "#000", "none", 0, .13) + ct, 220, 262, .98, -48)
R["P01"] = paneller([p1, p2, p3, p4], w, h)
# P08: su banyosu, termometre suda
W, H = 1640, 940; T = 850; s = masa(W, H, T, "#e6eaed", "#e3ecdf")
bx, by = 800, T - 262; s += statif(330, T, 800, 390, 700) + statif(1360, T, 800, 390, 760, -1)
s += sacayak(bx, T, 520, 246) + ispirto(bx, T, True, 1.32)
tx = 720; s += beher(bx, by, 460, 370, .72, SU)
s += tup(tx, by - 46, 92, 440, 0, ic=tupic(kristal(-46, -160, 46, 0, 17, 3, 8), 92, 440)) + cene(tx, T - 700, 92)
s += termometre(970, by - 50, 480, .5) + cene(970, T - 760, 22) + g(cubuk(260), 1400, T - 8 + 60, 1, -2)
R["P08"] = (W, H, s)
# P18 / P55 ortak: ısıtıcı üstünde beher
def isibeher(x, y, tur, th, dolu, w=300, h=330, iw=330, knob=.6, tx=70, tb=0):
    yb = y - 84; s = isitici(x, y, iw, 84, knob); su = .72; yz = yb - 6 - (h - 20) * su; q = random.Random(th); tm = termometre(x + tx, yb - 34, tb or h + 55, dolu)
    if tur == "buz":
        ic = "".join(kup(x + a, yb - b, 38, c) for a, b, c in ((-108, 30, 5), (-40, 34, -9), (32, 30, 7), (104, 34, -5), (-74, 88, 12), (-2, 90, -6), (70, 86, 9), (-108, 138, -8), (-38, 144, 8), (36, 140, -11), (106, 142, 6), (-72, 194, -5), (0, 196, 10), (72, 190, -8)))
        s += beher(x, yb, w, h, 0, ic=ickap(x, yb, w, h + 200, ic) + tm)
        s += "".join(el(x + sx * (w / 2 - 6), yb - 20 - i * 22, 5, 9, "#ffffff", "#a9c9da", 1.5, .95) for sx in (-1, 1) for i in range(10))
    elif tur == "erime":
        ic = "".join(kup(x + a, yz + b, 38, c, .94) for a, b, c in ((-104, 14, 10), (-34, 8, -12), (30, 16, 14), (108, 10, -8), (-72, 72, -6), (0, 76, 10), (66, 70, -12)))
        s += beher(x, yb, w, h, su, SU, ic=ic + tm)
    elif tur == "kaynama":
        dal = yol(f"M{x-w/2+5} {yz+6}" + "".join(f"q12 {-20 if i % 2 == 0 else -8} {(w-10)/12:.1f} 0" for i in range(12)) + f"V{yb}H{x-w/2+5}z", SU, "#fff", 3)
        s += beher(x, yb, w, h, su, SU, ic=ickap(x, yb, w, h, dal + kabarcik(int(x - w / 2 + 20), int(yz + 24), int(x + w / 2 - 20), int(yb - 26), 46, th, (6, 17), "#3f86b0")) + tm) + buhar(x, yb - h - 14, 80, 4, 62, "#a9b8c2")
    else:
        s += beher(x, yb, w, h, su, SU, ic=(kabarcik(int(x - w / 2 + 24), int(yb - 26), int(x + w / 2 - 24), int(yb - 14), 18, th, (3, 5.5), "#3f86b0") + kabarcik(int(x - w / 2 + 24), int(yb - 70), int(x + w / 2 - 24), int(yb - 30), 6, th + 1, (2.5, 4), "#3f86b0") if tur == "ilik" else "") + tm)
    return s
w, h = 440, 600; zem = masa(w, h, 520, "#e6eaed", "#d8e4ec")
R["P18"] = paneller([zem + isibeher(220, 520, t, th, d) for t, th, d in (("erime", 2, .26), ("buz", 3, .2), ("kaynama", 5, .86), ("su", 1, .55))], w, h)
w, h = 580, 660; zem = masa(w, h, 570, "#5d6b76", "#f0e8da")
R["P55"] = paneller([zem + g(isibeher(0, 0, t, th, d, tx=-70, knob=.35, tb=345), 290, 570, 1.18) for t, th, d in (("ilik", 4, .7), ("buz", 6, .2), ("erime", 8, .26))], w, h)
# P28: soğuyan naftalin tüpü
w, h = 560, 660
def tup28(tur):
    s = duvar(w, h, "#dbe6ea") + dik(0, 600, w, 60, "#c79c70", c="none", k=0) + cizgi(0, 600, w, 600, K, 3) + statif(110, 600, 560, 190, 450); x, y, W_, H_ = 320, 570, 170, 480; T = -365
    tm = termometre(0, -122 if tur == "karma" else -60, 415 if tur == "karma" else 480, {"kati": .5, "sivi": .74, "karma": .62}[tur]); siv = dik(-90, T, 180, 380, "#d6eaf0", c="none", k=0, op=.95) + el(0, T, 81, 12, "#e6f4f8", "#fff", 3)
    if tur == "sivi": ic = siv + tm + cizgi(48, -330, 48, -120, "#fff", 8, op=.7)
    elif tur == "kati": ic = tm + kristal(-84, T, 84, 0, 26, 4, 0)
    else:
        D = f"M-90 {T-6}H-52C-40 -330-60 -260-46 -190C-44 -130-34 -112 0 -108C34 -112 46 -130 46 -190C58 -260 40 -330 52 {T-6}H90V10H-90z"
        ic = siv + tm + kirpyol(kristal(-90, T - 4, 90, 4, 24, 7, 0), D) + yol(D, c="#8f8b80", k=3)
    return s + tup(x, y, W_, H_, 0, ic=tupic(ic, W_, H_ + 200)) + cene(x, 150, W_)
R["P28"] = paneller([tup28("kati"), tup28("sivi"), tup28("karma")], w, h)
# P31: kısık ve açık ateşte kaynayan su
w, h = 850, 760; T = 640
def ates(buyuk):
    s = duvar(w, h, "#e9e2d2") + g(fayans(w, 330, 86, "#f7f9f9", "#cdd8dc"), 0, T - 330) + dik(0, T - 342, w, 14, "#8a939b", k=2.5) + dik(0, T, w, h - T, "#c3ccd2", c="none", k=0) + cizgi(0, T, w, T, K, 4) + g(el(0, 0, 32, renk="#3b4654") + dik(-6, -33, 12, 36, "#fff", 3, k=2), 425, 702, 1, 75 if buyuk else -75)
    s += golge(425, T + 2, 160) + yol(f"M320 {T}Q324 {T-24} 366 {T-26}H484Q526 {T-24} 530 {T}z", "#4a5560") + dik(360, T - 38, 130, 14, "#7b8791", 4) + yol(f"M275 {T}V{T-104}M575 {T}V{T-104}", c=K, k=10)
    if buyuk:
        s += "".join(alev(373 + i * 26, T - 34, 80 if i % 2 else 92) for i in range(5)) + "".join(ayna(k_, 425) if q else k_ for q in (0, 1) for k_ in [yol(f"M362 {T-38}C330 {T-70} 262 {T-84} 226 {T-150}C214 {T-104} 250 {T-60} 330 {T-34}z", "#3f8fe0", "none", 0, .9) + yol(f"M356 {T-42}C330 {T-62} 280 {T-76} 248 {T-112}C250 {T-84} 280 {T-56} 332 {T-38}z", "#c9ecff", "none", 0, .9)])
    else: s += "".join(alev(372 + i * 13.2, T - 34, 24) for i in range(9))
    s += dik(262, T - 112, 326, 12, "#3b4654", 4); a = 230; n = 74 if buyuk else 24
    dal = "M-232 -238" + "".join(f"q14 {-(26 if buyuk else 9) if i % 2 == 0 else -(12 if buyuk else 4)} 29 0" for i in range(16)) + "V20H-232z"
    ic = yol(dal, "#9fd3f2", "#fff", 4) + kabarcik(-205, -226, 205, -26, n, 5, (6, 17) if buyuk else (4, 10), "#4a90b8") + termometre(-120, -34, 430, .62)
    s += tencere(425, T - 112, 460, 290, .78, ic) + termometre(305, T - 146, 430, .62) + dik(286, T - 418, 38, 30, "#3b4654", 5)
    return s + (buhar(470, T - 420, 170, 6, 48, "#a3b3be") if buyuk else buhar(490, T - 420, 80, 2, 70, "#b8c6d0"))
R["P31"] = paneller([ates(0), ates(1)], w, h)
# su banyosunda tüp
def banyo(x, y, ic, W_, H_, tw=96, th=430, bw=330, bh=300, kap=None, sx=-250, kol=250, dolu=.5, kabar=True, ky=None):
    """y: ısıtıcı üstü (beher tabanı). Kıskaç termometredeki sütunun bittiği yeri kapatır."""
    s = beher(x, y, bw, bh, .78, SU, ic=kabarcik(int(x - bw / 2 + 20), int(y - 60), int(x + bw / 2 - 20), int(y - 14), 14, 3, (3, 6), "#3f86b0") if kabar else "")
    return s + tup(x, y - 32, tw, th, 0, ic=tupic(ic, tw, th + 300))
# P37
w, h = 850, 800; T = 720
def p37(cok):
    s = masa(w, h, T, "#b98556", "#dfe6f0") + isitici(470, T, 400, 96) + statif(130, T, 690, 340, 516); yb = T - 96
    tm = termometre(0, -26, 560, .682)
    if cok: ic = dik(-60, -258, 120, 270, "#d3e6ec", c="none", k=0) + el(0, -258, 47, 8, "#e9f5f8", "#fff", 2.5) + tm + kristal(-56, -128, 56, 4, 18, 6, 6)
    else: ic = dik(-60, -88, 120, 100, "#d3e6ec", c="none", k=0) + el(0, -88, 47, 8, "#e9f5f8", "#fff", 2.5) + tm + cizgi(28, -70, 28, -34, "#fff", 6)
    return s + banyo(470, yb, ic, w, h, 104, 430, 350, 330) + cene(470, T - 516, 104)
R["P37"] = paneller([p37(0), p37(1)], w, h)
# P45: termometrenin yeri
w, h = 580, 760; T = 670; zem = masa(w, h, T, "#dfe4e8", "#e9e3ee")
def p45(n):
    x = 330; yb = T - 90; W_, H_ = 340, 330; s = zem + isitici(x, T, 370, 90)
    if n == 1:
        s += statif(80, T, 640, 160, 560); kb = "".join(kup(x + a, yb - b, 54, c) for a, b, c in ((-6, 48, 6), (94, 50, -8), (44, 126, 10), (118, 134, -5), (-30, 128, -12)))
        return s + beher(x, yb, W_, H_, 0, ic=ickap(x, yb, W_, H_, kb) + termometre(x - 90, yb - 5, 520, .55)) + cene(x - 90, T - 560, 22)
    if n == 2:
        s += statif(80, T, 640, 230, 560); ic = g(cubuk(480), x + 104, yb - 262, 1, -76) + ickap(x, yb, W_, H_ + 40, parca(x - 170, yb - 262, x + 170, yb - 4, 30, tohum=5, tumsek=16))
        # hazne buzun ortasında: önündeki buz kaldırılmış gibi pencere
        return s + beher(x, yb, W_, H_, 0, ic=ic + el(x - 20, yb - 136, 34, 40, "#eaf7fd", "#7fb2ce", 2.5) + termometre(x - 20, yb - 118, 420, .16)) + cene(x - 20, T - 560, 22)
    blok = "M-112 -236L-84 -270H118L146 -236V-16Q146 -6 132 -6H-98Q-112 -6-112 -16z"
    ic = g(yol(blok, "#c2e3f4", "#5f9dc0", 4) + yol("M-112 -236L-84 -270H118L146 -236z", "#eefaff", "#5f9dc0", 3.5) + yol("M-84 -200L-30 -126M-80 -110L-54 -74M50 -194L104 -112M-20 -84L40 -28M90 -60L118 -30", c="#fff", k=8, op=.8), x, yb)
    return s + beher(x, yb, W_, H_, 0, ic=ic) + g(termometre(0, 0, 292, .6), x - 157, yb - 262, 1, 88)
R["P45"] = paneller([p45(i) for i in (1, 2, 3)], w, h)
# P49: geçersiz karşılaştırma
w, h = 850, 800; T = 720; zem = masa(w, h, T, "#8c98a2", "#f1ead8")
a = zem + isitici(425, T, 580, 120, .85); yb = T - 120; a += beher(425, yb, 500, 440, 0, ic=ickap(425, yb, 500, 480, parca(172, yb - 408, 678, yb - 4, 36, tohum=9, tumsek=26)) + el(425, yb - 210, 36, 46, "#eaf7fd", "#7fb2ce", 2.5) + termometre(425, yb - 188, 385, .16))
b = zem + statif(150, T, 650, 300, 500) + sacayak(450, T, 230, 176) + ispirto(450, T, True, .92); yb = T - 192
b += beher(450, yb, 210, 180, .75, SU) + tup(450, yb - 20, 62, 330, 0, ic=tupic(termometre(0, -12, 430, .4) + kristal(-32, -48, 32, 4, 13, 2, 4), 62, 600)) + cene(450, T - 500, 62)
R["P49"] = paneller([a, b], w, h)
# P51: araştırma malzemeleri
W, H = 1900, 980; s = tezgah(W, H, 200, "#eef1f3", "#e8dcc8")
s += "".join(beher(140 + i * 205, 470, 175, 220, 0) for i in range(3)) + "".join(isitici(780 + i * 270, 470, 235, 100, .1, False) for i in range(3)) + g(cubuk(290), 1530, 330, 1.1, -78) + g(kepce(), 1680, 400, 1.15, -14)
yig = kirpyol(parca(120, 560, 470, 760, 30, tohum=3, tumsek=66), "M150 700C156 630 210 592 296 592S436 630 440 700A146 40 0 0 1 150 700z"); s += tas(295, 850, yig, 172)
s += tarti(840, 860, 390) + "".join(g(termometre(0, 0, 330, .25), 1115 + i * 70, 880, 1, 0) for i in range(3)) + kronometre(1395, 770, 84, "#4f9a6b") + yat(defter(260, 300, "#ffffff", "kare", "#7a5aa8"), 1700, 740, 1.08, 6, .74, 140) + yat(kalem(210), 1700, 900, 1.1, -8, .9)
R["P51"] = (W, H, s)
# P59: üç farklı miktar
w, h = 570, 760; T = 690
def p59(kat):
    s = duvar(w, h, "#e6efe6") + dik(0, T, w, h - T, "#4a5560", c="none", k=0) + cizgi(0, T, w, T, K, 3) + isitici(330, T, 320, 88, .5) + statif(80, T, 660, 250, 470); yb = T - 88
    return s + banyo(330, yb, termometre(0, -14, 520, .1) + kristal(-46, -78 * kat, 46, 4, 16, kat, 5), w, h, 88, 390, 290, 300, kabar=False) + cene(330, T - 470, 88)
R["P59"] = paneller([p59(i) for i in (1, 2, 3)], w, h)
# P60: kaynama noktası malzemeleri
W, H = 1900, 1000; s = tezgah(W, H, 260, "#d9e2e0", "#f0e2d8")
s += g(golge(0, 3, 82) + yol("M-76 -12Q-76 0-62 0H62Q76 0 76 -12V-170C76 -214 34 -216 32 -244V-274H-32V-244C-34 -216-76 -214-76 -170z", "#9a5a2c", k=4) + dik(-42, -312, 84, 44, "#2f3b46", 6) + cizgi(-54, -166, -54, -30, "#fff", 9, op=.5) + yol("M-72 -120H72V-10H-72z", "#7a4320", "none", 0, .55), 150, 500)
s += el(420, 500, 84, 18, "#c79c70", K, 4) + balon(420, 498, 108, 130) + el(420, 484, 66, 12, "none", "#8d6239", 6, .9)
s += statif(760, 500, 440, 150, 340) + yol("M890 160q44 -30 66 0M890 160q44 30 66 0", c=K, k=9) + manto(1180, 500, 300, 190) + g(termometre(0, 0, 360, .2), 1420, 500, 1.1) + kronometre(1660, 390, 100, "#b05a8c")
r = random.Random(4); tb = "".join(g(cokgen([(-14, -8), (0, -15), (14, -6), (12, 9), (-4, 14), (-15, 6)], "#ffffff", "#8b98a4", 2.5), 210 + a, 690 + b, 1, r.randint(0, 180)) for a, b in ((-50, 0), (-16, -12), (20, 2), (54, -8), (-32, 16), (4, 20), (40, 20)))
s += tas(210, 800, tb, 130) + gozluk(690, 780, 400, "#e0a040") + yat(defter(270, 320, "#ffffff", "kare", "#3f8f83"), 1240, 750, 1.2, -7, .72, 170) + yat(kalem(240), 1590, 770, 1.2, -28, .8)
R["P60"] = (W, H, s)
bas(__file__, R)
