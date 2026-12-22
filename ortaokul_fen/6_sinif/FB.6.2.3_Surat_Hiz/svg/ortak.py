"""Kuvvet-hareket çizimlerinin ortak nesneleri (el, araba, makara, dinamometre...). svciz üstüne kurulur."""
import sys; sys.path.insert(0, "/home/user/site-sorulari/ortaokul_fen/_arac")
from svciz import *
TEN, TENK = "#f3cba8", "#a8714b"
def _kap(x1, y1, x2, y2, k, renk=TEN, c=TENK):  # yuvarlak uçlu parça
    return cizgi(x1, y1, x2, y2, c, k + 5) + cizgi(x1, y1, x2, y2, renk, k)
def itenel(x, y, yon=1, b=1, renk="#4f9d5b", kol=150):
    """Avuç içi düşey yüzeye dayalı el (yandan). (x,y) avucun değdiği nokta; yon=1 sağa iter, kol soldan gelir."""
    s = yol(f"M-78 -22L{-78-kol} -34V42L-78 32z", renk) + yol(f"M{-78-kol*.35} -26q10 30-2 62", c="#000", k=2, op=.2)
    s += yol("M-76 -16C-56 -17-42 -20-34 -34L-26 -98Q-24 -114-13 -114Q-1 -114-1 -98L0 26Q0 38-12 38C-34 40-52 28-76 28z", TEN, TENK)
    s += yol("M-13 -108V-52", c=TENK, k=2, op=.45) + yol("M-50 20C-46 0-34 -12-29 -38Q-27 -52-17 -50Q-8 -48-9 -34C-10 -10-14 10-26 24", TEN, TENK)
    s += dik(-90, -26, 16, 62, renk, 5)
    return f'<g transform="translate({x},{y}) scale({yon*b},{b})">{s}</g>'
def parmak(x, y, don=0, b=1, renk="#4a7fb5", kol=150, ayn=1):
    """İşaret parmağı uzanmış el; parmak ucu (x,y), sağı gösterir. don ile döner, ayn=-1 düşey aynalar."""
    s = yol(f"M-186 -30L{-186-kol} -40V58L-186 46z", renk)
    s += yol("M-190 -22C-160 -26-130 -26-104 -17L-14 -12Q0 -11 0 0Q0 12-14 13L-84 17C-84 50-100 62-126 60C-150 58-168 42-190 40z", TEN, TENK)
    s += _kap(-92, 52, -118, 53, 13) + _kap(-84, 39, -120, 40, 14) + _kap(-80, 25, -120, 25, 14)
    s += yol("M-160 22C-140 8-120 4-98 8Q-86 11-90 21Q-94 28-108 25C-120 24-128 34-140 44", TEN, TENK)
    s += yol("M-15 -8Q-3 -8-3 -1L-14 -1z", "#fbe6da", TENK, 1.5) + yol("M-52 -11q3 5 0 9M-58 -11q3 5 0 9", c=TENK, k=1.6, op=.6) + dik(-200, -34, 16, 84, renk, 5)
    return f'<g transform="translate({x},{y}) rotate({don}) scale({b},{b*ayn})">{s}</g>'
def yumruk(x, y, yon=1, b=1, renk="#c9504b", kol=150):
    """Düşey bir sapı/halkayı kavramış yumruk; (x,y) kavranan nokta. yon=1: kol sağdan gelir (sağa çeker)."""
    s = yol(f"M92 -26L{92+kol} -36V48L92 38z", renk) + yol("M2 -42C30 -52 62 -34 96 -22V34C70 40 40 54 8 46z", TEN, TENK)
    for i, (yy, l) in enumerate(((-33, 26), (-11, 32), (11, 31), (32, 24))): s += _kap(0, yy, l, yy + 1, 17)
    s += yol("M66 -20C48 -40 22 -52 2 -51Q-12 -49-10 -39Q-8 -31 6 -31C24 -30 34 -20 46 -8", TEN, TENK) + dik(86, -30, 16, 72, renk, 5)
    return f'<g transform="translate({x},{y}) scale({yon*b},{b})">{s}</g>'
