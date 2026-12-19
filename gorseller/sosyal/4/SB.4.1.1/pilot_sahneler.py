"""SB.4.1.1 görselleri (19.12.2026 yeniden yazım) — kimlik kartı, belge, tablo, grafik ve sahneler; bütün yazılar kodla.
Çalıştır: python3 -I pilot_sahneler.py [P01 P02 ...]
Çıktı: <KOD>_Pxx.png (1600 px, 256 renk palet) + .svg. En küçük yazı 44 birim (1600 px genişlikte).
"""
import sys, os, math
sys.path.insert(0, "/home/user/site-sorulari/gorseller/sosyal")
from sos_ortak import *  # noqa
from sos_ortak import parca, kaydet, D, oran, panel
from vektorkit.core import f
from vektorkit import Sahne, P
from vektorkit.parcalar import kirp
import vektorkit.core as _vc
def _sifir(fn):
    def g(*a, sw=None, extra="", **kw):
        if sw == 0: extra = (extra + ' stroke-opacity="0"').strip()
        return fn(*a, sw=sw, extra=extra, **kw)
    return g
rect, circle, ellipse, path, poly = _sifir(_vc.rect), _sifir(_vc.circle), _sifir(_vc.ellipse), _sifir(_vc.path), _sifir(_vc.poly)
line = _vc.line

KLASOR = os.path.dirname(os.path.abspath(__file__))
KOD = "SB.4.1.1"
FONT = "DejaVu Sans"
K = P["kontur"]
KAGIT = "#FFFDF6"
KIRMIZI_KART = "#C62F3B"
MIN = 44  # en küçük yazı boyu

# ---------------------------------------------------------------- yazı
def _esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def yazi(x, y, t, boy=MIN, renk=None, kalin=False, hiza="middle", aile=None):
    assert boy >= MIN - 0.01, f"yazı çok küçük: {t} {boy}"
    a = {"middle": "middle", "sol": "start", "sag": "end"}.get(hiza, hiza)
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{aile or FONT}" font-size="{f(boy)}" fill="{renk or K}" '
            f'text-anchor="{a}" {"font-weight=\"bold\"" if kalin else ""}>{_esc(t)}</text>')

from PIL import ImageFont as _IF
_FC = {}
def gen(t, boy, kalin=False, mono=False):
    """Metin genişliği (DejaVu Sans ile ölçülür)."""
    ad = "/usr/share/fonts/truetype/dejavu/" + ("DejaVuSansMono.ttf" if mono else ("DejaVuSans-Bold.ttf" if kalin else "DejaVuSans.ttf"))
    if ad not in _FC: _FC[ad] = _IF.truetype(ad, 100)
    return _FC[ad].getlength(str(t)) * boy / 100

def sar(metin, w, boy, kalin=False):
    out, satir = [], ""
    for k in str(metin).split():
        aday = (satir + " " + k).strip()
        if gen(aday, boy, kalin) <= w: satir = aday
        else:
            if satir: out.append(satir)
            satir = k
    if satir: out.append(satir)
    return out

def cok_satir(x, y, metin, w, boy=MIN, renk=None, kalin=False, hiza="middle", aralik=1.22):
    ls = sar(metin, w, boy, kalin)
    return "".join(yazi(x, y + i * boy * aralik, l, boy, renk, kalin, hiza) for i, l in enumerate(ls))

def balon(x, y, w, h, kx, ky, dolgu=None):
    d = dolgu or P["beyaz"]
    if kx < x or kx > x + w:
        sol = kx < x; bx = x if sol else x + w
        cy = min(max(ky, y + 45), y + h - 45)
        return (rect(x, y, w, h, d, rx=min(36, h / 3), sw=3) +
                f'<polygon points="{f(bx)},{f(cy-22)} {f(bx)},{f(cy+22)} {f(kx)},{f(ky)}" fill="{d}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>' +
                rect(bx - (1 if sol else 5), cy - 19, 6, 38, d, sw=0))
    cx = min(max(kx, x + 60), x + w - 60)
    alt = ky > y + h
    taban = y + h if alt else y
    return (rect(x, y, w, h, d, rx=min(36, h / 3), sw=3) +
            f'<polygon points="{f(cx-24)},{f(taban)} {f(cx+24)},{f(taban)} {f(kx)},{f(ky)}" fill="{d}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>' +
            rect(cx - 21, taban - (5 if alt else 1), 42, 6, d, sw=0))

def balon_yazi(x, y, w, h, kx, ky, metin, boy=MIN, dolgu=None, kalin=False):
    assert len(metin.split()) <= 9, metin
    ls = sar(metin, w - 44, boy, kalin)
    toplam = len(ls) * boy * 1.22
    assert toplam <= h - 10, f"balon taşıyor: {metin}"
    y0 = y + (h - toplam) / 2 + boy * 0.85
    return balon(x, y, w, h, kx, ky, dolgu) + "".join(yazi(x + w / 2, y0 + i * boy * 1.22, l, boy, kalin=kalin) for i, l in enumerate(ls))

def serit(x, y, w, metin, renk=None, boy=48, h=78, yrenk=None):
    assert gen(metin, boy, True) <= w - 16, f"şerit taşıyor: {metin}"
    return rect(x, y, w, h, renk or P["lacivert"], rx=16, sw=0) + yazi(x + w / 2, y + h / 2 + boy * 0.36, metin, boy, yrenk or P["beyaz"], kalin=True)

def etiket(x, y, metin, boy=MIN, dolgu=None, renk=None, kalin=True, pad=16):
    w = gen(metin, boy, kalin) + 2 * pad; h = boy * 1.45
    return rect(x - w / 2, y - h / 2, w, h, dolgu or P["beyaz"], rx=10, sw=2.5) + yazi(x, y + boy * 0.36, metin, boy, renk, kalin)

def ad_etiket(x, y, ad):
    return etiket(x, y, ad, 44, dolgu=P["acik_sari"])

def kagit(x, y, w, h, renk=KAGIT, rx=10):
    return rect(x + 8, y + 8, w, h, "#D9D4C7", rx=rx, sw=0) + rect(x, y, w, h, renk, rx=rx, sw=3)

def kisi(ad, x, y, h, ayna=False):
    return parca(ad, x, y, yukseklik=h, ayna=ayna)

def arka(s, ad, x=0, y=0, w=None, h=None, sis=0.35):
    w = w or s.w; h = h or s.h
    ic = [rect(0, 0, w, h, "#FFFFFF", sw=0, extra=f'opacity="{sis}"')] if sis else []
    panel(s, x, y, w, h, ic, arka=ad)

def tik(xx, ym, r=1.0, renk=None):
    return f'<path d="M{f(xx-40*r)},{f(ym)} L{f(xx-10*r)},{f(ym+32*r)} L{f(xx+44*r)},{f(ym-36*r)}" fill="none" stroke="{renk or P["koyu_yesil"]}" stroke-width="{f(14*r)}" stroke-linecap="round" stroke-linejoin="round"/>'

def carpi(xx, ym, r=1.0, renk=None):
    a = 30 * r
    return f'<path d="M{f(xx-a)},{f(ym-a)} L{f(xx+a)},{f(ym+a)} M{f(xx+a)},{f(ym-a)} L{f(xx-a)},{f(ym+a)}" stroke="{renk or P["kirmizi"]}" stroke-width="{f(13*r)}" stroke-linecap="round"/>'

_kid = [0]
def _id(p="k"):
    _kid[0] += 1; return f"{p}{_kid[0]}"

# ---------------------------------------------------------------- kimlik kartı ve belgeler
KISI = {  # kart verileri (kurgusal, ÖRNEK)
    "kerem": dict(soyad="AYDIN", ad="KEREM", dogum="14.03.2017", cins="E", uyruk="T.C.", gecer="14.03.2027", tc="23456789014", seri="A12K34567", anne="SELMA", baba="MURAT", foto="kerem_on_duz"),
    "ece": dict(soyad="YILMAZ", ad="ECE", dogum="05.09.2016", cins="K", uyruk="T.C.", gecer="05.09.2029", tc="31234567896", seri="A15F70214", anne="ZEHRA", baba="ALİ", foto="ece_on_duz"),
    "ayse": dict(soyad="DEMİR", ad="AYŞE", dogum="22.11.2016", cins="K", uyruk="T.C.", gecer="10.02.2030", tc="45678123408", seri="A19H55102", anne="FATMA", baba="HASAN", foto="ayse_on_duz"),
    "yusuf": dict(soyad="KAYA", ad="YUSUF", dogum="30.01.2017", cins="E", uyruk="T.C.", gecer="12.06.2028", tc="56781234502", seri="A17C20931", anne="ELİF", baba="ÖMER", foto="yusuf_on_duz"),
}

for _k, _v in KISI.items(): _v["adsoyad"] = _v["ad"] + " " + _v["soyad"]

def foto(x, y, w, h, kisi_ad, zemin="#DCEBF5"):
    fh = h * 2.9
    ic = rect(x, y, w, h, zemin, sw=0) + parca(kisi_ad, x + w / 2, y + h * 0.1 + fh, yukseklik=fh)
    return kirp(_id("ft"), x, y, w, h, ic) + rect(x, y, w, h, "none", sw=3)

def ornek_damga(x, y, boy=90, aci=-18, renk="#C62F3B"):
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{FONT}" font-size="{boy}" font-weight="bold" fill="{renk}" fill-opacity="0.16" '
            f'text-anchor="middle" transform="rotate({aci} {f(x)} {f(y)})">ÖRNEK</text>')

def alan(x, y, etk, deger, eb=44, db=50, vurgu=None):
    o = yazi(x, y, etk, eb, "#5E6670", hiza="sol")
    o += yazi(x, y + db * 1.15, deger, db, K, kalin=True, hiza="sol")
    if vurgu:
        o = rect(x - 12, y - eb, max(gen(etk, eb), gen(deger, db, True)) + 24, eb + db * 1.15 + 22, vurgu, rx=10, sw=0, extra='opacity="0.55"') + o
    return o

