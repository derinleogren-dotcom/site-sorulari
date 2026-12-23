"""python3 pdf_listesi.py — görselleri tamamlanmış ama PDF'i sorular.json'dan eski olan (ya da --hepsi: tamamlanmış bütün) setlerin PDF yollarını yazar."""
import sys, os, glob, subprocess
from ortak import *; from denet import SOS, INK
def t(p): return int(subprocess.run(["git", "log", "-1", "--format=%ct", "--", p], capture_output=True, text=True, cwd=KOK).stdout or 0)
deg = set(subprocess.run(["git", "status", "--porcelain", "-uall"], capture_output=True, text=True, cwd=KOK).stdout.split())
for k in SOS + INK:
    for a, y in setler(k):
        if any(s.get("gorsel_bekleyen") for _, s in sorular(oku(y))): continue
        r = os.path.relpath(y, KOK)
        if a[0] == "O" and not glob.glob(os.path.dirname(y) + "/*.pdf"): print(os.path.dirname(y) + "/OYSS-cozumlu.pdf")   # hiç basılmamış OYSS
        for p in glob.glob(os.path.dirname(y) + "/*.pdf"):
            q = os.path.relpath(p, KOK)
            if "--hepsi" in sys.argv or (q not in deg and (r in deg or t(r) > t(q))): print(p)
