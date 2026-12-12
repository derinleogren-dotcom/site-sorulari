"""E4.4 Free Time (2018 programı): sevdiği/sevmediği etkinlikler (I like/dislike…, Do you like…?), açıklama isteme (Pardon me? Say that again, please).
Etkinlikler: drawing, flying a kite, playing marbles, chess, table tennis, football, reading comics, riding a bike, watching cartoons, swimming, learning English.
Çalıştır: python3 -I sahneler.py [V01 V02 ...]"""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
from ilk_ing import *
from vektorkit.gok import gunes

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "E4.4"
ZEMIN = 885


def hobi(ad, cx, cy, b):
    if ad == "resim": return esya("boya_paleti", cx, cy, b * .7, capa="merkez")
    if ad == "ucurtma": return esya("ucurtma", cx, cy, b * .85, capa="merkez")
    if ad == "misket": return esya("torba_bilye", cx, cy, b * .8, capa="merkez")
    if ad == "satranc": return esya("satranc", cx, cy, b * .7, capa="merkez")
    if ad == "masa_tenisi": return raket(cx - b * .08, cy, b * .9)
    if ad == "futbol": return esya("futbol_topu", cx, cy, b * .75, capa="merkez")
    if ad == "cizgi_roman": return esya("kitap_acik", cx, cy, b * .65, capa="merkez")
    if ad == "bisiklet": return esya("bisiklet", cx, cy, b * .75, capa="merkez")
    if ad == "cizgi_film": return televizyon(cx, cy + b * .45, b * .95, ekran=lambda x, y, s: canavar(x, y + s * .5, s, "#F4B6C2"))
    if ad == "yuzme": return yuzme_ikon(cx, cy, b)
    if ad == "ingilizce": return bayrak("GBR", cx - b * .42, cy - b * .21, b * .84)
    return ""


HOBI8 = ["resim", "ucurtma", "misket", "satranc", "masa_tenisi", "futbol", "cizgi_roman", "bisiklet"]


def V01():  # hobi kartları (10)
    ad = HOBI8 + ["cizgi_film", "yuzme"]
    return izgara([[rect(-5, -5, 410, 410, "#FFFFFF", sw=0.01), hobi(a, 200, 200, 290)] for a in ad], 5, 400, 400, bant=70)


def V02():  # parkta serbest zaman: Ece uçurtma uçuruyor (ip elinde), Kerem top, Yusuf bisikletin yanında, Ayşe bankta kitap
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(kisi("ece_on_gosteren", 280, 890), esya("ucurtma", 160, 260, 170), line(176, 505, 165, 300, sw=2.5))
    s.ekle(kisi("kerem_yan_yuruyen", 640, 890), esya("futbol_topu", 780, 885, 70))
    s.ekle(kisi("yusuf_on_duz", 1000, 890), esya("bisiklet", 1170, 890, 220))
    s.ekle(kisi("ayse_yan_oturan", 1420, 890, ayna=True), esya("kitap_acik", 1350, 730, 60))
    return s


def V03():  # likes/dislikes tablosu: 4 çocuk × satranç, futbol, resim, misket; gülen/üzgün yüz
    s = Sahne(W, 1100); x0, y0, cw, ch = 100, 40, 280, 205
    hs = ["satranc", "futbol", "resim", "misket"]
    ver = {"ece": "umm u", "kerem": "mmuu", "ayse": "mumu", "yusuf": "uumm"}
    ver["ece"] = "ummu"
    for c, a in enumerate(hs): s.ekle(rect(x0 + (c + 1) * cw, y0, cw, ch, P["acik_mavi"], sw=2.5), hobi(a, x0 + (c + 1.5) * cw, y0 + ch / 2, 170))
    for r, (k, v) in enumerate(ver.items()):
        y = y0 + (r + 1) * ch
        s.ekle(rect(x0, y, cw, ch, "#FFF8E6", sw=2.5), portre(k, x0 + cw / 2, y + ch / 2, 80))
        for c, d in enumerate(v):
            s.ekle(rect(x0 + (c + 1) * cw, y, cw, ch, "#FFFFFF", sw=2.5), ik.yuz(x0 + (c + 1.5) * cw, y + ch / 2, 55, "mutlu" if d == "m" else "uzgun"))
    return s


