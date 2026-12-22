import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svciz import *; from svciz import _id
R = {}
r = random.Random(4)

# ---------------- ortak yardımcılar
def tezgah(W, H, y, renk, arka, kenar=46, desen=""):
    """Derinliği olan masa üstü: arka çizgi y, önde kalınlık."""
    return duvar(W, H, arka) + desen + dik(0, y, W, H - y, renk, c="none", k=0) + dik(0, y, W, 10, "#fff", c="none", k=0, op=.3) + cizgi(0, y, W, y, K, 3) + dik(0, H - kenar, W, kenar, "#000", c="none", k=0, op=.16) + cizgi(0, H - kenar, W, H - kenar, K, 2.5)
def ahsap(W, H, y, c="#a87846", tohum=1):
    q = random.Random(tohum); s = ""
    for _ in range(16):
        a, b, u = q.randint(-50, W), q.randint(y + 20, H - 60), q.randint(140, 420); s += yol(f"M{a} {b}q{u*.25}-6 {u*.5} 0t{u*.5} 0", c=c, k=2, op=.45)
    return s
def kronometre(x, y, b=1, renk="#f2b632", don=0):
    s = golge(0, 2, 62) + dik(-9, -150, 18, 20, "#6b7782", 4) + g(dik(-8, -84, 16, 18, "#6b7782", 4), 0, -66, 1, 42) + g(dik(-8, -84, 16, 18, "#6b7782", 4), 0, -66, 1, -42)
    s += el(0, -66, 66, renk=renk, k=4) + el(0, -66, 52, renk="#3b4654", k=2) + dik(-40, -88, 80, 40, "#cfe0cf", 5) + cizgi(-30, -80, -14, -80, "#fff", 4, op=.8) + el(-18, -32, 6, renk="#e2574c", k=2) + el(18, -32, 6, renk="#7fc08a", k=2)
    return g(s, x, y, b, don)
def damlalik(x, y, b=1, don=0, ic=None):
    s = el(110, 13, 120, 7, "#000", "none", 0, .13) + yol("M60-11H190Q202-10 210-5L252-3V3L210 5Q202 10 190 11H60z", "#e6f2f8") + (yol("M150-8H190Q202-7 210-3L250-1V1L210 3Q202 7 190 8H150z", ic, "none", 0) if ic else "")
    return g(s + cizgi(72, -5, 185, -5, "#fff", 4) + yol("M64-15H50C28-26-14-22-16 0C-14 22 28 26 50 15H64z", "#c9564a") + yol("M0-10q16-8 34-4", c="#fff", k=4, op=.6), x, y, b, don)
def gozluk(x, y, b=1, renk="#2f78b7"):
    p = "M-150-70Q-156-112-112-114H112Q156-112 150-70L138-24Q130 0 96 0H58Q30-2 20-26Q0-50-20-26Q-30-2-58 0H-96Q-130 0-138-24z"
    s = golge(0, 3, 150) + yol("M-148-86C-190-120-120-150 0-150S190-120 148-86", c=K, k=20) + yol("M-148-86C-190-120-120-150 0-150S190-120 148-86", c="#56616c", k=14)
    s += yol(p, "#d7ecf7", K, 18, .95) + yol(p, "none", renk, 11) + yol("M-112-88L-128-46M-88-92L-110-32", c="#fff", k=8, op=.85) + yol("M60-92L42-50", c="#fff", k=8, op=.85) + "".join(dik(a, -112, 22, 9, "#fff", 3, k=2, op=.8) for a in (-70, -11, 48))
    return g(s, x, y, b)
def pbardak(x, y, w=100, h=120, renk="#f4f7f9"):
    """Boş saydam plastik bardak (yivli)."""
    a, c = w / 2, w * .37; s = golge(0, 2, w * .5) + yol(f"M{-a} {-h}L{-c} 0H{c}L{a} {-h}z", renk, op=.7) + yol(f"M{-a*.94} {-h*.72}H{a*.94}M{-a*.9} {-h*.62}H{a*.9}", c="#8fa3b1", k=2.5) + el(0, -h, a + 4, 9, "#ffffff") + el(0, -h, a - 5, 5, "#dfe8ee", "#8fa3b1", 1.5) + el(0, -5, c - 5, 4, "none", "#8fa3b1", 2)
    return g(s + cizgi(-a + 16, -h * .52, -c + 10, -14, "#fff", 6), x, y)
def kase(x, y, w=230, h=100, su=0, renk="#8fcdf0", ic=""):
    a = w / 2; p = f"M{-a} {-h}C{-a} {-h*.3} {-a*.6} {-8} {-a*.35} -8H{a*.35}C{a*.6} -8 {a} {-h*.3} {a} {-h}z"; i = _id()
    s = golge(0, 2, a * .7) + dik(-a * .36, -9, a * .72, 9, "#dcebf3", 3) + f'<path d="{p}" {CAM}/><clipPath id="{i}"><path d="{p}"/></clipPath>'
    if su: yb = -h * su; gx = a * (.72 + .28 * su); s += f'<g clip-path="url(#{i})">' + dik(-a, yb, w, -yb - 9, renk, c="none", k=0, op=.75) + el(0, yb, gx, w * .045, renk, "#fff", 2.5) + '</g>'
    return g(s + ic + yol(p, k=4) + el(0, -h, a, w * .06, "#fff", K, 3, .35) + yol(f"M{-a+16} {-h+22}Q{-a*.82} {-h*.4} {-a*.55} {-24}", c="#fff", k=6, op=.8), x, y)
