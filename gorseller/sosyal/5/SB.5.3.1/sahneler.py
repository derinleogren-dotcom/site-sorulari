"""SB.5.3.1 · Yaşadığı ildeki ortak miras ögeleri — görseller."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.5.3.1_"
I = iller()

def vitrin(x, y, w, h, ad, ih):
    return (rect(x, y + h, w, 160, "#E9DCC6", sw=3) + rect(x, y, w, h, "#EAF4FA", sw=3, extra='opacity="0.9"') + parca(ad, x + w / 2, y + h - 10, yukseklik=ih))

def V01():  # Müze gezisi: vitrinler (çini, vazo, eski kitap), rehber
    s = Sahne(1600, 1000); y = 880
    ek = [rect(0, 0, 1600, 650, "#F4EFE6", sw=0), rect(0, 650, 1600, 300, "#D9C7A8", sw=0),
          vitrin(420, 300, 260, 240, "cini_tabak", 170), vitrin(760, 300, 260, 240, "seramik_vazo", 200), vitrin(1100, 300, 260, 240, "eski_kitap", 150)]
    dizi_sahne(s, None, [("ogrt_k_yan_gosteren", 230, 560), ("zeynep_arka", 560, 400), ("emre_arka", 900, 400), ("can_arka", 1240, 400)], y=y, ek=ek)
    kaydet(s, OUT, K + "V01")

def V02():  # Kervansaray önünde gezi grubu
    s = Sahne(1600, 1000); y = 880
    ek = [rect(0, 0, 1600, 620, P["acik_mavi"], sw=0), rect(0, 620, 1600, 320, "#E3D3B0", sw=0), k("kervansaray", 950, 680, 470)]
    dizi_sahne(s, None, [("ogrt_e_yan_gosteren", 300, 560, True), ("elif_yan_duz", 520, 420), ("ali_yan_duz", 680, 420), ("defne_on_duz", 1450, 420)], y=y, ek=ek)
    kaydet(s, OUT, K + "V02")

def V03():  # Sınıflandırma: iki boş kutu + 8 numaralı kart
    s = Sahne(1600, 1250)
    s.ekle(rect(40, 30, 740, 140, P["acik_sari"], rx=20, sw=3), rect(820, 30, 740, 140, P["acik_mavi"], rx=20, sw=3))
    s.etiket_bandi(40, 30, 740, 140).etiket_bandi(820, 30, 740, 140)
    ogeler = ["kervansaray", "davul_zurna", "kale_surlari", "ebru", "cini_tabak", "cay_takimi", "cami_dis", "hat_kalem"]
    for i, ad in enumerate(ogeler):
        x = 40 + (i % 4) * 385; y = 230 + (i // 4) * 500
        s.ekle(rect(x, y, 355, 450, P["beyaz"], rx=18, sw=3), parca(ad, x + 177, y + 240, genislik=290 if ad in ("kervansaray", "kale_surlari", "cami_dis") else None, yukseklik=None if ad in ("kervansaray", "kale_surlari", "cami_dis") else 230, capa="merkez"),
               circle(x + 40, y + 40, 26, P["beyaz"], sw=3), bos_kutu(x + 30, y + 370, 295, 56)); s.etiket_bandi(x + 30, y + 370, 295, 56)
    kaydet(s, OUT, K + "V03")

def V04():  # Kavram şeması: ortak miras (merkez kervansaray), dallar
    s = Sahne(1600, 1200); cx, cy = 800, 600
    dallar = [(300, 280, "kale_surlari", P["acik_sari"]), (1300, 280, "cini_tabak", P["acik_mavi"]), (300, 920, "davul_zurna", "#CFE8C0"), (1300, 920, "kilim_tezgahi", P["seftali"])]
    for x, y, *_ in dallar: s.ekle(f'<line x1="{cx}" y1="{cy}" x2="{x}" y2="{y}" stroke="{P["gri"]}" stroke-width="8"/>')
    s.ekle(circle(cx, cy, 200, "#FFF6E8", sw=4), parca("kervansaray", cx, cy, genislik=300, capa="merkez"))
    for x, y, ad, d in dallar:
        s.ekle(daire_ikon(x, y, 125, ad, d), bos_kutu(x - 150, y + 145, 300, 64)); s.etiket_bandi(x - 150, y + 145, 300, 64)
    s.etiket_bandi(cx - 150, cy + 215, 300, 64)
    kaydet(s, OUT, K + "V04")

def iskele(x, y, w, h):
    o = ""
    for i in range(int(w // 120) + 1): o += rect(x + i * 120, y, 10, h, P["koyu_turuncu"], sw=1.5)
    for j in range(int(h // 110) + 1): o += rect(x, y + j * 110, w + 10, 10, P["koyu_turuncu"], sw=1.5)
    return o

def V05():  # Önce/sonra: kalede restorasyon iskelesi → ziyaretçilere açık kale
    s = Sahne(1600, 820)
    sol = [rect(0, 0, 740, 500, P["acik_mavi"], sw=0), rect(0, 500, 740, 200, "#E3D3B0", sw=0), k("kale_surlari", 370, 560, 420), iskele(150, 200, 440, 360), k("isci_yan_duz", 640, 650, 300, True)]
    sag = [rect(0, 0, 740, 500, P["acik_mavi"], sw=0), rect(0, 500, 740, 200, "#E3D3B0", sw=0), k("kale_surlari", 370, 560, 420),
           k("nine_yan_yuruyen" if "nine_yan_yuruyen" in D else "nine_yan_duz", 140, 660, 280), k("can_yan_yuruyen", 560, 660, 260), k("elif_yan_yuruyen", 650, 660, 250)]
    panel(s, 20, 20, 740, 680, sol); panel(s, 840, 20, 740, 680, sag); s.ekle(ok(770, 360, 830, 360, k=8, uc=26))
    s.etiket_bandi(20, 710, 740, 90).etiket_bandi(840, 710, 740, 90)
    kaydet(s, OUT, K + "V05")

def V06():  # Üç kanatlı broşür (ürün)
    s = Sahne(1600, 1000); r = ["#FFF6E8", "#EEF5FB", "#F1F7EA"]
    for i, ad in enumerate(["kervansaray", "cini_tabak", "ebru"]):
        x = 40 + i * 510
        s.ekle(rect(x, 40, 500, 920, r[i], sw=3), rect(x + 40, 90, 420, 330, P["beyaz"], rx=12, sw=3),
               parca(ad, x + 250, 255, yukseklik=250 if ad != "kervansaray" else None, genislik=360 if ad == "kervansaray" else None, capa="merkez"))
        for l in range(6): s.ekle(line(x + 50, 500 + l * 70, x + 450, 500 + l * 70, sw=3, color=P["gri"]))
        s.etiket_bandi(x + 40, 470, 420, 440)
    kaydet(s, OUT, K + "V06")

def V07():  # Nine Elif'e ebru öğretiyor (somut olmayan mirasın aktarımı)
    s = Sahne(1600, 1000); y = 880; ty = 640
    ek = [rect(560, ty, 480, 24, P["ahsap"], rx=6, sw=3), rect(580, ty + 24, 20, 240, P["kahve"], sw=2), rect(1000, ty + 24, 20, 240, P["kahve"], sw=2),
          k("ebru", 800, ty + 4, 120)]
    dizi_sahne(s, "ap_salon", [("nine_yan_oturan", 470, 470), ("elif_yan_oturan", 1130, 420, True)], y=y, ek=ek)
    kaydet(s, OUT, K + "V07")

def V08():  # Resimli grafik: sınıfın en çok tanıttığı miras ögeleri
    s = Sahne(1600, 900); piktogram(s, 120, 130, [("kervansaray", 6), ("kale_surlari", 4), ("cini_tabak", 3.5), ("ebru", 5)])
    s.ekle(rect(1180, 760, 340, 110, "#FFF6E8", rx=14, sw=3)); cx, y = 1250, 815
    s.ekle(circle(cx, y - 14, 19, P["turuncu"], sw=2.5), path(f"M{cx-34},{y+40} Q{cx-34},{y+8} {cx},{y+8} Q{cx+34},{y+8} {cx+34},{y+40} Z", P["turuncu"], sw=2.5))
    s.etiket_bandi(1300, 770, 210, 90); kaydet(s, OUT, K + "V08")

def V09():  # Okul sergisi: posterler, sunan öğrenciler, veli ziyaretçiler
    s = Sahne(1600, 1000); y = 880
    ek = [rect(0, 0, 1600, 650, "#F4EFE6", sw=0), rect(0, 650, 1600, 300, "#D9D2C6", sw=0)]
    for i, ad in enumerate(["kervansaray", "cini_tabak", "kilim_tezgahi"]):
        x = 140 + i * 480
        ek += [rect(x, 110, 380, 300, P["beyaz"], rx=10, sw=3), parca(ad, x + 190, 260, genislik=300 if ad == "kervansaray" else None, yukseklik=None if ad == "kervansaray" else 220, capa="merkez"),
               rect(x + 40, 430, 300, 14, P["acik_gri"], sw=0), rect(x + 40, 460, 240, 14, P["acik_gri"], sw=0)]
    dizi_sahne(s, None, [("zeynep_on_gosteren", 420, 420), ("emre_yan_duz", 830, 420), ("baba_yan_duz", 1080, 560, True), ("anne_yan_duz", 1300, 540, True), ("ece_yan_duz", 1480, 330, True)], y=y, ek=ek)
    kaydet(s, OUT, K + "V09")

def V10():  # Türkiye haritası: 4 ilde raptiye + ikon (çini Kütahya, halı Uşak, kervansaray Aksaray, ebru İstanbul)
    s = Sahne(1600, 1000); pr = turkiye(s, 20, 20, 1560, 700, {"Kütahya": A["mavi"], "Uşak": A["pembe"], "Aksaray": A["komsu"], "İstanbul": A["yesil"]})
    for i, (il, ad) in enumerate([("Kütahya", "cini_tabak"), ("Uşak", "hali"), ("Aksaray", "kervansaray"), ("İstanbul", "ebru")]):
        x, y = pr(*merkez(I[il])); s.ekle(raptiye_isaret(x, y, 60))
        bx = 150 + i * 380; s.ekle(daire_ikon(bx, 850, 95, ad, P["beyaz"]), circle(bx - 80, 770, 24, P["beyaz"], sw=3))
    s.ekle(pusula_gulu(1480, 120, 60)); kaydet(s, OUT, K + "V10")

def V11():  # Dede masal anlatıyor: tek balon, dinleyen torunlar
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_salon", [("dede_yan_oturan", 400, 500), ("ali_yan_oturan", 900, 380, True), ("ece_yan_oturan", 1120, 300, True), ("kerem_yan_oturan", 1320, 300, True)], y=y)
    s.ekle(balon(80, 40, 640, 250, 430, 400, P["acik_sari"])); s.etiket_bandi(100, 60, 600, 210)
    kaydet(s, OUT, K + "V11")

def V12():  # 2x2 davranışlar: çöp toplama, duvara karalama, rehberi dinleme, fotoğraf çekme
    s = Sahne(1600, 1240); zem = lambda: [rect(0, 0, 770, 520, P["acik_mavi"], sw=0), rect(0, 400, 770, 120, "#E3D3B0", sw=0), k("kale_surlari", 385, 430, 330)]
    karalama = '<path d="M180,300 C220,260 250,340 290,290 C320,250 350,330 380,290" fill="none" stroke="#C0392B" stroke-width="10" stroke-linecap="round"/>'
    torba = path("M560,500 Q545,400 580,385 L620,385 Q655,400 640,500 Z", P["koyu_gri"], sw=3)
    izgara4(s, [(None, zem() + [k("emre_yan_egilmis", 420, 505, 300), torba]),
                (None, zem() + [karalama, k("can_yan_duz", 450, 505, 300, True)]),
                (None, zem() + [k("ogrt_k_yan_gosteren", 220, 505, 360), k("zeynep_yan_duz", 520, 505, 300, True)]),
                (None, zem() + [k("defne_yan_duz", 380, 505, 300), k("kamera", 470, 330, 60)])])
    kaydet(s, OUT, K + "V12")

def V13():  # Tablo: 6 öge × somut / somut olmayan (✓)
    s = Sahne(1400, 1700); x0, y0, kw, cw, rh = 40, 140, 360, 480, 250
    s.ekle(rect(x0 + kw, 20, cw, 120, P["acik_sari"], sw=3), rect(x0 + kw + cw, 20, cw, 120, P["acik_mavi"], sw=3))
    s.etiket_bandi(x0 + kw, 20, cw, 120).etiket_bandi(x0 + kw + cw, 20, cw, 120)
    sat = [("kale_surlari", 0), ("davul_zurna", 1), ("cini_tabak", 0), ("cay_takimi", 1), ("kervansaray", 0), ("ebru", 1)]
    for i, (ad, j) in enumerate(sat):
        yy = y0 + i * rh
        s.ekle(rect(x0, yy, kw, rh, P["acik_gri"], sw=3), daire_ikon(x0 + kw / 2, yy + rh / 2, 105, ad, P["beyaz"]))
        for c in range(2): s.ekle(rect(x0 + kw + c * cw, yy, cw, rh, P["beyaz"], sw=3))
        if i not in (3,): s.ekle(tik(x0 + kw + j * cw + cw / 2, yy + rh / 2))
    kaydet(s, OUT, K + "V13")

def V14():  # Hat atölyesi: usta dede ve Can, duvarda hat levhası
    s = Sahne(1600, 1000); y = 880; ty = 640
    ek = [rect(0, 0, 1600, 650, "#F3EBDD", sw=0), rect(0, 650, 1600, 300, "#D9C7A8", sw=0), k("hat_cerceve", 800, 420, 300),
          rect(520, ty, 560, 24, P["ahsap"], rx=6, sw=3), rect(540, ty + 24, 20, 240, P["kahve"], sw=2), rect(1040, ty + 24, 20, 240, P["kahve"], sw=2), k("hat_kalem", 800, ty + 4, 110)]
    dizi_sahne(s, None, [("dede_yan_oturan", 430, 480), ("can_yan_oturan", 1170, 420, True)], y=y, ek=ek)
    kaydet(s, OUT, K + "V14")

def ekranli(ad, x, y, h, ic, ih):  # akıllı tahta + içinde miras görseli
    return k(ad, x, y, h) + parca(ic, x, y - h * 0.55, yukseklik=ih, capa="merkez")

def V15():  # Sınıfta akıllı tahtada ortak miras sunumu (ürünü paylaşma)
    s = Sahne(1600, 1000); y = 880
    ek = [rect(380, 90, 760, 440, "#2F3B48", rx=14, sw=4), rect(410, 120, 700, 380, P["beyaz"], sw=2), parca("kervansaray", 760, 310, genislik=520, capa="merkez")]
    dizi_sahne(s, "ap_sinif", [("defne_yan_gosteren", 230, 560), ("ali_yan_oturan", 900, 380, True), ("elif_yan_oturan", 1150, 380, True), ("can_yan_oturan", 1400, 380, True)], y=y, ek=ek)
    kaydet(s, OUT, K + "V15")

def V16():  # 2x2 ürün türleri: broşür, sunum, video, pano sergisi
    s = Sahne(1600, 1240)
    bros = [rect(0, 0, 770, 520, "#F4EFE6", sw=0)]
    for i, (ad, r) in enumerate([("kervansaray", "#FFF6E8"), ("cini_tabak", "#EEF5FB"), ("ebru", "#F1F7EA")]):
        x = 120 + i * 180
        bros += [rect(x, 70, 175, 380, r, sw=3), parca(ad, x + 88, 160, genislik=140 if ad == "kervansaray" else None, yukseklik=None if ad == "kervansaray" else 110, capa="merkez")]
        bros += [line(x + 20, 260 + l * 40, x + 155, 260 + l * 40, sw=3, color=P["gri"]) for l in range(4)]
    sunum = [rect(0, 0, 770, 520, "#EEF2F5", sw=0), rect(250, 60, 460, 280, "#2F3B48", rx=10, sw=3), rect(268, 78, 424, 244, P["beyaz"], sw=2), parca("kale_surlari", 480, 200, genislik=300, capa="merkez"), k("zeynep_yan_gosteren", 150, 505, 330)]
    video = [rect(0, 0, 770, 520, P["acik_mavi"], sw=0), rect(0, 400, 770, 120, "#E3D3B0", sw=0), k("kale_surlari", 250, 430, 300), k("emre_yan_duz", 600, 505, 300, True), k("kamera", 520, 330, 70)]
    pano = [rect(0, 0, 770, 520, "#F4EFE6", sw=0), rect(110, 50, 550, 330, "#C9A36B", rx=10, sw=4), rect(130, 70, 510, 290, "#F7EBD3", sw=2)]
    for i, ad in enumerate(["cini_tabak", "hali", "ebru"]):
        x = 150 + i * 165; pano += [rect(x, 100, 145, 170, P["beyaz"], sw=2), parca(ad, x + 72, 185, yukseklik=120, capa="merkez")]
    pano += [k("can_yan_duz", 640, 505, 300, True)]
    izgara4(s, [(None, bros), (None, sunum), (None, video), (None, pano)])
    kaydet(s, OUT, K + "V16")

def V17():  # Bayramda büyükleri ziyaret (somut olmayan miras)
    s = Sahne(1600, 1000); y = 880; ty = 660
    ek = [rect(640, ty, 320, 22, P["ahsap"], rx=6, sw=3), rect(660, ty + 22, 18, 220, P["kahve"], sw=2), rect(922, ty + 22, 18, 220, P["kahve"], sw=2), k("bayram_sekeri", 800, ty + 4, 90)]
    dizi_sahne(s, "ap_salon", [("dede_yan_oturan", 300, 480), ("nine_yan_oturan", 520, 470), ("ali_yan_duz", 1150, 430, True), ("zeynep_yan_duz", 1380, 410, True)], y=y, ek=ek)
    kaydet(s, OUT, K + "V17")

def V18():  # Tarihî ahşap evler sokağı ve cami; fotoğraf çeken öğrenciler
    s = Sahne(1600, 1000); y = 880
    ek = [rect(0, 0, 1600, 650, P["acik_mavi"], sw=0), rect(0, 650, 1600, 300, "#D9D2C6", sw=0), k("cami_dis", 1200, 640, 420),
          k("ahsap_ev", 220, 660, 420), k("ahsap_ev", 620, 660, 400), k("kamera", 1030, 575, 55)]
    dizi_sahne(s, None, [("elif_yan_gosteren", 860, 430, True), ("emre_yan_duz", 1080, 430, True)], y=y, ek=ek)
    kaydet(s, OUT, K + "V18")

def V19():  # Nine halı/kilim dokuyor, Zeynep izliyor, balon
    s = Sahne(1600, 1000); y = 880
    ek = [k("kilim_tezgahi", 760, 860, 480)]
    dizi_sahne(s, "ap_salon", [("nine_yan_oturan", 470, 460), ("zeynep_yan_duz", 1200, 420, True)], y=y, ek=ek)
    s.ekle(balon(940, 40, 600, 230, 1210, 420, P["acik_sari"])); s.etiket_bandi(960, 60, 560, 190)
    kaydet(s, OUT, K + "V19")

def V20():  # Okul panosunda miras sergisi: 4 numaralı çerçeve + başlık bandı
    s = Sahne(1600, 1000)
    s.ekle(rect(40, 40, 1520, 920, "#C9A36B", rx=16, sw=4), rect(70, 70, 1460, 860, "#F7EBD3", sw=3), rect(380, 100, 840, 110, P["beyaz"], rx=14, sw=3))
    s.etiket_bandi(380, 100, 840, 110)
    for i, ad in enumerate(["hali", "tezhip_motif", "ebru", "hat_kalem"]):
        x = 110 + i * 360
        s.ekle(rect(x, 280, 320, 400, P["beyaz"], rx=10, sw=3), parca(ad, x + 160, 480, yukseklik=260, capa="merkez"), circle(x + 40, 320, 26, P["beyaz"], sw=3),
               bos_kutu(x + 20, 720, 280, 150)); s.etiket_bandi(x + 20, 720, 280, 150)
    kaydet(s, OUT, K + "V20")

if __name__ == "__main__":
    for a in (sys.argv[1:] or [f"V{i:02d}" for i in range(1, 21)]): globals()[a]()
