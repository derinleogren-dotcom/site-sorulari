"""SB.5.1.2 · Kültürel özelliklere saygı ve birlikte yaşama — görseller."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from sos_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.5.1.2_"

def masa(x, y, w):  # sergi masası (kodla), üst yüzey y
    return rect(x, y, w, 26, P["ahsap"], rx=6) + rect(x + 20, y + 26, 18, 150, P["kahve"]) + rect(x + w - 38, y + 26, 18, 150, P["kahve"]) + rect(x + 10, y + 26, w - 20, 60, "#F3E3C8", sw=2.5)

def V01():  # Kültür şenliği: dört stant
    s = Sahne(1600, 1000); y = 880; ty = 700
    ek = [masa(60, ty, 340), masa(440, ty, 340), masa(820, ty, 340), masa(1200, ty, 340),
          k("cini_tabak", 230, ty + 4, 130), k("ebru", 610, ty + 4, 150), k("davul_zurna", 990, ty + 4, 150), k("cay_takimi", 1370, ty + 4, 130)]
    dizi_sahne(s, "ap_okul_bahce", [("defne_on_duz", 140, 360), ("can_yan_duz", 360, 360, True), ("zeynep_on_gosteren", 700, 360),
                                     ("emre_yan_duz", 1080, 360, True), ("elif_on_duz", 1300, 360), ("ogrt_e_yan_gosteren", 1520, 470, True)], y=y, ek=ek)
    kaydet(s, OUT, K + "V01")

def V02():  # Yeni komşuya hoş geldin ziyareti
    s = Sahne(1600, 1000); y = 880
    ek = [k("mustakil_ev", 1150, y - 20, 640)]
    dizi_sahne(s, "ap_sokak", [("anne_yan_duz", 380, 560), ("elif_yan_duz", 600, 420), ("bayram_sekeri", 690, 90, False, y - 230),
                                ("nine_on_duz", 1150, 520)], y=y, ek=ek)
    kaydet(s, OUT, K + "V02")

def V03():  # Bayramda büyükleri ziyaret
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_salon", [("dede_yan_oturan", 360, 480), ("nine_yan_oturan", 620, 470), ("ali_yan_egilmis", 950, 420, True),
                                ("ece_on_duz", 1180, 330), ("bayram_sekeri", 1310, 100, False, y - 150), ("baba_on_duz", 1480, 580)], y=y,
               ek=[rect(1240, y - 150, 140, 150, P["ahsap"], rx=6, sw=3)])
    kaydet(s, OUT, K + "V03")

def V04():  # Önce/sonra: grup dışında kalan Can → gruba katılan Can
    s = Sahne(1600, 820)
    panel(s, 20, 20, 770, 680, [k("defne_yan_duz", 170, 640, 330), k("emre_yan_duz", 330, 640, 330, True), k("ali_yan_duz", 270, 640, 300),
                                k("can_yan_oturan", 650, 640, 280, True)], arka="ap_okul_bahce", kenar=P["kirmizi"])
    panel(s, 810, 20, 770, 680, [k("defne_yan_duz", 150, 640, 330), k("can_on_gosteren", 330, 640, 330), k("davul_zurna", 410, 640, 70),
                                 k("emre_yan_duz", 520, 640, 330, True), k("ali_yan_duz", 650, 640, 330, True)], arka="ap_okul_bahce", kenar=P["yesil"])
    s.etiket_bandi(20, 710, 770, 100).etiket_bandi(810, 710, 770, 100)
    kaydet(s, OUT, K + "V04")

def V05():  # Kavram şeması: kültürel ögeler
    s = Sahne(1600, 1200); cx, cy = 800, 600
    dallar = [(300, 270, "cay_takimi", P["acik_sari"]), (1300, 270, "davul_zurna", P["acik_mavi"]),
              (300, 930, "ebru", "#CFE8C0"), (1300, 930, "yemek_sofrasi", P["seftali"]), (800, 200, "kilim_tezgahi", "#E6DDF3")]
    for x, y, *_ in dallar: s.ekle(f'<line x1="{cx}" y1="{cy}" x2="{x}" y2="{y}" stroke="{P["gri"]}" stroke-width="8"/>')
    s.ekle(circle(cx, cy, 190, "#FFF6E8", sw=4), parca("hali", cx, cy, genislik=260, capa="merkez"))
    for x, y, ad, d in dallar:
        s.ekle(daire_ikon(x, y, 120, ad, d))
        by = y + 140 if y > cy else (y + 140 if x != 800 else 8)
        bx = x - 150
        s.ekle(bos_kutu(bx, by, 300, 64)); s.etiket_bandi(bx, by, 300, 64)
    s.etiket_bandi(cx - 150, cy + 200, 300, 64)
    kaydet(s, OUT, K + "V05")

def V06():  # İki aile ortak sofrada
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_salon", [("baba_yan_oturan", 260, 470), ("anne_yan_oturan", 470, 460), ("yemek_sofrasi", 800, 340),
                                ("esnaf_yan_oturan", 1120, 470, True), ("nine_yan_oturan", 1340, 450, True),
                                ("zeynep_on_duz", 1520, 400)], y=y)
    kaydet(s, OUT, K + "V06")

def V07():  # Pano: dört kültür ögesi kartı (belge)
    s = Sahne(1600, 1150); s.ekle(mantar_pano(60, 40, 1480, 1060))
    for i, ad in enumerate(["kilim_tezgahi", "cini_tabak", "ebru", "hat_kalem"]):
        x = 130 + (i % 2) * 700; y = 110 + (i // 2) * 500
        s.ekle(rect(x, y, 640, 440, P["beyaz"], rx=12, sw=3), raptiye(x + 320, y + 18),
               rect(x + 30, y + 50, 300, 300, "#FFF6E8", rx=10, sw=2.5), parca(ad, x + 180, y + 200, yukseklik=230, capa="merkez"))
        for l in range(4): s.ekle(line(x + 360, y + 110 + l * 60, x + 600, y + 110 + l * 60, sw=3, color=P["gri"]))
        s.etiket_bandi(x + 350, y + 80, 260, 260)
    kaydet(s, OUT, K + "V07")

def V08():  # Resimli grafik: sınıfta en sevilen kültürel etkinlik (her simge 2 öğrenci)
    s = Sahne(1600, 900)
    piktogram(s, 120, 150, [("davul_zurna", 5), ("ebru", 3.5), ("cay_takimi", 2), ("kilim_tezgahi", 1.5)])
    s.ekle(rect(1180, 720, 340, 120, "#FFF6E8", rx=14, sw=3))
    cx, y = 1250, 780
    s.ekle(circle(cx, y - 14, 19, P["turuncu"], sw=2.5), path(f"M{cx-34},{y+40} Q{cx-34},{y+8} {cx},{y+8} Q{cx+34},{y+8} {cx+34},{y+40} Z", P["turuncu"], sw=2.5))
    s.etiket_bandi(1300, 730, 210, 100); s.etiket_bandi(100, 20, 1400, 70)
    kaydet(s, OUT, K + "V08")

def V09():  # Cami ziyareti: sessiz ve saygılı bekleyen öğrenciler
    s = Sahne(1600, 1000); y = 880
    ek = [rect(0, 0, 1600, 650, P["acik_mavi"], sw=0), rect(0, 650, 1600, 300, P["yer_gri"], sw=0), k("cami_dis", 1100, 690, 600)]
    dizi_sahne(s, None, [("ogrt_k_yan_gosteren", 250, 560), ("zeynep_yan_duz", 500, 420), ("can_yan_duz", 650, 420), ("defne_yan_duz", 800, 420)], y=y, ek=ek)
    kaydet(s, OUT, K + "V09")

def V10():  # Sınıfta kültür sunumu
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_sinif", [("defne_on_gosteren", 420, 470), ("cini_tabak", 560, 110, False, y - 280),
                                ("ali_yan_oturan", 900, 400, True), ("elif_yan_oturan", 1140, 400, True), ("emre_yan_oturan", 1380, 400, True)], y=y,
               ek=[rect(500, y - 280, 120, 280, P["ahsap"], sw=3)])
    kaydet(s, OUT, K + "V10")

def V11():  # Akış şeması: tanıma → saygı → paylaşma → birlikte yaşama (4 kutu)
    s = Sahne(1600, 700)
    kutu = [("kitap_acik", P["acik_mavi"]), ("cay_takimi", P["acik_sari"]), ("yemek_sofrasi", "#CFE8C0"), ("hali", P["seftali"])]
    for i, (ad, d) in enumerate(kutu):
        x = 40 + i * 395
        s.ekle(kutu_ikon(x, 120, 320, 320, ad, d), bos_kutu(x, 470, 320, 80)); s.etiket_bandi(x, 470, 320, 80)
        if i < 3: s.ekle(ok(x + 330, 280, x + 388, 280))
    kaydet(s, OUT, K + "V11")

def V12():  # Üç öğrencinin görüşü: boş konuşma balonları
    s = Sahne(1600, 1100); y = 1060
    for i, (ad, x) in enumerate([("ali_on_duz", 270), ("zeynep_on_duz", 800), ("emre_on_duz", 1330)]):
        s.ekle(balon(x - 240, 40, 480, 400, x, 540, dolgu=[P["acik_sari"], P["acik_mavi"], "#CFE8C0"][i]), k(ad, x, y, 500))
        s.etiket_bandi(x - 220, 70, 440, 340)
    kaydet(s, OUT, K + "V12")

def V13():  # 2x2: saygılı davranış örnekleri
    s = Sahne(1600, 1240)
    izgara4(s, [
        ("ap_mutfak", [k("elif_yan_duz", 250, 500, 320), k("nine_yan_gosteren", 520, 500, 380, True), k("yemek_sofrasi", 390, 500, 150)]),
        ("ap_salon", [k("dede_yan_oturan", 230, 500, 330), k("ali_yan_oturan", 520, 500, 280, True), k("kerem_yan_oturan", 660, 500, 230, True)]),
        ("ap_sinif", [k("can_yan_oturan", 300, 500, 280), k("ebru", 470, 400, 110)]),
        ("ap_sokak", [k("zeynep_yan_duz", 300, 500, 330), k("bayram_sekeri", 400, 330, 70), k("esnaf_yan_duz", 540, 500, 400, True)])])
    kaydet(s, OUT, K + "V13")

def V14():  # Köyde kilim dokuyan nineyi izleyen öğrenciler
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_koy", [("kilim_tezgahi", 500, 460), ("nine_yan_oturan", 780, 430, True),
                              ("zeynep_yan_egilmis", 1050, 420, True), ("ali_yan_duz", 1260, 430, True), ("ogrt_e_yan_gosteren", 1450, 540, True)], y=y)
    kaydet(s, OUT, K + "V14")

# ---- 2. tur (OYSS ve ek sorular için), 11.12.2026 ----
def V15():  # Teneffüste yeni gelen öğrenci (Yusuf) bankta yalnız; üç öğrenci grup hâlinde; Elif'in üstünde boş balon
    s = Sahne(1600, 1000); y = 880
    ek = [rect(1180, 700, 300, 30, P["ahsap"], rx=8), rect(1200, 730, 20, 150, P["kahve"]), rect(1440, 730, 20, 150, P["kahve"]),
          balon(80, 30, 520, 220, 330, 330, dolgu=P["acik_sari"])]
    dizi_sahne(s, "ap_okul_bahce", [("elif_yan_duz", 330, 430), ("kerem_yan_duz", 520, 440, True), ("ece_yan_duz", 700, 420, True), ("yusuf_yan_oturan", 1330, 400, True, 860)], y=y, ek=ek)
    s.etiket_bandi(100, 50, 480, 180); kaydet(s, OUT, K + "V15")

def V16():  # Mahalle şenliği: üç stant (yemek, halı, davul-zurna), aileler
    s = Sahne(1600, 1000); y = 880; ty = 690
    ek = [masa(80, ty, 380), k("sebze_tabak", 200, ty, 110), k("ekmek", 360, ty, 80), masa(610, ty, 380), k("hali", 800, ty, 170),
          masa(1140, ty, 380), k("davul_zurna", 1330, ty, 150)]
    dizi_sahne(s, "ap_park", [("anne_yan_duz", 120, 440), ("esnaf_yan_gosteren", 470, 460, True), ("nine_yan_duz", 650, 420), ("dede_yan_duz", 1010, 440, True),
                               ("baba_yan_duz", 1160, 460), ("defne_yan_duz", 1500, 380, True)], y=y, ek=ek)
    kaydet(s, OUT, K + "V16")

def V17():  # Kültür ögesi kartları: halı, vazo, tezhip, ahşap ev, kağnı, çay takımı (numaralı, alt bant)
    s = Sahne(1600, 1150)
    for i, ad in enumerate(["hali", "seramik_vazo", "tezhip_motif", "ahsap_ev", "kagni", "cay_takimi"]):
        x = 30 + (i % 3) * 520; y = 30 + (i // 3) * 560; ih = min(330, 420 / oran(ad))
        s.ekle(rect(x, y, 500, 460, "#FFF8EC", rx=18, sw=3), k(ad, x + 250, y + 420, ih), circle(x + 40, y + 40, 24, P["beyaz"], sw=3)); s.etiket_bandi(x, y + 470, 500, 60)
    kaydet(s, OUT, K + "V17")

def V18():  # Önce/sonra: kapıları kapalı sokak, yalnız çocuk / sokakta ortak sofra, komşular
    s = Sahne(1600, 820)
    panel(s, 20, 20, 770, 560, [k("apartman", 200, 520, 460), k("mustakil_ev", 560, 520, 300), k("ali_yan_duz", 400, 540, 220)], arka=None)
    panel(s, 810, 20, 770, 560, [k("apartman", 200, 520, 460), k("mustakil_ev", 600, 520, 300), k("yemek_sofrasi", 390, 545, 140),
                                 k("anne_yan_oturan", 230, 545, 230), k("nine_yan_oturan", 560, 545, 220, True), k("ali_yan_duz", 690, 545, 210, True)], arka=None)
    s.etiket_bandi(20, 600, 770, 100); s.etiket_bandi(810, 600, 770, 100); kaydet(s, OUT, K + "V18")

def V19():  # Boş pano önünde afiş planlayan Elif ve Kerem
    s = Sahne(1600, 1000); y = 880
    ek = [k("pano_bos", 800, 640, 460)]
    dizi_sahne(s, "ap_sinif", [("elif_on_gosteren", 330, 440), ("kerem_yan_duz", 1280, 450, True)], y=y, ek=ek)
    s.etiket_bandi(560, 230, 480, 360); kaydet(s, OUT, K + "V19")

def V20():  # Röportaj: Emre tabletle dedeyi kaydediyor, Zeynep not alıyor
    s = Sahne(1600, 1000); y = 880
    ek = []
    dizi_sahne(s, "ap_salon", [("dede_yan_oturan", 430, 450), ("emre_yan_duz", 900, 420, True), ("zeynep_yan_duz", 1150, 410, True)], y=y, ek=ek)
    s.ekle(k("akilli_telefon", 835, 735, 70))
    kaydet(s, OUT, K + "V20")

def V21():  # Parkta farklı yörelerden çocuklar birlikte ip atlıyor; banklarda büyükler
    s = Sahne(1600, 1000); y = 880
    ek = [k("ip_atlama", 800, 880, 120)]
    dizi_sahne(s, "ap_park", [("ayse_yan_duz", 520, 400), ("can_yan_yukari", 800, 420), ("defne_yan_duz", 1080, 400, True), ("dede_yan_oturan", 220, 420), ("nine_yan_oturan", 1400, 400, True)], y=y, ek=ek)
    kaydet(s, OUT, K + "V21")

if __name__ == "__main__":
    for a in (sys.argv[1:] or [f"V{i:02d}" for i in range(1, 15)]): globals()[a]()
