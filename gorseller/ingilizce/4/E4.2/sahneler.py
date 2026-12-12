"""E4.2 Nationality (2018 programı): ülke ve milliyet (America, Britain, Germany, Japan, Pakistan, Russia, Turkey), Where are you from?,
şehirlerin konumu (Samsun kuzey, Antalya güney, Van doğu, İzmir batı).
Not: İran ve Irak bayrakları yazı/amblem içerdiği için çizilmedi; bu iki ülke soruda harita ya da metinle verilir.
Çalıştır: python3 -I sahneler.py [V01 V02 ...]"""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
from ilk_ing import *
from vektorkit.harita import Harita, SEHIR, TR_BBOX
from vektorkit.nesne import mantar_pano, raptiye

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "E4.2"
ZEMIN = 885
ULKE7 = ["TUR", "USA", "GBR", "DEU", "JPN", "RUS", "PAK"]
ISO = {"TUR": "TUR", "USA": "USA", "GBR": "GBR", "DEU": "DEU", "JPN": "JPN", "RUS": "RUS", "PAK": "PAK"}
MERKEZ = {"TUR": (35, 39), "USA": (-98, 39), "GBR": (-2, 53), "DEU": (10.4, 51), "JPN": (139, 36), "RUS": (60, 57), "PAK": (69, 30)}
SEHIR["Van"] = (43.38, 38.50)


def bayrak_ortali(k, cx, cy, w):
    return bayrak(k, cx - w / 2, cy - bayrak_h(k, w) / 2, w)


def V01():  # bayrak kartları (7)
    def kut(k): return [rect(-5, -5, 410, 310, "#FFFFFF", sw=0.01), bayrak_ortali(k, 200, 150, 300)]
    return izgara([kut(k) for k in ULKE7], 4, 400, 300, bant=70)


def _dunya(renkli=True):
    h = Harita((-130, 5, 155, 78), W=1600)
    h.ulkeler(renk={ISO[k]: "#F7E3B5" for k in ULKE7} if renkli else {}, varsayilan="#EEF0F2", sw=1)
    return h


def V02():  # dünya haritası: 7 ülke renkli, her birine bayrak iğnesi
    h = _dunya()
    for k in ULKE7:
        x, y = h.xy(*MERKEZ[k]); w = 80
        h.ham(line(x, y, x, y - 45, sw=3) + bayrak(k, x - w / 2 + {"GBR": -45, "DEU": 30}.get(k, 0), y - 45 - bayrak_h(k, w), w) + circle(x, y, 7, P["kirmizi"], sw=2))
    return h.sahne()


def V03():  # Türkiye haritası + pusula: Samsun, Antalya, Van, İzmir boş numara halkalı
    h = Harita(TR_BBOX, W=1600); h.ulkeler(renk={"TUR": "#F7E3B5"}, varsayilan="#EEF0F2")
    for sh in ("Samsun", "Antalya", "Van", "İzmir", "Ankara"):
        h.nokta(*SEHIR[sh], r=10); x, y = h.xy(*SEHIR[sh])
        if sh != "Ankara": h.ham(circle(x + 40, y - 40, 28, "#FFFFFF", sw=3))
    s = h.sahne(); s.ekle(pusula_gulu(1460, 560, 95))
    return s


def V04():  # 23 Nisan gösterisi: 4 çocuk sahnede, ellerinde farklı ülke bayrakları (rol oyunu)
    s = Sahne(W, H); s.ekle(rect(-5, -5, W + 10, H + 10, "#F7EFE3", sw=0.01), esya("sahne_konferans", 800, 900, 900))
    s.ekle(esya("bayrak_dizisi", 800, 230, 120))
    for i, (ad, k) in enumerate([("ece", "JPN"), ("kerem", "TUR"), ("ayse", "DEU"), ("yusuf", "GBR")]):
        x = 470 + i * 220; s.ekle(kisi(f"{ad}_on_gosteren", x, 720, boy=300), el_bayragi(k, x - 75, 470, w=80, sop=70))
    return s


def V05():  # mektup arkadaşı kartları: portre + bayrak + boş satırlar
    s = Sahne(W, 1000)
    for i, (ad, k) in enumerate([("ece", "GBR"), ("kerem", "JPN"), ("ayse", "USA"), ("yusuf", "RUS")]):
        r, c = divmod(i, 2); x = 50 + c * 770; y = 50 + r * 470
        s.ekle(rect(x, y, 730, 420, "#FFFFFF", rx=18, sw=3), rect(x, y, 260, 420, "#EAF2FA", rx=18, sw=3), portre(ad, x + 130, y + 170, 100))
        s.ekle(bayrak(k, x + 300, y + 40, 150), ik.satirlar(x + 300, y + 200, 380, 180, 3))
        s.ekle(rect(x + 480, y + 50, 220, 70, P["acik_gri"], rx=8, sw=1)); s.etiket_bandi(x + 480, y + 50, 220, 70)
    return s


