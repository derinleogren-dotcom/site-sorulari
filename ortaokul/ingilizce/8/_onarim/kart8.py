"""8. sınıf İngilizce · 2. aşama (faz2) veri taşıyan görsel kiti.
Her fonksiyon (GD, n, ...) alır, gorseller/NN.png yazar ve "NN.png" döndürür.
Sahne parçaları ingkit/vektorkit kütüphanesinden, yazılar PIL ile (gk.Tuval.yaz) basılır: gri çubuk yok,
çözüm için gereken veri (mesaj, saat, sayı, tablo, etiket) görselin içindedir.
"""
import sys, os, math
BURA = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.normpath(os.path.join(BURA, "..", "..", "..", "..", "ortaokul_ingilizce", "7_sinif", "_onarim")),
           "/home/user/site-sorulari/ortaokul_ingilizce/7_sinif/_onarim"):
    if os.path.exists(os.path.join(_p, "gk.py")):
        sys.path.insert(0, _p); break
from gk import *          # Tuval, font, K, P, rect, circle, ellipse, line, f, kirp
from gk import _sar
from PIL import Image, ImageDraw

BEYAZ = "#FFFFFF"
KOY = (29, 42, 51)
GRI_YAZI = (95, 105, 115)
AC = {"mavi": "#E3EFF9", "sari": "#FFF6D6", "yesil": "#E4F2DE", "turuncu": "#FDEBD9", "mor": "#EEE7F7", "kirmizi": "#FBE3E1", "gri": "#F2F3F5"}


def _ad(GD, n): return os.path.join(GD, f"{n:02d}.png") if isinstance(n, int) else os.path.join(GD, n)
def _don(n): return f"{n:02d}.png" if isinstance(n, int) else n
def hex2rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def avatar(ad, cx, cy, d, zemin=None):
    """Yuvarlak portre (kütüphane karakteri). ad: 'elif', 'can', ... ya da ikon adı."""
    if ad is None: return ""
    if ad.startswith("ikon:"):
        return circle(cx, cy, d / 2, zemin or P["acik_sari"], sw=2.5) + K.ikon(ad[5:])(cx, cy, d * 0.62)
    cid = f"av_{ad}_{int(cx)}_{int(cy)}"
    ic = K.kisi(ad, "on_duz", cx, cy + d * 1.55, d * 2.3)
    return (circle(cx, cy, d / 2, zemin or P["acik_sari"], sw=2.5) +
            f'<clipPath id="{cid}"><circle cx="{f(cx)}" cy="{f(cy)}" r="{f(d/2-2)}"/></clipPath><g clip-path="url(#{cid})">{ic}</g>' +
            circle(cx, cy, d / 2, "none", sw=2.5))


def tik(cx, cy, r): return K.isaret(cx, cy, r, "tik")
def carpi(cx, cy, r): return K.isaret(cx, cy, r, "carpi")


def ikon(ad, cx, cy, boy):
    try:
        return K.ikon(ad)(cx, cy, boy)
    except Exception:
        return ""


_DD = ImageDraw.Draw(Image.new("RGB", (10, 10)))


def satir_say(metin, boy, w, kalin=False):
    """W=1600 ölçeğinde (k=1) metnin sarılınca kaç satır tuttuğu."""
    return len(_sar(_DD, metin, font(boy, kalin), w))


def _olc(c, metin, boy, w, kalin=False):
    """Yazının satır sayısını (sarılınca) hesaplar."""
    fnt = font(boy * c.k, kalin); return len(_sar(c.d, metin, fnt, w * c.k))


