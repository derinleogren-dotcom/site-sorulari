"""FB.3.2.1 pilot-tarzı görseller (19.12.2026) — kütüphane parçaları + kodla yazılan etiket, tablo, şema, büyütülmüş görüntü.
Çalıştır:  python3 -I pilot_sahneler.py [P01 P02 ...]   Çıktı: bu klasöre FB.3.2.1_Pxx.png (+ .svg)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fen3_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "FB.3.2.1"
def K(s, p): kaydet(s, OUT, f"{KOD}_{p}")
def kutu(x, y, w, h, t, boy=46, dolgu="#FFFFFF", renk="#2B2B2B"):
    return rect(x - w / 2, y - h / 2, w, h, dolgu, rx=18, sw=3.5) + yazi(x, y + boy * 0.36, t, boy, kalin=True, renk=renk)

def P01():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_ciftlik", W, H, 0.35)
    s.ekle(pr("cinar", 160, 700, h=520), "".join(line(420 + k * 22, 700, 425 + k * 22, 560 + (k * 37) % 40, sw=5, color="#C9A24A") + ellipse(425 + k * 22, 545 + (k * 37) % 40, 9, 24, "#E2B84A", sw=2) for k in range(14)))
    s.ekle(pr("inek", 330, 900, h=240), pr("tavuk", 640, 930, h=150), pr("ordek", 800, 960, h=130))
    s.ekle(ellipse(200, 905, 70, 16, "#8A6B4A", sw=0), pr("mantar_sapka", 180, 915, h=90), pr("mantar_sapka", 230, 920, h=70))
    s.ekle(kisi("ece_on_gosteren", 1010, 990, 430))
    d, _ = defter(1110, 40, 470, ["inek", "tavuk", "ördek", "çınar", "buğday", "şapkalı mantar"], boy=46, baslik="Gördüklerim")
    s.ekle(d); K(s, "P01")

def P02():
    W, H = 1600, 1100; s = Sahne(W, H)
    s.ekle(rect(10, 10, 1580, 1080, "#FFF8E6", rx=20, sw=4), yazi(800, 85, "Canlıların Dört Grubu", 54, kalin=True, renk="#8A4B10"))
    grup = [("Mikroskobik canlılar", "#4A7FC1", None), ("Mantarlar", "#9C6E3D", ("mantar_sapka", "mantar_grubu")),
            ("Bitkiler", "#4E9A47", ("bezelye_bitkisi", "cinar")), ("Hayvanlar", "#D9574F", ("kedi", "leylek"))]
    for i, (ad, renk, ps) in enumerate(grup):
        x = 40 + (i % 2) * 770; y = 130 + (i // 2) * 480
        s.ekle(kart(x, y, 750, 450, ad, bas_renk=renk, boy=46))
        if ps: s.ekle(pr(ps[0], x + 200, y + 420, h=290), pr(ps[1], x + 540, y + 420, h=300))
        else: s.ekle(mikrop_daire(x + 210, y + 270, 150, ("bakteri",), 3, olcek=0.6), mikrop_daire(x + 540, y + 270, 150, ("tek_hucreli",), 1, olcek=0.9))
    K(s, "P02")

def ot(x, y, h, renk="#4E9A47"):
    return "".join(path(f"M{x+dx},{y} Q{x+dx+30},{y-h*0.5} {x+dx-10},{y-h*(0.8+0.1*k)}", "none", sw=10, extra=f'style="stroke:{renk};stroke-linecap:round"') for k, dx in enumerate((-25, 0, 25)))
def salyangoz(x, y, r=40):
    return ellipse(x, y - 8, r * 1.4, r * 0.35, "#C9A27A", sw=3) + circle(x - 5, y - r * 0.8, r * 0.75, "#B7743A", sw=3) + path(f"M{x-5},{y-r*0.8} m-{r*0.3},0 a{r*0.3},{r*0.3} 0 1,1 {r*0.6},0", "none", sw=3) + line(x + r * 1.2, y - 14, x + r * 1.45, y - r * 0.9, sw=3) + circle(x + r * 1.45, y - r * 0.9, 5, "#3A3A3A", sw=0)

def P03():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_salon", W, H, 0.55)
    s.ekle(rect(80, 850, 1000, 150, "#8A5A35", sw=3))
    s.ekle(rect(120, 300, 920, 550, "#BFE1F5", sw=0), rect(120, 790, 920, 60, "#E2C27A", sw=0))
    s.ekle(ot(250, 800, 300), ot(520, 800, 220, "#3F7F3A"), ot(900, 800, 330))
    s.ekle(pr("balik_turuncu", 420, 500, h=110), pr("balik_turuncu", 720, 620, h=90, ayna=True), pr("balik_turuncu", 870, 430, h=80), salyangoz(640, 805))
    s.ekle(f'<rect x="120" y="260" width="920" height="590" fill="#DDEFF7" fill-opacity="0.15" stroke="#3A3A3A" stroke-width="6"/>', rect(100, 240, 960, 30, "#5E6670", rx=8, sw=3))
    s.ekle(etiket(330, 330, "su bitkisi", 44), etiket(470, 690, "salyangoz", 44), etiket(560, 400, "balık", 44))
    s.ekle(kisi("kerem_yan_duz", 1330, 995, 600, ayna=True))
    K(s, "P03")

def P04():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_park", W, H, 0.75)
    s.ekle(etiket(800, 60, "Kerem'in Park Tablosu", 50, dolgu="#FFF3C4"))
    def ik(p, ad):
        return lambda x, y: pr(p, x - 140, y + 45, h=90) + yazi(x - 75, y + 16, ad, 44, "start")
    rows = [(ik("ari_cicek", "Arı"), "Evet", "Hayır"), (ik("cicek_saksi_sari", "Papatya"), "Hayır", "Evet"), (ik("mantar_sapka", "Şapkalı mantar"), "Hayır", "Hayır"),
            (ik("serce", "Serçe"), "Evet", "Hayır"), (ik("fidan", "Çam fidanı"), "Hayır", "Evet")]
    s.ekle(tablo(20, 120, [540, 470, 550], 140, ["Canlı", "", ""], rows, boy=44))
    for xm, (l1, l2) in ((795, ("Yer", "değiştirir mi?")), (1305, ("Yeşil yaprağı", "var mı?"))):
        s.ekle(yazi(xm, 182, l1, 44, kalin=True, renk="#FFFFFF"), yazi(xm, 236, l2, 44, kalin=True, renk="#FFFFFF"))
    K(s, "P04")

def P05():
    W, H = 1600, 1050; s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#F6F9FC", sw=0))
    def kol(x1, y1, x2, y2, t):
        return line(x1, y1, x2, y2, sw=5, color="#5E6670") + etiket((x1 + x2) / 2 + (40 if x2 > x1 else -40), (y1 + y2) / 2, t, 44, dolgu="#FFF3C4")
    s.ekle(kol(800, 110, 350, 330, "Hayır"), kol(800, 110, 1150, 330, "Evet"), kol(1150, 370, 820, 600, "Evet"), kol(1150, 370, 1350, 600, "Hayır"), kol(1350, 640, 1130, 860, "Evet"), kol(1350, 640, 1470, 860, "Hayır"))
    s.ekle(kutu(800, 80, 560, 90, "Gözle görülür mü?", dolgu="#DCEBFA"), kutu(1150, 350, 540, 90, "Yer değiştirir mi?", dolgu="#DCEBFA"))
    s.ekle(kutu(350, 360, 540, 90, "Mikroskobik canlı", dolgu="#E6F3E1"), kutu(820, 620, 300, 90, "Hayvan", dolgu="#E6F3E1"))
    s.ekle(kutu(1350, 620, 260, 90, "?", 60, dolgu="#FFF3C4"))
    s.ekle(kutu(1130, 880, 220, 90, "Bitki", dolgu="#E6F3E1"), kutu(1470, 880, 220, 90, "Mantar", dolgu="#E6F3E1"))
    s.ekle(mikrop_daire(350, 590, 130, ("bakteri",), 3, olcek=0.6), pr("kedi", 820, 930, h=230), pr("bezelye_bitkisi", 1130, 1045, h=110) if False else "")
    s.ekle(kisi("ece_on_gosteren", 120, 1040, 430, ayna=True))
    K(s, "P05")

def kuf(x, y, n, sc=1.0):
    pos = [(-.3, -.1), (.2, -.2), (0, .1), (.35, .05), (-.15, .15), (.1, -.05), (-.35, -.25), (.28, -.3), (-.05, -.3), (.45, -.15), (-.45, 0), (.15, .2)]
    o = ""
    for i in range(n):
        a, b = pos[i]; r = (16 + (i * 7) % 12) * sc
        o += circle(x + a * 300 * sc, y + b * 160 * sc, r, "#7FA36A", sw=2) + circle(x + a * 300 * sc + 4, y + b * 160 * sc - 3, r * 0.45, "#5C7F4A", sw=0)
    return o

def P06():
    W, H = 1600, 1000; s = Sahne(W, H)
    for i, (gun, n, et) in enumerate([("1. gün", 0, "Leke yok"), ("4. gün", 3, "3 leke"), ("7. gün", 12, "12 leke")]):
        x = 20 + i * 525
        s.ekle(rect(x, 20, 505, 700, "#F6F2EA", rx=16, sw=0), cerceve(x, 20, 505, 700), etiket(x + 252, 85, gun, 48, dolgu="#FFF3C4"))
        s.ekle(rect(x + 30, 520, 445, 20, "#D8C9AE", sw=2), pr("ekmek", x + 252, 525, w=430), kuf(x + 252, 400, n, 1.0))
        s.ekle(etiket(x + 252, 640, et, 48))
    s.ekle(rect(20, 760, 1560, 200, "#FFFFFF", rx=16, sw=3), yazi(800, 840, "Ekmek, nemli ve ılık bir dolapta", 48, kalin=True, renk="#34507A"), yazi(800, 910, "bir hafta bekletildi.", 48, kalin=True, renk="#34507A"))
    K(s, "P06")

def P07():
    W, H = 1600, 1050; s = Sahne(W, H)
    c = [("kopek", "köpek"), ("mantar_sapka", "şapkalı mantar"), ("cinar", "çınar"), ("bakteri", "bakteri"),
         ("leylek", "leylek"), ("bezelye_bitkisi", "bezelye"), ("mantar_grubu", "sinek mantarı"), ("tek_hucreli", "terliksi canlı")]
    for i, (p, ad) in enumerate(c):
        x = 15 + (i % 4) * 395; y = 15 + (i // 4) * 515
        s.ekle(rect(x, y, 380, 500, "#FFFFFF", rx=16, sw=3))
        if p in ("bakteri", "tek_hucreli"): s.ekle(mikrop_daire(x + 190, y + 220, 140, (p,), 1 if p == "tek_hucreli" else 3, olcek=0.9 if p == "tek_hucreli" else 0.6))
        else: s.ekle(pr(p, x + 190, y + 380, h=300))
        s.ekle(numara(x + 45, y + 45, i + 1), yazi(x + 190, y + 460, ad, 44))
    K(s, "P07")

def P08():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.6)
    s.ekle(masa(40, 640, 820, ayak=360), pr("mikroskop", 300, 642, h=300), pr("beherglas", 560, 642, h=170))
    s.ekle(f'<rect x="490" y="520" width="140" height="118" fill="#8FB87A" opacity="0.6"/>', etiket(560, 720, "gölet suyu", 46))
    s.ekle(kisi("ayse_yan_duz", 110, 995, 470))
    s.ekle(mikrop_daire(1180, 400, 330, ("tek_hucreli", "bakteri"), 7, dolgu="#EEF6E8"))
    s.ekle(line(400, 360, 860, 330, sw=3, color="#9AA3AD", extra='stroke-dasharray="14 10"'))
    s.ekle(etiket(1180, 800, "Bir damla gölet suyu", 46), etiket(1180, 880, "(400 kat büyütülmüş)", 44, kalin=False))
    K(s, "P08")

def P09():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_park", W, H, 0.75)
    s.ekle(rect(30, 30, 1300, 940, "#FFFFFF", rx=18, sw=4), yazi(680, 110, "Parkta Gözlediğimiz Canlılar", 52, kalin=True, renk="#15936B"))
    veri = [("Serçe", "serce", 4), ("Çınar", "cinar", 5), ("Şapkalı mantar", "mantar_sapka", 3), ("Kedi", "kedi", 2)]
    for i, (ad, p, n) in enumerate(veri):
        y = 240 + i * 150
        s.ekle(line(60, y + 70, 1310, y + 70, sw=2, color="#D5DAE0"), yazi(70, y + 20, ad, 46, "start", True))
        for k in range(n): s.ekle(pr(p, 590 + k * 140, y + 62, h=120))
    s.ekle(rect(60, 840, 640, 110, "#FFF3C4", rx=14, sw=3), yazi(380, 912, "Her resim 1 canlı", 46, kalin=True))
    s.ekle(kisi("yusuf_yan_duz", 1460, 990, 560, ayna=True))
    K(s, "P09")

def P10():
    W, H = 1600, 1050; s = Sahne(W, H)
    adim = [("1. Sütü ılıt.", lambda x, y: pr("sut", x, y, h=230)), ("2. Yoğurt ekle.", lambda x, y: pr("yogurt_kase", x - 60, y, h=150) + pr("sut", x + 110, y, h=190)),
            ("3. Bir gece beklet.", lambda x, y: pr("yogurt_kase", x, y, h=170))]
    for i, (t, ciz) in enumerate(adim):
        x = 20 + i * 530
        s.ekle(rect(x, 20, 500, 480, "#F2F8FC", rx=16, sw=3), ciz(x + 250, 360), yazi(x + 250, 450, t, 44, kalin=True, renk="#24324A"))
        if i < 2: s.ekle(ok(x + 505, 260, x + 545, 260))
    s.ekle(rect(20, 540, 1560, 490, "#FFFDF2", rx=16, sw=3), pr("yogurt_kase", 300, 900, h=260), etiket(300, 985, "Ertesi gün: yoğurt", 46))
    s.ekle(mikrop_daire(1050, 750, 190, ("bakteri",), 6, dolgu="#FFFFFF"), line(480, 800, 840, 780, sw=3, color="#9AA3AD", extra='stroke-dasharray="14 10"'))
    s.ekle(etiket(1050, 985, "Yoğurdun içi (büyütülmüş)", 44))
    K(s, "P10")

def P11():
    W, H = 1600, 1000; s = Sahne(W, H)
    for i, (bas, n, say, renk) in enumerate([("Yıkamadan önce", 9, "Sayılan canlı: 36", "#FDF0EA"), ("Sabunla yıkadıktan sonra", 2, "Sayılan canlı: 8", "#EAF6F1")]):
        x = 20 + i * 790
        s.ekle(rect(x, 20, 770, 960, renk, rx=16, sw=0), cerceve(x, 20, 770, 960), etiket(x + 385, 90, bas, 46, dolgu="#FFF3C4"))
        s.ekle(pr("el_acik_on", x + 200, 760, h=520), mikrop_daire(x + 530, 420, 210, ("bakteri",), n, dolgu="#FFFFFF"))
        s.ekle(line(x + 230, 420, x + 330, 420, sw=3, color="#9AA3AD", extra='stroke-dasharray="12 8"'), etiket(x + 385, 860, say, 48))
    s.ekle(pr("sabun", 1610 - 190, 770, h=110))
    K(s, "P11")

def P12():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_orman", W, H, 0.3)
    s.ekle(pr("cinar", 1380, 760, h=620), pr("ceylan", 380, 850, h=300), pr("kurt", 820, 900, h=240, ayna=True), pr("baykus", 1330, 420, h=150))
    s.ekle(rect(1010, 820, 160, 90, "#8A5A35", rx=10, sw=3), ellipse(1090, 820, 80, 18, "#C9A27A", sw=3), pr("mantar_grubu", 1090, 830, h=120))
    s.ekle(etiket(380, 500, "ceylan", 46), etiket(820, 610, "kurt", 46), etiket(1330, 220, "baykuş", 46), etiket(1090, 960, "şapkalı mantar", 46), etiket(1420, 640, "ağaç", 46))
    s.ekle(kisi("ece_yan_duz", 120, 995, 420))
    K(s, "P12")

def P13():
    W, H = 1600, 1050; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.65)
    s.ekle(rect(30, 20, 1220, 1010, "#2F5D50", rx=14, sw=5), rect(45, 35, 1190, 980, "#3B7262", sw=0))
    s.ekle(yazi(640, 110, "Kerem'in Sınıflandırması", 52, kalin=True, renk="#FFF3C4"))
    gr = [("Hayvanlar", ["inek", "balık", "bezelye"]), ("Bitkiler", ["çınar", "şapkalı mantar"]), ("Mantarlar", ["ekmek küfü"]), ("Mikroskobik canlılar", ["bakteri"])]
    for i, (ad, l) in enumerate(gr):
        x = 70 + (i % 2) * 585; y = 160 + (i // 2) * 430
        s.ekle(rect(x, y, 555, 400, "none", rx=12, sw=4, extra='style="stroke:#FFFFFF"') if False else f'<rect x="{x}" y="{y}" width="555" height="400" rx="12" fill="none" stroke="#FFFFFF" stroke-width="4"/>')
        s.ekle(yazi(x + 278, y + 70, ad, 44, kalin=True, renk="#FFE08A"), line(x + 20, y + 95, x + 535, y + 95, sw=3, color="#FFFFFF"))
        for j, t in enumerate(l): s.ekle(yazi(x + 40, y + 170 + j * 75, "• " + t, 48, "start", renk="#FFFFFF"))
    s.ekle(kisi("kerem_on_gosteren", 1420, 1040, 560, ayna=True))
    K(s, "P13")

if __name__ == "__main__":
    ads = sys.argv[1:] or [k for k in dir() if k.startswith("P") and k[1:].isdigit()]
    for a in sorted(ads): globals()[a]()
