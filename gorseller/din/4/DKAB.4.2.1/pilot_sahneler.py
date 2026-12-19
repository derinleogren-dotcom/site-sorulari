"""DKAB.4.2.1 İslam'ın inanç esaslarını sıralar · PİLOT görselleri (19.12.2026).
Kurallar: insan figürü yok, melek tasviri yok; etiket/başlık/tablo yazıları kodla görselin içine yazılır (DejaVu Sans).
Tuval 1200 birim genişlik (A4 iki sütunlu baskıda ~80 mm) -> yazı boyu en az 34-36 birim.
Çalıştır:  python3 -I pilot_sahneler.py [P01 P02 ...]
"""
import sys, os, math, html
sys.path.insert(0, "/mnt/project-files/gorseller/din")
from _ortak import *                       # Sahne, P, parca, rect, circle, line, path, DIN, ok, egri_ok, ...
from vektorkit.nesne import mantar_pano, raptiye, spiral_defter, kalem as kalem_c
from PIL import ImageFont
sys.path.insert(0, "/home/user/site-sorulari/gorseller/din/4")
from _din4 import deniz_feneri, rahle, mushaf, takvim, yildiz5

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "DKAB.4.2.1"
W = 1200
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_F = {False: ImageFont.truetype(FONT, 100), True: ImageFont.truetype(FONTB, 100)}
KONTUR = "#3A3A3A"; YAZI = "#22262B"
RENK6 = ["#0f8b8d", "#4A7FC1", "#8A6BB8", "#E07A3F", "#6BAA5A", "#C9A13B"]
ACIK6 = ["#D7F0F0", "#DCE8F6", "#E9E1F4", "#FBE3D3", "#E1F0DA", "#F6EDCF"]
ESAS = ["Allah'a iman", "Meleklere iman", "Kitaplara iman", "Peygamberlere iman", "Ahiret gününe iman", "Kader ve kazaya iman"]

# ------------------------------------------------------------------ yazı
def olc(s, fs, b=False): return _F[b].getlength(s) * fs / 100
def esc(s): return html.escape(s, quote=False)

def T(x, y, s, fs=40, renk=YAZI, anc="middle", b=False, aci=0, extra=""):
    """Tek satır yazı; y = taban çizgisi."""
    rot = f' transform="rotate({aci} {f(x)} {f(y)})"' if aci else ""
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="DejaVu Sans" font-size="{f(fs)}" fill="{renk}" '
            f'text-anchor="{anc}" font-weight="{"bold" if b else "normal"}"{rot} {extra}>{esc(s)}</text>')

def sar(s, fs, w, b=False):
    out = []
    for para in s.split("\n"):
        sat = ""
        for k in para.split(" "):
            dene = (sat + " " + k).strip()
            if olc(dene, fs, b) <= w or not sat: sat = dene
            else: out.append(sat); sat = k
        out.append(sat)
    return out

def TK(x, y, w, h, s, fs=40, renk=YAZI, b=False, hiza="middle", min_fs=30, ara=1.25, dikey="orta"):
    """Kutuya sığdırılmış, satırlara bölünmüş yazı (gerekirse küçülür)."""
    while True:
        sat = sar(s, fs, w, b)
        if (len(sat) * fs * ara <= h and all(olc(l, fs, b) <= w for l in sat)) or fs <= min_fs: break
        fs -= 1
    top = len(sat) * fs * ara
    y0 = y + (h - top) / 2 if dikey == "orta" else y
    xx = x + w / 2 if hiza == "middle" else (x if hiza == "start" else x + w)
    return "".join(T(xx, y0 + fs * ara * i + fs * 0.95, l, fs, renk, hiza, b) for i, l in enumerate(sat))

def kart(x, y, w, h, s, dolgu="#FFFFFF", kenar=KONTUR, fs=40, b=False, rx=16, renk=YAZI, sw=3, pad=16, golge=True, hiza="middle", aci=0, dash=""):
    g = ""
    if golge: g += f'<rect x="{f(x+7)}" y="{f(y+8)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="#000" opacity="0.12"/>'
    g += f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{dolgu}" stroke="{kenar}" stroke-width="{sw}" {dash}/>'
    g += TK(x + pad, y + pad * 0.6, w - 2 * pad, h - pad * 1.2, s, fs, renk, b, hiza, min_fs=24)
    if aci: g = f'<g transform="rotate({aci} {f(x+w/2)} {f(y+h/2)})">{g}</g>'
    return g

def tablo(x, y, gen, rh, bas, satirlar, fs=36, bas_renk=None, bas_yazi="#FFFFFF", zebra="#F1F8F8", hiza=None, bas_h=None, kenar="#5E6670"):
    """gen: sütun genişlikleri; satirlar: hücre metinleri listesi. Hücre değeri ('✓') tik, ('✗') çarpı çizer."""
    bas_renk = bas_renk or DIN["ana"]; bh = bas_h or rh
    g = []; tw = sum(gen)
    g.append(f'<rect x="{f(x+6)}" y="{f(y+8)}" width="{f(tw)}" height="{f(bh+rh*len(satirlar))}" fill="#000" opacity="0.10"/>')
    xx = x
    for j, c in enumerate(gen):
        g.append(rect(xx, y, c, bh, bas_renk, sw=2.5))
        if bas[j]: g.append(TK(xx + 8, y + 4, c - 16, bh - 8, bas[j], fs, bas_yazi, True, min_fs=28))
        xx += c
    for i, row in enumerate(satirlar):
        yy = y + bh + i * rh; xx = x
        for j, c in enumerate(gen):
            g.append(rect(xx, yy, c, rh, zebra if i % 2 else "#FFFFFF", sw=2.5))
            v = row[j]
            if v == "✓": g.append(tik(xx + c / 2, yy + rh / 2, min(c, rh) / 110))
            elif v == "✗": g.append(carpi(xx + c / 2, yy + rh / 2, min(c, rh) / 130))
            elif v == "—": g.append(line(xx + c / 2 - 16, yy + rh / 2, xx + c / 2 + 16, yy + rh / 2, sw=4, color="#A7AFB8"))
            elif v:
                h_ = (hiza[j] if hiza else ("start" if j == 0 else "middle"))
                g.append(TK(xx + 14, yy + 3, c - 28, rh - 6, v, fs, YAZI, False, h_, min_fs=26))
            xx += c
    return "".join(g)

def tik(cx, cy, r=1.0, renk="#3E8E41"):
    return f'<path d="M{f(cx-26*r)},{f(cy)} L{f(cx-8*r)},{f(cy+20*r)} L{f(cx+28*r)},{f(cy-22*r)}" fill="none" stroke="{renk}" stroke-width="{f(9*r)}" stroke-linecap="round" stroke-linejoin="round"/>'
def carpi(cx, cy, r=1.0, renk="#D9574F"):
    a = 20 * r
    return f'<path d="M{f(cx-a)},{f(cy-a)} L{f(cx+a)},{f(cy+a)} M{f(cx+a)},{f(cy-a)} L{f(cx-a)},{f(cy+a)}" stroke="{renk}" stroke-width="{f(8*r)}" stroke-linecap="round"/>'

# ------------------------------------------------------------------ mekân ve nesneler
def duvar(H, renk="#F5EEDF", zemin_y=None, zemin="#D9B98C", supurge=True):
    zy = zemin_y if zemin_y is not None else H - 90
    g = [rect0(-5, -5, W + 10, H + 10, renk), rect0(-5, zy, W + 10, H - zy + 10, zemin)]
    if supurge: g.append(rect(-5, zy - 16, W + 10, 16, "#B98C5A", sw=2))
    for i in range(0, W, 120): g.append(line(i, zy + 20, i - 60, H + 5, sw=2, color="#C4A273"))
    return "".join(g)

def masa_zemin(H, renk="#E3C79B", koyu="#CFAE7B"):
    g = [rect0(-5, -5, W + 10, H + 10, renk)]
    for i in range(1, 9):
        y = i * H / 9
        g.append(f'<path d="M-5,{f(y)} Q{W*0.3},{f(y-10)} {W*0.6},{f(y+6)} T{W+5},{f(y-4)}" stroke="{koyu}" stroke-width="3" fill="none"/>')
    return "".join(g)

def tahta(x, y, w, h, renk="#2F5D4A"):
    return (rect(x - 18, y - 18, w + 36, h + 36, "#9C6B3E", rx=8) + rect(x, y, w, h, renk, rx=4) +
            rect(x + 40, y + h + 14, w - 80, 16, "#B98C5A", rx=4) + rect(x + w - 220, y + h + 4, 60, 12, "#FFFFFF", rx=3, sw=1.5) +
            rect(x + w - 140, y + h + 4, 70, 14, "#F7C948", rx=3, sw=1.5))

def kagit(x, y, w, h, dolgu="#FFFFFF", aci=0, rapt=True, ic=""):
    g = f'<rect x="{f(x+6)}" y="{f(y+8)}" width="{f(w)}" height="{f(h)}" fill="#000" opacity="0.13"/>' + rect(x, y, w, h, dolgu, sw=2.5) + ic
    if rapt: g += raptiye(x + w / 2, y + 22, "#D9574F")
    if aci: g = f'<g transform="rotate({aci} {f(x+w/2)} {f(y+h/2)})">{g}</g>'
    return g

def yapiskan(x, y, w, h, s, renk="#FBE38E", fs=34, aci=-3):
    g = (f'<rect x="{f(x+5)}" y="{f(y+7)}" width="{f(w)}" height="{f(h)}" fill="#000" opacity="0.12"/>' + rect(x, y, w, h, renk, sw=2) +
         rect(x + w * 0.3, y - 14, w * 0.4, 30, "#FFFFFF", sw=0, extra='opacity="0.7"') + TK(x + 14, y + 12, w - 28, h - 24, s, fs, "#3a2f10", True))
    return f'<g transform="rotate({aci} {f(x+w/2)} {f(y+h/2)})">{g}</g>'

def defter_sayfa(x, y, w, h, cizgi=62, ilk=150, kenar_x=110):
    g = [f'<rect x="{f(x+7)}" y="{f(y+9)}" width="{f(w)}" height="{f(h)}" rx="10" fill="#000" opacity="0.13"/>', rect(x, y, w, h, "#FFFFFF", rx=10, sw=3)]
    yy = y + ilk
    while yy < y + h - 20:
        g.append(line(x + 10, yy, x + w - 10, yy, sw=2, color="#9CC3E6")); yy += cizgi
    g.append(line(x + kenar_x, y + 8, x + kenar_x, y + h - 8, sw=2.5, color="#E88C8C"))
    for i in range(int(h / 70)):
        cy = y + 40 + i * 70
        g.append(circle(x - 4, cy, 13, "#FFFFFF", sw=2.5) + f'<path d="M{f(x-22)},{f(cy)} Q{f(x-4)},{f(cy-24)} {f(x+14)},{f(cy)}" stroke="#8B9199" stroke-width="5" fill="none"/>')
    return "".join(g)