def kart_on(x, y, kisi_kod, w=1200, alanlar=None, vurgu=None, numaralar=None, baslik="T.C. KİMLİK KARTI", ozel=None):
    """Yeni tip kimlik kartı ön yüzü. alanlar: gösterilecek alan sırası; ozel: veri üzerine yazma."""
    v = dict(KISI.get(kisi_kod, {})); v.update(ozel or {})
    alanlar = alanlar or [("T.C. Kimlik No", "tc"), ("Seri No", "seri"), ("Soyadı", "soyad"), ("Adı", "ad"),
                          ("Doğum Tarihi", "dogum"), ("Cinsiyeti", "cins"), ("Uyruğu", "uyruk"), ("Son Geçerlilik", "gecer")]
    satir = math.ceil(len(alanlar) / 2)
    h = max(120 + satir * 132 + 40, 130 + 340 + 90)
    o = rect(x + 10, y + 12, w, h, "#7E8792", rx=34, sw=0, extra='opacity="0.35"')
    o += rect(x, y, w, h, "#F3F7FB", rx=34, sw=4)
    o += kirp(_id("kb"), x, y, w, 100, rect(x, y, w, 140, KIRMIZI_KART, rx=34, sw=0))
    o += yazi(x + w / 2, y + 68, baslik, 50, P["beyaz"], kalin=True)
    # hafif desen
    for i in range(6):
        o += path(f"M{f(x+330)},{f(y+h-30-i*55)} Q{f(x+w/2+100)},{f(y+h-120-i*55)} {f(x+w-20)},{f(y+h-40-i*55)}", "none", sw=2, extra='style="stroke:#E3D4DA"')
    fw, fh = 270, 340
    o += foto(x + 36, y + 130, fw, fh, v.get("foto", "kerem_on_duz"))
    o += path(f"M{f(x+60)},{f(y+130+fh+60)} q30,-40 60,0 t60,0 t50,-10", "none", sw=3, extra=f'style="stroke:{P["lacivert"]}"')
    cx = x + 36 + fw + 50
    sol = max(max(gen(etk, 44), gen(v.get(anah, anah), 50, True)) for i, (etk, anah) in enumerate(alanlar) if i % 2 == 0)
    sag = max(max(gen(etk, 44), gen(v.get(anah, anah), 50, True)) for i, (etk, anah) in enumerate(alanlar) if i % 2 == 1)
    bosluk = (x + w - 30 - cx - sol - sag)
    assert bosluk >= 30, f"kart dar: {bosluk}"
    c2 = cx + sol + bosluk * 0.7
    for i, (etk, anah) in enumerate(alanlar):
        r, c = divmod(i, 2)
        ax, ay = (cx if c == 0 else c2), y + 160 + r * 132
        o += alan(ax, ay, etk, v.get(anah, anah), vurgu=(vurgu.get(anah) if vurgu else None))
        if numaralar and anah in numaralar:
            o += circle(ax - 26, ay - 14, 26, P["kirmizi"], sw=0) + yazi(ax - 26, ay + 2, numaralar[anah], 44, P["beyaz"], kalin=True)
    o += ornek_damga(x + w * 0.62, y + h * 0.62, 150)
    return o, h

def mrz(x, y, satirlar, boy=44):
    return "".join(yazi(x, y + i * boy * 1.2, t, boy, "#2B2F36", hiza="sol", aile="DejaVu Sans Mono") for i, t in enumerate(satirlar))

def kart_arka(x, y, kisi_kod, w=1200, ozel=None, baslik=None):
    v = dict(KISI.get(kisi_kod, {})); v.update(ozel or {})
    h = 560
    o = rect(x + 10, y + 12, w, h, "#7E8792", rx=34, sw=0, extra='opacity="0.35"') + rect(x, y, w, h, "#F3F7FB", rx=34, sw=4)
    o += kirp(_id("ka"), x, y, w, 90, rect(x, y, w, 130, "#E9D7DC", rx=34, sw=0))
    o += yazi(x + w / 2, y + 62, baslik or "Kartın arka yüzü", 46, KIRMIZI_KART, kalin=True)
    o += alan(x + 50, y + 150, "Anne Adı", v["anne"]) + alan(x + w / 2 + 20, y + 150, "Baba Adı", v["baba"])
    o += alan(x + 50, y + 285, "Veren Makam", "T.C. İÇİŞLERİ BAKANLIĞI")
    o += rect(x + 30, y + 370, w - 60, 165, "#FFFFFF", rx=12, sw=2)
    o += mrz(x + 50, y + 420, ["I<TUR" + v["seri"] + "<" + v["tc"] + "<<<", v["dogum"].replace(".", "")[::-1][:6] + "<<<<" + v["soyad"] + "<<" + v["ad"] + "<<<"][:2] + ["<<<<<<<<<<<<<<<<<<<<<<<<<<<<"], 40 if False else 44)
    o += ornek_damga(x + w * 0.6, y + h * 0.55, 150)
    return o, h

def mini_kart(x, y, w, h, kisi_kod, alanlar, baslik="T.C. KİMLİK KARTI", renk=KIRMIZI_KART, foto_ad=None, ozel=None, eb=44, db=48):
    """Daha az alanlı küçük kart: alanlar [(etiket, anahtar)] tek sütun."""
    v = dict(KISI.get(kisi_kod, {})); v.update(ozel or {})
    o = rect(x + 8, y + 10, w, h, "#7E8792", rx=26, sw=0, extra='opacity="0.35"') + rect(x, y, w, h, "#F3F7FB", rx=26, sw=3.5)
    o += kirp(_id("mk"), x, y, w, 84, rect(x, y, w, 120, renk, rx=26, sw=0))
    o += yazi(x + w / 2, y + 60, baslik, 44, P["beyaz"], kalin=True)
    fx = x + 26
    fa = foto_ad or v.get("foto")
    if fa == "simge":
        fw = min(210, w * 0.28); fh = min(h - 130, fw * 1.25)
        o += rect(fx, y + 108, fw, fh, "#DCEBF5", sw=3) + kirp(_id("sm"), fx, y + 108, fw, fh, insan_simge(fx + fw / 2, y + 108 + fh * 0.62, fw * 0.42, P["gri"]))
        cx = fx + fw + 34
    elif fa:
        fw = min(210, w * 0.28); fh = min(h - 130, fw * 1.25)
        o += foto(fx, y + 108, fw, fh, fa)
        cx = fx + fw + 34
    else:
        cx = x + 34
    alanw = x + w - 24 - cx
    dikey = any(gen(etk + ":", eb) + 16 + gen(v.get(anah, anah), db, True) > alanw for etk, anah in alanlar)
    yy = y + 150
    for etk, anah in alanlar:
        val = v.get(anah, anah)
        if dikey:
            o += yazi(cx, yy, f"{etk}:", eb, "#5E6670", hiza="sol")
            assert gen(val, db, True) <= alanw + 2, f"mini kart taşıyor: {val}"
            o += yazi(cx, yy + db * 1.1, val, db, K, kalin=True, hiza="sol"); yy += db * 1.1 + eb * 1.35
        else:
            o += yazi(cx, yy, f"{etk}:", eb, "#5E6670", hiza="sol")
            o += yazi(cx + gen(etk + ":", eb) + 16, yy, val, db, K, kalin=True, hiza="sol"); yy += 72
    assert yy - (db if dikey else 40) <= y + h, f"mini kart alt taşıyor {yy} {y+h}"
    o += ornek_damga(x + w * 0.62, y + h * 0.66, 110)
    return o

def cuzdan_eski(x, y, w, alanlar, foto_ad="dede_on_duz", baslik="NÜFUS CÜZDANI"):
    """Eski mavi kapaklı nüfus cüzdanının açık iç sayfası. alanlar: [(etiket, değer)]"""
    h = 330 + len(alanlar) * 70
    o = rect(x - 18, y - 18, w + 36, h + 36, "#2F5D8C", rx=18, sw=3)
    o += rect(x, y, w, h, "#EEF3E6", rx=8, sw=2)
    for i in range(0, int(w), 40): o += line(x + i, y, x + i, y + h, sw=1, color="#DDE6D2")
    o += yazi(x + 28, y + 70, baslik, 46, "#2F5D8C", kalin=True, hiza="sol")
    o += foto(x + w - 200, y + 30, 170, 210, foto_ad, zemin="#E8E3D3")
    for i, (e, d) in enumerate(alanlar):
        yy = y + 310 + i * 70
        assert 36 + gen(e + ":", 44) + gen(d, 46, True) <= w - 20, f"cüzdan taşıyor {d}"
        o += yazi(x + 28, yy, f"{e}:", 44, "#5E6670", hiza="sol") + yazi(x + 40 + gen(e + ":", 44), yy, d, 46, K, kalin=True, hiza="sol")
    o += ornek_damga(x + w * 0.45, y + h * 0.6, 120)
    return o, h

def tablo(x, y, kolon_w, satirlar, baslik_renk=None, rh=82, boy=46, hboy=46, zebra=True, hizalar=None, isaret=None):
    """satirlar[0] başlık. isaret: hücre değeri '✓'/'✗' ise tik/çarpı çizilir."""
    o = ""; X = [x]
    for cw in kolon_w: X.append(X[-1] + cw)
    for i, sat in enumerate(satirlar):
        yy = y + i * rh
        for j, h in enumerate(sat):
            dol = (baslik_renk or P["lacivert"]) if i == 0 else ("#F4F7FB" if zebra and i % 2 == 0 else P["beyaz"])
            o += rect(X[j], yy, kolon_w[j], rh, dol, sw=2.5)
            if i > 0 and h in ("✓", "✗"):
                o += tik(X[j] + kolon_w[j] / 2, yy + rh / 2, 0.7) if h == "✓" else carpi(X[j] + kolon_w[j] / 2, yy + rh / 2, 0.7)
                continue
            hz = (hizalar[j] if hizalar else "middle") if i > 0 else "middle"
            tx = X[j] + kolon_w[j] / 2 if hz == "middle" else X[j] + 22
            b = hboy if i == 0 else boy
            o += yazi(tx, yy + rh / 2 + b * 0.36, h, b, P["beyaz"] if i == 0 else K, kalin=(i == 0), hiza=hz)
    return o

GORSELLER = {}
def gorsel(fn):
    GORSELLER[fn.__name__] = fn
    return fn

RENK = 48
def kucult(yol, genislik=1600):
    from PIL import Image
    im = Image.open(yol); im = im.convert("RGB")
    if im.width != genislik:
        im = im.resize((genislik, round(im.height * genislik / im.width)), Image.LANCZOS)
    q = im.quantize(RENK, method=Image.Quantize.MEDIANCUT, kmeans=3, dither=Image.Dither.NONE)  # PDF boyutu için 48 renk (Chrome görselleri RGB gömer)
    q.save(yol, optimize=True)

