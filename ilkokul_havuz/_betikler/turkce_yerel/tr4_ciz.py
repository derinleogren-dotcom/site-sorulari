# 4. sınıf Türkçe (dinleme/konuşma) için kodla çizilen şema görselleri: kart, afiş, tablo, grafik, diyalog, telefon, tabela, not, yüz kartı.
# Yalnız PNG kaydeder. Kullanım: from tr4_ciz import *; kartlar(yol, [...]) ...
import os, textwrap
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle, Polygon, Arc

plt.rcParams['font.family'] = 'DejaVu Sans'
KOK = '/home/user/site-sorulari/'
RENK = ['#4F9AD8', '#E98FA0', '#5E9A4E', '#E3A33B', '#8E6BBF', '#D2483F', '#3BA6A0']
ACIK = ['#E6F1FB', '#FCE9ED', '#E7F2E3', '#FCF1DD', '#EEE7F7', '#FBE4E2', '#E1F4F2']


def _yol(yol):
    p = yol if yol.startswith('/') else KOK + yol
    os.makedirs(os.path.dirname(p), exist_ok=True)
    return p


def _fig(w=8, h=4.5):
    fig = plt.figure(figsize=(w, h), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, w * 100); ax.set_ylim(0, h * 100); ax.axis('off')
    return fig, ax


def _kaydet(fig, yol):
    fig.savefig(_yol(yol), dpi=200, facecolor='white'); plt.close(fig)


def _kutu(ax, x, y, w, h, fc, ec, r=14, lw=2.2, ls='-'):
    ax.add_patch(FancyBboxPatch((x + r, y + r), w - 2 * r, h - 2 * r, boxstyle=f'round,pad={r}', fc=fc, ec=ec, lw=lw, ls=ls))


def _yaz(ax, x, y, metin, en, fs=11, renk='#222', ha='left', va='top', kalin=False, satir_ara=1.25):
    # en: kutu genişliği (birim), fs: punto. Karakter başına ~ fs*0.62 birim (100 birim = 1 inç = 72 pt)
    kar = max(8, int(en / (fs * 0.56 * 100 / 72)))
    t = '\n'.join(textwrap.fill(p, kar) for p in str(metin).split('\n'))
    ax.text(x, y, t, fontsize=fs, color=renk, ha=ha, va=va, fontweight='bold' if kalin else 'normal', linespacing=satir_ara)
    return t.count('\n') + 1


def kartlar(yol, kartlar, sutun=2, baslik=None, w=8, h=None, fs=11, ust_fs=12, renkli=True, kart_h=None):
    """kartlar: [(üst etiket, metin)]"""
    n = len(kartlar); sat = (n + sutun - 1) // sutun
    kh = kart_h or 120
    h = h or ((sat * (kh + 25) + 40 + (55 if baslik else 0)) / 100)
    fig, ax = _fig(w, h)
    top = h * 100 - 20
    if baslik:
        ax.text(w * 50, top - 8, baslik, fontsize=14, fontweight='bold', ha='center', va='top', color='#333'); top -= 55
    kw = (w * 100 - 40 - (sutun - 1) * 25) / sutun
    for i, (ust, metin) in enumerate(kartlar):
        r, c = divmod(i, sutun)
        x = 20 + c * (kw + 25); y = top - (r + 1) * kh - r * 25
        ci = i % len(RENK) if renkli else 0
        _kutu(ax, x, y, kw, kh, ACIK[ci], RENK[ci])
        if ust:
            ax.text(x + 14, y + kh - 12, ust, fontsize=ust_fs, fontweight='bold', color=RENK[ci], va='top')
            _yaz(ax, x + 14, y + kh - 42, metin, kw - 28, fs)
        else:
            _yaz(ax, x + 14, y + kh - 14, metin, kw - 28, fs)
    _kaydet(fig, yol)


def afis(yol, baslik, satirlar, alt=None, renk=0, w=6.4, h=None, fs=12, simge=None):
    kar = max(8, int((w * 100 - 90) / (fs * 0.56 * 100 / 72)))
    n = sum(len(textwrap.wrap(s, kar)) or 1 for s in satirlar)
    h = h or (n * fs * 1.25 * 100 / 72 + 12 * len(satirlar) + 160 + (60 if alt else 0)) / 100
    fig, ax = _fig(w, h)
    _kutu(ax, 15, 15, w * 100 - 30, h * 100 - 30, ACIK[renk], RENK[renk], r=18, lw=4)
    ax.add_patch(Rectangle((15 + 4, h * 100 - 100), w * 100 - 38, 70, fc=RENK[renk], ec='none'))
    ax.text(w * 50, h * 100 - 65, baslik, fontsize=17, fontweight='bold', color='white', ha='center', va='center')
    y = h * 100 - 125
    for s in satirlar:
        n = _yaz(ax, 45, y, s, w * 100 - 90, fs)
        y -= n * fs * 1.25 * 100 / 72 + 12
    if alt:
        ax.text(w * 50, 45, alt, fontsize=fs, fontweight='bold', color=RENK[renk], ha='center', va='center')
    _kaydet(fig, yol)


