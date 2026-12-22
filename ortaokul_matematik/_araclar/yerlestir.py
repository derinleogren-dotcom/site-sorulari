"""Gelen görsel zip'ini setlere koyar: python3 yerlestir.py parti.zip. Yalnız istem listelerindeki adlar alınır, 1000 px'e küçültülür."""
import sys, os, io, json, glob, zipfile
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H))
hedef = {x["ad"]: x["hedef"] for f in glob.glob(f"{H}/istem/*.json") for x in json.load(open(f))}; setler = set()
with zipfile.ZipFile(sys.argv[1]) as z:
    for i in z.infolist():
        ad = os.path.basename(i.filename)
        if ad not in hedef or i.file_size > 30_000_000: print("atlandı", i.filename); continue
        im = Image.open(io.BytesIO(z.read(i))).convert("RGB"); im.thumbnail((1000, 1000)); y = f"{R}/{hedef[ad]}"; os.makedirs(os.path.dirname(y), exist_ok=True)
        im.quantize(128).save(y); setler.add(os.path.dirname(os.path.dirname(y)))
for s in setler:
    d = json.load(open(f"{s}/sorular.json"))
    for q in d["sorular"]:
        if q.get("gorsel_bekleyen") and os.path.exists(f"{s}/{q['gorsel']}"): del q["gorsel_bekleyen"]
    json.dump(d, open(f"{s}/sorular.json", "w"), ensure_ascii=False, indent=1)
print("yerleşti", len(setler), "set")