def havan(x, y, b=1, renk="#b8bcc0"):
    s = golge(0, 3, 92) + g(yol("M-9 0L-12-150Q-12-176 0-176T12-150L9 0z", "#cfd3d6") + cizgi(-4, -150, -3, -40, "#fff", 4, op=.7), 14, -60, 1, 34)
    s += el(0, -120, 100, 18, "#8d9297")
    s += g(yol("M-10 0L-12-120H12L10 0z", "#cfd3d6", "none", 0), 14, -60, 1, 34)
    s += yol("M-100-120C-98-50-62-26-34-22L-46-4Q-46 0-40 0H40Q46 0 46-4L34-22C62-26 98-50 100-120A100 18 0 0 1-100-120z", renk) + yol("M-84-88C-78-56-58-42-44-38", c="#fff", k=8, op=.6)
    q = random.Random(3); s += "".join(el(q.randint(-60, 70), q.randint(-84, -46), q.choice([2, 3]), renk="#7d8388", c="none", k=0, op=.7) for _ in range(16))
    return g(s, x, y, b)
def tuplar(x, y, n, ara=74, w=44, h=210, renk="#c08a57"):
    s = tupluk(x, y, n, ara, 130, renk)
    for i in range(n): s += tup(x + (i - (n - 1) / 2) * ara, y - 17, w, h, 0)
    return s + tupluk_on(x, y, n, ara, 130)

# ---------------- P09, P37: çeper kesitleri
def kas(y, h, w, tur, a="#d98880", b="#b5544c", th=1):
    q = random.Random(th); i = _id(); s = f'<clipPath id="{i}"><rect x="-10" y="{y}" width="{w+20}" height="{h}"/></clipPath><g clip-path="url(#{i})">' + dik(-10, y, w + 20, h, a, c="none", k=0)
    if tur == "boy":
        n = max(2, int(h / 15))
        for j in range(n): yy = y + (j + .5) * h / n; s += yol(f"M-10 {yy}" + "".join(f"q35-{q.randint(5,9)} 70 0t70 0" for _ in range(int(w / 140) + 2)), c=b, k=3, op=.75) + "".join(el(q.randint(0, w), yy + 6, 7, 2.5, "#7c2f3a", "none", 0, .7) for _ in range(5))
    elif tur == "halka":
        for j in range(int(h / 24) + 1):
            for t in range(int(w / 38) + 2): cx, cy = t * 38 + (19 if j % 2 else 0), y + 13 + j * 24; s += el(cx, cy, 17, 10.5, "#e7a39b", b, 2) + el(cx + q.randint(-5, 5), cy, 3, 2.5, "#7c2f3a", "none", 0, .8)
    else:
        for t in range(int((w + h) / 20) + 2): s += yol(f"M{t*20-h} {y+h+4}q{h*.4}-{h*.25} {h*.5}-{h*.5}t{h*.5}-{h*.55}", c=b, k=3, op=.8)
        s += "".join(el(q.randint(0, w), q.randint(int(y) + 8, int(y + h) - 8), 7, 2.6, "#7c2f3a", "none", 0, .7, 'transform-box="fill-box"') for _ in range(18))
    return s + "</g>" + cizgi(-10, y, w + 10, y, K, 2.5)
def zar(d, ic="#fbd5cf", ep="#f0a39c"):
    """Epitel: hücre sınırları ve çekirdekleriyle kalın kenar."""
    return yol(d, ic, K, 25) + yol(d, "none", ep, 20) + yol(d, "none", "#a8504e", 18, .5, 'stroke-dasharray="2 13" style="stroke-linecap:butt"').replace('stroke-linecap="round"', "") + yol(d, "none", "#8c3d63", 6, .8, 'stroke-dasharray="1 14" stroke-dashoffset="-7"')
def ince(w, H, y0, boylar, gen, ara, ic="#fbd5cf", ep="#f0a39c", alt="#fbe3dc", kaslar=((60, "halka"), (40, "boy")), yassi=False, lum="#fffaf1", yd=54):
    n = len(boylar); ad = gen + ara; x0 = (w - n * ad) / 2; d = f"M-40 {y0}H{x0}"; dam = ""; mav = ""
    ya, yv = y0 + yd, y0 + yd + 42
    for i, h in enumerate(boylar):
        a = x0 + i * ad + ara / 2; b = a + gen; m = (a + b) / 2; t = y0 - h; e = ((i * 37) % 11 - 5) * (0 if yassi else 1.6)
        if yassi: d += f"L{a-ara*.3} {y0}C{a+gen*.1} {y0} {a+gen*.12} {t} {m} {t}S{b-gen*.1} {y0} {b+ara*.3} {y0}"
        else: d += f"Q{a} {y0} {a} {y0-ara*.6}C{a} {y0-h*.5} {a+e} {y0-h*.6} {a+e} {t+gen/2}A{gen/2} {gen/2} 0 0 1 {b+e} {t+gen/2}C{b+e} {y0-h*.6} {b} {y0-h*.5} {b} {y0-ara*.6}Q{b} {y0} {b+ara/2} {y0}"
        u = gen * .17; tt = t + 26 + u if not yassi else y0 + 14
        if yassi:
            dam += yol(f"M{m-u} {ya}V{y0+22}Q{m-u} {y0+13} {m} {y0+13}", c="#d32f2f", k=5); mav += yol(f"M{m} {y0+13}Q{m+u} {y0+13} {m+u} {y0+22}V{yv}", c="#3a6fc4", k=5)
        else:
            dam += yol(f"M{m-u} {ya}V{y0-h*.35}Q{m-u+e} {y0-h*.6} {m-u+e} {tt}Q{m-u+e} {tt-u} {m+e} {tt-u}", c="#d32f2f", k=5); mav += yol(f"M{m+e} {tt-u}Q{m+u+e} {tt-u} {m+u+e} {tt}Q{m+u+e} {y0-h*.6} {m+u} {y0-h*.35}V{yv}", c="#3a6fc4", k=5)
            dam += "".join(yol(f"M{m-u+e*k} {y0-h*q}l{2*u}-10", c="#8a4fa0", k=3) for q, k in ((.3, .3), (.48, .6), (.66, 1), (.8, 1)) if h * (1 - q) > gen * .7)
    s = dik(-5, 0, w + 10, H, lum, c="none", k=0) + dik(-10, y0, w + 20, H - y0, alt, c="none", k=0) + zar(d + f"H{w+40}V{y0+400}H-40z", ic, ep)
    yk = H - sum(q[0] for q in kaslar); s += dik(-10, y0 + 14, w + 20, yk - y0 - 14, alt, c="none", k=0, op=.75)
    s += mav + yol(f"M-10 {yv}q{w*.25} 10 {w*.5} 0t{w*.55} 0", c=K, k=25) + yol(f"M-10 {yv}q{w*.25} 10 {w*.5} 0t{w*.55} 0", c="#5b8bd6", k=19) + dam + yol(f"M-10 {ya}q{w*.25} 10 {w*.5} 0t{w*.55} 0", c=K, k=21) + yol(f"M-10 {ya}q{w*.25} 10 {w*.5} 0t{w*.55} 0", c="#e0524c", k=15)
    for j, (h, t) in enumerate(kaslar): s += kas(yk, h, w, t, th=j + 2); yk += h
    return s
