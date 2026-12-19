"""Y.4.2.1 yeniden yazım görselleri (19.12.2026) — her görsel tek soruda; yazılar kodla, DejaVu Sans.
Çalıştır: python3 -I pilot_sahneler.py [P01 P02 ...]
"""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/vektor_cizim")
os.environ.setdefault("VK_PNG_PALET", "0")
from vektorkit import Sahne, P
from vektorkit.kutuphane import parca, dizin
import vektorkit.core as _vc
from vektorkit.core import line, f
from vektorkit.parcalar import kirp, cerceve

def _sifir(fn):
    def g(*a, sw=None, extra="", **kw):
        if sw == 0: extra = (extra + ' stroke-opacity="0"').strip()
        return fn(*a, sw=sw, extra=extra, **kw)
    return g
rect, circle, ellipse, path, poly = _sifir(_vc.rect), _sifir(_vc.circle), _sifir(_vc.ellipse), _sifir(_vc.path), _sifir(_vc.poly)

KLASOR = os.path.dirname(os.path.abspath(__file__))
KOD = "Y.4.2.1"
FONT = "DejaVu Sans"
K = P["kontur"]
KAGIT = "#FFFDF6"
D = dizin()
GORSELLER = {}
def gorsel(fn):
    GORSELLER[fn.__name__] = fn; return fn

# ------------------------------------------------------------------ yazı
def _esc(t): return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def yazi(x, y, t, boy=44, renk=None, kalin=False, hiza="middle"):
    a = {"middle": "middle", "sol": "start", "sag": "end"}.get(hiza, hiza)
    kw = 'font-weight="bold"' if kalin else ""
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{FONT}" font-size="{f(boy)}" fill="{renk or K}" '
            f'text-anchor="{a}" {kw}>{_esc(t)}</text>')

def sar(metin, w, boy):
    n = max(4, int(w / (boy * 0.58)))
    satir, out = "", []
    for k in str(metin).split():
        if len(satir) + len(k) + (1 if satir else 0) <= n: satir = (satir + " " + k).strip()
        else:
            if satir: out.append(satir)
            satir = k
    if satir: out.append(satir)
    return out

def cok_satir(x, y, metin, w, boy=44, renk=None, kalin=False, hiza="middle", aralik=1.2):
    ls = sar(metin, w, boy)
    return "".join(yazi(x, y + i * boy * aralik, l, boy, renk, kalin, hiza) for i, l in enumerate(ls))

def kutu_yazi(x, y, w, h, metin, boy=44, dolgu=None, renk=None, kalin=False, rx=14, sw=3, hiza="middle", pad=22):
    ls = sar(metin, (w - 2 * pad) * (0.9 if kalin else 1), boy)
    top = len(ls) * boy * 1.2
    y0 = y + (h - top) / 2 + boy * 0.85
    xx = x + w / 2 if hiza == "middle" else x + pad
    o = rect(x, y, w, h, dolgu or P["beyaz"], rx=rx, sw=sw) if dolgu != "yok" else ""
    return o + "".join(yazi(xx, y0 + i * boy * 1.2, l, boy, renk, kalin, hiza) for i, l in enumerate(ls))

def balon(x, y, w, h, kx, ky, dolgu=None):
    d = dolgu or P["beyaz"]
    if kx < x or kx > x + w:
        sol = kx < x; ex = x if sol else x + w
        cy = min(max(ky, y + 45), y + h - 45)
        return (rect(x, y, w, h, d, rx=min(36, h / 3), sw=3) +
                f'<polygon points="{f(ex)},{f(cy-22)} {f(ex)},{f(cy+22)} {f(kx)},{f(ky)}" fill="{d}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>' +
                rect(ex - (1 if sol else 5), cy - 19, 6, 38, d, sw=0))
    cx = min(max(kx, x + 60), x + w - 60)
    alt = ky > y + h
    taban = y + h if alt else y
    return (rect(x, y, w, h, d, rx=min(36, h / 3), sw=3) +
            f'<polygon points="{f(cx-24)},{f(taban)} {f(cx+24)},{f(taban)} {f(kx)},{f(ky)}" fill="{d}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>' +
            rect(cx - 21, taban - (5 if alt else 1), 42, 6, d, sw=0))

def balon_yazi(x, y, w, h, kx, ky, metin, boy=44, dolgu=None):
    return balon(x, y, w, h, kx, ky, dolgu) + kutu_yazi(x, y, w, h, metin, boy, dolgu="yok")

def etiket(x, y, metin, boy=42, dolgu=None, renk=None, kalin=True, pad=16):
    w = len(metin) * boy * 0.62 + 2 * pad; h = boy * 1.45
    return rect(x - w / 2, y - h / 2, w, h, dolgu or P["acik_sari"], rx=10, sw=2.5) + yazi(x, y + boy * 0.36, metin, boy, renk, kalin)

def serit(x, y, w, metin, renk=None, boy=50, h=84):
    return rect(x, y, w, h, renk or P["lacivert"], rx=16, sw=0) + yazi(x + w / 2, y + h / 2 + boy * 0.36, metin, boy, P["beyaz"], kalin=True)

def tik(x, y, s=1.0, renk=None):
    return f'<path d="M{f(x-22*s)},{f(y)} L{f(x-6*s)},{f(y+18*s)} L{f(x+24*s)},{f(y-20*s)}" fill="none" stroke="{renk or P["koyu_yesil"]}" stroke-width="{f(9*s)}" stroke-linecap="round" stroke-linejoin="round"/>'

def carpi(x, y, s=1.0, renk=None):
    r = renk or P["kirmizi"]; d = 18 * s
    return (f'<path d="M{f(x-d)},{f(y-d)} L{f(x+d)},{f(y+d)} M{f(x+d)},{f(y-d)} L{f(x-d)},{f(y+d)}" stroke="{r}" stroke-width="{f(9*s)}" stroke-linecap="round"/>')

def tablo(x, y, kolonlar, satirlar, boy=44, sh=96, bas_renk=None, bas_yazi=None, zebra=True, hucre_renk=None, bh=None):
    """kolonlar: [(baslik, genislik)], satirlar: [[hucre,...]]; hücre 'TIK'/'CARPI'/metin. Dönüş: (svg, toplam_yükseklik)."""
    o = ""; W = sum(w for _, w in kolonlar)
    bh = bh or min(sh, 120)
    o += rect(x, y, W, bh, bas_renk or P["lacivert"], sw=3)
    cx = x
    for (b, w) in kolonlar:
        o += kutu_yazi(cx, y, w, bh, b, boy, dolgu="yok", renk=bas_yazi or P["beyaz"], kalin=True, pad=10)
        cx += w
    for i, s_ in enumerate(satirlar):
        yy = y + bh + i * sh
        cx = x
        for j, ((_, w), hc) in enumerate(zip(kolonlar, s_)):
            dol = (hucre_renk or {}).get((i, j)) or ("#F4F6F9" if zebra and i % 2 else P["beyaz"])
            o += rect(cx, yy, w, sh, dol, sw=2.5)
            if hc == "TIK": o += tik(cx + w / 2, yy + sh / 2)
            elif hc == "CARPI": o += carpi(cx + w / 2, yy + sh / 2)
            elif hc == "?": o += yazi(cx + w / 2, yy + sh / 2 + 40, "?", 110, P["kirmizi"], kalin=True)
            elif hc.startswith("?"): o += kutu_yazi(cx, yy, w, sh, hc, boy, dolgu="yok", renk=P["kirmizi"], kalin=True, pad=10)
            elif hc: o += kutu_yazi(cx, yy, w, sh, hc, boy, dolgu="yok", kalin=(j == 0), pad=10)
            cx += w
    o += rect(x, y, W, bh + len(satirlar) * sh, "none", sw=4)
    return o, bh + len(satirlar) * sh

def kisi(ad, x, y, h, ayna=False): return parca(ad, x, y, yukseklik=h, ayna=ayna)

def isimli(s, ad, x, y, h, isim, ayna=False, boy=40):
    s.ekle(kisi(ad, x, y, h, ayna), etiket(x, y - 6, isim, boy))

def arka(s, ap, W, H, x=0, y=0, opak=0.5):
    sc = max(W / D[ap]["w"], H / D[ap]["h"])
    ic = parca(ap, x + W / 2, y + H, genislik=D[ap]["w"] * sc) + rect(x, y, W, H, "#FFFFFF", sw=0, extra=f'opacity="{opak}"')
    s.ekle(kirp(f"k{len(s.ogeler)}_{x}_{y}", x, y, W, H, ic))

def panel_arka(s, ap, x, y, W, H, opak=0.5):
    arka(s, ap, W, H, x, y, opak); s.ekle(rect(x, y, W, H, "none", sw=4))

def kagit(x, y, w, h, renk=KAGIT, rx=10):
    return rect(x + 9, y + 9, w, h, "#CFC9BB", rx=rx, sw=0) + rect(x, y, w, h, renk, rx=rx, sw=3)

def raptiye(x, y, renk=None): return circle(x, y, 13, renk or P["kirmizi"], sw=2.5)

def tabela(x, y, w, h, baslik, satirlar, boy=44, renk=None, direk=0, numarali=False, bas_boy=48):
    """Tabela: (x,y) sol üst. direk>0 ise altında direk(ler)."""
    r = renk or P["koyu_yesil"]
    o = ""
    if direk:
        o += rect(x + w * 0.2 - 12, y + h - 10, 24, direk, P["koyu_gri"], sw=2.5) + rect(x + w * 0.8 - 12, y + h - 10, 24, direk, P["koyu_gri"], sw=2.5)
    o += rect(x, y, w, h, P["beyaz"], rx=18, sw=5, extra=f'style="stroke:{r}"')
    o += rect(x, y, w, 90, r, rx=18, sw=0) + rect(x, y + 60, w, 30, r, sw=0)
    o += yazi(x + w / 2, y + 62, baslik, bas_boy, P["beyaz"], kalin=True)
    yy = y + 120
    for i, s_ in enumerate(satirlar):
        m = (f"{i+1}. " if numarali else "") + s_
        ls = sar(m, w - 50, boy)
        for l in ls:
            o += yazi(x + 28, yy + boy * 0.8, l, boy, hiza="sol"); yy += boy * 1.22
        yy += boy * 0.35
    return o

