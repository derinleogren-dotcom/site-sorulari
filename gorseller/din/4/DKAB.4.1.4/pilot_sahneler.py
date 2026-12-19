"""DKAB.4.1.4 Sübhaneke duasını okur, anlamını söyler · yaygınlaştırma görselleri (19.12.2026).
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

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "DKAB.4.1.4"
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
    """2400 px kaynağı 1600 px genişlikte normal PNG'ye çevirir (renk düşürme yok)."""
    from PIL import Image
    im = Image.open(png).convert("RGB")
    if im.width > 1600: im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    im.save(png, optimize=True)
    sv = png[:-4] + ".svg"
    if os.path.exists(sv): os.remove(sv)


# ================================================================== ek yardımcılar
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

# ================================================================== DKAB.4.1.4 verileri
BOL = ["Sübhânekellâhümme ve bi hamdik", "ve tebârekesmük", "ve teâlâ ceddük", "ve lâ ilâhe ğayruk"]
ANL = ["Allah'ım! Seni her türlü eksiklikten uzak tutar, Seni övgüyle anarım.", "Senin adın mübarektir.", "Senin şanın yücedir.", "Senden başka ilah yoktur."]
KISA = ["Seni eksikliklerden uzak tutar, övgüyle anarım.", "Senin adın mübarektir.", "Senin şanın yücedir.", "Senden başka ilah yoktur."]

def mpl():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"; return plt

def mpl_kaydet(fig, ad, **k):
    import matplotlib.pyplot as plt
    yol = os.path.join(OUT, f"{KOD}_{ad}.png"); fig.savefig(yol, **k); plt.close(fig); kucult(yol); print("ok", ad)

def yapboz_parca(x, y, w, h, renk, s, fs=34, bos=False):
    """Basit yapboz parçası: dikdörtgen + sağ/alt çıkıntı."""
    st = f'stroke="{KONTUR}" stroke-width="3"' + (' stroke-dasharray="16 10"' if bos else "")
    d = (f"M{f(x)},{f(y)} h{f(w)} v{f(h*0.35)} a{f(h*0.12)},{f(h*0.12)} 0 1 1 0,{f(h*0.3)} v{f(h*0.35)} "
         f"h{f(-w*0.38)} a{f(h*0.12)},{f(h*0.12)} 0 1 1 {f(-w*0.24)},0 h{f(-w*0.38)} Z")
    g = f'<path d="{d}" fill="{"#F4F7F9" if bos else renk}" {st}/>'
    g += (T(x + w / 2, y + h / 2 + 30, "?", 90, "#8B9199", b=True) if bos else TK(x + 24, y + 16, w - 60, h - 32, s, fs, YAZI, True))
    return g

# ================================================================== SAHNELER (test)
def P01():  # Ece'nin defteri: okunuş 4 satır
    H = 880; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(defter_sayfa(150, 30, 900, 820, cizgi=900, ilk=900))
    s.ekle(T(600, 115, "Sübhaneke Duası", 48, DIN["koyu"], b=True), T(1020, 170, "Ece · 4-A", 34, "#5E6670", "end"))
    for i, b in enumerate(BOL):
        y = 230 + i * 140
        s.ekle(numara_d(320, y + 45, i + 1, 34, RENK6[i]), rect(370, y, 640, 92, ACIK6[i], rx=12, sw=2.5),
               TK(386, y + 4, 610, 84, b, 38, YAZI, True, "start", min_fs=32))
    s.ekle(kalem_c(1050, 860, 1170, 540), p("silgi_kalem", 90, 870, h=120))
    kaydet_(s, "P01")

def P02():  # Namaza başlarken akış şeması (bir kutu ?)
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1E6", zemin_y=960, supurge=False)); s.ekle(mantar_pano(20, 20, 1160, 820))
    s.ekle(rect(330, 50, 540, 80, DIN["ana"], rx=10, sw=2.5), T(600, 105, "Namaza Başlarken", 42, "#FFFFFF", b=True))
    adim = ["Kıbleye dönülür.", "Niyet edilir.", "Başlama tekbiri alınır.", None, "Euzü besmele çekilir.", "Fatiha okunur."]
    poz = [(70, 190), (440, 190), (810, 190), (810, 510), (440, 510), (70, 510)]
    for i, ((x, y), t) in enumerate(zip(poz, adim)):
        if t: s.ekle(kart(x, y, 320, 220, t, "#FFFFFF", RENK6[i % 6], 38, True))
        else: s.ekle(soru_kutusu(x, y, 320, 220), T(x + 160, y + 145, "?", 100, DIN["koyu"], b=True))
        s.ekle(numara_d(x + 30, y + 10, i + 1, 30))
    s.ekle(ok(395, 300, 435, 300, 8), ok(765, 300, 805, 300, 8), ok(970, 415, 970, 500, 8), ok(805, 620, 765, 620, 8), ok(435, 620, 395, 620, 8))
    kaydet_(s, "P02")

def P03():  # ezberlenen bölüm sayısı grafiği
    plt = mpl()
    fig, ax = plt.subplots(figsize=(12, 7.6), dpi=200)
    ad = ["1 bölüm", "2 bölüm", "3 bölüm", "4 bölüm"]; deg = [2, 4, 7, 11]
    ax.bar(ad, deg, color=RENK6[:4], edgecolor="#3A3A3A", linewidth=1.5, width=0.6)
    for i, v in enumerate(deg): ax.text(i, v + 0.2, str(v), ha="center", fontsize=28, fontweight="bold")
    ax.set_ylim(0, 13); ax.set_yticks(range(0, 14)); ax.tick_params(labelsize=25)
    ax.set_ylabel("Öğrenci sayısı", fontsize=26); ax.set_xlabel("Ezberlenen bölüm sayısı", fontsize=26)
    ax.set_title("4-A: Sübhaneke'nin kaç bölümünü ezberledik?", fontsize=29, fontweight="bold", color=DIN["koyu"], pad=16)
    ax.grid(axis="y", color="#DDDDDD"); ax.set_axisbelow(True)
    for k in ("top", "right"): ax.spines[k].set_visible(False)
    fig.tight_layout(); mpl_kaydet(fig, "P03")

def P04():  # cami çocuk kursu programı
    H = 900; s = Sahne(W, H); s.ekle(gunduz_avlu(H, 780))
    s.ekle(p("cami_dis", 190, 790, h=330), p("sadirvan", 190, 880, h=140), yildizlar(360, 300, 6, 2, 3) if False else "")
    rows = [["Pazartesi", BOL[0]], ["Salı", BOL[1]], ["Çarşamba", BOL[2]], ["Perşembe", BOL[3]], ["Cuma", "Duanın tamamı"]]
    ic = TK(400, 125, 760, 50, "Her gün okunuş ve anlam birlikte çalışılır.", 32, DIN["koyu"], True)
    ic += tablo(400, 190, [220, 540], 104, ["Gün", "Çalışılacak bölüm"], rows, fs=34, hiza=["middle", "start"])
    s.ekle(rect(500, 750, 20, 120, "#7A5230"), rect(1040, 750, 20, 120, "#7A5230"))
    s.ekle(baslikli_kagit(380, 40, 800, 720, "Çocuk Kursu · Sübhaneke Haftası", fs=34, ic=ic, rapt=False))
    kaydet_(s, "P04")

