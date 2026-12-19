"""İnkılap 8 görselleri için ortak yardımcılar (karma yol: kütüphane parçası + kod).
Görselde yazı yok; etiket yerleri `etiket_bandi` ile boş bırakılır ya da beyaz bant/kutu olarak çizilir."""
import sys, math, os
sys.path.insert(0, "/mnt/project-files/vektor_cizim")
from vektorkit import Sahne, P
from vektorkit.kutuphane import parca, dizin, boyut
from vektorkit.core import rect, circle, ellipse, line, poly, path, grup, f, kontur
from vektorkit.parcalar import zemin_seridi, cerceve, kirp, izgara_2x2, ic_kutu
from vektorkit.harita import Harita, SEHIR, TR_BBOX

ANA, KOYU, ACIK = "#9b1d3a", "#5e0f22", "#f8e8ec"
PAL = ["#f8e8ec", "#e7f0f8", "#eef6e6", "#fdf1e3", "#f1eafe", "#fff7d6"]
PAL_K = ["#9b1d3a", "#2f6496", "#4d7d2a", "#b0640f", "#6a3fb0", "#9a7b00"]
KADRO = ["ali", "zeynep", "emre", "elif", "can", "defne"]

def kutu(x, y, w, h, renk="#FFFFFF", kenar=KOYU, rx=16, sw=3, kesik=False):
    d = ' stroke-dasharray="18 12"' if kesik else ""
    return (f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(rx)}" fill="{renk}" '
            f'stroke="{kenar}" stroke-width="{sw}" stroke-linejoin="round"{d}/>')

def bant(x, y, w, h, renk="#FFFFFF", kenar=KOYU, rx=10):
    """Etiket için görünür boş kutu (yazı sonradan)."""
    return kutu(x, y, w, h, renk, kenar, rx, 2.5)

def ok_cizgi(x1, y1, x2, y2, renk=KOYU, sw=6, bas=22):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - bas * math.cos(a), y2 - bas * math.sin(a)
    p1 = (bx + bas * 0.6 * math.sin(a), by - bas * 0.6 * math.cos(a)); p2 = (bx - bas * 0.6 * math.sin(a), by + bas * 0.6 * math.cos(a))
    return (f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(bx)}" y2="{f(by)}" stroke="{renk}" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<polygon points="{f(x2)},{f(y2)} {f(p1[0])},{f(p1[1])} {f(p2[0])},{f(p2[1])}" fill="{renk}"/>')

def balon(x, y, w, h, kuyruk_x, kuyruk_y, renk="#FFFFFF", kenar=KOYU):
    """Konuşma balonu (içi boş, yazı sonradan). Kuyruk ucu (kuyruk_x, kuyruk_y)."""
    cx = min(max(kuyruk_x, x + 40), x + w - 40)
    by = y + h if kuyruk_y > y + h else y
    return (f'<path d="M{f(cx-22)},{f(by)} L{f(kuyruk_x)},{f(kuyruk_y)} L{f(cx+22)},{f(by)} Z" fill="{renk}" stroke="{kenar}" stroke-width="3" stroke-linejoin="round"/>'
            + f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="26" fill="{renk}" stroke="{kenar}" stroke-width="3"/>'
            + f'<rect x="{f(cx-20)}" y="{f(by-4 if by == y + h else by)}" width="40" height="5" fill="{renk}"/>')

def ogrenciler_balonlu(kisiler, W=1600, H=1000, poz="on_duz"):
    """2-3 kadro öğrencisi yan yana, her birinin üstünde boş balon (K13 görüş soruları)."""
    s = Sahne(W, H); n = len(kisiler); ZY = H - 40; ch = H * 0.52
    s.ekle(zemin_seridi(W, ZY, 40, renk=P["acik_gri"]))
    for i, k in enumerate(kisiler):
        cx = W * (i + 0.5) / n
        s.ekle(parca(f"{k}_{poz}", cx, ZY, yukseklik=ch))
        bw = W / n - 50; s.ekle(balon(cx - bw / 2, 30, bw, H * 0.30, cx, ZY - ch + 10))
        s.etiket_bandi(cx - bw / 2 + 20, 50, bw - 40, H * 0.30 - 40)
    return s

