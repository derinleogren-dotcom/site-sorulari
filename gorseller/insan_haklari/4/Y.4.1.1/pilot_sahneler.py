"""Y.4.1.1 İnsan olmanın niteliklerini açıklar · yeniden yazılan set görselleri (19.12.2026).
Karma yol: kütüphane parçaları (kadro, arka plan, nesne) + kod. Etiket, tablo, balon yazıları kodla görselin içine yazılır (DejaVu Sans).
Her görsel sette yalnız bir soruda kullanılır (P01-P31 test, P32-P40 OYSS).
Yazı boyu: 1600 birimlik tuvalde en küçük yazı 44 birim (2400 px'te ≈ 66 px). Kayıt: 2400 px çizim → 1600 px palet PNG.
Çalıştırma: python3 -I pilot_sahneler.py [P01 P02 ...]"""
import sys, os, math, html
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
from _ihvd import *  # noqa  (ilk + din4 nesneleri)
from ev_esya import yetiskin_yuz, saksi
from kart2 import _sar
from vektorkit.nesne import masa_ust, mantar_pano
from _din4 import masa, tabak, kus_evi
from vektorkit.parcalar import kirp, cerceve

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.1.1"
FONT = "DejaVu Sans"; YZ = "#2B2B2B"; MAVI_Y = "#1F4E8C"
MIN_B = 44


# ------------------------------------------------------------------ yazı yardımcıları
def T(x, y, t, b=46, renk=YZ, kalin=False, hiza="start", italik=False):
    assert b >= MIN_B, (t, b)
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
    h = 34 + n * b * 1.28
    o = balon(x, y, w, h, tx, ty)
    y0 = y + 17 + b * 0.98; i0 = 0
    if ad:
        o += T(x + w / 2, y0, ad, b, P["koyu_turuncu"], True, "middle"); i0 = 1
    for i, l in enumerate(ls):
        o += T(x + w / 2, y0 + (i + i0) * b * 1.28, l, b, hiza="middle")
    return o


def dusunce(x, y, w, metin, tx, ty, b=46):
    """Düşünce balonu (bulut + kabarcıklar)."""
    ls = _sar(metin, int((w - 60) / (b * 0.58)))
    h = 50 + len(ls) * b * 1.28
    o = rect(x, y, w, h, "#FFFFFF", rx=h * 0.48, sw=3)
    for i, r in enumerate((22, 15, 10)):
        k = (i + 1) / 4
        o += circle(x + w / 2 + (tx - x - w / 2) * k, y + h + (ty - y - h) * k, r, "#FFFFFF", sw=3)
    for i, l in enumerate(ls):
        o += T(x + w / 2, y + 25 + b * 0.98 + i * b * 1.28, l, b, hiza="middle", italik=True)
    return o


def pano(x, y, w, baslik, satir, b=46, bas_renk=None, zemin="#FFFFFF", lh=1.38, bb=None, hiza="start", renkler=None):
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


def tablo(x, y, genis, rows, b=46, rh=None, bas_renk="#FBE7A8", ilk="#FFF6DD", kalin_ilk=True, renk_hucre=None, bas=True, sol_hiza=()):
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
                    if j in sol_hiza and i > 0:
                        o += T(xx + 22, yy + rh / 2 + b * 0.36 + (k - (len(ls) - 1) / 2) * b * 1.15, l, b, kalin=(j == 0 and kalin_ilk))
                    else:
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


def baslik(s, W, y, metin, renk=None, b=54):
    s.ekle(T(W / 2, y, metin, b, renk or P["lacivert"], True, "middle"))


def numara(cx, cy, n, r=38, renk=None):
    return circle(cx, cy, r, renk or P["lacivert"], sw=3) + T(cx, cy + 17, n, 46, "#FFFFFF", True, "middle")


def harf_rozet(cx, cy, h, r=40, renk=None):
    return circle(cx, cy, r, "#FFFFFF", sw=4, extra=f'style="stroke:{renk or P["kirmizi"]}"') + T(cx, cy + 17, h, 48, renk or P["kirmizi"], True, "middle")


def foto(x, y, w, h, ic, id_, kenar="#FFFFFF"):
    return rect(x - 12, y - 12, w + 24, h + 24, kenar, rx=4, sw=3) + kirp(id_, x, y, w, h, ic) + rect(x, y, w, h, "none", sw=2)


def defter(x, y, w, h, cizgi=90, ust=150):
    o = rect(x + 10, y + 12, w, h, "#00000022", rx=8, sw=0.01) + rect(x, y, w, h, "#FFFDF0", rx=8, sw=3)
    yy = y + ust
    while yy < y + h - 20:
        o += line(x + 20, yy, x + w - 20, yy, sw=2, color="#A9C6E8"); yy += cizgi
    o += line(x + 90, y + 10, x + 90, y + h - 10, sw=2, color="#E8A2A0")
    for i in range(int(w / 80)): o += circle(x + 40 + i * 80, y + 4, 11, "#FFFFFF", sw=3)
    return o


def para(x, y, deger, w=230):
    h = w * 0.5
    return (rect(x, y, w, h, "#CFE8C9", rx=10, sw=3) + rect(x + 10, y + 10, w - 20, h - 20, "none", rx=8, sw=2, extra='style="stroke:#5E9A4E"')
            + T(x + w / 2, y + h / 2 + 17, deger, 48, "#2E6B2A", True, "middle"))


def bozuk_para(cx, cy, deger, r=56):
    return circle(cx, cy, r, "#E9C46A", sw=3) + circle(cx, cy, r * 0.82, "none", sw=2) + T(cx, cy + 16, deger, 44, "#6B4E10", True, "middle")


def kaydet(s, n):
    import cairosvg, io
    from PIL import Image
    yol = os.path.join(OUT, f"{KOD}_{n}.png")
    png = cairosvg.svg2png(bytestring=s.svg().encode(), output_width=2400)
    im = Image.open(io.BytesIO(png)).convert("RGB")
    im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(yol, optimize=True)
    print("✓", n)


def mpl():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 21, "axes.titlesize": 24, "axes.titleweight": "bold",
                         "axes.labelsize": 21, "xtick.labelsize": 21, "ytick.labelsize": 21, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.edgecolor": "#3A3A3A", "axes.linewidth": 1.6})
    return plt


def mpl_kaydet(fig, n):
    import io
    from PIL import Image
    yol = os.path.join(OUT, f"{KOD}_{n}.png")
    b = io.BytesIO()
    fig.savefig(b, dpi=250, facecolor="white", bbox_inches="tight", pad_inches=0.25)
    im = Image.open(b).convert("RGB")
    im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(yol, optimize=True)
    print("✓", n)


def cubuk(ad, deg, renk, baslik_, ylab, ymax, adim, birim="", figsize=(8.6, 5.4), yatay=False):
    plt = mpl()
    fig, ax = plt.subplots(figsize=figsize)
    if yatay:
        b = ax.barh(ad[::-1], deg[::-1], color=renk[::-1], edgecolor="#3A3A3A", linewidth=1.6, height=0.6)
        for r, d in zip(b, deg[::-1]): ax.text(d + ymax * 0.015, r.get_y() + r.get_height() / 2, f"{d}{birim}", va="center", fontsize=22, fontweight="bold")
        ax.set_xlim(0, ymax); ax.set_xticks(range(0, ymax + 1, adim)); ax.set_xlabel(ylab)
        ax.grid(axis="x", color="#D5D9DE")
    else:
        b = ax.bar(ad, deg, color=renk, edgecolor="#3A3A3A", linewidth=1.6, width=0.6)
        for r, d in zip(b, deg): ax.text(r.get_x() + r.get_width() / 2, d + ymax * 0.015, f"{d}{birim}", ha="center", fontsize=22, fontweight="bold")
        ax.set_ylim(0, ymax); ax.set_yticks(range(0, ymax + 1, adim)); ax.set_ylabel(ylab)
        ax.grid(axis="y", color="#D5D9DE")
    ax.set_title(baslik_, pad=14); ax.set_axisbelow(True)
    return plt, fig


