"""T.4.4.9 pilot görselleri (19.12.2026) — karma yol: kütüphane parçası + kodla yazılmış, okunur form metinleri.
Çalıştır: python3 -I pilot_sahneler.py [P01 P02 ...]   (boşsa hepsi)
Tuval 1400x1000 (sayfada ~88 mm genişlik): en küçük yazı 34 px."""
import sys, os, math, html
sys.path.insert(0, "/mnt/project-files/vektor_cizim")
from vektorkit import Sahne, P
from vektorkit.kutuphane import parca, dizin
from vektorkit.core import rect, circle, ellipse, path, line, poly, f
from PIL import ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
KOD = "T.4.4.9"
W, H = 1400, 1000
D = dizin()
FONT = "DejaVu Sans"
_FT = {}
def _ft(boy, kalin=False, italik=False):
    ad = "DejaVuSans" + {(0,0):"",(1,0):"-Bold",(0,1):"",(1,1):"-Bold"}[(bool(kalin),bool(italik))]
    k = (ad, boy)
    if k not in _FT: _FT[k] = ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{ad}.ttf", boy)
    return _FT[k]
def olc(t, boy, kalin=False, italik=False): return _ft(boy, kalin, italik).getlength(t)

MAVI_EL = "#1F3C88"   # mavi tükenmez (el yazısı)
KIRMIZI = "#C62828"
_n = [0]
def _id(p="k"): _n[0] += 1; return f"{p}{_n[0]}"

def T(x, y, t, boy=40, kalin=False, renk="#222", hiza="start", italik=False, extra=""):
    st = ' font-style="italic"' if italik else ""
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{FONT}" font-size="{boy}" font-weight="{"bold" if kalin else "normal"}"{st} '
            f'fill="{renk}" text-anchor="{hiza}" {extra}>{html.escape(t)}</text>')

def sar(t, boy, gen, kalin=False, italik=False):
    satir, cur = [], ""
    for k in t.split():
        dene = (cur + " " + k).strip()
        if olc(dene, boy, kalin, italik) <= gen or not cur: cur = dene
        else: satir.append(cur); cur = k
    if cur: satir.append(cur)
    return satir

def paragraf(x, y, t, boy, gen, kalin=False, renk="#222", italik=False, ara=1.25, hiza="start"):
    """y: ilk satırın üst kenarı. Döner: (svg, yükseklik)"""
    out = []; satirlar = []
    for parca_ in t.split("\n"): satirlar += sar(parca_, boy, gen, kalin, italik)
    for i, s in enumerate(satirlar):
        xx = x + (gen / 2 if hiza == "middle" else 0)
        out.append(T(xx, y + boy * 0.95 + i * boy * ara, s, boy, kalin, renk, hiza, italik))
    return "".join(out), len(satirlar) * boy * ara

def kutu(x, y, w, h, dolgu="#FFFFFF", kenar="#555", sw=3, rx=8, kesik=False):
    d = ' stroke-dasharray="12 8"' if kesik else ""
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{dolgu}" stroke="{kenar}" stroke-width="{sw}"{d}/>'

def isaret(x, y, s, tur="X", renk=MAVI_EL):
    """(x,y) kutu sol üstü, s kenar"""
    if tur == "X":
        return (f'<path d="M{f(x+s*.2)},{f(y+s*.2)} L{f(x+s*.8)},{f(y+s*.8)} M{f(x+s*.8)},{f(y+s*.2)} L{f(x+s*.2)},{f(y+s*.8)}" '
                f'stroke="{renk}" stroke-width="{f(s*.13)}" stroke-linecap="round"/>')
    if tur == "v":
        return (f'<path d="M{f(x+s*.15)},{f(y+s*.55)} L{f(x+s*.42)},{f(y+s*.82)} L{f(x+s*.9)},{f(y+s*.12)}" fill="none" '
                f'stroke="{renk}" stroke-width="{f(s*.13)}" stroke-linecap="round" stroke-linejoin="round"/>')
    if tur == "o":
        return circle(x + s / 2, y + s / 2, s * 0.3, renk, sw=0)
    return ""

def imza_cizgi(x, y, ad, boy=40, renk=MAVI_EL):
    w = olc(ad, boy, italik=True)
    return (T(x, y, ad, boy, renk=renk, italik=True) +
            f'<path d="M{f(x-6)},{f(y+12)} q{f(w*0.3)},14 {f(w*0.6)},2 t{f(w*0.5)},-6" fill="none" stroke="{renk}" stroke-width="3" stroke-linecap="round"/>')

# ---- Form kartı ---------------------------------------------------------------
def form(x, y, w, baslik, alanlar, renk="#3B6EA8", yonerge=None, lw=None, boy=38, deger_boy=38, satir_h=74, ust_not=None):
    """alanlar: listede şu biçimler
      ("m", etiket, deger, {ops})     metin alanı; ops: renk, tasma(bool), karalama(bool), soru(bool), kirmizi_not
      ("s", etiket, [(ad, isaret)], {ops})  seçim kutuları; isaret: None/'X'/'v'/sayı-yazı
      ("t", etiket, [8 hane], {ops})  tarih kutuları gg aa yyyy
      ("i", etiket, imza|None)        imza alanı
      ("b", başlık)                   bölüm başlığı (renkli şerit)
      ("p", metin)                    düz açıklama
    Döner (svg, yükseklik)"""
    o = []; lw = lw or int(w * 0.36)
    pad = 26; iy = y + 86
    yon_svg = ""
    if yonerge:
        ps, ph = paragraf(x + pad + 18, iy + 10, yonerge, 34, w - 2 * pad - 36, italik=False, renk="#333")
        o.append(kutu(x + pad, iy, w - 2 * pad, ph + 26, "#FFF7DA", "#D9B84A", 2.5, 10))
        o.append(ps); iy += ph + 26 + 18
    if ust_not:
        ps, ph = paragraf(x + pad, iy, ust_not, 32, w - 2 * pad, renk="#555", italik=True); o.append(ps); iy += ph + 10
    bx = x + pad + lw; bw = w - pad - (bx - x)
    for a in alanlar:
        t = a[0]; ops = a[3] if len(a) > 3 else {}
        if t == "b":
            o.append(rect(x + pad, iy, w - 2 * pad, 54, renk, rx=8, sw=0) + T(x + pad + 16, iy + 39, a[1], 34, True, "#FFFFFF")); iy += 70; continue
        if t == "p":
            ps, ph = paragraf(x + pad, iy, a[1], 34, w - 2 * pad, renk="#333"); o.append(ps); iy += ph + 12; continue
        et = a[1]
        # etiket (gerekirse iki satır)
        es = sar(et, boy, lw - 14, kalin=True)
        eh = len(es) * boy * 1.15
        rh = max(satir_h, eh + 16)
        if t == "m":
            deger = a[2]; bh = ops.get("h", rh - 12)
            dsat = sar(deger, deger_boy, bw - 30, italik=True) if (deger and not ops.get("tasma")) else ([deger] if deger else [])
            if len(dsat) > 1: bh = max(bh, len(dsat) * deger_boy * 1.2 + 18)
            rh = max(rh, bh + 12)
            o.append(kutu(bx, iy, bw, bh, ops.get("dolgu", "#FAFAFA"), "#777", 2.5, 6))
            for i, ds in enumerate(dsat):
                o.append(T(bx + 16, iy + bh / 2 + deger_boy * 0.36 - (len(dsat) - 1) * deger_boy * 0.6 + i * deger_boy * 1.2, ds, deger_boy,
                           renk=ops.get("renk", MAVI_EL), italik=True))
            if ops.get("tasma") and deger:
                # ilk parça kutuda, devamı kutunun altından dışarı taşar
                kel = deger.split(); ic_ = ""; kalan = list(kel)
                while kalan and olc((ic_ + " " + kalan[0]).strip(), deger_boy) < bw - 30: ic_ = (ic_ + " " + kalan.pop(0)).strip()
                o[-1] = T(bx + 16, iy + bh / 2 + deger_boy * 0.36, ic_, deger_boy, renk=MAVI_EL, italik=True)
                if kalan: o.append(T(bx + bw * 0.3, iy + bh + deger_boy * 0.3, " ".join(kalan), deger_boy, renk=MAVI_EL, italik=True,
                                     extra=f'transform="rotate(5,{f(bx+bw*0.3)},{f(iy+bh)})"'))
                rh += deger_boy * 0.6
            if ops.get("soru"):
                o.append(T(bx + bw / 2, iy + bh / 2 + 18, "?", 52, True, KIRMIZI, "middle"))
            if ops.get("karalama"):
                for k in range(3):
                    xx = bx + 40 + k * 70
                    o.append(f'<path d="M{xx},{iy+bh-14} q18,-40 34,-6 t34,-8 t30,-10" fill="none" stroke="{MAVI_EL}" stroke-width="5"/>')
        elif t == "s":
            cx = bx; cy = iy + (rh - 12) / 2 - 22; s = 44
            for ad, isr in a[2]:
                gw = s + 14 + olc(ad, 36) + 34
                if cx + gw > x + w - pad and cx > bx: cx = bx; cy += 60; rh += 60
                o.append(kutu(cx, cy, s, s, "#FFFFFF", "#555", 3, 4))
                if isr in ("X", "v", "o"): o.append(isaret(cx, cy, s, isr))
                elif isr: o.append(T(cx + s / 2, cy + s - 8, str(isr), 36, True, MAVI_EL, "middle", italik=True))
                o.append(T(cx + s + 12, cy + s - 9, ad, 36))
                cx += gw
        elif t == "t":
            hane = a[2]; s = min(52, (bw - 40) / 8.6); cx = bx
            cy = iy + (rh - 12) / 2 - s / 2
            for i in range(8):
                if i in (2, 4): o.append(T(cx + 4, cy + s - 6, ".", 40, True)); cx += 18
                o.append(kutu(cx, cy, s, s, "#FFFFFF", "#555", 2.5, 3))
                if hane[i] not in (None, ""): o.append(T(cx + s / 2, cy + s - 10, str(hane[i]), 36, renk=MAVI_EL, hiza="middle", italik=True))
                cx += s + 4
            if ops.get("alt"):
                g0 = bx; gx = [g0 + s, g0 + 2 * (s + 4) + 18 + s, g0 + 4 * (s + 4) + 36 + 2 * s - 4]
                for xx_, ad_ in zip(gx, ("gün", "ay", "yıl")): o.append(T(xx_, cy + s + 32, ad_, 28, renk="#666", hiza="middle"))
                rh += 26
        elif t == "i":
            bh = rh + 10
            o.append(kutu(bx, iy, bw, bh, "#FFFFFF", "#777", 2.5, 6, kesik=True))
            if a[2]: o.append(imza_cizgi(bx + 30, iy + bh / 2 + 12, a[2], 40))
            rh = bh + 12
        # etiket yaz
        ey = iy + (rh - 12) / 2 - eh / 2
        for i, es_ in enumerate(es): o.append(T(x + pad, ey + boy * 0.92 + i * boy * 1.15, es_, boy, True))
        if ops.get("kirmizi_not"):
            o.append(T(bx, iy + rh + 22, ops["kirmizi_not"], 30, True, KIRMIZI)); rh += 34
        iy += rh + 6
    h = iy - y + 14
    bas = (rect(x, y, w, h, "#FFFFFF", rx=18, sw=4) +
           f'<path d="M{x+2},{y+72} V{y+18} Q{x+2},{y+2} {x+18},{y+2} H{x+w-18} Q{x+w-2},{y+2} {x+w-2},{y+18} V{y+72} Z" fill="{renk}"/>' +
           T(x + w / 2, y + 52, baslik, 40 if olc(baslik, 40, True) < w - 40 else 34, True, "#FFFFFF", "middle"))
    return bas + "".join(o), h