def bos_kartlar(n=4, W=1600, H=900, renkli=True):
    """Numara halkası ve boş metin alanı olan olay kartları (sıralama soruları)."""
    s = Sahne(W, H); cols = 2 if n <= 4 else 3; rows = math.ceil(n / cols)
    cw = (W - 60 * (cols + 1)) / cols; chh = (H - 50 * (rows + 1)) / rows
    for i in range(n):
        r, c = divmod(i, cols); x = 60 + c * (cw + 60); y = 50 + r * (chh + 50)
        s.ekle(kutu(x, y, cw, chh, PAL[i % 6], PAL_K[i % 6], rx=24))
        s.ekle(circle(x + 70, y + chh / 2, 44, "#FFFFFF", sw=4))
        s.etiket_bandi(x + 140, y + 30, cw - 170, chh - 60)
    return s

def tarihi_harita(bbox, W=1600, halkalar=(), noktalar=(), oklar=(), kara_renk="#EEF0F2", alt_bant=0, vurgu=None):
    """Günümüz sınırları olmadan (yalnız kara) tarihî harita; halkalar = numara yerleri."""
    h = Harita(bbox, W).kara(renk=kara_renk)
    if vurgu: vurgu(h)
    for o in oklar: h.ok(*o) if isinstance(o, tuple) and isinstance(o[0], list) else h.ok(o)
    for p in noktalar: h.nokta(*p)
    for p in halkalar: h.numara(*p)
    return h.sahne(alt_bant)

def zaman_bos(n=5, W=1600, H=700, isaretli=None):
    """Yatay zaman şeridi; her noktanın altında/üstünde boş etiket kutusu. isaretli: '?' kutusu indeksi."""
    s = Sahne(W, H); y = H / 2
    s.ekle(f'<line x1="60" y1="{f(y)}" x2="{W-70}" y2="{f(y)}" stroke="{KOYU}" stroke-width="10"/>')
    s.ekle(poly([(W - 40, y), (W - 80, y - 24), (W - 80, y + 24)], KOYU, sw=0))
    bw = min(300, (W - 200) / n * 1.6)
    for i in range(n):
        x = 60 + bw / 2 + i * (W - 160 - bw) / (n - 1)
        s.ekle(circle(x, y, 22, ANA, sw=4))
        ust = i % 2 == 0; by = y - 250 if ust else y + 60
        s.ekle(f'<line x1="{f(x)}" y1="{f(y + (-22 if ust else 22))}" x2="{f(x)}" y2="{f(by + (190 if ust else 0))}" stroke="{KOYU}" stroke-width="3"/>')
        s.ekle(kutu(x - bw / 2, by, bw, 190, "#FFFFFF" if i != isaretli else ACIK, kesik=(i == isaretli)))
        s.etiket_bandi(x - bw / 2 + 10, by + 10, bw - 20, 170)
    return s

def bos_kavram(n=6, W=1600, H=1100):
    """Ortada ana kutu, çevresinde n boş kutu, oklar merkezden dışa (kavram haritası)."""
    s = Sahne(W, H); cx, cy = W / 2, H / 2; mw, mh = 380, 170
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * i / n; bx, by = cx + 560 * math.cos(a), cy + 380 * math.sin(a)
        bw, bh = 330, 150
        bx = min(max(bx, bw / 2 + 20), W - bw / 2 - 20); by = min(max(by, bh / 2 + 20), H - bh / 2 - 20)
        sx, sy = cx + (mw / 2) * math.cos(a) * 1.05, cy + (mh / 2) * math.sin(a) * 1.15
        ex, ey = bx - (bw / 2 + 8) * math.cos(a) * 0.9, by - (bh / 2 + 8) * math.sin(a)
        s.ekle(ok_cizgi(sx, sy, ex, ey, PAL_K[i % 6], 5))
        s.ekle(kutu(bx - bw / 2, by - bh / 2, bw, bh, PAL[i % 6], PAL_K[i % 6], 22))
        s.etiket_bandi(bx - bw / 2 + 12, by - bh / 2 + 12, bw - 24, bh - 24)
    s.ekle(kutu(cx - mw / 2, cy - mh / 2, mw, mh, ACIK, ANA, 28, 5)); s.etiket_bandi(cx - mw / 2 + 15, cy - mh / 2 + 15, mw - 30, mh - 30)
    return s

