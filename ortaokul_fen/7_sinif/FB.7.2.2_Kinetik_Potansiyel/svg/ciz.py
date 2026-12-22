import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/7_sinif/FB.7.2.1_Fiziksel_Is/svg")
from ortak_fb72 import *; from svciz import _id
R = {}
# ---- P70 mandal: her panelde aynı mandal, yalnız açı değişir
def kol(yon):
    """Tek ahşap kol (yay merkezi 0,0; ağız solda). yon=-1 üst kol, 1 alt kol."""
    s = yol("M-250 0Q-262-4-262-14L-250-30L-60-58L60-92L214-128Q228-130 230-116L232-104Q230-92 216-90L40-30L-40-24L-60-2H-120q-10-16-24 0H-180q-8-12-20 0z", "#dcae74", k=4)
    s += yol("M-238-22L-70-44M-30-48L200-112M-150-16L-80-22M60-52L190-98", c="#ab7a42", k=2.5)
    return s if yon < 0 else f'<g transform="scale(1,-1)">{s}</g>'
def mandal(a):
    s = g(kol(1), don=-a) + g(kol(-1), don=a)
    tel = lambda t: g(yol(f"M0 {-t*18}L{-86} {-t*18}V{-t*64}", c=K, k=13) + yol(f"M0 {-t*18}L{-86} {-t*18}V{-t*64}", c="#aeb9c2", k=7), don=t * a)
    s = tel(1) + tel(-1) + s if False else s + g(yol("M-14-34L-92-56", c=K, k=13) + yol("M-14-34L-92-56", c="#aeb9c2", k=7), don=a) + g(yol("M-14 34L-92 56", c=K, k=13) + yol("M-14 34L-92 56", c="#aeb9c2", k=7), don=-a)
    for r in (36, 27, 18): s += el(0, 0, r, renk="none", c=K, k=10) + el(0, 0, r, renk="none", c="#aeb9c2", k=5)
    return s + el(0, 0, 11, renk="#6b7782", k=3)
AC = 24.0; uc = lambda a, x, y: (x * math.cos(math.radians(a)) - y * math.sin(math.radians(a)), x * math.sin(math.radians(a)) + y * math.cos(math.radians(a)))
PW, PH, mx, my = 500, 640, 250, 268
def pan(ic, alt=""): return duvar(PW, PH, "#eef3f6") + "".join(cizgi(0, 60 + i * 130, PW, 60 + i * 130, "#e0e8ed", 3) for i in range(5)) + koy(alt + g(ic, don=-90), mx, my, 0, .95)
p1 = pan(mandal(0))
kumas = yol("M-9 128V252C-14 280-150 300-176 420H176C150 300 14 280 9 252V128z", "#c95f7b", k=4) + yol("M-5 268C-20 310-84 330-96 410M0 272C-8 320-24 350-26 410M4 270C16 320 40 340 46 410M8 268C30 300 104 340 116 410", c="#8f3b54", k=3) + yol("M-3 140V250", c="#f0b9c8", k=3)
p2 = pan(mandal(2.6), kumas)
def isken(ya):  # kolları sıkan işkence (G kelepçe); ya: kol uçlarının yarı yüksekliği
    s = yol(f"M-26 {-ya-34}H70Q88 {-ya-34} 88 {-ya-14}V{ya+60}Q88 {ya+80} 70 {ya+80}H-24V{ya+50}H54V{-ya-6}H-26z", "#3f7fbf", k=4) + cizgi(74, -ya - 4, 74, ya + 50, "#fff", 4, op=.45)
    s += dik(-8, ya + 14, 16, 110, "#aab4bc", 2) + "".join(cizgi(-8, ya + 24 + i * 10, 8, ya + 20 + i * 10, K, 2) for i in range(10)) + dik(-22, ya, 44, 15, "#8b98a4", 4) + dik(-38, ya + 122, 76, 13, "#4a5560", 6)
    return s + dik(-20, -ya - 8, 40, 8, "#8b98a4", 2)
