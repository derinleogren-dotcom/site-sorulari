"""ENG.3.1 Okul hayatı: selamlaşma ve tanışma, okuldaki kişiler ve yerler, yılın ayları, yaş ve doğum günü kutlamaları; millî bayramlar.
Çalıştır: python3 -I sahneler.py [V01 V02 ...]"""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
from ilk_ing import *
from vektorkit.nesne import mantar_pano, raptiye
from vektorkit.gok import gunes

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "ENG.3.1"
ZEMIN = 885
MEVSIM_RENK = {"kis": "#CFE3F5", "ilkbahar": "#D5EDC6", "yaz": "#FCE3A6", "sonbahar": "#F6CFA8"}
AY_MEVSIM = ["kis", "kis", "ilkbahar", "ilkbahar", "ilkbahar", "yaz", "yaz", "yaz", "sonbahar", "sonbahar", "sonbahar", "kis"]


def _ay_ikon(i, cx, cy, b):
    if i == 3: return esya("balonlar", cx, cy + b * .45, b * .9)                 # Nisan: 23 Nisan
    if i == 9: return bayrak("TUR", cx - b * .4, cy - b * .27, b * .8)          # Ekim: 29 Ekim
    if i == 8: return esya("okul_cantasi", cx, cy + b * .42, b * .85)           # Eylül: okul açılışı
    if i in (0, 1, 11): return hava("karli", cx, cy, b)
    if i in (5, 6, 7): return hava("gunesli", cx, cy, b)
    return mevsim_agaci(cx, cy + b * .45, b * .9, AY_MEVSIM[i])


def V01():  # 12 ay ızgarası: başlık bandı boş, mevsim rengi, ay ikonu (Eylül çanta, Ekim bayrak, Nisan balon)
    s = Sahne(W, 1200); cw, ch = 370, 360
    for i in range(12):
        r, c = divmod(i, 4); x = 40 + c * (cw + 20); y = 30 + r * (ch + 25)
        s.ekle(rect(x, y, cw, ch, "#FFFFFF", rx=16, sw=3), rect(x, y, cw, 80, MEVSIM_RENK[AY_MEVSIM[i]], rx=16, sw=3))
        s.etiket_bandi(x, y, cw, 80)
        s.ekle(_ay_ikon(i, x + cw / 2, y + 80 + (ch - 80) / 2, 200))
    return s


def V02():  # doğum günü mevsimleri: 4 çocuk kartı, portre + pasta + mevsim ağacı
    s = Sahne(W, 900)
    ver = [("ece", "kis", 8), ("kerem", "yaz", 9), ("ayse", "ilkbahar", 9), ("yusuf", "sonbahar", 8)]
    for i, (ad, m, n) in enumerate(ver):
        x = 40 + i * 390
        s.ekle(rect(x, 30, 370, 840, MEVSIM_RENK[m], rx=20, sw=3))
        s.ekle(portre(ad, x + 185, 180, 120), pasta_mumlu(x + 185, 520, 230, n), mevsim_agaci(x + 185, 820, 250, m))
    return s


def V03():  # yeni öğrenci: öğretmen Yusuf'u sınıfa tanıtıyor; Ece, Kerem, Ayşe oturmuş bakıyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_k_yan_gosteren", 260, ZEMIN), kisi("yusuf_on_duz", 560, ZEMIN))
    for i, ad in enumerate(["ece", "kerem", "ayse"]):
        s.ekle(kisi(f"{ad}_yan_oturan", 960 + i * 230, ZEMIN, ayna=True))
    s.ekle(balon(80, 150, 330, 110, 270, 330), balon(560, 180, 300, 110, 560, 470))
    return s


def V04():  # mesajlaşma: Ayşe yeni arkadaşına kendini tanıtıyor (5 boş mesaj balonu)
    s = Sahne(W, 1000)
    s.ekle(ik.telefon_sohbet(560, 20, 480, 960, ["sol", "sag", "sol", ("sag", 1.3), "sol"], ust_avatar=GOMLEK["ayse"]))
    s.ekle(portre("ayse", 300, 500, 150), portre("kerem", 1300, 500, 150))
    return s


