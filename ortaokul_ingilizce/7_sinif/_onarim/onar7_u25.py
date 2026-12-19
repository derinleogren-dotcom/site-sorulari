"""7. sınıf Unit 2-5 kırık görsel onarımı (denetim ing78): kökle çelişen sahneler yeniden kuruldu.
Çalıştır: python3 -I onar7_u25.py [ad ...]"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gk import *
from PIL import Image, ImageDraw
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
def yol(s, ad): return os.path.join(R, s, "gorseller", ad)
W, H = 1600, 1000


# ---------------- kodla çizilen nesneler ----------------
def voleybol_topu(cx, cy, r):
    cid = f"vb{int(cx)}{int(cy)}"
    ic = (f'<path d="M{f(cx-r)},{f(cy-r*0.2)} Q{f(cx)},{f(cy-r*0.9)} {f(cx+r)},{f(cy-r*0.5)} L{f(cx+r)},{f(cy-r*0.1)} Q{f(cx)},{f(cy-r*0.45)} {f(cx-r)},{f(cy+r*0.2)} Z" fill="{P["sari"]}"/>'
          f'<path d="M{f(cx-r*0.2)},{f(cy+r)} Q{f(cx-r*0.1)},{f(cy+r*0.1)} {f(cx+r*0.6)},{f(cy-r*0.2)} L{f(cx+r*0.9)},{f(cy+r*0.1)} Q{f(cx+r*0.15)},{f(cy+r*0.3)} {f(cx+r*0.2)},{f(cy+r)} Z" fill="{P["mavi"]}"/>')
    return (circle(cx, cy, r, "#FFFFFF", sw=0.01) + f'<clipPath id="{cid}"><circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}"/></clipPath><g clip-path="url(#{cid})">{ic}</g>' +
            f'<path d="M{f(cx-r*0.6)},{f(cy-r*0.8)} Q{f(cx+r*0.1)},{f(cy-r*0.1)} {f(cx-r*0.3)},{f(cy+r*0.95)}" fill="none" stroke="{K.K}" stroke-width="{f(r*0.06)}"/>' +
            circle(cx, cy, r, "none", sw=3))


def cit(x0, x1, y_ust, y_alt, aralik=34, renk="#6B7480"):
    """Hayvanat bahçesi parmaklığı: dikey demirler + iki yatay kuşak."""
    o = []
    x = x0
    while x <= x1:
        o.append(f'<rect x="{f(x-5)}" y="{f(y_ust)}" width="10" height="{f(y_alt-y_ust)}" fill="{renk}" stroke="{K.K}" stroke-width="1.5"/>')
        o.append(f'<path d="M{f(x-9)},{f(y_ust)} L{f(x)},{f(y_ust-22)} L{f(x+9)},{f(y_ust)} Z" fill="{renk}" stroke="{K.K}" stroke-width="1.5"/>')
        x += aralik
    for yy in (y_ust + 18, y_alt - 40):
        o.append(rect(x0 - 12, yy, x1 - x0 + 24, 14, renk, rx=4, sw=1.5))
    return "".join(o)


def tabela(cx, y_ust, w, h, icerik=""):
    return (rect(cx - 6, y_ust + h - 4, 12, 200, P["kahve"], sw=2) + rect(cx - w / 2, y_ust, w, h, "#FFFDF4", rx=10, sw=3) + icerik)


def eski_tv(cx, alt, h):
    """1970'ler tüplü televizyon: ahşap kasa, yuvarlak köşeli gri ekran, iki düğme, tavşan kulağı anten, ayaklar."""
    w = h * 1.25; x = cx - w / 2; y = alt - h
    o = [line(cx - w * 0.15, y - h * 0.45, cx, y + 4, sw=4, color="#555"), line(cx + w * 0.2, y - h * 0.5, cx, y + 4, sw=4, color="#555"),
         circle(cx, y, h * 0.06, "#555", sw=2),
         rect(x + w * 0.12, alt - h * 0.02, w * 0.06, h * 0.18, P["kahve"], sw=2), rect(x + w * 0.82, alt - h * 0.02, w * 0.06, h * 0.18, P["kahve"], sw=2),
         rect(x, y, w, h, "#9C6B3F", rx=h * 0.08, sw=3), rect(x + w * 0.05, y + h * 0.08, w * 0.66, h * 0.84, "#3B3B3B", rx=h * 0.12, sw=2),
         rect(x + w * 0.08, y + h * 0.12, w * 0.6, h * 0.76, "#BFC3C6", rx=h * 0.14, sw=2)]
    sx, sy, sw_, sh = x + w * 0.08, y + h * 0.12, w * 0.6, h * 0.76
    # siyah-beyaz yayın: gri tonlu sunucu silueti + tarama çizgileri
    o.append(f'<ellipse cx="{f(sx+sw_/2)}" cy="{f(sy+sh*0.38)}" rx="{f(sw_*0.11)}" ry="{f(sh*0.14)}" fill="#7A7E82"/>')
    o.append(f'<path d="M{f(sx+sw_*0.25)},{f(sy+sh)} Q{f(sx+sw_/2)},{f(sy+sh*0.45)} {f(sx+sw_*0.75)},{f(sy+sh)} Z" fill="#5E6266"/>')
    for i in range(1, 12):
        yy = sy + sh * i / 12; o.append(line(sx + 6, yy, sx + sw_ - 6, yy, sw=1, color="#D7DADC"))
    for k in range(2):
        o.append(circle(x + w * 0.85, y + h * (0.3 + k * 0.3), h * 0.07, "#D9B98C", sw=2))
    o.append(rect(x + w * 0.78, y + h * 0.72, w * 0.14, h * 0.12, "#6E4A2C", rx=4, sw=1.5))
    return "".join(o)


