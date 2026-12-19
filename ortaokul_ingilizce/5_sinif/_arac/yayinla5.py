"""2. aşama yayın: birimi üret, dil/tekrar denetimi yap, sürümü artır, repoya yaz, PDF bas.
python3 yayinla5.py 5_T1_Sozcuk [--yaz] [--pdf]
  --yaz : JSON + gorseller/ repo klasörüne kopyalanır (yoksa yalnız /tmp/ing5_out'a üretir ve denetler)
"""
import os, sys, json, re, shutil, subprocess, collections
os.environ.setdefault("ING5_CIKTI", "/tmp/ing5_out")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
import cerceve as C

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # .../5_sinif
PDF = "/home/user/pdf_out/faz2/ing5/ortaokul_ingilizce/5_sinif"
A = "/mnt/project-files/sayfa_duzeni/kod/a_duzeni.py"
YASAK_ACILIS = re.compile(r"^(look at|listen to|listen|read the|read|look|yukarıdaki|görseldeki|görselde|in the picture|the picture)\b", re.I)


def acilis(k):
    k = re.sub(r"<[^>]+>", "", k).strip()
    w = re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü']+", k)[:2]
    return " ".join(x.lower() for x in w)


def soru_cumlesi(k):
    m = re.findall(r"\*\*(.+?)\*\*", k, re.S)
    s = (m[-1] if m else k.strip().split("\n")[-1])
    s = re.sub(r"<[^>]+>", "", s).lower()
    s = re.sub(r"\b[IVX]+\b|\d+", "#", s)
    return re.sub(r"\s+", " ", s).strip()


def dhash(p, n=16):
    """Küçük gri vektör (96x60); iki görselin farkı = ortalama mutlak fark (0-255)."""
    return np.asarray(Image.open(p).convert("L").resize((240, 150), Image.BILINEAR)).astype(float)


def fark(a, b):
    return float(np.abs(a - b).mean())


def tum_hashler(haric):
    out = {}
    for b in sorted(os.listdir(REPO)):
        if not b.startswith("5_T") or b == haric: continue
        for k in ("test", "oyss"):
            g = os.path.join(REPO, b, k, "gorseller")
            if os.path.isdir(g):
                for f in os.listdir(g): out[f"{b}/{k}/{f}"] = dhash(os.path.join(g, f))
    return out


def dil_denetim(sorular, ad):
    uy = []; n = len(sorular)
    ac = collections.Counter(acilis(q["kok"]) for q in sorular)
    sc = collections.Counter(soru_cumlesi(q["kok"]) for q in sorular)
    lim = max(1, int(n * 0.10))
    for q in sorular:
        if YASAK_ACILIS.match(re.sub(r"<[^>]+>", "", q["kok"]).strip()): uy.append(f"{ad} {q['no']}: yasak açılış «{q['kok'][:40]}»")
    for a, c in ac.items():
        if c > lim: uy.append(f"{ad}: açılış «{a}» {c}/{n}")
    for a, c in sc.items():
        if c > lim and n > 5: uy.append(f"{ad}: soru cümlesi «{a[:60]}» {c}/{n}")
    bg = sum(q["kok"].lower().count("buna göre") for q in sorular)
    if bg > 3: uy.append(f"{ad}: 'Buna göre' {bg}")
    return uy, ac.most_common(1)[0][1] / n


def calis(birim, yaz=False, pdf=False):
    h = C.kur(birim)
    cik = os.path.join(os.environ["ING5_CIKTI"], birim)
    uyari = list(h); oranlar = {}
    eski_hash = tum_hashler(birim)
    yeni = {}
    for k in ("test", "oyss"):
        yj = os.path.join(cik, k, "sorular.json"); ej = os.path.join(REPO, birim, k, "sorular.json")
        Y = json.load(open(yj)); E = json.load(open(ej)) if os.path.exists(ej) else {"sorular": []}
        es = {q["no"]: q for q in E["sorular"]}
        for q in Y["sorular"]:
            o = es.get(q["no"])
            if o:
                alan = ("kok", "secenekler", "cevap", "parts", "ilke", "veri", "sonuc", "celdiriciler")
                degisti = any(json.dumps(q.get(a), ensure_ascii=False) != json.dumps(o.get(a), ensure_ascii=False) for a in alan)
                gd = False
                if q.get("gorsel") and o.get("gorsel"):
                    p1 = os.path.join(cik, k, q["gorsel"]); p2 = os.path.join(REPO, birim, k, o["gorsel"])
                    if os.path.exists(p2):
                        gd = fark(dhash(p1), dhash(p2)) > 2
                        if not gd: shutil.copy(p2, p1)   # görsel aynı: repodaki baytları koru
                elif bool(q.get("gorsel")) != bool(o.get("gorsel")): gd = True
                q["surum"] = o.get("surum", 1) + (1 if (degisti or gd) else 0)
        json.dump(Y, open(yj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        u, oran = dil_denetim(Y["sorular"], k); uyari += u; oranlar[k] = round(oran, 2)
        g = os.path.join(cik, k, "gorseller")
        for f in sorted(os.listdir(g)):
            hh = dhash(os.path.join(g, f)); yeni[f"{k}/{f}"] = hh
    # tekrar: birim içi ve sınıf geneli
    ky = list(yeni)
    for i in range(len(ky)):
        for j in range(i + 1, len(ky)):
            if fark(yeni[ky[i]], yeni[ky[j]]) < 1.5: uyari.append(f"TEKRAR birim içi: {ky[i]} ~ {ky[j]}")
        for e, eh in eski_hash.items():
            if fark(yeni[ky[i]], eh) < 1.5: uyari.append(f"TEKRAR: {ky[i]} ~ {e}")
    print("en sık açılış oranı:", oranlar)
    for u in uyari: print("  !", u)
    if yaz:
        for k in ("test", "oyss"):
            hd = os.path.join(REPO, birim, k)
            if os.path.isdir(os.path.join(hd, "gorseller")): shutil.rmtree(os.path.join(hd, "gorseller"))
            shutil.copytree(os.path.join(cik, k, "gorseller"), os.path.join(hd, "gorseller"))
            shutil.copy(os.path.join(cik, k, "sorular.json"), os.path.join(hd, "sorular.json"))
        print("repoya yazıldı")
    if pdf:
        n = 0
        for k in ("test", "oyss"):
            od = os.path.join(PDF, birim, k); os.makedirs(od, exist_ok=True)
            for coz in (False, True):
                o = os.path.join(od, f"{birim}_{k}-{'cozumlu' if coz else 'ogrenci'}.pdf")
                subprocess.run([sys.executable, A, os.path.join(REPO if yaz else os.environ["ING5_CIKTI"], birim, k, "sorular.json"), "-o", o] + (["--cozumlu"] if coz else []), check=True, capture_output=True)
                n += 1
        print("PDF", n)
    return uyari, oranlar


if __name__ == "__main__":
    calis(sys.argv[1], "--yaz" in sys.argv, "--pdf" in sys.argv)
