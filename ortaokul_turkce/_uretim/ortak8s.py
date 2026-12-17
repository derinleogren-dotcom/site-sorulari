"""8. sınıf (T.8.x.y kodları) için ortak5 yamaları: görsel yolu gorseller/turkce/8/T.8.x.y/T8_x_y_Vnn.png."""
import sys, os; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
import ortak5, gorsel_bag
from ortak5 import *
_b = gorsel_bag.bagla
def _on(kaz): p = kaz.split("."); return f"T8_{p[2]}_{p[3]}"
def bagla(kaz, v, set_klasor, etiket=True, adlar=None, kareler=None):
    from PIL import Image
    src = f"/mnt/project-files/gorseller/turkce/8/{kaz}/{_on(kaz)}_{v}.png"
    if not os.path.exists(src): src = src.replace("/mnt/project-files/gorseller", "/home/user/yerel_gorsel")
    os.makedirs(os.path.join(set_klasor, "gorseller"), exist_ok=True)
    ad = f"{_on(kaz)}_{v}.png"; Image.open(src).convert("RGB").save(os.path.join(set_klasor, "gorseller", ad), optimize=True)
    return f"gorseller/{ad}"
def cizim(kaz, v, tarif):
    return {"tur": "resim", "tarif": tarif, "durum": "cizildi", "cizen": "vektorkit (karma yol)", "kaynak": f"gorseller/turkce/8/{kaz}/{_on(kaz)}_{v}.png"}
ortak5.bagla = bagla; ortak5.cizim = cizim; gorsel_bag.bagla = bagla
def plan(K):
    import re; t = open(f"/mnt/project-files/gorseller/turkce/8/{K}/GORSEL_PLANI.md").read()
    return {m.group(1): m.group(2).strip() for m in re.finditer(r"^\| T8_\d+_\d+_(V\d+) \| ([^|]+)", t, re.M)}
R = "Görseli inceleyiniz.\n\n"
def betim(K, ek=None):
    d = {k: "Görsel: " + v.rstrip(". ") + ".\n\n" for k, v in plan(K).items()}
    for k, v in (ek or {}).items(): d[k] = "Görsel: " + v + "\n\n"
    return d
def yapici(K, ILKE, beceri, D, V):
    def q(z, kal, v, metin, kok_, o, veri, c, mantik, tur="görselli", **k):
        return Q(z, [tur] + kal, "grafik" if tur == "grafikli" else "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri=beceri, mantik=mantik, **k, **V(v))
    def t(z, kal, kok_, o, veri, c, mantik, **k):
        return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri=beceri, mantik=mantik, **k)
    return q, t
