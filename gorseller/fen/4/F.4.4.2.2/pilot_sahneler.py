"""F.4.4.2.2 yeniden yazım görselleri (19.12.2026) — karma yol: kütüphane parçaları (karakter, arka plan, nesne) + kodla
çizilen ölçü düzenekleri (eşit kollu terazi, dereceli silindir, taşırma kabı), tablolar, balonlar ve yazılar.
Çalıştır:  python3 -I pilot_sahneler.py [P01 P02 ...]
Çıktı: bu klasöre F.4.4.2.1_Pxx.png (+ .svg)."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/vektor_cizim")
from vektorkit import Sahne, P
from vektorkit.kutuphane import parca, dizin
from vektorkit.core import rect, circle, ellipse, path, line, poly, f

OUT = os.path.dirname(os.path.abspath(__file__))
KOD = "F.4.4.2.2"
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
    os.environ["VK_SVG"] = "0"   # PDF boyutu: yalnız 1600 px palet PNG (sahne kodu yeniden üretir)
    yol = os.path.join(OUT, f"{KOD}_{kod}"); s.kaydet(yol, png_genislik=1600); palet64(yol + ".png"); print("✓", kod)

def palet64(yol):
    """PDF boyutu (test öğrenci PDF'i ≤ 4 MB) için 64 renk palet; gözle fark yok."""
    from PIL import Image
    im = Image.open(yol).convert("RGB")
    im.quantize(64, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(yol, optimize=True)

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

def grafik(kod, kategoriler, degerler, baslik, ybaslik, ymax=None, renk="#4A7FC1", boyut=(8, 5)):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=boyut, dpi=200)
    ax.bar(range(len(kategoriler)), degerler, 0.6, color=renk, edgecolor="#3A3A3A", linewidth=1.5, zorder=3)
    ax.set_xticks(range(len(kategoriler))); ax.set_xticklabels(kategoriler, fontsize=19)
    top = ymax or max(degerler) + 2
    ax.set_ylim(0, top); ax.set_yticks(range(0, top + 1, 1))
    ax.tick_params(axis="y", labelsize=18)
    ax.grid(axis="y", color="#D5DAE0", zorder=0); ax.set_axisbelow(True)
    ax.set_ylabel(ybaslik, fontsize=19); ax.set_title(baslik, fontsize=22, fontweight="bold", pad=12)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    fig.tight_layout(); yol = os.path.join(OUT, f"{KOD}_{kod}.png")
    fig.savefig(yol, facecolor="white"); plt.close(fig)
    from PIL import Image
    palet64(yol)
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

# ================================ SAHNELER =====================================
def P01():  # Ece'nin odası: madde olan / olmayan (numaralı)
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_yatak_oda", W, H, 0.55)
    s.ekle(rect(20, 20, 1560, 190, "#FFFFFF", rx=16, sw=3))
    for i, t in enumerate(["1  kitap", "2  lambanın ışığı", "3  akvaryumdaki su", "4  balondaki hava"]):
        cx = 60 + (i % 2) * 760; cy = 80 + (i // 2) * 80
        s.ekle(numara(cx + 10, cy, t[0], 32), yazi(cx + 60, cy + 16, t[3:], 46, "start"))
    s.ekle(masa(140, 700, 1100, ayak=300))
    s.ekle(parca("kitap_yigini", 300, 702, yukseklik=150))
    s.ekle(isik_konisi(640, 470, 520, 760, 700), parca("masa_lambasi", 600, 702, yukseklik=300))
    s.ekle(akvaryum(1000, 700, 300, 220))
    s.ekle(line(1340, 900, 1340, 520, sw=3), parca("balon", 1340, 540, yukseklik=230))
    s.ekle(numara(300, 500, 1), numara(660, 650, 2), numara(1000, 430, 3), numara(1430, 330, 4))
    s.ekle(kisi("ece_on_gosteren", 1500, 1000, 470, ayna=True) if "ece_on_gosteren" in D else "")
    kaydet(s, "P01")

def P02():  # çubuk-balon: iki durum
    W, H = 1600, 1000; s = Sahne(W, H)
    xs, pw = paneller(s, 2, W, H, ["1. durum", "2. durum"])
    s.ekle(cubuk_terazi(xs[0] + pw / 2, 320, 0, B_SONUK("#D9574F"), B_SONUK("#4A7FC1")))
    s.ekle(cubuk_terazi(xs[1] + pw / 2, 320, 9, B_SIS("#D9574F"), B_SONUK("#4A7FC1")))
    s.ekle(yazi(xs[0] + pw / 2, 880, "İki balon da sönük.", 46, renk="#34507A"))
    s.ekle(yazi(xs[1] + pw / 2, 880, "Kırmızı balon şişirildi.", 46, renk="#34507A"))
    kaydet(s, "P02")

def P03():  # ters bardak 3 adım
    W, H = 1600, 1000; s = Sahne(W, H)
    xs, pw = paneller(s, 3, W, H, ["1. adım", "2. adım", "3. adım"])
    c1 = xs[0] + pw / 2
    s.ekle(rect(xs[0] + 20, 760, pw - 40, 20, "#E3C79B", sw=3))
    s.ekle(rect(c1 - 66, 690, 132, 62, "#FFF6C8", rx=6, sw=2.5))
    s.ekle(path(f"M{c1-85},{760-260} L{c1-75},760 L{c1+75},760 L{c1+85},{760-260}", "none", sw=4))
    s.ekle(ok(c1, 380, c1, 650))
    s.ekle(etiket(c1, 850, "kuru kâğıt", 40))
    c2 = xs[1] + pw / 2; lg, lk = legen(c2, 800, 440, 300, 0.82)
    s.ekle(lg, bardak_ters(c2, 470, 160, 250, 34), lk, ok(c2, 300, c2, 430))
    s.ekle(etiket(c2, 880, "su dolu kap", 40))
    c3 = xs[2] + pw / 2
    s.ekle(rect(xs[2] + 20, 760, pw - 40, 20, "#E3C79B", sw=3))
    s.ekle(bardak_ters(c3 - 80, 510, 150, 220, 0, kagit=False))
    s.ekle(rect(c3 + 70, 700, 130, 56, "#FFF6C8", rx=6, sw=2.5))
    s.ekle(etiket(c3, 850, "Kâğıt kuru!", 40, dolgu="#FFF3C4"))
    kaydet(s, "P03")

def P04():  # gizemli taş kartı + tablo
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.65)
    k, kh = kart(40, 40, 600, "Gizemli taş", ["Kütlesi: 6 birim küp", "Hacmi: 2 çentik"], bas_renk="#8A4B10")
    s.ekle(k)
    s.ekle(tablo(700, 40, [150, 360, 340], 84, ["Taş", "Kütlesi", "Hacmi"],
                 [["A", "6 birim küp", "4 çentik"], ["B", "4 birim küp", "2 çentik"], ["C", "6 birim küp", "2 çentik"], ["D", "2 birim küp", "6 çentik"]]))
    s.ekle(masa(560, 800, 1000, ayak=200))
    for i, (L, w, r) in enumerate([("A", 150, "#9AA3AD"), ("B", 110, "#B59A7A"), ("C", 120, "#7F8A94"), ("D", 190, "#C9B79C")]):
        x = 680 + i * 240; s.ekle(TAS(w, r)(x, 800, 1), etiket(x, 870, L, 40))
    s.ekle(kisi("ogrt_k_yan_gosteren", 300, 1000, 620))
    kaydet(s, "P04")

def P05():  # Yusuf'un silgi notları
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.6)
    s.ekle(masa(60, 740, 760, ayak=260))
    tt, kk = terazi(440, 740, 0.75, 0, sol=[lambda px, py, sc: silgi(px, py, 150)], sag=[KUP(4, 44)]); s.ekle(tt)
    s.ekle(defter(840, 60, 740, ["1. Rengi pembedir.", "2. Kütlesi 4 birim küptür.", "3. Çilek gibi kokar.", "4. Çok sevimlidir."], baslik="Silgim"))
    s.ekle(kisi("yusuf_yan_duz", 1220, 1000, 380, ayna=True))
    kaydet(s, "P05")