def V04():  # salonda Kerem televizyonda çizgi film izliyor; Ece masada resim yapıyor
    s = Sahne(W, H); s.ekle(arka("ap_salon"))
    s.ekle(televizyon(1350, 760, 300, ekran=lambda x, y, b: canavar(x, y + b * .5, b, "#7FC8E8")), rect(1220, 760, 260, 125, P["kahve"]))
    s.ekle(kisi("kerem_yan_oturan", 950, ZEMIN))
    s.ekle(kisi("ece_yan_oturan", 230, ZEMIN), ik.masa(310, 695, 280, ZEMIN), esya("boya_paleti", 470, 697, 50))
    return s


def V05():  # hafta sonu planı: Cumartesi/Pazar × sabah/öğleden sonra (4 hücre, ikonlu); başlıklar boş
    s = Sahne(W, 1000); x0, y0 = 300, 40
    s.ekle(rect(x0, y0, 1100, 920, "#FFFFFF", rx=18, sw=3))
    for c in range(2): s.ekle(rect(x0 + 260 + c * 420, y0, 420, 110, "#F6C3D0", sw=2.5)); s.etiket_bandi(x0 + 260 + c * 420, y0, 420, 110)
    for r, (sa, renk) in enumerate([(10, "#FFF1D6"), (15, "#D6EEFA")]):
        y = y0 + 110 + r * 405
        s.ekle(rect(x0, y, 260, 405, renk, sw=2.5), saat(x0 + 130, y + 200, 90, sa, 0))
    for (r, c), a in {(0, 0): "masa_tenisi", (0, 1): "bisiklet", (1, 0): "cizgi_film", (1, 1): "ucurtma"}.items():
        x = x0 + 260 + c * 420; y = y0 + 110 + r * 405
        s.ekle(rect(x, y, 420, 405, "#FFFFFF", sw=2.5), hobi(a, x + 210, y + 200, 260))
    return s


def V06():  # grafik: sınıfın en sevdiği etkinlik (futbol 9, resim 6, satranç 4, bisiklet 7, çizgi film 8)
    s = Sahne(W, 1000); deg = [9, 6, 4, 7, 8]; hs = ["futbol", "resim", "satranc", "bisiklet", "cizgi_film"]
    gx, gy, gw, gh = 160, 40, 1360, 700
    for i in range(11): s.ekle(line(gx, gy + gh - gh * i / 10, gx + gw, gy + gh - gh * i / 10, sw=1.2, color=P["acik_gri"]))
    bw = gw / 5
    for i, (d, a) in enumerate(zip(deg, hs)):
        bh = gh * d / 10
        s.ekle(rect(gx + i * bw + bw * .25, gy + gh - bh, bw * .5, bh, P["yesil"], sw=2.5), hobi(a, gx + (i + .5) * bw, gy + gh + 130, 170))
    s.ekle(line(gx, gy, gx, gy + gh, sw=3), line(gx, gy + gh, gx + gw, gy + gh, sw=3))
    return s


def V07():  # düşünce balonları: sevmediği şey (ikon + çarpı): Ece misket, Kerem resim, Ayşe futbol, Yusuf satranç
    s = Sahne(W, H); s.ekle(gok(W, H, "#F4F7FA"), rect(-5, 860, W + 10, 60, P["yer_gri"]))
    for i, (ad, a) in enumerate([("ece", "misket"), ("kerem", "resim"), ("ayse", "futbol"), ("yusuf", "satranc")]):
        x = 230 + i * 380; s.ekle(kisi(f"{ad}_on_duz", x, 885, boy=470))
        s.ekle(ik.dusunce_balonu(x - 160, 50, 320, 230, x + 10, 370, hobi(a, x - 30, 165, 130) + carpi(x + 80, 175, 45)))
    return s


def ses_dalgasi(x, y, n=3, yon=1):
    return "".join(path(f"M{f(x + yon*(20+i*22))},{f(y-18-i*14)} Q{f(x + yon*(34+i*26))},{f(y)} {f(x + yon*(20+i*22))},{f(y+18+i*14)}", "none", sw=4) for i in range(n))


