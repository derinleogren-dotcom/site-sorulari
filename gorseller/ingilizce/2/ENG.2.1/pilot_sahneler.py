"""ENG.2.1 · yeniden yazım (19.12.2026, BRIEF_V2): yazılı, zengin, tekrarsız görseller (karma yol: Gemini parçası + kod).
Her görsel sette yalnız bir soruda kullanılır. Etiket, balon yazısı, tablo başlığı görselin içine kodla yazılır (İngilizce).
Çıktı: ENG.2.1_Pxx.png (1600 px, 256 renk palet). Çalıştır: python3 -I pilot_sahneler.py [P01 P02 ...]"""
import sys, os, math, html
sys.path.insert(0, "/mnt/project-files/vektor_cizim")
from vektorkit import Sahne, P
from vektorkit.kutuphane import parca, dizin
from vektorkit.core import rect, circle, ellipse, path, poly, line, f
from vektorkit.parcalar import kirp, cerceve
from vektorkit.nesne import mantar_pano, raptiye
from PIL import ImageFont

OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
KOD = "ENG.2.1"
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


# ================================================================ ENG.2.1 ek araçlar
def kaydet(s, kod):
    yol = os.path.join(OUT, f"{KOD}_{kod}")
    os.environ["VK_SVG"] = "0"
    s.kaydet(yol, png_genislik=1600)   # PDF boyutu için 1600 px, 256 renk palet (vektorkit varsayılanı)
    print("ok", kod)

def bayrak(x, y, w):
    """Türk bayrağı (sol üst x,y; en w)."""
    h = w * 2 / 3
    cx = x + h / 2 + w * 0.03; r1 = h / 4; cx2 = cx + h / 16; r2 = h / 5
    o = rect(x, y, w, h, "#E30A17", sw=2.5)
    o += circle(cx, y + h / 2, r1, "#FFFFFF", sw=0) + circle(cx2, y + h / 2, r2, "#E30A17", sw=0)
    sx, sy, R = cx2 + r2 + h / 8 * 0.6, y + h / 2, h / 8
    pts = []
    for i in range(10):
        rr = R if i % 2 == 0 else R * 0.4
        a = math.radians(180 + i * 36)
        pts.append((sx + rr * math.cos(a), sy + rr * math.sin(a)))
    o += poly(pts, "#FFFFFF", sw=0)
    return o

def direkli_bayrak(x, zemin, boy, w):
    return rect(x - 6, zemin - boy, 12, boy, "#9AA3AB", sw=2) + bayrak(x + 6, zemin - boy + 6, w)

def el_bayragi(x, y, w=90):
    """Elde tutulan küçük bayrak: çubuk + bayrak; (x,y) çubuğun alt ucu."""
    return rect(x - 3, y - w * 1.4, 6, w * 1.4, "#8A5A35", sw=1.5) + bayrak(x + 3, y - w * 1.4, w)

def dijital_saat(cx, cy, t, fs=64, zemin="#22313F", renk="#7CFC9A"):
    w = olc(t, fs, True) + 60; h = fs * 1.45
    return (rect(cx - w / 2 - 8, cy - h / 2 - 8, w + 16, h + 16, "#9AA3AB", rx=18, sw=3)
            + rect(cx - w / 2, cy - h / 2, w, h, zemin, rx=12, sw=2)
            + yazi(cx, cy + fs * 0.36, t, fs, kalin=True, renk=renk))

def pencere(x, y, w, h, gece=False):
    """Pencere: gündüz mavi gök + güneş, gece lacivert gök + hilal + yıldız."""
    gok = "#1E2A55" if gece else "#BFE3F7"
    o = rect(x - 14, y - 14, w + 28, h + 28, "#F3EDE2", rx=6, sw=3) + rect(x, y, w, h, gok, sw=3)
    if gece:
        mx, my, r = x + w * 0.68, y + h * 0.35, h * 0.17
        o += circle(mx, my, r, "#FFE58A", sw=0) + circle(mx + r * 0.45, my - r * 0.2, r * 0.9, gok, sw=0)
        for (a, b) in [(0.2, 0.25), (0.35, 0.6), (0.15, 0.75), (0.85, 0.75), (0.5, 0.2)]:
            o += circle(x + w * a, y + h * b, 5, "#FFFFFF", sw=0)
    else:
        o += parca("gunes_disk", x + w * 0.7, y + h * 0.45, yukseklik=h * 0.45, capa="merkez")
    o += line(x + w / 2, y, x + w / 2, y + h, sw=8, color="#F3EDE2") + line(x, y + h / 2, x + w, y + h / 2, sw=8, color="#F3EDE2")
    return o

def levha(x, y, w, h, t, fs=48, dolgu="#1F4E8C", renk="#FFFFFF", kalin=True):
    sat = t.split("\n")
    o = rect(x, y, w, h, dolgu, rx=12, sw=3)
    top = y + h / 2 - (len(sat) - 1) * fs * 0.6 + fs * 0.36
    for i, s_ in enumerate(sat):
        o += yazi(x + w / 2, top + i * fs * 1.2, s_, fs, kalin=kalin, renk=renk)
    return o

def ok_tabela(x, y, w, h, t, yon="sag", dolgu="#2E7D4F", fs=46):
    """Yön tabelası: yon = sag / sol / yukari (düz)."""
    u = h * 0.55
    if yon == "sag":
        pts = [(x, y), (x + w - u, y), (x + w, y + h / 2), (x + w - u, y + h), (x, y + h)]; tx = x + (w - u) / 2 + 6
    elif yon == "sol":
        pts = [(x + u, y), (x + w, y), (x + w, y + h), (x + u, y + h), (x, y + h / 2)]; tx = x + u + (w - u) / 2 - 6
    else:
        pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]; tx = x + w / 2 - 30
    o = poly(pts, dolgu, sw=3) + yazi(tx, y + h / 2 + fs * 0.36, t, fs, kalin=True, renk="#FFFFFF")
    if yon == "yukari":
        ax = x + w - 50; o += ok(ax, y + h - 14, ax, y + 12, renk="#FFFFFF", k=10, uc=30)
    return o

def tablo(x0, y0, kol_w, satir_h, basliklar, satirlar, bas_renk="#4A90C8", fs=44, bfs=44, zebra=("#FFFFFF", "#EEF5FB")):
    """Basit tablo. satirlar: hücre listeleri; hücre str ya da callable(cx, cy) -> svg."""
    o = ""
    xx = x0
    for j, b in enumerate(basliklar):
        o += rect(xx, y0, kol_w[j], satir_h, bas_renk, sw=3) + yazi(xx + kol_w[j] / 2, y0 + satir_h / 2 + bfs * 0.36, b, bfs, kalin=True, renk="#FFFFFF")
        xx += kol_w[j]
    for i, sat in enumerate(satirlar):
        yy = y0 + satir_h * (i + 1); xx = x0
        for j, c in enumerate(sat):
            o += rect(xx, yy, kol_w[j], satir_h, zebra[i % 2], sw=3)
            if callable(c): o += c(xx + kol_w[j] / 2, yy + satir_h / 2)
            elif c: o += yazi(xx + kol_w[j] / 2, yy + satir_h / 2 + fs * 0.36, c, fs, kalin=(j == 0))
            xx += kol_w[j]
    return o

