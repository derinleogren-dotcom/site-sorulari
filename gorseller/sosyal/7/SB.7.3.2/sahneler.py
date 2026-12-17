"""SB.7.3.2 · Değişen dünya dengeleri karşısında Osmanlı yenilikleri — görseller (yazısız, gerçek kişi yok)."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.7.3.2_"
U = ulkeler()

def baski_makinesi(x, y, s=1):
    """Ahşap el baskı makinesi (yandan, temsilî), y = zemin."""
    a = "#A57A48"; o = rect(x - 120 * s, y - 380 * s, 30 * s, 380 * s, a, sw=3) + rect(x + 90 * s, y - 380 * s, 30 * s, 380 * s, a, sw=3)
    o += rect(x - 140 * s, y - 400 * s, 280 * s, 30 * s, "#8C6239", sw=3) + rect(x - 140 * s, y - 170 * s, 280 * s, 30 * s, "#8C6239", sw=3)
    o += rect(x - 8 * s, y - 370 * s, 16 * s, 120 * s, "#6B6F75", sw=2) + rect(x - 80 * s, y - 250 * s, 160 * s, 40 * s, "#7A5A3A", sw=3)
    o += line(x, y - 330 * s, x + 150 * s, y - 360 * s, sw=10 * s, color="#4D3A12") + circle(x + 155 * s, y - 362 * s, 14 * s, "#4D3A12", sw=0)
    o += rect(x - 100 * s, y - 210 * s, 200 * s, 40 * s, "#F7F0DC", sw=2)
    return o

def lokomotif(x, y, h):
    """Buharlı lokomotif (yandan), alt-orta çapa; h = yükseklik."""
    s_ = h / 300; X = lambda v: x + v * s_; Y = lambda v: y - v * s_; L = lambda v: v * s_
    o = rect(X(-260), Y(230), L(330), L(130), "#2F3E4E", rx=L(40), sw=3)
    o += rect(X(70), Y(290), L(170), L(190), "#7A2E2E", sw=3) + rect(X(100), Y(260), L(80), L(60), "#CFE3F7", sw=2.5)
    o += rect(X(55), Y(305), L(200), L(22), "#2F3E4E", sw=3)
    o += path(f"M{X(-230)},{Y(230)} L{X(-250)},{Y(330)} L{X(-180)},{Y(330)} L{X(-200)},{Y(230)} Z", "#2F3E4E", sw=3)
    o += rect(X(-90), Y(270), L(60), L(40), "#E1B74C", rx=L(10), sw=2.5)
    o += f'<path d="M{X(-290)},{Y(40)} L{X(-260)},{Y(100)} L{X(-260)},{Y(40)} Z" fill="#9AA3AD" stroke="{P["kontur"]}" stroke-width="3"/>'
    o += rect(X(-280), Y(100), L(540), L(18), "#1E2730", sw=2)
    for wx, r in ((-200, 45), (-90, 70), (30, 70), (180, 45)): o += circle(X(wx), Y(r), L(r), "#B23A3A", sw=3) + circle(X(wx), Y(r), L(r * 0.25), "#2F3E4E", sw=2)
    o += line(X(-90), Y(70), X(30), Y(70), sw=L(10), color="#9AA3AD")
    for i, (dx, rr) in enumerate(((-215, 30), (-190, 42), (-150, 55))): o += circle(X(dx), Y(360 + i * 40), L(rr), "#D9D9D9", sw=2)
    return o

def medrese(x, y, w):
    h = w * 0.5; o = rect(x - w / 2, y - h, w, h, "#E3C79B", sw=3) + rect(x - w * 0.18, y - h * 1.25, w * 0.36, h * 1.25, "#D8B37E", sw=3)
    o += path(f"M{x-w*0.11},{y} L{x-w*0.11},{y-h*0.7} Q{x},{y-h*1.05} {x+w*0.11},{y-h*0.7} L{x+w*0.11},{y} Z", "#5B7FA6", sw=3)
    o += path(f"M{x+w*0.2},{y-h} A{w*0.14},{w*0.14} 0 0 1 {x+w*0.48},{y-h} Z", "#7FA9C9", sw=3)
    return o

OSM = ['Turkey', 'Syria', 'Iraq', 'Egypt', 'Greece', 'Bulgaria', 'Romania', 'Serbia', 'Bosnia and Herz.', 'Albania', 'North Macedonia', 'Montenegro', 'Kosovo', 'Lebanon', 'Israel', 'Palestine', 'Jordan', 'Cyprus', 'Hungary', 'Moldova', 'Kuwait']  # XVI-XVIII. yy Osmanlı toprakları (temsilî, bugünkü sınırlarla)

def V01():  # Coğrafi keşifler: eski yol (Osmanlı toprakları üzerinden, kırmızı) ve yeni deniz yolu (Afrika'nın güneyinden, mavi)
    s = Sahne(1600, 1000); pr = Proj((-25, -40, 95, 50), 20, 20, 1560, 880, pay=0.0); g = [rect(20, 20, 1560, 880, A["deniz"], sw=0)]
    for n, geo in U.items():
        b = bbox_of([geo])
        if b[2] > -35 and b[0] < 105 and b[3] > -50 and b[1] < 60: g.append(sekil(geo, pr, A["vurgu"] if n in OSM else A["kara"], sw=0.8))
    s.ekle(kirp("ck", 20, 20, 1560, 880, "\n".join(g)), cerceve(20, 20, 1560, 880, renk=P["koyu_gri"], sw=3))
    eski = [(77, 12), (58, 22), (48, 29), (38, 35), (30, 39), (20, 40), (12, 44), (2, 47)]
    yeni = [(77, 12), (60, 0), (40, -25), (20, -36), (5, -25), (-15, 0), (-18, 20), (-12, 35), (-9, 40), (-5, 46), (2, 47)]
    for yol_, c in ((eski, P["kirmizi"]), (yeni, P["mavi"])):
        pts = [pr(*p) for p in yol_]
        s.ekle('<path d="M' + " L".join(f"{f(a)},{f(b)}" for a, b in pts) + f'" stroke="{c}" stroke-width="6" stroke-dasharray="16 10" fill="none"/>')
    s.ekle(isaret(*pr(77, 12), 20, P["sari"]), isaret(*pr(2, 47), 20, P["sari"]), isaret(*pr(20, -36), 20), k("buharli_gemi", *pr(-17, 12), 60) if False else k("osmanli_gemi", *pr(-20, 8), 70))
    s.ekle(pusula_gulu(1510, 100, 45)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V01")

def V02():  # Önce: el yazması (parşömen, kalem) / sonra: baskı makinesi ve kitap yığını
    s = Sahne(1600, 760)
    panel(s, 20, 20, 770, 560, [rect(150, 420, 470, 30, "#B98E5A", rx=6, sw=3), k("parsomen", 300, 420, 160), k("hat_kalem", 480, 420, 120)], arka=None)
    panel(s, 810, 20, 770, 560, [baski_makinesi(300, 540, 1.1), k("kitap_yigini", 600, 540, 200)], arka=None)
    s.ekle(circle(65, 65, 28, P["beyaz"], sw=3), circle(855, 65, 28, P["beyaz"], sw=3))
    s.etiket_bandi(20, 600, 770, 140); s.etiket_bandi(810, 600, 770, 140); kaydet(s, OUT, K + "V02")

def V03():  # Sanayi İnkılabı: el tezgâhı / fabrika, buharlı gemi, tren
    s = Sahne(1600, 760)
    panel(s, 20, 20, 770, 560, [k("kilim_tezgahi", 385, 500, 380)], arka="ap_koy")
    panel(s, 810, 20, 770, 560, [k("fabrika", 250, 380, 260), lokomotif(520, 520, 150), k("buharli_gemi", 620, 330, 110)], arka="ap_sehir")
    s.ekle(circle(65, 65, 28, P["beyaz"], sw=3), circle(855, 65, 28, P["beyaz"], sw=3))
    s.etiket_bandi(20, 600, 770, 140); s.etiket_bandi(810, 600, 770, 140); kaydet(s, OUT, K + "V03")

def V04():  # Zaman şeridi: 1727 baskı, 1793 asker, 1839 belge, 1855 telgraf, 1876 meclis
    s = Sahne(1600, 760); y = 400
    s.ekle(ok(30, y, 1570, y, P["koyu_gri"], 8, 30))
    for i, ad in enumerate(["BASKI", "gm_nizamicedit_askeri", "parsomen", "telgraf", "eski_meclis"]):
        x = 180 + i * 300; s.ekle(circle(x, y, 18, P["kirmizi"], sw=3))
        s.ekle(circle(x, y - 170, 115, P["acik_sari"], sw=3) + f'<g transform="translate({x},{y-80}) scale(0.42) translate({-x},{-(y-80)})">' + baski_makinesi(x, y - 80, 1) + "</g>" if ad == "BASKI" else daire_ikon(x, y - 170, 115, ad, P["acik_sari"]))
        s.etiket_bandi(x - 100, y + 40, 200, 55); s.etiket_bandi(x - 135, y + 110, 270, 170)
    kaydet(s, OUT, K + "V04")

def V05():  # Ulaşım-haberleşme yenilikleri kartları
    s = Sahne(1600, 1150)
    for i, ad in enumerate(["LOKO", "telgraf", "buharli_gemi", "gazete", "tren_istasyonu", "mektup"]):
        x = 30 + (i % 3) * 520; y = 30 + (i // 3) * 560
        ic = lokomotif(x + 250, y + 400, 180) if ad == "LOKO" else k(ad, x + 250, y + 400, min(300, 420 / oran(ad)))
        s.ekle(rect(x, y, 500, 460, "#F3F7FA", rx=18, sw=3), ic, circle(x + 40, y + 40, 24, P["beyaz"], sw=3)); s.etiket_bandi(x, y + 470, 500, 60)
    kaydet(s, OUT, K + "V05")

def V06():  # Neden → yenilik → sonuç şeması: sol 3 neden (keşif haritası, fabrika, kitap) → merkez meclis → sağ 3 boş sonuç
    s = Sahne(1600, 1000)
    for i, ad in enumerate(["harita_rulo", "fabrika", "kitap_acik"]):
        y = 80 + i * 300; s.ekle(kutu_ikon(40, y, 360, 240, ad, "#DCEBF7"), ok(410, y + 120, 600, 500, P["koyu_gri"], 5, 22))
        s.ekle(bos_kutu(1200, y, 360, 240), ok(1000, 500, 1190, y + 120, P["koyu_gri"], 5, 22))
    s.ekle(daire_ikon(800, 500, 190, "eski_meclis", P["acik_sari"]))
    kaydet(s, OUT, K + "V06")

def V07():  # Demiryolları: İstanbul-Ankara ve Şam-Medine hatları (temsilî), tren simgesi
    s = Sahne(1600, 1000); pr = Proj((24, 20, 46, 43), 20, 20, 1560, 880, pay=0.0); g = [rect(20, 20, 1560, 880, A["deniz"], sw=0)]
    for n, geo in U.items():
        b = bbox_of([geo])
        if b[2] > 15 and b[0] < 55 and b[3] > 12 and b[1] < 50: g.append(sekil(geo, pr, A["kara"], sw=1))
    s.ekle(kirp("dy", 20, 20, 1560, 880, "\n".join(g)), cerceve(20, 20, 1560, 880, renk=P["koyu_gri"], sw=3))
    for yol_, c in (([(29, 41), (29.9, 40.7), (30.5, 39.8), (32.85, 39.93)], P["kirmizi"]), ([(36.3, 33.5), (36.0, 32.0), (36.1, 29.5), (37.9, 27.4), (39.6, 24.5)], "#7B5EA7")):
        pts = [pr(*p) for p in yol_]
        s.ekle('<path d="M' + " L".join(f"{f(a)},{f(b)}" for a, b in pts) + f'" stroke="{c}" stroke-width="9" fill="none"/>' +
               '<path d="M' + " L".join(f"{f(a)},{f(b)}" for a, b in pts) + '" stroke="#FFFFFF" stroke-width="3" stroke-dasharray="10 12" fill="none"/>')
        for p in (pts[0], pts[-1]): s.ekle(isaret(*p, 18, P["sari"]))
    s.ekle(lokomotif(*pr(38.6, 29.5), 70), pusula_gulu(1510, 100, 45)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V07")

def V08():  # Meclis binası (temsilî)
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_sehir", [("eski_meclis", 800, 620)], y=860, bant=False)
    s.etiket_bandi(20, 910, 1560, 80) if False else None
    kaydet(s, OUT, K + "V08")

def V09():  # Eğitimde değişim: medrese / yeni tip okul binası (19. yy)
    s = Sahne(1600, 760)
    panel(s, 20, 20, 770, 560, [medrese(385, 500, 520)], arka=None)
    panel(s, 810, 20, 770, 560, [k("kutuphane_bina", 385, 500, 380)], arka=None)
    s.ekle(circle(65, 65, 28, P["beyaz"], sw=3), circle(855, 65, 28, P["beyaz"], sw=3))
    s.etiket_bandi(20, 600, 770, 140); s.etiket_bandi(810, 600, 770, 140); kaydet(s, OUT, K + "V09")

def V10():  # Sorgulama tablosu: satır simgeleri (baskı, asker, meclis, tren) × 3 boş sütun (neden, etkilediği unsur, sonuç)
    s = Sahne(1600, 1220); x0, y0, kw, cw, rh = 40, 40, 300, 400, 260
    s.ekle(rect(x0 + kw, y0, cw * 3, 100, "#FFF6E8", sw=3))
    for j in range(3): s.etiket_bandi(x0 + kw + j * cw + 20, y0 + 20, cw - 40, 60)
    for i, ad in enumerate(["BASKI", "gm_nizamicedit_askeri", "eski_meclis", "LOKO"]):
        yy = y0 + 100 + i * rh; s.ekle(rect(x0, yy, kw, rh, "#F3F7FA", sw=3))
        s.ekle(f'<g transform="translate({x0+kw/2},{yy+rh-20}) scale(0.5) translate({-(x0+kw/2)},{-(yy+rh-20)})">' + baski_makinesi(x0 + kw / 2, yy + rh - 20, 1) + "</g>" if ad == "BASKI" else lokomotif(x0 + kw / 2, yy + rh - 30, 120) if ad == "LOKO" else k(ad, x0 + kw / 2, yy + rh - 25, min(200, 250 / oran(ad))))
        for j in range(3): s.ekle(rect(x0 + kw + j * cw, yy, cw, rh, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V10")

def V11():  # Değişen denge: eğik terazi — sol kefe aşağıda (fabrika, buharlı gemi), sağ kefe yukarıda (kadırga)
    s = Sahne(1600, 1000); cx = 800; a = math.radians(12); L = 560
    x1, y1 = cx - L * math.cos(a), 300 + L * math.sin(a); x2, y2 = cx + L * math.cos(a), 300 - L * math.sin(a)
    s.ekle(rect(cx - 20, 300, 40, 600, "#8C6A3E", sw=3), rect(cx - 180, 880, 360, 50, "#8C6A3E", rx=10, sw=3), line(x1, y1, x2, y2, sw=16, color="#6B4F33"), circle(cx, 300, 24, "#E1B74C", sw=3))
    for (x, y, ic) in ((x1, y1, k("fabrika", x1 - 60, y1 + 280, 150) + k("buharli_gemi", x1 + 90, y1 + 280, 110)), (x2, y2, k("osmanli_gemi", x2, y2 + 280, 160))):
        s.ekle(line(x, y, x - 180, y + 280, sw=3, color=P["koyu_gri"]), line(x, y, x + 180, y + 280, sw=3, color=P["koyu_gri"]),
               path(f"M{x-200},{y+280} Q{x},{y+360} {x+200},{y+280} Z", "#E1B74C", sw=3), ic)
    s.etiket_bandi(80, 920, 600, 60); s.etiket_bandi(920, 920, 600, 60); kaydet(s, OUT, K + "V11")

def V12():  # Müzede vitrinler: baskı makinesi, telgraf, gazete; Zeynep ve Can arkadan
    s = Sahne(1600, 900)
    def vitrin(x, y, w, h, ic):
        return rect(x, y + h, w, 160, "#8C6A3E", sw=3) + rect(x, y, w, h, "#E6F2FA", sw=3) + ic + rect(x, y, w, h, "none", sw=3) + line(x + 20, y + 30, x + 70, y + 90, sw=4, color=P["beyaz"])
    ek = [vitrin(140, 380, 300, 280, f'<g transform="translate(290,650) scale(0.6) translate(-290,-650)">' + baski_makinesi(290, 650, 1) + "</g>"),
          vitrin(650, 380, 300, 280, k("telgraf", 800, 640, 200)), vitrin(1160, 380, 300, 280, k("gazete", 1310, 620, 180))]
    dizi_sahne(s, "ap_salon", [], y=880, ek=ek, bant=False)
    s.ekle(k("zeynep_arka", 520, 880, 400), k("can_arka", 1060, 880, 410))
    for x in (140, 650, 1160): s.etiket_bandi(x, 300, 300, 55)
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for fn in (V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12):
        try: fn()
        except Exception as e: import traceback; traceback.print_exc(); print("HATA", fn.__name__, e)