# ------------------------------------------------------------------ küçük kod nesneleri
def legolu(x, zemin, tur, s=1.0):
    """Lego yapısı: kale, kopru, roket. (x orta, zemin y)"""
    R = [P["kirmizi"], P["sari"], P["mavi"], P["yesil"], P["turuncu"]]
    o = ""; bw, bh = 52 * s, 30 * s
    def blok(bx, by, w, c):
        return rect(bx, by, w, bh, c, rx=3, sw=2.5) + "".join(circle(bx + 13 * s + k * 26 * s, by - 3, 6 * s, c, sw=2) for k in range(int(w / (26 * s))))
    if tur == "kale":
        for r in range(4):
            for c in range(4): o += blok(x - 2 * bw + c * bw, zemin - (r + 1) * bh, bw, R[(r + c) % 5])
        for c in (0, 3): o += blok(x - 2 * bw + c * bw, zemin - 5 * bh, bw, R[2])
    elif tur == "kopru":
        for r in range(3):
            o += blok(x - 2.5 * bw, zemin - (r + 1) * bh, bw, R[0]) + blok(x + 1.5 * bw, zemin - (r + 1) * bh, bw, R[0])
        for c in range(5): o += blok(x - 2.5 * bw + c * bw, zemin - 4 * bh, bw, R[(c + 2) % 5])
    else:
        for r in range(5): o += blok(x - bw / 2, zemin - (r + 1) * bh, bw, R[(r + 1) % 5] if r else R[0])
        o += poly([(x - bw / 2, zemin - 5 * bh), (x + bw / 2, zemin - 5 * bh), (x, zemin - 7 * bh)], P["kirmizi"], sw=2.5)
        o += poly([(x - bw / 2, zemin - bh), (x - bw * 1.2, zemin), (x - bw / 2, zemin)], P["mavi"], sw=2.5)
        o += poly([(x + bw / 2, zemin - bh), (x + bw * 1.2, zemin), (x + bw / 2, zemin)], P["mavi"], sw=2.5)
    return o


def su_kabi(x, zemin, w, dolu=True):
    o = path(f"M{f(x-w/2)},{f(zemin-w*0.32)} L{f(x+w/2)},{f(zemin-w*0.32)} L{f(x+w*0.4)},{f(zemin)} L{f(x-w*0.4)},{f(zemin)} Z", P["mavi"], sw=3)
    if dolu: o += ellipse(x, zemin - w * 0.32, w * 0.48, w * 0.08, "#9ED3F0", sw=2)
    return o


def salincak(x, zemin, w, h):
    o = line(x - w / 2, zemin, x - w / 2 + 40, zemin - h, sw=12, color=P["kirmizi"]) + line(x + w / 2, zemin, x + w / 2 - 40, zemin - h, sw=12, color=P["kirmizi"])
    o += line(x - w / 2 + 20, zemin - h, x + w / 2 - 20, zemin - h, sw=14, color=P["kirmizi"])
    for cx in (x - w * 0.22, x + w * 0.22):
        o += line(cx - 40, zemin - h, cx - 40, zemin - 150, sw=4) + line(cx + 40, zemin - h, cx + 40, zemin - 150, sw=4)
        o += rect(cx - 55, zemin - 155, 110, 22, P["sari"], rx=6, sw=3)
    return o


def pet_sise(x, zemin, h, renk="#BFE3F2"):
    w = h * 0.36
    return (rect(x - w / 2, zemin - h * 0.78, w, h * 0.78, renk, rx=w * 0.3, sw=3, extra='fill-opacity="0.9"')
            + poly([(x - w / 2, zemin - h * 0.7), (x - w * 0.15, zemin - h * 0.92), (x + w * 0.15, zemin - h * 0.92), (x + w / 2, zemin - h * 0.7)], renk, sw=3)
            + rect(x - w * 0.18, zemin - h, w * 0.36, h * 0.1, P["mavi"], rx=3, sw=2.5))


def sise_saksi(x, y, w, cicek):
    """Yatay kesilmiş pet şişe saksı: (x orta, y üst)."""
    o = rect(x - w / 2, y, w, w * 0.5, "#BFE3F2", rx=w * 0.2, sw=3) + rect(x - w / 2 + 8, y + w * 0.12, w - 16, w * 0.34, "#8A5A35", rx=w * 0.15, sw=0.01)
    for k in (-1, 0, 1):
        o += line(x + k * w * 0.2, y + 10, x + k * w * 0.25, y - w * 0.35, sw=4, color=P["koyu_yesil"]) + circle(x + k * w * 0.25, y - w * 0.4, w * 0.11, cicek, sw=2)
    return o


def telefon_ev(x, y, w):
    h = w * 0.7
    return (rect(x, y + h * 0.35, w, h * 0.65, "#C8463F", rx=16, sw=3) + rect(x - w * 0.08, y, w * 1.16, h * 0.32, "#C8463F", rx=h * 0.16, sw=3)
            + circle(x + w / 2, y + h * 0.67, h * 0.2, "#FFFFFF", sw=3) + "".join(circle(x + w / 2 + h * 0.13 * math.cos(a), y + h * 0.67 + h * 0.13 * math.sin(a), 5, YZ, sw=0.01) for a in [i * 0.7 for i in range(9)]))


def zarf(x, y, w):
    h = w * 0.62
    return (rect(x, y, w, h, "#F7EBD0", rx=6, sw=3) + path(f"M{f(x)},{f(y)} L{f(x+w/2)},{f(y+h*0.55)} L{f(x+w)},{f(y)}", "none", sw=3)
            + rect(x + w * 0.76, y + h * 0.1, w * 0.17, h * 0.26, P["kirmizi"], rx=2, sw=2))


def kulube_plan(x, y, w, h):
    """Kareli kağıt üzerinde kulübe planı (yazılar kodla)."""
    o = rect(x, y, w, h, "#FFFFFF", rx=8, sw=3)
    for i in range(1, int(w / 40)): o += line(x + i * 40, y + 4, x + i * 40, y + h - 4, sw=1, color="#CFE0F0")
    for j in range(1, int(h / 40)): o += line(x + 4, y + j * 40, x + w - 4, y + j * 40, sw=1, color="#CFE0F0")
    return o


# ================================================================== TEST GÖRSELLERİ
# ------------------------------------------------------------------ P01 belgesel tablosu (arı, serçe, Kerem)
def P01():
    W, Hh = 1600, 1000
    s = Sahne(W, Hh, zemin="#EAF3E0")
    s.ekle(rect(20, 20, W - 40, Hh - 40, "#FFFFFF", rx=18, sw=3))
    baslik(s, W, 100, "BELGESELDEN NOTLARIM")
    x0, y0 = 50, 140; gw = [690, 270, 270, 270]
    s.ekle(rect(x0, y0, gw[0], 220, "#FBE7A8", sw=3), T(x0 + gw[0] / 2, y0 + 128, "Ne yapar?", 48, kalin=True, hiza="middle"))
    xx = x0 + gw[0]
    for ad, yaz in (("ari", "Arı"), ("serce", "Serçe"), ("kerem", "Kerem")):
        s.ekle(rect(xx, y0, 270, 220, "#FBE7A8", sw=3))
        if ad == "kerem": s.ekle(yuz_kirp("kerem", xx + 135, y0 + 82, 62))
        elif ad == "ari": s.ekle(circle(xx + 135, y0 + 82, 62, "#FFFFFF", sw=3), parca("ari_cicek", xx + 135, y0 + 82, yukseklik=100, capa="merkez"))
        else: s.ekle(circle(xx + 135, y0 + 82, 62, "#FFFFFF", sw=3), parca("serce", xx + 135, y0 + 82, yukseklik=90, capa="merkez"))
        s.ekle(T(xx + 135, y0 + 196, yaz, 46, kalin=True, hiza="middle")); xx += 270
    V, X = "TIK", "CARPI"
    t, h = tablo(x0, y0 + 220, gw, [["Barınak yapar.", V, V, V], ["Hep aynı biçimde yapar.", V, V, X],
                                      ["Önce plan çizer.", X, X, V], ["Yeni biçimler tasarlar.", X, X, V]], b=46, rh=140, bas=False, sol_hiza=(0,))
    s.ekle(t)
    kaydet(s, "P01")


