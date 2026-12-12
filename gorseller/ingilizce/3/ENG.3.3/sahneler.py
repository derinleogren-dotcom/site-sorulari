"""ENG.3.3 Kişisel yaşam: vücut ve fiziksel özellikler; kişilik özellikleri; hava durumu; mevsime ve havaya göre giyim; giyim tercihleri.
Çalıştır: python3 -I sahneler.py [V01 V02 ...]"""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
from ilk_ing import *
from vektorkit.gok import gunes
from vektorkit.harita import Harita, SEHIR, TR_BBOX

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "ENG.3.3"
ZEMIN = 885
HAVA7 = ["gunesli", "bulutlu", "parcali", "yagmurlu", "karli", "ruzgarli", "firtinali"]


def termometre(cx, yb, h, oran, renk=None):
    r = renk or P["kirmizi"]; w = h * .12
    o = [rect(cx - w / 2, yb - h, w, h * .85, "#FFFFFF", rx=w / 2), circle(cx, yb - h * .1, w * .95, r)]
    dol = (h * .78) * oran
    o.append(rect(cx - w * .22, yb - h * .15 - dol, w * .44, dol + 10, r, rx=w * .2, sw=0.01).replace(f'stroke="{K}"', 'stroke="none"'))
    for i in range(1, 8): o.append(line(cx + w / 2, yb - h * .15 - h * .1 * i, cx + w / 2 + w * .5, yb - h * .15 - h * .1 * i, sw=2.5))
    return "".join(o)


def yagmur_ortusu(w, h, n=90, seed=3):
    import random; R = random.Random(seed); o = []
    for _ in range(n):
        x, y = R.uniform(0, w), R.uniform(0, h * .8)
        o.append(line(x, y, x - 10, y + 34, sw=3, color="#7FA6C9"))
    return "".join(o)


def kar_ortusu(w, h, n=80, seed=5):
    import random; R = random.Random(seed)
    return "".join(circle(R.uniform(0, w), R.uniform(0, h * .85), R.uniform(5, 10), "#FFFFFF", sw=1.5) for _ in range(n))


def gokkusagi(cx, cy, r):
    o = []
    for i, c in enumerate(["#D9433A", "#F08A2C", "#F5C932", "#4FA34A", "#3C78C8", "#8A5BB8"]):
        rr = r - i * r * .08
        o.append(path(f"M{f(cx-rr)},{f(cy)} A{f(rr)},{f(rr)} 0 0 1 {f(cx+rr)},{f(cy)}", "none", sw=0.01, extra=f'style="stroke:{c};stroke-width:{f(r*.08)}"'))
    return "".join(o)


def V01():  # hava durumu kartları (8): güneşli, bulutlu, parçalı, yağmurlu, karlı, rüzgârlı, fırtınalı, sıcak (termometre)
    def kut(a):
        o = [rect(-5, -5, 410, 410, "#FFFFFF", sw=0.01)]
        o.append(termometre(200, 370, 330, .9) if a == "sicak" else hava(a, 200, 200, 300))
        return o
    return izgara([kut(a) for a in HAVA7 + ["sicak"]], 4, 400, 400, bant=80)


def V02():  # Türkiye hava durumu haritası: İstanbul yağmurlu, Ankara bulutlu, İzmir güneşli, Antalya güneşli, Erzurum karlı, Trabzon rüzgârlı
    h = Harita(TR_BBOX, W=1600); h.ulkeler(renk={"TUR": "#F7E3B5"}, varsayilan="#EEF0F2")
    ver = {"İstanbul": "yagmurlu", "Ankara": "bulutlu", "İzmir": "gunesli", "Antalya": "gunesli", "Erzurum": "karli", "Trabzon": "ruzgarli"}
    for sh, a in ver.items():
        x, y = h.xy(*SEHIR[sh]); h.nokta(*SEHIR[sh], r=9)
        dy = 75 if sh in ("İstanbul", "Erzurum") else -75
        h.ham(circle(x, y + dy, 62, "#FFFFFF", sw=2.5) + hava(a, x, y + dy, 100))
    return h.sahne(alt_bant=0)


