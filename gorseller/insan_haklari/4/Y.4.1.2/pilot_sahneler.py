"""Y.4.1.2 İnsanın doğuştan gelen temel ve vazgeçilmez hakları olduğunu bilir · yeni görseller (19.12.2026).
Karma yol: kütüphane parçaları (kadro, arka plan) + kod. Etiket, tablo, balon yazıları kodla görselin içine yazılır (DejaVu Sans).
Her görsel sette yalnız BİR soruda kullanılır (test + OYSS). Çıktı: 1600 px, 256 renk palet PNG.
En küçük yazı 1600 px tuvalde 44 px (2400 px'te ≈ 66 px).
Çalıştırma: python3 -I pilot_sahneler.py [P01 P02 ...]"""
import sys, os, math, html
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
from _ihvd import *  # noqa  (ilk + din4 nesneleri)
from ev_esya import yetiskin_yuz
from ilk_ek import sandalyede, saksi_bitki, foto_sahne, foto
from kart2 import _sar
from vektorkit.nesne import masa_ust, mantar_pano, raptiye
from _din4 import masa, tabak, besik, kase
from vektorkit.parcalar import kirp

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.1.2"
FONT = "DejaVu Sans"; YZ = "#2B2B2B"; MAVI_Y = "#1F4E8C"; MIN = 44


# ------------------------------------------------------------------ yazı yardımcıları
def T(x, y, t, b=46, renk=YZ, kalin=False, hiza="start", italik=False):
    assert b >= MIN, (t, b)
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{FONT}" font-size="{b}" fill="{renk}" text-anchor="{hiza}"'
            + (' font-weight="bold"' if kalin else "") + (' font-style="italic"' if italik else "") + f">{html.escape(str(t))}</text>")


def gen(t, b, kalin=False):
    return len(str(t)) * b * (0.64 if kalin else 0.58)


def etiket(cx, cy, t, b=46, dolgu="#FFFFFF", renk=YZ, kalin=True, pad=22, kenar=None, W=1600):
    w = gen(t, b, kalin) + 2 * pad; h = b * 1.6
    cx = min(max(cx, w / 2 + 8), W - w / 2 - 8)
    ek = f'style="stroke:{kenar}"' if kenar else ""
    return rect(cx - w / 2, cy - h / 2, w, h, dolgu, rx=h * 0.3, sw=3, extra=ek) + T(cx, cy + b * 0.36, t, b, renk, kalin, "middle")


def balonT(x, y, w, metin, tx, ty, b=46, ad=None):
    """Yazılı konuşma balonu; ad verilirse ilk satırda kalın konuşan adı."""
    sar = int((w - 50) / (b * 0.58))
    ls = _sar(metin, sar)
    n = len(ls) + (1 if ad else 0)
    h = 34 + n * b * 1.26
    o = balon(x, y, w, h, tx, ty)
    y0 = y + 17 + b * 0.98; i0 = 0
    if ad:
        o += T(x + w / 2, y0, ad, b, P["koyu_turuncu"], True, "middle"); i0 = 1
    for i, l in enumerate(ls):
        o += T(x + w / 2, y0 + (i + i0) * b * 1.26, l, b, hiza="middle")
    return o


def pano(x, y, w, baslik, satir, b=46, bas_renk=None, zemin="#FFFFFF", lh=1.38, bb=None, hiza="start", renkler=None, kalinlar=()):
    bas_renk = bas_renk or P["mavi"]; bb = bb or b + 4; hb = bb * 1.75
    h = hb + 30 + len(satir) * b * lh
    o = rect(x, y, w, h, zemin, rx=16, sw=3.5)
    o += rect(x, y, w, hb, bas_renk, rx=16, sw=3.5) + rect(x + 2, y + hb - 18, w - 4, 16, bas_renk, sw=0.01)
    o += T(x + w / 2, y + hb / 2 + bb * 0.36, baslik, bb, "#FFFFFF", True, "middle")
    for i, l in enumerate(satir):
        xx = x + w / 2 if hiza == "middle" else x + 30
        renk = (renkler or {}).get(i, YZ)
        o += T(xx, y + hb + 16 + b * 0.95 + i * b * lh, l, b, renk, i in kalinlar, hiza=hiza)
    return o, h


def tablo(x, y, genis, rows, b=46, rh=None, bas_renk="#FBE7A8", ilk="#FFF6DD", kalin_ilk=True, renk_hucre=None, bas=True, hiza=None):
    rh = rh or b * 2.0
    o = ""; yy = y
    for i0, r in enumerate(rows):
        i = i0 if bas else i0 + 1
        xx = x
        for j, (c, g) in enumerate(zip(r, genis)):
            dol = bas_renk if i == 0 else (ilk if j == 0 else "#FFFFFF")
            if renk_hucre and (i0, j) in renk_hucre: dol = renk_hucre[(i0, j)]
            o += rect(xx, yy, g, rh, dol, sw=3)
            if c == "TIK": o += tik(xx + g / 2, yy + rh / 2, rh * 0.5)
            elif c == "CARPI": o += carpi(xx + g / 2, yy + rh / 2, rh * 0.38)
            elif c == "?": o += T(xx + g / 2, yy + rh / 2 + b * 0.55, "?", b * 1.5, P["kirmizi"], True, "middle")
            elif c not in (None, ""):
                ls = str(c).split("\n")
                hz = (hiza or {}).get(j, "middle") if i > 0 else "middle"
                tx = xx + g / 2 if hz == "middle" else xx + 22
                for k, l in enumerate(ls):
                    o += T(tx, yy + rh / 2 + b * 0.36 + (k - (len(ls) - 1) / 2) * b * 1.15, l, b,
                           kalin=(i == 0 or (j == 0 and kalin_ilk)), hiza=hz)
            xx += g
        yy += rh
    return o, yy - y


def ok(x1, y1, x2, y2, renk=None, k=8):
    a = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return line(x1, y1, x2, y2, sw=k, color=renk or P["koyu_gri"]) + ok_ucu(x2, y2, a, renk or P["koyu_gri"], b=34)


def kagit(x, y, w, h, renk="#FFFFFF", aci=0):
    return f'<g transform="rotate({aci} {f(x + w / 2)} {f(y + h / 2)})">' + rect(x + 10, y + 12, w, h, "#00000022", rx=8, sw=0.01) + rect(x, y, w, h, renk, rx=8, sw=3) + "</g>"


def soluk(W, H, op=0.55):
    return rect(-5, -5, W + 10, H + 10, "#FFFFFF", sw=0.01, extra=f'opacity="{op}"')


def kaydet(s, n):
    import cairosvg
    from PIL import Image
    yol = os.path.join(OUT, f"{KOD}_{n}.png")
    cairosvg.svg2png(bytestring=s.svg().encode(), write_to=yol, output_width=1600)
    im = Image.open(yol).convert("RGB")
    im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(yol, optimize=True)
    print("✓", n)


def mpl():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 18, "axes.titlesize": 20, "axes.titleweight": "bold",
                         "axes.labelsize": 18, "xtick.labelsize": 18, "ytick.labelsize": 18, "legend.fontsize": 18,
                         "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#3A3A3A", "axes.linewidth": 1.6})
    return plt


def mpl_kaydet(fig, n):
    from PIL import Image
    yol = os.path.join(OUT, f"{KOD}_{n}.png")
    fig.savefig(yol, dpi=200, facecolor="white", bbox_inches="tight", pad_inches=0.25)
    im = Image.open(yol).convert("RGB")
    if im.width > 1600:
        im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(yol, optimize=True)
    print("✓", n)


def golge_kisi(cx, cy, r, sac="#5B3A29", gomlek="#8A6BB8", ten=None, uzun=False):
    """Kadroda olmayan çocuklar için sade portre: daire içinde baş-omuz."""
    ten = ten or P["ten"]
    o = circle(cx, cy, r, "#EAF4FB", sw=4)
    o += f'<clipPath id="gk{int(cx)}_{int(cy)}"><circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}"/></clipPath><g clip-path="url(#gk{int(cx)}_{int(cy)})">'
    o += ellipse(cx, cy + r * 0.95, r * 0.75, r * 0.55, gomlek, sw=3)
    if uzun:
        o += path(f"M{f(cx - r * 0.42)},{f(cy + r * 0.35)} Q{f(cx - r * 0.5)},{f(cy - r * 0.6)} {f(cx)},{f(cy - r * 0.62)} Q{f(cx + r * 0.5)},{f(cy - r * 0.6)} {f(cx + r * 0.42)},{f(cy + r * 0.35)} Z", sac, sw=3)
    o += ellipse(cx, cy - r * 0.08, r * 0.3, r * 0.36, ten, sw=3)
    o += path(f"M{f(cx - r * 0.32)},{f(cy - r * 0.2)} Q{f(cx)},{f(cy - r * 0.6)} {f(cx + r * 0.32)},{f(cy - r * 0.2)} Q{f(cx)},{f(cy - r * 0.42)} {f(cx - r * 0.32)},{f(cy - r * 0.2)} Z", sac, sw=2)
    o += circle(cx - r * 0.11, cy - r * 0.08, r * 0.035, YZ, sw=0.01) + circle(cx + r * 0.11, cy - r * 0.08, r * 0.035, YZ, sw=0.01)
    o += path(f"M{f(cx - r * 0.1)},{f(cy + r * 0.1)} Q{f(cx)},{f(cy + r * 0.17)} {f(cx + r * 0.1)},{f(cy + r * 0.1)}", "none", sw=2.5)
    return o + "</g>" + circle(cx, cy, r, "none", sw=4, extra=f'style="stroke:{P["koyu_gri"]}"')


