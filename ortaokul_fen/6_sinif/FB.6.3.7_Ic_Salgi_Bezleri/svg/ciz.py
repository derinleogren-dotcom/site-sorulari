import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from parca import *
R = {}
def kirp(s, d): i = _kid(); return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">{s}</g>'
_k = [0]
def _kid(): _k[0] += 1; return f"kr{_k[0]}"
# ---- P01 müze panosu
W, H = 1500, 900; O = 1.56; X = 750; Y0 = 22
s = duvar(W, H, "#31506b") + dik(170, 0, 1160, H, "#f7f4ea", c="none", k=0) + dik(170, 0, 12, H, "#d9b45c", c="none", k=0) + dik(1318, 0, 12, H, "#d9b45c", c="none", k=0)
s += "".join(g(yol(f"M0 {70+i*170}H170", c="#27425a", k=3) + yol(f"M1330 {70+i*170}H1500", c="#27425a", k=3)) for i in range(6))
v = kirp(insan("#ced5db", "#7b8791", 3), "M-200 0H200V552H-200z") + cizgi(-97, 552, 97, 552, "#7b8791", 3)
v += g(beyin_on(0, 0, .46, "#dde2e6", "#bcc5cc", sap=False).replace("#e2909f", "#cfd6db"), 0, 50, 1, 0, .75)
v += cizgi(0, 84, 0, 98, "#c2386a", 5) + el(0, 101, 8.5, 8, "#ee4f86", K, 2)
v += tiroit(0, 172, .42) + pankreas(2, 326, .62) + bobrek(-44, 418, .52, -1, "#ef8a33") + bobrek(44, 418, .52, 1, "#ef8a33")
s += g(v, X, Y0, O)
def nk(x, y): return X + x * O, Y0 + y * O
for tur, mx, my, (hx, hy) in (("yildiz", 1030, 150, nk(10.5, 101)), ("ucgen", 470, 215, nk(-16, 172)), ("daire", 1090, 500, nk(48, 310)), ("kare", 400, 610, nk(-50, 386))): s += isaret(tur, mx, my, hx, hy, 32)
def kulaklik(x, y): return dik(x - 34, y - 60, 68, 230, "#1f2d3a", 26, k=4) + dik(x - 24, y - 26, 48, 64, "#8fb9d6", 6) + "".join(el(x - 14 + 14 * i, y + 62 + 18 * j, 5, renk="#e7edf2", c="none", k=0) for i in range(3) for j in range(3)) + yol(f"M{x} {y+170}C{x-10} {y+260} {x+40} {y+280} {x+10} {y+400}", c="#1f2d3a", k=7)
s += kulaklik(1416, 330)
R["P01"] = (W, H, s)
# ---- P24 lavabo
W, H = 1600, 900
s = duvar(W, H, "#dcebf0") + "".join(cizgi(x, 0, x, 640, "#c3d8df", 3) for x in range(80, 1600, 160)) + "".join(cizgi(0, y, W, y, "#c3d8df", 3) for y in range(80, 640, 140))
s += dik(0, 760, W, 140, "#a77b55", c="none", k=0) + dik(0, 760, W, 16, "#c79a72", c="none", k=0) + cizgi(0, 760, W, 760, K, 3) + cizgi(0, 806, W, 806, "#7f5a3c", 3)
d, u = grad("#f3f7f9", "#9aa8b2", "x"); s += d + dik(600, 176, 250, 40, "#aeb9c1", 14, k=4)
s += yol("M672 190H778V250C778 268 780 280 786 392H664C670 280 672 268 672 250z", u, K, 4) + dik(650, 384, 150, 22, "#8f9ca6", 8, k=4)
def musluk(x, y, r):
    e, w = grad("#ffffff", "#93a1ab", "r", "#d4dce1"); q = "".join(g(dik(-19, -96, 38, 60, "#cfd8de", 15, k=4), x, y, 1, a) for a in (0, 60, 120, 180, 240, 300))
    return dik(x - 20, y - 10, 40, 40, "#8f9ca6", 6) + q + e + el(x, y, 62, renk=w, k=4) + el(x, y, 42, renk="none", c=r, k=13)
