"""F.4.4.2.1 pilot görselleri (19.12.2026) — karma yol: kütüphane parçaları (karakter, arka plan, nesne) + kodla
çizilen ölçü düzenekleri (eşit kollu terazi, dereceli silindir, taşırma kabı), tablolar, balonlar ve yazılar.
Çalıştır:  python3 -I pilot_sahneler.py [P01 P02 ...]
Çıktı: bu klasöre F.4.4.2.1_Pxx.png (+ .svg)."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/vektor_cizim")
from vektorkit import Sahne, P
from vektorkit.kutuphane import parca, dizin
from vektorkit.core import rect, circle, ellipse, path, line, poly, f

OUT = os.path.dirname(os.path.abspath(__file__))
KOD = "F.4.4.2.1"
D = dizin()
FONT = "DejaVu Sans"
SU = "#9FD0EE"; YAG = "#F2D36B"; SUT = "#EFE6CF"; AYRAN = "#DCE8CF"; LIMON = "#F5E98A"; MEYVE = "#F4A64C"; BAL = "#E0A030"
KUP_R = ["#F29E4C", "#6BAA5A", "#4A7FC1", "#D9574F"]

def esc(t): return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def yazi(x, y, t, boy=40, anchor="middle", kalin=False, renk="#2B2B2B"):
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{FONT}" font-size="{boy}" text-anchor="{anchor}" '
            f'font-weight="{"bold" if kalin else "normal"}" fill="{renk}">{esc(t)}</text>')
def etiket(x, y, t, boy=38, dolgu="#FFFFFF", kalin=True, pad=16, renk="#2B2B2B"):
    """Ortası (x, y) olan yuvarlak köşeli etiket kutusu + yazı."""
    boy = boy * 1.15  # baskıda okunurluk
    w = len(str(t)) * boy * 0.6 + 2 * pad; h = boy * 1.45
    return rect(x - w / 2, y - h / 2, w, h, dolgu, rx=h / 3, sw=2.5) + yazi(x, y + boy * 0.36, t, boy, kalin=kalin, renk=renk)
def numara(x, y, n, r=30, dolgu="#F7C948"):
    return circle(x, y, r, dolgu, sw=3) + yazi(x, y + r * 0.42, n, r * 1.15, kalin=True)
def balon_yazi(x, y, w, satirlar, kx, ky, boy=36, dolgu="#FFFFFF", ad=None):
    """Konuşma balonu: sol üst (x, y), genişlik w; yazı satırları içinde. Kuyruk ucu (kx, ky)."""
    h = len(satirlar) * boy * 1.3 + boy * 0.9 + (boy * 1.2 if ad else 0)
    cx = min(max(kx, x + 50), x + w - 50); alt = y + h
    o = rect(x, y, w, h, dolgu, rx=28, sw=3)
    o += f'<polygon points="{f(cx-20)},{f(alt-2)} {f(cx+20)},{f(alt-2)} {f(kx)},{f(ky)}" fill="{dolgu}" stroke="#3A3A3A" stroke-width="3" stroke-linejoin="round"/>'
    o += rect(cx - 18, alt - 6, 36, 8, dolgu, sw=0)
    yy = y + boy * 1.15
    if ad: o += yazi(x + 24, yy, ad, boy, "start", True, "#8A4B10"); yy += boy * 1.2
    for s in satirlar: o += yazi(x + 24, yy, s, boy, "start"); yy += boy * 1.3
    return o
def ok(x1, y1, x2, y2, renk="#5E6670", k=7, uc=24):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - uc * math.cos(a), y2 - uc * math.sin(a)
    p1 = (bx + uc * .55 * math.sin(a), by - uc * .55 * math.cos(a)); p2 = (bx - uc * .55 * math.sin(a), by + uc * .55 * math.cos(a))
    return (f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(bx)}" y2="{f(by)}" stroke="{renk}" stroke-width="{k}" stroke-linecap="round"/>'
            f'<polygon points="{f(x2)},{f(y2)} {f(p1[0])},{f(p1[1])} {f(p2[0])},{f(p2[1])}" fill="{renk}"/>')
def tablo(x, y, sutun_w, satir_h, baslik, satirlar, boy=34, bas_renk="#15936B", zebra="#EAF6F1"):
    o = ""; X = [x]
    for w in sutun_w: X.append(X[-1] + w)
    o += rect(x, y, sum(sutun_w), satir_h, bas_renk, sw=2.5)
    for i, b in enumerate(baslik):
        o += yazi((X[i] + X[i + 1]) / 2, y + satir_h / 2 + boy * 0.36, b, boy, kalin=True, renk="#FFFFFF")
    for r, row in enumerate(satirlar):
        yy = y + satir_h * (r + 1)
        o += rect(x, yy, sum(sutun_w), satir_h, zebra if r % 2 else "#FFFFFF", sw=2.5)
        for i, c in enumerate(row):
            o += yazi((X[i] + X[i + 1]) / 2, yy + satir_h / 2 + boy * 0.36, c, boy)
    for xx in X[1:-1]: o += line(xx, y, xx, y + satir_h * (len(satirlar) + 1), sw=2.5)
    return o
def defter(x, y, w, satirlar, boy=34, baslik=None, renk="#FFFDF2"):
    h = (len(satirlar) + (1 if baslik else 0)) * boy * 1.5 + boy * 1.2
    o = rect(x, y, w, h, renk, rx=10, sw=3)
    for i in range(7): o += circle(x + 30 + i * (w - 60) / 6, y, 9, "#BFC5CC", sw=2)
    yy = y + boy * 1.6
    if baslik: o += yazi(x + w / 2, yy, baslik, boy, kalin=True, renk="#34507A"); yy += boy * 1.5
    for s in satirlar:
        o += line(x + 20, yy + boy * 0.35, x + w - 20, yy + boy * 0.35, sw=1.5, color="#A9C7E8")
        o += yazi(x + 28, yy, s, boy, "start", renk="#24324A"); yy += boy * 1.5
    return o
def masa(x, y, w, kal=26, ayak=260, renk="#E3C79B"):
    return rect(x + 30, y + kal, 22, ayak, "#8A5A35") + rect(x + w - 52, y + kal, 22, ayak, "#8A5A35") + rect(x, y, w, kal, renk, rx=6)
def arka(s, ad, W, H, sol=0, ust=0):
    sc = max(W / D[ad]["w"], H / D[ad]["h"])
    s.ekle(f'<g><clipPath id="ak{sol}{ust}"><rect x="{sol}" y="{ust}" width="{W}" height="{H}"/></clipPath>'
           f'<g clip-path="url(#ak{sol}{ust})">' + parca(ad, sol + W / 2, ust + H, genislik=D[ad]["w"] * sc) + "</g></g>")
def solgun(s, x, y, w, h, op=0.55):
    s.ekle(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FFFFFF" opacity="{op}"/>')
def panel_cerceve(x, y, w, h, renk="#3A3A3A"):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="14" fill="none" stroke="{renk}" stroke-width="4"/>'
def kisi(ad, x, y, h, ayna=False): return parca(ad, x, y, yukseklik=h, ayna=ayna)

# ---------------- kefeye konan nesneler: f(px, py, s) -> svg  (px: kefe ortası, py: kefe üst yüzeyi) -------------
def P_(ad, h):
    return lambda px, py, s: parca(ad, px, py + 2, yukseklik=h * s)
def KUP(n, boy=40, renk=None, satir=4):
    def ciz(px, py, s):
        c = boy * s; o = ""; r_ = 0; k = 0
        while k < n:
            m = min(satir, n - k) if r_ == 0 else min(satir - (r_ % 2 and 1 or 0), n - k)
            m = min(satir, n - k)
            x0 = px - m * c / 2
            for j in range(m):
                col = renk or KUP_R[(k + j) % 4]
                o += rect(x0 + j * c, py - (r_ + 1) * c, c, c, col, rx=c * 0.12, sw=2.2)
                o += rect(x0 + j * c + c * 0.2, py - (r_ + 1) * c + c * 0.2, c * 0.25, c * 0.25, "#FFFFFF", rx=2, sw=0, extra='opacity="0.6"')
            k += m; r_ += 1
        return o
    return ciz
def TAS(w=110, renk="#9AA3AD", h=None):
    def ciz(px, py, s):
        ww = w * s; hh = (h or w * 0.62) * s
        pts = [(-.5, 0), (-.47, -.45), (-.3, -.85), (-.05, -1), (.22, -.9), (.42, -.62), (.5, -.25), (.46, 0)]
        d = "M" + " L".join(f"{f(px+a*ww)},{f(py+b*hh)}" for a, b in pts) + " Z"
        return (f'<path d="{d}" fill="{renk}" stroke="#3A3A3A" stroke-width="3" stroke-linejoin="round"/>'
                + path(f"M{f(px-ww*.2)},{f(py-hh*.55)} L{f(px+ww*.05)},{f(py-hh*.35)} L{f(px+ww*.25)},{f(py-hh*.6)}", "none", sw=2, extra='opacity="0.5"'))
    return ciz
def AGIRLIK(h=70, renk="#C9A24A"):
    def ciz(px, py, s):
        hh = h * s; w = hh * 0.8
        return rect(px - w / 2, py - hh * 0.8, w, hh * 0.8, renk, rx=8, sw=3) + rect(px - w * 0.22, py - hh, w * 0.44, hh * 0.22, renk, rx=5, sw=3)
    return ciz
def SUNGER(w=210, h=120):
    def ciz(px, py, s):
        ww, hh = w * s, h * s
        o = rect(px - ww / 2, py - hh, ww, hh, "#F3D34A", rx=14, sw=3)
        for i, (a, b, r) in enumerate([(.2, .3, .07), (.5, .6, .09), (.78, .35, .06), (.35, .75, .05), (.7, .78, .05), (.12, .7, .04)]):
            o += ellipse(px - ww / 2 + a * ww, py - hh + b * hh, r * ww, r * ww * 0.8, "#D9B12E", sw=0)
        return o
    return ciz
def BALON(r=70, renk="#D9574F", sisik=True):
    def ciz(px, py, s):
        if not sisik:
            return path(f"M{f(px-55*s)},{f(py)} Q{f(px-20*s)},{f(py-35*s)} {f(px+30*s)},{f(py-14*s)} Q{f(px+60*s)},{f(py-4*s)} {f(px+40*s)},{f(py)} Z", renk, sw=3)
        rr = r * s
        return (ellipse(px, py - rr * 1.15 - 14 * s, rr, rr * 1.15, renk, sw=3) +
                poly([(px - 9 * s, py), (px + 9 * s, py), (px, py - 16 * s)], renk, sw=2.5) +
                ellipse(px - rr * 0.35, py - rr * 1.6, rr * 0.18, rr * 0.28, "#FFFFFF", sw=0, extra='opacity="0.5"'))
    return ciz
def HAMUR(bicim="top", renk="#E98BB0", boy=1.0):
    def ciz(px, py, s):
        k = s * boy
        if bicim == "top": return circle(px, py - 52 * k, 52 * k, renk, sw=3)
        if bicim == "yassi": return ellipse(px, py - 16 * k, 95 * k, 16 * k, renk, sw=3)
        if bicim == "yilan": return path(f"M{f(px-90*k)},{f(py-14*k)} q30,-34 60,0 t60,0 t60,0".replace("q30,-34 60,0 t60,0 t60,0", f"q{f(30*k)},{f(-34*k)} {f(60*k)},0 t{f(60*k)},0 t{f(60*k)},0"), "none", sw=26 * k, extra=f'style="stroke:{renk}"') + path(f"M{f(px-90*k)},{f(py-14*k)} q{f(30*k)},{f(-34*k)} {f(60*k)},0 t{f(60*k)},0 t{f(60*k)},0", "none", sw=2, extra='style="stroke:#3A3A3A;opacity:0.4"')
        if bicim == "kup": return rect(px - 45 * k, py - 90 * k, 90 * k, 90 * k, renk, rx=8, sw=3)
    return ciz
def KAVANOZ(doluluk=1.0, madde="kum", w=120, h=150, yazi_=None):
    renk = {"kum": "#E2C27A", "su": SU, "pamuk": "#FFFFFF", "talas": "#D8A86A", "boncuk": "#C77DBA"}[madde]
    def ciz(px, py, s):
        ww, hh = w * s, h * s; o = ""
        ic = hh * 0.9 * doluluk
        o += rect(px - ww / 2 + 6 * s, py - ic - 4 * s, ww - 12 * s, ic, renk, rx=6, sw=0)
        if madde == "pamuk":
            for i in range(int(6 * doluluk) + 1):
                for j in range(3): o += circle(px - ww * 0.3 + j * ww * 0.3, py - 18 * s - i * ic / (6 * doluluk + 1), 20 * s, "#FFFFFF", sw=1.5)
        if madde in ("kum", "talas"):
            for i in range(int(30 * doluluk)):
                o += circle(px - ww * 0.38 + (i * 37 % 100) / 100 * ww * 0.76, py - 10 * s - (i * 53 % 100) / 100 * (ic - 14 * s), 3 * s, "#A9844A", sw=0)
        if madde == "boncuk":
            for i in range(int(12 * doluluk)):
                for j in range(4): o += circle(px - ww * 0.33 + j * ww * 0.22, py - 14 * s - i * (ic - 14 * s) / max(1, int(12 * doluluk)), 11 * s, ["#C77DBA", "#4A7FC1", "#F7C948"][(i + j) % 3], sw=1.2)
        o += f'<rect x="{f(px-ww/2)}" y="{f(py-hh)}" width="{f(ww)}" height="{f(hh)}" rx="{f(12*s)}" fill="#DDEFF7" fill-opacity="0.25" stroke="#3A3A3A" stroke-width="3"/>'
        o += rect(px - ww * 0.42, py - hh - 18 * s, ww * 0.84, 20 * s, "#8A6BB8", rx=5, sw=2.5)
        if yazi_: o += etiket(px, py - hh / 2, yazi_, 26 * s * 1.0 + 4)
        return o
    return ciz

def terazi(cx, zy, s=1.0, egim=0.0, sol=(), sag=(), soru_sag=False):
    """Eşit kollu terazi (kodla). egim>0: sol kefe aşağıda. sol/sag: kefeye konan nesne çizicileri."""
    o = ""; L = 300 * s; pv = zy - 400 * s
    o += rect(cx - 150 * s, zy - 34 * s, 300 * s, 34 * s, "#4F6D8F", rx=10 * s, sw=3)
    o += rect(cx - 16 * s, pv, 32 * s, zy - 34 * s - pv, "#7F98B3", sw=3)
    # ibre ve gösterge
    o += path(f"M{f(cx-60*s)},{f(zy-110*s)} A{f(70*s)},{f(70*s)} 0 0 1 {f(cx+60*s)},{f(zy-110*s)}", "none", sw=3)
    o += line(cx, zy - 175 * s, cx, zy - 158 * s, sw=3)
    a = math.radians(egim); ib_len = 255 * s
    o += line(cx, pv, cx + ib_len * math.sin(a), pv + ib_len * math.cos(a), sw=5 * s, color="#D9574F")
    c, si = math.cos(a), math.sin(a)
    sol_uc = (cx - L * c, pv + L * si); sag_uc = (cx + L * c, pv - L * si)
    o += f'<line x1="{f(sol_uc[0])}" y1="{f(sol_uc[1])}" x2="{f(sag_uc[0])}" y2="{f(sag_uc[1])}" stroke="#3A3A3A" stroke-width="{f(26*s)}" stroke-linecap="round"/>'
    o += f'<line x1="{f(sol_uc[0])}" y1="{f(sol_uc[1])}" x2="{f(sag_uc[0])}" y2="{f(sag_uc[1])}" stroke="#A7B6C6" stroke-width="{f(19*s)}" stroke-linecap="round"/>'
    o += circle(cx, pv, 22 * s, "#F7C948", sw=3)
    kefe_y = []
    for (ux, uy), nes in ((sol_uc, sol), (sag_uc, sag)):
        ky = uy + 170 * s; kefe_y.append((ux, ky))
        o += line(ux, uy, ux - 115 * s, ky, sw=2.5) + line(ux, uy, ux + 115 * s, ky, sw=2.5)
        o += circle(ux, uy, 9 * s, "#5E6670", sw=2)
        o += path(f"M{f(ux-125*s)},{f(ky)} Q{f(ux)},{f(ky+50*s)} {f(ux+125*s)},{f(ky)} Z", "#C9D3DD", sw=3)
        for n_ in nes: o += n_(ux, ky, s)
    if soru_sag:
        ux, ky = kefe_y[1]; o += etiket(ux, ky - 70 * s, "?", 70 * s, dolgu="#FFF3C4")
    return o, kefe_y

def silindir(x, zy, h=560, w=120, n=10, seviye=0.0, renk=SU, adim=1, icerik=(), soru=False, s_boy=30):
    """Dereceli silindir (kodla). x: orta, zy: taban. n çentik; seviye: sıvının çentiği. adim: kaç çentikte bir sayı yazılır."""
    s_boy = s_boy * 1.3  # baskıda okunurluk (89 mm sütun)
    o = ""; alt = zy - 22; ust = zy - h; ic_ust = ust + 50; step = (alt - 12 - ic_ust) / n
    o += rect(x - w * 0.85, zy - 22, w * 1.7, 22, "#7F98B3", rx=6, sw=3)
    if seviye > 0 and not soru:
        yy = alt - 4 - seviye * step
        o += f'<rect x="{f(x-w/2+4)}" y="{f(yy)}" width="{f(w-8)}" height="{f(alt-4-yy)}" fill="{renk}" />'
        o += line(x - w / 2 + 4, yy, x + w / 2 - 4, yy, sw=3, color="#4A7FC1" if renk == SU else "#9C7A2A")
    for it in icerik: o += it(x, alt - 4, w)
    o += f'<path d="M{f(x-w/2)},{f(ust)} L{f(x-w/2)},{f(alt)} L{f(x+w/2)},{f(alt)} L{f(x+w/2)},{f(ust)}" fill="#DDEFF7" fill-opacity="0.18" stroke="#3A3A3A" stroke-width="3.5" stroke-linejoin="round"/>'
    o += path(f"M{f(x-w/2-8)},{f(ust-6)} L{f(x-w/2)},{f(ust)}", sw=3)
    for k in range(1, n + 1):
        yy = alt - 4 - k * step
        uz = 0.45 if k % adim == 0 else 0.25
        o += line(x - w / 2, yy, x - w / 2 + w * uz, yy, sw=3)
        if k % adim == 0: o += yazi(x - w / 2 - 12, yy + s_boy * 0.35, k, s_boy, "end", kalin=True)
    if soru: o += etiket(x, (ust + alt) / 2, "?", 64, dolgu="#FFF3C4")
    return o
def I_TAS(w=70, renk="#8E979F"):
    return lambda x, alt, cw: TAS(w, renk)(x, alt, 1)
def I_BILYE(n=1, r=22, renk="#4A7FC1"):
    def ciz(x, alt, cw):
        o = ""
        for i in range(n):
            col, row = (i % 2, i // 2) if n > 1 else (0, 0)
            cx_ = x + (col - 0.5) * 2 * r if n > 1 else x
            o += circle(cx_, alt - r - row * 2 * r, r, renk, sw=2.5) + circle(cx_ - r * .35, alt - r - row * 2 * r - r * .35, r * .25, "#FFFFFF", sw=0, extra='opacity="0.6"')
        return o
    return ciz
def I_HAMUR(bicim, renk="#E98BB0"):
    def ciz(x, alt, cw):
        if bicim == "top": return circle(x, alt - 34, 34, renk, sw=3)
        if bicim == "kup": return rect(x - 30, alt - 60, 60, 60, renk, rx=6, sw=3)
        if bicim == "yilan":
            return path(f"M{f(x-40)},{f(alt-12)} q20,-30 40,-60 t40,-40", "none", sw=22, extra=f'style="stroke:{renk};stroke-linecap:round"')
    return ciz
def I_KUP(renk="#A7AFB8", a=54): return lambda x, alt, cw: rect(x - a / 2, alt - a, a, a, renk, rx=5, sw=3)

def tasirma(x, zy, w=230, h=300, su_ust=0.78, oluk=0.78, nesne=None):
    """Taşırma kabı: oluk sağ üstte. su_ust: su yüksekliği (h oranı), oluk: oluk yüksekliği."""
    o = ""; sol, sag, ust = x - w / 2, x + w / 2, zy - h
    oy = zy - h * oluk
    o += f'<rect x="{f(sol+4)}" y="{f(zy-h*su_ust)}" width="{f(w-8)}" height="{f(h*su_ust-4)}" fill="{SU}"/>'
    if nesne: o += nesne(x, zy - 6, 1)
    o += f'<path d="M{f(sol)},{f(ust)} L{f(sol)},{f(zy)} L{f(sag)},{f(zy)} L{f(sag)},{f(ust)}" fill="#DDEFF7" fill-opacity="0.2" stroke="#3A3A3A" stroke-width="3.5"/>'
    o += poly([(sag, oy - 14), (sag + 110, oy + 26), (sag + 110, oy + 44), (sag, oy + 10)], "#DDEFF7", sw=3)
    return o, (sag + 108, oy + 40)

def kaydet(s, kod):
    yol = os.path.join(OUT, f"{KOD}_{kod}"); s.kaydet(yol); print("✓", kod)

# ================================ SAHNELER =====================================
def P01():  # araç seçimi: numaralı ölçme araçları
    W, H = 1600, 1000; s = Sahne(W, H); arka(s, "ap_lab", W, H); solgun(s, 0, 0, W, H, 0.55)
    s.ekle(masa(80, 700, 1440, ayak=300))
    t, _ = terazi(330, 700, 0.62); s.ekle(t, numara(330, 820, 1))
    s.ekle(silindir(650, 700, h=430, w=100, n=10, seviye=4, adim=2, s_boy=26), numara(650, 820, 2))
    s.ekle(parca("cetvel", 900, 700, genislik=260), numara(900, 820, 3))
    s.ekle(parca("termometre", 1110, 700, yukseklik=330), numara(1110, 820, 4))
    s.ekle(parca("kronometre", 1320, 700, yukseklik=190), numara(1320, 820, 5))
    s.ekle(TAS(120)(1450, 700, 1))
    s.ekle(kisi("ayse_yan_gosteren" if "ayse_yan_gosteren" in D else "ayse_on_gosteren", 1500, 1000, 520, ayna=True))
    kaydet(s, "P01")

def P02():  # mutfak: armut = 7 birim küp
    W, H = 1600, 1000; s = Sahne(W, H); arka(s, "ap_mutfak", W, H); solgun(s, 0, 0, W, H, 0.3)
    s.ekle(masa(330, 720, 1000, ayak=290))
    t, _ = terazi(800, 720, 0.85, 0, sol=[P_("armut", 150)], sag=[KUP(7, 44)]); s.ekle(t)
    s.ekle(parca("meyve_sepeti", 1210, 722, yukseklik=150))
    s.ekle(kisi("kerem_yan_duz", 210, 1000, 560), kisi("anne_yan_gosteren", 1450, 1000, 820, ayna=True))
    kaydet(s, "P02")

def iki_silindir(s, x1, x2, zy, l1, l2, ic2, bas1, bas2, renk=SU, ic1=(), h=560, adim=1):
    s.ekle(silindir(x1, zy, h=h, seviye=l1, renk=renk, icerik=ic1, adim=adim), silindir(x2, zy, h=h, seviye=l2, renk=renk, icerik=ic2, adim=adim))
    s.ekle(etiket(x1, zy + 50, bas1, 32), etiket(x2, zy + 50, bas2, 32))

def P03():  # taş: 4 -> 7
    W, H = 1600, 1000; s = Sahne(W, H); arka(s, "ap_lab", W, H); solgun(s, 0, 0, W, H, 0.6)
    s.ekle(rect(0, 860, W, 140, "#E8E2D6", sw=0))
    iki_silindir(s, 560, 1020, 820, 4, 7, [I_TAS(80)], "Taşı koymadan önce", "Taşı koyduktan sonra")
    s.ekle(ok(690, 560, 870, 560))
    s.ekle(kisi("ece_yan_egilmis", 230, 990, 560), parca("beherglas", 1360, 820, yukseklik=210))
    kaydet(s, "P03")

def P04():  # cam bilye & çelik bilye: aynı hacim, farklı kütle
    W, H = 1600, 1050; s = Sahne(W, H)
    s.ekle(rect(20, 20, 760, 1010, "#F2F8FC", rx=14, sw=0), panel_cerceve(20, 20, 760, 1010))
    s.ekle(rect(820, 20, 760, 1010, "#FDF6EA", rx=14, sw=0), panel_cerceve(820, 20, 760, 1010))
    s.ekle(etiket(400, 75, "1. deney", 40, dolgu="#BFDCEF"), etiket(1200, 75, "2. deney", 40, dolgu="#FBE38E"))
    s.ekle(silindir(260, 860, h=560, seviye=5, icerik=[I_BILYE(1, 28, "#A9D8E6")]), silindir(560, 860, h=560, seviye=5, icerik=[I_BILYE(1, 28, "#7D8894")]))
    s.ekle(etiket(260, 930, "cam bilye", 32), etiket(560, 930, "çelik bilye", 32))
    s.ekle(yazi(400, 990, "Önce iki silindirde de su 3. çentikteydi.", 28, renk="#34507A"))
    s.ekle(rect(850, 820, 700, 22, "#E3C79B", sw=3))
    t, k = terazi(1200, 820, 0.85, -7, sol=[lambda px, py, sc: circle(px, py - 30, 30, "#A9D8E6", sw=3)], sag=[lambda px, py, sc: circle(px, py - 30, 30, "#7D8894", sw=3)])
    s.ekle(t, etiket(k[0][0], 905, "cam bilye", 32), etiket(k[1][0], 905, "çelik bilye", 32))
    kaydet(s, "P04")


def zemin(s, ap, W=1600, H=1000, op=0.55):
    arka(s, ap, W, H); solgun(s, 0, 0, W, H, op)

def grafik(kod, kategoriler, seriler, baslik, ybaslik, xbaslik=None, ymax=None, renkler=None, cizgi=False, boyut=(8, 5)):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=boyut, dpi=300)
    n = len(seriler); gen = 0.7 / n
    renkler = renkler or ["#F29E4C", "#4A7FC1", "#6BAA5A", "#D9574F"]
    for j, (ad, vals) in enumerate(seriler):
        xs = [i + (j - (n - 1) / 2) * gen for i in range(len(kategoriler))]
        if cizgi:
            ax.plot(range(len(kategoriler)), vals, marker="o", color=renkler[j], lw=3, ms=10, label=ad, zorder=3)
        else:
            ax.bar(xs, vals, gen * 0.92, color=renkler[j], edgecolor="#3A3A3A", linewidth=1.5, label=ad, zorder=3)
    ax.set_xticks(range(len(kategoriler))); ax.set_xticklabels(kategoriler, fontsize=15)
    top = ymax or max(max(v) for _, v in seriler) + 2
    ax.set_ylim(0, top); ax.set_yticks(range(0, top + 1, 1 if top <= 12 else 2))
    ax.tick_params(axis="y", labelsize=13)
    ax.grid(axis="y", color="#D5DAE0", zorder=0); ax.set_axisbelow(True)
    ax.set_ylabel(ybaslik, fontsize=15); ax.set_title(baslik, fontsize=18, fontweight="bold", pad=12)
    if xbaslik: ax.set_xlabel(xbaslik, fontsize=15)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    if n > 1: ax.legend(fontsize=14, frameon=False, loc="upper right")
    fig.tight_layout(); fig.savefig(os.path.join(OUT, f"{KOD}_{kod}.png"), facecolor="white"); plt.close(fig); print("✓", kod)

def P05():  # hava: sönük / şişik balon
    W, H = 1600, 1000; s = Sahne(W, H)
    for k, (x0, bas, sis, eg) in enumerate([(20, "1. durum", False, 0), (820, "2. durum", True, 8)]):
        s.ekle(rect(x0, 20, 760, 960, ["#F2F8FC", "#FDF6EA"][k], rx=14, sw=0), panel_cerceve(x0, 20, 760, 960))
        s.ekle(etiket(x0 + 380, 80, bas, 40, dolgu=["#BFDCEF", "#FBE38E"][k]))
        s.ekle(rect(x0 + 40, 830, 680, 22, "#E3C79B", sw=3))
        tt, kk = terazi(x0 + 380, 830, 0.8, eg, sol=[BALON(62, "#D9574F", sis)], sag=[BALON(62, "#4A7FC1", False)]); s.ekle(tt)
        s.ekle(etiket(kk[0][0], 905, "kırmızı balon", 30), etiket(kk[1][0], 905, "mavi balon", 30))
    s.ekle(yazi(1200, 960, "Kırmızı balon şişirildi.", 30, renk="#34507A"))
    kaydet(s, "P05")

def P06(): grafik("P06", ["Elma", "Armut", "Muz", "Portakal"], [("", [6, 7, 5, 8])], "Meyvelerin Kütleleri", "Kütle (birim küp)", ymax=10)

def P07():  # bilye tahmini
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", op=0.62)
    s.ekle(masa(120, 840, 1360, ayak=200))
    for x, sev, ic, et, soru in [(420, 3, [], "Yalnız su", False), (800, 5, [I_BILYE(1, 24)], "1 bilye", False), (1180, 0, [I_BILYE(3, 24)], "3 bilye", True)]:
        s.ekle(silindir(x, 840, h=600, seviye=sev, icerik=ic, soru=soru), etiket(x, 900, et, 34))
    s.ekle(silindir(1180, 840, h=600, seviye=0.0001, icerik=[]) if False else "")
    s.ekle(kisi("yusuf_yan_duz", 170, 1000, 560))
    kaydet(s, "P07")

def P08():  # Ece'nin defteri (hata)
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", op=0.65)
    s.ekle(masa(60, 820, 820, ayak=200))
    iki_silindir(s, 260, 640, 820, 2, 6, [I_TAS(80)], "1. ölçüm", "2. ölçüm")
    s.ekle(defter(920, 180, 620, ["Su: 2. çentik", "Taş konunca: 6. çentik", "Taşın hacmi: 6 çentik"], 36, baslik="Ece'nin defteri"))
    s.ekle(kisi("ece_yan_duz", 1230, 1000, 440, ayna=True))
    kaydet(s, "P08")

def P09():  # sünger - metal ağırlık, balonlar
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", op=0.6)
    s.ekle(masa(500, 760, 600, ayak=240))
    tt, kk = terazi(800, 760, 0.8, 0, sol=[SUNGER(220, 130)], sag=[AGIRLIK(80)]); s.ekle(tt)
    s.ekle(etiket(kk[0][0], 830, "sünger", 30), etiket(kk[1][0], 830, "metal ağırlık", 30))
    s.ekle(kisi("kerem_yan_duz", 200, 1000, 470), kisi("ayse_on_duz", 1290, 1000, 520), kisi("yusuf_yan_duz", 1480, 1000, 520, ayna=True))
    s.ekle(balon_yazi(30, 30, 470, ["Süngerin hacmi", "daha büyük."], 200, 520, ad="Kerem"))
    s.ekle(balon_yazi(560, 30, 470, ["Süngerin kütlesi", "daha büyük."], 1270, 470, ad="Ayşe"))
    s.ekle(balon_yazi(1100, 230, 480, ["İkisinin kütlesi", "eşit."], 1480, 470, ad="Yusuf"))
    kaydet(s, "P09")

def P10():  # dengesiz boş terazi
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_salon", op=0.5)
    s.ekle(masa(330, 740, 940, ayak=260))
    tt, kk = terazi(720, 740, 0.85, -9); s.ekle(tt)
    s.ekle(parca("oyuncak_araba2", 1110, 742, yukseklik=110), parca("top_oyuncak", 1210, 742, yukseklik=95))
    s.ekle(KUP(6, 36)(1160, 742 - 0, 1) if False else "")
    s.ekle(kisi("ayse_yan_egilmis", 180, 1000, 500))
    kaydet(s, "P10")

def P11():  # araba aşağıda, lego yukarıda
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_salon", op=0.45)
    s.ekle(masa(380, 740, 840, ayak=260))
    tt, kk = terazi(800, 740, 0.85, 8, sol=[P_("oyuncak_araba2", 105)], sag=[P_("lego", 100)]); s.ekle(tt)
    s.ekle(kisi("yusuf_yan_duz", 230, 1000, 540), kisi("baba_yan_duz", 1420, 1000, 800, ayna=True))
    kaydet(s, "P11")

def P12():  # üç tartı
    W, H = 1600, 1000; s = Sahne(W, H)
    dz = [("elma", "top_oyuncak", 7, "elma", "top"), ("top_oyuncak", "kalemlik", 7, "top", "kalemlik"), ("kalemlik", "elma", -7, "kalemlik", "elma")]
    for k, (a_, b_, eg, ea, eb) in enumerate(dz):
        x0 = 20 + k * 527
        s.ekle(rect(x0, 20, 507, 960, ["#F2F8FC", "#FDF6EA", "#F1F8EE"][k], rx=14, sw=0), panel_cerceve(x0, 20, 507, 960))
        s.ekle(numara(x0 + 253, 90, f"{k+1}", 40))
        s.ekle(rect(x0 + 20, 800, 467, 20, "#E3C79B", sw=3))
        hs = {"elma": 120, "top_oyuncak": 115, "kalemlik": 110}
        tt, kk = terazi(x0 + 253, 800, 0.55, eg, sol=[P_(a_, hs[a_] / 0.55)], sag=[P_(b_, hs[b_] / 0.55)]); s.ekle(tt)
        s.ekle(etiket(x0 + 120, 870, ea, 28), etiket(x0 + 387, 930, eb, 28))
    kaydet(s, "P12")

def P13():  # özdeş kaplar + gözlem tablosu
    W, H = 1600, 1100; s = Sahne(W, H); zemin(s, "ap_lab", 1600, 1100, op=0.7)
    s.ekle(masa(100, 520, 1400, ayak=0) if False else rect(100, 520, 1400, 26, "#E3C79B", rx=6, sw=3))
    for k, (x, m) in enumerate([(400, "kum"), (800, "su"), (1200, "pamuk")]):
        s.ekle(KAVANOZ(1.0, m, 190, 300)(x, 520, 1), numara(x, 580, f"{k+1}", 32))
    s.ekle(kisi("kerem_yan_duz", 120, 680, 470))
    s.ekle(tablo(300, 660, [260, 420, 320], 92, ["Kap", "İçindeki madde", "Kütlesi"], [["1", "kum", "12 birim küp"], ["2", "su", "9 birim küp"], ["3", "pamuk", "2 birim küp"]], 36))
    s.ekle(yazi(800, 1060, "Gözlem tablosu", 34, kalin=True, renk="#34507A"))
    kaydet(s, "P13")

def P14():  # hamur top -> yassı
    W, H = 1600, 1000; s = Sahne(W, H)
    for k, (x0, bas, bic, sag, q) in enumerate([(20, "Önce", "top", [KUP(5, 42)], False), (820, "Sonra", "yassi", [], True)]):
        s.ekle(rect(x0, 20, 760, 960, ["#F2F8FC", "#FDF6EA"][k], rx=14, sw=0), panel_cerceve(x0, 20, 760, 960))
        s.ekle(etiket(x0 + 380, 80, bas, 40, dolgu=["#BFDCEF", "#FBE38E"][k]))
        s.ekle(rect(x0 + 40, 800, 680, 22, "#E3C79B", sw=3))
        tt, kk = terazi(x0 + 380, 800, 0.8, 0, sol=[HAMUR(bic, boy=1.1)], sag=sag, soru_sag=q); s.ekle(tt)
        s.ekle(etiket(x0 + 170, 880, "oyun hamuru", 30))
    s.ekle(kisi("ece_on_gosteren", 1500, 985, 300) if False else "")
    s.ekle(yazi(1200, 945, "Ece aynı hamuru yassılttı.", 30, renk="#34507A"))
    kaydet(s, "P14")

def P15():  # dört sıvı
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_mutfak", op=0.6)
    s.ekle(masa(100, 820, 1400, ayak=200))
    for x, sev, r, ad in [(330, 5, SUT, "süt"), (650, 3, YAG, "sıvı yağ"), (970, 8, SU, "su"), (1290, 6, AYRAN, "ayran")]:
        s.ekle(silindir(x, 820, h=580, seviye=sev, renk=r), etiket(x, 880, ad, 34))
    kaydet(s, "P15")

def tasirma_duzenek(s, x, zy, su_ust, oluk, toplanan, nesne, tas_ici=True, silx=None, ykl=170):
    """Taşırma kabı bir yükseltici üstünde; oluktan akan su yanındaki dereceli silindire düşer."""
    s.ekle(rect(x - 150, zy - ykl, 300, ykl, "#C99B6A", rx=8, sw=3))
    tk, (ox, oy) = tasirma(x, zy - ykl, 240, 300, su_ust, oluk, nesne if tas_ici else None)
    sx = silx or x + 270
    s.ekle(tk, silindir(sx, zy, h=400, w=100, seviye=toplanan, s_boy=26, adim=2))
    if toplanan: s.ekle(f'<path d="M{f(ox-6)},{f(oy-6)} Q{f(sx)},{f(oy-10)} {f(sx)},{f(zy-30)}" fill="none" stroke="{SU}" stroke-width="9" stroke-linecap="round" opacity="0.9"/>')

def P16():  # taşırma yanlış: su oluğun altında
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", op=0.65)
    s.ekle(masa(250, 800, 1100, ayak=220))
    tasirma_duzenek(s, 620, 800, 0.5, 0.82, 1, TAS(110), silx=960)
    s.ekle(etiket(620, 860, "taşırma kabı", 30), etiket(980, 920, "dereceli silindir", 30))
    s.ekle(kisi("ayse_yan_egilmis", 200, 1000, 520), kisi("ogrt_k_yan_duz", 1380, 1000, 780, ayna=True))
    kaydet(s, "P16")

def P17():  # A ve B taşları taşırma
    W, H = 1600, 1000; s = Sahne(W, H)
    for k, (x0, ad, top, tw) in enumerate([(20, "A taşı", 3, 100), (820, "B taşı", 5, 140)]):
        s.ekle(rect(x0, 20, 760, 960, ["#F2F8FC", "#FDF6EA"][k], rx=14, sw=0), panel_cerceve(x0, 20, 760, 960))
        s.ekle(etiket(x0 + 380, 80, ad, 40, dolgu=["#BFDCEF", "#FBE38E"][k]))
        s.ekle(rect(x0 + 40, 820, 680, 22, "#E3C79B", sw=3))
        tasirma_duzenek(s, x0 + 250, 820, 0.78, 0.78, top, TAS(tw), silx=x0 + 580)
        s.ekle(etiket(x0 + 250, 880, "taşırma kabı", 28), etiket(x0 + 580, 930, "dereceli silindir", 28))
    kaydet(s, "P17")

def P18(): grafik("P18", ["Top", "Araba", "Bebek", "Lego"], [("", [3, 6, 4, 2])], "Oyuncakların Kütleleri", "Kütle (birim küp)", ymax=8, renkler=["#4A7FC1"])

def P19():  # farklı büyüklükte küpler
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", op=0.7)
    s.ekle(rect(40, 560, 1000, 22, "#E3C79B", sw=3))
    t1, k1 = terazi(280, 560, 0.55, 0, sol=[P_("kalemlik", 90 / .55)], sag=[KUP(6, 56, "#F29E4C", 3)]); s.ekle(t1)
    t2, k2 = terazi(800, 560, 0.55, 0, sol=[P_("silgi_kalem", 70 / .55)], sag=[KUP(8, 32, "#4A7FC1")]); s.ekle(t2)
    s.ekle(etiket(k1[0][0], 620, "kalemlik", 26), etiket(k2[0][0], 620, "silgi kutusu", 26))
    s.ekle(etiket(k1[1][0], 680, "büyük küpler", 26), etiket(k2[1][0], 680, "küçük küpler", 26))
    s.ekle(defter(1070, 60, 500, ["Kalemlik: 6 küp", "Silgi kutusu: 8 küp", "Sonuç: Silgi kutusunun", "kütlesi daha büyük."], 32, baslik="Kerem'in notu"))
    s.ekle(kisi("kerem_yan_duz", 1300, 1000, 440, ayna=True))
    s.ekle(rect(40, 690, 1000, 300, "#FFFFFF", rx=14, sw=0, extra='opacity="0"'))
    kaydet(s, "P19")

def kupa(x, zy, w, h, renk):
    return (path(f"M{f(x-w/2)},{f(zy-h)} L{f(x-w/2+8)},{f(zy)} L{f(x+w/2-8)},{f(zy)} L{f(x+w/2)},{f(zy-h)} Z", renk, sw=3) +
            path(f"M{f(x+w/2-4)},{f(zy-h*0.78)} q{f(w*0.3)},{f(h*0.05)} {f(w*0.18)},{f(h*0.45)} q-{f(w*0.05)},{f(h*0.12)} -{f(w*0.18)},{f(h*0.12)}", "none", sw=9, extra=f'style="stroke:{renk}"'))

def P20():  # iki kupa
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_mutfak", op=0.6)
    s.ekle(masa(80, 820, 1440, ayak=200))
    s.ekle(kupa(260, 820, 120, 250, "#D9574F"), etiket(270, 880, "kırmızı kupa", 30))
    s.ekle(kupa(1340, 820, 230, 150, "#4A7FC1"), etiket(1340, 880, "mavi kupa", 30))
    s.ekle(silindir(620, 820, h=600, seviye=5), silindir(980, 820, h=600, seviye=7))
    s.ekle(ok(330, 560, 540, 470), ok(1230, 600, 1060, 470))
    s.ekle(etiket(620, 880, "kırmızı kupadaki su", 26), etiket(980, 930, "mavi kupadaki su", 26))
    kaydet(s, "P20")

def CIK(parcali):
    def ciz(px, py, s):
        if not parcali: return parca("cikolata_kare", px, py + 2, yukseklik=90 * s / 0.8)
        return (parca("cikolata_kare", px - 55 * s, py + 2, yukseklik=55 * s / 0.8, aci=-8) + parca("cikolata_kare", px + 55 * s, py + 2, yukseklik=50 * s / 0.8, aci=6)
                + parca("cikolata_kare", px, py - 50 * s, yukseklik=48 * s / 0.8, aci=12))
    return ciz

def P21():  # çikolata bütün / parçalı
    W, H = 1600, 1000; s = Sahne(W, H)
    for k, (x0, bas, pc) in enumerate([(20, "Bütün çikolata", False), (820, "Parçalara ayrılmış çikolata", True)]):
        s.ekle(rect(x0, 20, 760, 960, ["#F2F8FC", "#FDF6EA"][k], rx=14, sw=0), panel_cerceve(x0, 20, 760, 960))
        s.ekle(etiket(x0 + 380, 80, bas, 36, dolgu=["#BFDCEF", "#FBE38E"][k]))
        s.ekle(rect(x0 + 40, 820, 680, 22, "#E3C79B", sw=3))
        tt, kk = terazi(x0 + 380, 820, 0.8, 0, sol=[CIK(pc)], sag=[KUP(9, 40, satir=5)]); s.ekle(tt)
    kaydet(s, "P21")

def P22():  # elma + 2 küp = 9 küp
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_market", op=0.55)
    s.ekle(masa(330, 760, 940, ayak=240))
    def sol(px, py, sc): return parca("elma", px - 45 * sc, py + 2, yukseklik=120 * sc) + KUP(2, 44)(px + 75 * sc, py, sc)
    tt, kk = terazi(800, 760, 0.85, 0, sol=[sol], sag=[KUP(9, 44, satir=5)]); s.ekle(tt)
    s.ekle(kisi("esnaf_yan_gosteren", 180, 1000, 800), kisi("ece_yan_duz", 1440, 1000, 520, ayna=True))
    kaydet(s, "P22")

def SISE(madde_renk, ad, h=170):
    def ciz(px, py, s):
        hh = h * s; w = hh * 0.42
        return (rect(px - w / 2 + 5, py - hh * 0.65, w - 10, hh * 0.65 - 4, madde_renk, rx=6, sw=0) +
                path(f"M{f(px-w/2)},{f(py)} L{f(px-w/2)},{f(py-hh*0.7)} Q{f(px-w/2)},{f(py-hh*0.8)} {f(px-w*0.18)},{f(py-hh*0.86)} L{f(px-w*0.18)},{f(py-hh)} L{f(px+w*0.18)},{f(py-hh)} L{f(px+w*0.18)},{f(py-hh*0.86)} Q{f(px+w/2)},{f(py-hh*0.8)} {f(px+w/2)},{f(py-hh*0.7)} L{f(px+w/2)},{f(py)} Z", "#DDEFF7", sw=3, extra='fill-opacity="0.25"') +
                rect(px - w * 0.22, py - hh - 14 * s, w * 0.44, 16 * s, "#5E6670", rx=3, sw=2))
    return ciz

def P23():  # su & sıvı yağ eşit hacim, su ağır
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", op=0.65)
    s.ekle(masa(60, 820, 1480, ayak=200))
    s.ekle(silindir(200, 820, h=520, seviye=6, renk=SU, s_boy=28), silindir(420, 820, h=520, seviye=6, renk=YAG, s_boy=28))
    s.ekle(etiket(200, 880, "su", 30), etiket(420, 880, "sıvı yağ", 30))
    tt, kk = terazi(900, 820, 0.8, 7, sol=[SISE(SU, "su")], sag=[SISE(YAG, "yağ")]); s.ekle(tt)
    s.ekle(etiket(kk[0][0], 880, "su", 30), etiket(kk[1][0], 880, "sıvı yağ", 30))
    s.ekle(kisi("ece_yan_duz", 1360, 1000, 430, ayna=True), kisi("kerem_yan_duz", 1500, 1000, 430, ayna=True))
    s.ekle(balon_yazi(560, 30, 520, ["İki sıvının hacmi", "eşittir."], 1340, 560, ad="Ece"))
    s.ekle(balon_yazi(1080, 220, 500, ["Sıvı yağın kütlesi", "sudan büyüktür."], 1480, 560, ad="Kerem"))
    kaydet(s, "P23")

def P24():  # kum yarım, talaş dolu
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", op=0.6)
    s.ekle(masa(330, 780, 940, ayak=220))
    tt, kk = terazi(800, 780, 0.85, -6, sol=[KAVANOZ(0.35, "kum", 150, 190)], sag=[KAVANOZ(1.0, "talas", 150, 190)]); s.ekle(tt)
    s.ekle(etiket(kk[0][0], 850, "kum", 32), etiket(kk[1][0], 850, "talaş", 32))
    s.ekle(kisi("yusuf_yan_duz", 200, 1000, 540))
    kaydet(s, "P24")

def P25():  # 2 araba = 8 küp
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_salon", op=0.5)
    s.ekle(masa(330, 760, 940, ayak=240))
    def sol(px, py, sc): return parca("oyuncak_araba2", px - 50 * sc, py + 2, yukseklik=80 * sc) + parca("oyuncak_araba2", px + 55 * sc, py + 2, yukseklik=80 * sc)
    tt, kk = terazi(800, 760, 0.85, 0, sol=[sol], sag=[KUP(8, 44)]); s.ekle(tt)
    s.ekle(kisi("kerem_yan_duz", 180, 1000, 540), kisi("ayse_yan_duz", 1430, 1000, 560, ayna=True))
    kaydet(s, "P25")

def P26():  # üç meyve suyu
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", op=0.6)
    s.ekle(masa(80, 820, 1440, ayak=200))
    for x, sev, ad in [(420, 6, "Ece"), (800, 9, "Kerem"), (1180, 4, "Ayşe")]:
        s.ekle(silindir(x, 820, h=600, seviye=sev, renk=MEYVE), etiket(x, 880, ad, 34))
        s.ekle(parca("meyve_suyu", x + 150, 820, yukseklik=110))
    kaydet(s, "P26")

def P27():  # pazar: kütle
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_market", op=0.4)
    s.ekle(masa(300, 740, 1000, ayak=260))
    def el(px, py, sc): return "".join(parca("elma", px + dx * sc, py + 2 - dy * sc, yukseklik=70 * sc) for dx, dy in [(-60, 0), (0, 0), (60, 0), (-30, 50), (30, 50)])
    def ag(px, py, sc): return AGIRLIK(90)(px - 50 * sc, py, sc) + AGIRLIK(60)(px + 40 * sc, py, sc) + AGIRLIK(40)(px + 95 * sc, py, sc)
    tt, kk = terazi(800, 740, 0.85, 0, sol=[el], sag=[ag]); s.ekle(tt)
    s.ekle(parca("meyve_sepeti", 1180, 742, yukseklik=140))
    s.ekle(kisi("esnaf_yan_gosteren", 1450, 1000, 800, ayna=True), kisi("ayse_yan_duz", 160, 1000, 530))
    kaydet(s, "P27")

def P28():  # hamur biçimleri silindirde
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", op=0.65)
    s.ekle(masa(80, 820, 1440, ayak=200))
    for x, b, ad in [(400, "top", "top hamur"), (800, "yilan", "yılan hamur"), (1200, "kup", "küp hamur")]:
        s.ekle(silindir(x, 820, h=600, w=130, seviye=7, icerik=[I_HAMUR(b)]), etiket(x, 880, ad, 32))
    s.ekle(etiket(800, 950, "Her silindirde önce su 4. çentikteydi.", 30, dolgu="#FFF6E0", kalin=False))
    kaydet(s, "P28")

def P29():  # limonata 7 (çift sayılar yazılı)
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_mutfak", op=0.45)
    s.ekle(masa(400, 820, 900, ayak=200))
    s.ekle(silindir(800, 820, h=640, w=150, seviye=7, renk=LIMON, adim=2, s_boy=34))
    s.ekle(parca("beherglas", 1080, 820, yukseklik=200), parca("elma", 560, 820, yukseklik=90) if False else "")
    s.ekle(kisi("ayse_yan_egilmis", 300, 1000, 560))
    kaydet(s, "P29")

def P30():  # elma=6 ; elma+armut=13
    W, H = 1600, 1000; s = Sahne(W, H)
    for k, (x0, bas, sol, n) in enumerate([(20, "1. tartı", [P_("elma", 140)], 6), (820, "2. tartı", [lambda px, py, sc: parca("elma", px - 50 * sc, py + 2, yukseklik=120 * sc) + parca("armut", px + 50 * sc, py + 2, yukseklik=150 * sc)], 13)]):
        s.ekle(rect(x0, 20, 760, 960, ["#F2F8FC", "#FDF6EA"][k], rx=14, sw=0), panel_cerceve(x0, 20, 760, 960))
        s.ekle(etiket(x0 + 380, 80, bas, 40, dolgu=["#BFDCEF", "#FBE38E"][k]))
        s.ekle(rect(x0 + 40, 840, 680, 22, "#E3C79B", sw=3))
        tt, kk = terazi(x0 + 380, 840, 0.8, 0, sol=sol, sag=[KUP(n, 44, satir=5)]); s.ekle(tt)
    kaydet(s, "P30")

def P31(): grafik("P31", ["Taş", "Mantar tıpa", "Cam bilye", "Silgi"], [("Kütle (birim küp)", [4, 1, 3, 2]), ("Hacim (çentik)", [2, 3, 1, 2])], "Ölçüm Sonuçları", "Ölçülen değer", ymax=6, renkler=["#F29E4C", "#4A7FC1"])

def P32():  # dört taş, farklı başlangıç
    W, H = 1600, 1000; s = Sahne(W, H)
    data = [("A", 3, 6, 90), ("B", 5, 7, 70), ("C", 2, 6, 110), ("D", 6, 8, 70)]
    renk = ["#F2F8FC", "#FDF6EA", "#F1F8EE", "#F6F0FA"]
    for k, (ad, b, e, tw) in enumerate(data):
        x0 = 16 + k * 396
        s.ekle(rect(x0, 16, 380, 968, renk[k], rx=14, sw=0), panel_cerceve(x0, 16, 380, 968))
        s.ekle(etiket(x0 + 190, 75, f"{ad} taşı", 38, dolgu="#FBE38E"))
        s.ekle(rect(x0 + 15, 800, 350, 20, "#E3C79B", sw=3))
        s.ekle(silindir(x0 + 120, 800, h=600, w=86, seviye=b, s_boy=24), silindir(x0 + 290, 800, h=600, w=86, seviye=e, icerik=[I_TAS(tw * 0.7)], s_boy=24))
        s.ekle(etiket(x0 + 115, 870, "önce", 28), etiket(x0 + 285, 870, "sonra", 28))
    kaydet(s, "P32")

def P33():  # ters bardak - hava
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", op=0.6)
    s.ekle(masa(330, 800, 940, ayak=200))
    # leğen
    s.ekle(path("M480,560 L540,800 L1060,800 L1120,560 Z", "#BFDCEF", sw=0, extra='opacity="0.9"'))
    s.ekle(rect(700, 470, 200, 260, "#FFFFFF", sw=0, extra='opacity="0.0"'))
    # ters bardak (içinde hava, su seviyesi bardak ağzının hemen içinde)
    s.ekle(f'<rect x="700" y="470" width="200" height="230" fill="#FFFFFF" opacity="0.85"/>')
    s.ekle(f'<rect x="700" y="690" width="200" height="40" fill="{SU}"/>')
    s.ekle(rect(745, 490, 110, 70, "#FFF6C8", rx=6, sw=2.5), yazi(800, 535, "kâğıt", 26))
    s.ekle(path("M700,730 L700,470 L900,470 L900,730", "none", sw=4))
    s.ekle(path("M460,540 L530,800 L1070,800 L1140,540", "none", sw=4))
    s.ekle(etiket(800, 760, "su", 28))
    s.ekle(kisi("yusuf_yan_duz", 200, 1000, 520), kisi("ece_yan_duz", 1430, 1000, 520, ayna=True))
    s.ekle(balon_yazi(20, 30, 560, ["Bardaktaki hava yer", "kapladığı için su", "giremedi."], 210, 480, ad="Yusuf"))
    s.ekle(balon_yazi(1020, 30, 560, ["Bardak boştu.", "Havanın hacmi yoktur."], 1420, 480, ad="Ece"))
    kaydet(s, "P33")

def P34():  # kitap = 2 kalemlik ; kalemlik = 5 küp
    W, H = 1600, 1000; s = Sahne(W, H)
    def ikikal(px, py, sc): return parca("kalemlik", px - 55 * sc, py + 2, yukseklik=100 * sc) + parca("kalemlik", px + 55 * sc, py + 2, yukseklik=100 * sc)
    for k, (x0, bas, sol, sag, es, eg) in enumerate([(20, "1. tartı", [P_("kitap_acik", 110)], [ikikal], "kitap", "2 kalemlik"), (820, "2. tartı", [P_("kalemlik", 110)], [KUP(5, 44)], "kalemlik", "birim küpler")]):
        s.ekle(rect(x0, 20, 760, 960, ["#F2F8FC", "#FDF6EA"][k], rx=14, sw=0), panel_cerceve(x0, 20, 760, 960))
        s.ekle(etiket(x0 + 380, 80, bas, 40, dolgu=["#BFDCEF", "#FBE38E"][k]))
        s.ekle(rect(x0 + 40, 820, 680, 22, "#E3C79B", sw=3))
        tt, kk = terazi(x0 + 380, 820, 0.8, 0, sol=sol, sag=sag); s.ekle(tt)
        s.ekle(etiket(kk[0][0], 900, es, 30), etiket(kk[1][0], 900, eg, 30))
    kaydet(s, "P34")

def kap_su(tur, x, zy):
    if tur == "tabak": return ellipse(x, zy - 30, 130, 30, SU, sw=3) + path(f"M{x-150},{zy-40} Q{x},{zy+40} {x+150},{zy-40}", "none", sw=4)
    if tur == "bardak": return rect(x - 55, zy - 100, 110, 100, SU, sw=0) + path(f"M{x-65},{zy-180} L{x-55},{zy} L{x+55},{zy} L{x+65},{zy-180}", "none", sw=4)
    if tur == "sise": return SISE(SU, "", 230)(x, zy, 1)

def P35():  # sıvı kap değiştirir
    W, H = 1600, 1000; s = Sahne(W, H)
    s.ekle(rect(20, 20, 1560, 960, "#F4F9FC", rx=14, sw=0), panel_cerceve(20, 20, 1560, 960))
    s.ekle(rect(40, 760, 1520, 22, "#E3C79B", sw=3))
    s.ekle(silindir(170, 760, h=560, seviye=6), numara(170, 830, "1", 34))
    for k, (tur, x) in enumerate([("tabak", 520), ("bardak", 820), ("sise", 1110)]):
        s.ekle(kap_su(tur, x, 760), numara(x, 830, f"{k+2}", 34))
    s.ekle(silindir(1430, 760, h=560, seviye=6), numara(1430, 830, "5", 34))
    for x1, x2 in [(240, 360), (650, 730), (920, 1020), (1200, 1340)]: s.ekle(ok(x1, 520, x2, 520))
    s.ekle(yazi(800, 920, "Ece suyu sırayla bu kaplara boşalttı.", 32, renk="#34507A"))
    kaydet(s, "P35")

def P36():  # su 2, +taş 5, +taş+bilye 6
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", op=0.65)
    s.ekle(masa(120, 820, 1360, ayak=200))
    def tb(x, alt, cw): return TAS(70)(x - 22, alt, 1) + circle(x + 32, alt - 18, 18, "#4A7FC1", sw=2.5)
    for x, sev, ic, et in [(420, 2, [], "yalnız su"), (800, 5, [I_TAS(70)], "su + taş"), (1180, 6, [tb], "su + taş + bilye")]:
        s.ekle(silindir(x, 820, h=600, seviye=sev, icerik=ic), etiket(x, 880, et, 32))
    kaydet(s, "P36")

def P37():  # dengesiz ölçüm, defter
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", op=0.6)
    s.ekle(masa(80, 780, 900, ayak=220))
    tt, kk = terazi(530, 780, 0.8, 8, sol=[P_("top_oyuncak", 110 / .8)], sag=[KUP(5, 44)]); s.ekle(tt)
    s.ekle(etiket(kk[0][0], 850, "top", 30), etiket(kk[1][0], 850, "5 birim küp", 30))
    s.ekle(defter(1020, 120, 540, ["Topun kütlesi:", "5 birim küp"], 36, baslik="Ayşe'nin defteri"))
    s.ekle(kisi("ayse_yan_duz", 1300, 1000, 500, ayna=True))
    kaydet(s, "P37")

def P38(): grafik("P38", ["1", "2", "3", "4"], [("", [5, 8, 11, 14])], "Kovanın Kütlesi", "Kütle (birim küp)", xbaslik="Kovaya konan bardak su sayısı", ymax=18, renkler=["#4A7FC1"], cizgi=True)

# ---------------- OYSS ----------------
def P39():  # oyuncak tablosu + terazi
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_salon", op=0.6)
    s.ekle(masa(60, 760, 860, ayak=240))
    tt, kk = terazi(490, 760, 0.8, 0, sol=[P_("oyuncak_araba2", 110)], sag=[KUP(6, 44)]); s.ekle(tt)
    s.ekle(tablo(980, 200, [300, 270], 90, ["Oyuncak", "Kütle"], [["araba", "6 birim küp"], ["top", "3 birim küp"], ["bebek", "4 birim küp"]], 32))
    s.ekle(parca("top_oyuncak", 1100, 760, yukseklik=110), parca("bebek_oyuncak", 1300, 760, yukseklik=150))
    s.ekle(rect(960, 760, 560, 22, "#E3C79B", sw=3))
    kaydet(s, "P39")

def P40():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", op=0.6)
    s.ekle(rect(0, 860, W, 140, "#E8E2D6", sw=0))
    iki_silindir(s, 600, 1080, 820, 3, 7, [I_BILYE(2, 26, "#6BAA5A")], "Bilyeler konmadan", "2 bilye konunca")
    s.ekle(kisi("kerem_yan_egilmis", 240, 990, 540))
    kaydet(s, "P40")

def P41():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", op=0.65)
    s.ekle(masa(250, 800, 1100, ayak=220))
    tasirma_duzenek(s, 620, 800, 0.78, 0.78, 3, lambda x, y, sc: rect(x - 45, y - 90, 90, 90, "#A7AFB8", rx=5, sw=3), silx=960)
    s.ekle(etiket(620, 860, "taşırma kabı", 30), etiket(980, 920, "dereceli silindir", 30))
    s.ekle(kisi("yusuf_yan_egilmis", 200, 1000, 520))
    kaydet(s, "P41")

def cubuk_terazi(cx, ust, egim, sol, sag):
    a = math.radians(egim); L = 300; c, si = math.cos(a), math.sin(a)
    o = line(cx, ust - 120, cx, ust, sw=3) + rect(cx - 200, ust - 140, 400, 24, "#8A5A35", sw=3)
    l = (cx - L * c, ust + L * si); r = (cx + L * c, ust - L * si)
    o += f'<line x1="{f(l[0])}" y1="{f(l[1])}" x2="{f(r[0])}" y2="{f(r[1])}" stroke="#8A5A35" stroke-width="16" stroke-linecap="round"/>'
    for (x, y), b in ((l, sol), (r, sag)):
        o += line(x, y, x, y + 60, sw=3) + b(x, y + 60)
    return o

def P42():
    W, H = 1600, 1000; s = Sahne(W, H)
    def sis(renk): return lambda x, y: ellipse(x, y + 95, 75, 95, renk, sw=3) + poly([(x - 9, y + 190), (x + 9, y + 190), (x, y + 178)], renk, sw=2)
    def pat(renk): return lambda x, y: path(f"M{x-30},{y+10} l15,40 l-20,25 l40,5 l10,-35 l20,30 Z", renk, sw=3)
    for k, (x0, bas, sg, q) in enumerate([(20, "Önce", sis("#4A7FC1"), False), (820, "Sonra", pat("#4A7FC1"), True)]):
        s.ekle(rect(x0, 20, 760, 960, ["#F2F8FC", "#FDF6EA"][k], rx=14, sw=0), panel_cerceve(x0, 20, 760, 960))
        s.ekle(etiket(x0 + 380, 80, bas, 40, dolgu=["#BFDCEF", "#FBE38E"][k]))
        s.ekle(cubuk_terazi(x0 + 380, 330, 0, sis("#D9574F"), sg))
        if q: s.ekle(etiket(x0 + 380, 700, "Çubuk nasıl durur?", 34, dolgu="#FFF3C4"))
    s.ekle(yazi(1200, 780, "Mavi balon iğneyle patlatıldı.", 30, renk="#34507A"))
    s.ekle(yazi(400, 780, "Çubuk yatay duruyor.", 30, renk="#34507A"))
    kaydet(s, "P42")

def P43():
    W, H = 1600, 1100; s = Sahne(W, H); zemin(s, "ap_lab", 1600, 1100, op=0.7)
    s.ekle(rect(80, 480, 1440, 26, "#E3C79B", rx=6, sw=3))
    for k, (x, m) in enumerate([(320, "su"), (640, "kum"), (960, "pamuk"), (1280, "boncuk")]):
        s.ekle(KAVANOZ(1.0, m, 170, 270)(x, 480, 1), numara(x, 545, "ABCD"[k], 32))
    s.ekle(tablo(320, 620, [220, 360, 380], 88, ["Şişe", "İçindeki madde", "Kütlesi"], [["A", "su", "10 birim küp"], ["B", "kum", "14 birim küp"], ["C", "pamuk", "2 birim küp"], ["D", "boncuk", "12 birim küp"]], 34))
    kaydet(s, "P43")

def P44():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_park", op=0.45)
    s.ekle(masa(380, 780, 840, ayak=220))
    tt, kk = terazi(800, 780, 0.85, -8, sol=[P_("top_oyuncak", 190)], sag=[AGIRLIK(80)]); s.ekle(tt)
    s.ekle(etiket(kk[0][0], 850, "plaj topu", 30), etiket(kk[1][0], 850, "metal ağırlık", 30))
    s.ekle(kisi("ayse_on_duz", 220, 1000, 520))
    s.ekle(balon_yazi(30, 30, 640, ["Büyük cisimlerin kütlesi", "her zaman büyüktür."], 230, 470, ad="Ayşe"))
    kaydet(s, "P44")

def P45(): grafik("P45", ["A şişesi", "B şişesi", "C şişesi", "D şişesi"], [("", [7, 4, 9, 5])], "Şişelerdeki Sıvıların Hacmi", "Hacim (çentik)", ymax=10, renkler=["#6BAA5A"])

def P46():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", op=0.6)
    s.ekle(masa(60, 760, 1480, ayak=240))
    tt, _ = terazi(270, 760, 0.55); s.ekle(tt, etiket(270, 820, "eşit kollu terazi", 26))
    s.ekle(KUP(8, 36)(540, 760, 1), etiket(540, 880, "birim küpler", 26))
    s.ekle(silindir(760, 760, h=440, w=100, seviye=4, s_boy=26, adim=2), etiket(760, 820, "dereceli silindir", 26))
    s.ekle(TAS(120)(980, 760, 1), etiket(980, 880, "taş", 26))
    s.ekle(parca("cetvel", 1170, 760, genislik=220), etiket(1170, 820, "cetvel", 26))
    s.ekle(parca("termometre", 1400, 760, yukseklik=280), etiket(1400, 880, "termometre", 26))
    kaydet(s, "P46")

def P47():
    W, H = 1600, 1000; s = Sahne(W, H)
    for k, b in enumerate(["top", "yilan", "kup"]):
        x0 = 20 + k * 527
        s.ekle(rect(x0, 20, 507, 960, ["#F2F8FC", "#FDF6EA", "#F1F8EE"][k], rx=14, sw=0), panel_cerceve(x0, 20, 507, 960))
        s.ekle(numara(x0 + 253, 90, f"{k+1}", 40))
        s.ekle(rect(x0 + 20, 800, 467, 20, "#E3C79B", sw=3))
        tt, kk = terazi(x0 + 253, 800, 0.55, 0, sol=[HAMUR(b, boy=0.7 / 0.55 * 0.8)], sag=[KUP(8, 34 / 0.55, satir=4)]); s.ekle(tt)
    kaydet(s, "P47")

def P48():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_mutfak", op=0.6)
    s.ekle(masa(60, 800, 1480, ayak=200))
    s.ekle(silindir(220, 800, h=520, seviye=5, renk=SU, s_boy=28), silindir(440, 800, h=520, seviye=5, renk=BAL, s_boy=28))
    s.ekle(etiket(220, 860, "su", 30), etiket(440, 860, "bal", 30))
    tt, kk = terazi(1000, 800, 0.85, -7, sol=[SISE(SU, "su")], sag=[SISE(BAL, "bal")]); s.ekle(tt)
    s.ekle(etiket(kk[0][0], 860, "su", 30), etiket(kk[1][0], 860, "bal", 30))
    s.ekle(yazi(1000, 940, "Özdeş şişelerde eşit hacimde su ve bal var.", 28, renk="#34507A"))
    kaydet(s, "P48")

def P49():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", op=0.65)
    s.ekle(masa(60, 820, 640, ayak=200))
    iki_silindir(s, 200, 520, 820, 2, 7, [I_TAS(90)], "B: önce", "B: sonra")
    s.ekle(defter(760, 80, 800, [], 34, baslik="Yusuf'un ölçümleri", renk="#FFFDF2") if False else "")
    s.ekle(rect(760, 120, 800, 600, "#FFFDF2", rx=12, sw=3), yazi(1160, 190, "Yusuf'un ölçüm tablosu", 36, kalin=True, renk="#34507A"))
    s.ekle(tablo(790, 230, [130, 200, 200, 210], 88, ["Taş", "Önce", "Sonra", "Hacim"], [["A", "3", "6", "3"], ["B", "2", "7", "4"], ["C", "4", "6", "2"]], 32))
    s.ekle(yazi(1160, 650, "(Değerler çentik olarak yazılmıştır.)", 26, renk="#5E6670"))
    s.ekle(kisi("yusuf_yan_duz", 1450, 1000, 260, ayna=True) if False else "")
    kaydet(s, "P49")

if __name__ == "__main__":
    ad = sys.argv[1:] or [k for k in sorted(globals()) if k.startswith("P") and k[1:].isdigit()]
    for k in ad: globals()[k]()
