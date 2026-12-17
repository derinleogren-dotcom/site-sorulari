#!/usr/bin/env python3
"""Bölüm Motoru'nun aracı. FeWrite klasöründe çalışır, hiçbir dosyayı değiştirmez.

  bolum.py durum              bütün bölümler
  bolum.py durum 10-2         bölümde nerede kalındı, sırada ne var
  bolum.py sec 10-2-1         ödev (10 soru) ve konu denemesini (7; 11–12. sınıfta 13 soru) havuzdan seçer
  bolum.py son 10-2           bölüm denemesini ve GİS'i seçer
      --haric 105,10-2-1/140  bu soruları alma (öğretilmemiş kavram geçenler)     --tohum 2  başka seçim yap
      --tekrar                konunun basılmış sorularını da alma (tekrar ödevi)
"""
import argparse, collections, csv, io, json, random, re, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import havuz

DESEN = {10: "KKOOKOZOOZ", 7: "KOKOZOZ", 13: "KOKOOZKOOZKOZ"}      # zorluk sırası (onaylı 10-1 bölümündeki gibi)
ZR, UY = {"Kolay": "K", "Orta": "O", "Zor": "Z"}, {"Tablolu": "tablo", "Bağlam": "metin", "Görselli": "gorsel", "Grafikli": "grafik"}
PARCA = [("Haftalık Plan", "Plan"), ("Ders Notu", "Not"), ("İnteraktif Etkinlik", "Etkinlik"), ("Simülasyon", "Sim."), ("Ödev", "Ödev"), ("Konu Denemesi", "Deneme")]
SON = [("Bölüm Konu Denemesi", "Bölüm denemesi"), ("Gelişim İzleme", "GİS"), ("OYSS", "OYSS")]
sira = lambda kod: [int(x) for x in re.findall(r"\d+", kod)]
deneme_boyu = lambda kod: 7 if sira(kod)[0] < 11 else 13


def takip():
    """Takip.csv: {"10-2-1": {"Bölüm", "Konu", "ÖÇ", …}} (program sırasıyla; bölüm sonu satırları hariç)."""
    t = (havuz.kok() / "icerik-yonergesi/Takip.csv").read_text(encoding="utf-8-sig")
    o = {r["Kod"].strip(): r for r in csv.DictReader(io.StringIO(t), delimiter=";")}
    return {k: r for k, r in o.items() if not k.endswith("-son")}


def konular(bolum):
    o = {k: r for k, r in takip().items() if k.rsplit("-", 1)[0] == bolum}
    return o or sys.exit(f"{bolum} bölümü Takip.csv içinde yok. Bölüm kodu 10-2 gibi yazılır.")


# ---------------------------------------------------------------- soru seçme
def uygun(k):
    """Kendi başına basılabilen soru: set sorusu değil, çizimi hazır, "Bir öğrenci" diye başlamıyor, yasak hesap yok."""
    q = k["q"]
    import test_denetle as td
    bas = havuz.duz(q.get("on") or q.get("ks") or "").strip()
    if q.get("kk") == "Hesaplamalı" and td.durum(q.get("kaz"), td.hesap_izni()) in ("yok", "yasak"):      # program hesap istemiyor (M2)
        return False
    return not (q.get("bg") or q.get("zr") not in ZR or bas.startswith("Bir öğrenci") or len(havuz.secenekler(q)) != 5 or q.get("c") not in tuple("ABCDE")
                or q.get("uy") in ("Görselli", "Grafikli") and not (q.get("gs") or q.get("gr")) or q.get("cizim") and not (q.get("gs") or q.get("gr")))


def hesapli_mi(q):
    """Hesap sorusu: etiketi öyle ya da program hesap istiyor ve seçeneklerin çoğu sayı."""
    import test_denetle as td
    sayi = sum(bool(re.fullmatch(r"[-−]?[\d√][\d.,\s×·/⁰¹²³⁴⁵⁶⁷⁸⁹⁻√]*(%|[^\W\d]{0,4}([/·.][^\W\d]{1,4})?|°C)", o.strip())) for o in havuz.secenekler(q))
    return q.get("kk") == "Hesaplamalı" or sayi >= 4 and td.durum(q.get("kaz"), td.hesap_izni()) in ("istenir", "sınırlı")