def bos_agac(W=1600, H=1150):
    """D/Y dallanmalı ağaç: 1 kök + 2 + 4 kutu, 8 çıkış halkası (Y1-Y3 ifadeleri sonradan)."""
    s = Sahne(W, H); seviye = [(W / 2,)]; ys = [90, 360, 630]; bw, bh = 330, 140
    xs = [[W / 2], [W * 0.27, W * 0.73], [W * 0.13, W * 0.38, W * 0.62, W * 0.87]]
    for L in range(3):
        for j, x in enumerate(xs[L]):
            if L < 2:
                for k, x2 in enumerate(xs[L + 1][2 * j:2 * j + 2]):
                    s.ekle(ok_cizgi(x, ys[L] + bh, x2, ys[L + 1] - 6, KOYU, 4, 18))
                    mx, my = (x + x2) / 2, (ys[L] + bh + ys[L + 1]) / 2
                    s.ekle(circle(mx, my, 26, "#FFFFFF" if k == 0 else ACIK, sw=3))  # D / Y rozeti (harf sonradan)
            bw2 = bw if L < 2 else 300
            s.ekle(kutu(x - bw2 / 2, ys[L], bw2, bh, PAL[L], PAL_K[L], 20)); s.etiket_bandi(x - bw2 / 2 + 10, ys[L] + 10, bw2 - 20, bh - 20)
    for j, x in enumerate(xs[2]):
        for k, dx in enumerate((-70, 70)):
            ex = x + dx; s.ekle(ok_cizgi(x, ys[2] + bh, ex, 960, KOYU, 4, 16))
            s.ekle(circle(ex, 1010, 46, PAL[(j * 2 + k) % 6], sw=3))
    return s

def bos_tablo(satir=4, sutun=3, W=1600, H=1000, ikonlar=None, baslik_renk=ANA):
    """Boş tablo; ilk sütunda isteğe bağlı küçük parça ikonları."""
    s = Sahne(W, H); x0, y0 = 40, 40; tw, th = W - 80, H - 80
    rh = th / (satir + 1); cw = tw / sutun
    s.ekle(kutu(x0, y0, tw, th, "#FFFFFF", KOYU, 18, 4))
    s.ekle(f'<path d="M{x0},{y0+rh} V{y0+18} Q{x0},{y0} {x0+18},{y0} H{x0+tw-18} Q{x0+tw},{y0} {x0+tw},{y0+18} V{y0+rh} Z" fill="{baslik_renk}"/>')
    for r in range(1, satir + 1):
        y = y0 + rh * r
        if r % 2 == 0: s.ekle(f'<rect x="{x0+2}" y="{f(y)}" width="{tw-4}" height="{f(rh)}" fill="{ACIK}"/>')
        s.ekle(f'<line x1="{x0}" y1="{f(y)}" x2="{x0+tw}" y2="{f(y)}" stroke="{KOYU}" stroke-width="2.5"/>')
    for c in range(1, sutun):
        s.ekle(f'<line x1="{f(x0+cw*c)}" y1="{y0}" x2="{f(x0+cw*c)}" y2="{y0+th}" stroke="{KOYU}" stroke-width="2.5"/>')
    for r in range(satir + 1):
        for c in range(sutun):
            if ikonlar and c == 0 and r > 0 and r - 1 < len(ikonlar) and ikonlar[r - 1]:
                iw, ih = boyut(ikonlar[r - 1], rh - 30)
                if iw > 120: ih = ih * 120 / iw
                s.ekle(parca(ikonlar[r - 1], x0 + 75, y0 + rh * r + (rh + ih) / 2, yukseklik=ih))
                s.etiket_bandi(x0 + 140, y0 + rh * r + 10, cw - 160, rh - 20)
            else:
                s.etiket_bandi(x0 + cw * c + 10, y0 + rh * r + 10, cw - 20, rh - 20)
    return s

def bos_venn(W=1600, H=1000):
    s = Sahne(W, H)
    s.ekle(f'<circle cx="{W*0.37}" cy="{H*0.52}" r="{H*0.40}" fill="#2f6496" fill-opacity="0.14" stroke="#2f6496" stroke-width="5"/>',
           f'<circle cx="{W*0.63}" cy="{H*0.52}" r="{H*0.40}" fill="{ANA}" fill-opacity="0.14" stroke="{ANA}" stroke-width="5"/>')
    for x in (0.12, 0.88): s.ekle(kutu(W * x - 150, 20, 300, 80, "#FFFFFF", KOYU, 14))
    return s

def iki_panel(W=1600, H=900, renk1="#e7f0f8", renk2=ACIK, ok=True):
    """Önce/sonra ya da karşılaştırma için iki çerçeveli panel. Panel kutuları (x,y,w,h) döner."""
    s = Sahne(W, H); g = 70 if ok else 30; pw = (W - 60 - g) / 2; ph = H - 140
    k = [(30, 30, pw, ph), (30 + pw + g, 30, pw, ph)]
    for (x, y, w, h), r in zip(k, (renk1, renk2)):
        s.ekle(kutu(x, y, w, h, r, KOYU, 22, 4)); s.etiket_bandi(x, y + h + 15, w, 80)
        s.ekle(kutu(x + w / 2 - 160, y + h + 20, 320, 76, "#FFFFFF", KOYU, 14, 2.5))
    if ok: s.ekle(ok_cizgi(30 + pw + 8, 30 + ph / 2, 30 + pw + g - 8, 30 + ph / 2, ANA, 8, 26))
    return s, k