def V05():  # okul krokisi (kuşbakışı): kapı altta; kütüphane, kantin, spor salonu, sınıf, öğretmenler odası, bahçe; kapıdan kütüphaneye kesik yol
    s = Sahne(W, 1100)
    s.ekle(rect(80, 40, 1440, 1000, "#F3F7EE", rx=20, sw=3))
    oda = [(140, 90, 380, 300, "#D8E8F7", "kitap_acik"), (600, 90, 400, 300, "#FCE3C4", "sandvic"), (1080, 90, 380, 300, "#E2F0D9", "futbol_topu"),
           (140, 470, 380, 300, "#F6E1F0", "boya_paleti"), (1080, 470, 380, 300, "#EDE4F7", "kalemlik")]
    for x, y, w, h, r, ik_ in oda:
        s.ekle(rect(x, y, w, h, r, rx=12, sw=3), ikon(ik_, x + w / 2, y + h / 2, 150))
    s.ekle(rect(600, 470, 400, 300, "#CDEAB8", rx=12, sw=3), mevsim_agaci(700, 720, 180, "yaz"), esya("top_oyuncak", 900, 700, 70))
    s.ekle(rect(460, 1000, 200, 40, P["kahve"], sw=3))
    s.ekle(kesik_yol([(560, 990), (560, 430), (330, 430), (330, 400)], P["kirmizi"]), ok_ucu(330, 395, -90))
    return s


def _gorevli(tur):
    if tur == "doktor": return [parca("ap_hastane", 400, 600, yukseklik=600), kisi("doktor_on_duz", 560, 595, boy=440)]
    if tur == "mudur": return [rect(-5, -5, 810, 610, "#F2EEE6", sw=0.01), esya("kitaplik", 200, 560, 380), kisi("ogrt_e_yan_oturan", 520, 595, boy=440)]
    if tur == "kantin": return [rect(-5, -5, 810, 610, "#FBF4E6", sw=0.01), kisi("esnaf_on_duz", 420, 470, boy=400), esya("kantin_tezgah", 400, 595, 300)]
    return [parca("ap_okul_bahce", 400, 600, yukseklik=600), kisi("isci_on_duz", 420, 595, boy=440), cop_kutusu(600, 595, 110)]


def V06():  # okul çalışanları yerlerinde: doktor revirde, müdür odasında, kantinci, bahçe görevlisi
    return izgara([_gorevli(t) for t in ("doktor", "mudur", "kantin", "bahce")], 2, 800, 600, bant=80)


def V07():  # kantinde sıra: Ece, Kerem, Ayşe sırada; en önde Yusuf kantinciyle konuşuyor
    s = Sahne(W, H); s.ekle(gok(W, H, "#FBF4E6"), rect(-5, 820, W + 10, 100, P["acik_kahve"]))
    s.ekle(kisi("esnaf_on_duz", 1310, 620, boy=420), esya("kantin_tezgah", 1300, 860, 400))
    for i, ad in enumerate(["ayse", "kerem", "ece", "yusuf"]):
        s.ekle(kisi(f"{ad}_yan_duz", 200 + i * 220, 885))
    s.ekle(balon(700, 120, 320, 110, 860, 470))
    return s


