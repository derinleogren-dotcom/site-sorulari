#!/usr/bin/env python3
"""Kazanım dosyasındaki (kazanim/<KOD>.py) kararları sete işler: python3 uret.py M.8.1.3.1 [--yaz]
birak(no..) / onar(no, alan=...) / yeni(no, ...) test; oonar / oyeni OYSS. --yaz olmadan yalnız denetler.
Her `yeni` sorunun `v` ifadesi (Python) True olmalıdır: cevap hesapla doğrulanır."""
import sys, os, re, json, collections, math, random
from fractions import Fraction as Fr
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import cizim
R = os.path.dirname(H); kod = sys.argv[1]; YAZ = "--yaz" in sys.argv
S = "8" if kod.startswith("M.") else kod.split(".")[1]; KL = f"{R}/{S}_sinif/{kod}"
D = {t: json.load(open(f"{KL}/{t}/sorular.json")) for t in ("test", "OYSS")}
Q = {t: {q["no"]: q for q in D[t]["sorular"]} for t in D}
hata, istem, karar, kayit = [], [], {"test": {}, "OYSS": {}}, []
CIKTI = D["test"]["sorular"][0]["ogrenme_ciktisi"]
KN = {"kol": "kolay", "ort": "orta", "zor": "zor"}
MAN = {"öncüllü": "K1", "uzun": "K10", "sırala": "K7", "eşleştir": "K6", "DY": "K9", "hesap": "K4", "değil": "K3", "karar": "K8", "görüş": "K13", "çift": "K5", "kural": "K12", "çıkarım": "K2"}
KISA = {"KG%d" % i for i in range(1, 30)}
def sayi(s):
    t = re.sub(r"<[^>]+>", "", s).replace("−", "-").replace(" ", "").replace(",", ".")
    m = re.match(r"^(%?-?\d+(?:\.\d+)?)(?:/(\d+))?(?:°|cm²?|cm³|m²?|km|TL|birim|kg|g|L|mL|%|dk|adet)?$", t)
    return float(m[1].strip("%")) / float(m[2] or 1) if m else None
def kokay(kok):
    """Son paragraf soru cümlesidir ve kalın basılır."""
    return kok.strip()
def _gorsel(t, no, q, g, islev):
    for a in ("gorsel", "gorsel_bekleyen", "gorsel_istem", "cizim", "tablo", "belge", "metin", "gorsel_islev"): q.pop(a, None)
    if not g: return
    tur, *a = g; q["gorsel_islev"] = islev or "Öğrenci soruyu çözmek için gereken veriyi yalnız görselden alır."
    if tur == "ai":
        ad = f"{kod.replace('.', '')}_{'O' if t == 'OYSS' else 'T'}{no:03d}"; q["gorsel"] = f"gorseller/{ad}.png"; q["gorsel_bekleyen"] = not os.path.exists(f"{KL}/{t}/gorseller/{ad}.png")
        if not q["gorsel_bekleyen"]: del q["gorsel_bekleyen"]
        q["uyaran"] = "görsel"; istem.append(dict(ad=ad + ".png", hedef=f"ortaokul_matematik/{S}_sinif/{kod}/{t}/gorseller/{ad}.png", istem=a[0], etiket=a[1] if len(a) > 1 else []))
        q["gorsel_istem"] = a[0]; return
    kw = a.pop() if a and isinstance(a[-1], dict) and a[-1].get("_kw") else {}; kw = {k: v for k, v in kw.items() if k != "_kw"}
    s = getattr(cizim, tur)(*a, **kw); ad = f"gorseller/{no:03d}_{tur}.svg"; q["gorsel"] = ad; q["uyaran"] = {"tablo": "tablo", "belge": "belge", **dict.fromkeys(("sutun", "cizgi", "daire", "nokta", "yatay"), "grafik")}.get(tur, "model")
    q["cizim"] = {"tur": q["uyaran"], "tarif": ad, "etiketler": [], "sizdirma": "Cevabı veren işaret yok."}
    if YAZ: os.makedirs(f"{KL}/{t}/gorseller", exist_ok=True); open(f"{KL}/{t}/{ad}", "w").write(s)
