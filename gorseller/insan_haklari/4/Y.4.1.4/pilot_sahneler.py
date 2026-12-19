"""Y.4.1.4 Çocuk ile yetişkin arasındaki farkları açıklar · PİLOT görseller (19.12.2026).
Karma yol: kütüphane parçaları (kadro, arka plan) + kod. Etiket, tablo, balon yazıları kodla görselin içine yazılır (DejaVu Sans).
Her görsel sette yalnız bir soruda kullanılır (P09 ve P22 birer bağlam çiftidir).
Çalıştırma: python3 -I pilot_sahneler.py [P01 P02 ...]"""
import sys, os, math, html
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
from _ihvd import *  # noqa  (ilk + din4 nesneleri)
from ev_esya import yetiskin_yuz, saksi, sulama_kabi as sulama_kabi2
from kart2 import _sar
from vektorkit.nesne import masa_ust, tablet
from _din4 import kus_evi, yatak, ilac_sisesi, masa, tabak, besik
from vektorkit.parcalar import kirp, cerceve

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.1.4"
FONT = "DejaVu Sans"; YZ = "#2B2B2B"; MAVI_Y = "#1F4E8C"
PXCM = 3.15  # kadro ölçeği: yetişkin 560 px ≈ 178 cm


# ------------------------------------------------------------------ yazı yardımcıları
def T(x, y, t, b=46, renk=YZ, kalin=False, hiza="start", italik=False):
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{FONT}" font-size="{b}" fill="{renk}" text-anchor="{hiza}"'
            + (' font-weight="bold"' if kalin else "") + (' font-style="italic"' if italik else "") + f">{html.escape(str(t))}</text>")


def gen(t, b, kalin=False):
    return len(str(t)) * b * (0.64 if kalin else 0.58)


def etiket(cx, cy, t, b=42, dolgu="#FFFFFF", renk=YZ, kalin=True, pad=22, kenar=None):
    w = gen(t, b, kalin) + 2 * pad; h = b * 1.6
    cx = min(max(cx, w / 2 + 8), 1600 - w / 2 - 8)
    ek = f'style="stroke:{kenar}"' if kenar else ""
    return rect(cx - w / 2, cy - h / 2, w, h, dolgu, rx=h * 0.3, sw=3, extra=ek) + T(cx, cy + b * 0.36, t, b, renk, kalin, "middle")


def balonT(x, y, w, metin, tx, ty, b=40, ad=None):
    """Yazılı konuşma balonu; ad verilirse ilk satırda kalın konuşan adı."""
    sar = int((w - 50) / (b * 0.58))
    ls = _sar(metin, sar)
    n = len(ls) + (1 if ad else 0)
    h = 34 + n * b * 1.28
    o = balon(x, y, w, h, tx, ty)
    y0 = y + 17 + b * 0.98; i0 = 0
    if ad:
        o += T(x + w / 2, y0, ad, b, P["koyu_turuncu"], True, "middle"); i0 = 1
    for i, l in enumerate(ls):
        o += T(x + w / 2, y0 + (i + i0) * b * 1.28, l, b, hiza="middle")
    return o


def pano(x, y, w, baslik, satir, b=42, bas_renk=None, zemin="#FFFFFF", lh=1.38, bb=None, hiza="start", renkler=None):
    bas_renk = bas_renk or P["mavi"]; bb = bb or b + 2; hb = bb * 1.75
    h = hb + 26 + len(satir) * b * lh
    o = rect(x, y, w, h, zemin, rx=16, sw=3.5)
    o += rect(x, y, w, hb, bas_renk, rx=16, sw=3.5) + rect(x + 2, y + hb - 18, w - 4, 16, bas_renk, sw=0.01)
    o += T(x + w / 2, y + hb / 2 + bb * 0.36, baslik, bb, "#FFFFFF", True, "middle")
    for i, l in enumerate(satir):
        xx = x + w / 2 if hiza == "middle" else x + 28
        renk = (renkler or {}).get(i, YZ)
        o += T(xx, y + hb + 14 + b * 0.95 + i * b * lh, l, b, renk, hiza=hiza)
    return o, h


def tablo(x, y, genis, rows, b=40, rh=None, bas_renk="#FBE7A8", ilk="#FFF6DD", kalin_ilk=True, renk_hucre=None, bas=True):
    rh = rh or b * 2.1
    o = ""; yy = y
    for i0, r in enumerate(rows):
        i = i0 if bas else i0 + 1
        xx = x
        for j, (c, g) in enumerate(zip(r, genis)):
            dol = bas_renk if i == 0 else (ilk if j == 0 else "#FFFFFF")
            if renk_hucre and (i, j) in renk_hucre: dol = renk_hucre[(i, j)]
            o += rect(xx, yy, g, rh, dol, sw=3)
            if c == "TIK": o += tik(xx + g / 2, yy + rh / 2, rh * 0.5)
            elif c == "CARPI": o += carpi(xx + g / 2, yy + rh / 2, rh * 0.38)
            elif c == "?": o += T(xx + g / 2, yy + rh / 2 + b * 0.55, "?", b * 1.5, P["kirmizi"], True, "middle")
            elif c not in (None, ""):
                ls = str(c).split("\n")
                for k, l in enumerate(ls):
                    o += T(xx + g / 2, yy + rh / 2 + b * 0.36 + (k - (len(ls) - 1) / 2) * b * 1.15, l, b,
                           kalin=(i == 0 or (j == 0 and kalin_ilk)), hiza="middle")
            xx += g
        yy += rh
    return o, yy - y


def ok(x1, y1, x2, y2, renk=None, k=8):
    a = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return line(x1, y1, x2, y2, sw=k, color=renk or P["koyu_gri"]) + ok_ucu(x2, y2, a, renk or P["koyu_gri"], b=34)


def kagit(x, y, w, h, renk="#FFFFFF", aci=0):
    return f'<g transform="rotate({aci} {f(x + w / 2)} {f(y + h / 2)})">' + rect(x + 10, y + 12, w, h, "#00000022", rx=8, sw=0.01) + rect(x, y, w, h, renk, rx=8, sw=3) + "</g>"


def zemin_kat(W, y, renk="#E9DFCF"):
    return rect(-5, y, W + 10, 2000, renk, sw=0.01)


def kaydet(s, n):
    import cairosvg
    from PIL import Image
    yol = os.path.join(OUT, f"{KOD}_{n}.png")
    cairosvg.svg2png(bytestring=s.svg().encode(), write_to=yol, output_width=2000)
    im = Image.open(yol).convert("RGB")
    im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(yol, optimize=True)
    print("✓", n)


def mpl():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 20, "axes.titlesize": 23, "axes.titleweight": "bold",
                         "axes.labelsize": 21, "xtick.labelsize": 20, "ytick.labelsize": 20, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.edgecolor": "#3A3A3A", "axes.linewidth": 1.6})
    return plt


def mpl_kaydet(fig, n):
    from PIL import Image
    yol = os.path.join(OUT, f"{KOD}_{n}.png")
    fig.savefig(yol, dpi=250, facecolor="white", bbox_inches="tight", pad_inches=0.25)
    im = Image.open(yol).convert("RGB")
    im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(yol, optimize=True)
    print("✓", n)


def golge_kisi(cx, cy, r, sac="#5B3A29", gomlek="#8A6BB8"):
    """Kadroda olmayan genç (abla) için sade portre: daire içinde baş-omuz."""
    o = circle(cx, cy, r, "#EAF4FB", sw=4)
    o += f'<clipPath id="gk{int(cx)}"><circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}"/></clipPath><g clip-path="url(#gk{int(cx)})">'
    o += ellipse(cx, cy + r * 0.95, r * 0.75, r * 0.55, gomlek, sw=3)
    o += path(f"M{f(cx - r * 0.42)},{f(cy + r * 0.35)} Q{f(cx - r * 0.5)},{f(cy - r * 0.6)} {f(cx)},{f(cy - r * 0.62)} Q{f(cx + r * 0.5)},{f(cy - r * 0.6)} {f(cx + r * 0.42)},{f(cy + r * 0.35)} Z", sac, sw=3)
    o += ellipse(cx, cy - r * 0.08, r * 0.3, r * 0.36, P["ten"], sw=3)
    o += path(f"M{f(cx - r * 0.32)},{f(cy - r * 0.2)} Q{f(cx)},{f(cy - r * 0.6)} {f(cx + r * 0.32)},{f(cy - r * 0.2)} Q{f(cx)},{f(cy - r * 0.42)} {f(cx - r * 0.32)},{f(cy - r * 0.2)} Z", sac, sw=2)
    o += circle(cx - r * 0.11, cy - r * 0.08, r * 0.035, YZ, sw=0.01) + circle(cx + r * 0.11, cy - r * 0.08, r * 0.035, YZ, sw=0.01)
    o += path(f"M{f(cx - r * 0.1)},{f(cy + r * 0.1)} Q{f(cx)},{f(cy + r * 0.17)} {f(cx + r * 0.1)},{f(cy + r * 0.1)}", "none", sw=2.5)
    return o + "</g>" + circle(cx, cy, r, "none", sw=4, extra=f'style="stroke:{P["koyu_gri"]}"')


