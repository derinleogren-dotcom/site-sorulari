"""E4.5 My Day (2018 programı): günlük rutinler (wake up, have breakfast, go to school, have lunch, do homework, go to bed),
günün bölümleri (in the morning / at noon / in the afternoon / at night), saat söyleme (It's 7 o'clock), günler.
Saatler rakamsız (çentikli); rakam gerekiyorsa soru yazımında eklenir. Yalnız PNG kaydedilir.
Çalıştır: python3 -I sahneler.py [V01 V02 ...]"""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
from ilk_ing import *
from vektorkit.gok import gunes, ay
from vektorkit.nesne import ansiklopedi

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "E4.5"
ZEMIN = 885


def V01():  # tam saatler (8): 7, 8, 12, 3, 5, 6, 9, 10
    return izgara([[rect(-5, -5, 410, 410, "#FFFFFF", sw=0.01), saat(200, 200, 160, h, 0)] for h in (7, 8, 12, 3, 5, 6, 9, 10)], 4, 400, 400, bant=80)


def _rutin(t, saat_h=None):
    """800x600 rutin paneli; sağ üstte rakamsız saat."""
    o = []
    if t == "kalk":
        o += [gok(800, 600, "#FFF1D6"), rect(-5, 520, 810, 90, P["acik_kahve"]), pencere(520, 90, 200, 170, gok_renk="#FFE3A6"), yatak(70, 560, 520)]
        o += [kisi("kerem_on_duz", 640, 590, boy=330)]
    elif t == "kahvalti":
        o += [parca("ap_mutfak", 400, 600, yukseklik=600), ik.masa(330, 450, 330, 595), esya("ekmek", 420, 452, 50), esya("sut", 560, 452, 70), kisi("kerem_yan_oturan", 250, 595, boy=320)]
    elif t == "okul":
        o += [gok(800, 600, "#EAF4FB"), rect(-5, 520, 810, 90, P["yer_gri"]), esya("okul", 560, 525, 280), kisi("kerem_yan_yuruyen", 230, 595, boy=320)]
    elif t == "ogle":
        o += [rect(-5, -5, 810, 610, "#FBF4E6", sw=0.01), rect(-5, 540, 810, 70, P["acik_kahve"]), esya("kantin_tezgah", 600, 595, 250),
              ik.masa(150, 450, 260, 595), esya("sandvic", 280, 452, 60), kisi("kerem_yan_oturan", 100, 595, boy=320)]
    elif t == "oyun":
        o += [parca("ap_park", 400, 600, yukseklik=600), kisi("kerem_yan_yuruyen", 320, 595, boy=320), esya("futbol_topu", 440, 592, 50)]
    elif t == "odev":
        o += [gok(800, 600, "#F7E3CF"), rect(-5, 520, 810, 90, P["acik_kahve"]), pencere(560, 90, 180, 160, gok_renk="#F2B880"),
              ik.masa(330, 430, 300, 595), esya("kitap_acik", 450, 432, 55), kisi("kerem_yan_oturan", 250, 595, boy=320)]
    elif t == "tv":
        o += [parca("ap_salon", 400, 600, yukseklik=600), televizyon(620, 560, 200, ekran=lambda x, y, b: canavar(x, y + b * .5, b, "#7FC8E8")), kisi("kerem_yan_oturan", 330, 595, boy=320)]
    elif t == "yat":
        o += [gok(800, 600, "#2E3B5C"), rect(-5, 520, 810, 90, "#6B5A4A"), pencere(520, 80, 200, 170, gok_renk="#1F2A44"), ay(620, 150, 30), yatak(70, 560, 560, uyuyan="kerem")]
    if saat_h is not None: o += [circle(720, 70, 62, "#FFFFFF", sw=0.01), saat(720, 70, 55, saat_h, 0)]
    return o


def V02():  # günlük rutin (6 panel, sırayla): kalk 7, kahvaltı 8, okul 9, öğle 12, ödev 6, yat 10
    return izgara([_rutin(t, h) for t, h in (("kalk", 7), ("kahvalti", 8), ("okul", 9), ("ogle", 12), ("odev", 6), ("yat", 10))], 3, 800, 600, bant=80)


