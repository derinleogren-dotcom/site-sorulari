#!/usr/bin/env python3
"""Soru havuzunu okur; Denetim, Bölüm ve Sonuç motorlarının ortak aracı (hiçbir şeyi değiştirmez).

FeWrite klasöründe:
  python3 havuz.py                      bölümler ve soru sayıları
  python3 havuz.py 10-1-6/613 9-4/33    soruları cevapsız yazar (--cevap: anahtar ve çözümle)

Soru adı: 10-1-6/613 konu sorusu · 10-1/33 bölümün ilk 100 sorusu · 10-1/D1001 deneme sorusu
"""
import functools, hashlib, json, re, runpy, subprocess, sys, tempfile
from pathlib import Path

JSC = "/System/Library/Frameworks/JavaScriptCore.framework/Versions/Current/Helpers/jsc"
ROMA = ("I", "II", "III", "IV", "V")
OS = {"S1": ["Yalnız I", "Yalnız II", "I ve II", "I ve III", "II ve III"], "S2": ["Yalnız I", "Yalnız II", "I ve II", "I ve III", "I, II ve III"],
      "S3": ["Yalnız I", "Yalnız III", "I ve II", "II ve III", "I, II ve III"], "S4": ["Yalnız II", "Yalnız III", "I ve II", "I ve III", "II ve III"],
      "S5": ["Yalnız I", "Yalnız II", "Yalnız III", "I ve III", "II ve III"], "S6": ["Yalnız III", "I ve II", "I ve III", "II ve III", "I, II ve III"]}


@functools.lru_cache(None)
def kok():
    """FeWrite klasörü: önce çalışılan klasörde, sonra bu betiğin bulunduğu yerde aranır."""
    for bas in (Path.cwd(), Path(__file__).resolve()):
        for d in (bas, *bas.parents):
            if (d / "soru-havuzu/kaynak/derle.py").exists():
                return d
    sys.exit("Soru havuzu bulunamadı. Komutu FeWrite klasöründe çalıştır.")


def oku(yol):
    return json.loads(Path(yol).read_text(encoding="utf-8"))


@functools.lru_cache(None)
def ana_havuz():
    """Derlenmiş havuz: {"10-1": {"ad", "sinif", "sorular", "baglamlar", "denemeSorular", …}}"""
    K = kok() / "soru-havuzu/kaynak"
    d = runpy.run_path(str(K / "derle.py"))
    parca = ["var window=this;window.HAVUZ={};"]
    parca += [p.read_text(encoding="utf-8") for p in sorted(K.glob("[0-9]*.js"), key=lambda p: (int(p.name.split("-")[0]), p.name))]
    veri = lambda x: json.dumps(x, ensure_ascii=True)
    parca.append(d["APPLY_EXAMS"].replace("EXAM_DATA", veri(d["exam_data"](K / "denemeler.json"))))
    parca.append(d["APPLY_TOPICS"].replace("TOPIC_DATA", veri(d["topic_data"](K / "konular.json", oku(K / "gs3-duzenekler.json"))), 1))
    parca.append("print(JSON.stringify(window.HAVUZ));")
    if not Path(JSC).exists():
        sys.exit("Havuz yalnız Mac'te okunabiliyor (JavaScriptCore bulunamadı).")
    with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as f:
        f.write("\n".join(parca))
        f.flush()
        r = subprocess.run([JSC, f.name], capture_output=True)
    if r.returncode or not r.stdout.strip():
        sys.exit("Havuz okunamadı: " + (r.stderr or r.stdout).decode("utf-8", "replace")[:300])
    return json.loads(r.stdout)


@functools.lru_cache(None)
def sorular():
    """Bütün sorular: {"10-1-6/613": {"ad", "bolum", "konu", "q", "bg", "taslak"}}"""
    o = {}

    def ekle(ad, bolum, konu, q, bg, taslak=False):
        o.setdefault(ad, {"ad": ad, "bolum": bolum, "konu": konu, "q": q, "bg": bg, "taslak": taslak})

    for b, h in ana_havuz().items():
        for q in h["sorular"]:
            konu = f"{b}-{q['id'] // 100}" if q["id"] > 100 else None
            ekle(f"{konu or b}/{q['id']}", b, konu, q, (h.get("baglamlar") or {}).get(q.get("bg")))
        for q in h.get("denemeSorular") or []:
            ekle(f"{b}/D{q['id']}", b, None, q, (h.get("denemeBaglamlar") or {}).get(q.get("bg")) or (h.get("baglamlar") or {}).get(q.get("bg")))
    T = kok() / "soru-havuzu/taslak"
    for p in sorted(T.glob("konu/*/sorular.json")):
        bag = oku(p.with_name("baglamlar.json")) if p.with_name("baglamlar.json").exists() else {}
        for q in oku(p):
            ekle(f"{p.parent.name}/{q['id']}", p.parent.name.rsplit("-", 1)[0], p.parent.name, q, bag.get(q.get("bg")), True)
    for p in sorted(T.glob("*/havuz-*.json")):
        bolum = oku(p.with_name("bolum.json")) if p.with_name("bolum.json").exists() else {}
        for q in oku(p):
            ekle(f"{p.parent.name}/{q['id']}", p.parent.name, None, q, (bolum.get("baglamlar") or {}).get(q.get("bg")), True)
    return o