# ------------------------------------------------------------------ P01 ölçüm kartı (aile hekimi)
def P01():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_hastane", W, Hh))
    s.ekle(boy_cetveli(560, Z, 600, 12))
    s.ekle(kisi("doktor_yan_gosteren", 190, Z), kisi("kerem_on_duz", 440, Z, boy=135 * PXCM), kisi("baba_on_duz", 700, Z))
    s.ekle(etiket(440, Z - 135 * PXCM - 50, "Kerem", 40), etiket(700, Z - 560 - 50, "Babası", 40))
    x, y, w = 880, 60, 690
    s.ekle(rect(x - 14, y - 14, w + 28, 700, "#FFFFFF", rx=18, sw=4), rect(x - 14, y - 14, w + 28, 100, P["koyu_yesil"], rx=18, sw=4),
           rect(x - 12, y + 66, w + 24, 18, P["koyu_yesil"], sw=0.01), T(x + w / 2, y + 52, "ÖLÇÜM KARTI", 50, "#FFFFFF", True, "middle"))
    t, h = tablo(x, y + 110, [230, 230, 230], [["", "Kerem", "Babası"], ["Yaş", "10", "41"], ["Boy", "135 cm", "178 cm"],
                                             ["Kilo", "31 kg", "82 kg"], ["Ayakkabı", "33", "43"]], b=42, rh=112)
    s.ekle(t)
    kaydet(s, "P01")


# ------------------------------------------------------------------ P02 uyku grafiği
def P02():
    plt = mpl()
    fig, ax = plt.subplots(figsize=(8.4, 5.4))
    ad = ["Ela\n(1 yaş)", "Ayşe\n(10 yaş)", "Annesi\n(38 yaş)", "Dedesi\n(70 yaş)"]
    v = [14, 10, 8, 7]
    b = ax.bar(ad, v, color=["#F7C948", "#5E9A4E", "#E07A3F", "#4A7FC1"], edgecolor="#3A3A3A", linewidth=1.6, width=0.6)
    for r, d in zip(b, v): ax.text(r.get_x() + r.get_width() / 2, d + 0.3, f"{d} saat", ha="center", fontsize=20, fontweight="bold")
    ax.set_ylim(0, 16); ax.set_yticks(range(0, 17, 2)); ax.set_ylabel("Günlük uyku süresi (saat)")
    ax.set_title("Ayşe'nin ailesinde günlük uyku süreleri", pad=14); ax.grid(axis="y", color="#D5D9DE"); ax.set_axisbelow(True)
    mpl_kaydet(fig, "P02")


# ------------------------------------------------------------------ P03 günlük program (mutfak panosu)
def P03():
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_mutfak", W, Hh))
    x, y = 30, 40
    s.ekle(rect(x - 16, y - 16, 1082, 760, P["mantar"], rx=14, sw=4), rect(x, y, 1050, 728, "#FFFFFF", rx=6, sw=3))
    s.ekle(T(x + 525, y + 62, "AYŞE VE ANNESİNİN BİR GÜNÜ", 44, P["lacivert"], True, "middle"))
    t, h = tablo(x + 15, y + 92, [180, 390, 450], [["Saat", "Ayşe", "Annesi"], ["08.00", "Okula gider", "İşe gider"],
                                                  ["15.00", "Ödevini yapar", "Hastanede çalışır"], ["17.00", "Parkta oynar", "Pazardan alışveriş"],
                                                  ["19.00", "Ailece yemek", "Ailece yemek"], ["21.30", "Uyur", "Faturaları öder"]], b=40, rh=104)
    s.ekle(t)
    s.ekle(kisi("ayse_yan_duz", 1230, Z), kisi("anne_yan_duz", 1460, Z, ayna=True))
    kaydet(s, "P03")


# ------------------------------------------------------------------ P04 lunapark boy sınırı
def dönme_dolap(cx, cy, r):
    o = [line(cx, cy, cx - r * 0.55, cy + r * 1.35, sw=16, color=P["koyu_gri"]), line(cx, cy, cx + r * 0.55, cy + r * 1.35, sw=16, color=P["koyu_gri"])]
    o.append(circle(cx, cy, r, "none", sw=12, extra=f'style="stroke:{P["kirmizi"]}"'))
    renk = [P["sari"], P["mavi"], P["yesil"], P["turuncu"], P["mor"], P["kirmizi"], P["acik_mavi"], P["cimen"]]
    for i in range(8):
        a = math.radians(i * 45); x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        o.append(line(cx, cy, x, y, sw=5, color=P["gri"]))
    for i in range(8):
        a = math.radians(i * 45); x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        o.append(rect(x - 34, y, 68, 54, renk[i], rx=12, sw=3))
    o.append(circle(cx, cy, 26, P["sari"], sw=3))
    return "".join(o)


def P04():
    W, Hh, Z = 1600, 1000, 930
    s = Sahne(W, Hh); s.ekle(arka("ap_park", W, Hh))
    s.ekle(dönme_dolap(1290, 330, 250))
    p, h = pano(40, 40, 640, "DÖNME DOLAP", ["En az boy: 140 cm", "140 cm'den kısa olanlar", "yanlarında bir yetişkinle", "binebilir."], b=42, bas_renk=P["kirmizi"])
    s.ekle(rect(150, 40 + h, 18, Z - 40 - h, P["koyu_gri"], sw=2), rect(550, 40 + h, 18, Z - 40 - h, P["koyu_gri"], sw=2), p)
    # boy ölçme çubuğu (cm ölçekli)
    X = 800; top = Z - 170 * PXCM
    s.ekle(rect(X - 22, top, 44, Z - top, "#FFF4D6", sw=3))
    for c in range(0, 171, 10):
        yy = Z - c * PXCM; s.ekle(line(X - 22, yy, X + (6 if c % 20 else 22), yy, sw=3))
    yy = Z - 140 * PXCM
    s.ekle(line(X - 50, yy, X + 50, yy, sw=7, color=P["kirmizi"]), etiket(X - 135, yy - 10, "140 cm", 38, "#FFFFFF", P["kirmizi"]))
    s.ekle(kisi("ece_on_duz", 590, Z, boy=128 * PXCM), kisi("kerem_on_duz", 960, Z, boy=142 * PXCM), kisi("baba_yan_duz", 1190, Z, ayna=True))
    s.ekle(etiket(590, Z + 38, "Ece: 128 cm", 34), etiket(990, Z + 38, "Kerem: 142 cm", 34), etiket(1230, Z - 600, "Kerem'in babası", 34))
    kaydet(s, "P04")


# ------------------------------------------------------------------ P05 ödeme listesi + harçlık defteri
def P05():
    W, Hh = 1600, 1000
    s = Sahne(W, Hh); s.ekle(masa_ust(0, 0, W, Hh))
    s.ekle(kagit(60, 70, 760, 760, "#FFFFFF", -2))
    s.ekle(f'<g transform="rotate(-2 440 450)">' + T(440, 150, "BU AYIN ÖDEMELERİ", 46, P["kirmizi"], True, "middle"))
    kal = [("Kira", "8.000 TL"), ("Elektrik", "650 TL"), ("Su", "300 TL"), ("Doğal gaz", "900 TL"), ("Market", "4.500 TL")]
    for i, (a, v) in enumerate(kal):
        yy = 250 + i * 88
        s.ekle(T(110, yy, a, 42), T(770, yy, v, 42, kalin=True, hiza="end"), line(110, yy + 22, 770, yy + 22, sw=2, color="#D5D9DE"))
    s.ekle(T(440, 730, "Ödeyen: Annem ve babam", 40, P["lacivert"], True, "middle", italik=True) + "</g>")
    # harçlık defteri
    x, y, w, h = 880, 90, 660, 560
    s.ekle(f'<g transform="rotate(3 {x + w / 2} {y + h / 2})">' + rect(x + 10, y + 12, w, h, "#00000022", rx=8, sw=0.01) + rect(x, y, w, h, "#FFFDF0", rx=8, sw=3))
    for i in range(6): s.ekle(line(x + 20, y + 170 + i * 80, x + w - 20, y + 170 + i * 80, sw=2, color="#A9C6E8"))
    for i in range(9): s.ekle(circle(x + 40 + i * 72, y + 4, 12, "#FFFFFF", sw=3))
    s.ekle(T(x + w / 2, y + 100, "HARÇLIK DEFTERİM", 44, P["koyu_yesil"], True, "middle"),
           T(x + 40, y + 160, "Bu hafta harçlığım: 50 TL", 40, MAVI_Y), T(x + 40, y + 240, "Kitap aldım: 30 TL", 40, MAVI_Y),
           T(x + 40, y + 320, "Kumbarama attım: 20 TL", 40, MAVI_Y), T(x + w - 40, y + 480, "Ece", 42, MAVI_Y, True, "end", True) + "</g>")
    s.ekle(parca("kumbara", 1180, 960, yukseklik=250), parca("hesap_makinesi", 330, 990, yukseklik=170), parca("kalem", 760, 940, yukseklik=220, aci=60))
    kaydet(s, "P05")


# ------------------------------------------------------------------ P06 sınıf tartışması
def P06():
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh))
    s.ekle(rect(-5, -5, W + 10, 380, "#FFFFFF", sw=0.01, extra='opacity="0.55"'))
    xs = {"ece": 210, "kerem": 610, "ayse": 1010, "yusuf": 1400}
    for k, x in xs.items(): s.ekle(kisi(f"{k}_on_duz", x, Z, boy=370))
    hy = Z - 370 - 8
    s.ekle(balonT(15, 15, 780, "Oy kullanmak, 18 yaşını doldurmuş kişilerin hakkıdır.", xs["ece"], hy, 38, "Ece"))
    s.ekle(balonT(805, 15, 780, "Çocukların bakıma ve korunmaya daha çok ihtiyacı vardır.", xs["ayse"], hy, 38, "Ayşe"))
    s.ekle(balonT(285, 225, 690, "Yetişkinler, çocuklardan daha değerlidir.", xs["kerem"], hy, 38, "Kerem"))
    s.ekle(balonT(1060, 225, 525, "Deneyim, yaşla birlikte artabilir.", xs["yusuf"], hy, 38, "Yusuf"))
    kaydet(s, "P06")


