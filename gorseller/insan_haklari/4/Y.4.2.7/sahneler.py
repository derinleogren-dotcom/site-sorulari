"""Y.4.2.7 Hak ve özgürlüklerin kullanılmasının birlikte yaşama kültürüne etkisini değerlendirir · görseller (yalnız PNG)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/insan_haklari/4")
from _ihvd import *
from _din4 import soru_daire, ses_dalgasi, dilim_cember, yildizlar, hilal
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "Y.4.2.7"
LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")
def hoparlor(cx, cy, b):
    return (rect(cx - b * 0.9, cy - b * 0.3, b * 0.4, b * 0.6, P["koyu_gri"], sw=2) +
            poly([(cx - b * 0.5, cy - b * 0.3), (cx - b * 0.05, cy - b * 0.7), (cx - b * 0.05, cy + b * 0.7), (cx - b * 0.5, cy + b * 0.3)], P["koyu_gri"], sw=2) +
            ses_dalgasi(cx + b * 0.1, cy, b * 0.3, n=3, yon=0))

def _apt(gurultu, w=LW, h=LH):
    o = [rect0(0, 0, w, h, "#1E2A44"), yildizlar(w, h * 0.5, n=14, r=3), hilal(w - 110, 90, 40), zemin(w, h - 60, "#3B4752"), esya("apartman", w / 2, h - 60, h * 0.78)]
    if gurultu: o += [circle(w * 0.66, h * 0.36, 62, "#FFFFFF", sw=4), hoparlor(w * 0.665, h * 0.36, 50)]
    return o
def V01():  # gece apartman: bir daireden yüksek ses geliyor
    s = Sahne(W, H); s.ekle(*_apt(True, W, H)); s.kaydet(yol("V01"))
def V02():  # önce/sonra: gece gürültü → sessiz apartman
    paneller([_apt(True), _apt(False)], LW, LH).kaydet(yol("V02"))

def V03():  # mahalle temizliği: aileler ve çocuklar birlikte parkı temizliyor
    s = Sahne(W, H); s.ekle(arka("ap_park"))
    s.ekle(kisi("baba_yan_duz", 300, 885), kisi("kerem_yan_egilmis", 520, 885), cop(600, 870, 0, 1.4), cop_kutusu(760, 885, 170),
           kisi("nine_yan_duz", 1000, 885, ayna=True), kisi("ece_yan_egilmis", 1220, 885, ayna=True), cop(1110, 870, 1, 1.4))
    s.kaydet(yol("V03"))

def V04():  # halk kütüphanesi: dede ve çocuklar sessizce okuyor
    s = Sahne(W, H); s.ekle(arka("ap_kutuphane"))
    s.ekle(kisi("dede_yan_oturan", 430, 890), masa(800, 885, 520, 230), esya("kitap_acik", 690, 655, 45), esya("kitap_acik", 900, 655, 45),
           kisi("ayse_yan_oturan", 1130, 890, ayna=True), kisi("yusuf_yan_duz", 1400, 885, ayna=True), esya("kitap_yigini", 1300, 885, 90))
    s.kaydet(yol("V04"))

def V05():  # ortak bahçe: komşular birlikte fide suluyor
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#EAF4FB"), zemin(W, 700, "#B8D99A"), rect(0, 760, W, 140, "#9C7A55"))
    for i in range(8): s.ekle(filiz(180 + i * 180, 800, 90))
    s.ekle(kisi("anne_yan_duz", 420, 860), sulama_kabi(540, 700, 90), kisi("ayse_yan_duz", 900, 860), sulama_kabi(990, 720, 70), kisi("dede_yan_duz", 1300, 860, ayna=True))
    s.kaydet(yol("V05"))

def V06():  # neden-sonuç: üst satır hoparlör → üzgün yüz · alt satır kapalı hoparlör → mutlu yüz
    s = Sahne(W, 900); s.ekle(rect0(0, 0, W, 900, "#FFFFFF"))
    for i, (ses, duygu) in enumerate([(True, "uzgun"), (False, "mutlu")]):
        y = 200 + i * 430; s.ekle(circle(330, y, 130, "#F3F7FA", sw=4), hoparlor(335, y, 110))
        if not ses: s.ekle(carpi(330, y, 170, P["kirmizi"]))
        s.ekle(ok(520, y, 900, y, sw=9), yuz(1150, y, 130, duygu), bos_kutu(1320, y + 90, 230, 90, kenar=P["koyu_gri"]) if False else "")
    s.kaydet(yol("V06"))

def V07():  # terazi: iki kefede boş kutu (hak / sorumluluk dengesi), terazi dengede
    bk = lambda x, y: bos_kutu(x - 110, y - 130, 220, 110, kenar=P["koyu_gri"])
    s = Sahne(W, 900); s.ekle(rect0(0, 0, W, 900, "#FFFFFF"), terazi_kod(800, 860, 900, 0, bk, bk)); s.kaydet(yol("V07"))

def V08():  # yaya geçidi: kırmızı ışıkta kaldırımda bekleyenler (nine, Kerem, anne)
    s = Sahne(W, H); s.ekle(arka("ap_sokak"))
    s.ekle(esya("trafik_isigi", 1300, 885, 470), kisi("nine_yan_duz", 140, 885), kisi("kerem_yan_duz", 280, 885), kisi("anne_yan_duz", 410, 885))
    s.kaydet(yol("V08"))

def V09():  # otobüs durağında sıra
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#EAF4FB"), agac_tepe(150, 700, 380, "#6FAF5A"), agac_tepe(1450, 700, 330, "#6FAF5A", tohum=2),
        rect0(0, 700, W, 200, "#BDB6A8"), rect0(0, 885, W, 15, "#8A8478"))
    s.ekle(rect(810, 360, 14, 340, P["koyu_gri"]), rect(770, 300, 95, 70, "#2F6DB5", rx=10, sw=3), esya("otobus", 1520, 885, 470))
    for i, ad in enumerate(["dede_yan_duz", "ece_yan_duz", "baba_yan_duz", "yusuf_yan_duz"]): s.ekle(kisi(ad, 720 - i * 165, 885))
    s.kaydet(yol("V09"))

def V10():  # veri: sınıf anketi pasta grafiği (4 dilim, biri boş)
    s = Sahne(W, 900); s.ekle(rect0(0, 0, W, 900, "#FFFFFF"))
    renk = ["#4F9AD8", "#5E9A4E", "#F2B544", "#E98FA0"]
    s.ekle(dilim_cember(560, 450, 330, 8, [renk[0]] * 3 + [renk[1]] * 2 + [renk[2]] * 2 + [renk[3]], ic_r=1))
    for i, r_ in enumerate(renk): s.ekle(rect(1050, 190 + i * 150, 70, 70, r_, rx=8, sw=3), rect(1150, 195 + i * 150, 330, 60, "#F3F7FA", rx=8, sw=2))
    s.kaydet(yol("V10"))

def V11():  # mahalle şenliği: komşular birlikte sofrada
    s = Sahne(W, H); s.ekle(arka("ap_park"), esya("yemek_sofrasi", 800, 890, 330))
    s.ekle(kisi("dede_yan_duz", 330, 885), kisi("ayse_yan_duz", 500, 885), kisi("anne_yan_duz", 1100, 885, ayna=True), kisi("kerem_yan_duz", 1280, 885, ayna=True))
    s.kaydet(yol("V11"))

def V12():  # kavram haritası: ortada ev (mahalle), çevrede 5 boş kutu
    s = Sahne(W, 1000); s.ekle(rect0(0, 0, W, 1000, "#FFFFFF"))
    import math
    for i in range(5):
        a = math.radians(-90 + i * 72); x, y = 800 + 560 * math.cos(a), 500 + 380 * math.sin(a)
        s.ekle(line(800, 500, x, y, sw=5), bos_kutu(x - 150, y - 60, 300, 120, kenar=P["mavi"]))
    s.ekle(circle(800, 500, 190, "#FFF4D6", sw=5), esya("mustakil_ev", 800, 590, 200))
    s.kaydet(yol("V12"))

def V13():  # önce/sonra: ortak oyun alanında dağınık oyuncaklar → toplanmış
    def pnl(d):
        o = [rect0(0, 0, LW, LH, "#FBF3E4"), zemin(LW, 420, "#E3D3BA"), oyuncak_dagin(120, 520, 560, d)]
        if not d: o.append(kisi("ece_yan_duz", 650, 560, 340, ayna=True))
        return o
    paneller([pnl(True), pnl(False)], LW, LH).kaydet(yol("V13"))

def V14():  # veri: aylara göre mahalle etkinliğine katılan komşu sayısı (kalp simgeli simge grafiği)
    simge_grafigi([(lambda cx, cy, b: kalp(cx, cy, b * 0.42), n) for n in (2, 4, 5, 7)], yol("V14"), sh=150, bas=230)

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