def teker(x, y, r, jant="#d5dce1"):
    return el(x, y, r, renk="#333c46") + el(x, y, r * .58, renk=jant, k=2) + "".join(cizgi(x, y, x + r * .5 * math.cos(a), y + r * .5 * math.sin(a), "#7b8791", 2.5) for a in (i * 2 * math.pi / 5 + .3 for i in range(5))) + el(x, y, r * .16, renk="#56616c", k=1.5)
def _koyu(h, f=.72): return "#" + "".join(f"{int(int(h[i:i+2],16)*f):02x}" for i in (1, 3, 5))
def _acik(h, f=.45): return "#" + "".join(f"{int(int(h[i:i+2],16)+(255-int(h[i:i+2],16))*f):02x}" for i in (1, 3, 5))
def araba(x, y, w=240, renk="#3f86d0", yon=1, gl=True):
    """Oyuncak araba, yandan; ön tampon sağda x+w/2, arka tampon x-w/2 (tam)."""
    s = golge(0, 2, 118) if gl else ""
    s += yol("M-117 -34C-119 -58-112 -66-94 -69L-74 -72C-58 -104-44 -112-10 -112C24 -112 36 -104 60 -72C92 -68 110 -62 115 -46L118 -30Q118 -22 108 -22H-108Q-117 -22-117 -34z", renk)
    s += yol("M-116 -44H116L118 -30Q118 -22 108 -22H-108Q-117 -22-117 -34z", _koyu(renk), "none", 0, .55)
    s += yol("M-62 -72C-50 -96-42 -102-14 -102V-72z", "#d9eef8", k=2.5) + yol("M-4 -102C20 -102 28 -96 46 -72H-4z", "#d9eef8", k=2.5) + yol("M-50 -78l12-18M12 -78l9-18", c="#fff", k=4)
    s += yol("M-9 -72V-26M-90 -62Q0 -68 92 -60", c=K, k=2, op=.6) + dik(-2, -62, 18, 5, _acik(renk), 2, k=1.5) + yol("M102 -58Q114 -54 116 -44H104z", "#ffe89a", k=2) + yol("M-116 -56h10v12h-11z", "#e0523f", k=2)
    s += yol("M-102 -22a30 30 0 0 1 60 0M42 -22a30 30 0 0 1 60 0", _koyu(renk, .35), K, 2.5) + teker(-72, -24, 24) + teker(72, -24, 24)
    return f'<g transform="translate({x},{y}) scale({yon*w/236},{w/236})">{s}</g>'
def araba_ust(x, y, L=200, renk="#d9443a", don=0):
    """Üstten araba, burnu sağda; merkez (x,y)."""
    s = "".join(dik(a, b, 34, 12, "#2b333c", 4, k=2) for a in (-74, 44) for b in (-50, 38)) + el(4, 6, 104, 46, "#000", "none", 0, .13)
    s += yol("M-96 -30Q-94 -44-76 -45H62C88 -45 100 -32 100 0C100 32 88 45 62 45H-76Q-94 44-96 30z", renk)
    s += yol("M34 -36Q50 -20 50 0T34 36L12 30Q20 0 12 -30z", "#cfe8f4", k=2.5) + yol("M-70 -32Q-78 0-70 32L-52 27Q-56 0-52 -27z", "#cfe8f4", k=2.5) + yol("M-44 -37H6L0 -31H-46zM-44 37H6L0 31H-46z", "#cfe8f4", k=2)
    s += yol("M-48 -26H8Q15 0 8 26H-48Q-53 0-48 -26z", _acik(renk, .25), K, 1.5) + yol("M56 -30Q80 -26 90 -14M56 30Q80 26 90 14", c=_koyu(renk), k=2.5) + yol("M24 -44l-4-11h10l6 11zM24 44l-4 11h10l6-11z", renk, k=2)
    s += yol("M80 -40Q92 -34 95 -22L86 -26zM80 40Q92 34 95 22L86 26z", "#fff2b8", k=2) + yol("M-96 -36h7v14h-7zM-96 22h7v14h-7z", "#8f1d17", k=1.5)
    return g(s, x, y, L / 200, don)
