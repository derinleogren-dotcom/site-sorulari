#!/usr/bin/env python3
"""Sonuç Motoru'nun aracı: sınıfın cevaplarından sorunun ve konunun gerçek durumunu çıkarır. FeWrite klasöründe çalışır.

  sonuc.py testler 10-1                        bölümün basılı testleri (PDF'deki adlarıyla)
  sonuc.py sablon "10-1 Test 6" --sinif 10A    cevapların yazılacağı Excel dosyası (sonuclar/ içine)
  sonuc.py isle sonuclar/10-1_Test_6_10A.csv   sonucu hesaplar ve kaydeder (.csv ya da .xlsx)
  sonuc.py rapor [10-1]                        bütün sınıfların toplu sonucu: hangi soru kolay, zor, hatalı olabilir

Testin adı yerine soruları JSON olan bir test de verilebilir: sonuc.py sablon testler/x.json --sinif 10A
Öğrenci adı saklanmaz; yalnız soru başına sayılar kaydedilir (sonuclar/sonuclar.json).
"""
import argparse, collections, csv, datetime, io, json, re, sys, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bolum, havuz

KOLAY, ZOR, BOS, AYIRT = .90, .20, .25, .10                # eşikler: doğru oranı, boş oranı, ayırt edicilik (−1…1)
yuz = lambda x: f"%{round(100 * x)}"
KLASOR = lambda: havuz.kok() / "sonuclar"


def testler(b):
    """{"Test 6": (açıklama, [soru adları])}: 'Test n' n. konunun ödevi, 'Deneme n' denemesi; sonra bölüm denemesi ve GİS."""
    K, kume = list(bolum.konular(b).items()), collections.defaultdict(list)
    for x in havuz.liste([b]):
        dosya, bas = x["yer"].rsplit(" ", 1)[0].split(" · ")
        kume[re.search(rf"{b}-(\d+|son)", dosya)[1], "Ödev" if bas.startswith("Ödev") else "GİS" if bas.startswith("Gelişim") else "Deneme"].append(x["ad"])
    ad = {k.rsplit("-", 1)[1]: r["Konu"] for k, r in K}
    T = {f"Test {n}": (f"{ad[n]}, ödev", kume[n, "Ödev"]) for n in ad if kume.get((n, "Ödev"))}
    T.update({f"Deneme {n}": (f"{ad[n]}, konu denemesi", kume[n, "Deneme"]) for n in ad if kume.get((n, "Deneme"))})
    for tur, isim, i in (("Deneme", "bölüm denemesi", 1), ("GİS", "gelişim izleme sınavı", 2)):
        if kume.get(("son", tur)):
            T[f"Deneme {len(ad) + i}"] = (isim, kume["son", tur])
    return T


def tam_ad(test):
    """“10-1 test6” → “10-1 Test 6”: aynı test iki ayrı adla kaydedilmesin."""
    m = re.fullmatch(r"(\d+-\d+) +(test|deneme) *(\d+)", test.strip(), re.I)
    return f"{m[1]} {m[2].capitalize()} {m[3]}" if m else test.strip()


def coz(test):
    """Test adı → (açıklama, [havuz kaydı])"""
    if test.endswith(".json"):
        y = Path(test) if Path(test).exists() else havuz.kok() / test
        return Path(test).stem, [x["kayit"] for x in havuz.liste([str(y)])]
    m = re.fullmatch(r"(\d+-\d+) +(test|deneme) *(\d+)", test.strip(), re.I)
    T = testler(m[1]) if m else sys.exit(f"Test adı anlaşılmadı: {test}. “10-1 Test 6” ya da “10-1 Deneme 3” gibi yaz.")
    ad = f"{m[2].capitalize()} {m[3]}"
    if ad not in T:
        sys.exit(f"{m[1]} bölümünde {ad} yok. Olanlar: {', '.join(T)}")
    return T[ad][0], [havuz.bul(x) for x in T[ad][1]]