s += musluk(360, 230, "#2673d6") + musluk(1150, 230, "#db3030") + isaret("yildiz", 360, 74, b=36) + isaret("ucgen", 1150, 74, b=36)
su = "M262 566H1238C1210 690 1090 742 960 746H540C410 742 290 690 262 566z"
s += golge(750, 768, 420, .22) + yol("M236 470C250 660 380 752 540 756H960C1120 752 1250 660 1264 470z", "#e8f3f7", "none", 0, .75) + yol(su, "#8fcdf0", "none", 0, .85) + el(750, 566, 488, 26, "#a9dcf5", "#ffffff", 4)
s += yol("M700 406C704 470 690 520 686 566H770C764 520 752 470 756 406z", "#bfe5f7", "#6fb3d6", 2, .9) + el(728, 568, 74, 11, "#d7f0fb", "#fff", 3)
for i, (x, y) in enumerate(((330, 545), (450, 530), (570, 545), (1040, 530), (1180, 545))): s += yol(f"M{x} {y}q-26-34 0-68t0-68t0-60", c="#9fb3bf", k=11, op=.7)
# termometre: yeşil bölge ortada, sütun çok üstünde
tx = 934; s += g(dik(-34, -560, 68, 520, "#ffffff", 30, k=5) + dik(-30, -300, 60, 110, "#53b45a", c="none", k=0) + dik(-9, -540, 18, 490, "#eef3f6", 9, k=2) + dik(-6, -500, 12, 470, "#d63a2f", c="none", k=0) + el(0, -22, 34, renk="#d63a2f", k=5) + el(-11, -32, 8, renk="#fff", c="none", k=0, op=.7) + "".join(cizgi(16, -80 - i * 28, 28, -80 - i * 28, K, 3) for i in range(16)), tx, 742, 1, 0)
s += yol("M262 566H1238", c="#ffffff", k=0) + yol("M236 470C250 660 380 752 540 756H960C1120 752 1250 660 1264 470", c=K, k=5) + el(750, 470, 514, 30, "none", K, 4) + yol("M290 540C320 650 400 704 480 716", c="#fff", k=11, op=.75)
R["P24"] = (W, H, s)
# ---- P33 bezden kalbe
W, H = 1500, 880
s = duvar(W, H, "#fdf4ec"); P = [(395, 470), (640, 330), (640, 700), (900, 640)], [(900, 640), (1090, 596), (1000, 470), (1130, 440)]
def bz(P, t): a, b, c, d = P; u = 1 - t; return tuple(u**3 * a[i] + 3 * u * u * t * b[i] + 3 * u * t * t * c[i] + t**3 * d[i] for i in (0, 1))
def nok_(t): t *= 2; i = min(1, int(t)); return bz(P[i], t - i)
_T = [nok_(i / 600) for i in range(601)]; _L = [0]
for a, b in zip(_T, _T[1:]): _L.append(_L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
def nok(t):
    h = max(0, min(1, t)) * _L[-1]; i = next(i for i, v in enumerate(_L) if v >= h); return _T[i]
def teg(t): a, b = nok(max(0, t - .01)), nok(min(1, t + .01)); return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
D = "M" + "L".join(f"{nok(i/80)[0]:.1f} {nok(i/80)[1]:.1f}" for i in range(81))
s += yol(D, c="#9c2b2b", k=144) + yol(D, c="#f3a9a0", k=132) + yol(D, c="#fbd7d0", k=104)
q = random.Random(7)
def yan(t, o): x, y = nok(t); a = math.radians(teg(t)); return x - o * math.sin(a), y + o * math.cos(a)
KH = [(.1, 26), (.2, -26), (.3, 28), (.41, -24), (.5, 28), (.61, -28), (.7, 26), (.8, -26), (.89, 26)]
for t, o in KH: x, y = yan(t, o); s += g(el(0, 0, 21, 14, "#e98379", "#b5463e", 2.5) + el(0, 0, 10, 6, "#d8665c", "none", 0), round(x), round(y), 1, round(teg(t) + q.randint(-30, 30)))
def damla(x, y, b=1): return g(yol("M0-15C7-5 11 1 11 7A11 11 0 0 1-11 7C-11 1-7-5 0-15z", "#ffd21f", "#a87a00", 2.5) + el(-4, 6, 3, renk="#fff", c="none", k=0, op=.9), round(x), round(y), b)
for i in range(25):
    t = .03 + i * .038; o = (-34, 6, 34, -10, 18)[i % 5]
    if all(abs(t - a) > .022 or abs(o - b) > 32 for a, b in KH): s += damla(*yan(t, o))
for t, o in ((.15, 0), (.36, 4), (.56, -2), (.75, 0)):
    x, y = yan(t, o); s += g(ok(-34, 0, 34, 0, "#2f3b4a", 7, uc=22), round(x), round(y), 1, round(teg(t)))
s += bobrek(270, 640, 3.1, 1, "#f2c53d")
for x, y in ((330, 424), (352, 446), (372, 424), (350, 400), (318, 440)): s += damla(x, y, 1.05)
s += kalp(1240, 330, 1.95)
for r in (0, 38): s += "".join(yol(d, c="#d8434a", k=9, op=.9 if r == 0 else .55) for d in (f"M{1460+r-26} 250Q{1486+r-20} 340 {1440+r-20} 440", f"M{1052-r} 180Q{1022-r} 250 {1040-r} 330"))
R["P33"] = (W, H, s)
# ---- P38 yapboz
W, H = 1776, 640
PZ = "M0 0H130C150 0 146 20 138 34C126 60 144 82 175 82C206 82 224 60 212 34C204 20 200 0 220 0H350V170C350 192 370 186 384 178C412 166 432 186 432 215C432 244 412 264 384 252C370 244 350 238 350 260V430H0V260C0 238 20 244 34 252C62 264 82 244 82 215C82 186 62 166 34 178C20 186 0 192 0 170z"
def parca(ic, x, y, don): return g(yol(PZ, "#000", "none", 0, .22, 'transform="translate(9,11)"') + kirp(dik(-10, -10, 460, 460, "#ffffff", c="none", k=0) + ic, PZ) + yol(PZ, "none", "#5b4a36", 5), x, y, .97, don)
def nefes(): return yol("M-34-150C-46-120-40-90-30-70H30C40-90 46-120 34-150z", "#dfe7ec", "#8b98a4", 4) + yol("M-20-128Q0-104 20-128M-26-96H26", c="#8b98a4", k=3) + dik(-29, -72, 58, 226, "#eef3f6", 8, c="#8b98a4", k=4) + "".join(dik(-31, -62 + i * 25, 62, 13, "#cfdae1", 6, c="#8b98a4", k=2.5) for i in range(9))
MIDE = "M-70-124C-66-90-60-74-44-66C-20-104 66-112 92-50C116 20 70 84 0 92C-50 98-86 84-104 104L-130 84C-110 54-74 58-44 44C-16 28-26 0-50-24C-76-48-92-80-98-120z"
i1 = g(beyin_yan(0, 0, 1.12, "#e6e9ec", "#b3bcc4", True), 212, 205).replace("#e2909f", "#d6dbdf").replace("#f0d9a8", "#e2e5e8") + cizgi(176, 262, 172, 284, "#c2386a", 8) + el(170, 298, 20, 18, "#ee4f86", K, 4) + el(164, 292, 5, renk="#fff", c="none", k=0)
i2 = g(nefes() + tiroit(0, 6, 1.45, "#d2453f"), 215, 262)
i3 = g(pankreas(10, 62, 1.18) + yol(MIDE, "#e3e7ea", "#98a4ad", 4, .8) + yol("M-20-60C20-86 66-66 74-30M-10 70C30 66 66 40 78 10", c="#b3bcc4", k=3), 206, 222)
i3 = g(yol(MIDE, "#e3e7ea", "#98a4ad", 4) + yol("M10-66C40-76 70-56 76-24", c="#b3bcc4", k=3) + pankreas(16, 78, 1.1) + kirp(yol(MIDE, "#e3e7ea", "#98a4ad", 4, .93), "M-140-140H130V52L-10 74L-60 60H-140z"), 208, 206)
i4 = g(bobrek(-60, 34, 1.3, -1, "#f07f1f") + bobrek(60, 34, 1.3, 1, "#f07f1f"), 218, 232)
s = dik(0, 0, W, H, "#b98457", c="none", k=0) + "".join(cizgi(0, y, W, y, "#96643c", 4) for y in (150, 310, 470)) + "".join(yol(f"M0 {y}C400 {y+(-1)**i*14} 900 {y-(-1)**i*16} 1300 {y+6}T1776 {y}", c="#a5734a", k=2.5) for i, y in enumerate(range(26, 640, 34)))
for i, (ic, dy, a) in enumerate(((i1, 96, -2), (i2, 116, 2), (i3, 94, -1), (i4, 112, 2))): s += parca(ic, 22 + 444 * i, dy, a)
R["P38"] = (W, H, s)
# ---- P42 iki damar
W, H = 1600, 900
def damar(y, h, n, tohum, dizi):
    q = random.Random(tohum); a = h / 2
    s = yol(f"M60 {y-a}H1540A30 {a} 0 0 1 1540 {y+a}H60A30 {a} 0 0 1 60 {y-a}z", "#c8473f", K, 4) + yol(f"M60 {y-a+26}H1530V{y+a-26}H60A20 {a-26} 0 0 1 60 {y-a+26}z", "#fbdcd5", "#a43a33", 3)
    s += el(1540, y, 30, a, "#d9605a", K, 4) + el(1540, y, 19, a - 26, "#fbdcd5", "#a43a33", 3)
    for x, dy, r in ((170, -34, 20), (400, 42, -25), (610, -40, 40), (830, 36, -10), (1030, -44, 15), (1230, 40, -35), (1420, -30, 25)): s += g(el(0, 0, 38, 26, "#f0a39b", "#c25f56", 3) + el(0, 0, 18, 11, "#e08278", "none", 0), x, y + dy, 1, r)
    hu = [(x, y + dy, 0) for x, dy, _ in ((170, -34, 20), (400, 42, -25), (610, -40, 40), (830, 36, -10), (1030, -44, 15), (1230, 40, -35), (1420, -30, 25))]; L = []
    for _ in range(n):
        en, sec = -1, None
        for _ in range(500):
            x, yy = q.uniform(96, 1490), q.uniform(y - a + 52, y + a - 52); m = min([math.hypot(x - u, yy - v) - 14 for u, v, _ in hu] + [math.hypot(x - u, yy - v) for u, v in L])
            if m > en: en, sec = m, (x, yy)
        L.append(sec)
    for x, yy in L: s += g(cokgen([(-15, -9), (-7, -18), (20, -18), (13, -9)], "#ffffff", "#7b8791", 2.5) + cokgen([(13, -9), (20, -18), (20, 8), (13, 18)], "#d5dde3", "#7b8791", 2.5) + dik(-15, -9, 28, 27, "#f7fafc", 2, "#7b8791", 2.5), round(x), round(yy), 1, q.randint(-18, 18))
    return s
s = duvar(W, H, "#f1f6fa") + damar(172, 300, 25, 5, 0) + damar(728, 300, 8, 11, 0)
def buyukok(x, y, yon): return g(cokgen([(-28, -88), (28, -88), (28, 16), (66, 16), (0, 92), (-66, 16), (-28, 16)], "#4d7fb3", K, 4), x, y, 1, 0 if yon > 0 else 180)
s += buyukok(430, 450, 1) + isaret("yildiz", 556, 450, b=38) + buyukok(1170, 450, -1) + isaret("ucgen", 1296, 456, b=38)
R["P42"] = (W, H, s)
# ---- P49 keçe pano
W, H = 1500, 900; O = 1.5; X = 750; Y0 = 44
s = dik(0, 0, W, H, "#9c6b43", c="none", k=0) + dik(10, 10, W - 20, H - 20, "none", 6, "#6f4726", 4) + dik(36, 36, W - 72, H - 72, "#f0e2bd", 6, "#6f4726", 4)
q = random.Random(9); s += "".join(cizgi(x, y, x + q.randint(-8, 8), y + q.randint(-8, 8), "#d9c696", 2) for x, y in ((q.randint(50, W - 50), q.randint(50, H - 50)) for _ in range(520)))
s += "".join(el(x, y, 11, renk="#d8434a", k=3) for x in (66, W - 66) for y in (66, H - 66))
def kece(sv, x=0, y=0): return g(sv.replace("<path", '<path data-k="1"'), x, y)
gv = kirp(insan("#27477c", "#162c52", 4), "M-200 0H200V544H-200z") + cizgi(-97, 544, 97, 544, "#162c52", 4)
s += g(kirp(yol(GOVDE, "#000", "none", 0, .2), "M-200 0H200V536H-200z"), X + 9, Y0 + 11, O) + g(gv, X, Y0, O)
ic = beyin_on(0, 52, .45, "#d7dde8", "#93a0b8", sap=False).replace("#e2909f", "#c3cbda") + el(0, 98, 9, 8.5, "#ff7fa8", "#8f2f52", 2.5)
ic += pankreas(0, 168, .74) + tiroit(0, 312, .92, "#dd3a3a") + bobrek(-44, 440, .58, -1, "#f58a1f") + bobrek(44, 440, .58, 1, "#f58a1f")
s += g(ic, X, Y0, O)
R["P49"] = (W, H, s)
# ---- P60 depo düzeneği
W, H = 1600, 900; M = 720
s = masa(W, H, M, "#c99a6b", "#f2efe6")
# sehpa + depo
s += golge(800, M + 4, 360) + dik(520, 610, 560, 26, "#7f8c98", 5) + "".join(dik(x, 636, 26, M - 636, "#7f8c98", 3) for x in (540, 1034))
L, T, B, G = 530, 190, 606, 540
s += f'<rect x="{L}" y="{T}" width="{G}" height="{B-T}" {CAM}/>' + dik(L + 6, 268, G - 12, B - 274, "#8fcdf0", c="none", k=0, op=.85) + cizgi(L + 6, 268, L + G - 6, 268, "#ffffff", 5)
s += dik(L, 370, G, 66, "#4caf57", c="none", k=0, op=.72) + cizgi(L, 370, L + G, 370, "#2c7a36", 3) + cizgi(L, 436, L + G, 436, "#2c7a36", 3)
s += dik(L, T, G, B - T, "none", 8, k=5) + dik(L - 10, T - 8, G + 20, 14, "#eaf3f8", 6) + cizgi(L + 26, T + 34, L + 26, B - 40, "#fff", 9, op=.7)
# sol: ayaklı sürahi, musluğu depoya bakar
s += golge(270, M + 4, 130) + "".join(dik(x, 236, 18, M - 236, "#b98457", 3) for x in (186, 336)) + dik(160, 226, 220, 22, "#c99a6b", 4) + dik(200, 520, 140, 14, "#b98457", 3)
s += yol("M196 226C176 180 180 130 204 96L196 44H336L330 96C356 130 360 180 344 226z", "#dcecf5", K, 4) + yol("M194 222C180 180 184 146 200 116H336C352 146 354 180 342 222z", "#8fcdf0", "none", 0, .85) + el(268, 116, 68, 7, "#a9dcf5", "#fff", 2) + el(266, 44, 70, 9, "#eef6fa", K, 4) + yol("M194 70C140 60 130 180 186 186", c=K, k=14) + yol("M194 70C140 60 130 180 186 186", c="#dcecf5", k=7)
def vana(x, y): return dik(x - 20, y - 20, 40, 40, "#c9a23a", 6, k=4) + dik(x - 6, y - 44, 12, 26, "#c9a23a", 2) + dik(x - 40, y - 60, 80, 18, "#d63a2f", 8, k=4)
s += yol("M346 196H540C566 196 572 206 572 236", c=K, k=26) + yol("M346 196H540C566 196 572 206 572 236", c="#c3ced6", k=18) + vana(440, 196)
# sağ: boşaltma borusu + kıskaç + kova
b = "M1066 580H1200C1250 580 1262 600 1262 660"; s += yol(b, c=K, k=32) + yol(b, c="#cfe4ee", k=24) + yol("M1066 580H1150", c="#8fcdf0", k=22)
s += dik(1140, 540, 22, 80, "#d63a2f", 5, k=4) + dik(1168, 540, 22, 80, "#d63a2f", 5, k=4) + yol("M1151 540V508M1179 540V508", c=K, k=12) + yol("M1151 540V508M1179 540V508", c="#d63a2f", k=6) + cizgi(1140, 580, 1190, 580, "#7a1d17", 5)
s += golge(1290, 860, 150) + yol("M1180 700L1206 860H1376L1402 700z", "#5a86b8", K, 4) + el(1291, 700, 111, 20, "#36597f", K, 4) + yol("M1180 702C1170 800 1410 800 1402 702", c="#7f8c98", k=6) + yol("M1204 742L1220 840", c="#fff", k=8, op=.4) + yol(b, c=K, k=0) + dik(1246, 640, 32, 40, "#cfe4ee", 3, k=4)
R["P60"] = (W, H, s)
# ---- P65 çarklar
W, H = 1500, 900; CX, CY, r = 750, 450, 148
def cark(x, y, renk, koyu, faz, kir=()):
    n = 12; p = []; ri, ro = r - 17, r + 14
    for k in range(n):
        a = math.radians(faz + k * 30)
        t = [(ri, -9.2), (ro - 6 if k not in kir else ri + 7, -4.6 if k not in kir else -7), (ro - 6 if k not in kir else ri + 1, 4.6 if k not in kir else 0), (ri + (6 if k in kir else 0), 9.2)]
        if k not in kir: t = [(ri, -8.6), (ro, -4.2), (ro, 4.2), (ri, 8.6)]
        p += [(round(x + q * math.cos(a + math.radians(b)), 1), round(y + q * math.sin(a + math.radians(b)), 1)) for q, b in t]
    s = cokgen(p, renk, K, 4) + el(x, y, r - 40, renk="none", c=koyu, k=5) + el(x, y, 34, renk=koyu, k=4) + el(x, y, 13, renk="#e7edf1", k=3)
    return s + "".join(el(round(x + 72 * math.cos(math.radians(a))), round(y + 72 * math.sin(math.radians(a))), 17, renk="#e9d8b8", k=3) for a in range(0, 360, 60))
s = duvar(W, H, "#eef3f6") + dik(70, 14, 1360, 872, "#000", 60, "none", 0, .12) + dik(60, 4, 1360, 872, "#e9d8b8", 60, "#9c7a4a", 5) + "".join(yol(f"M90 {y}C500 {y+12} 1000 {y-12} 1390 {y}", c="#dcc79e", k=3) for y in range(70, 850, 65))
RK = [("#4d8fd0", "#2f68a3"), ("#f2c21a", "#c79208"), ("#8a62b8", "#64418f"), ("#e07a3a", "#b0541c"), ("#5bab58", "#3b7d3a"), ("#d9566a", "#a8344a")]
for i in range(6):
    a = math.radians(60 * i); x, y = CX + 2 * r * math.cos(a), CY + 2 * r * math.sin(a); s += cark(round(x, 2), round(y, 2), *RK[i], 0 if i % 2 == 0 else 15, (0, 1, 2) if i == 1 else ())
    if i != 1:
        y1 = 1 if i % 2 == 0 else -1; rr = 98; s0 = "M" + "L".join(f"{x+(rr+(4 if j%2 else -4))*math.cos(math.radians(-90+y1*(j*9-50))):.1f} {y+(rr+(4 if j%2 else -4))*math.sin(math.radians(-90+y1*(j*9-50))):.1f}" for j in range(12))
        e = math.radians(-90 + y1 * 52); s += yol(s0, c="#ffffff", k=11) + yol(s0, c=K, k=6, ek='stroke-dasharray="15 11"') + g(cokgen([(18, 0), (-9, -13), (-9, 13)], K, "#fff", 2), round(x + rr * math.cos(e)), round(y + rr * math.sin(e)), 1, round(math.degrees(e) + 90 * y1))
for x, y, a in ((1110, 700, 20), (1160, 762, 75), (1084, 806, -30)): s += el(x + 4, y + 8, 24, 9, "#000", "none", 0, .15) + g(cokgen([(-22, 16), (-12, -16), (10, -16), (22, 16), (8, 10), (-4, 18)], "#f2c21a", K, 4), x, y, 1, a)
# ortada eğik atlıkarınca
def at(x, y, r1): return g(cizgi(0, -62, 0, 40, "#c9a23a", 5) + yol("M-22 0C-26-14-10-18 4-14C10-28 18-34 28-32L34-20L22-16C22-4 20 4 18 8V26H12V10H-10L-14 26H-20C-20 14-22 8-22 0zM-22-4C-32-2-32 10-28 16", r1, K, 2.5), x, y)
kr = golge(0, 92, 100, .2) + dik(-88, 72, 176, 20, "#a5673a", 8, k=4) + el(0, 72, 88, 13, "#d59a62", K, 4) + dik(-7, -40, 14, 110, "#c9a23a", 3) + at(-52, 34, "#e9eef2") + at(48, 34, "#c98a5a") + at(-4, 46, "#8fb9d6")
kr += yol("M-94-34Q0-150 94-34Q0-10-94-34z", "#f4f0e4", K, 4) + yol("M-56-68Q-44-40-40-26L-10-22Q-14-70-4-90zM56-68Q44-40 40-26L10-22Q14-70 4-90z", "#d8434a", "none", 0) + yol("M-94-34Q0-150 94-34Q0-10-94-34z", k=4) + el(0, -98, 9, renk="#f2c21a")
s += g(kr, CX, CY + 2, 1.14, 15)
R["P65"] = (W, H, s)
# ---- P62 oyun kartları (basit çizgi karakterler)
def bas_(ten, sac, tur, ifade, r=46):
    """Baş; merkez (0,0)."""
    s = ""
    if tur == "uzun": s += yol(f"M-50-6C-58-66 58-66 50-6L56 62Q40 72 34 50H-34Q-40 72-56 62z", sac, K, 3)
    s += el(-46, 4, 9, 11, ten, K, 2.5) + el(46, 4, 9, 11, ten, K, 2.5) + yol("M-46-8C-46-60 46-60 46-8C46 30 24 50 0 50C-24 50-46 30-46-8z", ten, K, 3)
    if tur == "dik": s += yol("M-48-10L-62-44L-42-40L-50-78L-26-58L-20-96L-2-62L16-98L24-58L50-78L42-40L64-44L48-10C40-26 24-34 0-34S-40-26-48-10z", sac, K, 3)
    elif tur == "kisa": s += yol("M-48-4C-58-70 58-74 48-4C44-22 34-30 14-28C-6-26-20-34-28-38C-34-26-44-20-48-4z", sac, K, 3)
    elif tur == "uzun": s += yol("M-48 0C-54-68 54-68 48 0C40-20 20-28 6-44C-6-28-34-20-48 0z", sac, K, 3)
    elif tur == "sapka": s += yol("M-48-12C-50-66 50-66 48-12z", sac, K, 3) + yol("M-62-10Q0-26 62-10Q0 0-62-10z", sac, K, 3)
    if ifade == "korku": s += el(-18, -4, 13, 15, "#fff", K, 2.5) + el(18, -4, 13, 15, "#fff", K, 2.5) + el(-18, -3, 4, renk=K, k=0) + el(18, -3, 4, renk=K, k=0) + yol("M-32-24L-14-30M32-24L14-30", c=K, k=3.5) + el(0, 29, 9, 12, "#8f2f3a", K, 2.5)
    elif ifade == "mutlu": s += el(-17, 2, 5, 6, K, "none", 0) + el(17, 2, 5, 6, K, "none", 0) + yol("M-16 20Q0 40 16 20z", "#b8434f", K, 2.5) + el(-30, 16, 8, 5, "#ef8f86", "none", 0, .7) + el(30, 16, 8, 5, "#ef8f86", "none", 0, .7)
    elif ifade == "yorgun": s += yol("M-26 2Q-17 9-8 2M8 2Q17 9 26 2", c=K, k=3.5) + yol("M-27-10L-10-15M27-10L10-15", c=K, k=3) + yol("M-13 32Q0 20 13 32", c=K, k=3.5) + yol("M40-26C46-16 50-12 46-6C42-2 34-6 36-12z", "#8fcdf0", K, 2)
    elif ifade == "sasi": s += el(-17, 0, 5, 6, K, "none", 0) + el(17, 0, 5, 6, K, "none", 0) + yol("M-10 26Q0 20 12 24", c=K, k=3.5) + yol("M-26-16Q-17-24-8-18M8-20Q17-26 26-18", c=K, k=3)
    return s + yol("M-3 12Q2 16 5 11", c="#a4694a", k=2.5)
def gogus(renk): return yol("M-14 40V62H14V40z", "#e8b48c", K, 3) + yol("M-74 170C-76 96-60 72-20 60Q0 76 20 60C60 72 76 96 74 170z", renk, K, 3)
def kart(ic, cer): 
    KW, KH_ = 316, 520
    return dik(8, 10, KW, KH_, "#0b3b26", 22, "none", 0, .35) + dik(0, 0, KW, KH_, "#ffffff", 22, k=4) + dik(12, 12, KW - 24, KH_ - 24, cer, 14, "none", 0) + kirp(ic, "M28 28H288V492H28z") + dik(28, 28, 260, 464, "none", 0, k=3)
c1 = dik(0, 0, 316, 520, "#25345c", c="none", k=0) + yildizlar(316, 200, 16, 3) + bulut(86, 88, .62, "#5b6a94", "#1a2547") + bulut(196, 84, .78, "#6b7aa4", "#1a2547") + dik(0, 372, 316, 150, "#2f5d44", c="none", k=0) + agac(222, 384, 200, "#3f7a55")
c1 += cokgen([(150, 96), (196, 96), (178, 140), (212, 140), (158, 216), (174, 164), (138, 164)], "#ffe14d", "#fff7c9", 3) + "".join(cizgi(170 + a, 214 + b, 170 + 1.5 * a, 214 + 1.6 * b, "#ffe14d", 5) for a, b in ((-30, 4), (-22, 22), (26, 16)))
c1 += g(gogus("#e0663f") + el(-56, 92, 17, 19, "#f3c9a5", K, 3) + el(56, 92, 17, 19, "#f3c9a5", K, 3) + bas_("#f3c9a5", "#3a2a20", "dik", "korku"), 116, 366, 1.12) + "".join(yol(d, c="#ffffff", k=4) for d in ("M40 330q-8 14 0 28", "M50 312q-6 8-4 14", "M194 330q8 14 0 28"))
c2 = dik(0, 0, 316, 520, "#fbe6c4", c="none", k=0) + dik(28, 28, 260, 90, "#cfe6f2", c="none", k=0) + dik(98, 28, 120, 108, "#a9d6f2", 0, k=4) + cizgi(158, 28, 158, 136, K, 4) + cizgi(98, 80, 218, 80, K, 4)
c2 += g(gogus("#4d8fd0") + bas_("#efbf98", "#4a3323", "kisa", "mutlu"), 82, 196, .86) + g(gogus("#b46bb0") + bas_("#f3c9a5", "#6b3f22", "uzun", "mutlu"), 236, 196, .86) + g(gogus("#f2b93b") + bas_("#f3c9a5", "#4a3323", "kisa", "mutlu"), 158, 236, .74)
c2 += dik(0, 322, 316, 200, "#b9764a", c="none", k=0) + cizgi(0, 322, 316, 322, K, 4)
c2 += el(158, 418, 106, 40, "#f7fafc", K, 4) + el(158, 414, 80, 27, "#e3ebf0", "#aab4bc", 2) + yol("M86 412C92 368 128 344 160 344C194 344 226 370 230 412Q158 436 86 412z", "#fffdf3", K, 3.5)
q = random.Random(6); c2 += "".join(g(el(0, 0, 7, 3, "#ffffff", "#c9bf9f", 1.6), q.randint(112, 206), q.randint(372, 412), 1, q.randint(0, 180)) for _ in range(34))
c2 += yol("M34 372C30 346 60 336 78 344C98 340 104 366 92 376C78 384 46 386 34 372z", "#d9964c", K, 3.5) + yol("M50 352L58 368M68 348L76 366", c="#a5642a", k=3.5) + "".join(el(x, y, 10, renk="#7b4aa6", k=2.5) + el(x - 3, y - 3, 3, renk="#fff", c="none", k=0, op=.6) for x, y in ((232, 344), (250, 344), (268, 346), (240, 360), (259, 361), (249, 376))) + yol("M250 334Q252 322 262 318", c="#5b7a33", k=5) + yol("M60 462H140M180 470H260", c="#9a5c34", k=3)
c3 = "".join(x for x in grad("#f28b50", "#ffd98a")[:1]); _d, _u = grad("#e8734a", "#ffdf96"); c3 = _d + dik(0, 0, 316, 360, _u, c="none", k=0) + el(222, 262, 46, renk="#fff0b0", c="none", k=0) + yol("M0 290L70 190L130 262L190 214L316 300V400H0z", "#8a5a7a", "none", 0) + yol("M0 330Q160 286 316 336V520H0z", "#6f8a4b", K, 3)
c3 += yol("M44 440C40 390 70 360 120 362C170 356 204 384 206 440z", "#9aa3a8", K, 4) + yol("M74 392Q100 374 128 378", c="#fff", k=5, op=.5)
c3 += g(dik(-62, 66, 124, 108, "#3f7d5a", 26, k=4) + gogus("#d98a34") + yol("M-46 74V160M46 74V160", c="#2c5b41", k=13) + bas_("#efbf98", "#4f6d8f", "sapka", "yorgun"), 122, 220, .98)
c3 += yol("M76 372C60 388 56 420 66 452M168 372C186 390 192 420 184 452", c=K, k=40) + yol("M76 372C60 388 56 420 66 452M168 372C186 390 192 420 184 452", c="#4a6076", k=33) + yol("M44 476Q42 450 66 450Q90 452 90 476zM162 476Q162 452 184 450Q210 450 208 476z", "#6b4226", K, 3.5)
c3 += yol("M80 306C70 330 84 356 108 360M164 306C174 330 162 356 138 360", c=K, k=30) + yol("M80 306C70 330 84 356 108 360M164 306C174 330 162 356 138 360", c="#d98a34", k=23) + el(110, 362, 12, renk="#efbf98") + el(136, 362, 12, renk="#efbf98")
c3 += yol("M204 438L212 384Q214 376 222 376H280Q288 376 290 384L296 438z", "#7fb2e0", K, 3.5) + yol("M218 428L223 392H278L282 428z", "#a9cdec", "#4d7fae", 2) + yol("M196 440H304L294 488H206z", "#2f6fb3", K, 3.5) + yol("M196 440H304L292 470H208z", "#e9f1f7", K, 3) + cizgi(250, 440, 250, 470, "#9fb4c4", 3) + yol("M218 462h5M272 456h4M266 464h3", c="#c99a5c", k=3)
def cocuk(b, dar):
    """dar=True: ceket küçük gelmiş (kollar ve bel açıkta)."""
    t, cek = "#f3c9a5", "#d8434a"; h = "#cfe0ee"
    if dar:
        s = yol("M-30 226V340M30 226V340", c=K, k=42) + yol("M-30 226V340M30 226V340", c="#4a6076", k=35) + yol("M-54 362Q-54 338-30 338Q-10 340-10 362zM54 362Q54 338 30 338Q10 340 10 362z", "#6b4226", K, 3)
        s += yol("M-54 84L-82 206M54 84L82 206", c=K, k=26) + yol("M-54 84L-82 206M54 84L82 206", c=t, k=19) + el(-84, 214, 14, 15, t, K, 3) + el(84, 214, 14, 15, t, K, 3)
        s += dik(-46, 120, 92, 114, h, 4, k=3) + "".join(cizgi(-44, y, 44, y, "#7fa3c4", 5) for y in (188, 206, 222)) + yol("M-50 82L-68 146M50 82L68 146", c=K, k=36) + yol("M-50 82L-68 146M50 82L68 146", c=cek, k=29) + yol("M-52 166V84Q-46 66-18 60L0 74L18 60Q46 66 52 84V166z", cek, K, 3)
        s += cizgi(0, 74, 0, 166, K, 3) + "".join(el(-9, y, 4.5, renk="#ffd34d", k=2) for y in (94, 120, 146)) + yol("M-46 104Q-30 108-12 102M46 104Q30 108 12 102M-46 134Q-30 136-12 130M46 134Q30 136 12 130", c="#8f2028", k=2.5)
    else:
        s = yol("M-24 176V240M24 176V240", c=K, k=36) + yol("M-24 176V240M24 176V240", c="#4a6076", k=29) + yol("M-46 260Q-46 238-24 238Q-6 240-6 260zM46 260Q46 238 24 238Q6 240 6 260z", "#6b4226", K, 3) + el(-68, 166, 12, renk=t) + el(68, 166, 12, renk=t)
        s += yol("M-50 82L-68 146M50 82L68 146", c=K, k=36) + yol("M-50 82L-68 146M50 82L68 146", c=cek, k=29) + yol("M-54 190V84Q-46 66-18 60L0 74L18 60Q46 66 54 84V190z", cek, K, 3) + cizgi(0, 74, 0, 190, K, 3) + "".join(el(-9, y, 4.5, renk="#ffd34d", k=2) for y in (94, 120, 146, 172))
    return g(s + yol("M-12 44V62Q0 72 12 62V44z", t, K, 3) + bas_(t, "#4a3323", "kisa", "sasi" if dar else "mutlu"), 0, 0, b)
c4 = dik(0, 0, 316, 520, "#e6eedc", c="none", k=0) + "".join(cizgi(x, 28, x, 440, "#d5e0c6", 8) for x in range(44, 300, 32)) + dik(0, 440, 316, 80, "#c99a6b", c="none", k=0) + cizgi(0, 440, 316, 440, K, 3)
c4 += dik(176, 40, 108, 170, "#a5673a", 4, k=4) + dik(187, 51, 86, 148, "#f3ead2", 0, k=2.5) + g(cocuk(.46, False), 230, 80)
c4 += golge(126, 468, 66) + g(cocuk(.82, True), 126, 170)
c5 = dik(0, 0, 316, 520, "#fffdf6", c="none", k=0)
W, H = 1800, 640; s = dik(0, 0, W, H, "#2f7d55", c="none", k=0) + "".join(cizgi(x, y, x + 5, y + 3, "#276b48", 2) for x, y in ((q.randint(0, W), q.randint(0, H)) for _ in range(900)))
for i, (c, r_, a, y) in enumerate(((c1, "#5b7fd0", -4, 76), (c2, "#e0803a", -2, 58), (c3, "#8a62b8", 0, 52), (c4, "#4f9f6a", 2, 58), (c5, "#c9a23a", 4, 76))): s += f'<g transform="translate({22+360*i},{y}) rotate({a} 158 260)">{kart(c, r_)}</g>'
R["P62"] = (W, H, s)
bas(__file__, R)
