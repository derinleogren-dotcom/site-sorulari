"""HB.1.2.3 Temel trafik kurallarına uygun davranabilme · 1. sınıf, 9-10. hafta. Işıklar kodla (hangi lamba yanıyor hesapla)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
from ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KOD = "HB.1.2.3"
LW, LH, ZY = 800, 620, 540
KIR, SAR, YES, SON = "#E0453C", "#F5C342", "#4CAF50", "#6A6F73"


def tasit_isigi(x, zy, yanan, h=430, r=30):
    out = [rect(x - 10, zy - h, 20, h, P["koyu_gri"], sw=3), rect(x - 48, zy - h - 30, 96, 250, "#2F3438", rx=16, sw=3)]
    for i, (ad, renk) in enumerate([("k", KIR), ("s", SAR), ("y", YES)]):
        out.append(circle(x, zy - h + 10 + i * 75, r, renk if ad == yanan else SON, sw=3))
    return "\n".join(out)


def yaya_isigi(x, zy, yanan, h=430):
    out = [rect(x - 10, zy - h, 20, h, P["koyu_gri"], sw=3), rect(x - 50, zy - h - 30, 100, 190, "#2F3438", rx=14, sw=3)]
    for i, (ad, renk) in enumerate([("k", KIR), ("y", YES)]):
        cy = zy - h + 20 + i * 85; c = renk if ad == yanan else SON
        out.append(circle(x, cy, 34, "#1E2226", sw=2))
        out.append(circle(x, cy - 16, 8, c, sw=0.01))           # yaya simgesi: baş
        if ad == "k": out.append(rect(x - 8, cy - 6, 16, 28, c, rx=4, sw=0.01))          # duran yaya
        else: out.append(path(f"M{x - 4},{cy - 6} L{x + 6},{cy + 6} L{x + 14},{cy + 22} M{x + 2},{cy + 4} L{x - 12},{cy + 22}", "none", sw=6,
                              extra=f'style="stroke:{c}"'))
    return "\n".join(out)


def yol(LW, LH, kaldirim_y, yol_y, gecit=True, gx=None):
    out = [rect(-5, -5, LW + 10, kaldirim_y + 5, "#EAF4FB", sw=0.01), rect(-5, kaldirim_y, LW + 10, yol_y - kaldirim_y, P["acik_gri"], sw=3),
           rect(-5, yol_y, LW + 10, LH - yol_y + 10, "#7D858C", sw=0.01)]
    if gecit:
        gx = gx if gx is not None else LW * 0.55
        for k in range(6): out.append(rect(gx + k * 60, yol_y + 10, 36, LH - yol_y - 15, P["beyaz"], sw=0.01))
    return out


def V01():  # yaya ışığı: (a) kırmızı yanıyor, Ece kaldırımda bekliyor (b) yeşil yanıyor, Ece annesiyle yaya geçidinde
    a = yol(LW, LH, 420, 500) + [yaya_isigi(700, 430, "k", h=320), kisi("ece_yan_duz", 330, 440, 330)]
    b = yol(LW, LH, 420, 500) + [yaya_isigi(700, 430, "y", h=320), kisi("anne_yan_duz", 560, 600, 440), kisi("ece_yan_yuruyen", 470, 605, 330)]
    paneller([a, b], LW, LH).kaydet(OUT + f"{KOD}_V01")


def V02():  # sola-sağa-sola bak (3 panel): Kerem kaldırımda: sola dönük -> sağa dönük -> sola dönük
    def p(sol): return yol(LW, LH, 500, 560, gx=60) + [kisi("kerem_yan_duz", 400, 520, 480, ayna=sol)]
    paneller([p(True), p(False), p(True)], LW, LH).kaydet(OUT + f"{KOD}_V02")


def V03():  # yaya geçidi: Yusuf geçitten geçiyor; Ayşe geçidin uzağında yoldan geçiyor; araç geliyor
    s = Sahne(W, H); s.ekle(arka("ap_sokak"))
    s.ekle(kisi("yusuf_yan_yuruyen", 800, 840, 330))
    s.ekle(kisi("ayse_yan_yuruyen", 1380, 860, 330))
    s.ekle(esya("otobus", 170, 880, 230))
    s.kaydet(OUT + f"{KOD}_V03")


def V04():  # kaldırım: Ece kaldırımda yürüyor, Kerem taşıt yolunda yürüyor
    s = Sahne(W, H)
    for e in yol(W, H, 560, 700, gecit=False): s.ekle(e)
    s.ekle(line(0, 800, W, 800, sw=6, color=P["beyaz"], extra='stroke-dasharray="60 40"'))
    s.ekle(kisi("ece_yan_yuruyen", 500, 640, 360), kisi("kerem_yan_yuruyen", 900, 840, 360))
    s.ekle(esya("okul_servisi", 1350, 890, 220, ayna=True))
    s.kaydet(OUT + f"{KOD}_V04")


def V05():  # trafik güvenliği araçları: kemer koltuğu, kask, top, bisiklet
    L, Hh = 600, 420
    def k(ad, h): return [rect(-5, -5, L + 10, Hh + 10, "#FFFFFF", sw=0.01), esya(ad, L / 2, Hh / 2 + 10, h, capa="merkez")]
    izgara([k("emniyet_kemeri", 300), k("kask", 220), k("futbol_topu", 220), k("bisiklet", 260)], 4, L, Hh, bant=80).kaydet(OUT + f"{KOD}_V05")


def V06():  # taşıt ışığının üç durumu (3 panel): yalnız kırmızı / yalnız sarı / yalnız yeşil yanıyor
    def p(y): return [rect(-5, -5, LW + 10, LH + 10, "#F7FAFC", sw=0.01), tasit_isigi(LW / 2, LH - 40, y, h=470, r=34)]
    paneller([p("k"), p("s"), p("y")], LW, LH).kaydet(OUT + f"{KOD}_V06")


def V07():  # oyun yeri: (a) parkta top oynama (b) park etmiş araçların arasında sokakta top oynama
    a = [parca("ap_park", LW / 2, LH, yukseklik=LH), kisi("kerem_yan_duz", 250, LH - 30, 380), kisi("yusuf_yan_duz", 560, LH - 30, 380, ayna=True),
         esya("futbol_topu", 400, LH - 30, 65)]
    b = yol(LW, LH, 380, 450, gecit=False) + [esya("okul_servisi", 640, 600, 200, ayna=True), kisi("kerem_yan_duz", 200, 600, 380),
                                              kisi("yusuf_yan_duz", 430, 600, 380, ayna=True), esya("futbol_topu", 315, 598, 65)]
    paneller([a, b], LW, LH).kaydet(OUT + f"{KOD}_V07")


calistir([V01, V02, V03, V04, V05, V06, V07], sys.argv)