_, yy = uc(AC, 170, -118)
p3 = pan(mandal(AC) + g(isken(abs(yy) + 2), 160, 0))
R["P70"] = paneller([p1, p2, p3], PW, PH)
# ---- P23 malzemeler
W, H = 1700, 900
R["P23"] = yerlesik([koy(tepsi(640, 380, *KUM, n=700), 380, 260), koy(celik_kure(0, 0, 74), 860, 170), koy(ahsap_kure(0, 0, 74), 1060, 260), koy(plastik_kure(0, 0, 74), 1260, 170),
    koy(olcek(0, 0, 1180, 60, 100), 90, 640, 90), koy(cetvel_c(520, 62, 30, "#bfe0ee"), 340, 800), koy(krono(92, "#3f8fc4"), 1510, 260, 10), koy(termometre(0, 180, 360, .4), 1120, 800, 90, 1.35)], W, H, ust(W, H, "mavi"))
# ---- P24 üç top aynı yükseklikte
def birak(top, cb):
    w, h, y, by = 560, 620, 560, 170; s = duvar(w, h, "#f4efe6") + dik(0, y, w, 60, "#b9c4cb", c="none", k=0) + cizgi(0, y, w, y, K, 3)
    s += olcek(84, y, 500, 40) + statif(486, y, 500, 128, 430, -1).replace("none", "none")
    s += dik(150, y - 66, 270, 66, "#8fa3b1", 8, k=4) + dik(160, y - 76, 250, 18, "none", 0, "none", 0)
    s += yol(f"M152 {y-64}Q220 {y-74} 285 {y-68}T418 {y-64}V{y-46}H152z", "#e8cd93", k=3) + "".join(el(165 + i * 13, y - 56 + (i * 7) % 8, 2, renk="#b48e4c", k=0) for i in range(19))
    s += cizgi(0, by, w, by, "#c62828", 3, "14 10") + top(285, by, 52)
    # kıskaç çeneleri: topu üstten tutar
    s += dik(273, by - 100, 24, 44, "#6b7782", 4) + yol(f"M285 {by-62}C230 {by-62} 218 {by-30} 226 {by+4}M285 {by-62}C340 {by-62} 352 {by-30} 344 {by+4}", c=K, k=14) + yol(f"M285 {by-62}C230 {by-62} 218 {by-30} 226 {by+4}M285 {by-62}C340 {by-62} 352 {by-30} 344 {by+4}", c="#8b98a4", k=8)
    return s
R["P24"] = paneller([birak(celik_kure, 0), birak(ahsap_kure, 0), birak(plastik_kure, 0)], 560, 620)
# ---- P34 üç fırlatıcı (yay serbest boyu aynı; sıkışma 1:2:3)
W, H = 1700, 860; y = 760; s = masa(W, H, y, "#55616c", "#edf1f4") + "".join(dik(0, 60 + i * 140, W, 3, "#dbe3e8", c="none", k=0) for i in range(5))
for x in (567,): s += olcek(x, y, 700, 46, 50)
for i, sk in enumerate((55, 110, 165)):
    x = 283 + i * 567; t = y - 40; L = 290 - sk; s += golge(x, y + 2, 130) + dik(x - 110, y - 24, 220, 24, "#d9483b", 6, k=4) + dik(x - 84, y - 42, 168, 20, "#b8392d", 4)
    s += yay(x, t - L, t, 92, 8, 7) + dik(x - 58, t - L - 14, 116, 14, "#4a5560", 4) + plastik_kure(x, t - L - 14 - 50, 50, "#ffb84d", "#d9801a")
    s += cam_boru(x, t, 420, 132) + dik(x + 50, t - L - 24, 62, 12, "#f1c40f", 3) + el(x + 116, t - L - 18, 13, renk="#f1c40f")  # yayı tutan pim
R["P34"] = (W, H, s)
# ---- P42 un tepsisi
W, H = 1700, 900
spat = dik(-150, -13, 150, 26, "#8a5a36", 11, k=4) + dik(-4, -8, 40, 16, "#aab4bc", 3) + yol("M32-10L60-42H190Q200-42 200-30V30Q200 42 190 42H60L32 10z", "#d3dbe1", k=4) + cizgi(74, -26, 184, -26, "#fff", 6)
R["P42"] = yerlesik([koy(tepsi(700, 470, *UN, cer="#c98f5a", n=420), 1270, 300), koy(celik_kure(0, 0, 66), 655, 500), koy(cetvel_c(1240, 58, 100, "#e9c98d"), 680, 690), koy(cetvel_c(440, 56, 30, "#bfe0ee"), 270, 820, 0), koy(spat, 780, 330, -90, 1.2),
    koy(defter(270, 340, "#4f9a6b"), 230, 250, -5), koy(kalem(300), 500, 220, -78)], W, H, ust(W, H, "fayans"))
