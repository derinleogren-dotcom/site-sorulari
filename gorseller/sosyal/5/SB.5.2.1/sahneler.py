"""SB.5.2.1 · Yaşadığı ilin göreceli konumu — haritalar kodla, yazısız (atlas paleti)."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/sosyal")
from harita import *
OUT = os.path.dirname(os.path.abspath(__file__)); K = "SB.5.2.1_"
I = iller()

def V01():  # Türkiye: Konya vurgulu, komşuları sarı
    s = Sahne(1600, 820)
    r = {n: A["komsu"] for n in komsular("Konya")}; r["Konya"] = A["vurgu"]
    turkiye(s, 20, 20, 1560, 700, r)
    s.ekle(pusula_gulu(1480, 120, 60)); s.etiket_bandi(1440, 20, 80, 40).etiket_bandi(20, 730, 1560, 80)
    kaydet(s, OUT, K + "V01")

def V02():  # Kayseri vurgulu, çevresinde 4 boş işaret (yönler)
    s = Sahne(1600, 820); pr = turkiye(s, 20, 20, 1560, 700, {"Kayseri": A["vurgu"]})
    for il in ("Sivas", "Niğde", "Yozgat", "Kahramanmaraş"):
        x, y = pr(*merkez(I[il])); s.ekle(isaret(x, y, 28)); s.etiket_bandi(x - 28, y - 28, 56, 56)
    s.ekle(pusula_gulu(1480, 120, 60))
    kaydet(s, OUT, K + "V02")

def V03():  # Kıyı ili / iç il karşılaştırması: Samsun ve Kırşehir
    s = Sahne(1600, 820); turkiye(s, 20, 20, 1560, 700, {"Samsun": A["vurgu"], "Kırşehir": A["mor"]})
    s.ekle(pusula_gulu(1480, 120, 60)); s.etiket_bandi(20, 730, 1560, 80)
    kaydet(s, OUT, K + "V03")

def V04():  # Ulaşım kavşağı: Ankara merkezli şematik yollar
    s = Sahne(1600, 820); pr = turkiye(s, 20, 20, 1560, 700, {"Ankara": A["vurgu"]}, varsayilan=A["kara"])
    a = pr(*merkez(I["Ankara"]))
    for il in ("İstanbul", "İzmir", "Samsun", "Sivas", "Adana", "Konya"):
        b = pr(*merkez(I[il]))
        s.ekle(f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="{P["kirmizi"]}" stroke-width="7" stroke-linecap="round"/>',
               circle(b[0], b[1], 12, P["beyaz"], sw=3))
    s.ekle(circle(a[0], a[1], 18, P["kirmizi"], sw=3), pusula_gulu(1480, 120, 60))
    s.ekle(parca("otobus", 220, 790, yukseklik=60), parca("tren", 520, 790, yukseklik=55))
    s.etiket_bandi(20, 730, 1560, 80)
    kaydet(s, OUT, K + "V04")

def V05():  # Eskişehir ve komşuları yakın plan, her komşuda boş etiket yeri
    s = Sahne(1400, 1100); ad = "Eskişehir"; km = komsular(ad)
    bb = bbox_of([I[n] for n in km + [ad]])
    pr = Proj(bb, 30, 30, 1340, 1040, pay=0.02)
    g = [rect(30, 30, 1340, 1040, A["kara2"], sw=0)]
    for n, geo in I.items(): g.append(sekil(geo, pr, A["kara2"], sw=1.5))
    renk = [A["komsu"], A["yesil"], A["mavi"], A["pembe"], A["mor"], A["gri"]]
    if kod >= "V24": renk[5] = "#A8DCD1"   # komşu ülke grisiyle karışmasın
    for i, n in enumerate(km): g.append(sekil(I[n], pr, renk[i % 6], sw=2.5))
    g.append(sekil(I[ad], pr, A["vurgu"], sw=3.5))
    s.ekle(kirp("v5", 30, 30, 1340, 1040, "\n".join(g)), cerceve(30, 30, 1340, 1040, renk=P["koyu_gri"], sw=3))
    for n in km + [ad]:
        x, y = pr(*merkez(I[n]))
        if kaydir and n in kaydir: x, y = x + kaydir[n][0], y + kaydir[n][1]
        s.ekle(bos_kutu(x - 80, y - 26, 160, 52, rx=10)); s.etiket_bandi(x - 80, y - 26, 160, 52)
    s.ekle(pusula_gulu(1280, 130, 70))
    kaydet(s, OUT, K + "V05")

def V06():  # Kroki: okulun çevresi (sokaklar kodla, yapılar kütüphaneden)
    s = Sahne(1600, 1200)
    s.ekle(rect(0, 0, 1600, 1200, "#EAF2DF", sw=0))
    for x in (520, 1080): s.ekle(rect(x - 45, 0, 90, 1200, P["yer_gri"], sw=0))
    for y in (400, 820): s.ekle(rect(0, y - 45, 1600, 90, P["yer_gri"], sw=0))
    for x in (520, 1080):
        for y in range(0, 1200, 80): s.ekle(rect(x - 4, y + 10, 8, 40, P["beyaz"], sw=0))
    yapi = [("okul", 800, 330, 230), ("hastane", 250, 330, 230), ("cami_dis", 1290, 330, 240), ("ap_park" and "orman", 250, 760, 200),
            ("muhtarlik", 800, 760, 190), ("market_rafi", 1340, 760, 170), ("kutuphane_bina", 800, 1170, 220), ("itfaiye_bina", 1340, 1170, 220)]
    for ad, x, y, h in yapi: s.ekle(parca(ad, x, y, yukseklik=h))
    s.ekle(pusula_gulu(1535, 112, 45), raptiye_isaret(250, 1100, 90))
    for x0, y0 in ((15, 12), (580, 12), (1140, 12), (15, 457), (580, 457), (1140, 457), (580, 877), (1140, 877)):
        s.ekle(bos_kutu(x0, y0, 210, 50, rx=10)); s.etiket_bandi(x0, y0, 210, 50)
    kaydet(s, OUT, K + "V06")

def V07():  # Pusulayla yön bulan öğrenciler (dağ gezisi)
    s = Sahne(1600, 1000); y = 880
    dizi_sahne(s, "ap_dag", [("ogrt_e_yan_gosteren", 300, 560), ("elif_yan_duz", 620, 420, True), ("pusula", 540, 90, False, y - 220),
                              ("can_on_gosteren", 900, 420), ("harita_rulo", 1080, 120), ("zeynep_yan_egilmis", 1300, 410, True)], y=y)
    kaydet(s, OUT, K + "V07")

def V08():  # Türkiye'de 4 boş işaret (bölgeler farklı) + Ankara noktası
    s = Sahne(1600, 820); pr = turkiye(s, 20, 20, 1560, 700, {"Ankara": A["vurgu"]})
    for il in ("Edirne", "Trabzon", "Antalya", "Van"):
        x, y = pr(*merkez(I[il])); s.ekle(isaret(x, y, 28)); s.etiket_bandi(x - 28, y - 28, 56, 56)
    s.ekle(pusula_gulu(1480, 120, 60))
    kaydet(s, OUT, K + "V08")

def V09():  # Üç il silueti yan yana (Trabzon, Erzurum, Antalya) + Türkiye'deki yerleri küçük haritada
    s = Sahne(1600, 1000); renk = [A["mavi"], A["komsu"], A["yesil"]]
    for i, il in enumerate(("Trabzon", "Erzurum", "Antalya")):
        x = 40 + i * 520
        pr = Proj(bbox_of([I[il]]), x, 40, 480, 480, pay=0.06)
        s.ekle(rect(x, 40, 480, 480, P["beyaz"], rx=16, sw=3), sekil(I[il], pr, renk[i], sw=3))
        s.ekle(circle(x + 40, 80, 26, P["beyaz"], sw=3))
    turkiye(s, 300, 560, 1000, 420, {"Trabzon": A["mavi"], "Erzurum": A["komsu"], "Antalya": A["yesil"]}, sw=1.2)
    kaydet(s, OUT, K + "V09")

def V10():  # Defter (belge): sol sayfada il çizimi, sağda boş satırlar
    s = Sahne(1600, 1050)
    s.ekle(rect(60, 60, 1480, 930, P["beyaz"], rx=20, sw=4), line(800, 60, 800, 990, sw=4))
    for i in range(14): s.ekle(line(860, 160 + i * 58, 1480, 160 + i * 58, sw=2, color=P["acik_mavi"]))
    for i in range(12): s.ekle(circle(800, 110 + i * 75, 10, P["acik_gri"], sw=2))
    ad = "Bursa"; km = komsular(ad)
    pr = Proj(bbox_of([I[n] for n in km + [ad]]), 100, 100, 660, 850, pay=0.03)
    for n in km: s.ekle(sekil(I[n], pr, A["kara"], sw=2))
    s.ekle(sekil(I[ad], pr, A["vurgu"], sw=3), pusula_gulu(700, 160, 45))
    s.etiket_bandi(860, 120, 620, 830)
    kaydet(s, OUT, K + "V10")

def V11():  # Göreceli konum kartı: merkezde il, çevresinde özellik ikonları ve oklar
    s = Sahne(1600, 1200); cx, cy = 800, 600; ad = "Samsun"
    pr = Proj(bbox_of([I[ad]]), cx - 260, cy - 220, 520, 440, pay=0.02)
    s.ekle(rect(cx - 280, cy - 240, 560, 480, A["kara"], rx=20, sw=3), sekil(I[ad], pr, A["vurgu"], sw=3))
    ik = [(300, 220, "gemi", A["deniz"]), (1300, 220, "dag", A["yesil"]), (300, 980, "ucak", P["acik_gri"]),
          (1300, 980, "tren", A["komsu"]), (800, 120, "akarsu", A["mavi"])]
    for x, y, a, d in ik:
        s.ekle(ok(cx + (x - cx) * 0.36, cy + (y - cy) * 0.42, x + (cx - x) * 0.22, y + (cy - y) * 0.22, k=7))
        s.ekle(daire_ikon(x, y, 110, a, d)); s.etiket_bandi(x - 110, y + 120, 220, 60)
    kaydet(s, OUT, K + "V11")

def V12():  # Yolculuk güzergâhı: Ankara → Samsun, geçilen iller işaretli
    s = Sahne(1600, 820)
    yol_il = ["Ankara", "Kırıkkale", "Çorum", "Amasya", "Samsun"]
    pr = turkiye(s, 20, 20, 1560, 700, {n: A["komsu"] for n in yol_il[1:-1]} | {"Ankara": A["vurgu"], "Samsun": A["mavi"]})
    pts = [pr(*merkez(I[n])) for n in yol_il]
    s.ekle(f'<polyline points="{" ".join(f"{f(x)},{f(y)}" for x, y in pts)}" fill="none" stroke="{P["kirmizi"]}" stroke-width="7" stroke-dasharray="18 10" stroke-linecap="round"/>')
    for i, (x, y) in enumerate(pts): s.ekle(isaret(x, y, 20, P["beyaz"]))
    s.ekle(parca("otobus", pts[0][0] - 80, pts[0][1] + 70, yukseklik=55), pusula_gulu(1480, 120, 60))
    kaydet(s, OUT, K + "V12")

def V13():  # Sınıfta Türkiye haritası önünde öğretmen ve öğrenciler
    s = Sahne(1600, 1000); y = 880
    panel(s, 0, 0, 1600, 900, [], arka="ap_sinif")
    turkiye(s, 380, 90, 760, 330, {"Konya": A["vurgu"]}, sw=1)
    s.ekle(parca("ogrt_k_yan_gosteren", 250, y, yukseklik=600), parca("ali_yan_oturan", 900, y, yukseklik=400, ayna=True),
           parca("defne_yan_oturan", 1150, y, yukseklik=400, ayna=True), parca("emre_yan_yukari", 1420, y, yukseklik=460, ayna=True))
    for x in (250, 900, 1150, 1420): s.etiket_bandi(x - 85, 910, 170, 80)
    kaydet(s, OUT, K + "V13")

def V14():  # Dört il kutusu: vurgulu il + yalnız bir komşusu, eşleştirme (hangisi gerçekten komşu)
    s = Sahne(1600, 1150)
    ciftler = [("Konya", "Karaman"), ("Konya", "Adana"), ("Konya", "Aksaray"), ("Konya", "Kütahya")]
    for i, (a, b) in enumerate(ciftler):
        x = 30 + (i % 2) * 790; yy = 30 + (i // 2) * 560
        bb = bbox_of([I[a], I[b]] + [I[n] for n in komsular(a)])
        pr = Proj(bb, x, yy, 750, 500, pay=0.04)
        g = [rect(x, yy, 750, 500, A["deniz"], sw=0)] + [sekil(geo, pr, A["kara"], sw=1.2) for geo in I.values()]
        g += [sekil(I[a], pr, A["vurgu"], sw=2.5), sekil(I[b], pr, A["komsu"], sw=2.5)]
        s.ekle(kirp(f"c{i}", x, yy, 750, 500, "\n".join(g)), cerceve(x, yy, 750, 500, renk=P["koyu_gri"], sw=3), circle(x + 40, yy + 40, 26, P["beyaz"], sw=3))
    kaydet(s, OUT, K + "V14")

# ---- 2. tur (soru yazımı sırasında eklendi) ----
_VG = [(42.28, 38.50), (42.40, 38.66), (42.50, 38.76), (42.73, 38.81), (42.95, 38.84), (43.15, 38.93), (43.36, 39.03), (43.47, 38.92),
       (43.40, 38.80), (43.28, 38.70), (43.36, 38.55), (43.30, 38.45), (43.18, 38.36), (43.08, 38.30), (42.90, 38.35), (42.70, 38.32),
       (42.50, 38.38), (42.35, 38.43)]
def _chaikin(p, n=3):
    for _ in range(n):
        q = []
        for i in range(len(p)):
            a, b = p[i], p[(i + 1) % len(p)]
            q += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]), (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
        p = q
    return p
VAN_GOLU = [list(c) for c in _chaikin(_VG)]

def _yakin(ad, kod, deniz_ad=None, gol=None, kaydir=None):
    """İl ve komşuları yakın plan; her ilde boş kutu (bant sırası: komsular(ad) alfabetik + ad)."""
    s = Sahne(1400, 1100); km = komsular(ad)
    bb = bbox_of([I[n] for n in km + [ad]])
    pr = Proj(bb, 30, 30, 1340, 1040, pay=0.02)
    g = [rect(30, 30, 1340, 1040, A["deniz"], sw=0)]
    for n in ("Greece", "Bulgaria", "Georgia", "Armenia", "Azerbaijan", "Iran", "Iraq", "Syria", "Cyprus", "N. Cyprus"):
        if n in ulkeler(): g.append(sekil(ulkeler()[n], pr, A["gri"], sw=1.2))
    for n, geo in I.items(): g.append(sekil(geo, pr, A["kara2"], sw=1.5))
    renk = [A["komsu"], A["yesil"], A["mavi"], A["pembe"], A["mor"], A["gri"]]
    if kod >= "V24": renk[5] = "#A8DCD1"   # komşu ülke grisiyle karışmasın
    for i, n in enumerate(km): g.append(sekil(I[n], pr, renk[i % 6], sw=2.5))
    g.append(sekil(I[ad], pr, A["vurgu"], sw=3.5))
    if gol: g.append(sekil({"type": "Polygon", "coordinates": [list(gol) + [gol[0]]]}, pr, A["deniz"], sw=2))
    s.ekle(kirp("v" + kod, 30, 30, 1340, 1040, "\n".join(g)), cerceve(30, 30, 1340, 1040, renk=P["koyu_gri"], sw=3))
    for n in km + [ad]:
        x, y = pr(*merkez(I[n]))
        if kaydir and n in kaydir: x, y = x + kaydir[n][0], y + kaydir[n][1]
        s.ekle(bos_kutu(x - 80, y - 26, 160, 52, rx=10)); s.etiket_bandi(x - 80, y - 26, 160, 52)
    s.ekle(pusula_gulu(1280, 150, 70))
    kaydet(s, OUT, K + kod)

def V15(): _yakin("Samsun", "V15")      # Samsun ve 5 komşusu, kuzeyde Karadeniz
def V16(): _yakin("Kayseri", "V16")     # Kayseri ve komşuları
def V17(): _yakin("Konya", "V17")       # Konya ve 9 komşusu
def V18(): _yakin("Trabzon", "V18")     # Trabzon ve komşuları, kuzeyde Karadeniz

def _isaretli(vurgu, iller_, kod):
    s = Sahne(1600, 820); pr = turkiye(s, 20, 20, 1560, 700, {vurgu: A["vurgu"]})
    for il in iller_:
        x, y = pr(*merkez(I[il])); s.ekle(isaret(x, y, 28)); s.etiket_bandi(x - 28, y - 28, 56, 56)
    s.ekle(pusula_gulu(1480, 120, 60)); s.etiket_bandi(20, 730, 1560, 80)
    kaydet(s, OUT, K + kod)

def V19(): _isaretli("Kayseri", ("Trabzon", "İzmir", "Hatay", "Van"), "V19")          # Kayseri'ye göre 4 il
def V20(): _isaretli("Eskişehir", ("İstanbul", "Antalya", "Samsun", "Diyarbakır"), "V20")  # Eskişehir'e göre 4 il

def V21():  # Denizlere göre konum: Trabzon, Antalya, İzmir kıyı; Eskişehir iç (renkli, numara daireli)
    s = Sahne(1600, 820)
    pr = turkiye(s, 20, 20, 1560, 700, {"Trabzon": A["mavi"], "Antalya": A["yesil"], "İzmir": A["mor"], "Eskişehir": A["vurgu"]})
    for il in ("Trabzon", "Antalya", "İzmir", "Eskişehir"):
        x, y = pr(*merkez(I[il])); s.ekle(isaret(x, y, 26)); s.etiket_bandi(x - 26, y - 26, 52, 52)
    s.ekle(pusula_gulu(1480, 120, 60)); s.etiket_bandi(20, 730, 1560, 80)
    kaydet(s, OUT, K + "V21")

def V22():  # Eskişehir göreceli konum kartı: merkezde il, çevrede ikonlar (tren, uçak, akarsu, kitap/üniversite, dağ)
    s = Sahne(1600, 1200); cx, cy = 800, 600; ad = "Eskişehir"
    pr = Proj(bbox_of([I[ad]]), cx - 260, cy - 220, 520, 440, pay=0.02)
    s.ekle(rect(cx - 280, cy - 240, 560, 480, A["kara"], rx=20, sw=3), sekil(I[ad], pr, A["vurgu"], sw=3))
    ik = [(300, 220, "tren", A["komsu"]), (1300, 220, "akarsu", A["mavi"]), (300, 980, "ucak", P["acik_gri"]),
          (1300, 980, "kitap_yigini", A["yesil"]), (800, 120, "dag", A["deniz"])]
    for x, y, a, d in ik:
        s.ekle(ok(cx + (x - cx) * 0.36, cy + (y - cy) * 0.42, x + (cx - x) * 0.22, y + (cy - y) * 0.22, k=7))
        s.ekle(daire_ikon(x, y, 110, a, d)); s.etiket_bandi(x - 110, y + 120, 220, 60)
    kaydet(s, OUT, K + "V22")

def V23():  # Bursa vurgulu Türkiye: Marmara kıyısı, komşular sarı
    s = Sahne(1600, 820)
    r = {n: A["komsu"] for n in komsular("Bursa")}; r["Bursa"] = A["vurgu"]
    turkiye(s, 20, 20, 1560, 700, r); s.ekle(pusula_gulu(1480, 120, 60)); s.etiket_bandi(20, 730, 1560, 80)
    kaydet(s, OUT, K + "V23")

def V24(): _yakin("İzmir", "V24")       # İzmir ve 3 komşusu, batıda Ege Denizi
def V25(): _yakin("Antalya", "V25")     # Antalya ve 6 komşusu, güneyde Akdeniz
def V26(): _yakin("Erzurum", "V26")     # Erzurum ve 9 komşusu, kıyısı yok
def V27(): _yakin("Mersin", "V27")      # Mersin ve 5 komşusu, Akdeniz
def V28(): _yakin("Edirne", "V28")      # Edirne ve 3 komşusu, batısı sınır
def V29(): _yakin("Van", "V29", gol=VAN_GOLU, kaydir={"Van": (150, 120), "Bitlis": (-90, 50)})         # Van ve 5 komşusu, doğusu sınır
def V30(): _isaretli("Antalya", ("Edirne", "Sinop", "Van", "İzmir"), "V30")   # Antalya'ya göre 4 il
def V31(): _isaretli("Erzurum", ("İstanbul", "Adana", "Trabzon", "Hakkari"), "V31")  # Erzurum'a göre 4 il

if __name__ == "__main__":
    for a in (sys.argv[1:] or [f"V{i:02d}" for i in range(1, 15)]): globals()[a]()
