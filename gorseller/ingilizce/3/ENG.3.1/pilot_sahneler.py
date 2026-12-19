"""ENG.3.1 pilot görselleri (19.12.2026). Her görsel setin yalnız bir sorusunda kullanılır.
Çalıştırma: python3 -I pilot_sahneler.py [P01 P02 ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pilot_ortak import *

K = "ENG.3.1_"
W, H = 1600, 1000

# ---------------------------------------------------------------- P01 sabah okul kapısı
def P01():
    s = Sahne(W, H)
    arka(s, "ap_okul_bahce", W, H)
    s.ekle(gunes(1460, 110, 48))
    s.ekle(saat(250, 170, 82, 8, 0), etiket(250, 290, "8:00", 38))
    s.ekle(parca("okul_kapisi", 330, 960, yukseklik=430))
    s.ekle(kisi("ogrt_e_yan_duz", 760, 960, 600))
    s.ekle(parca("ayse_yan_yuruyen", 1120, 960, yukseklik=430, ayna=True))
    mx, my = bas_konum("ogrt_e", 760, 960, 600)
    o, w, h = balon(380, 50, "Good morning, Ayşe! How are you?", 40, 440, kuyruk=(770, my - 20))
    s.ekle(o)
    ax, ay = bas_konum("ayse", 1120, 960, 430)
    s.ekle(soru_balonu(1180, 300, 190, 110, kuyruk=(1110, ay - 10)))
    s.ekle(etiket(560, 930, "Mr. Kaya (principal)", 32, P["acik_sari"]), etiket(1290, 930, "Ayşe", 32, P["acik_sari"]))
    return kaydet(s, K + "P01")

# ---------------------------------------------------------------- P02 dört oda, dört çalışan
def P02():
    s = Sahne(W, 1060)
    pw, ph = 785, 500
    poz = [(10, 10), (805, 10), (10, 550), (805, 550)]
    icler = [
        ("ap_sinif", [kisi("ogrt_k_yan_gosteren", 470, 490, 380, ayna=True), parca("kerem_yan_oturan", 230, 495, yukseklik=250)]),
        ("ap_okul_bahce", [kisi("hizmetli_on_duz", 420, 490, 390), parca("cop_kutusu_sinif", 600, 490, yukseklik=130) if "cop_kutusu_sinif" in D else ""]),
        ("ap_hastane", [kisi("doktor_on_duz", 470, 490, 390), parca("ece_on_uzgun", 280, 490, yukseklik=270)]),
        (None, [rect(0, 0, pw, ph, "#F7EFE2", sw=0), rect(0, 400, pw, 100, "#E3D3B8", sw=0), kisi("esnaf_on_duz", 420, 360, 300),
                parca("kantin_tezgah", 400, 490, yukseklik=230), parca("yusuf_yan_duz", 120, 495, yukseklik=270)]),
    ]
    for i, ((x, y), (ap, ic)) in enumerate(zip(poz, icler)):
        panel(s, x, y, pw, ph, ic, ap=ap)
        s.ekle(numara(x + 50, y + 50, i + 1, 34, boy=42))
    return kaydet(s, K + "P02")

# ---------------------------------------------------------------- P03 tanıtım günü: çalışanlar kendini anlatıyor
def P03():
    s = Sahne(W, H)
    arka(s, "ap_sahne", W, H)
    kisiler = [("ogrt_k_on_duz", "I teach English."), ("esnaf_on_duz", "I sell sandwiches and juice."),
               ("hizmetli_on_duz", "I clean the school."), ("doktor_on_duz", "I help sick pupils.")]
    xs = [230, 620, 1000, 1380]
    for i, (ad, m) in enumerate(kisiler):
        x = xs[i]
        s.ekle(kisi(ad, x, 960, 520))
        o, w, h = balon(x - 175, 40 + (i % 2) * 150, m, 38, 350, kuyruk=(x + 10, 960 - 520 * 0.86 - 5), min_w=350)
        s.ekle(o)
        s.ekle(numara(x - 150, 960 - 520 * 0.55, i + 1, 32, P["acik_sari"], 40))
    return kaydet(s, K + "P03")

# ---------------------------------------------------------------- P04 okul krokisi, kesikli yol
def oda(x, y, w, h, ad, dolgu, boy=34, ikon=None):
    o = rect(x, y, w, h, dolgu, sw=4)
    if ikon: o += ikon
    return o + yazi(x + w / 2, y + 52, ad, boy, kalin=True)

def P04():
    s = Sahne(W, H)
    s.ekle(rect(20, 20, 1560, 900, "#F4F1EA", rx=8, sw=5))
    s.ekle(oda(20, 20, 420, 330, "LIBRARY", "#DCEBFA", ikon=parca("kitap_acik", 230, 300, yukseklik=150)))
    s.ekle(oda(440, 20, 380, 330, "CANTEEN", "#FDE7CF", ikon=parca("sandvic", 630, 300, yukseklik=140)))
    s.ekle(oda(820, 20, 380, 330, "CLASS 3A", "#E8F4DD", ikon=parca("okul_cantasi", 1010, 310, yukseklik=170)))
    s.ekle(oda(1200, 20, 380, 330, "MUSIC ROOM", "#F1E3F7", ikon=parca("piyano_dik", 1390, 310, yukseklik=170) if "piyano_dik" in D else ""))
    s.ekle(oda(20, 590, 520, 330, "GYM", "#E3F1F7", ikon=parca("futbol_topu", 280, 870, yukseklik=140)))
    s.ekle(oda(1060, 590, 520, 330, "ART ROOM", "#FBE8EF", ikon=parca("boya_paleti", 1320, 870, yukseklik=160)))
    s.ekle(oda(540, 590, 520, 330, "HALL", "#EFEFEF"))
    s.ekle(rect(700, 880, 200, 40, "#8A5A35", sw=3), yazi(800, 975, "ENTRANCE", 38, kalin=True))
    s.ekle(yazi(330, 485, "CORRIDOR", 38, P["gri"], True))
    s.ekle(f'<path d="M880,870 L880,470 L1470,470 L1470,700" fill="none" stroke="{P["kirmizi"]}" stroke-width="8" stroke-dasharray="18 12" stroke-linecap="round"/>')
    s.ekle(ok(1470, 640, 1470, 740, P["kirmizi"], k=8))
    s.ekle(yuz("kerem", 1180, 740, 50))
    return kaydet(s, K + "P04")

# ---------------------------------------------------------------- P05 koridor tabelası
def tabela(x, y, w, h, metin, yon, dolgu):
    """yon: 'sag', 'sol', 'yukari' ok tabelası."""
    if yon == "sag": pts = [(x, y), (x + w - 50, y), (x + w, y + h / 2), (x + w - 50, y + h), (x, y + h)]
    elif yon == "sol": pts = [(x + 50, y), (x + w, y), (x + w, y + h), (x + 50, y + h), (x, y + h / 2)]
    else: pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    o = poly(pts, dolgu, sw=4)
    tx = x + w / 2 + (-20 if yon == "sag" else 20 if yon == "sol" else 0)
    if yon == "yukari":
        o += ok(x + 50, y + h - 15, x + 50, y + 12, P["kontur"], k=7, uc=22)
        tx += 25
    return o + yazi(tx, y + h / 2 + 15, metin, 42, "#FFFFFF", True)

def P05():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, 700, "#F5EEDC", sw=0), rect(0, 700, W, 300, "#D9C7A6", sw=0), line(0, 700, W, 700, sw=4))
    s.ekle(rect(0, 0, W, 60, "#E8DDC4", sw=0))
    s.ekle(rect(560, 60, 22, 400, P["koyu_gri"], sw=3))
    s.ekle(tabela(160, 90, 420, 100, "LIBRARY", "sol", P["mavi"]))
    s.ekle(tabela(582, 210, 440, 100, "CANTEEN", "sag", P["turuncu"]))
    s.ekle(tabela(582, 330, 380, 100, "GYM", "yukari", P["yesil"]))
    s.ekle(parca("kapi_on", 120, 700, yukseklik=430) if "kapi_on" in D else "", parca("kapi_on", 1460, 700, yukseklik=430) if "kapi_on" in D else "")
    s.ekle(kisi("hizmetli_yan_gosteren", 1180, 960, 560, ayna=True))
    s.ekle(parca("yusuf_yan_duz", 820, 960, yukseklik=420))
    yx, yy = bas_konum("yusuf", 820, 960, 420)
    o, w, h = balon(540, 400, "Excuse me, where is the canteen?", 36, 400, kuyruk=(830, yy - 10))
    s.ekle(o)
    hx, hy = bas_konum("hizmetli", 1180, 960, 560)
    o, w, h = balon(1080, 220, "Look at the sign, please!", 36, 380, kuyruk=(1170, hy - 15))
    s.ekle(o)
    return kaydet(s, K + "P05")

# ---------------------------------------------------------------- P06 sınıfta doğum günü, 8 mum
def P06():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H)
    s.ekle(flama_dizisi(80, 70, 1520, 70, 16))
    s.ekle(rect(470, 150, 760, 90, P["acik_sari"], rx=14, sw=4), yazi(850, 212, "HAPPY BIRTHDAY, ECE!", 52, P["kirmizi"], True))
    s.ekle(rect(560, 690, 420, 26, P["ahsap"], rx=6, sw=3), rect(590, 716, 22, 240, P["kahve"], sw=2), rect(928, 716, 22, 240, P["kahve"], sw=2))
    s.ekle(pasta(770, 690, 330, 8))
    s.ekle(kisi("ogrt_k_yan_duz", 300, 960, 560))
    s.ekle(parca("ece_on_mutlu", 1100, 960, yukseklik=410))
    s.ekle(parca("kerem_yan_duz", 1300, 960, yukseklik=400, ayna=True), parca("ayse_on_duz", 1460, 960, yukseklik=400))
    s.ekle(parca("balonlar", 1500, 520, yukseklik=330))
    tx, ty = bas_konum("ogrt_k", 300, 960, 560)
    o, w, h = balon(40, 270, "How old are you today, Ece?", 38, 470, kuyruk=(330, ty - 10))
    s.ekle(o)
    return kaydet(s, K + "P06")

# ---------------------------------------------------------------- P07 doğum günü tablosu
COCUK = [("ece", "Ece", "8", "14 March"), ("kerem", "Kerem", "9", "2 July"), ("ayse", "Ayşe", "9", "23 April"), ("yusuf", "Yusuf", "8", "5 November")]
def P07():
    s = Sahne(W, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#FFF9EC", rx=20, sw=4))
    s.ekle(yazi(800, 100, "CLASS 3A · OUR BIRTHDAYS", 52, P["lacivert"], True))
    rows = []
    for ad, n, yas, dg in COCUK:
        rows.append([lambda x, y, w, h, ad=ad, n=n: yuz(ad, x + 80, y + h / 2, h * 0.36) + yazi(x + 170, y + h / 2 + 16, n, 46, kalin=True, hiza="start"), yas, dg])
    o, th = tablo(170, 140, [470, 300, 490], 175, ["Name", "Age", "Birthday"], rows, boy=46, bas_h=95)
    s.ekle(o)
    return kaydet(s, K + "P07")

# ---------------------------------------------------------------- P08 tahtada ay kartları
def P08():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H, dx=380)
    s.ekle(rect(80, 90, 1100, 460, "#3F6B4F", rx=8, sw=6), rect(70, 80, 1120, 480, "none", rx=10, sw=10, extra='style="stroke:#9C6B3F"'))
    kart = [("MARCH", "#CDEBC0"), ("APRIL", "#CDEBC0"), ("?", "#FFF4C2"), ("JUNE", "#FCE3B5")]
    for i, (m, c) in enumerate(kart):
        x = 120 + i * 265
        s.ekle(rect(x, 190, 240, 280, c, rx=14, sw=4), circle(x + 120, 205, 12, P["kirmizi"], sw=2))
        s.ekle(yazi(x + 120, 360, m, 80 if m == "?" else 46, kalin=True))
        s.ekle(numara(x + 120, 430, i + 3, 0.1, "none", 1) if False else "")
    s.ekle(yazi(630, 150, "Months of the year", 44, "#FFFFFF", True))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1320, 960, 580, ayna=True))
    s.ekle(parca("kerem_yan_oturan", 420, 990, yukseklik=330), parca("ece_yan_oturan", 780, 990, yukseklik=330))
    tx, ty = bas_konum("ogrt_k", 1320, 960, 580)
    o, w, h = balon(1190, 80, "Which month comes after April?", 36, 380, kuyruk=(1310, ty - 10))
    s.ekle(o)
    return kaydet(s, K + "P08")

# ---------------------------------------------------------------- P09 dört mevsim fotoğrafı
def P09():
    s = Sahne(W, 1000)
    pw, ph = 770, 470
    poz = [(20, 20), (810, 20), (20, 510), (810, 510)]
    gok = {"yaz": "#BFE3F5", "kis": "#DCE6EF", "ilkbahar": "#D7EEF7", "sonbahar": "#F6E2C6"}
    zemin = {"yaz": "#EED7A6", "kis": "#FFFFFF", "ilkbahar": "#9CCB78", "sonbahar": "#D9B98C"}
    sira = ["ilkbahar", "kis", "yaz", "sonbahar"]
    for i, ((x, y), m) in enumerate(zip(poz, sira)):
        ic = [rect(0, 0, pw, ph, gok[m], sw=0), rect(0, 360, pw, 110, zemin[m], sw=0)]
        if m == "kis":
            ic += [kar(80 + j * 97 % 700, 40 + (j * 53) % 250, 12) for j in range(14)]
            ic += [circle(560, 330, 60, "#FFFFFF", sw=3), circle(560, 240, 42, "#FFFFFF", sw=3), poly([(560, 240), (600, 248), (560, 254)], P["turuncu"], sw=2)]
            ic += [agac(160, 370, 300, m), parca("ayse_on_montlu_bereli", 380, 450, yukseklik=300)]
        if m == "yaz":
            ic += [gunes(650, 90, 45), rect(0, 300, pw, 70, P["deniz"], sw=0), parca("kerem_on_mutlu", 380, 450, yukseklik=300), agac(130, 380, 260, m)]
        if m == "ilkbahar":
            ic += [agac(150, 380, 300, m), agac(620, 380, 260, m)] + [circle(260 + j * 50, 420 + (j % 2) * 20, 10, "#F7A8C4", sw=2) for j in range(6)] + [parca("ece_on_duz", 400, 450, yukseklik=300)]
        if m == "sonbahar":
            ic += [agac(150, 380, 300, m), agac(620, 380, 280, m), parca("yusuf_on_duz", 400, 450, yukseklik=300)] + [ellipse(250 + j * 60, 430 + (j % 3) * 10, 14, 7, P["koyu_turuncu"], sw=2) for j in range(5)]
        panel(s, x, y, pw, ph, ic)
        s.ekle(numara(x + 45, y + 45, i + 1, 32, boy=40))
    return kaydet(s, K + "P09")

# ---------------------------------------------------------------- P10 davetiye
def P10():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#EAF2F8", sw=0))
    s.ekle(rect(260, 40, 1080, 920, "#FFFDF5", rx=24, sw=5), rect(285, 65, 1030, 870, "none", rx=18, sw=3, extra=f'style="stroke:{P["turuncu"]}" stroke-dasharray="14 10"'))
    s.ekle(parca("balonlar", 180, 560, yukseklik=420), parca("hediye_kutusu", 1440, 960, yukseklik=240), parca("konfeti", 1450, 300, yukseklik=280))
    s.ekle(yazi(800, 150, "BIRTHDAY PARTY!", 72, P["kirmizi"], True))
    s.ekle(yazi(800, 230, "Dear Ece,", 46, hiza="middle", italik=True))
    s.ekle(yazi(800, 300, "Come to my birthday party. I'm nine now!", 42))
    satir = [("Date:", "Saturday, 2 July"), ("Time:", "3 pm"), ("Place:", "Kerem's house, Park Street")]
    for i, (a, b) in enumerate(satir):
        y = 420 + i * 100
        s.ekle(rect(360, y - 58, 880, 82, P["acik_sari"] if i % 2 == 0 else "#FDEBD3", rx=14, sw=2.5))
        s.ekle(yazi(390, y, a, 44, P["koyu_turuncu"], True, hiza="start"), yazi(600, y, b, 44, hiza="start"))
    s.ekle(pasta(560, 860, 210, 9))
    s.ekle(yazi(1010, 790, "From: Kerem", 46, kalin=True, italik=True))
    s.ekle(yuz("kerem", 1010, 880, 55))
    return kaydet(s, K + "P10")

# ---------------------------------------------------------------- P11 29 Ekim töreni
def P11():
    s = Sahne(W, H)
    arka(s, "ap_okul_bahce", W, H)
    s.ekle(kirmizi_bayrak_dizisi(40, 60, 1560, 60, 12))
    s.ekle(rect(430, 170, 740, 100, "#FFFFFF", rx=12, sw=4), yazi(800, 240, "29 OCTOBER", 64, "#E30A17", True))
    s.ekle(rect(1300, 220, 14, 740, P["gri"], sw=2), turk_bayragi(1314, 230, 210))
    s.ekle(kisi("ogrt_e_on_duz", 1150, 960, 560))
    for i, ad in enumerate(["ece_arka", "kerem_arka", "ayse_arka", "yusuf_arka"]):
        x = 230 + i * 200
        s.ekle(parca(ad, x, 980, yukseklik=400))
        s.ekle(line(x + 70, 800, x + 70, 560, sw=4, color=P["kahve"]), turk_bayragi(x + 72, 560, 90))
    return kaydet(s, K + "P11")

# ---------------------------------------------------------------- P12 bayram afişleri panosu
def P12():
    s = Sahne(W, 1000)
    s.ekle(rect(20, 20, 1560, 960, P["mantar"], rx=14, sw=6))
    afis = [("23 April", "cocuk"), ("19 May", "top"), ("30 August", "defne"), ("29 October", "bayrak")]
    for i, (t, tip) in enumerate(afis):
        x = 60 + i * 380; y = 90
        s.ekle(rect(x, y, 340, 820, "#FFFFFF", rx=8, sw=4), circle(x + 170, y + 16, 12, P["kirmizi"], sw=2))
        s.ekle(turk_bayragi(x + 95, y + 60, 150))
        if tip == "cocuk":
            for j, ad in enumerate(["ece_on_el_sallayan", "kerem_on_el_sallayan"]):
                s.ekle(parca(ad, x + 100 + j * 140, y + 610, yukseklik=330))
        if tip == "top":
            s.ekle(parca("kerem_yan_kosan", x + 170, y + 600, yukseklik=320), parca("futbol_topu", x + 270, y + 600, yukseklik=70))
        if tip == "defne":
            s.ekle(circle(x + 170, y + 420, 130, "#FFF4C2", sw=3))
            for k_ in range(7):
                import math as _m
                a = _m.radians(200 + k_ * 20)
                s.ekle(ellipse(x + 170 + 120 * _m.cos(a), y + 420 + 120 * _m.sin(a) + 0, 22, 11, P["yesil"], sw=2, extra=f'transform="rotate({200 + k_*20 + 90} {x + 170 + 120*_m.cos(a):.0f} {y + 420 + 120*_m.sin(a):.0f})"'))
                a = _m.radians(-20 - k_ * 20)
                s.ekle(ellipse(x + 170 + 120 * _m.cos(a), y + 420 + 120 * _m.sin(a), 22, 11, P["yesil"], sw=2, extra=f'transform="rotate({-20 - k_*20 + 90} {x + 170 + 120*_m.cos(a):.0f} {y + 420 + 120*_m.sin(a):.0f})"'))
            s.ekle(yildiz(x + 170, y + 420, 70, P["kirmizi"]))
        if tip == "bayrak":
            s.ekle(kirmizi_bayrak_dizisi(x + 20, y + 300, x + 320, y + 300, 4), parca("okul", x + 170, y + 600, genislik=300))
        s.ekle(rect(x + 20, y + 650, 300, 130, P["acik_sari"], rx=10, sw=3), yazi(x + 170, y + 732, t, 42, P["kirmizi"], True))
    return kaydet(s, K + "P12")

# ---------------------------------------------------------------- P13 Yusuf "All about me" sunumu
def P13():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H)
    s.ekle(rect(560, 80, 560, 520, "#FFFFFF", rx=14, sw=5), rect(560, 80, 560, 100, P["mavi"], rx=14, sw=5), rect(563, 160, 554, 20, P["mavi"], sw=0))
    s.ekle(yazi(840, 150, "ALL ABOUT ME", 50, "#FFFFFF", True))
    s.ekle(yuz("yusuf", 690, 290, 80))
    for i, (a, b) in enumerate([("Name:", "Yusuf"), ("Age:", "8"), ("Birthday:", "5 November")]):
        y = 260 + i * 70 if i < 1 else 400 + (i - 1) * 80
        if i == 0: s.ekle(yazi(800, 270, a, 40, P["mavi"], True, "start"), yazi(800, 320, b, 44, kalin=True, hiza="start"))
        else: s.ekle(yazi(590, y + 40, a, 36, P["mavi"], True, "start"), yazi(1095, y + 40, b, 40, kalin=True, hiza="end"))
    s.ekle(parca("yusuf_on_gosteren", 1260, 960, yukseklik=440, ayna=True))
    yx, yy = bas_konum("yusuf", 1260, 960, 440)
    o, w, h = balon(1150, 130, "My birthday is in summer!", 40, 420, kuyruk=(1265, yy - 25))
    s.ekle(o)
    s.ekle(parca("ece_yan_oturan", 230, 1000, yukseklik=330), parca("kerem_yan_oturan", 480, 1000, yukseklik=330))
    return kaydet(s, K + "P13")

# ---------------------------------------------------------------- P14 okul çıkışı, vedalaşma
def P14():
    s = Sahne(W, H)
    arka(s, "ap_okul_bahce", W, H)
    s.ekle(rect(0, 0, W, 560, "#F6B26B", sw=0, extra='opacity="0.18"'))
    s.ekle(gunes(1480, 300, 50, "#F29E4C"))
    s.ekle(saat(200, 150, 82, 15, 30), etiket(200, 270, "3:30 pm", 36))
    s.ekle(parca("okul_kapisi", 280, 960, yukseklik=380))
    s.ekle(parca("baba_yan_el_tutan", 1350, 960, yukseklik=560))
    s.ekle(parca("kerem_yan_yuruyen", 1180, 960, yukseklik=420, ayna=True))
    s.ekle(parca("ece_on_el_sallayan", 760, 960, yukseklik=420))
    kx, ky = bas_konum("kerem", 1180, 960, 420)
    o, w, h = balon(930, 230, "Goodbye, Ece!", 42, 400, kuyruk=(1175, ky - 10))
    s.ekle(o)
    ex, ey = bas_konum("ece", 760, 960, 420)
    s.ekle(soru_balonu(560, 300, 190, 110, kuyruk=(740, ey - 10)))
    s.ekle(etiket(760, 940, "Ece", 32, P["acik_sari"]), etiket(1060, 940, "Kerem", 32, P["acik_sari"]))
    return kaydet(s, K + "P14")

# ---------------------------------------------------------------- P15 yeni öğrenci tanıtımı
def P15():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H)
    s.ekle(kisi("ogrt_k_yan_gosteren", 330, 960, 590))
    s.ekle(parca("yusuf_on_duz", 560, 960, yukseklik=420))
    s.ekle(parca("okul_cantasi", 650, 960, yukseklik=130))
    for x, ad in ((980, "ece_yan_oturan"), (1220, "kerem_yan_oturan"), (1460, "ayse_yan_oturan")):
        s.ekle(parca(ad, x, 990, yukseklik=350, ayna=True))
    tx, ty = bas_konum("ogrt_k", 330, 960, 590)
    o, w, h = balon(40, 90, "Class, this is Yusuf. He is our new friend.", 40, 560, kuyruk=(330, ty - 15))
    s.ekle(o)
    s.ekle(etiket(560, 945, "Yusuf", 32, P["acik_sari"]))
    return kaydet(s, K + "P15")

# ---------------------------------------------------------------- grafikler
def bar_grafik(baslik, etiketler, degerler, renkler, ust=10, ylabel="Number of pupils", w_in=8.6, h_in=5.6, adim=None):
    def ciz(fig, ax):
        b = ax.bar(etiketler, degerler, color=renkler, edgecolor="#3A3A3A", linewidth=1.6, width=0.62, zorder=3)
        ax.set_ylim(0, ust); ax.set_yticks(range(0, ust + 1, adim or (1 if ust <= 10 else 2)))
        ax.grid(axis="y", color="#D5DAE0", linewidth=1, zorder=0)
        ax.set_ylabel(ylabel, fontsize=16, fontweight="bold")
        ax.set_title(baslik, fontsize=19, fontweight="bold", color="#34507A", pad=12)
        for sp in ("top", "right"): ax.spines[sp].set_visible(False)
        ax.tick_params(axis="x", labelsize=16); ax.tick_params(axis="y", labelsize=15)
    return grafik_png(ciz, w_in, h_in)

def P16():
    s = Sahne(W, H)
    uri, (pw, ph) = bar_grafik("Birthdays in Class 3A", ["winter", "spring", "summer", "autumn"], [5, 8, 4, 7],
                               ["#BFDCEF", "#B9E0A5", "#FBE38E", "#F6C08E"])
    gw = 1150; gh = gw * ph / pw
    s.ekle(rect(20, 20, gw + 40, H - 40, "#FFFFFF", rx=16, sw=4), gomulu_resim(uri, 40, 40 + (H - 80 - gh) / 2, gw, gh))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1400, 960, 620, ayna=True))
    for i, m in enumerate(["kis", "ilkbahar", "yaz", "sonbahar"]): pass
    return kaydet(s, K + "P16")

def P17():
    s = Sahne(W, H)
    uri, (pw, ph) = bar_grafik("Chess Club: Birthday Months", ["Jan", "Feb", "Mar", "Apr", "May", "Jun"], [3, 1, 4, 2, 5, 2],
                               ["#BFDCEF", "#BFDCEF", "#B9E0A5", "#B9E0A5", "#B9E0A5", "#FBE38E"], ust=6, w_in=8.8)
    gw = 1180; gh = gw * ph / pw
    s.ekle(rect(380, 20, gw + 40, H - 40, "#FFFFFF", rx=16, sw=4), gomulu_resim(uri, 400, 40 + (H - 80 - gh) / 2, gw, gh))
    s.ekle(parca("ayse_on_gosteren", 190, 960, yukseklik=470))
    s.ekle(parca("satranc", 180, 300, yukseklik=170) if "satranc" in D else "")
    return kaydet(s, K + "P17")

# ---------------------------------------------------------------- P18 kütüphanede telefon
def P18():
    s = Sahne(W, H)
    arka(s, "ap_kutuphane", W, H)
    s.ekle(telefon(40, 60, 470, 600, "Mom", [(False, "Where are you, Ayşe? I'm at the school gate."), (True, "I'm in the ......... ."), (False, "OK! See you soon.")], 34, avatar="anne"))
    s.ekle(parca("ayse_yan_oturan", 1010, 980, yukseklik=430))
    s.ekle(parca("kitap_acik", 1180, 800, yukseklik=90))
    s.ekle(parca("kitap_yigini", 1420, 820, yukseklik=150))
    return kaydet(s, K + "P18")

# ---------------------------------------------------------------- P19 Kerem'in okul günü (saatli paneller)
def P19():
    s = Sahne(W, 1060)
    pw, ph = 785, 520
    poz = [(10, 10), (805, 10), (10, 540), (805, 540)]
    saatler = [(9, 0, "9:00"), (10, 30, "10:30"), (12, 0, "12:00"), (14, 0, "2:00 pm")]
    icler = [
        (None, [rect(0, 0, pw, ph, "#E3F1F7", sw=0), rect(0, 380, pw, 140, "#D9B98C", sw=0), rect(60, 80, 12, 300, P["gri"], sw=2),
                circle(66, 80, 40, "none", sw=5), parca("kerem_yan_kosan", 420, 500, yukseklik=330), parca("futbol_topu", 560, 500, yukseklik=80)]),
        ("ap_kutuphane", [parca("kerem_yan_oturan", 420, 510, yukseklik=310), parca("kitap_acik", 560, 380, yukseklik=70)]),
        (None, [rect(0, 0, pw, ph, "#F7EFE2", sw=0), rect(0, 420, pw, 100, "#E3D3B8", sw=0), kisi("esnaf_on_duz", 560, 360, 280),
                parca("kantin_tezgah", 560, 500, yukseklik=210), parca("kerem_yan_yemek_yiyen", 230, 510, yukseklik=300)]),
        (None, [rect(0, 0, pw, ph, "#FBE8EF", sw=0), rect(0, 420, pw, 100, "#E8D8C8", sw=0), parca("tuval_sovale", 560, 500, yukseklik=330),
                parca("kerem_yan_duz", 360, 505, yukseklik=310), parca("boya_paleti", 420, 380, yukseklik=80)]),
    ]
    for i, ((x, y), (ap, ic), (hh, mm, et)) in enumerate(zip(poz, icler, saatler)):
        panel(s, x, y, pw, ph, ic, ap=ap)
        s.ekle(saat(x + 95, y + 95, 70, hh, mm), etiket(x + 95, y + 205, et, 34))
    return kaydet(s, K + "P19")

# ---------------------------------------------------------------- P20 Ayşe-Kerem mesajlaşma
def P20():
    s = Sahne(W, H)
    arka(s, "ap_salon", W, H, dx=-200)
    s.ekle(parca("ayse_yan_oturan", 330, 990, yukseklik=420))
    s.ekle(rect(700, 0, 900, H, "#FFFFFF", sw=0, extra='opacity="0.6"'))
    s.ekle(telefon(800, 20, 700, 960, "Kerem", [(True, "Hi Kerem! When is your birthday?"), (False, "It's on 2 July. Come to my party!"),
                                             (True, "Great! How old are you?"), (False, "?")], 38, avatar="kerem"))
    s.ekle(etiket(330, 930, "Ayşe", 34, P["acik_sari"]))
    return kaydet(s, K + "P20")

# ---------------------------------------------------------------- P21 kütüphane kartları
def kimlik(x, y, w, h, ad, alanlar, renk, baslik="LIBRARY CARD"):
    o = rect(x, y, w, h, "#FFFFFF", rx=20, sw=4) + rect(x, y, w, 80, renk, rx=20, sw=4) + rect(x + 3, y + 60, w - 6, 20, renk, sw=0)
    o += yazi(x + w / 2, y + 56, baslik, 36, "#FFFFFF", True)
    o += yuz(ad, x + w / 2, y + 190, 85)
    for i, (a, b) in enumerate(alanlar):
        yy = y + 340 + i * 62
        o += yazi(x + 28, yy, a, 29, P["koyu_gri"], True, "start") + yazi(x + w - 28, yy, b, 34, kalin=True, hiza="end")
        o += line(x + 25, yy + 18, x + w - 25, yy + 18, sw=1.5, color=P["gri"])
    return o

def P21():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, P["ahsap"], sw=0))
    for i in range(8): s.ekle(line(0, 120 * i + 40, W, 120 * i + 60, sw=2, color="#D2B486"))
    kartlar = [("ece", [("Name:", "Ece"), ("Class:", "3A"), ("Age:", "8"), ("Birthday:", "14 March")], P["mavi"]),
               ("ayse", [("Name:", "Ayşe"), ("Class:", "3A"), ("Age:", "9"), ("Birthday:", "23 April")], P["yesil"]),
               ("yusuf", [("Name:", "Yusuf"), ("Class:", "3A"), ("Age:", "8"), ("Birthday:", "5 November")], P["mor"])]
    for i, (ad, al, r) in enumerate(kartlar):
        s.ekle(f'<g transform="rotate({(-3, 2, -2)[i]} {60 + i*510 + 240} 500)">' + kimlik(60 + i * 510, 160, 480, 640, ad, al, r) + "</g>")
    s.ekle(parca("kitap_yigini", 1450, 990, yukseklik=170), parca("kalem", 140, 960, yukseklik=60, capa="merkez", aci=80) if "kalem" in D else "")
    return kaydet(s, K + "P21")

# ---------------------------------------------------------------- P22 ay kartı tutan çocuklar
def P22():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H)
    cocuk = [("ece", "JANUARY", "Ece"), ("kerem", "FEBRUARY", "Kerem"), ("ayse", "APRIL", "Ayşe"), ("yusuf", "MARCH", "Yusuf")]
    for i, (ad, ay, n) in enumerate(cocuk):
        x = 260 + i * 360
        s.ekle(parca(ad + "_on_duz", x, 930, yukseklik=520))
        s.ekle(rect(x - 150, 560, 300, 140, "#FFFFFF", rx=12, sw=4), yazi(x, 648, ay, 46 if len(ay) < 8 else 40, P["lacivert"], True))
        s.ekle(etiket(x, 960, n, 34, P["acik_sari"]))
    s.ekle(rect(470, 40, 660, 90, P["acik_sari"], rx=14, sw=4), yazi(800, 102, "Months in order", 48, kalin=True))
    return kaydet(s, K + "P22")

# ---------------------------------------------------------------- P23 kantin
def P23():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#F7EFE2", sw=0), rect(0, 760, W, 240, "#E3D3B8", sw=0))
    s.ekle(rect(80, 60, 560, 420, "#2F4F3F", rx=12, sw=5), yazi(360, 130, "CANTEEN MENU", 46, "#FFFFFF", True))
    men = [("sandvic", "sandwich"), ("meyve_suyu", "juice"), ("sut", "milk"), ("kek", "cake")]
    for i, (pc, n) in enumerate(men):
        yy = 190 + i * 72
        s.ekle(parca(pc, 150, yy + 30, yukseklik=58), yazi(210, yy + 18, n, 40, "#FFFFFF", hiza="start"))
    s.ekle(saat(1450, 140, 80, 10, 30))
    s.ekle(kisi("esnaf_on_duz", 1020, 640, 430), parca("kantin_tezgah", 1050, 940, yukseklik=420))
    s.ekle(parca("yusuf_yan_duz", 470, 950, yukseklik=430))
    o, w, h = balon(640, 70, "Hello, Yusuf! Can I help you?", 40, 400, kuyruk=(1000, 640 - 430 * 0.86 - 10))
    s.ekle(o)
    yx, yy = bas_konum("yusuf", 470, 950, 430)
    s.ekle(soru_balonu(560, 470, 180, 110, kuyruk=(500, yy - 10)))
    return kaydet(s, K + "P23")

# ---------------------------------------------------------------- P24 koridorda üç kapı
def P24():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, 720, "#F5EEDC", sw=0), rect(0, 720, W, 280, "#D9C7A6", sw=0), line(0, 720, W, 720, sw=4))
    kapilar = [("MUSIC ROOM", "#F1E3F7"), ("GARDEN", "#E8F4DD"), ("LIBRARY", "#DCEBFA")]
    for i, (ad, c) in enumerate(kapilar):
        x = 300 + i * 500
        s.ekle(parca("kapi_on", x, 720, yukseklik=440))
        s.ekle(rect(x - 160, 140, 320, 90, c, rx=10, sw=4), yazi(x, 202, ad, 40, kalin=True))
        s.ekle(numara(x, 90, i + 1, 34, P["acik_sari"], 42))
    s.ekle(parca("saksi_bitki", 550, 720, yukseklik=150))
    s.ekle(kisi("ogrt_k_yan_gosteren", 160, 990, 520))
    for x, ad in ((560, "ece_arka"), (760, "kerem_arka"), (960, "ayse_arka"), (1160, "yusuf_arka")):
        s.ekle(parca(ad, x, 990, yukseklik=330))
    tx, ty = bas_konum("ogrt_k", 160, 990, 520)
    o, w, h = balon(1180, 760, "Let's go out and play in the garden!", 36, 400, kuyruk=(1170, 760 - 10) if False else None)
    o, w, h = balon(20, 260, "Let's go out and play in the garden!", 34, 290, kuyruk=(170, ty - 10))
    s.ekle(o)
    return kaydet(s, K + "P24")

# ---------------------------------------------------------------- P25 revir: yanlış hitap
def P25():
    s = Sahne(W, H)
    arka(s, "ap_hastane", W, H)
    s.ekle(rect(560, 40, 480, 90, "#FFFFFF", rx=12, sw=4), yazi(800, 102, "NURSE'S ROOM", 46, P["kirmizi"], True))
    s.ekle(saat(1440, 140, 80, 9, 0), etiket(1440, 260, "9:00 am", 34))
    s.ekle(kisi("doktor_yan_duz", 1080, 960, 580, ayna=True))
    s.ekle(parca("kerem_on_uzgun", 620, 960, yukseklik=430))
    s.ekle(rect(560, 700, 60, 28, "#F3E1C6", rx=6, sw=2.5, extra='transform="rotate(-20 590 714)"'))
    kx, ky = bas_konum("kerem", 620, 960, 430)
    o, w, h = balon(130, 230, "Good morning, canteen seller! My arm hurts.", 40, 470, kuyruk=(600, ky - 10))
    s.ekle(o)
    return kaydet(s, K + "P25")

# ---------------------------------------------------------------- P26 karışık sıralı dört kare
def P26():
    s = Sahne(W, 1060)
    pw, ph = 785, 520
    poz = [(10, 10), (805, 10), (10, 540), (805, 540)]
    kare = [("K", "ap_okul_bahce", "ece", "Hello! I'm Ece. What's your name?", "sabah"),
            ("L", "ap_okul_bahce", "ece", "Goodbye, Ayşe! See you tomorrow.", "aksam"),
            ("M", "ap_okul_bahce", "ece", "Nice to meet you, Ayşe!", "sabah"),
            ("N", "ap_okul_bahce", "ayse", "Hi! I'm Ayşe.", "sabah")]
    for (x, y), (har, ap, kim, m, vakit) in zip(poz, kare):
        ic = []
        if vakit == "aksam": ic.append(rect(0, 0, pw, ph, "#F29E4C", sw=0, extra='opacity="0.22"'))
        ic += [parca("ece_yan_duz", 250, 505, yukseklik=310), parca("ayse_yan_duz", 540, 505, yukseklik=310, ayna=True)]
        if vakit == "aksam": ic += [parca("okul_cantasi", 180, 505, yukseklik=90)]
        kx = 250 if kim == "ece" else 540
        bx = 30 if kim == "ece" else 330
        o, w, h = balon(bx, 30, m, 34, 420, kuyruk=(kx + (15 if kim == "ece" else -15), 505 - 310 * 0.82))
        ic.append(o)
        panel(s, x, y, pw, ph, ic, ap=ap)
        s.ekle(numara(x + pw - 50, y + 50, har, 34, P["acik_sari"], 40))
    return kaydet(s, K + "P26")

# ---------------------------------------------------------------- takvim sahneleri
def lejant(x, y, ogeler, boy=36):
    o = rect(x, y, 470, 40 + 110 * len(ogeler), "#FFFFFF", rx=14, sw=3.5)
    for i, (fn, dl, m) in enumerate(ogeler):
        yy = y + 30 + i * 110
        o += rect(x + 20, yy, 100, 85, dl, rx=10, sw=2.5) + fn(x + 70, yy + 42, 30)
        o += yazi(x + 140, yy + 56, m, boy, kalin=True, hiza="start")
    return o

def P27():
    s = Sahne(W, 1000)
    arka(s, "ap_sinif", W, 1000, dx=300, olcek=1.2)
    o, th = takvim(40, 30, 900, "April", 30, 3, {23: ("#FBD0D0", ikon_bayrak, ""), 9: ("#DCEBFA", ikon_otobus, ""), 14: ("#FCE3EA", ikon_pasta, "")}, yil=2027)
    s.ekle(o)
    s.ekle(lejant(1000, 40, [(ikon_otobus, "#DCEBFA", "school trip"), (ikon_pasta, "#FCE3EA", "Selin's birthday"), (ikon_bayrak, "#FBD0D0", "national day")]))
    s.ekle(parca("ece_yan_gosteren" if "ece_yan_gosteren" in D else "ece_on_gosteren", 1250, 990, yukseklik=430, ayna=True))
    return kaydet(s, K + "P27")

def P28():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#F4EFE6", sw=0))
    o, th = takvim(40, 30, 900, "October", 31, 3, {8: ("#DCEBFA", ikon_otobus, ""), 14: ("#FCE3EA", ikon_pasta, ""), 29: ("#FBD0D0", ikon_bayrak, "")}, baslik_renk=P["koyu_turuncu"], yil=2026)
    s.ekle(o)
    s.ekle(lejant(1000, 40, [(ikon_otobus, "#DCEBFA", "school trip"), (ikon_pasta, "#FCE3EA", "Mert's birthday"), (ikon_bayrak, "#FBD0D0", "national day")]))
    s.ekle(agac(1130, 960, 330, "sonbahar"), parca("kerem_on_duz", 1380, 960, yukseklik=400))
    return kaydet(s, K + "P28")

# ---------------------------------------------------------------- P29 parkta dört çocuk, doğum ayları
def P29():
    s = Sahne(W, H)
    arka(s, "ap_park", W, H)
    cocuk = [("ece", "My birthday is in March."), ("kerem", "My birthday is in July."), ("ayse", "My birthday is in April."), ("yusuf", "My birthday is in November.")]
    for i, (ad, m) in enumerate(cocuk):
        x = 210 + i * 395
        s.ekle(parca(ad + "_on_duz", x, 960, yukseklik=420))
        o, w, h = balon(x - 180, 60 + (i % 2) * 190, m, 38, 360, kuyruk=(x, 960 - 420 * 0.86), min_w=360)
        s.ekle(o, etiket(x, 945, ad.capitalize().replace("Ayse", "Ayşe"), 32, P["acik_sari"]))
    return kaydet(s, K + "P29")

# ---------------------------------------------------------------- P30 müdür odası kapısı
def P30():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, 720, "#EFE6D2", sw=0), rect(0, 720, W, 280, "#CDBB98", sw=0), line(0, 720, W, 720, sw=4))
    s.ekle(parca("kapi_on", 1220, 720, yukseklik=470))
    s.ekle(rect(1010, 80, 420, 150, "#FFFFFF", rx=12, sw=4), yazi(1220, 145, "PRINCIPAL'S OFFICE", 34, P["lacivert"], True), yazi(1220, 200, "Mr. Kaya", 40, kalin=True))
    s.ekle(kisi("ogrt_e_yan_duz", 1000, 960, 600, ayna=True))
    s.ekle(parca("ece_yan_duz", 260, 960, yukseklik=420), parca("kerem_yan_duz", 500, 960, yukseklik=420))
    ex, ey = bas_konum("ece", 260, 960, 420)
    o, w, h = balon(40, 260, "Who is he?", 42, 300, kuyruk=(270, ey - 10))
    s.ekle(o)
    kx, ky = bas_konum("kerem", 500, 960, 420)
    s.ekle(soru_balonu(470, 250, 190, 110, kuyruk=(505, ky - 10)))
    s.ekle(etiket(260, 945, "Ece", 32, P["acik_sari"]), etiket(500, 945, "Kerem", 32, P["acik_sari"]))
    return kaydet(s, K + "P30")

# ---------------------------------------------------------------- P31 23 Nisan panosu (başlık "?")
def P31():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#F5EEDC", sw=0), rect(0, 800, W, 200, "#D9C7A6", sw=0))
    s.ekle(rect(150, 30, 1300, 700, P["mantar"], rx=12, sw=6))
    s.ekle(rect(330, 60, 940, 100, "#FFF4C2", rx=12, sw=4), yazi(800, 135, "?", 70, kalin=True))
    s.ekle(rect(200, 200, 300, 220, "#FFFFFF", sw=3), turk_bayragi(250, 240, 200))
    s.ekle(rect(560, 190, 480, 280, "#FFFFFF", sw=3))
    for j in range(5):
        cx = 620 + j * 90
        s.ekle(circle(cx, 260, 26, [P["ten"], P["ten2"], P["ten"], P["ten2"], P["ten"]][j], sw=2.5),
               rect(cx - 28, 290, 56, 100, [P["kirmizi"], P["mavi"], P["yesil"], P["sari"], P["mor"]][j], rx=12, sw=2.5))
        if j < 4: s.ekle(line(cx + 28, 320, cx + 62, 320, sw=6))
    s.ekle(yazi(800, 450, "children of the world", 30, P["koyu_gri"], True))
    s.ekle(rect(1100, 200, 300, 220, "#FFFFFF", sw=3), poly([(1250, 230), (1320, 300), (1250, 370), (1180, 300)], P["turuncu"], sw=3), line(1250, 370, 1220, 410, sw=3))
    s.ekle(rect(500, 500, 600, 200, P["acik_sari"], rx=12, sw=4), yazi(800, 630, "23 APRIL", 80, P["kirmizi"], True))
    s.ekle(rect(200, 470, 260, 230, "#FFFFFF", sw=3), parca("balonlar", 330, 690, yukseklik=200))
    s.ekle(rect(1140, 470, 260, 230, "#FFFFFF", sw=3), parca("ucurtma", 1270, 690, yukseklik=200) if "ucurtma" in D else "")
    for i, ad in enumerate(["ece_arka", "kerem_arka", "yusuf_arka"]):
        s.ekle(parca(ad, 500 + i * 300, 1000, yukseklik=330))
    return kaydet(s, K + "P31")

# ---------------------------------------------------------------- P32 satranç kulübü yaş grafiği
def P32():
    s = Sahne(W, H)
    uri, (pw, ph) = bar_grafik("Chess Club: Our Ages", ["8 years old", "9 years old", "10 years old"], [6, 9, 3],
                               ["#BFDCEF", "#B9E0A5", "#F6C08E"], ust=10, w_in=8.4)
    gw = 1120; gh = gw * ph / pw
    s.ekle(rect(440, 20, gw + 40, H - 40, "#FFFFFF", rx=16, sw=4), gomulu_resim(uri, 460, 40 + (H - 80 - gh) / 2, gw, gh))
    s.ekle(parca("satranc", 220, 330, yukseklik=200), parca("kerem_on_gosteren", 220, 960, yukseklik=470, ayna=False))
    return kaydet(s, K + "P32")

# ---------------------------------------------------------------- P33 okul yılı şeridi
def P33():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#F4F7FB", sw=0))
    s.ekle(yazi(800, 80, "OUR SCHOOL YEAR", 56, P["lacivert"], True))
    aylar = ["SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER", "JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE"]
    ikon = {"SEPTEMBER": (lambda cx, cy: parca("okul_cantasi", cx, cy, yukseklik=150, capa="merkez"), "School starts"),
            "OCTOBER": (lambda cx, cy: turk_bayragi(cx - 75, cy - 50, 150), ""),
            "JANUARY": (lambda cx, cy: kar(cx - 30, cy - 20, 30) + kar(cx + 30, cy + 20, 30) + kar(cx + 35, cy - 35, 18), "Winter break"),
            "APRIL": (lambda cx, cy: turk_bayragi(cx - 75, cy - 50, 150), ""),
            "MAY": (lambda cx, cy: turk_bayragi(cx - 75, cy - 70, 120) + parca("futbol_topu", cx + 50, cy + 50, yukseklik=60, capa="merkez"), ""),
            "JUNE": (lambda cx, cy: gunes(cx, cy, 40), "School ends")}
    for i, a in enumerate(aylar):
        r_, c_ = divmod(i, 5)
        x = 40 + c_ * 308; y = 140 + r_ * 420
        renk = ["#FDE7CF", "#FDE7CF", "#FDE7CF", "#DCEBFA", "#DCEBFA", "#DCEBFA", "#E8F4DD", "#E8F4DD", "#E8F4DD", "#FBE38E"][i]
        s.ekle(rect(x, y, 290, 390, "#FFFFFF", rx=16, sw=4), rect(x, y, 290, 80, renk, rx=16, sw=4), rect(x + 3, y + 60, 284, 20, renk, sw=0))
        s.ekle(yazi(x + 145, y + 55, a, 34 if len(a) < 9 else 30, kalin=True))
        if a in ikon:
            fn, cap = ikon[a]
            s.ekle(fn(x + 145, y + 210))
            if cap: s.ekle(yazi(x + 145, y + 350, cap, 32, P["koyu_gri"], True))
        if i % 5 < 4: s.ekle(ok(x + 292, y + 200, x + 306, y + 200, P["gri"], k=4, uc=12))
    return kaydet(s, K + "P33")

# ---------------------------------------------------------------- P34 günün saatleri, dört kare
def P34():
    s = Sahne(W, 1060)
    pw, ph = 785, 520
    poz = [(10, 10), (805, 10), (10, 540), (805, 540)]
    icler = [
        ("ap_okul_bahce", [gunes(600, 80, 40), kisi("ogrt_k_yan_duz", 520, 505, 390, ayna=True), parca("ece_yan_yuruyen", 300, 505, yukseklik=300)]),
        (None, [rect(0, 0, pw, ph, "#F7EFE2", sw=0), rect(0, 420, pw, 100, "#E3D3B8", sw=0), kisi("esnaf_on_duz", 560, 360, 280),
                parca("kantin_tezgah", 560, 500, yukseklik=210), parca("ece_yan_yemek_yiyen", 230, 510, yukseklik=300)]),
        ("ap_salon", [rect(0, 0, pw, ph, "#F29E4C", sw=0, extra='opacity="0.25"'), kisi("anne_yan_duz", 520, 505, 390, ayna=True), parca("ece_yan_yuruyen", 280, 505, yukseklik=300), parca("okul_cantasi", 190, 505, yukseklik=80)]),
        (None, [rect(0, 0, pw, ph, "#2E3F63", sw=0), ay_hilal(640, 100, 50), yildiz(500, 70, 16), yildiz(720, 200, 12), yildiz(420, 160, 10),
                rect(0, 420, pw, 100, "#4A5878", sw=0), parca("yatak_yan", 420, 500, genislik=520), parca("ece_yan_uyuyan", 400, 380, genislik=360, capa="merkez")]),
    ]
    saatler = [(8, 0, "8:00 am"), (12, 30, "12:30"), (19, 0, "7:00 pm"), (22, 0, "10:00 pm")]
    for i, ((x, y), (ap, ic), (hh, mm, et)) in enumerate(zip(poz, icler, saatler)):
        panel(s, x, y, pw, ph, ic, ap=ap)
        s.ekle(saat(x + 95, y + 95, 70, hh, mm), etiket(x + 95, y + 205, et, 32), numara(x + pw - 50, y + 50, i + 1, 32, P["acik_sari"], 40))
    return kaydet(s, K + "P34")

# ================================================================ OYSS görselleri
def P35():
    s = Sahne(W, 1060)
    s.ekle(poly([(60, 240), (800, 40), (1540, 240)], "#D9574F", sw=5))
    s.ekle(rect(780, 0, 10, 120, P["gri"], sw=2), turk_bayragi(790, 10, 120))
    s.ekle(rect(80, 240, 1440, 800, "#F3E3C3", sw=5))
    pw, ph = 690, 360
    poz = [(110, 270), (800, 270), (110, 650), (800, 650)]
    icler = [
        ("ap_hastane", [kisi("doktor_on_duz", 460, 350, 300)]),
        (None, [rect(0, 0, pw, ph, "#F7EFE2", sw=0), rect(0, 280, pw, 80, "#E3D3B8", sw=0), kisi("esnaf_on_duz", 360, 260, 220), parca("kantin_tezgah", 360, 350, yukseklik=170)]),
        ("ap_sinif", [kisi("ogrt_k_yan_gosteren", 420, 350, 300, ayna=True)]),
        (None, [rect(0, 0, pw, ph, "#EFE6D2", sw=0), rect(0, 280, pw, 80, "#CDBB98", sw=0), parca("kapi_on", 150, 280, yukseklik=230), kisi("hizmetli_on_duz", 420, 350, 300), parca("supurge_cocuk", 560, 350, yukseklik=150) if "supurge_cocuk" in D else ""]),
    ]
    for i, ((x, y), (ap, ic)) in enumerate(zip(poz, icler)):
        panel(s, x, y, pw, ph, ic, ap=ap)
        s.ekle(numara(x + 45, y + 45, i + 1, 32, P["acik_sari"], 40))
    s.ekle(yazi(800, 200, "OUR SCHOOL", 54, "#FFFFFF", True))
    return kaydet(s, K + "P35")

def P36():
    import math as m
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#F8FAFC", sw=0))
    cx, cy, R, r0 = 800, 500, 480, 165
    mevsim = [("WINTER", "#DCEBFA", -90 - 45, ["DECEMBER", "JANUARY", "?"]), ("SPRING", "#E3F3D6", 0 - 45, ["MARCH", "APRIL", "MAY"]),
              ("SUMMER", "#FFF1B8", 90 - 45, ["?", "JULY", "AUGUST"]), ("AUTUMN", "#FBE0C8", 180 - 45, ["SEPTEMBER", "?", "NOVEMBER"])]
    # dilim: winter üstte (12 o'clock merkezli)
    for k_, (ad, renk, a0, aylar) in enumerate(mevsim):
        a1 = a0 + 90
        p0 = (cx + R * m.cos(m.radians(a0)), cy + R * m.sin(m.radians(a0))); p1 = (cx + R * m.cos(m.radians(a1)), cy + R * m.sin(m.radians(a1)))
        q0 = (cx + r0 * m.cos(m.radians(a0)), cy + r0 * m.sin(m.radians(a0))); q1 = (cx + r0 * m.cos(m.radians(a1)), cy + r0 * m.sin(m.radians(a1)))
        s.ekle(path(f"M{q0[0]:.1f},{q0[1]:.1f} L{p0[0]:.1f},{p0[1]:.1f} A{R},{R} 0 0,1 {p1[0]:.1f},{p1[1]:.1f} L{q1[0]:.1f},{q1[1]:.1f} A{r0},{r0} 0 0,0 {q0[0]:.1f},{q0[1]:.1f} Z", renk, sw=4))
        for j, ay in enumerate(aylar):
            a = m.radians(a0 + 15 + j * 30)
            x, y = cx + (R - 62) * m.cos(a), cy + (R - 62) * m.sin(a)
            if ay == "?":
                s.ekle(rect(x - 70, y - 38, 140, 76, "#FFF4C2", rx=12, sw=3), yazi(x, y + 20, "?", 56, kalin=True))
            else:
                s.ekle(etiket(x, y, ay, 26 if len(ay) > 7 else 30, "#FFFFFF", sw=2.5))
        am = m.radians(a0 + 45)
        x, y = cx + (r0 + 95) * m.cos(am), cy + (r0 + 95) * m.sin(am)
        s.ekle(yazi(x, y + 12, ad, 34, P["lacivert"], True))
    s.ekle(circle(cx, cy, r0, "#FFFFFF", sw=4))
    s.ekle(yazi(cx, cy - 10, "12", 64, P["kirmizi"], True), yazi(cx, cy + 45, "MONTHS", 34, kalin=True))
    s.ekle(parca("kerem_on_gosteren", 130, 990, yukseklik=440), parca("ece_on_duz", 1470, 990, yukseklik=420))
    return kaydet(s, K + "P36")

def P37():
    s = Sahne(W, 1000)
    s.ekle(rect(20, 20, 1560, 960, "#F3F9F1", rx=20, sw=4))
    s.ekle(yazi(800, 95, "MEET MY FRIENDS", 52, P["koyu_yesil"], True))
    def ad_h(ad, n): return lambda x, y, w, h: yuz(ad, x + 70, y + h / 2, h * 0.36) + yazi(x + 140, y + h / 2 + 15, n, 42, kalin=True, hiza="start")
    def yer(pc, n): return lambda x, y, w, h: parca(pc, x + 70, y + h / 2, genislik=100, capa="merkez") + yazi(x + 145, y + h / 2 + 14, n, 38, hiza="start")
    def soru(x, y, w, h): return rect(x + w / 2 - 50, y + 22, 100, h - 44, "#FFF4C2", rx=10, sw=2.5) + yazi(x + w / 2, y + h / 2 + 18, "?", 50, kalin=True)
    rows = [[ad_h("ece", "Ece"), "8", "14 March", yer("kitap_acik", "library")],
            [ad_h("kerem", "Kerem"), "9", "2 July", yer("futbol_topu", "gym")],
            [ad_h("ayse", "Ayşe"), "9", "23 April", yer("boya_paleti", "art room")],
            [lambda x, y, w, h: yazi(x + w / 2, y + h / 2 + 16, "You", 44, P["kirmizi"], True), soru, soru, soru]]
    o, th = tablo(60, 140, [380, 220, 380, 500], 175, ["Name", "Age", "Birthday", "Favourite place"], rows, bas_dolgu=P["koyu_yesil"], boy=42, bas_h=95)
    s.ekle(o)
    return kaydet(s, K + "P37")

def P38():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#FFF4E0", sw=0))
    s.ekle(rect(240, 40, 1120, 920, "#FFFFFF", rx=24, sw=5), rect(262, 62, 1076, 876, "none", rx=18, sw=3, extra=f'style="stroke:{P["yesil"]}" stroke-dasharray="14 10"'))
    s.ekle(kirmizi_bayrak_dizisi(270, 90, 1330, 90, 8))
    s.ekle(yazi(800, 250, "IT'S MY BIRTHDAY!", 66, P["koyu_yesil"], True))
    s.ekle(yazi(800, 330, "Dear friends, come to my party. I'm nine!", 40, italik=True))
    satir = [("Date:", "Friday, 23 April"), ("Time:", "2 pm"), ("Place:", "Ayşe's garden, Lale Street")]
    for i, (a, b) in enumerate(satir):
        y = 450 + i * 100
        s.ekle(rect(330, y - 58, 940, 82, "#E8F4DD", rx=14, sw=2.5))
        s.ekle(yazi(360, y, a, 44, P["koyu_yesil"], True, hiza="start"), yazi(560, y, b, 44, hiza="start"))
    s.ekle(yazi(1000, 830, "From: Ayşe", 46, kalin=True, italik=True), yuz("ayse", 1210, 815, 60))
    s.ekle(pasta(560, 900, 200, 9))
    s.ekle(parca("balonlar", 150, 700, yukseklik=420), parca("hediye_kutusu", 1460, 960, yukseklik=230))
    return kaydet(s, K + "P38")

def P39():
    s = Sahne(W, H)
    uri, (pw, ph) = bar_grafik("Pupils at our ceremonies", ["23 April", "19 May", "30 August", "29 October"], [45, 35, 10, 50],
                               ["#F7A8C4", "#B9E0A5", "#FBE38E", "#F28B82"], ust=50, adim=5, w_in=8.6)
    gw = 1160; gh = gw * ph / pw
    s.ekle(rect(20, 20, gw + 40, H - 40, "#FFFFFF", rx=16, sw=4), gomulu_resim(uri, 40, 40 + (H - 80 - gh) / 2, gw, gh))
    s.ekle(rect(1300, 200, 12, 760, P["gri"], sw=2), turk_bayragi(1312, 210, 200))
    s.ekle(kisi("ogrt_e_on_duz", 1430, 960, 560))
    return kaydet(s, K + "P39")

def P40():
    s = Sahne(W, 640)
    pw, ph = 515, 600
    for i in range(3):
        x = 20 + i * 525
        ic = [parca("kerem_yan_duz", 150, 585, yukseklik=330), parca("ece_yan_duz", 380, 585, yukseklik=320, ayna=True)]
        if i == 0: o, w, h = balon(20, 30, "Hello! I'm Kerem. What's your name?", 34, 380, kuyruk=(165, 585 - 330 * 0.82))
        elif i == 1: o = soru_balonu(250, 60, 200, 110, kuyruk=(370, 585 - 320 * 0.82))
        else: o, w, h = balon(20, 30, "Nice to meet you too, Ece!", 34, 360, kuyruk=(165, 585 - 330 * 0.82))
        ic.append(o)
        panel(s, x, 20, pw, ph, ic, ap="ap_sinif", ap_dx=-200 + i * 150)
        s.ekle(numara(x + pw - 40, 60, i + 1, 30, P["acik_sari"], 38))
    return kaydet(s, K + "P40")

def P41():
    s = Sahne(W, 1000)
    s.ekle(rect(20, 20, 1560, 900, "#F4F1EA", rx=8, sw=5))
    def numoda(x, y, w, h, n, dolgu, ikon):
        return rect(x, y, w, h, dolgu, sw=4) + ikon + numara(x + 50, y + 50, n, 32, P["acik_sari"], 40)
    s.ekle(oda(20, 20, 390, 330, "CLASS 3A", "#E8F4DD", ikon=parca("okul_cantasi", 215, 310, yukseklik=170)))
    s.ekle(numoda(410, 20, 390, 330, 1, "#DCEBFA", parca("kitap_yigini", 520, 300, yukseklik=170) + parca("kitap_acik", 690, 300, yukseklik=110)))
    s.ekle(oda(800, 20, 390, 330, "MUSIC ROOM", "#F1E3F7", ikon=parca("gitar", 995, 320, yukseklik=200)))
    s.ekle(oda(1190, 20, 390, 330, "CLASS 3B", "#E8F4DD", ikon=parca("okul_cantasi", 1385, 310, yukseklik=170)))
    s.ekle(oda(20, 590, 390, 330, "ART ROOM", "#FBE8EF", ikon=parca("boya_paleti", 215, 880, yukseklik=170)))
    s.ekle(numoda(410, 590, 390, 330, 2, "#FDE7CF", parca("sandvic", 540, 870, yukseklik=130) + parca("meyve_suyu", 700, 880, yukseklik=150)))
    s.ekle(oda(800, 590, 390, 330, "NURSE'S ROOM", "#FDECEC", ikon=circle(995, 820, 70, "#FFFFFF", sw=3) + rect(975, 770, 40, 100, P["kirmizi"], sw=0) + rect(945, 800, 100, 40, P["kirmizi"], sw=0)))
    s.ekle(numoda(1190, 590, 390, 330, 3, "#E3F1F7", parca("futbol_topu", 1385, 870, yukseklik=140)))
    s.ekle(yazi(800, 485, "CORRIDOR", 38, P["gri"], True))
    s.ekle(rect(700, 900, 200, 40, "#8A5A35", sw=3), yazi(800, 980, "ENTRANCE", 38, kalin=True))
    return kaydet(s, K + "P41")

def P42():
    s = Sahne(W, 1000)
    arka(s, "ap_okul_bahce", W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#FFFFFF", sw=0, extra='opacity="0.35"'))
    o, th = takvim(40, 30, 900, "May", 31, 5, {7: ("#FCE3EA", ikon_pasta, ""), 19: ("#FBD0D0", ikon_bayrak, ""), 26: ("#DCEBFA", ikon_otobus, "")}, baslik_renk=P["koyu_yesil"], yil=2027)
    s.ekle(o)
    s.ekle(lejant(1000, 40, [(ikon_pasta, "#FCE3EA", "Deniz's birthday"), (ikon_bayrak, "#FBD0D0", "national day"), (ikon_otobus, "#DCEBFA", "school trip")]))
    s.ekle(parca("yusuf_yan_kosan" if "yusuf_yan_kosan" in D else "yusuf_on_duz", 1260, 990, yukseklik=400))
    return kaydet(s, K + "P42")

def P43():
    s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#EAF2F8", sw=0))
    s.ekle(telefon(60, 20, 720, 960, "Yusuf", [(True, "Hi Yusuf! Welcome to our class. How old are you?"), (False, "?"),
                                            (True, "When is your birthday?"), (False, "?"), (True, "Cool! See you at school.")], 36, avatar="yusuf"))
    s.ekle(f'<g transform="rotate(3 1180 420)">' + kimlik(940, 90, 480, 640, "yusuf", [("Name:", "Yusuf"), ("Class:", "3A"), ("Age:", "8"), ("Birthday:", "5 November")], P["mor"], "SCHOOL CARD") + "</g>")
    s.ekle(yazi(1180, 860, "Yusuf's school card", 38, P["koyu_gri"], True))
    return kaydet(s, K + "P43")

def P44():
    s = Sahne(W, 1060)
    s.ekle(rect(0, 0, W, 1060, "#8A6B4E", sw=0), rect(30, 20, 1540, 1020, "#F6F0E4", rx=14, sw=4))
    s.ekle(yazi(800, 85, "OUR PHOTO ALBUM", 50, P["kahve"], True))
    pw, ph = 690, 380
    poz = [(70, 120), (840, 120), (70, 580), (840, 580)]
    fotolar = [
        ("January", [rect(0, 0, pw, ph, "#DCE6EF", sw=0), rect(0, 290, pw, 90, "#FFFFFF", sw=0)] + [kar(60 + (j * 113) % 640, 30 + (j * 61) % 220, 12) for j in range(12)]
         + [circle(540, 270, 55, "#FFFFFF", sw=3), circle(540, 190, 38, "#FFFFFF", sw=3), parca("kerem_on_montlu_bereli" if "kerem_on_montlu_bereli" in D else "ayse_on_montlu_bereli", 300, 370, yukseklik=280)]),
        ("April", [rect(0, 0, pw, ph, "#D7EEF7", sw=0), rect(0, 300, pw, 80, P["cimen"], sw=0), kirmizi_bayrak_dizisi(10, 30, 680, 30, 6),
                   parca("ece_on_el_sallayan", 250, 370, yukseklik=270), parca("ayse_on_el_sallayan" if "ayse_on_el_sallayan" in D else "ayse_on_duz", 440, 370, yukseklik=270), parca("balonlar", 610, 330, yukseklik=200)]),
        ("July", [rect(0, 0, pw, ph, "#BFE3F5", sw=0), rect(0, 230, pw, 70, P["deniz"], sw=0), rect(0, 300, pw, 80, P["kum"], sw=0), gunes(590, 70, 40),
                  parca("yusuf_on_mutlu" , 330, 370, yukseklik=270)]),
        ("October", [rect(0, 0, pw, ph, "#F6E2C6", sw=0), rect(0, 300, pw, 80, "#D9B98C", sw=0), agac(130, 310, 250, "sonbahar"), agac(580, 310, 230, "sonbahar"),
                     parca("ece_yan_yuruyen", 360, 370, yukseklik=270)]),
    ]
    for (x, y), (cap, ic) in zip(poz, fotolar):
        s.ekle(rect(x - 12, y - 12, pw + 24, ph + 80, "#FFFFFF", rx=6, sw=3))
        panel(s, x, y, pw, ph, ic)
        s.ekle(yazi(x + pw / 2, y + ph + 52, cap, 42, kalin=True, italik=True))
    return kaydet(s, K + "P44")

def P45():
    s = Sahne(W, 1060)
    pw, ph = 785, 520
    poz = [(10, 10), (805, 10), (10, 540), (805, 540)]
    icler = [
        ("ap_okul_bahce", [kisi("ogrt_e_yan_duz", 560, 505, 390, ayna=True), parca("ece_yan_duz", 330, 505, yukseklik=290)], "ece_on", (330, 290)),
        ("ap_okul_bahce", [rect(0, 0, pw, ph, "#F29E4C", sw=0, extra='opacity="0.2"'), parca("ayse_yan_yuruyen", 600, 505, yukseklik=290), parca("ece_yan_duz", 330, 505, yukseklik=290)], "", (330, 290)),
        ("ap_salon", [rect(0, 0, pw, ph, "#F29E4C", sw=0, extra='opacity="0.25"'), kisi("baba_yan_duz", 560, 505, 390, ayna=True), parca("ece_yan_duz", 330, 505, yukseklik=290)], "", (330, 290)),
        ("ap_yatak_oda", [rect(0, 0, pw, ph, "#1F2C4A", sw=0, extra='opacity="0.45"'), kisi("anne_yan_duz", 560, 505, 390, ayna=True), parca("ece_yan_duz", 330, 505, yukseklik=290)], "", (330, 290)),
    ]
    saatler = [(8, 0, "8:00 am"), (15, 30, "3:30 pm"), (19, 0, "7:00 pm"), (21, 30, "9:30 pm")]
    for i, ((x, y), (ap, ic, _, (ex, eh)), (hh, mm, et)) in enumerate(zip(poz, icler, saatler)):
        ic = ic + [soru_balonu(250, 30, 180, 100, kuyruk=(ex + 10, 505 - eh * 0.82), boy=56)]
        panel(s, x, y, pw, ph, ic, ap=ap)
        s.ekle(saat(x + pw - 90, y + 90, 65, hh, mm), etiket(x + pw - 90, y + 195, et, 30), numara(x + 40, y + 40, i + 1, 28, P["acik_sari"], 36))
    return kaydet(s, K + "P45")

def P46():
    s = Sahne(W, H)
    arka(s, "ap_sahne", W, H)
    s.ekle(rect(330, 40, 940, 110, "#FFFFFF", rx=14, sw=4), yazi(800, 118, "HAPPY REPUBLIC DAY!", 62, "#E30A17", True))
    s.ekle(kirmizi_bayrak_dizisi(160, 190, 1440, 190, 10))
    s.ekle(rect(80, 300, 260, 150, P["acik_sari"], rx=12, sw=4), yazi(210, 365, "29", 64, P["kirmizi"], True), yazi(210, 425, "OCTOBER", 38, kalin=True))
    for i, ad in enumerate(["ece_on_el_sallayan", "kerem_on_el_sallayan", "ayse_on_duz", "yusuf_on_mutlu"]):
        x = 480 + i * 220
        s.ekle(parca(ad, x, 880, yukseklik=380))
    s.ekle(line(830, 700, 830, 470, sw=5, color=P["kahve"]), turk_bayragi(832, 470, 100))
    s.ekle(line(1260, 700, 1260, 470, sw=5, color=P["kahve"]), turk_bayragi(1262, 470, 100))
    s.ekle(parca("davul_zurna", 1450, 900, yukseklik=220) if "davul_zurna" in D else "")
    return kaydet(s, K + "P46")

def P47():
    s = Sahne(W, H)
    arka(s, "ap_sinif", W, H)
    x, y, w, h = 340, 60, 860, 880
    o = rect(x, y, w, h, "#FFFFFF", rx=24, sw=5) + rect(x, y, w, 110, P["kirmizi"], rx=24, sw=5) + rect(x + 3, y + 80, w - 6, 30, P["kirmizi"], sw=0)
    o += yazi(x + w / 2, y + 75, "STUDENT CARD", 54, "#FFFFFF", True)
    o += yuz("ece", x + 170, y + 270, 120)
    o += yazi(x + 340, y + 230, "Ece Yıldız", 56, kalin=True, hiza="start") + yazi(x + 340, y + 300, "Class 3A", 44, P["koyu_gri"], hiza="start")
    al = [("Age:", "8"), ("Birthday:", "14 March"), ("Teacher:", "Ms. Arslan"), ("Favourite place:", "the library")]
    for i, (a, b) in enumerate(al):
        yy = y + 480 + i * 95
        o += yazi(x + 50, yy, a, 42, P["koyu_gri"], True, "start") + yazi(x + w - 50, yy, b, 46, kalin=True, hiza="end") + line(x + 45, yy + 26, x + w - 45, yy + 26, sw=2, color=P["gri"])
    s.ekle(o)
    s.ekle(parca("ece_on_gosteren", 1370, 980, yukseklik=440, ayna=True))
    return kaydet(s, K + "P47")

TUM = {}
def kayit():
    g = globals()
    for k_, v in list(g.items()):
        if k_.startswith("P") and k_[1:].isdigit() and callable(v): TUM[k_] = v
kayit()

if __name__ == "__main__":
    adlar = sys.argv[1:] or sorted(TUM)
    for a in adlar: TUM[a]()
