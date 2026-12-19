"""HB.1.2.1 (pilot tarzı) (19.12.2026) · yazılı, zengin, tekrarsız görseller (karma yol: Gemini parçası + kod).
Her görsel yalnız bir soruda kullanılır. Etiket, balon yazısı, tablo başlığı görselin içine kodla yazılır.
Çalıştır: python3 -I pilot_sahneler.py [P01 P02 ...]"""
import sys, os, math, html, re
sys.path.insert(0, "/mnt/project-files/vektor_cizim")
from vektorkit import Sahne, P
from vektorkit.kutuphane import parca, dizin
from vektorkit.core import rect, circle, ellipse, path, poly, line, f
from vektorkit.parcalar import kirp, cerceve
from vektorkit.nesne import mantar_pano, raptiye
from PIL import ImageFont

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KOD = "HB.1.2.1"
D = dizin()
FONT = "DejaVu Sans"
_F = {}
def _font(fs, kalin):
    k = (round(fs), kalin)
    if k not in _F:
        _F[k] = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if kalin else ""), round(fs))
    return _F[k]
def olc(t, fs, kalin=False): return _font(fs, kalin).getlength(t)

KOYU = "#2B2B2B"
RENK = dict(ece="#E8879C", kerem="#4A90C8", ayse="#5E9E52", yusuf="#D9574F", ogrt="#7A6FB0")

# ---------------------------------------------------------------- yazı
def yazi(x, y, t, fs=44, anchor="middle", kalin=False, renk=KOYU, extra=""):
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{FONT}" font-size="{f(fs)}" text-anchor="{anchor}" '
            f'font-weight="{"bold" if kalin else "normal"}" fill="{renk}" {extra}>{html.escape(t)}</text>')

def cok_satir(x, y, satirlar, fs=44, anchor="middle", kalin=False, renk=KOYU, lh=1.22):
    """y = ilk satırın taban çizgisi."""
    return "".join(yazi(x, y + i * fs * lh, s, fs, anchor, kalin, renk) for i, s in enumerate(satirlar))

def balon(cx, cy, metin, tx, ty, fs=46, kalin=False, dolgu="#FFFFFF", kenar=None, pad=26, W=1600):
    """Yazılı konuşma balonu. (cx, cy) balonun merkezi; kuyruk (tx, ty) noktasına uzanır. metin: '\\n' ile satırlar."""
    sat = metin.split("\n")
    w = max(olc(s, fs, kalin) for s in sat) + 2 * pad + 10
    h = len(sat) * fs * 1.22 + 2 * pad - fs * 0.22
    x = min(max(cx - w / 2, 8), W - w - 8); y = cy - h / 2
    kk = kenar or P["kontur"]
    # kuyruk tabanı: balonun hedefe bakan kenarı
    if ty > y + h: bx, by, yatay = min(max(tx, x + 45), x + w - 45), y + h, True
    elif ty < y: bx, by, yatay = min(max(tx, x + 45), x + w - 45), y, True
    else: bx, by, yatay = (x + w if tx > x + w else x), min(max(ty, y + 30), y + h - 30), False
    if yatay: p1, p2 = (bx - 22, by), (bx + 22, by)
    else: p1, p2 = (bx, by - 20), (bx, by + 20)
    o = (f'<polygon points="{f(p1[0])},{f(p1[1])} {f(p2[0])},{f(p2[1])} {f(tx)},{f(ty)}" fill="{dolgu}" stroke="{kk}" stroke-width="3" stroke-linejoin="round"/>'
         + f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(min(34, h/2.4))}" fill="{dolgu}" stroke="{kk}" stroke-width="3"/>')
    # kuyruk dibini kapat
    if yatay: o += f'<rect x="{f(bx-20)}" y="{f(by-3 if by==y+h else by-3)}" width="40" height="6" fill="{dolgu}"/>'
    else: o += f'<rect x="{f(bx-3)}" y="{f(by-18)}" width="6" height="36" fill="{dolgu}"/>'
    o += cok_satir(x + w / 2, y + pad + fs * 0.8, sat, fs, kalin=kalin)
    return o

def soru_balonu(cx, cy, tx, ty, r=60):
    """Yalnız 'boşluğa ne gelir' sorusu için: içinde soru işareti olan balon."""
    return balon(cx, cy, "?", tx, ty, fs=70, kalin=True, dolgu="#FFF4C2")

def ad(x, y, t, renk=None, fs=40, dolgu="#FFFFFF"):
    """Ad etiketi (merkez x, üst y)."""
    w = olc(t, fs, True) + 40; h = fs * 1.45
    return (rect(x - w / 2, y, w, h, dolgu, rx=h / 2, sw=3, extra=f'style="stroke:{renk or P["kontur"]}"')
            + yazi(x, y + h * 0.72, t, fs, kalin=True, renk=renk or KOYU))

def no(x, y, n, r=34, dolgu="#FFD54A"):
    return circle(x, y, r, dolgu, sw=3) + yazi(x, y + r * 0.42, str(n), r * 1.15, kalin=True)

def tik(x, y, s=1.0, renk=None):
    return f'<path d="M{f(x-34*s)},{f(y)} L{f(x-8*s)},{f(y+28*s)} L{f(x+38*s)},{f(y-32*s)}" fill="none" stroke="{renk or "#2E8B3E"}" stroke-width="{f(13*s)}" stroke-linecap="round" stroke-linejoin="round"/>'
def carpi(x, y, s=1.0, renk=None):
    a = 26 * s
    return f'<path d="M{f(x-a)},{f(y-a)} L{f(x+a)},{f(y+a)} M{f(x+a)},{f(y-a)} L{f(x-a)},{f(y+a)}" stroke="{renk or P["kirmizi"]}" stroke-width="{f(12*s)}" stroke-linecap="round"/>'

def ok(x1, y1, x2, y2, renk=None, k=7, uc=30, kesik=False):
    r = renk or P["koyu_gri"]
    a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - uc * math.cos(a), y2 - uc * math.sin(a)
    p1 = (bx + uc * 0.6 * math.sin(a), by - uc * 0.6 * math.cos(a)); p2 = (bx - uc * 0.6 * math.sin(a), by + uc * 0.6 * math.cos(a))
    da = 'stroke-dasharray="18 12"' if kesik else ""
    return (f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(bx)}" y2="{f(by)}" stroke="{r}" stroke-width="{k}" stroke-linecap="round" {da}/>'
            f'<polygon points="{f(x2)},{f(y2)} {f(p1[0])},{f(p1[1])} {f(p2[0])},{f(p2[1])}" fill="{r}"/>')

# ---------------------------------------------------------------- kişiler, arka plan
COCUK, YETISKIN = 430, 600
def _kim(a):
    return "_".join(a.split("_")[:2]) if a.startswith(("ogrt", )) else a.split("_")[0]
def kisi(a, x, y, boy=None, ayna=False):
    """Kadro karakteri; ölçek on_duz pozuna göre (oturan da aynı kişi boyunda)."""
    k = _kim(a); ref = D[k + "_on_duz"]["h"]
    boy = boy or (YETISKIN if k in ("ogrt_k", "ogrt_e", "anne", "baba") else COCUK)
    return parca(a, x, y, yukseklik=D[a]["h"] * boy / ref, ayna=ayna)
def gen(a, boy=None):
    k = _kim(a); boy = boy or (YETISKIN if k in ("ogrt_k", "ogrt_e", "anne", "baba") else COCUK)
    return D[a]["w"] * boy / D[k + "_on_duz"]["h"]

_n = [0]
def arka(ad_, x=0, y=0, w=1600, h=900, kx=0.5, ky=1.0, ic=()):
    """Arka plan levhasını (x,y,w,h) kutusuna doldurur, kırpar; ic = aynı koordinatta üstüne çizilecekler."""
    _n[0] += 1
    sc = max(w / D[ad_]["w"], h / D[ad_]["h"]); bw, bh = D[ad_]["w"] * sc, D[ad_]["h"] * sc
    ox = x + (w - bw) * kx; oy = y + (h - bh) * ky
    g = parca(ad_, ox + bw / 2, oy + bh, genislik=bw) + "".join(ic)
    return kirp(f"k{_n[0]}", x, y, w, h, g)

def panel(s, x, y, w, h, ic, ap=None, numara=None, kx=0.5, ky=1.0, alt_yazi=None):
    """Kırpılmış panel; ic panel koordinatlı (0..w, 0..h)."""
    _n[0] += 1
    g = []
    if ap:
        sc = max(w / D[ap]["w"], h / D[ap]["h"]); bw, bh = D[ap]["w"] * sc, D[ap]["h"] * sc
        g.append(parca(ap, (w - bw) * kx + bw / 2, (h - bh) * ky + bh, genislik=bw))
    g += ic
    s.ekle(kirp(f"p{_n[0]}", x, y, w, h, f'<g transform="translate({f(x)},{f(y)})">' + "".join(g) + "</g>"),
           cerceve(x, y, w, h, renk=P["kontur"], sw=4))
    if numara is not None: s.ekle(no(x + 42, y + 42, numara))
    if alt_yazi: s.ekle(yazi(x + w / 2, y + h + 52, alt_yazi, 42, kalin=True))

