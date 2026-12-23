import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/7_sinif/FB.7.2.1_Fiziksel_Is/svg")
from ortak_fb72 import *; from svciz import _id
R = {}
def yerkure(x, y, r, egim=23.4):
    """Eğik eksenli okul küresi; (x,y) küre merkezi, ayak aşağıda."""
    d, u = grad("#bfe6fa", "#3f8fc4", "r", "#7cc0e6"); i = _id(); q = r / 100
    kara = [ # Afrika, Avrupa-Asya, Arabistan, G. Amerika ucu, Madagaskar, Grönland, Antarktika
        "M-34-28C-30-40-14-42 0-40C12-38 24-34 32-30L42-8C48 0 58-2 56 4C48 18 40 24 38 36C34 54 24 66 14 66C4 62 4 46 2 34C-2 22-2 14-10 10C-24 12-36 8-40-4C-42-14-38-20-34-28z",
        "M-26-46L-28-56L-14-58L-10-66L2-72L6-84L20-88L40-84L62-70L84-46L98-16L90-12L80-22L72-4L64-22L54-26L46-34L30-42L20-40L16-48L6-50L2-44L-4-54L-12-48z",
        "M34-28L50-24L58-14L48-4L42-10z", "M-98 6L-80 4L-64 18L-66 32L-78 44L-84 60L-92 40z", "M50 28l8 4-6 18-8 2z", "M-52-84L-34-92L-26-84L-40-72z", "M-60 86Q0 78 60 86L40 104H-40z"]
    kure_ = d + el(0, 0, r, renk=u, k=4) + f'<clipPath id="{i}"><circle r="{r-1}"/></clipPath><g clip-path="url(#{i})"><g transform="scale({q})">' + "".join(yol(k, "#f7fafb" if k is kara[-1] else "#86bf68", "#4c7a3d", 1.8) for k in kara) + "".join(yol(f"M-100 {t}Q0 {t+w} 100 {t}", c="#fff", k=1.6, op=.65) for t, w in ((-40, 14), (0, 16), (40, 14))) + '</g>' + el(-r * .4, -r * .45, r * .26, r * .17, "#fff", "none", 0, .4) + '</g>' + el(0, 0, r, renk="none", k=4)
    e = r + 24; cerceve = yol(f"M0 {-e}A{e} {e} 0 0 1 0 {e}", c=K, k=17) + yol(f"M0 {-e}A{e} {e} 0 0 1 0 {e}", c="#d2a63c", k=10) + dik(-5, -e - 14, 10, 34, "#8b98a4", 3) + dik(-5, r - 6, 10, 36, "#8b98a4", 3)
    a = math.radians(egim); bx, by = x - 0 + e * math.cos(math.radians(62)), y + e * math.sin(math.radians(62)); t = y + r + 118
    s = golge(x + 24, t + 4, r * .95) + yol(f"M{x+24-r*.8} {t}Q{x+24-r*.7} {t-26} {x+24-16} {t-34}H{x+24+16}Q{x+24+r*.7} {t-26} {x+24+r*.8} {t}Q{x+24} {t+22} {x+24-r*.8} {t}z", "#8a5a36", k=4) + dik(x + 24 - 9, y + e - 12, 18, t - 30 - (y + e - 12), "#d2a63c", 3, k=4)
    return s + g(cerceve + kure_, x, y, 1, egim)
W, H = 1700, 940; s = egik(W, H, 250, "#eceff1", "#d8e6dd", 40)
# çemberli kâğıt
s += koy(cokgen([(-330, -150), (330, -150), (420, 170), (-420, 170)], "#ffffff", k=4) + el(0, 8, 300, 122, "none", "#3f7fbf", 6), 470, 670)
# duylu, çıplak ampullü masa lambası
lx, ly = 850, 470; d, u = grad("#fff3b0", "#fff3b0", "r"); s += golge(lx, ly + 2, 130) + el(lx, ly - 262, 215, renk="#ffe36b", c="none", k=0, op=.2) + yol(f"M{lx-105} {ly}Q{lx-96} {ly-30} {lx-24} {ly-34}H{lx+24}Q{lx+96} {ly-30} {lx+105} {ly}Q{lx} {ly+24} {lx-105} {ly}z", "#4a5560", k=4) + dik(lx - 11, ly - 150, 22, 120, "#aab4bc", 3) + dik(lx - 36, ly - 168, 72, 44, "#36424e", 6) + ampul(lx, ly - 158, 60) + yol(f"M{lx+98} {ly-4}C{lx+190} {ly+30} {lx+230} {ly-60} {lx+330} {ly-40}S{lx+420} {ly-120} {lx+400} {ly-226}", c="#36424e", k=7)
s += "".join(cizgi(lx + 128 * math.cos(q), ly - 275 + 128 * math.sin(q), lx + 162 * math.cos(q), ly - 275 + 162 * math.sin(q), "#f5a623", 6) for q in (math.pi * i / 6 for i in range(12)) if not 1.2 < q < 2)
s += yerkure(1450, 250, 150)
s += koy(termometre(0, 150, 300, .3), 1085, 650, 80, 1.1) + koy(termometre(0, 150, 300, .3), 1085, 730, 80, 1.1) + koy(aciolcer(125, "#f7d9a8"), 1470, 800, -8) + koy(bant(64, "#d9483b"), 1200, 820, 4) + koy(kalem(290, "#4f9a6b"), 300, 400, -14)
R["P32"] = (W, H, s)
bas(__file__, R)
