"""Doğal Yeryüzü (Natural Earth) kıyı ve sınır verisinden atlas tarzı harita çizimi."""
import pickle, lzma, os, math, random
from shapely.geometry import box, Point, Polygon, LineString
from shapely.ops import unary_union
import motor
_D = {}
def _v(n):
    if not _D: _D.update(pickle.loads(lzma.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "harita_veri.xz")).read()))
    return _D[n]
YER = dict(İstanbul=(28.98,41.02),Ankara=(32.86,39.93),İzmir=(27.14,38.42),Erzurum=(41.27,39.9),Sivas=(37.02,39.75),Samsun=(36.33,41.29),Amasya=(35.83,40.65),Havza=(35.66,40.97),Trabzon=(39.72,41.0),Konya=(32.48,37.87),Antalya=(30.7,36.89),Adana=(35.32,37.0),Mersin=(34.64,36.8),Maraş=(36.93,37.58),Antep=(37.38,37.07),Urfa=(38.79,37.16),Bursa=(29.06,40.19),Edirne=(26.56,41.68),Çanakkale=(26.41,40.15),Balıkesir=(27.89,39.65),Eskişehir=(30.52,39.78),Kütahya=(29.98,39.42),Afyon=(30.54,38.76),Uşak=(29.41,38.68),Aydın=(27.85,37.84),Denizli=(29.09,37.78),Manisa=(27.43,38.61),Alaşehir=(28.52,38.35),Nazilli=(28.32,37.91),Kars=(43.1,40.6),Ardahan=(42.7,41.11),Batum=(41.64,41.65),Diyarbakır=(40.23,37.91),Musul=(43.13,36.34),Kerkük=(44.39,35.47),Halep=(37.16,36.2),Şam=(36.3,33.51),Bağdat=(44.36,33.31),Kastamonu=(33.78,41.38),Bolu=(31.6,40.74),Düzce=(31.16,40.84),İzmit=(29.94,40.77),Yozgat=(34.81,39.82),Kayseri=(35.49,38.73),Zonguldak=(31.79,41.45),İnebolu=(33.76,41.97),Selanik=(22.94,40.64),Manastır=(21.33,41.03),Sofya=(23.32,42.7),Gümrü=(43.85,40.79),Van=(43.38,38.5),Malatya=(38.31,38.35),Elazığ=(39.22,38.67),Erzincan=(39.49,39.75),Tokat=(36.55,40.31),Giresun=(38.39,40.91),Rize=(40.52,41.02),Sinop=(35.15,42.03),Muğla=(28.36,37.21),Isparta=(30.55,37.76),Biga=(27.24,40.23),Bandırma=(27.97,40.35),Tekirdağ=(27.51,40.98),Kırklareli=(27.22,41.73),Gelibolu=(26.67,40.41),Adapazarı=(30.4,40.77),Zile=(35.89,40.3),Viranşehir=(39.76,37.23),Ayvalık=(26.69,39.31),Merzifon=(35.46,40.87),Sakarya=(31.9,39.45),İnönü=(30.14,39.81),Dumlupınar=(29.99,38.85),Çorum=(34.95,40.55),Bilecik=(29.98,40.14),Lüleburgaz=(27.36,41.4),Iğdır=(44.04,39.92),Sarıkamış=(42.6,40.33),Osmaniye=(36.25,37.07),Hatay=(36.16,36.2),Batı=(28,39))
def harita(kutu, W=920, dolgu=None, bolge=(), nokta=(), ok=(), yol=(), yazi=(), simge=(), tema="acik", sinir=False, pusula="sag", goster=(), bugun=False):
    """kutu: (batı, güney, doğu, kuzey). dolgu: {ülke kodu: renk}. bolge: (şekil|[(b,e)…], renk[, opaklık]).
    bugun: günümüz sınırları (yoksa 1914 dolayı). nokta: (yer|(b,e), ad, no, renk, yazı yönü sag/sol/ust/alt[, simge]); ok: ((yer…), renk[, kalınlık, eğim]); yol: ([yer…], renk, kesik)"""
    x0, y0, x1, y1 = kutu; ym = math.cos(math.radians((y0 + y1) / 2)); H = W * (y1 - y0) / ((x1 - x0) * ym)
    X = lambda b: (b - x0) / (x1 - x0) * W; Y = lambda e: H - (e - y0) / (y1 - y0) * H
    def g(a): return YER[a] if isinstance(a, str) else a
    B = box(x0 - .5, y0 - .5, x1 + .5, y1 + .5); buyuk = (x1 - x0) > 28
    tut = 0.6 * (x1 - x0) / W
    def yolu(s, t=tut):
        s = s.intersection(B).simplify(t); o = ""
        for q in getattr(s, "geoms", [s]):
            if q.geom_type != "Polygon": continue
            for r in [q.exterior, *q.interiors]: o += "M" + "L".join(f"{X(a):.1f} {Y(b):.1f}" for a, b in r.coords) + "Z"
        return o
    T = dict(acik=("#cfe6f2", "#f7f0dc", "#8aa7b5"), eski=("#d5d3b6", "#efdfb4", "#7d6a45"), yesil=("#c3dfee", "#e4edd0", "#7f9a86"), kum=("#d7e8ec", "#f3e3c3", "#a38c63"), mavi=("#a9cde4", "#fbf8ee", "#5d87a3"), gri=("#dde6ea", "#f3f1ec", "#8a949a"), koyu=("#27435a", "#5c7f7a", "#9fc0c0"), tebesir=("none", "none", "#f5f3ea"))[tema]
    k = _v("kara50" if buyuk else "kara10"); k = k if hasattr(k, "geom_type") else unary_union(list(k.values()) if isinstance(k, dict) else list(k)); k = k.intersection(B)
    dv = _v("bugun10" if bugun else "devlet50" if buyuk else "devlet10"); u = f"h{random.randrange(10**8)}"
    o = f'<svg viewBox="0 0 {W} {H:.0f}" style="display:block;width:100%;border:2px solid #0003;border-radius:4px" font-family="Nunito" font-weight="700"><defs><clipPath id="{u}c"><path d="{yolu(k)}"/></clipPath></defs><rect width="{W}" height="{H:.0f}" fill="{T[0]}"/>'
    if tema != "tebesir":
        for w_, op in ((22, .25), (11, .35)): o += f'<path d="{yolu(k)}" fill="none" stroke="#fff" stroke-width="{w_}" opacity="{op}" stroke-linejoin="round"/>'
    o += f'<path d="{yolu(k)}" fill="{T[1]}" stroke="{T[2]}" stroke-width="{2 if tema!="tebesir" else 4}"/><g clip-path="url(#{u}c)">'
    for c, r in (dolgu or {}).items():
        if c in dv: o += f'<path d="{yolu(dv[c])}" fill="{r}"/>'
    for b in bolge:
        s, r, *q = b; s = s if hasattr(s, "geom_type") else Polygon([g(z) for z in s])
        if r[0] == "/":  # taralı bölge
            r = r[1:]; t = f"{u}t{r[1:]}"
            o += f'<pattern id="{t}" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M4 0V16" stroke="{r}" stroke-width="6" opacity=".8"/></pattern><path d="{yolu(s, tut/2)}" fill="url(#{t})" stroke="{r}" stroke-width="3"/>'; continue
        o += f'<path d="{yolu(s, tut/2)}" fill="{r}" fill-opacity="{q[0] if q else .75}" stroke="{r}" stroke-width="2"/>'
    if sinir:
        for c, s in dv.items():
            if sinir is True or c in sinir:
                if s.intersects(B): o += f'<path d="{yolu(s)}" fill="none" stroke="{T[2]}" stroke-width="2.2" stroke-dasharray="{"" if buyuk else "9 5"}"/>'
    o += "</g>"
    for a in yol:
        P, r, *q = a; P = [g(z) for z in P]; o += f'<path d="M' + "L".join(f"{X(b):.1f} {Y(e):.1f}" for b, e in P) + f'" fill="none" stroke="{r}" stroke-width="{q[1] if len(q)>1 else 6}" stroke-linejoin="round" stroke-linecap="round" {"stroke-dasharray=%s" % chr(34)+(q[0] if isinstance(q[0], str) else "16 12")+chr(34) if q and q[0] else ""}/>'
    for a in ok:
        (p, q), r, *z = a; kal = z[0] if z else 9; eg = z[1] if len(z) > 1 else .16; kes = z[2] if len(z) > 2 else ""; ucsuz = len(z) > 3
        (a1, b1), (a2, b2) = g(p), g(q); xa, ya, xb, yb = X(a1), Y(b1), X(a2), Y(b2); L = math.hypot(xb - xa, yb - ya) or 1
        cx, cy = (xa + xb) / 2 + (yb - ya) * eg, (ya + yb) / 2 - (xb - xa) * eg; an = math.atan2(yb - cy, xb - cx); h = kal * 2.7; ex, ey = xb - math.cos(an) * h * .8, yb - math.sin(an) * h * .8
        o += f'<path d="M{xa:.1f} {ya:.1f}Q{cx:.1f} {cy:.1f} {(xb if ucsuz else ex):.1f} {(yb if ucsuz else ey):.1f}" fill="none" stroke="{r}" stroke-width="{kal}" stroke-linecap="{"butt" if kes else "round"}" {f"stroke-dasharray={chr(34)}{kes}{chr(34)}" if kes else ""}/>'
        if not ucsuz: o += f'<path d="M{xb:.1f} {yb:.1f}L{xb-math.cos(an-.45)*h:.1f} {yb-math.sin(an-.45)*h:.1f}L{xb-math.cos(an+.45)*h:.1f} {yb-math.sin(an+.45)*h:.1f}Z" fill="{r}"/>'
    hal = "#fffdf6" if tema not in ("koyu", "tebesir") else "#1d3344" if tema == "koyu" else "#2d5a48"; yz = "#24211d" if tema not in ("koyu", "tebesir") else "#fff"
    def yaz(x, y, t, an="start", b=29, r=None, ek=""): return "".join(f'<text x="{x:.1f}" y="{y+i*b*1.05:.1f}" text-anchor="{an}" font-size="{b}" fill="{r or yz}" stroke="{hal}" stroke-width="6" paint-order="stroke" stroke-linejoin="round" {ek}>{s}</text>' for i, s in enumerate(t.split("\n")))
    for s in simge:
        ad, y_, b = s[:3]; (a, e) = g(y_); o += f'<svg x="{X(a)-b/2:.1f}" y="{Y(e)-b/2:.1f}" width="{b}" height="{b}" overflow="visible">' + motor.ikon(ad).replace("<svg ", '<svg width="100%" height="100%" ', 1) + "</svg>"
    for n in nokta:
        y_, ad, no, r, yon, *z = (*n, *(None, "", "", "#b3221a", "sag")[len(n):]); (a, e) = g(y_); x, y = X(a), Y(e)
        if no == "*": o += f'<path transform="translate({x:.1f} {y:.1f}) scale(1.5)" d="M0-14L4-4 14-4 6 3 9 13 0 7-9 13-6 3-14-4-4-4Z" fill="{r}" stroke="#fff" stroke-width="1.5"/>'; R = 20
        elif no != "": o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="22" fill="{r}" stroke="#fff" stroke-width="3"/><text x="{x:.1f}" y="{y+10:.1f}" text-anchor="middle" font-size="28" fill="{"#24211d" if r in ("#f2c230",) else "#fff"}">{no}</text>'; R = 25
        else: o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{r}" stroke="#fff" stroke-width="2.5"/>'; R = 12
        if ad: o += {"sag": lambda: yaz(x + R + 4, y + 10, ad), "sol": lambda: yaz(x - R - 4, y + 10, ad, "end"), "ust": lambda: yaz(x, y - R - 6, ad, "middle"), "alt": lambda: yaz(x, y + R + 25, ad, "middle")}[yon]()
    for z in yazi:
        y_, t, *q = z; (a, e) = g(y_); o += yaz(X(a), Y(e), t, "middle", q[0] if q else 29, q[1] if len(q) > 1 else None, q[2] if len(q) > 2 else "")
    if pusula:
        px, py = (W - 46 if "sag" in pusula else 46), (62 if "alt" not in pusula else H - 52)
        o += f'<g transform="translate({px} {py})"><circle r="33" fill="#fff" fill-opacity=".85"/><path d="M0-27L8 0 0-5-8 0Z" fill="#b3221a"/><path d="M0 14L8 0 0-5-8 0Z" fill="#777"/><text y="32" text-anchor="middle" font-size="20" fill="#24211d">K</text></g>'
    return o + "</svg>"
