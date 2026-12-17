"""SB.6.2.1 · Ülkemizin, kıtaların ve okyanusların konum özellikleri — görseller (haritalar kodla, yazısız)."""
import sys, os, json, math
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.6.2.1_"
U = ulkeler()
KITA = {}
for ft in json.load(open(os.path.join(V, "ulke50.json")))["features"]:
    KITA.setdefault(ft["properties"]["CONTINENT"], []).append(ft["geometry"])
KR = {"Asia": "#F7C948", "Europe": "#9CC3E6", "Africa": "#E9B07A", "North America": "#B9D99B", "South America": "#A8D5C2",
      "Oceania": "#F2B8B0", "Antarctica": "#F4F4F0", "Seven seas (open ocean)": "#D5D5D0"}
DUNYA = (-170, -60, 190, 84)

def dunya(s, x, y, w, h, renk=lambda k: KR[k], tr=None, bb=DUNYA, antarktika=False, kid="d"):
    pr = Proj(bb, x, y, w, h, pay=0.0); g = [rect(x, y, w, h, A["deniz"], sw=0)]
    for kt, gs in KITA.items():
        if kt == "Antarctica" and not antarktika: continue
        for geo in gs: g.append(sekil(geo, pr, renk(kt), sw=0.8))
    if tr: g.append(sekil(U["Turkey"], pr, tr, sw=1.5))
    s.ekle(kirp(f"{kid}{x}{y}{w}", x, y, w, h, "\n".join(g)), cerceve(x, y, w, h, renk=P["koyu_gri"], sw=3))
    return pr

def enlem_cizgisi(pr, la, lo0, lo1, renk, k=4, kesikli=False):
    x0, y0 = pr(lo0, la); x1, _ = pr(lo1, la); d = ' stroke-dasharray="16 10"' if kesikli else ""
    return f'<path d="M{f(x0)},{f(y0)} L{f(x1)},{f(y0)}" stroke="{renk}" stroke-width="{k}" fill="none"{d}/>'
def boylam_cizgisi(pr, lo, la0, la1, renk, k=4, kesikli=False):
    x0, y0 = pr(lo, la0); _, y1 = pr(lo, la1); d = ' stroke-dasharray="16 10"' if kesikli else ""
    return f'<path d="M{f(x0)},{f(y0)} L{f(x0)},{f(y1)}" stroke="{renk}" stroke-width="{k}" fill="none"{d}/>'

def V01():  # Dünya: kıtalar renkli, kıtalarda ve okyanuslarda boş işaret
    s = Sahne(1600, 900); pr = dunya(s, 20, 20, 1560, 780, antarktika=True, bb=(-170, -75, 190, 84))
    yerler = [(-100, 45), (-60, -12), (15, 50), (20, 5), (90, 50), (135, -25), (-150, 10), (-35, 25), (78, -15), (-130, -30), (0, -68)]
    for lo, la in yerler:
        X, Y = pr(lo, la); s.ekle(isaret(X, Y, 26))
    s.ekle(pusula_gulu(1510, 110, 50)); s.etiket_bandi(20, 815, 1560, 70); kaydet(s, OUT, K + "V01")

def V02():  # Türkiye: paralel-meridyen ağı 36-42 K, 26-45 D; uç noktalara işaret
    s = Sahne(1600, 1000); bb = (24.5, 34.8, 46.0, 43.2)
    pr = turkiye(s, 120, 40, 1420, 820, bb=bb)
    g = ""
    for la in range(36, 43, 2): g += enlem_cizgisi(pr, la, 24.5, 46, P["mavi"], 3, True)
    for lo in (26, 30, 34, 38, 42, 45): g += boylam_cizgisi(pr, lo, 34.8, 43.2, P["kirmizi"], 3, True)
    s.ekle(kirp("ag", 120, 40, 1420, 820, g))
    for la in range(36, 43, 2): _, Y = pr(0, la); s.etiket_bandi(20, Y - 22, 95, 44)
    for lo in (26, 30, 34, 38, 42, 45): X, _ = pr(lo, 0); s.etiket_bandi(X - 45, 870, 90, 44)
    for lo, la in [(25.67, 40.17), (44.8, 39.7), (35.0, 42.1), (36.15, 35.82)]:
        X, Y = pr(lo, la); s.ekle(isaret(X, Y, 18, P["sari"]))
    s.ekle(pusula_gulu(1470, 120, 45)); kaydet(s, OUT, K + "V02")

