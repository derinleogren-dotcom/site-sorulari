"""Y.4.1.3 Haklarına kendi yaşamından örnekler verir · yeni görseller (19.12.2026).
Karma yol: kütüphane parçaları (kadro, arka plan) + kod. Etiket, tablo, balon yazıları kodla görselin içine yazılır (DejaVu Sans).
Her görsel sette yalnız BİR soruda kullanılır (test + OYSS). Çıktı: 1600 px RGB PNG (sıkıştırma sonra ortak betikle).
En küçük yazı 1600 px tuvalde 44 px (2400 px'te ≈ 66 px).
Çalıştırma: python3 -I pilot_sahneler.py [P01 P02 ...]"""
import sys, os, math, html
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
from _ihvd import *  # noqa  (ilk + din4 nesneleri)
from ev_esya import yetiskin_yuz
from ilk_ek import sandalyede, saksi_bitki, foto_sahne, foto, karart, yatak, merdiven, rampa, tugla_yigini, zaman_seridi, masa_on
from kart2 import _sar
from vektorkit.nesne import masa_ust, mantar_pano, raptiye
from _din4 import masa, tabak, besik, kase
from vektorkit.parcalar import kirp

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.1.3"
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
    sar = int((w - 80) / (b * 0.6))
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
    im.save(yol, optimize=True)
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
    im.save(yol, optimize=True)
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


# ------------------------------------------------------------------ ek yardımcılar (Y.4.1.3)
def kapi_kod(x, zy, w=230, h=470, renk="#B98B5E"):
    o = rect(x - 14, zy - h - 14, w + 28, h + 14, "#8A6A4A", rx=4, sw=3) + rect(x, zy - h, w, h, renk, rx=4, sw=3)
    o += rect(x + 30, zy - h + 40, w - 60, h * 0.35, "#A97C50", rx=6, sw=2.5) + rect(x + 30, zy - h * 0.5, w - 60, h * 0.38, "#A97C50", rx=6, sw=2.5)
    return o + circle(x + w - 34, zy - h * 0.48, 12, P["sari"], sw=3)


def cetele(x, y, n, k=34, h=70, renk="#FFFFFF"):
    o = ""
    for g in range(0, n, 5):
        m = min(5, n - g); x0 = x + (g // 5) * (k * 5 + 40)
        for i in range(min(m, 4)):
            o += line(x0 + i * k, y, x0 + i * k, y + h, sw=7, color=renk)
        if m == 5:
            o += line(x0 - 14, y + h * 0.8, x0 + 3 * k + 14, y + h * 0.15, sw=7, color=renk)
    return o


def yesil_tahta(x, y, w, h):
    return rect(x - 16, y - 16, w + 32, h + 32, P["kahve"], rx=10, sw=3) + rect(x, y, w, h, "#2F5D4A", rx=4, sw=3)


def T2(x, y, t, b=46, renk=YZ, kalin=False, hiza="start"):
    return T(x, y, t, b, renk, kalin, hiza)


def yapiskan(x, y, w, h, renk, satirlar, b=46, aci=0, kalin_ilk=True):
    o = f'<g transform="rotate({aci} {f(x + w / 2)} {f(y + h / 2)})">' + rect(x + 8, y + 10, w, h, "#00000022", rx=4, sw=0.01) + rect(x, y, w, h, renk, rx=4, sw=3)
    o += rect(x + w / 2 - 60, y - 14, 120, 34, "#FFFFFF99", sw=0.01)
    n = len(satirlar); y0 = y + h / 2 - (n - 1) * b * 0.65 + b * 0.36
    for i, l in enumerate(satirlar):
        o += T(x + w / 2, y0 + i * b * 1.3, l, b, P["lacivert"] if (i == 0 and kalin_ilk) else YZ, i == 0 and kalin_ilk, "middle")
    return o + "</g>"


def kutu_yazi(x, y, w, h, satirlar, b=46, dolgu="#FFFFFF", kalin=False, renk=YZ, rx=18):
    o = rect(x, y, w, h, dolgu, rx=rx, sw=3)
    n = len(satirlar); y0 = y + h / 2 - (n - 1) * b * 0.62 + b * 0.36
    for i, l in enumerate(satirlar):
        o += T(x + w / 2, y0 + i * b * 1.24, l, b, renk, kalin, "middle")
    return o


# ================================================================== TEST GÖRSELLERİ
def P01():  # Kerem'in haftalık programı (buzdolabında)
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_mutfak", W, Hh), soluk(W, Hh, 0.45))
    s.ekle(kagit(30, 30, 1100, 920, "#FFFFFF"))
    s.ekle(T(580, 112, "KEREM'İN HAFTASI", 58, P["koyu_turuncu"], True, "middle"))
    t, h = tablo(60, 150, [300, 770], [["Gün", "Okuldan sonra"], ["Pazartesi", "Yüzme kursu"], ["Salı", "Diş doktoru kontrolü"],
                                       ["Çarşamba", "Halk kütüphanesi"], ["Perşembe", "Parkta top oyunu"], ["Cuma", "Dedemlerde akşam yemeği"]],
                 b=48, rh=128, hiza={1: "sol"})
    s.ekle(t, kisi("kerem_on_gosteren", 1370, Z))
    kaydet(s, "P01")


def P02():  # Ece'nin uyku süreleri (sütun grafiği)
    plt = mpl()
    fig, ax = plt.subplots(figsize=(8, 5.2))
    gun = ["Pzt", "Salı", "Çrş", "Prş", "Cuma", "Cmt", "Pazar"]; v = [10, 9, 10, 11, 8, 11, 10]
    ax.bar(gun, v, 0.6, color="#7FA7D9", edgecolor="#3A3A3A", linewidth=1.5)
    ax.set_ylim(0, 12); ax.set_yticks(range(0, 13, 1))
    ax.set_ylabel("Uyku süresi (saat)")
    ax.set_title("Ece'nin bir haftalık uyku süreleri", pad=12)
    ax.grid(axis="y", color="#D5D9DE"); ax.set_axisbelow(True)
    mpl_kaydet(fig, "P02")


def P03():  # dört çocuk, dört örnek
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh), soluk(W, Hh, 0.35))
    kim = [("ece_on_duz", "Ece", "Hastalanınca doktora gidiyorum."), ("kerem_on_duz", "Kerem", "Her gün okula gidip ders dinliyorum."),
           ("ayse_on_duz", "Ayşe", "Her ay yeni bir tablet almak benim hakkım."), ("yusuf_on_duz", "Yusuf", "Teneffüste arkadaşlarımla oynuyorum.")]
    for i, (ad, isim, soz) in enumerate(kim):
        cx = 200 + i * 400
        s.ekle(kisi(ad, cx, Z, boy=380))
        s.ekle(balonT(cx - 190, 20, 380, soz, cx, Z - 400, 44, isim))
    kaydet(s, "P03")


def P04():  # anne kapıyı çalıyor
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_yatak_oda", W, Hh))
    s.ekle(masa(430, Z, 480, 250))
    s.ekle(kisi("ayse_yan_oturan", 330, Z - 10))
    s.ekle(rect(560, Z - 300, 230, 50, "#C0504D", rx=6, sw=3), rect(570, Z - 345, 210, 48, "#E8A0A0", rx=6, sw=3))
    s.ekle(etiket(675, Z - 400, "GÜNLÜĞÜM", 44, dolgu="#FFF3B0"))
    # kapı aralığı + anne
    s.ekle(rect(1080, Z - 600, 300, 600, "#8A6A4A", rx=4, sw=3), rect(1100, Z - 580, 260, 580, "#5E4A3A", sw=3))
    s.ekle(kisi("anne_yan_duz", 1230, Z, ayna=True))
    s.ekle(poly([(1360, Z - 580), (1470, Z - 620), (1470, Z + 10), (1360, Z)], "#B98B5E", sw=3), circle(1450, Z - 290, 11, P["sari"], sw=3))
    s.ekle(T(950, Z - 450, "TAK TAK", 50, P["kahve"], True, "middle"))
    s.ekle(balonT(880, 20, 700, "Ayşe, kapıyı çaldım. Odana girebilir miyim?", 1200, Z - 560, 46, "Annesi"))
    s.ekle(balonT(20, 20, 640, "Bir dakika anne, geliyorum!", 330, Z - 400, 46, "Ayşe"))
    kaydet(s, "P04")