def V06():  # eşleştirme: bayrak ↔ ülke şekli (TUR, JPN, GBR, DEU), karışık
    s = Sahne(W, 1000)
    sekil_bbox = {"JPN": (128, 30, 146, 46), "TUR": TR_BBOX, "DEU": (5, 47, 16, 55.2), "GBR": (-8.5, 49.8, 2, 59)}
    for i, k in enumerate(["TUR", "JPN", "GBR", "DEU"]):
        y = 130 + i * 240
        s.ekle(rect(170, y - 105, 320, 210, "#FFFFFF", rx=18, sw=2.5), bayrak_ortali(k, 330, y, 200), circle(540, y, 14, P["koyu_gri"]))
    for i, k in enumerate(["DEU", "TUR", "JPN", "GBR"]):
        y = 130 + i * 240; bx, by, bw, bh = 1110, y - 105, 320, 210
        h = Harita(sekil_bbox[k], W=300)
        d = h.ulke_yolu(ISO[k]); sc = min(290 / h.W, 190 / h.H)
        s.ekle(circle(1060, y, 14, P["koyu_gri"]), rect(bx, by, bw, bh, "#FFFFFF", rx=18, sw=2.5))
        s.ekle(f'<g transform="translate({f(bx + (bw - h.W*sc)/2)},{f(by + (bh - h.H*sc)/2)}) scale({sc:.4f})"><path d="{d}" fill="#F7E3B5" stroke="#3A3A3A" stroke-width="{f(2/sc)}"/></g>')
    return s


def V07():  # pusula gülü: kuzey oku kırmızı, 4 boş yön bandı
    s = Sahne(W, 1000); s.ekle(pusula_gulu(800, 500, 330))
    for x, y in ((800, 90), (800, 910), (330, 500), (1270, 500)): bant(s, x - 110, y - 40, 220, 80)
    return s


def V08():  # havalimanı: uçak camın ardında; Kerem ve Ece valizleriyle; kalkış panosunda bayraklı satırlar
    s = Sahne(W, H); s.ekle(gok(W, H, "#EEF3F7"), rect(-5, 840, W + 10, 80, P["yer_gri"]))
    s.ekle(rect(60, 80, 900, 420, "#CFE6F2", sw=4), esya("ucak", 510, 470, 260), line(510, 80, 510, 500, sw=6, color="#FFFFFF"))
    s.ekle(rect(1050, 60, 480, 470, P["lacivert"], rx=14, sw=3))
    for i, k in enumerate(["DEU", "JPN", "USA", "GBR", "RUS"]):
        y = 90 + i * 86; s.ekle(bayrak(k, 1075, y + 8, 90), rect(1185, y + 10, 230, 55, "#2E4466", rx=6, sw=1), saat(1470, y + 38, 28, [9, 10, 11, 1, 3][i], 0))
        s.etiket_bandi(1185, y + 10, 230, 55)
    s.ekle(kisi("kerem_yan_duz", 560, 885), valiz_kucuk(700, 885, 170, P["kirmizi"], ["DEU"]))
    s.ekle(kisi("ece_yan_duz", 1000, 885, ayna=True), valiz_kucuk(860, 885, 170, P["mor"], ["JPN"]))
    s.ekle(balon(250, 560, 300, 100, 540, 520) if False else balon(240, 540, 300, 100, 545, 500))
    return s


def V09():  # sınıf panosu: dünya çocukları köşesi; 6 bayrak raptiyeli; Yusuf ve Ayşe panoya bakıp konuşuyor
    s = Sahne(W, H); s.ekle(gok(W, H, "#F6EEDD"), rect(-5, 860, W + 10, 60, P["acik_kahve"]))
    s.ekle(mantar_pano(300, 60, 1000, 480))
    for i, k in enumerate(["TUR", "USA", "JPN", "PAK", "RUS", "DEU"]):
        r, c = divmod(i, 3); x = 400 + c * 290; y = 120 + r * 210
        s.ekle(bayrak(k, x, y, 220), raptiye(x + 110, y + 6))
    s.ekle(kisi("yusuf_yan_duz", 620, 885), kisi("ayse_yan_duz", 1000, 885, ayna=True))
    s.ekle(balon(160, 380, 300, 100, 600, 520) if False else balon(130, 560, 300, 100, 600, 560), balon(1150, 560, 300, 100, 1010, 560))
    return s


