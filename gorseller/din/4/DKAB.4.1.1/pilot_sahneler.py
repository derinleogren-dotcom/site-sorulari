"""DKAB.4.1.1 Dinî ifadeleri günlük konuşmalarda doğru ve yerinde kullanır · yeniden yazım görselleri (19.12.2026).
Kurallar: insan figürü yok, melek tasviri yok; etiket/başlık/tablo yazıları kodla görselin içine yazılır (DejaVu Sans).
Tuval 1200 birim genişlik (A4 iki sütunlu baskıda ~80 mm) -> yazı boyu en az 34-36 birim.
Çalıştır:  python3 -I pilot_sahneler.py [P01 P02 ...]
"""
import sys, os, math, html
sys.path.insert(0, "/mnt/project-files/gorseller/din")
from _ortak import *                       # Sahne, P, parca, rect, circle, line, path, DIN, ok, egri_ok, ...
from vektorkit.nesne import mantar_pano, raptiye, spiral_defter, kalem as kalem_c
from PIL import ImageFont
sys.path.insert(0, "/home/user/site-sorulari/gorseller/din/4")
from _din4 import deniz_feneri, rahle, mushaf, takvim, yildiz5, bavul, besik, anahtar, kase, tabak, kasik, ilac_sisesi, hap_kutusu, vazo_cicek, saat_ikon, pencere, cami_siluet, saksi_bitki, masa, yatak, catlak_toprak, filiz, kuru_ot, bulut0, kalp, bozuk

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "DKAB.4.1.1"
W = 1200
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_F = {False: ImageFont.truetype(FONT, 100), True: ImageFont.truetype(FONTB, 100)}
KONTUR = "#3A3A3A"; YAZI = "#22262B"
RENK6 = ["#0f8b8d", "#4A7FC1", "#8A6BB8", "#E07A3F", "#6BAA5A", "#C9A13B"]
ACIK6 = ["#D7F0F0", "#DCE8F6", "#E9E1F4", "#FBE3D3", "#E1F0DA", "#F6EDCF"]
ESAS = ["Allah'a iman", "Meleklere iman", "Kitaplara iman", "Peygamberlere iman", "Ahiret gününe iman", "Kader ve kazaya iman"]

# ------------------------------------------------------------------ yazı
def olc(s, fs, b=False): return _F[b].getlength(s) * fs / 100
def esc(s): return html.escape(s, quote=False)

def T(x, y, s, fs=40, renk=YAZI, anc="middle", b=False, aci=0, extra=""):
    """Tek satır yazı; y = taban çizgisi."""
    rot = f' transform="rotate({aci} {f(x)} {f(y)})"' if aci else ""
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="DejaVu Sans" font-size="{f(fs)}" fill="{renk}" '
            f'text-anchor="{anc}" font-weight="{"bold" if b else "normal"}"{rot} {extra}>{esc(s)}</text>')

def sar(s, fs, w, b=False):
    out = []
    for para in s.split("\n"):
        sat = ""
        for k in para.split(" "):
            dene = (sat + " " + k).strip()
            if olc(dene, fs, b) <= w or not sat: sat = dene
            else: out.append(sat); sat = k
        out.append(sat)
    return out

def TK(x, y, w, h, s, fs=40, renk=YAZI, b=False, hiza="middle", min_fs=30, ara=1.25, dikey="orta"):
    """Kutuya sığdırılmış, satırlara bölünmüş yazı (gerekirse küçülür)."""
    while True:
        sat = sar(s, fs, w, b)
        if (len(sat) * fs * ara <= h and all(olc(l, fs, b) <= w for l in sat)) or fs <= min_fs: break
        fs -= 1
    top = len(sat) * fs * ara
    y0 = y + (h - top) / 2 if dikey == "orta" else y
    xx = x + w / 2 if hiza == "middle" else (x if hiza == "start" else x + w)
    return "".join(T(xx, y0 + fs * ara * i + fs * 0.95, l, fs, renk, hiza, b) for i, l in enumerate(sat))

def kart(x, y, w, h, s, dolgu="#FFFFFF", kenar=KONTUR, fs=40, b=False, rx=16, renk=YAZI, sw=3, pad=16, golge=True, hiza="middle", aci=0, dash=""):
    g = ""
    if golge: g += f'<rect x="{f(x+7)}" y="{f(y+8)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="#000" opacity="0.12"/>'
    g += f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{dolgu}" stroke="{kenar}" stroke-width="{sw}" {dash}/>'
    g += TK(x + pad, y + pad * 0.6, w - 2 * pad, h - pad * 1.2, s, fs, renk, b, hiza, min_fs=24)
    if aci: g = f'<g transform="rotate({aci} {f(x+w/2)} {f(y+h/2)})">{g}</g>'
    return g

def tablo(x, y, gen, rh, bas, satirlar, fs=36, bas_renk=None, bas_yazi="#FFFFFF", zebra="#F1F8F8", hiza=None, bas_h=None, kenar="#5E6670"):
    """gen: sütun genişlikleri; satirlar: hücre metinleri listesi. Hücre değeri ('✓') tik, ('✗') çarpı çizer."""
    bas_renk = bas_renk or DIN["ana"]; bh = bas_h or rh
    g = []; tw = sum(gen)
    g.append(f'<rect x="{f(x+6)}" y="{f(y+8)}" width="{f(tw)}" height="{f(bh+rh*len(satirlar))}" fill="#000" opacity="0.10"/>')
    xx = x
    for j, c in enumerate(gen):
        g.append(rect(xx, y, c, bh, bas_renk, sw=2.5))
        if bas[j]: g.append(TK(xx + 8, y + 4, c - 16, bh - 8, bas[j], fs, bas_yazi, True, min_fs=28))
        xx += c
    for i, row in enumerate(satirlar):
        yy = y + bh + i * rh; xx = x
        for j, c in enumerate(gen):
            g.append(rect(xx, yy, c, rh, zebra if i % 2 else "#FFFFFF", sw=2.5))
            v = row[j]
            if v == "✓": g.append(tik(xx + c / 2, yy + rh / 2, min(c, rh) / 110))
            elif v == "✗": g.append(carpi(xx + c / 2, yy + rh / 2, min(c, rh) / 130))
            elif v == "—": g.append(line(xx + c / 2 - 16, yy + rh / 2, xx + c / 2 + 16, yy + rh / 2, sw=4, color="#A7AFB8"))
            elif v:
                h_ = (hiza[j] if hiza else ("start" if j == 0 else "middle"))
                g.append(TK(xx + 14, yy + 3, c - 28, rh - 6, v, fs, YAZI, False, h_, min_fs=26))
            xx += c
    return "".join(g)

def tik(cx, cy, r=1.0, renk="#3E8E41"):
    return f'<path d="M{f(cx-26*r)},{f(cy)} L{f(cx-8*r)},{f(cy+20*r)} L{f(cx+28*r)},{f(cy-22*r)}" fill="none" stroke="{renk}" stroke-width="{f(9*r)}" stroke-linecap="round" stroke-linejoin="round"/>'
def carpi(cx, cy, r=1.0, renk="#D9574F"):
    a = 20 * r
    return f'<path d="M{f(cx-a)},{f(cy-a)} L{f(cx+a)},{f(cy+a)} M{f(cx+a)},{f(cy-a)} L{f(cx-a)},{f(cy+a)}" stroke="{renk}" stroke-width="{f(8*r)}" stroke-linecap="round"/>'

# ------------------------------------------------------------------ mekân ve nesneler
def duvar(H, renk="#F5EEDF", zemin_y=None, zemin="#D9B98C", supurge=True):
    zy = zemin_y if zemin_y is not None else H - 90
    g = [rect0(-5, -5, W + 10, H + 10, renk), rect0(-5, zy, W + 10, H - zy + 10, zemin)]
    if supurge: g.append(rect(-5, zy - 16, W + 10, 16, "#B98C5A", sw=2))
    for i in range(0, W, 120): g.append(line(i, zy + 20, i - 60, H + 5, sw=2, color="#C4A273"))
    return "".join(g)

def masa_zemin(H, renk="#E3C79B", koyu="#CFAE7B"):
    g = [rect0(-5, -5, W + 10, H + 10, renk)]
    for i in range(1, 9):
        y = i * H / 9
        g.append(f'<path d="M-5,{f(y)} Q{W*0.3},{f(y-10)} {W*0.6},{f(y+6)} T{W+5},{f(y-4)}" stroke="{koyu}" stroke-width="3" fill="none"/>')
    return "".join(g)

def tahta(x, y, w, h, renk="#2F5D4A"):
    return (rect(x - 18, y - 18, w + 36, h + 36, "#9C6B3E", rx=8) + rect(x, y, w, h, renk, rx=4) +
            rect(x + 40, y + h + 14, w - 80, 16, "#B98C5A", rx=4) + rect(x + w - 220, y + h + 4, 60, 12, "#FFFFFF", rx=3, sw=1.5) +
            rect(x + w - 140, y + h + 4, 70, 14, "#F7C948", rx=3, sw=1.5))

def kagit(x, y, w, h, dolgu="#FFFFFF", aci=0, rapt=True, ic=""):
    g = f'<rect x="{f(x+6)}" y="{f(y+8)}" width="{f(w)}" height="{f(h)}" fill="#000" opacity="0.13"/>' + rect(x, y, w, h, dolgu, sw=2.5) + ic
    if rapt: g += raptiye(x + w / 2, y + 22, "#D9574F")
    if aci: g = f'<g transform="rotate({aci} {f(x+w/2)} {f(y+h/2)})">{g}</g>'
    return g

