#!/usr/bin/env python3
"""İnkılap 8, 2. ünite: setlerdeki açık uçlu maddeleri kazanım başına A, B, C OYSS dosyası olarak basar.
Kullanım: python3 inkilap2_oyss_bas.py [ITA821 …] [-j 3]
Çıktı: ortaokul_havuz/inkilap/ITA82_havuz/<KAZANIM>/oyss/8_<KAZANIM>_Yazili[_B|_C]_OYSS-(ogrenci|cozumlu).pdf
Maddeler setlerden sırayla üç dosyaya dağıtılır; çözümlü baskıda puanlama kutusu da vardır."""
import copy, glob, html, json, os, re, shutil, subprocess, sys, tempfile
from multiprocessing import Pool
import cairosvg
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yeniden_bas import A, hale

KOK = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ortaokul_havuz/inkilap/ITA82_havuz")
e = lambda s: html.escape(s.replace("**", ""), quote=False)


def gorsel(src, o):
    if src.endswith(".svg"):
        sv = re.sub(r"<text([^>]*)>(.*?)</text>", hale, open(src, encoding="utf-8").read(), flags=re.S)
        cairosvg.svg2png(bytestring=sv.encode(), url=src, write_to=o + "h.png", output_width=1400, unsafe=True, background_color="white"); src = o + "h.png"
    im = Image.open(src)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA"); z = Image.new("RGB", im.size, "white"); z.paste(im, mask=im.split()[3]); im = z
    im = im.convert("RGB"); im.thumbnail((1400, 1400)); im.save(o + ".jpg", quality=90, subsampling=0); im.quantize(128).save(o + ".png")
    return min((o + ".jpg", o + ".png"), key=os.path.getsize), im.height > .82 * im.width


def bas(k):
    maddeler = []
    for f in sorted(glob.glob(f"{KOK}/{k}/setler/*/sorular.json")):
        d = json.load(open(f, encoding="utf-8"))
        for q in d.get("acik_uclu") or []:
            q = copy.deepcopy(q); q["_kl"] = os.path.dirname(f); maddeler.append(q)
    kod, ad = d["baslik"].split(" · ")[:2]; os.makedirs(f"{KOK}/{k}/oyss", exist_ok=True); son = []
    for i, harf in enumerate("ABC"):
        t = tempfile.mkdtemp(); ms = maddeler[i::3]; kutu = []; uzun = False
        for j, q in enumerate(ms, 1):
            q["no"] = j
            if q.get("gorsel"): q["gorsel"], u = gorsel(os.path.join(q["_kl"], q["gorsel"]), f"{t}/g{j}"); uzun |= u
            for p in q["parts"]:
                p["label"] = p["label"].rstrip(")"); u = p["puanlama"]; ks = re.sub(r"^(Y?\d+(\.\d+)*\.?\s*)?KISM[İI] PUAN[^:]*:\s*", "", u["kismi"])
                kutu.append(f'<div class="beklenen" style="font-size:7.9pt"><b>Tam ({p["puan"]} p):</b> beklenen cevap. <b>Kısmi:</b> {e(ks)} <b>Sıfır:</b> {e(u["sifir"])}</div>')
        s = {x: v for x, v in d.items() if not isinstance(v, list)}; s.pop("set_no", None)
        s.update(baslik=f"{kod} · {ad} · OYSS havuzu {harf} ({len(ms)} madde)", sinav_profili="ortak sınav", set_no=harf, sorular=ms)
        json.dump(s, open(f"{t}/s.json", "w"), ensure_ascii=False)
        for tur in ("ogrenci", "cozumlu"):
            subprocess.run([sys.executable, A, f"{t}/s.json", "--html", "-o", f"{t}/a.html"] + (["--cozumlu"] if tur == "cozumlu" else []), check=True, capture_output=True)
            h = open(f"{t}/a.html", encoding="utf-8").read().replace("await Promise.all([...document.images].map(i=>i.decode().catch(()=>0)));", "")
            if uzun: h = h.replace("max-height:62mm", "max-height:92mm")
            if tur == "cozumlu":
                it = iter(kutu); h, n = re.subn(r'<div class="beklenen"><b>Beklenen cevap:</b>.*?</div>', lambda m: m.group(0) + next(it), h, flags=re.S); assert n == len(kutu)
            open(f"{t}/a.html", "w", encoding="utf-8").write(h)
            hedef = f"{KOK}/{k}/oyss/8_{k}_Yazili{'' if harf == 'A' else '_' + harf}_OYSS-{tur}.pdf"
            subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--no-pdf-header-footer",
                            "--virtual-time-budget=20000", f"--user-data-dir={t}/ud", f"--print-to-pdf={t}/o.pdf", f"file://{t}/a.html"], capture_output=True, timeout=300)
            assert os.path.getsize(f"{t}/o.pdf") > 5000; shutil.move(f"{t}/o.pdf", hedef); son.append(f"{harf} {tur} {len(ms)} madde {os.path.getsize(hedef) // 1024} KB")
        shutil.rmtree(t, ignore_errors=True)
    return k, son


if __name__ == "__main__":
    a = sys.argv[1:]; j = 3
    if "-j" in a: i = a.index("-j"); j = int(a[i + 1]); del a[i:i + 2]
    with Pool(j) as p:
        for r in p.imap_unordered(bas, a or [f"ITA82{i}" for i in range(1, 9)]): print(*r, flush=True)
