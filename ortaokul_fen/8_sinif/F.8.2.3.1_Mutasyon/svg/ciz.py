import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nesne_e import *
R = {}
def P10():
    W, H = 1700, 780; s = tezgah(W, H, 330, "#58656f", "#dbe5ea", 44)
    for i in range(5): s += dik(60 + i * 330, 40, 260, 250, "#e8eff3", 4, "#b5c3cc", 2)
    # UV lambası
    d, u = grad("#a56cf0", "#a56cf0"); i = "uvg"
    s += f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8e44ec" stop-opacity=".62"/><stop offset="1" stop-color="#8e44ec" stop-opacity=".16"/></linearGradient>'
    s += cizgi(520, 0, 520, 90, K, 6) + cizgi(1180, 0, 1180, 90, K, 6)
    s += cokgen([(330, 158), (1370, 158), (1690, 700), (10, 700)], f"url(#{i})", "none", 0)
    s += yol("M270 140L320 84H1380L1430 140z", "#aab4bc", k=4) + dik(300, 138, 1100, 30, "#c79bff", 15, "#6a2fb8", 4) + dik(330, 146, 1040, 8, "#fff", 4, "none", 0, .75) + dik(276, 134, 34, 38, "#4a5560", 4) + dik(1390, 134, 34, 38, "#4a5560", 4)
    s += dijital(425, 450, 170, 116) + gozluk(1060, 420, .95)
    for k in range(4):
        x = W * (k + .5) / 4; s += petri3(x, 580, 172, 70, 32, ic=koloniler(172, 70, 14, k + 3))
        if k == 0:  # folyoya sarılı
            d, u = grad("#ffffff", "#87939d", "x", "#c4ced5"); q = f"M{x-184} 566C{x-190} 520 {x-120} 498 {x-60} 500L{x-10} 492L{x+50} 501C{x+130} 500 {x+194} 530 {x+184} 572L{x+188} 606C{x+184} 660 {x+90} 688 {x+20} 686L{x-40} 690C{x-120} 684 {x-196} 650 {x-186} 606z"
            s += d + yol(q, u, k=4) + yol(f"M{x-184} 580C{x-130} 640 {x-60} 652 {x} 652S{x+150} 632 {x+186} 582", c="#7b8791", k=3)
            s += yol(f"M{x-150} 545l60 22 34-30 52 38 40-44 66 30 50-18M{x-90} 567l-16 40 70 14 32-46 70 30 36-44M{x-36} 621l-10 60M{x+66} 605l20 62M{x-140} 610l-14 34M{x+136} 575l10 60", c="#8d99a3", k=2.5)
            s += cokgen([(x - 120, 535), (x - 90, 567), (x - 56, 537)], "#fff", "none", 0, .75) + cokgen([(x + 34, 545), (x + 66, 605), (x + 102, 561)], "#fff", "none", 0, .6) + cokgen([(x - 36, 621), (x - 4, 575), (x + 20, 640)], "#fff", "none", 0, .5) + yol(f"M{x-150} 640q80 36 150 36", c="#fff", k=5, op=.8)
    return W, H, s
R["P10"] = P10()
def saksicik(x, y, w=104): return cokgen([(x - w / 2, y - 74), (x - w * .36, y), (x + w * .36, y), (x + w / 2, y - 74)], "#4a5560") + cokgen([(x - w / 2, y - 74), (x - w * .38, y - 96), (x + w * .38, y - 96), (x + w / 2, y - 74)], "#4b3627") + dik(x - w / 2 - 3, y - 78, w + 6, 12, "#5d6974", 2)
def filiz(x, y, tur=0, t=1):
    """0 normal; 1 beyaz-sarı çizgili; 2 kıvrık; 3 çok küçük."""
    Y = "#58a84e"; D = "#2f6a35"; h = {0: 86, 1: 82, 2: 74, 3: 52}[tur]
    s = yol(f"M{x} {y}V{y-h}", c=D, k=9) + yol(f"M{x} {y}V{y-h}", c="#8cc56f", k=5); b = 64
    if tur in (0, 1):
        ek = "" if tur == 0 else yol(f"M-6-6C-16-22-16-38-10-52L-20-46C-28-30-22-14-6-6zM8-8C16-24 14-42 6-56L18-46C26-30 20-14 8-8z", "#fdf6c8", "none", 0) + yol("M-2-10L-2-54L4-54L3-10z", "#fff", "none", 0)
        return s + "".join(kalpyaprak(x + v * 5, y - h + 4, b, v * 58, Y, D, ek) for v in (-1, 1)) + yaprak(x, y - h + 4, 26, 6, "#8cc56f")
    if tur == 2:
        k = lambda: yol("M0 0C22-6 34-22 30-40C28-54 10-60 4-48C0-40 12-34 17-42C14-30-2-28-8-40C-12-54 2-70 20-68C-6-78-26-58-22-36C-20-20-10-8 0 0z", "#7fb04a", D, 2.5) + yol("M0 0C-10-14-14-30-8-46M6-6C18-16 24-28 22-40", c=D, k=1.8)
        return s + g(k(), x + 3, y - h + 4, 1.05, 48) + ayna(g(k(), x + 3, y - h + 4, .95, 60), x)
    return s + kalpyaprak(x + 3, y - h + 3, 27, 62, "#d9d469", "#7a8436") + kalpyaprak(x - 3, y - h + 3, 24, -52, "#d9d469", "#7a8436")
