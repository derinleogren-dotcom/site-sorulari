"""SB.5.2.2 · Doğal ve beşerî çevredeki değişim (neden-sonuç) — görseller."""
import sys, os, math, random
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from sos_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.5.2.2_"

def iki_panel(s, sol, sag, ksol=None, ksag=None, ok_ortada=True):
    panel(s, 20, 20, 740, 680, sol[1], arka=sol[0], kenar=ksol)
    panel(s, 840, 20, 740, 680, sag[1], arka=sag[0], kenar=ksag)
    if ok_ortada: s.ekle(ok(770, 360, 830, 360, k=8, uc=26))
    s.etiket_bandi(20, 710, 740, 90).etiket_bandi(840, 710, 740, 90)

def V01():  # Köy → kent (aynı yer, iki dönem)
    s = Sahne(1600, 820)
    iki_panel(s, ("ap_koy", [k("koy_evi", 300, 600, 200), k("kagni" if "kagni" in D else "traktor", 560, 640, 140)]),
              ("ap_sehir", [k("apartman", 200, 640, 380), k("apartman", 560, 640, 420), k("otobus", 380, 670, 110)]))
    kaydet(s, OUT, K + "V01")

def V02():  # Orman → konut alanı
    s = Sahne(1600, 820)
    sol = (None, [rect(0, 0, 740, 500, A_GOK, sw=0), rect(0, 500, 740, 200, P["cimen"], sw=0), k("orman", 370, 600, 330)])
    sag = (None, [rect(0, 0, 740, 500, A_GOK, sw=0), rect(0, 500, 740, 200, P["yer_gri"], sw=0), k("apartman", 180, 620, 360),
                  k("apartman", 420, 620, 400), k("mustakil_ev", 640, 630, 180), k("orman", 640, 470, 110)])
    iki_panel(s, sol, sag)
    kaydet(s, OUT, K + "V02")
A_GOK = P["acik_mavi"]

def V03():  # Üç dönem: tarla → fabrika → fabrika + konut
    s = Sahne(1600, 640); pw = 480
    pans = [[k("bugday_tarla", 240, 430, 220), k("koy_evi", 380, 300, 110)],
            [k("bugday_tarla", 120, 430, 160), k("fabrika", 330, 400, 230)],
            [k("fabrika", 150, 400, 200), k("apartman", 330, 430, 300), k("apartman", 430, 430, 260)]]
    for i, ic in enumerate(pans):
        x = 20 + i * (pw + 60)
        panel(s, x, 20, pw, 460, [rect(0, 0, pw, 330, A_GOK, sw=0), rect(0, 330, pw, 140, P["cimen"] if i == 0 else P["yer_gri"], sw=0)] + ic)
        s.ekle(circle(x + 40, 60, 28, P["beyaz"], sw=3)); s.etiket_bandi(x, 490, pw, 120)
        if i < 2: s.ekle(ok(x + pw + 8, 250, x + pw + 52, 250, k=7))
    kaydet(s, OUT, K + "V03")

def gol(cx, cy, r, oran_=1.0, renk=None):
    pts = []
    for i in range(36):
        a = i / 36 * 2 * math.pi
        rr = r * oran_ * (1 + 0.18 * math.sin(3 * a) + 0.1 * math.cos(5 * a))
        pts.append((cx + rr * math.cos(a) * 1.4, cy + rr * math.sin(a)))
    return poly(pts, renk or "#7FB4D4", sw=3)

def V04():  # Kuşbakışı göl: üç dönemde küçülen göl, artan tarla
    s = Sahne(1600, 640)
    for i, (o, nt) in enumerate([(1.0, 2), (0.72, 5), (0.45, 9)]):
        x = 20 + i * 530
        ic = [rect(0, 0, 500, 460, "#CFE3B4", sw=0)]
        ic.append(f'<g transform="translate(250,230)">' + gol(0, 0, 150, 1.0, "#E8F1F6") + gol(0, 0, 150, o) + "</g>")
        random.seed(i)
        for j in range(nt):
            a = j / max(nt, 1) * 2 * math.pi + 0.3
            ic.append(rect(250 + 205 * math.cos(a) - 30, 230 + 175 * math.sin(a) - 20, 60, 40, "#E9C46A", rx=4, sw=2))
        panel(s, x, 20, 500, 460, ic)
        s.ekle(circle(x + 40, 60, 28, P["beyaz"], sw=3)); s.etiket_bandi(x, 490, 500, 120)
    kaydet(s, OUT, K + "V04")

