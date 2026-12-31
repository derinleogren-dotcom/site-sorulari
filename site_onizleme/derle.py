#!/usr/bin/env python3
"""Soru havuzunu "Soru Havuzu · Test Oluşturucu" sitesine çevirir.

  python3 site_onizleme/derle.py --cikti /tmp/site                     site klasörü (index.html + veri/)
  python3 site_onizleme/derle.py --cikti /tmp/site --tek /tmp/tek      ayrıca sınıf sınıf tek dosyalık sürüm
  ... --hafif /tmp/hafif                                               claude.ai sayfası için 256 MB'ın altında kopya
  ... --grup 5-fen 8-matematik                                         yalnız bu sınıf ve dersler
  ... --ust /yol/revizyon                                              bu klasördeki dosyalar depodakinin yerine geçer
  ... --liste                                                          yalnız gereken görsel yollarını yazar

Kaynak: depodaki sorular.json / site.json / oyss.json dosyaları; her çalıştırmada yeniden okunur.
Görseller git nesnelerinden okunur, küçültülmüş hâlleri --onbellek klasöründe saklanır; ikinci çalıştırma
yalnız değişenleri işler. Görseli olmayan ya da "bekleyen" listesindeki sorular `gb` işaretiyle çıkar.
Gerekenler: Pillow, node + playwright (SVG'leri çizmek için).
"""
import argparse, base64, collections, gzip, hashlib, io, json, multiprocessing, os, re, subprocess, sys, tempfile
from pathlib import Path

BURASI = Path(__file__).resolve().parent
KOK = BURASI.parent
UST = []  # depodan önce bakılan kökler (--ust)
EN, KALITE, PAKET = 640, 60, 6_000_000  # görsel genişliği, webp kalitesi, görsel paketi boyu (base64)
ATLA = re.compile(r"_pilot|ornek_v2|_betikler|_calisma|/etkinlik|^gorseller/|^_|^site_onizleme|_etkinlik/")
DERS = {  # ders adı parçası -> (kod, kısa ad)
    "Fen": ("fen", "Fen Bilimleri"), "Matematik": ("matematik", "Matematik"), "Türkçe": ("turkce", "Türkçe"),
    "Sosyal": ("sosyal", "Sosyal Bilgiler"), "İngilizce": ("ingilizce", "İngilizce"), "Din": ("din", "Din Kültürü"),
    "nkılap": ("inkilap", "İnkılap Tarihi"), "Hayat": ("hayat", "Hayat Bilgisi"), "İnsan": ("ihvd", "İnsan Hakları"),
}
SIRA = ["turkce", "matematik", "hayat", "fen", "sosyal", "inkilap", "ingilizce", "din", "ihvd"]
ROMEN = re.compile(r"(?:^|\n|<br\s*/?>)\s*(?:<b>)?II\.\s")


def dosyalar():
    """Depodaki dosya adı -> git nesnesi; seyrek (sparse) kopyada da tam liste gelir."""
    c = subprocess.run(["git", "-C", str(KOK), "-c", "core.quotepath=false", "ls-tree", "-r", "HEAD"],
                       capture_output=True, text=True, check=True).stdout
    d = {s.split("\t", 1)[1]: s.split("\t", 1)[0].split()[2] for s in c.splitlines()}
    for u in UST:
        d.update({str(y.relative_to(u)): "" for y in u.rglob("*") if y.is_file() and str(y.relative_to(u)) not in d})
    return d


def bul(yol):
    """Dosyanın diskteki yeri: önce --ust kökleri, sonra depo."""
    return next((k / yol for k in (*UST, KOK) if (k / yol).exists()), None)


def dogal(s):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", s)]


def kazanim_kodu(yol, veri, q):
    p = yol.split("/")
    if "inkilap" in p:
        m = re.search(r"ITA(\d)(\d)(\d)", yol)
        return "İTA." + ".".join(m.groups()) if m else None
    for x in p[1:-1]:
        if re.search(r"\d.*\d", x) and not re.fullmatch(r"\d_sinif", x):
            return re.sub(r"^(F[B]?\.[\d.]+)_.*", r"\1", x)
    return None