# ------------------------------------------------------------------ P07 ev görev çizelgesi
def P07():
    W, Hh = 1600, 1120
    s = Sahne(W, Hh, zemin="#DCE6EE")
    s.ekle(rect(1500, 300, 40, 300, "#B8C4CF", rx=18, sw=3))
    s.ekle(rect(30, 20, 1450, 1080, "#FFFFFF", rx=10, sw=3), T(755, 92, "EVİMİZİN GÖREV ÇİZELGESİ", 50, P["kirmizi"], True, "middle"))
    for xx in (120, 1390): s.ekle(circle(xx, 50, 18, P["kirmizi"], sw=3))
    x0, y0 = 60, 130; gw = [660, 250, 250, 250]
    # başlık satırı (portreli)
    s.ekle(rect(x0, y0, gw[0], 190, "#FBE7A8", sw=3), T(x0 + gw[0] / 2, y0 + 110, "Görev", 44, kalin=True, hiza="middle"))
    xx = x0 + gw[0]
    for ad, yaz in (("baba", "Baba"), ("anne", "Anne"), ("yusuf", "Yusuf")):
        s.ekle(rect(xx, y0, 250, 190, "#FBE7A8", sw=3))
        s.ekle(yuz_kirp(ad, xx + 125, y0 + 72, 55, GOMLEK[ad]) if ad == "yusuf" else yetiskin_yuz(ad, xx + 125, y0 + 72, 55))
        s.ekle(T(xx + 125, y0 + 170, yaz, 38, kalin=True, hiza="middle")); xx += 250
    V, X = "TIK", "CARPI"
    t, h = tablo(x0, y0 + 190, gw, [["Faturaları ödemek", V, V, X], ["Akşam yemeği pişirmek", V, V, X], ["Arabayla pazara gitmek", V, X, X],
                                                   ["Sofrayı kurmak", X, X, V], ["Odasını toplamak", X, X, V], ["Çiçekleri sulamak", X, X, V]], b=42, rh=125, bas=False)
    s.ekle(t)
    kaydet(s, "P07")


# ------------------------------------------------------------------ P08 mutfak kuralları
def P08():
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_mutfak", W, Hh))
    p, h = pano(30, 30, 720, "MUTFAK KURALLARIMIZ", ["1. Ocağı büyükler yakar.", "2. Bıçağı büyükler kullanır.", "3. Çocuklar sofrayı kurar.", "4. Çocuklar meyveleri yıkar."],
                b=42, bas_renk=P["koyu_turuncu"], zemin="#FFFBEF")
    s.ekle(p)
    s.ekle(ocak(1330, Z, 300), tencere(1300, Z - 280, 130), kisi("anne_yan_duz", 1110, Z))
    s.ekle(masa(560, Z, 520, 300), tabak(420, Z - 300, 110), tabak(560, Z - 300, 110), tabak(700, Z - 300, 110))
    s.ekle(kisi("kerem_yan_duz", 870, Z, ayna=True))
    kaydet(s, "P08")


# ------------------------------------------------------------------ P09 dedenin albümü (bağlam çifti)
def foto(x, y, w, h, ic, id_):
    return rect(x - 12, y - 12, w + 24, h + 24, "#FFFFFF", rx=4, sw=3) + kirp(id_, x, y, w, h, ic) + rect(x, y, w, h, "#C8A46A", sw=0.01, extra='opacity="0.18"')


def ehliyet(x, y, w):
    h = w * 0.62
    o = rect(x, y, w, h, "#F6D6DA", rx=18, sw=3) + rect(x, y, w, h * 0.2, P["kirmizi"], rx=18, sw=3) + rect(x + 2, y + h * 0.12, w - 4, h * 0.09, P["kirmizi"], sw=0.01)
    o += T(x + w / 2, y + h * 0.15, "SÜRÜCÜ BELGESİ", w * 0.085, "#FFFFFF", True, "middle")
    o += rect(x + w * 0.06, y + h * 0.3, w * 0.26, h * 0.6, "#FFFFFF", rx=6, sw=2)
    o += circle(x + w * 0.19, y + h * 0.5, w * 0.06, "#C9CDD2", sw=2) + ellipse(x + w * 0.19, y + h * 0.82, w * 0.1, w * 0.07, "#C9CDD2", sw=2)
    for i in range(4): o += rect(x + w * 0.38, y + h * (0.34 + i * 0.14), w * (0.5 if i % 2 == 0 else 0.36), h * 0.06, "#FFFFFF", rx=5, sw=1.5)
    return o


def P09():
    W, Hh = 1600, 1120
    s = Sahne(W, Hh, zemin="#7A4E2D")
    s.ekle(rect(30, 30, 1540, 1060, "#FBF4E4", rx=14, sw=3), line(800, 30, 800, 1090, sw=4, color="#D9C9A8"))
    fw, fh = 640, 330
    poz = [(95, 110), (865, 110), (95, 600), (865, 600)]
    ic = [
        [rect(0, 0, fw, fh, "#F3E6EE", sw=0.01), besik(fw / 2, fh - 20, 230)],
        [rect(0, 0, fw, fh, "#E4F1FA", sw=0.01), parca("okul", 240, fh - 10, yukseklik=230), parca("okul_cantasi", 520, fh - 20, yukseklik=170)],
        [rect(0, 0, fw, fh, "#EEF2E2", sw=0.01), ehliyet(150, 40, 340)],
        [parca("ap_sinif", fw / 2, fh + 40, yukseklik=fh + 60), kisi("ogrt_e_on_duz", fw * 0.62, fh + 120, boy=420)],
    ]
    yazi = [("1958", "Doğdum."), ("1965", "İlkokula başladım."), ("1976", "Sürücü belgemi aldım."), ("1980", "Öğretmen oldum.")]
    for i, ((x, y), c, (yil, ol)) in enumerate(zip(poz, ic, yazi)):
        g = f'<g transform="translate({x},{y})">' + "".join(c) + "</g>"
        s.ekle(foto(x, y, fw, fh, g, f"alb{i}"))
        s.ekle(T(x + fw / 2, y + fh + 75, f"{yil} · {ol}", 44, "#5A3A1E", True, "middle"))
    kaydet(s, "P09")


# ------------------------------------------------------------------ P10 dede ile Yusuf (atölye)
def testere(x, y, L):
    o = poly([(x, y), (x + L, y + L * 0.05), (x + L, y + L * 0.2), (x, y + L * 0.22)], "#C9CDD2", sw=3)
    o += "".join(line(x + i * L / 14, y + L * 0.22 - (0 if i == 0 else 0), x + i * L / 14 + L / 28, y + L * 0.26, sw=2) for i in range(14))
    return o + rect(x - L * 0.22, y - L * 0.02, L * 0.24, L * 0.26, P["kahve"], rx=12)


def P10():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh, zemin="#F3E9D8")
    s.ekle(zemin_kat(W, Z - 40, "#C9A77C"))
    s.ekle(rect(560, 330, 520, 300, "#D9B98C", rx=8, sw=3))
    for i in range(6):
        for j in range(3): s.ekle(circle(600 + i * 88, 370 + j * 100, 7, "#8A5A35", sw=0.01))
    s.ekle(testere(610, 420, 260), line(940, 380, 940, 560, sw=14, color=P["kahve"]), rect(905, 360, 70, 50, P["koyu_gri"], rx=8))
    s.ekle(masa(800, Z, 560, 300), kus_evi(720, Z - 300, 140), rect(820, Z - 340, 220, 40, "#E3C79B", sw=3), rect(840, Z - 375, 200, 35, "#D9B98C", sw=3))
    s.ekle(kisi("dede_yan_oturan", 330, Z), kisi("yusuf_yan_duz", 1270, Z, ayna=True))
    s.ekle(balonT(20, 20, 760, "Kırk yıl marangozluk yaptım. Testereyi güvenle kullanmayı yıllar içinde öğrendim.", 330, Z - 470, 38, "Dede"))
    s.ekle(balonT(820, 20, 760, "Kuş evi yapmak istiyorum ama tahtayı nasıl keseceğimi bilmiyorum.", 1270, Z - 410, 38, "Yusuf"))
    kaydet(s, "P10")