def V10():  # grafik: sınıfın mektup arkadaşlarının ülkeleri (GBR 6, USA 8, JPN 4, DEU 5, RUS 3)
    s = Sahne(W, 1000); deg = [6, 8, 4, 5, 3]; ks = ["GBR", "USA", "JPN", "DEU", "RUS"]
    gx, gy, gw, gh = 160, 40, 1360, 700
    for i in range(11): s.ekle(line(gx, gy + gh - gh * i / 10, gx + gw, gy + gh - gh * i / 10, sw=1.2, color=P["acik_gri"]))
    bw = gw / 5
    for i, (d, k) in enumerate(zip(deg, ks)):
        bh = gh * d / 10
        s.ekle(rect(gx + i * bw + bw * .25, gy + gh - bh, bw * .5, bh, P["mavi"], sw=2.5), bayrak_ortali(k, gx + (i + .5) * bw, gy + gh + 110, 150))
    s.ekle(line(gx, gy, gx, gy + gh, sw=3), line(gx, gy + gh, gx + gw, gy + gh, sw=3))
    return s


def V11():  # Türkiye haritasında 4 çocuk: Kerem Samsun (kuzey), Ayşe Antalya (güney), Yusuf Van (doğu), Ece İzmir (batı)
    h = Harita(TR_BBOX, W=1600); h.ulkeler(renk={"TUR": "#F7E3B5"}, varsayilan="#EEF0F2")
    for ad, sh in (("kerem", "Samsun"), ("ayse", "Antalya"), ("yusuf", "Van"), ("ece", "İzmir")):
        h.nokta(*SEHIR[sh], r=10); x, y = h.xy(*SEHIR[sh])
        dy = -85 if sh != "Samsun" else 85
        h.ham(line(x, y, x, y + dy * .6, sw=3) + portre(ad, x, y + dy, 55))
    s = h.sahne(); s.ekle(pusula_gulu(1480, 580, 80))
    return s


def V12():  # gezgin valizi: üzerinde 5 ülke bayrağı çıkartması (Where has she been?)
    s = Sahne(W, 900); s.ekle(valiz_kucuk(560, 860, 700, P["turuncu"], ["USA", "GBR", "DEU", "JPN", "PAK", "RUS"]))
    s.ekle(kisi("ayse_yan_duz", 1150, 880, boy=620, ayna=True))
    return s


def V13():  # dünya haritasında uçuş rotası: Türkiye → Almanya → İngiltere → Amerika (kesik oklar)
    h = _dunya()
    rota = [MERKEZ["TUR"], MERKEZ["DEU"], MERKEZ["GBR"], MERKEZ["USA"]]
    for a, b in zip(rota, rota[1:]): h.ok([a, ((a[0] + b[0]) / 2, max(a[1], b[1]) + 6), b], kesik=True, sw=5, bas=22)
    for k in ("TUR", "DEU", "GBR", "USA"): h.numara(*MERKEZ[k], r=24)
    return h.sahne()


def V14():  # tablo: Kerem, Ece, Ayşe × gittiği ülkeler (USA, JPN, DEU, GBR) tik/çarpı
    s = Sahne(W, 1000); x0, y0, cw, ch = 100, 60, 280, 210
    ver = {"kerem": [1, 0, 1, 0], "ece": [0, 1, 1, 1], "ayse": [1, 1, 0, 0]}; ks = ["USA", "JPN", "DEU", "GBR"]
    s.ekle(rect(x0, y0, cw * 5, ch * 4, "#FFFFFF", sw=3))
    for c, k in enumerate(ks): s.ekle(rect(x0 + (c + 1) * cw, y0, cw, ch, P["acik_mavi"], sw=2.5), bayrak_ortali(k, x0 + (c + 1.5) * cw, y0 + ch / 2, 190))
    for r, (k, v) in enumerate(ver.items()):
        y = y0 + (r + 1) * ch
        s.ekle(rect(x0, y, cw, ch, "#FFF8E6", sw=2.5), portre(k, x0 + cw / 2, y + ch / 2, 80))
        for c, d in enumerate(v):
            s.ekle(rect(x0 + (c + 1) * cw, y, cw, ch, "#FFFFFF", sw=2.5), tik(x0 + (c + 1.5) * cw, y + ch / 2, 70) if d else carpi(x0 + (c + 1.5) * cw, y + ch / 2, 60))
    return s


if __name__ == "__main__":
    calistir_hepsi(globals(), OUT, KOD, sys.argv)
