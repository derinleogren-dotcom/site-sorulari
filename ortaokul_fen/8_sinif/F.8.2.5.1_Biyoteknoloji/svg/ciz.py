import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nesne_e import *
R = {}
def P29():
    w, h = 580, 720; L = []
    for k in range(3):
        s = tezgah(w, h, 330, "#c99a6b", ["#e3eef4", "#f4ecdc", "#f6e2da"][k], 44, damar=True); cx = 290
        su = ["#b9e2f6", "#9fd4ef", "#a8d3ea"][k]
        s += golge(cx, 650, 210) + el(cx, 430, 236, 58, "#e4f0f7", k=3) + el(cx, 440, 218, 48, su, "#fff", 3)
        if k == 0: s += buz(130, 424, 58, 12) + buz(440, 416, 56, -14) + buz(376, 396, 44, 30)
        s += f'<path d="M{cx-234} 432C{cx-226} 560 {cx-166} 650 {cx-92} 650H{cx+92}C{cx+166} 650 {cx+226} 560 {cx+234} 432A236 58 0 0 1 {cx-234} 432z" fill="#d3e8f3"/>'
        # şişe: su seviyesinin altı kapta, önce tümü
        sv = 470; yb = 380
        s += yol(f"M{cx-24} 190V232C{cx-24} 262 {cx-74} 268 {cx-74} 312V590Q{cx-74} 608 {cx-56} 608H{cx+56}Q{cx+74} 608 {cx+74} 590V312C{cx+74} 268 {cx+24} 262 {cx+24} 232V190z", "#eef7fb", k=4, op=.95)
        s += yol(f"M{cx-70} {yb}V588Q{cx-70} 604 {cx-54} 604H{cx+54}Q{cx+70} 604 {cx+70} 588V{yb}z", "#d9b27a", "none", 0, .92) + el(cx, yb, 70, 11, "#e6c592", "#fff", 2)
        if k == 1:
            r = random.Random(3); s += yol(f"M{cx-70} {yb+8}V{yb-44}Q{cx} {yb-60} {cx+70} {yb-44}V{yb+8}Q{cx} {yb+22} {cx-70} {yb+8}z", "#fbf3df", "#cbb07e", 2.5) + "".join(el(cx + r.uniform(-58, 58), yb + r.uniform(-46, 6), r.uniform(5, 11), renk="#fffdf6", c="#d8c193", k=1.8) for _ in range(34)) + kabarcik(cx - 55, yb + 30, cx + 55, 580, 16, 2, (3, 6))
        s += cizgi(cx - 56, 320, cx - 56, 580, "#fff", 8, op=.55) + cokgen([(cx - 24, 218), (cx + 24, 218), (cx + 24, 228), (cx - 24, 228)], "#dfe9ef", k=2.5)
        # kap suyu ve ön yüz (cam)
        s += f'<path d="M{cx-218} 442C{cx-204} 560 {cx-150} 636 {cx-90} 640H{cx+90}C{cx+150} 636 {cx+204} 560 {cx+218} 442A218 48 0 0 1 {cx-218} 442z" fill="{su}" opacity=".5"/>'
        s += yol(f"M{cx-236} 430C{cx-226} 560 {cx-166} 652 {cx-92} 652H{cx+92}C{cx+166} 652 {cx+226} 560 {cx+236} 430", k=4.5) + yol(f"M{cx-236} 430A236 58 0 0 0 {cx+236} 430", k=3) + yol(f"M{cx-204} 510Q{cx-186} 580 {cx-150} 616", c="#fff", k=9, op=.8)
        if k == 1: s += yol(f"M{cx-190} 452q20-10 40 0t40 0M{cx+112} 452q20-10 40 0t40 0", c="#fff", k=4, op=.9)
        if k == 2: s += buhar(100, 400, 150, 2, 62, "#9fb0bb") + buhar(480, 400, 150, 2, 62, "#9fb0bb")
        # balon
        if k == 1: s += yol(f"M{cx-26} 210V184C{cx-40} 170 {cx-104} 150 {cx-104} 84C{cx-104} 34 {cx-58} 8 {cx} 8S{cx+104} 34 {cx+104} 84C{cx+104} 150 {cx+40} 170 {cx+26} 184V210z", "#d9443a", k=4) + yol(f"M{cx-72} 100Q{cx-78} 48 {cx-30} 34", c="#fff", k=11, op=.65)
        else: s += yol(f"M{cx-26} 210V182C{cx-28} 164 {cx-16} 150 {cx-6} 138C{cx+6} 120 {cx+26} 106 {cx+50} 116C{cx+84} 130 {cx+82} 176 {cx+70} 206C{cx+62} 220 {cx+50} 206 {cx+48} 188C{cx+44} 168 {cx+30} 170 {cx+26} 184V210z", "#d9443a", k=4) + yol(f"M{cx+4} 148Q{cx+34} 124 {cx+56} 150Q{cx+66} 168 {cx+60} 194M{cx-6} 160q12 8 30 0", c="#000", k=2.5, op=.35) + yol(f"M{cx+18} 124q18-8 32 2", c="#fff", k=6, op=.6)
        s += dik(cx - 32, 202, 64, 14, "#b8352c", 6)
        L.append(s)
    return paneller(L, w, h)
