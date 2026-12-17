"""Türkçe 5 vektör görsellerini soru setine bağlar: PNG'yi set/gorseller/ içine kopyalar,
panel görsellerinde sol üst boş karelere 1, 2, 3, 4 yazar (yerleşim görsel boyutundan hesaplanır, kare beyaz değilse yazmaz)."""
import os
from PIL import Image, ImageDraw, ImageFont
G = "/mnt/project-files/gorseller/turkce/5/"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def _kareler(w, h):
    k = w / 1600; H = h / k
    adaylar = []
    for n in (2, 3):
        pw = (1600 - (n + 1) * 24) / n; ph = pw * 760 / 800
        if abs(H - (ph + 48)) < 6: adaylar = [(24 + i * (pw + 24) + 14, 24 + 14, pw * .1) for i in range(n)]
    pw = (1600 - 72) / 2; ph = pw * 760 / 800
    if abs(H - (2 * ph + 72)) < 6: adaylar = [(24 + (i % 2) * (pw + 24) + 14, 24 + (i // 2) * (ph + 24) + 14, 70) for i in range(4)]
    return [(x * k, y * k, q * k) for x, y, q in adaylar]

def bagla(kaz, v, set_klasor, etiket=True, adlar=None, kareler=None):
    """kareler: 1600 genişlik ölçeğinde [(x, y, boy) ...] ya da [(x, y, w, h) ...]; verilirse otomatik bulma yerine kullanılır."""
    onek = "T5_" + kaz.split(".")[1] + kaz.split(".")[3]
    src = os.path.join(G, kaz, f"{onek}_{v}.png")
    if not os.path.exists(src): src = os.path.join("/home/user/yerel_gorsel/turkce/5", kaz, f"{onek}_{v}.png")
    os.makedirs(os.path.join(set_klasor, "gorseller"), exist_ok=True)
    ad = f"{onek}_{v}.png"; dst = os.path.join(set_klasor, "gorseller", ad)
    im = Image.open(src).convert("RGB")
    if etiket:
        d = ImageDraw.Draw(im)
        k = im.size[0] / 1600
        kl = [(q[0] * k, q[1] * k, q[2] * k, (q[3] if len(q) > 3 else q[2]) * k) for q in kareler] if kareler else [(x, y, s, s) for x, y, s in _kareler(*im.size)]
        for i, (x, y, s, sh) in enumerate(kl):
            px = im.getpixel((int(x + s / 2), int(y + sh / 2)))
            if min(px) < 235: continue
            t = (adlar or ["1", "2", "3", "4", "5", "6"])[i]
            d.text((x + s / 2, y + sh / 2 + 2), t, font=ImageFont.truetype(FONT, int(min(s, sh) * .72)), fill="black", anchor="mm")
    im.save(dst, optimize=True)
    return f"gorseller/{ad}"

def cizim(kaz, v, tarif):
    onek = "T5_" + kaz.split(".")[1] + kaz.split(".")[3]
    return {"tur": "resim", "tarif": tarif, "durum": "cizildi", "cizen": "vektorkit (karma yol)", "kaynak": f"gorseller/turkce/5/{kaz}/{onek}_{v}.png"}
