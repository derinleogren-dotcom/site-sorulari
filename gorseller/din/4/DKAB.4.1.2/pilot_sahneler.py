"""DKAB.4.1.2 Tekbir ve salavatı söyler · PİLOT görselleri (19.12.2026).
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
from _din4 import deniz_feneri, rahle, mushaf, takvim, yildiz5, ses_dalgasi, cami_siluet, tesbih as tesbih_c, kalp

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "DKAB.4.1.2"
W = 1200
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_F = {False: ImageFont.truetype(FONT, 100), True: ImageFont.truetype(FONTB, 100)}
KUCUK = []
KONTUR = "#3A3A3A"; YAZI = "#22262B"
RENK6 = ["#0f8b8d", "#4A7FC1", "#8A6BB8", "#E07A3F", "#6BAA5A", "#C9A13B"]
ACIK6 = ["#D7F0F0", "#DCE8F6", "#E9E1F4", "#FBE3D3", "#E1F0DA", "#F6EDCF"]
ESAS = ["Allah'a iman", "Meleklere iman", "Kitaplara iman", "Peygamberlere iman", "Ahiret gününe iman", "Kader ve kazaya iman"]

# ------------------------------------------------------------------ yazı
def olc(s, fs, b=False): return _F[b].getlength(s) * fs / 100
def esc(s): return html.escape(s, quote=False)

def T(x, y, s, fs=40, renk=YAZI, anc="middle", b=False, aci=0, extra=""):
    """Tek satır yazı; y = taban çizgisi."""
    if fs < 31.9: KUCUK.append((s, fs))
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

def TK(x, y, w, h, s, fs=40, renk=YAZI, b=False, hiza="middle", min_fs=32, ara=1.25, dikey="orta"):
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
    g += TK(x + pad, y + pad * 0.6, w - 2 * pad, h - pad * 1.2, s, fs, renk, b, hiza, min_fs=32)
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
        if bas[j]: g.append(TK(xx + 8, y + 4, c - 16, bh - 8, bas[j], fs, bas_yazi, True, min_fs=32))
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
                g.append(TK(xx + 14, yy + 3, c - 28, rh - 6, v, fs, YAZI, False, h_, min_fs=32))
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
    yol = os.path.join(OUT, f"{KOD}_{ad}"); s.kaydet(yol); kucult(yol + ".png")
    print("ok", ad, ("KÜÇÜK YAZI: " + str(KUCUK[:3])) if KUCUK else ""); KUCUK.clear()

def kucult(png):
    """2400 px kaynağı 1600 px, 48 renk paletli (titreşimsiz) kopyaya çevirir: test PDF ≤ 4 MB için."""
    from PIL import Image
    im = Image.open(png).convert("RGB")
    if im.width > 1600: im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    im.quantize(48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(png, optimize=True)
    sv = png[:-4] + ".svg"
    if os.path.exists(sv): os.remove(sv)


# ================================================================== DKAB.4.1.2 ek yardımcılar
SARI_K = "#FFF4C2"
def gunduz_avlu(H, zemin_y):
    return (rect0(-5, -5, W + 10, zemin_y + 10, "#D6ECF8") + rect0(-5, zemin_y, W + 10, H - zemin_y + 10, "#E9DDC6") +
            "".join(line(i, zemin_y, i - 80, H + 5, sw=2, color="#D6C6A6") for i in range(0, W + 200, 140)))

def baslikli_kagit(x, y, w, h, baslik, renk=None, fs=38, dolgu="#FFFFFF", rapt=True, aci=0, ic=""):
    renk = renk or DIN["ana"]
    i = rect(x, y, w, 80, renk, rx=0, sw=2.5) + TK(x + 14, y + 6, w - 28, 68, baslik, fs, "#FFFFFF", True)
    return kagit(x, y, w, h, dolgu, aci=aci, rapt=False, ic=i + ic) + (raptiye(x + 24, y + 22) + raptiye(x + w - 24, y + 22) if rapt else "")

def numara_d(cx, cy, n, r=30, renk=None):
    return circle(cx, cy, r, renk or DIN["koyu"], sw=2.5) + T(cx, cy + r * 0.42, str(n), r * 1.2, "#FFFFFF", b=True)

def harf_d(cx, cy, h, r=30, renk="#B4442F"):
    return circle(cx, cy, r, "#FFFFFF", sw=4, extra=f'style="stroke:{renk}"') + T(cx, cy + r * 0.42, h, r * 1.2, renk, b=True)

def oda_zemin(H, zemin_y, duvar_renk="#F3EBDD"):
    return duvar(H, duvar_renk, zemin_y=zemin_y)

def kurbani(x, zemin, h, ayna=False):
    return p("kurbanlik_koyun", x, zemin, h=h, ayna=ayna)

def yesil_kubbe(x, zemin, h):
    """Mescid-i Nebevi benzeri yeşil kubbe + minare (insansız, sade)."""
    w = h * 1.3
    g = rect(x - w * 0.42, zemin - h * 0.42, w * 0.84, h * 0.42, "#F1E6CF", sw=2.5)
    g += f'<path d="M{f(x-w*0.17)},{f(zemin-h*0.42)} Q{f(x-w*0.17)},{f(zemin-h*0.82)} {f(x)},{f(zemin-h*0.86)} Q{f(x+w*0.17)},{f(zemin-h*0.82)} {f(x+w*0.17)},{f(zemin-h*0.42)} Z" fill="#3E9B5A" stroke="{KONTUR}" stroke-width="2.5"/>'
    g += rect(x - w * 0.19, zemin - h * 0.47, w * 0.38, h * 0.06, "#F1E6CF", sw=2)
    for dx in (-0.36, 0.36):
        mx = x + dx * w
        g += rect(mx - h * 0.035, zemin - h * 0.98, h * 0.07, h * 0.98, "#F7F0E1", sw=2.5) + poly([(mx - h * 0.05, zemin - h * 0.98), (mx + h * 0.05, zemin - h * 0.98), (mx, zemin - h * 1.12)], "#3E9B5A", sw=2)
    for i in range(5):
        g += f'<path d="M{f(x-w*0.36+i*w*0.18-15)},{f(zemin-4)} v-40 a15,15 0 0 1 30,0 v40 Z" fill="#B98C5A" stroke="{KONTUR}" stroke-width="2"/>'
    return g

def minare_ses(x, zemin, h):
    """Tek minare + hoparlör + ses dalgası."""
    g = rect(x - h * 0.05, zemin - h, h * 0.1, h, "#EDE3CF", sw=2.5) + poly([(x - h * 0.065, zemin - h), (x + h * 0.065, zemin - h), (x, zemin - h * 1.2)], "#5E7FA8", sw=2.5)
    g += rect(x - h * 0.085, zemin - h * 0.74, h * 0.17, h * 0.035, "#D9C7A3", sw=2) + rect(x - h * 0.08, zemin - h * 0.9, h * 0.16, h * 0.035, "#D9C7A3", sw=2)
    g += poly([(x + h * 0.05, zemin - h * 0.82), (x + h * 0.13, zemin - h * 0.86), (x + h * 0.13, zemin - h * 0.76)], "#8B9199", sw=2)
    return g + ses_dalgasi(x + h * 0.15, zemin - h * 0.81, h * 0.07, 3, 0)

# ================================================================== SAHNELER (test)
def P01():  # cami panosu: bayram sabahı programı
    H = 860; s = Sahne(W, H); s.ekle(gunduz_avlu(H, 700))
    s.ekle(p("bayrak_dizisi", 300, 150, h=120), p("cami_dis", 300, 730, h=560))
    s.ekle(rect(590, 680, 20, 120, "#7A5230"), rect(1100, 680, 20, 120, "#7A5230"))
    ic = TK(600, 125, 520, 50, "Ramazan Bayramı · 1. gün", 34, DIN["koyu"], True)
    ic += tablo(600, 190, [150, 370], 98, ["Saat", "Program"], [["07.30", "Cami kapıları açılır."], ["07.45", "Bayram tekbirleri"], ["08.05", "Bayram namazı"], ["08.20", "Bayramlaşma"]], fs=34, hiza=["middle", "start"])
    s.ekle(baslikli_kagit(580, 40, 560, 650, "BAYRAM SABAHI PROGRAMI", fs=32, ic=ic, rapt=False))
    kaydet_(s, "P01")

def P02():  # Yusuf'un teşrik tekbiri çizelgesi
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H))
    gun = ["Arife", "1. gün", "2. gün", "3. gün", "4. gün"]
    dolu = [5, 5, 2, 0, 0]
    sat = [[g] + ["✓" if j < dolu[i] else "" for j in range(5)] for i, g in enumerate(gun)]
    ic = T(600, 150, "Yusuf'un Teşrik Tekbiri Çizelgesi", 40, DIN["koyu"], b=True)
    ic += tablo(70, 190, [200, 172, 172, 172, 172, 172], 88, ["Gün", "Sabah", "Öğle", "İkindi", "Akşam", "Yatsı"], sat, fs=34)
    ic += tik(400, 770, 0.7) + T(440, 782, "= tekbir getirdim", 34, YAZI, "start")
    s.ekle(kagit(40, 80, 1120, 740, "#FFFFFF", ic=ic))
    s.ekle(p("kalemlik", 1080, 900, h=90))
    kaydet_(s, "P02")

def P03():  # sınıf mesaj grubu
    H = 1080; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    x, y, w, h = 220, 20, 760, 1040
    s.ekle(telefon(x, y, w, h, "4-B Din Kültürü"))
    yy = y + 182
    msj = [("Öğretmen", "Peygamberimizin adını duyunca ne deriz?", False, "#FFF4C2"), ("Ece", "Allahu ekber deriz.", False, None),
           ("Kerem", "Bismillah deriz.", False, None), ("Ayşe", "Sallallahu aleyhi ve sellem deriz.", False, None), ("Yusuf", "Elhamdülillah deriz.", False, None)]
    renk = {"Öğretmen": "#B4442F", "Ece": "#4A7FC1", "Kerem": "#E07A3F", "Ayşe": "#8A6BB8", "Yusuf": "#3E8E41"}
    for ad, t, sag, d in msj:
        bw = 640; bx = x + 50
        sat = sar(t, 34, bw - 40); bh = 50 + len(sat) * 42 + 22
        s.ekle(rect(bx, yy, bw, bh, d or "#FFFFFF", rx=22, sw=2.5), T(bx + 20, yy + 42, ad, 32, renk[ad], "start", True))
        for i, l in enumerate(sat): s.ekle(T(bx + 20, yy + 88 + i * 42, l, 34, YAZI, "start"))
        yy += bh + 16
    s.ekle(p("kitap_yigini", 1100, 1060, h=140), p("kalemlik", 110, 1060, h=150))
    kaydet_(s, "P03")

def P04():  # ezan sözleri kartı
    H = 900; s = Sahne(W, H); s.ekle(oda_zemin(H, 800, "#EAF1F6"))
    s.ekle(rect(40, 60, 250, 380, "#D6ECF8", sw=4), minare_ses(150, 440, 300), rect(40, 60, 250, 380, "none", sw=8, extra='style="stroke:#B98C5A"'), line(165, 60, 165, 440, sw=6, color="#B98C5A"))
    rows = [["Allahu ekber", "4 kez"], ["Eşhedü en lâ ilâhe illallah", "2 kez"], ["Eşhedü enne Muhammeden Rasûlullah", "2 kez"],
            ["Hayye ale's-salâh", "2 kez"], ["Hayye ale'l-felâh", "2 kez"], ["Allahu ekber", "2 kez"], ["Lâ ilâhe illallah", "1 kez"]]
    ic = tablo(345, 140, [650, 160], 78, ["Ezanın sözleri", "Kaç kez?"], rows, fs=33, hiza=["start", "middle"])
    s.ekle(baslikli_kagit(320, 40, 860, 740, "Yusuf'un Kartı: Ezan", fs=38, ic=ic))
    s.ekle(p("saksi_bitki", 130, 805, h=260))
    kaydet_(s, "P04")

def P05():  # Kerem'in "Ne zaman ne söyleriz?" tablosu
    H = 880; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(defter_sayfa(80, 30, 1040, 820, cizgi=900, ilk=900))
    s.ekle(T(600, 110, "Ne zaman ne söyleriz?", 44, DIN["koyu"], b=True), T(1080, 165, "Hazırlayan: Kerem", 32, "#5E6670", "end"))
    rows = [["1", "Ezan okunmaya başlarken", "✓", ""], ["2", "Peygamberimizin adı anılınca", "", "✓"],
            ["3", "Namaza başlarken", "", "✓"], ["4", "Kurban Bayramında farz namazdan sonra", "", ""]]
    rows[3][2] = "✓"
    s.ekle(tablo(140, 195, [80, 520, 170, 170], 120, ["No", "Durum", "Tekbir", "Salavat"], rows, fs=34, hiza=["middle", "start", "middle", "middle"], bas_h=90))
    s.ekle(kalem_c(1135, 860, 1190, 560))
    kaydet_(s, "P05")

def P06():  # teşrik grafiği (tahta)
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    gun = ["Arife", "1. gün", "2. gün", "3. gün", "4. gün"]; deg = [5, 5, 5, 5, 3]
    fig, ax = plt.subplots(figsize=(12, 7.6), dpi=200)
    fig.patch.set_facecolor("#2F5D4A"); ax.set_facecolor("#2F5D4A")
    ax.bar(gun, deg, color=["#F7C948", "#9CC8E0", "#9CC8E0", "#9CC8E0", "#F4A6A0"], edgecolor="white", linewidth=2, width=0.6)
    for i, v in enumerate(deg): ax.text(i, v + 0.12, str(v), ha="center", fontsize=28, fontweight="bold", color="white")
    ax.set_ylim(0, 6); ax.set_yticks(range(0, 7))
    ax.tick_params(colors="white", labelsize=26)
    ax.set_ylabel("Vakit sayısı", fontsize=26, color="white"); ax.set_xlabel("Kurban Bayramı günleri", fontsize=26, color="white")
    ax.set_title("Teşrik tekbiri getirilen vakit sayısı", fontsize=30, fontweight="bold", color="#F7E27A", pad=16)
    for k in ("top", "right"): ax.spines[k].set_visible(False)
    for k in ("left", "bottom"): ax.spines[k].set_color("white")
    ax.grid(axis="y", color="#5C8A76"); ax.set_axisbelow(True)
    fig.tight_layout(); yol = os.path.join(OUT, f"{KOD}_P06.png"); fig.savefig(yol, facecolor=fig.get_facecolor()); plt.close(fig); kucult(yol); print("ok P06")

def P07():  # mihrap ve iki levha
    H = 860; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#F4EBDA"), rect0(-5, 700, W + 10, 170, "#B4442F"))
    for i in range(0, W, 100): s.ekle(line(i, 700, i, H, sw=2, color="#8E3324"))
    s.ekle(p("mihrap", 600, 720, h=560))
    for cx, t in ((195, "Allah\n(cc)"), (1005, "Muhammed\n(sav)")):
        s.ekle(p("hat_cerceve", cx, 560, h=380), circle(cx, 370, 118, "#FFFDF4", sw=0), TK(cx - 100, 300, 200, 140, t, 40, "#1F4E79", True, min_fs=32))
    s.ekle(p("kandil_nis", 600, 150, h=1) if False else "")
    kaydet_(s, "P07")

def P08():  # karışık tekbir kartları
    H = 820; s = Sahne(W, H); s.ekle(masa_zemin(H))
    kartlar = [(1, "Allahu ekber ve lillâhi'l-hamd.", 60, 90, -4, RENK6[3]), (2, "Allahu ekber, Allahu ekber.", 640, 70, 3, RENK6[1]),
               (3, "Lâ ilâhe illallahu vallahu ekber.", 330, 400, -2, RENK6[4])]
    for n, t, x, y, a, r in kartlar:
        g = kart(x, y, 500, 230, t, "#FFFFFF", r, 40, True) + numara_d(x + 40, y + 36, n, 30, r)
        s.ekle(f'<g transform="rotate({a} {x+250} {y+115})">{g}</g>')
    s.ekle(p("kalemlik", 1050, 790, h=160), p("tesbih", 150, 790, h=170))
    kaydet_(s, "P08")

def P09():  # dededen kartpostal
    H = 820; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    s.ekle(f'<rect x="48" y="48" width="1110" height="730" fill="#000" opacity="0.13"/>', rect(40, 40, 1110, 730, "#FFFDF6", sw=3))
    s.ekle(rect(70, 70, 480, 670, "#F6E3B8", sw=2), rect(70, 70, 480, 330, "#CFE6F5", sw=0), p("kabe", 310, 560, h=330))
    s.ekle(T(310, 140, "Mekke", 40, DIN["koyu"], b=True))
    s.ekle(line(590, 90, 590, 740, sw=2, color="#A7AFB8"))
    s.ekle(rect(1010, 70, 110, 130, "#FFFFFF", sw=2, extra='stroke-dasharray="6 4"'), p("hurma", 1065, 185, h=90))
    s.ekle(TK(615, 220, 510, 520, "Sevgili Yusuf, Kâbe'yi ilk gördüğümde \"Allahu ekber\" dedim. Tavafa başlarken de tekbir getirdim. Medine'de Peygamberimizin mescidinde bol bol salavat getirdim. Sevgiyle, deden", 33, "#2B4C7E", hiza="start", dikey="ust", min_fs=32))
    kaydet_(s, "P09")

def P10():  # dört resim kartı
    H = 900; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1E6", zemin_y=960, supurge=False)); s.ekle(mantar_pano(20, 20, 1160, 860))
    poz = [(70, 70), (620, 70), (70, 470), (620, 470)]
    alt = ["Ezan okunuyor", "Namaza başlarken", "Peygamberimizin hayatı okunuyor", "Mevlid Kandili programı"]
    for i, (x, y) in enumerate(poz):
        s.ekle(f'<rect x="{x+7}" y="{y+9}" width="510" height="370" rx="14" fill="#000" opacity="0.13"/>', rect(x, y, 510, 370, "#FFFFFF", rx=14))
        if i == 0: s.ekle(rect(x + 15, y + 15, 480, 245, "#D6ECF8", rx=8, sw=0), minare_ses(x + 200, y + 255, 210))
        if i == 1: s.ekle(rect(x + 15, y + 15, 480, 245, "#F4EBDA", rx=8, sw=0), p("seccade", x + 255, y + 255, h=230))
        if i == 2: s.ekle(rect(x + 15, y + 15, 480, 245, "#FFF6E5", rx=8, sw=0), p("kitap_acik", x + 255, y + 250, h=200))
        if i == 3: s.ekle(rect(x + 15, y + 15, 480, 245, DIN["gece"], rx=8, sw=0), yildizlar(480, 80, 10, 4, 4, y0=y + 10).replace('cx="', 'cx="') , cami_siluet(x + 255, y + 258, 200, "#1E2A44", "#F7E27A"))
        s.ekle(numara_d(x + 45, y + 45, i + 1, 30), TK(x + 15, y + 262, 480, 100, alt[i], 34, YAZI, True))
        s.ekle(raptiye(x + 255, y + 12))
    kaydet_(s, "P10")

def P11():  # çocuk dergisi sayfası
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    s.ekle(f'<rect x="88" y="38" width="1030" height="840" fill="#000" opacity="0.13"/>', rect(80, 30, 1030, 840, "#FFFFFF", sw=3))
    s.ekle(rect(80, 30, 1030, 90, "#E07A3F", sw=3), T(595, 92, "Peygamberimizin Çocukluğu", 44, "#FFFFFF", b=True))
    s.ekle(rect(110, 150, 420, 400, "#FBE7C4", sw=2), rect(110, 150, 420, 200, "#CFE6F5", sw=0), p("hurma_agaci", 210, 520, h=330), p("cadir_karargah", 410, 520, h=1) if False else "")
    for i, (hx, hw) in enumerate([(300, 110), (420, 90)]):
        s.ekle(rect(hx, 420, hw, 110, "#E8D3A8", sw=2.5), rect(hx + hw * 0.35, 470, hw * 0.3, 60, "#8A5A35", sw=2))
    s.ekle(TK(560, 150, 520, 420, "Hz. Muhammed (sav) Mekke'de doğdu. Küçük yaşta annesini ve babasını kaybetti. Onu önce dedesi, sonra amcası büyüttü. Herkes onu dürüstlüğü için çok severdi.", 34, YAZI, hiza="start", dikey="ust"))
    s.ekle(TK(110, 580, 970, 140, "Mekke'de herkes ona \"Muhammedü'l-Emin\" yani \"güvenilir Muhammed\" derdi.", 34, YAZI, hiza="start", dikey="ust"))
    s.ekle(rect(110, 740, 970, 100, "#FFF4C2", rx=10, sw=2.5), T(140, 805, "Kısaltma: (sav) =", 36, YAZI, "start", True), soru_kutusu(500, 752, 560, 76), T(780, 805, "?", 48, DIN["koyu"], b=True))
    kaydet_(s, "P11")

def P12():  # tesbihat kartı + seccade + tesbih
    H = 860; s = Sahne(W, H); s.ekle(oda_zemin(H, 720, "#EFE6F3"))
    s.ekle(p("seccade", 260, 860, h=420), p("tesbih", 520, 850, h=150))
    ic = tablo(560, 170, [110, 330, 170], 110, ["Sıra", "Söz", "Kaç kez?"], [["1.", "Sübhanallah", "33"], ["2.", "Elhamdülillah", "33"], ["3.", "Allahu ekber", "33"]], fs=36, hiza=["middle", "start", "middle"])
    s.ekle(baslikli_kagit(530, 40, 640, 620, "Namazdan sonra tesbihat", fs=36, ic=ic, dolgu="#FFFDF4"))
    s.ekle(p("saat_duvar", 200, 300, h=200))
    kaydet_(s, "P12")

def P13():  # Ece'nin gözlem tablosu
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(rect(70, 20, 1060, 860, "#8A5A35", rx=24), rect(95, 70, 1010, 790, "#FFFFFF", sw=2.5), rect(480, 10, 240, 70, "#B7BCC4", rx=12))
    s.ekle(T(600, 140, "Ece'nin Gözlem Tablosu · 14 Ekim", 38, DIN["koyu"], b=True))
    rows = [["06.50", "Evde; sabah ezanı okunuyordu.", "Allahu ekber"],
            ["12.30", "Okulda; Peygamberimizin hayatı anlatılıyordu.", "Sallallahu aleyhi ve sellem"],
            ["13.15", "Camide; dedem öğle namazına başlıyordu.", "Allahu ekber"],
            ["20.30", "Evde; televizyonda kandil programı vardı.", "Allahümme salli alâ Muhammed"]]
    s.ekle(tablo(115, 175, [130, 480, 360], 158, ["Saat", "Nerede, ne oluyordu?", "Duyduğum söz"], rows, fs=33, hiza=["middle", "start", "start"], bas_h=80))
    kaydet_(s, "P13")

def P14():  # buzdolabında radyo yayın akışı
    H = 900; s = Sahne(W, H); s.ekle(oda_zemin(H, 800, "#E8F0F3"))
    s.ekle(rect(80, 20, 720, 860, "#EEF3F7", rx=24), line(80, 300, 800, 300, sw=3), rect(110, 80, 26, 180, "#A7AFB8", rx=8), rect(110, 340, 26, 220, "#A7AFB8", rx=8))
    ic = tablo(185, 250, [150, 460], 105, ["Saat", "Bölüm"], [["20.00", "Kur'an-ı Kerim tilaveti"], ["20.20", "Peygamberimizin hayatından hikâyeler"], ["20.40", "Hep birlikte salavat"], ["21.00", "Kandil ilahileri"]], fs=33, hiza=["middle", "start"])
    s.ekle(baslikli_kagit(165, 70, 650, 730, "Mevlid Kandili Özel Yayını", fs=34, ic=TK(185, 165, 610, 60, "Radyo Gönül · Perşembe akşamı", 32, DIN["koyu"], True) + ic, rapt=False))
    s.ekle(circle(200, 92, 18, "#D9574F"), circle(780, 92, 18, "#4A7FC1"))
    s.ekle(rect(850, 520, 330, 24, "#8A5A35"), p("radyo", 1010, 520, h=200), p("vazo_cicekli", 1010, 790, h=1) if False else "", p("saksi_bitki", 1010, 805, h=230))
    kaydet_(s, "P14")

def P15():  # Kerem'in D/Y çalışma kâğıdı
    H = 880; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(kagit(40, 30, 1120, 820, "#FFFFFF", rapt=False))
    s.ekle(T(600, 105, "Doğru mu, yanlış mı?", 42, DIN["koyu"], b=True), T(1120, 160, "Ad: Kerem", 34, "#5E6670", "end"))
    cum = ["Ezan tekbirle başlar.", "Salavat, Peygamberimiz için yapılan duadır.", "Teşrik tekbirleri Ramazan Bayramında getirilir.", "\"Allahu ekber\", \"Allah en büyüktür\" demektir."]
    s.ekle(T(930, 220, "D", 40, "#3E8E41", b=True), T(1060, 220, "Y", 40, "#D9574F", b=True))
    for i, c in enumerate(cum):
        y = 250 + i * 145
        s.ekle(rect(70, y, 1060, 125, "#F7FAFC" if i % 2 else "#FFFFFF", rx=10, sw=2), T(110, y + 75, f"{i+1}.", 38, DIN["koyu"], "middle", True),
               TK(150, y + 8, 700, 110, c, 34, YAZI, hiza="start"))
        for k, cx in enumerate((930, 1060)):
            s.ekle(rect(cx - 40, y + 22, 80, 80, "#FFFFFF", rx=8, sw=3))
        s.ekle(carpi(930, y + 62, 1.3, "#2B4C7E"))
    s.ekle(kalem_c(820, 870, 1150, 820))
    kaydet_(s, "P15")

def P16():  # Kurban Bayramı namaz vakitleri çizelgesi
    H = 860; s = Sahne(W, H); s.ekle(gunduz_avlu(H, 760))
    s.ekle(mantar_pano(20, 20, 1160, 810))
    vak = [["Arife", "04.31", "13.03", "16.53", "20.08", "21.43"], ["1. gün", "04.30", "13.03", "16.54", "20.09", "21.44"],
           ["2. gün", "04.29", "13.04", "16.54", "20.10", "21.45"], ["3. gün", "04.28", "13.04", "16.55", "20.11", "21.46"], ["4. gün", "04.27", "13.04", "16.56", "20.12", "21.47"]]
    ic = tablo(85, 200, [200, 170, 170, 170, 170, 170], 96, ["Gün", "Sabah", "Öğle", "İkindi", "Akşam", "Yatsı"], vak, fs=34)
    s.ekle(baslikli_kagit(65, 60, 1070, 730, "Kurban Bayramı Namaz Vakitleri", fs=38, ic=ic, rapt=True))
    kaydet_(s, "P16")

def P17():  # kurban yeri bilgi kartı
    H = 860; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, 560, "#D6ECF8"), rect0(-5, 550, W + 10, 320, "#A9CF84"))
    for x in range(20, 1200, 90): s.ekle(rect(x, 520, 18, 150, "#B98C5A", sw=2))
    s.ekle(rect(0, 560, 1200, 16, "#B98C5A", sw=2), rect(0, 620, 1200, 16, "#B98C5A", sw=2))
    s.ekle(kurbani(180, 820, 260), kurbani(420, 840, 240, ayna=True))
    ic = TK(610, 150, 540, 130, "1. Kurbanlık hayvan sağlıklı olmalıdır.", 34, YAZI, hiza="start")
    ic += TK(610, 280, 540, 130, "2. Hayvana eziyet edilmemelidir.", 34, YAZI, hiza="start")
    ic += T(610, 470, "3. Kesim sırasında söylenir:", 34, YAZI, "start") + T(610, 545, "\"Bismillâhi", 38, YAZI, "start", True) + soru_kutusu(880, 497, 220, 70) + T(990, 547, "?", 48, DIN["koyu"], b=True) + T(1108, 545, "\"", 38, YAZI, "start", True)
    s.ekle(rect(870, 640, 24, 200, "#8A5A35"), baslikli_kagit(590, 40, 580, 600, "Kurban Yeri · Bilgi Kartı", fs=34, rapt=False, ic=ic))
    kaydet_(s, "P17")

def P18():  # anket grafiği
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    ad = ["Camide", "Evde", "Okulda", "Radyo / TV'de"]; deg = [9, 7, 5, 3]
    fig, ax = plt.subplots(figsize=(12, 7.6), dpi=200)
    ax.bar(ad, deg, color=[RENK6[0], RENK6[4], RENK6[1], RENK6[3]], edgecolor="#3A3A3A", linewidth=1.5, width=0.6)
    for i, v in enumerate(deg): ax.text(i, v + 0.15, str(v), ha="center", fontsize=28, fontweight="bold")
    ax.set_ylim(0, 10.5); ax.set_yticks(range(0, 11)); ax.tick_params(labelsize=25)
    ax.set_ylabel("Öğrenci sayısı", fontsize=26)
    ax.set_title("4-B Anketi: Salavatı en son nerede duydun?", fontsize=29, fontweight="bold", color=DIN["koyu"], pad=16)
    ax.grid(axis="y", color="#DDDDDD"); ax.set_axisbelow(True)
    for k in ("top", "right"): ax.spines[k].set_visible(False)
    fig.tight_layout(); yol = os.path.join(OUT, f"{KOD}_P18.png"); fig.savefig(yol, facecolor="white"); plt.close(fig); kucult(yol); print("ok P18")

def P19():  # tahtada iki halka (Venn)
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1F6", zemin_y=900, supurge=False))
    s.ekle(tahta(40, 40, 1120, 740))
    s.ekle(circle(440, 475, 300, "none", sw=6, extra='style="stroke:#F7E27A"'), circle(760, 475, 300, "none", sw=6, extra='style="stroke:#9CE0C8"'))
    s.ekle(T(300, 125, "TEKBİR", 44, "#F7E27A", b=True), T(900, 125, "SALAVAT", 44, "#9CE0C8", b=True))
    s.ekle(kart(110, 250, 300, 140, "\"Allahu ekber\" denir.", "#FFF4C2", "#C9A13B", 34, True), kart(110, 460, 300, 140, "Ezanın başında söylenir.", "#FFF4C2", "#C9A13B", 34, True))
    s.ekle(kart(790, 250, 300, 140, "Peygamberimiz için dua edilir.", "#DFF5EC", "#3E9B7A", 34, True), kart(790, 460, 300, 140, "Adı anılınca söylenir.", "#DFF5EC", "#3E9B7A", 34, True))
    s.ekle(soru_kutusu(510, 390, 180, 160), T(600, 500, "?", 90, DIN["koyu"], b=True), T(600, 640, "Ortak", 36, "#FFFFFF", b=True))
    kaydet_(s, "P19")

def P20():  # balkondan kandil gecesi mahya
    H = 860; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, DIN["gece"]), yildizlar(W, 300, 40, 7, 4))
    s.ekle(hilal(1080, 110, 50, gok_renk=DIN["gece"]) if 'hilal' in globals() else "")
    cx, zem = 600, 640; h = 460; w = h * 1.4
    s.ekle(cami_siluet(cx, zem, h, "#1E2A44", "#F7E27A").split('<path d="M' + f(cx - w * 0.45))[0])
    s.ekle(f'<path d="M{f(cx-w*0.45)},{f(zem-h*0.82)} Q{f(cx)},{f(zem-h*0.70)} {f(cx+w*0.45)},{f(zem-h*0.82)}" fill="none" stroke="#9AA5B8" stroke-width="2"/>')
    s.ekle(T(cx, zem - h * 0.70, "MEVLİD KANDİLİ", 60, "#FFE680", b=True, extra='stroke="#FFF6C8" stroke-width="1" stroke-dasharray="3 5" letter-spacing="4"'))
    s.ekle(rect0(-5, zem, W + 10, H - zem + 10, "#5B4636"))
    for x in range(0, W + 40, 60): s.ekle(rect(x, 690, 16, 170, "#C9CDD2", sw=2))
    s.ekle(rect(-5, 680, W + 10, 22, "#E6E8EB", sw=2))
    s.ekle(p("saksi_bitki", 130, 870, h=260), p("saksi_bitki", 1080, 870, h=220))
    kaydet_(s, "P20")

def P21():  # tekbirin okunuşu ve anlamı tablosu (kitap)
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6F0E0", "#D2E3C8"))
    s.ekle(rect(30, 30, 1140, 800, "#1F6B4F", rx=20), rect(60, 50, 1080, 760, "#FFFDF4", rx=8, sw=2.5), line(600, 50, 600, 810, sw=2, color="#D8CCB6"))
    s.ekle(T(600, 125, "Tekbirin okunuşu ve anlamı", 42, DIN["koyu"], b=True))
    rows = [["Allahu ekber, Allahu ekber.", "Allah en büyüktür, Allah en büyüktür."], ["Lâ ilâhe illallahu vallahu ekber.", ""],
            ["Allahu ekber ve lillâhi'l-hamd.", "Allah en büyüktür ve hamd yalnızca O'na mahsustur."]]
    s.ekle(tablo(90, 170, [480, 540], 180, ["Okunuşu", "Anlamı"], rows, fs=34, hiza=["start", "start"], bas_h=80))
    s.ekle(soru_kutusu(595, 450, 495, 140), T(842, 540, "?", 70, DIN["koyu"], b=True))
    kaydet_(s, "P21")

def P22():  # Kerem'in bayram tebrik kartı
    H = 880; s = Sahne(W, H); s.ekle(masa_zemin(H, "#F3E3E8", "#E6CED6"))
    s.ekle(f'<rect x="108" y="38" width="980" height="800" rx="16" fill="#000" opacity="0.13"/>', rect(100, 30, 980, 800, "#FFFDF6", rx=16, sw=3), rect(125, 55, 930, 750, "none", rx=10, sw=6, extra='style="stroke:#C9A13B"'))
    s.ekle(p("tezhip_motif", 590, 230, h=150))
    s.ekle(TK(170, 250, 840, 200, "Allahu ekber, Allahu ekber. Lâ ilâhe illallahu vallahu ekber. Allahu ekber ve Elhamdülillah.", 38, "#1F6B4F", True))
    s.ekle(line(300, 480, 880, 480, sw=2, color="#C9A13B"))
    s.ekle(TK(170, 500, 840, 180, "Sevgili dedeciğim, Kurban Bayramın kutlu olsun! Ellerinden öperim.", 36, YAZI))
    s.ekle(T(1000, 760, "Kerem", 38, "#2B4C7E", "end", True))
    s.ekle(p("bayram_sekeri", 1120, 870, h=170), p("kalemlik", 110, 870, h=150))
    kaydet_(s, "P22")


def P23():  # Kerem'in karışık notları (K L M N)
    H = 900; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1E6", zemin_y=960, supurge=False)); s.ekle(mantar_pano(20, 20, 1160, 860))
    s.ekle(rect(200, 45, 800, 72, "#FFFFFF", rx=12), T(600, 97, "Kerem'in Kurban Bayramı notları", 38, DIN["koyu"], b=True))
    notlar = [("K", "Bayram sabahı camide bayram tekbirlerini söyledik, sonra namazı kıldık.", "#FBE38E", 70, 130, -3),
              ("L", "Arife günü sabah namazından sonra dedem ilk teşrik tekbirini getirdi.", "#BFE3F5", 620, 140, 2),
              ("M", "Bayramın 4. günü ikindi namazından sonra son teşrik tekbirini getirdik.", "#F9C9C2", 80, 500, 2),
              ("N", "Bayramın 2. günü akrabalarımızı ziyaret ettik.", "#CDEBC0", 630, 510, -2)]
    for hf, t, r, x, y, a in notlar:
        g = (f'<rect x="{x+6}" y="{y+8}" width="490" height="320" fill="#000" opacity="0.13"/>' + rect(x, y, 490, 320, r, sw=2.5) +
             TK(x + 30, y + 80, 430, 230, t, 36, YAZI, False) + harf_d(x + 50, y + 50, hf, 32) + raptiye(x + 245, y + 18))
        s.ekle(f'<g transform="rotate({a} {x+245} {y+160})">{g}</g>')
    kaydet_(s, "P23")

def P24():  # tekbir-salavat çarkı
    H = 880; s = Sahne(W, H); s.ekle(duvar(H, "#FFF6E5", zemin_y=960, supurge=False))
    cx, cy, r = 330, 470, 290
    ren = ["#F7C948", "#9CC8E0", "#F4A6A0", "#B7DDA5", "#C9B6E4", "#F6C99A"]
    for i in range(6):
        a1, a2 = math.radians(-90 + i * 60), math.radians(-90 + (i + 1) * 60)
        x1, y1, x2, y2 = cx + r * math.cos(a1), cy + r * math.sin(a1), cx + r * math.cos(a2), cy + r * math.sin(a2)
        s.ekle(f'<path d="M{f(cx)},{f(cy)} L{f(x1)},{f(y1)} A{r},{r} 0 0 1 {f(x2)},{f(y2)} Z" fill="{ren[i]}" stroke="{KONTUR}" stroke-width="3"/>')
        am = math.radians(-60 + i * 60)
        s.ekle(T(cx + r * 0.65 * math.cos(am), cy + r * 0.65 * math.sin(am) + 28, str(i + 1), 80, YAZI, b=True))
    s.ekle(circle(cx, cy, 30, "#5E6670"), rect(cx - 12, cy + r - 5, 24, 170, "#8A5A35"))
    am = math.radians(-60 + 3 * 60 + 8)
    s.ekle(ok(cx, cy, cx + r * 0.88 * math.cos(am), cy + r * 0.88 * math.sin(am), sw=14, renk="#B4442F", uc=50))
    lst = ["Ezan başlıyor.", "Peygamberimizin adı anıldı.", "Namaza başlıyorum.", "Kandil programında Peygamberimiz anılıyor.", "Bayram sabahı camideyim.", "Siyer kitabı okuyorum."]
    s.ekle(kagit(660, 30, 510, 610, "#FFFFFF", rapt=False))
    s.ekle(T(915, 100, "Çarktaki durumlar", 36, DIN["koyu"], b=True))
    yy = 130
    for i, t in enumerate(lst):
        ls = sar(t, 32, 400); hh = len(ls) * 40 + 22
        s.ekle(circle(700, yy + 30, 22, ren[i], sw=2.5), T(700, yy + 42, str(i + 1), 32, YAZI, b=True))
        for k, l in enumerate(ls): s.ekle(T(740, yy + 42 + k * 40, l, 32, YAZI, "start"))
        yy += hh
    s.ekle(kart(660, 660, 510, 200, "Kural: Tekbir getirilen bölüm sarı kart, salavat getirilen bölüm yeşil kart kazandırır.", "#FFF4C2", "#C9A13B", 33, False))
    kaydet_(s, "P24")

def P25():  # ezber çizelgesi
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#EEF3F1", zemin_y=960, supurge=False)); s.ekle(mantar_pano(20, 20, 1160, 820))
    rows = [["Ece", "✓", "✓", "✓", "✓"], ["Kerem", "✓", "✓", "✗", "✓"], ["Ayşe", "✓", "✓", "✓", "✗"], ["Yusuf", "✓", "✗", "✗", "✓"]]
    ic = tablo(85, 180, [220, 215, 215, 215, 165], 110, ["Öğrenci", "Tekbir 1. bölüm", "Tekbir 2. bölüm", "Tekbir 3. bölüm", "Salavat"], rows, fs=33, bas_h=120)
    ic += tik(330, 780, 0.6) + T(360, 792, "ezberledi", 32, YAZI, "start") + carpi(640, 780, 0.6) + T(670, 792, "henüz ezberlemedi", 32, YAZI, "start")
    s.ekle(baslikli_kagit(65, 60, 1070, 760, "Ezber Yarışması Çizelgesi", fs=38, ic=ic))
    kaydet_(s, "P25")

def P26():  # cami avlusu cuma panosu
    H = 860; s = Sahne(W, H); s.ekle(gunduz_avlu(H, 700))
    s.ekle(p("sadirvan", 250, 780, h=380), p("cami_dis", 210, 520, h=1) if False else "")
    s.ekle(rect(470, 40, 700, 640, "#8A5A35", rx=10), rect(495, 65, 650, 590, "#FFFDF4", sw=2.5))
    s.ekle(rect(495, 65, 650, 90, DIN["ana"], sw=0), T(820, 125, "CAMİ DUYURU PANOSU", 38, "#FFFFFF", b=True))
    s.ekle(T(820, 215, "Bu Cumanın Hutbe Konusu", 36, YAZI, b=True), TK(520, 240, 600, 130, "\"Sevgili Peygamberimiz Hz. Muhammed (sav)\"", 40, "#B4442F", True))
    s.ekle(line(540, 400, 1100, 400, sw=2, color="#A7AFB8"))
    s.ekle(tablo(560, 418, [300, 220], 75, ["Program", "Saat"], [["Hutbe", "13.10"], ["Cuma namazı", "13.30"]], fs=34, hiza=["start", "middle"]))
    s.ekle(rect(800, 680, 24, 130, "#8A5A35"))
    kaydet_(s, "P26")

def P27():  # tavaf krokisi
    H = 900; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#F3EBDD"))
    cx, cy = 450, 460
    s.ekle(circle(cx, cy, 380, "#E9E4DA", sw=3), circle(cx, cy, 250, "#F7F4EE", sw=2))
    for rr in (300, 340):
        s.ekle(f'<path d="M{f(cx+rr)},{f(cy)} A{rr},{rr} 0 1 0 {f(cx)},{f(cy+rr)}" fill="none" stroke="#7FA7D8" stroke-width="6" stroke-dasharray="20 14"/>')
    for a in (40, 160, 280):
        x1, y1 = cx + 320 * math.cos(math.radians(a)), cy + 320 * math.sin(math.radians(a))
        x2, y2 = cx + 320 * math.cos(math.radians(a - 18)), cy + 320 * math.sin(math.radians(a - 18))
        s.ekle(ok(x1, y1, x2, y2, sw=10, renk="#34507A", uc=36))
    k = 150
    s.ekle(f'<g transform="rotate(12 {cx} {cy})">' + rect(cx - k, cy - k, 2 * k, 2 * k, "#2B2B2B", rx=4) + rect(cx - k, cy - k * 0.55, 2 * k, 26, "#C9A13B", sw=0) + "</g>")
    kose = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    def rot(x, y, a=12):
        a = math.radians(a); return cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)
    harfler = ["L", "M", "N", "K"]
    for (sx, sy), hf in zip(kose, harfler):
        px, py = rot(sx * k, sy * k); ox, oy = rot(sx * (k + 70), sy * (k + 70))
        s.ekle(circle(px, py, 12, "#C9A13B", sw=2) if hf != "K" else yildiz5(px, py, 30), harf_d(ox, oy, hf, 34))
    s.ekle(kagit(860, 160, 320, 520, "#FFFFFF", rapt=False))
    s.ekle(T(1020, 220, "Açıklama", 34, DIN["koyu"], b=True), yildiz5(905, 290, 26), TK(940, 255, 230, 90, "Hacer-i Esved köşesi", 32, YAZI, hiza="start"))
    s.ekle(ok(885, 410, 940, 410, sw=8, renk="#34507A", uc=28), TK(950, 365, 220, 90, "Tavaf yönü", 32, YAZI, hiza="start"))
    s.ekle(rect(880, 500, 50, 50, "#2B2B2B"), TK(950, 480, 220, 90, "Kâbe", 32, YAZI, hiza="start"))
    s.ekle(T(1020, 615, "Yukarıdan", 32, "#5E6670"), T(1020, 655, "görünüm", 32, "#5E6670"))
    kaydet_(s, "P27")

def P28():  # "Salavat getirdiğimiz anlar" panosu
    H = 880; s = Sahne(W, H); s.ekle(duvar(H, "#F4F0FA", zemin_y=960, supurge=False)); s.ekle(mantar_pano(20, 20, 1160, 840))
    s.ekle(rect(260, 50, 680, 90, "#8A6BB8", rx=14), T(600, 110, "Salavat getirdiğimiz anlar", 40, "#FFFFFF", b=True))
    nt = [("Peygamberimizin adını duyunca", "Ece", "#FBE38E", 80, 180, -3), ("Kandil gecesi camide Peygamberimiz anılırken", "Kerem", "#BFE3F5", 640, 175, 2),
          ("Ezan okunmaya başlayınca", "Ayşe", "#F9C9C2", 90, 500, 2), ("Peygamberimizin hayatını okurken", "Yusuf", "#CDEBC0", 650, 505, -2)]
    for t, ad, r, x, y, a in nt:
        g = (f'<rect x="{x+6}" y="{y+8}" width="470" height="300" fill="#000" opacity="0.13"/>' + rect(x, y, 470, 300, r, sw=2.5) +
             TK(x + 25, y + 40, 420, 180, t, 36, YAZI, True) + T(x + 445, y + 270, f"– {ad}", 34, "#2B4C7E", "end", True) + raptiye(x + 235, y + 18))
        s.ekle(f'<g transform="rotate({a} {x+235} {y+150})">{g}</g>')
    kaydet_(s, "P28")

def P29():  # takvim yaprağı (arife)
    H = 880; s = Sahne(W, H); s.ekle(duvar(H, "#F5EEDF", zemin_y=960, supurge=False))
    s.ekle(rect(330, 30, 540, 820, "#8A5A35", rx=10), rect(355, 120, 490, 700, "#FFFFFF", sw=2.5))
    for i in range(5): s.ekle(rect(360, 112 - i * 3, 480, 6, "#F2F2F2", sw=1))
    s.ekle(rect(355, 120, 490, 100, "#B4442F", sw=0), T(600, 188, "ZİLHİCCE 9", 46, "#FFFFFF", b=True))
    s.ekle(T(600, 380, "9", 170, YAZI, b=True), T(600, 450, "Cumartesi", 40, "#5E6670"), T(600, 520, "ARİFE GÜNÜ", 44, "#B4442F", b=True))
    s.ekle(TK(380, 540, 440, 200, "Bugün sabah namazından itibaren farz namazlardan sonra teşrik tekbiri getirilir.", 32, YAZI))
    s.ekle(p("kurbanlik_koyun", 600, 810, h=80) if False else "", circle(600, 60, 14, "#5E6670"))
    s.ekle(p("kurbanlik_koyun", 1040, 860, h=230), p("saat_duvar", 1040, 330, h=200), p("seccade", 150, 860, h=330))
    kaydet_(s, "P29")

def P30():  # sınıf gazetesi: müezzinle söyleşi
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    s.ekle(f'<rect x="48" y="38" width="1110" height="840" fill="#000" opacity="0.13"/>', rect(40, 30, 1110, 840, "#FCFAF4", sw=3))
    s.ekle(T(595, 100, "4-B SINIF GAZETESİ", 46, YAZI, b=True), line(70, 125, 1120, 125, sw=4))
    s.ekle(T(70, 180, "Müezzin Ahmet Bey'le söyleştik", 38, "#B4442F", "start", True))
    s.ekle(rect(830, 200, 290, 400, "#D6ECF8", sw=2), minare_ses(940, 600, 360))
    qa = [("Ezanı okurken ilk sözünüz nedir?", "\"Allahu ekber\" ile başlarız. Allah'ın her şeyden büyük olduğunu duyurup insanları namaza çağırırız."),
          ("Bayram sabahları neler yaparsınız?", "Namazdan önce cemaatle birlikte bayram tekbirlerini okuruz."),
          ("Ezan günde kaç kez okunur?", "Günde beş kez, her namaz vaktinde okunur.")]
    yy = 230
    for q, a in qa:
        ls = sar("Soru: " + q, 33, 730, True)
        for l in ls: s.ekle(T(70, yy, l, 33, "#2B4C7E", "start", True)); yy += 42
        ls = sar(a, 33, 730)
        for l in ls: s.ekle(T(70, yy, l, 33, YAZI, "start")); yy += 42
        yy += 30
    kaydet_(s, "P30")

def P31():  # akış şeması
    H = 900; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#F4F7FB"))
    def kutu(x, y, w, h, t, d, k): return kart(x, y, w, h, t, d, k, 34, True, golge=True)
    s.ekle(kutu(400, 20, 400, 100, "Namazı bitirdin.", "#E1F0DA", "#6BAA5A"))
    s.ekle(kutu(250, 180, 700, 150, "Arife sabahı ile bayramın 4. günü ikindisi arasında mısın?", "#FFF4C2", "#C9A13B"))
    s.ekle(kutu(330, 410, 540, 120, "Kıldığın namaz farz mı?", "#FFF4C2", "#C9A13B"))
    s.ekle(kutu(860, 560, 310, 120, "Tesbihatını yap.", "#FFFFFF", KONTUR))
    s.ekle(soru_kutusu(400, 640, 400, 140), T(600, 735, "?", 80, DIN["koyu"], b=True))
    s.ekle(ok(600, 120, 600, 175, sw=7), ok(600, 330, 600, 405, sw=7), ok(600, 530, 600, 635, sw=7))
    s.ekle(T(625, 380, "Evet", 34, "#3E8E41", "start", True), T(625, 595, "Evet", 34, "#3E8E41", "start", True))
    s.ekle(line(950, 255, 1015, 255, sw=7, color=DIN["koyu"]), ok(1015, 255, 1015, 555, sw=7), T(1035, 300, "Hayır", 34, "#D9574F", "start", True))
    s.ekle(ok(870, 470, 1010, 470, sw=7) if False else line(870, 470, 1000, 470, sw=7, color=DIN["koyu"]), T(885, 455, "Hayır", 34, "#D9574F", "start", True))
    kaydet_(s, "P31")

def P32():  # bulmaca
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(kagit(30, 30, 1140, 840, "#FFFFFF", rapt=False))
    s.ekle(T(600, 95, "Tekbir ve Salavat Bulmacası", 40, DIN["koyu"], b=True))
    c = 70; ox, oy = 130, 135
    hucre = {}
    for i, h in enumerate("SALAVAT"): hucre[(1, i)] = h
    for j, h in enumerate("TEKBİR"): hucre[(1 + j, 6)] = h
    for j, h in enumerate("HAMD"): hucre[(0 + j, 1)] = h
    for i, h in enumerate("EZAN"): hucre[(2, 6 + i)] = h
    bos = {(2, 7), (2, 8), (2, 9)}
    sari = (2, 7)
    for (col, row), h in hucre.items():
        x, y = ox + col * c, oy + row * c
        d = "#FFE680" if (col, row) == sari else "#FFFFFF"
        s.ekle(rect(x, y, c, c, d, sw=3))
        if (col, row) not in bos: s.ekle(T(x + c / 2, y + c * 0.7, h, 40, YAZI, b=True))
    for n, (x_, y_) in [(1, (ox + 1.5 * c, oy - 8)), (2, (ox + 0.6 * c, oy + 6.75 * c)), (3, (ox + 2.5 * c, oy + 5.75 * c)), (4, (ox - 0.4 * c, oy + 1.75 * c))]:
        s.ekle(numara_d(x_, y_ - 12, n, 27, "#B4442F"))
    ip = [("1", "Yukarıdan aşağıya: Peygamberimiz için yapılan dua"), ("2", "Soldan sağa: \"Allahu ekber\" demek"),
          ("3", "Yukarıdan aşağıya: Namaza çağrı; tekbirle başlar"), ("4", "Soldan sağa: Tekbirin sonunda geçen \"övgü\" sözü")]
    s.ekle(T(680, 190, "İpuçları", 36, DIN["koyu"], "start", True))
    yy = 240
    for n, t in ip:
        ls = sar(t, 32, 440)
        s.ekle(T(680, yy, n + ".", 32, "#B4442F", "start", True))
        for k, l in enumerate(ls): s.ekle(T(720, yy + k * 40, l, 32, YAZI, "start"))
        yy += len(ls) * 40 + 30
    s.ekle(rect(680, yy + 10, 50, 50, "#FFE680", sw=3), TK(745, yy, 400, 70, "= sarı kutu", 32, YAZI, hiza="start"))
    kaydet_(s, "P32")


# ================================================================== SAHNELER (OYSS)
def P33():  # mürekkep lekeli tekbir kartı
    H = 820; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6F0E0", "#D2E3C8"))
    s.ekle(kagit(90, 40, 1020, 680, "#FFFDF4", rapt=False))
    s.ekle(rect(90, 40, 1020, 90, DIN["ana"], sw=2.5), T(600, 100, "Ece'nin Tekbir Kartı", 40, "#FFFFFF", b=True))
    s.ekle(T(600, 250, "Allahu ekber, Allahu ekber.", 44, "#1F6B4F", b=True))
    s.ekle(f'<path d="M260,330 C300,290 420,300 520,310 C640,280 800,300 930,320 C990,340 980,420 920,440 C800,470 640,450 520,460 C400,480 280,470 240,430 C200,400 220,350 260,330 Z" fill="#1E2A44"/>')
    for cx_, cy_, r_ in [(200, 470, 16), (990, 300, 12), (960, 470, 20), (300, 300, 10)]: s.ekle(circle0(cx_, cy_, r_, "#1E2A44"))
    s.ekle(T(600, 570, "Allahu ekber ve lillâhi'l-hamd.", 44, "#1F6B4F", b=True))
    s.ekle(p("kalemlik", 1080, 800, h=150), f'<g transform="rotate(-20 220 760)">' + rect(120, 740, 200, 40, "#2B4C7E", rx=10) + "</g>")
    kaydet_(s, "P33")

def P34():  # üç numaralı durum paneli
    H = 760; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#F4F7FB"))
    pw = 370
    for i in range(3):
        x = 25 + i * (pw + 20)
        s.ekle(rect(x, 30, pw, 700, "#FFFFFF", rx=14))
        if i == 0:
            s.ekle(rect(x + 12, 42, pw - 24, 470, "#D6ECF8", rx=8, sw=0), rect(x + 12, 440, pw - 24, 72, "#E9DDC6", sw=0), minare_ses(x + 150, 505, 400))
            s.ekle(p("saat_duvar", x + 290, 420, h=110), T(x + 290, 490, "13.05", 34, YAZI, b=True))
            cap = "Öğle ezanı okunuyor."
        elif i == 1:
            s.ekle(rect(x + 12, 42, pw - 24, 470, "#F3EBDD", rx=8, sw=0), tahta(x + 40, 90, pw - 80, 250), TK(x + 50, 110, pw - 100, 210, "Konu: Peygamberimizin hayatı", 34, "#FFFFFF", True))
            s.ekle(p("kitap_yigini", x + pw / 2, 505, h=110))
            cap = "Öğretmen Peygamberimizi anlatıyor."
        else:
            s.ekle(rect(x + 12, 42, pw - 24, 470, "#FCE3C0", rx=8, sw=0), p("cami_dis", x + pw / 2, 510, h=330), p("bayrak_dizisi", x + pw / 2, 160, h=80))
            s.ekle(rect(x + 30, 400, pw - 60, 70, "#B4442F", rx=8), T(x + pw / 2, 448, "Kurban Bayramı", 32, "#FFFFFF", b=True))
            cap = "Bayram namazından önce cemaat toplandı."
        s.ekle(numara_d(x + 45, 75, i + 1, 30), TK(x + 15, 525, pw - 30, 190, cap, 34, YAZI, True))
    kaydet_(s, "P34")

def P35():  # altı numaralı kart
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H, "#DCE9F2", "#C8DAE7"))
    kart_m = ["\"Allahu ekber\" denir.", "Peygamberimiz için dua edilir.", "Ezanın başında söylenir.", "Peygamberimizin adı anılınca söylenir.",
              "Kurban Bayramında farz namazlardan sonra söylenir.", "Sevgi ve saygıyla söylenen güzel sözlerdir."]
    for i, t in enumerate(kart_m):
        r_, c_ = divmod(i, 2); x = 60 + c_ * 560; y = 40 + r_ * 270; a = [-2, 2, 1.5, -1.5, -1, 2][i]
        g = kart(x, y, 520, 230, t, "#FFFFFF", RENK6[i], 36, True) + numara_d(x + 40, y + 38, i + 1, 30, RENK6[i])
        s.ekle(f'<g transform="rotate({a} {x+260} {y+115})">{g}</g>')
    kaydet_(s, "P35")

def P36():  # Kurban Bayramı haftası takvimi
    H = 760; s = Sahne(W, H); s.ekle(duvar(H, "#F5EEDF", zemin_y=900, supurge=False))
    s.ekle(rect(30, 30, 1140, 700, "#FFFFFF", rx=16), rect(30, 30, 1140, 100, "#B4442F", rx=16), rect0(31, 100, 1138, 30, "#B4442F"), T(600, 98, "Kurban Bayramı Haftası", 44, "#FFFFFF", b=True))
    gun = [("Pazartesi", "Arife"), ("Salı", "Bayramın 1. günü"), ("Çarşamba", "Bayramın 2. günü"), ("Perşembe", "Bayramın 3. günü"), ("Cuma", "Bayramın 4. günü")]
    for i, (g, b_) in enumerate(gun):
        x = 50 + i * 222; cw = 212
        s.ekle(rect(x, 160, cw, 540, "#FDF6EC", rx=10, sw=2.5), rect(x, 160, cw, 70, DIN["ana"], rx=10), rect0(x + 1, 200, cw - 2, 30, DIN["ana"]))
        s.ekle(TK(x + 5, 165, cw - 10, 60, g, 32, "#FFFFFF", True))
        s.ekle(T(x + cw / 2, 330, str(14 + i), 80, YAZI, b=True))
        s.ekle(TK(x + 10, 370, cw - 20, 150, b_, 34, "#B4442F", True))
        s.ekle(p("kurbanlik_koyun", x + cw / 2, 680, h=120) if i == 1 else p("bayram_sekeri", x + cw / 2, 680, h=120) if i == 2 else p("tesbih", x + cw / 2, 680, h=110) if i == 4 else "")
    s.ekle(circle(300, 30, 12, "#5E6670"), circle(900, 30, 12, "#5E6670"))
    kaydet_(s, "P36")

def P37():  # zikirmatik + tesbihat kartı
    H = 860; s = Sahne(W, H); s.ekle(oda_zemin(H, 720, "#EAF1F6"))
    ic = tablo(80, 180, [110, 330, 170], 110, ["Tur", "Söz", "Kaç kez?"], [["1.", "Sübhanallah", "33"], ["2.", "Elhamdülillah", "33"], ["3.", "Allahu ekber", "33"]], fs=36, hiza=["middle", "start", "middle"])
    s.ekle(baslikli_kagit(50, 50, 670, 560, "Dedemin tesbihat kartı", fs=36, ic=ic))
    x, y = 800, 120
    s.ekle(f'<rect x="{x+8}" y="{y+10}" width="330" height="520" rx="150" fill="#000" opacity="0.15"/>', rect(x, y, 330, 520, "#4A7FC1", rx=150))
    s.ekle(rect(x + 50, y + 110, 230, 150, "#CFE8C8", rx=12), T(x + 165, y + 150, "Tur: 3", 34, "#2B4C7E", b=True), T(x + 165, y + 235, "12", 80, "#1E2A44", b=True))
    s.ekle(circle(x + 165, y + 380, 75, "#F7C948", sw=3), circle(x + 60, y + 470, 22, "#D9574F", sw=2.5), T(x + 165, y + 115 - 30, "Zikirmatik", 32, "#FFFFFF", b=True))
    s.ekle(p("tesbih", 450, 840, h=140), p("seccade", 160, 870, h=1) if False else "")
    kaydet_(s, "P37")

def P38():  # Ayşe'nin günlüğü
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#F3E3E8", "#E6CED6"))
    s.ekle(defter_sayfa(110, 30, 980, 840, cizgi=900, ilk=900))
    s.ekle(T(600, 110, "Sevgili Günlük,", 42, "#8A3B5E", b=True), T(1060, 160, "Mevlid Kandili günü", 32, "#5E6670", "end"))
    ol = ["Sabah ezanını duyunca uyandım.", "Okulda öğretmenimiz Hz. Muhammed'in (sav) çocukluğunu anlattı.",
          "Öğlen dedem namaza başlarken ellerini kulaklarına kaldırdı.", "Akşam camideki kandil programında Peygamberimiz anıldı."]
    yy = 210
    for i, t in enumerate(ol):
        ls = sar(t, 36, 800)
        s.ekle(numara_d(200, yy + 2, i + 1, 28, "#8A3B5E"))
        for k, l in enumerate(ls): s.ekle(T(250, yy + 14 + k * 46, l, 36, "#2B4C7E", "start"))
        yy += len(ls) * 46 + 50
    s.ekle(kalp(990, 780, 40, "#E98FA0") if 'kalp' in globals() else "")
    kaydet_(s, "P38")

def P39():  # hac albümü: iki fotoğraf
    H = 820; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    s.ekle(rect(40, 30, 1120, 760, "#5B3B22", rx=14), rect(60, 50, 1080, 720, "#F4EBDA", rx=8))
    for i, (x, a) in enumerate([(100, -3), (630, 3)]):
        g = f'<rect x="{x+8}" y="118" width="470" height="600" fill="#000" opacity="0.15"/>' + rect(x, 110, 470, 600, "#FFFFFF", sw=2)
        g += rect(x + 25, 135, 420, 400, "#CFE6F5", sw=1.5) + rect(x + 25, 420, 420, 115, "#F1E3C4", sw=0)
        if i == 0: g += p("kabe", x + 235, 500, h=300)
        else: g += yesil_kubbe(x + 235, 520, 300)
        g += TK(x + 20, 550, 430, 150, ["Mekke: Kâbe'yi ilk gördüğüm an", "Medine: Peygamberimizin mescidinde"][i], 34, "#2B4C7E", True)
        s.ekle(f'<g transform="rotate({a} {x+235} 410)">{g}</g>')
    kaydet_(s, "P39")

def P40():  # ezber grafiği
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    gun = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"]; deg = [8, 12, 15, 20, 24]
    fig, ax = plt.subplots(figsize=(12, 7.6), dpi=200)
    ax.bar(gun, deg, color=RENK6[1], edgecolor="#3A3A3A", linewidth=1.5, width=0.6)
    for i, v in enumerate(deg): ax.text(i, v + 0.4, str(v), ha="center", fontsize=28, fontweight="bold")
    ax.set_ylim(0, 27); ax.set_yticks(range(0, 27, 4)); ax.tick_params(labelsize=24)
    ax.set_ylabel("Öğrenci sayısı", fontsize=26)
    ax.set_title("4-B: Tekbiri ezberleyen öğrenci sayısı\n(Sınıfta 24 öğrenci var.)", fontsize=28, fontweight="bold", color=DIN["koyu"], pad=16)
    ax.grid(axis="y", color="#DDDDDD"); ax.set_axisbelow(True)
    for k in ("top", "right"): ax.spines[k].set_visible(False)
    fig.tight_layout(); yol = os.path.join(OUT, f"{KOD}_P40.png"); fig.savefig(yol, facecolor="white"); plt.close(fig); kucult(yol); print("ok P40")

def P41():  # Mevlid Kandili davetiyesi
    H = 880; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6E1F2", "#D6CFEA"))
    s.ekle(f'<rect x="88" y="38" width="1030" height="800" rx="16" fill="#000" opacity="0.13"/>', rect(80, 30, 1030, 800, "#FFFDF6", rx=16, sw=3), rect(100, 50, 990, 760, "none", rx=10, sw=5, extra='style="stroke:#8A6BB8"'))
    s.ekle(rect(100, 50, 990, 150, DIN["gece"], rx=10), yildizlar(990, 120, 18, 9, 3, y0=50).replace("", "") , cami_siluet(990, 198, 120, "#1E2A44", "#F7E27A"))
    s.ekle(T(470, 115, "DAVETİYE", 46, "#F7E27A", b=True), T(470, 170, "Mevlid Kandili Programı", 36, "#FFFFFF", b=True))
    s.ekle(TK(130, 220, 930, 100, "Mahalle Camii · Perşembe akşamı, yatsı namazından sonra", 34, DIN["koyu"], True))
    s.ekle(tablo(160, 330, [180, 690], 95, ["Sıra", "Program"], [["1.", "Kur'an-ı Kerim okunması"], ["2.", "Peygamberimizin hayatından kesitler"], ["3.", "Hep birlikte salavat ve dua"], ["4.", "İkram: Kandil simidi"]], fs=34, hiza=["middle", "start"], bas_renk="#8A6BB8", zebra="#F3EEFA"))
    kaydet_(s, "P41")


if __name__ == "__main__":
    sec = sys.argv[1:]
    g = dict(globals())
    for ad in sorted(k for k in g if k.startswith("P") and k[1:].isdigit()):
        if not sec or ad in sec:
            try: g[ad]()
            except Exception as e: import traceback; traceback.print_exc(); print("HATA", ad, e)
