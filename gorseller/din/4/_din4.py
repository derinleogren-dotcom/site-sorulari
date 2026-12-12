"""Din Kültürü 4 · kodla çizilen ortak nesneler (insan figürü yok, yazı yok).
Kullanım: sys.path.insert(0, "/mnt/project-files/gorseller/din/4"); from _din4 import *"""
import sys, os, math, random
sys.path.insert(0, "/mnt/project-files/gorseller/din")
from _ortak import *

def masa(x, zemin, w, h, renk=None):
    """Yandan masa: (x orta, zemin y)."""
    renk = renk or P["ahsap"]; t = h * 0.08
    return (rect(x - w / 2, zemin - h, w, t, renk, rx=4) +
            rect(x - w / 2 + w * 0.06, zemin - h + t, w * 0.05, h - t, P["mantar"]) +
            rect(x + w / 2 - w * 0.11, zemin - h + t, w * 0.05, h - t, P["mantar"]))

def buhar(x, y, h, n=3):
    o = []
    for i in range(n):
        dx = (i - (n - 1) / 2) * h * 0.35
        o.append(path(f"M{f(x+dx)},{f(y)} q{f(h*0.18)},{f(-h*0.25)} 0,{f(-h*0.5)} q{f(-h*0.18)},{f(-h*0.25)} 0,{f(-h*0.5)}",
                      "none", sw=4, extra='style="stroke:#B9C2CC"'))
    return "".join(o)

def kase(x, y, w, dolu=True, renk="#E07A3F", buharli=True):
    """Yandan çorba kâsesi; (x, y) taban ortası."""
    h = w * 0.45; o = []
    if dolu: o.append(ellipse(x, y - h, w / 2 - 4, w * 0.08, renk, sw=2))
    o.append(path(f"M{f(x-w/2)},{f(y-h)} Q{f(x-w/2)},{f(y)} {f(x)},{f(y)} Q{f(x+w/2)},{f(y)} {f(x+w/2)},{f(y-h)} Z", "#FFFFFF"))
    o.append(path(f"M{f(x-w/2+8)},{f(y-h*0.55)} Q{f(x)},{f(y-h*0.35)} {f(x+w/2-8)},{f(y-h*0.55)}", "none", sw=6, extra=f'style="stroke:{DIN["ana"]}"'))
    if dolu and buharli: o.append(buhar(x, y - h - 12, w * 0.5))
    return "".join(o)

def tabak(x, y, w, yemek=None, renk=None):
    """Yandan tabak; yemek: None | 'pilav' | 'salata' | 'kirinti'."""
    o = []
    if yemek == "pilav":
        o.append(path(f"M{f(x-w*0.32)},{f(y-w*0.06)} Q{f(x)},{f(y-w*0.42)} {f(x+w*0.32)},{f(y-w*0.06)} Z", "#FFF6DC"))
        for i in range(7): o.append(circle0(x - w * 0.2 + i * w * 0.066, y - w * 0.12 - (i % 3) * 6, 4, "#E9D8A6"))
    elif yemek == "salata":
        for i, c in enumerate([P["yesil"], P["kirmizi"], P["koyu_yesil"], P["kirmizi"], P["yesil"]]):
            o.append(circle(x - w * 0.24 + i * w * 0.12, y - w * 0.1 - (i % 2) * 10, w * 0.08, c, sw=2))
    elif yemek == "kirinti":
        for i in range(4): o.append(circle0(x - w * 0.15 + i * w * 0.1, y - w * 0.07, 3, "#C9B27C"))
    o.append(ellipse(x, y - w * 0.05, w / 2, w * 0.07, renk or "#FFFFFF"))
    return "".join(o)

def kasik(x, y, L):
    return line(x, y, x + L, y, sw=6, color=P["gri"]) + ellipse(x + L, y, L * 0.16, L * 0.08, P["gri"], sw=2)

def bavul(x, zemin, h, renk=None):
    renk = renk or "#C85C4A"; w = h * 0.72; o = []
    o.append(path(f"M{f(x-w*0.18)},{f(zemin-h)} v{f(-h*0.12)} h{f(w*0.36)} v{f(h*0.12)}", "none", sw=8))
    o.append(rect(x - w / 2, zemin - h, w, h * 0.95, renk, rx=18))
    for k in (0.3, 0.7): o.append(line(x - w / 2 + w * k, zemin - h + 8, x - w / 2 + w * k, zemin - h * 0.1, sw=4))
    o.append(circle(x - w * 0.3, zemin - 8, h * 0.05, P["koyu_gri"], sw=2) + circle(x + w * 0.3, zemin - 8, h * 0.05, P["koyu_gri"], sw=2))
    return "".join(o)