def makara(x, y, r=30, renk="#d9a441"):
    return el(x, y, r, renk=renk, k=3.5) + el(x, y, r * .76, renk=_acik(renk, .35), k=2) + "".join(el(x + r * .46 * math.cos(a), y + r * .46 * math.sin(a), r * .15, renk=renk, k=1.5) for a in (i * math.pi / 2 + .78 for i in range(4))) + el(x, y, r * .2, renk="#56616c", k=2)
def makara_masa(xk, yu, r=28, yon=1, renk="#d9a441", mt=34, hy=None):
    """Masa kenarına (xk) mengeneli makara. yu: tabla üstü. İp yüksekliği yu-... = merkez - r. (svg, mx, my) döndürür."""
    mx, my = xk + yon * (r + 14), yu - 14 if hy is None else yu - hy + r  # hy: ipin tabladan yüksekliği
    s = yol(f"M{xk-yon*46} {yu-12}H{xk+yon*8}V{yu+mt+24}H{xk-yon*34}V{yu+mt+10}H{xk-yon*6}V{yu}H{xk-yon*46}z", "#6b7782") + dik(xk - yon * 28 - 5, yu + mt - 2, 10, 40, "#aab4bc", 2, k=2) + dik(xk - yon * 28 - 15, yu + mt + 36, 30, 8, "#4a5560", 3, k=2)
    s += yol(f"M{xk+yon*4} {yu+8}L{mx} {my}", c=K, k=14) + yol(f"M{xk+yon*4} {yu+8}L{mx} {my}", c="#8b98a4", k=8)
    return s + makara(mx, my, r, renk), mx, my
def tahta(x1, x2, y, h=34, renk="#c99a6b", ayak=None, ak=30, ic=46):
    """Yandan masa tablası (ayak: ayakların indiği y)."""
    s = ""
    if ayak: s += "".join(dik(a, y + h - 2, ak, ayak - y - h, _koyu(renk, .86)) for a in (x1 + ic, x2 - ic - ak)) + dik(x1 + ic, y + h - 2, x2 - x1 - 2 * ic, 22, _koyu(renk, .8), k=2.5)
    n = int((x2 - x1) / 210); s += dik(x1, y, x2 - x1, h, renk, 4) + dik(x1 + 3, y + 3, x2 - x1 - 6, 7, "#fff", c="none", k=0, op=.3)
    return s + "".join(yol(f"M{x1+30+i*210} {y+h*.6}q50-8 90 0t70-1", c=_koyu(renk, .75), k=2, op=.6) for i in range(n))
def ip(p, k=4, c="#7a4a2a"): return yol("M" + "L".join(f"{a} {b}" for a, b in p), c=c, k=k)
def dino(x, y, L=300, d=.3, yon=1, renk="#f1c40f", w=50, cek=36, cift=False):
    """Yatay yaylı dinamometre: halka (x,y), gövde yon yönünde. d: ölçeğin 0-1 değeri. Çengel ucu dino_uc()."""
    r = w / 2; x0 = 58; sf = L * .24; sk = L * .66; p = x0 + sf + sk * d; n = 9; son = x0 + L
    s = cizgi(p, 0, p + L * .8 + cek - 13, 0, "#6b7782", 7) + (yol("M22 0a13 13 0 1 0-13 13", c=K, k=8) + yol("M22 0a13 13 0 1 0-13 13", c="#8b98a4", k=4) + cizgi(22, 0, 34, 0, K, 8) if cift else el(18, 0, 15, renk="none", k=6)) + dik(32, -7, 26, 14, "#8b98a4", 2, k=2.5) + dik(x0, -r, L, w, "#f6fbfd", 8, k=4)
    h = (p - x0 - 10) / n; dd = f"M{x0} 0h6"
    for i in range(n): dd += f"q{h*.25:.1f} {-r*1.05:.1f} {h*.5:.1f} 0t{h*.5:.1f} 0"
    s += yol(dd, c=K, k=5) + yol(dd, c="#9fb0bc", k=2.4) + cizgi(p, 0, son - 4, 0, "#9fb0bc", 6)
    s += "".join(cizgi(x0 + sf + sk * i / 10, r - 3, x0 + sf + sk * i / 10, r - (17 if i % 5 == 0 else 11), K, 2.2) for i in range(11)) + dik(p - 4, -r + 4, 8, w - 8, "#d63a2f", 2, k=1.5)
    s += dik(x0 - 4, -r - 3, 18, w + 6, renk, 4) + dik(son - 10, -r - 3, 14, w + 6, renk, 4) + cizgi(x0 + 22, -r + 8, son - 20, -r + 8, "#fff", 4, op=.7)
    q = p + L * .8 + cek; s += yol(f"M{q-15} 0h4a13 13 0 1 1-13 13", c=K, k=8) + yol(f"M{q-15} 0h4a13 13 0 1 1-13 13", c="#8b98a4", k=4)
    return f'<g transform="translate({x},{y}) scale({yon},1)">{s}</g>'
