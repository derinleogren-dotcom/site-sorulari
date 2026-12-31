#!/usr/bin/env python3
"""Fen 5-6 oyss_cozumlu.pdf dosyalarını oyss.json'dan, puanlama kutularıyla basar.
Kullanım: python3 fen_oyss_bas.py KLASÖR…   (KLASÖR: içinde oyss.json olan kazanım klasörü)"""
import html, json, os, re, shutil, subprocess, sys, tempfile
from PIL import Image

A = "/mnt/project-files/sayfa_duzeni/kod/a_duzeni.py"
e = lambda s: html.escape(re.sub(r"\*\*", "", s or ""), quote=False)

for kl in map(os.path.abspath, sys.argv[1:]):
    d = json.load(open(f"{kl}/oyss.json", encoding="utf-8")); t = tempfile.mkdtemp(); kutu = []
    for i, q in enumerate(d["sorular"]):
        for p in q["parts"]:
            u = p["puanlama"]
            kutu.append(f'<div class="beklenen" style="font-size:7.9pt"><b>Tam ({p["puan"]} p):</b> beklenen cevap. <b>Kısmi:</b> {e(u["kismi"])} <b>Sıfır:</b> {e(u["sifir"])}</div>')
        if q.get("gorsel"):   # 1400 pikselden büyük görsel PDF'i şişirir
            im = Image.open(f'{kl}/{q["gorsel"]}'); im.thumbnail((1400, 1400)); im = im.convert("RGB"); o = f"{t}/g{i}"
            im.save(o + ".jpg", quality=90, subsampling=0); im.quantize(256).save(o + ".png")
            q["gorsel"] = min((o + ".jpg", o + ".png"), key=os.path.getsize)
    json.dump(d, open(f"{t}/s.json", "w"), ensure_ascii=False)
    subprocess.run([sys.executable, A, f"{t}/s.json", "--html", "--cozumlu", "-o", f"{t}/a.html"], check=True, capture_output=True)
    h = open(f"{t}/a.html", encoding="utf-8").read(); sira = iter(kutu)
    h, n = re.subn(r'<div class="beklenen"><b>Beklenen cevap:</b>.*?</div>', lambda m: m.group(0) + next(sira), h, flags=re.S)
    assert n == len(kutu), (n, len(kutu))
    open(f"{t}/a.html", "w", encoding="utf-8").write(h)
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--no-pdf-header-footer",
                    "--virtual-time-budget=20000", f"--user-data-dir={t}/ud", f"--print-to-pdf={t}/o.pdf", f"file://{t}/a.html"], capture_output=True, timeout=300)
    shutil.move(f"{t}/o.pdf", f"{kl}/oyss_cozumlu.pdf"); shutil.rmtree(t, ignore_errors=True); print("ok", kl)