def besik(x, zemin, h, renk=None):
    """Bebek beşiği (kızaklı), içinde katlı battaniye ve emzik/çıngırak; bebek görünmez."""
    renk = renk or P["ahsap"]; w = h * 1.35; o = []
    o.append(path(f"M{f(x-w*0.55)},{f(zemin-12)} Q{f(x)},{f(zemin+18)} {f(x+w*0.55)},{f(zemin-12)}", "none", sw=10, extra=f'style="stroke:{P["kahve"]}"'))
    for dx in (-0.4, 0.4): o.append(line(x + dx * w, zemin - 4, x + dx * w, zemin - h * 0.35, sw=10, color=P["kahve"]))
    o.append(rect(x - w / 2, zemin - h * 0.85, w, h * 0.5, renk, rx=16))
    o.append(path(f"M{f(x-w*0.42)},{f(zemin-h*0.85)} q{f(w*0.42)},{f(-h*0.2)} {f(w*0.84)},0", "#BFDCEF", sw=3))
    for i in range(9): o.append(line(x - w * 0.4 + i * w * 0.1, zemin - h * 0.8, x - w * 0.4 + i * w * 0.1, zemin - h * 0.42, sw=4, color=P["mantar"]))
    o.append(rect(x - w / 2, zemin - h * 0.42, w, h * 0.07, P["mantar"], rx=6))
    o.append(rect(x + w * 0.35, zemin - h * 1.05, w * 0.12, h * 0.3, P["mantar"], rx=8))
    # çıngırak asılı
    o.append(line(x - w * 0.1, zemin - h * 1.25, x - w * 0.1, zemin - h * 1.02, sw=3))
    for i, c in enumerate([P["sari"], P["kirmizi"], P["mavi"]]):
        o.append(circle(x - w * 0.18 + i * w * 0.08, zemin - h * 1.0, h * 0.05, c, sw=2.5))
    return "".join(o)

def ilac_sisesi(x, zemin, h, renk="#C87A3E"):
    w = h * 0.55
    return (rect(x - w / 2, zemin - h * 0.8, w, h * 0.8, renk, rx=10) + rect(x - w * 0.42, zemin - h * 0.62, w * 0.84, h * 0.35, "#FFFFFF", rx=6) +
            line(x - w * 0.25, zemin - h * 0.45, x + w * 0.25, zemin - h * 0.45, sw=5, color=P["kirmizi"]) +
            line(x, zemin - h * 0.57, x, zemin - h * 0.33, sw=5, color=P["kirmizi"]) +
            rect(x - w * 0.32, zemin - h, w * 0.64, h * 0.2, "#FFFFFF", rx=5))

def hap_kutusu(x, zemin, w):
    h = w * 0.45
    return (rect(x - w / 2, zemin - h, w, h, "#FFFFFF", rx=6) + rect(x - w / 2, zemin - h * 0.65, w, h * 0.3, P["acik_mavi"], sw=2) +
            "".join(ellipse(x - w * 0.3 + i * w * 0.2, zemin - h * 0.5, w * 0.06, w * 0.035, "#F6E7A6", sw=1.5) for i in range(4)))

def termometre_el(x, y, L, aci=-20):
    return grup([rect(0, -L * 0.06, L, L * 0.12, "#FFFFFF", rx=L * 0.06), line(L * 0.12, 0, L * 0.6, 0, sw=L * 0.04, color=P["kirmizi"]),
                 circle(L * 0.1, 0, L * 0.08, P["kirmizi"], sw=2)], x, y, rot=aci)

def vazo_cicek(x, zemin, h, renkler=("#E98FA0", "#F7C948", "#D9574F")):
    o = []
    for i, c in enumerate(renkler):
        tx = x + (i - 1) * h * 0.2; ty = zemin - h * (0.9 + 0.08 * (i % 2))
        o.append(line(x, zemin - h * 0.4, tx, ty, sw=5, color=P["koyu_yesil"]))
        for a in range(0, 360, 72):
            px, py = polar(tx, ty, h * 0.07, a); o.append(circle(px, py, h * 0.055, c, sw=2))
        o.append(circle(tx, ty, h * 0.04, P["sari"], sw=2))
    o.append(path(f"M{f(x-h*0.14)},{f(zemin-h*0.45)} Q{f(x-h*0.2)},{f(zemin)} {f(x)},{f(zemin)} Q{f(x+h*0.2)},{f(zemin)} {f(x+h*0.14)},{f(zemin-h*0.45)} Z", P["acik_mavi"]))
    return "".join(o)

def anahtar(x, y, L, renk="#E3B23C", aci=0):
    g = [circle(0, 0, L * 0.22, renk, sw=4), circle(0, 0, L * 0.09, "#FFFFFF", sw=3),
         rect(L * 0.2, -L * 0.05, L * 0.8, L * 0.1, renk, sw=3),
         rect(L * 0.75, L * 0.04, L * 0.08, L * 0.14, renk, sw=3), rect(L * 0.88, L * 0.04, L * 0.08, L * 0.2, renk, sw=3)]
    return grup(g, x, y, rot=aci)

