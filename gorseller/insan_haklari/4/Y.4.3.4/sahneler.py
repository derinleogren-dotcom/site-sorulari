"""Y.4.3.4 Adaletin veya eşitliğin sağlandığı ve sağlanamadığı durumları karşılaştırır · görseller (yalnız PNG)."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
from _ihvd import *
from _din4 import soru_daire
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.3.4"
LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")
def ikili(a, b, v): paneller([a, b], LW, LH).kaydet(yol(v))
def bg(): return [rect0(0, 0, LW, LH, "#EAF4FB"), zemin(LW, 450, "#CFE3B8")]
def ic(): return [rect0(0, 0, LW, LH, "#FBF3E4"), zemin(LW, 450, "#E3D3BA")]
def pasta(cx, cy, r, oranlar, renkler):
    o, a0 = [], -90
    for p_, c in zip(oranlar, renkler):
        a1 = a0 + 360 * p_; x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0)); x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        o.append(path(f"M{f(cx)},{f(cy)} L{f(x0)},{f(y0)} A{f(r)},{f(r)} 0 {1 if p_ > 0.5 else 0},1 {f(x1)},{f(y1)} Z", c, sw=3)); a0 = a1
    return "".join(o)

def V01():  # takım seçimi: sol Can hep kenarda · sağ kura (torba) ile herkes takımda
    a = bg() + [kisi("emre_yan_duz", 200, 560, 380), kisi("ali_yan_duz", 330, 560, 380), kisi("kerem_yan_duz", 460, 560, 360), kisi("can_yan_duz", 690, 560, 300, ayna=True), soru_daire(690, 200, 40)]
    b = bg() + [kisi("emre_on_duz", 130, 560, 380), kisi("can_on_duz", 260, 560, 300), esya("torba_bilye", 400, 560, 120), kisi("ali_on_duz", 540, 560, 380), kisi("kerem_on_duz", 670, 560, 360)]
    ikili(a, b, "V01")

def V02():  # pasta paylaşımı: sol eşit değil · sağ eşit
    r4 = ["#F2B544", "#E98FA0", "#4F9AD8", "#5E9A4E"]
    def p(o): return [rect0(0, 0, LW, LH, "#FFFDF4"), pasta(400, 300, 220, o, r4)]
    ikili(p([0.55, 0.25, 0.12, 0.08]), p([0.25] * 4), "V02")

def V03():  # ödül: sol bir çocukta üç kupa, diğerlerinde yok · sağ herkese birer yıldız
    a = ic() + [kisi(f"{n}_on_duz", 150 + i * 250, 560, 340) for i, n in enumerate(["ece", "kerem", "ayse"])] + [kupa(30 + k * 45, 560, 70) for k in range(3)]
    b = ic() + [kisi(f"{n}_on_duz", 150 + i * 250, 560, 340) for i, n in enumerate(["ece", "kerem", "ayse"])] + [yildiz5(150 + i * 250, 170, 40) for i in range(3)]
    ikili(a, b, "V03")

def V04():  # oyun süresi: sol saatler 45 / 5 dk · sağ 20 / 20 dk (dilimli saat)
    def dsaat(cx, cy, dk, renk):
        return circle(cx, cy, 110, "#FFFFFF", sw=5) + pasta(cx, cy, 100, [dk / 60, 1 - dk / 60], [renk, "#FFFFFF"]) + circle(cx, cy, 8, P["koyu_gri"], sw=0)
    def p(d1, d2): return [rect0(0, 0, LW, LH, "#FFFFFF"), yuz_kirp("kerem", 220, 110, 70), yuz_kirp("ece", 580, 110, 70), dsaat(220, 380, d1, "#4F9AD8"), dsaat(580, 380, d2, "#E98FA0")]
    ikili(p(45, 5), p(20, 20), "V04")

def V05():  # sınıf temizliği: sol yalnız Ayşe çalışıyor, diğerleri oyunda · sağ herkes görevli
    a = ic() + [kisi("ayse_yan_egilmis", 200, 560, 340), cop(290, 540, 0, 1.2), cop(330, 545, 1, 1.2), kisi("kerem_on_duz", 520, 560, 340), esya("top_oyuncak", 610, 560, 60), kisi("yusuf_on_duz", 690, 560, 340)]
    b = ic() + [kisi("ayse_yan_egilmis", 150, 560, 340), cop_kutusu(290, 560, 110), kisi("kerem_yan_duz", 420, 560, 340), sulama_kabi(500, 560, 60), kisi("yusuf_yan_egilmis", 650, 560, 340, ayna=True)]
    ikili(a, b, "V05")

def V06():  # söz hakkı: sol üç balon da Kerem'de · sağ her çocukta bir balon
    k = [("ece", 150), ("kerem", 400), ("ayse", 650)]
    a = ic() + [kisi(f"{n}_on_duz", x, 560, 320) for n, x in k] + [balon(280 + i * 80, 30 + i * 70, 150, 60, 400, 240) for i in range(3)]
    b = ic() + [kisi(f"{n}_on_duz", x, 560, 320) for n, x in k] + [balon(x - 75, 90, 150, 60, x, 240) for _, x in k]
    ikili(a, b, "V06")

def V07():  # sınıf başkanı: sol öğretmen tek kişiyi gösteriyor · sağ çocuklar sandığa oy atıyor
    a = ic() + [kisi("ogrt_e_yan_gosteren" if "ogrt_e_yan_gosteren" in D else "ogrt_e_yan_duz", 170, 560, 460), kisi("kerem_on_duz", 420, 560, 320), kisi("ece_on_duz", 560, 560, 320), kisi("ali_on_duz", 700, 560, 320)]
    b = ic() + [masa(220, 560, 220, 170), oy_sandigi(220, 390, 110), kisi("kerem_yan_duz", 420, 560, 320, ayna=True), kisi("ece_yan_duz", 560, 560, 320, ayna=True), kisi("ali_yan_duz", 700, 560, 320, ayna=True), oy_pusulasi(370, 420, 35)]
    ikili(a, b, "V07")

def V08():  # terazi: sol eğik · sağ dengede
    t = lambda e: [rect0(0, 0, LW, LH, "#FFFFFF"), terazi_kod(400, 560, 560, e)]
    ikili(t(14), t(0), "V08")

def V09():  # veri: iki sütun grafiği yan yana; sol 6-1-0-1 · sağ 2-2-2-2 (yıldız dağılımı)
    def graf(n):
        o = [rect0(0, 0, LW, LH, "#FFFFFF"), line(90, 520, 760, 520, sw=4), line(90, 520, 90, 60, sw=4)]
        for k in range(1, 7): o.append(line(90, 520 - k * 70, 760, 520 - k * 70, sw=1, color="#C9D6DF"))
        for i, (ad, v) in enumerate(zip(["ece", "kerem", "ayse", "yusuf"], n)):
            x = 130 + i * 160; o.append(rect(x, 520 - v * 70, 110, v * 70, "#F2B544", sw=3) if v else ""); o.append(yuz_kirp(ad, x + 55, 565, 32))
        return o
    paneller([graf([6, 1, 0, 1]), graf([2, 2, 2, 2])], LW, LH, bant=40).kaydet(yol("V09"))

def V10():  # top paylaşımı: sol büyükler topu almış, küçükler bakıyor · sağ hep birlikte oyun
    a = bg() + [kisi("emre_yan_duz", 420, 560, 400), esya("futbol_topu", 530, 560, 60), kisi("ali_yan_duz", 650, 560, 400, ayna=True), kisi("can_on_duz", 110, 560, 290), kisi("ece_on_duz", 230, 560, 300), soru_daire(170, 200, 40)]
    b = bg() + [kisi("emre_yan_duz", 120, 560, 400), kisi("can_yan_duz", 260, 560, 290), esya("futbol_topu", 400, 560, 60), kisi("ece_yan_duz", 540, 560, 300, ayna=True), kisi("ali_yan_duz", 680, 560, 400, ayna=True)]
    ikili(a, b, "V10")

def V11():  # sınıflandırma: iki sepet (tik / çarpı) ve altı durum kartı (V01-V10 küçük simgeleri)
    s = Sahne(W, 1000); s.ekle(rect0(0, 0, W, 1000, "#FFFFFF"))
    for x, isaret in ((330, tik), (1270, carpi)):
        s.ekle(path(f"M{x-220},620 L{x+220},620 L{x+170},900 L{x-170},900 Z", "#E8D3B0", sw=4), isaret(x, 760, 110) if isaret is tik else carpi(x, 760, 110, P["kirmizi"]))
    sim = [lambda x, y: pasta(x, y, 60, [0.25] * 4, ["#F2B544", "#E98FA0", "#4F9AD8", "#5E9A4E"]), lambda x, y: pasta(x, y, 60, [0.6, 0.2, 0.12, 0.08], ["#F2B544", "#E98FA0", "#4F9AD8", "#5E9A4E"]),
           lambda x, y: terazi_kod(x, y + 55, 140, 0), lambda x, y: terazi_kod(x, y + 55, 140, 14), lambda x, y: oy_sandigi(x, y + 55, 100), lambda x, y: kupa(x, y + 55, 110)]
    for i, fn in enumerate(sim):
        x = 200 + i * 240; s.ekle(rect(x - 100, 120, 200, 220, "#F3F7FA", rx=16, sw=3), fn(x, 230))
    s.kaydet(yol("V11"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