def tablo(yol, basliklar, satirlar, baslik=None, w=8, fs=11, sutun_en=None):
    ns = len(basliklar)
    tw = w * 100 - 40
    en = sutun_en or [1] * ns; tot = sum(en); xs = [20]
    for e in en: xs.append(xs[-1] + tw * e / tot)
    def sar(t, j):
        kar = max(4, int((xs[j + 1] - xs[j] - 16) / (fs * 0.56 * 100 / 72)))
        return '\n'.join(textwrap.fill(p, kar) for p in str(t).split('\n'))
    satir_h = lambda row: max(48, max(sar(c, j).count('\n') + 1 for j, c in enumerate(row)) * fs * 1.3 * 100 / 72 + 20)
    hb = satir_h(basliklar); hs = [satir_h(r) for r in satirlar]
    h = (hb + sum(hs) + 40 + (50 if baslik else 0)) / 100
    fig, ax = _fig(w, h)
    top = h * 100 - 20
    if baslik:
        ax.text(w * 50, top - 5, baslik, fontsize=13.5, fontweight='bold', ha='center', va='top', color='#333'); top -= 50
    for j in range(ns):
        ax.add_patch(Rectangle((xs[j], top - hb), xs[j + 1] - xs[j], hb, fc=RENK[0], ec='white', lw=1.5))
        ax.text((xs[j] + xs[j + 1]) / 2, top - hb / 2, sar(basliklar[j], j), fontsize=fs, fontweight='bold', color='white', ha='center', va='center')
    y = top - hb
    for i, row in enumerate(satirlar):
        rh = hs[i]; y -= rh
        for j in range(ns):
            ax.add_patch(Rectangle((xs[j], y), xs[j + 1] - xs[j], rh, fc=ACIK[0] if i % 2 else 'white', ec='#9AB', lw=1))
            ax.text((xs[j] + xs[j + 1]) / 2, y + rh / 2, sar(row[j], j), fontsize=fs, ha='center', va='center', color='#222', linespacing=1.25)
    _kaydet(fig, yol)


def sutun(yol, etiketler, degerler, baslik=None, ybaslik='', w=8, h=4.5, renkler=None, deger_yaz=True, simge=None):
    fig = plt.figure(figsize=(w, h), dpi=200)
    ax = fig.add_axes([0.1, 0.16, 0.86, 0.72 if baslik else 0.8])
    rr = renkler or [RENK[i % len(RENK)] for i in range(len(degerler))]
    if simge:  # şekil grafiği: her birim bir daire
        for i, v in enumerate(degerler):
            for k in range(v):
                ax.add_patch(Circle((i, k + 0.5), 0.32, fc=rr[i], ec='#333', lw=0.8))
        ax.set_xlim(-0.6, len(degerler) - 0.4); ax.set_ylim(0, max(degerler) + 0.6); ax.set_aspect('auto')
        ax.set_yticks([]); ax.spines[['left', 'top', 'right']].set_visible(False)
        ax.set_xticks(range(len(etiketler))); ax.set_xticklabels(etiketler, fontsize=10.5)
        fig.text(0.5, 0.03, simge, ha='center', fontsize=10.5, color='#333')
    else:
        b = ax.bar(range(len(degerler)), degerler, color=rr, edgecolor='#333', width=0.6)
        ax.set_xticks(range(len(etiketler))); ax.set_xticklabels(etiketler, fontsize=10.5)
        ax.set_ylabel(ybaslik, fontsize=10.5); ax.spines[['top', 'right']].set_visible(False)
        ax.set_ylim(0, max(degerler) * 1.18); ax.yaxis.grid(True, color='#ddd'); ax.set_axisbelow(True)
        ust = max(degerler)
        ax.set_yticks(range(0, int(ust * 1.18) + 1, max(1, int(round(ust / 6)))))
        if deger_yaz:
            for i, v in enumerate(degerler): ax.text(i, v + ust * 0.02, str(v), ha='center', va='bottom', fontsize=10.5, fontweight='bold')
    if baslik: fig.text(0.5, 0.95, baslik, ha='center', va='top', fontsize=13, fontweight='bold', color='#333')
    fig.savefig(_yol(yol), dpi=200, facecolor='white'); plt.close(fig)


