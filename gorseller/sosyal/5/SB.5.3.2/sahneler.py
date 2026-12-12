"""SB.5.3.2 · Anadolu'da ilk yerleşimleri kuran toplumların sosyal hayatı — görseller (insan figürü yalnız bugünkü kadro: arkeolog, öğrenciler)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
from tarih_ogeleri import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.5.3.2_"
GOK, TOP = P["acik_mavi"], "#E3CFA4"

def V01():  # Çatalhöyük benzeri bitişik evler, çatıdan giriş
    s = Sahne(1600, 900); s.ekle(rect(0, 0, 1600, 640, GOK, sw=0), rect(0, 640, 1600, 260, TOP, sw=0))
    s.ekle(catalhoyuk(250, 700, 1.25), bugday_demeti(150, 760, 0.8), cömlek(1450, 760, 0.9))
    s.etiket_bandi(20, 790, 1560, 100); kaydet(s, OUT, K + "V01")

def V02():  # Göbeklitepe benzeri dairesel T sütunlar
    s = Sahne(1600, 900); s.ekle(rect(0, 0, 1600, 560, GOK, sw=0), rect(0, 560, 1600, 340, TOP, sw=0))
    s.ekle(ellipse(800, 700, 640, 150, "#D6BE8F", sw=3))
    for i, (x, y, h, m) in enumerate([(300, 660, 240, 0), (560, 620, 220, 2), (1040, 620, 220, 0), (1300, 660, 240, 1), (650, 760, 330, 1), (950, 760, 330, 2)]):
        s.ekle(t_sutun(x, y, h, m))
    s.etiket_bandi(20, 820, 1560, 70); kaydet(s, OUT, K + "V02")

def V03():  # Kazı alanı: arkeolog ve öğrenciler, ızgara, aletler
    s = Sahne(1600, 1000); y = 880
    ek = [rect(0, 0, 1600, 560, GOK, sw=0), rect(0, 560, 1600, 440, TOP, sw=0), rect(420, 640, 760, 200, "#C9A877", sw=3)]
    for i in range(1, 4): ek.append(line(420 + i * 190, 640, 420 + i * 190, 840, sw=2, color=P["beyaz"]))
    ek.append(line(420, 740, 1180, 740, sw=2, color=P["beyaz"]))
    ek += [cömlek(520, 730, 0.5), obsidyen(900, 800, 0.6), tas_balta(1090, 710, 0.5), mala(700, 790, 0.8), firca(1240, 830, 0.8)]
    dizi_sahne(s, None, [("bilimci_yan_gosteren", 260, 560), ("emre_yan_egilmis", 1340, 400, True), ("elif_yan_duz", 1500, 420, True)], y=y, ek=ek)
    kaydet(s, OUT, K + "V03")

def V04():  # Önce/sonra: mağara ve ateş (avcı-toplayıcı) → kerpiç evler, buğday, koyun (yerleşik)
    s = Sahne(1600, 820)
    sol = [rect(0, 0, 740, 480, GOK, sw=0), rect(0, 480, 740, 220, "#CFE3B4", sw=0), magara(140, 560, 460, 380), ates(370, 640, 0.6), k("orman", 650, 560, 160), tas_balta(80, 640, 0.5)]
    sag = [rect(0, 0, 740, 480, GOK, sw=0), rect(0, 480, 740, 220, "#CFE3B4", sw=0), kerpic_ev(60, 560, 160, 150), kerpic_ev(220, 560, 180, 180),
           bugday_demeti(470, 640, 0.6), bugday_demeti(530, 640, 0.6), k("koyun", 640, 650, 110), cömlek(110, 650, 0.5)]
    panel(s, 20, 20, 740, 680, sol); panel(s, 840, 20, 740, 680, sag); s.ekle(ok(770, 360, 830, 360, k=8, uc=26))
    s.etiket_bandi(20, 710, 740, 90).etiket_bandi(840, 710, 740, 90); kaydet(s, OUT, K + "V04")

def V05():  # Zaman şeridi: taş alet → ateş → tarım → yerleşik ev → çömlek (5 durak)
    s = Sahne(1600, 700); y = 330
    s.ekle(rect(60, y - 12, 1480, 24, P["acik_gri"], rx=12, sw=3), ok(1480, y, 1570, y, k=10, uc=34))
    ik = [lambda x: tas_balta(x, 200, 0.9), lambda x: ates(x, 250, 0.7), lambda x: bugday_demeti(x, 260, 0.75), lambda x: kerpic_ev(x - 80, 250, 160, 140), lambda x: cömlek(x, 250, 0.9)]
    for i, fn in enumerate(ik):
        x = 180 + i * 300; s.ekle(fn(x), circle(x, y, 22, P["koyu_turuncu"], sw=3), bos_kutu(x - 120, 420, 240, 80)); s.etiket_bandi(x - 120, 420, 240, 80)
    kaydet(s, OUT, K + "V05")

def V06():  # Ev içi kesit: ocak, sekiler, çatı açıklığı ve merdiven, duvar süsü
    s = Sahne(1600, 1000)
    s.ekle(rect(100, 140, 1400, 760, "#F0DDB8", sw=4), rect(80, 110, 1440, 40, KERPIC2, sw=3), rect(700, 104, 200, 20, "#5A4632", sw=2))
    s.ekle(merdiven(780, 900, 110, 44))
    s.ekle(rect(140, 700, 360, 200, "#E2C48F", sw=3), rect(1100, 740, 360, 160, "#E2C48F", sw=3))
    s.ekle(path("M1050,900 L1050,760 Q1000,700 950,760 L950,900 Z", "#C49A62", sw=3), ates(1000, 880, 0.4))
    s.ekle(rect(200, 260, 260, 160, "#F8EBD0", sw=2.5), '<path d="M230,380 l40,-60 l40,30 l40,-50 l40,40 l40,-20" fill="none" stroke="#B5523B" stroke-width="8"/>',
           cömlek(1250, 740, 0.7), bugday_demeti(330, 700, 0.6), figurin(1380, 740, 0.6))
    for x, y in ((320, 600), (1280, 600), (1000, 640), (800, 480)): s.ekle(isaret(x, y, 26))
    kaydet(s, OUT, K + "V06")

def V07():  # Harita: Hacılar (Burdur), Çatalhöyük (Konya), Göbeklitepe (Şanlıurfa), Çayönü (Diyarbakır)
    s = Sahne(1600, 820); pr = turkiye(s, 20, 20, 1560, 700, {})
    for lo, la in ((30.08, 37.58), (32.83, 37.67), (38.92, 37.22), (39.73, 38.22)):
        x, y = pr(lo, la); s.ekle(raptiye_isaret(x, y, 62), isaret(x + 40, y - 60, 22))
    s.ekle(pusula_gulu(1480, 120, 60)); s.etiket_bandi(20, 730, 1560, 80); kaydet(s, OUT, K + "V07")

def V08():  # Buluntu kartları (6): obsidyen, çömlek, buğday, kemik iğne, figürin, damga mühür
    s = Sahne(1600, 1100)
    fn = [lambda x, y: obsidyen(x, y + 20, 1.6), lambda x, y: cömlek(x, y + 100, 1.4), lambda x, y: bugday_demeti(x, y + 110, 1.2),
          lambda x, y: kemik_igne(x, y, 1.2), lambda x, y: figurin(x, y + 90, 1.3), lambda x, y: muhur(x, y + 30, 1.6)]
    for i, f_ in enumerate(fn):
        x = 280 + (i % 3) * 520; y = 270 + (i // 3) * 520
        s.ekle(rect(x - 230, y - 210, 460, 420, "#FFF9EE", rx=18, sw=3), f_(x, y), circle(x - 190, y - 170, 26, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V08")

def V09():  # Müzede Çatalhöyük maketi
    s = Sahne(1600, 1000); y = 880
    ek = [rect(0, 0, 1600, 650, "#F4EFE6", sw=0), rect(0, 650, 1600, 300, "#D9C7A8", sw=0), rect(380, 520, 840, 160, "#E9DCC6", sw=3),
          f'<g transform="translate(420,370) scale(0.85)">{catalhoyuk(0, 170, 0.85)}</g>', rect(380, 250, 840, 270, "#EAF4FA", sw=3, extra='opacity="0.35"')]
    dizi_sahne(s, None, [("ogrt_k_yan_gosteren", 220, 560), ("defne_arka", 600, 400), ("ali_arka", 900, 400), ("zeynep_arka", 1350, 400)], y=y, ek=ek)
    kaydet(s, OUT, K + "V09")

def V10():  # Akış: avcılık-toplayıcılık → tarım → yerleşik hayat → zanaat → değiş tokuş
    s = Sahne(1600, 600)
    ik = [lambda x: tas_balta(x + 125, 220, 1.0), lambda x: bugday_demeti(x + 125, 320, 0.9), lambda x: kerpic_ev(x + 55, 300, 140, 130),
          lambda x: cömlek(x + 125, 310, 1.1), lambda x: obsidyen(x - 30 + 125, 230, 0.9) + bugday_demeti(x + 175, 320, 0.6)]
    for i, fn in enumerate(ik):
        x = 30 + i * 314; s.ekle(rect(x, 80, 250, 260, [P["acik_sari"], P["acik_mavi"], "#CFE8C0", P["seftali"], "#E6DDF3"][i], rx=20, sw=3), fn(x))
        s.ekle(bos_kutu(x, 380, 250, 80)); s.etiket_bandi(x, 380, 250, 80)
        if i < 4: s.ekle(ok(x + 258, 210, x + 306, 210))
    kaydet(s, OUT, K + "V10")

def V11():  # Toprak katmanları kesiti: her katmanda bir buluntu (yukarıdan aşağı yeni → eski)
    s = Sahne(1400, 1300); renk = ["#B98E5A", "#C9A877", "#D7BC8C", "#E3CFA4", "#CDB48A"]
    s.ekle(rect(100, 60, 1200, 120, "#9CCB78", sw=3))
    for i, r in enumerate(renk): s.ekle(rect(100, 180 + i * 220, 1200, 220, r, sw=3)); s.etiket_bandi(1310, 180 + i * 220, 80, 220)
    s.ekle(parca("meyve_suyu", 400, 370, yukseklik=130), parca("top_mermisi" if "top_mermisi" in D else "top", 800, 590, yukseklik=110),
           cömlek(500, 820, 0.9), figurin(950, 820, 0.8), tas_balta(500, 1000, 0.9), obsidyen(900, 1040, 0.9))
    kaydet(s, OUT, K + "V11")

def V12():  # Müzede üç öğrencinin görüşü: boş balonlar, ortada T sütun modeli
    s = Sahne(1600, 1100); y = 1060
    for i, (ad, x) in enumerate([("ali_on_duz", 270), ("zeynep_on_duz", 800), ("emre_on_duz", 1330)]):
        s.ekle(balon(x - 240, 40, 480, 300, x, 420, [P["acik_sari"], P["acik_mavi"], "#CFE8C0"][i]), k(ad, x, y, 480)); s.etiket_bandi(x - 220, 60, 440, 260)
    s.ekle(t_sutun(535, 1060, 220, 1), t_sutun(1065, 1060, 220, 2))
    kaydet(s, OUT, K + "V12")

def V13():  # Tablo: geçmiş / bugün (barınma, beslenme, alet, kap)
    s = Sahne(1600, 1150); x0, y0, cw, rh = 30, 140, 770, 240
    s.ekle(rect(x0, 20, cw, 120, P["acik_sari"], sw=3), rect(x0 + cw, 20, cw, 120, P["acik_mavi"], sw=3)); s.etiket_bandi(x0, 20, cw, 120).etiket_bandi(x0 + cw, 20, cw, 120)
    gec = [lambda x, y: kerpic_ev(x - 90, y + 90, 180, 150), lambda x, y: bugday_demeti(x, y + 100, 0.9), lambda x, y: tas_balta(x, y, 1.0), lambda x, y: cömlek(x, y + 90, 1.0)]
    bug = [lambda x, y: parca("apartman", x, y + 105, yukseklik=210), lambda x, y: parca("market_rafi", x, y + 100, yukseklik=200),
           lambda x, y: parca("traktor", x, y + 90, yukseklik=170), lambda x, y: parca("konserve", x, y + 90, yukseklik=160)]
    for i in range(4):
        yy = y0 + i * rh
        for j, fn in enumerate((gec[i], bug[i])):
            s.ekle(rect(x0 + j * cw, yy, cw, rh, P["beyaz"], sw=3), fn(x0 + j * cw + cw / 2, yy + rh / 2))
    kaydet(s, OUT, K + "V13")

def V14():  # T sütun yakın plan: kabartmalı iki sütun ve ölçek için öğrenci
    s = Sahne(1600, 1000); y = 900
    s.ekle(rect(0, 0, 1600, 640, GOK, sw=0), rect(0, 640, 1600, 360, TOP, sw=0), t_sutun(550, y, 560, 1), t_sutun(1000, y, 560, 2), k("can_on_duz", 1350, y, 400))
    s.etiket_bandi(1260, 920, 180, 70); kaydet(s, OUT, K + "V14")

# ---------- 2. tur (V15–V20) ----------
def ogutme_tasi(x, y, s=1):
    return (ellipse(x, y, 150 * s, 50 * s, "#A79C8C", sw=3) + ellipse(x, y - 10 * s, 120 * s, 32 * s, "#C2B8A8", sw=2)
            + rect(x - 60 * s, y - 60 * s, 120 * s, 40 * s, "#8E8474", rx=18 * s, sw=3)
            + "".join(circle(x - 80 * s + i * 22 * s, y - 4 * s + (i % 2) * 8 * s, 6 * s, "#E1B74C", sw=1.5) for i in range(8)))

def hayvan_resmi(x, y, s=1, renk="#9C3B2A"):  # duvar resmi: boynuzlu hayvan silüeti
    return (f'<g transform="translate({x},{y}) scale({s})" fill="{renk}" stroke="none">'
            '<path d="M-90,-10 Q-60,-40 20,-35 Q70,-35 85,-15 L95,-40 L100,-60 L108,-38 L105,-10 Q100,10 80,15 L80,60 L68,60 L66,20 '
            'L-40,20 L-48,60 L-60,60 L-62,15 Q-85,10 -95,25 L-100,20 Q-95,0 -90,-10 Z"/>'
            '<path d="M96,-42 Q80,-70 60,-62" fill="none" stroke="' + renk + '" stroke-width="7"/></g>')

def kumas(x, y, w, h):
    c = rect(x, y, w, h, "#EADBB8", rx=6, sw=3)
    for i in range(1, 8): c += line(x + i * w / 8, y, x + i * w / 8, y + h, sw=1.5, color="#B89A68")
    for j in range(1, 6): c += line(x, y + j * h / 6, x + w, y + j * h / 6, sw=1.5, color="#B89A68")
    return c

def V15():  # 2×2 gündelik hayat izleri: öğütme taşı, ağıl, duvar resmi, dokuma
    s = Sahne(1600, 1260); z = lambda: [rect(0, 0, 770, 520, "#F6EEDC", sw=0)]
    p1 = z() + [rect(0, 380, 770, 140, TOP, sw=0), ogutme_tasi(385, 400, 1.6), bugday_demeti(640, 440, 0.8)]
    p2 = [rect(0, 0, 770, 330, GOK, sw=0), rect(0, 330, 770, 190, "#CFE3B4", sw=0)]
    for i in range(9): p2.append(ellipse(90 + i * 75, 300, 40, 26, "#A79C8C", sw=2))
    p2 += [k("koyun", 250, 460, 120), k("koyun", 420, 470, 110, True), k("inek", 600, 470, 170)]
    p3 = [rect(0, 0, 770, 520, "#E8D2A8", sw=0), rect(120, 90, 530, 330, "#F1E2C2", sw=3), hayvan_resmi(385, 260, 1.7)]
    p4 = z() + [kumas(110, 140, 330, 250), kemik_igne(560, 260, 1.3)]
    izgara4(s, [(None, p1), (None, p2), (None, p3), (None, p4)]); kaydet(s, OUT, K + "V15")

def V16():  # Kerpiç yapımı: çamur hazırlama → kalıp → güneşte kurutma → duvar örme
    s = Sahne(1600, 620); renk = [P["acik_sari"], P["acik_mavi"], "#CFE8C0", P["seftali"]]
    for i in range(4):
        x = 30 + i * 400; s.ekle(rect(x, 60, 340, 320, renk[i], rx=20, sw=3)); cx = x + 170
        if i == 0:
            s.ekle(path(f"M{cx-120},330 Q{cx-40},170 {cx+40},330 Z", "#9B6E45", sw=3), path(f"M{cx+20},300 q20,-14 40,0 t40,0 t40,0", "none", sw=4).replace('stroke="#', 'stroke="#') )
            s.ekle(*[line(cx + 40 + j * 12, 210, cx + 70 + j * 12, 250, sw=4, color="#D9B44A") for j in range(5)])
            s.ekle(rect(cx + 30, 290, 100, 30, "#7FB7DD", rx=10, sw=2))
        elif i == 1:
            s.ekle(rect(cx - 120, 200, 240, 100, "#8A5A34", sw=4), rect(cx - 105, 212, 100, 76, "#B98E5A", sw=2), rect(cx + 5, 212, 100, 76, "#B98E5A", sw=2))
        elif i == 2:
            s.ekle(circle(cx + 100, 130, 40, "#F2C230", sw=3), *[rect(cx - 140 + j * 70, 280, 60, 40, "#C9A877", sw=2.5) for j in range(4)])
        else:
            for r_ in range(5):
                for j in range(4): s.ekle(rect(cx - 130 + j * 65 + (r_ % 2) * 30, 320 - r_ * 42, 62, 40, "#C9A877", sw=2.5))
        s.ekle(bos_kutu(x, 410, 340, 90)); s.etiket_bandi(x, 410, 340, 90)
        if i < 3: s.ekle(ok(x + 348, 220, x + 392, 220))
    kaydet(s, OUT, K + "V16")

def V17():  # Obsidyen değiş tokuşu: Kapadokya kaynağı → Çatalhöyük ve güneye
    s = Sahne(1600, 820); pr = turkiye(s, 20, 20, 1560, 700, {})
    kx, ky = pr(34.55, 38.27); cx, cy = pr(32.83, 37.67); gx, gy = pr(36.2, 36.25)
    s.ekle(ok(kx - 10, ky + 5, cx + 30, cy - 5, renk=P["koyu_turuncu"], k=7, uc=26), ok(kx + 5, ky + 20, gx, gy - 10, renk=P["koyu_turuncu"], k=7, uc=26))
    s.ekle(circle(kx, ky, 26, "#2F3A40", sw=3), raptiye_isaret(cx, cy, 62))
    s.ekle(isaret(kx + 45, ky - 45, 22), isaret(cx - 45, cy - 60, 22), isaret(gx + 40, gy + 10, 22))
    s.ekle(pusula_gulu(1480, 120, 60)); s.etiket_bandi(20, 730, 1560, 80); kaydet(s, OUT, K + "V17")

def V18():  # Sınıfta Çatalhöyük maketi: öğretmen, Defne, Emre
    ek = [rect(0, 0, 1600, 640, "#EEF3F6", sw=0), rect(0, 640, 1600, 260, "#D9C7A8", sw=0), parca("pano_bos", 1300, 420, yukseklik=300),
          rect(560, 600, 560, 40, "#A97C50", sw=3), rect(590, 640, 24, 220, "#8A5A34", sw=2), rect(1066, 640, 24, 220, "#8A5A34", sw=2),
          f'<g transform="translate(600,440) scale(0.75)">{catalhoyuk(0, 200, 0.75)}</g>']
    dizi_sahne(s := Sahne(1600, 1000), None, [("ogrt_e_yan_gosteren", 230, 560), ("defne_yan_gosteren", 470, 400), ("emre_on_konusan", 1230, 400)], y=880, ek=ek)
    kaydet(s, OUT, K + "V18")

def V19():  # Göbeklitepe yukarıdan plan: üç dairesel alan, ortada iki büyük sütun
    s = Sahne(1600, 900); s.ekle(rect(0, 0, 1600, 900, "#E9D9B4", sw=0))
    for i, (x, y, r) in enumerate(((380, 420, 230), (850, 360, 190), (1260, 520, 210))):
        s.ekle(circle(x, y, r, "#D9C39A", sw=10))
        for a in range(10):
            import math
            t = a * 2 * math.pi / 10; px, py = x + (r - 8) * math.cos(t), y + (r - 8) * math.sin(t)
            s.ekle(f'<rect x="{px-14}" y="{py-8}" width="28" height="16" fill="#BDB2A0" stroke="#333" stroke-width="2" transform="rotate({math.degrees(t)+90},{px},{py})"/>')
        s.ekle(rect(x - 45, y - 12, 34, 24, "#A89C88", sw=2.5), rect(x + 11, y - 12, 34, 24, "#A89C88", sw=2.5), isaret(x - r * 0.72, y - r * 0.72, 26))
    s.ekle(line(80, 840, 380, 840, sw=6), line(80, 825, 80, 855, sw=4), line(380, 825, 380, 855, sw=4), pusula_gulu(1500, 110, 55))
    s.etiket_bandi(400, 800, 420, 80); kaydet(s, OUT, K + "V19")

def V20():  # Arkeolog kazı günlüğünü anlatıyor: panoda üç not, Can ve Elif
    s = Sahne(1600, 1000)
    ek = [rect(0, 0, 1600, 600, GOK, sw=0), rect(0, 600, 1600, 400, TOP, sw=0), rect(500, 140, 620, 460, "#FFF9EE", rx=12, sw=4),
          rect(800, 600, 20, 240, "#8A5A34", sw=2)]
    dizi_sahne(s, None, [("bilimci_yan_gosteren", 300, 560), ("can_yan_duz", 1300, 420, True), ("elif_yan_duz", 1470, 420, True)], y=880, ek=ek)
    for j in range(3): s.etiket_bandi(530, 170 + j * 140, 560, 120)
    kaydet(s, OUT, K + "V20")

if __name__ == "__main__":
    for a in (sys.argv[1:] or [f"V{i:02d}" for i in range(1, 21)]): globals()[a]()