# ---- Sahne paneli, balon -----------------------------------------------------
def panel(x, y, w, h, arka=None, ogeler=(), ax=0.5, zemin=None, kenar=True):
    cid = _id("pn"); g = []
    if arka:
        k = D[arka]; sc = max(w / k["w"], h / k["h"]); bw = k["w"] * sc
        g.append(parca(arka, w * 0.5 + (0.5 - ax) * (bw - w), h, genislik=bw))
    if zemin: g.append(rect(-5, h - zemin[0], w + 10, zemin[0] + 5, zemin[1], sw=0))
    g += list(ogeler)
    ic = f'<g transform="translate({f(x)},{f(y)})">' + "\n".join(g) + "</g>"
    o = (f'<clipPath id="{cid}"><rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="16"/></clipPath>'
         f'<g clip-path="url(#{cid})">{ic}</g>')
    if kenar: o += f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="16" fill="none" stroke="#8A939C" stroke-width="3"/>'
    return o

def kisi(ad, x, y, h, ayna=False): return parca(ad, x, y, yukseklik=h, ayna=ayna)

def balon(x, y, w, metin, kx, ky, boy=34, dolgu="#FFFFFF", kalin=False, dusunce=False):
    _, ph = paragraf(0, 0, metin, boy, w - 36, kalin=kalin)
    h = ph + 28
    if ky - (y + h) > 110: y = ky - 110 - h          # kuyruk kısa kalsın: balon başın hemen üstünde
    ps, ph = paragraf(x + 18, y + 14, metin, boy, w - 36, kalin=kalin, hiza="middle")
    cx = min(max(kx, x + 50), x + w - 50)
    taban = y + h if ky > y + h else y
    if dusunce:
        o = rect(x, y, w, h, dolgu, rx=min(40, h / 2.4), sw=3)
        for i, r in enumerate((14, 9)):
            t = (i + 1) / 3
            o += circle(cx + (kx - cx) * t, taban + (ky - taban) * t, r, dolgu, sw=3)
        return o + ps, h
    o = (rect(x, y, w, h, dolgu, rx=min(30, h / 3), sw=3) +
         f'<polygon points="{f(cx-28)},{f(taban)} {f(cx+28)},{f(taban)} {f(kx)},{f(ky)}" fill="{dolgu}" stroke="{P["kontur"]}" stroke-width="3" stroke-linejoin="round"/>' +
         rect(cx - 26, taban - (5 if taban == y + h else -2), 52, 7, dolgu, sw=0))
    return o + ps, h

def etiket(x, y, t, boy=34, dolgu="#FFFFFF", kenar="#555", renk="#222", kalin=True):
    w = olc(t, boy, kalin) + 28
    return kutu(x - w / 2, y - boy - 4, w, boy + 22, dolgu, kenar, 2.5, 8) + T(x, y + 4, t, boy, kalin, renk, "middle")

def numara(x, y, n, r=30, dolgu="#E9A400"):
    return circle(x, y, r, dolgu, sw=3) + T(x, y + r * 0.42, str(n), int(r * 1.15), True, "#FFFFFF", "middle")

def yapiskan(x, y, w, metin, boy=32, renk="#FFE97A", aci=-3):
    ps, ph = paragraf(x + 16, y + 14, metin, boy, w - 32, renk="#333")
    return f'<g transform="rotate({aci},{f(x+w/2)},{f(y)})">' + rect(x, y, w, ph + 30, renk, rx=4, sw=2) + ps + "</g>", ph + 30

def formu_koy(s, x, w, baslik, alanlar, y=None, hmax=None, **k):
    """Formu dikeyde ortalar (y verilmezse)."""
    _, h = form(x, 0, w, baslik, alanlar, **k)
    if y is None: y = max(20, ((hmax or s.h) - h) / 2)
    svg, h = form(x, y, w, baslik, alanlar, **k); s.ekle(svg); return y, h

def kaydet(s, kod):
    yol = os.path.join(OUT, f"{KOD}_{kod}")
    os.environ["VK_SVG"] = "0"
    s.kaydet(yol); print("✓", kod)

def yeni(): return Sahne(W, H, zemin="#FFFFFF")

def masa(x, y, w, renk=None):
    return rect(x, y, w, 26, renk or P["ahsap"], rx=6) + rect(x + 24, y + 26, 20, 240, P["kahve"]) + rect(x + w - 44, y + 26, 20, 240, P["kahve"])

def kagit(x, y, w, h, aci=0, satir=4):
    o = rect(x, y, w, h, "#FFFFFF", rx=3, sw=2.5)
    for i in range(satir): o += line(x + w * 0.12, y + h * (0.25 + i * 0.17), x + w * 0.85, y + h * (0.25 + i * 0.17), 3, "#9AA7B5")
    return f'<g transform="rotate({aci},{f(x+w/2)},{f(y+h/2)})">{o}</g>' if aci else o

def yuz(cx, cy, r, tip, dolgu=None):
    d = dolgu or {"mutlu": "#FFD54F", "kararsiz": "#FFE9A8", "uzgun": "#B9D4F1"}[tip]
    o = circle(cx, cy, r, d, sw=2.5) + circle(cx - r * .35, cy - r * .2, r * .1, "#333", sw=0) + circle(cx + r * .35, cy - r * .2, r * .1, "#333", sw=0)
    if tip == "mutlu": o += f'<path d="M{f(cx-r*.45)},{f(cy+r*.2)} Q{f(cx)},{f(cy+r*.65)} {f(cx+r*.45)},{f(cy+r*.2)}" fill="none" stroke="#333" stroke-width="3.5" stroke-linecap="round"/>'
    elif tip == "uzgun": o += f'<path d="M{f(cx-r*.45)},{f(cy+r*.5)} Q{f(cx)},{f(cy+r*.1)} {f(cx+r*.45)},{f(cy+r*.5)}" fill="none" stroke="#333" stroke-width="3.5" stroke-linecap="round"/>'
    else: o += line(cx - r * .4, cy + r * .35, cx + r * .4, cy + r * .35, 3.5, "#333")
    return o

def tablet_cerceve(x, y, w, h):
    return rect(x - 26, y - 26, w + 52, h + 52, "#2E3440", rx=34, sw=3) + rect(x, y, w, h, "#FFFFFF", rx=6, sw=0) + circle(x + w + 13, y + h / 2, 7, "#555", sw=0)

#@@SAHNELER@@
# ---- ek yardımcılar ---------------------------------------------------------
def tablo(x, y, sutun_w, satirlar, baslik=None, satir_h=70, boy=36, bas_renk="#3B6EA8", deger_el=None):
    """satirlar: [[hücre,...]]; deger_el: el yazısıyla (mavi italik) yazılacak sütun indeksleri"""
    o = []; yy = y; deger_el = deger_el or ()
    if baslik:
        xx = x
        for w_, b in zip(sutun_w, baslik):
            o.append(rect(xx, yy, w_, satir_h, bas_renk, sw=2.5) + T(xx + w_ / 2, yy + satir_h / 2 + boy * 0.36, b, boy, True, "#FFFFFF", "middle")); xx += w_
        yy += satir_h
    for r, sat in enumerate(satirlar):
        xx = x
        for c, (w_, h_) in enumerate(zip(sutun_w, sat)):
            o.append(rect(xx, yy, w_, satir_h, "#FFFFFF" if r % 2 == 0 else "#F3F6FA", sw=2.5))
            if isinstance(h_, str):
                el = c in deger_el
                o.append(T(xx + (18 if el else w_ / 2), yy + satir_h / 2 + boy * 0.36, h_, boy, not el and c == 0, MAVI_EL if el else "#222", "start" if el else "middle", italik=el))
            elif callable(h_): o.append(h_(xx, yy, w_, satir_h))
            xx += w_
        yy += satir_h
    return "".join(o), yy - y

