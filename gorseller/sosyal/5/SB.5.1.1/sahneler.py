"""SB.5.1.1 · Dâhil olduğu gruplar ve roller — görseller (karma yol). Çalıştır: python3 -I sahneler.py [KOD ...]"""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from sos_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__))
K = "SB.5.1.1_"

def V01():  # Aile akşamı: aile grubu ve roller
    s = Sahne(1600, 1000); y = 930
    panel(s, 0, 0, 1600, 900, [
        kisi("dede_yan_oturan", 230, y - 60, 500),
        kisi("baba_yan_gosteren", 640, y - 50, 600, ayna=True),
        kisi("ali_on_duz", 860, y - 45, 470),
        kisi("kerem_on_duz", 1040, y - 45, 360),
        kisi("anne_yan_gosteren", 1330, y - 50, 580, ayna=True),
    ], arka="ap_salon")
    for x in (230, 640, 860, 1040, 1330): s.etiket_bandi(x - 90, 910, 180, 80)
    kaydet(s, OUT, K + "V01")

def V02():  # Sınıf: öğretmen, sınıf başkanı (rozet), öğrenciler
    s = Sahne(1600, 1000); y = 880
    rozet = circle(0, 0, 18, P["kirmizi"], sw=3) + circle(0, 0, 8, P["sari"], sw=2)
    panel(s, 0, 0, 1600, 900, [
        kisi("ogrt_k_yan_gosteren", 330, y, 600, ayna=True),
        kisi("zeynep_on_gosteren", 640, y, 480),
        f'<g transform="translate(675,{y-330})">{rozet}</g>',
        kisi("emre_yan_oturan", 1000, y, 400, ayna=True),
        kisi("elif_yan_oturan", 1250, y, 400, ayna=True),
        kisi("can_yan_oturan", 1490, y, 400, ayna=True),
    ], arka="ap_sinif")
    for x in (330, 640, 1000, 1250, 1490): s.etiket_bandi(x - 90, 910, 180, 80)
    kaydet(s, OUT, K + "V02")

def V03():  # Okul futbol takımı: antrenör, kaptan (kol bandı), oyuncular
    s = Sahne(1600, 1000); y = 860
    bant = lambda x, yy: rect(x - 22, yy, 44, 22, P["sari"], rx=4, sw=2.5)
    ic = [rect(0, 0, 1600, 520, P["acik_mavi"], sw=0), rect(0, 520, 1600, 400, P["cimen"], sw=0),
          f'<rect x="300" y="600" width="1000" height="200" fill="none" stroke="#FFFFFF" stroke-width="6"/><line x1="800" y1="600" x2="800" y2="800" stroke="#FFFFFF" stroke-width="6"/><ellipse cx="800" cy="700" rx="90" ry="40" fill="none" stroke="#FFFFFF" stroke-width="6"/>',
          rect(1440, 420, 12, 110, P["beyaz"], sw=2.5) + rect(1640, 420, 12, 110, P["beyaz"], sw=2.5) + rect(1440, 412, 212, 14, P["beyaz"], sw=2.5),
          kisi("ogrt_e_yan_gosteren", 260, y, 560),
          kisi("emre_on_duz", 620, y, 460), bant(560, y - 315),
          kisi("can_yan_yuruyen", 860, y, 450, ayna=True),
          kisi("defne_on_duz", 1100, y, 450), parca("futbol_topu", 1210, y, yukseklik=80),
          kisi("ali_yan_duz", 1400, y, 460, ayna=True)]
    panel(s, 0, 0, 1600, 900, ic)
    for x in (260, 620, 860, 1100, 1400): s.etiket_bandi(x - 90, 910, 180, 80)
    kaydet(s, OUT, K + "V03")

def V04():  # Elif'in bir günü: 4 panel (sıralama ya da gruplar)
    s = Sahne(1600, 1240); pw, ph = 770, 520
    poz = [(20, 20), (810, 20), (20, 640), (810, 640)]
    sahne = [
        ("ap_mutfak", [kisi("anne_yan_gosteren", 520, 500, 400, ayna=True), kisi("elif_yan_duz", 300, 500, 320)]),
        ("ap_sinif", [kisi("ogrt_k_yan_gosteren", 170, 500, 400), kisi("elif_yan_oturan", 520, 500, 280, ayna=True)]),
        ("ap_park", [kisi("elif_yan_yuruyen", 300, 500, 320), kisi("defne_yan_yuruyen", 470, 500, 320), parca("ip_atlama", 620, 500, yukseklik=110)]),
        ("ap_salon", [kisi("dede_yan_oturan", 230, 500, 330), kisi("elif_yan_oturan", 520, 500, 280, ayna=True), parca("satranc", 375, 400, yukseklik=70)]),
    ]
    for (x, y), (ap, ic) in zip(poz, sahne):
        panel(s, x, y, pw, ph, ic, arka=ap)
        s.ekle(circle(x + 45, y + 45, 30, P["beyaz"], sw=3))  # numara yeri (boş)
        s.etiket_bandi(x, y + ph + 5, pw, 90)
    kaydet(s, OUT, K + "V04")