def telefon(x, y, w, h, baslik):
    g = [f'<rect x="{f(x+8)}" y="{f(y+10)}" width="{f(w)}" height="{f(h)}" rx="56" fill="#000" opacity="0.15"/>',
         rect(x, y, w, h, "#2E3440", rx=56), rect(x + 22, y + 70, w - 44, h - 120, "#EAF2EC", rx=10),
         rect(x + w / 2 - 60, y + 28, 120, 16, "#4C566A", rx=8), rect(x + 22, y + 70, w - 44, 92, DIN["koyu"], rx=10),
         circle(x + 80, y + 116, 30, "#F6EDCF", sw=2), T(x + 80, y + 129, baslik[0], 34, DIN["koyu"], b=True),
         T(x + 128, y + 128, baslik, 38, "#FFFFFF", "start", True), rect(x + w / 2 - 70, y + h - 34, 140, 10, "#7B8494", rx=5)]
    return "".join(g)

def balon_m(x, y, w, s, sag=False, fs=34, renk=None):
    """Sohbet balonu; yükseklik metne göre. (svg, yükseklik) döner."""
    sat = sar(s, fs, w - 40)
    h = len(sat) * fs * 1.25 + 30
    d = renk or ("#CDEFD3" if sag else "#FFFFFF")
    g = rect(x, y, w, h, d, rx=22, sw=2.5)
    tx = x + 20
    for i, l in enumerate(sat): g += T(tx, y + 18 + fs * 1.25 * i + fs * 0.92, l, fs, YAZI, "start")
    return g, h

def kitap_sirt(x, zemin, w, h, renk, yazi, fs=34, yazi_renk="#FFFFFF", bant="#F7C948"):
    g = rect(x, zemin - h, w, h, renk, rx=6) + rect(x, zemin - h + 30, w, 12, bant, sw=0) + rect(x, zemin - 52, w, 12, bant, sw=0)
    cx, cy = x + w / 2, zemin - h / 2
    while olc(yazi, fs, True) > h - 110 and fs > 24: fs -= 1
    g += T(cx, cy + fs * 0.35, yazi, fs, yazi_renk, b=True, aci=-90)
    return g

def bayrak_seridi(y, n=12, renkler=None):
    renkler = renkler or RENK6
    g = [f'<path d="M-5,{y} Q{W/2},{y+50} {W+5},{y}" stroke="#6E4A2C" stroke-width="3" fill="none"/>']
    for i in range(n):
        x = 40 + i * (W - 80) / (n - 1); yy = y + 50 * (1 - ((x - W / 2) / (W / 2)) ** 2) * 0.98
        g.append(f'<polygon points="{f(x-24)},{f(yy)} {f(x+24)},{f(yy)} {f(x)},{f(yy+46)}" fill="{renkler[i % len(renkler)]}" stroke="{KONTUR}" stroke-width="2"/>')
    return "".join(g)

def kaydet_(s, ad):
    yol = os.path.join(OUT, f"{KOD}_{ad}"); s.kaydet(yol); print("ok", ad)

# ================================================================== SAHNELER (test)
def P01():  # sınıf tahtası: inanç esasları listesi + anlatım sırası kâğıdı
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, zemin_y=760))
    s.ekle(tahta(50, 60, 720, 560))
    s.ekle(T(410, 130, "İSLAM'IN İNANÇ ESASLARI", 42, "#F7E27A", b=True), line(110, 152, 710, 152, sw=3, color="#F7E27A"))
    for i, e in enumerate(ESAS): s.ekle(T(110, 228 + i * 70, f"{i+1}. {e}", 42, "#FFFFFF", "start"))
    s.ekle(kagit(830, 120, 330, 430, "#FFFDF4", ic=
        T(995, 200, "Anlatım sırası", 38, DIN["koyu"], b=True) +
        tablo(855, 230, [170, 110], 70, ["Öğrenci", "Sıra"], [["Ece", "2"], ["Kerem", "6"], ["Ayşe", "4"], ["Yusuf", "1"]], fs=34)))
    s.ekle(p("saat_duvar", 995, 105, h=0.1) if False else "")
    s.ekle(rect(300, 700, 600, 30, "#9C6B3E", rx=4), rect(330, 730, 30, 100, "#7A5230"), rect(840, 730, 30, 100, "#7A5230"))
    s.ekle(p("kitap_yigini", 420, 702, h=110), p("kalemlik", 760, 702, h=120))
    kaydet_(s, "P01")

def P02():  # kütüphane rafı: kitap sırtlarında adlar
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#EEF3F1", zemin_y=790))
    s.ekle(rect(60, 70, 1080, 700, "#A8743F", rx=6), rect(85, 95, 1030, 650, "#E7CFA6", rx=4))
    s.ekle(rect(85, 330, 1030, 26, "#A8743F"), rect(85, 720, 1030, 26, "#A8743F"))
    s.ekle(p("kitap_yigini", 230, 330, h=150), p("saksi_bitki", 600, 330, h=1) if False else "", p("eski_kitap", 560, 330, h=150), p("tezhip_motif", 900, 325, h=190))
    kit = [("TEVRAT", "#8A5A35", 560), ("SÖZLÜK", "#D9574F", 500), ("ZEBUR", "#4A7FC1", 520), ("ATLAS", "#6BAA5A", 540),
           ("İNCİL", "#8A6BB8", 560), ("MASALLAR", "#E07A3F", 480), ("KUR'AN-I KERİM", "#1F6B4F", 640 - 280 + 280 - 0), ("ANSİKLOPEDİ", "#34507A", 560)]
    x = 110
    for ad, r, h in kit:
        h = min(h, 350); w_ = 118
        s.ekle(kitap_sirt(x, 720, w_, h, r, ad, fs=34)); x += w_ + 8
    kaydet_(s, "P02")

def P03():  # Ece'nin ödev defteri (sıra hatalı) + öğretmen notu
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(defter_sayfa(120, 50, 760, 760, cizgi=82, ilk=190))
    s.ekle(T(500, 120, "Ödev: İnanç esaslarını sırala", 40, DIN["koyu"], b=True), T(840, 172, "12 Kasım", 32, "#5E6670", "end"))
    liste = ["Allah'a iman", "Kitaplara iman", "Meleklere iman", "Peygamberlere iman", "Ahiret gününe iman", "Kader ve kazaya iman"]
    for i, e in enumerate(liste):
        yy = 190 + 82 * (i + 1) - 16
        s.ekle(T(200, yy, f"{i+1}.", 40, "#2B4C7E", "end", True), T(250, yy, e, 42, "#2B4C7E", "start"))
    s.ekle(yapiskan(880, 120, 280, 230, "Listede bir sıra hatası var!", "#FBE38E", 36, aci=5))
    s.ekle(kalem_c(900, 700, 1120, 520), p("silgi_kalem", 1030, 800, h=1) if False else "")
    kaydet_(s, "P03")

def P04():  # dört yarışma kartı
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#DCE9F2", "#C8DAE7"))
    s.ekle(rect(200, 18, 800, 76, DIN["ana"], rx=38), T(600, 70, "Bilgi Yarışması · 1. Tur", 40, "#FFFFFF", b=True))
    kartlar = {"Ece": [0, 1, 2, 3, 5, 4], "Kerem": [0, 2, 1, 3, 4, 5], "Ayşe": [0, 1, 2, 3, 4, 5], "Yusuf": [0, 1, 3, 2, 4, 5]}
    poz = [(40, 120), (620, 120), (40, 510), (620, 510)]
    for (x, y), (ad, sira), r, a in zip(poz, kartlar.items(), [RENK6[1], RENK6[3], RENK6[2], RENK6[4]], [-1.5, 1.2, 1, -1]):
        g = (f'<rect x="{x+7}" y="{y+9}" width="540" height="370" rx="18" fill="#000" opacity="0.12"/>' + rect(x, y, 540, 370, "#FFFFFF", rx=18) +
             rect(x, y, 540, 66, r, rx=18) + rect0(x + 1.5, y + 40, 537, 26, r) + T(x + 270, y + 48, f"{ad}'in kartı" if ad != "Ayşe" else "Ayşe'nin kartı", 36, "#FFFFFF", b=True))
        if ad == "Kerem": g = g.replace("Kerem'in kartı", "Kerem'in kartı")
        for i, k in enumerate(sira): g += T(x + 40, y + 118 + i * 47, f"{i+1}. {ESAS[k]}", 35, YAZI, "start")
        s.ekle(f'<g transform="rotate({a} {x+270} {y+185})">{g}</g>')
    kaydet_(s, "P04")

def P05():  # domino zinciri
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6F0E0", "#D2E3C8"))
    s.ekle(kart(60, 24, 1080, 110, "Kural: Bir taşın sağ yarısı, sonraki taşın sol yarısıyla aynıdır.", "#FFFFFF", DIN["ana"], 36, True, golge=False))
    taslar = [("Allah'a iman", "Meleklere iman"), ("Meleklere iman", "Kitaplara iman"), ("Kitaplara iman", "Peygamberlere iman"),
              ("Peygamberlere iman", "?"), ("Ahiret gününe iman", "Kader ve kazaya iman")]
    poz = [(60, 180), (640, 180), (640, 410), (60, 410), (60, 640)]
    dw, dh = 540, 180
    poz = [(30, 180), (630, 180), (630, 410), (30, 410), (30, 640)]
    for i, ((a, b), (x, y)) in enumerate(zip(taslar, poz)):
        s.ekle(f'<rect x="{x+7}" y="{y+9}" width="{dw}" height="{dh}" rx="22" fill="#000" opacity="0.14"/>', rect(x, y, dw, dh, "#FFFDF6", rx=22, sw=3.5),
               line(x + dw / 2, y + 16, x + dw / 2, y + dh - 16, sw=4, color=KONTUR), circle(x + dw / 2, y + dh / 2, 8, "#C9A13B", sw=2))
        for j, t in enumerate((a, b)):
            hx = x + j * dw / 2
            if t == "?": s.ekle(soru_kutusu(hx + 30, y + 30, dw / 2 - 60, dh - 60), T(hx + dw / 4, y + dh / 2 + 26, "?", 72, DIN["koyu"], b=True))
            else: s.ekle(TK(hx + 14, y + 18, dw / 2 - 28, dh - 36, t.replace(" iman", "\niman"), 34, YAZI, False, min_fs=26))
    s.ekle(ok(565, 270, 635, 270, sw=6), ok(890, 362, 890, 406, sw=6), ok(635, 500, 565, 500, sw=6), ok(310, 592, 310, 636, sw=6))
    s.ekle(p("kalemlik", 900, 820, h=150))
    kaydet_(s, "P05")

