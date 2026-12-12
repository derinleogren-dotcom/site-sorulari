"""Y.4.3.5 Adil veya eşit davranılmadığında insanlarda oluşabilecek duyguları açıklar · görseller (yalnız PNG)."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
from _ihvd import *
from _din4 import soru_daire, dilim_cember
from vektorkit.nesne import mantar_pano, raptiye
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.3.5"
LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")
DUYGU = ["mutlu", "uzgun", "kizgin", "saskin", "korkmus", "notr"]

def V01():  # duygu çarkı: 6 dilim, her dilimde bir yüz
    s = Sahne(W, 1000); s.ekle(rect0(0, 0, W, 1000, "#FFFFFF"))
    s.ekle(dilim_cember(800, 500, 450, 6, ["#FCE8A8", "#CFE3F5", "#F7C9C4", "#E3D7F2", "#D6EBD0", "#EEEEEE"], ic_r=1))
    for i, d in enumerate(DUYGU):
        a = math.radians(-60 + i * 60); s.ekle(yuz(800 + 290 * math.cos(a), 500 + 290 * math.sin(a), 85, d))
    s.kaydet(yol("V01"))

def V02():  # sofrada Ece'nin tabağında çok küçük pasta dilimi, diğerlerinde büyük; Ece'nin üstünde boş daire
    s = Sahne(W, H); s.ekle(arka("ap_mutfak"))
    for ad, x in [("kerem", 470), ("ece", 800), ("ayse", 1130)]: s.ekle(kisi(f"{ad}_on_duz", x, 885, 450))
    s.ekle(rect(300, 745, 1000, 30, P["ahsap"], rx=4), rect(300, 775, 1000, 125, "#F3E3C8", sw=3))
    for ad, x in [("kerem", 470), ("ece", 800), ("ayse", 1130)]:
        w = 30 if ad == "ece" else 120
        s.ekle(ellipse(x, 745, 100, 22, "#FFFFFF", sw=3), poly([(x - w / 2, 742), (x + w / 2, 742), (x + w / 2, 695), (x - w / 2, 708)], "#E98FA0", sw=3))
    s.ekle(soru_daire(800, 360, 50))
    s.kaydet(yol("V02"))

def V03():  # ödül töreni: Kerem ve Ayşe kupalı, Yusuf (aynı çalışmayı yapan) eli boş; Yusuf'un üstünde boş daire
    s = Sahne(W, H); s.ekle(arka("ap_sahne"))
    s.ekle(kisi("kerem_on_duz", 450, 885), kupa(510, 740, 90), kisi("ayse_on_duz", 800, 885), kupa(860, 740, 90), kisi("yusuf_on_duz", 1150, 885), soru_daire(1150, 400, 55))
    s.kaydet(yol("V03"))

def V04():  # Ece parmak kaldırmış ama öğretmen hep Kerem'e söz veriyor; Ece'nin üstünde boş daire
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_k_yan_duz", 250, 885), kisi("kerem_yan_oturan", 650, 890, ayna=True), balon(520, 280, 260, 100, 650, 470),
           kisi("ece_yan_yukari", 1000, 885, ayna=True), soru_daire(1000, 330, 55), kisi("ayse_yan_oturan", 1300, 890, ayna=True))
    s.kaydet(yol("V04"))

def V05():  # akış: eğik terazi → boş daire → dengede terazi → gülen yüz
    s = Sahne(W, 600); s.ekle(rect0(0, 0, W, 600, "#FFFFFF"))
    s.ekle(terazi_kod(190, 420, 260, 14), ok(350, 300, 470, 300, sw=7), soru_daire(590, 300, 95), ok(710, 300, 830, 300, sw=7),
           terazi_kod(1010, 420, 260, 0), ok(1170, 300, 1290, 300, sw=7), yuz(1420, 300, 100, "mutlu"))
    for x in (60, 495, 880, 1320): s.ekle(bos_kutu(x, 470, 230, 90, kenar=P["koyu_gri"]))
    s.kaydet(yol("V05"))

def V06():  # eşleştirme: sol üç durum simgesi, sağ üç duygu yüzü (karışık), noktalar
    s = Sahne(W, 1000); s.ekle(rect0(0, 0, W, 1000, "#FFFFFF"))
    from_ = [lambda y: terazi_kod(330, y + 90, 220, 14), lambda y: kupa(330, y + 90, 160),
             lambda y: kisi("can_on_duz", 330, y + 120, 240)]
    for i, fn in enumerate(from_):
        y = 170 + i * 290; s.ekle(rect(170, y - 120, 320, 240, "#F3F7FA", rx=16, sw=3), fn(y), circle(530, y, 14, P["koyu_gri"], sw=0))
    for i, d in enumerate(["kizgin", "uzgun", "saskin"]):
        y = 170 + i * 290; s.ekle(circle(1070, y, 14, P["koyu_gri"], sw=0), yuz(1270, y, 105, d))
    s.kaydet(yol("V06"))

def V07():  # önce/sonra: Can dışarıda (üzgün yüz) → oyuna alınınca (mutlu yüz)
    def pnl(iyi):
        o = [rect0(0, 0, LW, LH, "#EAF4FB"), zemin(LW, 450, "#CFE3B8"), kisi("kerem_yan_duz", 420, 560, 360), esya("futbol_topu", 520, 560, 60), kisi("ali_yan_duz", 640, 560, 380, ayna=True)]
        o += [kisi("can_yan_duz", 150 if not iyi else 300, 560, 300)] if False else []
        if iyi: o = o[:3] + [kisi("can_yan_duz", 250, 560, 300), yuz(250, 150, 50, "mutlu")] + o[3:]
        else: o += [kisi("can_on_duz", 120, 560, 300), yuz(120, 160, 50, "uzgun")]
        return o
    paneller([pnl(False), pnl(True)], LW, LH).kaydet(yol("V07"))

def V08():  # veri: "haksızlığa uğradığımızda ne hissederiz?" sınıf anketi simge grafiği (üzgün 6, kızgın 4, şaşkın 2, korkmuş 1)
    satir = [(lambda cx, cy, b, d=d: yuz(cx, cy, b * 0.42, d), n) for d, n in [("uzgun", 6), ("kizgin", 4), ("saskin", 2), ("korkmus", 1)]]
    simge_grafigi(satir, yol("V08"), sh=150)

def V09():  # panoda çocuk resimleri; Defne'nin resmi yok (boş yer), Defne'nin üstünde boş daire
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#FBF3E4"), zemin(W, 800, "#D9C2A0"), mantar_pano(500, 80, 1000, 520))
    renk = ["#F7C948", "#8CC46E", "#7FA7D8", "#E98FA0", "#F2B544", None]
    for i, r_ in enumerate(renk):
        x, y = 560 + (i % 3) * 320, 120 + (i // 3) * 240
        if r_ is None: s.ekle(rect(x, y, 240, 200, "none", sw=4, extra='stroke-dasharray="12 9"')); continue
        s.ekle(rect(x, y, 240, 200, "#FFFFFF", sw=3), circle(x + 120, y + 90, 50, r_, sw=2), line(x + 30, y + 170, x + 210, y + 170, sw=6, color="#8CC46E"), raptiye(x + 120, y + 8))
    s.ekle(kisi("defne_yan_duz", 250, 885), soru_daire(250, 400, 55))
    s.kaydet(yol("V09"))

def V10():  # davetiye dağıtımı: Kerem Ali ve Ece'ye davetiye veriyor, Zeynep'e vermiyor
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("kerem_yan_duz", 300, 885), esya("davetiye_bos", 420, 600, 80), kisi("ali_yan_duz", 600, 885, ayna=True), esya("davetiye_bos", 560, 620, 60),
           kisi("ece_yan_duz", 850, 885, ayna=True), esya("davetiye_bos", 810, 630, 60), kisi("zeynep_yan_duz", 1250, 885, ayna=True), soru_daire(1250, 400, 55))
    s.kaydet(yol("V10"))

def V11():  # Yusuf öğretmenine duygusunu anlatıyor (boş balon); altta seçilecek üç yüz
    s = Sahne(W, H); s.ekle(arka("ap_sinif"))
    s.ekle(kisi("ogrt_e_yan_duz", 450, 885), kisi("yusuf_yan_duz", 760, 885, ayna=True), balon(700, 250, 300, 110, 770, 470))
    s.ekle(rect(1050, 300, 450, 200, "#FFFFFF", rx=20, sw=4))
    for i, d in enumerate(["uzgun", "kizgin", "mutlu"]): s.ekle(yuz(1130 + i * 145, 400, 55, d))
    s.kaydet(yol("V11"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