def P05():  # ses kaydı uygulaması, öğretmen işaretleri
    H = 1080; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    x, y, w, h = 190, 20, 820, 1040
    s.ekle(telefon(x, y, w, h, "Ses Kayıtlarım"))
    s.ekle(rect(x + 50, y + 185, w - 100, 150, "#FFFFFF", rx=18, sw=2.5), circle(x + 120, y + 260, 40, DIN["ana"], sw=2),
           poly0([(x + 108, y + 238), (x + 108, y + 282), (x + 142, y + 260)], "#FFFFFF"),
           T(x + 185, y + 248, "Ayşe · Sübhaneke", 36, YAZI, "start", True), T(x + 185, y + 300, "Süre: 0:16", 32, "#5E6670", "start"))
    for i in range(20):
        hh = 18 + 30 * abs(math.sin(i * 1.7)); s.ekle(rect(x + 575 + i * 8, y + 290 - hh, 5, hh, DIN["ana"], sw=0))
    s.ekle(T(x + w / 2, y + 400, "Öğretmen notu", 36, "#B4442F", b=True))
    rows = [[BOL[0], "✓"], [BOL[1], "✗"], [BOL[2], "✓"], [BOL[3], "✓"]]
    s.ekle(tablo(x + 45, y + 430, [560, 170], 105, ["Bölüm", "Okudu mu?"], rows, fs=34, hiza=["start", "middle"], bas_h=80))
    s.ekle(T(x + w / 2, y + 965, "✓ okudu    ✗ okumadı", 32, "#5E6670"))
    kaydet_(s, "P05")

def P06():  # Kerem'in kavram haritası
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6F0E0", "#D2E3C8"))
    s.ekle(kagit(30, 20, 1140, 860, "#FFFFFF", rapt=False))
    s.ekle(T(600, 90, "Kerem'in Kavram Haritası", 40, DIN["koyu"], b=True))
    cx, cy = 600, 490
    kut = [(60, 150, "Namazın ilk rekâtında okunur."), (760, 150, "Allah'ı över ve yüceltir."),
           (60, 650, "Başlama tekbirinden sonra okunur."), (760, 650, "Namazın sonunda, selamdan sonra okunur.")]
    for i, (x, y, t) in enumerate(kut):
        s.ekle(line(cx, cy, x + 190, y + 95, sw=6, color="#8B9199"))
    for i, (x, y, t) in enumerate(kut):
        s.ekle(kart(x, y, 380, 200, t, ACIK6[i], RENK6[i], 34, False, pad=30), numara_d(x + 6, y + 6, i + 1, 28, RENK6[i]))
    s.ekle(circle(cx, cy, 150, DIN["ana"], sw=4), T(cx, cy + 16, "Sübhaneke", 46, "#FFFFFF", b=True))
    kaydet_(s, "P06")

def P07():  # yıldız tablosu
    H = 1000; s = Sahne(W, H); s.ekle(duvar(H, "#EFE6F3", zemin_y=1060, supurge=False)); s.ekle(mantar_pano(10, 10, 1180, 980))
    s.ekle(rect(35, 45, 1130, 920, "#FFFFFF", sw=2.5), T(600, 120, "Sübhaneke Ezber Yıldızlarım", 42, DIN["koyu"], b=True))
    ad = ["Ece", "Kerem", "Ayşe", "Yusuf"]
    var = [[1, 1, 1, 1], [1, 1, 0, 1], [1, 1, 1, 0], [1, 1, 1, 1]]
    gen = [150] + [240] * 4; x0, y0, bh, rh = 50, 160, 180, 150
    xx = x0
    for j, c in enumerate(gen):
        s.ekle(rect(xx, y0, c, bh, DIN["ana"], sw=2.5))
        if j: s.ekle(TK(xx + 6, y0 + 6, c - 12, bh - 12, BOL[j - 1].replace("Sübhânekellâhümme ", "Sübhânekel-\nlâhümme ").replace("ve tebârekesmük", "ve tebâre-\nkesmük"), 32, "#FFFFFF", True, min_fs=32))
        else: s.ekle(TK(xx + 8, y0 + 6, c - 16, bh - 12, "Öğrenci", 34, "#FFFFFF", True))
        xx += c
    for i, a in enumerate(ad):
        yy = y0 + bh + i * rh; xx = x0
        for j, c in enumerate(gen):
            s.ekle(rect(xx, yy, c, rh, "#F6F1FA" if i % 2 else "#FFFFFF", sw=2.5))
            if j == 0: s.ekle(T(xx + c / 2, yy + rh / 2 + 13, a, 36, YAZI, b=True))
            elif var[i][j - 1]: s.ekle(yildiz5(xx + c / 2, yy + rh / 2 + 4, 46))
            xx += c
    kaydet_(s, "P07")

def P08():  # Kerem'in küçük sözlüğü
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(rect(100, 30, 1000, 840, "#2B6CB0", rx=24), rect(130, 60, 940, 780, "#FFFDF4", rx=10, sw=2.5))
    s.ekle(T(600, 135, "Kerem'in Küçük Sözlüğü", 42, "#2B4C7E", b=True), T(600, 185, "Sübhaneke'de geçen kelimeler", 32, "#5E6670"))
    rows = [["sübhân", "eksiklikten uzak tutmak"], ["hamd", "övgü"], ["ism", "ad, isim"], ["cedd", "şan, yücelik"], ["ilâh", "ilah"], ["ğayr", "başka"]]
    s.ekle(tablo(170, 215, [300, 560], 88, ["Kelime", "Anlamı"], rows, fs=36, bas_renk="#2B6CB0", zebra="#EEF4FB", hiza=["start", "start"], bas_h=84))
    s.ekle(kalem_c(1080, 880, 1180, 600))
    kaydet_(s, "P08")

def P09():  # karışık bölüm kartları K L M N
    H = 820; s = Sahne(W, H); s.ekle(masa_zemin(H))
    kartlar = [("K", BOL[2], 70, 80, -4, RENK6[3]), ("L", BOL[3], 640, 60, 3, RENK6[1]), ("M", BOL[0], 70, 440, 2, RENK6[4]), ("N", BOL[1], 640, 430, -3, RENK6[2])]
    for hf, t, x, y, a, r in kartlar:
        g = kart(x, y, 490, 250, t, "#FFFFFF", r, 42, True, pad=40) + harf_d(x + 40, y + 40, hf, 32, r)
        s.ekle(f'<g transform="rotate({a} {x+245} {y+125})">{g}</g>')
    s.ekle(p("kalemlik", 1140, 810, h=150))
    kaydet_(s, "P09")

def P10():  # yapboz, kayıp parça
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    s.ekle(rect(60, 30, 1080, 110, DIN["koyu"], rx=14), T(600, 105, "Yusuf'un Yapbozu: Sübhaneke'nin Anlamı", 38, "#FFFFFF", b=True))
    pw, ph = 500, 300
    s.ekle(yapboz_parca(80, 180, pw, ph, ACIK6[0], "1. Allah'ım! Seni eksikliklerden uzak tutar, Seni överim.", 36))
    s.ekle(yapboz_parca(600, 180, pw, ph, ACIK6[1], "2. Senin adın mübarektir.", 38))
    s.ekle(yapboz_parca(80, 520, pw, ph, ACIK6[2], "", bos=True), T(130, 580, "3.", 38, YAZI, b=True))
    s.ekle(yapboz_parca(600, 520, pw, ph, ACIK6[3], "4. Senden başka ilah yoktur.", 38))
    kaydet_(s, "P10")