def dijital_saat(x, y, metin, w=250, h=110, boy=64):
    return (rect(x, y, w, h, "#2E3440", rx=16, sw=3) + rect(x + 10, y + 10, w - 20, h - 20, "#1B2A22", rx=10, sw=0) +
            yazi(x + w / 2, y + h / 2 + boy * 0.36, metin, boy, "#7CF29A", kalin=True))

def takvim_yapragi(x, y, ust, gun, w=220, h=230):
    return (rect(x, y, w, h, P["beyaz"], rx=12, sw=3) + rect(x, y, w, 70, P["kirmizi"], rx=12, sw=3) + rect(x + 2, y + 50, w - 4, 20, P["kirmizi"], sw=0) +
            yazi(x + w / 2, y + 52, ust, 42, P["beyaz"], kalin=True) + yazi(x + w / 2, y + 175, gun, 96, K, kalin=True))

def masa(x, y, w, h=30, bacak=150, renk=None):
    r = renk or P["ahsap"]
    return (rect(x + 25, y + h, 22, bacak, P["kahve"], sw=2.5) + rect(x + w - 47, y + h, 22, bacak, P["kahve"], sw=2.5) +
            rect(x, y, w, h, r, rx=6, sw=3))

def cop_kutusu(x, y, h=150, renk=None):
    w = h * 0.7; r = renk or P["yesil"]
    return (rect(x - w / 2, y - h, w, h, r, rx=10, sw=3) + rect(x - w / 2 - 10, y - h - 22, w + 20, 26, P["koyu_yesil"], rx=8, sw=3) +
            line(x - w * 0.2, y - h + 30, x - w * 0.2, y - 20, sw=3) + line(x + w * 0.2, y - h + 30, x + w * 0.2, y - 20, sw=3))

def bisiklet(x, y, s=1.0, renk=None):
    r = renk or P["kirmizi"]; R = 70 * s
    a, b = (x - 110 * s, y - R), (x + 110 * s, y - R)
    o = circle(a[0], a[1], R, "none", sw=8 * s) + circle(b[0], b[1], R, "none", sw=8 * s)
    o += circle(a[0], a[1], 8 * s, K, sw=0) + circle(b[0], b[1], 8 * s, K, sw=0)
    sel = (x - 30 * s, y - R - 110 * s); gid = (x + 80 * s, y - R - 130 * s); ped = (x, y - R)
    o += f'<path d="M{f(a[0])},{f(a[1])} L{f(ped[0])},{f(ped[1])} L{f(sel[0])},{f(sel[1])} Z M{f(ped[0])},{f(ped[1])} L{f(x+70*s)},{f(y-R-100*s)} L{f(sel[0])},{f(sel[1])} M{f(x+70*s)},{f(y-R-100*s)} L{f(b[0])},{f(b[1])} M{f(x+70*s)},{f(y-R-100*s)} L{f(gid[0])},{f(gid[1])}" fill="none" stroke="{r}" stroke-width="{f(12*s)}" stroke-linejoin="round" stroke-linecap="round"/>'
    o += rect(sel[0] - 35 * s, sel[1] - 14 * s, 70 * s, 18 * s, K, rx=8, sw=0) + rect(gid[0] - 10 * s, gid[1] - 8 * s, 50 * s, 14 * s, K, rx=6, sw=0)
    return o

def saksi(x, y, h=170, kuru=False):
    w = h * 0.6
    o = poly([(x - w / 2, y - h * 0.45), (x + w / 2, y - h * 0.45), (x + w * 0.38, y), (x - w * 0.38, y)], P["koyu_turuncu"], sw=3)
    yap = "#C9B458" if kuru else P["yesil"]
    for i, aci in enumerate([-40, -15, 15, 40]):
        rx_ = x + math.sin(math.radians(aci)) * h * 0.45; ry_ = y - h * 0.45 - math.cos(math.radians(aci)) * h * 0.45 * (0.6 if kuru else 1)
        o += line(x, y - h * 0.45, rx_, ry_, sw=4) + ellipse(rx_, ry_, h * 0.12, h * 0.07, yap, sw=2.5, extra=f'transform="rotate({aci} {f(rx_)} {f(ry_)})"')
    return o

def ok(x1, y1, x2, y2, renk=None, k=8, uc=30):
    r = renk or P["koyu_gri"]; a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - uc * math.cos(a), y2 - uc * math.sin(a)
    p1 = (bx + uc * 0.6 * math.sin(a), by - uc * 0.6 * math.cos(a)); p2 = (bx - uc * 0.6 * math.sin(a), by + uc * 0.6 * math.cos(a))
    return (f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(bx)}" y2="{f(by)}" stroke="{r}" stroke-width="{k}" stroke-linecap="round"/>'
            f'<polygon points="{f(x2)},{f(y2)} {f(p1[0])},{f(p1[1])} {f(p2[0])},{f(p2[1])}" fill="{r}"/>')

def ikon(ad, cx, cy, h): return parca(ad, cx, cy, yukseklik=h, capa="merkez")

def sahne_bitir(s): return s

# ================================================================== GÖRSELLER (TEST)
@gorsel
def P01():
    """Sınıf sözleşmesi panosu; son satır sorumluluk boş (?)."""
    s = Sahne(1600, 1120)
    arka(s, "ap_sinif", 1600, 1120, opak=0.55)
    s.ekle(rect(300, 30, 1080, 1060, P["mantar"], rx=18, sw=4), rect(322, 52, 1036, 1016, "#DDB98A", rx=10, sw=2))
    s.ekle(serit(360, 70, 960, "4-B Sınıf Sözleşmemiz", P["koyu_turuncu"], 52, 92))
    t, th = tablo(350, 200, [("Haklarımız", 490), ("Sorumluluklarımız", 490)],
                  [["Derste söz alarak konuşmak", "Konuşan arkadaşımı dinlemek"],
                   ["Kütüphaneden kitap ödünç almak", "Kitabı zamanında geri getirmek"],
                   ["Teneffüste sınıf topuyla oynamak", "?"]], boy=44, sh=250, bas_renk=P["koyu_yesil"], bh=100)
    s.ekle(t)
    for xx in (360, 1320): s.ekle(raptiye(xx, 210))
    isimli(s, "ogrt_k_yan_gosteren", 150, 1100, 700, "Öğretmen")
    s.ekle(kisi("ayse_on_duz", 1490, 1110, 420), etiket(1490, 1086, "Ayşe"))
    return s

@gorsel
def P02():
    """Kerem'in kütüphane ödünç kartı."""
    s = Sahne(1600, 1050)
    arka(s, "ap_kutuphane", 1600, 1050, opak=0.6)
    s.ekle(kagit(60, 40, 1480, 760))
    s.ekle(serit(60, 40, 1480, "Okul Kütüphanesi · Ödünç Kartı", P["mor"], 50, 92))
    s.ekle(yazi(110, 190, "Öğrenci: Kerem (4-A)", 46, kalin=True, hiza="sol"))
    t, th = tablo(100, 230, [("Kitap", 380), ("Alış günü", 320), ("Son iade günü", 360), ("Getirdiği gün", 340)],
                  [["Küçük Prens", "2 Ekim", "9 Ekim", "8 Ekim"],
                   ["Pinokyo", "10 Ekim", "17 Ekim", "24 Ekim"],
                   ["Heidi", "25 Ekim", "1 Kasım", "1 Kasım"]], boy=44, sh=120, bas_renk=P["mor"])
    s.ekle(t)
    s.ekle(masa(300, 900, 1000, 34, 140))
    s.ekle(parca("kitap_yigini", 1150, 902, yukseklik=150), parca("kitap_acik", 520, 902, yukseklik=90))
    return s

@gorsel
def P03():
    """Park tabelası ve parkı kullanan çocuklar."""
    s = Sahne(1600, 1000)
    arka(s, "ap_park", 1600, 1000, opak=0.35)
    s.ekle(tabela(30, 50, 740, 330, "Bu park hepimizin!", ["Çöpünü çöp kutusuna at.", "Çiçekleri koparma.", "Salıncakta sıranı bekle."], 44, numarali=True, direk=520))
    s.ekle(parca("top_oyuncak", 1010, 960, yukseklik=110))
    isimli(s, "kerem_yan_yuruyen", 850, 975, 470, "Kerem")
    isimli(s, "yusuf_yan_duz", 1180, 975, 470, "Yusuf", ayna=True)
    s.ekle(cop_kutusu(1500, 960, 190))
    isimli(s, "ayse_yan_duz", 1370, 975, 470, "Ayşe")
    return s

