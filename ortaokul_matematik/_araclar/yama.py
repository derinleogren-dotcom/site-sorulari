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
for (k, t), d in D.items(): json.dump(d, open(f"{_yol(k, t)}/sorular.json", "w"), ensure_ascii=False, indent=1)
for h in hata: print("!!", *h)
print("yama:", say)