def calistir(adlar=None):
    for ad, fn in sorted(GORSELLER.items()):
        if adlar and ad not in adlar: continue
        s = fn()
        kaydet(s, KLASOR, f"{KOD}_{ad}")
        kucult(os.path.join(KLASOR, f"{KOD}_{ad}.png"))

# ================================================================ GÖRSELLER
def _kart_sahne(arka_ad, kisi_kod, kisiler, baslik=None, H=1000, kart_x=40, kart_y=None, w=1120, **kw):
    s = Sahne(1600, H)
    arka(s, arka_ad, sis=0.45)
    for (ad, x, y, h, *ay) in kisiler:
        s.ekle(kisi(ad, x, y, h, bool(ay and ay[0])))
    o, kh = kart_on(kart_x, kart_y if kart_y is not None else (H - 0) / 2 - 330, kisi_kod, w=w, **kw)
    s.ekle(o)
    return s

@gorsel
def P01():
    """Kerem'in kimlik kartı ön yüz; Kerem sınıfta kartını gösteriyor."""
    s = Sahne(1600, 1000)
    arka(s, "ap_sinif", sis=0.45)
    s.ekle(kisi("kerem_on_gosteren", 1420, 985, 640, ayna=True), ad_etiket(1420, 950, "Kerem"))
    o, h = kart_on(30, 150, "kerem", w=1180); s.ekle(o)
    return s

@gorsel
def P02():
    """Ayşe'nin kartı; Ayşe ve Yusuf sınıf panosunun önünde."""
    s = Sahne(1600, 1000)
    arka(s, "ap_sinif", sis=0.45)
    s.ekle(kisi("yusuf_yan_duz", 1310, 985, 560), kisi("ayse_on_duz", 1490, 985, 540))
    s.ekle(ad_etiket(1290, 955, "Yusuf"), ad_etiket(1490, 955, "Ayşe"))
    o, h = kart_on(30, 150, "ayse", w=1180); s.ekle(o)
    return s

@gorsel
def P03():
    """Yaz kampı kayıt masası; Yusuf'un kartı."""
    s = Sahne(1600, 1080)
    arka(s, "ap_okul_bahce", sis=0.4)
    s.ekle(serit(1215, 30, 370, "Kamp Kaydı", P["koyu_yesil"], 46, 80))
    s.ekle(kisi("ogrt_e_on_duz", 1460, 860, 560))
    s.ekle(rect(1230, 750, 360, 40, P["ahsap"], rx=6, sw=3), rect(1250, 790, 320, 280, "#5B8C5A", rx=4, sw=3))
    s.ekle(kisi("yusuf_yan_duz", 1190, 1075, 420))
    o, h = kart_on(15, 150, "yusuf", w=1170); s.ekle(o)
    return s

@gorsel
def P04():
    """Ece'nin kartı arka yüz; Ece salonda sunum defterine yazıyor."""
    s = Sahne(1600, 1000)
    arka(s, "ap_salon", sis=0.45)
    s.ekle(kisi("ece_on_duz", 1450, 990, 540), ad_etiket(1450, 955, "Ece"))
    s.ekle(rect(1270, 40, 320, 330, KAGIT, rx=10, sw=3), yazi(1430, 115, "Ailemi", 46, P["mor"], kalin=True), yazi(1430, 175, "Tanıtıyorum", 44, P["mor"], kalin=True))
    for i in range(3): s.ekle(line(1300, 240 + i * 45, 1560, 240 + i * 45, sw=2, color=P["gri"]))
    o, h = kart_arka(20, 200, "ece", w=1220, baslik="Ece’nin kimlik kartı · arka yüz"); s.ekle(o)
    return s

@gorsel
def P05():
    """Sınıf panosu: dört arkadaşın kart bilgileri (ad + doğum tarihi)."""
    s = Sahne(1600, 1080)
    s.ekle(rect(0, 0, 1600, 1080, "#C99B6A", rx=0, sw=0), rect(20, 20, 1560, 1040, "#E8C99B", rx=14, sw=4))
    s.ekle(serit(320, 40, 960, "4-B Sınıfı · Kimlik Köşesi", P["lacivert"], 48, 80))
    poz = [(50, 150), (820, 150), (50, 600), (820, 600)]
    for (x, y), kk in zip(poz, ["ayse", "kerem", "ece", "yusuf"]):
        s.ekle(mini_kart(x, y, 730, 420, kk, [("Adı Soyadı", "adsoyad"), ("Doğum Tarihi", "dogum")]))
        s.ekle(circle(x + 365, y + 4, 16, P["kirmizi"], sw=2))
    return s

@gorsel
def P06():
    """Nüfus müdürlüğü salonu: dört masa ve tabelaları, sıra ekranı, Ece ve annesinin fişi."""
    s = Sahne(1600, 1100)
    s.ekle(rect(0, 0, 1600, 760, "#EEF1E8", sw=0), rect(0, 760, 1600, 340, "#D8D2C4", sw=0))
    s.ekle(serit(30, 20, 1000, "İLÇE NÜFUS MÜDÜRLÜĞÜ", P["lacivert"], 50, 84))
    tab = ["Doğum Kaydı", "Adres", "Kimlik Kartı", "Pasaport"]
    gorevli = ["ogrt_e_on_duz", "baba_on_duz", "anne_on_duz", "ogrt_k_on_duz"]
    for i, t_ in enumerate(tab):
        x = 30 + i * 392
        s.ekle(rect(x, 140, 360, 160, P["beyaz"], rx=12, sw=3), circle(x + 180, 185, 34, P["mavi"], sw=0), yazi(x + 180, 202, str(i + 1), 48, P["beyaz"], kalin=True))
        s.ekle(yazi(x + 180, 275, t_, 44, K, kalin=True))
        s.ekle(kisi(gorevli[i], x + 250, 776, 400))
        s.ekle(rect(x + 20, 590, 320, 36, P["ahsap"], rx=6, sw=3), rect(x + 40, 626, 280, 150, P["acik_kahve"], rx=4, sw=3))
        s.ekle(rect(x + 50, 500, 120, 90, "#2B2F36", rx=6, sw=2))
    s.ekle(rect(1060, 20, 510, 84, "#1F2A36", rx=10, sw=3), yazi(1315, 80, "Sıradaki: 27", 50, "#7CF29A", kalin=True))
    s.ekle(kisi("anne_yan_duz", 300, 1090, 560), kisi("ece_yan_duz", 450, 1090, 380))
    s.ekle(rect(560, 780, 200, 220, P["beyaz"], rx=8, sw=3), yazi(660, 845, "Sıra", 44, kalin=True), yazi(660, 950, "27", 80, P["kirmizi"], kalin=True))
    s.ekle(kisi("baba_yan_oturan", 1300, 1090, 360, ayna=True), kisi("nine_on_duz", 1480, 1090, 470))
    return s

@gorsel
def P07():
    """Kerem'in üç kartı: kimlik, öğrenci, kütüphane üye kartı."""
    s = Sahne(1600, 1040)
    s.ekle(rect(0, 0, 1600, 1040, "#F4EBDD", sw=0))
    s.ekle(mini_kart(30, 30, 760, 470, "kerem", [("Adı Soyadı", "KEREM AYDIN"), ("Veren", "İçişleri Bakanlığı")], baslik="T.C. KİMLİK KARTI", db=44))
    s.ekle(mini_kart(810, 30, 760, 470, "kerem", [("Adı Soyadı", "KEREM AYDIN"), ("Veren", "Çınar İlkokulu")], baslik="ÖĞRENCİ KARTI", renk=P["koyu_yesil"], db=44))
    s.ekle(mini_kart(30, 540, 760, 470, "kerem", [("Adı Soyadı", "KEREM AYDIN"), ("Veren", "Kent Kütüphanesi")], baslik="KÜTÜPHANE ÜYE KARTI", renk=P["koyu_turuncu"], db=44))
    s.ekle(kisi("kerem_on_gosteren", 1200, 1030, 460, ayna=True), ad_etiket(1200, 995, "Kerem"))
    return s