# ------------------------------------------------------------------ P11 Ece ve annesinin günü (grafik)
def P11():
    plt = mpl(); import numpy as np
    fig, ax = plt.subplots(figsize=(8.6, 5.4))
    kat = ["Okul / İş", "Oyun ve\ndinlenme", "Uyku", "Ev işleri"]
    e, a = [6, 3, 10, 1], [8, 1, 7, 3]
    x = np.arange(4); w = 0.36
    b1 = ax.bar(x - w / 2, e, w, label="Ece", color="#E98FA0", edgecolor="#3A3A3A", linewidth=1.5)
    b2 = ax.bar(x + w / 2, a, w, label="Annesi", color="#4A7FC1", edgecolor="#3A3A3A", linewidth=1.5)
    for bb in (b1, b2):
        for r in bb: ax.text(r.get_x() + r.get_width() / 2, r.get_height() + 0.2, str(int(r.get_height())), ha="center", fontsize=19, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(kat); ax.set_ylim(0, 12); ax.set_yticks(range(0, 13, 2))
    ax.set_ylabel("Süre (saat)"); ax.set_title("Hafta içi bir günde ayrılan süre", pad=14)
    ax.legend(frameon=False, fontsize=20, loc="upper left"); ax.grid(axis="y", color="#D5D9DE"); ax.set_axisbelow(True)
    mpl_kaydet(fig, "P11")


# ------------------------------------------------------------------ P12 aile ağacı
def P12():
    W, Hh = 1600, 1100
    s = Sahne(W, Hh, zemin="#EAF3E0")
    s.ekle(rect(20, 20, 1560, 1060, "#FAFFF3", rx=20, sw=3), T(800, 90, "YUSUF'UN AİLE AĞACI", 52, P["koyu_yesil"], True, "middle"))
    d = [("dede", 480, 240, "Dedesi", "1952"), ("nine", 1040, 240, "Ninesi", "1956"), ("baba", 480, 560, "Babası", "1982"),
         ("anne", 1040, 560, "Annesi", "1986"), ("derya", 600, 880, "Ablası Derya", "2011"), ("yusuf", 1000, 880, "Yusuf", "2016")]
    K = P["koyu_gri"]
    s.ekle(line(570, 240, 950, 240, sw=6, color=K), line(760, 240, 760, 400, sw=6, color=K), line(760, 400, 480, 400, sw=6, color=K), line(480, 400, 480, 470, sw=6, color=K))
    s.ekle(line(570, 560, 950, 560, sw=6, color=K), line(760, 560, 760, 730, sw=6, color=K), line(600, 730, 1000, 730, sw=6, color=K),
           line(600, 730, 600, 790, sw=6, color=K), line(1000, 730, 1000, 790, sw=6, color=K))
    for ad, x, y, yaz, yil in d:
        if ad == "yusuf": s.ekle(yuz_kirp("yusuf", x, y, 85, GOMLEK["yusuf"]))
        elif ad == "derya": s.ekle(golge_kisi(x, y, 85))
        else: s.ekle(yetiskin_yuz(ad, x, y, 85))
        dx = -1 if x < 800 else 1
        tx = x + dx * 115; hz = "end" if dx < 0 else "start"
        s.ekle(T(tx, y - 5, yaz, 42, kalin=True, hiza=hz), T(tx, y + 50, f"Doğum yılı: {yil}", 40, P["lacivert"], hiza=hz))
    kaydet(s, "P12")


# ------------------------------------------------------------------ P13 park planı
def agac(cx, cy, r):
    return circle(cx, cy, r, P["yesil"], sw=3) + circle(cx - r * 0.3, cy - r * 0.25, r * 0.45, P["cimen"], sw=0.01)


def P13():
    W, Hh = 1600, 1100
    s = Sahne(W, Hh, zemin="#BFE0A0")
    s.ekle(T(800, 70, "YEŞİL PARK PLANI", 52, P["koyu_yesil"], True, "middle"))
    s.ekle(rect(80, 120, 1440, 940, "none", rx=60, sw=0.01, extra=f'style="stroke:#E8D3A8;stroke-width:70;fill:none"'))
    s.ekle(rect(80, 120, 1440, 940, "none", rx=60, sw=0.01, extra='style="stroke:#3A3A3A;stroke-width:3;fill:none" stroke-dasharray="1 0"'))
    s.ekle(etiket(800, 120, "Yürüyüş yolu · Herkes", 38, "#FFF6DD"))
    zon = [(160, 200, 610, 380, "#FBE7A8", "Salıncak ve kaydırak", "3-12 yaş"), (830, 200, 610, 380, "#CFE3F7", "Spor aletleri", "18 yaş ve üstü"),
           (160, 640, 610, 340, "#F3DDB5", "Kum havuzu", "0-6 yaş"), (830, 640, 610, 340, "#E7D9F2", "Okuma köşesi", "Herkes")]
    for x, y, w, h, c, a, yas in zon:
        s.ekle(rect(x, y, w, h, c, rx=24, sw=3.5))
        s.ekle(T(x + w / 2, y + 66, a, 44, kalin=True, hiza="middle"), etiket(x + w / 2, y + 128, yas, 40, "#FFFFFF", P["kirmizi"]))
    # simgeler
    s.ekle(line(260, 520, 300, 400, sw=8), line(400, 520, 360, 400, sw=8), line(290, 400, 370, 400, sw=8), line(315, 400, 315, 470, sw=3), line(345, 400, 345, 470, sw=3), rect(305, 468, 50, 12, P["kirmizi"], sw=2))
    s.ekle(poly([(470, 540), (640, 410), (660, 430), (500, 550)], P["mavi"]), line(640, 410, 640, 540, sw=8), rect(620, 400, 50, 14, P["koyu_gri"], sw=2))
    s.ekle(line(940, 540, 940, 380, sw=10), line(1100, 540, 1100, 380, sw=10), line(940, 400, 1100, 400, sw=10), circle(1250, 500, 46, "#B0BAC4", sw=3), rect(1200, 495, 100, 12, P["koyu_gri"], sw=2), circle(1350, 500, 46, "#B0BAC4", sw=3))
    s.ekle(ellipse(465, 900, 220, 55, "#E9C98C", sw=3), rect(420, 845, 50, 50, P["kirmizi"], rx=6, sw=3), poly([(520, 880), (560, 880), (550, 840)], P["mavi"]))
    s.ekle(rect(1000, 830, 140, 40, P["kahve"], rx=6, sw=3), rect(1200, 830, 140, 40, P["kahve"], rx=6, sw=3), parca("kitap_yigini", 1135, 940, yukseklik=90))
    for cx, cy in ((60, 200), (1540, 300), (60, 640), (1545, 900), (800, 600), (800, 1000)): s.ekle(agac(cx, cy, 38))
    kaydet(s, "P13")


# ------------------------------------------------------------------ P14 müze giriş ücretleri
def P14():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_sehir", W, Hh), zemin_kat(W, 760, "#D8D2C4"))
    s.ekle(parca("kutuphane_bina", 260, 770, yukseklik=380), etiket(260, 340, "KENT MÜZESİ", 42, "#FFF6DD"))
    x, y, w = 900, 40, 660
    s.ekle(rect(x - 14, y - 14, w + 28, 690, "#FFFFFF", rx=16, sw=4))
    s.ekle(rect(x - 14, y - 14, w + 28, 96, P["lacivert"], rx=16, sw=4), rect(x - 12, y + 60, w + 24, 20, P["lacivert"], sw=0.01),
           T(x + w / 2, y + 50, "GİRİŞ ÜCRETLERİ", 48, "#FFFFFF", True, "middle"))
    t, h = tablo(x, y + 100, [360, 300], [["Kim?", "Ücret"], ["Yetişkin", "100 TL"], ["Öğrenci", "50 TL"], ["0-6 yaş", "Ücretsiz"]], b=42, rh=96)
    s.ekle(t, T(x + w / 2, y + 100 + h + 60, "12 yaşından küçükler", 38, P["kirmizi"], True, "middle"),
           T(x + w / 2, y + 100 + h + 108, "müzeye yetişkinle girer.", 38, P["kirmizi"], True, "middle"))
    s.ekle(rect(x + 120, y + 676, 20, Z - y - 676, P["koyu_gri"], sw=2), rect(x + w - 140, y + 676, 20, Z - y - 676, P["koyu_gri"], sw=2))
    s.ekle(kisi("baba_yan_duz", 500, Z), kisi("ayse_yan_duz", 650, Z), kisi("anne_yan_duz", 800, Z))
    kaydet(s, "P14")


# ------------------------------------------------------------------ P15 şurup kullanım bilgisi
def P15():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh, zemin="#F4EEF8"); s.ekle(zemin_kat(W, Z - 30, "#D9C7AE"))
    s.ekle(rect(80, 120, 300, 260, "#BFDCEF", rx=8, sw=4), line(230, 120, 230, 380, sw=4), line(80, 250, 380, 250, sw=4))
    s.ekle(yatak(330, Z, 560), kisi("kerem_yan_oturan", 330, Z - 120, boy=360))
    s.ekle(masa(700, Z, 200, 260), ilac_sisesi(690, Z - 260, 130), kisi("nine_yan_duz", 600, Z, ayna=True))
    x, y, w = 820, 40, 750
    s.ekle(rect(x, y, w, 560, "#FFFFFF", rx=16, sw=4), rect(x, y, w, 120, P["koyu_turuncu"], rx=16, sw=4), rect(x + 2, y + 100, w - 4, 18, P["koyu_turuncu"], sw=0.01))
    s.ekle(T(x + w / 2, y + 52, "ATEŞ ŞURUBU", 44, "#FFFFFF", True, "middle"), T(x + w / 2, y + 100, "Kullanım bilgisi", 36, "#FFFFFF", False, "middle"))
    t, h = tablo(x + 15, y + 140, [330, 220, 170], [["Yaş", "Bir kez", "Günde"], ["6-11 yaş", "5 mL", "3 kez"], ["12 yaş ve üstü", "10 mL", "3 kez"]], b=36, rh=100)
    s.ekle(t, T(x + w / 2, y + 140 + h + 62, "İlacı çocuğa bir yetişkin verir.", 38, P["kirmizi"], True, "middle"))
    kaydet(s, "P15")


# ------------------------------------------------------------------ P16 sınıf başkanlığı seçimi
def P16():
    plt = mpl()
    fig, ax = plt.subplots(figsize=(8.4, 5.4))
    ad = ["Ece", "Kerem", "Ayşe", "Yusuf"]; v = [9, 7, 8, 4]
    b = ax.bar(ad, v, color=["#E98FA0", "#4F9AD8", "#5E9A4E", "#D2483F"], edgecolor="#3A3A3A", linewidth=1.6, width=0.58)
    for r, d in zip(b, v): ax.text(r.get_x() + r.get_width() / 2, d + 0.2, str(d), ha="center", fontsize=21, fontweight="bold")
    ax.set_ylim(0, 11); ax.set_yticks(range(0, 11, 1)); ax.set_ylabel("Oy sayısı"); ax.set_xlabel("Adaylar")
    ax.set_title("4-A sınıf başkanlığı seçimi sonuçları", pad=14); ax.grid(axis="y", color="#D5D9DE"); ax.set_axisbelow(True)
    mpl_kaydet(fig, "P16")


# ------------------------------------------------------------------ P17 kütüphane üyelik formu
def imza(x, y, w):
    return path(f"M{f(x)},{f(y)} c{f(w*0.1)},{f(-w*0.3)} {f(w*0.18)},{f(w*0.25)} {f(w*0.28)},{f(-w*0.05)} s{f(w*0.12)},{f(w*0.2)} {f(w*0.22)},{f(-w*0.08)} s{f(w*0.15)},{f(w*0.1)} {f(w*0.45)},{f(-w*0.02)}",
                "none", sw=5, extra=f'style="stroke:{MAVI_Y}"')