def tahta(x, y, w, h, satirlar, fs=44, renk="#2F5D46"):
    """Yeşil yazı tahtası (tebeşir yazısı)."""
    o = rect(x - 12, y - 12, w + 24, h + 24, P["kahve"], rx=8) + rect(x, y, w, h, renk, rx=4)
    n = len(satirlar); top = y + (h - n * fs * 1.3) / 2 + fs
    for i, s_ in enumerate(satirlar):
        o += yazi(x + w / 2, top + i * fs * 1.3, s_, fs, kalin=True, renk="#FFFFFF")
    return o

def kart(x, y, w, baslik, satirlar, renk="#4A90C8", fs=40, bfs=42, sol=True, h=None):
    """Bilgi kartı/afiş: renkli başlık şeridi + satırlar. satır: str ya da (etiket, değer)."""
    lh = fs * 1.5; bh = bfs * 1.7
    hh = h or bh + 26 + len(satirlar) * lh + 10
    o = rect(x + 8, y + 10, w, hh, "#000000", rx=16, sw=0, extra='fill-opacity="0.15"') + rect(x, y, w, hh, "#FFFFFF", rx=16, sw=3)
    o += rect(x, y, w, bh, renk, rx=16, sw=3) + rect(x + 1.5, y + bh - 18, w - 3, 18, renk, sw=0)
    o += line(x, y + bh, x + w, y + bh, sw=3)
    o += yazi(x + w / 2, y + bh * 0.68, baslik, bfs, kalin=True, renk="#FFFFFF")
    for i, s_ in enumerate(satirlar):
        yy = y + bh + 26 + (i + 0.72) * lh
        if isinstance(s_, tuple):
            e, d = s_
            o += yazi(x + 28, yy, e, fs, anchor="start") + yazi(x + 36 + olc(e, fs), yy, d, fs, anchor="start", kalin=True, renk="#1F4E8C")
        else:
            o += yazi(x + 28 if sol else x + w / 2, yy, s_, fs, anchor="start" if sol else "middle")
    return o, hh

def pano(x, y, w, h):
    return mantar_pano(x, y, w, h)

def kagit(x, y, w, h, renk="#FFFFFF", rx=10):
    return rect(x + 7, y + 9, w, h, "#000000", rx=rx, sw=0, extra='fill-opacity="0.15"') + rect(x, y, w, h, renk, rx=rx, sw=3)

def ikon(a, cx, cy, h, ayna=False):
    return parca(a, cx, cy, yukseklik=h, capa="merkez", ayna=ayna)

def yuz(cx, cy, r, renk="#F7C948"):
    """Gülen yüz simgesi (resimli grafik birimi)."""
    return (circle(cx, cy, r, renk, sw=3) + circle(cx - r * 0.35, cy - r * 0.2, r * 0.11, KOYU, sw=0)
            + circle(cx + r * 0.35, cy - r * 0.2, r * 0.11, KOYU, sw=0)
            + path(f"M{f(cx-r*0.45)},{f(cy+r*0.2)} Q{f(cx)},{f(cy+r*0.65)} {f(cx+r*0.45)},{f(cy+r*0.2)}", "none", sw=4))

def masa_on(x, y, w, renk=None, bacak=150):
    """Önden masa; üst yüzey y."""
    return (rect(x + 18, y + 20, 18, bacak, P["kahve"], sw=2.5) + rect(x + w - 36, y + 20, 18, bacak, P["kahve"], sw=2.5)
            + rect(x, y, w, 26, renk or P["ahsap"], rx=6, sw=3))

def kapi(x, y, w, h, acik=True):
    o = rect(x, y, w, h, "#8A5A35", sw=3)
    o += rect(x + 10, y + 10, w - 20, h - 10, "#C99B6A" if not acik else "#F5E9D3", sw=3)
    if acik: o += poly([(x + 10, y + 10), (x + w * 0.45, y + 40), (x + w * 0.45, y + h - 20), (x + 10, y + h)], "#B07A48", sw=3)
    return o

def sandalye(x, zemin, renk=None, sirt_sag=True, s_=1.0):
    """Önden-yandan boş sandalye. x = oturak ortası."""
    r = renk or P["mavi"]; oy = zemin - 190 * s_; w = 150 * s_
    sx = x + w / 2 - 16 * s_ if sirt_sag else x - w / 2
    return (rect(x - w / 2 + 8 * s_, oy + 14 * s_, 12 * s_, 176 * s_, P["gri"], sw=2.5) + rect(x + w / 2 - 20 * s_, oy + 14 * s_, 12 * s_, 176 * s_, P["gri"], sw=2.5)
            + rect(sx, oy - 170 * s_, 16 * s_, 180 * s_, r, rx=4, sw=3) + rect(sx + (-30 * s_ if sirt_sag else 0), oy - 170 * s_, 46 * s_, 70 * s_, r, rx=8, sw=3)
            + rect(x - w / 2, oy, w, 20 * s_, r, rx=5, sw=3))

def kaydet(s, kod):
    yol = os.path.join(OUT, f"{KOD}_{kod}")
    os.environ["VK_SVG"] = "0"
    s.kaydet(yol, png_genislik=1600)
    print("✓", kod)


# ================================================================ HB.1.2.1 ek yardımcılar
AD = {"ece": "Ece", "kerem": "Kerem", "ayse": "Ayşe", "yusuf": "Yusuf"}

def saat(cx, cy, r, h, m=0, renk="#FFFFFF"):
    """Analog saat: h saat, m dakika."""
    o = circle(cx, cy, r, renk, sw=5, extra=f'style="stroke:{P["kirmizi"]}"')
    for i in range(12):
        a = math.radians(i * 30)
        o += line(cx + r * 0.82 * math.sin(a), cy - r * 0.82 * math.cos(a), cx + r * 0.95 * math.sin(a), cy - r * 0.95 * math.cos(a), sw=4)
    for i, t in [(12, "12"), (3, "3"), (6, "6"), (9, "9")]:
        a = math.radians(i * 30)
        if r * 0.3 >= 40: o += yazi(cx + r * 0.66 * math.sin(a), cy - r * 0.66 * math.cos(a) + r * 0.11, t, r * 0.3, kalin=True)
        else: o += line(cx + r * 0.7 * math.sin(a), cy - r * 0.7 * math.cos(a), cx + r * 0.95 * math.sin(a), cy - r * 0.95 * math.cos(a), sw=8)
    ah = math.radians((h % 12) * 30 + m * 0.5); am = math.radians(m * 6)
    o += line(cx, cy, cx + r * 0.45 * math.sin(ah), cy - r * 0.45 * math.cos(ah), sw=9)
    o += line(cx, cy, cx + r * 0.72 * math.sin(am), cy - r * 0.72 * math.cos(am), sw=6)
    return o + circle(cx, cy, r * 0.07, KOYU, sw=0)

def ay_s(cx, cy, r, renk="#F7C948"):
    """Hilal ay simgesi (iki çember farkı)."""
    dx, dy, r2 = r * 0.55, -r * 0.25, r * 0.85
    d = math.hypot(dx, dy); a = (r * r - r2 * r2 + d * d) / (2 * d); hh = math.sqrt(max(r * r - a * a, 0))
    ux, uy = dx / d, dy / d
    px, py = cx + a * ux, cy + a * uy
    x1, y1 = px - hh * uy, py + hh * ux; x2, y2 = px + hh * uy, py - hh * ux
    return path(f"M{f(x1)},{f(y1)} A{f(r)},{f(r)} 0 1 1 {f(x2)},{f(y2)} A{f(r2)},{f(r2)} 0 0 0 {f(x1)},{f(y1)} Z", renk, sw=3)

def gunes_s(cx, cy, r, renk="#F7C948"):
    o = ""
    for i in range(8):
        a = math.radians(i * 45)
        o += line(cx + r * 1.2 * math.cos(a), cy + r * 1.2 * math.sin(a), cx + r * 1.6 * math.cos(a), cy + r * 1.6 * math.sin(a), sw=5, color="#E0A100")
    return o + circle(cx, cy, r, renk, sw=3)

def bardak(cx, cy, h, dolu=True):
    """Su bardağı simgesi (alt orta cy)."""
    w = h * 0.7
    o = poly([(cx - w / 2, cy - h), (cx + w / 2, cy - h), (cx + w * 0.38, cy), (cx - w * 0.38, cy)], "#EAF6FD", sw=3)
    if dolu: o += poly([(cx - w * 0.46, cy - h * 0.72), (cx + w * 0.46, cy - h * 0.72), (cx + w * 0.38, cy - 2), (cx - w * 0.38, cy - 2)], "#7FC3EA", sw=0)
    return o + poly([(cx - w / 2, cy - h), (cx + w / 2, cy - h), (cx + w * 0.38, cy), (cx - w * 0.38, cy)], "none", sw=3)

def yildiz_s(cx, cy, r, renk="#F7C948"):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.45; a = math.radians(-90 + i * 36)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts, renk, sw=3)

def uzgun(cx, cy, r, renk="#9EC5E8"):
    return (circle(cx, cy, r, renk, sw=3) + circle(cx - r * 0.35, cy - r * 0.2, r * 0.11, KOYU, sw=0)
            + circle(cx + r * 0.35, cy - r * 0.2, r * 0.11, KOYU, sw=0)
            + path(f"M{f(cx-r*0.45)},{f(cy+r*0.5)} Q{f(cx)},{f(cy+r*0.05)} {f(cx+r*0.45)},{f(cy+r*0.5)}", "none", sw=4))

