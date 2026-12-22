import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nesne_e import *
R = {}
def P10():
    W, H = 1700, 860; s = tezgah(W, H, 470, "#c99a6b", "#f1ead9", 50, damar=True)
    s += pencere(70, 50, 560, 360) + isikdemeti([(90, 70), (610, 70), (800, 790), (240, 790)], .3)
    # karton kutu (önü açık)
    x0, x1, y0, y1 = 960, 1580, 150, 780
    s += golge(1270, 786, 340) + cokgen([(x0, y0), (x0 + 70, y0 - 66), (x1 + 70, y0 - 66), (x1, y0)], "#dcb27c", k=4) + cokgen([(x1, y0), (x1 + 70, y0 - 66), (x1 + 70, y1 - 60), (x1, y1)], "#b28450", k=4)
    s += dik(x0, y0, x1 - x0, y1 - y0, "#c69a63", 0, k=4) + dik(x0 + 22, y0 + 22, x1 - x0 - 44, y1 - y0 - 44, "#2c2a2e", 0, k=3) + cokgen([(x0 + 22, y1 - 22), (x0 + 90, y1 - 130), (x1 - 90, y1 - 130), (x1 - 22, y1 - 22)], "#4a433f", "#1f1d20", 2) + cokgen([(x0 + 22, y0 + 22), (x0 + 90, y0 + 70), (x0 + 90, y1 - 130), (x0 + 22, y1 - 22)], "#38343a", "#1f1d20", 2) + cokgen([(x1 - 22, y0 + 22), (x1 - 90, y0 + 70), (x1 - 90, y1 - 130), (x1 - 22, y1 - 22)], "#38343a", "#1f1d20", 2)
    s += saksi2(425, 745, 230, 190) + fasulye(425, 556, 230, 2, 92, tohum=2) 
    s += "".join(el(425 + a, 556 + b, 9, 3.5, "#8fb6cc", "none", 0, .8) for a, b in ((-60, 4), (-26, 14), (44, 10), (70, -2), (20, -8)))
    s += saksi2(1270, 745, 230, 190, kuru=True) + fasulye(1270, 556, 230, 2, 92, tohum=2) + dik(x0 + 22, y0 + 22, x1 - x0 - 44, y1 - y0 - 44, "#15151c", 0, "none", 0, .2)
    s += sulamakabi(715, 745, 1.15, -1) 
    return W, H, s + cetvel(560, 768, 370, 34, 25)
R["P10"] = P10()
def kayin(L, w, renk, dm, kalin):
    """Kayın yaprağı: ucu yukarı, dip (0,0)."""
    a = w / 2; n = 8; sg = []; so = []
    f = lambda t: a * math.sin(math.pi * min(1, t ** .82)) ** .8 if 0 < t < 1 else 0
    N = 34
    for i in range(N + 1): t = i / N; d = f(t) * (1 + .035 * math.cos(t * n * 2 * math.pi)); sg.append((d, -L * t)); so.append((-d, -L * t))
    p = sg + so[::-1]; D = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p) + "z"
    s = yol(D, "#000", "none", 0, .25 if kalin else .1, ek=f'transform="translate({10 if kalin else 5},{13 if kalin else 6})"')
    if kalin: s += yol(D, "#1f4a26", k=3, ek='transform="translate(4,6)"')
    s += yol(f"M0 0Q-3 {L*.09} 6 {L*.17}", c=K, k=11) + yol(f"M0 0Q-3 {L*.09} 6 {L*.17}", c="#9a7a4a" if kalin else "#b7a463", k=6) + yol(D, renk, k=3)
    s += cizgi(0, 0, 0, -L * .97, dm, 4)
    for i in range(1, n):
        t = i / n * .92 - .03; tt = min(.97, t + .13); q = f(tt) * .92; s += yol(f"M0 {-L*t:.0f}Q{q*.5:.0f} {-L*(t+.05):.0f} {q:.0f} {-L*tt:.0f}M0 {-L*t:.0f}Q{-q*.5:.0f} {-L*(t+.05):.0f} {-q:.0f} {-L*tt:.0f}", c=dm, k=2.6)
    if kalin: s += yol(f"M{-a*.62} {-L*.3}Q{-a*.8} {-L*.55} {-a*.42} {-L*.78}", c="#fff", k=9, op=.35) + yol(f"M{a*.3} {-L*.62}Q{a*.4} {-L*.72} {a*.2} {-L*.83}", c="#fff", k=7, op=.25)
    return s
def P30():
    W, H = 1700, 920; s = duvar(W, H, "#b98a5c")
    r = random.Random(5)
    for i in range(6): s += dik(0, i * 154, W, 154, ["#bd8e60", "#b48456"][i % 2], 0, "#94683d", 2) + yol(f"M0 {i*154+50}q400 {r.randint(-24,24)} 800 0t900 8M0 {i*154+104}q500 {r.randint(-20,20)} 900 4t800-6", c="#94683d", k=2, op=.6)
    s += cokgen([(96, 50), (1616, 62), (1604, 890), (84, 876)], "#000", "none", 0, .18) + cokgen([(86, 36), (1606, 48), (1594, 876), (74, 862)], "#fbfbf8", k=3)
    s += g(kayin(290, 176, "#2f6e38", "#1c4524", True), 420, 560, 1, 5) + g(kayin(590, 370, "#a5d67c", "#6aa24e", False), 1190, 700, 1, -4)
    s += g(lup(0, 0, 74), 690, 420, 1, -38)
    return W, H, s + cetvel(170, 780, 1340, 62, 50)
R["P30"] = P30()
if __name__ == "__main__": bas(__file__, R)
