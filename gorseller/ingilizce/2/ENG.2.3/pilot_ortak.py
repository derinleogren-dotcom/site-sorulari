"""ENG.2.3 pilot görselleri için ortak yardımcılar (karma yol: kütüphane parçası + kodla yazı).
Bütün yazılar görselin içine DejaVu Sans ile kodla yazılır (boş balon/boş etiket yok)."""
import sys, os, math, io, base64
sys.path.insert(0, "/mnt/project-files/vektor_cizim")
from vektorkit import Sahne, P
from vektorkit.kutuphane import parca, dizin, KUT
from vektorkit.core import rect, circle, ellipse, path, line, poly, f, kontur
from vektorkit.parcalar import kirp, cerceve
from PIL import ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
D = dizin()
FONT = "DejaVu Sans"
_TTF = {False: "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", True: "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"}
_fc = {}
YAZI = "#26292E"

def oran(ad): return D[ad]["w"] / D[ad]["h"]
def esc(s): return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def genislik(s, boy, kalin=False):
    k = (kalin, int(boy))
    if k not in _fc: _fc[k] = ImageFont.truetype(_TTF[kalin], int(boy))
    return _fc[k].getlength(str(s))

def yazi(x, y, s, boy=44, renk=None, kalin=False, hiza="middle", italik=False, beyaz_kenar=False):
    ek = ' font-style="italic"' if italik else ""
    t = (f'<text x="{f(x)}" y="{f(y)}" font-family="{FONT}" font-size="{f(boy)}" font-weight="{"bold" if kalin else "normal"}"'
         f' fill="{renk or YAZI}" text-anchor="{hiza}"{ek}>{esc(s)}</text>')
    if beyaz_kenar:
        t = (f'<text x="{f(x)}" y="{f(y)}" font-family="{FONT}" font-size="{f(boy)}" font-weight="{"bold" if kalin else "normal"}"'
             f' fill="none" stroke="#FFFFFF" stroke-width="{f(boy*0.22)}" stroke-linejoin="round" text-anchor="{hiza}"{ek}>{esc(s)}</text>') + t
    return t

def sar(metin, boy, maxw, kalin=False):
    """Metni maxw genişliğe sarar; '\n' zorunlu satır sonu."""
    out = []
    for par in str(metin).split("\n"):
        cur = ""
        for w in par.split(" "):
            t = (cur + " " + w).strip()
            if genislik(t, boy, kalin) <= maxw or not cur: cur = t
            else: out.append(cur); cur = w
        out.append(cur)
    return out

def satirlar(x, y, lines, boy, renk=None, kalin=False, hiza="middle", ara=1.22):
    return "".join(yazi(x, y + i * boy * ara, l, boy, renk, kalin, hiza) for i, l in enumerate(lines))

def balon(x, y, metin, boy=42, maxw=520, kuyruk=None, dolgu="#FFFFFF", kalin=False, pad=24, min_w=0, kenar=None, hiza="middle"):
    """Yazılı konuşma balonu. (x,y) sol üst. kuyruk=(tx,ty) kuyruk ucu. Döner (svg, w, h)."""
    lines = sar(metin, boy, maxw - 2 * pad, kalin)
    w = max(min_w, max(genislik(l, boy, kalin) for l in lines) + 2 * pad)
    h = len(lines) * boy * 1.22 + 2 * pad - boy * 0.22
    st = f'stroke="{kenar or P["kontur"]}" stroke-width="3.5" stroke-linejoin="round"'
    o = f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(min(34, h/2.6))}" fill="{dolgu}" {st}/>'
    if kuyruk:
        tx, ty = kuyruk
        if ty > y + h or ty < y:
            taban = y + h if ty > y + h else y
            cx = min(max(tx, x + 46), x + w - 46)
            cx = (cx + min(max(x + w * 0.3, cx - 60), x + w - 46)) / 2 if False else cx
            o += f'<polygon points="{f(cx-20)},{f(taban)} {f(cx+20)},{f(taban)} {f(tx)},{f(ty)}" fill="{dolgu}" {st}/>'
            o += f'<rect x="{f(cx-18)}" y="{f(taban-4 if taban==y+h else taban-2)}" width="36" height="7" fill="{dolgu}"/>'
        else:
            kenar_x = x if tx < x else x + w
            cy = min(max(ty, y + 30), y + h - 30)
            o += f'<polygon points="{f(kenar_x)},{f(cy-18)} {f(kenar_x)},{f(cy+18)} {f(tx)},{f(ty)}" fill="{dolgu}" {st}/>'
            o += f'<rect x="{f(kenar_x-4 if tx > x else kenar_x-3)}" y="{f(cy-16)}" width="7" height="32" fill="{dolgu}"/>'
    if hiza == "middle": tx0 = x + w / 2
    else: tx0 = x + pad
    o += satirlar(tx0, y + pad + boy * 0.8, lines, boy, kalin=kalin, hiza=hiza)
    return o, w, h