def eksen(s, x0, y0, w, h, ust, adim):
    s.ekle(line(x0, y0, x0, y0 - h, sw=4), line(x0, y0, x0 + w, y0, sw=4))
    for kk in range(0, ust + 1, adim):
        yy = y0 - h * kk / ust; s.ekle(line(x0 - 12, yy, x0, yy, sw=3))
        if kk: s.ekle(kesik(x0, yy, x0 + w, yy, renk=P["acik_gri"], k=3))
    s.etiket_bandi(x0 - 110, y0 - h - 20, 90, h + 40)

def V05():  # Sütun grafik: il nüfusu (dört dönem) 3-5-8-11
    s = Sahne(1600, 1050); x0, y0, w, h, ust = 200, 860, 1300, 720, 12
    eksen(s, x0, y0, w, h, ust, 2)
    for i, v in enumerate([3, 5, 8, 11]):
        cx = x0 + w / 4 * (i + 0.5); bh = h * v / ust
        s.ekle(rect(cx - 90, y0 - bh, 180, bh, P["mavi"], sw=3), bos_kutu(cx - 90, y0 + 30, 180, 70))
        s.etiket_bandi(cx - 90, y0 + 30, 180, 70)
    s.ekle(parca("apartman", 1440, 180, yukseklik=150)); s.etiket_bandi(200, 20, 1100, 80)
    kaydet(s, OUT, K + "V05")

def V06():  # Çizgi grafik: orman alanı (beş dönem) 10-9-7-5-4
    s = Sahne(1600, 1050); x0, y0, w, h, ust = 200, 860, 1300, 720, 10
    eksen(s, x0, y0, w, h, ust, 2)
    pts = [(x0 + w / 5 * (i + 0.5), y0 - h * v / ust) for i, v in enumerate([10, 9, 7, 5, 4])]
    s.ekle(f'<polyline points="{" ".join(f"{f(a)},{f(b)}" for a, b in pts)}" fill="none" stroke="{P["koyu_yesil"]}" stroke-width="9" stroke-linejoin="round"/>')
    for (a, b) in pts:
        s.ekle(circle(a, b, 16, P["yesil"], sw=3), bos_kutu(a - 80, y0 + 30, 160, 70)); s.etiket_bandi(a - 80, y0 + 30, 160, 70)
    s.ekle(parca("orman", 1430, 190, yukseklik=150)); s.etiket_bandi(200, 20, 1100, 80)
    kaydet(s, OUT, K + "V06")

def V07():  # Neden-sonuç şeması: fabrika merkezde, 4 sonuç
    s = Sahne(1600, 1150); cx, cy = 800, 560
    duman = "".join(circle(cx - 60 + i * 40, cy - 260 - (i % 2) * 30, 50, "#9AA0A6", sw=2) for i in range(4))
    s.ekle(circle(cx, cy, 210, "#FFF6E8", sw=4), parca("fabrika", cx, cy + 120, yukseklik=250))
    son = [(260, 230, "isci_on_duz", P["acik_sari"]), (1340, 230, "apartman", P["acik_mavi"]), (260, 900, "otobus", "#CFE8C0"), (1340, 900, "bulut", "#D5D5D0")]
    for x, y, ad, d in son:
        s.ekle(ok(cx + (x - cx) * 0.3, cy + (y - cy) * 0.33, x + (cx - x) * 0.17, y + (cy - y) * 0.2, k=8, uc=28))
        if ad == "bulut":  # koyu duman bulutu (kirlilik açıkça görünsün)
            s.ekle(circle(x, y, 125, d, sw=4))
            s.ekle(f'<rect x="{x-80}" y="{y+20}" width="34" height="80" fill="#8A4B3A" stroke="#333" stroke-width="3"/><rect x="{x+40}" y="{y+40}" width="30" height="60" fill="#8A4B3A" stroke="#333" stroke-width="3"/>')
            s.ekle("".join(circle(x + dx, y + dy, r, c, sw=2) for dx, dy, r, c in [(-60, -15, 34, "#5F6368"), (-30, -55, 40, "#4A4E54"), (15, -70, 42, "#5F6368"), (55, -40, 36, "#4A4E54"), (55, 5, 28, "#6B6F75"), (5, -25, 38, "#3F4348")]))
        else:
            s.ekle(daire_ikon(x, y, 125, ad, d))
        s.ekle(bos_kutu(x - 150, y + 140, 300, 64)); s.etiket_bandi(x - 150, y + 140, 300, 64)
    s.etiket_bandi(cx - 150, cy + 225, 300, 64)
    kaydet(s, OUT, K + "V07")

