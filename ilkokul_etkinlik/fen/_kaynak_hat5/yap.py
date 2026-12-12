#!/usr/bin/env python3
"""src/<KOD>.json (kısa yazım) -> ilkokul_etkinlik/<ders>/<sinif>/<KOD>_E1.json + PDF + önizleme.
Kısa yazım: "@V03" -> o kazanımın görsel yolu; "@F.4.1.1.1/V02" -> başka kazanımın görseli; "@!yol" -> mutlak yol."""
import json, sys, subprocess, re
from PIL import Image
from pathlib import Path
import os
TUR = os.environ.get("TUR", "ogretmen")
P = Path("/mnt/project-files")
def ders_bilgi(kod):
    if kod.startswith("FB.3"): return "fen", 3, P/"gorseller/fen/3"
    if kod.startswith("F.4"): return "fen", 4, P/"gorseller/fen/4"
    if kod.startswith("DKAB.4"): return "din", 4, P/"gorseller/din/4"
def yol(s, kod, kok):
    s = s[1:]
    if s.startswith("!"): return s[1:]
    if "/" in s:
        k, v = s.split("/"); d = ders_bilgi(k)[2] if ders_bilgi(k) else None
        return str(d/k/f"{k}_{v}.png")
    return str(kok/kod/f"{kod}_{s}.png")
def gez(x, kod, kok):
    if isinstance(x, dict):
        return {k: (yol(v, kod, kok) if k in ("gorsel", "yol") and isinstance(v, str) and v.startswith("@") else gez(v, kod, kok)) for k, v in x.items()}
    if isinstance(x, list): return [gez(v, kod, kok) for v in x]
    return x
for a in sys.argv[1:]:
    src = Path(a); d = json.load(open(src)); kod = d["kod"]
    dk, sn, kok = ders_bilgi(kod)
    d = {"ders_kod": dk, "sinif": sn, **d}
    d = gez(d, kod, kok)
    # görsel var mı
    for m in re.findall(r'"(/mnt/project-files/[^"]+\.png)"', json.dumps(d, ensure_ascii=False)):
        if not Path(m).exists(): sys.exit(f"YOK: {m}")
    out = P/"ilkokul_etkinlik"/dk/str(sn); out.mkdir(parents=True, exist_ok=True)
    j = out/f"{kod}_E1.json"; json.dump(d, open(j, "w"), ensure_ascii=False, indent=1)
    r = subprocess.run(["python3", str(P/"ilkokul_etkinlik/_kod/etkinlik.py"), str(j)], capture_output=True, text=True)
    print(r.stdout[-400:], r.stderr[-800:])
    for t in ("ogrenci", "ogretmen"):
        pdf = out/f"{kod}_E1_{t}.pdf"
        n = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
        pg = re.search(r"Pages:\s+(\d+)", n).group(1)
        print(t, pg, "sayfa", round(pdf.stat().st_size/1e6, 2), "MB")
    import glob, tempfile
    def tasma():
      bul=[]
      for t in ("ogrenci","ogretmen"):
        with tempfile.TemporaryDirectory() as td:
            subprocess.run(["pdftoppm","-r","60","-png",str(out/f"{kod}_E1_{t}.pdf"),td+"/p"])
            for i,f in enumerate(sorted(glob.glob(td+"/p*.png"))):
                im=Image.open(f).convert("L"); W,H=im.size; y0,y1=int(H*286.3/297),int(H*289.5/297)
                k=sum(1 for y in range(y0,y1) for x in list(range(int(W*.05),int(W*.40)))+list(range(int(W*.60),int(W*.95))) if im.getpixel((x,y))<200)
                if k>3: bul.append((t,i+1,k))
      return bul
    if tasma():
        print("buyutmesiz yeniden basiliyor")
        subprocess.run(["python3", str(P/"ilkokul_etkinlik/_kod/etkinlik.py"), str(j), "--buyutme-yok"], capture_output=True, text=True)
        for x in tasma(): print("!!! TASMA", *x)
    subprocess.run(["pdftoppm", "-r", "45", "-png", str(out/f"{kod}_E1_{sys.argv[0][-1] if 0 else TUR}.pdf"), f"/home/user/hat5/onz/{kod}"])
    # yan yana birleştir
    ims = [Image.open(p) for p in sorted(Path("/home/user/hat5/onz").glob(f"{kod}-*.png"))]
    W = sum(i.width for i in ims) + 10*(len(ims)-1); H = max(i.height for i in ims)
    c = Image.new("RGB", (W, H), "gray"); x = 0
    for i in ims: c.paste(i, (x, 0)); x += i.width + 10
    c.save(f"/home/user/hat5/onz/{kod}_ON.png")
    for p in Path("/home/user/hat5/onz").glob(f"{kod}-*.png"): p.unlink()
    print("onizleme:", f"/home/user/hat5/onz/{kod}_ON.png")