def V08():  # Pardon me?: Ece konuşuyor; yanında yüksek sesli radyo; Yusuf duyamıyor
    s = Sahne(W, H); s.ekle(arka("ap_salon"))
    s.ekle(kisi("ece_yan_duz", 520, 890), kisi("yusuf_yan_duz", 1050, 890, ayna=True))
    s.ekle(rect(690, 650, 220, 235, P["kahve"]), esya("radyo", 800, 650, 120), ses_dalgasi(870, 590, 3, 1), ses_dalgasi(730, 590, 3, -1))
    s.ekle(balon(200, 180, 340, 110, 520, 470), balon(1070, 180, 340, 110, 1050, 470))
    return s


def _oda(kim):
    o = [gok(800, 600, "#EAF2F8"), rect(-5, 520, 810, 90, P["acik_kahve"]), rect(80, 200, 300, 14, P["kahve"])]
    if kim == "ayse": o += [esya("boya_paleti", 160, 202, 70), esya("kitap_yigini", 300, 202, 90), esya("tuval_sovale", 580, 560, 320)]
    else: o += [esya("satranc", 230, 202, 80), esya("futbol_topu", 520, 560, 90), esya("bisiklet", 640, 560, 160), raket(360, 500, 110)]
    return o


def V09():  # karşılaştırma: Ayşe'nin odası (palet, kitaplar, şövale) / Yusuf'un odası (satranç, top, bisiklet, raket)
    return paneller([_oda("ayse"), _oda("yusuf")], 800, 600, bant=90)


def V10():  # satranç kulübü: Kerem ve Ayşe masada satranç oynuyor; öğretmen izliyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("kerem_yan_oturan", 520, ZEMIN), ik.masa(620, 695, 360, ZEMIN), esya("satranc", 800, 697, 90), kisi("ayse_yan_oturan", 1080, ZEMIN, ayna=True))
    s.ekle(kisi("ogrt_e_on_duz", 1400, ZEMIN))
    return s


def V11():  # anket daire grafiği: futbol, resim, çizgi film, uçurtma (dilim dışında ikon)
    s = Sahne(W, 1000)
    s.ekle(ik.pasta(800, 500, 330, [35, 25, 25, 15], ikonlar=None))
    for a, ang in (("futbol", -27), ("resim", 81), ("cizgi_film", 171), ("ucurtma", 243)):
        x, y = polar(800, 500, 440, ang); s.ekle(hobi(a, x, y, 140))
    return s


def V12():  # Venn: Ece ile Kerem'in sevdiği etkinlikler (Ece: resim, satranç; ortak: bisiklet; Kerem: futbol, misket)
    s = Sahne(W, 1000)
    r = 360; c1, c2, cy = (560, 820, 600)[0], 1040, 600
    s.ekle(circle(c1, cy, r, P["acik_mavi"], extra='fill-opacity="0.6"'), circle(c2, cy, r, P["acik_sari"], extra='fill-opacity="0.6"'))
    for i, a in enumerate(["resim", "satranc"]): s.ekle(hobi(a, c1 - 170, cy - 110 + i * 220, 150))
    s.ekle(hobi("bisiklet", (c1 + c2) / 2, cy, 150))
    for i, a in enumerate(["futbol", "misket"]): s.ekle(hobi(a, c2 + 170, cy - 110 + i * 220, 150))
    s.ekle(portre("ece", c1 - 300, 150, 80), portre("kerem", c2 + 300, 150, 80))
    return s


def V13():  # kütüphane: Yusuf çizgi roman okuyor; Ece raftan kitap alıyor
    s = Sahne(W, H); s.ekle(arka("ap_kutuphane"))
    s.ekle(kisi("yusuf_yan_oturan", 600, ZEMIN), ik.masa(700, 700, 300, ZEMIN), esya("kitap_acik", 820, 702, 70))
    s.ekle(kisi("ece_yan_yukari", 220, ZEMIN, ayna=True))
    return s


if __name__ == "__main__":
    calistir_hepsi(globals(), OUT, KOD, sys.argv)
