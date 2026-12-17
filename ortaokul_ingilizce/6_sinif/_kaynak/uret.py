import sys, runpy
sys.path.insert(0, "/home/user/ing6")
import kit6
for ad in sys.argv[1:]:
    t, grup = ad.split(":")
    runpy.run_path(f"/home/user/ing6/t{t}_{grup.lower()}.py", run_name="icerik")
    kit6.kur(int(t), grup)