def takvim(x, y, w, isaret=(3, 2), renk=None):
    """Duvar takvimi: üst bant + 5x4 boş gün kareleri; isaret=(sütun, satır) kırmızı daireli gün."""
    renk = renk or DIN["ana"]; h = w * 0.95; o = [rect(x, y, w, h, "#FFFFFF", rx=10), rect(x, y, w, h * 0.2, renk, rx=10)]
    o += [circle(x + w * 0.3, y, 8, P["koyu_gri"], sw=2), circle(x + w * 0.7, y, 8, P["koyu_gri"], sw=2)]
    cw, ch = w * 0.9 / 5, h * 0.72 / 4
    for r in range(4):
        for c in range(5):
            cx, cy = x + w * 0.05 + c * cw, y + h * 0.24 + r * ch
            dolu = (r * 5 + c) < (isaret[1] * 5 + isaret[0])
            o.append(rect(cx + 4, cy + 4, cw - 8, ch - 8, "#E6E8EB" if dolu else "#FFFFFF", rx=4, sw=2))
            if dolu: o.append(line(cx + 10, cy + 10, cx + cw - 10, cy + ch - 10, sw=3, color=P["gri"]))
            if (c, r) == isaret: o.append(ellipse(cx + cw / 2, cy + ch / 2, cw * 0.52, ch * 0.55, "none", sw=6, extra=f'style="stroke:{P["kirmizi"]}"'))
    return "".join(o)

def kapi(x, zemin, h, acik=True, renk=None):
    renk = renk or "#9C6B43"; w = h * 0.45; o = [rect(x - w / 2 - 14, zemin - h - 14, w + 28, h + 14, "#E3D3BA")]
    if acik:
        o.append(rect(x - w / 2, zemin - h, w, h, "#FFF4D6", sw=3))
        o.append(poly([(x - w / 2, zemin - h), (x - w / 2 - w * 0.35, zemin - h * 1.04), (x - w / 2 - w * 0.35, zemin + h * 0.02), (x - w / 2, zemin)], renk))
        o.append(circle(x - w / 2 - w * 0.28, zemin - h * 0.5, 7, P["sari"], sw=2))
    else:
        o.append(rect(x - w / 2, zemin - h, w, h, renk))
        o.append(rect(x - w * 0.35, zemin - h * 0.9, w * 0.7, h * 0.35, "none", sw=3) + rect(x - w * 0.35, zemin - h * 0.47, w * 0.7, h * 0.35, "none", sw=3))
        o.append(circle(x + w * 0.35, zemin - h * 0.5, 8, P["sari"], sw=2))
    return "".join(o)

def ayakkabi(x, zemin, L, renk):
    return path(f"M{f(x)},{f(zemin)} h{f(L)} q{f(L*0.1)},{f(-L*0.35)} {f(-L*0.35)},{f(-L*0.4)} l{f(-L*0.25)},{f(-L*0.1)} v{f(-L*0.15)} h{f(-L*0.4)} Z", renk)

def paspas(x, zemin, w):
    return rect(x - w / 2, zemin - 12, w, 16, "#B5814E", rx=6) + "".join(line(x - w / 2 + 12 + i * 22, zemin - 8, x - w / 2 + 12 + i * 22, zemin, sw=2, color="#7F5630") for i in range(int(w / 22) - 1))

def bulut0(cx, cy, s, renk="#FFFFFF"):
    return "".join(circle(cx + dx * s, cy + dy * s, r * s, renk, sw=0.01) for dx, dy, r in [(-0.5, 0.1, 0.35), (0, -0.1, 0.5), (0.5, 0.1, 0.38), (0, 0.2, 0.4)])

def gokkusagi(cx, cy, r, gen=18):
    o = []
    for i, c in enumerate(["#E5534B", "#F29E4C", "#F7C948", "#6BAA5A", "#4A7FC1", "#8A6BB8"]):
        rr = r - i * gen
        o.append(f'<path d="M{f(cx-rr)},{f(cy)} A{f(rr)},{f(rr)} 0 0 1 {f(cx+rr)},{f(cy)}" fill="none" stroke="{c}" stroke-width="{gen}" opacity="0.85"/>')
    return "".join(o)

def zemin(w, y, renk, h=None):
    return rect0(-5, y, w + 10, (h or 2000), renk)

def catlak_toprak(x, y, w, h, tohum=2):
    rnd = random.Random(tohum); o = [rect0(x, y, w, h, "#D7B47C")]
    for _ in range(18):
        sx, sy = rnd.uniform(x, x + w), rnd.uniform(y, y + h); d = f"M{f(sx)},{f(sy)}"
        for _ in range(3):
            sx += rnd.uniform(-60, 60); sy += rnd.uniform(-25, 25); d += f" L{f(sx)},{f(sy)}"
        o.append(f'<path d="{d}" fill="none" stroke="#9E7B48" stroke-width="4"/>')
    return "".join(o)

