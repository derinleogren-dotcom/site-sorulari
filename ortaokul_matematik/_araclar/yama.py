#!/usr/bin/env python3
"""Ayrı çözücünün bulduğu kusurların düzeltmeleri (yamalar/*.py): python3 yama.py [KOD …]. uret.py --yaz sonunda kendiliğinden çalışır; yeniden çalıştırmak güvenlidir.
yama(KOD, "T12" ya da "O5", (eski metin, yeni metin), …, g=("tablo", …), alan=değer): metin bütün alanlarda değiştirilir. Eski metin de yenisi de yoksa hata verir."""
import json, os, sys, glob
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); R = os.path.dirname(H)
import cizim
ist = set(sys.argv[1:]); D, hata, say = {}, [], 0
def _yol(k, t): return f"{R}/{'8' if k.startswith('M.') else k.split('.')[1]}_sinif/{k}/{t}"
def G(tur, *a, **kw): return tur, a, kw
def _don(x, f): return f(x) if isinstance(x, str) else [_don(y, f) for y in x] if isinstance(x, list) else {k: _don(v, f) for k, v in x.items()} if isinstance(x, dict) else x
def yama(k, n, *deg, g=None, **alan):
    global say
    if ist and k not in ist: return
    t = "OYSS" if n[0] == "O" else "test"
    if (k, t) not in D: D[k, t] = json.load(open(f"{_yol(k, t)}/sorular.json"))
    L = D[k, t]["sorular"]; i = next(i for i, q in enumerate(L) if q["no"] == int(n[1:])); q = L[i]; say += 1
    for a, b in deg:
        s = json.dumps(_don(q, lambda x: x), ensure_ascii=False); v = lambda z: json.dumps(z, ensure_ascii=False)[1:-1] in s
        if v(b): continue
        if not v(a): hata.append((k, n, "metin bulunamadı", a[:60])); continue
        q = _don(q, lambda x: x.replace(a, b))
    q.update(alan)
    if g:
        for z in ("gorsel_bekleyen", "gorsel_istem", "tablo", "belge"): q.pop(z, None)
        tur, a, kw = g; ad = f"gorseller/{q['no']:03d}_{tur}.svg"; q["gorsel"] = ad; q["uyaran"] = tur if tur in ("tablo", "belge") else "grafik" if tur in ("sutun", "cizgi", "daire", "nokta", "yatay") else "model"
        q["cizim"] = {"tur": q["uyaran"], "tarif": ad, "etiketler": [], "sizdirma": "Cevabı veren işaret yok."}
        os.makedirs(f"{_yol(k, t)}/gorseller", exist_ok=True); open(f"{_yol(k, t)}/{ad}", "w").write(getattr(cizim, tur)(*a, **kw))
    L[i] = q
def cizimde(k, n, *deg):
    """Var olan SVG'de değişiklik: (eski, yeni) çiftleri; yeni metin zaten varsa atlar."""
    if ist and k not in ist: return
    t = "OYSS" if n[0] == "O" else "test"; f = glob.glob(f"{_yol(k, t)}/gorseller/{int(n[1:]):03d}_*.svg")[0]; s = open(f).read()
    for a, b in deg:
        if a in s: s = s.replace(a, b)
        elif b and b not in s: hata.append((k, n, "çizimde bulunamadı", a[:60]))
    open(f, "w").write(s)
def harf(k, no, h, dogru):
    """Doğru şıkkı (metni `dogru`) h harfine taşır; oradaki şıkla yer değiştirir."""
    if ist and k not in ist: return
    if (k, "test") not in D: D[k, "test"] = json.load(open(f"{_yol(k, 'test')}/sorular.json"))
    q = next(q for q in D[k, "test"]["sorular"] if q["no"] == no); s = q["secenekler"]; i, e = "ABCD".index(h), q["cevap"]
    if s["ABCD".index(e)] != dogru: hata.append((k, no, "doğru şık metni tutmuyor", dogru)); return
    if e == h: return
    j = "ABCD".index(e); s[i], s[j] = s[j], s[i]; c = q["celdiriciler"]; c[e] = c.pop(h); q["celdiriciler"] = dict(sorted(c.items())); q["cevap"] = h
