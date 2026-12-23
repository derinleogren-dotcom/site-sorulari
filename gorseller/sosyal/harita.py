"""Sosyal haritaları: kodla, yazısız, düz atlas paleti. Veri: _harita_veri/tr.json (81 il, tr-geojson), ulke50.json (Natural Earth 1:50m, kamu malı)."""
import json, math, os
from sos_ortak import *
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_harita_veri")
A = dict(kara="#F1E6CC", kara2="#E7D8B4", deniz="#BFDCEF", sinir="#8A7B62", vurgu="#E07A3F", komsu="#F7C948",
         yesil="#B9D99B", mor="#C9B6E4", mavi="#9CC3E6", pembe="#F2B8B0", gri="#D5D5D0")
_il = None; _ul = None
def iller():
    global _il
    if _il is None:
        _il = {f["properties"]["name"]: f["geometry"] for f in json.load(open(os.path.join(V, "tr.json")))["features"]}
    return _il
def ulkeler():
    global _ul
    if _ul is None:
        _ul = {f["properties"]["NAME"]: f["geometry"] for f in json.load(open(os.path.join(V, "ulke50.json")))["features"]}
    return _ul
def halkalar(g):
    if g["type"] == "Polygon": return [g["coordinates"]]
    return g["coordinates"]
def bbox_of(gs):
    xs, ys = [], []
    for g in gs:
        for pol in halkalar(g):
            for r in pol:
                for x, y in r: xs.append(x); ys.append(y)
    return min(xs), min(ys), max(xs), max(ys)

class Proj:
    """Eşdikdörtgen izdüşüm (orta enlemde kosinüs düzeltmesi), kutuya sığdırır."""
    def __init__(self, bb, x, y, w, h, pay=0.03):
        lo0, la0, lo1, la1 = bb; self.k = math.cos(math.radians((la0 + la1) / 2))
        gw, gh = (lo1 - lo0) * self.k, (la1 - la0)
        s = min(w * (1 - 2 * pay) / gw, h * (1 - 2 * pay) / gh); self.s = s
        self.ox = x + (w - gw * s) / 2 - lo0 * self.k * s; self.oy = y + (h - gh * s) / 2 + la1 * s
    def __call__(self, lo, la): return self.ox + lo * self.k * self.s, self.oy - la * self.s

def yol(g, pr, min_px=1.5):
    out = []
    for pol in halkalar(g):
        for r in pol:
            pts = [pr(*p) for p in r]; sad = [pts[0]]
            for p in pts[1:]:
                if abs(p[0] - sad[-1][0]) + abs(p[1] - sad[-1][1]) >= min_px: sad.append(p)
            if len(sad) > 2: out.append("M" + " L".join(f"{f(a)},{f(b)}" for a, b in sad) + " Z")
    return " ".join(out)

def sekil(g, pr, dolgu, sinir=None, sw=1.6):
    return f'<path d="{yol(g, pr)}" fill="{dolgu}" stroke="{sinir or A["sinir"]}" stroke-width="{sw}" stroke-linejoin="round" fill-rule="evenodd"/>'

def merkez(g):
    """Alan ağırlık merkezi (en büyük halka)."""
    best = None
    for pol in halkalar(g):
        r = pol[0]; a = cx = cy = 0
        for (x0, y0), (x1, y1) in zip(r, r[1:]):
            c = x0 * y1 - x1 * y0; a += c; cx += (x0 + x1) * c; cy += (y0 + y1) * c
        if a and (best is None or abs(a) > abs(best[0])): best = (a, cx / (3 * a), cy / (3 * a))
    return best[1], best[2]

def komsular(ad, esik=0.05):
    """Sınır komşuları: iki ilin sınır noktaları esik dereceden yakınsa komşu sayılır (ızgara eşlemesi)."""
    I = iller()
    def nokt(g):
        S = set()
        for pol in halkalar(g):
            for x, y in pol[0]: S.add((int(x / esik), int(y / esik)))
        return S
    P0 = nokt(I[ad]); P0g = {(a + i, b + j) for a, b in P0 for i in (-1, 0, 1) for j in (-1, 0, 1)}
    return [b for b, g in I.items() if b != ad and len(nokt(g) & P0g) >= 3]

def turkiye(s, x, y, w, h, renkler=None, varsayilan=None, deniz=True, cevre=True, sw=1.6, bb=None):
    """81 il; renkler={il: renk}. cevre=True komşu ülkeleri gri çizer. Proj döndürür."""
    I = iller(); bb = bb or (25.4, 35.6, 45.0, 42.3); pr = Proj(bb, x, y, w, h, pay=0.0)
    g = []
    if deniz: g.append(rect(x, y, w, h, A["deniz"], sw=0))
    if cevre:
        for n in ("Greece", "Bulgaria", "Georgia", "Armenia", "Azerbaijan", "Iran", "Iraq", "Syria", "Cyprus", "N. Cyprus", "Russia", "Lebanon", "Ukraine", "Romania"):
            if n in ulkeler(): g.append(sekil(ulkeler()[n], pr, A["gri"], sw=1.2))
    for ad, geo in I.items():
        g.append(sekil(geo, pr, (renkler or {}).get(ad, varsayilan or A["kara"]), sw=sw))
    s.ekle(kirp(f"tr{x}{y}{w}", x, y, w, h, "\n".join(g)), cerceve(x, y, w, h, renk=P["koyu_gri"], sw=3))
    return pr

