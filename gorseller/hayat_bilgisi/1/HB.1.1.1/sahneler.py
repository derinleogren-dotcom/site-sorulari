"""HB.1.1.1 Öğretmeni ve arkadaşlarıyla tanışabilme · görseller (karma yol: Gemini parçası + kod).
Çalıştır: python3 -I sahneler.py [V01 V02 ...]"""
import sys, os
sys.path.insert(0, "/mnt/project-files/vektor_cizim")
from vektorkit import Sahne, P
from vektorkit.kutuphane import parca, dizin
from vektorkit.core import rect, circle, ellipse, path, poly, line, f
from vektorkit.parcalar import zemin_seridi
from vektorkit.parcalar import cerceve, kirp
from vektorkit.nesne import okul_sirasi_yan, mantar_pano, raptiye

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KOD = "HB.1.1.1"
D = dizin()
W, H = 1600, 900
COCUK, YETISKIN = 400, 560          # ayakta boy (birim); poz ne olursa olsun ölçek buna göre


def kisi(ad, x, y, boy=None, ayna=False):
    """Kadro karakteri: ölçek kişinin on_duz pozuna göre, böylece oturan/eğilen pozlar aynı boyda kalır."""
    kim = ad.rsplit("_", 2)[0] if not ad.startswith("ogrt") else "_".join(ad.split("_")[:2])
    for son in ("_on_duz",):
        ref = D[kim + son]["h"]
    boy = boy or (YETISKIN if kim.startswith("ogrt") else COCUK)
    return parca(ad, x, y, yukseklik=D[ad]["h"] * boy / ref, ayna=ayna)


def genislik(ad, boy=COCUK):
    kim = ad.rsplit("_", 2)[0] if not ad.startswith("ogrt") else "_".join(ad.split("_")[:2])
    return D[ad]["w"] * boy / D[kim + "_on_duz"]["h"]


def arka(ad, w=W, h=H):
    return parca(ad, w / 2, h, yukseklik=h)


def balon(x, y, w, h, tx, ty):
    """Boş konuşma balonu (yazı sonra). Kuyruk (tx,ty) noktasına uzanır."""
    bx = min(max(tx, x + w * 0.25), x + w * 0.75)
    k = poly([(bx - 28, y + h - 6), (bx + 28, y + h - 6), (tx, ty)], P["beyaz"], sw=3)
    r = rect(x, y, w, h, P["beyaz"], rx=h * 0.45, sw=3)
    ort = poly([(bx - 24, y + h - 8), (bx + 24, y + h - 8), (tx + (bx - tx) * 0.05, ty + (y + h - ty) * 0.05 + 6)], P["beyaz"], sw=0)
    return k + "\n" + r + "\n" + ort


def kesik_yay(x1, y1, x2, y2, yuk):
    mx, my = (x1 + x2) / 2, min(y1, y2) - yuk
    return path(f"M{f(x1)},{f(y1)} Q{f(mx)},{f(my)} {f(x2)},{f(y2)}", "none", sw=4,
                extra='stroke-dasharray="14 12"')


def paneller(cizimler, LW, LH, gap=30, bant=110, adlar=None, cikti=None):
    """Yan yana paneller. Her çizim yerel LWxLH tuvaline yazılmış SVG listesi. Panel altında boş etiket bandı."""
    n = len(cizimler)
    pw = (W - (n + 1) * gap) / n
    sc = pw / LW
    sh = LH * sc
    s = Sahne(W, int(sh + bant + 2 * gap))
    for i, ic in enumerate(cizimler):
        x, y = gap + i * (pw + gap), gap
        g = f'<g transform="translate({f(x)},{f(y)}) scale({sc:.4f})">' + "\n".join(ic) + "</g>"
        s.ekle(kirp(f"p{i}", x, y, pw, sh, g), cerceve(x, y, pw, sh + bant))
        s.etiket_bandi(x, y + sh, pw, bant)
    return s


# ---------------------------------------------------------------- sahneler
def V01():  # ilk gün: öğretmen kendini tanıtıyor, çocuklar ona dönük dinliyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_k_yan_gosteren", 360, 885))
    for i, ad in enumerate(["ece", "kerem", "ayse", "yusuf"]):
        x = 830 + i * 190
        s.ekle(kisi(f"{ad}_yan_duz", x, 890, ayna=True))
        s.etiket_bandi(x - 80, 890 - COCUK - 75, 160, 55)
    s.kaydet(OUT + f"{KOD}_V01")


