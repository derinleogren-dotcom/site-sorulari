"""FB.6.4.6 Cisimlerin rengi, ikinci grup: P11 P17 P31"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
S = al("FB.6.4.6"); R = {}
def tavsan(x, y, b=1):  # beyaz peluş, siyah burun; ışık altındaki rengi verilmez
    w, c = "#ffffff", "#8b98a4"; e = "".join(yol(f"M{t*20}-330C{t*10}-420 {t*20}-520 {t*56}-530C{t*96}-528 {t*92}-410 {t*62}-326z", w, K, 5) + yol(f"M{t*38}-350C{t*30}-420 {t*36}-490 {t*56}-498C{t*76}-492 {t*70}-410 {t*56}-346z", "#eceff2", c, 3) for t in (-1, 1))
    s = golge(0, 2, 170) + e + el(0, -110, 112, 116, w, K, 5) + el(0, -96, 68, 76, "#f4f6f8", c, 3) + "".join(el(t * 92, -30, 58, 36, w, K, 5) + el(t * 100, -26, 26, 17, "#eceff2", c, 3) + g(el(0, 44, 30, 58, w, K, 5), t * 92, -196, 1, -t * 28) for t in (-1, 1))
    s += yol(leke(0, -276, 116, 94, 4, 26, .035), w, K, 5) + "".join(el(t * 44, -290, 10, 13, K, "none", 0) + el(t * 44 + 3, -295, 3.5, renk="#fff", c="none", k=0) for t in (-1, 1)) + el(0, -258, 20, 15, "#101216", K, 3) + yol("M0-243V-230Q-16-214-30-226M0-230Q16-214 30-226", c=K, k=4)
    return g(s + yol("M-70-200Q0-176 70-200L62-184Q0-160-62-184z", "#dfe4e8", c, 3) + "".join(yol(f"M{a} {d}q5 9 12 9", c="#c3ccd3", k=3) for a, d in ((-66, -330), (54, -334), (-84, -262), (72, -262), (-50, -136), (36, -140), (-24, -60), (20, -48))), x, y, b)
def p11():
    W, H = 1500, 1140; s = dik(0, 0, W, H, "#4a3f52", c="none", k=0) + "".join(dik(x + 60 * (j % 2), 56 * j, 118, 54, "#54485d", 3, "#3e3446", 3) for j in range(21) for x in range(-120, 1500, 120)) + dik(60, 90, 1380, 960, "#7a5438", 8, k=7) + dik(110, 140, 1280, 850, "#b9b2c0", 0, k=6) + dik(110, 850, 1280, 140, "#a07c5c", 0, k=5) + yol("M40 90H1460L1500 24H0z", "#d9a441", k=7) + "".join(yol(f"M{x} 90L{x-10} 24H{x+58}L{x+60} 90z", "#ffffff", k=4) for x in range(60, 1440, 180))
    s += cizgi(110, 172, 1390, 172, "#59636e", 16) + cizgi(110, 172, 1390, 172, "#8b98a4", 8)
    # iki yanda sönük oyuncak küpler
    s += "".join(dik(x, y, 96, 96, c, 8, k=5) + dik(x + 18, y + 18, 60, 60, "none", 6, "#fff", 5) for x, y, c in ((190, 836, "#8b98a4"), (298, 836, "#aab4bc"), (244, 740, "#9aa4ad"), (1200, 836, "#aab4bc")))
    s += dik(560, 880, 380, 60, "#c9a27a", 6, k=5); T = (750, 640); L = ((430, "#d8362b", 0), (750, "#3fa24a", 0), (1070, "#2f62c8", 1))
    s += tavsan(750, 884, .78)
    for x, c, on in L:
        a = max(-38, min(38, S.spotaci(x, 186, *T))); s += S.spot(x, 186, a, c, False, 1.05, bool(on))
        if on:   # yalnız çizgisel ışın (renk söylemez)
            for d in (-34, -12, 12, 34):
                p = S.spotcam(x, 186, a, 1.05, d); q_ = math.radians(a + d * -.22); s += cizgi(p[0] - 14 * math.sin(q_), p[1] + 14 * math.cos(q_), p[0] - 190 * math.sin(q_), p[1] + 190 * math.cos(q_), K, 5, "26 14")
    return W, H, s + yol("M160 470L330 250M190 540L300 396", c="#fff", k=9, op=.35)
R["P11"] = p11()
def et(x, y, b, renk, don=0): return g(yol("M-110 26C-130-30-86-72-20-70C50-70 118-52 116 0C112 52 60 62 10 58C-40 74-98 66-110 26z", renk[0], K, 5) + yol("M-104 34C-86 70-40 74 10 58C60 62 112 52 116 0", c=renk[1], k=9) + yol("M-74-14Q-30-44 0-18T70-26M-60 24Q-20 4 20 24T84 14", c=renk[2], k=6) + el(-62, 6, 16, 12, renk[2], K, 3), x, y, b, don)
def maydanoz(x, y, b, y1, y2, sap):
    s = "".join(yol(f"M0 60Q{a*.2:.0f} 0 {a} {c}", c=sap, k=7) for a, c in ((-80, -40), (-44, -84), (0, -104), (46, -86), (82, -38), (-24, -46), (26, -44)))
    for i, (a, c) in enumerate(((-84, -46), (-48, -94), (0, -116), (50, -96), (86, -44), (-26, -54), (28, -52), (0, -78))):
        s += "".join(g(yol("M0 4L-15-8L-9-15L-18-28L-5-26L0-40L5-26L18-28L9-15L15-8z", y1, y2, 3), a, c, 1.15, d) for d in (-62, 0, 62))
    return g(s + dik(-15, 34, 30, 17, "#e9dcc0", 3, k=3.5), x, y, b)
def p17(kirmizi):
    w, h = 900, 820
    P = {"duvar": "#e8eef0", "derz": "#cfd9de", "tepsi": "#f4f6f7", "ic": "#dfe6ea", "tez": "#b9c4cc", "et": ("#c8473f", "#96302c", "#f0b9b0"), "yes": ("#3f9a3c", "#1f5a24", "#5fae4a")} if not kirmizi else {"duvar": "#8f2a26", "derz": "#74201d", "tepsi": "#f0584c", "ic": "#d9463c", "tez": "#7d2420", "et": ("#f5291c", "#c4170e", "#ff5a4a"), "yes": ("#1c0c0b", "#0b0505", "#241010")}
    s = dik(0, 0, w, h, P["duvar"], c="none", k=0) + "".join(cizgi(0, y, w, y, P["derz"], 4) for y in range(0, 560, 70)) + "".join(cizgi(x, 0, x, 560, P["derz"], 4) for x in range(40, 900, 100)) + dik(0, 560, w, 260, P["tez"], 0, k=5) + dik(0, 740, w, 80, "#59636e" if not kirmizi else "#3d1210", 0, k=5)
    isik = "#fffbe6" if not kirmizi else "#ff6a58"; s += f'<path d="M340 250H560L840 700H60z" fill="{isik}" opacity="{.6 if not kirmizi else .3}"/>'
    s += cizgi(450, 0, 450, 110, K, 9) + yol("M412 110H488L590 236H310z", "#c4ccd3" if not kirmizi else "#d8261c", k=6) + el(450, 238, 140, 24, "#fffdf0" if not kirmizi else "#ff8a78", K, 5) + yol("M400 130L352 206", c="#fff", k=9, op=.6)
    s += golge(450, 726, 390) + yol("M90 560H810L860 712H40z", P["tepsi"], K, 6) + yol("M126 580H774L812 690H88z", P["ic"], K, 3.5)
    return s + et(230, 640, .82, P["et"], -6) + et(390, 612, .78, P["et"], 8) + et(452, 672, .8, P["et"], -3) + maydanoz(686, 640, 1.12, *P["yes"])
R["P17"] = paneller([p17(0), p17(1)], 900, 820)
def p31():
    w, h = 460, 560; L = []; q = random.Random(5)
    def zemin(c1, c2, y=400): d, u = grad("#a9d8f2", "#e8f5fb"); return d + dik(0, 0, w, h, u, c="none", k=0) + dik(0, y, w, h, c1, c="none", k=0) + cizgi(0, y, w, y, c2, 4)
    s = zemin("#cdb38c", "#a88f68")   # kömür
    for i, (x, y, r) in enumerate(((110, 440, 62), (220, 446, 66), (336, 442, 62), (160, 366, 60), (280, 364, 62), (222, 292, 58), (70, 492, 46), (396, 492, 44), (166, 496, 56), (282, 500, 58))):
        P = [(x + r * q.uniform(.84, 1.06) * math.cos(t), y + r * .82 * q.uniform(.84, 1.06) * math.sin(t)) for t in (j * math.pi / 3.5 + i for j in range(7))]; m = (x - r * .1, y - r * .16); s += cokgen(P, "#1b1d21", "#08090b", 5) + "".join(cokgen([P[j], P[(j + 1) % 7], m], ("#23262b", "#2f343a", "#1b1d21", "#3b4148")[(i + j) % 4], "#08090b", 1.5) for j in range(7))
    L.append(s); d, u = grad("#ffffff", "#dfeaf2")   # kar
    s = zemin("#e9f1f6", "#b9cbd8", 430) + golge(240, 500, 200, .08) + d + yol("M30 500C40 430 90 410 120 360C150 300 180 250 236 246C290 244 306 300 340 350C366 392 424 420 436 500Q240 540 30 500z", u, "#a9bccb", 5) + "".join(yol(f"M{x} {y}q{a} -14 {2*a} 2", c="#c3d3de", k=4) for x, y, a in ((150, 380, 30), (250, 330, 26), (90, 460, 34), (220, 440, 40), (330, 450, 34), (200, 296, 22))) + "".join(g("".join(yol("M0-9V9", c="#a9c9dc", k=2.6, ek=f'transform="rotate({t})"') for t in (0, 60, 120)), x, y) for x, y in ((180, 420), (290, 392), (120, 490), (370, 490), (250, 480), (230, 270))); L.append(s)
    # domates
    x, y = 230, 390; d, u = grad("#ff7a5c", "#c4231a", "r", "#e5382b"); s = zemin("#d9b48a", "#b98f62", 440) + golge(x, 512, 150, .22) + d + yol(f"M{x} {y-104}C{x-60} {y-150} {x-164} {y-110} {x-160} {y-4}C{x-156} {y+92} {x-70} {y+122} {x} {y+120}S{x+156} {y+92} {x+160} {y-4}C{x+164} {y-110} {x+60} {y-150} {x} {y-104}z", u, K, 6) + yol(f"M{x-60} {y-112}Q{x-104} {y-60} {x-108} {y+10}M{x+60} {y-112}Q{x+104} {y-60} {x+108} {y+10}", c="#b8221a", k=4, op=.6) + "".join(g(yol("M0 6Q-15-24 0-84Q15-24 0 6z", "#4f9a45", K, 4), x, y - 108, 1, a) for a in (-96, -140, 96, 140, 180)) + kn(f"M{x} {y-108}Q{x+4} {y-150} {x+26} {y-170}", "#5f8f3a", 13, 4) + yol(f"M{x-124} {y-10}Q{x-122} {y-66} {x-84} {y-92}", c="#fff", k=13, op=.8); L.append(s)
    # asma yaprağı
    d, u = grad("#8fd06a", "#4f9a45"); s = zemin("#d5e8bd", "#a9c98a", 520) + kn("M-10 236Q120 170 250 206T470 170", "#8a6242", 17, 4) + kn("M236 206Q226 230 230 262", "#6b9a45", 10, 3)
    yp = "M230 262C210 236 176 226 150 236L156 254L122 250L130 276C96 280 70 300 58 330L88 338L62 362L92 370C96 398 90 424 104 446L130 434L132 462L158 450C174 480 200 508 230 536C260 508 286 480 302 450L328 462L330 434L356 446C370 424 364 398 368 370L398 362L372 338L402 330C390 300 364 280 330 276L338 250L304 254L310 236C284 226 250 236 230 262z"
    s += d + yol(yp, u, "#2f6b2a", 6) + yol("M230 264V520M230 270L104 346M230 270L356 346M230 270L140 440M230 270L320 440M176 304L150 262M284 304L310 262M160 312L110 380M300 312L350 380M196 350L190 440M264 350L270 440", c="#dff0c0", k=5); L.append(s)
    return paneller([x + el(230, 76, 50, renk="#ffffff", c=K, k=4) + isaret(t, 230, 76, b=30, renk="#111820") for x, t in zip(L, ("yildiz", "ucgen", "daire", "kare"))], w, h)
R["P31"] = p31()
bas(__file__, R)