@gorsel
def P08():
    """Ayşe'nin çizelgesi: Kimlik kartımda yazar mı? (bir satır yanlış)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#FFFFFF", sw=0))
    s.ekle(kagit(30, 30, 1150, 940))
    s.ekle(yazi(605, 110, "Kimlik kartımda yazar mı?", 52, P["mor"], kalin=True))
    rows = [["Bilgi", "Yazar", "Yazmaz"], ["Adım", "✓", ""], ["Doğum tarihim", "✓", ""], ["Göz rengim", "✓", ""],
            ["Cinsiyetim", "✓", ""], ["Okulumun adı", "", "✓"], ["En sevdiğim yemek", "", "✓"]]
    s.ekle(tablo(70, 160, [560, 250, 250], rows, P["mor"], rh=110, boy=48, hizalar=["sol", "middle", "middle"]))
    s.ekle(kisi("ayse_on_gosteren", 1400, 990, 600, ayna=True), ad_etiket(1400, 955, "Ayşe"))
    return s

# ---------------------------------------------------------------- ek çizimler
def kar_tanesi(cx, cy, r, renk="#5AA0D8"):
    o = ""
    for a in range(0, 180, 60):
        dx, dy = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
        o += line(cx - dx, cy - dy, cx + dx, cy + dy, sw=7, color=renk)
    return o + circle(cx, cy, r * 0.18, renk, sw=0)

def cicek(cx, cy, r, renk="#E57BA8"):
    o = ""
    for a in range(0, 360, 60):
        o += circle(cx + r * 0.55 * math.cos(math.radians(a)), cy + r * 0.55 * math.sin(math.radians(a)), r * 0.42, renk, sw=2)
    return o + circle(cx, cy, r * 0.35, P["sari"], sw=2)

def gunes(cx, cy, r):
    o = ""
    for a in range(0, 360, 45):
        o += line(cx + r * 0.7 * math.cos(math.radians(a)), cy + r * 0.7 * math.sin(math.radians(a)), cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)), sw=6, color=P["turuncu"])
    return o + circle(cx, cy, r * 0.55, P["sari"], sw=3)

def yaprak(cx, cy, r, renk="#D9822B"):
    return (path(f"M{f(cx)},{f(cy+r)} Q{f(cx-r*0.9)},{f(cy)} {f(cx)},{f(cy-r)} Q{f(cx+r*0.9)},{f(cy)} {f(cx)},{f(cy+r)} Z", renk, sw=2.5)
            + line(cx, cy + r, cx, cy - r * 0.7, sw=2.5, color=P["kahve"]))

def insan_simge(cx, cy, r=30, renk=None):
    c = renk or P["mavi"]
    return circle(cx, cy - r * 0.55, r * 0.45, c, sw=2) + path(f"M{f(cx-r*0.8)},{f(cy+r)} Q{f(cx-r*0.8)},{f(cy)} {f(cx)},{f(cy)} Q{f(cx+r*0.8)},{f(cy)} {f(cx+r*0.8)},{f(cy+r)} Z", c, sw=2)

def sutun_grafik(x, y, w, h, veriler, ymax, adim, renkler=None, eksen_ad="Öğrenci sayısı", bw=None):
    """x,y: çizim alanının sol üstü; veriler [(etiket, değer)]"""
    o = ""
    for v in range(0, ymax + 1, adim):
        yy = y + h - h * v / ymax
        o += line(x, yy, x + w, yy, sw=2, color="#D5DAE0") + yazi(x - 16, yy + 16, str(v), 44, hiza="sag")
    o += line(x, y - 10, x, y + h, sw=4) + line(x, y + h, x + w, y + h, sw=4)
    n = len(veriler); bw = bw or w / n * 0.5
    renkler = renkler or [P["mavi"], P["turuncu"], P["yesil"], P["mor"], P["kirmizi"], P["sari"]]
    for i, (e, v) in enumerate(veriler):
        cx = x + w * (i + 0.5) / n
        bh = h * v / ymax
        o += rect(cx - bw / 2, y + h - bh, bw, bh, renkler[i % len(renkler)], sw=3)
        o += yazi(cx, y + h + 60, e, 46, kalin=True)
    o += f'<text x="{f(x-110)}" y="{f(y+h/2)}" font-family="{FONT}" font-size="44" fill="{K}" text-anchor="middle" transform="rotate(-90 {f(x-110)} {f(y+h/2)})">{eksen_ad}</text>'
    return o

def takvim(x, y, ay_ad, ilk_gun, gun_sayisi, isaret=(), cw=118, rh=92, renk=None):
    """ilk_gun: 0=Pazartesi. isaret: {gün: renk}"""
    renk = renk or P["kirmizi"]
    satir = math.ceil((ilk_gun + gun_sayisi) / 7)
    o = rect(x, y + 100, cw * 7, 80 + satir * rh, P["beyaz"], sw=3)
    o += rect(x, y, cw * 7, 100, renk, rx=14, sw=3) + yazi(x + cw * 3.5, y + 68, ay_ad, 50, P["beyaz"], kalin=True)
    for j, g in enumerate(["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz"]):
        o += yazi(x + cw * (j + 0.5), y + 160, g, 44, P["koyu_gri"], kalin=True)
    for d in range(1, gun_sayisi + 1):
        k = ilk_gun + d - 1; r, c = divmod(k, 7)
        cx, cy = x + cw * (c + 0.5), y + 180 + r * rh + rh * 0.6
        if d in isaret: o += circle(cx, cy - 15, 40, "none", sw=7, extra=f'style="stroke:{isaret[d]}"')
        o += yazi(cx, cy, str(d), 44, P["kirmizi"] if c >= 5 else K)
    return o, 100 + 80 + satir * rh

def ekran_cerceve(x, y, w, h, renk="#2B2F36", ic="#FFFFFF"):
    return rect(x, y, w, h, renk, rx=40, sw=3) + rect(x + 30, y + 30, w - 60, h - 60, ic, rx=12, sw=2)

@gorsel
def P09():
    """Kaya ailesinin üç kimlik kartı (ortak soyadı)."""
    s = Sahne(1600, 1060)
    arka(s, "ap_salon", sis=0.55)
    s.ekle(mini_kart(30, 30, 760, 470, "yusuf", [("Adı", "ÖMER"), ("Soyadı", "KAYA"), ("Doğum Tarihi", "08.05.1985")], foto_ad="baba_on_duz"))
    s.ekle(mini_kart(810, 30, 760, 470, "yusuf", [("Adı", "ELİF"), ("Soyadı", "KAYA"), ("Doğum Tarihi", "17.10.1988")], foto_ad="anne_on_duz"))
    s.ekle(mini_kart(30, 560, 760, 470, "yusuf", [("Adı", "YUSUF"), ("Soyadı", "KAYA"), ("Doğum Tarihi", "30.01.2017")]))
    s.ekle(kisi("yusuf_on_gosteren", 1220, 1050, 480, ayna=True), ad_etiket(1220, 1015, "Yusuf"))
    return s

@gorsel
def P10():
    """Yusuf ile Ela'nın kartlarının arka yüzleri."""
    s = Sahne(1600, 1240)
    s.ekle(rect(0, 0, 1600, 1240, "#EFE7DA", sw=0))
    o, h = kart_arka(30, 20, "yusuf", w=1280, baslik="Yusuf’un kartı · arka yüz", ozel={"seri": "A17C20931"}); s.ekle(o)
    o, h = kart_arka(290, 640, "yusuf", w=1280, baslik="Ela’nın kartı · arka yüz", ozel={"seri": "A22D81406", "tc": "61827354906", "ad": "ELA", "dogum": "11.07.2020"}); s.ekle(o)
    return s

@gorsel
def P11():
    """Dört yer: hastane, havalimanı, banka, park."""
    s = Sahne(1600, 1180)
    pw, ph = 770, 470
    poz = [(20, 20), (810, 20), (20, 610), (810, 610)]
    ad = ["Hastane", "Havalimanı", "Banka", "Park"]
    # 1 hastane
    panel(s, 20, 20, pw, ph, [rect(0, 0, pw, ph, "#FFFFFF", sw=0, extra='opacity="0.3"'), kisi("doktor_yan_duz", 520, 460, 400, ayna=True), kisi("anne_yan_duz", 250, 460, 380), kisi("kerem_yan_duz", 360, 460, 270)], arka="ap_hastane")
    # 2 havalimanı
    ic = [rect(0, 0, pw, ph, "#DDEFFB", sw=0), rect(0, 330, pw, 140, "#C9CDD2", sw=0), parca("ucak", 400, 230, genislik=420),
          rect(30, 260, 260, 120, P["beyaz"], rx=10, sw=3), yazi(160, 312, "Giriş", 44, P["lacivert"], kalin=True), yazi(160, 362, "Kapısı", 44, P["lacivert"], kalin=True),
          kisi("baba_yan_duz", 480, 460, 300), kisi("ece_yan_duz", 570, 460, 200)]
    panel(s, 810, 20, pw, ph, ic)
    # 3 banka
    ic = [rect(0, 0, pw, ph, "#F1E9DC", sw=0), rect(0, 380, pw, 90, "#D8D2C4", sw=0), rect(80, 80, 610, 300, "#E7E1D2", sw=3),
          rect(80, 80, 610, 80, P["lacivert"], sw=3), yazi(385, 138, "BANKA", 50, P["beyaz"], kalin=True)]
    for i in range(3): ic.append(rect(120 + i * 200, 190, 130, 150, "#BFDCEF", sw=3))
    ic += [kisi("ogrt_k_on_duz", 640, 460, 300), kisi("dede_on_duz", 200, 460, 300)]
    panel(s, 20, 610, pw, ph, ic)
    # 4 park
    panel(s, 810, 610, pw, ph, [kisi("ayse_yan_yuruyen", 250, 450, 260), kisi("yusuf_yan_duz", 420, 450, 260, True), parca("top_oyuncak", 560, 450, yukseklik=70)], arka="ap_park")
    for (x, y), a in zip(poz, ad):
        s.ekle(rect(x, y + ph + 6, pw, 78, P["acik_sari"], rx=12, sw=3), yazi(x + pw / 2, y + ph + 62, a, 48, kalin=True))
    return s

@gorsel
def P12():
    """Kerem'in kartı (son geçerlilik 14.03.2027) ve Mart 2027 takvimi, 20 Mart (bugün) işaretli."""
    s = Sahne(1600, 1200)
    s.ekle(rect(0, 0, 1600, 1200, "#F7F1E6", sw=0))
    o, h = kart_on(20, 30, "kerem", w=1150, alanlar=[("Soyadı", "soyad"), ("Adı", "ad"), ("Doğum Tarihi", "dogum"), ("Son Geçerlilik", "gecer")]); s.ekle(o)
    t_, th = takvim(300, 590, "MART 2027", 0, 31, {20: P["mavi"]}, cw=150, rh=74, renk=P["lacivert"])
    s.ekle(t_)
    s.ekle(rect(1200, 60, 370, 110, P["beyaz"], rx=14, sw=3), circle(1265, 115, 36, "none", sw=7, extra=f'style="stroke:{P["mavi"]}"'), yazi(1320, 131, "= Bugün", 46, kalin=True, hiza="sol"))
    s.ekle(kisi("anne_on_duz", 1340, 600, 380) if False else "")
    return s

@gorsel
def P13():
    """Tablette oyun üyelik ekranı; Ece masada."""
    s = Sahne(1600, 1040)
    arka(s, "ap_salon", sis=0.5)
    s.ekle(ekran_cerceve(30, 30, 1120, 980))
    s.ekle(rect(60, 60, 1060, 100, P["mor"], rx=12, sw=0), yazi(590, 128, "Oyun Dünyası · Üye Ol", 50, P["beyaz"], kalin=True))
    alanlar = [("Takma adın", "Yıldız Kedi"), ("En sevdiğin renk", "Mor"), ("Favori hayvanın", "Yunus"), ("T.C. Kimlik No", "")]
    for i, (e, d) in enumerate(alanlar):
        yy = 190 + i * 180
        s.ekle(yazi(90, yy + 44, e, 46, K, kalin=True, hiza="sol"))
        s.ekle(rect(90, yy + 70, 1000, 90, "#F4F1FA", rx=12, sw=3))
        if d: s.ekle(yazi(120, yy + 132, d, 46, P["koyu_gri"], hiza="sol"))
        else: s.ekle(line(120, yy + 92, 120, yy + 142, sw=4, color=P["koyu_gri"]))
    s.ekle(rect(400, 905, 380, 70, P["yesil"], rx=12, sw=0), yazi(590, 956, "Kaydet", 44, P["beyaz"], kalin=True))
    s.ekle(kisi("ece_on_duz", 1380, 1030, 560), ad_etiket(1380, 995, "Ece"))
    return s