# ---- P47 iki yay
W, H = 1700, 880
boru = dik(-210, -50, 420, 100, "#dcecf5", 6, k=4, op=.9) + cizgi(-190, -30, 190, -30, "#fff", 9) + el(-210, 0, 13, 50, "#f4fafc", k=4) + el(210, 0, 13, 50, "#c9dde8", k=4)
R["P47"] = yerlesik([koy(tel_yay(330, 84, 10, 3), 160, 320, 0, 1.6), koy(tel_yay(330, 84, 10, 14, "#7b8791"), 410, 320, 0, 1.6), koy(boru, 900, 190, -4, 1.45), koy(plastik_kure(0, 0, 76, "#f7f7f7"), 980, 460), koy(olcek(0, 0, 800, 60, 60, "#fbf3dc", "#5f9fd0"), 1500, 840), koy(cetvel_c(1040, 80, 40), 690, 730, 2)], W, H, ust(W, H, "ahsap"))
# ---- P53 rampa, araba, blok
W, H = 1800, 620; y = 500; s = masa(W, H, y, "#c99a6b", "#eaf0ea") + dik(1290, 30, 420, 250, "#fff", 8, "#8a6b4d", 12) + "".join(cizgi(1290 + a, 30, 1290 + a, 280, "#8a6b4d", 8) for a in (210,)) + dik(1302, 42, 192, 226, "#cfe6f3", c="none", k=0) + dik(1506, 42, 192, 226, "#cfe6f3", c="none", k=0)
s += kitaplar(185, y, 2, 270, 66)
x2 = 850; q = math.atan2(132, x2 - 322); L = 790; x1, y1 = x2 - L * math.cos(q), y - L * math.sin(q)
s += g(dik(0, -20, L, 20, "#e3b982", 3, k=4) + cizgi(12, -12, L - 12, -12, "#a97a48", 2) + g(lab_araba(230, "#d9483b"), 135, -21), x1, y1, 1, math.degrees(q))
s += golge(1010, y + 2, 70) + g(tahta(120, 104, "#b9804c"), 1010, y - 52) + g(cetvel(0, 0, 640, 40, 40), 1086, y + 42) + kitaplar(1500, y, 2, 270, 66, ("#4f9a6b", "#d9a03a"))
R["P53"] = (W, H, s)
# ---- P21 rüzgâr türbinleri
W, H = 1700, 900
def turbin(x, y, h, b, don):
    s = yol(f"M{x-16*b} {y}L{x-7*b} {y-h}H{x+7*b}L{x+16*b} {y}z", "#f8fafb", k=3.5) + yol(f"M{x+4*b} {y-h}L{x+9*b} {y}", c="#c9d4db", k=5 * b)
    R_ = 190 * b; kan = "".join(g(yol(f"M-9 0C-26 {-R_*.3} -14 {-R_*.7} 2 {-R_}C12 {-R_*.6} 12 {-R_*.3} 9 0z", "#ffffff", k=3.5) + cizgi(1, -20, 2, -R_ * .85, "#c9d4db", 3), don=don + i * 120) for i in range(3))
    yay_ = "".join(g(yol(f"M{R_*.86*math.sin(q):.0f} {-R_*.86*math.cos(q):.0f}A{R_*.86:.0f} {R_*.86:.0f} 0 0 1 {R_*.86*math.sin(q+.62):.0f} {-R_*.86*math.cos(q+.62):.0f}", c="#6d8ea3", k=6) + yol(f"M{R_*.6*math.sin(q+.1):.0f} {-R_*.6*math.cos(q+.1):.0f}A{R_*.6:.0f} {R_*.6:.0f} 0 0 1 {R_*.6*math.sin(q+.6):.0f} {-R_*.6*math.cos(q+.6):.0f}", c="#6d8ea3", k=4), don=don + i * 120) for i in range(3) for q in (.3,))
    return s + g(yay_ + kan + el(0, 0, 17 * b, renk="#dfe6eb", k=4), x, y - h)
