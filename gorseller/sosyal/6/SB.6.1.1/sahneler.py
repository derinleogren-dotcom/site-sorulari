"""SB.6.1.1 · Gruplar ve rollerin zaman içinde değişmesi — görseller."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from sos_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.6.1.1_"

def V01():  # Hayat evreleri şeridi (temsilî): çocuk → öğrenci → çalışan → dede
    s = Sahne(1600, 800); y = 560
    s.ekle(rect(40, y + 20, 1480, 22, P["acik_gri"], rx=11, sw=3), ok(1480, y + 31, 1580, y + 31, k=10, uc=34))
    for i, (ad, h, nes) in enumerate([("kerem_on_duz", 300, "oyuncak_araba"), ("ali_on_duz", 400, "okul_cantasi"), ("baba_on_duz", 480, "kitap_yigini"), ("dede_on_duz", 470, "satranc")]):
        x = 200 + i * 390; s.ekle(k(ad, x, y, h), parca(nes, x + 120, y, yukseklik=80), circle(x, y + 31, 20, P["koyu_turuncu"], sw=3), bos_kutu(x - 150, y + 80, 300, 80))
        s.etiket_bandi(x - 150, y + 80, 300, 80)
    kaydet(s, OUT, K + "V01")

def V02():  # Önce/sonra: Ali öğrenci → Ali sınıf başkanı (rozet)
    s = Sahne(1600, 820)
    panel(s, 20, 20, 740, 680, [k("ali_yan_oturan", 300, 640, 320, True), k("emre_yan_oturan", 520, 640, 320, True)], arka="ap_sinif")
    panel(s, 840, 20, 740, 680, [k("ali_on_gosteren", 250, 640, 380), rozet(275, 380, 16), k("emre_yan_oturan", 520, 640, 320, True)], arka="ap_sinif")
    s.ekle(ok(770, 360, 830, 360, k=8, uc=26)); s.etiket_bandi(20, 710, 740, 90).etiket_bandi(840, 710, 740, 90)
    kaydet(s, OUT, K + "V02")

def V03():  # Önce/sonra: Defne oyuncu → kaptan (kol bandı) ve yeni oyuncuya yardım
    s = Sahne(1600, 820); zem = lambda: [rect(0, 0, 740, 440, P["acik_mavi"], sw=0), rect(0, 440, 740, 260, P["cimen"], sw=0)]
    panel(s, 20, 20, 740, 680, zem() + [k("ogrt_e_yan_gosteren", 180, 640, 440), k("defne_on_duz", 430, 640, 350), k("emre_on_duz", 600, 640, 350)])
    panel(s, 840, 20, 740, 680, zem() + [k("defne_on_gosteren", 250, 640, 370), rect(195, 400, 44, 22, P["sari"], rx=4, sw=2.5), k("kerem_on_duz", 450, 640, 280), parca("futbol_topu", 560, 640, yukseklik=70)])
    s.ekle(ok(770, 360, 830, 360, k=8, uc=26)); s.etiket_bandi(20, 710, 740, 90).etiket_bandi(840, 710, 740, 90)
    kaydet(s, OUT, K + "V03")

def V04():  # Tablo: geçmiş / bugün / gelecek × Zeynep'in grupları (ikon hücreleri)
    s = Sahne(1600, 1050); x0, y0, kw, cw, rh = 30, 140, 280, 430, 220
    for j, r in enumerate((P["acik_sari"], P["acik_mavi"], "#CFE8C0")):
        s.ekle(rect(x0 + kw + j * cw, 20, cw, 120, r, sw=3)); s.etiket_bandi(x0 + kw + j * cw, 20, cw, 120)
    satir = [("mustakil_ev", ["v", "v", "v"]), ("okul", ["v", "v", None]), ("futbol_topu", [None, "v", None]), ("hastane", [None, None, "v"])]
    for i, (ad, h) in enumerate(satir):
        yy = y0 + i * rh; s.ekle(rect(x0, yy, kw, rh, P["acik_gri"], sw=3), daire_ikon(x0 + kw / 2, yy + rh / 2, 85, ad, P["beyaz"]))
        for j in range(3):
            s.ekle(rect(x0 + kw + j * cw, yy, cw, rh, P["beyaz"], sw=3))
            if h[j]: s.ekle(tik(x0 + kw + j * cw + cw / 2, yy + rh / 2))
    s.ekle(k("zeynep_on_duz", 150, 130, 110))
    kaydet(s, OUT, K + "V04")

def V05():  # Kavram şeması: Can'ın gelecekte dâhil olabileceği gruplar
    s = Sahne(1600, 1200); cx, cy = 800, 600
    dallar = [(300, 280, "kitap_yigini", P["acik_sari"]), (1300, 280, "hastane", P["acik_mavi"]), (300, 920, "yardim_kolisi", "#CFE8C0"), (1300, 920, "mustakil_ev", P["seftali"])]
    for x, y, *_ in dallar: s.ekle(kesik(cx, cy, x, y, k=7))
    s.ekle(circle(cx, cy, 190, "#FFF6E8", sw=4), k("can_on_duz", cx, cy + 170, 330))
    for x, y, ad, d in dallar: s.ekle(daire_ikon(x, y, 125, ad, d), bos_kutu(x - 150, y + 145, 300, 64)); s.etiket_bandi(x - 150, y + 145, 300, 64)
    kaydet(s, OUT, K + "V05")

def V06():  # Altı meslek kartı (gelecekteki roller)
    s = Sahne(1600, 1150)
    for i, ad in enumerate(["doktor_on_duz", "bilimci_on_duz", "ogrt_k_on_duz", "ciftci_on_duz", "itfaiye_on_duz", "esnaf_on_duz"]):
        x = 280 + (i % 3) * 520; y = 290 + (i // 3) * 540
        s.ekle(rect(x - 230, y - 240, 460, 480, "#FFF9EE", rx=18, sw=3), k(ad, x, y + 220, 440), circle(x - 190, y - 200, 26, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V06")

def V07():  # Sütun grafik: yaşa göre dâhil olunan grup sayısı (2-4-6-5), altta yaş temsil figürleri
    s = Sahne(1600, 1150); x0, y0, w, h, ust = 220, 860, 1280, 720, 8
    s.ekle(line(x0, y0, x0, y0 - h, sw=4), line(x0, y0, x0 + w, y0, sw=4))
    for kk in range(0, ust + 1, 2):
        yy = y0 - h * kk / ust; s.ekle(line(x0 - 12, yy, x0, yy, sw=3))
        if kk: s.ekle(kesik(x0, yy, x0 + w, yy, renk=P["acik_gri"], k=3))
    for i, (v, ad) in enumerate([(2, "kerem_on_duz"), (4, "ali_on_duz"), (6, "baba_on_duz"), (5, "dede_on_duz")]):
        cx = x0 + w / 4 * (i + 0.5); bh = h * v / ust
        s.ekle(rect(cx - 90, y0 - bh, 180, bh, [P["turuncu"], P["mavi"], P["yesil"], P["mor"]][i], sw=3), k(ad, cx, y0 + 260, 230))
    s.etiket_bandi(x0 - 110, y0 - h - 20, 90, h + 40); s.etiket_bandi(220, 20, 1100, 80)
    kaydet(s, OUT, K + "V07")

def V08():  # Dört aile fotoğrafı (zaman içinde aile)
    s = Sahne(1600, 1150); bg = "#F4EFE6"
    fot = [[("anne_on_duz", -70, 230), ("baba_on_duz", 70, 240)], [("anne_on_duz", -110, 230), ("baba_on_duz", 20, 240), ("ali_on_duz", 140, 150)],
           [("anne_on_duz", -140, 230), ("baba_on_duz", -20, 240), ("ali_on_duz", 90, 170), ("kerem_on_duz", 170, 130)],
           [("dede_on_duz", -170, 230), ("anne_on_duz", -60, 225), ("baba_on_duz", 50, 235), ("ali_on_duz", 140, 180), ("kerem_on_duz", 205, 140)]]
    for i, kisiler in enumerate(fot):
        x = 60 + (i % 2) * 780; y = 60 + (i // 2) * 540
        ic = "".join(k(a, x + 330 + dx * 1.35, y + 412, hh * 1.5) for a, dx, hh in kisiler)
        s.ekle(cerceve_foto(x, y, 660, 420, ic), circle(x + 30, y + 30, 24, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V08")

def V09():  # Üç kuşak görüşü: dede, baba, Ali boş balonlar
    s = Sahne(1600, 1100); y = 1060
    for i, (ad, x, h) in enumerate([("dede_on_duz", 270, 560), ("baba_on_duz", 800, 580), ("ali_on_duz", 1330, 470)]):
        s.ekle(balon(x - 240, 30, 480, 300, x, 430, [P["acik_sari"], P["acik_mavi"], "#CFE8C0"][i]), k(ad, x, y, h)); s.etiket_bandi(x - 220, 50, 440, 260)
    kaydet(s, OUT, K + "V09")

def V10():  # Akış: ilkokul → ortaokul → meslek → emeklilik (nesne kutuları)
    s = Sahne(1600, 600)
    for i, (ad, d) in enumerate([("okul_cantasi", P["acik_sari"]), ("kitap_yigini", P["acik_mavi"]), ("lab_onlugu", "#CFE8C0"), ("satranc", P["seftali"])]):
        x = 40 + i * 395; s.ekle(kutu_ikon(x, 80, 320, 300, ad, d), bos_kutu(x, 420, 320, 80)); s.etiket_bandi(x, 420, 320, 80)
        if i < 3: s.ekle(ok(x + 330, 230, x + 388, 230))
    kaydet(s, OUT, K + "V10")

def V11():  # Sınıf temsilcisi seçimi: oy sandığı, adaylar, oy veren öğrenciler
    s = Sahne(1600, 1000); y = 880; ty = 640
    ek = [rect(640, ty, 320, 24, P["ahsap"], rx=6, sw=3), rect(660, ty + 24, 18, 220, P["kahve"], sw=2), rect(922, ty + 24, 18, 220, P["kahve"], sw=2), oy_sandigi(800, ty + 2, 1.0)]
    dizi_sahne(s, "ap_sinif", [("zeynep_on_duz", 260, 440), ("emre_on_duz", 430, 440), ("can_yan_duz", 1120, 420, True), ("elif_yan_duz", 1300, 420, True), ("ogrt_k_on_duz", 1490, 560)], y=y, ek=ek)
    s.ekle(rozet(260, y - 300, 14), rozet(430, y - 300, 14)); kaydet(s, OUT, K + "V11")

def V12():  # 2x2: Emre'nin grupları (aile, okul, spor, izcilik)
    s = Sahne(1600, 1240)
    izgara4(s, [("ap_salon", [k("emre_yan_oturan", 470, 500, 280, True), k("anne_yan_oturan", 250, 500, 320)]),
                ("ap_sinif", [k("emre_yan_yukari", 400, 500, 320, True)]),
                (None, [rect(0, 0, 770, 380, P["acik_mavi"], sw=0), rect(0, 380, 770, 140, P["cimen"], sw=0), k("emre_yan_yuruyen", 320, 500, 330), parca("futbol_topu", 470, 500, yukseklik=70)]),
                ("ap_orman", [k("kamp_cadiri", 500, 470, 200), k("emre_on_gosteren", 250, 500, 330)])])
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for a in (sys.argv[1:] or [f"V{i:02d}" for i in range(1, 13)]): globals()[a]()