@gorsel
def P14():
    """Kerem'in dedesi: eski nüfus cüzdanı ve yeni kimlik kartı."""
    s = Sahne(1600, 1120)
    s.ekle(rect(0, 0, 1600, 1120, "#F3EEE4", sw=0))
    s.ekle(serit(40, 20, 700, "Eski nüfus cüzdanı", "#2F5D8C", 46, 74), serit(820, 20, 740, "Yeni kimlik kartı", KIRMIZI_KART, 46, 74))
    o, h = cuzdan_eski(58, 140, 700, [("Soyadı", "AYDIN"), ("Adı", "HÜSEYİN"), ("Doğum Yeri", "TRABZON"), ("Doğum Tarihi", "12.04.1954"), ("Medeni Hali", "EVLİ")], foto_ad="dede_on_duz"); s.ekle(o)
    s.ekle(mini_kart(810, 140, 770, 600, "kerem", [("T.C. Kimlik No", "18273645502"), ("Adı Soyadı", "HÜSEYİN AYDIN"), ("Doğum Tarihi", "12.04.1954"), ("Son Geçerlilik", "20.06.2029")], foto_ad="dede_on_duz"))
    s.ekle(kisi("dede_on_duz", 1180, 1110, 340), kisi("kerem_on_gosteren", 1420, 1110, 300, True))
    return s

@gorsel
def P15():
    """Resimli grafik: doğulan mevsim (kış 3, ilkbahar 5, yaz 4, sonbahar 6)."""
    s = Sahne(1600, 1080)
    s.ekle(rect(0, 0, 1600, 1080, "#FFFFFF", sw=0), kagit(20, 20, 1560, 1040))
    s.ekle(yazi(800, 100, "4-A Sınıfı · Doğduğumuz Mevsimler", 52, P["lacivert"], kalin=True))
    satir = [("Kış", kar_tanesi, 3), ("İlkbahar", cicek, 5), ("Yaz", gunes, 4), ("Sonbahar", yaprak, 6)]
    for i, (ad, ik, n) in enumerate(satir):
        y = 220 + i * 175
        s.ekle(rect(60, y - 70, 1480, 150, "#F4F7FB" if i % 2 == 0 else P["beyaz"], rx=12, sw=2))
        s.ekle(ik(130, y + 5, 52), yazi(200, y + 20, ad, 48, kalin=True, hiza="sol"))
        s.ekle(line(500, y - 60, 500, y + 70, sw=3, color=P["gri"]))
        for j in range(n): s.ekle(insan_simge(580 + j * 150, y + 5, 46, [P["mavi"], P["kirmizi"], P["turuncu"], P["koyu_turuncu"]][i]))
    s.ekle(rect(470, 930, 660, 90, P["acik_sari"], rx=14, sw=3), insan_simge(560, 978, 34, P["koyu_gri"]), yazi(620, 992, "= 1 öğrenci", 48, kalin=True, hiza="sol"))
    return s

@gorsel
def P16():
    """Sütun grafiği: 4. sınıfların doğum yılları (2015: 2, 2016: 14, 2017: 10)."""
    s = Sahne(1600, 1080)
    s.ekle(rect(0, 0, 1600, 1080, "#FFFFFF", sw=0), kagit(20, 20, 1560, 1040))
    s.ekle(yazi(800, 105, "4. Sınıf Öğrencilerinin Doğum Yılları", 52, P["lacivert"], kalin=True))
    s.ekle(sutun_grafik(300, 190, 1180, 680, [("2015", 2), ("2016", 14), ("2017", 10)], 16, 2, bw=230))
    s.ekle(yazi(890, 1010, "Doğum yılı", 46, kalin=True))
    return s

@gorsel
def P17():
    """Eylül 2026 takvimi (5 Eylül işaretli), Ece'nin kartı ve pasta."""
    s = Sahne(1600, 1080)
    arka(s, "ap_salon", sis=0.55)
    t_, th = takvim(30, 40, "EYLÜL 2026", 1, 30, {5: P["kirmizi"]}, cw=128, rh=100, renk=P["koyu_turuncu"])
    s.ekle(t_)
    s.ekle(mini_kart(960, 40, 620, 450, "ece", [("Adı Soyadı", "adsoyad"), ("Doğum Tarihi", "dogum")]))
    s.ekle(kisi("ece_on_duz", 1300, 1070, 500))
    s.ekle(masa_on(960, 880, 220) if "masa_on" in globals() else "", parca("kek", 1070, 885, yukseklik=150))
    return s

@gorsel
def P18():
    """Kerem kartını tanıtıyor; Ayşe ve Yusuf konuşuyor."""
    s = Sahne(1600, 1060)
    arka(s, "ap_sinif", sis=0.45)
    s.ekle(kisi("ayse_on_duz", 220, 1050, 500), kisi("kerem_on_duz", 800, 1050, 480), kisi("yusuf_on_duz", 1380, 1050, 500))
    for x, a in ((220, "Ayşe"), (800, "Kerem"), (1380, "Yusuf")): s.ekle(ad_etiket(x, 1015, a))
    s.ekle(mini_kart(470, 40, 660, 440, "kerem", [("Adı Soyadı", "adsoyad"), ("Doğum Tarihi", "dogum")], baslik="KİMLİK KARTI", eb=44, db=46))
    s.ekle(balon_yazi(15, 40, 440, 360, 220, 560, "Kartından doğum tarihini öğrenebiliriz."))
    s.ekle(balon_yazi(1145, 40, 440, 360, 1380, 560, "Kartından resim sevdiğini de öğrenebiliriz."))
    return s

@gorsel
def P19():
    """Ayşe'nin 'Ben Kimim?' panosu."""
    s = Sahne(1600, 1080)
    s.ekle(rect(0, 0, 1600, 1080, "#C99B6A", sw=0), rect(20, 20, 1560, 1040, "#E8C99B", rx=14, sw=4))
    s.ekle(serit(400, 40, 800, "Ben Kimim? · Ayşe", P["mor"], 52, 86))
    s.ekle(kagit(50, 160, 720, 640, "#EAF2FB"), yazi(410, 230, "Kimlik kartımdan", 46, P["lacivert"], kalin=True))
    for i, (e, d) in enumerate([("Adım", "Ayşe"), ("Soyadım", "Demir"), ("Doğum tarihim", "22.11.2016"), ("Uyruğum", "T.C.")]):
        s.ekle(yazi(90, 330 + i * 120, e + ":", 44, P["koyu_gri"], hiza="sol"), yazi(90, 385 + i * 120, d, 48, kalin=True, hiza="sol"))
    s.ekle(kagit(830, 160, 720, 640, "#FFF1E0"), yazi(1190, 230, "Beni ben yapanlar", 46, P["koyu_turuncu"], kalin=True))
    for i, (e, d) in enumerate([("Hobim", "Satranç oynamak"), ("Sevdiğim ders", "Fen Bilimleri"), ("Hayalim", "Veteriner olmak"), ("Rengim", "Yeşil")]):
        s.ekle(yazi(870, 330 + i * 120, e + ":", 44, P["koyu_gri"], hiza="sol"), yazi(870, 385 + i * 120, d, 48, kalin=True, hiza="sol"))
    s.ekle(kisi("ayse_on_duz", 300, 1070, 240), parca("satranc", 1250, 1040, yukseklik=200), parca("kedi", 600, 1040, yukseklik=190))
    return s

@gorsel
def P20():
    """Kimlik kartı çıkarma adımları (karışık): 1 teslim, 2 randevu, 3 parmak izi, 4 müdürlüğe gidiş."""
    s = Sahne(1600, 1180)
    pw, ph = 770, 470
    poz = [(20, 20), (810, 20), (20, 610), (810, 610)]
    # 1 kart teslim
    ic1 = [rect(0, 0, pw, ph, "#EEF1E8", sw=0), kisi("ogrt_k_on_duz", 600, 470, 440), rect(380, 300, 360, 30, P["ahsap"], sw=3), rect(400, 330, 320, 140, P["acik_kahve"], sw=3),
           kisi("anne_yan_gosteren", 200, 460, 400), kisi("kerem_yan_duz", 320, 460, 280),
           rect(395, 220, 110, 70, "#F3F7FB", rx=8, sw=3), rect(395, 220, 110, 20, KIRMIZI_KART, rx=6, sw=0)]
    # 2 randevu (telefon/bilgisayar evde)
    ic2 = [kisi("baba_yan_oturan", 230, 460, 360), rect(360, 300, 360, 26, P["ahsap"], sw=3), rect(420, 170, 230, 140, "#2B2F36", rx=8, sw=3),
           rect(435, 185, 200, 105, "#DDEBFA", sw=0), rect(450, 205, 170, 26, P["lacivert"], sw=0), rect(450, 245, 120, 20, P["yesil"], sw=0)]
    # 3 parmak izi
    ic3 = [rect(0, 0, pw, ph, "#EEF1E8", sw=0), kisi("ogrt_e_on_duz", 520, 470, 450), rect(250, 260, 360, 30, P["ahsap"], sw=3), rect(270, 290, 320, 180, P["acik_kahve"], sw=3),
           rect(380, 200, 150, 60, "#4A4F57", rx=8, sw=3), rect(410, 212, 90, 36, "#7CF29A", rx=6, sw=0),
           kisi("yusuf_yan_duz", 170, 460, 300)]
    # 4 müdürlüğe gidiş
    ic4 = [rect(0, 0, pw, ph, "#DDEFFB", sw=0), rect(0, 400, pw, 70, "#C9CDD2", sw=0), parca("belediye", 470, 410, yukseklik=330),
           kisi("anne_yan_yuruyen" if "anne_yan_yuruyen" in D else "anne_yan_duz", 140, 460, 330), kisi("ece_yan_yuruyen", 250, 460, 230)]
    for (x, y), ic, arka_ad in zip(poz, [ic1, ic2, ic3, ic4], [None, "ap_salon", None, None]):
        panel(s, x, y, pw, ph, ic, arka=arka_ad)
    etk = ["Kart teslim alınır.", "Randevu alınır.", "Parmak izi ve imza verilir.", "Nüfus müdürlüğüne gidilir."]
    for i, ((x, y), e) in enumerate(zip(poz, etk)):
        s.ekle(circle(x + 50, y + 50, 38, P["lacivert"], sw=3), yazi(x + 50, y + 68, str(i + 1), 50, P["beyaz"], kalin=True))
        s.ekle(rect(x, y + ph + 6, pw, 78, P["acik_sari"], rx=12, sw=3), yazi(x + pw / 2, y + ph + 60, e, 44, kalin=True))
    s.ekle(rect(1410, 640, 120, 40, P["beyaz"], sw=0) if False else "")
    return s

