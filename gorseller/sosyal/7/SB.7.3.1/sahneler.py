"""SB.7.3.1 · Osmanlı Devleti'nin cihan devleti hâline gelmesini sağlayan politikalar — görseller (yazısız, gerçek kişi yok)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
from harita import _sh
from tarih_ogeleri import sikke
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.7.3.1_"
U = ulkeler()
C = {"bursa": (29.06, 40.19), "istanbul": (28.97, 41.01), "edirne": (26.56, 41.68), "preveze": (20.75, 38.95), "rodos": (28.2, 36.4), "halep": (37.16, 36.2),
     "kahire": (31.2, 30.0), "cezayir": (3.06, 36.75), "budin": (19.04, 47.5), "tebriz": (46.3, 38.08), "basra": (47.8, 30.5), "kefe": (35.38, 45.03)}
BB = (-2, 26, 52, 50)

def genis(s, x, y, w, h, renkf, bb=BB, kid="g"):
    pr = Proj(bb, x, y, w, h, pay=0.0); g = [rect(x, y, w, h, A["deniz"], sw=0)]
    for n, geo in U.items():
        b = bbox_of([geo])
        if b[2] > bb[0] - 10 and b[0] < bb[2] + 10 and b[3] > bb[1] - 10 and b[1] < bb[3] + 10: g.append(sekil(geo, pr, renkf(n), sw=1))
    s.ekle(kirp(f"{kid}{x}{y}", x, y, w, h, "\n".join(g)), cerceve(x, y, w, h, renk=P["koyu_gri"], sw=3))
    return pr

E1 = {"Turkey"}; E2 = {"Bulgaria", "Greece", "North Macedonia", "Macedonia", "Serbia", "Albania", "Kosovo", "Montenegro", "Bosnia and Herz."}
E3 = {"Egypt", "Syria", "Lebanon", "Israel", "Palestine", "Jordan", "Iraq", "Hungary", "Cyprus", "N. Cyprus"}

RUMELI = [(26.3, 40.0), (23.5, 40), (24.3, 37.9), (23.2, 36.3), (21.4, 36.5), (19.9, 39.4), (19.0, 41.8), (16.3, 43.9), (16.3, 45.1), (19.2, 45.0), (21.5, 44.8), (24.5, 43.9), (28.8, 44.3), (28.6, 42), (29.15, 41.35), (28.98, 41.0), (27.4, 40.75)]
def rumeli(): return bolge(RUMELI, 0.15).difference(anadolu())
def erken_anadolu():
    """1. dönem: Anadolu'nun batısı ve ortası (temsilî); doğusu 3. döneme kalır."""
    return bolge([p for p in ANADOLU if p[0] <= 35.3 or p[0] < 35.5] [:11] + [(37.0, 41.0), (36.6, 39.3), (35.2, 37.8), (33.6, 36.9)] + [(32.3, 35.8), (30, 35.8), (27.9, 36.3), (27.0, 36.8), (26.2, 38.1), (25.9, 39.2)], 0.12, cikar=("Greece",))
def V01():  # Yayılış aşamaları (temsilî, bugünkü sınırlar yok): Batı ve Orta Anadolu turuncu, Balkanlar sarı, Macaristan, Suriye, Irak ve Mısır yeşil
    s = Sahne(1600, 1000)
    ucuncu = bolge([(37.2, 41.6), (41.5, 41.9), (43.6, 40.8), (44.2, 38.5), (45.4, 36), (46, 34), (48.3, 30.2), (46, 29.6), (42, 31.2), (38, 31), (35.2, 29.3), (34.2, 27.8), (35.4, 24), (25, 24), (25, 32.2), (32, 31.8), (34.2, 32), (35.6, 35.6), (33.4, 36.3), (33.0, 37.3), (34.6, 38.5), (34.8, 41.8)], 0.2).union(_sh(U["Cyprus"])).union(_sh(U["N. Cyprus"])).difference(erken_anadolu())
    macar = bolge([(17, 46.4), (18.8, 45.7), (21, 46), (22.3, 47.6), (20.5, 48.4), (18, 47.9)], 0.3)
    pr = tarihi(s, 20, 20, 1560, 880, BB, [(ucuncu, "#B9D99B"), (macar, "#B9D99B"), (rumeli(), "#F7C948"), (erken_anadolu(), A["vurgu"])], kid="g")
    for i, c in enumerate([A["vurgu"], "#F7C948", "#B9D99B"]): s.ekle(rect(60 + i * 500, 920, 90, 56, c, rx=8, sw=3)); s.etiket_bandi(160 + i * 500, 920, 320, 56)
    s.ekle(pusula_gulu(1510, 100, 45)); kaydet(s, OUT, K + "V01")

