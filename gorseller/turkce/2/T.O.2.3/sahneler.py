"""T.O.2.3 Okuduklarını çözümleyebilme · 2. sınıf (hikâye unsurları, metin yapısı, başlık, söz varlığı, gerçek/hayal)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.O.2.3"


def bitki(x, zy, e, s=1.0):
    o = [ellipse(x, zy, 60 * s, 14 * s, P["kahve"], sw=2.5)]
    if e == 0: o.append(ellipse(x, zy - 5, 12 * s, 8 * s, P["acik_kahve"], sw=2))
    else:
        top = zy - (70 if e == 1 else 200) * s
        o.append(path(f"M{x},{zy} L{x},{top}", "none", sw=6 * s, extra=f'style="stroke:{P["koyu_yesil"]}"'))
        o += [ellipse(x - 25 * s, top + 12 * s, 25 * s, 11 * s, P["yesil"], sw=2.5), ellipse(x + 25 * s, top + 12 * s, 25 * s, 11 * s, P["yesil"], sw=2.5)]
        if e == 2:
            for k in range(6):
                a = math.radians(k * 60); o.append(circle(x + 24 * s * math.cos(a), top - 20 * s + 24 * s * math.sin(a), 17 * s, P["mor"], sw=2.5))
            o.append(circle(x, top - 20 * s, 15 * s, P["sari"], sw=2.5))
    return "\n".join(o)


def kar(w, h, n=24):
    return "\n".join(esya("kar_tanesi", 40 + (i * 157) % (w - 80), 30 + (i * 97) % (h - 300), 34, capa="merkez") for i in range(n))


def V01():  # unsur ızgarası (2x3): dede, orman, gece / Kerem, sahil, güneşli gündüz
    L, Hh = 500, 330
    def gok(gece):
        return [rect(-5, -5, L + 10, Hh + 10, "#2E3B5C" if gece else "#BFDCEF", sw=0.01)] + (
            [esya("ay_dolunay", 250, 160, 110, capa="merkez")] + [esya("yildiz", 80 + i * 110, 60 + (i % 2) * 200, 30, capa="merkez") for i in range(4)]
            if gece else [circle(250, 160, 70, P["sari"], sw=3)])
    return izgara([[rect(-5, -5, L + 10, Hh + 10, "#FFFFFF", sw=0.01), kisi("dede_on_duz", 250, 320, 300)], [parca("ap_orman", L / 2, Hh, yukseklik=Hh)], gok(True),
                   [rect(-5, -5, L + 10, Hh + 10, "#FFFFFF", sw=0.01), kisi("kerem_on_duz", 250, 320, 300)], [parca("ap_sahil", L / 2, Hh, yukseklik=Hh)], gok(False)],
                  3, L, Hh, bant=70)


def V02():  # KARIŞIK 4 panel: Ece arkadaşına kitabı anlatıyor / kütüphaneden kitap alıyor / evde okuyor / kitabı geri veriyor -> 2-3-4-1
    kp = lambda x, y: kitap_kapagi(x, y, 80, 110, P["turuncu"], ("leylek", 1))
    a = [parka("ap_okul_bahce"), pk("ece_yan_duz", 250), pk("ayse_yan_duz", 500, True)]
    b = [parka("ap_kutuphane"), pk("ece_yan_duz", 250), pk("ogrt_k_yan_duz", 560, True, 560), kp(320, 260)]
    c = [parka("ap_salon"), pk("ece_yan_oturan", 330), esya("kitap_acik", 420, PZ - 230, 45, capa="merkez")]
    d = [parka("ap_kutuphane"), pk("ece_yan_duz", 250), masa(420, PZ, 300, 170), kp(520, PZ - 290)]
    return paneller([a, b, c, d], LW, LH)


def V03():  # başlık-kapak: sonbahar ağacı, kar tanesi, arı ve çiçek kapakları
    def kap(ad, renk): return lambda L, Hh: kitap_kapagi(L / 2 - 140, 20, 280, 380, renk, (ad, 1))
    return nesneler([kap("sonbahar_agaci", P["turuncu"]), kap("kar_tanesi", P["mavi"]), kap("ari_cicek", P["yesil"])], 3, (500, 420))


def V04():  # zıt anlam çiftleri (4 çift): yaşlı/genç, sıcak/soğuk, açık/kapalı kitap, uzun/kısa ağaç
    L, Hh = 340, 300
    c = lambda ic: [rect(-5, -5, L + 10, Hh + 10, "#FFFFFF", sw=0.01)] + ic
    kapali = [rect(110, 80, 120, 160, P["kirmizi"], rx=6, sw=3), rect(110, 80, 18, 160, P["kontur"], rx=4, sw=0.01, extra='opacity="0.3"')]
    return izgara([c([kisi("dede_on_duz", 170, 290, 270)]), c([kisi("kerem_on_duz", 170, 290, 200)]),
                   c([circle(170, 150, 80, P["sari"], sw=3)]), c([esya("kar_tanesi", 170, 150, 160, capa="merkez")]),
                   c([esya("kitap_acik", 170, 160, 120, capa="merkez")]), c(kapali),
                   c([esya("cinar", 170, 290, 270)]), c([esya("cinar", 170, 290, 110)])], 4, L, Hh, bant=60)


def V05():  # giriş-gelişme-sonuç (3 panel): tohum ekme / sulama ve filiz / çiçek açmış, Kerem ve dede bakıyor
    a = pzemin("#F2F8EC", P["acik_kahve"]) + [pk("dede_yan_egilmis" if False else "dede_yan_duz", 200, False, 560), pk("kerem_yan_egilmis", 420), bitki(600, PZ, 0, 1.6)]
    b = pzemin("#F2F8EC", P["acik_kahve"]) + [pk("kerem_yan_duz", 380), bitki(600, PZ, 1, 1.6)] + [ellipse(560 + k * 22, 330 + (k % 2) * 30, 6, 10, P["deniz"], sw=1.5) for k in range(4)]
    c = pzemin("#F2F8EC", P["acik_kahve"]) + [pk("dede_yan_duz", 200, False, 560), pk("kerem_yan_duz", 380), bitki(600, PZ, 2, 1.6)]
    return dizi(a, b, c)


def V06():  # masal görseli: yüzü olan konuşan ağaç ve dalda serçe
    return S("ap_orman", E("cinar", 800, ZY, 700), yuz(800, 640, 55, "mutlu", P["acik_kahve"]), E("serce", 1000, 330, 80, True),
             K("ayse_yan_yukari", 400))


def V07():  # gerçek / hayal (2 panel): kedi süt içiyor / kedi şapkalı ve konuşuyor (balon)
    a = pzemin("#FFF6E5", P["ahsap"]) + [esya("kedi", 380, PZ, 240), ellipse(500, PZ - 6, 55, 15, P["beyaz"], sw=3)]
    b = pzemin("#FFF6E5", P["ahsap"]) + [esya("kedi", 380, PZ, 240), path("M330,300 L430,300 L410,240 L350,240 Z", P["mor"], sw=3),
                                         rect(310, 296, 140, 14, P["mor"], rx=6, sw=3), balon(470, 80, 290, 110, 420, 330)]
    return dizi(a, b)


def V08():  # şiir görseli: karlı köy
    return S("ap_koy", rect(0, 0, W, H, "#FFFFFF", sw=0.01, extra='opacity="0.4"'), kar(W, H), K("yusuf_yan_yuruyen", 800))


def V09():  # hikâye çizelgesi: başlık ikonları kişi / yer / zaman / olay; iki boş satır
    s = Sahne(W, 700)
    ust = [lambda x, y: kisi("kerem_on_duz", x, y + 60, 120), lambda x, y: esya("mustakil_ev", x, y, 110, capa="merkez"),
           lambda x, y: saat(x, y, 50, 9, 0), lambda x, y: esya("ucurtma", x, y, 110, capa="merkez")]
    x0, cw, ch = 140, 330, 150
    s.ekle(rect(x0, 60, cw * 4, ch * 3.4, P["beyaz"], rx=10, sw=3), rect(x0, 60, cw * 4, ch, P["acik_mavi"], rx=10, sw=3))
    for j in range(1, 4): s.ekle(line(x0 + j * cw, 60, x0 + j * cw, 60 + ch * 3.4, sw=2.5))
    for i in (1, 2.2): s.ekle(line(x0, 60 + ch * i, x0 + cw * 4, 60 + ch * i, sw=2.5))
    for j, fn in enumerate(ust): s.ekle(fn(x0 + (j + 0.5) * cw, 60 + ch / 2))
    return s


def V10():  # bilgilendirici: leylek göçü (2 panel): karlı köyde boş yuva / sıcak sahilde leylekler
    yuva = lambda x, y: ellipse(x, y, 70, 22, P["kahve"], sw=3)
    a = [parka("ap_koy"), rect(-5, -5, 810, 630, "#FFFFFF", sw=0.01, extra='opacity="0.4"'), kar(800, 620, 14), rect(380, 230, 16, 300, P["gri"], sw=2.5), yuva(388, 230)]
    b = [parka("ap_sahil"), esya("leylek", 300, 590, 200), esya("leylek", 520, 600, 180, True), circle(680, 90, 55, P["sari"], sw=3)]
    return dizi(a, b)


def V11():  # masal sahnesi: ormanda kurt ve koyun karşı karşıya
    return S("ap_orman", E("kurt", 520, ZY, 260), E("koyun", 1100, ZY, 230, True))


def V12():  # tablo: serçe, balık, kedi × göl, ağaç, ev (nerede yaşar) — boş hücreler
    s = Sahne(W, 700)
    s.ekle(ikon_tablo(300, 40, ["gol", "cinar", "mustakil_ev"], ["serce", "balik", "kedi"], hucre=(250, 150)))
    return s


def V13():  # okul eşyaları söz varlığı: kalem, silgili kalem, kalemlik, cetvel, okul çantası, boya kalemi
    return nesneler(["kalem", "silgi_kalem", "kalemlik", "cetvel", "okul_cantasi", "boya_kalemi"], 3, boylar=[200, 220, 220, 120, 240, 220])


def V14():  # 23 Nisan yürüyüşü: şehirde bayrak süsleri altında el ele yürüyen çocuklar
    return S("ap_sehir", E("bayrak_dizisi", 800, 250, 140, capa="merkez"), K("ece_yan_yuruyen", 430), K("kerem_yan_yuruyen", 650),
             K("ayse_yan_yuruyen", 870), K("yusuf_yan_yuruyen", 1090), K("ogrt_k_yan_duz", 1350, True, 560))


def V15():  # iki bilgi kartı: ceylan ve kurt
    return nesneler([lambda L, Hh: kart(30, 20, L - 60, Hh - 40, P["turuncu"], ("ceylan", 1), 3),
                     lambda L, Hh: kart(30, 20, L - 60, Hh - 40, P["koyu_gri"], ("kurt", 1), 3)], 2, (760, 560))


PLAN = [
    ("V01", "unsur ızgarası (2x3)", "Dede, orman, gece / Kerem, sahil, gündüz", "K6 hikâye unsuru eşleme", "Kişi-yer-zaman", "6 alt bant", V01),
    ("V02", "olay dizisi KARIŞIK (4 panel)", "Ece kitabı anlatıyor / ödünç alıyor / evde okuyor / iade ediyor (doğru 2-3-4-1)", "K7 sıralama, K8", "Mekân değişimi", "4 panel bandı", V02),
    ("V03", "seçenek ızgarası (kapak)", "Sonbahar ağacı, kar tanesi, arı-çiçek kapakları", "K6 başlık-kapak, K2", "Mevsim ipucu", "kapak bantları + 3 alt bant", V03),
    ("V04", "karşılaştırma ızgarası (4 çift)", "Yaşlı/genç, sıcak/soğuk, açık/kapalı, uzun/kısa", "K6 zıt anlam, K9", "Çift öğeler", "8 alt bant", V04),
    ("V05", "olay dizisi (giriş-gelişme-sonuç)", "Tohum ekme → sulama, filiz → çiçek açmış", "K7, K8 bölüm eşleme", "Bitkinin evresi", "3 panel bandı", V05),
    ("V06", "sahne (hayal)", "Ormanda yüzü olan gülümseyen ağaç, dalda serçe, Ayşe bakıyor", "K2 masal/gerçek, K9", "Ağacın yüzü", "yok", V06),
    ("V07", "karşılaştırma (2 panel)", "Kedi süt içiyor / şapkalı kedi konuşuyor", "K7 gerçek-hayal, K6", "Şapka, balon", "balon + 2 panel bandı", V07),
    ("V08", "sahne (şiir)", "Karlı köy, yürüyen Yusuf", "K2 şiirin konusu, K6", "Kar, köy", "yok", V08),
    ("V09", "tablo (hikâye çizelgesi)", "Başlıklar: Kerem, ev, saat 9, uçurtma; iki boş satır", "K8 boşluk doldurma, K5", "Sütun ikonları", "6 boş hücre", V09),
    ("V10", "bilgilendirici (2 panel)", "Karlı köyde boş yuva / sıcak sahilde leylekler", "K11 neden-sonuç, K2", "Mevsim, leyleğin yeri", "2 panel bandı", V10),
    ("V11", "sahne (masal)", "Ormanda kurt ve koyun karşı karşıya", "K2 kahramanlar, K13", "Karakterler", "yok", V11),
    ("V12", "tablo (boş)", "Serçe, balık, kedi × göl, ağaç, ev", "K5, K8 tabloya işaretleme", "Satır-sütun ikonları", "9 boş hücre", V12),
    ("V13", "seçenek ızgarası", "Kalem, silgili kalem, kalemlik, cetvel, çanta, boya", "K6 sözcük-resim, K9", "Nesne", "6 alt bant", V13),
    ("V14", "sahne", "23 Nisan: şehirde bayrak süsleri altında yürüyen çocuklar, öğretmen", "K2 ne zaman, BG", "Süsler, yürüyüş", "yok", V14),
    ("V15", "belge (2 bilgi kartı)", "Ceylan kartı ve kurt kartı", "K7 karşılaştırma, K5", "Kart resimleri", "kart satırları", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Okuduklarını çözümleyebilme", "2. sınıf Türkçe, 1. dönem. Okuma metni soruda; görsel unsurları taşır. Hedef görselli oran %60.", sys.argv)