def V02():  # Kerem ayağa kalkıp kendini tanıtıyor, diğerleri oturmuş ona bakıyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_k_yan_duz", 230, 885))
    s.ekle(kisi("kerem_on_gosteren", 640, 890))
    s.ekle(balon(380, 250, 300, 120, 560, 470))
    s.etiket_bandi(380, 250, 300, 120)
    zy = 890
    for i, ad in enumerate(["ece", "ayse", "yusuf"]):
        x = 1050 + i * 200
        s.ekle(kisi(f"{ad}_yan_oturan", x, zy, ayna=True))
    s.kaydet(OUT + f"{KOD}_V02")


def V03():  # okul bahçesinde iki kız tanışıyor (iki boş balon)
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("ece_yan_duz", 640, 870, 430), kisi("ayse_yan_duz", 960, 870, 430, ayna=True))
    s.ekle(balon(180, 300, 380, 130, 600, 480), balon(1040, 300, 380, 130, 1000, 480))
    s.etiket_bandi(180, 300, 380, 130).etiket_bandi(1040, 300, 380, 130)
    s.kaydet(OUT + f"{KOD}_V03")


def V04():  # okul kapısında öğretmen Kerem'i karşılıyor
    s = Sahne(W, H)
    s.ekle(rect(-5, 760, W + 10, 150, P["yer_gri"], sw=0))
    s.ekle(parca("okul_kapisi", 1000, 770, yukseklik=520))
    s.ekle(kisi("kerem_yan_yuruyen", 420, 800))
    s.ekle(kisi("ogrt_k_yan_duz", 760, 800, ayna=True))
    s.ekle(balon(700, 90, 330, 120, 760, 230))
    s.etiket_bandi(700, 90, 330, 120)
    s.kaydet(OUT + f"{KOD}_V04")


def V05():  # her çocuk, tanışırken sevdiğini söylediği eşyanın yanında
    s = Sahne(W, 640)
    s.ekle(rect(-5, 470, W + 10, 180, P["acik_gri"], sw=0))
    esya = {"ece": ("boya_paleti", 150), "kerem": ("futbol_topu", 130), "ayse": ("kitap_acik", 120), "yusuf": ("ucurtma", 210)}
    for i, ad in enumerate(["ece", "kerem", "ayse", "yusuf"]):
        x = 160 + i * 390
        s.ekle(kisi(f"{ad}_on_duz", x, 480))
        e, h = esya[ad]
        s.ekle(parca(e, x + 150, 480, yukseklik=h))
        s.etiket_bandi(x - 120, 510, 300, 100)
    s.kaydet(OUT + f"{KOD}_V05")


def V06():  # top atma tanışma oyunu: top Ece'den Kerem'e gidiyor
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("ogrt_k_on_duz", 820, 720, 470))
    s.ekle(kisi("kerem_on_duz", 640, 800, 370), kisi("ayse_on_duz", 1010, 800, 370))
    s.ekle(kisi("ece_yan_duz", 320, 880, 410), kisi("yusuf_yan_duz", 1300, 880, 410, ayna=True))
    s.ekle(kesik_yay(380, 650, 600, 520, 170))
    s.ekle(parca("top_oyuncak", 500, 470, yukseklik=80, capa="merkez"))
    s.kaydet(OUT + f"{KOD}_V06")


def V07():  # önce/sonra: Yusuf yalnız -> Kerem'le tanışıp oynuyor
    LW, LH, ZY = 800, 640, 560
    p1 = [rect(-5, -5, LW + 10, LH + 10, "#EAF4FB", sw=0), zemin_seridi(LW, ZY, 100),
          parca("cinar", 150, ZY + 10, yukseklik=430),
          kisi("kerem_yan_duz", 600, ZY - 60, 200), kisi("ayse_yan_duz", 680, ZY - 60, 200, ayna=True),
          parca("futbol_topu", 640, ZY - 62, yukseklik=36),
          kisi("yusuf_yan_duz", 300, ZY + 10, 380)]
    p2 = [rect(-5, -5, LW + 10, LH + 10, "#EAF4FB", sw=0), zemin_seridi(LW, ZY, 100),
          parca("cinar", 150, ZY + 10, yukseklik=430),
          kisi("yusuf_yan_duz", 280, ZY + 10, 380), kisi("kerem_yan_duz", 560, ZY + 10, 380, ayna=True),
          parca("futbol_topu", 420, ZY + 8, yukseklik=70)]
    paneller([p1, p2], LW, LH).kaydet(OUT + f"{KOD}_V07")


