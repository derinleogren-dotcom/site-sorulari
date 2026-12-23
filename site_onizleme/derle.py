#!/usr/bin/env python3
"""Soru havuzunu önizleme sitesine çevirir (index.html + veri dosyaları).

  python3 site_onizleme/derle.py --cikti /tmp/site                 her sınıf/dersten birer kazanım
  python3 site_onizleme/derle.py --cikti /tmp/site --kazanim 5-fen/FB.5.1.2 ...   bu kazanımlar da girsin
  python3 site_onizleme/derle.py --cikti /tmp/site --hepsi         bütün havuz
  ... --liste                                                       yalnız gereken dosya yollarını yazar

Kaynak: depodaki sorular.json / site.json / oyss.json dosyaları. Her çalıştırmada yeniden okunur;
yeni gelen görseller için betiği yeniden çalıştırmak yeterlidir. Görseli olmayan ya da "bekleyen"
listesinde duran sorular `gb` işaretiyle çıkar, sitede "Görsel hazırlanıyor" kutusu görünür.
Gerekenler: Pillow, pdftoppm, node + playwright (SVG'leri çizmek için).
"""
import argparse, base64, collections, io, json, multiprocessing, os, re, subprocess, sys, tempfile
from pathlib import Path

BURASI = Path(__file__).resolve().parent
KOK = BURASI.parent
ATLA = re.compile(r"_pilot|ornek_v2|_betikler|_calisma|/etkinlik|^gorseller/|^_|^site_onizleme|_etkinlik/")
DERS = {  # ders adı parçası -> (kod, kısa ad)
    "Fen": ("fen", "Fen Bilimleri"), "Matematik": ("matematik", "Matematik"), "Türkçe": ("turkce", "Türkçe"),
    "Sosyal": ("sosyal", "Sosyal Bilgiler"), "İngilizce": ("ingilizce", "İngilizce"), "Din": ("din", "Din Kültürü"),
    "nkılap": ("inkilap", "İnkılap Tarihi"), "Hayat": ("hayat", "Hayat Bilgisi"), "İnsan": ("ihvd", "İnsan Hakları"),
}
SIRA = ["turkce", "matematik", "hayat", "fen", "sosyal", "inkilap", "ingilizce", "din", "ihvd"]
ROMEN = re.compile(r"(?:^|\n|<br\s*/?>)\s*(?:<b>)?II\.\s")


def dosyalar():
    """Depodaki dosya adları; seyrek (sparse) kopyada da tam liste gelir."""
    c = subprocess.run(["git", "-C", str(KOK), "-c", "core.quotepath=false", "ls-tree", "-r", "--name-only", "HEAD"],
                       capture_output=True, text=True, check=True).stdout
    return c.splitlines()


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
        if yol.endswith("/bekleyen.json") and (KOK / yol).exists():
            b.update(json.loads((KOK / yol).read_text()).get("bekleyen", []))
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
    var = set(liste)
    K = {}
    for yol in liste:
        if not re.search(r"/(sorular|site|oyss)\.json$", yol) or ATLA.search(yol) or not (KOK / yol).exists():
            continue
        veri = json.loads((KOK / yol).read_text())
        if not isinstance(veri, dict) or not veri.get("sorular"):
            continue
        qs = veri["sorular"]
        kod = kazanim_kodu(yol, veri, qs[0])
        dk, dad = next(v for k, v in DERS.items() if k in veri["ders"])
        if not kod: continue
        g = f"{veri['sinif']}-{dk}"
        k = K.setdefault((g, kod), {"grup": g, "sinif": veri["sinif"], "ders": dk, "dersad": dad, "kod": kod, "ad": "",
                                    "cikti": "", "yollar": [], "sorular": [], "_gor": set(), "klasor": set()})
        k["yollar"].append(yol)
        k["klasor"].add(next((yol[:yol.index(p) + len(p)] for p in yol.split("/")[1:-1] if kod.split(".")[-1] in p and re.search(r"\d.*\d", p)), os.path.dirname(yol)))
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
        k["etk"] = etkinlik(k, var)
    return K


def etkinlik(k, var):
    """(öğrenci, öğretmen) PDF yolları."""
    kod, s = k["kod"].replace("İ", "I"), k["sinif"]
    if not hasattr(etkinlik, "l"):
        etkinlik.l = [y for y in var if y.endswith(".pdf") and "etkinlik" in y.lower() and "_pilot" not in y]
    if k["ders"] == "inkilap": ad = kod.replace(".", "")
    else: ad = kod
    if s <= 4:
        aday = [y for y in etkinlik.l if y.startswith("ilkokul_etkinlik/") and f"/{s}/" in y and re.match(re.escape(ad) + r"[_\-.](?!\d)", os.path.basename(y))]
    else:
        aday = [y for y in etkinlik.l if y.startswith("ortaokul") and (any(y.startswith(d + "/") for d in k["klasor"] if len(d.split("/")) > 2)
                or re.match(re.escape(ad) + r"[_\-](?!\d)", os.path.basename(y)))]
    aday.sort(key=dogal)
    ogt = [y for y in aday if re.search(r"(?i)ogretmen|cozumlu|cevapli", y)]
    ogr = [y for y in aday if y not in ogt]
    return [ogr[:1], ogt[:1]]


def webp(im, en, q=80):
    im = im.convert("RGBA")
    zemin = __import__("PIL.Image").Image.new("RGB", im.size, "white"); zemin.paste(im, mask=im.split()[3])
    if zemin.width > en: zemin = zemin.resize((en, round(zemin.height * en / zemin.width)))
    b = io.BytesIO(); zemin.save(b, "WEBP", quality=q, method=4)
    return zemin.size, "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()