R["P09"] = paneller([ince(840, 680, 420, [300, 325, 290, 330, 310, 335, 295, 320, 305], 66, 24),
                     ince(840, 680, 420, [34, 22, 40, 16, 30, 20, 36, 18, 28], 66, 24, yassi=True)], 840, 680)
def mide(w, H):
    y0 = 250; d = f"M-40 {y0}C40 {y0} 50 {y0-100} 130 {y0-100}S215 {y0-6} 262 {y0-6}S330 {y0-120} 410 {y0-120}S480 {y0-4} 530 {y0-4}S600 {y0-90} {w+40} {y0-90}"
    s = dik(0, 0, w, H, "#fffaf1", c="none", k=0) + zar(d + f"V{H}H-40z", "#f8c9bd", "#eb9a8c") + dik(-10, 330, w + 20, H, "#f8c9bd", c="none", k=0)
    s += yol(f"M-10 292q170 18 340-4t330 0", c="#e0524c", k=11) + yol(f"M-10 314q170 18 340-4t330 0", c="#5b8bd6", k=11)
    return s + kas(345, 140, w, "egik", "#dc8a7d", "#a8483f", 1) + kas(485, 160, w, "halka", "#cf7468", "#a8483f", 2) + kas(645, 155, w, "boy", "#dc8a7d", "#a8483f", 3)
dondur = lambda s, w: f'<g transform="translate({w},0) rotate(90)">{s}</g>'
R["P37"] = paneller([dondur(mide(640, 800), 800), dondur(ince(640, 800, 480, [330, 355, 320, 350, 335, 360, 325], 65, 26.4, "#fde0c8", "#f4b58c", "#fdeee0", ((52, "halka"), (38, "boy")), yd=80), 800)], 800, 640)

# ---------------- P11 kumaş boru
def boru(w, h, xb):
    yo = 262; xp = xb - 82; f = lambda x: 36 + 28 * math.exp(-((x - xb) / 44) ** 2) - 28 * math.exp(-((x - xp) / 24) ** 2)
    X = list(range(34, w - 33, 4)); ust = [(x, round(yo - f(x), 1)) for x in X]; alt = [(x, round(yo + f(x), 1)) for x in reversed(X)]
    s = duvar(w, h, "#f4efe6") + dik(0, 372, w, h - 372, "#7fa7a0", c="none", k=0) + cizgi(0, 372, w, 372)
    for x in (52, w - 52): s += golge(x, 392, 44) + dik(x - 36, 378, 72, 14, "#8a5a36", 3) + dik(x - 7, 300, 14, 80, "#a9713f", 2) + yol(f"M{x-24} {282}Q{x} {322} {x+24} {282}v16Q{x} {336} {x-24} {298}z", "#a9713f")
    s += el(xb, yo, 55, renk="#f28a1d") + cokgen(ust + alt, "#dfe6f3", K, 3.5, .42)
    s += "".join(yol(f"M{x} {yo-f(x)+3:.0f}Q{x+7} {yo} {x} {yo+f(x)-3:.0f}", c="#7c8fb5", k=1.6, op=.7) for x in range(44, w - 38, 9)) + "".join(yol("M" + "L".join(f"{x} {yo+f(x)*t:.1f}" for x in X), c="#7c8fb5", k=1.2, op=.5) for t in (-.6, -.2, .2, .6))
    s += el(34, yo, 9, 36, "#c3cde2") + el(w - 34, yo, 9, 36, "#c3cde2") + el(xb - 20, yo - 24, 14, 8, "#fff", "none", 0, .6)
    pad = yol("M-17 0Q-19-14-26-26V-58Q-26-66-18-66H18Q26-66 26-58V-26Q19-14 17 0Q0 8-17 0z", "#4f7fb5") + yol("M-14-54V-28", c="#fff", k=6, op=.5) + dik(-8, -108, 16, 42, "#aab4bc", 2) + dik(-22, -122, 44, 16, "#56616c", 6)
    s += g(pad, xp, yo - 9) + g(pad, xp, yo + 9, "1,-.72")
    return s + ok(xb - 95, 70, xb + 95, 70, "#3b4654", 8)
R["P11"] = paneller([boru(580, 440, x) for x in (196, 314, 432)], 580, 440)

