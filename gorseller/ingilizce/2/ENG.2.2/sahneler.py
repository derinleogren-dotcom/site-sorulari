"""ENG.2.2 Sınıf hayatı: sınıf yönergeleri ve dili; sınıf mobilyası, araç-gereç ve cihazlar; renkler.
Çalıştır: python3 -I sahneler.py [V01 V02 ...]"""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
from ilk_ing import *
from vektorkit.nesne import tablet, spiral_defter, ansiklopedi

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "ENG.2.2"
ZEMIN = 885


def oturan_masa(ad, x, boy=COCUK, ic=()):
    """Sağa bakan oturan çocuk + önünde masa. ic: masa üstüne konacak svg listesi üreten fn(mx, my)."""
    my = ZEMIN - boy * 0.47
    o = [kisi(f"{ad}_yan_oturan", x, ZEMIN, boy=boy), ik.masa(x + boy * 0.18, my, boy * 0.6, ZEMIN)]
    for fn in ic: o.append(fn(x + boy * 0.48, my))
    return "".join(o)


def V01():  # Look at the board: öğretmen tahtayı gösteriyor, üç çocuk oturmuş ona bakıyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_k_yan_gosteren", 330, ZEMIN, ayna=True))
    for i, ad in enumerate(["ece", "kerem", "yusuf"]):
        s.ekle(kisi(f"{ad}_yan_oturan", 820 + i * 260, ZEMIN, ayna=True))
    s.ekle(balon(420, 140, 320, 110, 360, 330))
    return s


def _komut(tur):
    LW, LH = 600, 600
    o = [rect(-5, -5, 610, 610, "#F3F7FA", sw=0.01), rect(-5, 540, 610, 70, P["acik_kahve"])]
    if tur == "stand":
        o += [sira_on(380, 545, 240, 130), kisi("kerem_on_duz", 200, 580, boy=380)]
    elif tur == "sit":
        o += [kisi("kerem_yan_oturan", 260, 580, boy=380), ik.masa(330, 400, 200, 580)]
    elif tur == "door":
        o += [kapi(330, 545, 170, 380, acik=True), kisi("ece_yan_duz", 190, 580, boy=380)]
    elif tur == "window":
        o += [pencere(300, 110, 220, 200), kisi("ayse_yan_yukari", 190, 580, boy=380)]
    elif tur == "hand":
        o += [kisi("yusuf_on_gosteren", 300, 580, boy=380)]
    elif tur == "book":
        o += [kisi("ece_yan_oturan", 210, 580, boy=380), ik.masa(280, 400, 230, 580), esya("kitap_acik", 410, 402, 70)]
    return o


def V02():  # yönergeler: kalk, otur, kapıyı aç, pencereye bak/kapat, el kaldır, kitabını aç
    return izgara([_komut(t) for t in ("stand", "sit", "door", "window", "hand", "book")], 3, 600, 600)


def _acik_kapali(acik):
    o = [parca("ap_sinif", 400, 600, yukseklik=600), dolgu(560, 80, 230, 520, "#F6EEDD")]
    o.append(kapi(590, 570, 150, 330, acik=acik))
    o.append(pencere(120, 120, 180, 150, acik=acik))
    return o


def V03():  # karşılaştırma: kapı ve pencere kapalı / ikisi de açık
    return paneller([_acik_kapali(False), _acik_kapali(True)], 800, 600, bant=90)


def V04():  # okul eşyaları ızgarası (8): çanta, kalem, silgi, cetvel, kalemlik, boya kalemi, kitap, defter
    def kut(fn):
        return [rect(-5, -5, 410, 410, "#FFFFFF", sw=0.01), fn()]
    k = [kut(lambda: esya("okul_cantasi", 200, 360, 300)), kut(lambda: esya("kalem", 200, 330, 260)),
         kut(lambda: esya("silgi_kalem", 200, 320, 200)), kut(lambda: esya("cetvel", 200, 260, 80)),
         kut(lambda: esya("kalemlik", 200, 350, 280)), kut(lambda: esya("boya_kalemi", 200, 330, 250)),
         kut(lambda: esya("kitap_acik", 200, 300, 190)), kut(lambda: spiral_defter(90, 90, 220, 260, renk=P["turuncu"]))]
    return izgara(k, 4, 400, 400, bant=80)


