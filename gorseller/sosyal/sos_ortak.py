"""Sosyal Bilgiler görselleri için ortak yardımcılar (karma yol: kütüphane parçası + kod)."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/vektor_cizim")
from vektorkit import Sahne, P
from vektorkit.kutuphane import parca as _parca_gomulu, dizin, boyut, KUT
import re as _re
def parca(ad, x, y, yukseklik=None, genislik=None, capa="alt", ayna=False, aci=0, opak=1):
    """Kütüphane parçası. PNG için gömülü çizilir; SVG'ye kaydet() içinde kütüphane dosyasına göreli bağlantı olarak yazılır (alan tasarrufu)."""
    k = D[ad] if "D" in globals() else dizin()[ad]
    o = f'<!--PRC {k["dosya"]} {k["w"]} {k["h"]}-->' + _parca_gomulu(ad, x, y, yukseklik, genislik, capa, ayna, aci, opak) + "<!--/PRC-->"
    if ad in _GIZLE:  # dönem dışı ayrıntıyı gizle (kale: günümüz bayrağı; otağ: tepedeki hilal) — 17.12
        _n[0] += 1; cid = f"gz{_n[0]}"; W_, H_ = float(k["w"]), float(k["h"]); x0, y0, x1, y1 = _GIZLE[ad]
        d = f"M0,0 H{W_} V{H_} H0 Z M{x0*W_:.0f},{y0*H_:.0f} V{y1*H_:.0f} H{x1*W_:.0f} V{y0*H_:.0f} Z"
        cp = f'<clipPath id="{cid}"><path d="{d}" clip-rule="evenodd"/></clipPath>'
        m = _re.match(r'(<!--PRC [^>]*-->)(<g transform="([^"]*)" opacity="[^"]*">)(.*)(</g><!--/PRC-->)$', o, _re.S)
        o = cp + m.group(1) + m.group(2) + f'<g clip-path="url(#{cid})">' + m.group(4) + "</g>" + m.group(5)
        _KLIP[m.group(3)] = cid
    return o
_KLIP = {}
_GIZLE = {"kale_surlari": (0.74, 0.0, 1.0, 0.23), "sultan_cadiri": (0.42, 0.0, 0.58, 0.12)}
_PRC = _re.compile(r'<!--PRC (\S+) (\S+) (\S+)--><g transform="([^"]*)" opacity="([^"]*)">.*?<!--/PRC-->', _re.S)
from vektorkit.core import rect, circle, ellipse, path, line, poly, f, kontur
from vektorkit.parcalar import zemin_seridi, cerceve, kirp, ic_kutu
from vektorkit.nesne import mantar_pano, raptiye
D = dizin()
# Gemini parçaları (17.12): ortak kütüphaneye dosya eklenemediği için GitHub'daki ortaokul_sosyal/gorsel_parcalar/ klasöründen okunur
GM = os.environ.get("GM_PARCA", "/tmp/site-sorulari/ortaokul_sosyal/gorsel_parcalar")
for _a, _w, _h in [("gm_kece_otag",487,417),("gm_selcuklu_cami",532,539),("gm_telefonlu_cocuk",228,521),("gm_kizgin_isaret",343,510),("gm_kaldirimda_iki",545,520),("gm_toplanti_masasi",560,412),("gm_cift_kanat_ucak",560,288),("gm_cikarma_gemisi",560,229),("gm_yanmis_orman",560,460),("gm_okul_rampa",560,500),("gm_luster_tabak",498,497),("gm_kumbet",390,520),("gm_kadirga",520,392),("gm_atli_sipahi",422,520),("gm_nizamicedit_askeri",208,520),("gm_sadaka_tasi",302,520),("gm_karagoz_hacivat",449,520)]:
    D[_a] = {"ad": _a, "dosya": os.path.join(GM, _a + ".svg"), "w": _w, "h": _h, "tur": "parca"}
_n = [0]
def oran(ad): return D[ad]["w"] / D[ad]["h"]

