"""HB.1.2.1 Sağlıklı büyüme ve gelişme için yapılması gerekenleri belirleyebilme · 1. sınıf, 7. hafta."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
from ilk import *
from vektorkit.nesne import okul_sirasi_yan

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KOD = "HB.1.2.1"
LW, LH, ZY = 800, 620, 540


def V01():  # sağlıklı mı: sebze tabağı, abur cubur, süt, elma, pasta, su matarası
    L, Hh = 500, 380
    def k(ad, h): return [rect(-5, -5, L + 10, Hh + 10, "#FFFFFF", sw=0.01), esya(ad, L / 2, Hh / 2 + 10, h, capa="merkez")]
    izgara([k("sebze_tabak", 200), k("abur_cubur", 220), k("sut", 230), k("elma", 190), k("kek", 200), k("su_matarasi", 260)],
           3, L, Hh, bant=80).kaydet(OUT + f"{KOD}_V01")


def kutu(icerik):
    out = [rect(-5, -5, LW + 10, LH + 10, "#F7FAFC", sw=0.01), rect(110, 180, 580, 340, "#9FD38A", rx=30, sw=4),
           rect(140, 210, 520, 280, "#EAF6E3", rx=20, sw=3), rect(110, 60, 580, 110, "#9FD38A", rx=30, sw=4)]
    for i, (ad, h) in enumerate(icerik):
        out.append(esya(ad, 240 + i * 160, 470, h))
    return out


def V02():  # iki beslenme kutusu: (a) sandviç, elma, su (b) abur cubur, kek, abur cubur
    paneller([kutu([("sandvic", 110), ("elma", 120), ("su_matarasi", 220)]), kutu([("abur_cubur", 150), ("kek", 120), ("abur_cubur", 150)])],
             LW, LH).kaydet(OUT + f"{KOD}_V02")


def V03():  # diş fırçalama: sabah 07.30 ve akşam 21.00 (iki panel), Ece lavaboda eğilmiş, fırça elinin hizasında
    def p(sa, dk, gece):
        duvar = "#3D4A6B" if gece else "#EAF5F5"
        out = ic_mekan(LW, LH, ZY, duvar=duvar, taban=P["acik_gri"]) + [lavabo(560, ZY + 5), esya("dis_fircasi", 470, ZY - 290, 80),
                                                                         kisi("ece_yan_egilmis", 360, ZY + 5, 430)]
        out += [rect(40, 40, 180, 180, duvar, sw=0.01), saat(130, 130, 75, sa, dk)]
        if gece: out.append(esya("ay_hilal_ilk", 690, 110, 90, capa="merkez"))
        else: out.append(gunes_kucuk(690, 110))
        return out
    paneller([p(7, 30, False), p(9, 0, True)], LW, LH).kaydet(OUT + f"{KOD}_V03")


def gunes_kucuk(x, y, r=45):
    import math
    out = [circle(x, y, r, P["sari"], sw=3)]
    for k in range(10):
        a = math.radians(k * 36)
        out.append(line(x + (r + 10) * math.cos(a), y + (r + 10) * math.sin(a), x + (r + 30) * math.cos(a), y + (r + 30) * math.sin(a), sw=4, color=P["turuncu"]))
    return "\n".join(out)


def V04():  # oyundan sonra su içme: güneşli bahçe, Kerem'in elinde/ yanında su matarası, yerde top
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(gunes_kucuk(1420, 110, 60))
    s.ekle(kisi("kerem_yan_duz", 760, 880), esya("su_matarasi", 890, 700, 120), esya("futbol_topu", 1050, 880, 75))
    s.kaydet(OUT + f"{KOD}_V04")


def V05():  # hareket mi değil mi: ip, top, bisiklet, tablet/telefon
    L, Hh = 600, 420
    def k(ad, h): return [rect(-5, -5, L + 10, Hh + 10, "#FFFFFF", sw=0.01), esya(ad, L / 2, Hh / 2 + 10, h, capa="merkez")]
    izgara([k("ip_atlama", 280), k("futbol_topu", 220), k("bisiklet", 260), k("akilli_telefon", 290)], 4, L, Hh, bant=80).kaydet(OUT + f"{KOD}_V05")


def V06():  # kahvaltı sofrası: masada süt, ekmek, salata, meyve sepeti; Ayşe ve annesi oturuyor
    s = Sahne(W, H); s.ekle(arka("ap_mutfak"))
    s.ekle(okul_sirasi_yan(560, 885, 480, 240), esya("sut", 640, 633, 110), esya("ekmek", 760, 633, 60), esya("salata", 880, 633, 80),
           esya("meyve_sepeti", 990, 633, 80))
    s.ekle(kisi("ayse_yan_oturan", 470, 885), kisi("anne_yan_oturan", 1150, 885, ayna=True))
    s.kaydet(OUT + f"{KOD}_V06")


def V07():  # büyüme: Kerem 3 yıl (soldan sağa boyu artıyor: 290, 350, 410); arkada cetvel çizgileri
    s = Sahne(W, H)
    s.ekle(*ic_mekan(W, H, 800, duvar="#EEF3F8"))
    for k in range(0, 501, 50): s.ekle(line(100, 800 - k, 1500, 800 - k, sw=1.5, color="#C9D3DE", extra='stroke-dasharray="8 10"'))
    for i, b in enumerate([290, 350, 410]):
        s.ekle(kisi("kerem_on_duz", 400 + i * 400, 805, b)); s.etiket_bandi(400 + i * 400 - 120, 815, 240, 70)
    s.kaydet(OUT + f"{KOD}_V07")


def V08():  # resim grafiği: sınıfın sevdiği meyve: elma 5, armut 3, muz 4; satır başında meyve
    s = Sahne(W, 760)
    s.ekle(rect(40, 40, 1520, 680, P["beyaz"], sw=3))
    for i, (ad, n) in enumerate([("elma", 5), ("armut", 3), ("muz", 4)]):
        y = 40 + i * 227
        if i: s.ekle(line(40, y, 1560, y, sw=2.5))
        s.ekle(rect(40, y, 240, 227, "#FFF6DA", sw=3), esya(ad, 160, y + 113, 130, capa="merkez"))
        for k in range(n): s.ekle(bas_simge(400 + k * 170, y + 120, 60, [P["sac_kahve"], P["sac_siyah"], P["sac_sari"]][k % 3]))
    s.kaydet(OUT + f"{KOD}_V08")


calistir([V01, V02, V03, V04, V05, V06, V07, V08], sys.argv)