def not_kagidi(x, y, w, h, metin, renk="#FFF3A8", boy=44, aci=0):
    o = rect(x + 6, y + 8, w, h, "#B9B29A", rx=6, sw=0, extra='opacity="0.5"') + rect(x, y, w, h, renk, rx=6, sw=2.5)
    ls = sar(metin, w - 30, boy)
    y0 = y + (h - len(ls) * boy * 1.2) / 2 + boy * 0.85
    o += "".join(yazi(x + w / 2, y0 + i * boy * 1.2, l, boy) for i, l in enumerate(ls))
    assert len(ls) * boy * 1.2 <= h - 10, metin
    return f'<g transform="rotate({aci} {f(x+w/2)} {f(y+h/2)})">{o}</g>'

def defter(x, y, w, h, baslik, satirlar, boy=46, aralik=110, renk=None, numara=True, bas_y=None):
    o = kagit(x, y, w, h, "#FFFFFF")
    o += line(x + 90, y, x + 90, y + h, sw=3, color="#E8A0A0")
    for yy in range(int(y + 150), int(y + h - 20), 55): o += line(x + 10, yy, x + w - 10, yy, sw=1.5, color="#BFD4EA")
    o += yazi(x + 110, y + 90, baslik, 48, renk or P["lacivert"], kalin=True, hiza="sol")
    for i, t in enumerate(satirlar):
        yy = (bas_y or y + 200) + i * aralik
        if isinstance(t, tuple):
            o += yazi(x + 110, yy, t[0], boy, hiza="sol") + yazi(x + 110 + t[2], yy, t[1], boy, kalin=True, hiza="sol")
            continue
        assert gen(t, boy) <= w - 130, f"defter taşıyor: {t}"
        o += yazi(x + 110, yy, t, boy, hiza="sol")
    return o

def masa_arkasi(x, y, w, h=150, renk=None):
    return rect(x, y, w, 34, P["ahsap"], rx=6, sw=3) + rect(x + 20, y + 34, w - 40, h, renk or P["acik_kahve"], rx=4, sw=3)

@gorsel
def P21():
    """Yusuf kartını arıyor; Ece, Kerem ve Ayşe öneri veriyor."""
    s = Sahne(1600, 1080)
    arka(s, "ap_salon", sis=0.45)
    s.ekle(kisi("yusuf_yan_egilmis", 150, 1070, 420))
    s.ekle(ad_etiket(150, 1035, "Yusuf"))
    for x, ad, nm, m in ((480, "ece_on_duz", "Ece", "Kartını hep aynı çekmecede sakla."),
                         (930, "kerem_on_duz", "Kerem", "Bulamazsan ailenle nüfus müdürlüğüne git."),
                         (1380, "ayse_on_duz", "Ayşe", "Kartının fotoğrafını internette paylaş.")):
        s.ekle(kisi(ad, x, 1070, 460), ad_etiket(x, 1035, nm))
        s.ekle(balon_yazi(x - 210, 60, 420, 250, x, 570, m))
    return s

@gorsel
def P22():
    """Otel giriş bankosu: görevli kimlik kartlarını istiyor; Ece'nin ailesi."""
    s = Sahne(1600, 1080)
    s.ekle(rect(0, 0, 1600, 780, "#F2E6D3", sw=0), rect(0, 780, 1600, 300, "#C9B08A", sw=0))
    s.ekle(serit(1000, 30, 560, "Otel Girişi", P["koyu_turuncu"], 50, 84))
    for i in range(4):
        for j in range(2): s.ekle(rect(1060 + i * 120, 150 + j * 90, 80, 70, "#D9B98C", rx=6, sw=2), circle(1100 + i * 120, 185 + j * 90, 10, P["sari"], sw=1.5))
    s.ekle(kisi("ogrt_e_on_duz", 1290, 860, 560))
    s.ekle(rect(960, 600, 620, 40, P["kahve"], rx=6, sw=3), rect(980, 640, 580, 430, "#A8754A", rx=4, sw=3))
    s.ekle(balon_yazi(560, 260, 440, 230, 1180, 420, "Kimlik kartlarınızı alabilir miyim?"))
    s.ekle(kisi("baba_yan_duz", 650, 1070, 620), kisi("anne_yan_duz", 420, 1070, 580), kisi("ece_yan_duz", 790, 1070, 400))
    s.ekle(rect(150, 840, 160, 220, P["mavi"], rx=18, sw=3), rect(200, 800, 60, 44, "none", rx=10, sw=6), circle(180, 1065, 12, K, sw=0), circle(280, 1065, 12, K, sw=0))
    return s

@gorsel
def P23():
    """Hastane: doktor ekranında Kerem'in kaydı."""
    s = Sahne(1600, 1080)
    arka(s, "ap_hastane", sis=0.5)
    s.ekle(rect(40, 30, 1040, 600, "#2B2F36", rx=20, sw=3), rect(70, 60, 980, 540, "#FFFFFF", rx=8, sw=0))
    s.ekle(rect(70, 60, 980, 90, P["koyu_yesil"], sw=0), yazi(560, 122, "Hasta Kaydı", 50, P["beyaz"], kalin=True))
    for i, (e, d) in enumerate([("T.C. Kimlik No", "23456789014"), ("Adı Soyadı", "KEREM AYDIN"), ("Doğum Tarihi", "14.03.2017"), ("Önceki muayene", "12.01.2026 · Grip")]):
        yy = 230 + i * 100
        s.ekle(yazi(100, yy, e + ":", 44, P["koyu_gri"], hiza="sol"), yazi(500, yy, d, 48, kalin=True, hiza="sol"))
    s.ekle(rect(520, 630, 80, 80, "#2B2F36", sw=2), rect(380, 700, 360, 24, P["koyu_gri"], rx=6, sw=2))
    s.ekle(kisi("doktor_yan_duz", 1170, 1070, 620, ayna=True))
    s.ekle(kisi("anne_yan_duz", 1520, 1070, 600, ayna=True), kisi("kerem_yan_duz", 1360, 1070, 420, ayna=True), ad_etiket(1360, 1035, "Kerem"))
    return s

@gorsel
def P24():
    """Kerem'in kartı ve kütüphane üyelik formu (doğum yılı yanlış: 2007)."""
    s = Sahne(1600, 1120)
    s.ekle(rect(0, 0, 1600, 1120, "#F4EBDD", sw=0))
    o, h = kart_on(20, 20, "kerem", w=1150, alanlar=[("T.C. Kimlik No", "tc"), ("Soyadı", "soyad"), ("Adı", "ad"), ("Doğum Tarihi", "dogum")]); s.ekle(o)
    s.ekle(kagit(20, 620, 1150, 480), yazi(595, 695, "Kütüphane Üyelik Formu", 50, P["koyu_turuncu"], kalin=True))
    rows = [["Adı", "KEREM"], ["Soyadı", "AYDIN"], ["Doğum Tarihi", "14.03.2007"], ["T.C. Kimlik No", "23456789014"]]
    for i, (e, d) in enumerate(rows):
        yy = 790 + i * 82
        s.ekle(yazi(70, yy, e + ":", 46, P["koyu_gri"], hiza="sol"), yazi(500, yy, d, 50, P["lacivert"], kalin=True, hiza="sol"), line(490, yy + 14, 1120, yy + 14, sw=2, color=P["gri"]))
    s.ekle(kisi("kerem_on_duz", 1390, 1110, 560), ad_etiket(1390, 1075, "Kerem"), parca("kitap_yigini", 1390, 440, yukseklik=200))
    return s

@gorsel
def P25():
    """Sınav giriş belgesi ve Ayşe'nin masası (kimlik kartı yok)."""
    s = Sahne(1600, 1080)
    arka(s, "ap_salon", sis=0.5)
    s.ekle(kagit(30, 30, 820, 1020, "#FFFFFF"))
    s.ekle(rect(30, 30, 820, 110, P["lacivert"], rx=10, sw=3), yazi(440, 105, "Sınav Giriş Belgesi", 52, P["beyaz"], kalin=True))
    s.ekle(yazi(70, 220, "Öğrenci: AYŞE DEMİR", 46, kalin=True, hiza="sol"), yazi(70, 300, "Saat: 10.00", 46, hiza="sol"))
    s.ekle(rect(60, 360, 760, 2, K, sw=0), yazi(70, 440, "Yanınızda getiriniz:", 48, P["kirmizi"], kalin=True, hiza="sol"))
    for i, t in enumerate(["Fotoğraflı kimlik kartı", "Kurşun kalem", "Silgi"]):
        yy = 540 + i * 110
        s.ekle(tik(110, yy - 14, 0.8), yazi(180, yy, t, 48, hiza="sol"))
    s.ekle(yazi(70, 950, "Okul Müdürlüğü", 44, P["koyu_gri"], hiza="sol"))
    s.ekle(kisi("ayse_on_duz", 1460, 1070, 520), ad_etiket(1460, 1035, "Ayşe"))
    s.ekle(rect(880, 700, 470, 34, P["ahsap"], rx=6, sw=3), rect(900, 734, 24, 330, P["kahve"], sw=2), rect(1306, 734, 24, 330, P["kahve"], sw=2))
    s.ekle(parca("silgi_kalem", 990, 700, yukseklik=110), parca("su_matarasi", 1130, 700, yukseklik=190), parca("kalemlik", 1260, 700, yukseklik=150))
    s.ekle(parca("okul_cantasi", 1000, 1070, yukseklik=230))
    return s

