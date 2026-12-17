"""SB.7.1.2 · Özel gereksinimli bireyler için fırsat eşitliği — görseller (yazısız)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.7.1.2_"
MAVI = "#2F6FA8"; SARI = "#F2C230"

def sandalye(x, y, s=1, renk="#3C6E9E"):
    """Boş tekerlekli sandalye (yandan), y = zemin."""
    R = 95 * s; o = ""
    o += f'<path d="M{f(x-40*s)},{f(y-R-150*s)} L{f(x-55*s)},{f(y-R-10*s)} L{f(x+90*s)},{f(y-R-10*s)} L{f(x+120*s)},{f(y-30*s)}" stroke="{P["koyu_gri"]}" stroke-width="{f(10*s)}" fill="none" stroke-linejoin="round"/>'
    o += rect(x - 50 * s, y - R - 40 * s, 140 * s, 30 * s, renk, rx=8 * s, sw=2.5) + rect(x - 52 * s, y - R - 170 * s, 26 * s, 140 * s, renk, rx=8 * s, sw=2.5)
    o += line(x - 40 * s, y - R - 165 * s, x - 75 * s, y - R - 170 * s, sw=10 * s, color=P["koyu_gri"])
    o += circle(x, y - R, R, "none", sw=0) + f'<circle cx="{f(x)}" cy="{f(y-R)}" r="{f(R)}" fill="none" stroke="{P["kontur"]}" stroke-width="{f(12*s)}"/>'
    o += f'<circle cx="{f(x)}" cy="{f(y-R)}" r="{f(R*0.8)}" fill="none" stroke="#9AA3AD" stroke-width="{f(5*s)}"/>' + circle(x, y - R, 10 * s, P["koyu_gri"], sw=0)
    o += circle(x + 120 * s, y - 18 * s, 18 * s, P["koyu_gri"], sw=2)
    return o

def eris_ikon(x, y, r, tur):
    """Düz erişilebilirlik simgeleri (yazısız). tur: sandalye, baston, kulak, braille, asansor, rampa"""
    o = rect(x - r, y - r, 2 * r, 2 * r, MAVI, rx=r * 0.18, sw=3); w = P["beyaz"]; s = r / 100
    if tur == "sandalye":
        o += circle(x - 5 * s, y - 62 * s, 14 * s, w, sw=0)
        o += f'<path d="M{f(x-10*s)},{f(y-40*s)} L{f(x-12*s)},{f(y+5*s)} L{f(x+35*s)},{f(y+5*s)} L{f(x+50*s)},{f(y+45*s)}" stroke="{w}" stroke-width="{f(14*s)}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        o += f'<path d="M{f(x-38*s)},{f(y-8*s)} A{f(42*s)},{f(42*s)} 0 1 0 {f(x+22*s)},{f(y+42*s)}" stroke="{w}" stroke-width="{f(10*s)}" fill="none"/>'
    elif tur == "baston":
        o += circle(x - 10 * s, y - 62 * s, 14 * s, w, sw=0) + f'<path d="M{f(x-10*s)},{f(y-42*s)} L{f(x-14*s)},{f(y+10*s)} L{f(x-30*s)},{f(y+65*s)} M{f(x-14*s)},{f(y+10*s)} L{f(x+5*s)},{f(y+65*s)} M{f(x-10*s)},{f(y-25*s)} L{f(x+20*s)},{f(y-5*s)}" stroke="{w}" stroke-width="{f(12*s)}" fill="none" stroke-linecap="round"/>'
        o += line(x + 20 * s, y - 5 * s, x + 55 * s, y + 70 * s, sw=6 * s, color=w)
    elif tur == "kulak":
        o += f'<path d="M{f(x-10*s)},{f(y+50*s)} C{f(x-60*s)},{f(y+40*s)} {f(x-50*s)},{f(y-70*s)} {f(x+5*s)},{f(y-65*s)} C{f(x+55*s)},{f(y-60*s)} {f(x+45*s)},{f(y)} {f(x+10*s)},{f(y+10*s)} C{f(x-5*s)},{f(y+15*s)} {f(x+5*s)},{f(y+45*s)} {f(x-10*s)},{f(y+50*s)}" stroke="{w}" stroke-width="{f(11*s)}" fill="none"/>'
        o += line(x - 60 * s, y + 60 * s, x + 60 * s, y - 60 * s, sw=10 * s, color=w)
    elif tur == "braille":
        for i in range(2):
            for j in range(3): o += circle(x - 22 * s + i * 44 * s, y - 45 * s + j * 45 * s, 13 * s, w if (i + j) % 2 == 0 or j == 1 else "#5B8EC0", sw=0)
    elif tur == "asansor":
        o += rect(x - 50 * s, y - 60 * s, 100 * s, 120 * s, "none", sw=0) + f'<rect x="{f(x-50*s)}" y="{f(y-60*s)}" width="{f(100*s)}" height="{f(120*s)}" fill="none" stroke="{w}" stroke-width="{f(9*s)}"/>'
        o += f'<path d="M{f(x-20*s)},{f(y-10*s)} L{f(x)},{f(y-40*s)} L{f(x+20*s)},{f(y-10*s)} Z M{f(x-20*s)},{f(y+10*s)} L{f(x)},{f(y+40*s)} L{f(x+20*s)},{f(y+10*s)} Z" fill="{w}"/>'
    elif tur == "rampa":
        o += f'<path d="M{f(x-65*s)},{f(y+50*s)} L{f(x+65*s)},{f(y+50*s)} L{f(x+65*s)},{f(y-20*s)} Z" fill="{w}"/>' + circle(x - 10 * s, y - 50 * s, 13 * s, w, sw=0)
    return o

def merdiven_giris(x, y, rampa=False, serit=False):
    o = ""
    for i in range(4): o += rect(x + i * 40, y - (i + 1) * 30, 300 - i * 40, 30, "#C9C3B8", sw=2.5)
    if rampa:
        o += f'<path d="M{x-420},{y} L{x},{y-120} L{x},{y} Z" fill="#B8B2A6" stroke="{P["kontur"]}" stroke-width="3"/>'
        o += f'<path d="M{x-420},{y-80} L{x},{y-200}" stroke="{P["koyu_gri"]}" stroke-width="8"/>' + "".join(line(x - 420 + i * 105, y - 80 - i * 30, x - 420 + i * 105, y - i * 30, sw=5, color=P["koyu_gri"]) for i in range(5))
    if serit:
        o += rect(x - 420 - 400, y + 10, 400, 50, SARI, sw=2) + "".join(line(x - 800 + i * 40, y + 15, x - 800 + i * 40, y + 55, sw=4, color="#C99A10") for i in range(9))
    return o

def V01():  # Okul girişi önce (yalnız merdiven) / sonra (rampa, tutamak, sarı hissedilebilir şerit)
    s = Sahne(1600, 760)
    panel(s, 20, 20, 770, 560, [k("okul", 385, 420, 380), merdiven_giris(300, 545)], arka="ap_okul_bahce")
    panel(s, 810, 20, 770, 560, [k("gm_okul_rampa", 385, 548, 500)], arka="ap_okul_bahce")
    s.ekle(circle(65, 65, 28, P["beyaz"], sw=3), circle(855, 65, 28, P["beyaz"], sw=3))
    s.etiket_bandi(20, 600, 770, 140); s.etiket_bandi(810, 600, 770, 140); kaydet(s, OUT, K + "V01")

def V02():  # Kaldırımda sarı hissedilebilir yüzey; üzerinde engeller (direk, çöp kutusu) — 3 işaret
    s = Sahne(1600, 900)
    serit = rect(0, 700, 1600, 200, "#D9D4CC", sw=0) + rect(0, 700, 1600, 14, "#B9B2A6", sw=2) + rect(0, 760, 1600, 70, SARI, sw=2) + "".join(line(30 + i * 50, 768, 30 + i * 50, 822, sw=5, color="#C99A10") for i in range(32))
    dizi_sahne(s, "ap_sokak", [("defne_yan_yuruyen", 1350, 420, True)], y=800, bant=False, ek=[serit])
    s.ekle(rect(500, 560, 26, 250, P["koyu_gri"], sw=2), circle(513, 550, 26, P["kirmizi"], sw=2), cop_kutusu(870, 800, "#6FA86F", 1.1))
    for x in (513, 870, 250): s.ekle(isaret(x, 470 if x != 250 else 795, 26))
    s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V02")

def V03():  # Erişilebilirlik simgeleri 6 kart
    s = Sahne(1600, 1150)
    for i, t in enumerate(["sandalye", "baston", "kulak", "braille", "asansor", "rampa"]):
        x = 30 + (i % 3) * 520; y = 30 + (i // 3) * 560
        s.ekle(rect(x, y, 500, 460, P["beyaz"], rx=18, sw=3), eris_ikon(x + 250, y + 230, 150, t), circle(x + 40, y + 40, 24, P["beyaz"], sw=3))
        s.etiket_bandi(x, y + 470, 500, 60)
    kaydet(s, OUT, K + "V03")

def V04():  # Otobüs kapısından açılan rampa, yanında boş tekerlekli sandalye
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_sokak", [("otobus", 560, 400)], y=840, bant=False, ek=[rect(740, 820, 860, 80, "#D9D4CC", sw=0) + rect(740, 820, 860, 12, "#B9B2A6", sw=2)])
    s.ekle(rect(800, 800, 800, 100, "#D9D4CC", sw=0) + rect(800, 800, 800, 12, "#B9B2A6", sw=2), f'<path d="M600,800 L720,800 L820,860 L530,870 Z" fill="#9AA3AD" stroke="{P["kontur"]}" stroke-width="3"/>', sandalye(1300, 840, 1.0), eris_ikon(1460, 200, 70, "sandalye"))
    s.etiket_bandi(20, 910, 1560, 80) if False else None
    kaydet(s, OUT, K + "V04")

def V05():  # Kabartma alfabe kartı: 4 hücre dolu, 2 hücre boş
    s = Sahne(1600, 700); s.ekle(rect(80, 80, 1440, 460, "#F7F0DC", rx=24, sw=3))
    desen = [(1, 0, 0, 0, 0, 0), (1, 1, 0, 0, 0, 0), (1, 0, 0, 1, 0, 0), (1, 0, 0, 1, 1, 0), None, None]
    for c, d in enumerate(desen):
        cx = 220 + c * 230
        s.ekle(rect(cx - 80, 130, 160, 280, P["beyaz"], rx=14, sw=2.5))
        for k_ in range(6):
            i, j = k_ // 3, k_ % 3; X, Y = cx - 30 + i * 60, 190 + j * 80
            s.ekle(circle(X, Y, 20, P["koyu_gri"] if d and d[k_] else "#E6E1D3", sw=2))
        s.etiket_bandi(cx - 90, 440, 180, 70)
    kaydet(s, OUT, K + "V05")

def V06():  # İki okulun erişilebilirlik karşılaştırması: satır simgeleri × 2 sütun (tik/çarpı)
    s = Sahne(1400, 1450); x0, y0, kw, cw, rh = 60, 40, 300, 500, 230
    s.ekle(rect(x0 + kw, y0, cw * 2, 160, "#FFF6E8", sw=3), k("okul", x0 + kw + cw / 2, y0 + 150, 130), k("okul", x0 + kw + cw * 1.5, y0 + 150, 130))
    s.ekle(circle(x0 + kw + 40, y0 + 40, 24, P["beyaz"], sw=3), circle(x0 + kw + cw + 40, y0 + 40, 24, P["beyaz"], sw=3))
    satir = [("rampa", "v", "x"), ("asansor", "v", "v"), ("braille", "x", "v"), ("kulak", "x", "x"), ("sandalye", "v", "x")]
    for i, (t, a, b) in enumerate(satir):
        yy = y0 + 160 + i * rh; s.ekle(rect(x0, yy, kw, rh, P["acik_gri"], sw=3), eris_ikon(x0 + kw / 2, yy + rh / 2, 80, t))
        for j, v in enumerate((a, b)):
            s.ekle(rect(x0 + kw + j * cw, yy, cw, rh, P["beyaz"], sw=3), tik(x0 + kw + j * cw + cw / 2, yy + rh / 2) if v == "v" else carpi(x0 + kw + j * cw + cw / 2, yy + rh / 2))
    kaydet(s, OUT, K + "V06")

def V07():  # Sınıf: sıranın yanında boş tekerlekli sandalye, öğrenciler, geniş geçiş
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_sinif", [("ogrt_e_yan_gosteren", 250, 560), ("zeynep_yan_oturan", 900, 400, True), ("ali_yan_oturan", 1350, 400, True)], y=880)
    s.ekle(sandalye(620, 880, 1.15))
    kaydet(s, OUT, K + "V07")

def V08():  # Fikir panosu: 4 boş yapışkan not, ampul; Can ve Elif
    s = Sahne(1600, 900)
    dizi_sahne(s, "ap_sinif", [("can_on_gosteren", 330, 440), ("elif_yan_duz", 1330, 420, True)], y=880)
    s.ekle(rect(520, 120, 600, 420, "#C9A46A", rx=12, sw=4), rect(545, 145, 550, 370, "#E8D2A6", sw=0), k("ampul", 820, 260, 110))
    for (x, y, c) in [(570, 170, "#FFF2A8"), (930, 170, "#BFE3C0"), (570, 340, "#FCD5CE"), (930, 340, "#CFE3F7")]:
        s.ekle(rect(x, y, 140, 140, c, sw=2.5), raptiye(x + 70, y + 10) if "raptiye" in globals() else "")
    kaydet(s, OUT, K + "V08")

def V09():  # Bina kesiti: merdiven ve asansör boşluğu, girişte rampa; 3 işaret
    s = Sahne(1400, 1100)
    s.ekle(rect(0, 0, 1400, 1100, "#EEF5FA", sw=0), rect(0, 980, 1400, 120, "#CFE3B4", sw=0), rect(300, 180, 800, 800, "#F1E6CC", sw=4))
    for fl in range(1, 4): s.ekle(rect(300, 180 + fl * 200, 800, 16, "#B8AFA0", sw=2))
    for fl in range(4):
        yb = 980 - fl * 200
        for st in range(6): s.ekle(rect(360 + st * 40, yb - (st + 1) * 31, 40, (st + 1) * 31 if st == 5 else 31, "#C9C3B8", sw=1.5))
    s.ekle(rect(850, 180, 200, 800, "#DDE3EA", sw=3), rect(870, 600, 160, 170, "#9AA3AD", sw=3), line(950, 180, 950, 600, sw=3, color=P["koyu_gri"]))
    s.ekle(f'<path d="M1100,980 L1380,980 L1100,920 Z" fill="#B8B2A6" stroke="{P["kontur"]}" stroke-width="3"/>' if False else f'<path d="M30,980 L300,915 L300,980 Z" fill="#B8B2A6" stroke="{P["kontur"]}" stroke-width="3"/>' + rect(305, 790, 80, 125, "#8C6A3E", sw=3) + rect(300, 912, 90, 8, "#9AA3AD", sw=2))
    for (x, y) in [(480, 120), (950, 120), (150, 880)]: s.ekle(isaret(x, y, 30))
    kaydet(s, OUT, K + "V09")

def V10():  # Yaya geçidinde sesli uyarılı trafik ışığı ve hissedilebilir yüzey
    s = Sahne(1600, 900)
    serit = rect(0, 740, 1600, 160, "#D9D4CC", sw=0) + rect(0, 740, 1600, 14, "#B9B2A6", sw=2) + rect(1060, 790, 300, 60, SARI, sw=2) + "".join(line(1080 + i * 40, 796, 1080 + i * 40, 844, sw=4, color="#C99A10") for i in range(7))
    dizi_sahne(s, "ap_sokak", [("trafik_isigi", 1250, 520)], y=800, bant=False, ek=[serit])
    for r in (40, 70, 100): s.ekle(f'<path d="M{1330+r*0.2},{560-r} A{r},{r} 0 0 1 {1330+r*0.2},{560+r}" stroke="{MAVI}" stroke-width="6" fill="none"/>')
    s.ekle(rect(1270, 530, 50, 60, P["koyu_gri"], rx=6, sw=2), isaret(1210, 380, 26), isaret(1430, 560, 26), isaret(1210, 820, 26))
    kaydet(s, OUT, K + "V10")

def V11():  # Farkındalık haftası gönüllü katılımı (1 simge = 5 öğrenci): kitap okuma 4, afiş 3, resim 2,5, birlikte spor 3,5
    s = Sahne(1600, 820)
    piktogram(s, 120, 110, [("kitap_acik", 4), ("pano_bos", 3), ("boya_paleti", 2.5), ("futbol_topu", 3.5)])
    for i in range(4): s.etiket_bandi(1000, 70 + i * 170, 560, 80)
    s.etiket_bandi(20, 740, 1560, 70); kaydet(s, OUT, K + "V11")

def V12():  # Fikir üretme akışı: sorunu fark et (büyüteç) → benzer örnekleri incele (kitap) → fikir üret (ampul) → paylaş (pano)
    s = Sahne(1600, 600)
    for i, ad in enumerate(["buyutec", "kitap_acik", "ampul", "pano_bos"]):
        x = 40 + i * 395; s.ekle(kutu_ikon(x, 80, 330, 300, ad, ["#FFF2C6", "#E3F1DA", "#DCEBF7", "#FCE8CF"][i]))
        if i < 3: s.ekle(ok(x + 335, 230, x + 390, 230, P["koyu_gri"], 6, 20))
        s.etiket_bandi(x, 400, 330, 110)
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for fn in (V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12):
        try: fn()
        except Exception as e: import traceback; traceback.print_exc(); print("HATA", fn.__name__, e)