def yapiskan(x, y, w, h, s, renk="#FBE38E", fs=34, aci=-3):
    g = (f'<rect x="{f(x+5)}" y="{f(y+7)}" width="{f(w)}" height="{f(h)}" fill="#000" opacity="0.12"/>' + rect(x, y, w, h, renk, sw=2) +
         rect(x + w * 0.3, y - 14, w * 0.4, 30, "#FFFFFF", sw=0, extra='opacity="0.7"') + TK(x + 14, y + 12, w - 28, h - 24, s, fs, "#3a2f10", True))
    return f'<g transform="rotate({aci} {f(x+w/2)} {f(y+h/2)})">{g}</g>'

def defter_sayfa(x, y, w, h, cizgi=62, ilk=150, kenar_x=110):
    g = [f'<rect x="{f(x+7)}" y="{f(y+9)}" width="{f(w)}" height="{f(h)}" rx="10" fill="#000" opacity="0.13"/>', rect(x, y, w, h, "#FFFFFF", rx=10, sw=3)]
    yy = y + ilk
    while yy < y + h - 20:
        g.append(line(x + 10, yy, x + w - 10, yy, sw=2, color="#9CC3E6")); yy += cizgi
    g.append(line(x + kenar_x, y + 8, x + kenar_x, y + h - 8, sw=2.5, color="#E88C8C"))
    for i in range(int(h / 70)):
        cy = y + 40 + i * 70
        g.append(circle(x - 4, cy, 13, "#FFFFFF", sw=2.5) + f'<path d="M{f(x-22)},{f(cy)} Q{f(x-4)},{f(cy-24)} {f(x+14)},{f(cy)}" stroke="#8B9199" stroke-width="5" fill="none"/>')
    return "".join(g)

def telefon(x, y, w, h, baslik):
    g = [f'<rect x="{f(x+8)}" y="{f(y+10)}" width="{f(w)}" height="{f(h)}" rx="56" fill="#000" opacity="0.15"/>',
         rect(x, y, w, h, "#2E3440", rx=56), rect(x + 22, y + 70, w - 44, h - 120, "#EAF2EC", rx=10),
         rect(x + w / 2 - 60, y + 28, 120, 16, "#4C566A", rx=8), rect(x + 22, y + 70, w - 44, 92, DIN["koyu"], rx=10),
         circle(x + 80, y + 116, 30, "#F6EDCF", sw=2), T(x + 80, y + 129, baslik[0], 34, DIN["koyu"], b=True),
         T(x + 128, y + 128, baslik, 38, "#FFFFFF", "start", True), rect(x + w / 2 - 70, y + h - 34, 140, 10, "#7B8494", rx=5)]
    return "".join(g)

def balon_m(x, y, w, s, sag=False, fs=34, renk=None):
    """Sohbet balonu; yükseklik metne göre. (svg, yükseklik) döner."""
    sat = sar(s, fs, w - 40)
    h = len(sat) * fs * 1.25 + 30
    d = renk or ("#CDEFD3" if sag else "#FFFFFF")
    g = rect(x, y, w, h, d, rx=22, sw=2.5)
    tx = x + 20
    for i, l in enumerate(sat): g += T(tx, y + 18 + fs * 1.25 * i + fs * 0.92, l, fs, YAZI, "start")
    return g, h

def kitap_sirt(x, zemin, w, h, renk, yazi, fs=34, yazi_renk="#FFFFFF", bant="#F7C948"):
    g = rect(x, zemin - h, w, h, renk, rx=6) + rect(x, zemin - h + 30, w, 12, bant, sw=0) + rect(x, zemin - 52, w, 12, bant, sw=0)
    cx, cy = x + w / 2, zemin - h / 2
    while olc(yazi, fs, True) > h - 110 and fs > 24: fs -= 1
    g += T(cx, cy + fs * 0.35, yazi, fs, yazi_renk, b=True, aci=-90)
    return g

def bayrak_seridi(y, n=12, renkler=None):
    renkler = renkler or RENK6
    g = [f'<path d="M-5,{y} Q{W/2},{y+50} {W+5},{y}" stroke="#6E4A2C" stroke-width="3" fill="none"/>']
    for i in range(n):
        x = 40 + i * (W - 80) / (n - 1); yy = y + 50 * (1 - ((x - W / 2) / (W / 2)) ** 2) * 0.98
        g.append(f'<polygon points="{f(x-24)},{f(yy)} {f(x+24)},{f(yy)} {f(x)},{f(yy+46)}" fill="{renkler[i % len(renkler)]}" stroke="{KONTUR}" stroke-width="2"/>')
    return "".join(g)

def kaydet_(s, ad):
    yol = os.path.join(OUT, f"{KOD}_{ad}"); s.kaydet(yol); print("ok", ad)

# ================================================================== DKAB.4.1.1 yardımcıları
AD_RENK = {"Ece": "#C8508A", "Kerem": "#2F6DB5", "Ayşe": "#8A6BB8", "Yusuf": "#D2691E", "Öğretmen": DIN["koyu"], "Kerem'in annesi": "#3E8E41"}

def mesaj(x, y, w, ad, metin, fs=34, dolgu="#FFFFFF", renk=None):
    """Grup sohbeti balonu: üstte gönderen adı (kalın, renkli), altında metin. (svg, h)"""
    sat = sar(metin, fs, w - 40)
    h = 30 + fs * 1.15 + len(sat) * fs * 1.25 + 14
    g = rect(x, y, w, h, dolgu, rx=22, sw=2.5) + T(x + 20, y + 16 + fs * 0.95, ad, fs, renk or AD_RENK.get(ad, DIN["koyu"]), "start", True)
    for i, l in enumerate(sat): g += T(x + 20, y + 22 + fs * 1.15 + fs * 1.25 * i + fs * 0.92, l, fs, YAZI, "start")
    return g, h

def ad_balon(x, y, w, h, ad, metin, kx, ky, fs=36, dolgu="#FFFFFF"):
    """Ad etiketli konuşma balonu (kişi çizilmez): sol üstte ad şeridi."""
    g = (rect(x, y, w, h, dolgu, rx=26, sw=3) +
         f'<polygon points="{f(x+2)},{f(y+h*0.45)} {f(x+2)},{f(y+h*0.75)} {f(kx)},{f(ky)}" fill="{dolgu}" stroke="{KONTUR}" stroke-width="3" stroke-linejoin="round"/>' +
         rect0(x - 2, y + h * 0.45 + 3, 8, h * 0.3 - 6, dolgu))
    rw = olc(ad, 32, True) + 40
    g += rect(x + 24, y - 26, rw, 52, AD_RENK.get(ad, DIN["koyu"]), rx=26, sw=2) + T(x + 24 + rw / 2, y + 11, ad, 32, "#FFFFFF", b=True)
    g += TK(x + 24, y + 30, w - 48, h - 44, metin, fs, YAZI, min_fs=32)
    return g

def baslik_bant(y, s_, renk=None, x=40, w=None, fs=42, h=80):
    w = w or W - 2 * x
    return rect(x, y, w, h, renk or DIN["koyu"], rx=h / 2) + T(x + w / 2, y + h / 2 + fs * 0.36, s_, fs, "#FFFFFF", b=True)

def saat(cx, cy, r, sa, dk, yazi_=None):
    g = saat_ikon(cx, cy, r, sa, dk)
    if yazi_: g += kart(cx - 95, cy + r + 18, 190, 62, yazi_, "#FFFFFF", KONTUR, 34, True, golge=False, rx=12)
    return g

def soru_isareti_kutu(x, y, w, h, fs=60):
    return soru_kutusu(x, y, w, h) + T(x + w / 2, y + h / 2 + fs * 0.36, "?", fs, DIN["koyu"], b=True)

def bina_on(x, zemin, w, h, duvar_="#F2E3C6", cati="#B5523B", pencere_n=2, kapi_=True, tabela=None, tabela_renk=None):
    g = [poly0([(x - 20, zemin - h), (x + w / 2, zemin - h - 90), (x + w + 20, zemin - h)], cati, f'stroke="{KONTUR}" stroke-width="3"'),
         rect(x, zemin - h, w, h, duvar_, sw=3)]
    for i in range(pencere_n):
        px = x + 30 + i * (w - 60) / max(pencere_n, 1) + 10
        g.append(rect(px, zemin - h + 40, (w - 60) / pencere_n - 30, 90, "#BFDDF0", sw=3))
    if kapi_: g.append(rect(x + w / 2 - 45, zemin - 150, 90, 150, "#9C6B43", rx=6) + circle(x + w / 2 + 25, zemin - 75, 6, "#E3B23C", sw=1.5))
    if tabela: g.append(kart(x + 20, zemin - h - 70, w - 40, 64, tabela, tabela_renk or "#FFFFFF", KONTUR, 34, True, golge=False, rx=10))
    return "".join(g)

def harf_daire(cx, cy, t, r=34, renk=None):
    return circle(cx, cy, r, renk or DIN["ana"], sw=3) + T(cx, cy + r * 0.42, t, r * 1.15, "#FFFFFF", b=True)

def gokkusagi_(cx, cy, r):
    g = ""
    for i, c in enumerate(["#D9574F", "#F29E4C", "#F7C948", "#6BAA5A", "#4A7FC1", "#8A6BB8"]):
        rr = r - i * 16
        g += f'<path d="M{f(cx-rr)},{f(cy)} A{f(rr)},{f(rr)} 0 0 1 {f(cx+rr)},{f(cy)}" fill="none" stroke="{c}" stroke-width="16"/>'
    return g

# ================================================================== SAHNELER (test)
def P01():  # 4-B sınıf grubu: Kerem'in mesajı ve cevaplar
    H = 920; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    x, y, w, h = 250, 20, 700, 880
    s.ekle(telefon(x, y, w, h, "4-B Sınıfı"))
    yy = y + 185
    for ad, t, d in [("Kerem", "Bisikletten düştüm, kolum alçıya alındı. Yarın okula gelemeyeceğim.", "#FFFFFF"),
                     ("Ayşe", "Maşallah!", "#FFFFFF"), ("Yusuf", "Geçmiş olsun, Allah şifa versin.", "#FFFFFF"),
                     ("Ece", "Hayırlı olsun Kerem!", "#FFFFFF")]:
        g, bh = mesaj(x + 40, yy, w - 120, ad, t, 34, d); s.ekle(g); yy += bh + 20
    s.ekle(p("kalemlik", 120, 880, h=180), p("kitap_yigini", 1090, 880, h=150))
    kaydet_(s, "P01")