def P11():  # en çok zorlanılan bölüm grafiği (yatay)
    plt = mpl()
    fig, ax = plt.subplots(figsize=(12, 7.6), dpi=200)
    ad = [BOL[3], BOL[2], BOL[1], "Sübhânekellâhümme\nve bi hamdik"]; deg = [3, 6, 9, 4]
    ax.barh(ad, deg, color=[RENK6[3], RENK6[2], RENK6[1], RENK6[0]], edgecolor="#3A3A3A", linewidth=1.5, height=0.6)
    for i, v in enumerate(deg): ax.text(v + 0.15, i, str(v), va="center", fontsize=28, fontweight="bold")
    ax.set_xlim(0, 10.5); ax.set_xticks(range(0, 11)); ax.tick_params(labelsize=24)
    ax.set_xlabel("Öğrenci sayısı", fontsize=26)
    fig.suptitle("4-B: Okurken en çok zorlandığım bölüm", fontsize=29, fontweight="bold", color=DIN["koyu"])
    ax.grid(axis="x", color="#DDDDDD"); ax.set_axisbelow(True)
    for k in ("top", "right"): ax.spines[k].set_visible(False)
    fig.tight_layout(); mpl_kaydet(fig, "P11")

def P12():  # kitap ayracı, daire içine alınmış kelime
    H = 820; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6F0E0", "#D2E3C8"))
    s.ekle(rect(60, 70, 1080, 680, "#FFF8E6", rx=12, sw=3), line(600, 70, 600, 750, sw=3, color="#C9B48A"))
    for yy in range(140, 720, 50):
        s.ekle(line(100, yy, 560, yy, sw=3, color="#E3D7BD"), line(640, yy, 1100, yy, sw=3, color="#E3D7BD"))
    x, y, w, h = 130, 150, 900, 520
    s.ekle(f'<rect x="{x+8}" y="{y+10}" width="{w}" height="{h}" rx="20" fill="#000" opacity="0.15"/>', rect(x, y, w, h, "#FDF0D5", rx=20, sw=3),
           rect(x + 16, y + 16, w - 32, h - 32, "none", rx=14, sw=3, extra='style="stroke:#C9A13B" stroke-dasharray="10 8"'))
    s.ekle(circle(x + w - 60, y + h / 2, 22, "#FFFFFF", sw=3), path(f"M{x+w-40},{y+h/2} C{x+w+60},{y+h/2-30} {x+w+40},{y+h/2+90} {x+w+110},{y+h/2+160}", "none", sw=6, extra='style="stroke:#B4442F"'),
           rect(x + w + 80, y + h / 2 + 150, 50, 90, "#B4442F", rx=8))
    s.ekle(T(x + 60, y + 100, "Sübhaneke", 46, DIN["koyu"], "start", True))
    sat = ["Sübhânekellâhümme ve bi hamdik,", "ve tebârekesmük,", "ve teâlâ ceddük,", "ve lâ ilâhe ğayruk."]
    for i, l in enumerate(sat): s.ekle(T(x + 60, y + 190 + i * 82, l, 42, YAZI, "start"))
    x0 = x + 60 + olc("ve teâlâ ", 42); wk = olc("ceddük", 42)
    s.ekle(ellipse(x0 + wk / 2 + 4, y + 190 + 2 * 82 - 15, wk / 2 + 16, 42, "none", sw=6, extra='style="stroke:#D9574F"'))
    s.ekle(T(x + w - 60, y + 70, "Ayşe", 36, "#8A6BB8", "end", True))
    kaydet_(s, "P12")

def P13():  # aile mesaj grubu
    H = 1080; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    x, y, w, h = 200, 20, 800, 1040
    s.ekle(telefon(x, y, w, h, "Ailemiz"))
    yy = y + 182
    msj = [("Kerem", "Sübhaneke'yi namazda ne zaman okuyoruz?", "#FFF4C2"), ("Dede", "İlk rekâtta, başlama tekbirinden sonra.", None),
           ("Anne", "Fatiha'dan önce okunur.", None), ("Zehra abla", "Her rekâtta, rükûdan sonra okunur.", None), ("Baba", "İçinden, sessizce okunur.", None)]
    renk = {"Kerem": "#E07A3F", "Dede": "#4A7FC1", "Anne": "#8A6BB8", "Zehra abla": "#B4442F", "Baba": "#3E8E41"}
    for ad, t, d in msj:
        bw = 680; bx = x + 50
        sat = sar(t, 36, bw - 40); bh = 50 + len(sat) * 44 + 22
        s.ekle(rect(bx, yy, bw, bh, d or "#FFFFFF", rx=22, sw=2.5), T(bx + 20, yy + 42, ad, 32, renk[ad], "start", True))
        for i, l in enumerate(sat): s.ekle(T(bx + 20, yy + 90 + i * 44, l, 36, YAZI, "start"))
        yy += bh + 16
    s.ekle(p("saksi_bitki", 100, 1060, h=200), p("kitap_yigini", 1110, 1060, h=140))
    kaydet_(s, "P13")

def P14():  # seccade + yapışkan notlar (sıra)
    H = 900; s = Sahne(W, H); s.ekle(oda_zemin(H, 720, "#EAF1F6"))
    s.ekle(T(600, 70, "Ece'nin notları: Namaza başlarken", 40, DIN["koyu"], b=True))
    notlar = ["Kıbleye dönülür.", "Başlama tekbiri alınır.", "Euzü besmele çekilir.", "Sübhaneke okunur.", "Fatiha okunur."]
    renk = ["#FBE38E", "#CDEFD3", "#F9D3C2", "#D6E4F7", "#EBD9F5"]
    poz = [(25, 110), (260, 130), (495, 110), (730, 130), (965, 110)]
    for i, ((x, y), t) in enumerate(zip(poz, notlar)):
        s.ekle(yapiskan(x, y, 215, 270, t, renk[i], 33, aci=(-3 if i % 2 else 3)), numara_d(x + 107, y + 320, i + 1, 32))
    s.ekle(p("seccade", 600, 900, h=400), p("tesbih", 900, 880, h=130), p("saat_duvar", 200, 640, h=150))
    kaydet_(s, "P14")

def P15():  # ipli eşleştirme panosu
    H = 940; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1E6", zemin_y=1000, supurge=False)); s.ekle(mantar_pano(10, 10, 1180, 920))
    s.ekle(rect(280, 35, 640, 75, DIN["ana"], rx=10, sw=2.5), T(600, 88, "Kerem'in Eşleştirme Panosu", 36, "#FFFFFF", b=True))
    sol = [(60, 150 + i * 190) for i in range(4)]
    sag_t = ["Senden başka ilah yoktur.", "Allah en büyüktür.", "Seni eksikliklerden uzak tutar, överim.", "Senin şanın yücedir.", "Senin adın mübarektir."]
    sag = [(730, 135 + i * 155) for i in range(5)]
    bag = {0: 2, 1: 1, 2: 3, 3: 0}
    for i, j in bag.items():
        x1, y1 = sol[i][0] + 400, sol[i][1] + 75; x2, y2 = sag[j][0], sag[j][1] + 62
        s.ekle(path(f"M{x1},{y1} C{x1+120},{y1} {x2-120},{y2} {x2},{y2}", "none", sw=7, extra='style="stroke:#C0392B"'))
    for i, (x, y) in enumerate(sol):
        s.ekle(kart(x - 20, y, 420, 150, BOL[i], "#FFFFFF", RENK6[i], 34, True, pad=24), numara_d(x - 8, y + 12, i + 1, 28, RENK6[i]), raptiye(x + 400, y + 75, "#C0392B"))
    for j, (x, y) in enumerate(sag):
        s.ekle(kart(x, y, 420, 124, sag_t[j], "#FFFDF4", "#8B9199", 33, False, pad=30), harf_d(x + 10, y + 10, "ABCDE"[j], 28), raptiye(x, y + 62, "#C0392B"))
    kaydet_(s, "P15")