def bebek_yuz(cx, cy, r):
    """Kundaklı bebek portresi (kodla)."""
    o = ellipse(cx, cy + r * 0.55, r * 0.95, r * 0.75, "#BFDCEF", sw=3)
    o += circle(cx, cy - r * 0.05, r * 0.55, P["ten"], sw=3)
    o += path(f"M{f(cx - r * 0.1)},{f(cy - r * 0.58)} q{f(r * 0.12)},{f(-r * 0.2)} {f(r * 0.22)},{f(-r * 0.02)}", "none", sw=3)
    o += path(f"M{f(cx - r * 0.3)},{f(cy - r * 0.08)} q{f(r * 0.08)},{f(r * 0.07)} {f(r * 0.16)},0", "none", sw=3)
    o += path(f"M{f(cx + r * 0.14)},{f(cy - r * 0.08)} q{f(r * 0.08)},{f(r * 0.07)} {f(r * 0.16)},0", "none", sw=3)
    o += circle(cx - r * 0.3, cy + r * 0.12, r * 0.08, "#F4A6A0", sw=0.01) + circle(cx + r * 0.3, cy + r * 0.12, r * 0.08, "#F4A6A0", sw=0.01)
    o += path(f"M{f(cx - r * 0.1)},{f(cy + r * 0.2)} Q{f(cx)},{f(cy + r * 0.28)} {f(cx + r * 0.1)},{f(cy + r * 0.2)}", "none", sw=3)
    return o


def not_kagidi(x, y, w, h, renk, satirlar, b=46, imza=None, aci=0):
    o = f'<g transform="rotate({aci} {f(x + w / 2)} {f(y + h / 2)})">' + rect(x + 8, y + 10, w, h, "#00000022", rx=6, sw=0.01) + rect(x, y, w, h, renk, rx=6, sw=3)
    o += raptiye(x + w / 2, y + 22)
    for i, l in enumerate(satirlar):
        o += T(x + 28, y + 40 + b * 1.1 + i * b * 1.3, l, b)
    if imza: o += T(x + w - 28, y + h - 30, imza, b, MAVI_Y, True, "end", True)
    return o + "</g>"


# ================================================================== TEST GÖRSELLERİ
def P01():  # kimlik kartı (yeni doğan Can)
    W, Hh = 1600, 1000
    s = Sahne(W, Hh); s.ekle(masa_ust(-10, -10, W + 20, Hh + 20))
    x, y, w, h = 120, 110, 1360, 790
    s.ekle(rect(x + 14, y + 16, w, h, "#00000033", rx=40, sw=0.01), rect(x, y, w, h, "#F7DDE0", rx=40, sw=4))
    s.ekle(path(f"M{x+40},{y} H{x+w-40} A40,40 0 0 1 {x+w},{y+40} V{y+130} H{x} V{y+40} A40,40 0 0 1 {x+40},{y} Z", P["kirmizi"], sw=4))
    s.ekle(T(x + w / 2, y + 88, "KİMLİK KARTI", 64, "#FFFFFF", True, "middle"))
    s.ekle(rect(x + 50, y + 180, 380, 480, "#DCEBF5", rx=10, sw=3), bebek_yuz(x + 240, y + 400, 150))
    alan = [("Soyadı", "YILMAZ"), ("Adı", "CAN"), ("Doğum Tarihi", "05.03.2026"), ("Doğum Yeri", "KONYA"), ("Cinsiyet", "Erkek")]
    for i, (a, v) in enumerate(alan):
        yy = y + 215 + i * 112
        s.ekle(T(x + 480, yy, a, 44, "#7A4A50"), T(x + 480, yy + 56, v, 52, YZ, True))
    s.ekle(rect(x + 1080, y + 190, 220, 160, "#E9C46A", rx=14, sw=3), line(x + 1110, y + 270, x + 1270, y + 270, sw=2), line(x + 1190, y + 200, x + 1190, y + 340, sw=2))
    kaydet(s, "P01")


def P02():  # yeni doğanın ilk haftası çizelgesi
    W, Hh = 1600, 1000
    s = Sahne(W, Hh); s.ekle(arka("ap_hastane", W, Hh), soluk(W, Hh, 0.35))
    s.ekle(kagit(30, 30, 1130, 940, "#FFFFFF"))
    s.ekle(T(595, 115, "CAN'IN İLK HAFTASI", 58, P["koyu_yesil"], True, "middle"))
    t, h = tablo(60, 160, [240, 830], [["Gün", "Yapılanlar"], ["1. gün", "Doktor muayene etti."], ["1. gün", "İlk aşısı yapıldı."],
                                       ["3. gün", "Adı konuldu: Can"], ["5. gün", "Kimlik kartı çıktı."], ["1-7. gün", "Anne sütüyle beslendi."]],
                 b=48, rh=128, hiza={1: "sol"})
    s.ekle(t)
    s.ekle(kisi("doktor_on_duz", 1380, 985))
    kaydet(s, "P02")


def P03():  # dedenin hayat şeridi
    W, Hh = 1600, 1000
    s = Sahne(W, Hh, zemin="#FFF9EC")
    s.ekle(yetiskin_yuz("dede", 130, 125, 100), T(900, 105, "YUSUF'UN DEDESİNİN HAYAT ŞERİDİ", 54, P["kahve"], True, "middle"))
    Y = 560
    s.ekle(ok(60, Y, 1560, Y, P["koyu_gri"], 10))
    ev = [(170, "1954", "Doğdu."), (480, "1961", "Okula başladı."), (800, "1975", "Çiftçi oldu."), (1120, "2019", "Emekli oldu."), (1420, "2026", "72 yaşında")]
    for i, (x, yil, olay) in enumerate(ev):
        ust = i % 2 == 0
        s.ekle(circle(x, Y, 24, P["kirmizi"], sw=4))
        if ust:
            s.ekle(line(x, Y - 26, x, Y - 120, sw=3, color=P["gri"]))
            s.ekle(rect(x - 170, Y - 270, 340, 150, "#FFFFFF", rx=16, sw=3), T(x, Y - 210, yil, 52, P["koyu_turuncu"], True, "middle"), T(x, Y - 150, olay, 44, hiza="middle"))
        else:
            s.ekle(line(x, Y + 26, x, Y + 120, sw=3, color=P["gri"]))
            s.ekle(rect(x - 190, Y + 120, 380, 150, "#FFFFFF", rx=16, sw=3), T(x, Y + 180, yil, 52, P["koyu_turuncu"], True, "middle"), T(x, Y + 240, olay, 44, hiza="middle"))
    s.ekle(besik(150, 900, 180), parca("okul_cantasi", 480, Y - 40, yukseklik=150), parca("traktor", 800, 960, yukseklik=170),
           kisi("dede_yan_duz", 1420, 975, boy=330))
    kaydet(s, "P03")


def P04():  # Kerem kuzenini ziyarette
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_salon", W, Hh))
    s.ekle(besik(800, Z, 330), kisi("kerem_yan_duz", 380, Z), kisi("nine_yan_duz", 1220, Z, ayna=True))
    s.ekle(balonT(20, 20, 820, "Kuzenim büyüyüp konuşmayı öğrenince onun da hakları olacak.", 380, Z - 410, 46, "Kerem"))
    s.ekle(balonT(960, 140, 620, "Bebeğimizin adını Elif koyduk.", 1220, Z - 570, 46, "Ninesi"))
    kaydet(s, "P04")


def P05():  # ikinci el pazarı ilan panosu
    W, Hh = 1600, 1060
    s = Sahne(W, Hh, zemin="#E8EEF3")
    s.ekle(mantar_pano(20, 20, 1560, 1020))
    s.ekle(rect(330, 50, 940, 100, P["lacivert"], rx=14, sw=3), T(800, 117, "İKİNCİ EL PAZARI İLANLARI", 52, "#FFFFFF", True, "middle"))
    kart = [(80, 190, "#FFF3B0", ["Bisikletimi satıyorum.", "Fiyatı: 300 TL"], "Yusuf", -1.5),
            (820, 190, "#CDEBD3", ["Masal kitaplarımı", "takas ederim."], "Ece", 1.2),
            (80, 610, "#FAD4D4", ["Oyun hakkımı", "50 TL'ye satıyorum."], "Kerem", 1),
            (820, 610, "#D6E6FA", ["Kaykayımı bir haftalığına", "ödünç veririm."], "Ayşe", -1)]
    for x, y, r, sat, ad, a in kart:
        s.ekle(not_kagidi(x, y, 700, 380, r, sat, 48, ad, a))
    kaydet(s, "P05")