@gorsel
def P04():
    """Dört öğrencinin özgürlük üzerine sözleri (Kerem'inki sınırı yok sayıyor)."""
    s = Sahne(1600, 1200)
    arka(s, "ap_sinif", 1600, 1200, opak=0.55)
    veri = [("ece_on_duz", "Ece", "Özgürlüğümü kullanırken başkalarını da düşünürüm."),
            ("kerem_on_duz", "Kerem", "Özgürüm; derste istediğim an bağırabilirim."),
            ("ayse_on_duz", "Ayşe", "Her hakkımız bize bir sorumluluk da verir."),
            ("yusuf_on_duz", "Yusuf", "Kurallar hepimizin haklarını korur.")]
    for i, (pa, isim, m) in enumerate(veri):
        kx = 110 + (i % 2) * 800; cy = 565 + (i // 2) * 590
        s.ekle(kisi(pa, kx, cy, 420), etiket(kx, cy - 4, isim))
        s.ekle(balon_yazi(kx + 115, cy - 530, 570, 260, kx + 55, cy - 360, m, 44))
    return s

@gorsel
def P05():
    """Sütun grafiği: günlere göre iade edilen kitap (toplam 20 / 24)."""
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 5.6), dpi=200)
    gun = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"]; v = [5, 3, 6, 2, 4]
    ax.bar(gun, v, color=P["mavi"], edgecolor=K, linewidth=1.5, width=0.6)
    ax.set_ylim(0, 7); ax.set_yticks(range(0, 8))
    ax.set_ylabel("İade edilen kitap", fontsize=17, fontweight="bold")
    ax.set_title("4-A Sınıf Kütüphanesi\nBu hafta iade edilen kitaplar", fontsize=19, fontweight="bold", pad=12)
    ax.text(4.35, 6.75, "Bu hafta ödünç alınan: 24 kitap", fontsize=16, fontweight="bold", ha="right", va="top",
            bbox=dict(boxstyle="round,pad=0.4", fc="#FBE38E", ec=K, lw=1.5))
    ax.tick_params(axis="x", labelsize=16); ax.tick_params(axis="y", labelsize=17)
    ax.grid(axis="y", color="#C5CAD2", linewidth=1.2); ax.set_axisbelow(True)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(KLASOR, f"{KOD}_P05.png"), facecolor="white"); plt.close(fig)

@gorsel
def P06():
    """Önce/sonra: saat 15.00 oyuncaklar dağınık, 16.00 kutuda."""
    s = Sahne(1600, 900)
    for i, (x, saat) in enumerate([(20, "15.00"), (820, "16.00")]):
        panel_arka(s, "ap_salon", x, 20, 760, 860, opak=0.35)
        s.ekle(dijital_saat(x + 490, 40, saat, 240, 100, 58))
        if i == 0:
            s.ekle(kisi("ece_yan_oturan", x + 230, 850, 360))
            for ad, xx, h in [("top_oyuncak", 470, 95), ("bebek_oyuncak", 600, 140), ("lego", 120, 80), ("oyuncak_araba2", 420, 75), ("ip_atlama", 650, 90)]:
                s.ekle(parca(ad, x + xx, 860 if ad != "lego" else 870, yukseklik=h))
        else:
            s.ekle(rect(x + 380, 700, 320, 160, P["mavi"], rx=10, sw=3), rect(x + 370, 690, 340, 30, P["lacivert"], rx=8, sw=3))
            s.ekle(parca("top_oyuncak", x + 450, 705, yukseklik=80), parca("bebek_oyuncak", x + 560, 705, yukseklik=110), parca("ucurtma", x + 650, 705, yukseklik=90))
            s.ekle(kisi("ece_on_duz", x + 200, 860, 470))
    return s

@gorsel
def P07():
    """Kantin sırası; Kerem öne geçmeye çalışıyor."""
    s = Sahne(1600, 1050)
    arka(s, "ap_okul_bahce", 1600, 1050, opak=0.5)
    s.ekle(parca("kantin_tezgah", 1330, 1020, yukseklik=430))
    s.ekle(tabela(1060, 40, 520, 250, "Kantin", ["Lütfen sıranızı bekleyiniz."], 46, renk=P["koyu_turuncu"]))
    for i, (ad, isim) in enumerate([("ayse_yan_duz", "Ayşe"), ("ece_yan_duz", "Ece"), ("yusuf_yan_duz", "Yusuf")]):
        x = 720 - i * 250
        isimli(s, ad, x, 1030, 470, isim)
    isimli(s, "kerem_yan_yuruyen", 940, 1030, 470, "Kerem")
    s.ekle(balon_yazi(380, 60, 600, 200, 930, 560, "Acelem var, en öne geçeyim!", 46))
    return s

@gorsel
def P08():
    """Kütüphane: Kerem ile Yusuf maçı konuşuyor, Ayşe çalışamıyor; 'Sessiz okuma alanı'."""
    s = Sahne(1600, 1100)
    arka(s, "ap_kutuphane", 1600, 1100, opak=0.5)
    s.ekle(tabela(1060, 30, 510, 200, "Sessiz Okuma Alanı", [], 46, renk=P["mor"], bas_boy=44).replace('height="200"', 'height="96"'))
    s.ekle(masa(680, 820, 420, 34, 230))
    s.ekle(kisi("ayse_yan_oturan", 1100, 1080, 440, ayna=True), etiket(1150, 1060, "Ayşe"))
    s.ekle(parca("kitap_acik", 900, 824, yukseklik=70))
    isimli(s, "kerem_yan_duz", 180, 1080, 500, "Kerem")
    isimli(s, "yusuf_yan_duz", 450, 1080, 500, "Yusuf", ayna=True)
    s.ekle(balon_yazi(20, 40, 430, 200, 190, 570, "Dünkü maçı izledin mi?", 44))
    s.ekle(balon_yazi(470, 40, 520, 200, 450, 570, "Evet! O gol harikaydı!", 44))
    s.ekle(balon_yazi(1010, 300, 560, 200, 1130, 640, "Sunumuma hiç çalışamıyorum...", 44))
    return s

def aday_karti(x, y, w, h, ad_parca, isim, vaat, renk):
    o = rect(x, y, w, h, P["beyaz"], rx=16, sw=3) + rect(x, y, w, 80, renk, rx=16, sw=3) + rect(x + 2, y + 50, w - 4, 30, renk, sw=0)
    o += yazi(x + w / 2, y + 58, isim, 48, P["beyaz"], kalin=True)
    o += rect(x + 30, y + 100, w - 60, 300, P["acik_mavi"], rx=10, sw=2.5)
    o += kirp(f"ak{x}", x + 30, y + 100, w - 60, 300, parca(ad_parca, x + w / 2, y + 100 + 560, yukseklik=560))
    o += kutu_yazi(x + 10, y + 410, w - 20, h - 420, f"“{vaat}”", 44, dolgu="yok", pad=14)
    return o

@gorsel
def P09():
    """Sınıf başkanlığı seçim panosu: üç adayın vaatleri, oy sandığı."""
    s = Sahne(1600, 1150)
    s.ekle(rect(20, 20, 1560, 1110, P["mantar"], rx=18, sw=4))
    s.ekle(serit(120, 45, 1360, "4-B Sınıf Başkanlığı Seçimi", P["lacivert"], 52, 92))
    for i, (pa, isim, v, r) in enumerate([("ece_on_duz", "Ece", "Sınıf kitaplığı için kitap toplama kampanyası yapacağım.", P["kirmizi"]),
                                          ("yusuf_on_duz", "Yusuf", "Teneffüsleri bir saate çıkaracağım.", P["mavi"]),
                                          ("ayse_on_duz", "Ayşe", "Sınıf temizliği için nöbet çizelgesi hazırlayacağım.", P["koyu_yesil"])]):
        x = 60 + i * 510
        s.ekle(aday_karti(x, 170, 460, 780, pa, isim, v, r), raptiye(x + 230, 182))
    s.ekle(rect(700, 990, 200, 120, P["acik_mavi"], rx=8, sw=3), rect(750, 985, 100, 14, K, rx=4, sw=0), yazi(800, 1068, "OY", 50, P["lacivert"], kalin=True))
    return s

@gorsel
def P10():
    """Nöbet çizelgesi ve kuruyan saksı."""
    s = Sahne(1600, 1000)
    arka(s, "ap_sinif", 1600, 1000, opak=0.6)
    s.ekle(kagit(20, 40, 1200, 720))
    s.ekle(serit(20, 40, 1200, "Sınıf Nöbet Çizelgesi", P["koyu_turuncu"], 50, 92))
    t, _ = tablo(45, 160, [("Gün", 270), ("Nöbetçi", 230), ("Görev", 650)],
                 [["Pazartesi", "Ece", "Tahtayı silmek"], ["Salı", "Kerem", "Saksıları sulamak"],
                  ["Çarşamba", "Ayşe", "Sınıfı havalandırmak"], ["Perşembe", "Yusuf", "Kitaplığı düzenlemek"]], boy=44, sh=112, bas_renk=P["koyu_turuncu"])
    s.ekle(t)
    s.ekle(rect(1220, 760, 360, 30, P["ahsap"], rx=6, sw=3), saksi(1310, 760, 200, kuru=True), saksi(1490, 760, 200, kuru=True))
    s.ekle(takvim_yapragi(1250, 300, "Bugün", "Çarşamba", 330, 230).replace('font-size="96"', 'font-size="60"').replace('y="475"', 'y="460"'))
    return s

@gorsel
def P11():
    """Ayşe'nin kedi bakım çizelgesi (kum kabı aksamış)."""
    s = Sahne(1600, 1050)
    arka(s, "ap_salon", 1600, 1050, opak=0.6)
    s.ekle(kagit(30, 30, 1180, 760))
    s.ekle(serit(30, 30, 1180, "Pamuk'un Bakım Çizelgesi", P["mor"], 50, 92))
    T, C = "TIK", "CARPI"
    t, _ = tablo(55, 150, [("Görev", 400), ("Pzt", 150), ("Salı", 150), ("Çar", 150), ("Per", 150), ("Cuma", 150)],
                 [["Mama vermek", T, T, T, T, T], ["Su kabını doldurmak", T, T, T, T, T], ["Kum kabını temizlemek", T, C, C, C, C],
                  ["Tüylerini taramak", T, "", T, "", T]], boy=42, sh=140, bas_renk=P["mor"])
    s.ekle(t)
    s.ekle(parca("kedi", 1480, 1030, yukseklik=260))
    s.ekle(kisi("ayse_yan_duz", 1320, 1040, 470), etiket(1320, 1020, "Ayşe"))
    s.ekle(yazi(70, 1000, "Boş kutu: O gün yapılması gerekmiyor.", 42, hiza="sol"))
    return s