def P16():  # Ece'nin farz namaz çizelgesi
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(rect(110, 20, 800, 860, "#8A5A35", rx=24), rect(135, 70, 750, 790, "#FFFFFF", sw=2.5), rect(400, 10, 220, 70, "#B7BCC4", rx=12))
    s.ekle(T(510, 145, "Ece'nin Cumartesi Çizelgesi", 38, DIN["koyu"], b=True), T(510, 195, "(Yalnız farz namazlar)", 32, "#5E6670"))
    rows = [["Sabah", "2", "✗"], ["Öğle", "4", "✓"], ["İkindi", "4", "✓"], ["Akşam", "3", "✓"], ["Yatsı", "4", "✓"]]
    s.ekle(tablo(160, 230, [220, 250, 230], 100, ["Vakit", "Rekât sayısı", "Kıldım"], rows, fs=36, hiza=["start", "middle", "middle"], bas_h=90))
    s.ekle(p("seccade", 1060, 880, h=260), tesbih_c(1060, 470, 70))
    kaydet_(s, "P16")

def P17():  # tahta: Kerem'in D/Y işaretleri
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#F3EBDD", zemin_y=800))
    s.ekle(tahta(50, 40, 1100, 690))
    s.ekle(T(600, 105, "Doğru mu, yanlış mı?", 42, "#F7E27A", b=True), T(960, 165, "D", 40, "#FFFFFF", "middle", True), T(1040, 165, "Y", 40, "#FFFFFF", "middle", True))
    cum = ["Sübhaneke bir suredir.", "Sübhaneke dört bölümdür.", "Sübhaneke secdede okunur.", "\"ve lâ ilâhe ğayruk\" Allah'ın birliğini anlatır."]
    isa = ["Y", "D", "D", "D"]
    for i, c in enumerate(cum):
        y = 200 + i * 128
        s.ekle(T(100, y + 62, f"{i+1}.", 38, "#FFFFFF", "start", True), TK(150, y + 4, 760, 110, c, 36, "#FFFFFF", hiza="start"))
        cx = 960 if isa[i] == "D" else 1040
        s.ekle(T(960, y + 66, "D", 38, "#CFE3D8", b=True), T(1040, y + 66, "Y", 38, "#CFE3D8", b=True),
               ellipse(cx, y + 52, 36, 36, "none", sw=5, extra='style="stroke:#F7C948"'))
    s.ekle(T(1120, 720, "Kerem", 32, "#FFFFFF", "end", True))
    kaydet_(s, "P17")

def P18():  # bilgi yarışması uygulaması
    H = 1080; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6F0E0", "#D2E3C8"))
    x, y, w, h = 170, 20, 860, 1040
    s.ekle(telefon(x, y, w, h, "Bilgi Yarışması"))
    s.ekle(T(x + w / 2, y + 225, "Oyuncu: Yusuf · Konu: Sübhaneke", 33, DIN["koyu"], b=True))
    qa = [("Sübhaneke ne zaman okunur?", "Başlama tekbirinden sonra."), ("Sübhaneke kaç bölümdür?", "Dört bölüm."),
          ("\"ve tebârekesmük\" ne demektir?", "Senin şanın yücedir."), ("Duanın konusu nedir?", "Allah'ı övmek, yüceltmek.")]
    yy = y + 260
    for i, (q, a) in enumerate(qa):
        s.ekle(rect(x + 45, yy, w - 90, 175, "#FFFFFF", rx=18, sw=2.5), numara_d(x + 90, yy + 45, i + 1, 28),
               TK(x + 135, yy + 10, w - 200, 70, q, 34, YAZI, True, "start"), rect(x + 135, yy + 90, w - 210, 66, "#E4F4F4", rx=12, sw=2),
               TK(x + 150, yy + 92, w - 240, 62, "Yusuf: " + a, 34, "#0a5557", False, "start"))
        yy += 190
    kaydet_(s, "P18")

def P19():  # sınıf panosu: düşünce kartları
    H = 900; s = Sahne(W, H); s.ekle(duvar(H, "#FFF6E5", zemin_y=960, supurge=False)); s.ekle(mantar_pano(15, 15, 1170, 870))
    s.ekle(rect(180, 40, 840, 85, "#E07A3F", rx=10, sw=2.5), T(600, 100, "Sübhaneke'yi okurken düşündüklerim", 34, "#FFFFFF", b=True))
    kart_ = [("Ece", "Allah'ın hiçbir eksiği yoktur."), ("Kerem", "Allah'ın adını saygıyla anarım."),
             ("Ayşe", "Allah'ın şanı her şeyden yücedir."), ("Yusuf", "Allah birdir, O'ndan başka ilah yoktur.")]
    poz = [(60, 170), (620, 170), (60, 520), (620, 520)]
    for i, ((x, y), (ad, t)) in enumerate(zip(poz, kart_)):
        g = (f'<rect x="{x+7}" y="{y+9}" width="520" height="300" rx="16" fill="#000" opacity="0.13"/>' + rect(x, y, 520, 300, ACIK6[i], rx=16, sw=2.5) +
             rect(x, y, 520, 70, RENK6[i], rx=16, sw=2.5) + T(x + 260, y + 50, ad, 38, "#FFFFFF", b=True) + TK(x + 30, y + 90, 460, 190, t, 38, YAZI, True) + raptiye(x + 260, y + 14))
        s.ekle(f'<g transform="rotate({(-2, 2, 1.5, -1.5)[i]} {x+260} {y+150})">{g}</g>')
    kaydet_(s, "P19")

def P20():  # Fatiha - Sübhaneke karşılaştırma tablosu
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(kagit(40, 30, 1120, 800, "#FFFFFF", rapt=False))
    s.ekle(T(600, 110, "Ayşe'nin Karşılaştırma Tablosu", 40, DIN["koyu"], b=True))
    rows = [["Kur'an-ı Kerim'de bir suredir.", "✓", "✗"], ["Her rekâtta ayakta okunur.", "✓", "✗"],
            ["Başlama tekbirinden hemen sonra okunur.", "✗", "✓"], ["Allah'ı över ve yüceltir.", "✓", "✓"]]
    s.ekle(tablo(75, 160, [600, 210, 240], 120, ["Özellik", "Fatiha", "Sübhaneke"], rows, fs=36, hiza=["start", "middle", "middle"], bas_h=90))
    s.ekle(tik(330, 790, 0.6) + T(360, 802, "var", 34, YAZI, "start") + carpi(560, 790, 0.6) + T(590, 802, "yok", 34, YAZI, "start"))
    kaydet_(s, "P20")

def P21():  # gece manzarası + Kerem'in notu
    H = 860; s = Sahne(W, H)
    s.ekle(rect0(-5, -5, W + 10, 560, DIN["gece"]), yildizlar(1200, 420, 40, 7, 4))
    s.ekle(hilal(1040, 120, 60, gok_renk=DIN["gece"]))
    s.ekle(poly0([(-5, 560), (220, 260), (420, 560)], "#56657F"), poly0([(250, 560), (520, 200), (800, 560)], "#6B7A96"), poly0([(180, 330), (220, 260), (260, 330)], "#F2F4F8"),
           poly0([(470, 270), (520, 200), (570, 270)], "#F2F4F8"))
    s.ekle(rect0(-5, 540, W + 10, 330, "#2F5D8A"))
    for yy in range(580, 860, 50): s.ekle(path(f"M-5,{yy} q50,-14 100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0", "none", sw=3, extra='style="stroke:#5C8AB8"'))
    s.ekle(f'<g transform="rotate(3 920 560)">' + rect(700, 330, 440, 470, "#FFFFFF", rx=12, sw=3) +
           T(920, 400, "Kerem'in notu", 36, DIN["koyu"], b=True) +
           TK(725, 420, 390, 360, "Uçsuz bucaksız gökyüzü, dağlar, denizler... Bunları yaratan her şeyden üstündür.", 36, "#2B4C7E", hiza="start") + "</g>")
    kaydet_(s, "P21")

