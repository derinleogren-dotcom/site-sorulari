"""SB.6.1.2 · Kültürel bağlar ve millî değerlerin toplumsal birliğe etkisi — görseller."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.6.1.2_"
I = iller()

def V01():  # Okulda bayram töreni: bayrak direği, sıra olmuş öğrenciler, öğretmen
    s = Sahne(1600, 1000); y = 880
    ek = [turk_bayragi(760, 150, 240), k("bayrak_dizisi", 800, 120, 110)]
    dizi_sahne(s, "ap_okul_bahce", [("ogrt_e_on_duz", 250, 560), ("ali_on_duz", 520, 420), ("zeynep_on_duz", 640, 420), ("emre_on_duz", 1000, 420),
                                     ("elif_on_duz", 1120, 420), ("defne_on_duz", 1240, 420), ("ogrt_k_on_duz", 1450, 560)], y=y, ek=ek)
    kaydet(s, OUT, K + "V01")

def V02():  # Anıt ziyareti: çiçek bırakan öğrenciler
    s = Sahne(1600, 1000); y = 880
    anit = rect(700, 260, 200, 520, "#E4E1DA", sw=3) + poly([(700, 260), (800, 150), (900, 260)], "#E4E1DA", sw=3) + rect(620, 780, 360, 60, "#CFC7B8", sw=3)
    ek = [rect(0, 0, 1600, 650, P["acik_mavi"], sw=0), rect(0, 650, 1600, 300, "#CFE3B4", sw=0), anit, turk_bayragi(1180, 230, 200), cicek_buketi(760, 790, 0.7), cicek_buketi(840, 790, 0.7)]
    dizi_sahne(s, None, [("ogrt_k_yan_gosteren", 300, 560), ("defne_yan_egilmis", 560, 400), ("can_yan_duz", 1100, 420, True), ("zeynep_yan_duz", 1300, 420, True)], y=y, ek=ek)
    kaydet(s, OUT, K + "V02")

def V03():  # Kavram şeması: merkez bayrak; dil, bayram, gelenek, ortak tarih
    s = Sahne(1600, 1200); cx, cy = 800, 600
    dallar = [(300, 280, "kitap_acik", P["acik_sari"]), (1300, 280, "bayram_sekeri", P["acik_mavi"]), (300, 920, "cay_takimi", "#CFE8C0"), (1300, 920, "kale_surlari", P["seftali"])]
    for x, y, *_ in dallar: s.ekle(f'<line x1="{cx}" y1="{cy}" x2="{x}" y2="{y}" stroke="{P["gri"]}" stroke-width="8"/>')
    s.ekle(circle(cx, cy, 200, "#FFF6E8", sw=4), turk_bayragi(cx - 120, cy - 80, 240, direk=False))
    for x, y, ad, d in dallar: s.ekle(daire_ikon(x, y, 125, ad, d), bos_kutu(x - 150, y + 145, 300, 64)); s.etiket_bandi(x - 150, y + 145, 300, 64)
    kaydet(s, OUT, K + "V03")

def V04():  # Mahalle iftarı: komşular ortak sofrada
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_park", [("dede_yan_oturan", 260, 460), ("anne_yan_oturan", 470, 450), ("iftar_sofrasi", 800, 300),
                              ("esnaf_yan_oturan", 1130, 460, True), ("nine_yan_oturan", 1340, 450, True), ("ece_on_duz", 1500, 320)], y=y)
    kaydet(s, OUT, K + "V04")

def V05():  # Millî maç: aile televizyon karşısında, bayraklarla
    s = Sahne(1600, 1000); y = 880
    ic = rect(1074, 300, 372, 180, "#8FD18A", sw=0) + circle(1260, 390, 24, P["beyaz"], sw=2)
    ek = [tv(1060, 286, 400, 210, ic), rect(1180, 526, 160, 140, P["ahsap"], sw=3), turk_bayragi(250, 220, 150, direk=False)]
    dizi_sahne(s, "ap_salon", [("dede_yan_oturan", 300, 470), ("baba_yan_duz", 540, 560), ("ali_yan_yukari", 740, 430), ("kerem_yan_duz", 880, 330)], y=y, ek=ek)
    kaydet(s, OUT, K + "V05")

def V06():  # Türkiye haritası: birçok ilden bir ile yardım okları (afet sonrası dayanışma)
    s = Sahne(1600, 820); pr = turkiye(s, 20, 20, 1560, 700, {"Malatya": A["vurgu"]})
    hedef = pr(*merkez(I["Malatya"]))
    for il in ("Edirne", "İzmir", "Antalya", "Ankara", "Samsun", "Trabzon", "Van", "Mersin", "Bursa", "Erzurum"):
        a = pr(*merkez(I[il])); s.ekle(ok(a[0], a[1], hedef[0] + (a[0] - hedef[0]) * 0.08, hedef[1] + (a[1] - hedef[1]) * 0.08, renk=P["kirmizi"], k=5, uc=20), circle(a[0], a[1], 9, P["beyaz"], sw=2.5))
    s.ekle(pusula_gulu(1480, 120, 60)); s.etiket_bandi(20, 730, 1560, 80); kaydet(s, OUT, K + "V06")

def V07():  # Halk oyunu: el ele öğrenciler, davul-zurna
    s = Sahne(1600, 1000); y = 880
    ad = ["ali_on_duz", "zeynep_on_duz", "emre_on_duz", "elif_on_duz", "can_on_duz", "defne_on_duz"]
    ek = [k("davul_zurna", 1360, y, 150)]
    dizi_sahne(s, "ap_okul_bahce", [(a, 220 + i * 190, 420) for i, a in enumerate(ad)] + [("dede_on_duz", 1480, 500)], y=y, ek=ek)
    for i in range(5): s.ekle(line(220 + i * 190 + 55, y - 205, 220 + (i + 1) * 190 - 55, y - 205, sw=10, color=P["ten"]))
    kaydet(s, OUT, K + "V07")

def V08():  # Resimli grafik: sınıfın en önemli bulduğu ortak değerler
    s = Sahne(1600, 900); piktogram(s, 120, 130, [("bayram_sekeri", 5), ("kitap_acik", 6), ("cay_takimi", 3), ("yardim_kolisi", 4.5)])
    s.ekle(rect(1180, 760, 340, 110, "#FFF6E8", rx=14, sw=3)); cx, y = 1250, 815
    s.ekle(circle(cx, y - 14, 19, P["turuncu"], sw=2.5), path(f"M{cx-34},{y+40} Q{cx-34},{y+8} {cx},{y+8} Q{cx+34},{y+8} {cx+34},{y+40} Z", P["turuncu"], sw=2.5))
    s.etiket_bandi(1300, 770, 210, 90); kaydet(s, OUT, K + "V08")

def V09():  # Akış: ortak değer → ortak davranış → güven → birlik
    s = Sahne(1600, 600); kut = [lambda x: turk_bayragi(x + 70, 150, 180, direk=False), lambda x: parca("yardim_kolisi", x + 160, 320, yukseklik=180),
                                 lambda x: parca("cay_takimi", x + 160, 320, yukseklik=160), lambda x: parca("yemek_sofrasi", x + 160, 330, yukseklik=200)]
    for i, fn in enumerate(kut):
        x = 40 + i * 395; s.ekle(rect(x, 80, 320, 300, [P["acik_sari"], P["acik_mavi"], "#CFE8C0", P["seftali"]][i], rx=20, sw=3), fn(x), bos_kutu(x, 420, 320, 80)); s.etiket_bandi(x, 420, 320, 80)
        if i < 3: s.ekle(ok(x + 330, 230, x + 388, 230))
    kaydet(s, OUT, K + "V09")

def V10():  # Dönüştürme: gazete haberi → afiş taslağı
    s = Sahne(1600, 900)
    s.ekle(rect(60, 80, 620, 740, P["beyaz"], sw=3), rect(90, 110, 560, 80, P["acik_gri"], sw=0), rect(90, 220, 260, 200, "#E9E2D3", sw=2), parca("yemek_sofrasi", 220, 400, yukseklik=170))
    for l in range(12): s.ekle(line(380 if l < 4 else 90, 240 + l * 45, 650, 240 + l * 45, sw=4, color=P["gri"]))
    s.ekle(ok(720, 450, 860, 450, k=10, uc=34))
    s.ekle(rect(900, 60, 640, 780, P["acik_sari"], rx=20, sw=4), rect(940, 100, 560, 120, P["beyaz"], rx=12, sw=3), parca("yemek_sofrasi", 1220, 560, yukseklik=280),
           turk_bayragi(1360, 250, 120, direk=False), rect(940, 640, 560, 70, P["beyaz"], rx=10, sw=3), rect(940, 730, 560, 70, P["beyaz"], rx=10, sw=3))
    s.etiket_bandi(940, 100, 560, 120).etiket_bandi(940, 640, 560, 160); kaydet(s, OUT, K + "V10")

def V11():  # Dede ve Zeynep konuşuyor: iki balon
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_salon", [("dede_yan_oturan", 450, 500), ("zeynep_yan_oturan", 1050, 420, True)], y=y, ek=[turk_bayragi(1320, 200, 140, direk=False)])
    s.ekle(balon(60, 30, 560, 230, 430, 380, P["acik_sari"]), balon(820, 30, 480, 230, 1020, 440, P["acik_mavi"])); s.etiket_bandi(80, 50, 520, 190).etiket_bandi(840, 50, 440, 190)
    kaydet(s, OUT, K + "V11")

def V12():  # 2x2 kültürel bağ örnekleri: bayram ziyareti, düğünde davul-zurna, asker uğurlama, cami önünde bayramlaşma
    s = Sahne(1600, 1240)
    izgara4(s, [("ap_salon", [k("nine_yan_oturan", 260, 500, 330), k("ali_yan_egilmis", 470, 500, 280, True), k("bayram_sekeri", 640, 500, 80)]),
                ("ap_koy", [k("davul_zurna", 280, 500, 150), k("baba_on_duz", 450, 500, 340), k("anne_on_duz", 580, 500, 330)]),
                ("ap_sokak", [k("otobus", 520, 500, 160), k("anne_yan_gosteren", 200, 500, 360), turk_bayragi(300, 130, 110, direk=False)]),
                (None, [rect(0, 0, 770, 420, P["acik_mavi"], sw=0), rect(0, 420, 770, 100, P["yer_gri"], sw=0), k("cami_dis", 385, 440, 330), k("dede_yan_duz", 230, 500, 330), k("baba_yan_duz", 520, 500, 340, True)])])
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for a in (sys.argv[1:] or [f"V{i:02d}" for i in range(1, 13)]): globals()[a]()
