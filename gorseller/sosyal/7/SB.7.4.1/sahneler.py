"""SB.7.4.1 · Türkiye Cumhuriyeti'nin temel nitelikleri (çözümler, sınıflandırır, yorumlar) — görseller (yazısız, gerçek kişi yok)."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.7.4.1_"
TAS = "#E3D5BC"; TAS2 = "#CDBB9B"

def g_olcek(x, y, sc, ic):
    return f'<g transform="translate({f(x)},{f(y)}) scale({sc}) translate({f(-x)},{f(-y)})">' + ic + "</g>"

def mahkeme(x, y, w):
    """Sütunlu adliye binası (temsilî), taban ortası (x, y)."""
    h = w * 0.62; o = rect(x - w / 2, y - 40, w, 40, TAS2, sw=3) + rect(x - w * 0.46, y - h, w * 0.92, h - 40, TAS, sw=3)
    for i in range(6):
        cx = x - w * 0.38 + i * w * 0.152; o += rect(cx - w * 0.03, y - h + 20, w * 0.06, h - 60, "#F4EEE2", sw=2.5)
    o += path(f"M{x-w*0.52},{y-h} L{x},{y-h-w*0.22} L{x+w*0.52},{y-h} Z", TAS2, sw=3)
    o += circle(x, y - h - w * 0.08, w * 0.06, "#E1B74C", sw=2.5)
    return o

def kilise(x, y, w):
    h = w * 0.7; o = rect(x - w / 2, y - h, w * 0.7, h, "#E8DCC8", sw=3)
    o += path(f"M{x-w*0.55},{y-h} L{x-w*0.15},{y-h-w*0.3} L{x+w*0.25},{y-h} Z", "#B5654A", sw=3)
    o += rect(x + w * 0.2, y - h * 1.5, w * 0.3, h * 1.5, "#E8DCC8", sw=3) + path(f"M{x+w*0.17},{y-h*1.5} L{x+w*0.35},{y-h*1.5-w*0.3} L{x+w*0.53},{y-h*1.5} Z", "#B5654A", sw=3)
    cx, cy = x + w * 0.35, y - h * 1.5 - w * 0.3
    o += line(cx, cy, cx, cy - w * 0.14, sw=5) + line(cx - w * 0.045, cy - w * 0.09, cx + w * 0.045, cy - w * 0.09, sw=5)
    o += path(f"M{x-w*0.25},{y} L{x-w*0.25},{y-h*0.4} Q{x-w*0.15},{y-h*0.55} {x-w*0.05},{y-h*0.4} L{x-w*0.05},{y} Z", "#8C6A3E", sw=3)
    o += circle(x - w * 0.15, y - h * 0.72, w * 0.07, "#9CC3E6", sw=2.5) + rect(x + w * 0.3, y - h * 1.15, w * 0.1, h * 0.25, "#9CC3E6", sw=2)
    return o

def havra(x, y, w):
    h = w * 0.75; o = rect(x - w / 2, y - h, w, h, "#E5E0D2", sw=3) + rect(x - w * 0.55, y - h - 30, w * 1.1, 30, "#C9C0A8", sw=3)
    o += path(f"M{x-w*0.3},{y-h-30} Q{x},{y-h-w*0.4} {x+w*0.3},{y-h-30} Z", "#8FB3C8", sw=3)
    for dx in (-0.32, 0.32):
        X = x + w * dx; o += path(f"M{X-w*0.08},{y-h*0.2} L{X-w*0.08},{y-h*0.65} Q{X},{y-h*0.8} {X+w*0.08},{y-h*0.65} L{X+w*0.08},{y-h*0.2} Z", "#9CC3E6", sw=2.5)
    o += path(f"M{x-w*0.11},{y} L{x-w*0.11},{y-h*0.45} Q{x},{y-h*0.62} {x+w*0.11},{y-h*0.45} L{x+w*0.11},{y} Z", "#8C6A3E", sw=3)
    o += circle(x, y - h * 0.78, w * 0.07, "#9CC3E6", sw=2.5)
    return o

def ibadethaneler(x, y, s=1):
    """Cami, kilise, havra yan yana (laiklik simgesi), taban ortası."""
    return k("cami_dis", x - 260 * s, y, 300 * s) + kilise(x + 30 * s, y, 200 * s) + havra(x + 280 * s, y, 190 * s)

def kabin(x, y, w=260, h=420):
    return rect(x - w / 2, y - h, w, h, "#D7DEE5", sw=3) + rect(x - w / 2 + 15, y - h + 20, w - 30, h - 40, "#7FA9C9", sw=2) + "".join(line(x - w / 2 + 40 + i * 45, y - h + 25, x - w / 2 + 40 + i * 45, y - 25, sw=2, color="#5D86A8") for i in range(5))

def V01():  # Seçim günü: oy kabini, masada şeffaf oy sandığı, sıra bekleyen seçmenler (demokratik devlet)
    s = Sahne(1600, 900)
    ek = [kabin(260, 860), masa_on(620, 640, 360), oy_sandigi(800, 640, 1.0)]
    dizi_sahne(s, "ap_sinif", [("anne_yan_duz", 1000, 520, True), ("dede_yan_duz", 1200, 510, True), ("nine_yan_duz", 1390, 480, True)], y=880, ek=ek)
    kaydet(s, OUT, K + "V01")

def V02():  # Önce/sonra: saltanat çadırı (tek kişinin yönetimi, temsilî) / meclis binası ve oy sandığı
    s = Sahne(1600, 760)
    panel(s, 20, 20, 770, 560, [k("sultan_cadiri", 385, 500, 330)], arka=None)
    panel(s, 810, 20, 770, 560, [k("eski_meclis", 330, 500, 300), oy_sandigi(640, 500, 0.9), turk_bayragi(80, 80, 120)], arka=None)
    s.ekle(circle(65, 65, 28, P["beyaz"], sw=3) if False else "", circle(855, 520, 0.1, P["beyaz"], sw=0))
    s.etiket_bandi(20, 600, 770, 140); s.etiket_bandi(810, 600, 770, 140); kaydet(s, OUT, K + "V02")

def V03():  # Hukuk devleti: solda anayasa kitabı, ortada büyük terazi, sağda adliye binası; 3 bant
    s = Sahne(1600, 820)
    for i, ic in enumerate([k("kitap_acik", 0, 0, 1), None, None]): pass
    kartlar = [lambda x, y: k("kitap_acik", x, y, 220), lambda x, y: k("esit_kollu_terazi", x, y, 380), lambda x, y: mahkeme(x, y, 400)]
    for i, fn in enumerate(kartlar):
        x = 30 + i * 520; s.ekle(rect(x, 30, 500, 640, "#F3F7FA", rx=18, sw=3), fn(x + 250, 560 if i != 0 else 470), circle(x + 40, 70, 24, P["beyaz"], sw=3)); s.etiket_bandi(x, 690, 500, 100)
    kaydet(s, OUT, K + "V03")

def V04():  # Laiklik: cami, kilise, havra aynı caddede; önde farklı insanlar yürüyor
    s = Sahne(1600, 900)
    ek = [rect(0, 640, 1600, 260, "#D9D4C8", sw=0), k("cami_dis", 330, 650, 460), kilise(820, 650, 330), havra(1300, 650, 320)]
    dizi_sahne(s, None, [("baba_yan_yuruyen" if False else "baba_yan_duz", 200, 400), ("anne_yan_duz", 640, 390, True), ("dede_yan_duz", 1080, 400), ("elif_yan_yuruyen", 1450, 300, True)], y=880, ek=[rect(0, 0, 1600, 900, "#DCEFFA", sw=0)] + ek, bant=False)
    s.etiket_bandi(20, 910, 1560, 70); kaydet(s, OUT, K + "V04")

def V05():  # Sosyal devlet: belediye önünde görevli yaşlıya yardım kolisi veriyor; ambulans, okul servisi
    s = Sahne(1600, 900)
    ek = [k("belediye", 330, 700, 420), k("ambulans", 1300, 860, 220), k("okul_servisi", 900, 640, 170)]
    dizi_sahne(s, "ap_sokak", [("isci_yan_gosteren", 560, 440), ("yardim_kolisi", 680, 120, False, 700), ("nine_yan_duz", 780, 420, True)], y=880, ek=ek, bant=False)
    s.etiket_bandi(20, 910, 1560, 70); kaydet(s, OUT, K + "V05")

def V06():  # Temel hak kartları: eğitim, sağlık, basın, seyahat, konut/mülkiyet, seçme-seçilme
    s = Sahne(1600, 1150)
    for i, ad in enumerate(["okul", "hastane", "gazete", "otobus", "mustakil_ev", "SANDIK"]):
        x = 30 + (i % 3) * 520; y = 30 + (i // 3) * 560
        ic = oy_sandigi(x + 250, y + 400, 1.4) if ad == "SANDIK" else k(ad, x + 250, y + 400, min(300, 420 / oran(ad)))
        s.ekle(rect(x, y, 500, 460, "#F3F7FA", rx=18, sw=3), ic, circle(x + 40, y + 40, 24, P["beyaz"], sw=3)); s.etiket_bandi(x, y + 470, 500, 60)
    kaydet(s, OUT, K + "V06")

def V07():  # Kavram haritası: merkezde Türk bayrağı; 6 dal (sandık, terazi, hastane, ibadethaneler, anayasa kitabı, boş)
    s = Sahne(1600, 1100); cx, cy = 800, 550
    kutular = [(60, 60), (620, 40), (1180, 60), (60, 760), (620, 800), (1180, 760)]
    ikon = ["SANDIK", "esit_kollu_terazi", "hastane", "IBADET", "kitap_acik", None]
    for (x, y), ad in zip(kutular, ikon):
        s.ekle(line(cx, cy, x + 180, y + 130, sw=5, color=P["koyu_gri"]))
    s.ekle(circle(cx, cy, 190, "#FFF6E8", sw=4), turk_bayragi(cx - 120, cy - 80, 240, direk=False))
    for (x, y), ad in zip(kutular, ikon):
        if ad is None: s.ekle(bos_kutu(x, y, 360, 260)); continue
        s.ekle(rect(x, y, 360, 260, "#E8F1F8", rx=20, sw=3))
        if ad == "SANDIK": s.ekle(oy_sandigi(x + 180, y + 235, 0.95))
        elif ad == "IBADET": s.ekle(g_olcek(x + 175, y + 235, 0.42, ibadethaneler(x + 180, y + 235)))
        else: s.ekle(k(ad, x + 180, y + 235, min(200, 300 / oran(ad))))
    kaydet(s, OUT, K + "V07")

def V08():  # Zaman şeridi: 1920 meclis, 1923 bayrak, 1924 anayasa kitabı, 1934 kadın seçmen + sandık, 1937 belge
    s = Sahne(1600, 760); y = 400
    s.ekle(ok(30, y, 1570, y, P["koyu_gri"], 8, 30))
    for i, ad in enumerate(["eski_meclis", "BAYRAK", "kitap_acik", "KADIN", "parsomen"]):
        x = 180 + i * 300; s.ekle(circle(x, y, 18, P["kirmizi"], sw=3))
        if ad == "BAYRAK": s.ekle(circle(x, y - 170, 115, P["acik_sari"], sw=3), turk_bayragi(x - 75, y - 220, 150, direk=False))
        elif ad == "KADIN": s.ekle(circle(x, y - 170, 115, P["acik_sari"], sw=3), k("anne_yan_duz", x - 35, y - 70, 190), oy_sandigi(x + 45, y - 75, 0.4))
        else: s.ekle(daire_ikon(x, y - 170, 115, ad, P["acik_sari"]))
        s.etiket_bandi(x - 100, y + 40, 200, 55); s.etiket_bandi(x - 135, y + 110, 270, 170)
    kaydet(s, OUT, K + "V08")

def V09():  # Sınıf başkanlığı seçimi: tahtada 3 aday rengi ve çetele (12, 9, 5); öğrenciler oy veriyor
    s = Sahne(1600, 900)
    tahta = rect(420, 90, 760, 380, "#2F5D50", rx=8, sw=5)
    for i, (c, n) in enumerate([(P["kirmizi"], 12), ("#3C6E9E", 9), ("#E1B74C", 5)]):
        Y = 140 + i * 110; tahta += circle(490, Y + 35, 32, c, sw=3) + cetele(560, Y, n, 70).replace('stroke="' + P["kontur"] + '"', 'stroke="#FFFFFF"')
    ek = [tahta, masa_on(1180, 640, 300), oy_sandigi(1330, 640, 0.9)]
    dizi_sahne(s, "ap_sinif", [("ali_yan_oturan", 200, 380), ("zeynep_yan_oturan", 430, 370), ("kerem_yan_duz", 1000, 440), ("ogrt_k_yan_duz", 1520, 520, True)], y=880, ek=ek)
    kaydet(s, OUT, K + "V09")

def V10():  # Sınıflandırma: 8 numaralı durum kartı + 4 renkli boş kutu
    s = Sahne(1600, 1200)
    ad = ["SANDIK", "esit_kollu_terazi", "hastane", "IBADET", "ambulans", "gazete", "okul", "yardim_kolisi"]
    for i, a in enumerate(ad):
        x = 30 + (i % 4) * 390; y = 30 + (i // 4) * 330
        s.ekle(rect(x, y, 370, 300, "#F3F7FA", rx=18, sw=3), circle(x + 36, y + 36, 22, P["beyaz"], sw=3))
        if a == "SANDIK": s.ekle(oy_sandigi(x + 185, y + 280, 1.1))
        elif a == "IBADET": s.ekle(g_olcek(x + 180, y + 280, 0.43, ibadethaneler(x + 185, y + 280)))
        else: s.ekle(k(a, x + 185, y + 280, min(220, 300 / oran(a))))
    for j, c in enumerate(["#CFE3F7", "#E3F1DA", "#FFF1C9", "#F6DCD6"]):
        x = 30 + j * 390; s.ekle(rect(x, 720, 370, 440, c, rx=18, sw=3)); s.etiket_bandi(x + 20, 740, 330, 60)
    kaydet(s, OUT, K + "V10")

def V11():  # Sınıf anketi: "en çok önemsenen nitelik" 10, 8, 6, 5, 3 — simgeler sandık, terazi, hastane, ibadethaneler, kitap
    s = Sahne(1600, 1000); x0, y0, w, h = 200, 60, 1300, 660; deg = [10, 8, 6, 5, 3]; renk = ["#E07A3F", "#F7C948", "#9CC3E6", "#B9D99B", "#C9B6E4"]
    for t in range(0, 13, 2):
        Y = y0 + h - h * t / 12; s.ekle(f'<path d="M{x0},{f(Y)} L{x0+w},{f(Y)}" stroke="#DDDDDD" stroke-width="2"/>'); s.etiket_bandi(x0 - 120, Y - 20, 100, 40)
    s.ekle(line(x0, y0 + h, x0 + w, y0 + h, sw=4), line(x0, y0, x0, y0 + h, sw=4))
    for i, v in enumerate(deg):
        bx = x0 + 70 + i * 250; bh = h * v / 12; ix, iy = bx + 70, y0 + h + 90
        s.ekle(rect(bx, y0 + h - bh, 140, bh, renk[i], sw=3), circle(ix, iy, 70, P["beyaz"], sw=3))
        a = ["SANDIK", "esit_kollu_terazi", "hastane", "IBADET", "kitap_acik"][i]
        if a == "SANDIK": s.ekle(oy_sandigi(ix, iy + 45, 0.42))
        elif a == "IBADET": s.ekle(g_olcek(ix, iy + 40, 0.17, ibadethaneler(ix, iy + 40)))
        else: s.ekle(parca(a, ix, iy, yukseklik=min(90, 100 / oran(a)), capa="merkez"))
    kaydet(s, OUT, K + "V11")

def V12():  # Tablo: satır simgeleri (sandık, terazi, hastane, ibadethaneler) × 2 boş sütun (nitelik, örnek)
    s = Sahne(1600, 1220); x0, y0, kw, cw, rh = 40, 40, 380, 570, 260
    s.ekle(rect(x0 + kw, y0, cw * 2, 100, "#FFF6E8", sw=3))
    for j in range(2): s.etiket_bandi(x0 + kw + j * cw + 20, y0 + 20, cw - 40, 60)
    for i, a in enumerate(["SANDIK", "esit_kollu_terazi", "hastane", "IBADET"]):
        yy = y0 + 100 + i * rh; s.ekle(rect(x0, yy, kw, rh, "#F3F7FA", sw=3)); bx, by = x0 + kw / 2, yy + rh - 20
        if a == "SANDIK": s.ekle(oy_sandigi(bx, by, 1.0))
        elif a == "IBADET": s.ekle(g_olcek(bx - 5, by, 0.44, ibadethaneler(bx, by)))
        else: s.ekle(k(a, bx, by, min(210, 300 / oran(a))))
        for j in range(2): s.ekle(rect(x0 + kw + j * cw, yy, cw, rh, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for fn in (V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12):
        try: fn()
        except Exception as e: import traceback; traceback.print_exc(); print("HATA", fn.__name__, e)
