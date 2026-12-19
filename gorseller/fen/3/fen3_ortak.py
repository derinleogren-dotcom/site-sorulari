"""Fen 3. sınıf (FB.3.1.1, FB.3.1.2, FB.3.2.1) pilot-tarzı sahneler için ortak yardımcılar (19.12.2026).
Tuval 1600 px genişlik; PNG 1600 px. En küçük yazı 44 px (2400 px karşılığı 66 px ≈ 8 pt baskı)."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/vektor_cizim")
from vektorkit import Sahne, P
from vektorkit.kutuphane import parca, dizin
from vektorkit.core import rect, circle, ellipse, path, line, poly, f

D = dizin()
FONT = "DejaVu Sans"
MIN = 44

def esc(t): return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def gen(t, boy, kalin=False): return len(str(t)) * boy * (0.64 if kalin else 0.58)
def yazi(x, y, t, boy=48, anchor="middle", kalin=False, renk="#2B2B2B"):
    assert boy >= MIN, f"yazı küçük: {t} {boy}"
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{FONT}" font-size="{boy}" text-anchor="{anchor}" '
            f'font-weight="{"bold" if kalin else "normal"}" fill="{renk}">{esc(t)}</text>')
def etiket(x, y, t, boy=46, dolgu="#FFFFFF", kalin=True, pad=18, renk="#2B2B2B"):
    w = gen(t, boy, kalin) + 2 * pad; h = boy * 1.45
    return rect(x - w / 2, y - h / 2, w, h, dolgu, rx=h / 3, sw=3) + yazi(x, y + boy * 0.36, t, boy, kalin=kalin, renk=renk)
def numara(x, y, n, r=34, dolgu="#F7C948"):
    return circle(x, y, r, dolgu, sw=3) + yazi(x, y + r * 0.45, n, max(MIN, r * 1.3), kalin=True)
def balon(x, y, w, satirlar, kx, ky, boy=46, dolgu="#FFFFFF", ad=None, ad_renk="#8A4B10"):
    """Konuşma balonu; sol üst (x,y), genişlik w; kuyruk ucu (kx,ky)."""
    h = len(satirlar) * boy * 1.3 + boy * 0.8 + (boy * 1.25 if ad else 0)
    alt = y + h; cx = min(max(kx, x + 60), x + w - 60)
    o = rect(x, y, w, h, dolgu, rx=30, sw=3)
    o += f'<polygon points="{f(cx-24)},{f(alt-2)} {f(cx+24)},{f(alt-2)} {f(kx)},{f(ky)}" fill="{dolgu}" stroke="#3A3A3A" stroke-width="3" stroke-linejoin="round"/>'
    o += rect(cx - 22, alt - 7, 44, 10, dolgu, sw=0)
    yy = y + boy * 1.12
    if ad: o += yazi(x + 26, yy, ad, boy, "start", True, ad_renk); yy += boy * 1.25
    for s in satirlar: o += yazi(x + 26, yy, s, boy, "start"); yy += boy * 1.3
    return o
def balon_ust(x, y, w, satirlar, kx, ky, boy=46, dolgu="#FFFFFF", ad=None):
    """Kuyruğu yukarı bakan balon (kişinin altında)."""
    h = len(satirlar) * boy * 1.3 + boy * 0.8 + (boy * 1.25 if ad else 0)
    cx = min(max(kx, x + 60), x + w - 60)
    o = f'<polygon points="{f(cx-24)},{f(y+2)} {f(cx+24)},{f(y+2)} {f(kx)},{f(ky)}" fill="{dolgu}" stroke="#3A3A3A" stroke-width="3" stroke-linejoin="round"/>'
    o += rect(x, y, w, h, dolgu, rx=30, sw=3) + rect(cx - 22, y - 2, 44, 10, dolgu, sw=0)
    yy = y + boy * 1.12
    if ad: o += yazi(x + 26, yy, ad, boy, "start", True, "#8A4B10"); yy += boy * 1.25
    for s in satirlar: o += yazi(x + 26, yy, s, boy, "start"); yy += boy * 1.3
    return o
def ok(x1, y1, x2, y2, renk="#5E6670", k=8, uc=28):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - uc * math.cos(a), y2 - uc * math.sin(a)
    p1 = (bx + uc * .55 * math.sin(a), by - uc * .55 * math.cos(a)); p2 = (bx - uc * .55 * math.sin(a), by + uc * .55 * math.cos(a))
    return (f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(bx)}" y2="{f(by)}" stroke="{renk}" stroke-width="{k}" stroke-linecap="round"/>'
            f'<polygon points="{f(x2)},{f(y2)} {f(p1[0])},{f(p1[1])} {f(p2[0])},{f(p2[1])}" fill="{renk}"/>')
def tablo(x, y, sutun_w, satir_h, baslik, satirlar, boy=46, bas_renk="#15936B", zebra="#EAF6F1", hizala=None, ilk_kalin=False):
    o = ""; X = [x]
    for w in sutun_w: X.append(X[-1] + w)
    if baslik:
        o += rect(x, y, sum(sutun_w), satir_h, bas_renk, sw=3)
        for i, b in enumerate(baslik):
            o += yazi((X[i] + X[i + 1]) / 2, y + satir_h / 2 + boy * 0.36, b, boy, kalin=True, renk="#FFFFFF")
        y0 = y + satir_h
    else: y0 = y
    for r, row in enumerate(satirlar):
        yy = y0 + satir_h * r
        o += rect(x, yy, sum(sutun_w), satir_h, zebra if r % 2 else "#FFFFFF", sw=3)
        for i, c in enumerate(row):
            if callable(c): o += c((X[i] + X[i + 1]) / 2, yy + satir_h / 2); continue
            if hizala and hizala[i] == "start": o += yazi(X[i] + 20, yy + satir_h / 2 + boy * 0.36, c, boy, "start", kalin=(ilk_kalin and i == 0))
            else: o += yazi((X[i] + X[i + 1]) / 2, yy + satir_h / 2 + boy * 0.36, c, boy, kalin=(ilk_kalin and i == 0))
    alt = y0 + satir_h * len(satirlar)
    for xx in X[1:-1]: o += line(xx, y, xx, alt, sw=3)
    return o
def defter(x, y, w, satirlar, boy=46, baslik=None, renk="#FFFDF2", aralik=1.45):
    h = (len(satirlar) + (1 if baslik else 0)) * boy * aralik + boy * 1.1
    o = rect(x, y, w, h, renk, rx=12, sw=3)
    for i in range(8): o += circle(x + 30 + i * (w - 60) / 7, y, 10, "#BFC5CC", sw=2)
    yy = y + boy * 1.55
    if baslik: o += yazi(x + w / 2, yy, baslik, boy, kalin=True, renk="#34507A"); yy += boy * aralik
    for s in satirlar:
        o += line(x + 20, yy + boy * 0.35, x + w - 20, yy + boy * 0.35, sw=1.5, color="#A9C7E8")
        if isinstance(s, tuple): o += yazi(x + 28, yy, s[0], boy, "start", renk=s[1], kalin=True)
        else: o += yazi(x + 28, yy, s, boy, "start", renk="#24324A")
        yy += boy * aralik
    return o, y + h
def kart(x, y, w, h, baslik=None, dolgu="#FFFFFF", bas_renk="#2F6DB3", boy=46):
    o = rect(x, y, w, h, dolgu, rx=18, sw=3)
    if baslik:
        bh = boy * 1.6
        o += f'<path d="M{f(x)},{f(y+bh)} L{f(x)},{f(y+18)} Q{f(x)},{f(y)} {f(x+18)},{f(y)} L{f(x+w-18)},{f(y)} Q{f(x+w)},{f(y)} {f(x+w)},{f(y+18)} L{f(x+w)},{f(y+bh)} Z" fill="{bas_renk}" stroke="#3A3A3A" stroke-width="3"/>'
        o += yazi(x + w / 2, y + bh / 2 + boy * 0.36, baslik, boy, kalin=True, renk="#FFFFFF")
    return o
def masa(x, y, w, kal=26, ayak=260, renk="#E3C79B"):
    return rect(x + 30, y + kal, 22, ayak, "#8A5A35") + rect(x + w - 52, y + kal, 22, ayak, "#8A5A35") + rect(x, y, w, kal, renk, rx=6)
_ak = [0]
def arka(s, ad, W, H, sol=0, ust=0):
    _ak[0] += 1
    sc = max(W / D[ad]["w"], H / D[ad]["h"])
    s.ekle(f'<g><clipPath id="ak{_ak[0]}"><rect x="{sol}" y="{ust}" width="{W}" height="{H}"/></clipPath>'
           f'<g clip-path="url(#ak{_ak[0]})">' + parca(ad, sol + W / 2, ust + H, genislik=D[ad]["w"] * sc) + "</g></g>")
def solgun(s, x, y, w, h, op=0.55):
    s.ekle(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FFFFFF" opacity="{op}"/>')
def zemin(s, ap, W, H, op=0.55): arka(s, ap, W, H); solgun(s, 0, 0, W, H, op)
def cerceve(x, y, w, h, renk="#3A3A3A", sw=4): return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="16" fill="none" stroke="{renk}" stroke-width="{sw}"/>'
def kisi(ad, x, y, h, ayna=False): return parca(ad, x, y, yukseklik=h, ayna=ayna)
def pr(ad, x, y, h=None, w=None, ayna=False):
    return parca(ad, x, y, yukseklik=h, genislik=w, ayna=ayna)

# --- hava simgeleri (kodla) ---
def gunes_s(x, y, r=30):
    o = "".join(line(x + r * 1.25 * math.cos(a), y + r * 1.25 * math.sin(a), x + r * 1.7 * math.cos(a), y + r * 1.7 * math.sin(a), sw=5, color="#E9A400") for a in [i * math.pi / 4 for i in range(8)])
    return o + circle(x, y, r, "#F7C948", sw=3)
def bulut_s(x, y, r=26, renk="#E6ECF2"):
    return (circle(x - r, y + 4, r * 0.85, renk, sw=3) + circle(x + r * 0.9, y + 6, r * 0.8, renk, sw=3) + circle(x, y - r * 0.4, r, renk, sw=3)
            + rect(x - r * 1.6, y + 2, r * 3.2, r * 0.75, renk, rx=r * 0.35, sw=0))
def yagmur_s(x, y, r=26):
    o = bulut_s(x, y - 10, r, "#B8C4D0")
    for dx in (-r, 0, r): o += line(x + dx, y + r * 0.9, x + dx - 8, y + r * 1.7, sw=5, color="#4A7FC1")
    return o
def mikrop_daire(x, y, r, tur=("bakteri",), n=5, baslik=None, dolgu="#EAF6F1", olcek=0.42):
    """Büyütülmüş görüntü dairesi: içinde mikroskobik canlılar."""
    o = circle(x, y, r, dolgu, sw=5)
    pos = [(-.45, -.35), (.35, -.45), (0, .05), (-.4, .4), (.42, .35), (.05, -.7), (-.7, 0), (.7, -.05), (.1, .65), (-.2, -.15)]
    for i in range(n):
        a, b = pos[i % len(pos)]
        o += parca(tur[i % len(tur)], x + a * r, y + b * r, yukseklik=r * olcek, capa="merkez")
    if baslik: o += etiket(x, y + r + 40, baslik, 44)
    return o
def kaydet(s, out, kod):
    s.kaydet(os.path.join(out, kod), png_genislik=1600); print("✓", kod)
