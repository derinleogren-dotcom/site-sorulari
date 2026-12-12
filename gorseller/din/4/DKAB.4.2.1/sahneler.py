"""DKAB.4.2.1 İslam'ın inanç esaslarını sıralar · görseller (insan ve melek tasviri yok, yazı yok)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/din/4")
from _din4 import *
from _calistir import calistir_hepsi
from vektorkit.nesne import spiral_defter, kalem as kalem_c
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "DKAB.4.2.1"
W, H = 1600, 900; LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")
RENK6 = [DIN["ana"], "#4A7FC1", "#8A6BB8", "#E07A3F", "#6BAA5A", "#C9A13B"]

def V01():  # 6 dilimli halka, bir dilim boş (eksik esas)
    s = Sahne(W, 1000); s.ekle(dilim_cember(800, 500, 420, 6, RENK6, bos_i=4))
    s.kaydet(yol("V01"))

def V02():  # 6 basamaklı merdiven, basamaklar boş kutu (sıralama)
    s = Sahne(W, 1000)
    for i in range(6):
        x, y = 120 + i * 220, 820 - i * 120
        s.ekle(rect(x, y, 240, 820 - y + 120, RENK6[i], sw=3, extra='fill-opacity="0.25"'), bos_kutu(x + 15, y + 15, 210, 80, kenar=RENK6[i]))
    s.kaydet(yol("V02"))

def V03():  # dört kutsal kitap (dört renkli cilt) rafta, yazısız
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F4ECDC"), rect(250, 640, 1100, 40, P["kahve"]))
    for i, (r, h) in enumerate([("#8A5A35", 420), ("#4A7FC1", 380), ("#8A6BB8", 400), ("#1F6B4F", 460)]):
        s.ekle(kitap_dik(430 + i * 250, 640, 190, h, r)); s.etiket_bandi(340 + i * 250, 700, 180, 80)
    s.kaydet(yol("V03"))

def V04():  # gece denizinde deniz feneri gemiye yol gösteriyor (peygamberlerin rehberliği, metafor)
    s = Sahne(W, H); s.ekle(gok(W, H, DIN["gece"]), yildizlar(W, 500, 40, 6, 5), rect0(-5, 640, W + 10, 300, "#1F3B5C"))
    s.ekle(f'<polygon points="380,300 1500,520 1500,620" fill="#FFE38A" opacity="0.55"/>')
    s.ekle(f'<path d="M180,900 L180,640 Q330,600 480,650 L520,900 Z" fill="#4A4A4A"/>', deniz_feneri(340, 640, 380), p("osmanli_gemi", 1240, 700, h=230))
    s.kaydet(yol("V04"))

def V05():  # terazi (ahirette hesap metaforu): iki kefe, birinde yıldızlar
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F7F3EA"))
    s.ekle(p("esit_kollu_terazi", 800, 800, h=560))
    s.kaydet(yol("V05"))

def V06():  # Allah'a iman: yaratılış (galaksi, çiçek ve arı, Dünya)
    a = [rect0(0, 0, LW, LH, DIN["gece"]), yildizlar(LW, LH, 30, 8, 5), parca("galaksi", 400, 500, yukseklik=380)]
    b = [rect0(0, 0, LW, LH, "#EAF6E8"), parca("ari_cicek", 400, 540, yukseklik=440)]
    c = [rect0(0, 0, LW, LH, "#0F1A30"), yildizlar(LW, LH, 30, 9, 4), parca("dunya_kure", 400, 520, yukseklik=430)]
    panel_sahne(f"{KOD}_V06", OUT, [a, b, c])

def V07():  # kadere iman (ölçü ve düzen): dört mevsim halkası, oklarla
    s = Sahne(W, 1000); cx, cy, R = 800, 500, 320
    hal = [agac_tepe(0, 120, 230, "#B9E3A0", cicek="#F4A6C0"), agac_tepe(0, 120, 230, P["yesil"], meyve=P["kirmizi"]),
           agac_tepe(0, 120, 230, "#E89A3C"), agac_ciplak(0, 120, 230, kar=True)]
    for i, g in enumerate(hal):
        x, y = polar(cx, cy, R, -90 + i * 90)
        s.ekle(circle(x, y, 150, "#F3F7FA", sw=3), grup(g, x, y - 20))
        x2, y2 = polar(cx, cy, R, -90 + i * 90 + 45)
        s.ekle(egri_ok(*polar(cx, cy, R, -90 + i * 90 + 28), *polar(cx, cy, R, -90 + i * 90 + 62), bukum=-0.25, sw=7))
    s.kaydet(yol("V07"))

def V08():  # meleklere iman: görev simgeleri (yağmur bulutu, defter-kalem: kayıt, mektup: vahiy) — melek tasviri yok
    ic = [[rect0(0, 0, LW, LH, "#FFFFFF"), parca("yagmur_bulutu", 400, 500, yukseklik=380)],
          [rect0(0, 0, LW, LH, "#FFFFFF"), spiral_defter(250, 160, 300, 360), kalem_c(470, 480, 640, 250)],
          [rect0(0, 0, LW, LH, "#FFFFFF"), parca("mektup", 400, 480, yukseklik=300)]]
    panel_sahne(f"{KOD}_V08", OUT, ic)

def V09():  # eşleştirme: solda 6 simge, sağda 6 boş kart
    s = Sahne(W, 1300)
    ik = [lambda x, y: p("hat_cerceve", x, y + 60, h=120), lambda x, y: kitap_dik(x, y + 60, 70, 120, "#1F6B4F"), lambda x, y: deniz_feneri(x, y + 70, 140),
          lambda x, y: p("esit_kollu_terazi", x, y + 70, h=130), lambda x, y: spiral_defter(x - 45, y - 60, 90, 110), lambda x, y: agac_tepe(x, y + 70, 140, P["yesil"])]
    for i, fn in enumerate(ik):
        y = 110 + i * 195
        s.ekle(circle(300, y, 85, DIN["acik"], sw=3), fn(300, y), circle0(400, y, 12, DIN["koyu"]), circle0(1000, y, 12, DIN["koyu"]), bos_kutu(1030, y - 65, 480, 130))
    s.kaydet(yol("V09"))

def V10():  # iman ağacı: kökler ve gövde, 6 boş meyve
    s = Sahne(W, 1000); s.ekle(zemin(W, 760, "#B58A5A"))
    for dx in (-160, -70, 70, 160): s.ekle(line(800, 770, 800 + dx * 1.6, 960, sw=18, color="#6E4A2C"))
    s.ekle(poly([(760, 770), (840, 770), (825, 440), (775, 440)], P["kahve"]))
    for dx, dy, r in [(-200, 0, 200), (200, 0, 200), (0, -110, 220), (-90, 70, 180), (90, 70, 180)]: s.ekle(circle(800 + dx, 380 + dy, r, P["koyu_yesil"], sw=3))
    for i, (x, y) in enumerate([(590, 350), (800, 200), (1010, 350), (670, 500), (930, 500), (800, 370)]):
        s.ekle(circle(x, y, 60, "#FFFFFF", sw=5, extra=f'style="stroke:{RENK6[i]}"'))
    s.ekle(bos_kutu(620, 850, 360, 70))
    s.kaydet(yol("V10"))

def V11():  # 6 parçalı yapboz, bir parça yerinde yok
    s = Sahne(W, 1000); x0, y0, pw, ph = 180, 150, 340, 340
    for i in range(6):
        r, c = divmod(i, 3); x, y = x0 + c * pw, y0 + r * ph
        if i == 2: s.ekle(soru_kutusu(x + 8, y + 8, pw - 16, ph - 16)); continue
        s.ekle(rect(x + 8, y + 8, pw - 16, ph - 16, RENK6[i], rx=18, sw=4))
        if c < 2: s.ekle(circle(x + pw, y + ph / 2, 38, RENK6[i], sw=4))
    s.ekle(grup(rect(0, 0, pw - 16, ph - 16, RENK6[2], rx=18, sw=4), 1330, 560, rot=10))
    s.kaydet(yol("V11"))

def V12():  # kitaplara iman: camide rahlede Kur'an
    s = Sahne(W, H); s.ekle(parca("ap_cami_ic", W / 2, H, yukseklik=H)); s.ekle(rahle(800, 880, 320))
    s.kaydet(yol("V12"))

def V13():  # yol işaretleri: dağ yolunda işaret direkleri (rehberlik)
    s = Sahne(W, H); s.ekle(parca("ap_dag", W / 2, H, yukseklik=H))
    s.ekle(f'<path d="M700,900 Q760,760 820,700 Q900,640 980,600" fill="none" stroke="#E9DCC2" stroke-width="60" stroke-linecap="round"/>')
    s.ekle(p("isaret_direk", 600, 860, h=260), p("isaret_direk", 1040, 640, h=160))
    s.kaydet(yol("V13"))

def V14():  # gece-gündüz düzeni: aynı köy gündüz ve gece (kader: ölçü)
    a = [rect0(0, 0, LW, LH, "#D6ECF8"), gunes(600, 120, 60), rect0(0, 450, LW, 150, P["cimen"]), parca("koy_evi", 300, 470, yukseklik=230), agac_tepe(600, 470, 220, P["yesil"])]
    b = [rect0(0, 0, LW, LH, DIN["gece"]), yildizlar(LW, 400, 25, 4, 5), hilal(620, 120, 50), rect0(0, 450, LW, 150, "#3B5A3A"),
         parca("koy_evi", 300, 470, yukseklik=230, opak=0.55), agac_tepe(600, 470, 220, "#2F5A3A")]
    panel_sahne(f"{KOD}_V14", OUT, [a, b], oklar=True)

if __name__ == "__main__": calistir_hepsi(globals(), OUT, KOD, sys.argv)