s = gok(W, H, 720, "#8ccbf0", "#eaf6fc", "#8cbf6a") + bulut(1160, 120, .9) + bulut(260, 110, .8) + yol("M0 640Q240 520 520 620T1060 590T1700 600V900H0z", "#b9d9a4", "#7fa86a", 3) + yol("M0 800Q420 600 900 690T1700 680V900H0z", "#7fb95f", "#4d7f3a", 4)
s += turbin(480, 730, 400, .95, 18) + turbin(930, 700, 440, 1.08, -25) + turbin(1390, 690, 400, .95, 48)
for x, yy, L in ((30, 250, 190), (60, 330, 230), (24, 415, 200), (640, 545, 150), (1120, 520, 140)): s += yol(f"M{x} {yy}q{L*.25}-22 {L*.5} 0t{L*.5} 0", c="#5f8fae", k=7)
r = random.Random(5)
for x, yy in ((150, 560), (300, 470), (610, 380), (720, 620), (1090, 610), (1180, 430), (1560, 520)): s += yaprak(x, yy, 46, r.randint(60, 115), r.choice(["#5fa653", "#d9a03a", "#8bbf4a"]))
for x in range(20, W, 62): yy = 860 + (x * 37) % 30; s += yol(f"M{x} {yy}q8-34 46-44M{x+8} {yy}q14-24 52-26M{x+3} {yy}q2-30 26-52", c="#3f7a34", k=4)
R["P21"] = (W, H, s)
# ---- baraj parçaları
def su_dolgu(p, ust_="#6fb9e6", alt_="#2f7fb8"):
    d, u = grad(ust_, alt_); return d + yol(p, u, "#2b6c99", 3)
def santral(x, y, b=1, renk="#e8d9b8"):
    s = dik(-95, -92, 190, 92, renk, k=4) + yol("M-108-92L-88-128H88L108-92z", "#b5524a", k=4) + "".join(dik(-78 + i * 42, -72, 26, 30, "#9fd0ea", 2) for i in range(4)) + dik(-16, -36, 32, 36, "#6b4a32", 2)
    return g(s, x, y, b)
def direk(x, y, b=1): return g(yol("M-24 0L-6-170H6L24 0M-20-34L15-90M20-34L-15-90M-13-104H13M-44-140H44M-34-116H34", c="#5b6975", k=5), x, y, b)
def cam_agac(x, y, b=1, renk="#3f7d4c"): return g(dik(-7, -26, 14, 26, "#7a5436") + yol("M0-150L34-92H16L46-54H20L58-18H-58L-20-54H-46L-16-92H-34z", renk, k=3) + yol("M-6-128L-22-96M-4-90L-34-54", c="#fff", k=3, op=.25), x, y, b)
def daglar(p, renk, kar=True):
    s = ""
    for x, y, w, tb in p:
        s += cokgen([(x - w, tb), (x - w * .45, y + (tb - y) * .48), (x - w * .3, y + (tb - y) * .36), (x, y), (x + w * .28, y + (tb - y) * .3), (x + w * .5, y + (tb - y) * .56), (x + w, tb)], renk, "#5c7488", 3)
        if kar: h = (tb - y); s += cokgen([(x - w * .3 * .72, y + h * .26), (x, y), (x + w * .28 * .8, y + h * .24), (x + w * .12, y + h * .2), (x + w * .03, y + h * .29), (x - w * .1, y + h * .2)], "#fff", "#5c7488", 2)
    return s