def V03():  # sıralama (karışık, saatsiz): [ödev] [kalkma] [yatma] [okula gitme] → doğru 2-4-1-3
    return paneller([_rutin(t) for t in ("odev", "kalk", "yat", "okul")], 800, 600, bant=90)


def _vakit(v):
    g = {"sabah": "#FFF1D6", "ogle": "#D6EEFA", "ogleden_sonra": "#F7D2B0", "gece": "#2E3B5C"}[v]
    o = [gok(800, 600, g), rect(-5, 500, 810, 110, P["cimen"] if v != "gece" else "#4E6B4A")]
    if v == "sabah": o += [gunes(130, 430, 55)]
    elif v == "ogle": o += [gunes(400, 80, 55)]
    elif v == "ogleden_sonra": o += [gunes(650, 260, 55)]
    else: o += [ay(650, 110, 40)] + [circle(x, y, 5, "#FFF6C8", sw=0.01) for x, y in ((120, 80), (300, 140), (480, 60))]
    o.append(esya("mustakil_ev", 300, 505, 260))
    return o


def V04():  # günün bölümleri: sabah (güneş doğuda), öğle (tepede), öğleden sonra (batıya iniyor), gece (ay)
    return paneller([_vakit(v) for v in ("ogleden_sonra", "gece", "sabah", "ogle")], 800, 600, bant=90)


def V05():  # Kerem'in günü tablosu: 6 satır; solda saat, ortada boş satır, sağda etkinlik ikonu
    s = Sahne(W, 1300)
    satir = [(7, lambda x, y: yatak(x - 120, y + 50, 240)), (8, lambda x, y: esya("sut", x, y + 55, 110)), (9, lambda x, y: esya("okul", x, y + 55, 110)),
             (12, lambda x, y: esya("sandvic", x, y, 90, capa="merkez")), (4, lambda x, y: esya("futbol_topu", x, y, 100, capa="merkez")), (9, lambda x, y: gece_ikon(x, y, 120))]
    for i, (h, fn) in enumerate(satir):
        y = 30 + i * 210
        s.ekle(rect(200, y, 1200, 190, "#FFFFFF" if i % 2 else "#F7FAFC", rx=16, sw=2.5), saat(320, y + 95, 75, h, 0), fn(1250, y + 95))
        s.ekle(rect(460, y + 55, 600, 80, "#F2F4F6", rx=10, sw=1.5)); s.etiket_bandi(460, y + 55, 600, 80)
    return s


def V06():  # haftalık: Cumartesi anneyle alışveriş, Pazar kahvaltı, hafta içi okul
    return takvim7(["okul", "okul", "okul", "okul", "okul", "alisveris_sepeti", "yemek_sofrasi"], vurgu=5)


def V07():  # kahvaltı: mutfakta anne ve Kerem; masada ekmek, süt; duvar saati 8
    s = Sahne(W, H); s.ekle(arka("ap_mutfak"))
    s.ekle(ik.masa(560, 660, 520, ZEMIN), esya("ekmek", 680, 662, 70), esya("sut", 860, 662, 100), esya("elma", 980, 662, 55))
    s.ekle(kisi("kerem_yan_oturan", 470, ZEMIN), kisi("anne_yan_duz", 1280, ZEMIN, ayna=True))
    s.ekle(circle(1450, 110, 85, "#FFFFFF", sw=0.01), saat(1450, 110, 78, 8, 0))
    return s


def V08():  # öğleden sonra parkta: Ece ve Ayşe ip atlıyor, Kerem topla; direkteki saat 4
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(rect(1390, 180, 16, 710, P["koyu_gri"], sw=2), circle(1398, 160, 90, P["koyu_gri"], sw=2), saat(1398, 160, 78, 4, 0))
    s.ekle(kisi("ece_on_duz", 350, 890), esya("ip_atlama", 470, 885, 100), kisi("ayse_on_gosteren", 650, 890), kisi("kerem_yan_yuruyen", 1000, 890), esya("futbol_topu", 1140, 885, 70))
    return s


