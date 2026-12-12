"""DKAB.4.1.2 Tekbir ve salavatı söyler · görseller (insan figürü yok, yazı yok).
Çalıştır: python3 -I sahneler.py [V01 ...]"""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/din/4")
from _din4 import *
OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "DKAB.4.1.2"
W, H = 1600, 900; LW, LH = 800, 600
def yol(v): return os.path.join(OUT, f"{KOD}_{v}")
SABAH = "#FCE3C0"

def V01():  # bayram sabahı cami önü, bayrak dizisi süsler (bayram tekbirleri)
    s = Sahne(W, H); s.ekle(gok(W, H, SABAH), gunes(1350, 180, 70), zemin(W, 780, "#E6E1D6"))
    s.ekle(p("cami_dis", 700, 790, h=620), p("bayrak_dizisi", 1250, 520, h=150), p("bayrak_dizisi", 250, 520, h=150))
    s.kaydet(yol("V01"))

def V02():  # Kurban Bayramı: kurbanlık koyun, uzakta cami
    s = Sahne(W, H); s.ekle(gok(W, H, "#E3F1FA"), zemin(W, 700, P["cimen"]))
    s.ekle(cami_siluet(1200, 700, 300, "#B9C6D3"), p("ahir", 280, 720, h=300), p("kurbanlik_koyun", 760, 860, h=280))
    s.kaydet(yol("V02"))

def V03():  # cami içi: mihrap, minber, halılar
    s = Sahne(W, H); s.ekle(parca("ap_cami_ic", W / 2, H, yukseklik=H))
    s.kaydet(yol("V03"))

def V04():  # minareden ses dalgaları (ezan, tekbir)
    s = Sahne(W, H); s.ekle(gok(W, H, "#E3F1FA"), zemin(W, 800, "#E6E1D6"))
    s.ekle(cami_siluet(800, 800, 520, "#D9CDB8"))
    mx, my = 800 + 0.45 * 520 * 1.4, 800 - 520 * 0.75
    s.ekle(ses_dalgasi(mx + 20, my, 50, 3, 0), ses_dalgasi(mx - 20, my, 50, 3, 180))
    s.kaydet(yol("V04"))

def V05():  # cami duvarında iki boş hat levhası (Allah ve Hz. Muhammed adları için yer; yazısız)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F4ECDC"), zemin(W, 760, "#B23A3A"))
    s.ekle(p("hat_cerceve", 470, 560, h=380), p("hat_cerceve", 1130, 560, h=380), p("mihrap", 800, 760, h=480))
    s.kaydet(yol("V05"))

def V06():  # iki takvim: Ramazan Bayramı 3 gün, Kurban Bayramı 4 gün işaretli
    s = Sahne(W, H)
    for k, (x, n) in enumerate([(230, 3), (900, 4)]):
        s.ekle(takvim(x, 160, 480, isaret=(-1, 0), renk=DIN["ana"] if k == 0 else DIN["kir"]))
        cw, ch = 480 * 0.9 / 5, 480 * 0.95 * 0.72 / 4
        for i in range(n):
            c, r = (1 + i) % 5, 1 + (1 + i) // 5
            cx, cy = x + 480 * 0.05 + c * cw + cw / 2, 160 + 480 * 0.95 * 0.24 + r * ch + ch / 2
            s.ekle(circle0(cx, cy, min(cw, ch) * 0.38, P["sari"], extra='opacity="0.8"'))
        s.ekle(p("bayram_sekeri" if k == 0 else "kurbanlik_koyun", x + 240, 140, h=110))
        s.etiket_bandi(x, 680, 480, 90)
    s.kaydet(yol("V06"))

def V07():  # kandil gecesi: mahyalı, ışıklı cami
    s = Sahne(W, H); s.ekle(gok(W, H, DIN["gece"]), yildizlar(W, 500, 50, 11, 5))
    s.ekle(cami_siluet(800, 860, 560, "#16203A", isik="#FFE38A"), rect0(-5, 855, W + 10, 60, "#16203A"))
    s.kaydet(yol("V07"))

def _ikon(ad):
    return {"koyun": p("kurbanlik_koyun", 400, 470, h=320), "seker": p("bayram_sekeri", 400, 470, h=320),
            "kandil": [rect0(0, 0, LW, LH, DIN["gece"]), cami_siluet(400, 520, 300, "#16203A", "#FFE38A")],
            "minare": [cami_siluet(400, 520, 330, "#D9CDB8"), ses_dalgasi(400 + 0.45 * 330 * 1.4 + 15, 520 - 330 * 0.75, 30, 3, 0)],
            "levha": p("hat_cerceve", 400, 500, h=380), "mushaf": rahle(400, 540, 300)}[ad]
