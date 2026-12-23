import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svciz import *
R = {}
# ---- P08 lastikli kutular (biraz yukarıdan)
def kutu(w, kal, dalga):
    """w: kutu boyu; kal: lastik kalınlığı; dalga: (tel sayısı, genlik) titreşim izleri."""
    PW, PH = 840, 540; X = PW / 2; L, Rr = X - w / 2, X + w / 2; e = 34; T, A = 230, 460
    s = dik(0, 0, PW, 170, "#e3ecf1", c="none", k=0) + dik(0, 170, PW, PH - 170, "#c99a6b", c="none", k=0) + cizgi(0, 170, PW, 170, K, 3) + "".join(yol(f"M0 {y}C200 {y+8} 560 {y-9} {PW} {y+3}", c="#b48556", k=2.5) for y in (200, 250, 310, 370, 430, 500))
    s += cokgen([(L + 10, A + 6), (Rr + 14, A + 6), (Rr + 34, A + 24), (L + 24, A + 24)], "#000", "none", 0, .16)
    s += cokgen([(L + e, T - 70), (Rr - e, T - 70), (Rr, T + 40), (L, T + 40)], "#8a5a34", K, 4)                 # iç
    s += cokgen([(L + e, T - 70), (Rr - e, T - 70), (Rr - e, T + 4), (L + e, T + 4)], "#a06b40", K, 3) + cokgen([(L + e, T + 4), (Rr - e, T + 4), (Rr - 14, T + 40), (L + 14, T + 40)], "#7a4c2a", "none", 0)
    s += yol(f"M{L+e} {T-70}L{L+e} {T+4}L{L+14} {T+40}M{Rr-e} {T-70}L{Rr-e} {T+4}L{Rr-14} {T+40}", k=3)
    s += dik(L, T + 40, w, A - T - 40, "#d8a46c", 3, k=4) + yol(f"M{L+w*.08} {T+88}q{w*.2}-12 {w*.42} 0t{w*.4}-2M{L+w*.06} {T+140}q{w*.25} 12 {w*.46} 0t{w*.4} 4", c="#a87846", k=2.5)
    y = T - 16; n, gen = dalga; a, b = L + 17, Rr - 17                                                               # lastik düzlemi
    for i in range(1, n + 1):
        for q in (-1, 1): s += yol(f"M{a+4} {y}Q{X} {y+q*2*gen*i/n} {b-4} {y}", c="#ffb3a6", k=2.6 if kal < 12 else 6, op=.95 - .35 * i / n)
    s += yol(f"M{a} {y}H{b}", c="#7d1d13", k=kal + 4) + yol(f"M{a} {y}H{b}", c="#e0503f", k=kal) + (cizgi(a + 6, y - kal * .22, b - 6, y - kal * .22, "#ff9d8f", kal * .18) if kal > 12 else "")
    for x, q in ((a, -1), (b, 1)): s += yol(f"M{x} {y}L{x+q*22} {y+66}V{A-12}", c="#7d1d13", k=kal + 4) + yol(f"M{x} {y}L{x+q*22} {y+66}V{A-12}", c="#e0503f", k=kal)
    return s