def kayit(k, no=0):
    q = k["q"]
    return {"no": no, "ad": k["ad"], "cevap": q["c"], "tip": q.get("tip", ""), "olumsuz": q.get("kk") == "Olumsuz kök", "onculu": bool(q.get("onc")), "zorluk": ZR[q["zr"]],
            "hesap": hesapli_mi(q), "uyaran": UY.get(q.get("uy"), "yok"), "oc": q.get("kaz", ""), "banka": q.get("banka"), "sb": q.get("sb"), "aile": q.get("aile"), "taslak": k["taslak"]}


def kullanilan(haric_dosya=""):
    """Başka konuların içerik dosyalarında geçen sorular."""
    Y, o = havuz.kok() / "icerik-yonergesi", set()
    for p in [*Y.glob("*/*.md"), *Y.glob("Ornek_*.md")]:
        if not haric_dosya or not re.search(rf"(^|_){re.escape(haric_dosya)}(_|$)", p.stem):
            for a, _ in havuz.md_listesi(p):
                k = havuz.bul(a)
                o.add(k["ad"] if k else a)
    return o


def muhurlu():
    """Denetimden geçmiş ve o günden beri metni de çizimi de değişmemiş sorular."""
    y = havuz.kok() / "denetim/muhurler.json"
    M, S = havuz.oku(y) if y.exists() else {}, havuz.sorular()
    return {a for a, m in M.items() if a in S and m["sonuc"] == "geçti" and all(m["iz"][x] == havuz.iz(S[a])[x] for x in ("metin", "cizim"))}