def P06():  # kart + numaralı araçlar
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.6)
    k, kh = kart(30, 30, 560, "Portakalım", ["Kütlesi: ......", "Hacmi: ......", "Boyu: ......"], bas_renk="#E07B1F", vurgu=1); s.ekle(k)
    s.ekle(masa(420, 780, 1160, ayak=220))
    tt, kk = terazi(640, 780, 0.5, 0); s.ekle(tt, numara(640, 850, 1))
    s.ekle(silindir(930, 780, h=440, w=100, seviye=4, adim=2), numara(930, 850, 2))
    s.ekle(parca("cetvel", 1170, 780, genislik=220), numara(1170, 850, 3))
    s.ekle(parca("termometre", 1420, 780, yukseklik=300), numara(1420, 850, 4))
    s.ekle(parca("portakal", 500, 780, yukseklik=90))
    s.ekle(kisi("kerem_yan_duz", 200, 1000, 560))
    kaydet(s, "P06")

def P07():  # kalemlik = 5 küp
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.55)
    s.ekle(masa(330, 760, 940, ayak=240))
    tt, kk = terazi(800, 760, 0.9, 0, sol=[P_("kalemlik", 150)], sag=[KUP(5, 50, satir=3)]); s.ekle(tt)
    s.ekle(etiket(kk[0][0], 830, "kalemlik", 40), etiket(kk[1][0], 830, "birim küpler", 40))
    s.ekle(kisi("ayse_yan_duz", 180, 1000, 560))
    s.ekle(parca("okul_cantasi", 1420, 1000, yukseklik=220))
    kaydet(s, "P07")

def P08():  # 3 bilye: 3 -> 9
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.6)
    s.ekle(rect(0, 860, W, 140, "#E8E2D6", sw=0))
    s.ekle(silindir(620, 840, h=640, w=130, seviye=3), silindir(1120, 840, h=640, w=130, seviye=9, icerik=[I_BILYE(3, 26, "#6BAA5A")]))
    s.ekle(etiket(620, 910, "Bilyeler konmadan", 38), etiket(1120, 910, "3 bilye konunca", 38))
    s.ekle(ok(760, 450, 960, 450))
    s.ekle(kisi("ece_yan_egilmis", 230, 990, 540))
    kaydet(s, "P08")

def P09(): grafik("P09", ["Elma", "Armut", "Muz", "Portakal"], [5, 7, 4, 9], "Meyvelerin Kütleleri", "Kütle (birim küp)", ymax=10, renk="#F29E4C")

def P10():  # sünger / taş / ahşap blok tablosu
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.65)
    s.ekle(tablo(60, 40, [360, 360, 300], 88, ["Madde", "Kütlesi", "Hacmi"],
                 [["sünger", "1 birim küp", "8 çentik"], ["taş", "6 birim küp", "2 çentik"], ["ahşap blok", "3 birim küp", "5 çentik"]]))
    s.ekle(masa(60, 820, 1100, ayak=180))
    s.ekle(SUNGER(260, 150)(260, 820, 1), TAS(140)(610, 820, 1), parca("tahta_blok", 940, 820, yukseklik=130))
    s.ekle(etiket(260, 890, "sünger", 40), etiket(610, 890, "taş", 40), etiket(940, 890, "ahşap blok", 40))
    s.ekle(kisi("ayse_yan_duz", 1380, 1000, 600, ayna=True))
    kaydet(s, "P10")

def P11():  # hava hakkında üç görüş
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_park", W, H, 0.45)
    s.ekle(balon_yazi(20, 20, 500, ["Hava görünmez;", "madde değildir."], 260, 470, ad="Ece"))
    s.ekle(balon_yazi(550, 20, 500, ["Havanın kütlesi", "ve hacmi vardır."], 800, 470, ad="Kerem"))
    s.ekle(balon_yazi(1080, 20, 500, ["Havanın yalnız", "hacmi vardır."], 1330, 470, ad="Ayşe"))
    s.ekle(kisi("ece_on_duz", 260, 1000, 500), kisi("kerem_on_duz", 800, 1000, 500), kisi("ayse_on_duz", 1330, 1000, 520))
    s.ekle(line(1050, 900, 1050, 560, sw=3), parca("balon", 1050, 580, yukseklik=200))
    kaydet(s, "P11")