# ------------------------------------------------------------------ P02 kulüp seçimi grafiği
def P02():
    plt, fig = cubuk(["Bilim ve\nKeşif", "Resim", "Müzik", "Doğayı\nKoruma"], [11, 8, 5, 4],
                     ["#4A7FC1", "#E07A3F", "#8A6BB8", "#5E9A4E"], "4-A sınıfının kulüp seçimleri", "Öğrenci sayısı", 12, 2)
    mpl_kaydet(fig, "P02")


# ------------------------------------------------------------------ P03 sınıfta dört cevap
def P03():
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh))
    s.ekle(rect(-5, -5, W + 10, 420, "#FFFFFF", sw=0.01, extra='opacity="0.55"'))
    xs = {"ece": 210, "kerem": 610, "ayse": 1010, "yusuf": 1400}
    for k, x in xs.items(): s.ekle(kisi(f"{k}_on_duz", x, Z, boy=360))
    hy = Z - 360 - 8
    s.ekle(balonT(15, 15, 770, "İnsan nefes alır ve beslenir.", xs["ece"], hy, 46, "Ece"))
    s.ekle(balonT(815, 15, 770, "İnsan doğruyu yanlıştan düşünerek ayırır.", xs["ayse"], hy, 46, "Ayşe"))
    s.ekle(balonT(240, 250, 640, "İnsan büyür, gece de uyur.", xs["kerem"], hy, 46, "Kerem"))
    s.ekle(balonT(950, 250, 640, "İnsan yavrusunu besleyip korur.", xs["yusuf"], hy, 46, "Yusuf"))
    kaydet(s, "P03")


# ------------------------------------------------------------------ P04 parkta susamış köpek
def P04():
    W, Hh, Z = 1600, 1000, 960
    s = Sahne(W, Hh); s.ekle(arka("ap_park", W, Hh))
    # sıcaklık tabelası
    s.ekle(rect(1340, 330, 16, Z - 330, P["koyu_gri"], sw=2))
    s.ekle(rect(1190, 150, 320, 190, "#FFFFFF", rx=18, sw=4), rect(1190, 150, 320, 70, P["kirmizi"], rx=18, sw=4), rect(1192, 200, 316, 20, P["kirmizi"], sw=0.01),
           T(1350, 202, "HAVA", 46, "#FFFFFF", True, "middle"), T(1350, 305, "36 °C", 68, P["kirmizi"], True, "middle"))
    s.ekle(parca("gunes_disk", 120, 120, yukseklik=170, capa="merkez"))
    s.ekle(kisi("anne_yan_duz", 250, Z))
    s.ekle(su_kabi(930, Z - 5, 150, dolu=True))
    s.ekle(kisi("ece_yan_egilmis", 720, Z))
    s.ekle(parca("su_matarasi", 830, Z - 190, yukseklik=130, aci=70, capa="merkez"))
    s.ekle(line(880, Z - 160, 925, Z - 65, sw=8, color="#7FC4E8"))
    s.ekle(parca("kopek", 1110, Z, yukseklik=230, ayna=True))
    s.ekle(balonT(420, 40, 700, "Çok susamış, suyumu ona verelim.", 700, Z - 400, 46, "Ece"))
    kaydet(s, "P04")


# ------------------------------------------------------------------ P05 görev çizelgesi
def P05():
    W, Hh = 1600, 1000
    s = Sahne(W, Hh, zemin="#DCE6EE")
    s.ekle(rect(25, 20, W - 50, Hh - 40, "#FFFFFF", rx=12, sw=3))
    for xx in (110, W - 110): s.ekle(circle(xx, 52, 18, P["kirmizi"], sw=3))
    baslik(s, W, 115, "4-B SINIFI GÖREV ÇİZELGESİ", P["kirmizi"])
    V, X = "TIK", "CARPI"
    gw = [230, 470] + [150] * 5
    t, h = tablo(55, 160, gw, [["Ad", "Görev", "Pzt", "Salı", "Çar", "Per", "Cum"],
                                ["Kerem", "Bitkileri sulamak", V, V, V, V, V],
                                ["Ece", "Tahtayı silmek", V, X, V, X, V],
                                ["Ayşe", "Kitaplığı toplamak", V, V, X, V, V],
                                ["Yusuf", "Pencereleri açmak", X, V, V, X, X]], b=44, rh=150, sol_hiza=(1,))
    s.ekle(t)
    kaydet(s, "P05")


# ------------------------------------------------------------------ P06 serçe yuvası ve Kerem'in legoları
def P06():
    W, Hh = 1600, 1100
    s = Sahne(W, Hh, zemin="#7A4E2D")
    s.ekle(rect(25, 25, W - 50, Hh - 50, "#FBF4E4", rx=14, sw=3), line(800, 40, 800, Hh - 40, sw=4, color="#D9C9A8"))
    s.ekle(T(410, 105, "Serçenin yuvası", 52, P["koyu_turuncu"], True, "middle"), T(1190, 105, "Kerem'in legoları", 52, MAVI_Y, True, "middle"))
    fw, fh = 420, 230
    for i, yil in enumerate(("2024 baharı", "2025 baharı", "2026 baharı")):
        y = 160 + i * 300; x = 80
        ic = [rect(0, 0, fw, fh, "#E4F1FA", sw=0.01), dal(-20, 150, fw + 20), yuva(fw / 2, 150, 220)]
        g = f'<g transform="translate({x},{y})">' + "".join(ic) + "</g>"
        s.ekle(foto(x, y, fw, fh, g, f"yv{i}"))
        s.ekle(T(x + fw + 30, y + fh / 2 + 16, yil.split()[0], 48, "#5A3A1E", True))
        s.ekle(T(x + fw + 30, y + fh / 2 + 72, yil.split()[1], 44, "#5A3A1E"))
    for i, (gun, tur) in enumerate((("Pazartesi", "kale"), ("Çarşamba", "kopru"), ("Cuma", "roket"))):
        y = 160 + i * 300; x = 860
        ic = [rect(0, 0, fw, fh, "#F3EDE0", sw=0.01), rect(0, fh - 30, fw, 30, "#C9A77C", sw=0.01), legolu(fw / 2, fh - 30, tur, 0.95 if tur != "roket" else 0.8)]
        g = f'<g transform="translate({x},{y})">' + "".join(ic) + "</g>"
        s.ekle(foto(x, y, fw, fh, g, f"lg{i}"))
        s.ekle(T(x + fw + 30, y + fh / 2 + 16, gun, 44, "#5A3A1E", True))
    kaydet(s, "P06")


# ------------------------------------------------------------------ P07 Ayşe'nin duygu günlüğü
def P07():
    W, Hh = 1600, 1180
    s = Sahne(W, Hh, zemin="#E9DFCF")
    s.ekle(defter(40, 30, W - 80, Hh - 60, cizgi=170, ust=345))
    s.ekle(T(W / 2, 140, "AYŞE'NİN DUYGU GÜNLÜĞÜ", 54, P["mor"], True, "middle"))
    satir = [("Pazartesi", "mutlu", "Resmim panoya asıldı."), ("Salı", "uzgun", "Kedim hastalandı."), ("Çarşamba", "kizgin", "Biri sıramı kesti."),
             ("Perşembe", "saskin", "Dedem habersiz geldi."), ("Cuma", "mutlu", "Kedim iyileşti.")]
    for i, (gun, d, not_) in enumerate(satir):
        yy = 290 + i * 170 - 30
        s.ekle(T(120, yy + 15, gun, 46, MAVI_Y, True), yuz(520, yy, 62, d), T(630, yy + 15, not_, 48, MAVI_Y))
    kaydet(s, "P07")


# ------------------------------------------------------------------ P08 anket grafiği
def P08():
    plt, fig = cubuk(["Dürüstlük", "Yardımseverlik", "Sorumluluk", "Güler yüzlülük"], [12, 9, 6, 5],
                     ["#4A7FC1", "#5E9A4E", "#E07A3F", "#F2B544"], "Arkadaşta en çok değer verilen özellik", "Öğrenci sayısı", 14, 2,
                     figsize=(9.2, 5.6), yatay=True)
    mpl_kaydet(fig, "P08")