@gorsel
def P12():
    """Eşleştirme kartları: haklar (1-3) ↔ sorumluluklar (a-c)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(10, 10, 1580, 980, "#2F5D50", rx=18, sw=4), rect(30, 30, 1540, 940, "#3B6E5F", rx=12, sw=2))
    sol = [("1", "Eğitim hakkı", "okul"), ("2", "Sağlık hakkı", "doktor_on_duz"), ("3", "Oyun hakkı", "top_oyuncak")]
    sag = [("a", "Oyuncaklarını arkadaşlarıyla paylaşmak"), ("b", "Derse hazırlıklı gelmek"), ("c", "Dişlerini her gün fırçalamak")]
    for i, (n, ad, ik) in enumerate(sol):
        y = 70 + i * 300
        s.ekle(rect(70, y, 620, 260, P["beyaz"], rx=16, sw=3), circle(130, y + 60, 40, P["lacivert"], sw=0), yazi(130, y + 78, n, 50, P["beyaz"], kalin=True))
        s.ekle(ikon(ik, 240, y + 150, 170), yazi(345, y + 165, ad, 46, kalin=True, hiza="sol"))
    for i, (n, ad) in enumerate(sag):
        y = 70 + i * 300
        s.ekle(rect(830, y, 700, 260, P["acik_sari"], rx=16, sw=3), circle(890, y + 60, 40, P["koyu_turuncu"], sw=0), yazi(890, y + 78, n, 50, P["beyaz"], kalin=True))
        s.ekle(kutu_yazi(940, y + 30, 570, 200, ad, 46, dolgu="yok"))
    return s

@gorsel
def P13():
    """Gezi izin formu + takvim 12 Kasım; Ece formu öğretmene veriyor."""
    s = Sahne(1600, 1150)
    arka(s, "ap_sinif", 1600, 1150, opak=0.6)
    s.ekle(kagit(30, 30, 980, 1090))
    s.ekle(serit(30, 30, 980, "Gezi İzin Formu", P["lacivert"], 52, 92))
    satir = [("Öğrenci:", "Ece (4-A)"), ("Gezi yeri:", "Bilim Merkezi"), ("Gezi günü:", "14 Kasım"), ("Formu son teslim günü:", "10 Kasım")]
    y = 200
    for a, b in satir:
        s.ekle(yazi(70, y, a, 44, kalin=True, hiza="sol"))
        if len(a) > 12: y += 64
        s.ekle(yazi(70 if len(a) > 12 else 360, y, b, 44, hiza="sol"), line(70, y + 18, 960, y + 18, sw=1.5, extra='stroke-dasharray="6 6"'))
        y += 110
    s.ekle(yazi(70, y, "Veli onayı:", 44, kalin=True, hiza="sol")); y += 80
    s.ekle(rect(80, y - 42, 50, 50, P["beyaz"], sw=3), tik(105, y - 18, 1.2), yazi(150, y, "İzin veriyorum.", 44, hiza="sol")); y += 80
    s.ekle(rect(80, y - 42, 50, 50, P["beyaz"], sw=3), yazi(150, y, "İzin vermiyorum.", 44, hiza="sol")); y += 110
    s.ekle(yazi(70, y, "Veli imzası:", 44, kalin=True, hiza="sol"),
           path(f"M370,{y-10} C400,{y-60} 430,{y+20} 460,{y-30} S520,{y-50} 540,{y-10} S600,{y-40} 640,{y-20}", "none", sw=4, extra='style="stroke:#2B4C9A"'))
    s.ekle(masa(1230, 760, 350, 30, 340))
    s.ekle(takvim_yapragi(1350, 520, "KASIM", "12", 220, 240))
    s.ekle(kisi("ece_yan_duz", 1130, 1135, 480), etiket(1130, 1110, "Ece"))
    s.ekle(rect(1220, 650, 110, 140, KAGIT, sw=2.5, extra='transform="rotate(-12 1275 720)"'), line(1240, 690, 1300, 680, sw=3), line(1245, 720, 1305, 708, sw=3))
    return s

@gorsel
def P14():
    """Bahçeden toplanan çöp torbası sayısı (4 hafta), kampanya 2. hafta."""
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 5.8), dpi=200)
    h = ["1. hafta", "2. hafta", "3. hafta", "4. hafta"]; v = [12, 9, 5, 3]
    ax.bar(h, v, color=[P["gri"], P["yesil"], P["yesil"], P["yesil"]], edgecolor=K, linewidth=1.5, width=0.6)
    ax.set_ylim(0, 14); ax.set_yticks(range(0, 15, 2))
    ax.set_ylabel("Çöp torbası sayısı", fontsize=17, fontweight="bold")
    ax.set_title("Okul bahçesinde yerden toplanan çöp", fontsize=19, fontweight="bold", pad=12)
    ax.annotate("Kampanya\nbaşladı", xy=(1, 9.3), xytext=(2.25, 11.6), fontsize=17, fontweight="bold", ha="center",
                arrowprops=dict(arrowstyle="->", lw=2.2, color=K))
    ax.tick_params(labelsize=17); ax.grid(axis="y", color="#C5CAD2", linewidth=1.2); ax.set_axisbelow(True)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(KLASOR, f"{KOD}_P14.png"), facecolor="white"); plt.close(fig)

@gorsel
def P15():
    """İki kare: bisiklet ödünç alma ve saatinde, onarılmış teslim."""
    s = Sahne(1600, 1000)
    for i, x in enumerate((15, 810)):
        panel_arka(s, "ap_sokak", x, 15, 775, 970, opak=0.45)
        s.ekle(circle(x + 50, 65, 34, P["lacivert"], sw=0), yazi(x + 50, 82, str(i + 1), 46, P["beyaz"], kalin=True))
    # 1. kare
    s.ekle(kisi("yusuf_yan_duz", 170, 970, 430), etiket(170, 950, "Yusuf"))
    s.ekle(bisiklet(600, 975, 0.85), kisi("kerem_yan_duz", 440, 970, 430, ayna=True), etiket(440, 950, "Kerem"))
    s.ekle(balon_yazi(30, 110, 425, 300, 170, 545, "Bisikletini akşama kadar alabilir miyim?", 44))
    s.ekle(balon_yazi(470, 200, 305, 230, 450, 545, "Olur, saat 18.00'de getir.", 44))
    # 2. kare
    s.ekle(dijital_saat(1080, 40, "18.00", 230, 96, 56))
    s.ekle(bisiklet(1020, 975, 0.85), kisi("yusuf_yan_duz", 1220, 970, 430), etiket(1220, 950, "Yusuf"))
    s.ekle(kisi("kerem_yan_duz", 1480, 970, 430, ayna=True), etiket(1480, 950, "Kerem"))
    s.ekle(balon_yazi(825, 160, 440, 260, 1220, 545, "Lastiği patlamıştı, tamir ettirdim.", 44))
    s.ekle(balon_yazi(1280, 170, 300, 170, 1470, 545, "Teşekkür ederim!", 44))
    return s

@gorsel
def P16():
    """Gezi yeri oylaması sonuç tablosu; sınıf mevcudu 32."""
    s = Sahne(1600, 900)
    arka(s, "ap_sinif", 1600, 900, opak=0.55)
    s.ekle(rect(30, 30, 1160, 840, "#2F5D50", rx=18, sw=4), rect(50, 50, 1120, 800, "#3B6E5F", rx=10, sw=2))
    s.ekle(yazi(610, 140, "Gezimiz nereye olsun?", 56, P["beyaz"], kalin=True), yazi(610, 220, "Sınıf mevcudu: 32 öğrenci", 46, "#FBE38E", kalin=True))
    t, _ = tablo(110, 280, [("Gezi yeri", 600), ("Oy sayısı", 400)],
                 [["Müze", "14"], ["Hayvanat bahçesi", "9"], ["Bilim merkezi", "6"]], boy=48, sh=130, bas_renk=P["koyu_turuncu"], zebra=False)
    s.ekle(t)

    s.ekle(kisi("ogrt_e_yan_gosteren", 1380, 895, 780, ayna=True))
    return s

def yaya_isigi(x, y, kirmizi=True):
    o = rect(x - 10, y - 520, 20, 520, P["koyu_gri"], sw=2.5) + rect(x - 70, y - 720, 140, 250, "#2E3440", rx=14, sw=3)
    o += circle(x, y - 660, 50, P["kirmizi"] if kirmizi else "#5A3A3A", sw=2) + circle(x, y - 540, 50, "#3A5A3A" if kirmizi else P["yesil"], sw=2)
    # duran adam simgesi (kırmızı içinde)
    o += circle(x, y - 688, 9, P["beyaz"], sw=0) + rect(x - 13, y - 676, 26, 36, P["beyaz"], rx=6, sw=0) + rect(x - 11, y - 642, 9, 26, P["beyaz"], sw=0) + rect(x + 2, y - 642, 9, 26, P["beyaz"], sw=0)
    return o

@gorsel
def P17():
    """Yaya geçidinde kırmızı ışık: Ece bekliyor, Kerem geçmek istiyor."""
    s = Sahne(1600, 1050)
    arka(s, "ap_sokak", 1600, 1050, opak=0.3)
    s.ekle(yaya_isigi(560, 1000, True))
    s.ekle(kisi("ece_yan_duz", 300, 1000, 470), etiket(300, 980, "Ece"))
    s.ekle(kisi("kerem_yan_yuruyen", 800, 1000, 470), etiket(800, 980, "Kerem"))
    s.ekle(balon_yazi(20, 60, 560, 200, 280, 540, "Işık yeşil yansın, bekleyelim.", 44))
    s.ekle(balon_yazi(820, 80, 520, 200, 800, 540, "Yol boş, ben geçiyorum!", 44))
    return s

@gorsel
def P18():
    """Ece'nin haftalık çizelgesi (ödev/kitap/oyun)."""
    s = Sahne(1600, 1000)
    s.ekle(kagit(30, 30, 1540, 940, "#FFFBEF"))
    s.ekle(serit(30, 30, 1540, "Ece'nin Haftalık Çizelgesi", P["koyu_turuncu"], 52, 92))
    T, C = "TIK", "CARPI"
    t, _ = tablo(55, 160, [("Gün", 300), ("Ödevimi yaptım", 400), ("Kitap okudum", 400), ("Oyun oynadım", 400)],
                 [["Pazartesi", T, T, T], ["Salı", T, C, T], ["Çarşamba", C, T, T], ["Perşembe", T, T, C], ["Cuma", T, T, T]],
                 boy=44, sh=125, bas_renk=P["koyu_turuncu"])
    s.ekle(t)
    return s