def P02():  # aile haftalık planı panosu
    H = 900; s = Sahne(W, H); s.ekle(duvar(H, "#EEF3F1", zemin_y=960, supurge=False))
    s.ekle(mantar_pano(20, 20, 1160, 860))
    s.ekle(baslik_bant(50, "Ailemizin Bu Haftası", DIN["koyu"], x=260, w=680))
    gun = [("Pazartesi", "Dedem hastaneden eve dönüyor.", "ilac"), ("Salı", "Teyzem otobüsle İzmir'e gidiyor.", "bavul"),
           ("Çarşamba", "Komşumuz yeni evine taşınıyor.", "anahtar"), ("Perşembe", "Kuzenim Elif doğdu, onu görmeye gidiyoruz.", "besik")]
    for i, (g_, t, ik) in enumerate(gun):
        x = 50 + i * 278; y = 160
        g = (f'<rect x="{x+6}" y="{y+8}" width="262" height="690" rx="14" fill="#000" opacity="0.12"/>' + rect(x, y, 262, 690, "#FFFFFF", rx=14) +
             rect(x, y, 262, 74, RENK6[i], rx=14) + rect0(x + 1.5, y + 50, 259, 24, RENK6[i]) + T(x + 131, y + 52, g_, 34, "#FFFFFF", b=True))
        cx = x + 131
        if ik == "ilac": g += ilac_sisesi(cx - 40, y + 330, 150) + hap_kutusu(cx + 50, y + 330, 90)
        elif ik == "bavul": g += bavul(cx, y + 330, 190)
        elif ik == "anahtar": g += p("mustakil_ev", cx, y + 300, h=150) + anahtar(cx - 60, y + 320, 120)
        else: g += besik(cx, y + 330, 150)
        g += line(x + 20, y + 360, x + 242, y + 360, sw=2, color="#C9CED4")
        g += TK(x + 18, y + 380, 226, 290, t, 34, YAZI, min_fs=32)
        s.ekle(f'<g transform="rotate({[-1.2, 1, -0.8, 1.2][i]} {x+131} {y+345})">{g}</g>', raptiye(x + 131, y + 18, "#D9574F"))
    kaydet_(s, "P02")

def P03():  # Ece'nin defteri: hangi durumda ne denir?
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(defter_sayfa(90, 40, 1020, 820, cizgi=70, ilk=170))
    s.ekle(T(600, 115, "Hangi durumda ne denir?", 44, DIN["koyu"], b=True), T(1080, 160, "Ece · 4-B", 32, "#5E6670", "end"))
    sat = [["Yemeğe başlarken", "Bismillah"], ["Yemek bitince", "Elhamdülillah"], ["Güzel bir bebek görünce", "Estağfurullah"],
           ["Namazdan çıkan birine", "Allah kabul etsin"]]
    s.ekle(tablo(170, 210, [470, 430], 130, ["Durum", "Ece'nin yazdığı söz"], sat, fs=38, bas_h=90))
    s.ekle(kalem_c(700, 880, 1000, 850))
    kaydet_(s, "P03")

def P04():  # yeni açılan fırın
    H = 900; s = Sahne(W, H)
    s.ekle(rect0(-5, -5, W + 10, 700, "#D6ECF8"), rect0(-5, 700, W + 10, 210, "#C9C2B6"), rect0(-5, 700, W + 10, 18, "#A59E92"))
    s.ekle(bulut0(200, 110, 120), bulut0(1000, 90, 100))
    s.ekle(rect(150, 200, 900, 500, "#F2E3C6", sw=3), rect(130, 170, 940, 50, "#B5523B", sw=3))
    s.ekle(rect(230, 240, 740, 110, "#7A4A2C", rx=10), T(600, 318, "EKMEK FIRINI", 64, "#FFE7A0", b=True))
    s.ekle(rect(190, 390, 430, 300, "#BFDDF0", sw=4), rect(190, 600, 430, 90, "#D9B98C", sw=3))
    s.ekle(p("ekmek", 300, 615, h=110), p("ekmek", 480, 615, h=110))
    s.ekle(rect(700, 400, 280, 300, "#9C6B43", rx=6), circle(940, 560, 9, "#E3B23C", sw=2))
    s.ekle(f'<g transform="rotate(-4 400 470)">' + rect(230, 410, 350, 120, "#FFFFFF", rx=12, sw=4, extra='style="stroke:#D9574F"') +
           T(405, 462, "BUGÜN", 40, "#D9574F", b=True) + T(405, 510, "AÇILDIK!", 40, "#D9574F", b=True) + "</g>")
    s.ekle(p("balonlar", 90, 700, h=330), p("balonlar", 1110, 700, h=330, ayna=True))
    s.ekle(kart(720, 430, 240, 120, "Sahibi: Hasan Usta", "#FFFDF4", KONTUR, 32, True, golge=False, rx=10))
    kaydet_(s, "P04")

def P05():  # Kerem'in gün planı kartı
    H = 880; s = Sahne(W, H); s.ekle(masa_zemin(H, "#DCE9F2", "#C8DAE7"))
    s.ekle(kagit(80, 40, 1040, 800, "#FFFDF4", rapt=False))
    s.ekle(T(600, 120, "Kerem'in Cuma Günü", 46, DIN["koyu"], b=True), line(200, 140, 1000, 140, sw=3, color=DIN["ana"]))
    satir = [(8, 30, "08.30", "Matematik sınavına başlıyorum."), (12, 30, "12.30", "Öğle yemeğimi bitirdim."),
             (17, 0, "17.00", "Yarın maçımız var, kazanmak istiyoruz.")]
    for i, (sa, dk, yz, t) in enumerate(satir):
        y = 190 + i * 210
        s.ekle(rect(130, y, 940, 180, ACIK6[i + 1], rx=18), saat(240, y + 68, 52, sa, dk), T(240, y + 160, yz, 34, YAZI, b=True),
               harf_daire(370, y + 90, str(i + 1), 34, RENK6[i + 1]), TK(430, y + 20, 610, 140, t, 40, YAZI, hiza="start", min_fs=34))
    kaydet_(s, "P05")

def P06():  # anlam tablosu, bir hücre boş
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#F4F0FA", zemin_y=920, supurge=False))
    s.ekle(mantar_pano(30, 30, 1140, 800))
    ic = T(600, 150, "Sözlerimiz ve Anlamları", 44, DIN["koyu"], b=True)
    sat = [["Bismillah", "Allah'ın adıyla"], ["İnşallah", "Allah dilerse"], ["Maşallah", ""], ["Elhamdülillah", "Allah'a hamd olsun"]]
    ic += tablo(120, 190, [380, 580], 120, ["Dinî ifade", "Anlamı"], sat, fs=40, bas_h=86)
    ic += soru_isareti_kutu(560, 190 + 86 + 240 + 14, 500, 92, 60)
    s.ekle(kagit(80, 70, 1040, 740, "#FFFFFF", ic=ic))
    kaydet_(s, "P06")

def P07():  # Ayşe'nin resim grafiği
    H = 900; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#FFF9EC"))
    s.ekle(rect(30, 20, 1140, 860, "#FFFFFF", rx=20))
    s.ekle(T(600, 95, "Ayşe'nin bu hafta kullandığı sözler", 42, DIN["koyu"], b=True))
    veri = [("Bismillah", 7), ("Elhamdülillah", 6), ("İnşallah", 4), ("Allah razı olsun", 3), ("Geçmiş olsun", 1)]
    for i, (ad, n) in enumerate(veri):
        y = 150 + i * 122
        s.ekle(rect(60, y, 1080, 108, ACIK6[i] if i % 2 == 0 else "#FFFFFF", rx=10, sw=2))
        s.ekle(TK(80, y + 8, 330, 92, ad, 38, YAZI, True, "start", min_fs=32))
        s.ekle(line(430, y + 8, 430, y + 100, sw=3, color="#9AA3AD"))
        for k in range(n): s.ekle(yildiz5(490 + k * 92, y + 56, 36, RENK6[i]))
    s.ekle(rect(320, 790, 560, 70, "#F6EDCF", rx=12, sw=2.5), yildiz5(400, 825, 28, "#C9A13B"), T(450, 838, "= 1 kez kullandı", 36, YAZI, "start", True))
    kaydet_(s, "P07")

def tally(x, y, n, h=70, renk="#2B4C7E"):
    g = ""; xx = x
    for grp in range(0, n, 5):
        k = min(5, n - grp)
        for i in range(min(k, 4)): g += line(xx + i * 22, y, xx + i * 22, y + h, sw=6, color=renk)
        if k == 5: g += line(xx - 12, y + h * 0.75, xx + 3 * 22 + 12, y + h * 0.25, sw=6, color=renk)
        xx += 4 * 22 + 40
    return g

def P08():  # çetele tablosu
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6F0E0", "#D2E3C8"))
    s.ekle(defter_sayfa(100, 40, 1000, 780, cizgi=120, ilk=300))
    s.ekle(T(600, 115, "Ailemizin bu hafta söylediği sözler", 40, DIN["koyu"], b=True), T(600, 170, "(Ece'nin çetelesi)", 34, "#5E6670"))
    veri = [("Bismillah", 8), ("Elhamdülillah", 7), ("Geçmiş olsun", 2), ("Hayırlı yolculuklar", 3)]
    s.ekle(rect(180, 200, 880, 70, DIN["ana"], rx=8), T(400, 248, "Söz", 38, "#FFFFFF", b=True), T(830, 248, "Çetele", 38, "#FFFFFF", b=True))
    for i, (ad, n) in enumerate(veri):
        y = 300 + i * 120
        s.ekle(T(240, y + 60, ad, 38, YAZI, "start"), tally(680, y + 15, n))
    s.ekle(p("iftar_sofrasi", 1040, 840, h=1) if False else "")
    kaydet_(s, "P08")