def dino_uc(L=300, d=.3, cek=36): return 58 + L * .24 + L * .66 * d + L * .8 + cek + 2   # halkadan çengelin dışına uzaklık
def pullar(x, y, n, w=74, k=20, kanca=46):
    """Çengelde n metal pul (yandan, ayrı ayrı sayılır); (x,y) ipin ucu."""
    s = yol(f"M{x} {y}v{kanca-6}", c="#56616c", k=6) + el(x, y + 4, 7, renk="none", c="#56616c", k=4); H = n * (k + 4)
    s += cizgi(x, y + kanca - 6, x, y + kanca + H + 4, "#56616c", 6) + "".join(dik(x - w / 2, y + kanca + i * (k + 4), w, k, "#c3ccd3", 5) + cizgi(x - w / 2 + 8, y + kanca + i * (k + 4) + 6, x + w / 2 - 20, y + kanca + i * (k + 4) + 6, "#fff", 3) for i in range(n))
    return s + dik(x - w * .32, y + kanca + H, w * .64, 10, "#56616c", 4)
def makas(x, y, b=1, don=0, aci=16):
    """Açık makas; uçlar sağa bakar, (x,y) ağzın içi (kesme noktası)."""
    bic = yol("M-150 -9L-8 -4Q0 -1-10 4L-150 9z", "#cfd8de") + cizgi(-140, 4, -20, 2, "#fff", 3)
    sap = yol("M-150 -9C-180 -14-200 -18-216 -28L-210 6C-190 10-170 10-150 9z", "#d9463d") + el(-244, -16, 38, 28, "#d9463d") + el(-244, -16, 23, 15, "#ffffff")
    s = g(g(bic, 150, 0) + g(f'<g transform="scale(1,-1)">{sap}</g>', 150, 0), -110, 0, 1, aci) + g(g(f'<g transform="scale(1,-1)">{bic}</g>', 150, 0) + g(sap, 150, 0), -110, 0, 1, -aci)
    return g(s + el(-110, 0, 9, renk="#8b98a4"), x, y, b, don)
def bilye(x, y, r=16, renk="#3f86d0"):
    d, u = grad("#ffffff", _koyu(renk), "r", renk); return d + el(x, y, r, renk=u, k=2.2)
def kitap(x, y, w=190, h=26, renk="#c0563f", yon=1):  # yatık kitap; (x,y) taban ortası
    s = dik(-w / 2, -h, w, h, renk, 4) + dik(-w / 2 + 16, -h + 5, w - 14, h - 10, "#fbf6e8", 1, k=2) + "".join(cizgi(-w / 2 + 20, -h + 5 + (h - 10) * i / 3, w / 2 - 2, -h + 5 + (h - 10) * i / 3, "#b9b09a", 1.2) for i in (1, 2))
    return f'<g transform="translate({x},{y}) scale({yon},1)">{s}</g>'
