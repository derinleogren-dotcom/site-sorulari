"""SB.7.1.1 · Gruplarda ve sosyal hayatta etkili iletişimin önemi — görseller (yazısız)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from sos_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.7.1.1_"

def telefon_ekran(x, y, w, h, balonlar):
    o = rect(x, y, w, h, P["kontur"], rx=w * 0.12, sw=3) + rect(x + 14, y + 40, w - 28, h - 80, "#F4F7FA", sw=0)
    yy = y + 70
    for sag, bh in balonlar:
        bw = (w - 28) * 0.62; bx = x + w - 30 - bw if sag else x + 30
        o += rect(bx, yy, bw, bh, "#BFE3C0" if sag else P["beyaz"], rx=14, sw=2.5); yy += bh + 22
    return o

def V01():  # İki panel: aktif dinleme (yüz yüze) / telefona bakan dinleyici
    s = Sahne(1600, 700)
    panel(s, 20, 20, 770, 520, [k("zeynep_yan_duz", 260, 500, 400), k("ali_yan_duz", 520, 500, 400, True)], arka="ap_okul_bahce")
    panel(s, 810, 20, 770, 520, [k("zeynep_yan_duz", 260, 500, 400), k("ali_yan_egilmis", 520, 500, 380), k("akilli_telefon", 600, 330, 70)], arka="ap_okul_bahce")
    s.ekle(circle(65, 65, 28, P["beyaz"], sw=3), circle(855, 65, 28, P["beyaz"], sw=3))
    s.etiket_bandi(20, 560, 770, 120); s.etiket_bandi(810, 560, 770, 120); kaydet(s, OUT, K + "V01")

def V02():  # İletişim süreci: gönderici → mesaj → kanal → alıcı, geri bildirim oku
    s = Sahne(1600, 800)
    s.ekle(k("emre_on_gosteren", 200, 560, 420), balon(360, 120, 260, 150, 300, 330), ok(640, 300, 760, 300, P["koyu_gri"], 7, 26),
           circle(860, 300, 100, "#DCEBF7", sw=3), k("akilli_telefon", 860, 300 + 60, 120), ok(970, 300, 1090, 300, P["koyu_gri"], 7, 26),
           k("defne_on_duz", 1300, 560, 420),
           f'<path d="M1300,600 Q800,780 200,600" stroke="{P["turuncu"]}" stroke-width="7" fill="none" stroke-dasharray="18 10"/>',
           ok(260, 625, 200, 600, P["turuncu"], 7, 26))
    for x in (200, 490, 860, 1300): s.etiket_bandi(x - 120, 20, 240, 60)
    s.etiket_bandi(600, 720, 400, 60); kaydet(s, OUT, K + "V02")

def V03():  # İletişim araçları kartları
    s = Sahne(1600, 1150)
    ic = [lambda x, y: k("mektup", x, y + 90, 170), lambda x, y: k("akilli_telefon", x, y + 120, 240), lambda x, y: k("radyo", x, y + 90, 170),
          lambda x, y: k("gazete", x, y + 110, 220), lambda x, y: tv(x - 150, y - 110, 300, 190, k("davul_zurna", x, y + 60, 130)), lambda x, y: k("telgraf", x, y + 100, 200)]
    for i, fn in enumerate(ic):
        x = 30 + (i % 3) * 520; y = 30 + (i // 3) * 560
        s.ekle(rect(x, y, 500, 460, P["beyaz"], rx=18, sw=3), fn(x + 250, y + 220), circle(x + 40, y + 40, 24, P["beyaz"], sw=3))
        s.etiket_bandi(x, y + 470, 500, 60)
    kaydet(s, OUT, K + "V03")

def V04():  # Grup çalışması: 4 öğrenci masada, 4 boş balon
    s = Sahne(1600, 900)
    ek = [rect(380, 600, 840, 26, P["ahsap"], rx=6, sw=3), rect(410, 626, 24, 260, P["kahve"], sw=2), rect(1166, 626, 24, 260, P["kahve"], sw=2), k("pano_bos", 800, 600, 120)]
    dizi_sahne(s, "ap_sinif", [("ali_yan_oturan", 300, 400), ("zeynep_yan_oturan", 560, 390), ("emre_yan_oturan", 1040, 400, True), ("elif_yan_oturan", 1300, 390, True)], y=880, ek=[])
    s.ekle(*ek)
    for x, kx in ((40, 300), (430, 560), (840, 1040), (1230, 1300)): s.ekle(balon(x, 40, 340, 170, kx, 440))
    kaydet(s, OUT, K + "V04")

def V05():  # Beden dili kartları: 4 duruş
    s = Sahne(1600, 900)
    for i, ad in enumerate(["can_on_duz", "defne_arka", "emre_on_gosteren", "zeynep_yan_yukari"]):
        x = 30 + i * 392
        s.ekle(rect(x, 30, 370, 700, "#F3F7FA", rx=18, sw=3), k(ad, x + 185, 700, 600), circle(x + 40, 70, 24, P["beyaz"], sw=3))
        s.etiket_bandi(x, 750, 370, 120)
    kaydet(s, OUT, K + "V05")

def V06():  # Sınıf anketi: iletişimde en sık yaşanan sorun (5 sütun, renkli, numaralı): 11, 9, 8, 6, 4
    s = Sahne(1600, 1000); x0, y0, w, h = 200, 60, 1300, 660; deg = [11, 9, 8, 6, 4]
    renk = ["#E07A3F", "#F7C948", "#9CC3E6", "#B9D99B", "#C9B6E4"]
    for t in range(0, 13, 2):
        Y = y0 + h - h * t / 12; s.ekle(f'<path d="M{x0},{f(Y)} L{x0+w},{f(Y)}" stroke="#DDDDDD" stroke-width="2"/>'); s.etiket_bandi(x0 - 120, Y - 20, 100, 40)
    s.ekle(line(x0, y0 + h, x0 + w, y0 + h, sw=4), line(x0, y0, x0, y0 + h, sw=4))
    for i, v in enumerate(deg):
        bx = x0 + 70 + i * 250; bh = h * v / 12
        s.ekle(rect(bx, y0 + h - bh, 140, bh, renk[i], sw=3), circle(bx + 70, y0 + h + 50, 28, P["beyaz"], sw=3))
        s.etiket_bandi(bx - 40, y0 + h + 90, 220, 120)
    kaydet(s, OUT, K + "V06")

def V07():  # Gürültülü sokakta konuşmaya çalışan iki çocuk: iş makinesi/kamyon ve gürültü dalgaları
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_sokak", [("kamyon", 420, 330), ("ali_yan_duz", 1050, 420), ("can_yan_duz", 1300, 420, True)], y=870)
    s.ekle(gurultu(640, 600, 1.6), gurultu(700, 400, 1.2), balon(1000, 60, 360, 170, 1180, 470))
    kaydet(s, OUT, K + "V07")

def V08():  # İki panel: sakin konuşma / suçlayan konuşma (işaret eden), balonlar boş
    s = Sahne(1600, 760)
    panel(s, 20, 20, 770, 560, [k("elif_yan_duz", 250, 540, 380), k("zeynep_yan_duz", 520, 540, 380, True), balon(60, 30, 330, 120, 250, 160)], arka="ap_sinif")
    panel(s, 810, 20, 770, 560, [k("emre_on_gosteren", 230, 540, 400), k("can_yan_duz", 530, 540, 380, True), balon(40, 30, 330, 120, 220, 150)], arka="ap_sinif")
    s.ekle(circle(65, 535, 28, P["beyaz"], sw=3), circle(855, 535, 28, P["beyaz"], sw=3))
    s.etiket_bandi(20, 600, 770, 140); s.etiket_bandi(810, 600, 770, 140); kaydet(s, OUT, K + "V08")

def V09():  # Kulüp toplantısı: öğretmen, söz almak için el kaldıran öğrenciler, başlarının üstünde boş numara
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_sinif", [("ogrt_k_yan_gosteren", 250, 560), ("ali_yan_yukari", 650, 430, True), ("defne_yan_duz", 900, 420, True), ("emre_yan_yukari", 1150, 440, True), ("elif_yan_yukari", 1400, 420, True)], y=880)
    for x in (650, 900, 1150, 1400): s.ekle(circle(x, 380, 30, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V09")

def V10():  # Anlaşmazlık çözüm adımları: kum saati (sakinleş) → boş balon (dinle/anlat) → ampul (çözüm) → tik (uzlaş)
    s = Sahne(1600, 600)
    for i in range(4):
        x = 40 + i * 395; d = ["#FFF2C6", "#E3F1DA", "#DCEBF7", "#FCE8CF"][i]
        if i == 0: s.ekle(kutu_ikon(x, 80, 330, 300, "kum_saati", d))
        elif i == 1: s.ekle(rect(x, 80, 330, 300, d, rx=20, sw=3), balon(x + 70, 140, 190, 120, x + 120, 320))
        elif i == 2: s.ekle(kutu_ikon(x, 80, 330, 300, "ampul", d))
        else: s.ekle(rect(x, 80, 330, 300, d, rx=20, sw=3), tik(x + 165, 230, 1.3))
        if i < 3: s.ekle(ok(x + 335, 230, x + 390, 230, P["koyu_gri"], 6, 20))
        s.etiket_bandi(x, 400, 330, 110)
    kaydet(s, OUT, K + "V10")

def V11():  # Sosyal medya mesajlaşması: telefon ekranında boş mesaj balonları
    s = Sahne(1600, 1000)
    s.ekle(rect(0, 0, 1600, 1000, "#EEF5FA", sw=0), telefon_ekran(560, 40, 480, 900, [(False, 110), (True, 90), (False, 140), (True, 110), (False, 90)]))
    for i, y in enumerate((110, 222, 334 + 30, 516 + 30, 648 + 30)): s.ekle(circle(1100 if i % 2 else 500, y + 40, 26, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V11")

def V12():  # Aile sofrasında konuşma: anne, baba, Ali, Elif; iki boş balon
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_salon", [("baba_yan_oturan", 330, 470), ("ali_yan_oturan", 560, 400), ("anne_yan_oturan", 1050, 460, True), ("elif_yan_oturan", 1280, 390, True)], y=880,
               ek=[])
    s.ekle(rect(430, 600, 740, 34, "#B98E5A", rx=6, sw=3), rect(460, 634, 26, 246, "#8C6239", sw=2), rect(1114, 634, 26, 246, "#8C6239", sw=2))
    s.ekle(k("yemek_sofrasi", 800, 606, 110), balon(120, 40, 360, 160, 330, 400), balon(1120, 40, 360, 160, 1280, 470))
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for fn in (V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12):
        try: fn()
        except Exception as e: import traceback; traceback.print_exc(); print("HATA", fn.__name__, e)