def V08():  # Dede eski fotoğrafı (köy evi) torununa gösteriyor
    s = Sahne(1600, 1000); y = 880
    foto = (rect(560, 260, 300, 230, P["beyaz"], rx=6, sw=4) + rect(578, 278, 264, 194, "#F3E9D2", sw=2) +
            parca("koy_evi", 710, 460, yukseklik=150))
    dizi_sahne(s, "ap_salon", [("dede_yan_oturan", 420, 500), ("can_yan_duz", 960, 430, True)], y=y, ek=[])
    s.ekle(foto)
    kaydet(s, OUT, K + "V08")

def V09():  # 2x2 değişim nedenleri: yol yapımı, sanayi, sel, heyelan
    s = Sahne(1600, 1240)
    izgara4(s, [("ap_dag", [k("kamyon", 300, 480, 150), k("traktor", 560, 480, 140, True)]),
                ("ap_sehir", [k("fabrika", 380, 480, 300)]),
                ("ap_koy", [k("sel", 385, 520, 300)]),
                ("ap_dag", [k("heyelan", 385, 520, 330)])])
    kaydet(s, OUT, K + "V09")

def V10():  # Tablo: geçmiş / bugün, simge sayıları (ağaç 6→2, ev 2→6, fabrika 0→2, otomobil 1→4)
    s = Sahne(1600, 1160); x0, y0, kw, cw, rh = 30, 140, 260, 640, 240
    s.ekle(rect(x0 + kw, 30, cw, 110, P["acik_sari"], sw=3), rect(x0 + kw + cw, 30, cw, 110, P["acik_mavi"], sw=3))
    s.etiket_bandi(x0 + kw, 30, cw, 110).etiket_bandi(x0 + kw + cw, 30, cw, 110)
    satir = [("orman", 6, 2, 80), ("mustakil_ev", 2, 6, 70), ("fabrika", 0, 2, 90), ("otobus", 1, 4, 55)]
    for i, (ad, a, b, h) in enumerate(satir):
        yy = y0 + i * rh
        s.ekle(rect(x0, yy, kw, rh, P["acik_gri"], sw=3), daire_ikon(x0 + kw / 2, yy + rh / 2, 85, ad, P["beyaz"]))
        for j, n in enumerate((a, b)):
            xx = x0 + kw + j * cw; s.ekle(rect(xx, yy, cw, rh, P["beyaz"], sw=3))
            for m in range(n):
                s.ekle(parca(ad, xx + 70 + (m % 3) * 200, yy + 30 + (m // 3) * 105 + h, yukseklik=h))
    kaydet(s, OUT, K + "V10")

def kasaba(n_blok, yesil_oran, yol=True):
    random.seed(7); g = [rect(0, 0, 700, 560, "#CFE3B4", sw=0)]
    g.append(rect(330, 0, 40, 560, P["yer_gri"], sw=0) + rect(0, 260, 700, 40, P["yer_gri"], sw=0))
    hucre = [(x, y) for x in range(20, 680, 80) for y in range(20, 540, 70) if not (310 <= x + 30 <= 390 or 240 <= y + 25 <= 320)]
    random.shuffle(hucre)
    for x, y in hucre[:n_blok]: g.append(rect(x, y, 56, 46, "#E3A27A", rx=4, sw=2))
    for x, y in hucre[n_blok:n_blok + int(len(hucre) * yesil_oran)]: g.append(circle(x + 28, y + 23, 22, P["koyu_yesil"], sw=2))
    g.append(f'<path d="M0,470 C200,430 420,520 700,460" fill="none" stroke="{P["mavi"]}" stroke-width="22"/>')
    return g

def V11():  # Kuşbakışı kasaba: geçmiş (az yapı, çok yeşil) / bugün (çok yapı, az yeşil)
    s = Sahne(1600, 760)
    panel(s, 30, 30, 700, 560, kasaba(8, 0.45)); panel(s, 870, 30, 700, 560, kasaba(34, 0.08))
    s.ekle(ok(745, 310, 855, 310, k=8, uc=26), pusula_mini(1520, 80))
    s.etiket_bandi(30, 600, 700, 120).etiket_bandi(870, 600, 700, 120)
    kaydet(s, OUT, K + "V11")

def pusula_mini(cx, cy, r=36):
    q = r * 0.25
    return (circle(cx, cy, r * 1.1, P["beyaz"], sw=2.5) + f'<polygon points="{f(cx)},{f(cy-r)} {f(cx+q)},{f(cy)} {f(cx-q)},{f(cy)}" fill="{P["kirmizi"]}" {kontur(2)}/>'
            + f'<polygon points="{f(cx)},{f(cy+r)} {f(cx+q)},{f(cy)} {f(cx-q)},{f(cy)}" fill="{P["beyaz"]}" {kontur(2)}/>')

def V12():  # Tarla kenarında çiftçi ve dede konuşuyor, arkada yeni fabrika; boş balonlar
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_tarla", [("ciftci_yan_gosteren", 450, 580), ("dede_yan_duz", 850, 560, True)], y=y,
               ek=[k("fabrika", 1300, 560, 260)])
    s.ekle(balon(80, 40, 420, 190, 420, 330, P["acik_sari"]), balon(780, 40, 420, 190, 820, 330, P["acik_mavi"]))
    s.etiket_bandi(100, 60, 380, 150).etiket_bandi(800, 60, 380, 150)
    kaydet(s, OUT, K + "V12")

def V13():  # Akış: köy evi → otobüs (göç) → apartman → fabrikada iş
    s = Sahne(1600, 600)
    for i, (ad, d) in enumerate([("koy_evi", P["acik_sari"]), ("otobus", P["acik_mavi"]), ("apartman", "#CFE8C0"), ("fabrika", P["seftali"])]):
        x = 40 + i * 395
        s.ekle(kutu_ikon(x, 80, 320, 300, ad, d), bos_kutu(x, 420, 320, 80)); s.etiket_bandi(x, 420, 320, 80)
        if i < 3: s.ekle(ok(x + 330, 230, x + 388, 230))
    kaydet(s, OUT, K + "V13")

def V14():  # Önce/sonra: çıplak yamaçta heyelan → ağaçlandırılmış yamaç
    s = Sahne(1600, 820)
    agac = lambda x, y, r: rect(x - 5, y - 10, 10, r, P["kahve"], sw=2) + circle(x, y - 10, r * 0.6, P["koyu_yesil"], sw=2)
    yamac = path("M0,700 L0,420 C200,300 420,180 740,120 L740,700 Z", "#D9B98C", sw=3)
    sag = [rect(0, 0, 740, 700, A_GOK, sw=0), yamac] + [agac(60 + c * 70, 430 - c * 28 + r * 70, 40) for c in range(10) for r in range(3)]
    iki_panel(s, ("ap_dag", [k("heyelan", 370, 680, 520)]), (None, sag + [k("koy_evi", 160, 690, 150)]))
    kaydet(s, OUT, K + "V14")

# ---- 2. tur (soru yazımı için) ----
def V15():  # Kıyı: doğal sahil → limanlı, otelli kıyı
    s = Sahne(1600, 820)
    iki_panel(s, ("ap_sahil", [k("kiyi", 370, 690, 260)]),
              ("ap_sahil", [k("apartman", 150, 560, 380), k("apartman", 330, 560, 330), k("gemi", 610, 400, 105), rect(500, 405, 240, 18, "#9AA0A6", sw=2), rect(520, 423, 10, 30, "#6B6F75", sw=0), rect(600, 423, 10, 30, "#6B6F75", sw=0), rect(680, 423, 10, 30, "#6B6F75", sw=0)]))
    kaydet(s, OUT, K + "V15")

def V16():  # Kuşbakışı baraj: akarsu ve köy → baraj gölü, köy yamaca taşınmış
    s = Sahne(1600, 820)
    def ev(x, y): return rect(x, y, 46, 38, "#E3A27A", rx=4, sw=2)
    def agac(x, y): return circle(x, y, 20, P["koyu_yesil"], sw=2)
    sol = [rect(0, 0, 740, 680, "#CFE3B4", sw=0), f'<path d="M370,0 C330,200 430,380 360,680" fill="none" stroke="{P["mavi"]}" stroke-width="30"/>']
    sol += [ev(x, y) for x, y in ((240, 300), (300, 360), (230, 410), (440, 320), (450, 400))] + [agac(x, y) for x, y in ((120, 120), (600, 150), (130, 560), (620, 560), (580, 300))]
    sag = [rect(0, 0, 740, 680, "#CFE3B4", sw=0), f'<path d="M370,0 C330,140 360,200 360,250" fill="none" stroke="{P["mavi"]}" stroke-width="30"/>',
           f'<path d="M150,250 C200,180 560,180 600,250 C650,380 560,500 420,510 L300,510 C180,500 100,380 150,250 Z" fill="#7FB4D4" stroke="#5A8FB0" stroke-width="3"/>',
           rect(280, 505, 180, 34, "#9AA0A6", sw=3), f'<path d="M370,540 C360,600 380,640 370,680" fill="none" stroke="{P["mavi"]}" stroke-width="18"/>']
    sag += [ev(x, y) for x, y in ((40, 330), (40, 400), (90, 370), (640, 350), (650, 420))] + [agac(x, y) for x, y in ((120, 120), (600, 120), (130, 600), (620, 600))]
    iki_panel(s, (None, sol), (None, sag))
    s.ekle(pusula_mini(1520, 80))
    kaydet(s, OUT, K + "V16")

def V17():  # Deprem: hasarlı bina → dayanıklı yeni binalar ve toplanma alanı
    s = Sahne(1600, 820)
    iki_panel(s, ("ap_sehir", [k("catlak_bina", 370, 650, 420)]),
              ("ap_sehir", [k("apartman", 200, 650, 400), k("apartman", 420, 650, 400), k("toplanma_alani", 630, 650, 200)]))
    kaydet(s, OUT, K + "V17")

def V18():  # Ulaşım: kağnılı toprak yol → tren istasyonu ve hızlı tren
    s = Sahne(1600, 820)
    iki_panel(s, ("ap_koy", [k("kagni", 370, 650, 170)]),
              ("ap_sehir", [k("tren_istasyonu", 230, 560, 260), k("tren", 480, 660, 120)]))
    kaydet(s, OUT, K + "V18")

def V19():  # Tarım: kağnı ve el emeği → traktör ve geniş tarla
    s = Sahne(1600, 820)
    iki_panel(s, ("ap_tarla", [k("ciftci_yan_duz", 220, 660, 380), k("kagni", 520, 660, 160)]),
              ("ap_tarla", [k("traktor", 300, 660, 220), k("kamyon", 580, 660, 170, True)]))
    kaydet(s, OUT, K + "V19")

def V20():  # Hava kirliliği: dumanlı fabrika → filtreli, güneş panelli fabrika ve ağaçlar
    s = Sahne(1600, 820)
    duman = "".join(circle(470 + i * 55, 230 - (i % 2) * 40 - i * 25, 60, "#7D8388", sw=2) for i in range(5))
    sol = [rect(0, 0, 740, 520, "#C9CDD1", sw=0), rect(0, 520, 740, 180, P["yer_gri"], sw=0), duman, k("fabrika", 370, 640, 340)]
    sag = [rect(0, 0, 740, 520, A_GOK, sw=0), rect(0, 520, 740, 180, P["cimen"], sw=0), k("gunes_paneli", 150, 420, 130), k("fabrika", 370, 640, 340),
           k("orman", 640, 650, 170), k("orman", 90, 670, 120)]
    iki_panel(s, (None, sol), (None, sag))
    kaydet(s, OUT, K + "V20")

def V21():  # 2×2 değişimin sonuçları: trafik, tarım alanı kaybı, hava kirliliği, yeşil alan azalması
    s = Sahne(1600, 1240)
    duman = "".join(circle(430 + i * 50, 170 - i * 20, 50, "#7D8388", sw=2) for i in range(4))
    izgara4(s, [("ap_sehir", [k("otobus", 200, 500, 110), k("oyuncak_araba", 420, 500, 80), k("kamyon", 600, 500, 120), k("trafik_isigi", 700, 470, 230)]),
                ("ap_tarla", [k("bugday_tarla", 200, 500, 200), k("fabrika", 520, 500, 260)]),
                (None, [rect(0, 0, 770, 460, "#C9CDD1", sw=0), rect(0, 380, 770, 140, P["yer_gri"], sw=0), duman, k("fabrika", 385, 500, 300)]),
                ("ap_sehir", [k("apartman", 180, 520, 380), k("apartman", 390, 520, 420), k("apartman", 600, 520, 380)])])
    kaydet(s, OUT, K + "V21")

def V22():  # 2×2 ulaşım yatırımları: havalimanı, liman, demir yolu, otoyol
    s = Sahne(1600, 1240)
    izgara4(s, [("ap_sehir", [k("ucak", 385, 330, 150)]),
                ("ap_sahil", [k("gemi", 385, 480, 220)]),
                ("ap_koy", [k("tren", 385, 500, 130)]),
                ("ap_dag", [k("kamyon", 250, 500, 150), k("otobus", 520, 500, 120)])])
    kaydet(s, OUT, K + "V22")

def V23():  # Röportaj: Ece ve Kerem, mahallenin eski esnafıyla konuşuyor
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_sokak", [("esnaf_yan_gosteren", 420, 560), ("ece_yan_duz", 950, 440, True), ("kerem_yan_duz", 1220, 450, True)], y=y, ek=[])
    s.ekle(balon(60, 30, 560, 200, 420, 330, P["acik_sari"])); s.etiket_bandi(80, 50, 520, 160)
    kaydet(s, OUT, K + "V23")

if __name__ == "__main__":
    for a in (sys.argv[1:] or [f"V{i:02d}" for i in range(1, 15)]): globals()[a]()