def etiket(cx, y, t, fs=44, dolgu="#FFFFFF", renk=KOYU, kenar=None):
    """Ortalanmış küçük yazı kutusu (üst y)."""
    w = olc(t, fs, True) + 36; h = fs * 1.45
    return rect(cx - w / 2, y, w, h, dolgu, rx=12, sw=3, extra=f'style="stroke:{kenar}"' if kenar else "") + yazi(cx, y + h * 0.72, t, fs, kalin=True, renk=renk)

def tabak(cx, cy, rx=120, ry=40):
    return ellipse(cx, cy + 6, rx, ry, "#DADDE2", sw=3) + ellipse(cx, cy, rx, ry, "#FFFFFF", sw=3)

def sut_kutusu(cx, alt, h=150, yaz="SÜT"):
    w = h * 0.55
    o = rect(cx - w / 2, alt - h, w, h, "#FFFFFF", rx=6, sw=3) + poly([(cx - w / 2, alt - h), (cx, alt - h - w * 0.45), (cx + w / 2, alt - h)], "#4A90C8", sw=3)
    o += rect(cx - w / 2, alt - h * 0.62, w, h * 0.34, "#4A90C8", sw=0) + yazi(cx, alt - h * 0.38, yaz, h * 0.2, kalin=True, renk="#FFFFFF")
    return o

def kizartma(cx, alt, h=110):
    o = poly([(cx - h * 0.4, alt - h * 0.55), (cx + h * 0.4, alt - h * 0.55), (cx + h * 0.32, alt), (cx - h * 0.32, alt)], P["kirmizi"], sw=3)
    for i in range(6):
        x = cx - h * 0.3 + i * h * 0.12
        o = rect(x, alt - h * (0.95 + 0.06 * (i % 2)), h * 0.09, h * 0.6, "#F2C14E", rx=3, sw=2) + o
    return o

def solgun_bitki(cx, alt, h=260):
    """Kurumuş, boynu bükük bitki (saksı ile)."""
    o = parca("saksi_bos", cx, alt, yukseklik=h * 0.42)
    top = alt - h * 0.4
    o += path(f"M{f(cx)},{f(top)} Q{f(cx+10)},{f(top-h*0.45)} {f(cx+h*0.25)},{f(top-h*0.3)}", "none", sw=8, extra='style="stroke:#9C8A4A"')
    for dx, dy, a in [(-30, -h * 0.25, -40), (h * 0.25, -h * 0.28, 60), (25, -h * 0.4, 20)]:
        o += ellipse(cx + dx, top + dy, 32, 14, "#C8B860", sw=3, extra=f'transform="rotate({a} {f(cx+dx)} {f(top+dy)})"')
    return o

def mikrop(cx, cy, r, renk="#7DBE5A"):
    o = ""
    for i in range(8):
        a = math.radians(i * 45)
        o += line(cx + r * math.cos(a), cy + r * math.sin(a), cx + r * 1.4 * math.cos(a), cy + r * 1.4 * math.sin(a), sw=4, color="#4E8A45")
    return o + circle(cx, cy, r, renk, sw=3) + circle(cx - r * 0.3, cy - r * 0.2, r * 0.13, KOYU, sw=0) + circle(cx + r * 0.3, cy - r * 0.2, r * 0.13, KOYU, sw=0)

def tablo(s, x0, y0, basliklar, satirlar, cw, rh, ilk_w=None, bas_renk="#FFE9A8", fs=44):
    """Basit tablo; hücre str ya da çizim fonksiyonu f(cx, cy)."""
    ilk_w = ilk_w or cw
    xs = [x0] + [x0 + ilk_w + i * cw for i in range(len(basliklar))]
    ws = [ilk_w] + [cw] * (len(basliklar) - 1)
    for j, b in enumerate(basliklar):
        s.ekle(rect(xs[j], y0, ws[j], rh, bas_renk, sw=3))
        if b: s.ekle(yazi(xs[j] + ws[j] / 2, y0 + rh / 2 + fs * 0.36, b, fs, kalin=True))
    for i, sat in enumerate(satirlar):
        yy = y0 + rh * (i + 1)
        for j, c in enumerate(sat):
            s.ekle(rect(xs[j], yy, ws[j], rh, "#F4F6F8" if j == 0 else "#FFFFFF", sw=3))
            if callable(c): s.ekle(c(xs[j] + ws[j] / 2, yy + rh / 2))
            else: s.ekle(yazi(xs[j] + ws[j] / 2, yy + rh / 2 + fs * 0.36, c, fs, kalin=(j == 0)))

def cerceveli(s, baslik, renk="#8A6100", h=1000, zemin="#FFFDF4"):
    s.ekle(rect(20, 20, 1560, h - 40, zemin, rx=20, sw=4))
    s.ekle(yazi(800, 100, baslik, 54, kalin=True, renk=renk))

def banyo_duvar(w=1600, h=900):
    o = rect(0, 0, w, h, "#E3F1F7", sw=0)
    for x in range(0, w, 100):
        o += line(x, 0, x, h * 0.72, sw=2, color="#C5DCE6")
    for y in range(0, int(h * 0.72), 100):
        o += line(0, y, w, y, sw=2, color="#C5DCE6")
    return o + rect(0, h * 0.72, w, h * 0.28, "#C9B79C", sw=0)

# ================================================================ TEST GÖRSELLERİ
def P01():
    """Kahvaltı masası: ekmek, peynir, zeytin, yumurta, süt kutusu; anne ve Ayşe."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_mutfak"))
    s.ekle(kisi("anne_yan_oturan", 140, 880), kisi("ayse_yan_oturan", 1470, 880, ayna=True))
    s.ekle(masa_on(240, 560, 1120, bacak=300))
    xs = [365, 590, 815, 1040, 1250]
    s.ekle(parca("ekmek", xs[0], 560, yukseklik=120), tabak(xs[1], 548, 100, 30), parca("peynir_dilim", xs[1], 548, yukseklik=80),
           tabak(xs[2], 548, 100, 30), parca("zeytin", xs[2], 548, yukseklik=90), tabak(xs[3], 548, 100, 30), parca("yumurta", xs[3] - 30, 548, yukseklik=80),
           parca("yumurta", xs[3] + 30, 548, yukseklik=80), sut_kutusu(xs[4], 560, 180))
    for x, t_ in zip(xs, ["Ekmek", "Peynir", "Zeytin", "Yumurta", "Süt"]):
        s.ekle(etiket(x, 612, t_, 44))
    s.ekle(balon(700, 150, "Güne kahvaltıyla\nbaşlayalım!", 160, 420, fs=48))
    kaydet(s, "P01")

def P02():
    """Üç beslenme kutusu, ad etiketli."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(masa_on(40, 560, 1520, bacak=320))
    ic = {"ece": [("sandvic", 110), ("elma", 100), ("su_matarasi", 150)],
          "kerem": [("cips_paket", 140), ("gazoz_kutu", 130), ("cikolata_kare", 90)],
          "ayse": [("yogurt_kase", 90), ("havuc", 130), ("muz", 90)]}
    for i, k in enumerate(["ece", "kerem", "ayse"]):
        x = 80 + i * 500
        s.ekle(rect(x, 330, 440, 230, "#FFFFFF", rx=24, sw=4, extra=f'style="stroke:{RENK[k]};stroke-width:7"'))
        for j, (a, h) in enumerate(ic[k]):
            s.ekle(parca(a, x + 85 + j * 135, 540, yukseklik=h))
        s.ekle(ad(x + 220, 250, {"ece": "Ece'nin kutusu", "kerem": "Kerem'in kutusu", "ayse": "Ayşe'nin kutusu"}[k], RENK[k], fs=44))
    s.ekle(etiket(800, 40, "BESLENME SAATİ", 56, dolgu="#2F5D46", renk="#FFFFFF"))
    kaydet(s, "P02")

def P03():
    """Resimli grafik: dün gece kaç saat uyuduk (1 ay = 1 saat)."""
    s = Sahne(1600, 1000)
    cerceveli(s, "DÜN GECE KAÇ SAAT UYUDUK?", "#34507A", zemin="#F4F7FD")
    veri = [("Ece", "ece", 10), ("Kerem", "kerem", 7), ("Ayşe", "ayse", 9), ("Yusuf", "yusuf", 10)]
    for i, (t, k, n) in enumerate(veri):
        y = 230 + i * 165
        s.ekle(rect(60, y - 72, 1480, 144, "#FFFFFF" if i % 2 else "#E6EEFA", rx=12, sw=2))
        s.ekle(kirp(f"g3{i}", 70, y - 70, 120, 140, kisi(f"{k}_on_duz", 130, y + 260, boy=300)))
        s.ekle(yazi(205, y + 16, t, 48, anchor="start", kalin=True, renk=RENK[k]))
        s.ekle(line(400, y - 66, 400, y + 66, sw=3, color=P["gri"]))
        for j in range(n): s.ekle(ay_s(470 + j * 107, y, 44))
    s.ekle(rect(560, 875, 480, 80, "#FFFFFF", rx=14, sw=3), ay_s(625, 915, 28), yazi(680, 932, "= 1 saat uyku", 44, anchor="start", kalin=True))
    kaydet(s, "P03")