def P05():  # sınıf başkanlığı seçimi çetelesi
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh), soluk(W, Hh, 0.3))
    s.ekle(yesil_tahta(40, 40, 1130, 720))
    s.ekle(T(605, 125, "SINIF BAŞKANLIĞI SEÇİMİ", 56, "#FFFFFF", True, "middle"))
    for i, (ad, n) in enumerate([("Ece", 10), ("Yusuf", 8), ("Kerem", 6), ("Ayşe", 4)]):
        y = 205 + i * 135
        s.ekle(T(90, y + 62, ad, 56, "#FFF3B0", True), cetele(330, y, n, 36, 80))
    s.ekle(masa(1160, Z, 380, 200), oy_sandigi(1260, Z - 200, 210), kisi("ogrt_k_yan_duz", 1080, Z, ayna=True))
    kaydet(s, "P05")


def P06():  # Yusuf'un aşı kartı
    W, Hh = 1600, 1050
    s = Sahne(W, Hh); s.ekle(masa_ust(-10, -10, W + 20, Hh + 20))
    x, y, w, h = 50, 40, 1500, 970
    s.ekle(rect(x + 12, y + 14, w, h, "#00000033", rx=30, sw=0.01), rect(x, y, w, h, "#EAF4FB", rx=30, sw=4))
    s.ekle(path(f"M{x+30},{y} H{x+w-30} A30,30 0 0 1 {x+w},{y+30} V{y+120} H{x} V{y+30} A30,30 0 0 1 {x+30},{y} Z", P["mavi"], sw=4))
    s.ekle(T(x + w / 2, y + 85, "AŞI KARTI", 64, "#FFFFFF", True, "middle"))
    s.ekle(foto("yusuf", x + 40, y + 160, 200, 230))
    s.ekle(T(x + 280, y + 215, "Adı Soyadı: Yusuf Demir", 50, YZ, True), T(x + 280, y + 290, "Doğum tarihi: 10.05.2017", 48),
           T(x + 280, y + 360, "Kan grubu: A Rh+", 48))
    t, _ = tablo(x + 40, y + 430, [360, 520, 540], [["Aşı", "Yapılacağı zaman", "Durum"], ["Hepatit B", "Doğumda", "TIK"],
                                                     ["KKK", "1 yaşında", "TIK"], ["Suçiçeği", "1 yaşında", "TIK"],
                                                     ["DaBT-İPA", "4 yaşında", "TIK"], ["Td", "13 yaşında", "Sırası gelmedi"]], b=46, rh=86)
    s.ekle(t)
    kaydet(s, "P06")


def P07():  # Ece'nin cumartesi albümü
    W, Hh = 1600, 1180
    s = Sahne(W, Hh, zemin="#F3E6D3")
    s.ekle(rect(20, 20, W - 40, Hh - 40, "#FFF9EC", rx=16, sw=4))
    s.ekle(T(800, 100, "ECE'NİN CUMARTESİ GÜNÜ", 58, P["kahve"], True, "middle"))
    fw, fh = 620, 470; ih = fh * 0.8 - fw * 0.05
    iw = fw * 0.9
    def ic1():
        return [rect(-5, -5, iw + 10, ih + 10, "#FBF3E4", sw=0.01), rect(-5, ih - 60, iw + 10, 80, P["ahsap"], sw=0.01),
                parca("yemek_sofrasi", iw * 0.62, ih - 30, yukseklik=170), kisi("ece_yan_oturan", iw * 0.25, ih - 20, boy=300),
                kisi("anne_yan_oturan", iw * 0.9, ih - 20, boy=380, ayna=True)]
    def ic2():
        return [parca("ap_kutuphane", iw / 2, ih + 20, yukseklik=ih + 40), kisi("ece_yan_duz", iw * 0.3, ih - 5, boy=300),
                parca("kitap_acik", iw * 0.62, ih - 140, yukseklik=90)]
    def ic3():
        return [parca("ap_park", iw / 2, ih + 20, yukseklik=ih + 40), kisi("ece_yan_yuruyen", iw * 0.3, ih - 5, boy=300),
                kisi("ayse_yan_duz", iw * 0.72, ih - 5, boy=300, ayna=True), parca("ip_atlama", iw * 0.5, ih - 10, yukseklik=110)]
    def ic4():
        o = [rect(-5, -5, iw + 10, ih + 10, "#26335C", sw=0.01), rect(iw * 0.6, 30, 180, 150, "#3E5590", sw=3),
             circle(iw * 0.6 + 120, 90, 34, "#FFF3B0", sw=0.01), circle(iw * 0.6 + 105, 80, 30, "#3E5590", sw=0.01)]
        o += [yatak(60, ih - 10, 420, "#E98FA0"), circle(150, ih - 160, 46, P["ten"], sw=3),
              path(f"M104,{ih-170} Q150,{ih-235} 196,{ih-170} Z", P["sac_kahve"], sw=2),
              path(f"M132,{ih-158} q8,6 16,0 M158,{ih-158} q8,6 16,0", "none", sw=3)]
        o += [T(330, ih - 230, "Z", 56, "#FFFFFF", True), T(380, ih - 280, "Z", 64, "#FFFFFF", True)]
        return o
    pos = [(110, 170, ic1(), "1  ·  Saat 09.00", -1.5), (870, 170, ic2(), "2  ·  Saat 11.00", 1.2),
           (110, 670, ic3(), "3  ·  Saat 15.00", 1), (870, 670, ic4(), "4  ·  Saat 21.30", -1)]
    for x, y, ic, yaz, a in pos:
        s.ekle(foto_sahne(x, y, fw, fh, ic, a))
        s.ekle(T(x + fw / 2, y + fh - 26, yaz, 46, YZ, True, "middle"))
    kaydet(s, "P07")


def P08():  # okul meclisi duyurusu
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_okul_bahce", W, Hh), soluk(W, Hh, 0.3))
    s.ekle(mantar_pano(30, 30, 1080, 800), line(200, 830, 200, Z, sw=14, color=P["kahve"]), line(940, 830, 940, Z, sw=14, color=P["kahve"]))
    s.ekle(rect(80, 75, 980, 710, "#FFFFFF", rx=10, sw=3), rect(80, 75, 980, 120, P["kirmizi"], rx=10, sw=3), raptiye(110, 95), raptiye(1030, 95))
    s.ekle(T(570, 155, "OKUL MECLİSİ SEÇİMİ", 60, "#FFFFFF", True, "middle"))
    sat = ["Her sınıftan bir temsilci seçilecektir.", "Aday olmak isteyen öğrenciler", "adlarını 15 Ekim'e kadar", "sınıf öğretmenine versin.",
           "Oylama günü: 22 Ekim, 3. ders", "Her öğrenci bir oy kullanır."]
    for i, l in enumerate(sat):
        s.ekle(T(120, 280 + i * 85, l, 48, P["lacivert"] if i in (4, 5) else YZ, i == 4))
    s.ekle(kisi("kerem_yan_duz", 1260, Z, ayna=True), kisi("ece_yan_duz", 1460, Z, ayna=True))
    kaydet(s, "P08")


