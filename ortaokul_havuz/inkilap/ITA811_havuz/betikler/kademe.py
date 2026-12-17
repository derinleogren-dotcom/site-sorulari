#!/usr/bin/env python3
"""Ortaokul ve ilkokul soru setlerini ölçer (Kademe_Kalite_Standardi.md KK1–KK7). FeWrite klasöründe çalışır.

  kademe.py durum [ortaokul|ilkokul|<klasör>]   set set KB1–KB8 ölçütü; dosya yazmaz
  kademe.py durum … --liste                       soru soru kusur ve uyaran dökümü
  kademe.py paket <klasör>                        cevapsız kör çözüm paketi → denetim/kademe/<ad>_paket.md
  kademe.py grafik <klasör>                       `cizim.tur` sütun ya da çizgi grafiği olan sorulara
                                                  grafik.py ile SVG çizer, `gorsel` alanını yazar

Klasör: ortaokul/<ders>/<set>/ ya da ilkokul/<ders>/<set>/; içinde sorular.json.
Hedefler: standart/brans/<kademe>/kademe.json (ders × sınıf). Kör cevaplar: denetim/kademe/*_kor*.json
  {"klasor": "ortaokul/matematik/8_Mini_Test", "cozen": "…", "cevaplar": {"1": {"cevap": "B", "surum": 1, "not": ""}}}
  Açık uçlu maddede çözen `yanit`ı yazar; karşılaştıran `beklenen`le uyuşuyorsa "cevap": "uygun" yapar.
Çıkış kodu: 0 = bütün setler geçti, 1 = geçmeyen var.
"""
import glob, json, re, sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
KOK = BURASI.parents[1]
sys.path.insert(0, str(BURASI))
import hat_dizgi  # noqa: E402

KADEMELER = ("ortaokul", "ilkokul")
GORSEL = {"resim", "şema", "grafik"}          # çizilmiş uyaran (KK3)
VERI = GORSEL | {"tablo"}                      # görsel ya da tablo
UYARANLAR = GORSEL | {"tablo", "metin", "belge", "yok"}
HARFLER = "ABCDE"