def kuru_ot(x, zemin, h, renk="#C8A65A"):
    return "".join(line(x + i * 8, zemin, x + i * 8 + (i - 2) * 6, zemin - h * (0.6 + 0.2 * (i % 2)), sw=4, color=renk) for i in range(5))

def filiz(x, zemin, h, renk=None):
    renk = renk or P["yesil"]
    return (line(x, zemin, x, zemin - h, sw=5, color=P["koyu_yesil"]) +
            ellipse(x - h * 0.22, zemin - h * 0.8, h * 0.22, h * 0.1, renk, sw=2) + ellipse(x + h * 0.22, zemin - h * 0.95, h * 0.22, h * 0.1, renk, sw=2))

def yildiz5(cx, cy, r, renk="#F7C948", sw=2.5):
    pts = [polar(cx, cy, r if i % 2 == 0 else r * 0.45, -90 + i * 36) for i in range(10)]
    return poly(pts, renk, sw=sw)

def kupa(x, zemin, h, renk="#E8B739"):
    w = h * 0.6
    return (rect(x - w * 0.35, zemin - h * 0.12, w * 0.7, h * 0.12, P["kahve"]) + rect(x - w * 0.08, zemin - h * 0.35, w * 0.16, h * 0.23, renk) +
            path(f"M{f(x-w/2)},{f(zemin-h)} h{f(w)} Q{f(x+w/2)},{f(zemin-h*0.35)} {f(x)},{f(zemin-h*0.35)} Q{f(x-w/2)},{f(zemin-h*0.35)} {f(x-w/2)},{f(zemin-h)} Z", renk) +
            path(f"M{f(x-w/2)},{f(zemin-h*0.9)} q{f(-w*0.3)},{f(h*0.05)} {f(-w*0.05)},{f(h*0.3)}", "none", sw=8) +
            path(f"M{f(x+w/2)},{f(zemin-h*0.9)} q{f(w*0.3)},{f(h*0.05)} {f(w*0.05)},{f(h*0.3)}", "none", sw=8) + yildiz5(x, zemin - h * 0.72, h * 0.12, "#FFF3C4"))

def ayakkabi_kutusu(x, zemin, w):
    h = w * 0.4
    return (rect(x - w / 2, zemin - h, w, h, "#F29E4C", rx=4) + rect(x - w / 2 - 6, zemin - h - 16, w + 12, 22, "#E07A3F", rx=4) +
            ayakkabi(x - w * 0.42, zemin - h - 10, w * 0.4, P["mavi"]) + ayakkabi(x + w * 0.02, zemin - h - 10, w * 0.4, P["mavi"]))

def sinav_kagidi(x, y, w, yildiz=False):
    h = w * 1.3; o = [rect(x, y, w, h, "#FFFFFF", rx=6)]
    for i in range(7): o.append(line(x + w * 0.1, y + h * (0.15 + i * 0.11), x + w * (0.9 if i % 3 else 0.6), y + h * (0.15 + i * 0.11), sw=4, color=P["gri"]))
    if yildiz: o.append(yildiz5(x + w * 0.8, y + h * 0.12, w * 0.12, P["kirmizi"]))
    return "".join(o)

def simge_grafigi(satirlar, out, W=1600, H=None, sh=150, bas=230):
    """Simge (resim) grafiği: satirlar = [(çizici_fn(cx,cy,boy), adet)], sol sütun boş etiket yeri. Yazı yok."""
    n = len(satirlar); H = H or 60 + n * sh + 40
    s = Sahne(W, H); x0, y0 = 40, 40
    s.ekle(rect(x0, y0, W - 80, n * sh, "#FFFFFF", sw=3))
    s.ekle(rect(x0, y0, bas, n * sh, "#FFF4D6", sw=3))
    for i, (fn, adet) in enumerate(satirlar):
        y = y0 + i * sh
        if i: s.ekle(line(x0, y, W - 40, y, sw=3))
        for k in range(adet): s.ekle(fn(x0 + bas + 80 + k * 135, y + sh / 2, sh * 0.62))
    s.kaydet(out); return s
