"""E4.3 Cartoon Characters (2018 programı): yetenek bildirme (can/can't: swim, ride a bike, play the piano, climb a tree, jump, fly, catch, carry),
sahiplik (This is his/her guitar, Whose bike is this?).
Çizgi film kahramanları kodla çizildi (robot, pelerinli kahraman, canavar); gerçek bir çizgi filme benzemez.
Çalıştır: python3 -I sahneler.py [V01 V02 ...]"""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
from ilk_ing import *
from vektorkit.gok import gunes

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "E4.3"
ZEMIN = 885


def yetenek(ad, cx, cy, b):
    """Yetenek ikonu (yazısız)."""
    if ad == "bisiklet": return esya("bisiklet", cx, cy, b * .8, capa="merkez")
    if ad == "piyano": return piyano(cx, cy + b * .35, b * .95)
    if ad == "yuzme": return yuzme_ikon(cx, cy, b)
    if ad == "agac": return mevsim_agaci(cx, cy + b * .48, b * .95, "yaz")
    if ad == "gitar": return esya("gitar", cx, cy, b * .95, capa="merkez")
    if ad == "satranc": return esya("satranc", cx, cy, b * .7, capa="merkez")
    if ad == "zipla": return esya("ip_atlama", cx, cy, b * .8, capa="merkez")
    if ad == "top": return esya("futbol_topu", cx, cy, b * .75, capa="merkez")
    if ad == "kitap": return esya("kitap_acik", cx, cy, b * .65, capa="merkez")
    if ad == "ucmak": return path(f"M{f(cx-b*.45)},{f(cy)} Q{f(cx-b*.2)},{f(cy-b*.45)} {f(cx)},{f(cy-b*.05)} Q{f(cx+b*.2)},{f(cy-b*.45)} {f(cx+b*.45)},{f(cy)} Q{f(cx+b*.2)},{f(cy-b*.15)} {f(cx)},{f(cy+b*.1)} Q{f(cx-b*.2)},{f(cy-b*.15)} {f(cx-b*.45)},{f(cy)} Z", "#BFDCEF")
    return ""


def V01():  # yetenek kartları (8): bisiklet, piyano, yüzme, ağaca tırmanma, gitar, satranç, ip atlama, top
    ad = ["bisiklet", "piyano", "yuzme", "agac", "gitar", "satranc", "zipla", "top"]
    return izgara([[rect(-5, -5, 410, 410, "#FFFFFF", sw=0.01), yetenek(a, 200, 200, 290)] for a in ad], 4, 400, 400, bant=80)


def V02():  # can/can't tablosu: Ece, Kerem, Ayşe, Yusuf × yüzme, bisiklet, piyano, ağaca tırmanma
    s = Sahne(W, 1100); x0, y0, cw, ch = 100, 40, 280, 205
    ys = ["yuzme", "bisiklet", "piyano", "agac"]
    ver = {"ece": [1, 1, 0, 0], "kerem": [1, 0, 0, 1], "ayse": [0, 1, 1, 0], "yusuf": [1, 1, 1, 1]}
    for c, a in enumerate(ys): s.ekle(rect(x0 + (c + 1) * cw, y0, cw, ch, P["acik_mavi"], sw=2.5), yetenek(a, x0 + (c + 1.5) * cw, y0 + ch / 2, 160))
    for r, (k, v) in enumerate(ver.items()):
        y = y0 + (r + 1) * ch
        s.ekle(rect(x0, y, cw, ch, "#FFF8E6", sw=2.5), portre(k, x0 + cw / 2, y + ch / 2, 80))
        for c, d in enumerate(v):
            s.ekle(rect(x0 + (c + 1) * cw, y, cw, ch, "#FFFFFF", sw=2.5), tik(x0 + (c + 1.5) * cw, y + ch / 2, 70) if d else carpi(x0 + (c + 1.5) * cw, y + ch / 2, 60))
    return s


def V03():  # üç robot: A tekerlekli (zıplayamaz), B pervaneli (uçar), C uzun kollu bacaklı (taşır, tırmanır); her birinin yanında koli
    s = Sahne(W, 900); s.ekle(gok(W, 900, "#F3F7FA"), rect(-5, 800, W + 10, 120, P["yer_gri"]))
    s.ekle(robot(300, 800, 420, "#9FB4C8", tekerlek=True), robot(800, 800, 420, "#F2B880", tekerlek=False, pervane=True), robot(1300, 800, 420, "#A8D5A2", tekerlek=False, kol_uzun=True))
    s.ekle(esya("koli", 1440, 800, 110))
    for x in (300, 800, 1300): bant(s, x - 110, 40, 220, 70)
    return s


