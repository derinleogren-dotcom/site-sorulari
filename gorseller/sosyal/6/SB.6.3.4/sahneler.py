"""SB.6.3.4 · XI-XIII. yy siyasi faaliyetler, askerî mücadeleler ve Anadolu'nun Türkleşmesi — görseller (yazısız, gerçek kişi yok)."""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
from tarih_ogeleri import sikke
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.6.3.4_"
U = ulkeler()
S = {"malazgirt": (42.53, 39.14), "iznik": (29.72, 40.43), "konya": (32.49, 37.87), "miryokefalon": (30.9, 38.1), "kosedag": (38.9, 40.1),
     "kudus": (35.2, 31.8), "istanbul": (28.97, 41.0), "antalya": (30.7, 36.9), "alanya": (32.0, 36.55), "sinop": (35.15, 42.02), "kayseri": (35.48, 38.72),
     "sivas": (37.0, 39.75), "horasan": (59.0, 36.5), "viyana": (16.37, 48.2), "erzurum": (41.27, 39.9)}
BEY = {"Saltuklu": (["Erzurum", "Kars", "Ardahan"], "#9CC3E6"), "Mengücekli": (["Erzincan", "Tunceli", "Gümüşhane"], "#B9D99B"),
       "Danişmendli": (["Sivas", "Tokat", "Amasya", "Kayseri", "Yozgat", "Çorum"], "#F7C948"), "Artuklu": (["Diyarbakır", "Mardin", "Batman", "Siirt"], "#F2B8B0"), "Çaka": (["İzmir"], "#C9B6E4")}

def kilic(x, y, L=160, aci=0, renk="#9AA3AD"):
    return (f'<g transform="rotate({aci} {x} {y})">' + rect(x - 6, y - L, 12, L * 0.8, renk, rx=4, sw=2.5) + rect(x - 30, y - L * 0.2, 60, 12, "#8C6A3E", rx=4, sw=2.5)
            + rect(x - 7, y - L * 0.2 + 12, 14, L * 0.22, "#5B4630", rx=4, sw=2.5) + "</g>")
def capraz_kilic(x, y, L=160): return kilic(x - 30, y + 60, L, 35) + kilic(x + 30, y + 60, L, -35)

def ana(s, x, y, w, h, bb=(25.0, 35.2, 45.2, 42.6), renkler=None, kid="a", cevre=True):
    """Sınırsız Anadolu haritası: bugünkü il ve ülke sınırları çizilmez; renkler = [(alan, renk)]."""
    return tarihi(s, x, y, w, h, bb, renkler or (), kid=kid)

