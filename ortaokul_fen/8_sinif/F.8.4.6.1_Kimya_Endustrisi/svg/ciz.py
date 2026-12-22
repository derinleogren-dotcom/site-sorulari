import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nesne_e import *
R = {}
def petsise(x, y, w=170, h=430, su=0, renk="#a9dcf2", ic="", kapak="#2f78b7", kap=True):
    """Vidalı kapaklı plastik şişe; ic mutlak koordinat, sıvının üstüne çizilir."""
    a = w / 2; i = f"pt{int(x)}_{int(y)}"; P = f"M{x-26} {y-h}V{y-h+22}C{x-26} {y-h+70} {x-a} {y-h+72} {x-a} {y-h+138}V{y-22}Q{x-a} {y} {x-a+20} {y}H{x+a-20}Q{x+a} {y} {x+a} {y-22}V{y-h+138}C{x+a} {y-h+72} {x+26} {y-h+70} {x+26} {y-h+22}V{y-h}z"
    s = golge(x, y + 3, a * 1.12) + yol(P, "#eaf5fa", "none", 0, .9) + f'<clipPath id="{i}"><path d="{P}"/></clipPath><g clip-path="url(#{i})">' + (dik(x - a, y - h * su, w, h * su, renk, c="none", k=0, op=.85) if su else "") + ic + "</g>"
    s += yol(P, "none", k=4) + cizgi(x - a + 18, y - h + 150, x - a + 18, y - 34, "#fff", 8, op=.7) + "".join(yol(f"M{x-a+2} {y-q}q{a} 12 {w-4} 0", c="#7b98a8", k=2, op=.55) for q in (44, 62))
    return s + (dik(x - 34, y - h - 30, 68, 40, kapak, 6, k=3.5) + "".join(cizgi(x - 22 + j * 11, y - h - 22, x - 22 + j * 11, y - h + 4, "#000", 2.5, op=.28) for j in range(5)) if kap else "") + dik(x - 32, y - h + 10, 64, 9, "#d5e2ea", 4, k=2.5)
def P31():
    W, H = 1800, 860; s = tezgah(W, H, 200, "#eceff1", "#c9dccb", 50, "#d3d9dd"); r = random.Random(3)
    s += petsise(120, 560, 160, 400, kapak="#c0392b") + petsise(310, 560, 160, 400, kapak="#c0392b") + surahi(540, 560, 230, 340, .72, "#a9dcf2", olcu=False)
    # sabun, rende, rendelenmiş sabun
    s += golge(860, 372, 100) + cokgen([(768, 320), (800, 284), (960, 284), (930, 320)], "#c4d38c") + dik(768, 320, 162, 52, "#a9bd68", 8) + cokgen([(930, 320), (960, 284), (960, 334), (930, 370)], "#8ba04c") + dik(796, 333, 104, 26, "none", 6, "#7d8f45", 3) + cizgi(790, 306, 920, 304, "#fff", 4, op=.6)
    d, u = grad("#f0f3f5", "#9aa6b0", "x", "#cfd7dd"); s += golge(800, 636, 74) + d + yol("M764 440H836L868 632H732z", u, k=4) + dik(758, 424, 84, 20, "#c0563f", 8, k=3.5) + yol("M772 424V396Q800 372 828 396V424", c=K, k=13) + yol("M772 424V396Q800 372 828 396V424", c="#c0563f", k=7) + "".join(yol(f"M{800+(j-1.5)*(15+i*2)-6+(i%2)*4-2} {468+i*24}q6-8 12 0z", "#5b6770", K, 1.8) for i in range(6) for j in range(4))
    s += golge(950, 632, 72) + yol("M880 630C900 590 924 566 950 562C980 566 1004 592 1024 630z", "#cbd99a", "#7d8f45", 3) + "".join(g(yol("M-14 0q14-12 28 0", c="#7d8f45", k=8) + yol("M-14 0q14-12 28 0", c=r.choice(["#dbe6b4", "#c4d38c", "#e8efcc"]), k=4.5), 950 + a, b, 1, r.randint(-60, 60)) for a, b in ((-44, 616), (-20, 598), (8, 580), (30, 602), (50, 620), (-4, 618), (22, 622), (-30, 622), (0, 600), (72, 634), (-82, 636)))
    # deterjan
    s += golge(1130, 562, 80) + dik(1104, 246, 52, 44, "#f2f4f5", 4) + yol("M1112 246V222H1160L1180 236V246z", "#f2f4f5") + yol("M1066 560Q1054 560 1054 546V350Q1054 292 1104 288H1156Q1206 292 1206 350V546Q1206 560 1194 560z", "#f08f3c", k=4) + cizgi(1076, 350, 1076, 530, "#fff", 9, op=.5) + yol("M1054 400q76 22 152 0M1054 500q76 22 152 0", c="#b85f12", k=3)
    # ölçü kaşıkları
    s += "".join(g(sil([("M0 0L110 0", 11), oval(140, 0, q, q * .82)], "#cfd7dd", 2.5) + el(140, 0, q * .7, q * .55, "#9fabb4", "none", 0) + el(-2, 0, 3, renk=K, c="none", k=0), 1040, 690, 1, a) for q, a in ((34, 38), (29, 14), (24, -10), (20, -32))) + el(1028, 690, 20, renk="none", c=K, k=8) + el(1028, 690, 20, renk="none", c="#aab4bc", k=3.5)
    s += mezur(1330, 580, 76, 340, 0) + cetvel(200, 690, 640, 60, 30) + dijital(1600, 540, 220, 156, "#dfe8f2")
    return W, H, s
