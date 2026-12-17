"""SB.6.3.3 · İslamiyet'in kabulüyle Türklerin sosyal ve kültürel hayatındaki değişim — görseller (yazısız, gerçek kişi yok)."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
from tarih_ogeleri import stel, sikke
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.6.3.3_"
U = ulkeler()
S = {"talas": (72.2, 42.5), "kasgar": (75.99, 39.47), "balasagun": (75.2, 42.75), "buhara": (64.4, 39.8), "semerkant": (66.97, 39.65), "gazne": (68.42, 33.55),
     "bagdat": (44.4, 33.3), "merv": (61.8, 37.6), "rey": (51.4, 35.6), "nisabur": (58.8, 36.2), "konya": (32.5, 37.9)}

def bolge(s, x, y, w, h, bb, kid):
    pr = Proj(bb, x, y, w, h, pay=0.0); g = [rect(x, y, w, h, A["deniz"], sw=0)]
    for n, geo in U.items():
        b = bbox_of([geo])
        if b[2] > bb[0] - 10 and b[0] < bb[2] + 10 and b[3] > bb[1] - 10 and b[1] < bb[3] + 10: g.append(sekil(geo, pr, A["kara"], sw=1))
    s.ekle(kirp(f"{kid}{x}{y}", x, y, w, h, "\n".join(g)), cerceve(x, y, w, h, renk=P["koyu_gri"], sw=3))
    return pr

def V01():  # Orta Asya: Talas (kırmızı), Kaşgar, Balasagun, Buhara, Semerkant, Gazne, Bağdat
    s = Sahne(1600, 1000); pr = bolge(s, 20, 20, 1560, 880, (40, 28, 85, 50), "a")
    for ad in ("kasgar", "balasagun", "buhara", "semerkant", "gazne", "bagdat"):
        X, Y = pr(*S[ad]); s.ekle(isaret(X, Y, 20, P["sari"]))
    X, Y = pr(*S["talas"]); s.ekle(circle(X, Y, 26, P["kirmizi"], sw=3))
    s.ekle(pusula_gulu(1510, 100, 45)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V01")

def kumbet(x, y, w):
    """Selçuklu kümbeti: kaide, çokgen gövde, saçak, konik külah."""
    bh = w * 1.0; o = rect(x - w * 0.58, y - w * 0.12, w * 1.16, w * 0.12, "#BFA27A", sw=3)
    y0 = y - w * 0.12
    o += rect(x - w / 2, y0 - bh, w, bh, "#D8B37E", sw=3)
    for t in (-0.25, 0.25): o += line(x + t * w, y0 - bh, x + t * w, y0, sw=2.5, color="#A57A48")
    o += rect(x - w * 0.55, y0 - bh - w * 0.08, w * 1.1, w * 0.08, "#C49A62", sw=3)
    o += path(f"M{x-w*0.55},{y0-bh-w*0.08} L{x},{y0-bh-w*0.75} L{x+w*0.55},{y0-bh-w*0.08} Z", "#8E7A66", sw=3)
    o += path(f"M{x-w*0.09},{y0-bh*0.35} L{x-w*0.09},{y0-bh*0.62} Q{x},{y0-bh*0.75} {x+w*0.09},{y0-bh*0.62} L{x+w*0.09},{y0-bh*0.35} Z", "#6B5B4B", sw=2.5)
    return o

def kurgan(x, y, w):
    return path(f"M{x-w/2},{y} Q{x},{y-w*0.6} {x+w/2},{y} Z", "#B9A07A", sw=3) + path(f"M{x-w*0.05},{y-w*0.28} L{x+w*0.05},{y-w*0.28} L{x+w*0.04},{y-w*0.42} L{x-w*0.04},{y-w*0.42} Z", "#8A8A84", sw=2)

def V02():  # Önce/sonra tablosu: 4 satır; sol eski (taş yazıt, otağ, koyun-çadır, ?) sağ yeni (kitap, cami, kervansaray, boş)
    s = Sahne(1600, 1250); x0, y0, cw, rh = 200, 40, 560, 290
    sol = [lambda x, y: stel(x, y + 110, 150, 230), lambda x, y: parca("gm_kece_otag", x, y + 120, yukseklik=230),
           lambda x, y: parca("kamp_cadiri", x, y + 110, yukseklik=180), lambda x, y: kurgan(x, y + 100, 320)]
    sag = [lambda x, y: parca("kitap_acik", x, y + 90, yukseklik=170), lambda x, y: parca("gm_selcuklu_cami", x, y + 120, yukseklik=240),
           lambda x, y: parca("kervansaray", x, y + 110, yukseklik=200), None]
    for i in range(4):
        y = y0 + i * rh
        s.ekle(rect(x0, y, cw, rh - 20, "#FCE8CF", rx=16, sw=3), sol[i](x0 + cw / 2, y + rh / 2 - 10), ok(x0 + cw + 20, y + rh / 2 - 10, x0 + cw + 180, y + rh / 2 - 10, P["koyu_gri"], 7, 26))
        s.ekle(rect(x0 + cw + 200, y, cw, rh - 20, "#E3F1DA", rx=16, sw=3) + (sag[i](x0 + cw + 200 + cw / 2, y + rh / 2 - 10) if sag[i] else ""))
        s.ekle(circle(110, y + rh / 2 - 10, 32, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V02")

def kitap_kapak(x, y, w, h, renk, motif):
    o = rect(x, y, w, h, renk, rx=8, sw=3) + rect(x + 14, y + 14, w - 28, h - 28, "none", rx=4, sw=2)
    cx, cy = x + w / 2, y + h / 2
    if motif == 0: o += circle(cx, cy, w * 0.25, "#E1B74C", sw=2.5) + circle(cx, cy, w * 0.12, renk, sw=2)
    elif motif == 1: o += poly([(cx, cy - w * 0.3), (cx + w * 0.25, cy), (cx, cy + w * 0.3), (cx - w * 0.25, cy)], "#E1B74C", sw=2.5)
    else: o += rect(cx - w * 0.22, cy - w * 0.22, w * 0.44, w * 0.44, "#E1B74C", rx=6, sw=2.5) + circle(cx, cy, w * 0.1, renk, sw=2)
    return o + rect(x, y, 22, h, "#00000022", sw=0)

def V03():  # Üç eser kapağı (Kutadgu Bilig, Divanü Lügati't-Türk, Atabetü'l-Hakayık temsilî; yazısız) + eser-amaç eşleme için 3 boş kutu
    s = Sahne(1600, 900)
    for i, (r, m) in enumerate((("#8E3B2E", 0), ("#2F5D7C", 1), ("#3F6B3A", 2))):
        x = 130 + i * 500; s.ekle(kitap_kapak(x, 60, 340, 460, r, m), circle(x + 40, 100, 26, P["beyaz"], sw=3))
        s.etiket_bandi(x - 40, 560, 420, 70); s.ekle(bos_kutu(x - 40, 660, 420, 200))
    kaydet(s, OUT, K + "V03")

def V04():  # Zaman şeridi: 751, 840, ~940, 1040 (bantlar boş); simgeler kale, kitap, cami, kervansaray
    s = Sahne(1600, 760); y = 400
    s.ekle(ok(40, y, 1560, y, P["koyu_gri"], 8, 30))
    ik = ["kale_surlari", "eski_kitap", "cami_dis", "kervansaray"]
    for i, ad in enumerate(ik):
        x = 220 + i * 370; s.ekle(circle(x, y, 18, P["kirmizi"], sw=3), daire_ikon(x, y - 180, 120, ad, P["acik_sari"]))
        s.etiket_bandi(x - 110, y + 40, 220, 55); s.etiket_bandi(x - 165, y + 110, 330, 170)
    kaydet(s, OUT, K + "V04")

def V05():  # İki panel: bozkırda otağ obası → kentte cami, kervansaray, medrese
    s = Sahne(1600, 700)
    panel(s, 20, 20, 770, 520, [k("sultan_cadiri", 230, 470, 280), k("kamp_cadiri", 500, 470, 150), k("koyun", 660, 480, 90)], arka="ap_tarla")
    panel(s, 810, 20, 770, 520, [k("kervansaray", 210, 470, 230), k("cami_dis", 560, 470, 330)], arka="ap_sehir")
    s.ekle(ok(760, 280, 840, 280, P["koyu_gri"], 8, 28), circle(65, 65, 28, P["beyaz"], sw=3), circle(855, 65, 28, P["beyaz"], sw=3))
    s.etiket_bandi(20, 560, 770, 120); s.etiket_bandi(810, 560, 770, 120); kaydet(s, OUT, K + "V05")

def V06():  # Kaynak kartları: yazıtlı taş, kitap, sikke, kervansaray, çini, kümbet — yazılı/yazısız ayrımı için 2 kutu
    s = Sahne(1600, 1250)
    ic = [lambda x, y: stel(x, y + 130, 130, 250), lambda x, y: parca("eski_kitap", x, y + 110, yukseklik=200), lambda x, y: sikke(x - 40, y, 70) + sikke(x + 60, y + 30, 60, "#C9CCD2"),
          lambda x, y: parca("kervansaray", x, y + 110, yukseklik=190), lambda x, y: parca("gm_luster_tabak", x, y, yukseklik=210, capa="merkez"), lambda x, y: parca("gm_kumbet", x, y + 150, yukseklik=230)]
    for i, fn in enumerate(ic):
        x = 30 + (i % 3) * 520; y = 30 + (i // 3) * 370
        s.ekle(rect(x, y, 500, 340, P["beyaz"], rx=18, sw=3), fn(x + 250, y + 170), circle(x + 40, y + 40, 24, P["beyaz"], sw=3))
    s.ekle(renkli_kutu(80, 800, 680, 400, "#DCEBF7"), renkli_kutu(840, 800, 680, 400, "#FCE8CF"))
    s.etiket_bandi(100, 810, 640, 60); s.etiket_bandi(860, 810, 640, 60); kaydet(s, OUT, K + "V06")

def V07():  # Sınıfta tartışma: üç öğrenci, üç boş balon
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_sinif", [("zeynep_on_gosteren", 320, 430), ("emre_on_duz", 800, 440), ("defne_yan_duz", 1280, 420, True)], y=880)
    s.ekle(balon(80, 60, 420, 220, 320, 400), balon(590, 40, 420, 220, 800, 390), balon(1100, 60, 420, 220, 1270, 410))
    kaydet(s, OUT, K + "V07")

def V08():  # Neden-sonuç: merkez (cami simgesi) → 4 sonuç kutusu (kitap, kervansaray, hat, boş)
    s = Sahne(1600, 1000); cx, cy = 800, 500
    s.ekle(daire_ikon(cx, cy, 150, "cami_dis", P["acik_sari"]))
    for (X, Y, ad) in [(250, 200, "kitap_acik"), (1350, 200, "kervansaray"), (250, 800, "hat_cerceve"), (1350, 800, None)]:
        s.ekle(ok(cx + (X - cx) * 0.25, cy + (Y - cy) * 0.35, X + (cx - X) * 0.28, Y + (cy - Y) * 0.4, P["koyu_gri"], 6, 22))
        s.ekle(kutu_ikon(X - 200, Y - 130, 400, 260, ad, "#E3F1DA") if ad else bos_kutu(X - 200, Y - 130, 400, 260))
    kaydet(s, OUT, K + "V08")

def V09():  # Ticaret yolu: Semerkant-Buhara-Merv-Nişabur-Rey-Bağdat-Konya; kervansaray simgeleri
    s = Sahne(1600, 900); pr = bolge(s, 20, 20, 1560, 760, (25, 28, 75, 46), "y")
    yol_ = ["semerkant", "buhara", "merv", "nisabur", "rey", "bagdat", "konya"]
    pts = [pr(*S[a]) for a in yol_]
    s.ekle('<path d="M' + " L".join(f"{f(a)},{f(b)}" for a, b in pts) + f'" stroke="{P["kirmizi"]}" stroke-width="6" stroke-dasharray="18 10" fill="none"/>')
    for (X, Y) in pts: s.ekle(isaret(X, Y, 18, P["sari"]))
    for a, b in zip(pts[1::2], pts[2::2]):
        s.ekle(parca("kervansaray", (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 10, yukseklik=60))
    s.etiket_bandi(20, 800, 1560, 80); kaydet(s, OUT, K + "V09")

def V10():  # Otağ çadırı ↔ kümbet biçim benzerliği
    s = Sahne(1600, 800)
    s.ekle(rect(20, 20, 760, 560, "#EEF5FA", rx=18, sw=3), parca("gm_kece_otag", 400, 540, yukseklik=440),
           rect(820, 20, 760, 560, "#EEF5FA", rx=18, sw=3), parca("gm_kumbet", 1200, 545, yukseklik=470), circle(60, 60, 26, P["beyaz"], sw=3), circle(860, 60, 26, P["beyaz"], sw=3))
    s.etiket_bandi(20, 600, 760, 170); s.etiket_bandi(820, 600, 760, 170); kaydet(s, OUT, K + "V10")

def V11():  # Günümüze yansıma: iftar sofrası, bayram şekeri, ramazan pidesi, cami (2x2 kart)
    s = Sahne(1600, 1100)
    for i, ad in enumerate(["iftar_sofrasi", "bayram_sekeri", "ramazan_pidesi", "cami_dis"]):
        x = 30 + (i % 2) * 790; y = 30 + (i // 2) * 530
        s.ekle(rect(x, y, 750, 440, "#FFF6E8", rx=18, sw=3), parca(ad, x + 375, y + 400, yukseklik=min(330, 600 / oran(ad))), circle(x + 40, y + 40, 24, P["beyaz"], sw=3))
        s.etiket_bandi(x, y + 450, 750, 60)
    kaydet(s, OUT, K + "V11")

def V12():  # Sikke incelemesi: büyüteç altında iki sikke; Ali ve Elif masada
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_sinif", [("ali_yan_oturan", 420, 400), ("elif_yan_oturan", 1180, 400, True)], y=880,
               ek=[rect(500, 600, 600, 26, P["ahsap"], rx=6, sw=3), rect(530, 626, 24, 260, P["kahve"], sw=2), rect(1046, 626, 24, 260, P["kahve"], sw=2)])
    s.ekle(sikke(720, 570, 40), sikke(860, 580, 34, "#C9CCD2"), parca("buyutec", 800, 600, yukseklik=140))
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for fn in (V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12):
        try: fn()
        except Exception as e: import traceback; traceback.print_exc(); print("HATA", fn.__name__, e)