def P06():  # meleklerin görevleri eşleştirme çalışma kâğıdı (Kerem'in çizgileri)
    H = 880; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(kagit(40, 30, 1120, 820, "#FFFFFF", rapt=False))
    s.ekle(T(600, 100, "Meleklerin Görevleri · Eşleştir", 42, DIN["koyu"], b=True), T(1120, 160, "Ad: Kerem", 34, "#5E6670", "end"))
    sol = ["Cebrail", "Mikail", "İsrafil", "Azrail"]
    sag = ["Doğa olaylarını yönetmek", "Vahiy getirmek", "Can almak", "Sûr'a üflemek"]
    cizgi = {0: 1, 1: 3, 2: 0, 3: 2}
    ys = [220 + i * 150 for i in range(4)]
    for i, t in enumerate(sol): s.ekle(kart(90, ys[i], 300, 100, t, ACIK6[i], RENK6[i], 40, True, golge=False), circle(392, ys[i] + 50, 11, KONTUR))
    for i, t in enumerate(sag): s.ekle(kart(700, ys[i], 420, 100, t, "#FFFDF4", KONTUR, 36, golge=False), circle(698, ys[i] + 50, 11, KONTUR))
    for a, b in cizgi.items(): s.ekle(line(392, ys[a] + 50, 698, ys[b] + 50, sw=5, color="#5E6670"))
    kaydet_(s, "P06")

def P07():  # Kerem'in tekrar çizelgesi
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1F6", zemin_y=900, supurge=False))
    s.ekle(mantar_pano(20, 20, 1160, 820))
    rows = {0: [1, 0, 0, 1, 0, 0], 1: [0, 1, 0, 0, 1, 0], 2: [0, 0, 1, 0, 0, 1], 3: [0, 0, 0, 0, 0, 0], 4: [1, 0, 0, 0, 0, 1], 5: [0, 1, 0, 1, 0, 0]}
    sat = [[ESAS[i]] + ["✓" if v else "—" for v in rows[i]] for i in range(6)]
    ic = T(600, 150, "Kerem'in Tekrar Çizelgesi", 42, DIN["koyu"], b=True) + tablo(80, 185, [400, 105, 105, 105, 105, 105, 105], 76,
          ["İnanç esası", "Pzt", "Sal", "Çar", "Per", "Cum", "Cmt"], sat, fs=34)
    s.ekle(kagit(60, 70, 1080, 750, "#FFFFFF", ic=ic))
    s.ekle(tik(560, 762, 0.7), T(590, 775, "tekrar ettim", 32, "#3A3A3A", "start"), line(820, 765, 852, 765, sw=4, color="#A7AFB8"), T(870, 775, "tekrar etmedim", 32, "#3A3A3A", "start"))
    kaydet_(s, "P07")

def kutu_kasa(x, zemin, w, h, renk, etiket, kartlar, fs=34):
    g = []; cw = (w - 20) / 2
    for i, k in enumerate(kartlar):
        r_, c_ = divmod(i, 2)
        cx = x + 10 + c_ * cw if len(kartlar) - r_ * 2 > 1 else x + w / 2 - cw / 2
        g.append(kart(cx + 6, zemin - h - 300 + r_ * 135, cw - 12, 115, k, "#FFFFFF", RENK6[(i + (2 if w < 540 else 0)) % 6], fs, True, aci=[-3, 2, 2, -2][i % 4]))
    g.append(f'<polygon points="{x},{zemin-h} {x+w},{zemin-h} {x+w-30},{zemin} {x+30},{zemin}" fill="{renk}" stroke="{KONTUR}" stroke-width="3"/>')
    g.append(rect(x + 40, zemin - h + 40, w - 80, 80, "#FFFFFF", rx=12) + TK(x + 50, zemin - h + 44, w - 100, 72, etiket, 36, KONTUR, True))
    return "".join(g)

def P08():  # iki kutuya kart ayırma (Ayşe)
    H = 700; s = Sahne(W, H); s.ekle(duvar(H, "#F4F0FA", zemin_y=590))
    s.ekle(kutu_kasa(30, 680, 560, 280, "#9CC8E0", "İNANÇ ESASLARI", ["Allah'a iman", "Kitaplara iman", "Namaz kılmak", "Ahiret gününe iman"], 32))
    s.ekle(kutu_kasa(620, 680, 550, 280, "#F4C27A", "İSLAM'IN ŞARTLARI", ["Oruç tutmak", "Zekât vermek", "Hacca gitmek"], 32))
    kaydet_(s, "P08")

def P09():  # telefon: Ayşe ile dedesinin yazışması
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    x, y, w, h = 290, 20, 620, 860
    s.ekle(telefon(x, y, w, h, "Dedem"))
    yy = y + 180
    msj = [(True, "Dede, bugün bir inanç esasını öğrendik ama adını unuttum."), (False, "Neler öğrendin, yaz bakalım."),
           (True, "Onlar Allah'ın elçileri. İnsanlara doğru yolu göstermişler."),
           (True, "İlki Hz. Âdem, sonuncusu Hz. Muhammed (sav).")]
    for sag, t in msj:
        bw = 470; bx = x + w - 40 - bw if sag else x + 40
        g, bh = balon_m(bx, yy, bw, t, sag, 32); s.ekle(g); yy += bh + 18
    s.ekle(p("kalemlik", 140, 860, h=200), p("kitap_yigini", 1060, 860, h=150))
    kaydet_(s, "P09")

def P10():  # Yusuf'un takvim notları: güneşin doğuş saatleri
    H = 820; s = Sahne(W, H); s.ekle(duvar(H, "#FFF6E5", zemin_y=900, supurge=False))
    s.ekle(rect(40, 30, 1120, 120, DIN["koyu"], rx=16), T(600, 108, "Güneşin doğuş saatleri · Mart", 44, "#FFFFFF", b=True), gunes(130, 90, 34))
    saat = ["07.05", "07.03", "07.02", "07.00", "06.58", "06.57", "06.55"]
    for i, t in enumerate(saat):
        x = 40 + i * 162
        s.ekle(f'<rect x="{x+6}" y="198" width="148" height="300" rx="12" fill="#000" opacity="0.12"/>', rect(x, 190, 148, 300, "#FFFFFF", rx=12),
               rect(x, 190, 148, 70, "#D9574F", rx=12), rect(x, 230, 148, 30, "#D9574F", sw=0), T(x + 74, 240, "MART", 30, "#FFFFFF", b=True),
               T(x + 74, 360, str(i + 1), 84, YAZI, b=True), T(x + 74, 455, t, 36, DIN["koyu"], b=True))
        s.ekle(circle(x + 40, 190, 9, "#5E6670"), circle(x + 108, 190, 9, "#5E6670"))
    s.ekle(kart(140, 560, 920, 200, "Her gün yaklaşık 1-2 dakika erken doğuyor. Takvimde bu saatler aylar öncesinden yazılı!", "#FFFDF4", DIN["ana"], 36, hiza="middle"))
    s.ekle(T(160, 600, "Yusuf'un notu:", 30, "#5E6670", "start", True))
    kaydet_(s, "P10")

def P11():  # koridor panosu: başlığı yırtılmış bilgi afişi
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1E6", zemin_y=900, supurge=False))
    s.ekle(mantar_pano(20, 20, 1160, 820))
    s.ekle(kagit(70, 70, 300, 200, "#DCE8F6", aci=-4, ic=TK(90, 110, 260, 140, "Kütüphane saatleri\n12.30 - 13.00", 32, YAZI, True)))
    s.ekle(kagit(90, 330, 280, 250, "#FBE3D3", aci=3, ic=TK(105, 370, 250, 190, "Satranç turnuvası\nCuma 15.00\nSpor salonu", 32, YAZI, True)))
    s.ekle(kagit(80, 630, 300, 170, "#E1F0DA", aci=-2, ic=TK(100, 665, 260, 120, "Kayıp: mavi su matarası", 32, YAZI, True)))
    x, y, w, h = 420, 60, 720, 750
    ic = rect0(x, y + 30, w, 120, DIN["ana"]) + T(x + w - 40, y + 115, "İMAN", 54, "#FFFFFF", "end", True)
    ic += f'<path d="M{x-4},{y+20} L{x+400},{y+20} L{x+380},{y+60} L{x+420},{y+95} L{x+372},{y+125} L{x+410},{y+160} L{x-4},{y+165} Z" fill="#C99B6A" stroke="#8A6438" stroke-width="2"/>'
    mad = ["Nurdan yaratılmışlardır.", "Gözle görülmezler.", "Allah'ın emirlerini yerine getirirler, hiç karşı gelmezler.", "Yemez, içmez, uyumazlar.", "Erkeklik ve dişilikleri yoktur."]
    yy = y + 200
    for m in mad:
        sat = sar(m, 36, w - 120)
        ic += circle(x + 50, yy + 22, 12, RENK6[1], sw=0)
        for k, l in enumerate(sat): ic += T(x + 80, yy + 36 + k * 46, l, 36, YAZI, "start")
        yy += len(sat) * 46 + 40
    s.ekle(kagit(x, y, w, h, "#FFFFFF", ic=ic, rapt=False), raptiye(x + 30, y + h - 30), raptiye(x + w - 30, y + h - 30))
    kaydet_(s, "P11")

def P12():  # Ece'nin D/Y çalışma kâğıdı
    H = 880; s = Sahne(W, H); s.ekle(masa_zemin(H, "#DDE7EF", "#C9D6E2"))
    s.ekle(kagit(30, 25, 1140, 830, "#FFFFFF", rapt=False))
    s.ekle(T(80, 100, "Doğru mu, Yanlış mı?", 44, DIN["koyu"], "start", True), T(1120, 100, "Ad: Ece", 36, "#5E6670", "end"))
    cum = ["İnanç esasları altı tanedir.", "İlk inanç esası meleklere imandır.", "Son peygamber Hz. Muhammed'dir (sav).",
           "Melekler gözle görülebilen varlıklardır.", "Kur'an-ı Kerim, Allah'ın gönderdiği son kitaptır."]
    isaret = ["D", "Y", "D", "D", "D"]
    s.ekle(tablo(60, 140, [90, 770, 220], 122, ["No", "Cümle", "Ece'nin cevabı"], [[f"{i+1}.", c, ""] for i, c in enumerate(cum)], fs=34, hiza=["middle", "start", "middle"], bas_h=80, ))
    for i, d in enumerate(isaret):
        cy = 220 + i * 122 + 61
        for k, h_ in enumerate("DY"):
            cx = 1000 + k * 90
            s.ekle(T(cx, cy + 14, h_, 40, YAZI, b=True))
            if h_ == d: s.ekle(f'<ellipse cx="{cx}" cy="{cy}" rx="36" ry="34" fill="none" stroke="#2B4C7E" stroke-width="5"/>')
    kaydet_(s, "P12")