def gulle(x, y, r=40):
    o = ""
    for (dx, dy) in ((-r * 1.05, 0), (r * 1.05, 0), (0, -r * 0.95)):
        o += circle(x + dx, y + dy, r, "#4A4D52", sw=3) + circle(x + dx - r * 0.3, y + dy - r * 0.3, r * 0.22, "#7A7E86", sw=0)
    return o

def kutuk(x, y, n=6, ara=70):
    return "".join(f'<ellipse cx="{x+i*ara}" cy="{y-i*ara*0.45}" rx="16" ry="16" fill="#8C6A3E" stroke="{P["kontur"]}" stroke-width="2"/>' for i in range(n))

def V02():  # Gemilerin karadan yürütülmesi: yamaçta kütükler üzerinde gemi, arkada surlar, aşağıda haliç
    s = Sahne(1600, 900)
    zemin = f'<path d="M0,900 L0,640 L900,360 L1600,560 L1600,900 Z" fill="#9CCB86" stroke="{P["kontur"]}" stroke-width="3"/>' + f'<path d="M1100,620 Q1350,600 1600,640 L1600,900 L1050,900 Z" fill="{A["deniz"]}"/>'
    dizi_sahne(s, "ap_dag", [], y=860, bant=False, ek=[zemin, kutuk(200, 640, 8, 80)])
    s.ekle(f'<g transform="rotate(-22 520 470)">' + k("osmanli_gemi", 520, 520, 300) + "</g>", k("kale_surlari", 1400, 560, 300), k("osmanli_gemi", 1250, 720, 160))
    s.etiket_bandi(20, 910, 1560, 80) if False else None
    kaydet(s, OUT, K + "V02")

def V03():  # İskân: Anadolu'dan Rumeli'ye oklar, köy evi simgeleri
    s = Sahne(1600, 1000); pr = tarihi(s, 20, 20, 1560, 880, (17, 35, 38, 46), [(rumeli(), "#F7D9B5"), (anadolu(), A["vurgu"])], kid="i")
    for (a, b), (c, d) in [((31, 39.5), (24.5, 42.4)), ((33, 40.2), (22.3, 41.5)), ((29, 38.6), (21.5, 40.2))]:
        X1, Y1 = pr(a, b); X2, Y2 = pr(c, d); s.ekle(ok(X1, Y1, X2, Y2, P["kirmizi"], 7, 28), k("koy_evi", X2, Y2 - 10, 60))
    s.ekle(isaret(*pr(*C["edirne"]), 18, P["sari"]), isaret(*pr(*C["bursa"]), 18, P["sari"]), pusula_gulu(1510, 100, 45))
    s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V03")

def V04():  # Tımar döngüsü: kale (devlet) → tarla (toprak) → çiftçi (vergi/üretim) → asker (sipahi) → kale
    s = Sahne(1600, 1100); cx, cy, R = 800, 540, 360
    nok = [(cx, cy - R, "kale_surlari"), (cx + R, cy, "bugday_tarla"), (cx, cy + R, "ciftci_on_duz"), (cx - R, cy, "gm_atli_sipahi")]
    for i, (x, y, ad) in enumerate(nok):
        x2, y2, _ = nok[(i + 1) % 4]
        s.ekle(f'<path d="M{f(x+(x2-x)*0.3)},{f(y+(y2-y)*0.3)} Q{f((x+x2)/2+(x+x2-2*cx)*0.25)},{f((y+y2)/2+(y+y2-2*cy)*0.25)} {f(x+(x2-x)*0.7)},{f(y+(y2-y)*0.7)}" stroke="{P["koyu_gri"]}" stroke-width="7" fill="none"/>')
        s.ekle(ok(x + (x2 - x) * 0.66, y + (y2 - y) * 0.66 + (y + y2 - 2 * cy) * 0.04, x + (x2 - x) * 0.72, y + (y2 - y) * 0.72, P["koyu_gri"], 7, 28))
        s.ekle(daire_ikon(x, y, 130, ad, ["#FCE8CF", "#FFF2C6", "#E3F1DA", "#DCEBF7"][i]))
    s.etiket_bandi(cx - 160, cy - 40, 320, 80); kaydet(s, OUT, K + "V04")