def pano(x, y, w, h):
    return rect(x - 18, y - 18, w + 36, h + 36, "#A0703F", rx=10, sw=3) + rect(x, y, w, h, "#D8B07A", rx=4, sw=2)

def raptiye(x, y, renk="#D9574F"): return circle(x, y, 11, renk, sw=2)

def takvim(x, y, w, ay_adi, yil, ay, isaretli=(), cizili=(), basla_pzt=True):
    import calendar
    hucre = w / 7; o = [rect(x, y, w, 80, "#C0392B", rx=10, sw=3), T(x + w / 2, y + 56, f"{ay_adi} {yil}", 42, True, "#FFFFFF", "middle")]
    gunler = ["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz"]
    for i, g in enumerate(gunler): o.append(T(x + hucre * i + hucre / 2, y + 122, g, 30, True, "#555", "middle"))
    hafta = calendar.monthcalendar(yil, ay); yy = y + 140
    for hf in hafta:
        for i, gun in enumerate(hf):
            if gun:
                cx, cy = x + hucre * i + hucre / 2, yy + hucre * 0.45
                if gun in isaretli: o.append(circle(cx, cy - 10, hucre * 0.4, "none", sw=5, extra=f'style="stroke:{KIRMIZI}"'))
                o.append(T(cx, cy + 3, str(gun), 34, gun in isaretli, "#C0392B" if i >= 5 else "#222", "middle"))
        yy += hucre * 0.9
    h = yy - y + 10
    return rect(x, y, w, h, "#FFFFFF", rx=10, sw=3) + "".join(o), h

def monitor(x, y, w, h):
    return (rect(x - 22, y - 22, w + 44, h + 44, "#3A4049", rx=16, sw=3) + rect(x, y, w, h, "#FFFFFF", sw=0) +
            rect(x + w / 2 - 50, y + h + 22, 100, 50, "#5E6670", sw=3) + rect(x + w / 2 - 140, y + h + 70, 280, 20, "#5E6670", rx=8, sw=3))

def dugme(x, y, w, h, t, renk="#2E8B57"):
    return rect(x, y, w, h, renk, rx=h / 2, sw=2.5) + T(x + w / 2, y + h / 2 + 13, t, 36, True, "#FFFFFF", "middle")

def canta(cx, cy, s=1.0, renk="#D9574F"):
    o = path(f"M{cx-60*s},{cy-70*s} Q{cx},{cy-150*s} {cx+60*s},{cy-70*s}", "none", 10)
    o += rect(cx - 95 * s, cy - 85 * s, 190 * s, 220 * s, renk, rx=40 * s, sw=4)
    o += rect(cx - 65 * s, cy + 20 * s, 130 * s, 90 * s, "#B8443D", rx=20 * s, sw=3)
    o += line(cx + 70 * s, cy - 40 * s, cx + 120 * s, cy + 10 * s, 4, "#555")
    pts = " ".join(f"{f(cx+120*s+r*math.cos(math.radians(-90+i*36)))},{f(cy+45*s+r*math.sin(math.radians(-90+i*36)))}" for i, r in ((i, (36 if i % 2 == 0 else 15) * s) for i in range(10)))
    o += f'<polygon points="{pts}" fill="#F7C948" stroke="#3A3A3A" stroke-width="3"/>'
    return o

def zarf(x, y, w, h):
    return rect(x, y, w, h, "#FBF3E4", rx=6, sw=3) + path(f"M{x},{y} L{x+w/2},{y+h*0.42} L{x+w},{y}", "none", 3) + rect(x + w - 110, y + 20, 80, 95, "#E9A400", rx=4, sw=2)

def kitap_kapak(x, y, w, h, ad, yazar, resim):
    o = rect(x, y, w, h, "#3E8E7E", rx=8, sw=4) + rect(x, y, 24, h, "#2C6B5E", rx=4, sw=3)
    ps, ph = paragraf(x + 40, y + 30, ad, 46, w - 70, kalin=True, renk="#FFFFFF", hiza="middle")
    o += ps
    # kaplumbağa
    cx, cy = x + w / 2 + 10, y + h * 0.58
    o += ellipse(cx + 80, cy + 10, 30, 22, "#A8D08D", sw=3) + ellipse(cx, cy, 90, 60, "#8BC34A", sw=3)
    o += path(f"M{cx-60},{cy} Q{cx},{cy-70} {cx+60},{cy}", "none", 3) + ellipse(cx - 50, cy + 55, 18, 12, "#A8D08D", sw=3) + ellipse(cx + 40, cy + 55, 18, 12, "#A8D08D", sw=3)
    o += circle(cx + 90, cy + 4, 4, "#333", sw=0)
    o += T(x + w / 2 + 12, y + h - 92, f"Yazan: {yazar}", 28, True, "#FFFFFF", "middle")
    o += T(x + w / 2 + 12, y + h - 46, f"Resimleyen: {resim}", 26, False, "#E8F5E9", "middle")
    return o

def afis(x, y, w, baslik, satirlar, renk="#8E44AD", boy=34):
    o = []; yy = y + 100
    for s_ in satirlar:
        ps, ph = paragraf(x + 30, yy, "• " + s_, boy, w - 60); o.append(ps); yy += ph + 10
    h = yy - y + 16
    return (rect(x, y, w, h, "#FFFDF5", rx=10, sw=4) + rect(x, y, w, 80, renk, rx=10, sw=0) + rect(x, y + 60, w, 20, renk, sw=0) +
            T(x + w / 2, y + 56, baslik, 42, True, "#FFFFFF", "middle") + "".join(o) + raptiye(x + 30, y + 20) + raptiye(x + w - 30, y + 20)), h

def kara_tahta(x, y, w, h, satirlar, boy=44):
    o = rect(x - 14, y - 14, w + 28, h + 28, "#A0703F", rx=8, sw=3) + rect(x, y, w, h, "#2F5D50", rx=4, sw=2)
    for i, s_ in enumerate(satirlar): o += T(x + w / 2, y + 30 + boy + i * boy * 1.4, s_, boy, False, "#FFFFFF", "middle")
    return o

def ky(h, ust=960): return ust - h - 12   # balon kuyruğu: kişinin başının hemen üstü

# ============================================================================
# SAHNELER  (P01-P31 test, P32-P41 OYSS)
# ============================================================================
def P01():  # kütüphane üyelik — adres boş
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_kutuphane", [kisi("ogrt_k_yan_duz", 110, 960, 600), kisi("ayse_yan_duz", 310, 960, 470, ayna=True)], ax=0.75))
    b, _ = balon(40, 50, 370, "Kitap alabilmek için formu getirdim.", 320, ky(470, 980)); s.ekle(b)
    formu_koy(s, 460, 920, "KÜTÜPHANE ÜYELİK FORMU", [
        ("m", "Adı Soyadı", "Ayşe Demir"), ("m", "Sınıfı", "4-B"), ("m", "Okul numarası", "318"),
        ("m", "Ev adresi", ""), ("m", "Veli telefonu", "0532 418 27 90"), ("i", "Veli imzası", "S. Demir")],
        yonerge="Formu tükenmez kalemle doldurunuz. Bütün alanlar doldurulmalıdır.")
    kaydet(s, "P01")

def P02():  # kulüp seçimi — iki kulüp işaretli
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_sinif", [kisi("yusuf_on_mutlu", 230, 960, 520)], ax=0.3))
    b, _ = balon(36, 50, 390, "Satranç da müzik de çok güzel! İkisini de seçtim.", 230, ky(520, 980)); s.ekle(b)
    formu_koy(s, 460, 920, "KULÜP SEÇİM FORMU", [
        ("m", "Adı Soyadı", "Yusuf Çelik"), ("m", "Sınıfı", "4-C"),
        ("s", "Kulüp", [("Satranç", "X"), ("Müzik", "X"), ("Resim", None), ("Spor", None), ("Doğa", None)]),
        ("i", "Öğrenci imzası", "Yusuf")],
        yonerge="Katılmak istediğiniz kulübü X ile işaretleyiniz. Yalnızca BİR kulüp seçebilirsiniz.", renk="#2E8B57")
    kaydet(s, "P02")

def P03():  # gezi izin — imza yok
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_salon", [kisi("anne_yan_oturan", 140, 960, 560), kisi("kerem_yan_duz", 330, 960, 450, ayna=True)], ax=0.4))
    b, _ = balon(40, 50, 370, "Anne, form yarın sabah okulda olmalı!", 330, ky(450, 980)); s.ekle(b)
    formu_koy(s, 460, 920, "MÜZE GEZİSİ İZİN FORMU", [
        ("p", "Gezi: Arkeoloji Müzesi · 16 Ekim 2026 Cuma"),
        ("m", "Öğrencinin adı", "Kerem Aydın"),
        ("s", "Velinin kararı", [("İzin veriyorum", "X"), ("İzin vermiyorum", None)]),
        ("m", "Velinin adı soyadı", "Selma Aydın"), ("m", "Tarih", "14.10.2026"), ("i", "Velinin imzası", None)],
        yonerge="Bir kutucuğu işaretleyiniz. Velinin adını yazıp imzalaması gerekir. İmzasız form kabul edilmez.", renk="#C0582B")
    kaydet(s, "P03")