def P22():  # petek, arı ve büyüteç + Ayşe'nin notu
    H = 860; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#EAF5E1"), rect0(-5, 680, W + 10, 200, "#A9CF84"))
    s.ekle(p("ari_petek", 300, 700, h=460), p("ari_cicek", 120, 820, h=200), p("buyutec", 560, 640, h=200))
    s.ekle(p("kar_kristal", 640, 260, h=170))
    g = (rect(730, 160, 420, 520, "#FFF7D6", rx=12, sw=3) + rect(830, 140, 220, 40, "#FFFFFF", sw=0, extra='opacity="0.7"') +
         T(940, 230, "Ayşe'nin notu", 36, DIN["koyu"], b=True) +
         TK(760, 260, 360, 390, "Peteğin gözleri, kar kristalinin kolları... Hepsi kusursuz. Yaratanın hiçbir eksiği yok!", 36, "#5A3E10", hiza="start", dikey="ust"))
    s.ekle(f'<g transform="rotate(-2 940 420)">{g}</g>')
    kaydet_(s, "P22")

def P23():  # cami panosu: yarışma sonuçları
    H = 900; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#F4EBDA"), rect0(-5, 760, W + 10, 150, "#B4442F"))
    for i in range(0, W, 100): s.ekle(line(i, 760, i, H, sw=2, color="#8E3324"))
    s.ekle(p("kandil_nis", 1110, 300, h=200), p("rahle_kitap", 1100, 860, h=170))
    rows = [["Ece", "4", "3"], ["Kerem", "3", "3"], ["Ayşe", "4", "4"], ["Yusuf", "4", "2"]]
    ic = TK(70, 135, 860, 60, "Her öğrenci duayı okudu, sonra anlamını söyledi.", 32, DIN["koyu"], True)
    ic += tablo(70, 205, [220, 320, 320], 110, ["Öğrenci", "Doğru okuduğu bölüm sayısı", "Anlamını söylediği bölüm sayısı"], rows, fs=35, hiza=["start", "middle", "middle"], bas_h=130)
    s.ekle(baslikli_kagit(50, 40, 900, 820, "Mahalle Camii · Sübhaneke Yarışması", fs=36, ic=ic))
    kaydet_(s, "P23")

def P24():  # ders kitabı sayfası: Biliyor musunuz?
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    s.ekle(f'<rect x="98" y="38" width="1010" height="840" fill="#000" opacity="0.13"/>', rect(90, 30, 1010, 840, "#FFFFFF", sw=3))
    s.ekle(rect(90, 30, 1010, 80, DIN["ana"], sw=3), T(130, 85, "Ünite 1 · Allah İnancı", 36, "#FFFFFF", "start", True), T(1060, 85, "24", 36, "#FFFFFF", "end", True))
    s.ekle(rect(130, 150, 380, 380, "#FFF6E5", rx=12, sw=2.5), p("rahle_kitap", 330, 515, h=300), p("tesbih", 190, 515, h=110))
    s.ekle(TK(540, 150, 520, 380, "Sübhaneke, namaza başlarken okunan bir duadır. Bu duada Allah'ı her türlü eksiklikten uzak tutar ve O'nu yüceltiriz.", 34, YAZI, hiza="start", dikey="ust"))
    s.ekle(rect(130, 570, 930, 260, "#FFF4C2", rx=20, sw=3, extra='style="stroke:#E3B23C"'), circle(190, 630, 38, "#E3B23C", sw=2.5), T(190, 646, "?", 46, "#FFFFFF", b=True))
    s.ekle(T(250, 645, "Biliyor musunuz?", 40, "#8A6100", "start", True))
    s.ekle(TK(160, 680, 870, 140, "Sübhaneke duasına \"sena duası\" da denir. Sena; övmek, övgü demektir.", 36, YAZI, hiza="start"))
    kaydet_(s, "P24")

def P25():  # Ece'nin ezber yolu posteri
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1F6", zemin_y=960, supurge=False))
    s.ekle(kagit(40, 30, 1120, 800, "#FFFFFF", rapt=True))
    s.ekle(T(600, 120, "Ece'nin Ezber Yolu: Sübhaneke", 42, DIN["koyu"], b=True))
    adim = ["Duayı dikkatle dinle.", "Dört bölüme ayır.", "Her bölümün anlamını öğren.", "Her gün tekrar et."]
    for i, t in enumerate(adim):
        x = 70 + i * 270; y = 200
        s.ekle(rect(x, y, 240, 560, ACIK6[i], rx=20, sw=3), circle(x + 120, y + 90, 60, RENK6[i], sw=3), T(x + 120, y + 112, str(i + 1), 64, "#FFFFFF", b=True))
        s.ekle(TK(x + 15, y + 330, 210, 220, t, 36, YAZI, True))
        if i < 3: s.ekle(ok(x + 245, y + 90, x + 265, y + 90, 6, renk="#5E6670", uc=18))
    s.ekle(ses_dalgasi(150, 430, 30, 3, 0), rect(370, 395, 140, 20, RENK6[1], rx=6, sw=2), rect(370, 425, 110, 20, RENK6[1], rx=6, sw=2),
           rect(370, 455, 130, 20, RENK6[1], rx=6, sw=2), rect(370, 485, 90, 20, RENK6[1], rx=6, sw=2))
    s.ekle(p("kitap_acik", 725, 500, h=120), takvim(940, 390, 150))
    kaydet_(s, "P25")

def P26():  # Kerem'in hatasız okuma grafiği (çizgi)
    plt = mpl()
    fig, ax = plt.subplots(figsize=(12, 7.6), dpi=200)
    gun = ["Pzt", "Salı", "Çarş", "Perş", "Cuma", "Cmt"]; deg = [1, 2, 2, 3, 4, 4]
    ax.plot(gun, deg, color=DIN["ana"], linewidth=5, marker="o", markersize=18, markerfacecolor="#F7C948", markeredgecolor="#3A3A3A")
    for i, v in enumerate(deg): ax.text(i, v + 0.22, str(v), ha="center", fontsize=28, fontweight="bold")
    ax.set_ylim(0, 5); ax.set_yticks(range(0, 6)); ax.tick_params(labelsize=26)
    ax.set_ylabel("Hatasız okunan bölüm", fontsize=26); ax.set_xlabel("Günler", fontsize=26)
    fig.suptitle("Kerem'in Sübhaneke çalışması", fontsize=30, fontweight="bold", color=DIN["koyu"])
    ax.grid(color="#DDDDDD"); ax.set_axisbelow(True)
    for k in ("top", "right"): ax.spines[k].set_visible(False)
    fig.tight_layout(); mpl_kaydet(fig, "P26")