def G(tur, *a, **kw): return (tur, *a, dict(kw, _kw=1)) if kw else (tur, *a)
def birak(*nos, t="test"):
    for n in nos: karar[t][n] = "birak"
def _ortak(q, d):
    q["ogrenme_ciktisi"] = q.get("ogrenme_ciktisi") or CIKTI; q["duzeltme"] = d; q["surum"] = int(q.get("surum") or 1) + 1
def onar(no, **k):
    q = Q["test"][no]; karar["test"][no] = "onar"; _ortak(q, "onar"); 
    if "g" in k: _gorsel("test", no, q, k.pop("g"), k.pop("islev", ""))
    if "s" in k: _sec(q, k.pop("s"), k.pop("c"))
    q.update(k)
_harf = collections.Counter(); _son = []
def _sec(q, s, c):
    """s[0] doğru; c: çeldirici gerekçeleri (s[1:] sırasıyla)."""
    if len(s) != 4 or len(set(s)) != 4 or len(c) != 3: hata.append((q["no"], "şık/gerekçe sayısı ya da aynı şık", s)); return
    if len(set(c)) < 3 or any(len(x.split()) < 4 for x in c): hata.append((q["no"], "gerekçe aynı ya da kısa", c))
    n = [sayi(x) for x in s]; onc = [re.match(r"^(Yalnız )?(I|II|III|IV)\b[^-:;]*$", x) for x in s]
    if all(v is not None for v in n): sira = sorted(range(4), key=lambda i: n[i])
    elif all(onc): sira = sorted(range(4), key=lambda i: (len(re.findall(r"\bI+V?\b", s[i])), [("I", "II", "III", "IV").index(z) for z in re.findall(r"\bI+V?\b", s[i])]))
    else:
        rnd = random.Random(f"{kod}{q['no']}"); d = [1, 2, 3]; rnd.shuffle(d); hed = q.get("_h"); sira = None; q["_kar"] = (s, c, d); q["secenekler"] = s; q["cevap"] = "?"; return
    q["secenekler"] = [s[i] for i in sira]; q["cevap"] = "ABCD"[sira.index(0)]; q["celdiriciler"] = {"ABCD"[j]: c[i-1] for j, i in enumerate(sira) if i}
def yeni(no, kg, zor, man, kok, s, c, ilke, sonuc, g=None, v="True", alan="", veri="", b=None, islev="", bil=""):
    q = Q["test"][no]; karar["test"][no] = "yenile"
    for a in list(q):
        if a not in ("no", "soru_kodu", "ogrenme_ciktisi", "surum", "kaynak", "eski_no", "etiket", "bilesen"): del q[a]
    _ortak(q, "yenile"); kal = [x for x in ("öncüllü" if man == "öncüllü" else "", "uzun şıklı" if man == "uzun" else "", "grafikli" if g and g[0] in ("sutun", "cizgi", "daire", "nokta", "yatay") else "görselli" if g else "", "bağlam" if alan else "") if x]
    q.update(mantik=MAN[man], kurgu=kg, kalip="+".join(kal), zorluk=KN[zor], baglam=bool(alan), baglam_alani=alan, kok_tipi="öncüllü" if man == "öncüllü" else "olumsuz" if "<u>" in kok else "olumlu", uyaran="metin", kok=kokay(kok), ilke=ilke, veri=veri, sonuc=sonuc)
    if bil: q["bilesen"] = bil
    if "etiket" in q: q["etiket"] = f"{S} · Matematik · {q['uyaran']} · {q['zorluk']} · {q['mantik']} · {kod}"
    _gorsel("test", no, q, g, islev); _sec(q, s, c); _v(no, v)
    kayit.append((no, kg, alan, g[0] if g else "-"))
def _v(no, v):
    try: ok = eval(v, {"Fr": Fr, "sqrt": math.sqrt, "math": math, "isq": lambda n: math.isqrt(n)**2 == n, "yak": lambda a, b: abs(a-b) < 1e-9})
    except Exception as e: ok = repr(e)
    if ok is not True: hata.append((no, "DOĞRULAMA", v, ok))