def P12():  # sönük top tartısı -> şişirilen top
    W, H = 1600, 1000; s = Sahne(W, H)
    xs, pw = paneller(s, 2, W, H, ["Önce", "Sonra"])
    s.ekle(rect(xs[0] + 30, 800, pw - 60, 22, "#E3C79B", sw=3))
    tt, kk = terazi(xs[0] + pw / 2, 800, 0.8, 0, sol=[sonuk_top], sag=[KUP(6, 46, satir=3)]); s.ekle(tt)
    s.ekle(etiket(kk[0][0], 870, "sönük top", 38), etiket(kk[1][0], 870, "6 birim küp", 38))
    c = xs[1] + pw / 2
    s.ekle(rect(xs[1] + 30, 800, pw - 60, 22, "#E3C79B", sw=3))
    s.ekle(sisik_top(90)(c - 140, 800, 1))
    s.ekle(KUP(6, 46, satir=3)(c + 180, 800, 1))
    s.ekle(etiket(c - 140, 870, "şişirilmiş top", 38), etiket(c + 180, 940, "aynı küpler", 38))
    s.ekle(balon_yazi(xs[1] + 40, 140, pw - 80, ["Topu şişirdim.", "Şimdi tartarsam", "terazi nasıl olur?"], c - 120, 590, ad="Yusuf"))
    kaydet(s, "P12")

def P13():  # sınıflandırma panosu
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.6)
    s.ekle(rect(30, 30, 1180, 760, "#D8B98A", rx=16, sw=5), rect(50, 50, 1140, 720, "#E8CFA5", rx=10, sw=0))
    s.ekle(yazi(620, 120, "Kerem'in sınıflandırması", 48, kalin=True, renk="#5A3A1A"))
    for x0, bas, renk, kel in [(80, "MADDE", "#15936B", ["taş", "süt", "hava", "gölge"]), (650, "MADDE DEĞİL", "#C0392B", ["ses", "ışık"])]:
        s.ekle(rect(x0, 160, 510, 580, "#FFFFFF", rx=14, sw=3), rect(x0, 160, 510, 80, renk, rx=14, sw=3))
        s.ekle(yazi(x0 + 255, 215, bas, 46, kalin=True, renk="#FFFFFF"))
        for i, w_ in enumerate(kel):
            cx = x0 + 135 + (i % 2) * 240; cy = 320 + (i // 2) * 200
            s.ekle(rect(cx - 105, cy - 60, 210, 120, "#FFF6C8", rx=12, sw=3), yazi(cx, cy + 17, w_, 48, kalin=True))
    s.ekle(masa(30, 860, 1180, ayak=200, renk="#C9A97B"))
    s.ekle(kisi("kerem_on_gosteren", 1400, 1000, 600, ayna=True))
    kaydet(s, "P13")

def P14():  # karpuz etiketi
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_market", W, H, 0.5)
    s.ekle(masa(240, 760, 1000, ayak=240))
    s.ekle(karpuz(470, 760, 340), parca("meyve_sepeti", 1080, 762, yukseklik=150))
    k, kh = kart(660, 150, 560, "KARPUZ", ["Kütlesi: 12 birim küp", "Boyu: 30 cm", "Tadı: tatlı", "Çevresi: 80 cm"], bas_renk="#2F7D32")
    s.ekle(line(940, 150 + kh, 940, 760, sw=4), k)
    s.ekle(kisi("ayse_yan_duz", 120, 1000, 540), kisi("esnaf_yan_gosteren", 1420, 1000, 800, ayna=True))
    kaydet(s, "P14")

def P15():  # aynı büyüklükte taş küp & demir küp
    W, H = 1600, 1000; s = Sahne(W, H)
    xs, pw = paneller(s, 2, W, H, ["1. ölçüm", "2. ölçüm"])
    x0 = xs[0]
    s.ekle(rect(x0 + 30, 790, pw - 60, 22, "#E3C79B", sw=3))
    s.ekle(silindir(x0 + 220, 790, h=600, w=130, seviye=6, icerik=[I_KUP("#A7AFB8", 70)]), silindir(x0 + 560, 790, h=600, w=130, seviye=6, icerik=[I_KUP("#4E5660", 70)]))
    s.ekle(etiket(x0 + 220, 860, "taş küp", 38), etiket(x0 + 560, 860, "demir küp", 38))
    s.ekle(yazi(x0 + pw / 2, 940, "Önce su 4. çentikteydi.", 44, renk="#34507A"))
    x1 = xs[1]
    s.ekle(rect(x1 + 30, 790, pw - 60, 22, "#E3C79B", sw=3))
    tt, kk = terazi(x1 + pw / 2, 790, 0.85, -8, sol=[lambda px, py, sc: rect(px - 40, py - 80, 80, 80, "#A7AFB8", rx=5, sw=3)], sag=[lambda px, py, sc: rect(px - 40, py - 80, 80, 80, "#4E5660", rx=5, sw=3)]); s.ekle(tt)
    s.ekle(etiket(x1 + 190, 880, "taş küp", 38), etiket(x1 + pw - 190, 880, "demir küp", 38))
    kaydet(s, "P15")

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

def P16():  # şırınga: ucu kapalı, piston durdu
    W, H = 1600, 1000; s = Sahne(W, H)
    for k, (yy, pis, it, t1) in enumerate([(30, 0.15, False, "1. adım: Ucunu parmağımla kapattım."), (510, 0.55, True, "2. adım: Pistonu ittim; burada durdu.")]):
        s.ekle(rect(20, yy, 1220, 450, ["#F2F8FC", "#FDF6EA"][k], rx=14, sw=0), panel_cerceve(20, yy, 1220, 450))
        s.ekle(yazi(50, yy + 75, t1, 46, "start", True, "#34507A"))
        s.ekle(siringa(440, yy + 270, 560, pis, True, it))
        s.ekle(etiket(440 + 560 * 0.75, yy + 390, "içinde hava var", 36))
    s.ekle(kisi("ece_on_gosteren", 1420, 1000, 620, ayna=True))
    kaydet(s, "P16")

def P17(): grafik("P17", ["Top", "Araba", "Bebek", "Lego"], [3, 6, 4, 2], "Oyuncakların Hacimleri", "Hacim (çentik)", ymax=8, renk="#4A7FC1")

def P18():  # Kerem'in hatalı notu
    W, H = 1600, 1200; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.65)
    s.ekle(rect(20, 470, 860, 22, "#E3C79B", sw=3))
    tt, kk = terazi(450, 470, 0.7, 0, sol=[TAS(130)], sag=[KUP(6, 44, satir=3)]); s.ekle(tt)
    s.ekle(rect(20, 1080, 860, 22, "#E3C79B", sw=3))
    s.ekle(silindir(250, 1080, h=500, w=120, n=8, seviye=3), silindir(640, 1080, h=500, w=120, n=8, seviye=7, icerik=[I_TAS(90)]))
    s.ekle(etiket(250, 1150, "önce", 38), etiket(640, 1150, "taş konunca", 38))
    s.ekle(defter(920, 60, 660, ["1. Rengi: gri", "2. Kütlesi: 6 birim küp", "3. Su önce: 3. çentik", "4. Hacmi: 7 çentik"], baslik="Kerem'in notları"))
    s.ekle(kisi("kerem_yan_duz", 1250, 1200, 560, ayna=True))
    kaydet(s, "P18")