# ---------------- P18, P39: pankreas ve onikiparmak
def onikiparmak(d, k=92, uclar=(), c="#f2a7ae"):
    s = yol(d, c=K, k=k + 7).replace('stroke-linecap="round"', 'stroke-linecap="butt"') + yol(d, c=c, k=k).replace('stroke-linecap="round"', 'stroke-linecap="butt"')
    s += yol(d, c="#d9808b", k=k * .8, op=.45, ek='stroke-dasharray="4 26"').replace('stroke-linecap="round"', "") + yol(d, c="#fbd3d5", k=k * .34, op=.55).replace('stroke-linecap="round"', 'stroke-linecap="butt"')
    return s + "".join(el(x, y, k * .17, k * .5 + 2, "#c96a78") + el(x + 2, y, k * .09, k * .34, "#8f3f4f", "none", 0) for x, y in uclar)
def lop(kume, tohum, x0, x1, y0, y1, c="#c99a35", n=60):
    q = random.Random(tohum); return f'<g clip-path="url(#{kume})">' + "".join(yol(f"M{a} {b}q{q.randint(8,18)} {q.randint(10,20)} {q.randint(28,44)} {q.randint(-6,6)}", c=c, k=3, op=.55) for a, b in ((q.randint(x0, x1), q.randint(y0, y1)) for _ in range(n))) + "</g>"
def p18():
    W, H = 1700, 1000; dg, u = grad("#a8553c", "#7c3524"); s = dg
    pan = "M590 640C640 590 720 600 770 640C850 690 960 660 1070 620C1180 580 1290 560 1370 585C1420 605 1400 650 1350 665C1240 695 1130 740 1010 775C900 805 800 800 730 815C650 835 580 800 565 740C558 700 565 665 590 640z"; i = _id()
    s += yol(pan, "#f3d27a", K, 4) + f'<clipPath id="{i}"><path d="{pan}"/></clipPath>' + lop(i, 5, 560, 1390, 570, 820)
    s += onikiparmak("M700 560H570Q478 560 478 650V790Q478 885 575 885H880", 92, [(700, 560), (880, 885)])
    kc = "M300 300C290 150 470 66 730 72C930 76 1130 98 1300 132C1370 150 1352 206 1280 232C1110 290 960 306 850 372C740 440 590 482 450 462C350 446 306 392 300 300z"
    # safra yolları
    for c, k in ((K, 21), ("#6da544", 14)): s += yol("M790 330C800 430 790 470 786 520C780 600 740 690 660 716L528 722", c=c, k=k) + yol("M650 474C690 510 740 520 786 512", c=c, k=k)
    s += "".join(yol("M1340 622C1200 640 1080 700 950 722C840 742 720 738 640 730L528 728", c=c, k=k) for c, k in ((K, 19), ("#ffef9e", 12)))
    s += yol("M650 474C690 510 740 520 786 512", c="#6da544", k=14)
    s += yol(kc, u, K, 4) + yol("M900 78C880 170 870 260 846 372", c="#5f2618", k=5, op=.7) + yol("M360 240C390 160 500 116 640 112", c="#e2a088", k=16, op=.45) + yol("M960 126q140 6 250 30", c="#e2a088", k=12, op=.35)
    s += yol("M660 484C620 500 540 530 470 510C396 488 376 416 424 392C480 366 548 404 594 430C632 450 684 456 660 484z", "#5f9e3f", K, 4) + yol("M420 430q14 50 76 58", c="#bfe09a", k=10, op=.7)
    # safra kesesi karaciğerin önünde, ucu karaciğerin altından görünsün
    s += el(528, 724, 9, 12, "#8f3f4f", K, 2)
    s += isaret("yildiz", 1460, 110, 1130, 180, 30) + isaret("ucgen", 200, 560, 450, 470, 30) + isaret("daire", 1500, 800, 1180, 680, 28) + isaret("kare", 230, 800, 470, 780, 28)
    return W, H, duvar(W, H, "#ffffff") + s
R["P18"] = p18()
def p39():
    W, H = 1700, 850; i = _id(); q = random.Random(8)
    pan = "M560 300C610 240 700 232 760 270C850 330 960 320 1080 270C1200 216 1360 170 1490 190C1580 206 1590 280 1510 318C1380 372 1240 420 1110 480C980 536 860 540 780 580C690 628 590 610 560 520C540 450 532 350 560 300z"
    s = duvar(W, H, "#fbfcfa") + yol(pan, "none", K, 30) + yol(pan, "#f0c274", "#f0c274", 23)
    s += "".join(el(a, b, q.randint(16, 25), q.randint(13, 20), "#f6d493", "#cf9a45", 2) for a, b in _nokta(q, 300))
    s += onikiparmak("M1010 130H560Q388 130 388 290V560Q388 725 560 725H1120", 140, [(1010, 130), (1120, 725)], "#eeb0a2")
    # kanal: tıkaçtan önce şişkin
    ka = "M1500 262C1350 270 1230 350 1100 400C980 446 860 440 660 440"
    s += yol("M1360 300l-30-60M1240 350l-44-66M1220 360l40 56M1060 414l-36-70M1010 430l30 64M880 442l-26-80", c=K, k=17) + yol(ka, c=K, k=28) + "".join(yol(p, c="#ffe45c", k=k) for p, k in (("M1360 300l-30-60M1240 350l-44-66M1220 360l40 56M1060 414l-36-70M1010 430l30 64M880 442l-26-80", 10), (ka, 21)))
    s += yol("M960 440C860 446 860 402 730 396C640 392 610 412 590 440C610 474 640 488 730 484C860 478 860 446 960 440z", "#ffe45c", K, 4) + yol("M940 432C860 440 900 446 960 442", c="#ffe45c", k=14) + yol("M660 412q70-10 130 6", c="#fff", k=8, op=.8)
    s += dik(452, 426, 130, 28, "#fff6c4", 3, k=3.5) + dik(446, 429, 12, 22, "#8f3f4f", 3, k=2)
    s += el(572, 440, 31, 30, "#56616c", K, 4) + el(562, 429, 9, 6, "#fff", "none", 0, .5)
    return W, H, s + isaret("yildiz", 1000, 612, 582, 450, 27)