def bilgisayar(cx, yb, w):
    h = w * .62
    return (rect(cx - w / 2, yb - h - w * .18, w, h, P["koyu_gri"], rx=10) + rect(cx - w / 2 + 12, yb - h - w * .18 + 12, w - 24, h - 24, "#9FD0EA", rx=4) +
            rect(cx - w * .05, yb - w * .18, w * .1, w * .12, P["gri"]) + rect(cx - w * .25, yb - w * .07, w * .5, w * .07, P["gri"], rx=5))


def projeksiyon(cx, cy, w):
    return (rect(cx - w / 2, cy - w * .2, w, w * .4, "#E6E8EB", rx=14) + circle(cx + w * .25, cy, w * .14, P["koyu_gri"]) +
            circle(cx + w * .25, cy, w * .08, "#9FD0EA") + rect(cx - w * .05, cy - w * .45, w * .1, w * .25, P["gri"]))


def V05():  # sınıf cihazları (6): tahta, bilgisayar, duvar saati, tablet, projeksiyon, hesap makinesi
    def kut(*x): return [rect(-5, -5, 610, 610, "#FFFFFF", sw=0.01)] + list(x)
    k = [kut(tahta(100, 150, 400, 280)), kut(bilgisayar(300, 470, 340)), kut(esya("saat_duvar", 300, 300, 280, capa="merkez")),
         kut(tablet(170, 140, 260, 330)), kut(projeksiyon(300, 320, 320)), kut(esya("hesap_makinesi", 300, 480, 340))]
    return izgara(k, 3, 600, 600)


def V06():  # masa üstü sayma: 3 kalem, 2 kitap, 1 cetvel, 1 çanta (How many…?)
    s = Sahne(W, H); s.ekle(gok(W, H, "#F7F1E6"))
    s.ekle(rect(120, 600, 1360, 50, P["ahsap"], rx=8), rect(170, 650, 40, 240, P["ahsap"]), rect(1390, 650, 40, 240, P["ahsap"]))
    s.ekle(esya("okul_cantasi", 300, 602, 290))
    s.ekle(ansiklopedi(500, 470, 110, 130, renk=P["kirmizi"]), ansiklopedi(630, 470, 110, 130, renk=P["mavi"]))
    for i in range(3): s.ekle(esya("kalem", 860 + i * 90, 600, 200))
    s.ekle(esya("cetvel", 1270, 600, 50))
    return s


RENKLER8 = ["red", "blue", "yellow", "green", "orange", "purple", "pink", "brown"]


def V07():  # renk paleti: 8 boya lekesi, altında bant
    def kut(r): return [rect(-5, -5, 410, 410, "#FFFFFF", sw=0.01), boya_lekesi(200, 200, 150, RENK[r])]
    return izgara([kut(r) for r in RENKLER8], 4, 400, 400, bant=80)


def renkli_balon(x, y, r, renk, ipx, ipy):
    return (path(f"M{f(x)},{f(y+r*1.2)} Q{f((x+ipx)/2+30)},{f((y+ipy)/2)} {f(ipx)},{f(ipy)}", "none", sw=2.5) +
            ellipse(x, y, r, r * 1.2, renk) + poly([(x - 10, y + r * 1.2 + 14), (x + 10, y + r * 1.2 + 14), (x, y + r * 1.2 - 2)], renk, sw=2) +
            ellipse(x - r * .35, y - r * .45, r * .15, r * .25, "#FFFFFF", sw=0.01).replace(f'stroke="{K}"', 'stroke="none" opacity="0.6"'))


def V08():  # Ece'nin elinde 5 balon: kırmızı, mavi, sarı, yeşil, mor (hangi renk yok?)
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    hx, hy = 690, 505
    for i, r in enumerate(["red", "blue", "yellow", "green", "purple"]):
        s.ekle(renkli_balon(520 + i * 95, 170 + (i % 2) * 70, 55, RENK[r], hx, hy))
    s.ekle(kisi("ece_on_gosteren", 800, 890))
    return s