def soru_balonu(x, y, w=200, h=110, kuyruk=None, boy=64):
    """Yalnız soru 'balona ne yazılmalı' diyorsa: soru işaretli balon."""
    o, _, _ = balon(x, y, "?", boy=boy, min_w=w, kuyruk=kuyruk, dolgu="#FFF4C2", kalin=True, pad=(h - boy) / 2 + 6)
    return o

def etiket(x, y, s, boy=40, dolgu="#FFFFFF", renk=None, kalin=True, pad=14, rx=12, kenar=None, sw=3):
    """Ortası (x,y) olan yazılı etiket kutusu."""
    w = genislik(s, boy, kalin) + 2 * pad; h = boy * 1.35 + pad
    o = f'<rect x="{f(x-w/2)}" y="{f(y-h/2)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{dolgu}" stroke="{kenar or P["kontur"]}" stroke-width="{sw}"/>'
    return o + yazi(x, y + boy * 0.36, s, boy, renk, kalin)

def kisi(ad, x, y, h, ayna=False):
    return parca(ad, x, y, yukseklik=h, ayna=ayna)

def bas_konum(ad, x, y, h):
    """Kişinin ağız hizası (balon kuyruğu için)."""
    cocuk = ad.split("_")[0] in ("ece", "kerem", "ayse", "yusuf")
    return x, y - h * (0.80 if cocuk else 0.86)

_n = [0]
def yuz(ad, cx, cy, r, dolgu=None):
    """Daire içinde kişinin yüzü (ön poz kırpılır)."""
    _n[0] += 1
    cocuk = ad.split("_")[0] in ("ece", "kerem", "ayse", "yusuf")
    poz = ad if "_" in ad and not ad.startswith(("ogrt", "doktor", "esnaf", "hizmetli")) or ad.count("_") > 1 else ad + "_on_duz"
    if ad in ("ece", "kerem", "ayse", "yusuf", "ogrt_k", "ogrt_e", "doktor", "esnaf", "hizmetli", "anne", "baba", "nine", "dede"): poz = ad + "_on_duz"
    H = r / (0.135 if cocuk else 0.085)
    yuz_y = 0.185 if cocuk else 0.125
    g = parca(poz, cx, cy - yuz_y * H + H, yukseklik=H)
    cid = f"yz{_n[0]}"
    return (f'<clipPath id="{cid}"><circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}"/></clipPath>'
            + circle(cx, cy, r, dolgu or P["acik_sari"], sw=0) + f'<g clip-path="url(#{cid})">{g}</g>' + circle(cx, cy, r, "none", sw=3.5))

def arka(s, ad, W, H, dx=0, olcek=1.0):
    """Arka plan levhasını tuvale yay (kırp)."""
    sc = max(W / D[ad]["w"], H / D[ad]["h"]) * olcek
    s.ekle(parca(ad, W / 2 + dx, H, genislik=D[ad]["w"] * sc))

def panel(s, x, y, w, h, ic, ap=None, kenar=None, ap_dx=0, ap_olcek=1.0):
    _n[0] += 1
    g = []
    if ap:
        sc = max(w / D[ap]["w"], h / D[ap]["h"]) * ap_olcek
        g.append(parca(ap, w / 2 + ap_dx, h, genislik=D[ap]["w"] * sc))
    g += ic
    icx = f'<g transform="translate({f(x)},{f(y)})">' + "\n".join(g) + "</g>"
    s.ekle(kirp(f"pn{_n[0]}", x, y, w, h, icx), rect(x, y, w, h, "none", rx=0, sw=3.5))

def numara(x, y, n, r=30, dolgu=None, boy=38):
    return circle(x, y, r, dolgu or P["beyaz"], sw=3.5) + yazi(x, y + boy * 0.36, str(n), boy, kalin=True)