R["P31"] = P31()
def P34():
    w, h = 840, 860; L = []
    for k in range(2):
        r = random.Random(8); s = tezgah(w, h, 520, "#e9edf0", "#dbe6ee", 50, "#ccd4d9"); x, y, a, hh = 400, 770, 150, 690; yz = y - 300
        if k == 0:
            ic = dik(x - a, yz, 2 * a, 300, "#b9c2c1", c="none", k=0, op=.75) + "".join(yol(f"M{x-140+i*30} {yz+40+(i*83)%210}q30-14 60 0t40 6", c="#dfe5e4", k=9, op=.6) for i in range(9))
            ic += "".join(g(yol("M-9 2q3-9 10-6q9 1 7 7q-6 7-12 4q-6 1-5-5z", "#fdfdfa", "#8f9a9a", 1.8), x + r.uniform(-130, 130), yz + r.uniform(26, 276), r.uniform(.6, 1.3), r.randint(0, 180)) for _ in range(34))
            ic += "".join(el(x + r.uniform(-140, 140), yz - 8 + r.uniform(-5, 5), r.uniform(5, 9), renk="#fff", c="#a9b8c2", k=1.6) for _ in range(46)) + "".join(yol(f"M{x+u} {yz+4}q14-10 32-2t30 2q4 12-14 12t-30 2q-22-2-18-14z", "#c3c1b4", "#7d7d72", 2) for u in (-134, -66, 6, 74)) + "".join(g(yol("M-10 0q8-12 18-3q8 7-3 11q-14 4-15-8z", "#d9d8cc", "#8f9a9a", 1.8), x + v * (a - r.uniform(12, 24)), yz - q, r.uniform(.8, 1.2), r.randint(0, 180)) for v in (-1, 1) for q in (34, 62, 92, 128, 158))
        else:
            ic = dik(x - a, yz, 2 * a, 300, "#a9dcf2", c="none", k=0, op=.85) + dik(x - a, yz - 262, 2 * a, 268, "#fbfdfe", c="none", k=0)
            ic += "".join(el(x + r.uniform(-146, 146), yz - r.uniform(0, 256), r.uniform(9, 21), renk=r.choice(["#ffffff", "#f7fbfd", "#eef6fa"]), c="#a9c3d1", k=2) for _ in range(210)) + yol(f"M{x-a} {yz+4}q38 10 75 0t75 0t75 0t75 0", c="#8fb6cc", k=3)
        s += petsise(x, y, 2 * a, hh, 0, ic=ic, kapak="#2f78b7") + golge(660, 782, 60) + g(cetvel(0, 0, 640, 62, 32), 690, y, 1, -90) 
        L.append(s)
    return paneller(L, w, h)
