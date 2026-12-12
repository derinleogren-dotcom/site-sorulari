"""DKAB.4.1.1 Dinî ifadeleri günlük konuşmalarda doğru ve yerinde kullanır · görseller (insan figürü yok, yazı yok).
Çalıştır: python3 -I sahneler.py [V01 ...]"""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/din/4")
from _din4 import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "DKAB.4.1.1"
W, H = 1600, 900; LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")

# ---- küçük durum simgeleri (eşleştirme, grafik): fn(cx, cy, boy)
def i_sofra(cx, cy, b): return kase(cx, cy + b * 0.35, b * 0.9)
def i_bavul(cx, cy, b): return bavul(cx, cy + b * 0.45, b * 0.85)
def i_ilac(cx, cy, b): return ilac_sisesi(cx - b * 0.2, cy + b * 0.45, b * 0.8) + hap_kutusu(cx + b * 0.3, cy + b * 0.45, b * 0.5)
def i_besik(cx, cy, b): return besik(cx, cy + b * 0.45, b * 0.72)
def i_koli(cx, cy, b): return p("yardim_kolisi", cx, cy + b * 0.45, h=b * 0.85)
def i_anahtar(cx, cy, b): return anahtar(cx - b * 0.4, cy, b * 0.9, aci=-15)
def i_sinav(cx, cy, b): return sinav_kagidi(cx - b * 0.3, cy - b * 0.4, b * 0.6)

def V01():  # sofra kurulmuş, yemek başlamak üzere (buharlı çorba)
    s = Sahne(W, H); s.ekle(parca("ap_mutfak", W / 2, H, yukseklik=H))
    s.ekle(masa(800, 880, 900, 330))
    s.ekle(kase(560, 545, 150), kase(1040, 545, 150, renk="#D9574F"))
    s.ekle(tabak(800, 548, 200, "pilav"), p("ekmek", 800, 470, h=60))
    s.ekle(kasik(440, 540, 70), kasik(1110, 540, 70))
    s.etiket_bandi(1150, 40, 400, 90)
    s.kaydet(yol("V01"))

def _yemek_panel(dolu):
    o = [rect0(0, 0, LW, LH, "#FFF7E8"), zemin(LW, 500, "#E8D3B0"), masa(400, 640, 780, 300)]
    if dolu:
        o += [kase(170, 342, 230), tabak(430, 344, 250, "pilav"), tabak(660, 344, 200, "salata")]
    else:
        o += [kase(170, 342, 230, dolu=False), tabak(430, 344, 250, "kirinti"), tabak(660, 344, 200), kasik(480, 318, 80)]
    return o

def V02():  # önce/sonra: dolu sofra → yemek bitmiş
    panel_sahne(f"{KOD}_V02", OUT, [_yemek_panel(True), _yemek_panel(False)], oklar=True)

def V03():  # yeni doğan bebek ziyareti: beşik, balonlar, hediye
    s = Sahne(W, H); s.ekle(parca("ap_salon", W / 2, H, yukseklik=H))
    s.ekle(besik(560, 830, 300))
    s.ekle(p("balonlar", 230, 820, h=360), p("hediye_kutusu", 900, 830, h=150), p("hediye_kutusu", 1030, 830, h=110))
    s.ekle(p("bebek_oyuncak", 760, 830, h=110))
    s.kaydet(yol("V03"))

def V04():  # hasta ziyareti: hastane odası, ilaç, çiçek, meyve sepeti
    s = Sahne(W, H); s.ekle(parca("ap_hastane", W / 2, H, yukseklik=H))
    s.ekle(masa(700, 880, 300, 240, "#E6E8EB"))
    s.ekle(ilac_sisesi(630, 642, 120), hap_kutusu(750, 642, 120))
    s.ekle(vazo_cicek(1000, 860, 230), p("meyve_sepeti", 1150, 860, h=120))
    s.kaydet(yol("V04"))

def V05():  # yolculuk: kapı önünde bavul, durakta otobüs
    s = Sahne(W, H); s.ekle(parca("ap_sokak", W / 2, H, yukseklik=H))
    s.ekle(p("otobus", 1150, 800, h=300))
    s.ekle(bavul(380, 860, 230), bavul(560, 860, 170, renk=P["mavi"]))
    s.kaydet(yol("V05"))

def V06():  # yarın sınav: çalışma masası, açık kitap, takvimde işaretli gün
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F7F1E3"), zemin(W, 700, "#E3C79B"))
    s.ekle(takvim(1080, 110, 300, isaret=(2, 2)))
    s.ekle(masa(650, 880, 820, 330))
    s.ekle(p("kitap_acik", 520, 552, h=110), sinav_kagidi(700, 430, 95), p("kalemlik", 900, 552, h=130))
    s.ekle(p("okul_cantasi", 1250, 880, h=230))
    s.kaydet(yol("V06"))

def V07():  # yeni ev: ev, taşınma kolileri, anahtar
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#E3F1FA"), zemin(W, 780, P["cimen"]))
    s.ekle(p("mustakil_ev", 600, 790, h=560))
    for x, y, h in [(1080, 830, 150), (1240, 830, 150), (1160, 690, 140)]: s.ekle(p("koli", x, y, h=h))
    s.ekle(anahtar(1300, 230, 190, aci=-20))
    s.kaydet(yol("V07"))