def sablon(test, sinif):
    (_, S), test = coz(test), tam_ad(test)
    KLASOR().mkdir(exist_ok=True)
    y = KLASOR() / (re.sub(r"[^\w-]+", "_", f"{Path(test).stem if test.endswith('.json') else test}_{sinif}") + ".csv")
    if y.exists():
        sys.exit(f"Bu dosya zaten var, üstüne yazmadım: {y}")
    with open(y, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["Test", test, "Sınıf", sinif])
        w.writerow(["Öğrenci"] + list(range(1, len(S) + 1)))
        w.writerows([[i] + [""] * len(S) for i in range(1, 41)])
    print(f"{y}\nHer satıra bir öğrencinin cevaplarını yaz (A–E; boş bıraktıysa boş). Ad yazma, numara yeter. Hızlısı: cevapları tek hücreye yan yana yaz (BCAED…, boş için 0).")


# ---------------------------------------------------------------- dosya okuma
def xlsx(yol):
    ns = {"a": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(yol) as z:
        ortak = []
        if "xl/sharedStrings.xml" in z.namelist():
            ortak = ["".join(t.text or "" for t in si.iter("{%s}t" % ns["a"])) for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("a:si", ns)]
        sayfa = sorted(n for n in z.namelist() if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", n))[0]
        o = []
        for r in ET.fromstring(z.read(sayfa)).iter("{%s}row" % ns["a"]):
            satir = {}
            for c in r.findall("a:c", ns):
                harf = re.match(r"[A-Z]+", c.get("r"))[0]
                sut = 0
                for h in harf:
                    sut = sut * 26 + ord(h) - 64
                v = c.find("a:v", ns)
                t = ortak[int(v.text)] if c.get("t") == "s" and v is not None else "".join(x.text or "" for x in c.iter("{%s}t" % ns["a"])) if c.get("t") == "inlineStr" else v.text if v is not None else ""
                satir[sut] = re.sub(r"\.0$", "", t or "")
            o.append([satir.get(i, "") for i in range(1, max(satir, default=0) + 1)])
    return o


def oku(yol):
    """(test, sınıf, [öğrencinin satırı…]); cevapsız satırlar atılır."""
    yol = Path(yol)
    if not yol.is_file():
        sys.exit(f"Dosya bulunamadı: {yol}")
    if yol.suffix.lower() == ".xlsx":
        R = xlsx(yol)
    else:
        ham = yol.read_bytes()
        for kod in ("utf-16" if ham[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig", "cp1254", "mac_turkish"):     # Excel'in kaydettiği biçimler
            t = "\n".join(ham.decode(kod, "replace").splitlines())
            if "Öğrenci" in t:
                break
        R = list(csv.reader(io.StringIO(t), delimiter=max(";,\t", key=t.split("\n")[0].count)))
    R = [r for r in ([h.strip() for h in r] for r in R) if any(r)]
    if len(R) < 2 or R[0][0] != "Test" or len(R[0]) < 4 or R[1][0] != "Öğrenci":
        sys.exit("Dosyanın ilk satırı “Test; 10-1 Test 6; Sınıf; 10A”, ikincisi “Öğrenci; 1; 2; 3…” olmalı. sonuc.py sablon ile açılan dosyayı kullan.")
    L = [r for r in R[2:] if any(r[1:])]
    iki = [a for a, n in collections.Counter(r[0] for r in L).items() if a and n > 1]
    if iki:
        sys.exit(f"Aynı numara birden çok satırda: {', '.join(iki)}. Hiçbir şey kaydedilmedi.")
    return R[0][1], re.sub(r"[\s/.-]", "", R[0][3]).upper() or "?", L


def harfler(r, n):
    """Bir öğrencinin cevapları; None: hepsi boş. Eksik ya da fazla cevapta durur: kayan tek harf bütün soruların sonucunu bozar."""
    dur = lambda ne: sys.exit(f"{r[0] or '?'} numaralı öğrenci: {ne} Hiçbir şey kaydedilmedi.")
    h = [x.upper() for x in r[1:]]
    if len(h[0]) > 1 and not any(h[1:]):                        # tek hücreye yazılmış dizi
        d = h[0] if len(h[0]) == n else re.sub(r"\s", "", h[0])
        if len(d) != n or re.search(r"[^A-E0.*?\s-]", d):
            dur(f"“{r[1]}” {n} cevaplık bir dizi değil (boş için 0; gelmeyenin satırı boş kalır).")
        h = list(d)
    if any(h[n:]):
        dur(f"test {n} soruluk, cevabı daha çok.")
    h = ["" if x.strip() in ("", "-", ".", "0", "BOŞ") else x if x in tuple("ABCDE") else "?" for x in (h + [""] * n)[:n]]
    return h if any(h) else None


# ---------------------------------------------------------------- hesap
def hesapla(anahtar, C):
    """Soru başına sayılar. ust: en başarılı üçte birin cevapları. x, y, xy: ayırt edicilik için kareler ve çarpımlar toplamı."""
    n, o = len(C), []
    g = max(1, n // 3)
    for i, k in enumerate(anahtar):
        X = [s[i] == k for s in C]
        Y = [sum(a == b for j, (a, b) in enumerate(zip(s, anahtar)) if j != i) for s in C]      # öğrencinin diğer sorulardaki doğrusu
        mx, my = sum(X) / n, sum(Y) / n
        ust = sorted(range(n), key=lambda j: -Y[j])[:g]
        o.append({"n": n, "sec": dict(collections.Counter(s[i] or "-" for s in C)), "ust": dict(collections.Counter(C[j][i] or "-" for j in ust)),
                  "x": round(sum((a - mx) ** 2 for a in X), 4), "y": round(sum((b - my) ** 2 for b in Y), 4), "xy": round(sum((a - mx) * (b - my) for a, b in zip(X, Y)), 4)})
    return o


def olcu(q, o):
    """(doğru oranı, boş oranı, ayırt edicilik, [(önem, not)]). Az öğrencide yanlış alarm vermemek için sınırlar öğrenci sayısına bağlıdır."""
    k, n, sec, ust = q["c"], o["n"], o["sec"], o["ust"]
    s = lambda d, h: d.get(h, 0)
    p, bos = s(sec, k) / n, s(sec, "-") / n
    r = o["xy"] / (o["x"] * o["y"]) ** .5 if o["x"] > 0 and o["y"] > 0 else 0
    en, enh = max((s(sec, h), h) for h in "ABCDE" if h != k)
    b = []
    if n >= 10 and en >= s(sec, k) + max(3, n // 10) and s(ust, enh) > s(ust, k):
        b.append((0, f"hatalı olabilir: anahtar {k}, başarılı öğrenciler bile {enh} diyor"))
    elif n >= 25 and r < -1.64 / n ** .5:
        b.append((0, "hatalı olabilir: testte başarılı olanlar bu soruyu daha az yapıyor"))
    elif n >= 10 and p <= ZOR:
        b.append((1, f"çok zor; en çok {enh} işaretlenmiş"))
    elif n >= 10 and p >= KOLAY:
        b.append((3, "çok kolay"))
    elif n >= 60 and r < AYIRT:
        b.append((2, "bilenle bilmeyeni ayırmıyor"))
    if n >= 10 and bos >= BOS:
        b.append((1, "çok öğrenci boş bırakmış"))
    yanlis = sum(s(sec, h) for h in "ABCDE" if h != k)
    olu = [h for h in "ABCDE" if h != k and s(sec, h) < .05 * yanlis]
    if yanlis >= 20 and len(olu) >= 2:
        b.append((4, f"{', '.join(olu)} seçeneklerini kimse seçmiyor"))
    zr = q.get("zr")
    if n >= 20 and not any(x[0] == 0 for x in b) and (zr == "Kolay" and p < .5 or zr == "Zor" and p > .75):
        b.append((4, f"etiketi “{zr}”, sınıfta {'zor' if zr == 'Kolay' else 'kolay'} geldi"))
    return p, bos, r, sorted(b)


def beceri(q):
    """Sorunun ölçtüğü süreç bileşeni, programdaki cümlesiyle."""
    t = (havuz.kok() / "standart/Kimya_Ogrenme_Ciktilari.md").read_text(encoding="utf-8")
    m = re.search(rf"\*\*{re.escape(q.get('kaz', '?'))}\*\*(.*?)(?=\n\*\*KİM|\Z)", t, re.S)
    b = m and re.search(rf"^- {q.get('sb') or '?'}\) (.+)", m[1], re.M)
    return f"{q.get('kaz')} {q.get('sb')}) {b[1]}" if b else q.get("kaz", "")


def zayif(ciftler, n=3):
    """[(kayıt, doğru oranı)] → en zayıf beceriler"""
    g = collections.defaultdict(list)
    for k, p in ciftler:
        g[beceri(k["q"])].append(p)
    o = sorted((sum(v) / len(v), len(v), b) for b, v in g.items())
    return [x for x in o if x[0] < .6 and x[2]][:n]


def isle(yol):
    test, sinif, R = oku(yol)
    (ad, S), test = coz(test), tam_ad(test)
    if None in S or not S:
        sys.exit("Testin bazı soruları havuzda bulunamadı.")
    anahtar = [k["q"]["c"] for k in S]
    C = [h for h in (harfler(r, len(S)) for r in R) if h]
    if not C:
        sys.exit("Dosyada cevap yok.")
    H = hesapla(anahtar, C)
    puan = [sum(a == b for a, b in zip(s, anahtar)) for s in C]
    ort = sum(puan) / len(C)
    print(f"{test} · {ad} · {sinif} · {len(C)} öğrenci\nOrtalama: {len(S)} soruda " + f"{ort:.1f}".replace(".", ",") + f" doğru ({yuz(ort / len(S))})\n")
    print("Soru  Havuz no      Doğru  Boş   Ayırt   A   B   C   D   E   Not")
    notlar, cift = [], []
    for i, (k, o) in enumerate(zip(S, H), 1):
        p, bos, d, b = olcu(k["q"], o)
        if not any(x[0] == 0 for x in b):                       # hatalı olabilecek soru konunun durumunu bozmasın
            cift.append((k, p, i))
        h = " ".join(f"{str(o['sec'].get(x, 0)) + ('*' if x == k['q']['c'] else ''):>3}" for x in "ABCDE")
        ayirt = f"{d:.2f}".replace(".", ",")
        print(f"{i:>3}.  {k['ad']:<13} {yuz(p):>5} {yuz(bos):>5}  {ayirt:>5}  {h}   {'; '.join(x for _, x in b)}")
        notlar += [(x[0], i, k["ad"], x[1]) for x in b]
    z = zayif([x[:2] for x in cift])
    if z:
        print("\nTekrar edilmesi gereken:" + "".join(f"\n  {yuz(p)}  {b}" for p, _, b in z))
    konus = [f"{i}." for _, p, i in sorted(cift, key=lambda x: x[1])[:3] if p < .6]
    if konus:
        print("Derste çözülecek: " + ", ".join(konus) + " soru")
    hatali = [f"{i}. soru ({a}): {m}" for o, i, a, m in notlar if o == 0]
    if hatali:
        print("\n✗ Önce bunlara bak:\n  " + "\n  ".join(hatali))
    if len(C) < 20:
        print(f"\nNot: {len(C)} öğrenci az; kolay ve zor yorumu fikir verir, kesin değildir.")
    KLASOR().mkdir(exist_ok=True)
    y = KLASOR() / "sonuclar.json"
    J = havuz.oku(y) if y.exists() else {}
    J.setdefault(test, {})[sinif] = {"tarih": datetime.date.today().isoformat(), "ogrenci": len(C), "ortalama": round(ort, 2), "sorular": {k["ad"]: dict(o, iz=havuz.iz(k)["metin"]) for k, o in zip(S, H)}}
    y.write_text(json.dumps(J, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def rapor(on=""):
    y = KLASOR() / "sonuclar.json"
    if not y.exists():
        sys.exit("Henüz girilmiş sonuç yok. Başlamak için: sonuc.py sablon \"10-1 Test 6\" --sinif 10A")
    J = {t: s for t, s in havuz.oku(y).items() if not on or t.startswith(on + " ")}
    top, cift, K, degisen = {}, [], {}, set()
    for t, siniflar in J.items():
        if t.endswith(".json") and (havuz.kok() / t).exists():          # soruları havuzda olmayan test
            K.update({k["ad"]: k for k in coz(t)[1] if k})
        print(f"{t:<18} " + " · ".join(f"{s}: {x['ogrenci']} öğrenci, {yuz(x['ortalama'] / max(1, len(x['sorular'])))}" for s, x in siniflar.items()))
        for x in siniflar.values():
            for a, o in x["sorular"].items():
                k = K.get(a) or K.setdefault(a, havuz.bul(a))
                if not k or o.get("iz", havuz.iz(k)["metin"]) != havuz.iz(k)["metin"]:
                    degisen.add(a)
                    continue
                T = top.setdefault(a, {"n": 0, "x": 0, "y": 0, "xy": 0, "sec": collections.Counter(), "ust": collections.Counter()})
                for b in ("n", "x", "y", "xy"):
                    T[b] += o[b]
                for b in ("sec", "ust"):
                    T[b].update(o[b])
    L = []
    for a, o in top.items():
        p, bos, d, b = olcu(K[a]["q"], o)
        if not any(x[0] == 0 for x in b):
            cift.append((K[a], p))
        L += [(x[0], a, o["n"], p, x[1]) for x in b]
    for onem, bas in ((0, "✗ Önce bunlara bak"), (1, "Zor geldi"), (2, "Ayırmıyor"), (3, "Kolay geldi"), (4, "Küçük düzeltme")):
        G = [x for x in sorted(L) if x[0] == onem]
        if G:
            print(f"\n{bas}" + "".join(f"\n  {a:<13} {n} öğrenci, {yuz(p)} doğru: {m}" for _, a, n, p, m in G))
    z = zayif(cift, 5)
    if z:
        print("\nEn zayıf beceriler" + "".join(f"\n  {yuz(p)} ({n} soru)  {b}" for p, n, b in z))
    if len(cift) >= 30:
        for alan, bas in (("tip", "Soru tipine göre doğru oranı"), ("uy", "Görünüşüne göre doğru oranı")):
            g = collections.defaultdict(list)
            for k, p in cift:
                g[k["q"].get(alan) or "?"].append(p)
            print(f"\n{bas}: " + " · ".join(f"{t} {yuz(sum(v) / len(v))} ({len(v)})" for t, v in sorted(g.items(), key=lambda x: sum(x[1]) / len(x[1])) if len(v) >= 3))
    if degisen:
        print(f"\nSoru sonradan değişti ya da silindi, eski sonucu sayılmadı (yalnız anahtarı düzeldiyse dosyayı yeniden işle): {', '.join(sorted(degisen))}")
    print(f"\nToplam: {len(top)} soru, {sum(s['ogrenci'] for x in J.values() for s in x.values())} kâğıt." + ("" if L else " Sorunlu soru görünmüyor."))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("komut", choices=["testler", "sablon", "isle", "rapor"])
    ap.add_argument("ad", nargs="?", default="")
    ap.add_argument("--sinif", default="")
    a = ap.parse_args()
    if a.komut == "testler" and a.ad:
        for t, (ad, L) in testler(a.ad).items():
            print(f"{a.ad} {t:<10} {len(L):>2} soru  {ad}")
    elif a.komut == "sablon" and a.ad and a.sinif:
        sablon(a.ad, a.sinif)
    elif a.komut == "isle" and a.ad:
        isle(a.ad)
    elif a.komut == "rapor":
        rapor(a.ad)
    else:
        sys.exit(__doc__)