def panel(s, x, y, w, h, icerik, arka=None, kenar=None):
    """Kırpılmış panel: arka plan levhası panele yayılır, icerik = panel koordinatlı SVG listesi (0..w, 0..h)."""
    _n[0] += 1
    g = []
    if arka:
        # 16:9 levhayı paneli dolduracak biçimde ölçekle
        sc = max(w / D[arka]["w"], h / D[arka]["h"])
        g.append(parca(arka, w / 2, h, genislik=D[arka]["w"] * sc))
    g += icerik
    ic = f'<g transform="translate({f(x)},{f(y)})">' + "\n".join(g) + "</g>"
    s.ekle(kirp(f"p{_n[0]}_{id(s)%9999}", x, y, w, h, ic), cerceve(x, y, w, h, renk=kenar, sw=3))

def bos_kutu(x, y, w, h, renk=None, rx=14):
    """Etiket yazılacak boş kutu (içi beyaz)."""
    return rect(x, y, w, h, P["beyaz"], rx=rx, sw=3, extra=f'style="stroke:{renk or P["kontur"]}"')

def renkli_kutu(x, y, w, h, dolgu, rx=14, sw=3):
    return rect(x, y, w, h, dolgu, rx=rx, sw=sw)

def ok(x1, y1, x2, y2, renk=None, k=6, uc=22):
    r = renk or P["koyu_gri"]
    a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - uc * math.cos(a), y2 - uc * math.sin(a)
    p1 = (bx + uc * 0.55 * math.sin(a), by - uc * 0.55 * math.cos(a))
    p2 = (bx - uc * 0.55 * math.sin(a), by + uc * 0.55 * math.cos(a))
    return (f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(bx)}" y2="{f(by)}" stroke="{r}" stroke-width="{k}" stroke-linecap="round"/>'
            f'<polygon points="{f(x2)},{f(y2)} {f(p1[0])},{f(p1[1])} {f(p2[0])},{f(p2[1])}" fill="{r}"/>')

def kesik(x1, y1, x2, y2, renk=None, k=4):
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{renk or P["gri"]}" stroke-width="{k}" stroke-dasharray="14 10" stroke-linecap="round"/>'

def balon(x, y, w, h, kuyruk_x, kuyruk_y, dolgu=None):
    """Boş konuşma balonu (yazı sonra eklenir). (x,y) sol üst; kuyruk ucu (kuyruk_x,kuyruk_y)."""
    d = dolgu or P["beyaz"]
    cx = min(max(kuyruk_x, x + 50), x + w - 50)
    taban = y + h if kuyruk_y > y + h else y
    return (rect(x, y, w, h, d, rx=min(36, h / 3), sw=3) +
            f'<polygon points="{f(cx-22)},{f(taban)} {f(cx+22)},{f(taban)} {f(kuyruk_x)},{f(kuyruk_y)}" fill="{d}" {kontur()}/>' +
            rect(cx - 20, taban - (4 if taban == y + h else -1), 40, 6, d, sw=0))

def kisi(ad, x, y, h, ayna=False):
    return parca(ad, x, y, yukseklik=h, ayna=ayna)

def daire_ikon(cx, cy, r, ad, dolgu=None, olcek=0.62):
    """Renkli daire içinde kütüphane parçası (ikon)."""
    hh = r * 2 * olcek
    w0 = hh * oran(ad)
    if w0 > r * 2 * olcek * 1.15: hh = r * 2 * olcek * 1.15 / oran(ad)
    return circle(cx, cy, r, dolgu or P["acik_sari"], sw=3) + parca(ad, cx, cy, yukseklik=hh, capa="merkez")