def oku(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def hedefler(kademe):
    return oku(KOK / "standart/brans" / kademe / "kademe.json")


def hedef(kademe, ders, sinif):
    """kademe.json: {"varsayilan": {...}, "dersler": {"matematik": {"varsayilan": {...}, "8": {...}}}}"""
    h = hedefler(kademe)
    sonuc = dict(h.get("varsayilan", {}))
    sonuc.update(h.get("siniflar", {}).get(str(sinif), {}))
    d = h.get("dersler", {}).get(ders, {})
    sonuc.update(d.get("varsayilan", {}))
    sonuc.update(d.get(str(sinif), {}))
    return sonuc


def setler(hedef_ad):
    if hedef_ad in KADEMELER:
        return sorted(Path(p).parent for p in glob.glob(str(KOK / hedef_ad / "*/*/sorular.json")))
    if hedef_ad is None:
        return [k for ad in KADEMELER for k in setler(ad)]
    p = (KOK / hedef_ad).resolve()
    return [p] if (p / "sorular.json").exists() else sorted(Path(x).parent for x in glob.glob(str(p / "*/sorular.json")))


def sade(s):
    s = re.sub(r"</?(u|b|i|sub|sup)>", "", s or "")
    return re.sub(r"<[^>]+>", " ", s)


def kelime(q):
    metin = sade(q.get("kok", ""))
    b = q.get("belge") or {}
    metin += " " + sade(b.get("baslik", "")) + " " + " ".join(sade(s if isinstance(s, str) else " ".join(s)) for s in b.get("satirlar", []))
    metin += " " + " ".join(sade(k["ad"] + " " + k["metin"]) for k in b.get("kartlar", []))
    for t in hat_dizgi.tablolar(q):
        metin += " " + " ".join(sade(c) for c in t.get("baslik", []))
        metin += " " + " ".join(sade(c) for r in t.get("satirlar", []) for c in r)
    return len(re.findall(r"\w+", metin))


def uyaranlar(q):
    u = [q.get("uyaran", "yok")] + list(q.get("uyaranlar") or [])
    if hat_dizgi.tablolar(q) and "tablo" not in u:
        u.append("tablo")
    return u


def gorsel_durumu(q, klasor):
    if q.get("gorsel") and (klasor / q["gorsel"]).is_file():
        return "var"
    return "çizilecek" if q.get("cizim") else "yok"


def kor_cevaplar(rel):
    """{no: (cevap, surum, not, dosya)} en yeni dosya en son okunur."""
    c = {}
    for p in sorted(glob.glob(str(KOK / "denetim/kademe/*_kor*.json")), key=lambda x: Path(x).stat().st_mtime):
        d = oku(p)
        if d.get("klasor") != rel:
            continue
        for no, v in d.get("cevaplar", {}).items():
            c[str(no)] = (v.get("cevap"), v.get("surum", 1), v.get("not", ""), Path(p).name)
    return c


def olc(klasor, liste=False):
    d = oku(klasor / "sorular.json")
    rel = str(klasor.relative_to(KOK))
    kademe, ders, sinif = d["kademe"], d["ders_kod"], d["sinif"]
    H = hedef(kademe, ders, sinif)
    S = d["sorular"]
    n = len(S)
    kusur, satir = [], []
    say = {u: 0 for u in UYARANLAR}
    gorselli = veri = cizilecek = olumsuz = baglam = oncullu = 0
    kelimeler, harf = [], {}
    kor = kor_cevaplar(rel)
    kor_tutan = kor_eski = 0
    for q in S:
        no = str(q.get("no"))
        u = uyaranlar(q)
        if u[0] not in UYARANLAR:
            kusur.append(f"#{no}: bilinmeyen uyaran '{u[0]}'")
        say[u[0]] = say.get(u[0], 0) + 1
        g = bool(GORSEL & set(u))
        gorselli += g
        veri += bool(VERI & set(u))
        gd = gorsel_durumu(q, klasor)
        if g and gd == "yok":
            kusur.append(f"#{no}: görselli ama `cizim` ya da `gorsel` yok")
        cizilecek += gd == "çizilecek"
        baglam += bool(q.get("baglam"))
        oncullu += q.get("kok_tipi") == "öncüllü"
        if q.get("kok_tipi") == "olumsuz":
            olumsuz += 1
            if not re.search(r"<(u|b)>[^<]*(değil|yanlış|yok|olamaz|olmaz|ma[zs]|me[zs]|ulaşılamaz|söylenemez|not|cannot|false)", q.get("kok", ""), re.I):
                kusur.append(f"#{no}: olumsuz kök vurgulanmamış (<u>…</u> ya da <b>…</b>)")
        s = q.get("secenekler") or []
        c = q.get("cevap")
        acik = q.get("tur") == "açık uçlu"
        if acik:
            for parca in (q.get("parts") or [q]):   # alt maddeli soruda her parça, yoksa sorunun kendisi
                if not (parca.get("beklenen") and parca.get("puan")):
                    kusur.append(f"#{no}{parca.get('label', '')}: açık uçlu maddede `beklenen` ya da `puan` yok")
        else:
            if len(s) != H["secenek"]:
                kusur.append(f"#{no}: {len(s)} seçenek, {H['secenek']} olmalı (KB1)")
            if len(set(map(sade, s))) != len(s):
                kusur.append(f"#{no}: aynı seçenek iki kez")
            if c not in HARFLER[:len(s)]:
                kusur.append(f"#{no}: cevap '{c}' seçeneklerde yok")
            harf[c] = harf.get(c, 0) + 1
        dz = hat_dizgi.kusurlar(q)
        if dz:
            kusur.append(f"#{no}: dizgi {dz} (KB2)")
        k = kelime(q)
        kelimeler.append(k)
        if k > H["kelime_en_cok"]:
            kusur.append(f"#{no}: {k} kelime, en çok {H['kelime_en_cok']} (KB4)")
        for alan in ("ilke", "sonuc"):
            if not q.get(alan):
                kusur.append(f"#{no}: `{alan}` yok (çözüm İlke/Veri/Sonuç)")
        if not q.get("ogrenme_ciktisi"):
            kusur.append(f"#{no}: `ogrenme_ciktisi` yok")
        kc = kor.get(no)
        durum = "çözülmedi"
        if kc:
            if kc[1] < q.get("surum", 1):
                kor_eski += 1
                durum = "eski sürüm"
            elif (kc[0] == c) if not acik else kc[0] == "uygun":
                kor_tutan += 1
                durum = "tuttu"
            else:
                durum = f"TUTMADI ({kc[0]})"
                kusur.append(f"#{no}: kör çözüm {kc[0]}, anahtar {c} — {kc[2]}")
        satir.append(f"  #{no:>2} {u[0]:7} {'+'.join(u[1:]) or '-':12} {k:3} kel. {gd:9} kör: {durum}")
    yuzde = lambda x: round(100 * x / n) if n else 0
    olcut = {
        "KB1 seçenek": not any("KB1" in k for k in kusur),
        "KB2 dizgi": not any("KB2" in k for k in kusur),
        "KB3 görsel": yuzde(gorselli) >= H["gorsel_en_az"] and yuzde(veri) >= H["veri_en_az"]
                      and yuzde(say["yok"]) <= H["uyaransiz_en_cok"],
        "KB4 okuma": (sum(kelimeler) / n if n else 0) <= H["kelime_ort_en_cok"] and not any("KB4" in k for k in kusur),
        "KB5 bağlam": yuzde(baglam) >= H.get("baglam_en_az", 0),
        "KB6 kök": yuzde(olumsuz) <= H.get("olumsuz_en_cok", 100) and H.get("oncullu_en_az", 0) <= yuzde(oncullu) <= H.get("oncullu_en_cok", 100)
                   and yuzde(say["belge"]) >= H.get("belge_en_az", 0),
        "KB7 kör çözüm": n > 0 and kor_tutan == n,
        "KB8 çizim": cizilecek == 0,
    }
    ok = all(olcut.values()) and not kusur
    print(f"\n{rel}  ({d.get('baslik', '')}) · {n} soru · {kademe} {sinif}. sınıf · {ders}")
    print(f"  uyaran (ana): " + ", ".join(f"{u} {v}" for u, v in say.items() if v)
          + f" | görselli %{yuzde(gorselli)} (≥{H['gorsel_en_az']}), görsel+tablo %{yuzde(veri)} (≥{H['veri_en_az']}),"
          f" uyaransız %{yuzde(say['yok'])} (≤{H['uyaransiz_en_cok']})")
    print(f"  kelime ort. {sum(kelimeler) / max(n, 1):.0f} (≤{H['kelime_ort_en_cok']}), en çok {max(kelimeler, default=0)}"
          f" (≤{H['kelime_en_cok']}) · bağlam %{yuzde(baglam)} (≥{H.get('baglam_en_az', 0)}) · olumsuz %{yuzde(olumsuz)} (≤{H.get('olumsuz_en_cok', 100)})"
          f" · öncüllü %{yuzde(oncullu)} ({H.get('oncullu_en_az', 0)}–{H.get('oncullu_en_cok', 100)}) · belge %{yuzde(say['belge'])} (≥{H.get('belge_en_az', 0)})"
          f" · harf {dict(sorted(harf.items()))}")
    print(f"  kör çözüm {kor_tutan}/{n} tuttu" + (f", {kor_eski} eski sürüm" if kor_eski else "")
          + f" · çizilecek {cizilecek}")
    print("  " + "  ".join(f"{k} {'✓' if v else '✗'}" for k, v in olcut.items()))
    if liste:
        print("\n".join(satir))
    for k in kusur:
        print("  ✗ " + k)
    return ok


def paket(klasor):
    d = oku(klasor / "sorular.json")
    rel = str(klasor.relative_to(KOK))
    y = [f"# Kör çözüm paketi · {rel}", "",
         "Cevap anahtarı yok. Her soruyu çöz; tek doğru yoksa ya da soru kusurluysa `not`a yaz.",
         "Görsel henüz çizilmediyse `[Görsel tarifi]` satırı görselin yerine geçer; tarifte cevap yazmaz.", ""]
    for q in d["sorular"]:
        y.append(f"## {q['no']}  (sürüm {q.get('surum', 1)})")
        c = q.get("cizim") or {}
        if c and not q.get("gorsel"):
            y.append(f"[Görsel tarifi · {c.get('tur', '')}] {c.get('tarif', '')}"
                     + (f" Veri: {json.dumps(c['veri'], ensure_ascii=False)}" if c.get("veri") else ""))
        elif q.get("gorsel"):
            y.append(f"[Görsel: {klasor / q['gorsel']}] " + (c.get("tarif", "") if c else "")
                     + (f" Grafikteki değerler: {json.dumps(c['veri'], ensure_ascii=False)}" if c.get("veri") else ""))
        b = q.get("belge") or {}
        if b:
            y.append(f"[Belge · {b.get('tur', '')}] {b.get('baslik', '')}")
            y += [("- " + (": ".join(s) if isinstance(s, list) else s)) for s in b.get("satirlar", [])]
            y += [f"- {k['ad']}: {k['metin']}" for k in b.get("kartlar", [])]
        for t in hat_dizgi.tablolar(q):
            y.append(hat_dizgi.tablo_md(t))
        y.append(sade(q["kok"]).replace("  ", " ").strip())
        y += [f"{h}) {sade(s).strip()}" for h, s in zip(HARFLER, q.get("secenekler") or [])]
        y += [f"{p.get('label', '')}) {sade(p.get('kok', '')).strip()}" for p in q.get("parts") or []]
        if q.get("tur") == "açık uçlu":
            y.append("(Açık uçlu: cevabını yaz.)")
        y.append("")
    y += ["Cevapları şu biçimde yaz:", "```json",
          json.dumps({"klasor": rel, "cozen": "<ad>", "cevaplar": {str(q["no"]): {"cevap": "?", "yanit": "", "surum": q.get("surum", 1), "not": ""}
                                                              for q in d["sorular"]}}, ensure_ascii=False), "```"]
    hedef_dosya = KOK / "denetim/kademe" / (rel.replace("/", "_") + "_paket.md")
    hedef_dosya.parent.mkdir(parents=True, exist_ok=True)
    hedef_dosya.write_text("\n".join(y) + "\n", encoding="utf-8")
    print(hedef_dosya)


def grafik(klasor):
    import grafik as G
    p = klasor / "sorular.json"
    d = oku(p)
    yazilan = 0
    for q in d["sorular"]:
        c = q.get("cizim") or {}
        tur, v = c.get("tur", ""), c.get("veri") or {}
        if c.get("durum") == "cizildi" or not v or not ("sütun grafiği" in tur or "çizgi grafiği" in tur):
            continue
        if v.get("noktalar"):   # sayısal eksenli doğru ya da çizgi: {"noktalar": [[x, y], …], "x_en_cok", "x_adim", "y_en_cok", "y_adim"}
            xs, ys = v["x_adim"], v["y_adim"]
            g = G.Grafik((0, v["x_en_cok"]), (0, v["y_en_cok"]), v.get("x", ""), v.get("y", ""),
                         xt=[(x, f"{x:g}") for x in range(0, int(v["x_en_cok"]) + 1, int(xs))],
                         yt=[(y, f"{y:g}") for y in range(0, int(v["y_en_cok"]) + 1, int(ys))], W=320, H=215, altb=40)
            g.egri([tuple(p) for p in v["noktalar"]], "mavi", isaret="daire")
            for x, y in v["noktalar"]:
                if v.get("izdusum", True):
                    g.izdusum(x, y)
            svg = g.svg(tur).replace('<svg class="g"', '<svg xmlns="http://www.w3.org/2000/svg" class="g"', 1)
            yol = klasor / "gorseller" / f"{q['no']}.svg"
            yol.parent.mkdir(exist_ok=True)
            yol.write_text(svg, encoding="utf-8")
            q["gorsel"], c["durum"], c["cizen"] = f"gorseller/{q['no']}.svg", "cizildi", "grafik.py"
            yazilan += 1
            continue
        kat, seriler = v["kategoriler"], v["seriler"]
        tepe = v.get("y_en_cok") or max(max(s) for s in seriler.values())
        adim = v.get("y_adim") or max(1, round(tepe / 5))
        tepe = adim * -(-tepe // adim)
        n = len(kat)
        W = max(300, 70 + n * (34 + 16 * len(seriler)))
        g = G.Grafik((0, n), (0, tepe), v.get("x", ""), v.get("y", ""), yt=[(y, f"{y:g}") for y in range(0, int(tepe) + 1, int(adim))],
                     W=W, H=215, altb=40, izgara=True)
        renk = [("#8cc3ea", "#0b6fb8"), ("#f5cdc9", "#c8201a"), ("#cfe8c8", "#2e8b3d")]
        if "sütun" in tur:
            gen = min(30, (g.X(1) - g.X(0)) * .7 / len(seriler))
            for i, k in enumerate(kat):
                bas = g.X(i + .5) - gen * len(seriler) / 2
                for j, (ad, deg) in enumerate(seriler.items()):
                    x, y = bas + j * gen, deg[i]
                    f, s = renk[j % 3]
                    g.on += f'<rect x="{x:.1f}" y="{g.Y(y):.1f}" width="{gen - 2:.1f}" height="{g.b[3] - g.Y(y):.1f}" fill="{f}" stroke="{s}" stroke-width="1"/>'
                    if v.get("deger_yaz", True):
                        g.yazi += G.Y_(x + (gen - 2) / 2, g.Y(y) - 4, f"{y:g}", 10, kalin=True)
                g.yazi += G.Y_(g.X(i + .5), g.b[3] + 14.5, k, 10.5)
        else:
            for j, (ad, deg) in enumerate(seriler.items()):
                g.egri([(i + .5, y) for i, y in enumerate(deg)], ["mavi", "kirmizi", "yesil"][j % 3], isaret="daire")
            for i, k in enumerate(kat):
                g.yazi += G.Y_(g.X(i + .5), g.b[3] + 14.5, k, 10.5)
        if len(seriler) > 1:
            for j, ad in enumerate(seriler):
                f, s = renk[j % 3]
                x = W - 130 + 0
                g.on += f'<rect x="{x}" y="{22 + j * 15}" width="11" height="11" fill="{f}" stroke="{s}"/>'
                g.yazi += G.Y_(x + 15, 31.5 + j * 15, ad, 10.5, "start")
        svg = g.svg(tur).replace('<svg class="g"', '<svg xmlns="http://www.w3.org/2000/svg" class="g"', 1)
        yol = klasor / "gorseller" / f"{q['no']}.svg"
        yol.parent.mkdir(exist_ok=True)
        yol.write_text(svg, encoding="utf-8")
        q["gorsel"] = f"gorseller/{q['no']}.svg"
        c["durum"] = "cizildi"
        c["cizen"] = "grafik.py"
        yazilan += 1
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{klasor.relative_to(KOK)}: {yazilan} grafik çizildi")


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if not a or a[0] not in ("durum", "paket", "grafik"):
        sys.exit(__doc__)
    if a[0] == "durum":
        S = setler(a[1] if len(a) > 1 else None)
        if not S:
            sys.exit("Set bulunamadı.")
        sonuc = [olc(k, "--liste" in sys.argv) for k in S]
        print(f"\nToplam: {sum(sonuc)}/{len(sonuc)} set geçti.")
        sys.exit(0 if all(sonuc) else 1)
    for k in setler(a[1]):
        (paket if a[0] == "paket" else grafik)(k)


if __name__ == "__main__":
    main()