def pasta(cx, yb, w, n, renk="#F6B7C8", krem="#FFFFFF", mum_renk=None):
    """Kodla pasta: n mum (sayılabilir), taban ortası (cx, yb)."""
    h1, h2 = w * 0.32, w * 0.26
    o = ellipse(cx, yb, w * 0.62, w * 0.07, "#E9EEF2", sw=3)
    o += rect(cx - w / 2, yb - h1, w, h1, renk, rx=10, sw=3)
    o += path(f"M{f(cx-w/2)},{f(yb-h1+14)} " + " ".join(f"Q{f(cx-w/2+w*(i+0.5)/8)},{f(yb-h1+40)} {f(cx-w/2+w*(i+1)/8)},{f(yb-h1+14)}" for i in range(8)), "none", sw=3).replace(f'stroke="{P["kontur"]}"', f'stroke="{krem}"')
    w2 = w * 0.74
    o += rect(cx - w2 / 2, yb - h1 - h2, w2, h2, "#FCE3EA", rx=10, sw=3)
    renkler = mum_renk or [P["mavi"], P["sari"], P["yesil"], P["mor"], P["turuncu"]]
    adim = min(w2 * 0.9 / max(n, 1), w * 0.11)
    x0 = cx - adim * (n - 1) / 2; top = yb - h1 - h2
    mh = w * 0.18
    for i in range(n):
        mx = x0 + i * adim
        o += rect(mx - w * 0.018, top - mh, w * 0.036, mh, renkler[i % len(renkler)], rx=3, sw=2)
        o += path(f"M{f(mx)},{f(top-mh-w*0.075)} Q{f(mx+w*0.03)},{f(top-mh-w*0.02)} {f(mx)},{f(top-mh-2)} Q{f(mx-w*0.03)},{f(top-mh-w*0.02)} {f(mx)},{f(top-mh-w*0.075)} Z", P["sari"], sw=2)
    return o

def turk_bayragi(x, y, w, direk=False):
    h = w * 2 / 3; G = h; cy = y + h / 2; K_ = "#E30A17"
    cx1, r1, cx2, r2 = x + 0.5 * G, 0.25 * G, x + 0.5625 * G, 0.2 * G
    sx, sr = x + 0.7292 * G, 0.125 * G
    yildiz = " ".join(f"{f(sx + rr * math.cos(math.radians(180 + i * 36)))},{f(cy + rr * math.sin(math.radians(180 + i * 36)))}"
                      for i, rr in ((i, sr if i % 2 == 0 else sr * 0.382) for i in range(10)))
    o = ""
    if direk: o += rect(x - 14, y - 10, 12, h * 3.2, P["gri"], rx=4, sw=2)
    o += rect(x, y, w, h, K_, sw=2.5)
    o += f'<circle cx="{f(cx1)}" cy="{f(cy)}" r="{f(r1)}" fill="#FFFFFF"/><circle cx="{f(cx2)}" cy="{f(cy)}" r="{f(r2)}" fill="{K_}"/>'
    return o + f'<polygon points="{yildiz}" fill="#FFFFFF"/>'

def flama_dizisi(x1, y1, x2, y2, n=10, renkler=None, sarkma=40):
    renkler = renkler or [P["kirmizi"], P["sari"], P["mavi"], P["yesil"], P["turuncu"], P["mor"]]
    o = path(f"M{f(x1)},{f(y1)} Q{f((x1+x2)/2)},{f((y1+y2)/2+sarkma*2)} {f(x2)},{f(y2)}", "none", sw=3)
    for i in range(n):
        t = (i + 0.5) / n
        bx = (1 - t) ** 2 * x1 + 2 * (1 - t) * t * (x1 + x2) / 2 + t * t * x2
        by = (1 - t) ** 2 * y1 + 2 * (1 - t) * t * ((y1 + y2) / 2 + sarkma * 2) + t * t * y2
        a = (x2 - x1) / n * 0.4
        o += poly([(bx - a, by), (bx + a, by), (bx, by + a * 1.6)], renkler[i % len(renkler)], sw=2)
    return o

def kirmizi_bayrak_dizisi(x1, y1, x2, y2, n=8):
    o = path(f"M{f(x1)},{f(y1)} Q{f((x1+x2)/2)},{f((y1+y2)/2+60)} {f(x2)},{f(y2)}", "none", sw=3)
    for i in range(n):
        t = (i + 0.5) / n
        bx = (1 - t) ** 2 * x1 + 2 * (1 - t) * t * (x1 + x2) / 2 + t * t * x2
        by = (1 - t) ** 2 * y1 + 2 * (1 - t) * t * ((y1 + y2) / 2 + 60) + t * t * y2
        w = (x2 - x1) / n * 0.7
        o += turk_bayragi(bx - w / 2, by, w)
    return o