def V04():  # pelerinli kahraman şehrin üstünde uçuyor; aşağıda Kerem ve Ece bakıyor
    s = Sahne(W, H); s.ekle(arka("ap_sehir"))
    s.ekle(pelerinli(980, 330, 330, ucuyor=True))
    s.ekle(kisi("kerem_yan_yukari", 420, 890), kisi("ece_yan_yukari", 600, 890))
    s.ekle(balon(160, 120, 340, 110, 420, 470))
    return s


def V05():  # parkta kimin neyi: Kerem-bisiklet, Ece-gitar, Ayşe-top, Yusuf-uçurtma; eşyalar sahiplerinin yanında
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    for i, (ad, e, h) in enumerate([("kerem", "bisiklet", 230), ("ece", "gitar", 220), ("ayse", "futbol_topu", 80), ("yusuf", "ucurtma", 160)]):
        x = 220 + i * 380; s.ekle(kisi(f"{ad}_on_duz", x, 890), esya(e, x + 150, 890, h))
    return s


def V06():  # eşleştirme: üstte 4 portre, altta karışık 4 eşya (kamera, gitar, satranç, bisiklet)
    s = Sahne(W, 900)
    for i, ad in enumerate(COCUKLAR):
        x = 230 + i * 380; s.ekle(portre(ad, x, 150, 110), circle(x, 300, 14, P["koyu_gri"]))
    for i, e in enumerate(["kamera", "satranc", "bisiklet", "gitar"]):
        x = 230 + i * 380; s.ekle(circle(x, 560, 14, P["koyu_gri"]), rect(x - 160, 600, 320, 260, "#FFFFFF", rx=18, sw=2.5), esya(e, x, 730, 180, capa="merkez"))
    return s


def V07():  # kayıp eşya kutusu: kutuda gitar, kamera, top, kitap; Ayşe kutuya bakıyor, öğretmen yanında
    s = Sahne(W, H); s.ekle(gok(W, H, "#F6EEDD"), rect(-5, 860, W + 10, 60, P["acik_kahve"]))
    s.ekle(esya("gitar", 650, 700, 330), esya("kamera", 820, 690, 120), esya("futbol_topu", 930, 700, 110), esya("kitap_acik", 560, 730, 80))
    s.ekle(rect(480, 690, 560, 195, P["mantar"], rx=8))
    s.ekle(kisi("ayse_yan_egilmis", 330, ZEMIN), kisi("ogrt_k_yan_gosteren", 1250, ZEMIN, ayna=True))
    s.ekle(balon(1050, 150, 320, 110, 1240, 330))
    return s


def V08():  # Kerem'in odası: rafta satranç ve kamera, köşede gitar, yerde top, duvarda uçurtma
    s = Sahne(W, H); s.ekle(gok(W, H, "#EAF2F8"), rect(-5, 820, W + 10, 100, P["acik_kahve"]))
    s.ekle(rect(200, 330, 520, 20, P["kahve"]), esya("satranc", 340, 332, 110), esya("kamera", 590, 332, 110))
    s.ekle(esya("gitar", 900, 860, 260), esya("futbol_topu", 1100, 860, 110), esya("ucurtma", 1350, 360, 230), yatak(160, 860, 520))
    s.ekle(kisi("kerem_on_gosteren", 1350, 890))
    return s


def V09():  # grafik: kaç öğrenci ne yapabilir (yüzme 12, bisiklet 18, piyano 5, satranç 9)
    s = Sahne(W, 1000); deg = [12, 18, 5, 9]; ys = ["yuzme", "bisiklet", "piyano", "satranc"]
    gx, gy, gw, gh = 160, 40, 1360, 700
    for i in range(11): s.ekle(line(gx, gy + gh - gh * i / 10, gx + gw, gy + gh - gh * i / 10, sw=1.2, color=P["acik_gri"]))
    bw = gw / 4
    for i, (d, a) in enumerate(zip(deg, ys)):
        bh = gh * d / 20
        s.ekle(rect(gx + i * bw + bw * .28, gy + gh - bh, bw * .44, bh, P["turuncu"], sw=2.5), yetenek(a, gx + (i + .5) * bw, gy + gh + 130, 180))
    s.ekle(line(gx, gy, gx, gy + gh, sw=3), line(gx, gy + gh, gx + gw, gy + gh, sw=3))
    return s