def bos_eslestir(n=4, m=None, W=1600, H=1000):
    """İki sütun eşleştirme: solda numara halkalı n kutu, sağda harf halkalı m kutu (çizgi yok)."""
    m = m or n; s = Sahne(W, H); bw, gap = 560, 30
    for col, k, x in ((0, n, 60), (1, m, W - 60 - bw)):
        bh = (H - 80 - gap * (k - 1)) / k
        for i in range(k):
            y = 40 + i * (bh + gap); r = PAL[(i + 3 * col) % 6]; c = PAL_K[(i + 3 * col) % 6]
            s.ekle(kutu(x, y, bw, bh, r, c, 18)); hx = x + 55 if col == 0 else x + bw - 55
            s.ekle(circle(hx, y + bh / 2, 34, "#FFFFFF", sw=3))
            s.etiket_bandi(x + (110 if col == 0 else 15), y + 10, bw - 125, bh - 20)
    for y in range(80, H - 40, 70): s.ekle(circle(W / 2, y, 6, "#C8CCD2", sw=0))
    return s

def merdiven(n=6, W=1600, H=1000, isaretli=None):
    """Basamak şeması (rütbe, aşama): her basamağın üstünde boş kutu."""
    s = Sahne(W, H); sw = (W - 120) / n; sh = (H - 300) / n
    for i in range(n):
        x = 60 + i * sw; y = H - 60 - (i + 1) * sh
        s.ekle(kutu(x, y, sw, H - 60 - y, PAL[i % 6], PAL_K[i % 6], 6))
        s.ekle(kutu(x + 12, y - 190, sw - 24, 170, "#FFFFFF" if i != isaretli else ACIK, KOYU, 14, 3, kesik=(i == isaretli)))
        s.etiket_bandi(x + 20, y - 182, sw - 40, 154)
    s.ekle(ok_cizgi(80, H - 30, W - 60, H - 30 - n * sh * 0.0, ANA, 6, 22))
    return s

def kitap_kapaklari(n=3, W=1600, H=1000):
    """Boş kitap/eser kapakları (yazar–eser soruları); başlık alanı boş."""
    s = Sahne(W, H); bw = (W - 100 * (n + 1)) / n; bh = H - 200
    for i in range(n):
        x = 100 + i * (bw + 100); c = ["#7a2a2a", "#2f4f6f", "#4d5d2a", "#6a3f70"][i % 4]
        s.ekle(f'<rect x="{f(x+14)}" y="130" width="{f(bw)}" height="{bh}" rx="10" fill="#C9C2B4"/>')
        s.ekle(kutu(x, 110, bw, bh, c, "#2a2a2a", 10, 3), f'<rect x="{f(x)}" y="110" width="28" height="{bh}" fill="#000" fill-opacity="0.18"/>')
        s.ekle(kutu(x + 50, 200, bw - 100, 220, "#F6ECD2", "#C9A96E", 6, 3)); s.etiket_bandi(x + 60, 210, bw - 120, 200)
        s.ekle(f'<g fill="none" stroke="#E8D9A8" stroke-width="4"><rect x="{f(x+30)}" y="140" width="{f(bw-60)}" height="{bh-60}" rx="6"/></g>')
        s.ekle(circle(x + bw / 2, 110 + bh - 150, 50, "none", sw=4, extra='stroke="#E8D9A8"').replace('stroke="#3A3A3A"', "", 1))
    return s

def cubuk_grafik(degerler, kod_yol, renkler=None, yatay=False, en=8, boy=5, ylim=None, adim=None):
    """matplotlib çubuk grafik: eksende yalnız sayılar, kategori adları boş (etiket sonradan)."""
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(en, boy), dpi=300)
    r = renkler or [PAL_K[i % 6] for i in range(len(degerler))]
    x = range(len(degerler))
    (ax.barh if yatay else ax.bar)(x, degerler, color=r, edgecolor=KOYU, linewidth=1.2, **({"height": 0.6} if yatay else {"width": 0.6}))
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    (ax.set_yticks if yatay else ax.set_xticks)(list(x)); (ax.set_yticklabels if yatay else ax.set_xticklabels)([""] * len(degerler))
    if ylim: (ax.set_xlim if yatay else ax.set_ylim)(*ylim)
    if adim:
        import numpy as np; t = np.arange(0, (ylim or (0, max(degerler)))[1] + adim, adim); (ax.set_xticks if yatay else ax.set_yticks)(t)
    ax.grid(axis="x" if yatay else "y", color="#DDD", lw=0.8); ax.set_axisbelow(True)
    fig.tight_layout(); fig.savefig(kod_yol + ".png", facecolor="white"); fig.savefig(kod_yol + ".svg", facecolor="white"); plt.close(fig)

