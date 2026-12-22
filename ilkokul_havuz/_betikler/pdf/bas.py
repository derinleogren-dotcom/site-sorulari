#!/usr/bin/env python3
"""İlkokul havuzunun PDF'lerini A düzeniyle toplu basar (tek açık Chromium, en çok 2 paralel sayfa).

  python3 bas.py 3 4                 sınıfların bütün setleri
  python3 bas.py <klasör> [...]      bir set, kazanım, ders ya da sınıf klasörü
  --yeni      yalnız PDF'i eksik olan ya da sorusu/görseli PDF'ten sonra değişen setler
Set başına <kod>_test_ogrenci.pdf / _test_cozumlu.pdf ya da <kod>_OYSS_ogrenci.pdf / _OYSS_cozumlu.pdf yazar.
Görseller en çok 900 px'e (1-2. sınıfta 1150 px) indirilip önbellekte JPEG olur. Eski adlı PDF'ler silinmez, listelenir.
"""
import hashlib, json, os, subprocess, sys, tempfile, threading
from concurrent.futures import Future, ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageChops

import a_duzeni as A
from yaziboyu import x_orani

HAVUZ = Path(__file__).resolve().parents[2]
ONBELLEK = Path(os.environ.get("PDF_ONBELLEK", "/tmp/ilkokul_pdf_onbellek"))
ONBELLEK.mkdir(parents=True, exist_ok=True)


def kucult(yol, en, kal=80):
    """Beyaz kenarı kırpar, küçültür, JPEG (4:4:4) yapar; (yol, yazı oranı) döndürür. SVG'ye dokunmaz.
    Yazısı küçük görsel sayfada geniş basılacağı için 1250 px'e kadar bırakılır."""
    yol = Path(yol).resolve()
    if yol.suffix.lower() == ".svg":
        return yol, 0
    st = yol.stat()
    hedef = ONBELLEK / (hashlib.md5(f"{yol}|{st.st_mtime_ns}|{st.st_size}|{en}|{kal}|v8".encode()).hexdigest() + ".jpg")
    yan = hedef.with_suffix(".x")
    if not yan.exists():
        im = Image.open(yol)
        if im.mode != "RGB":
            im = im.convert("RGBA"); z = Image.new("RGB", im.size, "white"); z.paste(im, mask=im.getchannel("A")); im = z
        fark = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 10 else 0)
        kutu = fark.getbbox()
        if kutu:
            pay = round(im.width * .008)
            im = im.crop((max(0, kutu[0] - pay), max(0, kutu[1] - pay), min(im.width, kutu[2] + pay), min(im.height, kutu[3] + pay)))
        x = x_orani(im) or 0
        if x and x * 80 < A.X_EN_AZ: en = max(en, 1250) if kal > 55 else 1000
        im.thumbnail((en, en * 1.3), Image.LANCZOS)
        g = hedef.with_suffix(f".{threading.get_ident()}.tmp")
        im.save(g, "JPEG", quality=kal, subsampling=0, optimize=True); os.replace(g, hedef)
        yan.write_text(f"{x:.5f}")
    return hedef, float(yan.read_text())


class Tarayici:
    def __init__(s):
        s.p = subprocess.Popen(["node", str(Path(__file__).with_name("sunucu.mjs"))], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)
        assert s.p.stdout.readline().strip() == "READY"
        s.is_, s.n, s.k = {}, 0, threading.Lock()
        threading.Thread(target=s.oku, daemon=True).start()

    def oku(s):
        for l in s.p.stdout:
            y = json.loads(l); s.is_.pop(y["no"]).set_result(y)
        for f in list(s.is_.values()): f.set_result({"hata": "tarayıcı kapandı"})

    def bas(s, html, pdf):
        f = Future()
        with s.k:
            s.n += 1; s.is_[str(s.n)] = f
            s.p.stdin.write(f"{s.n}\t{Path(html).as_uri()}\t{pdf}\n")
        y = f.result(timeout=300)
        if "hata" in y: raise RuntimeError(y["hata"])
        return y["rapor"]


