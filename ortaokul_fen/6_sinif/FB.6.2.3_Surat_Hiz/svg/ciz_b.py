"""FB.6.2.3 Sürat ve hız, ikinci grup: P16 P19 P30 P34"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
R = {}
def yuzucu(renk, b=1):  # üstten, başı +x
    s = "".join(kn(f"M-56 {t*14}L-128 {t*20}", TEN, 20, 3) + el(-136, t * 20, 13, 7, TEN, k=3) for t in (-1, 1)) + kn("M10 -34Q50 -60 96 -38", TEN, 18, 3) + kn("M10 34Q-20 66 -62 54", TEN, 18, 3) + yol("M-64-24Q-10-40 26-38Q40 0 26 38Q-10 40-64 24Q-74 0-64-24z", TEN, k=3.5) + yol("M-70-24Q-54-30-36-32V32Q-54 30-70 24Q-80 0-70-24z", "#2f5fa8", k=3.5) + el(48, 0, 30, 27, renk, k=4) + yol("M30-14Q48-22 66-12", c="#fff", k=5, op=.7)
    return g(s, 0, 0, b)
def p16():
    w, h = 880, 560; L = []; x0, x1, y0, y1 = 70, 810, 90, 470; q = random.Random(1)
    for i in (0, 1):
        s = dik(0, 0, w, h, "#e6dccb", c="none", k=0) + "".join(cizgi(x, 0, x, h, "#d3c7b2", 2.5) for x in range(0, w, 56)) + "".join(cizgi(0, y, w, y, "#d3c7b2", 2.5) for y in range(0, h, 56)) + dik(x0 - 22, y0 - 22, x1 - x0 + 44, y1 - y0 + 44, "#f7f7f4", 8, k=5) + dik(x0, y0, x1 - x0, y1 - y0, "#4fb0de", 2, k=4) + "".join(yol(f"M{q.randint(x0+8,x1-90)} {q.randint(y0+16,y1-8)}q18-9 36 0t36 0", c="#a9e0f5", k=4, op=.7) for _ in range(20))
        s += "".join(el(x, 196, 11, 8, "#d9443a" if (j // 3) % 2 else "#fff", k=2.5) for j, x in enumerate(range(x0 + 12, x1, 23)))
        nk = lambda a, b, y: "".join(el(x, y, 6.5, renk="#fff", c="#2f7ba6", k=1.5) for x in range(a, b, 26))
        if i == 0: s += nk(x0 + 14, x1 - 235, 330) + g(yuzucu("#f2c53d"), x1 - 99, 330)
        else: s += nk(x0 + 14, x1 - 24, 276) + "".join(el(x1 - 26 + 14 * math.sin(t), 326 - 50 * math.cos(t), 6.5, renk="#fff", c="#2f7ba6", k=1.5) for t in (.5, 1.05, 1.57, 2.1, 2.64)) + nk(x0 + 236, x1 - 24, 376) + g(yuzucu("#d9443a"), x0 + 99, 376, 1, 180)
        L.append(s)
    return paneller(L, w, h)
R["P16"] = p16()
def mini(ust, b=1): 
    return g(kn("M0 -20L40 -6", TEN, 17, 3) + kn("M40 -6L74 14", TEN, 14, 3) + kn("M0 -20L6 -70", ust, 34, 3) + kn("M6 -76L40 -46", TEN, 12, 3) + el(12, -112, 25, renk=TEN, k=3.5) + yol("M-14-114Q-16-142 12-142Q36-140 38-120Q20-130 8-122Q0-104-6-104z", "#4a3426", k=3) + el(22, -112, 3.5, renk=K, k=0) + yol("M18-100q7 4 12-1", c="#a9654a", k=2.5), 0, 0, b)
def p19():
    W, H = 1800, 1040; s = gok(W, H, 800, "#8ec9ee", "#eaf6fb", "#e6cda3") + bulut(900, 100, .9) + bulut(1560, 150, 1.1) + "".join(agac(x, 806, h, r) for x, h, r in ((1620, 230, "#5b9a4b"), (1750, 190, "#4f9047"), (1130, 170, "#4f9047")))
    s += yol("M1180 846Q1190 820 1300 820H1640Q1740 822 1744 850Q1740 960 1460 964Q1190 960 1180 846z", "#f7f7f4", k=5) + yol("M1204 850Q1214 838 1310 838H1630Q1716 840 1720 852Q1710 938 1460 942Q1214 936 1204 850z", "#4fb0de", k=4) + "".join(yol(f"M{x} {y}q18-9 36 0t36 0", c="#c9ecf9", k=4) for x, y in ((1320, 890), (1500, 900), (1580, 870), (1420, 920)))
    # kule
    s += "".join(kn(f"M{x} 300V900", "#8a5a36", 20, 4) for x in (110, 300)) + "".join(cizgi(120, y, 290, y + 110, "#8a5a36", 9) + cizgi(290, y, 120, y + 110, "#8a5a36", 9) for y in (330, 520, 710)) + dik(70, 270, 300, 30, "#c08a57", 4, k=5) + cokgen([(60, 90), (220, 20), (380, 90)], "#d9443a", k=5) + cizgi(84, 90, 84, 270, K, 9) + cizgi(356, 90, 356, 200, K, 0.1)
    # sarı kıvrımlı boru (arkada): üç büyük ilmek
    p = "M330 262C520 262 640 300 640 390C640 470 470 480 470 400C470 330 640 330 760 400C860 460 870 560 780 560C690 560 700 450 810 470C940 490 1040 560 1040 650C1040 730 900 730 905 650C910 590 1040 600 1130 690C1200 760 1240 800 1330 846"
    s += "".join(cizgi(x, y, x, 860, "#7d8790", 12) for x, y in ((640, 400), (850, 540), (1030, 660))) + yol(p, c=K, k=62) + yol(p, c="#f2c53d", k=52) + yol(p, c="#fff0a8", k=10, op=.8, ek='transform="translate(-6,-12)"') + yol(p, c="#c9941a", k=52, op=.45, ek='stroke-dasharray="4 44"')
    # mavi düz kaydırak (önde)
    s += "".join(cizgi(x, y, x, 940, "#7d8790", 14) for x, y in ((560, 480), (860, 660))) + yol("M330 316L1270 856L1300 846L340 292z", "#2f7fd0", k=5) + yol("M330 316L1270 856L1262 886L322 344z", "#1f5fa8", k=5)
    s += el(336, 262, 30, 34, "#8a6a1a", K, 5) + g(mini("#3fa65a", .8), 300, 262) + g(mini("#d9443a", .8), 352, 306, 1, 28)
    return W, H, s
R["P19"] = p19()
def motor(x, y, b=1):
    s = golge(0, 0, 130) + "".join(el(a, -36, 36, renk="#2b323a", k=4) + el(a, -36, 20, renk="#c4ccd3", k=3) + el(a, -36, 5, renk=K, k=0) for a in (-86, 90)) + kn("M90-36L66-116", "#aab4bc", 9, 3) + kn("M-86-36L-20-60", "#7d8790", 10, 3) + yol("M-110-96Q-60-104-30-92Q0-120 50-112L72-90L36-52H-30L-60-76z", "#f2c53d", k=4) + yol("M-112-98Q-66-114-28-98L-34-86H-96z", "#2b323a", k=3.5) + dik(-26, -66, 56, 30, "#7d8790", 6, k=4) + el(76, -104, 13, renk="#fff7c0", k=3.5) + kn("M66-116L52-132", "#2b323a", 6, 2)
    s += kn("M-46-104L-6-84L-14-40", "#39455e", 22, 3.5) + kn("M-50-112L-24-172", "#c9504b", 38, 3.5) + kn("M-20-168L10-138L52-134", "#c9504b", 16, 3.5) + el(-8, -208, 29, renk="#e6ebef", k=4) + yol("M2-222Q20-222 21-206Q20-194 4-194z", "#39455e", k=3) + el(-8, -34, 15, 8, "#2b323a", k=3); return g(s, x, y, b)
def kamyon(x, y, b=1):
    s = golge(0, 0, 210) + dik(-196, -196, 260, 154, "#e6edf2", 6, k=5) + "".join(cizgi(a, -190, a, -48, "#b4c0ca", 4) for a in range(-160, 60, 36)) + dik(-200, -52, 390, 20, "#4a5560", 4, k=4) + yol("M72-52V-164H132Q150-164 160-136L176-100L192-92V-52z", "#2f7fd0", k=5) + yol("M100-150H128Q140-150 146-134L158-104H100z", "#cfeafa", k=4) + dik(180, -74, 14, 16, "#fff7c0", 3, k=3) + dik(88, -84, 20, 7, "#e6ebef", 3, k=2)
    return g(s + "".join(el(a, -34, 34, renk="#2b323a", k=4) + el(a, -34, 17, renk="#c4ccd3", k=3) for a in (-140, 130)), x, y, b)
def p30():
    w, h = 1800, 500; X = (330, 900, 1470); L = []
    for m, k_ in ((0, 0), (2, 1)):
        s = gok(w, h, 250, "#a9d8f2", "#eef8fb", "#a9cf8a") + bulut(620, 70, .6) + bulut(1240, 80, .7) + yol("M0 250Q300 200 700 236T1400 226T1800 240V280H0z", "#bcd9a0", "none", 0) + "".join(agac(x, 300, 220, "#5b9a4b") for x in X) + dik(0, 306, w, 194, "#7d8790", c="none", k=0) + dik(0, 300, w, 12, "#d9dee2", 0, k=3) + "".join(dik(x, 398, 84, 9, "#fff", c="none", k=0) for x in range(20, w, 150))
        L.append(s + kamyon(X[k_] - 190 * .8 + 20, 384, .8) + motor(X[m] - 122 + 20, 482, .98))
    return paneller(L, w, h, satir=2)
R["P30"] = p30()
def p34():
    W, H = 1300, 1500; s = gok(W, H, 1180, "#a9d8f2", "#eef8fb", "#4a93c0") + bulut(220, 220, 1) + bulut(1080, 340, .9) + "".join(yol(f"M{x} {y}q22-10 44 0t44 0", c="#a9dcf2", k=4) for x, y in ((40, 1230), (200, 1270), (1100, 1230), (1180, 1290), (60, 1330)))
    q = random.Random(2); s += yol("M120 1440Q200 1320 380 1330H930Q1120 1326 1200 1440L1240 1500H80z", "#9a948b", k=5) + "".join(tas_(x, y, a, a * .5, i, "#b4aea5") for i, (x, y, a) in enumerate(((200, 1420, 60), (330, 1460, 70), (1080, 1430, 64), (960, 1470, 70), (640, 1470, 90))))
    X, yt, yu = 650, 1360, 330; a = lambda y: 200 + (y - yu) / (yt - yu) * 90   # yarı genişlik
    s += yol(f"M{X-a(yu)-34} {yu}H{X+a(yu)+34}L{X+a(yt)+44} {yt}H{X-a(yt)-44}z", "#fbfaf5", k=6); q_ = yid(); D_ = f"M{X-a(yu)-34} {yu}H{X+a(yu)+34}L{X+a(yt)+44} {yt}H{X-a(yt)-44}z"
    s += f'<clipPath id="{q_}"><path d="{D_}"/></clipPath><g clip-path="url(#{q_})">' + "".join(dik(200, y, 900, 170, "#d9443a", c="none", k=0) for y in (420, 760, 1100)) + '</g>' + yol(D_, k=6) + yol(f"M{X-a(yu)} {yu+8}H{X+a(yu)}L{X+a(yt)} {yt-8}H{X-a(yt)}z", "#f3ead9", k=5)
    # merdiven: beş tam tur; arka yarı (soldan sağa), ön yarı (sağdan sola) — asansörün arkasından/önünden geçer
    n, k0 = 5, yt - 30; adim = (yt - 30 - (yu + 30)) / n; ark = on = ""
    def yer(t):  # t tur; ön yüzde soldan başlar
        y = k0 - t * adim; r = a(y) - 34; f = t * 2 * math.pi; return X - r * math.cos(f), y + 26 * math.sin(f), math.sin(f)
    N = 30
    for i in range(n * N):
        t = i / N; x1, y1, d1 = yer(t); x2, y2, _ = yer(t + 1 / N); b_ = (d1 > -1e-6); st = yol(f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}", c=K, k=26 if b_ else 20) + yol(f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}", c="#c9843c" if b_ else "#b99a78", k=19 if b_ else 14) + cizgi(x1, y1 - 8, x1, y1 + 8, K, 2.5)
        if i % 2 == 0: st += cizgi(x1, y1 - 10, x1, y1 - 58, "#5f6b77", 3)
        st += cizgi(x1, y1 - 58, x2, y2 - 58, "#5f6b77", 5)
        if b_: on += st
        else: ark += st
    s += ark + dik(X - 58, yu + 14, 116, yt - yu - 22, "#cfeafa", 0, k=5, op=.72) + "".join(cizgi(X - 58, y, X + 58, y, "#6f9fb8", 3) for y in range(yu + 130, yt, 120)) + cizgi(X, yu + 14, X, yt - 172, K, 5) + on
    s += dik(X - 50, yt - 174, 100, 164, "#e6edf2", 5, k=5) + dik(X - 40, yt - 162, 80, 142, "#fff7dc", 3, k=3) + kisi("#2f6fd0", "#39455e", "#3a2a1e", b=.29).join([f'<g transform="translate({X},{yt-20})">', '</g>'])
    s += dik(X - a(yt) - 46, yt - 160, 48, 152, "#8a5a36", 3, k=5) + dik(X - a(yt) - 44, yt - 12, 2 * a(yt) + 88, 18, "#8d8579", 2, k=5)
    s += kisi("#f08ab4", "#5a4a8a", "#5a3a22", kiz=True, bakis=1, b=.3).join([f'<g transform="translate({X-a(yt)+44},{yt-30})">', '</g>'])
    # lamba odası
    s += dik(X - 270, yu - 26, 540, 34, "#4a5560", 4, k=5) + "".join(cizgi(x, yu - 26, x, yu - 80, K, 4) for x in range(X - 260, X + 261, 52)) + cizgi(X - 264, yu - 80, X + 264, yu - 80, K, 7) + dik(X - 150, yu - 210, 300, 184, "#fff3b0", 2, k=5) + "".join(cizgi(x, yu - 210, x, yu - 26, K, 4) for x in (X - 75, X + 75)) + el(X, yu - 118, 46, renk="#ffd24a", k=5) + yol(f"M{X-180} {yu-206}Q{X} {yu-370} {X+180} {yu-206}z", "#d9443a", k=6) + cizgi(X, yu - 290, X, yu - 330, K, 7)
    return W, H, s
R["P34"] = p34()
bas(__file__, R)