def P06():  # anlaşma kâğıdı
    W, Hh = 1600, 1000
    s = Sahne(W, Hh); s.ekle(masa_ust(-10, -10, W + 20, Hh + 20))
    s.ekle(f'<g transform="rotate(-1.5 600 500)">' + rect(150, 50, 920, 900, "#00000022", rx=8, sw=0.01) + rect(140, 40, 920, 900, "#FFFEF6", rx=8, sw=3))
    for i in range(7): s.ekle(line(180, 260 + i * 80, 1020, 260 + i * 80, sw=2, color="#BFD3EA"))
    s.ekle(T(600, 140, "ANLAŞMA", 64, P["kirmizi"], True, "middle"))
    for i, l in enumerate(["Ben Ayşe, sağlık hakkımı", "arkadaşım Ece'ye veriyorum.", "Karşılığında Ece bana", "renkli kalemlerini verecek."]):
        s.ekle(T(190, 245 + i * 80, l, 50, MAVI_Y))
    s.ekle(T(190, 645, "Tarih: 12 Ekim 2026", 48, MAVI_Y))
    s.ekle(T(330, 800, "Ayşe", 56, MAVI_Y, True, "middle", True), T(860, 800, "Ece", 56, MAVI_Y, True, "middle", True))
    s.ekle(line(200, 830, 460, 830, sw=3), line(730, 830, 990, 830, sw=3), T(330, 890, "İmza", 44, hiza="middle"), T(860, 890, "İmza", 44, hiza="middle") + "</g>")
    s.ekle(parca("boya_kalemi", 1320, 900, yukseklik=520))
    kaydet(s, "P06")


def P07():  # dünya çocukları panosu
    W, Hh = 1600, 1060
    s = Sahne(W, Hh, zemin="#EAF4FB")
    s.ekle(rect(20, 20, 1560, 1020, "#FFFFFF", rx=20, sw=4), rect(20, 20, 1560, 120, P["koyu_yesil"], rx=20, sw=4), rect(22, 110, 1556, 30, P["koyu_yesil"], sw=0.01))
    s.ekle(T(800, 102, "DÜNYA ÇOCUKLARI PANOMUZ", 58, "#FFFFFF", True, "middle"))
    kim = [("Aiko", "Japonya", "Japonca", dict(sac="#1E1B1A", gomlek="#E36A6A", uzun=True)),
           ("Lucas", "Brezilya", "Portekizce", dict(sac="#3B2A1E", gomlek="#F2C14E", ten="#C98E64")),
           ("Amina", "Kenya", "Svahili dili", dict(sac="#151212", gomlek="#5AAE8A", ten="#8A5A3C", uzun=True)),
           ("Ece", "Türkiye", "Türkçe", None)]
    for i, (ad, ulke, dil, st) in enumerate(kim):
        x = 60 + (i % 2) * 760; y = 180 + (i // 2) * 420
        s.ekle(rect(x, y, 720, 380, "#FFF6DD", rx=18, sw=3))
        s.ekle(yuz_kirp("ece", x + 160, y + 190, 125) if st is None else golge_kisi(x + 160, y + 190, 125, **st))
        s.ekle(T(x + 320, y + 110, ad, 58, P["lacivert"], True), T(x + 320, y + 200, f"Ülkesi: {ulke}", 46), T(x + 320, y + 280, f"Dili: {dil}", 46))
    kaydet(s, "P07")


def P08():  # acil servis tabelası
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_hastane", W, Hh))
    p, h = pano(30, 30, 930, "ACİL SERVİS", ["Her hasta muayene edilir.", "Yaş, dil, din, cinsiyet ve", "zenginlik farkı gözetilmez.", "Durumu ağır olana önce", "bakılır."],
                b=48, bas_renk=P["kirmizi"], zemin="#FFFDF5")
    s.ekle(p)
    s.ekle(kisi("doktor_yan_gosteren", 1080, Z, ayna=False), kisi("kerem_yan_duz", 1330, Z, ayna=True), kisi("baba_yan_duz", 1500, Z, ayna=True))
    kaydet(s, "P08")


def P09():  # gazete: okula rampa
    W, Hh = 1600, 1060
    s = Sahne(W, Hh, zemin="#D9D2C3")
    s.ekle(rect(50, 30, 1500, 1000, "#FBF8F0", rx=6, sw=3))
    s.ekle(T(800, 130, "KENT HABER", 84, YZ, True, "middle"), line(90, 165, 1510, 165, sw=5), T(90, 220, "14 Kasım 2026", 44, "#555555"))
    s.ekle(T(90, 320, "Okulumuza rampa ve", 64, P["kirmizi"], True), T(90, 395, "asansör yapıldı", 64, P["kirmizi"], True), line(90, 430, 1510, 430, sw=3))
    # foto
    fw, fh = 700, 520
    ic = [rect(0, 0, fw, fh, "#EAF4FB", sw=0.01), parca("okul", 330, 330, yukseklik=300),
          poly([(120, fh - 40), (520, fh - 40), (520, fh - 140)], "#C9CDD2", sw=3), line(120, fh - 70, 520, fh - 170, sw=4, color=P["koyu_gri"]),
          rect(-5, fh - 40, fw + 10, 60, "#BFAF94", sw=0.01), sandalyede("ayse", 300, fh - 70, boy=300)]
    s.ekle(rect(78, 458, fw + 24, fh + 24, "#FFFFFF", sw=3), kirp("rmp", 90, 470, fw, fh, f'<g transform="translate(90,470)">' + "".join(ic) + "</g>"))
    for i, l in enumerate(["Tekerlekli sandalye", "kullanan 3 öğrenci", "artık okulun bütün", "sınıflarına kolayca", "ulaşabiliyor. Okul", "müdürü, çalışmanın", "her öğrenci için", "yapıldığını söyledi."]):
        s.ekle(T(850, 510 + i * 64, l, 48))
    kaydet(s, "P09")


def P10():  # grafik: köy okulunda kız-erkek öğrenci sayıları
    plt = mpl()
    import numpy as np
    fig, ax = plt.subplots(figsize=(8, 5.2))
    yil = ["2022", "2023", "2024", "2025"]; kiz = [4, 6, 10, 12]; erk = [12, 12, 13, 12]
    x = np.arange(4); w = 0.36
    b1 = ax.bar(x - w / 2, kiz, w, color="#E98FA0", edgecolor="#3A3A3A", linewidth=1.5, label="Kız öğrenci")
    b2 = ax.bar(x + w / 2, erk, w, color="#4A7FC1", edgecolor="#3A3A3A", linewidth=1.5, label="Erkek öğrenci")
    for bars in (b1, b2):
        for r in bars: ax.text(r.get_x() + r.get_width() / 2, r.get_height() + 0.25, str(int(r.get_height())), ha="center", fontsize=18, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(yil); ax.set_ylim(0, 19); ax.set_yticks(range(0, 17, 4))
    ax.set_ylabel("Öğrenci sayısı"); ax.set_xlabel("Yıl")
    ax.set_title("Köy okuluna kayıt olan öğrenciler", pad=12)
    ax.legend(loc="upper left", frameon=False, ncol=2, bbox_to_anchor=(0, 1.0))
    ax.grid(axis="y", color="#D5D9DE"); ax.set_axisbelow(True)
    mpl_kaydet(fig, "P10")


def P11():  # aşı günü duyurusu
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_sokak", W, Hh), soluk(W, Hh, 0.3))
    s.ekle(rect(40, 30, 1060, 900, "#FFFFFF", rx=14, sw=4), rect(40, 30, 1060, 140, P["mavi"], rx=14, sw=4), rect(42, 140, 1056, 30, P["mavi"], sw=0.01))
    s.ekle(T(570, 125, "ÜCRETSİZ AŞI GÜNÜ", 64, "#FFFFFF", True, "middle"))
    s.ekle(T(80, 245, "Mahallemizin bütün çocukları davetlidir.", 44, P["lacivert"], True))
    sat = [("1.", "Gün: 14 Kasım Cumartesi"), ("2.", "Saat: 10.00 - 16.00"), ("3.", "Yer: Muhtarlık bahçesi"), ("4.", "Yalnızca Türkçe konuşan"), ("", "aileler gelebilir.")]
    for i, (n, t) in enumerate(sat):
        yy = 350 + i * 100
        if n: s.ekle(numara_daire(110, yy - 16, n[0]))
        s.ekle(T(170, yy, t, 50))
    s.ekle(T(1070, 890, "Muhtar Hasan Er", 44, MAVI_Y, True, "end", True))
    s.ekle(kisi("anne_yan_duz", 1300, Z, ayna=True), kisi("ece_yan_duz", 1480, Z, ayna=True))
    kaydet(s, "P11")


def numara_daire(x, y, n, r=34, renk=None):
    return circle(x, y, r, renk or P["koyu_turuncu"], sw=3) + T(x, y + 16, n, 44, "#FFFFFF", True, "middle")


def P12():  # Ayşe'nin bir günü çizelgesi
    W, Hh = 1600, 1000
    s = Sahne(W, Hh); s.ekle(arka("ap_yatak_oda", W, Hh), soluk(W, Hh, 0.4))
    s.ekle(kagit(30, 30, 1150, 940, "#FFFDF0"))
    for i in range(10): s.ekle(circle(110 + i * 105, 45, 14, "#FFFFFF", sw=3))
    s.ekle(T(605, 140, "AYŞE'NİN BİR GÜNÜ", 58, P["koyu_yesil"], True, "middle"))
    t, h = tablo(70, 190, [230, 840], [["Saat", "Ne yaptım?"], ["07.30", "Kahvaltı yaptım."], ["08.30", "Okula gittim, ders dinledim."],
                                        ["15.30", "Parkta arkadaşlarımla oynadım."], ["19.00", "Ailemle akşam yemeği yedim."], ["21.30", "Uyudum."]],
                 b=46, rh=126, hiza={1: "sol"})
    s.ekle(t)
    s.ekle(kisi("ayse_on_gosteren", 1390, 985))
    kaydet(s, "P12")


def P13():  # okul öğle yemeği menüsü
    W, Hh = 1600, 1000
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh), soluk(W, Hh, 0.45))
    s.ekle(rect(30, 30, 1180, 940, "#FFFFFF", rx=14, sw=4), rect(30, 30, 1180, 120, P["koyu_turuncu"], rx=14, sw=4), rect(32, 120, 1176, 30, P["koyu_turuncu"], sw=0.01))
    s.ekle(T(620, 112, "ÖĞLE YEMEĞİ MENÜSÜ", 60, "#FFFFFF", True, "middle"))
    s.ekle(T(620, 215, "Bütün öğrencilere ücretsizdir.", 50, P["kirmizi"], True, "middle"))
    t, h = tablo(60, 260, [330, 790], [["Gün", "Yemek"], ["Pazartesi", "Mercimek çorbası, pilav"], ["Salı", "Kuru fasulye, ayran"],
                                       ["Çarşamba", "Tavuk, makarna"], ["Perşembe", "Sebze yemeği, yoğurt"], ["Cuma", "Köfte, salata"]], b=46, rh=114, hiza={1: "sol"})
    s.ekle(t)
    s.ekle(kisi("kerem_on_duz", 1410, 985))
    kaydet(s, "P13")


