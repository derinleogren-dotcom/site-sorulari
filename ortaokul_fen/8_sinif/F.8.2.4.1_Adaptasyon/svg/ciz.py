import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nesne_e import *
R = {}
def P05():
    W, H = 1700, 900; r = random.Random(21); s = gok(W, 170, 120, yer="#5aa04a") + dik(0, 118, W, H, "#66ad4e", c="none", k=0)
    s += "".join(dik(20 + i * 74, 34, 46, 92, "#e9dcc3", 6, "#a8956f", 2.5) for i in range(23)) + dik(0, 56, W, 11, "#d8c8a8", c="#a8956f", k=2) + dik(0, 94, W, 11, "#d8c8a8", c="#a8956f", k=2)
    def ot(n, y0, y1, op=1):
        L = {}
        for _ in range(n):
            y = y0 + (y1 - y0) * r.random() ** .8; x = r.uniform(0, W); q = 10 + 26 * (y - 110) / 800; c = r.choice(["#4c9440", "#7cc05e", "#3f8638", "#5aa548", "#8ccc6b"])
            L.setdefault(c, []).append(f"M{x:.0f} {y:.0f}q{r.uniform(-3,3):.0f}-{q*.6:.0f} {r.uniform(-9,9):.0f}-{q:.0f}")
        return "".join(yol("".join(p), c=c, k=3.4, op=op) for c, p in L.items())
    s += ot(3600, 118, 915)
    P = []; T = ""
    while len(P) < 66:
        y = 175 + 690 * r.random(); x = r.uniform(50, W - 50)
        if all(math.hypot(x - a, (y - b) * 1.3) > 78 for a, b in P) and not (x < 430 and y > 560) and not (x > 1440 and y > 620): P.append((x, y))
    for i, (x, y) in enumerate(P):
        c, d = [("#5fb14b", "#3f8638"), ("#96602f", "#5f3a18"), ("#e2261c", "#8f150f")][i % 3]; q = 20 + 26 * (y - 110) / 800; a = r.uniform(-.75, .75) + (math.pi if r.random() < .5 else 0)
        dx, dy = q * math.cos(a), q * math.sin(a) * .8; T += cizgi(round(x - dx), round(y - dy), round(x + dx), round(y + dy), d, 9) + cizgi(round(x - dx), round(y - dy), round(x + dx), round(y + dy), c, 5.5)
    s += T + ot(420, 170, 915)
    for k, (x, y) in enumerate(((85, 740), (335, 765), (210, 868))):
        ic = "".join(cizgi(-34 + 17 * j, -30, -50 + 24 * j, -178 + (j * 37) % 26, ["#8f150f", "#5f3a18", "#3f8638"][(j + k) % 3], 9) + cizgi(-34 + 17 * j, -30, -50 + 24 * j, -178 + (j * 37) % 26, ["#e2261c", "#96602f", "#5fb14b"][(j + k) % 3], 5.5) for j in range(5))
        s += kartonbardak(x, y, 104, 132, serit=["#5a9bb8", "#e8b04a", "#9a7cc0"][k], ic=ic)
    return W, H, s + kronometre(1580, 790, 82) + ot(0, 0, 1)
R["P05"] = P05()
def tespih(x, y, don, b=1):
    s = "".join(yol(f"M{-22+i*7.5} {v*13}q{-2+i} {v*8} {-5+i*2} {v*13}", c="#3a4048", k=2.6) for i in range(7) for v in (-1, 1)) + yol("M30-6q10-10 20-8M30 6q10 10 20 8", c="#3a4048", k=2.4)
    return g(el(2, 5, 34, 18, "#000", "none", 0, .16) + s + el(0, 0, 34, 17, "#7d8791", "#2d343c", 3) + "".join(yol(f"M{-22+i*8} {-14+abs(i-3)*1.2}q6 {14-abs(i-3)*1.2} 0 {28-abs(i-3)*2.4}", c="#2d343c", k=2) for i in range(7)) + yol("M-22-7Q0-13 22-7", c="#fff", k=3, op=.45) + el(31, 0, 6, 9, "#5b646e", "#2d343c", 2), x, y, b, don)