# ------------------------------------------------------------------ telefon sohbeti
def telefon(GD, n, kisi_adi, mesajlar, avatar_ad=None, sahip=None, saat="", baslik_alt="online", W=1600, H=None, grup=False,
            yanina=None, not_=None, gen=None):
    """Akıllı telefon sohbet ekranı. mesajlar: [(yan 'sol'|'sag', metin, saat_str_or_None, ad_or_None)].
    yanina: ekranın yanında duran karakter (ad). not_: telefonun yanında küçük not kartı (başlık, metin)."""
    if H is None:   # mesaj yüksekliğine göre ekran boyu (boşluk kalmasın)
        _tw = W * (gen or (0.56 if not (yanina or not_) else 0.5)); _bw = _tw * 0.9 * 0.78
        _top = sum((satir_say(m[1], 36, _bw - 36) + (1 if (grup and len(m) > 3 and m[3] and m[0] == "sol") else 0)) * 36 * 1.3 + 22 + 36 * 0.8 + 14 for m in mesajlar)
        H = int(min(1150, max(620 if not not_ else 700, (_top + 40) / (0.96 * 0.92 * 0.775))))
    c = Tuval(W, H)
    tw = W * (gen or (0.56 if not (yanina or not_) else 0.5))
    tx = (W - tw) / 2 if not (yanina or not_) else W * 0.03
    ty = H * 0.02; th = H * 0.96
    c.ekle(rect(0, 0, W, H, "#F4F7FA", sw=0.01))
    c.ekle(rect(tx, ty, tw, th, "#2E3440", rx=tw * 0.11, sw=3))
    ex, ey, ew, eh = tx + tw * 0.05, ty + th * 0.04, tw * 0.9, th * 0.92
    c.ekle(rect(ex, ey, ew, eh, "#ECE5DD", rx=tw * 0.06, sw=1))
    c.ekle(rect(ex, ey, ew, eh * 0.11, "#2F7D6D", rx=tw * 0.06, sw=0.01), rect(ex, ey + eh * 0.06, ew, eh * 0.05, "#2F7D6D", sw=0.01))
    c.ekle(avatar(avatar_ad, ex + ew * 0.13, ey + eh * 0.055, eh * 0.075) if avatar_ad else "")
    c.ekle(rect(ex, ey + eh * 0.92, ew, eh * 0.08, "#F7F7F7", sw=0.01), rect(ex + ew * 0.05, ey + eh * 0.935, ew * 0.72, eh * 0.05, BEYAZ, rx=20, sw=1.5),
           circle(ex + ew * 0.88, ey + eh * 0.96, eh * 0.03, "#2F7D6D", sw=0.01))
    if yanina:
        c.ekle(K.kisi(yanina, "on_duz", W * 0.74, H * 0.98, H * 0.9))
    c.ciz()
    c.yaz(ex + ew * 0.24, ey + eh * 0.012, ew * 0.7, eh * 0.055, kisi_adi, boy=34, kalin=True, renk=(255, 255, 255), dikey="orta")
    c.yaz(ex + ew * 0.24, ey + eh * 0.06, ew * 0.7, eh * 0.04, baslik_alt, boy=22, renk=(220, 240, 235), dikey="orta")
    if saat: c.yaz(tx + tw * 0.1, ty + th * 0.005, tw * 0.3, th * 0.035, saat, boy=22, renk=(255, 255, 255), dikey="orta")
    # balonlar
    alan_y0, alan_y1 = ey + eh * 0.13, ey + eh * 0.905
    bw = ew * 0.78; boy = 36
    # yükseklikleri ölç, gerekiyorsa küçült
    for deneme in range(12):
        hs = []
        for m in mesajlar:
            yan, t = m[0], m[1]; ad = m[3] if len(m) > 3 else None
            sat = _olc(c, t, boy, bw - 36) + (1 if (grup and ad and yan == "sol") else 0)
            hs.append(sat * boy * 1.3 + 22 + boy * 0.8)
        top = sum(hs) + 14 * len(hs)
        if top <= alan_y1 - alan_y0: break
        boy -= 1.5
    yy = alan_y0
    kutular = []
    for m, h in zip(mesajlar, hs):
        yan, t = m[0], m[1]; st = m[2] if len(m) > 2 else None; ad = m[3] if len(m) > 3 else None
        sat_w = max(c.d.textlength(s, font=font(boy * c.k)) for s in _sar(c.d, t, font(boy * c.k), (bw - 36) * c.k)) / c.k
        if grup and ad and yan == "sol": sat_w = max(sat_w, c.d.textlength(ad, font=font(boy * c.k, True)) / c.k)
        gw = min(bw, max(sat_w + 40, ew * 0.25))
        x = ex + ew * 0.04 if yan == "sol" else ex + ew * 0.96 - gw
        kutular.append((x, yy, gw, h, yan, t, st, ad)); yy += h + 14
    # balon zeminleri: SVG yerine PIL ile (tuval çizildi)
    for x, y, w, h, yan, t, st, ad in kutular:
        k = c.k; renk = (255, 255, 255) if yan == "sol" else (220, 248, 198)
        c.d.rounded_rectangle([x * k, y * k, (x + w) * k, (y + h) * k], radius=18 * k, fill=renk, outline=(190, 190, 190), width=2)
        yb = y + 8
        if grup and ad and yan == "sol":
            c.yaz(x + 18, yb, w - 30, boy * 1.3, ad, boy=boy, kalin=True, renk=(47, 125, 109)); yb += boy * 1.3
        c.yaz(x + 18, yb, w - 30, h - (yb - y) - boy * 0.8, t, boy=boy, renk=KOY)
        if st: c.yaz(x + w - 110, y + h - boy * 0.85, 98, boy * 0.75, st, boy=boy * 0.65, renk=GRI_YAZI, hiza="sag")
    if not_:
        nb, nm = not_
        nx, ny, nw = W * 0.57, H * 0.06, W * 0.4
        nh = min(H * 0.88, 150 + satir_say(nm, 38, nw - 50) * 38 * 1.3)
        k = c.k
        c.d.rounded_rectangle([nx * k, ny * k, (nx + nw) * k, (ny + nh) * k], radius=16 * k, fill=(255, 246, 200), outline=(120, 110, 80), width=3)
        c.yaz(nx + 25, ny + 20, nw - 50, 60, nb, boy=40, kalin=True)
        c.yaz(nx + 25, ny + 95, nw - 50, nh - 115, nm, boy=38)
    c.kaydet(_ad(GD, n)); return _don(n)


# ------------------------------------------------------------------ e-posta / mektup / günlük
def eposta(GD, n, kimden, kime, konu, govde, tarih="", avatar_ad=None, W=1600, H=None, ek=None):
    H = H or int(max(620, min(1300, 400 + satir_say(govde, 36, W - 160) * 36 * 1.35)))
    c = Tuval(W, H)
    c.ekle(rect(0, 0, W, H, "#EEF2F6", sw=0.01), rect(40, 30, W - 80, H - 60, BEYAZ, rx=22, sw=3),
           rect(40, 30, W - 80, 70, "#4A7FC1", rx=22, sw=3), rect(40, 75, W - 80, 25, "#4A7FC1", sw=0.01))
    for i, r in enumerate(("#F26B5B", "#F7C948", "#6BAA5A")): c.ekle(circle(80 + i * 36, 65, 11, r, sw=1.5))
    c.ekle(line(70, 300, W - 70, 300, sw=2, color=P["acik_gri"]))
    if avatar_ad: c.ekle(avatar(avatar_ad, 140, 200, 130))
    if ek: c.ekle(rect(W - 420, 225, 340, 60, AC["sari"], rx=12, sw=2), ikon("mektup", W - 385, 255, 40))
    c.ciz()
    c.yaz(250, 38, W - 400, 55, "New Message" if not tarih else "Inbox", boy=30, kalin=True, renk=(255, 255, 255), dikey="orta")
    x0 = 230 if avatar_ad else 80
    c.yaz(x0, 120, 900, 50, f"From: {kimden}", boy=32, kalin=True)
    c.yaz(x0, 170, 900, 50, f"To: {kime}", boy=30, renk=GRI_YAZI)
    c.yaz(x0, 220, 1000, 60, f"Subject: {konu}", boy=32, kalin=True)
    if tarih: c.yaz(W - 420, 120, 340, 50, tarih, boy=28, renk=GRI_YAZI, hiza="sag")
    if ek: c.yaz(W - 360, 230, 275, 50, ek, boy=26, dikey="orta")
    c.yaz(80, 325, W - 160, H - 390, govde, boy=36, aralik=1.35)
    c.kaydet(_ad(GD, n)); return _don(n)