def P09():  # Ayşe'nin bir günü (daire grafiği)
    plt = mpl()
    import math
    fig, ax = plt.subplots(figsize=(8.4, 5.2))
    ad = ["Uyku", "Okul", "Oyun", "Yemek", "Ödev"]; v = [10, 7, 3, 2, 2]
    renk = ["#7FA7D9", "#F2C14E", "#8CC084", "#E98F6F", "#C4A5DE"]
    w, _ = ax.pie(v, colors=renk, startangle=90, counterclock=False, radius=1.0, center=(0, 0),
                  wedgeprops=dict(edgecolor="#3A3A3A", linewidth=1.5))
    for wd, n in zip(w, v):
        m = math.radians((wd.theta1 + wd.theta2) / 2)
        ax.text(0.68 * math.cos(m), 0.68 * math.sin(m), str(n), ha="center", va="center", fontsize=20, fontweight="bold")
    ax.legend(w, [f"{a}: {n} saat" for a, n in zip(ad, v)], loc="center left", bbox_to_anchor=(1.0, 0.5), frameon=False, fontsize=19)
    ax.set_title("Ayşe'nin bir günü (24 saat)", pad=10)
    ax.set_aspect("equal")
    mpl_kaydet(fig, "P09")


def P10():  # sınıf kuralları toplantısı
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh), soluk(W, Hh, 0.25))
    s.ekle(yesil_tahta(50, 280, 820, 380))
    s.ekle(T(460, 360, "SINIF KURALLARIMIZ", 54, "#FFFFFF", True, "middle"))
    s.ekle(T(90, 455, "1. Söz alarak konuşalım.", 48, "#FFF3B0"), T(90, 535, "2. Eşyalarımızı paylaşalım.", 48, "#FFF3B0"),
           T(90, 615, "3. Sınıfımızı temiz tutalım.", 48, "#FFF3B0"))
    s.ekle(kisi("ogrt_k_yan_gosteren", 960, Z))
    s.ekle(kisi("kerem_on_gosteren", 1200, Z), kisi("ayse_yan_duz", 1360, Z, ayna=True), kisi("yusuf_yan_duz", 1520, Z, ayna=True))
    s.ekle(balonT(560, 20, 1020, "Kurallarımızı birlikte yazalım. Önerisi olan herkes söylesin.", 960, Z - 560, 46, "Öğretmen"))
    kaydet(s, "P10")


def P11():  # parkta kırık salıncak
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_park", W, Hh))
    # salıncak çerçevesi
    s.ekle(line(620, Z, 720, 420, sw=16, color=P["kirmizi"]), line(820, Z, 720, 420, sw=16, color=P["kirmizi"]),
           line(1220, Z, 1320, 420, sw=16, color=P["kirmizi"]), line(1420, Z, 1320, 420, sw=16, color=P["kirmizi"]),
           line(700, 420, 1340, 420, sw=18, color=P["koyu_gri"]))
    s.ekle(line(850, 425, 850, 790, sw=5), line(980, 425, 980, 790, sw=5), rect(830, 785, 170, 26, P["sari"], rx=6, sw=3))
    s.ekle(line(1090, 425, 1090, 600, sw=5), line(1200, 425, 1200, 800, sw=5), poly([(1080, 880), (1230, 830), (1240, 856), (1090, 906)], P["sari"], sw=3))
    for x, y in [(700, 930), (760, 950), (1150, 940), (1290, 955), (930, 960)]:
        s.ekle(poly([(x, y), (x + 26, y - 18), (x + 40, y + 6)], "#BFE3F2", sw=2.5))
    # şerit
    for i in range(14):
        s.ekle(rect(560 + i * 70, 640, 70, 30, P["kirmizi"] if i % 2 == 0 else "#FFFFFF", sw=1.5))
    p, h = pano(30, 30, 640, "DİKKAT!", ["Salıncak ve kaydırak", "kırıktır.", "Kullanmayınız.", "Belediye Park Birimi"], b=46,
                bas_renk=P["kirmizi"], zemin="#FFFDF0", renkler={3: P["lacivert"]}, kalinlar=(3,))
    s.ekle(p, line(350, 30 + h, 350, Z, sw=12, color=P["koyu_gri"]))
    s.ekle(kisi("kerem_yan_duz", 120, Z), kisi("yusuf_yan_duz", 470, Z))
    kaydet(s, "P11")


def P12():  # dilekçe: yaya geçidi
    W, Hh, Z = 1600, 1060, 1045
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh), soluk(W, Hh, 0.45))
    s.ekle(kagit(30, 25, 1150, 1010, "#FFFEF6", -0.8))
    s.ekle('<g transform="rotate(-0.8 605 530)">')
    s.ekle(T(605, 110, "BELEDİYE BAŞKANLIĞINA", 54, YZ, True, "middle"))
    sat = ["Okulumuzun önündeki caddede yaya", "geçidi ve trafik ışığı yoktur. Her sabah", "karşıya geçerken arabalar çok hızlı",
           "geçiyor ve çok korkuyoruz. Okul önüne", "yaya geçidi ve trafik ışığı yapılmasını", "saygılarımızla rica ederiz."]
    for i, l in enumerate(sat):
        s.ekle(T(80, 210 + i * 78, l, 48, MAVI_Y))
    s.ekle(T(80, 750, "Tarih: 6 Kasım 2026", 46, MAVI_Y))
    s.ekle(T(1110, 850, "4-B Sınıfı Öğrencileri", 50, MAVI_Y, True, "end", True))
    s.ekle(T(1110, 930, "(28 imza)", 46, MAVI_Y, False, "end"))
    s.ekle("</g>", kisi("ece_on_gosteren", 1380, Z))
    kaydet(s, "P12")


def P13():  # yoklama listesi
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh), soluk(W, Hh, 0.3))
    s.ekle(kagit(30, 250, 700, 590, "#FFFFFF", -1))
    s.ekle('<g transform="rotate(-1 380 545)">', T(380, 340, "4-A YOKLAMA LİSTESİ", 48, P["kirmizi"], True, "middle"))
    for i, l in enumerate(["1. Ece Yılmaz", "2. Kerem Aydın", "3. Ayse Kaya", "4. Yusuf Demir"]):
        s.ekle(T(80, 450 + i * 100, l, 52, YZ), line(80, 470 + i * 100, 680, 470 + i * 100, sw=2, color="#BFD3EA"))
    s.ekle("</g>")
    s.ekle(kisi("ogrt_e_yan_duz", 900, Z), kisi("ayse_yan_duz", 1350, Z, ayna=True), kisi("kerem_yan_duz", 1520, Z, ayna=True))
    s.ekle(balonT(560, 20, 460, "Ayse Kaya?", 900, Z - 560, 50, "Öğretmen"))
    s.ekle(balonT(1050, 20, 530, "Öğretmenim, benim adım Ayşe.", 1350, Z - 400, 46, "Ayşe"))
    kaydet(s, "P13")


def P14():  # futbol seçmeleri duyurusu
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_okul_bahce", W, Hh), soluk(W, Hh, 0.25))
    s.ekle(mantar_pano(30, 30, 1060, 820), line(200, 850, 200, Z, sw=14, color=P["kahve"]), line(920, 850, 920, Z, sw=14, color=P["kahve"]))
    s.ekle(rect(80, 75, 960, 730, "#FFFFFF", rx=10, sw=3), rect(80, 75, 960, 120, P["koyu_yesil"], rx=10, sw=3), raptiye(110, 95), raptiye(1010, 95))
    s.ekle(T(560, 155, "FUTBOL TAKIMI SEÇMELERİ", 54, "#FFFFFF", True, "middle"))
    sat = [("Gün: Cuma, 7. ders", 0), ("Yer: Okul spor salonu", 0), ("Spor ayakkabınızı getiriniz.", 0),
           ("Yalnız erkek öğrenciler", 1), ("katılabilir.", 1), ("Beden Eğitimi Öğretmeni", 2)]
    for i, (l, k) in enumerate(sat):
        s.ekle(T(120, 285 + i * 88, l, 50, P["lacivert"] if k == 2 else YZ, k == 2))
    s.ekle(parca("futbol_topu", 960, 780, yukseklik=130))
    s.ekle(kisi("ece_yan_duz", 1230, Z, ayna=True), kisi("ayse_yan_duz", 1440, Z, ayna=True))
    kaydet(s, "P14")