def P13():  # harfli karışık kartlar
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E8DFF2", "#D7CAE7"))
    s.ekle(rect(250, 22, 700, 80, "#8A6BB8", rx=40), T(600, 77, "Karışık esas kartları", 40, "#FFFFFF", b=True))
    kartlar = [("A", "Ahiret gününe iman"), ("B", "Allah'a iman"), ("C", "Kader ve kazaya iman"), ("D", "Kitaplara iman"), ("E", "Meleklere iman"), ("F", "Peygamberlere iman")]
    poz = [(60, 160, -4), (440, 140, 3), (820, 170, -2), (80, 500, 3), (460, 520, -3), (830, 490, 4)]
    for (hf, t), (x, y, a), r in zip(kartlar, poz, [RENK6[4], RENK6[0], RENK6[5], RENK6[2], RENK6[1], RENK6[3]]):
        g = (f'<rect x="{x+7}" y="{y+9}" width="330" height="270" rx="20" fill="#000" opacity="0.13"/>' + rect(x, y, 330, 270, "#FFFFFF", rx=20) +
             circle(x + 165, y + 70, 48, r) + T(x + 165, y + 90, hf, 56, "#FFFFFF", b=True) + TK(x + 20, y + 130, 290, 120, t, 36, YAZI, True))
        s.ekle(f'<g transform="rotate({a} {x+165} {y+135})">{g}</g>')
    kaydet_(s, "P13")

def kitap_ikon(cx, cy, w, renk):
    h = w * 0.72
    return (f'<path d="M{f(cx)},{f(cy-h/2+8)} Q{f(cx-w/4)},{f(cy-h/2-6)} {f(cx-w/2)},{f(cy-h/2)} L{f(cx-w/2)},{f(cy+h/2)} Q{f(cx-w/4)},{f(cy+h/2-12)} {f(cx)},{f(cy+h/2)} Q{f(cx+w/4)},{f(cy+h/2-12)} {f(cx+w/2)},{f(cy+h/2)} L{f(cx+w/2)},{f(cy-h/2)} Q{f(cx+w/4)},{f(cy-h/2-6)} {f(cx)},{f(cy-h/2+8)} Z" fill="#FFFDF4" stroke="{KONTUR}" stroke-width="3"/>'
            + line(cx, cy - h / 2 + 8, cx, cy + h / 2, sw=3) + rect(cx - w / 2 - 6, cy + h / 2 - 4, w + 12, 12, renk, rx=4, sw=2))

def P14():  # peygamberler zaman şeridi (bazı peygamberler, kitap gönderilenler)
    H = 660; s = Sahne(W, H); s.ekle(duvar(H, "#F3EEE3", zemin_y=900, supurge=False))
    s.ekle(kart(150, 20, 900, 80, "Peygamberler Zaman Şeridi (bazı peygamberler)", DIN["ana"], DIN["koyu"], 36, True, renk="#FFFFFF", golge=False))
    LY = 410
    s.ekle(rect(30, LY - 9, 1090, 18, "#8A5A35", rx=9), f'<polygon points="1120,{LY-30} 1170,{LY} 1120,{LY+30}" fill="#8A5A35"/>', T(1175, LY + 70, "zaman", 30, "#5E6670", "end"))
    pey = ["Hz. Âdem", "Hz. Nuh", "Hz. İbrahim", "Hz. Musa", "Hz. Davud", "Hz. İsa", "Hz. Muhammed (sav)"]
    kit = {3: "Tevrat", 4: "Zebur", 5: "İncil", 6: "Kur'an-ı Kerim"}
    xs = [140, 285, 430, 575, 720, 865, 1030]
    for i, (x, ad) in enumerate(zip(xs, pey)):
        ust = i % 2 == 0; bw = 290 if i == 6 else 250
        bh = 190 if i in kit else 110
        by = LY - 50 - bh if ust else LY + 50
        s.ekle(circle(x, LY, 20, RENK6[i % 6], sw=3), line(x, LY - 20 if ust else LY + 20, x, by + bh if ust else by, sw=3, color="#5E6670"))
        s.ekle(f'<rect x="{f(x-bw/2+6)}" y="{f(by+8)}" width="{bw}" height="{bh}" rx="16" fill="#000" opacity="0.12"/>', rect(x - bw / 2, by, bw, bh, "#FFFFFF", rx=16, extra=f'style="stroke:{RENK6[i % 6]};stroke-width:4"'))
        s.ekle(TK(x - bw / 2 + 10, by + 8, bw - 20, 94, ad, 34, YAZI, True, min_fs=30))
        if i in kit:
            s.ekle(rect0(x - bw / 2 + 4, by + 108, bw - 8, bh - 112, ACIK6[i % 6]), kitap_ikon(x - bw / 2 + 42, by + 150, 50, RENK6[i % 6]),
                   TK(x - bw / 2 + 74, by + 112, bw - 84, 74, kit[i], 32, YAZI, True, min_fs=26))
    kaydet_(s, "P14")

def P15():  # Ayşe'nin kutsal kitaplar tablosu (iki satır karışık)
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(rect(150, 40, 900, 800, "#8A5A35", rx=24), rect(175, 90, 850, 730, "#FFFFFF", rx=8), rect(480, 20, 240, 90, "#A7AFB8", rx=16), rect(540, 40, 120, 30, "#5E6670", rx=10))
    s.ekle(T(600, 190, "Kutsal Kitaplar", 44, DIN["koyu"], b=True), T(600, 240, "Hazırlayan: Ayşe", 32, "#5E6670"))
    s.ekle(tablo(215, 280, [340, 430], 100, ["Kitap", "Gönderildiği peygamber"],
                 [["Tevrat", "Hz. Musa"], ["Zebur", "Hz. İsa"], ["İncil", "Hz. Davud"], ["Kur'an-ı Kerim", "Hz. Muhammed (sav)"]], fs=36, hiza=["start", "start"], bas_h=90))
    s.ekle(kitap_ikon(1110, 200, 120, RENK6[0]) if False else "", p("kalemlik", 1100, 820, h=140))
    kaydet_(s, "P15")

def P16():  # grafik: esası doğru yere koyan öğrenci sayısı (matplotlib)
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    deg = [24, 15, 14, 20, 22, 23]
    ad = ["Allah'a\niman", "Meleklere\niman", "Kitaplara\niman", "Peygam-\nberlere\niman", "Ahiret\ngününe\niman", "Kader ve\nkazaya\niman"]
    fig, ax = plt.subplots(figsize=(12, 8.2), dpi=200)
    b = ax.bar(range(6), deg, color=RENK6, edgecolor="#3A3A3A", linewidth=1.5, width=0.62)
    for i, v in enumerate(deg): ax.text(i, v + 0.4, str(v), ha="center", fontsize=22, fontweight="bold", color="#22262B")
    ax.set_xticks(range(6)); ax.set_xticklabels(ad, fontsize=19)
    ax.set_yticks(range(0, 27, 3)); ax.tick_params(axis="y", labelsize=19); ax.set_ylim(0, 27)
    ax.set_ylabel("Öğrenci sayısı", fontsize=21)
    ax.set_title("Esası doğru sıraya koyan öğrenci sayısı\n(Sınıf mevcudu: 24)", fontsize=24, fontweight="bold", color=DIN["koyu"], pad=14)
    ax.grid(axis="y", color="#DDDDDD"); ax.set_axisbelow(True)
    for k in ("top", "right"): ax.spines[k].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, f"{KOD}_P16.png"), facecolor="white"); plt.close(fig); print("ok P16")

def P17():  # Ayşe'nin kavram haritası (iki açıklama yer değiştirmiş)
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#F1EBDD", "#E2D8C2"))
    s.ekle(rect(20, 20, 1160, 860, "#FFFFFF", rx=14))
    cx, cy = 600, 450
    ac = [("Allah'a iman", "Her şeyi yaratan tek Allah'a inanmak"), ("Meleklere iman", "Allah'ın insanlara gönderdiği elçilere inanmak"),
          ("Kitaplara iman", "Allah'ın gönderdiği kitaplara inanmak"), ("Peygamberlere iman", "Nurdan yaratılan, gözle görülmeyen varlıklara inanmak"),
          ("Ahiret gününe iman", "Ölümden sonra dirilmeye ve hesaba inanmak"), ("Kader ve kazaya iman", "Her şeyin bir ölçü ve düzenle yaratıldığına inanmak")]
    poz = [(40, 40), (40, 330), (40, 620), (780, 40), (780, 330), (780, 620)]
    for (bx, by), (b, a), r, ar in zip(poz, ac, RENK6, ACIK6):
        s.ekle(line(cx, cy, bx + 190, by + 115, sw=4, color="#A7AFB8"))
    s.ekle(f'<ellipse cx="{cx}" cy="{cy}" rx="170" ry="90" fill="{DIN["ana"]}" stroke="{KONTUR}" stroke-width="3"/>', TK(cx - 140, cy - 60, 280, 120, "İnanç\nEsasları", 40, "#FFFFFF", True))
    for (bx, by), (b, a), r, ar in zip(poz, ac, RENK6, ACIK6):
        s.ekle(rect(bx, by, 380, 230, ar, rx=18), rect(bx, by, 380, 64, r, rx=18), rect0(bx + 1.5, by + 40, 377, 24, r),
               TK(bx + 10, by + 6, 360, 52, b, 32, "#FFFFFF", True, min_fs=26), TK(bx + 16, by + 74, 348, 146, a, 33, YAZI))
    kaydet_(s, "P17")

def cikartma(cx, cy, r, renk, ic):
    return (f'<rect x="{f(cx-r+6)}" y="{f(cy-r+8)}" width="{f(2*r)}" height="{f(2*r)}" rx="30" fill="#000" opacity="0.15"/>' +
            rect(cx - r, cy - r, 2 * r, 2 * r, renk, rx=30, sw=4) + circle(cx, cy, r * 0.78, "#FFFFFF", sw=2) + ic)

