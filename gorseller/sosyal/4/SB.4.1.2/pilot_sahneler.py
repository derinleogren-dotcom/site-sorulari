"""SB.4.1.2 görselleri (19.12.2026 yaygınlaştırma) — zaman şeridi, fotoğraf, belge, takvim, tablo; yazılar kodla.
Çalıştır: python3 -I pilot_sahneler.py [P01 P02 ...]
Her görsel sette yalnız bir soruda kullanılır. PNG 1600 px genişlik.
"""
import sys, os, math
os.environ.setdefault("VK_PNG_PALET", "0")
sys.path.insert(0, "/home/user/site-sorulari/gorseller/sosyal")
import sos_ortak
from sos_ortak import parca, panel, oran, D, ok, kesik
from vektorkit.core import line, f
from vektorkit import Sahne, P
import vektorkit.core as _vc


def _sifir(fn):
    def g(*a, sw=None, extra="", **kw):
        if sw == 0: extra = (extra + ' stroke-opacity="0"').strip()
        return fn(*a, sw=sw, extra=extra, **kw)
    return g
rect, circle, ellipse, path, poly = _sifir(_vc.rect), _sifir(_vc.circle), _sifir(_vc.ellipse), _sifir(_vc.path), _sifir(_vc.poly)

KLASOR = os.path.dirname(os.path.abspath(__file__))
KOD = "SB.4.1.2"
FONT = "DejaVu Sans"
K = P["kontur"]
KAGIT = "#FFFDF6"
B = 44  # en küçük yazı (1600 birimlik tuvalde ≈ 2400 px'te 66 px)


def _esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def yazi(x, y, t, boy=B, renk=None, kalin=False, hiza="middle", italik=False):
    a = {"middle": "middle", "sol": "start", "sag": "end"}.get(hiza, hiza)
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{FONT}" font-size="{f(boy)}" fill="{renk or K}" '
            f'text-anchor="{a}" {"font-weight=\"bold\"" if kalin else ""} {"font-style=\"italic\"" if italik else ""}>{_esc(t)}</text>')


def sar(metin, w, boy):
    n = max(4, int(w / (boy * 0.6)))
    satir, out = "", []
    for k in str(metin).split():
        if len(satir) + len(k) + (1 if satir else 0) <= n:
            satir = (satir + " " + k).strip()
        else:
            if satir: out.append(satir)
            satir = k
    if satir: out.append(satir)
    return out


def blok(x, y, metin, w, boy=B, renk=None, kalin=False, hiza="middle", aralik=1.22, orta_h=None):
    """Kaydırılmış yazı. orta_h verilirse y..y+orta_h aralığında dikey ortalanır."""
    ls = metin if isinstance(metin, list) else sar(metin, w, boy)
    if orta_h:
        y = y + (orta_h - len(ls) * boy * aralik) / 2 + boy * 0.85
    return "".join(yazi(x, y + i * boy * aralik, l, boy, renk, kalin, hiza) for i, l in enumerate(ls))


def balon(x, y, w, h, kuyruk_x, kuyruk_y, dolgu=None):
    d = dolgu or P["beyaz"]
    if kuyruk_x < x or kuyruk_x > x + w:
        sol = kuyruk_x < x; kx = x if sol else x + w
        cy = min(max(kuyruk_y, y + 45), y + h - 45)
        return (rect(x, y, w, h, d, rx=min(36, h / 3), sw=3) +
                f'<polygon points="{f(kx)},{f(cy-22)} {f(kx)},{f(cy+22)} {f(kuyruk_x)},{f(kuyruk_y)}" fill="{d}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>' +
                rect(kx - (1 if sol else 5), cy - 19, 6, 38, d, sw=0))
    cx = min(max(kuyruk_x, x + 60), x + w - 60)
    alt = kuyruk_y > y + h
    taban = y + h if alt else y
    return (rect(x, y, w, h, d, rx=min(36, h / 3), sw=3) +
            f'<polygon points="{f(cx-24)},{f(taban)} {f(cx+24)},{f(taban)} {f(kuyruk_x)},{f(kuyruk_y)}" fill="{d}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>' +
            rect(cx - 21, taban - (5 if alt else 1), 42, 6, d, sw=0))


def balon_yazi(x, y, w, h, kx, ky, metin, boy=B, dolgu=None, kalin=False):
    return balon(x, y, w, h, kx, ky, dolgu) + blok(x + w / 2, y, metin, w - 40, boy, kalin=kalin, orta_h=h)


def baslik_serit(s, x, y, w, metin, renk=None, boy=50, h=80):
    s.ekle(rect(x, y, w, h, renk or P["lacivert"], rx=16, sw=0), yazi(x + w / 2, y + h / 2 + boy * 0.36, metin, boy, P["beyaz"], kalin=True))


def harf(x, y, h, renk=None, r=36, boy=None):
    c = renk or P["kirmizi"]
    return (circle(x, y, r, P["beyaz"], sw=6, extra=f'style="stroke:{c}"') +
            yazi(x, y + (boy or r * 1.3) * 0.36, h, boy or r * 1.3, c, kalin=True))


def numara(x, y, n, renk=None, r=36):
    c = renk or P["lacivert"]
    return circle(x, y, r, c, sw=3) + yazi(x, y + r * 0.45, n, r * 1.3, P["beyaz"], kalin=True)


def etiket(x, y, metin, boy=B, dolgu=None, renk=None, kalin=True, pad=16):
    w = len(metin) * boy * 0.62 + 2 * pad; h = boy * 1.45
    return rect(x - w / 2, y - h / 2, w, h, dolgu or P["beyaz"], rx=10, sw=2.5) + yazi(x, y + boy * 0.36, metin, boy, renk, kalin)


def kagit(s, x, y, w, h, renk=KAGIT):
    s.ekle(rect(x + 8, y + 8, w, h, "#D9D4C7", rx=10, sw=0), rect(x, y, w, h, renk, rx=10, sw=3))


def kart(x, y, w, h, ust, metin, renk=None, boy=B, ust_boy=50, dolgu=None, kesikli=False):
    """Üstte renkli bant (yıl/başlık), altta kaydırılmış yazı."""
    r = renk or P["mavi"]; bh = ust_boy * 1.45
    ex = 'stroke-dasharray="14 10"' if kesikli else ""
    o = rect(x + 6, y + 6, w, h, "#D9D4C7", rx=14, sw=0)
    o += rect(x, y, w, h, dolgu or P["beyaz"], rx=14, sw=3, extra=ex)
    if ust is not None:
        o += rect(x, y, w, bh, r, rx=14, sw=3) + rect(x + 2, y + bh - 16, w - 4, 16, r, sw=0)
        o += yazi(x + w / 2, y + bh / 2 + ust_boy * 0.36, ust, ust_boy, P["beyaz"], kalin=True)
    if metin:
        o += blok(x + w / 2, y + bh, metin, w - 30, boy, orta_h=h - bh)
    return o


def foto(s, x, y, w, h, arka, ic, tarih=None, no=None, alt=None, alt_boy=B):
    """Fotoğraf: gölge + beyaz çerçeve + kırpılmış sahne; köşede tarih damgası; sol üstte numara; altta açıklama."""
    pad = 14
    s.ekle(rect(x + 9, y + 9, w, h, "#CFC9BC", rx=6, sw=0), rect(x, y, w, h, P["beyaz"], rx=6, sw=3))
    panel(s, x + pad, y + pad, w - 2 * pad, h - 2 * pad - (alt_boy * 1.5 if alt else 0), ic, arka=arka)
    if tarih:
        tw = len(tarih) * 46 * 0.64 + 24
        tx = x + w - pad - 10 - tw; ty = y + h - pad - (alt_boy * 1.5 if alt else 0) - 76
        s.ekle(rect(tx, ty, tw, 64, "#2B2F36", rx=10, sw=0, extra='opacity="0.78"'),
               yazi(tx + tw / 2, ty + 48, tarih, 46, "#FFB13B", kalin=True))
    if no is not None:
        s.ekle(numara(x + pad + 46, y + pad + 46, str(no)))
    if alt:
        s.ekle(yazi(x + w / 2, y + h - pad - alt_boy * 0.35, alt, alt_boy, kalin=True))


def tablo(s, x, y, ws, satirlar, h=100, renk=None, boy=B, ilk_kalin=False, dolgu2="#F4F8FC"):
    for i, sat in enumerate(satirlar):
        yy = y + i * h; xx = x
        for j, (w, t) in enumerate(zip(ws, sat)):
            d = (renk or P["lacivert"]) if i == 0 else (dolgu2 if i % 2 == 0 else P["beyaz"])
            s.ekle(rect(xx, yy, w, h, d, sw=3))
            kal = i == 0 or (ilk_kalin and j == 0)
            s.ekle(blok(xx + w / 2, yy, str(t), w - 24, boy, P["beyaz"] if i == 0 else None, kalin=kal, orta_h=h))
            xx += w


def ok_eksen(s, x0, x1, y, k=8, renk=None):
    s.ekle(line(x0, y, x1 - 30, y, sw=k, color=renk or K), poly([(x1, y), (x1 - 44, y - 24), (x1 - 44, y + 24)], renk or K, sw=0))


def ip(x1, x2, y, sark=30):
    return path(f"M{f(x1)},{f(y)} Q{f((x1+x2)/2)},{f(y+2*sark)} {f(x2)},{f(y)}", "none", sw=4, extra=f'style="stroke:{P["kahve"]}"')


def mandal(x, y):
    return rect(x - 12, y - 30, 24, 60, P["acik_kahve"], rx=5, sw=2.5)


def kisi(ad, x, y, h, ayna=False):
    return parca(ad, x, y, yukseklik=h, ayna=ayna)


def isim(x, y, ad, boy=40):
    return etiket(x, y, ad, max(B, boy), dolgu=P["acik_sari"])


def soluk(W, H, op=0.5):
    return rect(0, 0, W, H, "#FFFFFF", sw=0, extra=f'opacity="{op}"')


GORSELLER = {}
def gorsel(fn):
    GORSELLER[fn.__name__] = fn
    return fn


def kaydet(s, kod):
    s.kaydet = (lambda yol, _s=s: Sahne.kaydet(_s, yol, 1600))
    sos_ortak.kaydet(s, KLASOR, kod)