def V08():  # profil tablosu: satır = çocuk; sütun = yaş (mum), doğum günü mevsimi, en sevdiği okul yeri
    s = Sahne(W, 1100); x0, y0, cw, ch = 80, 40, 360, 245
    s.ekle(rect(x0, y0, cw * 4, 80, P["acik_mavi"], sw=3))
    for c in range(1, 4): s.etiket_bandi(x0 + c * cw, y0, cw, 80)
    ver = [("ece", 8, "kis", "kitap_acik"), ("kerem", 9, "yaz", "futbol_topu"), ("ayse", 10, "sonbahar", "boya_paleti"), ("yusuf", 9, "ilkbahar", "sandvic")]
    for r, (ad, n, m, yer) in enumerate(ver):
        y = y0 + 80 + r * ch
        for c in range(4): s.ekle(rect(x0 + c * cw, y, cw, ch, "#FFFFFF" if c else "#FFF8E6", sw=2.5))
        s.ekle(portre(ad, x0 + cw / 2, y + ch / 2, 90), pasta_mumlu(x0 + cw * 1.5, y + ch - 40, 220, n),
               mevsim_agaci(x0 + cw * 2.5, y + ch - 20, 200, m), ikon(yer, x0 + cw * 3.5, y + ch / 2, 150))
    return s


def takvim_yapragi(x, y, w, h, isaretli=None, ikonlar=None, renk=None):
    """Ay sayfası: üstte boş ay bandı, 7 sütun gün bandı, 5x7 boş hücre. isaretli: {hücre: renk}; ikonlar: {hücre: fn}."""
    o = [rect(x, y, w, h, "#FFFFFF", rx=14, sw=3), rect(x, y, w, h * .14, renk or P["kirmizi"], rx=14, sw=3)]
    for k in range(2): o.append(circle(x + w * (.3 + k * .4), y, 14, P["gri"], sw=2.5))
    gy = y + h * .14; o.append(rect(x, gy, w, h * .09, "#F2F4F6", sw=2))
    cw = w / 7; ch = (h * .77) / 5; ty = gy + h * .09
    for r in range(5):
        for c in range(7):
            i = r * 7 + c
            o.append(rect(x + c * cw, ty + r * ch, cw, ch, (isaretli or {}).get(i, "#FFFFFF"), sw=1.5))
            if ikonlar and i in ikonlar: o.append(ikonlar[i](x + (c + .5) * cw, ty + (r + .5) * ch, min(cw, ch) * .7))
    return "".join(o)


def V09():  # doğum günü davetiyesi + takvim yaprağı (gün hücresi sarı, pasta)
    s = Sahne(W, 1000)
    s.ekle(ik.davetiye_kart(80, 60, 760, 880, P["turuncu"], ["balonlar", "hediye_kutusu", "kek"], n_satir=5))
    s.ekle(takvim_yapragi(920, 140, 600, 700, isaretli={18: "#FFE58A"}, ikonlar={18: lambda cx, cy, b: pasta_mumlu(cx, cy + b * .4, b, 3)}))
    return s


def V10():  # sınıfta doğum günü: öğretmen pastayı getiriyor, Kerem (doğum günü çocuğu) ve arkadaşları
    s = Sahne(W, H); s.ekle(arka("ap_sinif"), esya("bayrak_dizisi", 1050, 150, 120))
    s.ekle(kisi("ogrt_k_yan_duz", 330, ZEMIN))
    s.ekle(pasta_mumlu(560, 560, 180, 9))
    s.ekle(kisi("kerem_yan_duz", 830, 890, ayna=True), kisi("ece_on_duz", 1080, 890), kisi("ayse_on_duz", 1290, 890), esya("balonlar", 1490, 700, 380))
    return s


def V11():  # 29 Ekim töreni: bayrak direğinde Türk bayrağı, çocuklar arkadan sırada
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(rect(1092, 150, 16, 730, P["gri"], sw=2.5), bayrak("TUR", 1108, 160, 260))
    for i, ad in enumerate(["ece", "kerem", "ayse", "yusuf"]):
        s.ekle(kisi(f"{ad}_arka", 300 + i * 190, 895))
    s.ekle(kisi("ogrt_e_on_duz", 1360, 890))
    return s