def P35():
    W, H = 1700, 860; s = tezgah(W, H, 0, "#d9c1a0", "#fff", 0)
    r = random.Random(8); s += "".join(yol(f"M0 {30+i*78}q500 {r.randint(-22,22)} 900 0t900 6", c="#a8875c", k=2, op=.5) for i in range(11))
    x0, x1, y0, y1, m = 60, 1640, 170, 800, 850
    s += dik(x0 + 12, y0 + 16, x1 - x0, y1 - y0, "#000", 26, "none", 0, .18) + dik(x0, y0, x1 - x0, y1 - y0, "#e6f1f7", 26, k=5) + dik(x0 + 22, y0 + 22, m - x0 - 30, y1 - y0 - 44, "#f7edd2", 12, "#b9a877", 2.5) + dik(m + 8, y0 + 22, x1 - m - 30, y1 - y0 - 44, "#4d3423", 12, "#2f2018", 2.5)
    s += "".join(el(r.uniform(x0 + 34, m - 22), r.uniform(y0 + 34, y1 - 34), r.uniform(1.6, 3.6), 1.8, r.choice(["#d3bd85", "#c4a968", "#fffdf4", "#a98d55"]), "none", 0) for _ in range(420))
    s += "".join(el(r.uniform(m + 24, x1 - 34), r.uniform(y0 + 34, y1 - 34), r.uniform(3, 9), r.uniform(2, 6), r.choice(["#6a4a33", "#33221a", "#7b5a41", "#3f2a1d"]), "none", 0) for _ in range(300))
    for x, y, d, c in ((960, 300, 50, "#8a7a35"), (1500, 330, -70, "#9c6a2e"), (1250, 690, 100, "#7f8a3c"), (1040, 700, -30, "#9c6a2e")): s += yaprak(x, y, 130, d, c) + "".join(el(x + a, y + b, 6, 4, "#d8eefa", "none", 0, .85) for a, b in ((28, -34), (46, -8), (-20, -50)))
    P = []
    while len(P) < 18:
        p = (r.uniform(m + 70, x1 - 80), r.uniform(y0 + 70, y1 - 75))
        if all(math.hypot(p[0] - a, p[1] - b) > 92 for a, b in P): P.append(p)
    s += "".join(tespih(round(a), round(b), r.randint(0, 359), 1.08) for a, b in P)
    s += dik(m - 6, y0 + 4, 12, 236, "#aebfca", 3) + dik(m - 6, y1 - 240, 12, 236, "#aebfca", 3)
    # siyah karton örtü (içi görünsün diye yarı saydam) ve lamba ışığı
    s += dik(m + 26, y0 - 16, x1 - m - 8, y1 - y0 + 32, "#0c0f16", 4, "none", 0, .4) + dik(m + 26, y0 - 16, x1 - m - 8, y1 - y0 + 32, "none", 4, "#111419", 12) + cokgen([(x1 + 18, y1 + 16), (x1 - 66, y1 + 16), (x1 - 40, y1 - 58), (x1 + 18, y1 - 72)], "#2a2f37")
    s += f'<radialGradient id="lb"><stop offset="0" stop-color="#fff3a8" stop-opacity=".9"/><stop offset="1" stop-color="#fff3a8" stop-opacity="0"/></radialGradient>' + el(420, 420, 380, 300, "url(#lb)", "none", 0)
    s += tespih(300, 640, -35, 1.08) + tespih(640, 330, 160, 1.08)
    s += golge(110, 92, 90) + el(110, 70, 84, 46, "#3f6fb0", k=4) + el(110, 62, 70, 36, "#5b8bcb", "none", 0) + cizgi(110, 62, 250, 60, K, 20) + cizgi(110, 62, 250, 60, "#aab4bc", 12) + el(250, 60, 15, renk="#6b7782") + cizgi(250, 60, 350, 110, K, 20) + cizgi(250, 60, 350, 110, "#aab4bc", 12)
    s += g(yol("M-34-40H34L84 44H-84z", "#3f6fb0", k=4) + el(0, 44, 84, 20, "#fff2a6", k=4) + el(0, 46, 34, 9, "#fffdf0", "none", 0), 390, 116, 1, -12)
    return W, H, s
