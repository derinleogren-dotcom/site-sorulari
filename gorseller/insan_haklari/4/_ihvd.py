"""İHVD 4 ortak yardımcılar: ilk.py (kadro, arka, balon, paneller) + din4 kod nesneleri."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul")
sys.path.insert(0, "/mnt/project-files/gorseller/din/4")
from ilk import *
from vektorkit.core import polar, grup
from _din4 import (masa, kase, tabak, bavul, takvim, kapi, ayakkabi, paspas, bulut0, gokkusagi, zemin, filiz, yildiz5, kupa,
                   sinav_kagidi, simge_grafigi, buhar, anahtar, vazo_cicek, kuru_ot, catlak_toprak, kontrol_sayfasi, rect0, circle0, gok, ok, egri_ok,
                   bos_kutu, soru_kutusu, DIN, p, kapi, musluk, kalp, kulube, saat_ikon, pencere, yatak, ilac_sisesi, besik, gunes, ayakkabi, karne, cuzdan, agac_tepe)

def yuz(cx, cy, r, duygu="mutlu", ten=None):
    """Kodla duygu yüzü (emoji biçimi): mutlu, uzgun, kizgin, saskin, korkmus, notr."""
    ten = ten or "#FBD57A"; o = [circle(cx, cy, r, ten, sw=max(3, r * 0.05))]
    ey = cy - r * 0.2; ex = r * 0.35; er = r * 0.09
    if duygu == "saskin": er = r * 0.12
    o += [circle0(cx - ex, ey, er, "#3A3A3A"), circle0(cx + ex, ey, er, "#3A3A3A")]
    k = r * 0.05
    if duygu == "kizgin":
        o += [line(cx - ex - r * 0.18, ey - r * 0.25, cx - ex + r * 0.15, ey - r * 0.12, sw=k * 1.6),
              line(cx + ex + r * 0.18, ey - r * 0.25, cx + ex - r * 0.15, ey - r * 0.12, sw=k * 1.6)]
    if duygu in ("uzgun", "korkmus"):
        o += [line(cx - ex - r * 0.18, ey - r * 0.14, cx - ex + r * 0.12, ey - r * 0.26, sw=k * 1.4),
              line(cx + ex + r * 0.18, ey - r * 0.14, cx + ex - r * 0.12, ey - r * 0.26, sw=k * 1.4)]
    my = cy + r * 0.38
    if duygu == "mutlu": o.append(path(f"M{f(cx-r*0.4)},{f(my-r*0.1)} Q{f(cx)},{f(my+r*0.3)} {f(cx+r*0.4)},{f(my-r*0.1)}", "none", sw=k * 1.6))
    elif duygu in ("uzgun", "kizgin"): o.append(path(f"M{f(cx-r*0.35)},{f(my+r*0.1)} Q{f(cx)},{f(my-r*0.22)} {f(cx+r*0.35)},{f(my+r*0.1)}", "none", sw=k * 1.6))
    elif duygu == "saskin": o.append(ellipse(cx, my, r * 0.13, r * 0.18, "#7A3B2E", sw=k))
    elif duygu == "korkmus": o.append(path(f"M{f(cx-r*0.35)},{f(my)} l{f(r*0.12)},{f(-r*0.08)} l{f(r*0.12)},{f(r*0.08)} l{f(r*0.12)},{f(-r*0.08)} l{f(r*0.12)},{f(r*0.08)}", "none", sw=k * 1.2))
    else: o.append(line(cx - r * 0.3, my, cx + r * 0.3, my, sw=k * 1.6))
    if duygu == "uzgun": o.append(path(f"M{f(cx+ex)},{f(ey+r*0.15)} q{f(-r*0.08)},{f(r*0.18)} 0,{f(r*0.22)} q{f(r*0.08)},{f(-r*0.04)} 0,{f(-r*0.22)}", "#7FC4E8", sw=2))
    return "".join(o)

def cop_kutusu(x, zemin_y, h, renk=None):
    w = h * 0.6; renk = renk or P["yesil"]
    return (poly([(x - w / 2, zemin_y - h * 0.88), (x + w / 2, zemin_y - h * 0.88), (x + w * 0.4, zemin_y), (x - w * 0.4, zemin_y)], renk) +
            rect(x - w * 0.56, zemin_y - h, w * 1.12, h * 0.13, renk, rx=6) +
            "".join(line(x + d * w * 0.22, zemin_y - h * 0.75, x + d * w * 0.19, zemin_y - h * 0.12, sw=4) for d in (-1, 0, 1)))

def cop(x, y, tur=0, s=1):
    if tur == 0: return poly([(x, y), (x + 30 * s, y - 8 * s), (x + 40 * s, y + 14 * s), (x + 8 * s, y + 18 * s)], "#EDEDED", sw=2.5)
    if tur == 1: return rect(x, y - 40 * s, 22 * s, 42 * s, P["kirmizi"], rx=6, sw=2.5) + rect(x + 4 * s, y - 48 * s, 14 * s, 9 * s, P["gri"], sw=2)
    return ellipse(x, y, 26 * s, 10 * s, "#F7C948", sw=2.5)

def sulama_kabi(x, zemin_y, h, renk=None):
    renk = renk or P["mavi"]; w = h * 1.0
    return (path(f"M{f(x+w*0.3)},{f(zemin_y-h*0.5)} L{f(x+w*0.8)},{f(zemin_y-h*0.95)}", "none", sw=h * 0.08) +
            rect(x - w * 0.35, zemin_y - h * 0.75, w * 0.65, h * 0.75, renk, rx=10) +
            path(f"M{f(x-w*0.3)},{f(zemin_y-h*0.75)} Q{f(x)},{f(zemin_y-h*1.15)} {f(x+w*0.25)},{f(zemin_y-h*0.75)}", "none", sw=h * 0.05))

def yuva(x, y, w):
    return (ellipse(x, y, w / 2, w * 0.18, "#B07A45") + "".join(path(f"M{f(x-w*0.45+i*w*0.1)},{f(y-w*0.05)} q{f(w*0.05)},{f(w*0.12)} {f(w*0.12)},0", "none", sw=3, extra='style="stroke:#7F5630"') for i in range(9)) +
            "".join(ellipse(x - w * 0.15 + i * w * 0.15, y - w * 0.12, w * 0.07, w * 0.09, "#F3EDE0", sw=2) for i in range(3)))

def dal(x1, y, x2):
    return line(x1, y, x2, y + 20, sw=18, color=P["kahve"])

def calistir_hepsi(g, OUT, KOD, argv):
    import inspect
    fns = [v for k, v in sorted(g.items()) if k.startswith("V") and inspect.isfunction(v)]
    sec = set(argv[1:])
    for fn in fns:
        if not sec or fn.__name__ in sec: fn(); print("ok", fn.__name__)
    kontrol_sayfasi(OUT, [f"{KOD}_{fn.__name__}" for fn in fns], os.path.join(OUT, f"_KONTROL_{KOD}.jpg"))

def oy_sandigi(x, zemin_y, h):
    w = h * 0.9
    return (rect(x - w / 2, zemin_y - h, w, h, "#DDEFF7", rx=6, extra='fill-opacity="0.85"') + rect(x - w / 2 - 8, zemin_y - h - 18, w + 16, 22, "#9FB8C8", rx=4) +
            rect(x - w * 0.25, zemin_y - h - 14, w * 0.5, 10, P["kontur"], sw=1) +
            "".join(rect(x - w * 0.35 + i * w * 0.18, zemin_y - h * 0.35 - (i % 2) * 20, w * 0.2, h * 0.28, "#FFFFFF", sw=2, extra=f'transform="rotate({(i-1)*12},{x},{zemin_y})"') for i in range(4)))

def oy_pusulasi(cx, cy, w):
    h = w * 1.3
    return rect(cx - w / 2, cy - h / 2, w, h, "#FFFFFF", rx=4) + "".join(circle(cx - w * 0.2 + (i % 2) * w * 0.4, cy - h * 0.25 + (i // 2) * h * 0.35, w * 0.12, "none", sw=2) for i in range(4)) + \
        path(f"M{f(cx-w*0.3)},{f(cy-h*0.25)} l{f(w*0.08)},{f(w*0.08)} l{f(w*0.16)},{f(-w*0.16)}", "none", sw=4, extra=f'style="stroke:{P["kirmizi"]}"')

def kimlik_karti(x, y, w, ad="ece"):
    h = w * 0.62; o = [rect(x, y, w, h, "#E8F1F8", rx=18), rect0(x + 2, y + 2, w - 4, h * 0.16, "#C8463F", extra='rx="16"')]
    fx, fy, fw, fh = x + w * 0.06, y + h * 0.25, w * 0.28, h * 0.65
    o.append(rect(fx, fy, fw, fh, "#FFFFFF", rx=8))
    o.append(f'<clipPath id="kk{ad}{int(x)}"><rect x="{f(fx)}" y="{f(fy)}" width="{f(fw)}" height="{f(fh)}" rx="8"/></clipPath>')
    o.append(f'<g clip-path="url(#kk{ad}{int(x)})">' + kisi(f"{ad}_on_duz", fx + fw / 2, fy + fh * 2.7, fh * 2.6) + "</g>")
    for i in range(4): o.append(rect(x + w * 0.4, y + h * (0.3 + i * 0.15), w * (0.5 if i % 2 == 0 else 0.35), h * 0.08, "#FFFFFF", rx=6, sw=2))
    return "".join(o)

def boy_cetveli(x, y_alt, h, n=10):
    o = [rect(x - 18, y_alt - h, 36, h, "#FFF4D6", sw=2.5)]
    for i in range(n + 1):
        yy = y_alt - h * i / n; o.append(line(x - 18, yy, x + (8 if i % 2 else 18), yy, sw=3))
    return "".join(o)

def ocak(x, zemin_y, w):
    h = w * 0.9
    return (rect(x - w / 2, zemin_y - h, w, h, "#E6E8EB", rx=6) + rect(x - w * 0.4, zemin_y - h * 0.7, w * 0.8, h * 0.55, "#3A3A3A", rx=6, sw=2) +
            rect(x - w / 2, zemin_y - h - 10, w, 14, "#5E6670", sw=2) + "".join(circle(x - w * 0.4 + i * w * 0.15, zemin_y - h * 0.85, 8, "#FFFFFF", sw=2) for i in range(6)))

def tencere(x, y, w, buharli=True):
    h = w * 0.55
    return (rect(x - w / 2, y - h, w, h, "#9AA5B1", rx=10) + rect(x - w * 0.55, y - h - 10, w * 1.1, 14, "#7C8792", rx=6) +
            rect(x - w * 0.1, y - h - 28, w * 0.2, 18, "#5E6670", rx=6) + (buhar(x, y - h - 34, w * 0.5) if buharli else ""))

def ceket(cx, cy, h, renk):
    w = h * 0.85
    return (poly([(cx - w * 0.25, cy - h / 2), (cx + w * 0.25, cy - h / 2), (cx + w / 2, cy - h * 0.35), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2), (cx - w / 2, cy - h * 0.35)], renk) +
            poly([(cx - w * 0.25, cy - h / 2), (cx, cy - h * 0.15), (cx + w * 0.25, cy - h / 2)], "#FFFFFF") + line(cx, cy - h * 0.15, cx, cy + h / 2, sw=3))

# Alan sınırı (11.12 koordinatör): parçaları base64 gömen SVG kaydedilmez, yalnız PNG yazılır.
from vektorkit import core as _core
def _kaydet_png(self, yol, png_genislik=2400):
    import cairosvg
    os.makedirs(os.path.dirname(yol) or ".", exist_ok=True)
    cairosvg.svg2png(bytestring=self.svg().encode(), write_to=yol + ".png", output_width=png_genislik)
_core.Sahne.kaydet = _kaydet_png


def terazi_kod(cx, taban_y, w, egim=0, sol=None, sag=None):
    """Kodla eşit kollu terazi; egim>0 sağ kefe aşağı. sol/sag: fn(x, y) kefe üstü simge."""
    import math
    h = w * 0.7; ty = taban_y - h; a = math.radians(egim)
    lx, ly = cx - w / 2 * math.cos(a), ty - w / 2 * math.sin(a); rx, ry = cx + w / 2 * math.cos(a), ty + w / 2 * math.sin(a)
    o = [rect(cx - w * 0.2, taban_y - 24, w * 0.4, 24, P["koyu_gri"], rx=6), rect(cx - 10, ty, 20, h - 24, P["gri"]), line(lx, ly, rx, ry, sw=12, color=P["koyu_gri"]), circle(cx, ty, 16, P["sari"], sw=3)]
    for x, y, fn in ((lx, ly, sol), (rx, ry, sag)):
        ky = y + h * 0.45
        o += [line(x, y, x - w * 0.16, ky, sw=3), line(x, y, x + w * 0.16, ky, sw=3), path(f"M{f(x-w*0.2)},{f(ky)} Q{f(x)},{f(ky+w*0.1)} {f(x+w*0.2)},{f(ky)} Z", "#DDE3E8")]
        if fn: o.append(fn(x, ky))
    return "".join(o)

def geri_donusum(x, zemin_y, h, renk):
    w = h * 0.6
    return (rect(x - w / 2, zemin_y - h * 0.88, w, h * 0.88, renk, rx=8) + rect(x - w * 0.56, zemin_y - h, w * 1.12, h * 0.14, renk, rx=6) +
            rect(x - w * 0.25, zemin_y - h * 0.97, w * 0.5, h * 0.05, P["kontur"], sw=1) +
            "".join(path(f"M{f(x+12*__import__('math').cos(__import__('math').radians(a)))},{f(zemin_y-h*0.45+12*__import__('math').sin(__import__('math').radians(a)))} l6,-10", "none", sw=4, extra='style="stroke:#FFFFFF"') for a in (0, 120, 240)) +
            circle(x, zemin_y - h * 0.45, w * 0.22, "none", sw=5, extra='style="stroke:#FFFFFF"'))

def ampul_lamba(x, y, r, yanik=True):
    return (line(x, 0, x, y - r, sw=4) + (circle0(x, y, r * 2.2, "#FFF1B8", extra='opacity="0.7"') if yanik else "") +
            circle(x, y, r, "#FFE38A" if yanik else "#E6E8EB", sw=3) + rect(x - r * 0.4, y - r * 1.3, r * 0.8, r * 0.45, P["gri"], sw=2))

def oyuncak_dagin(x0, y0, w, dagin=True):
    o = []
    if dagin:
        for i, (ad, dx, dy, h) in enumerate([("top_oyuncak", 0.05, 0, 70), ("lego", 0.3, 20, 60), ("bebek_oyuncak", 0.55, -10, 90), ("oyuncak_araba2", 0.8, 15, 50), ("kitap_acik", 0.42, 40, 40)]):
            o.append(parca(ad, x0 + w * dx, y0 + dy, yukseklik=h, aci=(i - 2) * 12))
    else:
        o.append(rect(x0 + w * 0.6, y0 - 110, 220, 110, "#F29E4C", rx=6) + parca("top_oyuncak", x0 + w * 0.65 + 50, y0 - 100, yukseklik=60) + parca("bebek_oyuncak", x0 + w * 0.65 + 130, y0 - 100, yukseklik=80))
    return "".join(o)
