"""SB.6.3.2 · VII-XIII. yy İslam medeniyetinin ortak mirasa katkıları — görseller (yazısız, gerçek kişi yok)."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.6.3.2_"
U = ulkeler()
SEHIR = {"mekke": (39.8, 21.4), "medine": (39.6, 24.5), "sam": (36.3, 33.5), "bagdat": (44.4, 33.3), "kahire": (31.2, 30.0), "kurtuba": (-4.8, 37.9),
         "buhara": (64.4, 39.8), "semerkant": (66.97, 39.65), "nisabur": (58.8, 36.2), "palermo": (13.4, 38.1), "paris": (2.35, 48.85), "bolonya": (11.3, 44.5)}
BB = (-12, 14, 75, 52)

def harita_(s, x, y, w, h, kid="m"):
    pr = Proj(BB, x, y, w, h, pay=0.0); g = [rect(x, y, w, h, A["deniz"], sw=0)]
    for n, geo in U.items():
        b = bbox_of([geo])
        if b[2] > -20 and b[0] < 85 and b[3] > 5 and b[1] < 60: g.append(sekil(geo, pr, A["kara"], sw=1))
    s.ekle(kirp(f"{kid}{x}{y}", x, y, w, h, "\n".join(g)), cerceve(x, y, w, h, renk=P["koyu_gri"], sw=3))
    return pr

def V01():  # İlim ve kültür merkezleri: 9 şehirde boş işaret
    s = Sahne(1600, 1000); pr = harita_(s, 20, 20, 1560, 880)
    for ad in ("mekke", "medine", "sam", "bagdat", "kahire", "kurtuba", "buhara", "semerkant", "nisabur"):
        X, Y = pr(*SEHIR[ad]); s.ekle(isaret(X, Y, 20, P["sari"]))
    s.ekle(pusula_gulu(1510, 100, 45)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V01")

def usturlap(cx, cy, R):
    o = circle(cx, cy - R - 40, 28, "#D9A93F", sw=3) + rect(cx - 22, cy - R - 20, 44, 40, "#D9A93F", rx=6, sw=3)
    o += circle(cx, cy, R, "#D9A93F", sw=4) + circle(cx, cy, R * 0.86, "#EBC873", sw=3)
    for i in range(72):
        a = math.radians(i * 5); r1 = R * (0.86 if i % 6 else 0.78)
        o += line(cx + r1 * math.cos(a), cy + r1 * math.sin(a), cx + R * 0.97 * math.cos(a), cy + R * 0.97 * math.sin(a), sw=2 if i % 6 else 3, color="#7A5A1E")
    o += circle(cx, cy + R * 0.1, R * 0.45, "none", sw=3) + circle(cx, cy - R * 0.25, R * 0.3, "none", sw=2.5)
    o += f'<path d="M{f(cx-R*0.7)},{f(cy)} L{f(cx+R*0.7)},{f(cy)} M{f(cx)},{f(cy-R*0.7)} L{f(cx)},{f(cy+R*0.7)}" stroke="#7A5A1E" stroke-width="3"/>'
    o += f'<path d="M{f(cx)},{f(cy)} L{f(cx+R*0.62)},{f(cy-R*0.4)} L{f(cx+R*0.5)},{f(cy-R*0.5)} Z" fill="#7A5A1E"/>'
    o += f'<path d="M{f(cx-R*0.8)},{f(cy+R*0.5)} L{f(cx+R*0.8)},{f(cy-R*0.5)}" stroke="#4D3A12" stroke-width="10" stroke-linecap="round"/>'
    return o + circle(cx, cy, 12, "#4D3A12", sw=2)

def medrese(x, y, w):
    h = w * 0.5; ta = "#E3C79B"
    o = rect(x - w / 2, y - h, w, h, ta, sw=3) + rect(x - w * 0.18, y - h * 1.25, w * 0.36, h * 1.25, "#D8B37E", sw=3)
    o += path(f"M{x-w*0.11},{y} L{x-w*0.11},{y-h*0.7} Q{x},{y-h*1.05} {x+w*0.11},{y-h*0.7} L{x+w*0.11},{y} Z", "#5B7FA6", sw=3)
    o += path(f"M{x-w*0.3},{y-h} Q{x-w*0.3},{y-h*1.55} {x-w*0.2},{y-h*1.55} Q{x-w*0.1},{y-h*1.55} {x-w*0.1},{y-h} Z", "#7FA9C9", sw=3) if False else ""
    o += path(f"M{x+w*0.2},{y-h} A{w*0.14},{w*0.14} 0 0 1 {x+w*0.48},{y-h} Z", "#7FA9C9", sw=3)
    for i in range(3):
        xx = x - w * 0.45 + i * w * 0.09; o += path(f"M{xx},{y-h*0.15} L{xx},{y-h*0.55} Q{xx+w*0.03},{y-h*0.68} {xx+w*0.06},{y-h*0.55} L{xx+w*0.06},{y-h*0.15} Z", "#B98E5A", sw=2)
    return o

def havan(x, y, s=1):
    o = path(f"M{x-90*s},{y-140*s} L{x+90*s},{y-140*s} L{x+65*s},{y-20*s} L{x-65*s},{y-20*s} Z", "#B08A5A", sw=3) + rect(x - 75 * s, y - 20 * s, 150 * s, 20 * s, "#8C6A3E", rx=4, sw=3)
    o += f'<path d="M{f(x+10*s)},{f(y-120*s)} L{f(x+110*s)},{f(y-260*s)}" stroke="#8C6A3E" stroke-width="{f(22*s)}" stroke-linecap="round"/>'
    for i, c in enumerate(("#6FB07A", "#9CCB86", "#4E8F5A")):
        o += f'<ellipse cx="{f(x-170*s+i*40*s)}" cy="{f(y-15*s)}" rx="{f(30*s)}" ry="{f(12*s)}" fill="{c}" stroke="{P["kontur"]}" stroke-width="2"/>'
    return o

def V02():  # Usturlap (astronomi aracı), 4 parçasına işaret
    s = Sahne(1400, 1200); s.ekle(usturlap(700, 640, 430))
    for X, Y, x2, y2 in [(700, 160, 980, 110), (1050, 450, 1200, 380), (980, 860, 1180, 960), (520, 760, 250, 900)]:
        s.ekle(kesik(X, Y, x2, y2, P["koyu_gri"]), isaret(x2, y2, 30))
    kaydet(s, OUT, K + "V02")

def alan_ikon(i, x, y, r=90):
    return [lambda: daire_ikon(x, y, r, "kitap_acik", "#DCEBF7"), lambda: circle(x, y, r, "#FFF2C6", sw=3) + usturlap(x, y + 8, r * 0.5),
            lambda: daire_ikon(x, y, r, "esit_kollu_terazi", "#E3F1DA"), lambda: daire_ikon(x, y, r, "hat_cerceve", "#F6E1F0"),
            lambda: daire_ikon(x, y, r, "cami_dis", "#FCE8CF")][i]()

def V03():  # Alan sınıflama: üstte 5 alan simgesi; altta 8 numaralı eser kartı
    s = Sahne(1600, 1200)
    for i in range(5): s.ekle(alan_ikon(i, 180 + i * 310, 140)); s.etiket_bandi(80 + i * 310, 250, 200, 55)
    ogeler = ["MEDRESE", "cini_tabak", "ebru", "kervansaray", "kum_saati", "tezhip_motif", "parsomen", "sadirvan"]
    for i, ad in enumerate(ogeler):
        x = 30 + (i % 4) * 390; y = 360 + (i // 4) * 420
        ic = medrese(x + 180, y + 330, 300) if ad == "MEDRESE" else parca(ad, x + 180, y + 330, yukseklik=min(240, 300 / oran(ad)))
        s.ekle(rect(x, y, 360, 380, P["beyaz"], rx=18, sw=3), ic, circle(x + 40, y + 40, 24, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V03")

def V04():  # Çeviri: iki farklı kitap/parşömen arasında ok; kütüphanede Elif ve Can
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_kutuphane", [("elif_yan_oturan", 400, 400), ("can_yan_oturan", 1200, 400, True)], y=880,
               ek=[rect(500, 600, 600, 26, P["ahsap"], rx=6, sw=3), rect(530, 626, 24, 260, P["kahve"], sw=2), rect(1046, 626, 24, 260, P["kahve"], sw=2)])
    s.ekle(parca("parsomen", 640, 605, yukseklik=110), ok(720, 560, 870, 560, P["kirmizi"], 6, 22), parca("eski_kitap", 950, 605, yukseklik=110))
    kaydet(s, OUT, K + "V04")

def V05():  # Mimari kartlar: cami, kervansaray, kütüphane/medrese binası, şadırvan, mihrap, minber
    s = Sahne(1600, 1150); og = ["cami_dis", "kervansaray", "MEDRESE", "sadirvan", "mihrap", "minber"]
    for i, ad in enumerate(og):
        x = 30 + (i % 3) * 520; y = 30 + (i // 3) * 560
        ic = medrese(x + 250, y + 420, 420) if ad == "MEDRESE" else parca(ad, x + 250, y + 420, yukseklik=min(330, 420 / oran(ad)))
        s.ekle(rect(x, y, 500, 460, "#F3F7FA", rx=18, sw=3), ic, circle(x + 40, y + 40, 24, P["beyaz"], sw=3))
        s.etiket_bandi(x, y + 470, 500, 60)
    kaydet(s, OUT, K + "V05")

def V06():  # Ticaret yolunda kervansaray (çöl zemini kodla)
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#DCEBF7", sw=0), rect(0, 520, 1600, 380, "#E9CF9A", sw=0),
           f'<path d="M0,560 Q400,470 800,540 T1600,520 L1600,900 L0,900 Z" fill="#E3C384"/>',
           f'<path d="M0,820 C500,760 900,800 1600,700" stroke="#C9A46A" stroke-width="60" fill="none"/>',
           parca("gunes_disk", 1400, 160, yukseklik=150, capa="merkez"), parca("kervansaray", 760, 720, yukseklik=440))
    s.etiket_bandi(20, 910, 1560, 80) if False else None
    kaydet(s, OUT, K + "V06")

def vitrin(x, y, w, h, ic):
    return rect(x, y + h, w, 160, "#8C6A3E", sw=3) + rect(x, y, w, h, "#E6F2FA", sw=3) + ic + rect(x, y, w, h, "none", sw=3) + line(x + 20, y + 30, x + 70, y + 90, sw=4, color=P["beyaz"])

def V07():  # Müzede 3 vitrin: çini tabak, eski kitap, usturlap; öğrenciler
    s = Sahne(1600, 900)
    ek = [vitrin(140, 380, 300, 280, parca("cini_tabak", 290, 520, yukseklik=200, capa="merkez")),
          vitrin(650, 380, 300, 280, parca("eski_kitap", 800, 520, yukseklik=190, capa="merkez")),
          vitrin(1160, 380, 300, 280, usturlap(1310, 530, 110))]
    dizi_sahne(s, "ap_salon", [], y=880, ek=ek, bant=False)
    s.ekle(parca("zeynep_arka", 520, 880, yukseklik=400), parca("ali_arka", 1060, 880, yukseklik=410))
    for x in (140, 650, 1160): s.etiket_bandi(x, 360 - 70, 300, 55)
    kaydet(s, OUT, K + "V07")

def V08():  # Gezi anketi sütun grafiği: mimari 12, bilim 9, sanat 7, eğitim 5, hukuk 3
    s = Sahne(1600, 1000); x0, y0, w, h = 200, 60, 1300, 640; deg = [(4, 12), (1, 9), (3, 7), (0, 5), (2, 3)]
    for t in range(0, 15, 3):
        Y = y0 + h - h * t / 14; s.ekle(f'<path d="M{x0},{f(Y)} L{x0+w},{f(Y)}" stroke="#DDDDDD" stroke-width="2"/>'); s.etiket_bandi(x0 - 120, Y - 20, 100, 40)
    s.ekle(line(x0, y0 + h, x0 + w, y0 + h, sw=4), line(x0, y0, x0, y0 + h, sw=4))
    for i, (ai, v) in enumerate(deg):
        bx = x0 + 70 + i * 250; bh = h * v / 14
        s.ekle(rect(bx, y0 + h - bh, 140, bh, ["#DCEBF7", "#FFF2C6", "#E3F1DA", "#F6E1F0", "#FCE8CF"][ai], sw=3), alan_ikon(ai, bx + 70, y0 + h + 110, 75))
    kaydet(s, OUT, K + "V08")

def V09():  # Hukuk: terazi, yasa kitabı, mühürlü belge (insan yok)
    s = Sahne(1600, 800)
    s.ekle(rect(0, 0, 1600, 800, "#F5EFE3", sw=0), rect(250, 560, 1100, 40, P["ahsap"], rx=8, sw=3), rect(300, 600, 1000, 200, "#A57A48", sw=3),
           parca("esit_kollu_terazi", 800, 560, yukseklik=420), parca("eski_kitap", 420, 560, yukseklik=150), parca("parsomen", 1180, 560, yukseklik=140))
    kaydet(s, OUT, K + "V09")

def V10():  # Tıp: havan, şifalı otlar, kitap; 3 boş işaret
    s = Sahne(1600, 800)
    s.ekle(rect(0, 0, 1600, 800, "#F5EFE3", sw=0), rect(200, 600, 1200, 40, P["ahsap"], rx=8, sw=3), havan(800, 600, 1.4), parca("eski_kitap", 400, 600, yukseklik=170))
    for x in (400, 562, 830): s.ekle(isaret(x, 120, 30))
    kaydet(s, OUT, K + "V10")

def V11():  # Kavram haritası: merkezde boş daire, 5 alan simgesi, her birine 2 boş kutu
    s = Sahne(1600, 1200); cx, cy = 800, 600
    s.ekle(circle(cx, cy, 150, P["sari"], sw=4))
    for i in range(5):
        a = math.radians(-90 + i * 72); X, Y = cx + 380 * math.cos(a), cy + 380 * math.sin(a)
        s.ekle(line(cx + 150 * math.cos(a), cy + 150 * math.sin(a), X - 90 * math.cos(a), Y - 90 * math.sin(a), sw=5, color=P["koyu_gri"]), alan_ikon(i, X, Y))
        bx = X + 230 * math.cos(a) - 110; by = Y + 170 * math.sin(a) - 40
        s.ekle(bos_kutu(max(20, min(1360, bx)), max(20, min(1100, by)), 220, 80))
    kaydet(s, OUT, K + "V11")

def V12():  # Kâğıdın batıya yolculuğu: Semerkant → Bağdat → Kahire → Kurtuba → Avrupa (Paris); Palermo-Bolonya kolu
    s = Sahne(1600, 1000); pr = harita_(s, 20, 20, 1560, 880, kid="k")
    yol_ = ["semerkant", "bagdat", "kahire", "kurtuba", "paris"]
    for a, b in zip(yol_, yol_[1:]):
        X1, Y1 = pr(*SEHIR[a]); X2, Y2 = pr(*SEHIR[b])
        s.ekle(f'<path d="M{f(X1)},{f(Y1)} Q{f((X1+X2)/2)},{f((Y1+Y2)/2-60)} {f(X2)},{f(Y2)}" stroke="{P["kirmizi"]}" stroke-width="5" stroke-dasharray="16 10" fill="none"/>')
    X1, Y1 = pr(*SEHIR["palermo"]); X2, Y2 = pr(*SEHIR["bolonya"]); s.ekle(ok(X1, Y1, X2, Y2, P["mavi"], 5, 22))
    for ad in yol_ + ["palermo"]:
        X, Y = pr(*SEHIR[ad]); s.ekle(isaret(X, Y, 20, P["sari"]))
    s.ekle(parca("parsomen", 1450, 820, yukseklik=110)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for fn in (V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12):
        try: fn()
        except Exception as e: import traceback; traceback.print_exc(); print("HATA", fn.__name__, e)