W, H = 1800, 860
s = gok(W, H, 640, "#9ad0ef", "#eef7fb", "#a9cf8b") + bulut(1500, 110, 1.1) + bulut(980, 90, .7) + daglar([(180, 90, 360, 640), (560, 120, 340, 640), (1330, 250, 330, 700), (1660, 200, 340, 700)], "#a3b8c7")
s += yol("M880 640Q1250 520 1800 560V860H880z", "#8fc06f", "#5b8a48", 3) + su_dolgu("M-10 262H846L812 770H-10z")
s += "".join(yol(f"M{x} {yy}h{L}", c="#fff", k=4, op=.6) for x, yy, L in ((60, 284, 120), (290, 300, 90), (520, 282, 140), (150, 330, 70), (650, 324, 80)))
s += yol("M-10 520C160 560 260 690 470 716S760 726 800 740H1800V870H-10z", "#a97f55", "#6d4c2f", 4) + yol("M-10 600C140 640 260 770 520 790S1300 800 1800 800V870H-10z", "#8d673f", "none", 0, .6)
d, u = grad("#dfe5e8", "#aeb9c0", "x")
s += yol("M1120 740C1240 726 1330 742 1450 734S1700 742 1810 732V806H1096z", "#4fa3d8", "#2b6c99", 3) + "".join(yol(f"M{x} {yy}q18-9 36 0t36 0", c="#fff", k=4, op=.85) for x, yy in ((1200, 764), (1340, 784), (1480, 762), (1620, 784), (1720, 760)))
s += d + yol("M836 208H920V236L1000 440L1096 806H800z", u, k=5) + dik(824, 190, 108, 22, "#c3ccd2", 3, k=4) + "".join(cizgi(832 + i * 23, 190, 832 + i * 23, 168, K, 3) for i in range(5)) + cizgi(830, 168, 926, 168, K, 4)
s += "".join(yol(f"M{836-i*4} {300+i*90}H{936+i*27}", c="#98a5ad", k=2.5) for i in range(5))
s += yol("M1046 700Q1052 676 1070 700V760H1050z", "#36424e", k=3) + yol("M1062 712C1110 706 1140 730 1150 768L1080 776z", "#d9f0fb", "#6fb3d9", 3) + "".join(el(1150 + i * 14, 758 + (i * 11) % 18, 9 - i, renk="#fff", c="#8cc4e2", k=2) for i in range(5))
s += santral(1240, 716, 1.05) + direk(1420, 712, .95) + direk(1640, 700, .8) + yol("M1378 580Q1510 640 1605 588M1462 580Q1590 640 1675 588", c="#5b6975", k=2.5) + "".join(cam_agac(x, yy, b) for x, yy, b in ((1525, 700, .75), (1740, 705, .9)))
R["P05"] = (W, H, s)
# ---- P51 bahar / kuraklık (gölü sağda, kemerli yamaç; aynı vadi)
def vadi(kurak):
    w, h = 880, 640; s = gok(w, h, 420, "#f3d9a6" if kurak else "#8fcdf0", "#fbf1dc" if kurak else "#eaf6fc", "#c9b579" if kurak else "#93c572")
    s += (gunes(120, 95, 46) if kurak else bulut(150, 100, .75) + bulut(560, 70, .55)) + daglar([(640, 90, 300, 430), (840, 130, 260, 430), (90, 230, 240, 430)], "#b9a88c" if kurak else "#8faabb", not kurak)
    # göl çanağının arka yamacı (su çekilince görünür)
    s += yol("M392 184H890V600H360z", "#c9a878", "#8a6a42", 3)
    if kurak:
        r = random.Random(9)
        for i in range(8):
            for j in range(4):
                x, yy = 420 + i * 62 + (j % 2) * 26, 214 + j * 62; s += yol(f"M{x} {yy}l{r.randint(18,30)} {r.randint(-12,12)}l{r.randint(16,26)} {r.randint(8,20)}M{x+22} {yy}l{r.randint(-8,8)} {r.randint(22,36)}l{r.randint(-18,-6)} {r.randint(10,18)}", c="#80603a", k=3)
    yy = 470 if kurak else 190
    s += su_dolgu(f"M{340} {yy}H890V640H330z") + "".join(yol(f"M{x} {yy+q}h{L}", c="#fff", k=4, op=.6) for x, q, L in ((440, 18, 70), (590, 28, 90), (760, 16, 70)))
    s += yol("M330 560C420 566 480 590 560 588S760 540 890 480V650H330z", "#a97f55", "#6d4c2f", 4)
    if kurak: s += yol("M0 600H240V650H0z", "#b0915c", "none", 0)
    ot = "#bfa765" if kurak else "#7fb95f"; s += yol("M-10 560Q120 544 260 566V650H-10z", ot, "#6d6a3a", 3)
    d, u = grad("#aeb9c0", "#dfe5e8", "x"); s += d + yol("M330 150H392V600H190L262 380z", u, k=5) + dik(320, 134, 82, 20, "#c3ccd2", 3, k=4) + "".join(yol(f"M{322-i*22} {230+i*76}H392", c="#98a5ad", k=2.5) for i in range(5))
    s += santral(112, 566, .92, "#d8e2ea") + (cam_agac(28, 590, .55, "#8a8a4a") if kurak else cam_agac(28, 590, .55))
    return s + (yol("M200 640Q220 610 250 600L330 600V640z", "#8d673f", "none", 0, .4))
