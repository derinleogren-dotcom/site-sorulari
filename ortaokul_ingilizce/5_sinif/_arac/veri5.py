"""İngilizce 5 · veri taşıyan görseller (2. aşama). PIL ile 2x çizip küçültür; ikon/karakterler ingkit kütüphanesinden sprite.

Tüm koordinatlar 1600 genişlikli tuvalin pikselidir. Üreticiler cerceve.py düzeninde fn(yol) -> png döndürür.
  telefon_sohbet(baslik, mesajlar)       : sohbet ekranı; mesajlar [(kim, metin, saat|None, 'sol'|'sag')]
  eposta(kimden, kime, konu, govde)      : e-posta penceresi (gövde satır listesi)
  pano(baslik, satirlar, ...)            : mantar pano üstünde duyuru/afiş/kural listesi (ikonlu madde)
  tablo(basliklar, satirlar, ...)        : çizelge; hücre "✓"/"✗"/"ikon:ad"/metin
  kartlar(kartlar, sutun)                : profil/kulüp/bilgi kartları (ikon ya da kişi + satırlar)
  zaman_seridi(olaylar)                  : saat kadranı + ikon + etiket şeridi (günlük rutin)
  grafik(etiketler, degerler, ...)       : ikonlu sütun grafiği (eksen sayılı)
  isaretler(liste)                       : izin/yasak tabelaları
  kat_plani(odalar)                      : okul kat planı (oda adı + ikon)
  form(baslik, alanlar)                  : doldurulmuş form/kimlik kartı
"""
import os, io, sys, math, hashlib
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
import ingkit as K
import cairosvg

F = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
INK = "#1D2A33"; MAVI = "#3A7BD5"; ACIK = "#EAF2FB"; TURUNCU = "#F39C34"; YESIL = "#3E9E63"; KIRMIZI = "#D9493F"
KAGIT = "#FFFDF6"; MANTAR = "#C98F55"; GRI = "#8A949C"; SARI = "#FFE9A8"; MOR = "#7C5CC4"; PEMBE = "#E86A9A"
RENKLER = [MAVI, TURUNCU, YESIL, MOR, PEMBE, "#2BA6A6", KIRMIZI, "#8C6D46"]
SPR = "/tmp/ing5_sprite"; os.makedirs(SPR, exist_ok=True)
Z = 2   # süper örnekleme


def sprite(ad):
    """'kalemlik' gibi ikon ya da 'kisi:elif:on_duz' tam boy karakter. Saydam, sıkı kırpılmış RGBA."""
    yol = os.path.join(SPR, ad.replace(":", "__") + ".png")
    if not os.path.exists(yol):
        if ad.startswith("kisi:"):
            _, k, p = ad.split(":"); s = K.Sahne(1600, 1000); s.ekle(K.kisi(k, p, 800, 990, 980))
            W, H = 1600, 1000
        else:
            s = K.Sahne(800, 800); s.ekle(K.ikon(ad)(400, 400, 760)); W, H = 800, 800
        svg = s.svg()
        i = svg.find("<rect x=\"0\" y=\"0\"")
        if i >= 0: svg = svg[:i] + svg[svg.find("/>", i) + 2:]
        im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=W))).convert("RGBA")
        bb = im.split()[-1].getbbox()
        if bb: im = im.crop(bb)
        im.save(yol)
    return Image.open(yol)