def takvim(x, y, w, ay, gun_say, ilk_gun, isaret=None, baslik_renk=None, boy=None, yil=None):
    """Ay sayfası. ilk_gun: 0=Mon. isaret: {gun: (dolgu, svg_fonk(cx,cy,r) ya da None, alt_yazi)}."""
    isaret = isaret or {}
    cw = w / 7; satir = math.ceil((ilk_gun + gun_say) / 7); ch = cw * 0.78
    bh = cw * 0.95; gh = cw * 0.5
    H = bh + gh + satir * ch
    boy = boy or cw * 0.36
    o = rect(x, y, w, H, P["beyaz"], rx=12, sw=3.5)
    o += rect(x, y, w, bh, baslik_renk or P["kirmizi"], rx=12, sw=3.5) + rect(x + 2, y + bh - 14, w - 4, 14, baslik_renk or P["kirmizi"], sw=0)
    o += yazi(x + w / 2, y + bh * 0.66, ay.upper() + (f" {yil}" if yil else ""), cw * 0.48, "#FFFFFF", True)
    for i, g in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]):
        o += yazi(x + cw * (i + 0.5), y + bh + gh * 0.7, g, cw * 0.27, P["koyu_gri"], True)
    for d in range(1, gun_say + 1):
        k = ilk_gun + d - 1; r_, c_ = divmod(k, 7)
        cx = x + c_ * cw; cy = y + bh + gh + r_ * ch
        if d in isaret:
            dl, fn, alt = isaret[d]
            o += rect(cx + 4, cy + 4, cw - 8, ch - 8, dl, rx=8, sw=2.5)
            if fn: o += fn(cx + cw * 0.68, cy + ch * 0.58, ch * 0.3)
            o += yazi(cx + cw * 0.08, cy + boy * 1.0, str(d), boy * 0.9, kalin=True, hiza="start")
        else:
            o += yazi(cx + cw * 0.08, cy + boy * 1.0, str(d), boy * 0.9, P["koyu_gri"], hiza="start")
    for r_ in range(satir + 1):
        o += line(x, y + bh + gh + r_ * ch, x + w, y + bh + gh + r_ * ch, sw=1.5, color=P["gri"])
    return o, H

def ikon_pasta(cx, cy, r): return pasta(cx, cy + r * 0.85, r * 1.6, 3)
def ikon_bayrak(cx, cy, r): return turk_bayragi(cx - r, cy - r * 0.66, r * 2)
def ikon_canta(cx, cy, r): return parca("okul_cantasi", cx, cy, yukseklik=r * 2, capa="merkez")
def ikon_top(cx, cy, r): return parca("futbol_topu", cx, cy, yukseklik=r * 1.8, capa="merkez")
def ikon_otobus(cx, cy, r): return parca("okul_servisi", cx, cy, genislik=r * 2.4, capa="merkez")

def tablo(x, y, sutun_w, satir_h, baslik, satirlar_, bas_dolgu=None, boy=38, bas_boy=None, zebra=True, bas_h=None):
    """Yazılı tablo; hücre str ya da callable(cx,cy,w,h)->svg."""
    bas_h = bas_h or satir_h * 0.85
    o = ""; xx = x
    for j, (wj, b) in enumerate(zip(sutun_w, baslik)):
        o += rect(xx, y, wj, bas_h, bas_dolgu or P["lacivert"], sw=3)
        o += yazi(xx + wj / 2, y + bas_h / 2 + (bas_boy or boy) * 0.36, b, bas_boy or boy, "#FFFFFF", True)
        xx += wj
    for i, row in enumerate(satirlar_):
        yy = y + bas_h + i * satir_h; xx = x
        for j, (wj, c) in enumerate(zip(sutun_w, row)):
            o += rect(xx, yy, wj, satir_h, ("#F3F6FA" if i % 2 else "#FFFFFF") if zebra else "#FFFFFF", sw=3)
            if callable(c): o += c(xx, yy, wj, satir_h)
            elif c is not None: o += yazi(xx + wj / 2, yy + satir_h / 2 + boy * 0.36, c, boy, kalin=(j == 0))
            xx += wj
    return o, bas_h + len(satirlar_) * satir_h