def belge(W=1400, H=1000, tur="eski"):
    """Belge kâğıdı: eski (sarı kâğıt+mühür), resmi (koyu başlık bandı), gazete (manşet+resim kutusu), telgraf (şerit satırlar)."""
    s = Sahne(W, H)
    if tur == "eski":
        s.ekle(f'<path d="M120,60 H{W-140} Q{W-100},60 {W-110},120 L{W-130},{H-100} Q{W-140},{H-50} {W-190},{H-60} H160 Q110,{H-55} 115,{H-110} L90,120 Q85,60 120,60 Z" fill="#F6ECD2" stroke="{P["kahve"]}" stroke-width="4"/>')
        s.ekle(kutu(200, 150, W - 400, H - 400, "#FFFDF5", "#C9A96E", 10, 2, kesik=True)); s.etiket_bandi(210, 160, W - 420, H - 420)
        s.ekle(circle(W - 300, H - 160, 60, "none", sw=4), circle(W - 300, H - 160, 44, "none", sw=2))
    elif tur == "resmi":
        s.ekle(rect(150, 50, W - 300, H - 100, "#F4EFE3", sw=3), rect(150, 50, W - 300, 120, KOYU, sw=3))
        s.ekle(circle(240, 110, 40, "#FFFFFF", sw=2), kutu(330, 80, W - 540, 60, "#FFFFFF", "#FFFFFF", 6, 1)); s.etiket_bandi(340, 85, W - 560, 50)
        s.ekle(kutu(220, 220, W - 440, H - 400, "#FFFFFF", "#C9A96E", 8, 2, kesik=True)); s.etiket_bandi(230, 230, W - 460, H - 420)
        s.ekle(circle(W - 300, H - 120, 46, "none", sw=3))
    elif tur == "gazete":
        s.ekle(rect(100, 40, W - 200, H - 80, "#F7F4EC", sw=3), f'<line x1="140" y1="190" x2="{W-140}" y2="190" stroke="#3A3A3A" stroke-width="6"/>')
        s.ekle(kutu(160, 70, W - 320, 100, "#FFFFFF", "#888", 4, 1.5)); s.etiket_bandi(170, 75, W - 340, 90)
        s.ekle(kutu(160, 220, W - 320, 110, "#FFFFFF", "#888", 4, 1.5)); s.etiket_bandi(170, 225, W - 340, 100)
        s.ekle(rect(160, 360, (W - 340) * 0.45, H - 460, "#D9D9D9", sw=2))
        cx = 160 + (W - 340) * 0.45 + 30
        s.ekle(kutu(cx, 360, W - 160 - cx, H - 460, "#FFFFFF", "#888", 4, 1.5)); s.etiket_bandi(cx + 10, 370, W - 180 - cx, H - 480)
    else:  # telgraf
        s.ekle(rect(140, 80, W - 280, H - 160, "#F3E9C8", sw=3), rect(140, 80, W - 280, 90, "#C9A96E", sw=3))
        for i in range(7):
            s.ekle(kutu(200, 220 + i * 95, W - 400, 62, "#FFFFFF", "#C9A96E", 4, 1.5)); s.etiket_bandi(205, 225 + i * 95, W - 410, 52)
    return s

def yakinsak(n=4, W=1600, H=1000):
    """n sebep kutusu (sol) → tek sonuç kutusu (sağ). Neden-sonuç şeması."""
    s = Sahne(W, H); bw, gap = 520, 30; bh = (H - 80 - gap * (n - 1)) / n; rx, rw, rh = W - 560, 500, 260
    for i in range(n):
        y = 40 + i * (bh + gap)
        s.ekle(kutu(60, y, bw, bh, PAL[i % 6], PAL_K[i % 6], 18)); s.etiket_bandi(70, y + 10, bw - 20, bh - 20)
        s.ekle(ok_cizgi(60 + bw + 10, y + bh / 2, rx - 14, H / 2 + (i - (n - 1) / 2) * 40, PAL_K[i % 6], 5, 20))
    s.ekle(kutu(rx, H / 2 - rh / 2, rw, rh, ACIK, ANA, 26, 5)); s.etiket_bandi(rx + 15, H / 2 - rh / 2 + 15, rw - 30, rh - 30)
    return s