def V08():  # eşleştirme ızgarası: kurban, bayram şekeri, kandil, ezan/minare, levha, rahlede Kur'an
    ic = []
    for ad in ("koyun", "seker", "kandil", "minare", "levha", "mushaf"):
        x = _ikon(ad); ic.append([rect0(0, 0, LW, LH, "#FFFFFF")] + (x if isinstance(x, list) else [x]))
    panel_sahne(f"{KOD}_V08", OUT, ic, cols=3)

def V09():  # olay sırası karışık: [bayram ziyareti: şeker, çay] [arife gecesi hilal] [bayram sabahı cami]; doğru 2-3-1
    a = [rect0(0, 0, LW, LH, "#FFF7E8"), zemin(LW, 480, "#E8D3B0"), masa(400, 600, 600, 220), p("bayram_sekeri", 300, 382, h=130), p("cay_takimi", 520, 382, h=130)]
    b = [rect0(0, 0, LW, LH, DIN["gece"]), yildizlar(LW, 300, 20, 2, 4), hilal(600, 130, 55), cami_siluet(350, 600, 300, "#16203A")]
    c = [rect0(0, 0, LW, LH, SABAH), gunes(130, 120, 50), rect0(0, 500, LW, 100, "#E6E1D6"), p("cami_dis", 420, 510, h=400)]
    panel_sahne(f"{KOD}_V09", OUT, [a, b, c])

def V10():  # tesbih (33 tane) ve seccade
    s = Sahne(W, H); s.ekle(p("seccade", 560, 860, h=760), tesbih(1150, 380, 230))
    s.kaydet(yol("V10"))

def V11():  # Kâbe (hac ve Kurban Bayramı tekbirleri)
    s = Sahne(W, H); s.ekle(gok(W, H, "#F7E8CC"), zemin(W, 760, "#E9E4DA"))
    s.ekle(p("kabe", 800, 790, h=520))
    s.kaydet(yol("V11"))

def V12():  # akış şeması: 3 durum simgesi → boş konuşma kutusu
    s = Sahne(W, 1000)
    durum = [p("kurbanlik_koyun", 260, 290, h=200), cami_siluet(260, 590, 200, "#16203A", "#FFE38A"), p("cami_dis", 260, 900, h=230)]
    for i, d in enumerate(durum):
        y = 90 + i * 310
        s.ekle(rect(80, y, 360, 260, DIN["gece"] if i == 1 else "#F7F7F7", rx=16, sw=3), d)
        s.ekle(ok(480, y + 130, 740, y + 130), soru_kutusu(780, y + 60, 700, 140))
    s.kaydet(yol("V12"))

def V13():  # bayram ikramı: halı üstünde şeker ve çay takımı (salon)
    s = Sahne(W, H); s.ekle(parca("ap_salon", W / 2, H, yukseklik=H))
    s.ekle(masa(700, 880, 500, 200), p("bayram_sekeri", 620, 684, h=130), p("cay_takimi", 800, 684, h=120), p("hurma", 1050, 880, h=80))
    s.kaydet(yol("V13"))

def V14():  # Mevlid: cami içinde rahlede Kur'an, gül
    s = Sahne(W, H); s.ekle(parca("ap_cami_ic", W / 2, H, yukseklik=H))
    s.ekle(rahle(800, 870, 300), vazo_cicek(1050, 870, 200, ("#D9574F", "#E98FA0", "#D9574F")))
    s.kaydet(yol("V14"))

def V15():  # hat levhası yakın plan, tezhip motifleriyle (yazı yeri boş)
    s = Sahne(W, H); s.ekle(rect0(0, 0, W, H, "#F4ECDC"))
    s.ekle(p("hat_cerceve", 800, 820, h=720), p("tezhip_motif", 230, 560, h=280), p("tezhip_motif", 1370, 560, h=280))
    s.kaydet(yol("V15"))

if __name__ == "__main__":
    import inspect
    fns = [v for k, v in sorted(globals().items()) if k.startswith("V") and inspect.isfunction(v)]
    sec = set(sys.argv[1:])
    for fn in fns:
        if not sec or fn.__name__ in sec: fn(); print("ok", fn.__name__)
    kontrol_sayfasi(OUT, [f"{KOD}_{fn.__name__}" for fn in fns], os.path.join(OUT, f"_KONTROL_{KOD}.jpg"))