class Tuval:
    def __init__(self, W=1600, H=1000, bg="#FFFFFF"):
        self.W, self.H = W, H
        self.im = Image.new("RGB", (W * Z, H * Z), bg); self.d = ImageDraw.Draw(self.im)

    def rect(self, x, y, w, h, fill=None, line=None, r=0, sw=3):
        self.d.rounded_rectangle([x * Z, y * Z, (x + w) * Z, (y + h) * Z], radius=r * Z, fill=fill, outline=line, width=int(sw * Z) if line else 0)

    def ellipse(self, cx, cy, rx, ry, fill=None, line=None, sw=3):
        self.d.ellipse([(cx - rx) * Z, (cy - ry) * Z, (cx + rx) * Z, (cy + ry) * Z], fill=fill, outline=line, width=int(sw * Z) if line else 0)

    def line(self, pts, color=INK, sw=3):
        self.d.line([(x * Z, y * Z) for x, y in pts], fill=color, width=int(sw * Z), joint="curve")

    def poly(self, pts, fill=None, line=None, sw=3):
        self.d.polygon([(x * Z, y * Z) for x, y in pts], fill=fill, outline=line, width=int(sw * Z) if line else 0)

    def font(self, s, b=False, dv=False):
        if dv: return ImageFont.truetype(FD if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", max(8, int(s * Z)))
        return ImageFont.truetype(FB if b else F, max(8, int(s * Z)))

    def _sar(self, metin, f, gen):
        out = []
        for par in str(metin).split("\n"):
            s = ""
            for k in par.split(" "):
                t = (s + " " + k).strip()
                if self.d.textlength(t, font=f) <= gen * Z or not s: s = t
                else: out.append(s); s = k
            out.append(s)
        return out

    def text(self, x, y, w, h, metin, size=40, b=False, color=INK, hiza="l", dikey="m", aralik=1.22, enaz=14):
        """Kutuya sar ve sığdır (punto küçülerek). Döndürür: kullanılan punto."""
        s = size; dv = any(0x2190 <= ord(c) <= 0x2BFF for c in str(metin))
        while True:
            f = self.font(s, b, dv); sat = self._sar(metin, f, w)
            if (len(sat) * s * aralik <= h and all(self.d.textlength(t, font=f) <= w * Z + 1 for t in sat)) or s <= enaz: break
            s -= 1
        lh = s * aralik; top = y + (h - lh * len(sat)) / 2 if dikey == "m" else (y if dikey == "u" else y + h - lh * len(sat))
        for i, t in enumerate(sat):
            tw = self.d.textlength(t, font=f) / Z
            xx = x if hiza == "l" else (x + (w - tw) / 2 if hiza == "c" else x + w - tw)
            self.d.text((xx * Z, (top + i * lh + (lh - s * 1.15) / 2) * Z), t, font=f, fill=color)
        return s

    def zengin(self, x, y, w, metin, size=34, color=INK, aralik=1.3):
        """'**Etiket:** değer' satırı (tek satır; kalın kısım ** arasında). Döndürür satır yüksekliği."""
        parcalar = []; kal = False
        for i, p in enumerate(str(metin).split("**")):
            if p: parcalar.append((p, i % 2 == 1))
        s = size
        while s > 12 and sum(self.d.textlength(p, font=self.font(s, b)) for p, b in parcalar) > w * Z: s -= 1
        xx = x
        for p, b in parcalar:
            f = self.font(s, b); self.d.text((xx * Z, y * Z), p, font=f, fill=color); xx += self.d.textlength(p, font=f) / Z
        return s * aralik

    def ikon(self, ad, cx, cy, boy, capa="m"):
        sp = sprite(ad); k = boy * Z / max(sp.size)
        sp = sp.resize((max(1, int(sp.width * k)), max(1, int(sp.height * k))), Image.LANCZOS)
        x = int(cx * Z - sp.width / 2); y = int(cy * Z - sp.height / 2) if capa == "m" else int(cy * Z - sp.height)
        self.im.paste(sp, (x, y), sp)

    def kisi(self, ad, cx, alt_y, boy, poz="on_duz", maxw=None):
        sp = sprite(f"kisi:{ad}:{poz}"); k = boy * Z / sp.height
        if maxw and sp.width * k > maxw * Z: k = maxw * Z / sp.width
        sp = sp.resize((max(1, int(sp.width * k)), max(1, int(sp.height * k))), Image.LANCZOS)
        self.im.paste(sp, (int(cx * Z - sp.width / 2), int(alt_y * Z - sp.height)), sp)

    def avatar(self, ad, cx, cy, r, renk="#FBE38E"):
        self.ellipse(cx, cy, r, r, fill=renk, line=INK, sw=2)
        sp = sprite(f"{ad}_on_duz")  # yuvarlak portre ikonu
        k = 2 * r * Z / max(sp.size); sp = sp.resize((int(sp.width * k), int(sp.height * k)), Image.LANCZOS)
        self.im.paste(sp, (int(cx * Z - sp.width / 2), int(cy * Z - sp.height / 2)), sp)

    def tik(self, cx, cy, s=26, ok=True):
        if ok: self.line([(cx - s * 0.8, cy), (cx - s * 0.2, cy + s * 0.6), (cx + s * 0.9, cy - s * 0.7)], YESIL, sw=s * 0.28)
        else:
            self.line([(cx - s * 0.65, cy - s * 0.65), (cx + s * 0.65, cy + s * 0.65)], KIRMIZI, sw=s * 0.26)
            self.line([(cx - s * 0.65, cy + s * 0.65), (cx + s * 0.65, cy - s * 0.65)], KIRMIZI, sw=s * 0.26)

    def saat(self, cx, cy, r, sa, dk, renk=MAVI):
        self.ellipse(cx, cy, r, r, fill="#FFFFFF", line=renk, sw=max(3, r * 0.09))
        for i in range(12):
            a = math.radians(i * 30 - 90); r1 = r * (0.78 if i % 3 else 0.7)
            self.line([(cx + r1 * math.cos(a), cy + r1 * math.sin(a)), (cx + r * 0.88 * math.cos(a), cy + r * 0.88 * math.sin(a))], INK, sw=max(2, r * (0.05 if i % 3 == 0 else 0.03)))
        am = math.radians(dk * 6 - 90); ah = math.radians((sa % 12 + dk / 60) * 30 - 90)
        self.line([(cx, cy), (cx + r * 0.5 * math.cos(ah), cy + r * 0.5 * math.sin(ah))], INK, sw=max(3, r * 0.09))
        self.line([(cx, cy), (cx + r * 0.76 * math.cos(am), cy + r * 0.76 * math.sin(am))], INK, sw=max(2, r * 0.055))
        self.ellipse(cx, cy, r * 0.07, r * 0.07, fill=INK)

    def yuz(self, cx, cy, r, duygu="mutlu"):
        """Basit yüz ifadesi: mutlu, uzgun, saskin, kizgin, yorgun, heyecanli."""
        self.ellipse(cx, cy, r, r, fill="#FFD54F", line="#B8860B", sw=max(2, r * 0.06))
        ey = cy - r * 0.2; ex = r * 0.35; er = r * 0.1
        if duygu == "yorgun":
            for sx in (-1, 1): self.line([(cx + sx * ex - er * 1.4, ey), (cx + sx * ex + er * 1.4, ey)], INK, max(2, r * 0.07))
        else:
            for sx in (-1, 1): self.ellipse(cx + sx * ex, ey, er, er * (1.5 if duygu in ("saskin", "heyecanli") else 1.2), fill=INK)
        my = cy + r * 0.38; mw = r * 0.45
        if duygu in ("mutlu", "heyecanli"):
            self.d.arc([(cx - mw) * Z, (my - mw * 0.9) * Z, (cx + mw) * Z, (my + mw * 0.5) * Z], 20, 160, fill=INK, width=int(max(3, r * 0.08) * Z))
            if duygu == "heyecanli": self.poly([(cx - mw * 0.8, my - mw * 0.1), (cx + mw * 0.8, my - mw * 0.1), (cx, my + mw * 0.45)], fill="#C0392B")
        elif duygu in ("uzgun", "kizgin"):
            self.d.arc([(cx - mw) * Z, (my - mw * 0.1) * Z, (cx + mw) * Z, (my + mw * 1.1) * Z], 200, 340, fill=INK, width=int(max(3, r * 0.08) * Z))
            if duygu == "uzgun": self.ellipse(cx + ex + er, ey + r * 0.3, er * 0.7, er * 1.1, fill="#4FA3E0")
            else:
                for sx in (-1, 1): self.line([(cx + sx * (ex + er * 1.6), ey - er * 2.4), (cx + sx * (ex - er * 1.2), ey - er * 1.3)], INK, max(3, r * 0.08))
        elif duygu == "saskin":
            self.ellipse(cx, my, r * 0.16, r * 0.2, fill=INK)
        else:
            self.line([(cx - mw * 0.7, my), (cx + mw * 0.7, my)], INK, max(3, r * 0.08))

    def kaydet(self, yol):
        p = yol if yol.endswith(".png") else yol + ".png"
        self.im.resize((self.W, self.H), Image.LANCZOS).save(p, optimize=True)
        return p


def _y(H):
    return H


# ------------------------------------------------------------------ şablonlar
def telefon_sohbet(baslik, mesajlar, alt=None, W=1600, H=1000, kisi=None, renk=MAVI):
    """mesajlar: [(gonderen, metin, saat, 'sol'|'sag')]. Telefon yatay değil; geniş ekran sohbet penceresi (tablet)."""
    def fn(yol):
        t = Tuval(W, H, "#F4F6F8")
        t.rect(40, 30, W - 80, H - 60, fill="#FFFFFF", line=INK, r=46, sw=4)
        t.rect(40, 30, W - 80, 120, fill=renk, r=46); t.rect(40, 110, W - 80, 40, fill=renk)
        if kisi: t.avatar(kisi, 130, 90, 44)
        t.text(200 if kisi else 90, 50, 900, 80, baslik, 44, True, "#FFFFFF")
        t.text(W - 420, 55, 330, 70, "online", 30, False, "#DCE9FA", hiza="r")
        y0, y1 = 175, H - (150 if alt else 70); n = len(mesajlar)
        uz = [max(1, len(m[1]) / 38) for m in mesajlar]; top = sum(u + 0.9 for u in uz)
        y = y0
        for (kim, m, saat, yan), u in zip(mesajlar, uz):
            bh = (y1 - y0) * (u + 0.9) / top - 16; bw = W * 0.62
            x = 90 if yan == "sol" else W - 90 - bw
            t.rect(x, y, bw, bh, fill="#EEF1F4" if yan == "sol" else "#D7F0CF", line="#C5CCD3", r=24, sw=2)
            ust = min(40, bh * 0.3)
            if kim: t.text(x + 24, y + 8, bw * 0.7, ust, kim, 30, True, renk if yan == "sol" else YESIL)
            if saat: t.text(x + bw - 160, y + bh - 42, 140, 36, saat, 24, False, GRI, hiza="r")
            t.text(x + 24, y + 8 + (ust if kim else 0), bw - 48, bh - 16 - (ust if kim else 0) - (26 if saat else 0), m, 40)
            y += bh + 16
        if alt:
            t.rect(90, H - 130, W - 180, 70, fill="#F4F6F8", line="#C5CCD3", r=35, sw=2)
            t.text(120, H - 125, W - 240, 60, alt, 32, False, GRI)
        return t.kaydet(yol)
    return fn


def eposta(kimden, kime, konu, govde, W=1600, H=1000, ikonlar=()):
    def fn(yol):
        t = Tuval(W, H, "#EEF2F6")
        t.rect(40, 30, W - 80, H - 60, fill="#FFFFFF", line=INK, r=20, sw=4)
        t.rect(40, 30, W - 80, 70, fill="#5A6B7B", r=20); t.rect(40, 80, W - 80, 20, fill="#5A6B7B")
        for i, c in enumerate(("#FF6159", "#FFBD2E", "#28C941")): t.ellipse(85 + i * 40, 65, 13, 13, fill=c)
        t.text(220, 38, 800, 55, "New message", 32, True, "#FFFFFF")
        y = 120
        for et, de in (("From:", kimden), ("To:", kime), ("Subject:", konu)):
            t.text(80, y, 190, 56, et, 34, True, GRI); t.text(270, y, W - 400, 56, de, 36, et == "Subject:")
            y += 62; t.line([(80, y - 4), (W - 80, y - 4)], "#DDE2E7", 2)
        gx = W - 80 - (300 if ikonlar else 0)
        t.text(80, y + 20, gx - 120, H - y - 90, "\n".join(govde), 46, dikey="u", aralik=1.38)
        for i, a in enumerate(ikonlar): t.ikon(a, W - 230, y + 120 + i * 230, 190)
        return t.kaydet(yol)
    return fn


def pano(baslik, satirlar, W=1600, H=1000, renk=MAVI, ikonlar=None, kagit=KAGIT, alt=None, mantar=True, numara=False, punto=40):
    """Duyuru/afiş/kural panosu. satirlar: metin ya da (ikon_adi, metin). ikonlar: başlığın iki yanında süs değil, içerik ikonu."""
    def fn(yol):
        t = Tuval(W, H, "#FFFFFF")
        if mantar:
            t.rect(10, 10, W - 20, H - 20, fill=MANTAR, line="#7A5230", r=18, sw=10)
            for i in range(0, 400):
                import random
                r = random.Random(i); t.ellipse(r.uniform(30, W - 30), r.uniform(30, H - 30), 2.2, 2.2, fill="#B07A45")
            x0, y0, w0, h0 = 70, 60, W - 140, H - 120
        else:
            x0, y0, w0, h0 = 30, 20, W - 60, H - 40
        t.rect(x0 + 8, y0 + 10, w0, h0, fill="#00000022" if False else "#9C6B3E" if mantar else "#D9DEE3", r=10)
        t.rect(x0, y0, w0, h0, fill=kagit, line="#9AA3AD", r=10, sw=2)
        if mantar:
            for px in (x0 + 40, x0 + w0 - 40): t.ellipse(px, y0 + 22, 14, 14, fill=KIRMIZI, line="#7A1E18", sw=2)
        t.rect(x0 + 30, y0 + 40, w0 - 60, 100, fill=renk, r=14)
        t.text(x0 + 50, y0 + 45, w0 - 100, 90, baslik, 56, True, "#FFFFFF", hiza="c")
        ya = y0 + 165; yb = y0 + h0 - (90 if alt else 25); n = len(satirlar); sh = (yb - ya) / max(n, 1)
        for i, s in enumerate(satirlar):
            yy = ya + i * sh
            if isinstance(s, (tuple, list)):
                ik, m = s
                if ik and ik.startswith(("✓", "✗")):
                    t.tik(x0 + 85, yy + sh / 2, min(30, sh * 0.3), ik == "✓")
                elif ik: t.ikon(ik, x0 + 85, yy + sh / 2, min(sh * 0.86, 110))
                t.text(x0 + 160, yy, w0 - 200, sh, m, punto)
            else:
                pre = f"{i + 1}. " if numara else ""
                t.text(x0 + 60, yy, w0 - 120, sh, pre + s, punto)
        if alt: t.text(x0 + 40, y0 + h0 - 85, w0 - 80, 70, alt, 32, True, renk, hiza="c")
        return t.kaydet(yol)
    return fn


def tablo(basliklar, satirlar, W=1600, H=1000, baslik=None, renk=MAVI, sol_gen=None, punto=36, ikon_baslik=None, satir_ikon=None, vurgu=None):
    """satirlar: [[hücre...]]; hücre: metin | '✓' | '✗' | 'ikon:ad' | '' . ikon_baslik: başlık hücreleri üstüne ikon adları.
    satir_ikon: her satırın ilk hücresine (adın soluna) ikon/kisi portresi (ör. 'ali' → avatar)."""
    def fn(yol):
        t = Tuval(W, H, "#FFFFFF")
        x0, y0 = 30, 20
        if baslik:
            t.text(x0, y0, W - 60, 70, baslik, 46, True, renk, hiza="c"); y0 += 85
        nc = len(basliklar); nr = len(satirlar)
        sg = sol_gen or (W - 60) / nc; dg = (W - 60 - sg) / max(1, nc - 1)
        gen = [sg] + [dg] * (nc - 1)
        bh = 150 if ikon_baslik else 80
        rh = (H - 20 - y0 - bh) / nr
        xs = [x0]; [xs.append(xs[-1] + g) for g in gen]
        t.rect(x0, y0, W - 60, bh, fill=renk, r=12)
        for c, b in enumerate(basliklar):
            if ikon_baslik and ikon_baslik[c]:
                t.ikon(ikon_baslik[c], xs[c] + gen[c] / 2, y0 + 50, 80)
                t.text(xs[c] + 6, y0 + 92, gen[c] - 12, 54, b, 32, True, "#FFFFFF", hiza="c")
            else:
                t.text(xs[c] + 8, y0 + 6, gen[c] - 16, bh - 12, b, 36, True, "#FFFFFF", hiza="c")
        for r, sat in enumerate(satirlar):
            y = y0 + bh + r * rh
            t.rect(x0, y, W - 60, rh, fill=(ACIK if r % 2 == 0 else "#FFFFFF") if not (vurgu and r in vurgu) else SARI)
            for c, h in enumerate(sat):
                cx, cy = xs[c] + gen[c] / 2, y + rh / 2
                if h in ("✓", "✗"): t.tik(cx, cy, min(30, rh * 0.32), h == "✓")
                elif isinstance(h, str) and h.startswith("ikon:"):
                    t.ikon(h[5:], cx, cy, min(rh * 0.82, gen[c] * 0.8))
                elif isinstance(h, str) and h.startswith("yuz:"):
                    t.yuz(cx, cy, min(rh * 0.4, 70), h[4:])
                elif isinstance(h, str) and h.startswith("saat:"):
                    sa, dk = map(int, h[5:].split(":")); t.saat(cx, cy, min(rh * 0.42, 60), sa, dk)
                else:
                    if c == 0 and satir_ikon and satir_ikon[r]:
                        ar = min(rh * 0.38, 46)
                        if satir_ikon[r].startswith("ikon:"): t.ikon(satir_ikon[r][5:], xs[0] + ar + 12, cy, 2 * ar)
                        else: t.avatar(satir_ikon[r], xs[0] + ar + 12, cy, ar)
                        t.text(xs[0] + 2 * ar + 24, y + 4, gen[0] - 2 * ar - 30, rh - 8, h, punto, True)
                    else:
                        t.text(xs[c] + 12, y + 4, gen[c] - 24, rh - 8, h, punto, c == 0, hiza="l" if c == 0 else "c")
        for x in xs[1:-1]: t.line([(x, y0 + bh), (x, y0 + bh + nr * rh)], "#C9D3DD", 2)
        t.rect(x0, y0, W - 60, bh + nr * rh, line="#7D8B97", r=12, sw=3)
        return t.kaydet(yol)
    return fn


def kartlar(kart, sutun=None, W=1600, H=None, punto=34, ikon_boy=None):
    """kart: dict(baslik, ikon|kisi|avatar, satirlar=[str], renk, etiket(sol üst rozet)). H=None: yükseklik içeriğe göre."""
    def fn(yol):
        n = len(kart); sut = sutun or n; sat = math.ceil(n / sut)
        g = 24; cw = (W - g * (sut + 1)) / sut
        if H is None:
            gorselli = any(k.get("ikon") or k.get("avatar") or k.get("kisi") for k in kart)
            ib0 = (ikon_boy or min(cw * 0.5, 230)) if gorselli else -10
            ns = max(len(k.get("satirlar", [])) for k in kart)
            ch = 92 + ib0 + 14 + (punto * 3.2 if ns == 1 else ns * punto * 1.9) + 22
            HH = int(ch * sat + g * (sat + 1))
        else:
            HH = H; ch = (H - g * (sat + 1)) / sat
        t = Tuval(W, HH, "#FFFFFF")
        for i, k in enumerate(kart):
            r_, c_ = divmod(i, sut); x = g + c_ * (cw + g); y = g + r_ * (ch + g)
            rk = k.get("renk", RENKLER[i % len(RENKLER)])
            t.rect(x + 6, y + 8, cw, ch, fill="#D9DEE3", r=22)
            t.rect(x, y, cw, ch, fill="#FFFFFF", line=rk, r=22, sw=5)
            t.rect(x, y, cw, 78, fill=rk, r=22); t.rect(x, y + 50, cw, 28, fill=rk)
            t.text(x + 16, y + 6, cw - 32, 66, k.get("baslik", ""), 40, True, "#FFFFFF", hiza="c")
            ib = ikon_boy or (min(cw * 0.5, 230) if H is None else min(cw * 0.55, ch * 0.36))
            iy = y + 92
            if k.get("ikon"): t.ikon(k["ikon"], x + cw / 2, iy + ib / 2, ib)
            elif k.get("avatar"): t.avatar(k["avatar"], x + cw / 2, iy + ib / 2, ib / 2)
            elif k.get("kisi"): t.kisi(k["kisi"], x + cw / 2, iy + ib, ib, k.get("poz", "on_duz"), maxw=cw - 40)
            else: ib = -10
            if k.get("etiket"):
                t.ellipse(x + 44, y + 120, 34, 34, fill=SARI, line=INK, sw=2); t.text(x + 10, y + 90, 68, 60, k["etiket"], 34, True, hiza="c")
            sy = iy + ib + 14; satirlar = k.get("satirlar", [])
            if satirlar:
                sh = min((y + ch - 16 - sy) / len(satirlar), punto * (3.2 if len(satirlar) == 1 else 1.9))
                for j, s in enumerate(satirlar):
                    if s.startswith("**") and s.endswith("**") and s.count("**") == 2:
                        t.text(x + 22, sy + j * sh, cw - 44, sh, s.strip("*"), punto, True, hiza=k.get("hiza", "c"))
                    elif "**" in s:
                        t.zengin(x + 22, sy + j * sh + (sh - punto * 1.15) / 2, cw - 44, s, punto)
                    else:
                        t.text(x + 22, sy + j * sh, cw - 44, sh, s, punto, hiza=k.get("hiza", "c"))
        return t.kaydet(yol)
    return fn


def zaman_seridi(olaylar, W=1600, H=640, baslik=None, renk=MAVI, ikon_oran=0.3):
    """olaylar: [(saat 'h:mm' | None, ikon|None, etiket)]; analog saat + ikon + etiket sütunları, oklarla bağlı."""
    def fn(yol):
        t = Tuval(W, H, "#FFFFFF"); y0 = 10
        if baslik: t.text(20, 8, W - 40, 70, baslik, 44, True, renk, hiza="c"); y0 = 85
        n = len(olaylar); g = 20; cw = (W - g * (n + 1)) / n; ch = H - y0 - 15
        for i, (s, ik, e) in enumerate(olaylar):
            x = g + i * (cw + g)
            t.rect(x, y0, cw, ch, fill="#F7FAFD", line=renk, r=20, sw=3)
            yy = y0 + 12
            if s:
                sa, dk = map(int, s.split(":")); r = min(cw * 0.3, ch * 0.17)
                t.saat(x + cw / 2, yy + r, r, sa, dk, renk); yy += 2 * r + 10
            if ik:
                ib = min(cw * 0.75, ch * ikon_oran); t.ikon(ik, x + cw / 2, yy + ib / 2, ib); yy += ib + 8
            t.text(x + 10, yy, cw - 20, y0 + ch - yy - 8, e, 34, True, hiza="c")
            if i < n - 1:
                ax = x + cw + 2; ay = y0 + ch / 2
                t.poly([(ax, ay - 12), (ax + g - 4, ay), (ax, ay + 12)], fill=renk)
        return t.kaydet(yol)
    return fn


def grafik(etiketler, degerler, maks, adim, W=1600, H=1000, baslik=None, ikonlar=None, renkler=None, eksen="students", yatay=False):
    """İkonlu sütun grafiği. eksen: y ekseni başlığı."""
    def fn(yol):
        t = Tuval(W, H, "#FFFFFF"); y0 = 20
        if baslik: t.text(20, 10, W - 40, 70, baslik, 44, True, INK, hiza="c"); y0 = 95
        gx0, gx1 = 170, W - 40; gy0, gy1 = y0 + 50, H - (190 if ikonlar else 110)
        t.text(gx0 + 10, gy0 - 52, 400, 40, eksen, 28, True, GRI)
        for v in range(0, maks + 1, adim):
            yy = gy1 - (gy1 - gy0) * v / maks
            t.line([(gx0, yy), (gx1, yy)], "#DDE3E8", 2); t.text(60, yy - 22, 95, 44, str(v), 32, hiza="r")
        n = len(degerler); bw = (gx1 - gx0) / n
        for i, v in enumerate(degerler):
            cx = gx0 + bw * (i + 0.5); top = gy1 - (gy1 - gy0) * v / maks
            rk = (renkler or RENKLER)[i % len(renkler or RENKLER)]
            t.rect(cx - bw * 0.3, top, bw * 0.6, gy1 - top, fill=rk, r=8)
            if ikonlar and ikonlar[i]: t.ikon(ikonlar[i], cx, gy1 + 58, 96)
            t.text(cx - bw / 2 + 4, H - (82 if ikonlar else 100), bw - 8, 75 if ikonlar else 90, etiketler[i], 36, True, hiza="c")
        t.line([(gx0, gy0 - 10), (gx0, gy1), (gx1, gy1)], INK, 4)
        return t.kaydet(yol)
    return fn


def isaretler(liste, W=1600, H=560, punto=34):
    """liste: [(ikon, izin_mi, etiket|None)] — yeşil çember izin, kırmızı çapraz yasak."""
    def fn(yol):
        t = Tuval(W, H, "#FFFFFF"); n = len(liste); cw = W / n
        for i, (ik, ok, e) in enumerate(liste):
            cx = cw * (i + 0.5); r = min(cw * 0.38, H * 0.33); cy = 20 + r
            t.rect(cx - cw * 0.46, 8, cw * 0.92, H - 16, fill="#FFFFFF", line="#C9D3DD", r=18, sw=3)
            t.ellipse(cx, cy, r, r, fill="#FFFFFF", line=YESIL if ok else KIRMIZI, sw=r * 0.13)
            t.ikon(ik, cx, cy, r * 1.15)
            if not ok:
                a = math.radians(45); t.line([(cx - r * 0.72, cy - r * 0.72), (cx + r * 0.72, cy + r * 0.72)], KIRMIZI, r * 0.13)
            if e: t.text(cx - cw * 0.44, cy + r + 10, cw * 0.88, H - cy - r - 24, e, punto, True, hiza="c")
        return t.kaydet(yol)
    return fn


def kat_plani(odalar, sutun=4, W=1600, H=1000, baslik=None, koridor="CORRIDOR", isaret=None):
    """odalar: [(ad, ikon)] üst sıra + alt sıra; ortada koridor. isaret: {indeks: 'You are here'} gibi."""
    def fn(yol):
        t = Tuval(W, H, "#FFFFFF"); y0 = 20
        if baslik: t.text(20, 10, W - 40, 70, baslik, 44, True, MAVI, hiza="c"); y0 = 90
        sat = math.ceil(len(odalar) / sutun); kh = 110
        rh = (H - y0 - 20 - kh) / 2; cw = (W - 40) / sutun
        t.rect(20, y0, W - 40, H - y0 - 20, fill="#FAF7F0", line=INK, r=6, sw=6)
        ky = y0 + rh; t.rect(24, ky, W - 48, kh, fill="#E9E4D8")
        t.text(20, ky, W - 40, kh, koridor, 40, True, GRI, hiza="c")
        for i, (ad, ik) in enumerate(odalar):
            r_, c_ = divmod(i, sutun); x = 20 + c_ * cw; y = y0 if r_ == 0 else ky + kh
            t.rect(x, y, cw, rh, line=INK, sw=4)
            if ik: t.ikon(ik, x + cw / 2, y + rh * 0.42, min(cw, rh) * 0.5)
            if ad: t.text(x + 10, y + rh * 0.72, cw - 20, rh * 0.26, ad, 36, True, hiza="c")
            dx = x + cw / 2; dy = y + rh if r_ == 0 else y
            t.rect(dx - 40, dy - 5, 80, 10, fill="#FAF7F0")
            if isaret and i in isaret:
                t.rect(x + 12, y + 12, cw - 24, 52, fill=KIRMIZI, r=26); t.text(x + 20, y + 14, cw - 40, 48, isaret[i], 30, True, "#FFFFFF", hiza="c")
        return t.kaydet(yol)
    return fn


def form(baslik, alanlar, W=1600, H=1000, renk=MAVI, foto=None, ikon=None, punto=40):
    """alanlar: [(etiket, deger)]; deger '' ise boş çizgi kalır (öğrenci doldurur)."""
    def fn(yol):
        t = Tuval(W, H, "#EEF2F6")
        t.rect(60, 30, W - 120, H - 60, fill="#FFFFFF", line=renk, r=26, sw=6)
        t.rect(60, 30, W - 120, 110, fill=renk, r=26); t.rect(60, 110, W - 120, 30, fill=renk)
        t.text(100, 38, W - 200, 95, baslik, 52, True, "#FFFFFF", hiza="c")
        sag = 0
        if foto: t.rect(W - 420, 180, 300, 340, fill="#FBE38E", line=INK, r=12, sw=3); t.kisi(foto, W - 270, 518, 330); sag = 340
        if ikon: t.ikon(ikon, W - 270, 350, 280); sag = 340
        n = len(alanlar); y0 = 175; sh = (H - 80 - y0) / n
        for i, (e, v) in enumerate(alanlar):
            y = y0 + i * sh
            t.text(110, y, 360, sh, e if e[-1:] in "?:…" else e + ":", punto, True, GRI)
            t.line([(470, y + sh * 0.78), (W - 130 - sag, y + sh * 0.78)], "#B8C2CC", 2)
            if v: t.text(480, y, W - 610 - sag, sh, v, punto + 2, dikey="m")
        return t.kaydet(yol)
    return fn


def birlestir(*fnler, yon="yatay", W=1600):
    """Birkaç görseli yan yana/alt alta tek PNG yapar (ör. sohbet + tablo)."""
    def fn(yol):
        ims = []
        for i, f in enumerate(fnler):
            p = f(yol + f"_p{i}"); ims.append(Image.open(p).convert("RGB")); os.remove(p)
        if yon == "yatay":
            h = min(im.height for im in ims); ims = [im.resize((int(im.width * h / im.height), h)) for im in ims]
            out = Image.new("RGB", (sum(im.width for im in ims) + 20 * (len(ims) - 1), h), "#FFFFFF"); x = 0
            for im in ims: out.paste(im, (x, 0)); x += im.width + 20
        else:
            w = W; ims = [im.resize((w, int(im.height * w / im.width))) for im in ims]
            out = Image.new("RGB", (w, sum(im.height for im in ims) + 20 * (len(ims) - 1)), "#FFFFFF"); y = 0
            for im in ims: out.paste(im, (0, y)); y += im.height + 20
        if out.width != W: out = out.resize((W, int(out.height * W / out.width)), Image.LANCZOS)
        out.save(yol + ".png", optimize=True); return yol + ".png"
    return fn
