"""İngilizce 2-4 etkinlik JSON yardımcıları (Hat 6).

Kullanım: python3 -I <sinif_dosyasi>.py  → ilkokul_etkinlik/ingilizce/<sinif>/<KOD>_E<n>.json yazar.
Görseller gorseller/ingilizce/<sinif>/<ünite>/ altındaki PNG'lerden; kart dizileri panel algılamayla kırpılır.
"""
import json
from pathlib import Path
from functools import lru_cache

KOK = Path("/mnt/project-files")
GOR = KOK / "gorseller/ingilizce"
CIKTI = KOK / "ilkokul_etkinlik/ingilizce"
KAZ = KOK / "ilkokul_havuz/kazanimlar/ilkokul_kazanimlar_2026-27.json"


def yol(sinif, unite, v):
    p = GOR / str(sinif) / unite / f"{unite}_{v}.png"
    assert p.exists(), p
    return str(p)


@lru_cache(None)
def paneller(p):
    from PIL import Image
    import numpy as np
    im = np.asarray(Image.open(p).convert("L")).astype(float)
    h, w = im.shape
    bg = np.median(np.concatenate([im[0], im[-1], im[:, 0], im[:, -1]]))
    diff = np.abs(im - bg) > 12

    def runs(a, n):
        sep = a < 0.01; segs = []; s = None
        for i, v in enumerate(sep):
            if not v and s is None: s = i
            if v and s is not None:
                if i - s > n * 0.05: segs.append((s, i))
                s = None
        if s is not None: segs.append((s, len(sep)))
        return segs
    out = []
    for r0, r1 in runs(diff.mean(1), h):
        for c0, c1 in runs(diff[r0:r1].mean(0), w):
            out.append((c0 / w, r0 / h, c1 / w, r1 / h))
    return tuple(out)


def kart(sinif, unite, v, i, bant=0.0, **k):
    """i. paneli kırp; bant>0 ise panelin altındaki boş etiket bandını kes."""
    p = yol(sinif, unite, v)
    x0, y0, x1, y1 = paneller(p)[i]
    y1 = y1 - (y1 - y0) * bant
    d = {"yol": p, "kirp": [round(x0, 4), round(y0, 4), round(x1, 4), round(y1, 4)]}
    d.update(k)
    return d


def kartlar(sinif, unite, v, idx, bant=0.0, **k):
    return [kart(sinif, unite, v, i, bant, **k) for i in idx]


def cikti(sinif, kodlar):
    """Plandan birebir çıktı metinleri."""
    d = json.loads(KAZ.read_text(encoding="utf-8"))[f"Ingilizce_{sinif}"]
    m = {}
    for h in d["haftalar"]:
        for c in h["ciktilar"]: m.setdefault(c["kod"], c["metin"])
    return [(k, m[k]) for k in kodlar]


def yaz(d):
    sinif = d["sinif"]
    od = CIKTI / str(sinif); od.mkdir(parents=True, exist_ok=True)
    p = od / f'{d["dosya"]}.json'
    d = {k: v for k, v in d.items() if k != "dosya"}
    d.setdefault("ders_kod", "ingilizce")
    for sayfa in d["sayfalar"]:  # üst düzey çizim görevinde cevap iki kez basılmasın (kutu içi + blok)
        for g in sayfa:
            if g["tip"] == "cizim" and g.get("cevap"):
                g["etiket_cevap"] = g.pop("cevap")
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    return p