def P09():  # babaanneye geçmiş olsun kartı
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H, "#F3E3D3", "#E3CDB6"))
    s.ekle(rect(60, 70, 520, 720, "#FDE9EC", rx=12), rect(600, 70, 540, 720, "#FFFFFF", rx=12), line(590, 70, 590, 790, sw=4, color="#C9B6B9"))
    s.ekle(yatak(320, 560, 420, "#E98FA0"), termometre_el(170, 680, 150, -15) if False else "", ilac_sisesi(160, 730, 130), hap_kutusu(330, 735, 100), vazo_cicek(470, 735, 170))
    s.ekle(kalp(320, 190, 60, "#E98FA0"), T(320, 300, "Babaanneme", 38, "#B44A6A", b=True))
    s.ekle(T(640, 160, "Sevgili babaanneciğim,", 38, YAZI, "start"))
    s.ekle(soru_isareti_kutu(640, 210, 460, 230, 80))
    s.ekle(TK(640, 470, 460, 160, "Seni çok özledim, yakında yine birlikte oyun oynayalım.", 36, YAZI, hiza="start"))
    s.ekle(T(1090, 720, "Ece", 42, "#B44A6A", "end", True))
    kaydet_(s, "P09")

def P10():  # kroki: Yusuf'un cuma rotası + yapılacaklar listesi
    H = 900; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#EAF1E4"))
    # sokaklar
    s.ekle(rect0(-5, 400, 760, 90, "#B9BEC5"), rect0(330, -5, 90, 910, "#B9BEC5"))
    for xx in range(10, 740, 70): s.ekle(rect0(xx, 441, 36, 8, "#FFFFFF"))
    for yy in range(10, 900, 70): s.ekle(rect0(371, yy, 8, 36, "#FFFFFF"))
    s.ekle(rect0(758, -5, 10, H + 10, "#9AA3AD"))
    yer = [("cami_dis", 175, 320, 220, "1", "Cami"), ("ekmek", 590, 320, 110, "2", "Fırın"), ("hastane", 175, 800, 200, "3", "Hastane"), ("otobus", 580, 820, 110, "4", "Otogar")]
    for ad, x, zy, h, n, et in yer:
        s.ekle(p(ad, x, zy, h=h), harf_daire(x - 115, zy - h - 10 if x < 300 else zy - h - 20, n, 34, DIN["kir"]),
               kart(x - 90, zy + 8, 180, 52, et, "#FFFFFF", KONTUR, 32, True, golge=False, rx=10))
    s.ekle(rect(500, 520, 170, 90, "#F7C948", rx=12), T(585, 578, "EV", 40, YAZI, b=True))
    s.ekle(ok(500, 565, 425, 565, sw=6, renk=DIN["kir"]))
    s.ekle(yon := "")
    # yapılacaklar
    s.ekle(kagit(790, 40, 380, 820, "#FFFDF4", ic=
        T(980, 120, "Cuma günü", 38, DIN["koyu"], b=True) + T(980, 165, "yapacaklarım", 38, DIN["koyu"], b=True) +
        "".join(harf_daire(840, 250 + i * 160, str(i + 1), 28, DIN["kir"]) + TK(880, 200 + i * 160, 270, 110, t, 34, YAZI, hiza="start", min_fs=32)
                for i, t in enumerate(["Babamı namazdan sonra karşıla.", "Ekmek al.", "Hasta komşumuzu ziyaret et.", "Dayımı yolcu et."]))))
    kaydet_(s, "P10")

def P11():  # cami avlusu: vakit panosu + saat
    H = 900; s = Sahne(W, H)
    s.ekle(rect0(-5, -5, W + 10, 640, "#D6ECF8"), rect0(-5, 640, W + 10, 270, "#E6DCC8"))
    for i in range(0, W, 80): s.ekle(line(i, 640, i - 40, 900, sw=2, color="#D3C6AE"))
    s.ekle(p("cami_dis", 380, 660, h=560), p("sadirvan", 820, 760, h=260))
    s.ekle(rect(880, 60, 290, 330, "#FFFFFF", rx=14), rect(880, 60, 290, 70, DIN["koyu"], rx=14), rect0(881.5, 110, 287, 20, DIN["koyu"]),
           T(1025, 108, "Cuma Namazı", 34, "#FFFFFF", b=True), T(1025, 190, "Başlıyor", 32, "#5E6670"), T(1025, 240, "13.05", 46, YAZI, b=True),
           T(1025, 300, "Bitiyor", 32, "#5E6670"), T(1025, 350, "13.35", 46, YAZI, b=True))
    s.ekle(rect(600, 40, 230, 290, "#9C6B3E", rx=12), saat(715, 160, 92, 13, 40), T(715, 305, "13.40", 40, "#FFFFFF", b=True))
    for i in range(5): s.ekle(rect(40 + i * 70, 790, 52, 22, ["#2B4C7E", "#7A4A2C", "#3E3E3E", "#8A5A35", "#2F5D4A"][i], rx=10))
    kaydet_(s, "P11")

def P12():  # Kerem'in D/Y kâğıdı
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(kagit(50, 30, 1100, 840, "#FFFFFF", rapt=False))
    s.ekle(T(600, 105, "Doğru mu, yanlış mı?", 44, DIN["koyu"], b=True), T(1110, 160, "Ad: Kerem", 34, "#5E6670", "end"))
    st = ["İnşallah, gelecekte yapılacak işler için söylenir.", "Maşallah, hasta birine söylenir.",
          "Allah razı olsun, iyilik yapana söylenir.", "Sübhanallah, yemeğe başlarken söylenir."]
    sec = ["D", "D", "D", "Y"]
    s.ekle(rect(90, 190, 1020, 76, DIN["ana"], rx=8), T(500, 240, "Cümle", 36, "#FFFFFF", b=True), T(960, 240, "D", 36, "#FFFFFF", b=True), T(1060, 240, "Y", 36, "#FFFFFF", b=True))
    for i, t in enumerate(st):
        y = 280 + i * 140
        s.ekle(rect(90, y, 1020, 130, "#F1F8F8" if i % 2 else "#FFFFFF", sw=2), T(115, y + 78, f"{i+1}.", 36, YAZI, "start", True),
               TK(165, y + 10, 730, 110, t, 36, YAZI, hiza="start", min_fs=32))
        for j, h_ in enumerate("DY"):
            cx = 960 + j * 100
            s.ekle(rect(cx - 34, y + 31, 68, 68, "#FFFFFF", rx=8, sw=2.5))
            if sec[i] == h_: s.ekle(carpi(cx, y + 65, 1.1, "#2B4C7E"))
    kaydet_(s, "P12")

def P13():  # sofra sözlerimiz afişi
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#FFF3E0", zemin_y=920, supurge=False))
    s.ekle(rect(30, 20, 1140, 820, "#FFFFFF", rx=20, sw=4), baslik_bant(45, "Sofra Sözlerimiz", "#C8693E", x=300, w=600))
    pan = [("Yemeğe başlarken", "dolu", "Bismillah"), ("Yemek yiyene", "yarim", "Afiyet olsun"), ("Yemek bitince", "bos", None)]
    for i, (bas, du, soz) in enumerate(pan):
        x = 60 + i * 365
        s.ekle(rect(x, 160, 345, 640, ACIK6[i + 3], rx=16), harf_daire(x + 40, 205, str(i + 1), 28, "#C8693E"), TK(x + 75, 175, 260, 60, bas, 32, YAZI, True, min_fs=32))
        cx = x + 172
        if du == "dolu": s.ekle(kase(cx, 470, 210, True), kasik(cx + 90, 500, 70))
        elif du == "yarim": s.ekle(kase(cx, 470, 210, True, "#F3B58B", buharli=False), kasik(cx - 20, 420, 110))
        else: s.ekle(kase(cx, 470, 210, False), kasik(cx + 90, 500, 70), tabak(cx, 540, 230, "kirinti"))
        if soz: s.ekle(kart(x + 30, 610, 285, 140, soz, "#FFFFFF", KONTUR, 40, True, rx=14))
        else: s.ekle(soru_isareti_kutu(x + 30, 610, 285, 140, 72))
    kaydet_(s, "P13")

def P14():  # dört resim kartı + söz listesi
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6F0E0", "#D2E3C8"))
    poz = [(40, 30), (330, 30), (620, 30), (910, 30)]
    for i, (x, y) in enumerate(poz):
        s.ekle(f'<rect x="{x+6}" y="{y+8}" width="260" height="380" rx="16" fill="#000" opacity="0.12"/>', rect(x, y, 260, 380, "#FFFFFF", rx=16),
               harf_daire(x + 40, y + 40, str(i + 1), 30, RENK6[i]))
        cx = x + 130
        if i == 0: s.ekle(p("mustakil_ev", cx, y + 280, h=160), anahtar(cx - 90, y + 330, 120), p("koli", cx + 70, y + 360, h=70))
        if i == 1: s.ekle(p("otobus", cx, y + 240, w=230), bavul(cx - 50, y + 360, 100), bavul(cx + 50, y + 360, 80, "#4A7FC1"))
        if i == 2: s.ekle(besik(cx, y + 320, 150), p("balonlar", cx + 90, y + 200, h=150))
        if i == 3: s.ekle(p("yardim_kolisi", cx, y + 340, h=230))
    s.ekle(rect(40, 450, 1120, 420, "#FFFDF4", rx=16), T(600, 510, "Söylenecek sözler", 40, DIN["koyu"], b=True))
    soz = ["Allah razı olsun.", "Hayırlı olsun, güle güle oturun.", "Hayırlı yolculuklar.", "Maşallah, Allah analı babalı büyütsün."]
    for i, t in enumerate(soz):
        y = 545 + i * 78
        s.ekle(harf_daire(100, y + 30, "abcd"[i], 28, DIN["ana"]), T(150, y + 43, t, 38, YAZI, "start"))
    kaydet_(s, "P14")