# ------------------------------------------------------------------ P09 laboratuvar
def P09():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_lab", W, Hh))
    p, h = pano(40, 40, 760, "ARAŞTIRMA ADIMLARI", ["1. Soru sor.", "2. Gözlem yap.", "3. Deney yap.", "4. Sonucu paylaş."], b=50, bas_renk=P["koyu_yesil"])
    s.ekle(p)
    s.ekle(masa(1180, Z, 600, 330), parca("mikroskop", 1050, Z - 330, yukseklik=210), parca("saksi_bitki", 1250, Z - 330, yukseklik=160),
           parca("saksi_bitki", 1380, Z - 330, yukseklik=140), parca("deney_tupu_spor", 1150, Z - 330, yukseklik=150))
    s.ekle(kisi("bilimci_yan_gosteren", 720, Z, ayna=True))
    s.ekle(kisi("kerem_yan_duz", 150, Z), kisi("ece_yan_duz", 360, Z))
    kaydet(s, "P09")


# ------------------------------------------------------------------ P10 koridorda düşen kitaplar
def P10():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh))
    s.ekle(rect(-5, -5, W + 10, 330, "#FFFFFF", sw=0.01, extra='opacity="0.5"'))
    s.ekle(kisi("ayse_on_uzgun", 640, Z))
    s.ekle(parca("kitap_acik", 820, Z - 10, yukseklik=70), parca("kitap_yigini", 520, Z - 5, yukseklik=90, aci=-8))
    s.ekle(kisi("yusuf_yan_egilmis", 930, Z, ayna=True))
    s.ekle(kisi("kerem_yan_kosan", 1400, Z))
    s.ekle(kisi("ece_on_gosteren", 230, Z))
    s.ekle(balonT(20, 20, 520, "Kitapların düşmüş, bak!", 230, Z - 410, 46, "Ece"))
    s.ekle(balonT(560, 20, 520, "Dur, toplamana yardım edeyim.", 930, Z - 380, 46, "Yusuf"))
    s.ekle(balonT(1100, 20, 480, "Zil çaldı, ben bahçeye koşuyorum!", 1390, Z - 410, 46, "Kerem"))
    s.ekle(etiket(640, Z - 420, "Ayşe", 46))
    kaydet(s, "P10")



# ------------------------------------------------------------------ P11 Ece'nin ninesine mektubu
def P11():
    W, Hh = 1600, 1050
    s = Sahne(W, Hh); s.ekle(masa_ust(0, 0, W, Hh))
    s.ekle(kagit(70, 50, 900, 950, "#FFFFFF", -2))
    sat = [("Sevgili Ninem,", True), ("Bugün karnemi aldım.", False), ("Çok mutluyum!", False), ("Seni çok özledim.", False),
           ("Yazın yanına geleceğim.", False)]
    g = '<g transform="rotate(-2 520 525)">'
    for i, (l, k) in enumerate(sat):
        g += T(130, 170 + i * 125, l, 52, MAVI_Y, k)
        g += line(130, 190 + i * 125, 920, 190 + i * 125, sw=2, color="#D5D9DE")
    g += T(900, 860, "Sevgiyle, Ece", 52, MAVI_Y, True, "end", True) + "</g>"
    s.ekle(g)
    s.ekle(f'<g transform="rotate(6 1290 300)">' + zarf(1060, 180, 460) + T(1180, 390, "Ninem'e", 46, YZ, True, "start", True) + "</g>")
    s.ekle(parca("kalem", 1250, 900, yukseklik=330, aci=55))
    kaydet(s, "P11")


# ------------------------------------------------------------------ P12 numaralı fotoğraf kartları
def P12():
    W, Hh = 1600, 700
    s = Sahne(W, Hh, zemin="#EEE6D6")
    fw, fh = 460, 560
    ic = [
        [parca("ap_salon", 230, fh + 20, yukseklik=fh + 40), kisi("kerem_yan_oturan", 200, fh - 20, boy=430), parca("gitar", 290, fh - 60, yukseklik=300, aci=-30)],
        [rect(0, 0, fw, fh, "#1E2A44", sw=0.01)] + [circle(40 + (i * 97) % 400, 30 + (i * 53) % 220, 5, "#FFFFFF", sw=0.01) for i in range(16)] +
        [parca("ay_dolun", 380, 90, yukseklik=110, capa="merkez"), parca("teleskop", 330, fh - 30, yukseklik=300, ayna=True), kisi("bilimci_yan_duz", 140, fh - 30, boy=470)],
        [parca("ap_sokak", 230, fh + 20, yukseklik=fh + 40), parca("yaya_gecidi", 230, fh, genislik=520), kisi("dede_beyaz_baston", 300, fh - 40, boy=470),
         kisi("ayse_yan_yuruyen", 140, fh - 40, boy=360)],
    ]
    for i, c in enumerate(ic):
        x, y = 50 + i * 520, 60
        g = f'<g transform="translate({x},{y})">' + "".join(c) + "</g>"
        s.ekle(foto(x, y, fw, fh, g, f"fk{i}"), numara(x + 50, y + 50, str(i + 1), 42))
    kaydet(s, "P12")


# ------------------------------------------------------------------ P13 Kerem'in afişi
def P13():
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh))
    s.ekle(mantar_pano(30, 30, 1180, 900))
    s.ekle(rect(90, 90, 1060, 780, "#FFFFFF", rx=10, sw=3))
    s.ekle(T(620, 165, "İNSANI İNSAN YAPAN", 52, P["kirmizi"], True, "middle"), T(620, 230, "ÖZELLİKLER", 52, P["kirmizi"], True, "middle"))
    mad = [("ampul", "Düşünür ve karar verir."), ("kalp", "Duygularını sözle anlatır."), ("elma", "Nefes alır ve beslenir."), ("boya_paleti", "Yeni şeyler tasarlar.")]
    for i, (ik, m) in enumerate(mad):
        yy = 330 + i * 135
        s.ekle(numara(160, yy, str(i + 1), 40))
        if ik == "kalp": s.ekle(kalp(260, yy, 42, P["kirmizi"]))
        else: s.ekle(parca(ik, 260, yy, yukseklik=90, capa="merkez"))
        s.ekle(T(330, yy + 17, m, 48))
    s.ekle(kisi("kerem_on_gosteren", 1400, Z))
    kaydet(s, "P13")


# ------------------------------------------------------------------ P14 ağaç projesi (karışık fotoğraflar)
def P14():
    W, Hh = 1600, 1180
    s = Sahne(W, Hh, zemin="#FBF4E4")
    pw, ph = 740, 520
    ZP = ph - 30
    ic = {
        "K": [parca("ap_okul_bahce", pw / 2, ph + 30, yukseklik=ph + 60), rect(380, ZP - 10, 160, 30, "#8A5A35", rx=12, sw=2), filiz(460, ZP, 140),
              kisi("ece_yan_egilmis", 280, ZP)],
        "L": [parca("ap_kutuphane", pw / 2, ph + 30, yukseklik=ph + 60), kisi("ece_yan_oturan", 330, ZP), parca("kitap_acik", 470, ZP - 160, yukseklik=80)],
        "M": [parca("ap_okul_bahce", pw / 2, ph + 30, yukseklik=ph + 60), parca("cinar", 470, ZP, yukseklik=430), parca("sulama_kabi", 300, ZP, yukseklik=110),
              kisi("ece_yan_duz", 200, ZP)],
        "N": [parca("ap_okul_bahce", pw / 2, ph + 30, yukseklik=ph + 60), kisi("ece_on_gosteren", 250, ZP)],
    }
    poz = {"K": (40, 40), "L": (820, 40), "M": (40, 620), "N": (820, 620)}
    for h, c in ic.items():
        x, y = poz[h]
        g = f'<g transform="translate({x},{y})">' + "".join(c) + "</g>"
        s.ekle(kirp(f"ag{h}", x, y, pw, ph, g), cerceve(x, y, pw, ph), harf_rozet(x + 55, y + 55, h, 44))
    kaydet(s, "P14")