def rahle(x, zemin, h, kitap=True):
    """X ayaklı ahşap rahle, üstünde açık kitap."""
    w = h * 1.1; o = [line(x - w * 0.35, zemin, x + w * 0.3, zemin - h * 0.55, sw=h * 0.07, color=P["kahve"]),
                      line(x + w * 0.35, zemin, x - w * 0.3, zemin - h * 0.55, sw=h * 0.07, color=P["kahve"])]
    if kitap:
        cy = zemin - h * 0.6
        o += [poly([(x, cy + h * 0.06), (x - w * 0.48, cy - h * 0.12), (x - w * 0.48, cy - h * 0.42), (x, cy - h * 0.24)], "#FFF8E6", sw=3),
              poly([(x, cy + h * 0.06), (x + w * 0.48, cy - h * 0.12), (x + w * 0.48, cy - h * 0.42), (x, cy - h * 0.24)], "#FFF8E6", sw=3),
              poly([(x - w * 0.44, cy - h * 0.15), (x - w * 0.04, cy - h * 0.0), (x - w * 0.04, cy - h * 0.22), (x - w * 0.44, cy - h * 0.37)], "none", sw=2,
                   extra=f'style="stroke:{DIN["ana"]}"'),
              poly([(x + w * 0.44, cy - h * 0.15), (x + w * 0.04, cy - h * 0.0), (x + w * 0.04, cy - h * 0.22), (x + w * 0.44, cy - h * 0.37)], "none", sw=2,
                   extra=f'style="stroke:{DIN["ana"]}"')]
    return "".join(o)

def mushaf(x, zemin, w, renk="#1F6B4F"):
    """Kapalı Mushaf: yeşil cilt, altın tezhip çerçeve ve orta göbek (yazısız)."""
    h = w * 1.35
    return (rect(x - w / 2, zemin - h, w, h, renk, rx=6) + rect(x - w * 0.4, zemin - h * 0.92, w * 0.8, h * 0.84, "none", sw=4, extra='style="stroke:#E3B23C"') +
            "".join(circle(px, py, w * 0.08, "#E3B23C", sw=2) for px, py in [polar(x, zemin - h / 2, w * 0.18, a) for a in range(0, 360, 45)]) +
            circle(x, zemin - h / 2, w * 0.14, "#E3B23C", sw=2) + rect(x + w / 2 - 4, zemin - h + 8, 10, h - 16, "#F5EBD0", sw=2))

def tesbih(cx, cy, r, n=33, renk="#7A4A9A"):
    o = []
    for i in range(n):
        a = math.radians(90 + 360 * (i + 0.5) / n * 0.9 + 18)
        o.append(circle(cx + r * math.cos(a), cy + r * math.sin(a) * 0.8, r * 0.075, renk, sw=1.5))
    o.append(line(cx, cy + r * 0.8, cx, cy + r * 1.15, sw=r * 0.06, color=renk) + ellipse(cx, cy + r * 1.25, r * 0.07, r * 0.14, "#E3B23C", sw=2))
    return "".join(o)

def cami_siluet(x, zemin, h, renk="#1E2A44", isik=None):
    """Kubbe + 2 minare siluet; isik verilirse mahya ışıkları (yazısız nokta dizisi) ve pencereler."""
    w = h * 1.4; o = []
    for dx in (-0.45, 0.45):
        mx = x + dx * w
        o.append(rect0(mx - h * 0.04, zemin - h, h * 0.08, h, renk) + poly0([(mx - h * 0.05, zemin - h), (mx + h * 0.05, zemin - h), (mx, zemin - h * 1.15)], renk))
        o.append(rect0(mx - h * 0.06, zemin - h * 0.72, h * 0.12, h * 0.03, renk))
    o.append(rect0(x - w * 0.33, zemin - h * 0.38, w * 0.66, h * 0.38, renk))
    o.append(f'<path d="M{f(x-w*0.22)},{f(zemin-h*0.38)} A{f(w*0.22)},{f(w*0.2)} 0 0 1 {f(x+w*0.22)},{f(zemin-h*0.38)} Z" fill="{renk}"/>')
    if isik:
        for i in range(4): o.append(rect0(x - w * 0.24 + i * w * 0.14, zemin - h * 0.25, w * 0.05, h * 0.12, isik, extra='rx="8"'))
        o.append(f'<path d="M{f(x-w*0.45)},{f(zemin-h*0.85)} Q{f(x)},{f(zemin-h*0.62)} {f(x+w*0.45)},{f(zemin-h*0.85)}" fill="none" stroke="#9AA5B8" stroke-width="2"/>')
        for i in range(1, 16):
            t = i / 16; px = x - w * 0.45 + w * 0.9 * t; py = (1 - t) ** 2 * (zemin - h * 0.85) + 2 * (1 - t) * t * (zemin - h * 0.62) + t ** 2 * (zemin - h * 0.85)
            o.append(circle0(px, py + 6, 6, isik))
    return "".join(o)

def ses_dalgasi(x, y, r0, n=3, yon=0, renk=None):
    renk = renk or DIN["ana"]; o = []
    for i in range(n):
        r = r0 + i * r0 * 0.7
        p1 = polar(x, y, r, yon - 35); p2 = polar(x, y, r, yon + 35)
        o.append(f'<path d="M{f(p1[0])},{f(p1[1])} A{f(r)},{f(r)} 0 0 1 {f(p2[0])},{f(p2[1])}" fill="none" stroke="{renk}" stroke-width="7" stroke-linecap="round"/>')
    return "".join(o)

