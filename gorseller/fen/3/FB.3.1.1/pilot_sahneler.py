"""FB.3.1.1 pilot-tarzı görseller (19.12.2026) — kütüphane parçaları + kodla yazılan etiket, tablo, balon, çizelge.
Çalıştır:  python3 -I pilot_sahneler.py [P01 P02 ...]   Çıktı: bu klasöre FB.3.1.1_Pxx.png (+ .svg)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fen3_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "FB.3.1.1"
def K(s, p): kaydet(s, OUT, f"{KOD}_{p}")

def bitki(x, y, solgun_=False, h=260):
    """Kodla saksı bitkisi: (x,y) saksı tabanı ortası."""
    yap = "#D9C45A" if solgun_ else "#4E9A47"; gov = "#B9A64A" if solgun_ else "#3F7F3A"
    o = poly([(x - 70, y - 120), (x + 70, y - 120), (x + 52, y), (x - 52, y)], "#C8693A", sw=3) + rect(x - 80, y - 140, 160, 26, "#B35A2E", rx=6, sw=3)
    if solgun_:
        o += path(f"M{x},{y-140} C{x},{y-h*0.7} {x+40},{y-h*0.85} {x+90},{y-h*0.6}", "none", sw=9, extra=f'style="stroke:{gov}"')
        for (a, b, r) in [(x + 20, y - h * 0.62, 25), (x + 60, y - h * 0.72, -20), (x + 95, y - h * 0.55, 40)]:
            o += f'<ellipse cx="{a}" cy="{b}" rx="38" ry="16" transform="rotate({r} {a} {b})" fill="{yap}" stroke="#3A3A3A" stroke-width="3"/>'
    else:
        o += line(x, y - 140, x, y - h, sw=9, color=gov)
        for i, (dx, dy, r) in enumerate([(-45, .55, -30), (45, .65, 30), (-45, .8, -30), (45, .9, 30), (0, 1.02, 0)]):
            a, b = x + dx, y - h * dy
            o += f'<ellipse cx="{a}" cy="{b}" rx="42" ry="20" transform="rotate({r} {a} {b})" fill="{yap}" stroke="#3A3A3A" stroke-width="3"/>'
    return o
def bardak(x, y, w=150, h=200, su=0.75, renk="#BFE1F5", buz=False, tuz=0):
    o = f'<rect x="{x-w/2+6}" y="{y-h*su}" width="{w-12}" height="{h*su-4}" fill="{renk}"/>'
    if buz: o += rect(x - 28, y - h * su - 22, 56, 50, "#EAF7FF", rx=8, sw=3)
    for i in range(tuz): o += ellipse(x - 30 + i * 30, y - 14, 16, 8, "#FFFFFF", sw=2)
    o += f'<path d="M{x-w/2},{y-h} L{x-w/2+10},{y} L{x+w/2-10},{y} L{x+w/2},{y-h}" fill="#DDEFF7" fill-opacity="0.25" stroke="#3A3A3A" stroke-width="4"/>'
    return o
def kasik(x, y): return ellipse(x, y, 26, 16, "#C9D3DD", sw=3) + rect(x + 22, y - 6, 110, 12, "#C9D3DD", rx=6, sw=3)
def gulen(x, y, r=26, renk="#F7C948"):
    return circle(x, y, r, renk, sw=3) + circle(x - r * .35, y - r * .2, r * .1, "#3A3A3A", sw=0) + circle(x + r * .35, y - r * .2, r * .1, "#3A3A3A", sw=0) + path(f"M{x-r*.45},{y+r*.2} Q{x},{y+r*.65} {x+r*.45},{y+r*.2}", "none", sw=3)

def P01():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_okul_bahce", W, H, 0.5)
    s.ekle(ellipse(430, 900, 210, 46, "#B8874F", sw=3), ellipse(430, 880, 70, 30, "#9C6E3D", sw=3))
    for i, (x, y) in enumerate([(300, 905), (380, 930), (520, 920), (580, 895)]): s.ekle(pr("karinca", x, y, h=46, ayna=i % 2 == 0))
    s.ekle(kisi("ece_yan_egilmis", 180, 990, 520))
    s.ekle(pr("buyutec", 330, 900, h=150, ayna=True))
    d, _ = defter(820, 120, 740, ["Pazartesi, güneşli: 12", "Salı, güneşli: 15", "Çarşamba, yağmurlu: 4"], boy=46, baslik="Karınca Sayım Defterim")
    s.ekle(d); K(s, "P01")

def P02():
    W, H = 1600, 1050; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.6)
    s.ekle(rect(400, 40, 1170, 960, "#C99A62", rx=16, sw=4), rect(425, 65, 1120, 910, "#E9C994", rx=10, sw=2))
    s.ekle(etiket(985, 125, "Bilgiye Ulaşma Yolları", 50, dolgu="#FFF3C4"))
    kartlar = [("Gözlem", lambda x, y: pr("buyutec", x, y, h=210)), ("Deney", lambda x, y: pr("beherglas", x - 70, y, h=180) + pr("erlenmayer", x + 80, y, h=200)),
               ("Kitap okuma", lambda x, y: pr("kitap_acik", x, y, w=300)), ("Uzmana sorma", lambda x, y: pr("doktor_yan_gosteren", x, y + 10, h=250))]
    for i, (ad, ciz) in enumerate(kartlar):
        cx = 715 + (i % 2) * 545; cy = 200 + (i // 2) * 390
        s.ekle(rect(cx - 250, cy, 500, 360, "#FFFFFF", rx=14, sw=3), circle(cx, cy + 6, 12, "#D9574F", sw=2))
        s.ekle(ciz(cx, cy + 265), numara(cx - 205, cy + 50, i + 1), yazi(cx, cy + 325, ad, 46, kalin=True))
    s.ekle(kisi("ogrt_k_yan_gosteren", 210, 1040, 800))
    K(s, "P02")

def panel(s, x, y, w, h, harf, alt_yazi, bg=None, op=0.55):
    if bg: arka(s, bg, w, h, x, y); solgun(s, x, y, w, h, op)
    else: s.ekle(rect(x, y, w, h, "#F6F9FC", rx=16, sw=0))
    s.ekle(rect(x, y + h - 90, w, 90, "#FFFFFF", sw=0, extra='opacity="0.92"'), yazi(x + w / 2, y + h - 30, alt_yazi, 46, kalin=True, renk="#24324A"))
    s.ekle(cerceve(x, y, w, h), circle(x + 50, y + 50, 36, "#F7C948", sw=3), yazi(x + 50, y + 67, harf, 48, kalin=True))

def P03():
    W, H = 1600, 1100; s = Sahne(W, H)
    pw, ph = 770, 530
    pos = [(20, 20), (810, 20), (20, 550), (810, 550)]
    # A deney, B paylaşma, C merak, D kitap
    x, y = pos[0]; panel(s, x, y, pw, ph, "A", "İki saksıyla deney yaptı.", "ap_sinif", 0.7)
    s.ekle(rect(x + 300, y + 330, 440, 18, "#E3C79B", sw=3), bitki(x + 420, y + 330, False, 230), bitki(x + 620, y + 330, True, 230), kisi("kerem_yan_duz", x + 160, y + ph - 90, 360))
    x, y = pos[1]; panel(s, x, y, pw, ph, "B", "Sonucu sınıfa anlattı.", "ap_sinif", 0.55)
    s.ekle(kisi("kerem_on_gosteren", x + 230, y + ph - 90, 380), kisi("ayse_yan_oturan", x + 470, y + ph - 90, 260, ayna=True), kisi("yusuf_yan_oturan" if "yusuf_yan_oturan" in D else "ece_yan_oturan", x + 650, y + ph - 90, 260, ayna=True))
    x, y = pos[2]; panel(s, x, y, pw, ph, "C", "Bitkim neden soldu?", "ap_salon", 0.6)
    s.ekle(rect(x + 380, y + 350, 300, 18, "#E3C79B", sw=3), bitki(x + 530, y + 350, True, 230), kisi("kerem_yan_duz", x + 220, y + ph - 90, 380))
    x, y = pos[3]; panel(s, x, y, pw, ph, "D", "Kitaptan araştırdı.", "ap_kutuphane", 0.55)
    s.ekle(kisi("kerem_yan_oturan", x + 300, y + ph - 90, 330), rect(x + 400, y + 300, 300, 18, "#E3C79B", sw=3), pr("kitap_acik", x + 550, y + 302, w=230))
    K(s, "P03")

def P04():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_okul_bahce", W, H, 0.72)
    s.ekle(etiket(560, 70, "Ece'nin Hava Çizelgesi", 50, dolgu="#FFF3C4"))
    ikon = {"g": lambda x, y: gunes_s(x, y, 26), "b": lambda x, y: bulut_s(x, y + 6, 24), "y": lambda x, y: yagmur_s(x, y - 6, 24)}
    rows = [("Pazartesi", "g", "20 °C"), ("Salı", "b", "17 °C"), ("Çarşamba", "y", "14 °C"), ("Perşembe", "y", "13 °C"), ("Cuma", "g", "19 °C")]
    s.ekle(tablo(60, 130, [400, 280, 320], 140, ["Gün", "Hava", "Sıcaklık"], [(a, ikon[b], c) for a, b, c in rows], boy=48))
    s.ekle(pr("termometre_dis" if "termometre_dis" in D else "termometre", 1260, 520, h=300))
    s.ekle(kisi("ece_yan_yukari" if "ece_yan_yukari" in D else "ece_yan_duz", 1400, 990, 560, ayna=True))
    K(s, "P04")

def P05():
    W, H = 1600, 1100; s = Sahne(W, H); zemin(s, "ap_salon", W, H, 0.6)
    tx, ty, tw, th = 40, 30, 1160, 1040
    s.ekle(rect(tx, ty, tw, th, "#2E3440", rx=50, sw=4), rect(tx + 40, ty + 40, tw - 80, th - 80, "#FFFFFF", rx=16, sw=2))
    s.ekle(rect(tx + 70, ty + 70, tw - 140, 90, "#EEF2F6", rx=45, sw=2.5), circle(tx + 125, ty + 112, 20, "none", sw=5), line(tx + 139, ty + 126, tx + 155, ty + 142, sw=6),
           yazi(tx + 175, ty + 132, "kediler kaç yıl yaşar", 46, "start", renk="#555"))
    sonuc = [("Çocuk Bilim Dergisi", ["Veteriner hekim yazdı:", "Kediler 12-18 yıl yaşar."], "#2F6DB3"),
             ("Adı yok · forum", ["Biri yazdı:", "Kediler 50 yıl yaşar!"], "#8A8F96"),
             ("Hayvanat Bahçesi", ["Hayvan bakıcıları yazdı:", "Kediler 15 yıl yaşar."], "#15936B")]
    y = ty + 200
    for i, (bas, sat, renk) in enumerate(sonuc):
        s.ekle(rect(tx + 70, y, tw - 140, 250, "#F8FAFC", rx=14, sw=2.5), numara(tx + 125, y + 60, i + 1))
        s.ekle(yazi(tx + 180, y + 76, bas, 50, "start", True, renk))
        for j, t in enumerate(sat): s.ekle(yazi(tx + 110, y + 150 + j * 62, t, 46, "start"))
        y += 270
    s.ekle(kisi("ayse_yan_oturan", 1400, 1090, 520, ayna=True))
    K(s, "P05")

def P06():
    W, H = 1600, 1100; s = Sahne(W, H)
    # panel 1: güneşli pencere
    s.ekle(rect(20, 20, 770, 600, "#FFF7E0", rx=16, sw=0))
    s.ekle(rect(150, 70, 500, 330, "#CDE8F7", sw=5), line(400, 70, 400, 400, sw=5), line(150, 235, 650, 235, sw=5), gunes_s(270, 150, 50))
    s.ekle(rect(60, 450, 680, 26, "#E3C79B", sw=3), bitki(400, 450, False, 300), cerceve(20, 20, 770, 600))
    s.ekle(etiket(405, 560, "1. saksı: pencere önü", 46))
    # panel 2: karanlık dolap
    s.ekle(rect(810, 20, 770, 600, "#EDEAE6", rx=16, sw=0))
    s.ekle(rect(900, 50, 600, 480, "#5B4636", rx=10, sw=4), rect(920, 70, 560, 440, "#2E2620", sw=0), poly([(1500, 50), (1570, 80), (1570, 510), (1500, 530)], "#7A5E48", sw=3))
    s.ekle(rect(930, 450, 540, 22, "#6B5A4A", sw=2), bitki(1200, 450, True, 300), cerceve(810, 20, 770, 600))
    s.ekle(etiket(1195, 560, "2. saksı: karanlık dolap", 46))
    s.ekle(tablo(130, 650, [400, 420, 520], 110, ["Saksı", "1. gün", "7. gün"], [("1. saksı", "yeşil", "yeşil, dik"), ("2. saksı", "yeşil", "sarı, solgun")], boy=48))
    s.ekle(yazi(800, 1070, "İki saksıya da her gün yarım bardak su verildi.", 44, renk="#34507A", kalin=True))
    K(s, "P06")

def P07():
    W, H = 1600, 1050; s = Sahne(W, H)
    arka(s, "ap_kutuphane", 770, 1010, 20, 20); solgun(s, 20, 20, 770, 1010, 0.6); s.ekle(cerceve(20, 20, 770, 1010))
    s.ekle(rect(300, 760, 420, 22, "#E3C79B", sw=3), pr("kitap_acik", 500, 762, w=260), kisi("kerem_yan_oturan", 200, 1020, 480))
    s.ekle(balon(60, 90, 690, ["Ansiklopedide yazıyor:", "Kirpiler böcek yer."], 220, 470, ad="Kerem"))
    arka(s, "ap_park", 770, 1010, 810, 20); solgun(s, 810, 20, 770, 1010, 0.6); s.ekle(cerceve(810, 20, 770, 1010))
    s.ekle(kisi("yusuf_yan_duz", 1010, 1020, 520), kisi("ayse_yan_duz", 1380, 1020, 500, ayna=True))
    s.ekle(balon(850, 90, 690, ["Komşum söyledi:", "Kirpi elmayı", "sırtında taşır!"], 1020, 480, ad="Yusuf"))
    s.ekle(numara(70, 990, 1, 32), numara(860, 990, 2, 32))
    K(s, "P07")

def P08():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.7)
    s.ekle(rect(40, 30, 1240, 940, "#FFFFFF", rx=18, sw=4))
    s.ekle(yazi(660, 110, "Sınıfımızın Bilgi Yolları", 52, kalin=True, renk="#2F6DB3"))
    veri = [("Kitap okuma", 6), ("Deney", 4), ("Uzmana sorma", 2), ("Belgesel", 5)]
    for i, (ad, n) in enumerate(veri):
        y = 230 + i * 150
        s.ekle(line(70, y + 75, 1250, y + 75, sw=2, color="#D5DAE0"), yazi(90, y + 18, ad, 46, "start", True))
        for k in range(n): s.ekle(gulen(580 + k * 110, y, 42))
    s.ekle(rect(70, 830, 560, 110, "#FFF3C4", rx=14, sw=3), gulen(140, 885, 40), yazi(200, 902, "= 1 öğrenci", 46, "start", True))
    s.ekle(kisi("ogrt_k_yan_gosteren", 1440, 990, 760, ayna=True))
    K(s, "P08")

def fosil(x, y, r=110):
    o = ellipse(x, y, r * 1.5, r * 1.1, "#C9B79C", sw=4)
    d = f"M{x},{y}"
    import math as m
    for t in range(1, 160):
        a = t * 0.12; rr = r * 0.95 * (t / 160) ** 1.3
        d += f" L{x+rr*m.cos(a):.1f},{y+rr*m.sin(a):.1f}"
    o += path(d, "none", sw=7, extra='style="stroke:#7A6346"')
    for k in range(10):
        a = 4 + k * 1.3; rr = r * 0.95 * ((a / 0.12) / 160) ** 1.3
        o += line(x + rr * 0.75 * m.cos(a), y + rr * 0.75 * m.sin(a), x + rr * m.cos(a), y + rr * m.sin(a), sw=4, color="#7A6346")
    return o

def P09():
    W, H = 1600, 1050; s = Sahne(W, H)
    s.ekle(rect(0, 0, W, 800, "#EFE6D8", sw=0), rect(0, 800, W, 250, "#C9B08A", sw=0), line(0, 800, W, 800, sw=4))
    s.ekle(rect(330, 30, 940, 100, "#7A4E2D", rx=14, sw=4), yazi(800, 98, "Doğa Tarihi Müzesi", 52, kalin=True, renk="#FFFFFF"))
    s.ekle(rect(520, 560, 460, 260, "#8A5A35", sw=4), rect(500, 250, 500, 320, "#DDEFF7", sw=4, extra='fill-opacity="0.55"'), fosil(750, 430, 100))
    s.ekle(rect(1030, 230, 560, 330, "#FFFDF2", rx=12, sw=4), yazi(1310, 300, "AMMONİT FOSİLİ", 48, kalin=True, renk="#7A4E2D"))
    for i, t in enumerate(["Çok eski zamanlarda", "denizlerde yaşadı.", "Taş içinde bulundu."]): s.ekle(yazi(1050, 380 + i * 62, t, 46, "start"))
    s.ekle(line(1010, 400, 1040, 400, sw=4))
    s.ekle(pr("heykel", 160, 800, h=330), rect(80, 800, 160, 0, "#000", sw=0))
    s.ekle(kisi("dede_yan_gosteren", 330, 1040, 700), kisi("yusuf_yan_duz", 1180, 1040, 470, ayna=True))
    K(s, "P09")

def P10():
    W, H = 1600, 1050; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.65)
    s.ekle(masa(60, 640, 1000, ayak=380))
    s.ekle(bardak(250, 640, renk="#F7C2A8", buz=True), bardak(650, 640, renk="#BFE1F5", buz=True))
    s.ekle(etiket(250, 300, "Sıcak su", 46), etiket(250, 375, "40 °C", 46), etiket(650, 300, "Soğuk su", 46), etiket(650, 375, "10 °C", 46))
    s.ekle(pr("kronometre", 920, 640, h=200))
    s.ekle(rect(1100, 60, 470, 420, "#FFFFFF", rx=16, sw=4), yazi(1335, 135, "Erime süresi", 48, kalin=True, renk="#2F6DB3"))
    s.ekle(yazi(1130, 240, "Sıcak su:", 46, "start", True), yazi(1130, 300, "3 dakika", 46, "start"), yazi(1130, 370, "Soğuk su:", 46, "start", True), yazi(1130, 430 - 0, "9 dakika", 46, "start"))
    s.ekle(rect(1100, 60, 470, 410, "none", rx=16, sw=0))
    s.ekle(kisi("ayse_yan_duz", 1340, 1040, 520, ayna=True))
    K(s, "P10")

def P11():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_mutfak", W, H, 0.6)
    s.ekle(masa(40, 560, 860, ayak=460))
    s.ekle(bardak(250, 560, renk="#F7C2A8", tuz=1), bardak(650, 560, renk="#BFE1F5", tuz=3), kasik(140, 545), kasik(520, 545))
    s.ekle(etiket(250, 660, "Sıcak su", 46), etiket(250, 740, "1 kaşık tuz", 46), etiket(650, 660, "Soğuk su", 46), etiket(650, 740, "3 kaşık tuz", 46))
    d, _ = defter(940, 30, 630, ["Tuz hangi suda", "daha çabuk erir?", ("Sonucum:", "#C0392B"), "Sıcak suda", "daha çabuk eridi."], boy=46, baslik="Yusuf'un Defteri")
    s.ekle(d, kisi("yusuf_yan_duz", 1250, 995, 400, ayna=True) if False else "")
    s.ekle(kisi("yusuf_yan_duz", 1200, 995, 470, ayna=True))
    K(s, "P11")

def P12():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_okul_bahce", W, H, 0.6)
    s.ekle(rect(40, 40, 900, 110, "#FFF3C4", rx=16, sw=3), yazi(490, 115, "Kuş Sayım Çizelgesi", 52, kalin=True, renk="#8A4B10"))
    s.ekle(tablo(40, 180, [340, 280, 280], 130, ["Gün", "Sabah", "Öğle"], [("Pazartesi", "8", "3"), ("Salı", "10", "2"), ("Çarşamba", "9", "4")], boy=50))
    s.ekle(pr("sonbahar_agaci" if False else "cinar", 1300, 760, h=640), pr("serce", 1180, 400, h=110), pr("serce", 1420, 330, h=100, ayna=True))
    s.ekle(kisi("ece_yan_yukari" if "ece_yan_yukari" in D else "ece_yan_duz", 1080, 990, 470))
    K(s, "P12")

def P13():
    W, H = 1600, 1050; s = Sahne(W, H); zemin(s, "ap_hastane", W, H, 0.6)
    s.ekle(masa(60, 700, 760, ayak=330), pr("kedi", 430, 702, h=260))
    s.ekle(kisi("doktor_yan_gosteren", 160, 1040, 760), kisi("kerem_yan_duz", 940, 1040, 520, ayna=True))
    d, _ = defter(860, 60, 720, ["1. Kedim neden çok uyur?", "2. Günde kaç kez yemeli?", "3. Kedimin adı ne olsun?"], boy=46, baslik="Kerem'in Soruları")
    s.ekle(d); K(s, "P13")

if __name__ == "__main__":
    ads = sys.argv[1:] or [k for k in dir() if k.startswith("P") and k[1:].isdigit()]
    for a in sorted(ads): globals()[a]()