R["P08"] = paneller([kutu(330, 5, (6, 30)), kutu(660, 20, (2, 80))], 840, 540)
# ---- P18 sivilce kesiti
def deri(ev):
    PW, PH = 560, 640; X = 300; kir = ev == 3; Y = 150
    yu = f"M0 {Y}C90 {Y-6} 150 {Y+4} 210 {Y}" if not kir else f"M0 {Y}C70 {Y-2} 120 {Y-4} 170 {Y-34}C214 {Y-76} 250 {Y-84} 270 {Y-84}"
    yu2 = f"H{X+38}C420 {Y-4} 480 {Y+5} 560 {Y}" if not kir else f"H{X+30}C350 {Y-84} 386 {Y-76} 430 {Y-34}C480 {Y-4} 520 {Y-2} 560 {Y}"
    ust = yu + (f"C240 {Y} 258 {Y+2} 262 {Y+18}" if not kir else "") + (f"L{X+38} {Y+18}" if not kir else "") + yu2
    ust = yu + yu2
    s = dik(0, 0, PW, PH, "#e8f3f8", c="none", k=0) + yol(ust + f"V640H0z", "#f3b9a0" if kir else "#f7cdb0", "none", 0)
    # katmanlar: üst deri / alt deri / yağ dokusu
    s += yol(ust.replace("M0", "M-10") + f"V{Y+62}C470 {Y+76} 420 {Y+48} {X+60} {Y+(40 if kir else 62)}H{X-60}C150 {Y+(30 if kir else 70)} 80 {Y+58} 0 {Y+66}z", "#ee9a80" if kir else "#f0b48f", "#c98663", 2.5)
    if kir: s += '<clipPath id="kab"><path d="' + ust + 'V640H0z"/></clipPath><g clip-path="url(#kab)">' + el(X, 250, 215, 190, "#e2402f", "none", 0, .2) + el(X, 220, 165, 150, "#e2402f", "none", 0, .25) + '</g>' 
    s += yol("M0 560C90 540 180 572 280 556S470 540 560 562V640H0z", "#fbe08a", "#d9b04a", 2.5) + "".join(yol(f"M{x} 640C{x-8} 606 {x+24} 588 {x+44} 600C{x+66} 596 {x+80} 620 {x+70} 640", c="#d9b04a", k=2) for x in range(0, 560, 78))
    # kıl kanalı
    gn = {1: 26, 2: 30, 3: 62}[ev]; ag = {1: 26, 2: 28, 3: 24}[ev]; top = Y - (84 if kir else 0); al = "#f6dfcf"
    kan = f"M{X-ag} {top}C{X-ag} {top+40} {X-gn} {top+60} {X-gn} {top+130}C{X-gn} {330} {X-24} 380 {X-24} 470C{X-40} 500 {X-30} 532 {X} 532C{X+30} 532 {X+40} 500 {X+24} 470C{X+24} 380 {X+gn} 330 {X+gn} {top+130}C{X+gn} {top+60} {X+ag} {top+40} {X+ag} {top}z"
    # yağ bezi (kanalın solunda, loplu)
    b = {1: .62, 2: 1.12, 3: 1.12}[ev]; bx, by = X - 26, 320
    bez = yol("M10-14C-10-20-20-30-34-44C-60-72-104-58-104-26C-140-22-146 24-116 40C-116 76-70 90-48 66C-20 74-4 50-6 26C0 14 6 12 10 12z", "#f7cf3f", "#a87a12", 3.5) + "".join(el(x, y, r, renk="#fbe68e", c="#c99a24", k=2) for x, y, r in ((-88, 0, 20), (-62, 38, 19), (-56, -26, 18), (-98, 34, 13), (-30, 14, 14)))
    s += yol(kan, al, "#a8644a", 4) + g(bez, bx, by, b)
    kl = [k for k in (1,)]
    ic = ""
    if ev == 1: ic = yol(f"M{X-20} 318C{X-20} 270 {X-22} 220 {X-22} {Y+4}", c="#f2c21a", k=7, op=.95)
    if ev == 2: ic = yol(f"M{X-26} {Y+40}H{X+26}C{X+28} 250 {X+26} 330 {X+20} 400H{X-20}C{X-26} 330 {X-28} 250 {X-26} {Y+40}z", "#f7cf3f", "none", 0, .95)
    if ev == 3: ic = yol(f"M{X-34} {top+50}C{X-62} {top+90} {X-60} 270 {X-46} 320C{X-34} 360 {X-22} 390 {X-20} 430H{X+20}C{X+22} 390 {X+34} 360 {X+46} 320C{X+60} 270 {X+62} {top+90} {X+34} {top+50}z", "#f8dc72", "none", 0, .95)
    s += ic
    s += yol(f"M{X} 512C{X+3} 400 {X-3} 300 {X+2} {top+34 if ev > 1 else Y}" + (f"C{X+6} 110 {X+16} 60 {X+44} 14" if ev == 1 else f"" ), c="#4a3222", k=9)
    if ev > 1: s += yol(f"M{X+4} {top-14}C{X+10} {top-50} {X+20} {top-(90 if ev == 2 else 44)} {X+36} {top-(130 if ev == 2 else 58)}", c="#4a3222", k=9)
    s += yol(f"M{X-14} 516C{X-14} 488 {X+14} 488 {X+14} 516z", "#4a3222", "none", 0) + yol(f"M{X-12} 530Q{X} 508 {X+12} 530z", "#e2606a", K, 2)
    if ev == 1: s += yol(f"M60 {Y-3}C150 {Y+1} 200 {Y-2} 268 {Y-4}M334 {Y-4}C400 {Y-4} 460 {Y+1} 520 {Y-3}", c="#f2c21a", k=8)
    else:
        s += yol(ust, c="#9c5a3c", k=5)
        s += yol(f"M{X-ag-4} {top-8}Q{X} {top-24} {X+ag+4} {top-8}L{X+ag+2} {top+34}Q{X} {top+54} {X-ag-2} {top+34}z", "#5d4630", K, 3)
        q = random.Random(ev); s += "".join(g(cokgen([(-7, -2), (0, -5), (8, 0), (1, 5)], "#c9ab80", "#3a2a1a", 1.2), X + q.randint(-19, 19), top + q.randint(-4, 32), 1, q.randint(0, 180)) for _ in range(11))
        if ev == 2: s += yol(f"M70 {Y-1}C150 {Y+2} 200 {Y} 256 {Y-3}M344 {Y-3}C410 {Y-3} 460 {Y+2} 500 {Y-1}", c="#f2c21a", k=6)
    if kir:
        q = random.Random(12)
        for x, y in ((-32, 170), (28, 158), (-22, 216), (34, 208), (-40, 262), (24, 262), (-26, 308), (28, 312), (16, 352), (-16, 356)): s += g(dik(-13, -5, 26, 10, "#5b9a4b", 5, "#27502a", 2), X + x, y, 1, q.randint(0, 180))
        s += "".join(yol(d, c="#c0261c", k=4, op=.75) for d in ("M96 330C120 300 116 270 150 250S180 210 206 200", "M500 330C480 300 486 270 450 250S420 210 396 200", "M120 270Q104 256 84 260M474 268Q490 256 512 262"))
    return s if ev != 1 else s + yol(f"M0 {Y}C90 {Y-6} 150 {Y+4} 210 {Y}H{X-26}M{X+26} {Y}H338C420 {Y-4} 480 {Y+5} 560 {Y}", c="#9c5a3c", k=4)
R["P18"] = paneller([deri(1), deri(2), deri(3)], 560, 640)
bas(__file__, R)