def P15():  # Kerem'in kütüphane gidişleri (sütun grafiği)
    plt = mpl()
    fig, ax = plt.subplots(figsize=(8, 5.2))
    ay = ["Eylül", "Ekim", "Kasım", "Aralık"]; v = [2, 6, 7, 4]
    ax.bar(ay, v, 0.55, color="#8CC084", edgecolor="#3A3A3A", linewidth=1.5)
    ax.set_ylim(0, 8); ax.set_yticks(range(0, 9))
    ax.set_ylabel("Gidiş sayısı")
    ax.set_title("Kerem'in halk kütüphanesine gidişleri", pad=12)
    ax.grid(axis="y", color="#BFC5CC"); ax.set_axisbelow(True)
    mpl_kaydet(fig, "P15")


def P16():  # hak mı istek mi kartları
    W, Hh = 1600, 1060
    s = Sahne(W, Hh, zemin="#E8EEF3")
    s.ekle(mantar_pano(20, 20, 1560, 1020))
    s.ekle(rect(470, 55, 660, 100, P["lacivert"], rx=14, sw=3), T(800, 122, "HAK MI, İSTEK Mİ?", 54, "#FFFFFF", True, "middle"))
    kart = [["Temiz suya", "ulaşmak"], ["Markalı ayakkabı", "almak"], ["Okula gitmek"], ["Doktorda", "muayene olmak"],
            ["Her gün", "dondurma yemek"], ["Güvenli bir evde", "yaşamak"]]
    renk = ["#FFF3B0", "#CDEBD3", "#D6E6FA", "#FAD4D4", "#E7DAF5", "#FFE0C2"]
    for i, k in enumerate(kart):
        x = 80 + (i % 3) * 490; y = 200 + (i // 3) * 400
        a = [-1.5, 1, -1, 1.2, -1.2, 1.5][i]
        s.ekle(f'<g transform="rotate({a} {x + 220} {y + 170})">' + rect(x + 8, y + 10, 440, 340, "#00000022", rx=8, sw=0.01)
               + rect(x, y, 440, 340, renk[i], rx=8, sw=3) + raptiye(x + 220, y + 24)
               + circle(x + 60, y + 70, 40, P["koyu_turuncu"], sw=3) + T(x + 60, y + 88, str(i + 1), 50, "#FFFFFF", True, "middle")
               + "".join(T(x + 220, y + 190 + j * 66 - (len(k) - 1) * 33, l, 48, YZ, False, "middle") for j, l in enumerate(k)) + "</g>")
    kaydet(s, "P16")


def P17():  # gece tablet
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_yatak_oda", W, Hh), karart(W, Hh, 0.45))
    s.ekle(masa(620, Z, 680, 250))
    s.ekle(kisi("kerem_yan_oturan", 480, Z - 10))
    s.ekle(poly([(590, Z - 262), (680, Z - 262), (690, Z - 370), (600, Z - 370)], "#222222", sw=3), poly([(602, Z - 272), (672, Z - 272), (680, Z - 360), (610, Z - 360)], "#9FD8FF", sw=0.01))
    s.ekle(rect(740, Z - 385, 190, 120, "#222222", rx=14, sw=3), T(835, Z - 305, "22.30", 54, "#FF5A4F", True, "middle"))
    s.ekle(kagit(30, 40, 480, 240, "#FFF3B0", -2), T(270, 140, "Yarın okul:", 48, YZ, True, "middle"), T(270, 215, "Saat 08.30", 52, P["kirmizi"], True, "middle"))
    s.ekle(kisi("anne_yan_duz", 1400, Z, ayna=True))
    s.ekle(balonT(760, 30, 820, "Kerem, saat çok geç oldu. Hâlâ uyumadın mı?", 1380, Z - 560, 46, "Annesi"))
    kaydet(s, "P17")


def P18():  # Kerem'in oyun çizelgesi
    W, Hh, Z = 1600, 1060, 1045
    s = Sahne(W, Hh); s.ekle(arka("ap_park", W, Hh), soluk(W, Hh, 0.45))
    s.ekle(kagit(30, 25, 1080, 1010, "#FFFFFF"))
    s.ekle(T(570, 105, "KEREM'İN OYUN ÇİZELGESİ", 54, P["koyu_yesil"], True, "middle"))
    rows = [["Gün", "Oyun süresi"], ["Pazartesi", "30 dakika"], ["Salı", "40 dakika"], ["Çarşamba", "30 dakika"], ["Perşembe", "40 dakika"],
            ["Cuma", "60 dakika"], ["Cumartesi", "120 dakika"], ["Pazar", "90 dakika"]]
    t, h = tablo(70, 145, [440, 560], rows, b=48, rh=108, renk_hucre={(6, 0): "#E3F1DA", (7, 0): "#E3F1DA", (6, 1): "#F1F8EC", (7, 1): "#F1F8EC"})
    s.ekle(t, kisi("kerem_on_duz", 1290, Z), parca("futbol_topu", 1470, Z - 5, yukseklik=120))
    kaydet(s, "P18")


def P19():  # sınıf kuralları taslağı
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh), soluk(W, Hh, 0.35))
    s.ekle(kagit(25, 30, 1270, 880, "#FFFDF0", -0.6))
    s.ekle('<g transform="rotate(-0.6 660 470)">', T(660, 140, "SINIF KURALLARI TASLAĞI", 58, P["mavi"], True, "middle"))
    kur = ["1. Söz alarak konuşuruz.", "2. Teneffüste sınıfı havalandırırız.", "3. Ödevini yapmayan teneffüse çıkmaz.", "4. Arkadaşımızın eşyasını izinsiz almayız."]
    for i, t in enumerate(kur):
        s.ekle(rect(60, 220 + i * 165, 1200, 135, ["#FFE3A3", "#CDEBD3", "#D6E6FA", "#FAD4D4"][i], rx=22, sw=3), T(90, 303 + i * 165, t, 47, YZ))
    s.ekle("</g>", kisi("yusuf_on_gosteren", 1460, Z))
    kaydet(s, "P19")


def P20():  # hak-sorumluluk tablosu (tahta)
    W, Hh = 1600, 1000
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh), soluk(W, Hh, 0.3))
    s.ekle(rect(20, 20, 1560, 960, "#FFFFFF", rx=14, sw=4))
    s.ekle(T(800, 100, "HAKKIM VE SORUMLULUĞUM", 56, P["lacivert"], True, "middle"))
    rows = [["Öğrenci", "Hakkım", "Sorumluluğum"], ["Ece", "Okula gitmek", "Derse hazırlıklı\ngelmek"],
            ["Kerem", "Parkta oynamak", "Parktaki oyuncakları\nkırmamak"], ["Ayşe", "Kütüphaneden\nkitap almak", "Kitabı zamanında\ngeri vermek"],
            ["Yusuf", "İlacımı zamanında\niçmek", "Hastalanınca\ndoktora gitmek"]]
    t, h = tablo(50, 150, [280, 590, 590], rows, b=46, rh=160)
    s.ekle(t)
    kaydet(s, "P20")