def P04():  # doğum tarihi kutuları yanlış sırada
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_sinif", [kisi("ece_on_gosteren", 220, 960, 500)], ax=0.6))
    b, _ = balon(36, 50, 390, "Ben 9 Mart 2016'da doğdum.", 220, ky(500, 980)); s.ekle(b)
    formu_koy(s, 460, 920, "ŞİİR YARIŞMASI BAŞVURU FORMU", [
        ("m", "Adı Soyadı", "Ece Yıldız"), ("m", "Okulu", "Atatürk İlkokulu"), ("m", "Sınıfı", "4-A"),
        ("t", "Doğum tarihi", list("20160309"), {"alt": True}),
        ("i", "İmza", "Ece")],
        yonerge="Doğum tarihinizi kutulara örnekteki gibi yazınız. Örnek: 5 Eylül 2016 → 05.09.2016", renk="#7B4FA0")
    kaydet(s, "P04")

def P05():  # çevrim içi form: zorunlu alan uyarısı
    s = yeni()
    s.ekle(panel(20, 20, 400, 960, "ap_yatak_oda", [kisi("kerem_on_duz", 200, 960, 470)], ax=0.3))
    b, _ = balon(36, 50, 370, "Gönder'e bastım ama kayıt olmadı!", 200, ky(470, 980)); s.ekle(b)
    x0, w0 = 490, 860
    al = [
        ("m", "Ad Soyad *", "Kerem Aydın"), ("m", "Sınıf *", "4-A"),
        ("m", "Veli telefonu *", "", {"dolgu": "#FDECEC", "kirmizi_not": "⚠ Bu alan zorunludur."}),
        ("m", "En sevdiğin kitap", "")]
    kw = dict(ust_not="* işaretli alanların doldurulması zorunludur.", renk="#1565C0", lw=340)
    _, h = form(0, 0, w0 - 40, "YAZ OKUMA ŞENLİĞİ KAYDI", al, **kw)
    h0 = h + 140; y0 = (H - h0) / 2
    s.ekle(tablet_cerceve(x0, y0, w0, h0))
    svg, h = form(x0 + 20, y0 + 20, w0 - 40, "YAZ OKUMA ŞENLİĞİ KAYDI", al, **kw)
    s.ekle(svg, dugme(x0 + w0 / 2 - 130, y0 + 40 + h, 260, 70, "GÖNDER"))
    kaydet(s, "P05")

def P06():  # isteğe bağlı alan boş
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_okul_bahce", [kisi("kerem_yan_duz", 110, 960, 450), kisi("ayse_on_uzgun", 310, 960, 470)], ax=0.5))
    b, _ = balon(30, 40, 400, "Hobilerim alanını boş bıraktım. Formum geçersiz mi sayılır?", 310, ky(470, 980)); s.ekle(b)
    formu_koy(s, 460, 920, "KİTAP FUARI GÖNÜLLÜ FORMU", [
        ("m", "Adı Soyadı (zorunlu)", "Ayşe Demir"), ("m", "Sınıfı (zorunlu)", "4-B"),
        ("s", "Gelebileceği gün (zorunlu)", [("Cumartesi", "X"), ("Pazar", None)]),
        ("m", "Hobileri (isteğe bağlı)", ""), ("i", "Veli imzası (zorunlu)", "S. Demir")],
        yonerge="Zorunlu alanların hepsini doldurunuz. İsteğe bağlı alanları dilerseniz boş bırakabilirsiniz.", renk="#00897B", lw=360)
    kaydet(s, "P06")

def P07():  # büyük harf yönergesi
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_okul_bahce", [kisi("ogrt_e_yan_duz", 120, 960, 610), kisi("yusuf_yan_duz", 320, 960, 470, ayna=True)], ax=0.2))
    b, _ = balon(40, 50, 370, "Hocam, yaz spor okulu formum hazır.", 320, ky(470, 980)); s.ekle(b)
    formu_koy(s, 460, 920, "YAZ SPOR OKULU KAYIT FORMU", [
        ("m", "ADI SOYADI", "YUSUF ÇELİK"), ("m", "OKULU", "Cumhuriyet İlkokulu"), ("m", "SINIFI", "4-C"),
        ("m", "SPOR DALI", "YÜZME"), ("m", "VELİ TELEFONU", "0533 271 40 18")],
        yonerge="Formu BÜYÜK HARFLERLE doldurunuz.", renk="#E67E22")
    kaydet(s, "P07")