def _nokta(q, n):
    """Pankreas gövdesi içindeki lopçuk merkezleri (eksen boyunca)."""
    P = [(620, 420, 150), (760, 425, 125), (900, 430, 95), (1050, 385, 88), (1200, 325, 78), (1350, 275, 66), (1500, 252, 42)]; o = []
    for _ in range(n):
        t = q.random() * 5.99; j = int(t); f = t - j; a, b = P[j], P[j + 1]; x = a[0] + (b[0] - a[0]) * f; y = a[1] + (b[1] - a[1]) * f; h = a[2] + (b[2] - a[2]) * f
        o.append((round(x), round(y + q.uniform(-1, 1) * h)))
    return o
R["P39"] = p39()

# ---------------- P22 kilitli poşet (üstten)
def poset(son):
    w, h = 800, 600; q = random.Random(6); s = dik(0, 0, w, h, "#d8b184", c="none", k=0) + "".join(cizgi(0, y, w, y, "#8a6238", 3, op=.55) for y in (150, 300, 450)) + ahsap(w, h, 0, "#a87846", 9)
    p = "M120 92Q400 80 684 92Q700 300 688 520Q400 536 116 520Q100 300 120 92z"; i = _id()
    s += yol(p, "#000", "none", 0, .16, 'transform="translate(10,14)"') + yol(p, "#eaf4f9", K, 4, .82) + f'<clipPath id="{i}"><path d="{p}"/></clipPath><g clip-path="url(#{i})">'
    if not son:
        s += yol("M100 440C200 400 300 452 420 424S600 440 710 408V540H100z", "#a9d8ef", "#ffffff", 3, .75)
        for a, b, d in ((205, 250, 12), (330, 215, -20), (455, 262, 30), (590, 222, -8), (270, 362, -30), (395, 372, 14), (520, 372, -14), (632, 340, 24), (190, 455, 40), (468, 470, -34), (610, 462, 6)):
            s += g(yol("M-46-34Q-50-44-36-44L34-42Q46-42 45-30L47 28Q48 40 36 40L-34 42Q-46 42-45 30z", "#fbf0d4", K, 3) + yol("M-46-32Q-50-44-36-44L34-42Q46-42 45-31", c="#b9793f", k=9) + "".join(el(q.randint(-32, 32), q.randint(-22, 30), q.randint(3, 6), q.randint(2, 4), "#e3cd9c", "#cbb079", 1.5) for _ in range(9)), a, b, 1, d)
    else:
        s += yol("M150 240C210 176 330 214 430 186S640 190 664 268S640 420 662 480S430 520 300 506S130 520 138 430S110 300 150 240z", "#ecd9ae", "#b99c62", 4)
        s += "".join(yol(f"M{q.randint(170,560)} {q.randint(230,480)}q{q.randint(20,40)}-{q.randint(8,22)} {q.randint(50,90)} 0", c="#cfb47b", k=5, op=.8) for _ in range(17)) + "".join(el(q.randint(180, 630), q.randint(230, 480), q.randint(4, 9), q.randint(3, 6), "#f7ebcd", "#cfb47b", 1.5) for _ in range(26))
        s += yol("M175 268q60-40 130-20M480 232q80-14 130 20", c="#fff", k=10, op=.6)
    s += "</g>" + yol("M118 128Q400 116 687 128M117 146Q400 134 688 146", c="#2f78b7", k=7) + yol("M150 178L190 500M640 190L664 330", c="#fff", k=9, op=.55) + yol("M660 520l-40-46M128 500l44-40", c="#8fa9b8", k=3, op=.8)
    if son: s += yol("M330 164l24 34M520 160l-18 30M690 300l-40 14M112 330l36-8", c="#8fa9b8", k=4)
    return s + dik(662, 106, 44, 52, "#e2574c", 8)
R["P22"] = paneller([poset(0), poset(1)], 800, 600)

# ---------------- P23 lab tezgâhı (koyu)
W, H = 1800, 760
R["P23"] = (W, H, tezgah(W, H, 330, "#5b6b78", "#e9f1f4") + tuplar(330, 470, 4, 88, 56, 300) + beher(760, 480, 230, 270, .5, "#f3f1ea") + pbardak(1050, 480, 130, 160)
  + gozluk(1450, 500, 1.35) + yol("M470 590L860 570L900 690L440 700z", "#fbfbf8", K, 3) + yol("M500 604L836 588M486 640L860 628M474 676L880 664", c="#d3d9dc", k=2.5, op=1) + damlalik(520, 640, 1.15, -4) + kronometre(1140, 690, 1.15, "#e2574c"))

# ---------------- P24 iki tüp
def ekmek(x, y, b, don=0, th=1):
    q = random.Random(th); return g(yol(f"M{-b/2} {-b*.42}Q{-b*.48} {-b/2} {-b*.36} {-b/2}L{b*.4} {-b*.48}Q{b/2} {-b*.46} {b*.48} {-b*.34}L{b/2} {b*.4}Q{b*.48} {b/2} {b*.38} {b*.48}L{-b*.4} {b/2}Q{-b/2} {b*.48} {-b*.48} {b*.36}z", "#fdf6e0", "#8a6a3a", 3) + "".join(el(round(q.uniform(-.36, .36) * b), round(q.uniform(-.34, .34) * b), round(q.uniform(.03, .07) * b, 1), round(q.uniform(.02, .05) * b, 1), "#e8d6a8", "#cdb47c", 1.4) for _ in range(15)), x, y, 1, don)