def sayfa(GD, n, baslik, metin, tarih="", tur="gunluk", W=1600, H=None, kenar_ikon=None, imza=None, boy=40):
    """Günlük / blog / mektup / dergi sayfası. tur: gunluk | blog | mektup | dergi | not. Yükseklik metne göre."""
    _x0 = 220 if tur == "gunluk" else 110; _sag = 340 if kenar_ikon else 110
    _ar = 1.45 if tur == "gunluk" else 1.35
    H = H or int(max(560, 200 + (140 if imza else 70) + satir_say(metin, boy, W - _x0 - _sag) * boy * _ar + 20))
    c = Tuval(W, H)
    renk = {"gunluk": "#FFF9EC", "mektup": "#FFFDF6", "blog": BEYAZ, "dergi": BEYAZ, "not": "#FFF6C9"}[tur]
    c.ekle(rect(0, 0, W, H, "#EEF2F6" if tur != "gunluk" else "#E9DCC7", sw=0.01))
    c.ekle(rect(60, 30, W - 120, H - 60, renk, rx=14 if tur != "not" else 4, sw=3))
    if tur == "gunluk":
        lh = boy * 1.45; i = 1
        while 160 + i * lh < H - 50:
            c.ekle(line(100, 160 + i * lh + 4, W - 100, 160 + i * lh + 4, sw=1.5, color="#BFDCEF")); i += 1
        c.ekle(line(190, 40, 190, H - 40, sw=2, color="#F2A7A0"))
        for i in range(int((H - 80) / 115) + 1): c.ekle(circle(85, 90 + i * 115, 12, "#E9DCC7", sw=2))
    if tur == "blog":
        c.ekle(rect(60, 30, W - 120, 110, "#8A6BB8", rx=14, sw=3), rect(60, 110, W - 120, 30, "#8A6BB8", sw=0.01))
    if tur == "dergi":
        c.ekle(rect(60, 30, W - 120, 120, "#D9574F", rx=14, sw=3), rect(60, 120, W - 120, 30, "#D9574F", sw=0.01))
    if kenar_ikon: c.ekle(ikon(kenar_ikon, W - 220, 250, 170))
    c.ciz()
    x0 = 220 if tur == "gunluk" else 110
    if tur in ("blog", "dergi"):
        c.yaz(110, 45, W - 300, 90, baslik, boy=46, kalin=True, renk=(255, 255, 255), dikey="orta")
        if tarih: c.yaz(W - 420, 45, 320, 90, tarih, boy=28, renk=(255, 255, 255), hiza="sag", dikey="orta")
        y0 = 180
    else:
        c.yaz(x0, 60, W - x0 - 420, 80, baslik, boy=44, kalin=True, dikey="orta", aile="serif" if tur == "mektup" else "sans")
        if tarih: c.yaz(W - 450, 60, 350, 80, tarih, boy=30, renk=GRI_YAZI, hiza="sag", dikey="orta")
        y0 = 160
    sag = 340 if kenar_ikon else 110
    c.yaz(x0, y0, W - x0 - sag, H - y0 - (140 if imza else 70), metin, boy=boy, aralik=1.45 if tur == "gunluk" else 1.35,
          aile="serif" if tur in ("mektup",) else "sans", italik=(tur == "gunluk"))
    if imza: c.yaz(W - 600, H - 130, 480, 60, imza, boy=34, italik=True, hiza="sag")
    c.kaydet(_ad(GD, n)); return _don(n)


# ------------------------------------------------------------------ afiş / duyuru / davetiye
def afis(GD, n, baslik, satirlar, renk="mavi", alt=None, ust=None, ikonlar=(), W=1600, H=1000, kenar="pano"):
    """Duyuru/afiş: başlık bandı, satırlar [(ikon_adı|None, metin)], altta not. ikonlar: sağ üstte süs ikonları (veri değil).
    kenar: 'pano' (mantar pano) | 'kagit'."""
    c = Tuval(W, H); rk = P.get(renk, renk)
    if kenar == "pano":
        c.ekle(rect(0, 0, W, H, "#C99B6A", sw=0.01), rect(25, 25, W - 50, H - 50, "#D9B98C", rx=10, sw=3))
        c.ekle(rect(120, 55, W - 240, H - 105, BEYAZ, rx=8, sw=3), circle(W / 2, 62, 14, P["kirmizi"], sw=2))
        x, y, w, h = 120, 55, W - 240, H - 105
    else:
        c.ekle(rect(0, 0, W, H, "#EEF2F6", sw=0.01), rect(70, 30, W - 140, H - 60, BEYAZ, rx=18, sw=3)); x, y, w, h = 70, 30, W - 140, H - 60
    bh = 130 if not ust else 165
    c.ekle(rect(x, y, w, bh, rk, rx=8, sw=3))
    for i, ik in enumerate(ikonlar): c.ekle(ikon(ik, x + w - 90 - i * 120, y + bh / 2, 95))
    n_s = len(satirlar); sy0 = y + bh + 25; sy1 = y + h - (95 if alt else 25); sh = (sy1 - sy0) / max(1, n_s)
    for i, (ik, t) in enumerate(satirlar):
        if ik: c.ekle(ikon(ik, x + 85, sy0 + (i + 0.5) * sh, min(sh * 0.75, 95)))
        if i: c.ekle(line(x + 40, sy0 + i * sh, x + w - 40, sy0 + i * sh, sw=1.2, color=P["acik_gri"]))
    if alt: c.ekle(rect(x + 30, y + h - 85, w - 60, 65, AC.get(renk, "#F2F3F5"), rx=12, sw=2))
    c.ciz()
    tx = x + 40; tw_ = w - 80 - 130 * len(ikonlar)
    if ust:
        c.yaz(tx, y + 12, tw_, 50, ust, boy=30, renk=(255, 255, 255))
        c.yaz(tx, y + 58, tw_, 95, baslik, boy=54, kalin=True, renk=(255, 255, 255), dikey="orta")
    else:
        c.yaz(tx, y + 15, tw_, bh - 30, baslik, boy=56, kalin=True, renk=(255, 255, 255), dikey="orta")
    for i, (ik, t) in enumerate(satirlar):
        xx = x + (160 if ik else 50)
        c.yaz(xx, sy0 + i * sh + 6, w - (xx - x) - 40, sh - 12, t, boy=36, dikey="orta")
    if alt: c.yaz(x + 50, y + h - 85, w - 100, 65, alt, boy=32, kalin=True, dikey="orta", hiza="orta")
    c.kaydet(_ad(GD, n)); return _don(n)