def P08():  # hangi form? (pano)
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_sinif", [kisi("ece_on_uzgun", 210, 960, 490)], ax=0.8))
    b, _ = balon(30, 50, 400, "Montumu kantinde unuttum. Geri döndüğümde yerinde yoktu!", 210, ky(490, 980)); s.ekle(b)
    s.ekle(pano(490, 60, 860, 880))
    kartlar = [("KÜTÜPHANE ÜYELİK FORMU", "#3B6EA8"), ("KAYIP EŞYA BİLDİRİM FORMU", "#C0392B"), ("KULÜP SEÇİM FORMU", "#2E8B57"),
               ("GEZİ İZİN FORMU", "#C0582B"), ("SAĞLIK BİLGİ FORMU", "#00897B"), ("SERVİS KAYIT FORMU", "#7B4FA0")]
    for i, (ad, rk) in enumerate(kartlar):
        cx = 520 + (i % 2) * 415; cy = 90 + (i // 2) * 285; w, h = 385, 255
        o = rect(cx, cy, w, h, "#FFFFFF", rx=6, sw=3) + rect(cx, cy, w, 110, rk, rx=6, sw=0)
        ps, _ = paragraf(cx + 34, cy + 10, ad, 33, w - 68, True, "#FFFFFF", hiza="middle")
        for k in range(3): o += line(cx + 40, cy + 150 + k * 32, cx + w - 120, cy + 150 + k * 32, 4, "#BFC5CC") + rect(cx + w - 100, cy + 136 + k * 32, 60, 22, "#FFFFFF", sw=2)
        s.ekle(f'<g transform="rotate({(-2, 1.5, 1, -1.5, -1, 2)[i]},{cx+w/2},{cy})">' + o + ps + raptiye(cx + 18, cy + 16, "#F7C948") + raptiye(cx + w - 18, cy + 16, "#F7C948") + "</g>")
    kaydet(s, "P08")

def P09():  # sıralama: 4 kare
    s = yeni()
    pw, ph = 665, 400
    kareler = [
        ("ap_kutuphane", [kisi("ogrt_k_yan_duz", 450, ph, 380, ayna=True), kisi("kerem_yan_duz", 250, ph, 300),
                          kagit(330, 150, 70, 90, -10)], "Formu görevliye verir.", 0.7),
        ("ap_yatak_oda", [masa(300, 250, 300), kisi("kerem_yan_oturan", 230, ph, 300), kagit(380, 120, 110, 140, -8, 5)], "Yönergeyi dikkatle okur.", 0.4),
        ("ap_sinif", [masa(250, 260, 340), kisi("kerem_yan_egilmis", 190, ph, 320), kagit(330, 215, 140, 45, 0, 2), parca("buyutec", 420, 260, yukseklik=110)], "Yazdıklarını kontrol eder.", 0.5),
        ("ap_salon", [masa(300, 260, 320), kisi("kerem_yan_oturan", 230, ph, 300), kagit(330, 225, 150, 40, 0, 2), parca("kalem", 400, 240, yukseklik=80)], "Boşlukları doldurur.", 0.6)]
    for i, (ap, ic, yazi, ax) in enumerate(kareler):
        x = 25 + (i % 2) * (pw + 40); y = 20 + (i // 2) * (ph + 100)
        s.ekle(panel(x, y, pw, ph, ap, ic, ax=ax), numara(x + 45, y + 45, i + 1, 32))
        s.ekle(T(x + pw / 2, y + ph + 62, yazi, 40, True, "#222", "middle"))
    kaydet(s, "P09")

def P10():  # 4 öğrencinin aynı alana yazdıkları
    s = yeni()
    s.ekle(panel(20, 20, 380, 960, "ap_sinif", [kisi("ogrt_k_on_duz", 190, 960, 640)], ax=0.1))
    b, _ = balon(30, 40, 340, "Hangi yazım örneğe uyuyor?", 190, ky(640, 980)); s.ekle(b)
    x0 = 430
    s.ekle(rect(x0, 40, 940, 920, "#FFFFFF", rx=18, sw=4), rect(x0 + 2, 42, 936, 80, "#3B6EA8", rx=16, sw=0),
           T(x0 + 470, 96, "KAYIT FORMU · Doğum yeri ve yılı", 40, True, "#FFFFFF", "middle"))
    ps, ph = paragraf(x0 + 50, 160, "Doğum yerinizi ve doğum yılınızı örnekteki gibi yazınız. Örnek: Bursa / 2016", 36, 840)
    s.ekle(kutu(x0 + 30, 145, 880, ph + 34, "#FFF7DA", "#D9B84A", 2.5, 10), ps)
    tsvg, th = tablo(x0 + 40, 200 + ph + 40, [260, 600], [["Ece", "2016 / Konya"], ["Kerem", "sivas-2016"], ["Ayşe", "Van"], ["Yusuf", "Kars / 2015"]],
                     baslik=["Öğrenci", "Forma yazdığı"], satir_h=110, boy=40, deger_el=(1,))
    s.ekle(tsvg); kaydet(s, "P10")

def P11():  # kantin anketi (bağlam çifti)
    s = yeni()
    s.ekle(panel(20, 20, 400, 960, "ap_market", [parca("kantin_tezgah", 200, 960, genislik=380), kisi("ayse_arka", 300, 975, 420)], ax=0.5))
    x0 = 450; w0 = 920
    s.ekle(rect(x0, 30, w0, 940, "#FFFFFF", rx=18, sw=4), rect(x0 + 2, 32, w0 - 4, 80, "#D35400", rx=16, sw=0),
           T(x0 + w0 / 2, 88, "KANTİN ANKETİ", 42, True, "#FFFFFF", "middle"))
    ps, ph = paragraf(x0 + 46, 145, "Her soru için yalnızca BİR yüzü X ile işaretleyiniz.", 36, w0 - 90)
    s.ekle(kutu(x0 + 26, 132, w0 - 52, ph + 30, "#FFF7DA", "#D9B84A", 2.5, 10), ps)
    isr = [{0}, {0, 1}, set(), {2}]
    sorular = ["1. Kantin temiz mi?", "2. Ürünler taze mi?", "3. Fiyatlar uygun mu?", "4. Sıra kısa mı?"]
    def yuzhucre(tip, var):
        def g(xx, yy, w_, h_):
            o = yuz(xx + w_ / 2 - 30, yy + h_ / 2, 30, tip) + kutu(xx + w_ / 2 + 14, yy + h_ / 2 - 22, 44, 44, "#FFF", "#555", 3, 4)
            if var: o += isaret(xx + w_ / 2 + 14, yy + h_ / 2 - 22, 44, "X")
            return o
        return g
    rows = [[sq] + [yuzhucre(t, j in isr[i]) for j, t in enumerate(("mutlu", "kararsiz", "uzgun"))] for i, sq in enumerate(sorular)]
    tsvg, th = tablo(x0 + 26, 160 + ph + 50, [452, 146, 146, 146], rows, baslik=["Soru", "Evet", "Biraz", "Hayır"], satir_h=130, boy=33, bas_renk="#D35400")
    s.ekle(tsvg.replace('font-weight="bold" fill="#222" text-anchor="middle"', 'font-weight="bold" fill="#222" text-anchor="middle"'))
    kaydet(s, "P11")

def P12():  # kargo: gönderen-alıcı yer değiştirmiş
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_market", [kisi("dede_yan_duz", 110, 960, 600), kisi("kerem_yan_duz", 300, 960, 450), parca("koli", 380, 960, yukseklik=160)], ax=0.2))
    b, _ = balon(30, 50, 400, "Erzurum'daki ninem Hatice Aydın'a hediye gönderiyoruz.", 290, ky(450, 980)); s.ekle(b)
    formu_koy(s, 460, 920, "KARGO GÖNDERİ FORMU", [
        ("b", "GÖNDEREN"), ("m", "Adı Soyadı", "Hatice Aydın"), ("m", "Adresi", "Lale Cad. No: 12 Yakutiye / Erzurum"),
        ("b", "ALICI"), ("m", "Adı Soyadı", "Kerem Aydın"), ("m", "Adresi", "Gül Sok. No: 5 Selçuklu / Konya")],
        yonerge="Gönderen, paketi yollayan kişidir. Alıcı, paketin teslim edileceği kişidir.", renk="#6D4C41", lw=250)
    kaydet(s, "P12")

def P13():  # sağlık: boy-kilo yer değiştirmiş
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_hastane", [kisi("doktor_yan_duz", 110, 960, 600), kisi("ayse_yan_duz", 310, 960, 470, ayna=True)], ax=0.4))
    b, _ = balon(30, 50, 380, "Boyun 138 santimetre, kilon 32 kilogram.", 110, ky(600, 980)); s.ekle(b)
    formu_koy(s, 460, 920, "OKUL SAĞLIK BİLGİ FORMU", [
        ("m", "Adı Soyadı", "Ayşe Demir"), ("m", "Boy (cm)", "32"), ("m", "Kilo (kg)", "138"), ("m", "Vücut ısısı (°C)", "36,5"),
        ("s", "Alerjisi var mı?", [("Evet", None), ("Hayır", "X")])],
        yonerge="Ölçüm sonuçlarını parantez içindeki birimlere göre ilgili alana yazınız.", renk="#00897B")
    kaydet(s, "P13")

def P14():  # taşan, karalanmış form
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_sinif", [kisi("ogrt_e_yan_oturan", 150, 960, 520), kisi("yusuf_yan_duz", 330, 960, 460, ayna=True)], ax=0.5))
    y, h = formu_koy(s, 460, 920, "YAZ KAMPI KAYIT FORMU", [
        ("m", "Adı Soyadı", "Yusuf Çelik"),
        ("m", "Adresi", "Gaziosmanpaşa Mahallesi Çınar Sokağı No: 7", {"tasma": True}),
        ("m", "Sınıfı", "", {"karalama": True}), ("m", "Veli telefonu", "0505 ...  ??? 21", {"karalama": True}),
        ("m", "Kamp dönemi", "1. dönem")],
        yonerge="Formu okunaklı yazınız. Yazılarınızı kutuların içine sığdırınız.", renk="#2980B9", lw=280, y=200)
    n, nh = yapiskan(980, 40, 380, "Yusuf, bu formu yeniden doldurmalısın.", 32, aci=3)
    s.ekle(n); kaydet(s, "P14")

def P15():  # kermes günleri
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_okul_bahce", [kisi("ece_on_duz", 220, 960, 480)], ax=0.7))
    b, _ = balon(30, 50, 400, "Ben yalnızca çarşamba ve cuma günleri gelebilirim.", 220, ky(480, 980)); s.ekle(b)
    formu_koy(s, 460, 920, "KERMES GÖNÜLLÜ FORMU", [
        ("m", "Adı Soyadı", "Ece Yıldız"), ("m", "Sınıfı", "4-A"),
        ("s", "Gelebileceği günler", [("Pazartesi", "X"), ("Salı", None), ("Çarşamba", "X"), ("Perşembe", None), ("Cuma", None)]),
        ("i", "Veli imzası", "M. Yıldız")],
        yonerge="Kermese yardıma gelebileceğiniz bütün günleri X ile işaretleyiniz.", renk="#C2185B", lw=300)
    kaydet(s, "P15")

def P16():  # kask boyu
    s = yeni()
    hk = 520
    kx = 270; bas_y = 960 - hk + hk * 0.13
    serit = f'<ellipse cx="{kx}" cy="{f(bas_y)}" rx="80" ry="20" fill="none" stroke="#F7C948" stroke-width="12"/>'
    s.ekle(panel(20, 20, 420, 960, "ap_salon", [kisi("baba_yan_duz", 90, 960, 660), kisi("kerem_on_duz", kx, 960, hk), serit], ax=0.3))
    s.ekle(etiket(20 + kx, 20 + bas_y - 80, "54 cm", 40, "#FFF3C4", "#C79A00"))
    b, _ = balon(40, 50, 370, "Baş çevren 54 santimetre.", 110, 230); s.ekle(b)
    formu_koy(s, 460, 920, "BİSİKLET TURU KATILIM FORMU", [
        ("m", "Adı Soyadı", "Kerem Aydın"), ("m", "Yaşı", "10"),
        ("p", "Kask boyunu baş çevrenize göre seçiniz:"),
        ("p", "S: 48–52 cm  ·  M: 53–56 cm  ·  L: 57–60 cm"),
        ("s", "Kask boyu", [("S", None), ("M", None), ("L", None)]),
        ("i", "Veli imzası", "M. Aydın")], renk="#43A047")
    kaydet(s, "P16")

def P17():  # iki form panoda
    s = Sahne(1400, 700, zemin="#FFFFFF")
    s.ekle(pano(40, 40, 1320, 620))
    ps, ph = paragraf(80, 64, "Yönerge: Şiirinizin adını tırnak içinde yazınız. Adınızın ve soyadınızın ilk harfi büyük olmalıdır. Formu imzalayınız.", 34, 1240)
    s.ekle(kutu(60, 52, 1280, ph + 26, "#FFF7DA", "#D9B84A", 2.5, 10), ps)
    for i, (sahip, siir, ad, imz) in enumerate([("Ece", "“Kar Tanesi”", "Ece Yıldız", "Ece"), ("Yusuf", "Sonbahar", "Yusuf çelik", "Yusuf")]):
        x = 70 + i * 650
        svg, h = form(x, 110 + ph + 40, 610, "ŞİİR YARIŞMASI FORMU", [("m", "Şiirin adı", siir), ("m", "Adı Soyadı", ad), ("i", "İmza", imz)],
                      renk="#7B4FA0", lw=220, boy=34, deger_boy=36)
        s.ekle(svg, raptiye(x + 305, 110 + ph + 54, "#F7C948"))
        s.ekle(etiket(x + 305, 110 + ph + 40 + h + 70, f"{sahip}'un formu" if sahip == "Yusuf" else f"{sahip}'nin formu", 36, "#FFFFFF"))
    kaydet(s, "P17")

def P18():  # duyuru afişi
    s = yeni()
    sv = [kisi("ayse_arka", 250, 1000, 470), kisi("yusuf_yan_duz", 520, 1000, 480, ayna=True)]
    s.ekle(panel(0, 0, 1400, 1000, "ap_sinif", sv, ax=0.5, kenar=False))
    a, ah = afis(620, 40, 740, "SATRANÇ TURNUVASI", [
        "Turnuva 21 Kasım Cumartesi günü spor salonunda yapılacaktır.",
        "Başvuru formunu en geç 13 Kasım Cuma günü sınıf öğretmeninize teslim ediniz.",
        "Formda velinizin imzası bulunmalıdır."])
    s.ekle(a)
    b, _ = balon(40, 330, 520, "Ben formu turnuva günü salonda görevliye veririm.", 520, ky(480, 1000)); s.ekle(b)
    kaydet(s, "P18")

def P19():  # servis durağı haritası
    s = yeni()
    mx, my, mw, mh = 20, 20, 700, 960
    o = [rect(mx, my, mw, mh, "#EAF3E2", rx=16, sw=3)]
    for yy in (200, 560, 860): o.append(rect(mx, my + yy - 30, mw, 60, "#C9CDD2", sw=0))
    for xx in (160, 500): o.append(rect(mx + xx - 30, my, 60, mh, "#C9CDD2", sw=0))
    o.append(f'<path d="M{mx+30},{my+200} H{mx+500} V{my+860} H{mx+mw-20}" fill="none" stroke="#E67E22" stroke-width="10" stroke-dasharray="26 16"/>')
    for (xx, yy) in [(80, 400), (330, 400), (80, 760), (330, 760)]: o.append(parca("mustakil_ev", mx + xx, my + yy, yukseklik=110))
    o.append(parca("mustakil_ev", mx + 610, my + 440, yukseklik=120))
    o.append(etiket(mx + 610, my + 300, "Yusuf'un evi", 30, "#FFF3C4", "#C79A00"))
    o.append(parca("okul", mx + 610, my + 820, yukseklik=130))
    o.append(etiket(mx + 610, my + 660, "Okul", 30, "#FFFFFF"))
    for n_, xx, yy in [(1, 90, 200), (2, 380, 200), (3, 500, 400), (4, 500, 720)]: o.append(numara(mx + xx, my + yy, n_, 34, "#E67E22"))
    o.append(etiket(mx + 290, my + 90, "Servis güzergâhı ve durakları", 32, "#FFFFFF", "#E67E22", "#B35C00"))
    s.ekle(*o)
    formu_koy(s, 745, 635, "SERVİS KAYIT FORMU", [
        ("m", "Adı Soyadı", "Yusuf Çelik"), ("m", "Sınıfı", "4-C"), ("m", "Durak no", "", {"soru": True})],
        yonerge="Haritaya bakarak evinize EN YAKIN durağın numarasını yazınız.", renk="#7B4FA0", lw=230, boy=34, deger_boy=36)
    kaydet(s, "P19")

def P20():  # grafik: gezi formlarındaki eksikler
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(14, 10), dpi=171)
    ad = ["İmza\nyok", "Tarih yanlış\nbiçimde", "Telefon\nyazılmamış", "Yazı\nokunaksız"]; v = [6, 3, 2, 1]
    b = ax.bar(ad, v, color=["#E9A400", "#4A7FC1", "#6BAA5A", "#D9574F"], edgecolor="#3A3A3A", linewidth=2.5, width=0.6)
    for r, x in zip(b, v): ax.text(r.get_x() + r.get_width() / 2, x + 0.12, str(x), ha="center", fontsize=30, fontweight="bold")
    ax.set_ylim(0, 7.2); ax.set_yticks(range(0, 8)); ax.tick_params(labelsize=26)
    ax.set_ylabel("Form sayısı", fontsize=30, fontweight="bold")
    ax.set_title("4-A sınıfında geri verilen gezi formları", fontsize=34, fontweight="bold", pad=20)
    ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="y", alpha=.3)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, f"{KOD}_P20.png"), facecolor="white"); plt.close(fig); print("✓ P20")

