"""Havuz görsellerindeki gri metin yer tutucularını gerçek metinle değiştirme (afiş, kart, e-posta, pano, liste).
Koordinatlar görselin oranlarıdır (0–1).
  temizle(im, alan)                 : alandaki açık gri çubukları kâğıt rengine boyar
  metin(im, alan, satirlar, ...)    : sola yaslı (ya da ortalı) satırlar; ("Etiket", "değer") çifti kalın etiketle yazılır
  baslik(im, alan, yazi, renk=None) : renkli başlık bandına kalın başlık (koyu bantta beyaz yazı)
  uygula(taban, cikti, islemler)    : [("temizle", alan) | ("metin", alan, satirlar, kw) | ("baslik", alan, yazi, kw)]
"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np

FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
KOYU = (29, 42, 51)


def _px(im, a):
    W, H = im.size; x, y, w, h = a
    return int(x * W), int(y * H), int((x + w) * W), int((y + h) * H)


def temizle(im, alan, esik=222, ton=10):
    """Alan içindeki açık, renksiz (gri yer tutucu ve kenar yumuşatması) pikselleri alanın kâğıt rengine çevirir."""
    x0, y0, x1, y1 = _px(im, alan)
    a = np.asarray(im).copy(); p = a[y0:y1, x0:x1].astype(int)
    acik = (p.min(axis=2) >= esik) & ((p.max(axis=2) - p.min(axis=2)) <= ton)
    gri = acik & (p.max(axis=2) < 246)
    # kâğıt rengi: alandaki en sık açık renk (gri hariç)
    kag = p[acik & ~gri]
    renk = tuple(int(v) for v in np.median(kag, axis=0)) if len(kag) else (255, 255, 255)
    p[acik] = renk
    a[y0:y1, x0:x1] = p.astype(np.uint8)
    return Image.fromarray(a)


def boya(im, alan, renk=None):
    """Alanı düz kâğıt rengiyle kapatır (boş etiket kutusunu çerçevesiyle birlikte siler). renk verilmezse alan kenarından örneklenir."""
    x0, y0, x1, y1 = _px(im, alan)
    if renk is None:
        a = np.asarray(im)[max(0, y0 - 2):y1 + 2, max(0, x0 - 2):x1 + 2].reshape(-1, 3).astype(int)
        acik = a[a.min(axis=1) >= 235]
        renk = tuple(int(v) for v in np.median(acik, axis=0)) if len(acik) else (255, 255, 255)
    ImageDraw.Draw(im).rectangle([x0, y0, x1, y1], fill=renk)
    return im


def _font(fs, kalin):
    return ImageFont.truetype(FONT_B if kalin else FONT, fs)


def _sar(d, satirlar, fs, gen):
    """Her satır: str ya da (etiket, deger). Çıktı: [(etiket|None, metin_satiri, girinti)]"""
    out = []
    for s in satirlar:
        if isinstance(s, (tuple, list)):
            et, de = s; et = (et + ":  ") if et else ""
        else:
            et, de = "", s
        kal = s.startswith("**") if isinstance(s, str) else False
        if kal: de = de.strip("*")
        fe = _font(fs, True); fd = _font(fs, kal)
        ew = d.textlength(et, font=fe) if et else 0
        kel = de.split(); cur = ""; ilk = True
        for k in kel:
            t = (cur + " " + k).strip()
            if d.textlength(t, font=fd) <= gen - ew: cur = t
            else:
                out.append((et if ilk else "", cur, ew, kal)); ilk = False; cur = k
        out.append((et if ilk else "", cur, ew, kal))
    return out


def metin(im, alan, satirlar, punto=44, hiza="sol", renk=KOYU, aralik=1.9, temiz=True, ic=0.03, cizgi=None, aci=0, dikey="orta"):
    """cizgi=(ilk_cizgi_y, cizgi_araligi): çizgili kâğıtta her satır bir çizginin üstüne oturur.
    aci: döndürülmüş kart için derece (SVG rotate ile aynı yön)."""
    if temiz: im = temizle(im, alan)
    hedef = im
    if aci:
        im = Image.new("RGBA", hedef.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = _px(im, alan)
    px = int((x1 - x0) * ic); gen = x1 - x0 - 2 * px; yuk = y1 - y0
    fs = int(punto * im.size[0] / 1600)
    while fs > 10:
        sat = _sar(d, satirlar, fs, gen)
        sigar = all(d.textlength(et, font=_font(fs, True)) + d.textlength(m, font=_font(fs, k)) <= gen + 1 for et, m, ew, k in sat)
        if cizgi: yer = len(sat) <= int((y1 - (cizgi[0] * im.size[1])) / (cizgi[1] * im.size[1])) + 1 and fs * 1.2 < cizgi[1] * im.size[1]
        else: yer = len(sat) * fs * 1.25 <= yuk
        if yer and sigar: break
        fs -= 1
    if cizgi:
        lh = cizgi[1] * im.size[1]; yy = cizgi[0] * im.size[1] - fs * 1.05
    else:
        lh = min(fs * aralik, yuk / len(sat))
        yy = y0 + (yuk - lh * len(sat)) / 2 + (lh - fs * 1.15) / 2
        if dikey == "ust": yy = y0 + (lh - fs * 1.15) / 2
    for et, m, ew, k in sat:
        tw = ew + d.textlength(m, font=_font(fs, k))
        xx = x0 + px if hiza == "sol" else x0 + (x1 - x0 - tw) / 2
        if et: d.text((xx, yy), et, font=_font(fs, True), fill=renk)
        d.text((xx + ew, yy), m, font=_font(fs, k), fill=renk)
        yy += lh
    if aci:
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        im = im.rotate(-aci, center=(cx, cy), resample=Image.BICUBIC)
        hedef = hedef.convert("RGBA"); hedef.alpha_composite(im); im = hedef.convert("RGB")
    return im


def baslik(im, alan, yazi, renk=None, punto=60, temiz=False):
    if temiz: im = temizle(im, alan)
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = _px(im, alan)
    if renk is None:
        r, g, b = im.getpixel(((x0 + x1) // 2, y0 + 3))[:3]
        renk = (255, 255, 255) if (0.299 * r + 0.587 * g + 0.114 * b) < 150 else KOYU
    fs = int(punto * im.size[0] / 1600)
    while fs > 10 and (d.textlength(yazi, font=_font(fs, True)) > (x1 - x0) * 0.92 or fs * 1.2 > (y1 - y0) * 0.8): fs -= 1
    f = _font(fs, True); tw = d.textlength(yazi, font=f)
    bb = d.textbbox((0, 0), yazi, font=f)
    d.text((x0 + (x1 - x0 - tw) / 2, y0 + (y1 - y0 - (bb[3] - bb[1])) / 2 - bb[1]), yazi, font=f, fill=renk)
    return im


def uygula(taban, cikti, islemler, genislik=1600):
    im = Image.open(taban).convert("RGB")
    if im.width != genislik:
        im = im.resize((genislik, round(im.height * genislik / im.width)), Image.LANCZOS)
    for op in islemler:
        kw = op[-1] if isinstance(op[-1], dict) else {}
        if op[0] == "temizle": im = temizle(im, op[1], **kw)
        elif op[0] == "boya": im = boya(im, op[1], **kw)
        elif op[0] == "metin": im = metin(im, op[1], op[2], **kw)
        elif op[0] == "baslik": im = baslik(im, op[1], op[2], **kw)
    im.save(cikti, optimize=True)
    return cikti