R["P34"] = P34()
def kumas(x, y, b=104, don=0, renk="#ffffff"):
    s = "".join(f"l{b/20:.1f} {-4 if i%2==0 else 4}" for i in range(10)); a = b / 2
    zz = f"M{-a} {-a}" + "".join(f"l{b/12:.2f} {-4 if i%2==0 else 4}" for i in range(12)) + "".join(f"l{4 if i%2==0 else -4} {b/12:.2f}" for i in range(12)) + "".join(f"l{-b/12:.2f} {4 if i%2==0 else -4}" for i in range(12)) + "".join(f"l{-4 if i%2==0 else 4} {-b/12:.2f}" for i in range(12)) + "z"
    return g(yol(zz, "#000", "none", 0, .16, 'transform="translate(5,7)"') + yol(zz, renk, "#6b7782", 2.5) + "".join(cizgi(-a + 10, -a + 14 + i * b / 7, a - 10, -a + 14 + i * b / 7, "#c9d2d8", 1.5) + cizgi(-a + 14 + i * b / 7, -a + 10, -a + 14 + i * b / 7, a - 10, "#dde3e7", 1.5) for i in range(7)), x, y, 1, don)
def soganlar(n, t, a, b):
    r = random.Random(t); s = ""; Q = sorted((r.uniform(-1, 1) * b, r.uniform(-1, 1)) for _ in range(n))
    for y, u in Q:
        x = u * a * (1 - (abs(y) / b) ** 2 * .35); y -= 30 * (1 - u * u); q = r.uniform(.8, 1.25)
        s += g(yol("M-30 6C-26-16 8-24 32-6C22-2 16 14 2 16C-12 18-22 14-30 6z", r.choice(["#c9792f", "#b5601f", "#dd9a4a", "#a8501c"]), "#6b3412", 2.2) + yol("M-22 4C-10-10 8-12 24-6M-14 10C-4 0 6-2 16-2", c="#7f3f14", k=1.5), round(x), round(y), q, r.randint(-60, 60))
    return s