def davetiye(GD, n, baslik, satirlar, renk="turuncu", ikon_ad="balonlar", alt=None, W=1600, H=1000, kimden=None):
    """Davetiye kartı: sol şerit ikon, sağda başlık + satırlar (ör. 'When: Saturday, 3 p.m.')."""
    c = Tuval(W, H); rk = P.get(renk, renk)
    c.ekle(rect(0, 0, W, H, "#EEF2F6", sw=0.01), rect(80, 50, W - 160, H - 100, rk, rx=30, sw=4),
           rect(110, 80, W - 220, H - 160, BEYAZ, rx=22, sw=2.5), rect(110, 80, 420, H - 160, AC.get(renk, "#FFF6D6"), rx=22, sw=2.5))
    c.ekle(ikon(ikon_ad, 320, H * 0.45, 300))
    c.ciz()
    c.yaz(560, 100, W - 720, 150, baslik, boy=60, kalin=True, renk=hex2rgb(rk) if renk not in ("sari",) else KOY, dikey="orta", aile="serif")
    n_s = len(satirlar); y0 = 270; yh = (H - 160 - 80 - (110 if alt else 0) - y0 + 80) / max(1, n_s)
    for i, t in enumerate(satirlar):
        if ":" in t and len(t.split(":")[0]) < 12:
            a, b = t.split(":", 1)
            c.yaz(560, y0 + i * yh, 220, yh, a + ":", boy=36, kalin=True, dikey="orta")
            c.yaz(780, y0 + i * yh, W - 940, yh, b.strip(), boy=36, dikey="orta")
        else:
            c.yaz(560, y0 + i * yh, W - 720, yh, t, boy=36, dikey="orta")
    if alt: c.yaz(560, H - 200, W - 720, 90, alt, boy=32, italik=True, dikey="orta")
    if kimden: c.yaz(140, H - 170, 360, 60, kimden, boy=30, kalin=True, hiza="orta", dikey="orta")
    c.kaydet(_ad(GD, n)); return _don(n)


# ------------------------------------------------------------------ tablo / program / planlayıcı
def tablo(GD, n, baslik, sutunlar, satirlar, satir_bas=None, avatarlar=None, renk="mavi", W=1600, H=1000, ilk_gen=None, not_=None,
          vurgu=None, boy=40):
    """Genel tablo. sutunlar: başlık metinleri (ilk sütun başlığı dahil). satirlar: hücre listeleri.
    Hücre değeri 'OK'/'X' ise tik/çarpı rozeti, 'ikon:ad' ise ikon çizilir. avatarlar: ilk sütunda portre (satır başına ad)."""
    c = Tuval(W, H); rk = P.get(renk, renk)
    bas_h = 90 if baslik else 0; alt_h = 70 if not_ else 0
    x, y, w, h = 40, 20 + bas_h, W - 80, H - 40 - bas_h - alt_h
    ns = len(sutunlar); nr = len(satirlar)
    bos_bas = not any(sutunlar)
    if bos_bas:   # başlık satırı yok: ilk satır başlık bandına kayar
        satirlar = [list(satirlar[0])] + [list(r) for r in satirlar[1:]]
    ilk = ilk_gen or (0.26 if ns > 2 else 0.4)
    cw0 = w * ilk; cw = (w - cw0) / max(1, ns - 1)
    rh = h / (nr + (0 if bos_bas else 1))
    if bos_bas: y -= rh
    if bos_bas:
        c.ekle(rect(0, 0, W, H, BEYAZ, sw=0.01), rect(x, y + rh, w, h, BEYAZ, rx=14, sw=3), rect(x + 3, y + rh + 3, cw0 - 3, h - 6, AC.get(renk, "#E3EFF9"), rx=12, sw=0.01))
    else:
        c.ekle(rect(0, 0, W, H, BEYAZ, sw=0.01), rect(x, y, w, h, BEYAZ, rx=14, sw=3), rect(x, y, w, rh, AC.get(renk, "#E3EFF9"), rx=14, sw=3))
    for r in range(nr):
        if vurgu is not None and r in (vurgu if isinstance(vurgu, (list, tuple)) else [vurgu]):
            c.ekle(rect(x + 3, y + (r + 1) * rh + 3, w - 6, rh - 6, "#FFF6D6", sw=0.01))
        elif r % 2 and not bos_bas: c.ekle(rect(x + 3, y + (r + 1) * rh + 2, w - 6, rh - 4, "#F7F9FB", sw=0.01))
    for i in range(2 if bos_bas else 1, nr + 1): c.ekle(line(x, y + i * rh, x + w, y + i * rh, sw=2))
    y_l = y + (rh if bos_bas else 0)
    c.ekle(line(x + cw0, y_l, x + cw0, y_l + h, sw=2))
    for j in range(1, ns - 1): c.ekle(line(x + cw0 + j * cw, y_l, x + cw0 + j * cw, y_l + h, sw=2))
    ek_yazi = []
    for r, sat in enumerate(satirlar):
        cy = y + (r + 1.5) * rh
        if avatarlar and avatarlar[r]: c.ekle(avatar(avatarlar[r], x + rh * 0.55, cy, rh * 0.8))
        for j, v in enumerate(sat[1:], 1):
            cx = x + cw0 + (j - 0.5) * cw
            if v == "OK": c.ekle(tik(cx, cy, min(rh, cw) * 0.28))
            elif v == "X": c.ekle(carpi(cx, cy, min(rh, cw) * 0.28))
            elif isinstance(v, str) and v.startswith("ikon:"): c.ekle(ikon(v[5:], cx, cy, min(rh, cw) * 0.7))
    for j, s in enumerate(sutunlar[1:], 1):
        if isinstance(s, str) and s.startswith("ikon:"): c.ekle(ikon(s[5:], x + cw0 + (j - 0.5) * cw, y + rh / 2, rh * 0.7))
    c.ciz()
    if baslik: c.yaz(x, 15, w, bas_h, baslik, boy=44, kalin=True, hiza="orta", dikey="orta")
    if sutunlar[0]: c.yaz(x + 15, y, cw0 - 30, rh, sutunlar[0], boy=boy, kalin=True, dikey="orta")
    for j, s in enumerate(sutunlar[1:], 1):
        if not bos_bas and not (isinstance(s, str) and s.startswith("ikon:")):
            c.yaz(x + cw0 + (j - 1) * cw + 10, y, cw - 20, rh, s, boy=boy, kalin=True, hiza="orta", dikey="orta")
    for r, sat in enumerate(satirlar):
        yy = y + (r + 1) * rh
        ax = x + (rh * 1.05 if avatarlar and avatarlar[r] else 15)
        c.yaz(ax, yy, x + cw0 - ax - 10, rh, str(sat[0]), boy=boy, kalin=True, dikey="orta")
        for j, v in enumerate(sat[1:], 1):
            if v in ("OK", "X") or (isinstance(v, str) and v.startswith("ikon:")): continue
            c.yaz(x + cw0 + (j - 1) * cw + 10, yy + 4, cw - 20, rh - 8, str(v), boy=boy - 2, hiza="orta", dikey="orta")
    if not_: c.yaz(x, H - alt_h - 10, w, alt_h, not_, boy=28, italik=True, dikey="orta", renk=GRI_YAZI)
    c.kaydet(_ad(GD, n)); return _don(n)


