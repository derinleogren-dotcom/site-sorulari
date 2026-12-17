from kit6 import *
# Tema 4 ortak yardımcılar
def evler(adlar, zr="#EAF4E4"):
    n = len(adlar)
    return SC(dict(zemin_renk=zr, nesneler=[(a, (i + 0.5) / n, 0.5, 0.8 / n, "merkez") for i, a in enumerate(adlar)]))
def kisiler(adlar, y=0.8, zr=None):
    n = len(adlar)
    d = dict(kisiler=[(a, p, (i + 0.5) / n, y) for i, (a, p) in enumerate(adlar)])
    d["zemin_renk"] = zr or K.P["acik_gri"]
    return SC(d)
def yer(bg, kisi, ek=None):
    d = dict(bg=bg, kisiler=kisi)
    if ek: d["nesneler"] = ek
    return SC(d)
