"""FB.6.3.3 Çimlenme, ikinci grup: P15 P32 P55 P58 P60"""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svcan import *
R = {}
def fidecik(x, y, h, c="#7fbf5a"): return yol(f"M{x} {y}Q{x+2} {y-h*.5:.0f} {x} {y-h}", c="#4f8f3a", k=max(2, h / 9)) + "".join(yol(f"M{x} {y-h}Q{x+t*h*.3:.0f} {y-h*1.35:.0f} {x+t*h*.62:.0f} {y-h*1.05:.0f}Q{x+t*h*.3:.0f} {y-h*.85:.0f} {x} {y-h}z", c, "#35642a", max(1.4, h / 18)) for t in (-1, 1))
def p15():
    W, H = 1840, 1040; q = random.Random(5); s = gok(W, H, 900, "#8fb8dc", "#dfeaf5", "#e9f1f8")
    s += yol("M0 760L180 520L330 640L560 250L700 330L980 60L1240 230L1430 170L1840 520V1040H0z", "#8fa3b8", "#47566a", 5) + yol("M560 250L470 404L540 380L600 430L660 370L720 420L760 330L700 330zM980 60L820 206L900 210L960 280L1040 220L1110 290L1180 200zM1430 170L1330 200L1400 260L1470 240L1540 300L1580 292z", "#f7fbff", "none", 0) + yol("M0 880Q160 800 330 850T700 990Q1200 1010 1840 985V1040H0z", "#f3f8fd", "#9fb3c6", 4)
    # tünel + oda kesiti
    s += yol("M330 640H760V560H1720V960H760V790H330z", "#3f4a5a", "#262e3a", 8) + yol("M340 652H770V572H1708V948H770V778H340z", "#56637a", "none", 0) + "".join(cizgi(x, 652, x, 778, "#414c5e", 4) for x in range(430, 770, 80)) + dik(340, 762, 430, 18, "#8d99a8", 0, k=3) + dik(770, 920, 938, 28, "#8d99a8", 0, k=3)
    s += dik(236, 560, 120, 262, "#aeb6bd", 3, k=6) + dik(262, 640, 70, 180, "#6b7782", 3, k=5) + el(320, 732, 6, renk="#f2c53d", k=3) + dik(222, 540, 148, 26, "#c9d0d6", 3, k=5)
    # lamba, ışık
    s += dik(1200, 572, 60, 14, "#c4ccd3", 3, k=4) + yol("M1206 586H1254L1500 920H960z", "#fff3b0", "none", 0, .28) + el(1230, 590, 24, 9, "#fff7c8", k=3)
    # raflar
    for x0 in (800, 1330):
        s += "".join(dik(x, 600, 14, 322, "#8d99a8", 1, k=3.5) for x in (x0, x0 + 330))
        for r_ in range(3):
            y = 700 + r_ * 104; s += dik(x0 - 4, y, 352, 12, "#aeb8c4", 1, k=3.5); x = x0 + 22
            while x < x0 + 300:
                if (r_ + int(x)) % 3 == 0: s += dik(x, y - 62, 70, 62, "#c79a6c", 2, k=3.5) + cizgi(x, y - 42, x + 70, y - 42, "#8a5f34", 3) + dik(x + 22, y - 32, 26, 16, "#fff", 1, k=2); x += 80
                else: s += yol(f"M{x} {y}V{y-58}H{x+42}V{y}z", "#d5dee6", k=3.5) + dik(x - 1, y - 60, 44, 11, "#8b98a4", 1, k=3) + yol(f"M{x+8} {y-40}L{x+18} {y-12}M{x+30} {y-42}L{x+26} {y-8}", c="#fff", k=3); x += 52
    # nem alma aygıtı
    s += dik(1190, 790, 118, 130, "#f3f6f8", 10, k=5) + "".join(cizgi(1206, y, 1292, y, "#8b98a4", 5) for y in (816, 832, 848)) + dik(1212, 872, 74, 36, "#cfeaf7", 4, k=3.5) + dik(1214, 892, 70, 14, "#7fc4e8", 2, c="none", k=0) + "".join(yol(f"M{1180-a} {b}q-16 6-30 0", c="#cfe6f2", k=4) for a, b in ((0, 818), (6, 838), (0, 858)))
    # kırağı
    s += "".join(g("".join(cizgi(-r, 0, r, 0, "#eaf6ff", 2.6).replace("/>", f' transform="rotate({a})"/>') for a in (0, 60, 120)), x, y) for x, y, r in [(q.choice([q.randint(780, 1700), q.randint(780, 1700)]), q.choice([582, 590, 598]), q.randint(7, 12)) for _ in range(46)] + [(q.choice([782, 1698, 1170 + q.randint(-10, 10)]), q.randint(600, 900), q.randint(6, 11)) for _ in range(34)] + [(q.randint(400, 760), q.choice([660, 668]), q.randint(6, 10)) for _ in range(16)])
    # ön planda açık paket ve kuru tohumlar (büyütülmüş)
    s += el(330, 986, 270, 30, "#7d8fa3", "none", 0, .35) + yol("M120 980L150 862L300 846L330 966z", "#d5dee6", k=6) + yol("M300 846L330 966L372 946L340 860z", "#8b98a4", k=5) + yol("M150 862L300 846L296 872L156 888z", "#b4c0ca", k=4) + yol("M190 906l26 50M250 896l14 54", c="#fff", k=6) + "".join(g(el(0, 0, 21, 13, "#b98a4a", "#5b3b16", 3.5) + yol("M-12-2Q0-8 12-1", c="#e6c48a", k=4), x, y, 1, a) for x, y, a in ((392, 966, 10), (436, 978, -20), (424, 946, 40), (478, 962, 5), (516, 984, -30), (386, 996, 20), (468, 998, 0), (556, 968, 30), (346, 984, -10)))
    return W, H, s