def P04():
    """Resimli grafik: bugün kaç bardak su içtik; panoda öğretmenin notu."""
    s = Sahne(1600, 1000)
    cerceveli(s, "BUGÜN KAÇ BARDAK SU İÇTİK?", "#1F6E9C", zemin="#F2FAFD")
    veri = [("Ece", "ece", 6), ("Kerem", "kerem", 2), ("Ayşe", "ayse", 5)]
    for i, (t, k, n) in enumerate(veri):
        y = 240 + i * 175
        s.ekle(rect(60, y - 78, 1480, 156, "#FFFFFF" if i % 2 else "#E3F3FA", rx=12, sw=2))
        s.ekle(yazi(110, y + 16, t, 50, anchor="start", kalin=True, renk=RENK[k]))
        s.ekle(line(330, y - 70, 330, y + 70, sw=3, color=P["gri"]))
        for j in range(n): s.ekle(bardak(420 + j * 130, y + 55, 110))
    s.ekle(rect(60, 760, 1480, 170, "#FFF4C2", rx=16, sw=3))
    s.ekle(kisi("ogrt_k_on_duz", 170, 940, boy=200) if False else "")
    s.ekle(yazi(640, 830, "Öğretmenin notu: Günde en az", 48, kalin=True), yazi(640, 900, "5 bardak su için!", 48, kalin=True, renk="#1F6E9C"))
    s.ekle(bardak(1130, 900, 90), yazi(1180, 880, "= 1 bardak", 46, anchor="start", kalin=True))
    kaydet(s, "P04")

def P05():
    """Yusuf'un diş fırçalama çizelgesi (sabah/akşam × 5 gün)."""
    s = Sahne(1600, 1000)
    cerceveli(s, "YUSUF'UN DİŞ FIRÇALAMA ÇİZELGESİ", "#15936b", zemin="#F3FBF7")
    gun = ["Pzt", "Salı", "Çrş", "Prş", "Cuma"]
    x0, y0, ilk, cw, rh = 70, 170, 330, 230, 150
    s.ekle(rect(x0, y0, ilk, rh, "#CFEBDD", sw=3))
    for j, g in enumerate(gun):
        s.ekle(rect(x0 + ilk + j * cw, y0, cw, rh, "#CFEBDD", sw=3), yazi(x0 + ilk + j * cw + cw / 2, y0 + 92, g, 48, kalin=True))
    sat = [("Sabah", gunes_s, "vvvvv"), ("Akşam", ay_s, "vxvxv")]
    for i, (t, ik, d) in enumerate(sat):
        yy = y0 + rh * (i + 1)
        s.ekle(rect(x0, yy, ilk, rh, "#F4F6F8", sw=3), ik(x0 + 70, yy + rh / 2, 34), yazi(x0 + 130, yy + 92, t, 48, anchor="start", kalin=True))
        for j, v in enumerate(d):
            xx = x0 + ilk + j * cw
            s.ekle(rect(xx, yy, cw, rh, "#FFFFFF", sw=3))
            s.ekle(tik(xx + cw / 2, yy + rh / 2 + 4, 1.3) if v == "v" else carpi(xx + cw / 2, yy + rh / 2, 1.2))
    s.ekle(rect(70, 700, 820, 110, "#FFFFFF", rx=14, sw=3), tik(130, 750, 0.8), yazi(170, 770, "fırçaladı", 46, anchor="start"), carpi(470, 745, 0.8), yazi(510, 770, "fırçalamadı", 46, anchor="start"))
    s.ekle(parca("dis_fircasi", 1150, 960, yukseklik=200), kisi("yusuf_on_dis_fircalayan", 1400, 975, boy=330))
    kaydet(s, "P05")

def P06():
    """Kapı kasasında Kerem'in boy işaretleri: Eylül, Ocak, Haziran."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_salon"))
    s.ekle(rect(560, 40, 380, 860, "#C99B6A", sw=3), rect(590, 70, 320, 830, "#F5E9D3", sw=3))
    for y, t in [(470, "Eylül"), (410, "Ocak"), (350, "Haziran")]:
        s.ekle(line(590, y, 700, y, sw=7, color=P["kirmizi"]), yazi(712, y + 16, t, 46, anchor="start", kalin=True, renk="#8A2A22"))
    s.ekle(kisi("kerem_on_duz", 480, 880, boy=540))
    s.ekle(kisi("anne_yan_gosteren", 1180, 880, ayna=True))
    s.ekle(balon(1250, 130, "Kerem, bak\nbakalım ne oldu?", 1150, 300, fs=46))
    kaydet(s, "P06")

def P07():
    """El yıkama kartları, karışık numaralı."""
    s = Sahne(1600, 760)
    s.ekle(rect(0, 0, 1600, 760, "#E3F1F7", sw=0))
    kartlar = [("Sabunla köpürt", "sabun"), ("Havluyla kurula", "havlu"), ("Suyla ıslat", "musluk_lavabo_kapali"), ("Suyla durula", "musluk_lavabo_acik")]
    for i, (t, ik) in enumerate(kartlar):
        x = 30 + i * 390
        s.ekle(kagit(x, 40, 360, 620))
        s.ekle(ikon(ik, x + 180, 300, 250))
        s.ekle(rect(x + 10, 520, 340, 120, "#FFF3C4", rx=10, sw=0))
        sat = t.split(" ", 1)
        s.ekle(cok_satir(x + 180, 568, [sat[0], sat[1]], 44, kalin=True))
        s.ekle(no(x + 48, 90, i + 1, r=38))
    kaydet(s, "P07")

def P08():
    """Sağlık kontrolü: doktor, Ayşe ve anne; kontrol kartı."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_hastane"))
    k, hh = kart(470, 40, 700, "SAĞLIK KONTROL KARTI", [("Ad:", "Ayşe"), ("Boy:", "121 cm"), ("Kilo:", "23 kg"), ("Aşılar:", "tamam"), ("Sonraki kontrol:", "Haziran")], renk="#2E8B7A", fs=44, bfs=46)
    s.ekle(k)
    s.ekle(kisi("doktor_yan_gosteren", 250, 880))
    s.ekle(kisi("ayse_yan_duz", 1260, 880, ayna=True), kisi("anne_yan_duz", 1460, 880, ayna=True))
    kaydet(s, "P08")

def P09():
    """Gece salonda televizyon; duvar saati 11, annenin uyarısı."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_salon"))
    s.ekle(rect(0, 0, 1600, 900, "#1B2A4A", sw=0, extra='fill-opacity="0.28"'))
    s.ekle(parca("televizyon", 1250, 820, yukseklik=330))
    s.ekle(kisi("yusuf_yan_oturan", 760, 860, boy=430))
    s.ekle(parca("cips_paket", 900, 860, yukseklik=90))
    s.ekle(saat(1250, 170, 110, 11, 0))
    s.ekle(etiket(1250, 300, "Gece saat 11", 46))
    s.ekle(kisi("anne_yan_gosteren", 200, 880))
    s.ekle(balon(560, 170, "Yusuf, yarın\nokul var!", 270, 330, fs=48))
    kaydet(s, "P09")

def P10():
    """Okul yemekhanesi haftalık menü panosu."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(pano(60, 30, 1480, 940))
    s.ekle(kagit(110, 80, 1380, 840, "#FFFDF4"))
    s.ekle(yazi(800, 165, "OKULUMUZUN YEMEK MENÜSÜ", 54, kalin=True, renk="#B5452E"))
    gun = [("Pazartesi", [("corba_kase", "Çorba"), ("pirinc_kase", "Pilav"), ("sut_bardak", "Ayran")]),
           ("Salı", [("kuru_fasulye_kase", "Fasulye"), ("salata", "Salata"), ("elma", "Elma")]),
           ("Çarşamba", [("makarna_kase", "Makarna"), ("yogurt_kase", "Yoğurt"), ("portakal", "Portakal")])]
    for i, (g, ys) in enumerate(gun):
        y = 220 + i * 230
        s.ekle(rect(150, y, 1300, 210, "#FFFFFF" if i % 2 else "#FFF1E6", rx=14, sw=3))
        s.ekle(yazi(180, y + 122, g, 48, anchor="start", kalin=True, renk="#B5452E"))
        for j, (ik, t) in enumerate(ys):
            x = 640 + j * 300
            s.ekle(ikon(ik, x, y + 80, 120), yazi(x, y + 192, t, 44, kalin=True))
    kaydet(s, "P10")

