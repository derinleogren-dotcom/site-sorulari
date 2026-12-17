#!/usr/bin/env python3
"""Hat soruları için dizgi denetimi ve mekanik düzeltme (Hat_Kalite_Standardi.md HK1–HK2).

Kullanım:
  python3 standart/araclar/hat_dizgi.py denetle <hat|klasör> [--liste]   # kusur say, dosya yazmaz
  python3 standart/araclar/hat_dizgi.py duzelt  <klasör> [...]           # düzelt, sorular.json / havuz.json yazar
  hat: universite, olimpiyat, ib · klasör: universite/kimya/FK1_Birinci_Yasa

Düzeltilenler:
- kökteki Markdown tablo → `tablo` alanı;
- X_y ve X_{..} → <sub>; ^n ve ^{..} → <sup>;
- \\cdot, \\times, \\Delta gibi LaTeX parçaları;
- sayıdan önce gelen kısa çizgi → eksi işareti.
Düzeltmeden sonra bölüm yeniden derlenir (blok_derle.py); kalan kusur elle düzeltilir.
"""
import glob, json, re, sys
from pathlib import Path

KOK = Path(__file__).resolve().parents[2]
HATLAR = {"universite": "universite/kimya/*/sorular.json", "olimpiyat": "olimpiyat/kimya/*/sorular.json", "ib": "ib/kimya/*/havuz.json"}
METIN_ALAN = ("kok", "stem", "stimulus", "aciklama", "explanation", "ilke", "veri", "sonuc")
LISTE_ALAN = ("secenekler", "options")
SOZLUK_ALAN = ("celdiriciler", "distractors")
HARF = r"A-Za-z0-9α-ωΑ-ΩçğıöşüÇĞİÖŞÜ°′"
KUSUR = {
    "alt_cizgi": re.compile(rf"(?<=[{HARF})\]])_(?:\{{|[{HARF}+\-])"),
    "sapka": re.compile(r"\^(?:\{|\(|[\-−+0-9A-Za-zα-ω])"),
    "latex": re.compile(r"\\(?:frac|cdot|times|Delta|alpha|beta|gamma|mu|pi|sigma|mathrm|text|rightarrow|to|leftrightarrow|circ|pm)\b"),
    "md_tablo": re.compile(r"(?m)^\s*\|.*\|\s*$\n^\s*\|?\s*:?-{3,}"),
}
LATEX = {r"\cdot": "·", r"\times": "×", r"\Delta": "Δ", r"\alpha": "α", r"\beta": "β", r"\gamma": "γ", r"\mu": "μ", r"\pi": "π",
         r"\sigma": "σ", r"\rightarrow": "→", r"\to": "→", r"\leftrightarrow": "⇌", r"\circ": "°", r"\pm": "±"}


def sorular(d):
    """(liste adı, soru) çiftleri: üniversite/olimpiyat sorular+kopru, IB items (+ parts)."""
    if "items" in d:
        for q in d["items"]:
            yield q
            for p in q.get("parts") or []:
                if isinstance(p, dict):
                    yield p
    else:
        for ad in ("sorular", "kopru"):
            yield from d.get(ad, [])


def metinler(q):
    for a in METIN_ALAN:
        if isinstance(q.get(a), str):
            yield a, None, q[a]
    for a in LISTE_ALAN:
        for i, s in enumerate(q.get(a) or []):
            if isinstance(s, str):
                yield a, i, s
    for a in SOZLUK_ALAN:
        v = q.get(a)
        if isinstance(v, dict):
            for k, s in v.items():
                if isinstance(s, str):
                    yield a, k, s


def kusurlar(q):
    k = {}
    for _, _, s in metinler(q):
        for ad, r in KUSUR.items():
            n = len(r.findall(s))
            if n:
                k[ad] = k.get(ad, 0) + n
    return k


def satir_hucre(s):
    s = s.strip()
    if s.startswith("|"): s = s[1:]
    if s.endswith("|"): s = s[:-1]
    return [h.strip() for h in s.split("|")]