def iraksak(n=4, W=1600, H=1000):
    """Tek olay kutusu (sol) → n sonuç kutusu (sağ)."""
    s = Sahne(W, H); bw, gap = 520, 30; bh = (H - 80 - gap * (n - 1)) / n; lw, lh = 480, 260; bx = W - 60 - bw
    s.ekle(kutu(60, H / 2 - lh / 2, lw, lh, ACIK, ANA, 26, 5)); s.etiket_bandi(75, H / 2 - lh / 2 + 15, lw - 30, lh - 30)
    for i in range(n):
        y = 40 + i * (bh + gap)
        s.ekle(ok_cizgi(60 + lw + 10, H / 2 + (i - (n - 1) / 2) * 40, bx - 14, y + bh / 2, PAL_K[i % 6], 5, 20))
        s.ekle(kutu(bx, y, bw, bh, PAL[i % 6], PAL_K[i % 6], 18)); s.etiket_bandi(bx + 10, y + 10, bw - 20, bh - 20)
    return s

def zirhli(x, y, w):
    """WWI zırhlı savaş gemisi silueti (kodla). (x, y) = güverte ortası."""
    h = w * 0.16
    g = f'<path d="M{x-w/2},{y} L{x+w/2},{y} L{x+w*0.42},{y+h} L{x-w*0.46},{y+h} Z" fill="#7D8792" {kontur(3)}/>'
    g += rect(x - w * 0.28, y - h * 0.55, w * 0.5, h * 0.55, "#9AA4AE", sw=2.5)
    for dx in (-0.12, 0.05): g += rect(x + w * dx, y - h * 1.5, w * 0.05, h * 0.95, "#5E6670", sw=2.5)
    for dx in (-0.4, 0.32): g += rect(x + w * dx, y - h * 0.35, w * 0.1, h * 0.35, "#5E6670", sw=2)
    g += f'<line x1="{x-w*0.2}" y1="{y-h*0.55}" x2="{x-w*0.2}" y2="{y-h*2.2}" {kontur(3)}/>'
    return g