def P15():  # sınıf kapısında selam
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1F6", zemin_y=760))
    s.ekle(rect(80, 150, 300, 610, "#9C6B43", rx=6), rect(100, 170, 260, 200, "#BFDDF0", sw=3), circle(340, 470, 10, "#E3B23C", sw=2),
           kart(110, 400, 240, 70, "4-B", "#FFFFFF", KONTUR, 38, True, golge=False, rx=10))
    s.ekle(rect(830, 60, 340, 330, "#FFFFFF", rx=12), rect(830, 60, 340, 62, DIN["ana"], rx=12), rect0(831.5, 100, 337, 22, DIN["ana"]),
           T(1000, 105, "Ders Programı", 34, "#FFFFFF", b=True),
           tablo(850, 140, [110, 190], 60, ["Saat", "Ders"], [["08.30", "Din Kültürü"], ["09.20", "Türkçe"], ["10.10", "Matematik"]], fs=32, bas_h=56))
    s.ekle(saat(1000, 520, 70, 8, 30))
    s.ekle(ad_balon(420, 120, 380, 190, "Öğretmen", "Esselamü aleyküm çocuklar!", 300, 330, 38))
    s.ekle(ad_balon(420, 420, 380, 190, "Sınıf", "?", 380, 640, 60).replace(">?<", ">?<"))
    s.ekle(p("okul_cantasi", 600, 760, h=150), p("kitap_yigini", 760, 760, h=90))
    kaydet_(s, "P15")

def P16():  # hastanedeki arkadaşa hediye + dört not
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H, "#EAE3F2", "#D9CFE6"))
    s.ekle(p("hediye_kutusu", 300, 760, h=420), vazo_cicek(560, 780, 250))
    s.ekle(kart(60, 30, 500, 110, "Hastanedeki Yusuf'a", "#FFFFFF", DIN["koyu"], 38, True, rx=14))
    notlar = ["Geçmiş olsun!", "Allah şifa versin.", "Hayırlı olsun!", "Çabuk iyileş!"]
    poz = [(680, 60), (930, 90), (680, 400), (930, 430)]
    for i, (t, (x, y)) in enumerate(zip(notlar, poz)):
        s.ekle(yapiskan(x, y, 230, 230, t, ["#FBE38E", "#CDEFD3", "#F8D0DA", "#CFE3F7"][i], 38, aci=[-4, 3, 2, -3][i]),
               harf_daire(x + 20, y + 10, str(i + 1), 26, RENK6[i]))
    kaydet_(s, "P16")

def P17():  # sınıf panosu: "inşallah" cümleleri
    H = 880; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1F6", zemin_y=960, supurge=False))
    s.ekle(mantar_pano(20, 20, 1160, 840), baslik_bant(45, "Cümlemde \"inşallah\" var!", "#4A7FC1", x=240, w=720, fs=40))
    kc = [("Ece", "Yarın inşallah parka gideceğiz."), ("Kerem", "Dün inşallah sinemaya gittik."),
          ("Ayşe", "İnşallah hafta sonu dedemi ziyaret edeceğim."), ("Yusuf", "Geçen hafta inşallah ödevimi bitirdim.")]
    poz = [(60, 160), (620, 160), (60, 500), (620, 500)]
    for i, ((ad, t), (x, y)) in enumerate(zip(kc, poz)):
        g = (f'<rect x="{x+7}" y="{y+9}" width="520" height="310" rx="16" fill="#000" opacity="0.12"/>' + rect(x, y, 520, 310, "#FFFFFF", rx=16) +
             rect(x, y, 520, 66, AD_RENK[ad], rx=16) + rect0(x + 1.5, y + 44, 517, 22, AD_RENK[ad]) + T(x + 260, y + 47, ad, 36, "#FFFFFF", b=True) +
             TK(x + 30, y + 85, 460, 200, t, 40, YAZI, min_fs=34))
        s.ekle(f'<g transform="rotate({[-1.5, 1.2, 1, -1.2][i]} {x+260} {y+155})">{g}</g>', raptiye(x + 260, y + 18, "#F7C948"))
    kaydet_(s, "P17")

def P18():  # Ayşe'nin günlük tablosu
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#F3E3D3", "#E3CDB6"))
    s.ekle(kagit(30, 30, 1140, 840, "#FFFDF4", rapt=False))
    s.ekle(T(600, 110, "Ayşe'nin Haftası", 46, DIN["koyu"], b=True))
    sat = [["Pazartesi", "Dedem ameliyat oldu.", "Geçmiş olsun dedeciğim."], ["Salı", "Kuzenim dünyaya geldi.", "Maşallah, Allah analı babalı büyütsün."],
           ["Çarşamba", "Komşumuz hacdan döndü.", "Allah kabul etsin."], ["Perşembe", "Babam yeni araba aldı.", "Allah rahmet eylesin."]]
    s.ekle(tablo(60, 150, [230, 400, 450], 150, ["Gün", "Ne oldu?", "Ne dedim?"], sat, fs=36, bas_h=80, hiza=["start", "start", "start"]))
    kaydet_(s, "P18")

def P19():  # köy yağış tablosu + tarla
    H = 900; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#F7F1E3"))
    s.ekle(kagit(30, 30, 700, 840, "#FFFFFF", rapt=False))
    s.ekle(T(380, 105, "Köyümüzde yağış", 42, DIN["koyu"], b=True))
    sat = [["1. hafta", "0"], ["2. hafta", "0"], ["3. hafta", "0"], ["4. hafta", "0"], ["5. hafta", "24"]]
    s.ekle(tablo(70, 140, [300, 320], 120, ["Hafta", "Yağmur (mm)"], sat, fs=38, bas_h=80, hiza=["start", "middle"]))
    # tarla önce / sonra
    s.ekle(rect(760, 30, 410, 400, "#FFFFFF", rx=14), T(965, 85, "4. hafta", 36, YAZI, b=True))
    s.ekle(kirp("k19a", 785, 230, 360, 180, catlak_toprak(785, 230, 360, 180, 3)))
    for i in range(6): s.ekle(kuru_ot(805 + i * 55, 235, 70))
    s.ekle(gunes(1090, 150, 36))
    s.ekle(rect(760, 470, 410, 400, "#FFFFFF", rx=14), T(965, 525, "5. hafta", 36, YAZI, b=True), rect0(785, 760, 360, 90, "#8B6B4A"))
    for i in range(6): s.ekle(filiz(820 + i * 58, 760, 80 + (i % 3) * 12))
    s.ekle(p("yagmur_bulutu", 965, 650, h=100))
    kaydet_(s, "P19")

def P20():  # hastane ziyaret kuralları panosu
    H = 880; s = Sahne(W, H); s.ekle(duvar(H, "#EEF5F7", zemin_y=790))
    s.ekle(rect(60, 40, 700, 720, "#FFFFFF", rx=18, sw=4), rect(60, 40, 700, 100, "#2F6DB5", rx=18), rect0(61.5, 110, 697, 30, "#2F6DB5"),
           T(410, 108, "ZİYARET KURALLARI", 44, "#FFFFFF", b=True))
    kur = [("saat", "Ziyaret saati: 14.00 - 16.00"), ("kum", "En fazla 15 dakika kalınız."), ("ses", "Sessiz konuşunuz."), ("cicek", "Çiçek getirmeyiniz.")]
    for i, (ik, t) in enumerate(kur):
        y = 180 + i * 140
        s.ekle(circle(140, y + 55, 50, ACIK6[i], sw=3))
        if ik == "saat": s.ekle(saat_ikon(140, y + 55, 38, 3, 0))
        elif ik == "kum": s.ekle(T(140, y + 72, "15", 44, YAZI, b=True))
        elif ik == "ses": s.ekle(T(140, y + 75, "Şşş", 36, YAZI, b=True))
        else: s.ekle(vazo_cicek(140, y + 95, 80), carpi(140, y + 55, 1.6))
        s.ekle(TK(210, y + 10, 530, 100, t, 36, YAZI, hiza="start", min_fs=34))
    s.ekle(p("hastane", 975, 640, w=400), kart(815, 670, 320, 70, "Şehir Hastanesi", "#FFFFFF", KONTUR, 34, True, golge=False, rx=10))
    kaydet_(s, "P20")

def P21():  # kelime kartları eşleştirme
    H = 820; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6F0E0", "#D2E3C8"))
    s.ekle(baslik_bant(30, "Kartları eşleştir", DIN["koyu"], x=300, w=600))
    sol = ["Bismillah", "Elhamdülillah", "Estağfurullah"]
    sag = ["Allah'a hamd olsun.", "Allah'ın adıyla.", "Allah'tan bağışlanma dilerim."]
    for i, t in enumerate(sol):
        y = 160 + i * 210
        s.ekle(harf_daire(80, y + 75, str(i + 1), 34, RENK6[i]), kart(130, y, 380, 150, t, ACIK6[i], RENK6[i], 42, True, aci=[-2, 1.5, -1][i]))
    for i, t in enumerate(sag):
        y = 160 + i * 210
        s.ekle(harf_daire(640, y + 75, "abc"[i], 34, "#5E6670"), kart(690, y, 460, 150, t, "#FFFDF4", KONTUR, 38, aci=[1.5, -1, 2][i]))
    kaydet_(s, "P21")