def yildiz_s(cx, cy, R, renk="#F7C948"):
    pts = []
    for i in range(10):
        rr = R if i % 2 == 0 else R * 0.45
        a = math.radians(-90 + i * 36)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts, renk, sw=3)

def tire(cx, cy, w=60):
    return line(cx - w / 2, cy, cx + w / 2, cy, sw=8, color="#9AA3AB")

def yapiskan_not(x, y, w, h, satirlar, renk="#FFF176", fs=44, aci=0):
    o = (f'<g transform="rotate({aci} {f(x + w / 2)} {f(y + h / 2)})">' + rect(x + 6, y + 8, w, h, "#000000", sw=0, extra='fill-opacity="0.15"')
         + rect(x, y, w, h, renk, sw=2.5) + cok_satir(x + w / 2, y + h / 2 - (len(satirlar) - 1) * fs * 0.61 + fs * 0.36, satirlar, fs, kalin=False) + "</g>")
    return o

def tablet_cerceve(x, y, w, h):
    return rect(x - 30, y - 30, w + 60, h + 60, "#2B2B2B", rx=40, sw=3) + circle(x + w + 15, y + h / 2, 8, "#555555", sw=0)

def matplotlib_bar(kod, baslik, etiketler, degerler, ylab, ymax, renk="#4A90C8", vurgu=None, ikonlar=None, xfs=34):
    """Veri grafiği (matplotlib), 1600 px genişlik, palet PNG."""
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(16, 9), dpi=100)
    cols = [renk] * len(degerler)
    ax.bar(range(len(degerler)), degerler, color=cols, edgecolor="#2B2B2B", linewidth=3, width=0.62, zorder=3)
    ax.set_xticks(range(len(degerler))); ax.set_xticklabels(etiketler, fontsize=xfs, fontweight="bold")
    ax.set_yticks(range(0, ymax + 1, 2 if ymax > 6 else 1)); ax.tick_params(axis="y", labelsize=32)
    ax.set_ylim(0, ymax); ax.grid(axis="y", color="#BBBBBB", linewidth=2, zorder=0)
    ax.set_ylabel(ylab, fontsize=32, fontweight="bold")
    ax.set_title(baslik, fontsize=40, fontweight="bold", color="#8A6100", pad=24)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"): ax.spines[sp].set_linewidth(3)
    fig.tight_layout()
    yol = os.path.join(OUT, f"{KOD}_{kod}.png")
    fig.savefig(yol, facecolor="white"); plt.close(fig)
    im = Image.open(yol).convert("RGB")
    im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(yol, optimize=True)
    print("ok", kod)

# ================================================================ TEST GÖRSELLERİ
def P01():
    """Sabah okul kapısı: saat 08:00, Ms. Ada selam veriyor, Ece'nin balonu soru işaretli."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(dijital_saat(1390, 120, "08:00"))
    s.ekle(parca("gunes_disk", 150, 140, yukseklik=170, capa="merkez"))
    s.ekle(kisi("kerem_yan_yuruyen", 1080, 700, boy=250), kisi("yusuf_yan_yuruyen", 1200, 700, boy=250))
    s.ekle(kisi("ogrt_k_yan_gosteren", 430, 890))
    s.ekle(ad(430, 830, "Ms. Ada", RENK["ogrt"], fs=44))
    s.ekle(kisi("ece_yan_duz", 900, 890, ayna=True), ad(900, 830, "Ece", RENK["ece"], fs=44))
    s.ekle(balon(520, 140, "Good morning,\nEce!", 470, 330, fs=50))
    s.ekle(soru_balonu(960, 330, 905, 470))
    kaydet(s, "P01")

def P02():
    """Bahçede yön tabelası: LIBRARY sağ, CANTEEN sol, ART ROOM düz."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    x = 640
    s.ekle(rect(x - 14, 160, 28, 730, "#8A5A35", sw=3))
    s.ekle(ok_tabela(x - 20, 150, 470, 110, "ART ROOM", yon="yukari", dolgu="#7A6FB0"))
    s.ekle(ok_tabela(x - 430, 300, 440, 110, "CANTEEN", yon="sol", dolgu="#D9574F"))
    s.ekle(ok_tabela(x + 10, 450, 440, 110, "LIBRARY", yon="sag", dolgu="#2E7D4F"))
    s.ekle(kisi("kerem_arka", 1180, 890, boy=440), ikon("kitap_acik", 1290, 650, 90))
    s.ekle(kisi("hizmetli_on_duz", 200, 890, boy=500))
    kaydet(s, "P02")

def P03():
    matplotlib_bar("P03", "Our favourite place at school", ["library", "canteen", "schoolyard", "art room"],
                   [4, 6, 9, 3], "students", 10, renk="#F2A541")

def P04():
    """Sınıf panosunda haftalık ders planı (Monday-Friday)."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(pano(40, 40, 1520, 620))
    s.ekle(rect(80, 70, 1440, 560, "#FFFFFF", rx=10, sw=3), yazi(800, 140, "OUR WEEK · 2-A", 56, kalin=True, renk="#8A6100"))
    gun = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    ders = [("Music", "piyano_dik"), ("Art", "boya_paleti"), ("PE", "futbol_topu"), ("Library", "kitap_yigini"), ("Games", "lego")]
    kw = 280
    for j, g in enumerate(gun):
        xx = 100 + j * kw
        s.ekle(rect(xx, 175, kw, 95, "#4A90C8", sw=3), yazi(xx + kw / 2, 238, g, 44, kalin=True, renk="#FFFFFF"))
        s.ekle(rect(xx, 270, kw, 340, "#F7FAFD", sw=3), ikon(ders[j][1], xx + kw / 2, 395, 150), yazi(xx + kw / 2, 565, ders[j][0], 50, kalin=True, renk="#1F4E8C"))
    s.ekle(kisi("yusuf_on_gosteren", 1440, 900, boy=300, ayna=True), kisi("ayse_on_duz", 200, 900, boy=300))
    kaydet(s, "P04")

def P05():
    """Bahçede tanışma: Yusuf ad soruyor, Kerem'in cevabında boşluk."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("ece_yan_kosan", 1320, 690, boy=220), kisi("ayse_yan_kosan", 1460, 690, boy=220, ayna=True), ikon("top_oyuncak", 1390, 670, 46))
    s.ekle(kisi("yusuf_yan_duz", 470, 890), ad(470, 830, "Yusuf", RENK["yusuf"], fs=44))
    s.ekle(kisi("kerem_yan_duz", 900, 890, ayna=True), ad(900, 830, "Kerem", RENK["kerem"], fs=44))
    s.ekle(balon(330, 170, "Hi!\nWhat's your name?", 450, 400, fs=50))
    s.ekle(balon(1060, 330, "My ______\nis Kerem.", 905, 470, fs=50))
    kaydet(s, "P05")

