"""Vektör ders kitabı görseline (gorseller/sosyal/<sinif>/<KOD>/<KOD>_Vxx.png) soruya özel yazı bindirir.
Çıktı küçük bir SVG'dir: taban PNG'ye göreli bağlantı + metin katmanı. Görselin kendisi kopyalanmaz.
  vg("SB.5.1.2_V03", bant={0: "Aile", 1: ["İki satır", "metin"]}, isaret={0: "1", 2: "A"}, kutu=[(x, y, w, h, "metin")], yazi=[(x, y, "metin", boy)])
"""
import json, os, re
from PIL import ImageFont
GK = "/mnt/project-files/gorseller/sosyal"
FB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"; FR = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
KOYU = "#2B2B2B"; VURGU = "#7D140F"
def _w(t, s, b): return ImageFont.truetype(FB if b else FR, max(6, int(s))).getlength(t)
def _esc(t): return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def _bilgi(kod):
    sinif = kod.split(".")[1]; k = kod.split("_")[0]
    p = f"{GK}/{sinif}/{k}/{kod}"
    return p + ".png", json.load(open(p + ".bant.json"))
def _metin(x, y, w, h, satirlar, b=False, renk=KOYU, maks=None, hiza="middle", tasma=1.0):
    if isinstance(satirlar, str): satirlar = [satirlar]
    n = len(satirlar); s = min(maks or 999, h / (n * 1.22 + 0.25))
    for t in satirlar:
        while s > 10 and _w(t, s, b) > w * 0.92 * tasma: s -= 1
    top = n * s * 1.2; cy = y + (h - top) / 2 + s * 0.95; o = ""
    X = x + w / 2 if hiza == "middle" else x + w * 0.04
    for t in satirlar:
        o += f'<text x="{X:.0f}" y="{cy:.0f}" font-family="Arial, Liberation Sans, sans-serif" font-size="{s:.0f}" font-weight="{"bold" if b else "normal"}" fill="{renk}" text-anchor="{"middle" if hiza == "middle" else "start"}">{_esc(t)}</text>'
        cy += s * 1.2
    return o
def vg(kod, bant=None, isaret=None, kutu=None, yazi=None, bant_boy=None, bant_kalin=False, zemin=False, tasma=1.15, isaret_ok=None):
    png, d = _bilgi(kod); W, H = d["w"], d["h"]
    o = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
    o += f'<image x="0" y="0" width="{W}" height="{H}" href="@@G@@{png}" xlink:href="@@G@@{png}"/>'
    for i, t in (bant or {}).items():
        x, y, w, h = d["bantlar"][i]
        zm = (i in zemin) if isinstance(zemin, (set, list, tuple)) else zemin
        if zm: o += f'<rect x="{x-6}" y="{y-6}" width="{w+12}" height="{h+12}" rx="10" fill="#FFFFFF"/>'
        ts = 1.0
        if not zm and w <= 180:
            cx = x + w / 2; ayni = [b for b in d["bantlar"] if abs(b[1] - y) < 5 and b != [x, y, w, h]]
            sol = min([cx - (b[0] + b[2] / 2) for b in ayni if b[0] + b[2] / 2 < cx] + [2 * cx]); sag = min([(b[0] + b[2] / 2) - cx for b in ayni if b[0] + b[2] / 2 > cx] + [2 * (W - cx)])
            ts = max(0.85, min(sol, sag, 3.2 * w) - 14) / w
            if isinstance(t, list): ts = max(1.0, min(ts, 1.6))
        if isinstance(t, str) and " " in t and _w(t, 30, bant_kalin) > w * 0.92 * ts and h >= 70:
            t = t.split(" ", 1)
        ek = w * (ts - 1) / 2
        if x - ek < 4: x = 4 + ek
        if x + w + ek > W - 4: x = W - 4 - w - ek
        o += _metin(x, y, w, h, t, b=bant_kalin, maks=bant_boy or 46, tasma=ts)
    for i, (tx, ty) in (isaret_ok or {}).items():  # işaretten ülke içine gösterge çizgisi (6.2.3 kör çözüm düzeltmesi)
        x, y, r, _ = d["isaretler"][i]; L = ((tx - x) ** 2 + (ty - y) ** 2) ** .5; sx, sy = x + (tx - x) * r / L, y + (ty - y) * r / L
        o += f'<line x1="{sx:.0f}" y1="{sy:.0f}" x2="{tx}" y2="{ty}" stroke="#2B2B2B" stroke-width="4"/><circle cx="{tx}" cy="{ty}" r="7" fill="#2B2B2B"/>'
    for i, t in (isaret or {}).items():
        x, y, r, _ = d["isaretler"][i]; o += _metin(x - r, y - r, 2 * r, 2 * r, str(t), b=True, renk=VURGU, maks=r * 1.25)
    for k in (kutu or []):
        x, y, w, h, t = k[:5]; o += _metin(x, y, w, h, t, b=(k[5] if len(k) > 5 else False), maks=(k[6] if len(k) > 6 else 44))
    for k in (yazi or []):
        x, y, t, s = k[:4]; anc = k[4] if len(k) > 4 else "middle"
        o += f'<text x="{x}" y="{y}" font-family="Arial, Liberation Sans, sans-serif" font-size="{s}" font-weight="bold" fill="{KOYU}" text-anchor="{anc}">{_esc(t)}</text>'
    return o + "</svg>"
def coz(svg, hedef_klasor):
    """@@G@@ mutlak yolları hedef klasöre göre göreli yap."""
    return re.sub(r"@@G@@([^\"]+)", lambda m: os.path.relpath(os.path.realpath(m.group(1)), os.path.realpath(hedef_klasor)), svg)
def bilgi(kod):
    return _bilgi(kod)[1]
