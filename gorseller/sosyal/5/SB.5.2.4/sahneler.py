"""SB.5.2.4 · Kara sınırı komşusu devletler hakkında bilgi toplama — görseller (haritalar kodla, yazısız)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
from vektorkit.nesne import tablet, ansiklopedi, spiral_defter
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.5.2.4_"
U = ulkeler()
KOMSU = ["Greece", "Bulgaria", "Georgia", "Armenia", "Azerbaijan", "Iran", "Iraq", "Syria"]
RENK = dict(zip(KOMSU, ["#9CC3E6", "#B9D99B", "#F2B8B0", "#C9B6E4", "#F7C948", "#A8D5C2", "#E9B07A", "#D7C4A3"]))
BB = (19.0, 29.5, 50.5, 45.5)
DIGER = ["Russia", "Ukraine", "Romania", "Serbia", "North Macedonia", "Albania", "Macedonia", "Kosovo", "Montenegro", "Moldova", "Cyprus", "N. Cyprus",
         "Lebanon", "Israel", "Jordan", "Saudi Arabia", "Kuwait", "Egypt", "Turkmenistan", "Kazakhstan", "Palestine", "Libya", "Bosnia and Herz.", "Hungary", "Croatia", "Italy"]

def bolge(s, x, y, w, h, renk_f, bb=BB, tr_renk=None):
    pr = Proj(bb, x, y, w, h, pay=0.0); g = [rect(x, y, w, h, A["deniz"], sw=0)]
    for n in DIGER:
        if n in U: g.append(sekil(U[n], pr, "#E4E4DE", sw=1.2))
    for n in KOMSU: g.append(sekil(U[n], pr, renk_f(n), sw=2))
    g.append(sekil(U["Turkey"], pr, tr_renk or A["vurgu"], sw=2.5))
    s.ekle(kirp(f"b{x}{y}{w}", x, y, w, h, "\n".join(g)), cerceve(x, y, w, h, renk=P["koyu_gri"], sw=3))
    return pr
def ic_nokta(n):  # etiket/işaret için ülke içi nokta (lon, lat)
    return {"Greece": (22.0, 39.6), "Bulgaria": (25.2, 42.7), "Georgia": (43.6, 42.1), "Armenia": (44.9, 40.3), "Azerbaijan": (47.7, 40.3),
            "Iran": (49.0, 33.5), "Iraq": (43.6, 33.3), "Syria": (38.4, 35.2), "Turkey": (34.5, 39.0)}[n]

def V01():  # Türkiye ve 8 kara komşusu
    s = Sahne(1600, 1000); bolge(s, 20, 20, 1560, 880, lambda n: RENK[n]); s.ekle(pusula_gulu(1500, 100, 55))
    s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V01")

def V02():  # 8 komşuda boş numara dairesi
    s = Sahne(1600, 1000); pr = bolge(s, 20, 20, 1560, 880, lambda n: RENK[n])
    for n in KOMSU:
        x, y = pr(*ic_nokta(n)); s.ekle(isaret(x, y, 30)); s.etiket_bandi(x - 30, y - 30, 60, 60)
    s.ekle(pusula_gulu(1500, 100, 55)); kaydet(s, OUT, K + "V02")

def V03():  # Yalnız doğu komşuları renkli (Gürcistan, Ermenistan, Azerbaycan-Nahçıvan, İran)
    s = Sahne(1600, 1000); dogu = {"Georgia", "Armenia", "Azerbaijan", "Iran"}
    bolge(s, 20, 20, 1560, 880, lambda n: RENK[n] if n in dogu else "#E4E4DE"); s.ekle(pusula_gulu(1500, 100, 55))
    s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V03")

def V04():  # Kütüphanede kaynak kullanan öğrenciler: atlas, tablet, ansiklopedi
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_kutuphane", [("zeynep_yan_oturan", 360, 400), ("emre_yan_oturan", 1250, 400, True), ("ogrt_e_on_duz", 800, 560)], y=y,
               ek=[rect(380, 600, 260, 22, P["ahsap"], rx=4, sw=3), rect(1000, 600, 260, 22, P["ahsap"], rx=4, sw=3)])
    s.ekle(f'<g transform="translate(450,520)">' + tablet(0, 0, 120, 82, ekran="gunes_site") + "</g>", ansiklopedi(1080, 520, 90, 80), parca("kure", 1200, 600, yukseklik=130))
    for x in (360, 800, 1250): s.etiket_bandi(x - 85, 910, 170, 80)
    kaydet(s, OUT, K + "V04")

def V05():  # Altı kaynak kartı: atlas/küre, ansiklopedi, tablet, gazete, eski kitap, harita rulosu
    s = Sahne(1600, 1100)
    kart = [lambda x, y: parca("kure", x, y + 120, yukseklik=240), lambda x, y: ansiklopedi(x - 90, y - 110, 180, 220),
            lambda x, y: f'<g transform="translate({x-130},{y-90})">' + tablet(0, 0, 260, 180, ekran="gunes_site") + "</g>",
            lambda x, y: parca("gazete", x, y + 110, yukseklik=220), lambda x, y: parca("eski_kitap", x, y + 100, yukseklik=200),
            lambda x, y: parca("harita_rulo", x, y + 90, yukseklik=180)]
    for i, fn in enumerate(kart):
        x = 280 + (i % 3) * 520; y = 270 + (i // 3) * 520
        s.ekle(rect(x - 230, y - 210, 460, 420, P["beyaz"], rx=18, sw=3), fn(x, y), circle(x - 190, y - 170, 26, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V05")

def kucuk_cubuk(x, y, w, h, deger, renk):
    o = line(x, y + h, x + w, y + h, sw=3) + line(x, y, x, y + h, sw=3)
    for i, v in enumerate(deger):
        bw = w / len(deger) * 0.5; bx = x + w / len(deger) * (i + 0.25); bh = h * v / 10
        o += rect(bx, y + h - bh, bw, bh, renk[i], sw=2.5)
    return o

def V06():  # Doğrulama: iki kaynakta üç ülkeye ait çubuklar; biri farklı
    s = Sahne(1600, 900); r = [P["mavi"], P["yesil"], P["turuncu"]]
    s.ekle(f'<g transform="translate(80,120)">' + tablet(0, 0, 660, 480, ekran="bos" if False else "gunes_site") + "</g>")
    s.ekle(rect(130, 170, 560, 380, P["beyaz"], sw=0), kucuk_cubuk(170, 210, 480, 300, [9, 6, 4], r))
    s.ekle(ansiklopedi(860, 90, 660, 560), rect(920, 160, 540, 420, P["beyaz"], rx=8, sw=2.5), kucuk_cubuk(960, 210, 460, 320, [9, 3, 4], r))
    for i, c in enumerate(r): s.ekle(rect(300 + i * 360, 760, 60, 50, c, sw=3)); s.etiket_bandi(370 + i * 360, 750, 250, 70)
    kaydet(s, OUT, K + "V06")

def silhuet(n, x, y, w, h, renk):
    pr = Proj(bbox_of([U[n]]) if n != "Azerbaijan" else (44.7, 38.3, 50.5, 41.95), x, y, w, h, pay=0.06)
    return sekil(U[n], pr, renk, sw=2.5)

def V07():  # Araştırma kayıt tablosu: 8 satır ülke silüeti + 3 boş sütun
    s = Sahne(1600, 1800); x0, y0, kw, rh = 40, 120, 260, 205
    for j in range(3): s.ekle(rect(x0 + kw + j * 433, 20, 433, 100, [P["acik_sari"], P["acik_mavi"], "#CFE8C0"][j], sw=3)); s.etiket_bandi(x0 + kw + j * 433, 20, 433, 100)
    for i, n in enumerate(KOMSU):
        yy = y0 + i * rh
        s.ekle(rect(x0, yy, kw, rh, P["acik_gri"], sw=3), silhuet(n, x0 + 10, yy + 10, kw - 20, rh - 20, RENK[n]))
        for j in range(3): s.ekle(rect(x0 + kw + j * 433, yy, 433, rh, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V07")

def V08():  # Dört silüet + bölge haritasında 4 boş işaret (eşleştirme)
    s = Sahne(1600, 1250); sec = ["Georgia", "Syria", "Bulgaria", "Iran"]
    for i, n in enumerate(sec):
        x = 30 + i * 392
        s.ekle(rect(x, 30, 360, 300, P["beyaz"], rx=16, sw=3), silhuet(n, x + 10, 40, 340, 280, "#D7C4A3"), circle(x + 36, 66, 24, P["beyaz"], sw=3))
    pr = bolge(s, 200, 380, 1200, 840, lambda n: "#F1E6CC", tr_renk="#E9D8B0")
    for n in ("Iran", "Bulgaria", "Syria", "Georgia"):
        x, y = pr(*ic_nokta(n)); s.ekle(isaret(x, y, 28)); s.etiket_bandi(x - 28, y - 28, 56, 56)
    kaydet(s, OUT, K + "V08")

def V09():  # Yatay çubuk: kara sınırı uzunlukları (oran: 911, 560, 378, 311, 273, 269, 212, 17 km)
    s = Sahne(1600, 1500); x0, w = 320, 1200; deg = [("Syria", 911), ("Iran", 560), ("Iraq", 378), ("Armenia", 311), ("Georgia", 273), ("Bulgaria", 269), ("Greece", 212), ("Azerbaijan", 17)]
    for i, (n, v) in enumerate(deg):
        y = 60 + i * 175
        s.ekle(rect(40, y, 240, 150, P["acik_gri"], rx=12, sw=3), silhuet(n, 50, y + 10, 220, 130, RENK[n]))
        s.ekle(rect(x0, y + 35, w * v / 1000, 80, RENK[n], sw=3))
    s.ekle(line(x0, 40, x0, 1460, sw=4)); s.etiket_bandi(x0, 1450, w, 50)
    kaydet(s, OUT, K + "V09")

def V10():  # Sınıfta komşu ülkeler sunumu: duvar haritası, küre
    s = Sahne(1600, 1000); y = 880
    panel(s, 0, 0, 1600, 900, [], arka="ap_sinif")
    bolge(s, 420, 70, 700, 360, lambda n: RENK[n])
    s.ekle(parca("defne_on_gosteren", 300, y, yukseklik=470), parca("kure", 1250, 640, yukseklik=150),
           rect(1150, 640, 200, 24, P["ahsap"], sw=3), parca("ali_yan_oturan", 1000, y, yukseklik=400, ayna=True), parca("elif_yan_oturan", 1400, y, yukseklik=400, ayna=True))
    for x in (300, 1000, 1400): s.etiket_bandi(x - 85, 910, 170, 80)
    kaydet(s, OUT, K + "V10")

def V11():  # Sınır kapısı: bariyer, kulübe, kamyon kuyruğu
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 600, A["deniz"], sw=0), rect(0, 600, 1600, 400, "#CFE3B4", sw=0), rect(0, 680, 1600, 200, P["yer_gri"], sw=0))
    for x in range(0, 1600, 120): s.ekle(rect(x, 775, 70, 10, P["beyaz"], sw=0))
    s.ekle(rect(760, 380, 200, 300, "#F3E3C8", sw=3), rect(740, 360, 240, 40, P["kirmizi"], sw=3), rect(800, 440, 120, 90, P["acik_mavi"], sw=3))
    s.ekle(rect(990, 640, 26, 120, P["koyu_gri"], sw=2), f'<g transform="rotate(-6 1003 650)">' + "".join(rect(1003 + i * 60, 640, 60, 22, P["kirmizi"] if i % 2 == 0 else P["beyaz"], sw=2) for i in range(7)) + "</g>")
    s.ekle(parca("kamyon", 520, 830, yukseklik=210), parca("kamyon", 190, 830, yukseklik=210))
    s.etiket_bandi(20, 900, 1560, 90); kaydet(s, OUT, K + "V11")

def V12():  # Akış: kaynak belirle → bilgi bul → doğrula → kaydet
    s = Sahne(1600, 600)
    kutu = [lambda x: parca("kitap_yigini", x + 160, 330, yukseklik=200), lambda x: parca("buyutec", x + 160, 330, yukseklik=210),
            lambda x: tik(x + 160, 230, 1.6), lambda x: spiral_defter(x + 80, 110, 160, 210)]
    for i, fn in enumerate(kutu):
        x = 40 + i * 395; s.ekle(rect(x, 80, 320, 300, [P["acik_sari"], P["acik_mavi"], "#CFE8C0", P["seftali"]][i], rx=20, sw=3), fn(x))
        s.ekle(bos_kutu(x, 420, 320, 80)); s.etiket_bandi(x, 420, 320, 80)
        if i < 3: s.ekle(ok(x + 330, 230, x + 388, 230))
    kaydet(s, OUT, K + "V12")

def V13():  # Araştırma kartı (belge): Gürcistan silüeti + çevresinde ikonlar + boş satırlar
    s = Sahne(1600, 1100); s.ekle(rect(40, 40, 1520, 1020, "#FFF6E8", rx=24, sw=4))
    s.ekle(rect(80, 80, 700, 520, P["beyaz"], rx=16, sw=3), silhuet("Georgia", 90, 90, 680, 500, RENK["Georgia"]))
    for i, ad in enumerate(["dag", "kiyi", "cay_takimi", "tren"]):
        s.ekle(daire_ikon(170 + i * 190, 740, 80, ad, P["beyaz"]))
    for l in range(7): s.ekle(line(860, 140 + l * 120, 1500, 140 + l * 120, sw=3, color=P["gri"]))
    s.etiket_bandi(850, 90, 660, 860).etiket_bandi(80, 850, 760, 180)
    kaydet(s, OUT, K + "V13")

def V14():  # İki öğrenci tartışıyor: tablet / basılı atlas, boş balonlar
    s = Sahne(1600, 1050); y = 1010
    s.ekle(balon(60, 30, 620, 260, 430, 420, P["acik_mavi"]), balon(920, 30, 620, 260, 1150, 420, P["acik_sari"]))
    s.etiket_bandi(80, 50, 580, 220).etiket_bandi(940, 50, 580, 220)
    s.ekle(parca("ali_yan_duz", 450, y, yukseklik=520), f'<g transform="translate(520,640) rotate(-10)">' + tablet(0, 0, 110, 80, ekran="gunes_site") + "</g>",
           parca("zeynep_yan_duz", 1150, y, yukseklik=520, ayna=True), ansiklopedi(980, 620, 110, 100))
    kaydet(s, OUT, K + "V14")

SINIR_IL = {"Edirne": "Greece", "Artvin": "Georgia", "Iğdır": "Armenia", "Hakkari": "Iran", "Hatay": "Syria"}
def V15():  # Türkiye illeri + 8 komşu; 5 sınır ili vurgulu ve işaretli (Edirne, Artvin, Iğdır, Hakkari, Hatay)
    s = Sahne(1600, 1000); bb = (24.5, 34.6, 46.2, 43.4); pr = Proj(bb, 20, 20, 1560, 880, pay=0.0)
    g = [rect(20, 20, 1560, 880, A["deniz"], sw=0)]
    for n in DIGER:
        if n in U: g.append(sekil(U[n], pr, "#E4E4DE", sw=1.2))
    for n in KOMSU: g.append(sekil(U[n], pr, RENK[n], sw=2))
    I = iller()
    for ad, geo in I.items(): g.append(sekil(geo, pr, A["vurgu"] if ad in SINIR_IL else "#F3E3C8", sw=1.0))
    g.append(sekil(U["Turkey"], pr, "none", sw=2.5))
    s.ekle(kirp("b15", 20, 20, 1560, 880, "\n".join(g)), cerceve(20, 20, 1560, 880, renk=P["koyu_gri"], sw=3))
    for ad in SINIR_IL:
        x, y = pr(*merkez(I[ad])); s.ekle(isaret(x, y, 24))
    s.ekle(pusula_gulu(1500, 100, 55)); s.etiket_bandi(20, 910, 1560, 80)
    kaydet(s, OUT, K + "V15")

def V16():  # 2×2 bilgi kaynakları: atlas, büyükten dinleme, tablet, gazete
    s = Sahne(1600, 1240)
    izgara4(s, [("ap_kutuphane", [k("elif_yan_oturan", 300, 500, 300), parca("harita_rulo", 470, 420, yukseklik=110), rect(380, 420, 260, 18, P["ahsap"], sw=2)]),
                ("ap_salon", [k("dede_yan_oturan", 250, 500, 330), k("can_yan_duz", 520, 500, 330, True)]),
                ("ap_salon", [k("zeynep_yan_oturan", 330, 500, 300), f'<g transform="translate(420,300)">' + tablet(0, 0, 120, 82, ekran="gunes_site") + "</g>"]),
                ("ap_sokak", [k("emre_on_duz", 300, 500, 330), parca("gazete", 470, 470, yukseklik=120)])])
    kaydet(s, OUT, K + "V16")

def V17():  # Kayıt defteri: üç silüet ve boş satırlar
    s = Sahne(1600, 1100); s.ekle(spiral_defter(60, 40, 1480, 1020))
    for i, n in enumerate(["Greece", "Bulgaria", "Georgia"]):
        y = 110 + i * 320
        s.ekle(rect(180, y, 300, 260, P["beyaz"], rx=14, sw=3), silhuet(n, 190, y + 10, 280, 240, RENK[n]))
        for l in range(3): s.ekle(line(540, y + 60 + l * 80, 1440, y + 60 + l * 80, sw=3, color=P["gri"]))
        s.etiket_bandi(530, y + 10, 920, 240)
    kaydet(s, OUT, K + "V17")

def V18():  # Kütüphanede doğrulama: Can tablet, Elif ansiklopedi, balon
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_kutuphane", [("can_yan_duz", 520, 470), ("elif_yan_duz", 1080, 450, True)], y=y)
    s.ekle(f'<g transform="translate(590,560) rotate(-8)">' + tablet(0, 0, 110, 78, ekran="gunes_site") + "</g>", ansiklopedi(900, 540, 100, 92))
    s.ekle(balon(60, 30, 720, 220, 520, 400, P["acik_mavi"]), balon(840, 30, 720, 220, 1080, 420, P["acik_sari"]))
    s.etiket_bandi(80, 50, 680, 180).etiket_bandi(860, 50, 680, 180)
    kaydet(s, OUT, K + "V18")

def V19():  # Batı komşuları yakın harita: Yunanistan, Bulgaristan ve Trakya; 3 işaret
    s = Sahne(1600, 1000); bb = (20.0, 36.8, 30.5, 43.6)
    pr = bolge(s, 20, 20, 1560, 880, lambda n: RENK[n] if n in ("Greece", "Bulgaria") else "#E4E4DE", bb=bb)
    for lon, lat in ((22.3, 39.8), (25.0, 42.6), (27.1, 41.4)):
        x, y = pr(lon, lat); s.ekle(isaret(x, y, 28))
    s.ekle(pusula_gulu(1500, 100, 55)); s.etiket_bandi(20, 910, 1560, 80)
    kaydet(s, OUT, K + "V19")

def V20():  # Güney ve doğu komşuları yakın harita: Suriye, Irak, İran; 3 işaret
    s = Sahne(1600, 1000); bb = (34.5, 30.0, 50.5, 39.8)
    pr = bolge(s, 20, 20, 1560, 880, lambda n: RENK[n] if n in ("Syria", "Iraq", "Iran") else "#E4E4DE", bb=bb)
    for lon, lat in ((38.4, 35.0), (43.6, 33.3), (48.5, 34.5)):
        x, y = pr(lon, lat); s.ekle(isaret(x, y, 28))
    s.ekle(pusula_gulu(1500, 100, 55)); s.etiket_bandi(20, 910, 1560, 80)
    kaydet(s, OUT, K + "V20")

if __name__ == "__main__":
    for a in (sys.argv[1:] or [f"V{i:02d}" for i in range(1, 15)]): globals()[a]()