def P14():  # çadır kent bilgi panosu
    W, Hh, Z = 1600, 1000, 940
    s = Sahne(W, Hh, zemin="#EAF4FB")
    s.ekle(rect(-5, 640, W + 10, 400, P["cimen"], sw=0.01), bulut0(1250, 120, 1.4), bulut0(900, 90, 1.0))
    for i, (x, y, hh) in enumerate([(1080, 700, 170), (1320, 700, 170), (1530, 700, 170), (1180, 850, 210), (1440, 850, 210), (960, 860, 210)]):
        s.ekle(parca("kamp_cadiri", x, y, yukseklik=hh))
    p, h = pano(30, 30, 860, "ÇADIR KENT BİLGİ PANOSU", ["Yaşam çadırı: 120", "Sağlık çadırı: 2", "(Doktor her saat burada)", "Okul çadırı: 3", "Yemek: Günde 3 öğün"],
                b=48, bas_renk=P["lacivert"], zemin="#FFFDF5", bb=48)
    s.ekle(rect(200, 30 + h, 20, Z - 30 - h, P["koyu_gri"], sw=2), rect(700, 30 + h, 20, Z - 30 - h, P["koyu_gri"], sw=2), p)
    s.ekle(kisi("isci_yan_gosteren", 860, 990, boy=470, ayna=True), kisi("yusuf_yan_duz", 380, 990, boy=330))
    kaydet(s, "P14")


def mesaj(x, y, w, ad, metin, b=44, sag=False, renk="#FFFFFF"):
    ls = _sar(metin, int((w - 50) / (b * 0.58)))
    h = 40 + (len(ls) + 1) * b * 1.22
    o = rect(x, y, w, h, renk, rx=24, sw=2.5)
    o += T(x + 26, y + 20 + b * 0.95, ad, b, P["koyu_turuncu"] if not sag else P["koyu_yesil"], True)
    for i, l in enumerate(ls):
        o += T(x + 26, y + 20 + b * 0.95 + (i + 1) * b * 1.22, l, b)
    return o, h


def P15():  # sınıf mesaj grubu
    W, Hh = 1600, 1260
    s = Sahne(W, Hh, zemin="#E3ECF3")
    px, py, pw, ph = 40, 20, 1120, 1220
    s.ekle(rect(px, py, pw, ph, "#2B2F36", rx=60, sw=4), rect(px + 30, py + 30, pw - 60, ph - 60, "#ECE5DD", rx=34, sw=2))
    s.ekle(rect(px + 30, py + 30, pw - 60, 110, "#3E7C6B", rx=34, sw=0.01), rect(px + 30, py + 110, pw - 60, 30, "#3E7C6B", sw=0.01))
    s.ekle(T(px + pw / 2, py + 105, "4-B Sınıf Grubu", 54, "#FFFFFF", True, "middle"))
    yy = py + 170
    for ad, m, sag in [("Kerem", "Yarın müzeye gidiyoruz, unutmayın!", False), ("Ayşe", "Defterlerimizi de getirelim.", False),
                       ("Yusuf", "Ece'nin günlüğünü buldum. Sayfalarının fotoğrafını buraya koyacağım.", False),
                       ("Ece", "Lütfen koyma, o benim özel defterim!", True)]:
        w = 860
        x = px + pw - 60 - w if sag else px + 60
        o, h = mesaj(x, yy, w, ad, m, 46, sag, "#DCF8C6" if sag else "#FFFFFF")
        s.ekle(o); yy += h + 30
    s.ekle(kisi("ece_yan_duz", 1390, 1240, boy=430, ayna=True))
    kaydet(s, "P15")


def P16():  # bisiklet kontrol listesi
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_park", W, Hh))
    s.ekle(kagit(30, 30, 860, 640, "#FFFFFF"))
    s.ekle(T(460, 115, "YOLA ÇIKMADAN ÖNCE", 54, P["kirmizi"], True, "middle"))
    t, h = tablo(70, 160, [560, 240], [["Lastikler şişirildi.", "TIK"], ["Zil çalışıyor.", "TIK"], ["Işıklar yanıyor.", "TIK"], ["Kask takıldı.", "CARPI"]],
                 b=48, rh=118, bas=False, kalin_ilk=False, ilk="#FFFFFF", hiza={0: "sol"})
    s.ekle(t)
    s.ekle(parca("bisiklet", 1130, Z, yukseklik=330), kisi("yusuf_yan_duz", 1380, Z, ayna=True), parca("kask", 740, Z + 5, yukseklik=110),
           kisi("baba_yan_gosteren", 1530, Z, ayna=True))
    kaydet(s, "P16")


def koy_simge(cx, cy, harf_, renk):
    o = circle(cx, cy, 120, "#F3E7C9", sw=3, extra='stroke-dasharray="10 8"')
    o += parca("koy_evi", cx - 45, cy + 40, yukseklik=90) + parca("koy_evi", cx + 50, cy + 60, yukseklik=80)
    o += circle(cx, cy - 75, 40, renk, sw=3) + T(cx, cy - 58, harf_, 48, "#FFFFFF", True, "middle")
    return o


def P17():  # köyler ve okul krokisi
    W, Hh = 1600, 1050
    s = Sahne(W, Hh, zemin="#E4F0D6")
    s.ekle(T(800, 75, "KÖYLER VE OKUL KROKİSİ", 56, P["koyu_yesil"], True, "middle"))
    # nehir
    s.ekle('<path d="M1060,110 C1000,300 1160,450 1080,620 C1010,780 1120,900 1060,1050" fill="none" stroke="#7FB4D4" stroke-width="70"/>')
    # yollar
    okul = (300, 820); A = (240, 420); B = (700, 330); C = (1380, 520)
    s.ekle(line(okul[0], okul[1], A[0], A[1] + 120, sw=16, color="#C9B79C"), line(A[0], A[1], B[0], B[1], sw=16, color="#C9B79C"),
           line(C[0], C[1] + 120, 1180, 760, sw=16, color="#C9B79C"))
    s.ekle(kesik_yol([(okul[0] + 30, okul[1] - 40), (A[0] + 40, A[1] + 120), (A[0] + 90, A[1] - 20), (B[0] - 110, B[1] + 20)], P["kirmizi"], 8))
    s.ekle(koy_simge(*A, "A", P["mavi"]), koy_simge(*B, "B", P["mor"]), koy_simge(*C, "C", P["koyu_turuncu"]))
    s.ekle(parca("okul", okul[0], okul[1] + 90, yukseklik=170), parca("okul_servisi", 560, 700, yukseklik=110))
    s.ekle(etiket(okul[0], okul[1] + 140, "Okul", 46))
    s.ekle(etiket(120, 640, "6 km", 46, kenar=P["kirmizi"]), etiket(470, 300, "9 km", 46, kenar=P["kirmizi"]), etiket(1400, 760, "14 km", 46))
    # lejant
    x, y = 640, 830
    s.ekle(rect(x, y, 380, 190, "#FFFFFF", rx=14, sw=3), T(x + 190, y + 52, "Lejant", 46, YZ, True, "middle"))
    s.ekle(line(x + 25, y + 100, x + 120, y + 100, sw=8, color=P["kirmizi"], extra='stroke-dasharray="16 10"'), T(x + 135, y + 115, "Servis yolu", 44))
    s.ekle(line(x + 25, y + 158, x + 120, y + 158, sw=14, color="#C9B79C"), T(x + 135, y + 173, "Köy yolu", 44))
    kaydet(s, "P17")


def P18():  # gönüllü öğretmenin tablosu
    W, Hh = 1600, 900
    s = Sahne(W, Hh, zemin="#F4F1EA")
    s.ekle(kagit(20, 20, 1560, 860, "#FFFFFF"))
    s.ekle(T(800, 100, "KÖYDEKİ ÇOCUKLARIN DURUMU", 54, P["lacivert"], True, "middle"))
    V, X = "TIK", "CARPI"
    t, h = tablo(50, 140, [300, 310, 310, 310, 270], [["Çocuk", "Okula\ngidiyor", "Aşıları\ntam", "Oyuna\nzamanı var", "Nüfusa\nkayıtlı"],
                                                   ["Elif", V, V, V, V], ["Ali", X, V, V, V], ["Zeynep", V, V, V, V], ["Emre", V, V, V, V]],
                 b=46, rh=138)
    s.ekle(t)
    kaydet(s, "P18")


