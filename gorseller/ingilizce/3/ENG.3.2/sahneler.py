"""ENG.3.2 Sınıf hayatı: sınıf yönergeleri ve dili; sınıf eşyaları ve cihazlar; okul dersleri; yılın mevsimleri.
Çalıştır: python3 -I sahneler.py [V01 V02 ...]"""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
from ilk_ing import *
from vektorkit.gok import gunes
from vektorkit.nesne import spiral_defter, ansiklopedi

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "ENG.3.2"
ZEMIN = 885
MR = {"kis": "#CFE3F5", "ilkbahar": "#D5EDC6", "yaz": "#FCE3A6", "sonbahar": "#F6CFA8"}

# ders ikonları: matematik abaküs, fen mikroskop, müzik gitar, resim palet, beden eğitimi top, Türkçe kitap, İngilizce GBR bayrağı, hayat bilgisi küre
DERS = {"mat": "abakus", "fen": "mikroskop", "muzik": "gitar", "resim": "boya_paleti", "beden": "futbol_topu", "turkce": "kitap_acik",
        "ing": "GBR", "hayat": "dunya_kure"}


def ders_ikon(d, cx, cy, b):
    if d == "ing": return bayrak("GBR", cx - b * .45, cy - b * .22, b * .9)
    return ikon(DERS[d], cx, cy, b)


def V01():  # haftalık ders programı: 5 gün × 4 ders, hücrede ders ikonu; gün ve saat başlıkları boş
    s = Sahne(W, 1100); x0, y0, cw, ch = 60, 40, 296, 240
    prog = [["mat", "turkce", "ing", "beden"], ["fen", "mat", "resim", "turkce"], ["ing", "muzik", "mat", "hayat"],
            ["turkce", "fen", "beden", "ing"], ["mat", "resim", "muzik", "turkce"]]
    for c in range(5):
        x = x0 + c * (cw + 4)
        s.ekle(rect(x, y0, cw, 90, P["acik_mavi"], rx=10, sw=2.5)); s.etiket_bandi(x, y0, cw, 90)
        for r in range(4):
            y = y0 + 100 + r * ch
            s.ekle(rect(x, y, cw, ch - 8, "#FFFFFF", rx=10, sw=2.5), ders_ikon(prog[c][r], x + cw / 2, y + ch / 2 - 4, 150))
    return s


def V02():  # ders kartları (8)
    def kut(d): return [rect(-5, -5, 410, 410, "#FFFFFF", sw=0.01), ders_ikon(d, 200, 200, 280)]
    return izgara([kut(d) for d in ("mat", "fen", "muzik", "resim", "beden", "turkce", "ing", "hayat")], 4, 400, 400, bant=80)


def V03():  # müzik dersi: erkek öğretmen oturmuş, kucağında gitar; çocuklar oturmuş dinliyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_e_yan_oturan", 380, ZEMIN), esya("gitar", 520, 760, 300, capa="merkez", aci=-35) if False else esya("gitar", 500, 700, 330))
    for i, ad in enumerate(["ece", "yusuf", "ayse"]):
        s.ekle(kisi(f"{ad}_yan_oturan", 900 + i * 240, ZEMIN, ayna=True))
    return s


def V04():  # beden eğitimi: bahçede Kerem top sürüyor, Ayşe ip atlıyor (ip yanında), öğretmen
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("kerem_yan_yuruyen", 450, 895), esya("futbol_topu", 590, 885, 70))
    s.ekle(kisi("ayse_on_duz", 900, 895), esya("ip_atlama", 1010, 890, 100))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1350, 890, ayna=True))
    return s


def V05():  # fen dersi: laboratuvarda Ayşe mikroskoba eğilmiş, öğretmen yanında
    s = Sahne(W, H); s.ekle(arka("ap_lab"))
    s.ekle(esya("mikroskop", 760, 620, 190), kisi("ayse_yan_egilmis", 600, ZEMIN), kisi("ogrt_k_yan_duz", 1050, ZEMIN, ayna=True))
    return s


