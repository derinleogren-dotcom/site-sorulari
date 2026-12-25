"""FB.6.2.2 Dengelenmiş kuvvet, ikinci grup: P63"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
R = {}
def balon(x, y, b=1):  # (x,y) sepetin tabanı
    r = 170; d, u = grad("#ffffff", "#000000", "x"); Y = -420; s = "".join(cizgi(t * 96, Y + 142, t * 40, -84, K, 3.5) for t in (-1, -.35, .35, 1)); q = yid(); c = f"M0 {Y-r}C{r*1.3:.0f} {Y-r} {r*1.16:.0f} {Y+40} 84 {Y+150}H-84C{-r*1.16:.0f} {Y+40} {-r*1.3:.0f} {Y-r} 0 {Y-r}z"
    s += f'<clipPath id="{q}"><path d="{c}"/></clipPath><g clip-path="url(#{q})">' + dik(-240, Y - 200, 480, 420, "#d9443a", c="none", k=0) + el(0, Y, 112, 230, "#fbf6e8", "none", 0) + el(0, Y, 44, 230, "#d9443a", "none", 0) + el(70, Y + 40, 200, 230, "#000", "none", 0, 0) + '</g>' + yol(c, k=5) + yol(f"M0 {Y-r}C64 {Y-r+30} 60 {Y+60} 30 {Y+150}M0 {Y-r}C-64 {Y-r+30}-60 {Y+60}-30 {Y+150}M0 {Y-r}C150 {Y-r+20} 132 {Y+50} 60 {Y+150}M0 {Y-r}C-150 {Y-r+20}-132 {Y+50}-60 {Y+150}", c=K, k=2.5, op=.7) + yol(f"M-128 {Y-60}Q-118 {Y-110}-80 {Y-132}", c="#fff", k=11, op=.75) + dik(-90, Y + 144, 180, 14, "#a8323a", 5, k=4)
    s += yol("M-58-84H58L46 0H-46z", "#c08a4c", k=5) + "".join(yol(f"M{-56+j} {-68+j}H{56-j}", c="#8a5a2c", k=4) for j in (0, 14, 28, 42)) + "".join(cizgi(a, -80, a * .82, -4, "#8a5a2c", 3) for a in (-36, -12, 12, 36)) + dik(-64, -92, 128, 14, "#8a5a36", 6, k=4)
    return g(s, x, y, b)
def p63():
    w, h, z = 820, 1040, 900; L = []
    for i in (0, 1):
        s = gok(w, h, 800, "#9fd2ef", "#eef8fb", "#8cbf6a") + bulut(130, 130, .8) + bulut(700, 220, .7) + yol("M0 800Q200 742 420 780T820 760V830H0z", "#a9cf8a", k=2.5) + agac(90, 820, 230) + agac(744, 816, 190, "#4f9047") + "".join(ot(x, 860 + (x * 13) % 160, 20, 3, "#5f9e48", x) for x in range(16, w, 38))
        y = z - 96 if not i else z - 270; X = 410; s += golge(X, z + 6, 120 if not i else 90, .16)
        for t in (-1, 1):
            px = X + t * 210; s += yol(f"M{px-9} {z-34}H{px+9}L{px} {z+26}z", "#8a5a36", k=4) + el(px, z - 36, 12, 6, "#a8744a", k=3.5)
            if not i: s += kn(f"M{X+t*52} {y-78}L{px} {z-26}", "#e6d2a0", 6, 2.5)
            else: s += kn(f"M{X+t*52} {y-78}Q{X+t*70} {y-10} {X+t*56} {y+60}T{X+t*66} {y+150}", "#e6d2a0", 6, 2.5)
        L.append(s + balon(X, y, 1.02))
    return paneller(L, w, h)
R["P63"] = p63()
bas(__file__, R)