def P06():
    """Karışık üç resim: 21:00 yatak, 07:30 kahvaltı, 11:00 sınıf."""
    s = Sahne(1600, 640)
    pw, ph = 500, 590
    ic1 = [kisi("ayse_yan_uyuyan", 250, 560, boy=330), pencere(330, 80, 130, 120, gece=True), dijital_saat(140, 140, "21:00", fs=52)]
    ic2 = [kisi("ayse_yan_yemek_yiyen", 230, 570, boy=420), dijital_saat(360, 140, "07:30", fs=52)]
    ic3 = [kisi("ayse_yan_oturan", 230, 570, boy=420), dijital_saat(360, 140, "11:00", fs=52)]
    for i, (ic, ap) in enumerate([(ic1, "ap_yatak_oda"), (ic2, "ap_mutfak"), (ic3, "ap_sinif")]):
        panel(s, 25 + i * 525, 25, pw, ph, ic, ap=ap, numara=i + 1, kx=0.5)
    kaydet(s, "P06")

def P07():
    """29 Ekim: sınıfta yaprak takvim, bayraklar, öğretmen."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    # takvim
    s.ekle(rect(560, 170, 420, 420, "#FFFFFF", rx=14, sw=4), rect(560, 170, 420, 110, "#D9574F", rx=14, sw=4), rect(562, 250, 416, 30, "#D9574F", sw=0))
    s.ekle(yazi(770, 248, "OCTOBER", 56, kalin=True, renk="#FFFFFF"), yazi(770, 470, "29", 190, kalin=True, renk="#C62828"))
    s.ekle(bayrak(700, 500, 140))
    s.ekle(circle(640, 185, 12, "#555", sw=0), circle(900, 185, 12, "#555", sw=0))
    s.ekle(kisi("ogrt_k_yan_gosteren", 300, 890), ad(300, 830, "Ms. Ada", RENK["ogrt"], fs=44))
    for a, x in [("ece", 1110), ("kerem", 1290), ("yusuf", 1470)]:
        s.ekle(kisi(f"{a}_on_duz", x, 890, boy=360), el_bayragi(x + 80, 760, 90))
    kaydet(s, "P07")

def P08():
    """Ayşe'nin çalışma kâğıdı: üç resim, üç etiket (2 ve 3 yer değiştirmiş)."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#F4EFE6", sw=0))
    s.ekle(kagit(40, 30, 1520, 840, "#FFFFFF"))
    s.ekle(yazi(800, 110, "Ayşe's worksheet: Places at school", 50, kalin=True, renk="#1F4E8C"))
    resim = [("kitaplik", "library"), ("kantin_tezgah", "classroom"), (None, "canteen")]
    for i, (p, et) in enumerate(resim):
        x = 90 + i * 490; y = 170
        s.ekle(rect(x, y, 440, 440, "#F7FAFD", rx=12, sw=3), no(x + 40, y + 40, i + 1))
        if p == "kitaplik": s.ekle(ikon("kitaplik", x + 220, y + 240, 360))
        elif p == "kantin_tezgah": s.ekle(ikon("kantin_tezgah", x + 220, y + 250, 260))
        else:
            s.ekle(kirp(f"ws{i}", x + 3, y + 3, 434, 434, parca("ap_sinif", x + 220 + 120, y + 437, yukseklik=440)))
            s.ekle(no(x + 40, y + 40, i + 1))
        s.ekle(rect(x + 40, y + 480, 360, 100, "#FFF3C4", rx=14, sw=3), yazi(x + 220, y + 548, et, 52, kalin=True))
    kaydet(s, "P08")