# ------------------------------------------------------------------ grafikler
def cubuk(GD, n, baslik, adlar, degerler, maks, adim, y_adi="Number of students", ikonlar=None, sayilar=False, renk="mavi",
          W=1600, H=1000, renkler=None, yatay_not=None):
    c = Tuval(W, H)
    gx, gy, gw = 190, 120, W - 240
    gh = H - 120 - (290 if ikonlar else 200)
    c.ekle(rect(0, 0, W, H, BEYAZ, sw=0.01))
    k = int(maks / adim)
    for i in range(k + 1):
        yy = gy + gh - gh * i / k; c.ekle(line(gx, yy, gx + gw, yy, sw=1.2, color=P["acik_gri"]))
    nn = len(degerler); bw = gw / nn
    for i, d in enumerate(degerler):
        bh = gh * d / maks; rr = (renkler[i] if renkler else P.get(renk, renk))
        c.ekle(rect(gx + i * bw + bw * 0.22, gy + gh - bh, bw * 0.56, bh, rr, sw=2))
        if ikonlar and ikonlar[i]:
            ik = ikonlar[i]
            c.ekle(avatar(ik, gx + (i + 0.5) * bw, gy + gh + 70, 105) if not ik.startswith("i:") else ikon(ik[2:], gx + (i + 0.5) * bw, gy + gh + 70, 105))
    c.ekle(line(gx, gy, gx, gy + gh, sw=3), line(gx, gy + gh, gx + gw, gy + gh, sw=3))
    c.ciz()
    c.yaz(gx, 20, gw, 80, baslik, boy=42, kalin=True, hiza="orta", dikey="orta")
    for i in range(k + 1):
        c.yaz(gx - 85, gy + gh - gh * i / k - 20, 70, 40, str(round(adim * i, 1)).rstrip("0").rstrip(".") if adim < 1 else str(int(adim * i)), boy=30, hiza="sag", dikey="orta")
    t = Image.new("RGBA", (int(gh * c.k), int(60 * c.k)), (255, 255, 255, 0)); dt = ImageDraw.Draw(t)
    dt.text((t.width / 2, t.height / 2), y_adi, font=font(30 * c.k, True), fill=KOY, anchor="mm"); t = t.rotate(90, expand=True)
    c.im.paste(t, (int(15 * c.k), int(gy * c.k)), t)
    ay = gy + gh + (130 if ikonlar else 15)
    for i, a in enumerate(adlar):
        c.yaz(gx + i * bw + 5, ay, bw - 10, H - ay - 10, a, boy=32, kalin=True, hiza="orta", dikey="ust")
        if sayilar:
            bh = gh * degerler[i] / maks; c.yaz(gx + i * bw, gy + gh - bh - 48, bw, 44, str(degerler[i]), boy=34, kalin=True, hiza="orta", dikey="orta")
    c.kaydet(_ad(GD, n)); return _don(n)


def cift_cubuk(GD, n, baslik, adlar, seri_adlari, seriler, maks, adim, y_adi="Number of students", W=1600, H=1000):
    """İki serili sütun grafiği + açıklama kutusu."""
    c = Tuval(W, H); renk = [P["mavi"], P["turuncu"], P["yesil"]]
    gx, gy, gw, gh = 190, 150, W - 240, H - 360
    c.ekle(rect(0, 0, W, H, BEYAZ, sw=0.01))
    k = int(maks / adim)
    for i in range(k + 1):
        yy = gy + gh - gh * i / k; c.ekle(line(gx, yy, gx + gw, yy, sw=1.2, color=P["acik_gri"]))
    nn = len(adlar); bw = gw / nn; ns = len(seriler)
    for i in range(nn):
        for s in range(ns):
            d = seriler[s][i]; bh = gh * d / maks; sw_ = bw * 0.7 / ns
            c.ekle(rect(gx + i * bw + bw * 0.15 + s * sw_, gy + gh - bh, sw_, bh, renk[s], sw=2))
    for s in range(ns): c.ekle(rect(gx + 40 + s * 360, 100, 36, 36, renk[s], sw=2))
    c.ekle(line(gx, gy, gx, gy + gh, sw=3), line(gx, gy + gh, gx + gw, gy + gh, sw=3))
    c.ciz()
    c.yaz(gx, 15, gw, 75, baslik, boy=40, kalin=True, hiza="orta", dikey="orta")
    for s in range(ns): c.yaz(gx + 90 + s * 360, 98, 260, 40, seri_adlari[s], boy=30, kalin=True, dikey="orta")
    for i in range(k + 1):
        c.yaz(gx - 85, gy + gh - gh * i / k - 20, 70, 40, str(int(adim * i)), boy=30, hiza="sag", dikey="orta")
    t = Image.new("RGBA", (int(gh * c.k), int(60 * c.k)), (255, 255, 255, 0)); dt = ImageDraw.Draw(t)
    dt.text((t.width / 2, t.height / 2), y_adi, font=font(30 * c.k, True), fill=KOY, anchor="mm"); t = t.rotate(90, expand=True)
    c.im.paste(t, (int(15 * c.k), int(gy * c.k)), t)
    for i, a in enumerate(adlar): c.yaz(gx + i * bw + 5, gy + gh + 15, bw - 10, H - gy - gh - 25, a, boy=32, kalin=True, hiza="orta")
    c.kaydet(_ad(GD, n)); return _don(n)


def pasta(GD, n, baslik, adlar, degerler, yuzde=True, W=1600, H=1000, alt=None):
    """Daire grafik: dilimlerde yüzde, sağda renkli açıklama."""
    c = Tuval(W, H); renk = [P["mavi"], P["turuncu"], P["yesil"], P["mor"], P["sari"], P["kirmizi"]]
    cx, cy, r = 480, 545, 360
    c.ekle(rect(0, 0, W, H, BEYAZ, sw=0.01))
    top = sum(degerler); a0 = -90; mer = []
    for i, d in enumerate(degerler):
        a1 = a0 + 360 * d / top; b = 1 if a1 - a0 > 180 else 0
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        c.ekle(f'<path d="M{f(cx)},{f(cy)} L{f(x0)},{f(y0)} A{f(r)},{f(r)} 0 {b} 1 {f(x1)},{f(y1)} Z" fill="{renk[i]}" stroke="#3A3A3A" stroke-width="3"/>')
        am = math.radians((a0 + a1) / 2); mer.append((cx + r * 0.62 * math.cos(am), cy + r * 0.62 * math.sin(am), d))
        a0 = a1
    for i, a in enumerate(adlar): c.ekle(rect(960, 230 + i * 110, 60, 60, renk[i], rx=8, sw=2))
    c.ciz()
    c.yaz(40, 20, W - 80, 110, baslik, boy=42, kalin=True, hiza="orta", dikey="orta")
    for x, y, d in mer:
        if yuzde: c.yaz(x - 80, y - 32, 160, 64, f"{round(100 * d / top)}%", boy=44, kalin=True, hiza="orta", dikey="orta", renk=(255, 255, 255))
    for i, a in enumerate(adlar): c.yaz(1045, 225 + i * 110, W - 1080, 70, a, boy=36, kalin=True, dikey="orta")
    if alt: c.yaz(960, H - 130, W - 1000, 100, alt, boy=28, italik=True, renk=GRI_YAZI)
    c.kaydet(_ad(GD, n)); return _don(n)


