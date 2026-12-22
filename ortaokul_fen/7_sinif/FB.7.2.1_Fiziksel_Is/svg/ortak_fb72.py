"""FB.7.2.x ve F.8.1.x çizimlerinin ortak ek nesneleri. Nesnelerin çoğu (0,0) merkezli YEREL çizilir; koy() ile yerleştirilir."""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac"); from svciz import *
from svciz import _id
def koy(s, x, y, don=0, olcek=1, dx=5, dy=7):
    """Üstten görünüşte masaya bırak: yumuşak gölgeli."""
    i = _id(); return f'<filter id="{i}" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="{dx}" dy="{dy}" stdDeviation="4" flood-color="#1b2530" flood-opacity=".3"/></filter><g filter="url(#{i})">{g(s, x, y, olcek, don)}</g>'
def ust(W, H, tip="beyaz"):
    r = random.Random(7)
    if tip == "ahsap":
        s = duvar(W, H, "#d9b184"); n = 5
        for i in range(n):
            y = H * i / n; s += dik(0, y, W, H / n, ["#d9b184", "#d3a978", "#dcb68b"][i % 3], c="none", k=0) + cizgi(0, y, W, y, "#a97d50", 3, op=.6)
            for _ in range(5):
                a, b, L = r.randint(0, W), y + r.uniform(.15, .85) * H / n, r.randint(150, 420); s += yol(f"M{a} {b:.0f}q{L/4} {r.randint(-7,7)} {L/2} 0t{L/2} 0", c="#b98a58", k=2, op=.55)
        return s
    if tip == "koyu":
        return duvar(W, H, "#5d6b77") + dik(14, 14, W - 28, H - 28, "none", 18, "#7d8b97", 4) + "".join(cizgi(a := r.randint(30, W - 200), b := r.randint(30, H - 30), a + r.randint(40, 120), b - 10, "#74838f", 2, op=.5) for _ in range(16))
    if tip == "mat":
        s = duvar(W, H, "#dfe5e8") + dik(22, 22, W - 44, H - 44, "#8fbfae", 22, "#5f9684", 4)
        return s + "".join(cizgi(x, 40, x, H - 40, "#a9d1c3", 2) for x in range(80, W - 40, 60)) + "".join(cizgi(40, y, W - 40, y, "#a9d1c3", 2) for y in range(80, H - 40, 60))
    if tip == "fayans":
        return duvar(W, H, "#f3f0e8") + "".join(cizgi(x, 0, x, H, "#dcd5c6", 4) for x in range(0, W, 170)) + "".join(cizgi(0, y, W, y, "#dcd5c6", 4) for y in range(0, H, 170))
    if tip == "mavi": return duvar(W, H, "#cfe1ee") + "".join(cizgi(-40 + i * 60, 0, -340 + i * 60, H, "#c5d9e8", 14) for i in range(W // 60 + 8))
    return duvar(W, H, "#eef1f3") + dik(12, 12, W - 24, H - 24, "#f7f9fa", 14, "#c4ced5", 4)
def egik(W, H, y0, renk="#c99a6b", arka="#e8eef2", on=44):
    """Hafif yukarıdan görülen masa: y0 arka kenar, altta ön kenar."""
    return duvar(W, H, arka) + dik(0, y0 - 26, W, 26, "#000", c="none", k=0, op=.05) + dik(0, y0, W, H - y0, renk, c="none", k=0) + cizgi(0, y0, W, y0, K, 3) + dik(0, H - on, W, on, "#000", c="none", k=0, op=.16) + cizgi(0, H - on, W, H - on, K, 3) + "".join(cizgi(90 + i * W / 6, y0 + 30 + (i * 67) % max(1, (H - y0 - on - 50)), 250 + i * W / 6, y0 + 30 + (i * 67) % max(1, (H - y0 - on - 50)), "#fff", 4, op=.22) for i in range(6))
def tahta(w, h, renk="#d8ab78", k=4):
    s = dik(-w / 2, -h / 2, w, h, renk, 5, k=k); r = random.Random(int(w + h))
    for i in range(max(2, int(h / 26))):
        yy = -h / 2 + (i + .7) * h / max(2, int(h / 26)) - 4; a = -w / 2 + r.uniform(.04, .14) * w; L = w * r.uniform(.62, .8); s += yol(f"M{a:.0f} {yy:.0f}q{L/4:.0f} {r.randint(-8,8)} {L/2:.0f} 0t{L/2:.0f} 0", c="#a97a48", k=2.2, op=.75)
    return s
def cengel(x, y, yon=1, b=1):
    return g(cizgi(-4, 0, 14, 0, "#4a5560", 8) + yol("M14 0a13 13 0 1 1 13 13", c="#4a5560", k=6), x, y, 1) if yon == 1 else ayna(cengel(x, y, 1), x)
def takoz_ust(w=190, h=110, renk="#d3a070"): return tahta(w, h, renk) + cengel(w / 2, 0)
def dina(h=300, uzama=0, renk="#f1c40f", w=54): return dinamometre(0, -(h + 30) / 2, h, uzama, w, renk)
def bant(r=62, renk="#e76f51", kuyruk=True):
    s = yol(f"M{r*.2:.0f} {-r}H{r*1.75:.0f}l-6 9 8 8-7 8 6 {r*.12:.0f}H{r*.3:.0f}z", renk) if kuyruk else ""
    return s + el(0, 0, r, renk=renk, k=4) + el(0, 0, r * .84, renk="none", c="#fff", k=2, op=.5) + el(0, 0, r * .66, renk="#e9d9bd", k=3) + el(0, 0, r * .54, renk="#b9c3ca", c=K, k=3) + el(0, r * .05, r * .5, renk="#dfe5e9", c="none", k=0)
def krono(r=78, renk="#e14b3b", dijital=False):
    s = dik(-13, -r - 34, 26, 26, "#8b98a4", 4) + dik(-20, -r - 44, 40, 14, renk, 5) + g(dik(-8, -r - 20, 16, 20, "#8b98a4", 3), don=42)
    if dijital:
        s = g(dik(-9, -r - 16, 18, 18, "#8b98a4", 3), don=-38) + g(dik(-9, -r - 16, 18, 18, "#8b98a4", 3), don=38) + dik(-11, -r - 20, 22, 20, renk, 3)
        s += el(0, 0, r * 1.02, r * .98, "#2b3743", k=4) + el(0, 0, r * .86, r * .82, "none", renk, 5) + dik(-r * .62, -r * .34, r * 1.24, r * .56, "#cfe0c2", 6)
        s += "".join(dik(x * r, -r * .1, r * .16, r * .07, "#33413a", 1, "none", 0) for x in (-.5, -.27, .11, .34)) + el(0, -r * .16, 3, renk="#33413a", k=0) + el(0, r * .02, 3, renk="#33413a", k=0)
        return s + el(-r * .28, r * .5, r * .12, renk=renk, k=2) + el(r * .28, r * .5, r * .12, renk="#8fd3a5", k=2)
    s += el(0, 0, r, renk=renk, k=4) + el(0, 0, r * .82, renk="#fdfdfb", k=3)
    for i in range(60 // 2):
        a = i * math.pi / 15; q = r * (.62 if i % 5 == 0 else .7); s += cizgi(q * math.sin(a), -q * math.cos(a), r * .77 * math.sin(a), -r * .77 * math.cos(a), K, 3 if i % 5 == 0 else 1.6)
    return s + cizgi(0, r * .14, 0, -r * .6, "#c62828", 4) + el(0, 0, r * .07, renk=K) + yol(f"M{-r*.6} {-r*.35}A{r*.7} {r*.7} 0 0 1 {-r*.2} {-r*.67}", c="#fff", k=5, op=.9)
def serit(r=70, L=230, renk="#3f7fbf"):
    """Rulo şerit metre; ucu sağa uzanır."""
    s = dik(0, r * .55, L, r * .42, "#f7d34a", 2) + "".join(cizgi(r + 6 + i * 11, r * .55, r + 6 + i * 11, r * (.8 if i % 5 == 0 else .7), K, 2) for i in range(int((L - r - 12) / 11))) + dik(L - 4, r * .47, 10, r * .6, "#8b98a4", 2)
    return s + yol(f"M{-r} {-r*.2}Q{-r} {-r} {-r*.2} {-r}H{r*.4}Q{r} {-r} {r} {-r*.3}V{r}H{-r*.75}Q{-r} {r} {-r} {r*.7}z", renk, k=4) + el(-r * .03, 0, r * .62, renk="#f4f7f9", k=3) + el(-r * .03, 0, r * .46, renk=renk, k=3) + el(-r * .03, 0, r * .12, renk="#dfe5e9", k=2) + yol(f"M{-r*.78} {-r*.35}Q{-r*.7} {-r*.75} {-r*.3} {-r*.8}", c="#fff", k=5, op=.6)
def agirlik(b=1, renk="#d2a63c"):
    return g(yol("M-32 44V-10Q-32-20-20-22L-9-26V-34H9V-26L20-22Q32-20 32-10V44Q32 50 26 50H-26Q-32 50-32 44z", renk) + el(0, -46, 17, 14, renk) + el(-5, -50, 5, 3.5, "#fff", "none", 0, .7) + cizgi(-32, 34, 32, 34, K, 2, op=.6) + cizgi(-22, -6, -22, 26, "#fff", 6, op=.55), 0, 0, b)
def torba(b=1, renk="#c9a877"):
    return g(yol("M-14-40C-60-22-66 20-54 44Q-48 58 0 58T54 44C66 20 60-22 14-40z", renk, k=4) + yol("M-14-40C-24-56-34-58-30-68Q-16-62 0-70 16-62 30-68C34-58 24-56 14-40z", renk, k=4) + yol("M-17-40Q0-33 17-40", c="#9c3b2e", k=8) + yol("M-6-32Q-26-8-30 16M8-32Q24-6 24 22M-2-28Q-4 0-6 14", c="#93734a", k=2.5) + yol("M-40 30Q-38 44-22 48", c="#fff", k=5, op=.5), 0, 0, b)
def kitap(w=200, h=40, renk="#3f7fbf"):
    """Yandan yatık kitap; taban ortası (0,0)."""
    return yol(f"M{-w/2} 0V{-h}H{w/2}V{-h+8}H{-w/2+14}V-8H{w/2}V0z", renk) + dik(-w / 2 + 14, -h + 8, w - 22, h - 16, "#fbf6e8", k=2) + "".join(cizgi(-w / 2 + 18, -h + 8 + (h - 16) * i / 4, w / 2 - 12, -h + 8 + (h - 16) * i / 4, "#c9bfa6", 1.5) for i in (1, 2, 3)) + cizgi(-w / 2 + 6, -h + 5, -w / 2 + 6, -5, "#fff", 3, op=.5)
def kitaplar(x, y, n, w=200, h=40, renkler=("#3f7fbf", "#cf5b4a", "#4f9a6b", "#d9a03a")):
    return golge(x, y + 2, w * .52) + "".join(g(kitap(w, h, renkler[i % len(renkler)]), x, y - i * h) for i in range(n))
def tekerlek(x, y, r, jant="#dfe5e9"): return el(x, y, r, renk="#36424e", k=3) + el(x, y, r * .55, renk=jant, k=2) + el(x, y, r * .16, renk=K, k=0) + "".join(cizgi(x + r * .2 * math.cos(a), y + r * .2 * math.sin(a), x + r * .5 * math.cos(a), y + r * .5 * math.sin(a), K, 2) for a in (.5, 2.07, 3.64, 5.21))
def araba(w=220, renk="#d9483b"):
    """Oyuncak otomobil, sağa bakar; tekerlek tabanı y=0, x ortalı."""
    s = yol("M-108-26C-112-60-96-66-70-70C-52-98-34-106 6-106C38-106 52-90 66-72C96-68 110-60 110-26z", renk, k=4)
    s += yol("M-54-70C-42-90-32-94-10-94V-70z", "#cfe8f5") + yol("M0-94C28-96 40-86 50-70H0z", "#cfe8f5") + cizgi(-5, -70, -5, -28, K, 2, op=.6) + cizgi(-104, -44, 106, -44, "#fff", 4, op=.45) + dik(98, -56, 12, 12, "#ffe27a", 4, k=2) + dik(-109, -56, 10, 13, "#ffb3a7", 3, k=2) + dik(-24, -60, 14, 5, K, 2, k=0)
    return g(s + tekerlek(-62, -24, 24) + tekerlek(62, -24, 24), 0, 0, w / 220)
def lab_araba(w=200, renk="#3f8fc4"):
    """Düz kasalı deney arabası; tekerlek tabanı y=0."""
    return g(dik(-100, -52, 200, 30, renk, 8, k=4) + dik(-84, -66, 168, 16, "#dfe5e9", 5) + cizgi(-88, -44, 88, -44, "#fff", 4, op=.5) + dik(97, -46, 16, 14, "#4a5560", 3) + tekerlek(-60, -19, 19) + tekerlek(60, -19, 19), 0, 0, w / 200)
def kamyon(b=1):
    """Kasası açık oyuncak kamyon, sağa bakar; taban y=0."""
    s = dik(-190, -62, 370, 22, "#4a5560", 4) + yol("M-200-150H50L38-62H-182z", "#f0b429", k=4) + dik(-208, -162, 266, 16, "#e09a1b", 4) + "".join(cizgi(x, -142, x + (4 if x < -80 else -2), -68, "#b97a10", 4) for x in (-150, -95, -40, 8))
    s += yol("M66-62V-172Q66-182 76-182H134Q144-182 150-172L172-120H186Q196-118 196-108V-62z", "#d9483b", k=4) + yol("M90-166H130L150-118H90z", "#cfe8f5") + cizgi(106, -152, 100, -130, "#fff", 5) + dik(78, -108, 18, 6, K, 2, k=0) + dik(184, -96, 13, 16, "#ffe27a", 3, k=2) + dik(178, -60, 26, 14, "#aab4bc", 3)
    return g(s + tekerlek(-130, -36, 36) + tekerlek(-46, -36, 36) + tekerlek(126, -36, 36), 0, 0, b)
def olcek(x, y, h=420, w=36, n=40, renk="#f6e3b4", bant_="#e58a5a", ayak=True):
    """Düşey ölçüm çubuğu, tabanı (x,y)."""
    s = "" if not ayak else golge(x, y + 2, w * 1.7) + dik(x - w * 1.4, y - 16, w * 2.8, 16, "#4a5560", 5) + dik(x - w * .8, y - 30, w * 1.6, 16, "#6b7782", 4)
    a = y - (22 if ayak else 0); H = h - (22 if ayak else 0); s += dik(x - w / 2, a - H, w, H, renk, 3)
    s += "".join(dik(x - w / 2 + 1.5, a - H * (i + 1) / 10, w * .32, H / 10, bant_, c="none", k=0) for i in range(0, 10, 2))
    return s + "".join(cizgi(x + w / 2 - w * (.52 if i % 4 == 0 else .3), a - H * i / n, x + w / 2 - 2, a - H * i / n, K, 2) for i in range(1, n)) + dik(x - w / 2, a - H, w, H, "none", 3)
def ip_yumagi(r=60, renk="#e9dcc0"):
    s = yol(f"M{r*.5} {r*.75}C{r*1.4} {r*1.25} {r*1.5} {r*.5} {r*2.1} {r*.9}S{r*2.4} {r*1.1} {r*2.5} {r*.7}", c=K, k=8) + yol(f"M{r*.5} {r*.75}C{r*1.4} {r*1.25} {r*1.5} {r*.5} {r*2.1} {r*.9}S{r*2.4} {r*1.1} {r*2.5} {r*.7}", c=renk, k=4) + el(0, 0, r, renk=renk, k=4)
    i = _id(); s += f'<clipPath id="{i}"><circle r="{r-2}"/></clipPath><g clip-path="url(#{i})">'
    for q in range(-3, 5): s += yol(f"M{-r} {q*r*.3-r*.3}Q0 {q*r*.3-r*.75} {r} {q*r*.3+r*.1}", c="#a8946a", k=2.4)
    for q in range(-1, 4): s += yol(f"M{-r*.5+q*r*.2} {-r}Q{r*.45+q*r*.2} 0 {-r*.3+q*r*.2} {r}", c="#fff8e6", k=6) + yol(f"M{-r*.55+q*r*.2} {-r}Q{r*.4+q*r*.2} 0 {-r*.35+q*r*.2} {r}", c="#a8946a", k=2.2)
    return s + "</g>" + el(0, 0, r, renk="none", k=4)
def aciolcer(r=130, renk="#bfe0ee"):
    s = yol(f"M{-r} 0A{r} {r} 0 0 1 {r} 0V18H{-r}z", renk, k=4, op=.92) + yol(f"M{-r*.55} 0A{r*.55} {r*.55} 0 0 1 {r*.55} 0z", "#f4f8fa", k=3)
    for i in range(0, 37):
        a = math.pi * i / 36; q = .82 if i % 6 == 0 else .9 if i % 2 == 0 else .94; s += cizgi(r * q * math.cos(a), -r * q * math.sin(a), r * .985 * math.cos(a), -r * .985 * math.sin(a), K, 2)
    return s + cizgi(0, 0, 0, -r * .5, K, 2) + el(0, 0, 5, renk=K, k=0)
def telefon_ayakli(x, y, b=1, yon=1, renk="#36424e"):
    """Küçük üç ayaklı sehpada yatay telefon (üç çeyrek), taban (0,0)=(x,y)."""
    s = golge(0, 2, 70) + cizgi(0, -92, -56, 0, "#4a5560", 10) + cizgi(0, -92, 56, 0, "#4a5560", 10) + cizgi(0, -92, 6, -6, "#6b7782", 9) + dik(-9, -128, 18, 42, "#6b7782", 4) + el(0, -92, 13, renk="#8b98a4")
    s += dik(-86, -226, 172, 98, renk, 13, k=4) + dik(-74, -216, 148, 78, "#bfe0f2", 5, k=2) + yol("M-74-150Q-30-176 6-156T74-164V-138H-74z", "#9cc98a", "none", 0) + yol("M-60-206L-20-206L-52-160z", "#fff", "none", 0, .35) + dik(-20, -136, 40, 14, "#4a5560", 4)
    return g(s, x, y, b) if yon == 1 else ayna(g(s, x, y, b), x)
def kamera_yan(x, y, b=1, yon=1, h=150):
    """Yandan kamera; mercek yon tarafına (1: sağ) bakar. Üçayak tabanı (x,y)."""
    s = golge(0, 2, 76) + cizgi(0, -h, -62, 0, "#4a5560", 10) + cizgi(0, -h, 62, 0, "#4a5560", 10) + cizgi(0, -h, 0, -8, "#6b7782", 9) + dik(-26, -h - 14, 52, 18, "#6b7782", 4)
    s += dik(-58, -h - 92, 104, 78, "#36424e", 10, k=4) + dik(-34, -h - 108, 46, 18, "#4a5560", 5) + dik(46, -h - 80, 30, 54, "#5b6975", 4) + dik(76, -h - 86, 16, 66, "#8b98a4", 5) + el(92, -h - 53, 6, 26, "#bfe0f2", k=2) + el(-40, -h - 76, 6, renk="#e53935", k=2) + cizgi(-46, -h - 30, 30, -h - 30, "#6b7782", 4)
    return g(s, x, y, b) if yon == 1 else ayna(g(s, x, y, b), x)
def makas(b=1, renk="#d9483b"):
    s = yol("M-6 0L-20-150Q-14-172-4-150L12 4z", "#cfd8de") + yol("M6 0L20-150Q14-172 4-150L-12 4z", "#e3eaee") + el(0, -6, 8, renk="#8b98a4")
    for t in (-1, 1): s += yol(f"M{t*2} 0C{t*8} 26 {t*10} 34 {t*16} 40", c=K, k=20) + yol(f"M{t*2} 0C{t*8} 26 {t*10} 34 {t*16} 40", c=renk, k=14) + f'<ellipse cx="{t*32}" cy="78" rx="24" ry="38" fill="none" stroke="{K}" stroke-width="19" transform="rotate({-t*14} {t*32} 78)"/><ellipse cx="{t*32}" cy="78" rx="24" ry="38" fill="none" stroke="{renk}" stroke-width="13" transform="rotate({-t*14} {t*32} 78)"/>'
    return g(s, 0, 25, b)
def kalem(L=260, renk="#f0b429"):  # yatay, ucu sağda
    a = L / 2; return dik(-a, -9, 22, 18, "#f2a0a0", 4) + dik(-a + 20, -9, 14, 18, "#aab4bc", 1) + dik(-a + 34, -9, L - 72, 18, renk, 1) + cizgi(-a + 36, -2, a - 40, -2, "#b97a10", 2, op=.7) + cokgen([(a - 38, -9), (a, 0), (a - 38, 9)], "#f0d9b5") + cokgen([(a - 12, -3), (a, 0), (a - 12, 3)], K)
def defter(w=210, h=270, renk="#5b8fc7"):
    return dik(-w / 2 + 6, -h / 2 + 6, w, h, "#fff", 6) + dik(-w / 2, -h / 2, w, h, renk, 8, k=4) + dik(-w / 2, -h / 2, 30, h, "#000", 8, "none", 0, .18) + dik(-w * .22, -h * .3, w * .56, h * .2, "#fbf6e8", 5) + "".join(yol(f"M{-w/2-9} {-h/2+24+i*(h-48)/9}q-6-10 9-10h14", c="#8b98a4", k=5) for i in range(10))
def taneli(w, h, renk, nokta, n=200, tohum=1, r=(1, 2.4), rx=6, k=4):
    q = random.Random(tohum); return dik(-w / 2, -h / 2, w, h, renk, rx, k=k) + "".join(el(round(q.uniform(-w / 2 + 6, w / 2 - 6)), round(q.uniform(-h / 2 + 6, h / 2 - 6)), round(q.uniform(*r), 1), renk=q.choice(nokta), c="none", k=0) for _ in range(n))
def zimpara(w, h, n=420): return taneli(w, h, "#a9744f", ["#7c4f31", "#d9a37c", "#5d3a22", "#c08a63"], n, 3, (1.2, 3))
def hali(w, h, renk="#5f7fb5"):
    s = "".join(cizgi(-w / 2 + 4 + i * 9, -h / 2 - 9, -w / 2 + 4 + i * 9, h / 2 + 9, "#e8dcc0", 3.5) for i in range(int(w / 9))) + dik(-w / 2, -h / 2, w, h, renk, 5, k=4); r = random.Random(4)
    for y in range(int(-h / 2) + 12, int(h / 2) - 4, 13): s += yol(f"M{-w/2+6} {y}" + "".join("q5-9 10 0" for _ in range(int((w - 14) / 10))), c="#d6def0" if (y // 13) % 3 else "#e7b6a0", k=2.4, op=.75)
    return s
def cam(w, h):
    i = _id(); m = min(w, h); isik = "".join(cizgi(x - m * .3, y + m * .3, x + m * .3, y - m * .3, "#fff", k, op=.95) for x, y, k in ((-w * .18, -h * .2, 13), (-w * .18 + 26, -h * .2 + 14, 5), (w * .16, h * .22, 13), (w * .16 + 26, h * .22 + 14, 5)))
    return dik(-w / 2, -h / 2, w, h, "#cfe9f4", 5, "#4d7d95", 4) + dik(-w / 2 + 8, -h / 2 + 8, w - 16, h - 16, "none", 3, "#ffffff", 3, .9) + f'<clipPath id="{i}"><rect x="{-w/2+10}" y="{-h/2+10}" width="{w-20}" height="{h-20}"/></clipPath><g clip-path="url(#{i})">{isik}</g>'
def tepsi(w, h, renk, nokta, cer="#9fb0bc", n=260, tohum=2):
    return dik(-w / 2, -h / 2, w, h, cer, 26, k=4) + dik(-w / 2 + 10, -h / 2 + 10, w - 20, h - 20, "none", 20, "#ffffff", 3, .6) + g(taneli(w - 52, h - 52, renk, nokta, n, tohum, rx=16, k=3))
KUM = ("#e8cd93", ["#c9a562", "#f6e4b8", "#b48e4c"]); UN = ("#fbf6ea", ["#efe6d0", "#ffffff", "#e6dabd"])
def tel_yay(L=240, w=70, n=9, k=6, c="#8b98a4"): return yay(0, -L / 2, L / 2, w, n, k, c)
def ahsap_kure(x, y, r):
    d, u = grad("#f0cd9d", "#a8713c", "r", "#cf9a62"); return d + el(x, y, r, renk=u) + yol(f"M{x-r*.8} {y-r*.1}Q{x} {y-r*.5} {x+r*.85} {y-r*.05}M{x-r*.75} {y+r*.3}Q{x} {y-r*.05} {x+r*.8} {y+r*.35}M{x-r*.45} {y+r*.68}Q{x} {y+r*.4} {x+r*.5} {y+r*.68}M{x-r*.5} {y-r*.55}Q{x} {y-r*.8} {x+r*.55} {y-r*.5}", c="#8a5a2c", k=2, op=.7)
def plastik_kure(x, y, r, renk="#fafafa", koyu="#d5dce2"): return kure(x, y, r, renk, koyu) + yol(f"M{x-r*.55} {y-r*.35}A{r*.7} {r*.7} 0 0 1 {x-r*.05} {y-r*.66}", c="#fff", k=r * .13) + yol(f"M{x-r} {y}Q{x} {y+r*.32} {x+r} {y}", c="#aab8c2", k=2)
def celik_kure(x, y, r): return kure(x, y, r, "#a7b3bd", "#4f5d69") + el(x - r * .34, y - r * .4, r * .2, r * .14, "#fff", "none", 0, .95) + yol(f"M{x+r*.2} {y+r*.75}A{r*.78} {r*.78} 0 0 0 {x+r*.74} {y+r*.2}", c="#e6edf2", k=r * .09, op=.8)
def cetvel_c(w=360, h=50, bol=30, renk="#f3d27a"): return cetvel(-w / 2, -h / 2, w, h, bol, renk)
def yerlesik(L, W, H, zemin): return (W, H, zemin + "".join(L))
def cam_boru(x, y, h, w=70):
    """Düşey saydam boru (iki ucu açık), taban (x,y)."""
    return f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" {CAM}/>' + cizgi(x - w / 2, y - h, x - w / 2, y, K, 4) + cizgi(x + w / 2, y - h, x + w / 2, y, K, 4) + el(x, y - h, w / 2, w * .1, "#eef6fa", K, 3) + cizgi(x - w / 2 + 11, y - h + 22, x - w / 2 + 11, y - 24, "#fff", 6, op=.75)
def disli(x, y, r, n=16, renk="#d2a63c", delik=True, don=0):
    p = []
    for i in range(n):
        for a, q in ((0, .86), (.18, .86), (.3, 1), (.62, 1), (.74, .86)): t = (i + a) * 2 * math.pi / n + math.radians(don); p.append((round(x + r * q * math.cos(t), 1), round(y + r * q * math.sin(t), 1)))
    s = cokgen(p, renk, K, 3)
    if delik: s += el(x, y, r * .68, renk="#fff", c="none", k=0, op=.22) + "".join(el(x + r * .44 * math.cos(a), y + r * .44 * math.sin(a), r * .15, renk="#6b4a22", k=2) for a in (don / 57.3 + i * math.pi / 2 for i in range(4)))
    return s + el(x, y, r * .15, renk="#8f6a1f", k=2)
