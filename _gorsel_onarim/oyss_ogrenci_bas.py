#!/usr/bin/env python3
"""OYSS öğrenci PDF'lerini (cevapsız, yanıt alanlı) basar.
Kullanım: python3 oyss_ogrenci_bas.py [-j 4] KLASÖR…
Klasörde oyss.json varsa (Fen) çıktı oyss_ogrenci.pdf, sorular.json varsa (Sosyal) OYSS-ogrenci.pdf olur."""
import json, os, shutil, subprocess, sys, tempfile
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yeniden_bas import A
from inkilap2_oyss_bas import gorsel


def bas(kl):
    fen = os.path.exists(f"{kl}/oyss.json"); d = json.load(open(f"{kl}/{'oyss' if fen else 'sorular'}.json", encoding="utf-8")); t = tempfile.mkdtemp(); uzun = False
    for i, q in enumerate(d["sorular"]):
        for x in [q] + q["parts"]:   # cevap taşıyan alanlar öğrenci baskısına hiç girmez
            for k in ("beklenen", "puanlama", "sonuc", "ilke", "veri", "kaynak", "duzeltme_nedeni"): x.pop(k, None)
        if q.get("gorsel"): q["gorsel"], u = gorsel(f'{kl}/{q["gorsel"]}', f"{t}/g{i}"); uzun |= u
    json.dump(d, open(f"{t}/s.json", "w"), ensure_ascii=False)
    r = subprocess.run([sys.executable, A, f"{t}/s.json", "--html", "-o", f"{t}/a.html"], capture_output=True, text=True)
    if r.returncode: return kl, "HATA " + r.stderr[-300:]
    h = open(f"{t}/a.html", encoding="utf-8").read().replace("await Promise.all([...document.images].map(i=>i.decode().catch(()=>0)));", "")
    if uzun: h = h.replace("max-height:62mm", "max-height:92mm")
    open(f"{t}/a.html", "w", encoding="utf-8").write(h)
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--no-pdf-header-footer",
                    "--virtual-time-budget=20000", f"--user-data-dir={t}/ud", f"--print-to-pdf={t}/o.pdf", f"file://{t}/a.html"], capture_output=True, timeout=300)
    if not os.path.exists(f"{t}/o.pdf") or os.path.getsize(f"{t}/o.pdf") < 5000: return kl, "HATA basılmadı"
    shutil.move(f"{t}/o.pdf", f"{kl}/{'oyss_ogrenci' if fen else 'OYSS-ogrenci'}.pdf"); shutil.rmtree(t, ignore_errors=True); return kl, "ok"


if __name__ == "__main__":
    a = sys.argv[1:]; j = 4
    if "-j" in a: i = a.index("-j"); j = int(a[i + 1]); del a[i:i + 2]
    with Pool(j) as p: s = list(p.imap_unordered(bas, [os.path.abspath(x) for x in a]))
    print(*[x for x in s if x[1] != "ok"], sep="\n"); print(sum(x[1] == "ok" for x in s), "ok"); sys.exit(any(x[1] != "ok" for x in s))