def V05():  # Kavram şeması: Elif ve dâhil olduğu 4 grup (boş etiket kutuları)
    s = Sahne(1600, 1200); cx, cy = 800, 600
    dallar = [(330, 250, "mustakil_ev", P["acik_sari"]), (1270, 250, "okul", P["acik_mavi"]),
              (330, 950, "futbol_topu", "#CFE8C0"), (1270, 950, "kitap_acik", P["seftali"])]
    for x, y, ad, d in dallar:
        s.ekle(f'<line x1="{cx}" y1="{cy}" x2="{x}" y2="{y}" stroke="{P["gri"]}" stroke-width="8"/>')
    s.ekle(circle(cx, cy, 200, "#FFF6E8", sw=4), kisi("elif_on_duz", cx, cy + 180, 340))
    for x, y, ad, d in dallar:
        s.ekle(daire_ikon(x, y, 130, ad, d))
        by = y + 150 if y > cy else y - 220
        s.ekle(bos_kutu(x - 170, by, 340, 70)); s.etiket_bandi(x - 170, by, 340, 70)
    kaydet(s, OUT, K + "V05")

def V06():  # Önce/sonra karşılaştırma: Ali evde abi, okulda öğrenci
    s = Sahne(1600, 820)
    panel(s, 20, 20, 770, 680, [kisi("ali_yan_oturan", 300, 640, 380), kisi("kerem_yan_oturan", 520, 640, 300, ayna=True),
                                parca("kitap_acik", 410, 470, yukseklik=70)], arka="ap_salon", kenar=P["turuncu"])
    panel(s, 810, 20, 770, 680, [kisi("ogrt_e_yan_gosteren", 170, 640, 470), kisi("ali_yan_yukari", 520, 640, 380, ayna=True)],
          arka="ap_sinif", kenar=P["mavi"])
    s.etiket_bandi(20, 710, 770, 100).etiket_bandi(810, 710, 770, 100)
    kaydet(s, OUT, K + "V06")

def V07():  # Mahalle toplantısı: muhtarlık önünde mahalle grubu
    s = Sahne(1600, 1000); y = 860
    panel(s, 0, 0, 1600, 900, [
        rect(0, 0, 1600, 640, P["acik_mavi"], sw=0), rect(0, 640, 1600, 300, P["yer_gri"], sw=0),
        parca("muhtarlik", 800, 660, genislik=760),
        kisi("baba_yan_gosteren", 330, y, 560),
        kisi("esnaf_on_duz", 560, y, 560), kisi("nine_on_duz", 1000, y, 520),
        kisi("dede_on_duz" if "dede_on_duz" in D else "dede_yan_duz", 1220, y, 540),
        kisi("zeynep_yan_duz", 1430, y, 430, ayna=True)])
    for x in (330, 560, 1000, 1220, 1430): s.etiket_bandi(x - 90, 910, 180, 80)
    kaydet(s, OUT, K + "V07")

def V08():  # Kütüphane kulübü
    s = Sahne(1600, 1000); y = 880
    panel(s, 0, 0, 1600, 900, [
        kisi("ogrt_e_yan_gosteren", 300, y, 590),
        kisi("elif_yan_oturan", 720, y, 400, ayna=True), kisi("can_yan_oturan", 1000, y, 400, ayna=True),
        kisi("zeynep_on_duz", 1300, y, 470), parca("kitap_yigini", 1450, y, yukseklik=120)], arka="ap_kutuphane")
    for x in (300, 720, 1000, 1300): s.etiket_bandi(x - 90, 910, 180, 80)
    kaydet(s, OUT, K + "V08")

