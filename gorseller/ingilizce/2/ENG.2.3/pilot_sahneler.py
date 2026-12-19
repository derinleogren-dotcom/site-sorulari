"""ENG.2.3 pilot görselleri (19.12.2026). Her görsel setin (test + OYSS) yalnız bir sorusunda kullanılır.
Bütün yazılar kodla, DejaVu Sans, en küçük ~44 birim (1600 genişlik) yazılır.
Çalıştırma: python3 -I pilot_sahneler.py [P01 P02 ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pilot_ortak import *

K = "ENG.2.3_"
W, H = 1600, 1000
R = dict(red="#D9302C", blue="#2F6FD0", yellow="#F5C518", green="#3BA346", orange="#F28C1E",
         purple="#8B4FC0", pink="#F48FBF", brown="#8B5A2B", black="#2A2A2A", white="#FFFFFF", grey="#9AA3AD")


# ------------------------------------------------------------------ yardımcılar
def duvar_zemin(s, w=W, h=H, duvar="#F5EEDC", zemin="#E3CFA6", z=760):
    s.ekle(rect(0, 0, w, z, duvar, sw=0), rect(0, z, w, h - z, zemin, sw=0), line(0, z, w, z, sw=3))

def ad_etiketi(x, y, ad, boy=46):
    return etiket(x, y, ad, boy, P["acik_sari"])

def nokta_ok(x1, y1, x2, y2, renk=None):
    return ok(x1, y1, x2, y2, renk or P["koyu_gri"], k=5, uc=22)

def kerem_nokta(cx, yb, B, rx, ry):
    return cx + rx * B, yb - ry * B

def tik(cx, cy, r=34):
    return path(f"M{f(cx-r)},{f(cy)} L{f(cx-r*0.3)},{f(cy+r*0.7)} L{f(cx+r)},{f(cy-r*0.8)}", "none", sw=1).replace('stroke-width="1"', f'stroke-width="{f(r*0.32)}"').replace(f'stroke="{P["kontur"]}"', f'stroke="{R["green"]}"')

def carpi(cx, cy, r=30):
    c = R["red"]
    return (f'<line x1="{f(cx-r)}" y1="{f(cy-r)}" x2="{f(cx+r)}" y2="{f(cy+r)}" stroke="{c}" stroke-width="{f(r*0.32)}" stroke-linecap="round"/>'
            f'<line x1="{f(cx+r)}" y1="{f(cy-r)}" x2="{f(cx-r)}" y2="{f(cy+r)}" stroke="{c}" stroke-width="{f(r*0.32)}" stroke-linecap="round"/>')

def hediye(cx, yb, h, renk=None, kurdele=None):
    """Kodla hediye paketi (alt orta)."""
    renk = renk or R["blue"]; kurdele = kurdele or R["yellow"]; w = h
    o = rect(cx - w / 2, yb - h * 0.8, w, h * 0.8, renk, rx=6, sw=3) + rect(cx - w * 0.56, yb - h * 0.95, w * 1.12, h * 0.2, renk, rx=6, sw=3)
    o += rect(cx - w * 0.08, yb - h * 0.95, w * 0.16, h * 0.95, kurdele, sw=2.5)
    o += ellipse(cx - w * 0.2, yb - h * 1.04, w * 0.2, h * 0.1, kurdele, sw=2.5) + ellipse(cx + w * 0.2, yb - h * 1.04, w * 0.2, h * 0.1, kurdele, sw=2.5)
    return o

def balon_r(cx, cy, r, renk, ip=180):
    o = line(cx, cy + r * 1.2, cx + 6, cy + r * 1.2 + ip, sw=2.5)
    o += ellipse(cx, cy, r, r * 1.2, renk, sw=3) + poly([(cx - 10, cy + r * 1.22), (cx + 10, cy + r * 1.22), (cx, cy + r * 1.08)], renk, sw=2)
    o += ellipse(cx - r * 0.35, cy - r * 0.45, r * 0.18, r * 0.28, "#FFFFFF", sw=0)
    return o

def masa(x, y, w, yb, renk="#F2E3C6"):
    return rect(x, y, w, 30, renk, rx=6, sw=3) + rect(x + 30, y + 30, 22, yb - y - 30, P["kahve"], sw=2.5) + rect(x + w - 52, y + 30, 22, yb - y - 30, P["kahve"], sw=2.5)

def pencere(x, y, w, h, dis="#BFE3F5", kar=False, gunes_=False):
    o = rect(x - 12, y - 12, w + 24, h + 24, "#FFFFFF", rx=4, sw=3.5) + rect(x, y, w, h, dis, sw=3)
    if kar:
        o += rect(x, y + h * 0.75, w, h * 0.25, "#FFFFFF", sw=0)
        for i in range(18): o += circle(x + 20 + (i * 67) % (w - 30), y + 25 + (i * 41) % (h * 0.65), 9, "#FFFFFF", sw=1.5)
    if gunes_: o += gunes(x + w * 0.7, y + h * 0.3, h * 0.12)
    o += line(x + w / 2, y, x + w / 2, y + h, sw=6, color="#FFFFFF") + line(x, y + h / 2, x + w, y + h / 2, sw=6, color="#FFFFFF")
    return o + rect(x, y, w, h, "none", sw=3)

def termometre(cx, ytop, h, oran_, renk=None):
    """oran_: 0 (soğuk) .. 1 (sıcak)."""
    renk = renk or R["red"]; w = h * 0.12
    o = rect(cx - w / 2, ytop, w, h, "#FFFFFF", rx=w / 2, sw=3)
    o += circle(cx, ytop + h, w * 0.9, renk, sw=3)
    hh = (h - w) * oran_
    o += rect(cx - w * 0.22, ytop + h - hh - w * 0.2, w * 0.44, hh + w * 0.2, renk, sw=0)
    return o

def kar_tanesi_ikon(cx, cy, r):
    o = ""
    for a in (0, 60, 120):
        rad = math.radians(a)
        o += line(cx - r * math.cos(rad), cy - r * math.sin(rad), cx + r * math.cos(rad), cy + r * math.sin(rad), sw=r * 0.16, color="#5B8FD6")
    return o

def hava_ikon(tur, cx, cy, r):
    if tur == "sunny": return gunes(cx, cy, r * 0.55)
    if tur in ("rainy", "snowy", "cloudy", "windy"):
        def bulut(x, y, k, renk):
            return (circle(x - k * 0.45, y + k * 0.1, k * 0.35, renk, sw=3) + circle(x + k * 0.45, y + k * 0.1, k * 0.35, renk, sw=3)
                    + circle(x, y - k * 0.15, k * 0.48, renk, sw=3) + rect(x - k * 0.45, y + k * 0.02, k * 0.9, k * 0.43, renk, sw=0))
        if tur == "cloudy": return bulut(cx, cy, r * 0.9, "#E3E7EC")
        if tur == "windy":
            o = ""
            for i, (dy, L) in enumerate(((-r * 0.4, 1.1), (0, 1.5), (r * 0.4, 0.9))):
                x0 = cx - r * 0.85
                o += path(f"M{f(x0)},{f(cy+dy)} L{f(x0+r*L)},{f(cy+dy)} Q{f(x0+r*L+r*0.3)},{f(cy+dy)} {f(x0+r*L+r*0.3)},{f(cy+dy-r*0.22)} Q{f(x0+r*L+r*0.3)},{f(cy+dy-r*0.4)} {f(x0+r*L+r*0.08)},{f(cy+dy-r*0.38)}", "none", sw=1).replace('stroke-width="1"', 'stroke-width="9"').replace(f'stroke="{P["kontur"]}"', 'stroke="#6E7C8C"')
            return o
        o = bulut(cx, cy - r * 0.3, r * 0.8, "#C9CED6" if tur == "rainy" else "#E3E7EC")
        if tur == "rainy":
            for i in range(4):
                x = cx - r * 0.45 + i * r * 0.3
                o += line(x, cy + r * 0.3, x - r * 0.12, cy + r * 0.7, sw=7, color=R["blue"])
        else:
            for i in range(3): o += kar_tanesi_ikon(cx - r * 0.45 + i * r * 0.45, cy + r * 0.55 + (i % 2) * r * 0.15, r * 0.16)
        return o
    return ""

def kart_cerceve(x, y, w, h, dolgu="#FFFFFF", kenar=None, rx=18, sw=3.5):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{dolgu}" stroke="{kenar or P["kontur"]}" stroke-width="{sw}"/>'

def oyuncak_ayi(cx, yb, h, atki_renk=None):
    o = parca("oyuncak_ayi", cx, yb, yukseklik=h)
    if atki_renk:
        y = yb - h * 0.52
        o += rect(cx - h * 0.26, y - h * 0.05, h * 0.52, h * 0.1, atki_renk, rx=h * 0.04, sw=3)
        o += rect(cx + h * 0.08, y, h * 0.1, h * 0.26, atki_renk, rx=h * 0.03, sw=3)
    return o


# ------------------------------------------------------------------ P01 Ece'nin doğum günü, Kerem hediye getiriyor
def P01():
    s = Sahne(W, H)
    arka(s, "ap_salon", W, H)
    s.ekle(flama_dizisi(80, 60, 1520, 60, n=14, sarkma=30))
    s.ekle(balon_r(1380, 300, 60, R["red"], 200), balon_r(1480, 260, 60, R["yellow"], 230), balon_r(1450, 400, 55, R["green"], 150))
    s.ekle(masa(520, 700, 560, 990))
    s.ekle(pasta(800, 700, 300, 7))
    s.ekle(kisi("ece_on_mutlu", 380, 985, 430))
    s.ekle(parca("kerem_yan_duz", 1230, 985, yukseklik=430, ayna=True), hediye(1120, 820, 110, R["purple"], R["yellow"]))
    o, w, h = balon(70, 210, "Thank you, Kerem!", 48, 460, kuyruk=(370, 985 - 430 * 0.8))
    s.ekle(o)
    s.ekle(soru_balonu(1080, 280, 240, 130, kuyruk=(1215, 985 - 430 * 0.82)))
    return kaydet(s, K + "P01")

# ------------------------------------------------------------------ P02 tahtada Kerem; numaralı oklar (1 hair, 2 hand, 3 leg, 4 foot)
def P02():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#9C6B3F", sw=0), rect(30, 30, W - 60, 940, "#FDFBF4", sw=3))
    s.ekle(yazi(800, 115, "My body", 60, P["lacivert"], True))
    cx, yb, B = 800, 950, 760
    s.ekle(parca("kerem_on_duz", cx, yb, yukseklik=B))
    hedef = [(1, (-.02, .957), (330, 230)), (2, (.146, .36), (1270, 520)), (3, (-.04, .22), (330, 800)), (4, (.085, .043), (1270, 890))]
    for n, (rx, ry), (bx, by) in hedef:
        tx, ty = kerem_nokta(cx, yb, B, rx, ry)
        s.ekle(nokta_ok(bx + (40 if bx < cx else -40), by, tx + (-8 if bx < cx else 8), ty))
        s.ekle(numara(bx, by, n, 40, P["acik_sari"], 52))
    return kaydet(s, K + "P02")

# ------------------------------------------------------------------ P03 Kerem'in yüzü; etiketler (biri yanlış: nose ağzı gösteriyor)
def P03():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#EAF4FB", sw=0))
    cx, yb, B = 800, 2712, 2600
    s.ekle(kirp("yz", 0, 0, W, 1000, parca("kerem_on_duz", cx, yb, yukseklik=B)))
    pts = {"hair": (800, 250), "eyes": (911, 531), "ear": (530, 575), "nose": (800, 700)}
    yer = {"hair": (1300, 150), "eyes": (1300, 450), "nose": (1300, 760), "ear": (250, 450)}
    for k, (bx, by) in yer.items():
        tx, ty = pts[k]
        sag = bx > 800
        s.ekle(nokta_ok(bx - (110 if sag else -110), by, tx + (14 if sag else -14), ty))
        s.ekle(etiket(bx, by, k, 54, "#FFFFFF"))
    return kaydet(s, K + "P03")

# ------------------------------------------------------------------ P04 dört çocuk; öğretmen soruyor (Who is wearing a red sweater?)
def P04():
    s = Sahne(W, 1000)
    arka(s, "ap_okul_bahce", W, 1000)
    kisiler = [("kerem_on_duz", "Kerem"), ("ece_on_duz", "Ece"), ("yusuf_on_duz", "Yusuf"), ("ayse_on_duz", "Ayşe")]
    for i, (ad, n) in enumerate(kisiler):
        x = 560 + i * 270
        s.ekle(kisi(ad, x, 900, 400))
        s.ekle(ad_etiketi(x, 950, n, 44))
    s.ekle(kisi("ogrt_k_yan_gosteren", 200, 960, 600))
    o, w, h = balon(70, 70, "Who is wearing a red sweater?", 48, 640, kuyruk=(230, 960 - 600 * 0.86))
    s.ekle(o)
    return kaydet(s, K + "P04")

# ------------------------------------------------------------------ P05 kar listesi: Ece, Kerem, Ayşe × hat, scarf, gloves, boots
def P05():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#EEF4FA", sw=0))
    s.ekle(yazi(800, 90, "Snow Day List", 60, P["lacivert"], True))
    sut = [("hat", "bere"), ("scarf", "atki"), ("gloves", "eldiven_kis"), ("boots", "bot")]
    ver = {"Ece": [1, 1, 1, 0], "Kerem": [1, 0, 1, 1], "Ayşe": [1, 1, 0, 1]}
    x0, y0, cw0, cw, bh, ch = 60, 140, 400, 275, 230, 175
    s.ekle(rect(x0, y0, cw0, bh, "#FFFFFF", sw=3))
    for j, (ad, pr) in enumerate(sut):
        x = x0 + cw0 + j * cw
        s.ekle(rect(x, y0, cw, bh, P["acik_mavi"], sw=3), parca(pr, x + cw / 2, y0 + 150, yukseklik=120))
        s.ekle(yazi(x + cw / 2, y0 + 212, ad, 46, kalin=True))
    for i, (n, v) in enumerate(ver.items()):
        y = y0 + bh + i * ch
        s.ekle(rect(x0, y, cw0, ch, "#FFF8E6", sw=3), yuz(n.lower().replace("ş", "s"), x0 + 85, y + ch / 2, 62), yazi(x0 + 160, y + ch / 2 + 17, n, 48, kalin=True, hiza="start"))
        for j, d in enumerate(v):
            x = x0 + cw0 + j * cw
            s.ekle(rect(x, y, cw, ch, "#FFFFFF", sw=3), tik(x + cw / 2, y + ch / 2, 44) if d else carpi(x + cw / 2, y + ch / 2, 38))
    return kaydet(s, K + "P05")

# ------------------------------------------------------------------ P06 Ece'nin dolabı: 3 T-shirt, 2 dress, 1 coat; rafta 2 şapka; altta ayakkabı
def P06():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#F7EFE3", sw=0))
    s.ekle(rect(180, 30, 1240, 940, P["ahsap"], rx=14, sw=3.5), rect(220, 70, 1160, 860, "#FFF8EC", sw=3))
    s.ekle(rect(220, 230, 1160, 16, P["kahve"], sw=2.5))
    s.ekle(parca("sapka", 450, 225, yukseklik=120), parca("gunes_sapkasi", 1150, 225, yukseklik=120))
    s.ekle(line(230, 320, 1370, 320, sw=10, color=P["gri"]))
    esyalar = [("tisort", R["blue"]), ("elbise", R["pink"]), ("tisort", R["yellow"]), ("mont", R["red"]), ("elbise", R["purple"]), ("tisort", R["green"])]
    for i, (ad, rk) in enumerate(esyalar):
        x = 330 + i * 188
        s.ekle(path(f"M{f(x)},{f(320)} Q{f(x)},{f(298)} {f(x+14)},{f(302)}", "none", sw=4), line(x, 320, x, 360, sw=4))
        s.ekle(kiyafet(ad, x, 470, 185, rk))
    s.ekle(rect(220, 760, 1160, 16, P["kahve"], sw=2.5))
    s.ekle(parca("ayakkabi_cift_kirmizi", 480, 900, yukseklik=110), parca("bot", 800, 900, yukseklik=120), parca("sandalet", 1120, 900, yukseklik=110))
    return kaydet(s, K + "P06")

# ------------------------------------------------------------------ P07 sınıf panosu: bu haftanın doğum günleri
def P07():
    s = Sahne(W, 860)
    s.ekle(rect(0, 0, W, 860, "#C9A27A", sw=0), rect(30, 30, W - 60, 800, "#F4E9D4", sw=3))
    s.ekle(yazi(800, 105, "Birthdays This Week", 58, R["red"], True))
    gunler = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    kim = {1: ("ayse", "Ayşe", 8), 3: ("yusuf", "Yusuf", 7), 4: ("ece", "Ece", 9)}
    cw = 304; x0 = 40
    for i, g in enumerate(gunler):
        x = x0 + i * cw
        s.ekle(rect(x + 6, 150, cw - 12, 640, "#FFFFFF", rx=14, sw=3), rect(x + 6, 150, cw - 12, 90, P["acik_mavi"], rx=14, sw=3))
        s.ekle(yazi(x + cw / 2, 212, g, 46 if len(g) < 9 else 43, kalin=True))
        if i in kim:
            ad, n, yas = kim[i]
            s.ekle(yuz(ad, x + cw / 2, 360, 85))
            s.ekle(yazi(x + cw / 2, 505, n, 50, kalin=True))
            s.ekle(pasta(x + cw / 2, 750, 170, yas))
    return kaydet(s, K + "P07")

# ------------------------------------------------------------------ P08 grafik: sınıftaki yaşlar
def P08():
    def ciz(fig, ax):
        yas = ["6", "7", "8", "9"]; n = [3, 9, 6, 2]
        ax.bar(yas, n, color=["#F48FBF", "#2F6FD0", "#3BA346", "#F28C1E"], edgecolor="#333333", linewidth=1.5, width=0.6)
        ax.set_yticks(range(0, 11)); ax.set_ylim(0, 10)
        ax.set_xlabel("Age (years old)", fontsize=22, fontweight="bold"); ax.set_ylabel("Number of children", fontsize=22, fontweight="bold")
        ax.set_title("Our Ages: Class 2-A", fontsize=26, fontweight="bold")
        ax.tick_params(labelsize=22); ax.grid(axis="y", alpha=0.35)
        for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    uri, (pw, ph) = grafik_png(ciz, 9, 6, 200)
    Hh = int(1600 * ph / pw)
    s = Sahne(W, Hh)
    s.ekle(gomulu_resim(uri, 0, 0, W, Hh))
    return kaydet(s, K + "P08")

# ------------------------------------------------------------------ P09 üç canavar (numaralı)
def P09():
    s = Sahne(W, 760)
    ozel = [dict(renk="#8ACB88", goz=3, kol=2, bacak=2), dict(renk="#B59AD8", goz=3, kol=4, bacak=2), dict(renk="#F2B36B", goz=2, kol=4, bacak=3)]
    for i, k in enumerate(ozel):
        x = 20 + i * 525
        panel(s, x, 20, 510, 720, [rect(-5, -5, 520, 740, "#F3F7FA", sw=0), rect(-5, 640, 520, 100, P["cimen"], sw=0), canavar(255, 650, 520, **k)])
        s.ekle(numara(x + 60, 80, i + 1, 40, P["acik_sari"], 52))
    return kaydet(s, K + "P09")

# ------------------------------------------------------------------ P10 sıcak plaj günü (sun hat)
def P10():
    s = Sahne(W, 1000)
    arka(s, "ap_sahil", W, 1000)
    s.ekle(gunes(1400, 140, 80))
    s.ekle(rect(80, 80, 230, 330, "#FFFFFF", rx=16, sw=3), termometre(150, 120, 250, 0.9), yazi(250, 220, "35", 56, R["red"], True), yazi(250, 280, "°C", 44, R["red"], True))
    s.ekle(kisi("ece_on_mutlu", 700, 960, 430), kisi("anne_on_duz", 1000, 960, 560))
    o, w, h = balon(330, 120, "It's hot and sunny!", 48, 520, kuyruk=(690, 960 - 430 * 0.8))
    s.ekle(o)
    return kaydet(s, K + "P10")

# ------------------------------------------------------------------ P11 mağaza rafları SUMMER / WINTER (kışa şort karışmış)
def P11():
    s = Sahne(W, 1000)
    duvar_zemin(s, z=880, duvar="#EEF1F5", zemin="#D8C3A0")
    for j, (bas, renk, esya) in enumerate([("SUMMER", R["orange"], ["sort", "gunes_sapkasi", "sandalet", "mayo"]),
                                            ("WINTER", R["blue"], ["mont", "sort", "atki", "eldiven_kis"])]):
        x = 80 + j * 760
        s.ekle(rect(x, 60, 680, 800, "#FFFFFF", rx=10, sw=3.5), rect(x, 60, 680, 110, renk, rx=10, sw=3.5))
        s.ekle(yazi(x + 340, 140, bas, 64, "#FFFFFF", True))
        for r in range(2):
            yb = 480 + r * 340
            s.ekle(rect(x + 10, yb, 660, 18, P["kahve"], sw=2.5))
            for c in range(2):
                ad = esya[r * 2 + c]
                s.ekle(parca(ad, x + 180 + c * 320, yb - 10, yukseklik=230 if ad not in ("sandalet",) else 180))
    return kaydet(s, K + "P11")

# ------------------------------------------------------------------ P12 boy ölçme cetveli: 4 çocuk
def P12():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#EAF4E8", sw=0), rect(0, 930, W, 70, "#D8C3A0", sw=0), line(0, 930, W, 930, sw=3))
    # cetvel duvarda
    x0 = 150; olcek = 4.6   # 1 cm = 4.6 birim, taban 930
    s.ekle(rect(x0 - 70, 930 - 190 * olcek, 120, 190 * olcek, P["acik_sari"], sw=3))
    for cm in range(0, 191, 10):
        y = 930 - cm * olcek
        s.ekle(line(x0 + 50, y, x0 + (10 if cm % 50 else -10), y, sw=3))
        if cm % 50 == 0 and cm: s.ekle(yazi(x0 - 15, y + 16, str(cm), 44, kalin=True))
    boylar = [("ece_on_duz", "Ece", 118), ("kerem_on_duz", "Kerem", 128), ("ayse_on_duz", "Ayşe", 124), ("yusuf_on_duz", "Yusuf", 140)]
    for i, (ad, n, cm) in enumerate(boylar):
        x = 420 + i * 300; h = cm * olcek
        s.ekle(line(x - 120, 930 - h, x + 120, 930 - h, sw=3, color=R["red"]).replace("<line", '<line stroke-dasharray="14 10"'))
        s.ekle(kisi(ad, x, 930, h))
        s.ekle(ad_etiketi(x, 965, n, 44))
    return kaydet(s, K + "P12")

# ------------------------------------------------------------------ P13 ninesiyle mesajlaşma; masada 8 mumlu pasta
def P13():
    s = Sahne(W, 1000)
    arka(s, "ap_mutfak", W, 1000, dx=-300)
    s.ekle(masa(60, 700, 620, 990))
    s.ekle(pasta(370, 700, 380, 8))
    s.ekle(kisi("ece_on_mutlu", 370, 995, 330) if False else "")
    s.ekle(rect(870, 20, 700, 960, "#FFFFFF", sw=0, extra='opacity="0.0"'))
    s.ekle(telefon(880, 30, 680, 940, "Grandma", [(False, "Happy birthday, Ece!"), (False, "How old are you today?"), (True, "?")], boy=46, avatar="nine"))
    return kaydet(s, K + "P13")

# ------------------------------------------------------------------ P14 doğum günü davetiyesi (Kerem)
def P14():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#F3EEF8", sw=0))
    s.ekle(kart_cerceve(260, 40, 1080, 920, "#FFFFFF", R["purple"], 30, 10))
    s.ekle(rect(260, 40, 1080, 150, R["purple"], rx=30, sw=0), rect(260, 150, 1080, 40, R["purple"], sw=0))
    s.ekle(yazi(800, 140, "Birthday Party!", 72, "#FFFFFF", True))
    satir = [("Hi! I'm Kerem.", False), ("I'm eight!", False), ("Day:", True, "Saturday"), ("Time:", True, "3 o'clock"), ("Place:", True, "my house")]
    y = 300
    for t in satir:
        if len(t) == 2: s.ekle(yazi(360, y, t[0], 58, hiza="start"))
        else: s.ekle(yazi(360, y, t[0], 58, P["lacivert"], True, hiza="start"), yazi(600, y, t[2], 58, hiza="start"))
        y += 110
    s.ekle(pasta(1150, 560, 230, 8))
    s.ekle(balon_r(1100, 760, 50, R["red"], 90), balon_r(1220, 740, 50, R["yellow"], 110))
    s.ekle(hediye(1170, 940, 90, R["green"], R["pink"]) if False else "")
    return kaydet(s, K + "P14")

# ------------------------------------------------------------------ P15 üç kıyafet kartı
def P15():
    s = Sahne(W, 800)
    kart = [("tisort", R["blue"], "etek", R["yellow"]), ("tisort", R["white"], "pantolon", R["yellow"]), ("tisort", R["white"], "etek", R["yellow"])]
    for i, (u, ur, a, ar) in enumerate(kart):
        x = 40 + i * 515
        s.ekle(kart_cerceve(x, 30, 490, 740, "#E9EDF2"))
        s.ekle(kiyafet(u, x + 245, 230, 280, ur), kiyafet(a, x + 245, 540 if a == "etek" else 560, 300 if a == "etek" else 330, ar))
        s.ekle(numara(x + 60, 90, i + 1, 40, P["acik_sari"], 52))
    return kaydet(s, K + "P15")

def atki_cizgili(cx, ytop, w, h, renk, cizgi=None, aci=0):
    o = rect(-w / 2, 0, w, h, renk, rx=10, sw=3)
    if cizgi:
        for k in range(1, int(h / (w * 0.8))):
            o += rect(-w / 2 + 2, k * w * 0.8, w - 4, w * 0.3, cizgi, sw=0)
        o += rect(-w / 2, 0, w, h, "none", rx=10, sw=3)
    for k in range(5): o += line(-w / 2 + 8 + k * (w - 16) / 4, h, -w / 2 + 8 + k * (w - 16) / 4, h + 26, sw=4, color=renk)
    return f'<g transform="translate({f(cx)},{f(ytop)}) rotate({aci})">{o}</g>'

# ------------------------------------------------------------------ P16 kayıp eşya kutusu, üç atkı numaralı
def P16():
    s = Sahne(W, 1000)
    duvar_zemin(s, z=900, duvar="#EAF1F7")
    s.ekle(rect(560, 60, 960, 110, R["orange"], rx=14, sw=3.5), yazi(1040, 138, "LOST AND FOUND", 62, "#FFFFFF", True))
    s.ekle(rect(600, 500, 880, 400, P["acik_kahve"], rx=8, sw=3.5), rect(580, 470, 920, 60, P["mantar"], rx=8, sw=3.5))
    atk = [(R["red"], None), (R["green"], "#FFFFFF"), (R["blue"], None)]
    for i, (rk, cz) in enumerate(atk):
        x = 720 + i * 300
        s.ekle(atki_cizgili(x, 330, 90, 420, rk, cz))
        s.ekle(numara(x, 270, i + 1, 40, P["acik_sari"], 52))
    s.ekle(parca("eldiven", 1400, 470, yukseklik=110), parca("bere", 640, 470, yukseklik=110))
    s.ekle(kisi("kerem_on_gosteren", 260, 960, 470, ayna=True))
    o, w, h = balon(30, 90, "My scarf is green and white.", 48, 500, kuyruk=(270, 960 - 470 * 0.8))
    s.ekle(o)
    return kaydet(s, K + "P16")

# ------------------------------------------------------------------ P17 Yusuf'un parti fotoğrafı (9 mum, 3 hediye)
def P17():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#DCD3C6", sw=0))
    s.ekle(rect(60, 40, 1480, 920, "#FFFFFF", rx=6, sw=3), rect(100, 80, 1400, 800, "#FDF3E7", sw=3))
    g = []
    g.append(flama_dizisi(0, 30, 1400, 30, n=12, sarkma=25))
    g.append(masa(380, 560, 640, 800))
    g.append(pasta(700, 560, 340, 9))
    g.append(kisi("yusuf_on_mutlu", 1150, 790, 470))
    for i, (rk, kr) in enumerate([(R["blue"], R["yellow"]), (R["pink"], R["white"]), (R["green"], R["red"])]):
        g.append(hediye(180 + i * 120 if i < 2 else 240, 790 if i < 2 else 690, 100, rk, kr))
    g.append(balon_r(1320, 220, 55, R["purple"], 200)); g.append(balon_r(1380, 300, 50, R["yellow"], 150))
    s.ekle(kirp("fot", 100, 80, 1400, 800, f'<g transform="translate(100,80)">{"".join(g)}</g>'))
    s.ekle(yazi(800, 935, "My birthday!", 50, P["koyu_gri"], True, italik=True))
    return kaydet(s, K + "P17")

# ------------------------------------------------------------------ P18 televizyonda hafta sonu hava durumu
def P18():
    s = Sahne(W, 1000)
    arka(s, "ap_salon", W, 1000, dx=200)
    s.ekle(rect(330, 60, 1000, 640, "#2F3640", rx=24, sw=3.5), rect(360, 90, 940, 580, "#EAF4FB", sw=0))
    s.ekle(yazi(830, 160, "Weekend Weather", 58, P["lacivert"], True))
    for i, (gun, tur, der, kel) in enumerate([("Saturday", "rainy", "12 °C", "rainy"), ("Sunday", "sunny", "30 °C", "hot and sunny")]):
        x = 380 + i * 460
        s.ekle(rect(x, 200, 440, 450, "#FFFFFF", rx=16, sw=3))
        s.ekle(yazi(x + 220, 265, gun, 52, kalin=True))
        s.ekle(hava_ikon(tur, x + 220, 400, 120))
        s.ekle(yazi(x + 220, 555, der, 54, R["red"] if tur == "sunny" else R["blue"], True))
        s.ekle(yazi(x + 220, 620, kel, 46))
    s.ekle(rect(780, 700, 100, 60, "#2F3640", sw=3))
    s.ekle(kisi("ece_yan_duz", 1450, 990, 400, ayna=True))
    return kaydet(s, K + "P18")

# ------------------------------------------------------------------ P19 çamaşır ipi (etek yok)
def P19():
    s = Sahne(W, 900)
    arka(s, "ap_park", W, 900)
    s.ekle(rect(70, 120, 24, 780, P["kahve"], sw=3), rect(1506, 120, 24, 780, P["kahve"], sw=3))
    s.ekle(path("M94,170 Q800,260 1506,170", "none", sw=4))
    esya = [("corap", 250, 150), ("tisort", 520, 230), ("elbise", 800, 260), ("pantolon", 1080, 260), ("kazak", 1340, 220)]
    for ad, x, h in esya:
        ty = 170 + 4 * 90 * (x - 94) / 1412 * (1 - (x - 94) / 1412)
        s.ekle(parca(ad, x - oran(ad) * h / 2, ty - 12, yukseklik=h, capa="sol_ust"))
        s.ekle(rect(x - 30, ty - 22, 14, 40, P["ahsap"], rx=4, sw=2), rect(x + 16, ty - 22, 14, 40, P["ahsap"], rx=4, sw=2))
    s.ekle(kisi("anne_yan_duz", 300, 890, 520), parca("sepet", 560, 880, yukseklik=150))
    return kaydet(s, K + "P19")

# ------------------------------------------------------------------ P20 Monster Show afişi (Bobo, Lulu, Zip)
def P20():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#2E2A4F", sw=0), rect(40, 40, W - 80, 920, "#FFF6DA", rx=20, sw=4))
    s.ekle(yazi(800, 140, "MONSTER SHOW", 80, R["purple"], True))
    ozel = [("Bobo", dict(renk="#7FC4E8", goz=2, kol=2, bacak=3, kulak=2)), ("Lulu", dict(renk="#F49AC1", goz=2, kol=2, bacak=2, kulak=2)), ("Zip", dict(renk="#A6D26B", goz=2, kol=2, bacak=3, boynuz=2))]
    for i, (ad, k) in enumerate(ozel):
        x = 300 + i * 500
        s.ekle(canavar(x, 830, 480, **k))
        s.ekle(etiket(x, 895, ad, 54, "#FFFFFF"))
    return kaydet(s, K + "P20")

# ------------------------------------------------------------------ P21 doğum günü olayları (karışık): 1 kesilmiş pasta, 2 açılmış hediye, 3 mumlar yanıyor
def P21():
    s = Sahne(W, 640)
    def ic(adim):
        o = [rect(-5, -5, 520, 620, "#FBF1F4", sw=0), rect(-5, 420, 520, 200, P["ahsap"], sw=3)]
        if adim == 1:
            o.append(pasta(200, 430, 260, 0))
            o.append(rect(196, 280, 70, 150, "#FBF1F4", sw=0))
            o.append(ellipse(400, 430, 90, 18, "#FFFFFF", sw=3)); o.append(poly([(350, 420), (450, 420), (420, 360)], "#F6B7C8", sw=3))
            o.append(f'<g transform="translate(120,0)">' + parca("catal", 330, 470, yukseklik=110) + "</g>" if False else "")
        elif adim == 2:
            o.append(rect(150, 300, 220, 130, R["blue"], sw=3)); o.append(poly([(150, 300), (110, 230), (240, 250)], R["blue"], sw=3)); o.append(poly([(370, 300), (420, 230), (300, 250)], R["blue"], sw=3))
            o.append(parca("oyuncak_ayi", 260, 330, yukseklik=170))
            o.append(parca("konfeti", 260, 200, yukseklik=170, capa="merkez"))
        else:
            o.append(pasta(255, 430, 300, 8))
            o.append(kisi("ayse_on_mutlu", 450, 600, 330) if False else "")
        return o
    for i in range(3):
        x = 20 + i * 530
        panel(s, x, 20, 510, 600, ic(i + 1))
        s.ekle(numara(x + 55, 75, i + 1, 40, P["acik_sari"], 52))
    return kaydet(s, K + "P21")

# ------------------------------------------------------------------ P22 nine Ece'ye hediye veriyor
def P22():
    s = Sahne(W, 1000)
    arka(s, "ap_mutfak", W, 1000)
    s.ekle(kisi("nine_yan_duz", 520, 980, 590), hediye(700, 700, 120, R["pink"], R["purple"]))
    s.ekle(kisi("ece_yan_duz", 1060, 985, 420, ayna=True))
    o, w, h = balon(40, 60, "Happy birthday, Ece! This is for you.", 48, 560, kuyruk=(520, 980 - 590 * 0.86))
    s.ekle(o)
    s.ekle(soru_balonu(1150, 300, 240, 130, kuyruk=(1065, 985 - 420 * 0.8)))
    return kaydet(s, K + "P22")

# ------------------------------------------------------------------ P23 oyuncak rafı: büyük ayı (kırmızı atkı), küçük ayı (yeşil atkı)
def P23():
    s = Sahne(W, 900)
    s.ekle(rect(0, 0, W, 900, "#F2EBF7", sw=0))
    s.ekle(rect(100, 40, 1400, 820, P["ahsap"], rx=12, sw=3.5), rect(140, 80, 1320, 740, "#FFF8EC", sw=3))
    s.ekle(rect(140, 760, 1320, 22, P["kahve"], sw=3))
    s.ekle(oyuncak_ayi(480, 765, 600, R["red"]), oyuncak_ayi(1000, 765, 260, R["green"]))
    s.ekle(parca("oyuncak_araba", 1300, 765, yukseklik=130))
    return kaydet(s, K + "P23")

# ------------------------------------------------------------------ P24 sınıfın doğum günü tablosu
def P24():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#FFF8E6", sw=0))
    s.ekle(yazi(800, 90, "Our Birthday Parties", 60, R["red"], True))
    rows = [("ayse", "Ayşe", "8", "Tuesday"), ("kerem", "Kerem", "8", "Friday"), ("yusuf", "Yusuf", "7", "Friday"), ("ece", "Ece", "7", "Sunday")]
    o, hh = tablo(120, 140, [480, 380, 500], 175, ["Name", "Age", "Party day"], [[None, a, d] for _, _, a, d in rows], boy=54, bas_boy=50, bas_h=110)
    s.ekle(o)
    for i, (k, n, _, _) in enumerate(rows):
        y = 140 + 110 + i * 175 + 87
        s.ekle(yuz(k, 210, y, 70), yazi(310, y + 19, n, 54, kalin=True, hiza="start"))
    return kaydet(s, K + "P24")

# ------------------------------------------------------------------ P25 kardan adam etiketleri (? gözleri gösteriyor)
def P25():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#DDEBF6", sw=0), rect(0, 820, W, 180, "#FFFFFF", sw=0), path("M0,820 Q400,780 800,820 Q1200,860 1600,810", "none", sw=3))
    for i in range(24): s.ekle(circle(60 + (i * 137) % 1500, 40 + (i * 89) % 700, 9, "#FFFFFF", sw=1.5))
    cx, yb, h = 800, 930, 860
    s.ekle(parca("kardan_adam", cx, yb, yukseklik=h))
    # hedef noktalar (parça ölçüsüne göre)
    pts = {"hat": (790, 150), "eyes": (832, 298), "nose": (688, 326), "scarf": (700, 450)}
    yer = {"hat": (330, 130), "?": (1300, 300), "nose": (330, 390), "scarf": (330, 640)}
    for k, (bx, by) in yer.items():
        tx, ty = pts["eyes" if k == "?" else k]
        sag = bx > 800
        s.ekle(nokta_ok(bx + (-110 if sag else 110), by, tx, ty))
        if k == "?": s.ekle(soru_balonu(bx - 100, by - 60, 200, 120))
        else: s.ekle(etiket(bx, by, k, 56, "#FFFFFF"))
    return kaydet(s, K + "P25")

# ------------------------------------------------------------------ P26 tablette haftalık hava durumu
def P26():
    s = Sahne(W, 860)
    s.ekle(rect(0, 0, W, 860, "#E8EEF3", sw=0))
    s.ekle(rect(30, 30, W - 60, 800, "#2F3640", rx=40, sw=3.5), rect(70, 70, W - 140, 720, "#F4F9FD", rx=10, sw=0))
    s.ekle(yazi(800, 150, "Weather This Week", 60, P["lacivert"], True))
    gun = [("Monday", "sunny"), ("Tuesday", "rainy"), ("Wednesday", "snowy"), ("Thursday", "cloudy"), ("Friday", "windy")]
    cw = 288
    for i, (g, t) in enumerate(gun):
        x = 80 + i * cw
        s.ekle(rect(x + 6, 200, cw - 12, 560, "#FFFFFF", rx=16, sw=3))
        s.ekle(yazi(x + cw / 2, 270, g, 46 if len(g) < 9 else 43, kalin=True))
        s.ekle(hava_ikon(t, x + cw / 2, 450, 115))
        s.ekle(yazi(x + cw / 2, 680, t, 48))
    return kaydet(s, K + "P26")

# ------------------------------------------------------------------ P27 eşleştirme: 1 head, 2 hands, 3 feet ↔ a gloves, b boots, c hat
def P27():
    s = Sahne(W, 900)
    s.ekle(rect(0, 0, W, 900, "#FFFFFF", sw=0))
    bol = [(.875, 0.0, 1100), None, (.035, 0.0, 1000)]
    for i, b in enumerate(bol):
        y = 160 + i * 290; kx, ky = 420, y
        s.ekle(rect(240, y - 125, 360, 250, "#FFFFFF", rx=18, sw=3))
        if b is None:
            s.ekle(parca("el_acik_on", 360, y, yukseklik=200, capa="merkez"), parca("el_acik_on", 480, y, yukseklik=200, capa="merkez", ayna=True))
            s.ekle(rect(240, y - 125, 360, 250, "none", rx=18, sw=3), numara(160, y, i + 1, 44, P["acik_sari"], 56))
            continue
        ry, rx, B = b
        cx = kx - rx * B; yb = ky + ry * B
        s.ekle(kirp(f"b{i}", 242, y - 123, 356, 246, parca("kerem_on_duz", cx, yb, yukseklik=B)))
        s.ekle(rect(240, y - 125, 360, 250, "none", rx=18, sw=3), numara(160, y, i + 1, 44, P["acik_sari"], 56))
    for i, (ad, h) in enumerate([("eldiven_kis", 190), ("bot", 180), ("sapka", 170)]):
        y = 160 + i * 290
        s.ekle(rect(1000, y - 125, 360, 250, "#FFFFFF", rx=18, sw=3), parca(ad, 1180, y + h / 2, yukseklik=h))
        s.ekle(numara(1440, y, "abc"[i], 44, "#D6ECFA", 56))
    return kaydet(s, K + "P27")

# ------------------------------------------------------------------ P28 Ayşe'nin listesi + yatakta eşyalar (gloves eksik)
def P28():
    s = Sahne(W, 1000)
    arka(s, "ap_yatak_oda", W, 1000)
    s.ekle(rect(60, 60, 470, 640, "#FFFDF3", rx=8, sw=3.5))
    s.ekle(yazi(295, 140, "My Ski Bag", 54, R["red"], True))
    for i, t in enumerate(["a coat", "gloves", "a scarf", "boots", "a hat"]):
        y = 230 + i * 95
        s.ekle(rect(100, y - 40, 50, 50, "#FFFFFF", rx=6, sw=3), yazi(175, y, t, 50, hiza="start"))
    s.ekle(rect(640, 620, 900, 120, "#7FA7D9", rx=20, sw=3.5), rect(640, 740, 900, 60, P["kahve"], sw=3))
    s.ekle(parca("mont", 760, 640, yukseklik=210), parca("atki", 960, 640, yukseklik=190), parca("bot", 1170, 650, yukseklik=150), parca("bere", 1380, 630, yukseklik=150))
    s.ekle(parca("bavul_seti", 380, 980, yukseklik=230) if "bavul_seti" in D else "")
    return kaydet(s, K + "P28")

# ------------------------------------------------------------------ P29 karlı okul bahçesi, Kerem tişörtle
def P29():
    s = Sahne(W, 1000)
    arka(s, "ap_okul_bahce", W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#FFFFFF", sw=0, extra='opacity="0.35"'), rect(0, 880, W, 120, "#FFFFFF", sw=0))
    for i in range(40): s.ekle(circle(30 + (i * 173) % 1560, 30 + (i * 97) % 820, 10, "#FFFFFF", sw=1.5))
    s.ekle(kisi("ayse_on_montlu_bereli", 760, 940, 410), kisi("yusuf_on_montlu_bereli", 1010, 940, 420), kisi("ece_on_montlu_bereli", 1260, 940, 400))
    s.ekle(kisi("kerem_on_duz", 330, 950, 420))
    o, w, h = balon(60, 120, "Brrr! It's cold!", 52, 500, kuyruk=(340, 950 - 420 * 0.8))
    s.ekle(o)
    return kaydet(s, K + "P29")

def sayi_balonu(cx, cy, n, renk, h=230):
    """Folyo rakam balonu."""
    o = line(cx, cy + h * 0.5, cx + 10, cy + h * 1.4, sw=3)
    o += (f'<text x="{f(cx)}" y="{f(cy+h*0.36)}" font-family="DejaVu Sans" font-size="{f(h)}" font-weight="bold" text-anchor="middle" '
          f'fill="{renk}" stroke="{P["kontur"]}" stroke-width="6" stroke-linejoin="round">{n}</text>')
    return o

# ------------------------------------------------------------------ P30 rakam balonlu üç kuzen (Kerem 7, Yusuf 9, Ayşe 8)
def P30():
    s = Sahne(W, 1000)
    arka(s, "ap_park", W, 1000)
    for i, (ad, n, yas, rk) in enumerate([("kerem_on_mutlu", "Kerem", "7", R["blue"]), ("yusuf_on_mutlu", "Yusuf", "9", R["orange"]), ("ayse_on_mutlu", "Ayşe", "8", R["pink"])]):
        x = 300 + i * 500
        s.ekle(sayi_balonu(x + 150, 250, yas, rk, 250))
        s.ekle(kisi(ad, x, 920, 440))
        s.ekle(ad_etiketi(x, 960, n, 46))
    return kaydet(s, K + "P30")

# ------------------------------------------------------------------ P31 buzdolabında Ece'nin haftalık kıyafet çizelgesi
def P31():
    s = Sahne(W, 860)
    s.ekle(rect(0, 0, W, 860, "#E6EEF2", sw=0))
    s.ekle(rect(40, 30, W - 80, 800, "#FFFFFF", rx=14, sw=3.5))
    s.ekle(yazi(800, 115, "Ece's Clothes This Week", 58, R["pink"], True))
    gun = [("Monday", "elbise", R["pink"]), ("Tuesday", "pantolon", R["blue"]), ("Wednesday", "etek", R["yellow"]), ("Thursday", "elbise", R["purple"]), ("Friday", "pantolon", R["green"])]
    cw = 298
    for i, (g, ad, rk) in enumerate(gun):
        x = 55 + i * cw
        s.ekle(rect(x + 5, 160, cw - 10, 640, "#FFFFFF", rx=14, sw=3), rect(x + 5, 160, cw - 10, 90, "#FDE3EE", rx=14, sw=3))
        s.ekle(yazi(x + cw / 2, 222, g, 46 if len(g) < 9 else 43, kalin=True))
        s.ekle(kiyafet(ad, x + cw / 2, 520, 280, rk))
    return kaydet(s, K + "P31")

# ------------------------------------------------------------------ P32 Kerem'in "All About Me" posteri
def P32():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#DDEFE0", sw=0), rect(50, 40, 1500, 920, "#FFFFFF", rx=20, sw=4))
    s.ekle(rect(50, 40, 1500, 130, R["green"], rx=20, sw=0), rect(50, 130, 1500, 40, R["green"], sw=0))
    s.ekle(yazi(800, 135, "All About Me", 72, "#FFFFFF", True))
    s.ekle(rect(110, 220, 430, 560, "#FFF4C2", rx=12, sw=3), parca("kerem_on_el_sallayan", 325, 760, yukseklik=500))
    s.ekle(yazi(325, 870, "Kerem", 62, kalin=True))
    satir = [("Age:", "7"), ("Hair:", "short"), ("I like:", "my blue T-shirt"), ("Party day:", "Sunday")]
    for i, (a, b) in enumerate(satir):
        y = 300 + i * 160
        s.ekle(yazi(610, y, a, 56, P["lacivert"], True, hiza="start"), yazi(610, y + 70, b, 56, hiza="start"))
    return kaydet(s, K + "P32")

# ------------------------------------------------------------------ P33 karlı park, montlu dört çocuk; öğretmen arıyor
def P33():
    s = Sahne(W, 1000)
    arka(s, "ap_park", W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#FFFFFF", sw=0, extra='opacity="0.4"'), rect(0, 870, W, 130, "#FFFFFF", sw=0))
    for i in range(36): s.ekle(circle(30 + (i * 173) % 1560, 30 + (i * 97) % 800, 9, "#FFFFFF", sw=1.5))
    for i, (ad, n) in enumerate([("yusuf_on_montlu_bereli", "Yusuf"), ("ayse_on_montlu_bereli", "Ayşe"), ("kerem_on_montlu_bereli", "Kerem"), ("ece_on_montlu_bereli", "Ece")]):
        x = 560 + i * 270
        s.ekle(kisi(ad, x, 900, 400), ad_etiketi(x, 950, n, 44))
    s.ekle(kisi("ogrt_k_yan_duz", 200, 960, 600))
    o, w, h = balon(40, 60, "I'm looking for a girl. She has a pink coat.", 46, 620, kuyruk=(230, 960 - 600 * 0.86))
    s.ekle(o)
    return kaydet(s, K + "P33")

# ------------------------------------------------------------------ P34 resim grafiği: bugün ne giyiyoruz
def P34():
    s = Sahne(W, 900)
    s.ekle(rect(0, 0, W, 900, "#FFFFFF", sw=0))
    s.ekle(yazi(800, 80, "What are we wearing today?", 56, P["lacivert"], True))
    rows = [("T-shirt", "tisort", R["blue"], 5), ("sweater", "kazak", R["red"], 7), ("dress", "elbise", R["pink"], 3)]
    for i, (ad, k, rk, n) in enumerate(rows):
        y = 210 + i * 200
        s.ekle(rect(40, y - 85, 1520, 170, "#F6F8FB" if i % 2 else "#FFFFFF", sw=3))
        s.ekle(yazi(70, y + 18, ad, 52, kalin=True, hiza="start"))
        for j in range(n): s.ekle(kiyafet(k, 400 + j * 160, y, 130, rk))
    s.ekle(rect(40, 790, 1520, 90, "#FFF4C2", rx=10, sw=3), kiyafet("tisort", 640, 835, 70, R["grey"]), yazi(700, 853, "= 1 child", 50, kalin=True, hiza="start"))
    return kaydet(s, K + "P34")

# ------------------------------------------------------------------ P35 kağıt torba kukla (burun yok)
def P35():
    s = Sahne(W, 1000)
    duvar_zemin(s, z=720, duvar="#F3EEE6", zemin="#E3CFA6")
    s.ekle(rect(200, 700, 1200, 40, P["ahsap"], rx=8, sw=3.5))
    cx, cy = 800, 400
    s.ekle(rect(cx - 260, cy - 300, 520, 620, "#D8B47E", rx=20, sw=4))
    for i in range(9):
        s.ekle(path(f"M{f(cx-230+i*58)},{f(cy-290)} q-20,-60 10,-110", "none", sw=1).replace('stroke-width="1"', 'stroke-width="18"').replace(f'stroke="{P["kontur"]}"', f'stroke="{R["orange"]}"'))
    s.ekle(ellipse(cx - 285, cy - 40, 40, 70, "#F1C6A0", sw=3.5), ellipse(cx + 285, cy - 40, 40, 70, "#F1C6A0", sw=3.5))
    s.ekle(circle(cx - 110, cy - 80, 55, "#FFFFFF", sw=4), circle(cx - 100, cy - 75, 24, "#2A2A2A", sw=0))
    s.ekle(circle(cx + 110, cy - 80, 55, "#FFFFFF", sw=4), circle(cx + 120, cy - 75, 24, "#2A2A2A", sw=0))
    s.ekle(path(f"M{f(cx-130)},{f(cy+90)} Q{f(cx)},{f(cy+200)} {f(cx+130)},{f(cy+90)}", "#C2453E", sw=4))
    s.ekle(parca("boya_kalemi", 1250, 690, yukseklik=150) if "boya_kalemi" in D else "", parca("silgi_kalem", 330, 690, yukseklik=120) if "silgi_kalem" in D else "")
    s.ekle(kisi("ece_on_gosteren", 1350, 990, 380) if False else "")
    return kaydet(s, K + "P35")

# ------------------------------------------------------------------ P36 üç fotoğraf: dede, baba, öğretmen
def P36():
    s = Sahne(W, 840)
    s.ekle(rect(0, 0, W, 840, "#EFE6DA", sw=0))
    for i, ad in enumerate(["baba_on_duz", "ogrt_e_on_duz", "dede_on_duz"]):
        x = 40 + i * 515
        s.ekle(rect(x, 30, 490, 780, "#FFFFFF", rx=8, sw=3), rect(x + 30, 60, 430, 690, "#E7F1F8", sw=2.5))
        s.ekle(kirp(f"ft{i}", x + 30, 60, 430, 690, parca(ad, x + 245, 745, yukseklik=660)))
        s.ekle(numara(x + 75, 105, i + 1, 40, P["acik_sari"], 52))
    return kaydet(s, K + "P36")

# ------------------------------------------------------------------ P37 buzdolabında üç not
def P37():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#EDE7DF", sw=0))
    s.ekle(rect(150, 20, 1300, 960, "#F4F6F8", rx=40, sw=4), line(150, 330, 1450, 330, sw=4), rect(1380, 120, 30, 160, P["gri"], rx=10, sw=3), rect(1380, 420, 30, 220, P["gri"], rx=10, sw=3))
    s.ekle(yazi(800, 170, "Ece's Party: Saturday", 60, R["red"], True))
    notlar = [("Sorry, I can't come.", "Yusuf", "#FFF2A8", -3), ("Yes! I can come!", "Ayşe", "#C8F0D0", 2), ("See you on Saturday!", "Kerem", "#CFE4FF", -2)]
    for i, (t, ad, rk, a) in enumerate(notlar):
        x = 210 + i * 400; y = 400
        g = rect(0, 0, 370, 460, rk, rx=6, sw=3)
        lines = sar(t, 50, 320)
        g += satirlar(185, 110, lines, 50)
        g += yazi(185, 400, ad, 54, P["lacivert"], True)
        g += circle(185, 10, 18, R["red"], sw=3)
        s.ekle(f'<g transform="translate({x},{y}) rotate({a} 185 230)">{g}</g>')
    return kaydet(s, K + "P37")

# ======================================================================= OYSS görselleri
# ------------------------------------------------------------------ P38 Yusuf, numaralı oklar (1 head, 2 arm, 3 hand, 4 leg)
def P38():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#F1F7EC", sw=0))
    cx, yb, B = 800, 960, 860
    s.ekle(parca("yusuf_on_duz", cx, yb, yukseklik=B))
    # yusuf_on_duz oranları (kerem ile aynı kadro ölçüsü)
    hedef = [(1, (-.01, .95), (330, 120)), (2, (-.15, .56), (330, 470)), (3, (.15, .36), (1270, 560)), (4, (.05, .2), (1270, 820))]
    for n, (rx, ry), (bx, by) in hedef:
        tx, ty = kerem_nokta(cx, yb, B, rx, ry)
        s.ekle(nokta_ok(bx + (40 if bx < cx else -40), by, tx, ty))
        s.ekle(numara(bx, by, n, 44, P["acik_sari"], 56))
    return kaydet(s, K + "P38")

# ------------------------------------------------------------------ P39 tatil bavulu (1 sun hat, 2 shorts, 3 sandals, 4 mittens)
def P39():
    s = Sahne(W, 1000)
    arka(s, "ap_yatak_oda", W, 1000, dx=-200)
    s.ekle(rect(250, 300, 1100, 120, R["orange"], rx=24, sw=4), rect(250, 400, 1100, 520, "#F6A65B", rx=24, sw=4), rect(290, 440, 1020, 440, "#FFF1DE", rx=14, sw=3))
    s.ekle(rect(560, 330, 480, 40, "#C9731F", rx=10, sw=3))
    esya = [("gunes_sapkasi", 430, 620, 170), ("sort", 680, 640, 210), ("sandalet", 930, 640, 190), ("eldiven_kis", 1170, 640, 190)]
    for i, (ad, x, y, h) in enumerate(esya):
        s.ekle(parca(ad, x, y + h / 2, yukseklik=h))
        s.ekle(numara(x, 800, i + 1, 42, P["acik_sari"], 54))
    s.ekle(rect(60, 60, 520, 170, "#FFFFFF", rx=16, sw=3), yazi(320, 130, "Beach holiday!", 52, R["blue"], True), gunes(320, 190, 22) if False else "")
    s.ekle(yazi(320, 200, "hot and sunny", 46))
    return kaydet(s, K + "P39")

# ------------------------------------------------------------------ P40 grafik: en sevilen giysi
def P40():
    def ciz(fig, ax):
        ad = ["T-shirt", "dress", "sweater", "trousers"]; n = [6, 4, 3, 7]
        ax.bar(ad, n, color=["#2F6FD0", "#F48FBF", "#D9302C", "#3BA346"], edgecolor="#333333", linewidth=1.5, width=0.6)
        ax.set_yticks(range(0, 9)); ax.set_ylim(0, 8)
        ax.set_ylabel("Number of children", fontsize=22, fontweight="bold")
        ax.set_title("Our Favourite Clothes", fontsize=26, fontweight="bold")
        ax.tick_params(labelsize=22); ax.grid(axis="y", alpha=0.35)
        for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    uri, (pw, ph) = grafik_png(ciz, 9, 6, 200)
    Hh = int(1600 * ph / pw)
    s = Sahne(W, Hh); s.ekle(gomulu_resim(uri, 0, 0, W, Hh))
    return kaydet(s, K + "P40")

# ------------------------------------------------------------------ P41 Kerem'in partisi: 8 mum, Ayşe hediyeyle geliyor (? balonu)
def P41():
    s = Sahne(W, 1000)
    arka(s, "ap_salon", W, 1000, dx=-150)
    s.ekle(flama_dizisi(80, 50, 1520, 50, n=14, sarkma=30))
    s.ekle(masa(560, 700, 520, 990), pasta(820, 700, 300, 8))
    s.ekle(kisi("kerem_on_mutlu", 380, 985, 430))
    s.ekle(parca("ayse_yan_duz", 1300, 985, yukseklik=430, ayna=True), hediye(1190, 830, 100, R["green"], R["red"]))
    s.ekle(soru_balonu(1150, 230, 240, 130, kuyruk=(1290, 985 - 430 * 0.82)))
    s.ekle(balon_r(120, 250, 55, R["blue"], 200), balon_r(220, 300, 55, R["pink"], 160))
    return kaydet(s, K + "P41")

# ------------------------------------------------------------------ P42 tablo: bugün kim ne giyiyor (Ece, Yusuf, Ayşe)
def P42():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#F3F8EE", sw=0))
    s.ekle(yazi(800, 90, "What are you wearing today?", 56, P["lacivert"], True))
    sut = [("T-shirt", "tisort"), ("sweater", "kazak"), ("skirt", "etek"), ("trousers", "pantolon")]
    ver = {"Ece": [1, 0, 1, 0], "Yusuf": [0, 1, 0, 1], "Ayşe": [1, 0, 1, 0]}
    x0, y0, cw0, cw, bh, ch = 60, 140, 400, 275, 230, 175
    s.ekle(rect(x0, y0, cw0, bh, "#FFFFFF", sw=3))
    for j, (ad, pr) in enumerate(sut):
        x = x0 + cw0 + j * cw
        s.ekle(rect(x, y0, cw, bh, "#D7EBC9", sw=3), parca(pr, x + cw / 2, y0 + 150, yukseklik=120))
        s.ekle(yazi(x + cw / 2, y0 + 212, ad, 46, kalin=True))
    for i, (n, v) in enumerate(ver.items()):
        y = y0 + bh + i * ch
        s.ekle(rect(x0, y, cw0, ch, "#FFF8E6", sw=3), yuz(n.lower().replace("ş", "s"), x0 + 85, y + ch / 2, 62), yazi(x0 + 160, y + ch / 2 + 17, n, 48, kalin=True, hiza="start"))
        for j, d in enumerate(v):
            x = x0 + cw0 + j * cw
            s.ekle(rect(x, y, cw, ch, "#FFFFFF", sw=3), tik(x + cw / 2, y + ch / 2, 44) if d else carpi(x + cw / 2, y + ch / 2, 38))
    return kaydet(s, K + "P42")

# ------------------------------------------------------------------ P43 tek canavar (4 göz, 2 kol, 3 bacak, 2 kulak)
def P43():
    s = Sahne(W, 900)
    s.ekle(rect(0, 0, W, 900, "#EEF2FA", sw=0), rect(0, 800, W, 100, P["cimen"], sw=0))
    s.ekle(canavar(800, 830, 760, "#F2B36B", goz=4, kol=2, bacak=3, kulak=2))
    s.ekle(etiket(800, 90, "This is Momo!", 56, "#FFFFFF"))
    s.ekle(kisi("yusuf_on_gosteren", 1350, 880, 420, ayna=True))
    return kaydet(s, K + "P43")

# ------------------------------------------------------------------ P44 üç günlük hava durumu panosu
def P44():
    s = Sahne(W, 800)
    s.ekle(rect(0, 0, W, 800, "#C9A27A", sw=0), rect(30, 30, W - 60, 740, "#F4E9D4", sw=3))
    s.ekle(yazi(800, 115, "Weather Board", 60, P["lacivert"], True))
    for i, (g, t) in enumerate([("Monday", "rainy"), ("Tuesday", "sunny"), ("Wednesday", "snowy")]):
        x = 70 + i * 490
        s.ekle(rect(x, 160, 460, 570, "#FFFFFF", rx=16, sw=3), rect(x, 160, 460, 100, P["acik_mavi"], rx=16, sw=3))
        s.ekle(yazi(x + 230, 228, g, 52, kalin=True))
        s.ekle(hava_ikon(t, x + 230, 470, 170))
    return kaydet(s, K + "P44")

# ------------------------------------------------------------------ P45 Ayşe'nin davetiyesi
def P45():
    s = Sahne(W, 1000)
    s.ekle(rect(0, 0, W, 1000, "#EAF6F1", sw=0))
    s.ekle(kart_cerceve(220, 40, 1160, 920, "#FFFFFF", R["green"], 30, 10))
    s.ekle(rect(220, 40, 1160, 150, R["green"], rx=30, sw=0), rect(220, 150, 1160, 40, R["green"], sw=0))
    s.ekle(yazi(800, 140, "Come to my party!", 72, "#FFFFFF", True))
    for i, t in enumerate(["Hello! I'm Ayşe.", "I'm nine.", "My party is on Sunday.", "See you!"]):
        s.ekle(yazi(320, 320 + i * 120, t, 60, hiza="start"))
    s.ekle(yazi(320, 840, "Ayşe", 64, R["green"], True, italik=True, hiza="start"))
    s.ekle(pasta(1170, 820, 250, 9), balon_r(1130, 360, 55, R["purple"], 120), balon_r(1250, 330, 55, R["orange"], 150))
    return kaydet(s, K + "P45")

# ------------------------------------------------------------------ P46 aile fotoğrafı: baba uzun, Yusuf kısa, kedi küçük, köpek büyük
def P46():
    s = Sahne(W, 1000)
    arka(s, "ap_park", W, 1000)
    s.ekle(kisi("baba_on_duz", 500, 940, 650), kisi("yusuf_on_duz", 800, 940, 400))
    s.ekle(parca("kopek", 1150, 940, yukseklik=300), parca("kedi", 1430, 940, yukseklik=150))
    for x, n in ((500, "Dad"), (800, "Yusuf"), (1150, "Max"), (1430, "Tom")):
        s.ekle(ad_etiketi(x, 965, n, 44))
    return kaydet(s, K + "P46")

# ------------------------------------------------------------------ P47 iki kareli çizgi roman: Ece'nin doğum günü
def P47():
    s = Sahne(W, 900)
    def p1():
        o = [rect(-5, -5, 790, 870, "#FBF1F4", sw=0), rect(-5, 640, 790, 230, P["ahsap"], sw=0)]
        o.append(masa(200, 560, 380, 840)); o.append(pasta(390, 560, 230, 7))
        o.append(kisi("kerem_yan_duz", 130, 850, 380)); o.append(kisi("ece_yan_duz", 660, 850, 360, ayna=True))
        b, w, h = balon(20, 40, "How old are you, Ece?", 46, 420, kuyruk=(140, 850 - 380 * 0.82)); o.append(b)
        o.append(soru_balonu(520, 210, 200, 120, kuyruk=(655, 850 - 360 * 0.8)))
        return o
    def p2():
        o = [rect(-5, -5, 790, 870, "#EEF5FA", sw=0), rect(-5, 640, 790, 230, P["ahsap"], sw=0)]
        o.append(kisi("kerem_yan_duz", 250, 850, 380)); o.append(hediye(380, 640, 110, R["purple"], R["yellow"]))
        o.append(kisi("ece_yan_duz", 560, 850, 360, ayna=True))
        b, w, h = balon(20, 40, "This is for you!", 46, 420, kuyruk=(260, 850 - 380 * 0.82)); o.append(b)
        o.append(soru_balonu(520, 210, 200, 120, kuyruk=(555, 850 - 360 * 0.8)))
        return o
    panel(s, 10, 15, 780, 870, p1()); panel(s, 810, 15, 780, 870, p2())
    s.ekle(numara(740, 830, 1, 36, P["acik_sari"], 46), numara(1540, 830, 2, 36, P["acik_sari"], 46))
    return kaydet(s, K + "P47")


if __name__ == "__main__":
    sec = sys.argv[1:]
    for ad in sorted(k for k in list(globals()) if k.startswith("P") and k[1:].isdigit()):
        if not sec or ad in sec:
            globals()[ad]()