@gorsel
def P26():
    """Tablo: altı öğrencinin doğum tarihi ve cinsiyeti."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#FFFFFF", sw=0), kagit(20, 20, 1260, 960))
    s.ekle(yazi(650, 100, "4-B Sınıfı Kimlik Bilgileri", 52, P["lacivert"], kalin=True))
    rows = [["Adı", "Doğum Tarihi", "Cinsiyeti"], ["Ece", "05.09.2016", "K"], ["Kerem", "14.03.2017", "E"], ["Ayşe", "22.11.2016", "K"],
            ["Yusuf", "30.01.2017", "E"], ["Deniz", "08.03.2017", "K"], ["Emir", "19.06.2016", "E"]]
    s.ekle(tablo(60, 150, [360, 480, 340], rows, P["lacivert"], rh=110, boy=48))
    s.ekle(kisi("ogrt_k_on_duz", 1440, 990, 640))
    return s

@gorsel
def P27():
    """Kerem'in kimlik kartı ve Leyla'nın yabancı kimlik belgesi (Uyruğu)."""
    s = Sahne(1600, 1040)
    arka(s, "ap_sinif", sis=0.55)
    s.ekle(mini_kart(30, 30, 760, 520, "kerem", [("Adı Soyadı", "KEREM AYDIN"), ("Uyruğu", "T.C.")], baslik="T.C. KİMLİK KARTI"))
    s.ekle(mini_kart(810, 30, 760, 520, "kerem", [("Adı Soyadı", "LEYLA ALİYEVA"), ("Uyruğu", "AZE")], baslik="YABANCI KİMLİK BELGESİ", renk=P["mavi"], foto_ad="simge"))
    s.ekle(kisi("kerem_on_duz", 410, 1030, 430), ad_etiket(410, 995, "Kerem"))
    s.ekle(etiket(1190, 900, "AZE: Azerbaycan", 46, dolgu=P["acik_mavi"]))
    s.ekle(etiket(1190, 780, "T.C.: Türkiye Cumhuriyeti", 46, dolgu=P["acik_sari"]))
    return s

@gorsel
def P28():
    """Kerem'in soy ağacı (anne kutusu ?) ve kartının arka yüzü."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#F7F1E6", sw=0))
    def kutu(cx, cy, ust, alt, renk):
        w = max(gen(ust, 44), gen(alt, 48, True)) + 60
        return rect(cx - w / 2, cy - 75, w, 150, renk, rx=18, sw=3) + yazi(cx, cy - 15, ust, 44, P["koyu_gri"]) + yazi(cx, cy + 48, alt, 48, kalin=True)
    L_ = [(260, 215, 260, 290), (700, 215, 700, 290), (260, 290, 700, 290), (480, 290, 480, 350), (260, 350, 480, 350), (260, 350, 260, 410),
          (260, 560, 260, 620), (700, 560, 700, 620), (260, 620, 700, 620), (480, 620, 480, 765)]
    for a in L_: s.ekle(line(*a, sw=4))
    s.ekle(kutu(260, 140, "Dede", "HÜSEYİN", "#DCEBF5"), kutu(700, 140, "Nine", "AYSEL", "#F7DCE4"))
    s.ekle(kutu(260, 485, "Baba", "MURAT", "#DCEBF5"))
    s.ekle(rect(560, 410, 280, 150, "#FFF3C4", rx=18, sw=4, extra=f'style="stroke:{P["kirmizi"]}"'), yazi(700, 470, "Anne", 44, P["koyu_gri"]), yazi(700, 535, "?", 60, P["kirmizi"], kalin=True))
    s.ekle(kutu(480, 840, "Ben", "KEREM AYDIN", "#E3F1D6"))
    s.ekle(line(480, 290, 480, 410, sw=0) if False else "")
    # arka yüz özeti
    x, y, w, h = 980, 120, 590, 520
    s.ekle(rect(x + 8, y + 10, w, h, "#7E8792", rx=30, sw=0, extra='opacity="0.35"'), rect(x, y, w, h, "#F3F7FB", rx=30, sw=4))
    s.ekle(kirp(_id("ka"), x, y, w, 90, rect(x, y, w, 130, "#E9D7DC", rx=30, sw=0)), yazi(x + w / 2, y + 62, "Kerem’in kartı (arka)", 44, KIRMIZI_KART, kalin=True))
    s.ekle(alan(x + 40, y + 160, "Anne Adı", "SELMA"), alan(x + 40, y + 300, "Baba Adı", "MURAT"), ornek_damga(x + w / 2, y + 380, 120))
    s.ekle(kisi("kerem_on_gosteren", 1280, 990, 330, ayna=True))
    return s

@gorsel
def P29():
    """Kaybolan kart ile yeni kart: seri no ve son geçerlilik farklı, T.C. kimlik no aynı."""
    s = Sahne(1600, 1080)
    arka(s, "ap_salon", sis=0.55)
    s.ekle(serit(30, 20, 760, "Kaybolan kart", P["koyu_gri"], 48, 80), serit(810, 20, 760, "Yeni kart", P["koyu_yesil"], 48, 80))
    alan_ = [("T.C. Kimlik No", "tc"), ("Seri No", "seri"), ("Son Geçerlilik", "gecer")]
    s.ekle(mini_kart(30, 120, 760, 560, "kerem", alan_, ozel={"seri": "A12K34567", "gecer": "14.03.2027"}))
    s.ekle(mini_kart(810, 120, 760, 560, "kerem", alan_, ozel={"seri": "A31P90215", "gecer": "02.10.2030"}))
    s.ekle(kisi("kerem_on_gosteren", 800, 1070, 360), ad_etiket(800, 1035, "Kerem"))
    return s

@gorsel
def P30():
    """Telefon mesajı: kimlik kartı 24 Mart'tan sonra teslim alınabilir."""
    s = Sahne(1600, 1080)
    arka(s, "ap_salon", sis=0.5)
    s.ekle(rect(80, 20, 700, 1040, "#22262C", rx=60, sw=3), rect(110, 70, 640, 940, "#F1F4F8", rx=20, sw=0))
    s.ekle(rect(110, 70, 640, 110, "#DDE3EA", sw=0), yazi(430, 140, "Nüfus Müdürlüğü", 46, kalin=True))
    s.ekle(rect(140, 230, 580, 470, P["beyaz"], rx=28, sw=2.5))
    s.ekle(cok_satir(165, 300, "Sayın Elif KAYA, Yusuf KAYA adına kimlik kartı başvurunuz alındı. Kartınızı 24 Mart’tan sonra müdürlüğümüzden teslim alabilirsiniz.", 530, 44, hiza="sol"))
    s.ekle(yazi(700, 680, "18 Mart 10.15", 44, P["koyu_gri"], hiza="sag"))
    s.ekle(kisi("anne_on_duz", 1120, 1070, 640), kisi("yusuf_on_duz", 1400, 1070, 440), ad_etiket(1400, 1035, "Yusuf"))
    return s

@gorsel
def P31():
    """Ece'nin dedesinin eski nüfus cüzdanı (doğum yeri Trabzon)."""
    s = Sahne(1600, 960)
    arka(s, "ap_salon", sis=0.5)
    o, h = cuzdan_eski(48, 60, 960, [("Soyadı", "YILMAZ"), ("Adı", "RIZA"), ("Baba Adı", "HASAN"), ("Ana Adı", "FADİME"),
                                      ("Doğum Yeri", "TRABZON"), ("Doğum Tarihi", "03.02.1952"), ("Medeni Hali", "EVLİ")], foto_ad="dede_on_duz")
    s.ekle(o)
    s.ekle(kisi("dede_yan_oturan" if "dede_yan_oturan" in D else "dede_on_duz", 1230, 950, 520, ayna=True), kisi("ece_on_gosteren", 1470, 950, 430, ayna=True), ad_etiket(1470, 915, "Ece"))
    return s

@gorsel
def P32():
    """Ayşe'nin kartı: numaralı alanlar 1 Cinsiyeti, 2 Uyruğu, 3 Son Geçerlilik, 4 Seri No."""
    s = Sahne(1600, 1000)
    arka(s, "ap_sinif", sis=0.45)
    o, h = kart_on(30, 150, "ayse", w=1190, numaralar={"seri": "4", "cins": "1", "uyruk": "2", "gecer": "3"}); s.ekle(o)
    s.ekle(kisi("ayse_on_gosteren", 1430, 990, 600, ayna=True), ad_etiket(1430, 955, "Ayşe"))
    return s

@gorsel
def P33():
    """Yusuf okul bahçesinde yerde bir kimlik kartı buldu (Ayşe'nin kartı)."""
    s = Sahne(1600, 1080)
    arka(s, "ap_okul_bahce", sis=0.35)
    s.ekle(mini_kart(30, 30, 820, 470, "ayse", [("Adı Soyadı", "adsoyad"), ("Doğum Tarihi", "dogum")]))
    s.ekle(kesik(500, 500, 1000, 980, P["koyu_gri"], 5))
    s.ekle(kisi("yusuf_yan_egilmis", 1150, 1070, 470))
    s.ekle(rect(1010, 1010, 90, 56, "#F3F7FB", rx=8, sw=3, extra='transform="rotate(-12 1055 1038)"'), rect(1010, 1010, 90, 16, KIRMIZI_KART, rx=4, sw=0, extra='transform="rotate(-12 1055 1038)"'))
    s.ekle(circle(1060, 1035, 80, "none", sw=5, extra=f'style="stroke:{P["koyu_gri"]}" stroke-dasharray="12 8"'))
    s.ekle(kisi("ogrt_k_on_duz", 1450, 900, 440), ad_etiket(1150, 1035, "Yusuf") if False else "")
    return s

@gorsel
def P34():
    """Öğretmenin defteri: beş öğrencinin doğum tarihi."""
    s = Sahne(1600, 1040)
    arka(s, "ap_sinif", sis=0.5)
    s.ekle(defter(30, 30, 1080, 980, "Doğum günleri listesi", [(a, b, 300) for a, b in [("Kerem", "14.03.2017"), ("Ece", "05.09.2016"), ("Ayşe", "22.11.2016"), ("Yusuf", "30.01.2017"), ("Deniz", "08.03.2017")]], boy=52, aralik=150, bas_y=250))
    s.ekle(kisi("ogrt_k_on_duz", 1360, 1030, 660))
    return s

@gorsel
def P35():
    """Kerem'in kartı ve defterine yazdığı dört cümle (3. cümle yanlış)."""
    s = Sahne(1600, 1080)
    s.ekle(rect(0, 0, 1600, 1080, "#F4EBDD", sw=0))
    s.ekle(mini_kart(20, 30, 640, 560, "kerem", [("Soyadı", "soyad"), ("Doğum Tarihi", "dogum"), ("Uyruğu", "uyruk")], foto_ad="kerem_on_duz"))
    s.ekle(defter(680, 30, 900, 1020, "Kimlik kartım", ["1. Soyadım AYDIN.", "2. 2017 yılında doğdum.", "3. Kartımda okulumun adı yazar.", "4. Uyruğum T.C."], boy=46, aralik=190, bas_y=280))
    s.ekle(kisi("kerem_on_gosteren", 330, 1070, 440), ad_etiket(330, 1035, "Kerem"))
    return s