def lejant(*L):
    """(renk, metin[, tür: kutu/ok/kesik/no])"""
    o = ""
    for r, t, *z in L:
        z = z[0] if z else "kutu"
        s = {"kutu": f'<i style="width:44px;height:28px;background:{r};border:1px solid #0006;border-radius:3px"></i>', "ok": f'<svg width="62" height="26"><path d="M0 13H42" stroke="{r}" stroke-width="8"/><path d="M62 13L38 1V25Z" fill="{r}"/></svg>', "kesik": f'<svg width="66" height="26"><path d="M0 13H66" stroke="{r}" stroke-width="7" stroke-dasharray="14 9"/></svg>', "tara": f'<i style="width:48px;height:28px;border:2px solid {r};border-radius:3px;background:repeating-linear-gradient(45deg,{r} 0 5px,transparent 5px 11px)"></i>', "ray": '<svg width="66" height="26"><path d="M0 13H66" stroke="#222" stroke-width="8"/><path d="M0 13H66" stroke="#fff" stroke-width="3.5" stroke-dasharray="11 9"/></svg>', "ikon": motor.ikon(r, 40) if r[0] != "#" else "", "no": f'<b class="no" style="background:{r}">{t.split("|")[0]}</b>'}[z]
        o += f'<span style="display:inline-flex;align-items:center;gap:10px">{s}<span>{motor.m(t.split("|")[-1])}</span></span>'
    return f'<div style="display:flex;flex-wrap:wrap;gap:8px 30px;justify-content:center;margin-top:16px">{o}</div>'
