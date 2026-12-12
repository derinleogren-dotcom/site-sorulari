"""HB.1.2.2 Kişisel alan sınırlarını koruyabilme · 1. sınıf, 8. hafta."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
from ilk import *
from vektorkit.nesne import okul_sirasi_yan

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KOD = "HB.1.2.2"
LW, LH, ZY = 800, 620, 540


def V01():  # mesafe: (a) Kerem Ece'ye çok yakın (b) bir kol boyu uzakta
    a = dis_mekan(LW, LH, ZY, zemin=P["yer_gri"]) + [kisi("ece_yan_duz", 330, ZY + 5, 440), kisi("kerem_yan_duz", 440, ZY + 5, 440, ayna=True)]
    b = dis_mekan(LW, LH, ZY, zemin=P["yer_gri"]) + [kisi("ece_yan_duz", 250, ZY + 5, 440), kisi("kerem_yan_duz", 540, ZY + 5, 440, ayna=True)]
    paneller([a, b], LW, LH).kaydet(OUT + f"{KOD}_V01")


def tik_tik(x, y):
    out = []
    for k in range(3):
        r = 25 + k * 22
        out.append(path(f"M{x + r * math.cos(math.radians(-40))},{y + r * math.sin(math.radians(-40))} A{r},{r} 0 0,1 "
                        f"{x + r * math.cos(math.radians(40))},{y + r * math.sin(math.radians(40))}", "none", sw=4))
    return "\n".join(out)


def V02():  # kapıyı çalma: Yusuf kapalı kapının önünde, kapıda vuruş çizgileri
    s = Sahne(W, H); s.ekle(*ic_mekan(W, H, 790, duvar="#F3E9DA", taban=P["acik_gri"]))
    s.ekle(rect(800, 240, 280, 555, P["kahve"], rx=4, sw=4), circle(1040, 540, 12, P["sari"], sw=2))
    s.ekle(kisi("yusuf_yan_duz", 650, 795))
    s.ekle("\n".join(path(f"M{760 - k * 22},{470 - k * 15} Q{740 - k * 22},{520} {760 - k * 22},{570 + k * 15}", "none", sw=4) for k in range(3)))
    s.kaydet(OUT + f"{KOD}_V02")


def V03():  # kişisel eşyalar ızgarası: diş fırçası, havlu, top, kitap
    L, Hh = 600, 420
    def k(ad, h): return [rect(-5, -5, L + 10, Hh + 10, "#FFFFFF", sw=0.01), esya(ad, L / 2, Hh / 2 + 10, h, capa="merkez")]
    izgara([k("dis_fircasi", 300), k("havlu", 230), k("futbol_topu", 220), k("kitap_acik", 170)], 4, L, Hh, bant=80).kaydet(OUT + f"{KOD}_V03")


def V04():  # izin isteme: boya kalemleri Kerem'in önünde; Ayşe soruyor (balon)
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(okul_sirasi_yan(560, 885, 480, 240), esya("boya_kalemi", 700, 633, 100))
    s.ekle(kisi("kerem_yan_oturan", 470, 885), kisi("ayse_yan_oturan", 1130, 885, ayna=True))
    s.ekle(balon(1020, 200, 360, 120, 1110, 470)); s.etiket_bandi(1020, 200, 360, 120)
    s.kaydet(OUT + f"{KOD}_V04")


def V05():  # kişisel alan halkaları (kuşbakışı): Ece ve Ayşe'nin halkaları ayrı; Kerem ve Yusuf'unki iç içe
    s = Sahne(W, 900)
    s.ekle(rect(60, 60, 1480, 780, "#F4F8EC", rx=20, sw=3))
    for x, y, ad in [(300, 300, "ece"), (620, 600, "ayse"), (1050, 380, "kerem"), (1200, 450, "yusuf")]:
        s.ekle(circle(x, y, 150, "none", sw=4, extra=f'stroke-dasharray="16 12" style="stroke:{GOMLEK[ad]}"'), ust_cocuk(x, y, ad, 38))
    s.kaydet(OUT + f"{KOD}_V05")


def V06():  # sırada mesafe: (a) lavabo sırasında itişerek sıkışmış (b) aralıklı bekleme
    def p(araliklar):
        out = ic_mekan(LW, LH, ZY, duvar="#EAF5F5", taban=P["acik_gri"]) + [lavabo(680, ZY + 5, 0.9)]
        x = 520
        for ad, d in zip(["ece", "kerem", "ayse"], araliklar):
            out.append(kisi(f"{ad}_yan_duz", x, ZY + 5, 380)); x -= d
        return out
    paneller([p([70, 70, 70]), p([180, 180, 180])], LW, LH).kaydet(OUT + f"{KOD}_V06")


calistir([V01, V02, V03, V04, V05, V06], sys.argv)
