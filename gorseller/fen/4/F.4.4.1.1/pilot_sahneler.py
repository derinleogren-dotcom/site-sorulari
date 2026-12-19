"""F.4.4.1.1 yeniden yazım görselleri (19.12.2026) — karma yol: kütüphane parçaları (karakter, arka plan, nesne)
+ kodla çizilen nesneler (limon, taş, sünger, zımpara, kâse, duyu organı simgeleri), tablolar, balonlar ve yazılar.
Çalıştır:  python3 -I pilot_sahneler.py [P01 P02 ...]
Çıktı: bu klasöre F.4.4.1.1_Pxx.png (1360 px, palet) + .svg. Bir görsel sette yalnız bir soruda kullanılır."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/vektor_cizim")
from vektorkit import Sahne, P
from vektorkit.kutuphane import parca, dizin
from vektorkit.core import rect, circle, ellipse, path, line, poly, f

OUT = os.path.dirname(os.path.abspath(__file__))
KOD = "F.4.4.1.1"
D = dizin()
FONT = "DejaVu Sans"
YB = 46  # temel yazı boyu (1600 birimlik tuvalde; 2400 px baskıda ≈ 69 px)

def esc(t): return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def yazi(x, y, t, boy=YB, anchor="middle", kalin=False, renk="#2B2B2B"):
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{FONT}" font-size="{f(boy)}" text-anchor="{anchor}" '
            f'font-weight="{"bold" if kalin else "normal"}" fill="{renk}">{esc(t)}</text>')
def tw(t, boy, kalin=False): return len(str(t)) * boy * (0.62 if kalin else 0.58)
def etiket(x, y, t, boy=YB, dolgu="#FFFFFF", kalin=True, pad=16, renk="#2B2B2B"):
    w = tw(t, boy, kalin) + 2 * pad; h = boy * 1.45
    return rect(x - w / 2, y - h / 2, w, h, dolgu, rx=h / 3, sw=2.5) + yazi(x, y + boy * 0.36, t, boy, kalin=kalin, renk=renk)
def numara(x, y, n, r=34, dolgu="#F7C948"):
    return circle(x, y, r, dolgu, sw=3) + yazi(x, y + r * 0.42, n, r * 1.2, kalin=True)
def balon_yazi(x, y, w, satirlar, kx, ky, boy=YB, dolgu="#FFFFFF", ad=None):
    h = len(satirlar) * boy * 1.3 + boy * 0.9 + (boy * 1.2 if ad else 0)
    cx = min(max(kx, x + 60), x + w - 60); alt = y + h
    o = rect(x, y, w, h, dolgu, rx=28, sw=3)
    o += f'<polygon points="{f(cx-22)},{f(alt-2)} {f(cx+22)},{f(alt-2)} {f(kx)},{f(ky)}" fill="{dolgu}" stroke="#3A3A3A" stroke-width="3" stroke-linejoin="round"/>'
    o += rect(cx - 20, alt - 6, 40, 9, dolgu, sw=0)
    yy = y + boy * 1.15
    if ad: o += yazi(x + 24, yy, ad, boy, "start", True, "#8A4B10"); yy += boy * 1.2
    for s in satirlar: o += yazi(x + 24, yy, s, boy, "start"); yy += boy * 1.3
    return o
def ok(x1, y1, x2, y2, renk="#5E6670", k=7, uc=26):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - uc * math.cos(a), y2 - uc * math.sin(a)
    p1 = (bx + uc * .55 * math.sin(a), by - uc * .55 * math.cos(a)); p2 = (bx - uc * .55 * math.sin(a), by + uc * .55 * math.cos(a))
    return (f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(bx)}" y2="{f(by)}" stroke="{renk}" stroke-width="{k}" stroke-linecap="round"/>'
            f'<polygon points="{f(x2)},{f(y2)} {f(p1[0])},{f(p1[1])} {f(p2[0])},{f(p2[1])}" fill="{renk}"/>')
def tablo(x, y, sutun_w, satir_h, baslik, satirlar, boy=YB, bas_renk="#15936B", zebra="#EAF6F1", hiza=None):
    o = ""; X = [x]
    for w in sutun_w: X.append(X[-1] + w)
    o += rect(x, y, sum(sutun_w), satir_h, bas_renk, sw=2.5)
    for i, b in enumerate(baslik):
        o += yazi((X[i] + X[i + 1]) / 2, y + satir_h / 2 + boy * 0.36, b, boy, kalin=True, renk="#FFFFFF")
    for r, row in enumerate(satirlar):
        yy = y + satir_h * (r + 1)
        o += rect(x, yy, sum(sutun_w), satir_h, zebra if r % 2 else "#FFFFFF", sw=2.5)
        for i, c in enumerate(row):
            if c == "✓": o += tik((X[i] + X[i + 1]) / 2, yy + satir_h / 2, satir_h * 0.3)
            elif c == "✗": o += carpi((X[i] + X[i + 1]) / 2, yy + satir_h / 2, satir_h * 0.24)
            elif hiza and hiza[i] == "sol": o += yazi(X[i] + 18, yy + satir_h / 2 + boy * 0.36, c, boy, "start")
            else: o += yazi((X[i] + X[i + 1]) / 2, yy + satir_h / 2 + boy * 0.36, c, boy)
    for xx in X[1:-1]: o += line(xx, y, xx, y + satir_h * (len(satirlar) + 1), sw=2.5)
    return o
def tik(x, y, r, renk="#1E8A4C"):
    return path(f"M{f(x-r)},{f(y)} L{f(x-r*0.3)},{f(y+r*0.7)} L{f(x+r)},{f(y-r*0.8)}", "none", sw=r * 0.32, extra=f'style="stroke:{renk}"')
def carpi(x, y, r, renk="#C8423B"):
    return (line(x - r, y - r, x + r, y + r, sw=r * 0.35, color=renk) + line(x - r, y + r, x + r, y - r, sw=r * 0.35, color=renk))
def defter(x, y, w, satirlar, boy=YB, baslik=None, renk="#FFFDF2"):
    h = (len(satirlar) + (1 if baslik else 0)) * boy * 1.5 + boy * 1.2
    o = rect(x, y, w, h, renk, rx=10, sw=3)
    for i in range(7): o += circle(x + 30 + i * (w - 60) / 6, y, 9, "#BFC5CC", sw=2)
    yy = y + boy * 1.6
    if baslik: o += yazi(x + w / 2, yy, baslik, boy, kalin=True, renk="#34507A"); yy += boy * 1.5
    for s in satirlar:
        o += line(x + 20, yy + boy * 0.35, x + w - 20, yy + boy * 0.35, sw=1.5, color="#A9C7E8")
        o += yazi(x + 28, yy, s, boy, "start", renk="#24324A"); yy += boy * 1.5
    return o
def kart(x, y, w, h, baslik=None, dolgu="#FFFFFF", bas_renk="#34507A", boy=YB):
    o = rect(x, y, w, h, dolgu, rx=18, sw=3)
    if baslik:
        o += rect(x, y, w, boy * 1.6, bas_renk, rx=18, sw=3) + rect(x + 2, y + boy * 0.9, w - 4, boy * 0.7, bas_renk, sw=0)
        o += yazi(x + w / 2, y + boy * 1.15, baslik, boy, kalin=True, renk="#FFFFFF")
    return o
def masa(x, y, w, kal=26, ayak=260, renk="#E3C79B"):
    return rect(x + 30, y + kal, 22, ayak, "#8A5A35") + rect(x + w - 52, y + kal, 22, ayak, "#8A5A35") + rect(x, y, w, kal, renk, rx=6)
def arka(s, ad, W, H, sol=0, ust=0):
    sc = max(W / D[ad]["w"], H / D[ad]["h"])
    s.ekle(f'<g><clipPath id="ak{sol}{ust}"><rect x="{sol}" y="{ust}" width="{W}" height="{H}"/></clipPath>'
           f'<g clip-path="url(#ak{sol}{ust})">' + parca(ad, sol + W / 2, ust + H, genislik=D[ad]["w"] * sc) + "</g></g>")
def solgun(s, x, y, w, h, op=0.55):
    s.ekle(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FFFFFF" opacity="{op}"/>')
def zemin(s, ap, W=1600, H=1000, op=0.55):
    arka(s, ap, W, H); solgun(s, 0, 0, W, H, op)
def panel_cerceve(x, y, w, h, renk="#3A3A3A"):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="14" fill="none" stroke="{renk}" stroke-width="4"/>'
def panel(s, x, y, w, h, dolgu, bas=None, bas_dolgu="#FBE38E"):
    s.ekle(rect(x, y, w, h, dolgu, rx=14, sw=0), panel_cerceve(x, y, w, h))
    if bas: s.ekle(etiket(x + w / 2, y + 52, bas, YB, dolgu=bas_dolgu))
def kisi(ad, x, y, h, ayna=False): return parca(ad, x, y, yukseklik=h, ayna=ayna)
def pr(ad, x, y, h=None, w=None, ayna=False): return parca(ad, x, y, yukseklik=h, genislik=w, ayna=ayna)
def ses_dalga(x, y, n=3, r0=24, adim=20, yon=1, renk="#4A7FC1", k=6):
    o = ""
    for i in range(n):
        r = r0 + i * adim
        a1, a2 = -40, 40
        x1 = x + yon * r * math.cos(math.radians(a1)); y1 = y + r * math.sin(math.radians(a1))
        x2 = x + yon * r * math.cos(math.radians(a2)); y2 = y + r * math.sin(math.radians(a2))
        o += f'<path d="M{f(x1)},{f(y1)} A{f(r)},{f(r)} 0 0 {1 if yon > 0 else 0} {f(x2)},{f(y2)}" fill="none" stroke="{renk}" stroke-width="{k}" stroke-linecap="round"/>'
    return o
def koku(x, y, n=3, h=90, renk="#8A6BB8", k=5):
    o = ""
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * 34
        o += f'<path d="M{f(xx)},{f(y)} q-16,-{f(h/4)} 0,-{f(h/2)} t0,-{f(h/2)}" fill="none" stroke="{renk}" stroke-width="{k}" stroke-linecap="round"/>'
    return o
def kirik_cizgi(x, y, r=30, renk="#C8423B"):
    return f'<path d="M{f(x-r)},{f(y-r)} l{f(r*0.6)},{f(r*0.7)} l{f(r*0.3)},{f(-r*0.4)} l{f(r*0.5)},{f(r*0.9)}" fill="none" stroke="{renk}" stroke-width="5"/>'

# ------------------------- kodla çizilen nesneler (alt-orta çapa: x, y) -------------------------
def limon(x, y, s=1.0):
    return (ellipse(x, y - 50 * s, 78 * s, 50 * s, "#F3DA3B", sw=3) + ellipse(x - 80 * s, y - 50 * s, 10 * s, 8 * s, "#F3DA3B", sw=3)
            + ellipse(x + 80 * s, y - 50 * s, 10 * s, 8 * s, "#F3DA3B", sw=3) + ellipse(x - 22 * s, y - 70 * s, 20 * s, 9 * s, "#FFF6B0", sw=0))
def tas(x, y, s=1.0, renk="#9AA3AD"):
    w, h = 150 * s, 95 * s
    pts = [(-.5, 0), (-.47, -.45), (-.3, -.85), (-.05, -1), (.22, -.9), (.42, -.62), (.5, -.25), (.46, 0)]
    d = "M" + " L".join(f"{f(x+a*w)},{f(y+b*h)}" for a, b in pts) + " Z"
    o = f'<path d="{d}" fill="{renk}" stroke="#3A3A3A" stroke-width="3" stroke-linejoin="round"/>'
    for a, b in [(-.25, -.5), (.1, -.7), (.25, -.35), (-.05, -.25)]: o += circle(x + a * w, y + b * h, 4 * s, "#6E767F", sw=0)
    return o
def sunger(x, y, s=1.0):
    w, h = 200 * s, 110 * s
    o = rect(x - w / 2, y - h, w, h, "#F3D34A", rx=14 * s, sw=3)
    for a, b, r in [(.2, .3, .07), (.5, .6, .09), (.78, .35, .06), (.35, .75, .05), (.7, .78, .05), (.12, .7, .04)]:
        o += ellipse(x - w / 2 + a * w, y - h + b * h, r * w, r * w * 0.8, "#D9B12E", sw=0)
    return o
def pamuk(x, y, s=1.0):
    o = ""
    for dx, dy, r in [(-45, -35, 38), (0, -55, 46), (45, -35, 38), (-20, -25, 34), (22, -22, 34)]:
        o += circle(x + dx * s, y + dy * s, r * s, "#FFFFFF", sw=2.5)
    return o
def zimpara(x, y, s=1.0):
    w, h = 190 * s, 120 * s
    o = rect(x - w / 2, y - h, w, h, "#C99B6A", rx=6, sw=3)
    for i in range(70):
        o += circle(x - w / 2 + 10 * s + (i * 37 % 100) / 100 * (w - 20 * s), y - h + 8 * s + (i * 61 % 100) / 100 * (h - 16 * s), 3.2 * s, "#8A5A35", sw=0)
    return o
def ayna(x, y, s=1.0):
    return (ellipse(x, y - 95 * s, 70 * s, 92 * s, "#B98E5A", sw=3) + ellipse(x, y - 95 * s, 56 * s, 78 * s, "#D6ECF5", sw=2.5)
            + path(f"M{f(x-30*s)},{f(y-140*s)} L{f(x-5*s)},{f(y-165*s)} M{f(x-35*s)},{f(y-110*s)} L{f(x+10*s)},{f(y-150*s)}", "none", sw=5 * s, extra='style="stroke:#FFFFFF"'))
def cam_bardak(x, y, s=1.0, su=True):
    w1, w2, h = 90 * s, 70 * s, 150 * s
    o = ""
    if su: o += poly([(x - w1 / 2 + 6 * s, y - h * 0.6), (x + w1 / 2 - 6 * s, y - h * 0.6), (x + w2 / 2 - 3 * s, y - 3 * s), (x - w2 / 2 + 3 * s, y - 3 * s)], "#BFDCEF", sw=0)
    o += f'<path d="M{f(x-w1/2)},{f(y-h)} L{f(x-w2/2)},{f(y)} L{f(x+w2/2)},{f(y)} L{f(x+w1/2)},{f(y-h)}" fill="#DDEFF7" fill-opacity="0.35" stroke="#3A3A3A" stroke-width="3" stroke-linejoin="round"/>'
    o += line(x - w1 / 2 + 14 * s, y - h + 16 * s, x - w2 / 2 + 12 * s, y - 20 * s, sw=5 * s, color="#FFFFFF")
    return o
def tabak(x, y, s=1.0, renk="#FFFFFF", desen="#4A7FC1"):
    return ellipse(x, y - 18 * s, 110 * s, 22 * s, renk, sw=3) + ellipse(x, y - 20 * s, 70 * s, 12 * s, "none", sw=2, extra=f'style="stroke:{desen}"')
def fincan(x, y, s=1.0, renk="#FFFFFF"):
    return (path(f"M{f(x+40*s)},{f(y-70*s)} q{f(40*s)},0 {f(30*s)},{f(30*s)} q{f(-8*s)},{f(14*s)} {f(-32*s)},{f(12*s)}", "none", sw=9 * s)
            + path(f"M{f(x-55*s)},{f(y-90*s)} L{f(x+55*s)},{f(y-90*s)} Q{f(x+50*s)},{f(y)} {f(x)},{f(y)} Q{f(x-50*s)},{f(y)} {f(x-55*s)},{f(y-90*s)} Z", renk, sw=3)
            + line(x - 40 * s, y - 60 * s, x + 40 * s, y - 60 * s, sw=4, color="#4A7FC1"))
def lastik(x, y, s=1.0, uzun=False, renk="#D9574F"):
    if uzun: return f'<ellipse cx="{f(x)}" cy="{f(y-20*s)}" rx="{f(150*s)}" ry="{f(16*s)}" fill="none" stroke="{renk}" stroke-width="{f(10*s)}"/>'
    return f'<ellipse cx="{f(x)}" cy="{f(y-40*s)}" rx="{f(60*s)}" ry="{f(36*s)}" fill="none" stroke="{renk}" stroke-width="{f(10*s)}"/>'
def yumak(x, y, s=1.0, renk="#C77DBA"):
    o = circle(x, y - 60 * s, 60 * s, renk, sw=3)
    for i in range(5): o += path(f"M{f(x-50*s)},{f(y-90*s+i*14*s)} Q{f(x)},{f(y-40*s+i*10*s)} {f(x+50*s)},{f(y-95*s+i*15*s)}", "none", sw=2, extra='style="stroke:#8E4C83"')
    return o
def cam_bilye(x, y, s=1.0, renk="#7FC4D8"):
    return circle(x, y - 34 * s, 34 * s, renk, sw=3) + circle(x - 11 * s, y - 46 * s, 9 * s, "#FFFFFF", sw=0) + path(f"M{f(x-20*s)},{f(y-30*s)} q{f(20*s)},{f(-14*s)} {f(40*s)},0", "none", sw=4, extra='style="stroke:#2F7F99"')
def ceviz(x, y, s=1.0):
    o = ellipse(x, y - 40 * s, 44 * s, 40 * s, "#B98E5A", sw=3) + line(x, y - 80 * s, x, y, sw=3)
    for i in range(4): o += path(f"M{f(x-36*s)},{f(y-60*s+i*12*s)} q{f(12*s)},{f(-8*s)} {f(24*s)},0 M{f(x+12*s)},{f(y-62*s+i*12*s)} q{f(12*s)},{f(8*s)} {f(24*s)},0", "none", sw=2)
    return o
def tenis_topu(x, y, s=1.0):
    return circle(x, y - 40 * s, 40 * s, "#D7E84A", sw=3) + path(f"M{f(x-38*s)},{f(y-55*s)} Q{f(x)},{f(y-30*s)} {f(x+38*s)},{f(y-55*s)} M{f(x-38*s)},{f(y-25*s)} Q{f(x)},{f(y-50*s)} {f(x+38*s)},{f(y-25*s)}", "none", sw=3, extra='style="stroke:#FFFFFF"')
def civi(x, y, s=1.0):
    return rect(x - 30 * s, y - 14 * s, 140 * s, 10 * s, "#9AA3AD", sw=2.5) + rect(x - 40 * s, y - 24 * s, 12 * s, 30 * s, "#7F8890", rx=3, sw=2.5) + poly([(x + 110 * s, y - 14 * s), (x + 130 * s, y - 9 * s), (x + 110 * s, y - 4 * s)], "#9AA3AD", sw=2.5)
def tahta_kup(x, y, s=1.0, renk="#D9A86A"):
    a = 90 * s
    return rect(x - a / 2, y - a, a, a, renk, rx=6, sw=3) + path(f"M{f(x-a/2+10)},{f(y-a+25*s)} q{f(30*s)},{f(10*s)} {f(70*s)},0 M{f(x-a/2+10)},{f(y-a+55*s)} q{f(30*s)},{f(-10*s)} {f(70*s)},0", "none", sw=2, extra='style="stroke:#A0703F"')
def kase(x, y, s=1.0, ic="#FFFFFF", toz=True):
    o = ""
    if toz:
        o += ellipse(x, y - 70 * s, 82 * s, 22 * s, ic, sw=2)
        for i in range(18): o += circle(x - 60 * s + (i * 41 % 100) / 100 * 120 * s, y - 74 * s + (i * 23 % 10) * 1.2 * s, 2.5 * s, "#CFD6DD", sw=0)
    o += path(f"M{f(x-95*s)},{f(y-70*s)} Q{f(x-90*s)},{f(y)} {f(x)},{f(y)} Q{f(x+90*s)},{f(y)} {f(x+95*s)},{f(y-70*s)} Z", "#8FB6D9", sw=3)
    return o
def kumas(x, y, s=1.0, renk="#8A3E6B", desen=None):
    w, h = 170 * s, 110 * s
    o = path(f"M{f(x-w/2)},{f(y-h)} q{f(w/4)},{f(-12*s)} {f(w/2)},0 t{f(w/2)},0 L{f(x+w/2)},{f(y)} q{f(-w/4)},{f(10*s)} {f(-w/2)},0 t{f(-w/2)},0 Z", renk, sw=3)
    if desen == "cizgi":
        for i in range(4): o += line(x - w / 2 + 8, y - h + 22 * s + i * 24 * s, x + w / 2 - 8, y - h + 22 * s + i * 24 * s, sw=3, color="#FFFFFF")
    return o
def tencere(x, y, s=1.0):
    return (rect(x - 90 * s, y - 110 * s, 180 * s, 110 * s, "#B8C2CC", rx=10 * s, sw=3) + rect(x - 100 * s, y - 118 * s, 200 * s, 16 * s, "#9AA3AD", rx=6, sw=3)
            + rect(x - 130 * s, y - 100 * s, 40 * s, 14 * s, "#5E6670", rx=6, sw=2.5) + rect(x + 90 * s, y - 100 * s, 40 * s, 14 * s, "#5E6670", rx=6, sw=2.5))
def kutu(x, y, s=1.0, renk="#C99B6A"):
    return rect(x - 90 * s, y - 100 * s, 180 * s, 100 * s, renk, rx=6, sw=3) + line(x - 90 * s, y - 60 * s, x + 90 * s, y - 60 * s, sw=2, color="#8A5A35")
def yastik(x, y, s=1.0, renk="#A7C8E8"):
    return path(f"M{f(x-110*s)},{f(y-80*s)} Q{f(x)},{f(y-100*s)} {f(x+110*s)},{f(y-80*s)} Q{f(x+125*s)},{f(y-40*s)} {f(x+110*s)},{f(y)} Q{f(x)},{f(y+10*s)} {f(x-110*s)},{f(y)} Q{f(x-125*s)},{f(y-40*s)} {f(x-110*s)},{f(y-80*s)} Z", renk, sw=3)
def kasik_t(x, y, s=1.0, aci=0):
    return (f'<g transform="rotate({aci},{f(x)},{f(y)})">' + rect(x - 8 * s, y - 150 * s, 16 * s, 120 * s, "#C99B6A", rx=6, sw=2.5)
            + ellipse(x, y - 25 * s, 24 * s, 32 * s, "#C99B6A", sw=2.5) + "</g>")
def sise(x, y, s=1.0, renk="#BFDCEF", etk=None, tipa=True):
    o = rect(x - 45 * s, y - 150 * s, 90 * s, 150 * s, "#EAF4F9", rx=14 * s, sw=3) + rect(x - 40 * s, y - 100 * s, 80 * s, 96 * s, renk, rx=10 * s, sw=0)
    o += rect(x - 18 * s, y - 195 * s, 36 * s, 48 * s, "#EAF4F9", rx=4, sw=3)
    if tipa: o += rect(x - 22 * s, y - 210 * s, 44 * s, 20 * s, "#8A5A35", rx=5, sw=2.5)
    if etk: o += rect(x - 36 * s, y - 92 * s, 72 * s, 56 * s, "#FFFFFF", rx=6, sw=2) + yazi(x, y - 50 * s, etk, 44 * s, kalin=True)
    return o
def tebesir(x, y, s=1.0):
    return rect(x - 70 * s, y - 26 * s, 140 * s, 26 * s, "#F4F4F0", rx=10 * s, sw=3)
def sabun_k(x, y, s=1.0):
    return rect(x - 70 * s, y - 50 * s, 140 * s, 50 * s, "#F5B7C9", rx=20 * s, sw=3)
def koli(x, y, w=380, h=260, renk="#D9B98C"):
    return (rect(x - w / 2, y - h, w, h, renk, rx=6, sw=3) + poly([(x - w / 2, y - h), (x - w / 2 - 40, y - h - 70), (x - 10, y - h - 70), (x, y - h)], "#C9A574", sw=3)
            + poly([(x + w / 2, y - h), (x + w / 2 + 40, y - h - 70), (x + 10, y - h - 70), (x, y - h)], "#C9A574", sw=3))

# ------------------------- duyu organı simgeleri (daire rozet içinde) -------------------------
def org_goz(x, y, r):
    return (path(f"M{f(x-r*0.75)},{f(y)} Q{f(x)},{f(y-r*0.75)} {f(x+r*0.75)},{f(y)} Q{f(x)},{f(y+r*0.75)} {f(x-r*0.75)},{f(y)} Z", "#FFFFFF", sw=3)
            + circle(x, y, r * 0.3, "#6E4A2C", sw=2) + circle(x, y, r * 0.14, "#2F2A28", sw=0) + circle(x - r * 0.08, y - r * 0.1, r * 0.05, "#FFFFFF", sw=0))
def org_kulak(x, y, r):
    return (path(f"M{f(x-r*0.25)},{f(y+r*0.6)} C{f(x-r*0.7)},{f(y+r*0.4)} {f(x-r*0.65)},{f(y-r*0.75)} {f(x)},{f(y-r*0.72)} C{f(x+r*0.6)},{f(y-r*0.7)} {f(x+r*0.55)},{f(y)} {f(x+r*0.15)},{f(y+r*0.2)} C{f(x-r*0.05)},{f(y+r*0.35)} {f(x+r*0.1)},{f(y+r*0.65)} {f(x-r*0.25)},{f(y+r*0.6)} Z", "#F1C6A0", sw=3)
            + path(f"M{f(x-r*0.25)},{f(y+r*0.1)} C{f(x-r*0.3)},{f(y-r*0.45)} {f(x+r*0.3)},{f(y-r*0.45)} {f(x+r*0.2)},{f(y-r*0.05)}", "none", sw=3))
def org_burun(x, y, r):
    return (path(f"M{f(x-r*0.1)},{f(y-r*0.7)} C{f(x+r*0.05)},{f(y-r*0.2)} {f(x+r*0.45)},{f(y+r*0.2)} {f(x+r*0.4)},{f(y+r*0.45)} C{f(x+r*0.3)},{f(y+r*0.62)} {f(x-r*0.3)},{f(y+r*0.62)} {f(x-r*0.4)},{f(y+r*0.42)}", "#F1C6A0", sw=3)
            + ellipse(x + r * 0.08, y + r * 0.45, r * 0.09, r * 0.05, "#3A3A3A", sw=0))
def org_dil(x, y, r):
    return (ellipse(x, y, r * 0.7, r * 0.42, "#B5413A", sw=3) + ellipse(x, y + r * 0.12, r * 0.4, r * 0.25, "#F08A8A", sw=2.5)
            + line(x, y + r * 0.0, x, y + r * 0.3, sw=2) + rect(x - r * 0.5, y - r * 0.4, r * 1.0, r * 0.16, "#FFFFFF", rx=4, sw=1.5))
def org_el(x, y, r): return parca("el_acik_on", x, y + r * 0.75, yukseklik=r * 1.5)
ORG = {"göz": org_goz, "kulak": org_kulak, "burun": org_burun, "dil": org_dil, "el": org_el, "deri": org_el}
def rozet(x, y, r, org, dolgu="#FFF3C4"):
    return circle(x, y, r, dolgu, sw=3) + ORG[org](x, y, r)

def kaydet(s, kod):
    yol = os.path.join(OUT, f"{KOD}_{kod}"); s.kaydet(yol, png_genislik=1360); print("✓", kod)

def grafik(kod, kategoriler, degerler, baslik, ybaslik, xbaslik=None, ymax=None, renk="#4A7FC1", boyut=(8, 5.2), yatay=False, adim=None):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=boyut, dpi=200)
    xs = range(len(kategoriler))
    renkler = renk if isinstance(renk, list) else [renk] * len(kategoriler)
    ax.bar(xs, degerler, 0.62, color=renkler, edgecolor="#3A3A3A", linewidth=1.5, zorder=3)
    ax.set_xticks(list(xs)); ax.set_xticklabels(kategoriler, fontsize=19)
    top = ymax or max(degerler) + 2; st = adim or (1 if top <= 10 else 2)
    ax.set_ylim(0, top); ax.set_yticks(range(0, top + 1, st)); ax.tick_params(axis="y", labelsize=18)
    ax.grid(axis="y", color="#D5DAE0", zorder=0); ax.set_axisbelow(True)
    ax.set_ylabel(ybaslik, fontsize=19); ax.set_title(baslik, fontsize=21, fontweight="bold", pad=12)
    if xbaslik: ax.set_xlabel(xbaslik, fontsize=19)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    fig.tight_layout(); yol = os.path.join(OUT, f"{KOD}_{kod}.png"); fig.savefig(yol, facecolor="white"); plt.close(fig)
    from PIL import Image
    im = Image.open(yol).convert("RGB"); w, h = im.size
    if w > 1360: im = im.resize((1360, round(h * 1360 / w)), Image.LANCZOS)
    im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(yol, optimize=True); print("✓", kod)

# ===================================== SAHNELER =====================================
def P01():  # okul bahçesi: zil arkada çalıyor, Ayşe sırtı dönük koşuyor
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_okul_bahce", op=0.35)
    s.ekle(rect(0, 120, 70, 520, "#E8D9C4", sw=3))
    s.ekle(pr("okul_zili", 150, 360, h=220), ses_dalga(250, 260, 4, 30, 26, 1, k=7))
    s.ekle(pr("futbol_topu", 560, 990, h=110))
    s.ekle(kisi("kerem_yan_kosan", 760, 990, 470), kisi("ayse_yan_kosan", 1150, 990, 520))
    s.ekle(balon_yazi(980, 40, 560, ["Zil çaldı!", "Hadi sınıfa gidelim."], 1200, 470, ad="Ayşe"))
    kaydet(s, "P01")

def P02():  # Ece'nin meyve gözlem tablosu
    W, H = 1600, 1100; s = Sahne(W, H); zemin(s, "ap_mutfak", 1600, 1100, op=0.62)
    s.ekle(rect(60, 330, 1480, 24, "#E3C79B", rx=6, sw=3))
    s.ekle(pr("muz", 260, 330, h=150), limon(560, 330, 1.2), pr("elma", 860, 330, h=170), pr("uzum", 1160, 330, h=200))
    s.ekle(kisi("ece_yan_duz", 1440, 600, 470, ayna=True) if False else "")
    s.ekle(etiket(260, 395, "muz"), etiket(560, 395, "limon"), etiket(860, 395, "elma"), etiket(1160, 395, "üzüm"))
    s.ekle(tablo(130, 470, [330, 520, 490], 104, ["Meyve", "Göz", "Dil"],
                 [["Muz", "sarı, uzun", "tatlı"], ["Limon", "sarı, yuvarlak", "ekşi"], ["Elma", "kırmızı", "tatlı"], ["Üzüm", "mor, küçük", "tatlı"]]))
    s.ekle(yazi(800, 70, "Ece'nin gözlem tablosu", 52, kalin=True, renk="#34507A"))
    kaydet(s, "P02")

def P03():  # lastik deneyi: çek - bırak
    W, H = 1600, 1000; s = Sahne(W, H)
    for k, (x0, bas, uz, not_) in enumerate([(20, "1. Çektim", True, "Lastik uzadı."), (820, "2. Bıraktım", False, "Eski hâline döndü.")]):
        panel(s, x0, 20, 760, 960, ["#F2F8FC", "#FDF6EA"][k], bas, ["#BFDCEF", "#FBE38E"][k])
        cx = x0 + 380
        s.ekle(rect(x0 + 30, 740, 700, 24, "#E3C79B", rx=6, sw=3), pr("cetvel", cx, 740, w=520))
        if uz:
            s.ekle(lastik(cx, 560, 1.6, uzun=True))
            s.ekle(pr("el_acik_on", cx - 270, 640, h=200), pr("el_acik_on", cx + 270, 640, h=200, ayna=True))
            s.ekle(ok(cx - 120, 650, cx - 240, 650), ok(cx + 120, 650, cx + 240, 650))
        else:
            s.ekle(lastik(cx, 600, 1.7))
        s.ekle(etiket(cx, 860, not_, YB, dolgu="#FFFFFF"))
    kaydet(s, "P03")

def P04():  # Yusuf'un pürüzlü / pürüzsüz sepetleri (1 hata)
    W, H = 1600, 1050; s = Sahne(W, H); zemin(s, "ap_sinif", 1600, 1050, op=0.6)
    s.ekle(yazi(800, 70, "Yusuf'un gruplaması", 52, kalin=True, renk="#34507A"))
    agac = lambda x, y, sc: (rect(x - 80 * sc, y - 120 * sc, 160 * sc, 120 * sc, "#8A5A35", rx=10, sw=3) + "".join(
        path(f"M{f(x-70*sc+i*28*sc)},{f(y-115*sc)} q{f(10*sc)},{f(55*sc)} 0,{f(110*sc)}", "none", sw=4, extra='style="stroke:#5A3A20"') for i in range(6)))
    for k, (x0, bas, ogeler) in enumerate([(40, "Pürüzlü", [("zımpara", zimpara), ("ceviz", ceviz), ("ağaç kabuğu", agac), ("ayna", ayna)]),
                                            (820, "Pürüzsüz", [("cam bilye", cam_bilye), ("tabak", tabak), ("cam bardak", lambda x, y, sc: cam_bardak(x, y, sc, su=False)), ("kaşık", lambda x, y, sc: pr("kasik", x, y, h=180))])]):
        s.ekle(rect(x0, 120, 740, 900, ["#F6EDE0", "#EAF3FA"][k], rx=18, sw=3), etiket(x0 + 370, 180, bas, 52, dolgu=["#F2C38B", "#BFDCEF"][k]))
        for j_, (ad, fn) in enumerate(ogeler):
            xx = x0 + 190 + (j_ % 2) * 360; yy = 500 + (j_ // 2) * 400
            s.ekle(fn(xx, yy, 1.3), etiket(xx, yy + 60, ad))
    kaydet(s, "P04")

def P05():  # sert-yumuşak tartışması
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", op=0.6)
    s.ekle(masa(420, 720, 760, ayak=280))
    s.ekle(tas(530, 720, 1.0), sunger(700, 720, 0.9), pamuk(880, 720, 1.0), tahta_kup(1060, 720, 1.0))
    s.ekle(etiket(530, 790, "taş", 40), etiket(700, 850, "sünger", 40), etiket(880, 790, "pamuk", 40), etiket(1060, 850, "tahta", 40))
    s.ekle(kisi("ece_yan_duz", 200, 1000, 480), kisi("kerem_on_duz", 1290, 1000, 480), kisi("ayse_yan_duz", 1480, 1000, 520, ayna=True))
    s.ekle(balon_yazi(20, 30, 500, ["Süngere bastırınca", "şekli değişti."], 210, 520, ad="Ece"))
    s.ekle(balon_yazi(560, 30, 440, ["Taş yumuşak", "bir maddedir."], 1280, 520, ad="Kerem"))
    s.ekle(balon_yazi(1060, 290, 520, ["Pamuk serttir."], 1470, 480, ad="Ayşe"))
    kaydet(s, "P05")

def P06():  # sert / pürüzlü işaret tablosu
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", op=0.75)
    s.ekle(yazi(800, 75, "Kerem'in dokunma tablosu", 52, kalin=True, renk="#34507A"))
    s.ekle(tablo(60, 120, [400, 260, 300, 260, 300], 140, ["Madde", "Sert", "Yumuşak", "Pürüzlü", "Pürüzsüz"],
                 [["Cam", "✓", "", "", "✓"], ["Ağaç kabuğu", "✓", "", "✓", ""], ["Pamuk", "", "✓", "", "✓"], ["Sünger", "", "✓", "✓", ""], ["Kadife", "", "✓", "", "✓"]], boy=44))
    kaydet(s, "P06")

def P07():  # etiketsiz şişe + dört yöntem kartı
    W, H = 1600, 1050; s = Sahne(W, H); zemin(s, "ap_lab", 1600, 1050, op=0.6)
    s.ekle(masa(40, 470, 560, ayak=0) if False else rect(40, 470, 560, 24, "#E3C79B", rx=6, sw=3))
    s.ekle(sise(200, 470, 1.3, "#E6D27A", etk="?", tipa=False), rect(310, 452, 60, 20, "#8A5A35", rx=5, sw=2.5))
    s.ekle(kisi("ayse_yan_duz", 470, 1045, 520, ayna=False))
    s.ekle(kisi("ogrt_k_yan_gosteren", 110, 1045, 560) if False else "")
    kartlar = [("1", ["Dilimin ucuyla", "tadına bakarım."]), ("2", ["Şişeyi burnuma", "dayayıp koklarım."]),
               ("3", ["Elimi sallayıp", "kokuyu kendime", "doğru getiririm."]), ("4", ["Avucuma döküp", "koklarım."])]
    for i, (n, satir) in enumerate(kartlar):
        x = 700 + (i % 2) * 450; y = 40 + (i // 2) * 500
        s.ekle(rect(x, y, 420, 460, "#FFFFFF", rx=20, sw=3), numara(x + 60, y + 60, n, 40))
        for j, t in enumerate(satir): s.ekle(yazi(x + 210, y + 190 + j * 64, t, 44))
    kaydet(s, "P07")

def P08():  # duyu panosu: karışık sıradaki numaralı organlar
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", op=0.55)
    s.ekle(rect(80, 60, 1440, 560, "#C99B6A", rx=20, sw=4), rect(110, 90, 1380, 500, "#F6EBD8", rx=12, sw=2))
    s.ekle(yazi(800, 165, "Duyu Organları Panosu", 56, kalin=True, renk="#34507A"))
    for i, o in enumerate(["burun", "el", "göz", "dil", "kulak"]):
        x = 260 + i * 270
        s.ekle(rozet(x, 360, 105, o), numara(x, 520, str(i + 1), 40))
    s.ekle(kumas(1050, 920, 1.3, "#8A3E6B"), etiket(1050, 965, "kadife kumaş", 40))
    s.ekle(kisi("kerem_yan_duz", 650, 1000, 370, ayna=True), kisi("ogrt_k_yan_gosteren", 1420, 1000, 560, ayna=True))
    kaydet(s, "P08")

def P09():  # bilmece kartı panoda
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", op=0.55)
    s.ekle(rect(330, 40, 1220, 700, "#FFFDF2", rx=20, sw=4))
    s.ekle(yazi(940, 125, "Ben kimim?", 60, kalin=True, renk="#C8423B"))
    for j, t in enumerate(["Rengim turuncudur.", "Kabuğum hafif pürüzlüdür.", "Kokum güzeldir.", "Tadım tatlı ve biraz ekşidir.", "Kabuğumu soyarak yersin."]):
        s.ekle(circle(410, 220 + j * 100, 12, "#F29E4C", sw=0), yazi(450, 236 + j * 100, t, 48, "start"))
    s.ekle(kisi("ayse_yan_gosteren" if "ayse_yan_gosteren" in D else "ayse_on_gosteren", 170, 1000, 540))
    s.ekle(kisi("kerem_arka", 1000, 1000, 260), kisi("ece_arka", 1300, 1000, 250))
    kaydet(s, "P09")

def P10():  # aynı kaşıkla vurma: ses çizgileri + gözlem kartı
    W, H = 1600, 1100; s = Sahne(W, H); zemin(s, "ap_mutfak", 1600, 1100, op=0.6)
    s.ekle(rect(40, 560, 1520, 24, "#E3C79B", rx=6, sw=3))
    for x, fn, ad, n in [(270, tencere, "metal tencere", 4), (800, kutu, "tahta kutu", 2), (1330, yastik, "yastık", 0)]:
        s.ekle(fn(x, 560, 1.2), kasik_t(x + 40, 400, 1.1, 30))
        if n: s.ekle(ses_dalga(x + 150, 450, n, 30, 22, 1, k=7), ses_dalga(x - 150, 450, n, 30, 22, -1, k=7))
        s.ekle(etiket(x, 630, ad))
    s.ekle(tablo(160, 700, [520, 760], 92, ["Vurulan madde", "Duyduğum ses"], [["metal tencere", "çok yüksek, çınlayan"], ["tahta kutu", "tok, alçak"], ["yastık", "neredeyse hiç"]], boy=44))
    s.ekle(rect(160, 976, 1280, 0, "none", sw=0))
    kaydet(s, "P10")

def P11():  # üç gözlem: cam bardak, yay, hamur
    W, H = 1600, 1000; s = Sahne(W, H)
    for k, (bas, renk) in enumerate([("1. Cam bardak", "#F2F8FC"), ("2. Yay", "#FDF6EA"), ("3. Oyun hamuru", "#F1F8EE")]):
        x0 = 20 + k * 527; panel(s, x0, 20, 507, 960, renk, bas, ["#BFDCEF", "#FBE38E", "#CFE8C4"][k]); cx = x0 + 253
        if k == 0:
            s.ekle(cam_bardak(cx, 330, 1.1), ok(cx, 360, cx, 480))
            for dx, dy, a in [(-90, 620, 20), (-20, 640, -30), (60, 615, 50), (110, 640, -10)]:
                s.ekle(f'<polygon points="{f(cx+dx)},{f(dy)} {f(cx+dx+40)},{f(dy-10)} {f(cx+dx+20)},{f(dy+18)}" fill="#DDEFF7" stroke="#3A3A3A" stroke-width="3" transform="rotate({a},{f(cx+dx)},{f(dy)})"/>')
            s.ekle(rect(x0 + 30, 650, 447, 16, "#C9CDD2", sw=2), etiket(cx, 760, "Yere düştü,", 42), etiket(cx, 840, "kırıldı.", 42))
        if k == 1:
            s.ekle(pr("yay", cx, 320, w=260), ok(cx, 360, cx, 470))
            s.ekle(f'<g transform="translate({f(cx)},{f(600)}) scale(1.55,1) translate({f(-cx)},{f(-600)})">' + pr("yay", cx, 640, w=290) + "</g>")
            s.ekle(etiket(cx, 760, "Çektim, uzadı;", 42), etiket(cx, 840, "bıraktım, döndü.", 42))
        if k == 2:
            s.ekle(circle(cx, 260, 70, "#E98BB0", sw=3), ok(cx, 350, cx, 460))
            s.ekle(path(f"M{f(cx-110)},{f(640)} Q{f(cx-100)},{f(560)} {f(cx-40)},{f(570)} Q{f(cx)},{f(600)} {f(cx+40)},{f(570)} Q{f(cx+100)},{f(560)} {f(cx+110)},{f(640)} Z", "#E98BB0", sw=3))
            s.ekle(pr("el_acik_on", cx + 10, 590, h=120) if False else "")
            s.ekle(etiket(cx, 760, "Bastırdım,", 42), etiket(cx, 840, "çukur kaldı.", 42))
    kaydet(s, "P11")

def P12():  # anne tezgâhı: tatlar
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_mutfak", op=0.45)
    s.ekle(rect(30, 640, 1540, 28, "#E3C79B", rx=6, sw=3))
    ogeler = [("bal", lambda x, y: pr("bal_kavanoz", x, y, h=190)), ("limon", lambda x, y: limon(x, y, 1.1)), ("şeker", lambda x, y: pr("kup_seker", x, y, h=150)),
              ("zeytin", lambda x, y: pr("zeytin", x, y, h=130)), ("çikolata", lambda x, y: pr("cikolata_kare", x, y, h=150)), ("turşu", lambda x, y: sise(x, y, 1.1, "#9CCB78", tipa=False)),
              ("kurabiye", lambda x, y: pr("kurabiye", x, y, h=150))]
    for i, (ad, fn) in enumerate(ogeler):
        x = 120 + i * 192
        s.ekle(fn(x, 640), etiket(x, 715 + (i % 2) * 70, ad, 42))
    s.ekle(kisi("anne_yan_gosteren", 1450, 1000, 760, ayna=True))
    s.ekle(balon_yazi(300, 60, 860, ["Tezgâhtaki yiyeceklerin tadını", "hatırlayalım mı?"], 1400, 300, ad="Anne"))
    kaydet(s, "P12")

def P13():  # Yusuf'un defteri (1 hatalı not)
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", op=0.6)
    s.ekle(defter(40, 90, 1170, ["1. Pamuğun yumuşaklığını elimle anladım.", "2. Çiçeğin kokusunu burnumla aldım.",
                                  "3. Limonun ekşi olduğunu bakarak anladım.", "4. Zilin sesini kulağımla duydum."], 46, baslik="Yusuf'un defteri"))
    s.ekle(pamuk(300, 900, 0.9), pr("vazo_cicekli", 560, 960, h=200), limon(800, 950, 1.0), pr("okul_zili", 1050, 960, h=170))
    s.ekle(kisi("yusuf_yan_duz", 1420, 1000, 560, ayna=True))
    kaydet(s, "P13")

def P14(): grafik("P14", ["Dokunarak", "Koklayarak", "Dinleyerek"], [4, 9, 0], "Portakalı doğru tanıyan öğrenci sayısı",
                  "Öğrenci sayısı", ymax=10, renk=["#F29E4C", "#8A6BB8", "#4A7FC1"])

def P15():  # Ayşe'nin ses düzeneği: farklı vurucular
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_mutfak", op=0.6)
    s.ekle(rect(30, 600, 1300, 26, "#E3C79B", rx=6, sw=3))
    s.ekle(yazi(680, 70, "Ayşe'nin vurucuları", 50, kalin=True, renk="#34507A"))
    vurc = {"tahta kaşık": kasik_t(0, 0, 1.0, 0), "metal kaşık": pr("kasik", 0, 0, h=170), "kalem": pr("kalem", 0, 0, h=170)}
    for x, fn, ad, vur in [(220, tencere, "metal tencere", "tahta kaşık"), (650, kutu, "tahta kutu", "metal kaşık"), (1080, lambda x_, y_, s_: kase(x_, y_, s_ * 1.2, toz=False), "plastik kâse", "kalem")]:
        s.ekle(fn(x, 600, 1.2), etiket(x, 670, ad))
        s.ekle(f'<g transform="translate({x},{300})">' + vurc[vur] + "</g>", etiket(x, 345, vur, 44, dolgu="#FFF3C4"), ok(x, 385, x, 450))
    s.ekle(kisi("ayse_yan_duz", 1460, 1000, 560, ayna=True))
    s.ekle(rect(80, 760, 1200, 200, "#FFFFFF", rx=16, sw=3), yazi(680, 845, "Ayşe her maddeye bir kez vurup", 44), yazi(680, 910, "çıkan sesleri karşılaştıracak.", 44))
    kaydet(s, "P15")

def P16():  # dokunma kutusu
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", op=0.55)
    s.ekle(masa(300, 700, 700, ayak=270))
    s.ekle(rect(400, 380, 460, 320, "#4A7FC1", rx=10, sw=4), ellipse(700, 590, 90, 70, "#2B2B2B", sw=3))
    s.ekle(rect(430, 420, 320, 80, "#FFFFFF", rx=12, sw=2.5), yazi(590, 476, "Gizli kutu", 46, kalin=True))
    s.ekle(kisi("kerem_yan_kapi_calan", 980, 1000, 560, ayna=True))
    s.ekle(path("M885,555 L770,585", "none", sw=34, extra='style="stroke:#F1C6A0;stroke-linecap:round"'), ellipse(700, 590, 90, 70, "#2B2B2B", sw=3))
    s.ekle(balon_yazi(980, 40, 580, ["İçindeki şey pürüzlü", "ve sert!"], 1080, 430, ad="Kerem"))
    s.ekle(kisi("ece_yan_duz", 170, 1000, 500))
    kaydet(s, "P16")

def P17():  # Ece'nin bal kartı
    W, H = 1600, 900; s = Sahne(W, H); zemin(s, "ap_mutfak", 1600, 900, op=0.6)
    s.ekle(kart(40, 40, 1100, 820, "Ece'nin gözlem kartı: BAL", dolgu="#FFFDF2", boy=50))
    for j, (o, t) in enumerate([("göz", "Rengi sarımsı turuncu."), ("burun", "Tatlı tatlı kokuyor."), ("dil", "Tadı tatlı."), ("kulak", "Ses çıkarmıyor.")]):
        y = 220 + j * 195
        s.ekle(rozet(150, y, 75, o), yazi(260, y + 18, t, 50, "start"))
    s.ekle(pr("bal_kavanoz", 1330, 720, h=280), rect(1180, 720, 400, 22, "#E3C79B", rx=6, sw=3))
    s.ekle(kisi("ece_yan_duz", 1400, 1045, 300, ayna=True) if False else "")
    kaydet(s, "P17")

def P18():  # şeker - tuz kâseleri
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_mutfak", op=0.5)
    s.ekle(masa(440, 700, 640, ayak=300))
    s.ekle(kase(620, 700, 1.1), kase(900, 700, 1.1), numara(620, 760, "1"), numara(900, 760, "2"))
    s.ekle(kisi("nine_yan_oturan", 230, 1000, 560))
    s.ekle(kisi("kerem_yan_duz", 1200, 1000, 470, ayna=True), kisi("ece_yan_duz", 1450, 1000, 450, ayna=True))
    s.ekle(balon_yazi(20, 20, 470, ["İkisi de mutfaktan,", "yenebilir."], 200, 480, ad="Nine"))
    s.ekle(balon_yazi(510, 20, 560, ["Bakarak hangisinin", "tuz olduğunu bulurum."], 1190, 530, ad="Kerem"))
    s.ekle(balon_yazi(1090, 260, 500, ["Ninemin izniyle", "azıcık tadalım."], 1440, 550, ad="Ece"))
    kaydet(s, "P18")

def kup_c(x, y, a, renk): return rect(x - a / 2, y - a, a, a, renk, rx=6, sw=3) + rect(x - a / 2 + 8, y - a + 8, a * 0.25, a * 0.25, "#FFFFFF", rx=3, sw=0, extra='opacity="0.5"')
def kure_c(x, y, r, renk): return circle(x, y - r, r, renk, sw=3) + circle(x - r * 0.35, y - r * 1.35, r * 0.22, "#FFFFFF", sw=0, extra='opacity="0.55"')
def sil_c(x, y, w, h, renk):
    return rect(x - w / 2, y - h, w, h, renk, sw=3) + ellipse(x, y - h, w / 2, w * 0.18, renk, sw=3) + ellipse(x, y - h, w / 2 - 8, w * 0.12, "#FFFFFF", sw=0, extra='opacity="0.3"')
def P19():  # renge göre gruplanmış kutular (etiketsiz)
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", op=0.6)
    renk = ["#D9574F", "#4A7FC1", "#F7C948"]
    for k in range(3):
        x0 = 60 + k * 500
        s.ekle(rect(x0, 300, 460, 330, "#D9B98C", rx=10, sw=4), rect(x0 + 20, 320, 420, 290, "#F3E6CF", rx=6, sw=2), numara(x0 + 230, 680, f"{k+1}", 40))
        c = renk[k]; b = 560
        s.ekle(kup_c(x0 + 100, b, 100, c), kure_c(x0 + 230, b, 55, c), sil_c(x0 + 360, b, 90, 150, c))
        s.ekle(kure_c(x0 + 160, b - 120, 40, c) if k == 1 else kup_c(x0 + 300, b - 160, 70, c) if k == 0 else sil_c(x0 + 170, b - 110, 60, 90, c))
    s.ekle(yazi(800, 90, "Ayşe'nin gruplaması", 56, kalin=True, renk="#34507A"))
    s.ekle(kisi("ayse_yan_duz", 800, 1000, 290) if False else "")
    s.ekle(rect(200, 780, 1200, 150, "#FFFFFF", rx=16, sw=3), yazi(800, 875, "Ayşe 12 cismi üç kutuya ayırdı.", 48))
    kaydet(s, "P19")

def P20():  # A ve B tepsileri: sert / yumuşak
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", op=0.6)
    for k, (x0, ad, ogeler) in enumerate([(40, "A tepsisi", [("taş", tas), ("çivi", civi), ("tahta küp", tahta_kup), ("cam bilye", cam_bilye)]),
                                           (820, "B tepsisi", [("pamuk", pamuk), ("sünger", sunger), ("yün yumak", yumak), ("pelüş ayı", lambda x, y, sc: pr("oyuncak_ayi", x, y, h=190))])]):
        s.ekle(rect(x0, 160, 740, 700, "#E6E8EB", rx=40, sw=4), rect(x0 + 25, 185, 690, 650, "#F7F8F9", rx=30, sw=2))
        s.ekle(etiket(x0 + 370, 110, ad, 52, dolgu=["#FBE38E", "#BFDCEF"][k]))
        for j, (a, fn) in enumerate(ogeler):
            xx = x0 + 190 + (j % 2) * 360; yy = 440 + (j // 2) * 310
            s.ekle(fn(xx - (60 if fn is civi else 0), yy, 1.45), etiket(xx, yy + 55, a, 44))
    s.ekle(kisi("yusuf_on_duz", 800, 1000, 220) if False else "")
    s.ekle(yazi(800, 950, "Yusuf maddeleri iki tepsiye ayırdı.", 50, kalin=True, renk="#34507A"))
    kaydet(s, "P20")

def P21():  # 4 kart: nesne + duyu organı + özellik (1 hatalı)
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", op=0.7)
    kartlar = [("radyo", lambda x, y: pr("radyo", x, y, h=170), "kulak", "sesi"), ("çiçek", lambda x, y: pr("vazo_cicekli", x, y, h=200), "burun", "kokusu"),
               ("limon", lambda x, y: limon(x, y, 1.3), "göz", "ekşi tadı"), ("kedi", lambda x, y: pr("kedi", x, y, h=180), "el", "yumuşak tüyü")]
    for i, (ad, fn, org, oz) in enumerate(kartlar):
        x = 30 + i * 390
        s.ekle(rect(x, 60, 360, 880, "#FFFFFF", rx=22, sw=3), numara(x + 50, 110, str(i + 1), 38))
        s.ekle(fn(x + 180, 360), etiket(x + 180, 430, ad))
        s.ekle(rozet(x + 180, 600, 85, org), yazi(x + 180, 740, org.capitalize() if org != "el" else "El", 48, kalin=True, renk="#34507A"))
        s.ekle(rect(x + 12, 790, 336, 110, "#FFF3C4", rx=14, sw=2.5), yazi(x + 180, 860, oz, 44 if len(oz) < 11 else 42, kalin=True))
    kaydet(s, "P21")

def P22():  # cam ve plastik bardak düşme gözlemi
    W, H = 1600, 1000; s = Sahne(W, H)
    for k, (x0, bas, kir) in enumerate([(20, "Cam bardak", True), (820, "Plastik bardak", False)]):
        panel(s, x0, 20, 760, 960, ["#F2F8FC", "#FDF6EA"][k], bas, ["#BFDCEF", "#FBE38E"][k]); cx = x0 + 380
        s.ekle(rect(x0 + 30, 760, 700, 30, "#C9CDD2", sw=3))
        if kir:
            s.ekle(f'<g transform="rotate(25,{f(cx-80)},{f(300)})">' + cam_bardak(cx - 80, 330, 1.2, su=False) + "</g>", ok(cx - 40, 380, cx + 20, 600))
            for dx, a in [(-60, 20), (10, -30), (80, 50), (140, -10), (-120, 70)]:
                s.ekle(f'<polygon points="{f(cx+dx)},{f(750)} {f(cx+dx+46)},{f(740)} {f(cx+dx+22)},{f(720)}" fill="#DDEFF7" stroke="#3A3A3A" stroke-width="3" transform="rotate({a},{f(cx+dx+20)},{f(740)})"/>')
            s.ekle(etiket(cx, 870, "Yere düştü, kırıldı."))
        else:
            pl = lambda x, y: (f'<path d="M{f(x-50)},{f(y-150)} L{f(x-38)},{f(y)} L{f(x+38)},{f(y)} L{f(x+50)},{f(y-150)} Z" fill="#F29E4C" stroke="#3A3A3A" stroke-width="3"/>')
            s.ekle(f'<g transform="rotate(25,{f(cx-80)},{f(300)})">' + pl(cx - 80, 330) + "</g>", ok(cx - 40, 380, cx + 20, 580))
            s.ekle(f'<g transform="rotate(80,{f(cx+60)},{f(700)})">' + pl(cx + 60, 760) + "</g>")
            s.ekle(etiket(cx, 870, "Yere düştü, sağlam kaldı."))
    kaydet(s, "P22")

def P23():  # duyu çizelgesi (✓)
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", op=0.75)
    s.ekle(yazi(800, 75, "Ayşe'nin inceleme çizelgesi", 54, kalin=True, renk="#34507A"))
    s.ekle(tablo(60, 125, [360, 236, 236, 236, 236, 176], 150, ["Madde", "Göz", "Kulak", "Burun", "Dil", "El"],
                 [["Limon", "✓", "", "✓", "✓", "✓"], ["Zil", "✓", "✓", "", "", "✓"], ["Pamuk", "✓", "", "", "", "✓"], ["Çiçek", "✓", "", "✓", "", ""]], boy=48))
    kaydet(s, "P23")

def P24():  # hamur ve lastik top: sık / bırak
    W, H = 1600, 1050; s = Sahne(W, H)
    s.ekle(etiket(690, 50, "Sıktım", 50, dolgu="#BFDCEF"), etiket(1280, 50, "Bıraktım", 50, dolgu="#FBE38E"))
    for r, (ad, renk, x_) in enumerate([("oyun hamuru", "#E98BB0", 0), ("lastik top", "#4A7FC1", 1)]):
        y0 = 100 + r * 470
        s.ekle(rect(20, y0, 1560, 440, ["#F2F8FC", "#F1F8EE"][r], rx=14, sw=0), panel_cerceve(20, y0, 1560, 440))
        s.ekle(etiket(210, y0 + 220, ad, 44, dolgu="#FFFFFF"))
        yb = y0 + 350
        ezik = path(f"M{f(330)},{f(yb)} Q{f(340)},{f(yb-170)} {f(400)},{f(yb-150)} Q{f(440)},{f(yb-100)} {f(480)},{f(yb-150)} Q{f(540)},{f(yb-170)} {f(550)},{f(yb)} Z", renk, sw=3)
        s.ekle(f'<g transform="translate(250,0)">' + ezik + "</g>", pr("el_acik_on", 690, yb - 140, h=160))
        s.ekle(ok(900, y0 + 240, 1030, y0 + 240))
        if r == 0: s.ekle(f'<g transform="translate(840,0)">' + ezik + "</g>")
        else: s.ekle(circle(1280, yb - 110, 110, renk, sw=3), circle(1240, yb - 160, 22, "#FFFFFF", sw=0, extra='opacity="0.5"'))
    kaydet(s, "P24")

def P25():  # duyu oyunu sonuç tablosu
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", op=0.72)
    s.ekle(yazi(800, 75, "Gözü bağlı tanıma oyunu", 56, kalin=True, renk="#34507A"))
    s.ekle(tablo(40, 120, [250, 470, 270, 270, 260], 140, ["Öğrenci", "Kullandığı organ", "Zil", "Pamuk", "Limon"],
                 [["Ece", "yalnız kulak", "✓", "✗", "✗"], ["Kerem", "yalnız el", "✓", "✓", "✗"], ["Ayşe", "yalnız burun", "✗", "✗", "✓"]], boy=46))
    s.ekle(tik(470, 840, 30), yazi(520, 855, "tanıdı", 46, "start"), carpi(900, 840, 26), yazi(950, 855, "tanıyamadı", 46, "start"))
    kaydet(s, "P25")

def P26():  # zımpara ve cam: el gezdirme
    W, H = 1600, 1000; s = Sahne(W, H)
    for k, (x0, bas) in enumerate([(20, "Zımpara kâğıdı"), (820, "Pencere camı")]):
        panel(s, x0, 20, 760, 840, ["#FDF6EA", "#F2F8FC"][k], bas, ["#F2C38B", "#BFDCEF"][k]); cx = x0 + 380
        if k == 0: s.ekle(zimpara(cx, 700, 3.0))
        else:
            s.ekle(rect(cx - 290, 340, 580, 360, "#DDEFF7", rx=6, sw=4), line(cx - 200, 400, cx - 100, 380, sw=8, color="#FFFFFF"), line(cx - 220, 460, cx - 60, 420, sw=8, color="#FFFFFF"))
        s.ekle(pr("el_acik_on", cx + 40, 660, h=230), ok(cx - 170, 720, cx + 170, 720, k=6))
        s.ekle(kisi("kerem_yan_duz", cx - 270, 980, 260) if False else "")
    s.ekle(yazi(800, 945, "Kerem iki yüzeye de elini gezdirdi.", 50, kalin=True, renk="#34507A"))
    kaydet(s, "P26")

def P27():  # bilim şenliği panosu: organ - özellik (bir ? kutusu)
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_okul_bahce", op=0.5)
    s.ekle(rect(250, 30, 1100, 870, "#3E7C5A", rx=20, sw=4), rect(280, 60, 1040, 810, "#FFFDF2", rx=12, sw=2))
    s.ekle(yazi(800, 140, "Hangi organ, hangi özellik?", 54, kalin=True, renk="#34507A"))
    for j, (o, ad, oz) in enumerate([("burun", "Burun", "koku"), ("dil", "Dil", "tat"), ("göz", "Göz", "renk ve biçim"), ("kulak", "Kulak", None)]):
        y = 260 + j * 165
        s.ekle(rozet(380, y, 65, o), yazi(470, y + 17, ad, 50, "start", kalin=True), ok(700, y, 820, y))
        if oz: s.ekle(yazi(850, y + 17, oz, 50, "start"))
        else: s.ekle(rect(850, y - 45, 300, 90, "#FFF3C4", rx=12, sw=3), yazi(1000, y + 20, "?", 60, kalin=True, renk="#C8423B"))
    s.ekle(kisi("ece_yan_duz", 120, 1000, 460), kisi("yusuf_yan_duz", 1480, 1000, 480, ayna=True))
    kaydet(s, "P27")

def P28():  # taşınma kolileri
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_salon", op=0.55)
    for k, (x, ad, dolgu) in enumerate([(430, "KIRILACAK EŞYA", "#F7C6C2"), (1060, "DİĞER EŞYALAR", "#CFE8C4")]):
        s.ekle(koli(x, 860, 460, 300), rect(x - 215, 650, 430, 80, dolgu, rx=8, sw=2.5), yazi(x, 705, ad, 40, kalin=True))
    s.ekle(cam_bardak(300, 560, 1.1, su=False), pr("vazo_cicekli", 420, 560, h=190), tabak(540, 560, 0.8))
    s.ekle(etiket(300, 620, "bardak", 40) if False else "")
    s.ekle(yastik(960, 560, 0.8), pr("oyuncak_ayi", 1140, 560, h=160))
    s.ekle(etiket(430, 940, "cam bardak, vazo, tabak", 44), etiket(1060, 940, "yastık, pelüş ayı", 44))
    s.ekle(kisi("anne_yan_gosteren", 1460, 1000, 760, ayna=True))
    kaydet(s, "P28")

def P29():  # Kerem'in esnek / kırılgan kutuları (1 hata)
    W, H = 1600, 1050; s = Sahne(W, H); zemin(s, "ap_salon", 1600, 1050, op=0.6)
    s.ekle(yazi(800, 70, "Kerem'in kutuları", 54, kalin=True, renk="#34507A"))
    for k, (x0, bas, ogeler) in enumerate([(40, "Esnek", [("lastik", lambda x, y, sc: lastik(x, y, sc)), ("yay", lambda x, y, sc: pr("yay", x, y, w=230)), ("balon", lambda x, y, sc: pr("balon", x, y, h=200)), ("fincan", fincan)]),
                                            (820, "Kırılgan", [("cam bardak", lambda x, y, sc: cam_bardak(x, y, sc)), ("ayna", ayna), ("tabak", tabak), ("vazo", lambda x, y, sc: pr("vazo_cicekli", x, y, h=200))])]):
        s.ekle(rect(x0, 120, 740, 900, ["#EEF6E8", "#FBEDEA"][k], rx=18, sw=3), etiket(x0 + 370, 180, bas, 52, dolgu=["#CFE8C4", "#F7C6C2"][k]))
        for j_, (ad, fn) in enumerate(ogeler):
            xx = x0 + 190 + (j_ % 2) * 360; yy = 520 + (j_ // 2) * 400
            s.ekle(fn(xx, yy, 1.3), etiket(xx, yy + 60, ad))
    kaydet(s, "P29")

def P30(): grafik("P30", ["Göz", "Kulak", "Burun", "Dil", "Deri"], [3, 0, 15, 4, 2], "Kahveyi tanırken en çok kullanılan organ",
                  "Öğrenci sayısı", ymax=16, renk="#8A5A35", adim=2)

def P31():  # Kerem'in odası: etiketli eşyalar
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_yatak_oda", op=0.5)
    s.ekle(rect(40, 520, 1520, 24, "#E3C79B", rx=6, sw=3))
    og = [("lastik top", lambda x, y: pr("top_oyuncak", x, y, h=150)), ("balon", lambda x, y: pr("balon", x, y, h=230)), ("yay", lambda x, y: pr("yay", x, y, w=200)),
          ("cam vazo", lambda x, y: pr("vazo_cicekli", x, y, h=220)), ("fincan", lambda x, y: fincan(x, y, 1.2)), ("tahta küp", lambda x, y: tahta_kup(x, y, 1.2))]
    for i, (ad, fn) in enumerate(og):
        x = 160 + i * 256
        s.ekle(fn(x, 520), etiket(x, 590 + (i % 2) * 70, ad, 42))
    s.ekle(kisi("kerem_yan_duz", 300, 1000, 300) if False else "")
    s.ekle(rect(260, 760, 1080, 200, "#FFFFFF", rx=16, sw=3), yazi(800, 845, "Kerem rafındaki eşyaları", 46), yazi(800, 915, "çekip bükerek inceleyecek.", 46))
    kaydet(s, "P31")

def kaydirak(x, y, s=1.0):
    return (rect(x + 150 * s, y - 330 * s, 18 * s, 330 * s, "#5E6670", sw=2.5) + rect(x + 250 * s, y - 330 * s, 18 * s, 330 * s, "#5E6670", sw=2.5)
            + "".join(line(x + 150 * s, y - 60 * s - i * 60 * s, x + 268 * s, y - 60 * s - i * 60 * s, sw=6, color="#5E6670") for i in range(5))
            + poly([(x + 150 * s, y - 330 * s), (x - 250 * s, y - 20 * s), (x - 210 * s, y), (x + 170 * s, y - 300 * s)], "#D9574F", sw=3))
def P32():  # park: kaydırak ve ağaç
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_park", op=0.4)
    s.ekle(kaydirak(700, 900, 1.3))
    s.ekle(rect(1230, 380, 110, 520, "#8A5A35", sw=3), circle(1285, 330, 190, "#6BAA5A", sw=3))
    for i in range(6): s.ekle(path(f"M{1245+i*16},{400} q12,250 0,490", "none", sw=4, extra='style="stroke:#5A3A20"'))
    s.ekle(kisi("yusuf_yan_duz", 120, 1000, 450), kisi("ayse_yan_duz", 1490, 1000, 470, ayna=True))
    s.ekle(balon_yazi(20, 20, 600, ["Kaydırağın yüzeyi", "pürüzsüz, takılmıyorum."], 140, 530, ad="Yusuf"))
    s.ekle(balon_yazi(980, 20, 600, ["Ağacın kabuğu da", "pürüzsüz."], 1480, 520, ad="Ayşe"))
    kaydet(s, "P32")

def P33():  # tırnakla çizme deneyi tablosu
    W, H = 1600, 1050; s = Sahne(W, H); zemin(s, "ap_lab", 1600, 1050, op=0.65)
    s.ekle(rect(40, 340, 1520, 24, "#E3C79B", rx=6, sw=3))
    for x, fn, ad in [(230, tebesir, "tebeşir"), (620, sabun_k, "sabun"), (1000, lambda x, y, sc: cam_bardak(x, y, sc, su=False), "cam"), (1380, lambda x, y, sc: pr("mum", x, y, h=200), "mum")]:
        s.ekle(fn(x, 340, 1.6), etiket(x, 405, ad))
    s.ekle(yazi(800, 70, "Ece maddeleri tırnağıyla çizdi.", 50, kalin=True, renk="#34507A"))
    s.ekle(tablo(200, 480, [460, 740], 105, ["Madde", "Kalan iz"], [["tebeşir", "hafif iz"], ["sabun", "derin iz"], ["cam", "iz yok"], ["mum", "derin iz"]], boy=48))
    kaydet(s, "P33")

def P34():  # pazar tezgâhı + Kerem'in not kartı
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_market", op=0.5)
    s.ekle(rect(30, 560, 900, 30, "#C99B6A", rx=6, sw=3), rect(60, 590, 40, 380, "#8A5A35", sw=3), rect(860, 590, 40, 380, "#8A5A35", sw=3))
    for x, ad in [(110, "muz"), (280, "uzum"), (440, "portakal"), (600, "elma")]: s.ekle(pr(ad, x, 560, h=150 if ad != "uzum" else 180))
    s.ekle(pr("sepet", 790, 560, h=200), rect(700, 430, 180, 70, "#F3E6CF", rx=30, sw=2.5), yazi(790, 485, "?", 60, kalin=True, renk="#C8423B"))
    s.ekle(defter(960, 60, 620, ["Kabuğu dikenli,", "pürüzlü.", "Tepesinde sert", "yapraklar var.", "Kokusu tatlı."], 46, baslik="Kerem'in notu"))
    s.ekle(kisi("esnaf_yan_duz", 300, 1000, 330) if False else "")
    s.ekle(kisi("kerem_yan_duz", 1270, 1000, 430, ayna=True))
    kaydet(s, "P34")

def P35():  # duyu istasyonları
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", op=0.55)
    ist = [("zil", lambda x, y: pr("okul_zili", x, y, h=170), "kulak"), ("limon", lambda x, y: limon(x, y, 1.2), "dil"),
           ("kadife", lambda x, y: kumas(x, y, 1.1, "#8A3E6B"), "el"), ("çiçek", lambda x, y: pr("vazo_cicekli", x, y, h=200), "burun")]
    for i, (ad, fn, org) in enumerate(ist):
        x = 210 + i * 395
        s.ekle(rect(x - 180, 60, 360, 640, "#FFFFFF", rx=20, sw=3), etiket(x, 115, f"{i+1}. istasyon", 44, dolgu="#FBE38E"))
        s.ekle(fn(x, 350), etiket(x, 410, ad), rozet(x, 560, 85, org))
    s.ekle(rect(0, 700, 1600, 24, "#E3C79B", sw=3))
    s.ekle(kisi("ogrt_k_yan_gosteren", 130, 1000, 290) if False else "")
    s.ekle(rect(100, 770, 1400, 180, "#FFFDF2", rx=16, sw=3), yazi(800, 845, "Öğretmen: Her istasyonda yalnız", 46), yazi(800, 910, "rozetteki duyu organını kullanın.", 46))
    kaydet(s, "P35")

def P36():  # bükme / çekme tablosu
    W, H = 1600, 1050; s = Sahne(W, H); zemin(s, "ap_lab", 1600, 1050, op=0.65)
    s.ekle(rect(40, 330, 1520, 24, "#E3C79B", rx=6, sw=3))
    dal = lambda x, y: path(f"M{x-170},{y-20} L{x+170},{y-40} M{x+40},{y-32} l60,-50", "none", sw=14, extra='style="stroke:#8A5A35;stroke-linecap:round"')
    s.ekle(pr("cetvel", 300, 330, w=320), dal(800, 330), lastik(1300, 330, 1.4))
    s.ekle(etiket(300, 395, "plastik cetvel"), etiket(800, 395, "kuru dal"), etiket(1300, 395, "lastik"))
    s.ekle(tablo(60, 470, [400, 540, 540], 110, ["Madde", "Bükünce / çekince", "Bırakınca"],
                 [["plastik cetvel", "büküldü", "düzeldi"], ["kuru dal", "kırıldı", "iki parça kaldı"], ["lastik", "uzadı", "eski hâline döndü"]], boy=44))
    s.ekle(yazi(800, 70, "Yusuf'un deney tablosu", 52, kalin=True, renk="#34507A"))
    kaydet(s, "P36")

def P37():  # şeker mi tuz mu: A ve B kavanozları
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_mutfak", op=0.45)
    s.ekle(rect(300, 640, 1000, 26, "#E3C79B", rx=6, sw=3))
    for x, h_ in [(620, "A"), (980, "B")]:
        s.ekle(rect(x - 100, 400, 200, 240, "#EAF4F9", rx=20, sw=3), rect(x - 92, 470, 184, 165, "#FFFFFF", rx=14, sw=0), rect(x - 110, 370, 220, 40, "#8A6BB8", rx=8, sw=3))
        for i in range(30): s.ekle(circle(x - 80 + (i * 37 % 160), 480 + (i * 53 % 150), 3, "#C9CFD6", sw=0))
        s.ekle(numara(x, 700, h_, 40))
    s.ekle(kisi("nine_yan_gosteren", 1440, 1000, 760, ayna=True), kisi("ece_yan_duz", 180, 1000, 470))
    s.ekle(balon_yazi(20, 40, 560, ["Hangisi şeker,", "hangisi tuz?"], 200, 520, ad="Ece"))
    s.ekle(balon_yazi(820, 40, 600, ["İkisi de mutfağımızın", "yiyecekleri."], 1380, 300, ad="Nine"))
    kaydet(s, "P37")

def P38():  # Ayşe'nin gizli madde kartı
    W, H = 1600, 900; s = Sahne(W, H); zemin(s, "ap_sinif", 1600, 900, op=0.6)
    s.ekle(kart(40, 40, 1120, 800, "Gizli madde kartı", dolgu="#FFFDF2", bas_renk="#8A6BB8", boy=50))
    for j, (o, t) in enumerate([("göz", "Sarı renkli, uzun ve kıvrık."), ("burun", "Tatlı bir kokusu var."), ("el", "Kabuğu pürüzsüz ve yumuşak.")]):
        y = 250 + j * 210
        s.ekle(rozet(150, y, 80, o), yazi(265, y + 18, t, 48, "start"))
    s.ekle(kisi("ayse_yan_duz", 1380, 890, 620, ayna=True))
    kaydet(s, "P38")

def P39():  # aynı kalemle vurma: zil, tahta masa, yün atkı — ses çizgileri
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", op=0.6)
    s.ekle(rect(40, 620, 1520, 26, "#E3C79B", rx=6, sw=3))
    for x, fn, ad, n in [(270, lambda x, y: pr("okul_zili", x, y, h=220), "metal zil", 5), (800, lambda x, y: tahta_kup(x, y, 2.0), "tahta blok", 2), (1330, lambda x, y: pr("atki", x, y, h=200), "yün atkı", 0)]:
        s.ekle(fn(x, 620), f'<g transform="translate({x+70},{420}) rotate(35)">' + pr("kalem", 0, 0, h=170) + "</g>")
        if n: s.ekle(ses_dalga(x + 150, 500, n, 30, 22, 1, k=7), ses_dalga(x - 150, 500, n, 30, 22, -1, k=7))
        s.ekle(etiket(x, 690, ad))
    s.ekle(rect(150, 780, 1300, 170, "#FFFFFF", rx=16, sw=3), yazi(800, 850, "Kerem her maddeye aynı kalemle,", 46), yazi(800, 915, "aynı güçte vurdu.", 46))
    kaydet(s, "P39")

def P40():  # Ece'nin defteri (2 hatalı not)
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_kutuphane", op=0.6)
    s.ekle(defter(40, 90, 1180, ["1. Kahvenin kokusunu burnumla aldım.", "2. Kadifenin yumuşaklığını gözümle", "    anladım.",
                                  "3. Davulun sesini kulağımla duydum.", "4. Tuzun tuzlu olduğunu elimle anladım."], 46, baslik="Ece'nin defteri"))
    s.ekle(kisi("ece_yan_oturan", 1420, 1000, 520, ayna=True))
    kaydet(s, "P40")

def P41():  # taşınma listesi + iki boş koli
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_salon", op=0.55)
    s.ekle(defter(40, 60, 560, ["cam sürahi", "yün kazak", "porselen fincan", "lastik top", "ayna", "yastık"], 46, baslik="Taşınacaklar"))
    for x, ad, d in [(820, "1. koli", "#F7C6C2"), (1220, "2. koli", "#CFE8C4")]:
        s.ekle(koli(x, 900, 340, 280), rect(x - 120, 700, 240, 80, d, rx=8, sw=2.5), yazi(x, 755, ad, 46, kalin=True))
    s.ekle(kisi("anne_yan_gosteren", 1480, 1000, 760, ayna=True))
    s.ekle(balon_yazi(640, 40, 800, ["1. koliye kırılacak eşyaları,", "2. koliye diğerlerini koy."], 1440, 290, ad="Anne"))
    kaydet(s, "P41")

def P42():  # park: kaydırak, ağaç, kum havuzu
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_park", op=0.45)
    s.ekle(kaydirak(560, 820, 1.15), etiket(420, 880, "kaydırak"))
    s.ekle(rect(1000, 300, 100, 520, "#8A5A35", sw=3), circle(1050, 250, 170, "#6BAA5A", sw=3))
    for i in range(5): s.ekle(path(f"M{1015+i*16},{320} q12,250 0,490", "none", sw=4, extra='style="stroke:#5A3A20"'))
    s.ekle(etiket(1050, 880, "ağaç kabuğu"))
    s.ekle(ellipse(1400, 800, 180, 50, "#EED7A6", sw=3), etiket(1400, 880, "kum"))
    for i in range(25): s.ekle(circle(1260 + (i * 37 % 280), 785 + (i * 17 % 30), 4, "#B98E5A", sw=0))
    s.ekle(kisi("ayse_yan_duz", 120, 1000, 420), kisi("yusuf_yan_duz", 1230, 1000, 420, ayna=True) if False else "")
    s.ekle(rect(0, 940, 1600, 60, "#FFFFFF", sw=0, extra='opacity="0"'))
    kaydet(s, "P42")

def P43():  # gizemli kutu: Yusuf'un notu + aday maddeler
    W, H = 1600, 1050; s = Sahne(W, H); zemin(s, "ap_sinif", 1600, 1050, op=0.6)
    s.ekle(defter(860, 50, 700, ["Yuvarlak", "Sert", "Pürüzsüz"], 50, baslik="Yusuf'un notu"))
    s.ekle(rect(60, 480, 500, 320, "#4A7FC1", rx=10, sw=4), ellipse(310, 660, 90, 66, "#2B2B2B", sw=3), yazi(310, 550, "Gizemli kutu", 46, kalin=True, renk="#FFFFFF"))
    s.ekle(kisi("yusuf_yan_duz", 120, 470, 1) if False else "")
    s.ekle(rect(40, 800, 1520, 24, "#E3C79B", rx=6, sw=3))
    for i, (x, fn, ad) in enumerate([(690, cam_bilye, "cam bilye"), (930, ceviz, "ceviz"), (1180, pamuk, "pamuk top"), (1440, tenis_topu, "tenis topu")]):
        s.ekle(fn(x, 800, 1.4), etiket(x, 870 + (i % 2) * 70, ad, 44))
    s.ekle(yazi(800, 1020, "Kutudaki madde masadakilerden biridir.", 46, kalin=True, renk="#34507A"))
    kaydet(s, "P43")

def P44():  # fen şenliği 2x2 sınıflandırma tablosu
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_okul_bahce", op=0.6)
    x0, y0, cw, rh = 360, 120, 600, 380
    s.ekle(yazi(800, 75, "Fen şenliği sınıflandırma panosu", 50, kalin=True, renk="#34507A"))
    s.ekle(rect(x0, y0, cw, 80, "#15936B", sw=3), rect(x0 + cw, y0, cw - 0, 80, "#15936B", sw=3))
    s.ekle(yazi(x0 + cw / 2, y0 + 56, "Pürüzlü", 48, kalin=True, renk="#FFFFFF"), yazi(x0 + cw * 1.5, y0 + 56, "Pürüzsüz", 48, kalin=True, renk="#FFFFFF"))
    hucre = {(0, 0): [("taş", tas), ("ceviz", ceviz)], (0, 1): [("cam", lambda x, y, sc: cam_bardak(x, y, sc, su=False)), ("ayna", lambda x, y, sc: ayna(x, y, 0.8))],
             (1, 0): [("sünger", sunger)], (1, 1): [("ipek eşarp", lambda x, y, sc: kumas(x, y, sc, "#E98BB0"))]}
    for r, ad in enumerate(["Sert", "Yumuşak"]):
        yy = y0 + 80 + r * rh
        s.ekle(rect(40, yy, x0 - 40, rh, "#15936B", sw=3), yazi((40 + x0) / 2, yy + rh / 2 + 16, ad, 48, kalin=True, renk="#FFFFFF"))
        for c in range(2):
            s.ekle(rect(x0 + c * cw, yy, cw, rh, "#FFFFFF" if (r + c) % 2 == 0 else "#EAF6F1", sw=3))
            og = hucre[(r, c)]
            for k, (a, fn) in enumerate(og):
                xx = x0 + c * cw + (cw / (len(og) + 1)) * (k + 1)
                s.ekle(fn(xx, yy + 250, 1.0), etiket(xx, yy + 310, a))
    kaydet(s, "P44")

# @@SAHNELER@@

if __name__ == "__main__":
    ad = sys.argv[1:] or [k for k in sorted(globals()) if k.startswith("P") and k[1:].isdigit()]
    for k in ad: globals()[k]()
