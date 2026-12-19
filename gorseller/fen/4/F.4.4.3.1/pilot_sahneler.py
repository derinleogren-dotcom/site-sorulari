"""F.4.4.3.1 yeniden yazım görselleri (19.12.2026) — karma yol: kütüphane parçaları (karakter, arka plan, nesne) + kodla
çizilen ölçü düzenekleri (eşit kollu terazi, dereceli silindir, taşırma kabı), tablolar, balonlar ve yazılar.
Çalıştır:  python3 -I pilot_sahneler.py [P01 P02 ...]
Çıktı: bu klasöre F.4.4.3.1_Pxx.png (+ .svg)."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/vektor_cizim")
from vektorkit import Sahne, P
from vektorkit.kutuphane import parca, dizin
from vektorkit.core import rect, circle, ellipse, path, line, poly, f

OUT = os.path.dirname(os.path.abspath(__file__))
KOD = "F.4.4.3.1"
D = dizin()
FONT = "DejaVu Sans"
SU = "#9FD0EE"; YAG = "#F2D36B"; SUT = "#EFE6CF"; AYRAN = "#DCE8CF"; LIMON = "#F5E98A"; MEYVE = "#F4A64C"; BAL = "#E0A030"
KUP_R = ["#F29E4C", "#6BAA5A", "#4A7FC1", "#D9574F"]

def esc(t): return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def yazi(x, y, t, boy=44, anchor="middle", kalin=False, renk="#2B2B2B"):
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{FONT}" font-size="{boy}" text-anchor="{anchor}" '
            f'font-weight="{"bold" if kalin else "normal"}" fill="{renk}">{esc(t)}</text>')
def etiket(x, y, t, boy=40, dolgu="#FFFFFF", kalin=True, pad=16, renk="#2B2B2B"):
    """Ortası (x, y) olan yuvarlak köşeli etiket kutusu + yazı."""
    boy = boy * 1.15  # baskıda okunurluk
    w = len(str(t)) * boy * (0.68 if kalin else 0.6) + 2 * pad; h = boy * 1.45
    return rect(x - w / 2, y - h / 2, w, h, dolgu, rx=h / 3, sw=2.5) + yazi(x, y + boy * 0.36, t, boy, kalin=kalin, renk=renk)
def numara(x, y, n, r=40, dolgu="#F7C948"):
    return circle(x, y, r, dolgu, sw=3) + yazi(x, y + r * 0.42, n, r * 1.15, kalin=True)
def balon_yazi(x, y, w, satirlar, kx, ky, boy=44, dolgu="#FFFFFF", ad=None):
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
def tablo(x, y, sutun_w, satir_h, baslik, satirlar, boy=44, bas_renk="#15936B", zebra="#EAF6F1"):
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
def defter(x, y, w, satirlar, boy=44, baslik=None, renk="#FFFDF2"):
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

def silindir(x, zy, h=560, w=120, n=10, seviye=0.0, renk=SU, adim=1, icerik=(), soru=False, s_boy=34):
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


# ---------------- F.4.4.2.2 ek yardımcılar ----------------
def kaydet(s, kod):
    os.environ["VK_SVG"] = "0"   # yalnız 1600 px PNG (sahne kodu yeniden üretir)
    yol = os.path.join(OUT, f"{KOD}_{kod}"); s.kaydet(yol, png_genislik=1600); print("✓", kod)

def zemin(s, ap, W=1600, H=1000, op=0.55):
    arka(s, ap, W, H); solgun(s, 0, 0, W, H, op)

def paneller(s, n, W, H, basliklar, renkler=("#F2F8FC", "#FDF6EA", "#F1F8EE", "#F6F0FA"), bas_renk=("#BFDCEF", "#FBE38E", "#CDE8C4", "#E3D3F0"), m=20):
    pw = (W - m * (n + 1)) / n; xs = []
    for k in range(n):
        x0 = m + k * (pw + m); xs.append(x0)
        s.ekle(rect(x0, m, pw, H - 2 * m, renkler[k % 4], rx=14, sw=0), panel_cerceve(x0, m, pw, H - 2 * m))
        if basliklar[k]: s.ekle(etiket(x0 + pw / 2, m + 60, basliklar[k], 40, dolgu=bas_renk[k % 4]))
    return xs, pw

def kart(x, y, w, baslik, satirlar, boy=44, bas_renk="#4A7FC1", zemin_="#FFFFFF", vurgu=None):
    bh = boy * 1.7; rh = boy * 1.55; h = bh + rh * len(satirlar) + boy * 0.5
    o = rect(x, y, w, h, zemin_, rx=18, sw=3.5)
    o += f'<path d="M{f(x)},{f(y+bh)} L{f(x)},{f(y+18)} Q{f(x)},{f(y)} {f(x+18)},{f(y)} L{f(x+w-18)},{f(y)} Q{f(x+w)},{f(y)} {f(x+w)},{f(y+18)} L{f(x+w)},{f(y+bh)} Z" fill="{bas_renk}" stroke="#3A3A3A" stroke-width="3.5"/>'
    o += yazi(x + w / 2, y + bh / 2 + boy * 0.36, baslik, boy, kalin=True, renk="#FFFFFF")
    for i, t in enumerate(satirlar):
        yy = y + bh + rh * i + boy * 0.25
        if vurgu is not None and i == vurgu: o += rect(x + 10, yy, w - 20, rh - 6, "#FFF3C4", rx=8, sw=0)
        o += yazi(x + 28, yy + rh / 2 + boy * 0.36, t, boy, "start")
    return o, h

def grafik(kod, kategoriler, degerler, baslik, ybaslik, ymax=None, renk="#4A7FC1", boyut=(8, 5), adim=1):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=boyut, dpi=200)
    ax.bar(range(len(kategoriler)), degerler, 0.6, color=renk, edgecolor="#3A3A3A", linewidth=1.5, zorder=3)
    ax.set_xticks(range(len(kategoriler))); ax.set_xticklabels(kategoriler, fontsize=19)
    top = ymax or max(degerler) + 2
    ax.set_ylim(0, top); ax.set_yticks(range(0, top + 1, adim))
    ax.tick_params(axis="y", labelsize=18)
    ax.grid(axis="y", color="#D5DAE0", zorder=0); ax.set_axisbelow(True)
    ax.set_ylabel(ybaslik, fontsize=19); ax.set_title(baslik, fontsize=22, fontweight="bold", pad=12)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    fig.tight_layout(); yol = os.path.join(OUT, f"{KOD}_{kod}.png")
    fig.savefig(yol, facecolor="white"); plt.close(fig)
    from PIL import Image
    print("✓", kod)

def cubuk_terazi(cx, ust, egim, sol, sag, L=300):
    a = math.radians(egim); c, si = math.cos(a), math.sin(a)
    o = line(cx, ust - 120, cx, ust, sw=3) + rect(cx - 200, ust - 140, 400, 24, "#8A5A35", sw=3)
    l = (cx - L * c, ust + L * si); r = (cx + L * c, ust - L * si)
    o += f'<line x1="{f(l[0])}" y1="{f(l[1])}" x2="{f(r[0])}" y2="{f(r[1])}" stroke="#8A5A35" stroke-width="16" stroke-linecap="round"/>'
    o += circle(cx, ust, 12, "#F7C948", sw=3)
    for (x, y), b in ((l, sol), (r, sag)):
        o += line(x, y, x, y + 60, sw=3) + b(x, y + 60)
    return o
def B_SIS(renk, r=75):
    return lambda x, y: ellipse(x, y + r * 1.25, r, r * 1.25, renk, sw=3) + poly([(x - 9, y + r * 2.5 + 12), (x + 9, y + r * 2.5 + 12), (x, y + r * 2.5)], renk, sw=2) + ellipse(x - r * .35, y + r * .7, r * .15, r * .25, "#FFFFFF", sw=0, extra='opacity="0.5"')
def B_SONUK(renk):
    return lambda x, y: path(f"M{f(x-14)},{f(y)} q-16,40 -6,80 q10,30 20,0 q12,-40 0,-80 Z", renk, sw=3)
def B_IKI(renk, r=62):
    return lambda x, y: B_SIS(renk, r)(x - r * 0.95, y + 20) + B_SIS(renk, r)(x + r * 0.95, y + 20) + line(x, y, x - r * .95, y + 20, sw=3) + line(x, y, x + r * .95, y + 20, sw=3)

def bardak_ters(x, ust, w=170, h=230, su_ic=30, kagit=True, islak=False, delik=False):
    """Ağzı aşağı bardak: ust = bardak tabanı (yukarıda). su_ic: bardağa giren suyun yüksekliği."""
    alt = ust + h; o = ""
    o += f'<rect x="{f(x-w/2)}" y="{f(ust)}" width="{f(w)}" height="{f(h)}" fill="#FFFFFF" opacity="0.85"/>'
    if su_ic: o += f'<rect x="{f(x-w/2)}" y="{f(alt-su_ic)}" width="{f(w)}" height="{f(su_ic)}" fill="{SU}"/>'
    if kagit:
        o += rect(x - w * 0.36, ust + 8, w * 0.72, 62, "#9FD0EE" if islak else "#FFF6C8", rx=6, sw=2.5)
        if islak:
            for dx, dy in [(-30, 20), (10, 40), (35, 18)]: o += circle(x + dx, ust + 8 + dy, 9, "#4A7FC1", sw=0, extra='opacity="0.6"')
    o += path(f"M{f(x-w/2+6)},{f(alt)} L{f(x-w/2)},{f(ust)} L{f(x+w/2)},{f(ust)} L{f(x+w/2-6)},{f(alt)}", "none", sw=4)
    if delik: o += rect(x - 12, ust - 4, 24, 10, "#FFFFFF", sw=2)
    return o
def legen(x, zy, w=620, h=260, su=0.8):
    o = path(f"M{f(x-w/2+40)},{f(zy-h*su)} L{f(x-w/2+60)},{f(zy)} L{f(x+w/2-60)},{f(zy)} L{f(x+w/2-40)},{f(zy-h*su)} Z", "#BFDCEF", sw=0, extra='opacity="0.9"')
    return o, path(f"M{f(x-w/2)},{f(zy-h)} L{f(x-w/2+60)},{f(zy)} L{f(x+w/2-60)},{f(zy)} L{f(x+w/2)},{f(zy-h)}", "none", sw=4)

def karpuz(x, zy, w=300):
    h = w * 0.72; o = ellipse(x, zy - h / 2, w / 2, h / 2, "#4E9A3F", sw=3)
    for k in range(-2, 3): o += path(f"M{f(x+k*w*0.14)},{f(zy-h+6)} Q{f(x+k*w*0.2)},{f(zy-h/2)} {f(x+k*w*0.14)},{f(zy-6)}", "none", sw=9, extra='style="stroke:#2F6B2A"')
    return o
def silgi(x, zy, w=150, renk="#F2A7C3"):
    return rect(x - w / 2, zy - w * 0.45, w, w * 0.45, renk, rx=12, sw=3) + rect(x - w / 2, zy - w * 0.45, w * 0.4, w * 0.45, "#7DB3E0", rx=10, sw=3)
def isik_konisi(x, y, x1, x2, zy, op=0.45):
    return f'<polygon points="{f(x)},{f(y)} {f(x1)},{f(zy)} {f(x2)},{f(zy)}" fill="#FFE680" opacity="{op}"/>'
def akvaryum(x, zy, w=300, h=220):
    o = rect(x - w / 2 + 5, zy - h * 0.85, w - 10, h * 0.85, SU, sw=0)
    o += parca("balik", x - 50, zy - 60, yukseklik=70) + parca("balik", x + 60, zy - 110, yukseklik=55, ayna=True)
    o += f'<rect x="{f(x-w/2)}" y="{f(zy-h)}" width="{f(w)}" height="{f(h)}" fill="none" stroke="#3A3A3A" stroke-width="4" rx="8"/>'
    return o
def kutu(x, zy, w, h, renk, harf, boy=56):
    return rect(x - w / 2, zy - h, w, h, renk, rx=8, sw=3) + yazi(x, zy - h / 2 + boy * 0.36, harf, boy, kalin=True, renk="#FFFFFF")
def KUTU(w, h, renk, harf): return lambda px, py, s: kutu(px, py, w * s, h * s, renk, harf, 56 * s)
def sonuk_top(px, py, s): return ellipse(px, py - 22 * s, 85 * s, 22 * s, "#E8604C", sw=3) + path(f"M{f(px-60*s)},{f(py-30*s)} q60,-14 120,0", "none", sw=2)
def sisik_top(r=70):
    return lambda px, py, s: circle(px, py - r * s, r * s, "#E8604C", sw=3) + path(f"M{f(px-r*s)},{f(py-r*s)} Q{f(px)},{f(py-r*s*0.4)} {f(px+r*s)},{f(py-r*s)}", "none", sw=3) + path(f"M{f(px)},{f(py-2*r*s)} Q{f(px-r*s*0.5)},{f(py-r*s)} {f(px)},{f(py)}", "none", sw=3)

def siringa(x0, y, L, piston, parmak=True, it=False):
    """Yatay şırınga: x0 sol uç, y orta çizgi, L gövde uzunluğu, piston: pistonun gövdedeki konumu (0..1)."""
    h = 110; o = ""
    px = x0 + L * piston
    o += rect(px, y - h / 2 + 6, x0 + L - px, h - 12, "#DDF0FA", sw=0)
    for k in range(1, 10):
        xx = x0 + L * k / 10; o += line(xx, y - h / 2, xx, y - h / 2 + 28, sw=3)
    o += f'<rect x="{f(x0)}" y="{f(y-h/2)}" width="{f(L)}" height="{f(h)}" fill="#FFFFFF" fill-opacity="0.25" stroke="#3A3A3A" stroke-width="4" rx="8"/>'
    o += rect(x0 - 30, y - h / 2 - 30, 30, h + 60, "#C9D3DD", rx=6, sw=3)
    o += rect(x0 + L, y - 18, 60, 36, "#DDF0FA", sw=3)
    o += rect(px - 26, y - h / 2 + 4, 26, h - 8, "#5E6670", rx=4, sw=3)
    o += rect(px - 380, y - 12, 380, 24, "#A7B6C6", sw=3)
    o += rect(px - 410, y - 60, 30, 120, "#7F98B3", rx=6, sw=3)
    if parmak:
        o += rect(x0 + L + 95, y - 30, 140, 60, "#F2C29B", rx=26, sw=3) + ellipse(x0 + L + 85, y, 40, 30, "#F2C29B", sw=3)
    if it: o += ok(px - 380, y - 110, px - 200, y - 110, k=9, uc=30)
    return o


# ======================= F.4.4.3.1 ek yardımcılar =======================
SABUN = "#B9E3C6"; SIRKE = "#F3E7B0"; KETCAP = "#D9473F"; GAZ_MOR = "#C9A7E0"; KUM_R = "#E2C27A"
TIK = "✓"; CARPI = "✗"
def bardak(x, zy, w=130, h=200, sivi=0.0, renk=SU, icerik=""):
    """Hafif konik şeffaf bardak; sivi: doluluk oranı (0..1)."""
    o = ""
    if sivi > 0:
        sh = (h - 10) * sivi; t = 6 * (sh / h)
        o += f'<path d="M{f(x-w/2+8+0)},{f(zy-4)} L{f(x+w/2-8)},{f(zy-4)} L{f(x+w/2-8+t)},{f(zy-4-sh)} L{f(x-w/2+8-t)},{f(zy-4-sh)} Z" fill="{renk}"/>'
    o += icerik
    o += f'<path d="M{f(x-w/2)},{f(zy-h)} L{f(x-w/2+8)},{f(zy)} L{f(x+w/2-8)},{f(zy)} L{f(x+w/2)},{f(zy-h)}" fill="#DDEFF7" fill-opacity="0.2" stroke="#3A3A3A" stroke-width="4" stroke-linejoin="round"/>'
    return o
def kase(x, zy, w=260, h=120, sivi=0.0, renk=SU):
    o = ""
    if sivi > 0:
        yy = zy - h * sivi
        hw = w / 2 * (0.55 + 0.45 * sivi)
        o += f'<path d="M{f(x-hw)},{f(yy)} Q{f(x-w*0.3)},{f(zy)} {f(x)},{f(zy)} Q{f(x+w*0.3)},{f(zy)} {f(x+hw)},{f(yy)} Z" fill="{renk}"/>'
    o += f'<path d="M{f(x-w/2)},{f(zy-h)} Q{f(x-w*0.42)},{f(zy+4)} {f(x)},{f(zy)} Q{f(x+w*0.42)},{f(zy+4)} {f(x+w/2)},{f(zy-h)}" fill="none" stroke="#3A3A3A" stroke-width="4"/>'
    o += line(x - w / 2 - 6, zy - h, x + w / 2 + 6, zy - h, sw=4)
    return o
def sise(x, zy, h=260, renk=SU, doluluk=0.7, kapak="#5E6670", w=None):
    w = w or h * 0.4; o = ""
    if doluluk > 0:
        sh = h * 0.68 * doluluk
        o += rect(x - w / 2 + 5, zy - sh - 3, w - 10, sh, renk, rx=6, sw=0)
    o += path(f"M{f(x-w/2)},{f(zy)} L{f(x-w/2)},{f(zy-h*0.7)} Q{f(x-w/2)},{f(zy-h*0.8)} {f(x-w*0.18)},{f(zy-h*0.86)} L{f(x-w*0.18)},{f(zy-h)} L{f(x+w*0.18)},{f(zy-h)} L{f(x+w*0.18)},{f(zy-h*0.86)} Q{f(x+w/2)},{f(zy-h*0.8)} {f(x+w/2)},{f(zy-h*0.7)} L{f(x+w/2)},{f(zy)} Z", "#DDEFF7", sw=4, extra='fill-opacity="0.2"')
    o += rect(x - w * 0.22, zy - h - 18, w * 0.44, 20, kapak, rx=4, sw=2.5)
    return o
def tepsi(x, zy, w=340, h=40, renk="#C9D3DD"):
    return path(f"M{f(x-w/2)},{f(zy-h)} L{f(x-w/2+25)},{f(zy)} L{f(x+w/2-25)},{f(zy)} L{f(x+w/2)},{f(zy-h)}", renk, sw=4)
def tepsi_su(x, zy, w=340, h=40, renk=SU):
    return rect(x - w / 2 + 26, zy - 16, w - 52, 13, renk, sw=0) + tepsi(x, zy, w, h, "none")
def yigin(x, zy, w=160, h=80, renk=KUM_R, tane="#B08A4A"):
    o = path(f"M{f(x-w/2)},{f(zy)} Q{f(x)},{f(zy-h*2)} {f(x+w/2)},{f(zy)} Z", renk, sw=3)
    for i in range(14):
        a = (i * 37 % 100) / 100; b = (i * 61 % 100) / 100
        o += circle(x - w * 0.3 + a * w * 0.6, zy - 8 - b * h * 0.7, 4, tane, sw=0)
    return o
def akis(x1, y1, x2, y2, renk=SU, k=16):
    mx = (x1 + x2) / 2 + 30
    return f'<path d="M{f(x1)},{f(y1)} Q{f(mx)},{f(y1)} {f(x2)},{f(y2)}" fill="none" stroke="{renk}" stroke-width="{k}" stroke-linecap="round"/>'
def birikinti(x, y, rx, ry, seed=0, renk=SU):
    import random
    r = random.Random(seed); n = 9; pts = []
    for i in range(n):
        a = 2 * math.pi * i / n; k = 0.75 + 0.45 * r.random()
        pts.append((x + rx * k * math.cos(a), y + ry * k * math.sin(a)))
    d = f"M{f(pts[0][0])},{f(pts[0][1])} "
    for i in range(n):
        p0 = pts[i]; p1 = pts[(i + 1) % n]
        d += f"Q{f(p0[0] + (p1[0]-p0[0])*0.0 + (p0[0]-x)*0.15)},{f(p0[1] + (p0[1]-y)*0.15)} {f((p0[0]+p1[0])/2)},{f((p0[1]+p1[1])/2)} "
    d += "Z"
    return path(d, renk, sw=3)
def isaret(x, y, ok_mu, boy=60):
    return yazi(x, y + boy * 0.36, TIK if ok_mu else CARPI, boy, kalin=True, renk="#2E8B3A" if ok_mu else "#C8372D")
def tablo2(x, y, sutun_w, satir_h, baslik, satirlar, boy=44, bas_renk="#15936B", zebra="#EAF6F1", bas_boy=None):
    """tablo + hücre değeri True/False ise ✓/✗ çizer; ilk sütun sola yaslı."""
    bas_boy = bas_boy or boy
    o = ""; X = [x]
    for w in sutun_w: X.append(X[-1] + w)
    o += rect(x, y, sum(sutun_w), satir_h, bas_renk, sw=2.5)
    for i, b in enumerate(baslik):
        o += yazi((X[i] + X[i + 1]) / 2, y + satir_h / 2 + bas_boy * 0.36, b, bas_boy, kalin=True, renk="#FFFFFF")
    for r, row in enumerate(satirlar):
        yy = y + satir_h * (r + 1)
        o += rect(x, yy, sum(sutun_w), satir_h, zebra if r % 2 else "#FFFFFF", sw=2.5)
        for i, c in enumerate(row):
            if isinstance(c, bool): o += isaret((X[i] + X[i + 1]) / 2, yy + satir_h / 2, c, boy * 1.3)
            elif i == 0: o += yazi(X[i] + 22, yy + satir_h / 2 + boy * 0.36, c, boy, "start")
            else: o += yazi((X[i] + X[i + 1]) / 2, yy + satir_h / 2 + boy * 0.36, c, boy)
    for xx in X[1:-1]: o += line(xx, y, xx, y + satir_h * (len(satirlar) + 1), sw=2.5)
    return o
def siringa2(x0, y, L, piston, dolgu="#DDF0FA", tane=None, parmak=True, it=False):
    h = 110; o = ""
    px = x0 + L * piston
    o += rect(px, y - h / 2 + 6, x0 + L - px, h - 12, dolgu, sw=0)
    if tane:
        for i in range(int((x0 + L - px) / 16)):
            o += circle(px + 10 + i * 16, y - 30 + (i * 37 % 60), 4, tane, sw=0)
    for k in range(1, 10):
        xx = x0 + L * k / 10; o += line(xx, y - h / 2, xx, y - h / 2 + 28, sw=3)
    o += f'<rect x="{f(x0)}" y="{f(y-h/2)}" width="{f(L)}" height="{f(h)}" fill="#FFFFFF" fill-opacity="0.2" stroke="#3A3A3A" stroke-width="4" rx="8"/>'
    o += rect(x0 - 26, y - h / 2 - 24, 26, h + 48, "#C9D3DD", rx=6, sw=3)
    o += rect(x0 + L, y - 18, 50, 36, dolgu, sw=3)
    o += rect(px - 24, y - h / 2 + 4, 24, h - 8, "#5E6670", rx=4, sw=3)
    o += rect(px - 300, y - 12, 300, 24, "#A7B6C6", sw=3)
    o += rect(px - 326, y - 52, 26, 104, "#7F98B3", rx=6, sw=3)
    if parmak:
        o += rect(x0 + L + 80, y - 28, 120, 56, "#F2C29B", rx=26, sw=3) + ellipse(x0 + L + 72, y, 36, 28, "#F2C29B", sw=3)
    if it: o += ok(px - 330, y - 90, px - 170, y - 90, k=9, uc=30)
    return o
def foto(x, y, w, h, ic, no=None):
    """Polaroid fotoğraf çerçevesi; ic: (x,y,w,h)->svg"""
    o = rect(x, y, w, h, "#FFFFFF", rx=6, sw=3)
    o += f'<g><clipPath id="ft{int(x)}{int(y)}"><rect x="{f(x+16)}" y="{f(y+16)}" width="{f(w-32)}" height="{f(h-90)}"/></clipPath><g clip-path="url(#ft{int(x)}{int(y)})">' + ic(x + 16, y + 16, w - 32, h - 90) + "</g></g>"
    o += f'<rect x="{f(x+16)}" y="{f(y+16)}" width="{f(w-32)}" height="{f(h-90)}" fill="none" stroke="#3A3A3A" stroke-width="2"/>'
    if no is not None: o += numara(x + w / 2, y + h - 40, no, 32)
    return o
def kucuk_kart(x, y, w, h, metin, renk="#FFFFFF", boy=42, aci=0):
    cx, cy = x + w / 2, y + h / 2
    g = rect(x, y, w, h, renk, rx=12, sw=3) + yazi(cx, cy + boy * 0.36, metin, boy, kalin=True)
    return f'<g transform="rotate({aci} {f(cx)} {f(cy)})">{g}</g>' if aci else g
def raptiye(x, y, renk="#D9574F"): return circle(x, y, 11, renk, sw=2)

# ================================ SAHNELER =====================================
def P01():  # kahvaltı masası, numaralı maddeler
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_mutfak", W, H, 0.5)
    s.ekle(masa(250, 700, 1100, ayak=300))
    s.ekle(parca("ekmek", 400, 702, yukseklik=120), numara(400, 790, "1"))
    s.ekle(parca("peynir_dilim", 640, 702, yukseklik=110), numara(640, 790, "2"))
    s.ekle(parca("sut_bardak", 880, 702, yukseklik=210), numara(880, 790, "3"))
    s.ekle(parca("tereyagi_paket", 1140, 702, yukseklik=100), numara(1140, 790, "4"))
    s.ekle(kisi("kerem_yan_duz", 130, 1000, 560), kisi("anne_yan_gosteren", 1470, 1000, 860, ayna=True))
    kaydet(s, "P01")

def P02():  # aynı su farklı kaplarda, silindire geri dökülünce hep 6
    W, H = 1600, 1150; s = Sahne(W, H)
    xs, pw = paneller(s, 4, W, H, ["Başta", "Kâse", "Şişe", "Tepsi"])
    for k, x0 in enumerate(xs):
        cx = x0 + pw / 2
        if k == 1: s.ekle(kase(cx, 360, 280, 130, 0.55))
        if k == 2: s.ekle(sise(cx, 380, 250, SU, 0.75))
        if k == 3: s.ekle(tepsi_su(cx, 330, 320, 40))
        if k: s.ekle(ok(cx, 410, cx, 480, k=8))
        s.ekle(silindir(cx + 20, 1060, h=540, w=110, n=8, seviye=6))
    kaydet(s, "P02")

def P03():  # taş ve su: bardaktan tabağa
    W, H = 1600, 720; s = Sahne(W, H)
    xs, pw = paneller(s, 2, W, H, ["Taş", "Su"])
    for k, x0 in enumerate(xs):
        a, b = x0 + 190, x0 + pw - 190
        s.ekle(rect(x0 + 20, 520, pw - 40, 24, "#E3C79B", sw=3))
        if k == 0:
            s.ekle(bardak(a, 520, 220, 330, icerik=TAS(150)(a, 516, 1)))
            s.ekle(tepsi(b, 520, 360, 44), TAS(150)(b, 504, 1))
        else:
            s.ekle(bardak(a, 520, 220, 330, sivi=0.6))
            s.ekle(rect(b - 155, 496, 310, 20, SU, sw=0), tepsi(b, 520, 360, 44, "none"))
        s.ekle(ok(a + 130, 340, b - 130, 340, k=9))
        s.ekle(etiket(a, 620, "bardakta", 42), etiket(b, 620, "tepside", 42))
    kaydet(s, "P03")

def P04():  # Ayşe'nin gözlem tablosu (✓/✗)
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.75)
    s.ekle(yazi(645, 110, "Ayşe'nin gözlem tablosu", 52, kalin=True, renk="#34507A"))
    s.ekle(tablo2(30, 170, [380, 350, 350, 150], 150, ["Madde", "Şekli belirli", "Hacmi belirli", "Akar"],
                  [["tahta küp", True, True, False], ["zeytinyağı", False, True, True], ["balondaki hava", False, False, True]], 44))
    for y_, ad, h_ in [(470, "tahta_blok", 60), (620, "zeytinyagi_sise", 120), (770, "balon", 120)]:
        pass
    s.ekle(kisi("ayse_yan_gosteren" if "ayse_yan_gosteren" in D else "ayse_on_gosteren", 1440, 1000, 640, ayna=True))
    kaydet(s, "P04")

def P05():  # Kerem'in tablosu: taşta hata
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_kutuphane", W, H, 0.75)
    s.ekle(yazi(620, 100, "Kerem'in çalışma kâğıdı", 52, kalin=True, renk="#34507A"))
    s.ekle(tablo2(20, 150, [330, 590, 280], 140, ["Madde", "Kabın şeklini alır mı?", "Akar mı?"],
                  [["buz küpü", "Hayır", "Hayır"], ["süt", "Evet", "Evet"], ["su buharı", "Evet", "Evet"], ["taş", "Evet", "Hayır"]], 44, bas_renk="#4A7FC1", zebra="#EAF1FA"))
    s.ekle(kisi("kerem_yan_oturan" if "kerem_yan_oturan" in D else "kerem_yan_duz", 1420, 1000, 520, ayna=True))
    kaydet(s, "P05")

def P06():  # ev krokisi: kek kokusu
    W, H = 1600, 1050; s = Sahne(W, H, zemin="#FBF8F1")
    s.ekle(yazi(800, 70, "Evin krokisi", 52, kalin=True, renk="#34507A"))
    duvar = "#5E6670"
    oda = [(80, 110, 560, 420, "Mutfak", "#FFF1D6"), (640, 110, 880, 420, "Salon", "#EAF3E3"), (80, 530, 560, 420, "Banyo", "#E3F0F7"), (640, 530, 880, 420, "Çocuk odası", "#F4EAF6")]
    for x, y, w, h, ad, r in oda:
        s.ekle(rect(x, y, w, h, r, sw=0))
    for x, y, w, h, ad, r in oda:
        s.ekle(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{duvar}" stroke-width="12"/>')
    # açık kapılar (duvarda boşluk)
    for x, y, w, h in [(634, 260, 12, 140), (900, 524, 160, 12), (300, 524, 140, 12)]:
        s.ekle(rect(x, y, w, h, "#FBF8F1", sw=0))
    s.ekle(etiket(360, 170, "Mutfak", 44, dolgu="#FBE38E"), etiket(1080, 170, "Salon", 44, dolgu="#CDE8C4"),
           etiket(360, 590, "Banyo", 44, dolgu="#BFDCEF"), etiket(1080, 590, "Çocuk odası", 44, dolgu="#E3D3F0"))
    s.ekle(parca("kek", 250, 430, yukseklik=150))
    for x, y, ad, dk in [(470, 380, "Anne", "1. dakika"), (1080, 360, "Kerem", "3. dakika"), (1080, 780, "Ece", "6. dakika")]:
        s.ekle(etiket(x, y, ad, 42, dolgu="#FFFFFF"), etiket(x, y + 75, dk, 42, dolgu="#FFF3C4", kalin=False))
    s.ekle(rect(110, 980, 1380, 0, "#FFFFFF", sw=0))
    s.ekle(yazi(800, 1030, "Sarı kutular: kokuyu duydukları zaman", 42, renk="#34507A"))
    kaydet(s, "P06")

def P07():  # eşleştirme kartları
    W, H = 1600, 1050; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.8)
    def nesne(k, cx, zy):
        if k == 0: return parca("tahta_blok", cx, zy, yukseklik=110)
        if k == 1: return parca("bal_kavanoz", cx - 70, zy, yukseklik=170) + ellipse(cx + 80, zy - 14, 95, 18, BAL, sw=3)
        return parca("balon", cx, zy, yukseklik=230)
    for k in range(3):
        x0 = 40 + k * 520
        s.ekle(rect(x0, 40, 480, 400, "#FFFFFF", rx=18, sw=3.5), nesne(k, x0 + 240, 380), numara(x0 + 50, 90, f"{k+1}", 40))
    ad = ["tahta blok", "bal", "balondaki hava"]
    for k in range(3): s.ekle(etiket(40 + k * 520 + 240, 470, ad[k], 40))
    kt = [("a", ["Şekli ve hacmi", "belirlidir."]), ("b", ["Kabın şeklini alır,", "hacmi belirlidir."]), ("c", ["Bulunduğu yerin", "tamamını doldurur."])]
    for k, (h_, sat) in enumerate(kt):
        x0 = 40 + k * 520
        o, hh = kart(x0, 580, 480, f"{h_})", sat, 42, bas_renk=["#F29E4C", "#4A7FC1", "#8A6BB8"][k]); s.ekle(o)
    kaydet(s, "P07")

def P08():  # bal tartışması
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.6)
    s.ekle(masa(520, 700, 560, ayak=300))
    s.ekle(parca("bal_kavanoz", 660, 702, yukseklik=190), ellipse(920, 690, 130, 14, "#FFFFFF", sw=3), ellipse(915, 684, 90, 9, BAL, sw=2))
    s.ekle(parca("kasik", 990, 660, yukseklik=120, aci=30))
    s.ekle(kisi("ece_yan_duz", 200, 1000, 470), kisi("kerem_on_duz", 1220, 1000, 470), kisi("yusuf_yan_duz", 1460, 1000, 520, ayna=True))
    s.ekle(balon_yazi(20, 30, 460, ["Bal yavaş akar", "ama sıvıdır."], 200, 520, ad="Ece"))
    s.ekle(balon_yazi(520, 30, 500, ["Bal yavaş aktığı", "için katıdır."], 1200, 520, ad="Kerem"))
    s.ekle(balon_yazi(1110, 250, 470, ["Bal, kabın", "şeklini alır."], 1460, 470, ad="Yusuf"))
    kaydet(s, "P08")

def P09():  # şırınga deneyi + tablo
    W, H = 1600, 1150; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.75)
    rows = [("hava", 0.5, "#DDF0FA", None), ("su", 0.1, SU, None), ("kum", 0.1, KUM_R, "#A9844A")]
    for k, (ad, p, d, t) in enumerate(rows):
        y = 120 + k * 210
        s.ekle(siringa2(760, y, 520, p, d, t, True, True))
        s.ekle(etiket(190, y, f"{k+1}. şırınga", 40, dolgu="#FFF3C4"))
    tb = [["1. şırınga", "hava", "4"], ["2. şırınga", "su", "0"], ["3. şırınga", "kum", "0"]]
    s.ekle(tablo2(100, 690, [380, 380, 640], 110, ["Şırınga", "İçindeki", "İlerleme (çentik)"], tb, 44))
    kaydet(s, "P09")

def P10(): grafik("P10", ["Dar bardak", "Kâse", "Sürahi", "Tepsi"], [9, 4, 6, 1], "Kaplardaki Suyun Yüksekliği", "Yükseklik (cm)", ymax=10, renk="#4A7FC1")

def raf_urun(tur, x, zy, ad, renk):
    if tur == "torba":
        o = path(f"M{f(x-110)},{f(zy)} L{f(x-100)},{f(zy-240)} L{f(x-80)},{f(zy-275)} L{f(x+80)},{f(zy-275)} L{f(x+100)},{f(zy-240)} L{f(x+110)},{f(zy)} Z", renk, sw=3.5)
        o += line(x - 100, zy - 240, x + 100, zy - 240, sw=3)
        for i in range(10): o += circle(x - 70 + (i * 37 % 140), zy - 40 - (i * 53 % 160), 6, "#C9B38A", sw=0)
    else:
        o = sise(x, zy, 300, renk, 0.85, w=120)
    return o + etiket(x, zy + 62, ad, 40, dolgu="#FFF3C4")
def P11():  # market rafı
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_market", W, H, 0.55)
    s.ekle(rect(60, 40, 1090, 940, "#C99B6A", rx=10, sw=4), rect(85, 65, 1040, 890, "#F6EBDD", sw=3))
    for yy in (430, 860): s.ekle(rect(75, yy, 1060, 26, "#8A5A35", sw=3))
    s.ekle(raf_urun("torba", 340, 430, "pirinç", "#F4F1E8"), raf_urun("sise", 860, 430, "zeytinyağı", YAG))
    s.ekle(raf_urun("sise", 340, 860, "sirke", SIRKE), raf_urun("torba", 860, 860, "toz şeker", "#FFFFFF"))
    s.ekle(kisi("ayse_yan_duz", 1330, 1000, 560, ayna=True), parca("alisveris_sepeti", 1480, 1000, yukseklik=170))
    kaydet(s, "P11")

def P12():  # toz şeker ve su dökülünce
    W, H = 1600, 1000; s = Sahne(W, H)
    xs, pw = paneller(s, 2, W, H, ["Toz şeker", "Su"])
    for k, x0 in enumerate(xs):
        cx = x0 + pw / 2
        s.ekle(tepsi(cx - 120, 760, 380, 40))
        s.ekle(f'<g transform="rotate(115 {f(cx-260)} {f(330)})">' + bardak(cx - 260, 400, 130, 180, sivi=0.5 if k else 0.0, renk=SU, icerik="" if k else yigin(cx - 260, 396, 100, 30, "#FFFFFF", "#C9CDD2")) + "</g>")
        s.ekle(akis(cx - 190, 380, cx - 120, 730, SU if k else "#F4F6F8", 14 if k else 10))
        if k == 0:
            s.ekle(yigin(cx - 120, 755, 260, 110, "#FFFFFF", "#C9CDD2"))
            s.ekle(circle(cx + 220, 330, 140, "#FFFFFF", sw=5), line(cx + 320, 430, cx + 380, 500, sw=16))
            for i, (dx, dy) in enumerate([(-60, -40), (20, -60), (60, 10), (-20, 30), (-80, 40), (40, 70)]):
                s.ekle(rect(cx + 220 + dx - 22, 330 + dy - 22, 44, 44, "#F4F6F8", rx=4, sw=2.5, extra=f'transform="rotate({i*17} {f(cx+220+dx)} {f(330+dy)})"'))
            s.ekle(etiket(cx + 220, 520, "büyüteçle", 38))
            s.ekle(parca("kup_seker", cx - 200, 320, yukseklik=1) if False else "")
        else:
            s.ekle(rect(cx - 120 - 165, 738, 330, 20, SU, sw=0), tepsi(cx - 120, 760, 380, 40, "none"))
        s.ekle(etiket(cx - 120, 840, "tepsiye döküldü", 38))
    s.ekle(kisi("ayse_yan_egilmis", 1440, 1000, 380, ayna=True))
    kaydet(s, "P12")
def pompa(x, zy, h=330, it=True):
    o = rect(x - 30, zy - h, 60, h, "#4A7FC1", rx=10, sw=3) + rect(x - 70, zy - 14, 140, 14, "#5E6670", rx=4, sw=3)
    o += rect(x - 8, zy - h - 70, 16, 70, "#A7B6C6", sw=2.5) + rect(x - 70, zy - h - 92, 140, 26, "#2F3A48", rx=10, sw=3)
    if it: o += ok(x + 110, zy - h - 120, x + 110, zy - h - 20, k=8)
    return o
def P13():  # bisiklet pompası
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_okul_bahce", W, H, 0.5)
    s.ekle(parca("bisiklet", 420, 960, yukseklik=430))
    s.ekle(pompa(780, 960, 300))
    s.ekle(f'<path d="M780,946 C700,980 640,930 610,860" fill="none" stroke="#2F3A48" stroke-width="10"/>')
    s.ekle(kisi("yusuf_yan_egilmis", 920, 1000, 520, ayna=True))
    s.ekle(tablo2(920, 80, [350, 290], 110, ["Pompa vuruşu", "Lastik"], [["0", "yumuşak"], ["15", "biraz sert"], ["30", "sert"]], 44, bas_renk="#4A7FC1", zebra="#EAF1FA", bas_boy=40))
    s.ekle(etiket(1270, 600, "Lastik hiç büyümedi.", 40, dolgu="#FFF3C4", kalin=False))
    kaydet(s, "P13")

def gaz_kap(x, zy, w=300, h=340, gaz=True, renk=GAZ_MOR):
    o = ""
    if gaz: o += rect(x - w / 2 + 6, zy - h + 6, w - 12, h - 12, renk, rx=14, sw=0, extra='opacity="0.75"')
    o += f'<rect x="{f(x-w/2)}" y="{f(zy-h)}" width="{f(w)}" height="{f(h)}" rx="18" fill="#DDEFF7" fill-opacity="0.15" stroke="#3A3A3A" stroke-width="5"/>'
    return o
def musluk(x, y, acik=False):
    o = circle(x, y, 34, "#D9574F" if not acik else "#6BAA5A", sw=3)
    o += rect(x - 8, y - 60, 16, 60, "#5E6670", sw=2.5) + rect(x - 45, y - 74, 90, 22, "#5E6670", rx=8, sw=2.5) if not acik else rect(x - 8, y - 60, 16, 60, "#5E6670", sw=2.5) + rect(x - 11, y - 105, 22, 90, "#5E6670", rx=8, sw=2.5)
    return o
def P14():  # musluklu iki kap: musluk kapalı
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.75)
    s.ekle(rect(80, 760, 1440, 26, "#E3C79B", sw=3))
    s.ekle(gaz_kap(420, 760, 420, 420, True), gaz_kap(1180, 760, 420, 420, False))
    s.ekle(rect(630, 540, 340, 46, "#DDEFF7", sw=4))
    s.ekle(circle(800, 563, 38, "#D9574F", sw=3), rect(770, 555, 60, 16, "#FFFFFF", rx=4, sw=2))
    s.ekle(etiket(420, 830, "renkli gaz", 42), etiket(1180, 830, "boş kap", 42), etiket(800, 470, "musluk kapalı", 42, dolgu="#FFF3C4"))
    s.ekle(kisi("kerem_yan_duz", 120, 1000, 420))
    s.ekle(etiket(800, 930, "Kaplar özdeştir.", 42, dolgu="#FFFFFF", kalin=False))
    kaydet(s, "P14")

def pano_kart(s, x, y, w, h, metin_sat, no, renk="#FFFFFF", boy=42):
    s.ekle(rect(x, y, w, h, renk, rx=10, sw=3), raptiye(x + w / 2, y + 12))
    s.ekle(numara(x + 50, y + h / 2, no, 32))
    yy = y + h / 2 - (len(metin_sat) - 1) * boy * 0.65 + boy * 0.36
    for t in metin_sat: s.ekle(yazi(x + 100, yy, t, boy, "start")); yy += boy * 1.3
def P15():  # sıvılar panosu, 4 kart
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.6)
    s.ekle(rect(40, 40, 1180, 920, "#C99B6A", rx=14, sw=4), rect(65, 65, 1130, 870, "#E7CFA6", rx=8, sw=3))
    s.ekle(rect(330, 90, 600, 90, "#4A7FC1", rx=12, sw=3), yazi(630, 152, "SIVILAR", 54, kalin=True, renk="#FFFFFF"))
    kartlar = [["Akarlar."], ["Konuldukları kabın", "şeklini alırlar."], ["Belirli bir", "hacimleri vardır."], ["Bulundukları kabın", "her yerini doldururlar."]]
    renk = ["#FFF6C8", "#E3F0F7", "#EAF6E3", "#F6E8F2"]
    for k, sat in enumerate(kartlar):
        pano_kart(s, 110, 215 + k * 180, 1040, 150, sat, f"{k+1}", renk[k])
    s.ekle(kisi("ogrt_k_yan_gosteren", 1420, 1000, 860, ayna=True))
    kaydet(s, "P15")

def balon_sekil(tur, x, y, renk):
    if tur == "yuvarlak": o = ellipse(x, y, 120, 140, renk, sw=3); alt = y + 140
    elif tur == "uzun": o = rect(x - 60, y - 230, 120, 460, renk, rx=60, sw=3); alt = y + 230
    else:
        o = path(f"M{f(x)},{f(y+130)} C{f(x-200)},{f(y)} {f(x-150)},{f(y-170)} {f(x)},{f(y-80)} C{f(x+150)},{f(y-170)} {f(x+200)},{f(y)} {f(x)},{f(y+130)} Z", renk, sw=3); alt = y + 130
    o += poly([(x - 12, alt + 18), (x + 12, alt + 18), (x, alt)], renk, sw=2.5)
    o += path(f"M{f(x)},{f(alt+18)} q20,40 0,80 t0,80", "none", sw=2.5)
    return o
def P16():  # farklı şekilli balonlar
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_salon", W, H, 0.55)
    for x, tur, r in [(300, "yuvarlak", "#D9574F"), (640, "uzun", "#4A7FC1"), (1000, "kalp", "#E98BB0")]:
        s.ekle(balon_sekil(tur, x, 400, r))
    for x in (300, 640, 1000): s.ekle(etiket(x, 820, "10 pompa", 42, dolgu="#FFF3C4"))
    s.ekle(pompa(1250, 960, 260, it=False), kisi("ece_yan_duz", 1450, 1000, 560, ayna=True))
    kaydet(s, "P16")

def P17():  # Ece'nin defteri: hatalı satır
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_yatak_oda" if "ap_yatak_oda" in D else "ap_salon", W, H, 0.6)
    s.ekle(defter(40, 60, 1080, ["1. Taşın belirli bir şekli vardır.", "2. Süt, kabın şeklini alır.", "3. Havanın belirli bir hacmi vardır.", "4. Su, eğik yüzeyde akar."], 46, baslik="Ece'nin fen defteri"))
    s.ekle(kisi("ece_yan_oturan" if "ece_yan_oturan" in D else "ece_yan_duz", 1340, 1000, 520, ayna=True))
    kaydet(s, "P17")

def tava(x, zy, w=420, yag=True):
    o = rect(x + w / 2 - 10, zy - 40, 230, 26, "#2F3A48", rx=12, sw=3)
    o += path(f"M{f(x-w/2)},{f(zy-60)} L{f(x-w/2+30)},{f(zy)} L{f(x+w/2-30)},{f(zy)} L{f(x+w/2)},{f(zy-60)} Z", "#5E6670", sw=4)
    if yag: o += ellipse(x, zy - 60, w / 2 - 6, 26, YAG, sw=2)
    else: o += ellipse(x, zy - 60, w / 2 - 6, 26, "#7F8893", sw=2)
    return o
def P18():  # zeytinyağı silindirden tavaya
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_mutfak", W, H, 0.55)
    s.ekle(masa(160, 780, 1100, ayak=220))
    s.ekle(silindir(400, 780, h=600, w=130, n=8, seviye=5, renk=YAG), etiket(400, 850, "önce", 42))
    s.ekle(ok(520, 520, 700, 620, k=9))
    s.ekle(tava(880, 780, 440, True), etiket(900, 850, "sonra: tavada", 42))
    s.ekle(kisi("kerem_yan_duz", 1450, 1000, 560, ayna=True))
    kaydet(s, "P18")

def kutu_ac(x, zy, w, h, renk, ad):
    o = rect(x - w / 2, zy - h, w, h, renk, rx=6, sw=3.5)
    o += poly([(x - w / 2, zy - h), (x - w / 2 - 40, zy - h - 60), (x - w / 2 + 60, zy - h - 60), (x - w / 2 + 40, zy - h)], renk, sw=3)
    o += poly([(x + w / 2, zy - h), (x + w / 2 + 40, zy - h - 60), (x + w / 2 - 60, zy - h - 60), (x + w / 2 - 40, zy - h)], renk, sw=3)
    o += yazi(x, zy - h / 2 + 22, ad, 58, kalin=True, renk="#FFFFFF")
    return o
def P19():  # KATI/SIVI/GAZ kutuları ve kartlar
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.6)
    for x, r, ad in [(300, "#C97B3C", "KATI"), (800, "#4A7FC1", "SIVI"), (1300, "#8A6BB8", "GAZ")]:
        s.ekle(kutu_ac(x, 960, 340, 260, r, ad))
    kartlar = ["buz", "limonata", "su buharı", "kalem", "oksijen", "şampuan"]
    pos = [(60, 90, -4), (560, 70, 3), (1080, 90, -3), (180, 360, 4), (720, 340, -3), (1180, 360, 3)]
    for (x, y, a), k in zip(pos, kartlar):
        s.ekle(kucuk_kart(x, y, 380, 130, k, "#FFFDF2", 48, a))
    kaydet(s, "P19")

def kova(x, zy, w=180, h=170, renk="#E24C3C", ic=None):
    o = ic or ""
    o += path(f"M{f(x-w/2)},{f(zy-h)} L{f(x-w/2+20)},{f(zy)} L{f(x+w/2-20)},{f(zy)} L{f(x+w/2)},{f(zy-h)} Z", renk, sw=3.5)
    o += path(f"M{f(x-w/2+5)},{f(zy-h)} Q{f(x)},{f(zy-h-110)} {f(x+w/2-5)},{f(zy-h)}", "none", sw=4)
    return o
def P20():  # sahilde kum tartışması
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sahil", W, H, 0.4)
    # kova şeklinde kum kulesi
    s.ekle(path("M640,900 L660,760 L800,760 L820,900 Z", KUM_R, sw=3.5))
    for i in range(18): s.ekle(circle(660 + (i * 37 % 150), 790 + (i * 53 % 100), 5, "#A9844A", sw=0))
    s.ekle(f'<g transform="rotate(150 960 760)">' + kova(960, 800, 170, 160) + "</g>")
    s.ekle(yigin(1060, 905, 150, 40))
    s.ekle(kisi("yusuf_yan_duz", 250, 1000, 540), kisi("ayse_yan_duz", 1380, 1000, 560, ayna=True))
    s.ekle(balon_yazi(20, 30, 690, ["Kum kovanın şeklini aldı.", "O hâlde kum sıvıdır."], 260, 450, ad="Yusuf"))
    s.ekle(balon_yazi(800, 30, 780, ["Her kum tanesinin şekli", "değişmez. Kum katıdır."], 1370, 430, ad="Ayşe"))
    kaydet(s, "P20")

def kavanoz_k(x, zy, w=240, h=300, ic="", no=None):
    o = ic
    o += f'<rect x="{f(x-w/2)}" y="{f(zy-h)}" width="{f(w)}" height="{f(h)}" rx="22" fill="#DDEFF7" fill-opacity="0.15" stroke="#3A3A3A" stroke-width="4"/>'
    o += rect(x - w / 2 + 10, zy - h - 36, w - 20, 40, "#8A6BB8", rx=8, sw=3)
    return o
def P21():  # üç kapalı kavanoz: taş, su, renkli gaz
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.7)
    s.ekle(masa(120, 720, 1360, ayak=280))
    x1, x2, x3 = 400, 800, 1200
    s.ekle(kavanoz_k(x1, 720, ic=TAS(150)(x1, 716, 1)))
    s.ekle(kavanoz_k(x2, 720, ic=rect(x2 - 114, 720 - 150, 228, 146, SU, sw=0)))
    s.ekle(kavanoz_k(x3, 720, ic=rect(x3 - 114, 720 - 294, 228, 290, GAZ_MOR, rx=18, sw=0, extra='opacity="0.75"')))
    for k, (x, ad) in enumerate([(x1, "taş"), (x2, "su"), (x3, "renkli gaz")]):
        s.ekle(numara(x, 340, f"{k+1}", 40), etiket(x, 800, ad, 42))
    s.ekle(etiket(800, 920, "Kavanozların ağzı kapalıdır.", 42, dolgu="#FFF3C4", kalin=False))
    kaydet(s, "P21")

def P22():  # yağmurdan sonra su birikintileri
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sokak", W, H, 0.35)
    for k, (x, y, rx, ry, sd) in enumerate([(330, 860, 190, 50, 3), (800, 900, 130, 70, 7), (1150, 840, 240, 40, 11)]):
        s.ekle(birikinti(x, y, rx, ry, sd))
        s.ekle(numara(x, y - ry - 70, f"{k+1}", 36))
    s.ekle(kisi("ece_yan_semsiyeli" if "ece_yan_semsiyeli" in D else "ece_yan_duz", 1460, 1000, 560, ayna=True))
    s.ekle(parca("yagmur_bulutu", 320, 300, yukseklik=220))
    kaydet(s, "P22")

def rampa_kur(x0, y0, L=460, aci=22):
    a = math.radians(aci)
    x1, y1 = x0 + L * math.cos(a), y0 + L * math.sin(a)
    o = poly([(x0, y0), (x1, y1), (x1, y1 + 30), (x0, y0 + 30)], "#D9B98C", sw=3)
    o += rect(x0 - 10, y0 + 28, 40, y1 - y0 + 40, "#8A5A35", sw=3)
    return o, a
def P23():  # dört düzenek: hangi ikisi?
    W, H = 1600, 1000; s = Sahne(W, H)
    xs, pw = paneller(s, 4, W, H, ["1", "2", "3", "4"])
    ad = ["tahta blok", "su", "süt", "zeytinyağı"]
    renk = [None, SU, SUT, YAG]
    for k, x0 in enumerate(xs):
        o, a = rampa_kur(x0 + 50, 450, 320, 25); s.ekle(o)
        tx, ty = x0 + 105, 450 + 55 * math.tan(a)
        if k == 0:
            s.ekle(f'<g transform="rotate(25 {f(tx)} {f(ty)})">' + rect(tx - 50, ty - 70, 120, 70, "#C9935A", rx=6, sw=3) + "</g>")
        else:
            s.ekle(bardak(tx + 20, 300, 110, 150, 0.65, renk[k]), ok(tx + 20, 320, tx + 20, ty - 10, k=7))
        s.ekle(etiket(x0 + pw / 2, 800, ad[k], 40 if k < 3 else 36))
    kaydet(s, "P23")

def P24(): grafik("P24", ["Katı", "Sıvı", "Gaz"], [8, 5, 2], "Ayşe'nin Evde Bulduğu Maddeler", "Madde sayısı", ymax=10, renk="#F29E4C")

def yatak(x, zy, w=520, sisik=True, renk="#F29E4C"):
    if not sisik:
        o = path(f"M{f(x-w/2)},{f(zy)} Q{f(x-w/4)},{f(zy-50)} {f(x)},{f(zy-22)} Q{f(x+w/4)},{f(zy-55)} {f(x+w/2)},{f(zy)} Z", renk, sw=3.5)
        for k in range(1, 6): o += path(f"M{f(x-w/2+k*w/6)},{f(zy-6)} q12,-14 0,-26", "none", sw=2.5)
        return o
    h = 110; o = rect(x - w / 2, zy - h, w, h, renk, rx=50, sw=3.5)
    for k in range(1, 6): o += line(x - w / 2 + k * w / 6, zy - h + 12, x - w / 2 + k * w / 6, zy - 12, sw=2.5)
    return o
def P25():  # şişme yatak: önce / sonra
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sahil", W, H, 0.45)
    s.ekle(rect(40, 40, 700, 100, "#FFFFFF", rx=14, sw=3), yazi(390, 108, "Önce", 50, kalin=True, renk="#34507A"))
    s.ekle(rect(860, 40, 700, 100, "#FFFFFF", rx=14, sw=3), yazi(1210, 108, "20 pompadan sonra", 50, kalin=True, renk="#34507A"))
    s.ekle(yatak(400, 880, 600, False), yatak(1060, 880, 440, True))
    s.ekle(line(800, 40, 800, 1000, sw=5, color="#5E6670"))
    s.ekle(pompa(1360, 960, 240, it=False), f'<path d="M1360,946 C1330,970 1300,900 1300,840" fill="none" stroke="#2F3A48" stroke-width="10"/>')
    s.ekle(kisi("yusuf_yan_duz", 1520, 1000, 480, ayna=True))
    kaydet(s, "P25")

def P26():  # sınıf panosu: yanlış sütundaki kart
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.6)
    s.ekle(rect(30, 30, 1240, 940, "#C99B6A", rx=14, sw=4), rect(55, 55, 1190, 890, "#E7CFA6", rx=8, sw=3))
    kol = [("KATI", "#C97B3C", ["tahta", "demir çivi"]), ("SIVI", "#4A7FC1", ["şampuan", "toz şeker", "süt"]), ("GAZ", "#8A6BB8", ["oksijen", "su buharı"])]
    for k, (ad, r, kartlar) in enumerate(kol):
        x0 = 80 + k * 390
        s.ekle(rect(x0, 80, 360, 100, r, rx=12, sw=3), yazi(x0 + 180, 148, ad, 54, kalin=True, renk="#FFFFFF"))
        for j, kt in enumerate(kartlar):
            s.ekle(kucuk_kart(x0 + 10, 230 + j * 220, 340, 130, kt, "#FFFDF2", 46, [-2, 2, -1][j]), raptiye(x0 + 180, 245 + j * 220))
    s.ekle(kisi("ayse_yan_gosteren" if "ayse_yan_gosteren" in D else "ayse_on_gosteren", 1440, 1000, 620, ayna=True))
    kaydet(s, "P26")

def P27():  # ucu kapalı şırınga: piston çekiliyor
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.75)
    for k, (yy, pis, bas) in enumerate([(60, 0.5, "Önce"), (500, 0.0, "Piston çekildikten sonra")]):
        s.ekle(rect(20, yy, 1240, 420, ["#F2F8FC", "#FDF6EA"][k], rx=14, sw=0), panel_cerceve(20, yy, 1240, 420))
        s.ekle(yazi(50, yy + 75, bas, 48, "start", True, "#34507A"))
        s.ekle(siringa2(380, yy + 230, 600, pis, "#BFE0F5", None, True, False))
        if k == 1: s.ekle(ok(380, yy + 130, 140, yy + 130, k=9, uc=30))
    s.ekle(etiket(680, 410, "Şırıngada hava var.", 40, dolgu="#FFF3C4", kalin=False))
    s.ekle(kisi("ece_on_gosteren", 1440, 1000, 600, ayna=True))
    kaydet(s, "P27")

def P28():  # Ayşe'nin dört fotoğrafı
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_salon", W, H, 0.7)
    fotos = [("akarsu", 0), ("dag", 0), ("ucurtma", 1), ("orman", 0)]
    for k, (ad, tur) in enumerate(fotos):
        x0 = 40 + k * 390
        if tur:
            ic = lambda x, y, w, h, ad=ad: rect(x, y, w, h, "#CDE7F7", sw=0) + rect(x, y + h * 0.75, w, h * 0.25, "#9CCB78", sw=0) + parca(ad, x + w / 2, y + h * 0.8, yukseklik=h * 0.75)
        else:
            ic = lambda x, y, w, h, ad=ad: rect(x, y, w, h, "#EAF4FB", sw=0) + parca(ad, x + w / 2, y + h, genislik=w * 1.15)
        s.ekle(f'<g transform="rotate({[-3, 2, -2, 3][k]} {x0+170} 400)">' + foto(x0, 120, 340, 460, ic, f"{k+1}") + "</g>")
    s.ekle(kisi("ayse_yan_duz", 800, 1000, 380))
    kaydet(s, "P28")

def P29():  # tahtadaki gaz gözlemleri
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.6)
    s.ekle(rect(30, 40, 1220, 640, "#2F5D50", rx=12, sw=5), rect(30, 670, 1220, 26, "#8A5A35", sw=3))
    s.ekle(yazi(640, 130, "Gaz deneylerimiz", 56, kalin=True, renk="#FFFFFF"))
    sat = ["1. Şişirilen balon büyüdü.", "2. Parfüm kokusu sınıfa yayıldı.", "3. Şırıngadaki hava sıkıştı."]
    for k, t_ in enumerate(sat): s.ekle(yazi(90, 250 + k * 140, t_, 52, "start", renk="#F4F1E8"))
    s.ekle(kisi("ogrt_e_yan_gosteren", 1440, 1000, 860, ayna=True))
    kaydet(s, "P29")

def P30():  # X, Y, Z maddeleri tablosu
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.8)
    s.ekle(yazi(800, 90, "Maddeler başka bir kaba aktarılınca", 52, kalin=True, renk="#34507A"))
    s.ekle(tablo2(40, 150, [220, 380, 380, 540], 150, ["Madde", "Şekli", "Hacmi", "Kabı doldurur mu?"],
                  [["X", "değişir", "değişmez", "Hayır"], ["Y", "değişmez", "değişmez", "Hayır"], ["Z", "değişir", "değişir", "Evet"]], 48, bas_renk="#8A6BB8", zebra="#F3ECFA"))
    s.ekle(etiket(800, 920, "Kaplar kapalıdır.", 42, dolgu="#FFF3C4", kalin=False))
    kaydet(s, "P30")

def P31():  # süt dökülüyor
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_mutfak", W, H, 0.5)
    s.ekle(masa(200, 720, 1050, ayak=280))
    s.ekle(parca("sut", 620, 470, yukseklik=230, aci=-110, capa="merkez"))
    s.ekle(akis(545, 520, 560, 700, SUT, 18))
    s.ekle(bardak(560, 720, 140, 200, 0.45, SUT))
    s.ekle(kase(900, 720, 280, 120, 0.6, SUT), parca("kasik", 960, 700, yukseklik=120, aci=25), etiket(900, 790, "kâse", 40), etiket(560, 790, "bardak", 40))
    s.ekle(kisi("ece_yan_duz", 300, 1000, 520), kisi("anne_yan_duz", 1450, 1000, 860, ayna=True))
    kaydet(s, "P31")

def P32():  # ketçap
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_mutfak", W, H, 0.55)
    s.ekle(masa(160, 740, 1000, ayak=260))
    s.ekle(f'<g transform="rotate(180 520 420)">' + sise(520, 520, 260, KETCAP, 0.9, kapak="#F7C948", w=120) + "</g>")
    s.ekle(akis(520, 560, 522, 700, KETCAP, 12))
    s.ekle(ellipse(560, 732, 230, 22, "#FFFFFF", sw=3), birikinti(560, 722, 150, 12, 5, KETCAP))
    s.ekle(parca("kronometre", 920, 742, yukseklik=170), etiket(920, 810, "40 saniye", 42, dolgu="#FFF3C4"))
    s.ekle(kisi("kerem_yan_duz", 1330, 1000, 540, ayna=True))
    s.ekle(balon_yazi(1040, 30, 540, ["Ketçap yavaş aktı,", "tabağa yayıldı."], 1320, 440, ad="Kerem"))
    kaydet(s, "P32")

def P33():  # boş şişe suya batırılıyor
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.7)
    s.ekle(rect(0, 880, W, 120, "#E8E2D6", sw=0))
    s.ekle(sise(330, 870, 380, SU, 0, kapak="none"), etiket(330, 940, "kapaksız şişe", 40))
    s.ekle(ok(470, 600, 620, 600, k=10))
    lg, lgc = legen(1060, 880, 760, 380, 0.85); s.ekle(lg)
    s.ekle(f'<g transform="rotate(55 1000 720)">' + sise(1000, 890, 340, SU, 0.3, kapak="none") + "</g>")
    for k, (bx, by, r) in enumerate([(1150, 600, 16), (1165, 650, 12), (1185, 560, 14), (1200, 620, 10), (1175, 530, 11)]):
        s.ekle(circle(bx, by, r, "#FFFFFF", sw=2.5))
    s.ekle(lgc, etiket(1060, 940, "su dolu leğen", 40))
    s.ekle(kisi("ece_yan_egilmis", 1480, 1000, 480, ayna=True))
    kaydet(s, "P33")

def P34():  # Venn şeması
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.85)
    s.ekle(f'<circle cx="590" cy="540" r="390" fill="#F29E4C" fill-opacity="0.25" stroke="#C9661F" stroke-width="6"/>')
    s.ekle(f'<circle cx="1010" cy="540" r="390" fill="#4A7FC1" fill-opacity="0.25" stroke="#2F5E9E" stroke-width="6"/>')
    s.ekle(etiket(470, 90, "Belirli hacmi var", 42, dolgu="#FBD7B5"), etiket(1130, 90, "Akar", 42, dolgu="#C9DDF2"))
    s.ekle(yazi(390, 470, "taş", 52, kalin=True), yazi(390, 640, "kalem", 52, kalin=True))
    s.ekle(yazi(1210, 470, "hava", 52, kalin=True), yazi(1210, 640, "oksijen", 52, kalin=True))
    s.ekle(etiket(800, 555, "?", 64, dolgu="#FFF3C4"))
    kaydet(s, "P34")

# ---------------- OYSS ----------------
def P35():  # üç gözlem kartı
    W, H = 1600, 760; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.75)
    kartlar = [("Demir anahtar", ["Kaptan kaba", "konunca şekli", "değişmedi."], "#C97B3C"),
               ("Meyve suyu", ["Bardağın şeklini", "aldı. Miktarı", "değişmedi."], "#4A7FC1"),
               ("Su buharı", ["Kapalı kavanozun", "her yerine", "yayıldı."], "#8A6BB8")]
    for k, (bas, sat, r) in enumerate(kartlar):
        x0 = 30 + k * 525
        o, hh = kart(x0, 420, 490, bas, sat, 42, bas_renk=r); s.ekle(o)
    # nesneler
    s.ekle(rect(30, 360, 1540, 22, "#E3C79B", sw=3))
    s.ekle(f'<g transform="translate(275 300)">' + circle(-70, 0, 46, "#B8BEC6", sw=4) + circle(-70, 0, 16, "#FFFFFF", sw=3) + rect(-26, -14, 150, 28, "#B8BEC6", sw=4) + rect(80, 10, 22, 26, "#B8BEC6", sw=3) + rect(108, 10, 16, 20, "#B8BEC6", sw=3) + "</g>")
    s.ekle(bardak(700, 360, 130, 200, 0.7, MEYVE), sise(860, 360, 230, MEYVE, 0.3, w=95))
    s.ekle(kavanoz_k(1325, 360, 200, 240, ic=rect(1325 - 94, 360 - 234, 188, 230, "#E8EEF3", rx=18, sw=0, extra='opacity="0.9"') + "".join(path(f"M{1260+i*40},{300-i*30} q15,-20 0,-40 t0,-40", "none", sw=3, extra='style="stroke:#9AAAB8"') for i in range(4))))
    kaydet(s, "P35")

def P36():  # silindir -> geniş kap -> silindir
    W, H = 1600, 1000; s = Sahne(W, H)
    xs, pw = paneller(s, 3, W, H, ["1. adım", "2. adım", "3. adım"])
    for k, x0 in enumerate(xs):
        cx = x0 + pw / 2
        s.ekle(rect(x0 + 20, 860, pw - 40, 22, "#E3C79B", sw=3))
        if k == 1:
            s.ekle(rect(cx - 200, 860 - 95, 400, 91, SU, sw=0), f'<path d="M{cx-210},{860-200} L{cx-210},860 L{cx+210},860 L{cx+210},{860-200}" fill="none" stroke="#3A3A3A" stroke-width="5"/>')
            s.ekle(etiket(cx, 560, "geniş kap", 42))
        else:
            s.ekle(silindir(cx + 20, 860, h=640, w=130, n=10, seviye=7))
    s.ekle(ok(xs[0] + pw - 40, 420, xs[1] + 40, 420, k=9), ok(xs[1] + pw - 40, 420, xs[2] + 40, 420, k=9))
    kaydet(s, "P36")

def P37():  # A ve B şırıngası (hava, su)
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.7)
    for k, (yy, ad, d, p0) in enumerate([(40, "A şırıngası: hava", "#DDF0FA", 0.45), (500, "B şırıngası: su", SU, 0.1)]):
        s.ekle(rect(20, yy, 1220, 430, ["#F2F8FC", "#EAF1FA"][k], rx=14, sw=0), panel_cerceve(20, yy, 1220, 430))
        s.ekle(yazi(50, yy + 75, ad, 48, "start", True, "#34507A"))
        s.ekle(siringa2(420, yy + 250, 560, p0, d, None, True, True))
        s.ekle(etiket(700, yy + 380, "piston itildi", 40, dolgu="#FFF3C4", kalin=False))
    s.ekle(kisi("kerem_on_gosteren", 1420, 1000, 600, ayna=True))
    kaydet(s, "P37")

def P38():  # musluk kapalı / açık
    W, H = 1600, 1000; s = Sahne(W, H)
    xs, pw = paneller(s, 2, W, H, ["Musluk kapalı", "Musluk açıldıktan sonra"])
    for k, x0 in enumerate(xs):
        a, b = x0 + 190, x0 + pw - 190
        s.ekle(rect(x0 + 20, 820, pw - 40, 22, "#E3C79B", sw=3))
        s.ekle(gaz_kap(a, 820, 260, 600, True, GAZ_MOR if k == 0 else "#DCC8EC"), gaz_kap(b, 820, 260, 600, k == 1, "#DCC8EC"))
        s.ekle(rect(a + 130, 600, b - a - 260, 40, "#DCC8EC" if k else "#FFFFFF", sw=4))
        s.ekle(circle((a + b) / 2, 620, 32, "#D9574F" if k == 0 else "#6BAA5A", sw=3))
        s.ekle(etiket(a, 890, "1. kap", 40), etiket(b, 890, "2. kap", 40))
    kaydet(s, "P38")

def P39():  # numaralı eşyalar
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_salon", W, H, 0.6)
    s.ekle(masa(60, 640, 1180, ayak=360))
    es = [("kitap_acik", 130), ("sut", 220), ("balon", 300), ("zeytinyagi_sise", 230), ("tahta_blok", 90), ("meyve_suyu", 180)]
    for k, (ad, h_) in enumerate(es):
        x = 160 + k * 196
        s.ekle(parca(ad, x, 642, yukseklik=h_), numara(x, 720, f"{k+1}", 38))
    s.ekle(kisi("kerem_yan_duz", 1430, 1000, 560, ayna=True))
    kaydet(s, "P39")

def P40():  # eğik tepsi: blok ve bal, 1 dakika sonra
    W, H = 1600, 1000; s = Sahne(W, H)
    xs, pw = paneller(s, 2, W, H, ["Başta", "1 dakika sonra"])
    for k, x0 in enumerate(xs):
        for j, (yy, madde) in enumerate([(250, "blok"), (600, "bal")]):
            o, a = rampa_kur(x0 + 70, yy, 600, 18); s.ekle(o)
            tx, ty = x0 + 160, yy + 90 * math.tan(a)
            if madde == "blok":
                s.ekle(f'<g transform="rotate(18 {f(tx)} {f(ty)})">' + rect(tx - 50, ty - 70, 130, 70, "#C9935A", rx=6, sw=3) + "</g>")
            else:
                if k == 0: s.ekle(f'<g transform="rotate(18 {f(tx)} {f(ty)})">' + ellipse(tx + 10, ty - 14, 60, 18, BAL, sw=3) + "</g>")
                else:
                    L = 470
                    s.ekle(f'<g transform="rotate(18 {f(tx)} {f(ty)})">' + rect(tx - 40, ty - 22, L, 22, BAL, rx=11, sw=3) + "</g>")
            s.ekle(etiket(x0 + 450, yy - 30, "tahta blok" if madde == "blok" else "bal", 40))
    kaydet(s, "P40")

def P41():  # kovadan kum ve su
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sahil", W, H, 0.45)
    s.ekle(path("M300,900 L320,740 L480,740 L500,900 Z", KUM_R, sw=3.5), etiket(400, 960, "kum", 42))
    for i in range(18): s.ekle(circle(325 + (i * 37 % 150), 770 + (i * 53 % 110), 5, "#A9844A", sw=0))
    s.ekle(birikinti(820, 905, 230, 30, 9, SU), etiket(820, 960, "su", 42))
    s.ekle(f'<g transform="rotate(170 600 690)">' + kova(600, 760, 170, 160, "#4A7FC1") + "</g>")
    s.ekle(f'<g transform="rotate(170 1030 690)">' + kova(1030, 760, 170, 160, "#E24C3C") + "</g>")
    s.ekle(kisi("yusuf_yan_duz", 1380, 1000, 560, ayna=True))
    s.ekle(balon_yazi(760, 40, 760, ["Kum da su gibi döküldü.", "O hâlde kum sıvıdır."], 1370, 440, ad="Yusuf"))
    kaydet(s, "P41")

def P42():
    grafik("P42", ["1. sıra", "2. sıra", "3. sıra", "4. sıra"], [10, 20, 30, 40], "Kokunun Sıralara Ulaşma Süresi", "Süre (saniye)", ymax=45, renk="#8A6BB8", adim=5)

def P43():  # boş Venn bölgeleri A-B-C-D
    W, H = 1600, 1000; s = Sahne(W, H, zemin="#FBF8F1")
    s.ekle(rect(30, 30, 1540, 760, "#FFFFFF", rx=16, sw=3))
    s.ekle(f'<circle cx="610" cy="430" r="320" fill="#F29E4C" fill-opacity="0.22" stroke="#C9661F" stroke-width="6"/>')
    s.ekle(f'<circle cx="990" cy="430" r="320" fill="#4A7FC1" fill-opacity="0.22" stroke="#2F5E9E" stroke-width="6"/>')
    s.ekle(etiket(470, 80, "Kabın şeklini alır", 40, dolgu="#FBD7B5"), etiket(1130, 80, "Belirli hacmi var", 40, dolgu="#C9DDF2"))
    for x, y, h_ in [(450, 440, "A"), (800, 440, "B"), (1150, 440, "C")]:
        s.ekle(numara(x, y, h_, 44, dolgu="#FFF3C4"))
    s.ekle(yazi(800, 870, "Maddeler:  taş · süt · hava · kalem · zeytinyağı", 46, kalin=True, renk="#34507A"))
    kaydet(s, "P43")

def P44():  # bilgi yarışması tablosu
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sahne", W, H, 0.6)
    s.ekle(yazi(800, 90, "Bilgi yarışması cevapları", 54, kalin=True, renk="#34507A"))
    s.ekle(tablo2(40, 140, [760, 370, 370], 140, ["Soru", "A takımı", "B takımı"],
                  [["Bal akar mı?", "Evet", "Hayır"], ["Havanın belirli şekli var mı?", "Hayır", "Evet"], ["Süt kabın şeklini alır mı?", "Evet", "Evet"], ["Taşın belirli hacmi var mı?", "Evet", "Hayır"]], 44, bas_renk="#D9574F", zebra="#FBEDEC"))
    kaydet(s, "P44")

if __name__ == "__main__":
    ad = sys.argv[1:] or [k for k in sorted(globals()) if k.startswith("P") and k[1:].isdigit()]
    for k in ad: globals()[k]()