def V09():  # Okul tiyatrosu: sahnede oyuncular, salonda öğretmen
    s = Sahne(1600, 1000); y = 700
    panel(s, 0, 0, 1600, 900, [
        kisi("defne_on_gosteren", 600, y, 420), kisi("emre_yan_duz", 950, y, 420, ayna=True),
        kisi("ogrt_k_arka" if "ogrt_k_arka" in D else "ogrt_k_yan_oturan", 300, 930, 330),
        kisi("ali_arka", 1250, 895, 260)], arka="ap_sahne")
    for x in (300, 600, 950, 1250): s.etiket_bandi(x - 90, 910, 180, 80)
    kaydet(s, OUT, K + "V09")

def V10():  # Teneffüs: okul bahçesi, nöbetçi öğretmen, oyun grubu
    s = Sahne(1600, 1000); y = 880
    panel(s, 0, 0, 1600, 900, [
        kisi("ogrt_e_on_duz", 220, y, 560),
        kisi("defne_yan_yukari", 620, y, 420), parca("ip_atlama", 760, y, yukseklik=150), kisi("elif_yan_duz", 900, y, 420, ayna=True),
        kisi("can_yan_yuruyen", 1180, y, 420), parca("futbol_topu", 1320, y, yukseklik=80), kisi("emre_yan_yuruyen", 1470, y, 420, ayna=True)],
        arka="ap_okul_bahce")
    for x in (220, 620, 900, 1180, 1470): s.etiket_bandi(x - 90, 910, 180, 80)
    kaydet(s, OUT, K + "V10")

def _cubuk(s, x0, y0, w, h, degerler, ikonlar, renkler, ust=10, adim=2):
    """Sütun grafik (kodla, hesapla): eksen sayıları ve başlık sonra eklenir (boş bant)."""
    s.ekle(line(x0, y0, x0, y0 - h, sw=4), line(x0, y0, x0 + w, y0, sw=4))
    for k in range(0, ust + 1, adim):
        yy = y0 - h * k / ust
        s.ekle(line(x0 - 12, yy, x0, yy, sw=3))
        if k: s.ekle(kesik(x0, yy, x0 + w, yy, renk=P["acik_gri"], k=3))
    n = len(degerler); bw = w / n * 0.5
    for i, (v, ad, r) in enumerate(zip(degerler, ikonlar, renkler)):
        cx = x0 + w / n * (i + 0.5); bh = h * v / ust
        s.ekle(rect(cx - bw / 2, y0 - bh, bw, bh, r, sw=3))
        s.ekle(daire_ikon(cx, y0 + 80, 55, ad, P["beyaz"], olcek=0.7))
    s.etiket_bandi(x0 - 110, y0 - h - 20, 90, h + 40)

def V11():  # Sütun grafik: Can'ın bir haftada gruplarıyla geçirdiği süre (saat)
    s = Sahne(1600, 1100)
    _cubuk(s, 200, 900, 1300, 760, [8, 6, 4, 2], ["mustakil_ev", "okul", "futbol_topu", "kitap_acik"],
           [P["turuncu"], P["mavi"], P["yesil"], P["mor"]])
    s.etiket_bandi(200, 20, 1300, 90)
    kaydet(s, OUT, K + "V11")

def V12():  # Daire grafik: sınıftaki 24 öğrencinin üye olduğu kulüpler (12-6-4-2)
    import math
    s = Sahne(1600, 1100); cx, cy, r = 600, 560, 420
    dil = [(12, P["mavi"], "futbol_topu"), (6, P["turuncu"], "kitap_acik"), (4, P["yesil"], "boya_paleti"), (2, P["mor"], "gitar")]
    a0 = -90
    for v, rnk, _ in dil:
        a1 = a0 + 360 * v / 24
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        s.ekle(path(f"M{cx},{cy} L{f(x0)},{f(y0)} A{r},{r} 0 {1 if a1-a0>180 else 0} 1 {f(x1)},{f(y1)} Z", rnk, sw=4))
        a0 = a1
    for i, (v, rnk, ad) in enumerate(dil):
        y = 230 + i * 220
        s.ekle(rect(1130, y - 40, 80, 80, rnk, rx=10, sw=3), daire_ikon(1320, y, 70, ad, P["beyaz"]))
        s.etiket_bandi(1410, y - 40, 180, 80)
    kaydet(s, OUT, K + "V12")