def P09():
    """Kerem'in haftalık planı (7 gün, bazı günler boş)."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_yatak_oda", h=1000))
    s.ekle(kagit(330, 20, 940, 960, "#FFFDF4"))
    s.ekle(yazi(800, 95, "KEREM'S WEEK", 56, kalin=True, renk="#8A6100"))
    veri = [("Monday", "futbol_topu", "football"), ("Tuesday", None, ""), ("Wednesday", "gitar", "guitar"), ("Thursday", None, ""),
            ("Friday", "kitap_yigini", "library"), ("Saturday", "ucurtma", "kite"), ("Sunday", "nine_on_duz", "Grandma")]
    for i, (g, ik, t) in enumerate(veri):
        y = 130 + i * 118
        s.ekle(rect(370, y, 420, 110, "#4A90C8" if i < 5 else "#E8879C", rx=10, sw=3), yazi(580, y + 72, g, 48, kalin=True, renk="#FFFFFF"))
        s.ekle(rect(800, y, 430, 110, "#FFFFFF", rx=10, sw=3))
        if ik: s.ekle(ikon(ik, 870, y + 55, 90), yazi(940, y + 72, t, 46, anchor="start", kalin=True, renk="#1F4E8C"))
        else: s.ekle(tire(1015, y + 55, 80))
    s.ekle(kisi("kerem_on_gosteren", 160, 990, boy=420, ayna=True))
    kaydet(s, "P09")

def P10():
    """Okul krokisi: altı oda, giriş ve 'You are here' yıldızı."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#EDE6D6", sw=0))
    s.ekle(yazi(800, 80, "OUR SCHOOL", 56, kalin=True, renk="#8A6100"))
    x0, y0, w, h = 110, 120, 460, 380
    odalar = [("LIBRARY", "kitap_yigini", "#DCEFD9"), ("CLASS 2-A", "okul_cantasi", "#FFF3C4"), ("ART ROOM", "boya_paleti", "#E9E1F5"),
              ("GYM", "futbol_topu", "#D6E9F8"), ("CANTEEN", "sandvic", "#FBE0D6"), ("ENTRANCE", None, "#FFFFFF")]
    for i, (t, ik, r) in enumerate(odalar):
        x = x0 + (i % 3) * w; y = y0 + (i // 3) * h
        s.ekle(rect(x, y, w, h, r, sw=6))
        s.ekle(yazi(x + w / 2, y + 80, t, 50, kalin=True, renk=KOYU))
        if ik: s.ekle(ikon(ik, x + w / 2, y + 230, 150))
    # giriş kapısı ve yıldız
    ex, ey = x0 + 2 * w, y0 + h
    s.ekle(rect(ex + 150, ey + h - 14, 160, 28, "#8A5A35", sw=3))
    s.ekle(yildiz_s(ex + 62, ey + 220, 46, "#E53935"))
    s.ekle(yazi(ex + 115, ey + 236, "You are here", 44, anchor="start", kalin=True, renk="#C62828"))
    kaydet(s, "P10")

def P11():
    """Okulu tanıyalım: üç çalışan ve yaka kartları."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(levha(400, 30, 800, 110, "MEET OUR SCHOOL", fs=58, dolgu="#E07A3F"))
    for k, x, ad1, is1 in [("ogrt_e_on_duz", 300, "Mr. Kaya", "principal"), ("ogrt_k_on_duz", 800, "Ms. Ada", "teacher"), ("doktor_on_duz", 1300, "Ms. Su", "doctor")]:
        s.ekle(kisi(k, x, 860, boy=560))
        s.ekle(rect(x - 190, 160, 380, 140, "#FFFFFF", rx=16, sw=4), yazi(x, 222, ad1, 50, kalin=True, renk="#1F4E8C"), yazi(x, 280, is1, 46))
    kaydet(s, "P11")

def P12():
    """Akşam ev: saat 19:00, pencerede gece, Kerem eve geliyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_salon"))
    s.ekle(pencere(600, 95, 380, 340, gece=True))
    s.ekle(rect(0, 0, 1600, 900, "#1E2A55", sw=0, extra='fill-opacity="0.12"'))
    s.ekle(dijital_saat(1300, 190, "19:00", fs=70))
    s.ekle(kapi(80, 260, 260, 620, acik=True))
    s.ekle(kisi("kerem_yan_yuruyen", 430, 890, boy=430))
    s.ekle(kisi("baba_yan_duz", 900, 890, ayna=True))
    kaydet(s, "P12")

def P13():
    """Republic Day gösteri davetiyesi; Ece annesine gösteriyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_salon"))
    x, y, w, h = 560, 40, 900, 600
    s.ekle(kagit(x, y, w, h, "#FFFFFF"), rect(x, y, w, 130, "#C62828", rx=10, sw=3))
    s.ekle(yazi(x + w / 2, y + 88, "REPUBLIC DAY SHOW", 58, kalin=True, renk="#FFFFFF"))
    s.ekle(bayrak(x + 40, y + 170, 170))
    for i, (e, d) in enumerate([("Day:", "Friday"), ("Time:", "10:00"), ("Place:", "school hall")]):
        yy = y + 230 + i * 110
        s.ekle(yazi(x + 250, yy, e, 52, anchor="start"), yazi(x + 250 + olc(e, 52) + 20, yy, d, 52, anchor="start", kalin=True, renk="#1F4E8C"))
    s.ekle(yazi(x + w / 2, y + h - 50, "Come and see us!", 50, kalin=True, renk="#C62828"))
    s.ekle(kisi("ece_on_gosteren", 330, 890, boy=440), kisi("anne_yan_duz", 120, 890, boy=560))
    kaydet(s, "P13")

def P14():
    """Children's Day parti afişi: We have / Bring bölümleri."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(pano(420, 20, 1140, 860))
    x, y, w, h = 470, 60, 1040, 780
    s.ekle(rect(x, y, w, h, "#FFFDF4", rx=10, sw=3))
    s.ekle(yazi(x + w / 2, y + 90, "CHILDREN'S DAY PARTY", 60, kalin=True, renk="#C62828"))
    s.ekle(yazi(x + w / 2, y + 170, "23 April · schoolyard", 50, kalin=True, renk="#1F4E8C"))
    s.ekle(rect(x + 40, y + 220, 450, 480, "#EEF5FB", rx=14, sw=3), yazi(x + 265, y + 290, "We have:", 52, kalin=True))
    s.ekle(ikon("kek", x + 150, y + 420, 140), yazi(x + 300, y + 440, "cake", 50, anchor="start"))
    s.ekle(ikon("meyve_suyu", x + 150, y + 600, 140), yazi(x + 300, y + 620, "juice", 50, anchor="start"))
    s.ekle(rect(x + 550, y + 220, 450, 480, "#FFF3C4", rx=14, sw=3), yazi(x + 775, y + 290, "You bring:", 52, kalin=True))
    s.ekle(ikon("ucurtma", x + 775, y + 480, 260), yazi(x + 775, y + 670, "a kite", 54, kalin=True, renk="#C62828"))
    s.ekle(kisi("ayse_on_duz", 220, 890, boy=440))
    kaydet(s, "P14")

def P15():
    """Üç resim: 08:00 okul kapısı, 15:00 park, 21:00 yatak odası."""
    s = Sahne(1600, 640)
    pw, ph = 500, 590
    ic1 = [kisi("ayse_yan_yuruyen", 300, 570, boy=330), parca("gunes_disk", 90, 300, yukseklik=110, capa="merkez"), dijital_saat(360, 110, "08:00", fs=52)]
    ic2 = [kisi("ayse_yan_kosan", 280, 570, boy=330), kisi("anne_yan_duz", 120, 570, boy=420), dijital_saat(360, 110, "15:00", fs=52)]
    ic3 = [kisi("ayse_yan_uyuyan", 250, 560, boy=330), pencere(70, 150, 130, 120, gece=True), dijital_saat(360, 110, "21:00", fs=52)]
    for i, (ic, ap) in enumerate([(ic1, "ap_okul_bahce"), (ic2, "ap_park"), (ic3, "ap_yatak_oda")]):
        panel(s, 25 + i * 525, 25, pw, ph, ic, ap=ap, numara=i + 1)
    kaydet(s, "P15")

def P16():
    """Yeni öğrenci: Ms. Ada tanıtıyor, Kerem 'Nice to meet you', Yusuf'un balonu soru işaretli."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_k_yan_gosteren", 220, 890), kisi("yusuf_on_duz", 560, 890, boy=410), kisi("kerem_yan_duz", 1180, 890, ayna=True))
    s.ekle(ad(560, 845, "Yusuf", RENK["yusuf"], fs=44), ad(1180, 845, "Kerem", RENK["kerem"], fs=44))
    s.ekle(kisi("ece_yan_oturan", 1450, 890, boy=360, ayna=True))
    s.ekle(balon(330, 120, "Class, this is\nYusuf.", 240, 300, fs=48))
    s.ekle(balon(1130, 170, "Nice to meet you,\nYusuf!", 1170, 440, fs=48))
    s.ekle(soru_balonu(700, 380, 590, 480))
    kaydet(s, "P16")

def P17():
    """Teneffüs: Ece 'How are you?' diye soruyor, Ayşe'nin balonu soru işaretli."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_park"))
    s.ekle(kisi("ece_on_el_sallayan", 500, 890), ad(500, 830, "Ece", RENK["ece"], fs=44))
    s.ekle(kisi("ayse_on_mutlu", 1000, 890), ad(1000, 830, "Ayşe", RENK["ayse"], fs=44))
    s.ekle(balon(380, 160, "Hi, Ayşe!\nHow are you?", 490, 430, fs=50))
    s.ekle(soru_balonu(1120, 300, 1010, 440))
    s.ekle(kisi("kerem_yan_bisiklette", 1400, 760, boy=240, ayna=True))
    kaydet(s, "P17")

def P18():
    """Okul çıkışı: servis, öğretmen 'Have a nice weekend! See you on Monday!'"""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(dijital_saat(1420, 110, "15:30"))
    s.ekle(parca("okul_servisi", 1150, 860, genislik=760))
    s.ekle(kisi("ece_yan_yuruyen", 860, 890, boy=360), kisi("kerem_yan_yuruyen", 700, 890, boy=360))
    s.ekle(kisi("ogrt_k_yan_gosteren", 260, 890))
    s.ekle(balon(520, 150, "Have a nice weekend!\nSee you on Monday!", 300, 330, fs=48))
    kaydet(s, "P18")

def P19():
    """Haftalık takvim şeridi: TODAY Wednesday üstünde."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(kagit(40, 40, 1520, 640, "#FFFFFF"))
    s.ekle(yazi(800, 115, "THIS WEEK", 56, kalin=True, renk="#8A6100"))
    gun = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    for i, g in enumerate(gun):
        if i < 4: x = 80 + i * 365; y = 170; w = 345
        else: x = 260 + (i - 4) * 365; y = 420; w = 345
        tod = (g == "Wednesday")
        s.ekle(rect(x, y, w, 200, "#FFE082" if tod else ("#FCE4EC" if i >= 5 else "#EEF5FB"), rx=14, sw=6 if tod else 3))
        s.ekle(yazi(x + w / 2, y + 120, g, 46 if len(g) > 8 else 50, kalin=True))
        if tod:
            s.ekle(levha(x + w / 2 - 110, y - 30, 220, 70, "TODAY", fs=44, dolgu="#C62828"))
    s.ekle(kisi("kerem_on_mutlu", 1460, 890, boy=360), ikon("hediye_kutusu", 1300, 830, 110))
    kaydet(s, "P19")

def P20():
    """Ece'nin okuma kartı: yıldız = kitap okudu."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_salon", h=1000))
    s.ekle(kagit(420, 20, 760, 960, "#FFFDF4"))
    s.ekle(yazi(800, 100, "ECE'S READING CARD", 52, kalin=True, renk="#8A6100"))
    gun = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    okudu = [1, 1, 0, 1, 0, 1, 1]
    for i, g in enumerate(gun):
        y = 140 + i * 112
        s.ekle(rect(460, y, 420, 104, "#EEF5FB", rx=10, sw=3), yazi(670, y + 68, g, 48, kalin=True))
        s.ekle(rect(890, y, 250, 104, "#FFFFFF", rx=10, sw=3))
        s.ekle(yildiz_s(1015, y + 52, 42) if okudu[i] else tire(1015, y + 52, 70))
    s.ekle(kisi("ece_on_mutlu", 230, 990, boy=430), ikon("kitap_acik", 1380, 860, 150))
    s.ekle(yildiz_s(1300, 160, 40), yazi(1350, 176, "= I read", 46, anchor="start", kalin=True))
    kaydet(s, "P20")

def P21():
    """Görüntülü arama: tablette Kerem kütüphanede, annesi soruyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_salon"))
    x, y, w, h = 560, 80, 940, 620
    s.ekle(tablet_cerceve(x, y, w, h))
    s.ekle(kirp("tb1", x, y, w, h, parca("ap_kutuphane", x + w / 2, y + h, genislik=w * 1.05) + kisi("kerem_on_el_sallayan", x + w / 2, y + h + 140, boy=560)))
    s.ekle(kisi("anne_yan_duz", 300, 890, boy=600))
    s.ekle(balon(310, 120, "Where are you,\nKerem?", 330, 330, fs=50))
    kaydet(s, "P21")

def P22():
    """Kantin: tezgâh, satıcı, menü panosu, Yusuf sırada."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#FBF3E4", sw=0), rect(0, 640, 1600, 260, "#E3D5BE", sw=0))
    s.ekle(rect(60, 40, 620, 400, "#2F5D46", rx=10, sw=4), yazi(370, 120, "MENU", 60, kalin=True, renk="#FFE082"))
    for i, (u, p) in enumerate([("sandwich", "30 TL"), ("toast", "25 TL"), ("juice", "15 TL"), ("milk", "10 TL")]):
        s.ekle(yazi(110, 200 + i * 66, u, 48, anchor="start", renk="#FFFFFF"), yazi(630, 200 + i * 66, p, 48, anchor="end", kalin=True, renk="#FFFFFF"))
    s.ekle(kisi("esnaf_on_duz", 1180, 600, boy=420))
    s.ekle(parca("kantin_tezgah", 1150, 820, genislik=780))
    s.ekle(kisi("yusuf_yan_duz", 420, 890, boy=440), kisi("ayse_yan_duz", 200, 890, boy=420))
    kaydet(s, "P22")