def P21():  # dilek-öneri: yanlış konu
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_okul_bahce", [kisi("ayse_on_gosteren", 230, 960, 490)], ax=0.4))
    b, _ = balon(30, 50, 400, "Bahçeye daha çok bank konulsun istiyorum.", 230, ky(490, 980)); s.ekle(b)
    formu_koy(s, 460, 920, "DİLEK VE ÖNERİ FORMU", [
        ("s", "Önerinin konusu", [("Kantin", "X"), ("Bahçe", None), ("Kütüphane", None), ("Sınıf", None)]),
        ("m", "Önerim", "Bahçeye bank konulsun."), ("m", "Adın (isteğe bağlı)", "Ayşe")],
        yonerge="Önce önerinizin konusunu işaretleyiniz, sonra önerinizi kısaca yazınız.", renk="#2E7D32", lw=300)
    kaydet(s, "P21")

def P22():  # kayıp eşya tarifi
    s = yeni()
    bul = [rect(30, 60, 360, 330, "#FFFFFF", rx=60, sw=3), circle(170, 420, 16, "#FFF", sw=3), circle(200, 455, 10, "#FFF", sw=3), canta(200, 230, 0.95)]
    s.ekle(panel(20, 20, 420, 960, "ap_okul_bahce", [kisi("ece_on_uzgun", 210, 960, 480)] + bul, ax=0.6))
    formu_koy(s, 460, 920, "KAYIP EŞYA BİLDİRİM FORMU", [
        ("m", "Adı Soyadı", "Ece Yıldız"), ("m", "Sınıfı", "4-A"), ("m", "Kaybolan eşya", "Sırt çantası"),
        ("m", "Kaybolduğu yer", "Okul bahçesi"),
        ("m", "Eşyanın tarifi (rengi, üzerindeki işaretler)", "Çantam kayboldu.")],
        yonerge="Eşyanızın bulunabilmesi için tarif bölümüne eşyanın rengini ve üzerindeki işaretleri yazınız.", renk="#C0392B", lw=330)
    kaydet(s, "P22")

def P23():  # müze: kişi sayısı
    s = Sahne(1400, 1100, zemin="#FFFFFF")
    ins = [kisi("baba_on_duz", 260, 500, 430), kisi("anne_on_duz", 430, 500, 410), kisi("dede_on_duz", 600, 500, 420),
           kisi("kerem_on_duz", 760, 500, 320), kisi("yusuf_on_duz", 900, 500, 330), parca("heykel", 1170, 500, yukseklik=380)]
    s.ekle(panel(20, 20, 1360, 500, "ap_sehir", ins, ax=0.5))
    s.ekle(etiket(1170, 80, "MÜZE GİRİŞİ", 36, "#FFF3C4", "#C79A00"))
    svg, h = form(20, 545, 1360, "MÜZE GRUP GİRİŞ FORMU", [
        ("m", "Yetişkin sayısı", "2"), ("m", "Öğrenci sayısı", "2"), ("m", "Formu dolduran", "Selma Aydın")],
        yonerge="Gruptaki kişi sayılarını yazınız. 18 yaşından küçükler öğrenci sayılır.", renk="#6D4C41", lw=380)
    s.ekle(svg); kaydet(s, "P23")

def P24():  # veli imzası yerine öğrenci adı
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_salon", [kisi("baba_yan_oturan", 110, 960, 540), parca("gazete", 170, 640, yukseklik=150), kisi("kerem_yan_duz", 330, 960, 450, ayna=True)], ax=0.3))
    b, _ = balon(40, 50, 370, "Baba, formu doldurdum, imzayı da attım!", 330, ky(450, 980)); s.ekle(b)
    formu_koy(s, 460, 920, "SATRANÇ KURSU KAYIT FORMU", [
        ("m", "Öğrencinin adı soyadı", "Kerem Aydın"), ("m", "Velinin adı soyadı", "Murat Aydın"),
        ("m", "Veli telefonu", "0542 610 33 08"), ("i", "Velinin imzası", "Kerem")],
        yonerge="Bu form veli izniyle geçerlidir. İmza bölümünü veliniz dolduracaktır.", renk="#455A64", lw=330)
    kaydet(s, "P24")

def P25():  # tercih sırası
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_sinif", [kisi("yusuf_on_gosteren", 220, 960, 500)], ax=0.2))
    b, _ = balon(30, 50, 400, "En çok robotik, sonra resim, en son da yüzme istiyorum.", 220, ky(500, 980)); s.ekle(b)
    formu_koy(s, 460, 920, "YAZ OKULU TERCİH FORMU", [
        ("m", "Adı Soyadı", "Yusuf Çelik"),
        ("s", "Atölyeler", [("Resim", "1"), ("Robotik", "2"), ("Yüzme", "3"), ("Satranç", None)])],
        yonerge="En çok istediğiniz atölyeden başlayarak kutulara 1, 2 ve 3 yazınız. Bir atölyeyi boş bırakınız.", renk="#00838F", lw=280)
    kaydet(s, "P25")

def P26():  # takvim + ödünç formu
    s = yeni()
    tk, th = takvim(30, 30, 600, "KASIM", 2026, 11, isaretli=(3,))
    s.ekle(tk)
    s.ekle(T(330, th + 80, "Kitabı aldığı gün işaretlidir.", 32, False, "#555", "middle"))
    hp = 960 - th - 90
    s.ekle(panel(30, th + 110, 600, hp, "ap_kutuphane", [kisi("ayse_yan_duz", 380, hp, hp * 0.74, ayna=True), kisi("ogrt_k_yan_duz", 170, hp, hp * 0.92)], ax=0.8))
    formu_koy(s, 660, 720, "KİTAP ÖDÜNÇ FORMU", [
        ("m", "Adı Soyadı", "Ayşe Demir"), ("m", "Kitabın adı", "Uçan Balon"), ("m", "Alış tarihi", "03.11.2026"),
        ("m", "Teslim tarihi", "", {"soru": True})],
        yonerge="Kitaplar en fazla 15 gün sonra geri getirilir. Teslim tarihine getirebileceğiniz EN GEÇ günü yazınız.", renk="#3B6EA8", lw=240, boy=34, deger_boy=36)
    kaydet(s, "P26")