def V06():  # resim dersi: Ece şövale önünde, elinde palet hizasında; Yusuf masada boyuyor
    s = Sahne(W, H); s.ekle(gok(W, H, "#F7F1E6"), rect(-5, 860, W + 10, 60, P["acik_kahve"]))
    s.ekle(esya("tuval_sovale", 650, 885, 520), kisi("ece_yan_duz", 420, ZEMIN), esya("boya_paleti", 520, 640, 110))
    s.ekle(kisi("yusuf_yan_oturan", 1050, ZEMIN), ik.masa(1130, 690, 300, ZEMIN), esya("boya_kalemi", 1300, 692, 110))
    return s


def kardan_adam(cx, yb, h):
    return (circle(cx, yb - h * .25, h * .25, "#FFFFFF") + circle(cx, yb - h * .65, h * .18, "#FFFFFF") +
            circle(cx - h * .06, yb - h * .7, 5, K) + circle(cx + h * .06, yb - h * .7, 5, K) +
            poly([(cx, yb - h * .66), (cx, yb - h * .62), (cx + h * .14, yb - h * .64)], P["turuncu"], sw=2) +
            kiyafet("atki", cx, yb - h * .42, h * .3) + kiyafet("bere", cx, yb - h * .86, h * .28))


def _mevsim(m):
    o = [mevsim_zemin(800, 600, m)]
    if m == "kis": o += [hava("karli", 650, 110, 160), mevsim_agaci(160, 490, 360, m), kardan_adam(470, 520, 300)]
    elif m == "ilkbahar": o += [mevsim_agaci(170, 490, 380, m), kisi("kerem_yan_duz", 450, 540, boy=330), esya("ucurtma", 640, 220, 170)]
    elif m == "yaz": o = [gok(800, 600, "#D6EEFA"), rect(-5, 330, 810, 150, P["deniz"]), rect(-5, 470, 810, 140, P["kum"]), gunes(650, 110, 60),
                          kisi("ayse_on_duz", 300, 570, boy=330), kiyafet("semsiye", 560, 410, 260, P["kirmizi"])]
    else: o += [mevsim_agaci(200, 490, 380, m), kisi("yusuf_yan_yuruyen", 520, 540, boy=330), hava("ruzgarli", 640, 130, 150)]
    return o


def V07():  # dört mevsim: kış (kardan adam), ilkbahar (uçurtma), yaz (deniz, şemsiye), sonbahar (rüzgâr, yaprak)
    return izgara([_mevsim(m) for m in ("ilkbahar", "kis", "sonbahar", "yaz")], 2, 800, 600, bant=80)


def V08():  # sevilen ders: 4 çocuk, düşünce balonunda ders ikonu
    s = Sahne(W, H); s.ekle(gok(W, H, "#F4F7FA"), rect(-5, 860, W + 10, 60, P["yer_gri"]))
    for i, (ad, d) in enumerate([("ece", "resim"), ("kerem", "beden"), ("ayse", "fen"), ("yusuf", "muzik")]):
        x = 230 + i * 380; s.ekle(kisi(f"{ad}_on_duz", x, 885, boy=480))
        s.ekle(ik.dusunce_balonu(x - 150, 50, 300, 230, x + 10, 370, ders_ikon(d, x, 165, 140)))
    return s


def V09():  # sınıf eşyalarının yeri: duvarda saat ve harita yerine pano, öğretmen masasında bilgisayar, kapının yanında çöp kutusu
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(esya("saat_duvar", 1180, 110, 120, capa="merkez"))
    s.ekle(esya("pano_bos", 1400, 430, 230))
    s.ekle(rect(150, 610, 200, 120, P["koyu_gri"], rx=8), rect(162, 622, 176, 96, "#9FD0EA", rx=4), rect(235, 730, 30, 20, P["gri"]))
    s.ekle(cop_kutusu(1500, 880, 130), esya("okul_cantasi", 820, 880, 150))
    return s


