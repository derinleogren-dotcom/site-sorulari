"""DKAB.4.2.4 Amentü duasını okur, anlamını söyler · görseller (insan yok, yazı yok)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/din/4")
from _din4 import *
from _calistir import calistir_hepsi
from vektorkit.nesne import spiral_defter, kalem as kalem_c
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "DKAB.4.2.4"
W, H = 1600, 900; LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")
RENK6 = [DIN["ana"], "#4A7FC1", "#8A6BB8", "#E07A3F", "#6BAA5A", "#C9A13B"]
def mevsim_halka(cx, cy, r):
    o = []
    for i, c in enumerate(["#B9E3A0", P["yesil"], "#E89A3C", "#E6E8EB"]):
        a1, a2 = -90 + i * 90, -90 + (i + 1) * 90; p1, p2 = polar(cx, cy, r, a1), polar(cx, cy, r, a2)
        o.append(path(f"M{f(cx)},{f(cy)} L{f(p1[0])},{f(p1[1])} A{f(r)},{f(r)} 0 0 1 {f(p2[0])},{f(p2[1])} Z", c, sw=2))
    return "".join(o)
IKON = [lambda x, y, s: p("hat_cerceve", x, y + 60 * s, h=120 * s), lambda x, y, s: p("yagmur_bulutu", x, y + 55 * s, h=110 * s),
        lambda x, y, s: kitap_dik(x, y + 65 * s, 70 * s, 130 * s, "#1F6B4F"), lambda x, y, s: deniz_feneri(x, y + 70 * s, 140 * s),
        lambda x, y, s: p("esit_kollu_terazi", x, y + 65 * s, h=130 * s), lambda x, y, s: mevsim_halka(x, y, 60 * s)]

def V01():  # 6 esas simge şeridi, 4. yer boş (kesik)
    s = Sahne(W, 500)
    for i in range(6):
        x = 140 + i * 265
        if i == 3: s.ekle(soru_daire(x, 220, 115)); continue
        s.ekle(circle(x, 220, 115, DIN["acik"], sw=4, extra=f'style="stroke:{RENK6[i]}"'), IKON[i](x, 220, 1.2))
        if i < 5: s.ekle(ok(x + 125, 220, x + 140, 220, sw=5, uc=14))
    s.kaydet(yol("V01"))

def V02():  # dağınık cümle kartları (döndürülmüş) ve sağda 6 kesik yuva
    s = Sahne(W, 1100)
    for i, (x, y, a) in enumerate([(120, 120, -8), (340, 330, 6), (90, 520, 4), (360, 690, -6), (120, 880, 7), (560, 470, 10)]):
        s.ekle(grup([rect(0, 0, 360, 110, "#FFFFFF", rx=14, sw=5, extra=f'style="stroke:{RENK6[i]}"'), rect0(2, 2, 34, 106, RENK6[i], extra='rx="12"')], x, y, rot=a, rx=180, ry=55))
    for i in range(6): s.ekle(soru_kutusu(980, 60 + i * 170, 520, 120))
    s.kaydet(yol("V02"))

def V03():  # ezber çizelgesi: 4 satır (arkadaşlar) × 5 gün, yıldız çıkartmaları
    s = Sahne(W, 900); x0, y0, cw, ch, bas = 80, 60, 250, 190, 190
    veri = [[1, 1, 1, 1, 1], [1, 0, 1, 1, 0], [1, 1, 1, 0, 0], [0, 1, 1, 1, 1]]
    s.ekle(rect(x0, y0, bas + 5 * cw, 4 * ch, "#FFFFFF", sw=3), rect(x0, y0, bas, 4 * ch, "#FFF4D6", sw=3))
    for i, row in enumerate(veri):
        if i: s.ekle(line(x0, y0 + i * ch, x0 + bas + 5 * cw, y0 + i * ch, sw=3))
        for j, v in enumerate(row):
            if v: s.ekle(yildiz5(x0 + bas + j * cw + cw / 2, y0 + i * ch + ch / 2, 60))
    for j in range(6): s.ekle(line(x0 + bas + j * cw, y0, x0 + bas + j * cw, y0 + 4 * ch, sw=3))
    s.kaydet(yol("V03"))

def V04():  # gece dua köşesi: rahle, seccade, tesbih, pencerede hilal
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#EFE6F5"), zemin(W, 720, "#D9C2A0"))
    s.ekle(pencere(1080, 120, 340, 300), p("seccade", 560, 880, h=440), rahle(900, 860, 280), tesbih(300, 760, 70))
    s.kaydet(yol("V04"))

def V05():  # kavram haritası: merkezde boş kutu, 6 kolda simge + boş kutu
    s = Sahne(W, 1000); cx, cy = 800, 500
    s.ekle(soru_kutusu(cx - 160, cy - 70, 320, 140))
    for i in range(6):
        x, y = polar(cx, cy, 390, -90 + i * 60); x = cx + (x - cx) * 1.45
        s.ekle(line(cx + (x - cx) * 0.25, cy + (y - cy) * 0.25, cx + (x - cx) * 0.72, cy + (y - cy) * 0.72, sw=5, color=DIN["koyu"]))
        s.ekle(bos_kutu(x - 150, y - 70, 300, 140, kenar=RENK6[i]), IKON[i](x - 90, y - 5, 0.75))
    s.kaydet(yol("V05"))

def V06():  # tamamlanmış 6 parçalı yapboz (iman bütündür)
    s = Sahne(W, 1000); x0, y0, pw, ph = 290, 150, 340, 340
    for i in range(6):
        r, c = divmod(i, 3); x, y = x0 + c * pw, y0 + r * ph
        s.ekle(rect(x + 4, y + 4, pw - 8, ph - 8, RENK6[i], rx=14, sw=4), IKON[i](x + pw / 2, y + ph / 2, 1.1))
    s.kaydet(yol("V06"))

def V07():  # Mushaf üzerinde tezhipli kitap ayracı, yanında defter ve kalem (ezber)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F4ECDC"), mushaf(560, 820, 380))
    s.ekle(poly([(600, 300), (660, 300), (660, 860), (630, 820), (600, 860)], "#B23A3A"), circle(630, 360, 16, "#E3B23C", sw=2))
    s.ekle(spiral_defter(980, 380, 300, 400), kalem_c(1150, 760, 1380, 560))
    s.kaydet(yol("V07"))

def V08():  # simge grafiği: Amentü'yü ezberleyen öğrenci sayısı, 1-2-3. hafta (yıldız: 2, 5, 8)
    simge_grafigi([(lambda x, y, b: yildiz5(x, y, b * 0.4), n) for n in (2, 5, 8)], yol("V08"), sh=170)

def V09():  # sınıf panosu: 6 boş kart iğnelenmiş, kenarında simgeler
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F7F1E3"))
    s.ekle(rect(250, 80, 1100, 740, "#C99B6A", rx=12, sw=6), rect(280, 110, 1040, 680, "#E0B884", sw=2))
    for i in range(6):
        r, c = divmod(i, 3); x, y = 330 + c * 330, 150 + r * 320
        s.ekle(rect(x, y, 280, 270, "#FFFFFF", sw=3), circle(x + 140, y + 4, 12, RENK6[i], sw=2), IKON[i](x + 140, y + 95, 0.9))
        for k in range(2): s.ekle(line(x + 30, y + 200 + k * 35, x + 250, y + 200 + k * 35, sw=3, color=P["gri"]))
    s.kaydet(yol("V09"))

def V10():  # yatmadan önce dua: gece odası, yatak, rahlede kitap
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#E6E1F2"), zemin(W, 760, "#CDB79A"))
    s.ekle(pencere(260, 140, 320, 280), yatak(950, 860, 700, "#8A6BB8"), mushaf(380, 860, 90))
    s.kaydet(yol("V10"))

def V11():  # sıralama karışık: [camide rahle] [defter-kalem ile ezber] [yıldızlı karne]; doğru 2-1-3
    a = [arka("ap_cami_ic"), ] if False else [parca("ap_cami_ic", 400, 600, yukseklik=600), rahle(400, 590, 220)]
    b = [rect0(0, 0, LW, LH, "#FFF7E8"), spiral_defter(180, 120, 240, 330), kalem_c(470, 430, 640, 260), mushaf(600, 560, 110)]
    c = [rect0(0, 0, LW, LH, "#FFF7E8"), karne(290, 120, 220, 3)]
    panel_sahne(f"{KOD}_V11", OUT, [a, b, c])

def V12():  # "inandım" merkezde kalp, 6 ışın boş kutulara
    s = Sahne(W, 1000); cx, cy = 800, 500
    s.ekle(kalp(cx, cy, 120, "#E98FA0"))
    for i in range(6):
        x, y = polar(cx, cy, 380, -90 + i * 60); x = cx + (x - cx) * 1.5
        s.ekle(ok(cx + (x - cx) * 0.22, cy + (y - cy) * 0.3, cx + (x - cx) * 0.7, cy + (y - cy) * 0.72, sw=6, uc=20, renk=RENK6[i]))
        s.ekle(bos_kutu(x - 140, y - 55, 280, 110, kenar=RENK6[i]))
    s.kaydet(yol("V12"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