# yaklaşık (temsilî) sınırlar
TR = lambda: _v("bugun10")["TUR"]

def ray(P, w=8): return [(P, "#222", "", w), (P, "#fff", "12 10", w * .45)]
def daire(y, km):
    """bir yerin çevresinde km yarıçaplı çember noktaları"""
    b, e = YER[y] if isinstance(y, str) else y
    return [(b + km / 111.32 / math.cos(math.radians(e)) * math.cos(t * math.pi / 36), e + km / 111.32 * math.sin(t * math.pi / 36)) for t in range(73)]
RAY_IA = ["İstanbul", (29.35, 40.82), "İzmit", "Adapazarı", (30.05, 40.35), "Bilecik", "Eskişehir", (31.3, 39.62), (32.15, 39.58), "Ankara"]
BOGAZ = lambda: TR().intersection(LineString([(26.05, 39.95), (26.5, 40.25), (27.0, 40.55), (27.8, 40.68), (28.6, 40.75), (29.0, 41.0), (29.12, 41.3)]).buffer(.42).union(LineString([(28.8, 40.74), (29.75, 40.74)]).buffer(.3)))
TRAKYA = lambda: TR().intersection(Polygon([(25.5, 40.3), (25.5, 42.3), (28.3, 42.3), (28.3, 41), (27, 40.6)])).difference(BOGAZ())
IZMIR = lambda: TR().intersection(Polygon([(26, 39.5), (27.4, 39.45), (28.3, 38.95), (28.5, 38.3), (27.8, 37.85), (26.4, 37.7)]))