def _yonerge(t):
    o = [parca("ap_sinif", 400, 600, yukseklik=600)]
    if t == "sira":
        for i, ad in enumerate(["ece", "kerem", "ayse", "yusuf"]): o.append(kisi(f"{ad}_yan_duz", 220 + i * 120, 595, boy=300))
    elif t == "ikili":
        o += [kisi("ece_yan_oturan", 240, 595, boy=300), kisi("ayse_yan_oturan", 560, 595, boy=300, ayna=True), ik.masa(320, 455, 160, 595)]
    elif t == "el":
        o += [kisi("kerem_yan_oturan", 230, 595, boy=300), kisi("yusuf_on_gosteren", 520, 595, boy=300)]
    else:
        o += [kisi("ogrt_k_yan_gosteren", 200, 595, boy=400), kisi("ece_yan_oturan", 500, 595, boy=300, ayna=True), kisi("kerem_yan_oturan", 680, 595, boy=300, ayna=True)]
    return o


def V10():  # yönergeler: sıraya girin, ikili çalışın, parmak kaldır, dinleyin
    return izgara([_yonerge(t) for t in ("ikili", "sira", "dinle", "el")], 2, 800, 600, bant=80)


def _rutin(a):
    o = [parca("ap_sinif", 400, 600, yukseklik=600)]
    if a == 0: o += [kisi("kerem_yan_yuruyen", 400, 595, boy=320)]
    elif a == 1: o += [kisi("kerem_yan_egilmis", 330, 595, boy=320), esya("okul_cantasi", 470, 595, 110)]
    elif a == 2: o += [kisi("kerem_yan_oturan", 330, 595, boy=320), ik.masa(400, 445, 220, 595), ansiklopedi(450, 405, 110, 40, renk=P["mavi"])]
    else: o += [kisi("kerem_yan_oturan", 330, 595, boy=320), ik.masa(400, 445, 220, 595), esya("kitap_acik", 520, 447, 60)]
    return o


def V11():  # sınıf rutini (karışık): [kitabı açık] [sınıfa giriyor] [masada kapalı kitap] [çantayı koyuyor] → doğru 2-4-3-1
    return paneller([_rutin(a) for a in (3, 0, 2, 1)], 800, 600, bant=90)


def V12():  # grafik: en sevilen ders (beden 9, resim 6, mat 5, müzik 7, ing 4)
    s = Sahne(W, 1000); deg = [9, 6, 5, 7, 4]; ds = ["beden", "resim", "mat", "muzik", "ing"]
    gx, gy, gw, gh = 160, 40, 1360, 700
    for i in range(11): s.ekle(line(gx, gy + gh - gh * i / 10, gx + gw, gy + gh - gh * i / 10, sw=1.2, color=P["acik_gri"]))
    bw = gw / 5
    for i, (d, n) in enumerate(zip(ds, deg)):
        bh = gh * n / 10
        s.ekle(rect(gx + i * bw + bw * .25, gy + gh - bh, bw * .5, bh, P["mavi"], sw=2.5), ders_ikon(n and d, gx + (i + .5) * bw, gy + gh + 120, 150))
    s.ekle(line(gx, gy, gx, gy + gh, sw=3), line(gx, gy + gh, gx + gw, gy + gh, sw=3))
    return s


def V13():  # eşleştirme: mevsim ağaçları ↔ karışık kıyafet/eşya (bere, güneş gözlüğü, şemsiye, uçurtma)
    s = Sahne(W, 1000)
    for i, m in enumerate(["kis", "yaz", "sonbahar", "ilkbahar"]):
        y = 130 + i * 240
        s.ekle(rect(170, y - 105, 320, 210, MR[m], rx=18, sw=2.5), mevsim_agaci(330, y + 95, 190, m), circle(540, y, 14, P["koyu_gri"]))
    for i, fn in enumerate([lambda y: kiyafet("semsiye", 1270, y + 10, 170), lambda y: esya("ucurtma", 1270, y, 160, capa="merkez"),
                            lambda y: kiyafet("bere", 1270, y, 150), lambda y: kiyafet("gunes_gozlugu", 1270, y, 170)]):
        y = 130 + i * 240
        s.ekle(circle(1060, y, 14, P["koyu_gri"]), rect(1110, y - 105, 320, 210, "#FFFFFF", rx=18, sw=2.5), fn(y))
    return s


