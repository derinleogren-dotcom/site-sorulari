"""ENG.2.3 Kişisel yaşam: vücudun temel bölümleri, fiziksel özellikler, kıyafetler, haftanın günleri, yaş ve doğum günü.
Çalıştır: python3 -I sahneler.py [V01 V02 ...]"""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
from ilk_ing import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "ENG.2.3"
ZEMIN = 885


def _bv(cx, yb, B, rx, ry):   # on_duz figüründe oransal nokta → sahne
    return cx + rx * B, yb - ry * B


def V01():  # vücut bölümleri: Kerem tam boy; saç, kol, el, bacak, ayak, baş için oklu boş bantlar
    s = Sahne(W, 1000); cx, yb, B = 800, 970, 900
    s.ekle(kisi("kerem_on_duz", cx, yb, boy=B))
    hedef = [("sol", .957, -.02), ("sol", .5, -.14), ("sol", .22, -.04), ("sag", .36, .146), ("sag", .043, .085), ("sag", .84, .085)]
    sol_y = [120, 420, 700]; sag_y = [600, 880, 220]
    si = sa = 0
    for yan, ry, rx in hedef:
        tx, ty = _bv(cx, yb, B, rx, ry)
        if yan == "sol":
            by = sol_y[si]; si += 1; bant(s, 120, by - 40, 280, 80); s.ekle(isaret_ok(400, by, tx - 10, ty))
        else:
            by = sag_y[sa]; sa += 1; bant(s, 1200, by - 40, 280, 80); s.ekle(isaret_ok(1200, by, tx + 10, ty))
    return s


def V02():  # yüz yakın plan: göz, kulak, burun, ağız, saç için oklu boş bantlar
    s = Sahne(W, 1000); cx, yb, B = 800, 2712, 2600
    s.ekle(kirp("yz", 0, 0, W, 1000, kisi("kerem_on_duz", cx, yb, boy=B)))
    pts = {"sac": (800, 260), "goz": (911, 531), "kulak": (530, 575), "burun": (800, 610), "agiz": (800, 692)}
    yer = {"sac": (1220, 150, "sag"), "goz": (1220, 450, "sag"), "agiz": (1220, 760, "sag"), "kulak": (100, 450, "sol"), "burun": (100, 760, "sol")}
    for k, (bx, by, yan) in yer.items():
        tx, ty = pts[k]
        bant(s, bx, by - 40, 280, 80)
        s.ekle(isaret_ok(bx if yan == "sag" else bx + 280, by, tx + (14 if yan == "sag" else -14), ty))
    return s


def _boy_panel(tur):
    o = [rect(-5, -5, 810, 610, "#EEF5FA", sw=0.01), rect(-5, 540, 810, 70, P["cimen"])]
    if tur == "uzun_kisa":
        o += [kisi("ogrt_e_on_duz", 260, 580, boy=480), kisi("yusuf_on_duz", 560, 580, boy=280)]
    elif tur == "buyuk_kucuk":
        o += [esya("kopek", 270, 570, 300), esya("kedi", 580, 570, 140)]
    elif tur == "uzun_sac":
        o += [kisi("ayse_on_duz", 260, 580, boy=380), kisi("ece_on_duz", 540, 580, boy=380)]
    else:
        o += [kisi("dede_on_duz", 270, 580, boy=440), kisi("kerem_on_duz", 540, 580, boy=300)]
    return o


def V03():  # fiziksel özellik karşılaştırma: uzun-kısa boy (öğretmen/Yusuf), büyük-küçük (köpek/kedi), dede-Kerem, Ayşe-Ece
    return izgara([_boy_panel(t) for t in ("uzun_kisa", "buyuk_kucuk", "dede", "uzun_sac")], 2, 800, 600, bant=80)


KIY8 = [("tisort", None), ("pantolon", None), ("elbise", None), ("etek", None), ("ayakkabi", None), ("sapka", None), ("corap", None), ("kazak", None)]


def V04():  # kıyafet kartları (8)
    def kut(ad, r): return [rect(-5, -5, 410, 410, "#FFFFFF", sw=0.01), kiyafet(ad, 200, 200, 300, r)]
    return izgara([kut(a, r) for a, r in KIY8], 4, 400, 400, bant=80)


def V05():  # kadro yan yana: kim ne giyiyor (pembe elbise, mavi tişört, yeşil hırka-kahve etek, kırmızı kazak)
    s = Sahne(W, H); s.ekle(gok(W, H, "#F4F7FA"), rect(-5, 860, W + 10, 60, P["yer_gri"]))
    for i, ad in enumerate(["kerem", "ayse", "yusuf", "ece"]):
        x = 260 + i * 360; s.ekle(kisi(f"{ad}_on_duz", x, 880, boy=560))
        bant(s, x - 110, 150, 220, 70)
    return s


