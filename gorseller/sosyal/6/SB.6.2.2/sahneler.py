"""SB.6.2.2 · Ülkemizin doğal ve beşerî çevre özellikleri arasındaki ilişki — görseller (yazısız)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.6.2.2_"
KD = ["Sakarya", "Düzce", "Zonguldak", "Bartın", "Kastamonu", "Sinop", "Samsun", "Ordu", "Giresun", "Trabzon", "Rize", "Artvin"]
AK = ["İzmir", "Aydın", "Muğla", "Antalya", "Mersin", "Adana", "Osmaniye", "Hatay", "Manisa"]
GC = ["İstanbul", "Tekirdağ", "Kırklareli", "Edirne", "Çanakkale", "Balıkesir", "Bursa", "Yalova", "Kocaeli", "Bilecik"]
IK = {"kd": "#6FB07A", "ak": "#F2A65A", "gc": "#C9B6E4", "ks": "#F1E6CC"}
def iklim(il): return IK["kd"] if il in KD else IK["ak"] if il in AK else IK["gc"] if il in GC else IK["ks"]
YUKSEK = ["Erzurum", "Kars", "Ardahan", "Ağrı", "Van", "Hakkari", "Bitlis", "Muş", "Bingöl", "Erzincan", "Bayburt", "Gümüşhane", "Tunceli", "Iğdır", "Şırnak", "Sivas"]
ORTA = ["Konya", "Ankara", "Kayseri", "Niğde", "Nevşehir", "Aksaray", "Kırşehir", "Yozgat", "Çankırı", "Çorum", "Eskişehir", "Afyon", "Kütahya", "Uşak", "Isparta", "Burdur",
        "Karaman", "Kırıkkale", "Malatya", "Elazığ", "Tokat", "Amasya", "Bolu", "Karabük", "Kahramanmaraş", "Adıyaman", "Diyarbakır", "Siirt", "Batman", "Denizli", "Artvin", "Rize", "Trabzon", "Giresun", "Kastamonu", "Hatay"]
def yukselti(il): return "#B5835A" if il in YUKSEK else "#E8C872" if il in ORTA else "#9CCB86"
YOGUN = ["İstanbul", "Kocaeli", "İzmir", "Bursa", "Yalova", "Gaziantep", "Sakarya", "Adana", "Trabzon", "Rize", "Tekirdağ", "Ankara", "Hatay", "Antalya", "Mersin", "Düzce", "Zonguldak", "Manisa", "Ordu", "Malatya", "Kilis", "Batman", "Şanlıurfa", "Diyarbakır"]
SEYREK = ["Tunceli", "Ardahan", "Erzincan", "Sivas", "Kars", "Karaman", "Kastamonu", "Gümüşhane", "Bayburt", "Erzurum", "Çankırı", "Yozgat", "Sinop", "Kırşehir", "Hakkari", "Bingöl", "Muş", "Bitlis", "Artvin", "Burdur", "Konya", "Aksaray", "Niğde", "Eskişehir", "Kayseri", "Bilecik"]
def nufus(il): return "#C0504D" if il in YOGUN else "#FBE3C2" if il in SEYREK else "#EE9B6B"

def lejant(s, x, y, renkler, w=110, h=56, ara=330):
    for i, r in enumerate(renkler):
        s.ekle(rect(x + i * ara, y, w, h, r, rx=8, sw=3)); s.etiket_bandi(x + i * ara + w + 10, y, ara - w - 25, h)

def V01():  # İklim tipleri haritası (4 renk) + lejant
    s = Sahne(1600, 1000); I = iller()
    pr = turkiye(s, 20, 20, 1560, 820, renkler={il: iklim(il) for il in I})
    for lo, la in [(39.5, 40.85), (31.0, 36.9), (28.0, 40.2), (36.0, 39.2)]:
        X, Y = pr(lo, la); s.ekle(isaret(X, Y, 22))
    lejant(s, 60, 880, [IK["kd"], IK["ak"], IK["gc"], IK["ks"]], ara=380); s.ekle(pusula_gulu(1510, 100, 45)); kaydet(s, OUT, K + "V01")

def V02():  # Yükselti basamakları (3 renk) + lejant
    s = Sahne(1600, 1000); I = iller()
    pr = turkiye(s, 20, 20, 1560, 820, renkler={il: yukselti(il) for il in I})
    lejant(s, 160, 880, ["#9CCB86", "#E8C872", "#B5835A"], ara=450); s.ekle(pusula_gulu(1510, 100, 45)); kaydet(s, OUT, K + "V02")

def V03():  # Nüfus yoğunluğu (3 sınıf, il bazında yaklaşık) + 4 işaret
    s = Sahne(1600, 1000); I = iller()
    pr = turkiye(s, 20, 20, 1560, 820, renkler={il: nufus(il) for il in I})
    for il in ("İstanbul", "Tunceli", "Konya", "Gaziantep"):
        X, Y = pr(*merkez(I[il])); s.ekle(isaret(X, Y, 22))
    lejant(s, 160, 880, ["#C0504D", "#EE9B6B", "#FBE3C2"], ara=450); s.ekle(pusula_gulu(1510, 100, 45)); kaydet(s, OUT, K + "V03")

def V04():  # 2x2: dağlık alan-seyrek köy; ova-tarım; kıyı-liman; sanayi şehri
    s = Sahne(1600, 1260)
    izgara4(s, [("ap_dag", [k("koy_evi", 250, 470, 120), k("koyun", 520, 480, 80), k("koyun", 610, 490, 70, True)]),
                ("ap_tarla", [k("traktor", 520, 470, 180), k("bugday_tarla", 200, 500, 160)]),
                ("ap_sahil", [k("gemi", 420, 385, 170)]),
                ("ap_sehir", [k("fabrika", 560, 500, 280), k("apartman", 180, 500, 300)])])
    kaydet(s, OUT, K + "V04")

def kart(s, x, y, w, h, ad, ih, arka="#FFFFFF"):
    ih = min(ih, (w - 50) / oran(ad))
    s.ekle(rect(x, y, w, h, arka, rx=18, sw=3), parca(ad, x + w / 2, y + h - 30, yukseklik=ih), circle(x + 40, y + 40, 24, P["beyaz"], sw=3))

def V05():  # Üç konut kartı (ahşap, kerpiç köy evi, taş ev) + Türkiye haritasında 3 işaret
    s = Sahne(1600, 1150); I = iller()
    for i, (ad, ih) in enumerate([("ahsap_ev", 300), ("koy_evi", 260), ("selanik_ev", 320)]):
        kart(s, 40 + i * 520, 20, 480, 400, ad, ih, "#EEF5FA"); s.etiket_bandi(40 + i * 520, 430, 480, 60)
    pr = turkiye(s, 140, 520, 1320, 600)
    for lo, la in [(40.2, 40.9), (38.5, 38.7), (27.5, 41.4)]:
        X, Y = pr(lo, la); s.ekle(isaret(X, Y, 24, P["sari"]))
    kaydet(s, OUT, K + "V05")

def V06():  # Yıllık yağış: Rize 2300, Antalya 1100, Konya 320 mm + harita
    s = Sahne(1600, 900); I = iller()
    pr = turkiye(s, 20, 40, 760, 420, cevre=False)
    for il, r in (("Rize", P["yesil"]), ("Antalya", P["turuncu"]), ("Konya", P["sari"])):
        X, Y = pr(*merkez(I[il])); s.ekle(circle(X, Y, 18, r, sw=3))
    x0, y0, w, h = 960, 60, 580, 640
    for t in range(0, 2501, 500):
        Y = y0 + h - h * t / 2500; s.ekle(f'<path d="M{x0},{f(Y)} L{x0+w},{f(Y)}" stroke="#DDDDDD" stroke-width="2"/>'); s.etiket_bandi(x0 - 120, Y - 20, 105, 40)
    s.ekle(line(x0, y0 + h, x0 + w, y0 + h, sw=4), line(x0, y0, x0, y0 + h, sw=4))
    for i, (v, r) in enumerate(((2300, P["yesil"]), (1100, P["turuncu"]), (320, P["sari"]))):
        bx = x0 + 50 + i * 180; bh = h * v / 2500
        s.ekle(rect(bx, y0 + h - bh, 120, bh, r, sw=3), parca("yagmur_bulutu", bx + 60, y0 + h + 110, yukseklik=70) if False else "")
        s.etiket_bandi(bx - 20, y0 + h + 20, 160, 55)
    s.etiket_bandi(20, 480, 760, 70); s.etiket_bandi(20, 570, 760, 300)
    kaydet(s, OUT, K + "V06")

def V07():  # Doğal koşul → ekonomik faaliyet şeması; son satır sağı boş
    s = Sahne(1600, 1200); satir = [("dag", "koyun"), ("ova", "traktor"), ("kiyi", "gemi"), ("orman", None)]
    for i, (a, b) in enumerate(satir):
        y = 40 + i * 290
        s.ekle(kutu_ikon(200, y, 420, 240, a, "#E3F1DA"), ok(660, y + 120, 920, y + 120, P["koyu_gri"], 7, 28))
        s.ekle(kutu_ikon(960, y, 420, 240, b, "#FCE8CF") if b else bos_kutu(960, y, 420, 240))
        s.ekle(circle(120, y + 120, 34, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V07")

def V08():  # Yamaçta heyelan, evler (doğal afet - yerleşme ilişkisi)
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_koy", [("heyelan", 520, 560), ("ahsap_ev", 1100, 300), ("ahsap_ev", 1380, 260, True), ("yagmur_bulutu", 600, 200, False, 230)], y=860, bant=False)
    s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V08")

def V09():  # Doğal / beşerî unsur sınıflama: 8 numaralı kart + 2 boş kutu
    s = Sahne(1600, 1200); ogeler = ["dag", "fabrika", "akarsu", "tren", "orman", "apartman", "bulut", "cami_dis"]
    for i, ad in enumerate(ogeler):
        x = 30 + (i % 4) * 390; y = 30 + (i // 4) * 370
        kart(s, x, y, 360, 340, ad, 230)
    s.ekle(renkli_kutu(80, 820, 680, 340, "#E3F1DA"), renkli_kutu(840, 820, 680, 340, "#FCE8CF"))
    s.etiket_bandi(100, 830, 640, 60); s.etiket_bandi(860, 830, 640, 60); kaydet(s, OUT, K + "V09")

def baraj(x, y, w, h):
    return (f'<polygon points="{f(x)},{f(y)} {f(x+w*0.35)},{f(y)} {f(x+w)},{f(y+h)} {f(x-w*0.1)},{f(y+h)}" fill="#BDBDB5" {kontur(3)}/>'
            + "".join(line(x + i * w * 0.15, y + 8, x + i * w * 0.15 + 30, y + h - 8, sw=2, color="#8F8F88") for i in range(1, 5)))
def direk(x, y, h):
    return (f'<path d="M{f(x-25)},{f(y)} L{f(x)},{f(y-h)} L{f(x+25)},{f(y)} M{f(x-35)},{f(y-h*0.8)} L{f(x+35)},{f(y-h*0.8)} M{f(x-30)},{f(y-h*0.6)} L{f(x+30)},{f(y-h*0.6)}" stroke="{P["koyu_gri"]}" stroke-width="5" fill="none"/>')

def V10():  # Önce: vadide akarsu; sonra: baraj gölü, baraj, enerji hattı, sulanan tarla
    s = Sahne(1600, 700)
    once = [f'<path d="M320,330 C380,400 300,450 420,520" stroke="#4A8CC4" stroke-width="40" fill="none" stroke-linecap="round"/>']
    sonra = [f'<path d="M80,300 Q200,250 380,300 L400,380 Q250,420 80,380 Z" fill="#6FA8D6" {kontur(3)}/>', baraj(390, 300, 120, 220),
             f'<path d="M500,510 C540,520 580,515 640,520" stroke="#4A8CC4" stroke-width="22" fill="none"/>',
             direk(620, 470, 170), direk(720, 480, 150), f'<path d="M585,330 Q670,360 755,350" stroke="{P["koyu_gri"]}" stroke-width="2" fill="none"/>']
    panel(s, 20, 20, 770, 520, once, arka="ap_dag"); panel(s, 810, 20, 770, 520, sonra, arka="ap_dag")
    s.ekle(circle(65, 65, 28, P["beyaz"], sw=3), circle(855, 65, 28, P["beyaz"], sw=3))
    s.etiket_bandi(20, 560, 770, 120); s.etiket_bandi(810, 560, 770, 120); kaydet(s, OUT, K + "V10")

def V11():  # Kentte yaşayanların oranı: 1950 %25, 2000 %65, 2023 %93 (çubuk) + köy/şehir ikonları
    s = Sahne(1600, 900); x0, y0, w, h = 220, 60, 1000, 640
    for t in range(0, 101, 20):
        Y = y0 + h - h * t / 100; s.ekle(f'<path d="M{x0},{f(Y)} L{x0+w},{f(Y)}" stroke="#DDDDDD" stroke-width="2"/>'); s.etiket_bandi(x0 - 120, Y - 20, 105, 40)
    s.ekle(line(x0, y0 + h, x0 + w, y0 + h, sw=4), line(x0, y0, x0, y0 + h, sw=4))
    for i, v in enumerate((25, 65, 93)):
        bx = x0 + 100 + i * 300; bh = h * v / 100
        s.ekle(rect(bx, y0 + h - h, 180, h - bh, "#E3F1DA", sw=3), rect(bx, y0 + h - bh, 180, bh, "#E07A3F", sw=3))
        s.etiket_bandi(bx - 10, y0 + h + 20, 200, 55)
    s.ekle(rect(1290, 160, 70, 60, "#E07A3F", rx=8, sw=3), parca("apartman", 1460, 240, yukseklik=150),
           rect(1290, 420, 70, 60, "#E3F1DA", rx=8, sw=3), parca("koy_evi", 1460, 500, yukseklik=120))
    kaydet(s, OUT, K + "V11")

def V12():  # Yayla: dağ eteğinde çadır, koyunlar, çiftçi (hayvancılık-iklim ilişkisi)
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_dag", [("kamp_cadiri", 360, 260), ("ciftci_yan_duz", 650, 420), ("koyun", 900, 150), ("koyun", 1080, 140, True), ("koyun", 1240, 150), ("inek", 1430, 200, True)], y=860)
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for fn in (V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12):
        try: fn()
        except Exception as e: import traceback; traceback.print_exc(); print("HATA", fn.__name__, e)