def ortho(lo0, la0, cx, cy, R):
    l0, p0 = math.radians(lo0), math.radians(la0)
    def p(lo, la):
        l, ph = math.radians(lo), math.radians(la)
        cosc = math.sin(p0) * math.sin(ph) + math.cos(p0) * math.cos(ph) * math.cos(l - l0)
        x = math.cos(ph) * math.sin(l - l0); y = math.cos(p0) * math.sin(ph) - math.sin(p0) * math.cos(ph) * math.cos(l - l0)
        if cosc < 0:
            n = math.hypot(x, y) or 1; x, y = x / n, y / n
        return cx + R * x, cy - R * y
    return p

def kure_ciz(cx, cy, R, lo0=25, la0=20, tr=True, cizgi=True, id_="k"):
    p = ortho(lo0, la0, cx, cy, R); g = [circle(cx, cy, R, A["deniz"], sw=0)]
    for kt, gs in KITA.items():
        if kt == "Seven seas (open ocean)": continue
        for geo in gs:
            g.append(f'<path d="{yol(geo, p)}" fill="{A["kara"]}" stroke="{A["sinir"]}" stroke-width="0.8" fill-rule="evenodd"/>')
    if tr: g.append(f'<path d="{yol(U["Turkey"], p)}" fill="{A["vurgu"]}" stroke="{A["sinir"]}" stroke-width="1.5"/>')
    def egri(pts, renk, k):
        return f'<path d="M' + " L".join(f"{f(a)},{f(b)}" for a, b in pts) + f'" stroke="{renk}" stroke-width="{k}" fill="none"/>'
    gor = lambda lo, la: math.sin(math.radians(la0)) * math.sin(math.radians(la)) + math.cos(math.radians(la0)) * math.cos(math.radians(la)) * math.cos(math.radians(lo - lo0)) > 0
    if cizgi:
        for la in (-60, -30, 30, 60):
            g.append(egri([p(lo, la) for lo in range(-180, 181, 3) if gor(lo, la)], "#7FA9C9", 1.5))
        for lo in range(-180, 180, 30):
            g.append(egri([p(lo, la) for la in range(-90, 91, 3) if gor(lo, la)], "#7FA9C9", 1.5))
        g.append(egri([p(lo, 0) for lo in range(-180, 181, 2) if gor(lo, 0)], P["kirmizi"], 5))
        g.append(egri([p(0, la) for la in range(-90, 91, 2) if gor(0, la)], P["mavi"], 5))
    clip = f'<clipPath id="{id_}"><circle cx="{f(cx)}" cy="{f(cy)}" r="{f(R)}"/></clipPath>'
    return f'<defs>{clip}</defs><g clip-path="url(#{id_})">' + "\n".join(g) + "</g>" + f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(R)}" fill="none" stroke="{P["koyu_gri"]}" stroke-width="4"/>'

def V03():  # Küre: Ekvator (kırmızı) ve Başlangıç meridyeni (mavi), Türkiye turuncu
    s = Sahne(1600, 1000); s.ekle(kure_ciz(800, 470, 420))
    s.etiket_bandi(1250, 450, 320, 70); s.etiket_bandi(840, 30, 320, 60)
    s.ekle(ok(1245, 485, 1180, 560, P["koyu_gri"], 4, 18), ok(840, 70, 780, 110, P["koyu_gri"], 4, 18))
    s.etiket_bandi(20, 920, 1560, 70); kaydet(s, OUT, K + "V03")