def calistir(adlar=None):
    for ad, fn in sorted(GORSELLER.items()):
        if adlar and ad not in adlar: continue
        s = fn()
        if s is None: print("✓", f"{KOD}_{ad} (matplotlib)"); continue
        kaydet(s, f"{KOD}_{ad}")


def mpl():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    return plt


# ================================================================ GÖRSELLER
@gorsel
def P01():
    """Kerem'in zaman şeridi (yıllar), K-L-M-N noktaları; Kerem elinde '2020 Kardeşim Deniz doğdu' kartı."""
    s = Sahne(1600, 1220)
    s.ekle(rect(0, 0, 1600, 1220, "#FBF6EC", sw=0))
    baslik_serit(s, 40, 25, 1520, "Kerem’in Zaman Şeridi", P["mavi"], 52, 84)
    y = 640; x0 = 130; st = 134
    ok_eksen(s, 70, 1570, y)
    xs = {yil: x0 + (yil - 2016) * st for yil in range(2016, 2027)}
    for yil, x in xs.items():
        s.ekle(line(x, y - 18, x, y + 18, sw=5), yazi(x, y + 72, str(yil), B, kalin=True))
    for yil, ust, m, r in [(2016, "2016", "Doğdum.", P["mor"]), (2023, "2023", "Okula başladım.", P["yesil"]), (2026, "2026", "4. sınıfa geçtim.", P["turuncu"])]:
        x = xs[yil]; w = 260
        cx = min(max(x - w / 2, 12), 1600 - w - 14)
        s.ekle(kesik(x, 470, x, y - 18, P["koyu_gri"], 4))
        s.ekle(kart(cx, 220, w, 250, ust, m, r))
        s.ekle(circle(x, y, 13, r, sw=3))
    for yil, h in [(2018, "K"), (2020, "L"), (2022, "M"), (2024, "N")]:
        x = xs[yil]
        s.ekle(line(x, y - 18, x, 556, sw=4, color=P["kirmizi"]), harf(x, 530, h))
    s.ekle(rect(0, 770, 1600, 450, "#EFE4CF", sw=0), line(0, 770, 1600, 770, sw=3))
    s.ekle(kisi("kerem_on_duz", 250, 1205, 400))
    s.ekle(kart(400, 900, 470, 240, "2020", "Kardeşim Deniz doğdu.", P["kirmizi"]))
    s.ekle(etiket(250, 1170, "Kerem", B, dolgu=P["acik_sari"]))
    s.ekle(kisi("kitap_yigini", 1380, 1180, 190), kisi("kalemlik", 1140, 1180, 170))
    return s


@gorsel
def P02():
    """Ayşe'nin dört fotoğrafı, köşede tarih damgası: 1=08.06.2025 2=11.09.2023 3=20.07.2019 4=02.01.2021 (doğum günü)."""
    s = Sahne(1600, 1240)
    W, H = 760, 590
    v = [("ap_park", [kisi("ayse_on_duz", 300, 540, 360), kisi("bisiklet", 520, 540, 190)], "08.06.2025"),
         ("ap_okul_bahce", [kisi("ayse_on_duz", 330, 540, 330), kisi("okul_cantasi", 470, 540, 120)], "11.09.2023"),
         ("ap_sahil", [kisi("ayse_on_duz", 330, 545, 210), kisi("top_oyuncak", 470, 545, 80)], "20.07.2019"),
         ("ap_salon", [kisi("ayse_on_duz", 250, 540, 260), kisi("kek", 470, 540, 120), kisi("balonlar", 620, 540, 300)], "02.01.2021")]
    poz = [(25, 20), (815, 20), (25, 630), (815, 630)]
    for i, ((x, y), (ap, ic, t)) in enumerate(zip(poz, v), 1):
        foto(s, x, y, W, H, ap, ic, tarih=t, no=i)
    return s


@gorsel
def P03():
    """Yusuf'un olay-yıl tablosu (karışık sıra)."""
    s = Sahne(1600, 1000)
    baslik_serit(s, 40, 25, 1520, "Yusuf’un Yaşamından Olaylar", P["koyu_yesil"], 50, 84)
    rows = [("Olay", "Yıl"), ("Okula başladı.", "2023"), ("Doğdu.", "2016"), ("Satranç kursuna başladı.", "2025"),
            ("Anaokuluna başladı.", "2021"), ("Yürümeyi öğrendi.", "2017")]
    tablo(s, 60, 140, [780, 260], rows, h=130, renk=P["koyu_yesil"], boy=48)
    s.ekle(kisi("yusuf_on_gosteren", 1330, 975, 620), etiket(1330, 940, "Yusuf", B, dolgu=P["acik_sari"]))
    return s


@gorsel
def P04():
    """Kerem'in doğum günü davetiyesi: 10 yaşına giriyor, 14 Kasım 2026."""
    s = Sahne(1600, 1100)
    panel(s, 0, 0, 1600, 1100, [soluk(1600, 1100, 0.55)], arka="ap_salon")
    s.ekle(rect(398, 88, 820, 880, "#CFC9BC", rx=20, sw=0), rect(390, 80, 820, 880, KAGIT, rx=20, sw=4))
    s.ekle(rect(410, 100, 780, 840, "none", rx=14, sw=3, extra=f'style="stroke:{P["kirmizi"]}" stroke-dasharray="16 10"'))
    s.ekle(rect(430, 120, 740, 100, P["kirmizi"], rx=14, sw=0), yazi(800, 188, "DOĞUM GÜNÜ DAVETİYESİ", 44, P["beyaz"], kalin=True))
    s.ekle(yazi(800, 320, "Kerem 10 yaşına giriyor!", 52, P["lacivert"], kalin=True))
    for i, t in enumerate(["Tarih: 14 Kasım 2026", "Gün: Cumartesi", "Saat: 15.00"]):
        s.ekle(yazi(800, 430 + i * 82, t, 52))
    s.ekle(kisi("kek", 800, 920, 250))
    s.ekle(kisi("balonlar", 200, 700, 520), kisi("hediye_kutusu", 210, 1080, 230))
    s.ekle(kisi("kerem_on_duz", 1400, 1085, 560), etiket(1400, 1050, "Kerem", B, dolgu=P["acik_sari"]))
    return s


@gorsel
def P05():
    """Geçmiş-Şimdi-Gelecek panosu, altta 4 numaralı not (2 = gelecek)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(20, 20, 1560, 540, "#8A5A35", rx=18, sw=3), rect(42, 42, 1516, 496, "#D9AE7E", rx=10, sw=2))
    renk = [P["mor"], P["yesil"], P["turuncu"]]
    bas = ["Geçmiş", "Şimdi", "Gelecek"]
    ornek = ["Geçen hafta tiyatroya gittik.", "Şu an ders çalışıyorum.", "Gelecek yıl 5. sınıfa geçeceğim."]
    for i in range(3):
        x = 62 + i * 502
        s.ekle(rect(x, 62, 482, 96, renk[i], rx=12, sw=3), yazi(x + 241, 126, bas[i], 54, P["beyaz"], kalin=True))
        s.ekle(rect(x + 36, 200, 410, 270, P["acik_sari"], rx=4, sw=2.5), circle(x + 241, 214, 12, P["kirmizi"], sw=2))
        s.ekle(blok(x + 241, 222, ornek[i], 370, B, orta_h=248))
        if i: s.ekle(line(x - 10, 62, x - 10, 520, sw=3, color=P["kahve"]))
    s.ekle(rect(0, 580, 1600, 420, "#EFE4CF", sw=0))
    notlar = ["Dün kitap okudum.", "Yarın müzeye gideceğiz.", "Şu an resim yapıyorum.", "Geçen yıl yüzmeyi öğrendim."]
    for i, t in enumerate(notlar):
        x = 30 + i * 392
        s.ekle(rect(x + 6, 626, 360, 300, "#CFC9BC", rx=6, sw=0), rect(x, 620, 360, 300, "#FFF2A8", rx=6, sw=3))
        s.ekle(numara(x + 48, 668, str(i + 1)))
        s.ekle(blok(x + 180, 700, t, 320, B, orta_h=210))
    return s


@gorsel
def P06():
    """Yusuf'un ipe asılı şeridi: 2016, 2019, 2023, 2017(hatalı), 2025; öğretmen 'Bir kart yanlış yerde!'"""
    s = Sahne(1600, 1080)
    s.ekle(rect(0, 0, 1600, 1080, "#F7F1E6", sw=0))
    baslik_serit(s, 40, 20, 1520, "Yusuf’un Zaman Şeridi", P["koyu_turuncu"], 50, 80)
    s.ekle(ip(10, 1590, 160, 20))
    v = [("2016", "Doğdum."), ("2019", "Kardeşim doğdu."), ("2023", "Okula başladım."), ("2017", "Yürümeyi öğrendim."), ("2025", "Satranç turnuvasına katıldım.")]
    r = [P["mor"], P["mavi"], P["yesil"], P["turuncu"], P["kirmizi"]]
    for i, (y_, m) in enumerate(v):
        cx = 170 + i * 315; w = 292
        s.ekle(kart(cx - w / 2, 190, w, 330, y_, m, r[i]), mandal(cx, 185))
    ok_eksen(s, 40, 1560, 590, 7, P["koyu_gri"])
    s.ekle(yazi(800, 660, "Eskiden yeniye", B, P["koyu_gri"], kalin=True, italik=True))
    s.ekle(kisi("yusuf_on_duz", 250, 1070, 360), etiket(250, 1040, "Yusuf", B, dolgu=P["acik_sari"]))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1350, 1070, 400, ayna=True))
    s.ekle(balon_yazi(600, 700, 560, 150, 1290, 750, "Bir kart yanlış yerde!", 48, kalin=True))
    return s