def P27():  # okuma kuralları posteri
    H = 880; s = Sahne(W, H); s.ekle(duvar(H, "#F3EBDD", zemin_y=800))
    s.ekle(baslikli_kagit(180, 30, 840, 720, "Sübhaneke'yi Okurken", fs=40, renk="#3E8E41", dolgu="#FBFFF7"))
    kur = ["Acele etmeden oku.", "Harfleri doğru söyle.", "Anlamını düşün.", "Cemaatle namazda içinden, sessizce oku."]
    for i, t in enumerate(kur):
        y = 150 + i * 145
        s.ekle(rect(220, y, 760, 125, "#FFFFFF", rx=14, sw=2.5), circle(285, y + 62, 40, "#E1F0DA", sw=2.5), tik(285, y + 64, 0.9),
               TK(345, y + 6, 610, 113, t, 38, YAZI, True, "start"))
    s.ekle(p("saksi_bitki", 90, 810, h=230), p("seccade", 1100, 880, h=200))
    kaydet_(s, "P27")

def P28():  # Yusuf'un çalışma kâğıdı
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(kagit(40, 30, 1120, 840, "#FFFFFF", rapt=False))
    s.ekle(T(600, 105, "Bölümlerin anlamlarını yazınız.", 40, DIN["koyu"], b=True), T(1120, 160, "Ad: Yusuf", 34, "#5E6670", "end"))
    yaz = ["Seni eksikliklerden uzak tutar, överim.", "Senin adın mübarektir.", "Senin adın kutludur.", "Senden başka ilah yoktur."]
    for i in range(4):
        y = 195 + i * 160
        s.ekle(rect(70, y, 1060, 140, "#F7FAFC" if i % 2 else "#FFFFFF", rx=10, sw=2), numara_d(115, y + 70, i + 1, 30),
               TK(160, y + 8, 340, 124, BOL[i], 34, YAZI, True, "start"), ok(505, y + 70, 560, y + 70, 6, renk="#8B9199", uc=18),
               TK(575, y + 8, 540, 124, yaz[i], 36, "#2B4C7E", False, "start"))
    s.ekle(kalem_c(900, 890, 1180, 850))
    kaydet_(s, "P28")

def P29():  # namazda "Sübhâne" ile başlayan sözler panosu
    H = 880; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1E6", zemin_y=960, supurge=False)); s.ekle(mantar_pano(15, 15, 1170, 850))
    s.ekle(rect(200, 45, 800, 80, "#8A6BB8", rx=10, sw=2.5), T(600, 100, "Namazda \"Sübhâne\" ile başlayan sözler", 34, "#FFFFFF", b=True))
    sut = [("Ayakta, başlama tekbirinden sonra", "Sübhânekel-\nlâhümme ve bi hamdik..."), ("Rükûda", "Sübhâne rabbiye'l-azîm"), ("Secdede", "Sübhâne rabbiye'l-a'lâ")]
    for i, (b, t) in enumerate(sut):
        x = 60 + i * 365
        s.ekle(rect(x, 160, 345, 150, RENK6[i], rx=14, sw=2.5), TK(x + 15, 165, 315, 140, b, 34, "#FFFFFF", True))
        s.ekle(kart(x, 360, 345, 400, t, "#FFFFFF", RENK6[i], 38, True, pad=26), raptiye(x + 172, 378))
    kaydet_(s, "P29")

def P30():  # Ayşe'nin sınıflandırma kutuları
    H = 880; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6F0E0", "#D2E3C8"))
    s.ekle(T(600, 70, "Ayşe'nin kelime kutuları", 40, DIN["koyu"], b=True))
    for k, (x, bas, renk) in enumerate([(40, "Sübhaneke'de geçer", "#3E8E41"), (620, "Sübhaneke'de geçmez", "#B4442F")]):
        s.ekle(rect(x + 8, 118, 540, 730, "#000", rx=20, extra='opacity="0.12"'), rect(x, 110, 540, 730, "#F6EAD2", rx=20, sw=3),
               rect(x, 110, 540, 90, renk, rx=20, sw=3), T(x + 270, 170, bas, 36, "#FFFFFF", b=True))
    gec = ["Allahümme", "hamdik", "Âmin", "ceddük"]; gecmez = ["Bismillah", "Allahu ekber", "rabbiye'l-azîm"]
    for i, t in enumerate(gec): s.ekle(kart(90, 240 + i * 145, 440, 115, t, "#FFFFFF", "#3E8E41", 40, True, aci=(-2, 2, -1, 1)[i]))
    for i, t in enumerate(gecmez): s.ekle(kart(670, 240 + i * 145, 440, 115, t, "#FFFFFF", "#B4442F", 40, True, aci=(2, -2, 1)[i]))
    kaydet_(s, "P30")

def P31():  # dua okuma uygulaması (tablet)
    H = 820; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    s.ekle(f'<rect x="88" y="48" width="1030" height="730" rx="50" fill="#000" opacity="0.15"/>', rect(80, 40, 1030, 730, "#2E3440", rx=50),
           rect(120, 80, 950, 650, "#F4FAF8", rx=12), rect(120, 80, 950, 100, DIN["koyu"], rx=12))
    s.ekle(T(595, 147, "Dua Öğreniyorum · Sübhaneke", 40, "#FFFFFF", b=True))
    s.ekle(T(595, 250, "Şu an okunan bölüm", 34, "#5E6670"), rect(200, 280, 790, 170, "#FFF4C2", rx=24, sw=3, extra='style="stroke:#E3B23C"'),
           T(595, 385, BOL[2], 56, "#1F4E79", b=True))
    for i in range(4):
        cx = 470 + i * 85
        s.ekle(circle(cx, 520, 26, DIN["ana"] if i < 3 else "#FFFFFF", sw=3))
    s.ekle(T(595, 600, "Bölüm 3 / 4", 38, DIN["koyu"], b=True))
    s.ekle(circle(595, 680, 36, DIN["ana"], sw=2), rect(580, 662, 10, 36, "#FFFFFF", sw=0), rect(600, 662, 10, 36, "#FFFFFF", sw=0),
           poly0([(470, 680), (500, 660), (500, 700)], "#5E6670"), poly0([(720, 680), (690, 660), (690, 700)], "#5E6670"))
    kaydet_(s, "P31")

def P32():  # buzdolabı mıknatıs kartları (anlamlar karışık)
    H = 900; s = Sahne(W, H); s.ekle(oda_zemin(H, 820, "#E8F0F3"))
    s.ekle(rect(150, 10, 900, 880, "#F4F7FA", rx=30), line(150, 250, 1050, 250, sw=3), rect(190, 80, 26, 130, "#A7AFB8", rx=8), rect(190, 300, 26, 200, "#A7AFB8", rx=8))
    s.ekle(T(630, 190, "Sübhaneke'nin anlamı", 40, DIN["koyu"], b=True))
    kart_ = ["Senin şanın yücedir.", "Senden başka ilah yoktur.", "Allah'ım! Seni eksikliklerden uzak tutar, Seni överim.", "Senin adın mübarektir."]
    poz = [(260, 290, -2), (660, 290, 2), (260, 580, 1.5), (660, 580, -1.5)]
    for i, (t, (x, y, a)) in enumerate(zip(kart_, poz)):
        g = kart(x, y, 360, 250, t, ACIK6[i], RENK6[i], 36, True, pad=30) + circle(x + 180, y + 4, 18, "#D9574F", sw=2) + numara_d(x + 30, y + 30, i + 1, 28, RENK6[i])
        s.ekle(f'<g transform="rotate({a} {x+180} {y+125})">{g}</g>')
    kaydet_(s, "P32")

