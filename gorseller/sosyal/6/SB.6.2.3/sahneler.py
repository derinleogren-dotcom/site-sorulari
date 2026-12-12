"""SB.6.2.3 · Ülkemizin Türk dünyasıyla kültürel iş birlikleri — görseller (yazısız)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
from tarih_ogeleri import ates
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.6.2.3_"
U = ulkeler()
TD = ["Turkey", "Azerbaijan", "Kazakhstan", "Kyrgyzstan", "Uzbekistan", "Turkmenistan"]
TR = dict(zip(TD, [A["vurgu"], "#9CC3E6", "#F7C948", "#F2B8B0", "#B9D99B", "#C9B6E4"]))
BAS = {"Turkey": (32.85, 39.93), "Azerbaijan": (49.87, 40.41), "Kazakhstan": (71.45, 51.17), "Kyrgyzstan": (74.6, 42.87), "Uzbekistan": (69.24, 41.3), "Turkmenistan": (58.38, 37.95)}
BB = (22, 30, 90, 56)

def turk_dunyasi(s, x, y, w, h, renk=lambda n: TR[n], kid="t"):
    pr = Proj(BB, x, y, w, h, pay=0.0); g = [rect(x, y, w, h, A["deniz"], sw=0)]
    for n, geo in U.items():
        b = bbox_of([geo])
        if b[2] > 10 and b[0] < 100 and b[3] > 20 and b[1] < 65 and n not in TD: g.append(sekil(geo, pr, "#E4E4DE", sw=1))
    for n in TD: g.append(sekil(U[n], pr, renk(n), sw=2))
    s.ekle(kirp(f"{kid}{x}{y}", x, y, w, h, "\n".join(g)), cerceve(x, y, w, h, renk=P["koyu_gri"], sw=3))
    return pr

def V01():  # Türk devletleri renkli, başkentlerde boş işaret
    s = Sahne(1600, 1000); pr = turk_dunyasi(s, 20, 20, 1560, 880)
    for n in TD:
        X, Y = pr(*BAS[n]); s.ekle(isaret(X, Y, 22))
    s.ekle(pusula_gulu(1510, 100, 45)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V01")

def V02():  # Ankara'dan başkentlere uçuş/öğrenci değişimi yayları
    s = Sahne(1600, 1000); pr = turk_dunyasi(s, 20, 20, 1560, 880, renk=lambda n: A["vurgu"] if n == "Turkey" else A["kara"])
    x0, y0 = pr(*BAS["Turkey"])
    for n in TD[1:]:
        X, Y = pr(*BAS[n]); mx, my = (x0 + X) / 2, min(y0, Y) - 140
        s.ekle(f'<path d="M{f(x0)},{f(y0)} Q{f(mx)},{f(my)} {f(X)},{f(Y)}" stroke="{P["kirmizi"]}" stroke-width="4" stroke-dasharray="14 10" fill="none"/>', isaret(X, Y, 18, P["sari"]))
    s.ekle(circle(x0, y0, 16, P["kirmizi"], sw=3), parca("ucak", 520, 160, yukseklik=90))
    s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V02")

def V03():  # Nevruz: ateş üzerinden atlayan çocuk, davul-zurna, aile
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_park", [("davul_zurna", 260, 300), ("dede_on_duz", 480, 520), ("ali_yan_yukari", 1000, 400), ("elif_on_duz", 1250, 420), ("anne_yan_duz", 1440, 540, True)], y=870,
               ek=[ates(780, 860, 1.6)])
    kaydet(s, OUT, K + "V03")

def kart(s, x, y, w, h, ic):
    s.ekle(rect(x, y, w, h, P["beyaz"], rx=18, sw=3), ic, circle(x + 40, y + 40, 24, P["beyaz"], sw=3))

def V04():  # Ortak kültür unsurları kartları
    s = Sahne(1600, 1150); og = ["hali", "kilim_tezgahi", "davul_zurna", "eski_kitap", "cay_takimi", "sultan_cadiri"]
    for i, ad in enumerate(og):
        x = 30 + (i % 3) * 520; y = 30 + (i // 3) * 560; ih = min(300, 400 / oran(ad))
        kart(s, x, y, 500, 460, parca(ad, x + 250, y + 400, yukseklik=ih)); s.etiket_bandi(x, y + 470, 500, 60)
    kaydet(s, OUT, K + "V04")

def bayrakcik(x, y, renk, w=70):
    return rect(x - 3, y, 6, 90, P["koyu_gri"], sw=0) + rect(x + 3, y, w, w * 0.62, renk, sw=2.5)

def V05():  # Toplantı: masada 6 renkli bayrakçık (temsilî), yetişkinler
    s = Sahne(1600, 900); ek = [toplanti_masasi(300, 680, 1000)] + [bayrakcik(380 + i * 150, 592, c, 56) for i, c in enumerate(TR.values())]
    dizi_sahne(s, "ap_salon", [("baba_on_duz", 300, 520), ("anne_on_duz", 560, 500), ("ogrt_e_on_duz", 820, 530), ("ogrt_k_on_duz", 1060, 500), ("bilimci_on_duz", 1310, 520)], y=880, ek=[], bant=True)
    s.ekle(*ek); kaydet(s, OUT, K + "V05")

def V06():  # Türk dünyası haftası etkinliğine katılım (resimli grafik, 1 simge = 10 öğrenci): Nevruz 4, yemek 3,5, halk oyunu 3, film 2,5
    s = Sahne(1600, 820)
    piktogram(s, 120, 110, [("ates_ik", 4)] if False else [("davul_zurna", 3), ("cay_takimi", 3.5), ("sultan_cadiri", 2.5), ("eski_kitap", 4)])
    for i in range(4): s.etiket_bandi(1000, 70 + i * 170, 560, 80)
    s.etiket_bandi(20, 740, 1560, 70); kaydet(s, OUT, K + "V06")

def V07():  # Zaman şeridi: 4 iş birliği adımı (öğrenci uçağı, toplantı masası, kitap, TV yayını)
    s = Sahne(1600, 700); y = 360
    s.ekle(ok(60, y, 1560, y, P["koyu_gri"], 8, 30))
    ik = ["ucak", "kongre_bina", "eski_kitap", "radyo"]
    for i, ad in enumerate(ik):
        x = 220 + i * 370
        s.ekle(circle(x, y, 18, P["kirmizi"], sw=3), daire_ikon(x, y - 170, 110, ad, P["acik_sari"]))
        s.etiket_bandi(x - 120, y + 40, 240, 55); s.etiket_bandi(x - 160, y + 110, 320, 150)
    kaydet(s, OUT, K + "V07")

def V08():  # TV yayını: ekranda halk oyunu/davul; dalgalar haritadaki ülkelere
    s = Sahne(1600, 900)
    s.ekle(tv(60, 200, 520, 340, parca("davul_zurna", 320, 500, yukseklik=250)))
    pr = turk_dunyasi(s, 680, 60, 880, 620, kid="tv")
    for r in (60, 100, 140):
        s.ekle(f'<path d="M{600},{370-r} A{r},{r} 0 0 1 {600},{370+r}" stroke="{P["kirmizi"]}" stroke-width="5" fill="none"/>')
    for n in TD[1:]:
        X, Y = pr(*BAS[n]); s.ekle(isaret(X, Y, 16, P["sari"]))
    s.etiket_bandi(20, 720, 1560, 160); kaydet(s, OUT, K + "V08")

def V09():  # Kütüphanede ortak tarih/edebiyat kitapları inceleyen öğrenciler
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_kutuphane", [("zeynep_yan_oturan", 420, 400), ("can_yan_oturan", 1180, 400, True)], y=880,
               ek=[rect(500, 600, 600, 26, P["ahsap"], rx=6, sw=3), rect(530, 626, 24, 260, P["kahve"], sw=2), rect(1046, 626, 24, 260, P["kahve"], sw=2)])
    s.ekle(parca("eski_kitap", 690, 605, yukseklik=110), parca("kitap_yigini", 900, 605, yukseklik=130), parca("harita_rulo", 1020, 605, yukseklik=60))
    kaydet(s, OUT, K + "V09")

def V10():  # Venn: iki daire (Türkiye - Azerbaycan), kesişimde ortak unsurlar, kenarlarda boş
    s = Sahne(1600, 1000)
    s.ekle(f'<circle cx="600" cy="480" r="400" fill="{A["vurgu"]}" fill-opacity="0.35" stroke="{P["kontur"]}" stroke-width="4"/>',
           f'<circle cx="1000" cy="480" r="400" fill="#9CC3E6" fill-opacity="0.45" stroke="{P["kontur"]}" stroke-width="4"/>')
    for i, ad in enumerate(["davul_zurna", "hali", "cay_takimi"]):
        s.ekle(parca(ad, 800, 300 + i * 220, yukseklik=150, capa="merkez"))
    for x in (380, 1220):
        for j in range(3): s.ekle(bos_kutu(x - 120, 260 + j * 170, 240, 120))
    s.etiket_bandi(300, 920, 600, 70); s.etiket_bandi(800, 920, 600, 70); kaydet(s, OUT, K + "V10")

def V11():  # Festival: otağ çadırı, halı, kilim tezgâhı, öğrenciler
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_okul_bahce", [("sultan_cadiri", 420, 520), ("kilim_tezgahi", 900, 360), ("defne_yan_duz", 1150, 420, True), ("emre_on_gosteren", 1380, 430)], y=870,
               ek=[parca("hali", 760, 870, yukseklik=90)])
    kaydet(s, OUT, K + "V11")

def V12():  # Proje akışı: fikir → ortak toplantı → ortak ürün (kitap) → paylaşım (TV)
    s = Sahne(1600, 600); ik = ["ampul", "kongre_bina", "kitap_acik", "radyo"]
    for i, ad in enumerate(ik):
        x = 40 + i * 395; s.ekle(kutu_ikon(x, 80, 330, 300, ad, ["#FFF2C6", "#E3F1DA", "#DCEBF7", "#FCE8CF"][i]))
        if i < 3: s.ekle(ok(x + 335, 230, x + 390, 230, P["koyu_gri"], 6, 20))
        s.etiket_bandi(x, 400, 330, 110)
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for fn in (V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12):
        try: fn()
        except Exception as e: import traceback; traceback.print_exc(); print("HATA", fn.__name__, e)