R["P15"] = p15()
def p32():
    W, H = 1840, 1000; q = random.Random(8); s = gok(W, H, 990, "#a9d8f2", "#eef8fb") + gunes(1600, 90, 56, 14)
    s += yol("M600 520L800 330L930 430L1060 300L1230 500V960H600z", "#a9b8c6", "#5f7083", 4) + yol("M800 330L760 368L806 392L846 366zM1060 300L1010 350L1062 372L1110 356z", "#fff", "none", 0)
    # güneş ışınları sol yamaca
    s += yol("M1560 120L120 330L640 800z", "#fff4b0", "none", 0, .3)
    s += yol("M0 230Q260 330 500 560T860 900L880 1000H0z", "#a8744a", "#5b3b20", 5) + yol("M1840 60Q1560 240 1340 520T980 900L960 1000H1840z", "#6b5a50", "#3a2f2a", 5) + yol("M0 950Q400 850 900 850T1840 940V1000H0z", "#8cae66", "#4f6f3a", 4)
    # nehir
    s += yol("M880 640Q940 700 900 780T960 1000H1060Q1000 860 980 780T930 640z", "#5fb0da", "#2f7ba6", 4)
    Y1 = lambda x: 230 + 670 * (x / 860) ** 1.35
    for i in range(210):
        x = q.uniform(10, 800); y = q.uniform(Y1(x) + 34, 880)
        s += fidecik(round(x), round(y), q.randint(17, 25))
    # sağ yamaçta kar parçaları
    for i in range(40):
        x = q.uniform(1120, 1830); yt = 60 + 840 * ((1840 - x) / 860) ** 1.35 if x > 980 else 900; y = q.uniform(yt + 46, 890)
        if y < 890: s += yol(leke(round(x), round(y), q.randint(38, 80), q.randint(13, 26), i, 10, .2), "#f4f9ff", "#b9cbdc", 2.5)
    s += "".join(el(q.randint(1150, 1820), q.randint(620, 880), 5, 3, "#4a3d36", "none", 0) for _ in range(50))
    f = kisi("#c9504b", "#4a5a78", "#5a4a3a", sol=(-16, 150), sag=(30, 120), b=.92, on=yol("M-26-346L-26-194M26-346L26-194", c="#3f4f6b", k=9)); f = g(f, 780, 960) + g(yol("M-50-424Q0-446 50-424Q24-414 0-414T-50-424z", "#e8c25a", k=4) + yol("M-28-426Q-28-462 0-464Q28-462 28-426Q0-414-28-426z", "#e8c25a", k=4), 780, 960, .92)
    return W, H, s + f + yol("M822 780Q800 850 808 894H870Q880 850 856 780L838 768z", "#d9c08a", k=4) + yol("M824 784L856 784", c="#8a6a34", k=6) + "".join(el(a, b, 3.5, 2.4, "#8a6a34", "none", 0) for a, b in ((826, 830), (846, 846), (838, 868)))
R["P32"] = p32()
def mas(x, y, kok_=0, don=0): 
    s = g(el(0, 0, 21, 15, "#6f9a3f", "#35521c", 3) + cizgi(-8, -4, 8, -4, "#f3f6dc", 4), x, y, 1, don); return (kn(f"M{x+12} {y-6}q24-4 26 {-kok_}q2-10 12-12", "#fffdf3", 6, 1.8, "#8a8262") if kok_ else "") + s