def P21():  # okul girişi: haziran / eylül
    W, Hh = 1600, 900
    def giris(rampa_var):
        LW, LH, ZY = 760, 700, 650
        o = dis_mekan(LW, LH, ZY)
        o += [rect(30, 90, 700, ZY - 90, "#F2D7A6", sw=3), rect(30, 60, 700, 50, "#C8664A", sw=3)]
        for xx in (70, 590):
            o += [rect(xx, 160, 100, 110, "#BFE3F2", sw=3)]
        o += [rect(260, 300, 170, ZY - 120 - 300, "#8A5A3C", sw=3), rect(200, ZY - 120, 320, 20, "#A9AFB6", sw=3)]
        for i in range(4):
            o += [rect(200 - (4 - i) * 35, ZY - 100 + i * 25, 320 + (4 - i) * 35 - (0 if rampa_var else 0), 25, "#BFC5CC", sw=2.5)]
        if rampa_var:
            o += [poly([(520, ZY - 120), (760, ZY - 5), (760, ZY), (520, ZY)], "#7FA7D9", sw=3),
                  line(520, ZY - 190, 760, ZY - 75, sw=7, color=P["koyu_gri"]), line(520, ZY - 190, 520, ZY - 120, sw=6, color=P["koyu_gri"]),
                  line(640, ZY - 132, 640, ZY - 62, sw=6, color=P["koyu_gri"])]
            o += [sandalyede("ayse", 690, ZY - 10, boy=250, ayna=True)]
        return o
    s = Sahne(W, Hh)
    for i, (ad, r) in enumerate([("HAZİRAN", False), ("EYLÜL", True)]):
        x = 20 + i * 800
        s.ekle(kirp(f"gr{i}", x, 20, 760, 700, f'<g transform="translate({x},20)">' + "".join(giris(r)) + "</g>"), rect(x, 20, 760, 700, "none", sw=4))
        s.ekle(rect(x, 740, 760, 130, "#FFF6DD", rx=16, sw=3), T(x + 380, 825, ad, 60, P["kahve"], True, "middle"))
    kaydet(s, "P21")


def P22():  # kavram haritası: Kerem'in hakları
    W, Hh = 1600, 1100
    s = Sahne(W, Hh, zemin="#FFFFFF")
    s.ekle(ellipse(800, 120, 400, 90, "#F2C14E", sw=4), T(800, 140, "KEREM'İN HAKLARI", 56, YZ, True, "middle"))
    dal = [("EVDE", "#4F9AD8", [["Ailemle akşam", "yemeği yemek"], ["Kendi odamda", "dinlenmek"]]),
           ("OKULDA", "#5E9A4E", [["Derse katılıp", "soru sormak"], ["Sınıf başkanını", "seçmek"]]),
           ("MAHALLEDE", "#D2483F", [["Parkta", "bisiklete binmek"], ["Matematik", "sınavına girmek"]])]
    for i, (ad, r, ornek) in enumerate(dal):
        cx = 280 + i * 520
        s.ekle(line(800, 210, cx, 300, sw=5), rect(cx - 200, 300, 400, 100, r, rx=20, sw=3), T(cx, 368, ad, 52, "#FFFFFF", True, "middle"))
        for j, o in enumerate(ornek):
            y = 480 + j * 300
            s.ekle(line(cx, 400 if j == 0 else 480 + 220, cx, y, sw=4), kutu_yazi(cx - 240, y, 480, 220, o, 46, "#FFFFFF"))
    kaydet(s, "P22")


def P23():  # aile sağlığı merkezi: ekran + fiş
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_hastane", W, Hh), soluk(W, Hh, 0.3))
    s.ekle(rect(40, 40, 900, 520, "#1E2A3A", rx=16, sw=4), rect(60, 60, 860, 480, "#22374F", rx=8, sw=2))
    s.ekle(T(490, 140, "Dr. Selin Ak · 3 No'lu Oda", 48, "#FFFFFF", True, "middle"), line(90, 170, 890, 170, sw=3, color="#7FA7D9"))
    s.ekle(T(490, 245, "SIRADAKİ HASTALAR", 50, "#F2C14E", True, "middle"))
    for i, n in enumerate(["25", "26", "27", "28"]):
        s.ekle(rect(105 + i * 200, 300, 170, 150, "#FFFFFF" if i == 0 else "#DCE8F5", rx=14, sw=3), T(190 + i * 200, 405, n, 78, YZ, True, "middle"))
    s.ekle(T(100, 505, "↑ Şimdi çağrılan", 44, "#FFFFFF", False))
    s.ekle(kisi("baba_yan_duz", 1120, Z), kisi("kerem_yan_duz", 1320, Z))
    s.ekle(rect(1240, 140, 320, 300, "#FFFFFF", rx=8, sw=3), T(1400, 215, "SIRA FİŞİ", 48, P["kirmizi"], True, "middle"),
           T(1400, 345, "27", 110, YZ, True, "middle"), T(1400, 410, "Saat 10.42", 44, YZ, False, "middle"), line(1330, 440, 1340, Z - 330, sw=3, color=P["gri"]))
    kaydet(s, "P23")


def P24():  # kütüphanede gürültü
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_kutuphane", W, Hh))
    s.ekle(rect(560, 40, 600, 140, "#FFFFFF", rx=14, sw=4), T(860, 100, "LÜTFEN", 46, P["kirmizi"], True, "middle"), T(860, 158, "SESSİZ OLALIM", 52, P["kirmizi"], True, "middle"))
    s.ekle(masa(1020, Z, 300, 230), kisi("ayse_yan_oturan", 1260, Z, ayna=True), parca("kitap_acik", 1040, Z - 232, yukseklik=80))
    s.ekle(kisi("yusuf_yan_duz", 560, Z, ayna=True), kisi("kerem_yan_duz", 260, Z))
    s.ekle(balonT(20, 220, 640, "YUSUF! BAK, BU KİTAPTA DİNOZOR VAR!", 300, Z - 400, 46, "Kerem"))
    s.ekle(balonT(1020, 220, 560, "Çok gürültü var, okuyamıyorum.", 1200, Z - 380, 46, "Ayşe"))
    kaydet(s, "P24")


def P25():  # yemekhane menüsü
    W, Hh, Z = 1600, 1060, 1045
    s = Sahne(W, Hh); s.ekle(arka("ap_mutfak", W, Hh), soluk(W, Hh, 0.45))
    s.ekle(kagit(25, 25, 1200, 1010, "#FFFFFF"))
    s.ekle(T(625, 105, "OKUL YEMEKHANESİ · HAFTALIK MENÜ", 50, P["koyu_turuncu"], True, "middle"))
    rows = [["Gün", "Yemek"], ["Pazartesi", "Mercimek çorbası, pilav"], ["Salı", "Tavuk sote, bulgur pilavı"],
            ["Çarşamba", "Kuru fasulye, ayran"], ["Perşembe", "Sebze yemeği, yoğurt"], ["Cuma", "Köfte, salata, meyve"]]
    t, h = tablo(60, 140, [320, 810], rows, b=46, rh=104, hiza={1: "sol"})
    s.ekle(t)
    s.ekle(rect(60, 800, 1130, 200, "#E3F1DA", rx=16, sw=3), T(90, 870, "NOT: Çölyak hastası öğrencilerimize", 46, P["koyu_yesil"], True),
           T(90, 940, "her gün glutensiz yemek hazırlanır.", 46, P["koyu_yesil"], True))
    s.ekle(kisi("yusuf_on_duz", 1420, Z))
    kaydet(s, "P25")


def P26():  # Ece'nin bir günü (zaman şeridi)
    W, Hh = 1600, 900
    s = Sahne(W, Hh, zemin="#FFF9EC")
    s.ekle(T(800, 90, "ECE'NİN BİR GÜNÜ", 58, P["kahve"], True, "middle"))
    Y = 470
    s.ekle(ok(40, Y, 1570, Y, P["koyu_gri"], 10))
    ev = [(220, "07.30", "Kahvaltı", "yemek_sofrasi"), (600, "08.30", "Okulda ders", "okul_cantasi"),
          (980, "16.00", "Parkta oyun", "top_oyuncak"), (1360, "21.00", "Uyku", None)]
    for x, saat_, olay, prc in ev:
        s.ekle(circle(x, Y, 24, P["kirmizi"], sw=4), rect(x - 170, 170, 340, 250, "#FFFFFF", rx=20, sw=3))
        if prc: s.ekle(parca(prc, x, 400, yukseklik=200))
        else:
            s.ekle(rect(x - 150, 190, 300, 210, "#26335C", rx=14, sw=0.01), circle(x + 70, 250, 40, "#FFF3B0", sw=0.01), circle(x + 52, 238, 36, "#26335C", sw=0.01))
            s.ekle(yatak(x - 130, 395, 220, "#E98FA0"), T(x - 60, 280, "Z", 52, "#FFFFFF", True), T(x - 15, 240, "Z", 60, "#FFFFFF", True))
        s.ekle(line(x, Y + 26, x, 560, sw=3, color=P["gri"]), rect(x - 175, 560, 350, 190, "#FFFFFF", rx=16, sw=3))
        s.ekle(T(x, 630, saat_, 56, P["koyu_turuncu"], True, "middle"), T(x, 705, olay, 46, YZ, False, "middle"))
    s.ekle(yuz_kirp("ece", 300, 80, 62))
    kaydet(s, "P26")