def V06():  # elbise dolabı: askıda 2 tişört (mavi, sarı), 1 elbise, 1 mont; rafta 3 şapka; altta 2 çift ayakkabı
    s = Sahne(W, 1000)
    s.ekle(rect(250, 40, 1100, 920, P["ahsap"], rx=10), rect(290, 80, 1020, 840, "#FFF8EC", sw=2.5))
    s.ekle(line(300, 330, 1300, 330, sw=8, color=P["gri"]))
    for i, (ad, r) in enumerate([("tisort", P["mavi"]), ("tisort", P["sari"]), ("elbise", "#E98FA0"), ("mont", None)]):
        x = 420 + i * 240
        s.ekle(path(f"M{x},330 Q{x},300 {x+15},305", "none", sw=4), kiyafet(ad, x, 470, 260, r))
    s.ekle(line(300, 190, 1300, 190, sw=10, color=P["kahve"]))
    for i, r in enumerate([P["sari"], P["kirmizi"], P["yesil"]]): s.ekle(kiyafet("sapka", 450 + i * 330, 150, 150, r))
    s.ekle(rect(300, 760, 1000, 14, P["kahve"]))
    s.ekle(kiyafet("ayakkabi", 600, 860, 200, P["kirmizi"]), kiyafet("bot", 1000, 850, 200))
    return s


def V07():  # Ece'nin doğum günü: salonda pasta (7 mum), balonlar, Kerem hediye getiriyor, Ayşe alkışlıyor
    s = Sahne(W, H); s.ekle(arka("ap_salon"))
    s.ekle(esya("balonlar", 1450, 620, 420), esya("bayrak_dizisi", 800, 160, 130))
    s.ekle(ik.masa(560, 640, 480, ZEMIN, renk="#F2E3C6"), pasta_mumlu(800, 638, 220, 7))
    s.ekle(kisi("ece_on_duz", 430, 890), kisi("kerem_yan_duz", 1200, 890, ayna=True), esya("hediye_kutusu", 1115, 760, 110))
    return s


def V08():  # kim kaç yaşında: üstte portre yeri (Ece, Yusuf, Ayşe), altta 7, 9, 8 mumlu pastalar
    s = Sahne(W, 900)
    for i, (ad, n) in enumerate([("ece", 7), ("yusuf", 9), ("ayse", 8)]):
        x = 300 + i * 500
        s.ekle(rect(x - 220, 40, 440, 820, "#FFFFFF", rx=20, sw=2.5))
        s.ekle(portre(ad, x, 200, 120))
        s.ekle(pasta_mumlu(x, 760, 340, n))
    return s


def V09():  # doğum günü haftası: cumartesi pasta, diğer günler etkinlik
    return takvim7(["kitap_acik", "futbol_topu", None, "boya_paleti", None, lambda cx, cy, b: pasta_mumlu(cx, cy + b * .4, b * .9, 8), "ucurtma"], vurgu=5, bos=(2, 4))


def V10():  # doğum günü davetiyesi (yazısız)
    s = Sahne(W, 1000)
    s.ekle(ik.davetiye_kart(300, 60, 1000, 880, P["mor"], ["balonlar", "hediye_kutusu", "kek", "konfeti"], n_satir=5))
    return s


def V11():  # Kerem, Ece'ye hediye veriyor (Happy birthday!), arkada balonlar
    s = Sahne(W, H); s.ekle(arka("ap_salon"))
    s.ekle(esya("balonlar", 160, 640, 450))
    s.ekle(kisi("kerem_yan_duz", 650, 890), esya("hediye_kutusu", 790, 720, 120))
    s.ekle(kisi("ece_yan_duz", 1000, 890, ayna=True))
    s.ekle(balon(300, 150, 340, 120, 640, 470), balon(1050, 150, 340, 120, 1000, 470))
    return s


def _parti(adim):
    o = [rect(-5, -5, 810, 610, "#FBF1F4", sw=0.01), rect(-5, 470, 810, 140, P["ahsap"])]
    if adim == 0: o.append(pasta_mumlu(400, 480, 300, 6))
    elif adim == 1:
        o.append(pasta_mumlu(330, 480, 260, 0))
        o.append(ellipse(620, 480, 110, 22, "#FFFFFF")); o.append(poly([(560, 470), (680, 470), (640, 410)], "#F4B6C2"))
    else:
        o += [esya("hediye_kutusu", 300, 480, 240), esya("konfeti", 600, 380, 220)]
    return o


def V12():  # olay dizisi (karışık): [hediye+konfeti] [mumlu pasta] [kesilmiş pasta, dilim tabakta] → doğru 2-3-1
    return paneller([_parti(2), _parti(0), _parti(1)], 800, 600, bant=90)