def bul(ad):
    """Adı düzeltip soruyu getirir: 10-1/1001 → 10-1/D1001, 10-1/613 → 10-1-6/613; bulunmazsa None."""
    S = sorular()
    m = re.fullmatch(r"(\d+-\d+)(-\d+)?/(D?)(\d+)", ad.strip())
    if not m:
        return None
    no = int(m[4])
    aday = [f"{m[1]}/D{no}"] if m[3] or no > 1000 else [ad.strip()] if m[2] else [f"{m[1]}/{no}", f"{m[1]}-{no // 100}/{no}"]
    return next((S[a] for a in aday if a in S), None)


# ---------------------------------------------------------------- soru listesi
def md_listesi(yol):
    """İçerik dosyasındaki 'Havuz no' tablolarından [(soru adı, yeri)]."""
    o, kod, bas, sutun, say = [], "", "", None, 0
    for s in Path(yol).read_text(encoding="utf-8").splitlines():
        if s.startswith("#"):
            bas, sutun, say = re.sub(r"^#+\s*(\d+\.\s*)?|\s*\(.*", "", s), None, 0
        m = re.search(r"Havuzda\w*\b[^`]*`(\d+-\d+(?:-\d+)?)`", s)
        if m:
            kod, say = m[1], 0
        if not s.startswith("|"):
            sutun = None
            continue
        h = [x.strip().strip("`") for x in s.strip().strip("|").split("|")]
        if h[0] == "Havuz no":
            bulunan = [x for x in h[1:] if x]
        elif "Havuz no" in h:
            sutun = h.index("Havuz no")
            continue
        elif sutun is not None and len(h) > sutun and re.fullmatch(r"[\d/D-]*\d", h[sutun]):
            bulunan = [h[sutun]]
        else:
            continue
        for x in bulunan:
            say += 1
            o.append((x if "/" in x else f"{kod}/{x}", f"{Path(yol).stem} · {bas} {say}"))
    return o


def icerik_dosyalari(kod):
    """10-1 → bölümün bütün içerik dosyaları; 10-1-6 → yalnız o konunun dosyası."""
    Y = kok() / "icerik-yonergesi"
    bolum = "-".join(kod.split("-")[:2])
    hepsi = sorted((Y / bolum).glob(f"{bolum}-*.md")) + sorted(Y.glob(f"Ornek_{bolum}-*.md"))
    return hepsi if kod == bolum else [p for p in hepsi if re.search(rf"(^|_){re.escape(kod)}(_|$)", p.stem)]


def test_listesi(yol):
    """Dizgi JSON'undaki soruları havuz kaydı biçimine çevirir (testin kendi soruları)."""
    t = oku(yol)
    if isinstance(t, list):
        t = {"sorular": t}
    o = []
    for q in t.get("sorular", []):
        if q.get("havuz"):
            o.append((bul(q["havuz"]) or q["havuz"], f"{Path(yol).stem} {q.get('no', '')}"))
            continue
        if not (q.get("sec") or q.get("cevap")):          # açık uçlu soru
            continue
        bg = next((b for b in (t.get("baglamlar") or {}).values() if q.get("no") in b.get("sorular", [])), None)
        kayit = {"id": q["no"], "on": q.get("gv", ""), "onc": q.get("onculler") or [], "ks": q.get("kok", ""), "sec": q.get("sec") or [],
                 "c": q.get("cevap"), "cz": q.get("coz", "") or " ".join(q.get("coz_adim", [])), "kaz": q.get("oc") or ""}
        if q.get("sutun"):
            kayit["iki"] = {"h": q["sutun"], "r": [s.split("|") for s in kayit["sec"]]}
        ad = f"{Path(yol).stem}#{q['no']}"
        o.append(({"ad": ad, "bolum": None, "konu": None, "q": kayit, "bg": {"metin": bg.get("metin", ""), "gs": bg.get("gorsel")} if bg else None, "taslak": False}, f"{Path(yol).stem} {q['no']}"))
    return o