def P27():  # gazete haberi: hasat
    W, Hh = 1600, 1060
    s = Sahne(W, Hh, zemin="#D9D2C3")
    s.ekle(rect(40, 25, 1520, 1010, "#FBF8F0", rx=6, sw=3))
    s.ekle(T(800, 120, "KARADENİZ HABER", 80, YZ, True, "middle"), line(80, 155, 1520, 155, sw=5), T(80, 210, "12 Ekim 2026", 44, "#555555"))
    s.ekle(T(80, 300, "Hasat yüzünden derslere", 62, P["kirmizi"], True), T(80, 372, "katılamadılar", 62, P["kirmizi"], True), line(80, 405, 1520, 405, sw=3))
    fw, fh = 640, 540
    ic = [parca("ap_orman", fw / 2, fh + 40, yukseklik=fh + 80), parca("sepet", 200, fh - 40, yukseklik=130), parca("sepet", 330, fh - 30, yukseklik=110),
          kisi("ciftci_yan_duz", 520, fh - 20, boy=420, ayna=True)]
    s.ekle(rect(70, 435, fw + 20, fh + 20, "#FFFFFF", sw=3), kirp("hs", 80, 445, fw, fh, '<g transform="translate(80,445)">' + "".join(ic) + "</g>"))
    for i, l in enumerate(["Bazı aileler fındık", "toplamak için 10 yaşındaki", "çocuklarını da bahçeye", "götürdü. Sabah 7'den", "akşam 6'ya kadar çalışan",
                           "çocuklar, okullar açılsa", "da derslere katılamadı.", "Öğretmenler aileleri", "ziyaret etti."]):
        s.ekle(T(770, 470 + i * 62, l, 46))
    kaydet(s, "P27")


def P28():  # kitap ödünç grafiği
    plt = mpl()
    fig, ax = plt.subplots(figsize=(8, 5.2))
    ay = ["Eylül", "Ekim", "Kasım", "Aralık"]; v = [12, 14, 30, 34]
    ax.plot(ay, v, marker="o", markersize=12, linewidth=3.5, color="#D2483F")
    for x, y in zip(ay, v): ax.text(x, y + 1.6, str(y), ha="center", fontsize=19, fontweight="bold")
    ax.set_ylim(0, 40); ax.set_yticks(range(0, 41, 5)); ax.set_ylabel("Ödünç alınan kitap sayısı")
    ax.annotate("Sınıfa kitap\nköşesi açıldı", xy=(1.5, 22), xytext=(0.15, 30), fontsize=18, fontweight="bold", color="#1F4E8C",
                arrowprops=dict(arrowstyle="->", lw=2.5, color="#1F4E8C"))
    ax.axvline(1.5, color="#1F4E8C", ls="--", lw=2)
    ax.set_title("4-A sınıfının ödünç aldığı kitaplar", pad=12)
    ax.grid(axis="y", color="#D5D9DE"); ax.set_axisbelow(True)
    mpl_kaydet(fig, "P28")


def P29():  # gezi oylaması
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh), soluk(W, Hh, 0.3))
    s.ekle(yesil_tahta(40, 300, 860, 470))
    s.ekle(T(470, 380, "SINIF GEZİSİ OYLAMASI", 52, "#FFFFFF", True, "middle"))
    for i, (ad, n) in enumerate([("Bilim merkezi", 12), ("Müze", 8), ("Hayvanat bahçesi", 6)]):
        y = 470 + i * 100
        s.ekle(T(80, y, ad, 48, "#FFF3B0", True), T(840, y, f"{n} oy", 50, "#FFFFFF", True, "end"))
    s.ekle(kisi("ogrt_e_yan_duz", 1010, Z), kisi("kerem_yan_duz", 1300, Z, ayna=True), kisi("ece_yan_duz", 1490, Z, ayna=True))
    s.ekle(balonT(780, 20, 800, "Ben müzeye gitmek istiyordum. Geziye gelmeyeceğim!", 1300, Z - 400, 46, "Kerem"))
    kaydet(s, "P29")


def P30():  # Kerem'in yeni evinin krokisi
    W, Hh = 1600, 1060
    s = Sahne(W, Hh, zemin="#FFFFFF")
    s.ekle(T(800, 80, "KEREM'İN YENİ EVİ", 58, P["lacivert"], True, "middle"))
    X, Y = 50, 130
    oda = [(0, 0, 560, 420, "SALON", "#FDF1DC"), (560, 0, 420, 420, "MUTFAK", "#E7F3E2"), (980, 0, 520, 420, "BALKON", "#E3F0FA"),
           (0, 420, 460, 440, "BANYO", "#E6F2F6"), (460, 420, 500, 440, "KEREM'İN ODASI", "#FDE7EA"), (960, 420, 540, 440, "ANNE-BABA ODASI", "#F1EAF8")]
    for x, y, w, h, ad, r in oda:
        s.ekle(rect(X + x, Y + y, w, h, r, sw=7))
    # eşyalar
    s.ekle(rect(X + 60, Y + 280, 300, 90, "#E98F6F", rx=20, sw=3), rect(X + 400, Y + 230, 110, 140, P["ahsap"], rx=6, sw=3))  # kanepe, tv ünitesi
    s.ekle(rect(X + 600, Y + 250, 200, 120, P["ahsap"], rx=10, sw=3), circle(X + 640, Y + 230, 18, P["gri"], sw=2), circle(X + 760, Y + 230, 18, P["gri"], sw=2),
           rect(X + 880, Y + 60, 80, 300, "#BFC5CC", sw=3))  # masa, tezgâh
    s.ekle(parca("saksi_bitki", X + 1300, Y + 380, yukseklik=150), rect(X + 1040, Y + 250, 160, 100, "#9CCB78", rx=10, sw=3))
    s.ekle(rect(X + 40, Y + 700, 180, 120, "#FFFFFF", rx=40, sw=3), circle(X + 380, Y + 760, 46, "#FFFFFF", sw=3))  # küvet, lavabo
    s.ekle(rect(X + 500, Y + 640, 160, 190, P["acik_mavi"], rx=10, sw=3), rect(X + 520, Y + 650, 120, 40, "#FFFFFF", rx=10, sw=2),
           rect(X + 780, Y + 700, 150, 130, P["ahsap"], sw=3))  # yatak, çalışma masası
    s.ekle(rect(X + 1060, Y + 620, 280, 210, "#C4A5DE", rx=10, sw=3), rect(X + 1080, Y + 630, 100, 40, "#FFFFFF", rx=10, sw=2), rect(X + 1220, Y + 630, 100, 40, "#FFFFFF", rx=10, sw=2))
    # kapılar (boşluk)
    for x1, y1, x2, y2 in [(X + 200, Y + 420, X + 300, Y + 420), (X + 600, Y + 420, X + 700, Y + 420), (X + 1100, Y + 420, X + 1200, Y + 420),
                           (X + 560, Y + 120, X + 560, Y + 220), (X + 980, Y + 120, X + 980, Y + 220)]:
        s.ekle(line(x1, y1, x2, y2, sw=12, color="#FFFFFF"))
    for x, y, w, h, ad, r in oda:
        s.ekle(etiket(X + x + w / 2, Y + y + 60, ad, 46, dolgu="#FFFFFF"))
    kaydet(s, "P30")