@gorsel
def P07():
    """Kerem'in doğum günlerindeki boyu (çizgi grafik): 115,119,126,131,135."""
    plt = mpl()
    fig, ax = plt.subplots(figsize=(8, 5.2), dpi=200)
    x = ["6 yaş", "7 yaş", "8 yaş", "9 yaş", "10 yaş"]; v = [115, 119, 126, 131, 135]
    ax.plot(range(5), v, color=P["mavi"], linewidth=3, marker="o", markersize=11, markerfacecolor=P["turuncu"], markeredgecolor=K)
    for i, t in enumerate(v):
        ax.annotate(f"{t}", (i, t), textcoords="offset points", xytext=(0, 12), ha="center", fontsize=17, fontweight="bold")
    ax.set_xticks(range(5)); ax.set_xticklabels(x)
    ax.set_ylim(110, 140); ax.set_yticks(range(110, 141, 5))
    ax.set_ylabel("Boy (cm)", fontsize=17, fontweight="bold"); ax.set_xlabel("Ölçüm yapılan doğum günü", fontsize=17, fontweight="bold")
    ax.set_title("Kerem’in Boyu", fontsize=20, fontweight="bold", pad=12)
    ax.tick_params(labelsize=16); ax.grid(color="#D0D4DA", linewidth=1); ax.set_axisbelow(True)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    ax.set_xlim(-0.4, 4.4)
    fig.tight_layout(); fig.savefig(os.path.join(KLASOR, f"{KOD}_P07.png"), facecolor="white"); plt.close(fig)
    return None


AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]