def adlar(js):
    tur, kod = js.parent.name, js.parent.parent.name
    return {coz: js.parent / f"{kod}_{tur}_{'cozumlu' if coz else 'ogrenci'}.pdf" for coz in (False, True)}


def gorseller(d, js):
    return [js.parent / g for q in d["sorular"] for g in ([q["gorsel"]] if isinstance(q.get("gorsel"), str) else q.get("gorsel") or [])]


def set_bas(js, T, yalniz_yeni, gecici):
    d = json.loads(js.read_text(encoding="utf-8")); ad = adlar(js); g = gorseller(d, js)
    uy = [f"görsel dosyası yok: {x.name}" for x in g if not x.exists()]
    if yalniz_yeni and all(p.exists() for p in ad.values()):
        en_yeni = max(x.stat().st_mtime for x in [js] + g if x.exists())
        if en_yeni < min(p.stat().st_mtime for p in ad.values()): return None
    en = 900 if int(d["sinif"]) >= 3 else 1150
    var = {x for x in g if x.exists()}
    en, kal = next((e, k) for e, k in ((en, 80), (en, 68), (en, 56), (en * 4 // 5, 55))
                   if k == 55 or sum(kucult(x, e, k)[0].stat().st_size for x in var) < 2.3e6)   # PDF ~2-3 MB'ı aşmasın
    sonuc = []
    for coz, pdf in ad.items():
        h = A.belge(d, js.parent, coz, gorsel_yolu=lambda x: kucult(x, en, kal))
        kok = gecici / f"{js.parent.parent.name}_{js.parent.name}_{coz}"
        hp = Path(f"{kok}.html"); pp = Path(f"{kok}.pdf")
        hp.write_text(h, encoding="utf-8")
        r = T.bas(hp, pp); hp.unlink()
        yaz = pdf.with_suffix(".pdf.tmp"); yaz.write_bytes(pp.read_bytes()); os.replace(yaz, pdf); pp.unlink()
        mb = pdf.stat().st_size / 1e6
        ek = "çözümlü" if coz else "öğrenci"
        uy += [f"{ek}: {u}" for u in r["uyari"]] + ([f"{ek}: {mb:.1f} MB"] if mb > 3 else [])
        sonuc.append((r["sayfa"], mb))
    return sonuc, uy


def main():
    a = sys.argv[1:]; yeni = "--yeni" in a; a = [x for x in a if x != "--yeni"]
    if not a: raise SystemExit(__doc__)
    setler = set()
    for x in a:
        kokler = [p for p in HAVUZ.glob(f"*/{x}_sinif")] if x.isdigit() else [Path(x).resolve()]
        for k in kokler:
            setler |= {p for p in ([k] if k.is_file() else k.rglob("sorular.json")) if p.parent.name in ("test", "OYSS")}
    setler = sorted(setler); n = mbt = say = hata = atla = 0
    T = Tarayici()
    with tempfile.TemporaryDirectory() as t, ThreadPoolExecutor(2) as hv:
        isler = [(js, hv.submit(set_bas, js, T, yeni, Path(t))) for js in setler]
        for i, (js, f) in enumerate(isler, 1):
            ad = f"{js.parent.parent.name}/{js.parent.name}"
            try:
                s = f.result()
                if s is None: atla += 1; continue
                n += 2; mbt += sum(m for _, m in s[0]); say += sum(x for x, _ in s[0])
                print(f"[{i}/{len(setler)}] {ad}  " + "  ".join(f"{x} s. {m:.1f} MB" for x, m in s[0]), flush=True)
                for u in s[1]: print(f"UYARI {ad} {u}", flush=True)
            except Exception as e:
                hata += 1; print(f"HATA {ad}: {e}", flush=True)
    T.p.stdin.close(); T.p.wait(20)
    for js in setler:
        kal = sorted(p.name for p in js.parent.glob("*.pdf") if p not in adlar(js).values())
        if kal: print(f"KALINTI {js.parent.relative_to(HAVUZ) if js.is_relative_to(HAVUZ) else js.parent}: " + ", ".join(kal))
    print(f"BİTTİ: {n} PDF, {say} sayfa, {mbt:.0f} MB; {atla} set güncel, {hata} hata")


if __name__ == "__main__":
    main()
