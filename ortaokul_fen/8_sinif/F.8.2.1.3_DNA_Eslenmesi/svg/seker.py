"""Şekerleme malzemeleri (üstten)."""
from ortak import *
from svciz import _id
def meyan(x1, y1, x2, y2, renk="#d3302f", koyu="#8f1518", acik="#f0706a", k=34):
    """Burgulu düz meyankökü çubuğu."""
    L = math.hypot(x2 - x1, y2 - y1); a = math.degrees(math.atan2(y2 - y1, x2 - x1)); c = _id(); n = int(L / 21)
    s = dik(4, -k / 2 + 9, L, k, "#000", k / 2, "none", 0, .15) + f'<clipPath id="{c}"><rect x="0" y="{-k/2}" width="{L:.0f}" height="{k}" rx="{k*.42}"/></clipPath><g clip-path="url(#{c})">' + dik(0, -k / 2, round(L), k, renk, c="none", k=0)
    s += "".join(yol(f"M{i*21-14} {k/2}Q{i*21-6} 0 {i*21+12} {-k/2}", c=koyu, k=3.5) + yol(f"M{i*21-4} {k*.24}Q{i*21} 0 {i*21+10} {-k*.26}", c=acik, k=4, op=.8) for i in range(n + 2))
    return g(s + '</g>' + dik(0, -k / 2, round(L), k, "none", k * .42, K, 3.5), x1, y1, 1, round(a, 1))
def kurdan(x1, y1, x2, y2, k=8):
    a = math.atan2(y2 - y1, x2 - x1); n = (-math.sin(a) * k / 2, math.cos(a) * k / 2); u = (math.cos(a) * 20, math.sin(a) * 20)
    p = [(x1, y1), (x1 + u[0] + n[0], y1 + u[1] + n[1]), (x2 - u[0] + n[0], y2 - u[1] + n[1]), (x2, y2), (x2 - u[0] - n[0], y2 - u[1] - n[1]), (x1 + u[0] - n[0], y1 + u[1] - n[1])]
    return cokgen([(round(a, 1), round(b, 1)) for a, b in p], "#e8c48e", "#8a6238", 2.2)
def marsmelov(x, y, r=24, don=0, renk="#ffffff"):
    return g(el(3, 6, r, renk="#000", c="none", k=0, op=.13) + dik(-r, -r * .82, 2 * r, r * 1.64, renk, r * .6, K, 3) + el(-r * .15, -r * .25, r * .6, r * .32, "#f3e6ea", "none", 0, .9), x, y, 1, don)
def jelibon(x, y, r, renk):
    """Şekerli yuvarlak jelibon."""
    d, u = grad("#ffffff", renk, "r", renk); return el(x + 3, y + 7, r, renk="#000", c="none", k=0, op=.14) + d + el(x, y, r, renk=renk) + el(x, y, r, renk=u, c="none", k=0, op=.5) + el(x, y, r, renk="none") + "".join(el(round(x + a, 1), round(y + b, 1), 2, renk="#fff", c="none", k=0, op=.8) for a, b in serp(9, r * .8, r * .4, int(x + y)))
def ayicik(x, y, b=1, renk="#e04848", don=0):
    k = "#3b2b2b"; s = "".join(el(a, c, rx, ry, renk, k, 3) for a, c, rx, ry in [(-15, -40, 8, 8), (15, -40, 8, 8), (-21, 2, 9, 13), (21, 2, 9, 13), (-13, 31, 11, 13), (13, 31, 11, 13)]) + el(0, 8, 20, 25, renk, k, 3) + el(0, -24, 20, 19, renk, k, 3)
    s += el(0, 10, 11, 14, "#fff", "none", 0, .22) + el(0, -18, 8, 6, "#fff", "none", 0, .3) + el(-7, -27, 2.4, renk=k, c="none", k=0) + el(7, -27, 2.4, renk=k, c="none", k=0) + el(0, -20, 3, 2.2, k, "none", 0) + el(-10, -35, 5, 3, "#fff", "none", 0, .8)
    return g(s, round(x, 1), round(y, 1), b, don)
def kase_ayi(x, y, r, renk, zem="#ffffff", n=11, tohum=1, b=.72):
    q = random.Random(tohum); return kase_ust(x, y, r, zem, "".join(ayicik(x + a, y + c + 2, b, renk, q.randint(-60, 60)) for a, c in sorted(serp(n, r * .6, r * .34, tohum), key=lambda t: t[1])))
def kurdan_kutu(x, y, w=230, h=150, renk="#4f8f6f", don=0, tohum=1):
    """Kapağı açık, içi kürdan dolu kutu + yanına dökülmüş birkaç kürdan."""
    q = random.Random(tohum); s = dik(8, 12, w, h, "#000", 6, "none", 0, .16) + dik(0, 0, w, h, renk, 7, k=4) + dik(12, 12, w - 24, h - 24, "#6d4c2c", 3, k=2.5)
    s += "".join(kurdan(16 + q.uniform(0, 5), 21 + i * (h - 42) / 13, w - 17 - q.uniform(0, 5), 21 + i * (h - 42) / 13 + q.uniform(-3, 3), 9) for i in range(14)) + yol(f"M{w} 0L{w+46} 14V{h-14}L{w} {h}z", renk, K, 4) + yol(f"M{w} 0L{w+46} 14V{h-14}L{w} {h}z", "#fff", "none", 0, .22)
    return g(s, x, y, 1, don)