def p24():
    W, H = 1500, 820; s = tezgah(W, H, 610, "#dfe5e9", "#dcebe6"); q = random.Random(2)
    for j, x in enumerate((375, 1125)):
        h, sw = 590, 190; yb = -(h - 10) * .62
        ic = g(dik(-9, 0, 18, 330, "#c7d0d7", 9, k=3) + cizgi(-3, 10, -3, 316, "#fff", 4, op=.7), 52, -h - 20, 1, 3)
        if not j: ic += ekmek(-22, yb + 18, 96, -7) + yol(f"M-90 {yb+4}Q-40 {yb+12} 24 {yb+4}", c="#fff", k=3, op=.8)
        else:
            for _ in range(130):
                a, b = q.uniform(-78, 78), q.uniform(yb + 8, -16)
                if b > -88 and abs(a) > 78 * math.sqrt(max(0, 1 - ((b + 88) / 88) ** 2)) - 8: continue
                z = q.uniform(5, 10); ic += g(yol(f"M{-z} {-z*.5}L{z*.2} {-z*.9}L{z} {-z*.1}L{z*.5} {z*.8}L{-z*.7} {z*.6}z", "#fdf6e0", "#a8874f", 1.8), round(a), round(b), 1, q.randint(0, 90))
        s += golge(x, 752, 190) + dik(x - 158, 250, 26, 460, "#c08a57", 3) + dik(x + 132, 250, 26, 460, "#c08a57", 3) + dik(x - 178, 206, 356, 48, "#d3a070", 6) + dik(x - 170, 706, 340, 46, "#c08a57", 6) + tup(x, 718, sw, h, .62, "#a9d3e2", ic)
        s += g(dik(-62, -74, 124, 74, "#f4f6f7", 14) + dik(-46, -60, 92, 38, "#cfe0cf", 5) + el(0, -11, 5, renk="#e2574c", k=2) + cizgi(-36, -52, -16, -52, "#fff", 4), x + 88, 716 - h - 26 + 8)
    return W, H, s
R["P24"] = p24()

# ---------------- P26 çoraptan süzme
def corap(son):
    w, h = 800, 640; s = duvar(w, h, "#fdf3e4") + "".join(cizgi(x, 0, x, 520, "#f2dfc1", 3) for x in range(40, 800, 90)) + dik(0, 520, w, 120, "#6fa3b8", c="none", k=0) + cizgi(0, 520, w, 520)
    s += statif(130, 560, 500, 250, 452) ; q = random.Random(5); x = 380
    kum = "M352 122C346 170 336 190 322 226C296 290 292 356 330 388C356 410 404 410 430 388C468 356 464 290 438 226C424 190 414 170 408 122z" if not son else "M352 122C348 170 346 196 338 226C330 262 336 276 332 306C326 350 338 384 362 392C376 398 386 398 398 392C422 384 434 350 428 306C424 276 430 262 422 226C414 196 412 170 408 122z"
    i = _id(); s += kase(x, 582, 330, 140, .42 if son else 0)
    s += f'<clipPath id="{i}"><path d="{kum}"/></clipPath><g clip-path="url(#{i})">' + dik(280, 100, 200, 310, "#f2e6d6", c="none", k=0)
    yb = 214 if not son else 262; s += dik(280, yb, 200, 220, "#b98b55" if not son else "#8f6334", c="none", k=0) + (el(x, yb, 62, 9, "#cfa670", "#fff", 2) if not son else yol(f"M300 {yb+6}q20-16 40-4t40-6t40 6t50-4V300H300z", "#8f6334", "none", 0))
    for _ in range(60 if not son else 90): s += el(q.randint(296, 466), q.randint(yb + 14, 400), q.randint(5, 10), q.randint(4, 7), q.choice(["#e4c796", "#d3ad72"]) if not son else q.choice(["#c89a5c", "#a97840"]), "#7b5526", 1.5)
    if not son: s += yol("M306 300q30-10 60 0t60 0t60 0M306 350q30-10 60 0t60 0t60 0", c="#e8d3ae", k=4, op=.7)
    s += "".join(cizgi(a, 100, a - 150, 410, "#fff", 1.6, op=.45) + cizgi(a - 150, 100, a, 410, "#fff", 1.6, op=.45) for a in range(290, 640, 13)) + "</g>"
    s += yol(kum, "none", K, 4) + dik(342, 92, 76, 34, "#e2574c", 5) + "".join(cizgi(a, 96, a, 122, "#fff", 3, op=.6) for a in (356, 368, 392, 404))
    if son:
        pad = yol("M0-62Q14 0 0 62Q-6 74-20 74H-44Q-56 74-56 62V-62Q-56-74-44-74H-20Q-6-74 0-62z", "#7fb069") + dik(-112, -14, 56, 28, "#aab4bc", 3) + dik(-134, -34, 22, 68, "#56616c", 6) + yol("M-40-54V40", c="#fff", k=7, op=.5)
        s += g(pad, 334, 312) + g(pad, 426, 312, "-1,1")
        s += "".join(yol(f"M{a} {b}q-10 16 0 20q10-4 0-20z", "#8fcdf0", "#4a90b8", 2.5) for a, b in ((352, 402), (380, 408), (408, 400), (366, 446), (396, 452), (380, 486)))
    return s
R["P26"] = paneller([corap(0), corap(1)], 800, 640)

