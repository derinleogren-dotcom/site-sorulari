"""SB.7.2.1 · Küreselleşmenin insan ve toplum hayatındaki değişimi — görseller (yazısız)."""
import sys, os, json
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
from vektorkit.nesne import tablet
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.7.2.1_"
U = ulkeler()
SEH = {"ist": (29, 41), "ny": (-74, 40.7), "lon": (0, 51.5), "tokyo": (139.7, 35.7), "sao": (-46.6, -23.5), "sydney": (151.2, -33.9), "lagos": (3.4, 6.5), "sangay": (121.5, 31.2), "dubai": (55.3, 25.3)}

def dunya(s, x, y, w, h, kid="w", tr=True):
    pr = Proj((-170, -58, 190, 80), x, y, w, h, pay=0.0); g = [rect(x, y, w, h, A["deniz"], sw=0)]
    for n, geo in U.items(): g.append(sekil(geo, pr, A["vurgu"] if (tr and n == "Turkey") else A["kara"], sw=0.6))
    s.ekle(kirp(f"{kid}{x}{y}", x, y, w, h, "\n".join(g)), cerceve(x, y, w, h, renk=P["koyu_gri"], sw=3))
    return pr
DENIZ_YOL = {'lagos': [(29, 41), (28.9, 40.9), (27, 40.6), (26.3, 40.1), (25.5, 38.5), (24.5, 36.3), (20, 35.5), (14, 36.3), (10.5, 37.8), (5, 38.3), (0, 37.6), (-5.6, 35.95), (-10, 35), (-19, 22), (-20, 12), (-15, 7), (-8, 3.5), (3.4, 6.2)], 'sao': [(29, 41), (28.9, 40.9), (27, 40.6), (26.3, 40.1), (25.5, 38.5), (24.5, 36.3), (20, 35.5), (14, 36.3), (10.5, 37.8), (5, 38.3), (0, 37.6), (-5.6, 35.95), (-10, 35), (-20, 20), (-30, 0), (-36, -8), (-40, -20), (-46.3, -24.1)], 'sydney': [(29, 41), (28.9, 40.9), (27, 40.6), (26.3, 40.1), (25.5, 38.5), (26, 35.3), (32.3, 31.6), (32.5, 29.9), (34.5, 27), (39, 20), (43.4, 12.6), (51, 12.5), (65, 8), (80, 3), (95, -3), (105, -12), (112, -28), (115, -36), (130, -38), (145, -39.5), (151.4, -34.0)]}

def yay(a, b, renk, k=4, yuk=120):
    (x1, y1), (x2, y2) = a, b
    return f'<path d="M{f(x1)},{f(y1)} Q{f((x1+x2)/2)},{f(min(y1,y2)-yuk)} {f(x2)},{f(y2)}" stroke="{renk}" stroke-width="{k}" fill="none" stroke-dasharray="12 8"/>'

def V01():  # Dünya: İstanbul'dan büyük kentlere uçuş/deniz bağlantıları
    s = Sahne(1600, 900); pr = dunya(s, 20, 20, 1560, 780)
    o = pr(*SEH["ist"])
    for k_, c in (("ny", P["kirmizi"]), ("lon", P["kirmizi"]), ("tokyo", P["kirmizi"]), ("sao", P["mavi"]), ("sydney", P["mavi"]), ("lagos", P["mavi"]), ("sangay", P["kirmizi"])):
        if k_ in DENIZ_YOL:
            pts = [pr(*q) for q in DENIZ_YOL[k_]]
            s.ekle('<path d="M' + " L".join(f"{f(x)},{f(y)}" for x, y in pts) + f'" stroke="{c}" stroke-width="4" fill="none" stroke-dasharray="12 8" stroke-linejoin="round"/>')
        else: s.ekle(yay(o, pr(*SEH[k_]), c, 4, 90))
        s.ekle(isaret(*pr(*SEH[k_]), 14, P["sari"]))
    s.ekle(circle(*o, 14, P["kirmizi"], sw=3), k("ucak", 300, 120, 70), k("gemi", 1450, 760, 60))
    s.etiket_bandi(20, 815, 1560, 70); kaydet(s, OUT, K + "V01")

def V02():  # Bir telefonun parçaları farklı ülkelerden: haritadan telefona oklar
    s = Sahne(1600, 1000); pr = dunya(s, 20, 20, 1560, 640, tr=False)
    for k_, c in (("sangay", "#F7C948"), ("tokyo", "#9CC3E6"), ("ny", "#B9D99B"), ("lagos", "#F2B8B0"), ("ist", A["vurgu"])):
        X, Y = pr(*SEH[k_]); s.ekle(circle(X, Y, 20, c, sw=3), kesik(X, Y, 800, 760, P["gri"], 3))
    s.ekle(rect(620, 690, 360, 290, P["beyaz"], rx=20, sw=3), k("akilli_telefon", 800, 960, 250))
    kaydet(s, OUT, K + "V02")