def P18():  # Yusuf'un çıkartma albümü
    H = 880; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E4EEF7", "#D0E0EE"))
    s.ekle(rect(30, 20, 1140, 840, "#FFF8EA", rx=20), rect(30, 20, 1140, 100, DIN["ana"], rx=20), rect0(31.5, 90, 1137, 30, DIN["ana"]),
           T(600, 88, "Çıkartma Albümüm · İnanç Esasları", 40, "#FFFFFF", b=True))
    var = [True, True, False, True, True, False]
    ikon = [lambda x, y: p("tezhip_motif", x, y + 75, h=150), lambda x, y: p("yagmur_bulutu", x, y + 65, h=125),
            None, lambda x, y: deniz_feneri(x, y + 80, 160), lambda x, y: p("esit_kollu_terazi", x, y + 70, h=140), None]
    for i in range(6):
        r_, c_ = divmod(i, 3); x = 220 + c_ * 380; y = 265 + r_ * 340
        s.ekle(T(x - 150, y - 80, f"{i+1}", 40, DIN["koyu"], "start", True))
        ss = 0.85
        if var[i]: s.ekle(f'<g transform="translate({x},{y}) scale({ss}) translate({-x},{-y})">' + cikartma(x, y, 120, RENK6[i], ikon[i](x, y)) + "</g>")
        else: s.ekle(rect(x - 102, y - 102, 204, 204, "#FFFFFF", rx=26, sw=4, extra='stroke-dasharray="16 12"'))
        s.ekle(TK(x - 180, y + 112, 360, 90, ESAS[i], 34, YAZI, True))
    kaydet_(s, "P18")

def P19():  # beyaz tahtada tablo: görmediğimiz ama varlığını anladığımız şeyler
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#EEF2F6", zemin_y=800))
    s.ekle(rect(20, 20, 1160, 740, "#B8C0C8", rx=10), rect(40, 40, 1120, 700, "#FFFFFF", rx=6), rect(200, 742, 800, 20, "#8B9199", rx=6))
    s.ekle(T(600, 110, "Görmüyoruz ama var olduğunu biliyoruz", 40, "#2B4C7E", b=True))
    s.ekle(tablo(80, 150, [380, 660], 118, ["Göremediğimiz", "Varlığını nereden anlarız?"],
                 [["Rüzgâr", "Ağaç dallarının sallanmasından"], ["Elektrik", "Lambanın yanmasından"], ["Mıknatısın çekim gücü", "Toplu iğnelerin mıknatısa yapışmasından"], ["Yemeğin kokusu", "Kokuyu burnumuzla almamızdan"]],
                 fs=36, bas_renk="#2B4C7E", zebra="#EEF3FA", hiza=["start", "start"], bas_h=84))
    s.ekle(rect(1010, 765, 60, 14, "#2B4C7E", rx=4), rect(1080, 765, 60, 14, "#D9574F", rx=4))
    kaydet_(s, "P19")

def P20():  # Ayşe'nin defteri: günün yaptıkları
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H, "#F3E3E3", "#E7CFCF"))
    s.ekle(defter_sayfa(60, 30, 870, 800, cizgi=110, ilk=200, kenar_x=180))
    s.ekle(T(500, 105, "Yaptıklarım Defteri", 44, "#B4442F", b=True), T(900, 165, "Pazartesi", 34, "#5E6670", "end"))
    kay = [("08.00", "Kardeşimin çantasını taşıdım."), ("10.30", "Sıra beklemeden kaydıraktan kaydım."), ("12.30", "Arkadaşıma kalemimi verdim."),
           ("15.00", "Annemle sofrayı kurdum."), ("19.00", "Yalan söyledim, sonra özür diledim.")]
    for i, (t, m) in enumerate(kay):
        yy = 200 + i * 110 + 76
        s.ekle(T(225, yy, t, 32, "#B4442F", "end", True), T(260, yy, m, 34, "#2B4C7E", "start"))
    s.ekle(yapiskan(950, 330, 220, 250, "İyilik mi, kötülük mü? Hepsini yazıyorum!", "#CDEFD3", 30, aci=4))
    kaydet_(s, "P20")

def P21():  # Değerler Haftası afişi: terazi
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#EEF2F6", zemin_y=900, supurge=False))
    s.ekle(rect(40, 20, 1120, 820, "#FFFDF4", rx=12, sw=4), rect(40, 20, 1120, 110, "#B4442F", rx=12), rect0(41.5, 100, 1117, 30, "#B4442F"))
    s.ekle(T(600, 95, "DEĞERLER HAFTASI", 50, "#FFFFFF", b=True))
    cx, top = 600, 330; a = math.radians(-8)
    s.ekle(rect(cx - 16, top, 32, 420, "#8A5A35", rx=6), rect(cx - 150, 750, 300, 36, "#8A5A35", rx=10), circle(cx, top, 26, "#C9A13B", sw=3))
    L = 380; xl, yl = cx - L * math.cos(a), top - L * math.sin(a) * -1; xr, yr = cx + L * math.cos(a), top + L * math.sin(a) * -1
    yl, yr = top + L * math.sin(-a) * 1, top - L * math.sin(-a)
    s.ekle(line(xl, yl, xr, yr, sw=16, color="#6E4A2C"))
    for (x, y, bas, kartlar, r) in ((xl, yl, "İyiliklerim", ["Yardım ettim", "Doğruyu söyledim", "Sözümü tuttum"], RENK6[4]),
                                    (xr, yr, "Kötülüklerim", ["Arkadaşımı kırdım"], RENK6[3])):
        py = y + 260
        s.ekle(line(x, y, x - 150, py, sw=3, color="#5E6670"), line(x, y, x + 150, py, sw=3, color="#5E6670"))
        for k, t in enumerate(kartlar):
            s.ekle(kart(x - 165, py - 62 - k * 66, 330, 60, t, "#FFFFFF", r, 28, True, rx=10, pad=8, golge=False))
        s.ekle(f'<path d="M{f(x-170)},{f(py)} Q{f(x)},{f(py+70)} {f(x+170)},{f(py)} Z" fill="#C9A13B" stroke="{KONTUR}" stroke-width="3"/>')
        s.ekle(T(x, py + 110, bas, 36, r, b=True))
    s.ekle(kart(250, 145, 700, 70, "Her yaptığımızın bir karşılığı vardır.", "#FFFFFF", "#B4442F", 36, True, golge=False))
    kaydet_(s, "P21")

def bitki(x, zemin, h, yaprak=6):
    g = [line(x, zemin, x, zemin - h, sw=7, color=P["koyu_yesil"])]
    for k in range(yaprak):
        yy = zemin - h * (0.25 + 0.7 * k / max(1, yaprak - 1)); sg = -1 if k % 2 else 1
        g.append(f'<ellipse cx="{f(x+sg*34)}" cy="{f(yy)}" rx="34" ry="16" fill="{P["yesil"]}" stroke="{KONTUR}" stroke-width="2.5" transform="rotate({sg*-25} {f(x+sg*34)} {f(yy)})"/>')
    return "".join(g)

def saksi(x, zemin, w, renk="#C8693E"):
    return (f'<polygon points="{f(x-w/2)},{f(zemin-w*0.8)} {f(x+w/2)},{f(zemin-w*0.8)} {f(x+w*0.38)},{f(zemin)} {f(x-w*0.38)},{f(zemin)}" fill="{renk}" stroke="{KONTUR}" stroke-width="3"/>'
            + rect(x - w * 0.55, zemin - w * 0.88, w * 1.1, w * 0.14, renk, rx=4) + rect0(x - w * 0.5, zemin - w * 0.9, w, 10, "#6E4A2C"))

def P22():  # Yusuf'un iki saksısı + ölçüm tablosu
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#FFF7EA", zemin_y=640))
    s.ekle(rect(30, 560, 560, 30, "#B98C5A", rx=6))
    s.ekle(rect(80, 40, 240, 230, "#BFDCEF", sw=3), line(200, 40, 200, 270, sw=3), line(80, 155, 320, 155, sw=3), gunes(470, 120, 40))
    s.ekle(bitki(180, 445, 300), saksi(180, 560, 160), kart(85, 575, 190, 62, "1. saksı", "#FFFFFF", RENK6[4], 32, True, rx=10, pad=6, golge=False))
    s.ekle(saksi(440, 560, 160), kart(345, 575, 190, 62, "2. saksı", "#FFFFFF", RENK6[3], 32, True, rx=10, pad=6, golge=False))
    s.ekle(p("su_matarasi", 310, 560, h=130) if False else "")
    s.ekle(kagit(620, 40, 550, 790, "#FFFFFF", ic=T(895, 130, "Bitkinin boyu (cm)", 38, DIN["koyu"], b=True) +
        tablo(645, 160, [130, 185, 185], 92, ["Gün", "1. saksı\n(suladım)", "2. saksı\n(sulamadım)"],
              [["1.", "0", "0"], ["5.", "2", "0"], ["10.", "6", "0"], ["15.", "11", "0"], ["20.", "17", "0"]], fs=34, bas_h=110, hiza=["middle"] * 3)))
    s.ekle(T(895, 790, "Iki saksı da aynı pencere önünde", 30, "#5E6670").replace("Iki", "İki"))
    kaydet_(s, "P22")

def vagon(x, zemin, w, renk, harf):
    return (rect(x, zemin - 190, w, 150, renk, rx=12) + rect(x + 20, zemin - 170, w - 40, 60, "#E9F3FA", rx=6) +
            circle(x + 35, zemin - 30, 26, "#3A3A3A") + circle(x + w - 35, zemin - 30, 26, "#3A3A3A") +
            circle(x + 35, zemin - 30, 9, "#A7AFB8") + circle(x + w - 35, zemin - 30, 9, "#A7AFB8") +
            circle(x + w / 2, zemin - 140, 40, "#FFFFFF", sw=3) + T(x + w / 2, zemin - 124, harf, 46, YAZI, b=True))