R["P35"] = P35()
def deve():
    k, kk = "#d6a566", "#b98a4d"; ay = lambda L, c: sil([(p, w) for p, w in L], c)
    s = golge(0, 2, 130) + sil([("M-52-120C-44-90-60-60-50-6", 15), ("M78-120C92-90 72-60 84-6", 15), oval(-54, -5, 15, 7), oval(80, -5, 15, 7)], kk)
    s += sil([("M106-160C122-140 118-116 120-100", 6)], k) + yol("M120-104q-9 14 0 26q9-12 0-26z", "#7a5520")
    s += sil(["M-92-150C-92-186-58-198-40-200C-26-262 34-264 48-202C84-198 110-180 108-146C104-108 60-98 4-98S-90-108-92-150z", ("M-72-146C-112-112-140-140-134-222", 34), "M-116-252C-140-266-166-256-190-238C-202-227-192-212-174-213L-124-207C-108-220-104-242-116-252z", ("M-74-118C-86-84-68-60-78-6", 17), ("M66-118C52-86 72-60 58-6", 18), oval(-82, -5, 17, 8), oval(54, -5, 17, 8), "M-120-250q-4-22 10-22q8 10 0 26z"], k)
    return s + yol("M-20-206C-8-246 20-246 34-206", c="#b98a4d", k=3) + yol("M-28-216Q0-272 38-216", "#a87a40", "none", 0, .45) + yol("M-190-222q14 5 26-1", c=K, k=2.5) + el(-150, -240, 4.5, renk=K, c="none", k=0) + yol("M-159-249q9-7 18 0", c=K, k=2.5) + el(-189, -234, 2.5, renk=K, c="none", k=0) + yol("M-116-190q-20 30-6 60", c="#b98a4d", k=3) + yol("M70-124q24-10 26-40M-78-122q-8-20-4-34", c="#b98a4d", k=3)
def tilki():
    k = "#eccb94"; s = golge(0, 2, 96)
    s += sil([("M50-26C110-10 130-50 104-92", 34)], k) + yol("M118-80C124-104 112-118 98-116C84-112 84-96 92-84z", "#3a2c22")
    s += sil(["M-44-150C-72-96-80-30-58-2H62C84-30 70-100 44-150z"], k) + yol("M-20-146C-34-100-26-60-22-34H24C30-64 34-100 20-146z", "#fff6e4", "none", 0) + sil([("M-24-60V-8", 24), ("M24-60V-8", 24)], k) + yol("M-31-4v-9M-18-4v-9M18-4v-9M31-4v-9M0-52V-6", c=K, k=2.2) + yol("M58-60C34-60 34-20 46-4", c="#b98a4d", k=3)
    for v in (-1, 1): e = yol("M-52-206C-104-250-124-310-116-346C-70-336-26-290-10-226z", k) + yol("M-52-218C-88-254-106-300-104-328C-70-314-40-276-28-234z", "#f7d9cf", "#c79a86", 2); s += e if v < 0 else ayna(e, 0)
    s += yol("M0-242C-46-242-72-214-70-186C-52-170-34-160-20-140C-12-128 12-128 20-140C34-160 52-170 70-186C72-214 46-242 0-242z", k) + yol("M-68-184C-50-170-34-160-20-140C-12-129 12-129 20-140C34-160 50-170 68-184C46-196 18-178 0-172C-18-178-46-196-68-184z", "#fffaf0", "none", 0)
    return s + "".join(el(v * 28, -198, 9, 10, "#2a2018", K, 1.5) + el(v * 28 - 3, -202, 3, renk="#fff", c="none", k=0) for v in (-1, 1)) + el(0, -146, 9, 7, "#2a2018", "none", 0) + yol("M0-139v6m0 0q-8 6-14 1m14-1q8 6 14 1", c=K, k=2) + yol("M-34-152l-40 2M-32-146l-36 12M34-152l40 2M32-146l36 12", c=K, k=1.4, op=.7)