def _canta(eksik):
    o = [rect(-5, -5, 810, 610, "#FFFFFF", sw=0.01), rect(60, 470, 680, 30, P["ahsap"], rx=6)]
    es = [lambda: esya("kitap_acik", 150, 470, 110), lambda: spiral_defter(240, 330, 110, 140, renk=P["turuncu"]),
          lambda: esya("kalemlik", 450, 470, 120), lambda: esya("su_matarasi", 560, 470, 180), lambda: esya("beslenme_cantasi", 680, 470, 120),
          lambda: esya("cetvel", 400, 540, 40)]
    for i, fn in enumerate(es):
        if i != eksik: o.append(fn())
    return o


def V14():  # karşılaştırma: Kerem'in masası önce/sonra; ikinci resimde su matarası yok (What's missing?)
    return paneller([_canta(None), _canta(3)], 800, 600, bant=90)


def V15():  # günlük ders saatleri: 4 satır, solda rakamsız saat (9, 10, 11, 1), sağda ders ikonu
    s = Sahne(W, 1100)
    for i, (sa, d) in enumerate([(9, "mat"), (10, "fen"), (11, "muzik"), (13, "beden")]):
        y = 40 + i * 260
        s.ekle(rect(200, y, 1200, 230, "#FFFFFF", rx=18, sw=2.5), saat(360, y + 115, 95, sa, 0), ders_ikon(d, 1150, y + 115, 170))
        s.ekle(rect(520, y + 70, 420, 90, "#F2F4F6", rx=10, sw=1.5)); s.etiket_bandi(520, y + 70, 420, 90)
    return s


def V16():  # mevsim çarkı: 12 dilim (mevsim renkli, boş ay etiketi), içte mevsim ağaçları
    s = Sahne(W, 1200); cx, cy, R = 800, 600, 540
    ay_m = ["kis", "kis", "ilkbahar", "ilkbahar", "ilkbahar", "yaz", "yaz", "yaz", "sonbahar", "sonbahar", "sonbahar", "kis"]
    for i in range(12):
        a0 = -90 + i * 30 - 15; a1 = a0 + 30
        p0 = polar(cx, cy, R, a0); p1 = polar(cx, cy, R, a1); q0 = polar(cx, cy, R * .62, a0); q1 = polar(cx, cy, R * .62, a1)
        s.ekle(path(f"M{f(q0[0])},{f(q0[1])} L{f(p0[0])},{f(p0[1])} A{R},{R} 0 0 1 {f(p1[0])},{f(p1[1])} L{f(q1[0])},{f(q1[1])} A{R*.62},{R*.62} 0 0 0 {f(q0[0])},{f(q0[1])} Z", MR[ay_m[i]]))
        bx, by = polar(cx, cy, R * .81, a0 + 15)
        s.ekle(rect(bx - 70, by - 26, 140, 52, "#FFFFFF", rx=10, sw=2)); s.etiket_bandi(bx - 70, by - 26, 140, 52)
    s.ekle(circle(cx, cy, R * .62, "#FFFFFF"))
    for m, a in (("kis", -90), ("ilkbahar", 0), ("yaz", 90), ("sonbahar", 180)):
        x, y = polar(cx, cy, R * .36, a - 30 + 30)
        s.ekle(mevsim_agaci(x, y + 80, 170, m))
    return s


if __name__ == "__main__":
    calistir_hepsi(globals(), OUT, KOD, sys.argv)