@gorsel
def P08():
    """Ece'nin 2026 yılı ay şeridi: Ocak kar tatili, Mart doğum günü, Temmuz deniz tatili, Eylül okul açıldı."""
    s = Sahne(1600, 1000)
    baslik_serit(s, 40, 20, 1520, "Ece’nin 2026 Yılı", P["mor"], 50, 80)
    olay = {0: ("kar_tanesi", "Kar tatili"), 2: ("kek", "Doğum günüm"), 6: ("kiyi", "Deniz tatili"), 8: ("okul_cantasi", "Okul açıldı")}
    for i, ay in enumerate(AYLAR):
        r, c = divmod(i, 6)
        x = 25 + c * 260; y = 125 + r * 435; w, h = 245, 410
        mev = [P["mavi"], P["yesil"], P["turuncu"], P["koyu_turuncu"]][((i + 1) % 12) // 3]
        s.ekle(rect(x, y, w, h, P["beyaz"], rx=12, sw=3), rect(x, y, w, 70, mev, rx=12, sw=3), rect(x + 2, y + 54, w - 4, 16, mev, sw=0))
        s.ekle(yazi(x + w / 2, y + 52, ay, B, P["beyaz"], kalin=True))
        if i in olay:
            ad, t = olay[i]
            hh = 150 if oran(ad) < 1.4 else 110
            s.ekle(parca(ad, x + w / 2, y + 250, yukseklik=hh))
            s.ekle(blok(x + w / 2, y + 260, t, w - 20, B, orta_h=140))
    return s


@gorsel
def P09():
    """Ece'nin ailesi: nine 1960, anne 1988, Ece 2017 (doğum yılları şeridi)."""
    s = Sahne(1600, 1000)
    baslik_serit(s, 40, 20, 1520, "Ece’nin Ailesi: Doğum Yılları", P["koyu_yesil"], 50, 80)
    v = [("nine_on_duz", "Ninesi", "1960"), ("anne_on_duz", "Annesi", "1988"), ("ece_on_duz", "Ece", "2017")]
    for i, (ad, ism, yil) in enumerate(v):
        cx = 290 + i * 510
        foto(s, cx - 200, 130, 400, 500, "ap_salon", [soluk(400, 500, 0.35), kisi(ad, 186, 480, 420 if ad != "ece_on_duz" else 330)])
        s.ekle(etiket(cx, 690, ism, 48, dolgu=P["acik_sari"]))
        s.ekle(line(cx, 725, cx, 840, sw=4, color=P["koyu_gri"]))
    ok_eksen(s, 60, 1560, 860, 8)
    for i, (_, _, yil) in enumerate(v):
        cx = 290 + i * 510
        s.ekle(rect(cx - 110, 890, 220, 80, P["koyu_yesil"], rx=14, sw=3), yazi(cx, 948, yil, 54, P["beyaz"], kalin=True))
    return s


def bileklik(cx, cy):
    return (ellipse(cx, cy, 150, 60, "none", sw=14, extra=f'style="stroke:{P["acik_mavi"]}"') + ellipse(cx, cy, 150, 60, "none", sw=3) +
            rect(cx - 70, cy + 20, 140, 70, P["beyaz"], rx=10, sw=3) + line(cx - 50, cy + 45, cx + 50, cy + 45, sw=3, color=P["gri"]) +
            line(cx - 50, cy + 65, cx + 30, cy + 65, sw=3, color=P["gri"]))


def karne(cx, cy, renk=None, yazi_=None):
    o = rect(cx - 110, cy - 150, 220, 300, renk or P["kirmizi"], rx=10, sw=3) + rect(cx - 90, cy - 120, 180, 70, P["beyaz"], rx=6, sw=2)
    o += yazi(cx, cy - 72, yazi_ or "KARNE", 40 if not yazi_ else 36, kalin=True)
    return o


def madalya(cx, cy):
    return (poly([(cx - 70, cy - 170), (cx - 20, cy - 170), (cx + 10, cy - 50), (cx - 30, cy - 50)], P["kirmizi"], sw=3) +
            poly([(cx + 70, cy - 170), (cx + 20, cy - 170), (cx - 10, cy - 50), (cx + 30, cy - 50)], P["mavi"], sw=3) +
            circle(cx, cy + 30, 90, P["sari"], sw=4) + circle(cx, cy + 30, 62, "#F9D86A", sw=3) +
            poly([(cx, cy - 10), (cx + 12, cy + 18), (cx + 42, cy + 20), (cx + 18, cy + 38), (cx + 26, cy + 68), (cx, cy + 50), (cx - 26, cy + 68), (cx - 18, cy + 38), (cx - 42, cy + 20), (cx - 12, cy + 18)], P["koyu_turuncu"], sw=2))


@gorsel
def P10():
    """Kerem'in anı kutusu: 1 bileklik 14.11.2016, 2 karne 2023-2024, 3 madalya 2025, 4 top 2022."""
    s = Sahne(1600, 1080)
    s.ekle(rect(0, 0, 1600, 1080, "#F3EBDD", sw=0))
    baslik_serit(s, 40, 20, 1520, "Kerem’in Anı Kutusu", P["lacivert"], 50, 80)
    nes = [bileklik(0, 0), karne(0, 0), madalya(0, 0), parca("futbol_topu", 0, 0, yukseklik=250, capa="merkez")]
    tag = [("Hastane bilekliği", "14.11.2016"), ("1. sınıf karnesi", "2023-2024"), ("Yüzme madalyası", "2025"), ("İlk maç topu", "2022")]
    for i in range(4):
        cx = 205 + i * 397
        s.ekle(rect(cx - 185, 130, 370, 640, P["beyaz"], rx=16, sw=3))
        s.ekle(f'<g transform="translate({f(cx)},{f(350)})">{nes[i]}</g>')
        s.ekle(numara(cx - 140, 175, str(i + 1)))
        s.ekle(rect(cx - 170, 530, 340, 220, P["acik_sari"], rx=12, sw=2.5))
        s.ekle(blok(cx, 535, tag[i][0], 310, B, kalin=True, orta_h=130), yazi(cx, 720, tag[i][1], 48, P["kirmizi"], kalin=True))
    s.ekle(poly([(380, 830), (1220, 830), (1290, 1070), (310, 1070)], "#D8A866", sw=3), rect(380, 800, 840, 40, "#C69050", sw=3))
    s.ekle(yazi(800, 980, "ANILARIM", 64, P["kahve"], kalin=True))
    return s


@gorsel
def P11():
    """Dört öğrenci zaman şeridi hakkında konuşuyor; Ayşe yanılıyor."""
    s = Sahne(1600, 1200)
    panel(s, 0, 0, 1600, 1200, [soluk(1600, 1200, 0.55)], arka="ap_sinif")
    veri = [("ece_on_duz", "Ece", "Şeride olayları eskiden yeniye dizeriz."),
            ("kerem_on_duz", "Kerem", "Doğduğum yıl şeridin en başında olur."),
            ("ayse_on_duz", "Ayşe", "Gelecek planlarımı şeridin en başına yazarım."),
            ("yusuf_on_duz", "Yusuf", "Yılları bilmek sıralamayı kolaylaştırır.")]
    for i, (pa, ism, m) in enumerate(veri):
        kx = 120 + (i % 2) * 800; cy = 570 + (i // 2) * 590
        s.ekle(parca(pa, kx, cy, yukseklik=430))
        s.ekle(etiket(kx, cy - 10, ism, B, dolgu=P["acik_sari"]))
        s.ekle(balon_yazi(kx + 120, cy - 530, 560, 260, kx + 60, cy - 370, m, 46))
    return s


@gorsel
def P12():
    """Ece'nin zaman şeridi: 2017, 2021, 2023, ?, 2025."""
    s = Sahne(1600, 1050)
    s.ekle(rect(0, 0, 1600, 1050, "#EEF5FA", sw=0))
    baslik_serit(s, 40, 20, 1520, "Ece’nin Zaman Şeridi", P["mavi"], 50, 80)
    v = [("2017", "Doğdum."), ("2021", "Anaokuluna başladım."), ("2023", "Okula başladım."), (None, None), ("2025", "Kitap okuma yarışmasına katıldım.")]
    r = [P["mor"], P["turuncu"], P["yesil"], None, P["kirmizi"]]
    y = 640
    ok_eksen(s, 30, 1570, y, 8)
    for i, (yy, m) in enumerate(v):
        cx = 170 + i * 315; w = 290
        if yy is None:
            s.ekle(rect(cx - w / 2, 150, w, 380, P["beyaz"], rx=14, sw=4, extra='stroke-dasharray="16 12"'), yazi(cx, 400, "?", 170, P["kirmizi"], kalin=True))
        else:
            s.ekle(kart(cx - w / 2, 150, w, 380, yy, m, r[i]))
        s.ekle(line(cx, 530, cx, y, sw=4, color=P["koyu_gri"]), circle(cx, y, 16, P["beyaz"], sw=4))
    s.ekle(kisi("ece_on_gosteren", 230, 1040, 340), etiket(230, 1010, "Ece", B, dolgu=P["acik_sari"]))
    s.ekle(kisi("kitap_yigini", 1400, 1030, 200), kisi("okul_cantasi", 1150, 1030, 200))
    return s


def cerceve_belge(cx, cy, w, h, baslik, yil, renk):
    o = rect(cx - w / 2 + 8, cy - h / 2 + 8, w, h, "#B9A88E", rx=6, sw=0)
    o += rect(cx - w / 2, cy - h / 2, w, h, renk, rx=6, sw=4) + rect(cx - w / 2 + 24, cy - h / 2 + 24, w - 48, h - 48, KAGIT, rx=4, sw=2.5)
    o += circle(cx, cy - h / 2 + 80, 34, P["sari"], sw=3) + poly([(cx, cy - h / 2 + 58), (cx + 9, cy - h / 2 + 76), (cx + 28, cy - h / 2 + 78), (cx + 13, cy - h / 2 + 90), (cx + 18, cy - h / 2 + 110), (cx, cy - h / 2 + 98), (cx - 18, cy - h / 2 + 110), (cx - 13, cy - h / 2 + 90), (cx - 28, cy - h / 2 + 78), (cx - 9, cy - h / 2 + 76)], P["koyu_turuncu"], sw=1.5)
    o += blok(cx, cy - h / 2 + 125, baslik, w - 70, B, kalin=True, orta_h=h - 250)
    o += yazi(cx, cy + h / 2 - 60, yil, 60, P["kirmizi"], kalin=True)
    return o


@gorsel
def P13():
    """Ayşe'nin duvarındaki belgeler: Resim 2024, Yüzme 2023, Okuma 2026, Teşekkür 2025."""
    s = Sahne(1600, 1100)
    panel(s, 0, 0, 1600, 1100, [soluk(1600, 1100, 0.6)], arka="ap_salon")
    s.ekle(rect(0, 0, 1600, 620, "#F6E7C9", sw=0, extra='opacity="0.92"'))
    v = [("Resim Yarışması Katılım Belgesi", "2024", P["mavi"]), ("Yüzme Kursu Belgesi", "2023", P["yesil"]),
         ("Okuma Ödülü", "2026", P["mor"]), ("Teşekkür Belgesi", "2025", P["koyu_turuncu"])]
    for i, (b, y_, r) in enumerate(v):
        s.ekle(cerceve_belge(205 + i * 397, 310, 360, 540, b, y_, r))
    s.ekle(kisi("ayse_on_gosteren", 800, 1090, 460), etiket(800, 1055, "Ayşe", B, dolgu=P["acik_sari"]))
    return s


@gorsel
def P14():
    """Kapı kasasındaki boy çizgileri: aşağıdan yukarı 2020, 2022, 2024, 2026; Yusuf ve babası."""
    s = Sahne(1600, 1100)
    s.ekle(rect(0, 0, 1600, 1100, "#EFE3CC", sw=0), rect(0, 1000, 1600, 100, "#C9A97C", sw=3))
    s.ekle(rect(560, 60, 420, 940, P["acik_kahve"], sw=4), rect(610, 110, 320, 890, "#8C6A48", sw=3), rect(640, 140, 260, 860, "#A98058", sw=2))
    s.ekle(circle(880, 600, 14, P["sari"], sw=2))
    for yil, yy in [("2020", 720), ("2022", 610), ("2024", 505), ("2026", 410)]:
        s.ekle(line(560, yy, 610, yy, sw=6, color=P["kirmizi"]))
        s.ekle(rect(330, yy - 34, 200, 68, P["beyaz"], rx=10, sw=3), yazi(430, yy + 17, yil, 48, P["kirmizi"], kalin=True))
        s.ekle(line(530, yy, 560, yy, sw=3, color=P["kirmizi"]))
    s.ekle(kisi("yusuf_on_duz", 1100, 1005, 600), etiket(1100, 970, "Yusuf", B, dolgu=P["acik_sari"]))
    s.ekle(kisi("baba_yan_gosteren", 1420, 1005, 820, ayna=True), etiket(1420, 970, "Babası", B, dolgu=P["acik_sari"]))
    s.ekle(kisi("kalemlik", 170, 1000, 150))
    return s


def takvim(s, x, y, baslik, ilk_sutun, gun_sayisi, isaret, cw=150, ch=120, renk=None):
    r = renk or P["kirmizi"]
    W = cw * 7
    s.ekle(rect(x, y, W, 100, r, rx=14, sw=3), yazi(x + W / 2, y + 68, baslik, 52, P["beyaz"], kalin=True))
    gunler = ["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz"]
    for j, g in enumerate(gunler):
        s.ekle(rect(x + j * cw, y + 100, cw, 76, P["acik_gri"], sw=2.5), yazi(x + j * cw + cw / 2, y + 154, g, B, kalin=True))
    for d in range(1, gun_sayisi + 1):
        k = ilk_sutun + d - 1; rr, cc = divmod(k, 7)
        xx = x + cc * cw; yy = y + 176 + rr * ch
        s.ekle(rect(xx, yy, cw, ch, P["beyaz"], sw=2))
        if d in isaret:
            s.ekle(circle(xx + cw / 2, yy + ch / 2, 50, "none", sw=8, extra=f'style="stroke:{isaret[d]}"'))
        s.ekle(yazi(xx + cw / 2, yy + ch / 2 + 17, str(d), 48, kalin=d in isaret))
    satir = (ilk_sutun + gun_sayisi + 6) // 7
    return y + 176 + satir * ch


def lejant_renk(s, x, y, ogeler, w=440, satir=100):
    s.ekle(rect(x, y, w, 30 + satir * len(ogeler), P["beyaz"], rx=14, sw=3))
    for i, (r, t) in enumerate(ogeler):
        cy = y + 15 + satir * i + satir / 2
        s.ekle(circle(x + 60, cy, 30, "none", sw=8, extra=f'style="stroke:{r}"'), yazi(x + 115, cy + 16, t, B, hiza="sol"))


@gorsel
def P15():
    """Ayşe'nin Eylül 2026 takvimi: 14 okul açıldı (kırmızı), 22 kitap fuarı (mavi), 30 müze gezisi (yeşil)."""
    s = Sahne(1600, 1000)
    takvim(s, 30, 30, "EYLÜL 2026", 1, 30, {14: P["kirmizi"], 22: P["mavi"], 30: P["yesil"]}, renk=P["lacivert"])
    lejant_renk(s, 1110, 40, [(P["kirmizi"], "Okul açıldı"), (P["mavi"], "Kitap fuarı"), (P["yesil"], "Müze gezisi")], w=470)
    s.ekle(kisi("ayse_on_gosteren", 1330, 990, 560, ayna=True), etiket(1330, 955, "Ayşe", B, dolgu=P["acik_sari"]))
    return s


@gorsel
def P16():
    """Kerem'in 3 fotoğrafı (1 ilk okul günü, 2 ilk bisiklet, 3 yüzme madalyası) + Kerem'in notu."""
    s = Sahne(1600, 1150)
    v = [("ap_okul_bahce", [kisi("kerem_on_duz", 200, 430, 300), kisi("okul_cantasi", 330, 430, 110)], "İlk okul günü"),
         ("ap_park", [kisi("kerem_on_duz", 160, 430, 270), kisi("bisiklet", 330, 430, 160)], "İlk bisiklet"),
         ("ap_sahil", [kisi("kerem_on_duz", 220, 440, 310), f'<g transform="translate(360,330) scale(0.55)">{madalya(0, 0)}</g>'], "Yüzme madalyası")]
    for i, (ap, ic, a) in enumerate(v):
        foto(s, 20 + i * 527, 20, 505, 540, ap, ic, no=i + 1, alt=a)
    s.ekle(rect(48, 618, 1150, 500, "#D9D4C7", rx=10, sw=0), rect(40, 610, 1150, 500, KAGIT, rx=10, sw=3))
    s.ekle(rect(40, 610, 1150, 90, P["acik_sari"], rx=10, sw=3), yazi(615, 672, "Kerem’in Notu", 50, kalin=True))
    for i, t in enumerate(["Okula 2023’te başladım.", "Bisiklet sürmeyi okuldan 2 yıl önce öğrendim.", "Yüzme madalyasını okuldan 2 yıl sonra aldım."]):
        s.ekle(line(70, 815 + i * 110, 1160, 815 + i * 110, sw=2, color=P["acik_mavi"]), yazi(80, 800 + i * 110, t, 46, hiza="sol"))
    s.ekle(kisi("kerem_on_gosteren", 1400, 1135, 500, ayna=True), etiket(1400, 1100, "Kerem", B, dolgu=P["acik_sari"]))
    return s


def ay_simge(cx, cy, r):
    return path(f"M{f(cx)},{f(cy-r)} A{f(r)},{f(r)} 0 1 0 {f(cx)},{f(cy+r)} A{f(r*0.75)},{f(r*0.9)} 0 1 1 {f(cx)},{f(cy-r)} Z", P["sari"], sw=3)


@gorsel
def P17():
    """Kerem'in bir günü: saat şeridi 07.00-21.00, K=07.30 L=12.00 M=15.30 N=20.00."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#F2F7FB", sw=0))
    baslik_serit(s, 40, 20, 1520, "Kerem’in Bir Günü", P["lacivert"], 50, 80)
    y = 470; x0, x1 = 130, 1450; st = (x1 - x0) / 14
    ok_eksen(s, 60, 1570, y)
    X = lambda h: x0 + (h - 7) * st
    for h in range(7, 22):
        s.ekle(line(X(h), y - 14, X(h), y + 14, sw=4))
        if h % 2 == 1: s.ekle(yazi(X(h), y + 66, f"{h:02d}.00", B, kalin=True))
    for h, hf in [(7.5, "K"), (12, "L"), (15.5, "M"), (20, "N")]:
        s.ekle(line(X(h), y - 14, X(h), y - 90, sw=4, color=P["kirmizi"]), harf(X(h), y - 120, hf))
    s.ekle(parca("gunes_disk", X(7), 260, yukseklik=110, capa="merkez"), ay_simge(X(21), 260, 52))
    s.ekle(kart(30, 570, 330, 290, "07.00", "Uyandım.", P["turuncu"]))
    s.ekle(kart(1240, 570, 330, 290, "21.00", "Uyudum.", P["lacivert"]))
    s.ekle(kisi("kerem_on_duz", 800, 890, 320), etiket(800, 860, "Kerem", B, dolgu=P["acik_sari"]))
    return s


@gorsel
def P18():
    """Ece'nin albümü: doğum yılı 2017; 3 yaşında (ev, balon), 6 yaşında (deniz), 9 yaşında (okul)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(10, 10, 1580, 980, "#7A4E2D", rx=24, sw=3), rect(40, 40, 1520, 920, "#F7EFE0", rx=12, sw=2))
    s.ekle(rect(230, 60, 1140, 100, P["acik_sari"], rx=14, sw=3), yazi(800, 125, "Ece’nin Albümü · Doğum yılım: 2017", 46, kalin=True))
    v = [("ap_salon", [kisi("ece_on_duz", 180, 540, 230), kisi("balonlar", 340, 540, 260)], "3 yaşında"),
         ("ap_sahil", [kisi("ece_on_duz", 220, 550, 300)], "6 yaşında"),
         ("ap_okul_bahce", [kisi("ece_on_duz", 200, 540, 360), kisi("okul_cantasi", 340, 540, 120)], "9 yaşında")]
    for i, (ap, ic, a) in enumerate(v):
        foto(s, 70 + i * 495, 200, 470, 700, ap, ic, alt=a, alt_boy=50)
    return s


@gorsel
def P19():
    """Yusuf'un günlüğü: 18 Haziran notu hatalı (doğum günü 20 Haziran)."""
    s = Sahne(1600, 1150)
    s.ekle(rect(0, 0, 1600, 1150, "#E8EEF2", sw=0))
    s.ekle(rect(68, 38, 1180, 1080, "#C9D2DA", rx=12, sw=0), rect(60, 30, 1180, 1080, P["beyaz"], rx=12, sw=3))
    for i in range(14): s.ekle(circle(60, 90 + i * 72, 14, P["acik_gri"], sw=3))
    s.ekle(line(300, 30, 300, 1110, sw=3, color=P["kirmizi"]))
    s.ekle(yazi(650, 120, "Yusuf’un Günlüğü", 56, P["lacivert"], kalin=True))
    v = [("18 Haziran", "Doğum günüm geçti, pastamı yedik."), ("19 Haziran", "Yarın doğum günüm, çok heyecanlıyım!"),
         ("20 Haziran", "Bugün 10 yaşıma girdim."), ("21 Haziran", "Dün aldığım hediye kitabı okudum.")]
    for i, (d, t) in enumerate(v):
        yy = 200 + i * 225
        s.ekle(line(100, yy + 200, 1220, yy + 200, sw=2, color=P["acik_mavi"]))
        s.ekle(blok(185, yy + 60, d.split(), 220, 46, P["kirmizi"], kalin=True))
        s.ekle(blok(330, yy + 75, t, 870, 48, hiza="sol"))
    s.ekle(kisi("yusuf_on_duz", 1420, 1130, 520), etiket(1420, 1095, "Yusuf", B, dolgu=P["acik_sari"]))
    return s


@gorsel
def P20():
    """Dört arkadaş, doğum ay-yıl kartları: Ece Mart 2017, Kerem Kasım 2016, Ayşe Ocak 2017, Yusuf Haziran 2016."""
    s = Sahne(1600, 1100)
    panel(s, 0, 0, 1600, 1100, [soluk(1600, 1100, 0.5)], arka="ap_okul_bahce")
    v = [("ece_on_duz", "Ece", "Mart 2017", P["mor"]), ("kerem_on_duz", "Kerem", "Kasım 2016", P["mavi"]),
         ("ayse_on_duz", "Ayşe", "Ocak 2017", P["yesil"]), ("yusuf_on_duz", "Yusuf", "Haziran 2016", P["kirmizi"])]
    for i, (ad, ism, t, r) in enumerate(v):
        cx = 205 + i * 397
        s.ekle(kart(cx - 180, 40, 360, 250, ism, None, r))
        s.ekle(yazi(cx, 160, "Doğum:", B), yazi(cx, 240, t, B, kalin=True))
        s.ekle(kisi(ad, cx, 1080, 600))
    return s


@gorsel
def P21():
    """Ece'nin fotoğrafları: taşınma günü 20.08.2021, köydeki evimiz 12.05.2019, şehirde okulum 11.09.2023."""
    s = Sahne(1600, 760)
    v = [("ap_sokak", [kisi("kamyon", 330, 470, 230), kisi("ece_on_duz", 110, 470, 260)], "20.08.2021", "Taşınma günü"),
         ("ap_koy", [kisi("koy_evi", 330, 440, 250), kisi("ece_on_duz", 110, 470, 230)], "12.05.2019", "Köydeki evimiz"),
         ("ap_sehir", [kisi("okul", 300, 440, 250), kisi("ece_on_duz", 100, 470, 300), kisi("okul_cantasi", 190, 470, 100)], "11.09.2023", "Şehirde okulum")]
    for i, (ap, ic, d, a) in enumerate(v):
        foto(s, 20 + i * 527, 20, 505, 720, ap, ic, tarih=d, no=i + 1, alt=a)
    return s


def karo(W, H):
    o = rect(0, 0, W, H, "#DDEFF5", sw=0)
    for i in range(0, int(W), 60): o += line(i, 0, i, H, sw=1.5, color="#B8D6E2")
    for j in range(0, int(H), 60): o += line(0, j, W, j, sw=1.5, color="#B8D6E2")
    return o


@gorsel
def P22():
    """Kerem'in sabahı, karışık 4 kare: 1 servis 07.50, 2 uyandım 07.00, 3 kahvaltı 07.30, 4 diş fırçalama 07.15."""
    s = Sahne(1600, 1280)
    v = [("ap_sokak", [kisi("okul_servisi", 470, 470, 220), kisi("kerem_on_duz", 170, 480, 280)], "07.50", "Servise bindim."),
         ("ap_salon", [kisi("saat_duvar", 560, 190, 120), kisi("kerem_on_duz", 300, 480, 290)], "07.00", "Uyandım."),
         ("ap_mutfak", [kisi("kerem_on_duz", 200, 480, 290), kisi("ekmek", 470, 470, 90)], "07.30", "Kahvaltı yaptım."),
         (None, [karo(730, 520), rect(360, 150, 220, 150, "#CFE8F3", rx=12, sw=3), rect(380, 320, 200, 26, P["acik_gri"], rx=6, sw=2), path("M360,350 L600,350 L570,420 L390,420 Z", P["beyaz"], sw=3), rect(460, 420, 40, 100, P["beyaz"], sw=3), kisi("kerem_on_duz", 200, 480, 300), kisi("dis_fircasi", 430, 320, 100), kisi("sabun", 540, 320, 50)], "07.15", "Dişlerimi fırçaladım.")]
    poz = [(25, 20), (815, 20), (25, 650), (815, 650)]
    for i, ((x, y), (ap, ic, d, a)) in enumerate(zip(poz, v), 1):
        foto(s, x, y, 760, 610, ap, ic, tarih=d, no=i, alt=a)
    return s


@gorsel
def P23():
    """Ece'nin 'Ben Kimim?' posteri: doğum 2017, kardeşi doğduğunda 5 yaşında, kardeşin yılı ?"""
    s = Sahne(1600, 960)
    s.ekle(rect(0, 0, 1600, 960, "#F1E9F7", sw=0))
    kagit(s, 30, 30, 1540, 900, "#FFFDF6")
    s.ekle(rect(30, 30, 1540, 120, P["mor"], rx=10, sw=3), yazi(800, 112, "Ben Kimim?", 64, P["beyaz"], kalin=True))
    foto(s, 70, 200, 450, 620, "ap_park", [kisi("ece_on_duz", 210, 560, 440)])
    y0 = 260
    for i, t in enumerate(["Adım: Ece", "Doğduğum yıl: 2017"]):
        s.ekle(yazi(590, y0 + i * 110, t, 54, hiza="sol", kalin=i == 1))
    s.ekle(blok(590, y0 + 230, ["Kardeşim doğduğunda", "5 yaşındaydım."], 900, 54, hiza="sol"))
    s.ekle(yazi(590, y0 + 470, "Kardeşimin doğduğu yıl:", 54, hiza="sol", kalin=True))
    s.ekle(rect(590, y0 + 510, 280, 120, P["beyaz"], rx=14, sw=4, extra='stroke-dasharray="14 10"'), yazi(730, y0 + 600, "?", 90, P["kirmizi"], kalin=True))
    return s


@gorsel
def P24():
    """4-B sınıfı doğum günleri tablosu: Selin 14 Mart, Ahmet 3 Kasım, Zehra 2 Ekim, Ömer 20 Haziran."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#FFF7EC", sw=0))
    baslik_serit(s, 40, 20, 1520, "4-B Sınıfı Doğum Günleri", P["koyu_turuncu"], 50, 80)
    rows = [("Öğrenci", "Gün", "Ay"), ("Selin", "14", "Mart"), ("Ahmet", "3", "Kasım"), ("Zehra", "2", "Ekim"), ("Ömer", "20", "Haziran")]
    tablo(s, 60, 140, [380, 220, 360], rows, h=140, renk=P["koyu_turuncu"], boy=50)
    s.ekle(kisi("kek", 1300, 800, 300), kisi("balonlar", 1300, 480, 330), kisi("konfeti", 1500, 870, 160))
    return s


def bilet(x, y, w, h, ad, tarih, renk):
    o = rect(x + 8, y + 8, w, h, "#CFC9BC", rx=16, sw=0) + rect(x, y, w, h, P["beyaz"], rx=16, sw=3)
    o += rect(x, y, 170, h, renk, rx=16, sw=3) + rect(x + 150, y + 2, 20, h - 4, renk, sw=0)
    o += line(x + 170, y + 10, x + 170, y + h - 10, sw=3, extra='stroke-dasharray="10 8"') if False else f'<line x1="{x+170}" y1="{y+10}" x2="{x+170}" y2="{y+h-10}" stroke="{K}" stroke-width="3" stroke-dasharray="10 8"/>'
    o += yazi(x + 85, y + h / 2 + 22, "BİLET", 40, P["beyaz"], kalin=True, ) if False else f'<text x="{x+95}" y="{y+h/2}" font-family="{FONT}" font-size="44" fill="#FFFFFF" font-weight="bold" text-anchor="middle" transform="rotate(-90 {x+95} {y+h/2})" dy="15">BİLET</text>'
    o += yazi(x + 190 + (w - 190) / 2, y + 95, ad, 52, renk, kalin=True)
    o += yazi(x + 190 + (w - 190) / 2, y + 185, "Tarih: " + tarih, 48)
    return o


@gorsel
def P25():
    """Ece'nin bilet koleksiyonu: Sinema 12.10.2025, Tiyatro 03.02.2026, Müze 21.06.2025, Hayvanat Bahçesi 15.09.2025."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#EDE4D3", sw=0))
    baslik_serit(s, 40, 20, 1520, "Ece’nin Bilet Koleksiyonu", P["kahve"], 50, 80)
    v = [("Sinema", "12.10.2025", P["mavi"]), ("Tiyatro", "03.02.2026", P["kirmizi"]),
         ("Müze", "21.06.2025", P["koyu_yesil"]), ("Hayvanat Bahçesi", "15.09.2025", P["koyu_turuncu"])]
    for i, (a, d, r) in enumerate(v):
        rr, cc = divmod(i, 2)
        s.ekle(bilet(40 + cc * 780, 150 + rr * 360, 740, 270, a, d, r))
    return s


@gorsel
def P26():
    """Ece'nin yaş şeridi: 0 doğdum, 5 kardeşim doğdu, 6 okula başladım, 8 kitap yarışması."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#FBF3F6", sw=0))
    baslik_serit(s, 40, 20, 1520, "Ece’nin Yaş Şeridi", P["mor"], 50, 80)
    y = 600; x0 = 120; st = 130
    ok_eksen(s, 60, 1570, y)
    for a in range(11):
        s.ekle(line(x0 + a * st, y - 16, x0 + a * st, y + 16, sw=5), yazi(x0 + a * st, y + 66, str(a), 48, kalin=True))
    s.ekle(yazi(800, y + 140, "Ece’nin yaşı", 48, P["koyu_gri"], kalin=True))
    v = [(0, "Doğdum.", P["mor"], 20), (5, "Kardeşim doğdu.", P["mavi"], None), (6, "Okula başladım.", P["yesil"], None), (8, "Kitap yarışmasına katıldım.", P["kirmizi"], None)]
    poz = {0: 175, 5: 500, 6: 830, 8: 1160}
    for a, t, r, _ in v:
        cx = poz[a]; xa = x0 + a * st
        s.ekle(kart(cx - 155, 150, 310, 300, f"{a} yaşında" if a else "0 yaşında", t, r, ust_boy=44))
        s.ekle(kesik(cx, 450, xa, y - 16, P["koyu_gri"], 4), circle(xa, y, 14, r, sw=3))
    s.ekle(kisi("ece_on_duz", 1460, 990, 300))
    return s


@gorsel
def P27():
    """4-B sınıfının ortak zaman şeridi: 2023 okuma bayramı, 2024 hayvanat bahçesi, 2025 tiyatro, 2026 bilim şenliği."""
    s = Sahne(1600, 1050)
    panel(s, 0, 0, 1600, 1050, [soluk(1600, 1050, 0.6)], arka="ap_okul_bahce")
    baslik_serit(s, 40, 20, 1520, "4-B Sınıfının Zaman Şeridi", P["koyu_yesil"], 50, 80)
    v = [("2023", "1. sınıf: Okuma bayramı", P["mor"]), ("2024", "2. sınıf: Hayvanat bahçesi gezisi", P["mavi"]),
         ("2025", "3. sınıf: Tiyatro gösterisi", P["turuncu"]), ("2026", "4. sınıf: Bilim şenliği", P["kirmizi"])]
    for i, (y_, t, r) in enumerate(v):
        cx = 205 + i * 397
        s.ekle(kart(cx - 180, 160, 360, 400, y_, t, r))
    ok_eksen(s, 40, 1560, 640, 8)
    s.ekle(kisi("ogrt_e_yan_gosteren", 250, 1040, 430) if "ogrt_e_yan_gosteren" in D else "", kisi("ayse_on_duz", 700, 1040, 330), kisi("kerem_on_duz", 950, 1040, 330), kisi("ece_on_duz", 1200, 1040, 320), kisi("yusuf_on_duz", 1430, 1040, 330))
    return s


@gorsel
def P28():
    """Ece'nin 4. sınıf yılı: Eylül-Haziran ay şeridi, K=Ekim L=Ocak M=Nisan N=Haziran; kartlar Eylül, Kasım, Şubat."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#F5F9EE", sw=0))
    baslik_serit(s, 40, 20, 1520, "Ece’nin 4. Sınıf Yılı (2026-2027)", P["koyu_yesil"], 50, 80)
    aylar = ["Eylül", "Ekim", "Kasım", "Aralık", "Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran"]
    y = 620; x0 = 95; st = 154
    ok_eksen(s, 40, 1580, y)
    X = {a: x0 + i * st for i, a in enumerate(aylar)}
    for i, a in enumerate(aylar):
        xx = X[a] - (8 if a == "Haziran" else 0)
        s.ekle(line(X[a], y - 16, X[a], y + 16, sw=5), yazi(xx, y + 68 + (0 if i % 2 == 0 else 62), a, B, kalin=True))
    for a, t, r in [("Eylül", "Okul açıldı.", P["mor"]), ("Kasım", "Kitap fuarı", P["mavi"]), ("Şubat", "Karne aldım.", P["turuncu"])]:
        cx = {"Eylül": 165, "Kasım": 450, "Şubat": X["Şubat"]}[a]
        s.ekle(kart(cx - 125, 140, 250, 260, a, t, r, ust_boy=44), kesik(cx, 400, X[a], y - 16, P["koyu_gri"], 4))
    for a, h in [("Ekim", "K"), ("Ocak", "L"), ("Nisan", "M"), ("Haziran", "N")]:
        s.ekle(line(X[a], y - 16, X[a], y - 70, sw=4, color=P["kirmizi"]), harf(X[a], y - 100, h))
    return s


@gorsel
def P29():
    """Yusuf'un dedesi anlatıyor: okula başladığı yıl elektrik geldi; okulu 1967'de bitirdi, 5 yıl okudu."""
    s = Sahne(1600, 1100)
    panel(s, 0, 0, 1600, 1100, [soluk(1600, 1100, 0.45)], arka="ap_salon")
    s.ekle(kisi("dede_yan_oturan", 420, 1080, 620), etiket(420, 1050, "Dede", B, dolgu=P["acik_sari"]))
    s.ekle(kisi("yusuf_yan_oturan", 1200, 1080, 500, ayna=True), etiket(1200, 1050, "Yusuf", B, dolgu=P["acik_sari"]))
    s.ekle(balon_yazi(40, 40, 700, 240, 430, 470, "Okula başladığım yıl köyümüze elektrik geldi.", 48))
    s.ekle(balon_yazi(780, 120, 700, 240, 520, 470, "Okulu 1967’de bitirdim. Beş yıl okudum.", 48))
    return s


def karne_buyuk(cx, cy, sinif, yil, renk, bos=False):
    w, h = 330, 470
    if bos:
        return rect(cx - w / 2, cy - h / 2, w, h, P["beyaz"], rx=12, sw=4, extra='stroke-dasharray="16 12"') + yazi(cx, cy + 50, "?", 160, P["kirmizi"], kalin=True)
    o = rect(cx - w / 2 + 8, cy - h / 2 + 8, w, h, "#C7BCA8", rx=12, sw=0) + rect(cx - w / 2, cy - h / 2, w, h, renk, rx=12, sw=3)
    o += rect(cx - w / 2 + 30, cy - h / 2 + 40, w - 60, 100, P["beyaz"], rx=8, sw=2.5) + yazi(cx, cy - h / 2 + 110, "KARNE", 52, kalin=True)
    o += rect(cx - w / 2 + 30, cy - 40, w - 60, 200, P["beyaz"], rx=8, sw=2.5)
    o += yazi(cx, cy + 30, sinif, 50, kalin=True) + yazi(cx, cy + 115, yil, 46)
    return o


@gorsel
def P30():
    """Kerem'in karneleri: 1. sınıf 2023-2024, 2. sınıf 2024-2025, 3. sınıf 2025-2026, ?"""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#EEF2F6", sw=0))
    baslik_serit(s, 40, 20, 1520, "Kerem’in Karneleri", P["lacivert"], 50, 80)
    v = [("1. Sınıf", "2023-2024", P["kirmizi"]), ("2. Sınıf", "2024-2025", P["mavi"]), ("3. Sınıf", "2025-2026", P["yesil"])]
    for i, (a, b_, r) in enumerate(v):
        s.ekle(karne_buyuk(205 + i * 397, 400, a, b_, r))
    s.ekle(karne_buyuk(205 + 3 * 397, 400, "", "", None, bos=True))
    s.ekle(rect(0, 660, 1600, 30, P["kahve"], sw=3))
    s.ekle(kisi("kerem_on_gosteren", 800, 990, 290), etiket(800, 960, "Kerem", B, dolgu=P["acik_sari"]))
    return s


def dalga(cx, cy):
    o = ""
    for k in range(3):
        yy = cy - 30 + k * 30
        o += path(f"M{cx-80},{yy} q20,-20 40,0 t40,0 t40,0 t40,0", "none", sw=7, extra=f'style="stroke:{P["mavi"]}"')
    return o


@gorsel
def P31():
    """Kerem'in bu haftası: Pzt kütüphane, Salı yüzme, Çarş resim, Perş satranç (BUGÜN), Cuma tiyatro."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#FFF9EF", sw=0))
    baslik_serit(s, 40, 20, 1520, "Kerem’in Bu Haftası", P["koyu_turuncu"], 50, 80)
    gun = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"]
    akt = ["Kütüphane", "Yüzme", "Resim", "Satranç", "Tiyatro"]
    ikon = [parca("kitap_yigini", 0, 60, yukseklik=150, capa="alt"), dalga(0, 0), parca("boya_paleti", 0, 60, yukseklik=140, capa="alt"),
            parca("satranc", 0, 60, yukseklik=120, capa="alt"), parca("bilet_bos", 0, 60, yukseklik=110, capa="alt")]
    for i in range(5):
        x = 40 + i * 306
        bug = i == 3
        s.ekle(rect(x, 260, 290, 100, P["kirmizi"] if bug else P["lacivert"], rx=12, sw=3), yazi(x + 145, 325, gun[i], B, P["beyaz"], kalin=True))
        s.ekle(rect(x, 370, 290, 420, "#FFF2D6" if bug else P["beyaz"], rx=12, sw=5 if bug else 3))
        s.ekle(f'<g transform="translate({x+145},{540})">{ikon[i]}</g>')
        s.ekle(yazi(x + 145, 700, akt[i], B, kalin=True))
    s.ekle(rect(40 + 3 * 306 + 20, 130, 250, 80, P["kirmizi"], rx=40, sw=3), yazi(40 + 3 * 306 + 145, 186, "BUGÜN", 48, P["beyaz"], kalin=True))
    s.ekle(ok(40 + 3 * 306 + 145, 212, 40 + 3 * 306 + 145, 255, P["kirmizi"], 8, 30))
    return s


@gorsel
def P32():
    """Ayşe'nin şeridi (yıl + yaş): 2020 kardeşim doğdu '5 yaşında' hatalı (3 olmalı)."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#F0F7EE", sw=0))
    baslik_serit(s, 40, 20, 1520, "Ayşe’nin Zaman Şeridi", P["koyu_yesil"], 50, 80)
    v = [("2017", ["Doğdum."], None, P["mor"]), ("2020", ["Kardeşim", "doğdu."], "5 yaşında", P["mavi"]),
         ("2023", ["Okula", "başladım."], "6 yaşında", P["yesil"]), ("2025", ["Satranç", "öğrendim."], "8 yaşında", P["turuncu"]),
         ("2026", ["4. sınıfa", "geçtim."], "9 yaşında", P["kirmizi"])]
    for i, (y_, t, a, r) in enumerate(v):
        cx = 170 + i * 315
        s.ekle(kart(cx - 148, 150, 296, 420, y_, None, r))
        s.ekle(blok(cx, 240, t, 270, B, orta_h=190))
        if a:
            s.ekle(rect(cx - 128, 450, 256, 90, P["acik_sari"], rx=12, sw=2.5), yazi(cx, 511, a, B, P["kirmizi"], kalin=True))
    ok_eksen(s, 40, 1560, 640, 8)
    s.ekle(yazi(800, 710, "Eskiden yeniye", B, P["koyu_gri"], kalin=True, italik=True))
    s.ekle(kisi("ayse_on_duz", 300, 990, 260), kisi("satranc", 1250, 980, 170))
    return s


@gorsel
def P33():
    """Ece'nin ailesindeki yaşlar (2026) sütun grafiği: Dede 70, Nine 66, Baba 41, Anne 38, Ece 9."""
    plt = mpl()
    fig, ax = plt.subplots(figsize=(8, 5.2), dpi=200)
    ad = ["Dedesi", "Ninesi", "Babası", "Annesi", "Ece"]; v = [70, 66, 41, 38, 9]
    ax.bar(ad, v, color=[P["kahve"], P["mor"], P["mavi"], P["kirmizi"], P["turuncu"]], edgecolor=K, linewidth=1.5, width=0.6)
    for i, t in enumerate(v):
        ax.text(i, t + 1.5, str(t), ha="center", fontsize=17, fontweight="bold")
    ax.set_ylim(0, 80); ax.set_yticks(range(0, 81, 10))
    ax.set_ylabel("Yaş", fontsize=17, fontweight="bold")
    ax.set_title("Ece’nin Ailesindeki Yaşlar (2026)", fontsize=20, fontweight="bold", pad=12)
    ax.tick_params(labelsize=16); ax.grid(axis="y", color="#D0D4DA", linewidth=1); ax.set_axisbelow(True)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(KLASOR, f"{KOD}_P33.png"), facecolor="white"); plt.close(fig)
    return None


@gorsel
def P34():
    """Kütüphanede 4 öğrenci kaynak önerisi; Yusuf'unki yanlış."""
    s = Sahne(1600, 1200)
    panel(s, 0, 0, 1600, 1200, [soluk(1600, 1200, 0.55)], arka="ap_kutuphane")
    veri = [("ece_on_duz", "Ece", "Bebeklik fotoğraflarım ilk adımımı gösterebilir."),
            ("kerem_on_duz", "Kerem", "Karnelerim okula başladığım yılı gösterir."),
            ("ayse_on_duz", "Ayşe", "Annemin anlattıkları olayları sıralamama yardım eder."),
            ("yusuf_on_duz", "Yusuf", "Yarının hava durumu geçen yılımı anlatır.")]
    for i, (pa, ism, m) in enumerate(veri):
        kx = 700 + (i % 2) * 800; cy = 570 + (i // 2) * 590
        s.ekle(parca(pa, kx, cy, yukseklik=430))
        s.ekle(etiket(kx, cy - 10, ism, B, dolgu=P["acik_sari"]))
        s.ekle(balon_yazi(kx - 680, cy - 530, 600, 270, kx - 60, cy - 370, m, B))
    return s


# ================================================================ OYSS görselleri
@gorsel
def P35():
    """OYSS: Ece'nin 4 fotoğrafı: 1 bisiklet yarışı 15.05.2025, 2 anaokulu gösterisi 10.06.2021, 3 kardeşimle bayram 02.05.2022, 4 köydeki bahçemiz 18.07.2019."""
    s = Sahne(1600, 1300)
    v = [("ap_park", [kisi("ece_on_duz", 230, 520, 340), kisi("bisiklet", 470, 520, 190)], "15.05.2025", "Bisiklet yarışı"),
         ("ap_sahne", [kisi("ece_on_duz", 360, 500, 250)], "10.06.2021", "Anaokulu gösterisi"),
         ("ap_salon", [kisi("ece_on_duz", 220, 520, 280), kisi("cay_takimi", 470, 520, 120), kisi("nine_on_duz", 600, 520, 380)], "02.05.2022", "Bayram ziyareti"),
         ("ap_koy", [kisi("ece_on_duz", 300, 520, 200), kisi("tavuk", 480, 520, 100)], "18.07.2019", "Köydeki bahçemiz")]
    poz = [(25, 20), (815, 20), (25, 665), (815, 665)]
    for i, ((x, y), (ap, ic, d, a)) in enumerate(zip(poz, v), 1):
        foto(s, x, y, 760, 620, ap, ic, tarih=d, no=i, alt=a)
    return s


@gorsel
def P36():
    """OYSS: Ayşe'nin duvardaki boy cetveli: 6 yaş 112, 7 yaş 118, 8 yaş 123, 9 yaş 130 cm."""
    s = Sahne(1600, 1150)
    s.ekle(rect(0, 0, 1600, 1150, "#F3E9D6", sw=0), rect(0, 1060, 1600, 90, "#C9A97C", sw=3))
    top, alt_, cm0, cm1 = 80, 1060, 90, 145
    Y = lambda c: alt_ - (c - 0) * (alt_ - top) / cm1 if False else alt_ - (c - cm0) * (alt_ - top - 60) / (cm1 - cm0) - 60
    s.ekle(rect(560, top - 20, 150, alt_ - top + 20, "#FFF3C4", rx=8, sw=3))
    for c in range(cm0, cm1 + 1):
        yy = Y(c); L_ = 60 if c % 10 == 0 else (40 if c % 5 == 0 else 22)
        s.ekle(line(560, yy, 560 + L_, yy, sw=3 if c % 5 == 0 else 1.5))
        if c % 10 == 0: s.ekle(yazi(700, yy + 16, str(c), B, kalin=True, hiza="sag"))
    s.ekle(yazi(635, top + 30, "cm", B, kalin=True))
    for a, c in [("6 yaş", 112), ("7 yaş", 118), ("8 yaş", 123), ("9 yaş", 130)]:
        yy = Y(c)
        s.ekle(line(480, yy, 720, yy, sw=6, color=P["kirmizi"]))
        s.ekle(rect(250, yy - 34, 220, 68, P["beyaz"], rx=10, sw=3), yazi(360, yy + 16, a, B, P["kirmizi"], kalin=True))
    h9 = alt_ - Y(130)
    s.ekle(kisi("ayse_on_duz", 900, alt_, h9), etiket(900, alt_ + 40, "Ayşe", B, dolgu=P["acik_sari"]))
    s.ekle(kisi("anne_yan_gosteren", 1300, alt_, 820, ayna=True))
    return s


@gorsel
def P37():
    """OYSS: Kerem'in masadaki belgeleri: Kitap Kurdu 2026, Anaokulu 2023, Yüzme 2025, Satranç 2024."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#B98A5E", sw=0))
    for i in range(0, 1600, 200): s.ekle(line(i, 0, i + 120, 900, sw=2, color="#A87A50"))
    v = [("Kitap Kurdu Ödülü", "2026", P["mor"], -4), ("Anaokulu Belgesi", "2023", P["mavi"], 3), ("Yüzme Başarı Belgesi", "2025", P["yesil"], -2), ("Satranç Katılım Belgesi", "2024", P["koyu_turuncu"], 4)]
    for i, (b, y_, r, a) in enumerate(v):
        cx = 205 + i * 397
        s.ekle(f'<g transform="rotate({a} {cx} 450)">' + cerceve_belge(cx, 450, 350, 620, b, y_, r) + "</g>")
        s.ekle(numara(cx - 130, 170, str(i + 1)))
    return s


@gorsel
def P38():
    """OYSS: Yusuf'un defteri 'Dedemin anlattıkları' (karışık): 1962 okul, 1975 evlilik, 1970 askerlik, +2 yıl baba."""
    s = Sahne(1600, 1050)
    s.ekle(rect(0, 0, 1600, 1050, "#E9F0E4", sw=0))
    s.ekle(rect(58, 38, 1100, 980, "#C9D2C0", rx=12, sw=0), rect(50, 30, 1100, 980, P["beyaz"], rx=12, sw=3))
    s.ekle(yazi(600, 120, "Dedemin Anlattıkları", 56, P["koyu_yesil"], kalin=True))
    v = ["Okula 1962’de başladım.", "1975’te ninenle evlendim.", "1970’te askere gittim.", "Evlendikten iki yıl sonra baban doğdu."]
    for i, t in enumerate(v):
        yy = 230 + i * 190
        s.ekle(numara(120, yy, str(i + 1), P["koyu_yesil"]))
        s.ekle(blok(180, yy + 16, t, 920, 50, hiza="sol"))
        s.ekle(line(90, yy + 95, 1110, yy + 95, sw=2, color=P["acik_mavi"]))
    s.ekle(kisi("dede_on_duz", 1380, 1030, 640), etiket(1380, 1000, "Dede", B, dolgu=P["acik_sari"]))
    return s


@gorsel
def P39():
    """OYSS: Kerem'in yıl çarkı: Ocak karne, Nisan 23 Nisan, Temmuz deniz tatili, Kasım doğum günü."""
    s = Sahne(1600, 1560)
    s.ekle(rect(0, 0, 1600, 1560, "#FBF8F0", sw=0))
    cx, cy, r0, r1 = 800, 780, 300, 470
    renk = [P["acik_mavi"], P["acik_mavi"], P["cimen"], P["cimen"], P["cimen"], P["acik_sari"], P["acik_sari"], P["acik_sari"], "#F6C79B", "#F6C79B", "#F6C79B", P["acik_mavi"]]
    renk = [P["acik_mavi"]] + [P["cimen"]] * 0 + renk[1:]
    for i, ay in enumerate(AYLAR):
        a0 = math.radians(-90 + i * 30); a1 = math.radians(-90 + (i + 1) * 30)
        p = (f"M{f(cx+r1*math.cos(a0))},{f(cy+r1*math.sin(a0))} A{r1},{r1} 0 0 1 {f(cx+r1*math.cos(a1))},{f(cy+r1*math.sin(a1))} "
             f"L{f(cx+r0*math.cos(a1))},{f(cy+r0*math.sin(a1))} A{r0},{r0} 0 0 0 {f(cx+r0*math.cos(a0))},{f(cy+r0*math.sin(a0))} Z")
        mev = [P["acik_mavi"], P["cimen"], P["acik_sari"], "#F6C79B"][((i + 1) % 12) // 3]
        s.ekle(path(p, mev, sw=3))
        am = math.radians(-90 + (i + 0.5) * 30); rm = (r0 + r1) / 2
        tx, ty = cx + rm * math.cos(am), cy + rm * math.sin(am)
        rot = math.degrees(am) + 90
        if 90 < rot < 270: rot -= 180
        s.ekle(f'<g transform="rotate({f(rot)} {f(tx)} {f(ty)})">' + yazi(tx, ty + 15, ay, B, kalin=len(ay) <= 5) + "</g>")
    s.ekle(circle(cx, cy, r0 - 10, P["beyaz"], sw=3), blok(cx, cy - 120, ["Kerem’in", "Yılı"], 300, 56, P["lacivert"], kalin=True))
    s.ekle(kisi("kerem_on_duz", cx, cy + 250, 260))
    olay = {0: (karne(0, 0), "Karne", 0.4), 3: (parca("bayrak_dizisi", 0, 0, yukseklik=80, capa="merkez"), "23 Nisan", 1), 6: (parca("kiyi", 0, 0, yukseklik=110, capa="merkez"), "Deniz tatili", 1), 10: (parca("kek", 0, 0, yukseklik=120, capa="merkez"), "Doğum günüm", 1)}
    for i, (svg, t, sc) in olay.items():
        am = math.radians(-90 + (i + 0.5) * 30)
        x, y = {0: (1010, 120), 3: (1410, 1110), 6: (560, 1450), 10: (290, 270)}[i]
        bw = 360 if i == 10 else 300
        s.ekle(line(cx + (r1 + 5) * math.cos(am), cy + (r1 + 5) * math.sin(am), x, y, sw=4, color=P["koyu_gri"]))
        s.ekle(rect(x - bw / 2, y - 95, bw, 195, P["beyaz"], rx=16, sw=3))
        s.ekle(f'<g transform="translate({f(x)},{f(y-25)}) scale({sc})">{svg}</g>', yazi(x, y + 80, t, B, kalin=True))
    return s


@gorsel
def P40():
    """OYSS: Ece'nin yaşam yolu: 0 doğdum, 6 okula başladım, ?, 9 bilim şenliği."""
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#DDEFC9", sw=0))
    s.ekle(rect(40, 20, 1520, 80, P["koyu_yesil"], rx=16, sw=0), yazi(800, 76, "Ece’nin Yaşam Yolu", 50, P["beyaz"], kalin=True))
    pts = [(170, 820), (560, 620), (1000, 760), (1400, 520)]
    s.ekle(path("M60,900 C300,860 380,620 560,620 S850,800 1000,760 S1250,520 1560,420", "none", sw=110, extra=f'style="stroke:{P["kum"]}"'))
    s.ekle(path("M60,900 C300,860 380,620 560,620 S850,800 1000,760 S1250,520 1560,420", "none", sw=6, extra='style="stroke:#FFFFFF" stroke-dasharray="20 18"'))
    v = [("0 yaş", "Doğdum.", P["mor"]), ("6 yaş", "Okula başladım.", P["yesil"]), (None, None, None), ("9 yaş", "Bilim şenliği", P["kirmizi"])]
    for (x, y), (a, t, r) in zip(pts, v):
        s.ekle(circle(x, y, 34, P["gri"], sw=3))
        if a is None:
            s.ekle(rect(x - 140, y - 330, 280, 260, P["beyaz"], rx=14, sw=4, extra='stroke-dasharray="16 12"'), yazi(x, y - 150, "?", 140, P["kirmizi"], kalin=True))
        else:
            s.ekle(kart(x - 140, y - 330, 280, 260, a, t, r))
        s.ekle(line(x, y - 70, x, y - 34, sw=4))
    s.ekle(kisi("ece_on_gosteren", 1420, 990, 320, ayna=True))
    return s


@gorsel
def P41():
    """OYSS: Kerem'in Kasım 2026 takvimi: 10 Atatürk'ü Anma (gri), 14 doğum günüm (kırmızı), 24 Öğretmenler Günü (mavi)."""
    s = Sahne(1600, 900)
    takvim(s, 30, 30, "KASIM 2026", 6, 30, {10: P["koyu_gri"], 14: P["kirmizi"], 24: P["mavi"]}, ch=100, renk=P["koyu_turuncu"])
    x = 1110
    s.ekle(rect(x, 40, 470, 600, P["beyaz"], rx=14, sw=3))
    for i, (r, t) in enumerate([(P["koyu_gri"], "Atatürk’ü Anma Günü"), (P["kirmizi"], "Kerem’in doğum günü"), (P["mavi"], "Öğretmenler Günü")]):
        cy = 130 + i * 190
        s.ekle(circle(x + 60, cy, 30, "none", sw=8, extra=f'style="stroke:{r}"'), blok(x + 110, cy - 55, t, 330, B, hiza="sol", orta_h=110))
    return s


@gorsel
def P42():
    """OYSS: Ece'nin Dün-Bugün-Yarın karesi: park top, kütüphane kitap, köyde dede ziyareti."""
    s = Sahne(1600, 820)
    v = [("Dün", "ap_park", [kisi("ece_on_duz", 200, 500, 300), kisi("futbol_topu", 350, 500, 90)], "Parkta top oynadım.", P["mor"]),
         ("Bugün", "ap_kutuphane", [kisi("ece_on_duz", 170, 500, 300), kisi("kitap_acik", 340, 500, 90)], "Kütüphanede kitap okuyorum.", P["yesil"]),
         ("Yarın", "ap_koy", [kisi("ece_on_duz", 140, 500, 260), kisi("dede_on_duz", 340, 500, 360)], "Dedemi ziyaret edeceğim.", P["turuncu"])]
    for i, (b, ap, ic, t, r) in enumerate(v):
        x = 20 + i * 527
        s.ekle(rect(x, 20, 505, 80, r, rx=14, sw=3), yazi(x + 252, 76, b, 52, P["beyaz"], kalin=True))
        panel(s, x, 110, 505, 500, ic, arka=ap)
        s.ekle(rect(x, 620, 505, 180, P["beyaz"], rx=14, sw=3), blok(x + 252, 620, t, 460, B, orta_h=180))
    return s


@gorsel
def P43():
    """OYSS: arkadaşların doğum tarihleri tablosu: Ece 14 Mart 2017, Kerem 14 Kasım 2016, Ayşe 2 Ocak 2017, Yusuf 20 Haziran 2016."""
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#F4F1FA", sw=0))
    baslik_serit(s, 40, 20, 1520, "Arkadaşlarımın Doğum Tarihleri", P["mor"], 50, 80)
    rows = [("Ad", "Gün", "Ay", "Yıl"), ("Ece", "14", "Mart", "2017"), ("Kerem", "14", "Kasım", "2016"), ("Ayşe", "2", "Ocak", "2017"), ("Yusuf", "20", "Haziran", "2016")]
    tablo(s, 60, 140, [320, 200, 320, 240], rows, h=140, renk=P["mor"], boy=50)
    s.ekle(kisi("hediye_kutusu", 1350, 860, 260), kisi("balonlar", 1390, 560, 380))
    return s


@gorsel
def P44():
    """OYSS: Yusuf'un iki evi: 1 bahçeli ev 2024 (Yusuf büyük), 2 apartman 2019 (Yusuf küçük)."""
    s = Sahne(1600, 780)
    v = [("ap_park", [kisi("mustakil_ev", 480, 520, 330), kisi("yusuf_on_duz", 170, 540, 380)], "04.08.2024", "Bahçeli evimiz"),
         ("ap_sehir", [kisi("apartman", 520, 520, 400), kisi("yusuf_on_duz", 170, 540, 240)], "21.09.2019", "Apartmandaki evimiz")]
    for i, (ap, ic, d, a) in enumerate(v):
        foto(s, 20 + i * 790, 20, 770, 740, ap, ic, tarih=d, no=i + 1, alt=a)
    return s


# ---- SON
if __name__ == "__main__":
    calistir(sys.argv[1:] or None)