def tv_ekranli(cx, alt, h, ic_fn, cid):
    """Kütüphane televizyonu + ekran içine kırpılmış sahne (ic_fn(x,y,w,h) -> svg)."""
    w = h * K.oran("televizyon")
    o = [K.nesne("televizyon", cx, alt, h=h)]
    top = alt - h
    ex, ey, ew, eh = cx - w * 0.415, top + h * 0.035, w * 0.83, h * 0.475
    o.append(kirp(cid, ex, ey, ew, eh, rect(ex - 5, ey - 5, ew + 10, eh + 10, "#CDE8F5", sw=0.01) + ic_fn(ex, ey, ew, eh)))
    return "".join(o), (ex, ey, ew, eh)


def savan(x, y, w, h):
    return (rect(x, y + h * 0.62, w, h * 0.4, "#E3C56F", sw=0.01) + rect(x, y, w, h * 0.62, "#BFE3F2", sw=0.01) +
            ellipse(x + w * 0.82, y + h * 0.18, h * 0.09, h * 0.09, "#F7C948", sw=0.01))


def yuz2(cx, cy, r, tur):
    o = [circle(cx, cy, r, P["sari"], sw=3)]
    gx, gy = r * 0.35, cy - r * 0.18
    if tur == "love":
        for s in (-1, 1):
            hx = cx + s * gx
            o.append(f'<path d="M{f(hx)},{f(gy+r*0.18)} C{f(hx-r*0.35)},{f(gy-r*0.05)} {f(hx-r*0.15)},{f(gy-r*0.3)} {f(hx)},{f(gy-r*0.1)} C{f(hx+r*0.15)},{f(gy-r*0.3)} {f(hx+r*0.35)},{f(gy-r*0.05)} {f(hx)},{f(gy+r*0.18)} Z" fill="{P["kirmizi"]}" stroke="none"/>')
        o.append(f'<path d="M{f(cx-r*0.5)},{f(cy+r*0.15)} Q{f(cx)},{f(cy+r*0.8)} {f(cx+r*0.5)},{f(cy+r*0.15)} Z" fill="#7A2E2E" stroke="{K.K}" stroke-width="{f(r*0.07)}"/>')
    else:
        o += [circle(cx - gx, gy, r * 0.09, K.K), circle(cx + gx, gy, r * 0.09, K.K)]
        if tur == "smile":
            o.append(f'<path d="M{f(cx-r*0.42)},{f(cy+r*0.22)} Q{f(cx)},{f(cy+r*0.6)} {f(cx+r*0.42)},{f(cy+r*0.22)}" fill="none" stroke="{K.K}" stroke-width="{f(r*0.09)}" stroke-linecap="round"/>')
        elif tur == "meh":
            o.append(f'<path d="M{f(cx-r*0.38)},{f(cy+r*0.42)} Q{f(cx)},{f(cy+r*0.3)} {f(cx+r*0.38)},{f(cy+r*0.42)}" fill="none" stroke="{K.K}" stroke-width="{f(r*0.09)}" stroke-linecap="round"/>')
        else:   # can't stand
            o.append(f'<path d="M{f(cx-r*0.42)},{f(cy+r*0.55)} Q{f(cx)},{f(cy+r*0.15)} {f(cx+r*0.42)},{f(cy+r*0.55)}" fill="none" stroke="{K.K}" stroke-width="{f(r*0.1)}" stroke-linecap="round"/>')
            o.append(f'<path d="M{f(cx-gx-r*0.22)},{f(gy-r*0.32)} L{f(cx-gx+r*0.16)},{f(gy-r*0.16)} M{f(cx+gx+r*0.22)},{f(gy-r*0.32)} L{f(cx+gx-r*0.16)},{f(gy-r*0.16)}" stroke="{K.K}" stroke-width="{f(r*0.09)}" stroke-linecap="round"/>')
    return "".join(o)


