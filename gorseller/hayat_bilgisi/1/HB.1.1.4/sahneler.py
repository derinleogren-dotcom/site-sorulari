"""HB.1.1.4 Bireysel özelliklerini açıklayabilme · 1. sınıf, 6. hafta.
Bu kazanımda boylar bilerek farklı: Ayşe 360 < Ece 380 < Yusuf 405 < Kerem 430."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
from ilk import *
from vektorkit.nesne import mantar_pano, raptiye

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KOD = "HB.1.1.4"
BOY = {"ayse": 360, "ece": 380, "yusuf": 405, "kerem": 430}


def boy_cetveli(x, zy, h=560):
    out = [rect(x, zy - h, 70, h, "#FFF3C4", sw=3)]
    for k in range(0, h + 1, 20):
        out.append(line(x, zy - k, x + (40 if k % 100 == 0 else 22), zy - k, sw=3 if k % 100 == 0 else 2))
    return "\n".join(out)


def V01():  # boy karşılaştırma: soldan Ece, Kerem, Ayşe, Yusuf; arkada boy cetveli şeridi
    s = Sahne(W, H)
    s.ekle(rect(-5, -5, W + 10, 800, "#EEF3F8", sw=0.01), rect(-5, 795, W + 10, 120, P["ahsap"], sw=0.01), line(0, 795, W, 795, sw=2))
    s.ekle(boy_cetveli(90, 795))
    for k in range(0, 561, 100): s.ekle(line(160, 795 - k, 1560, 795 - k, sw=1.5, color="#C9D3DE", extra='stroke-dasharray="8 10"'))
    for i, ad in enumerate(["ece", "kerem", "ayse", "yusuf"]):
        s.ekle(kisi(f"{ad}_on_duz", 380 + i * 330, 800, BOY[ad]))
        s.etiket_bandi(380 + i * 330 - 120, 815, 240, 70)
    s.kaydet(OUT + f"{KOD}_V01")


def V02():  # yüz portreleri: Ece, Kerem, Ayşe, Yusuf (saç biçimi ve rengi farklı)
    s = Sahne(W, 560)
    for i, ad in enumerate(["ece", "kerem", "ayse", "yusuf"]):
        x = 220 + i * 390
        s.ekle(yuz_kirp(ad, x, 230, 160)); s.etiket_bandi(x - 150, 420, 300, 90)
    s.kaydet(OUT + f"{KOD}_V02")


def kart(x, y, w, h, simgeler, portre=None):
    out = [rect(x, y, w, h, P["beyaz"], rx=16, sw=4)]
    if portre: out.append(yuz_kirp(portre, x + w / 2, y + 150, 110))
    yy = y + (330 if portre else 60)
    for j, (ad, hh) in enumerate(simgeler):
        cy = yy + j * ((h - (yy - y) - 30) / len(simgeler)) + 60
        if ad.startswith("#"): out.append(rect(x + w / 2 - 55, cy - 45, 110, 90, ad, rx=10, sw=3))
        else: out.append(esya(ad, x + w / 2, cy, hh, capa="merkez"))
    return "\n".join(out)


def V03():  # Ayşe'nin tanıtım kartı: portre + en sevdiği renk (yeşil), yiyecek (elma), etkinlik (kitap), hayvan (kedi)
    s = Sahne(W, 1000)
    s.ekle(rect(300, 40, 1000, 920, "#FFF8E6", rx=20, sw=4), yuz_kirp("ayse", 800, 220, 150))
    for i, (ad, h) in enumerate([("#5E9A4E", 0), ("elma", 120), ("kitap_acik", 100), ("kedi", 170)]):
        x = 440 + i * 240; y = 620
        s.ekle(rect(x - 100, y - 120, 200, 240, P["beyaz"], rx=12, sw=3))
        s.ekle(rect(x - 55, y - 45, 110, 90, ad, rx=10, sw=3) if ad.startswith("#") else esya(ad, x, y, h, capa="merkez"))
        s.etiket_bandi(x - 100, y + 130, 200, 60)
    s.kaydet(OUT + f"{KOD}_V03")


def V04():  # eşleştirme: üstte 4 portre, altta karışık sırada 4 simge kartı (renk + hayvan + etkinlik)
    # Ece: pembe, kedi, boya | Kerem: mavi, köpek, top | Ayşe: yeşil, kedi, kitap | Yusuf: kırmızı, balık, uçurtma
    s = Sahne(W, 1200)
    for i, ad in enumerate(["ece", "kerem", "ayse", "yusuf"]):
        s.ekle(yuz_kirp(ad, 220 + i * 390, 160, 110))
    kartlar = [("#D2483F", "balik", "ucurtma"), ("#E98FA0", "kedi", "boya_paleti"), ("#4F9AD8", "kopek", "futbol_topu"), ("#5E9A4E", "kedi", "kitap_acik")]
    for i, (renk, hay, etk) in enumerate(kartlar):
        x = 70 + i * 390
        s.ekle(rect(x, 340, 300, 800, P["beyaz"], rx=16, sw=4), rect(x + 95, 380, 110, 90, renk, rx=10, sw=3),
               esya(hay, x + 150, 640, 170, capa="merkez"), esya(etk, x + 150, 920, 170, capa="merkez"))
        s.etiket_bandi(x, 1080, 300, 60)
    s.kaydet(OUT + f"{KOD}_V04")


def V05():  # ayna: Ece aynaya bakıyor, aynada yansıması
    s = Sahne(W, H)
    s.ekle(rect(-5, -5, W + 10, 800, "#F6EEF2", sw=0.01), rect(-5, 795, W + 10, 120, P["ahsap"], sw=0.01), line(0, 795, W, 795, sw=2))
    mx, my, mw, mh = 900, 180, 380, 600
    s.ekle(rect(mx - 20, my - 20, mw + 40, mh + 40, P["kahve"], rx=20, sw=4))
    ic = rect(mx, my, mw, mh, "#DCEFF7", sw=0.01) + kisi("ece_yan_duz", mx + 150, my + mh + 140, 520, ayna=True)
    s.ekle(kirp("ayn", mx, my, mw, mh, ic), rect(mx, my, mw, mh, "none", sw=3))
    s.ekle(line(mx + 40, my + 60, mx + 120, my + 10, sw=6, color="#FFFFFF"), line(mx + 40, my + 110, mx + 160, my + 20, sw=4, color="#FFFFFF"))
    s.ekle(kisi("ece_yan_duz", 640, 800, 460))
    s.kaydet(OUT + f"{KOD}_V05")


def V06():  # benzerlik/farklılık: Kerem ve Yusuf yan yana (önden); aralarında boş bant
    s = Sahne(W, H)
    s.ekle(rect(-5, -5, W + 10, 800, "#EEF3F8", sw=0.01), rect(-5, 795, W + 10, 120, P["acik_gri"], sw=0.01), line(0, 795, W, 795, sw=2))
    s.ekle(kisi("kerem_on_duz", 450, 800, 560), kisi("yusuf_on_duz", 1150, 800, 560))
    s.etiket_bandi(650, 300, 300, 300)
    s.kaydet(OUT + f"{KOD}_V06")


def V07():  # sevdiklerimiz tablosu: satırlar portre (Ece, Kerem, Ayşe, Yusuf), sütunlar elma, pizza, süt; hücrede mutlu/üzgün yüz
    s = Sahne(W, 1150)
    x0, y0, cw, rh = 380, 40, 380, 210
    tablo = {"ece": ["mutlu", "uzgun", "mutlu"], "kerem": ["uzgun", "mutlu", "mutlu"],
             "ayse": ["mutlu", "mutlu", "uzgun"], "yusuf": ["mutlu", "mutlu", "mutlu"]}
    for c, (ad, h) in enumerate([("elma", 110), ("pizza", 120), ("sut", 140)]):
        s.ekle(rect(x0 + c * cw, y0, cw, 200, "#F7FAFC", sw=3), esya(ad, x0 + c * cw + cw / 2, y0 + 100, h, capa="merkez"))
    for r, (ad, tt) in enumerate(tablo.items()):
        y = y0 + 200 + r * rh
        s.ekle(rect(120, y, x0 - 120, rh, "#FFF6DA", sw=3), yuz_kirp(ad, 250, y + rh / 2, 80))
        for c, t in enumerate(tt):
            s.ekle(rect(x0 + c * cw, y, cw, rh, P["beyaz"], sw=3), yuz(x0 + c * cw + cw / 2, y + rh / 2, 65, t))
    s.ekle(rect(120, y0, x0 - 120, 200, "#FFF6DA", sw=3))
    s.kaydet(OUT + f"{KOD}_V07")


def V08():  # resim grafiği: sınıfta saç rengi (kahverengi 6, siyah 8, sarı 3, kızıl 2); satır başı renk kutusu
    s = Sahne(W, 1000)
    sac = [(P["sac_kahve"], 6), (P["sac_siyah"], 8), (P["sac_sari"], 3), ("#C2562F", 2)]
    s.ekle(rect(40, 40, 1520, 920, P["beyaz"], sw=3))
    for i, (renk, n) in enumerate(sac):
        y = 40 + i * 230
        if i: s.ekle(line(40, y, 1560, y, sw=2.5))
        s.ekle(rect(40, y, 220, 230, "#F7FAFC", sw=3), rect(90, y + 65, 120, 100, renk, rx=12, sw=3))
        for k in range(n): s.ekle(bas_simge(340 + k * 150, y + 120, 55, renk))
    s.kaydet(OUT + f"{KOD}_V08")


def pasta(x, zy, mum):
    out = [rect(x - 200, zy - 60, 400, 60, "#E8B07A", rx=10, sw=3), rect(x - 170, zy - 150, 340, 90, "#F7D6E0", rx=10, sw=3),
           path(f"M{x - 170},{zy - 130} " + " ".join(f"q{17},{25} {34},0" for _ in range(10)), "none", sw=3),
           ellipse(x, zy - 4, 240, 18, P["acik_gri"], sw=3)]
    for k in range(mum):
        mx = x - 135 + k * (270 / max(1, mum - 1))
        out += [rect(mx - 9, zy - 225, 18, 75, ["#4F9AD8", "#F7C948", "#9CCB78"][k % 3], rx=3, sw=2.5),
                path(f"M{mx},{zy - 262} Q{mx + 14},{zy - 240} {mx},{zy - 228} Q{mx - 14},{zy - 240} {mx},{zy - 262} Z", "#F29E4C", sw=2)]
    return "\n".join(out)


def V09():  # doğum günü: Ece'nin pastasında 7 mum; Ece pastanın yanında
    s = Sahne(W, H); s.ekle(arka("ap_salon"))
    s.ekle(rect(560, 640, 520, 24, P["ahsap"], rx=4, sw=3), rect(590, 664, 20, 221, P["gri"], sw=3), rect(1030, 664, 20, 221, P["gri"], sw=3))
    s.ekle(pasta(820, 640, 7))
    s.ekle(kisi("ece_yan_duz", 380, 885, BOY["ece"]), esya("balonlar", 1380, 560, 340))
    s.kaydet(OUT + f"{KOD}_V09")


def V10():  # boy ölçme: öğretmen duvardaki cetvelin yanında Kerem'in boyunu gösteriyor
    s = Sahne(W, H)
    s.ekle(rect(-5, -5, W + 10, 800, "#EEF3F8", sw=0.01), rect(-5, 795, W + 10, 120, P["ahsap"], sw=0.01), line(0, 795, W, 795, sw=2))
    s.ekle(boy_cetveli(700, 795, 620))
    s.ekle(kisi("kerem_on_duz", 860, 800, BOY["kerem"]))
    s.ekle(rect(690, 795 - BOY["kerem"] - 8, 240, 12, P["kirmizi"], rx=4, sw=2))
    s.ekle(kisi("ogrt_k_yan_gosteren", 480, 800))
    s.kaydet(OUT + f"{KOD}_V10")


calistir([V01, V02, V03, V04, V05, V06, V07, V08, V09, V10], sys.argv)