def ceza(S, oc_sinir=None, oc_hepsi=(), kota=None):
    """Bir testin test_denetle kurallarından uzaklığı (0'a yakın iyi)."""
    n, p = len(S), 0
    say = lambda f: sum(bool(f(s)) for s in S)
    harf, tip, uy, oc = (collections.Counter(s[a] for s in S) for a in ("cevap", "tip", "uyaran", "oc"))
    ust = -(-n // 5)
    p += sum(8 * max(0, harf[h] - ust) + 8 * (not harf[h]) for h in "ABCDE")
    z = collections.Counter(s["zorluk"] for s in S)
    d = collections.Counter(DESEN[n])
    p += sum(10 * abs(z[k] - d[k]) for k in "KOZ")
    p += 10 * max(0, say(lambda s: s["olumsuz"]) - n // 4) + 10 * max(0, say(lambda s: s["onculu"]) - n * 2 // 5) + 2 * max(0, 1 - say(lambda s: s["onculu"]))
    p += sum(max(0, v - 2) * 2 for v in tip.values()) + 10 * max(0, max(tip.values()) - n * 2 // 5) + 10 * max(0, tip["Tip3h"] - 2) + 3 * max(0, min(5, n - 2) - len(tip))
    p += 6 * max(0, uy["yok"] - n // 4) + 5 * max(0, n // 5 - uy["grafik"] - uy["tablo"]) + 5 * max(0, n // 5 - uy["gorsel"]) + 2 * max(0, max(uy.values()) - n // 2)
    b = collections.Counter(s["banka"] for s in S if s["banka"])
    p += 10 * sum(v - 1 for v in b.values())
    if oc_sinir:
        p += 6 * sum(max(0, v - oc_sinir) for v in oc.values())
    p += 6 * sum(x not in oc for x in oc_hepsi)
    if kota:                                                    # GİS: konu başına soru sayısı
        g = collections.Counter(s["grup"] for s in S)
        p += 30 * sum(abs(g[x] - m) for x, m in kota.items())
    return p


def diz(S, rnd):
    """Zorluk desenine, harf ve biçim kurallarına uyan sıra; bulunamazsa en yakını."""
    n, iyi = len(S), None
    for _ in range(4000):
        kova = {z: rnd.sample([s for s in S if s["zorluk"] == z], sum(s["zorluk"] == z for s in S)) for z in "KOZ"}
        L = [kova[z].pop() if kova[z] else None for z in DESEN[n]]
        kalan = [s for v in kova.values() for s in v]
        L = [s or kalan.pop() for s in L]
        c = sum(a["cevap"] == b["cevap"] for a, b in zip(L, L[1:])) * 2 + sum(a["olumsuz"] and b["olumsuz"] for a, b in zip(L, L[1:])) * 3 + 3 * L[0]["olumsuz"]
        c += 3 * sum(len({x["tip"] for x in L[i:i + 3]}) == 1 for i in range(n - 2)) + sum(len({x["uyaran"] for x in L[i:i + 3]}) == 1 for i in range(n - 2))
        if iyi is None or c < iyi[0]:
            iyi = (c, L)
        if not c:
            break
    return iyi[1]


def sec(aday, boylar, rnd, **ek):
    """Adaylardan ayrık testler seçer (tavlama). boylar: [10, 7]"""
    kalin = muhurlu()
    import test_denetle as td
    izin = td.hesap_izni()
    acik = {o for o in {s["oc"] for s in aday} if td.durum(o, izin) in ("istenir", "sınırlı")}      # hesaba açık öğrenme çıktıları (A8)
    sbler = {s["sb"] for s in aday if s["sb"]}

    def toplam(T):
        p = sum(ceza(t, **ek) for t in T)
        H = [s for t in T for s in t]
        p += 5 * sum(v - 1 for v in collections.Counter(s["aile"] for s in H if s["aile"]).values())
        p += sum(2 * max(0, 2 - v) for v in ((sum(s["sb"] == x for s in H)) for x in sbler))
        for t in T:
            a = [s for s in t if s["oc"] in acik]
            p += 6 * max(0, -(-len(a) * 3 // 20) - sum(s["hesap"] for s in a))
        return p - .2 * sum(s["ad"] in kalin for s in H)

    en = None
    for _ in range(6):
        H = rnd.sample(aday, len(aday))
        T, i = [], 0
        for b in boylar:
            T.append(H[i:i + b])
            i += b
        dis, p, isi = H[i:], None, 6.0
        p = toplam(T)
        for _ in range(5000):
            t = rnd.randrange(len(T))
            a = rnd.randrange(len(T[t]))
            if dis and (len(T) == 1 or rnd.random() < .8):
                b = rnd.randrange(len(dis))
                T[t][a], dis[b] = dis[b], T[t][a]
                y = toplam(T)
                if y <= p or rnd.random() < 2.718 ** ((p - y) / isi):
                    p = y
                else:
                    T[t][a], dis[b] = dis[b], T[t][a]
            elif len(T) > 1:
                u = (t + 1) % len(T)
                b = rnd.randrange(len(T[u]))
                T[t][a], T[u][b] = T[u][b], T[t][a]
                y = toplam(T)
                if y <= p or rnd.random() < 2.718 ** ((p - y) / isi):
                    p = y
                else:
                    T[t][a], T[u][b] = T[u][b], T[t][a]
            isi = max(.05, isi * .9985)
        if en is None or p < en[0]:
            en = (p, [list(t) for t in T])
    return [diz(t, rnd) for t in en[1]]


def denetle(L, mod):
    """test_denetle sonucunun ✓ olmayan satırları."""
    with tempfile.NamedTemporaryFile("w", suffix=".json", encoding="utf-8") as f:
        json.dump([{a: b for a, b in dict(s, no=i).items() if b is not None and a not in ("ad", "sb", "aile", "taslak", "grup")} for i, s in enumerate(L, 1)], f, ensure_ascii=False)
        f.flush()
        r = subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("test_denetle.py")), f.name, "--mod", mod], capture_output=True, text=True)
    satir = [s for s in r.stdout.splitlines() if not s.startswith("✓")]
    return "Denetim: " + ("✓" if not satir else " · ".join(satir))


def tablo(bas, L, kod, mod, tam=False):
    satir = lambda a, f: f"| {a} | " + " | ".join(map(str, f)) + " |"
    ad = [s["ad"] if tam else s["ad"].split("/")[1].lstrip("D") for s in L]
    zr = {v: k for k, v in ZR.items()}
    o = [bas, ""]
    if tam:
        o += ["| Soru | Havuz no | Konu | Öğrenme çıktısı | Zorluk | Cevap |", "|---|---|---|---|---|---|"]
        o += [f"| {i} | {s['ad']} | {s.get('grup', '')} | {s['oc']} | {zr[s['zorluk']]} | {s['cevap']} |" for i, s in enumerate(L, 1)]
    else:
        o += [f"Havuzdaki `{kod}` {'konusundan' if kod.count('-') == 2 else 'bölümünden'}:", "", satir("Soru", range(1, len(L) + 1)), "|---" * (len(L) + 1) + "|", satir("Havuz no", ad), satir("Zorluk", (zr[s["zorluk"]] for s in L)), satir("Cevap", (s["cevap"] for s in L))]
    if any(s["taslak"] for s in L):
        o += ["", "Not: taslak havuzdan gelen soru var: " + ", ".join(s["ad"] for s in L if s["taslak"]) + "."]
    return "\n".join(o + ["", denetle(L, mod), ""])


def haric_coz(metin, kod):
    o = set()
    for x in filter(None, (x.strip() for x in metin.split(","))):
        k = havuz.bul(x if "/" in x else f"{kod}/{x}")
        o.add(k["ad"] if k else sys.exit(f"--haric {x}: bu soru havuzda yok"))
    return o


def konu_sec(kod, a):
    n, d = 10, deneme_boyu(kod)
    dis = kullanilan("" if a.tekrar else kod) | haric_coz(a.haric, kod)
    aday = [kayit(k) for k in havuz.sorular().values() if k["konu"] == kod and not k["taslak"] and k["ad"] not in dis and uygun(k)]
    if len(aday) < (n + d) * 1.3:
        sys.exit(f"{kod} için havuzda seçilebilir {len(aday)} soru var; ödev ve deneme için en az {-(-(n + d) * 13 // 10)} gerekir. Önce Soru Motoru ile soru yazılmalı.")
    rnd = random.Random(f"{kod}-{a.tohum}")
    odev, den = sec(aday, [n, d], rnd)
    print(tablo(f"## 5. Ödev ({n} soru)", odev, kod, "test"))
    print(tablo(f"## 6. Konu Denemesi ({d} soru, {10 if d == 7 else 15} dakika)", den, kod, "deneme"))
    print(f"{len(aday)} aday sorudan seçildi. Soruları oku; öğretilmemiş kavram geçeni --haric ile çıkar:\n  python3 standart/araclar/havuz.py --cevap " + " ".join(s["ad"] for s in odev + den))


# ---------------------------------------------------------------- bölüm sonu
def oc_listesi(aralik):
    """'9.1.3–8' → {'KİM.9.1.3', …}"""
    m = re.fullmatch(r"(\d+\.\d+)\.(\d+)(?:–(\d+))?", aralik.strip())
    return {f"KİM.{m[1]}.{i}" for i in range(int(m[2]), int(m[3] or m[2]) + 1)} if m else set()


def gis_dagilimi(bolum):
    """[(konu adı, ÖÇ kümesi, soru sayısı)]: o güne kadar işlenen konular, YKS payına göre."""
    from dagilim import hamilton
    P = havuz.oku(havuz.kok() / "standart/brans/kimya.json")["konu_paylari"]["TYT_kimya_7" if sira(bolum)[0] < 11 else "AYT_kimya_13"]
    T, kod_sira = takip(), lambda k: sira(k)
    son = max((k for k in T if k.rsplit("-", 1)[0] == bolum), key=kod_sira)
    islenen = {x for k, r in T.items() if kod_sira(k) <= kod_sira(son) for x in re.findall(r"KİM\.[\d.]+\d", r["ÖÇ"])}
    w, oc, sabit = {}, {}, 0
    for ad, aralik, pay, *saat in P:
        if ad.startswith("Ön koşul"):
            sabit = int(round(pay))
            continue
        hepsi = oc_listesi(aralik)
        var = hepsi & islenen
        if var:
            w[ad], oc[ad] = ((saat[0] if saat and saat[0] else pay) * len(var) / len(hepsi)), var
    n = deneme_boyu(bolum)
    d = hamilton(w, n - sabit)
    o = [(re.sub(r"^\w+ ", "", a), oc[a], d[a]) for a in w if d[a]]
    if sabit:
        o.insert(0, ("Ön koşul (9–10. sınıf)", oc_listesi("9.1.4–8") | oc_listesi("10.1.8–11") | oc_listesi("10.2.1–8"), sabit))   # Gazlar, Çözeltiler, Orbital/Periyodik
    return o


def bolum_sonu(bolum, a):
    n, dk = deneme_boyu(bolum), 10 if deneme_boyu(bolum) == 7 else 15
    S, dis = havuz.sorular(), kullanilan(f"{bolum}-son") | haric_coz(a.haric, bolum)
    rnd = random.Random(f"{bolum}-son-{a.tohum}")
    ocler = sorted({x for r in konular(bolum).values() for x in re.findall(r"KİM\.[\d.]+\d", r["ÖÇ"])}, key=sira)
    sinir = 1 if n == 7 else 2                                  # D5: öğrenme çıktısı başına soru
    mod = "deneme" if len(ocler) * sinir >= n else "konu"       # çıktı azsa tekrar kaçınılmaz
    hazir = [kayit(k) for k in S.values() if k["bolum"] == bolum and "/D" in k["ad"]]
    if len(hazir) == n and not any(k["ad"] in dis for k in hazir) and "✗" not in denetle(hazir, mod):
        den, not_ = hazir, f"Havuzda hazır olan `{bolum}` konu denemesi kullanılır:"
    else:
        konu_adi = lambda k: (konular(bolum).get(k["konu"] or "") or {}).get("Konu", "")
        aday = [dict(kayit(k), grup=konu_adi(k)) for k in S.values() if k["bolum"] == bolum and not k["taslak"] and "/D" not in k["ad"] and k["ad"] not in dis and uygun(k)]
        if len(aday) < 2 * n:
            sys.exit(f"{bolum} bölümünde seçilebilir yalnız {len(aday)} soru kaldı. Önce soru yazılmalı.")
        den, not_ = sec(aday, [n], rnd, oc_sinir=max(sinir, -(-n // len(ocler))), oc_hepsi=ocler)[0], ""
    t = tablo(f"## 1. Bölüm Konu Denemesi ({n} soru, {dk} dakika)", den, bolum, mod, tam=not not_)
    print(t.replace(f"Havuzdaki `{bolum}` bölümünden:", not_) if not_ else t)
    eksik = [x for x in ocler if x not in {s["oc"] for s in den}]
    if eksik:
        print("Bölüm denemesinde sorulmayan öğrenme çıktısı: " + ", ".join(eksik) + "\n")
    dis |= {s["ad"] for s in den}
    D, aday = gis_dagilimi(bolum), []
    for ad, oc, m in D:
        for taslak in (False, True):                            # ana havuzda yoksa taslaktan
            L = [dict(kayit(k), grup=ad) for k in S.values() if k["taslak"] == taslak and k["q"].get("kaz") in oc and k["ad"] not in dis and "/D" not in k["ad"] and uygun(k)]
            if len(L) >= 4 * m:
                break
        else:
            print(f"⚠ GİS: {ad} konusundan seçilecek soru yok.")
        aday += L if len(L) >= 4 * m else []
    print(f"GİS dağılımı (dagilim.py yöntemi): " + ", ".join(f"{ad} {m}" for ad, _, m in D) + "\n")
    g = sec(aday, [n], rnd, oc_sinir=max([sinir] + [-(-m // len(oc)) for _, oc, m in D]), kota={ad: m for ad, _, m in D})[0]
    print(tablo(f"## 2. Gelişim İzleme Sınavı ({n} soru, {dk} dakika)", g, bolum, "gis", tam=True))
    print("OYSS (6 açık uçlu soru) Deneme Motoru ile yazılır. Seçilenleri oku:\n  python3 standart/araclar/havuz.py --cevap " + " ".join(s["ad"] for s in den + g))


# ---------------------------------------------------------------- durum
def dosya_durumu(p, parcalar):
    t = p.read_text(encoding="utf-8") if p else ""
    bas = [s for s in t.splitlines() if s.startswith("## ")]
    return {k: any(k in b for b in bas) for _, k in [(x, x) for x, _ in parcalar]}, bool(re.search(r"Durum: *onaylı", t)), t


def durum(bolum):
    Y, S = havuz.kok() / "icerik-yonergesi", havuz.sorular()
    K, muhur = konular(bolum), muhurlu()
    ad = next(iter(K.values()))["Bölüm"]
    adim, dosya = [], lambda kod: next(iter(havuz.icerik_dosyalari(kod)), None)
    print(f"{bolum} {ad} · {len(K)} konu\n")
    print(f"{'Konu':<46}{'Havuz':>6}  " + " ".join(f"{k:<9}" for _, k in PARCA) + " Onay")
    ilk = None
    for kod, r in K.items():
        n = sum(k["konu"] == kod and not k["taslak"] for k in S.values())
        p = dosya(kod)
        var, onay, t = dosya_durumu(p, PARCA)
        print(f"{(kod + ' ' + r['Konu'])[:45]:<46}{n:>6}  " + " ".join(f"{'✓' if var[x] else '–':<9}" for x, _ in PARCA) + (" ✓" if onay else " –"))
        gerek = 10 + deneme_boyu(kod)
        eksik = [k for x, k in PARCA if not var[x]]
        if n < gerek * 1.5:
            adim.append((0, f"{kod}: havuzda {n} soru var, en az {-(-gerek * 3 // 2)} gerekir → Soru Motoru"))
        elif eksik:
            adim.append((1, f"{kod} {r['Konu']}: {', '.join(eksik)} yazılacak"))
        elif not onay:
            adim.append((2, f"{kod}: içerik onay bekliyor"))
        if p and t:
            cizim = len(re.findall(r"^\[Görsel", t, re.M))
            svg = len(list((Y / bolum / "gorseller").glob(f"{kod}-*.svg")))
            if cizim > svg:
                adim.append((4, f"{kod}: ders notunda {cizim - svg} görsel çizilmemiş → Codex (Görsel Motoru)"))
    p = dosya(f"{bolum}-son") if dosya(f"{bolum}-son") and "son" in dosya(f"{bolum}-son").stem else None
    var, onay, _ = dosya_durumu(p, SON)
    print(f"{'Bölüm sonu':<46}{'':>6}  " + " ".join(f"{k} {'✓' if var[x] else '–'}  " for x, k in SON) + (" ✓" if onay else " –"))
    if not all(var.values()):
        adim.append((1.5, "Bölüm sonu: " + ", ".join(k for x, k in SON if not var[x]) + " hazırlanacak"))
    elif not onay:
        adim.append((2, "Bölüm sonu: içerik onay bekliyor"))
    if havuz.icerik_dosyalari(bolum):
        L = havuz.liste([bolum])
        bekleyen = [x["ad"] for x in L if x["ad"] not in muhur]
        print(f"\nDenetim: {len(L)} sorudan {len(L) - len(bekleyen)}'i mühürlü" if L else "")
        if bekleyen and not any(a < 2 for a, _ in adim):
            adim.append((1.8, f"{len(bekleyen)} soru çözülecek → denetim.py paket {bolum}, Codex çözer"))
    pdf = sorted((havuz.kok() / "output/pdf").glob(f"{bolum}_*.pdf"))
    print("PDF: " + (", ".join(p.name for p in pdf) or "yok"))
    if not any(a < 3 for a, _ in adim):
        ogr = [p for p in pdf if "Ogrenci" in p.name]
        ogt = [p for p in pdf if "Ogretmen" in p.name]
        if not (ogr and ogt):
            adim.append((5, "Öğrenci ve öğretmen PDF'si basılacak → Codex"))
        else:
            adim.append((6, f"PDF'yi denetle: denetim.py pdf {ogr[0].relative_to(havuz.kok())} {ogt[0].relative_to(havuz.kok())} --icerik {bolum} --levha $TMPDIR/levha; sonra baskı onayı"))
    adim.sort(key=lambda x: x[0])
    print("\nSırada:" + "".join(f"\n  {i}. {m}" for i, (_, m) in enumerate(adim, 1)))


def ozet():
    T, S = takip(), havuz.sorular()
    sayi = collections.Counter(k["konu"] for k in S.values() if k["konu"] and not k["taslak"])
    for b in dict.fromkeys(k.rsplit("-", 1)[0] for k in T):
        K = [k for k in T if k.rsplit("-", 1)[0] == b]
        dolu = sum(sayi[k] >= 1.5 * (10 + deneme_boyu(k)) for k in K)
        yazili = sum(bool(havuz.icerik_dosyalari(k)) for k in K)
        pdf = any((havuz.kok() / "output/pdf").glob(f"{b}_*Ogrenci.pdf"))
        hal = "basıldı" if pdf else f"içeriği yazılıyor ({yazili}/{len(K)} konu)" if yazili else "soruları hazır, başlanabilir" if dolu == len(K) else f"soruları eksik ({dolu}/{len(K)} konu hazır)"
        print(f"{b:<6}{T[K[0]]['Bölüm'][:40]:<42}{hal}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("komut", choices=["durum", "sec", "son"])
    ap.add_argument("kod", nargs="?", default="")
    ap.add_argument("--haric", default="")
    ap.add_argument("--tohum", default="1")
    ap.add_argument("--tekrar", action="store_true")
    a = ap.parse_args()
    if a.komut == "durum":
        durum(a.kod) if a.kod else ozet()
    elif a.komut == "sec" and re.fullmatch(r"\d+-\d+-\d+", a.kod):
        konu_sec(a.kod, a)
    elif a.komut == "son" and re.fullmatch(r"\d+-\d+", a.kod):
        bolum_sonu(a.kod, a)
    else:
        sys.exit(__doc__)