R["P29"] = P29()
def tugla(x, y, n, renk, koyu, acik, b=1):
    """(x,y) sol alt; n çıkıntılı tuğla."""
    u = 62; H = 50; d = 20; w = n * u; s = cokgen([(w, -H), (w + d, -H - d * .7), (w + d, -d * .7), (w, 0)], koyu) + cokgen([(0, -H), (d, -H - d * .7), (w + d, -H - d * .7), (w, -H)], acik)
    for i in range(n): cx = i * u + u / 2 + d / 2; s += yol(f"M{cx-17} {-H-d*.35}v-13a17 6 0 0 1 34 0v13a17 6 0 0 1-34 0z", renk) + el(cx, -H - d * .35 - 13, 17, 6, acik)
    return g(s + dik(0, -H, w, H, renk, 2) + cizgi(8, -H + 8, w - 10, -H + 8, "#fff", 4, op=.45), x, y, b)
MAVI = ("#3f7fd0", "#2a5a9a", "#7fb0ea"); YES = ("#4fa552", "#33723a", "#8ccb84"); SARI = ("#f7cf2e", "#c39a12", "#fde98a")
def P33():
    w, h = 840, 800
    def A(x, y, bos): 
        s = ""
        for i in range(9):
            yy = y - i * 50
            if i == 4: s += tugla(x, yy, 1, *MAVI) + ("" if bos else tugla(x + 62, yy, 2, *SARI)) + tugla(x + 186, yy, 1, *MAVI)
            elif i % 2: s += tugla(x, yy, 2, *MAVI) + tugla(x + 124, yy, 2, *MAVI)
            else: s += tugla(x, yy, 1, *MAVI) + tugla(x + 62, yy, 2, *MAVI) + tugla(x + 186, yy, 1, *MAVI)
        if bos:  # boşluğun arkası
            pass
        return s
    def B(x, y, ek):
        s = ""; k = 0; yy = y
        for i in range(9):
            if i == 4 and ek: s += tugla(x, yy, 1, *YES) + tugla(x + 62, yy, 2, *SARI) + tugla(x + 186, yy, 1, *YES)
            elif i % 2: s += tugla(x, yy, 2, *YES) + tugla(x + 124, yy, 2, *YES)
            else: s += tugla(x, yy, 1, *YES) + tugla(x + 62, yy, 2, *YES) + tugla(x + 186, yy, 1, *YES)
            yy -= 50
        return s
    def P(a2):
        s = tezgah(w, h, 520, "#e6d3b6", "#dcebf0", 50, damar=True) + golge(230, 712, 175) + golge(620, 712, 175) + A(92, 700, True) + B(482, 700, a2)
        if not a2:  # sarı tuğla A kulesinden öne doğru çıkarken
            s += tugla(92 + 62 - 24, 500 + 30, 2, *SARI, b=1.1)
        return s
    return paneller([P(False), P(True)], w, h)