def yaz(is_):
    """Bir kazanımın soru ve görsel dosyalarını yazar."""
    from PIL import Image
    k, cik, ciz, gecici, bul = *is_[:4], lambda r: next((x / r for x in (KOK, is_[4]) if (x / r).exists()), None)
    G, no, eksik, kap = {}, {}, 0, None
    for i, s in enumerate(k["sorular"], 1):
        s["n"] = i; r = s.pop("_g", None)
        if not r: continue
        if r not in no:
            y = bul(r); y = ciz.get(str(y), y) if y else None
            if not y or not Path(y).exists(): s["gb"] = 1; eksik += 1; print("eksik:", r, file=sys.stderr); continue
            with Image.open(y) as im:
                no[r] = str(len(no)); boy, G[no[r]] = webp(im, 900)
                if not kap and s["t"] == "t" and 1.2 < boy[0] / boy[1] < 2.2: kap = webp(im, 420, 70)[1]
                no[r] = [no[r], *boy]
        s["g"] = no[r]
    etk = []
    for tur, ys in zip(("ogrenci", "ogretmen"), k["etk"]):
        for y in ys:
            if not (KOK / y).exists(): continue
            t = gecici / f"{k['id']}_{tur}"
            subprocess.run(["pdftoppm", "-r", "110", "-png", str(KOK / y), str(t)], check=True)
            for p in sorted(gecici.glob(t.name + "-*.png"), key=lambda p: dogal(p.name)):
                ad = f"e{len(etk)}"
                with Image.open(p) as im: boy, G[ad] = webp(im, 1000, 78)
                etk.append({"t": tur, "g": [ad, *boy]})
    (cik / "veri" / f"{k['id']}.json").write_text(json.dumps({"id": k["id"], "kod": k["kod"], "ad": k["ad"], "cikti": k["cikti"], "etk": etk, "sorular": k["sorular"]}, ensure_ascii=False))
    (cik / "veri" / f"{k['id']}.gorsel.json").write_text(json.dumps(G))
    return k["grup"], eksik, kap, k["sorular"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cikti"); ap.add_argument("--hepsi", action="store_true"); ap.add_argument("--liste", action="store_true")
    ap.add_argument("--kazanim", nargs="*", default=[]); ap.add_argument("--ek", default="/mnt/project-files", help="depoda olmayan görseller için ikinci kök")
    a = ap.parse_args()
    liste = dosyalar(); K = topla(liste, bekleyenler(liste))
    gruplar = collections.defaultdict(list)
    for k in sorted(K.values(), key=lambda k: (k["sinif"], SIRA.index(k["ders"]), dogal(k["kod"]))): gruplar[k["grup"]].append(k)
    sec = []
    for g, ks in gruplar.items():
        ilk = next((k for k in ks if min(k["n"]) and any("_g" in s for s in k["sorular"])), ks[0])
        sec += [k for k in ks if a.hepsi or k is ilk or f"{g}/{k['kod']}" in a.kazanim]
    var = set(liste)
    if a.liste:
        for k in sec:
            print("\n".join(sorted({s["_g"] for s in k["sorular"] if s.get("_g") in var} | set(sum(k["etk"], [])))))
        return
    cik = Path(a.cikti); (cik / "veri").mkdir(parents=True, exist_ok=True)
    def bul(r):
        for kok in (KOK, Path(a.ek)):
            if (kok / r).exists(): return kok / r
    svg = sorted({str(bul(s["_g"])) for k in sec for s in k["sorular"] if s.get("_g", "").endswith(".svg") and bul(s["_g"])})
    gecici = Path(tempfile.mkdtemp())
    if svg:
        (gecici / "l.json").write_text(json.dumps(svg))
        subprocess.run(["node", str(BURASI / "svg_ciz.js"), str(gecici / "l.json"), str(gecici)], check=True)
    ciz = {y: gecici / f"{i}.png" for i, y in enumerate(svg)}
    kat, eksik, kapak = [], 0, {}
    for g, ks in gruplar.items():
        kat.append({"g": g, "s": ks[0]["sinif"], "d": ks[0]["ders"], "ad": ks[0]["dersad"], "k": [
            {"id": k["id"], "kod": k["kod"], "ad": k["ad"], "n": k["n"], "var": int(any(k is x for x in sec))} for k in ks]})
    with multiprocessing.Pool() as havuz:
        for i, (g, e, kap, qs) in enumerate(havuz.imap(yaz, [({x: v for x, v in k.items() if x != "_gor"}, cik, ciz, gecici, Path(a.ek)) for k in sec])):
            sec[i]["sorular"] = qs; eksik += e
            if kap: kapak.setdefault(g, kap)
    (cik / "veri" / "katalog.json").write_text(json.dumps(kat, ensure_ascii=False))
    (cik / "veri" / "kapak.json").write_text(json.dumps(kapak))
    (cik / "index.html").write_text((BURASI / "index.html").read_text())
    qs = [s for k in sec for s in k["sorular"]]
    print(f"kazanım {len(sec)}/{len(K)}, soru {len(qs)}/{sum(sum(k['n']) for k in K.values())}, görselli {sum('g' in s for s in qs)}, bekleyen {sum('gb' in s for s in qs)} (dosyası bulunamayan {eksik}), etkinliksiz {[k['id'] for k in sec if not k['etk'][0]]}")


main()