def P17():
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_kutuphane", W, Hh))
    x, y, w, h = 30, 30, 900, 940
    s.ekle(rect(x + 10, y + 12, w, h, "#00000022", rx=8, sw=0.01), rect(x, y, w, h, "#FFFFFF", rx=8, sw=3))
    s.ekle(T(x + w / 2, y + 75, "HALK KÜTÜPHANESİ", 46, P["lacivert"], True, "middle"), T(x + w / 2, y + 130, "ÜYELİK FORMU", 42, P["lacivert"], True, "middle"))
    al = [("Adı soyadı:", "Kerem Aydın"), ("Doğum yılı:", "2016"), ("Adresi:", "Çınar Mah. No: 5"), ("Velisinin adı:", "Hasan Aydın"), ("Velisinin imzası:", "")]
    for i, (a, v) in enumerate(al):
        yy = y + 230 + i * 120
        s.ekle(T(x + 40, yy, a, 40, kalin=True), line(x + 40, yy + 26, x + w - 40, yy + 26, sw=2, color="#B8C0C8"))
        if v: s.ekle(T(x + w - 50, yy, v, 42, MAVI_Y, hiza="end", italik=True))
    s.ekle(imza(x + 520, y + 700, 300))
    s.ekle(rect(x + 30, y + 790, w - 60, 120, "#FFF6DD", rx=12, sw=2.5), T(x + w / 2, y + 842, "* 18 yaşını doldurmamış üyelerin", 36, kalin=True, hiza="middle"),
           T(x + w / 2, y + 890, "formunu velisi imzalar.", 36, kalin=True, hiza="middle"))
    s.ekle(kisi("kerem_yan_duz", 1110, Z, ayna=True), kisi("baba_yan_duz", 1360, Z, ayna=True))
    kaydet(s, "P17")


# ------------------------------------------------------------------ P18 yaşa göre ortalama boy (çizgi grafik)
def P18():
    plt = mpl()
    fig, ax = plt.subplots(figsize=(8.6, 5.4))
    yas = [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 25, 30, 40]
    boy = [50, 87, 102, 116, 128, 138, 149, 160, 168, 172, 173, 173, 173]
    ax.plot(yas, boy, color="#D9574F", linewidth=3.5, marker="o", markersize=9, markerfacecolor="white", markeredgewidth=2.5)
    for a, b in zip(yas, boy):
        if a in (6, 12, 18, 30, 40): ax.text(a - 1.2, b + 9, str(b), ha="center", fontsize=18, fontweight="bold")
    ax.axvspan(0, 18, color="#FBE7A8", alpha=0.45); ax.text(9, 25, "Çocukluk ve ergenlik", ha="center", fontsize=19)
    ax.text(29, 25, "Yetişkinlik", ha="center", fontsize=19)
    ax.set_xlim(0, 41); ax.set_ylim(0, 200); ax.set_xticks([0, 6, 12, 18, 25, 30, 40]); ax.set_xlabel("Yaş"); ax.set_ylabel("Ortalama boy (cm)")
    ax.set_title("Yaşa göre ortalama boy", pad=14); ax.grid(color="#E1E5E9"); ax.set_axisbelow(True)
    mpl_kaydet(fig, "P18")


# ------------------------------------------------------------------ P19 çocuk kimdir afişi
def ikon_daire(cx, cy, r, ic, dolgu):
    return circle(cx, cy, r, dolgu, sw=3) + ic


def P19():
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh))
    x, y, w = 560, 30, 1010
    s.ekle(rect(x - 14, y - 14, w + 28, 640, P["mantar"], rx=14, sw=3), rect(x, y, w, 612, "#FFFFFF", rx=8, sw=3))
    s.ekle(T(x + w / 2, y + 80, "ÇOCUK KİMDİR?", 58, P["kirmizi"], True, "middle"))
    s.ekle(T(x + w / 2, y + 160, "18 yaşını doldurmamış", 46, kalin=True, hiza="middle"), T(x + w / 2, y + 220, "her insan çocuktur.", 46, kalin=True, hiza="middle"))
    ik = [("Eğitim", parca("okul_cantasi", 0, 0, yukseklik=110, capa="merkez"), "#FBE7A8"),
          ("Sağlık", rect(-15, -50, 30, 100, P["kirmizi"], sw=2) + rect(-50, -15, 100, 30, P["kirmizi"], sw=2), "#FDE2E0"),
          ("Oyun", parca("top_oyuncak", 0, 0, yukseklik=100, capa="merkez"), "#DCEFD5"),
          ("Korunma", path("M0,-55 L48,-35 L42,20 Q30,48 0,60 Q-30,48 -42,20 L-48,-35 Z", P["mavi"], sw=3) + tik(0, 0, 50, "#FFFFFF"), "#DCE8F7")]
    for i, (a, g, c) in enumerate(ik):
        cx = x + 130 + i * 250; cy = y + 360
        s.ekle(circle(cx, cy, 85, c, sw=3), f'<g transform="translate({cx},{cy})">{g}</g>', T(cx, cy + 140, a, 42, kalin=True, hiza="middle"))
    s.ekle(T(x + w / 2, y + 590, "Çocuk Haklarına Dair Sözleşme", 34, P["koyu_gri"], hiza="middle", italik=True))
    s.ekle(kisi("ogrt_k_yan_gosteren", 300, Z), kisi("ayse_on_duz", 1000, Z, boy=320))
    kaydet(s, "P19")


# ------------------------------------------------------------------ P20 servis kuralları
def P20():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_okul_bahce", W, Hh))
    p, h = pano(25, 25, 900, "SERVİS KURALLARI", ["1. Sırayla bin, sırayla in.", "2. Emniyet kemerini tak.", "3. Rehber, iniş ve binişte", "    çocuklara eşlik eder.",
                                               "4. Aracı yalnız sürücü kullanır."], b=42, bas_renk=P["koyu_turuncu"])
    s.ekle(p)
    s.ekle(parca("okul_servisi", 1270, Z - 20, yukseklik=330))
    s.ekle(kisi("ece_yan_duz", 300, Z), kisi("kerem_yan_duz", 480, Z), kisi("ayse_yan_duz", 660, Z), kisi("ogrt_k_yan_gosteren", 900, Z, ayna=True))
    s.ekle(etiket(1090, Z - 470, "Rehber", 38, "#FFF6DD"))
    kaydet(s, "P20")


# ------------------------------------------------------------------ P21 markette tablet konuşması
def P21():
    W, Hh, Z = 1600, 1000, 980
    s = Sahne(W, Hh); s.ekle(arka("ap_market", W, Hh))
    s.ekle(rect(1120, 640, 400, 30, P["ahsap"], sw=3), rect(1150, 670, 30, Z - 670, P["kahve"], sw=2), rect(1460, 670, 30, Z - 670, P["kahve"], sw=2))
    s.ekle(tablet(1180, 470, 220, 160), etiket(1430, 580, "4.500 TL", 40, "#FFF3A8", P["kirmizi"]))
    s.ekle(kisi("ece_yan_duz", 420, Z), kisi("anne_yan_duz", 730, Z, ayna=True))
    s.ekle(balonT(20, 20, 600, "Anne, bu tableti hemen alalım!", 420, Z - 410, 40, "Ece"))
    s.ekle(balonT(650, 20, 930, "Bu ayın parasını önce kira, fatura ve mutfak için ayırdık. Birlikte biriktirip sonra karar verelim.", 730, Z - 575, 40, "Annesi"))
    kaydet(s, "P21")


# ------------------------------------------------------------------ P22 şema (Venn) · bağlam çifti
def P22():
    W, Hh = 1600, 1040
    s = Sahne(W, Hh, zemin="#FFFDF5")
    for i in range(14): s.ekle(line(0, 60 + i * 72, W, 60 + i * 72, sw=2, color="#D7E5F4"))
    s.ekle(line(90, 0, 90, Hh, sw=2, color="#EBB3B3"))
    s.ekle(T(800, 72, "ÇOCUKLAR VE YETİŞKİNLER", 50, P["lacivert"], True, "middle"))
    s.ekle(circle(590, 590, 410, "#4A7FC1", sw=4, extra='fill-opacity="0.18"'), circle(1010, 590, 410, "#E07A3F", sw=4, extra='fill-opacity="0.18"'))
    s.ekle(etiket(400, 165, "Yetişkinler", 44, "#DCE8F7"), etiket(1200, 165, "Çocuklar", 44, "#FCE3D2"), etiket(800, 255, "İkisi de", 40, "#FFFFFF"))
    L = [("Oy kullanmak", 470), ("Çalışıp para", 590), ("kazanmak", 640)]
    for t, y in L: s.ekle(T(400, y, t, 40, hiza="middle"))
    s.ekle(rect(320, 730, 160, 110, "#FFFFFF", rx=14, sw=3), T(400, 808, "?", 70, P["kirmizi"], True, "middle"))
    for t, y in [("Saygı", 430), ("görmek", 478), ("Sağlık", 590), ("hizmeti almak", 638), ("Sevilmek", 770)]: s.ekle(T(800, y, t, 38, hiza="middle"))
    for t, y in [("İlkokula", 450), ("gitmek", 498), ("Bakıma", 620), ("ihtiyaç duymak", 668), ("Oyuncakla", 790), ("oynamak", 838)]: s.ekle(T(1205, y, t, 40, hiza="middle"))
    kaydet(s, "P22")


