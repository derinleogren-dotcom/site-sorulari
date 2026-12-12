"""SB.5.2.3 · Afetlerin etkilerini azaltmaya yönelik farkındalık etkinliği — görseller."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from sos_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.5.2.3_"

def sira(x, y, w=230, h=150):  # önden okul sırası (masa), üst yüzey y
    return rect(x, y, w, 22, P["ahsap"], rx=4) + rect(x + 10, y + 22, 14, h, P["koyu_gri"]) + rect(x + w - 24, y + 22, 14, h, P["koyu_gri"])
def fener(x, y, s=1):  # el feneri: gövde, düğme, geniş başlık, sarı cam ve ışık
    b = rect(x - 16 * s, y - 85 * s, 32 * s, 85 * s, "#4A4E54", rx=6 * s, sw=2.5) + rect(x - 6 * s, y - 60 * s, 12 * s, 16 * s, P["kirmizi"], rx=3 * s, sw=1.5)
    h = f'<polygon points="{x-30*s},{y-118*s} {x+30*s},{y-118*s} {x+16*s},{y-85*s} {x-16*s},{y-85*s}" fill="#6B6F75" {kontur(2.5)}/>'
    l = f'<ellipse cx="{x}" cy="{y-118*s}" rx="{30*s}" ry="{8*s}" fill="{P["sari"]}" {kontur(2)}/>'
    isik = "".join(f'<line x1="{x+dx*s}" y1="{y-130*s}" x2="{x+dx*2.2*s}" y2="{y-165*s}" stroke="#F2C230" stroke-width="{5*s}" stroke-linecap="round"/>' for dx in (-18, 0, 18))
    return b + h + l + isik
def ilkyardim(x, y, s=1):
    return rect(x - 60 * s, y - 80 * s, 120 * s, 80 * s, P["beyaz"], rx=10, sw=3) + rect(x - 10 * s, y - 68 * s, 20 * s, 56 * s, P["kirmizi"], sw=0) + rect(x - 28 * s, y - 50 * s, 56 * s, 20 * s, P["kirmizi"], sw=0)
def duduk(x, y, s=1):  # düdük: gövde, ağızlık, ses deliği, halka
    g = rect(x - 30 * s, y - 50 * s, 64 * s, 44 * s, P["turuncu"], rx=20 * s, sw=2.5) + rect(x - 62 * s, y - 50 * s, 40 * s, 18 * s, P["turuncu"], rx=4 * s, sw=2.5)
    d = rect(x - 18 * s, y - 50 * s, 16 * s, 10 * s, "#333333", rx=2 * s, sw=0)
    h = f'<circle cx="{x+44*s}" cy="{y-28*s}" r="{12*s}" fill="none" stroke="#4A4E54" stroke-width="{5*s}"/>'
    return g + d + h
def ates(x, y, s=1):
    return (path(f"M{x},{y} C{x-60*s},{y-40*s} {x-40*s},{y-110*s} {x},{y-170*s} C{x+20*s},{y-110*s} {x+60*s},{y-90*s} {x+50*s},{y-30*s} Z", P["koyu_turuncu"], sw=2.5)
            + path(f"M{x},{y} C{x-30*s},{y-30*s} {x-15*s},{y-70*s} {x+5*s},{y-100*s} C{x+20*s},{y-60*s} {x+35*s},{y-40*s} {x+25*s},{y-10*s} Z", P["sari"], sw=2))

def V01():  # Deprem tatbikatı: çök-kapan-tutun
    s = Sahne(1600, 1000); y = 880; ty = 700
    ek = []
    for x, ad in ((520, "emre_yan_egilmis"), (880, "elif_yan_egilmis"), (1240, "can_yan_egilmis")):
        ek += [k(ad, x + 150, y, 250), sira(x, y - 300, 300, 278)]
    dizi_sahne(s, "ap_sinif", [("ogrt_k_yan_gosteren", 260, 580)], y=y, ek=ek)
    for x in (675, 1015, 1355): s.etiket_bandi(x - 85, 910, 170, 80)
    kaydet(s, OUT, K + "V01")

def V02():  # Toplanma alanına tahliye
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_okul_bahce", [("ogrt_e_yan_gosteren", 1420, 560, True), ("ali_yan_yuruyen", 380, 380), ("zeynep_yan_yuruyen", 560, 380),
                                     ("defne_yan_yuruyen", 740, 380), ("can_yan_yuruyen", 920, 380)], y=y, ek=[k("toplanma_alani", 1180, y - 20, 360)])
    kaydet(s, OUT, K + "V02")

def V03():  # Deprem çantası ve çevresinde 8 nesne (6 uygun, 2 uygunsuz)
    s = Sahne(1600, 1150); cx, cy = 800, 560
    s.ekle(circle(cx, cy, 230, "#FFF6E8", sw=4), parca("deprem_cantasi", cx, cy, yukseklik=300, capa="merkez"))
    nes = [(260, 200, lambda x, y: parca("su_matarasi", x, y + 90, yukseklik=170)), (800, 110, lambda x, y: fener(x, y + 85, 0.95)),
           (1340, 200, lambda x, y: ilkyardim(x, y + 70, 1.4)), (1400, 560, lambda x, y: parca("pil", x, y + 60, yukseklik=120)),
           (1340, 920, lambda x, y: parca("konserve", x, y + 70, yukseklik=140)), (800, 1010, lambda x, y: duduk(x, y + 40, 1.4)),
           (260, 920, lambda x, y: parca("oyuncak_araba", x, y + 50, yukseklik=100)), (200, 560, lambda x, y: parca("futbol_topu", x, y + 60, yukseklik=120))]
    for x, y, fn in nes:
        s.ekle(rect(x - 110, y - 90, 220, 190, P["beyaz"], rx=16, sw=3), fn(x, y), circle(x - 90, y - 72, 22, P["beyaz"], sw=2.5))
    kaydet(s, OUT, K + "V03")

def V04():  # Farkındalık afişi (belge)
    s = Sahne(1200, 1600)
    s.ekle(rect(80, 60, 1040, 1480, "#FDE7D3", rx=24, sw=4), rect(130, 110, 940, 180, P["beyaz"], rx=16, sw=3)); s.etiket_bandi(130, 110, 940, 180)
    for i, ad in enumerate(["deprem_cantasi", "toplanma_alani", "yangin_sondurucu"]):
        y = 360 + i * 380
        s.ekle(circle(270, y + 140, 130, P["beyaz"], sw=3), parca(ad, 270, y + 140, yukseklik=190, capa="merkez"))
        for l in range(3): s.ekle(line(450, y + 70 + l * 70, 1040, y + 70 + l * 70, sw=3, color=P["gri"]))
        s.etiket_bandi(440, y + 40, 610, 200)
    kaydet(s, OUT, K + "V04")

def V05():  # Etkinlik aşamaları: plan → hazırlık → uygulama → değerlendirme
    s = Sahne(1600, 600)
    for i, (ad, d) in enumerate([("kitap_acik", P["acik_sari"]), ("boya_paleti", P["acik_mavi"]), ("sahne_konferans", "#CFE8C0"), ("pano_bos", P["seftali"])]):
        x = 40 + i * 395
        s.ekle(kutu_ikon(x, 80, 320, 300, ad, d), bos_kutu(x, 420, 320, 80)); s.etiket_bandi(x, 420, 320, 80)
        if i < 3: s.ekle(ok(x + 330, 230, x + 388, 230))
    kaydet(s, OUT, K + "V05")

def V06():  # Gruplu sütun grafik: etkinlik öncesi/sonrası (çanta 4→11, toplanma alanını bilen 6→14, sabitlenmiş dolap 2→9)
    s = Sahne(1600, 1100); x0, y0, w, h, ust = 200, 860, 1300, 720, 16
    s.ekle(line(x0, y0, x0, y0 - h, sw=4), line(x0, y0, x0 + w, y0, sw=4))
    for kk in range(0, ust + 1, 2):
        yy = y0 - h * kk / ust; s.ekle(line(x0 - 12, yy, x0, yy, sw=3))
        if kk: s.ekle(kesik(x0, yy, x0 + w, yy, renk=P["acik_gri"], k=3))
    for i, (a, b, ad) in enumerate([(4, 11, "deprem_cantasi"), (6, 14, "toplanma_alani"), (2, 9, "kitaplik")]):
        cx = x0 + w / 3 * (i + 0.5)
        for j, (v, r) in enumerate(((a, P["gri"]), (b, P["turuncu"]))):
            bh = h * v / ust; s.ekle(rect(cx - 130 + j * 135, y0 - bh, 120, bh, r, sw=3))
        s.ekle(daire_ikon(cx, y0 + 85, 60, ad, P["beyaz"], olcek=0.7))
    s.ekle(rect(1180, 40, 50, 40, P["gri"], sw=3), rect(1180, 100, 50, 40, P["turuncu"], sw=3))
    s.etiket_bandi(1240, 30, 300, 120).etiket_bandi(x0 - 110, y0 - h - 20, 90, h + 40)
    kaydet(s, OUT, K + "V06")

def V07():  # 2x2 afet türleri: deprem, sel, heyelan, orman yangını
    s = Sahne(1600, 1240)
    agac = lambda x: rect(x - 8, 380, 16, 120, P["kahve"], sw=2) + circle(x, 360, 60, P["koyu_yesil"], sw=2.5)
    izgara4(s, [("ap_sokak", [k("catlak_bina", 385, 510, 380)]), ("ap_koy", [k("sel", 385, 520, 300)]),
                ("ap_dag", [k("heyelan", 385, 520, 330)]),
                (None, [rect(0, 0, 770, 520, "#F6D6B8", sw=0), rect(0, 440, 770, 80, P["kahve"], sw=0)] + [agac(x) for x in (120, 300, 480, 650)] + [ates(x, 470, 1.3) for x in (210, 400, 580)])])
    kaydet(s, OUT, K + "V07")

def V08():  # Önce/sonra: sabitlenmemiş / duvara sabitlenmiş kitaplık
    s = Sahne(1600, 820)
    kw = 520 * oran("kitaplik"); xl, xr = 390 - kw / 2, 390 + kw / 2
    kayis = (rect(xl - 10, 108, 70, 26, P["kontur"], rx=4, sw=2) + rect(xl - 10, 108, 26, 70, P["kontur"], rx=4, sw=2) +
             rect(xr - 60, 108, 70, 26, P["kontur"], rx=4, sw=2) + rect(xr - 16, 108, 26, 70, P["kontur"], rx=4, sw=2))
    panel(s, 20, 20, 740, 680, [k("kitaplik", 390, 640, 520, False) .replace('opacity="1"', 'opacity="1"'), k("kerem_on_duz", 640, 640, 260)], arka="ap_salon", kenar=P["kirmizi"])
    s.ekle(f'<g transform="rotate(8 410 660)"></g>')
    panel(s, 840, 20, 740, 680, [k("kitaplik", 390, 640, 520), kayis, k("kerem_on_duz", 640, 640, 260)], arka="ap_salon", kenar=P["yesil"])
    s.etiket_bandi(20, 710, 740, 90).etiket_bandi(840, 710, 740, 90)
    kaydet(s, OUT, K + "V08")

def V09():  # Okul konferansı: itfaiye görevlisi sunum yapıyor
    s = Sahne(1600, 1000)
    dizi_sahne(s, "ap_sahne", [("itfaiye_yan_gosteren", 700, 450, False, 700), ("yangin_sondurucu", 880, 120, False, 700),
                                ("ali_arka", 300, 280, False, 895), ("zeynep_arka", 560, 280, False, 895), ("emre_arka", 1050, 280, False, 895), ("elif_arka", 1310, 280, False, 895)], y=880)
    kaydet(s, OUT, K + "V09")

def V10():  # Yangın söndürücü eğitimi okul bahçesinde
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_okul_bahce", [("itfaiye_yan_gosteren", 330, 580), ("defne_yan_duz", 700, 420), ("yangin_sondurucu", 790, 150),
                                     ("ogrt_k_on_duz", 1400, 560), ("can_on_duz", 1180, 420)], y=y, ek=[ates(1000, y, 1.2)])
    kaydet(s, OUT, K + "V10")

def V11():  # Değerlendirme panosu: yeşil 7, sarı 4, kırmızı 2 yapışkan not
    s = Sahne(1600, 1150); s.ekle(mantar_pano(60, 40, 1480, 1060))
    for j, (r, n) in enumerate(((P["yesil"], 7), (P["sari"], 4), (P["kirmizi"], 2))):
        x = 140 + j * 460
        s.ekle(rect(x, 90, 400, 120, r, rx=14, sw=3))
        yuz = circle(x + 200, 150, 42, P["beyaz"], sw=3) + circle(x + 185, 140, 5, P["kontur"], sw=0) + circle(x + 215, 140, 5, P["kontur"], sw=0)
        agiz = {0: f"M{x+180},{162} Q{x+200},{180} {x+220},{162}", 1: f"M{x+180},{168} L{x+220},{168}", 2: f"M{x+180},{174} Q{x+200},{156} {x+220},{174}"}[j]
        s.ekle(yuz, f'<path d="{agiz}" fill="none" stroke="{P["kontur"]}" stroke-width="4" stroke-linecap="round"/>')
        for m in range(n):
            xx = x + 20 + (m % 2) * 190; yy = 250 + (m // 2) * 200
            s.ekle(rect(xx, yy, 170, 170, r, rx=6, sw=2.5, extra='opacity="0.85"'), raptiye(xx + 85, yy + 14))
    kaydet(s, OUT, K + "V11")

def V12():  # Kontrol listesi: 6 adım, 4'ü işaretli
    s = Sahne(1200, 1500); s.ekle(rect(60, 40, 1080, 1420, P["beyaz"], rx=20, sw=4))
    adim = ["kitap_acik", "boya_paleti", "deprem_cantasi", "toplanma_alani", "sahne_konferans", "pano_bos"]
    for i, ad in enumerate(adim):
        y = 100 + i * 225
        s.ekle(rect(110, y, 200, 190, "#FFF6E8", rx=14, sw=3), parca(ad, 210, y + 95, yukseklik=140, capa="merkez"))
        s.ekle(rect(340, y + 50, 600, 90, P["beyaz"], rx=12, sw=3)); s.etiket_bandi(340, y + 50, 600, 90)
        s.ekle(rect(980, y + 45, 100, 100, P["beyaz"], rx=12, sw=3))
        if i < 4: s.ekle(tik(1030, y + 95, 0.8))
    kaydet(s, OUT, K + "V12")

def V13():  # Deprem anı ve sonrası 4 panel (sıralama)
    s = Sahne(1600, 1240)
    izgara4(s, [("ap_okul_bahce", [k("toplanma_alani", 560, 500, 250), k("zeynep_yan_duz", 320, 500, 320), k("ali_yan_duz", 200, 500, 320)]),
                ("ap_sinif", [k("elif_yan_egilmis", 380, 500, 220), sira(265, 340)]),
                ("ap_salon", [k("anne_yan_duz", 250, 500, 380), k("deprem_cantasi", 420, 500, 140), k("kerem_on_duz", 560, 500, 260)]),
                ("ap_sinif", [k("can_yan_yuruyen", 350, 500, 320), k("emre_yan_yuruyen", 520, 500, 320)])])
    kaydet(s, OUT, K + "V13")

def V14():  # Kuşbakışı tahliye krokisi: sınıflar, koridor, merdiven, çıkış, toplanma alanı
    s = Sahne(1600, 1100)
    s.ekle(rect(0, 0, 1600, 1100, "#EAF2DF", sw=0), rect(60, 60, 1000, 700, P["beyaz"], sw=5))
    s.ekle(rect(60, 360, 1000, 120, P["acik_gri"], sw=3))
    for i in range(4):
        s.ekle(rect(60 + i * 250, 60, 250, 300, "#FFF6E8", sw=3), rect(60 + i * 250, 480, 250, 280, "#FFF6E8", sw=3))
        s.ekle(rect(150 + i * 250, 352, 70, 16, P["beyaz"], sw=2), rect(150 + i * 250, 472, 70, 16, P["beyaz"], sw=2))
        s.ekle(circle(110 + i * 250, 110, 26, P["beyaz"], sw=3), circle(110 + i * 250, 710, 26, P["beyaz"], sw=3))
    for j in range(6): s.ekle(line(980 + j * 14, 380, 980 + j * 14, 460, sw=3))
    s.ekle(rect(1052, 380, 16, 80, P["yesil"], sw=2))
    s.ekle(rect(1220, 300, 320, 320, "#9CCB78", rx=10, sw=4), parca("toplanma_alani", 1380, 540, yukseklik=200))
    for x in (250, 500, 750): s.ekle(ok(x - 40, 420, x + 140, 420, renk=P["yesil"], k=8))
    s.ekle(ok(1070, 420, 1210, 440, renk=P["yesil"], k=10, uc=30), pusula_gulu_basit(1500, 110))
    s.etiket_bandi(60, 800, 1480, 260)
    kaydet(s, OUT, K + "V14")

def pusula_gulu_basit(cx, cy, r=50):
    q = r * 0.25
    return (circle(cx, cy, r * 1.1, P["beyaz"], sw=2.5) + f'<polygon points="{cx},{cy-r} {cx+q},{cy} {cx-q},{cy}" fill="{P["kirmizi"]}" {kontur(2)}/>'
            + f'<polygon points="{cx},{cy+r} {cx+q},{cy} {cx-q},{cy}" fill="{P["beyaz"]}" {kontur(2)}/>')

def afis(x, y, w=300, h=380):  # pano üstünde farkındalık afişi (başlık şeridi boş)
    return (rect(x, y, w, h, P["beyaz"], rx=8, sw=3) + rect(x + 15, y + 15, w - 30, 60, "#FCE3CF", rx=6, sw=2)
            + parca("deprem_cantasi", x + w * 0.3, y + h * 0.62, yukseklik=h * 0.33) + parca("toplanma_alani", x + w * 0.72, y + h * 0.62, yukseklik=h * 0.28)
            + "".join(rect(x + 30, y + h * 0.7 + i * 30, w - 60, 8, "#C9CDD1", sw=0) for i in range(3)))

def V15():  # Okul bahçesinde afiş asma (uygulama)
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_okul_bahce", [("elif_yan_yukari", 560, 450), ("emre_yan_duz", 1130, 450, True), ("ogrt_k_yan_gosteren", 1390, 560, True)], y=y,
               ek=[parca("pano_bos", 820, y, yukseklik=560), afis(690, 420, 260, 320)])
    s.etiket_bandi(705, 437, 230, 48)
    kaydet(s, OUT, K + "V15")

def V16():  # Evde deprem çantası hazırlığı
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_salon", [("anne_yan_gosteren", 420, 560), ("ali_yan_duz", 820, 450, True)], y=y,
               ek=[parca("deprem_cantasi", 1120, y, yukseklik=230), parca("radyo", 1330, y, yukseklik=90), fener(1440, y, 0.9), ilkyardim(1240, y, 0.8), duduk(1530, y, 0.8)])
    s.ekle(balon(60, 30, 620, 200, 420, 300, P["acik_sari"])); s.etiket_bandi(80, 50, 580, 160)
    kaydet(s, OUT, K + "V16")

def V17():  # Sınıfta afet sunumu
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_sinif", [("zeynep_on_gosteren", 330, 470), ("ali_arka", 820, 430), ("elif_arka", 1080, 430), ("can_arka", 1340, 440)], y=y,
               ek=[parca("pano_bos", 620, y - 260, yukseklik=330), afis(520, 330, 200, 250)])
    s.ekle(balon(60, 30, 720, 200, 330, 330, P["acik_mavi"])); s.etiket_bandi(80, 50, 680, 160)
    kaydet(s, OUT, K + "V17")

def V18():  # Sokakta broşür dağıtımı
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_market", [("esnaf_yan_duz", 380, 560), ("ayse_yan_duz", 900, 440, True), ("yusuf_yan_duz", 1180, 450, True)], y=y,
               ek=[rect(820, 610, 60, 80, P["beyaz"], rx=4, sw=2.5), rect(1100, 620, 60, 80, P["beyaz"], rx=4, sw=2.5)])
    s.ekle(balon(560, 30, 900, 200, 900, 400, P["acik_yesil"] if "acik_yesil" in P else "#D7EFC8")); s.etiket_bandi(580, 50, 860, 160)
    kaydet(s, OUT, K + "V18")

def V19():  # Heyelan riskli yamaçta ağaçlandırma
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_dag", [("isci_yan_gosteren", 300, 560), ("ali_yan_egilmis", 820, 400, True), ("zeynep_yan_egilmis", 1120, 400, True)], y=y,
               ek=[parca("heyelan", 1440, y, yukseklik=330)] + [parca("orman", 560 + i * 180, y - 40 * (i % 2), yukseklik=110) for i in range(5)])
    kaydet(s, OUT, K + "V19")

def V20():  # Dere kenarında sel riski incelemesi
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_koy", [("ogrt_e_yan_gosteren", 1000, 560, True), ("emre_yan_duz", 1260, 450, True), ("elif_yan_duz", 1460, 440, True)], y=y,
               ek=[parca("sel", 430, y, yukseklik=430)])
    s.ekle(balon(820, 30, 740, 200, 980, 310, P["acik_sari"])); s.etiket_bandi(840, 50, 700, 160)
    kaydet(s, OUT, K + "V20")

def V21():  # 2×2 farkındalık etkinlik türleri
    s = Sahne(1600, 1240)
    izgara4(s, [("ap_okul_bahce", [parca("pano_bos", 300, 500, yukseklik=380), afis(200, 150, 200, 230), k("elif_yan_duz", 600, 500, 330, True)]),
                ("ap_sinif", [sira(260, 330, 280, 170), k("ali_yan_egilmis", 400, 500, 230)]),
                ("ap_sahne", [k("can_on_gosteren", 385, 470, 330)]),
                ("ap_dag", [parca("orman", 200, 480, yukseklik=120), parca("orman", 330, 470, yukseklik=110), k("zeynep_yan_egilmis", 560, 500, 270, True)])])
    kaydet(s, OUT, K + "V21")

def V22():  # Veli toplantısında öğrenci sunumu
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_sahne", [("can_on_gosteren", 640, 420, False, 740), ("anne_yan_duz", 1080, 640, True, 1010), ("baba_yan_duz", 1290, 680, True, 1030), ("dede_yan_duz", 1480, 640, True, 1010)], y=y)
    kaydet(s, OUT, K + "V22")

def V23():  # Mahallede toplanma alanı tatbikatı
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_park", [("isci_yan_gosteren", 330, 560), ("nine_yan_duz", 880, 520, True), ("anne_yan_duz", 1090, 550, True), ("kerem_yan_duz", 1280, 400, True)], y=y,
               ek=[parca("toplanma_alani", 620, y, yukseklik=300)])
    s.ekle(balon(40, 30, 620, 200, 330, 310, P["acik_sari"])); s.etiket_bandi(60, 50, 580, 160)
    kaydet(s, OUT, K + "V23")

if __name__ == "__main__":
    for a in (sys.argv[1:] or [f"V{i:02d}" for i in range(1, 15)]): globals()[a]()