def P11():
    """Parkta terleyen Kerem; bankta su matarası ve gazlı içecek; Kerem'in balonu soru işaretli."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_park"))
    s.ekle(gunes_s(1480, 110, 60))
    s.ekle(kisi("ece_on_gosteren", 330, 880, boy=440, ayna=True))
    s.ekle(kisi("kerem_on_duz", 760, 880, boy=440), ikon("futbol_topu", 900, 850, 70))
    for dx, dy in [(-95, -400), (90, -390), (-110, -330)]:
        s.ekle(path(f"M{760+dx},{880+dy} q-12,22 0,30 q12,-8 0,-30 z", "#7FC3EA", sw=2))
    s.ekle(rect(1050, 760, 420, 26, P["ahsap"], rx=6, sw=3), rect(1080, 786, 20, 100, P["kahve"], sw=2), rect(1420, 786, 20, 100, P["kahve"], sw=2))
    s.ekle(parca("su_matarasi", 1170, 760, yukseklik=150), parca("gazoz_kutu", 1350, 760, yukseklik=120))
    s.ekle(balon(300, 170, "Çok terledin\nKerem!", 330, 430, fs=48))
    s.ekle(soru_balonu(830, 230, 770, 420))
    kaydet(s, "P11")

def P12():
    """Akşam: üç çocuk ne yapıyor (saatli üç panel)."""
    s = Sahne(1600, 700)
    pw, ph = 500, 560
    for i in range(3):
        x = 25 + i * (pw + 25)
        if i == 0:
            ic = [rect(0, 0, pw, ph, "#1B2A4A", sw=0, extra='fill-opacity="0.25"'), kisi("ece_yan_uyuyan", 260, 540, boy=430), saat(130, 110, 70, 9), etiket(340, 80, "Saat 9", 46)]
            t = "Ece"
        elif i == 1:
            ic = [rect(0, 0, pw, ph, "#1B2A4A", sw=0, extra='fill-opacity="0.25"'), parca("yatak_yan", 250, 545, genislik=440), kisi("kerem_yan_oturan", 260, 470, boy=330),
                  ikon("akilli_telefon", 330, 310, 80), saat(130, 110, 70, 12), etiket(340, 80, "Saat 12", 46)]
            t = "Kerem"
        else:
            ic = [kisi("ayse_on_dis_fircalayan", 200, 545, boy=340), parca("lavabo_cocuk", 370, 545, yukseklik=330), saat(130, 110, 70, 8), etiket(340, 80, "Saat 8", 46)]
            t = "Ayşe"
        panel(s, x, 25, pw, ph, ic, ap="ap_yatak_oda", numara=i + 1, alt_yazi=t)
    kaydet(s, "P12")

def P13():
    """Tablo: Bu hafta hareket ettim mi?"""
    s = Sahne(1600, 1000)
    cerceveli(s, "BU HAFTA HAREKET ETTİK Mİ?", "#B5452E", zemin="#FFF8F2")
    gun = ["Pzt", "Salı", "Çrş", "Prş", "Cuma"]
    ikn = {"b": "bisiklet", "i": "ip_atlama", "t": "futbol_topu"}
    def hc(c):
        return (lambda x, y: carpi(x, y, 1.1)) if c == "x" else (lambda x, y, a=ikn[c]: ikon(a, x, y, 100))
    sat = [("Ece", "bxixt"), ("Kerem", "xxtxx"), ("Ayşe", "ibtib")]
    tablo(s, 60, 150, [""] + gun, [[a] + [hc(c) for c in d] for a, d in sat], 230, 160, ilk_w=330, bas_renk="#FAD9C8", fs=48)
    s.ekle(rect(60, 840, 1480, 110, "#FFFFFF", rx=14, sw=3), ikon("bisiklet", 150, 895, 70), ikon("ip_atlama", 250, 895, 70), ikon("futbol_topu", 340, 895, 60),
           yazi(400, 912, "= hareket etti", 46, anchor="start", kalin=True), carpi(1000, 895, 0.8), yazi(1050, 912, "= etmedi", 46, anchor="start", kalin=True))
    kaydet(s, "P13")

def P14():
    """Banyo rafı: numaralı eşyalar; Kerem'in elleri ıslak."""
    s = Sahne(1600, 900)
    s.ekle(banyo_duvar())
    s.ekle(rect(560, 330, 960, 30, "#FFFFFF", rx=6, sw=3))
    items = [("dis_fircasi", 160), ("sabun", 110), ("havlu", 140), ("sut_kutusu", 0)]
    xs = [680, 900, 1120, 1380]
    s.ekle(parca("dis_fircasi", xs[0], 330, yukseklik=170), parca("sabun", xs[1], 330, yukseklik=130), parca("havlu", xs[2], 330, yukseklik=140))
    # şampuan şişesi
    s.ekle(rect(xs[3] - 50, 170, 100, 160, "#B57EDC", rx=22, sw=3), rect(xs[3] - 18, 140, 36, 34, "#7B4FA3", rx=6, sw=3))
    for i, x in enumerate(xs):
        s.ekle(no(x, 410, i + 1, r=40))
    s.ekle(parca("lavabo_cocuk", 330, 830, yukseklik=520))
    s.ekle(kisi("kerem_on_duz", 760, 880, boy=440))
    for dx in (-150, 150):
        s.ekle(path(f"M{760+dx},{700} q-10,18 0,26 q10,-8 0,-26 z", "#7FC3EA", sw=2))
    s.ekle(balon(1150, 600, "Ellerim ıslak.\nNeyle kurulasam?", 860, 560, fs=46))
    kaydet(s, "P14")

def P15():
    """Sınıf kuralları panosu; teneffüs zamanı, Kerem sırada oturuyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    k, hh = kart(40, 40, 900, "SAĞLIKLI SINIF KURALLARI", ["1. Yemekten önce ellerini yıka.", "2. Teneffüste hareket et.", "3. Su şişeni yanında taşı."], renk="#4A90C8", fs=46, bfs=48)
    s.ekle(k)
    s.ekle(etiket(1270, 60, "TENEFFÜS ZAMANI", 50, dolgu="#F7C948"))
    s.ekle(saat(1270, 250, 90, 10, 30))
    s.ekle(kisi("kerem_yan_oturan", 560, 880, ayna=True), parca("su_matarasi", 380, 640, yukseklik=110))
    s.ekle(kisi("ece_yan_kosan", 1150, 880, boy=420), kisi("yusuf_yan_kosan", 1420, 880, boy=420))
    s.ekle(balon(820, 420, "Ben burada\noturacağım.", 600, 470, fs=46))
    kaydet(s, "P15")

def P16():
    """Tablo: dün gece uyku saati ve bugün derste nasıldık."""
    s = Sahne(1600, 1000)
    cerceveli(s, "UYKU VE DERS GÜNLÜĞÜMÜZ", "#34507A", zemin="#F4F7FD")
    sat = [("Ece", "10 saat", True), ("Kerem", "7 saat", False), ("Ayşe", "10 saat", True), ("Yusuf", "6 saat", False)]
    rows = [[a, u, (lambda x, y: yuz(x - 120, y, 48) ) if g else (lambda x, y: uzgun(x - 120, y, 48))] for a, u, g in sat]
    def ders(g):
        return lambda x, y: (yuz(x - 150, y, 46) + yazi(x - 80, y + 16, "dinç", 46, anchor="start", kalin=True, renk="#2E8B3E")) if g else (uzgun(x - 150, y, 46) + yazi(x - 80, y + 16, "uykulu", 46, anchor="start", kalin=True, renk="#B5452E"))
    rows = [[a, u, ders(g)] for a, u, g in sat]
    tablo(s, 120, 160, ["Ad", "Uyku süresi", "Derste nasıldı?"], rows, 480, 150, ilk_w=400, bas_renk="#D6E4F5", fs=48)
    kaydet(s, "P16")

def P17():
    """Diş sağlığı: üç çocuk ve sözleri."""
    s = Sahne(1600, 670)
    pw, ph = 500, 620
    for i in range(3):
        x = 25 + i * (pw + 25)
        if i == 0:
            ic = [kisi("kerem_on_mutlu", 250, 605, boy=380), ikon("bayram_sekeri", 420, 540, 110), balon(270, 135, "Şeker yedim,\nhemen yatarım.", 250, 220, fs=44, W=pw)]
        elif i == 1:
            ic = [kisi("ayse_on_dis_fircalayan", 250, 605, boy=380), balon(270, 135, "Yatmadan önce\nfırçalarım.", 250, 220, fs=44, W=pw)]
        else:
            ic = [kisi("yusuf_on_duz", 250, 605, boy=380), balon(270, 135, "Haftada bir\nfırçalarım.", 250, 220, fs=44, W=pw)]
        panel(s, x, 25, pw, ph, ic, ap="ap_yatak_oda", numara=i + 1)
    kaydet(s, "P17")

def P18():
    """Markette alışveriş sepeti."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_market"))
    s.ekle(kisi("anne_yan_duz", 200, 880), kisi("ece_yan_duz", 400, 880))
    bx, by, bw, bh = 620, 560, 820, 280
    items = [("elma", 110), ("muz", 100), ("cips_paket", 160), ("havuc", 150), ("gazoz_kutu", 140), ("ekmek", 120), ("cikolata_kare", 110)]
    for j, (a, h) in enumerate(items):
        s.ekle(parca(a, bx + 80 + j * 112, by + 40, yukseklik=h))
    s.ekle(sut_kutusu(bx + bw - 30, by + 40, 170))
    s.ekle(poly([(bx, by), (bx + bw, by), (bx + bw - 60, by + bh), (bx + 60, by + bh)], "#D9574F", sw=4))
    for i in range(1, 9):
        xx = bx + i * bw / 9
        s.ekle(line(xx, by + 30, xx - (xx - (bx + bw / 2)) * 0.1, by + bh - 30, sw=5, color="#A33A33"))
    s.ekle(balon(560, 140, "Sepete yalnız sağlıklı\nbesinler koyalım!", 420, 470, fs=46))
    kaydet(s, "P18")