def kaydet(s, klasor, kod):
    yol = os.path.join(klasor, kod); s.kaydet(yol)
    t = open(yol + ".svg", encoding="utf-8").read()
    def bag(m):
        rel = os.path.relpath(os.path.realpath(os.path.join(KUT, m.group(1))), os.path.realpath(klasor))
        im = f'<image xlink:href="{rel}" href="{rel}" width="{m.group(2)}" height="{m.group(3)}"/>'
        if m.group(4) in _KLIP: im = f'<g clip-path="url(#{_KLIP[m.group(4)]})">{im}</g>'
        return f'<g transform="{m.group(4)}" opacity="{m.group(5)}">{im}</g>'
    t = _PRC.sub(bag, t)
    if "xlink:href" in t and "xmlns:xlink" not in t[:600]: t = t.replace("<svg ", '<svg xmlns:xlink="http://www.w3.org/1999/xlink" ', 1)
    open(yol + ".svg", "w", encoding="utf-8").write(t)
    print("✓", kod)

def dizi_sahne(s, arka, ogeler, y=880, bant=True, H=900, W=1600, ek=()):
    """Tek panel sahne. ogeler: (ad, x, h[, ayna]) kişi/nesne; ek: hazır SVG parçaları (arka planın üstüne, kişilerin altına)."""
    ic = list(ek)
    for o in ogeler:
        ad, x, h = o[0], o[1], o[2]; ay = o[3] if len(o) > 3 else False
        yy = o[4] if len(o) > 4 else y
        ic.append(parca(ad, x, yy, yukseklik=h, ayna=ay))
    panel(s, 0, 0, W, H, ic, arka=arka)
    if bant:
        for o in ogeler:
            if not o[0].startswith(("ali", "zeynep", "emre", "elif", "can_", "defne", "ece", "kerem", "ayse", "yusuf", "anne", "baba", "nine", "dede", "ogrt", "doktor", "esnaf", "ciftci", "isci", "itfaiye", "bilimci")): continue
            s.etiket_bandi(o[1] - 85, H + 10, 170, 80)

def izgara4(s, paneller, W=1600, pw=770, ph=520, bant=90, numara=True):
    """2x2 panel. paneller: [(arka, [svg...])] panel koordinatlı (0..pw,0..ph)."""
    poz = [(20, 20), (810, 20), (20, 40 + ph + bant), (810, 40 + ph + bant)]
    for (x, y), (ap, ic) in zip(poz, paneller):
        panel(s, x, y, pw, ph, ic, arka=ap)
        if numara: s.ekle(circle(x + 45, y + 45, 30, P["beyaz"], sw=3))
        s.etiket_bandi(x, y + ph + 5, pw, bant - 10)

def k(ad, x, y, h, ayna=False):
    return parca(ad, x, y, yukseklik=h, ayna=ayna)

def kutu_ikon(x, y, w, h, ad, dolgu, ikon_h=None):
    """Renkli kutu + ortasında parça (akış şemaları için)."""
    ih = ikon_h or h * 0.62
    if ih * oran(ad) > w * 0.8: ih = w * 0.8 / oran(ad)
    return rect(x, y, w, h, dolgu, rx=20, sw=3) + parca(ad, x + w / 2, y + h / 2 - h * 0.08, yukseklik=ih, capa="merkez")

def piktogram(s, x0, y0, satirlar, r=34, adim=86, renk=None):
    """Resimli grafik: her satır (ikon_adı, adet); adet kadar baş simgesi (yarım = 0.5)."""
    for i, (ad, n) in enumerate(satirlar):
        y = y0 + i * 170
        s.ekle(daire_ikon(x0, y, 62, ad, P["beyaz"], olcek=0.7), line(x0 + 90, y - 75, x0 + 90, y + 75, sw=3, color=P["gri"]))
        for j in range(int(math.ceil(n))):
            cx = x0 + 160 + j * adim
            g = circle(cx, y - 14, r * 0.55, renk or P["turuncu"], sw=2.5) + path(f"M{cx-r},{y+40} Q{cx-r},{y+8} {cx},{y+8} Q{cx+r},{y+8} {cx+r},{y+40} Z", renk or P["turuncu"], sw=2.5)
            if n - j == 0.5:
                g = kirp(f"yar{i}{j}", cx - r - 4, y - 60, r + 4, 110, g)
            s.ekle(g)