def ayi():
    k, kk = "#fdfbf3", "#dfe3de"; s = golge(0, 2, 150)
    s += sil(["M-34-90C-30-60-38-30-44-12H-6C0-40 12-70 14-90z", "M58-90C66-60 58-30 54-12H92C100-40 108-70 108-100z"], kk) + yol("M-44-12h38M54-12h38", c=K, k=3)
    s += sil(["M-96-176C-60-214 20-214 70-204C124-194 146-150 134-108C120-74 40-70-10-72S-100-80-104-120z", "M-92-190C-120-210-150-206-166-184C-190-172-206-162-204-148C-200-134-172-134-150-138C-126-120-96-110-80-120z", "M-92-116C-98-70-104-40-112-2H-62C-52-40-44-70-40-100z", "M88-150C82-90 88-40 76-2H128C132-40 142-90 136-130z", oval(-116, -200, 12, 13)], k)
    s += el(-116, -200, 6, 7, "#d9cfc4", "none", 0) + el(-203, -157, 8, 7, "#23262b", "none", 0) + el(-161, -174, 4.5, renk="#23262b", c="none", k=0) + yol("M-196-145q16 6 30-2", c=K, k=2.5) + yol("M-104-4v-9M-92-4v-9M-78-4v-9M84-4v-9M98-4v-9M112-4v-9", c=K, k=2.5) + yol("M-60-104C-34-84 30-80 82-92M90-150C88-126 88-106 90-88M-84-172Q-74-150-78-128", c="#b9c4c8", k=3.5)
    return s
def kertenkele():
    k = "#cfa05e"; s = yol("M-150 6C-120-60 120-66 154-4C160 30 90 40 0 40S-156 40-150 6z", "#d8b98c", k=3.5) + yol("M-120 0q50-34 110-26M30 18q50 8 90-6M-90 24q30 8 60 2", c="#a8875c", k=3)
    B = sil([("M-34-52Q-76-60-84-22", 15), ("M44-52Q88-64 98-30", 16), ("M-84-22l-16 6M-84-22l-6 14M-84-22l8 14", 5), ("M98-30l16 4M98-30l8 13M98-30l-8 13", 5)], "#b98a4a", 2.5)
    B += "".join(cokgen([(x - 6, y + 4), (x + 2, y - 15), (x + 8, y + 3)], "#f0dcb0", k=2) for x, y in ((-48, -91), (-30, -101), (-8, -107), (16, -107), (38, -101), (58, -90)))
    B += sil(["M-62-64C-60-96-20-110 12-108C52-106 78-84 84-62C100-52 130-40 152-40C130-28 96-28 74-34C40-22-20-22-48-36z", "M-58-92C-78-98-104-92-116-74C-118-60-100-48-78-46C-60-44-50-54-48-66z"], k)
    B += "".join(cokgen(p, "#f0dcb0", k=2.2) for p in ([(-64, -88), (-50, -116), (-52, -84)], [(-74, -92), (-70, -118), (-60, -92)], [(-58, -78), (-36, -98), (-48, -70)]))
    r = random.Random(3)
    B += "".join(cokgen([(x - 5, y + 3), (x, y - 8), (x + 5, y + 3)], "#f0dcb0", "#8a6232", 1.6) for x, y in ((-30, -50), (-12, -44), (8, -40), (30, -42), (50, -46), (-20, -78), (4, -82), (28, -80), (50, -72), (-36, -66), (66, -58), (14, -62))) + "".join(el(x, y, a, b, "#8a5a2c", "none", 0, .55) for x, y, a, b in ((-18, -90, 12, 6), (18, -92, 13, 6), (46, -84, 10, 6), (0, -70, 10, 5), (38, -60, 11, 5), (96, -42, 8, 4)))
    B += el(-92, -76, 6, renk="#23262b", c="#f0dcb0", k=2) + yol("M-114-64q14 6 28 2", c=K, k=2.5) + sil([("M-36-46Q-60-30-62-6", 16), ("M50-42Q70-24 66-2", 17), ("M-62-6l-16 2M-62-6l-10 11M-62-6l4 12", 5), ("M66-2l-14 8M66-2l0 12M66-2l14 8", 5)], k, 2.5)
    return s + g(B, 0, 8, 1.12)
