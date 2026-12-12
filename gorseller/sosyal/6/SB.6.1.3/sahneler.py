"""SB.6.1.3 · Toplumsal sorunlar ve çözüm önerilerini müzakere — görseller."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.6.1.3_"
fidan = lambda x, y, s=1: rect(x - 6 * s, y - 120 * s, 12 * s, 110 * s, P["kahve"], sw=2) + circle(x, y - 140 * s, 45 * s, P["yesil"], sw=3) + ellipse(x, y - 5 * s, 55 * s, 14 * s, P["kahve"], sw=2)

def V01():  # Sokakta sorunlar: çöp, geçidi kapatan kamyon, gürültü, aç kedi (4 boş işaret)
    s = Sahne(1600, 1000); y = 880
    ek = [cop_torbalari(150, y, 3), k("kamyon", 900, y - 20, 230), gurultu(1260, 300, 1.4), k("kedi", 1480, y, 110)]
    dizi_sahne(s, "ap_sokak", [("nine_yan_duz", 520, 520)], y=y, ek=ek)
    for x, yy in ((220, 700), (900, 560), (1300, 220), (1480, 700)): s.ekle(isaret(x, yy, 30))
    kaydet(s, OUT, K + "V01")

def V02():  # Trafik sıkışıklığı
    s = Sahne(1600, 1000); y = 880
    ek = [k("otobus", 300, y, 200), k("kamyon", 720, y, 210), k("otobus", 1150, y, 200), k("kamyon", 1520, y, 210), gurultu(520, 560), gurultu(940, 560)]
    dizi_sahne(s, "ap_sehir", [], y=y, ek=ek); kaydet(s, OUT, K + "V02")

def V03():  # Önce/sonra: çöplü park → çöp kutuları ve temiz park
    s = Sahne(1600, 820)
    panel(s, 20, 20, 740, 680, [cop_torbalari(80, 640, 3), cop_torbalari(520, 650, 2, 0.8), k("kedi", 400, 650, 90)], arka="ap_park", kenar=P["kirmizi"])
    panel(s, 840, 20, 740, 680, [cop_kutusu(120, 640, P["mavi"]), cop_kutusu(230, 640, P["sari"]), cop_kutusu(340, 640, P["yesil"]), k("elif_yan_yuruyen", 560, 650, 320)], arka="ap_park", kenar=P["yesil"])
    s.ekle(ok(770, 360, 830, 360, k=8, uc=26)); s.etiket_bandi(20, 710, 740, 90).etiket_bandi(840, 710, 740, 90); kaydet(s, OUT, K + "V03")

def V04():  # Muhtarlıkta toplantı: masa çevresinde 4 kişi, 3 balon
    s = Sahne(1600, 1100); y = 1060; ty = 820
    s.ekle(rect(0, 0, 1600, 760, "#F4EFE6", sw=0), rect(0, 760, 1600, 340, "#D9C7A8", sw=0))
    s.ekle(k("baba_yan_oturan", 330, y, 470), k("esnaf_yan_oturan", 560, y, 470), k("nine_yan_oturan", 1050, y, 450, True), k("zeynep_yan_oturan", 1280, y, 400, True), toplanti_masasi(520, ty, 560))
    for i, (x, kx, r) in enumerate(((40, 330, P["acik_sari"]), (580, 820, P["acik_mavi"]), (1120, 1150, "#CFE8C0"))):
        s.ekle(balon(x, 30, 440, 250, kx, 420 if i != 1 else 400, r)); s.etiket_bandi(x + 20, 50, 400, 210)
    kaydet(s, OUT, K + "V04")

def V05():  # Balık kılçığı (neden) şeması: 4 neden kutusu, baş kısmında sorun (çöp)
    s = Sahne(1600, 900)
    s.ekle(line(120, 450, 1240, 450, sw=10), poly([(1240, 380), (1240, 520), (1420, 450)], P["acik_gri"], sw=3), cop_torbalari(1240 + 20, 500, 2, 0.6))
    for i, (x, yy) in enumerate(((330, 140), (780, 140), (330, 760), (780, 760))):
        s.ekle(line(x, yy + (60 if yy < 450 else -60), x + 220, 450, sw=6), bos_kutu(x - 140, yy - 40 if yy < 450 else yy - 20, 280, 80))
        s.etiket_bandi(x - 140, yy - 40 if yy < 450 else yy - 20, 280, 80)
    s.etiket_bandi(1430, 400, 160, 100); kaydet(s, OUT, K + "V05")

def V06():  # Yatay çubuk: mahalle anketi (çöp 18, trafik 14, gürültü 9, sokak hayvanı 6, park eksikliği 11)
    s = Sahne(1600, 1150); x0, w = 330, 1150
    sat = [(lambda x, y: cop_torbalari(x - 60, y + 50, 2, 0.6), 18), (lambda x, y: parca("otobus", x, y + 40, yukseklik=70), 14),
           (lambda x, y: gurultu(x - 20, y, 1.1), 9), (lambda x, y: parca("kedi", x, y + 50, yukseklik=100), 6), (lambda x, y: parca("orman", x, y + 50, yukseklik=100), 11)]
    for i, (fn, v) in enumerate(sat):
        y = 120 + i * 200; s.ekle(rect(60, y - 80, 240, 160, P["acik_gri"], rx=12, sw=3), fn(180, y), rect(x0, y - 50, w * v / 20, 100, P["turuncu"], sw=3))
    s.ekle(line(x0, 20, x0, 1080, sw=4), line(x0, 1080, x0 + w, 1080, sw=4))
    for kk in range(0, 21, 5): s.ekle(line(x0 + w * kk / 20, 1080, x0 + w * kk / 20, 1095, sw=3))
    s.etiket_bandi(x0, 1095, w, 50); kaydet(s, OUT, K + "V06")

def V07():  # Akış: fark et → nedenleri tartış → çözüm üret → oyla → uygula
    s = Sahne(1600, 600); ik = [lambda x: parca("buyutec", x + 125, 300, yukseklik=190), lambda x: balon(x + 30, 120, 190, 110, x + 90, 280, P["beyaz"]),
                                lambda x: parca("ampul", x + 125, 310, yukseklik=200), lambda x: oy_sandigi(x + 125, 320, 0.9), lambda x: fidan(x + 125, 320, 1.2)]
    for i, fn in enumerate(ik):
        x = 30 + i * 314; s.ekle(rect(x, 80, 250, 260, [P["acik_sari"], P["acik_mavi"], "#CFE8C0", P["seftali"], "#E6DDF3"][i], rx=20, sw=3), fn(x), bos_kutu(x, 380, 250, 80))
        s.etiket_bandi(x, 380, 250, 80)
        if i < 4: s.ekle(ok(x + 258, 210, x + 306, 210))
    kaydet(s, OUT, K + "V07")

def V08():  # Dilek-öneri kutusu ve kartlar
    s = Sahne(1600, 1000); s.ekle(rect(0, 0, 1600, 1000, "#F4EFE6", sw=0))
    s.ekle(rect(560, 420, 480, 420, P["ahsap"], rx=12, sw=4), rect(700, 440, 200, 20, P["kontur"], sw=0), rect(600, 520, 400, 120, P["beyaz"], rx=10, sw=3)); s.etiket_bandi(600, 520, 400, 120)
    for i, (x, y, a) in enumerate(((120, 120, -8), (1160, 140, 6), (160, 560, 5), (1180, 560, -5))):
        s.ekle(f'<g transform="rotate({a} {x+160} {y+110})">' + rect(x, y, 320, 220, [P["acik_sari"], P["acik_mavi"], "#CFE8C0", P["seftali"]][i], rx=10, sw=3) +
               "".join(line(x + 30, y + 60 + l * 45, x + 290, y + 60 + l * 45, sw=3, color=P["gri"]) for l in range(4)) + "</g>")
        s.etiket_bandi(x, y, 320, 220)
    kaydet(s, OUT, K + "V08")

def V09():  # 2x2 çözüm uygulamaları: geri dönüşüm, bisiklet, toplu taşıma, ağaçlandırma
    s = Sahne(1600, 1240)
    izgara4(s, [("ap_okul_bahce", [cop_kutusu(260, 500, P["mavi"]), cop_kutusu(380, 500, P["sari"]), cop_kutusu(500, 500, P["yesil"]), k("can_yan_duz", 650, 500, 300, True)]),
                ("ap_park", [k("bisiklet", 380, 500, 200)]),
                ("ap_sokak", [k("otobus", 450, 500, 170), k("dede_yan_duz", 150, 500, 330)]),
                ("ap_park", [k("emre_yan_egilmis", 300, 500, 300), fidan(480, 500)])])
    kaydet(s, OUT, K + "V09")

def V10():  # Oylama tablosu: 4 öneri ikonu × çetele (12, 7, 9, 4)
    s = Sahne(1400, 1100)
    for i, (fn, n) in enumerate(((lambda x, y: cop_kutusu(x, y + 70, P["mavi"], 0.9), 12), (lambda x, y: parca("bisiklet", x, y + 50, yukseklik=100), 7),
                                (lambda x, y: parca("otobus", x, y + 45, yukseklik=80), 9), (lambda x, y: fidan(x, y + 80, 0.9), 4))):
        y = 60 + i * 250; s.ekle(rect(40, y, 300, 220, P["acik_gri"], rx=12, sw=3), fn(190, y + 110), rect(360, y, 1000, 220, P["beyaz"], rx=12, sw=3), cetele(420, y + 75, n))
    kaydet(s, OUT, K + "V10")

def V11():  # Mahalle krokisi: okul, park, pazar yeri, kavşak; 5 boş işaret
    s = Sahne(1600, 1100); s.ekle(rect(0, 0, 1600, 1100, "#EAF2DF", sw=0))
    for x in (560, 1120): s.ekle(rect(x - 45, 0, 90, 1100, P["yer_gri"], sw=0))
    s.ekle(rect(0, 505, 1600, 90, P["yer_gri"], sw=0))
    for xx in range(530, 600, 18): s.ekle(rect(xx, 600, 10, 60, P["beyaz"], sw=0))
    s.ekle(parca("okul", 280, 430, yukseklik=300), parca("orman", 840, 430, yukseklik=220), parca("market_rafi", 1360, 430, yukseklik=220),
           parca("apartman", 280, 1050, yukseklik=360), parca("hastane", 840, 1030, yukseklik=280), parca("cami_dis", 1360, 1040, yukseklik=300))
    for x, y in ((560, 630), (840, 260), (1120, 550), (280, 120), (1360, 700)): s.ekle(isaret(x, y, 30))
    s.ekle(pusula_mini(1530, 70)); kaydet(s, OUT, K + "V11")
def pusula_mini(cx, cy, r=40):
    q = r * 0.25
    return (circle(cx, cy, r * 1.1, P["beyaz"], sw=2.5) + f'<polygon points="{cx},{cy-r} {cx+q},{cy} {cx-q},{cy}" fill="{P["kirmizi"]}" {kontur(2)}/>' + f'<polygon points="{cx},{cy+r} {cx+q},{cy} {cx-q},{cy}" fill="{P["beyaz"]}" {kontur(2)}/>')

def V12():  # Sınıf münazarası: iki grup ve moderatör öğretmen, iki balon
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_sinif", [("ali_yan_duz", 250, 430), ("emre_yan_duz", 420, 430), ("ogrt_k_on_duz", 800, 560), ("defne_yan_duz", 1180, 430, True), ("elif_yan_duz", 1350, 430, True)], y=y)
    s.ekle(balon(40, 30, 520, 220, 340, 400, P["acik_sari"]), balon(1040, 30, 520, 220, 1260, 400, P["acik_mavi"])); s.etiket_bandi(60, 50, 480, 180).etiket_bandi(1060, 50, 480, 180)
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for a in (sys.argv[1:] or [f"V{i:02d}" for i in range(1, 13)]): globals()[a]()