def tablo_ayir(metin):
    """Metindeki ilk Markdown tabloyu ayırır: (kalan metin, tablo ya da None)."""
    sat = metin.split("\n")
    for i in range(len(sat) - 1):
        if sat[i].strip().startswith("|") and re.match(r"^\s*\|?\s*:?-{3,}", sat[i + 1]):
            j = i + 2
            while j < len(sat) and sat[j].strip().startswith("|") and not (j + 1 < len(sat) and re.match(r"^\s*\|?\s*:?-{3,}", sat[j + 1])):
                j += 1
            t = {"baslik": satir_hucre(sat[i]), "satirlar": [satir_hucre(x) for x in sat[i + 2:j]]}
            once = "\n".join(sat[:i]).strip()
            t["paragraf"] = len([x for x in re.split(r"\n\s*\n", once) if x.strip()]) if once else 0
            kalan = "\n".join(sat[:i]).rstrip() + ("\n\n" if sat[:i] and sat[j:] else "") + "\n".join(sat[j:]).lstrip()
            return re.sub(r"\n{3,}", "\n\n", kalan).strip(), t
    return metin, None


def _klasorler():
    adlar = set()
    for g in HATLAR.values():
        for p in KOK.glob(g):
            ad = p.parent.name
            adlar.add(ad)
            if "_" in ad:
                adlar.add(ad.split("_", 1)[1])
    return sorted((a for a in adlar if "_" in a), key=len, reverse=True)


KLASOR = None


def _sub(m):
    """Alt indis: küçük harf dizisinden sonra büyük harf ya da Δ gelirse orada biter (Δ_buhS → Δ<sub>buh</sub>S)."""
    g = m.group(1)
    k = re.match(r"[a-zçğıöşü°′]+(?=[A-ZÇĞİÖŞÜΔ])", g) if len(g) > 2 else None
    if k:
        return f"<sub>{k.group(0)}</sub>{g[k.end():]}"
    k = re.search(r"Δ", g)
    if k and k.start() > 0:
        return f"<sub>{g[:k.start()]}</sub>{g[k.start():]}"
    return f"<sub>{g}</sub>"


def duz(s):
    global KLASOR
    if KLASOR is None:
        KLASOR = _klasorler()
    korunan = []
    for ad in KLASOR:
        if ad in s:
            s = s.replace(ad, f"\x00{len(korunan)}\x00")
            korunan.append(ad)
    s = _duz(s)
    for i, ad in enumerate(korunan):
        s = s.replace(f"\x00{i}\x00", ad)
    return s


def _duz(s):
    for a, b in LATEX.items():
        s = re.sub(re.escape(a) + r"(?![A-Za-z])", b, s)
    s = re.sub(r"\\(?:mathrm|text)\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\frac\{([^}]*)\}\{([^}]*)\}", lambda m: f"({m.group(1)})/({m.group(2)})" if re.search(r"[ +\-−]", m.group(1) + m.group(2)) else f"{m.group(1)}/{m.group(2)}", s)
    s = re.sub(rf"(?<=[{HARF})\]])_\{{([^}}]+)\}}", r"<sub>\1</sub>", s)
    s = re.sub(rf"(?<=[{HARF})\]])_([{HARF}+\-]+(?:,[{HARF}]+)*)", _sub, s)
    s = re.sub(r"\^\(((?:[^()]|\([^()]*\))*)\)", lambda m: "<sup>(" + m.group(1).replace("-", "−") + ")</sup>", s)
    s = re.sub(r"\^\{([^}]+)\}", lambda m: "<sup>" + m.group(1).replace("-", "−") + "</sup>", s)
    s = re.sub(r"\^([\-−+]?[0-9]+[+\-−]?|[\-−+]?[A-Za-zα-ω])", lambda m: "<sup>" + m.group(1).replace("-", "−") + "</sup>", s)
    s = re.sub(r"(?:(?<=^)|(?<=[\s(=;:/]))-(?=\d)", "−", s)
    return s