def diyalog(yol, satirlar, baslik=None, w=8, fs=11):
    """satirlar: [(ad, metin)] — konuşma balonları, sırayla sol/sağ."""
    adlar = []
    for a, _ in satirlar:
        if a not in adlar: adlar.append(a)
    bw = w * 100 - 200
    yuk = []
    for a, m in satirlar:
        kar = max(8, int((bw - 30) / (fs * 0.56 * 100 / 72)))
        n = sum(len(textwrap.wrap(p, kar)) or 1 for p in m.split('\n'))
        yuk.append(max(70, n * fs * 1.3 * 100 / 72 + 34))
    h = (sum(yuk) + 18 * len(yuk) + 40 + (50 if baslik else 0)) / 100
    fig, ax = _fig(w, h)
    top = h * 100 - 20
    if baslik:
        ax.text(w * 50, top - 5, baslik, fontsize=13.5, fontweight='bold', ha='center', va='top', color='#333'); top -= 50
    for (a, m), hh in zip(satirlar, yuk):
        k = adlar.index(a); sag = k % 2 == 1; ci = k % len(RENK)
        y = top - hh
        cx = w * 100 - 60 if sag else 60
        ax.add_patch(Circle((cx, y + hh - 35), 30, fc=RENK[ci], ec='white', lw=2))
        ax.text(cx, y + hh - 35, a[:1], fontsize=15, fontweight='bold', color='white', ha='center', va='center')
        ax.text(cx, y + hh - 80, a, fontsize=9, ha='center', va='top', color='#333')
        bx = 120 if not sag else w * 100 - 120 - bw
        _kutu(ax, bx, y, bw, hh, ACIK[ci], RENK[ci], r=12)
        ux = bx if not sag else bx + bw
        ax.add_patch(Polygon([(ux, y + hh - 25), (ux + (-22 if not sag else 22), y + hh - 35), (ux, y + hh - 47)], fc=ACIK[ci], ec=RENK[ci], lw=2.2, zorder=3))
        ax.add_patch(Rectangle((ux - (4 if not sag else 0), y + hh - 46), 4, 20, fc=ACIK[ci], ec='none', zorder=4))
        _yaz(ax, bx + 16, y + hh - 16, m, bw - 30, fs)
        top = y - 18
    _kaydet(fig, yol)


def telefon(yol, mesajlar, baslik='Sınıf Grubu', w=4.6, fs=10.5):
    """mesajlar: [(ad, metin)] — 'Ben' adlı mesajlar sağda."""
    bw = w * 100 - 150
    yuk = []
    for a, m in mesajlar:
        kar = max(8, int((bw - 24) / (fs * 0.56 * 100 / 72)))
        n = sum(len(textwrap.wrap(p, kar)) or 1 for p in m.split('\n'))
        yuk.append(n * fs * 1.3 * 100 / 72 + 46)
    h = (sum(yuk) + 14 * len(yuk) + 170) / 100
    fig, ax = _fig(w, h)
    _kutu(ax, 12, 12, w * 100 - 24, h * 100 - 24, '#F4F6F8', '#2B2F36', r=26, lw=7)
    ax.add_patch(Rectangle((22, h * 100 - 95), w * 100 - 44, 60, fc='#2E7D6B', ec='none'))
    ax.text(w * 50, h * 100 - 65, baslik, fontsize=12.5, fontweight='bold', color='white', ha='center', va='center')
    top = h * 100 - 115
    for (a, m), hh in zip(mesajlar, yuk):
        ben = a == 'Ben'; y = top - hh
        bx = w * 100 - 40 - bw if ben else 40
        _kutu(ax, bx, y, bw, hh, '#DCF3D6' if ben else 'white', '#9AA', r=10, lw=1.2)
        if not ben: ax.text(bx + 12, y + hh - 10, a, fontsize=9, fontweight='bold', color='#2E7D6B', va='top')
        _yaz(ax, bx + 12, y + hh - (30 if not ben else 12), m, bw - 24, fs)
        top = y - 14
    _kaydet(fig, yol)