# ------------------------------------------------------------------ P23 bebeğin bakım çizelgesi
def P23():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_salon", W, Hh))
    x, y = 30, 30
    s.ekle(rect(x, y, 860, 690, "#FFFFFF", rx=14, sw=4), T(x + 430, y + 70, "ELA'NIN BAKIM ÇİZELGESİ", 44, P["mor"], True, "middle"))
    t, h = tablo(x + 20, y + 100, [190, 360, 270], [["Saat", "Bakım", "Yapan"], ["07.00", "Mama", "Annesi"], ["10.00", "Banyo", "Ninesi"],
                                                     ["13.00", "Mama", "Ninesi"], ["16.00", "Bez değişimi", "Ninesi"], ["20.00", "Uyutma", "Annesi"]], b=38, rh=96,
                 bas_renk="#E7D9F2")
    s.ekle(t)
    s.ekle(besik(1300, Z, 300), kisi("nine_yan_duz", 1040, Z))
    kaydet(s, "P23")


# ------------------------------------------------------------------ P24 mahalle koşusu
def P24():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_park", W, Hh))
    s.ekle(rect(60, 70, 22, Z - 70, P["koyu_gri"], sw=2), rect(880, 70, 22, Z - 70, P["koyu_gri"], sw=2), rect(40, 40, 880, 110, P["kirmizi"], rx=14, sw=3),
           T(480, 117, "MAHALLE KOŞUSU", 54, "#FFFFFF", True, "middle"))
    for i in range(16): s.ekle(rect(82 + i * 50, Z - 22, 50, 22, "#FFFFFF" if i % 2 == 0 else YZ, sw=1))
    s.ekle(kisi("yusuf_yan_duz", 250, Z - 10), kisi("ayse_yan_duz", 450, Z - 10), kisi("baba_yan_duz", 680, Z - 10))
    x, y, w = 960, 220, 610
    s.ekle(rect(x + w / 2 - 12, y + 400, 24, Z - y - 400, P["koyu_gri"], sw=2))
    s.ekle(rect(x, y, w, 120, P["lacivert"], rx=16, sw=3), T(x + w / 2, y + 78, "YARIŞ MESAFELERİ", 44, "#FFFFFF", True, "middle"))
    t, h = tablo(x, y + 120, [370, 240], [["Kategori", "Mesafe"], ["7-9 yaş", "400 m"], ["10-12 yaş", "1 km"], ["Yetişkin (18+)", "10 km"]], b=40, rh=96)
    s.ekle(t)
    kaydet(s, "P24")


# ------------------------------------------------------------------ P25 akış şeması
def P25():
    W, Hh = 1600, 1000
    s = Sahne(W, Hh, zemin="#FFFFFF")
    kut = [(40, 60, "#DCE8F7", ["Annesi ve babası", "işte çalışır."]), (880, 60, "#FBE7A8", ["Çalışarak para", "kazanırlar."]),
           (880, 560, "#FFFFFF", None), (40, 560, "#DCEFD5", ["Kerem okula", "gider, beslenir", "ve güvende büyür."])]
    bw, bh = 680, 380
    for x, y, c, ls in kut:
        s.ekle(rect(x, y, bw, bh, c, rx=30, sw=4))
        if ls is None:
            s.ekle(T(x + bw / 2, y + bh / 2 + 45, "?", 130, P["kirmizi"], True, "middle"))
            continue
        for i, l in enumerate(ls): s.ekle(T(x + 245, y + bh / 2 + 15 + (i - (len(ls) - 1) / 2) * 56, l, 40, kalin=True))
    s.ekle(yetiskin_yuz("baba", 130, 200, 70), yetiskin_yuz("anne", 200, 320, 70))
    s.ekle(parca("bozuk_para", 1010, 270, yukseklik=150, capa="merkez"))
    s.ekle(yuz_kirp("kerem", 150, 690, 75, GOMLEK["kerem"]), parca("okul_cantasi", 160, 900, yukseklik=150))
    s.ekle(ok(730, 250, 860, 250), ok(1220, 450, 1220, 545), ok(870, 750, 735, 750))
    kaydet(s, "P25")


# ------------------------------------------------------------------ P26 gazete haberi (çocuk meclisi)
def P26():
    W, Hh = 1600, 980
    s = Sahne(W, Hh, zemin="#C9A77C")
    s.ekle(rect(40, 30, 1520, 920, "#FBF8F0", rx=4, sw=3))
    s.ekle(T(800, 110, "MAHALLE HABER", 70, YZ, True, "middle"), line(70, 140, 1530, 140, sw=4), T(80, 185, "12 Aralık 2026", 34, P["koyu_gri"]),
           T(1520, 185, "Sayı: 48", 34, P["koyu_gri"], hiza="end"), line(70, 205, 1530, 205, sw=2))
    s.ekle(T(800, 290, "Çocuk Meclisi Parkı Tasarladı", 58, P["kirmizi"], True, "middle"))
    g = [arka("ap_park", 700, 560), kisi("ece_on_duz", 170, 540, boy=280), kisi("kerem_on_duz", 300, 540, boy=290), kisi("isci_on_duz", 520, 540, boy=420)]
    s.ekle(rect(70, 340, 660, 520, "#FFFFFF", sw=3), kirp("gzt", 70, 340, 660, 520, f'<g transform="translate(70,340) scale(0.943)">' + "".join(g) + "</g>"))
    s.ekle(T(400, 905, "Çocuklar önerilerini anlatıyor.", 34, P["koyu_gri"], hiza="middle", italik=True))
    met = ["Mahallemizdeki 9-14 yaş", "arası çocuklar, yeni park", "için önerilerini belediyeye", "sundu. Belediye başkanı",
           "önerileri dinledi; kaydırak", "ve okuma köşesini projeye", "ekledi. Parkı belediye", "çalışanları yapacak."]
    for i, l in enumerate(met): s.ekle(T(780, 390 + i * 70, l, 42))
    kaydet(s, "P26")


# ------------------------------------------------------------------ P27 kampta görevler
def ates(x, zy, w):
    o = line(x - w * 0.5, zy - 10, x + w * 0.5, zy - 30, sw=w * 0.12, color=P["kahve"]) + line(x - w * 0.5, zy - 30, x + w * 0.5, zy - 10, sw=w * 0.12, color="#7A4E2D")
    o += path(f"M{f(x - w * 0.35)},{f(zy - 30)} Q{f(x - w * 0.4)},{f(zy - w * 0.7)} {f(x)},{f(zy - w * 1.1)} Q{f(x + w * 0.4)},{f(zy - w * 0.7)} {f(x + w * 0.35)},{f(zy - 30)} Z", P["turuncu"])
    o += path(f"M{f(x - w * 0.18)},{f(zy - 30)} Q{f(x - w * 0.2)},{f(zy - w * 0.45)} {f(x)},{f(zy - w * 0.7)} Q{f(x + w * 0.2)},{f(zy - w * 0.45)} {f(x + w * 0.18)},{f(zy - 30)} Z", P["sari"], sw=2)
    return o


def P27():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_orman", W, Hh))
    s.ekle(parca("kamp_cadiri", 1330, Z - 10, yukseklik=330))
    s.ekle(ates(760, Z - 20, 150))
    for i in range(4): s.ekle(line(70 + i * 30, Z - 30 - i * 8, 190 + i * 25, Z - 60 - i * 6, sw=10, color=P["kahve"]))
    s.ekle(kisi("kerem_yan_egilmis", 230, Z), kisi("baba_yan_duz", 610, Z), kisi("ece_yan_duz", 1010, Z, ayna=True), kisi("anne_yan_gosteren", 1440, Z, ayna=True))
    for i in range(3): s.ekle(rect(880 + i * 34, Z - 190, 28, 70, "#BFDCEF", rx=8, sw=2.5))
    s.ekle(etiket(230, Z - 410, "Kerem: Kuru dal toplar", 36, "#FFF6DD"), etiket(610, Z - 640, "Baba: Ateşi yakar", 36, "#FFF6DD"),
           etiket(1010, Z - 470, "Ece: Su şişelerini taşır", 36, "#FFF6DD"), etiket(1330, Z - 640, "Anne: Çadırı kurar", 36, "#FFF6DD"))
    kaydet(s, "P27")


# ------------------------------------------------------------------ P28 kan bağışı afişi
def P28():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_sehir", W, Hh), zemin_kat(W, 780, "#D8D2C4"))
    # çadır
    s.ekle(rect(1060, 470, 22, Z - 470, P["koyu_gri"], sw=2), rect(1530, 470, 22, Z - 470, P["koyu_gri"], sw=2))
    for i in range(6): s.ekle(poly([(1050 + i * 85, 470), (1135 + i * 85, 470), (1092 + i * 85, 360)], P["kirmizi"] if i % 2 == 0 else "#FFFFFF"))
    s.ekle(rect(1040, 460, 530, 40, P["kirmizi"], sw=3), kisi("doktor_yan_duz", 1350, Z, ayna=True))
    p, h = pano(30, 30, 760, "KAN VER, HAYAT KURTAR", ["Kimler kan bağışlayabilir?", "• 18-65 yaş arası olanlar", "• En az 50 kilogram olanlar", "• Sağlıklı olanlar"],
                b=42, bas_renk=P["kirmizi"], renkler={0: P["kirmizi"]})
    s.ekle(rect(200, 30 + h, 20, Z - 30 - h, P["koyu_gri"], sw=2), rect(600, 30 + h, 20, Z - 30 - h, P["koyu_gri"], sw=2), p)
    s.ekle(kisi("kerem_yan_duz", 820, Z), kisi("baba_yan_duz", 980, Z))
    kaydet(s, "P28")