# ------------------------------------------------------------------ sahne + yazılı balonlar
def sahne(GD, n, bg=None, kisiler=(), nesneler=(), balonlar=(), etiketler=(), W=1600, H=1000, ust_bant=None):
    """Kütüphane sahnesi + içinde metin olan konuşma balonları.
    kisiler: [(ad, poz, x_oran, alt_oran, boy_oran, ayna)]; nesneler: [(ad, x_oran, alt_oran, boy_oran)]
    balonlar: [(x, y, w, h, tx, ty, metin)] oranla; etiketler: [(x, y, w, h, metin, kalin)] oranla (beyaz kutulu)."""
    c = Tuval(W, H)
    if bg: c.ekle(K.arka(bg, W, H))
    else: c.ekle(rect(0, 0, W, H, "#F4F7FA", sw=0.01))
    for ad, x, y, h in nesneler: c.ekle(K.nesne(ad, x * W, y * H, h=h * H))
    for k in kisiler:
        ad, poz, x, y, h = k[:5]; ay = k[5] if len(k) > 5 else False
        c.ekle(K.kisi(ad, poz, x * W, y * H, h * H, ayna=ay))
    for x, y, w, h, tx, ty, t in balonlar: c.ekle(K.konusma_balonu(x * W, y * H, w * W, h * H, tx * W, ty * H))
    for e in etiketler: c.ekle(rect(e[0] * W, e[1] * H, e[2] * W, e[3] * H, BEYAZ, rx=12, sw=2.5))
    if ust_bant: c.ekle(rect(0, 0, W, 90, "#34507A", sw=0.01))
    c.ciz()
    for x, y, w, h, tx, ty, t in balonlar: c.yaz(x * W + 28, y * H + 14, w * W - 56, h * H - 28, t, boy=34, hiza="orta", dikey="orta")
    for e in etiketler: c.yaz(e[0] * W + 10, e[1] * H + 4, e[2] * W - 20, e[3] * H - 8, e[4], boy=32, kalin=(len(e) > 5 and e[5]), hiza="orta", dikey="orta")
    if ust_bant: c.yaz(30, 5, W - 60, 80, ust_bant, boy=40, kalin=True, renk=(255, 255, 255), dikey="orta", hiza="orta")
    c.kaydet(_ad(GD, n)); return _don(n)