def V04():  # Avrupa-Asya-Afrika arasında Türkiye (göreceli konum)
    s = Sahne(1600, 1000); bb = (-15, 0, 75, 62)
    kr = lambda k: {"Asia": KR["Asia"], "Europe": KR["Europe"], "Africa": KR["Africa"]}.get(k, A["gri"])
    pr = dunya(s, 20, 20, 1560, 880, renk=kr, tr=A["vurgu"], bb=bb)
    for lo, la in [(10, 52), (60, 45), (18, 18), (20, 35), (35, 43.3), (52, 41.5)]:
        X, Y = pr(lo, la); s.ekle(isaret(X, Y, 26))
    s.ekle(pusula_gulu(1500, 100, 50)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V04")

def V05():  # Yarım küreler: üstte Kuzey/Güney, altta Doğu/Batı ayrımı, Türkiye işaretli
    s = Sahne(1600, 1300)
    for i, tip in enumerate(("kg", "db")):
        y0 = 30 + i * 640
        kr = (lambda k: A["kara"])
        pr = dunya(s, 20, y0, 1560, 560, renk=kr, tr=A["vurgu"], kid=f"h{i}")
        if tip == "kg":
            x0, ye = pr(-170, 0); s.ekle(f'<rect x="20" y="{y0}" width="1560" height="{f(ye-y0)}" fill="{P["mavi"]}" opacity="0.22"/>', f'<path d="M20,{f(ye)} L1580,{f(ye)}" stroke="{P["kirmizi"]}" stroke-width="5"/>')
        else:
            xm, _ = pr(0, 0); s.ekle(f'<rect x="{f(xm)}" y="{y0}" width="{f(1580-xm)}" height="560" fill="{P["yesil"]}" opacity="0.22"/>', boylam_cizgisi(pr, 0, -60, 84, P["mavi"], 5))
        X, Y = pr(35, 39); s.ekle(circle(X, Y, 12, P["kirmizi"], sw=2.5))
        s.etiket_bandi(20, y0 + 570, 760, 55); s.etiket_bandi(820, y0 + 570, 760, 55)
    kaydet(s, OUT, K + "V05")

def V06():  # Koordinat ağı: 5 paralel x 6 meridyen, kesişimlerde 4 boş işaret
    s = Sahne(1600, 1000); x0, y0, w, h = 200, 80, 1250, 740
    s.ekle(rect(x0, y0, w, h, A["deniz"], sw=3))
    xs = [x0 + w * i / 6 for i in range(1, 6)] + [x0 + w / 2]; ys = [y0 + h * j / 6 for j in range(1, 6)]
    for i, X in enumerate(xs[:5]):
        s.ekle(f'<path d="M{f(X)},{y0} L{f(X)},{y0+h}" stroke="{P["kirmizi"] if i == 2 else "#7FA9C9"}" stroke-width="{5 if i == 2 else 3}"/>'); s.etiket_bandi(X - 55, y0 + h + 15, 110, 50)
    for j, Y in enumerate(ys):
        s.ekle(f'<path d="M{x0},{f(Y)} L{x0+w},{f(Y)}" stroke="{P["kirmizi"] if j == 2 else "#7FA9C9"}" stroke-width="{5 if j == 2 else 3}"/>'); s.etiket_bandi(x0 - 160, Y - 25, 145, 50)
    for (i, j), r in zip([(0, 0), (3, 1), (1, 4), (4, 3)], (P["sari"], P["yesil"], P["turuncu"], P["mor"] if "mor" in P else P["pembe"])):
        s.ekle(circle(xs[i], ys[j], 26, r, sw=3.5))
    s.ekle(pusula_gulu(1530, 120, 45)); kaydet(s, OUT, K + "V06")

def V07():  # Altı kıta silüet kartı (Antarktika hariç), her kartta boş bant
    s = Sahne(1600, 1150); kitalar = ["Asia", "Africa", "North America", "South America", "Europe", "Oceania"]
    bbs = {"Asia": (25, -11, 180, 78), "Africa": (-18, -35, 52, 38), "North America": (-170, 7, -10, 84), "South America": (-82, -56, -34, 13),
           "Europe": (-25, 34, 45, 72), "Oceania": (110, -48, 180, 0)}
    for i, kt in enumerate(kitalar):
        x = 30 + (i % 3) * 520; y = 30 + (i // 3) * 560
        s.ekle(rect(x, y, 500, 530, P["beyaz"], rx=18, sw=3))
        pr = Proj(bbs[kt], x + 20, y + 20, 460, 400, pay=0.04)
        g = [sekil(geo, pr, KR[kt], sw=1) for geo in KITA[kt] if not (kt == "Asia" and geo == U["Turkey"])]
        if kt in ("Asia", "Europe"):  # Türkiye: Anadolu Asya kartında, Trakya Avrupa kartında
            cut = [(26.0, 40.0), (26.7, 40.4), (27.5, 40.95), (28.9, 41.0), (29.1, 41.25), (29.2, 42.6)]
            poly = cut + ([(60, 42.6), (60, 30), (20, 30), (20, 40.0)] if kt == "Asia" else [(20, 42.6), (20, 40.0)])
            d = "M" + " L".join(f"{pr(lo, la)[0]:.1f},{pr(lo, la)[1]:.1f}" for lo, la in poly) + " Z"
            g.append(f'<clipPath id="trk{i}"><path d="{d}"/></clipPath><g clip-path="url(#trk{i})">{sekil(U["Turkey"], pr, KR[kt], sw=1)}</g>')
        if kt == "Asia":
            xr, _ = pr(60, 0); g.append(kirp(f"ru{i}", xr, y, x + 500 - xr, 440, sekil(U["Russia"], pr, KR[kt], sw=1)))
        s.ekle(kirp(f"c{i}", x + 10, y + 10, 480, 420, "\n".join(g)), circle(x + 40, y + 40, 24, P["beyaz"], sw=3))
        s.etiket_bandi(x + 40, y + 450, 420, 60)
    kaydet(s, OUT, K + "V07")

def V08():  # Okyanus alanları sütun grafiği (milyon km²): 165, 106, 70, 20, 14
    s = Sahne(1600, 1000); x0, y0, w, h = 200, 80, 1300, 720; deg = [165, 106, 70, 20, 14]
    s.ekle(rect(x0, y0, w, h, P["beyaz"], sw=0))
    for t in range(0, 181, 30):
        Y = y0 + h - h * t / 180; s.ekle(f'<path d="M{x0},{f(Y)} L{x0+w},{f(Y)}" stroke="#DDDDDD" stroke-width="2"/>'); s.etiket_bandi(x0 - 120, Y - 20, 100, 40)
    s.ekle(line(x0, y0 + h, x0 + w, y0 + h, sw=4), line(x0, y0, x0, y0 + h, sw=4))
    renk = ["#2F6FA8", "#4A8CC4", "#6FA8D6", "#9CC3E6", "#C5DDF1"]
    for i, v in enumerate(deg):
        bx = x0 + 60 + i * 250; bh = h * v / 180
        s.ekle(rect(bx, y0 + h - bh, 150, bh, renk[i], sw=3)); s.etiket_bandi(bx - 30, y0 + h + 20, 210, 60)
    kaydet(s, OUT, K + "V08")

def V09():  # Türkiye'yi çevreleyen denizler ve boğazlar: işaretler
    s = Sahne(1600, 1000); bb = (22.0, 33.5, 46.5, 46.8)
    pr = Proj(bb, 20, 20, 1560, 880, pay=0.0); g = [rect(20, 20, 1560, 880, A["deniz"], sw=0)]
    for n, geo in U.items():
        b = bbox_of([geo])
        if b[2] > 15 and b[0] < 55 and b[3] > 28 and b[1] < 50 and n != "Turkey": g.append(sekil(geo, pr, A["gri"], sw=1.2))
    g.append(sekil(U["Turkey"], pr, A["kara"], sw=2.5))
    s.ekle(kirp("dz", 20, 20, 1560, 880, "\n".join(g)), cerceve(20, 20, 1560, 880, renk=P["koyu_gri"], sw=3))
    for lo, la in [(34.5, 43.3), (31.0, 35.0), (25.3, 38.5), (28.0, 40.75), (26.4, 40.2), (29.05, 41.1)]:
        X, Y = pr(lo, la); s.ekle(isaret(X, Y, 26 if la not in (40.2, 41.1) else 20, P["sari"] if la in (40.2, 41.1) else None))
    s.ekle(pusula_gulu(1500, 100, 50)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V09")

def V10():  # Sınıfta küre başında öğretmen ve öğrenciler
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_sinif", [("ali_yan_yukari", 330, 430), ("defne_on_duz", 560, 420), ("ogrt_k_yan_gosteren", 1250, 560, True), ("can_yan_duz", 1450, 420, True)], y=880,
               ek=[rect(760, 640, 360, 30, P["ahsap"], rx=6, sw=3), rect(800, 670, 30, 210, P["ahsap"], sw=3), rect(1050, 670, 30, 210, P["ahsap"], sw=3)])
    s.ekle(parca("dunya_kure", 940, 645, yukseklik=330))
    for x in (330, 560, 1250, 1450): s.etiket_bandi(x - 90, 800, 180, 70)
    kaydet(s, OUT, K + "V10")

def V11():  # İki panel: sol mutlak konum (koordinat çizgileriyle nokta), sağ göreceli konum (komşular ve denizlerle Türkiye)
    s = Sahne(1600, 900); bb = (24.5, 34.8, 46.0, 43.2)
    pr = turkiye(s, 20, 20, 770, 520, bb=bb, cevre=False)
    g = enlem_cizgisi(pr, 39, 24.5, 46, P["kirmizi"], 4) + boylam_cizgisi(pr, 35, 34.8, 43.2, P["kirmizi"], 4)
    s.ekle(kirp("m1", 20, 20, 770, 520, g)); X, Y = pr(35, 39); s.ekle(circle(X, Y, 14, P["sari"], sw=3))
    pr2 = turkiye(s, 810, 20, 770, 520, bb=(19, 30, 50, 46.5), varsayilan=A["vurgu"])
    for lo, la in [(34, 43.4), (32, 34.3), (25.2, 38.2), (24.5, 42.5), (43.5, 33.5), (47.5, 34.5)]:
        X, Y = pr2(lo, la); s.ekle(isaret(X, Y, 18))
    s.ekle(circle(60, 60, 26, P["beyaz"], sw=3), circle(850, 60, 26, P["beyaz"], sw=3))
    s.etiket_bandi(20, 560, 770, 320); s.etiket_bandi(810, 560, 770, 320); kaydet(s, OUT, K + "V11")

def V12():  # Yakınlaştırma: Dünya → Türkiye çevresi → Türkiye → Ankara ili
    s = Sahne(1600, 600); W = 360
    pr1 = dunya(s, 20, 120, W, 300, kid="z1", tr=A["vurgu"], bb=(-170, -60, 190, 84), renk=lambda k: A["kara"])
    pr2 = dunya(s, 420, 120, W, 300, kid="z2", tr=A["vurgu"], bb=(-10, 15, 70, 65), renk=lambda k: A["kara"])
    pr3 = turkiye(s, 820, 120, W, 300, renkler={"Ankara": P["kirmizi"]}, cevre=False)
    I = iller(); pr4 = Proj(bbox_of([I["Ankara"]]), 1220, 120, W, 300, pay=0.06)
    s.ekle(rect(1220, 120, W, 300, A["deniz"], sw=3), sekil(I["Ankara"], pr4, P["kirmizi"], sw=2.5))
    for i in range(3): s.ekle(ok(20 + W + i * 400 + 2, 270, 20 + W + i * 400 + 38, 270, P["koyu_gri"], 5, 16))
    for i in range(4): s.etiket_bandi(20 + i * 400, 440, W, 60)
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for fn in (V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12):
        try: fn(); print("ok", fn.__name__)
        except Exception as e: import traceback; traceback.print_exc(); print("HATA", fn.__name__, e)
