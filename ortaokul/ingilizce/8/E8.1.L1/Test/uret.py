"""8. sınıf · Unit 1 Friendship · E8.1.L1 · 50 soruluk site testi üreticisi.
Görseller: gorseller/ingilizce/8/E8.1.L1 tabanları + etiketle.py ile metin bindirme; grafikler ingkit ile burada çizilir.
Doğru şık hedef harfe yerleştirilir (harf dengesi kodla), çeldirici gerekçeleri harfe eşlenir.
Çalıştır: python3 -I uret.py  →  sorular.json + gorseller/*.png
"""
import sys, os, json, re
sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
from etiketle import etiketle, balon, bant, telefon, kutu
import ingkit as K

BURA = os.path.dirname(os.path.abspath(__file__))
TABAN = "/mnt/project-files/gorseller/ingilizce/8/E8.1.L1/"
GD = os.path.join(BURA, "gorseller")
OC = ("E8.1.L1 Students will be able to understand the specific information in short conversations on everyday topics, "
      "such as accepting and refusing an offer/invitation, apologizing and making simple inquiries.")
B2 = [(0.03, 0.04, 0.36, 0.2), (0.61, 0.04, 0.36, 0.2)]

# Cevap harfleri: 13 A, 13 B, 12 C, 12 D; art arda üç aynı harf yok
HARF = list("BDADBADCABDDADBAABCDBADCACBDACBDBACDABDCDACBACBDAB")


def grafik_cubuk(ad, degerler, ikonlar, maks, izgara, sayilar=True, adlar=None):
    s = K.Sahne(1600, 1000)
    s.ekle(K.ikonlu_cubuk(0, 0, 1600, 1000, degerler, ikonlar, max_deger=maks, izgara=izgara))
    yol = os.path.join(GD, ad); s.kaydet(yol)
    os.remove(yol + ".svg") if os.path.exists(yol + ".svg") else None
    if sayilar:
        gy, gh = 0.05, 0.72
        ek = [kutu(0.0, gy + gh - gh * i / izgara - 0.03, 0.09, 0.06, str(int(maks * i / izgara)), maks=34) for i in range(izgara + 1)]
        n_ = len(degerler); bw = 0.86 / n_
        for i, a in enumerate(adlar or []):
            top_y = gy + gh - gh * degerler[i] / maks
            ek.append(kutu(0.1 + (i + 0.5) * bw - bw / 2, top_y - 0.075, bw, 0.07, a, kalin=True, maks=40))
        etiketle(yol + ".png", yol + ".png", ek)
    return ad + ".png"


def grafik_pasta(ad, degerler, ikonlar, yuzde=True):
    s = K.Sahne(1600, 1000)
    s.ekle(K.pasta(800, 500, 330, degerler, ikonlar))
    yol = os.path.join(GD, ad); s.kaydet(yol)
    os.remove(yol + ".svg") if os.path.exists(yol + ".svg") else None
    if yuzde:
        import math
        top = sum(degerler); a0 = -90; ek = []
        for d in degerler:
            a1 = a0 + 360 * d / top; am = math.radians((a0 + a1) / 2)
            cx, cy = 800 + 200 * math.cos(am), 500 + 200 * math.sin(am)
            ek.append(kutu(cx / 1600 - 0.05, cy / 1000 - 0.04, 0.1, 0.08, f"{round(100 * d / top)}%", kalin=True, maks=40))
            a0 = a1
        etiketle(yol + ".png", yol + ".png", ek)
    return ad + ".png"


def gorsel(no, taban, ogeler=None, **kw):
    ad = f"{no:02d}.png"
    etiketle(TABAN + taban + ".png", os.path.join(GD, ad), ogeler or [], **kw)
    return ad



def sohbet_genis(n, sol_kisi, sag_kisi, mesajlar, renk=None):
    """Geniş mesajlaşma penceresi (baskıda okunur): üstte iki portre, altta sol/sağ balonlar. mesajlar: [("sol"|"sag", metin)]."""
    W, H = 1600, 1000; s = K.Sahne(W, H); P = K.P
    s.ekle(K.rect(20, 20, W - 40, H - 40, "#FFFFFF", rx=30, sw=4), K.rect(20, 20, W - 40, 130, renk or P["acik_mavi"], rx=30, sw=4))
    s.ekle(K.ikon(sol_kisi + "_on_duz")(110, 85, 100), K.ikon(sag_kisi + "_on_duz")(W - 110, 85, 100))
    n_ = len(mesajlar); alan = H - 200; bh = alan / n_ * 0.8; ek = []
    for i, (yan, m) in enumerate(mesajlar):
        y = 175 + i * alan / n_; bw = W * 0.62; x = 60 if yan == "sol" else W - 60 - bw
        s.ekle(K.rect(x, y, bw, bh, "#E6E8EB" if yan == "sol" else "#D3ECC9", rx=26, sw=2.5))
        ek.append(kutu(x / W, y / H, bw / W, bh / H, m, maks=50, ic=0.05))
    yol = os.path.join(GD, f"{n:02d}"); s.kaydet(yol)
    if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
    etiketle(yol + ".png", yol + ".png", ek)
    return f"{n:02d}.png"