@gorsel
def P36():
    """Satranç turnuvası başvuru formu (doldurulmuş)."""
    s = Sahne(1600, 1080)
    s.ekle(rect(0, 0, 1600, 1080, "#EFE7DA", sw=0))
    s.ekle(kagit(20, 20, 1200, 1040, "#FFFFFF"))
    s.ekle(rect(20, 20, 1200, 110, P["koyu_yesil"], rx=10, sw=3), yazi(620, 95, "Okul Satranç Turnuvası", 52, P["beyaz"], kalin=True))
    s.ekle(yazi(620, 205, "Başvuru Formu", 48, P["koyu_yesil"], kalin=True))
    for i, (e, d) in enumerate([("Adı Soyadı", "KEREM AYDIN"), ("Doğum Tarihi", "14.03.2017"), ("T.C. Kimlik No", "23456789014"), ("Cinsiyeti", "E"), ("Okulu", "Çınar İlkokulu"), ("Sınıfı", "4-B")]):
        yy = 320 + i * 120
        s.ekle(yazi(70, yy, e + ":", 46, P["koyu_gri"], hiza="sol"), yazi(500, yy, d, 50, P["lacivert"], kalin=True, hiza="sol"), line(490, yy + 16, 1170, yy + 16, sw=2, color=P["gri"]))
    s.ekle(parca("satranc", 1410, 420, yukseklik=260), kisi("kerem_on_duz", 1410, 1070, 560), ad_etiket(1410, 1035, "Kerem"))
    return s

# ================================================================ OYSS görselleri
@gorsel
def P37():
    """Ece'nin kimlik kartı ön yüz (OYSS)."""
    s = Sahne(1600, 1000)
    arka(s, "ap_salon", sis=0.45)
    o, h = kart_on(25, 150, "ece", w=1180); s.ekle(o)
    s.ekle(kisi("ece_on_gosteren", 1420, 990, 560, ayna=True), ad_etiket(1420, 955, "Ece"))
    return s

@gorsel
def P38():
    """Kerem'in kartının arka yüzü; Kerem annesi ve babasıyla."""
    s = Sahne(1600, 1080)
    arka(s, "ap_salon", sis=0.45)
    o, h = kart_arka(20, 30, "kerem", w=1240, baslik="Kerem’in kimlik kartı · arka yüz"); s.ekle(o)
    s.ekle(kisi("baba_on_duz", 1050, 1075, 560), kisi("anne_on_duz", 1300, 1075, 530), kisi("kerem_on_duz", 1490, 1075, 400), ad_etiket(1490, 1040, "Kerem"))
    return s

@gorsel
def P39():
    """Resimli grafik: 4-C doğum yılları, 1 simge = 2 öğrenci (2015: 1, 2016: 6, 2017: 4,5 simge)."""
    s = Sahne(1600, 980)
    s.ekle(rect(0, 0, 1600, 980, "#FFFFFF", sw=0), kagit(20, 20, 1560, 940))
    s.ekle(yazi(800, 105, "4-C Sınıfı · Doğum Yıllarımız", 52, P["lacivert"], kalin=True))
    renk = [P["mavi"], P["koyu_turuncu"], P["yesil"]]
    for i, (yil, n) in enumerate([("2015", 1), ("2016", 6), ("2017", 4.5)]):
        y = 260 + i * 190
        s.ekle(rect(60, y - 80, 1480, 165, "#F4F7FB" if i % 2 == 0 else P["beyaz"], rx=12, sw=2), yazi(110, y + 20, yil, 52, kalin=True, hiza="sol"))
        s.ekle(line(300, y - 70, 300, y + 75, sw=3, color=P["gri"]))
        for j in range(math.ceil(n)):
            g = insan_simge(390 + j * 160, y + 5, 52, renk[i])
            if n - j == 0.5: g = kirp(_id("yr"), 390 + j * 160 - 60, y - 80, 60, 170, g)
            s.ekle(g)
    s.ekle(rect(450, 830, 700, 100, P["acik_sari"], rx=14, sw=3), insan_simge(550, 880, 38, P["koyu_gri"]), yazi(620, 897, "= 2 öğrenci", 50, kalin=True, hiza="sol"))
    return s

@gorsel
def P40():
    """Yılmaz ailesinin haftalık planı."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#FFFFFF", sw=0), kagit(20, 20, 1290, 960))
    s.ekle(yazi(665, 105, "Yılmaz Ailesinin Haftalık Planı", 52, P["koyu_turuncu"], kalin=True))
    rows = [["Gün", "Plan"], ["Pazartesi", "Hastanede göz muayenesi"], ["Salı", "Parkta piknik"], ["Çarşamba", "Bankada hesap açma"],
            ["Perşembe", "Markette alışveriş"], ["Cuma", "Uçakla İzmir’e yolculuk"]]
    s.ekle(tablo(60, 160, [370, 840], rows, P["koyu_turuncu"], rh=125, boy=48, hizalar=["sol", "sol"]))
    s.ekle(kisi("ece_on_duz", 1460, 990, 480), ad_etiket(1460, 955, "Ece"))
    return s

@gorsel
def P41():
    """Nüfus müdürlüğü kapısındaki duyuru; Kerem ve babası."""
    s = Sahne(1600, 1080)
    s.ekle(rect(0, 0, 1600, 1080, "#E9E4D8", sw=0), rect(0, 900, 1600, 180, "#C9CDD2", sw=0))
    s.ekle(rect(30, 30, 1130, 860, "#FFFFFF", rx=14, sw=4))
    s.ekle(rect(30, 30, 1130, 110, KIRMIZI_KART, rx=14, sw=4), yazi(595, 105, "DUYURU · Kimlik Kartı Başvurusu", 50, P["beyaz"], kalin=True))
    for i, t in enumerate(["Başvuru için önce randevu alınız.", "Çalışma saatleri: 08.30 – 17.30", "Hafta sonu kapalıyız.",
                           "Çocuklar annesi ya da babasıyla", "gelmelidir.", "Eski kimlik kartınızı getiriniz."]):
        yy = 230 + i * 105
        if t != "gelmelidir.": s.ekle(circle(85, yy - 16, 12, P["kirmizi"], sw=0))
        s.ekle(yazi(120, yy, t, 48, hiza="sol"))
    s.ekle(yazi(1130, 860, "İlçe Nüfus Müdürlüğü", 44, P["koyu_gri"], hiza="sag"))
    s.ekle(kisi("baba_on_duz", 1300, 1070, 640), kisi("kerem_on_duz", 1500, 1070, 440), ad_etiket(1500, 1035, "Kerem"))
    return s

@gorsel
def P42():
    """Ayşe'nin ninesi: eski nüfus cüzdanı ve yeni kimlik kartı."""
    s = Sahne(1600, 1120)
    s.ekle(rect(0, 0, 1600, 1120, "#F3EEE4", sw=0))
    s.ekle(serit(40, 20, 700, "Eski nüfus cüzdanı", "#2F5D8C", 46, 74), serit(820, 20, 740, "Yeni kimlik kartı", KIRMIZI_KART, 46, 74))
    o, h = cuzdan_eski(58, 140, 700, [("Soyadı", "DEMİR"), ("Adı", "NAZMİYE"), ("Doğum Yeri", "SİVAS"), ("Doğum Tarihi", "07.07.1956"), ("Medeni Hali", "EVLİ")], foto_ad="nine_on_duz"); s.ekle(o)
    s.ekle(mini_kart(810, 140, 770, 600, "ayse", [("T.C. Kimlik No", "27364518208"), ("Adı Soyadı", "NAZMİYE DEMİR"), ("Doğum Tarihi", "07.07.1956"), ("Son Geçerlilik", "15.11.2030")], foto_ad="nine_on_duz"))
    s.ekle(kisi("nine_on_duz", 1180, 1110, 340), kisi("ayse_on_gosteren", 1420, 1110, 300, True))
    return s

@gorsel
def P43():
    """Yusuf kartını arıyor; panoda not, kart koltuğun altında."""
    s = Sahne(1600, 1000)
    arka(s, "ap_salon", sis=0.3)
    s.ekle(not_kagidi(40, 40, 620, 300, "Yarın müze gezisi var. Kimlik kartını getir!", "#FFF3A8", 46, -3))
    s.ekle(kisi("yusuf_yan_egilmis", 1000, 990, 480))
    s.ekle(rect(1260, 930, 90, 56, "#F3F7FB", rx=8, sw=3, extra='transform="rotate(8 1305 958)"'), rect(1260, 930, 90, 16, KIRMIZI_KART, rx=4, sw=0, extra='transform="rotate(8 1305 958)"'))
    s.ekle(circle(1305, 955, 80, "none", sw=5, extra=f'style="stroke:{P["kirmizi"]}" stroke-dasharray="12 8"'))
    s.ekle(ad_etiket(1000, 955, "Yusuf"))
    return s

@gorsel
def P44():
    """Kerem'in yapışkan notları: kimlik bilgisi ve kişisel özellikler karışık."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#C99B6A", sw=0), rect(20, 20, 1560, 960, "#E8C99B", rx=14, sw=4))
    s.ekle(serit(380, 40, 840, "Kerem’in notları", P["lacivert"], 50, 84))
    notlar = ["Soyadım AYDIN", "Resim yapmayı severim", "Doğum tarihim 14.03.2017", "Futbol oynarım", "Uyruğum T.C.", "Mimar olmak isterim"]
    renk = ["#FFF3A8", "#D7F0C8", "#CFE6F7", "#F9D5E0", "#FFE2C0", "#E6DAF5"]
    for i, (n, r) in enumerate(zip(notlar, renk)):
        c, rr = i % 3, i // 3
        s.ekle(not_kagidi(60 + c * 500, 170 + rr * 320, 460, 270, f"{i+1}. {n}", r, 48, [-3, 2, -2, 3, -1, 2][i]))
    s.ekle(kisi("kerem_on_duz", 1500, 975, 0.01) if False else "")
    return s

if __name__ == "__main__":
    calistir(sys.argv[1:] or None)