def V13():  # Tablo + resim: 3 öğrenci × 4 grup, ✓ / boş hücreler
    s = Sahne(1600, 1150); x0, y0, cw, rh = 330, 40, 300, 250
    s.ekle(rect(x0, y0, cw * 4, rh, "#FFF6E8", sw=3))
    for j, ad in enumerate(["mustakil_ev", "okul", "futbol_topu", "boya_paleti"]):
        s.ekle(daire_ikon(x0 + cw * j + cw / 2, y0 + rh / 2, 90, ad, P["beyaz"]))
    isaret = [[1, 1, 1, 0], [1, 1, 0, 1], [1, 1, 1, 1]]
    for i, ad in enumerate(["ali_on_duz", "zeynep_on_duz", "emre_on_duz"]):
        yy = y0 + rh * (i + 1)
        s.ekle(rect(30, yy, 300, rh, P["acik_gri"], sw=3), kisi(ad, 180, yy + rh - 10, rh - 25))
        for j in range(4):
            s.ekle(rect(x0 + cw * j, yy, cw, rh, P["beyaz"], sw=3))
            if isaret[i][j]:
                xx, ym = x0 + cw * j + cw / 2, yy + rh / 2
                s.ekle(f'<path d="M{xx-50},{ym} L{xx-12},{ym+40} L{xx+55},{ym-45}" fill="none" stroke="{P["koyu_yesil"]}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>')
    kaydet(s, OUT, K + "V13")

def V14():  # Sınıf görev panosu: 4 kart (öğrenci + görev nesnesi), yazı yeri boş
    s = Sahne(1600, 1150)
    s.ekle(mantar_pano(60, 40, 1480, 1060))
    kart = [("defne_on_duz", "su_matarasi"), ("can_on_duz", "kitap_yigini"), ("elif_on_duz", "kalemlik"), ("ali_on_duz", "sabun")]
    for i, (k, n) in enumerate(kart):
        x = 130 + (i % 2) * 700; y = 110 + (i // 2) * 500
        s.ekle(rect(x, y, 640, 440, P["beyaz"], rx=12, sw=3), raptiye(x + 320, y + 18))
        s.ekle(rect(x + 30, y + 50, 250, 360, "#FFF6E8", rx=10, sw=2.5), kisi(k, x + 155, y + 395, 330))
        s.ekle(daire_ikon(x + 460, y + 170, 110, n, P["acik_sari"]))
        for l in range(2): s.ekle(line(x + 330, y + 330 + l * 50, x + 600, y + 330 + l * 50, sw=3, color=P["gri"]))
        s.etiket_bandi(x + 320, y + 300, 290, 110)
    kaydet(s, OUT, K + "V14")

def V15():  # Bayram ziyareti: geniş aile sofrada
    s = Sahne(1600, 1000); y = 880
    panel(s, 0, 0, 1600, 900, [
        kisi("nine_yan_oturan", 330, y, 470), kisi("dede_yan_oturan", 560, y, 480),
        parca("yemek_sofrasi", 860, y, yukseklik=330),
        kisi("anne_yan_oturan", 1170, y, 460, ayna=True), kisi("ece_on_duz", 1320, y, 340),
        kisi("ali_on_gosteren", 1450, y, 420, ayna=True)], arka="ap_salon")
    for x in (330, 560, 1170, 1320, 1450): s.etiket_bandi(x - 80, 910, 160, 80)
    kaydet(s, OUT, K + "V15")

def V16():  # Çevre kulübü parkta: görev dağılımı (fidan, çöp toplama, sulama)
    s = Sahne(1600, 1000); y = 880
    torba = lambda x: path(f"M{x-40},{y-10} Q{x-55},{y-120} {x-20},{y-140} L{x+20},{y-140} Q{x+55},{y-120} {x+40},{y-10} Z", P["koyu_gri"], sw=3)
    fidan = lambda x: rect(x - 6, y - 120, 12, 110, P["kahve"], sw=2) + circle(x, y - 140, 45, P["yesil"], sw=3) + ellipse(x, y - 5, 55, 14, P["kahve"], sw=2)
    panel(s, 0, 0, 1600, 900, [
        kisi("ogrt_k_yan_gosteren", 230, y, 560),
        kisi("emre_yan_egilmis", 560, y, 400), fidan(700),
        kisi("defne_yan_yuruyen", 950, y, 430), torba(1060),
        kisi("can_yan_duz", 1330, y, 430, ayna=True), parca("su_matarasi", 1200, y, yukseklik=110)],
        arka="ap_park")
    for x in (230, 560, 950, 1330): s.etiket_bandi(x - 90, 910, 180, 80)
    kaydet(s, OUT, K + "V16")

if __name__ == "__main__":
    adlar = sys.argv[1:] or [f"V{i:02d}" for i in range(1, 17)]
    for a in adlar: globals()[a]()