def P19():
    """Yusuf'un günlük planı: saatli satırlar."""
    s = Sahne(1600, 1000)
    cerceveli(s, "YUSUF'UN GÜNLÜK PLANI", "#6A4FA3", zemin="#F8F5FD")
    plan = [(7, "Sabah", "Uyanırım."), (8, "Sabah", "Kahvaltı yaparım."), (9, "Sabah", "Okula giderim."), (5, "Akşamüstü", "Parkta oynarım."), (9, "Akşam", "Uyurum.")]
    for i, (h, z, t) in enumerate(plan):
        y = 160 + i * 160
        s.ekle(rect(60, y, 1180, 140, "#FFFFFF" if i % 2 else "#EEE8F8", rx=14, sw=3))
        s.ekle(saat(150, y + 70, 58, h), yazi(240, y + 86, f"{z} {h}", 46, anchor="start", kalin=True, renk="#6A4FA3"),
               yazi(660, y + 86, t, 48, anchor="start", kalin=True))
    s.ekle(kisi("yusuf_on_mutlu", 1410, 950, boy=520))
    kaydet(s, "P19")

def P20():
    """Parkta iki görüş: Kerem ve Ayşe."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_park"))
    s.ekle(kisi("kerem_yan_kosan", 430, 880, boy=440), ikon("futbol_topu", 590, 850, 70))
    s.ekle(kisi("ayse_yan_oturan", 1200, 880, boy=440, ayna=True), ikon("akilli_telefon", 1110, 640, 70))
    s.ekle(balon(400, 160, "Spor yaparsak\nkaslarımız güçlenir.", 430, 430, fs=46))
    s.ekle(balon(1180, 160, "Hiç hareket etmeden\nde güçlü oluruz.", 1180, 440, fs=46))
    kaydet(s, "P20")


def P21():
    """Ece'nin hafta sonu: televizyon ve parkta oyun saatleri (1 resim = 1 saat)."""
    s = Sahne(1600, 900)
    cerceveli(s, "ECE'NİN HAFTA SONU", "#B5452E", h=900, zemin="#FFF8F2")
    x0, y0, ilk, cw, rh = 60, 160, 340, 590, 200
    s.ekle(rect(x0, y0, ilk, 110, "#FAD9C8", sw=3))
    for j, (t, ik) in enumerate([("Televizyon", "televizyon"), ("Parkta oyun", "top_oyuncak")]):
        xx = x0 + ilk + j * cw
        s.ekle(rect(xx, y0, cw, 110, "#FAD9C8", sw=3), ikon(ik, xx + 80, y0 + 55, 80), yazi(xx + 140, y0 + 72, t, 48, anchor="start", kalin=True))
    veri = [("Cumartesi", 4, 0), ("Pazar", 1, 3)]
    for i, (g, tv, pk) in enumerate(veri):
        yy = y0 + 110 + i * rh
        s.ekle(rect(x0, yy, ilk, rh, "#F4F6F8", sw=3), yazi(x0 + ilk / 2, yy + rh / 2 + 17, g, 48, kalin=True))
        for j, (n, ik) in enumerate([(tv, "televizyon"), (pk, "top_oyuncak")]):
            xx = x0 + ilk + j * cw
            s.ekle(rect(xx, yy, cw, rh, "#FFFFFF", sw=3))
            if n == 0: s.ekle(carpi(xx + cw / 2, yy + rh / 2, 1.2))
            for k in range(n): s.ekle(ikon(ik, xx + 85 + k * 140, yy + rh / 2, 110))
    s.ekle(rect(400, 740, 800, 100, "#FFFFFF", rx=14, sw=3), ikon("televizyon", 470, 790, 60), ikon("top_oyuncak", 550, 790, 60),
           yazi(610, 806, "Her resim = 1 saat", 46, anchor="start", kalin=True))
    kaydet(s, "P21")

def P22():
    """Yusuf kahvaltı yapmadan çıkıyor; ikinci derste başı dönüyor."""
    s = Sahne(1600, 760)
    pw, ph = 760, 620
    k1 = [masa_on(40, 420, 420, bacak=200), parca("ekmek", 130, 420, yukseklik=80), tabak(260, 410, 70, 22), parca("yumurta", 260, 410, yukseklik=60),
          sut_kutusu(380, 420, 120), kisi("anne_yan_gosteren", 150, 610, boy=470), kisi("yusuf_yan_yuruyen", 600, 610, boy=400),
          ikon("okul_cantasi", 560, 300, 90), balon(520, 100, "Kahvaltı etmeyeceğim,\ngeç kaldım!", 600, 230, fs=44, W=pw)]
    k2 = [kisi("ogrt_k_yan_gosteren", 130, 610, boy=470), kisi("yusuf_on_uzgun", 470, 610, boy=400), saat(690, 90, 60, 10),
          balon(400, 110, "Başım dönüyor,\nkarnım aç.", 470, 225, fs=44, W=pw)]
    panel(s, 27, 20, pw, ph, k1, ap="ap_mutfak", numara=1, alt_yazi="Sabah evde")
    panel(s, 813, 20, pw, ph, k2, ap="ap_sinif", numara=2, alt_yazi="İkinci derste")
    kaydet(s, "P22")

def P23():
    """Sütun grafiği: en sevdiğimiz ara öğün."""
    s = Sahne(1600, 1000)
    cerceveli(s, "1-A SINIFI: EN SEVDİĞİMİZ ARA ÖĞÜN", "#8A6100")
    x0, y0, gh = 220, 830, 600
    birim = gh / 9
    for v in range(0, 10):
        y = y0 - v * birim
        s.ekle(line(x0, y, 1500, y, sw=2, color="#D8D8D8"), yazi(x0 - 24, y + 15, str(v), 44, anchor="end", kalin=True))
    s.ekle(line(x0, y0, x0, y0 - gh - 20, sw=4), line(x0, y0, 1510, y0, sw=4))
    veri = [("Meyve", "meyve_sepeti", 8, "#E07A3F"), ("Yoğurt", "yogurt_kase", 5, "#4A90C8"), ("Cips", "cips_paket", 4, "#D9574F"), ("Çikolata", "cikolata_kare", 3, "#8A5A35")]
    for i, (t, ik, n, r) in enumerate(veri):
        cx = 390 + i * 310
        s.ekle(rect(cx - 80, y0 - n * birim, 160, n * birim, r, rx=6, sw=3))
        s.ekle(ikon(ik, cx, y0 + 60, 80), yazi(cx, y0 + 140, t, 46, kalin=True))
    s.ekle(f'<text x="80" y="{y0-gh/2}" font-family="{FONT}" font-size="44" font-weight="bold" fill="{KOYU}" text-anchor="middle" transform="rotate(-90 80 {y0-gh/2})">Öğrenci sayısı</text>')
    kaydet(s, "P23")

def P24():
    """Aşı günü: doktor ve Ece; balonlarda sözler."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_hastane"))
    s.ekle(kisi("doktor_yan_gosteren", 420, 880))
    s.ekle(kisi("ece_yan_duz", 950, 880, ayna=True), kisi("baba_yan_duz", 1250, 880, ayna=True))
    s.ekle(balon(500, 120, "Aşı, bizi\nhastalıklardan korur.", 430, 300, fs=46))
    s.ekle(balon(1150, 260, "Biraz\nkorkuyorum.", 960, 470, fs=46))
    kaydet(s, "P24")

def P25():
    """Sıcak bir gün; kapı önünde üç numaralı sepet."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_salon"))
    s.ekle(etiket(400, 40, "BUGÜN HAVA ÇOK SICAK", 52, dolgu="#F29E4C", renk="#FFFFFF"), gunes_s(900, 85, 45))
    gr = [[("gunes_sapkasi", 120), ("su_matarasi", 140)], [("atki", 130), ("bere", 110)], [("mont", 150), ("eldiven_kis", 100)]]
    for i, g in enumerate(gr):
        x = 180 + i * 400
        s.ekle(rect(x, 600, 340, 220, "#E3C79B", rx=18, sw=3), rect(x, 600, 340, 30, "#C99B6A", rx=10, sw=3))
        for j, (a, h) in enumerate(g):
            s.ekle(parca(a, x + 95 + j * 150, 640, yukseklik=h * 1.2))
        s.ekle(no(x + 170, 740, i + 1, r=44))
    s.ekle(kisi("kerem_on_gosteren", 1420, 880, boy=470, ayna=True))
    s.ekle(balon(1280, 190, "Parka çıkıyorum!", 1400, 390, fs=46))
    kaydet(s, "P25")