def siringa(cx, cy, L=150):
    o = rect(cx - L * 0.35, cy - L * 0.12, L * 0.6, L * 0.24, "#E9F5FB", rx=6, sw=3)
    o += rect(cx - L * 0.35, cy - L * 0.12, L * 0.35, L * 0.24, "#9AD0EC", rx=6, sw=0.01) + rect(cx - L * 0.35, cy - L * 0.12, L * 0.6, L * 0.24, "none", rx=6, sw=3)
    o += line(cx - L * 0.35, cy, cx - L * 0.55, cy, sw=8) + rect(cx - L * 0.6, cy - L * 0.14, 12, L * 0.28, P["koyu_gri"], sw=2)
    o += line(cx + L * 0.25, cy, cx + L * 0.5, cy, sw=4)
    return o


def P19():  # şekil grafiği: aşılanan bebekler
    W, Hh = 1600, 960
    s = Sahne(W, Hh, zemin="#FFFFFF")
    s.ekle(T(800, 80, "AŞILANAN BEBEK SAYISI", 58, P["koyu_yesil"], True, "middle"))
    ay = [("Ocak", 3), ("Şubat", 4), ("Mart", 2), ("Nisan", 5)]
    for i, (a, n) in enumerate(ay):
        y = 140 + i * 150
        s.ekle(rect(40, y, 300, 130, "#FFF6DD", sw=3), rect(340, y, 1220, 130, "#FFFFFF", sw=3), T(190, y + 82, a, 50, YZ, True, "middle"))
        for k in range(n): s.ekle(siringa(470 + k * 220, y + 65, 170))
    s.ekle(rect(440, 775, 720, 140, "#EAF4FB", rx=16, sw=3), siringa(580, 845, 170), T(700, 862, "= 5 bebek", 52, YZ, True))
    kaydet(s, "P19")


def P20():  # anket sütun grafiği
    plt = mpl()
    fig, ax = plt.subplots(figsize=(8, 5.2))
    ad = ["Eğitim", "Sağlık", "Oyun", "Beslenme", "Barınma"]; v = [9, 7, 6, 4, 2]
    b = ax.bar(ad, v, color=["#4A7FC1", "#5E9A4E", "#F2C14E", "#E07A3F", "#8A6BB8"], edgecolor="#3A3A3A", linewidth=1.5, width=0.6)
    ax.set_ylim(0, 10); ax.set_yticks(range(0, 11, 1)); ax.set_ylabel("Öğrenci sayısı")
    ax.set_title("4-A sınıfında en önemli bulunan haklar", pad=12)
    ax.grid(axis="y", color="#D5D9DE"); ax.set_axisbelow(True)
    mpl_kaydet(fig, "P20")


def P21():  # tahtadaki cevaplar
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh))
    s.ekle(rect(20, 30, 1250, 760, "#8A5A35", rx=10, sw=4), rect(45, 55, 1200, 710, "#2F5D46", rx=4, sw=3))
    s.ekle(T(645, 140, "Temel haklar ne zaman ortadan kalkar?", 50, "#FFF6C8", True, "middle"))
    s.ekle(line(90, 175, 1200, 175, sw=3, color="#FFFFFF"))
    for i, (ad, c) in enumerate([("Ece", "Başka bir ülkeye taşınınca."), ("Kerem", "Yaşlanıp emekli olunca."),
                                ("Ayşe", "Hiçbir zaman ortadan kalkmaz."), ("Yusuf", "Sınavdan düşük not alınca.")]):
        yy = 280 + i * 125
        s.ekle(T(90, yy, ad + ":", 50, "#FFD98A", True), T(330, yy, c, 50, "#FFFFFF"))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1420, Z, ayna=True))
    kaydet(s, "P21")


def P22():  # okul bahçesinde dört görüş
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_okul_bahce", W, Hh), soluk(W, Hh, 0.35))
    xs = {"ece": 200, "kerem": 600, "ayse": 1000, "yusuf": 1400}
    for k, x in xs.items(): s.ekle(kisi(f"{k}_on_duz", x, Z, boy=380))
    hy = Z - 380 - 8
    s.ekle(balonT(15, 15, 775, "Engelli bir çocuğun da eğitim hakkı vardır.", xs["ece"], hy, 46, "Ece"))
    s.ekle(balonT(810, 15, 775, "Yeni doğan bebeklerin de hakları vardır.", xs["ayse"], hy, 46, "Ayşe"))
    s.ekle(balonT(215, 260, 760, "Zengin ailelerin çocuklarının hakları daha fazladır.", xs["kerem"], hy, 46, "Kerem"))
    s.ekle(balonT(990, 260, 595, "Kimse temel haklarımızı elimizden alamaz.", xs["yusuf"], hy, 46, "Yusuf"))
    kaydet(s, "P22")


def P23():  # üç fotoğraf + haklar listesi
    W, Hh = 1600, 1050
    s = Sahne(W, Hh); s.ekle(masa_ust(-10, -10, W + 20, Hh + 20))
    fw, fh = 480, 520; iw, ih = fw * 0.9, fh * 0.8 - fw * 0.05
    ic1 = [parca("ap_sinif", iw / 2, ih + 30, yukseklik=ih + 60), kisi("ogrt_k_yan_gosteren", iw * 0.3, ih + 10, boy=380), kisi("kerem_yan_oturan", iw * 0.75, ih + 10, boy=300, ayna=True)]
    ic2 = [parca("ap_hastane", iw / 2, ih + 30, yukseklik=ih + 60), kisi("doktor_yan_gosteren", iw * 0.3, ih + 10, boy=380), kisi("kerem_on_duz", iw * 0.75, ih + 10, boy=280)]
    ic3 = [parca("ap_mutfak", iw / 2, ih + 30, yukseklik=ih + 60), masa(iw * 0.5, ih + 10, iw * 0.7, 130), kase(iw * 0.35, ih - 120, 90), kase(iw * 0.62, ih - 120, 90),
           kisi("anne_yan_duz", iw * 0.12, ih + 10, boy=380), kisi("kerem_yan_duz", iw * 0.92, ih + 10, boy=280, ayna=True)]
    for i, (x, ic, a) in enumerate([(50, ic1, -3), (560, ic2, 2), (1070, ic3, -2)]):
        s.ekle(foto_sahne(x, 40, fw, fh, ic, a), numara_daire(x + fw / 2, 40 + fh - 50, str(i + 1), 40, P["lacivert"]))
    s.ekle(rect(140, 650, 1320, 330, "#FFFFFF", rx=18, sw=3), T(800, 720, "Haklar", 52, P["kirmizi"], True, "middle"))
    for i, t in enumerate(["a) Sağlık hakkı", "b) Beslenme hakkı", "c) Eğitim hakkı"]):
        s.ekle(T(620, 795 + i * 66, t, 48))
    kaydet(s, "P23")


def P24():  # hak ağacı, bir meyve yanlış
    W, Hh = 1600, 1130
    s = Sahne(W, Hh, zemin="#F2F8EC")
    s.ekle(T(800, 75, "HAK AĞACIMIZ", 58, P["koyu_yesil"], True, "middle"))
    s.ekle('<g transform="translate(0,80)">')
    s.ekle(rect(-5, 900, W + 10, 200, "#D8C3A0", sw=0.01))
    s.ekle(poly([(740, 900), (860, 900), (840, 560), (760, 560)], P["kahve"], sw=3))
    for cx, cy, r in [(800, 380, 300), (560, 430, 210), (1040, 430, 210), (650, 260, 200), (950, 260, 200)]:
        s.ekle(circle(cx, cy, r, "#7DBA6A", sw=3))
    s.ekle(circle(800, 380, 285, "#7DBA6A", sw=0.01), circle(560, 430, 195, "#7DBA6A", sw=0.01), circle(1040, 430, 195, "#7DBA6A", sw=0.01))
    meyve = [(470, 300, "Yaşama"), (800, 190, "Eğitim"), (1130, 300, "Sağlık"), (560, 500, "Oyun"), (1040, 500, "Beslenme"), (800, 650, "Tablet sahibi olmak")]
    for x, y, t in meyve:
        w = gen(t, 46, True) + 50
        s.ekle(rect(x - w / 2, y - 40, w, 80, P["kirmizi"], rx=40, sw=3), T(x, y + 16, t, 46, "#FFFFFF", True, "middle"))
    s.ekle(rect(510, 940, 580, 90, "#FFFFFF", rx=16, sw=3), T(800, 1001, "Kök: İNSAN OLMAK", 48, P["kahve"], True, "middle"))
    s.ekle(kisi("ece_yan_gosteren" if "ece_yan_gosteren" in D else "ece_on_gosteren", 200, 1000, boy=380), kisi("ayse_yan_duz", 1400, 1000, boy=380, ayna=True))
    s.ekle("</g>")
    kaydet(s, "P24")