S = []   # soru tanımları


def Q(kalip, z, uyaran, kok, dogru, celd, ilke, veri, sonuc, kt="olumlu", g=None, cizim="", beceri="", uzun=False, sutun=None, belge=None, tablo=None, bag=True, metin=None):
    S.append(dict(kalip=kalip, z=z, uyaran=uyaran, kok=kok, dogru=dogru, celd=celd, ilke=ilke, veri=veri, sonuc=sonuc, kt=kt,
                  g=g, cizim=cizim, beceri=beceri, uzun=uzun, sutun=sutun, belge=belge, tablo=tablo, bag=bag, metin=metin))


# ---------------------------------------------------------------- SORULAR
exec(open(os.path.join(BURA, "sorular_metin.py"), encoding="utf-8").read())


def kur():
    assert len(S) == 50, len(S)
    S[24], S[34] = S[34], S[24]   # grafik her 10'luk dilimde
    out = []
    for i, (q, h) in enumerate(zip(S, HARF), 1):
        g = q["g"]
        gad = g(i) if callable(g) else g
        sec = [None] * 4; idx = "ABCD".index(h); sec[idx] = q["dogru"]
        bos = [j for j in range(4) if j != idx]; celd = {}
        for j, (t, n) in zip(bos, q["celd"]):
            sec[j] = t; celd["ABCD"[j]] = n
        kok = re.sub(r"\*\*([A-ZÇĞİÖŞÜ][\w\.' ]{0,14}:)\*\*", r"<i>\1</i>", q["kok"])
        kok = kok.replace("<br><br>", "\n\n").replace("<br>", "\n").replace("\n**", "\n\n**")
        kok = re.sub(r"\n{3,}", "\n\n", kok)
        q["kok"] = kok
        RM = {"I": 1, "II": 2, "III": 3, "IV": 4}
        def deger(t):
            t = str(t).strip("() "); return RM.get(t, int(t) if t.isdigit() else None)
        if all(isinstance(x, str) and deger(x) is not None for x in sec):   # sayısal/Romen şıklar küçükten büyüğe
            sira = sorted(range(4), key=lambda j: deger(sec[j]))
            eski = {"ABCD"[j]: (sec[j], celd.get("ABCD"[j])) for j in range(4)}
            sec = [sec[j] for j in sira]; yeni_celd = {}
            for k, j in enumerate(sira):
                if "ABCD"[j] == h: yeni_h = "ABCD"[k]
                else: yeni_celd["ABCD"[k]] = eski["ABCD"[j]][1]
            h, celd = yeni_h, yeni_celd
        d = dict(no=i, soru_kodu=f"ING8_E811_S{i:02d}", tip=q["kalip"], ogrenme_ciktisi=OC, beceri=q["beceri"], zorluk=q["z"],
                 uyaran=q["uyaran"], uyaranlar=[], baglam=q["bag"], kok_tipi=q["kt"], kok=q["kok"], secenekler=sec, cevap=h,
                 ilke=q["ilke"], veri=q["veri"], sonuc=q["sonuc"], celdiriciler=celd, uzun_sikli=q["uzun"], surum=1)
        if q["sutun"]: d["secenek_sutun"] = q["sutun"]
        if q["belge"]: d["belge"] = q["belge"]
        if q["tablo"]: d["tablo"] = q["tablo"]
        if q["metin"]: d["metin"] = q["metin"]
        if gad:
            d["gorsel"] = "gorseller/" + gad
            d["cizim"] = dict(tur=q["uyaran"], uretici="vektör kit (Gemini parçası + kod)", tarif=q["cizim"], sizdirma="Görselde cevap yazmaz.", durum="cizildi")
        out.append(d)
    json.dump(dict(kademe="ortaokul", ders="İngilizce", ders_kod="ingilizce", sinif=8, program="2018",
                   baslik="Unit 1 · Friendship · Site Testi (50)", sinav_profili="LGS", sorular=out),
              open(os.path.join(BURA, "sorular.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("yazıldı:", len(out))


if __name__ == "__main__":
    kur()
    import subprocess as _sp; _sp.run([sys.executable, "-I", os.path.join(BURA, "..", "..", "_onarim", "faz2.py"), os.path.basename(os.path.dirname(BURA))])  # 2. aşama düzeltmeleri