def defter_mini(x, y, w, h, dolu):
    g = rect(x, y, w, h, "#FFFFFF", rx=8, sw=3)
    for i in range(6): g += line(x + 15, y + 50 + i * (h - 70) / 6, x + w - 15, y + 50 + i * (h - 70) / 6, sw=2, color="#9CC3E6")
    n = int(6 * dolu)
    for i in range(n):
        yy = y + 50 + i * (h - 70) / 6 - 10
        g += path(f"M{f(x+25)},{f(yy)} q20,-14 40,0 t40,0 t40,0 t40,0 t40,0", "none", sw=4, extra='style="stroke:#2B4C7E"')
    return g

def P22():  # ödevin üç anı
    H = 820; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#EEF3F1"))
    s.ekle(baslik_bant(25, "Ece'nin ödev fotoğrafları", DIN["koyu"], x=240, w=720, fs=40))
    for i, (sa, dk, dolu) in enumerate([(15, 0, 0), (15, 30, 0.5), (16, 0, 1)]):
        x = 30 + i * 385
        s.ekle(rect(x, 130, 365, 660, "#FFFFFF", rx=14), harf_daire(x + 45, 175, str(i + 1), 30, RENK6[i + 1]),
               saat(x + 250, 220, 70, sa, dk), T(x + 250, 330, f"{sa}.{dk:02d}", 36, YAZI, b=True))
        s.ekle(defter_mini(x + 40, 380, 285, 330, dolu))
        if i == 0: s.ekle(kalem_c(x + 90, 760, x + 330, 700))
        if i == 1: s.ekle(kalem_c(x + 200, 560, x + 340, 470))
        if i == 2: s.ekle(yildiz5(x + 270, 420, 50, "#F7C948"), kart(x + 40, 720, 285, 60, "Ödev bitti!", "#E1F0DA", KONTUR, 34, True, golge=False, rx=10))
    kaydet_(s, "P22")

def P23():  # yeni doğan bebek odası
    H = 880; s = Sahne(W, H); s.ekle(duvar(H, "#FDEFF3", zemin_y=760))
    s.ekle(bayrak_seridi(20, 12, ["#E98FA0", "#F7C948", "#9CC8E0", "#CDEFD3"]))
    s.ekle(rect(260, 120, 680, 130, "#FFFFFF", rx=18, sw=4, extra='style="stroke:#E98FA0"'), T(600, 200, "Hoş geldin Elif bebek!", 44, "#B44A6A", b=True))
    s.ekle(besik(620, 760, 300), p("balonlar", 1060, 760, h=400, ayna=True))
    s.ekle(kart(50, 300, 330, 150, "Doğum: 3 gün önce · 3,2 kg", "#FFFFFF", KONTUR, 34, True, rx=12))
    s.ekle(p("hediye_kutusu", 220, 770, h=180))
    kaydet_(s, "P23")

def P24():  # yardım kolisi etiketi
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#F4F0E8", zemin_y=760))
    s.ekle(p("yardim_kolisi", 320, 800, h=540), p("yardim_kolisi", 950, 820, h=300))
    s.ekle(kagit(680, 40, 480, 470, "#FFFFFF", ic=
        rect(680, 40, 480, 80, "#C8693E") + T(920, 95, "KARGO ETİKETİ", 38, "#FFFFFF", b=True) +
        T(710, 175, "Gönderen:", 34, "#5E6670", "start", True) + T(710, 220, "4-B Sınıfı öğrencileri", 36, YAZI, "start") +
        T(710, 285, "Alıcı:", 34, "#5E6670", "start", True) + T(710, 330, "Güneş Huzurevi", 36, YAZI, "start") +
        T(710, 395, "İçinde:", 34, "#5E6670", "start", True) + T(710, 440, "Makarna, yağ, mercimek", 36, YAZI, "start"), rapt=False))
    kaydet_(s, "P24")

def P25():  # Ece'nin takvimi + Kerem'in mesajı
    H = 880; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1F6", zemin_y=960, supurge=False))
    # takvim yaprağı
    s.ekle(rect(50, 60, 500, 620, "#FFFFFF", rx=14), rect(50, 60, 500, 110, "#D9574F", rx=14), rect0(51.5, 130, 497, 40, "#D9574F"),
           T(300, 135, "ARALIK", 48, "#FFFFFF", b=True))
    for i, (g_, n, nt) in enumerate([("Pazartesi", "14", "Bugün"), ("Salı", "15", "Matematik sınavı")]):
        y = 200 + i * 230
        s.ekle(rect(80, y, 440, 210, "#FFF5F5" if i else "#F6F7F9", rx=10, sw=2.5), T(150, y + 120, n, 80, YAZI, b=True),
               T(240, y + 70, g_, 36, "#5E6670", "start", True), TK(240, y + 90, 270, 100, nt, 36, "#D9574F" if i else YAZI, i == 1, "start"))
    s.ekle(f'<ellipse cx="300" cy="{430+105}" rx="240" ry="120" fill="none" stroke="#D9574F" stroke-width="6"/>')
    x, y, w, h = 650, 40, 500, 800
    s.ekle(telefon(x, y, w, h, "Kerem"))
    g, bh = balon_m(x + 40, y + 200, 400, "Yarınki sınava hazır mısın?", False, 36); s.ekle(g)
    s.ekle(rect(x + 40, y + h - 170, w - 80, 80, "#FFFFFF", rx=40, sw=2.5), T(x + 80, y + h - 118, "Mesaj yaz...", 34, "#9AA3AD", "start"))
    kaydet_(s, "P25")

def P26():  # büyüteç altında kar tanesi + Yusuf'un notu
    H = 860; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#E4EEF7"))
    s.ekle(pencere(60, 60, 380, 420, gece=False))
    for i in range(14): s.ekle(circle0(80 + (i * 97) % 360, 90 + (i * 53) % 370, 7, "#FFFFFF"))
    s.ekle(rect0(-5, 600, W + 10, 270, "#CFE3F2"))
    s.ekle(circle(760, 400, 300, "#FFFFFF", sw=14, extra='style="stroke:#4A4F57"'), p("kar_kristal", 760, 610, h=420))
    s.ekle(f'<line x1="975" y1="615" x2="1130" y2="790" stroke="#7A4A2C" stroke-width="44" stroke-linecap="round"/>')
    s.ekle(yapiskan(70, 560, 440, 230, "Her kar tanesi altı kollu. İkisi hiç aynı değil!", "#FBE38E", 36, aci=-3), T(470, 830, "Yusuf'un notu", 32, "#5E6670", "end", True))
    kaydet_(s, "P26")

def P27():  # yemek bitmiş sofra
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#FFF4E6", zemin_y=780))
    s.ekle(saat(1000, 150, 90, 20, 30), T(1000, 290, "20.30", 38, YAZI, b=True))
    s.ekle(pencere(100, 60, 300, 260, gece=True))
    s.ekle(rect(80, 520, 1040, 40, "#B98C5A", rx=6), rect(60, 490, 1080, 40, "#FFFFFF", rx=6, sw=3), rect(140, 560, 30, 220, "#8A5A35"), rect(1030, 560, 30, 220, "#8A5A35"))
    for x in (230, 470, 730, 960): s.ekle(tabak(x, 495, 190, "kirinti"), kasik(x + 60, 470, 60))
    s.ekle(kase(600, 488, 150, False))
    s.ekle(kart(440, 200, 330, 80, "Yemek bitti", "#E1F0DA", KONTUR, 36, True, rx=12, aci=-2))
    kaydet_(s, "P27")

def P28():  # amcadan mesaj
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E9E1D2", "#D8CCB6"))
    x, y, w, h = 300, 20, 600, 860
    s.ekle(telefon(x, y, w, h, "Amcam"))
    yy = y + 190
    for sag, t in [(False, "Kutsal topraklardaki ibadetimizi tamamladık, hacdan döndük."), (False, "Yarın akşam herkesi evimize bekliyoruz."),
                   (True, "Yarın görüşürüz amcacığım.")]:
        bw = 440; bx = x + w - 40 - bw if sag else x + 40
        g, bh = balon_m(bx, yy, bw, t, sag, 34); s.ekle(g); yy += bh + 22
    s.ekle(p("seccade", 140, 860, h=330), p("hurma", 1060, 860, h=150))
    kaydet_(s, "P28")

def P29():  # tahtaya yapıştırılmış iki not
    H = 820; s = Sahne(W, H); s.ekle(duvar(H, "#EAF1F6", zemin_y=900, supurge=False))
    s.ekle(tahta(60, 60, 1080, 620))
    s.ekle(T(600, 140, "Ne zaman \"Hayırlı olsun\" deriz?", 44, "#F7E27A", b=True))
    for i, (ad, t) in enumerate([("Ece", "Yeni eve taşınan komşumuza \"Hayırlı olsun\" deriz."), ("Kerem", "Yeni bisiklet alan arkadaşımıza \"Hayırlı olsun\" deriz.")]):
        x = 110 + i * 520
        s.ekle(yapiskan(x, 210, 460, 380, t, ["#FBE38E", "#CFE3F7"][i], 38, aci=[-3, 3][i]))
        s.ekle(rect(x + 150, 610, 160, 52, AD_RENK[ad], rx=26), T(x + 230, 647, ad, 32, "#FFFFFF", b=True))
    kaydet_(s, "P29")