def V03():  # Önce/sonra iletişim: mektup + kum saati / görüntülü konuşma telefonu
    s = Sahne(1600, 700)
    panel(s, 20, 20, 770, 520, [k("mektup", 250, 380, 200), k("kum_saati", 540, 420, 260)], arka=None)
    ekran = rect(250, 80, 300, 360, P["kontur"], rx=30, sw=3) + rect(265, 110, 270, 300, "#CFE3F7", sw=0) + k("elif_on_duz", 400, 405, 280)
    panel(s, 810, 20, 770, 520, [ekran, f'<path d="M600,250 l40,-30 M600,280 l60,0 M600,310 l40,30" stroke="{P["kirmizi"]}" stroke-width="6"/>'], arka=None)
    s.ekle(circle(65, 65, 28, P["beyaz"], sw=3), circle(855, 65, 28, P["beyaz"], sw=3))
    s.etiket_bandi(20, 560, 770, 120); s.etiket_bandi(810, 560, 770, 120); kaydet(s, OUT, K + "V03")

def V04():  # Markette dünya ürünleri: raf, Zeynep ve anne, sepet
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_market", [("market_rafi", 520, 600), ("anne_yan_duz", 1050, 540, True), ("zeynep_yan_duz", 1250, 430, True), ("alisveris_sepeti", 1420, 160)], y=880)
    for i, c in enumerate(["#F7C948", "#9CC3E6", "#B9D99B", "#F2B8B0", "#C9B6E4"]): s.ekle(rect(300 + i * 90, 180, 70, 50, c, rx=6, sw=2.5))
    kaydet(s, OUT, K + "V04")

def V05():  # İnternet erişimi olan hane oranı (yaklaşık, TÜİK): 2010 %42, 2015 %70, 2020 %91, 2024 %96
    s = Sahne(1600, 1000); x0, y0, w, h = 200, 60, 1300, 660; deg = [42, 70, 91, 96]
    for t in range(0, 101, 20):
        Y = y0 + h - h * t / 100; s.ekle(f'<path d="M{x0},{f(Y)} L{x0+w},{f(Y)}" stroke="#DDDDDD" stroke-width="2"/>'); s.etiket_bandi(x0 - 120, Y - 20, 100, 40)
    s.ekle(line(x0, y0 + h, x0 + w, y0 + h, sw=4), line(x0, y0, x0, y0 + h, sw=4))
    pts = []
    for i, v in enumerate(deg):
        X = x0 + 160 + i * 330; Y = y0 + h - h * v / 100; pts.append((X, Y)); s.etiket_bandi(X - 90, y0 + h + 20, 180, 60)
    s.ekle('<path d="M' + " L".join(f"{f(a)},{f(b)}" for a, b in pts) + f'" stroke="{P["mavi"]}" stroke-width="8" fill="none"/>')
    for X, Y in pts: s.ekle(circle(X, Y, 18, P["beyaz"], sw=4))
    kaydet(s, OUT, K + "V05")

def V06():  # Limanda konteyner gemisi ve kamyon
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_sahil", [("gemi", 620, 250, False, 545), ("kamyon", 1300, 300)], y=870, bant=False)
    s.etiket_bandi(20, 910, 1560, 80) if False else None
    kaydet(s, OUT, K + "V06")