def P19():  # cetvel: kalem 2-9
    W, H = 1600, 900; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.65)
    k, kh = kart(30, 30, 560, "Kalemim", ["Rengi: sarı", "Boyu: ...... cm"], bas_renk="#C9A21F", vurgu=1); s.ekle(k)
    s.ekle(kisi("yusuf_yan_duz", 1380, 900, 640, ayna=True))
    s.ekle(rect(0, 520, W, 380, "#E3C79B", sw=3))
    x0, cm = 90, 110
    s.ekle(rect(x0 - 40, 690, 13 * cm + 80, 150, "#F7DC8C", rx=8, sw=3))
    for i in range(0, 13):
        xx = x0 + i * cm; s.ekle(line(xx, 690, xx, 750, sw=4), yazi(xx, 805, i, 46, kalin=True))
        if i < 12:
            for j in range(1, 10): s.ekle(line(xx + j * cm / 10, 690, xx + j * cm / 10, 715 if j != 5 else 730, sw=2))
    a, b = x0 + 2 * cm, x0 + 9 * cm
    s.ekle(rect(a, 590, b - a - 110, 70, "#F7C948", sw=3), rect(a, 590, 60, 70, "#F2A7C3", sw=3))
    s.ekle(poly([(b - 110, 590), (b, 625), (b - 110, 660)], "#F3D9B1", sw=3), poly([(b - 30, 615), (b, 625), (b - 30, 635)], "#3A3A3A", sw=1))
    s.ekle(line(a, 660, a, 700, sw=3, color="#D9574F"), line(b, 625, b, 700, sw=3, color="#D9574F"))
    kaydet(s, "P19")

def P20():  # üç kutu, iki tartı
    W, H = 1600, 1000; s = Sahne(W, H)
    xs, pw = paneller(s, 2, W, H, ["1. tartı", "2. tartı"])
    R = {"A": "#4A7FC1", "B": "#6BAA5A", "C": "#D9574F"}
    for k, (a_, b_) in enumerate([("A", "B"), ("C", "A")]):
        x0 = xs[k]; s.ekle(rect(x0 + 30, 820, pw - 60, 22, "#E3C79B", sw=3))
        tt, kk = terazi(x0 + pw / 2, 820, 0.85, 8, sol=[KUTU(110, 100, R[a_], a_)], sag=[KUTU(110, 100, R[b_], b_)]); s.ekle(tt)
    kaydet(s, "P20")

def P21():  # taşırma kabı: kilit
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.65)
    s.ekle(masa(250, 800, 1100, ayak=220))
    x, zy, ykl = 620, 800, 300
    s.ekle(rect(x - 150, zy - ykl, 300, ykl, "#C99B6A", rx=8, sw=3))
    tk, (ox, oy) = tasirma(x, zy - ykl, 240, 300, 0.78, 0.78, lambda px, py, sc: parca("asma_kilit", px, py, yukseklik=120))
    sx = 1030
    s.ekle(tk, silindir(sx, zy, h=460, w=110, n=6, seviye=3))
    s.ekle(f'<path d="M{f(ox-6)},{f(oy-6)} Q{f(sx+10)},{f(oy-10)} {f(sx+10)},{f(oy+70)} L{f(sx+10)},{f(zy-200)}" fill="none" stroke="{SU}" stroke-width="9" stroke-linecap="round" opacity="0.9"/>')
    s.ekle(etiket(600, 870, "taşırma kabı", 38), etiket(1090, 870, "dereceli silindir", 38))
    s.ekle(kisi("yusuf_yan_egilmis", 180, 1000, 540))
    s.ekle(balon_yazi(1100, 40, 480, ["Kilidi taşma", "seviyesine kadar dolu", "kaba bıraktım."], 1400, 360, ad="Yusuf") if False else "")
    kaydet(s, "P21")

def golge_kisi(x, zy, uz=360):
    return f'<polygon points="{f(x-40)},{f(zy)} {f(x+40)},{f(zy)} {f(x+40+uz)},{f(zy+70)} {f(x-10+uz)},{f(zy+80)}" fill="#3A3A3A" opacity="0.35"/>'

def P22():  # gölge konuşması
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_okul_bahce", W, H, 0.45)
    s.ekle(parca("gunes_disk", 90, 600, yukseklik=150))
    s.ekle(golge_kisi(800, 920, 330), kisi("yusuf_on_duz", 800, 925, 470))
    s.ekle(golge_kisi(330, 960, 300), kisi("ece_on_duz", 330, 965, 460), golge_kisi(1330, 960, 240), kisi("kerem_on_duz", 1330, 965, 460))
    s.ekle(balon_yazi(20, 20, 500, ["Gölgenin kütlesi", "yoktur; madde", "değildir."], 330, 500, ad="Ece"))
    s.ekle(balon_yazi(550, 20, 500, ["Gölgem de", "bir maddedir."], 800, 450, ad="Yusuf"))
    s.ekle(balon_yazi(1080, 20, 500, ["Gölge yer", "kaplar."], 1330, 500, ad="Kerem"))
    kaydet(s, "P22")