def duzelt_soru(q):
    for a in ("kok", "stem", "stimulus"):
        if isinstance(q.get(a), str):
            tablolar = []
            while True:
                kalan, t = tablo_ayir(q[a])
                if not t:
                    break
                q[a] = kalan
                tablolar.append(t)
            if tablolar:
                eski = q.get("tablo")
                hepsi = ([eski] if isinstance(eski, dict) else list(eski or [])) + tablolar
                q["tablo"] = hepsi[0] if len(hepsi) == 1 else hepsi
    for a, i, s in list(metinler(q)):
        y = duz(s)
        if y != s:
            if i is None: q[a] = y
            else: q[a][i] = y
    t = q.get("tablo")
    for tt in ([t] if isinstance(t, dict) else t or []):
        tt["baslik"] = [duz(h) for h in tt.get("baslik", [])]
        tt["satirlar"] = [[duz(h) for h in r] for r in tt.get("satirlar", [])]


def tablolar(q):
    t = q.get("tablo")
    return [t] if isinstance(t, dict) else list(t or [])


def tablo_md(t):
    b = t.get("baslik", [])
    e = lambda x: x.replace("|", "\\|")
    o = ["| " + " | ".join(map(e, b)) + " |", "|" + "---|" * len(b)] + ["| " + " | ".join(map(e, r)) + " |" for r in t.get("satirlar", [])]
    return "\n".join(o + ([f"*{t['not']}*"] if t.get("not") else []))


def kok_ile_tablo(q, alan="kok", bicim=tablo_md):
    """Kök ve tablo(lar): her tablo kökteki eski yerine, `paragraf` kadar paragraftan sonra (HK2); yoksa son paragraftan önce."""
    k = q.get(alan) or ""
    ts = tablolar(q) if alan in ("kok", "stem") else []
    if not ts:
        return k
    p = [x for x in re.split(r"\n\s*\n", k) if x.strip()]
    for t in reversed(ts):
        yer = t.get("paragraf", max(len(p) - 1, 0))
        p.insert(min(yer, len(p)), bicim(t))
    return "\n\n".join(p)


def dosyalar(hedef):
    if hedef in HATLAR:
        return sorted(KOK.glob(HATLAR[hedef]))
    p = Path(hedef)
    p = p if p.is_absolute() else KOK / p
    if p.is_file():
        return [p]
    return [x for x in (p / "sorular.json", p / "havuz.json") if x.exists()]


def yaz(p, d):
    ib = p.name == "havuz.json"
    metin = json.dumps(d, ensure_ascii=False, indent=2 if ib else 1)
    eski = p.read_text(encoding="utf-8")
    p.write_text(metin + ("\n" if eski.endswith("\n") else ""), encoding="utf-8")


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("denetle", "duzelt"):
        print(__doc__); sys.exit(2)
    is_, hedefler, liste = sys.argv[1], [a for a in sys.argv[2:] if not a.startswith("--")], "--liste" in sys.argv
    top, soru_k, n = {}, 0, 0
    for h in hedefler:
        for p in dosyalar(h):
            d = json.loads(p.read_text(encoding="utf-8"))
            if is_ == "duzelt":
                for q in sorular(d):
                    duzelt_soru(q)
                yaz(p, d)
            for q in sorular(d):
                n += 1
                k = kusurlar(q)
                if k:
                    soru_k += 1
                    for a, v in k.items(): top[a] = top.get(a, 0) + v
                    if liste:
                        print(f"  {p.parent.name}#{q.get('no', q.get('id'))}: {k}")
    print(f"{'düzeltildi; ' if is_ == 'duzelt' else ''}{n} soru, kusurlu {soru_k}: {top or 'yok'}")
    sys.exit(1 if soru_k else 0)


if __name__ == "__main__":
    main()
