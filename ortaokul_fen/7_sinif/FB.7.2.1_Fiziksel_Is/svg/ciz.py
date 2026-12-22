from ortak_fb72 import *; from svciz import _id
R = {}
# P23 malzemeler: beyaz masa
W, H = 1700, 880
R["P23"] = yerlesik([koy(kamyon(1.25), 330, 380), koy(dina(330, 0), 1010, 150, -90, 1.15), koy(serit(100, 330), 860, 420), koy(krono(100, dijital=True), 1490, 330, 8),
    *[koy(agirlik(1.25), 170 + i * 125, 660 + (18 if i % 2 else 0)) for i in range(5)], koy(bant(92, "#4f9a6b"), 1130, 690, -8)], W, H, ust(W, H))
# P24 üç düzenek
def duz(n):
    w, H, y, T, G = 620, 620, 478, 122, 136; s = masa(w, H, y, "#c99a6b", "#e9f1ee") + dik(0, 548, w, 72, "#000", c="none", k=0, op=.12)
    bas, bit = 50, 276
    for x, c in ((bas, "#2f78b7"), (bit, "#c0392b")): s += dik(x - 7, y - 2, 14, 74, c, 0, k=2)
    s += golge(bit - G / 2, y + 2, G * .55) + "".join(g(tahta(G, T, "#d3a070"), bit - G / 2, y - T * (i + .5)) for i in range(n))
    u = [.05, .3, .55][n - 1]; h = 190; L = h - 40 + 40 + (h - 130) * u + 23; oy = y - 58; rx = bit + 14 + L; mx = 566
    s += dik(bit, oy - 5, 14, 10, "#4a5560", 2, k=2) + el(bit + 20, oy, 10, renk="none", c="#4a5560", k=5) + dinamometre(rx + 8, oy, h, u, 60, don=90) + cizgi(rx + 4, oy, mx, oy, "#8a6b3d", 4)
    return s + dik(mx - 34, y - 14, 80, 14, "#4a5560", 4) + dik(mx - 8, y - 60, 16, 48, "#6b7782", 3) + dik(mx + 8, oy - 24, 40, 48, "#3f7fbf", 6) + el(mx, oy, 30, renk="#8b98a4", k=4) + el(mx, oy, 20, renk="#e9dcc0", k=3) + el(mx, oy, 6, renk=K)
R["P24"] = paneller([duz(1), duz(2), duz(3)], 620, 620)
# P34 koridor
W, H = 1800, 860; s = duvar(W, H, "#dfe8d8") + dik(0, 0, W, 190, "#e9efe4", c="none", k=0)
for i in range(9): x = 30 + i * 200; s += dik(x, 26, 170, 150, ["#7fb0c9", "#8fbcd2"][i % 2], 4) + cizgi(x + 85, 26, x + 85, 176, K, 2) + "".join(cizgi(x + a, 46 + j * 12, x + a + 40, 46 + j * 12, "#4a6b7d", 3) for a in (22, 107) for j in range(3)) + el(x + 73, 118, 5, renk="#f1c40f", k=2) + el(x + 97, 118, 5, renk="#f1c40f", k=2)
s += dik(0, 190, W, 26, "#8a9a86") + dik(0, 216, W, H - 216, "#d9cdb8", c="none", k=0)
for i in (0, 1, 2, 3): s += cizgi(0, 226 + i * 208, W, 226 + i * 208, "#fff", 6)
s += "".join(cizgi(x, 216, x, H, "#cbbda4", 2) for x in range(100, W, 150)) + dik(330, 216, 18, H - 216, "#d9483b", 0, k=2)
def bayrak(x, y): return golge(x, y + 2, 40) + dik(x - 34, y - 12, 68, 12, "#4a5560", 4) + dik(x - 4, y - 150, 8, 140, "#8b98a4", 3) + cokgen([(x + 4, y - 148), (x + 88, y - 116), (x + 4, y - 84)], "#f39c12", k=4)
for i in range(3):
    y = 226 + (i + 1) * 208 - 34; h = 200; L = h - 40 + 40 + 13; fx = 339 + (i + 1) * 440
    s += golge(212, y + 2, 118) + g(araba(228), 206, y) + cengel(320, y - 34) + dinamometre(334 + L + 14, y - 34, h, 0, 46, don=90) + bayrak(fx, y)
R["P34"] = (W, H, s)
# P42: ahşap masa
W, H = 1700, 900
R["P42"] = yerlesik([koy(tahta(1500, 190, "#efd3a6"), 850, 150), koy(cetvel_c(1240, 58, 100, "#f6dc8c"), 730, 335), koy(takoz_ust(250, 150, "#b9804c"), 270, 640, 0), koy(dina(360, 0, "#3f8fc4"), 720, 640, -90, 1.1), koy(bant(88, "#7d5ba6"), 1500, 420, 12),
    *[koy(torba(1.45, "#e0cfae"), x, y) for x, y in ((1050, 740), (1260, 700), (1470, 740))], ], W, H, ust(W, H, "ahsap"))
# P47: yeşil kesim altlığı, dikey levhalar
def levha(ic): return dik(-112, -262, 224, 524, "#c99a6b", 5, k=4) + ic
W, H = 1700, 860
R["P47"] = yerlesik([koy(levha(zimpara(206, 506, 700)), 190, 330 + 60), koy(levha(hali(200, 480, "#b5524a")), 460, 390), koy(levha(cam(206, 506)), 730, 390), koy(takoz_ust(230, 140, "#e0b27a"), 1050, 200, -6), koy(dina(380, 0, "#f1c40f"), 1230, 420, -90, 1.15),
    koy(serit(96, 330, "#e0a51f"), 1050, 670), koy(bant(86, "#f4f1e6"), 1500, 190, 6)], W, H, ust(W, H, "mat"))
bas(__file__, R)