def P36():
    W, H = 1840, 900; s = dik(0, 0, W, H, "#e8e3d6", c="none", k=0) + pencere(120, 30, 1040, 290) + tezgah(W, H, 390, "#eaedee", "#e8e3d6", 50, "#cfd6da")[0:0]
    s += dik(0, 390, W, H - 390, "#e6eaec", c="none", k=0) + cizgi(0, 390, W, 390) + dik(0, 850, W, 50, "#c3cbd0", k=3) + isikdemeti([(140, 50), (1140, 50), (1360, 850), (60, 850)], .26)
    s += kase(180, 560, 250, 116, renk="#5a9bb8", dolgu="#3f7f9b", ic=g(soganlar(34, 5, 86, 14), 0, -116)) + beher(440, 560, 190, 230, .68, "#c8641c") 
    s += golge(620, 562, 60) + kavanoz(640, 560, 130, 160, .72, "#1f5fe0", kapak="#4a5560") + tencere(880, 540, 230, 140) + tencere(1190, 540, 230, 140)
    s += cokgen([(1400, 330), (1790, 350), (1776, 600), (1386, 580)], "#000", "none", 0, .15) + cokgen([(1392, 318), (1784, 338), (1770, 588), (1378, 568)], "#22262b", k=4) + cokgen([(1378, 568), (1770, 588), (1770, 600), (1378, 580)], "#4a5259", k=2.5)
    for i in range(8): s += kumas(110 + (i % 4) * 136, 640 + (i // 4) * 134, 106, [3, -2, 0, 4, -3, 2, -4, 0][i])
    s += makas(800, 720, 1.1, 74, "#8e5bc0") + "".join(mandal(1110 + i * 110, 730, 1.05, [12, -8, 20, -14][i]) for i in range(4))
    return W, H, s
R["P36"] = P36()
def P41():
    W, H = 1840, 940; s = tezgah(W, H, 200, "#eceeed", "#e6c9b8", 52, "#d6dad8") + "".join(dik(i * 154, 0 + j * 100 - 6, 148, 94, ["#f0dccf", "#ecd3c4"][(i + j) % 2], 4, "#d8b8a4", 2) for i in range(12) for j in range(2)) + cizgi(0, 200, W, 200)
    for i in range(3): s += tencere(150 + i * 270, 400, 200, 132)
    s += isitici(1050, 420, 290, 92, .2, False) + surahi(1330, 420, 180, 250, .66) + dijital(1600, 400, 210, 150, "#bfe0cf")
    s += kase(180, 650, 280, 124, dolgu="#e9ecee", ic=g(soganlar(38, 9, 96, 15), 0, -124), serit="#d9583c")
    r = random.Random(4); cay = yol("M-116 8Q-60-46 0-48T116 8Q60 34 0 34T-116 8z", "#2b201a", "#15100c", 2.5) + "".join(g(yol("M-9 0Q0-5 9 0Q0 5-9 0z", r.choice(["#46342a", "#1c1410", "#5b4434", "#33261e"]), "#120c09", 1), r.uniform(-1, 1) * 92 * (1 - abs(v) * .3), 2 + v * 24 - 10, r.uniform(.8, 1.3), r.randint(0, 180)) for _ in range(120) for v in [r.uniform(-1, 1)])
    s += kase(500, 650, 270, 120, dolgu="#e9ecee", ic=g(cay, 0, -120), serit="#5fa653")
    # yarım kırmızı lahana (kesit) + doğranmış
    s += golge(800, 654, 140) + yol("M676 560C670 470 730 426 806 430C890 430 940 490 930 566C924 624 868 654 800 652C730 652 682 620 676 560z", "#6a2a78", k=4) + yol("M694 560C690 486 740 446 806 448C878 448 920 498 912 562C906 612 860 636 800 634C742 634 698 610 694 560z", "#ead3ea", "#8e4a9c", 3)
    s += yol("M804 632C796 590 800 560 806 530C812 560 818 590 816 632z", "#faf3e4", "#a88aa8", 2.5) + "".join(yol(p, c="#7d3a8c", k=q) for p, q in (("M800 600C750 604 712 580 716 536C722 492 764 466 804 466", 9), ("M818 602C868 602 896 574 892 534C886 494 850 468 812 468", 9), ("M800 580C766 582 738 562 742 530C748 502 776 486 802 488", 8), ("M818 580C848 580 870 560 868 532C862 504 840 488 814 488", 8), ("M802 558C780 558 764 546 768 526C776 508 792 506 804 508", 7), ("M814 558C834 556 846 544 844 528C838 510 826 508 812 508", 7), ("M796 616C740 618 704 596 700 556", 6), ("M822 616C872 616 902 596 906 560", 6)))
    s += "".join(g(yol("M-34 0C-20-14 10-14 34-2", c="#5a2268", k=13) + yol("M-34 0C-20-14 10-14 34-2", c=c, k=8), x, y, 1, d) for x, y, d, c in ((980, 630, 10, "#8e4a9c"), (1010, 600, -24, "#b57cc0"), (1050, 636, 30, "#ead3ea"), (1000, 652, -8, "#b57cc0"), (1070, 606, -40, "#8e4a9c"), (1040, 580, 14, "#ead3ea"), (1094, 640, 0, "#8e4a9c")))
    for i in range(9): s += kumas(80 + i * 116, 790 + (i % 2) * 14, 96, [3, -3, 0, 4, -2, 2, -4, 3, -1][i])
    # maşa
    s += g(sil([("M0-150C-34-90-30-20-14 60", 12), ("M0-150C34-90 30-20 14 60", 12), ("M0-156V-120", 20), ("M-14 56l4 26", 20), ("M14 56l-4 26", 20)], "#c3ccd3", 3), 1270, 640, 1.1, 58)
    # renk kartı
    kt = ["#fbf1df", "#f0dcb8", "#dfbf8c", "#c99c62", "#ac7a42", "#8a5a2c", "#653d1c", "#3f2411"]
    s += dik(1210, 758, 600, 108, "#000", 6, "none", 0, .15) + dik(1202, 748, 600, 108, "#ffffff", 6) + "".join(dik(1218 + i * 72, 764, 64, 76, c, 3, k=2) for i, c in enumerate(kt))
    return W, H, s
R["P41"] = P41()
if __name__ == "__main__": bas(__file__, R)