def V08():  # olay dizisi, karışık sırada: [selamlaşma, sırada oturma, okula yürüme] (doğru sıra 3-1-2)
    LW, LH, ZY = 700, 640, 570
    def zemin(renk): return [rect(-5, -5, LW + 10, LH + 10, "#FFFFFF", sw=0), rect(-5, ZY, LW + 10, 100, renk, sw=0)]
    a = zemin(P["yer_gri"]) + [kisi("ece_yan_duz", 230, ZY + 5, 380), kisi("ogrt_k_yan_duz", 470, ZY + 5, 530, ayna=True),
                               balon(60, 40, 260, 100, 220, 170)]
    zy = ZY + 5; el = zy - COCUK * 0.95 * 0.74 * 0.53
    b = zemin(P["acik_gri"]) + [parca("ap_sinif", LW / 2, LH, yukseklik=LH),
                                okul_sirasi_yan(330, zy, 200, zy - el), kisi("ece_yan_oturan", 250, zy, 380)]
    c = zemin(P["yer_gri"]) + [parca("okul_kapisi", 470, ZY + 5, yukseklik=360), kisi("ece_yan_yuruyen", 170, ZY + 5, 380)]
    paneller([a, b, c], LW, LH).kaydet(OUT + f"{KOD}_V08")


def V09():  # dinleme: solda Kerem Ece'ye dönük; sağda Kerem arkasını dönmüş uçurtmaya bakıyor
    LW, LH, ZY = 800, 640, 560
    ortak = [rect(-5, -5, LW + 10, LH + 10, "#EAF4FB", sw=0), zemin_seridi(LW, ZY, 100)]
    p1 = ortak + [kisi("ece_yan_duz", 260, ZY + 8, 380), kisi("kerem_yan_duz", 540, ZY + 8, 380, ayna=True),
                  balon(40, 40, 280, 100, 250, 180)]
    p2 = ortak + [kisi("ece_yan_duz", 260, ZY + 8, 380), kisi("kerem_yan_yukari", 560, ZY + 8, 380),
                  parca("ucurtma", 700, 200, yukseklik=150, capa="merkez"), balon(40, 40, 280, 100, 250, 180)]
    paneller([p1, p2], LW, LH).kaydet(OUT + f"{KOD}_V09")


# kuşbakışı oturma planı -------------------------------------------------
GOMLEK = {"ece": "#E98FA0", "kerem": "#4F9AD8", "ayse": "#5E9A4E", "yusuf": "#D2483F"}
SAC = {"ece": P["sac_kahve"], "kerem": P["sac_siyah"], "ayse": P["sac_siyah"], "yusuf": P["sac_sari"]}


def ust_cocuk(x, y, ad, r=34):
    if ad is None:
        return rect(x - 30, y - 22, 60, 44, P["acik_gri"], rx=10, sw=2.5)  # boş sandalye
    return (ellipse(x, y + 8, r * 1.35, r * 0.9, GOMLEK[ad], sw=3) + circle(x, y - 6, r * 0.72, SAC[ad], sw=3))


def V10():  # oturma planı: tahta üstte, pencere sağda, kapı solda
    s = Sahne(W, 1200)
    s.ekle(rect(150, 60, 1300, 1080, "#FBF6EC", sw=4))                    # sınıf tabanı
    s.ekle(rect(500, 70, 600, 40, P["koyu_yesil"], sw=3))                  # tahta
    s.ekle(rect(660, 170, 280, 110, P["ahsap"], rx=6, sw=3))               # öğretmen masası
    s.ekle(rect(1440, 300, 26, 520, P["acik_mavi"], sw=3))                 # pencere (sağ duvar)
    s.ekle(rect(136, 880, 26, 200, P["kahve"], sw=3))                      # kapı (sol duvar)
    plan = [["ece", "kerem", None, "ayse"],          # 1. sıra (tahtaya en yakın)
            ["yusuf", None, None, None],
            [None, None, None, None]]
    for r, sira in enumerate(plan):
        y = 450 + r * 230
        for c in range(2):
            x0 = 330 + c * 560
            s.ekle(rect(x0, y - 60, 380, 80, P["ahsap"], rx=6, sw=3))
            for k in range(2):
                s.ekle(ust_cocuk(x0 + 95 + k * 190, y + 70, sira[c * 2 + k]))
    s.kaydet(OUT + f"{KOD}_V10")


def V11():  # sınıf panosu: dört arkadaşın "fotoğrafı" + boş ad kartı
    s = Sahne(W, 1100)
    s.ekle(mantar_pano(80, 60, 1440, 980))
    for i, ad in enumerate(["ece", "kerem", "ayse", "yusuf"]):
        x, y, w, h = 160 + i * 340, 190, 280, 360
        s.ekle(rect(x - 12, y - 12, w + 24, h + 24, P["beyaz"], sw=3))
        ic = rect(x, y, w, h, "#EAF4FB", sw=0) + kisi(f"{ad}_on_duz", x + w / 2, y + h + 330, 700)
        s.ekle(kirp(f"f{i}", x, y, w, h, ic), rect(x, y, w, h, "none", sw=2.5), raptiye(x + w / 2, y - 2))
        s.ekle(rect(x, y + h + 60, w, 110, P["beyaz"], rx=6, sw=3), raptiye(x + 20, y + h + 72, P["mavi"]))
        s.etiket_bandi(x, y + h + 60, w, 110)
    s.ekle(rect(560, 860, 480, 120, P["acik_sari"], rx=6, sw=3))           # başlık kartı (boş)
    s.etiket_bandi(560, 860, 480, 120)
    s.kaydet(OUT + f"{KOD}_V11")