# ------------------------------------------------------------------ P15 market fişi ve para üstü
def P15():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_market", W, Hh))
    s.ekle(parca("market_kasasi", 420, Z, yukseklik=380), kisi("esnaf_yan_duz", 200, Z))
    s.ekle(kisi("kerem_yan_duz", 760, Z, ayna=True))
    # fiş
    x, y = 930, 40
    s.ekle(rect(x + 10, y + 12, 600, 470, "#00000022", sw=0.01), rect(x, y, 600, 470, "#FFFFFF", sw=3))
    s.ekle(T(x + 300, y + 75, "FİŞ", 54, YZ, True, "middle"), line(x + 30, y + 105, x + 570, y + 105, sw=3, extra='stroke-dasharray="12 8"'))
    for i, (a, v) in enumerate((("Ekmek", "10 TL"), ("Süt", "25 TL"), ("TOPLAM", "35 TL"), ("ÖDENEN", "50 TL"))):
        yy = y + 185 + i * 82
        s.ekle(T(x + 40, yy, a, 48, kalin=i >= 2), T(x + 560, yy, v, 48, kalin=i >= 2, hiza="end"))
        if i == 1: s.ekle(line(x + 30, yy + 25, x + 570, yy + 25, sw=3))
    # Kerem'in elindeki para
    s.ekle(rect(930, 560, 600, 330, "#FFFFFF", rx=18, sw=3, extra='fill-opacity="0.95"'))
    s.ekle(T(1230, 620, "Kerem'e verilen", 46, MAVI_Y, True, "middle"), T(1230, 675, "para üstü", 46, MAVI_Y, True, "middle"))
    s.ekle(para(970, 720, "20 TL", 250), para(1250, 720, "5 TL", 250))
    kaydet(s, "P15")


# ------------------------------------------------------------------ P16 müzede bilgiyi saklama yolları
def P16():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh, zemin="#F1ECE2")
    s.ekle(zemin_kat(W, 820, "#C9B79C"))
    baslik(s, W, 90, "BİLGİYİ SAKLAMA YOLLARI", P["kahve"], 56)
    s.ekle(ok(120, 160, 1480, 160, P["kahve"], 10), T(120, 215, "Çok eski", 44, P["kahve"], True), T(1480, 215, "Bugün", 44, P["kahve"], True, "end"))
    ob = [("kil_tablet", "Kil tablet"), ("papirus", "Papirüs"), ("kitap_acik", "Basılı kitap"), ("bilgisayar", "Bilgisayar")]
    for i, (pr, ad) in enumerate(ob):
        cx = 330 + i * 360
        s.ekle(rect(cx - 140, 560, 280, 260, "#FFFFFF", sw=3), rect(cx - 160, 540, 320, 30, "#E8DCC6", sw=3))
        s.ekle(parca(pr, cx, 535, yukseklik=170 if pr != "kitap_acik" else 120))
        s.ekle(etiket(cx, 690, ad, 44, "#FFF6DD"))
    s.ekle(kisi("yusuf_yan_duz", 75, Z, boy=330))
    kaydet(s, "P16")


# ------------------------------------------------------------------ P17 "Her insan değerlidir" tartışması
def P17():
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_kutuphane", W, Hh))
    s.ekle(rect(-5, -5, W + 10, 420, "#FFFFFF", sw=0.01, extra='opacity="0.55"'))
    xs = {"kerem": 210, "ece": 610, "ayse": 1010, "yusuf": 1400}
    for k, x in xs.items(): s.ekle(kisi(f"{k}_on_duz", x, Z, boy=360))
    hy = Z - 360 - 8
    s.ekle(balonT(15, 15, 770, "Zengin olanlar daha değerlidir.", xs["kerem"], hy, 46, "Kerem"))
    s.ekle(balonT(815, 15, 770, "Yalnız başarılı olanlar değerlidir.", xs["ayse"], hy, 46, "Ayşe"))
    s.ekle(balonT(240, 250, 680, "Her insan, insan olduğu için değerlidir.", xs["ece"], hy, 46, "Ece"))
    s.ekle(balonT(950, 250, 640, "Büyükler, küçüklerden daha değerlidir.", xs["yusuf"], hy, 46, "Yusuf"))
    kaydet(s, "P17")


# ------------------------------------------------------------------ P18 Yusuf'un yüzme grafiği
def P18():
    plt, fig = cubuk(["1. hafta", "2. hafta", "3. hafta", "4. hafta"], [5, 10, 15, 25], ["#7FC4E8", "#4FA3D8", "#2F7FC1", "#1F4E8C"],
                     "Yusuf'un durmadan yüzebildiği mesafe", "Mesafe (metre)", 30, 5, birim=" m")
    mpl_kaydet(fig, "P18")


# ------------------------------------------------------------------ P19 salıncak kuralı
def P19():
    W, Hh, Z = 1600, 1000, 960
    s = Sahne(W, Hh); s.ekle(arka("ap_okul_bahce", W, Hh))
    s.ekle(salincak(1050, Z, 620, 520))
    p, h = pano(40, 40, 640, "SALINCAK KURALI", ["Herkes 5 dakika biner.", "Sonra sırasını", "arkadaşına verir."], b=48, bas_renk=P["kirmizi"])
    s.ekle(rect(340, 40 + h, 18, Z - 40 - h, P["koyu_gri"], sw=2), p)
    s.ekle(parca("kum_saati", 560, Z, yukseklik=140))
    s.ekle(kisi("ece_yan_duz", 790, Z), kisi("ayse_yan_duz", 1450, Z, ayna=True))
    s.ekle(etiket(790, Z - 440, "Ece", 46), etiket(1450, Z - 440, "Ayşe", 46))
    kaydet(s, "P19")


# ------------------------------------------------------------------ P20 pet şişelerden saksı
def P20():
    W, Hh = 1600, 900
    s = Sahne(W, Hh, zemin="#FBF4E4")
    for i, (bas, x) in enumerate((("ÖNCE", 40), ("SONRA", 820))):
        s.ekle(rect(x, 40, 740, 820, "#FFFFFF", rx=16, sw=3), rect(x, 40, 740, 90, P["turuncu"] if i == 0 else P["koyu_yesil"], rx=16, sw=3),
               rect(x + 2, 110, 736, 20, P["turuncu"] if i == 0 else P["koyu_yesil"], sw=0.01), T(x + 370, 103, bas, 52, "#FFFFFF", True, "middle"))
    # önce: çöp kutusu yanında 6 şişe
    s.ekle(rect(90, 690, 640, 20, "#C9A77C", sw=2))
    for i in range(6): s.ekle(pet_sise(140 + i * 105, 690, 220))
    s.ekle(etiket(410, 780, "6 boş pet şişe", 46, "#FFF6DD"))
    # sonra: çitte asılı saksılar + Ece
    s.ekle(rect(850, 240, 500, 16, P["kahve"], sw=2), rect(850, 470, 500, 16, P["kahve"], sw=2))
    cic = [P["kirmizi"], P["sari"], P["mor"]]
    for r in range(2):
        for c in range(3): s.ekle(sise_saksi(950 + c * 150, 255 + r * 230, 130, cic[(r + c) % 3]))
    s.ekle(kisi("ece_on_mutlu", 1420, 760, boy=430))
    s.ekle(etiket(1170, 800, "6 çiçek saksısı", 46, "#E7F4DF"))
    kaydet(s, "P20")



# ------------------------------------------------------------------ P21 sorun-çözüm tablosu
def P21():
    W, Hh = 1600, 1060
    s = Sahne(W, Hh, zemin="#E4EEF7")
    s.ekle(rect(25, 20, W - 50, Hh - 40, "#FFFFFF", rx=16, sw=3))
    baslik(s, W, 100, "İNSANLARIN BULDUĞU ÇÖZÜMLER", MAVI_Y)
    gw = [760, 760]; x0, y0 = 40, 140
    s.ekle(rect(x0, y0, 760, 100, "#FBE7A8", sw=3), rect(x0 + 760, y0, 760, 100, "#FBE7A8", sw=3),
           T(x0 + 380, y0 + 66, "Karşılaşılan sorun", 48, kalin=True, hiza="middle"), T(x0 + 1140, y0 + 66, "Bulunan çözüm", 48, kalin=True, hiza="middle"))
    sat = [("Karanlıkta göremiyoruz.", "ampul", "Ampul"), ("Uzağı iyi göremiyoruz.", "durbun", "Dürbün"),
           ("Ağır yükü taşıyamıyoruz.", "kamyon", "Kamyon"), ("Uzaktakiyle konuşamıyoruz.", "akilli_telefon", "Telefon")]
    for i, (a, pr, ad) in enumerate(sat):
        yy = y0 + 100 + i * 190
        s.ekle(rect(x0, yy, 760, 190, "#FFF6DD", sw=3), rect(x0 + 760, yy, 760, 190, "#FFFFFF", sw=3))
        s.ekle(T(x0 + 30, yy + 112, a, 46))
        s.ekle(ok(x0 + 700, yy + 95, x0 + 800, yy + 95, P["kirmizi"], 7))
        s.ekle(parca(pr, x0 + 960, yy + 95, yukseklik=140 if pr != "kamyon" else 110, capa="merkez"))
        s.ekle(T(x0 + 1110, yy + 112, ad, 50, kalin=True))
    kaydet(s, "P21")