def P23():  # İnanç Esasları Treni maketi
    H = 760; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#E7F2FA"), rect0(-5, 520, W + 10, 300, "#CFE3B8"))
    s.ekle(rect(-5, 505, W + 10, 14, "#8B9199"), *[rect(i, 519, 30, 12, "#8A5A35", sw=1.5) for i in range(0, W, 60)])
    harfler = ["T", "P", "Z", "M", "R", "K"]
    renk = [RENK6[5], RENK6[4], RENK6[3], RENK6[2], RENK6[1], RENK6[0]]
    for i, (h_, r) in enumerate(zip(harfler, renk)):
        x = 15 + i * 158; s.ekle(vagon(x, 505, 148, r, h_))
        if i: s.ekle(rect(x - 12, 505 - 80, 14, 12, "#3A3A3A", sw=0))
    lx = 15 + 6 * 158
    s.ekle(rect(lx - 12, 505 - 80, 14, 12, "#3A3A3A", sw=0), rect(lx, 505 - 260, 110, 220, "#D9574F", rx=10), rect(lx + 18, 505 - 240, 74, 70, "#E9F3FA", rx=6),
           rect(lx + 100, 505 - 150, 110, 110, "#D9574F", rx=10), rect(lx + 150, 505 - 210, 34, 60, "#3A3A3A", rx=4),
           circle(lx + 45, 505 - 30, 30, "#3A3A3A"), circle(lx + 160, 505 - 30, 30, "#3A3A3A"), circle(lx + 205, 505 - 110, 14, "#F7C948"))
    s.ekle(ok(860, 60, 1150, 60, sw=8), T(1000, 45, "Gidiş yönü", 30, DIN["koyu"], b=True))
    s.ekle(kart(40, 575, 1120, 150, "Kural: 1. esas lokomotife en yakın vagona, 2. esas onun arkasındaki vagona konur; sıra böyle devam eder.", "#FFFFFF", DIN["ana"], 34, True))
    s.ekle(kart(40, 30, 520, 80, "İnanç Esasları Treni", DIN["ana"], DIN["koyu"], 38, True, renk="#FFFFFF", golge=False))
    kaydet_(s, "P23")

def P24():  # mevsim döngüsü: aylar ve ortalama sıcaklık
    H = 900; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#F6FAF3"))
    cx, cy, R = 600, 455, 290
    s.ekle(circle(cx, cy, 135, "#FFFFFF", sw=3), TK(cx - 115, cy - 80, 230, 160, "Şehrimizin mevsimleri\nHer yıl aynı sırayla", 32, DIN["koyu"], True))
    mev = [("İlkbahar", "Mart · Nisan · Mayıs", "12 °C", agac_tepe(0, 0, 150, "#B9E3A0", cicek="#F4A6C0")),
           ("Yaz", "Haziran · Temmuz · Ağustos", "25 °C", agac_tepe(0, 0, 150, P["yesil"], meyve=P["kirmizi"])),
           ("Sonbahar", "Eylül · Ekim · Kasım", "14 °C", agac_tepe(0, 0, 150, "#E89A3C")),
           ("Kış", "Aralık · Ocak · Şubat", "3 °C", agac_ciplak(0, 0, 150, kar=True))]
    poz = [(cx, cy - R), (cx + R + 80, cy), (cx, cy + R), (cx - R - 80, cy)]
    for i, ((ad, ay, sic, ag), (x, y)) in enumerate(zip(mev, poz)):
        x2, y2 = poz[(i + 1) % 4]
        s.ekle(egri_ok(x + (x2 - x) * 0.32, y + (y2 - y) * 0.32, x + (x2 - x) * 0.68, y + (y2 - y) * 0.68, bukum=-0.22, sw=7))
    for i, ((ad, ay, sic, ag), (x, y)) in enumerate(zip(mev, poz)):
        bw, bh = 430, 205
        s.ekle(f'<rect x="{f(x-bw/2+6)}" y="{f(y-bh/2+8)}" width="{bw}" height="{bh}" rx="20" fill="#000" opacity="0.12"/>', rect(x - bw / 2, y - bh / 2, bw, bh, ACIK6[[4, 5, 3, 1][i]], rx=20))
        s.ekle(grup(ag, x - bw / 2 + 65, y + 62, scale=0.7))
        s.ekle(T(x - bw / 2 + 120, y - 55, ad, 36, YAZI, "start", True), TK(x - bw / 2 + 120, y - 40, bw - 132, 84, ay.replace(" · ", ", "), 30, YAZI, hiza="start", min_fs=28),
               T(x - bw / 2 + 120, y + 80, f"Ortalama: {sic}", 30, "#B4442F", "start", True))
    kaydet_(s, "P24")

def yapboz_parca(x, y, w, h, renk, yazi, fs=32, sag_cikinti=True, alt_cikinti=True, dash=False):
    d = f"M{x},{y} H{x+w} V{y+h*0.35} "
    d += f"A{h*0.13},{h*0.13} 0 1 1 {x+w},{y+h*0.65} " if sag_cikinti else ""
    d += f"V{y+h} H{x+w*0.65} " + (f"A{w*0.1},{w*0.1} 0 1 1 {x+w*0.35},{y+h} " if alt_cikinti else "") + f"H{x} Z"
    ek = 'stroke-dasharray="14 10"' if dash else ""
    return f'<path d="{d}" fill="{renk}" stroke="{KONTUR}" stroke-width="3" {ek}/>' + (TK(x + 14, y + 10, w - 28, h - 20, yazi, fs, YAZI, True) if yazi else "")

def P25():  # yapboz: bir parça eksik, yanda dört parça
    H = 800; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E4F3", "#D8D0EA"))
    s.ekle(rect(30, 30, 720, 740, "#FFFFFF", rx=16), T(390, 95, "İnanç Esasları Yapbozu", 38, DIN["koyu"], b=True))
    pw, ph = 310, 190
    for i in range(6):
        r_, c_ = divmod(i, 2); x = 70 + c_ * pw; y = 140 + r_ * (ph + 10)
        if i == 4: s.ekle(yapboz_parca(x, y, pw, ph, "#F4F4F4", "", dash=True, sag_cikinti=True, alt_cikinti=False), T(x + pw / 2, y + ph / 2 + 30, "?", 80, DIN["koyu"], b=True))
        else: s.ekle(yapboz_parca(x, y, pw, ph, ACIK6[i], f"{i+1}. {ESAS[i]}", 32, sag_cikinti=(c_ == 0), alt_cikinti=(r_ < 2)))
    s.ekle(T(985, 95, "Elimde kalanlar", 36, YAZI, b=True))
    for k, (t, a) in enumerate([("Namaz kılmak", -4), ("Ahiret gününe iman", 3), ("Oruç tutmak", -2), ("Zekât vermek", 4)]):
        s.ekle(f'<g transform="rotate({a} 985 {200+k*150})">' + yapboz_parca(830, 130 + k * 160, 310, 140, "#FFF6D8", t, 32, False, False) + "</g>")
    kaydet_(s, "P25")

def P26():  # park haritası: bilgi avı rotası
    H = 900; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#CFE8B8"))
    s.ekle(f'<ellipse cx="300" cy="420" rx="150" ry="85" fill="#8FC7E6" stroke="{KONTUR}" stroke-width="3"/>')
    for (x, y) in [(1080, 120), (1120, 820), (90, 830), (640, 470), (90, 120)]: s.ekle(agac_tepe(x, y + 50, 110, P["yesil"], tohum=x))
    rota = [(120, 760), (560, 780), (960, 640), (1020, 380), (720, 200), (300, 420), (420, 150), (160, 230)]
    d = "M" + " L".join(f"{x},{y}" for x, y in rota)
    s.ekle(f'<path d="{d}" fill="none" stroke="#E8D3A8" stroke-width="46" stroke-linejoin="round" stroke-linecap="round"/>',
           f'<path d="{d}" fill="none" stroke="#8A5A35" stroke-width="6" stroke-dasharray="20 16" stroke-linejoin="round"/>')
    for (x1, y1), (x2, y2) in zip(rota, rota[1:]):
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2; a = math.atan2(y2 - y1, x2 - x1)
        s.ekle(ok(mx - 30 * math.cos(a), my - 30 * math.sin(a), mx + 30 * math.cos(a), my + 30 * math.sin(a), sw=7, uc=24))
    duraklar = ["Kuş evi", "Çınar ağacı", "Çeşme", "Gül bahçesi", "Süs havuzu", "Kamelya"]
    for k, ((x, y), ad) in enumerate(zip(rota[1:-1], duraklar)):
        s.ekle(circle(x, y, 24, "#D9574F", sw=3), circle(x, y, 9, "#FFFFFF", sw=0))
        bw = olc(ad, 34, True) + 40; by = y - 100 if k != 4 else y + 40
        if k == 4: by = y - 105
        s.ekle(kart(x - bw / 2, by, bw, 62, ad, "#FFFFFF", KONTUR, 34, True, rx=12, pad=6))
    s.ekle(kart(40, 800, 190, 70, "BAŞLA", "#6BAA5A", KONTUR, 36, True, renk="#FFFFFF", rx=12, pad=6), kart(40, 150, 190, 70, "BİTİŞ", "#D9574F", KONTUR, 36, True, renk="#FFFFFF", rx=12, pad=6))
    s.ekle(kart(820, 20, 360, 80, "Bilgi Avı Haritası", DIN["ana"], DIN["koyu"], 36, True, renk="#FFFFFF", golge=False))
    kaydet_(s, "P26")

def P27():  # Kerem'in kısa sınav kâğıdı
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6EEF5", "#D3DFEA"))
    s.ekle(kagit(40, 25, 1120, 810, "#FFFFFF", rapt=False))
    s.ekle(T(90, 105, "Kısa Sınav", 46, DIN["koyu"], "start", True), T(90, 160, "Ad Soyad: Kerem", 34, "#5E6670", "start"))
    s.ekle(rect(900, 55, 220, 120, "#FFFFFF", rx=14, sw=4, extra='style="stroke:#D9574F"'), T(1010, 100, "Puan", 32, "#D9574F", b=True), T(1010, 155, "75", 50, "#D9574F", b=True))
    sor = [("1. İslam'ın ilk inanç esası:", "Allah'a iman"), ("2. Kıyamet günü Sûr'a üfleyecek melek:", "Azrail"),
           ("3. Hz. Musa'ya gönderilen kitap:", "Tevrat"), ("4. Son peygamber:", "Hz. Muhammed (sav)")]
    for i, (q, c) in enumerate(sor):
        y = 260 + i * 140
        s.ekle(T(90, y, q, 36, YAZI, "start", True), line(110, y + 70, 1110, y + 70, sw=2, color="#9CC3E6"), T(130, y + 60, c, 40, "#2B4C7E", "start"))
    s.ekle(T(1110, 800, "Her soru 25 puan", 30, "#5E6670", "end"))
    kaydet_(s, "P27")