def V09():  # renk grafiği: en sevilen renk (kırmızı 6, mavi 8, yeşil 4, sarı 5, mor 3)
    s = Sahne(W, 1000); deg = [6, 8, 4, 5, 3]; rk = ["red", "blue", "green", "yellow", "purple"]
    gx, gy, gw, gh = 160, 60, 1340, 700
    for i in range(9):
        yy = gy + gh - gh * i / 8; s.ekle(line(gx, yy, gx + gw, yy, sw=1.2, color=P["acik_gri"]))
    bw = gw / len(deg)
    for i, (d, r) in enumerate(zip(deg, rk)):
        bh = gh * d / 8
        s.ekle(rect(gx + i * bw + bw * .22, gy + gh - bh, bw * .56, bh, RENK[r], sw=2.5))
        s.ekle(boya_lekesi(gx + (i + .5) * bw, gy + gh + 110, 60, RENK[r]))
    s.ekle(line(gx, gy, gx, gy + gh, sw=3), line(gx, gy + gh, gx + gw, gy + gh, sw=3))
    return s


def V10():  # eşleştirme: solda nesneler (elma, muz, armut, balık), sağda karışık renk lekeleri
    s = Sahne(W, 1000)
    for i, ad in enumerate(["elma", "muz", "armut", "balik"]):
        y = 130 + i * 230
        s.ekle(rect(150, y - 100, 360, 200, "#FFFFFF", rx=18, sw=2.5), esya(ad, 330, y, 150, capa="merkez"))
        s.ekle(circle(560, y, 14, P["koyu_gri"]))
    for i, r in enumerate(["yellow", "orange", "red", "green"]):
        y = 130 + i * 230
        s.ekle(circle(1040, y, 14, P["koyu_gri"]), rect(1090, y - 100, 360, 200, "#FFFFFF", rx=18, sw=2.5), boya_lekesi(1270, y, 75, RENK[r]))
    return s


def V11():  # Open your books: üç çocuk masada; Ece ve Ayşe'nin kitabı açık, Yusuf'unki kapalı (kim yönergeye uymadı?)
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_e_yan_gosteren", 1450, ZEMIN, ayna=True))
    ac = lambda mx, my: esya("kitap_acik", mx + 40, my + 2, 70)
    kap = lambda mx, my: ansiklopedi(mx - 10, my - 26, 110, 26, renk=P["kirmizi"])
    s.ekle(oturan_masa("ece", 150, ic=[ac]), oturan_masa("ayse", 560, ic=[ac]), oturan_masa("yusuf", 970, ic=[kap]))
    s.ekle(balon(1180, 150, 320, 110, 1400, 330))
    return s


def V12():  # Come in: Kerem açık kapıda, öğretmen içeride ona dönük
    s = Sahne(W, H); s.ekle(gok(W, H, "#F6EEDD"), rect(-5, 860, W + 10, 60, P["acik_kahve"]))
    s.ekle(tahta(900, 180, 560, 330))
    s.ekle(kapi(180, 860, 260, 600, acik=True))
    s.ekle(kisi("kerem_yan_duz", 330, 885))
    s.ekle(kisi("ogrt_k_yan_duz", 760, 885, ayna=True))
    s.ekle(balon(470, 150, 320, 110, 600, 320), balon(40, 150, 280, 100, 300, 470))
    return s


def _defter(adim):
    o = [rect(-5, -5, 810, 610, "#F7F1E6", sw=0.01), rect(-5, 420, 810, 190, P["ahsap"])]
    if adim == 0: o.append(ansiklopedi(260, 300, 280, 120, renk=P["mavi"]))
    elif adim == 1: o += [esya("kitap_acik", 400, 470, 190), esya("kalem", 600, 470, 170)]
    else: o += [esya("okul_cantasi", 400, 470, 330), ansiklopedi(330, 330, 140, 40, renk=P["mavi"])]
    return o


