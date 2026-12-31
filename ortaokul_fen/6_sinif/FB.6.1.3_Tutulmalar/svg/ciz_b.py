"""FB.6.1.3 Tutulmalar, ikinci grup: P35 P51"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
R = {}
def aytut(x, y, r, R0, dx, dy, renk="#3a3036", op=.9):
    """Dolunay + Dünya gölgesi (yarıçap R0*r, merkezi (dx,dy)*r)."""
    i = yid(); return el(x, y, r * 1.35, renk="#f5e9b8", c="none", k=0, op=.13) + ay(x, y, r, 22, 5, k=0, hac=.12) + el(x, y, r, renk="#ffeeb0", c="none", k=0, op=.35) + f'<clipPath id="{i}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#{i})">' + el(x + dx * r, y + dy * r, R0 * r, renk=renk, c="none", k=0, op=op) + el(x + dx * r, y + dy * r, R0 * r, renk="none", c="#6d5a52", k=5, op=.6) + "</g>" + el(x, y, r, renk="none", c="#8f8a78", k=2)
def gece(W, H, a="#0c1430", b="#27355f", n=90, t=4): d, u = grad(a, b); return d + dik(0, 0, W, H, u, c="none", k=0) + yildizlar(W, int(H * .7), n, t)
def p35():
    W, H = 1700, 980; q = random.Random(8); s = gece(W, H, n=110)
    for i, x in enumerate(range(-20, W, 150)):   # uzak mahalle
        h = q.randint(90, 230); s += dik(x, 800 - h, 138, h + 200, "#1b2444", c="#121932", k=3) + "".join(dik(x + 20 + c * 38, 822 - h + r * 44, 20, 24, "#f4cf6a" if q.random() < .4 else "#2c3862", c="none", k=0) for c in range(3) for r in range(int(h / 44)))
    s += aytut(1160, 330, 235, 3, -2.2, 2.27)
    s += dik(0, 820, W, 160, "#8c8f9c", k=4) + dik(0, 0, 90, H, "#6d6377", k=4) + dik(0, 0, 60, H, "#594f64", c="none", k=0)
    # masa + defter
    s += dik(1010, 712, 330, 18, "#a8744a", 5, k=4) + "".join(dik(x, 730, 16, 190, "#8a5c38", 2, k=4) for x in (1034, 1300)) + g(yol("M-120 0L-96-26H104L120 0z", "#fdfbf2", k=4) + cizgi(2, -26, 0, 0, K, 3) + yol("M-84-8H-14M-78-16H-12M18-8H94M18-16H88", c="#9db4c8", k=3) + g(dik(0, -4, 92, 8, "#e8b93c", 2, k=2.5), -40, -14, 1, -14), 1176, 712)
    s += kisi("#4f9d8a", "#39455e", "#3a2a1e", arka=True, sol=(-20, 146), sag=(108, 104), b=1.42).join(['<g transform="translate(560,952)">', '</g>'])
    # korkuluk önde değil: çocuğun iki yanında, eli üstünde
    s2 = dik(90, 640, 1610, 20, "#c9ccd6", 4, k=4) + "".join(dik(x, 660, 10, 170, "#aeb3c2", 2, k=3) for x in range(120, W, 62))
    k_ = s.rfind('<g transform="translate(560,952)">'); return W, H, s[:k_] + s2 + s[k_:]
R["P35"] = p35()
def p51():
    w, h = 760, 700; W, H = 1720, 900; q = random.Random(2)
    s = dik(0, 0, W, H, "#c8965f", c="none", k=0) + "".join(el(q.randint(0, W), q.randint(0, H), q.uniform(2, 8), q.uniform(2, 6), q.choice(["#a87443", "#dcb07c", "#95653a"]), "none", 0, .7) for _ in range(900)) + dik(8, 8, W - 16, H - 16, "none", 6, "#7a4f2c", 18)
    d, u = grad("#161d38", "#4a4a66", orta="#2b3050"); a = d + dik(0, 0, w, h, u, c="none", k=0) + dik(0, 396, w, 70, "#d58a55", c="none", k=0, op=.55)
    a += "".join(el(x, y, r, renk="#fff", c="none", k=0) for x, y, r in ((90, 90, 4), (170, 250, 3), (620, 90, 4.5), (690, 260, 3), (560, 330, 2.6), (250, 60, 2.6)))
    a += bulanik(yol("M380 20Q400 120 480 150Q640 150 690 180Q560 230 490 260Q440 340 380 410Q340 330 270 260Q170 240 80 210Q200 150 280 140Q350 110 380 20z", "#eef2ff", "none", 0, .5), 16) + bulanik(el(380, 200, 118, renk="#ffffff", c="none", k=0, op=.8), 10) + el(380, 200, 92, renk="#ffffff", c="none", k=0) + el(380, 200, 87, renk="#07090f", c="none", k=0)
    a += yol(f"M0 {452}Q200 {416} 400 {444}T{w} {430}V{h}H0z", "#2c3440", k=3) + dik(0, 480, w, 220, "#7d6a35", c="none", k=0) + "".join((lambda x, y, b: yol(f"M{x} {y+70*b:.0f}Q{x+3} {y+30*b:.0f} {x+q.randint(-6,8)} {y:.0f}", c="#a98f45", k=3 * b) + el(x + 2, y - 8 * b, 5 * b, 15 * b, "#cbb05a", "#6d5a25", 1.6))(q.randint(-5, w), y, .55 + (y - 480) / 260) for y in range(486, 690, 9) for _ in range(20))
    b = gece(w, h, "#0a1028", "#253a66", 60, 7) + el(400, 186, 118, renk="#d8683a", c="none", k=0, op=.2) + ay(400, 186, 92, 20, 5, k=0, hac=.25) + el(400, 186, 92, renk="#b8431c", c="none", k=0, op=.68) + yol("M0 440Q110 330 230 400Q330 320 470 396Q590 340 760 420V470H0z", "#141d38", k=3)
    d, u = grad("#1c2d55", "#0d1734"); b += d + dik(0, 460, w, 240, u, c="none", k=0) + "".join(el(400 + q.randint(-14, 14), 480 + i * 17, 70 - i * 3 + q.randint(-12, 12), 5, "#c9552b", "none", 0, .75 - i * .04) for i in range(12)) + "".join(yol(f"M{q.randint(0,w)} {q.randint(480,690)}h{q.randint(40,120)}", c="#4c669c", k=3, op=.6) for _ in range(26))
    b += g(el(0, 8, 150, 14, "#000", "none", 0, .3) + yol("M-140-34Q-120 14-70 16H80Q126 12 146-40Q80-18 0-18T-140-34z", "#8a5a36", "#23170d", 4) + yol("M-126-22Q-60-2 0-2T132-24", c="#c08a57", k=5) + dik(-60, -30, 14, 16, "#6b4428", k=2) + dik(30, -28, 14, 14, "#6b4428", k=2) + cizgi(-20, -20, -150, 30, "#c9a26e", 6) + cizgi(40, -20, 170, 26, "#c9a26e", 6), 180, 610, 1)
    for x, ic, d_ in ((58, a, -1.2), (902, b, 1.2)):
        i = yid(); s += f'<g transform="translate({x},100) rotate({d_} {w/2} {h/2})">' + dik(-14, -8, w + 48, h + 40, "#000", 4, "none", 0, .22) + dik(-24, -24, w + 48, h + 48, "#fdfdfb", 3, k=3) + f'<clipPath id="{i}"><rect width="{w}" height="{h}"/></clipPath><g clip-path="url(#{i})">{ic}</g>' + dik(0, 0, w, h, "none", 0, k=2.5) + el(w / 2 + 4, -4, 15, renk="#000", c="none", k=0, op=.2) + el(w / 2, -12, 15, renk="#d63a2f", k=3) + el(w / 2 - 4, -16, 4, renk="#fff", c="none", k=0) + '</g>'
    return W, H, s
R["P51"] = p51()
def p21():
    w, h, X, Y, r = 840, 860, 560, 170, 74; q = random.Random(12)
    d, u = grad("#0f1734", "#5b6488", orta="#232d52"); a = d + dik(0, 0, w, h, u, c="none", k=0) + "".join(yol(f"M{x}-{0}m0 {y-11}l3 8 8 3-8 3-3 8-3-8-8-3 8-3z", "#fff", "none", 0) for x, y in ((250, 130), (760, 330)))
    a += dik(0, 470, w, 90, "#2b4668", c="none", k=0) + cizgi(0, 470, w, 470, "#8fa3c4", 3, op=.6) + bulanik(el(X, Y, r * 1.75, renk="#dfe6ff", c="none", k=0, op=.45), 20) + bulanik(el(X, Y, r * 1.2, renk="#ffffff", c="none", k=0, op=.9), 7) + el(X, Y, r + 4, renk="#ffffff", c="none", k=0) + el(X, Y, r, renk="#05070c", c="none", k=0)
    # antik tiyatro: denize açılan basamaklar
    c = yid(); a += dik(0, 528, w, h - 528, "#4e4a3f", c="none", k=0) + f'<clipPath id="{c}"><rect y="528" width="{w}" height="{h-528}"/></clipPath><g clip-path="url(#{c})">'
    for i in range(9): a += el(420, 528, 700 - i * 52, 372 - i * 30, ("#8b8372", "#787060")[i % 2], "#3b372f", 4)
    a += "".join(cizgi(420 + 232 * math.cos(t), 528 + 118 * math.sin(t), 420 + 700 * math.cos(t), 528 + 372 * math.sin(t), "#3b372f", 9, op=.55) for t in (.45, 1.0, 1.57, 2.14, 2.69)) + el(420, 528, 226, 116, "#a59b84", "#3b372f", 4) + '</g>'
    a += dik(0, 520, w, 14, "#8c8473", 2, "#3b372f", 4) + "".join(dik(x, 380, 34, 150, "#8c8473", 3, "#3b372f", 4) + dik(x - 9, 366, 52, 18, "#9c9482", 2, "#3b372f", 4) for x in (60, 148, 700, 780))
    goz = lambda y, m: g(dik(-38, -13, 34, 24, m, 3, K, 3) + dik(4, -13, 34, 24, m, 3, K, 3) + cizgi(-6, -4, 6, -4, K, 5), 11 if y > -430 else 0, y)
    a += kisi("#c2566a", "#3d4b66", "#4a2f1d", True, sol=(-22, 150), sag=(112, -96), bakis=1, on="", b=1.15).join(['<g transform="translate(290,846)">', goz(-442, "#2a2f36").join(['<g transform="scale(1.15)">', '</g>']) + '</g>'])
    d, u = grad("#93b3cc", "#d5e2ea"); b = d + dik(0, 0, w, h, u, c="none", k=0)
    b += bulanik(el(X, Y, r * 1.5, renk="#fff3b8", c="none", k=0, op=.6), 16) + el(X, Y, r, renk="#ffd21f", c="#e39a12", k=2)
    i = yid(); b += f'<clipPath id="{i}"><circle cx="{X}" cy="{Y}" r="{r}"/></clipPath><g clip-path="url(#{i})">' + el(X + 13, Y + 4, r, renk="#0b0d12", c="none", k=0) + '</g>' + yol(f"M{X} {Y-r}A{r} {r} 0 0 1 {X} {Y+r}", c="#4a5a68", k=2)
    # tepedeki kale ve kent
    b += yol("M330 560Q470 420 600 400T900 470V600H330z", "#a5a08c", k=3) + yol("M520 424V376h14v12h14v-12h14v12h14v-12h14v12h40v-34h12v10h12v-10h12v10h12v-10h12v34h34v-12h14v12h14v-12h14v56z", "#c9b48f", k=3.5) + cizgi(658, 358, 658, 300, K, 4) + yol("M658 300q22-10 40 0t30 0v26q-14 8-30 0t-40 0z", "#c9d2d8", k=2.5)
    for x, W_, H_, c in ((-20, 120, 330, "#d8c3a4"), (100, 110, 250, "#c4d0d6"), (210, 130, 290, "#e2d3bd"), (340, 100, 190, "#cbbfb0"), (440, 120, 150, "#d9ddd3"), (560, 110, 170, "#d8c3a4"), (670, 180, 210, "#c9ced6")):
        b += dik(x, 640 - H_, W_, H_, c, 2, k=3.5) + "".join(dik(x + 14 + k_ * 34, 660 - H_ + j * 44, 20, 24, "#7f9db3", 1, k=2) for k_ in range(int((W_ - 14) / 34)) for j in range(int(H_ / 46)))
    b += dik(0, 640, w, 230, "#b9b6ae", c="none", k=0) + cizgi(0, 640, w, 640, K, 4) + "".join(cizgi(0, y, w, y, "#9a978f", 3) for y in (676, 722, 786)) + "".join(cizgi(420 + t * 90, 640, 420 + t * 220, h, "#9a978f", 3) for t in range(-6, 7))
    b += golge(620, 800, 180) + yol("M450 740H790L760 806H480z", "#dcd8cd", k=5) + el(620, 740, 170, 26, "#8fcdf0", K, 5) + "".join(yol(f"M620 640Q{620+t*60} 600 {620+t*110} 738", c="#ffffff", k=8, op=.9) + yol(f"M620 640Q{620+t*60} 600 {620+t*110} 738", c="#6fb6dd", k=3) for t in (-1, -.5, .5, 1)) + dik(606, 640, 28, 100, "#dcd8cd", 4, k=4)
    b += kisi("#4f8fc0", "#4a4238", "#2f2620", False, sol=(-22, 150), sag=(22, 150), bakis=1, b=1.15).join(['<g transform="translate(250,846)">', goz(-400, "#2a2f36").join(['<g transform="scale(1.15)">', '</g>']) + '</g>'])
    return paneller([a, b], w, h)
R["P21"] = p21()
bas(__file__, R)