# ------------------------------------------------------------------ P29 aile toplantısı tahtası
def P29():
    W, Hh, Z = 1600, 1000, 980
    s = Sahne(W, Hh); s.ekle(arka("ap_salon", W, Hh))
    x, y, w, h = 25, 25, 960, 860
    s.ekle(line(200, y + h, 140, Z, sw=12, color=P["kahve"]), line(810, y + h, 870, Z, sw=12, color=P["kahve"]))
    s.ekle(rect(x - 12, y - 12, w + 24, h + 24, "#B8C0C8", rx=10, sw=3), rect(x, y, w, h, "#FFFFFF", rx=4, sw=2))
    s.ekle(T(x + w / 2, y + 70, "HAFTA SONU NEREYE GİDELİM?", 46, P["lacivert"], True, "middle"))
    t, hh = tablo(x + 40, y + 100, [300, 580], [["Kim?", "Tercihi"], ["Ece", "Hayvanat bahçesi"], ["Kerem", "Hayvanat bahçesi"], ["Annesi", "Müze"],
                                                ["Babası", "Hayvanat bahçesi"]], b=40, rh=92, bas_renk="#DCE8F7")
    s.ekle(t, T(x + 40, y + 100 + hh + 75, "Karar: Hayvanat bahçesi", 42, P["koyu_yesil"], True),
           T(x + 40, y + 100 + hh + 140, "Yol ve bütçe planı: Annesi ve babası", 40, P["kirmizi"], True))
    s.ekle(kisi("ece_on_duz", 1070, Z, boy=360), kisi("kerem_on_duz", 1200, Z, boy=370), kisi("anne_on_duz", 1360, Z), kisi("baba_on_duz", 1510, Z))
    kaydet(s, "P29")


# ------------------------------------------------------------------ P30 babanın çocukluğu ve bugünü
def P30():
    W, Hh = 1600, 1060
    s = Sahne(W, Hh, zemin="#EFE7DA")
    kartlar = [(40, "BABAM ÇOCUKKEN", "#C8A46A", "kerem_on_duz", 360, "#F4E6CC", ["Yıl: 1993", "Yaşı: 9", "Boyu: 130 cm", "3. sınıf öğrencisi", "Görevi: Ödevlerini yapmak"]),
               (820, "BABAM BUGÜN", P["mavi"], "baba_on_duz", 440, "#E4F1FA", ["Yıl: 2026", "Yaşı: 42", "Boyu: 178 cm", "Mühendis", "Görevi: Ailesini geçindirmek"])]
    for x, bas, renk, ad, boy, zem, ls in kartlar:
        w = 740
        s.ekle(rect(x, 30, w, 1000, "#FFFFFF", rx=18, sw=4), rect(x, 30, w, 100, renk, rx=18, sw=4), rect(x + 2, 110, w - 4, 18, renk, sw=0.01))
        s.ekle(T(x + w / 2, 98, bas, 46, "#FFFFFF", True, "middle"))
        s.ekle(rect(x + 40, 160, w - 80, 470, zem, rx=10, sw=3), kirp(f"k{x}", x + 40, 160, w - 80, 470, kisi(ad, x + w / 2, 160 + 470 + 20, boy=boy) +
                                                                      (rect(x + 40, 160, w - 80, 470, "#C8A46A", sw=0.01, extra='opacity="0.25"') if x < 400 else "")))
        for i, l in enumerate(ls): s.ekle(T(x + 50, 700 + i * 66, l, 40, kalin=(i < 1)))
    kaydet(s, "P30")


# ================================================================== OYSS görselleri
def P31():
    W, Hh = 1600, 1000; G = 470; K = 2.8
    s = Sahne(W, Hh, zemin="#EAF4FB")
    s.ekle(rect(-5, G, W + 10, Hh, "#E9DFCF", sw=0.01))
    # çocuk havuzu (60 cm) ve büyük havuz (160 cm)
    s.ekle(rect(40, G, 520, 60 * K, "#9FD3EC", sw=4), rect(760, G, 800, 160 * K, "#5FB0DA", sw=4))
    for x0, x1, d in ((40, 560, 60), (760, 1560, 160)):
        s.ekle(line(x0 + 20, G + 18, x1 - 20, G + 18, sw=3, color="#FFFFFF"))
    # derinlik okları
    s.ekle(line(520, G + 6, 520, G + 60 * K - 6, sw=4), T(500, G + 110, "60 cm", 38, kalin=True, hiza="end"))
    s.ekle(line(1500, G + 6, 1500, G + 160 * K - 6, sw=4), T(1480, G + 240, "160 cm", 38, kalin=True, hiza="end"))
    s.ekle(kisi("ece_on_duz", 660, G, boy=128 * K * 1.0))
    s.ekle(etiket(660, G - 128 * K - 40, "Ece: 128 cm", 34))
    p1, _ = pano(40, 30, 520, "ÇOCUK HAVUZU", ["Derinlik: 60 cm"], b=40, bas_renk=P["yesil"], hiza="middle")
    p2, h2 = pano(760, 30, 800, "BÜYÜK HAVUZ", ["Derinlik: 160 cm", "12 yaşından küçükler", "yanında bir yetişkinle girer."], b=40, bas_renk=P["lacivert"], hiza="middle")
    s.ekle(p1, p2)
    s.ekle(rect(60, G + 220, 480, 200, "#FFFFFF", rx=14, sw=3), T(300, G + 300, "Kurallara uyalım,", 40, kalin=True, hiza="middle"), T(300, G + 360, "güvenle yüzelim!", 40, kalin=True, hiza="middle"))
    kaydet(s, "P31")


def P32():
    plt = mpl()
    fig, ax = plt.subplots(figsize=(8.6, 5.6))
    ad = ["Kira", "Mutfak", "Faturalar", "Ulaşım", "Okul giderleri"]; v = [40, 25, 15, 10, 10]
    renk = ["#4A7FC1", "#F29E4C", "#6BAA5A", "#8A6BB8", "#D9574F"]
    w, at = ax.pie(v, colors=renk, startangle=90, counterclock=False, wedgeprops=dict(edgecolor="#3A3A3A", linewidth=1.6))
    for wd, b in zip(w, v):
        a = math.radians((wd.theta1 + wd.theta2) / 2); ax.text(0.68 * math.cos(a), 0.68 * math.sin(a), f"%{b}", ha="center", va="center", fontsize=21, fontweight="bold", color="white")
    ax.legend(w, ad, loc="center left", bbox_to_anchor=(1.0, 0.5), frameon=False, fontsize=21)
    ax.set_title("Kerem'in ailesinin aylık bütçesi", pad=16); ax.axis("equal")
    mpl_kaydet(fig, "P32")


def P33():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_sokak", W, Hh))
    s.ekle(kisi("ece_yan_duz", 300, Z), kisi("anne_yan_duz", 520, Z, ayna=True))
    s.ekle(balonT(20, 20, 640, "Anne, karşıya tek başıma koşarak geçebilirim!", 300, Z - 410, 40, "Ece"))
    s.ekle(balonT(680, 20, 900, "Araçların hızını tahmin etmek zordur. Elimi tut, yeşil ışık yanınca birlikte geçelim.", 540, Z - 575, 40, "Annesi"))
    kaydet(s, "P33")


def P34():
    W, Hh = 1600, 1120
    s = Sahne(W, Hh, zemin="#FFFFFF")
    s.ekle(T(800, 75, "ÇOCUK MU, YETİŞKİN Mİ?", 52, P["lacivert"], True, "middle"))
    x0, y0, gw = 60, 120, [760, 370, 350]
    s.ekle(rect(x0, y0, gw[0], 200, "#FBE7A8", sw=3), T(x0 + gw[0] / 2, y0 + 115, "Durum", 44, kalin=True, hiza="middle"))
    s.ekle(rect(x0 + gw[0], y0, gw[1], 200, "#FBE7A8", sw=3), yuz_kirp("ece", x0 + gw[0] + gw[1] / 2, y0 + 78, 58, GOMLEK["ece"]),
           T(x0 + gw[0] + gw[1] / 2, y0 + 178, "Çocuk", 40, kalin=True, hiza="middle"))
    s.ekle(rect(x0 + gw[0] + gw[1], y0, gw[2], 200, "#FBE7A8", sw=3), yetiskin_yuz("anne", x0 + gw[0] + gw[1] + gw[2] / 2, y0 + 78, 58),
           T(x0 + gw[0] + gw[1] + gw[2] / 2, y0 + 178, "Yetişkin", 40, kalin=True, hiza="middle"))
    V, X = "TIK", "CARPI"
    t, h = tablo(x0, y0 + 200, gw, [["Oy kullanmak", X, V], ["Sağlık hizmeti almak", V, V], ["Oyun oynamak", V, V],
                                     ["Sürücü belgesi almak", "?", "?"], ["Saygı görmek", "?", "?"]], b=44, rh=150, bas=False)
    s.ekle(t)
    kaydet(s, "P34")


def P35():
    plt = mpl()
    fig, ax = plt.subplots(figsize=(8.6, 5.4))
    yil = list(range(2017, 2027))
    k = [10, 12, 14, 16, 18, 21, 23, 26, 28, 31]; b = [80, 81, 80, 82, 81, 82, 81, 82, 82, 82]
    ax.plot(yil, b, color="#4A7FC1", linewidth=3.5, marker="s", markersize=8, label="Babası")
    ax.plot(yil, k, color="#D9574F", linewidth=3.5, marker="o", markersize=8, label="Kerem")
    for x, y in ((2017.5, 10), (2026, 31)): ax.text(x, y - 8, f"{y} kg", ha="center", fontsize=18, fontweight="bold", color="#D9574F")
    for x, y in ((2017.6, 80), (2026, 82)): ax.text(x, y + 5, f"{y} kg", ha="center", fontsize=18, fontweight="bold", color="#4A7FC1")
    ax.set_ylim(0, 100); ax.set_xticks(yil[::3] + [2026]); ax.set_xlabel("Yıl"); ax.set_ylabel("Kilo (kg)")
    ax.set_title("Kerem ile babasının yıllara göre kilosu", pad=14); ax.legend(frameon=False, fontsize=20, loc="center right")
    ax.grid(color="#E1E5E9"); ax.set_axisbelow(True)
    mpl_kaydet(fig, "P35")