def pota(x, y):
    return (rect(x - 12, y - 620, 24, 620, P["koyu_gri"], sw=2.5) + rect(x - 120, y - 780, 240, 160, P["beyaz"], rx=6, sw=4) +
            rect(x - 50, y - 700, 100, 70, "none", sw=4, extra='style="stroke:#E07A3F"') + ellipse(x, y - 630, 60, 14, "none", sw=6, extra='style="stroke:#E07A3F"'))

@gorsel
def P19():
    """Basketbol sahası kullanım çizelgesi."""
    s = Sahne(1600, 1050)
    arka(s, "ap_okul_bahce", 1600, 1050, opak=0.4)
    s.ekle(rect(0, 860, 1600, 190, "#D98C5F", sw=0), line(0, 865, 1600, 865, sw=6, extra='style="stroke:#FFFFFF"'))
    s.ekle(rect(40, 40, 760, 720, P["beyaz"], rx=18, sw=5, extra='style="stroke:#34507A"'), rect(40, 40, 760, 140, P["lacivert"], rx=18, sw=0), rect(40, 150, 760, 30, P["lacivert"], sw=0))
    s.ekle(yazi(420, 100, "Basketbol Sahası", 50, P["beyaz"], kalin=True), yazi(420, 160, "Kullanım Çizelgesi", 46, P["beyaz"], kalin=True))
    t, _ = tablo(80, 210, [("Gün", 340), ("Sınıf", 340)],
                 [["Pazartesi", "4-A"], ["Salı", "4-B"], ["Çarşamba", "4-C"], ["Perşembe", "4-D"], ["Cuma", "Tüm sınıflar"]], boy=44, sh=88, bas_renk=P["mavi"])
    s.ekle(t, rect(400, 760, 40, 120, P["koyu_gri"], sw=2.5))
    s.ekle(pota(1450, 1010))
    s.ekle(kisi("yusuf_yan_duz", 1000, 1020, 470), etiket(1000, 1000, "Yusuf"))
    s.ekle(parca("top_oyuncak", 1110, 640, yukseklik=90))
    s.ekle(kisi("kerem_yan_yukari", 1200, 1020, 470), etiket(1200, 1000, "Kerem"))
    return s

@gorsel
def P20():
    """Hastane bekleme salonu: öncelikli sandalyede Ayşe, ayakta yaşlı dede, uyarı levhası."""
    s = Sahne(1600, 1050)
    arka(s, "ap_hastane", 1600, 1050, opak=0.55)
    s.ekle(rect(560, 380, 330, 640, "#F8D2B0", rx=16, sw=3))
    s.ekle(rect(470, 120, 520, 230, P["beyaz"], rx=14, sw=5, extra='style="stroke:#E07A3F"'), rect(470, 120, 520, 70, P["koyu_turuncu"], rx=14, sw=0), rect(470, 170, 520, 20, P["koyu_turuncu"], sw=0),
           yazi(730, 172, "Öncelikli Oturma Yeri", 42, P["beyaz"], kalin=True), kutu_yazi(470, 190, 520, 160, "Yaşlılar, engelliler ve hamileler içindir.", 42, dolgu="yok", pad=20))
    s.ekle(kisi("kerem_yan_oturan", 160, 1020, 430))
    s.ekle(kisi("anne_yan_oturan", 400, 1020, 560))
    s.ekle(kisi("ayse_yan_oturan", 700, 1020, 430), etiket(690, 1000, "Ayşe"))
    s.ekle(kisi("dede_yan_duz", 1250, 1030, 620, ayna=True), etiket(1250, 1010, "Dede"))
    return s

def kova(x, y, w, h, su, maks=12, renk=None):
    o = rect(x, y - h, w, h, "#F7FBFF", rx=8, sw=4)
    sh = h * su / maks
    o += rect(x + 4, y - sh, w - 8, sh - 4, P["deniz"], rx=4, sw=0)
    for v in range(0, maks + 1, 2):
        yy = y - h * v / maks
        o += line(x + w - 40, yy, x + w, yy, sw=3) + yazi(x + w + 16, yy + 15, str(v), 42, hiza="sol")
    return o

@gorsel
def P21():
    """Diş fırçalarken su ölçümü: musluk açık 12 L, kapalı 1 L."""
    s = Sahne(1600, 1000)
    for i, (x, bas, su) in enumerate([(20, "1. gün: Musluk açık", 12), (810, "2. gün: Musluk kapalı", 1)]):
        s.ekle(rect(x, 20, 770, 960, "#F4F8FB", rx=14, sw=3), serit(x + 20, 40, 730, bas, P["mavi"] if i == 0 else P["koyu_yesil"], 46, 84))
        s.ekle(rect(x + 60, 300, 330, 60, P["beyaz"], rx=12, sw=3), rect(x + 200, 220, 40, 90, P["gri"], sw=3), rect(x + 200, 220, 120, 34, P["gri"], rx=8, sw=3))
        if i == 0: s.ekle(rect(x + 300, 254, 14, 420, P["deniz"], sw=0, extra='opacity="0.8"'))
        s.ekle(kova(x + 200, 940, 260, 400, su))
        s.ekle(yazi(x + 330, 520, "litre", 42, kalin=True))
        s.ekle(kisi("ece_yan_duz", x + 110, 950, 420), parca("dis_fircasi", x + 175, 520, yukseklik=110, aci=30))
    return s

# --- P22 park krokisi
def s_salincak(x, y, w, h):
    return (line(x + w * 0.15, y + h, x + w * 0.5, y + h * 0.1, sw=5) + line(x + w * 0.85, y + h, x + w * 0.5, y + h * 0.1, sw=5) +
            line(x + w * 0.5, y + h * 0.1, x + w * 0.5, y + h * 0.7, sw=3) + rect(x + w * 0.38, y + h * 0.7, w * 0.24, h * 0.1, P["kirmizi"], sw=2))
def s_piknik(x, y, w, h):
    return rect(x + w * 0.2, y + h * 0.3, w * 0.6, h * 0.4, P["ahsap"], rx=4, sw=3) + rect(x + w * 0.1, y + h * 0.1, w * 0.8, h * 0.12, P["kahve"], sw=2) + rect(x + w * 0.1, y + h * 0.78, w * 0.8, h * 0.12, P["kahve"], sw=2)
def s_pati(x, y, w, h):
    cx, cy = x + w / 2, y + h * 0.62
    o = ellipse(cx, cy, w * 0.2, h * 0.17, P["kahve"], sw=0)
    for dx, dy in [(-0.25, -0.2), (-0.09, -0.36), (0.09, -0.36), (0.25, -0.2)]: o += circle(cx + dx * w, cy + dy * h, w * 0.08, P["kahve"], sw=0)
    return o
def s_bisiklet(x, y, w, h):
    return f'<g transform="translate({f(x+w/2)},{f(y+h)}) scale({f(w/360)})">' + bisiklet(0, 0, 1.0, P["mavi"]) + "</g>"

def harf(x, y, h, renk=None, r=40):
    c = renk or P["kirmizi"]
    return circle(x, y, r, P["beyaz"], sw=5, extra=f'style="stroke:{c}"') + yazi(x, y + r * 0.45, h, r * 1.25, c, kalin=True)

@gorsel
def P22():
    """Mahalle parkı krokisi: K bisiklet yolu, L çocuk oyun alanı, M piknik, N köpek alanı (harfler karışık)."""
    s = Sahne(1600, 1050)
    s.ekle(rect(20, 20, 1080, 1010, "#CFE8B8", rx=10, sw=5))
    # çevre yolu (bisiklet yolu) = halka
    s.ekle(rect(60, 60, 1000, 930, "#BFC5CC", rx=60, sw=3), rect(150, 150, 820, 750, "#CFE8B8", rx=30, sw=3))
    for i in range(8): s.ekle(line(200 + i * 100, 105, 240 + i * 100, 105, sw=5, extra='style="stroke:#FFFFFF"'))
    s.ekle(rect(190, 190, 360, 300, P["kum"], rx=20, sw=3), s_salincak(260, 230, 160, 160), s_salincak(380, 300, 140, 140))
    s.ekle(rect(590, 190, 340, 300, "#B6DB98", rx=20, sw=3), s_piknik(640, 230, 120, 110), s_piknik(780, 330, 120, 110))
    s.ekle(rect(190, 530, 740, 330, "#E8DCC6", rx=20, sw=3), *[line(190 + i * 37, 530, 190 + i * 37, 548, sw=3) for i in range(21)], s_pati(480, 600, 180, 180))
    s.ekle(harf(110, 520, "M"), harf(370, 440, "K"), harf(860, 440, "L"), harf(560, 790, "N"))
    s.ekle(rect(480, 970, 160, 60, "#FFFFFF", sw=3), yazi(560, 1015, "Giriş", 42, kalin=True))
    # lejant
    s.ekle(rect(1130, 20, 450, 1010, P["beyaz"], rx=14, sw=3), rect(1130, 20, 450, 90, P["acik_sari"], rx=14, sw=3), yazi(1355, 82, "Lejant", 48, kalin=True))
    leg = [(lambda x, y: rect(x, y + 20, 130, 70, "#BFC5CC", rx=10, sw=3) + line(x + 20, y + 55, x + 110, y + 55, sw=5, extra='style="stroke:#FFFFFF"'), "Bisiklet yolu"),
           (lambda x, y: rect(x, y, 130, 110, P["kum"], rx=10, sw=3) + s_salincak(x + 15, y + 5, 100, 100), "Çocuk oyun alanı"),
           (lambda x, y: rect(x, y, 130, 110, "#B6DB98", rx=10, sw=3) + s_piknik(x + 15, y + 5, 100, 100), "Piknik alanı"),
           (lambda x, y: rect(x, y, 130, 110, "#E8DCC6", rx=10, sw=3) + s_pati(x + 15, y + 5, 100, 100), "Köpek gezdirme alanı")]
    for i, (fn, ad) in enumerate(leg):
        y = 150 + i * 215
        s.ekle(fn(1160, y), cok_satir(1450, y + 50, ad, 230, 42, kalin=True))
    return s