def V13():  # tablo+resim: 3 çocuk (satır) × şapka, mont, atkı, ayakkabı (sütun) tik/çarpı
    s = Sahne(W, 1000)
    x0, y0, cw, ch = 100, 60, 280, 210
    sut = ["sapka", "mont", "atki", "ayakkabi"]
    ver = {"ece": [1, 0, 1, 1], "kerem": [0, 1, 1, 0], "yusuf": [1, 1, 0, 1]}
    s.ekle(rect(x0, y0, cw * 5, ch * 4, "#FFFFFF", sw=3))
    for c, ad in enumerate(sut):
        s.ekle(rect(x0 + (c + 1) * cw, y0, cw, ch, P["acik_mavi"], sw=2.5), kiyafet(ad, x0 + (c + 1.5) * cw, y0 + ch / 2, 150))
    for r, (k, v) in enumerate(ver.items()):
        y = y0 + (r + 1) * ch
        s.ekle(rect(x0, y, cw, ch, "#FFF8E6", sw=2.5), portre(k, x0 + cw / 2, y + ch / 2, 80))
        for c, d in enumerate(v):
            s.ekle(rect(x0 + (c + 1) * cw, y, cw, ch, "#FFFFFF", sw=2.5))
            s.ekle(tik(x0 + (c + 1.5) * cw, y + ch / 2, 70) if d else carpi(x0 + (c + 1.5) * cw, y + ch / 2, 60))
    return s


def V14():  # eşleştirme: baş, el, ayak, bacak (Kerem'den kırpılmış) ↔ karışık şapka, ayakkabı, eldiven, pantolon
    s = Sahne(W, 1000); B = 1500
    bol = [(.875, 0.0, 950), (.38, .15, 1100), (.05, .0, 900), (.22, .0, 520)]   # baş, el, ayak, bacak
    for i, (ry, rx, B) in enumerate(bol):
        y = 130 + i * 240; kx, ky = 330, y
        # parçayı kutunun merkezine getir: figür (cx,yb) öyle seçilir ki (rx,ry) noktası (kx,ky)'ye düşsün
        cx = kx - rx * B; yb = ky + ry * B
        s.ekle(rect(170, y - 105, 320, 210, "#FFFFFF", rx=18, sw=2.5))
        s.ekle(kirp(f"b{i}", 172, y - 103, 316, 206, kisi("kerem_on_duz", cx, yb, boy=B)))
        s.ekle(rect(170, y - 105, 320, 210, "none", rx=18, sw=2.5), circle(540, y, 14, P["koyu_gri"]))
    for i, ad in enumerate(["ayakkabi", "pantolon", "sapka", "eldiven"]):
        y = 130 + i * 240
        s.ekle(circle(1060, y, 14, P["koyu_gri"]), rect(1110, y - 105, 320, 210, "#FFFFFF", rx=18, sw=2.5), kiyafet(ad, 1270, y, 170))
    return s


def V15():  # grafik: sınıfta kaç çocuk 7, 8, 9 yaşında (4, 9, 5); sütun altında mumlu pasta
    s = Sahne(W, 1000); deg = [4, 9, 5]; mum = [7, 8, 9]
    gx, gy, gw, gh = 180, 50, 1300, 680
    for i in range(11):
        yy = gy + gh - gh * i / 10; s.ekle(line(gx, yy, gx + gw, yy, sw=1.2, color=P["acik_gri"]))
    bw = gw / 3
    for i, d in enumerate(deg):
        bh = gh * d / 10
        s.ekle(rect(gx + i * bw + bw * .25, gy + gh - bh, bw * .5, bh, [P["mavi"], P["turuncu"], P["yesil"]][i], sw=2.5))
        s.ekle(pasta_mumlu(gx + (i + .5) * bw, gy + gh + 230, 220, mum[i]))
    s.ekle(line(gx, gy, gx, gy + gh, sw=3), line(gx, gy + gh, gx + gw, gy + gh, sw=3))
    return s


def V16():  # iki canavar: A (3 göz, 4 kol, 2 bacak, 2 boynuz) / B (1 göz, 2 kol, 4 bacak, 2 kulak) — How many eyes?
    def p(**k):
        return [rect(-5, -5, 810, 610, "#F3F7FA", sw=0.01), rect(-5, 560, 810, 50, P["cimen"]), canavar(400, 575, 470, **k)]
    return paneller([p(renk="#8ACB88", goz=3, kol=4, bacak=2, boynuz=2), p(renk="#B59AD8", goz=1, kol=2, bacak=4, kulak=2)], 800, 600, bant=90)


if __name__ == "__main__":
    calistir_hepsi(globals(), OUT, KOD, sys.argv)