def kartlar(GD, n, ogeler, sutun=2, W=1600, H=None, etiket=True, renkler=None, boy=34):
    """Kart ızgarası: ogeler [(baslik, avatar_ya_da_ikon, metin)] — avatar 'elif' ya da 'ikon:kek'. Kart köşesinde I, II... etiketi.
    Yükseklik en uzun kart metnine göre."""
    RM = ["I", "II", "III", "IV", "V", "VI"]
    rr = renkler or ["mavi", "turuncu", "yesil", "mor", "sari", "kirmizi"]
    nn = len(ogeler); satir = math.ceil(nn / sutun); g = 24
    if H is None:
        _kw = (W - g * (sutun + 1)) / sutun
        _mx = max(satir_say(o[2], boy, _kw - 50) for o in ogeler)
        H = int(g * (satir + 1) + satir * (135 + _mx * boy * 1.3 + 10))
    c = Tuval(W, H)
    kw = (W - g * (sutun + 1)) / sutun; kh = (H - g * (satir + 1)) / satir
    c.ekle(rect(0, 0, W, H, "#EEF2F6", sw=0.01))
    kut = []
    for i, (bas, av, met) in enumerate(ogeler):
        x = g + (i % sutun) * (kw + g); y = g + (i // sutun) * (kh + g); rk = P[rr[i % len(rr)]]
        c.ekle(rect(x, y, kw, kh, BEYAZ, rx=18, sw=3), rect(x, y, kw, 92, AC[rr[i % len(rr)]], rx=18, sw=3), rect(x + 2, y + 70, kw - 4, 20, AC[rr[i % len(rr)]], sw=0.01))
        d = 74
        if av: c.ekle(avatar(av, x + 20 + d / 2, y + 46, d))
        if etiket: c.ekle(circle(x + kw - 45, y + 46, 30, rk, sw=2.5))
        kut.append((x, y, bas, met, av))
    c.ciz()
    for i, (x, y, bas, met, av) in enumerate(kut):
        bx = x + (115 if av else 25)
        c.yaz(bx, y + 8, kw - (bx - x) - 85, 76, bas, boy=34, kalin=True, dikey="orta")
        if etiket: c.yaz(x + kw - 75, y + 16, 60, 60, RM[i], boy=28, kalin=True, hiza="orta", dikey="orta", renk=(255, 255, 255))
        c.yaz(x + 25, y + 110, kw - 50, kh - 120, met, boy=boy, dikey="ust")
    c.kaydet(_ad(GD, n)); return _don(n)


def sosyal(GD, n, kullanici, avatar_ad, metin, gorsel_ikonlar=(), begeni=None, yorumlar=(), zaman="", W=1600, H=None, boy=38):
    """Sosyal medya gönderisi: üst bilgi, metin, (ikonlu fotoğraf alanı), beğeni, yorumlar [(ad, metin)]."""
    mh = satir_say(metin, boy, W - 520) * boy * 1.3 + 10
    foto0 = 165 + mh + 15
    H = H or int(foto0 + (330 if gorsel_ikonlar else 0) + 70 + 92 * len(yorumlar) + 40)
    c = Tuval(W, H)
    c.ekle(rect(0, 0, W, H, "#EEF2F6", sw=0.01), rect(220, 20, W - 440, H - 40, BEYAZ, rx=20, sw=3), avatar(avatar_ad, 300, 95, 100))
    foto_y = 0
    if gorsel_ikonlar:
        foto_y = 1
        c.ekle(rect(260, foto0, W - 520, 300, "#E3EFF9", rx=12, sw=2))
        for i, ik in enumerate(gorsel_ikonlar):
            c.ekle(ikon(ik, 260 + (W - 520) * (i + 0.5) / len(gorsel_ikonlar), foto0 + 150, 220))
    yb = foto0 + (320 if foto_y else 0)
    c.ekle(f'<path d="M285,{yb+28} c-30,-30 -10,-55 15,-35 c25,-20 45,5 15,35 l-15,15 z" fill="{P["kirmizi"]}" stroke="#3A3A3A" stroke-width="2"/>')
    c.ciz()
    c.yaz(370, 50, 700, 50, kullanici, boy=34, kalin=True, dikey="orta")
    if zaman: c.yaz(370, 100, 600, 40, zaman, boy=26, renk=GRI_YAZI, dikey="orta")
    c.yaz(260, 165, W - 520, mh, metin, boy=boy)
    if begeni: c.yaz(340, yb, 600, 50, begeni, boy=30, kalin=True, dikey="orta")
    yy = yb + 65
    for ad, t in yorumlar:
        c.d.rounded_rectangle([270 * c.k, yy * c.k, (W - 270) * c.k, (yy + 80) * c.k], radius=14 * c.k, fill=(242, 243, 245))
        c.yaz(290, yy + 6, W - 580, 70, f"{ad}: {t}", boy=32, dikey="orta"); yy += 92
    c.kaydet(_ad(GD, n)); return _don(n)


def tarif(GD, n, baslik, malzemeler, adimlar, ust=None, ikonlar=(), W=1600, H=1000, adim_baslik="Steps", malz_baslik="Ingredients"):
    """Tarif kartı: solda malzemeler (miktarlı), sağda numaralı adımlar."""
    c = Tuval(W, H)
    c.ekle(rect(0, 0, W, H, "#F3E9DA", sw=0.01), rect(40, 30, W - 80, H - 60, BEYAZ, rx=20, sw=3), rect(40, 30, W - 80, 110, P["koyu_turuncu"], rx=20, sw=3),
           rect(42, 110, W - 84, 30, P["koyu_turuncu"], sw=0.01), rect(70, 165, 520, H - 225, AC["turuncu"], rx=14, sw=2))
    for i, ik in enumerate(ikonlar): c.ekle(ikon(ik, W - 120 - i * 110, 85, 85))
    na = len(adimlar); ah = (H - 260) / max(1, na)
    for i in range(na): c.ekle(circle(650, 215 + i * ah + 10, 26, P["koyu_turuncu"], sw=2))
    c.ciz()
    c.yaz(80, 35, W - 200 - 110 * len(ikonlar), 100, baslik, boy=50, kalin=True, renk=(255, 255, 255), dikey="orta")
    c.yaz(95, 175, 480, 55, malz_baslik, boy=36, kalin=True)
    c.yaz(95, 240, 470, H - 320, "\n".join("• " + m for m in malzemeler), boy=32, aralik=1.45)
    for i, a in enumerate(adimlar):
        c.yaz(624, 215 + i * ah - 12, 52, 44, str(i + 1), boy=30, kalin=True, hiza="orta", dikey="orta", renk=(255, 255, 255))
        c.yaz(700, 190 + i * ah, W - 800, ah - 8, a, boy=32, dikey="ust")
    if ust: c.yaz(95, H - 110, 480, 60, ust, boy=28, italik=True)
    c.kaydet(_ad(GD, n)); return _don(n)


def akis(GD, n, kutular, baslik=None, W=1600, H=None, sutun=None, ikonlar=None, renk="mavi", boy=38):
    """Numaralı akış/adım şeridi: kutular metin listesi; '?' içeren kutu sarı vurgulanır. Yükseklik içeriğe göre."""
    nn = len(kutular); sut = sutun or (nn if nn <= 4 else math.ceil(nn / 2)); sat = math.ceil(nn / sut)
    y0 = 110 if baslik else 30; g = 60
    kw = (W - g * (sut + 1)) / sut
    if H is None:
        mx = max(satir_say(t, boy, kw - 36) for t in kutular)
        kh = (kw * 0.62 if ikonlar else 90) + mx * boy * 1.3 + 40
        H = int(y0 + 30 + sat * kh + 40 * (sat - 1))
    c = Tuval(W, H)
    kh = (H - y0 - 30 - 40 * (sat - 1)) / sat
    c.ekle(rect(0, 0, W, H, BEYAZ, sw=0.01))
    pos = []
    for i, t in enumerate(kutular):
        r, s = divmod(i, sut)
        x = g + s * (kw + g); y = y0 + r * (kh + 40)
        rk = "#FFF6D6" if "?" in t else AC.get(renk, "#E3EFF9")
        c.ekle(rect(x, y, kw, kh, rk, rx=18, sw=3), circle(x + 40, y + 40, 28, P.get(renk, renk), sw=2))
        if ikonlar and i < len(ikonlar) and ikonlar[i]: c.ekle(ikon(ikonlar[i], x + kw / 2, y + 40 + kw * 0.27, kw * 0.5))
        if s < sut - 1 and i < nn - 1:
            ax = x + kw + 6; ay = y + kh / 2
            c.ekle(f'<path d="M{f(ax)},{f(ay-16)} L{f(ax+g-12)},{f(ay)} L{f(ax)},{f(ay+16)} Z" fill="#3A3A3A"/>')
        pos.append((x, y))
    c.ciz()
    if baslik: c.yaz(30, 15, W - 60, 80, baslik, boy=42, kalin=True, hiza="orta", dikey="orta")
    for i, ((x, y), t) in enumerate(zip(pos, kutular)):
        c.yaz(x + 14, y + 16, 52, 48, str(i + 1), boy=30, kalin=True, hiza="orta", dikey="orta", renk=(255, 255, 255))
        ty = y + (kw * 0.62 if ikonlar else 70)
        c.yaz(x + 18, ty, kw - 36, y + kh - ty - 12, t, boy=boy, hiza="orta", dikey="orta", kalin=("?" in t))
    c.kaydet(_ad(GD, n)); return _don(n)


def ekran(GD, n, baslik, satirlar, alt=None, W=1600, H=1000, renk="#34507A", ikon_ad=None, tur="tv"):
    """TV/akıllı tahta/bilgi ekranı: koyu çerçeve, başlık, satırlar (ör. program akışı). tur: tv | tahta | kiosk."""
    c = Tuval(W, H)
    c.ekle(rect(0, 0, W, H, "#E9EDF1", sw=0.01), rect(60, 30, W - 120, H - 120 if tur == "tv" else H - 60, "#2E3440", rx=26, sw=3),
           rect(95, 65, W - 190, H - 190 if tur == "tv" else H - 130, "#F7FAFC", rx=10, sw=2), rect(95, 65, W - 190, 105, renk, rx=10, sw=2))
    if tur == "tv": c.ekle(rect(W / 2 - 150, H - 92, 300, 30, "#5E6670", rx=8, sw=2), rect(W / 2 - 40, H - 92, 80, 20, "#5E6670", sw=0.01))
    if ikon_ad: c.ekle(ikon(ikon_ad, W - 170, 117, 80))
    nn = len(satirlar); y0 = 190; y1 = (H - 140 if tur == "tv" else H - 90) - (70 if alt else 0); sh = (y1 - y0) / max(1, nn)
    for i in range(1, nn): c.ekle(line(120, y0 + i * sh, W - 120, y0 + i * sh, sw=1.2, color=P["acik_gri"]))
    c.ciz()
    c.yaz(130, 70, W - 360, 95, baslik, boy=46, kalin=True, renk=(255, 255, 255), dikey="orta")
    lw = 330 if any(isinstance(s, (list, tuple)) and len(s[0]) > 6 for s in satirlar) else 110
    for i, s in enumerate(satirlar):
        if isinstance(s, (list, tuple)):
            c.yaz(130, y0 + i * sh, lw, sh, s[0], boy=36, kalin=True, dikey="orta", renk=(52, 80, 122))
            c.yaz(140 + lw, y0 + i * sh, W - 270 - lw, sh, s[1], boy=36, dikey="orta")
        else:
            c.yaz(130, y0 + i * sh, W - 260, sh, s, boy=36, dikey="orta")
    if alt: c.yaz(130, y1 + 5, W - 260, 60, alt, boy=30, italik=True, dikey="orta", renk=GRI_YAZI)
    c.kaydet(_ad(GD, n)); return _don(n)


def birlestir(GD, n, parcalar, sutun=2, etiketler=None, W=1600):
    """Önceden üretilmiş PNG'leri (yol listesi) ızgarada birleştirir; altına I, II... etiketi."""
    ims = [Image.open(p).convert("RGB") for p in parcalar]
    sat = math.ceil(len(ims) / sutun); g = 20; cw = (W - g * (sutun + 1)) // sutun
    ch = int(cw * ims[0].height / ims[0].width); eh = 60 if etiketler else 0
    H = sat * (ch + eh + g) + g
    out = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(out)
    for i, im in enumerate(ims):
        r, s = divmod(i, sutun); x = g + s * (cw + g); y = g + r * (ch + eh + g)
        out.paste(im.resize((cw, ch)), (x, y)); d.rectangle([x, y, x + cw, y + ch], outline=(58, 58, 58), width=3)
        if etiketler:
            fn = font(40, True); t = etiketler[i]
            d.text((x + cw / 2, y + ch + eh / 2), t, font=fn, fill=KOY, anchor="mm")
    yol = _ad(GD, n); q = out.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE); q.save(yol, optimize=True)
    return _don(n)