for f in sorted(glob.glob(f"{H}/yamalar/*.py")): exec(compile(open(f).read(), f, "exec"))
# Adı A-D olan nesneler şık olunca "A) C" gibi yazılmasın: şık harfi nesnenin harfiyle aynı olur.
for f in glob.glob(f"{R}/*_sinif/*/test/sorular.json"):
    k = f.split("/")[-3]
    if ist and k not in ist: continue
    for q in D.setdefault((k, "test"), D.get((k, "test")) or json.load(open(f)))["sorular"]:
        s = [str(x) for x in q.get("secenekler") or []]
        if len(s) == 4 and sorted(x[0] for x in s if x) == list("ABCD") and len({x[1:] for x in s}) == 1 and [x[0] for x in s] != list("ABCD"):
            m = {"ABCD"[i]: x[0] for i, x in enumerate(s)}; q["secenekler"] = sorted(q["secenekler"]); q["cevap"] = m[q["cevap"]]; q["celdiriciler"] = dict(sorted((m[a], b) for a, b in q["celdiriciler"].items())); print("şık sırası", k, q["no"], q["cevap"])
# Renk adı taşıyan dilim, sütun ve çizgiler adındaki renkle çizilir (adı "Kırmızı" olan sütun mavi olmasın).
import re
AD = {"kırmızı": "#d9465f", "mavi": "#2563eb", "sarı": "#f2c21a", "yeşil": "#15936b", "mor": "#7c5cc4", "turuncu": "#ee8420", "gri": "#8a96a3", "siyah": "#2b333c", "pembe": "#f29cb7", "beyaz": "#f1f4f7", "lacivert": "#1e3a8a"}
def _ad(s): m = re.match("(" + "|".join(AD) + r")\b", s.strip().replace("İ", "i").replace("I", "ı").lower()); return m and AD[m[1]]
def renkle(f):
    s = open(f).read(); T = re.split(r"(<[^>]+/>|<text[^>]*>.*?</text>)", s); son = None; harita = {}
    for i, e in enumerate(T):
        if e.startswith("<rect") or (e.startswith("<line") and 'stroke-width="3"' in e): son = i
        m = re.match(r"<text[^>]*>([^<]*)</text>", e); r = m and _ad(m[1])
        if not r or son is None: continue
        c = re.search(r'(fill|stroke)="(#[0-9a-f]{6})"', T[son]); b = re.search(r'width="([\d.]+)" height="([\d.]+)"', T[son])
        if not c or c[2] in (r, "#ffffff", "#e6eaf0", "#d5dbe3", "#1f2a33"): son = None; continue
        if T[son].startswith("<line") or b and b[1] == b[2] and float(b[1]) in (14, 18): harita[c[2]] = r
        else: T[son] = T[son].replace(c[0], f'fill="{r}"').replace('stroke="none"', 'stroke="#46566b"')
        son = None
    s = "".join(T)
    if harita:
        s = re.sub("#[0-9a-f]{6}", lambda m: harita.get(m[0], m[0]), s)
        if "_daire" in f and set(harita.values()) & {AD["beyaz"], AD["sarı"]}: s = re.sub(r'(<text[^>]*) fill="#fff"', r'\1 fill="#1f2a33"', s).replace('stroke="#fff"', 'stroke="#46566b"')
    return s
ACIK_AD = {"kırmızı": "#f8cfd7", "mavi": "#cfe0ff", "sarı": "#fff0b3", "yeşil": "#c9ecd9", "beyaz": "#ffffff", "mor": "#dfd6f5", "turuncu": "#ffe3b0", "gri": "#dfe4ea"}
def kart_renkle(f):
    """Üstünde renk adı yazan kart, etiket ve kutunun zemini o renkte olur."""
    T = re.split(r"(<[^>]+/>|<text[^>]*>.*?</text>)", open(f).read()); son = None
    for i, e in enumerate(T):
        if re.match(r"<(rect|path)", e) and re.search(r'fill="#[0-9a-f]{6}"', e) and 'fill="#1f2a33"' not in e: son = i
        m = re.match(r"<text[^>]*>([^<]*)</text>", e); r = m and re.match("(" + "|".join(ACIK_AD) + r")\b", m[1].strip().replace("İ", "i").replace("I", "ı").lower())
        if r and son is not None: T[son] = re.sub(r'fill="#[0-9a-f]{6}"', f'fill="{ACIK_AD[r[1]]}"', T[son], count=1); son = None
    return "".join(T)
for f in glob.glob(f"{R}/*_sinif/*/*/gorseller/*.svg"):
    if (not ist or f.split("/")[-4] in ist) and re.search("_(kartlar|etiket|fkart|akis)", f):
        s = kart_renkle(f)
        if s != open(f).read(): open(f, "w").write(s); print("renk", f[len(R) + 9:])
    if (not ist or f.split("/")[-4] in ist) and re.search("_(sutun|yatay|daire|cizgi)", f):
        s = renkle(f)
        if s != open(f).read(): open(f, "w").write(s); print("renk", f[len(R) + 9:])
for (k, t), d in D.items(): json.dump(d, open(f"{_yol(k, t)}/sorular.json", "w"), ensure_ascii=False, indent=1)
for h in hata: print("!!", *h)
print("yama:", say)
