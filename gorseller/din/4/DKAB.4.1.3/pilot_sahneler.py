"""DKAB.4.1.3 Dilek ve dualarda kullanılan dinî ifadeler · yaygınlaştırma görselleri (19.12.2026).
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

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "DKAB.4.1.3"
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
    """2400 px kaynağı 1600 px genişlikte normal PNG olarak kaydeder (renk düşürme yok)."""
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



# ================================================================== DKAB.4.1.3 yardımcılar
_rect_k = rect
def rect(x, y, w, h, fill, rx=0, sw=None, extra=""):
    if sw == 0: return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(rx)}" fill="{fill}" stroke="none" {extra}/>'
    return _rect_k(x, y, w, h, fill, rx, sw, extra)

AD_RENK = ["#B4442F", "#4A7FC1", "#E07A3F", "#8A6BB8", "#3E8E41", "#0f8b8d"]

def sohbet(s, x, y, w, h, baslik, msj, fs=34, bw=None):
    """Telefon + mesaj balonları. msj: (ad, metin, dolgu|None)."""
    s.ekle(telefon(x, y, w, h, baslik))
    yy = y + 182; bw = bw or (w - 110); bx = x + 50
    for k, (ad, t, d) in enumerate(msj):
        sat = sar(t, fs, bw - 40); bh = 50 + len(sat) * fs * 1.24 + 22
        s.ekle(rect(bx, yy, bw, bh, d or "#FFFFFF", rx=22, sw=2.5), T(bx + 20, yy + 42, ad, 32, AD_RENK[k % 6], "start", True))
        for i, l in enumerate(sat): s.ekle(T(bx + 20, yy + 50 + fs * 1.1 + i * fs * 1.24, l, fs, YAZI, "start"))
        yy += bh + 16
    return yy

def pencere_gun(x, y, w, h, gece=False):
    g = rect(x - 14, y - 14, w + 28, h + 28, "#FFFFFF", rx=6, sw=3) + rect(x, y, w, h, "#1E2A44" if gece else "#CFE6F5", sw=2)
    if gece: g += yildizlar(w, h * 0.8, 14, 5, 4).replace('cx="', 'cx="').replace("<circle", "<circle") if False else ""
    g += line(x + w / 2, y, x + w / 2, y + h, sw=6, color="#FFFFFF") + line(x, y + h / 2, x + w, y + h / 2, sw=6, color="#FFFFFF")
    return g

def zarf(x, y, w, h, yazi, renk="#FFF8E7", fs=32, harf=None):
    g = f'<rect x="{f(x+6)}" y="{f(y+8)}" width="{f(w)}" height="{f(h)}" fill="#000" opacity="0.12"/>' + rect(x, y, w, h, renk, sw=2.5)
    g += f'<path d="M{f(x)},{f(y)} L{f(x+w/2)},{f(y+h*0.38)} L{f(x+w)},{f(y)}" fill="none" stroke="{KONTUR}" stroke-width="2.5"/>'
    g += TK(x + 16, y + h * 0.42, w - 32, h * 0.55, yazi, fs, YAZI, True)
    if harf: g += harf_d(x + 8, y + 8, harf, 30)
    return g

def levha(x, y, w, h, baslik, satirlar, renk=None, fs=34, bfs=38):
    """Başlık şeritli düz levha (duvar/kapı)."""
    renk = renk or DIN["ana"]
    g = f'<rect x="{f(x+7)}" y="{f(y+9)}" width="{f(w)}" height="{f(h)}" rx="12" fill="#000" opacity="0.14"/>' + rect(x, y, w, h, "#FFFFFF", rx=12, sw=3)
    g += rect(x, y, w, 84, renk, rx=12, sw=3) + rect(x + 1.5, y + 60, w - 3, 24, renk, sw=0)
    g += TK(x + 14, y + 6, w - 28, 72, baslik, bfs, "#FFFFFF", True)
    yy = y + 100; ah = (h - 116) / max(1, len(satirlar))
    for t in satirlar:
        g += TK(x + 24, yy, w - 48, ah, t, fs, YAZI, False, "start"); yy += ah
    return g

def kalp_ikon(cx, cy, r, renk="#E05A6A"):
    return (f'<path d="M{f(cx)},{f(cy+r*0.9)} C{f(cx-r*1.6)},{f(cy-r*0.2)} {f(cx-r*0.8)},{f(cy-r*1.3)} {f(cx)},{f(cy-r*0.45)} '
            f'C{f(cx+r*0.8)},{f(cy-r*1.3)} {f(cx+r*1.6)},{f(cy-r*0.2)} {f(cx)},{f(cy+r*0.9)} Z" fill="{renk}" stroke="{KONTUR}" stroke-width="2.5"/>')

def grafik_bar(ad, kat, deg, baslik, ylab, renkler=None, ymax=None, adim=None, xlab=None, figsize=(12, 7.6), yatay=False):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=figsize, dpi=200)
    renkler = renkler or [RENK6[i % 6] for i in range(len(kat))]
    ymax = ymax or (max(deg) * 1.2); adim = adim or max(1, round(ymax / 6))
    if yatay:
        ax.barh(kat[::-1], deg[::-1], color=renkler[::-1], edgecolor="#3A3A3A", linewidth=1.5, height=0.6)
        for i, v in enumerate(deg[::-1]): ax.text(v + ymax * 0.01, i, str(v), va="center", fontsize=26, fontweight="bold")
        ax.set_xlim(0, ymax); ax.set_xticks(range(0, int(ymax) + 1, adim)); ax.set_xlabel(ylab, fontsize=25)
        ax.grid(axis="x", color="#DDDDDD")
    else:
        ax.bar(kat, deg, color=renkler, edgecolor="#3A3A3A", linewidth=1.5, width=0.6)
        for i, v in enumerate(deg): ax.text(i, v + ymax * 0.015, str(v), ha="center", fontsize=27, fontweight="bold")
        ax.set_ylim(0, ymax); ax.set_yticks(range(0, int(ymax) + 1, adim)); ax.set_ylabel(ylab, fontsize=25)
        ax.grid(axis="y", color="#DDDDDD")
        if xlab: ax.set_xlabel(xlab, fontsize=25)
    ax.tick_params(labelsize=24); ax.set_axisbelow(True)
    ax.set_title(baslik, fontsize=28, fontweight="bold", color=DIN["koyu"], pad=16)
    for k in ("top", "right"): ax.spines[k].set_visible(False)
    fig.tight_layout(); yol = os.path.join(OUT, f"{KOD}_{ad}.png"); fig.savefig(yol, facecolor="white"); plt.close(fig); kucult(yol); print("ok", ad)

def hastane_odasi(H, zy):
    return rect0(-5, -5, W + 10, zy + 5, "#E8F1F2") + rect0(-5, zy, W + 10, H - zy + 10, "#C9D6D8") + "".join(line(i, zy, i, H, sw=2, color="#B5C3C5") for i in range(0, W, 110))

def ikon_kart(x, y, w, h, ikon, yazi, no=None, renk=None, fs=32):
    renk = renk or DIN["ana"]
    g = f'<rect x="{f(x+6)}" y="{f(y+8)}" width="{f(w)}" height="{f(h)}" rx="16" fill="#000" opacity="0.12"/>' + rect(x, y, w, h, "#FFFFFF", rx=16, sw=3, extra=f'style="stroke:{renk}"')
    g += ikon + TK(x + 10, y + h - 112, w - 20, 104, yazi, fs, YAZI, True)
    if no is not None: g += numara_d(x + 34, y + 34, no, 28, renk)
    return g

# ================================================================== SAHNELER (test)
def P01():  # apartman mesaj grubu: yeni taşınan komşu
    H = 1120; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    sohbet(s, 200, 20, 800, 1080, "Gül Apartmanı", [
        ("Selin Hanım (Daire 6)", "Bugün yeni evimize taşındık. Artık komşuyuz!", "#FFF4C2"),
        ("Ece'nin annesi", "Allah rahmet eylesin.", None),
        ("Kerem'in babası", "Hayırlı olsun, Allah huzur versin.", None),
        ("Ayşe'nin ninesi", "Allah şifa versin.", None),
        ("Yusuf'un annesi", "Haccınız kabul olsun.", None)])
    s.ekle(p("koli", 1100, 1100, h=150), p("saksi_bitki", 100, 1100, h=190))
    kaydet_(s, "P01")

def P02():  # Kerem'in "Ne zaman ne deriz?" tablosu (bir hata)
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(defter_sayfa(70, 30, 1060, 800, cizgi=900, ilk=900))
    s.ekle(T(610, 110, "Ne zaman ne deriz?", 44, DIN["koyu"], b=True), T(1100, 160, "Hazırlayan: Kerem", 32, "#5E6670", "end"))
    rows = [["Yemeğe başlarken", "✓", "", ""], ["Yemeği bitirince", "", "✓", ""], ["Dua bitince", "", "", "✓"], ["Derse başlarken", "", "✓", ""]]
    s.ekle(tablo(120, 190, [400, 200, 250, 150], 120, ["Durum", "Bismillah", "Elhamdülillah", "Âmin"], rows, fs=34, bas_h=90))
    s.ekle(kalem_c(1145, 850, 1190, 560))
    kaydet_(s, "P02")

def P03():  # hastane odası + kapı levhası
    H = 900; s = Sahne(W, H); s.ekle(hastane_odasi(H, 700))
    s.ekle(pencere_gun(580, 90, 280, 240))
    s.ekle(p("yatak_yan", 740, 760, h=290), p("ilac_seti", 1060, 610, h=90), p("vazo_cicekli", 1130, 610, h=150))
    s.ekle(rect(990, 600, 200, 120, "#D9C7A3", sw=2.5))
    s.ekle(rect(20, 30, 470, 710, "#B98C5A", rx=6), rect(40, 50, 430, 690, "#C99B66", sw=2), circle(450, 440, 14, "#E3B23C"))
    s.ekle(levha(50, 80, 410, 400, "Oda 204", ["Dahiliye Servisi", "Hasta: Ahmet Yıldız", "Ziyaret saati:", "14.00-16.00"], fs=34, bfs=42))
    kaydet_(s, "P03")

def P04():  # havalimanı kalkış ekranı
    H = 900; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#DDE6EE"), rect0(-5, 720, W + 10, 200, "#B9C4CE"))
    s.ekle(rect(40, 380, 1120, 300, "#CFE6F5", sw=3), p("ucak", 820, 640, h=170), rect(40, 380, 1120, 300, "none", sw=8, extra='style="stroke:#7B8494"'))
    s.ekle(rect(80, 30, 1040, 470, "#1E2A44", rx=14, sw=4), T(600, 92, "KALKIŞ · DEPARTURES", 40, "#F7E27A", b=True))
    rows = [["09.50", "Ankara", "3", "Kapı açık"], ["10.15", "Cidde (Hac)", "5", "Biniş"], ["10.40", "İzmir", "7", "Zamanında"], ["11.05", "Bakü", "2", "Zamanında"]]
    s.ekle(tablo(110, 120, [150, 400, 140, 290], 82, ["Saat", "Nereye", "Kapı", "Durum"], rows, fs=34, bas_renk="#0f8b8d", zebra="#EEF3F8"))
    s.ekle(p("bavul_seti", 230, 800, h=200))
    kaydet_(s, "P04")

def P05():  # grafik: bugün söylediğimiz sözler
    grafik_bar("P05", ["Bismillah", "Elhamdülillah", "İnşallah", "Maşallah"], [22, 18, 14, 9],
               "4-A sınıfı: Bugün bu sözü söyleyen öğrenci sayısı", "Öğrenci sayısı", ymax=26, adim=4)

def P06():  # buzdolabı haftalık takvim
    H = 980; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#EEF2F4"))
    s.ekle(rect(150, 20, 900, 1000, "#F7F9FA", rx=30, sw=4), line(150, 330, 1050, 330, sw=4, color="#C8CED3"), rect(990, 120, 24, 150, "#AEB6BE", rx=10), rect(990, 400, 24, 200, "#AEB6BE", rx=10))
    gun = [("Pazartesi", "Kerem'in matematik sınavı"), ("Salı", "Teyzemin bebeği doğdu"), ("Çarşamba", "—"),
           ("Perşembe", "Hasan Amca hacdan dönüyor"), ("Cuma", "Ninem ameliyat oluyor")]
    rows = [[g, t] for g, t in gun]
    ic = T(600, 150, "Bu Hafta Evimizde", 42, DIN["koyu"], b=True) + tablo(220, 185, [250, 520], 112, ["Gün", "Ne var?"], rows, fs=34, hiza=["start", "start"])
    s.ekle(kagit(200, 70, 800, 860, "#FFFFFF", rapt=False, ic=ic))
    for cx, r in ((300, "#D9574F"), (900, "#4A7FC1")): s.ekle(circle(cx, 95, 26, r, sw=2.5))
    kaydet_(s, "P06")

def P07():  # tebrik kartları ve zarflar
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6E1F2", "#D6CFEA"))
    kartlar = [(1, "Allah analı babalı büyütsün.", RENK6[1]), (2, "Allah'a emanet ol.", RENK6[3]), (3, "Allah kabul etsin.", RENK6[4])]
    for i, (n, t, r) in enumerate(kartlar):
        x = 50 + i * 380; a = (-3, 2, -2)[i]
        g = kart(x, 50, 340, 300, t, "#FFFFFF", r, 38, True, sw=5) + numara_d(x + 36, 86, n, 30, r)
        s.ekle(f'<g transform="rotate({a} {x+170} 200)">{g}</g>')
    zarflar = [("a", "Yeni doğan bebeğin ailesine"), ("b", "Umreden dönen teyzemize"), ("c", "Askere giden ağabeyimize")]
    for i, (h_, t) in enumerate(zarflar):
        s.ekle(zarf(50 + i * 380, 480, 340, 330, t, fs=34, harf=h_))
    kaydet_(s, "P07")

def P08():  # yemek duası kartı (boşluklu)
    H = 900; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#F3EBDD"))
    s.ekle(pencere_gun(80, 60, 300, 260), p("saat_duvar", 1050, 260, h=170))
    s.ekle(p("yemek_sofrasi", 600, 890, h=380))
    metin = "Elhamdülillah! Allah'ım, bize verdiğin ______ için sana şükrederiz. Sofraya emeği geçenlerden razı ol. Âmin."
    g = rect(420, 40, 560, 440, "#FFFDF4", rx=10, sw=3) + rect(420, 40, 560, 80, "#C9A13B", rx=10, sw=3) + T(700, 95, "Yemek Duası", 40, "#FFFFFF", b=True)
    g += TK(450, 140, 500, 320, metin, 36, YAZI, False)
    s.ekle(f'<g transform="rotate(-2 700 260)">{g}</g>')
    kaydet_(s, "P08")

def P09():  # köy duyurusu + kurak tarla
    H = 900; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, 560, "#F4E3B5"))
    s.ekle(gunes(1080, 110, 70) if False else circle(1090, 100, 60, "#F7C948", sw=0))
    s.ekle(catlak_toprak(-5, 540, W + 10, 370, tohum=4) if 'catlak_toprak' in globals() else rect0(-5, 540, W + 10, 370, "#D9B98C"))
    s.ekle(p("muhtarlik", 210, 600, h=330))
    s.ekle(rect(560, 560, 18, 300, "#7A5230"), rect(1040, 560, 18, 300, "#7A5230"))
    s.ekle(levha(500, 60, 620, 540, "DUYURU", ["Köyümüze aylardır yağmur yağmadı.", "Cuma namazından sonra köy meydanında hep birlikte yağmur duasına çıkılacaktır.", "Muhtarlık"], renk="#B4442F", fs=34, bfs=42))
    kaydet_(s, "P09")

def P10():  # karışık söz kartları + sofra
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(p("corba_kase", 200, 820, h=150), p("ekmek", 1000, 820, h=120), p("salata", 620, 830, h=140))
    kartlar = [(1, "Âmin", 60, 80, -4, RENK6[3]), (2, "Bismillah", 440, 60, 3, RENK6[1]), (3, "Elhamdülillah", 820, 90, -2, RENK6[4])]
    for n, t, x, y, a, r in kartlar:
        g = kart(x, y, 330, 230, t, "#FFFFFF", r, 46, True) + numara_d(x + 38, y + 38, n, 30, r)
        s.ekle(f'<g transform="rotate({a} {x+165} {y+115})">{g}</g>')
    s.ekle(TK(160, 400, 880, 150, "Kerem'in akşam yemeğinde söylediği sözler", 38, DIN["koyu"], True))
    kaydet_(s, "P10")

def P11():  # yeni fırın açılışı + kurdeleli çiçekler
    H = 960; s = Sahne(W, H); s.ekle(gunduz_avlu(H, 760))
    s.ekle(rect(150, 40, 900, 720, "#F3E2C7", sw=3), rect(150, 40, 900, 130, "#B4442F", sw=3), T(600, 125, "BEREKET FIRINI", 54, "#FFFFFF", b=True))
    s.ekle(rect(220, 220, 420, 300, "#CFE6F5", sw=3), p("ekmek", 330, 500, h=110), p("ramazan_pidesi", 520, 500, h=90))
    s.ekle(rect(700, 220, 280, 540, "#9C6B3E", sw=3), circle(950, 500, 12, "#E3B23C"))
    s.ekle(TK(230, 540, 400, 80, "Bugün açıldı!", 40, "#B4442F", True))
    yaz = [("A", "Hayırlı olsun, bol kazançlar."), ("B", "Allah bereket versin."), ("C", "Hayırlı uğurlu olsun."), ("D", "Allah rahmet eylesin.")]
    for i, (h_, t) in enumerate(yaz):
        x = 30 + i * 290
        s.ekle(rect(x + 120, 690, 12, 200, "#6E4A2C"), p("vazo_cicekli", x + 126, 720, h=130))
        s.ekle(rect(x, 730, 260, 170, "#FFF4C2", rx=10, sw=2.5), harf_d(x + 30, 730, h_, 28), TK(x + 12, 760, 236, 130, t, 32, YAZI, True))
    kaydet_(s, "P11")

def P12():  # mahalle krokisi, numaralı duraklar
    H = 1000; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#E3EFD9"))
    yol = "#C9CED3"
    s.ekle(rect0(-5, 430, W + 10, 110, yol), rect0(520, -5, 110, H + 10, yol))
    for x in range(20, W, 80): s.ekle(rect0(x, 482, 40, 8, "#FFFFFF"))
    for y in range(20, H, 80): s.ekle(rect0(571, y, 8, 40, "#FFFFFF"))
    def bina(x, y, w, h, renk, ad, ikon=""):
        return rect(x, y, w, h, renk, rx=10, sw=3) + ikon + TK(x + 10, y + h - 78, w - 20, 70, ad, 34, YAZI, True)
    s.ekle(bina(60, 120, 380, 280, "#FBE3D3", "Kerem'in evi", p("mustakil_ev", 250, 300, h=170)))
    s.ekle(bina(700, 100, 440, 300, "#DCE8F6", "Otogar", p("otobus", 920, 300, h=150)))
    s.ekle(bina(700, 590, 440, 330, "#F6DADA", "Hastane", p("hastane", 920, 830, h=210)))
    s.ekle(bina(60, 590, 380, 330, "#E1F0DA", "Cami", p("cami_dis", 250, 830, h=220)))
    R = "#B4442F"
    s.ekle(ok(440, 470, 690, 470, sw=10, renk=R), ok(690, 470, 760, 410, sw=10, renk=R))
    s.ekle(ok(600, 560, 600, 740, sw=10, renk=R), ok(600, 740, 690, 740, sw=10, renk=R))
    s.ekle(ok(690, 900, 600, 900, sw=10, renk=R) if False else "", ok(690, 820, 450, 820, sw=10, renk=R))
    s.ekle(numara_d(1140, 110, 1, 40, R), numara_d(1140, 600, 2, 40, R), numara_d(430, 600, 3, 40, R))
    kaydet_(s, "P12")

def P13():  # haftanın duası afişi (Bakara 201)
    H = 900; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1F6", zemin_y=800))
    s.ekle(p("rahle_kitap", 1060, 810, h=200), p("saksi_bitki", 130, 810, h=230))
    ic = TK(310, 180, 580, 420, "\"Rabbimiz! Bize dünyada da iyilik ver, ahirette de iyilik ver. Bizi ateş azabından koru.\"", 40, "#1F4E79", True)
    ic += T(600, 660, "(Bakara suresi, 201. ayet)", 34, "#5E6670")
    s.ekle(baslikli_kagit(270, 40, 660, 680, "HAFTANIN DUASI", fs=40, ic=ic))
    kaydet_(s, "P13")

def P14():  # sınıf kapısı üstünde levha
    H = 900; s = Sahne(W, H); s.ekle(duvar(H, "#F6EEDC", zemin_y=800))
    s.ekle(rect(380, 330, 440, 480, "#9C6B3E", sw=3), rect(400, 350, 400, 460, "#B98C5A", sw=2), rect(470, 400, 260, 160, "#CFE6F5", sw=2), circle(770, 600, 14, "#E3B23C"))
    s.ekle(rect(520, 640, 160, 70, "#FFFFFF", rx=6, sw=2), T(600, 690, "4-A", 40, DIN["koyu"], b=True))
    s.ekle(rect(150, 40, 900, 250, "#FFFDF4", rx=14, sw=4, extra='style="stroke:#C9A13B"'))
    s.ekle(T(600, 125, "Rabbi zidnî ilmâ", 52, "#1F4E79", b=True), T(600, 200, "Rabbim, ilmimi artır.", 44, YAZI), T(600, 262, "(Tâhâ suresi, 114. ayet)", 32, "#5E6670"))
    s.ekle(p("kitaplik", 1030, 810, h=380), p("okul_cantasi", 180, 810, h=180))
    kaydet_(s, "P14")

def P15():  # Ece'nin günlük çizelgesi
    H = 980; s = Sahne(W, H); s.ekle(masa_zemin(H))
    rows = [["Kahvaltı", "✓", "✓", ""], ["Okulda ders", "✓", "", ""], ["Öğle yemeği", "✓", "✓", ""], ["Akşam yemeği", "✓", "✓", "✓"], ["Yatmadan önce", "", "", "✓"]]
    ic = T(600, 150, "Ece'nin Pazartesi Çizelgesi", 42, DIN["koyu"], b=True)
    ic += tablo(80, 190, [330, 210, 290, 200], 100, ["Ne zaman?", "Bismillah", "Elhamdülillah", "Âmin"], rows, fs=34, bas_h=90)
    ic += tik(330, 865, 0.7) + T(370, 877, "= Bu sözü söyledim.", 34, YAZI, "start")
    s.ekle(kagit(40, 70, 1120, 860, "#FFFFFF", ic=ic))
    kaydet_(s, "P15")

def P16():  # sınıflama panosu: iki kutu ve kartlar
    H = 960; s = Sahne(W, H); s.ekle(duvar(H, "#EEF2E6", zemin_y=880))
    s.ekle(mantar_pano(60, 30, 1080, 520) if False else rect(60, 30, 1080, 520, "#C99B66", rx=10, sw=4))
    s.ekle(rect(80, 50, 1040, 480, "#D9B07A", rx=6, sw=0))
    kart_ = ["Elhamdülillah", "Allah şifa versin.", "Allah'a şükürler olsun.", "Allah yardımcın olsun.", "Hamdolsun.", "Allah'a emanet ol."]
    for i, t in enumerate(kart_):
        x = 110 + (i % 3) * 340; y = 80 + (i // 3) * 230
        s.ekle(kart(x, y, 310, 190, t, "#FFFFFF", RENK6[i], 36, True) + numara_d(x + 30, y + 30, i + 1, 28, RENK6[i]) + raptiye(x + 155, y + 12, "#D9574F"))
    for x, t, r in ((140, "Şükür kutusu", "#6BAA5A"), (660, "İstek kutusu", "#4A7FC1")):
        s.ekle(rect(x, 650, 400, 240, r, rx=10, sw=3), rect(x - 15, 620, 430, 50, r, rx=6, sw=3), rect(x + 50, 710, 300, 100, "#FFFFFF", rx=10, sw=2.5), TK(x + 60, 715, 280, 90, t, 38, YAZI, True))
    kaydet_(s, "P16")

def P17():  # aile grubu: bebek doğdu
    H = 1120; s = Sahne(W, H); s.ekle(masa_zemin(H, "#F0E4EE", "#E2D0DF"))
    sohbet(s, 200, 20, 800, 1080, "Yıldız Ailesi", [
        ("Nine", "Torunumuz bu sabah dünyaya geldi! Adı Ömer.", "#FFF4C2"),
        ("Dayı", "Allah analı babalı büyütsün.", None),
        ("Hala", "Gözünüz aydın, hayırlı olsun.", None),
        ("Amca", "Allah kabul etsin.", None),
        ("Teyze", "Maşallah, Allah sağlıklı büyütsün.", None)])
    s.ekle(p("bebek_oyuncak", 1100, 1100, h=170), p("hediye_kutusu", 100, 1100, h=150))
    kaydet_(s, "P17")

def P18():  # grafik: durumu doğru bilen öğrenci sayısı
    grafik_bar("P18", ["Yolculuk", "Hastalık", "Sınav", "Yeni bebek"], [21, 19, 8, 16],
               "4-B: Bu durumda söylenecek sözü doğru bilen\nöğrenci sayısı (sınıf mevcudu 24)", "Öğrenci sayısı", ymax=24, adim=4, xlab="Durum")

def P19():  # Ece'nin defteri: önce / sonra
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(defter_sayfa(80, 30, 1040, 840, cizgi=900, ilk=900))
    s.ekle(T(620, 110, "Ece'nin Günlüğü", 44, DIN["koyu"], b=True))
    s.ekle(rect(170, 160, 900, 300, "#FBE3D3", rx=16, sw=2.5), T(200, 215, "Pazartesi", 38, "#B4442F", "start", True),
           TK(200, 235, 620, 210, "Kardeşim hastalandı. Akşam dua edip Allah'tan şifa diledim.", 36, YAZI, False, "start"), p("ilac_seti", 940, 430, h=150))
    s.ekle(rect(170, 500, 900, 320, "#E1F0DA", rx=16, sw=2.5), T(200, 555, "Cuma", 38, "#3E8E41", "start", True),
           TK(200, 575, 620, 230, "Kardeşim iyileşti, yeniden oyun oynadık. Ben de sevinçle \"______\" dedim.", 36, YAZI, False, "start"), p("futbol_topu", 950, 780, h=150))
    kaydet_(s, "P19")

def P20():  # dört durum (numaralı) + dört söz kartı (harfli)
    H = 1000; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#F3F0E8"))
    dur = [("bavul_seti", "Yolculuğa çıkıyor"), ("besik", "Kardeşi doğdu"), ("ilac_seti", "Hastalandı"), ("yardim_kolisi", "Yardım getirdi")]
    for i, (pc, t) in enumerate(dur):
        x = 30 + i * 290
        ik = p(pc, x + 130, 300, h=180)
        s.ekle(ikon_kart(x, 40, 260, 400, ik, t, no=i + 1, fs=34))
    sozler = [("a", "Allah razı olsun."), ("b", "Allah şifa versin."), ("c", "Allah'a emanet ol."), ("d", "Allah analı babalı büyütsün.")]
    for i, (h_, t) in enumerate(sozler):
        x = 30 + i * 290
        s.ekle(rect(x, 560, 260, 360, "#FFF4C2", rx=16, sw=3), harf_d(x + 36, 596, h_, 30), TK(x + 16, 650, 228, 250, t, 38, YAZI, True))
    kaydet_(s, "P20")

def P21():  # Ece'nin dilek kartları (biri yanlış)
    H = 1000; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    kartlar = [("1", "Kerem'e (yarın sınavı var)", "Allah yardımcın olsun, kolay gelsin."),
               ("2", "Yusuf'a (kolu kırıldı)", "Geçmiş olsun, Allah şifa versin."),
               ("3", "Hasan Amca'ya (umreye gidiyor)", "Hoş geldiniz, umreniz kabul olsun."),
               ("4", "Ayşe'ye (kardeşi doğdu)", "Allah analı babalı büyütsün.")]
    for i, (n, kime, t) in enumerate(kartlar):
        x = 40 + (i % 2) * 570; y = 40 + (i // 2) * 470; r = RENK6[i]
        g = rect(x, y, 540, 430, "#FFFFFF", rx=16, sw=4, extra=f'style="stroke:{r}"') + rect(x, y, 540, 130, r, rx=16, sw=0) + rect(x, y + 100, 540, 30, r, sw=0)
        g += TK(x + 80, y + 8, 450, 116, kime, 34, "#FFFFFF", True) + numara_d(x + 42, y + 65, n, 28, "#22262B")
        g += TK(x + 30, y + 145, 480, 270, t, 40, YAZI, True)
        s.ekle(f'<rect x="{x+7}" y="{y+9}" width="540" height="430" rx="16" fill="#000" opacity="0.12"/>' + g)
    kaydet_(s, "P21")

def P22():  # Yusuf'un dua defteri
    H = 980; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(defter_sayfa(80, 30, 1040, 920, cizgi=900, ilk=900))
    s.ekle(T(620, 110, "Yusuf'un Dua Defteri", 44, DIN["koyu"], b=True))
    notlar = [("Pazartesi", "Kardeşim iyileşsin diye dua ettim. İlacını da saatinde verdim.", "#FBE3D3"),
              ("Çarşamba", "Fidanımız büyüsün diye dua ettim. Her akşam fidanı suladım.", "#E1F0DA"),
              ("Cuma", "Sınavım için dua ettim. Her gün bir saat ders çalıştım.", "#DCE8F6")]
    for i, (g_, t, r) in enumerate(notlar):
        y = 160 + i * 260
        s.ekle(rect(170, y, 900, 230, r, rx=16, sw=2.5), T(200, y + 55, g_, 38, DIN["koyu"], "start", True), TK(200, y + 70, 660, 150, t, 36, YAZI, False, "start"))
        s.ekle(p(["ilac_seti", "fidan", "kitap_yigini"][i], 960, y + 215, h=170))
    kaydet_(s, "P22")

def P23():  # ninenin salonu, takvim yaprağı
    H = 900; s = Sahne(W, H); s.ekle(duvar(H, "#F4E9F0", zemin_y=780))
    s.ekle(rect(80, 60, 400, 520, "#FFFFFF", rx=8, sw=4), rect(80, 60, 400, 110, "#B4442F", rx=8, sw=4), rect(82, 140, 396, 30, "#B4442F", sw=0))
    s.ekle(T(280, 135, "NİSAN", 52, "#FFFFFF", b=True), T(280, 330, "10", 150, YAZI, b=True), T(280, 400, "Çarşamba", 40, "#5E6670"))
    s.ekle(rect(100, 430, 360, 130, "#F6EDCF", rx=10, sw=2), TK(110, 435, 340, 120, "Ramazan Bayramı 1. gün", 36, "#B4442F", True))
    s.ekle(raptiye(280, 80, "#3A3A3A") if False else "")
    s.ekle(p("bayrak_dizisi", 840, 150, h=110), pencere_gun(640, 200, 380, 260))
    s.ekle(rect(560, 600, 540, 30, "#9C6B3E", sw=2.5), rect(600, 630, 24, 160, "#7A5230"), rect(1036, 630, 24, 160, "#7A5230"))
    s.ekle(p("bayram_sekeri", 700, 605, h=120), p("cay_takimi", 960, 605, h=130), p("vazo_cicekli", 160, 790, h=220) if False else p("saksi_bitki", 160, 790, h=200))
    kaydet_(s, "P23")

def P24():  # okul yardım kampanyası teşekkür afişi (boşluklu)
    H = 920; s = Sahne(W, H); s.ekle(duvar(H, "#EEF2E6", zemin_y=800))
    ic = TK(300, 150, 600, 170, "Yardım kampanyamıza destek veren tüm öğrencilere ve ailelere teşekkür ederiz.", 36, YAZI, False)
    ic += rect(380, 340, 440, 110, "#FFF4C2", rx=14, sw=3) + T(600, 410, "____________ !", 44, "#B4442F", b=True)
    ic += T(600, 520, "Toplanan koli: 48", 38, DIN["koyu"], b=True) + T(600, 580, "Okul Müdürlüğü", 34, "#5E6670")
    s.ekle(baslikli_kagit(270, 30, 660, 600, "TEŞEKKÜR", fs=42, ic=ic))
    for i, x in enumerate((140, 1060)):
        s.ekle(p("yardim_kolisi", x, 810, h=170), p("koli", x + (60 if i == 0 else -60), 650, h=120) if False else "")
    s.ekle(p("koli", 420, 810, h=130), p("koli", 600, 810, h=130), p("koli", 780, 810, h=130))
    kaydet_(s, "P24")

def P25():  # bulmaca
    H = 920; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    s.ekle(kagit(40, 40, 1120, 840, "#FFFFFF", rapt=False))
    s.ekle(T(600, 120, "Dua Sözleri Bulmacası", 44, DIN["koyu"], b=True))
    c = 66; x0, y0 = 100, 200
    # 1 → ÂMİN (satır 0, sütun 1..4) ; 2 ↓ 8 harf (sütun 2, satır 0..7) ; 3 → 9 harf (satır 5, sütun 0..8)? sade: yalnız kutular
    hucre = {(0, j) for j in range(1, 5)} | {(i, 2) for i in range(0, 8)} | {(5, j) for j in range(1, 6)}
    acik = {(0, 1): "Â", (0, 2): "M", (0, 4): "N", (0, 3): "İ"}
    for (i, j) in sorted(hucre):
        s.ekle(rect(x0 + j * c, y0 + i * c, c, c, "#FFFFFF", sw=2.5))
        if (i, j) in acik: s.ekle(T(x0 + j * c + c / 2, y0 + i * c + c * 0.72, acik[(i, j)], 40, YAZI, b=True))
    for (i, j, n) in ((0, 1, 1), (0, 2, 2), (5, 1, 3)):
        s.ekle(T(x0 + j * c + 6, y0 + i * c + 24, str(n), 22, "#B4442F", "start", True) if False else circle(x0 + j * c, y0 + i * c, 18, "#B4442F", sw=0) + T(x0 + j * c, y0 + i * c + 11, str(n), 32, "#FFFFFF", b=True))
    ip = [("1 →", "Duanın sonunda söylenir. (4 harf)"), ("2 ↓", "Güzel bir şey görünce söylenir. (8 harf)"), ("3 →", "Hasta birine söylenir: Geçmiş ... (5 harf)")]
    s.ekle(T(560, 230, "İpuçları", 40, "#B4442F", "start", True))
    for k, (a, t) in enumerate(ip):
        s.ekle(T(560, 310 + k * 150, a, 36, DIN["koyu"], "start", True), TK(660, 270 + k * 150, 460, 130, t, 34, YAZI, False, "start"))
    kaydet_(s, "P25")

def P26():  # komşunun geri getirdiği tabak + not
    H = 880; s = Sahne(W, H); s.ekle(duvar(H, "#F2ECE0", zemin_y=760))
    s.ekle(rect(80, 80, 380, 690, "#9C6B3E", sw=3), rect(100, 100, 340, 670, "#B98C5A", sw=2), circle(410, 450, 14, "#E3B23C"), p("paspas", 270, 800, h=40) if False else rect(120, 770, 300, 30, "#C4664C", rx=6, sw=2))
    s.ekle(rect(560, 560, 560, 30, "#9C6B3E", sw=2.5), rect(600, 590, 24, 180, "#7A5230"), rect(1056, 590, 24, 180, "#7A5230"))
    s.ekle(p("cini_tabak", 720, 565, h=110), p("kurabiye", 1000, 565, h=80))
    g = rect(560, 40, 560, 360, "#FBE38E", sw=2.5) + rect(760, 24, 160, 32, "#FFFFFF", sw=0, extra='opacity="0.7"')
    g += TK(590, 60, 500, 320, "Komşum, yemeğiniz çok lezzetliydi. Ellerinize sağlık, Allah ziyade etsin! — Fatma Teyze", 40, "#3a2f10", True)
    s.ekle(f'<g transform="rotate(-2 840 270)">{g}</g>')
    kaydet_(s, "P26")

def P27():  # buzdolabı üstünde beyaz tahta: haftalık plan
    H = 900; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#EEF2F4"))
    s.ekle(rect(100, 30, 1000, 860, "#F7F9FA", rx=30, sw=4), rect(1040, 100, 24, 150, "#AEB6BE", rx=10))
    s.ekle(rect(180, 80, 820, 700, "#FFFFFF", rx=12, sw=4, extra='style="stroke:#8B9199"'))
    s.ekle(T(590, 150, "Bu Hafta", 46, "#4A7FC1", b=True))
    sat = [("Cumartesi:", "İnşallah dedemlere gideceğiz."), ("Pazar:", "Kerem'in futbol maçı var."), ("Pazartesi:", "Okul gezisi (müze)")]
    for k, (g_, t) in enumerate(sat):
        y = 240 + k * 170
        s.ekle(T(220, y, g_, 38, "#B4442F", "start", True), TK(220, y + 15, 740, 110, t, 38, YAZI, False, "start"))
    for cx, r in ((230, "#F7C948"), (960, "#6BAA5A")): s.ekle(circle(cx, 75, 26, r, sw=2.5))
    s.ekle(p("kalem", 900, 840, h=40) if False else rect(700, 790, 260, 30, "#4A7FC1", rx=12, sw=2))
    kaydet_(s, "P27")

def P28():  # başarı belgesi ve resim
    H = 900; s = Sahne(W, H); s.ekle(duvar(H, "#F6EEDC", zemin_y=800))
    s.ekle(rect(60, 60, 600, 640, "#C9A13B", rx=8, sw=3), rect(85, 85, 550, 590, "#FFFDF4", sw=2))
    s.ekle(T(360, 175, "BAŞARI BELGESİ", 46, "#B4442F", b=True), TK(110, 210, 500, 170, "Okullar arası resim yarışmasında birinci olan", 36, YAZI, False))
    s.ekle(T(360, 450, "Ayşe Yılmaz", 48, "#1F4E79", b=True), T(360, 520, "4-C sınıfı", 36, "#5E6670"), yildiz5(360, 610, 50, "#F7C948"))
    s.ekle(rect(730, 120, 400, 320, "#9C6B3E", sw=3), rect(750, 140, 360, 280, "#CFE6F5", sw=1.5), rect(750, 330, 360, 90, "#9CCB7A", sw=0), circle(1040, 200, 36, "#F7C948", sw=0))
    s.ekle(p("cicek_saksi_pembe", 840, 400, h=130), p("kelebek_sari", 980, 280, h=70))
    s.ekle(p("tuval_sovale", 930, 810, h=300) if False else p("boya_paleti", 930, 800, h=120))
    kaydet_(s, "P28")

def P29():  # sınıf panosu: yapışkan notlar (görüşler)
    H = 960; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1F6", zemin_y=900))
    s.ekle(rect(40, 30, 1120, 820, "#C99B66", rx=10, sw=4), rect(60, 50, 1080, 780, "#D9B07A", sw=0))
    s.ekle(rect(230, 70, 740, 90, "#FFFFFF", rx=8, sw=2.5), T(600, 130, "Dua hakkında ne biliyoruz?", 38, DIN["koyu"], b=True))
    notlar = [("Ece", "Dua yalnızca Arapça yapılır.", "#FBE38E"), ("Kerem", "Dua her dilde ve her yerde yapılabilir.", "#CDEFD3"),
              ("Ayşe", "Dua eden kişinin çalışmasına gerek yoktur.", "#F9D3DC"), ("Yusuf", "Dua yalnızca camide yapılır.", "#D3E4F9")]
    for i, (ad, t, r) in enumerate(notlar):
        x = 100 + (i % 2) * 520; y = 200 + (i // 2) * 320
        s.ekle(yapiskan(x, y, 470, 280, f"{ad}:\n{t}", r, 36, (-3, 2, 2, -2)[i]))
    kaydet_(s, "P29")

def P30():  # nikâh davetiyesi
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#F0E4EE", "#E2D0DF"))
    s.ekle(f'<rect x="168" y="48" width="860" height="800" rx="16" fill="#000" opacity="0.13"/>', rect(160, 40, 860, 800, "#FFFDF6", rx=16, sw=3), rect(185, 65, 810, 750, "none", rx=10, sw=5, extra='style="stroke:#C9A13B"'))
    s.ekle(T(590, 160, "DAVETİYE", 54, "#C9A13B", b=True), kalp_ikon(590, 230, 36))
    s.ekle(TK(230, 270, 720, 190, "Teyzemiz Meryem ile Murat'ın nikâh törenine sizi de bekleriz.", 40, YAZI, True))
    s.ekle(tablo(290, 480, [200, 400], 72, ["Tören", "Bilgi"], [["Tarih", "22 Haziran Cumartesi"], ["Saat", "19.00"], ["Yer", "Gül Düğün Salonu"]], fs=34, bas_renk="#C9A13B", zebra="#FBF5E4"))
    s.ekle(p("vazo_cicekli", 1100, 860, h=230), p("hediye_kutusu", 90, 860, h=150))
    kaydet_(s, "P30")

def P31():  # cami avlusu panosu: bugün cuma
    H = 900; s = Sahne(W, H); s.ekle(gunduz_avlu(H, 720))
    s.ekle(p("cami_dis", 330, 750, h=600), p("sadirvan", 870, 760, h=200) if False else "")
    s.ekle(rect(700, 620, 18, 220, "#7A5230"), rect(1100, 620, 18, 220, "#7A5230"))
    s.ekle(levha(660, 60, 500, 580, "CAMİ DUYURU PANOSU", ["Bugün: 13 Aralık Cuma", "Cuma namazı: 12.58", "Vaaz: 12.20", "Namazdan sonra cami çıkışında ikram var."], fs=34, bfs=36))
    kaydet_(s, "P31")

def P32():  # Yusuf'un bayram kartı taslağı
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(f'<rect x="88" y="48" width="1030" height="800" fill="#000" opacity="0.13"/>', rect(80, 40, 1030, 800, "#FFFDF6", sw=3))
    s.ekle(rect(80, 40, 1030, 120, "#6BAA5A", sw=3), T(595, 120, "Kurban Bayramı Kartı", 46, "#FFFFFF", b=True))
    s.ekle(T(140, 230, "Sevgili nineciğim,", 40, "#2B4C7E", "start", True))
    sat = ["Bayramınız mübarek olsun.", "Allah size sağlıklı, uzun ömür versin.", "Allah rahmet eylesin.", "Kurbanınız kabul olsun."]
    for k, t in enumerate(sat):
        y = 300 + k * 110
        s.ekle(numara_d(170, y + 30, k + 1, 30, "#2B4C7E"), T(225, y + 43, t, 40, "#2B4C7E", "start"))
    s.ekle(T(1060, 790, "Ellerinizden öperim. Yusuf", 38, "#2B4C7E", "end", True))
    s.ekle(p("kurbanlik_koyun", 230, 825, h=150))
    kaydet_(s, "P32")

def P33():  # simge tablosu: "Allah razı olsun" sayısı
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6E1F2", "#D6CFEA"))
    s.ekle(kagit(40, 30, 1120, 830, "#FFFFFF", rapt=False))
    s.ekle(TK(80, 50, 1040, 110, "Ece'nin bu hafta \"Allah razı olsun\" dediği sayı", 40, DIN["koyu"], True))
    gun = [("Pazartesi", 2), ("Salı", 1), ("Çarşamba", 3), ("Perşembe", 2)]
    for k, (g_, n) in enumerate(gun):
        y = 180 + k * 140
        s.ekle(rect(80, y, 1040, 130, "#F3EEFA" if k % 2 else "#FFFFFF", sw=2), line(380, y, 380, y + 130, sw=2.5), T(100, y + 80, g_, 38, YAZI, "start", True))
        for j in range(n): s.ekle(kalp_ikon(470 + j * 140, y + 65, 46))
    s.ekle(rect(80, 760, 1040, 80, "#FFF4C2", rx=10, sw=2.5), kalp_ikon(400, 795, 34), T(450, 815, "= 2 kez \"Allah razı olsun\"", 38, YAZI, "start", True))
    kaydet_(s, "P33")

# ================================================================== SAHNELER (OYSS)
def P34():  # Ece'nin dua köşesi
    H = 900; s = Sahne(W, H); s.ekle(duvar(H, "#EEF0E4", zemin_y=760))
    s.ekle(rect(560, 40, 600, 520, "#9C6B3E", rx=8, sw=3), rect(580, 60, 560, 480, "#FFFDF4", sw=2))
    s.ekle(T(860, 130, "Benim Dualarım", 44, DIN["koyu"], b=True))
    for k, t in enumerate(["Allah'ım, annemi ve babamı koru.", "Allah'ım, hastalara şifa ver.", ""]):
        y = 170 + k * 120
        s.ekle(numara_d(625, y + 45, k + 1, 28, DIN["ana"]))
        if t: s.ekle(TK(670, y, 450, 100, t, 36, YAZI, False, "start"))
        else: s.ekle(line(670, y + 70, 1110, y + 70, sw=3, color="#8B9199", extra='stroke-dasharray="12 8"') if False else rect(670, y + 10, 440, 80, "#FFFFFF", rx=10, sw=3, extra='stroke-dasharray="12 8"'))
    s.ekle(p("seccade", 600, 890, h=130), p("rahle_kitap", 300, 770, h=240), p("tesbih", 820, 760, h=110), p("saksi_bitki", 1090, 770, h=200))
    s.ekle(pencere_gun(80, 70, 300, 280))
    kaydet_(s, "P34")

def P35():  # dört durum kartı (OYSS)
    H = 760; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#F3F0E8"))
    dur = [("hastane", "Dedem ameliyat oldu."), ("kitap_yigini", "Ablam sınavı kazandı."), ("mustakil_ev", "Komşumuz yeni eve taşındı."), ("kabe", "Amcam hacdan döndü.")]
    for i, (pc, t) in enumerate(dur):
        x = 30 + i * 290
        s.ekle(ikon_kart(x, 40, 260, 460, p(pc, x + 130, 320, h=200), t, no=i + 1, fs=34))
        s.ekle(rect(x, 540, 260, 180, "#FFFFFF", rx=14, sw=3, extra='stroke-dasharray="12 8"'), T(x + 130, 610, f"{i+1}. dilek:", 34, "#8B9199"))
    kaydet_(s, "P35")

def P36():  # mesaj: arkadaşın yarışması, boş cevap kutusu
    H = 820; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E1EEF6", "#CFE0EC"))
    yy = sohbet(s, 200, 20, 800, 780, "Yusuf", [("Yusuf", "Yarın yüzme yarışmam var. Çok heyecanlıyım!", "#FFF4C2")])
    s.ekle(rect(250, yy + 20, 700, 300, "#CDEFD3", rx=22, sw=3, extra='stroke-dasharray="14 9"'), T(280, yy + 75, "Kerem (cevap yazıyor...)", 32, "#3E8E41", "start", True))
    s.ekle(p("su_matarasi", 1100, 800, h=180), p("kupa", 100, 800, h=170))
    kaydet_(s, "P36")

def P37():  # iftar sofrası, saat, takvim
    H = 900; s = Sahne(W, H); s.ekle(duvar(H, "#F3EBDD", zemin_y=820))
    s.ekle(pencere_gun(70, 60, 320, 280))
    s.ekle(rect(880, 50, 270, 300, "#FFFFFF", rx=8, sw=3), rect(880, 50, 270, 80, "#8A6BB8", rx=8, sw=0), T(1015, 105, "RAMAZAN", 36, "#FFFFFF", b=True),
           T(1015, 215, "15", 90, YAZI, b=True), TK(890, 240, 250, 100, "Akşam ezanı: 19.42", 32, "#B4442F", True))
    s.ekle(rect(470, 90, 340, 170, "#1E2A44", rx=16, sw=4), T(640, 210, "19.42", 96, "#F7E27A", b=True))
    s.ekle(p("iftar_sofrasi", 600, 860, h=470))
    kaydet_(s, "P37")

def P38():  # boş bayram kartı (öğrenci yazacak) + zarf
    H = 880; s = Sahne(W, H); s.ekle(masa_zemin(H, "#F0E4EE", "#E2D0DF"))
    s.ekle(f'<rect x="88" y="48" width="700" height="780" fill="#000" opacity="0.13"/>', rect(80, 40, 700, 780, "#FFFDF6", sw=3))
    s.ekle(rect(80, 40, 700, 200, DIN["gece"], sw=3), cami_siluet(430, 238, 120, "#1E2A44", "#F7E27A"), T(430, 110, "Ramazan Bayramı", 44, "#F7E27A", b=True))
    s.ekle(T(120, 310, "Sevgili dedeciğim,", 38, "#2B4C7E", "start", True))
    for k in range(4): s.ekle(line(120, 400 + k * 90, 740, 400 + k * 90, sw=3, color="#9CC3E6"))
    s.ekle(T(740, 790, "Ece", 38, "#2B4C7E", "end", True))
    s.ekle(zarf(830, 450, 320, 260, "Dedeme", fs=40), p("bayram_sekeri", 990, 400, h=150))
    kaydet_(s, "P38")

def P39():  # dilek ağacı
    H = 980; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1F6", zemin_y=900))
    s.ekle(rect(560, 450, 80, 450, "#8B5A2B", sw=3), circle(600, 360, 340, "#9CCB7A", sw=3))
    yap = ["Maşallah", "İnşallah", "Sübhanallah", "Estağfurullah", "Allah razı olsun.", "Allah kabul etsin."]
    pos = [(290, 110), (650, 80), (180, 320), (620, 300), (300, 520), (690, 520)]
    for i, (t, (x, y)) in enumerate(zip(yap, pos)):
        s.ekle(kart(x, y, 330, 150, t, "#FFFFFF", RENK6[i], 38, True, pad=34) + numara_d(x, y, i + 1, 30, RENK6[i]))
    s.ekle(TK(100, 800, 400, 90, "Sınıfımızın Dilek Ağacı", 36, DIN["koyu"], True) if False else "")
    kaydet_(s, "P39")

def P40():  # Yusuf'un günlüğü, altı çizili sözler
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(defter_sayfa(80, 30, 1040, 840, cizgi=900, ilk=900))
    s.ekle(T(620, 110, "Yusuf'un Günlüğü", 44, DIN["koyu"], b=True))
    gir = [("Salı:", "Dedem ameliyattan çıktı. Ona \"Geçmiş olsun\" dedim.", "Geçmiş olsun"),
           ("Perşembe:", "Komşumuzun bebeği doğdu. \"Allah rahmet eylesin\" dedim.", "Allah rahmet eylesin"),
           ("Cumartesi:", "Annem güzel bir yemek yaptı. \"Elinize sağlık, Allah ziyade etsin\" dedim.", "Allah ziyade etsin")]
    for k, (g_, t, alt) in enumerate(gir):
        y = 170 + k * 230
        s.ekle(numara_d(190, y + 30, k + 1, 28), T(240, y + 42, g_, 38, "#B4442F", "start", True), TK(240, y + 60, 830, 150, t, 36, YAZI, False, "start"))
    kaydet_(s, "P40")

def P41():  # önce/sonra: kurak tarla → yeşil tarla
    H = 820; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#FFFFFF"))
    for i, (ay, gok_, top, yazi) in enumerate([("Nisan", "#F4E3B5", "#D9B98C", "Köyde yağmur duası yapıldı."), ("Haziran", "#CFE6F5", "#8CC46B", "Tarlalar yeşerdi, ürün bol oldu.")]):
        x = 20 + i * 600
        s.ekle(rect(x, 20, 560, 600, gok_, rx=14, sw=3), rect(x, 380, 560, 240, top, sw=0))
        if i == 0:
            s.ekle(circle(x + 460, 110, 60, "#F7C948", sw=0))
            for j in range(6): s.ekle(line(x + 40 + j * 90, 420 + (j % 2) * 60, x + 90 + j * 90, 470 + (j % 2) * 60, sw=4, color="#A57E52"))
        else:
            s.ekle(p("yagmur_bulutu", x + 400, 220, h=150), p("bugday_tarla", x + 280, 615, h=230))
        s.ekle(rect(x + 20, 40, 200, 70, "#FFFFFF", rx=10, sw=2.5), T(x + 120, 90, ay, 40, DIN["koyu"], b=True))
        s.ekle(rect(x, 640, 560, 150, "#FFF4C2", rx=14, sw=3), TK(x + 20, 650, 520, 130, yazi, 36, YAZI, True))
    s.ekle(ok(585, 300, 615, 300, sw=10))
    kaydet_(s, "P41")

def P42():  # masa takvimi: üç gün
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    gun = [("Pazartesi", "Dedem ameliyat oluyor.", "#D9574F"), ("Çarşamba", "Ağabeyim askere gidiyor.", "#4A7FC1"), ("Cuma", "Halam hacca gidiyor.", "#6BAA5A")]
    for i, (g_, t, r) in enumerate(gun):
        x = 40 + i * 380
        s.ekle(f'<rect x="{x+8}" y="58" width="340" height="640" rx="14" fill="#000" opacity="0.13"/>', rect(x, 50, 340, 640, "#FFFFFF", rx=14, sw=3), rect(x, 50, 340, 120, r, rx=14, sw=3))
        for k in range(5): s.ekle(circle(x + 50 + k * 60, 50, 12, "#FFFFFF", sw=2.5))
        s.ekle(T(x + 170, 130, g_, 40, "#FFFFFF", b=True), TK(x + 20, 200, 300, 200, t, 38, YAZI, True))
        s.ekle(rect(x + 20, 440, 300, 220, "#F6F6F6", rx=10, sw=2.5, extra='stroke-dasharray="12 8"'), T(x + 170, 500, "Dileğim:", 34, "#8B9199"))
    s.ekle(p("kalemlik", 1100, 840, h=140))
    kaydet_(s, "P42")

def P43():  # pano: boşluklu cümle şeritleri
    H = 880; s = Sahne(W, H); s.ekle(duvar(H, "#F6EEDC", zemin_y=800))
    s.ekle(rect(60, 30, 1080, 700, "#2F5D4A", rx=8, sw=4), rect(40, 10, 1120, 740, "none", rx=12, sw=14, extra='style="stroke:#9C6B3E"'))
    s.ekle(T(600, 110, "Cümleleri tamamlayalım", 46, "#F7E27A", b=True))
    for k, t in enumerate(["1. Yarın ________ dedemlerle pikniğe gideceğiz.", "2. ________ ! Ne güzel bir resim yapmışsın."]):
        s.ekle(rect(110, 180 + k * 220, 980, 170, "#FFFFFF", rx=12, sw=3), TK(140, 190 + k * 220, 920, 150, t, 40, YAZI, True, "start"))
    s.ekle(rect(110, 640, 980, 70, "#F7E27A", rx=10, sw=2), T(600, 690, "Kullanılacak sözler: Maşallah · İnşallah", 36, YAZI, b=True))
    s.ekle(p("okul_cantasi", 1120, 810, h=150) if False else "")
    kaydet_(s, "P43")