def P47():
    W, H = 1800, 780; s = duvar(W, H, "#e9eef0") + dik(12, 14, W - 16, H - 16, "#000", 6, "none", 0, .16)
    d, u = grad("#fbdc8c", "#fdf0c4"); s += d + dik(8, 8, W - 16, H - 16, u, 4, "#8a6242", 12)
    s += gunes(1690, 74, 34) + yol("M14 146Q240 96 520 140T1040 134T1786 160V766H14z", "#edc06c", "none", 0) + yol("M14 660Q400 560 800 670T1786 610V766H14z", "#dda850", "none", 0)
    def kaktus(x, y, b): return g(sil([("M0 0V-150", 34), ("M0-60H-48V-104", 22), ("M0-84H46V-126", 22)], "#5b9a4b") + cizgi(-6, -8, -6, -146, "#35683a", 2.5) + cizgi(6, -8, 6, -146, "#35683a", 2.5), x, y, b)
    s += kaktus(90, 152, .8) + kaktus(450, 152, .7) + kaktus(1350, 160, .8)
    hay = [deve(), tilki(), ayi(), kertenkele()]
    for i, a in enumerate(hay):
        cx = W * (i + .5) / 4; x = cx - 196; y = 186; w = 392; h = 520; c = _id2()
        s += dik(x + 8, y + 10, w, h, "#000", 4, "none", 0, .2) + dik(x, y, w, h, "#fff", 4, k=3) + f'<clipPath id="{c}"><rect x="{x+18}" y="{y+18}" width="{w-36}" height="{h-36}"/></clipPath><g clip-path="url(#{c})">'
        if i == 2: s += dik(x, y, w, h, "#bfe0f2", c="none", k=0) + cokgen([(x, y + 300), (x + 70, y + 200), (x + 130, y + 262), (x + 220, y + 170), (x + 330, y + 270), (x + 420, y + 210), (x + 420, y + 400), (x, y + 400)], "#e4f3fb", "#8fbcd6", 3) + yol(f"M{x} {y+350}Q{x+200} {y+325} {x+w} {y+356}V{y+h}H{x}z", "#f7fbfd", "#a9c9da", 3) + yol(f"M{x+40} {y+450}q60-12 120 0M{x+230} {y+470}q60-10 130 2", c="#bcd6e4", k=4)
        else:
            q = ["#a9d8f0", "#f8cf9a", "", "#b9dff0"][i]; z = ["#ecc67f", "#e8b96a", "", "#e6c691"][i]
            s += dik(x, y, w, h, q, c="none", k=0) + yol(f"M{x} {y+300+i*8}Q{x+120} {y+230+i*10} {x+230} {y+300}T{x+w} {y+280}V{y+h}H{x}z", z, "#b98d4a", 2.5) + yol(f"M{x+30} {y+474}q60-12 120 0t120 0", c="#c79a55", k=3)
        s += g(a, cx + [32, -8, 32, 0][i], y + [440, 456, 446, 420][i], [.98, 1.08, .93, 1.02][i]) + "</g>" + dik(x + 18, y + 18, w - 36, h - 36, "none", 2, K, 2.5) + el(cx + 3, y + 5, 11, renk="#000", c="none", k=0, op=.2) + el(cx, y, 11, renk=["#d63a2f", "#3f8fe0", "#5fa653", "#8e5bc0"][i])
    return W, H, s