def yagmur_pencere(c, x0, y0, x1, y1):
    """Pencere camındaki gökyüzü/bulut piksellerini yağmurlu gri gökle değiştirir, yağmur çizgisi ekler (perdeler korunur)."""
    im = c.im; k = c.k; px = im.load()
    X0, Y0, X1, Y1 = int(x0 * k), int(y0 * k), int(x1 * k), int(y1 * k)
    maske = Image.new("L", im.size, 0); mp = maske.load()
    for yy in range(Y0, Y1):
        for xx in range(X0, X1):
            r, g, b = px[xx, yy]
            if (b > 225 and g > 225 and abs(r - 220) < 40) or (r > 240 and g > 240 and b > 240):
                mp[xx, yy] = 255
    gri = Image.new("RGB", im.size, (168, 178, 190)); dg = ImageDraw.Draw(gri)
    random.seed(7)
    for _ in range(9):
        bx = random.randint(X0, X1); by = random.randint(Y0, Y0 + (Y1 - Y0) // 3)
        dg.ellipse([bx - 70, by - 30, bx + 70, by + 30], fill=(130, 140, 154))
    for _ in range(170):
        rx = random.randint(X0, X1); ry = random.randint(Y0, Y1)
        dg.line([rx, ry, rx - 8, ry + 30], fill=(235, 242, 250), width=3)
    im.paste(gri, (0, 0), maske)


# ---------------- sorular ----------------
def u2_r1():
    c = Tuval(W, H)
    c.ekle(K.arka("ap_okul_bahce", W, H))
    c.ekle(K.kisi("ece", "on_ziplayan", 0.3 * W, 0.97 * H, 0.62 * H), voleybol_topu(0.5 * W, 0.9 * H, 0.06 * H))
    tx, ty, tw, th = 0.56 * W, 0.06 * H, 0.41 * W, 0.4 * H
    c.ekle(rect(tx - 10, ty - 10, tw + 20, th + 20, P["kahve"], rx=12, sw=3), rect(tx, ty, tw, th, "#FFFFFF", rx=8, sw=2))
    cw = tw / 7; by = ty + th * 0.3
    c.ekle(rect(tx, ty, tw, th * 0.14, P["mor"], rx=8, sw=0.01).replace('stroke-width="0.01"', 'stroke-width="0"'))
    for i in range(7):
        c.ekle(rect(tx + i * cw, by, cw, th * 0.66, "#F7F2FF" if i % 2 == 0 else "#FFFFFF", sw=1.5))
        if i in (0, 2, 4): c.ekle(voleybol_topu(tx + (i + 0.5) * cw, by + th * 0.4, cw * 0.32))
        if i == 5: c.ekle(K.nesne("kupa", tx + (i + 0.5) * cw, by + th * 0.4, h=cw * 0.75, capa="merkez"))
    c.ciz()
    c.yaz(tx, ty, tw, th * 0.14, "VOLLEYBALL TEAM · THIS WEEK", boy=26, kalin=True, hiza="orta", dikey="orta", renk=(255, 255, 255))
    for i, g in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]):
        c.yaz(tx + i * cw, ty + th * 0.16, cw, th * 0.12, g, boy=24, kalin=True, hiza="orta", dikey="orta")
    c.kaydet(yol("E7_2_R1", "T04.png"))


