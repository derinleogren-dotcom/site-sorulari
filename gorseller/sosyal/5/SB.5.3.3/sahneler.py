"""SB.5.3.3 · Mezopotamya ve Anadolu medeniyetlerinin ortak mirasa katkıları — görseller (kodla, yazısız; gerçek kişi yok)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
from tarih_ogeleri import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.5.3.3_"
U = ulkeler(); GOK, TOP = P["acik_mavi"], "#E3CFA4"
FIRAT = [(38.9, 39.7), (38.4, 38.4), (38.0, 36.9), (39.0, 35.95), (40.3, 35.0), (41.5, 34.4), (42.7, 33.9), (43.9, 33.0), (44.9, 32.1), (46.0, 31.1), (47.4, 30.95), (48.0, 30.4)]
DICLE = [(39.8, 38.4), (41.1, 37.9), (42.3, 37.3), (42.9, 36.6), (43.2, 35.8), (43.7, 34.6), (44.4, 33.3), (45.4, 32.6), (46.4, 31.8), (47.4, 30.95)]
YER = {"Ur": (46.1, 30.96), "Babil": (44.42, 32.54), "Asur": (43.26, 35.46), "Hattuşa": (34.61, 40.02), "Sardes": (28.04, 38.48), "Gordion": (31.99, 39.65), "Tuşpa": (43.34, 38.50), "Milet": (27.28, 37.53), "Kültepe": (35.63, 38.85)}

def bolge_harita(s, x, y, w, h, renk_tr="#F1E6CC", renk_mez="#F1E6CC", bb=(25.5, 29.0, 49.5, 42.5)):
    pr = Proj(bb, x, y, w, h, pay=0.0); g = [rect(x, y, w, h, A["deniz"], sw=0)]
    for n, geo in U.items():
        if n in ("Turkey", "Iraq", "Syria", "Iran", "Kuwait"): continue
        g.append(sekil(geo, pr, "#E4E4DE", sw=1))
    for n in ("Syria", "Iran", "Kuwait"): g.append(sekil(U[n], pr, "#E4E4DE", sw=1.2))
    g += [sekil(U["Iraq"], pr, renk_mez, sw=2), sekil(U["Turkey"], pr, renk_tr, sw=2)]
    for r in (FIRAT, DICLE):
        g.append(f'<polyline points="{" ".join(f"{f(a)},{f(b)}" for a, b in (pr(*p) for p in r))}" fill="none" stroke="#3E7CB1" stroke-width="7" stroke-linejoin="round"/>')
    s.ekle(kirp(f"m{x}{y}{w}", x, y, w, h, "\n".join(g)), cerceve(x, y, w, h, renk=P["koyu_gri"], sw=3))
    return pr

def V01():  # Zigurat
    s = Sahne(1600, 900); s.ekle(rect(0, 0, 1600, 640, GOK, sw=0), rect(0, 640, 1600, 260, TOP, sw=0), zigurat(800, 720, 900, 520))
    s.ekle(bugday_demeti(180, 780, 0.8), bugday_demeti(260, 780, 0.8), kerpic_ev(1300, 760, 180, 130))
    s.etiket_bandi(20, 800, 1560, 90); kaydet(s, OUT, K + "V01")

def V02():  # Kil tablet + çubuk kalem (çivi yazısı dokusu)
    s = Sahne(1400, 1000); s.ekle(rect(100, 80, 1200, 820, "#F3E9D2", rx=20, sw=3), tablet_kil(600, 820, 520, 640))
    s.ekle(f'<g transform="rotate(30 1050 500)">' + rect(1030, 260, 30, 480, P["ahsap"], rx=8, sw=3) + poly([(1030, 740), (1060, 740), (1045, 800)], P["kahve"], sw=2.5) + "</g>")
    kaydet(s, OUT, K + "V02")

def V03():  # Tekerlekli araba
    s = Sahne(1600, 900); s.ekle(rect(0, 0, 1600, 620, GOK, sw=0), rect(0, 620, 1600, 280, TOP, sw=0), tekerlekli_araba(820, 760, 2.4))
    s.ekle(zigurat(1380, 640, 300, 200)); s.etiket_bandi(20, 800, 1560, 90); kaydet(s, OUT, K + "V03")

def V04():  # Aslanlı kapı (Hitit başkenti tarzı)
    s = Sahne(1600, 1000); s.ekle(rect(0, 0, 1600, 760, GOK, sw=0), rect(0, 760, 1600, 240, TOP, sw=0), aslanli_kapi(800, 820, 900, 640))
    s.ekle(k("ali_on_duz", 1350, 900, 330)); s.etiket_bandi(20, 920, 1560, 70); kaydet(s, OUT, K + "V04")

def V05():  # İlk sikkeler yakın plan + bugünkü bozuk para
    s = Sahne(1600, 800); s.ekle(rect(60, 60, 900, 680, "#FFF6E8", rx=20, sw=3), sikke(300, 400, 170), sikke(690, 400, 150, "#D6AE48"))
    s.ekle(rect(1040, 60, 500, 680, P["beyaz"], rx=20, sw=3), parca("bozuk_para", 1290, 400, yukseklik=280, capa="merkez"))
    s.etiket_bandi(60, 750, 900, 50).etiket_bandi(1040, 750, 500, 50); kaydet(s, OUT, K + "V05")

def V06():  # Bölge haritası: Anadolu ve Mezopotamya, Dicle-Fırat, 9 merkez noktası (boş)
    s = Sahne(1600, 1000); pr = bolge_harita(s, 20, 20, 1560, 880, renk_tr="#F6D7A7", renk_mez="#BFE0B0")
    for ad, (lo, la) in YER.items():
        x, y = pr(lo, la); s.ekle(isaret(x, y, 20)); s.etiket_bandi(x - 20, y - 20, 40, 40)
    s.ekle(pusula_gulu(1500, 100, 55)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V06")

def V07():  # Venn: Mezopotamya | ortak | Anadolu (ikonlar)
    s = Sahne(1600, 1000)
    s.ekle(f'<circle cx="590" cy="520" r="420" fill="#BFE0B0" fill-opacity="0.7" {kontur(4)}/>', f'<circle cx="1010" cy="520" r="420" fill="#F6D7A7" fill-opacity="0.7" {kontur(4)}/>')
    s.ekle(zigurat(400, 470, 230, 160), stel(420, 790, 120, 220), tablet_kil(800, 470, 120, 150), bugday_demeti(800, 800, 0.8),
           aslanli_kapi(1200, 480, 260, 200), sikke(1210, 700, 80))
    s.etiket_bandi(170, 30, 400, 70).etiket_bandi(1030, 30, 400, 70).etiket_bandi(700, 900, 200, 70)
    kaydet(s, OUT, K + "V07")

def V08():  # Karşılaştırma tablosu: Mezopotamya / Anadolu × yazı, mimari, ekonomi, hukuk
    s = Sahne(1600, 1150); x0, y0, kw, cw, rh = 30, 140, 300, 635, 240
    s.ekle(rect(x0 + kw, 20, cw, 120, "#BFE0B0", sw=3), rect(x0 + kw + cw, 20, cw, 120, "#F6D7A7", sw=3)); s.etiket_bandi(x0 + kw, 20, cw, 120).etiket_bandi(x0 + kw + cw, 20, cw, 120)
    sol = [lambda x, y: tablet_kil(x, y + 80, 120, 160), lambda x, y: zigurat(x, y + 90, 260, 170), lambda x, y: tekerlekli_araba(x + 40, y + 90, 0.7), lambda x, y: stel(x, y + 105, 110, 200)]
    sag = [lambda x, y: tablet_kil(x, y + 80, 120, 160), lambda x, y: aslanli_kapi(x, y + 95, 240, 180), lambda x, y: sikke(x, y, 80), None]
    for i in range(4):
        yy = y0 + i * rh; s.ekle(rect(x0, yy, kw, rh, P["acik_gri"], sw=3)); s.etiket_bandi(x0, yy, kw, rh)
        for j, fn in enumerate((sol[i], sag[i])):
            s.ekle(rect(x0 + kw + j * cw, yy, cw, rh, P["beyaz"], sw=3))
            if fn: s.ekle(fn(x0 + kw + j * cw + cw / 2, yy + rh / 2))
    kaydet(s, OUT, K + "V08")

def V09():  # Kanun steli (yazısız satır izleri)
    s = Sahne(1200, 1200); s.ekle(rect(0, 0, 1200, 1000, "#F4EFE6", sw=0), rect(0, 1000, 1200, 200, "#D9C7A8", sw=0), rect(380, 1000, 440, 60, "#C9B79A", sw=3), stel(600, 1000, 380, 900))
    s.ekle(k("zeynep_on_duz", 1000, 1150, 420)); kaydet(s, OUT, K + "V09")

def V10():  # Tablet arşivi / kütüphane rafları
    s = Sahne(1600, 1000); s.ekle(rect(0, 0, 1600, 760, "#EFE2C6", sw=0), rect(0, 760, 1600, 240, "#CDB48A", sw=0))
    for x in (120, 620, 1120): s.ekle(raf_tabletler(x, 140, 380, 620))
    s.etiket_bandi(20, 900, 1560, 90); kaydet(s, OUT, K + "V10")

def V11():  # Ticaret yolu: Asur → Kültepe ok; yanında kil tablet ve kumaş/maden ikonları
    s = Sahne(1600, 1000); pr = bolge_harita(s, 20, 20, 1560, 880, renk_tr="#F6D7A7", renk_mez="#BFE0B0")
    a, b = pr(*YER["Asur"]), pr(*YER["Kültepe"])
    s.ekle(f'<path d="M{f(a[0])},{f(a[1])} Q{f((a[0]+b[0])/2)},{f(min(a[1],b[1])-160)} {f(b[0])},{f(b[1])}" fill="none" stroke="{P["kirmizi"]}" stroke-width="9" stroke-dasharray="20 12"/>',
           ok(b[0] + 60, b[1] - 40, b[0] + 12, b[1] - 8, renk=P["kirmizi"], k=9), isaret(a[0], a[1], 22), isaret(b[0], b[1], 22))
    s.ekle(rect(1180, 620, 360, 240, P["beyaz"], rx=16, sw=3), tablet_kil(1270, 820, 90, 120), rect(1360, 720, 120, 90, "#8A6BB8", rx=8, sw=3), rect(1380, 700, 120, 90, "#B48BD8", rx=8, sw=3))
    s.ekle(pusula_gulu(1500, 100, 55)); kaydet(s, OUT, K + "V11")

def V12():  # Su kanalı ve tarla (Urartu tarzı sulama), dağ yamacı
    s = Sahne(1600, 900); s.ekle(rect(0, 0, 1600, 900, GOK, sw=0), k("dag", 400, 520, 420), kanal_tarla(0, 480, 1600, 420), kale_mini(1250, 520))
    s.etiket_bandi(20, 820, 1560, 70); kaydet(s, OUT, K + "V12")
def kale_mini(x, y, w=300):
    h = w * 0.53; n = 6; st = w / n
    return rect(x - w / 2, y - h, w, h, TAS, sw=3) + "".join(rect(x - w / 2 + i * st, y - h - st * 0.6, st * 0.6, st * 0.6, TAS, sw=2) for i in range(n))

def V13():  # Bilim ve düşünce: parşömen, papirüs, pergel, küre, gök gözlemi
    s = Sahne(1600, 900); s.ekle(rect(60, 60, 1480, 780, "#F3EBDD", rx=20, sw=3))
    s.ekle(parca("parsomen", 320, 600, yukseklik=360), parca("papirus", 700, 620, yukseklik=300), parca("pergel", 1030, 600, yukseklik=280), parca("kure", 1330, 640, yukseklik=380))
    s.etiket_bandi(60, 700, 1480, 120); kaydet(s, OUT, K + "V13")

def V14():  # Zaman şeridi: 6 durak ikonlu (zigurat, stel, tablet arşivi, aslanlı kapı, kale-kanal, sikke)
    s = Sahne(1600, 700); y = 360
    s.ekle(rect(40, y - 12, 1500, 24, P["acik_gri"], rx=12, sw=3), ok(1500, y, 1580, y, k=10, uc=34))
    ik = [lambda x: zigurat(x, 300, 200, 150), lambda x: stel(x, 310, 90, 190), lambda x: raf_tabletler(x - 80, 120, 160, 190),
          lambda x: aslanli_kapi(x, 310, 180, 160), lambda x: kale_mini(x, 300, 170), lambda x: sikke(x, 220, 70)]
    for i, fn in enumerate(ik):
        x = 150 + i * 255; s.ekle(fn(x), circle(x, y, 22, P["koyu_turuncu"], sw=3), bos_kutu(x - 110, 450, 220, 80)); s.etiket_bandi(x - 110, 450, 220, 80)
    kaydet(s, OUT, K + "V14")

def V15():  # 2x2 katkılar: yazı, tekerlek, para, kanun
    s = Sahne(1600, 1240); bg = lambda: [rect(0, 0, 770, 520, "#FFF6E8", sw=0)]
    izgara4(s, [(None, bg() + [tablet_kil(385, 470, 260, 360)]), (None, bg() + [tekerlekli_araba(400, 470, 1.4)]),
                (None, bg() + [sikke(300, 270, 120), sikke(520, 300, 95, "#D6AE48")]), (None, bg() + [stel(385, 500, 220, 440)])])
    kaydet(s, OUT, K + "V15")

def V16():  # Müzede tablet ve sikke vitrini, öğrenciler
    s = Sahne(1600, 1000); y = 880
    vit = lambda x, inner: rect(x, 460, 300, 180, "#E9DCC6", sw=3) + rect(x, 240, 300, 220, "#EAF4FA", sw=3) + inner
    ek = [rect(0, 0, 1600, 650, "#F4EFE6", sw=0), rect(0, 650, 1600, 300, "#D9C7A8", sw=0),
          vit(420, tablet_kil(570, 450, 120, 170)), vit(780, sikke(930, 350, 70)), vit(1140, stel(1290, 455, 100, 200))]
    dizi_sahne(s, None, [("ogrt_e_yan_gosteren", 230, 560), ("elif_arka", 570, 380), ("can_arka", 930, 380), ("defne_arka", 1290, 380)], y=y, ek=ek)
    kaydet(s, OUT, K + "V16")

if __name__ == "__main__":
    for a in (sys.argv[1:] or [f"V{i:02d}" for i in range(1, 17)]): globals()[a]()