def P33():  # "sübhân" kelime ağacı
    H = 900; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#EEF6EA"), rect0(-5, 800, W + 10, 110, "#A9CF84"))
    s.ekle(rect(560, 430, 80, 380, "#8A5A35", sw=3))
    for x2, y2 in [(230, 300), (970, 300), (300, 560), (900, 560)]: s.ekle(line(600, 520, x2, y2, sw=26, color="#8A5A35"))
    s.ekle(circle(600, 330, 230, "#7BB662", sw=3), circle(420, 380, 150, "#8BC470", sw=3), circle(780, 380, 150, "#8BC470", sw=3))
    s.ekle(rect(440, 700, 320, 90, "#FFF4C2", rx=16, sw=3), T(600, 762, "sübhân", 46, "#5A3E10", b=True))
    yap = [(30, 210, "Sübhanallah", "Tesbihatta"), (790, 210, "Sübhaneke", "Namazın başında"),
           (60, 470, "Sübhâne rabbiye'l-azîm", "Rükûda"), (780, 470, "Sübhâne rabbiye'l-a'lâ", "Secdede")]
    for x, y, t, alt in yap:
        s.ekle(rect(x + 6, y + 8, 380, 170, "#000", rx=18, extra='opacity="0.12"'), rect(x, y, 380, 170, "#FFFFFF", rx=18, sw=3),
               TK(x + 15, y + 8, 350, 95, t, 36, DIN["koyu"], True), T(x + 190, y + 145, alt, 32, "#5E6670"))
    s.ekle(T(600, 70, "Kökü \"sübhân\" olan sözler", 40, DIN["koyu"], b=True))
    kaydet_(s, "P33")

# ================================================================== SAHNELER (OYSS)
def P34():  # mürekkep lekeli kart
    H = 820; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6F0E0", "#D2E3C8"))
    s.ekle(kagit(90, 40, 1020, 700, "#FFFDF4", rapt=False))
    s.ekle(rect(90, 40, 1020, 90, DIN["ana"], sw=2.5), T(600, 100, "Kerem'in Dua Kartı: Sübhaneke", 40, "#FFFFFF", b=True))
    for i, b in enumerate(BOL):
        if i != 2: s.ekle(T(600, 230 + i * 130, b + ("," if i < 3 else "."), 46, "#1F6B4F", b=True))
    s.ekle(f'<path d="M330,440 C380,400 520,410 600,420 C700,395 840,410 880,440 C930,470 900,520 840,530 C720,550 600,540 500,545 C400,560 300,540 280,500 C260,470 290,450 330,440 Z" fill="#1E2A44"/>')
    for cx_, cy_, r_ in [(260, 540, 16), (920, 420, 12), (900, 560, 20), (350, 410, 10)]: s.ekle(circle0(cx_, cy_, r_, "#1E2A44"))
    s.ekle(p("hat_kalem", 1080, 800, h=200) if "hat_kalem" in dizin() else "")
    kaydet_(s, "P34")

def P35():  # uçurtmalar ve kuyruk kartları
    H = 1000; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#D6ECF8"), rect0(-5, 900, W + 10, 110, "#A9CF84"))
    s.ekle(ellipse(600, 960, 0.1, 0.1, "#A9CF84"))
    s.ekle(T(600, 60, "Uçurtma şenliği", 40, DIN["koyu"], b=True))
    for i in range(4):
        cx = 150 + i * 300; cy = 210
        s.ekle(poly([(cx, cy - 110), (cx + 95, cy), (cx, cy + 120), (cx - 95, cy)], ACIK6[i], sw=3), line(cx, cy - 110, cx, cy + 120, sw=2, color=RENK6[i]),
               line(cx - 95, cy, cx + 95, cy, sw=2, color=RENK6[i]), numara_d(cx, cy, i + 1, 36, RENK6[i]),
               path(f"M{cx},{cy+120} q25,25 0,50", "none", sw=3, extra=f'style="stroke:{RENK6[i]}"'))
        s.ekle(kart(cx - 140, 380, 280, 150, BOL[i].replace("Sübhânekellâhümme ", "Sübhânekel-\nlâhümme "), "#FFFFFF", RENK6[i], 34, True, pad=14))
    kuy = [("A", "Senin şanın yücedir."), ("B", "Seni eksikliklerden uzak tutar, övgüyle anarım."), ("C", "Senden başka ilah yoktur."), ("D", "Senin adın mübarektir.")]
    for j, (hf, t) in enumerate(kuy):
        x = 25 + j * 293
        s.ekle(kart(x, 620, 270, 240, t, "#FFFDF4", "#8B9199", 34, True, pad=24, aci=(-3, 2, -2, 3)[j]), harf_d(x + 22, 636, hf, 28))
    kaydet_(s, "P35")

def P36():  # karışık namaz başlangıç kartları
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H))
    kartlar = [("K", "Fatiha okunur.", 50, 60, -3), ("L", "Başlama tekbiri alınır.", 430, 40, 2), ("M", "Kıbleye dönülür.", 810, 70, -2),
               ("N", "Sübhaneke okunur.", 220, 430, 3), ("R", "Euzü besmele çekilir.", 620, 440, -3)]
    for i, (hf, t, x, y, a) in enumerate(kartlar):
        g = kart(x, y, 340, 260, t, "#FFFFFF", RENK6[i], 40, True, pad=34) + harf_d(x + 36, y + 36, hf, 30, RENK6[i])
        s.ekle(f'<g transform="rotate({a} {x+170} {y+130})">{g}</g>')
    s.ekle(p("tesbih", 1080, 840, h=150))
    kaydet_(s, "P36")

def P37():  # fotoğraf albümü (3 kare)
    H = 820; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    s.ekle(rect(30, 30, 1140, 760, "#5B3A29", rx=20), rect(55, 55, 1090, 710, "#F6EEDC", rx=10))
    s.ekle(T(600, 120, "Ece'nin doğa albümü", 40, "#5B3A29", b=True))
    alt = ["1. Kusursuz altıgenler", "2. Simetrik kar kristali", "3. Uçsuz bucaksız gökyüzü"]
    for i in range(3):
        x = 80 + i * 355; y = 170
        s.ekle(rect(x + 6, y + 8, 330, 540, "#000", extra='opacity="0.15"'), rect(x, y, 330, 540, "#FFFFFF", sw=2.5))
        if i == 0: s.ekle(rect(x + 20, y + 20, 290, 330, "#EAF5E1", sw=0), p("ari_petek", x + 165, y + 340, h=290))
        if i == 1: s.ekle(rect(x + 20, y + 20, 290, 330, "#DCEBF7", sw=0), p("kar_kristal", x + 165, y + 320, h=260))
        if i == 2:
            s.ekle(rect(x + 20, y + 20, 290, 330, DIN["gece"], sw=0), "".join(circle0(x + 20 + (k * 53) % 280, y + 35 + (k * 37) % 150, 4, "#FFFFFF") for k in range(16)), hilal(x + 250, y + 80, 32, gok_renk=DIN["gece"]))
            s.ekle(poly0([(x + 20, y + 350), (x + 120, y + 200), (x + 220, y + 350)], "#6B7A96"), poly0([(x + 150, y + 350), (x + 240, y + 230), (x + 310, y + 350)], "#56657F"))
        s.ekle(TK(x + 15, y + 370, 300, 150, alt[i], 34, YAZI, True))
    kaydet_(s, "P37")