def terazi(W=1600, H=1000, egim=0):
    """Kodla terazi: iki kefe üstünde boş etiket kutusu; egim>0 sağ kefe aşağı."""
    s = Sahne(W, H); cx, ty = W / 2, 220; L = 560
    import math as _m; a = _m.radians(egim)
    s.ekle(rect(cx - 160, H - 90, 320, 40, P["kahve"], rx=8), rect(cx - 18, ty, 36, H - 90 - ty, P["ahsap"]))
    x1, y1 = cx - L * _m.cos(a), ty - L * _m.sin(a); x2, y2 = cx + L * _m.cos(a), ty + L * _m.sin(a)
    s.ekle(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{KOYU}" stroke-width="16" stroke-linecap="round"/>', circle(cx, ty, 26, ANA, sw=3))
    for x, y, c in ((x1, y1, "#2f6496"), (x2, y2, ANA)):
        s.ekle(f'<path d="M{f(x)},{f(y)} L{f(x-150)},{f(y+300)} M{f(x)},{f(y)} L{f(x+150)},{f(y+300)}" stroke="{KOYU}" stroke-width="4"/>')
        s.ekle(f'<path d="M{f(x-190)},{f(y+300)} H{f(x+190)} Q{f(x)},{f(y+400)} {f(x-190)},{f(y+300)} Z" fill="{c}" fill-opacity="0.85" {kontur(3)}/>')
        s.ekle(kutu(x - 170, y + 140, 340, 140, "#FFFFFF", c, 14, 3)); s.etiket_bandi(x - 160, y + 150, 320, 120)
    return s

def uc_panel(W=1800, H=900, renkler=("#e7f0f8", ACIK, "#eef6e6")):
    s = Sahne(W, H); pw = (W - 120) / 3; ph = H - 140; k = []
    for i in range(3):
        x = 30 + i * (pw + 30); k.append((x, 30, pw, ph))
        s.ekle(kutu(x, 30, pw, ph, renkler[i], KOYU, 22, 4), kutu(x + pw / 2 - 160, 30 + ph + 20, 320, 76, "#FFFFFF", KOYU, 14, 2.5))
        s.etiket_bandi(x, 30 + ph + 15, pw, 80)
    return s, k

def meclis_ic(W=1600, H=1000, balonlu=False):
    """Meclis salonu: önde kürsü, yay şeklinde sıralar, oturan figürler (genel)."""
    s = Sahne(W, H); ZY = H - 60
    s.ekle(rect(0, 0, W, ZY, "#F3EBDD", sw=0), zemin_seridi(W, ZY, 60, renk=P["kahve"]))
    s.ekle(rect(W / 2 - 300, 120, 600, 260, "#E8D9B8", sw=3))  # arka duvar panosu
    s.ekle(rect(W / 2 - 170, ZY - 330, 340, 330, P["ahsap"], sw=4), rect(W / 2 - 200, ZY - 360, 400, 40, P["kahve"], sw=3))  # kürsü
    kisi = ["baba_yan_oturan", "dede_yan_oturan", "esnaf_yan_oturan", "ogrt_e_yan_oturan"]
    for i, x in enumerate((140, 360, 1240, 1460)):
        s.ekle(rect(x - 110, ZY - 150, 220, 150, P["kahve"], sw=3))
        s.ekle(parca(kisi[i % 4], x + (-30 if x < W / 2 else 30), ZY - 20, yukseklik=380, ayna=x > W / 2))
    if balonlu:
        s.ekle(balon(40, 30, 480, 230, 330, ZY - 400), balon(W - 520, 30, 480, 230, W - 330, ZY - 400))
        s.etiket_bandi(70, 60, 420, 170).etiket_bandi(W - 490, 60, 420, 170)
    return s

def uret(K, OUT, ozel, sablon):
    """ozel: sahne fonksiyonları listesi (V01..); sablon: [(fonksiyon, kwargs)] — numara ozel'in devamı."""
    n = 0
    for fn in ozel:
        n += 1; kod = f"{K}_V{n:02d}"
        if fn.__code__.co_argcount == 1: fn(os.path.join(OUT, kod)); continue  # grafik: yolu kendisi yazar
        kaydet(fn(), OUT, kod)
    for fn, kw in sablon:
        n += 1; r = fn(**kw); r = r[0] if isinstance(r, tuple) else r
        kaydet(r, OUT, f"{K}_V{n:02d}")
    return n

def bayrak(x, y, w=150, direk=None):
    """Al bayrak (ay-yıldız), sol üst köşe (x, y); direk: direk alt ucu y."""
    h = w * 2 / 3; g = ""
    if direk: g += f'<line x1="{f(x)}" y1="{f(y)}" x2="{f(x)}" y2="{f(direk)}" stroke="{P["kahve"]}" stroke-width="8"/>'
    g += f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="#E30A17" {kontur(2.5)}/>'
    cx, cy = x + w * 0.38, y + h / 2
    g += circle(cx, cy, h * 0.25, "#FFFFFF", sw=0) + circle(cx + h * 0.0625, cy, h * 0.2, "#E30A17", sw=0)
    import math as _m; r = h * 0.125; sx = cx + h * 0.31
    pts = " ".join(f"{f(sx + (r if i % 2 == 0 else r * 0.4) * _m.cos(_m.radians(-90 + 36 * i + 90)))},{f(cy + (r if i % 2 == 0 else r * 0.4) * _m.sin(_m.radians(-90 + 36 * i + 90)))}" for i in range(10))
    return g + f'<polygon points="{pts}" fill="#FFFFFF"/>'

def masa_iki_taraf(W=1600, H=1000, sol=("baba_yan_oturan", "ogrt_e_yan_oturan"), sag=("dede_yan_oturan", "esnaf_yan_oturan"), bayraklar=True):
    """Antlaşma/konferans masası: iki tarafta oturan genel figürler, masada kâğıtlar; ortada boş masa bayrakçıkları."""
    from vektorkit.nesne import masa_ust
    s = Sahne(W, H); ZY = H - 80
    s.ekle(rect(0, 0, W, ZY, "#F1EBDF", sw=0), zemin_seridi(W, ZY, 80, renk=P["kahve"]))
    s.ekle(rect(W / 2 - 260, 100, 520, 300, "#E3D6BC", sw=3))
    s.ekle(masa_ust(W / 2 - 420, ZY - 330, 840, 40), rect(W / 2 - 380, ZY - 290, 30, 290, P["kahve"]), rect(W / 2 + 350, ZY - 290, 30, 290, P["kahve"]))
    for i, ad in enumerate(sol): s.ekle(parca(ad, W / 2 - 520 - i * 190, ZY, yukseklik=420))
    for i, ad in enumerate(sag): s.ekle(parca(ad, W / 2 + 520 + i * 190, ZY, yukseklik=420, ayna=True))
    for dx in (-200, 0, 200): s.ekle(f'<path d="M{W/2+dx-70},{ZY-328} l20,-22 h100 l20,22 Z" fill="#FBF6E6" {kontur(2)}/>')
    if bayraklar:
        for dx, c in ((-120, "#2f6496"), (120, ANA)):
            s.ekle(f'<line x1="{W/2+dx}" y1="{ZY-330}" x2="{W/2+dx}" y2="{ZY-450}" stroke="#555" stroke-width="4"/>', f'<rect x="{W/2+dx}" y="{ZY-450}" width="70" height="46" fill="{c}" {kontur(2)}/>')
    return s

def madalya(n=3, W=1600, H=1000):
    """n şeritli madalya/nişan; şerit altında boş etiket kutusu (unvan soruları)."""
    s = Sahne(W, H); gap = W / n
    for i in range(n):
        cx = gap * (i + 0.5); c = PAL_K[i % 6]
        s.ekle(f'<path d="M{cx-70},80 L{cx+70},80 L{cx+40},380 L{cx-40},380 Z" fill="{c}" {kontur(3)}/>', f'<path d="M{cx-25},80 L{cx+25},80 L{cx+12},380 L{cx-12},380 Z" fill="#FFFFFF" opacity="0.6"/>')
        s.ekle(circle(cx, 500, 140, "#E8C35A", sw=4), circle(cx, 500, 105, "#F3D77E", sw=3))
        import math as _m
        pts = " ".join(f"{f(cx + (80 if k % 2 == 0 else 34) * _m.cos(_m.radians(-90 + 36 * k)))},{f(500 + (80 if k % 2 == 0 else 34) * _m.sin(_m.radians(-90 + 36 * k)))}" for k in range(10))
        s.ekle(f'<polygon points="{pts}" fill="#E8C35A" {kontur(2.5)}/>')
        s.ekle(kutu(cx - 200, 720, 400, 120, "#FFFFFF", c, 14, 3)); s.etiket_bandi(cx - 190, 730, 380, 100)
    return s

def pasta(oranlar, yol, renkler=None):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(6, 6), dpi=400)
    ax.pie(oranlar, colors=renkler or [PAL_K[i % 6] for i in range(len(oranlar))], startangle=90, counterclock=False,
           wedgeprops=dict(edgecolor="white", linewidth=3)); ax.set_aspect("equal")
    fig.savefig(yol + ".png", facecolor="white", bbox_inches="tight"); fig.savefig(yol + ".svg", facecolor="white", bbox_inches="tight"); plt.close(fig)

