"""T.Y.3.3 Yazma kurallarını uygulayabilme · 3. sınıf (büyük harf/özel ad, virgül, cümle sonu işaretleri, paragraf, satır sonu bölme, şiir-düzyazı düzeni, diyalog, afiş, alfabetik sıra, sayılar, madde işareti, liste).
Görselde harf yok: yazı gri bantlarla gösterilir; işaretler soruda verilir."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.Y.3.3"
G = P["gri"]


def bant(x, y, w, h=16, renk=None):
    return rect(x, y, w, h, renk or G, rx=h / 2, sw=0.01)


def sayfa_p(x, y, w, h, paragraf=(0, 4, 8), n=11):  # girintili paragraflar
    o = [rect(x, y, w, h, P["beyaz"], rx=6, sw=3), line(x + w * 0.12, y, x + w * 0.12, y + h, sw=2, color=P["kirmizi"])]
    sx, ex = x + w * 0.17, x + w * 0.93
    for i in range(n):
        yy = y + h * 0.08 + i * h * 0.08
        x0 = sx + (w * 0.09 if i in paragraf else 0)
        x1 = sx + (ex - sx) * 0.5 if (i + 1) in paragraf or i == n - 1 else ex
        o.append(bant(x0, yy, x1 - x0, h * 0.024))
        if i in paragraf: o.append(circle(sx + w * 0.03, yy + h * 0.012, 8, P["turuncu"], sw=0.01))
    return "\n".join(o)


def V01():  # özel ad mı? gök cisimleri ve genel: Dünya, Mars, Satürn, ay, güneş, yıldız
    return nesneler(["dunya", "mars", "saturn", "ay_dolunay", "gunes_disk", "yildiz"], 3, boylar=[230, 200, 160, 200, 220, 170])


def V02():  # virgül: market sepetinde elma, armut, muz, ekmek (sayma)
    s = Sahne(W, 700)
    for i, (ad, h) in enumerate([("elma", 170), ("armut", 190), ("muz", 170), ("ekmek", 140)]):
        x = 180 + i * 330
        s.ekle(rect(x - 140, 120, 280, 300, P["beyaz"], rx=18, sw=3), esya(ad, x, 270, h, capa="merkez"))
        if i < 3: s.ekle(circle(x + 165, 400, 16, P["kontur"], sw=0.01), rect(x + 155, 400, 12, 30, P["kontur"], rx=4, sw=0.01, extra='transform="rotate(20 %d 400)"' % (x + 160)))
    s.ekle(esya("alisveris_sepeti", 1470, 400, 190), rect(140, 500, 1100, 120, "#FFF9DB", rx=16, sw=3), bant(190, 545, 1000, 26))
    return s


def isaret_satiri(x, y, w, ikon):
    return "\n".join([rect(x, y, w, 150, P["beyaz"], rx=14, sw=3), ikon, bant(x + 230, y + 62, w - 400, 26),
                      rect(x + w - 140, y + 35, 90, 80, "#FFF4D6", rx=10, sw=2.5, extra='stroke-dasharray="10 8"')])


def V03():  # cümle sonu işareti seç: uyuyan kedi (nokta), yangın alarmı (ünlem), düşünen Kerem (soru)
    s = Sahne(W, 640); x, w = 200, 1200
    s.ekle(isaret_satiri(x, 60, w, esya("kedi", x + 110, 195, 110)), isaret_satiri(x, 240, w, esya("yangin_alarm", x + 110, 315, 110, capa="merkez")),
           isaret_satiri(x, 420, w, yuz(x + 110, 495, 55, "saskin")))
    return s


def V04():  # paragraf sayısı: 3 sayfa (2, 3, 4 paragraf; girintiler turuncu noktayla)
    L, Hh = 500, 520
    hs = [[rect(-5, -5, L + 10, Hh + 10, "#F4F4F4", sw=0.01), sayfa_p(60, 20, 380, 480, p)] for p in ((0, 6), (0, 4, 8), (0, 3, 6, 9))]
    return izgara(hs, 3, L, Hh, bant=80)


def V05():  # satır sonu bölme: sağ kenar çizgisi; 1. satır tire ile bitiyor, 2. satır kenarı taşıyor (kırmızı), 3. düzgün
    s = Sahne(W, 700); x, y, w, h = 300, 40, 1000, 620
    s.ekle(rect(x, y, w, h, P["beyaz"], rx=8, sw=3), line(x + 120, y, x + 120, y + h, sw=2, color=P["kirmizi"]), line(x + w - 120, y, x + w - 120, y + h, sw=2, color=P["kirmizi"]))
    rows = [(760, "tire"), (880, "tas"), (700, ""), (760, "tire")]
    for i, (bw, t) in enumerate(rows):
        yy = y + 90 + i * 130
        s.ekle(rect(x + 70, yy - 30, 40, 40, P["beyaz"], rx=6, sw=2), bant(x + 150, yy, bw, 30, P["kirmizi"] if t == "tas" else None))
        if t == "tire": s.ekle(rect(x + 150 + bw + 14, yy + 10, 34, 10, P["kontur"], rx=4, sw=0.01))
        s.ekle(rect(x + 70, yy - 6, 40, 40, P["acik_gri"], rx=8, sw=2))
        s.etiket_bandi(x + 70, yy - 6, 40, 40)
    return s


def siir(x, y, w, h):
    o = [rect(x, y, w, h, P["beyaz"], rx=6, sw=3), rect(x + w * 0.3, y + h * 0.06, w * 0.4, h * 0.04, P["koyu_gri"], rx=6, sw=0.01)]
    for b in range(3):
        for i in range(4):
            ww = w * (0.6 if i % 2 == 0 else 0.48)
            o.append(bant(x + (w - ww) / 2, y + h * (0.17 + b * 0.27 + i * 0.058), ww, h * 0.024))
    return "\n".join(o)


def V06():  # şiir düzeni / düzyazı düzeni
    a = [rect(-5, -5, 810, 630, "#F4F4F4", sw=0.01), siir(180, 25, 440, 570)]
    b = [rect(-5, -5, 810, 630, "#F4F4F4", sw=0.01), sayfa_p(180, 25, 440, 570, (0, 5), 10)]
    return dizi(a, b)


def V07():  # diyalog düzeni: satır başında konuşan çocuğun yüzü ve konuşma çizgisi
    s = Sahne(W, 820); x, y, w = 300, 30, 1000
    s.ekle(rect(x, y, w, 760, P["beyaz"], rx=8, sw=3))
    kim = ["ece_on_duz", "kerem_on_duz", "ece_on_duz", "kerem_on_duz", "ece_on_duz"]
    for i, ad in enumerate(kim):
        yy = y + 70 + i * 140
        s.ekle(kirp(f"y{i}", x + 40, yy - 20, 100, 100, kisi(ad, x + 90, yy + 385, 420)), rect(x + 40, yy - 20, 100, 100, "none", rx=50, sw=3),
               rect(x + 175, yy + 22, 40, 10, P["kontur"], rx=4, sw=0.01), bant(x + 240, yy + 18, [600, 520, 680, 450, 560][i], 22))
    return s


def V08():  # afiş düzeni: doğru (başlık üstte, resim, satırlar) / başlık altta / resimsiz
    def af(kind, L, Hh):
        x, y, w, h = L / 2 - 120, 20, 240, 330
        o = [rect(x, y, w, h, P["yesil"], rx=14, sw=3)]
        if kind == 0:
            o += [bos_bant(x + 20, y + 16, w - 40, 44), rect(x + 20, y + 72, w - 40, 150, P["beyaz"], rx=10, sw=2.5), esya("cinar", x + w / 2, y + 215, 130),
                  satirlar(x + 30, y + 240, w - 60, 3, ara=24, kal=11, renk=P["beyaz"])]
        elif kind == 1:
            o += [rect(x + 20, y + 16, w - 40, 150, P["beyaz"], rx=10, sw=2.5), esya("cinar", x + w / 2, y + 160, 130), satirlar(x + 30, y + 185, w - 60, 3, ara=24, kal=11, renk=P["beyaz"]),
                  bos_bant(x + 20, y + 266, w - 40, 44)]
        else:
            o += [bos_bant(x + 20, y + 16, w - 40, 44), satirlar(x + 30, y + 90, w - 60, 8, ara=26, kal=11, renk=P["beyaz"])]
        return "\n".join(o)
    return nesneler([lambda L, Hh, k=k: af(k, L, Hh) for k in range(3)], 3, (500, 380))


def V09():  # alfabetik sıra: Kerem, Ayşe, Yusuf, Ece (ad bantları boş)
    return nesneler(["kerem_on_duz", "ayse_on_duz", "yusuf_on_duz", "ece_on_duz"], 4, (380, 400), boylar=[320] * 4)


def V10():  # öğretmen Kerem'in defterini kırmızı kalemle kontrol ediyor
    return S("ap_sinif", masa(700, ZY, 480, 230), K("ogrt_e_yan_oturan", 560, False, 560), rect(720, ZY - 252, 180, 22, P["beyaz"], rx=3, sw=2.5),
             E("kalem", 820, ZY - 300, 70, capa="merkez"), K("kerem_yan_duz", 1060, True))


def V11():  # sayıların yazımı: 3 elma, 5 kalem, 2 kedi (gruplar)
    def grup(ad, n, h, L, Hh, ara):
        bas = L / 2 - (n - 1) * ara / 2
        return "".join(esya(ad, bas + i * ara, Hh / 2 + h / 2, h) for i in range(n))
    return nesneler([lambda L, Hh: grup("elma", 3, 110, L, Hh, 120), lambda L, Hh: grup("kalem", 5, 150, L, Hh, 70), lambda L, Hh: grup("kedi", 2, 150, L, Hh, 180)], 3, (500, 340))


def V12():  # madde işaretli bilgi kartı: köpek resmi, 4 madde (nokta + bant)
    s = Sahne(W, 820); x, y, w, h = 450, 30, 700, 760
    s.ekle(rect(x, y, w, h, P["acik_sari"], rx=20, sw=3), bos_bant(x + 140, y + 30, 420, 60), rect(x + 60, y + 120, w - 120, 280, P["beyaz"], rx=14, sw=2.5),
           esya("kopek", x + w / 2, y + 380, 230))
    for i in range(4):
        yy = y + 450 + i * 70
        s.ekle(circle(x + 90, yy + 12, 12, P["kontur"], sw=0.01), bant(x + 130, yy, [460, 380, 500, 300][i], 24))
    return s


def V13():  # Ayşe salonda kitaptan (yazım kılavuzu) büyüteçle kontrol ediyor
    return S("ap_salon", masa(600, ZY, 460, 230), K("ayse_yan_oturan", 500), E("kitap_acik", 690, ZY - 236, 60), E("buyutec", 800, ZY - 280, 90, capa="merkez"),
             rect(860, ZY - 252, 150, 22, P["beyaz"], rx=3, sw=2.5))


def V14():  # liste düzeni (2 panel): numaralı maddeler alt alta / maddeler yan yana karışık
    def numarali(x, y):
        o = [rect(x, y, 440, 560, "#FFF9DB", rx=6, sw=3)]
        for i in range(5):
            yy = y + 60 + i * 95
            o += [circle(x + 60, yy + 12, 22, P["mavi"], sw=2), bant(x + 105, yy, [230, 180, 260, 200, 150][i], 24)]
        return "\n".join(o)
    def karisik(x, y):
        o = [rect(x, y, 440, 560, "#FFF9DB", rx=6, sw=3)]
        for i, (dx, dy, bw) in enumerate([(30, 60, 160), (220, 80, 180), (60, 190, 200), (280, 250, 120), (40, 380, 300)]):
            o.append(bant(x + dx, y + dy, bw, 24))
        return "\n".join(o)
    return dizi([rect(-5, -5, 810, 630, "#F4F4F4", sw=0.01), numarali(180, 30)], [rect(-5, -5, 810, 630, "#F4F4F4", sw=0.01), karisik(180, 30)])


def V15():  # başlıkta büyük harf: tahtada ortalanmış koyu başlık bandı, öğretmen gösteriyor, Yusuf yazıyor
    t = tahta(780, 190, 620, 330) + rect(950, 230, 280, 34, "#FFFFFF", rx=8, sw=0.01) + satirlar(840, 300, 500, 4, ara=50, kal=14, renk="#DDE8E2")
    return S("ap_sinif", t, K("ogrt_e_yan_gosteren", 650, False, 560), masa(260, ZY, 330, 200), K("yusuf_yan_oturan", 190))


PLAN = [
    ("V01", "seçenek ızgarası (özel ad)", "Dünya, Mars, Satürn, ay, güneş, yıldız", "K6 özel/genel ad, büyük harf", "Gök cismi", "6 alt bant", V01),
    ("V02", "nesne dizisi (virgül)", "Elma, armut, muz, ekmek; sepet; boş cümle bandı", "K6 virgül kullanımı", "Nesne sayısı", "cümle bandı", V02),
    ("V03", "işaret satırları", "Uyuyan kedi / yangın alarmı / şaşkın yüz; sonda boş kutu", "K6 nokta-ünlem-soru", "Satır ikonu", "3 kesik kutu", V03),
    ("V04", "seçenek ızgarası (sayfa)", "2, 3, 4 paragraflı sayfalar", "K12 paragraf sayma", "Girintiler", "3 alt bant", V04),
    ("V05", "sayfa (satır sonu)", "Tireli satır, kenarı taşan satır, düzgün satır", "K6 satır sonu bölme, hata bulma", "Kenar çizgisi", "4 küçük kutu", V05),
    ("V06", "karşılaştırma (2 panel)", "Şiir düzeni / düzyazı düzeni", "K6 metin biçimi", "Dize-kıta / paragraf", "2 panel bandı", V06),
    ("V07", "sayfa (diyalog)", "Ece-Kerem sırasıyla konuşma çizgili satırlar", "K6 konuşma çizgisi", "Yüz sırası", "yok", V07),
    ("V08", "seçenek ızgarası (afiş)", "Doğru afiş / başlık altta / resimsiz", "K5 afiş düzeni", "Başlık yeri", "3 alt bant", V08),
    ("V09", "seçenek ızgarası (alfabe)", "Kerem, Ayşe, Yusuf, Ece", "K7 alfabetik sıra", "Ad bantları", "4 alt bant", V09),
    ("V10", "sahne", "Öğretmen Kerem'in defterini kontrol ediyor", "K2 yazım denetimi", "Kalem", "yok", V10),
    ("V11", "sayma ızgarası", "3 elma, 5 kalem, 2 kedi", "K6 sayıların yazımı (rakam/yazı)", "Adet", "3 alt bant", V11),
    ("V12", "belge (bilgi kartı)", "Köpek resmi, 4 madde işaretli satır", "K6 madde işareti", "Nokta işaretleri", "başlık bandı", V12),
    ("V13", "sahne", "Ayşe kitap ve büyüteçle yazısını kontrol ediyor", "K2 yazım kılavuzu", "Kitap, büyüteç", "yok", V13),
    ("V14", "karşılaştırma (2 panel)", "Numaralı liste / karışık liste", "K5 liste düzeni", "Numaralar", "2 panel bandı", V14),
    ("V15", "sahne", "Tahtada ortalı başlık; öğretmen gösteriyor, Yusuf yazıyor", "K2 başlık yazımı", "Başlık bandı", "yok", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Yazma kurallarını uygulayabilme", "3. sınıf Türkçe, 1. dönem. Hedef görselli oran %55.", sys.argv)
