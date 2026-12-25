"""SB.6.3.1 · Türkistan'da kurulan ilk Türk devletlerinin medeniyetimize katkıları — görseller (yazısız, gerçek kişi portresi yok)."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
from tarih_ogeleri import stel, ates, kerpic_ev, bugday_demeti
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.6.3.1_"
U = ulkeler()
TURKISTAN = ["Kazakhstan", "Kyrgyzstan", "Uzbekistan", "Turkmenistan", "Tajikistan", "Mongolia"]

def bozkir(s, x, y, w, h, bb=(20, 25, 125, 58), kid="b"):
    pr = Proj(bb, x, y, w, h, pay=0.0); g = [rect(x, y, w, h, A["deniz"], sw=0)]
    for n, geo in U.items():
        b = bbox_of([geo])
        if b[2] > 10 and b[0] < 140 and b[3] > 15 and b[1] < 70:
            g.append(sekil(geo, pr, "#E8C872" if n in TURKISTAN else (A["vurgu"] if n == "Turkey" else A["kara"]), sw=1))
    s.ekle(kirp(f"{kid}{x}{y}", x, y, w, h, "\n".join(g)), cerceve(x, y, w, h, renk=P["koyu_gri"], sw=3))
    return pr

def V01():  # Türkistan (sarı) ve Anadolu, bugünkü sınırlar yok; Orhun vadisi işareti; batıya göç okları
    turkistan = bolge([(50.5, 47.5), (52.5, 42), (53, 38), (58, 36.8), (65, 36.6), (71, 37), (77, 39.5), (83, 41.5), (92, 42), (100, 41.8), (110, 42.5), (117, 46), (116, 50), (107, 51), (98, 51.5), (88, 51), (78, 53.5), (69, 54.5), (60, 52.5), (53, 50.5)], 1.5)
    s = Sahne(1600, 1000); pr = tarihi(s, 20, 20, 1560, 880, (20, 25, 125, 58), [(turkistan, "#E8C872"), (anadolu(), A["vurgu"])], kid="b")
    x0, y0 = pr(102.5, 47.5); s.ekle(isaret(x0, y0, 22, P["kirmizi"]))
    for (a, b), (c, d) in [((95, 45), (60, 46)), ((70, 42), (48, 40)), ((58, 38), (38, 39))]:
        X1, Y1 = pr(a, b); X2, Y2 = pr(c, d); s.ekle(ok(X1, Y1, X2, Y2, P["kirmizi"], 7, 28))
    for lo, la in [(75, 48), (34, 39), (64, 41)]:
        X, Y = pr(lo, la); s.ekle(isaret(X, Y, 22))
    s.ekle(pusula_gulu(1510, 100, 45)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V01")

def runik(x, y, w, h, n=7, renk="#2E3036"):
    """Yazı olmayan, soyut oyma işaretleri (gerçek harf değil)."""
    o = ""; random_ = [0.2, 0.7, 0.4, 0.9, 0.1, 0.6, 0.3, 0.8, 0.5]
    for i in range(n):
        xx = x + i * w / n + w / n / 2
        for j in range(5):
            yy = y + j * h / 5 + 10; r = random_[(i + j) % 9]
            if r < 0.35: o += line(xx, yy, xx, yy + h / 5 - 18, sw=4, color=renk)
            elif r < 0.65: o += f'<path d="M{f(xx-10)},{f(yy)} L{f(xx+10)},{f(yy+(h/5-18)/2)} L{f(xx-10)},{f(yy+h/5-18)}" stroke="{renk}" stroke-width="4" fill="none"/>'
            else: o += f'<path d="M{f(xx)},{f(yy)} L{f(xx)},{f(yy+h/5-18)} M{f(xx)},{f(yy+8)} L{f(xx+12)},{f(yy+18)}" stroke="{renk}" stroke-width="4" fill="none"/>'
    return o

def V02():  # Bozkırda yazıtlı taş anıt (soyut işaretler), öğrenciler inceliyor
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_tarla", [("zeynep_yan_duz", 1150, 420, True), ("ali_on_gosteren", 1380, 430)], y=870,
               ek=[stel(650, 860, 360, 680), f'<g>{runik(500, 420, 300, 330, 6, "#BFC3CA")}</g>'])
    kaydet(s, OUT, K + "V02")

def V03():  # Otağ önünde kurultay: daire şeklinde oturan yetişkinler (gerçek kişi değil)
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_dag", [("sultan_cadiri", 800, 560), ("dede_yan_oturan", 330, 330), ("baba_yan_oturan", 520, 320), ("ciftci_yan_oturan", 1090, 320, True), ("esnaf_yan_oturan", 1280, 330, True)], y=870, bant=False,
               ek=[f'<ellipse cx="800" cy="870" rx="620" ry="40" fill="#C9A877" stroke="{P["kontur"]}" stroke-width="3"/>'])
    s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V03")

def V04():  # Onlu sistem: 1 kutu → 10 → 100 → 1000 (ağaç şeması), en alt boş
    s = Sahne(1600, 1000); cy = [120, 360, 600, 840]
    renk = [P["kirmizi"], P["turuncu"], P["sari"], P["yesil"]]
    s.ekle(rect(740, cy[0] - 60, 120, 120, renk[0], rx=12, sw=3))
    for i in range(10):
        x = 120 + i * 140; s.ekle(line(800, cy[0] + 60, x + 40, cy[1] - 40, sw=2, color=P["gri"]), rect(x, cy[1] - 40, 80, 80, renk[1], rx=10, sw=3))
    for i in range(10):
        x = 140 + i * 140
        for j in range(10): s.ekle(rect(x - 30 + (j % 5) * 14, cy[2] - 30 + (j // 5) * 30, 10, 22, renk[2], sw=1.5))
    s.ekle(bos_kutu(400, cy[3] - 60, 800, 120))
    for k_, y in enumerate(cy): s.etiket_bandi(1480, y - 40, 110, 80) if k_ < 3 else None
    kaydet(s, OUT, K + "V04")

def V05():  # 12 hayvanlı takvim çarkı: 12 dilim, bazılarında hayvan, diğerleri boş
    s = Sahne(1400, 1400); cx = cy = 700; R = 620
    hay = {1: "inek", 7: "koyun", 9: "tavuk", 10: "kopek"}
    renk = ["#FCE8CF", "#E3F1DA", "#DCEBF7", "#F6E1F0"]
    for i in range(12):
        a0 = math.radians(-90 + i * 30); a1 = math.radians(-60 + i * 30)
        s.ekle(f'<path d="M{cx},{cy} L{f(cx+R*math.cos(a0))},{f(cy+R*math.sin(a0))} A{R},{R} 0 0 1 {f(cx+R*math.cos(a1))},{f(cy+R*math.sin(a1))} Z" fill="{renk[i%4]}" stroke="{P["kontur"]}" stroke-width="3"/>')
        am = math.radians(-75 + i * 30); X, Y = cx + R * 0.68 * math.cos(am), cy + R * 0.68 * math.sin(am)
        if i in hay: s.ekle(parca(hay[i], X, Y, yukseklik=130, capa="merkez"))
        else: s.ekle(circle(X, Y, 40, P["beyaz"], sw=3))
    s.ekle(circle(cx, cy, 150, P["sari"], sw=3), parca("gunes_disk", cx, cy, yukseklik=200, capa="merkez"))
    kaydet(s, OUT, K + "V05")

def V06():  # Önce/sonra: göçebe (çadır, koyun) → yerleşik (kerpiç ev, buğday, kitap)
    s = Sahne(1600, 700)
    panel(s, 20, 20, 770, 520, [k("kamp_cadiri", 250, 470, 200), k("koyun", 520, 480, 110), k("koyun", 650, 490, 100, True)], arka="ap_dag")
    panel(s, 810, 20, 770, 520, [kerpic_ev(80, 470, 300, 220), bugday_demeti(500, 480, 1.2), k("eski_kitap", 650, 480, 110)], arka="ap_tarla")
    s.ekle(ok(760, 280, 840, 280, P["koyu_gri"], 8, 28), circle(65, 65, 28, P["beyaz"], sw=3), circle(855, 65, 28, P["beyaz"], sw=3))
    s.etiket_bandi(20, 560, 770, 120); s.etiket_bandi(810, 560, 770, 120); kaydet(s, OUT, K + "V06")

def baski_blok(x, y, w, h):
    o = rect(x, y, w, h, "#B98E5A", rx=8, sw=3) + rect(x + 14, y + 14, w - 28, h - 28, "#A57A48", rx=4, sw=2)
    for i in range(4):
        for j in range(3): o += rect(x + 30 + j * (w - 60) / 3, y + 30 + i * (h - 60) / 4, (w - 60) / 3 - 14, (h - 60) / 4 - 14, "#8C6239", rx=3, sw=1.5)
    return o
def kagit(x, y, w, h):
    o = rect(x, y, w, h, "#F7F0DC", sw=3)
    for i in range(4):
        for j in range(3): o += rect(x + 30 + j * (w - 60) / 3, y + 30 + i * (h - 60) / 4, (w - 60) / 3 - 14, (h - 60) / 4 - 14, "#3A3A3A", rx=3, sw=0)
    return o

def V07():  # Tahta baskı (matbaa) bloğu → kâğıt baskısı → kitap
    s = Sahne(1600, 700)
    s.ekle(baski_blok(60, 120, 360, 420), ok(450, 330, 600, 330, P["koyu_gri"], 7, 26), kagit(630, 120, 360, 420),
           ok(1020, 330, 1170, 330, P["koyu_gri"], 7, 26), parca("eski_kitap", 1360, 520, yukseklik=360))
    for x in (60, 630, 1190): s.etiket_bandi(x, 580, 360, 90)
    kaydet(s, OUT, K + "V07")

def V08():  # Zaman şeridi: 3 devlet (simge: otağ, yazıtlı taş, kitap); tarih bantları boş
    s = Sahne(1600, 700); y = 380
    s.ekle(ok(60, y, 1560, y, P["koyu_gri"], 8, 30))
    simge = [lambda x: daire_ikon(x, y - 180, 120, "sultan_cadiri", "#FCE8CF"),
             lambda x: circle(x, y - 180, 120, "#E3F1DA", sw=3) + stel(x, y - 85, 110, 200),
             lambda x: daire_ikon(x, y - 180, 120, "eski_kitap", "#DCEBF7")]
    for i, fn in enumerate(simge):
        x = 300 + i * 500; s.ekle(circle(x, y, 18, P["kirmizi"], sw=3), fn(x))
        s.etiket_bandi(x - 150, y + 40, 300, 60); s.etiket_bandi(x - 200, y + 120, 400, 160)
    kaydet(s, OUT, K + "V08")

def V09():  # Katkı tablosu: 3 satır devlet simgesi × 4 sütun alan simgesi; hücreler boş
    s = Sahne(1600, 1100); x0, y0, kw, cw, rh = 40, 30, 300, 310, 250
    sutun = [lambda x, y: circle(x, y, 90, "#F5F5F5", sw=3) + stel(x, y + 75, 80, 150), lambda x, y: daire_ikon(x, y, 90, "sultan_cadiri", "#F5F5F5"),
             lambda x, y: circle(x, y, 90, "#F5F5F5", sw=3) + bugday_demeti(x, y + 60, 0.8), lambda x, y: daire_ikon(x, y, 90, "hali", "#F5F5F5")]
    for j, fn in enumerate(sutun):
        s.ekle(rect(x0 + kw + j * cw, y0, cw, rh, "#FFF6E8", sw=3), fn(x0 + kw + j * cw + cw / 2, y0 + rh / 2))
    for i in range(3):
        yy = y0 + rh * (i + 1); s.ekle(rect(x0, yy, kw, rh, ["#FCE8CF", "#E3F1DA", "#DCEBF7"][i], sw=3), circle(x0 + 60, yy + 60, 28, P["beyaz"], sw=3))
        s.etiket_bandi(x0 + 20, yy + 110, kw - 40, 100)
        for j in range(4): s.ekle(rect(x0 + kw + j * cw, yy, cw, rh, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V09")

def V10():  # Kütüphanede kaynak incelemesi: taş anıt fotoğrafı, kitap, büyüteç
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_kutuphane", [("defne_yan_oturan", 420, 400), ("emre_yan_oturan", 1180, 400, True)], y=880,
               ek=[rect(500, 600, 600, 26, P["ahsap"], rx=6, sw=3), rect(530, 626, 24, 260, P["kahve"], sw=2), rect(1046, 626, 24, 260, P["kahve"], sw=2)])
    s.ekle(cerceve_foto(620, 470, 140, 120, stel(690, 585, 70, 105)), parca("eski_kitap", 880, 605, yukseklik=100), parca("buyutec", 1010, 605, yukseklik=90))
    kaydet(s, OUT, K + "V10")

def V11():  # Sorgulama akışı: merak (büyüteç) → soru (balon) → kaynak (kitap) → bilgi (ampul)
    s = Sahne(1600, 600)
    for i in range(4):
        x = 40 + i * 395
        if i == 1: s.ekle(rect(x, 80, 330, 300, "#E3F1DA", rx=20, sw=3), balon(x + 70, 140, 190, 120, x + 120, 320))
        else: s.ekle(kutu_ikon(x, 80, 330, 300, ["buyutec", None, "eski_kitap", "ampul"][i], ["#FFF2C6", "", "#DCEBF7", "#FCE8CF"][i]))
        if i < 3: s.ekle(ok(x + 335, 230, x + 390, 230, P["koyu_gri"], 6, 20))
        s.etiket_bandi(x, 400, 330, 110)
    kaydet(s, OUT, K + "V11")

def V12():  # Göçebe hayat: bozkırda otağ, çadır, ateş, koyunlar
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_tarla", [("sultan_cadiri", 380, 480), ("kamp_cadiri", 760, 240), ("koyun", 1050, 150), ("koyun", 1220, 140, True), ("inek", 1420, 200, True)], y=870, bant=False,
               ek=[ates(930, 860, 0.8)])
    s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for fn in (V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12):
        try: fn()
        except Exception as e: import traceback; traceback.print_exc(); print("HATA", fn.__name__, e)