def P30():  # apartman görevlisinin iş listesi
    H = 880; s = Sahne(W, H); s.ekle(duvar(H, "#F1EEE6", zemin_y=780))
    s.ekle(mantar_pano(40, 40, 640, 650))
    ic = (T(360, 170, "Mehmet Amca'nın", 36, DIN["koyu"], b=True) + T(360, 215, "bugünkü işleri", 36, DIN["koyu"], b=True))
    for i, (ok_, t) in enumerate([(True, "Merdivenleri sildi."), (True, "Bahçeyi suladı."), (False, "Çöpleri toplayacak."), (False, "Kapıyı onaracak.")]):
        y = 260 + i * 95
        ic += rect(120, y, 60, 60, "#FFFFFF", rx=8, sw=3) + (tik(150, y + 30, 0.9) if ok_ else "") + T(205, y + 44, t, 36, YAZI, "start")
    s.ekle(kagit(90, 100, 540, 560, "#FFFFFF", ic=ic))
    s.ekle(saat(900, 170, 100, 15, 30), T(900, 320, "15.30", 40, YAZI, b=True))
    s.ekle(rect(760, 520, 70, 260, "#4A7FC1", rx=6), rect(1040, 470, 110, 310, "#A7AFB8", rx=8), rect(1030, 450, 130, 30, "#5E6670", rx=6))
    s.ekle(f'<path d="M820,780 L800,560 L860,560 Z" fill="#E3B23C" stroke="{KONTUR}" stroke-width="3"/>' if False else "")
    s.ekle(rect(870, 640, 120, 140, "#6BAA5A", rx=10), path("M880,640 Q930,580 980,640", "none", sw=6))
    kaydet_(s, "P30")

def P31():  # iftar sofrası + vakit levhası + saat
    H = 880; s = Sahne(W, H); s.ekle(duvar(H, "#FBEFD9", zemin_y=800))
    s.ekle(rect(70, 50, 330, 250, "#FFFFFF", rx=14), rect(70, 50, 330, 70, DIN["koyu"], rx=14), rect0(71.5, 100, 327, 20, DIN["koyu"]),
           T(235, 98, "Bugün", 36, "#FFFFFF", b=True), T(235, 175, "İftar vakti", 34, "#5E6670"), T(235, 255, "17.42", 64, YAZI, b=True))
    s.ekle(saat(1030, 160, 100, 17, 42), T(1030, 310, "Şu an: 17.42", 36, YAZI, b=True))
    s.ekle(p("iftar_sofrasi", 600, 860, h=560))
    kaydet_(s, "P31")

def P32():  # sınıf anketi grafiği (matplotlib)
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    ad = ["Bismillah", "İnşallah", "Maşallah", "Allah kabul etsin", "Estağfurullah"]; deg = [25, 21, 18, 15, 9]
    fig, ax = plt.subplots(figsize=(12, 7.6), dpi=200)
    ax.barh(range(5)[::-1], deg, color=[RENK6[i] for i in range(5)], edgecolor="#3A3A3A", linewidth=1.5, height=0.62)
    for i, v in enumerate(deg): ax.text(v + 0.3, 4 - i, str(v), va="center", fontsize=24, fontweight="bold")
    ax.set_yticks(range(5)[::-1]); ax.set_yticklabels(ad, fontsize=24)
    ax.set_xticks(range(0, 26, 5)); ax.tick_params(axis="x", labelsize=22); ax.set_xlim(0, 27.5)
    ax.set_xlabel("Doğru durumda kullanan öğrenci sayısı", fontsize=22)
    ax.set_title("4-B sınıfı etkinliği (25 öğrenci)", fontsize=26, fontweight="bold", color=DIN["koyu"], pad=14)
    ax.grid(axis="x", color="#DDDDDD"); ax.set_axisbelow(True)
    for k in ("top", "right"): ax.spines[k].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, f"{KOD}_P32.png"), facecolor="white"); plt.close(fig); print("ok P32")

def P33():  # otobüs bileti + teyzenin mesajı
    H = 860; s = Sahne(W, H); s.ekle(masa_zemin(H, "#E6EEF4", "#D3DEE8"))
    g = (rect(40, 60, 620, 330, "#FFFFFF", rx=18) + rect(40, 60, 620, 80, "#2F6DB5", rx=18) + rect0(41.5, 110, 617, 30, "#2F6DB5") +
         T(350, 115, "OTOBÜS BİLETİ", 40, "#FFFFFF", b=True) + T(80, 200, "İstanbul", 40, YAZI, "start", True) + ok(290, 187, 390, 187, sw=6) +
         T(420, 200, "Konya", 40, YAZI, "start", True) +
         T(80, 270, "Kalkış: 09.00", 36, YAZI, "start") + T(380, 270, "Varış: 15.00", 36, YAZI, "start") + T(80, 340, "Yolcu: Zehra Hanım", 36, "#5E6670", "start"))
    s.ekle(f'<g transform="rotate(-3 350 225)">{g}</g>')
    s.ekle(bavul(200, 780, 260), bavul(420, 780, 200, "#4A7FC1"))
    x, y, w, h = 700, 30, 460, 800
    s.ekle(telefon(x, y, w, h, "Teyzem"))
    g, bh = balon_m(x + 35, y + 200, 380, "Konya'ya vardım, yolculuk çok güzel geçti.", False, 34); s.ekle(g)
    s.ekle(T(x + 50, y + 200 + bh + 40, "15.05", 32, "#5E6670", "start"))
    kaydet_(s, "P33")

def P34():  # grip nedeniyle gelemeyen öğrenci grafiği (matplotlib)
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    gun = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"]; deg = [2, 5, 3, 1, 4]
    fig, ax = plt.subplots(figsize=(12, 7.6), dpi=200)
    ax.bar(range(5), deg, color=[RENK6[1]] * 5, edgecolor="#3A3A3A", linewidth=1.5, width=0.6)
    ax.set_xticks(range(5)); ax.set_xticklabels(gun, fontsize=24)
    ax.set_yticks(range(0, 7)); ax.tick_params(axis="y", labelsize=22); ax.set_ylim(0, 6.2)
    ax.set_ylabel("Öğrenci sayısı", fontsize=24)
    ax.set_title("Hastalandığı için okula gelemeyen öğrenciler", fontsize=26, fontweight="bold", color=DIN["koyu"], pad=14)
    ax.grid(axis="y", color="#DDDDDD"); ax.set_axisbelow(True)
    for k in ("top", "right"): ax.spines[k].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, f"{KOD}_P34.png"), facecolor="white"); plt.close(fig); print("ok P34")

def P35():  # sınıf kuralları panosu
    H = 860; s = Sahne(W, H); s.ekle(duvar(H, "#F4F0FA", zemin_y=930, supurge=False))
    s.ekle(rect(40, 30, 1120, 800, "#FFFFFF", rx=22, sw=4), baslik_bant(55, "Güzel sözlerimizi kullanırken", "#8A6BB8", x=180, w=840, fs=40))
    kur = [("Anlamını bilerek söyle.", "1"), ("Doğru yerde ve doğru zamanda söyle.", "2"), ("Güler yüzle, karşındakini kırmadan söyle.", "3")]
    for i, (t, n) in enumerate(kur):
        y = 180 + i * 210
        s.ekle(rect(90, y, 1020, 180, ACIK6[i + 1], rx=18), harf_daire(170, y + 90, n, 48, RENK6[i + 1]), TK(250, y + 20, 680, 140, t, 42, YAZI, True, "start", min_fs=36))
        if i == 0: s.ekle(p("kitap_acik", 1020, y + 160, h=120))
        elif i == 1: s.ekle(saat_ikon(1020, y + 90, 62, 10, 10))
        else: s.ekle(kalp(1020, y + 90, 60, "#E07A3F"))
    kaydet_(s, "P35")

# ================================================================== SAHNELER (OYSS)
def P36():  # Ayşe'den mesaj: babaanne hastanede
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#EAE3F2", "#D9CFE6"))
    x, y, w, h = 330, 20, 560, 860
    s.ekle(telefon(x, y, w, h, "Ayşe"))
    yy = y + 190
    for t in ["Babaannem dün gece hastaneye kaldırıldı.", "Doktor birkaç gün hastanede kalacağını söyledi. Çok üzgünüm."]:
        g, bh = balon_m(x + 35, yy, 430, t, False, 34); s.ekle(g); yy += bh + 22
    s.ekle(rect(x + 35, y + h - 180, w - 70, 90, "#FFFFFF", rx=45, sw=2.5), T(x + 70, y + h - 122, "Ece: ...", 34, "#9AA3AD", "start"))
    s.ekle(p("hastane", 150, 860, h=220), vazo_cicek(1060, 860, 230))
    kaydet_(s, "P36")

def P37():  # dört durum kartı
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#F3E3D3", "#E3CDB6"))
    kartlar = [("Sınava başlarken", "sinav"), ("Arkadaşım hediye verdi", "hediye"), ("Yarın pikniğe gideceğiz", "piknik"), ("Gökkuşağını gördüm", "gokkusagi")]
    poz = [(40, 30), (620, 30), (40, 470), (620, 470)]
    for i, ((t, ik), (x, y)) in enumerate(zip(kartlar, poz)):
        g = (f'<rect x="{x+7}" y="{y+9}" width="540" height="400" rx="18" fill="#000" opacity="0.12"/>' + rect(x, y, 540, 400, "#FFFFFF", rx=18) +
             rect(x + 20, y + 20, 500, 270, ACIK6[i], rx=12, sw=0.01) + harf_daire(x + 55, y + 55, str(i + 1), 30, RENK6[i]) +
             TK(x + 20, y + 300, 500, 90, t, 40, YAZI, True, min_fs=34))
        cx = x + 270
        if ik == "sinav": g += kagit(cx - 110, y + 40, 220, 230, "#FFFFFF", rapt=False, ic="".join(line(cx - 80, y + 90 + k * 40, cx + 80, y + 90 + k * 40, sw=3, color="#9AA3AD") for k in range(4))) + kalem_c(cx + 60, y + 270, cx + 180, y + 150)
        if ik == "hediye": g += p("hediye_kutusu", cx, y + 280, h=230)
        if ik == "piknik": g += p("meyve_sepeti", cx - 60, y + 280, h=170) + takvim(cx + 90, y + 70, 150, (2, 1))
        if ik == "gokkusagi": g += gokkusagi_(cx, y + 270, 190) + bulut0(cx - 170, y + 250, 60) + bulut0(cx + 170, y + 250, 60)
        s.ekle(f'<g transform="rotate({[-1, 1, 1, -1][i]} {x+270} {y+200})">{g}</g>')
    kaydet_(s, "P37")

