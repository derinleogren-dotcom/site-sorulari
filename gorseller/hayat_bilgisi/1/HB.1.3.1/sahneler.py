"""HB.1.3.1 Ailenin özelliklerini ifade edebilme · 1. sınıf, 13-14. hafta.
Aileler: Ece = anne + baba + Ece (çekirdek, 3 kişi); Kerem = dede + nine + anne + baba + Kerem (geniş, 5 kişi)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
from ilk import *
from vektorkit.nesne import okul_sirasi_yan

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KOD = "HB.1.3.1"
LW, LH, ZY = 800, 620, 540
_n = [0]


def portre(ad, cx, cy, r, yetiskin=False):
    if not yetiskin: return yuz_kirp(ad, cx, cy, r)
    _n[0] += 1; B = r * 6.0
    ic = kisi(f"{ad}_on_duz", cx, cy - 0.085 * B + B, B)
    return (f'<clipPath id="pp{_n[0]}"><circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}"/></clipPath>' + circle(cx, cy, r, "#EAF4FB", sw=0.01)
            + f'<g clip-path="url(#pp{_n[0]})">{ic}</g>' + circle(cx, cy, r, "none", sw=4))


def V01():  # çekirdek aile: Ece, annesi ve babası salonda
    s = Sahne(W, H); s.ekle(arka("ap_salon"))
    s.ekle(kisi("baba_on_duz", 560, 885), kisi("ece_on_duz", 800, 885), kisi("anne_on_duz", 1040, 885))
    s.kaydet(OUT + f"{KOD}_V01")


def V02():  # geniş aile: Kerem; dede ve nine, anne ve baba
    s = Sahne(W, H); s.ekle(arka("ap_salon"))
    for x, ad in [(300, "dede"), (520, "nine"), (1080, "baba"), (1300, "anne")]: s.ekle(kisi(f"{ad}_on_duz", x, 885))
    s.ekle(kisi("kerem_on_duz", 800, 885))
    s.kaydet(OUT + f"{KOD}_V02")


def V03():  # aile ağacı: üstte dede-nine, ortada baba-anne, altta Kerem (çizgilerle bağlı), adlar boş
    s = Sahne(W, 1150)
    s.ekle(rect(760, 420, 80, 700, P["kahve"], sw=3), ellipse(800, 330, 640, 300, "#BFE0A8", sw=4))
    for (x, y), (x2, y2) in [((560, 230), (1040, 230)), ((560, 600), (1040, 600))]: s.ekle(line(x, y, x2, y2, sw=6, color=P["kahve"]))
    s.ekle(line(800, 230, 800, 600, sw=6, color=P["kahve"]), line(800, 600, 800, 900, sw=6, color=P["kahve"]))
    for ad, x, y, yt in [("dede", 560, 230, True), ("nine", 1040, 230, True), ("baba", 560, 600, True), ("anne", 1040, 600, True), ("kerem", 800, 920, False)]:
        s.ekle(portre(ad, x, y, 110, yt)); s.etiket_bandi(x - 120, y + 120, 240, 55)
    s.kaydet(OUT + f"{KOD}_V03")


def V04():  # aile kaç kişi (resim grafiği): Ece 3, Kerem 5, Ayşe 4, Yusuf 6
    s = Sahne(W, 1000)
    s.ekle(rect(40, 40, 1520, 920, P["beyaz"], sw=3))
    for i, (ad, n) in enumerate([("ece", 3), ("kerem", 5), ("ayse", 4), ("yusuf", 6)]):
        y = 40 + i * 230
        if i: s.ekle(line(40, y, 1560, y, sw=2.5))
        s.ekle(rect(40, y, 240, 230, "#FFF6DA", sw=3), yuz_kirp(ad, 160, y + 115, 85))
        for k in range(n): s.ekle(bas_simge(400 + k * 170, y + 120, 60, [P["sac_siyah"], P["sac_kahve"], P["gri"]][k % 3]))
    s.kaydet(OUT + f"{KOD}_V04")


def V05():  # aile pikniği: Ayşe, annesi, babası parkta örtü üzerinde meyve sepeti
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(ellipse(800, 870, 330, 40, "#E86C6C", sw=3), esya("meyve_sepeti", 800, 870, 110))
    s.ekle(kisi("baba_yan_duz", 450, 885))
    s.ekle(kisi("anne_yan_duz", 1150, 885, ayna=True), kisi("ayse_yan_duz", 620, 885))
    s.kaydet(OUT + f"{KOD}_V05")


def V06():  # aile büyükleri ve üyeler: dede, nine, anne, baba (adlar boş)
    s = Sahne(W, 820)
    s.ekle(rect(-5, 660, W + 10, 170, P["acik_gri"], sw=0.01), line(0, 660, W, 660, sw=2))
    for i, ad in enumerate(["dede", "nine", "anne", "baba"]):
        x = 220 + i * 390
        s.ekle(kisi(f"{ad}_on_duz", x, 670, 540)); s.etiket_bandi(x - 150, 700, 300, 90)
    s.kaydet(OUT + f"{KOD}_V06")


calistir([V01, V02, V03, V04, V05, V06], sys.argv)