def _sar(metin, gen, fs):
    import textwrap
    n = max(6, int(gen / (fs * 0.52)))
    out = []
    for par in str(metin).split("\n"): out += textwrap.wrap(par, n) or [""]
    return out

def yazi(x, y, w, h, metin, fs=40, renk="#1d2a33", kalin=False, hiza="orta"):
    """Kutu içine ortalanmış, satır kaydırmalı SVG metni (soru etiketi)."""
    while True:
        sat = _sar(metin, w, fs)
        if len(sat) * fs * 1.25 <= h or fs <= 18: break
        fs -= 2
    lh = fs * 1.25; y0 = y + (h - len(sat) * lh) / 2 + fs * 0.9
    ax = {"orta": ("middle", x + w / 2), "sol": ("start", x + 8)}[hiza]
    fw = ' font-weight="bold"' if kalin else ""
    return "".join(f'<text x="{f(ax[1])}" y="{f(y0 + i * lh)}" text-anchor="{ax[0]}" font-family="Arial" font-size="{fs}"{fw} fill="{renk}">{s.replace("&", "&amp;").replace("<", "&lt;")}</text>' for i, s in enumerate(sat))

def doldur(s, metinler, fs=40, kalin=False):
    """Sahnenin etiket alanlarını sırayla doldurur (None/'' atlanır)."""
    for r, m in zip(s.etiket_alanlari, metinler):
        if r and m: s.ekle(yazi(*r, m, fs, kalin=kalin))
    return s

def halka_yazi(x, y, metin, r=34, fs=32, renk=KOYU):
    return (f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="#fff" stroke="{renk}" stroke-width="5"/>'
            f'<text x="{f(x)}" y="{f(y + fs * 0.36)}" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="{fs}" fill="{renk}">{metin}</text>')

def kaydet(s, klasor, kod):
    os.makedirs(klasor, exist_ok=True)
    s.kaydet(os.path.join(klasor, kod)); return kod