def P28():  # cami panosu: çocuk sohbetleri programı + Yusuf'un katılım kartı
    H = 880; s = Sahne(W, H)
    sc = H / 1530; s.ekle(parca("ap_cami_ic", 600, H, yukseklik=H), rect0(-5, -5, W + 10, H + 10, "#FFFFFF", 'opacity="0.35"'))
    s.ekle(kagit(30, 30, 640, 820, "#FFFDF4", ic=TK(50, 60, 600, 110, "Çocuk Sohbetleri\nCumartesi 10.00", 38, DIN["koyu"], True) +
           tablo(55, 190, [190, 400], 88, ["Tarih", "Konu"], [["4 Ocak", ESAS[0]], ["11 Ocak", ESAS[1]], ["18 Ocak", ESAS[2]], ["25 Ocak", ESAS[3]], ["1 Şubat", ESAS[4]], ["8 Şubat", ESAS[5]]], fs=32, hiza=["middle", "start"])))
    x0, y0 = 700, 260
    g = rect(x0, y0, 470, 520, "#FFFFFF", rx=18, sw=3) + rect(x0, y0, 470, 80, "#8A6BB8", rx=18) + rect0(x0 + 1.5, y0 + 55, 467, 25, "#8A6BB8") + T(x0 + 235, y0 + 56, "Yusuf'un katılım kartı", 32, "#FFFFFF", b=True)
    tar = ["4 Ocak", "11 Ocak", "18 Ocak", "25 Ocak", "1 Şubat", "8 Şubat"]; dam = [1, 1, 0, 1, 0, 1]
    for i, (t, d) in enumerate(zip(tar, dam)):
        r_, c_ = divmod(i, 2); cx = x0 + 60 + c_ * 215; cy = y0 + 170 + r_ * 125
        if d: g += circle(cx, cy, 40, "#F6EDCF", sw=3, extra='style="stroke:#B4442F"') + yildiz5(cx, cy, 27, "#D9574F")
        else: g += circle(cx, cy, 40, "#FFFFFF", sw=3, extra='stroke-dasharray="10 8"')
        g += T(cx + 48, cy + 10, t, 28, YAZI, "start", True)
    s.ekle(f'<g transform="rotate(3 {x0+235} {y0+260})">{g}</g>')
    s.ekle(T(935, 830, "★ = katıldı", 30, YAZI, b=True))
    kaydet_(s, "P28")

def P29():  # cami içi: rahlede Mushaf + tanıtım kartı
    H = 820; s = Sahne(W, H)
    s.ekle(parca("ap_cami_ic", 600, H, yukseklik=H))
    s.ekle(rahle(330, 790, 330))
    s.ekle(rect(640, 330, 500, 420, "#FFFDF4", rx=16, sw=4, extra=f'style="stroke:{DIN["ana"]}"'), rect(640, 330, 500, 80, DIN["ana"], rx=16), rect0(641.5, 385, 497, 25, DIN["ana"]),
           T(890, 384, "Tanıyalım", 38, "#FFFFFF", b=True),
           TK(665, 425, 450, 310, "Allah'ın son peygamberine indirdiği son kitaptır. 114 sureden oluşur. Okunurken saygı gösterilir.", 34, YAZI), line(760, 750, 720, 795, sw=10, color="#6E4A2C"), line(1020, 750, 1060, 795, sw=10, color="#6E4A2C"))
    kaydet_(s, "P29")

def P30():  # gece limanı: deniz feneri + bilgi levhası
    H = 820; s = Sahne(W, H)
    s.ekle(gok(W, H, DIN["gece"]), yildizlar(W, 380, 40, 6, 4), rect0(-5, 470, W + 10, 400, "#1F3B5C"))
    s.ekle(f'<polygon points="260,250 1200,330 1200,470" fill="#FFE38A" opacity="0.45"/>')
    s.ekle(f'<path d="M60,820 L60,500 Q200,450 360,500 L420,820 Z" fill="#5B5B5B" stroke="{KONTUR}" stroke-width="3"/>', deniz_feneri(220, 500, 330))
    s.ekle(p("gemi", 960, 560, h=170))
    s.ekle(f'<path d="M700,640 Q740,600 790,640 Z" fill="#4A4A4A"/><path d="M560,700 Q610,650 660,700 Z" fill="#4A4A4A"/>')
    s.ekle(rect(470, 560, 18, 240, "#8A5A35"), rect(760, 600, 18, 200, "#8A5A35"))
    s.ekle(kart(430, 560 - 300 + 300 - 0 + 0, 0, 0, "", golge=False) if False else "")
    s.ekle(kart(400, 600, 780, 200, "Fener geceleri gemilere yön gösterir, kayalıklara karşı uyarır, gemilerin limana güvenle ulaşmasını sağlar.", "#FFFDF4", "#8A5A35", 32))
    s.ekle(kart(400, 540, 360, 62, "Deniz Feneri", "#8A5A35", KONTUR, 34, True, renk="#FFFFFF", rx=10, pad=6, golge=False))
    kaydet_(s, "P30")

def P31():  # çocuk dergisi bilmece sayfası
    H = 880; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#FFF3D6"))
    s.ekle(rect(20, 20, 1160, 110, "#E07A3F", rx=18), T(600, 92, "Bilmece Köşesi · Ben hangi esasım?", 42, "#FFFFFF", b=True))
    bil = ["Bana inanan, ölümden sonra yeniden dirilip yaptıklarının hesabını vereceğine inanır.",
           "Bana inanan, Tevrat'ın, Zebur'un, İncil'in ve Kur'an-ı Kerim'in Allah tarafından gönderildiğine inanır.",
           "Bana inanan, evrendeki her şeyin bir ölçü ve düzen içinde yaratıldığına inanır.",
           "Bana inanan, gözle görülmeyen ve Allah'ın emirlerini yerine getiren varlıklara inanır."]
    for i, b in enumerate(bil):
        r_, c_ = divmod(i, 2); x = 30 + c_ * 580; y = 160 + r_ * 355
        s.ekle(kart(x, y, 560, 330, "", ACIK6[i + 1], RENK6[i + 1], 30, golge=True), circle(x + 60, y + 60, 38, RENK6[i + 1]), T(x + 60, y + 78, "ABCD"[i], 46, "#FFFFFF", b=True),
               TK(x + 30, y + 110, 500, 200, b, 34, YAZI))
    kaydet_(s, "P31")

# ================================================================== SAHNELER (OYSS)
def P32():  # kelime bankası: tahtaya yapıştırılmış kartlar
    H = 820; s = Sahne(W, H); s.ekle(duvar(H, zemin_y=760))
    s.ekle(tahta(40, 40, 1120, 650))
    s.ekle(T(600, 115, "Kelime Bankası", 46, "#F7E27A", b=True))
    k = ["Kitaplara iman", "Namaz kılmak", "Ahiret gününe iman", "Allah'a iman", "Zekât vermek", "Kader ve kazaya iman", "Oruç tutmak", "Meleklere iman", "Peygamberlere iman"]
    renk = ["#FBE38E", "#BFDCEF", "#F9DCC4", "#CDEFD3", "#E9E1F4", "#FBE38E", "#F9DCC4", "#BFDCEF", "#CDEFD3"]
    for i, (t, r) in enumerate(zip(k, renk)):
        r_, c_ = divmod(i, 3); x = 80 + c_ * 360; y = 160 + r_ * 170
        s.ekle(kart(x, y, 320, 130, t, r, KONTUR, 36, True, aci=[-3, 2, -1, 3, -2, 1, 2, -3, 1][i]))
    kaydet_(s, "P32")

def P33():  # melek görev kartları (adlar yok)
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1F6", zemin_y=900, supurge=False))
    s.ekle(mantar_pano(20, 20, 1160, 820))
    s.ekle(kagit(300, 50, 600, 100, "#FFFFFF", rapt=False, ic=T(600, 116, "Bu görevler hangi meleğin?", 38, DIN["koyu"], b=True)))
    g = ["Yağmur, rüzgâr gibi doğa olaylarını yönetir.", "Kıyamet koptuğunda Sûr'a üfler.", "Allah'ın emirlerini peygamberlere getirir.", "Ölüm vakti gelen canlının canını alır."]
    for i, t in enumerate(g):
        r_, c_ = divmod(i, 2); x = 80 + c_ * 540; y = 200 + r_ * 320
        ic = circle(x + 60, y + 70, 36, RENK6[i + 1]) + T(x + 60, y + 86, str(i + 1), 44, "#FFFFFF", b=True) + TK(x + 30, y + 115, 440, 150, t, 36, YAZI)
        s.ekle(kagit(x, y, 500, 280, ACIK6[i + 1], aci=[-2, 2, 1, -2][i], ic=ic))
    kaydet_(s, "P33")

def kitap_dik_(cx, zemin, w, h, renk):
    return (rect(cx - w / 2, zemin - h, w, h, renk, rx=8) + rect(cx - w / 2 + 14, zemin - h + 14, w - 28, h - 28, "none", sw=3, extra='style="stroke:#E3B23C"')
            + circle(cx, zemin - h / 2, w * 0.18, "#E3B23C", sw=2))

def P34():  # kütüphane sergisi: dört kitap ve gönderiliş sırası levhaları
    H = 700; s = Sahne(W, H); s.ekle(duvar(H, "#F4EEE2", zemin_y=590))
    s.ekle('<g transform="translate(0,-110)">')
    s.ekle(kart(160, 20, 880, 80, "Kutsal Kitaplar Sergisi", DIN["ana"], DIN["koyu"], 40, True, renk="#FFFFFF", golge=False))
    sergi = [("İncil", 3, RENK6[2]), ("Tevrat", 1, "#8A5A35"), ("Kur'an-ı Kerim", 4, "#1F6B4F"), ("Zebur", 2, RENK6[1])]
    for i, (ad, sira, r) in enumerate(sergi):
        cx = 160 + i * 293
        s.ekle(rect(cx - 125, 470, 250, 260, "#D9B98C", rx=6), rect(cx - 140, 455, 280, 24, "#A8743F", rx=4))
        s.ekle(kitap_dik_(cx, 455, 150, 230, r), line(cx - 60, 455, cx - 90, 470, sw=6, color="#6E4A2C"))
        s.ekle(rect(cx - 135, 500, 270, 200, "#FFFFFF", rx=12), TK(cx - 125, 508, 250, 90, ad, 34, YAZI, True),
               line(cx - 110, 600, cx + 110, 600, sw=2, color="#A7AFB8"), T(cx, 640, "Gönderiliş", 28, "#5E6670"), T(cx, 680, f"sırası: {sira}", 30, DIN["koyu"], b=True))
    s.ekle("</g>")
    s.ogeler.insert(3, s.ogeler.pop(s.ogeler.index('<g transform="translate(0,-110)">')))
    kaydet_(s, "P34")