def P27():  # numaralı bölümler: velinin dolduracağı bölüm
    s = yeni()
    s.ekle(panel(20, 20, 380, 960, "ap_salon", [kisi("anne_yan_duz", 130, 960, 600), kisi("ece_yan_duz", 300, 960, 440, ayna=True)], ax=0.6))
    b, _ = balon(30, 50, 350, "Anne, bir bölümü de sen dolduracaksın.", 300, ky(440, 980)); s.ekle(b)
    formu_koy(s, 420, 960, "DOĞA KAMPI BAŞVURU FORMU", [
        ("b", "1 · ÖĞRENCİ BİLGİLERİ"), ("m", "Adı Soyadı", "Ece Yıldız"),
        ("b", "2 · SAĞLIK BİLGİSİ"), ("m", "Alerjisi", "Yok"),
        ("b", "3 · VELİ ONAYI"), ("i", "Velinin imzası", None),
        ("b", "4 · OKUL TARAFINDAN DOLDURULACAKTIR"), ("m", "Kayıt no", "", {"dolgu": "#E6E8EB"})],
        renk="#2E7D32", lw=290, satir_h=70)
    kaydet(s, "P27")

def P28():  # aday formu: en az iki neden
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_sinif", [kisi("ece_yan_duz", 110, 960, 450), kisi("kerem_on_gosteren", 300, 960, 480)], ax=0.4))
    b, _ = balon(30, 50, 400, "Sınıf başkanlığına adayım! Formumu yazdım.", 300, ky(480, 980)); s.ekle(b)
    formu_koy(s, 460, 920, "SINIF BAŞKANLIĞI ADAY FORMU", [
        ("m", "Adı Soyadı", "Kerem Aydın"), ("m", "Sınıfı", "4-A"),
        ("m", "Aday olma nedenlerim", "Sınıfımıza yardım etmek istiyorum.", {"h": 180})],
        yonerge="Neden aday olduğunuzu açıklayan EN AZ İKİ neden yazınız.", renk="#C62828", lw=280)
    kaydet(s, "P28")

def P29():  # tarih kutuları: Ece ve Ayşe
    s = yeni()
    s.ekle(panel(20, 20, 1360, 440, "ap_sinif", [kisi("ogrt_k_yan_gosteren", 1150, 440, 400, ayna=True), kara_tahta(400, 60, 560, 220, ["6 Kasım 2026", "Cuma"], 50)], ax=0.5))
    x0 = 20; y0 = 490
    s.ekle(rect(x0, y0, 1360, 490, "#FFFFFF", rx=18, sw=4), rect(x0 + 2, y0 + 2, 1356, 76, "#7B4FA0", rx=16, sw=0),
           T(700, y0 + 54, "FORMDAKİ TARİH ALANI", 40, True, "#FFFFFF", "middle"))
    ps, ph = paragraf(x0 + 50, y0 + 100, "Bugünün tarihini yazınız. Her kutuya bir rakam yazınız.", 36, 1260)
    s.ekle(kutu(x0 + 30, y0 + 90, 1300, ph + 26, "#FFF7DA", "#D9B84A", 2.5, 10), ps)
    # tarih satırlarını elle çiz
    for i, (ad, hane) in enumerate([("Ece", list("06112026")), ("Ayşe", ["6", "", "11", "", "26", "", "", ""])]):
        yy = y0 + 200 + i * 130
        s.ekle(T(x0 + 60, yy + 50, f"{ad}:", 42, True))
        cx = x0 + 260; sz = 70
        for k in range(8):
            if k in (2, 4): s.ekle(T(cx + 6, yy + sz - 8, ".", 48, True)); cx += 26
            s.ekle(kutu(cx, yy, sz, sz, "#FFFFFF", "#555", 3, 4))
            if hane[k]: s.ekle(T(cx + sz / 2, yy + sz - 18, hane[k], 44 if len(hane[k]) == 1 else 36, renk=MAVI_EL, hiza="middle", italik=True))
            cx += sz + 6
        s.ekle(T(x0 + 1060, yy + 50, "gün . ay . yıl", 32, False, "#666"))
    kaydet(s, "P29")

def P30():  # abonelik: toplam tutar
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_sinif", [kisi("kerem_yan_duz", 200, 960, 470), parca("gazete", 330, 700, yukseklik=170)], ax=0.7))
    b, _ = balon(30, 50, 400, "Okul gazetesinin üç sayısını almak istiyorum.", 200, ky(470, 980)); s.ekle(b)
    formu_koy(s, 460, 920, "OKUL GAZETESİ ABONELİK FORMU", [
        ("m", "Adı Soyadı", "Kerem Aydın"), ("m", "Sınıfı", "4-A"),
        ("m", "İstenen sayı adedi", "3"), ("m", "Bir sayının fiyatı", "10 TL", {"renk": "#222"}), ("m", "Toplam tutar", "20 TL")],
        yonerge="İstediğiniz sayı adedini yazınız. Toplam tutarı, adet ile bir sayının fiyatını çarparak bulunuz.", renk="#5D4037", lw=330)
    kaydet(s, "P30")

def P31():  # kitap bağış: yazar mı resimleyen mi
    s = yeni()
    s.ekle(panel(20, 20, 520, 960, "ap_kutuphane", [kisi("yusuf_yan_duz", 105, 960, 450)], ax=0.3))
    s.ekle(f'<g transform="rotate(-3,380,520)">' + kitap_kapak(210, 330, 300, 440, "Küçük Kaplumbağa", "Nermin Ak", "Ali Öz") + "</g>")
    formu_koy(s, 560, 820, "KİTAP BAĞIŞ FORMU", [
        ("m", "Bağışlayan", "Yusuf Çelik"), ("m", "Kitabın adı", "Küçük Kaplumbağa"), ("m", "Kitabın yazarı", "", {"soru": True}),
        ("s", "Kitabın durumu", [("Yeni", None), ("Temiz", "X"), ("Yıpranmış", None)])],
        yonerge="Kitabın adını ve yazarını kapaktan bakarak yazınız.", renk="#3E8E7E", lw=270)
    kaydet(s, "P31")

# ---------------- OYSS görselleri ----------------
def P32():  # öğrenci kartı + soru işaretli form
    s = yeni()
    x, y, w, h = 30, 120, 520, 600
    kart = rect(x, y, w, h, "#E8F1FB", rx=22, sw=4) + rect(x, y, w, 90, "#3B6EA8", rx=22, sw=0) + rect(x, y + 60, w, 30, "#3B6EA8", sw=0)
    kart += T(x + w / 2, y + 60, "ÖĞRENCİ KARTI", 40, True, "#FFFFFF", "middle")
    kart += rect(x + 30, y + 120, 170, 200, "#FFFFFF", rx=8, sw=3) + parca("ece_on_duz", x + 115, y + 470, yukseklik=520)
    kart = kart  # fotoğraf kırpma
    s.ekle(kart.replace(parca("ece_on_duz", x + 115, y + 470, yukseklik=520), ""))
    s.ekle(panel(x + 32, y + 122, 166, 196, None, [parca("ece_on_duz", 83, 540, yukseklik=530)], kenar=False))
    s.ekle(T(x + 220, y + 160, "Atatürk İlkokulu", 32, True, "#3B6EA8"))
    for i, (a, d) in enumerate([("Adı Soyadı:", "Ece Yıldız"), ("Sınıfı:", "4-A"), ("Numarası:", "127")]):
        s.ekle(T(x + 30, y + 380 + i * 54, a, 32, True), T(x + 250, y + 380 + i * 54, d, 32))
    s.ekle(T(x + 30, y + 542, "Doğum tarihi:", 32, True), T(x + 30, y + 590, "12 Mayıs 2016", 32))
    formu_koy(s, 580, 800, "KÜTÜPHANE ÜYELİK FORMU", [
        ("m", "Adı Soyadı", "Ece Yıldız"), ("m", "Sınıfı", "", {"soru": True}), ("m", "Okul numarası", "", {"soru": True}),
        ("m", "Doğum tarihi (gg.aa.yyyy)", "", {"soru": True}), ("i", "Öğrenci imzası", "Ece")],
        yonerge="Bilgilerinizi öğrenci kartınıza bakarak yazınız. Tarihi gg.aa.yyyy biçiminde yazınız.", renk="#3B6EA8", lw=280, boy=34, deger_boy=36)
    kaydet(s, "P32")

def P33():  # bilim şenliği: 3 hata
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_lab", [kisi("bilimci_yan_duz", 110, 960, 610), kisi("ayse_yan_duz", 310, 960, 470, ayna=True)], ax=0.5))
    formu_koy(s, 460, 920, "BİLİM ŞENLİĞİ BAŞVURU FORMU", [
        ("m", "ADI SOYADI", "AYŞE DEMİR"), ("m", "OKULU", "ATATÜRK İLKOKULU"), ("m", "PROJENİN ADI", "su döngüsü"),
        ("m", "DOĞUM TARİHİ", "2016/04/23"), ("i", "VELİ İMZASI", None)],
        yonerge="Formu BÜYÜK HARFLERLE doldurunuz. Tarihi gg.aa.yyyy biçiminde yazınız. Veli imzası zorunludur.", renk="#6A1B9A", lw=310)
    kaydet(s, "P33")