def P31():  # Ece'nin mektubu
    W, Hh = 1600, 1060
    s = Sahne(W, Hh); s.ekle(masa_ust(-10, -10, W + 20, Hh + 20))
    s.ekle(kagit(60, 30, 1100, 1000, "#FFFEF6", -1))
    s.ekle('<g transform="rotate(-1 610 530)">')
    for i in range(10): s.ekle(line(100, 200 + i * 84, 1120, 200 + i * 84, sw=2, color="#BFD3EA"))
    sat = ["Sevgili dedeciğim,", "Bu hafta okulda kesirleri öğrendim.", "Salı günü dişim ağrıdı; annemle", "diş doktoruna gittim. Cumartesi",
           "parkta Ayşe'yle ip atladık. Sınıf", "başkanlığı seçiminde Kerem'e oy", "verdim. Seni çok özledim."]
    for i, l in enumerate(sat):
        s.ekle(T(110, 185 + i * 84, l, 50, MAVI_Y, i == 0))
    s.ekle(T(1100, 900, "Torunun Ece", 54, MAVI_Y, True, "end", True), "</g>")
    s.ekle(parca("mektup", 1370, 520, yukseklik=260), parca("kalem", 1380, 960, yukseklik=300))
    kaydet(s, "P31")


def P32():  # Ayşe'nin kontrol listesi
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_yatak_oda", W, Hh), soluk(W, Hh, 0.45))
    s.ekle(kagit(30, 25, 1150, 950, "#FFFFFF", 0.6))
    s.ekle(T(605, 110, "BUGÜN NELER YAPTIM?", 58, P["mor"], True, "middle"))
    rows = [["Yaptıklarım", "Durum"], ["Kahvaltı yaptım.", "TIK"], ["Okulda ders dinledim.", "TIK"], ["Teneffüste oynadım.", "TIK"],
            ["Kütüphaneden kitap aldım.", "CARPI"], ["10 saat uyudum.", "TIK"]]
    t, h = tablo(70, 150, [800, 270], rows, b=48, rh=130, hiza={0: "sol"}, kalin_ilk=False)
    s.ekle(t, kisi("ayse_on_gosteren", 1390, Z))
    kaydet(s, "P32")


def P33():  # bisiklet izinsiz alındı
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(arka("ap_sokak", W, Hh))
    s.ekle(parca("bisiklet", 1000, Z, yukseklik=300), kisi("yusuf_yan_duz", 1260, Z, ayna=True))
    s.ekle(kisi("kerem_yan_duz", 420, Z), kisi("ece_yan_duz", 200, Z))
    s.ekle(balonT(20, 20, 760, "Bisikletimi bana sormadan aldın!", 440, Z - 400, 48, "Kerem"))
    s.ekle(balonT(860, 20, 720, "Biraz bineceğim, sonra veririm.", 1260, Z - 400, 48, "Yusuf"))
    kaydet(s, "P33")


# ================================================================== OYSS GÖRSELLERİ
def P34():  # Kerem'in hafta sonu planı (yapışkan notlar)
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_mutfak", W, Hh), soluk(W, Hh, 0.35))
    s.ekle(rect(40, 30, 1120, 940, "#EEF2F5", rx=24, sw=4), T(600, 115, "KEREM'İN HAFTA SONU PLANI", 54, P["lacivert"], True, "middle"))
    notlar = [(80, 180, "#FFF3B0", ["Cumartesi 10.00", "Yüzme kursu"], -2), (610, 180, "#CDEBD3", ["Cumartesi 14.00", "Dedemi ziyaret"], 1.5),
              (80, 560, "#D6E6FA", ["Pazar 11.00", "Kütüphanede", "masal saati"], 1.5), (610, 560, "#FAD4D4", ["Pazar 16.00", "Parkta bisiklet"], -1.5)]
    for x, y, r, sat, a in notlar:
        s.ekle(yapiskan(x, y, 490, 340, r, sat, 48, a))
    s.ekle(kisi("kerem_yan_duz", 1380, Z, ayna=True))
    kaydet(s, "P34")


def P35():  # okul bahçesi: kantin, revir, kütüphane
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_okul_bahce", W, Hh))
    for x, ad, r in [(230, "KANTİN", P["koyu_turuncu"]), (800, "REVİR", P["kirmizi"]), (1370, "KÜTÜPHANE", P["mavi"])]:
        s.ekle(rect(x - 200, 40, 400, 100, r, rx=14, sw=3), T(x, 108, ad, 54, "#FFFFFF", True, "middle"), line(x, 140, x, 230, sw=6, color=P["koyu_gri"]))
    s.ekle(parca("kantin_tezgah", 230, 720, yukseklik=300), parca("sut_bardak", 150, 560, yukseklik=90))
    s.ekle(kisi("doktor_yan_gosteren", 700, Z), kisi("yusuf_yan_duz", 900, Z, ayna=True))
    s.ekle(parca("kitap_yigini", 1250, Z - 10, yukseklik=150), kisi("ayse_yan_oturan", 1450, Z, ayna=True))
    s.ekle(kisi("ece_yan_yuruyen", 330, Z), kisi("kerem_yan_duz", 1080, Z), parca("top_oyuncak", 1160, Z - 5, yukseklik=90))
    kaydet(s, "P35")


def P36():  # okul dışı etkinlikler grafiği
    plt = mpl()
    fig, ax = plt.subplots(figsize=(8.4, 5.2))
    ad = ["Spor\nkulübü", "Halk\nkütüphanesi", "Müzik\nkursu", "Parkta\noyun"]; v = [8, 6, 5, 9]
    ax.bar(ad, v, 0.55, color=["#E98F6F", "#7FA7D9", "#C4A5DE", "#8CC084"], edgecolor="#3A3A3A", linewidth=1.5)
    ax.set_ylim(0, 10); ax.set_yticks(range(0, 11))
    ax.set_ylabel("Öğrenci sayısı")
    ax.set_title("4-A sınıfının okul dışı etkinlikleri", pad=12)
    ax.grid(axis="y", color="#BFC5CC"); ax.set_axisbelow(True)
    mpl_kaydet(fig, "P36")


def P37():  # seçim tutanağı
    W, Hh = 1600, 1000
    s = Sahne(W, Hh); s.ekle(masa_ust(-10, -10, W + 20, Hh + 20))
    s.ekle(kagit(40, 30, 1100, 940, "#FFFFFF", -0.6))
    s.ekle('<g transform="rotate(-0.6 590 500)">', T(590, 120, "4-B SINIFI BAŞKANLIK SEÇİMİ", 52, P["kirmizi"], True, "middle"),
           T(590, 190, "SONUÇ TUTANAĞI", 50, P["kirmizi"], True, "middle"))
    s.ekle(T(100, 290, "Sınıf mevcudu: 30 öğrenci", 50, YZ, True), T(100, 370, "Oy kullanan: 27 öğrenci", 50, YZ, True))
    t, _ = tablo(100, 430, [560, 400], [["Aday", "Aldığı oy"], ["Ece", "12"], ["Yusuf", "9"], ["Ayşe", "6"]], b=50, rh=110)
    s.ekle(t, T(1040, 920, "Sandık görevlileri", 46, MAVI_Y, True, "end", True), "</g>")
    s.ekle(oy_sandigi(1260, 700, 280), oy_pusulasi(1380, 820, 200))
    kaydet(s, "P37")


