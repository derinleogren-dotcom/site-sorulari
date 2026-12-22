#!/usr/bin/env python3
"""Görselleri boş basılmış PDF'leri, sorular.json ve SVG'lerden yeniden basar.

Kullanım: python3 yeniden_bas.py liste.txt [-j 6]
liste.txt: her satırda yeniden basılacak bir PDF yolu (repo köküne göre).
- SVG görseller cairosvg ile PNG'ye çevrilir (Chrome, <img> içindeki SVG'nin bağlantılı PNG'sini açmaz).
- Dosya adında 'cozumlu' ya da 'cevapli' geçiyorsa --cozumlu basılır.
- İnkılap 2. ünitede OYSS-cozumlu.pdf, setin acik_uclu maddelerinden basılır (eskiden testin kopyasıydı).
"""
import json, os, re, subprocess, sys, tempfile, shutil, copy
from multiprocessing import Pool
import cairosvg
from PIL import Image

A = "/mnt/project-files/sayfa_duzeni/kod/a_duzeni.py"

def hale(m):
    """cairosvg paint-order bilmez, beyaz hale yazıyı örter: haleyi ve yazıyı ayrı çizer."""
    if "paint-order" not in m.group(1): return m.group(0)
    a = re.sub(r'\s(?:paint-order|stroke[\w-]*)="[^"]*"', "", m.group(1))
    a = re.sub(r"(?:paint-order|stroke[\w-]*)\s*:[^;\"]*;?", "", a)
    return m.group(0) + f"<text{a}>{m.group(2)}</text>"

def bas(pdf):
    pdf = os.path.abspath(pdf); kl = os.path.dirname(pdf)
    if not os.path.exists(os.path.join(kl, "sorular.json")):   # Din 5-8: PDF kazanım klasöründe, JSON test/ ya da oyss/ altında
        kl = os.path.join(kl, "oyss" if "_OYSS_" in os.path.basename(pdf) else "test")
    d = json.load(open(os.path.join(kl, "sorular.json"))); d = copy.deepcopy(d)
    t = tempfile.mkdtemp()
    try:
        au = d.pop("acik_uclu", None)
        if au and os.path.basename(pdf) == "OYSS-cozumlu.pdf":   # İnkılap 2. ünite: OYSS dosyası setin açık uçlu maddeleri
            for j, x in enumerate(au, 1): x["no"] = j
            d["sorular"] = au; d["sinav_profili"] = "OYSS ortak"; d["baslik"] = d.get("baslik", "").replace("Site Testi", "OYSS")
        uzun = False   # dik şema varsa görsel yüksekliği sınırı açılır; yoksa yazıları sütunda okunmayacak kadar küçülür
        for i, q in enumerate(d["sorular"]):
            g = q.get("gorsel")
            if not g: continue
            src = os.path.join(kl, g)
            if g.endswith(".svg"):
                out = os.path.join(t, f"g{i}.png")
                ham = open(src, encoding="utf-8").read()
                sv = re.sub(r"<text([^>]*)>(.*?)</text>", hale, ham, flags=re.S)
                cairosvg.svg2png(bytestring=sv.encode(), url=src, write_to=out, output_width=1400, unsafe=True, background_color="white")
                im = Image.open(out).convert("RGB")
                if "<image" in ham:   # fotoğraflı SVG: PNG kalırsa PDF 4 kat büyüyor
                    out = out[:-3] + "jpg"; im.save(out, quality=88)
                else: im.convert("P", palette=Image.ADAPTIVE, colors=128).save(out)
                q["gorsel"] = out
            else:
                q["gorsel"] = src
                with Image.open(src) as im: uzun |= im.height > .82 * im.width
        sj = os.path.join(t, "sorular.json"); json.dump(d, open(sj, "w"), ensure_ascii=False)
        hp = os.path.join(t, "a.html"); ad = os.path.basename(pdf).lower(); coz = "cozumlu" in ad or "cevapli" in ad
        r = subprocess.run(["python3", A, sj, "--html", "-o", hp] + (["--cozumlu"] if coz else []), capture_output=True, text=True)
        if r.returncode: return (pdf, "HTML " + r.stderr[-300:])
        h = open(hp).read().replace("await Promise.all([...document.images].map(i=>i.decode().catch(()=>0)));", "")
        if uzun: h = h.replace("max-height:62mm", "max-height:92mm")
        open(hp, "w").write(h)
        tmp = os.path.join(t, "o.pdf")
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files",
                        "--no-pdf-header-footer", "--virtual-time-budget=20000", f"--user-data-dir={t}/ud", f"--print-to-pdf={tmp}",
                        "file://" + hp], capture_output=True, text=True, timeout=300)
        if not os.path.exists(tmp) or os.path.getsize(tmp) < 5000: return (pdf, "PDF yok")
        shutil.move(tmp, pdf); return (pdf, "ok")
    except Exception as e:
        return (pdf, "HATA " + repr(e)[:300])
    finally:
        shutil.rmtree(t, ignore_errors=True)

if __name__ == "__main__":
    liste = [l.strip() for l in open(sys.argv[1]) if l.strip()]
    j = int(sys.argv[sys.argv.index("-j") + 1]) if "-j" in sys.argv else 4
    with Pool(j) as p:
        for k, (f, s) in enumerate(p.imap_unordered(bas, liste), 1):
            print(k, s, f, flush=True)
