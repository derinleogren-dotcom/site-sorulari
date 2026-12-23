import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bezelye import *
from svciz import _id
R = {}
# ---------- P16 tepside dört açık bakla
def cimbiz(x, y, don): return g(yol("M0 0C60-34 210-34 330-8L330-2C210-16 70-10 24 4z", "#000", "none", 0, .13, 'transform="translate(5,16)"') + yol("M0 6C60-40 210-40 336-8L336 0C210-22 70-20 14 10z", "#d5dde2", K, 3) + yol("M0 2C60 48 210 48 336 14L336 6C210 30 70 28 14-2z", "#c3ccd3", K, 3) + dik(-26, -10, 44, 28, "#aab4bc", 8), x, y, 1, don)
def p16():
    W, H = 1800, 860; s = ust(W, H, "#d3dde2", "#b9c7ce") + dik(56, 60, 1240, 760, "#000", 26, "none", 0, .16) + dik(40, 40, 1240, 760, "#e2bf8f", 26, k=5) + dik(78, 78, 1164, 684, "#efd3a8", 14, "#a87846", 3)
    s += "".join(yol(f"M{100+i*37%180} {130+i*62}q260 {-16 if i%2 else 14} 540 0t390 0", c="#c99a6b", k=2.5, op=.5) for i in range(10))
    for x, y, n, d in [(372, 245, 6, -6), (968, 250, 7, 5), (380, 590, 6, 6), (965, 595, 5, -5)]: s += acik_bakla(x, y, 530, "S" * n, d)
    return W, H, s + petri(1545, 260, 168, "#eef6fa") + cimbiz(1370, 660, -14)
R["P16"] = p16()