def P38():  # Kerem'in odası: kapı yazısı
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_salon", W, Hh), soluk(W, Hh, 0.2))
    s.ekle(kapi_kod(620, Z, 300, 620))
    s.ekle(kagit(640, 450, 260, 180, "#FFF3B0"), T(770, 510, "Lütfen", 44, YZ, True, "middle"), T(770, 565, "kapıyı", 44, YZ, True, "middle"), T(770, 615, "çalın.", 44, YZ, True, "middle"))
    s.ekle(rect(640, 380, 260, 56, "#4F9AD8", rx=10, sw=3), T(770, 422, "KEREM", 46, "#FFFFFF", True, "middle"))
    s.ekle(kisi("kerem_yan_duz", 420, Z), kisi("baba_yan_duz", 1220, Z, ayna=True))
    s.ekle(balonT(20, 20, 600, "Baba, odama girmeden önce kapıyı çalar mısın?", 420, Z - 400, 46, "Kerem"))
    s.ekle(balonT(980, 20, 600, "Haklısın, bundan sonra kapını çalarım.", 1220, Z - 560, 46, "Babası"))
    kaydet(s, "P38")


def P39():  # belediye duyurusu
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_sokak", W, Hh), soluk(W, Hh, 0.25))
    p, h = pano(30, 30, 1080, "MAHALLEMİZE MÜJDE!", ["Çocuk parkı: 10 Ocak'ta açılıyor.", "Mahalle kütüphanesi: Şubat'ta açılıyor.",
                                                     "Ücretsiz göz taraması: 15 Ocak,", "Sağlık Ocağı (7-12 yaş çocuklar)", "Belediye Başkanlığı"],
                b=48, bas_renk=P["koyu_yesil"], zemin="#FFFDF5", lh=1.5, renkler={4: P["lacivert"]}, kalinlar=(4,))
    s.ekle(p, line(300, 30 + h, 300, Z, sw=12, color=P["koyu_gri"]), line(840, 30 + h, 840, Z, sw=12, color=P["koyu_gri"]))
    s.ekle(kisi("anne_yan_duz", 1280, Z, ayna=True), kisi("ece_yan_duz", 1480, Z, ayna=True))
    kaydet(s, "P39")


def P40():  # inşaat alanında oyun
    W, Hh, Z = 1600, 1000, 975
    s = Sahne(W, Hh); s.ekle(dis_mekan(W, Hh, Z - 40)[0], rect(-5, Z - 40, W + 10, 80, "#C9B48E", sw=0.01), rect(-5, Z + 40, W + 10, 40, "#BFAF94", sw=0.01))
    # yarım bina + iskele
    s.ekle(rect(80, 200, 620, Z - 240, "#C9CDD2", sw=3))
    for i in range(4):
        for j in range(3):
            s.ekle(rect(130 + j * 190, 250 + i * 170, 120, 100, "#7A8088", sw=3))
    for x in (40, 740):
        s.ekle(line(x, 160, x, Z - 40, sw=8, color=P["koyu_turuncu"]))
    for y in range(230, Z - 40, 170):
        s.ekle(line(40, y, 740, y, sw=8, color=P["koyu_turuncu"]))
    s.ekle(tugla_yigini(900, Z - 30, 240), tugla_yigini(1050, Z - 30, 180), rect(800, Z - 130, 30, 100, "#8A5A3C", sw=3))
    s.ekle(rect(880, 120, 600, 150, P["sari"], rx=10, sw=4), T(1180, 185, "DİKKAT!", 52, P["kirmizi"], True, "middle"), T(1180, 245, "İnşaat alanı", 48, YZ, True, "middle"))
    s.ekle(line(1180, 270, 1180, Z - 40, sw=10, color=P["koyu_gri"]))
    s.ekle(kisi("kerem_yan_yuruyen", 1250, Z), kisi("yusuf_yan_duz", 1480, Z, ayna=True), parca("futbol_topu", 1360, Z - 5, yukseklik=90))
    kaydet(s, "P40")


def P41():  # hak-sorumluluk tablosu (soru işaretli)
    W, Hh = 1600, 1000
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh), soluk(W, Hh, 0.35))
    s.ekle(rect(20, 20, 1560, 960, "#FFFFFF", rx=14, sw=4))
    s.ekle(T(800, 100, "YUSUF'UN HAK VE SORUMLULUK TABLOSU", 52, P["koyu_yesil"], True, "middle"))
    rows = [["Hakkım", "Sorumluluğum"], ["Okula gitmek", "Derslere zamanında gelmek"], ["Parkta oynamak", "?"],
            ["Kütüphaneden kitap almak", "?"], ["Söz alıp düşüncemi\nsöylemek", "Arkadaşlarımı da dinlemek"]]
    t, h = tablo(60, 150, [740, 740], rows, b=46, rh=160)
    s.ekle(t)
    kaydet(s, "P41")


def P42():  # dilek ve öneri kutusu
    W, Hh, Z = 1600, 1000, 985
    s = Sahne(W, Hh); s.ekle(arka("ap_sinif", W, Hh), soluk(W, Hh, 0.35))
    s.ekle(masa(1290, Z, 520, 250))
    s.ekle(rect(1110, Z - 560, 360, 310, "#E9C46A", rx=10, sw=4), rect(1200, Z - 545, 180, 22, "#3A3A3A", rx=8, sw=2))
    s.ekle(T(1290, Z - 440, "DİLEK VE", 44, P["kahve"], True, "middle"), T(1290, Z - 385, "ÖNERİ", 44, P["kahve"], True, "middle"), T(1290, Z - 330, "KUTUSU", 44, P["kahve"], True, "middle"))
    notlar = [(40, 40, "#FFF3B0", ["1", "Teneffüs 15", "dakika olsun."], -2), (540, 40, "#CDEBD3", ["2", "Sınıfa kitap", "köşesi yapalım."], 1.5),
              (40, 450, "#D6E6FA", ["3", "Bahçeye çöp", "kutusu koyalım."], 1.5), (540, 450, "#FAD4D4", ["4", "Matematik dersi", "hiç olmasın!"], -1.5)]
    for x, y, r, sat, a in notlar:
        s.ekle(yapiskan(x, y, 460, 360, r, sat, 48, a))
    kaydet(s, "P42")


def P43():  # Ece'nin mahallesi krokisi
    W, Hh = 1600, 1150
    s = Sahne(W, Hh, zemin="#EAF4E4")
    s.ekle(T(800, 75, "ECE'NİN MAHALLESİ", 58, P["lacivert"], True, "middle"))
    cx, cy = 800, 600
    yerler = [("Okul", "okul", 800, 230, "500 m"), ("Park", None, 300, 600, "200 m"), ("Kütüphane", "kutuphane_bina", 1320, 600, "800 m"),
              ("Sağlık Ocağı", "hastane", 800, 980, "1200 m")]
    for ad, prc, x, y, m in yerler:
        s.ekle(line(cx, cy, x, y, sw=44, color="#BFC5CC"), line(cx, cy, x, y, sw=4, color="#FFFFFF", ))
    for ad, prc, x, y, m in yerler:
        mx, my = (cx + x) / 2, (cy + y) / 2
        s.ekle(etiket(mx + (70 if x == cx else 0), my - (0 if x == cx else 50), m, 46, dolgu="#FFF3B0"))
    s.ekle(parca("mustakil_ev", cx, cy + 60, yukseklik=190), etiket(cx, cy + 105, "Ece'nin evi", 46, dolgu="#FFFFFF"))
    for ad, prc, x, y, m in yerler:
        if prc: s.ekle(parca(prc, x, y + 40, yukseklik=190))
        else:
            s.ekle(parca("cinar", x - 70, y + 50, yukseklik=200), parca("top_oyuncak", x + 60, y + 40, yukseklik=70))
        s.ekle(etiket(x, y + 85, ad, 46, dolgu="#FFFFFF"))
    kaydet(s, "P43")


# ================================================================== ÇALIŞTIR
if __name__ == "__main__":
    import re as _re
    TUM = sorted([g for n, g in list(globals().items()) if _re.fullmatch(r"P\d\d", n)], key=lambda g: g.__name__)
    sec = set(sys.argv[1:])
    for fn in TUM:
        if not sec or fn.__name__ in sec:
            fn()