def P23():  # eğik bardak: kabarcıklar
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.65)
    s.ekle(masa(330, 800, 940, ayak=200))
    lg, lk = legen(800, 800, 640, 320, 0.85); s.ekle(lg)
    s.ekle(f'<g transform="translate(0 40) rotate(-35 800 600)">' + bardak_ters(800, 470, 170, 240, 110, kagit=True, islak=True) + '</g>')
    for i, (dx, dy, r) in enumerate([(0, 0, 15), (8, -45, 12), (-4, -85, 17), (10, -125, 11), (0, -160, 14)]):
        s.ekle(circle(945 + dx, 670 + dy, r, "#FFFFFF", sw=2.5))
    s.ekle(lk)
    s.ekle(etiket(1220, 330, "kabarcıklar", 40), ok(1120, 370, 975, 480))
    s.ekle(etiket(420, 330, "ıslanan kâğıt", 40), ok(520, 370, 690, 540))
    s.ekle(kisi("yusuf_yan_egilmis", 180, 1000, 560))
    kaydet(s, "P23")

def P24():  # kalemlik = 4 ; kalemlik + top = 9
    W, H = 1600, 1000; s = Sahne(W, H)
    xs, pw = paneller(s, 2, W, H, ["1. tartı", "2. tartı"])
    def kt(px, py, sc): return parca("kalemlik", px - 55 * sc, py + 2, yukseklik=95 * sc) + parca("top_oyuncak", px + 60 * sc, py + 2, yukseklik=100 * sc)
    for k, (sol, n, es) in enumerate([([P_("kalemlik", 120)], 4, "kalemlik"), ([kt], 9, "kalemlik + top")]):
        x0 = xs[k]; s.ekle(rect(x0 + 30, 800, pw - 60, 22, "#E3C79B", sw=3))
        tt, kk = terazi(x0 + pw / 2, 800, 0.85, 0, sol=sol, sag=[KUP(n, 44, satir=5)]); s.ekle(tt)
        s.ekle(etiket(x0 + pw / 2, 880, es, 40))
    kaydet(s, "P24")

def P25():  # Evet/Hayır çizelgesi
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.65)
    s.ekle(yazi(640, 90, "Ayşe'nin çizelgesi", 52, kalin=True, renk="#34507A"))
    s.ekle(tablo(40, 130, [260, 440, 480], 100, ["Varlık", "Kütlesi var mı?", "Yer kaplıyor mu?"],
                 [["süt", "Evet", "Evet"], ["ışık", "Hayır", "Hayır"], ["hava", "Evet", "Evet"], ["ses", "Hayır", "Hayır"]], bas_renk="#4A7FC1", zebra="#EAF1FA"))
    s.ekle(kisi("ayse_on_gosteren", 1420, 1000, 620, ayna=True))
    s.ekle(parca("sut_bardak", 200, 940, yukseklik=150), parca("el_feneri", 520, 940, yukseklik=110), parca("balon", 840, 940, yukseklik=200), parca("radyo", 1120, 940, yukseklik=130))
    kaydet(s, "P25")

def P26():  # bilmece: 3 sıvı
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_mutfak", W, H, 0.6)
    s.ekle(rect(30, 30, 1540, 150, "#FFF6E0", rx=18, sw=3.5))
    s.ekle(yazi(800, 92, "Bilmece: Hacmim 6 çentik, kütlem 5 birim küp.", 46, kalin=True, renk="#8A4B10"))
    s.ekle(yazi(800, 152, "Ben hangi kaptaki sıvıyım?", 46, renk="#8A4B10"))
    s.ekle(masa(60, 760, 1480, ayak=260))
    for x, sev, r, L, m in [(300, 6, LIMON, "A", 5), (800, 4, SUT, "B", 5), (1300, 6, AYRAN, "C", 7)]:
        s.ekle(silindir(x, 760, h=540, w=130, n=8, seviye=sev, renk=r), etiket(x + 160, 700, L, 46, dolgu="#FBE38E"))
        s.ekle(etiket(x, 835, "Kütlesi", 39), etiket(x, 905, f"{m} birim küp", 39))
    kaydet(s, "P26")

def P27():  # iki tanıtım kartı
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_okul_bahce", W, H, 0.55)
    k1, _ = kart(30, 30, 700, "Kerem'in tanıtımı", ["Topum kırmızıdır.", "Çok güzeldir.", "Yumuşacıktır."], bas_renk="#C0392B")
    k2, _ = kart(870, 30, 700, "Ayşe'nin tanıtımı", ["Kütlesi: 3 birim küp", "Hacmi: 9 çentik", "Çevresi: 50 cm"], bas_renk="#15936B")
    s.ekle(k1, k2)
    s.ekle(kisi("kerem_yan_duz", 300, 1000, 500), kisi("ayse_yan_duz", 1300, 1000, 520, ayna=True))
    s.ekle(sisik_top(80)(800, 960, 1))
    kaydet(s, "P27")

def P28():  # Ece'nin afişi
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.6)
    s.ekle(rect(400, 40, 1160, 700, "#FFFFFF", rx=16, sw=4), rect(400, 40, 1160, 110, "#8A6BB8", rx=16, sw=4))
    s.ekle(yazi(980, 115, "MADDE NEDİR?", 56, kalin=True, renk="#FFFFFF"))
    for i, c in enumerate(["Taşın kütlesi ve hacmi vardır.", "Hava yer kaplar.", "Işık yer kaplar ve maddedir.", "Su bir maddedir."]):
        yy = 250 + i * 130; s.ekle(numara(470, yy - 16, i + 1, 38), yazi(530, yy, c, 48, "start"))
    s.ekle(kisi("ece_on_gosteren", 200, 1000, 600))
    kaydet(s, "P28")

def P29():  # piktogram: eşyaların kütleleri
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.75)
    s.ekle(rect(30, 30, 1220, 940, "#FFFFFF", rx=16, sw=3.5))
    s.ekle(yazi(640, 105, "Eşyaların Kütleleri", 52, kalin=True, renk="#34507A"))
    for i, (ad, n, ciz) in enumerate([("silgi", 2, lambda x, y: silgi(x, y, 120)), ("kalemlik", 4, lambda x, y: parca("kalemlik", x, y, yukseklik=90)),
                                       ("kitap", 6, lambda x, y: parca("kitap_yigini", x, y, yukseklik=100)), ("matara", 3, lambda x, y: parca("su_matarasi", x, y, yukseklik=110))]):
        yy = 260 + i * 170
        s.ekle(ciz(130, yy + 40), yazi(220, yy + 12, ad, 46, "start", True))
        for j in range(n): s.ekle(rect(470 + j * 110, yy - 55, 90, 90, "#F29E4C", rx=10, sw=3))
        s.ekle(line(50, yy + 70, 1230, yy + 70, sw=2, color="#C9D3DD"))
    s.ekle(rect(470, 880, 70, 70, "#F29E4C", rx=8, sw=3), yazi(560, 930, "= 1 birim küp", 46, "start"))
    s.ekle(kisi("ayse_yan_duz", 1430, 1000, 600, ayna=True))
    kaydet(s, "P29")