def yatak(x, zemin, w, renk="#7FA7D8"):
    h = w * 0.35
    return (rect(x - w / 2, zemin - h * 1.4, w * 0.08, h * 1.4, P["kahve"], rx=6) + rect(x + w / 2 - w * 0.06, zemin - h * 0.9, w * 0.06, h * 0.9, P["kahve"], rx=6) +
            rect(x - w * 0.43, zemin - h * 0.75, w * 0.88, h * 0.35, "#FFFFFF", rx=10) + rect(x - w * 0.42, zemin - h * 0.95, w * 0.2, h * 0.22, "#FFFFFF", rx=14) +
            rect(x - w * 0.2, zemin - h * 0.82, w * 0.64, h * 0.4, renk, rx=12) + rect(x - w * 0.43, zemin - h * 0.42, w * 0.88, h * 0.14, P["kahve"], rx=4))

def pencere(x, y, w, h, gece=True, ay_var=True):
    o = [rect(x, y, w, h, DIN["gece"] if gece else "#D6ECF8", sw=6)]
    if gece:
        rnd = random.Random(4)
        for _ in range(8): o.append(circle0(x + rnd.uniform(15, w - 15), y + rnd.uniform(15, h - 15), rnd.uniform(2, 4), "#FFF6C8"))
        if ay_var: o.append(hilal(x + w * 0.7, y + h * 0.3, w * 0.12))
    else:
        o.append(gunes(x + w * 0.7, y + h * 0.3, w * 0.1))
    o += [line(x + w / 2, y, x + w / 2, y + h, sw=6), line(x, y + h / 2, x + w, y + h / 2, sw=6)]
    return "".join(o)

def karne(x, y, w, yildizlar_=3):
    h = w * 1.25; o = [rect(x, y, w, h, "#FFFFFF", rx=8), rect(x + 10, y + 10, w - 20, h - 20, "none", sw=3, extra=f'style="stroke:{DIN["ana"]}"')]
    for i in range(yildizlar_): o.append(yildiz5(x + w * (0.3 + i * 0.2), y + h * 0.2, w * 0.08))
    for i in range(5): o.append(line(x + w * 0.15, y + h * (0.38 + i * 0.1), x + w * 0.85, y + h * (0.38 + i * 0.1), sw=4, color=P["gri"]))
    return "".join(o)

def saksi_bitki(x, zemin, h, canli=True):
    o = [poly([(x - h * 0.25, zemin - h * 0.35), (x + h * 0.25, zemin - h * 0.35), (x + h * 0.19, zemin), (x - h * 0.19, zemin)], "#C8693E")]
    if canli:
        o.append(line(x, zemin - h * 0.35, x, zemin - h, sw=6, color=P["koyu_yesil"]))
        for k, s_ in [(0.55, -1), (0.7, 1), (0.85, -1)]:
            o.append(ellipse(x + s_ * h * 0.12, zemin - h * k, h * 0.12, h * 0.05, P["yesil"], sw=2))
        for a in range(0, 360, 60):
            px, py = polar(x, zemin - h, h * 0.08, a); o.append(circle(px, py, h * 0.06, "#E98FA0", sw=2))
        o.append(circle(x, zemin - h, h * 0.05, P["sari"], sw=2))
    else:
        o.append(path(f"M{f(x)},{f(zemin-h*0.35)} Q{f(x+h*0.05)},{f(zemin-h*0.65)} {f(x+h*0.25)},{f(zemin-h*0.55)}", "none", sw=6, extra='style="stroke:#A08C5A"'))
        o.append(ellipse(x + h * 0.27, zemin - h * 0.5, h * 0.08, h * 0.035, "#C8A65A", sw=2))
        o.append(ellipse(x - h * 0.1, zemin - h * 0.38, h * 0.08, h * 0.03, "#C8A65A", sw=2))
    return "".join(o)

def kart(x, y, w, h, simge="", renk=None):
    """Tebrik/kavram kartı: üstte simge alanı, altta boş yazı yeri."""
    renk = renk or DIN["ana"]
    return (rect(x, y, w, h, "#FFFFFF", rx=14, sw=3) + rect(x + 10, y + 10, w - 20, h * 0.58, DIN["acik"], rx=10, sw=0.01) + simge +
            "".join(line(x + w * 0.12, y + h * (0.72 + i * 0.1), x + w * 0.88, y + h * (0.72 + i * 0.1), sw=3, color=P["gri"]) for i in range(2)))

def bos_serit(x, y, w, h, kesik=False):
    return (soru_kutusu(x, y, w, h) if kesik else bos_kutu(x, y, w, h))

def saat_ikon(cx, cy, r, sa, dk):
    sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
    from ilk import saat
    return saat(cx, cy, r, sa, dk)