def P26():
    """Ece'nin besin rafı: HER GÜN / ÇOK AZ; bir besin yanlış rafta."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_mutfak"))
    s.ekle(rect(150, 60, 1300, 800, "#FFFFFF", rx=18, sw=4, extra='fill-opacity="0.92"'))
    s.ekle(yazi(800, 140, "ECE'NİN BESİN RAFI", 54, kalin=True, renk="#15936b"))
    for i, (t, r, items) in enumerate([("HER GÜN", "#5E9E52", [("elma", 120), ("sut_bardak", 130), ("havuc", 140), ("cikolata_kare", 100), ("ekmek", 100)]),
                                       ("ÇOK AZ", "#D9574F", [("cips_paket", 140), ("gazoz_kutu", 130), ("kek", 120)])]):
        y = 420 + i * 330
        s.ekle(etiket(330, y - 210, t, 48, dolgu=r, renk="#FFFFFF"))
        s.ekle(rect(200, y, 1200, 30, P["ahsap"], rx=6, sw=3))
        for j, (a, h) in enumerate(items):
            s.ekle(parca(a, 560 + j * 200, y, yukseklik=h))
    kaydet(s, "P26")

def P27():
    """Tahtada sağlıklı büyüme listesi; üçüncü satır soru işaretli."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    tx, ty, tw, th = 230, 40, 940, 400
    s.ekle(rect(tx - 12, ty - 12, tw + 24, th + 24, P["kahve"], rx=8) + rect(tx, ty, tw, th, "#2F5D46", rx=4))
    s.ekle(yazi(tx + tw / 2, ty + 75, "SAĞLIKLI BÜYÜMEK İÇİN", 52, kalin=True, renk="#FFFFFF"))
    for i, t in enumerate(["1. Dengeli beslen.", "2. Yeterince uyu.", "3. Her gün"]):
        s.ekle(yazi(tx + 70, ty + 165 + i * 85, t, 50, anchor="start", kalin=True, renk="#FFFFFF"))
    s.ekle(rect(tx + 420, ty + 300, 260, 76, "#FFF4C2", rx=10, sw=3), yazi(tx + 550, ty + 357, "?", 60, kalin=True))
    s.ekle(kisi("ogrt_e_yan_gosteren", 1330, 880, ayna=True))
    for k, x in [("ece", 300), ("kerem", 560), ("ayse", 820)]:
        s.ekle(kisi(f"{k}_yan_oturan", x, 880, boy=380))
    kaydet(s, "P27")

def P28():
    """Meyve tabağı: çeşit sayma."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_mutfak"))
    s.ekle(masa_on(380, 640, 900, bacak=260))
    s.ekle(ellipse(830, 620, 400, 80, "#DADDE2", sw=3), ellipse(830, 610, 400, 80, "#FFFFFF", sw=3))
    for a, x, y, h in [("elma", 560, 630, 110), ("elma", 660, 640, 110), ("muz", 780, 610, 90), ("muz", 830, 650, 90), ("muz", 880, 615, 90),
                       ("armut", 990, 640, 130), ("portakal", 1100, 630, 100), ("portakal", 1170, 655, 90)]:
        s.ekle(parca(a, x, y, yukseklik=h))
    s.ekle(kisi("anne_yan_gosteren", 200, 880), kisi("kerem_yan_oturan", 1420, 880, ayna=True))
    s.ekle(balon(560, 170, "Meyve tabağın\nhazır Kerem!", 175, 330, fs=48))
    kaydet(s, "P28")

def P29():
    """Ece'nin öğle saati: lavabo, yemek, bahçe (üç panel)."""
    s = Sahne(1600, 640)
    pw, ph = 500, 590
    for i in range(3):
        x = 25 + i * (pw + 25)
        if i == 0:
            ic = [parca("lavabo_cocuk", 330, 575, yukseklik=420), kisi("ece_yan_duz", 140, 575, boy=400), ikon("sabun", 400, 395, 50)]; ap = None
            ic = [banyo_duvar(pw, ph)] + ic
        elif i == 1:
            ic = [kisi("ece_yan_yemek_yiyen", 200, 575, boy=400), masa_on(290, 400, 200, bacak=180), tabak(390, 392, 70, 20)]; ap = "ap_sinif"
        else:
            ic = [kisi("ece_yan_kosan", 200, 575, boy=380), ikon("top_oyuncak", 380, 540, 70)]; ap = "ap_okul_bahce"
        panel(s, x, 25, pw, ph, ic, ap=ap, numara=i + 1)
    kaydet(s, "P29")

def P30():
    """Tablo: Bu hafta meyve yedim mi?"""
    s = Sahne(1600, 900)
    cerceveli(s, "BU HAFTA MEYVE YEDİK Mİ?", "#2E6B2A", h=900, zemin="#F5FBF2")
    gun = ["Pzt", "Salı", "Çrş", "Prş", "Cuma"]
    def hc(c):
        return (lambda x, y: carpi(x, y, 1.1)) if c == "x" else (lambda x, y: ikon("elma", x, y, 90))
    sat = [("Ece", "vvvvv"), ("Kerem", "vxvxv"), ("Yusuf", "xxvxx")]
    tablo(s, 60, 150, [""] + gun, [[a] + [hc(c) for c in d] for a, d in sat], 230, 140, ilk_w=330, bas_renk="#D3EBC8", fs=48)
    s.ekle(rect(300, 740, 1000, 100, "#FFFFFF", rx=14, sw=3), ikon("elma", 380, 790, 60), yazi(430, 806, "= meyve yedi", 46, anchor="start", kalin=True),
           carpi(880, 790, 0.8), yazi(930, 806, "= yemedi", 46, anchor="start", kalin=True))
    kaydet(s, "P30")

def P31():
    """Bitki gözlemi: bakılan ve bakılmayan iki saksı, bir hafta sonra."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(masa_on(200, 600, 1200, bacak=280))
    s.ekle(parca("saksi_bitki", 520, 600, yukseklik=330), solgun_bitki(1080, 600, 330))
    s.ekle(etiket(520, 140, "1. saksı", 48, dolgu="#5E9E52", renk="#FFFFFF"), etiket(1080, 140, "2. saksı", 48, dolgu="#B5452E", renk="#FFFFFF"))
    k1, _ = kart(240, 650, 550, "BİR HAFTA BOYUNCA", ["Her gün sulandı.", "Güneş aldı."], renk="#5E9E52", fs=44, bfs=44, sol=False)
    k2, _ = kart(810, 650, 550, "BİR HAFTA BOYUNCA", ["Hiç sulanmadı.", "Dolapta kaldı."], renk="#B5452E", fs=44, bfs=44, sol=False)
    s.ekle(k1, k2)
    kaydet(s, "P31")

def P32():
    """Buzdolabındaki ekran kuralı ve Yusuf'un ekran süresi çizelgesi."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_mutfak"))
    s.ekle(rect(60, 60, 620, 820, "#DDEBF5", rx=26, sw=4), line(60, 360, 680, 360, sw=4), rect(600, 140, 26, 160, "#A7AFB8", rx=8, sw=2), rect(600, 420, 26, 200, "#A7AFB8", rx=8, sw=2))
    s.ekle(kagit(110, 120, 460, 210, "#FFF4C2"), yazi(340, 190, "EKRAN KURALI", 46, kalin=True, renk="#B5452E"), yazi(340, 250, "Günde en çok", 44), yazi(340, 305, "1 saat", 50, kalin=True))
    s.ekle(kagit(760, 90, 780, 560))
    s.ekle(yazi(1150, 165, "YUSUF'UN EKRAN SÜRESİ", 46, kalin=True, renk="#34507A"))
    for i, (g, n) in enumerate([("Pazartesi", 1), ("Salı", 3), ("Çarşamba", 1)]):
        y = 220 + i * 140
        s.ekle(rect(790, y, 720, 120, "#F4F7FD" if i % 2 == 0 else "#FFFFFF", rx=10, sw=2), yazi(820, y + 76, g, 46, anchor="start", kalin=True))
        for k in range(n): s.ekle(ikon("televizyon", 1140 + k * 76, y + 60, 58))
        s.ekle(yazi(1490, y + 76, f"{n} saat", 44, anchor="end", kalin=True, renk="#34507A"))
    s.ekle(kisi("yusuf_on_duz", 370, 890, boy=440))
    kaydet(s, "P32")


# ================================================================ OYSS GÖRSELLERİ
def P33():
    """Ece'nin haftalık beslenme listesi (panoda)."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(pano(60, 30, 1480, 940)); s.ekle(kagit(110, 80, 1380, 840, "#FFFDF4"))
    s.ekle(yazi(800, 160, "ECE'NİN BESLENME LİSTESİ", 54, kalin=True, renk="#B5452E"))
    gun = [("Pazartesi", [("sandvic", "Sandviç"), ("elma", "Elma")]), ("Salı", [("yogurt_kase", "Yoğurt"), ("muz", "Muz")]),
           ("Çarşamba", [("peynir_dilim", "Peynir"), ("havuc", "Havuç")]), ("Perşembe", [("cips_paket", "Cips"), ("gazoz_kutu", "Gazoz")])]
    for i, (g, ys) in enumerate(gun):
        y = 210 + i * 175
        s.ekle(rect(150, y, 1300, 160, "#FFFFFF" if i % 2 else "#FFF1E6", rx=14, sw=3))
        s.ekle(yazi(190, y + 96, g, 48, anchor="start", kalin=True, renk="#B5452E"))
        for j, (ik, t) in enumerate(ys):
            x = 700 + j * 420
            s.ekle(ikon(ik, x, y + 80, 110), yazi(x + 90, y + 96, t, 46, anchor="start", kalin=True))
    kaydet(s, "P33")

def P34():
    """Markette alışveriş listesi; Kerem cips ve gazoz istiyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_market"))
    s.ekle(kagit(60, 50, 520, 520, "#FFFFFF"), yazi(320, 125, "ALIŞVERİŞ LİSTESİ", 44, kalin=True, renk="#1F4E8C"))
    for i, t in enumerate(["Süt", "Elma", "Havuç", "Yumurta", "Ekmek"]):
        s.ekle(yazi(120, 205 + i * 75, f"{i+1}. {t}", 46, anchor="start", kalin=True))
    s.ekle(kisi("baba_yan_duz", 760, 880, ayna=False), parca("alisveris_sepeti", 900, 700, yukseklik=170))
    s.ekle(kisi("kerem_on_gosteren", 1250, 880, boy=440, ayna=True), parca("cips_paket", 1420, 600, yukseklik=140), parca("gazoz_kutu", 1500, 600, yukseklik=110))
    s.ekle(balon(1200, 150, "Bunları da\nalalım mı baba?", 1240, 420, fs=46))
    kaydet(s, "P34")

