"""HB.1.3.3 Aile bireylerinin görev ve sorumluluklarını çözümleyebilme · 1. sınıf, 16-18. hafta."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
from ilk import *
from vektorkit.nesne import okul_sirasi_yan

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KOD = "HB.1.3.3"
LW, LH, ZY = 800, 620, 540
_yy = [0]


def yetiskin_yuz(ad, cx, cy, r, k=7.6, dy=0.08):
    _yy[0] += 1; i = _yy[0]
    B = r * k
    ic = kisi(f"{ad}_on_duz", cx, cy - dy * B + B, B)
    return (f'<clipPath id="yy{i}"><circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}"/></clipPath>'
            + circle(cx, cy, r, "#EAF4FB", sw=0.01) + f'<g clip-path="url(#yy{i})">{ic}</g>'
            + circle(cx, cy, r, "none", sw=4, extra=f'style="stroke:{P["koyu_gri"]}"'))


# ---- kodla çizilen ev eşyaları (kütüphanede yok)
def supurge(x, zy, h=260, aci=0):
    g = [line(x, zy - h, x, zy - 70, sw=10, color=P["kahve"]),
         poly([(x - 55, zy), (x + 55, zy), (x + 30, zy - 75), (x - 30, zy - 75)], P["sari"], sw=4)]
    g += [line(x + d, zy - 70, x + d * 1.6, zy, sw=2, color=P["koyu_gri"]) for d in (-20, -7, 7, 20)]
    return f'<g transform="rotate({aci} {x} {zy})">' + "".join(g) + "</g>"


def sulama_kabi(x, y, s=1.0, renk=None):
    renk = renk or P["yesil"]
    return "".join([path(f"M{x-50*s},{y} L{x+40*s},{y} L{x+35*s},{y-70*s} L{x-45*s},{y-70*s} Z", renk, sw=4),
                    line(x + 35 * s, y - 50 * s, x + 95 * s, y - 95 * s, sw=12 * s, color=renk),
                    path(f"M{x-35*s},{y-70*s} Q{x-5*s},{y-120*s} {x+25*s},{y-70*s}", "none", sw=6)])


def saksi(x, zy, h=170):
    return "".join([path(f"M{x-45},{zy} L{x+45},{zy} L{x+55},{zy-70} L{x-55},{zy-70} Z", "#C8734A", sw=4),
                    line(x, zy - 70, x, zy - h, sw=8, color=P["yesil"]),
                    ellipse(x - 28, zy - h + 40, 30, 14, P["yesil"], sw=3), ellipse(x + 28, zy - h + 20, 30, 14, P["yesil"], sw=3),
                    circle(x, zy - h, 22, "#F48FB1", sw=3), circle(x, zy - h, 9, P["sari"], sw=2)])


def tabak_yigini(x, y, n=4, w=120):
    return "".join(ellipse(x, y - i * 14, w / 2, 14, P["beyaz"], sw=3) for i in range(n))


def mama_kabi(x, zy, dolu=True):
    g = [path(f"M{x-55},{zy} L{x+55},{zy} L{x+45},{zy-35} L{x-45},{zy-35} Z", P["kirmizi"], sw=4)]
    if dolu:
        g += [circle(x + dx, zy - 40, 9, P["kahve"], sw=2) for dx in (-25, -8, 9, 26, 0, 17, -16)]
    return "".join(g)


def oyuncak_kutusu(x, zy, w=220, h=140):
    return rect(x - w / 2, zy - h, w, h, "#7FB3D5", rx=8, sw=4) + rect(x - w / 2 - 10, zy - h - 18, w + 20, 22, "#5D9BC4", rx=6, sw=4)


def daginik_oyuncaklar(x0, zy):
    return [esya("top_oyuncak", x0, zy, 60), esya("oyuncak_araba", x0 + 150, zy, 55), esya("lego", x0 + 280, zy, 45),
            esya("bebek_oyuncak", x0 + 380, zy, 80), kagit_top(x0 + 70, zy - 10)]


# ---- simgeler (çizelge sütunları)
def simge(tur, cx, cy):
    if tur == "supurge":  return supurge(cx, cy + 55, 120, 20)
    if tur == "sulama":   return sulama_kabi(cx - 10, cy + 40, 0.75)
    if tur == "tabak":    return tabak_yigini(cx, cy + 30, 4, 110)
    if tur == "mama":     return mama_kabi(cx, cy + 30)
    if tur == "oyuncak":  return oyuncak_kutusu(cx, cy + 45, 130, 80) + esya("top_oyuncak", cx - 25, cy - 22, 38)


def V01():  # aile görev çizelgesi: satır = aile bireyi, sütun = görev; tik ile kimin ne yaptığı
    s = Sahne(W, H); s.ekle(rect(0, 0, W, H, "#FBF3E4", sw=0.01))
    x0, y0, cw, rh = 330, 70, 250, 160
    gorevler = ["sulama", "tabak", "mama", "supurge", "oyuncak"]
    cw = (W - x0 - 40) / len(gorevler)
    s.ekle(rect(40, y0, W - 80, 150, "#E8DCC6", sw=3))
    for j, g in enumerate(gorevler):
        s.ekle(simge(g, x0 + cw * j + cw / 2, y0 + 75))
    satir = [("anne", None), ("baba", None), ("ece", "c"), ("kerem", "c")]
    isaret = {0: [1], 1: [3], 2: [0, 4], 3: [2, 4]}
    for i, (ad, t) in enumerate(satir):
        y = y0 + 150 + rh * i
        s.ekle(rect(40, y, W - 80, rh, "#FFFFFF" if i % 2 else "#F6F0E4", sw=3))
        s.ekle(yuz_kirp(ad, 120, y + rh / 2, 62) if t else yetiskin_yuz(ad, 120, y + rh / 2, 62))
        s.ekle(etiket := rect(200, y + rh / 2 - 28, 110, 56, P["beyaz"], rx=8, sw=2))
        for j in isaret[i]:
            s.ekle(tik(x0 + cw * j + cw / 2, y + rh / 2, 44))
    for j in range(len(gorevler) + 1):
        s.ekle(line(x0 + cw * j, y0, x0 + cw * j, y0 + 150 + rh * 4, sw=3, color=P["koyu_gri"]))
    s.kaydet(OUT + f"{KOD}_V01")


def V02():  # Ece odasını topluyor: eğilmiş, yerdeki oyuncakları kutuya koyuyor
    s = Sahne(W, H); s.ekle(*ic_mekan(W, H, 790, duvar="#EEF3E2", taban=P["ahsap"]))
    s.ekle(oyuncak_kutusu(330, 800, 260, 170), esya("bebek_oyuncak", 290, 625, 70), esya("top_oyuncak", 380, 630, 50))
    s.ekle(esya("oyuncak_araba", 620, 800, 55), esya("lego", 760, 800, 45), kagit_top(860, 790))
    s.ekle(kisi("ece_yan_egilmis", 1000, 800, ayna=True))
    s.kaydet(OUT + f"{KOD}_V02")


def V03():  # dört panel: her aile bireyi bir görevde (ilişkilendirme); bantlar boş
    a = ic_mekan(LW, LH, ZY, duvar="#FBF3E4") + [saksi(560, ZY + 5, 220), kisi("dede_yan_duz", 330, ZY + 5, 500),
                                               sulama_kabi(410, 350, 0.8)]
    b = ic_mekan(LW, LH, ZY, duvar="#F3E9DA") + [okul_sirasi_yan(330, ZY + 5, 300, 200), tabak_yigini(440, ZY - 205, 4, 120),
                                               kisi("kerem_yan_duz", 220, ZY + 5, 400)]
    c = ic_mekan(LW, LH, ZY, duvar="#EEF3E2") + [mama_kabi(470, ZY + 5), esya("kedi", 610, ZY + 5, 120, ayna=True),
                                               kisi("ayse_yan_egilmis", 300, ZY + 5, 360)]
    d = ic_mekan(LW, LH, ZY, duvar="#FBF3E4") + [supurge(330, ZY + 5, 300, 15), kisi("baba_yan_duz", 300, ZY + 5, 500),
                                               kagit_top(520, ZY - 15), kagit_top(600, ZY - 10, 20)]
    izgara([a, b, c, d], 2, LW, LH).kaydet(OUT + f"{KOD}_V03")


def V04():  # karşılaştırma: (a) dağınık oda, Kerem oturup bakıyor (b) toplanmış oda
    a = ic_mekan(LW, LH, ZY, duvar="#EEF3E2") + daginik_oyuncaklar(230, ZY + 5) + [oyuncak_kutusu(150, ZY + 5, 180, 120),
                                                                                kisi("kerem_yan_oturan", 720, ZY + 5, 380, ayna=True)]
    b = ic_mekan(LW, LH, ZY, duvar="#EEF3E2") + [oyuncak_kutusu(180, ZY + 5, 180, 120), esya("top_oyuncak", 150, ZY - 135, 50),
                                               esya("bebek_oyuncak", 215, ZY - 125, 60), kisi("kerem_yan_oturan", 680, ZY + 5, 380, ayna=True)]
    paneller([a, b], LW, LH).kaydet(OUT + f"{KOD}_V04")


def V05():  # sorumluluk sonucu: (a) kedi boş kap başında, Ayşe uzakta oynuyor (b) Ayşe mama koymuş, kedi yiyor
    a = ic_mekan(LW, LH, ZY, duvar="#FBF3E4") + [mama_kabi(250, ZY + 5, dolu=False), esya("kedi", 400, ZY + 5, 120, ayna=True),
                                               kisi("ayse_yan_duz", 650, ZY + 5, 400), esya("top_oyuncak", 740, ZY + 5, 50)]
    b = ic_mekan(LW, LH, ZY, duvar="#FBF3E4") + [mama_kabi(250, ZY + 5), esya("kedi", 400, ZY + 5, 120, ayna=True),
                                               kisi("ayse_yan_egilmis", 120, ZY + 5, 360)]
    paneller([a, b], LW, LH).kaydet(OUT + f"{KOD}_V05")


def V06():  # sofra kurma iş birliği: anne yemek getiriyor, Yusuf tabak taşıyor, baba oturmuş bekliyor? -> hayır: herkes yardım ediyor
    s = Sahne(W, H); s.ekle(*ic_mekan(W, H, 790, duvar="#F3E9DA", taban=P["ahsap"]))
    s.ekle(okul_sirasi_yan(560, 795, 520, 260), tabak_yigini(700, 528, 2, 110), esya("salata", 860, 535, 70))
    s.ekle(kisi("anne_yan_duz", 1450, 795, ayna=True), esya("ekmek", 1335, 560, 45),
           kisi("yusuf_yan_duz", 330, 795), tabak_yigini(440, 520, 4, 120),
           kisi("baba_yan_duz", 1200, 795, ayna=True), esya("meyve_suyu", 1085, 560, 70))
    s.kaydet(OUT + f"{KOD}_V06")


calistir([V01, V02, V03, V04, V05, V06], sys.argv)
onizleme(OUT, KOD)