def oyeni(no, aile, zor, kok, parts, ilke, g=None, alan="", v="True", kg="", islev=""):
    """parts: (görev, beklenen, puan, kısmi) ; kısmi None ise 'yoktur'."""
    q = Q["OYSS"][no]; karar["OYSS"][no] = "yenile"
    for a in list(q):
        if a not in ("no", "soru_kodu", "ogrenme_ciktisi", "surum", "kaynak", "eski_no", "tur", "bilesen"): del q[a]
    _ortak(q, "yenile"); q.update(tur="açık uçlu", oyss_kalip=aile, kurgu=kg, zorluk=KN[zor], uyaran="metin", baglam=bool(alan), baglam_alani=alan, kok_tipi="olumlu", kok=kok.strip(), ilke=ilke, veri="", sonuc="")
    _gorsel("OYSS", no, q, g, islev); _parca(q, parts); _v(f"O{no}", v); kayit.append((f"O{no}", kg, alan, g[0] if g else "-"))
def _parca(q, parts):
    no = q["no"]; q["parts"] = []
    for i, (k, b, p, ks) in enumerate(parts, 1):
        if not re.search(r"\w+(ınız|iniz|unuz|ünüz)\b", k): hata.append((f"O{no}", "görev emir kipinde değil", k))
        pk = re.match(r"(\d+)", ks or "")
        if ks and (not pk or int(pk[1]) >= p): hata.append((f"O{no}", "kısmi puan biçimi", ks))
        q["parts"].append(dict(label="abcd"[i-1], kok=k, beklenen=b, puan=p, oy_no=f"{no}.{i}.", puanlama=dict(tam=f"{no}.{i}. TAM PUAN ({p} PUAN)", tam_cevap=b,
            kismi=f"KISMİ PUAN ({pk[1]} PUAN): {ks[len(pk[1]):].strip(' :')}" if ks else "Kısmi puan yoktur.", sifir="Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır.")))
    q["puan"] = sum(p[2] for p in parts); q["beklenen"] = "; ".join(f"{'abcd'[i]}) {p[1]}" for i, p in enumerate(parts))
def oonar(no, kok=None, parts=None, **k):
    q = Q["OYSS"][no]; karar["OYSS"][no] = "onar"; _ortak(q, "onar")
    if kok: q["kok"] = kok
    if "g" in k: _gorsel("OYSS", no, q, k.pop("g"), "")
    if parts: _parca(q, parts)
    q.update(k)
exec(compile(open(f"{H}/kazanim/{kod}.py").read(), kod + ".py", "exec"))
# harf dengesi: sıralı olmayan yeni şıklar en az kullanılan harfe konur, art arda 3 olmaz
L = D["test"]["sorular"]; say = collections.Counter(q["cevap"] for q in L if q["cevap"] != "?")
for i, q in enumerate(L):
    if q["cevap"] != "?": continue
    s, c, d = q.pop("_kar"); kom = [L[j]["cevap"] for j in (i-2, i-1, i+1, i+2) if 0 <= j < len(L)]
    def kotu(h):
        z = [L[j]["cevap"] if 0 <= j < len(L) else "" for j in range(i-2, i+3)]; z[2] = h
        return any(z[a] == z[a+1] == z[a+2] == h for a in range(3))
    h = min("ABCD", key=lambda x: (kotu(x), say[x], x)); say[h] += 1; p = "ABCD".index(h); o = d[:]; o.insert(p, 0)
    q["secenekler"] = [s[j] for j in o]; q["cevap"] = h; q["celdiriciler"] = {"ABCD"[a]: c[j-1] for a, j in enumerate(o) if j}
# denetim
for t in D:
    eks = [n for n in Q[t] if n not in karar[t]]
    if eks: hata.append((t, "karar verilmemiş", eks))
    gs = collections.Counter(str(q["gorsel"]) for q in Q[t].values() if q.get("gorsel"))