# ------------------------------------------------------------------ P22 kavram haritası
def P22():
    W, Hh = 1600, 960
    s = Sahne(W, Hh, zemin="#F6F1FA")
    cx, cy = 800, 480
    bal = [(330, 200, "Düşünür", "ampul"), (1270, 200, "Hisseder", None), (330, 760, "Konuşur ve yazar", None), (1270, 760, "?", None)]
    for x, y, m, ik in bal:
        s.ekle(line(cx, cy, x, y, sw=7, color=P["mor"]))
    s.ekle(circle(cx, cy, 150, P["mor"], sw=4), T(cx, cy + 22, "İNSAN", 62, "#FFFFFF", True, "middle"))
    for x, y, m, ik in bal:
        if m == "?":
            s.ekle(ellipse(x, y, 230, 120, "#FFFFFF", sw=5, extra=f'style="stroke:{P["kirmizi"]}"'), T(x, y + 40, "?", 110, P["kirmizi"], True, "middle"))
            continue
        s.ekle(ellipse(x, y, 290, 125, "#FFFFFF", sw=4))
        if ik: s.ekle(parca(ik, x - 175, y, yukseklik=95, capa="merkez"))
        elif m == "Hisseder": s.ekle(kalp(x - 160, y, 42, P["kirmizi"]))
        s.ekle(T(x + (40 if ik or m == "Hisseder" else 0), y + 17, m, 48 if len(m) < 12 else 46, kalin=True, hiza="middle"))
    kaydet(s, "P22")


# ------------------------------------------------------------------ P23 kırık vazo
def P23():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_salon", W, Hh))
    s.ekle(parca("kirik_vazo", 820, Z - 5, yukseklik=130), parca("top_oyuncak", 1000, Z - 5, yukseklik=95))
    s.ekle(kisi("kerem_yan_duz", 560, Z), kisi("anne_yan_duz", 1230, Z, ayna=True), parca("alisveris_sepeti", 1390, Z, yukseklik=150))
    s.ekle(balonT(150, 40, 820, "Anne, vazoyu ben kırdım. Özür dilerim.", 560, Z - 410, 48, "Kerem"))
    kaydet(s, "P23")


# ------------------------------------------------------------------ P24 kitap kampanyası grafiği
def P24():
    plt, fig = cubuk(["1. hafta", "2. hafta", "3. hafta", "4. hafta"], [15, 20, 30, 35], ["#E07A3F"] * 4,
                     "Köy okulu için toplanan kitaplar", "Kitap sayısı", 40, 5)
    mpl_kaydet(fig, "P24")


# ------------------------------------------------------------------ P25 yüz kartları ve olay kartları
def P25():
    W, Hh = 1600, 1040
    s = Sahne(W, Hh, zemin="#FFF7E8")
    for i, d in enumerate(("mutlu", "uzgun", "kizgin")):
        cx = 280 + i * 520
        s.ekle(rect(cx - 170, 40, 340, 340, "#FFFFFF", rx=24, sw=3), yuz(cx, 210, 120, d), numara(cx - 130, 80, str(i + 1), 38))
    olay = [("a", "Takımı maçı kazandı.", "futbol_topu"), ("b", "Biri kuyrukta sırasını kesti.", "kantin_tezgah"), ("c", "Arkadaşı başka okula taşındı.", "okul_cantasi")]
    for i, (h, m, ik) in enumerate(olay):
        x = 40 + i * 520
        s.ekle(rect(x, 450, 480, 550, "#EAF4FB", rx=24, sw=3), harf_rozet(x + 55, 505, h, 40))
        s.ekle(parca(ik, x + 240, 720, yukseklik=190))
        ls = _sar(m, 16)
        for k, l in enumerate(ls): s.ekle(T(x + 240, 800 + k * 60, l, 46, hiza="middle"))
    kaydet(s, "P25")


# ------------------------------------------------------------------ P26 Ece'nin gözlem defteri
def P26():
    W, Hh = 1600, 1000
    s = Sahne(W, Hh, zemin="#E9DFCF")
    s.ekle(defter(40, 30, W - 80, Hh - 60, cizgi=1000, ust=2000))
    s.ekle(T(W / 2, 130, "ECE'NİN GÖZLEM DEFTERİ", 54, P["koyu_yesil"], True, "middle"))
    s.ekle(circle(230, 330, 100, "#FFF6DD", sw=3), parca("ari_petek", 230, 330, yukseklik=130, capa="merkez"))
    s.ekle(T(380, 290, "1. gözlem: Arılar", 48, MAVI_Y, True), T(380, 355, "Petek gözlerini her yerde", 48, MAVI_Y), T(380, 420, "hep altıgen yapıyor.", 48, MAVI_Y))
    s.ekle(line(120, 510, W - 120, 510, sw=3, color="#A9C6E8", extra='stroke-dasharray="14 10"'))
    s.ekle(yuz_kirp("kerem", 230, 700, 100))
    s.ekle(T(380, 640, "2. gözlem: Kerem", 48, MAVI_Y, True), T(380, 705, "Okul yolu kazı için kapandı.", 48, MAVI_Y),
           T(380, 770, "Haritaya bakıp yeni yol buldu.", 48, MAVI_Y))
    s.ekle(parca("harita_rulo", 1360, 850, yukseklik=130))
    kaydet(s, "P26")


# ------------------------------------------------------------------ P27 sergi panosu
def P27():
    W, Hh = 1600, 1200
    s = Sahne(W, Hh, zemin="#EEE6D6")
    s.ekle(mantar_pano(20, 20, W - 40, Hh - 40))
    s.ekle(rect(440, 95, 720, 90, "#FFFFFF", rx=12, sw=3))
    baslik(s, W, 160, "İNSAN OLMAK SERGİMİZ", P["kirmizi"], 50)
    fw, fh = 640, 330
    ic = [
        [parca("ap_salon", fw / 2, fh + 30, yukseklik=fh + 60), parca("tuval_sovale", 400, fh - 10, yukseklik=280), kisi("ece_yan_duz", 220, fh - 10, boy=300)],
        [parca("ap_kutuphane", fw / 2, fh + 30, yukseklik=fh + 60), kisi("kerem_yan_oturan", 300, fh - 10, boy=300), parca("kitap_acik", 420, fh - 120, yukseklik=60)],
        [parca("ap_yatak_oda", fw / 2, fh + 30, yukseklik=fh + 60), kisi("yusuf_yan_uyuyan", 330, fh - 40, boy=300)],
        [parca("ap_park", fw / 2, fh + 30, yukseklik=fh + 60), kisi("ayse_yan_egilmis", 250, fh - 10, boy=300), parca("kedi", 420, fh - 10, yukseklik=120, ayna=True),
         su_kabi(360, fh - 10, 70)],
    ]
    alt = ["Yaratıcılık", "Öğrenme", "Düşünme", "Merhamet"]
    poz = [(130, 240), (830, 240), (130, 720), (830, 720)]
    for i, ((x, y), c) in enumerate(zip(poz, ic)):
        g = f'<g transform="translate({x},{y})">' + "".join(c) + "</g>"
        s.ekle(foto(x, y, fw, fh, g, f"sr{i}"), numara(x + 40, y + 40, str(i + 1), 36))
        s.ekle(etiket(x + fw / 2, y + fh + 60, alt[i], 46, "#FFF6DD"))
    kaydet(s, "P27")