def V12():  # teneffüs: Ayşe ip atlıyor (ip yanında), Kerem ve Yusuf top, Ece uçurtma
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("ece_yan_yukari", 250, 870, 400))
    s.ekle(parca("ucurtma", 470, 260, yukseklik=170, capa="merkez"))
    wx = 250 + genislik("ece_yan_yukari") * 0.18
    s.ekle(path(f"M{f(wx)},{f(870 - 400 * 0.47)} Q{f(380)},{f(520)} {f(450)},{f(330)}", "none", sw=2.5))
    s.ekle(kisi("ayse_on_duz", 680, 880, 400), parca("ip_atlama", 790, 880, yukseklik=120))
    s.ekle(kisi("kerem_yan_duz", 1060, 880, 400), kisi("yusuf_yan_duz", 1420, 880, 400, ayna=True))
    s.ekle(parca("futbol_topu", 1240, 878, yukseklik=70))
    s.kaydet(OUT + f"{KOD}_V12")


def V13():  # Ayşe öğretmenine dönüp yardım istiyor
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    zy = 885
    s.ekle(kisi("ogrt_k_yan_duz", 900, zy, ayna=True))
    s.ekle(kisi("ayse_yan_duz", 620, zy))
    s.ekle(balon(330, 220, 330, 120, 560, 470))
    s.etiket_bandi(330, 220, 330, 120)
    s.kaydet(OUT + f"{KOD}_V13")


def V14():  # beslenme saatinde Ece ve Ayşe aynı sırada karşılıklı, paylaşıyorlar
    s = Sahne(W, 560)
    s.ekle(rect(-5, 470, W + 10, 110, P["acik_gri"], sw=0))
    zy = 480; el = 240
    s.ekle(okul_sirasi_yan(560, zy, 480, el))
    s.ekle(kisi("ece_yan_oturan", 470, zy), kisi("ayse_yan_oturan", 1130, zy, ayna=True))
    t = zy - el - 12
    s.ekle(parca("beslenme_cantasi", 690, t, yukseklik=110), parca("elma", 860, t, yukseklik=70),
           parca("sandvic", 950, t, yukseklik=70))
    s.kaydet(OUT + f"{KOD}_V14")


def V15():  # resim grafiği: sınıfta en çok sevilen oyunlar (satır adları sonra)
    s = Sahne(W, 1000)
    satir = [("futbol_topu", 5), ("ip_atlama", 3), ("ucurtma", 4), ("lego", 2)]
    s.ekle(rect(60, 60, 1480, 880, P["beyaz"], sw=3))
    for i, (ad, n) in enumerate(satir):
        y = 60 + i * 220
        if i: s.ekle(line(60, y, 1540, y, sw=2.5))
        s.ekle(rect(60, y, 300, 220, "#FFF6DA", sw=3)); s.etiket_bandi(60, y, 300, 220)
        for k in range(n):
            s.ekle(parca(ad, 470 + k * 200, y + 110, yukseklik=140, capa="merkez"))
    s.kaydet(OUT + f"{KOD}_V15")


def V16():  # bahçede sıraya giriş: önde (sağda) öğretmen; sıra: Ayşe, Yusuf, Ece, Kerem (Kerem en önde)
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    for i, ad in enumerate(["ayse", "yusuf", "ece", "kerem"]):
        s.ekle(kisi(f"{ad}_yan_duz", 220 + i * 230, 875))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1380, 870, ayna=True))
    s.kaydet(OUT + f"{KOD}_V16")


def V17():  # panoya bakan dört çocuk, arkadan: kıyafet ve saçtan tanıma (Yusuf, Ayşe, Ece, Kerem)
    s = Sahne(W, H)
    s.ekle(rect(-5, 760, W + 10, 150, P["ahsap"], sw=0))
    s.ekle(parca("pano_bos", 800, 520, yukseklik=440))
    for i, ad in enumerate(["yusuf", "ayse", "ece", "kerem"]):
        s.ekle(kisi(f"{ad}_arka", 380 + i * 280, 890, 420))
        s.etiket_bandi(380 + i * 280 - 90, 895 - 420 - 70, 180, 50)
    s.kaydet(OUT + f"{KOD}_V17")


HEPSI = [V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12, V13, V14, V15, V16, V17]
if __name__ == "__main__":
    sec = set(sys.argv[1:])
    for fn in HEPSI:
        if not sec or fn.__name__ in sec:
            fn(); print("ok", fn.__name__)