def V03():  # haftalık hava tahmini: 7 gün hava ikonu
    return takvim7([lambda cx, cy, b, a=a: hava(a, cx, cy, b) for a in ["gunesli", "parcali", "yagmurlu", "yagmurlu", "bulutlu", "gunesli", "karli"]], hafta_sonu=True)


def _pencere(a):
    g = {"gunesli": "#CFE9F8", "yagmurlu": "#AFBBC6", "karli": "#DDE5EC", "ruzgarli": "#D8E6EE"}[a]
    o = [rect(-5, -5, 810, 610, "#F6EEDD", sw=0.01), rect(120, 60, 560, 440, "#FFFFFF", sw=4), rect(140, 80, 520, 400, g, sw=2.5)]
    ic = []
    if a == "gunesli": ic += [gunes(520, 180, 60), mevsim_agaci(300, 480, 300, "yaz")]
    elif a == "yagmurlu": ic += [mevsim_agaci(300, 480, 300, "yaz"), yagmur_ortusu(800, 500, 50)]
    elif a == "karli": ic += [rect(130, 420, 540, 70, "#FFFFFF", sw=0.01), mevsim_agaci(300, 450, 300, "kis"), kar_ortusu(800, 480, 45)]
    else: ic += [mevsim_agaci(300, 480, 300, "sonbahar"), hava("ruzgarli", 520, 200, 160),
                 ellipse(470, 330, 16, 7, P["koyu_turuncu"], sw=1.5), ellipse(560, 290, 16, 7, P["koyu_turuncu"], sw=1.5)]
    o.append(kirp(f"pw{a}", 140, 80, 520, 400, "".join(ic)))
    o += [line(400, 80, 400, 480, sw=8, color="#FFFFFF"), rect(100, 500, 600, 30, "#FFFFFF", sw=3)]
    return o


def V04():  # pencereden hava: güneşli, yağmurlu, karlı, rüzgârlı
    return izgara([_pencere(a) for a in ("yagmurlu", "gunesli", "ruzgarli", "karli")], 2, 800, 600, bant=80)


def V05():  # mevsimlik kıyafet kartları (10)
    ad = ["mont", "bere", "atki", "eldiven", "bot", "mayo", "sapka", "gunes_gozlugu", "sandalet", "semsiye"]
    return izgara([[rect(-5, -5, 410, 410, "#FFFFFF", sw=0.01), kiyafet(a, 200, 200, 280)] for a in ad], 5, 400, 400, bant=70)