def _id2(): _id2.n += 1; return f"kk{_id2.n}"
_id2.n = 0
R["P47"] = P47()
def pense(x, y, b=1, don=0):
    def y1(q): return yol("M-16 16L-4-96Q0-112 12-104L18 10z", "#a9b4bd") + yol("M6-92l10 0M6-80l10 0M6-68l10 0M6-56l11 0", c=K, k=2) + yol("M18-6C22 26-10 30-22 60C-40 104-40 140-30 190Q-24 202-10 196C-18 150-14 110 2 70C10 50 24 34 18-6z", q)
    return g(ayna(g(y1("#d9443a"), 0, 0, 1, 9), 0) + g(y1("#d9443a"), 0, 0, 1, 9) + el(0, 4, 15, renk="#7b8791") + el(0, 4, 5, renk="#4a5560", c="none", k=0), x, y, b, don)
def cekirdek(x, y, don, b=1): return g(yol("M0-26C14-14 15 12 0 24C-15 12-14-14 0-26z", "#33363c", "#15181c", 2) + yol("M0-20V20M-6-12Q-8 4-5 14M6-12Q8 4 5 14", c="#e9e4d6", k=2), x, y, b, don)
def P49():
    W, H = 1760, 860; s = duvar(W, H, "#d6e2e6") + dik(24, 22, W - 48, H - 44, "#eef1ee", 20, "#8b98a4", 4) + "".join(cizgi(24, 22 + i * 102, W - 24, 22 + i * 102, "#dbe1df", 2) for i in range(1, 8))
    s += dik(64, 74, 740, 440, "#bcd3c4", 16, "#7b9a88", 3)
    s += pense(180, 220, 1.05, 0) + cimbiz(372, 460, 1.5) + kasik(550, 400, 1.55) + mandal(716, 300, 1.75)
    s += kartonbardak(430, 800, 170, 200, serit="#8e5bc0")
    r = random.Random(6)
    # 1 çekirdek yığını
    s += el(1076, 256, 176, 120, "#000", "none", 0, .13) + el(1070, 246, 176, 120, "#fdfdfb") + el(1070, 246, 150, 100, "#f0f2ef", "#c3cdd4", 2)
    L = [(1070 + 124 * q * math.cos(t), 246 + 78 * q * math.sin(t)) for _ in range(58) for t, q in [(r.uniform(0, 6.3), r.uniform(0, 1) ** .55)]]; s += "".join(cekirdek(round(a), round(b), r.randint(0, 359), 1.05) for a, b in sorted(L, key=lambda p: p[1]))
    # 2 kumda solucan
    s += dik(1318, 128, 380, 240, "#000", 14, "none", 0, .13) + dik(1308, 118, 380, 240, "#8fb6cc", 14, k=4) + dik(1328, 138, 340, 200, "#ecd7a0", 8, "#a98d55", 2.5) + "".join(el(r.uniform(1336, 1660), r.uniform(146, 330), 2.6, 2, r.choice(["#c4a968", "#a98d55", "#fff6dd"]), "none", 0) for _ in range(170))
    for x, y, d, c in ((1400, 200, 10, "#e2453c"), (1550, 190, -28, "#f0912c"), (1440, 285, -12, "#58ad48"), (1590, 282, 24, "#e2453c")):
        s += g(yol("M-52 4C-34-34-10 26 14 0S44-24 56 2", c=K, k=26) + yol("M-52 4C-34-34-10 26 14 0S44-24 56 2", c=c, k=20) + yol("M-44-8C-32-20-20-8-10 2M20-8C30-18 40-14 48-6", c="#fff", k=4, op=.6) + yol("M-78 22Q-70-8-46-2Q-36 12-30 26zM30 24Q40 2 62-2Q82 6 82 24z", "#e6cd90", "#b89c60", 2), x, y, 1, d)
    # 3 dar tüp (ahşap tutucuda)
    s += golge(1070, 800, 110) + tup(1070, 790, 62, 340, 0, ic="".join(el(a, b, 9, renk=c, k=2) for a, b, c in ((-12, -14, "#3f8fe0"), (9, -12, "#e2453c"), (-1, -28, "#f5b52e"), (17, -29, "#3f8fe0"), (-18, -32, "#58ad48"), (6, -45, "#e2453c")))) + yol("M968 802V690H1172V802z", "#c99a6b", k=3.5, op=.0) + dik(972, 640, 196, 30, "#d3a070", 5) + dik(972, 790, 196, 22, "#c08a57", 5) + dik(980, 670, 16, 120, "#c08a57") + dik(1144, 670, 16, 120, "#c08a57")
    # 4 su kabı
    d, u = grad("#c9ebfb", "#7fc3ea", "r"); s += el(1506, 640, 188, 150, "#000", "none", 0, .13) + el(1498, 628, 188, 150, "#fdfdfb", k=4) + d + el(1498, 628, 160, 124, u, "#5f9fc4", 3) + yol("M1390 600q30-20 60 0t60 0M1500 690q26-16 52 0t52 0", c="#fff", k=4, op=.8)
    P = []
    while len(P) < 24:
        t, q = r.uniform(0, 6.3), r.uniform(0, 1) ** .5; p = (1498 + 134 * q * math.cos(t), 628 + 98 * q * math.sin(t))
        if all(math.hypot(p[0] - a, p[1] - b) > 24 for a, b in P): P.append(p)
    s += "".join(el(round(a), round(b), 7, renk=r.choice(["#e2453c", "#f5b52e", "#58ad48", "#ffffff"]), k=2) for a, b in P)
    return W, H, s