# ---------------- P42 lab (beyaz tezgâh)
def damsise(x, y, b=1):
    s = golge(0, 2, 50) + yol("M-46-10V-98Q-46-116-24-120V-136H24V-120Q46-116 46-98V-10Q46 0 36 0H-36Q-46 0-46-10z", "#8a4b1f") + yol("M-34-94V-20", c="#e0a566", k=7, op=.7) + dik(-28, -160, 56, 28, "#2b333b", 4) + "".join(cizgi(a, -156, a, -136, "#6b7782", 2.5) for a in (-18, -6, 6, 18)) + yol("M-14-160V-180C-20-196-18-222 0-222S20-196 14-180V-160z", "#2b333b") + yol("M-6-208v24", c="#fff", k=4, op=.5)
    return g(s, x, y, b)
def banyo(x, y, w=340, h=190):
    L = x - w / 2; T = y - h; yb = T + 48; s = golge(x, y + 3, w * .52) + dik(L, T, w, h, "#e8f3f8", 14, c="none", k=0, op=.7) + yol(f"M{L+5} {yb}H{L+w-5}V{y-16}Q{L+w-5} {y-5} {L+w-16} {y-5}H{L+16}Q{L+5} {y-5} {L+5} {y-16}z", "#8fcdf0", "#fff", 2, .8)
    s += termometre(x + 70, y - 22, 300, .42, don=8)
    s += yol(f"M{L} {T}V{y-14}Q{L} {y} {L+14} {y}H{L+w-14}Q{L+w} {y} {L+w} {y-14}V{T}", k=4) + dik(L - 12, T - 10, w + 24, 16, "#dfeaf0", 7) + cizgi(L + 20, T + 26, L + 20, y - 26, "#fff", 8, op=.7)
    return s
def kalem(x, y, b=1, don=0, renk="#2f5fa8"):
    s = el(110, 16, 112, 6, "#000", "none", 0, .14) + dik(0, -13, 150, 26, "#f4f6f7", 8) + dik(120, -15, 90, 30, renk, 9) + dik(140, -20, 60, 7, renk, 3, k=2) + dik(-6, -10, 12, 20, renk, 4) + cizgi(16, -6, 104, -6, "#fff", 5)
    return g(s, x, y, b, don)
W, H = 1800, 800
R["P42"] = (W, H, tezgah(W, H, 350, "#e4e8ea", "#cfe0ea") + dik(60, 40, 520, 180, "#bcd2df", 6, c="#8fa9b8") + cizgi(320, 40, 320, 220, "#8fa9b8", 3) + banyo(250, 500, 380, 200) + mezur(560, 500, 76, 350, 0) + tuplar(980, 500, 6, 84, 52, 270, "#b77f4c") + beher(1500, 505, 220, 250, .55, "#f5f3ec")
  + pbardak(1690, 610, 120, 150) + damsise(1325, 712, 1.05) + kronometre(180, 712, 1.1, "#4c9f8b") + damlalik(420, 660, 1.2, 5) + kalem(850, 660, 1.15, -6))
# ince: iyot şişesi tüplüğün önünde

# ---------------- P47 şeritler
def serit(x, y, w, h, tur):
    q = random.Random(7); s = dik(x + 8, y + 10, w, h, "#000", 8, c="none", k=0, op=.15)
    if tur == 0: s += dik(x, y, w, h, "#dceef7", 6, op=.75) + yol(f"M{x+20} {y+h-16}L{x+70} {y+16}M{x+60} {y+h-16}L{x+110} {y+16}M{x+w-90} {y+h-16}L{x+w-40} {y+16}", c="#fff", k=9, op=.9)
    elif tur == 1: s += dik(x, y, w, h, "#f1e6cf", 3) + "".join(cizgi(x + a, y + 4, x + a, y + h - 4, "#c9b588", 1.4, op=.7) for a in range(8, w, 8)) + "".join(cizgi(x + 4, y + a, x + w - 4, y + a, "#c9b588", 1.4, op=.7) for a in range(8, h, 8))
    else:
        s += dik(x, y, w, h, "#f3b9a0", 8)
        for a in range(int(w / 15)):
            for b in range(int(h / 14)): s += yol(f"M{x+11+a*15:.0f} {y+15+b*14}c-7-13 13-13 6 0", "#f9d3c1", "#c2714f", 2)
    return s
def cimbiz(x, y, b=1, don=0):
    return g(el(110, 26, 115, 7, "#000", "none", 0, .14) + yol("M0 0Q100-34 230-4L228 2Q110-12 20 6z", "#c3ccd3") + yol("M0 0Q100 34 230 8L228 2Q110 14 20-4z", "#aab4bc") + el(4, 0, 12, 9, "#8b98a4") + "".join(cizgi(100 + i * 10, 14, 100 + i * 10, 20, K, 2) for i in range(5)), x, y, b, don)
def mzaman(x, y, b=1):
    s = golge(0, 2, 70) + yol("M-72-18Q-72-140 0-140T72-18Q72 0 54 0H-54Q-72 0-72-18z", "#e2574c") + el(0, -66, 50, renk="#fff") + "".join(cizgi(42 * math.sin(a), -66 - 42 * math.cos(a), 34 * math.sin(a), -66 - 34 * math.cos(a), K, 3) for a in (i * math.pi / 6 for i in range(12))) + el(0, -66, 20, renk="#e2574c") + g(yol("M-5 0L0-38L5 0z", "#2b333b", K, 1), 0, -66, 1, 0) + dik(-14, -154, 28, 16, "#56616c", 4) + yol("M-56-60Q-54-116-14-126", c="#fff", k=6, op=.5)
    return g(s, x, y, b)
W, H = 1800, 860
R["P47"] = (W, H, tezgah(W, H, 270, "#e0bd8c", "#f3f6ee") + ahsap(W, H, 280, "#b98d55", 5) + "".join(kase(x, 440, 330, 150, .6) for x in (240, 620, 1000)) + mezur(1330, 445, 80, 370, 0) + mzaman(1590, 440, 1.35)
  + "".join(serit(x, 555, 400, 155, i) for i, x in enumerate((60, 510, 960))) + cimbiz(1450, 640, 1.25, -14))