def P30():  # hamur top -> yılan, kütle aynı
    W, H = 1600, 1000; s = Sahne(W, H)
    xs, pw = paneller(s, 2, W, H, ["Önce", "Sonra"])
    for k, (bic, et) in enumerate([("top", "top hamur"), ("yilan", "yılan hamur")]):
        x0 = xs[k]; s.ekle(rect(x0 + 30, 800, pw - 60, 22, "#E3C79B", sw=3))
        tt, kk = terazi(x0 + pw / 2, 800, 0.85, 0, sol=[HAMUR(bic, boy=1.1)], sag=[KUP(5, 46, satir=3)]); s.ekle(tt)
        s.ekle(etiket(x0 + 190, 880, et, 38), etiket(x0 + pw - 190, 880, "5 birim küp", 38))
    kaydet(s, "P30")

def P31():  # 5. çentik + 2 bilye tahmini
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.6)
    s.ekle(masa(330, 820, 1240, ayak=180))
    s.ekle(silindir(760, 820, h=660, w=140, seviye=5))
    s.ekle(I_BILYE(1, 30, "#D9574F")(1010, 820, 0), I_BILYE(1, 30, "#D9574F")(1090, 820, 0))
    k, _ = kart(1060, 120, 520, "Ölçüm notu", ["1 bilyenin hacmi:", "2 çentik"], bas_renk="#4A7FC1"); s.ekle(k)
    s.ekle(etiket(1050, 880, "özdeş bilyeler", 38))
    s.ekle(kisi("ece_yan_duz", 200, 1000, 560))
    kaydet(s, "P31")

def P32():  # görev - araç eşleme
    W, H = 1600, 1000; s = Sahne(W, H); s.ekle(rect(0, 0, W, H, "#FAFAF5", sw=0))
    s.ekle(yazi(800, 70, "Görevler", 50, kalin=True, renk="#34507A"))
    gor = [("Balın hacmi", lambda x, y: parca("bal_kavanozu", x, y, yukseklik=150)), ("Karpuzun kütlesi", lambda x, y: karpuz(x, y, 200)), ("Kurdelenin boyu", None)]
    for i, (ad, ciz) in enumerate(gor):
        x0 = 30 + i * 520; s.ekle(rect(x0, 100, 500, 360, "#FFFFFF", rx=14, sw=3))
        s.ekle(numara(x0 + 50, 150, i + 1, 36))
        if ciz: s.ekle(ciz(x0 + 250, 360))
        else: s.ekle(path(f"M{x0+80},300 C{x0+180},200 {x0+300},400 {x0+420},290", "none", sw=26, extra='style="stroke:#D9574F;stroke-linecap:round"'))
        s.ekle(yazi(x0 + 250, 430, ad, 44, kalin=True))
    s.ekle(yazi(800, 545, "Araçlar", 50, kalin=True, renk="#34507A"))
    for i, (L, ad) in enumerate([("a", "cetvel"), ("b", "terazi"), ("c", "silindir")]):
        x0 = 30 + i * 520; s.ekle(rect(x0, 580, 500, 390, "#F2F8FC", rx=14, sw=3))
        s.ekle(numara(x0 + 50, 630, L, 36, dolgu="#BFDCEF"))
        if ad == "cetvel": s.ekle(parca("cetvel", x0 + 250, 850, genislik=380))
        if ad == "terazi": s.ekle(terazi(x0 + 250, 930, 0.6, 0)[0])
        if ad == "silindir": s.ekle(silindir(x0 + 260, 940, h=330, w=90, n=5, seviye=2, s_boy=34))
    kaydet(s, "P32")

def CUVAL(w=230, h=200, renk="#F4F1EA"):
    return lambda px, py, sc: path(f"M{f(px-w/2)},{f(py)} Q{f(px-w/2-20)},{f(py-h*0.6)} {f(px-w*0.25)},{f(py-h)} L{f(px+w*0.25)},{f(py-h)} Q{f(px+w/2+20)},{f(py-h*0.6)} {f(px+w/2)},{f(py)} Z", renk, sw=3) + line(px - w * 0.25, py - h + 14, px + w * 0.25, py - h + 14, sw=3)

def P33():  # pamuk çuvalı - kum torbası
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_market", W, H, 0.5)
    s.ekle(masa(330, 800, 940, ayak=200))
    tt, kk = terazi(800, 800, 0.9, -9, sol=[CUVAL(200, 170)], sag=[CUVAL(110, 90, "#E2C27A")]); s.ekle(tt)
    s.ekle(etiket(kk[0][0], 870, "pamuk", 40), etiket(kk[1][0], 870, "kum", 40))
    s.ekle(kisi("esnaf_yan_gosteren", 160, 1000, 760), kisi("ayse_yan_duz", 1440, 1000, 540, ayna=True))
    s.ekle(balon_yazi(30, 20, 560, ["Büyük olan her zaman", "daha ağırdır."], 200, 260, ad="Satıcı"))
    s.ekle(balon_yazi(1010, 20, 560, ["Terazi bunu", "göstermiyor."], 1420, 450, ad="Ayşe"))
    kaydet(s, "P33")

def P34():  # Yusuf'un listesi
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_park", W, H, 0.45)
    for i, r in enumerate(["#D9574F", "#F29E4C", "#F7C948", "#6BAA5A", "#4A7FC1", "#8A6BB8"]):
        R = 520 - i * 26; s.ekle(f'<path d="M{f(420-R)},560 A{f(R)},{f(R)} 0 0 1 {f(420+R)},560" fill="none" stroke="{r}" stroke-width="26" opacity="0.85"/>')
    s.ekle(defter(860, 60, 720, ["1. yağmur damlası", "2. gökkuşağı", "3. çaydanlık buharı", "4. gök gürültüsü sesi"], baslik="Yusuf'un listesi"))
    s.ekle(kisi("yusuf_yan_yukari", 420, 1000, 520))
    kaydet(s, "P34")