R["P33"] = P33()
def halka(cx, cy, r, n, renkler, k=56, sari=None, don=0):
    """Renkli bloklardan kâğıt halka; sari: (baş, son) blok sırası."""
    s = el(cx + 7, cy + 10, r + k / 2, renk="none", c="#000", k=0) + f'<circle cx="{cx+8}" cy="{cy+11}" r="{r}" fill="none" stroke="#000" stroke-opacity=".16" stroke-width="{k}"/>'
    for i in range(n):
        a, b = [math.radians(don + 360 * j / n) for j in (i, i + 1)]; q = [(R_ * math.cos(t), R_ * math.sin(t)) for R_, t in ((r + k / 2, a), (r + k / 2, b), (r - k / 2, b), (r - k / 2, a))]
        c = "#ffd92e" if sari and i in sari else renkler[i % len(renkler)]
        s += yol(f"M{cx+q[0][0]:.1f} {cy+q[0][1]:.1f}A{r+k/2} {r+k/2} 0 0 1 {cx+q[1][0]:.1f} {cy+q[1][1]:.1f}L{cx+q[2][0]:.1f} {cy+q[2][1]:.1f}A{r-k/2} {r-k/2} 0 0 0 {cx+q[3][0]:.1f} {cy+q[3][1]:.1f}z", c, k=2.5)
    return s
def bantparca(x, y, don): return g(dik(-17, -40, 34, 80, "#ffffff", 1, "#8b98a4", 2, .62), x, y, 1, don)
def P58():
    w, h = 960, 740; BK = ["#6fb7d9", "#2f6fa8", "#a9d8e8"]; IN = ["#e58aa5", "#b6608f", "#f3c1cd", "#9a5fb0"]
    z = dik(0, 0, 1100, h, "#cfae83", c="none", k=0) + "".join(yol(f"M0 {40+i*72}q300 {(-1)**i*14} 560 0t560 4", c="#a8855a", k=2, op=.45) for i in range(11))
    s = z + halka(262, 262, 190, 15, BK) + bantparca(262, 72, 0)
    x0 = 20; bw = 64; y = 580
    s += dik(x0 + 8, y + 10, 14 * bw + 24, 66, "#000", 0, "none", 0, .15)
    for i in range(14):
        c = "#ffd92e" if i in (6, 7, 8) else IN[i % 4]; ox = 0 if i < 6 else (12 if i < 9 else 24); s += dik(x0 + i * bw + ox, y, bw, 66, c, 0, k=2.5)
    for j, i in enumerate((6, 9)): xx = x0 + i * bw + (6 if j == 0 else 18); s += cizgi(xx, y - 34, xx, y + 100, "#c62828", 4, "10 8")
    s += makas(610, 250, 1.1, 18, "#3f8fe0") + bantrulo(815, 260, 84, "#dfeef5", "#cfae83")
    cx, cy, rr = 480, 370, 228; t = z + halka(cx, cy, rr, 18, BK, sari=(12, 13, 14), don=-30)
    for i in (12, 15): a = math.radians(-30 + 20 * i); t += bantparca(cx + rr * math.cos(a), cy + rr * math.sin(a), math.degrees(a) + 90)
    return paneller([s, t], w, h, 0)
R["P58"] = P58()
def P51():
    W, H = 1800, 840; s = tezgah(W, H, 180, "#edf0ee", "#e8d3c3", 50, "#d3dad6")
    for x, y in ((90, 440), (210, 440), (90, 740), (210, 740)): s += sise(x, y, 94, 250, 0, kapak=None) + dik(x - 21, y - 256, 42, 12, "#dfe9ef", 4) + "".join(yol(f"M{x-45} {y-q}q45 9 90 0", c="#8fa3b0", k=2.5) for q in (40, 58, 120, 138))
    for i, (x, y, c, d) in enumerate(((350, 330, "#d9443a", 14), (440, 440, "#3f8fe0", -20), (345, 610, "#f0b92e", -10), (440, 700, "#5fa653", 24))): s += balonsonuk(x, y, c, 1.1, d)
    s += mayapaket(600, 400, 140, 180, -5) + kagittorba(690, 740, 190, 210, "#eef2f4", dolgu="#ffffff") + kasik(850, 700, 1.05, 24)
    s += surahi(960, 480, 180, 250, .66) + yol("M925 180q-10-16 0-32t0-30M975 180q-10-16 0-32t0-30", c="#a8b7c0", k=5, op=.0) + g(huni(0, 0, 170, 180), 1215, 400) + mezura(1130, 640, 1.15)
    return W, H, s + dijital(1580, 520, 230, 160, "#ffd9a8")