def kanatli(cx, yb, h):
    kan = (path(f"M{f(cx-h*.25)},{f(yb-h*.65)} Q{f(cx-h*.75)},{f(yb-h*1.05)} {f(cx-h*.6)},{f(yb-h*.45)} Z", "#FFFFFF") +
           path(f"M{f(cx+h*.25)},{f(yb-h*.65)} Q{f(cx+h*.75)},{f(yb-h*1.05)} {f(cx+h*.6)},{f(yb-h*.45)} Z", "#FFFFFF"))
    return kan + canavar(cx, yb, h, "#F4B6C2", goz=2, kol=2, bacak=2)


def yuzgecli(cx, yb, h):
    ust = poly([(cx - h * .05, yb - h * .9), (cx + h * .12, yb - h * 1.05), (cx + h * .15, yb - h * .88)], "#4FA3B5")
    o = canavar(cx, yb, h, "#7FC8C0", goz=2, kol=2, bacak=0)
    kuyruk = poly([(cx - h * .1, yb - h * .3), (cx + h * .1, yb - h * .3), (cx + h * .25, yb - h * .05), (cx - h * .25, yb - h * .05)], "#4FA3B5")
    return ust + kuyruk + o


def V10():  # karşılaştırma: kanatlı canavar (uçabilir, yüzemez) / yüzgeçli canavar (yüzebilir, yürüyemez); zeminler çimen ve deniz
    a = [gok(800, 600, "#E3F1F8"), rect(-5, 520, 810, 90, P["cimen"]), kanatli(400, 540, 400)]
    b = [gok(800, 600, "#E3F1F8"), rect(-5, 300, 810, 310, P["deniz"]), yuzgecli(400, 560, 380)]
    return paneller([a, b], 800, 600, bant=90)


def V11():  # yetenek gösterisi: sahnede Ece gitarla, Yusuf piyanoda; seyircide Kerem ve Ayşe arkadan
    s = Sahne(W, H); s.ekle(rect(-5, -5, W + 10, H + 10, "#F7EFE3", sw=0.01), esya("sahne_konferans", 800, 760, 760))
    s.ekle(kisi("ece_on_duz", 560, 620, boy=280), esya("gitar", 620, 590, 160))
    s.ekle(piyano(1000, 620, 240))
    s.ekle(kisi("kerem_arka", 330, 900, boy=360), kisi("ayse_arka", 1300, 900, boy=360))
    return s


def V12():  # düşünce balonları: Kerem (piyano + çarpı), Ece (yüzme + tik), Ayşe (bisiklet + tik), Yusuf (ağaç + çarpı)
    s = Sahne(W, H); s.ekle(gok(W, H, "#F4F7FA"), rect(-5, 860, W + 10, 60, P["yer_gri"]))
    for i, (ad, a, ok) in enumerate([("kerem", "piyano", 0), ("ece", "yuzme", 1), ("ayse", "bisiklet", 1), ("yusuf", "agac", 0)]):
        x = 230 + i * 380; s.ekle(kisi(f"{ad}_on_duz", x, 885, boy=470))
        ic = yetenek(a, x - 30, 160, 130) + (tik(x + 80, 175, 50) if ok else carpi(x + 80, 175, 45))
        s.ekle(ik.dusunce_balonu(x - 160, 50, 320, 230, x + 10, 370, ic))
    return s


def V13():  # çizgi film kahramanı kartları: robot, pelerinli kahraman, kanatlı canavar; yetenek ikonları tik/çarpı ile
    s = Sahne(W, 1000)
    kart = [(lambda x, y: robot(x, y, 300, "#9FB4C8", tekerlek=False, kol_uzun=True), [("agac", 1), ("ucmak", 0)]),
            (lambda x, y: pelerinli(x, y, 300), [("ucmak", 1), ("yuzme", 1)]),
            (lambda x, y: kanatli(x, y, 280), [("ucmak", 1), ("piyano", 0)])]
    for i, (fn, ys) in enumerate(kart):
        x = 40 + i * 520
        s.ekle(rect(x, 30, 500, 940, "#FFFFFF", rx=20, sw=3), rect(x + 40, 60, 420, 80, P["acik_gri"], rx=10, sw=1)); s.etiket_bandi(x + 40, 60, 420, 80)
        s.ekle(fn(x + 250, 520))
        for j, (a, ok) in enumerate(ys):
            y = 640 + j * 160
            s.ekle(rect(x + 40, y, 420, 140, "#F7FAFC", rx=12, sw=2), yetenek(a, x + 140, y + 70, 110), tik(x + 360, y + 70, 60) if ok else carpi(x + 360, y + 70, 55))
    return s


if __name__ == "__main__":
    calistir_hepsi(globals(), OUT, KOD, sys.argv)
