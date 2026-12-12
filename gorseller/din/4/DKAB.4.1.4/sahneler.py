"""DKAB.4.1.4 Sübhaneke duasını okur, anlamını söyler · görseller (insan yok, yazı yok)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/din/4")
from _din4 import *
from _calistir import calistir_hepsi
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "DKAB.4.1.4"
W, H = 1600, 900; LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")

def V01():  # cami içi, saflar halinde seccadeler (namaz başlıyor)
    s = Sahne(W, H); s.ekle(parca("ap_cami_ic", W / 2, H, yukseklik=H))
    s.kaydet(yol("V01"))

def V02():  # yakın plan: seccade, tesbih, Mushaf
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F4ECDC"), zemin(W, 720, "#E3D3BA"))
    s.ekle(p("seccade", 800, 880, h=620), tesbih(330, 720, 110), mushaf(1270, 860, 190))
    s.kaydet(yol("V02"))

def V03():  # kıble: pusula + oklar Kâbe'ye (seccadeler aynı yöne)
    s = Sahne(W, H); s.ekle(gok(W, H, "#FFFFFF"))
    s.ekle(p("pusula", 300, 650, h=380), p("kabe", 1300, 600, h=320))
    for i in range(3):
        y = 330 + i * 140
        s.ekle(rect(560, y, 180, 100, "#B23A3A", rx=8), ok(780, y + 50, 1080, y + 50 - (i - 1) * 40, sw=7, uc=24))
    s.kaydet(yol("V03"))

def _gok(renk, gx, gy, gunes_mi=True, zemin_renk="#D9CDB8"):
    o = [rect0(0, 0, LW, LH, renk)]
    o.append(gunes(gx, gy, 55) if gunes_mi else hilal(gx, gy, 50, gok_renk=renk))
    if not gunes_mi: o.append(yildizlar(LW, 300, 15, int(gx), 4))
    o += [rect0(0, 470, LW, 130, "#8C9A7A"), cami_siluet(400, 470, 220, zemin_renk)]
    return o
def V04():  # beş vakit: sabah, öğle, ikindi, akşam, yatsı (her namazın ilk rekâtında Sübhaneke)
    pan = [_gok(DIN["sabah"], 120, 400), _gok("#D6ECF8", 400, 90), _gok("#E6EEF5", 640, 230),
           _gok(DIN["alacakaranlik"], 700, 430, zemin_renk="#7A5A44"), _gok(DIN["gece"], 600, 120, False, "#16203A")]
    panel_sahne(f"{KOD}_V04", OUT, pan, cols=5)

def V05():  # Allah'ın yüceliği: yıldızlı gök, dağ, deniz (üç panel)
    a = [rect0(0, 0, LW, LH, DIN["gece"]), yildizlar(LW, LH, 40, 3, 5), parca("galaksi", 400, 470, yukseklik=330)]
    b = [parca("ap_dag", 400, 600, yukseklik=600)]
    c = [rect0(0, 0, LW, LH, "#D6ECF8"), gunes(620, 120, 50), rect0(0, 330, LW, 270, P["deniz"])] + \
        [path(f"M{x},{y} q30,-20 60,0 q30,20 60,0", "none", sw=4, extra='style="stroke:#FFFFFF"') for x, y in [(80, 400), (360, 460), (560, 390), (200, 530)]] + \
        [balik(500, 520, 100)]
    panel_sahne(f"{KOD}_V05", OUT, [a, b, c])

def V06():  # cümle kartları: dört boş şerit karışık, sağda dört kesik yuva (sıralama)
    s = Sahne(W, 1000); renk = [DIN["ana"], DIN["kir"], P["mor"], P["turuncu"]]
    for i, k in enumerate([2, 0, 3, 1]):
        y = 120 + i * 210
        s.ekle(rect(90, y, 600, 140, "#FFFFFF", rx=16, sw=5, extra=f'style="stroke:{renk[k]}"'), rect0(92, y + 2, 40, 136, renk[k], extra='rx="14"'))
        s.ekle(soru_kutusu(900, y, 600, 140))
    s.ekle(ok(720, 500, 870, 500, sw=8))
    s.kaydet(yol("V06"))

def V07():  # kavram haritası: ortada boş levha, çevrede güneş, yıldız, çiçek, dağ simgeli boş kutular
    s = Sahne(W, 1000); cx, cy = 800, 500
    s.ekle(p("hat_cerceve", cx, cy + 150, h=300))
    ikon = [(gunes(0, 0, 45), 300, 190), (yildiz5(0, 0, 55), 1300, 190), (vazo_cicek(0, 70, 130), 300, 810), (parca("dag", 0, 60, yukseklik=110), 1300, 810)]
    for g, x, y in ikon:
        s.ekle(line(cx + (x - cx) * 0.25, cy + (y - cy) * 0.35, x - (x - cx) * 0.25, y - (y - cy) * 0.2, sw=5, color=DIN["koyu"]))
        s.ekle(bos_kutu(x - 180, y - 100, 360, 200), grup(g, x - 100, y), rect(x - 20, y - 60, 180, 120, DIN["acik"], rx=10, sw=2))
    s.kaydet(yol("V07"))

def V08():  # rahlede açık Kur'an, mihrap önünde
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F4ECDC"), zemin(W, 760, "#B23A3A"))
    s.ekle(p("mihrap", 800, 760, h=560), rahle(800, 880, 280))
    s.kaydet(yol("V08"))

def V09():  # ezber çizelgesi: 7 gün × 1 satır, 5 tik 2 çarpı; ikinci satır boş
    s = Sahne(W, 700); x0, y0, cw, ch, bas = 60, 100, 190, 190, 150
    sys.path.insert(0, "/mnt/project-files/gorseller/_ilkokul"); from ilk import tik, carpi
    s.ekle(rect(x0, y0, bas + 7 * cw, 3 * ch, "#FFFFFF", sw=3), rect(x0, y0, bas + 7 * cw, ch * 0.6, "#FFF4D6", sw=3))
    durum = [1, 1, 0, 1, 1, 0, 1]
    for j in range(8): s.ekle(line(x0 + bas + j * cw, y0, x0 + bas + j * cw, y0 + 3 * ch, sw=3))
    for r in (0.6, 1.8): s.ekle(line(x0, y0 + ch * r, x0 + bas + 7 * cw, y0 + ch * r, sw=3))
    s.ekle(mushaf(x0 + bas / 2, y0 + ch * 1.6, 70), tesbih(x0 + bas / 2, y0 + ch * 2.3, 40))
    for j, d in enumerate(durum):
        cx = x0 + bas + j * cw + cw / 2
        s.ekle(tik(cx, y0 + ch * 1.2, 70) if d else carpi(cx, y0 + ch * 1.2, 60))
    s.kaydet(yol("V09"))

def V10():  # tesbih yakın plan (Sübhanallah: tesbih etmek)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, DIN["acik"]))
    s.ekle(tesbih(800, 400, 300, renk="#2E7D6B"))
    s.kaydet(yol("V10"))

def V11():  # gece camisi, minareden ses (yatsı namazı)
    s = Sahne(W, H); s.ekle(gok(W, H, DIN["gece"]), yildizlar(W, 500, 40, 21, 5), hilal(1350, 150, 60))
    s.ekle(cami_siluet(700, 870, 520, "#16203A", isik="#FFE38A"), rect0(-5, 865, W + 10, 50, "#16203A"))
    s.ekle(ses_dalgasi(700 + 0.45 * 520 * 1.4 + 20, 870 - 520 * 0.75, 45, 3, 0, "#FFE38A"))
    s.kaydet(yol("V11"))

def V12():  # eşleştirme: anlam kartları (boş) ↔ simgeler, kesik çizgilerle bağlanacak
    s = Sahne(W, 1000)
    ik = [gunes(0, 0, 60), yildiz5(0, 0, 65), p("hat_cerceve", 0, 70, h=140), tesbih(0, -15, 60)]
    for i in range(4):
        y = 130 + i * 220
        s.ekle(bos_kutu(100, y, 620, 150))
        s.ekle(circle(1250, y + 75, 100, DIN["acik"], sw=3), grup(ik[i], 1250, y + 75))
        s.ekle(circle0(740, y + 75, 12, DIN["koyu"]), circle0(1130, y + 75, 12, DIN["koyu"]))
    s.kaydet(yol("V12"))

def V13():  # Sübhaneke'nin okunduğu yer: ilk rekât başı (seccade + saat yok) → namaz başlangıcı akışı: abdest (şadırvan) → cami → seccade
    a = [rect0(0, 0, LW, LH, "#E3F1FA"), rect0(0, 520, LW, 80, "#E6E1D6"), parca("sadirvan", 400, 560, yukseklik=420)]
    b = [rect0(0, 0, LW, LH, "#E3F1FA"), rect0(0, 520, LW, 80, "#E6E1D6"), parca("cami_dis", 400, 540, yukseklik=440)]
    c = [rect0(0, 0, LW, LH, "#F4ECDC"), parca("seccade", 400, 580, yukseklik=520)]
    panel_sahne(f"{KOD}_V13", OUT, [b, c, a])

def V14():  # Allah'ın her şeyi yarattığı: çiçek, arı, kar kristali, Dünya (4 hücre)
    ic = [[rect0(0, 0, LW, LH, "#FFFFFF"), parca(ad, 400, 540, yukseklik=440)] for ad in ("ari_cicek", "kar_kristal", "dunya_kure", "ari_petek")]
    panel_sahne(f"{KOD}_V14", OUT, ic, cols=4)

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