R["P49"] = P49()
def P51():
    W, H = 1800, 820; s = tezgah(W, H, 210, "#eceff0", "#bcd8cf", 50, "#d5dbde")
    for i in range(3): s += sunger(120 + i * 24, 380 + i * 118 + (i == 2) * 0, 176, 58, 52, tohum=i + 1)
    s += g(folyorulo(0, 0, 300, 44, "#f3e7c6", "#c9b27c", 90), 520, 330)
    s += makas(520, 610, .95, 72, "#3f8fe0")
    # kürdan kutusu
    s += golge(790, 402, 74) + "".join(cizgi(742 + i * 11, 330, 738 + i * 12, 236 + (i * 53) % 22, "#7a5520", 8) + cizgi(742 + i * 11, 330, 738 + i * 12, 236 + (i * 53) % 22, "#e3bd84", 5) for i in range(9)) + yol("M726 276V386Q786 418 846 386V276Q786 306 726 276z", "#5fa653") + yol("M727 312Q786 342 845 312V350Q786 380 727 350z", "#fff", "none", 0, .75)
    s += "".join(cizgi(700 + i * 34, 690 - i * 8, 790 + i * 30, 640 + i * 16, "#7a5520", 8) + cizgi(700 + i * 34, 690 - i * 8, 790 + i * 30, 640 + i * 16, "#e3bd84", 5) for i in range(3))
    s += surahi(1010, 640, 190, 270, .7) + terazi(1300, 420, 270, 84)
    for i, (x, y) in enumerate(((1330, 580), (1560, 640), (1640, 400))): s += tabak(x, y + 20, 122)
    return W, H, s
R["P51"] = kirpy(P51(), 110, 820)
def P65():
    W, H = 1800, 820; s = tezgah(W, H, 250, "#d9e2e6", "#f3e3cf", 50, "#c3ced4")
    s += teneke(140, 560, 150, 190) + teneke(330, 640, 150, 190) + folyorulo(620, 350, 300, 46, acik=100) + makas(600, 640, .95, -68, "#5fa653") + bantrulo(850, 590, 66, "#cfe3ec", "#dfe7ec")
    s += termometre(980, 700, 340, .42) + termometre(1060, 700, 340, .42) + kettle(1190, 440, 270, "#3f8fa8").replace("#f08a6c", "#8fcbd9").replace("#a93a30", "#276a80")
    return W, H, s + surahi(1420, 690, 180, 250, 0) + kronometre(1680, 500, 84)
R["P65"] = kirpy(P65(), 100, 820)
if __name__ == "__main__": bas(__file__, R)