def telefon(x, y, w, h, baslik, mesajlar, boy=34, avatar=None):
    """Telefon ve mesajlaşma ekranı. mesajlar: [(sag_mi, metin)]; metin '?' ise soru balonu."""
    o = rect(x, y, w, h, "#2F3640", rx=44, sw=3.5) + rect(x + 18, y + 60, w - 36, h - 110, "#EEF3F7", rx=10, sw=0)
    o += rect(x + w / 2 - 60, y + 24, 120, 14, "#555E6A", rx=7, sw=0)
    o += rect(x + 18, y + 60, w - 36, 86, "#4A7FC1", rx=10, sw=0)
    ax = x + 70
    if avatar: o += yuz(avatar, ax, y + 103, 32, P["acik_sari"])
    o += yazi(x + 120, y + 116, baslik, boy * 1.05, "#FFFFFF", True, hiza="start")
    yy = y + 170
    for sag, m in mesajlar:
        maxw = (w - 36) * 0.78
        if m == "?":
            bw, bh = 140, boy * 1.9
            bx = x + w - 36 - bw if sag else x + 36
            o += rect(bx, yy, bw, bh, "#FFF4C2", rx=18, sw=3) + yazi(bx + bw / 2, yy + bh * 0.7, "?", boy * 1.4, kalin=True)
            yy += bh + 18; continue
        lines = sar(m, boy, maxw - 36)
        bw = max(genislik(l, boy) for l in lines) + 36; bh = len(lines) * boy * 1.22 + 26
        bx = x + w - 36 - bw if sag else x + 36
        o += rect(bx, yy, bw, bh, "#CDEFC4" if sag else "#FFFFFF", rx=18, sw=2.5)
        o += satirlar(bx + 18, yy + 13 + boy * 0.85, lines, boy, hiza="start")
        yy += bh + 18
    return o

def ok(x1, y1, x2, y2, renk=None, k=7, uc=26, kesik=False):
    r = renk or P["koyu_gri"]
    a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - uc * math.cos(a), y2 - uc * math.sin(a)
    p1 = (bx + uc * 0.55 * math.sin(a), by - uc * 0.55 * math.cos(a))
    p2 = (bx - uc * 0.55 * math.sin(a), by + uc * 0.55 * math.cos(a))
    da = ' stroke-dasharray="18 12"' if kesik else ""
    return (f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(bx)}" y2="{f(by)}" stroke="{r}" stroke-width="{k}" stroke-linecap="round"{da}/>'
            f'<polygon points="{f(x2)},{f(y2)} {f(p1[0])},{f(p1[1])} {f(p2[0])},{f(p2[1])}" fill="{r}"/>')

def saat(cx, cy, r, saat_, dakika=0):
    o = circle(cx, cy, r, P["beyaz"], sw=4)
    for i in range(12):
        a = math.radians(i * 30 - 90)
        o += line(cx + r * 0.82 * math.cos(a), cy + r * 0.82 * math.sin(a), cx + r * 0.94 * math.cos(a), cy + r * 0.94 * math.sin(a), sw=4)
    for i, n in ((0, "12"), (3, "3"), (6, "6"), (9, "9")):
        a = math.radians(i * 30 - 90)
        o += yazi(cx + r * 0.64 * math.cos(a), cy + r * 0.64 * math.sin(a) + r * 0.1, n, r * 0.28, kalin=True)
    am = math.radians(dakika * 6 - 90); ah = math.radians((saat_ % 12 + dakika / 60) * 30 - 90)
    o += line(cx, cy, cx + r * 0.5 * math.cos(ah), cy + r * 0.5 * math.sin(ah), sw=r * 0.09)
    o += line(cx, cy, cx + r * 0.76 * math.cos(am), cy + r * 0.76 * math.sin(am), sw=r * 0.06)
    return o + circle(cx, cy, r * 0.06, P["kontur"], sw=0)

def gunes(cx, cy, r, renk=None):
    o = ""
    for i in range(12):
        a = math.radians(i * 30)
        o += line(cx + r * 1.25 * math.cos(a), cy + r * 1.25 * math.sin(a), cx + r * 1.6 * math.cos(a), cy + r * 1.6 * math.sin(a), sw=6, color=renk or P["turuncu"])
    return o + circle(cx, cy, r, renk or P["sari"], sw=3)