def bekleyenler(liste):
    """Yeni görseli hâlâ üretilen soru kodları."""
    b = set()
    for yol in liste:
        if yol.endswith("/bekleyen.json") and bul(yol):
            b.update(json.loads(bul(yol).read_text()).get("bekleyen", []))
    ek = BURASI / "bekleyen_kodlar.txt"
    if ek.exists():
        b.update(s.strip() for s in ek.read_text().splitlines() if s.strip() and s[0] != "#")
    return b


def basliktan(veri, kod):
    """Başlıktan ya da çıktıdan kısa konu adı."""
    b = veri.get("baslik") or ""
    par = [x.strip() for x in b.split("·")]
    par = [x for x in par if not re.search(r"(?i)^(oyss|site|kazanım (testi|havuzu)|test \d|lgs|yazılı)|\b(havuzu|testi|hazırlık)\b", x)]
    if len(par) > 1 and re.search(r"\d", par[0]) is None or (par and re.match(r"(Sosyal|İngilizce|\d\. Sınıf)", par[0])):
        par = par[1:]
    ad = " · ".join(par)
    ad = re.sub(r"^[A-Zİ]{0,4}\.?[A-Z]?\.?\d[\w.]*\.?\s*(·\s*)?", "", ad).strip(" ·")
    ad = re.sub(r"^\d\.\s+", "", ad)
    return ad or veri.get("ad") or kod


def temiz(t):
    return str(t).strip() if t not in (None, "") else ""


def cozum(q):
    ilke, son = temiz(q.get("ilke")), temiz(q.get("sonuc"))
    son = re.split(r"\s*\(?\b[A-E]\)?\s*(?:şıkkı\s*)?olmaz", son)[0].strip()
    son = re.sub(r"^(Doğru )?[Cc]evap:?\s*[A-E]\b\)?[^.]{0,200}\.?$", "", son).strip()
    veri = temiz(q.get("veri"))
    if veri and veri in son:
        veri = ""
    return "\n".join(dict.fromkeys(x for x in (ilke, veri, son) if x)) or temiz(q.get("cozum"))


def etiketler(q, oyss):
    ip = " ".join(str(x) for x in (q.get("uyaran"), q.get("kalip"), (q.get("cizim") or {}).get("tur") if isinstance(q.get("cizim"), dict) else "")).lower()
    e = []
    if oyss: e.append("oyss")
    if ROMEN.search(q["kok"]): e.append("onculu")
    if q.get("gorsel"): e.append("gorselli")
    if q.get("tablo") or (q.get("gorsel") and re.search("grafi|tablo|sütun|çizgi grafik|daire graf", ip)): e.append("grafikli")
    s = q.get("secenekler") or []
    if s and sum(len(str(x)) for x in s) / len(s) > 55: e.append("uzun")
    if q.get("baglam"): e.append("baglam")
    return e