def P25():  # Kerem'in yılbaşı listesi
    W, Hh = 1600, 1000
    s = Sahne(W, Hh); s.ekle(arka("ap_yatak_oda", W, Hh), soluk(W, Hh, 0.35))
    s.ekle(kagit(40, 40, 1000, 900, "#FFFDF0", -1.5))
    s.ekle('<g transform="rotate(-1.5 540 490)">')
    for i in range(8): s.ekle(line(80, 270 + i * 90, 1000, 270 + i * 90, sw=2, color="#A9C6E8"))
    s.ekle(T(540, 150, "KEREM'İN YILBAŞI LİSTESİ", 54, P["kirmizi"], True, "middle"))
    for i, t in enumerate(["1. Uzaktan kumandalı araba", "2. Temiz içme suyu", "3. Yeni futbol forması", "4. Oyun konsolu"]):
        s.ekle(T(100, 345 + i * 150, t, 54, MAVI_Y))
    s.ekle("</g>")
    s.ekle(kisi("kerem_on_gosteren", 1330, 985))
    kaydet(s, "P25")


def P26():  # doğuştan / sonradan tablosu
    W, Hh = 1600, 860
    s = Sahne(W, Hh, zemin="#F4F1EA")
    s.ekle(kagit(20, 20, 1560, 820, "#FFFFFF"))
    s.ekle(T(800, 105, "HAKLAR VE BELGELER TABLOSU", 54, P["lacivert"], True, "middle"))
    t, h = tablo(60, 150, [700, 780], [["Doğuştan sahip\nolduklarımız", "Sonradan, belli koşullarla\nelde edilenler"],
                                        ["Yaşama hakkı", "Sürücü belgesi (18 yaş, sınav)"], ["Sağlık hakkı", "Oy kullanma (18 yaş)"], ["Eğitim hakkı", "?"]],
                 b=46, rh=150, kalin_ilk=False, ilk="#FFFFFF")
    s.ekle(t)
    kaydet(s, "P26")


def P27():  # okul geçidi
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_sokak", W, Hh))
    p, h = pano(30, 30, 640, "OKUL GEÇİDİ", ["Görevli saatleri:", "08.00 - 08.45", "15.00 - 15.30"], b=50, bas_renk=P["koyu_turuncu"], zemin="#FFFDF5", hiza="middle")
    s.ekle(rect(330, 30 + h, 20, Z - 30 - h, P["koyu_gri"], sw=2), p)
    s.ekle(parca("trafik_isigi", 1500, Z - 60, yukseklik=520))
    s.ekle(kisi("isci_yan_gosteren", 640, Z), kisi("ece_yan_yuruyen", 900, Z + 10), kisi("kerem_yan_yuruyen", 1110, Z + 10))
    kaydet(s, "P27")


def P28():  # gazete: atölye
    W, Hh = 1600, 1060
    s = Sahne(W, Hh, zemin="#D9D2C3")
    s.ekle(rect(50, 30, 1500, 1000, "#FBF8F0", rx=6, sw=3))
    s.ekle(T(800, 130, "GÜNDEM", 84, YZ, True, "middle"), line(90, 165, 1510, 165, sw=5), T(90, 220, "3 Ekim 2026", 44, "#555555"))
    s.ekle(T(90, 320, "Okul yerine atölyeye", 66, P["kirmizi"], True), line(90, 360, 1510, 360, sw=3))
    fw, fh = 640, 560
    ic = [parca("ap_okul_bahce", fw / 2, fh + 40, yukseklik=fh + 80), kisi("ogrt_e_yan_gosteren", 200, fh - 10, boy=440), kisi("yusuf_yan_yuruyen", 450, fh - 10, boy=320, ayna=True)]
    s.ekle(rect(78, 398, fw + 24, fh + 24, "#FFFFFF", sw=3), kirp("atl", 90, 410, fw, fh, f'<g transform="translate(90,410)">' + "".join(ic) + "</g>"))
    for i, l in enumerate(["10 yaşındaki bir çocuk", "her gün sabahtan", "akşama kadar bir", "atölyede çalıştırılıyordu.", "Ekipler çocuğu okula", "kaydettirdi, ailesine", "de destek verildi."]):
        s.ekle(T(780, 460 + i * 70, l, 50))
    kaydet(s, "P28")


def P29():  # park duyurusu ve dilekçe
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_park", W, Hh))
    p, h = pano(30, 30, 760, "BELEDİYE DUYURUSU", ["Çınar Sokak'taki çocuk", "parkı kaldırılacak, yerine", "otopark yapılacaktır."], b=48, bas_renk=P["koyu_gri"], zemin="#FFFFFF")
    s.ekle(rect(390, 30 + h, 20, Z - 30 - h, P["koyu_gri"], sw=2), p)
    s.ekle(kagit(860, 40, 700, 520, "#FFFDF0", 2))
    s.ekle('<g transform="rotate(2 1210 300)">', T(1210, 130, "DİLEKÇE", 56, P["koyu_yesil"], True, "middle"),
           T(900, 220, "Parkımız kalsın!", 50, MAVI_Y, True), T(900, 300, "Burada oynuyor,", 48, MAVI_Y), T(900, 370, "dinleniyoruz.", 48, MAVI_Y),
           T(1520, 500, "İmza: 48 çocuk", 48, MAVI_Y, True, "end", True), "</g>")
    s.ekle(kisi("ayse_yan_duz", 950, Z), kisi("yusuf_on_duz", 1180, Z), parca("ip_atlama", 1400, Z, yukseklik=150))
    kaydet(s, "P29")


def P30():  # kuyu açılınca hasta çocuk sayısı
    plt = mpl()
    fig, ax = plt.subplots(figsize=(8, 5.2))
    ay = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran"]; v = [18, 20, 16, 8, 5, 4]
    b = ax.bar(ay, v, color=["#E07A3F"] * 3 + ["#4A7FC1"] * 3, edgecolor="#3A3A3A", linewidth=1.5, width=0.6)
    for r, d in zip(b, v): ax.text(r.get_x() + r.get_width() / 2, d + 0.4, str(d), ha="center", fontsize=18, fontweight="bold")
    ax.axvline(2.5, color="#2B2B2B", linestyle="--", linewidth=2)
    ax.text(2.6, 21.5, "Kuyu açıldı", fontsize=18, fontweight="bold", color="#1F4E8C")
    ax.set_ylim(0, 24); ax.set_ylabel("Hasta çocuk sayısı")
    ax.set_title("Sağlık ocağına gelen hasta çocuklar", pad=12)
    ax.grid(axis="y", color="#D5D9DE"); ax.set_axisbelow(True)
    mpl_kaydet(fig, "P30")


def P31():  # ihtiyaç - hak tablosu
    W, Hh = 1600, 900
    s = Sahne(W, Hh, zemin="#EEF5EA")
    s.ekle(kagit(20, 20, 1560, 860, "#FFFFFF"))
    s.ekle(T(800, 100, "İHTİYAÇLARIMIZ VE HAKLARIMIZ", 54, P["koyu_yesil"], True, "middle"))
    t, h = tablo(60, 140, [860, 620], [["İhtiyaç", "Hak"], ["Hastalanınca tedavi olmak", "Sağlık hakkı"], ["Güvenli bir evde yaşamak", "Barınma hakkı"],
                                        ["Okuma yazma öğrenmek", "Eğitim hakkı"], ["?", "Oyun ve dinlenme hakkı"]],
                 b=46, rh=135, kalin_ilk=False, ilk="#FFFFFF", hiza={0: "sol"})
    s.ekle(t)
    kaydet(s, "P31")


def P32():  # dede parkta
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_park", W, Hh))
    s.ekle(kisi("dede_yan_oturan", 330, Z - 40), kisi("ece_yan_duz", 900, Z, ayna=True))
    s.ekle(balonT(40, 30, 880, "Artık yaşlandım ve çalışmıyorum. Hastaneye gitmeye hakkım kalmadı.", 360, Z - 460, 50, "Dede"))
    kaydet(s, "P32")


def P33():  # teneffüs kuralları panosu
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_okul_bahce", W, Hh))
    p, h = pano(30, 30, 1010, "4-B TENEFFÜS KURALLARI", ["1. Top oynarken bağırmayalım.", "2. Futbol sahası yalnız erkekler", "    içindir.",
                                                          "3. Zil çalınca sıraya girelim.", "4. Çöpleri çöp kutusuna atalım."], b=48, bas_renk=P["mavi"], zemin="#FFFFFF")
    s.ekle(p)
    s.ekle(kisi("ayse_yan_duz", 1200, Z, ayna=True), kisi("kerem_on_duz", 1420, Z), parca("futbol_topu", 1530, Z, yukseklik=110))
    kaydet(s, "P33")


def P34():  # apartmanda gece müzik
    W, Hh = 1600, 1000
    s = Sahne(W, Hh, zemin="#1E2A44")
    for x, y in [(120, 80), (420, 160), (760, 60), (1500, 120), (1300, 60), (950, 180)]: s.ekle(circle(x, y, 5, "#FFFFFF", sw=0.01))
    s.ekle(circle(1450, 250, 60, "#F7E7A1", sw=0.01))
    s.ekle(rect(-5, 940, W + 10, 80, "#3B4A3A", sw=0.01))
    bx, by, bw, bh = 120, 260, 640, 690
    s.ekle(rect(bx, by, bw, bh, "#C9A27E", sw=4), rect(bx - 20, by - 30, bw + 40, 40, "#8A5A35", sw=3))
    for r in range(3):
        for c in range(3):
            x = bx + 60 + c * 200; y = by + 60 + r * 210
            yan = (r, c) in [(0, 1), (1, 2)]
            s.ekle(rect(x, y, 120, 140, "#FFE08A" if yan else "#4A5568", sw=3))
    # müzik notaları (2. kat sağ pencere = (1,2))
    nx, ny = bx + 60 + 2 * 200 + 140, by + 60 + 210 + 20
    for i, (dx, dy) in enumerate([(20, 0), (90, -60), (160, -20), (230, -90)]):
        s.ekle(ellipse(nx + dx, ny + dy + 60, 18, 13, "#FFE08A", sw=2), line(nx + dx + 16, ny + dy + 58, nx + dx + 16, ny + dy, sw=5, color="#FFE08A"))
    p, h = pano(950, 300, 620, "APARTMAN KURALI", ["Saat 22.00'den sonra", "yüksek sesle müzik", "dinlemeyelim."], b=48, bas_renk=P["koyu_yesil"], zemin="#FFFFFF")
    s.ekle(p, saat(1260, 820, 100, 23, 30), etiket(1260, 960, "Saat: 23.30", 46))
    kaydet(s, "P34")