R["P51"] = kirpy(P51(), 90, 840)
def pirinc(renkler, c, tohum, n=330):
    r = random.Random(tohum); L = []
    for _ in range(n):
        t, q = r.uniform(0, 6.3), r.uniform(0, 1) ** .5; x = 268 * q * math.cos(t); y = 60 * q * math.sin(t); y -= 96 * (1 - (x / 268) ** 2) * (1 - max(0, y / 60)) ** .5 * r.uniform(.75, 1); L.append((y, x))
    return "".join(g(yol("M-17 0C-14-9 10-10 17-1C12 9-12 9-17 0z", r.choice(renkler), c, 1.6) + cizgi(-8, -3, 6, -4, "#fff", 2, op=.6), round(x), round(y), 1, r.randint(-80, 80)) for y, x in sorted(L))
def P41():
    w, h = 840, 720; L = []
    for k in range(2):
        s = tezgah(w, h, 400, ["#d9b68b", "#d9b68b"][k], "#e6eef0", 50, damar=True); cy = 420; rk = [("#ffffff", "#f7f5ee", "#f0ede2"), ("#f8c93c", "#f3b92a", "#fbd95f")][k]; c = ["#b5b0a0", "#a8740f"][k]
        dolgu = yol("M-268 4C-220-70-120-104 0-104S220-70 268 4Q0 90-268 4z", rk[1], c, 2.5)
        s += kase(420, 650, 600, 240, dolgu="#e6ebee", ry=.2, ic=g(dolgu + pirinc(rk, c, 4), 0, -240), serit="#3f6fb0")
        if k:
            i = "ins"; d, u = grad("#e8f5fb", "#cfe6d8"); s += d + el(150, 150, 128, renk=u, k=5) + el(690, 150, 128, renk="#f3e8d6", k=5)
            n = yol("M150 262C146 226 154 200 152 176", c="#35683a", k=12) + yol("M150 262C146 226 154 200 152 176", c="#5fa653", k=7) + yol("M146 262C110 230 104 190 92 160C122 184 142 220 152 262zM156 262C190 236 200 196 214 170C186 190 164 226 152 262z", "#5fa653", "#35683a", 2.5)
            n += "".join(g(yol("M0 0C-26-16-24-46 0-64C24-46 26-16 0 0z", "#f9d93a", "#b98a12", 2.5) + cizgi(0, -8, 0, -48, "#d9ae1e", 2), 152, 126, 1, j * 60 + 12) for j in range(6)) + el(152, 126, 21, renk="#f0a01e", c="#a8650c", k=2.5) + "".join(el(152 + 16 * math.cos(j * .7), 126 + 16 * math.sin(j * .7), 5, renk="#f7b93a", c="#a8650c", k=1.6) for j in range(9)) + el(152, 126, 10, renk="#c9780f", c="none", k=0)
            f = "M640 196C676 214 690 196 700 224S744 244 760 236"
            n += "".join(yol(p, c="#6a8f5a", k=3.5) for p in ("M736 116q20-8 26-26t26-10", "M744 128q22 0 30-12t28 2", "M738 104q12-14 8-30t14-22"))
            n += g(sil([("M-46 0H46", 62)], "#8dc27a") + el(-12, -2, 24, 11, "#5f9a55", "#41763c", 2) + yol("M20-10q12 8 24-2M-52 14q14 8 26 0M12 16q14 6 26-2", c="#41763c", k=2.5) + "".join(el(a, b, 3, renk="#41763c", c="none", k=0) for a, b in ((-54, -10), (34, 8), (52, 2), (4, -18), (-30, 18))) + yol("M-52-22Q-20-26 30-24", c="#fff", k=5, op=.55), 684, 152, 1, -28)
            s += n
        L.append(s)
    return paneller(L, w, h)
R["P41"] = P41()
if __name__ == "__main__": bas(__file__, R)