def P23():
    """Tahta silme görev listesi (Monday-Friday)."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(pano(330, 20, 940, 860))
    s.ekle(rect(370, 60, 860, 780, "#FFFFFF", rx=10, sw=3))
    s.ekle(yazi(800, 135, "BOARD HELPERS", 56, kalin=True, renk="#8A6100"))
    sat = [("Monday", "Ece", "ece"), ("Tuesday", "Kerem", "kerem"), ("Wednesday", "Ayşe", "ayse"), ("Thursday", "Yusuf", "yusuf"), ("Friday", "Ece", "ece")]
    for i, (g, n, k) in enumerate(sat):
        y = 175 + i * 128
        s.ekle(rect(410, y, 400, 118, "#EEF5FB", sw=3), yazi(610, y + 75, g, 50, kalin=True))
        s.ekle(rect(810, y, 380, 118, "#FFFFFF", sw=3), yazi(1000, y + 75, n, 52, kalin=True, renk=RENK[k]))
    s.ekle(kisi("ece_on_gosteren", 170, 890, boy=380), kisi("kerem_on_duz", 1430, 890, boy=380))
    kaydet(s, "P23")

def P24():
    """Günler treni: Friday vagonu soru işaretli."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#E8F4FB", sw=0), rect(0, 380, 1600, 14, "#8A5A35", sw=0), rect(0, 790, 1600, 14, "#8A5A35", sw=0))
    gun = ["Monday", "Tuesday", "Wednesday", "Thursday", "?", "Saturday", "Sunday"]
    renk = ["#4A90C8", "#5E9E52", "#E07A3F", "#7A6FB0", "#FFF4C2", "#D9574F", "#E8879C"]
    # lokomotif
    s.ekle(rect(40, 170, 200, 190, "#C62828", rx=12, sw=4), rect(70, 110, 80, 70, "#C62828", sw=4), rect(130, 200, 80, 70, "#BFE3F7", sw=3))
    s.ekle(circle(90, 370, 30, "#333", sw=3), circle(190, 370, 30, "#333", sw=3))
    for i, g in enumerate(gun):
        if i < 4: x = 260 + i * 335; y = 190
        else: x = 260 + (i - 4) * 335; y = 600
        s.ekle(rect(x, y, 320, 170, renk[i], rx=14, sw=4))
        s.ekle(circle(x + 70, y + 180, 30, "#333", sw=3), circle(x + 250, y + 180, 30, "#333", sw=3))
        if g == "?": s.ekle(yazi(x + 160, y + 115, "?", 100, kalin=True))
        else: s.ekle(yazi(x + 160, y + 102, g, 44 if len(g) > 8 else 48, kalin=True, renk="#FFFFFF"))
        if i not in (0, 4): s.ekle(line(x - 20, y + 120, x, y + 120, sw=8))
    s.ekle(line(240, 310, 270, 310, sw=8))
    s.ekle(kisi("ayse_on_gosteren", 1450, 890, boy=330, ayna=True))
    kaydet(s, "P24")