def V01():  # Savaş/olay yerleri: Malazgirt, İznik, Miryokefalon, Kösedağ, Konya (çapraz kılıç = savaş)
    s = Sahne(1600, 1000); pr = ana(s, 20, 20, 1560, 880)
    for ad in ("malazgirt", "miryokefalon", "kosedag"):
        X, Y = pr(*S[ad]); s.ekle(circle(X, Y, 42, P["beyaz"], sw=3), f'<g transform="translate({f(X)},{f(Y)}) scale(0.32) translate({-0},{-0})">' + capraz_kilic(0, -40) + "</g>")
    for ad in ("iznik", "konya"):
        X, Y = pr(*S[ad]); s.ekle(isaret(X, Y, 20, P["sari"]))
    s.ekle(pusula_gulu(1510, 100, 45)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V01")

def V02():  # İlk Türk beylikleri (il bazında yaklaşık bölgeler) + lejant 5 renk
    s = Sahne(1600, 1000); r = [(il_bolgesi(iller_), c) for iller_, c in BEY.values()]
    ana(s, 20, 20, 1560, 820, renkler=r)
    for i, (ad, (_, c)) in enumerate(BEY.items()):
        s.ekle(rect(40 + i * 310, 870, 90, 56, c, rx=8, sw=3)); s.etiket_bandi(140 + i * 310, 870, 190, 56)
    kaydet(s, OUT, K + "V02")

def V03():  # Zaman şeridi: 1071, 1075, 1176, 1243 — simgeler: kılıç, kale (başkent), kılıç, kılıç
    s = Sahne(1600, 760); y = 400
    s.ekle(ok(40, y, 1560, y, P["koyu_gri"], 8, 30))
    for i in range(4):
        x = 220 + i * 370; s.ekle(circle(x, y, 18, P["kirmizi"], sw=3), circle(x, y - 180, 120, ["#FCE8CF", "#E3F1DA", "#FCE8CF", "#DCEBF7"][i], sw=3))
        s.ekle(parca("kale_surlari", x, y - 110, yukseklik=130) if i == 1 else f'<g transform="translate({x},{y-180}) scale(0.55)">' + capraz_kilic(0, -40) + "</g>")
        s.etiket_bandi(x - 110, y + 40, 220, 55); s.etiket_bandi(x - 165, y + 110, 330, 170)
    kaydet(s, OUT, K + "V03")

def genis(s, x, y, w, h, bb, kid, vurgu=None):
    pr = Proj(bb, x, y, w, h, pay=0.0); g = [rect(x, y, w, h, A["deniz"], sw=0)]
    for n, geo in U.items():
        b = bbox_of([geo])
        if b[2] > bb[0] - 10 and b[0] < bb[2] + 10 and b[3] > bb[1] - 10 and b[1] < bb[3] + 10:
            g.append(sekil(geo, pr, (vurgu or {}).get(n, A["kara"]), sw=1))
    s.ekle(kirp(f"{kid}{x}{y}", x, y, w, h, "\n".join(g)), cerceve(x, y, w, h, renk=P["koyu_gri"], sw=3))
    return pr

def V04():  # Haçlı Seferleri güzergâhı: Avrupa → İstanbul → Anadolu → Kudüs
    s = Sahne(1600, 1000); pr = tarihi(s, 20, 20, 1560, 880, (2, 28, 48, 52), [(anadolu(), "#F7D9B5")], kid="h")
    yol_ = [(16.37, 48.2), (20.5, 44.8), (28.97, 41.0), (29.72, 40.43), (32.49, 37.87), (36.2, 36.2), (35.2, 31.8)]
    pts = [pr(*p) for p in yol_]
    s.ekle('<path d="M' + " L".join(f"{f(a)},{f(b)}" for a, b in pts) + f'" stroke="{P["mor"] if "mor" in P else "#7B5EA7"}" stroke-width="7" stroke-dasharray="18 10" fill="none"/>')
    s.ekle(ok(pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1], "#7B5EA7", 7, 28))
    for p in (pts[2], pts[4], pts[6]): s.ekle(isaret(p[0], p[1], 20, P["sari"]))
    s.ekle(pusula_gulu(1510, 100, 45)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V04")

def V05():  # Neden-sonuç: merkezde çapraz kılıç (Malazgirt) → 4 sonuç (göç: çadır, yerleşme: cami, ticaret: kervansaray, boş)
    s = Sahne(1600, 1000); cx, cy = 800, 500
    s.ekle(circle(cx, cy, 150, P["acik_sari"], sw=4), f'<g transform="translate({cx},{cy}) scale(0.9)">' + capraz_kilic(0, -40) + "</g>")
    for (X, Y, ad) in [(250, 200, "kamp_cadiri"), (1350, 200, "cami_dis"), (250, 800, "kervansaray"), (1350, 800, None)]:
        s.ekle(ok(cx + (X - cx) * 0.25, cy + (Y - cy) * 0.35, X + (cx - X) * 0.28, Y + (cy - Y) * 0.4, P["koyu_gri"], 6, 22))
        s.ekle(kutu_ikon(X - 200, Y - 130, 400, 260, ad, "#E3F1DA") if ad else bos_kutu(X - 200, Y - 130, 400, 260))
    kaydet(s, OUT, K + "V05")

def V06():  # Ticaret: Konya-Kayseri-Sivas kervan yolu + Antalya, Alanya, Sinop limanları
    s = Sahne(1600, 1000); pr = ana(s, 20, 20, 1560, 880)
    yol_ = ["antalya", "konya", "kayseri", "sivas", "erzurum"]; pts = [pr(*S[a]) for a in yol_]
    s.ekle('<path d="M' + " L".join(f"{f(a)},{f(b)}" for a, b in pts) + f'" stroke="{P["kirmizi"]}" stroke-width="6" stroke-dasharray="18 10" fill="none"/>')
    X1, Y1 = pr(*S["sivas"]); X2, Y2 = pr(*S["sinop"]); s.ekle(f'<path d="M{f(X1)},{f(Y1)} L{f(X2)},{f(Y2)}" stroke="{P["kirmizi"]}" stroke-width="6" stroke-dasharray="18 10"/>')
    for a, b in zip(pts, pts[1:]): s.ekle(parca("kervansaray", (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 20, yukseklik=55))
    for ad in ("antalya", "alanya", "sinop"):
        X, Y = pr(*S[ad]); s.ekle(parca("gm_kadirga", X + (0 if ad == "sinop" else 10), Y + (-20 if ad == "sinop" else 75), yukseklik=50), isaret(X, Y, 16, P["sari"]))
    s.ekle(pusula_gulu(1510, 100, 45)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V06")

def kale_kod(x, y, w, h):
    t = "#C9BFAF"; o = rect(x - w / 2, y - h * 0.7, w, h * 0.7, t, sw=3)
    for tx in (x - w / 2 - 30, x + w / 2 - 50, x - 40):
        o += rect(tx, y - h, 80, h, "#BDB2A0", sw=3)
        for k_ in range(3): o += rect(tx + 4 + k_ * 26, y - h - 22, 18, 22, "#BDB2A0", sw=2)
    for k_ in range(int(w // 40)): o += rect(x - w / 2 + k_ * 40 + 6, y - h * 0.7 - 20, 24, 20, t, sw=2)
    o += path(f"M{x-45},{y} L{x-45},{y-h*0.35} Q{x},{y-h*0.55} {x+45},{y-h*0.35} L{x+45},{y} Z", "#5B4630", sw=3)
    return o

def V07():  # Kale önünde ordugâh (çadırlar), sancaklar — kişi yok
    s = Sahne(1600, 900)
    ek = [kale_kod(1200, 640, 460, 380)]
    dizi_sahne(s, "ap_dag", [("cadir_karargah", 420, 300), ("cadir_karargah", 700, 240, True), ("sultan_cadiri", 260, 380)], y=860, bant=False, ek=ek)
    for x in (120, 560, 860):
        s.ekle(rect(x - 3, 480, 6, 220, P["koyu_gri"], sw=0), f'<path d="M{x+3},{480} L{x+90},{505} L{x+3},{530} Z" fill="{P["kirmizi"]}" stroke="{P["kontur"]}" stroke-width="2.5"/>')
    s.etiket_bandi(20, 910, 1560, 80) if False else None
    kaydet(s, OUT, K + "V07")

def V08():  # Siyasi / askerî sınıflama: 8 kart + 2 kutu
    s = Sahne(1600, 1200)
    ic = [lambda x, y: capraz_kilic(x, y - 30, 170), lambda x, y: parca("parsomen", x, y + 110, yukseklik=200), lambda x, y: parca("kale_surlari", x, y + 110, yukseklik=190),
          lambda x, y: sikke(x - 40, y, 70) + sikke(x + 60, y + 30, 60, "#C9CCD2"), lambda x, y: parca("cadir_karargah", x, y + 110, yukseklik=170),
          lambda x, y: parca("mektup", x, y + 90, yukseklik=150), lambda x, y: parca("osmanli_gemi", x, y + 110, yukseklik=200) if False else parca("sultan_cadiri", x, y + 110, yukseklik=190),
          lambda x, y: parca("kervansaray", x, y + 100, yukseklik=170)]
    for i, fn in enumerate(ic):
        x = 30 + (i % 4) * 390; y = 30 + (i // 4) * 370
        s.ekle(rect(x, y, 360, 340, P["beyaz"], rx=18, sw=3), fn(x + 180, y + 170), circle(x + 40, y + 40, 24, P["beyaz"], sw=3))
    s.ekle(renkli_kutu(80, 800, 680, 360, "#DCEBF7"), renkli_kutu(840, 800, 680, 360, "#FCE8CF"))
    s.etiket_bandi(100, 810, 640, 60); s.etiket_bandi(860, 810, 640, 60); kaydet(s, OUT, K + "V08")

def V09():  # Türkmen göçü: Horasan'dan Anadolu'ya oklar
    s = Sahne(1600, 900); pr = tarihi(s, 20, 20, 1560, 780, (24, 30, 66, 45), [(anadolu(), "#F7D9B5")], kid="g")
    for (a, b), (c, d) in [((59, 37.5), (52.5, 36.2)), ((52.5, 36.2), (44, 39.5)), ((58, 35.0), (42, 37.3)), ((44, 39.5), (33, 39.5)), ((42, 37.3), (31, 38))]:
        X1, Y1 = pr(a, b); X2, Y2 = pr(c, d); s.ekle(ok(X1, Y1, X2, Y2, P["turuncu"], 9, 32))
    X, Y = pr(*S["horasan"]); s.ekle(isaret(X, Y, 22, P["sari"]))
    X, Y = pr(*S["malazgirt"]); s.ekle(circle(X, Y, 18, P["kirmizi"], sw=3))
    s.etiket_bandi(20, 820, 1560, 70); kaydet(s, OUT, K + "V09")

def V10():  # Başkent değişimi: İznik → Konya (kale simgesi ile)
    s = Sahne(1600, 1000); pr = ana(s, 20, 20, 1560, 880)
    (X1, Y1), (X2, Y2) = pr(*S["iznik"]), pr(*S["konya"])
    s.ekle(f'<path d="M{f(X1)},{f(Y1)} Q{f(X1+120)},{f(Y2-180)} {f(X2)},{f(Y2)}" stroke="{P["kirmizi"]}" stroke-width="7" stroke-dasharray="18 10" fill="none"/>')
    s.ekle(parca("kale_surlari", X1, Y1 - 10, yukseklik=90), parca("kale_surlari", X2, Y2 - 10, yukseklik=90))
    s.ekle(pusula_gulu(1510, 100, 45)); s.etiket_bandi(20, 910, 1560, 80); kaydet(s, OUT, K + "V10")

def V11():  # Moğol baskısı: doğudan Anadolu'ya mor oklar; Kösedağ
    s = Sahne(1600, 900); pr = tarihi(s, 20, 20, 1560, 780, (24, 30, 66, 48), [(anadolu(), "#F7D9B5")], kid="m")
    for (a, b), (c, d) in [((64, 39.5), (54, 36.6)), ((54, 36.6), (46, 38.5)), ((46, 38.5), (39.5, 40.2))]:
        X1, Y1 = pr(a, b); X2, Y2 = pr(c, d); s.ekle(ok(X1, Y1, X2, Y2, "#7B5EA7", 9, 32))
    X, Y = pr(*S["kosedag"]); s.ekle(circle(X, Y, 34, P["beyaz"], sw=3), f'<g transform="translate({f(X)},{f(Y)}) scale(0.26)">' + capraz_kilic(0, -40) + "</g>")
    s.etiket_bandi(20, 820, 1560, 70); kaydet(s, OUT, K + "V11")

def V12():  # Olay tablosu: 4 satır (kılıç/kale simgesi, renkli taraf noktaları), 3 boş sütun
    s = Sahne(1600, 1220); x0, y0, kw, cw, rh = 40, 40, 300, 400, 260
    s.ekle(rect(x0 + kw, y0, cw * 3, 100, "#FFF6E8", sw=3))
    for j in range(3): s.etiket_bandi(x0 + kw + j * cw + 20, y0 + 20, cw - 40, 60)
    for i in range(4):
        yy = y0 + 100 + i * rh
        s.ekle(rect(x0, yy, kw, rh, "#F3F7FA", sw=3))
        s.ekle(parca("kale_surlari", x0 + kw / 2, yy + rh - 40, yukseklik=150) if i == 1 else f'<g transform="translate({x0+kw/2},{yy+rh/2+10}) scale(0.6)">' + capraz_kilic(0, -40) + "</g>")
        for j in range(3): s.ekle(rect(x0 + kw + j * cw, yy, cw, rh, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V12")

if __name__ == "__main__":
    for fn in (V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12):
        try: fn()
        except Exception as e: import traceback; traceback.print_exc(); print("HATA", fn.__name__, e)
