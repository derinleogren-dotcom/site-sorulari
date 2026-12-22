"""Kör çözüm. python3 kor.py paket PAKET_SAYISI  -> /tmp/kor/pNN.txt (cevapsız) ; python3 kor.py tut -> /tmp/kor/cNN.json cevaplarını anahtarla karşılaştırır.
Kapsam: yamalarda karar=yenile olan sorular (kor_kapsam.json)."""
import sys, os, re, json, glob, subprocess, collections
from ortak import *; from denet import SOS, INK
B = os.path.dirname(os.path.abspath(__file__)); T = "/tmp/kor"; KF = B + "/kor_kapsam.json"

def kapsam():
    if os.path.exists(KF): return json.load(open(KF))
    Y = sorted({f"{d['kazanim']}|{d['set']}|{s['no']}" for f in glob.glob("/tmp/yama/*.json") if "etkinlik" not in f for d in [json.load(open(f))] for s in d.get("sorular", []) if s.get("karar") == "yenile"})
    json.dump(Y, open(KF, "w")); return Y

def istemler():
    I = {}; H = "/mnt/project-files/havuz_guncelleme/"
    for f in sorted(glob.glob(H + "gemini_7-8_parti_*.txt")) + sorted(glob.glob(H + "sosyal/gemini_yeni_*.txt")):
        for b in re.split(r"^### ", open(f, encoding="utf-8").read(), flags=re.M)[1:]:
            ad, _, g = b.partition("\n"); I[ad.split(".png")[0].strip()] = re.sub(r"(Text rule|TEXT EXCEPTION).*", "", g.replace("\n", " ")).strip()
    return I

def bul():
    K = set(kapsam())
    for k in SOS + INK:
        for a, y in setler(k):
            for n, s in sorular(oku(y)):
                if f"{k}|{a}|{n}" in K: yield f"{k}|{a}|{n}", y, s

def gorsel(kod, y, s, I):
    b = s.get("gorsel_bekleyen"); L = []
    if b: L.append("GÖRSEL (tarif): " + I.get(b, "(tarif yok)") + (" ETİKETLER: " + "; ".join(s["gorsel_etiketleri"]) if s.get("gorsel_etiketleri") else ""))
    elif s.get("gorsel"):
        c = (s.get("cizim") or {}).get("ciz") or s.get("ciz") or (s.get("cizim") if (s.get("cizim") or {}).get("tur") else None)
        c = c.get("veri") if isinstance((c or {}).get("veri"), dict) else (c if c and "sizdirma" not in c else None)
        if c: L.append("GÖRSEL (veri): " + json.dumps({k: v for k, v in c.items() if k not in ("genislik", "renk", "cizen")}, ensure_ascii=False))
        else:
            p = os.path.join(os.path.dirname(y), s["gorsel"])
            if p.endswith(".svg"):
                h = f"{T}/g/{kod.replace('|', '_')}.png"
                if not os.path.exists(h):
                    import cairosvg; cairosvg.svg2png(url=p, write_to=h, output_width=900, unsafe=True)
                p = h
            L.append("GÖRSEL (dosyaya bak): " + p)
    if s.get("tablo"): L.append("TABLO: " + json.dumps(s["tablo"], ensure_ascii=False))
    return L

if sys.argv[1] == "paket":
    os.makedirs(T + "/g", exist_ok=True); I = istemler(); L = list(bul()); N = int(sys.argv[2]); P = [[] for _ in range(N)]
    for i, (kod, y, s) in enumerate(L):
        o = [f"[{kod}]", s["kok"]] + gorsel(kod, y, s, I) + [f" {h}) {x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)}" for h, x in zip("ABCD", s.get("secenekler") or [])] + [f" {p['label']}) {p['kok']}" for p in s.get("parts") or []]
        P[i * N // len(L)].append("\n".join(o))
    for i, p in enumerate(P, 1): open(f"{T}/p{i:02}.txt", "w").write("\n\n".join(p)); print(i, len(p), sum(map(len, p)))
    print(collections.Counter(g.split(":")[0] for _, y, s in L for g in gorsel(_, y, s, I)))
else:
    C = {}; [C.update(json.load(open(f))) for f in sorted(glob.glob(T + "/c*.json"))]; n = tut = 0; F = []; E = []; O = []; N = []
    for kod, y, s in bul():
        c = C.get(kod)
        if c is None: E.append(kod); continue
        if not s.get("secenekler"): O.append((kod, s, c)); continue
        n += 1
        if c["cevap"] == s["cevap"]: tut += 1
        else: F.append((kod, s, c))
        if c.get("not"): N.append((kod, s, c))
    print("test", n, "tutan", tut, "tutmayan", len(F), "çözülmeyen", len(E), E[:5], "açık uçlu", len(O), "notlu", len(N))
    with open(T + "/fark.txt", "w") as o:
        for ad, Z in (("TUTMAYAN", F), ("NOTLU", [x for x in N if x not in F]), ("AÇIK UÇLU", O)):
            o.write(f"\n######## {ad}\n")
            for kod, s, c in Z: o.write(f"\n[{kod}] {s['kok']}\n" + ("\n".join(f" {h}{'*' if h == s['cevap'] else ''}) {x}" for h, x in zip("ABCD", s["secenekler"])) + f"\n ÇÖZ: {s.get('ilke')} | {s.get('veri')} | {s.get('sonuc')}" if s.get("secenekler") else "\n".join(f" {p['label']}) {p['kok']} >> {p['beklenen']}" for p in s["parts"])) + f"\n ÇÖZÜCÜ: {json.dumps(c, ensure_ascii=False)}\n")