def P38():  # Kerem'in ezber çizelgesi (bölüm x gün)
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(kagit(30, 20, 1140, 860, "#FFFFFF", rapt=False))
    s.ekle(T(600, 95, "Kerem'in Ezber Çizelgesi", 40, DIN["koyu"], b=True))
    gun = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"]
    isa = [[1, 0, 0, 0], [1, 1, 0, 0], [1, 1, 0, 1], [1, 1, 0, 1], [1, 1, 0, 1]]
    bas = ["Gün"] + [b.replace("Sübhânekellâhümme ", "Sübhânekel-\nlâhümme ").replace("ve tebârekesmük", "ve tebâre-\nkesmük") for b in BOL]
    sat = [[g] + ["✓" if v else "" for v in isa[i]] for i, g in enumerate(gun)]
    s.ekle(tablo(55, 130, [230, 225, 225, 210, 200], 100, bas, sat, fs=33, bas_h=170))
    s.ekle(tik(470, 838, 0.6) + T(500, 850, "= hatasız okudum", 33, YAZI, "start"))
    kaydet_(s, "P38")

def P39():  # Ayşe'nin soruları (mesaj)
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    x, y, w, h = 230, 20, 740, 860
    s.ekle(telefon(x, y, w, h, "Ayşe"))
    yy = y + 190
    for t in ["Yusuf, yarın Sübhaneke sınavı var!", "Sübhaneke'yi namazda ne zaman okuyoruz?", "Duada Allah için neler söylüyoruz?"]:
        sat = sar(t, 38, 560); bh = len(sat) * 48 + 36
        s.ekle(rect(x + 45, yy, 620, bh, "#FFFFFF", rx=22, sw=2.5))
        for i, l in enumerate(sat): s.ekle(T(x + 70, yy + 52 + i * 48, l, 38, YAZI, "start"))
        yy += bh + 22
    s.ekle(rect(x + 45, y + h - 160, w - 90, 80, "#FFFFFF", rx=40, sw=2.5), T(x + 80, y + h - 108, "Yusuf yazıyor...", 34, "#8B9199", "start"))
    s.ekle(p("saksi_bitki", 110, 890, h=220), p("kitap_yigini", 1090, 890, h=150))
    kaydet_(s, "P39")

def P40():  # halkalı kelime kartları (ön-arka)
    H = 930; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(T(600, 70, "Ece'nin kelime kartları", 40, DIN["koyu"], b=True))
    ks = [("hamd", "övgü"), ("ism", "ad, isim"), ("cedd", "şan, yücelik"), ("ğayr", "başka")]
    for i, (k, a) in enumerate(ks):
        y = 120 + i * 185
        for j, (t, d) in enumerate([(k, "#FFFFFF"), (a, "#FFF4C2")]):
            x = 120 + j * 520
            s.ekle(rect(x + 6, y + 8, 440, 150, "#000", rx=14, extra='opacity="0.12"'), rect(x, y, 440, 150, d, rx=14, sw=3),
                   circle(x + 40, y + 40, 14, "#E9E1D2", sw=2.5), T(x + 220, y + 95, t, 44 if j == 0 else 38, DIN["koyu"] if j == 0 else YAZI, b=(j == 0)))
        s.ekle(ok(570, y + 75, 630, y + 75, 6, renk="#8B9199", uc=18))
    s.ekle(T(340, 900, "ön yüz", 34, "#5E6670"), T(860, 900, "arka yüz", 34, "#5E6670"))
    kaydet_(s, "P40")

def P41():  # sesi yazıya çeviren uygulama
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6F0E0", "#D2E3C8"))
    s.ekle(f'<rect x="88" y="48" width="1030" height="770" rx="50" fill="#000" opacity="0.15"/>', rect(80, 40, 1030, 770, "#2E3440", rx=50),
           rect(120, 80, 950, 690, "#FFFFFF", rx=12), rect(120, 80, 950, 100, "#4A7FC1", rx=12))
    s.ekle(T(595, 147, "Sesli Not · Yusuf'un okuması", 40, "#FFFFFF", b=True))
    s.ekle(circle(220, 260, 46, "#D9574F", sw=2.5), rect(207, 230, 26, 44, "#FFFFFF", rx=13, sw=0), T(290, 274, "Kayıt yazıya çevrildi:", 36, "#5E6670", "start"))
    s.ekle(rect(170, 330, 850, 330, "#F4F7FA", rx=18, sw=2.5))
    for i, l in enumerate(["Sübhânekellâhümme ve bi hamdik,", "ve teâlâ ceddük,", "ve lâ ilâhe ğayruk."]):
        s.ekle(T(200, 420 + i * 90, l, 40, "#1F4E79", "start", True))
    s.ekle(T(595, 730, "Süre: 0:11", 34, "#5E6670"))
    kaydet_(s, "P41")

def P42():  # pano: 3 dolu kart + 1 soru işaretli kart
    H = 900; s = Sahne(W, H); s.ekle(duvar(H, "#FFF6E5", zemin_y=960, supurge=False)); s.ekle(mantar_pano(15, 15, 1170, 870))
    s.ekle(rect(200, 40, 800, 85, "#4A7FC1", rx=10, sw=2.5), T(600, 97, "Her bölüm bana ne düşündürüyor?", 36, "#FFFFFF", b=True))
    kart_ = [("1. bölüm", "Allah'ın hiçbir kusuru yok; O'nu övüyorum."), ("2. bölüm", "Allah'ın adını saygıyla anıyorum."),
             ("3. bölüm", None), ("4. bölüm", "Allah tektir; yalnız O'na ibadet ederim.")]
    poz = [(60, 170), (620, 170), (60, 520), (620, 520)]
    for i, ((x, y), (b, t)) in enumerate(zip(poz, kart_)):
        g = rect(x + 7, y + 9, 520, 300, "#000", rx=16, extra='opacity="0.13"') + rect(x, y, 520, 300, ACIK6[i] if t else "#F4F7F9", rx=16, sw=2.5) + rect(x, y, 520, 70, RENK6[i], rx=16, sw=2.5) + T(x + 260, y + 50, b, 38, "#FFFFFF", b=True)
        g += TK(x + 30, y + 90, 460, 190, t, 36, YAZI, True) if t else T(x + 260, y + 230, "?", 110, "#8B9199", b=True)
        s.ekle(g + raptiye(x + 260, y + 14))
    kaydet_(s, "P42")

def P43():  # caminin dijital vakit panosu
    H = 860; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#F4EBDA"), rect0(-5, 740, W + 10, 130, "#B4442F"))
    for i in range(0, W, 100): s.ekle(line(i, 740, i, H, sw=2, color="#8E3324"))
    s.ekle(rect(110, 40, 980, 640, "#1E2A44", rx=20, sw=4), rect(140, 70, 920, 90, "#0B1222", rx=10))
    s.ekle(T(600, 132, "MAHALLE CAMİİ · NAMAZ VAKİTLERİ", 38, "#F7E27A", b=True))
    vak = [("İmsak", "06.41"), ("Güneş", "08.12"), ("Öğle", "12.58"), ("İkindi", "15.21"), ("Akşam", "17.36"), ("Yatsı", "19.01")]
    for i, (v, t) in enumerate(vak):
        x = 150 + (i % 3) * 305; y = 185 + (i // 3) * 220
        s.ekle(rect(x, y, 285, 195, "#0B1222", rx=12, sw=2), T(x + 142, y + 70, v, 38, "#CFE3F7", b=True), T(x + 142, y + 160, t, 64, "#FF6B5B", b=True))
    s.ekle(T(600, 655, "Bugün: 19 Aralık", 34, "#CFE3F7"))
    s.ekle(p("kandil_nis", 60, 400, h=1) if False else "")
    kaydet_(s, "P43")

if __name__ == "__main__":
    sec = sys.argv[1:]
    g = dict(globals())
    for ad in sorted(k for k in g if k.startswith("P") and k[1:].isdigit()):
        if not sec or ad in sec:
            try: g[ad]()
            except Exception as e: import traceback; traceback.print_exc(); print("HATA", ad, e)