def p55():
    w, h = 820, 900; L = []; YER = [(-120, -26, 10), (-74, -24, -14), (-26, -26, 4), (24, -24, 20), (74, -26, -8), (122, -24, 14), (-96, -54, 6), (-44, -56, -20), (8, -54, 12), (58, -55, -4), (104, -54, 24)]
    for i in (0, 1):
        s = masa(w, h, 700, "#d3a070", "#eef3e6"); X, Y = 400, 800; bd = 400; bh = 440; su_ = Y - 330; q = random.Random(3); s += golge(X, Y, 230, .2)
        s += yol(f"M{X-186} {su_}H{X+186}L{X+166} {Y-12}H{X-166}z", "#a9dcf2", "none", 0, .85)
        s += "".join(mas(X + a, Y - 6 + b, (24 if j not in (2, 8) else 0) if i == 0 else 0, d_) for j, (a, b, d_) in enumerate(YER))
        if i == 0:
            s += kn(f"M{X+206} {Y-600}L{X+40} {Y-130}", "#e5533d", 15, 3.5) + "".join(cizgi(X + 206 - 166 * t - 8, Y - 600 + 470 * t, X + 206 - 166 * t + 8, Y - 600 + 470 * t + 5, "#fff", 5) for t in (j / 16 for j in range(1, 16)))
            s += "".join(el(X + 40 + q.gauss(0, 46), y, r, renk="#fff", c="#4d8fb8", k=2.5, op=.85) for y, r in ((q.uniform(su_ + 14, Y - 130), q.uniform(6, 16)) for _ in range(48))) + yol(f"M{X-184} {su_}q20-14 46 0t46 0t46 0t46 0t46 0t46 0t46 0t46 0", c="#4d8fb8", k=4)
            # kamışa üfleyen baş (yandan, sola bakar)
            HX, HY = X + 290, Y - 640; s += yol(f"M{HX+20} {HY+110}L{HX-6} {HY+200}Q{HX+70} {HY+190} {HX+150} {HY+230}V{HY-10}z", TEN, k=5) + yol(f"M{HX-10} {HY+176}Q{HX+80} {HY+170} {HX+150} {HY+200}V{h+10}H{HX+30}Q{HX-30} {HY+290} {HX-10} {HY+176}z", "#4f8fc0", k=5)
            s += yol(f"M{HX-56} {HY-60}Q{HX-66} {HY-10} {HX-92} {HY+16}Q{HX-92} {HY+30} {HX-68} {HY+30}Q{HX-66} {HY+44} {HX-84} {HY+46}Q{HX-88} {HY+58} {HX-66} {HY+62}Q{HX-66} {HY+110} {HX-10} {HY+112}Q{HX+100} {HY+110} {HX+110} {HY-20}V{HY-110}H{HX-40}z", TEN, k=5) + el(HX - 40, HY + 60, 22, 18, "#f7d3ba", "none", 0) + yol(f"M{HX-62} {HY-58}Q{HX-60} {HY-150} {HX+40} {HY-154}Q{HX+150} {HY-150} {HX+144} {HY-30}Q{HX+136} {HY+50} {HX+96} {HY+56}Q{HX+80} {HY+20} {HX+72} {HY-20}Q{HX+50} {HY-60} {HX-10} {HY-62}Q{HX-40} {HY-50} {HX-62} {HY-58}z", "#4a3426", k=5) + el(HX + 60, HY + 6, 15, 21, TEN, K, 4) + el(HX - 46, HY - 14, 6, 9, K, "none", 0) + yol(f"M{HX-64} {HY-34}Q{HX-46} {HY-44} {HX-28} {HY-36}", c="#4a3426", k=6)
        else: s += yol(f"M{X-187} {su_-26}H{X+187}L{X+186} {su_+6}H{X-186}z", "#f2c53d", "#b98a12", 3, .92) + yol(f"M{X-170} {su_-16}H{X+60}", c="#fff3b8", k=5) + "".join(el(X + a, su_ + 2, r, r * .5, "#ffe27a", "#b98a12", 2) for a, r in ((-120, 14), (-20, 18), (90, 13)))
        s += yol(f"M{X-200} {Y-bh}L{X-172} {Y}H{X+172}L{X+200} {Y-bh}", "#ffffff", K, 6, 1).replace('fill="#ffffff"', 'fill="none"') + el(X, Y - bh, 200, 22, "#fff", K, 5, .25) + yol(f"M{X-172} {Y-bh+50}L{X-152} {Y-60}", c="#fff", k=11, op=.7)
        L.append(s)
    return paneller(L, w, h)
