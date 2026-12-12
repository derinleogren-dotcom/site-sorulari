import sys, os, inspect
sys.path.insert(0, "/mnt/project-files/gorseller/din/4")
from _din4 import kontrol_sayfasi
def calistir_hepsi(g, OUT, KOD, argv):
    fns = [v for k, v in sorted(g.items()) if k.startswith("V") and inspect.isfunction(v)]
    sec = set(argv[1:])
    for fn in fns:
        if not sec or fn.__name__ in sec: fn(); print("ok", fn.__name__)
    kontrol_sayfasi(OUT, [f"{KOD}_{fn.__name__}" for fn in fns], os.path.join(OUT, f"_KONTROL_{KOD}.jpg"))