def P25():
    matplotlib_bar("P25", "Library visitors this week", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                   [5, 8, 3, 6, 9], "students", 10, renk="#5E9E52", xfs=31)

def P26():
    """Ece'nin ALL ABOUT ME kartı."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(pano(440, 20, 1120, 860))
    s.ekle(kagit(490, 60, 1020, 760, "#FFFFFF"), rect(490, 60, 1020, 120, "#E8879C", rx=10, sw=3))
    s.ekle(yazi(1000, 142, "ALL ABOUT ME", 62, kalin=True, renk="#FFFFFF"), raptiye(515, 85), raptiye(1485, 85))
    for i, (e, d) in enumerate([("Name:", "Ece"), ("Class:", "2-A"), ("Teacher:", "Ms. Ada"), ("Favourite place:", "the library")]):
        yy = 270 + i * 120
        s.ekle(yazi(540, yy, e, 54, anchor="start"), yazi(540 + olc(e, 54) + 28, yy, d, 56, anchor="start", kalin=True, renk="#1F4E8C"))
        s.ekle(line(540, yy + 24, 1460, yy + 24, sw=2, color="#D0D7DE"))
    s.ekle(ikon("kitap_yigini", 1340, 720, 150))
    s.ekle(kisi("ece_on_gosteren", 230, 890, boy=480))
    kaydet(s, "P26")

def P27():
    """Kerem'in çizgi romanı: 3. karede yanlış selam."""
    s = Sahne(1600, 640)
    pw, ph = 500, 590
    ic1 = [kisi("kerem_yan_yuruyen", 140, 570, boy=300), kisi("ogrt_k_yan_duz", 380, 570, boy=400, ayna=True),
           balon(290, 160, "Good morning,\nMs. Ada!", 150, 300, fs=44, W=pw)]
    ic2 = [kisi("kerem_on_el_sallayan", 140, 570, boy=330), kisi("ece_yan_yuruyen", 390, 570, boy=300),
           balon(290, 150, "Goodbye, Ece!", 150, 260, fs=44, W=pw)]
    ic3 = [kisi("kerem_yan_uyuyan", 260, 570, boy=300), kisi("anne_yan_duz", 430, 570, boy=420, ayna=True),
           balon(290, 160, "Good morning,\nMum!", 190, 450, fs=44, W=pw)]
    for i, (ic, ap) in enumerate([(ic1, "ap_okul_bahce"), (ic2, "ap_okul_bahce"), (ic3, "ap_yatak_oda")]):
        panel(s, 25 + i * 525, 25, pw, ph, ic, ap=ap, numara=i + 1, kx=0.3 if i == 0 else 0.7)
    kaydet(s, "P27")

def P28():
    """Okul gazetesi: üç çalışan, üç fotoğraf."""
    s = Sahne(1600, 760)
    s.ekle(rect(0, 0, 1600, 760, "#F4EFE6", sw=0))
    s.ekle(yazi(800, 70, "SCHOOL NEWS: Our helpers", 54, kalin=True, renk="#1F4E8C"))
    pw, ph = 490, 640
    ic1 = [kisi("esnaf_on_duz", 250, 470, boy=330), parca("kantin_tezgah", 250, 620, genislik=460)]
    ic2 = [parca("piyano_dik", 130, 620, yukseklik=330), kisi("ogrt_e_yan_duz", 360, 620, boy=470, ayna=True)]
    ic3 = [parca("kitaplik", 140, 620, yukseklik=430), parca("kitaplik", 380, 620, yukseklik=430), kisi("nine_on_duz", 260, 630, boy=440)]
    for i, ic in enumerate([ic1, ic2, ic3]):
        panel(s, 40 + i * 520, 100, pw, ph - 0, ic, numara=i + 1)
    kaydet(s, "P28")

def P29():
    """Cumartesi sabahı: tablet ekranı 'Saturday 09:00', Kerem çantasını hazırlıyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_yatak_oda"))
    x, y, w, h = 120, 120, 520, 400
    s.ekle(tablet_cerceve(x, y, w, h), rect(x, y, w, h, "#3B5BA9", sw=0))
    s.ekle(yazi(x + w / 2, y + 160, "09:00", 120, kalin=True, renk="#FFFFFF"), yazi(x + w / 2, y + 270, "Saturday", 64, kalin=True, renk="#FFE082"))
    s.ekle(kisi("kerem_on_duz", 960, 890, boy=430), ikon("okul_cantasi", 1120, 800, 170))
    s.ekle(kisi("anne_yan_duz", 1420, 890, ayna=True))
    kaydet(s, "P29")

def P30():
    """Koridor: iki sınıf kapısı ve levhaları."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#F2E8D5", sw=0), rect(0, 700, 1600, 200, "#C9B79C", sw=0))
    for x, sinif, ogr in [(180, "CLASS 1-B", "Mr. Demir"), (900, "CLASS 2-A", "Ms. Ada")]:
        s.ekle(kapi(x + 120, 330, 260, 380, acik=False), circle(x + 340, 530, 10, "#333", sw=0))
        s.ekle(rect(x, 40, 520, 250, "#FFFFFF", rx=14, sw=4), rect(x, 40, 520, 100, "#4A90C8", rx=14, sw=4), rect(x + 2, 110, 516, 30, "#4A90C8", sw=0))
        s.ekle(yazi(x + 260, 112, sinif, 54, kalin=True, renk="#FFFFFF"), yazi(x + 260, 200, "Teacher:", 46), yazi(x + 260, 262, ogr, 52, kalin=True, renk="#1F4E8C"))
    s.ekle(kisi("ayse_yan_duz", 760, 890, boy=420), kisi("yusuf_on_duz", 1500, 890, boy=330))
    kaydet(s, "P30")