def tarla(x, y, w, h, yogun):
    g = [rect(x, y, w, h, "#C9A26B", rx=8)]
    import random as _r; rnd = _r.Random(5 + yogun)
    n = int(w / 26 * yogun)
    for k in range(n):
        xx = x + 12 + rnd.random() * (w - 24); hh = h * (0.45 + 0.35 * rnd.random()) * (1 if yogun > 0.6 else 0.6)
        g.append(line(xx, y + h - 8, xx, y + h - 8 - hh, sw=3, color="#8C6A2A") + f'<ellipse cx="{f(xx)}" cy="{f(y+h-8-hh)}" rx="7" ry="16" fill="#E8B739" stroke="#8C6A2A" stroke-width="1.5"/>')
    return "".join(g)

def P35():  # iki komşu tarla + yıl boyu yapılan işler tablosu
    H = 900; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, 340, "#DDEFFA"), rect0(-5, 300, W + 10, 700, "#CFE3B8"))
    s.ekle(gunes(1100, 80, 40), tarla(60, 150, 500, 170, 1.0), tarla(640, 150, 500, 170, 0.35))
    s.ekle(kart(110, 60, 400, 70, "Hasan amcanın tarlası", "#FFFFFF", KONTUR, 32, True, rx=10, pad=6), kart(690, 60, 400, 70, "Rıza amcanın tarlası", "#FFFFFF", KONTUR, 32, True, rx=10, pad=6))
    rows = [["Toprağı sürdü", "✓", "✗"], ["Tohum ekti", "✓", "✓"], ["Tarlayı suladı", "✓", "✗"], ["Yabani otları temizledi", "✓", "✗"], ["Hasat edilen buğday", "900 kg", "200 kg"]]
    s.ekle(tablo(60, 350, [480, 300, 300], 80, ["Yapılan iş", "Hasan amca", "Rıza amca"], rows, fs=34, hiza=["start", "middle", "middle"]))
    kaydet_(s, "P35")

def P36():  # iman ağacı: kökler, gövde, meyveler etiketli
    H = 900; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, 560, "#EAF6FB"), rect0(-5, 540, W + 10, 400, "#B98C5A"))
    s.ekle(kart(30, 25, 300, 80, "İman Ağacı", DIN["ana"], DIN["koyu"], 40, True, renk="#FFFFFF", golge=False))
    s.ekle(f'<path d="M560,545 L540,330 Q600,300 660,330 L640,545 Z" fill="{P["kahve"]}" stroke="{KONTUR}" stroke-width="3"/>')
    for (x, y, r) in [(600, 220, 200), (420, 270, 140), (780, 270, 140), (600, 120, 120)]:
        s.ekle(circle(x, y, r, P["yesil"], sw=3))
    s.ekle(kart(530, 400, 140, 60, "İMAN", "#FFFFFF", KONTUR, 30, True, rx=10, pad=4, golge=False))
    for x, y, t in [(380, 230, "Dürüstlük"), (820, 230, "Yardımlaşma"), (520, 130, "Merhamet"), (690, 290, "Sabır")]:
        s.ekle(circle(x - 70, y, 26, P["kirmizi"], sw=2.5), kart(x - 40, y - 30, olc(t, 30, True) + 30, 60, t, "#FFFFFF", KONTUR, 30, True, rx=10, pad=4, golge=False))
    for i, e in enumerate(ESAS):
        x = 105 + i * 198; s.ekle(f'<path d="M600,545 Q{(600+x)/2},{600} {x},{680}" stroke="{P["kahve"]}" stroke-width="12" fill="none"/>')
    for i, e in enumerate(ESAS):
        x = 105 + i * 198; s.ekle(kart(x - 96, 680, 192, 160, e.replace(" iman", "\niman"), ACIK6[i], RENK6[i], 30, False, rx=14, pad=6))
    kaydet_(s, "P36")

def P37():  # Ayşe'nin telefon not uygulaması: bugün öğrendiklerim
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6E1EF", "#D6CEE4"))
    x, y, w, h = 230, 20, 740, 860
    s.ekle(f'<rect x="{x+8}" y="{y+10}" width="{w}" height="{h}" rx="56" fill="#000" opacity="0.15"/>', rect(x, y, w, h, "#2E3440", rx=56), rect(x + 24, y + 60, w - 48, h - 100, "#FFFDF0", rx=10),
           rect(x + 24, y + 60, w - 48, 90, "#E3B23C", rx=10), T(x + w / 2, y + 120, "Notlar · Bugün öğrendiklerim", 34, "#3a2f10", b=True))
    n = ["İlk peygamber Hz. Âdem'dir.", "Zebur, Hz. Musa'ya gönderilmiştir.", "Ahiret, ölümden sonraki sonsuz hayattır.", "Vahiy getiren melek Mikail'dir.", "İnanç esasları altı tanedir."]
    yy = y + 200
    for i, t in enumerate(n):
        s.ekle(T(x + 70, yy + 34, f"{i+1}.", 36, "#B4442F", "start", True), TK(x + 120, yy, w - 190, 100, t, 36, YAZI, hiza="start", dikey="ust"), line(x + 50, yy + 118, x + w - 50, yy + 118, sw=2, color="#E8D9A8"))
        yy += 128
    kaydet_(s, "P37")

def P38():  # bilgi yarışması skor tablosu
    H = 880; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#23304A"), bayrak_seridi(10))
    s.ekle(T(600, 140, "Bilgi Yarışması · Final", 44, "#F7E27A", b=True))
    rows = [["1. İnanç esasları kaç tanedir?", "6", "6"], ["2. Üçüncü inanç esası hangisidir?", "Kitaplara iman", "Peygamberlere iman"],
            ["3. Can almakla görevli melek kimdir?", "Azrail", "Azrail"], ["4. Hz. İsa'ya gönderilen kitap hangisidir?", "İncil", "Zebur"],
            ["5. Son inanç esası hangisidir?", "Kader ve kazaya iman", "Kader ve kazaya iman"]]
    s.ekle(tablo(30, 180, [520, 310, 310], 118, ["Soru", "A takımı", "B takımı"], rows, fs=32, bas_renk="#E07A3F", zebra="#FFF3E6", hiza=["start", "middle", "middle"], bas_h=76))
    kaydet_(s, "P38")

def P39():  # sınıf gazetesi sayfası
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    s.ekle(f'<rect x="48" y="38" width="1110" height="840" fill="#000" opacity="0.13"/>', rect(40, 30, 1110, 840, "#FCFAF4", sw=3))
    s.ekle(T(595, 110, "4-B SINIF GAZETESİ", 50, YAZI, b=True), line(70, 135, 1120, 135, sw=4), T(70, 175, "Sayı 3 · Aralık", 28, "#5E6670", "start"), line(70, 190, 1120, 190, sw=2))
    s.ekle(T(70, 250, "Ahiret gününe iman ne demek?", 38, "#B4442F", "start", True))
    s.ekle(TK(70, 285, 680, 560, "Ahiret, ölümden sonra başlayacak sonsuz hayattır. Bir gün dünya hayatı sona erecek. Allah bütün insanları yeniden diriltecek. Herkes dünyada yaptıklarının hesabını verecek. İyiliklerin de kötülüklerin de karşılığı görülecek.", 40, YAZI, hiza="start", dikey="ust"))
    s.ekle(line(780, 210, 780, 840, sw=2, color="#A7AFB8"), rect(810, 220, 310, 280, "#FFFFFF", sw=2), p("esit_kollu_terazi", 965, 470, h=220))
    s.ekle(T(965, 545, "Haftanın sözü", 32, DIN["koyu"], b=True), TK(810, 560, 310, 260, "\"Bugün yaptığın iyilik, yarın karşına çıkar.\"", 32, YAZI))
    kaydet_(s, "P39")

def P40():  # Yusuf'un sunumu: üç slayt
    H = 820; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#1E2A44"))
    s.ekle(T(600, 80, "Yusuf'un sunumu: Bunları kim yarattı?", 42, "#FFFFFF", b=True))
    sl = [("ari_petek", "Arı peteği", "Gözlerin hepsi altıgen biçimindedir."), ("kar_kristal", "Kar tanesi", "Her kar tanesi altı kollu bir desendir."),
          ("gunes_sistemi_mini", "Güneş sistemi", "Gezegenler kendi yollarında döner, çarpışmaz.")]
    for i, (ad, b, t) in enumerate(sl):
        x = 30 + i * 385
        s.ekle(rect(x, 130, 365, 640, "#FFFFFF", rx=14), rect(x, 130, 365, 60, RENK6[[4, 1, 5][i]], rx=14), rect0(x + 1.5, 165, 362, 25, RENK6[[4, 1, 5][i]]),
               T(x + 32, 176, f"{i+1}", 32, "#FFFFFF", b=True), T(x + 200, 176, b, 32, "#FFFFFF", b=True))
        s.ekle(p(ad, x + 182, 470, h=250 if ad != "gunes_sistemi_mini" else 220), TK(x + 20, 500, 325, 250, t, 34, YAZI))
    kaydet_(s, "P40")

def P41():  # anket grafiği: en çok merak ettiğimiz esas
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    ad = ["Meleklere iman", "Ahiret gününe iman", "Kader ve kazaya iman", "Peygamberlere iman"]; deg = [9, 7, 5, 3]
    fig, ax = plt.subplots(figsize=(12, 7.2), dpi=200)
    ax.barh(range(4)[::-1], deg, color=[RENK6[1], RENK6[4], RENK6[5], RENK6[3]], edgecolor="#3A3A3A", linewidth=1.5, height=0.6)
    for i, v in enumerate(deg): ax.text(v + 0.15, 3 - i, str(v), va="center", fontsize=24, fontweight="bold")
    ax.set_yticks(range(4)[::-1]); ax.set_yticklabels(ad, fontsize=22)
    ax.set_xticks(range(0, 11)); ax.tick_params(axis="x", labelsize=20); ax.set_xlim(0, 10.5)
    ax.set_xlabel("Öğrenci sayısı", fontsize=22)
    ax.set_title("4-B Anketi: En çok merak ettiğim inanç esası\n(24 öğrenci, her öğrenci bir esas seçti)", fontsize=22, fontweight="bold", color=DIN["koyu"], pad=14)
    ax.grid(axis="x", color="#DDDDDD"); ax.set_axisbelow(True)
    for k in ("top", "right"): ax.spines[k].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, f"{KOD}_P41.png"), facecolor="white"); plt.close(fig); print("ok P41")

if __name__ == "__main__":
    sec = sys.argv[1:]
    g = dict(globals())
    for ad in sorted(k for k in g if k.startswith("P") and k[1:].isdigit()):
        if not sec or ad in sec:
            try: g[ad]()
            except Exception as e: import traceback; traceback.print_exc(); print("HATA", ad, e)