# ------------------------------------------------------------------ P28 mahalle imecesi duyurusu
def P28():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_sokak", W, Hh))
    p, h = pano(560, 40, 760, "MAHALLE İMECESİ", ["Cumartesi saat 10.00", "Parkımızı birlikte", "temizliyoruz!", "Eldiven ve torba getirin."], b=48, bas_renk=P["koyu_yesil"], zemin="#FFFBEF")
    s.ekle(rect(700, 40 + h, 18, Z - 40 - h, P["koyu_gri"], sw=2), rect(1160, 40 + h, 18, Z - 40 - h, P["koyu_gri"], sw=2), p)
    s.ekle(kisi("dede_yan_duz", 180, Z), kisi("kerem_yan_duz", 400, Z), parca("cop_torbasi", 520, Z, yukseklik=120))
    s.ekle(kisi("anne_yan_duz", 1400, Z, ayna=True), kisi("ece_yan_duz", 1210, Z, ayna=True), parca("eldiven", 1080, Z, yukseklik=70))
    kaydet(s, "P28")


# ------------------------------------------------------------------ P29 yeni arkadaşa yardım önerileri
def P29():
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_okul_bahce", W, Hh))
    s.ekle(rect(-5, -5, W + 10, 420, "#FFFFFF", sw=0.01, extra='opacity="0.55"'))
    xs = {"ece": 210, "kerem": 610, "ayse": 1010, "yusuf": 1400}
    for k, x in xs.items(): s.ekle(kisi(f"{k}_on_duz", x, Z, boy=360))
    hy = Z - 360 - 8
    s.ekle(balonT(15, 15, 770, "Okulu ona resimlerle tanıtalım.", xs["ece"], hy, 46, "Ece"))
    s.ekle(balonT(815, 15, 770, "Teneffüste onu oyuna çağıralım.", xs["ayse"], hy, 46, "Ayşe"))
    s.ekle(balonT(240, 250, 640, "Bizi anlamıyor, hiç uğraşmayalım.", xs["kerem"], hy, 46, "Kerem"))
    s.ekle(balonT(950, 250, 640, "Ona her gün yeni kelimeler öğretelim.", xs["yusuf"], hy, 46, "Yusuf"))
    kaydet(s, "P29")


# ------------------------------------------------------------------ P30 merak kutusu grafiği
def P30():
    plt, fig = cubuk(["Uzay", "Hayvanlar", "İnsan\nvücudu", "Dinozorlar"], [9, 7, 5, 3], ["#1F4E8C", "#5E9A4E", "#E98FA0", "#C8A65A"],
                     "Merak kutusuna atılan sorular", "Soru sayısı", 10, 2)
    mpl_kaydet(fig, "P30")


# ------------------------------------------------------------------ P31 kedi kulübesi planı
def P31():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh, zemin="#F3E9D8")
    s.ekle(zemin_kat(W, Z - 60, "#C9A77C"))
    x, y, w, h = 40, 40, 860, 780
    s.ekle(kulube_plan(x, y, w, h))
    s.ekle(T(x + w / 2, y + 85, "KEDİ KULÜBESİ PLANI", 52, P["kirmizi"], True, "middle"))
    bx, by, bw, bh = 250, 330, 400, 300
    s.ekle(poly([(bx - 30, by), (bx + bw / 2, by - 130), (bx + bw + 30, by)], "#F2B544", sw=4), rect(bx, by, bw, bh, "#F7DFA8", sw=4))
    s.ekle(path(f"M{bx+140},{by+bh} L{bx+140},{by+170} Q{bx+200},{by+110} {bx+260},{by+170} L{bx+260},{by+bh} Z", "#8A5A35", sw=3))
    s.ekle(line(bx, by + bh + 50, bx + bw, by + bh + 50, sw=4, color=MAVI_Y), T(bx + bw / 2, by + bh + 110, "40 cm", 48, MAVI_Y, True, "middle"))
    s.ekle(line(bx + bw + 60, by - 130, bx + bw + 60, by + bh, sw=4, color=MAVI_Y), T(bx + bw + 80, by + 100, "60 cm", 48, MAVI_Y, True))
    s.ekle(T(bx + 200, by + 80, "Kapı: 15 cm", 44, P["kirmizi"], True, "middle"))
    s.ekle(parca("tahta_blok", 1010, Z, yukseklik=110), kisi("yusuf_yan_duz", 1130, Z, ayna=True), kisi("kerem_yan_gosteren" if "kerem_yan_gosteren" in D else "kerem_on_gosteren", 1330, Z),
           parca("kedi", 1500, Z, yukseklik=150, ayna=True))
    kaydet(s, "P31")



# ================================================================== OYSS GÖRSELLERİ
# ------------------------------------------------------------------ P32 insan-kedi-arı tablosu
def P32():
    W, Hh = 1600, 1000
    s = Sahne(W, Hh, zemin="#FFF1E0")
    s.ekle(rect(20, 20, W - 40, Hh - 40, "#FFFFFF", rx=18, sw=3))
    baslik(s, W, 100, "KİM NE YAPABİLİR?", P["koyu_turuncu"])
    x0, y0 = 50, 140; gw = [690, 270, 270, 270]
    s.ekle(rect(x0, y0, gw[0], 220, "#FBE7A8", sw=3))
    xx = x0 + gw[0]
    for ad, yaz in (("ayse", "İnsan"), ("kedi", "Kedi"), ("ari", "Arı")):
        s.ekle(rect(xx, y0, 270, 220, "#FBE7A8", sw=3))
        if ad == "ayse": s.ekle(yuz_kirp("ayse", xx + 135, y0 + 82, 62))
        elif ad == "kedi": s.ekle(circle(xx + 135, y0 + 82, 62, "#FFFFFF", sw=3), parca("kedi", xx + 135, y0 + 82, yukseklik=95, capa="merkez"))
        else: s.ekle(circle(xx + 135, y0 + 82, 62, "#FFFFFF", sw=3), parca("ari_cicek", xx + 135, y0 + 82, yukseklik=100, capa="merkez"))
        s.ekle(T(xx + 135, y0 + 196, yaz, 46, kalin=True, hiza="middle")); xx += 270
    V, X = "TIK", "CARPI"
    t, h = tablo(x0, y0 + 220, gw, [["Beslenir.", V, V, V], ["Uyur ve dinlenir.", V, V, V],
                                      ["Resim yapar.", V, X, X], ["Kural koyar ve uyar.", V, X, X]], b=46, rh=140, bas=False, sol_hiza=(0,))
    s.ekle(t)
    kaydet(s, "P32")


# ------------------------------------------------------------------ P33 apartman merdiveninde komşu
def P33():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh, zemin="#F2E6D3")
    s.ekle(rect(0, 0, W, Z, "#F2E6D3", sw=0.01), zemin_kat(W, Z, "#B9A58A"))
    # merdiven (sağa doğru yükselen)
    for i in range(7):
        s.ekle(rect(700 + i * 110, Z - (i + 1) * 60, W, 60, "#D9C9A8", sw=3))
    s.ekle(line(700, Z - 160, 1500, Z - 580, sw=10, color=P["kahve"]))
    s.ekle(kapi(1450, Z - 420, 380, acik=False), etiket(1450, Z - 840, "Daire 5", 46))
    s.ekle(kisi("nine_yan_yuruyen", 860, Z - 120), parca("alisveris_sepeti", 960, Z - 120, yukseklik=150), parca("cop_torbasi", 760, Z - 60, yukseklik=110))
    s.ekle(kisi("yusuf_yan_duz", 330, Z))
    s.ekle(balonT(560, 30, 640, "Of, bu poşetler çok ağır!", 860, Z - 640, 48, "Komşu Nermin Teyze"))
    kaydet(s, "P33")


# ------------------------------------------------------------------ P34 Kerem'in okuduğu kitaplar grafiği
def P34():
    plt, fig = cubuk(["1. hafta", "2. hafta", "3. hafta", "4. hafta"], [1, 2, 2, 4], ["#8A6BB8"] * 4,
                     "Kerem'in bir ayda okuduğu kitaplar", "Kitap sayısı", 5, 1)
    mpl_kaydet(fig, "P34")