def P31():
    """Okul çıkışı: Ece vedalaşıyor, Kerem'in balonu soru işaretli."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(dijital_saat(1420, 110, "15:00"))
    s.ekle(kisi("ece_on_el_sallayan", 420, 890), ad(420, 830, "Ece", RENK["ece"], fs=44))
    s.ekle(kisi("kerem_yan_yuruyen", 980, 890, ayna=True), ad(980, 830, "Kerem", RENK["kerem"], fs=44))
    s.ekle(balon(400, 140, "Bye, Kerem!\nSee you tomorrow!", 420, 420, fs=50))
    s.ekle(soru_balonu(1110, 330, 990, 440))
    kaydet(s, "P31")

def P32():
    """İlk gün töreni: kürsüde müdür konuşuyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(direkli_bayrak(160, 880, 700, 200))
    s.ekle(kisi("ogrt_e_on_duz", 560, 720, boy=560))
    s.ekle(poly([(440, 560), (680, 560), (660, 880), (460, 880)], "#8A5A35", sw=3))
    s.ekle(balon(1080, 160, "Good morning, children!\nI'm Mr. Kaya.\nI'm your principal.", 640, 330, fs=48))
    for i, a in enumerate(["ece", "kerem", "ayse", "yusuf"]):
        s.ekle(kisi(f"{a}_arka", 860 + i * 190, 900, boy=320))
    kaydet(s, "P32")

def P33():
    """Buzdolabındaki notlar ve TODAY takvimi."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_mutfak"))
    s.ekle(rect(80, 40, 700, 850, "#DDE6EE", rx=24, sw=4), line(80, 360, 780, 360, sw=4), rect(720, 150, 20, 150, "#9AA3AB", sw=2), rect(720, 420, 20, 200, "#9AA3AB", sw=2))
    s.ekle(yapiskan_not(120, 70, 300, 250, ["Tuesday:", "a book"], "#FFF176", fs=46, aci=-3))
    s.ekle(yapiskan_not(430, 90, 270, 250, ["Thursday:", "sports", "shoes"], "#A5D6A7", fs=44, aci=3))
    s.ekle(yapiskan_not(150, 410, 300, 230, ["Friday:", "paints"], "#F8BBD0", fs=46, aci=2))
    s.ekle(rect(460, 420, 250, 200, "#FFFFFF", rx=10, sw=3), rect(460, 420, 250, 70, "#C62828", rx=10, sw=3), yazi(585, 470, "TODAY", 44, kalin=True, renk="#FFFFFF"),
           yazi(585, 575, "Thursday", 44, kalin=True))
    s.ekle(kisi("ece_yan_duz", 1060, 890, boy=440, ayna=True), ikon("okul_cantasi", 1240, 800, 170))
    kaydet(s, "P33")

# ================================================================ OYSS GÖRSELLERİ
def P34():
    """Ece'nin günü: 07:30 evden çıkış, 13:00 okulda öğle, 21:00 yatma."""
    s = Sahne(1600, 640)
    pw, ph = 500, 590
    ic1 = [kisi("anne_yan_duz", 120, 570, boy=420), kisi("ece_yan_yuruyen", 340, 570, boy=320), dijital_saat(360, 110, "07:30", fs=52)]
    ic2 = [kisi("ogrt_k_yan_duz", 120, 570, boy=420), kisi("ece_yan_yemek_yiyen", 340, 570, boy=330, ayna=True), dijital_saat(360, 110, "13:00", fs=52)]
    ic3 = [kisi("ece_yan_uyuyan", 300, 560, boy=320), kisi("baba_yan_duz", 90, 570, boy=420), dijital_saat(360, 110, "21:00", fs=52)]
    for i, (ic, ap) in enumerate([(ic1, "ap_sokak"), (ic2, "ap_sinif"), (ic3, "ap_yatak_oda")]):
        panel(s, 25 + i * 525, 25, pw, ph, ic, ap=ap, numara=i + 1)
    kaydet(s, "P34")

def P35():
    """Kütüphanede tanışma: Kerem soruyor, Yusuf'un balonu soru işaretli."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_kutuphane"))
    s.ekle(kisi("kerem_yan_duz", 520, 890), ad(520, 830, "Kerem", RENK["kerem"], fs=44))
    s.ekle(kisi("yusuf_yan_duz", 1000, 890, ayna=True), ad(1000, 830, "Yusuf", RENK["yusuf"], fs=44))
    s.ekle(balon(400, 150, "Hello! I'm Kerem.\nWhat's your name?", 510, 420, fs=50))
    s.ekle(soru_balonu(1130, 330, 1010, 440))
    kaydet(s, "P35")

def P36():
    """29 Ekim töreni: pankart, bayraklar, çocuklar."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(rect(300, 40, 1000, 150, "#C62828", rx=14, sw=4), yazi(800, 140, "29 OCTOBER", 80, kalin=True, renk="#FFFFFF"))
    s.ekle(bayrak(60, 60, 200), bayrak(1340, 60, 200))
    for i, a in enumerate(["ece", "kerem", "ayse", "yusuf"]):
        x = 300 + i * 330
        s.ekle(kisi(f"{a}_on_mutlu", x, 890, boy=400), el_bayragi(x + 80, 690, 80))
    kaydet(s, "P36")

def P37():
    """Ayşe'nin kulüp haftası, TODAY = Tuesday."""
    s = Sahne(1600, 1000)
    s.ekle(arka("ap_sinif", h=1000))
    s.ekle(kagit(330, 20, 940, 960, "#FFFDF4"))
    s.ekle(yazi(800, 95, "AYŞE'S CLUBS", 56, kalin=True, renk="#8A6100"))
    veri = [("Monday", "boya_paleti", "art"), ("Tuesday", "piyano_dik", "music"), ("Wednesday", None, ""), ("Thursday", "futbol_topu", "football"),
            ("Friday", None, ""), ("Saturday", "ucurtma", "kite"), ("Sunday", None, "")]
    for i, (g, ik, t) in enumerate(veri):
        y = 130 + i * 118
        tod = g == "Tuesday"
        s.ekle(rect(370, y, 420, 110, "#FFE082" if tod else ("#4A90C8" if i < 5 else "#E8879C"), rx=10, sw=6 if tod else 3),
               yazi(580, y + 72, g, 48, kalin=True, renk=KOYU if tod else "#FFFFFF"))
        s.ekle(rect(800, y, 430, 110, "#FFFFFF", rx=10, sw=3))
        if ik: s.ekle(ikon(ik, 870, y + 55, 90), yazi(940, y + 72, t, 46, anchor="start", kalin=True, renk="#1F4E8C"))
        else: s.ekle(tire(1015, y + 55, 80))
        if tod: s.ekle(levha(130, y + 20, 200, 70, "TODAY", fs=44, dolgu="#C62828"), ok(330, y + 55, 365, y + 55, renk="#C62828", k=8, uc=26))
    s.ekle(kisi("ayse_on_gosteren", 1440, 990, boy=420))
    kaydet(s, "P37")

def P38():
    matplotlib_bar("P38", "Where do we go at break?", ["schoolyard", "canteen", "library", "art room"],
                   [10, 7, 5, 2], "students", 12, renk="#7A6FB0")

