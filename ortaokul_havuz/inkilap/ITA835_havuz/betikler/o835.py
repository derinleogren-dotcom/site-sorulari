"""İTA.8.3.5 (Sakarya ve Büyük Taarruz, Mustafa Kemal'in rolü) ortak sabitler ve sahne yardımcıları."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA83_ortak")
from ita83 import *
from ita83 import _yz, _dl, _ok_ciz
K = "İTA.8.3.5"
KS = "ITA.8.3.5"
S_ = dict(SEHIR, Kocatepe=(30.55, 38.72), Haymana=(32.5, 39.43), Duatepe=(32.15, 39.45))
YAKIN = (29.6, 38.6, 33.6, 40.7)
BATI = (26.0, 37.6, 32.5, 40.6)
TR = (25.8, 35.8, 45.9, 42.4)
YUN = "#2f6496"
def yil(a, g, y=1921): return y + (sum([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30][:a - 1]) + g) / 365

def _kutu_yaz(s, kutular):
    for (x, y, w, h), m, fs in kutular:
        if m: s.ekle(kutu(x, y, w, h, "#FFFFFF", KOYU, 14, 3), _yz(x + 8, y + 6, w - 16, h - 12, m, fs))
    return s

def hat(alt1=None, alt2=None, fs=32):
    """Tek hat savunması | alan (satıh) savunması iki panel; alt etiketler."""
    s = sahne(KS, "hat_satih")
    return _kutu_yaz(s, [((200, 800, 420, 90), alt1, fs), ((985, 800, 420, 90), alt2, fs)])
def kocatepe(bant=None, fs=36):
    return sahne(KS, "kocatepe", yazilar=[((40, 40, 620, 90), bant, fs)] if bant else [])
def izmir(bant=None, fs=36):
    return sahne(KS, "izmir_giris", yazilar=[((560, 40, 520, 90), bant, fs)] if bant else [])
def masa(bant=None, fs=36):
    return sahne(KS, "mudanya", yazilar=[((560, 40, 520, 90), bant, fs)] if bant else [])
def meclis(sol=None, sag=None, fs=30, bant=None):
    """TBMM içi, iki konuşma balonu (sol, sağ milletvekili)."""
    s = sahne(KS, "baskomutan")
    for (x, y, w, h), m in (((50, 40, 460, 210), sol), ((1090, 40, 460, 210), sag)):
        if m: s.ekle(_yz(x + 10, y + 10, w - 20, h - 20, m, fs))
    if bant: _kutu_yaz(s, [((540, 300, 520, 80), bant, 32)])
    return s

NEHIR = [(31.05, 39.1), (31.45, 39.3), (31.75, 39.45), (31.95, 39.62), (31.85, 39.9), (31.6, 40.05), (31.0, 40.1), (30.55, 40.25), (30.35, 40.55), (30.45, 40.7)]
def sakarya_haritasi(numaralar=(), oklar=(), yazilar=(), nehir_adi=True, bbox=YAKIN, noktalar=()):
    h = Harita(bbox, 1600).kara()
    pts = " ".join(("M" if i == 0 else "L") + "%.1f,%.1f" % h.xy(*p) for i, p in enumerate(NEHIR))
    h.ham(f'<path d="{pts}" fill="none" stroke="#4A8FC9" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
    for o in oklar:
        pts_, renk, kesik = (o + (ANA, False))[:3]
        _ok_ciz(h, pts_, renk, kesik)
    for p in noktalar:
        x, y = h.xy(*p[0])
        h.ham(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="#d9534f" stroke="#1d2a33" stroke-width="3"/>')
        for st in ('fill="#fff" stroke="#fff" stroke-width="8"', 'fill="#1d2a33"'):
            h.ham(f'<text x="{x+24:.1f}" y="{y+12:.1f}" font-family="Arial" font-weight="bold" font-size="34" {st}>{p[1]}</text>')
    for nn in numaralar:
        x, y = h.xy(*nn[1])
        if len(nn) > 2:
            for st in ('fill="#fff" stroke="#fff" stroke-width="8"', 'fill="#1d2a33"'):
                h.ham(f'<text x="{x+56:.1f}" y="{y+12:.1f}" font-family="Arial" font-weight="bold" font-size="34" {st}>{nn[2]}</text>')
        h.ham(halka_yazi(x, y, nn[0], 46, 42))
    yz = list(yazilar) + ([("Sakarya Nehri", (31.25, 40.25), 30)] if nehir_adi else [])
    for m, (lon, lat), fs in yz:
        x, y = h.xy(lon, lat)
        for st in ('fill="#fff" stroke="#fff" stroke-width="7"', 'fill="#1d2a33"'):
            h.ham(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="{fs}" {st}>{m}</text>')
    return h.sahne(0)
