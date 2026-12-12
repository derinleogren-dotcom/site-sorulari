"""HB.1.2.4 Acil durumlarda yapılması gerekenleri belirleyebilme · 1. sınıf, 11-13. hafta."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
from ilk import *
from vektorkit.nesne import okul_sirasi_yan

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KOD = "HB.1.2.4"
LW, LH, ZY = 800, 620, 540


def izg(adlar, sutun=4, L=600, Hh=420):
    def k(ad, h): return [rect(-5, -5, L + 10, Hh + 10, "#FFFFFF", sw=0.01), esya(ad, L / 2, Hh / 2 + 10, h, capa="merkez")]
    return izgara([k(a, h) for a, h in adlar], sutun, L, Hh, bant=80)


def V01():  # deprem çantası ve içine konacaklar: çanta, su matarası, top, abur cubur
    izg([("deprem_cantasi", 300), ("su_matarasi", 300), ("futbol_topu", 220), ("abur_cubur", 240)]).kaydet(OUT + f"{KOD}_V01")


def V02():  # yangın tatbikatı: alarm duvarda, çocuklar sırayla sınıf kapısına yürüyor, öğretmen kapıda yönlendiriyor
    s = Sahne(W, H); s.ekle(*ic_mekan(W, H, 790, duvar="#F3EEE4", taban=P["acik_gri"]))
    s.ekle(rect(1260, 240, 240, 555, P["kahve"], rx=4, sw=4), circle(1460, 530, 11, P["sari"], sw=2))
    s.ekle(esya("yangin_alarm", 200, 230, 110, capa="merkez"))
    for i, ad in enumerate(["ayse", "yusuf", "ece", "kerem"]):
        s.ekle(kisi(f"{ad}_yan_yuruyen", 260 + i * 190, 795, 370))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1130, 795, 520, ayna=True))
    s.kaydet(OUT + f"{KOD}_V02")


def V03():  # acil durum ve yer eşleştirme: ambulans, itfaiye binası, hastane, yangın söndürücü
    izg([("ambulans", 220), ("itfaiye_bina", 300), ("hastane", 300), ("yangin_sondurucu", 300)]).kaydet(OUT + f"{KOD}_V03")


def V04():  # toplanma alanı: öğretmen ve 4 çocuk toplanma alanı levhasının yanında bekliyor
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(esya("toplanma_alani", 1300, 860, 330))
    for i, ad in enumerate(["ece", "kerem", "ayse", "yusuf"]):
        s.ekle(kisi(f"{ad}_on_duz", 330 + i * 160, 880, 360))
    s.ekle(kisi("ogrt_k_on_duz", 1000, 880, 500))
    s.kaydet(OUT + f"{KOD}_V04")


def V05():  # yardım eden kişiler: itfaiyeci, doktor, öğretmen, kantinci
    s = Sahne(W, 820)
    s.ekle(rect(-5, 660, W + 10, 170, P["acik_gri"], sw=0.01), line(0, 660, W, 660, sw=2))
    for i, ad in enumerate(["itfaiye_on_duz", "doktor_on_duz", "ogrt_k_on_duz", "esnaf_on_duz"]):
        x = 220 + i * 390
        s.ekle(kisi(ad, x, 670, 540)); s.etiket_bandi(x - 150, 700, 300, 90)
    s.kaydet(OUT + f"{KOD}_V05")


def V06():  # deprem anı: (a) Kerem sıranın yanında çömelmiş, başını koruyor (b) Kerem pencerenin önünde ayakta
    pencere = [rect(520, 80, 240, 260, "#CFE6F5", sw=4), line(640, 80, 640, 340, sw=4), line(520, 210, 760, 210, sw=4)]
    a = ic_mekan(LW, LH, ZY) + pencere + [okul_sirasi_yan(230, ZY + 5, 280, 220), kisi("kerem_yan_egilmis", 150, ZY + 5, 400)]
    b = ic_mekan(LW, LH, ZY) + pencere + [okul_sirasi_yan(230, ZY + 5, 280, 220), kisi("kerem_yan_duz", 650, ZY + 5, 400)]
    paneller([a, b], LW, LH).kaydet(OUT + f"{KOD}_V06")


def alev(x, y, h):
    return "\n".join([path(f"M{x},{y} C{x - h * 0.45},{y - h * 0.3} {x - h * 0.2},{y - h * 0.7} {x},{y - h} C{x + h * 0.15},{y - h * 0.6} {x + h * 0.5},{y - h * 0.4} {x},{y} Z", "#F29E4C", sw=3),
                      path(f"M{x},{y} C{x - h * 0.2},{y - h * 0.2} {x - h * 0.1},{y - h * 0.45} {x},{y - h * 0.6} C{x + h * 0.08},{y - h * 0.4} {x + h * 0.25},{y - h * 0.25} {x},{y} Z", "#F7C948", sw=2)])


def V07():  # afet türleri: sel, heyelan, deprem (çatlak bina), yangın (alevli ev)
    L, Hh = 600, 420
    def k(ad, h): return [rect(-5, -5, L + 10, Hh + 10, "#FFFFFF", sw=0.01), esya(ad, L / 2, Hh / 2 + 10, h, capa="merkez")]
    yangin = [rect(-5, -5, L + 10, Hh + 10, "#FFFFFF", sw=0.01), esya("mustakil_ev", L / 2, Hh - 30, 300),
              alev(250, 170, 120), alev(330, 150, 150), alev(400, 180, 110)]
    izgara([k("sel", 320), k("heyelan", 320), k("catlak_bina", 330), yangin], 4, L, Hh, bant=80).kaydet(OUT + f"{KOD}_V07")


calistir([V01, V02, V03, V04, V05, V06, V07], sys.argv)
