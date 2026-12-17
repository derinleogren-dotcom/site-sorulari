"""SB.7.1.3 · Türk toplumunun millî meseleler karşısındaki tutum ve davranışları — görseller (yazısız, gerçek kişi yok)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.7.1.3_"
U = ulkeler()
DEPREM = ["Kahramanmaraş", "Hatay", "Adıyaman", "Malatya", "Gaziantep", "Osmaniye", "Adana", "Diyarbakır", "Şanlıurfa", "Kilis", "Elazığ"]

def fidan(x, y, s=1):
    return (rect(x - 4 * s, y - 70 * s, 8 * s, 70 * s, P["kahve"], sw=2) + circle(x, y - 85 * s, 28 * s, "#7DBE6A", sw=2.5)
            + circle(x - 20 * s, y - 70 * s, 18 * s, "#6FB07A", sw=2) + f'<ellipse cx="{x}" cy="{y}" rx="{f(40*s)}" ry="{f(10*s)}" fill="#8C6A3E"/>')

def V01():  # Dağ yolunda kağnı ve cephane sandıkları/mermi (kişi yok)
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_dag", [("kagni", 700, 360), ("top_mermisi", 1150, 200), ("top_mermisi", 1260, 180, True), ("kagni", 260, 260, True)], y=860, bant=False)
    s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V01")

def V02():  # Uçak bağışı kampanyası: kumbara, bozuk paralar → uçak
    s = Sahne(1600, 700)
    s.ekle(k("bagis_kumbarasi", 300, 560, 320), k("bozuk_para", 520, 560, 90), ok(640, 360, 900, 360, P["koyu_gri"], 9, 32), k("ucak", 1220, 470, 260), turk_bayragi(80, 60, 120))
    s.etiket_bandi(20, 600, 1560, 90); kaydet(s, OUT, K + "V02")

def V03():  # Deprem bölgesine yardım: kamyona koli taşıyan öğrenciler, hasarlı bina arkada
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_sokak", [("catlak_bina", 250, 520), ("kamyon", 750, 330), ("yardim_kolisi", 1000, 120), ("ali_yan_duz", 1150, 420, True), ("zeynep_yan_duz", 1350, 410, True), ("baba_yan_duz", 1500, 520, True)], y=870)
    kaydet(s, OUT, K + "V03")

def V04():  # Okulda bağış standı: kumbara, koliler, öğrenciler ve öğretmen
    s = Sahne(1600, 900)
    ek = [rect(500, 600, 600, 30, "#B98E5A", rx=6, sw=3), rect(530, 630, 26, 250, "#8C6239", sw=2), rect(1044, 630, 26, 250, "#8C6239", sw=2)]
    dizi_sahne(s, "ap_okul_bahce", [("ogrt_e_yan_gosteren", 300, 560), ("can_yan_duz", 1220, 420, True), ("defne_yan_duz", 1420, 410, True)], y=880, ek=[])
    s.ekle(*ek, k("bagis_kumbarasi", 640, 605, 130), k("yardim_kolisi", 820, 605, 110), k("yardim_kolisi", 960, 605, 90))
    kaydet(s, OUT, K + "V04")

def V05():  # 2023 depremleri: 11 il kırmızı, diğer bölgelerden yardım okları
    s = Sahne(1600, 1000); I = iller()
    pr = turkiye(s, 20, 20, 1560, 880, renkler={il: "#E07A6A" for il in DEPREM})
    for il in ("İstanbul", "İzmir", "Ankara", "Trabzon", "Van"):
        X1, Y1 = pr(*merkez(I[il])); X2, Y2 = pr(37.6, 37.6)
        s.ekle(ok(X1, Y1, X1 + (X2 - X1) * 0.8, Y1 + (Y2 - Y1) * 0.8, P["mavi"], 6, 24), circle(X1, Y1, 14, P["mavi"], sw=2.5))
    s.ekle(pusula_gulu(1510, 100, 45)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V05")

def V06():  # Zaman şeridi: mermi (1915), kağnı (1919-22), gemi (1974), hasarlı bina (1999), koli (2023)
    s = Sahne(1600, 760); y = 400
    s.ekle(ok(30, y, 1570, y, P["koyu_gri"], 8, 30))
    for i, ad in enumerate(["top_mermisi", "kagni", "zirhli_savas_gemisi", "catlak_bina", "yardim_kolisi"]):
        x = 180 + i * 300; s.ekle(circle(x, y, 18, P["kirmizi"], sw=3), daire_ikon(x, y - 170, 115, ad, P["acik_sari"]))
        s.etiket_bandi(x - 100, y + 40, 200, 55); s.etiket_bandi(x - 135, y + 110, 270, 170)
    kaydet(s, OUT, K + "V06")

def V07():  # Kıbrıs ve Türkiye: ada vurgulu, Anadolu'dan adaya kesik ok
    s = Sahne(1600, 1000); pr = Proj((26, 31.5, 40, 39.5), 20, 20, 1560, 880, pay=0.0)
    g = [rect(20, 20, 1560, 880, A["deniz"], sw=0)]
    for n, geo in U.items():
        b = bbox_of([geo])
        if b[2] > 20 and b[0] < 45 and b[3] > 28 and b[1] < 42: g.append(sekil(geo, pr, A["vurgu"] if n in ("Cyprus", "N. Cyprus") else (A["kara"] if n == "Turkey" else A["gri"]), sw=1.5))
    s.ekle(kirp("kb", 20, 20, 1560, 880, "\n".join(g)), cerceve(20, 20, 1560, 880, renk=P["koyu_gri"], sw=3))
    X1, Y1 = pr(33.6, 36.3); X2, Y2 = pr(33.4, 35.4)
    s.ekle(ok(X1, Y1, X2, Y2, P["kirmizi"], 6, 24), isaret(*pr(33.4, 35.2), 22, P["sari"]), isaret(*pr(33.0, 37.8), 22))
    s.ekle(pusula_gulu(1510, 100, 45)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V07")

def V08():  # Bayrak asılı apartman ve evler (millî gün)
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_sokak", [("apartman", 520, 700), ("mustakil_ev", 1150, 420)], y=860, bant=False)
    for (x, y) in [(560, 330), (560, 470), (420, 600), (1120, 560)]: s.ekle(turk_bayragi(x, y, 110, direk=False))
    kaydet(s, OUT, K + "V08")

def V09():  # Okul yardım kampanyası: sınıflara göre koli sayısı (renk numaralı) 18, 24, 30, 12
    s = Sahne(1600, 1000); x0, y0, w, h = 200, 130, 1300, 600; deg = [18, 24, 30, 12]; renk = ["#9CC3E6", "#B9D99B", "#F7C948", "#F2B8B0"]
    for t in range(0, 31, 6):
        Y = y0 + h - h * t / 30; s.ekle(f'<path d="M{x0},{f(Y)} L{x0+w},{f(Y)}" stroke="#DDDDDD" stroke-width="2"/>'); s.etiket_bandi(x0 - 120, Y - 20, 100, 40)
    s.ekle(line(x0, y0 + h, x0 + w, y0 + h, sw=4), line(x0, y0, x0, y0 + h, sw=4))
    for i, v in enumerate(deg):
        bx = x0 + 110 + i * 300; bh = h * v / 30
        s.ekle(rect(bx, y0 + h - bh, 170, bh, renk[i], sw=3), k("yardim_kolisi", bx + 85, y0 + h - bh - 8, 70)); s.etiket_bandi(bx - 20, y0 + h + 20, 210, 70)
    kaydet(s, OUT, K + "V09")

def V10():  # Geçmiş / günümüz dayanışması: kağnı-mermi / kamyon-koli
    s = Sahne(1600, 700)
    panel(s, 20, 20, 770, 520, [k("kagni", 380, 480, 260), k("top_mermisi", 640, 480, 120)], arka="ap_dag")
    panel(s, 810, 20, 770, 520, [k("kamyon", 330, 480, 250), k("yardim_kolisi", 620, 480, 110), k("yardim_kolisi", 700, 480, 80)], arka="ap_sokak")
    s.ekle(circle(65, 65, 28, P["beyaz"], sw=3), circle(855, 65, 28, P["beyaz"], sw=3))
    s.etiket_bandi(20, 560, 770, 120); s.etiket_bandi(810, 560, 770, 120); kaydet(s, OUT, K + "V10")

def V11():  # Yangın sonrası fidan dikimi: yanmış alan (kahverengi), fidanlar, öğrenciler ve itfaiye eri
    s = Sahne(1600, 900)
    zemin = f'<path d="M0,620 Q500,580 900,630 T1600,610 L1600,900 L0,900 Z" fill="#8F7A62"/>' + "".join(rect(80 + i * 140, 520 + (i % 3) * 20, 14, 120, "#4A3B2C", sw=0) for i in range(5))
    dizi_sahne(s, "ap_orman", [("emre_yan_egilmis", 760, 380), ("elif_yan_duz", 1080, 410, True), ("itfaiye_yan_duz", 1400, 540, True)], y=860, ek=[zemin])
    for x in (560, 660, 900, 960, 1220): s.ekle(fidan(x, 860 - (x % 3) * 6, 0.9))
    kaydet(s, OUT, K + "V11")

def V12():  # Kavram haritası: merkezde bayrak; 4 kol: kumbara, koli, kağnı, fidan (biri boş)
    s = Sahne(1600, 1000); cx, cy = 800, 500
    s.ekle(circle(cx, cy, 160, P["beyaz"], sw=4), turk_bayragi(cx - 105, cy - 70, 210, direk=False))
    for (X, Y, ic) in [(250, 200, k("bagis_kumbarasi", 250, 300, 180)), (1350, 200, k("kagni", 1350, 290, 150)), (250, 800, k("yardim_kolisi", 250, 900, 170)), (1350, 800, None)]:
        s.ekle(ok(cx + (X - cx) * 0.27, cy + (Y - cy) * 0.37, X + (cx - X) * 0.28, Y + (cy - Y) * 0.4, P["koyu_gri"], 6, 22))
        s.ekle(rect(X - 200, Y - 130, 400, 260, "#E3F1DA", rx=20, sw=3) + ic if ic else bos_kutu(X - 200, Y - 130, 400, 260))
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for fn in (V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12):
        try: fn()
        except Exception as e: import traceback; traceback.print_exc(); print("HATA", fn.__name__, e)
