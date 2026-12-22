"""python3 bas.py modul [KOD ...]  -> havuz: ../sahne/KOD.jpg, etkinlik: ../etkinlik/gorsel/KOD.jpg (genişlik 1500)"""
import sys, os, re, importlib, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B); sys.dont_write_bytecode = True
import arac
m = importlib.import_module(sys.argv[1]); sec = sys.argv[2:] or list(arac.CIZ); T = tempfile.mkdtemp()


def bas(k):
    w, h, g = arac.CIZ[k]; H = round(h * 1500 / w); f = os.path.join(T, k)
    open(f + ".html", "w", encoding="utf-8").write(f'<meta charset=utf-8><body style="margin:0;background:#fff;overflow:hidden"><svg xmlns="http://www.w3.org/2000/svg" width="1500" height="{H}" viewBox="0 0 {w} {h}" style="display:block" stroke-linejoin="round" stroke-linecap="round">{g}</svg>')
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--hide-scrollbars", f"--user-data-dir={f}_p", f"--window-size=1500,{H+200}", f"--screenshot={f}.png", f"file://{f}.html"], capture_output=True, check=True)
    d = os.path.join(B, "..", "sahne" if re.search(r"_[TO]\d\d$", k) else "etkinlik/gorsel"); os.makedirs(d, exist_ok=True)
    Image.open(f + ".png").convert("RGB").crop((0, 0, 1500, H)).save(os.path.join(d, k + ".jpg"), quality=88)


with ThreadPoolExecutor(4) as ex: list(ex.map(bas, sec))
print(len(sec), "çizim")