# ---------------- P51 kavanozlar
def yag(tur):
    w, h = 540, 640; q = random.Random(tur + 11); x, y, kw, kh = 270, 590, 350, 470; L, Rr = x - kw / 2 + 5, x + kw / 2 - 5
    s = duvar(w, h, "#f0ece4") + dik(0, 530, w, 110, "#fbfbfa", c="none", k=0) + cizgi(0, 530, w, 530, K, 3); ic = ""
    if tur == 0:
        ic = dik(L, 330, Rr - L, 44, "#f2c230", c="none", k=0, op=.95) + el(x, 374, (Rr - L) / 2, 7, "#e0a91c", "#fff", 1.5) + el(x, 330, (Rr - L) / 2, 9, "#f8d862", "#fff", 2) + yol(f"M{L+30} 352h70", c="#fff", k=6, op=.6)
        su, c = (260) / 410, "#a6d8f2"
    elif tur == 1:
        ic = dik(L, 330, Rr - L, 16, "#f2c230", c="none", k=0) + el(x, 330, (Rr - L) / 2, 9, "#f8d862", "#fff", 2) + "".join(el(L + 22 + i * 38, 346, 22, 13, "#f2c230", "none", 0) for i in range(8))
        for a, b, z in ((140, 392, 22), (196, 412, 30), (262, 390, 24), (326, 418, 29), (392, 394, 23), (156, 462, 19), (236, 472, 24), (300, 486, 17), (372, 468, 22), (190, 520, 13), (342, 530, 14), (270, 540, 9), (410, 440, 11), (408, 516, 9)): ic += el(a, b, z, z * .9, "#f5cb42", "#b98a14", 2.5) + el(a - z * .35, b - z * .35, z * .22, z * .16, "#fff", "none", 0, .9)
        su, c = 260 / 410, "#a6d8f2"
    else:
        ic = "".join(el(q.randint(int(L) + 8, int(Rr) - 8), q.randint(340, 574), q.choice([1.6, 2, 2.6]), renk=q.choice(["#e9c44c", "#fff8dc", "#dcb440"]), c="none", k=0) for _ in range(620)) + el(x, 330, (Rr - L) / 2, 9, "#fbf3d2", "#fff", 2) + "".join(el(a, b, z, z * .6, "#fff", "#cdbf90", 1.5, .8) for a, b, z in ((130, 327, 8), (146, 331, 5), (398, 328, 9), (382, 331, 5), (300, 326, 5)))
        su, c = 260 / 410, "#efe5bd"
    i = _id(); ic = f'<clipPath id="{i}"><rect x="{L}" y="300" width="{Rr-L}" height="{y-305}" rx="18"/></clipPath><g clip-path="url(#{i})">{ic}</g>'
    ka = "#4c7fb0"; s += kavanoz(x, y, kw, kh, su, c, ka, ic)
    return s + "".join(cizgi(x - 140 + a * 20, 126, x - 140 + a * 20, 148, "#000", 2, op=.2) for a in range(15))
R["P51"] = paneller([yag(0), yag(1), yag(2)], 540, 640)

# ---------------- P53 mutfak masası
def kraker(x, y, a=92):
    b = a * .42; s = el(x, y + 9, a, b, "#b27a34") + el(x, y, a, b, "#e8b566")
    s += "".join(el(x + a * .9 * math.cos(t), y + b * .9 * math.sin(t), 5, 3, "#d29a48", "none", 0) for t in (i * math.pi / 14 for i in range(28)))
    return s + "".join(el(x + a * u, y + b * v, 5, 3, "#8a5a24", "none", 0) for u, v in ((0, 0), (.36, 0), (-.36, 0), (.18, .42), (-.18, .42), (.18, -.42), (-.18, -.42), (.55, .42), (-.55, .42), (.55, -.42), (-.55, -.42), (.7, 0), (-.7, 0))) + yol(f"M{x-a*.7} {y-b*.45}Q{x-a*.3} {y-b*.85} {x+a*.1} {y-b*.86}", c="#fbe0ac", k=6, op=.8)
def kasik(x, y, b=1, don=0):
    return g(el(150, 18, 150, 7, "#000", "none", 0, .15) + yol("M0 0C6-30 62-36 92-8L270-9Q292-9 292 0T270 9L92 8C62 36 6 30 0 0z", "#cfd6db") + el(44, 0, 34, 18, "#b4bec6", "#8b98a4", 2) + yol("M24-6q16-10 32-6M110-2H262", c="#fff", k=4), x, y, b, don)
W, H = 1800, 800
fay = "".join(dik(x + (55 if (y // 85) % 2 else 0), y, 110, 85, "none", 0, c="#c9dccb", k=3) for y in range(0, 340, 85) for x in range(-110, 1800, 110))
R["P53"] = (W, H, tezgah(W, H, 330, "#b9784a", "#eaf3e6", desen=fay) + ahsap(W, H, 340, "#8a5230", 12) + havan(330, 500, 1.65) + bardak(760, 490, 190, 280, .62) + bardak(1010, 490, 190, 280, .62) + kronometre(1500, 480, 1.6, "#5b8bd6")
  + el(1010, 652, 270, 82, "#000", "none", 0, .16) + el(1000, 636, 270, 82, "#ffffff", K, 4) + el(1000, 634, 200, 56, "#f3f6f7", "#b9c6cd", 3) + kraker(905, 622) + kraker(1098, 630) + kasik(1370, 640, 1.25, -8))
bas(__file__, R)