def deniz_feneri(x, zemin, h, isik=True):
    w = h * 0.22; o = []
    o.append(poly([(x - w / 2, zemin), (x + w / 2, zemin), (x + w * 0.32, zemin - h * 0.8), (x - w * 0.32, zemin - h * 0.8)], "#FFFFFF"))
    for k in (0.15, 0.45):
        y1 = zemin - h * k; y2 = zemin - h * (k + 0.15)
        t1 = w / 2 - (w / 2 - w * 0.32) * k / 0.8; t2 = w / 2 - (w / 2 - w * 0.32) * (k + 0.15) / 0.8
        o.append(poly([(x - t1, y1), (x + t1, y1), (x + t2, y2), (x - t2, y2)], P["kirmizi"]))
    o += [rect(x - w * 0.3, zemin - h * 0.93, w * 0.6, h * 0.13, "#FFE07A"),
          poly([(x - w * 0.38, zemin - h * 0.93), (x + w * 0.38, zemin - h * 0.93), (x, zemin - h)], P["kirmizi"])]
    return "".join(o)

def kitap_dik(x, zemin, w, h, renk, sus=True):
    o = [rect(x - w / 2, zemin - h, w, h, renk, rx=6), rect(x - w / 2 + 6, zemin - h + 6, w * 0.15, h - 12, "#FFFFFF", sw=0.01, extra='fill-opacity="0.25"')]
    if sus: o.append(rect(x - w * 0.3, zemin - h * 0.75, w * 0.6, h * 0.4, "none", sw=3, extra='style="stroke:#E3B23C"') + circle(x, zemin - h * 0.55, w * 0.1, "#E3B23C", sw=2))
    return "".join(o)

def dilim_cember(cx, cy, r, n, renkler, bos_i=None, ic_r=None):
    """n dilimli halka; bos_i dilimi kesik çizgili boş."""
    o = []; ic_r = ic_r or r * 0.38
    for i in range(n):
        a1, a2 = -90 + i * 360 / n, -90 + (i + 1) * 360 / n
        p1, p2 = polar(cx, cy, r, a1), polar(cx, cy, r, a2); q1, q2 = polar(cx, cy, ic_r, a2), polar(cx, cy, ic_r, a1)
        d = f"M{f(p1[0])},{f(p1[1])} A{f(r)},{f(r)} 0 0 1 {f(p2[0])},{f(p2[1])} L{f(q1[0])},{f(q1[1])} A{f(ic_r)},{f(ic_r)} 0 0 0 {f(q2[0])},{f(q2[1])} Z"
        if i == bos_i: o.append(path(d, DIN["acik"], sw=4, extra=f'style="stroke:{DIN["ana"]}" stroke-dasharray="16 10"'))
        else: o.append(path(d, renkler[i % len(renkler)], sw=4, extra='style="stroke:#FFFFFF"'))
    o.append(circle(cx, cy, ic_r - 10, "#FFFFFF", sw=4, extra=f'style="stroke:{DIN["ana"]}"'))
    return "".join(o)

def dilim_merkez(cx, cy, r, n, i, ic_r=None):
    ic_r = ic_r or r * 0.38
    return polar(cx, cy, (r + ic_r) / 2, -90 + (i + 0.5) * 360 / n)

def mushaf_sayfa(x, y, w, h, duraklar=(), sure_bandi=None, satir=11):
    """Açık sayfa: gri satırlar (yazı yok), duraklar=[(satır, x oranı)] ayet sonu gülleri, sure_bandi=satır indeksi."""
    o = [rect(x, y, w, h, "#FFF8E6", rx=6), rect(x + w * 0.06, y + h * 0.05, w * 0.88, h * 0.9, "none", sw=4, extra='style="stroke:#C9A13B"')]
    lh = h * 0.82 / satir
    for i in range(satir):
        yy = y + h * 0.1 + i * lh + lh / 2
        if sure_bandi is not None and i == sure_bandi:
            o.append(rect(x + w * 0.1, yy - lh * 0.42, w * 0.8, lh * 0.84, "#E4F4F4", rx=8, sw=2.5, extra='style="stroke:#C9A13B"'))
            o.append(circle(x + w * 0.14, yy, lh * 0.25, "#C9A13B", sw=1.5) + circle(x + w * 0.86, yy, lh * 0.25, "#C9A13B", sw=1.5))
            continue
        o.append(line(x + w * 0.12, yy, x + w * 0.88, yy, sw=lh * 0.22, color="#B9B2A3"))
    for si, xr in duraklar:
        yy = y + h * 0.1 + si * lh + lh / 2; cx = x + w * (0.12 + 0.76 * xr)
        o.append(circle(cx, yy, lh * 0.36, "#FFF8E6", sw=2.5, extra='style="stroke:#C9A13B"') + circle0(cx, yy, lh * 0.14, "#C9A13B"))
    return "".join(o)