# ---------------- OYSS ----------------
def P35():  # Ece'nin çalışma masası
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_yatak_oda", W, H, 0.55)
    s.ekle(masa(100, 720, 1400, ayak=280))
    s.ekle(isik_konisi(300, 450, 190, 460, 720), parca("masa_lambasi", 260, 722, yukseklik=300))
    s.ekle(parca("kitap_yigini", 560, 722, yukseklik=130))
    s.ekle(rect(760, 600, 110, 120, SU, sw=0), path("M750,560 L762,720 L868,720 L880,560", "none", sw=4))
    s.ekle(f'<ellipse cx="1260" cy="728" rx="170" ry="22" fill="#3A3A3A" opacity="0.3"/>', parca("oyuncak_ayi", 1150, 722, yukseklik=200))
    for x, y, t_ in [(330, 790, "lambanın ışığı"), (560, 860, "kitap"), (815, 790, "bardaktaki su"), (1150, 860, "oyuncak ayı"), (1330, 790, "ayının gölgesi")]:
        s.ekle(etiket(x, y, t_, 38))
    kaydet(s, "P35")

def P36():  # 2 balon - 1 balon
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.7)
    s.ekle(cubuk_terazi(800, 300, 10, B_IKI("#D9574F"), B_SIS("#4A7FC1", 70), L=360))
    s.ekle(etiket(560, 830, "2 şişirilmiş balon", 40), etiket(1180, 700, "1 şişirilmiş balon", 40))
    s.ekle(kisi("kerem_yan_duz", 140, 1000, 520))
    s.ekle(yazi(800, 960, "Balonların hepsi özdeştir.", 46, renk="#34507A"))
    kaydet(s, "P36")

def P37():  # ölçüm tablosu
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.7)
    s.ekle(yazi(560, 75, "Kerem'in ölçüm tablosu", 50, kalin=True, renk="#34507A"))
    s.ekle(tablo(40, 110, [360, 360, 300], 92, ["Nesne", "Kütlesi", "Hacmi"],
                 [["kalemtıraş", "1 birim küp", "1 çentik"], ["elma", "5 birim küp", "4 çentik"], ["portakal", "6 birim küp", "6 çentik"], ["top", "3 birim küp", "6 çentik"]]))
    s.ekle(masa(40, 820, 1040, ayak=180))
    s.ekle(rect(150, 770, 70, 50, "#9AA3AD", rx=6, sw=3), parca("elma", 400, 822, yukseklik=110), parca("portakal", 640, 822, yukseklik=110), sisik_top(60)(900, 820, 1))
    s.ekle(kisi("kerem_yan_duz", 1350, 1000, 600, ayna=True))
    kaydet(s, "P37")

def P38():  # deliksiz / delikli bardak
    W, H = 1600, 1000; s = Sahne(W, H)
    xs, pw = paneller(s, 2, W, H, ["A bardağı", "B bardağı"])
    for k, (su_ic, isl, delik, et) in enumerate([(34, False, False, "deliksiz"), (210, True, True, "dibi delikli")]):
        c = xs[k] + pw / 2; lg, lk = legen(c, 760, 560, 330, 0.85)
        s.ekle(lg, bardak_ters(c, 380, 190, 280, su_ic, True, isl, delik), lk)
        if delik:
            for dy in (0, -40, -80): s.ekle(circle(c, 360 + dy - 10, 10, "#FFFFFF", sw=2))
        s.ekle(etiket(c, 850, et, 40))
    kaydet(s, "P38")

def P39():  # tanıtım kartı doldurma (taş)
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.65)
    s.ekle(rect(20, 780, 1060, 22, "#E3C79B", sw=3))
    tt, kk = terazi(300, 780, 0.62, 0, sol=[TAS(150)], sag=[KUP(7, 70, satir=3)]); s.ekle(tt)
    s.ekle(silindir(700, 780, h=560, w=110, n=8, seviye=2), silindir(1010, 780, h=560, w=110, n=8, seviye=5, icerik=[I_TAS(85)]))
    s.ekle(etiket(300, 850, "tartı", 40), etiket(690, 850, "önce", 40), etiket(1010, 920, "taş konunca", 40))
    k, _ = kart(1110, 80, 470, "Taşım", ["Rengi: gri", "Kütlesi: ......", "Hacmi: ......"], bas_renk="#5E6670"); s.ekle(k)
    s.ekle(kisi("ayse_yan_duz", 1380, 1000, 470, ayna=True))
    kaydet(s, "P39")

def P40():  # A = 6 ; A + B = 10
    W, H = 1600, 1000; s = Sahne(W, H)
    xs, pw = paneller(s, 2, W, H, ["1. tartı", "2. tartı"])
    def ab(px, py, sc): return kutu(px - 55 * sc, py, 95 * sc, 90 * sc, "#4A7FC1", "A", 50 * sc) + kutu(px + 55 * sc, py, 95 * sc, 90 * sc, "#6BAA5A", "B", 50 * sc)
    for k, (sol, n) in enumerate([([KUTU(110, 100, "#4A7FC1", "A")], 6), ([ab], 10)]):
        x0 = xs[k]; s.ekle(rect(x0 + 30, 800, pw - 60, 22, "#E3C79B", sw=3))
        tt, kk = terazi(x0 + pw / 2, 800, 0.85, 0, sol=sol, sag=[KUP(n, 42, satir=5)]); s.ekle(tt)
        s.ekle(etiket(x0 + pw - 230, 880, f"{n} birim küp", 38))
    kaydet(s, "P40")

def mum(x, zy, sonuk=True):
    o = rect(x - 30, zy - 200, 60, 200, "#F4F1EA", rx=6, sw=3) + line(x, zy - 200, x, zy - 225, sw=4)
    if sonuk:
        for i in range(4):
            o += path(f"M{x},{zy-230-i*60} q-30,-25 0,-50 q30,-25 0,-50", "none", sw=12, extra='style="stroke:#9AA3AD;stroke-linecap:round;opacity:0.7"') if i % 2 == 0 else ""
    return o

