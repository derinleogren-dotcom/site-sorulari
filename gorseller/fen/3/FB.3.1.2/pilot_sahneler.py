"""FB.3.1.2 pilot-tarzı görseller (19.12.2026) — kütüphane parçaları + kodla yazılan etiket, tablo, balon, günlük.
Çalıştır:  python3 -I pilot_sahneler.py [P01 P02 ...]   Çıktı: bu klasöre FB.3.1.2_Pxx.png (+ .svg)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fen3_ortak import *
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "FB.3.1.2"
def K(s, p): kaydet(s, OUT, f"{KOD}_{p}")

def panel(s, x, y, w, h, harf, alt_yazi, bg=None, op=0.55):
    if bg: arka(s, bg, w, h, x, y); solgun(s, x, y, w, h, op)
    else: s.ekle(rect(x, y, w, h, "#F6F9FC", rx=16, sw=0))
    if alt_yazi: s.ekle(rect(x, y + h - 90, w, 90, "#FFFFFF", sw=0, extra='opacity="0.92"'), yazi(x + w / 2, y + h - 30, alt_yazi, 46, kalin=True, renk="#24324A"))
    s.ekle(cerceve(x, y, w, h), circle(x + 50, y + 50, 36, "#F7C948", sw=3), yazi(x + 50, y + 67, harf, 48, kalin=True))

def P01():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.6)
    s.ekle(masa(60, 640, 760, ayak=360), pr("mikroskop", 470, 642, h=300))
    s.ekle(ellipse(650, 630, 70, 12, "#DDEFF7", sw=2), f'<ellipse cx="650" cy="612" rx="55" ry="22" fill="#6BAA5A" stroke="#3A3A3A" stroke-width="3"/>')
    s.ekle(kisi("bilimci_yan_oturan", 240, 1000, 560))
    d, _ = defter(880, 60, 690, ["1. gün: 2 leke", "2. gün: 3 leke", "3. gün: 5 leke", "4. gün: 8 leke"], boy=48, baslik="Yaprak İnceleme")
    s.ekle(d); K(s, "P01")

def P02():
    W, H = 1600, 1100; s = Sahne(W, H)
    kim = [("Kerem", "kerem_yan_duz", ["Deneyi üç kez", "tekrarladım."], "#EAF2FB"), ("Ayşe", "ayse_yan_duz", ["Gördüğümü hemen", "deftere yazdım."], "#FDF3E4"),
           ("Yusuf", "yusuf_yan_duz", ["Sonucumu sınıfa", "anlattım."], "#EAF6F1"), ("Ece", "ece_yan_duz", ["“Neden?” diye", "çok soru sorarım."], "#F8EAF1")]
    for i, (ad, poz, sat, renk) in enumerate(kim):
        x = 20 + (i % 2) * 790; y = 20 + (i // 2) * 540
        s.ekle(rect(x, y, 770, 520, renk, rx=16, sw=3))
        s.ekle(kisi(poz, x + 130, y + 505, 420))
        s.ekle(balon(x + 250, y + 30, 500, sat, x + 205, y + 190, ad=ad))
        if i == 0: s.ekle(pr("beherglas", x + 470, y + 500, h=150), pr("beherglas", x + 600, y + 500, h=150), pr("beherglas", x + 720, y + 500, h=150) if False else "")
        if i == 1: s.ekle(defter(x + 400, y + 330, 300, [], boy=44, baslik="Defter")[0])
        if i == 2: s.ekle(rect(x + 330, y + 300, 380, 200, "#2F5D50", rx=8, sw=4), rect(x + 340, y + 310, 360, 180, "#3B7262", sw=0), yazi(x + 520, y + 420, "Sonuç", 48, kalin=True, renk="#FFFFFF"))
        if i == 3: s.ekle(pr("kelebek_mavi", x + 450, y + 440, h=120), pr("buyutec", x + 640, y + 500, h=160))
    K(s, "P02")

def P03():
    W, H = 1600, 1000; s = Sahne(W, H); arka(s, "ap_uzay", W, H)
    s.ekle(pr("uzay_istasyonu", 380, 520, w=700), kisi("astronot_yan_gosteren", 330, 960, 420))
    s.ekle(rect(700, 360, 870, 420, "#FFFFFF", rx=18, sw=4), rect(700, 360, 870, 90, "#2F6DB3", rx=18, sw=4), yazi(1135, 422, "Görev Listesi", 50, kalin=True, renk="#FFFFFF"))
    for i, t in enumerate(["1. Bitkileri sula, boyunu ölç.", "2. Dünya'nın fotoğrafını çek.", "3. Sonuçları Dünya'ya gönder."]):
        s.ekle(yazi(730, 530 + i * 85, t, 46, "start"))
    K(s, "P03")

def dergi(x, y):
    return rect(x - 110, y - 290, 220, 290, "#FFFFFF", rx=6, sw=3) + rect(x - 110, y - 290, 220, 80, "#D9574F", rx=6, sw=3) + yazi(x, y - 235, "Bilim", 46, kalin=True, renk="#FFFFFF") + pr("saksi_bitki", x, y - 30, h=150)

def P04():
    W, H = 1600, 1100; s = Sahne(W, H); pw, ph = 770, 530
    pos = [(20, 20), (810, 20), (20, 550), (810, 550)]
    x, y = pos[0]; panel(s, x, y, pw, ph, "A", "Sonuçları deftere yazdı.", "ap_lab", 0.65)
    s.ekle(kisi("bilimci_yan_oturan", x + 220, y + ph - 90, 360), rect(x + 340, y + 300, 380, 18, "#E3C79B", sw=3), defter(x + 400, y + 190, 260, [], boy=44, baslik="Not")[0])
    x, y = pos[1]; panel(s, x, y, pw, ph, "B", "Bitkiler müziği sever mi?", "ap_lab", 0.65)
    s.ekle(kisi("bilimci_yan_duz", x + 200, y + ph - 90, 380), rect(x + 380, y + 330, 340, 18, "#E3C79B", sw=3), pr("saksi_bitki", x + 550, y + 332, h=190))
    x, y = pos[2]; panel(s, x, y, pw, ph, "C", "Sonucu dergide paylaştı.", "ap_salon", 0.6)
    s.ekle(kisi("bilimci_yan_gosteren", x + 190, y + ph - 90, 380), dergi(x + 520, y + 400))
    x, y = pos[3]; panel(s, x, y, pw, ph, "D", "İki bitkiyle deney kurdu.", "ap_lab", 0.65)
    s.ekle(kisi("bilimci_yan_duz", x + 170, y + ph - 90, 380), rect(x + 300, y + 340, 440, 18, "#E3C79B", sw=3), pr("ikiz_bitki", x + 430, y + 342, h=200), pr("radyo", x + 650, y + 342, h=110))
    K(s, "P04")

def P05():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.65)
    s.ekle(masa(40, 620, 860, ayak=400))
    s.ekle(pr("saksi_bitki", 200, 622, h=260), pr("cetvel", 330, 622, w=300 * 0 + 60) if False else "")
    s.ekle(f'<g transform="rotate(-90 330 622)">' + rect(330, 600, 300, 50, "#F6C35A", rx=6, sw=3) + "".join(line(330 + k * 25, 600, 330 + k * 25, 620 if k % 2 else 630, sw=2) for k in range(1, 12)) + "</g>")
    s.ekle(pr("termometre", 520, 622, h=280), pr("kronometre", 720, 622, h=180))
    d, _ = defter(940, 60, 630, ["Sıcaklık: 24 °C", "Bitkinin boyu: 12 cm", "Süre: 10 dakika"], boy=48, baslik="Ölçümlerim")
    s.ekle(d, kisi("kerem_yan_duz", 1250, 990, 480, ayna=True))
    K(s, "P05")

def P06():
    W, H = 1600, 1050; s = Sahne(W, H)
    s.ekle(rect(0, 0, W, H, "#1E2A4A", sw=0))
    for (x, y) in [(80, 60), (300, 140), (520, 50), (700, 180), (160, 300), (430, 260), (1500, 900), (620, 380)]: s.ekle(circle(x, y, 5, "#FFF6C8", sw=0))
    s.ekle(rect(0, 880, 760, 170, "#5B6B7F", sw=3), pr("teleskop", 470, 885, h=380, ayna=False), kisi("yusuf_yan_yukari", 200, 1045, 520))
    s.ekle(rect(770, 40, 800, 960, "#FFFDF2", rx=18, sw=4), yazi(1170, 120, "Ay Gözlem Günlüğüm", 50, kalin=True, renk="#34507A"))
    for i, (ad, et) in enumerate([("ay_hilal_ilk", "3. gece"), ("ay_ilk_dordun", "7. gece"), ("ay_siskin_ilk", "11. gece"), ("ay_dolunay", "15. gece")]):
        cx = 970 + (i % 2) * 400; cy = 200 + (i // 2) * 400
        s.ekle(rect(cx - 170, cy, 340, 370, "#1E2A4A", rx=12, sw=3), pr(ad, cx, cy + 270, h=230), yazi(cx, cy + 340, et, 46, kalin=True, renk="#FFFFFF"))
    K(s, "P06")

def kopru(x, y, katli, n):
    """iki kitap yığını arasında kâğıt köprü ve üstünde n bozuk para."""
    o = pr("kitap_yigini", x - 230, y, h=170) + pr("kitap_yigini", x + 230, y, h=170)
    ust = y - 150
    if katli:
        d = f"M{x-150},{ust}" + "".join(f" L{x-150+k*25},{ust+(22 if k%2 else 0)}" for k in range(1, 13))
        o += path(d, "none", sw=5) + rect(x - 150, ust - 4, 300, 6, "#FFFFFF", sw=2)
        for k in range(n):
            o += ellipse(x - 110 + (k % 6) * 44, ust - 12 - (k // 6) * 18, 22, 9, "#E9B949", sw=2)
    else:
        o += path(f"M{x-150},{ust} Q{x},{ust+120} {x+150},{ust}", "none", sw=6, extra='style="stroke:#9AA3AD"')
        for k in range(n): o += ellipse(x - 20 + k * 40, ust + 58, 22, 9, "#E9B949", sw=2)
    return o

def P07():
    W, H = 1600, 1000; s = Sahne(W, H)
    for k, (x0, bas, katli, n, sonuc, renk) in enumerate([(20, "1. deneme: düz kâğıt", False, 2, "2 para taşıdı, çöktü.", "#F2F8FC"), (810, "2. deneme: katlı kâğıt", True, 12, "12 para taşıdı.", "#FDF6EA")]):
        s.ekle(rect(x0, 20, 770, 960, renk, rx=16, sw=0), cerceve(x0, 20, 770, 960))
        s.ekle(etiket(x0 + 385, 90, bas, 46, dolgu="#FFF3C4"))
        s.ekle(rect(x0 + 40, 560, 690, 24, "#E3C79B", sw=3), kopru(x0 + 385, 562, katli, n))
        s.ekle(etiket(x0 + 385, 660, sonuc, 48, dolgu="#FFFFFF"))
    s.ekle(kisi("kerem_yan_duz", 400, 975, 250), kisi("kerem_on_mutlu", 1190, 975, 250))
    K(s, "P07")

def P08():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_lab", W, H, 0.6)
    s.ekle(masa(560, 760, 480, ayak=240), pr("saksi_bitki", 700, 762, h=200), pr("saksi_bitki", 900, 762, h=200))
    s.ekle(kisi("bilimci_yan_gosteren", 330, 995, 640), kisi("doktor_yan_gosteren", 1290, 995, 640, ayna=True))
    s.ekle(balon(40, 40, 650, ["Bitkiler ışıkta", "daha hızlı büyür."], 320, 330, ad="Selim Bey"))
    s.ekle(balon(910, 40, 650, ["Bence ışık büyümeyi", "etkilemez."], 1270, 330, ad="Deniz Hanım"))
    K(s, "P08")

def P09():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.7)
    s.ekle(rect(30, 30, 1290, 940, "#FFFFFF", rx=18, sw=4), yazi(675, 110, "En Sevdiğimiz Bilim Aracı", 52, kalin=True, renk="#2F6DB3"))
    veri = [("Mikroskop", "mikroskop", 5), ("Teleskop", "teleskop", 4), ("Büyüteç", "buyutec", 6), ("Roket", "roket", 3)]
    for i, (ad, p, n) in enumerate(veri):
        y = 250 + i * 150
        s.ekle(line(60, y + 70, 1300, y + 70, sw=2, color="#D5DAE0"), yazi(70, y + 20, ad, 46, "start", True))
        for k in range(n): s.ekle(pr(p, 470 + k * 135, y + 62, h=118))
    s.ekle(rect(60, 840, 700, 110, "#FFF3C4", rx=14, sw=3), yazi(410, 912, "Her resim 1 öğrenci", 46, kalin=True))
    s.ekle(kisi("ayse_on_gosteren", 1460, 990, 560))
    K(s, "P09")

def P10():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_tarla", W, H, 0.45)
    s.ekle(kisi("bilimci_yan_gosteren", 220, 990, 600), kisi("ciftci_yan_duz", 640, 990, 600, ayna=True))
    d, _ = defter(860, 50, 710, ["A tarlası: her hafta sulanıyor", ("Başak boyu: 90 cm", "#15936B"), "B tarlası: hiç sulanmıyor", ("Başak boyu: 60 cm", "#C0392B")], boy=44, baslik="Tarla Notlarım")
    s.ekle(d); K(s, "P10")

def P11():
    W, H = 1600, 1100; s = Sahne(W, H); pw, ph = 770, 530
    pos = [(20, 20), (810, 20), (20, 550), (810, 550)]
    x, y = pos[0]; panel(s, x, y, pw, ph, "1", "Laboratuvar", "ap_lab", 0.5)
    s.ekle(kisi("bilimci_yan_oturan", x + 230, y + ph - 90, 330), rect(x + 360, y + 300, 330, 18, "#E3C79B", sw=3), pr("mikroskop", x + 520, y + 302, h=200))
    x, y = pos[1]; panel(s, x, y, pw, ph, "2", "Uzay", "ap_uzay", 0.0)
    s.ekle(pr("uzay_istasyonu", x + 520, y + 300, w=380), kisi("astronot_yan_gosteren", x + 200, y + ph - 100, 340))
    x, y = pos[2]; panel(s, x, y, pw, ph, "3", "Deniz kıyısı", "ap_sahil", 0.45)
    s.ekle(kisi("doktor_yan_gosteren", x + 200, y + ph - 90, 370), pr("balik_turuncu", x + 500, y + 360, h=80), pr("balik_turuncu", x + 650, y + 330, h=70, ayna=True))
    x, y = pos[3]; panel(s, x, y, pw, ph, "4", "Orman", "ap_orman", 0.45)
    s.ekle(kisi("bilimci_yan_gosteren", x + 200, y + ph - 90, 380), pr("baykus", x + 560, y + 300, h=170), pr("durbun", x + 380, y + 430, h=70) if "durbun" in D else "")
    K(s, "P11")

def P12():
    W, H = 1600, 1000; s = Sahne(W, H); zemin(s, "ap_yatak_oda", W, H, 0.6)
    d, alt = defter(60, 60, 900, ["Soru: Buz tuzlu suda mı", "daha çabuk erir?", "Tahminim: Tuzsuz suda.", ("Sonuç:", "#24324A"), "Tuzlu suda daha çabuk eridi."], boy=48, baslik="Yusuf'un Deney Defteri")
    s.ekle(d)
    yy = 60 + 48 * 1.55 + 48 * 1.45 * 5
    s.ekle(line(80, yy - 15, 790, yy - 15, sw=8, color="#C0392B"), line(80, yy - 30, 790, yy + 2, sw=6, color="#C0392B"))
    s.ekle(balon(1000, 90, 560, ["Bu sonuç yanlış,", "siliyorum!"], 1270, 520, ad="Yusuf"), kisi("yusuf_yan_duz", 1280, 1000, 460, ayna=True))
    K(s, "P12")

def P13():
    W, H = 1600, 1050; s = Sahne(W, H); zemin(s, "ap_sinif", W, H, 0.6)
    s.ekle(rect(760, 40, 810, 480, "#2F5D50", rx=12, sw=5), rect(775, 55, 780, 450, "#3B7262", sw=0), yazi(1165, 125, "Deney Kuralları", 50, kalin=True, renk="#FFF3C4"))
    for i, t in enumerate(["1. Gözlüğünü tak.", "2. Malzemenin tadına bak.", "3. Öğretmenini dinle.", "4. Masanı temiz tut."]):
        s.ekle(yazi(800, 215 + i * 82, t, 48, "start", renk="#FFFFFF"))
    s.ekle(masa(60, 720, 1000, ayak=320))
    s.ekle(pr("koruyucu_gozluk", 210, 722, w=220), pr("eldiven", 430, 722, h=130), pr("beherglas", 620, 722, h=170), pr("damlalik", 760, 722, h=170), pr("lab_onlugu", 920, 722, h=230))
    s.ekle(kisi("ece_yan_duz", 1300, 1040, 520, ayna=True))
    K(s, "P13")

if __name__ == "__main__":
    ads = sys.argv[1:] or [k for k in dir() if k.startswith("P") and k[1:].isdigit()]
    for a in sorted(ads): globals()[a]()
