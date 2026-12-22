import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nesne_e import *
R = {}
def P21():
    w, h = 840, 760
    a = dik(0, 0, w, h, "#d9cdb8", c="none", k=0) + dik(120, 20, 600, 690, "#6b452a", 6, k=4) + dik(150, 48, 540, 634, "#2a1d15", 2, k=3) + cokgen([(150, 682), (200, 600), (640, 600), (690, 682)], "#4b3222", k=2) + cokgen([(150, 48), (200, 90), (200, 600), (150, 682)], "#3a281c", k=2) + cokgen([(690, 48), (640, 90), (640, 600), (690, 682)], "#3a281c", k=2)
    a += cokgen([(120, 20), (14, 0), (14, 745), (120, 710)], "#85583a", k=4) + cokgen([(100, 52), (34, 38), (34, 704), (100, 682)], "none", "#5a3a24", 4) + cokgen([(720, 20), (826, 0), (826, 745), (720, 710)], "#85583a", k=4) + cokgen([(740, 52), (806, 38), (806, 704), (740, 682)], "none", "#5a3a24", 4) + el(108, 360, 8, renk="#d9b25a") + el(732, 360, 8, renk="#d9b25a") + dik(120, 706, 600, 24, "#5a3a24", k=3)
    a += saksi2(370, 668, 180, 140) + fasulye(370, 530, 420, 3, 48, "#ece9b0", sap="#f3efcb", damar="#a59f5c", tohum=2, sk=8) + sulamakabi(578, 668, .8, -1).replace("NONE", "")
    b = dik(0, 0, w, h, "#f3ead6", c="none", k=0) + pencere(60, 40, 720, 500, sag=True) + dik(0, 560, w, 200, "#e2c79c", c="none", k=0) + dik(0, 560, w, 10, "#fff", c="none", k=0, op=.5) + cizgi(0, 560, w, 560) + dik(0, 716, w, 50, "#b98d5c", k=3) + isikdemeti([(500, 60), (760, 60), (560, 716), (120, 716)], .33)
    b += saksi2(370, 668, 180, 140) + fasulye(370, 530, 250, 3, 104, "#58ad48", tohum=3, sk=16) + sulamakabi(608, 668, .8, -1)
    return paneller([a, b], w, h)
R["P21"] = P21()
def bezelye(x, y, renk, dm, t):
    r = random.Random(t); s = yol(f"M{x} {y}q{r.randint(-5,5)}-36 0-78", c=dm, k=8) + yol(f"M{x} {y}q0-36 0-78", c=renk, k=4)
    for yy, b in ((-26, 25), (-50, 27)):
        for v in (-1, 1): s += g(el(b * .62, 0, b * .62, b * .4, renk, dm, 2.4) + cizgi(2, 0, b, 0, dm, 1.6), x, y + yy, 1, (-28 if v > 0 else 208) + r.randint(-8, 8))
    s += g(el(0, -13, 9, 14, renk, dm, 2.4), x, y - 74, 1, -22) + g(el(0, -13, 9, 14, renk, dm, 2.4), x, y - 74, 1, 24)
    return s + yol(f"M{x} {y-76}q14-16 8-28q-8-6-8 3", c=dm, k=2)
def P39():
    w, h = 840, 680
    def panel(B):
        s = dik(0, 0, w, h, "#dcefe6", c="none", k=0) + "".join(cokgen([(i * 150 - 20, 0), (i * 150 + 118, 0), (i * 150 + 118, 160), (i * 150 - 20, 160)], "#eef9fb", "#8fae9f", 4) for i in range(7)) + dik(0, 170, w, h, "#cdbb94", c="none", k=0) + cizgi(0, 170, w, 170)
        s += "".join(cizgi(0, 170 + i * 74, w, 170 + i * 74, "#9f8b62", 2, op=.6) for i in range(1, 7))
        s += cokgen([(120, 215), (720, 215), (790, 600), (50, 600)], "#4a3527", k=5) + yol("M50 600H790L780 652H60z", "#4f7f95", k=4) + cokgen([(106, 200), (734, 200), (806, 606), (34, 606)], "none", "#2f3b4a", 14) + cokgen([(106, 200), (734, 200), (806, 606), (34, 606)], "none", "#5a92ab", 9)
        r = random.Random(2)
        s += "".join(el(r.uniform(130, 710), r.uniform(230, 590), r.uniform(2, 5), 2.5, r.choice(["#6d5140", "#2f2018", "#80644f"]), "none", 0) for _ in range(150))
        for i in range(4):
            y = 296 + i * 96; gen = 480 + i * 38
            for j in range(6):
                x = 420 - gen / 2 + gen * j / 5; k = (i, j) in B
                s += g(bezelye(0, 0, *(("#fbf8dc", "#a39d6c") if k else ("#63b551", "#2f6a35")), i * 6 + j), round(x), y, .9 + .06 * i)
        return s
    return paneller([panel(set()), panel({(0, 4), (1, 1), (2, 3), (3, 0), (3, 5)})], w, h)
R["P39"] = P39()
if __name__ == "__main__": bas(__file__, R)