def P35():
    """Ayşe dişlerini fırçalıyor; kum saati 2 dakika."""
    s = Sahne(1600, 900)
    s.ekle(banyo_duvar())
    s.ekle(parca("lavabo_cocuk", 330, 840, yukseklik=560))
    s.ekle(kisi("ayse_on_dis_fircalayan", 720, 880, boy=470))
    s.ekle(rect(950, 560, 300, 24, "#FFFFFF", rx=6, sw=3), parca("kum_saati", 1100, 560, yukseklik=210), etiket(1100, 600, "2 dakika", 48, dolgu="#FFF4C2"))
    k, _ = kart(880, 30, 690, "DİŞ SAĞLIĞI", ["Sabah kahvaltıdan sonra", "Gece yatmadan önce"], renk="#15936b", fs=44, bfs=46, sol=False)
    s.ekle(k)
    s.ekle(balon(560, 150, "Kum saati bitene\nkadar fırçalarım.", 700, 400, fs=46))
    kaydet(s, "P35")

def P36():
    """Tablo: yattığı saat ve kalktığı saat (saatli)."""
    s = Sahne(1600, 900)
    cerceveli(s, "DÜN GECE NE ZAMAN YATTIK?", "#34507A", h=900, zemin="#F4F7FD")
    def sh(h, z):
        return lambda x, y: saat(x - 150, y, 62, h) + yazi(x - 60, y + 17, f"{z} {h}", 46, anchor="start", kalin=True)
    rows = [["Ece", sh(9, "Akşam"), sh(7, "Sabah")], ["Kerem", sh(12, "Gece"), sh(7, "Sabah")]]
    tablo(s, 80, 170, ["Ad", "Yattığı saat", "Kalktığı saat"], rows, 560, 190, ilk_w=320, bas_renk="#D6E4F5", fs=48)
    s.ekle(kisi("ece_on_mutlu", 230, 880, boy=0.01) if False else "")
    s.ekle(rect(80, 760, 1440, 100, "#FFF4C2", rx=14, sw=3), yazi(800, 826, "İkisi de sabah aynı saatte kalktı.", 46, kalin=True))
    kaydet(s, "P36")

def P37():
    """Teneffüs bahçesi: hareket eden ve oturan çocuklar, ad etiketli."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("ece_on_ziplayan", 230, 880, boy=420), ikon("ip_atlama", 390, 830, 100))
    s.ekle(kisi("yusuf_yan_bisiklette", 620, 880, boy=420))
    s.ekle(kisi("ayse_yan_kosan", 1000, 880, boy=420), ikon("top_oyuncak", 1130, 850, 60))
    s.ekle(kisi("kerem_yan_oturan", 1400, 880, boy=420, ayna=True), ikon("akilli_telefon", 1320, 640, 70))
    for x, k in [(230, "ece"), (620, "yusuf"), (1000, "ayse"), (1400, "kerem")]:
        s.ekle(ad(x, 330, AD[k], RENK[k], fs=44))
    s.ekle(etiket(800, 40, "TENEFFÜS", 54, dolgu="#F7C948"))
    kaydet(s, "P37")

def P38():
    """Kerem'in sebze yıldızı çizelgesi."""
    s = Sahne(1600, 800)
    cerceveli(s, "KEREM'İN SEBZE YILDIZLARI", "#2E6B2A", h=800, zemin="#F5FBF2")
    gun = ["Pzt", "Salı", "Çrş", "Prş", "Cuma"]
    d = "vxvxv"
    x0, y0, cw = 120, 170, 272
    for j, g in enumerate(gun):
        x = x0 + j * cw
        s.ekle(rect(x, y0, cw, 110, "#D3EBC8", sw=3), yazi(x + cw / 2, y0 + 72, g, 48, kalin=True))
        s.ekle(rect(x, y0 + 110, cw, 220, "#FFFFFF", sw=3))
        s.ekle(yildiz_s(x + cw / 2, y0 + 220, 80) if d[j] == "v" else carpi(x + cw / 2, y0 + 220, 1.3))
    s.ekle(rect(200, 560, 1200, 110, "#FFFFFF", rx=14, sw=3), yildiz_s(290, 615, 38), yazi(350, 632, "= sebze yedi", 46, anchor="start", kalin=True),
           carpi(870, 615, 0.8), yazi(920, 632, "= yemedi", 46, anchor="start", kalin=True))
    s.ekle(ikon("sebze_tabak", 1450, 700, 120))
    kaydet(s, "P38")

def P39():
    """Doktor kontrolünde boy ölçümü; geçen yıl / bu yıl kartı."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_hastane"))
    s.ekle(rect(560, 180, 70, 700, "#FFF3C4", sw=3))
    for i in range(0, 14):
        y = 880 - i * 50
        s.ekle(line(560, y, 590 if i % 2 else 610, y, sw=3))
    s.ekle(kisi("ayse_on_duz", 700, 880, boy=500))
    s.ekle(kisi("doktor_yan_gosteren", 300, 880))
    k, _ = kart(950, 60, 600, "AYŞE'NİN BOYU", [("Geçen yıl:", "115 cm"), ("Bu yıl:", "121 cm")], renk="#2E8B7A", fs=48, bfs=48)
    s.ekle(k)
    s.ekle(balon(300, 110, "Çok güzel\nbüyüyorsun Ayşe!", 330, 340, fs=46))
    kaydet(s, "P39")

def P40():
    """Ece bahçede toprakla oynadı; elleri kirli; beslenme masası ve lavabo."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(ellipse(430, 855, 150, 35, "#8A5A35", sw=3), parca("saksi_bos", 490, 865, yukseklik=80))
    s.ekle(kisi("ece_on_duz", 700, 880, boy=440))
    for x, y in [(610, 640), (790, 640)]:
        s.ekle(mikrop(x, y - 20, 22), ellipse(x, y + 15, 26, 16, "#8A5A35", sw=2))
    s.ekle(masa_on(950, 640, 560, bacak=240), parca("beslenme_cantasi", 1120, 640, yukseklik=130), parca("elma", 1300, 640, yukseklik=90), parca("su_matarasi", 1420, 640, yukseklik=130))
    s.ekle(parca("lavabo_cocuk", 130, 880, yukseklik=480))
    s.ekle(etiket(1230, 410, "BESLENME", 46, dolgu="#F7C948"), etiket(420, 740, "Toprak", 44))
    s.ekle(balon(800, 150, "Karnım çok acıktı!", 720, 430, fs=48))
    kaydet(s, "P40")

def P41():
    """Resimli grafik: hafta sonu en çok ne yaptık (1 yüz = 1 öğrenci)."""
    s = Sahne(1600, 900)
    cerceveli(s, "HAFTA SONU EN ÇOK NE YAPTIK?", "#8A6100", h=900)
    veri = [("Parkta oyun", "top_oyuncak", 5), ("Televizyon", "televizyon", 7), ("Bisiklet", "bisiklet", 3)]
    for i, (t, ik, n) in enumerate(veri):
        y = 230 + i * 170
        s.ekle(rect(60, y - 75, 1480, 150, "#FFFFFF" if i % 2 else "#FFF3D1", rx=12, sw=2))
        s.ekle(ikon(ik, 125, y, 60 if ik == "bisiklet" else 100), yazi(200, y + 16, t, 46, anchor="start", kalin=True))
        s.ekle(line(520, y - 68, 520, y + 68, sw=3, color=P["gri"]))
        for j in range(n): s.ekle(yuz(600 + j * 130, y, 52))
    s.ekle(rect(560, 760, 480, 80, "#FFFFFF", rx=14, sw=3), yuz(620, 800, 30), yazi(670, 816, "= 1 öğrenci", 44, anchor="start", kalin=True))
    kaydet(s, "P41")

def P42():
    """İki akşam yemeği tepsisi: Kerem ve Yusuf."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_mutfak"))
    s.ekle(masa_on(40, 560, 1520, bacak=320))
    for i, (k, items) in enumerate([("kerem", [("kizartma", 0), ("gazoz_kutu", 120), ("cikolata_kare", 80)]),
                                    ("yusuf", [("corba_kase", 90), ("pirinc_kase", 90), ("salata", 90), ("yogurt_kase", 80)])]):
        x = 80 + i * 760
        s.ekle(rect(x, 400, 680, 160, "#E9D3B0", rx=20, sw=4))
        n = len(items)
        for j, (a, h) in enumerate(items):
            cx = x + 680 * (j + 0.5) / n
            s.ekle(kizartma(cx, 540, 130) if a == "kizartma" else parca(a, cx, 540, yukseklik=h))
        s.ekle(ad(x + 340, 300, ("Kerem'in" if k == "kerem" else "Yusuf'un") + " tepsisi", RENK[k], fs=46))
    s.ekle(etiket(800, 40, "AKŞAM YEMEĞİ", 54, dolgu="#2F5D46", renk="#FFFFFF"))
    kaydet(s, "P42")


if __name__ == "__main__":
    adlar = sys.argv[1:] or sorted(k for k in globals() if re.fullmatch(r"P\d\d", k))
    for a in adlar: globals()[a]()
