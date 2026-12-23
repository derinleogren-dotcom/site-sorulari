#!/usr/bin/env python3
"""Etkinlikleri basmadan önce ve sonra denetler: python3 etkinlik_denet.py [KOD …]. Çıktı metni, görev sayısı, seçenekli soru, emir sayısı, sayfa sayısı ve benzer yönergeler."""
import difflib, glob, json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H); sys.path.insert(0, H)
import cizim
from etkinlik_bas import C, O, KS, KOK
F = sorted(glob.glob(f"{H}/etkinlik/*.py")); T = {}
for f in F:
    g = {"C": C, "O": O, "K": cizim, "KS": KS, "KOK": KOK}; 
    try: exec(compile(open(f).read(), f, "exec"), g); T[os.path.basename(f)[:-3]] = g["E"]
    except Exception as x: print("okunamadı", f, x)
ist = sys.argv[1:] or list(T); n = 0
def h(k, *a):
    global n; n += 1; print("!!", k, *a)
duz = lambda s: re.sub("<[^>]+>", "", s)
kok = [(k, duz(g[1])) for k, e in T.items() for g in e["gorevler"]]
for k in ist:
    e = T[k]; d = f"{R}/{'8' if k.startswith('M.') else k.split('.')[1]}_sinif/{k}"; c = (json.load(open(f"{d}/test/sorular.json"))["sorular"][0].get("ogrenme_ciktisi") or "").split(" ", 1)[-1]
    if e["kod"] != k: h(k, "kod dosya adıyla aynı değil")
    if c and e["cikti"] != c: h(k, "çıktı metni farklı; beklenen:", c)
    if not 3 <= len(e["gorevler"]) <= 7: h(k, "görev sayısı", len(e["gorevler"]))
    if e["tur"].startswith("Karar") and not e.get("puanlama"): h(k, "dereceli puanlama yok")
    if not any("Olası yanılgılar" in b for b, _ in e["ogretmen"]): h(k, "yanılgı bölümü yok")
    for i, (et, ky, bl, cv) in enumerate(e["gorevler"], 1):
        m = str(bl) + ky
        if re.search(r"\bA\) .*\bB\) ", m): h(k, i, "seçenekli soru")
        if len(re.findall(r"(?:ınız|iniz|unuz|ünüz)\b[.,]? ?", ky)) > 3: h(k, i, "çok emir", ky[:60])
        if not cv and not any(isinstance(z, C) for b in bl if b[0] == "tablo" for r in b[2] for z in r) and "DEĞERLENDİR" not in et: h(k, i, "cevap yok")
        for k2, y2 in kok:
            if k2 != k and difflib.SequenceMatcher(None, duz(ky), y2).ratio() > .82 and "DEĞERLENDİR" not in et: h(k, i, "benzer yönerge", k2, y2[:60])
    for ad, enc in (("ogrenci", 2), ("ogretmen", 3)):
        p = f"{d}/etkinlik/etkinlik-{ad}.pdf"
        if os.path.exists(p):
            s = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", p], capture_output=True, text=True).stdout)[1])
            if s > enc: h(k, ad, "sayfa sayısı", s)
            if ad == "ogrenci":
                y = [float(m) for m in re.findall(r'yMax="([\d.]+)"', subprocess.run(["pdftotext", "-bbox", "-f", str(s), "-l", str(s), p, "-"], capture_output=True, text=True).stdout) if float(m) < 790]
                if y and max(y) < 440: h(k, "son sayfa yarı boş", round(max(y) / 842, 2))
adlar = [e["ad"] for e in T.values()]
for a in {a for a in adlar if adlar.count(a) > 1}: h(a, "aynı ad iki etkinlikte")
print(len(ist), "etkinlik,", n, "bulgu")