def bank(x, y, w=300, kirik=False, boyali=True):
    r = P["mavi"] if boyali else "#9B8B74"
    o = rect(x, y - 150, w, 40, r, rx=8, sw=3) + rect(x, y - 95, w, 34, r, rx=8, sw=3)
    o += rect(x + 30, y - 61, 22, 61, P["koyu_gri"], sw=2) + rect(x + w - 52, y - 61, 22, 61, P["koyu_gri"], sw=2)
    return o

@gorsel
def P23():
    """Mahalle gazetesi haberi: çocuklar bankları onarıp boyadı."""
    s = Sahne(1600, 1150)
    s.ekle(kagit(20, 20, 1560, 1110, "#F7F4EC"))
    s.ekle(yazi(800, 115, "MAHALLE GAZETESİ", 72, kalin=True), line(60, 150, 1540, 150, sw=4), line(60, 162, 1540, 162, sw=2))
    s.ekle(cok_satir(800, 240, "Çocuklar parktaki bankları onardı", 1460, 60, kalin=True))
    panel_arka(s, "ap_park", 60, 290, 900, 790, opak=0.25)
    s.ekle(bank(280, 1000, 420), rect(700, 950, 90, 80, P["mavi"], rx=8, sw=3), rect(690, 940, 110, 20, P["koyu_gri"], rx=6, sw=2))
    s.ekle(kisi("ece_yan_egilmis", 200, 1060, 420), kisi("kerem_yan_duz", 870, 1060, 440, ayna=True), kisi("baba_yan_duz", 520, 1060, 560))
    s.ekle(cok_satir(1000, 360, "Gül Sokak'taki çocuklar, parktaki kırık bankları aileleriyle birlikte onarıp boyadı. Çocuklar, “Bu park hepimizin. Onu korumak da bizim işimiz.” dedi.", 540, 44, hiza="sol", aralik=1.25))
    return s

@gorsel
def P24():
    """Tablette öğretmenin gezi mesajı; yanında çanta ve matara."""
    s = Sahne(1600, 860)
    arka(s, "ap_salon", 1600, 860, opak=0.55)
    s.ekle(rect(30, 30, 1080, 600, "#2E3440", rx=40, sw=4), rect(60, 60, 1020, 540, "#EEF3F7", rx=14, sw=0))
    s.ekle(rect(60, 60, 1020, 100, P["koyu_yesil"], rx=14, sw=0), rect(60, 130, 1020, 30, P["koyu_yesil"], sw=0), yazi(570, 128, "4-A Sınıf Duyuruları", 46, P["beyaz"], kalin=True))
    s.ekle(rect(100, 190, 940, 380, P["beyaz"], rx=24, sw=3))
    s.ekle(yazi(130, 250, "Öğretmenimiz:", 44, P["koyu_yesil"], kalin=True, hiza="sol"))
    s.ekle(cok_satir(130, 320, "Yarın müzeye gidiyoruz. Saat 08.30'da okulun önünde buluşalım. Beslenmenizi ve su mataranızı unutmayın.", 880, 46, hiza="sol", aralik=1.3))
    s.ekle(masa(20, 640, 1120, 30, 220))
    s.ekle(kisi("kerem_on_duz", 1320, 850, 520), etiket(1320, 830, "Kerem"), parca("okul_cantasi", 1500, 850, yukseklik=190), parca("su_matarasi", 1180, 850, yukseklik=150))
    return s

@gorsel
def P25():
    """Şema: Hak → Özgürlük → Sorumluluk (?)."""
    s = Sahne(1600, 800)
    kutular = [("HAK", "Okulda eğitim almak", P["koyu_yesil"], "okul"), ("ÖZGÜRLÜK", "Satranç kulübünü seçmek", P["mavi"], "satranc"), ("SORUMLULUK", "?", P["koyu_turuncu"], None)]
    for i, (b, m, r, ik) in enumerate(kutular):
        x = 30 + i * 530
        s.ekle(rect(x, 140, 480, 620, P["beyaz"], rx=20, sw=4, extra=f'style="stroke:{r}"'), rect(x, 140, 480, 100, r, rx=20, sw=0), rect(x, 210, 480, 30, r, sw=0))
        s.ekle(yazi(x + 240, 208, b, 48, P["beyaz"], kalin=True))
        if ik:
            s.ekle(ikon(ik, x + 240, 400, 220), kutu_yazi(x + 10, 540, 460, 200, m, 46, dolgu="yok", kalin=True))
        else:
            s.ekle(yazi(x + 240, 560, "?", 260, P["koyu_turuncu"], kalin=True))
        if i < 2: s.ekle(ok(x + 488, 450, x + 525, 450, K, 10, 28))
    s.ekle(serit(330, 20, 940, "Ayşe'nin okul hayatından", P["lacivert"], 48, 90))
    return s

def buzdolabi(x, y, w, h):
    return rect(x, y, w, h, "#F2F4F6", rx=20, sw=4) + line(x, y + h * 0.33, x + w, y + h * 0.33, sw=3) + rect(x + w - 50, y + 40, 18, 120, P["gri"], rx=8, sw=2) + rect(x + w - 50, y + h * 0.33 + 40, 18, 160, P["gri"], rx=8, sw=2)

@gorsel
def P26():
    """Buzdolabındaki görev listesi; masada kirli tabaklar."""
    s = Sahne(1600, 1100)
    arka(s, "ap_mutfak", 1600, 1100, opak=0.55)
    s.ekle(buzdolabi(40, 60, 820, 1020))
    s.ekle(kagit(90, 380, 720, 620), raptiye(450, 400, P["mavi"]))
    s.ekle(yazi(450, 460, "Evimizin Görev Listesi", 46, P["kirmizi"], kalin=True))
    t, _ = tablo(110, 500, [("İş", 500), ("Kim?", 180)],
                 [["Yemeği pişirmek", "Anne"], ["Sofrayı kurmak", "Ece"], ["Masayı toplamak", "Kerem"], ["Bulaşıkları yıkamak", "Baba"]], boy=42, sh=95, bas_renk=P["kirmizi"])
    s.ekle(t)
    s.ekle(masa(900, 760, 660, 34, 290, P["acik_kahve"]))
    for i, xx in enumerate((960, 1110, 1260, 1410)):
        s.ekle(ellipse(xx + 45, 752, 70, 18, P["beyaz"], sw=3), ellipse(xx + 45 + (i % 2) * 10, 748, 22, 7, "#B07A4A", sw=0))
    s.ekle(rect(1180, 690, 90, 60, P["acik_mavi"], rx=6, sw=3))
    return s

@gorsel
def P27():
    """İlaç kullanım kartı: 5 gün, sabah-akşam; yalnız ilk 3 gün işaretli."""
    s = Sahne(1600, 940)
    arka(s, "ap_hastane", 1600, 940, opak=0.55)
    s.ekle(kagit(30, 30, 1100, 880))
    s.ekle(serit(30, 30, 1100, "İlaç Kullanım Kartı · Yusuf", P["kirmizi"], 48, 92))
    s.ekle(yazi(70, 200, "Doktorun yazdığı:", 44, kalin=True, hiza="sol"),
           yazi(70, 270, "• Günde 2 kez: sabah ve akşam", 44, hiza="sol"), yazi(70, 340, "• Toplam 5 gün kullanılacak", 44, hiza="sol"))
    T = "TIK"
    t, _ = tablo(60, 400, [("", 220), ("1. gün", 160), ("2. gün", 160), ("3. gün", 160), ("4. gün", 160), ("5. gün", 160)],
                 [["Sabah", T, T, T, "", ""], ["Akşam", T, T, T, "", ""]], boy=42, sh=130, bas_renk=P["kirmizi"])
    s.ekle(t)
    s.ekle(yazi(70, 860, "İlacı içince kutuyu işaretle.", 44, hiza="sol"))
    s.ekle(kisi("doktor_on_duz", 1330, 925, 700), kisi("yusuf_on_duz", 1500, 930, 430))
    return s