def V13():  # sıralama (karışık): [çantaya kitap] [kapalı kitap masada] [açık kitap + kalem] → doğru 2-3-1
    return paneller([_defter(2), _defter(0), _defter(1)], 800, 600, bant=90)


def V14():  # kuşbakışı sınıf planı: tahta üstte, kapı solda, pencere sağda; renkli eşyalar (Where is the red bag?)
    s = Sahne(W, 1100)
    s.ekle(rect(200, 60, 1200, 980, "#FBF6EC", sw=3))
    s.ekle(rect(560, 75, 480, 40, "#3F6E4E", sw=2.5))                            # tahta
    s.ekle(rect(700, 170, 200, 90, P["ahsap"], rx=8))                            # öğretmen masası
    s.ekle(rect(188, 820, 24, 160, P["kahve"]), rect(1388, 300, 24, 400, "#BFDCEF"))  # kapı, pencere
    for r in range(3):
        for c in range(2):
            x = 380 + c * 520; y = 380 + r * 210
            s.ekle(rect(x, y, 320, 70, P["ahsap"], rx=8))
            for k in range(2): s.ekle(rect(x + 50 + k * 170, y + 90, 60, 50, P["acik_gri"], rx=8, sw=2.5))
    s.ekle(rect(410, 400, 70, 40, RENK["red"], rx=10))                           # kırmızı çanta 1. sıra sol
    s.ekle(circle(1300, 950, 38, RENK["blue"]))                                  # mavi top sağ arka köşe
    s.ekle(circle(270, 780, 34, RENK["green"]))                                  # yeşil çöp kutusu kapının yanında
    s.ekle(rect(1110, 680, 60, 50, RENK["yellow"], rx=8, sw=2.5))                # sarı sandalye
    s.ekle(rect(930, 200, 50, 30, RENK["purple"], rx=6))                         # mor kitap öğretmen masasında
    return s


def V15():  # Ece masada resim yapıyor; masada 4 mum boya; kâğıtta güneş ve ağaç
    s = Sahne(W, H); s.ekle(gok(W, H, "#F7F1E6"), rect(-5, 860, W + 10, 60, P["acik_kahve"]))
    s.ekle(pencere(1150, 120, 260, 220))
    boy = 620; my = ZEMIN - boy * 0.47
    s.ekle(kisi("ece_yan_oturan", 420, ZEMIN, boy=boy))
    s.ekle(ik.masa(530, my, 900, ZEMIN))
    s.ekle(poly([(760, my - 300), (1080, my - 300), (1110, my), (730, my)], P["ahsap"]))          # eğik çizim altlığı
    s.ekle(rect(775, my - 285, 290, 270, "#FFFFFF", sw=2.5))
    s.ekle(rect(775, my - 70, 290, 55, "#BFE3A8", sw=0.01))
    s.ekle(grup([circle(0, 0, 32, RENK["yellow"], sw=2), rect(150, 50, 20, 100, RENK["brown"], sw=2), circle(160, 30, 48, RENK["green"], sw=2)], 840, my - 230))
    for i, r in enumerate(["red", "blue", "yellow", "green"]):
        s.ekle(mum_boya(1160 + i * 55, my, 150, RENK[r], aci=-90))
    return s


def V16():  # kalem kutusu sayma: 3 kırmızı, 2 mavi, 4 sarı, 1 yeşil mum boya
    s = Sahne(W, 900)
    s.ekle(rect(150, 120, 1300, 660, "#FFFFFF", rx=24, sw=3), rect(150, 120, 1300, 90, P["acik_mavi"], rx=24, sw=3))
    say = [("red", 3), ("blue", 2), ("yellow", 4), ("green", 1)]; k = 0
    for r, n in say:
        for j in range(n):
            s.ekle(mum_boya(230 + k * 118, 740, 480, RENK[r], aci=-90)); k += 1
    return s


if __name__ == "__main__":
    calistir_hepsi(globals(), OUT, KOD, sys.argv)