R["P55"] = p55()
def colkaya(x, y, b): return g(yol("M-150 0L-140-90L-90-150L-20-130L20-190L90-170L130-80L160 0z", "#b5714a", "#5b2c1c", 5) + yol("M-90-150L-70-70L-140-90M20-190L10-90L90-170M10-90L-10 0M-70-70L-60 0", c="#7a3a24", k=4), x, y, b)
def p58():
    w, h = 900, 860; L = []
    for i in (0, 1):
        q = random.Random(6); s = gok(w, h, 420, "#8ec9ee" if not i else "#9fd2ef", "#f7ecd2", "#dcb67e") + (gunes(720, 120, 66, 16) if not i else gunes(720, 120, 46, 10) + bulut(300, 120, 1.0) + bulut(520, 90, .7)) + yol("M0 420Q200 340 420 390T900 360V430H0z", "#cfa066", "#a87a44", 3) + colkaya(190, 480, .95) + colkaya(690, 450, .6)
        if not i:
            s += "".join(yol("M" + "L".join(f"{x+k_*46+q.randint(-9,9)} {y+q.randint(-15,15)}" for k_ in range(q.randint(4, 8))), c="#8a5f34", k=4) for x, y in ((q.randint(-40, 760), q.randint(520, 840)) for _ in range(22))) + "".join(cizgi(x, y, x + q.randint(-24, 24), y + q.randint(28, 60), "#8a5f34", 3.5) for x, y in ((q.randint(20, 880), q.randint(510, 800)) for _ in range(44)))
            s += "".join(el(x, y, 10, 7, "#6b4420", "#2f1c0c", 2.5) + el(x - 3, y - 2, 3, 2, "#c79a6c", "none", 0) + yol(f"M{x-14} {y+6}Q{x} {y+1} {x+14} {y+6}Q{x} {y+12} {x-14} {y+6}z", "#dcb67e", "none", 0) for x, y in ((q.randint(40, 860), q.randint(540, 830)) for _ in range(34)))
        else:
            s += "".join(yol(leke(x, y, a, b, 3 + a, 10, .14), "#7fc0e4", "#3f7ba0", 4) + yol(f"M{x-a*.5:.0f} {y-4}h{a*.5:.0f}", c="#fff", k=5, op=.8) for x, y, a, b in ((300, 640, 110, 30), (660, 760, 130, 34)))
            pts = sorted(((q.randint(8, 892), q.randint(500, 852)) for _ in range(430)), key=lambda p: p[1])
            for j, (x, y) in enumerate(pts):
                if ((x - 300) / 122) ** 2 + ((y - 644) / 40) ** 2 < 1 or ((x - 660) / 142) ** 2 + ((y - 764) / 44) ** 2 < 1: continue
                b = 14 + (y - 500) * .05; s += fidecik(x, y, round(b)) + (cic(x, round(y - b * 1.7), 11 + (y - 500) * .014, "#e86aa6" if j % 2 else "#f7d24c", 5, "#fff3a0") if j % 13 == 0 else "")
        L.append(s)
    return paneller(L, w, h)