def tabelalar(yol, tabelalar, sutun=2, w=8, fs=15, h=None, baslik=None):
    """tabelalar: [(üstteki küçük etiket ya da None, tabela yazısı)]"""
    n = len(tabelalar); sat = (n + sutun - 1) // sutun
    th = 110; h = h or (sat * (th + 55) + 30 + (50 if baslik else 0)) / 100
    fig, ax = _fig(w, h)
    top = h * 100 - 20
    if baslik:
        ax.text(w * 50, top - 5, baslik, fontsize=13.5, fontweight='bold', ha='center', va='top', color='#333'); top -= 50
    tw = (w * 100 - 40 - (sutun - 1) * 30) / sutun
    for i, (ust, yazi) in enumerate(tabelalar):
        r, c = divmod(i, sutun); x = 20 + c * (tw + 30); y = top - (r + 1) * th - r * 55
        if ust: ax.text(x + tw / 2, y + th + 8, ust, fontsize=10, ha='center', va='bottom', color='#555')
        ci = i % len(RENK)
        ax.add_patch(FancyBboxPatch((x + 6, y + 6), tw - 12, th - 12, boxstyle='round,pad=6', fc=RENK[ci], ec='#333', lw=2.5))
        _yaz(ax, x + tw / 2, y + th / 2, yazi, tw - 30, fs, renk='white', ha='center', va='center', kalin=True)
    _kaydet(fig, yol)


def not_defteri(yol, baslik, maddeler, w=6.4, fs=11.5, numara=True):
    kar = max(8, int((w * 100 - 130) / (fs * 0.56 * 100 / 72)))
    n = sum(len(textwrap.wrap(m, kar)) for m in maddeler)
    h = (n * fs * 1.45 * 100 / 72 + 14 * len(maddeler) + 140) / 100
    fig, ax = _fig(w, h)
    ax.add_patch(Rectangle((20, 15), w * 100 - 40, h * 100 - 30, fc='#FFFCEB', ec='#C9B97A', lw=2))
    ax.plot([75, 75], [15, h * 100 - 15], color='#E59A9A', lw=1.5)
    for k in range(6): ax.add_patch(Circle((45, h * 100 - 60 - k * (h * 100 - 100) / 5), 7, fc='white', ec='#999'))
    ax.text(90, h * 100 - 40, baslik, fontsize=13, fontweight='bold', va='top', color='#333')
    y = h * 100 - 85
    for i, m in enumerate(maddeler, 1):
        s = (f'{i}. ' if numara else '• ') + m
        k = _yaz(ax, 90, y, s, w * 100 - 130, fs, satir_ara=1.35)
        y -= k * fs * 1.45 * 100 / 72 + 14
    _kaydet(fig, yol)


def _yuz(ax, x, y, r, tur, renk):
    ax.add_patch(Circle((x, y), r, fc=renk, ec='#333', lw=2))
    for dx in (-r * 0.35, r * 0.35):
        ax.add_patch(Circle((x + dx, y + r * 0.25), r * 0.08, fc='#333'))
    if tur == 'mutlu': ax.add_patch(Arc((x, y - r * 0.05), r, r * 0.8, theta1=200, theta2=340, lw=2.5, color='#333'))
    elif tur == 'uzgun': ax.add_patch(Arc((x, y - r * 0.5), r * 0.9, r * 0.6, theta1=20, theta2=160, lw=2.5, color='#333'))
    elif tur == 'saskin': ax.add_patch(Circle((x, y - r * 0.35), r * 0.15, fc='white', ec='#333', lw=2.5))
    elif tur == 'kizgin':
        ax.plot([x - r * 0.5, x - r * 0.18], [y + r * 0.5, y + r * 0.38], color='#333', lw=2.5)
        ax.plot([x + r * 0.5, x + r * 0.18], [y + r * 0.5, y + r * 0.38], color='#333', lw=2.5)
        ax.add_patch(Arc((x, y - r * 0.5), r * 0.9, r * 0.5, theta1=20, theta2=160, lw=2.5, color='#333'))
    else: ax.plot([x - r * 0.35, x + r * 0.35], [y - r * 0.35, y - r * 0.35], color='#333', lw=2.5)


def yuzler(yol, liste, w=8, h=2.6, etiket_fs=11):
    """liste: [(etiket, tür)] tür: mutlu, uzgun, saskin, kizgin, duz"""
    fig, ax = _fig(w, h)
    n = len(liste); aralik = w * 100 / n
    renk = {'mutlu': '#FFE07A', 'uzgun': '#A9CDEB', 'saskin': '#F8C9A0', 'kizgin': '#F29C8F', 'duz': '#E3E3E3'}
    for i, (et, t) in enumerate(liste):
        x = aralik * (i + 0.5)
        _yuz(ax, x, h * 100 - 100, 58, t, renk.get(t, '#eee'))
        ax.text(x, 30, et, fontsize=etiket_fs, ha='center', va='center', fontweight='bold', color='#333')
    _kaydet(fig, yol)