def sutun(x, zemin, w, h, renk="#EDE3CF", bos=False):
    if bos: return rect(x - w / 2, zemin - h, w, h, DIN["acik"], sw=4, extra=f'style="stroke:{DIN["ana"]}" stroke-dasharray="16 10"')
    return (rect(x - w * 0.6, zemin - 24, w * 1.2, 24, renk) + rect(x - w / 2, zemin - h + 24, w, h - 48, renk) + rect(x - w * 0.6, zemin - h, w * 1.2, 24, renk) +
            "".join(line(x - w * 0.3 + i * w * 0.3, zemin - h + 34, x - w * 0.3 + i * w * 0.3, zemin - 34, sw=3, color="#C9B89A") for i in range(3)))

def bozuk(cx, cy, r, renk="#E3B23C"):
    return circle(cx, cy, r, renk, sw=2.5) + circle(cx, cy, r * 0.65, "none", sw=2)

def musluk(x, y, w, acik=True):
    """Duvara bağlı musluk ve lavabo; acik=True ise su akıyor."""
    o = [rect(x - w * 0.08, y - w * 0.1, w * 0.16, w * 0.3, "#B9C2CC", rx=6), rect(x - w * 0.08, y, w * 0.5, w * 0.1, "#B9C2CC", rx=6),
         rect(x + w * 0.35, y, w * 0.1, w * 0.18, "#B9C2CC", rx=4), rect(x - w * 0.12, y - w * 0.18, w * 0.24, w * 0.08, P["kirmizi"] if acik else P["mavi"], rx=4)]
    o.append(path(f"M{f(x-w*0.3)},{f(y+w*0.75)} h{f(w*1.2)} q0,{f(w*0.3)} {f(-w*0.3)},{f(w*0.3)} h{f(-w*0.6)} q{f(-w*0.3)},0 {f(-w*0.3)},{f(-w*0.3)} Z", "#FFFFFF"))
    if acik:
        o.append(rect0(x + w * 0.36, y + w * 0.18, w * 0.08, w * 0.6, "#7FC4E8", extra='opacity="0.85"'))
        o.append(ellipse(x + w * 0.4, y + w * 0.8, w * 0.25, w * 0.05, "#7FC4E8", sw=0.01))
    return "".join(o)

def kirik_cam_pencere(x, y, w, h, kirik=True):
    o = [rect(x, y, w, h, "#D6ECF8", sw=8, extra=f'style="stroke:{P["kahve"]}"'), line(x + w / 2, y, x + w / 2, y + h, sw=8, color=P["kahve"])]
    if kirik:
        cx, cy = x + w * 0.27, y + h * 0.45
        for a in range(0, 360, 50):
            px, py = polar(cx, cy, w * 0.2, a); o.append(line(cx, cy, px, py, sw=3, color="#5E6670"))
        o.append(poly([(cx - 20, cy - 15), (cx + 15, cy - 22), (cx + 22, cy + 12), (cx - 12, cy + 20)], "#FFFFFF", sw=2))
    return "".join(o)

def cuzdan(x, y, w):
    h = w * 0.65
    return rect(x - w / 2, y - h, w, h, "#8A5A35", rx=10) + rect(x - w / 2, y - h, w, h * 0.45, "#7A4E2D", rx=10) + circle(x + w * 0.3, y - h * 0.55, w * 0.06, P["sari"], sw=2)

def kus_evi(x, y, w):
    return (rect(x - w / 2, y - w, w, w, "#D9A066") + poly([(x - w * 0.65, y - w), (x + w * 0.65, y - w), (x, y - w * 1.55)], P["kirmizi"]) +
            circle(x, y - w * 0.55, w * 0.17, "#3A2A1A", sw=2) + rect(x - w * 0.04, y - w * 0.32, w * 0.08, w * 0.22, P["kahve"], sw=2))

def kalp(cx, cy, r, renk=None):
    renk = renk or P["kirmizi"]
    return path(f"M{f(cx)},{f(cy+r*0.9)} C{f(cx-r*1.4)},{f(cy)} {f(cx-r*0.9)},{f(cy-r*1.1)} {f(cx)},{f(cy-r*0.35)} C{f(cx+r*0.9)},{f(cy-r*1.1)} {f(cx+r*1.4)},{f(cy)} {f(cx)},{f(cy+r*0.9)} Z", renk)

def kulube(x, zemin, w):
    return (rect(x - w / 2, zemin - w * 0.7, w, w * 0.7, "#C99B6A") + poly([(x - w * 0.6, zemin - w * 0.7), (x + w * 0.6, zemin - w * 0.7), (x, zemin - w * 1.1)], "#B4442F") +
            path(f"M{f(x-w*0.2)},{f(zemin)} v{f(-w*0.3)} a{f(w*0.2)},{f(w*0.2)} 0 0 1 {f(w*0.4)},0 v{f(w*0.3)} Z", "#3A2A1A"))