def tik(xx, ym, r=1.0, renk=None):
    return f'<path d="M{xx-50*r},{ym} L{xx-12*r},{ym+40*r} L{xx+55*r},{ym-45*r}" fill="none" stroke="{renk or P["koyu_yesil"]}" stroke-width="{18*r}" stroke-linecap="round" stroke-linejoin="round"/>'
def carpi(xx, ym, r=1.0, renk=None):
    c = renk or P["kirmizi"]; a = 40 * r
    return (f'<path d="M{xx-a},{ym-a} L{xx+a},{ym+a} M{xx+a},{ym-a} L{xx-a},{ym+a}" stroke="{c}" stroke-width="{16*r}" stroke-linecap="round"/>')

def tablo_ikonlu(s, x0, y0, satir_kisi, sutun_ikon, hucre, cw=300, rh=230, kw=300):
    """Satır başında kişi, sütun başında ikon; hucre[i][j] in {'v','x',None}."""
    s.ekle(rect(x0 + kw, y0, cw * len(sutun_ikon), rh, "#FFF6E8", sw=3))
    for j, ad in enumerate(sutun_ikon):
        s.ekle(daire_ikon(x0 + kw + cw * j + cw / 2, y0 + rh / 2, min(cw, rh) * 0.38, ad, P["beyaz"]))
    for i, ad in enumerate(satir_kisi):
        yy = y0 + rh * (i + 1)
        s.ekle(rect(x0, yy, kw, rh, P["acik_gri"], sw=3), parca(ad, x0 + kw / 2, yy + rh - 10, yukseklik=rh - 25))
        for j in range(len(sutun_ikon)):
            s.ekle(rect(x0 + kw + cw * j, yy, cw, rh, P["beyaz"], sw=3))
            v = hucre[i][j]; xx, ym = x0 + kw + cw * j + cw / 2, yy + rh / 2
            if v == "v": s.ekle(tik(xx, ym))
            elif v == "x": s.ekle(carpi(xx, ym))

def masa_on(x, y, w, renk=None):
    """Önden görünen masa, üst yüzey y."""
    return rect(x, y, w, 24, renk or P["ahsap"], rx=6) + rect(x + 20, y + 24, 18, 160, P["kahve"]) + rect(x + w - 38, y + 24, 18, 160, P["kahve"])

def oy_sandigi(x, y, s=1):
    """Şeffaf oy sandığı (kodla), taban ortası (x, y)."""
    o = rect(x - 90 * s, y - 150 * s, 180 * s, 150 * s, "#DCEFF7", sw=3, extra='fill-opacity="0.85"') + rect(x - 40 * s, y - 156 * s, 80 * s, 10 * s, P["koyu_gri"], sw=2)
    for i in range(3): o += rect(x - 60 * s + i * 35 * s, y - 60 * s - i * 8 * s, 50 * s, 34 * s, P["beyaz"], sw=2, extra=f'transform="rotate({-12 + i * 10} {x} {y})"')
    return o + rect(x - 30 * s, y - 210 * s, 60 * s, 40 * s, P["beyaz"], sw=2)

def cerceve_foto(x, y, w, h, ic, kenar="#B98E5A"):
    return rect(x - 14, y - 14, w + 28, h + 28, kenar, rx=6, sw=3) + rect(x, y, w, h, "#F4EFE6", sw=2) + ic

def rozet(x, y, r=18):
    return circle(x, y, r, P["kirmizi"], sw=3) + circle(x, y, r * 0.45, P["sari"], sw=2)

