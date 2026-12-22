import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svciz import *
R = {}
def sperm(x, y, a, tur="iyi", har=True, b=.84):
    s = ""
    if tur == "iyi": s += yol("M-8 0C-16-9-22-9-29 0S-43 9-50 0S-63-7-70 0", c="#4a6077", k=3)
    elif tur == "kisa": s += yol("M-8 0Q-13-4-19 1", c="#4a6077", k=3)
    elif tur == "bukuk": s += yol("M-8 0C-18-2-24 2-27 10C-30 20-20 24-14 17C-10 11-17 6-22 12", c="#4a6077", k=3)
    if har: s += cizgi(-80, -7, -94, -7, "#e07b39", 3) + cizgi(-80, 6, -94, 6, "#e07b39", 3)
    s += el(0, 0, 11, 7.5, "#a9c4de", "#33475c", 2.5) + el(4, 0, 4, 4.5, "#6f93b5", "none", 0)
    return g(s, x, y, b, a)
B = .84   # sperm ölçeği
def yerler(n, Rr, tohum):
    """Gövde boyunca üç nokta ötekilerden uzak kalacak biçimde eşit yayılmış n yer."""
    q = random.Random(tohum); L = []
    while len(L) < n:
        en, sec = -1, None
        for _ in range(900):
            x, y, a = q.uniform(-Rr, Rr), q.uniform(-Rr, Rr), q.uniform(0, 360); t = math.radians(a)
            P = [(x - u * B * math.cos(t), y - u * B * math.sin(t)) for u in (-6, 28, 60, 92)]
            if max(math.hypot(*p) for p in P) > Rr - 22: continue
            m = min([math.hypot(p[0] - r[0], p[1] - r[1]) for v in L for p in P for r in v[3]] or [0])
            if m > en: en, sec = m, (x, y, a, P)
        L.append(sec)
    return L
Rr = 268; W = 1700; H = 580; C = [288, 850, 1412]
t2 = ["kisa", "yok", "bukuk", "kisa", "bukuk", "yok"]
ic = ["".join(sperm(C[0] + x, 290 + y, a) for x, y, a, _ in yerler(30, Rr, 5)),
      "".join(sperm(C[1] + x, 290 + y, a, "iyi" if i % 10 == 9 else t2[i % 6], False) for i, (x, y, a, _) in enumerate(yerler(30, Rr, 8))),
      "".join(sperm(C[2] + x, 290 + y, a) for x, y, a in ((-110, -120, 200), (130, -60, 330), (-60, 90, 20), (95, 150, 100)))]
R["P70"] = (W, H, "".join(mikroskop_alani(C[i], 290, Rr, ic[i], "#fdf9ec") for i in range(3)))
bas(__file__, R)