def ay_hilal(cx, cy, r):
    return path(f"M{f(cx)},{f(cy-r)} A{f(r)},{f(r)} 0 1,0 {f(cx)},{f(cy+r)} A{f(r*0.75)},{f(r)} 0 1,1 {f(cx)},{f(cy-r)} Z", "#FBE38E", sw=3)
def yildiz(cx, cy, r, renk="#FBE38E"):
    pts = [(cx + (r if i % 2 == 0 else r * 0.45) * math.cos(math.radians(-90 + i * 36)), cy + (r if i % 2 == 0 else r * 0.45) * math.sin(math.radians(-90 + i * 36))) for i in range(10)]
    return poly(pts, renk, sw=2)
def kar(cx, cy, r):
    o = ""
    for i in range(3):
        a = math.radians(i * 60)
        o += line(cx - r * math.cos(a), cy - r * math.sin(a), cx + r * math.cos(a), cy + r * math.sin(a), sw=4, color="#7FA7D9")
    return o
def agac(cx, yb, h, mevsim):
    """Mevsim ağacı: kis (çıplak, karlı), ilkbahar (çiçekli), yaz (yeşil, meyveli), sonbahar (turuncu, dökülen)."""
    o = rect(cx - h * 0.05, yb - h * 0.45, h * 0.1, h * 0.45, P["kahve"], sw=3)
    if mevsim == "kis":
        for a, l in ((-40, 0.35), (35, 0.33), (-10, 0.4), (60, 0.25), (-70, 0.22)):
            r = math.radians(a - 90)
            o += line(cx, yb - h * 0.4, cx + h * l * math.cos(r), yb - h * 0.4 + h * l * math.sin(r), sw=h * 0.03, color=P["kahve"])
        return o
    renk = {"ilkbahar": "#A8D98A", "yaz": P["koyu_yesil"], "sonbahar": P["turuncu"]}[mevsim]
    for dx, dy, r in ((0, -0.68, 0.26), (-0.2, -0.55, 0.2), (0.2, -0.55, 0.2)):
        o += circle(cx + dx * h, yb + dy * h, r * h, renk, sw=3)
    if mevsim == "ilkbahar":
        for dx, dy in ((-0.1, -0.75), (0.08, -0.62), (-0.22, -0.5), (0.2, -0.5), (0.02, -0.84), (0.14, -0.78)):
            o += circle(cx + dx * h, yb + dy * h, h * 0.035, "#F7A8C4", sw=2)
    if mevsim == "yaz":
        for dx, dy in ((-0.1, -0.7), (0.1, -0.6), (-0.2, -0.5), (0.22, -0.52)):
            o += circle(cx + dx * h, yb + dy * h, h * 0.035, P["kirmizi"], sw=2)
    if mevsim == "sonbahar":
        for dx in (-0.3, -0.15, 0.2, 0.32):
            o += ellipse(cx + dx * h, yb - h * 0.01, h * 0.04, h * 0.018, P["koyu_turuncu"], sw=2)
    return o

def grafik_png(ciz, w_in=8, h_in=5, dpi=220):
    """matplotlib çizimi -> data URI PNG."""
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15})
    fig, ax = plt.subplots(figsize=(w_in, h_in), dpi=dpi)
    ciz(fig, ax)
    b = io.BytesIO(); fig.savefig(b, format="png", dpi=dpi, facecolor="white", bbox_inches="tight", pad_inches=0.15); plt.close(fig)
    from PIL import Image
    im = Image.open(io.BytesIO(b.getvalue()))
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode(), im.size

def gomulu_resim(uri, x, y, w, h):
    return f'<image x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" href="{uri}" xlink:href="{uri}" preserveAspectRatio="xMidYMid meet"/>'

def kaydet(s, kod):
    yol = os.path.join(OUT, kod)
    svg = s.svg()
    if "xlink:href" in svg: svg = svg.replace("<svg ", '<svg xmlns:xlink="http://www.w3.org/1999/xlink" ', 1)
    s.svg = lambda: svg
    os.environ["VK_SVG"] = "0"   # yalnız PNG (SVG kopyası gereksiz; kod burada)
    os.environ["VK_PNG_PALET"] = "0"   # renk düşürme yok (sıkıştırma ortak betikte)
    s.kaydet(yol, png_genislik=1600)
    print("ok", kod)
    return yol + ".png"

# ENG.2.3: ilk_ing kitinden kodla çizilen kıyafet, canavar, pasta (ad alanı ayrı tutulur)
sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul"); sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
import ilk_ing as II
kiyafet = II.kiyafet; canavar = II.canavar