def turk_bayragi(x, y, w, direk=True):
    """Türk bayrağı (2849 s. Kanun oranları: ay dış daire merkezi G/2, iç daire 0,0625G kaydırılmış, yıldız merkezi ≈0,729G): sol üst (x, y), genişlik w."""
    import math
    h = w * 2 / 3; G = h; cy = y + h / 2; K_ = "#E30A17"
    cx1, r1, cx2, r2 = x + 0.5 * G, 0.25 * G, x + 0.5625 * G, 0.2 * G
    sx, sr = x + 0.7292 * G, 0.125 * G
    yildiz = " ".join(f"{f(sx + rr * math.cos(math.radians(180 + i * 36)))},{f(cy + rr * math.sin(math.radians(180 + i * 36)))}"
                      for i, rr in ((i, sr if i % 2 == 0 else sr * 0.382) for i in range(10)))
    o = ""
    if direk: o += rect(x - 14, y - 10, 12, h * 3.2, P["gri"], rx=4, sw=2)
    o += rect(x, y, w, h, K_, sw=2.5)
    o += f'<circle cx="{f(cx1)}" cy="{f(cy)}" r="{f(r1)}" fill="#FFFFFF"/><circle cx="{f(cx2)}" cy="{f(cy)}" r="{f(r2)}" fill="{K_}"/>'
    return o + f'<polygon points="{yildiz}" fill="#FFFFFF"/>'

def cicek_buketi(x, y, s=1):
    o = "".join(line(x, y, x + dx * s, y - 90 * s, sw=3, color=P["koyu_yesil"]) for dx in (-25, 0, 25))
    for dx, c in ((-25, P["kirmizi"]), (0, P["sari"]), (25, P["kirmizi"])): o += circle(x + dx * s, y - 100 * s, 18 * s, c, sw=2)
    return o

def tv(x, y, w, h, ic=""):
    return rect(x, y, w, h, P["kontur"], rx=10, sw=3) + rect(x + 14, y + 14, w - 28, h - 28, "#8FD18A", sw=0) + ic + rect(x + w / 2 - 40, y + h, 80, 30, P["koyu_gri"], sw=2)

def cop_torbalari(x, y, n=3, s=1):
    o = ""
    for i in range(n):
        xx = x + i * 70 * s; o += path(f"M{xx-40*s},{y} Q{xx-55*s},{y-90*s} {xx-15*s},{y-105*s} L{xx+15*s},{y-105*s} Q{xx+55*s},{y-90*s} {xx+40*s},{y} Z", [P["koyu_gri"], "#4E5A66", "#3F4852"][i % 3], sw=2.5)
    return o
def cop_kutusu(x, y, renk, s=1):
    return rect(x - 45 * s, y - 130 * s, 90 * s, 130 * s, renk, rx=6, sw=3) + rect(x - 52 * s, y - 145 * s, 104 * s, 20 * s, renk, rx=4, sw=3) + rect(x - 20 * s, y - 90 * s, 40 * s, 40 * s, P["beyaz"], rx=20, sw=2)
def toplanti_masasi(x, y, w):
    return rect(x, y, w, 26, P["ahsap"], rx=6, sw=3) + rect(x + 20, y + 26, 20, 200, P["kahve"], sw=2) + rect(x + w - 40, y + 26, 20, 200, P["kahve"], sw=2)
def cetele(x, y, n, h=70):
    o = ""
    for g in range(n // 5):
        for i in range(4): o += line(x + g * 110 + i * 18, y, x + g * 110 + i * 18, y + h, sw=6)
        o += line(x + g * 110 - 10, y + h * 0.8, x + g * 110 + 66, y + h * 0.2, sw=6)
    for i in range(n % 5): o += line(x + (n // 5) * 110 + i * 18, y, x + (n // 5) * 110 + i * 18, y + h, sw=6)
    return o
def gurultu(x, y, s=1):
    return "".join(f'<path d="M{x+i*25*s},{y-40*s-i*10*s} Q{x+20*s+i*25*s},{y} {x+i*25*s},{y+40*s+i*10*s}" fill="none" stroke="{P["kirmizi"]}" stroke-width="{6*s}" stroke-linecap="round"/>' for i in range(3))