def P36():
    W, Hh = 1600, 1100
    s = Sahne(W, Hh, zemin="#C9A77C")
    s.ekle(rect(40, 30, 1520, 1040, "#FBF8F0", rx=4, sw=3))
    s.ekle(T(800, 110, "OKUL GAZETESİ", 70, YZ, True, "middle"), line(70, 140, 1530, 140, sw=4), T(80, 185, "12 Haziran 2026", 34, P["koyu_gri"]), line(70, 205, 1530, 205, sw=2))
    s.ekle(T(800, 290, "Çocukların Yeri Okul ve Oyun", 58, P["kirmizi"], True, "middle"))
    g = [arka("ap_okul_bahce", 700, 560)] + [kisi(f"{a}_on_duz", 120 + i * 155, 545, boy=300) for i, a in enumerate(["ece", "kerem", "ayse", "yusuf"])]
    g += [rect(40, 330, 620, 90, "#FFFFFF", rx=10, sw=3), T(350, 390, "ÇOCUKLAR OKUR VE OYNAR", 36, P["kirmizi"], True, "middle")]
    s.ekle(rect(70, 340, 660, 520, "#FFFFFF", sw=3), kirp("gzt2", 70, 340, 660, 520, f'<g transform="translate(70,340) scale(0.943)">' + "".join(g) + "</g>"))
    met = ["12 Haziran Dünya Çocuk", "İşçiliğiyle Mücadele Günü'nde", "okulumuzda etkinlik yapıldı.", "Öğretmenimiz, ağır işlerde",
           "çalışmanın çocukların", "sağlığına ve eğitimine zarar", "verdiğini anlattı. Çocukların", "yeri okul ve oyun alanıdır."]
    for i, l in enumerate(met): s.ekle(T(775, 390 + i * 70, l, 41))
    kaydet(s, "P36")


def P37():
    W, Hh = 1600, 860
    s = Sahne(W, Hh, zemin="#FFFFFF")
    pan = [("Bebeklik", "0-2 yaş", None, "#FDE2E0"), ("Çocukluk", "3-12 yaş", "kerem_on_duz", "#FBE7A8"),
           ("Yetişkinlik", "18-64 yaş", "baba_on_duz", "#DCE8F7"), ("Yaşlılık", "65 yaş ve üstü", "dede_on_duz", "#E7D9F2")]
    pw, gap = 345, 40
    for i, (a, yas, ad, c) in enumerate(pan):
        x = 30 + i * (pw + gap)
        s.ekle(rect(x, 40, pw, 560, c, rx=20, sw=3))
        if ad is None: s.ekle(besik(x + pw / 2, 560, 200))
        else: s.ekle(kisi(ad, x + pw / 2, 580, boy=360 if "kerem" in ad else 480))
        s.ekle(T(x + pw / 2, 680, a, 44, kalin=True, hiza="middle"), T(x + pw / 2, 740, yas, 38, P["koyu_gri"], hiza="middle"))
        if i < 3: s.ekle(ok_ucu(x + pw + gap - 4, 320, 0, P["koyu_gri"], b=34))
    s.ekle(etiket(30 + pw + gap + pw / 2, 90, "Kerem: 10 yaş", 34, "#FFFFFF", P["kirmizi"]))
    s.ekle(rect(30 + 2 * pw + gap - 10, 800, 2 * gap + 20 + 10, 0.1, "#FFF", sw=0.01))
    s.ekle(etiket(30 + 2 * pw + 1.5 * gap, 815, "Ergenlik: 13-17 yaş", 32, "#F4F4F4"))
    kaydet(s, "P37")


def P38():
    W = 1600; pw, ph = 500, 420
    s = Sahne(W, 760, zemin="#FFFFFF")
    pans = [
        ([arka("ap_hastane", pw, ph), kisi("doktor_yan_duz", 120, ph - 5, boy=330), kisi("dede_yan_duz", 300, ph - 5, boy=330, ayna=True), kisi("baba_yan_duz", 420, ph - 5, boy=340, ayna=True)],
         ["Cumartesi 10.00", "Babası, dedesini", "doktora götürdü."]),
        ([arka("ap_park", pw, ph), kisi("ece_yan_yuruyen", 150, ph - 10, boy=250), parca("top_oyuncak", 250, ph - 15, yukseklik=55), kisi("kerem_yan_duz", 360, ph - 10, boy=250, ayna=True)],
         ["Cumartesi 14.00", "Ece ve Kerem parkta", "top oynadı."]),
        ([arka("ap_salon", pw, ph), masa(170, ph - 10, 220, 150), rect(110, ph - 185, 70, 30, "#FFFFFF", sw=2), rect(190, ph - 182, 70, 30, "#FFFFFF", sw=2),
          kisi("anne_yan_oturan", 80, ph - 5, boy=330), saksi(380, ph - 10, 110), kisi("ece_yan_duz", 300, ph - 5, boy=250)],
         ["Pazar 11.00", "Annesi faturaları ödedi,", "Ece çiçekleri suladı."]),
    ]
    for i, (ic, ls) in enumerate(pans):
        x = 30 + i * (pw + 35); y = 25
        s.ekle(kirp(f"hs{i}", x, y, pw, ph, f'<g transform="translate({x},{y})">' + "".join(ic) + "</g>"), cerceve(x, y, pw, ph + 300))
        s.ekle(rect(x, y + ph, pw, 300, "#FFF6DD", sw=2.5))
        for j, l in enumerate(ls): s.ekle(T(x + pw / 2, y + ph + 70 + j * 62, l, 38 if j else 40, P["koyu_turuncu"] if j == 0 else YZ, j == 0, "middle"))
    kaydet(s, "P38")


def P39():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh))
    x, y, w, h = 30, 30, 1140, 720
    s.ekle(rect(x - 12, y - 12, w + 24, h + 24, P["kahve"], rx=8, sw=3), rect(x, y, w, h, "#2F5D50", rx=4, sw=2))
    s.ekle(T(x + w / 2, y + 75, "SINIF KURALLARI OYLAMASI", 48, "#FFFFFF", True, "middle"))
    kur = [("Söz alarak konuşalım.", 14), ("Sınıfı birlikte temiz tutalım.", 9), ("Koridorda koşmayalım.", 5)]
    for i, (k, n) in enumerate(kur):
        yy = y + 190 + i * 170
        s.ekle(T(x + 40, yy, k, 42, "#FFFFFF", True))
        for j in range(n):
            g, r = divmod(j, 5); xx = x + 70 + g * 150 + r * 26
            if r < 4: s.ekle(line(xx, yy + 30, xx, yy + 100, sw=7, color="#FFF3A8"))
            else: s.ekle(line(xx - 110, yy + 90, xx - 2, yy + 40, sw=7, color="#FFF3A8"))
        s.ekle(T(x + w - 50, yy + 85, f"{n} oy", 46, "#FFF3A8", True, "end"))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1380, Z, ayna=True))
    s.ekle(rect(30, 790, 1140, 150, "#FFFFFF", rx=14, sw=3), T(600, 850, "Sınıfta 28 öğrenci var. Herkes bir oy kullandı.", 38, kalin=True, hiza="middle"),
           T(600, 905, "En çok oy alan kural panoya asılacak.", 38, hiza="middle"))
    kaydet(s, "P39")


def P40():
    W, Hh = 1600, 760
    s = Sahne(W, Hh, zemin="#FFFFFF")
    s.ekle(T(800, 70, "KEREM'İN BÜYÜME YOLCULUĞU", 50, P["lacivert"], True, "middle"))
    Y = 470; x0, x1 = 80, 1520
    xs = {1: 150, 2: 330, 6: 560, 9: 790, 10: 1000, 18: 1400}
    s.ekle(line(x0, Y, 1000, Y, sw=10, color=P["koyu_gri"]), line(1000, Y, x1, Y, sw=8, color=P["gri"], extra='stroke-dasharray="26 18"'))
    olay = [(1, "Yürümeye", "başladı."), (2, "İlk cümlelerini", "kurdu."), (6, "Okula", "başladı."), (9, "Bisiklete", "binmeyi öğrendi."),
            (10, "Bugün", ""), (18, "Oy kullanabilecek,", "sürücü belgesi alabilecek.")]
    for i, (yas, a, b2) in enumerate(olay):
        x = xs[yas]; ust = i % 2 == 0
        s.ekle(circle(x, Y, 26, P["kirmizi"] if yas in (10,) else (P["mavi"] if yas < 10 else "#FFFFFF"), sw=4))
        s.ekle(T(x, Y + (75 if ust else -50), f"{yas} yaş", 40, P["koyu_turuncu"], True, "middle"))
        ty = Y - 190 if ust else Y + 140
        if yas == 18: ty = Y - 190
        s.ekle(line(x, Y + (-30 if ust or yas == 18 else 30), x, ty + (62 if ust or yas == 18 else -50), sw=3, color=P["gri"]))
        s.ekle(T(x if yas != 18 else 1330, ty - (0 if b2 else -20), a, 38, kalin=True, hiza="middle"))
        if b2: s.ekle(T(x if yas != 18 else 1330, ty + 48, b2, 38, hiza="middle"))
    s.ekle(yuz_kirp("kerem", 1000, Y - 330, 70, GOMLEK["kerem"]))
    kaydet(s, "P40")


TUM = [P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19, P20,
       P21, P22, P23, P24, P25, P26, P27, P28, P29, P30, P31, P32, P33, P34, P35, P36, P37, P38, P39, P40]

if __name__ == "__main__":
    sec = set(sys.argv[1:])
    for fn in TUM:
        if not sec or fn.__name__ in sec:
            fn()