def leo(c, varyant):
    c.ekle(K.arka("ap_park", W, H))
    c.ekle(rect(0.3 * W, 0.62 * H, 0.66 * W, 0.34 * H, "#C9B27C", sw=0.01).replace('stroke-width="0.01"', 'stroke-width="0" fill-opacity="0.55"'))
    c.ekle(K.nesne("aslan", 0.62 * W, 0.9 * H, h=0.34 * H))
    c.ekle(cit(0.28 * W, 0.98 * W, 0.58 * H, 0.97 * H))
    if varyant == "T":
        c.ekle(K.kisi("ali", "yan_duz", 0.13 * W, 0.97 * H, 0.5 * H), K.kisi("baba", "yan_gosteren", 0.04 * W, 0.97 * H, 0.66 * H))
    else:
        c.ekle(K.kisi("zeynep", "yan_duz", 0.15 * W, 0.97 * H, 0.52 * H))
    c.ekle(tabela(0.84 * W, 0.08 * H, 0.24 * W, 0.18 * H) if varyant == "T" else tabela(0.42 * W, 0.1 * H, 0.28 * W, 0.2 * H))
    c.ciz()
    if varyant == "T":
        c.yaz(0.73 * W, 0.09 * H, 0.22 * W, 0.16 * H, "LEO\nAfrican lion", boy=36, kalin=True, hiza="orta", dikey="orta")
    else:
        c.yaz(0.29 * W, 0.11 * H, 0.26 * W, 0.18 * H, "LION HOUSE\nPlease be quiet!", boy=34, kalin=True, hiza="orta", dikey="orta")


def u4_l1():
    c = Tuval(W, H); leo(c, "T"); c.kaydet(yol("E7_4_L1", "T03.png"))
    c = Tuval(W, H); leo(c, "O"); c.kaydet(yol("E7_4_L1", "O02.png"))
    # T07: safari parkı, ağacın gölgesinde oturan aslanlar
    c = Tuval(W, H)
    c.ekle(rect(0, 0, W, 0.62 * H, "#CFEAF5", sw=0.01), rect(0, 0.6 * H, W, 0.42 * H, "#E2C873", sw=0.01),
           circle(0.86 * W, 0.15 * H, 0.07 * H, P["sari"], sw=0.01), ellipse(0.2 * W, 0.6 * H, 0.25 * W, 0.04 * H, "#C9B25E", sw=0.01))
    for gx, gh in ((0.08, 0.12), (0.95, 0.14), (0.2, 0.08)):
        c.ekle(K.nesne("cinar", gx * W, 0.62 * H, h=gh * H))
    c.ekle(ellipse(0.5 * W, 0.92 * H, 0.32 * W, 0.06 * H, "#B59A4C", sw=0.01), K.nesne("cinar", 0.5 * W, 0.92 * H, h=0.86 * H))
    c.ekle(K.nesne("aslan", 0.4 * W, 0.97 * H, h=0.3 * H), K.nesne("aslan", 0.62 * W, 0.97 * H, h=0.26 * H, ayna=True))
    c.ekle(K.nesne("araba_yesil", 0.9 * W, 0.8 * H, h=0.14 * H, ayna=True))
    c.ciz(); c.kaydet(yol("E7_4_L1", "T07.png"))