@gorsel
def P28():
    """Dilek ve öneri kutusu; dört numaralı kart."""
    s = Sahne(1600, 1150)
    arka(s, "ap_sinif", 1600, 1150, opak=0.6)
    kart = ["Bahçeye daha çok çöp kutusu konulsun.", "Kütüphane teneffüslerde de açık olsun.", "Ödevler tamamen kaldırılsın.", "Her sınıfa bir bitki sorumlusu seçilsin."]
    renk = [P["acik_sari"], "#CFE8F7", "#F9D7CC", "#D8EEC9"]
    for i, m in enumerate(kart):
        x = 40 + (i % 2) * 560; y = 30 + (i // 2) * 420
        s.ekle(rect(x + 8, y + 8, 520, 380, "#CFC9BB", rx=10, sw=0), rect(x, y, 520, 380, renk[i], rx=10, sw=3))
        s.ekle(circle(x + 60, y + 60, 40, P["lacivert"], sw=0), yazi(x + 60, y + 78, str(i + 1), 50, P["beyaz"], kalin=True))
        s.ekle(kutu_yazi(x + 20, y + 100, 480, 260, m, 46, dolgu="yok"))
    s.ekle(rect(320, 900, 520, 230, P["koyu_turuncu"], rx=14, sw=4), rect(480, 905, 200, 22, K, rx=6, sw=0))
    s.ekle(kutu_yazi(320, 930, 520, 190, "Dilek ve Öneri Kutusu", 44, dolgu="yok", renk=P["beyaz"], kalin=True))
    s.ekle(kisi("ayse_on_gosteren", 1350, 1130, 560), etiket(1350, 1110, "Ayşe"))
    return s

def salincak_on(x, y, w=420, h=560):
    return (line(x - w / 2, y, x - w / 2 + 40, y - h, sw=12) + line(x + w / 2, y, x + w / 2 - 40, y - h, sw=12) +
            line(x - w / 2 + 30, y - h, x + w / 2 - 30, y - h, sw=14))

@gorsel
def P29():
    """Salıncak: Kerem inmiyor, Ece ve Yusuf sırada; levha 'Her çocuk 5 dakika'."""
    s = Sahne(1600, 1050)
    arka(s, "ap_park", 1600, 1050, opak=0.35)
    s.ekle(salincak_on(450, 1010, 520, 640))
    s.ekle(line(330, 370, 330, 760, sw=4), line(560, 370, 560, 760, sw=4), rect(300, 750, 290, 26, P["kirmizi"], rx=6, sw=3))
    s.ekle(kisi("kerem_on_duz", 445, 1000, 450), etiket(445, 980, "Kerem"))
    s.ekle(tabela(1080, 30, 500, 270, "Salıncak", ["Her çocuk 5 dakika sallanır."], 46, renk=P["koyu_yesil"], direk=0))
    s.ekle(kisi("ece_yan_duz", 1080, 1030, 470, ayna=True), etiket(1080, 1010, "Ece"))
    s.ekle(kisi("yusuf_yan_duz", 1320, 1030, 470, ayna=True), etiket(1320, 1010, "Yusuf"))
    s.ekle(balon_yazi(20, 40, 500, 230, 410, 540, "Daha yarım saat sallanacağım!", 46))
    s.ekle(balon_yazi(720, 330, 520, 200, 1070, 580, "Biz on dakikadır bekliyoruz.", 44))
    return s

@gorsel
def P30():
    """Kerem kartları HAK ve SORUMLULUK kutularına ayırmış (biri yanlış)."""
    s = Sahne(1600, 1100)
    for i, (b, r, kartlar) in enumerate([("HAK", P["koyu_yesil"], ["Eğitim almak", "Oyun oynamak", "Ödevini zamanında yapmak", "Sağlık hizmeti almak"]),
                                          ("SORUMLULUK", P["koyu_turuncu"], ["Çevreyi temiz tutmak", "Sırasını beklemek", "Kitabı zamanında iade etmek"])]):
        x = 30 + i * 560
        s.ekle(rect(x, 30, 530, 1040, P["beyaz"], rx=20, sw=5, extra=f'style="stroke:{r}"'), rect(x, 30, 530, 110, r, rx=20, sw=0), rect(x, 110, 530, 30, r, sw=0))
        s.ekle(yazi(x + 265, 110, b, 54, P["beyaz"], kalin=True))
        for j, k in enumerate(kartlar):
            s.ekle(kutu_yazi(x + 30, 170 + j * 222, 470, 195, k, 46, dolgu=P["acik_sari"] if i == 0 else "#FCE3CF"))
    s.ekle(kisi("kerem_on_gosteren", 1380, 1080, 600), etiket(1380, 1060, "Kerem"))
    s.ekle(balon_yazi(1160, 60, 420, 250, 1330, 480, "Kartları kutulara ayırdım.", 44))
    return s

def tv(x, y): return rect(x - 80, y - 110, 160, 100, "#2E3440", rx=8, sw=3) + rect(x - 68, y - 100, 136, 80, P["acik_mavi"], sw=0) + rect(x - 30, y - 10, 60, 14, K, sw=0)
def sulama(x, y):
    return (rect(x - 55, y - 90, 110, 90, P["yesil"], rx=12, sw=3) + poly([(x + 55, y - 70), (x + 130, y - 120), (x + 140, y - 110), (x + 55, y - 40)], P["yesil"], sw=3) +
            path(f"M{f(x-55)},{f(y-70)} C{f(x-110)},{f(y-70)} {f(x-110)},{f(y-20)} {f(x-55)},{f(y-20)}", "none", sw=8))

@gorsel
def P31():
    """Ece'nin bir günü: saat çizelgesi (4 etkinlik)."""
    s = Sahne(1600, 880)
    s.ekle(serit(30, 20, 1540, "Ece'nin Cumartesi Günü", P["mor"], 52, 92))
    s.ekle(line(120, 520, 1480, 520, sw=10, extra='style="stroke:#8A6BB8"'))
    olay = [("10.00", "Kütüphaneden kitap seçti.", lambda x: parca("kitap_acik", x, 400, yukseklik=150, capa="merkez")),
            ("12.30", "Parkta ip atladı.", lambda x: parca("ip_atlama", x, 400, yukseklik=170, capa="merkez")),
            ("16.00", "Çizgi film izledi.", lambda x: tv(x, 460)),
            ("18.00", "Balkondaki çiçekleri suladı.", lambda x: sulama(x - 40, 470) + saksi(x + 110, 480, 150))]
    for i, (sa, m, fn) in enumerate(olay):
        x = 215 + i * 390
        s.ekle(rect(x - 180, 160, 360, 330, "#F4F0FA", rx=16, sw=3), fn(x))
        s.ekle(circle(x, 520, 26, P["mor"], sw=3), rect(x - 110, 570, 220, 80, P["mor"], rx=14, sw=0), yazi(x, 627, sa, 50, P["beyaz"], kalin=True))
        s.ekle(cok_satir(x, 720, m, 340, 44))
    return s

@gorsel
def P32():
    """Okul gazetesi hazırlığı: Kerem izinsiz fotoğraf önerisi, Ece uyarı."""
    s = Sahne(1600, 1050)
    arka(s, "ap_sinif", 1600, 1050, opak=0.5)
    s.ekle(masa(420, 760, 760, 34, 240))
    s.ekle(rect(560, 600, 480, 160, KAGIT, rx=6, sw=3), yazi(800, 660, "OKUL GAZETEMİZ", 42, P["kirmizi"], kalin=True), rect(600, 690, 160, 50, P["acik_mavi"], sw=2), line(790, 705, 1000, 705, sw=3), line(790, 730, 1000, 730, sw=3))
    s.ekle(kisi("kerem_yan_duz", 270, 1030, 500), etiket(270, 1010, "Kerem"))
    s.ekle(kisi("ece_yan_duz", 1330, 1030, 500, ayna=True), etiket(1330, 1010, "Ece"))
    s.ekle(balon_yazi(30, 40, 620, 240, 290, 520, "Yusuf'un komik fotoğrafını gazeteye koyalım!", 46))
    s.ekle(balon_yazi(950, 40, 620, 240, 1320, 520, "Önce Yusuf'a sormalıyız.", 46))
    return s

@gorsel
def P33():
    """Apartman bahçesi: dinlenme saati tabelası, saat 14.30, Kerem top oynuyor."""
    s = Sahne(1600, 1050)
    s.ekle(rect(0, 0, 1600, 1050, "#DDEFFB", sw=0), rect(0, 880, 1600, 170, P["cimen"], sw=0))
    s.ekle(parca("apartman", 1220, 900, yukseklik=820))
    s.ekle(tabela(30, 40, 700, 440, "Apartman Yönetimi", ["Dinlenme saati:", "14.00 ile 16.00 arası", "Lütfen bahçede gürültü yapmayalım."], 46, renk=P["lacivert"], direk=420))
    s.ekle(dijital_saat(255, 560, "14.30", 250, 110, 64))
    s.ekle(kisi("kerem_yan_yuruyen", 700, 1020, 450), etiket(700, 1000, "Kerem"), parca("top_oyuncak", 840, 1010, yukseklik=100))
    s.ekle(kisi("yusuf_yan_duz", 1000, 1020, 450, ayna=True), etiket(1000, 1000, "Yusuf"))
    return s

# ================================================================== OYSS
@gorsel
def P34():
    """Gece 22.30, Yusuf'un evinde yüksek sesli müzik; komşu nine kapıda."""
    s = Sahne(1600, 1050)
    arka(s, "ap_salon", 1600, 1050, opak=0.4)
    s.ekle(dijital_saat(60, 40, "22.30", 260, 110, 66))
    s.ekle(rect(380, 650, 180, 360, "#2E3440", rx=14, sw=3), circle(470, 740, 50, P["gri"], sw=3), circle(470, 900, 70, P["gri"], sw=3))
    for i in range(3): s.ekle(path(f"M{590+i*40},{700-i*10} q30,40 0,80", "none", sw=7))
    s.ekle(kisi("yusuf_on_duz", 760, 1030, 470), etiket(760, 1010, "Yusuf"), kisi("kerem_on_duz", 980, 1030, 470), etiket(980, 1010, "Kerem"))
    s.ekle(rect(1260, 300, 300, 720, P["ahsap"], rx=6, sw=4), kisi("nine_on_duz", 1410, 1030, 600), etiket(1410, 1010, "Komşu"))
    s.ekle(balon_yazi(1000, 40, 580, 210, 1380, 440, "Torunum uyuyamıyor, yarın okulu var.", 44))
    return s

@gorsel
def P35():
    """Sınıf sözleşmesi taslağı: üç kutu boş (?)."""
    s = Sahne(1600, 1000)
    s.ekle(kagit(20, 20, 1560, 960, "#FFFBEF"))
    s.ekle(serit(20, 20, 1560, "Sınıf Sözleşmesi Taslağı", P["koyu_yesil"], 52, 92))
    t, _ = tablo(60, 150, [("Hakkım", 740), ("Sorumluluğum", 740)],
                 [["Okul bahçesinde oynamak", "Bahçeyi temiz tutmak"], ["Kütüphaneden kitap almak", "? (1)"], ["Sınıf başkanını seçmek", "? (2)"], ["? (3)", "Ödevimi zamanında yapmak"]],
                 boy=46, sh=170, bas_renk=P["koyu_yesil"], bh=100)
    s.ekle(t)
    return s

@gorsel
def P36():
    """Gruplu sütun grafiği: sınıflara göre zamanında / geç iade."""
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt, numpy as np
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 5.8), dpi=200)
    sn = ["4-A", "4-B", "4-C"]; z = [22, 14, 19]; g = [3, 11, 6]; x = np.arange(3)
    ax.bar(x - 0.2, z, 0.38, color=P["yesil"], edgecolor=K, linewidth=1.5, label="Zamanında iade")
    ax.bar(x + 0.2, g, 0.38, color=P["kirmizi"], edgecolor=K, linewidth=1.5, label="Geç iade")
    ax.set_xticks(x, sn); ax.set_ylim(0, 26); ax.set_yticks(range(0, 27, 2))
    ax.set_ylabel("Kitap sayısı", fontsize=17, fontweight="bold")
    ax.set_title("Ekim ayında kütüphaneye iade edilen kitaplar", fontsize=18, fontweight="bold", pad=12)
    ax.legend(fontsize=16, loc="upper right"); ax.tick_params(labelsize=17)
    ax.grid(axis="y", color="#C5CAD2", linewidth=1.2); ax.set_axisbelow(True)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(KLASOR, f"{KOD}_P36.png"), facecolor="white"); plt.close(fig)

