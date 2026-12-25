"""FB.6.2.1 Bileşke kuvvet, ikinci grup: P37 P63"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
R = {}
def p37():
    W, H = 1900, 900; s = dik(0, 0, W, H, "#d3b487", c="none", k=0); q = random.Random(3)
    s += "".join(el(q.randint(0, W), q.randint(0, H), q.uniform(2, 9), q.uniform(2, 6), q.choice(["#b8946a", "#e6cda3", "#a07d55"]), "none", 0, .8) for _ in range(500)) + "".join(ot(x, y, 46, 4, "#6ea650", x) for x, y in ((90, 120), (400, 90), (1500, 110), (1800, 180), (180, 850), (760, 880), (1300, 870), (1820, 860)))
    Y = 450; yp = f"M560 {Y}Q640 {Y-190} 900 {Y-196}Q1110 {Y-190} 1230 {Y-150}Q1180 {Y-100} 1244 {Y-76}Q1190 {Y-30} 1250 {Y}Q1190 {Y+34} 1244 {Y+78}Q1180 {Y+104} 1230 {Y+152}Q1110 {Y+192} 900 {Y+196}Q640 {Y+190} 560 {Y}z"
    s += g(yol(yp, "#7a5f3e", "none", 0, .4), 10, 16) + yol(yp, "#6cb84f", "#2f6b2a", 6) + yol(f"M560 {Y}H1190", c="#3f7f35", k=9) + "".join(yol(f"M{x} {Y}Q{x+60} {Y+t*70} {x+130} {Y+t*(150-abs(x-820)*.12):.0f}", c="#4f9440", k=5) for x in range(640, 1060, 84) for t in (-1, 1))
    def ust(x, y, yon, don=0):  # üstten bakış karınca, ağzı (x,y)'de, gövdesi yon yönünde
        C = "#1b1a20"; a = "".join(yol(f"M{p} {t*10}L{p+d} {t*44}L{p+e} {t*66}", c=C, k=7) for p, d, e in ((84, -14, -34), (98, 4, 6), (112, 22, 46)) for t in (-1, 1)) + yol("M28-16Q20-44-6-54M28 16Q20 44-6 54", c=C, k=4)
        a += yol("M18-9Q0-14-6-2M18 9Q0 14-6 2", c=C, k=7) + el(38, 0, 26, 23, C, "#000", 2) + el(30, -15, 5, renk="#e6edf2", c="none", k=0) + el(30, 15, 5, renk="#e6edf2", c="none", k=0) + el(92, 0, 32, 16, C, "#000", 2) + el(132, 0, 10, 9, C, "#000", 2) + el(188, 0, 52, 34, C, "#000", 2) + yol("M160-14Q188-26 216-14", c="#6b6a78", k=6) + yol("M176-32Q184 0 176 32M200-32Q208 0 200 32", c="#4a4956", k=3)
        return g(f'<g transform="scale({yon},1)">{a}</g>', x, y, 1, don)
    return W, H, s + "".join(ust(x, y, 1, a) for x, y, a in ((1226, Y - 150, -22), (1240, Y - 76, -11), (1248, Y, 0), (1240, Y + 78, 11), (1226, Y + 152, 22))) + "".join(ust(x, y, -1, a) for x, y, a in ((590, Y - 56, 14), (590, Y + 56, -14)))
R["P37"] = p37()
def tekne(renk, L=230):  # üstten römorkör, burnu +x
    return yol(f"M{-L/2} -44Q{-L/2-14} 0 {-L/2} 44H{L*.2:.0f}Q{L*.46:.0f} 34 {L/2} 0Q{L*.46:.0f} -34 {L*.2:.0f} -44z", renk, k=5) + yol(f"M{-L/2+14} -30Q{-L/2+4} 0 {-L/2+14} 30H{L*.18:.0f}Q{L*.36:.0f} 22 {L*.4:.0f} 0Q{L*.36:.0f} -22 {L*.18:.0f} -30z", "#d8c3a0", k=3) + dik(-34, -24, 74, 48, "#fff", 6, k=4) + dik(20, -18, 14, 36, "#8ec9ee", 3, k=3) + el(-12, 0, 13, renk="#4a5560", k=4) + el(-L / 2 + 34, 0, 9, renk="#6b7782", k=3) + "".join(el(x, t * 46, 11, 7, "#3b4654", k=2.5) for x in (-70, -20, 30) for t in (-1, 1))
def p63():
    W, H = 1900, 800; q = random.Random(4); s = dik(0, 0, W, H, "#5fb0da", c="none", k=0) + "".join(yol(f"M{q.randint(0,W)} {q.randint(130,H-20)}q18-9 36 0t36 0", c="#a9dcf2", k=4, op=.8) for _ in range(60)) + dik(0, 0, W, 90, "#b9bec2", c="none", k=0) + cizgi(0, 90, W, 90, K, 5) + "".join(dik(x, 20 + (x % 3) * 6, 120, 44, c, 3, k=4) for x, c in ((120, "#d9443a"), (260, "#3f86d0"), (520, "#e0a030"), (900, "#4f9d5b"), (1040, "#d9443a"), (1420, "#3f86d0"))) + "".join(el(x, 82, 9, renk="#5f6b77", k=3) for x in range(60, W, 160))
    Y = 420; s += g(yol(f"M560 {Y-124}Q536 {Y} 560 {Y+124}H1220Q1360 {Y+90} 1420 {Y}Q1360 {Y-90} 1220 {Y-124}z", "#2f7ba6", "none", 0, .6), 8, 14) + yol(f"M560 {Y-124}Q536 {Y} 560 {Y+124}H1220Q1360 {Y+90} 1420 {Y}Q1360 {Y-90} 1220 {Y-124}z", "#7a3b3b", k=6) + yol(f"M578 {Y-104}Q560 {Y} 578 {Y+104}H1212Q1320 {Y+76} 1376 {Y}Q1320 {Y-76} 1212 {Y-104}z", "#c9b9a4", k=4)
    s += dik(590, Y - 84, 100, 168, "#fbfaf5", 6, k=5) + dik(672, Y - 74, 16, 148, "#8ec9ee", 3, k=3) + el(630, Y, 22, renk="#d9443a", k=4)
    R_ = ["#d9443a", "#3f86d0", "#e0a030", "#4f9d5b", "#8b5fa8", "#e6ebef"]; s += "".join(dik(720 + i * 82, Y - 88 + j * 45, 76, 40, R_[(i * 2 + j * 3) % 6], 2, k=3) + "".join(cizgi(720 + i * 82 + f, Y - 84 + j * 45, 720 + i * 82 + f, Y - 52 + j * 45, "#000", 2, op=.25) for f in (19, 38, 57)) for i in range(6) for j in range(4)) + el(1290, Y, 14, renk="#5f6b77", k=4)
    s += kn(f"M1376 {Y}H1648", "#e6d2a0", 6, 3) + g(tekne("#f28a2c"), 1732, Y)
    s += g(tekne("#4f9d5b"), 428, Y) + yol(f"M530 {Y-34}Q560 {Y} 530 {Y+34}Q518 {Y} 530 {Y-34}z", "#3b4654", k=4) + "".join(yol(f"M{x} {Y+t*18}q-30 {t*10}-62 {t*2}", c="#fff", k=6, op=.8) for x in (298,) for t in (-1, 1))
    s += kn(f"M246 {Y+218}C330 {Y+150} 380 {Y+330} 470 {Y+250}S560 {Y+330} 640 {Y+270}", "#e6d2a0", 6, 3) + g(tekne("#f2c53d"), 180, Y + 218, 1, -8)
    return W, H, s
R["P63"] = p63()
bas(__file__, R)