def V07():  # Yiyecek kartları: pizza, sandviç, dondurma | ekmek, sebze tabağı, çay takımı
    s = Sahne(1600, 1150)
    for i, ad in enumerate(["pizza", "sandvic", "dondurma_koni", "ekmek", "sebze_tabak", "cay_takimi"]):
        x = 30 + (i % 3) * 520; y = 30 + (i // 3) * 560; ih = min(300, 400 / oran(ad))
        s.ekle(rect(x, y, 500, 460, "#FFF6E8", rx=18, sw=3), k(ad, x + 250, y + 400, ih), circle(x + 40, y + 40, 24, P["beyaz"], sw=3))
        s.etiket_bandi(x, y + 470, 500, 60)
    kaydet(s, OUT, K + "V07")

def V08():  # Uydu iletişimi: Dünya, uydu, sinyaller TV ve telefona
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#1F2A44", sw=0), k("dunya", 420, 800, 600) if "dunya" in D else "", k("uydu", 1150, 260, 220))
    for (x, y) in [(260, 380), (560, 420)]: s.ekle(f'<path d="M1080,280 L{x},{y}" stroke="{P["sari"]}" stroke-width="4" stroke-dasharray="14 10"/>', circle(x, y, 22, P["sari"], sw=3))
    s.ekle(tv(1150, 560, 300, 200), k("akilli_telefon", 1500, 800, 170))
    s.ekle(f'<path d="M1150,340 L1300,560" stroke="{P["sari"]}" stroke-width="4" stroke-dasharray="14 10"/>', f'<path d="M1200,330 L1500,630" stroke="{P["sari"]}" stroke-width="4" stroke-dasharray="14 10"/>')
    kaydet(s, OUT, K + "V08")

def V09():  # Sınır tanımayan sorun: fabrika dumanı bulutu birkaç ülkeye yayılıyor
    s = Sahne(1600, 1000); pr = Proj((5, 35, 45, 58), 20, 20, 1560, 880, pay=0.0); g = [rect(20, 20, 1560, 880, A["deniz"], sw=0)]
    for n, geo in U.items():
        b = bbox_of([geo])
        if b[2] > 0 and b[0] < 50 and b[3] > 30 and b[1] < 62: g.append(sekil(geo, pr, A["kara"], sw=1.2))
    s.ekle(kirp("eu", 20, 20, 1560, 880, "\n".join(g)), cerceve(20, 20, 1560, 880, renk=P["koyu_gri"], sw=3))
    s.ekle(k("fabrika", 520, 600, 200))
    for i, (x, y, r) in enumerate([(560, 380, 80), (700, 330, 110), (880, 300, 130), (1080, 300, 140), (1280, 330, 120)]):
        s.ekle(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#7A7A7A" fill-opacity="0.45"/>')
    s.ekle(ok(600, 360, 1350, 330, P["koyu_gri"], 6, 26)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V09")

def V10():  # Çevrim içi ders: tablette 4 karelik görüntülü görüşme, Can masada
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_salon", [("can_yan_oturan", 400, 420)], y=880, ek=[])
    s.ekle(rect(500, 600, 700, 30, "#B98E5A", rx=6, sw=3), rect(530, 630, 26, 250, "#8C6239", sw=2), rect(1144, 630, 26, 250, "#8C6239", sw=2))
    s.ekle(rect(620, 250, 520, 350, P["kontur"], rx=24, sw=3), rect(640, 270, 480, 310, "#F4F7FA", sw=0))
    for i, ad in enumerate(["ogrt_k_on_duz", "zeynep_on_duz", "emre_on_duz", "defne_on_duz"]):
        x = 650 + (i % 2) * 235; y = 280 + (i // 2) * 150
        s.ekle(rect(x, y, 225, 140, "#CFE3F7", sw=2), kirp(f"v{i}", x, y, 225, 140, k(ad, x + 112, y + 300, 330)))
    kaydet(s, OUT, K + "V10")

def V11():  # Kavram haritası: merkezde dünya küresi; ekonomi (gemi), iletişim (telefon), kültür (pizza), çevre (fabrika); her birine boş kutu
    s = Sahne(1600, 1000); cx, cy = 800, 500
    s.ekle(daire_ikon(cx, cy, 150, "dunya_kure", P["acik_sari"]))
    for (X, Y, ad, bx, by) in [(300, 200, "gemi", 60, 320), (1300, 200, "akilli_telefon", 1080, 320), (300, 800, "pizza", 60, 560), (1300, 800, "fabrika", 1080, 560)]:
        s.ekle(line(cx, cy, X, Y, sw=5, color=P["koyu_gri"]), daire_ikon(X, Y, 110, ad, "#E3F1DA"), bos_kutu(bx, by, 460, 110))
    s.ekle(daire_ikon(cx, cy, 150, "dunya_kure", P["acik_sari"]))
    kaydet(s, OUT, K + "V11")

def V12():  # Olumlu/olumsuz sınıflama: 6 kart + 2 kutu (yeşil, kırmızı)
    s = Sahne(1600, 1200)
    for i, ad in enumerate(["ucak", "akilli_telefon", "fabrika", "abur_cubur", "e_kitap", "gemi"]):
        x = 30 + (i % 3) * 520; y = 30 + (i // 3) * 370; ih = min(230, 380 / oran(ad))
        s.ekle(rect(x, y, 500, 340, P["beyaz"], rx=18, sw=3), k(ad, x + 250, y + 300, ih), circle(x + 40, y + 40, 24, P["beyaz"], sw=3))
    s.ekle(renkli_kutu(80, 800, 680, 360, "#E3F1DA"), renkli_kutu(840, 800, 680, 360, "#F8D8D2"), tik(140, 860, 0.6), carpi(900, 860, 0.6))
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for fn in (V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12):
        try: fn()
        except Exception as e: import traceback; traceback.print_exc(); print("HATA", fn.__name__, e)