def P41():  # duman ve ses görüşleri
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_salon", W, H, 0.55)
    s.ekle(masa(500, 760, 600, ayak=240))
    s.ekle(mum(700, 760), parca("radyo", 950, 762, yukseklik=150))
    for dx in (0, 40, 80): s.ekle(path(f"M{1040+dx},640 q20,-20 0,-40 q-20,-20 0,-40", "none", sw=6, extra='style="stroke:#5E6670"'))
    s.ekle(etiket(700, 830, "duman", 40), etiket(950, 830, "ses", 40))
    s.ekle(kisi("ayse_on_duz", 260, 1000, 520), kisi("kerem_on_duz", 1360, 1000, 520))
    s.ekle(balon_yazi(20, 20, 640, ["Duman madde değildir;", "çünkü elimle tutamam."], 280, 480, ad="Ayşe"))
    s.ekle(balon_yazi(940, 20, 640, ["Ses madde değildir;", "kütlesi ve hacmi yoktur."], 1360, 480, ad="Kerem"))
    kaydet(s, "P41")

def P42():  # hamur top -> 3 parça
    W, H = 1600, 1000; s = Sahne(W, H)
    xs, pw = paneller(s, 2, W, H, ["Önce", "Sonra"])
    def parcali(px, py, sc): return circle(px - 60 * sc, py - 30 * sc, 30 * sc, "#E98BB0", sw=3) + circle(px + 10 * sc, py - 28 * sc, 28 * sc, "#E98BB0", sw=3) + circle(px + 72 * sc, py - 26 * sc, 26 * sc, "#E98BB0", sw=3)
    for k, (sol, sag, q, et) in enumerate([([HAMUR("top", boy=1.1)], [KUP(8, 44, satir=4)], False, "8 birim küp"), ([parcali], [], True, "?")]):
        x0 = xs[k]; s.ekle(rect(x0 + 30, 800, pw - 60, 22, "#E3C79B", sw=3))
        tt, kk = terazi(x0 + pw / 2, 800, 0.85, 0, sol=sol, sag=sag, soru_sag=q); s.ekle(tt)
        s.ekle(etiket(x0 + 190, 880, "oyun hamuru", 38))
        if not q: s.ekle(etiket(x0 + pw - 170, 880, et, 38))
    kaydet(s, "P42")

def P43(): grafik("P43", ["Araba", "Top", "Bebek", "Ayıcık"], [7, 3, 4, 6], "Oyuncakların Kütleleri", "Kütle (birim küp)", ymax=8, renk="#6BAA5A")

def P44():  # ölçüm görevleri ve araçlar
    W, H = 1600, 1100; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.6)
    s.ekle(masa(40, 400, 1520, ayak=0, kal=26))
    s.ekle(terazi(270, 400, 0.55, 0)[0], silindir(800, 400, h=360, w=90, n=5, seviye=0, s_boy=34), parca("cetvel", 1330, 400, genislik=300))
    for x, L, ad in [(270, "a", ["eşit kollu", "terazi"]), (800, "b", ["dereceli", "silindir"]), (1330, "c", ["cetvel"])]:
        s.ekle(numara(x - 200, 330, L, 38, dolgu="#BFDCEF"))
        for j, w_ in enumerate(ad): s.ekle(yazi(x, 480 + j * 52, w_, 46, kalin=True, renk="#34507A"))
    for i, (kim, ad, sat) in enumerate([("kerem_on_duz", "Kerem", ["Kitabımın boyunu", "ölçeceğim."]), ("ayse_on_duz", "Ayşe", ["Sütün hacmini", "ölçeceğim."]), ("yusuf_on_duz", "Yusuf", ["Elmanın kütlesini", "ölçeceğim."])]):
        x0 = 20 + i * 530
        s.ekle(balon_yazi(x0, 590, 500, sat, x0 + 250, 790, ad=ad), kisi(kim, x0 + 250, 1100, 300))
    kaydet(s, "P44")

def SISE(madde_renk, ad, h=170):
    def ciz(px, py, s):
        hh = h * s; w = hh * 0.42
        return (rect(px - w / 2 + 5, py - hh * 0.65, w - 10, hh * 0.65 - 4, madde_renk, rx=6, sw=0) +
                path(f"M{f(px-w/2)},{f(py)} L{f(px-w/2)},{f(py-hh*0.7)} Q{f(px-w/2)},{f(py-hh*0.8)} {f(px-w*0.18)},{f(py-hh*0.86)} L{f(px-w*0.18)},{f(py-hh)} L{f(px+w*0.18)},{f(py-hh)} L{f(px+w*0.18)},{f(py-hh*0.86)} Q{f(px+w/2)},{f(py-hh*0.8)} {f(px+w/2)},{f(py-hh*0.7)} L{f(px+w/2)},{f(py)} Z", "#DDEFF7", sw=3, extra='fill-opacity="0.25"') +
                rect(px - w * 0.22, py - hh - 14 * s, w * 0.44, 16 * s, "#5E6670", rx=3, sw=2))
    return ciz

def P45():  # bal ve su: aynı hacim
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_mutfak", W, H, 0.6)
    s.ekle(masa(40, 800, 1520, ayak=200))
    s.ekle(silindir(180, 800, h=560, w=120, n=8, seviye=6, renk=SU), silindir(430, 800, h=560, w=120, n=8, seviye=6, renk=BAL))
    s.ekle(etiket(180, 860, "su", 40), etiket(430, 860, "bal", 40))
    tt, kk = terazi(1000, 800, 0.9, -8, sol=[SISE(SU, "su")], sag=[SISE(BAL, "bal")]); s.ekle(tt)
    s.ekle(etiket(kk[0][0], 860, "su", 40), etiket(kk[1][0], 860, "bal", 40))
    s.ekle(yazi(1000, 950, "Şişeler özdeştir.", 44, renk="#34507A"))
    s.ekle(kisi("ece_yan_duz", 1470, 1000, 460, ayna=True))
    kaydet(s, "P45")

if __name__ == "__main__":
    ad = sys.argv[1:] or [k for k in sorted(globals()) if k.startswith("P") and k[1:].isdigit()]
    for k in ad: globals()[k]()