def liste(adlar):
    """Bölüm (10-1), konu (10-1-6), soru adı, .md ya da .json dosyası → [{"ad", "yer", "kayit"}]"""
    o = []

    def ekle(x, yer):
        k = x if isinstance(x, dict) else bul(x)
        o.append({"ad": k["ad"] if k else x, "yer": yer, "kayit": k})

    for a in adlar:
        if a.endswith(".md"):
            dosya = [a]
        elif a.endswith(".json"):
            for x, yer in test_listesi(a):
                ekle(x, yer)
            continue
        elif re.fullmatch(r"\d+-\d+(-\d+)?", a):
            dosya = icerik_dosyalari(a)
            if not dosya:
                sys.exit(f"{a} için icerik-yonergesi içinde dosya yok.")
        else:
            ekle(a, "")
            continue
        for d in dosya:
            for x, yer in md_listesi(d):
                ekle(x, yer)
    return o


# ---------------------------------------------------------------- metin ve iz
def duz(t):
    return re.sub(r"[{}]|__", "", re.sub(r"<[^>]+>", " ", re.sub(r"\s*<br\s*/?>\s*", "\n", str(t))))


def secenekler(q):
    if q.get("iki"):
        return [" | ".join(map(duz, r)) for r in q["iki"]["r"]]
    return [duz(x) for x in q.get("sec") or OS.get(q.get("os"), [])]


def _veri(o):
    s = []
    if o.get("tb"):
        s.append("[Tablo] " + "\n        ".join(" | ".join(duz(x).replace("\n", " ") for x in r) for r in [o["tb"].get("h") or []] + o["tb"].get("r", [])))
    if o.get("cizim"):
        s.append("[Görsel] " + duz(o["cizim"]))
    ham = {a: o[a] for a in ("gr", "gs") if o.get(a)}
    if ham:
        s.append("[Çizim verisi] " + json.dumps(ham, ensure_ascii=False, separators=(",", ":")).replace('"', "")[:1500])
    return s


def baglam_metni(k):
    b = k["bg"]
    return "\n".join([duz(b.get("metin", ""))] + _veri(b) + (["Verilen: " + duz(b["sab"])] if b.get("sab") else [])) if b else ""


def metin(k, cevap=False):
    q, s = k["q"], []
    if q.get("on"):
        s.append(duz(q["on"]))
    s += _veri(q)
    if q.get("ks2"):
        s.append(duz(q["ks2"]))
    s += [f"{a}. {duz(x)}" for a, x in zip(ROMA, q.get("onc") or [])]
    if q.get("sab"):
        s.append("Verilen: " + duz(q["sab"]))
    s.append("SORU: " + duz(q["ks"]))
    if q.get("iki"):
        s.append("   " + " | ".join(map(duz, q["iki"]["h"])))
    s += [f"{a}) {x}" for a, x in zip("ABCDE", secenekler(q))]
    if cevap:
        s.append(f"Cevap: {q['c']}\nÇözüm: {duz(q.get('cz') or '')}")
    return "\n".join(s)


def _iz(x):
    return hashlib.sha1(json.dumps(x, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:12]


def iz(k):
    """Sorunun parmak izi: metin (yazı, tablo, doğru cevap) · cizim (görsel, grafik) · cozum."""
    q, b = k["q"], k["bg"] or {}
    return {"metin": _iz([[q.get(a) for a in ("on", "ks", "ks2", "onc", "sab", "iki", "tb", "c")], secenekler(q), [b.get(a) for a in ("metin", "tb", "sab") if a != "sab" or b.get(a)]]),
            "cizim": _iz([x.get(a) for x in (q, b) for a in ("gs", "gr")]), "cozum": _iz(q.get("cz"))}


if __name__ == "__main__":
    adlar = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not adlar:
        for b, h in ana_havuz().items():
            print(f"{b:5} {h['ad']:32} {len(h['sorular'])} soru" + (f" + {len(h['denemeSorular'])} deneme sorusu" if h.get("denemeSorular") else ""))
        t = [k for k in sorular().values() if k["taslak"]]
        print(f"Havuz dışı taslak: {len(t)} soru")
    for x in liste(adlar):
        print(f"\n=== {x['ad']}" + (f" ({x['yer']})" if x["yer"] else ""))
        if not x["kayit"]:
            print("bulunamadı")
            continue
        if x["kayit"]["bg"]:
            print("BAĞLAM: " + baglam_metni(x["kayit"]))
        print(metin(x["kayit"], "--cevap" in sys.argv))