def P34():  # gezi tercih sıralaması
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_sinif", [kisi("kerem_on_gosteren", 220, 960, 490)], ax=0.6))
    b, _ = balon(30, 40, 400, "En çok müzeye, sonra planetaryuma gitmek istiyorum. Üçüncü sırada orman olsun.", 220, ky(490, 980)); s.ekle(b)
    formu_koy(s, 460, 920, "SINIF GEZİSİ TERCİH ANKETİ", [
        ("m", "Adı Soyadı", "Kerem Aydın"),
        ("s", "Gezi yerleri", [("Müze", "1"), ("Hayvanat bahçesi", "1"), ("Planetaryum", "3"), ("Orman", "2")])],
        yonerge="Gitmek istediğiniz üç yeri 1, 2 ve 3 diye sıralayınız. Her numarayı yalnızca bir kez kullanınız.", renk="#00838F", lw=250)
    kaydet(s, "P34")

def P35():  # bilgisayarda form: iki uyarı
    s = yeni()
    s.ekle(panel(20, 20, 360, 960, "ap_yatak_oda", [kisi("yusuf_on_duz", 180, 960, 470)], ax=0.3))
    x0, y0, w0, h0 = 430, 90, 940, 640
    s.ekle(monitor(x0, y0, w0, h0))
    svg, h = form(x0 + 16, y0 + 14, w0 - 32, "ÇOCUK KÜTÜPHANESİ ÇEVRİM İÇİ KAYIT", [
        ("m", "Adı Soyadı *", "Yusuf Çelik"),
        ("m", "Doğum tarihi *", "2016/5/12", {"dolgu": "#FDECEC", "kirmizi_not": "⚠ gg.aa.yyyy biçiminde yazınız."}),
        ("m", "Veli adı soyadı *", "", {"dolgu": "#FDECEC", "kirmizi_not": "⚠ Bu alan zorunludur."}),
        ("m", "E-posta", "")], ust_not="* işaretli alanlar zorunludur.", renk="#1565C0", lw=300, boy=34, deger_boy=36, satir_h=68)
    s.ekle(svg, dugme(x0 + w0 - 260, y0 + h0 - 90, 220, 66, "KAYDOL"))
    kaydet(s, "P35")

def P36():  # annenin notu + eksik izin formu
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_mutfak", [kisi("kerem_yan_duz", 220, 960, 460)], ax=0.5))
    n, nh = yapiskan(40, 60, 380, "Kerem, formu doldurdum. Telefonumu yazmayı unuttum: 0532 640 15 15. İmzayı akşam atacağım. — Annen", 32, aci=-3)
    s.ekle(n)
    formu_koy(s, 460, 920, "PLANETARYUM GEZİSİ İZİN FORMU", [
        ("m", "Öğrencinin adı", "Kerem Aydın"), ("s", "Velinin kararı", [("İzin veriyorum", "X"), ("İzin vermiyorum", None)]),
        ("m", "Velinin adı soyadı", "Selma Aydın"), ("m", "Veli telefonu", ""), ("i", "Velinin imzası", None)],
        yonerge="Bütün alanlar veli tarafından doldurulmalı ve imzalanmalıdır.", renk="#C0582B", lw=300)
    kaydet(s, "P36")

def P37():  # zarf adresi + kargo alıcı bölümü
    s = yeni()
    s.ekle(panel(20, 20, 560, 960, "ap_salon", [kisi("yusuf_yan_duz", 120, 960, 450)], ax=0.4))
    s.ekle(f'<g transform="rotate(-3,300,400)">' + zarf(60, 120, 500, 330) + "</g>")
    s.ekle(f'<g transform="rotate(-3,300,400)">' + T(110, 300, "Fatma Çelik", 34, True, MAVI_EL, italik=True) + T(110, 342, "Çiçek Mah. Nar Sok. No: 8", 30, False, MAVI_EL, italik=True) +
           T(110, 382, "Merzifon / AMASYA", 30, False, MAVI_EL, italik=True) + T(110, 422, "Tel: 0358 513 22 40", 30, False, MAVI_EL, italik=True) + "</g>")
    s.ekle(etiket(300, 520, "Ninesinin mektubu", 32, "#FFF3C4", "#C79A00"))
    formu_koy(s, 600, 780, "KARGO GÖNDERİ FORMU", [
        ("b", "GÖNDEREN"), ("m", "Adı Soyadı", "Yusuf Çelik"), ("m", "Adresi", "Lale Sok. No: 3 Bursa"),
        ("b", "ALICI"), ("m", "Adı Soyadı", "", {"soru": True}), ("m", "Adresi", "", {"soru": True}), ("m", "Telefonu", "", {"soru": True})],
        renk="#6D4C41", lw=220, boy=34, deger_boy=34)
    kaydet(s, "P37")

def P38():  # sağlık: alerji açıklaması ve ilaç alanı boş
    s = yeni()
    s.ekle(panel(20, 20, 420, 960, "ap_hastane", [kisi("doktor_on_duz", 120, 960, 600), kisi("ayse_on_duz", 320, 960, 460)], ax=0.4))
    n, nh = yapiskan(40, 60, 380, "Doktor notu: Ayşe'nin çileğe ve kedi tüyüne alerjisi var. Düzenli kullandığı ilaç yok.", 32, "#E3F2FD", aci=-2)
    s.ekle(n)
    formu_koy(s, 460, 920, "OKUL SAĞLIK BİLGİ FORMU", [
        ("m", "Adı Soyadı", "Ayşe Demir"),
        ("s", "Alerjisi var mı?", [("Evet", "X"), ("Hayır", None)]),
        ("m", "Evet ise nelere?", ""),
        ("m", "Kullandığı ilaç", "")],
        yonerge="Alerjisi olanlar nelere alerjisi olduğunu yazmalıdır. İlaç kullanmıyorsanız “yok” yazınız. Boş alan bırakmayınız.", renk="#00897B", lw=300)
    kaydet(s, "P38")

def P39():  # resim yarışması afişi + form
    s = yeni()
    a, ah = afis(30, 30, 640, "RESİM YARIŞMASI", [
        "Konu: Doğa ve Biz", "Resimler 35 x 50 cm kâğıda yapılmalıdır.",
        "Başvuru formu resmin arkasına yapıştırılmalıdır.", "Son teslim: 4 Aralık Cuma, okul müdürlüğü"], renk="#2E7D32")
    s.ekle(a)
    s.ekle(panel(30, ah + 60, 640, 940 - ah - 30, "ap_sinif", [kisi("yusuf_yan_oturan", 200, 940 - ah - 30, 360), parca("tuval_sovale", 430, 940 - ah - 30, yukseklik=380)], ax=0.4))
    formu_koy(s, 700, 680, "YARIŞMA BAŞVURU FORMU", [
        ("m", "Adı Soyadı", "Yusuf Çelik"), ("m", "Sınıfı", "4-C"), ("m", "Resmin adı", "Uzay Yolculuğu"),
        ("m", "Teslim tarihi", "07.12.2026"), ("i", "Veli imzası", "A. Çelik")], renk="#2E7D32", lw=230, boy=34, deger_boy=34)
    kaydet(s, "P39")

def P40():  # turnuva kategorisi: iki form
    s = yeni()
    ps, ph = paragraf(60, 40, "Yönerge: Doğum yılınızı yazınız. 2016 ve sonrasında doğanlar “Küçükler”, 2015 ve öncesinde doğanlar “Büyükler” kategorisini işaretlemelidir.", 34, 1280)
    s.ekle(kutu(40, 26, 1320, ph + 30, "#FFF7DA", "#D9B84A", 2.5, 10), ps)
    for i, (ad, yil, kat, imz) in enumerate([("Ayşe Demir", "2016", "Küçükler", "Ayşe"), ("Yusuf Çelik", "2015", "Küçükler", "Yusuf")]):
        x = 40 + i * 670
        svg, h = form(x, ph + 80, 650, "SATRANÇ TURNUVASI FORMU", [
            ("m", "Adı Soyadı", ad), ("m", "Doğum yılı", yil),
            ("s", "Kategori", [("Küçükler", "X" if kat == "Küçükler" else None), ("Büyükler", "X" if kat == "Büyükler" else None)]),
            ("i", "İmza", imz)], renk="#455A64", lw=210, boy=34, deger_boy=36)
        s.ekle(svg)
        s.ekle(kisi("ayse_on_duz" if i == 0 else "yusuf_on_duz", x + 325, 995, 1000 - (ph + 80 + h) - 30))
    kaydet(s, "P40")

def P41():  # yatay grafik: kulüp formlarındaki hatalar
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(14, 10), dpi=171)
    ad = ["İmza atılmamış", "Yazı okunaksız", "Sınıf yazılmamış", "Birden çok kulüp\nişaretlenmiş"]; v = [2, 3, 4, 7]
    b = ax.barh(ad, v, color=["#6BAA5A", "#4A7FC1", "#E9A400", "#D9574F"], edgecolor="#3A3A3A", linewidth=2.5, height=0.6)
    for r, x in zip(b, v): ax.text(x + 0.12, r.get_y() + r.get_height() / 2, str(x), va="center", fontsize=30, fontweight="bold")
    ax.set_xlim(0, 8.2); ax.set_xticks(range(0, 9)); ax.tick_params(labelsize=26)
    ax.set_xlabel("Form sayısı", fontsize=30, fontweight="bold")
    fig.suptitle("Kulüp seçim formlarında görülen hatalar", fontsize=34, fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="x", alpha=.3)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, f"{KOD}_P41.png"), facecolor="white"); plt.close(fig); print("✓ P41")

if __name__ == "__main__":
    adlar = sys.argv[1:] or sorted(k for k in list(globals()) if k.startswith("P") and k[1:].isdigit())
    for a in adlar: globals()[a]()