# ---------- P19 sera tezgâhında dört yavru
def sera(W, H, y, cam="#dff0f7", tez="#a9b4ba", ara=225, cizim="#ffffff"):
    s = duvar(W, H, cam) + yol(f"M0 {y}V{y-150}Q{W*.13} {y-230} {W*.28} {y-160}T{W*.6} {y-170}T{W} {y-190}V{y}z", "#c3dfb3", "none", 0) + "".join(cizgi(x, 0, x, y, cizim, 13) for x in range(ara // 2, W, ara)) + cizgi(0, 150, W, 150, cizim, 13)
    return s + dik(0, y, W, H - y, tez, c="none", k=0) + cizgi(0, y, W, y, K, 4) + dik(0, y, W, 16, "#fff", c="none", k=0, op=.3) + cizgi(0, y + 44, W, y + 44, "#000", 3, op=.18)
def suluk(x, y, b=1, renk="#4f9bd0"):
    return g(golge(0, 2, 90) + yol("M-52-98C-160-150-160 10-54-22", c=K, k=20) + yol("M-52-98C-160-150-160 10-54-22", c=renk, k=12) + yol("M46-34L132-128L118-140L46-80z", renk, K, 4) + cokgen([(104, -140), (142, -112), (160, -136), (122, -164)], "#d5dde2", K, 4) + dik(-60, -112, 116, 112, renk, 8, k=4) + el(-2, -112, 58, 12, "#2f6f9c", K, 3.5) + cizgi(-42, -88, -42, -20, "#fff", 8, op=.5), x, y, b)
def p19():
    W, H = 1800, 760; s = sera(W, H, 610)
    for i in range(4): s += saksili(225 + i * 450, 690, 430, 1, 190, 130, cic="beyaz" if i % 2 else "mor", yb=1.1, cb=.66, dugum=5, tohum_=2)
    return W, H, s + suluk(1352, 716, .78)
R["P19"] = p19()

# ---------- P26 dört saksı, yalnız bakla rengi farklı
def p26(r): return masa(440, 620, 520, "#d9c4a4", "#eef3e6") + saksili(220, 580, 370, 1, 180, 120, "#b9785a", bak=r, yb=1.12, bL=140, dugum=4, bs=3, tohum_=3)
R["P26"] = paneller([p26(r) for r in ("yesil", "sari", "yesil", "sari")], 440, 620)

# ---------- P29 tabakta açık bakla
def p29():
    W, H = 1700, 640; s = dik(0, 0, W, H, "#5f8f95", c="none", k=0) + "".join(dik(x, 0, 42, H, "#ffffff", c="none", k=0, op=.13) for x in range(0, W, 126)) + "".join(dik(0, y, W, 42, "#ffffff", c="none", k=0, op=.13) for y in range(20, H, 126))
    s += el(862, 340, 800, 290, "#000", "none", 0, .2) + el(850, 320, 800, 290, "#ffffff", K, 4) + el(850, 322, 690, 226, "#f4f7f8", "#c3ced5", 3)
    return W, H, s + acik_bakla(862, 320, 1130, "SSYSSSYS")
R["P29"] = p29()

# ---------- P32 kısa ata ve altı uzun yavru
def p32():
    W, H = 1840, 820; s = duvar(W, H, "#fdf3d9") + gunes(150, 130, 62) + "".join(cizgi(x, 0, x, 690, "#e6d3a4", 12) for x in range(306, W, 307)) + cizgi(0, 240, W, 240, "#e6d3a4", 12) + dik(0, 690, W, 130, "#b98652", c="none", k=0) + cizgi(0, 690, W, 690, K, 4) + cizgi(0, 730, W, 730, "#000", 3, op=.2)
    s += saksili(460, 750, 178, 1, 128, 104, yb=.86, dugum=3)
    s += suluk(170, 762, .95, "#6fa06a")
    return W, H, s + "".join(saksili(984 + i * 151, 750, 534, 1, 120, 100, yb=.74, dugum=7, cubuk=True, tohum_=i + 1) for i in range(6))
R["P32"] = p32()

# ---------- P34 arka sırada atalar, önde sekiz yavru
def p34():
    W, H = 1800, 1000; s = duvar(W, H, "#dcebe2") + "".join(cizgi(x, 0, x, 560, "#f6fbf8", 14) for x in range(150, W, 300)) + cizgi(0, 130, W, 130, "#f6fbf8", 14)
    s += dik(0, 560, W, 60, "#d9b78a", c=K, k=3) + dik(0, 620, W, 380, "#bfa07a", c="none", k=0) + dik(0, 612, W, 14, "#000", c="none", k=0, op=.12) + dik(0, 910, W, 90, "#d9b78a", c="none", k=0) + cizgi(0, 910, W, 910, K, 3)
    s += saksili(560, 580, 300, 1, 190, 125, cic="mor", yb=1.2, cb=.62, dugum=4, tohum_=2) + saksili(1240, 580, 300, 1, 190, 125, cic="beyaz", yb=1.2, cb=.62, dugum=4, tohum_=2)
    return W, H, s + "".join(saksili(122 + i * 222, 965, 200, 1, 118, 84, cic="mor", yb=.78, cb=.5, dugum=3, tohum_=i + 1) for i in range(8))
R["P34"] = p34()

# ---------- P39 dört özellik
def cetvel_dik(x, y, h): return golge(x, y + 2, 30) + dik(x - 21, y - h, 42, h, "#f3d27a", 4, k=3.5) + "".join(cizgi(x - 21, y - 14 - i * (h - 28) / 30, x - 21 + (24 if i % 5 == 0 else 14), y - 14 - i * (h - 28) / 30, K, 2.5) for i in range(31))
def egik():
    x = 135; s = saksi(x, 560, 180, 120) + g(bitki(210, yb=1.05, dugum=2, tohum_=1, sap_uc=False), x, 437)
    d = f"M{x-2} 228C{x+6} 204 {x+40} 210 {x+64} 236"
    ust_ = g(bitki(185, yb=.95, dugum=2, tohum_=4), x + 58, 230, 1, 138)
    s += ust_ + yol(d, c=YES_K, k=12) + yol(d, c="#7cc05f", k=7) + yol(f"M{x-7} 236L{x+3} 224L{x-5} 216L{x+10} 208", c="#5b3410", k=6) + yol(f"M{x+2} 238L{x+12} 224L{x+24} 226", c="#f3e2b0", k=5)
    return s
R["P39"] = paneller([duvar(440, 620, "#fff") + g(acik_bakla(0, 0, 545, "YYYYYYY"), 215, 312, 1, -56), duvar(440, 620, "#fff") + yol("M222 380C232 450 196 520 212 610", c=YES_K, k=17) + yol("M222 380C232 450 196 520 212 610", c="#7cc05f", k=10) + yap(212, 520, 1, 1.25) + yap(208, 560, -1, 1.2) + cicek(222, 396, 2.05, "beyaz", 5), duvar(440, 620, "#fff") + cetvel_dik(364, 560, 510) + saksili(178, 560, 190, 1, 180, 120, yb=1.1, dugum=3), duvar(440, 620, "#fff") + egik()], 440, 620)
if __name__ == "__main__": bas(__file__, R)