# ------------------------------------------------------------------ P35 park önce/sonra
def P35():
    W, Hh = 1600, 800
    s = Sahne(W, Hh, zemin="#FBF4E4")
    pw, ph = 740, 560
    ZP = ph - 30
    cop_ = []
    for i, (x, y) in enumerate(((120, ZP - 10), (260, ZP - 30), (420, ZP), (560, ZP - 20), (330, ZP - 60), (640, ZP - 5), (200, ZP - 70))):
        cop_.append(cop(x, y, i % 3, 1.6))
    ic = [[parca("ap_park", pw / 2, ph + 30, yukseklik=ph + 60)] + cop_,
          [parca("ap_park", pw / 2, ph + 30, yukseklik=ph + 60), kisi("kerem_yan_duz", 200, ZP, boy=300), kisi("ayse_yan_duz", 360, ZP, boy=300),
           parca("cop_torbasi", 520, ZP, yukseklik=110), parca("cop_torbasi", 600, ZP, yukseklik=110), parca("cop_torbasi", 680, ZP, yukseklik=110)]]
    for i, (c, saat) in enumerate(zip(ic, ("Cumartesi 09.00", "Cumartesi 12.00"))):
        x, y = 40 + i * 780, 40
        g = f'<g transform="translate({x},{y})">' + "".join(c) + "</g>"
        s.ekle(kirp(f"pk{i}", x, y, pw, ph, g), cerceve(x, y, pw, ph))
        s.ekle(etiket(x + pw / 2, y + ph + 70, saat, 48, "#FFF6DD"))
    s.ekle(etiket(1190, 110, "Toplanan çöp: 12 torba", 46, "#FFFFFF", P["koyu_yesil"]))
    kaydet(s, "P35")


# ------------------------------------------------------------------ P36 teşekkür kartı
def P36():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_okul_bahce", W, Hh))
    x, y, w, h = 40, 40, 1000, 900
    s.ekle(rect(x + 10, y + 12, w, h, "#00000022", rx=16, sw=0.01), rect(x, y, w, h, "#FFF4F4", rx=16, sw=4))
    for cx in (110, 970): s.ekle(kalp(cx, 110, 40, P["kirmizi"]))
    s.ekle(T(x + w / 2, y + 110, "TEŞEKKÜR KARTI", 56, P["kirmizi"], True, "middle"))
    sat = ["Sevgili Hasan Amca,", "Okulumuzu her sabah", "tertemiz yaptığın için", "sana çok teşekkür ederiz.", "Seni çok seviyoruz!"]
    for i, l in enumerate(sat): s.ekle(T(x + 70, y + 240 + i * 105, l, 50, MAVI_Y, i == 0))
    s.ekle(T(x + w - 60, y + h - 60, "4-A sınıfı", 50, MAVI_Y, True, "end", True))
    s.ekle(kisi("hizmetli_yan_duz", 1320, Z, ayna=True), parca("supurge_cocuk", 1480, Z, yukseklik=300))
    kaydet(s, "P36")


# ------------------------------------------------------------------ P37 okul bahçesinde yalnız kalan Ayşe
def P37():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_okul_bahce", W, Hh))
    s.ekle(kisi("kerem_yan_kosan", 980, Z - 40, boy=330), kisi("yusuf_yan_kosan", 1300, Z - 40, boy=330, ayna=True), kisi("ece_on_ziplayan", 1480, Z - 40, boy=330),
           parca("futbol_topu", 1140, Z - 60, yukseklik=70))
    s.ekle(kisi("ayse_yan_oturan", 360, Z - 20))
    s.ekle(dusunce(40, 40, 620, "Burada kimseyi tanımıyorum.", 330, Z - 400, 48))
    s.ekle(etiket(620, Z - 300, "Ayşe", 46))
    kaydet(s, "P37")


# ------------------------------------------------------------------ P38 arıların ve insanların yaptıkları
def P38():
    W, Hh = 1600, 1000
    s = Sahne(W, Hh, zemin="#FBF4E4")
    s.ekle(rect(25, 25, 560, 950, "#FFF6DD", rx=16, sw=3), rect(615, 25, 960, 950, "#EAF4FB", rx=16, sw=3))
    s.ekle(T(305, 105, "Arıların yaptığı", 50, P["koyu_turuncu"], True, "middle"), T(1095, 105, "İnsanların yaptığı", 50, MAVI_Y, True, "middle"))
    for i, ad in enumerate(("Ormanda", "Bahçede", "Kovanda")):
        yy = 290 + i * 250
        s.ekle(parca("ari_petek", 210, yy, yukseklik=170, capa="merkez"), T(330, yy + 17, ad, 46, kalin=True))
    for i, (pr, ad) in enumerate((("koy_evi", "Köy evi"), ("apartman", "Apartman"), ("kamp_cadiri", "Çadır"))):
        cx = 790 + i * 305
        s.ekle(parca(pr, cx, 640, yukseklik={"koy_evi": 230, "apartman": 340, "kamp_cadiri": 190}[pr]))
        s.ekle(etiket(cx, 720, ad, 44, "#FFFFFF"))
    s.ekle(etiket(305, 920, "Hep altıgen göz", 46, "#FFFFFF", P["koyu_turuncu"]), etiket(1095, 920, "Farklı biçimler", 46, "#FFFFFF", MAVI_Y))
    kaydet(s, "P38")


# ------------------------------------------------------------------ P39 sınıf kuralı oylaması
def P39():
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh, zemin="#DCE6EE")
    s.ekle(rect(25, 20, 1140, 960, "#FFFFFF", rx=12, sw=3))
    s.ekle(T(595, 110, "KURAL ÖNERİLERİ OYLAMASI", 50, P["kirmizi"], True, "middle"))
    t, h = tablo(50, 160, [800, 290], [["Öneri", "Oy sayısı"], ["Söz alarak konuşalım.", "14"], ["Sınıfı temiz tutalım.", "9"],
                                         ["Kantine sırayla gidelim.", "6"], ["Önce gelen istediğini seçsin.", "1"]], b=46, rh=150, sol_hiza=(0,), kalin_ilk=False)
    s.ekle(t)
    s.ekle(oy_sandigi(1380, 600, 260), kisi("ogrt_k_yan_duz", 1390, Z, boy=440, ayna=True))
    kaydet(s, "P39")


# ------------------------------------------------------------------ P40 haberleşme zaman şeridi
def P40():
    W, Hh = 1600, 900
    s = Sahne(W, Hh, zemin="#F6F1FA")
    baslik(s, W, 90, "AİLEMİZDE HABERLEŞME", P["mor"])
    s.ekle(ok(80, 470, 1520, 470, P["mor"], 10))
    kis = [("dede", "Dedem · 1975", "Mektup"), ("anne", "Annem · 1998", "Ev telefonu"), ("yusuf", "Ben · 2026", "Görüntülü konuşma")]
    for i, (ad, yaz, ara) in enumerate(kis):
        cx = 280 + i * 520
        if ad == "yusuf": s.ekle(yuz_kirp("yusuf", cx, 300, 100))
        else: s.ekle(yetiskin_yuz(ad, cx, 300, 100))
        s.ekle(circle(cx, 470, 18, P["mor"], sw=3), T(cx, 175, yaz, 46, kalin=True, hiza="middle"))
        s.ekle(rect(cx - 245, 540, 490, 320, "#FFFFFF", rx=18, sw=3))
        if i == 0: s.ekle(zarf(cx - 130, 580, 260))
        elif i == 1: s.ekle(telefon_ev(cx - 90, 580, 180))
        else: s.ekle(parca("akilli_telefon", cx, 650, yukseklik=150, capa="merkez"))
        if i == 2: s.ekle(T(cx, 790, "Görüntülü", 46, kalin=True, hiza="middle"), T(cx, 845, "konuşma", 46, kalin=True, hiza="middle"))
        else: s.ekle(T(cx, 820, ara, 46, kalin=True, hiza="middle"))
    kaydet(s, "P40")


# ================================================================== ÇALIŞTIR
if __name__ == "__main__":
    import inspect
    fns = [v for k, v in sorted(globals().items()) if k.startswith("P") and k[1:].isdigit() and inspect.isfunction(v)]
    sec = set(sys.argv[1:])
    for fn in fns:
        if not sec or fn.__name__ in sec: fn()