def P27():
    def panel(an):
        s = tezgah(840, 640, 230, "#d8c3a0", "#dff0e4", 36)
        for i in range(6): s += dik(20 + i * 140, -10, 124, 190, "#eef8fb", 2, "#a9bfae", 3)
        s += cokgen([(84, 330), (756, 330), (826, 560), (14, 560)], "#7b8791", k=4)
        for r, y in enumerate((398, 566)):
            for c in range(6):
                x = 118 + c * 121 if r == 0 else 96 + c * 129.6
                s += saksicik(x, y, 108 if r else 100) + filiz(x, y - 84, an.get((r, c), 0))
        return s + yol("M14 560H826L816 600H24z", "#5d6974", k=4) + cizgi(30, 570, 810, 570, "#fff", 3, op=.3)
    return paneller([panel({}), panel({(0, 1): 1, (0, 4): 3, (1, 0): 2, (1, 3): 1, (1, 5): 2})], 840, 640)
R["P27"] = P27()
def P29():
    W, H = 1700, 960; s = duvar(W, H, "#b9c4a8") + "".join(dik(0, i * 96, W, 84, "#c9b48c", 0, "#a08a62", 2) for i in range(11))
    s += dik(62, 44, 1590, 890, "#000", 26, "none", 0, .18) + dik(50, 30, 1600, 890, "#3c4650", 26, k=5) + dik(66, 46, 1568, 858, "#56626d", 16, k=2)
    r = random.Random(11); beyaz = {(0, 3), (2, 1), (3, 4)}; cw, ch = 306, 206
    B = ""
    for a in range(4):
        for b in range(5):
            x, y = 85 + b * cw + cw / 2, 63 + a * ch + ch / 2; s += dik(x - cw / 2 + 9, y - ch / 2 + 8, cw - 18, ch - 16, "#3d2a1d", 18, "#27313a", 4) + dik(x - cw / 2 + 22, y - ch / 2 + 20, cw - 44, ch - 40, "#553c2b", 12, "none", 0)
            s += "".join(el(x + r.uniform(-120, 120), y + r.uniform(-74, 74), r.uniform(2, 5), r.uniform(2, 4), r.choice(["#6d5140", "#38261a", "#80644f"]), "none", 0) for _ in range(34))
            w = (a, b) in beyaz; renk, dm = ("#fbfaf1", "#a9a68f") if w else (r.choice(["#5fb04e", "#69b856", "#57a748"]), "#2f6a35"); q = .84 if w else 1; t0 = r.uniform(0, 360)
            for j, (aa, L) in enumerate(((0, 104), (172, 98), (75, 80), (262, 72), (120, 50))):
                aa = t0 * .25 + aa - 30 + r.uniform(-10, 10); L *= q
                if abs(math.sin(math.radians(aa))) < .5: L *= 1.1
                else: L *= .82
                B += g(yol(f"M0-7C{L*.35}-19 {L*.75}-17 {L} 7C{L*.7} 10 {L*.3} 13 0 7z", renk, dm, 2.5) + yol(f"M4 0Q{L*.5}-7 {L*.92} 4", c=dm, k=1.8), x, y, 1.22, round(aa, 1))
            B += el(x, y, 9, renk=renk, c=dm, k=2.5)
    return W, H, s + B
R["P29"] = P29()
if __name__ == "__main__": bas(__file__, R)