def valiz(x, y, w, h, renk, esyalar):
    o = [rect(x + w * .4, y - h * .12, w * .2, h * .14, "none", rx=12, sw=6), rect(x, y, w, h, renk, rx=20), rect(x + 20, y + 20, w - 40, h - 40, "#FFF8EC", rx=12)]
    for i, (a, r) in enumerate(esyalar):
        cx = x + w * (.28 + (i % 2) * .44); cy = y + h * (.3 + (i // 2) * .42)
        o.append(kiyafet(a, cx, cy, min(w, h) * .3, r))
    return "".join(o)


def V06():  # iki valiz: A (mayo, şapka, güneş gözlüğü, sandalet) + güneş; B (mont, bere, eldiven, bot) + kar
    s = Sahne(W, 900)
    s.ekle(valiz(100, 230, 620, 560, P["turuncu"], [("mayo", None), ("sapka", None), ("gunes_gozlugu", None), ("sandalet", None)]), hava("gunesli", 410, 100, 150))
    s.ekle(valiz(880, 230, 620, 560, P["lacivert"], [("mont", P["kirmizi"]), ("bere", None), ("eldiven", None), ("bot", None)]), hava("karli", 1190, 100, 150))
    return s


def V07():  # yağmurlu sokak: Kerem şemsiyeli yürüyor, Yusuf şemsiyesiz koşar adım
    s = Sahne(W, H); s.ekle(arka("ap_sokak"), rect(-5, -5, W + 10, H + 10, "#5E6670", sw=0.01).replace('fill="#5E6670"', 'fill="#5E6670" opacity="0.25"'))
    s.ekle(kisi("kerem_yan_yuruyen", 520, 890), kiyafet("semsiye", 545, 440, 330, P["mavi"]))
    s.ekle(kisi("yusuf_yan_yuruyen", 1100, 890))
    s.ekle(yagmur_ortusu(W, H, 160))
    return s


def V08():  # karlı park: kardan adam, Ece ve Ayşe, kar yağıyor
    from importlib import import_module
    s = Sahne(W, H); s.ekle(arka("ap_park"), rect(-5, 700, W + 10, 220, "#FFFFFF", sw=0.01).replace(f'stroke="{K}"', 'stroke="none" opacity="0.9"'))
    s.ekle(rect(-5, -5, W + 10, H + 10, "#DDE5EC", sw=0.01).replace(f'stroke="{K}"', 'stroke="none" opacity="0.35"'))
    k = sys.modules[__name__]
    s.ekle(_kardan(800, 880, 380), kisi("ece_yan_duz", 450, 890), kisi("ayse_yan_duz", 1150, 890, ayna=True))
    s.ekle(kar_ortusu(W, H, 120))
    return s


def _kardan(cx, yb, h):
    return (circle(cx, yb - h * .25, h * .25, "#FFFFFF") + circle(cx, yb - h * .65, h * .18, "#FFFFFF") +
            circle(cx - h * .06, yb - h * .7, 5, K) + circle(cx + h * .06, yb - h * .7, 5, K) +
            poly([(cx, yb - h * .66), (cx, yb - h * .62), (cx + h * .14, yb - h * .64)], P["turuncu"], sw=2) +
            kiyafet("atki", cx, yb - h * .42, h * .3) + kiyafet("bere", cx, yb - h * .86, h * .28))


def V09():  # güneşli sahil: Ayşe, şemsiye, güneş; Kerem denize bakıyor
    s = Sahne(W, H); s.ekle(arka("ap_sahil"), gunes(1400, 130, 70))
    s.ekle(kiyafet("semsiye", 520, 560, 560, P["kirmizi"]), kisi("ayse_on_duz", 760, 890), kisi("kerem_arka", 1150, 890))
    return s


def _kisilik(t):
    o = [rect(-5, -5, 810, 610, "#F3F7FA", sw=0.01), rect(-5, 540, 810, 70, P["yer_gri"])]
    if t == "yardimsever": o += [kisi("dede_yan_duz", 250, 590, boy=440), kisi("kerem_yan_duz", 500, 590, boy=330, ayna=True), esya("alisveris_sepeti", 400, 590, 110)]
    elif t == "paylasimci": o += [kisi("ece_yan_duz", 260, 590, boy=330), esya("elma", 380, 420, 50), kisi("ayse_yan_duz", 520, 590, boy=330, ayna=True)]
    elif t == "caliskan": o += [kisi("yusuf_yan_oturan", 280, 590, boy=330), ik.masa(350, 440, 260, 590), esya("kitap_yigini", 470, 442, 90), esya("kitap_acik", 560, 442, 50)]
    else: o += [kisi("ogrt_k_on_duz", 360, 590, boy=440), kisi("ayse_yan_egilmis", 560, 590, boy=330, ayna=True), esya("kitap_acik", 480, 590, 45)]
    return o


def V10():  # kişilik: yardımsever (dedeye sepet), paylaşımcı (elma uzatıyor), çalışkan (ders), nazik (düşen kitabı alıyor)
    return izgara([_kisilik(t) for t in ("yardimsever", "paylasimci", "caliskan", "nazik")], 2, 800, 600, bant=80)


def V11():  # Kim bu? portre kartları (8): kadro + yetişkinler
    s = Sahne(W, 900)
    for i, ad in enumerate(["ece", "kerem", "ayse", "yusuf", "ogrt_k", "dede", "nine", "baba"]):
        r, c = divmod(i, 4); x = 40 + c * 390; y = 30 + r * 430
        s.ekle(rect(x, y, 370, 400, "#FFFFFF", rx=18, sw=2.5), portre(ad, x + 185, y + 160, 130))
        bant(s, x + 40, y + 315, 290, 65)
    return s


def V12():  # resim grafiği: bir ayda güneşli 6, yağmurlu 4, bulutlu 3, karlı 2 simge (her simge 2 gün)
    s = Sahne(W, 1000); x0, y0 = 80, 50
    for r, (a, n) in enumerate([("gunesli", 6), ("yagmurlu", 4), ("bulutlu", 3), ("karli", 2)]):
        y = y0 + r * 225
        s.ekle(rect(x0, y, 300, 215, "#FFF8E6", sw=2.5), rect(x0 + 300, y, 1140, 215, "#FFFFFF", sw=2.5))
        s.etiket_bandi(x0, y, 300, 215)
        for k in range(n): s.ekle(hava(a, x0 + 400 + k * 175, y + 108, 150))
    return s


def V13():  # giyim tercihi tablosu: Ece, Kerem, Ayşe × elbise/tişört/şapka/bot; gülen ya da üzgün yüz
    s = Sahne(W, 1000); x0, y0, cw, ch = 100, 60, 280, 210
    sut = [("elbise", None), ("tisort", None), ("sapka", None), ("bot", None)]
    ver = {"ece": "mumu", "kerem": "umum", "ayse": "mmuu"}
    s.ekle(rect(x0, y0, cw * 5, ch * 4, "#FFFFFF", sw=3))
    for c, (a, r) in enumerate(sut):
        s.ekle(rect(x0 + (c + 1) * cw, y0, cw, ch, P["acik_mavi"], sw=2.5), kiyafet(a, x0 + (c + 1.5) * cw, y0 + ch / 2, 150, r))
    for r, (k, v) in enumerate(ver.items()):
        y = y0 + (r + 1) * ch
        s.ekle(rect(x0, y, cw, ch, "#FFF8E6", sw=2.5), portre(k, x0 + cw / 2, y + ch / 2, 80))
        for c, d in enumerate(v):
            s.ekle(rect(x0 + (c + 1) * cw, y, cw, ch, "#FFFFFF", sw=2.5), ik.yuz(x0 + (c + 1.5) * cw, y + ch / 2, 55, "mutlu" if d == "m" else "uzgun"))
    return s


def V14():  # hata bulma: 4 panel hava + eşya; karlı havada güneş gözlüğü (uyumsuz)
    def p(a, es):
        return [rect(-5, -5, 810, 610, "#F3F7FA", sw=0.01), hava(a, 230, 300, 300), rect(440, 140, 300, 320, "#FFFFFF", rx=20, sw=2.5), es]
    return izgara([p("yagmurlu", kiyafet("semsiye", 590, 310, 230)), p("gunesli", kiyafet("sapka", 590, 300, 230)),
                   p("karli", kiyafet("gunes_gozlugu", 590, 300, 230)), p("ruzgarli", kiyafet("mont", 590, 300, 230, P["kirmizi"]))], 2, 800, 600, bant=80)


def V15():  # üç termometre: sıcak (güneş), ılık (parçalı), soğuk (kar)
    s = Sahne(W, 900)
    for i, (a, o) in enumerate([("gunesli", .9), ("parcali", .5), ("karli", .12)]):
        x = 300 + i * 500
        s.ekle(rect(x - 220, 40, 440, 820, "#FFFFFF", rx=20, sw=2.5), hava(a, x, 180, 200), termometre(x, 820, 520, o, renk=[P["kirmizi"], P["turuncu"], P["mavi"]][i]))
    return s


def _gun(a):
    g = {"gunesli": "#D6EEFA", "parcali": "#E1ECF3", "yagmurlu": "#B9C3CC", "gokkusagi": "#E3F1F8"}[a]
    o = [gok(800, 600, g), rect(-5, 480, 810, 130, P["cimen"]), mevsim_agaci(600, 500, 300, "yaz")]
    if a == "gokkusagi": o += [gokkusagi(330, 470, 300), gunes(110, 90, 45)]
    elif a == "yagmurlu": o += [hava("yagmurlu", 300, 170, 260), yagmur_ortusu(800, 500, 40)]
    else: o.append(hava(a, 300, 170, 240))
    return o


def V16():  # sıralama (karışık): [yağmur] [güneş] [gökkuşağı] [parçalı bulut] → doğru 2-4-1-3
    return paneller([_gun(a) for a in ("yagmurlu", "gunesli", "gokkusagi", "parcali")], 800, 600, bant=90)


if __name__ == "__main__":
    calistir_hepsi(globals(), OUT, KOD, sys.argv)