def V12():  # bayram panosu: ortada Türk bayrağı, etrafında çocuk resimleri (güneş, balon, bayrak dizisi), boş başlık kartı
    s = Sahne(W, 1000); s.ekle(mantar_pano(150, 60, 1300, 860))
    s.ekle(rect(560, 100, 480, 90, "#FFF6C8", rx=8, sw=2.5)); s.etiket_bandi(560, 100, 480, 90)
    s.ekle(bayrak("TUR", 620, 300, 360))
    for x, y, fn in ((260, 260, lambda: gunes(390, 400, 70)), (1090, 260, lambda: esya("balonlar", 1220, 520, 220)),
                     (260, 600, lambda: esya("bayrak_dizisi", 390, 740, 110)), (1090, 600, lambda: esya("konfeti", 1220, 820, 200))):
        s.ekle(rect(x, y, 260, 260, "#FFFFFF", sw=2.5), raptiye(x + 130, y + 12), fn())
    return s


def V13():  # sıralama (karışık): kış, sonbahar, ilkbahar, yaz ağaçları → mevsim/ay sırası
    def p(m): return [mevsim_zemin(800, 600, m), mevsim_agaci(400, 500, 420, m)] + ([hava("karli", 650, 120, 140)] if m == "kis" else [])
    return paneller([p(m) for m in ("sonbahar", "ilkbahar", "kis", "yaz")], 800, 600, bant=90)


def V14():  # grafik: doğum günü mevsimine göre öğrenci sayısı (kış 6, ilkbahar 8, yaz 5, sonbahar 7)
    s = Sahne(W, 1000); deg = [6, 8, 5, 7]; ms = ["kis", "ilkbahar", "yaz", "sonbahar"]
    gx, gy, gw, gh = 170, 50, 1330, 660
    for i in range(11): s.ekle(line(gx, gy + gh - gh * i / 10, gx + gw, gy + gh - gh * i / 10, sw=1.2, color=P["acik_gri"]))
    bw = gw / 4
    for i, (d, m) in enumerate(zip(deg, ms)):
        bh = gh * d / 10
        s.ekle(rect(gx + i * bw + bw * .25, gy + gh - bh, bw * .5, bh, MEVSIM_RENK[m], sw=2.5), mevsim_agaci(gx + (i + .5) * bw, gy + gh + 260, 230, m))
    s.ekle(line(gx, gy, gx, gy + gh, sw=3), line(gx, gy + gh, gx + gw, gy + gh, sw=3))
    return s


def V15():  # takvim yaprağı: bir hücrede pasta (doğum günü), bir hücrede bayrak (millî gün), bir hücrede okul çantası
    s = Sahne(W, 1100)
    ik_ = {11: lambda cx, cy, b: pasta_mumlu(cx, cy + b * .4, b, 3), 25: lambda cx, cy, b: bayrak("TUR", cx - b * .45, cy - b * .3, b * .9),
           2: lambda cx, cy, b: esya("okul_cantasi", cx, cy + b * .45, b * .9)}
    s.ekle(takvim_yapragi(300, 40, 1000, 1020, isaretli={11: "#FFE58A", 25: "#FBD3D0", 2: "#D8E8F7"}, ikonlar=ik_))
    return s


def _kapi(sabah):
    o = [rect(-5, -5, 810, 610, "#FFF1D6" if sabah else "#F7D2B0", sw=0.01), rect(-5, 520, 810, 90, P["yer_gri"])]
    o += [gunes(110 if sabah else 690, 140 if sabah else 110, 50), esya("okul_kapisi", 560, 525, 300)]
    if sabah: o += [kisi("ayse_yan_yuruyen", 160, 590, boy=330), kisi("ogrt_e_yan_duz", 360, 590, boy=420, ayna=True), balon(200, 50, 220, 80, 170, 290)]
    else: o += [kisi("ayse_on_gosteren", 280, 590, boy=330), kisi("ece_yan_yuruyen", 110, 590, boy=330, ayna=True), balon(330, 40, 220, 80, 290, 290)]
    return o


def V16():  # karşılaştırma: sabah okul kapısında selam / öğleden sonra vedalaşma
    return paneller([_kapi(True), _kapi(False)], 800, 600, bant=90)


if __name__ == "__main__":
    calistir_hepsi(globals(), OUT, KOD, sys.argv)