def yayh(x1, x2, y, w=70, n=10, k=8, c="#9aa7b1"):
    """Yatay sarmal yay; n sarım, x1-x2 arası."""
    h = (x2 - x1 - 20) / n; d = f"M{x1} {y}h10"
    for i in range(n): d += f"C{x1+10+h*(i+.1):.1f} {y-w*.72} {x1+10+h*(i+.6):.1f} {y-w*.72} {x1+10+h*(i+.55):.1f} {y}S{x1+10+h*(i+.75):.1f} {y+w*.72} {x1+10+h*(i+1):.1f} {y}"
    d += "h10"; return yol(d, c=K, k=k + 5) + yol(d, c=c, k=k) + yol(d, c="#e3e9ed", k=k * .3)
def ters(s, x): return f'<g transform="translate({2*x},0) scale(-1,1)">{s}</g>'
def oyuncak_kamyon(x, y, w=240, renk="#d9443a", yuk=""):
    """Açık kasalı oyuncak kamyon; ön ucu x+w/2, bağlama yüksekliği ~w*.16. yuk: kasa tabanı (0,0) yerel SVG."""
    s = golge(0, 2, 118) + g(yuk, -48, -50) + yol("M-118 -98H-110V-52H16V-98H24V-42H-118z", "#f2c21c", k=3.5) + dik(-112, -80, 130, 34, "#f2c21c", 2) + "".join(cizgi(-92 + i * 22, -76, -92 + i * 22, -50, "#c9970c", 3) for i in range(5))
    s += yol("M32 -30V-112Q32 -120 40 -120H72Q82 -120 88 -108L100 -76Q118 -72 118 -58V-26H32z", renk, k=3.5) + yol("M46 -108H70Q76 -108 80 -98L87 -76H46z", "#d9eef8", k=2.5) + yol("M50 -80l10-20", c="#fff", k=4) + dik(-116, -44, 236, 16, "#4a5560", 3) + dik(104, -62, 13, 13, "#ffe89a", 2, k=2)
    s += teker(-76, -22, 22) + teker(-18, -22, 22) + teker(74, -22, 22)
    return g(s, x, y, w / 236)
def serce(x, y, b=1, yon=1):
    """Tünemiş serçe; (x,y) ayakların bastığı yer, yon=1 sağa bakar."""
    s = cizgi(-6, 0, -4, -24, "#8a5a36", 5) + cizgi(10, 0, 8, -24, "#8a5a36", 5) + yol("M-14 0H4M2 0H22", c="#8a5a36", k=4)
    s += yol("M-46 -46L-112 -30L-108 -16L-40 -28z", "#6e4a30") + yol("M-104 -24L-52 -38", c="#3d291a", k=2)
    s += yol("M-62 -48C-56 -84-20 -104 14 -112C20 -142 72 -146 76 -108C78 -86 62 -76 54 -58C44 -28 14 -14-10 -16C-38 -18-58 -30-62 -48z", "#e6d8c2")
    s += yol("M14 -112C20 -142 72 -146 76 -110C62 -118 48 -112 40 -104C24 -96 8 -92-8 -84C-26 -76-44 -62-62 -48C-56 -84-20 -104 14 -112z", "#a9683c") + yol("M22 -122C34 -138 60 -138 70 -122C54 -128 38 -126 22 -122z", "#7f8a92", k=2)
    s += yol("M58 -94C70 -94 72 -84 60 -72C54 -66 46 -70 46 -80Q48 -92 58 -94z", "#3b2f28", k=2) + yol("M75 -114L96 -104L75 -98z", "#4a4038", k=2.5) + el(58, -110, 5, renk="#1c1c1c", c="#fff", k=2)
    s += yol("M-70 -36C-56 -74-26 -86 2 -80C14 -60-6 -40-34 -38Q-54 -36-70 -36z", "#8a5230") + yol("M-56 -44Q-30 -46-4 -64M-46 -54Q-26 -58-4 -72M-22 -42Q-4 -48 4 -62", c="#4d2c18", k=3) + yol("M-10 -80Q-2 -70-8 -58", c="#f6ead6", k=5)
    return f'<g transform="translate({x},{y}) scale({b*yon},{b})">{s}</g>'
