"""2. aşama denetimi: açılış kalıbı / soru cümlesi oranı, yasak açılışlar, cevap dağılımı, görsel oranı, görsel tekrarı.
Kullanım: python3 -I f2denetle.py [BIRIM ...]   (birim yoksa hepsi; tekrar kontrolü her zaman tüm sınıfta)"""
import sys, os, json, re, glob, hashlib, collections
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YASAK = re.compile(r"^\s*(look at|read the|read |listen|görsel|yukarıdaki|in the picture|the picture|this is a picture)", re.I)
ORTAK = {"The", "A", "An", "In", "On", "At", "It", "This", "There", "After", "Before", "During", "When", "Every", "Last", "Our",
         "My", "His", "Her", "Their", "Two", "Three", "Four", "Some", "Each", "All", "One", "Students", "Class", "Today", "Yesterday"}


_AD = None
def adlar():
    global _AD
    if _AD is None:
        bas, kucuk = collections.Counter(), set()
        for f in glob.glob(os.path.join(KOK, "E7_*", "*.json")):
            for q in json.load(open(f))["sorular"]:
                ws = re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü]+", q["kok"])
                for i, w in enumerate(ws):
                    if w[:1].isupper() and i > 0: bas[w] += 1
                    if w.islower(): kucuk.add(w)
        _AD = {w for w in bas if w.lower() not in kucuk}
    return _AD


def maske(t):
    t = re.sub(r"</?i>", "", t); t = re.sub(r"[*_\"“”']", "", t)
    out = []
    for i, w in enumerate(t.split()):
        w2 = re.sub(r"[^\wçğıöşüÇĞİÖŞÜ'-]", "", w)
        if w2[:1].isupper() and w2 not in ORTAK and (i > 0 or w2 in adlar()): out.append("<AD>")
        elif re.match(r"^\d", w2): out.append("<N>")
        else: out.append(w2.lower())
    return " ".join(out)


def acilis(kok):
    ilk = kok.strip().split("\n")[0]
    return " ".join(maske(ilk).split()[:3])


def soru_cumlesi(kok):
    b = re.findall(r"\*\*([^*]+)\*\*", kok)
    s = b[-1] if b else kok.strip().split("\n")[-1]
    return maske(s)


def tum_hash():
    h = collections.defaultdict(list)
    for f in sorted(glob.glob(os.path.join(KOK, "E7_*", "*.json"))):
        u = f.split("/")[-2]
        for q in json.load(open(f))["sorular"]:
            if q.get("gorsel"):
                h[hashlib.md5(open(os.path.join(KOK, u, q["gorsel"]), "rb").read()).hexdigest()].append(f"{u}/{os.path.basename(f)}#{q['no']}")
    return h


def denetle(birim, H):
    rapor = []
    for fn in ("site.json", "oyss.json"):
        d = json.load(open(os.path.join(KOK, birim, fn)))
        qs = d["sorular"]; n = len(qs)
        ac = collections.Counter(acilis(q["kok"]) for q in qs)
        sc = collections.Counter(soru_cumlesi(q["kok"]) for q in qs if "secenekler" in q)
        yas = [q["no"] for q in qs if YASAK.match(q["kok"])]
        bunag = sum(q["kok"].lower().count("buna göre") for q in qs)
        g = sum(1 for q in qs if q.get("gorsel"))
        cev = collections.Counter(q.get("cevap") for q in qs if "cevap" in q)
        tek = []
        for q in qs:
            if q.get("gorsel"):
                hh = hashlib.md5(open(os.path.join(KOK, birim, q["gorsel"]), "rb").read()).hexdigest()
                if len(H[hh]) > 1: tek.append((q["no"], [x for x in H[hh] if x != f"{birim}/{fn}#{q['no']}"]))
        lim = max(1, int(n * 0.10)) if n >= 10 else 1
        sorun = []
        if yas: sorun.append(f"yasak açılış {yas}")
        a1 = ac.most_common(1)[0]
        if n >= 10 and a1[1] > lim: sorun.append(f"açılış %{100 * a1[1] // n}: {a1[0]}")
        if sc and n >= 10 and sc.most_common(1)[0][1] > lim: sorun.append(f"soru cümlesi x{sc.most_common(1)[0][1]}: {sc.most_common(1)[0][0]}")
        if tek: sorun.append(f"tekrar {tek}")
        rapor.append(f"{birim}/{fn}: n={n} görsel={g}/{n} (%{100 * g // n}) cevap={dict(sorted(cev.items()))} "
                     f"en sık açılış={a1[1]}x '{a1[0]}' en sık soru={sc.most_common(1)[0][1] if sc else 0}x "
                     f"{'SORUN: ' + '; '.join(sorun) if sorun else 'tamam'}")
    return rapor


if __name__ == "__main__":
    H = tum_hash()
    birimler = sys.argv[1:] or sorted(os.path.basename(p) for p in glob.glob(os.path.join(KOK, "E7_*")))
    for b in birimler:
        print("\n".join(denetle(b, H)))
    print("toplam tekrar (fazla kopya):", sum(len(v) - 1 for v in H.values()))
