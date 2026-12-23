"""FB.6.4.1 Işığın yansıması, ikinci grup: P19 P34 P53"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
R = {}; _n = [0]
def bulanik(s, b=14): _n[0] += 1; i = f"q{_n[0]}"; return f'<filter id="{i}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{b}"/></filter><g filter="url(#{i})">{s}</g>'
def kirp(ic, d): _n[0] += 1; i = f"q{_n[0]}"; return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">{ic}</g>'
def p19(parlak):
    w, h = 900, 760; s = dik(0, 0, w, h, "#4a5a6e", c="none", k=0) + dik(0, 210, w, h, "#b98757", c="none", k=0) + cizgi(0, 210, w, 210, K, 4) + "".join(yol(f"M0 {y}Q300 {y+12} 900 {y-4}", c="#a57546", k=3) for y in range(260, 760, 62))
    s += bulanik(el(470, 440, 400, 220, "#ffe9a8", "none", 0, .6), 40) + yol("M196 322L742 322L866 672L96 672z", "#000", "none", 0, .22, 'transform="translate(10,14)"')
    kg = "#ffffff" if parlak else "#f6f1e4"; sol = "M200 318Q340 296 470 318L478 664Q290 640 92 664z"; sag = "M470 318Q600 296 738 318L864 664Q680 640 478 664z"
    s += yol(sol, kg, K, 5) + yol(sag, kg, K, 5) + yol("M470 318L478 664", c="#8b98a4", k=5)
    for i in range(9):
        t = i / 8; y = 346 + 286 * t ** 1.12; xl = 214 - 92 * t; xr = 726 + 104 * t; k_ = 7 + 5 * t
        s += yol(f"M{xl:.0f} {y+2:.0f}Q{(xl+456)/2:.0f} {y-14:.0f} {452+4*t:.0f} {y:.0f}", c="#7d8791", k=k_)
        if i not in (3, 4, 5, 6): s += yol(f"M{488+6*t:.0f} {y:.0f}Q{(xr+488)/2:.0f} {y-14:.0f} {xr-(120 if i == 8 else 0):.0f} {y+2:.0f}", c="#7d8791", k=k_)
    s += g(yol("M0 80C-60 40-56-40 0-84C56-40 60 40 0 80z", "#6cb84f", k=5) + yol("M0 96V-64M0 40L-30 14M0 40L30 14M0 6L-28-20M0 6L28-20M0-26L-16-42M0-26L16-42", c="#2f6b2a", k=4), 650, 508, .92, 62)
    if parlak: s += kirp(bulanik(el(490, 494, 215, 128, "#ffffff", "none", 0, 1), 22) + bulanik(el(486, 490, 150, 88, "#ffffff", "none", 0, 1), 8), "M200 318Q340 296 470 318Q600 296 738 318L864 664Q680 640 478 664Q290 640 92 664z") + yol(sol, "none", K, 5) + yol(sag, "none", K, 5)
    s += el(806, 296, 74, 22, "#c0392b", K, 5) + kn("M806 288L836 130L640 40", "#c4ccd3", 12) + el(836, 130, 13, renk="#8b98a4") + g(yol("M-34-20L-78 70H78L34-20Q0-40-34-20z", "#d9443a", k=5) + el(0, 70, 78, 18, "#fff3b0", K, 4), 610, 62, 1, 16)
    return s + yol("M0 760V640Q60 560 170 620Q230 660 236 760z", "#3f7f96", K, 5) + yol("M60 640Q120 660 140 760", c="#2c5f72", k=4)   # okuyanın omzu
R["P19"] = paneller([p19(1), p19(0)], 900, 760)
def cam_(x, y, h): return dik(x - 6, y - h * .14, 12, h * .14, "#6b4a34", 0, k=3) + "".join(yol(f"M{x} {y-h*(.98-i*.24):.0f}L{x-h*(.15+.055*i):.0f} {y-h*(.62-i*.25):.0f}H{x+h*(.15+.055*i):.0f}z", ("#3f7a4a", "#377043", "#2f663c")[i], k=3.5) for i in (2, 1, 0))
def kiyi34():  # kıyı çizgisi y=0
    s = yol("M0 0V-110L120-250L210-170L330-330L470-160L600-280L740-140L820-200L900-120V0z", "#a9c1d2", "#7f9db3", 4) + yol("M330-330L276-258L310-246L336-262L366-240L392-256zM600-280L556-242L590-230L620-240L648-222z", "#fff", "#7f9db3", 2.5)
    s += yol("M0 0V-52Q200-84 420-56T900-60V0z", "#f4f9fc", "#a9c1d2", 4) + cam_(140, -14, 200) + cam_(262, -10, 160) + cam_(760, -14, 214)
    s += dik(420, -118, 190, 106, "#a8683c", 0, k=5) + "".join(cizgi(420, y, 610, y, "#7d4826", 3.5) for y in (-96, -74, -52, -30)) + dik(446, -84, 42, 38, "#ffe08a", 0, k=4) + cizgi(467, -84, 467, -46, K, 3) + dik(538, -86, 42, 74, "#6b3f22", 0, k=4) + dik(560, -196, 26, 50, "#8b5a4a", 0, k=4)
    return s + yol("M396-112L515-196L634-112z", "#ffffff", k=5) + yol("M396-112L515-196L634-112", c="#c0563f", k=6)
def p34(buzlu):
    w, h = 900, 820; y0 = 380; d, u = grad("#8ec4ea", "#dff0fa"); s = d + dik(0, 0, w, h, u, c="none", k=0) + g(kiyi34(), 0, y0)
    if buzlu:
        d, u = grad("#cfe6f3", "#8fc0de"); s += d + dik(0, y0, w, h - y0, u, c="none", k=0) + kirp(f'<g transform="translate(0,{y0}) scale(1,-1)" opacity=".78">{kiyi34()}</g>', f"M0 {y0}H{w}V{h}H0z") + dik(0, y0, w, h - y0, "#a9d4ec", c="none", k=0, op=.2) + "".join(yol(f"M{x} {y}l{a} {b}", c="#fff", k=5, op=.75) for x, y, a, b in ((60, 690, 120, -46), (90, 714, 70, -28), (680, 770, 130, -52), (720, 790, 70, -28)))
    else:
        s += dik(0, y0, w, h - y0, "#f7fbfe", c="none", k=0) + "".join(yol(f"M{x} {y}q{a} -16 {2*a} 0", c="#cfe0ea", k=4) for x, y, a in ((40, 430, 60), (260, 450, 80), (560, 436, 70), (750, 470, 60), (110, 520, 90), (420, 540, 80), (680, 560, 90), (30, 620, 80), (300, 640, 100), (600, 660, 90), (460, 760, 100), (720, 750, 70)))
        q = random.Random(4); s += "".join(el(q.randint(10, 890), q.randint(400, 810), 2.6, renk="#b9d0de", c="none", k=0) for _ in range(150))
    return s + cizgi(0, y0, w, y0, "#7f9db3", 5) + yol(f"M0 {h}V{h-60}Q120 {h-96} 240 {h-40}T470 {h}z", "#ffffff", "#a9c1d2", 5) + g(yol("M0 0Q-8-60-26-100M0 0Q2-70 6-120M0 0Q14-50 34-86", c="#9a7a48", k=6) + "".join(kn(f"M{x} {y}l{a} 26", "#8a5a36", 8, 2.5) for x, y, a in ((-27, -122, 2), (6, -142, 0), (34, -108, -2))), 90, h - 66)
R["P34"] = paneller([p34(0), p34(1)], 900, 820)
def ev(x, b=1): return g(dik(-62, -84, 124, 84, "#ffffff", k=4) + yol("M-78-80L0-138L78-80z", "#d9563f", k=4) + dik(-14, -46, 28, 46, "#8a5a36", k=3.5) + "".join(dik(t - 13, -64, 26, 26, "#7fb8dc", k=3.5) for t in (-40, 40)), x, 0, b)
def yaka(): return yol("M-34 0Q110-246 380-230Q640-226 836 0z", "#7fbf62", "#4f8a3c", 5) + yol("M0 0V-28Q420-52 800-22L836 0z", "#5fa04a", "none", 0) + ev(190) + ev(400, 1.08) + ev(620)
def p53():
    W, H = 1800, 1080; y0 = 400; d, u = grad("#7fc0ec", "#e2f2fb"); s = d + dik(0, 0, W, H, u, c="none", k=0) + bulut(300, 90, 1) + bulut(1420, 80, .9)
    s += g(yaka(), 0, y0) + g(yaka(), 960, y0); d, u = grad("#9ccbe4", "#5b9fc8"); s += d + dik(0, y0, W, H - y0, u, c="none", k=0)
    s += kirp(f'<g transform="translate(0,{y0}) scale(1,-1)" opacity=".85">{yaka()}</g>', f"M0 {y0}H820V{H}H0z")
    q = random.Random(8); y = y0 + 14; t = ""
    while y < H:   # dalgalı yarı: yüzeyi kaplayan küçük dalgalar + kırık parıltılar
        f = (y - y0) / (H - y0); a = 14 + 46 * f; x = 840 - 100 * f + q.uniform(0, a)
        while x < W + a:
            t += yol(f"M{x:.0f} {y:.0f}q{a*.5:.0f} {-a*.34:.0f} {a:.0f} 0", c=q.choice(["#3f86b4", "#3f86b4", "#2f74a4", "#8cc4e2"]), k=2.5 + 4 * f)
            if q.random() < .16 and y < y0 + 330: t += yol(f"M{x+a*.2:.0f} {y+4:.0f}l{a*.5:.0f} -3", c=q.choice(["#ffffff", "#ffffff", "#8ccf78"]), k=3 + 5 * f, op=.95)
            x += a * q.uniform(1.0, 1.7)
        y += 9 + 24 * f
    s += kirp(t, f"M850 {y0}H{W}V{H}H1000z") + cizgi(0, y0, W, y0, "#4f8a3c", 5) + yol(f"M826 {y0-8}H870L1080 {H}H720z", "#8d8a84", K, 6)
    for i in range(12):   # dalgakıran taşları
        f = i / 11; yy = y0 + 4 + (H - y0) * f ** 1.6; o = (yy - y0) / (H - y0); l = 826 - 106 * o; r_ = 870 + 210 * o; r = 9 + 38 * f
        s += "".join(tas_(l + (r_ - l) * k / 4, yy, r, r * .66, i * 5 + k, ("#b9b4aa", "#a39e94", "#cac5bb")[(i + k) % 3]) for k in range(5))
    return W, H, s
R["P53"] = p53()
bas(__file__, R)
