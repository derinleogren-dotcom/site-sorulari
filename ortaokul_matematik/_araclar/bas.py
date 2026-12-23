#!/usr/bin/env python3
"""Bir kazanımın dört PDF'ini basar: python3 bas.py M.8.1.3.1 [--taslak]. --taslak: bekleyen görsellerin yerine gri kutu, çıktı /tmp/taslak."""
import json, os, subprocess, sys, tempfile, copy, re, base64
import cairosvg
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = "/mnt/project-files/sayfa_duzeni/kod/a_duzeni.py"
def bas(kod, taslak=False):
    S = "8" if kod.startswith("M.") else kod.split(".")[1]
    for t in ("test", "OYSS"):
        kl = f"{R}/{S}_sinif/{kod}/{t}"; d0 = json.load(open(f"{kl}/sorular.json"))
        with tempfile.TemporaryDirectory() as T:
            for tur in ("ogrenci", "cozumlu"):
                d = copy.deepcopy(d0); eks = []
                for i, q in enumerate(d["sorular"]):
                    g = q.get("gorsel")
                    if not g: continue
                    src = g if g[0] == "/" else f"{kl}/{g}"; out = f"{T}/g{i}.png"
                    if not os.path.exists(src):
                        eks.append(q["no"]); cairosvg.svg2png(bytestring=b'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="240"><rect width="400" height="240" fill="#dde3ea"/></svg>', write_to=out); q["gorsel"] = out
                    elif src.endswith(".svg"):
                        if not os.path.exists(out): cairosvg.svg2png(url=src, write_to=out, output_width=1100)
                        q["gorsel"] = out
                    else: q["gorsel"] = src
                if eks and not taslak: print(kod, t, "bekleyen görsel var, basılmadı", eks); break
                json.dump(d, open(f"{T}/s.json", "w"), ensure_ascii=False); hp = f"{T}/a.html"
                r = subprocess.run(["python3", A, f"{T}/s.json", "--html", "-o", hp] + (["--cozumlu"] if tur == "cozumlu" else []), capture_output=True, text=True)
                if r.returncode: print(kod, t, tur, "HTML", r.stderr[-300:]); continue
                h = open(hp).read().replace("await Promise.all([...document.images].map(i=>i.decode().catch(()=>0)));", ""); open(hp, "w").write(h)
                hedef = f"/tmp/taslak/{kod}" if taslak else kl; os.makedirs(hedef, exist_ok=True); pdf = f"{hedef}/{t}-{tur}.pdf"; tmp = f"{T}/o.pdf"
                subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--no-pdf-header-footer", "--virtual-time-budget=20000", f"--user-data-dir={T}/ud", f"--print-to-pdf={tmp}", "file://" + hp], capture_output=True, timeout=300)
                if os.path.exists(tmp) and os.path.getsize(tmp) > 5000: os.replace(tmp, pdf) if os.stat(T).st_dev == os.stat(hedef).st_dev else subprocess.run(["mv", tmp, pdf]); print("ok", pdf, os.path.getsize(pdf) // 1024, "KB")
                else: print(kod, t, tur, "PDF yok")
if __name__ == "__main__":
    for k in [a for a in sys.argv[1:] if a[0] != "-"]: bas(k, "--taslak" in sys.argv)
