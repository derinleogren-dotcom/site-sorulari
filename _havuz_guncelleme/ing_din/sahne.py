"""Gemini/ChatGPT sahnesini (sahne/<kod>.jpg) soruya yerleştirir; balon, ad, panel etiketi ve saati kod yazar.
Yama içinde:  g=lambda y: S(y, "ING8_E81L1_T10", balon(x, y, w, h, "metin", uc=(x, y)), etiket(x, y, "I"), saat(x, y, r, 9, 20))
Yazı, 64 mm sütunda okunacak boydadır (46-58 px); sığmazsa hata verir, balonu büyüt ya da sahnenin üstüne tavan ekle (tavan=0.3).
Koordinatlar görselin 0-1 oranlarıdır; S(..., kirp=(sol, üst, sağ, alt)) kenar boşluğunu atar (koordinatlar kırpılmış görsele göre)."""
import base64, io, math, os
from PIL import Image, ImageDraw, ImageFont
B = os.path.dirname(os.path.abspath(__file__)); GEN = 1400
_F = "/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf"
MUR = (29, 42, 51)


def _font(boy, kalin=False): return ImageFont.truetype(_F % ("Bold" if kalin else "Regular"), boy)


def _sar(d, metin, f, gen):
    out = []
    for par in metin.split("\n"):
        s = ""
        for k in par.split():
            t = (s + " " + k).strip()
            if d.textlength(t, font=f) <= gen or not s: s = t
            else: out.append(s); s = k
        out.append(s)
    return out


def balon(x, y, w, h, metin, uc=None, boy=58): return ("balon", x, y, w, h, metin, uc, boy)
def etiket(x, y, metin, boy=54, zemin=(255, 255, 255)): return ("etiket", x, y, metin, boy, zemin)
def saat(x, y, r, sa, dk): return ("saat", x, y, r, sa, dk)


def S(yol, kod, *ogeler, kirp=None, tavan=0):
    im = Image.open(os.path.join(B, "sahne", kod + ".jpg")).convert("RGB")
    if kirp: im = im.crop(tuple(round(k * b) for k, b in zip(kirp, im.size * 2)))
    im = im.resize((GEN, round(im.height * GEN / im.width)), Image.LANCZOS)
    if tavan:                                                        # balonlar için görselin üstüne kendi üst renginde boşluk
        y = Image.new("RGB", (GEN, round(im.height * (1 + tavan))), im.getpixel((GEN // 2, 4))); y.paste(im, (0, y.height - im.height)); im = y
    W, H = im.size; d = ImageDraw.Draw(im)
    for o in ogeler:
        if o[0] == "balon":
            _, x, y, w, h, m, uc, boy = o; x0, y0, x1, y1 = x * W, y * H, (x + w) * W, (y + h) * H
            d.rounded_rectangle((x0, y0, x1, y1), 28, fill="white", outline=MUR, width=3)
            if uc:
                ux, uy = uc[0] * W, uc[1] * H
                if y0 < uy < y1:                                     # uç balonun yanında: kuyruk yan kenardan çıkar
                    m0 = min(max(uy, y0 + 50), y1 - 50); kx = x1 if ux > x1 else x0; s = -1 if ux > x1 else 1
                    a, c, ic = (kx, m0 - 18), (kx, m0 + 18), [(kx + 3 * s, m0 - 18), (kx + 3 * s, m0 + 18)]
                else:
                    m0 = min(max(ux, x0 + 60), x1 - 60); ky = y1 if uy > y1 else y0; s = -1 if uy > y1 else 1
                    a, c, ic = (m0 - 20, ky), (m0 + 20, ky), [(m0 - 20, ky + 3 * s), (m0 + 20, ky + 3 * s)]
                d.polygon(ic + [(ux, uy)], fill="white"); d.line([a, (ux, uy), c], fill=MUR, width=3)
            while True:
                f = _font(boy); sat = _sar(d, m, f, x1 - x0 - 36)
                if len(sat) * boy * 1.15 <= y1 - y0 - 24 and all(d.textlength(s, font=f) <= x1 - x0 - 36 for s in sat): break
                boy -= 1
                if boy < 46: raise ValueError(f"{kod}: balona sığmıyor: {m}")
            ty = (y0 + y1) / 2 - len(sat) * boy * 1.15 / 2
            for i, s in enumerate(sat): d.text(((x0 + x1) / 2 - d.textlength(s, font=f) / 2, ty + i * boy * 1.15), s, font=f, fill=MUR)
        elif o[0] == "etiket":
            _, x, y, m, boy, zem = o; f = _font(boy, True); g = d.textlength(m, font=f)
            if zem: d.rounded_rectangle((x * W - g / 2 - 14, y * H - boy * .75, x * W + g / 2 + 14, y * H + boy * .75), 10, fill=zem)
            d.text((x * W, y * H), m, font=f, fill=MUR, anchor="mm")
        elif o[0] == "saat":
            _, x, y, r, sa, dk = o; cx, cy, r = x * W, y * H, r * W
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill="white", outline=(125, 130, 135), width=max(5, round(r * .12)))
            for i in range(12):
                a = math.radians(i * 30); k = .68 if i % 3 == 0 else .75
                d.line((cx + r * k * math.sin(a), cy - r * k * math.cos(a), cx + r * .83 * math.sin(a), cy - r * .83 * math.cos(a)), fill=MUR, width=3)
            for ac, uz, kal in ((sa % 12 * 30 + dk * .5, .42, 7), (dk * 6, .64, 4)):
                a = math.radians(ac); d.line((cx, cy, cx + r * uz * math.sin(a), cy - r * uz * math.cos(a)), fill=MUR, width=kal)
            d.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=MUR)
    if yol.endswith(".svg"):                                         # Din havuzu SVG adı bekler: görsel SVG'nin içine gömülür
        b = io.BytesIO(); im.save(b, "JPEG", quality=88, optimize=True)
        with open(yol, "w", encoding="utf-8") as f: f.write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><image width="{W}" height="{H}" xlink:href="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"/></svg>')
        return
    im.convert("P", palette=Image.ADAPTIVE, colors=200).save(yol)