def topla(liste, bekleyen):
    K = {}
    for yol in liste:
        if not re.search(r"/(sorular|site|oyss)\.json$", yol) or ATLA.search(yol) or not bul(yol):
            continue
        veri = json.loads(bul(yol).read_text())
        if not isinstance(veri, dict) or not veri.get("sorular"):
            continue
        qs = veri["sorular"]
        kod = kazanim_kodu(yol, veri, qs[0])
        dk, dad = next(v for k, v in DERS.items() if k in veri["ders"])
        if not kod: continue
        g = f"{veri['sinif']}-{dk}"
        k = K.setdefault((g, kod), {"grup": g, "sinif": veri["sinif"], "ders": dk, "dersad": dad, "kod": kod, "ad": "",
                                    "cikti": "", "sorular": [], "_gor": set()})
        if not k["ad"] or len(basliktan(veri, kod)) < len(k["ad"]): k["ad"] = basliktan(veri, kod)
        k["cikti"] = k["cikti"] or veri.get("ad") or temiz(qs[0].get("ogrenme_ciktisi"))
        for q in qs:
            oyss = bool(q.get("parts")) or not q.get("secenekler")
            anahtar = (q["kok"], json.dumps(q.get("secenekler"), ensure_ascii=False), json.dumps([p.get("kok") for p in q.get("parts") or []], ensure_ascii=False))
            if anahtar in k["_gor"]: continue  # aynı soru iki dosyada
            k["_gor"].add(anahtar)
            s = {"t": "o" if oyss else "t", "z": q.get("zorluk", ""), "k": q["kok"], "e": etiketler(q, oyss)}
            if q.get("secenekler"): s |= {"s": [" | ".join(map(str, x)) if isinstance(x, list) else str(x) for x in q["secenekler"]], "c": q.get("cevap", ""), "y": q.get("celdiriciler") or {}}
            if q.get("secenek_sutun"): s["ss"] = q["secenek_sutun"]
            x = cozum(q)
            if x and not oyss: s["x"] = x
            for a, b in (("metin", "m"), ("tablo", "tb"), ("belge", "bl")):
                if q.get(a): s[b] = q[a]
            if q.get("parts"):
                s["p"] = [{"l": temiz(p.get("label")).strip(")"), "k": p.get("kok") or p.get("soru") or "", "pu": p.get("puan"),
                           "b": (p.get("puanlama") or {}).get("tam_cevap") or p.get("beklenen") or p.get("cevap") or "",
                           "o": (p.get("puanlama") or {}).get("kismi") or p.get("olcut") or ""} for p in q["parts"]]
            elif oyss: s["b"] = temiz(q.get("beklenen")) or temiz(q.get("cevap"))
            v = q.get("gorsel")
            if isinstance(v, list): v = v[0] if v else None
            if v:
                r = v.split("/mnt/project-files/")[-1] if v.startswith("/mnt/") else os.path.normpath(os.path.join(os.path.dirname(yol), v))
                adlar = {temiz(q.get("kod")), f"{kod}_{Path(r).stem}"}
                durum = q["cizim"].get("durum") if isinstance(q.get("cizim"), dict) else None
                if adlar & bekleyen or q.get("gorsel_bekleyen") or durum == "bekliyor": s["gb"] = 1
                else: s["_g"] = r
            k["sorular"].append(s)
    for k in K.values():
        if k["ders"] == "ingilizce": k["kod"] = k["kod"].replace("_", " ")
        if k["ad"] == k["kod"]: k["ad"] = re.sub(r"^\S*\d\S*\s+", "", k["cikti"])
        k["ad"] = re.sub(r"<[^>]+>", "", k["ad"]); k["cikti"] = re.sub(r"<[^>]+>", "", k["cikti"])
        k["sorular"].sort(key=lambda s: s["t"] == "o")
        k["n"] = [sum(s["t"] == "t" for s in k["sorular"]), sum(s["t"] == "o" for s in k["sorular"])]
        k["id"] = re.sub(r"[^A-Za-z0-9]+", "-", f"{k['grup']}-{k['kod']}".replace("İ", "I")).strip("-")
    return K


def webp(im, en):
    from PIL import Image
    im = im.convert("RGBA")
    zemin = Image.new("RGB", im.size, "white"); zemin.paste(im, mask=im.split()[3])
    if zemin.width > en: zemin = zemin.resize((en, round(zemin.height * en / zemin.width)), Image.LANCZOS)
    b = io.BytesIO(); zemin.save(b, "WEBP", quality=KALITE, method=4)
    return b.getvalue()