def zoo(c, sahne):
    c.ekle(K.arka("ap_park", W, H))
    c.ekle(K.nesne("aslan", 0.76 * W, 0.88 * H, h=0.3 * H, ayna=True))
    c.ekle(cit(0.55 * W, 0.99 * W, 0.56 * H, 0.95 * H))
    c.ekle(K.kisi("baba", "yan_gosteren", 0.1 * W, 0.97 * H, 0.66 * H))
    if sahne == 1:
        c.ekle(K.kisi("ali", "yan_duz", 0.36 * W, 0.97 * H, 0.48 * H), K.nesne("sandvic", 0.405 * W, 0.66 * H, h=0.06 * H, capa="merkez"))
        c.ekle(rect(0.5 * W - 6, 0.36 * H, 12, 0.6 * H, P["kahve"], sw=2), K.yasak_isareti(0.5 * W, 0.3 * H, 0.09 * H, "sandvic"))
    else:
        c.ekle(K.kisi("ali", "yan_yukari", 0.585 * W, 0.97 * H, 0.5 * H))
    c.ciz()
    if sahne == 1:
        c.yaz(0.42 * W, 0.4 * H, 0.16 * W, 0.05 * H, "", boy=10)


def u4_sp1():
    c = Tuval(W, H); zoo(c, 1); c.kaydet(yol("E7_4_SP1", "T01.png"))
    c = Tuval(W, H); zoo(c, 2); c.kaydet(yol("E7_4_SP1", "T15.png"))


def u4_sp2():
    # T05: iki panel — geçen hafta köyde kurt, bugün ormanda
    c = Tuval(W, 800)
    s = K.Sahne(W, 800)
    K.paneller(s, W, 800, 2, 1, [K.mini(dict(bg="ap_koy", nesneler=[("kurt", 0.5, 0.95, 0.42)])), K.mini(dict(bg="ap_orman", nesneler=[("kurt", 0.55, 0.92, 0.4)]))], bant=0.14)
    c.ekle(*s.ogeler); c.ciz()
    from etiketle import _yaz
    pw = (W - 3 * 26) / 2; ph = 800 - 52; sh = ph * 0.86
    for i, t in enumerate(("Last week", "Today")):
        c.yaz(26 + i * (pw + 26), 26 + sh, pw, ph - sh, t, boy=44, kalin=True, hiza="orta", dikey="orta")
    c.kaydet(yol("E7_4_SP2", "T05.png"))
    # T12: korucunun raporu — iki sütunlu grafik (20 → 150)
    c = Tuval(W, H)
    c.ekle(rect(0, 0, W, H, "#F3F8EE", sw=0.01))
    for i, x in enumerate((0.05, 0.1, 0.9, 0.95)): c.ekle(K.nesne("cinar", x * W, 0.97 * H, h=(0.3 + 0.08 * (i % 2)) * H))
    gx, gy, gw, gh = 0.24 * W, 0.16 * H, 0.56 * W, 0.62 * H
    c.ekle(rect(gx - 40, gy - 110, gw + 80, gh + 210, "#FFFFFF", rx=16, sw=3))
    for i in range(7):
        yy = gy + gh - gh * i / 6; c.ekle(line(gx, yy, gx + gw, yy, sw=1.2, color=P["acik_gri"]))
    for i, v in enumerate((20, 150)):
        bh = gh * v / 180; c.ekle(rect(gx + gw * (0.18 + i * 0.44), gy + gh - bh, gw * 0.2, bh, P["yesil"] if i else P["turuncu"], sw=2))
    c.ekle(line(gx, gy, gx, gy + gh, sw=3), line(gx, gy + gh, gx + gw, gy + gh, sw=3))
    c.ciz()
    c.yaz(gx - 30, gy - 100, gw + 60, 70, "Number of deer in Green Forest", boy=44, kalin=True, hiza="orta", dikey="orta")
    for i in range(7):
        c.yaz(gx - 100, gy + gh - gh * i / 6 - 18, 70, 36, str(30 * i), boy=26, hiza="sag", dikey="orta")
    for i, (v, t) in enumerate(((20, "Ten years ago"), (150, "Now"))):
        bh = gh * v / 180; x = gx + gw * (0.18 + i * 0.44)
        c.yaz(x - 30, gy + gh - bh - 55, gw * 0.2 + 60, 50, str(v), boy=40, kalin=True, hiza="orta", dikey="orta")
        c.yaz(x - 60, gy + gh + 12, gw * 0.2 + 120, 60, t, boy=34, kalin=True, hiza="orta", dikey="orta")
    c.kaydet(yol("E7_4_SP2", "T12.png"))


