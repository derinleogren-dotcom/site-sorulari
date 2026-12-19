"""Onarım kiti (denetim 12.2026, ing78): ingkit sahnesi + PIL ile görsele gerçek metin basma.
Gri yer tutucu çubuk yerine okunur metin; sahne SVG'si cairosvg ile çizilir, metin PIL ile eklenir.
Kullanım: c = Tuval(W, H); c.ekle(svg...); im = c.ciz(); c.yaz(...); c.kaydet(yol)
"""
import sys, os, io
sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
import ingkit as K
from ingkit import P, rect, circle, ellipse, line, path, f, kirp, parca
from PIL import Image, ImageDraw, ImageFont

FD = "/usr/share/fonts/truetype/liberation/"
FONTLAR = {("sans", 0, 0): "LiberationSans-Regular.ttf", ("sans", 1, 0): "LiberationSans-Bold.ttf",
           ("sans", 0, 1): "LiberationSans-Italic.ttf", ("sans", 1, 1): "LiberationSans-BoldItalic.ttf",
           ("serif", 0, 0): "LiberationSerif-Regular.ttf", ("serif", 1, 0): "LiberationSerif-Bold.ttf",
           ("serif", 0, 1): "LiberationSerif-Italic.ttf", ("serif", 1, 1): "LiberationSerif-BoldItalic.ttf"}
KOYU = (29, 42, 51)


def font(boy, kalin=False, italik=False, aile="sans"):
    return ImageFont.truetype(FD + FONTLAR[(aile, int(kalin), int(italik))], int(boy))


def _sar(d, metin, fnt, gen):
    out = []
    for par in metin.split("\n"):
        s = ""
        for k in par.split():
            t = (s + " " + k).strip()
            if d.textlength(t, font=fnt) <= gen: s = t
            else:
                if s: out.append(s)
                s = k
        out.append(s)
    return out


class Tuval:
    def __init__(self, W, H, cikti_gen=1600):
        self.W, self.H = W, H; self.parcalar = []; self.k = cikti_gen / W; self.im = None

    def ekle(self, *svg):
        for s in svg:
            if isinstance(s, (list, tuple)): self.ekle(*s)
            elif s: self.parcalar.append(s)

    def ciz(self):
        import cairosvg
        s = K.Sahne(self.W, self.H)
        for p in self.parcalar: s.ekle(p)
        png = cairosvg.svg2png(bytestring=s.svg().encode(), output_width=int(self.W * self.k))
        self.im = Image.open(io.BytesIO(png)).convert("RGB"); self.d = ImageDraw.Draw(self.im)
        return self

    def yaz(self, x, y, w, h, metin, boy=40, kalin=False, italik=False, aile="sans", hiza="sol", dikey="ust",
            renk=KOYU, aralik=1.3, en_kucuk=12):
        """(x,y,w,h) SVG birimi. Metin kutuya sığana kadar küçülür."""
        k = self.k; X, Y, Wp, Hp = x * k, y * k, w * k, h * k; fs = boy * k
        while True:
            fnt = font(fs, kalin, italik, aile); sat = _sar(self.d, metin, fnt, Wp); lh = fs * aralik
            if (len(sat) * lh <= Hp and all(self.d.textlength(s, font=fnt) <= Wp for s in sat)) or fs <= en_kucuk: break
            fs -= 1
        top = len(sat) * lh
        y0 = Y + (Hp - top) / 2 if dikey == "orta" else Y
        for i, s in enumerate(sat):
            tw = self.d.textlength(s, font=fnt)
            xx = X + (Wp - tw) / 2 if hiza == "orta" else (X + Wp - tw if hiza == "sag" else X)
            self.d.text((xx, y0 + i * lh + (lh - fs) / 2), s, font=fnt, fill=renk)
        return fs / k

    def kaydet(self, yol):
        os.makedirs(os.path.dirname(yol), exist_ok=True)
        q = self.im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        q.save(yol, optimize=True); print("yazildi", yol)
        return yol


# ---------------- yazılı belge parçaları (gri çubuksuz) ----------------
def profil_karti(x, y, w, h, ad, renk, ikonlar, ikon_y=0.36, ikon_boy=0.24):
    """Gri çubuksuz profil kartı. Döner: (svg, ad_kutusu, metin_kutusu) — kutular (x,y,w,h)."""
    o = [rect(x, y, w, h, "#FFFFFF", rx=16, sw=3), rect(x, y, w * 0.34, h, renk, rx=16, sw=3)]
    o.append(kirp(f"opk_{ad}_{int(x)}_{int(y)}", x + 6, y + 6, w * 0.34 - 12, h - 12, K.kisi(ad, "on_duz", x + w * 0.17, y + h * 2.9, h * 3.2)))
    o.append(rect(x + w * 0.38, y + h * 0.05, w * 0.58, h * 0.17, renk, rx=10, sw=0.01).replace('stroke-width="0.01"', 'stroke-width="0" fill-opacity="0.25"'))
    for i, a in enumerate(ikonlar):
        o.append(K.ikon(a)(x + w * 0.47 + i * w * 0.2, y + h * ikon_y, h * ikon_boy))
    ad_k = (x + w * 0.40, y + h * 0.05, w * 0.54, h * 0.17)
    met_k = (x + w * 0.38, y + h * (ikon_y + ikon_boy / 2 + 0.05), w * 0.58, h * (1 - ikon_y - ikon_boy / 2 - 0.09))
    return "".join(o), ad_k, met_k