def pusula_gulu(cx, cy, r, renk=None):
    """Yön oku (kuzey koyu). Harf yok: K etiketi sonra eklenir."""
    c = renk or P["koyu_gri"]; q = r * 0.22
    o = circle(cx, cy, r * 1.08, P["beyaz"], sw=2.5)
    o += f'<polygon points="{f(cx)},{f(cy-r)} {f(cx+q)},{f(cy)} {f(cx-q)},{f(cy)}" fill="{P["kirmizi"]}" {kontur(2)}/>'
    o += f'<polygon points="{f(cx)},{f(cy+r)} {f(cx+q)},{f(cy)} {f(cx-q)},{f(cy)}" fill="{P["beyaz"]}" {kontur(2)}/>'
    o += f'<polygon points="{f(cx-r)},{f(cy)} {f(cx)},{f(cy-q)} {f(cx)},{f(cy+q)}" fill="{P["acik_gri"]}" {kontur(2)}/>'
    o += f'<polygon points="{f(cx+r)},{f(cy)} {f(cx)},{f(cy-q)} {f(cx)},{f(cy+q)}" fill="{P["acik_gri"]}" {kontur(2)}/>'
    return o + circle(cx, cy, r * 0.08, c, sw=0)

def isaret(x, y, r=26, dolgu=None):
    """Boş daire işaret (harf/numara sonra)."""
    return circle(x, y, r, dolgu or P["beyaz"], sw=3.5)

def raptiye_isaret(x, y, h=60, renk=None):
    rr = h * 0.32; c = renk or P["kirmizi"]
    return (f'<path d="M{f(x)},{f(y)} L{f(x-rr*0.8)},{f(y-h+rr*1.2)} A{f(rr)},{f(rr)} 0 1 1 {f(x+rr*0.8)},{f(y-h+rr*1.2)} Z" fill="{c}" {kontur(2.5)}/>'
            + circle(x, y - h + rr, rr * 0.4, P["beyaz"], sw=0))

# --- Tarihî haritalar: bugünkü sınırlar çizilmez ---------------------------------------------------
_kara = None
def _sh(g):
    from shapely.geometry import shape
    return shape(g).buffer(0)
def tum_kara():
    """Bütün ülkelerin birleşimi: yalnız kıyı çizgisi kalır, siyasi sınır kalmaz."""
    global _kara
    if _kara is None:
        from shapely.ops import unary_union
        _kara = unary_union([_sh(g).buffer(0.004) for g in ulkeler().values()])
    return _kara
def _geo(s):
    from shapely.geometry import mapping
    if s.geom_type == "GeometryCollection":
        from shapely.ops import unary_union
        s = unary_union([p for p in s.geoms if p.geom_type in ("Polygon", "MultiPolygon")])
    return mapping(s)
def bolge(noktalar, yumusat=0.35, cikar=()):
    """Elle verilmiş (boylam, enlem) çokgeni: köşeleri yumuşatılır, kıyıda kesilir. cikar: dışarıda kalacak ülkeler."""
    from shapely.geometry import Polygon
    b = Polygon(noktalar).buffer(yumusat).buffer(-2 * yumusat).buffer(yumusat).intersection(tum_kara())
    for u in cikar: b = b.difference(_sh(ulkeler()[u]).buffer(0.03))
    return b
def il_bolgesi(adlar, yumusat=0.3):
    """İl birleşiminden yaklaşık tarihî bölge: bugünkü il sınırı okunmayacak kadar yumuşatılır."""
    from shapely.ops import unary_union
    return unary_union([_sh(iller()[a]) for a in adlar]).buffer(yumusat).buffer(-2 * yumusat).buffer(1.05 * yumusat).intersection(tum_kara())
ANADOLU = [(25.6, 40.12), (26.35, 40.17), (26.75, 40.45), (27.6, 40.62), (28.85, 40.75), (29.08, 41.05), (29.2, 41.4), (31, 41.8), (33.5, 42.4), (35.3, 42.4), (38, 41.4), (41.5, 41.8),
           (43.0, 41.0), (43.9, 39.6), (43.4, 38.2), (42.2, 37.3), (39.5, 36.9), (37.2, 36.7), (36.3, 36.0), (35.4, 35.9), (33, 35.7), (30, 35.8), (27.9, 36.3), (27.0, 36.8), (26.2, 38.1), (25.9, 39.2)]
def anadolu(): return bolge(ANADOLU, 0.12, cikar=("Greece",))
GOLLER = [(42.95, 38.65, 0.62, 0.32), (33.4, 38.75, 0.22, 0.42)]          # Van Gölü, Tuz Gölü (yaklaşık)
def tarihi(s, x, y, w, h, bb, bolgeler=(), kid="th", sw=1.4):
    """Sınırsız tarihî harita; bolgeler = [(shapely alanı, renk)]. Proj döndürür."""
    from shapely.geometry import box
    pr = Proj(bb, x, y, w, h, pay=0.0); kutu = box(bb[0] - 45, max(bb[1] - 30, -85), bb[2] + 45, min(bb[3] + 30, 85))
    g = [rect(x, y, w, h, A["deniz"], sw=0), sekil(_geo(tum_kara().intersection(kutu)), pr, A["kara"], sw=sw)]
    for b, renk in bolgeler: g.append(sekil(_geo(b), pr, renk, sinir="#8A7B62", sw=sw))
    if pr.s > 40:
        for lo, la, a, b_ in GOLLER: X, Y = pr(lo, la); g.append(f'<ellipse cx="{f(X)}" cy="{f(Y)}" rx="{f(a*pr.k*pr.s/2)}" ry="{f(b_*pr.s/2)}" fill="{A["deniz"]}" stroke="{A["sinir"]}" stroke-width="1.2"/>')
    s.ekle(kirp(f"{kid}{x}{y}", x, y, w, h, "\n".join(g)), cerceve(x, y, w, h, renk=P["koyu_gri"], sw=3))
    return pr