def V05():  # Akdeniz'de deniz gücü: Osmanlı gemisi simgeleri ve işaretler (Preveze, Rodos, Cezayir, Kıbrıs)
    s = Sahne(1600, 900); pr = genis(s, 20, 20, 1560, 780, lambda n: A["kara"], bb=(-6, 29, 38, 46), kid="a")
    for ad in ("preveze", "rodos", "cezayir"):
        X, Y = pr(*C[ad]); s.ekle(isaret(X, Y, 18, P["sari"]))
    s.ekle(isaret(*pr(33.2, 35.1), 18, P["sari"]))
    for (lo, la) in [(18, 36), (8, 38.5), (25, 34.8), (33, 33.6)]:
        X, Y = pr(lo, la); s.ekle(k("osmanli_gemi", X, Y, 70))
    s.etiket_bandi(20, 820, 1560, 70); kaydet(s, OUT, K + "V05")

def V06():  # Ticaret yolları: İpek yolu (kırmızı) Tebriz-Bursa-İstanbul; Baharat yolu (mavi) Basra-Halep / Kahire; kervansaraylar
    s = Sahne(1600, 1000); pr = genis(s, 20, 20, 1560, 880, lambda n: A["kara"], bb=(20, 26, 58, 46), kid="t")
    ipek = [(58, 37.2), (53.5, 36.5), (49.5, 36.9), C["tebriz"], (40, 39.9), (35.5, 39.5), C["bursa"], C["istanbul"]]
    bah = [(57, 27), C["basra"], (44, 33.3), C["halep"], (36.1, 36.6)]
    for yol_, c in ((ipek, P["kirmizi"]), (bah, P["mavi"])):
        pts = [pr(*p) for p in yol_]
        s.ekle('<path d="M' + " L".join(f"{f(a)},{f(b)}" for a, b in pts) + f'" stroke="{c}" stroke-width="7" stroke-dasharray="18 10" fill="none"/>')
    X1, Y1 = pr(34, 29.5); X2, Y2 = pr(*C["kahire"]); s.ekle(f'<path d="M{f(pr(35.3,26.4)[0])},{f(pr(35.3,26.4)[1])} L{f(X1)},{f(Y1)} L{f(X2)},{f(Y2)}" stroke="{P["mavi"]}" stroke-width="7" stroke-dasharray="18 10" fill="none"/>')
    for p in (C["bursa"], C["halep"], C["tebriz"], (40, 39.9)): X, Y = pr(*p); s.ekle(k("kervansaray", X, Y - 8, 55))
    s.ekle(pusula_gulu(1510, 100, 45)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V06")

def V07():  # Çarşıda farklı esnaf: tezgâhta halı, çini, kumaş; esnaf ve alıcılar
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_sokak", [("kervansaray", 800, 520), ("esnaf_yan_duz", 300, 520), ("nine_yan_duz", 520, 480, True), ("esnaf_on_duz", 1150, 520), ("dede_yan_duz", 1400, 500, True)], y=870)
    s.ekle(rect(200, 690, 260, 28, "#B98E5A", rx=6, sw=3), k("hali", 330, 690, 90), rect(1020, 690, 260, 28, "#B98E5A", rx=6, sw=3), k("cini_tabak", 1150, 690, 80))
    kaydet(s, OUT, K + "V07")

def V08():  # Ahilik/lonca basamakları: çırak (Ali) → kalfa (işçi) → usta (esnaf)
    s = Sahne(1600, 900)
    for i, (ad, h) in enumerate([("ali_on_duz", 380), ("baba_on_duz", 470), ("esnaf_on_duz", 500)]):
        x = 280 + i * 520; top = 820 - i * 150
        s.ekle(rect(x - 220, top, 440, 900 - top, ["#E3F1DA", "#FFF2C6", "#FCE8CF"][i], sw=3), k(ad, x, top, h))
        s.etiket_bandi(x - 200, top + 20, 400, 60)
        if i < 2: s.ekle(ok(x + 120, top - 200, x + 330, top - 330, P["koyu_gri"], 7, 26))
    kaydet(s, OUT, K + "V08")

def V09():  # Zaman şeridi: 1299, 1326, 1453, 1517, 1538 — simgeler kale, kervansaray, top mermisi, cami, gemi
    s = Sahne(1600, 760); y = 400
    s.ekle(ok(30, y, 1570, y, P["koyu_gri"], 8, 30))
    for i, ad in enumerate(["kale_surlari", "kervansaray", "GULLE", "cami_dis", "osmanli_gemi"]):
        x = 180 + i * 300
        s.ekle(circle(x, y, 18, P["kirmizi"], sw=3), circle(x, y - 170, 115, P["acik_sari"], sw=3) + gulle(x, y - 160, 32) if ad == "GULLE" else daire_ikon(x, y - 170, 115, ad, P["acik_sari"]))
        s.etiket_bandi(x - 100, y + 40, 200, 55); s.etiket_bandi(x - 135, y + 110, 270, 170)
    kaydet(s, OUT, K + "V09")

def V10():  # Kavram haritası: merkez kale; iskân (köy evi), tımar (tarla), donanma (gemi), ticaret (kervansaray), boş
    s = Sahne(1600, 1100); cx, cy = 800, 560
    s.ekle(daire_ikon(cx, cy, 150, "kale_surlari", P["acik_sari"]))
    import math
    for i, ad in enumerate(["koy_evi", "bugday_tarla", "osmanli_gemi", "kervansaray", None]):
        a = math.radians(-90 + i * 72); X, Y = cx + 400 * math.cos(a), cy + 400 * math.sin(a)
        s.ekle(line(cx + 150 * math.cos(a), cy + 150 * math.sin(a), X - 110 * math.cos(a), Y - 110 * math.sin(a), sw=5, color=P["koyu_gri"]))
        s.ekle(daire_ikon(X, Y, 110, ad, "#E3F1DA") if ad else circle(X, Y, 110, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V10")

def V11():  # Politika türleri sınıflama: 8 kart + 3 kutu (askerî, ekonomik, sosyal)
    s = Sahne(1600, 1250)
    ic = ["osmanli_gemi", "GULLE", "kervansaray", None, "koy_evi", "parsomen", "kale_surlari", "bugday_tarla"]
    for i, ad in enumerate(ic):
        x = 30 + (i % 4) * 390; y = 30 + (i // 4) * 370
        g = sikke(x + 140, y + 170, 70) + sikke(x + 240, y + 200, 60, "#C9CCD2") if ad is None else gulle(x + 180, y + 200, 45) if ad == "GULLE" else k(ad, x + 180, y + 300, min(220, 300 / oran(ad)))
        s.ekle(rect(x, y, 360, 340, P["beyaz"], rx=18, sw=3), g, circle(x + 40, y + 40, 24, P["beyaz"], sw=3))
    for j, c in enumerate(["#DCEBF7", "#FFF2C6", "#E3F1DA"]):
        s.ekle(renkli_kutu(30 + j * 520, 800, 500, 420, c)); s.etiket_bandi(50 + j * 520, 810, 460, 60)
    kaydet(s, OUT, K + "V11")

def V12():  # Kaynak incelemesi: masada eski harita rulosu, belge, sikke; Defne ve Emre
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_kutuphane", [("defne_yan_oturan", 400, 400), ("emre_yan_oturan", 1200, 400, True)], y=880)
    s.ekle(rect(500, 600, 600, 30, "#B98E5A", rx=6, sw=3), rect(530, 630, 26, 250, "#8C6239", sw=2), rect(1044, 630, 26, 250, "#8C6239", sw=2))
    s.ekle(k("harita_rulo", 650, 605, 70), k("parsomen", 830, 605, 110), sikke(960, 580, 34))
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for fn in (V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12):
        try: fn()
        except Exception as e: import traceback; traceback.print_exc(); print("HATA", fn.__name__, e)