R["P51"] = paneller([vadi(0), vadi(1)], 880, 640)
# ---- P26 vinç topu
def yikim(an):
    w, h, y = 880, 680, 600; s = gok(w, h, y, "#cfe2ee", "#f6f3ea", "#c2a981") + dik(0, y, w, 80, "#b89a6e", c="none", k=0) + "".join(dik(x, y - q, 90, q, "#d3dde3", c="#b9c7cf", k=2) for x, q in ((60, 190), (150, 250), (330, 160), (420, 220)))
    tx, ty, L, r = 520, 96, 316, 48
    # duvar
    wx = 672; i = _id(); du = dik(wx, 190, 230, y - 190, "#c4634a", k=4) + "".join(cizgi(wx, 190 + j * 34, w, 190 + j * 34, "#e9cdbd", 4) + "".join(cizgi(wx + 34 + q * 68 - (34 if j % 2 else 0), 190 + j * 34, wx + 34 + q * 68 - (34 if j % 2 else 0), 224 + j * 34, "#e9cdbd", 4) for q in range(4)) for j in range(12)) + dik(740, 250, 90, 96, "#5b6b78", k=4) + cizgi(785, 250, 785, 346, "#c9d4db", 4)
    s += f'<clipPath id="{i}"><path d="M{wx} 204L700 190L724 206L760 190H{w}V{y}H{wx}z"/></clipPath><g clip-path="url(#{i})">{du}</g>' + yol(f"M{wx} {y}V204L700 190L724 206L760 190H{w}", k=4)
    # paletli vinç
    def kafes(x1, y1, x2, y2, e, n=9):
        a = math.atan2(y2 - y1, x2 - x1); D = math.hypot(x2 - x1, y2 - y1); q = cizgi(0, -e, D, -e * .45, "#d98a12", 8) + cizgi(0, e, D, e * .45, "#d98a12", 8); f = lambda t: e * (1 - .55 * t)
        for k_ in range(n): t, u_ = k_ / n, (k_ + 1) / n; q += cizgi(D * t, -f(t) if k_ % 2 else f(t), D * u_, f(u_) if k_ % 2 else -f(u_), "#d98a12", 4)
        return g(q, x1, y1, 1, math.degrees(a))
    s += cizgi(96, 420, tx, ty, "#5b6975", 4) + kafes(226, 500, tx, ty, 20) + el(tx, ty, 15, renk="#5b6975", k=4)
    s += dik(60, 548, 260, 52, "#36424e", 26, k=4) + "".join(el(88 + q * 51, 574, 16, renk="#8b98a4") for q in range(5)) + dik(120, 528, 150, 22, "#5b6975", 4)
    s += yol("M66 452H176V528H66Q56 528 56 516V462Q56 452 66 452z", "#d98a12", k=4) + yol("M172 528V440Q172 428 184 428H244Q256 428 262 440L282 490V528z", "#f0b429", k=4) + yol("M200 444H242L258 488H200z", "#cfe8f5") + cizgi(96, 452, 96, 418, K, 6)
    a = 0 if an == 1 else math.asin((wx - r - tx) / L); bx, by = tx + L * math.sin(a), ty + L * math.cos(a); n = 15
    if an == 2:
        s += "".join(yol(f"M{tx+R_*math.sin(a0):.0f} {ty+R_*math.cos(a0):.0f}A{R_} {R_} 0 0 0 {tx+R_*math.sin(a1):.0f} {ty+R_*math.cos(a1):.0f}", c="#8296a5", k=6) for R_, a0, a1 in ((L - 34, -.32, .12), (L, -.42, .1), (L + 34, -.3, .14)))
        s += cokgen([(wx - 2, by - 62), (wx + 20, by - 40), (wx + 12, by - 14), (wx + 36, by + 4), (wx + 14, by + 22), (wx + 24, by + 50), (wx - 2, by + 66)], "#7d4a3a", k=3) + yol(f"M{wx+36} {by+4}l34-22 16 10M{wx+20} {by-40}l22-30M{wx+24} {by+50}l30 20 10 28", c=K, k=4)
        for x, yy, q in ((640, by - 92, 20), (606, by - 118, -30), (668, by - 128, 48), (598, by + 84, 12), (636, by + 112, -24), (652, by + 74, 60)): s += g(dik(-20, -11, 40, 22, "#c4634a", 2), x, yy, 1, q)
        s += "".join(el(x, yy, q, renk="#dcc7ae", c="none", k=0, op=.7) for x, yy, q in ((640, 560, 30), (610, 585, 26), (660, 590, 24)))
        s += "".join(g(dik(-20, -11, 40, 22, "#c4634a", 2), x, y - 8, 1, q) for x, q in ((590, 8), (644, -14)))
    dx, dy = math.sin(a), math.cos(a)
    for k_ in range(n): t = 14 + (L - r - 22) * (k_ + .5) / n; s += g(el(0, 0, 5 if k_ % 2 else 7, 12, "none", "#36424e", 4), tx + t * dx, ty + t * dy, 1, -math.degrees(a))
    return s + kure(bx, by, r, "#6b7782", "#2b3743") + el(bx - r * dx, by - r * dy, 9, renk="#5b6975")