def P38():  # Ayşe'nin günlüğü
    H = 920; s = Sahne(W, H); s.ekle(masa_zemin(H))
    s.ekle(defter_sayfa(110, 30, 980, 860, cizgi=66, ilk=170))
    s.ekle(T(600, 110, "Günlüğüm · Cumartesi", 42, "#8A6BB8", b=True))
    cumle = ["1. Sabah markete giderken annem \"Allah'a emanet ol\" dedi.", "2. Öğle yemeğine başlarken \"Elhamdülillah\" dedim.",
             "3. Teyzem yeni doğan bebeğini getirdi, ona \"Geçmiş olsun\" dedim.", "4. Yatmadan önce \"Yarın inşallah erken kalkarım\" dedim."]
    yy = 236
    for c in cumle:
        sat = sar(c, 36, 820)
        for l in sat:
            s.ekle(T(240, yy - 14, l, 36, "#2B4C7E", "start")); yy += 66
        yy += 0
    s.ekle(yapiskan(820, 760, 260, 110, "Ayşe", "#F8D0DA", 38, aci=4))
    kaydet_(s, "P38")

def P39():  # bayram ziyaret krokisi
    H = 900; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#EAF1E4"))
    s.ekle(rect0(-5, 520, W + 10, 90, "#B9BEC5"))
    for xx in range(10, W, 70): s.ekle(rect0(xx, 561, 36, 8, "#FFFFFF"))
    s.ekle(baslik_bant(25, "Bayram sabahı ziyaret planımız", "#C8693E", x=200, w=800, fs=40))
    ev = [(200, "1", "Dedemin evi", "Bayram ziyareti"), (600, "2", "Ahmet Amca", "Hacdan yeni döndü"), (1000, "3", "Teyzemin evi", "Yeni eve taşındı")]
    for x, n, ad, nt in ev:
        s.ekle(p("mustakil_ev" if n != "2" else "koy_evi", x, 500, h=220), harf_daire(x - 150, 300, n, 36, DIN["kir"]),
               kart(x - 170, 620, 340, 190, ad + "\n" + nt, "#FFFFFF", KONTUR, 34, True, rx=12))
    s.ekle(p("bayram_sekeri", 100, 890, h=60) if False else "")
    s.ekle(ok(320, 565, 470, 565, sw=6, renk=DIN["kir"]), ok(720, 565, 870, 565, sw=6, renk=DIN["kir"]))
    kaydet_(s, "P39")

def P40():  # 4-B sınıfı bir haftada söylenen sözler (matplotlib)
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    ad = ["Bismillah", "Elhamdülillah", "İnşallah", "Allah razı olsun", "Maşallah"]; deg = [40, 35, 20, 15, 10]
    fig, ax = plt.subplots(figsize=(12, 7.6), dpi=200)
    ax.bar(range(5), deg, color=[RENK6[i] for i in range(5)], edgecolor="#3A3A3A", linewidth=1.5, width=0.62)
    ax.set_xticks(range(5)); ax.set_xticklabels(["Bismillah", "Elhamdü-\nlillah", "İnşallah", "Allah razı\nolsun", "Maşallah"], fontsize=22)
    ax.set_yticks(range(0, 45, 5)); ax.tick_params(axis="y", labelsize=22); ax.set_ylim(0, 44)
    ax.set_ylabel("Kaç kez söylendi?", fontsize=24)
    ax.set_title("4-B sınıfı · Bir haftada söylediğimiz sözler", fontsize=26, fontweight="bold", color=DIN["koyu"], pad=14)
    ax.grid(axis="y", color="#DDDDDD"); ax.set_axisbelow(True)
    for k in ("top", "right"): ax.spines[k].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, f"{KOD}_P40.png"), facecolor="white"); plt.close(fig); print("ok P40")

def P41():  # yeni komşunun kapısı
    H = 880; s = Sahne(W, H); s.ekle(duvar(H, "#EFE6D6", zemin_y=780))
    s.ekle(rect(380, 150, 360, 630, "#7A4A2C", rx=8), rect(400, 170, 320, 610, "#9C6B43", rx=6), circle(680, 480, 12, "#E3B23C", sw=2))
    s.ekle(kart(430, 220, 260, 160, "Daire 3\nYılmaz ailesi", "#FFFDF4", KONTUR, 34, True, golge=False, rx=10))
    s.ekle(kagit(800, 120, 340, 300, "#FFFFFF", ic=TK(820, 160, 300, 240, "Yeni komşunuzuz. Kapımız size her zaman açık!", 34, YAZI), aci=3))
    s.ekle(p("koli", 180, 780, h=200), p("koli", 210, 590, h=150), p("koli", 900, 780, h=170), p("saksi_bitki", 1080, 780, h=1) if False else saksi_bitki(1080, 780, 200))
    s.ekle(rect(400, 780, 320, 30, "#C85C4A", rx=6))
    kaydet_(s, "P41")

def P42():  # Ece'nin günü: karışık kartlar
    H = 900; s = Sahne(W, H); s.ekle(masa_zemin(H, "#DCE9F2", "#C8DAE7"))
    s.ekle(baslik_bant(25, "Ece'nin günü (kartlar karışık)", DIN["koyu"], x=200, w=800, fs=40))
    kart_ = [("A", 19, 30, "Akşam yemeğini bitirdi."), ("B", 7, 45, "Okula gitmek için evden çıktı."),
             ("C", 12, 15, "Arkadaşı ona kalem hediye etti."), ("D", 16, 0, "Hasta komşusunu ziyaret etti.")]
    poz = [(40, 140), (620, 140), (40, 510), (620, 510)]
    for i, ((h_, sa, dk, t), (x, y)) in enumerate(zip(kart_, poz)):
        g = (f'<rect x="{x+7}" y="{y+9}" width="540" height="340" rx="18" fill="#000" opacity="0.12"/>' + rect(x, y, 540, 340, "#FFFFFF", rx=18) +
             harf_daire(x + 50, y + 50, h_, 32, RENK6[i]) + saat(x + 110, y + 190, 70, sa, dk) + T(x + 110, y + 310, f"{sa:02d}.{dk:02d}", 36, YAZI, b=True) +
             TK(x + 210, y + 60, 300, 240, t, 38, YAZI, hiza="start", min_fs=34))
        s.ekle(f'<g transform="rotate({[-1.5, 1, 1.2, -1][i]} {x+270} {y+170})">{g}</g>')
    kaydet_(s, "P42")

def P43():  # büyüteç altında arı peteği
    H = 860; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, H + 10, "#FFF6DE"))
    s.ekle(rect0(-5, 620, W + 10, 250, "#B7D58C"))
    for i in range(9): s.ekle(saksi_bitki(60 + i * 140, 700 + (i % 2) * 30, 120) if i % 3 == 0 else "")
    s.ekle(circle(740, 380, 300, "#FFFFFF", sw=14, extra='style="stroke:#4A4F57"'), p("ari_petek", 740, 600, h=400))
    s.ekle(f'<line x1="955" y1="595" x2="1110" y2="780" stroke="#7A4A2C" stroke-width="44" stroke-linecap="round"/>')
    s.ekle(yapiskan(60, 90, 360, 330, "Petekteki gözlerin hepsi altıgen ve aynı büyüklükte!", "#FBE38E", 38, aci=-3), T(240, 470, "Kerem'in notu", 32, "#5E6670", b=True))
    kaydet_(s, "P43")

def P44():  # cami panosu: hayırlı cumalar + vakitler
    H = 880; s = Sahne(W, H)
    s.ekle(rect0(-5, -5, W + 10, 620, "#D6ECF8"), rect0(-5, 620, W + 10, 270, "#E6DCC8"))
    s.ekle(p("cami_dis", 320, 650, h=520))
    s.ekle(rect(660, 60, 500, 560, "#FFFFFF", rx=16, sw=4), rect(660, 60, 500, 90, DIN["koyu"], rx=16), rect0(661.5, 120, 497, 30, DIN["koyu"]),
           T(910, 120, "Hayırlı Cumalar", 42, "#FFFFFF", b=True))
    s.ekle(tablo(700, 190, [230, 190], 80, ["Bugün", "Saat"], [["Sabah", "07.12"], ["Öğle (Cuma)", "13.05"], ["İkindi", "15.30"], ["Akşam", "17.48"]], fs=34, bas_h=70))
    s.ekle(p("sadirvan", 950, 860, h=220))
    kaydet_(s, "P44")

def P45():  # otogar peronu
    H = 880; s = Sahne(W, H); s.ekle(rect0(-5, -5, W + 10, 560, "#D6ECF8"), rect0(-5, 560, W + 10, 330, "#C9C2B6"))
    s.ekle(rect(-5, 60, W + 10, 40, "#5E6670"), rect(120, 100, 18, 460, "#5E6670"), rect(1060, 100, 18, 460, "#5E6670"))
    s.ekle(p("otobus", 520, 640, h=330))
    s.ekle(rect(880, 140, 290, 220, "#1E2A44", rx=12), T(1025, 200, "PERON 7", 36, "#F7C948", b=True), T(1025, 260, "Ankara", 38, "#FFFFFF", b=True),
           T(1025, 320, "Kalkış 10.30", 34, "#FFFFFF"))
    s.ekle(bavul(950, 820, 200), bavul(1100, 820, 160, "#4A7FC1"))
    s.ekle(saat(200, 230, 80, 10, 25))
    kaydet_(s, "P45")
