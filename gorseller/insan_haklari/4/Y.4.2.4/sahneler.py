"""Y.4.2.4 Hak ve özgürlüklerinin ihlal edildiği veya kısıtlandığı durumlarda hissettiklerini ifade eder · görseller (yalnız PNG)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
from _ihvd import *
from _din4 import dilim_cember, dilim_merkez, soru_daire
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.2.4"
LW, LH = 800, 600
DUYGU = ["mutlu", "uzgun", "kizgin", "saskin", "korkmus", "notr"]
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")
def soru_yuz(x, y, r=55): return soru_daire(x, y, r)

def V01():  # 6 duygu kartı
    ic = [[rect0(0, 0, LW, LH, "#FFFFFF"), yuz(400, 300, 210, d)] for d in DUYGU]
    izgara(ic, 3, LW, LH, bant=80).kaydet(yol("V01"))

def V02():  # oyuna alınmayan Ayşe: üç çocuk top oynuyor, Ayşe kenarda; Ayşe'nin üstünde boş duygu dairesi
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(kisi("kerem_yan_duz", 700, 885), esya("futbol_topu", 840, 885, 70), kisi("yusuf_yan_duz", 1000, 885, ayna=True), kisi("ece_yan_duz", 1250, 885, ayna=True))
    s.ekle(kisi("ayse_yan_duz", 250, 885), soru_yuz(250, 400))
    s.kaydet(yol("V02"))

def V03():  # Ece konuşuyor (balon) ama arkadaşları ona sırtını dönmüş
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("ece_yan_duz", 450, 885), balon(300, 260, 320, 110, 450, 470))
    for i, ad in enumerate(["kerem", "ayse", "yusuf"]): s.ekle(kisi(f"{ad}_yan_duz", 850 + i * 200, 885))
    s.ekle(soru_yuz(450, 160, 50))
    s.kaydet(yol("V03"))

def V04():  # Yusuf'un topunu Kerem izinsiz almış götürüyor; Yusuf'un üstünde boş duygu dairesi
    s = Sahne(W, H); s.ekle(arka("ap_okul_bahce"))
    s.ekle(kisi("yusuf_yan_duz", 450, 885), soru_yuz(450, 400), kisi("kerem_yan_yuruyen", 1050, 885), esya("futbol_topu", 1150, 760, 70))
    s.ekle(kesik_yol([(560, 800), (800, 700), (1100, 740)], sw=4))
    s.kaydet(yol("V04"))

def V05():  # kantinde sırada Kerem; Yusuf sıranın önüne geçiyor (kesik ok); Kerem'in üstünde boş daire
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F7F1E3"), zemin(W, 760, "#E3D3BA"), esya("kantin_tezgah", 300, 885, 420))
    for i, ad in enumerate(["ece", "kerem", "ayse"]): s.ekle(kisi(f"{ad}_yan_duz", 650 + i * 230, 885, ayna=True))
    s.ekle(kisi("yusuf_yan_yuruyen", 1350, 885, ayna=True), kesik_yol([(1330, 430), (1000, 330), (640, 420)], sw=5), ok_ucu(640, 420, 150), soru_yuz(880, 200))
    s.kaydet(yol("V05"))

def V06():  # duygu ölçeği: 5 yüz soldan sağa mutlu → kızgın, altında ok
    s = Sahne(W, 600)
    for i, d in enumerate(["mutlu", "notr", "saskin", "uzgun", "kizgin"]): s.ekle(yuz(200 + i * 300, 260, 120, d)); s.etiket_bandi(110 + i * 300, 420, 180, 70)
    s.ekle(line(100, 540, 1480, 540, sw=8, color=P["koyu_gri"]), ok_ucu(1500, 540, 0, P["koyu_gri"], 34))
    s.kaydet(yol("V06"))

def V07():  # eşleştirme: 3 durum resmi (dışlanma, sıra, eşya alma) ↔ 3 duygu yüzü (karışık)
    s = Sahne(W, 1000)
    durum = [[arka("ap_park", 400, 260), kisi("ayse_yan_duz", 70, 255, 170), kisi("kerem_yan_duz", 250, 255, 170), kisi("yusuf_yan_duz", 340, 255, 170, ayna=True)],
             [rect0(0, 0, 400, 260, "#F7F1E3"), kisi("ece_yan_duz", 120, 255, 170, ayna=True), kisi("kerem_yan_duz", 220, 255, 170, ayna=True), kisi("yusuf_yan_yuruyen", 340, 255, 170, ayna=True)],
             [arka("ap_okul_bahce", 400, 260), kisi("yusuf_yan_duz", 100, 255, 170), kisi("kerem_yan_yuruyen", 300, 255, 170), esya("futbol_topu", 350, 200, 30)]]
    for i, ic in enumerate(durum):
        y = 60 + i * 310
        s.ekle(kirp(f"d{i}", 150, y, 400, 260, "".join(f'<g transform="translate(150,{y})">' + "".join(ic) + "</g>" for _ in [0])), cerceve(150, y, 400, 260), circle0(575, y + 130, 12, P["kontur"]))
        s.ekle(yuz(1250, y + 130, 110, ["kizgin", "uzgun", "saskin"][i]), circle0(1110, y + 130, 12, P["kontur"]))
    s.kaydet(yol("V07"))

def V08():  # önce/sonra: Ayşe kenarda yalnız (üzgün yüz) → arkadaşları onu oyuna çağırmış (mutlu yüz)
    a = [arka("ap_park", LW, LH), kisi("ayse_yan_duz", 150, 590, 340), kisi("kerem_yan_duz", 500, 590, 340), kisi("ece_yan_duz", 680, 590, 340, ayna=True), yuz(150, 140, 60, "uzgun")]
    b = [arka("ap_park", LW, LH), kisi("ayse_yan_duz", 330, 590, 340), kisi("kerem_yan_duz", 500, 590, 340, ayna=True), kisi("ece_yan_duz", 680, 590, 340, ayna=True), yuz(330, 140, 60, "mutlu")]
    paneller([a, b], LW, LH).kaydet(yol("V08"))

def V09():  # simge grafiği: "Oyuna alınmasan ne hissedersin?" üzgün 9, kızgın 5, şaşkın 2 (satır başı boş)
    simge_grafigi([(lambda x, y, b, d=d: yuz(x, y, b * 0.4, d), n) for d, n in (("uzgun", 9), ("kizgin", 5), ("saskin", 2))], yol("V09"), sh=170)

def V10():  # duygu çarkı: 6 dilim, her dilimde yüz, ortası boş
    s = Sahne(W, 1000); cx, cy, R = 800, 500, 440
    s.ekle(dilim_cember(cx, cy, R, 6, ["#FFF4D6", "#E6EEF8", "#FCE4DE", "#EDE6F6", "#E8F3E3", "#F3F3F3"]))
    for i, d in enumerate(DUYGU):
        x, y = dilim_merkez(cx, cy, R, 6, i); s.ekle(yuz(x, y, 70, d))
    s.kaydet(yol("V10"))

def V11():  # duygu günlüğü: 5 günlük şerit, her günde bir yüz (mutlu, mutlu, üzgün, kızgın, mutlu)
    s = Sahne(W, 600)
    s.ekle(rect(60, 60, 1480, 440, "#FFFFFF", rx=16, sw=4))
    for i, d in enumerate(["mutlu", "mutlu", "uzgun", "kizgin", "mutlu"]):
        x = 60 + i * 296
        if i: s.ekle(line(x, 60, x, 500, sw=3))
        s.etiket_bandi(x + 20, 80, 256, 70); s.ekle(yuz(x + 148, 320, 100, d))
    s.kaydet(yol("V11"))

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