def oda(c, duvar="#F6EBD8"):
    c.ekle(rect(0, 0, W, 0.7 * H, duvar, sw=0.01), rect(0, 0.7 * H, W, 0.3 * H, "#D9B98C", sw=0.01), line(0, 0.7 * H, W, 0.7 * H, sw=3))


def u5_r2():
    c = Tuval(W, H); oda(c)
    c.ekle(rect(0.06 * W, 0.12 * H, 0.2 * W, 0.26 * H, "#BFDCEF", sw=4), line(0.16 * W, 0.12 * H, 0.16 * W, 0.38 * H, sw=3), line(0.06 * W, 0.25 * H, 0.26 * W, 0.25 * H, sw=3))
    c.ekle(rect(0.3 * W, 0.05 * H, 0.1 * W, 0.17 * H, "#FFFFFF", rx=4, sw=2.5), rect(0.3 * W, 0.05 * H, 0.1 * W, 0.05 * H, P["kirmizi"], rx=4, sw=2.5))
    c.ekle(rect(0.4 * W, 0.62 * H, 0.2 * W, 0.04 * H, "#8A5A35", sw=2), rect(0.42 * W, 0.66 * H, 0.03 * W, 0.2 * H, "#8A5A35", sw=2), rect(0.55 * W, 0.66 * H, 0.03 * W, 0.2 * H, "#8A5A35", sw=2))
    c.ekle(eski_tv(0.5 * W, 0.62 * H, 0.26 * H))
    c.ekle(K.kisi("dede", "yan_oturan", 0.15 * W, 0.97 * H, 0.56 * H), K.kisi("nine", "yan_oturan", 0.85 * W, 0.97 * H, 0.54 * H, ayna=True),
           K.kisi("baba", "yan_duz", 0.3 * W, 0.97 * H, 0.66 * H), K.kisi("anne", "yan_duz", 0.72 * W, 0.97 * H, 0.62 * H, ayna=True),
           K.kisi("ali", "yan_duz", 0.38 * W, 0.99 * H, 0.42 * H), K.kisi("zeynep", "yan_duz", 0.63 * W, 0.99 * H, 0.44 * H, ayna=True))
    c.ciz()
    c.yaz(0.3 * W, 0.05 * H, 0.1 * W, 0.05 * H, "1975", boy=34, kalin=True, hiza="orta", dikey="orta", renk=(255, 255, 255))
    c.yaz(0.3 * W, 0.1 * H, 0.1 * W, 0.12 * H, "MAY\n12", boy=40, kalin=True, hiza="orta", dikey="orta")
    c.kaydet(yol("E7_5_R2", "T07.png"))