def ikon_panel(GD, n, paneller, W=1600, H=None, etiketler=None):
    """Yan yana paneller: her panel (kisi_ya_da_None, ikon, 'OK'|'X'|None, ad_ya_da_None).
    Üstte portre + ad, ortada büyük ikon, köşede tik/çarpı rozeti, altta I, II... etiketi."""
    RM = etiketler or ["I", "II", "III", "IV", "V", "VI"]
    nn = len(paneller); g = 22; pw = (W - g * (nn + 1)) / nn
    ust = any(p[0] for p in paneller)
    ph = pw * (1.55 if ust else 1.15); H = H or int(ph + 2 * g)
    c = Tuval(W, H); c.ekle(rect(0, 0, W, H, BEYAZ, sw=0.01))
    for i, (ks, ik, dur, ad) in enumerate(paneller):
        x = g + i * (pw + g); y = g
        c.ekle(rect(x, y, pw, ph, "#F7F9FB", rx=16, sw=3), line(x, y + ph - 70, x + pw, y + ph - 70, sw=2))
        iy = y + (pw * 0.55 if ust else 0)
        if ks: c.ekle(avatar(ks, x + pw / 2, y + pw * 0.24, pw * 0.36))
        if ik.endswith("_on_duz"): c.ekle(avatar(ik[:-7], x + pw / 2, iy + (ph - 70 - (iy - y)) / 2, pw * 0.5, zemin="#E3EFF9"))
        else: c.ekle(ikon(ik, x + pw / 2, iy + (ph - 70 - (iy - y)) / 2, pw * 0.5))
        if dur == "OK": c.ekle(tik(x + pw - 42, iy + 42 if ust else y + 42, 30))
        elif dur == "X": c.ekle(carpi(x + pw - 42, iy + 42 if ust else y + 42, 30))
    c.ciz()
    for i, (ks, ik, dur, ad) in enumerate(paneller):
        x = g + i * (pw + g); y = g
        c.yaz(x, y + ph - 70, pw, 70, RM[i], boy=40, kalin=True, hiza="orta", dikey="orta")
        if ad: c.yaz(x, y + pw * 0.43, pw, 50, ad, boy=32, kalin=True, hiza="orta", dikey="orta")
    c.kaydet(_ad(GD, n)); return _don(n)


def zarf(GD, n, kimden, kime, W=1600, H=950, pul="ikon:turk_bayragi"):
    """Mektup zarfı: sol üstte gönderen (kimden: çok satır), ortada alıcı, sağ üstte pul."""
    c = Tuval(W, H)
    c.ekle(rect(0, 0, W, H, "#EEF2F6", sw=0.01), rect(60, 50, W - 120, H - 100, "#FFF6DF", rx=14, sw=3),
           f'<path d="M60,50 L{W/2},{H*0.48} L{W-60},50" fill="none" stroke="#C9B48A" stroke-width="3"/>',
           rect(W - 310, 90, 200, 230, "#FFFFFF", rx=6, sw=3), rect(W - 295, 105, 170, 200, "#E3EFF9", rx=4, sw=1.5))
    if pul.startswith("ikon:"): c.ekle(ikon(pul[5:], W - 210, 205, 130))
    c.ciz()
    c.yaz(110, 85, 700, 240, kimden, boy=40)
    c.yaz(W * 0.42, H * 0.55, W * 0.5, H * 0.38, kime, boy=48, kalin=False)
    c.kaydet(_ad(GD, n)); return _don(n)
