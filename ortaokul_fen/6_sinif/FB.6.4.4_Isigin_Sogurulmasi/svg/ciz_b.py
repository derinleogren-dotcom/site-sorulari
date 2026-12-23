"""FB.6.4.4 Işığın soğurulması, ikinci grup: P14 P18"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
R = {}
def tenis(x, y, r=26): return el(x, y, r, renk="#d6e84a", k=4) + yol(f"M{x-r*.75:.0f} {y-r*.6:.0f}Q{x-r*.05:.0f} {y} {x-r*.75:.0f} {y+r*.6:.0f}M{x+r*.75:.0f} {y-r*.6:.0f}Q{x+r*.05:.0f} {y} {x+r*.75:.0f} {y+r*.6:.0f}", c="#fff", k=3.5)
def p14(i):
    w, h = 620, 640; s = duvar(w, h, "#e4eef2") + dik(0, 540, w, 100, "#c9a27a", c="none", k=0) + cizgi(0, 540, w, 540, K, 4) + golge(430, 572, 110) + yol("M340 580L400 540H470L530 580z", "#7a5438", k=5)
    on = "M462 556V130L396 96V522z"; s += yol(on, "#7a4fa0" if i == 1 else "#d9a866", k=5) + yol("M462 556V130L484 122V544z", "#b5834a", k=4)
    if i != 1: s += "".join(yol(f"M{396+t} {522+t*.52:.0f}V{96+t*.52:.0f}", c="#c08f50", k=3) for t in (20, 40))
    else: q = random.Random(3); s += yol("M396 96L" + "L".join(f"{386+8*(j%2)} {106+j*14}" for j in range(30)) + "L396 522z", "#9b6fc4", k=4) + "".join(yol(f"M{q.randint(402, 452)} {q.randint(140, 500)}l6 -9", c="#a884cc", k=3) for _ in range(46))
    if i == 2: s += el(429, 322, 25, 64, "#e4eef2", K, 5) + yol("M443 274Q457 322 443 370", c="#8a5f30", k=7)
    nok = lambda d: yol(d, c="#c62828", k=6, ek='stroke-dasharray="16 13"'); kol = tutel(132, 380, 158, 1.05, "#e08a3c", 210)
    if i == 0: return s + nok("M170 366Q290 240 424 262") + nok("M424 292Q300 300 226 428") + kol + tenis(214, 452)
    if i == 1: return s + nok("M170 366Q280 210 400 196") + tenis(424, 196) + tenis(428, 312) + tenis(424, 428) + kol
    return s + nok("M170 366Q300 280 428 318") + nok("M488 344Q530 370 552 410") + kol + tenis(552, 432)
R["P14"] = paneller([p14(i) for i in range(3)], 620, 640)
def p18(gunesli):
    w, h = 900, 760; cam = "M170 96H730L836 398H64z"; d, u = grad("#7cc3ee", "#dff1fb"); s = dik(0, 0, w, h, "#3b434d", c="none", k=0) + d + yol(cam, u, K, 7)
    s += f'<clipPath id="cam{gunesli}"><path d="{cam}"/></clipPath><g clip-path="url(#cam{gunesli})">' + dik(0, 320, w, 100, "#a9adb2", c="none", k=0) + yol("M0 320V270Q200 236 420 268T900 256V320z", "#8cbf6a", "#5b8a42", 3) + "".join(cizgi(x, 320, x + (x - 450) * .5, 400, "#fff", 6) for x in range(100, 850, 125)) + gunes(640, 160, 38)
    if gunesli:   # katlanır parlak güneşlik
        for i in range(10):
            dd, uu = grad("#f7fafc", "#aab6c0", "x") if i % 2 else grad("#b9c4cc", "#ffffff", "x"); s += dd + cokgen([(150 + i * 60, 88), (210 + i * 60, 88), (128 + i * 80, 404), (48 + i * 80, 404)], uu, k=4)
        s += "".join(yol(f"M{200+i*110} {150+(i%2)*70}l-10 60", c="#fff", k=8, op=.8) for i in range(5))
    s += "</g>" + yol(cam, "none", K, 9) + yol("M0 0H900V60Q450 96 0 60z", "#c9c2b4", K, 5) + yol("M0 60Q60 66 164 78L60 400L0 420zM900 60Q840 66 736 78L840 400L900 420z", "#6d7680", K, 5) + dik(442, 78, 16, 40, "#2a3038", 2) + dik(380, 112, 140, 44, "#2a3038", 14, k=4) + dik(390, 120, 120, 28, "#a9c4d2", 8, k=2.5)
    s += yol("M0 420Q60 392 200 388H700Q840 392 900 420V600H0z", "#15181c", K, 6) + yol("M30 436Q80 414 210 410H690Q820 414 870 436", c="#3d444d", k=6) + dik(392, 456, 116, 78, "#0c0e11", 8, "#4b545e", 4) + "".join(dik(x, 470, 86, 34, "#22272d", 6, "#4b545e", 3) + "".join(cizgi(x + t, 474, x + t, 500, "#4b545e", 3) for t in (20, 43, 66)) for x in (36, 290, 526, 778)) + dik(610, 520, 210, 56, "#1d2126", 8, "#4b545e", 3)
    s += yol("M392 548H508L540 760H360z", "#2a3038", K, 5) + kn("M450 640V592", "#8b98a4", 9) + el(450, 582, 18, renk="#15181c", c="#5b6670", k=4) + "".join(el(x, 492, 26, renk="#101316", c="#5b6670", k=3) for x in (170, 236))
    s += el(204, 580, 128, 122, "none", "#5b6670", 34) + el(204, 580, 128, 122, "none", "#15181c", 27) + yol("M84 566H324M204 590V694", c="#5b6670", k=30) + yol("M84 566H324M204 590V694", c="#1d2126", k=22) + el(204, 580, 42, renk="#262b31", c="#5b6670", k=4) + yol("M96 530Q120 474 176 462", c="#56606b", k=6)
    s += "".join(yol(f"M{x} 760V690Q{x+10} 640 {x+70} 640H{x+190}Q{x+250} 640 {x+260} 690V760z", "#5a6b7d", K, 5) for x in (74, 566))
    f = lambda *p: ok(*p, K, 12) + ok(*p, "#ffd21f", 7)
    if gunesli: return s + "".join(f(x + 74, 116, x, 250) + f(x - 8, 250, x - 84, 126) for x in (250, 430, 600))
    return s + "".join(f(*p) for p in ((300, 130, 200, 462), (430, 180, 330, 440), (570, 180, 470, 440), (720, 180, 620, 440)))
R["P18"] = paneller([p18(1), p18(0)], 900, 760)
bas(__file__, R)