@gorsel
def P37():
    """Parkta üç sorunlu davranış: K çöp yere, L çiçek koparma, M bankı karalama."""
    s = Sahne(1600, 1050)
    arka(s, "ap_park", 1600, 1050, opak=0.35)
    s.ekle(cop_kutusu(160, 1010, 180))
    for xx, yy in [(260, 1000), (330, 1020), (300, 975)]: s.ekle(rect(xx, yy, 40, 26, "#E8E0D0", rx=6, sw=2.5))
    s.ekle(kisi("kerem_yan_yuruyen", 430, 1030, 440, ayna=True), rect(330, 860, 44, 30, "#E8E0D0", rx=6, sw=2.5, extra='transform="rotate(25 352 875)"'))
    s.ekle(rect(620, 930, 380, 100, "#8FC46F", rx=30, sw=3))
    for i in range(6):
        cx = 660 + i * 60; s.ekle(line(cx, 960, cx, 905, sw=3), circle(cx, 895, 18, [P["kirmizi"], P["sari"], P["mor"]][i % 3], sw=2))
    s.ekle(kisi("yusuf_yan_egilmis", 900, 1040, 400, ayna=True))
    s.ekle(bank(1120, 1020, 380))
    s.ekle(path("M1150,890 q30,-30 60,0 t60,0 t60,0 M1180,935 q40,25 80,0 t80,0", "none", sw=7, extra='style="stroke:#D9574F"'))
    s.ekle(kisi("ece_yan_duz", 1530, 1040, 420, ayna=True))
    s.ekle(harf(320, 560, "K", r=50), harf(820, 560, "L", r=50), harf(1300, 560, "M", r=50))
    return s

@gorsel
def P38():
    """Okul meclisi seçimi 4-C: oy tablosu, mevcut 30."""
    s = Sahne(1600, 830)
    arka(s, "ap_sinif", 1600, 830, opak=0.6)
    s.ekle(kagit(30, 30, 1100, 770))
    s.ekle(serit(30, 30, 1100, "Okul Meclisi Seçimi · 4-C", P["lacivert"], 50, 92))
    s.ekle(yazi(80, 200, "Sınıf mevcudu: 30 öğrenci", 46, kalin=True, hiza="sol"))
    t, _ = tablo(80, 250, [("Aday", 500), ("Aldığı oy", 480)], [["Ece", "11"], ["Kerem", "8"], ["Ayşe", "6"]], boy=48, sh=130, bas_renk=P["lacivert"])
    s.ekle(t)
    s.ekle(rect(1220, 600, 300, 200, P["acik_mavi"], rx=10, sw=3), rect(1310, 592, 120, 16, K, rx=4, sw=0), yazi(1370, 730, "OY", 70, P["lacivert"], kalin=True))
    return s

@gorsel
def P39():
    """Okul bahçesinde Kerem ve Ayşe'nin özgürlük tartışması."""
    s = Sahne(1600, 1000)
    arka(s, "ap_okul_bahce", 1600, 1000, opak=0.45)
    s.ekle(kisi("kerem_yan_duz", 330, 980, 500), etiket(330, 960, "Kerem"))
    s.ekle(kisi("ayse_yan_duz", 1270, 980, 500, ayna=True), etiket(1270, 960, "Ayşe"))
    s.ekle(balon_yazi(30, 40, 680, 260, 340, 470, "Özgürlük, canım ne isterse onu yapmaktır.", 46))
    s.ekle(balon_yazi(890, 40, 680, 260, 1260, 470, "Bence özgürlüğün bir sınırı vardır.", 46))
    return s

@gorsel
def P40():
    """Ece'nin hafta sonu yapışkan notları (6 not)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(10, 10, 1580, 980, P["mantar"], rx=18, sw=4))
    s.ekle(serit(380, 30, 840, "Ece'nin Hafta Sonu Notları", P["mor"], 48, 88))
    notlar = ["Bisiklete binmek", "Matematik ödevini bitirmek", "Odamı toplamak", "Arkadaşımın doğum gününe gitmek", "Kedime mama vermek", "Resim yapmak"]
    renk = [P["acik_sari"], "#CFE8F7", "#F9D7CC", "#D8EEC9", "#E9DDF5", "#FFE0B8"]
    for i, m in enumerate(notlar):
        x = 50 + (i % 3) * 510; y = 150 + (i // 3) * 410
        s.ekle(rect(x + 8, y + 8, 470, 370, "#B08A5E", sw=0), rect(x, y, 470, 370, renk[i], sw=3), raptiye(x + 235, y + 22))
        s.ekle(kutu_yazi(x + 10, y + 50, 450, 300, m, 48, dolgu="yok"))
    return s

@gorsel
def P41():
    """Kerem'in su afişi."""
    s = Sahne(1600, 1100)
    arka(s, "ap_sinif", 1600, 1100, opak=0.6)
    s.ekle(rect(40, 30, 1040, 1040, "#E8F4FB", rx=10, sw=4))
    s.ekle(yazi(560, 140, "SU HEPİMİZİN HAKKI", 66, P["lacivert"], kalin=True))
    s.ekle(rect(350, 260, 70, 150, P["gri"], sw=3), rect(350, 260, 300, 60, P["gri"], rx=10, sw=3), rect(610, 320, 40, 50, P["gri"], sw=3))
    s.ekle(path("M630,380 q-25,45 0,60 q25,-15 0,-60", P["deniz"], sw=3), path("M630,470 q-25,45 0,60 q25,-15 0,-60", P["deniz"], sw=3))
    s.ekle(ellipse(560, 700, 300, 90, P["deniz"], sw=3), parca("dunya_kure", 560, 650, yukseklik=150, capa="merkez") if "dunya_kure" in D else "")
    s.ekle(yazi(560, 900, "Damla damla göl olur,", 52, kalin=True), yazi(560, 980, "boşa akan su geri gelmez!", 52, kalin=True))
    s.ekle(kisi("kerem_on_gosteren", 1340, 1080, 620), etiket(1340, 1060, "Kerem"))
    return s

@gorsel
def P42():
    """Kütüphane kuralları tabelası + okuyan çocuklar."""
    s = Sahne(1600, 1050)
    arka(s, "ap_kutuphane", 1600, 1050, opak=0.45)
    s.ekle(tabela(40, 40, 760, 640, "Kütüphane Kuralları", ["Sessiz ol.", "Kitapları özenle kullan.", "Ödünç kitabı 7 gün içinde getir.", "Okuduğun kitabı rafa yerleştir."], 46, renk=P["mor"], numarali=True))
    s.ekle(masa(850, 760, 700, 34, 260))
    s.ekle(kisi("ece_yan_oturan", 960, 1030, 430), parca("kitap_acik", 1130, 764, yukseklik=70))
    s.ekle(kisi("yusuf_yan_oturan", 1440, 1030, 430, ayna=True), parca("kitap_acik", 1270, 764, yukseklik=70))
    s.ekle(parca("kitaplik", 400, 1040, yukseklik=330))
    return s

@gorsel
def P43():
    """Ece'nin aşı kartı: üçüncü satır yapılmadı (boş)."""
    s = Sahne(1600, 1050)
    arka(s, "ap_hastane", 1600, 1050, opak=0.55)
    s.ekle(kagit(30, 30, 1120, 990))
    s.ekle(serit(30, 30, 1120, "Aşı Kartı · Ece", P["mavi"], 50, 92))
    t, _ = tablo(70, 170, [("Aşı", 380), ("Randevu günü", 380), ("Yapıldı", 280)],
                 [["1. aşı", "5 Eylül", "TIK"], ["2. aşı", "5 Ekim", "TIK"], ["3. aşı", "5 Kasım", ""]], boy=46, sh=150, bas_renk=P["mavi"])
    s.ekle(t)
    s.ekle(yazi(70, 900, "Aşılar sağlığımızı korur.", 46, P["mavi"], kalin=True, hiza="sol"))
    s.ekle(kisi("anne_on_duz", 1300, 1030, 620), kisi("ece_on_duz", 1480, 1035, 420))
    return s

def kaydet(s, ad):
    yol = os.path.join(KLASOR, f"{KOD}_{ad}")
    s.kaydet(yol, png_genislik=1600)
    print("✓", ad)

def calistir(adlar=None):
    for ad, fn in sorted(GORSELLER.items()):
        if adlar and ad not in adlar: continue
        try: s = fn()
        except Exception as e: print("HATA", ad, repr(e)); continue
        if s is None: print("✓", ad, "(matplotlib)"); continue
        try: kaydet(s, ad)
        except Exception as e: print("HATA", ad, repr(e))

if __name__ == "__main__":
    calistir(sys.argv[1:] or None)
