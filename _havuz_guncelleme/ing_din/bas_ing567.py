#!/usr/bin/env python3
"""İngilizce 5-7 test ve OYSS PDF'lerini basar (PDF'ler depoya girmez).
python3 bas_ing567.py CIKTI_KLASORU [birim …] [-j 4]
Görseller, sayfada en çok 62 mm yer kapladığı için 1200 piksele küçültülür; yoksa birim PDF'i 5 MB'ı buluyor."""
import glob, json, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

BURA = os.path.dirname(os.path.abspath(__file__)); KOK = os.path.join(os.path.dirname(os.path.dirname(BURA)), "ortaokul_ingilizce")
A = "/mnt/project-files/sayfa_duzeni/kod/a_duzeni.py"
SET = {"5_sinif": {"test": "test/sorular.json", "oyss": "oyss/sorular.json"}, "6_sinif": {"site": "site.json", "oyss": "oyss.json"}, "7_sinif": {"site": "site.json", "oyss": "oyss.json"}}


def duzen(klasor):
    """a_duzeni.py'nin kopyası: "**Can:** …" ile başlayan paragrafı soru cümlesi sanıp kalan her şeyi koyu basan kalıp daraltılır."""
    s = open(A, encoding="utf-8").read(); eski = 'r"<p><b>(.*?)</b></p>"'; assert s.count(eski) == 1
    y = os.path.join(klasor, "a_duzeni.py"); open(y, "w", encoding="utf-8").write(s.replace("Path(__file__).resolve().parent", f"Path({os.path.dirname(A)!r})").replace(eski, 'r"<p><b>((?:(?!</?b>|</?p>).)*)</b></p>"')); return y


def sade(q):
    q["kok"] = re.sub(r"^\*\*(I|II|III|IV|V|VI)\.\*\*\s+", r"\1. ", q.get("kok", ""), flags=re.M)   # öncül satırı
    b = q.get("belge")
    if b and b.get("satirlar"): b["satirlar"] = [s[1] if isinstance(s, list) and not s[0] else s for s in b["satirlar"]]


def bas(is_):
    js, taban = is_; t = tempfile.mkdtemp()
    try:
        d = json.load(open(js))
        for i, q in enumerate(d["sorular"]):
            sade(q)
            if not q.get("gorsel"): continue
            im = Image.open(os.path.join(os.path.dirname(js), q["gorsel"])); o = os.path.join(t, f"g{i}")
            if im.mode in ("RGBA", "LA", "P"):
                im = im.convert("RGBA"); z = Image.new("RGB", im.size, "white"); z.paste(im, mask=im.split()[3]); im = z
            im = im.convert("RGB"); im.thumbnail((1200, 1200), Image.LANCZOS)
            im.save(o + ".jpg", quality=88, subsampling=0)
            im.quantize(128).save(o + ".png", optimize=True)   # düz çizimde PNG küçük, resimde JPG
            q["gorsel"] = min((o + ".jpg", o + ".png"), key=os.path.getsize)
        sj = os.path.join(t, "s.json"); json.dump(d, open(sj, "w"), ensure_ascii=False); son = []
        for ek, coz in (("ogrenci", []), ("cozumlu", ["--cozumlu"])):
            hp = os.path.join(t, ek + ".html"); pdf = f"{taban}-{ek}.pdf"
            r = subprocess.run([sys.executable, DUZEN, sj, "--html", "-o", hp] + coz, capture_output=True, text=True)
            if r.returncode: return f"HATA {pdf} {r.stderr[-300:]}"
            subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--no-pdf-header-footer",
                            "--virtual-time-budget=20000", f"--user-data-dir={t}/ud", f"--print-to-pdf={pdf}", "file://" + hp], capture_output=True, timeout=300)
            if not os.path.exists(pdf) or os.path.getsize(pdf) < 5000: return f"HATA {pdf} basılmadı"
            son.append(os.path.getsize(pdf) // 1024)
        return f"ok {os.path.basename(taban)} {son} KB"
    except Exception as e: return f"HATA {taban} {e!r}"
    finally: shutil.rmtree(t, ignore_errors=True)


if __name__ == "__main__":
    a = sys.argv[1:]; j = 4
    if "-j" in a: i = a.index("-j"); j = int(a[i + 1]); del a[i:i + 2]
    isler = []
    for sinif, setler in SET.items():
        for yol in sorted(glob.glob(f"{KOK}/{sinif}/*/")):
            b = os.path.basename(yol[:-1])
            if b.startswith("_") or (a[1:] and b not in a[1:]): continue
            os.makedirs(f"{a[0]}/{sinif[0]}. sınıf", exist_ok=True)
            isler += [(yol + js, f"{a[0]}/{sinif[0]}. sınıf/{b}_{ad}") for ad, js in setler.items()]
    gecici = tempfile.mkdtemp(); DUZEN = duzen(gecici)
    with ThreadPoolExecutor(j) as p: s = list(p.map(bas, isler))
    shutil.rmtree(gecici); print("\n".join(s)); print(len(s), "set,", sum(x.startswith("HATA") for x in s), "hata"); sys.exit(any(x.startswith("HATA") for x in s))