R["P26"] = paneller([yikim(1), yikim(2)], 880, 680)
# ---- P37 apartman (zemin + 5 kat)
def saksi_cicek(x, y, b): return g(saksi(0, 0, 60, 46) + "".join(cizgi(0, -44, a, -72 + abs(a) * .4, "#4d8a3f", 4) for a in (-20, -7, 8, 21)) + "".join(yaprak(a, -46, 22, q) for a, q in ((-8, -60), (8, 60))) + "".join(el(a, -76 + abs(a) * .45, 9, renk="#e4577a", k=2.5) + el(a, -76 + abs(a) * .45, 3, renk="#ffe27a", k=0) for a in (-22, -7, 8, 23)), x, y, b)
def bina(kat, b):
    w, h, F, y0 = 600, 850, 122, 822; s = gok(w, h, y0, "#a9d8f2", "#eef8fc", "#8b98a4") + bulut(60, 90, .5)
    s += dik(70, y0 - 6 * F, 460, 6 * F, "#f0dcb8", k=4) + dik(56, y0 - 6 * F - 26, 488, 28, "#a9573f", 3, k=4) + dik(120, y0 - 6 * F - 62, 40, 36, "#a9573f")
    s += dik(260, y0 - 92, 80, 92, "#8a5a36", 3, k=4) + cizgi(300, y0 - 92, 300, y0, K, 3) + "".join(dik(x, y0 - 88, 84, 58, "#a9d3ea", 3) + cizgi(x + 42, y0 - 88, x + 42, y0 - 30, K, 2) for x in (106, 410))
    for k_ in range(1, 6):
        t = y0 - k_ * F; s += cizgi(70, t, 530, t, "#c9ab78", 5)  # kat döşemesi
        s += dik(100, t - 96, 74, 60, "#a9d3ea", 3) + cizgi(137, t - 96, 137, t - 36, K, 2)
        s += dik(300, t - 104, 86, 102, "#a9d3ea", 3) + cizgi(343, t - 104, 343, t - 2, K, 2)
        s += dik(222, t - 6, 266, 13, "#d9c49a", 2) + "".join(cizgi(232 + i * 20.5, t - 4, 232 + i * 20.5, t - 46, "#5b6975", 4) for i in range(13)) + dik(224, t - 52, 262, 9, "#5b6975", 3, k=2)
    t = y0 - kat * F; return s + saksi_cicek(430, t - 52, b) + dik(212, t - 116, 286, 128, "none", 3, "#1f2933", 3)
R["P37"] = paneller([bina(5, .38), bina(5, .7), bina(2, .7)], 600, 850)
bas(__file__, R)
