import math
"""SB.7.2.2 · Bölgesel ve küresel sorunların çözümünde ülkemizin rolü — görseller (yazısız, gerçek kişi yok)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.7.2.2_"
U = ulkeler()

def bolge(s, x, y, w, h, bb, kid, vurgu=None):
    pr = Proj(bb, x, y, w, h, pay=0.0); g = [rect(x, y, w, h, A["deniz"], sw=0)]
    for n, geo in U.items():
        b = bbox_of([geo])
        if b[2] > bb[0] - 10 and b[0] < bb[2] + 10 and b[3] > bb[1] - 10 and b[1] < bb[3] + 10:
            g.append(sekil(geo, pr, (vurgu or {}).get(n, A["kara"]), sw=1))
    s.ekle(kirp(f"{kid}{x}{y}", x, y, w, h, "\n".join(g)), cerceve(x, y, w, h, renk=P["koyu_gri"], sw=3))
    return pr

def bayrakcik(x, y, renk, w=60):
    return rect(x - 3, y, 6, 90, P["koyu_gri"], sw=0) + rect(x + 3, y, w, w * 0.62, renk, sw=2.5)

def V01():  # Türkiye'den yardım okları: Somali, Pakistan, Afganistan, Suriye, Libya
    s = Sahne(1600, 1000); pr = bolge(s, 20, 20, 1560, 880, (5, -5, 80, 48), "y", {"Turkey": A["vurgu"]})
    o = pr(34, 39)
    for lo, la in [(47.5, 6.0), (70.5, 28.8), (66, 34), (38, 35), (17, 28)]:
        X, Y = pr(lo, la); L = math.hypot(X - o[0], Y - o[1]); t = (L - 26) / L
        s.ekle(ok(o[0], o[1], o[0] + (X - o[0]) * t, o[1] + (Y - o[1]) * t, P["kirmizi"], 6, 24), isaret(X, Y, 20, P["sari"]))
    s.ekle(pusula_gulu(1510, 100, 45)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V01")

def V02():  # Karadeniz tahıl koridoru: Odesa'dan boğazlardan Akdeniz'e gemi rotası, buğday
    s = Sahne(1600, 1000); pr = bolge(s, 20, 20, 1560, 880, (22, 34, 42, 48), "k")
    rota = [(30.7, 46.4), (30.5, 44.5), (29.2, 41.9), (29.05, 41.1), (28.3, 40.75), (26.6, 40.3), (25.8, 39.5), (25.5, 37.5), (26.5, 35.2)]
    pts = [pr(*p) for p in rota]
    s.ekle('<path d="M' + " L".join(f"{f(a)},{f(b)}" for a, b in pts) + f'" stroke="{P["kirmizi"]}" stroke-width="6" stroke-dasharray="18 10" fill="none"/>')
    s.ekle(ok(pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1], P["kirmizi"], 6, 26), k("gemi", pts[1][0], pts[1][1] + 30, 70))
    s.ekle(isaret(*pts[0], 20, P["sari"]), isaret(*pts[3], 20, P["sari"]), k("bugday_tarla", 1350, 900, 150) if False else "", daire_ikon(1430, 830, 70, "ekmek", P["acik_sari"]))
    s.ekle(pusula_gulu(1510, 100, 45)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V02")

def V03():  # Çadır kent: sıralı çadırlar, yardım kolileri, su tankı
    s = Sahne(1600, 900)
    og = [("kamp_cadiri", 200 + i * 260, 170 + (i % 2) * 20, False, 640) for i in range(6)] + [("kamp_cadiri", 330 + i * 260, 210, False, 760) for i in range(5)]
    dizi_sahne(s, "ap_dag", og + [("yardim_kolisi", 1450, 110, False, 870), ("yardim_kolisi", 1340, 90, False, 870)], y=860, bant=False)
    s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V03")

def V04():  # Yurt dışında arama kurtarma: hasarlı bina, kurtarma ekibi (itfaiye kıyafeti), köpek
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_sokak", [("catlak_bina", 400, 560), ("itfaiye_yan_gosteren", 900, 540, True), ("kopek", 1100, 150), ("itfaiye_on_duz", 1350, 540)], y=870)
    s.ekle(turk_bayragi(1460, 120, 100, direk=False))
    kaydet(s, OUT, K + "V04")

def V05():  # Arabuluculuk: masa, üç renkli bayrakçık (ortada turuncu = Türkiye temsilî), yetişkinler
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_salon", [("baba_on_duz", 350, 520), ("ogrt_e_on_duz", 800, 530), ("bilimci_on_duz", 1250, 520)], y=880)
    s.ekle(toplanti_masasi(250, 680, 1100), bayrakcik(560, 610, "#9CC3E6"), bayrakcik(780, 640, A["vurgu"], 50), bayrakcik(1010, 610, "#B9D99B"))
    kaydet(s, OUT, K + "V05")

def V06():  # Sıfır atık: okulda toplanan atık (kg) — kâğıt 120, plastik 80, cam 60, metal 40 (çöp kutusu renkleri)
    s = Sahne(1600, 1000); x0, y0, w, h = 200, 120, 1300, 600; deg = [120, 80, 60, 40]; renk = ["#5B8EC0", "#F2C230", "#6FB07A", "#9AA3AD"]
    for t in range(0, 121, 20):
        Y = y0 + h - h * t / 120; s.ekle(f'<path d="M{x0},{f(Y)} L{x0+w},{f(Y)}" stroke="#DDDDDD" stroke-width="2"/>'); s.etiket_bandi(x0 - 120, Y - 20, 100, 40)
    s.ekle(line(x0, y0 + h, x0 + w, y0 + h, sw=4), line(x0, y0, x0, y0 + h, sw=4))
    for i, v in enumerate(deg):
        bx = x0 + 110 + i * 300; bh = h * v / 120
        s.ekle(rect(bx, y0 + h - bh, 170, bh, renk[i], sw=3), cop_kutusu(bx + 85, y0 + h + 150, renk[i], 0.8))
    kaydet(s, OUT, K + "V06")

def kuyu(x, y, s=1):
    o = rect(x - 90 * s, y - 90 * s, 180 * s, 90 * s, "#C9BFAF", sw=3) + "".join(line(x - 90 * s, y - 90 * s + i * 30 * s, x + 90 * s, y - 90 * s + i * 30 * s, sw=1.5, color="#9A8F7E") for i in range(1, 3))
    o += rect(x + 40 * s, y - 230 * s, 20 * s, 140 * s, "#5B7FA6", sw=2.5) + rect(x + 20 * s, y - 240 * s, 120 * s, 18 * s, "#5B7FA6", rx=6, sw=2.5) + rect(x - 10 * s, y - 200 * s, 50 * s, 16 * s, "#5B7FA6", sw=2)
    return o + f'<path d="M{f(x-5*s)},{f(y-184*s)} q-5,20 0,35 q5,15 0,30" stroke="{P["mavi"]}" stroke-width="{f(8*s)}" fill="none"/>' + rect(x - 40 * s, y - 120 * s, 60 * s, 30 * s, "#8C6A3E", sw=2)

def akasya(x, y, s=1):
    return rect(x - 8 * s, y - 160 * s, 16 * s, 160 * s, "#6B4F33", sw=2) + f'<ellipse cx="{x}" cy="{f(y-180*s)}" rx="{f(140*s)}" ry="{f(40*s)}" fill="#7FA35A" stroke="{P["kontur"]}" stroke-width="2.5"/>'

def V07():  # Kurak bölgede su kuyusu (kalkınma yardımı): kuyu, akasya, kova
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#F6E7C8", sw=0), rect(0, 560, 1600, 340, "#E2C48E", sw=0), parca("gunes_disk", 1400, 150, yukseklik=160, capa="merkez"),
           akasya(250, 620, 1.3), akasya(1350, 600, 1.0), kuyu(800, 760, 1.6), turk_bayragi(1000, 380, 90, direk=False))
    s.etiket_bandi(20, 910, 1560, 80) if False else None
    kaydet(s, OUT, K + "V07")

def V08():  # Uluslararası kurum binası önünde renkli bayrakçık dizisi
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_sehir", [("kongre_bina", 800, 560)], y=860, bant=False)
    for i, c in enumerate(["#9CC3E6", "#B9D99B", A["vurgu"], "#F7C948", "#C9B6E4", "#F2B8B0", "#A8D5C2"]):
        x = 260 + i * 180; s.ekle(rect(x - 4, 560, 8, 300, P["koyu_gri"], sw=0), rect(x + 4, 560, 90, 56, c, sw=2.5))
    kaydet(s, OUT, K + "V08")

def V09():  # Bölgesel / küresel sorun kartları: sel, fabrika, çadır, heyelan, termometre, çatlak bina + 2 kutu
    s = Sahne(1600, 1200)
    for i, ad in enumerate(["sel", "fabrika", "kamp_cadiri", "heyelan", "termometre", "catlak_bina"]):
        x = 30 + (i % 3) * 520; y = 30 + (i // 3) * 370; ih = min(260, 400 / oran(ad))
        s.ekle(rect(x, y, 500, 340, P["beyaz"], rx=18, sw=3), k(ad, x + 250, y + 310, ih), circle(x + 40, y + 40, 24, P["beyaz"], sw=3))
    s.ekle(renkli_kutu(80, 800, 680, 360, "#DCEBF7"), renkli_kutu(840, 800, 680, 360, "#FCE8CF"))
    s.etiket_bandi(100, 810, 640, 60); s.etiket_bandi(860, 810, 640, 60); kaydet(s, OUT, K + "V09")

def V10():  # Neden-sonuç: merkezde termometre (küresel ısınma) → sel, kuraklık (çatlak toprak), göç (çadır), boş
    s = Sahne(1600, 1000); cx, cy = 800, 500
    s.ekle(daire_ikon(cx, cy, 150, "termometre", P["acik_sari"]))
    catlak = rect(0, 0, 400, 260, "#E2C48E", rx=20, sw=3) + "".join(f'<path d="M{60+i*70},{40} l20,60 l-30,50 l25,70" stroke="#8C6A3E" stroke-width="4" fill="none"/>' for i in range(5))
    for (X, Y, ic) in [(250, 200, kutu_ikon(50, 70, 400, 260, "sel", "#E3F1DA")), (1350, 200, f'<g transform="translate(1150,70)">{catlak}</g>'), (250, 800, kutu_ikon(50, 670, 400, 260, "kamp_cadiri", "#E3F1DA")), (1350, 800, bos_kutu(1150, 670, 400, 260))]:
        s.ekle(ok(cx + (X - cx) * 0.27, cy + (Y - cy) * 0.37, X + (cx - X) * 0.28, Y + (cy - Y) * 0.4, P["koyu_gri"], 6, 22), ic)
    kaydet(s, OUT, K + "V10")

def V11():  # Havalimanında yardım uçağı, koli yığını, kamyon
    s = Sahne(1600, 900)
    s.ekle(rect(0, 0, 1600, 900, "#DCEBF7", sw=0), rect(0, 600, 1600, 300, "#9AA3AD", sw=0), "".join(rect(60 + i * 220, 740, 120, 16, P["beyaz"], sw=0) for i in range(8)),
           k("ucak", 600, 640, 330), k("kamyon", 1350, 840, 250))
    for i in range(3):
        for j in range(3 - i): s.ekle(k("yardim_kolisi", 1000 + j * 90 + i * 45, 840 - i * 75, 80))
    kaydet(s, OUT, K + "V11")

def V12():  # Akış: büyüteç (sorunu belirle) → kumbara (yardım topla) → uçak (ulaştır) → okul (kalıcı çözüm)
    s = Sahne(1600, 600)
    for i, ad in enumerate(["buyutec", "bagis_kumbarasi", "ucak", "okul"]):
        x = 40 + i * 395; s.ekle(kutu_ikon(x, 80, 330, 300, ad, ["#FFF2C6", "#E3F1DA", "#DCEBF7", "#FCE8CF"][i]))
        if i < 3: s.ekle(ok(x + 335, 230, x + 390, 230, P["koyu_gri"], 6, 20))
        s.etiket_bandi(x, 400, 330, 110)
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for fn in (V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12):
        try: fn()
        except Exception as e: import traceback; traceback.print_exc(); print("HATA", fn.__name__, e)