def V08():  # doğanın güzelliği: dağ manzarasında gökkuşağı
    s = Sahne(W, H); s.ekle(parca("ap_dag", W / 2, H, yukseklik=H))
    s.ekle(gokkusagi(800, 620, 560, 26))
    s.kaydet(yol("V08"))

def V09():  # yardım kolisi kapı önünde
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#EAF4F7"), zemin(W, 800, "#D8D2C4"))
    s.ekle(rect0(300, 120, 1000, 680, "#F2E6CF"), kapi(800, 800, 560, acik=False))
    s.ekle(paspas(800, 815, 330), p("yardim_kolisi", 610, 830, h=200), p("yardim_kolisi", 1000, 830, h=170))
    s.kaydet(yol("V09"))

def V10():  # tarlada çalışma: traktör, buğday
    s = Sahne(W, H); s.ekle(parca("ap_tarla", W / 2, H, yukseklik=H))
    s.ekle(p("traktor", 700, 840, h=330), p("bugday_tarla", 1280, 860, h=220))
    s.kaydet(yol("V10"))

def V11():  # cami avlusu: cami, şadırvan
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#E3F1FA"), zemin(W, 760, "#E6E1D6"))
    s.ekle(p("cami_dis", 620, 770, h=620), p("sadirvan", 1260, 830, h=330))
    s.kaydet(yol("V11"))

def V12():  # eşleştirme ızgarası: 6 durum
    ic = []
    for fn in (i_sofra, i_bavul, i_ilac, i_besik, i_koli, i_anahtar):
        ic.append([rect0(0, 0, LW, LH, "#FFFFFF"), fn(400, 300, 340)])
    panel_sahne(f"{KOD}_V12", OUT, ic, cols=3)

def V13():  # olay sırası karışık: [yemek bitmiş] [sofra kuruluyor] [yemek dolu]; doğru sıra 2-3-1
    kur = [rect0(0, 0, LW, LH, "#FFF7E8"), zemin(LW, 500, "#E8D3B0"), masa(400, 640, 780, 300),
           tabak(170, 344, 220), tabak(430, 344, 220), p("ekmek", 660, 342, h=90)]
    panel_sahne(f"{KOD}_V13", OUT, [_yemek_panel(False), kur, _yemek_panel(True)])

def V14():  # eve giriş: açık kapı, paspas, dizili ayakkabılar
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F2E6CF"), zemin(W, 800, "#D8C3A0"))
    s.ekle(kapi(800, 800, 600, acik=True), paspas(800, 815, 360))
    for i, c in enumerate([P["kirmizi"], P["mavi"], P["kahve"]]):
        s.ekle(ayakkabi(1080 + i * 130, 800, 110, c))
    s.kaydet(yol("V14"))

def V15():  # gece göğü: yıldızlar, hilal, samanyolu
    s = Sahne(W, H); s.ekle(gok(W, H, DIN["gece"]), yildizlar(W, 650, 70, 7, 6))
    s.ekle(p("galaksi", 520, 520, h=380), hilal(1260, 200, 80))
    s.ekle(f'<path d="M-10,900 L-10,720 Q300,620 600,700 Q900,770 1200,680 Q1450,620 1610,700 L1610,900 Z" fill="#1E2A44"/>')
    s.kaydet(yol("V15"))

def _tarla(kurak):
    o = [rect0(0, 0, LW, LH, "#F4E3C4" if kurak else "#D6ECF8")]
    if kurak:
        o += [gunes(650, 110, 60), catlak_toprak(0, 380, LW, 220)] + [kuru_ot(80 + i * 140, 420 + (i % 2) * 70, 60) for i in range(5)]
    else:
        o += [bulut0(560, 100, 120, "#C9D3DE"), rect0(0, 380, LW, 220, "#8C6A45")]
        o += [line(460 + i * 40, 150, 440 + i * 40, 200 + (i % 2) * 20, sw=4, color=P["mavi"]) for i in range(6)]
        o += [filiz(60 + i * 75, 430 + (i % 3) * 50, 55) for i in range(10)]
    return o

def V16():  # önce/sonra: kurak tarla → yağmur ve filizler
    panel_sahne(f"{KOD}_V16", OUT, [_tarla(True), _tarla(False)], oklar=True)

def V17():  # simge grafiği: sınıfın bir haftada en çok kullandığı ifadelerin durumları (satır adları boş)
    simge_grafigi([(i_sofra, 7), (i_bavul, 3), (i_ilac, 5), (i_besik, 2)], yol("V17"))

def V18():  # yeni eşya: ayakkabı kutusu, yeni bisiklet
    s = Sahne(W, H); s.ekle(parca("ap_salon", W / 2, H, yukseklik=H))
    s.ekle(p("bisiklet", 560, 840, h=300), ayakkabi_kutusu(1000, 840, 260))
    s.ekle(p("hediye_kutusu", 1250, 840, h=120))
    s.kaydet(yol("V18"))

if __name__ == "__main__":
    import inspect
    fns = [v for k, v in sorted(globals().items()) if k.startswith("V") and inspect.isfunction(v)]
    sec = set(sys.argv[1:])
    for fn in fns:
        if not sec or fn.__name__ in sec: fn(); print("ok", fn.__name__)
    kontrol_sayfasi(OUT, [f"{KOD}_{fn.__name__}" for fn in fns], os.path.join(OUT, f"_KONTROL_{KOD}.jpg"))