def P35():  # sınıf kuralları
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh))
    p, h = pano(30, 30, 960, "SINIF KURALLARIMIZ", ["1. Söz alarak konuşuruz.", "2. Herkesin düşüncesini dinleriz.", "3. Farklı düşünenle alay etmeyiz."],
                b=48, bas_renk=P["kirmizi"], zemin="#FFFDF5")
    s.ekle(p, kisi("ogrt_k_yan_gosteren", 1080, Z), kisi("ayse_on_gosteren", 1300, Z, boy=360), kisi("yusuf_on_duz", 1500, Z, boy=360))
    kaydet(s, "P35")


def P36():  # kavram haritası
    W, Hh = 1600, 1000
    s = Sahne(W, Hh, zemin="#FFFFFF")
    cx, cy = 800, 500
    dug = [(400, 170, "Doğuştan gelir."), (1200, 170, "Bütün insanlara aittir."), (400, 830, "Ömür boyu sürer."), (1200, 830, "?")]
    for x, y, t in dug: s.ekle(line(cx, cy, x, y, sw=5, color=P["gri"]))
    s.ekle(ellipse(cx, cy, 330, 130, P["lacivert"], sw=4), T(cx, cy - 12, "TEMEL HAKLARIN", 48, "#FFFFFF", True, "middle"), T(cx, cy + 50, "ÖZELLİKLERİ", 48, "#FFFFFF", True, "middle"))
    for x, y, t in dug:
        w = max(300, gen(t, 48) + 70)
        s.ekle(rect(x - w / 2, y - 65, w, 130, "#FFF6DD", rx=26, sw=3))
        s.ekle(T(x, y + 30, "?", 80, P["kirmizi"], True, "middle") if t == "?" else T(x, y + 17, t, 48, hiza="middle"))
    kaydet(s, "P36")