allg = collections.defaultdict(list)
for t in D:
    for n, q in Q[t].items():
        if q.get("gorsel"): g = q["gorsel"]; b = [os.path.basename(z) for z in ([g] if isinstance(g, str) else g)]; [allg[z if z[0] == "M" else t + z].append((t, n)) for z in b]
for g, l in allg.items():
    if len(l) > 1: hata.append(("GÖRSEL PAYLAŞIMI", g[-14:], l))
import itertools
def sg(q): w = re.findall(r"\w+", re.sub(r"\d+", "0", q["kok"].lower() + " ".join(p["kok"].lower() for p in q.get("parts") or []))); return set(zip(w, w[1:], w[2:]))
X = [(t, n, sg(q)) for t in D for n, q in Q[t].items()]
for a, b in itertools.combinations(X, 2):
    if len(a[2]) > 5 and len(b[2]) > 5 and len(a[2] & b[2]) / len(a[2] | b[2]) > .55: hata.append(("BENZER METİN", a[:2], b[:2]))
son = collections.defaultdict(list); ac = collections.defaultdict(list)
for n, q in Q["test"].items():
    c = re.split(r"\n", q["kok"].strip())[-1]; son[re.sub(r"\d+", "#", re.sub("<.*?>", "", c)).lower()].append(n); ac[" ".join(q["kok"].split()[:2]).lower()].append(n)
    y = max(len(re.sub("<.*?>", "", x)) for i, x in enumerate(q["secenekler"]) if "ABCD"[i] != q["cevap"]); d = len(re.sub("<.*?>", "", q["secenekler"]["ABCD".index(q["cevap"])]))
    if d > 25 and d > 1.5 * y: hata.append((n, "doğru şık uzun", d, y))
    if re.match(r"(görsel|yukarıda)", q["kok"].lower()): hata.append((n, "Görselde… açılışı"))
for k, l in son.items():
    if len(l) > 4: hata.append(("SORU CÜMLESİ TEKRARI (en çok 4)", k, l))
for k, l in ac.items():
    if len(l) > 3: hata.append(("AÇILIŞ TEKRARI", k, l))
ay = collections.defaultdict(list)
for n, kg, al, g in kayit:
    if al: ay[(kg, al)].append(n)
for k, l in ay.items():
    if len(l) > 1: hata.append(("AYNI KURGU+BAĞLAM", k, l))
kg = collections.Counter(x[1] for x in kayit); c = collections.Counter(q["cevap"] for q in L); m = collections.Counter(q.get("mantik") for q in L)
print(kod, {t: dict(collections.Counter(karar[t].values())) for t in D}, "harf", dict(sorted(c.items())), "zorluk", dict(collections.Counter(q["zorluk"] for q in L)))
print("mantık", m.most_common(5), "kurgu", kg.most_common(6), "görselli %", round(100 * sum(bool(q.get("gorsel")) for t in D for q in Q[t].values()) / sum(map(len, Q.values()))), "istem", len(istem))
if m.most_common(1)[0][1] > .2 * len(L): hata.append(("MANTIK %20 ÜSTÜ", m.most_common(1)))
for t in D:
    o = 100 * sum(bool(q.get("gorsel")) for q in Q[t].values()) / len(Q[t])
    if o < 60: hata.append((t, "görselli oranı %60 altında", round(o, 1)))
for i in range(len(L) - 2):
    if L[i]["cevap"] == L[i+1]["cevap"] == L[i+2]["cevap"]: hata.append(("ART ARDA 3 AYNI HARF", L[i]["no"], L[i]["cevap"]))
for h in hata: print("!!", *h)
if YAZ:
    for t in D:
        for q in Q[t].values(): q.pop("_h", None)
        json.dump(D[t], open(f"{KL}/{t}/sorular.json", "w"), ensure_ascii=False, indent=1)
    os.makedirs(f"{H}/istem", exist_ok=True); json.dump(istem, open(f"{H}/istem/{kod}.json", "w"), ensure_ascii=False, indent=1); print("yazıldı")
if YAZ: import subprocess; subprocess.run([sys.executable, f"{H}/yama.py", kod])