def P39():
    """Ders sonu: Ayşe kapıdan çıkıyor, Ms. Ada vedalaşıyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(dijital_saat(800, 90, "15:00"))
    s.ekle(kapi(1220, 230, 300, 650, acik=True))
    s.ekle(kisi("ogrt_k_yan_gosteren", 330, 890), ad(330, 830, "Ms. Ada", RENK["ogrt"], fs=44))
    s.ekle(kisi("ayse_on_el_sallayan", 1000, 890), ad(1000, 830, "Ayşe", RENK["ayse"], fs=44))
    s.ekle(balon(420, 200, "Goodbye, Ayşe!\nSee you tomorrow!", 360, 360, fs=48))
    s.ekle(soru_balonu(1130, 300, 1010, 440))
    kaydet(s, "P39")

def P40():
    """Kerem'in sabahı, karışık: A okul kapısı, B kahvaltı, C evden çıkış."""
    s = Sahne(1600, 640)
    pw, ph = 500, 590
    icA = [kisi("kerem_yan_yuruyen", 160, 570, boy=320), kisi("ogrt_k_yan_duz", 380, 570, boy=420, ayna=True), dijital_saat(130, 110, "08:30", fs=52)]
    icB = [kisi("kerem_yan_yemek_yiyen", 260, 570, boy=360), dijital_saat(130, 110, "07:30", fs=52)]
    icC = [kisi("anne_yan_duz", 380, 570, boy=420, ayna=True), kisi("kerem_on_el_sallayan", 170, 570, boy=330), dijital_saat(130, 110, "08:00", fs=52)]
    for i, (ic, ap, h) in enumerate([(icA, "ap_okul_bahce", "A"), (icB, "ap_mutfak", "B"), (icC, "ap_sokak", "C")]):
        x = 25 + i * 525
        panel(s, x, 25, pw, ph, ic, ap=ap)
        s.ekle(circle(x + 460, 65, 36, "#FFD54A", sw=3), yazi(x + 460, 82, h, 46, kalin=True))
    kaydet(s, "P40")

def P41():
    """Okul planı: dört numaralı oda, içlerindeki eşyalar; yazı yok, numara var."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#EDE6D6", sw=0))
    s.ekle(yazi(800, 80, "OUR SCHOOL", 56, kalin=True, renk="#8A6100"))
    x0, y0, w, h = 110, 120, 690, 420
    odalar = [(["kitaplik", "kitaplik"], "#DCEFD9"), (["kantin_tezgah"], "#FBE0D6"), (["tuval_sovale", "boya_paleti"], "#E9E1F5"), (["piyano_dik", "gitar"], "#D6E9F8")]
    for i, (iks, r) in enumerate(odalar):
        x = x0 + (i % 2) * w; y = y0 + (i // 2) * h
        s.ekle(rect(x, y, w, h, r, sw=6), no(x + 55, y + 55, i + 1, r=40))
        n = len(iks)
        for j, ik in enumerate(iks):
            cx = x + w * (j + 1) / (n + 1)
            hh = 300 if ik in ("kitaplik", "tuval_sovale", "piyano_dik") else (190 if ik == "kantin_tezgah" else 160)
            if ik == "kantin_tezgah": s.ekle(ikon(ik, x + w / 2, y + h / 2 + 30, 230))
            else: s.ekle(ikon(ik, cx, y + h / 2 + 30, hh))
    kaydet(s, "P41")

def P42():
    """Okul kapısı: Ayşe, annesi ve Yusuf; Ayşe tanıştırıyor."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("anne_yan_duz", 300, 890), ad(300, 830, "Mum", "#B5523B", fs=44))
    s.ekle(kisi("ayse_on_gosteren", 760, 890, ayna=True), ad(760, 830, "Ayşe", RENK["ayse"], fs=44))
    s.ekle(kisi("yusuf_yan_duz", 1180, 890, ayna=True), ad(1180, 830, "Yusuf", RENK["yusuf"], fs=44))
    s.ekle(soru_balonu(880, 250, 770, 470), soru_balonu(1300, 330, 1190, 450))
    s.ekle(balon(440, 150, "Hello, Ayşe!", 310, 300, fs=50))
    kaydet(s, "P42")

def P43():
    """Okuldaki üç kişi: öğretmen (tahta), doktor (revir), şoför (servis); numaralı."""
    s = Sahne(1600, 700)
    pw, ph = 500, 650
    ic1 = [kisi("ogrt_k_yan_gosteren", 330, 630, boy=470, ayna=True)]
    ic2 = [rect(40, 140, 200, 150, "#FFFFFF", rx=10, sw=3), rect(115, 165, 50, 100, "#E53935", sw=0), rect(90, 190, 100, 50, "#E53935", sw=0),
           kisi("doktor_on_duz", 330, 630, boy=470)]
    ic3 = [parca("okul_servisi", 230, 600, genislik=470), kisi("baba_on_duz", 400, 640, boy=440)]
    for i, (ic, ap) in enumerate([(ic1, "ap_sinif"), (ic2, None), (ic3, "ap_sokak")]):
        if ap is None:
            ic = [rect(0, 0, pw, ph, "#EAF4F4", sw=0), rect(0, 480, pw, 170, "#CFE3E3", sw=0)] + ic
        panel(s, 25 + i * 525, 25, pw, ph, ic, ap=ap, numara=i + 1, kx=0.05 if i == 0 else 0.5)
    kaydet(s, "P43")

def P44():
    """Kantin: satıcı 'Hello! How are you?' diyor; arkada telefonla arayan arkadaş yok, sadece Yusuf."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#FBF3E4", sw=0), rect(0, 640, 1600, 260, "#E3D5BE", sw=0))
    s.ekle(levha(60, 40, 520, 110, "SCHOOL CANTEEN", fs=50, dolgu="#E07A3F"))
    s.ekle(kisi("esnaf_on_duz", 1000, 600, boy=420))
    s.ekle(parca("kantin_tezgah", 1000, 820, genislik=900))
    s.ekle(balon(1240, 120, "Hello, Yusuf!\nHow are you?", 1040, 230, fs=48))
    s.ekle(kisi("yusuf_yan_duz", 330, 890, boy=440), soru_balonu(470, 330, 360, 460))
    kaydet(s, "P44")

def P45():
    """24 Kasım: çocuklar Ms. Ada'ya kart veriyor; kartın üstü soru işaretli."""
    s = Sahne(1600, 900)
    s.ekle(arka("ap_sinif"))
    s.ekle(tahta(420, 50, 760, 170, ["24 November"], fs=64))
    s.ekle(kisi("ogrt_k_yan_duz", 330, 890), ad(330, 830, "Ms. Ada", RENK["ogrt"], fs=44))
    s.ekle(rect(760, 470, 240, 170, "#FFF4C2", rx=14, sw=4), yazi(880, 590, "?", 100, kalin=True))
    s.ekle(kisi("kerem_yan_duz", 1020, 890, ayna=True), kisi("ece_yan_duz", 1300, 890, ayna=True), ikon("cicek_saksi_pembe", 1480, 820, 140))
    kaydet(s, "P45")


if __name__ == "__main__":
    adlar = sys.argv[1:] or [f"P{i:02d}" for i in range(1, 46)]
    for a in adlar: globals()[a]()