def V09():  # akşam ödev: Ayşe masasında ders çalışıyor; pencerede akşam; duvar saati 6
    s = Sahne(W, H); s.ekle(gok(W, H, "#F7E9DA"), rect(-5, 860, W + 10, 60, P["acik_kahve"]), pencere(1100, 140, 340, 280, gok_renk="#F2B880"))
    s.ekle(gunes(1350, 380, 40), rect(1092, 132, 356, 296, "none", sw=4))
    s.ekle(kisi("ayse_yan_oturan", 480, ZEMIN), ik.masa(560, 690, 420, ZEMIN), esya("kitap_acik", 700, 692, 70), ansiklopedi(820, 650, 90, 40, renk=P["mavi"]), esya("kalem", 760, 692, 60))
    s.ekle(saat(300, 170, 85, 6, 0))
    return s


def V10():  # gece: Yusuf yatakta uyuyor; pencerede ay; komodinde saat 10
    s = Sahne(W, H); s.ekle(gok(W, H, "#3B4A6B"), rect(-5, 860, W + 10, 60, "#6B5A4A"), pencere(1050, 120, 320, 260, gok_renk="#1F2A44"), ay(1250, 200, 40))
    s.ekle(yatak(150, 860, 900, uyuyan="yusuf"), rect(1180, 700, 200, 185, P["kahve"]), saat(1280, 620, 75, 10, 0))
    return s


def V11():  # iki çocuğun günü: satır = kalkış, okul, yatma; sütun Ece / Kerem saatleri
    s = Sahne(W, 1100); x0, y0, cw, ch = 200, 30, 400, 250
    s.ekle(rect(x0 + cw, y0, cw, 160, "#FFF8E6", sw=2.5), portre("ece", x0 + cw * 1.5, y0 + 80, 65))
    s.ekle(rect(x0 + 2 * cw, y0, cw, 160, "#FFF8E6", sw=2.5), portre("kerem", x0 + cw * 2.5, y0 + 80, 65))
    ver = [(lambda x, y: yatak(x - 130, y + 60, 260), 7, 8), (lambda x, y: esya("okul", x, y + 70, 140), 8, 9), (lambda x, y: gece_ikon(x, y, 150), 9, 10)]
    for r, (fn, a, b) in enumerate(ver):
        y = y0 + 160 + r * ch
        s.ekle(rect(x0, y, cw, ch, "#EAF2FA", sw=2.5), fn(x0 + cw / 2, y + ch / 2))
        for c, h in enumerate((a, b)): s.ekle(rect(x0 + (c + 1) * cw, y, cw, ch, "#FFFFFF", sw=2.5), saat(x0 + (c + 1.5) * cw, y + ch / 2, 95, h, 0))
    return s


def V12():  # grafik: kaç öğrenci saat kaçta yatıyor (8: 5, 9: 12, 10: 7); sütun altında saat
    s = Sahne(W, 1000); deg = [5, 12, 7]; hs = [8, 9, 10]
    gx, gy, gw, gh = 180, 40, 1300, 660
    for i in range(13): s.ekle(line(gx, gy + gh - gh * i / 12, gx + gw, gy + gh - gh * i / 12, sw=1.2, color=P["acik_gri"]))
    bw = gw / 3
    for i, (d, h) in enumerate(zip(deg, hs)):
        bh = gh * d / 12
        s.ekle(rect(gx + i * bw + bw * .28, gy + gh - bh, bw * .44, bh, P["mor"], sw=2.5), saat(gx + (i + .5) * bw, gy + gh + 140, 105, h, 0))
    s.ekle(line(gx, gy, gx, gy + gh, sw=3), line(gx, gy + gh, gx + gw, gy + gh, sw=3))
    return s


if __name__ == "__main__":
    calistir_hepsi(globals(), OUT, KOD, sys.argv)