class Git:
    """Tek git süreciyle çok sayıda nesne okur."""
    def __enter__(self):
        self.p = subprocess.Popen(["git", "-C", str(KOK), "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE); return self
    def oku(self, kaynak):
        if kaynak.startswith("/"): return Path(kaynak).read_bytes()
        self.p.stdin.write((kaynak + "\n").encode()); self.p.stdin.flush()
        boy = int(self.p.stdout.readline().split()[2]); veri = self.p.stdout.read(boy); self.p.stdout.read(1)
        return veri
    def __exit__(self, *_):
        self.p.stdin.close(); self.p.wait()


def kucult(is_):
    """Bir küme görseli küçültüp önbelleğe yazar: [(anahtar, git nesnesi | dosya yolu, en)]."""
    from PIL import Image
    kume, onbellek = is_
    bozuk = []
    with Git() as git:
        for ad, kaynak, en in kume:
            try:
                with Image.open(io.BytesIO(git.oku(kaynak))) as im: c = webp(im, en)
                g = onbellek / f".{os.getpid()}"; g.write_bytes(c); g.rename(onbellek / ad)
            except Exception as e: bozuk.append((ad, str(e)))
    return bozuk


def gorseller(yollar, dosya, ek, onbellek):
    """Görsel yolu -> önbellek dosyası. Eksikleri üretir."""
    onbellek.mkdir(parents=True, exist_ok=True)
    yer, is_, svg = {}, {}, {}
    for r in yollar:
        y = next((k / r for k in UST if (k / r).exists()), None)
        if not y and dosya.get(r): kaynak = dosya[r]
        else:
            y = y or ((ek / r) if (ek / r).exists() else None)
            if not y: continue
            kaynak = str(y)
        k = kaynak if not y else hashlib.sha1(f"{r} {y.stat().st_size} {y.stat().st_mtime_ns}".encode()).hexdigest()
        en = 800 if r.endswith(".svg") else EN
        ad = f"{k}-{en}-{KALITE}.webp"; yer[r] = onbellek / ad
        if not (onbellek / ad).exists(): (svg if r.endswith(".svg") else is_)[ad] = kaynak
    if svg:
        gecici = Path(tempfile.mkdtemp()); l = []
        with Git() as git:
            for i, kaynak in enumerate(svg.values()):
                y = gecici / f"{i}.svg"; y.write_bytes(git.oku(kaynak)); l.append(str(y))
        (gecici / "l.json").write_text(json.dumps(l))
        subprocess.run(["node", str(BURASI / "svg_ciz.js"), str(gecici / "l.json"), str(gecici)], check=True)
        is_ = {ad: str(gecici / f"{i}.png") for i, ad in enumerate(svg)} | is_
    isler = [(ad, k, int(ad.split("-")[1])) for ad, k in is_.items()]
    with multiprocessing.Pool(3 * os.cpu_count()) as havuz:  # iş çoğunlukla dosya okumayı bekler
        n = 0
        for b in havuz.imap_unordered(kucult, [(isler[i:i + 100], onbellek) for i in range(0, len(isler), 100)]):
            n += 100
            for x in b: print("görsel okunamadı:", *x, file=sys.stderr)
            if n % 2000 == 0: print(f"görsel {n}/{len(isler)}", flush=True)
    return {r: y for r, y in yer.items() if y.exists()}


def boyut(y):
    from PIL import Image
    with Image.open(y) as im: return im.size


def grup_yaz(is_):
    """Bir sınıf + dersin soru dosyasını ve görsel paketlerini yazar."""
    g, ks, yer, cik = is_
    paketler, paket, yerler, buyuk, eksik, kimlik, qs = [], {}, {}, 0, 0, collections.Counter(), []
    for ki, k in enumerate(ks):
        for s in k["sorular"]:
            r = s.pop("_g", None)
            # Kimlik içerikten gelir: veri yenilenince kayıtlı test sepeti aynı soruyu bulur
            h = hashlib.sha1(json.dumps([k["kod"], s["k"], s.get("s"), [p["k"] for p in s.get("p", [])]], ensure_ascii=False).encode()).hexdigest()[:9]
            kimlik[h] += 1; s["id"] = h if kimlik[h] == 1 else f"{h}{kimlik[h]}"
            s["ki"] = ki; qs.append(s)
            if not r: continue
            if r not in yer: s["gb"] = 1; eksik += 1; continue
            y = yer[r]
            if y not in yerler:
                b = base64.b64encode(y.read_bytes()).decode()
                if buyuk + len(b) > PAKET and paket: paketler.append(paket); paket, buyuk = {}, 0
                yerler[y] = [len(paketler), str(len(paket)), *boyut(y)]; paket[str(len(paket))] = b; buyuk += len(b)
            s["g"] = yerler[y]
    if paket: paketler.append(paket)
    (cik / "veri" / f"{g}.json").write_text(json.dumps({"sorular": qs}, ensure_ascii=False, separators=(",", ":")))
    for i, p in enumerate(paketler): (cik / "veri" / f"{g}.g{i}.json").write_text(json.dumps(p, separators=(",", ":")))
    return {"g": g, "s": ks[0]["sinif"], "d": ks[0]["ders"], "ad": ks[0]["dersad"], "gp": len(paketler),
            "k": [{"kod": k["kod"], "ad": k["ad"], "cikti": k["cikti"], "n": k["n"]} for k in ks]}, eksik, sum("g" in s for s in qs), sum("gb" in s for s in qs)


def tek_dosya(cik, tek, kat, hepsi=False):
    """Sınıf başına (hepsi=True: bütün sınıflar için) çevrimdışı açılan tek HTML. Veri <script type=text/plain> içinde durur."""
    tek.mkdir(parents=True, exist_ok=True); sablon = (BURASI / "index.html").read_text()
    dosya = [("Soru_Havuzu.html", kat)] if hepsi else [(f"{s}_Sinif_Soru_Havuzu.html", [d for d in kat if d["s"] == s]) for s in sorted({d["s"] for d in kat})]
    for adi, alt in dosya:
        with open(tek / adi, "w") as f:
            bas, son = sablon.split("<!--VERI-->")
            f.write(bas)
            f.write('<script type="text/plain" id="v-katalog.json">' + json.dumps(alt, ensure_ascii=False).replace("<", "\\u003c") + "</script>\n")
            for d in alt:
                for ad in [f"{d['g']}.json"] + [f"{d['g']}.g{i}.json" for i in range(d["gp"])]:
                    f.write(f'<script type="text/plain" id="v-{ad}">' + (cik / "veri" / ad).read_text().replace("<", "\\u003c") + "</script>\n")
            f.write(son)


def hafif_paket(is_):
    from PIL import Image
    y, hedef = is_
    v = json.loads(y.read_text())
    if "sorular" in v:  # soru metni: gzip + base64
        v = {"gz": base64.b64encode(gzip.compress(y.read_bytes(), 9)).decode()}
    else:
        for a, b in v.items():
            im = Image.open(io.BytesIO(base64.b64decode(b))).convert("RGB")
            if im.width > 520: im = im.resize((520, round(im.height * 520 / im.width)), Image.LANCZOS)
            c = io.BytesIO(); im.save(c, "AVIF", quality=35, speed=8, max_threads=1); v[a] = base64.b64encode(c.getvalue()).decode()
    (hedef / y.name).write_text(json.dumps(v, separators=(",", ":")))


def hafif(cik, hedef):
    """Tek bağlantılık site için küçük kopya: claude.ai bir sayfaya en çok 256 MB dosya alıyor."""
    (hedef / "veri").mkdir(parents=True, exist_ok=True)
    for e in (hedef / "veri").glob("*.json"): e.unlink()
    for ad in ("index.html", "veri/katalog.json"): (hedef / ad).write_bytes((cik / ad).read_bytes())
    ys = sorted((y for y in (cik / "veri").glob("*.json") if y.name != "katalog.json"), key=lambda y: -y.stat().st_size)
    with multiprocessing.Pool() as havuz: havuz.map(hafif_paket, [(y, hedef / "veri") for y in ys], chunksize=1)


def pages(kucuk, hedef):
    """--hafif çıktısından GitHub Pages sürümü: görsel paketleri ikili (.bin), metinler düz JSON."""
    (hedef / "veri").mkdir(parents=True, exist_ok=True)
    for e in (hedef / "veri").iterdir(): e.unlink()
    for y in (kucuk / "veri").glob("*.json"):
        v = json.loads(y.read_text())
        if isinstance(v, dict) and "gz" in v: (hedef / "veri" / y.name).write_bytes(gzip.decompress(base64.b64decode(v["gz"])))
        elif isinstance(v, dict):  # 4 bayt başlık boyu + [[ad, uzunluk], ...] + görseller
            b = [(a, base64.b64decode(x)) for a, x in v.items()]
            h = json.dumps([[a, len(x)] for a, x in b]).encode()
            (hedef / "veri" / f"{y.stem}.bin").write_bytes(len(h).to_bytes(4, "big") + h + b"".join(x for _, x in b))
        else: (hedef / "veri" / y.name).write_bytes(y.read_bytes())
    (hedef / ".nojekyll").touch()
    (hedef / "index.html").write_text((BURASI / "index.html").read_text().replace("<!--VERI-->", "").replace(
        "<title>Soru havuzu</title>", '<title>Soru havuzu</title><meta name="paket" content="bin"><meta name="robots" content="noindex">'))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cikti"); ap.add_argument("--tek"); ap.add_argument("--hafif"); ap.add_argument("--pages"); ap.add_argument("--liste", action="store_true")
    ap.add_argument("--grup", nargs="*", default=[]); ap.add_argument("--ust", nargs="*", default=[])
    ap.add_argument("--onbellek", default=os.path.expanduser("~/.cache/soru_havuzu"))
    ap.add_argument("--ek", default="/mnt/project-files", help="depoda olmayan görseller için ikinci kök")
    a = ap.parse_args()
    UST.extend(Path(u).resolve() for u in a.ust)
    dosya = dosyalar(); K = topla(list(dosya), bekleyenler(list(dosya)))
    gruplar = collections.defaultdict(list)
    for k in sorted(K.values(), key=lambda k: (k["sinif"], SIRA.index(k["ders"]), dogal(k["kod"]))):
        if not a.grup or k["grup"] in a.grup: gruplar[k["grup"]].append(k)
    yollar = sorted({s["_g"] for ks in gruplar.values() for k in ks for s in k["sorular"] if s.get("_g")})
    if a.liste: return print("\n".join(yollar))
    cik = Path(a.cikti); (cik / "veri").mkdir(parents=True, exist_ok=True)
    for e in (cik / "veri").glob("*.json"): e.unlink()
    yer = gorseller(yollar, dosya, Path(a.ek), Path(a.onbellek))
    with multiprocessing.Pool() as havuz:
        son = havuz.map(grup_yaz, [(g, [{x: v for x, v in k.items() if x != "_gor"} for k in ks], yer, cik) for g, ks in gruplar.items()], chunksize=1)
    kat = [x[0] for x in son]
    (cik / "veri" / "katalog.json").write_text(json.dumps(kat, ensure_ascii=False))
    (cik / "index.html").write_text((BURASI / "index.html").read_text().replace("<!--VERI-->", ""))
    if a.hafif: hafif(cik, Path(a.hafif))
    if a.tek and a.hafif: tek_dosya(Path(a.hafif), Path(a.tek), kat, hepsi=True)  # Soru_Havuzu.html
    if a.pages: pages(Path(a.hafif), Path(a.pages))  # --hafif ile birlikte
    if a.tek: tek_dosya(cik, Path(a.tek), kat)
    print(f"grup {len(kat)}, kazanım {sum(len(d['k']) for d in kat)}, soru {sum(sum(k['n']) for d in kat for k in d['k'])}, görselli {sum(x[2] for x in son)}, bekleyen {sum(x[3] for x in son)} (dosyası bulunamayan {sum(x[1] for x in son)})")


if __name__ == "__main__":
    main()