R["P58"] = p58()
def p60():
    W, H = 1760, 1000; q = random.Random(4); s = gok(W, H, 990, "#b9cfe0", "#e6eef4") + el(1500, 130, 50, renk="#fff3c4", c="#e6cf8a", k=3) + yol("M0 520Q300 420 700 480T1760 430V700H0z", "#dfe8ef", "#a9b8c6", 3) + "".join(yol(f"M{x} 520V{520-h_*.3:.0f}M{x} {520-h_*.4:.0f}l-34-40M{x} {520-h_*.5:.0f}l36-46M{x} {520-h_*.2:.0f}V{520-h_}", c="#6b5a4c", k=8) for x, h_ in ((240, 170), (980, 190), (1330, 150)))
    s += "".join(el(q.randint(0, W), q.randint(0, 600), q.uniform(3, 6), renk="#fff", c="none", k=0) for _ in range(60))
    # korkuluk, üstünde kar
    s += "".join(dik(x, 420, 12, 270, "#8b98a4", 2, k=3.5) for x in range(20, W, 78)) + dik(-10, 400, W + 20, 26, "#5f6b77", 4, k=5) + yol("M-10 404Q40 366 120 384T300 380T520 376T760 384T1000 374T1240 384T1480 376T1700 384T1770 380V404z", "#ffffff", "#a9b8c6", 3) + dik(0, 690, W, 310, "#c4b8a8", c="none", k=0) + cizgi(0, 690, W, 690, K, 5) + "".join(cizgi(x * 1.0, 690, (x - 880) * 1.35 + 880, 1000, "#a3978a", 3) for x in range(-300, 2200, 170)) + cizgi(0, 820, W, 820, "#a3978a", 3)
    s += yol("M0 690H260Q200 716 120 712T0 730zM1500 690H1760V726Q1640 706 1500 690z", "#fff", "#b9c8d4", 2.5)
    # tohum kasası
    s += golge(560, 900, 260, .2) + yol("M330 770H790L830 850H290z", "#5d3f2a", "#3a2618", 4) + "".join(el(q.randint(320, 800), q.randint(782, 842), q.uniform(3, 7), q.uniform(2, 5), q.choice(["#3a2618", "#8a6242"]), "none", 0) for _ in range(90)) + "".join(el(x, y, 7, 4.5, "#c9a86a", "#6b4a20", 1.8) for x, y in ((400, 800), (470, 820), (540, 796), (610, 822), (690, 802), (740, 826), (350, 828))) + yol("M330 770L324 758H796L790 770z", "#b98450", k=4) + yol("M290 850H830V902H290z", "#a8744a", k=5) + cizgi(290, 876, 830, 876, "#7d5230", 3) + yol("M324 758L280 846L290 850L330 770zM796 758L840 846L830 850L790 770z", "#b98450", k=4)
    # saydam kutu + kapak
    s += golge(1090, 880, 190, .2) + yol("M910 680H1270L1250 878H930z", "#dff0f8", K, 5, .62) + yol("M930 700L944 860", c="#fff", k=9) + dik(894, 664, 392, 24, "#cfe6f2", 6, k=5, op=.85) + g(dik(-196, -14, 392, 28, "#a9cbe0", 8, k=5) + dik(-166, -26, 332, 14, "#cfe6f2", 5, k=4), 1090, 940, .9, 0)
    # balonlu naylon rulosu
    s += golge(1450, 850, 90, .2) + dik(1380, 590, 130, 262, "#dcecf5", 10, k=5) + el(1445, 592, 65, 20, "#eef7fb", K, 5) + el(1445, 592, 22, 8, "#8b98a4", K, 3) + "".join(el(1396 + c * 26 + (r_ % 2) * 12, 632 + r_ * 24, 9, renk="#fff", c="#8fb0c4", k=2) for r_ in range(9) for c in range(4)) + yol("M1510 640Q1560 700 1530 780L1550 856H1504", "#dcecf5", K, 4, .8)
    # gazeteler
    s += golge(150, 902, 150, .2) + "".join(yol(f"M{30+(i%2)*6} {890-i*15}H{262+(i%3)*5}V{904-i*15}H{30+(i%2)*6}z", "#efeadd", k=3) for i in range(9)) + yol("M30 770L70 724H290L264 770z", "#f7f3e8", k=4) + "".join(cizgi(76 + i * 8 * 0 + (4 - i) * 6, 734 + i * 8, 160 + (4 - i) * 6, 734 + i * 8, "#7b8791", 3) for i in range(4)) + yol("M190 732H270L256 760H176z", "#aab4bc", k=2)
    # şişeler, koyu tepsi
    s += "".join(golge(x, y, 44) + yol(f"M{x-34} {y}V{y-120}Q{x-34} {y-150} {x-14} {y-168}V{y-190}H{x+14}V{y-168}Q{x+34} {y-150} {x+34} {y-120}V{y}z", "#dff0f8", K, 4.5, .75) + dik(x - 17, y - 206, 34, 20, c, 3, k=4) + yol(f"M{x-22} {y-110}V{y-20}", c="#fff", k=7) + "".join(yol(f"M{x-32} {y-a}Q{x} {y-a+8} {x+32} {y-a}", c="#8fb0c4", k=3) for a in (40, 70, 100)) for x, y, c in ((1610, 880, "#3f86d0"), (1700, 900, "#d9443a"), (1640, 960, "#4f9d5b")))
    s += golge(1330, 966, 130, .2) + yol("M1220 930H1480L1510 972H1190z", "#39424d", "#171c22", 5) + yol("M1240 938H1462L1480 962H1220z", "#4a5560", "#171c22", 3)
    return W, H, s
R["P60"] = p60()
bas(__file__, R)