def P37():  # Ece'nin albümü
    W, Hh = 1600, 1220
    s = Sahne(W, Hh, zemin="#7A4E2D")
    s.ekle(rect(25, 25, 1550, 1170, "#FBF4E4", rx=14, sw=3), T(800, 105, "ECE'NİN ALBÜMÜ", 58, "#5A3A1E", True, "middle"))
    fw, fh = 520, 420; iw, ih = fw * 0.9, fh * 0.8 - fw * 0.05
    ic = [[parca("ap_yatak_oda", iw / 2, ih + 30, yukseklik=ih + 60), besik(iw * 0.5, ih - 10, 260), kisi("anne_yan_duz", iw * 0.15, ih + 20, boy=340)],
          [parca("ap_park", iw / 2, ih + 30, yukseklik=ih + 60), kisi("ece_on_duz", iw * 0.45, ih + 5, boy=200), parca("top_oyuncak", iw * 0.7, ih, yukseklik=60)],
          [parca("ap_okul_bahce", iw / 2, ih + 30, yukseklik=ih + 60), kisi("ece_on_duz", iw * 0.45, ih + 5, boy=270), parca("okul_cantasi", iw * 0.7, ih, yukseklik=110)],
          [parca("ap_sinif", iw / 2, ih + 30, yukseklik=ih + 60), kisi("ece_on_gosteren", iw * 0.5, ih + 5, boy=330)]]
    cap = ["1. Doğduğum gün", "2. 3 yaşında", "3. Okulun ilk günü", "4. 10 yaşında"]
    for i in range(4):
        x = 140 + (i % 2) * 740; y = 150 + (i // 2) * 520
        s.ekle(foto_sahne(x, y, fw, fh, ic[i], -2 if i % 2 else 2), T(x + fw / 2, y + fh + 52, cap[i], 46, "#5A3A1E", True, "middle"))
    kaydet(s, "P37")


def P38():  # afişteki balonlar
    W, Hh = 1600, 1060
    s = Sahne(W, Hh, zemin="#FFF4E0")
    s.ekle(rect(20, 20, 1560, 1020, "#FFFFFF", rx=20, sw=4), T(800, 110, "AYŞE'NİN AFİŞİ", 60, P["mor"], True, "middle"))
    ks = ["Yaşama", "Tablet", "Eğitim", "Sağlık", "Bisiklet", "Oyun", "Dondurma", "Beslenme"]
    rn = [P["kirmizi"], P["mavi"], P["yesil"], P["turuncu"], P["mor"], "#E98FA0", "#4FA3B5", P["sari"]]
    for i, (k, r) in enumerate(zip(ks, rn)):
        x = 230 + (i % 4) * 380; y = 330 + (i // 4) * 400
        s.ekle(line(x, y + 140, x + (i % 2) * 20 - 10, y + 235, sw=3, color=P["koyu_gri"]))
        s.ekle(ellipse(x, y, 170, 130, r, sw=3), poly([(x - 14, y + 140), (x + 14, y + 140), (x, y + 125)], r, sw=2))
        s.ekle(T(x, y + 16, k, 46, "#2B2B2B" if r == P["sari"] else "#FFFFFF", True, "middle"))
    kaydet(s, "P38")


def P39():  # su kesintisi duyurusu
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_koy", W, Hh))
    p, h = pano(30, 30, 900, "SU KESİNTİSİ DUYURUSU", ["Arıza nedeniyle 3 gün su", "verilemeyecektir. Belediyenin", "su tankeri her gün saat 10.00'da", "köy meydanında olacaktır.", "Su ücretsizdir."],
                b=48, bas_renk=P["mavi"], zemin="#FFFFFF", kalinlar=(4,))
    s.ekle(p)
    s.ekle(parca("kamyon", 1220, Z - 20, yukseklik=280), kisi("nine_yan_duz", 870, Z), kisi("kerem_yan_duz", 690, Z, boy=360))
    kaydet(s, "P39")



# ================================================================== OYSS GÖRSELLERİ
def P40():  # Ece'nin haftası (3 panel)
    W, Hh = 1600, 760
    s = Sahne(W, Hh, zemin="#FFFFFF")
    pw, ph = 500, 560
    pan = [("Pazartesi", [parca("ap_sinif", pw / 2, ph, yukseklik=ph), kisi("ogrt_k_yan_gosteren", 150, ph - 10, boy=400), kisi("ece_yan_oturan", 380, ph - 10, boy=300, ayna=True)]),
           ("Salı", [parca("ap_hastane", pw / 2, ph, yukseklik=ph), kisi("doktor_yan_gosteren", 160, ph - 10, boy=400), kisi("ece_on_duz", 380, ph - 10, boy=290)]),
           ("Çarşamba", [parca("ap_park", pw / 2, ph, yukseklik=ph), kisi("ece_on_duz", 200, ph - 10, boy=290), parca("ip_atlama", 380, ph - 20, yukseklik=150), parca("top_oyuncak", 120, ph - 15, yukseklik=70)])]
    for i, (gun, ic) in enumerate(pan):
        x = 25 + i * 525; y = 20
        s.ekle(rect(x, y, pw, 100, P["lacivert"], rx=14, sw=3), T(x + pw / 2, y + 68, gun, 50, "#FFFFFF", True, "middle"))
        s.ekle(kirp(f"pn{i}", x, y + 110, pw, ph, f'<g transform="translate({x},{y + 110})">' + "".join(ic) + "</g>"), rect(x, y + 110, pw, ph, "none", sw=4))
    kaydet(s, "P40")


def P41():  # Yusuf'un kimlik kartı
    W, Hh = 1600, 1000
    s = Sahne(W, Hh, zemin="#DCE6EE")
    x, y, w, h = 120, 110, 1360, 790
    s.ekle(rect(x + 14, y + 16, w, h, "#00000033", rx=40, sw=0.01), rect(x, y, w, h, "#DCEBF7", rx=40, sw=4))
    s.ekle(path(f"M{x+40},{y} H{x+w-40} A40,40 0 0 1 {x+w},{y+40} V{y+130} H{x} V{y+40} A40,40 0 0 1 {x+40},{y} Z", P["mavi"], sw=4))
    s.ekle(T(x + w / 2, y + 88, "KİMLİK KARTI", 64, "#FFFFFF", True, "middle"))
    s.ekle(foto("yusuf", x + 50, y + 180, 380, 480, "#F3E9D2"))
    alan = [("Soyadı", "DEMİR"), ("Adı", "YUSUF"), ("Doğum Tarihi", "14.06.2016"), ("Doğum Yeri", "ERZURUM"), ("Cinsiyet", "Erkek")]
    for i, (a, v) in enumerate(alan):
        yy = y + 215 + i * 112
        s.ekle(T(x + 480, yy, a, 44, "#3E5A7A"), T(x + 480, yy + 56, v, 52, YZ, True))
    s.ekle(rect(x + 1080, y + 190, 220, 160, "#E9C46A", rx=14, sw=3), line(x + 1110, y + 270, x + 1270, y + 270, sw=2), line(x + 1190, y + 200, x + 1190, y + 340, sw=2))
    kaydet(s, "P41")


def P42():  # Ayşe'nin altı kartı
    W, Hh = 1600, 1000
    s = Sahne(W, Hh, zemin="#F7F3EA")
    s.ekle(T(800, 85, "AYŞE'NİN KARTLARI", 58, P["mor"], True, "middle"))
    def sakiz(cx, cy):
        return rect(cx - 90, cy - 45, 180, 90, "#F6A6C1", rx=20, sw=3) + rect(cx - 60, cy - 45, 20, 90, "#FFFFFF", sw=0.01)
    kart = [("Temiz su", parca("su_matarasi", 0, 0, yukseklik=170)), ("Oyuncak bloklar", parca("lego", 0, 0, yukseklik=130)), ("Aşı", siringa(0, -70, 220)),
            ("Okul", parca("okul", 0, 0, yukseklik=170)), ("Sakız", sakiz(0, -70)), ("Ev", parca("mustakil_ev", 0, 0, yukseklik=170))]
    for i, (ad, ik) in enumerate(kart):
        x = 60 + (i % 3) * 510; y = 140 + (i // 3) * 420
        s.ekle(rect(x, y, 460, 380, "#FFFFFF", rx=22, sw=3), f'<g transform="translate({x + 230},{y + 240})">{ik}</g>',
               numara_daire(x + 50, y + 50, str(i + 1), 34, P["mor"]), T(x + 230, y + 330, ad, 50, YZ, True, "middle"))
    kaydet(s, "P42")


def P43():  # Kerem ve 2 aylık kardeşi
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_yatak_oda", W, Hh))
    s.ekle(besik(820, Z, 380), kisi("kerem_yan_duz", 400, Z), kisi("anne_yan_duz", 1250, Z, ayna=True))
    s.ekle(balonT(30, 30, 900, "Kardeşim 2 aylık. Konuşamadığı için hiçbir hakkı yok.", 400, Z - 410, 50, "Kerem"))
    kaydet(s, "P43")


def P44():  # gazete: köyde okul yok
    W, Hh = 1600, 1060
    s = Sahne(W, Hh, zemin="#D9D2C3")
    s.ekle(rect(50, 30, 1500, 1000, "#FBF8F0", rx=6, sw=3))
    s.ekle(T(800, 130, "YAYLA POSTASI", 80, YZ, True, "middle"), line(90, 165, 1510, 165, sw=5), T(90, 220, "8 Ocak 2027", 44, "#555555"))
    s.ekle(T(90, 320, "Taşlıca köyünde okul yok", 64, P["kirmizi"], True), line(90, 360, 1510, 360, sw=3))
    fw, fh = 640, 560
    ic = [parca("ap_dag", fw / 2, fh + 20, yukseklik=fh + 40), rect(-5, fh - 60, fw + 10, 80, "#FFFFFF", sw=0.01),
          kisi("kerem_yan_yuruyen", 200, fh - 20, boy=280), kisi("ayse_yan_yuruyen", 360, fh - 20, boy=290), kisi("yusuf_yan_yuruyen", 520, fh - 20, boy=290)]
    s.ekle(rect(78, 398, fw + 24, fh + 24, "#FFFFFF", sw=3), kirp("kyo", 90, 410, fw, fh, f'<g transform="translate(90,410)">' + "".join(ic) + "</g>"))
    for i, l in enumerate(["Köydeki 25 çocuk her", "sabah 2 saat yürüyerek", "kasabadaki okula", "gidiyor. Kışın yollar", "karla kapanınca", "çocuklar okula", "gidemiyor."]):
        s.ekle(T(780, 460 + i * 70, l, 50))
    kaydet(s, "P44")


def P45():  # sağlık günü grafiği
    plt = mpl()
    fig, ax = plt.subplots(figsize=(8, 5.2))
    ad = ["Bebek", "Çocuk", "Yetişkin", "Yaşlı"]; v = [12, 25, 30, 18]
    b = ax.bar(ad, v, color=["#BFDCEF", "#F2C14E", "#5E9A4E", "#8A6BB8"], edgecolor="#3A3A3A", linewidth=1.5, width=0.6)
    for r, d in zip(b, v): ax.text(r.get_x() + r.get_width() / 2, d + 0.6, str(d), ha="center", fontsize=18, fontweight="bold")
    ax.set_ylim(0, 35); ax.set_yticks(range(0, 36, 5)); ax.set_ylabel("Muayene olan kişi sayısı")
    ax.set_title("Mahalle Sağlık Günü", pad=12)
    ax.grid(axis="y", color="#D5D9DE"); ax.set_axisbelow(True)
    mpl_kaydet(fig, "P45")


def P46():  # sosyal hizmet tablosu
    W, Hh = 1600, 900
    s = Sahne(W, Hh, zemin="#F4F1EA")
    s.ekle(kagit(20, 20, 1560, 860, "#FFFFFF"))
    s.ekle(T(800, 100, "MAHALLE ZİYARETİ NOTLARI", 54, P["koyu_turuncu"], True, "middle"))
    V, X = "TIK", "CARPI"
    t, h = tablo(70, 140, [380, 360, 360, 360], [["Çocuk", "Okula\ngidiyor", "Aşıları\ntam", "Nüfusa\nkayıtlı"],
                                              ["Deniz (8 yaş)", V, V, V], ["Selin (9 yaş)", V, V, V], ["Mert (8 yaş)", X, V, X], ["Ela (10 yaş)", V, V, V]],
                 b=46, rh=138)
    s.ekle(t)
    kaydet(s, "P46")


def P47():  # ev güvenlik kontrol listesi
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_mutfak", W, Hh), soluk(W, Hh, 0.3))
    s.ekle(kagit(30, 30, 1080, 700, "#FFFFFF"))
    s.ekle(T(570, 115, "EVİMİZİN GÜVENLİK LİSTESİ", 52, P["kirmizi"], True, "middle"))
    t, h = tablo(60, 160, [820, 200], [["İlaçlar yüksek dolapta.", "TIK"], ["Prizlerde koruyucu kapak var.", "TIK"], ["Deterjanlar kilitli dolapta.", "CARPI"],
                                        ["Duman alarmı çalışıyor.", "TIK"]], b=46, rh=128, bas=False, kalin_ilk=False, ilk="#FFFFFF", hiza={0: "sol"})
    s.ekle(t)
    s.ekle(kisi("baba_yan_gosteren", 1250, Z), kisi("ece_yan_duz", 1460, Z, ayna=True))
    kaydet(s, "P47")


def P48():  # hak ağacı, bir meyve soru işaretli
    W, Hh = 1600, 1060
    s = Sahne(W, Hh, zemin="#FFF8EC")
    s.ekle(T(800, 75, "SINIFIMIZIN HAK AĞACI", 56, P["kahve"], True, "middle"))
    s.ekle(rect(-5, 930, W + 10, 200, "#CDB48E", sw=0.01))
    s.ekle(poly([(730, 930), (870, 930), (845, 600), (755, 600)], P["kahve"], sw=3))
    s.ekle(ellipse(800, 420, 560, 300, "#9CCB78", sw=3))
    for x, y, t in [(440, 340, "Yaşama"), (800, 262, "Eğitim"), (1160, 340, "Sağlık"), (600, 570, "Beslenme"), (1000, 570, "?")]:
        s.ekle(line(x, y - 120, x + 10, y - 150, sw=6, color=P["kahve"]), circle(x, y, 122, P["koyu_turuncu"], sw=3))
        s.ekle(T(x, y + 30, "?", 84, "#FFFFFF", True, "middle") if t == "?" else T(x, y + 16, t, 44, "#FFFFFF", True, "middle"))
    s.ekle(rect(510, 960, 580, 80, "#FFFFFF", rx=16, sw=3), T(800, 1017, "Kök: İNSAN OLMAK", 48, P["kahve"], True, "middle"))
    kaydet(s, "P48")


def P49():  # Kerem'in afiş taslağı
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh), soluk(W, Hh, 0.4))
    s.ekle(kagit(30, 30, 1080, 900, "#FFFDF0", -1))
    s.ekle('<g transform="rotate(-1 570 480)">', T(570, 140, "HAKLARIMI BİLİYORUM", 60, P["mavi"], True, "middle"))
    for i, t in enumerate(["1. Haklarım doğuştan gelir!", "2. Haklarım büyüyünce başlar!", "3. Haklar herkese eşittir!"]):
        s.ekle(rect(80, 230 + i * 220, 980, 160, ["#FFE3A3", "#CDEBD3", "#D6E6FA"][i], rx=24, sw=3), T(570, 330 + i * 220, t, 52, YZ, True, "middle"))
    s.ekle("</g>", kisi("kerem_on_gosteren", 1350, Z))
    kaydet(s, "P49")


TUM = [P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19, P20, P21, P22, P23, P24,
       P25, P26, P27, P28, P29, P30, P31, P32, P33, P34, P35, P36, P37, P38, P39, P40, P41, P42, P43, P44, P45, P46, P47, P48, P49]


if __name__ == "__main__":
    sec = set(sys.argv[1:])
    for fn in TUM:
        if not sec or fn.__name__ in sec:
            fn()