def salon_tv(c, ic_fn, cid, kisiler):
    c.ekle(K.arka("ap_salon", W, H))
    s, ek = tv_ekranli(0.68 * W, 0.86 * H, 0.42 * H, ic_fn, cid); c.ekle(s)
    c.ekle(*[K.kisi(*k[:3], 0.97 * H, k[3], ayna=k[4] if len(k) > 4 else False) for k in kisiler])
    return ek


def u5_si2():
    def ic(x, y, w, h):
        return savan(x, y, w, h) + K.nesne("aslan", x + w * 0.28, y + h * 0.95, h=h * 0.55) + K.nesne("fil", x + w * 0.7, y + h * 0.97, h=h * 0.75)
    c = Tuval(W, H); salon_tv(c, ic, "tvsi", [("ali", "yan_oturan", 0.2 * W, 0.56 * H), ("emre", "yan_oturan", 0.36 * W, 0.54 * H)]); c.ciz()
    c.kaydet(yol("E7_5_SI2", "T11.png"))


def u5_sp1():
    def ic(x, y, w, h):
        return savan(x, y, w, h) + K.nesne("zurafa", x + w * 0.45, y + h * 0.98, h=h * 0.9) + K.nesne("cinar", x + w * 0.85, y + h * 0.75, h=h * 0.45)
    c = Tuval(W, H); salon_tv(c, ic, "tvsp", [("zeynep", "yan_oturan", 0.26 * W, 0.56 * H)]); c.ciz()
    c.kaydet(yol("E7_5_SP1", "T09.png"))
    # O04: duygu kartı — çizilmiş yüzler (font glifi yok)
    c = Tuval(W, 800)
    c.ekle(rect(0.02 * W, 0.04 * 800, 0.96 * W, 0.92 * 800, "#FFFFFF", rx=16, sw=3), rect(0.02 * W, 0.04 * 800, 0.96 * W, 0.12 * 800, P["acik_sari"], rx=16, sw=3))
    c.ekle(K.nesne("televizyon", 0.2 * W, 0.9 * 800, h=0.5 * 800))
    satir = [("love", 2, "love"), ("smile", 1, "quite like"), ("meh", 1, "not keen on"), ("cant", 2, "can't stand")]
    for i, (t, n, _) in enumerate(satir):
        cy = 0.27 * 800 + i * 0.17 * 800
        for j in range(n): c.ekle(yuz2(0.47 * W + j * 0.06 * W, cy, 0.055 * 800, t))
    c.ciz()
    c.yaz(0.02 * W, 0.04 * 800, 0.96 * W, 0.12 * 800, "MY FEELINGS", boy=44, kalin=True, hiza="orta", dikey="orta")
    for i, (t, n, s) in enumerate(satir):
        cy = 0.27 * 800 + i * 0.17 * 800
        c.yaz(0.57 * W, cy - 30, 0.38 * W, 60, s, boy=46, kalin=True, dikey="orta")
    c.kaydet(yol("E7_5_SP1", "O04.png"))


def u5_sp2():
    def ic(x, y, w, h):   # film: ormanda yürüyen kahraman
        return (rect(x, y, w, h, "#3E5C76", sw=0.01) + circle(x + w * 0.8, y + h * 0.25, h * 0.12, "#F2E6B8", sw=0.01) +
                K.nesne("sonbahar_agaci", x + w * 0.2, y + h, h=h * 0.8) + K.kisi("can", "yan_yuruyen", x + w * 0.55, y + h * 0.98, h * 0.7))
    c = Tuval(W, H); salon_tv(c, ic, "tvsp2", [("emre", "yan_oturan", 0.24 * W, 0.56 * H)]); c.ciz()
    yagmur_pencere(c, 625, 125, 960, 460)
    c.kaydet(yol("E7_5_SP2", "T09.png"))


if __name__ == "__main__":
    ads = sys.argv[1:] or [k for k in dict(globals()) if k.startswith("u") and k[1].isdigit()]
    for a in ads: globals()[a]()
