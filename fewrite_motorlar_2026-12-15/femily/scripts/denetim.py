#!/usr/bin/env python3
"""Denetim Motoru'nun aracı: soruyu ve sayfayı baskıdan önce denetler. FeWrite klasöründe çalışır.

  denetim.py durum                        bölüm bölüm kaç soru mühürlü
  denetim.py kapi 10-1                    soru kapısı: bütün sorular mühürlü ve kusursuz mu? (10-1-6, soru adı, .md ya da test .json da olur)
  denetim.py paket 10-1                   mühürsüz soruları cevapsız paket yapar → denetim/10-1_sorular.txt ve 10-1_cevaplar.json
                                          (--hepsi: mühürlüleri de)
  denetim.py isle denetim/10-1_cevaplar.json --kim Codex
                                          cevapları anahtarla karşılaştırır, geçeni mühürler
  denetim.py pdf Ogrenci.pdf [Ogretmen.pdf] [--icerik 10-1] [--levha klasor]
                                          sayfa kapısı; --icerik: bölümün bütün soruları ve grafikleri sayfada mı?

Mühür, sorunun o günkü hâline aittir: metni, çizimi ya da cevabı değişen soru yeniden çözülür.
Çıkış kodu: 0 = geçti, 1 = geçmedi.
"""
import argparse, collections, datetime, hashlib, json, re, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import havuz

BURASI = Path(__file__).resolve().parent
KUSURLAR = """- Tek doğru: kesin doğru seçenek yok ya da iki doğru var
- Koşul: sonucu garanti eden bilgi yazılmamış (başlangıç sıcaklığı, fazla madde, ısı kaybı, az çözünürlük…)
- Dayanak: yargı verilen metin, tablo ya da grafikten çıkmıyor
- Belirsizlik: hangi an, hangi kap ya da hangi değişken olduğu belli değil
- Kapsam: bu konuya kadar öğretilmemiş bilgi ya da programın izin vermediği hesap isteniyor
- Dil ve biçim: bozuk cümle, eksik tablo ya da çizim, aynı seçenek, kökte çelişki
- Kimyasız çözüm: kimya bilmeyen ama okuduğunu anlayıp dört işlem yapabilen biri doğru seçeneği kesin buluyor (yalnız tablo ya da grafik okuma, dört işlem, sağduyu, cevap metinde). Sorun alanına "K: " ile başlayıp nasıl çözüldüğünü yaz. Güvenlik, konusu olan değişken kontrolü ve tanecik modelinde sayma kusur değildir."""


def klasor():
    k = havuz.kok() / "denetim"
    k.mkdir(exist_ok=True)
    return k


def muhurler():
    y = havuz.kok() / "denetim/muhurler.json"
    return havuz.oku(y) if y.exists() else {}


def yaz(yol, veri):
    Path(yol).write_text(json.dumps(veri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- soru kapısı
def muhur_durumu(k, M):
    """('tamam' | 'yok' | 'kaldı' | 'metin' | 'cizim', açıklama)"""
    m = M.get(k["ad"])
    if not m:
        return "yok", "henüz cevapsız çözülmedi"
    i = havuz.iz(k)
    if m["iz"]["metin"] != i["metin"]:
        return "metin", "mühürden sonra metni değişti, yeniden çözülmeli"
    if m["sonuc"] != "geçti":
        return "kaldı", m.get("sorun") or f"çözen {m.get('cevap')} dedi, anahtar {k['q']['c']}"
    if m["iz"]["cizim"] != i["cizim"]:
        return "cizim", "mühürden sonra çizimi değişti, yeniden bakılmalı"
    return "tamam", "çözümü mühürden sonra değişti" if m["iz"]["cozum"] != i["cozum"] else ""


def kusurlar(k):
    """Makinenin görebildiği kusurlar: [(✗ | ⚠, ne)]"""
    q, b, o = k["q"], k["bg"] or {}, []
    sec = havuz.secenekler(q)
    if len(sec) not in (4, 5) or len(set(sec)) != len(sec):
        o.append(("✗", f"seçenekler: {len(sec)} tane, {len(set(sec))} farklı"))
    if q.get("c") not in tuple("ABCDE"[:len(sec)]):
        o.append(("✗", f"cevap harfi {q.get('c')!r}"))
    if not (q.get("cz") or "").strip():
        o.append(("✗", "çözümü yok"))
    yazi = " ".join(str(q.get(a) or "") for a in ("on", "ks2", "ks")) + " ".join(q.get("onc") or [])
    ham = json.dumps(q, ensure_ascii=False)
    gorseli = any(x.get(a) for x in (q, b) for a in ("gs", "gr", "tb")) or "<svg" in ham or "<img" in ham or "<table" in ham or "<svg" in str(b)
    if not gorseli and (q.get("uy") in ("Görselli", "Grafikli", "Tablolu") or re.search(
            r"\b([Gg]rafi[kğ]|[Tt]ablo|[Gg]örsel|[Şş]ekil)(te|ta|de|da|deki|daki|teki|taki|e|a|i|ı|ye|ya)?\b[^.]*(veril|göster|göre|incele)", yazi)):
        o.append(("✗", "metin görsel, tablo ya da grafik istiyor ama yok"))
    if yazi.count("{") != yazi.count("}") or yazi.count("__") % 2:
        o.append(("✗", "kapanmamış formül ya da alt çizgi işareti"))
    if q.get("kk") and (q["kk"] == "Olumsuz kök") != ("__" in q.get("ks", "")):
        o.append(("⚠", "olumsuz kökün altı çizili değil ya da tersi"))
    if re.match(r"\W*Bir öğrenci\b", q.get("on") or q["ks"]):
        o.append(("⚠", "“Bir öğrenci” diye başlıyor"))
    if q.get("kk") == "Hesaplamalı" and q.get("kaz"):
        import test_denetle
        if test_denetle.durum(q["kaz"], test_denetle.hesap_izni()) == "yasak":
            o.append(("✗", f"{q['kaz']} için program hesabı yasaklıyor"))
    return o


def kapi(adlar):
    L, M, hata, uyari = havuz.liste(adlar), muhurler(), [], []
    say = collections.Counter(x["ad"] for x in L)
    for x in L:
        yer = x["ad"] + (f" ({x['yer']})" if x["yer"] else "")
        if not x["kayit"]:
            hata.append(f"{yer}: havuzda yok")
            continue
        if say[x["ad"]] > 1:
            hata.append(f"{yer}: aynı soru {say[x['ad']]} yerde")
        d, ne = muhur_durumu(x["kayit"], M)
        if d != "tamam":
            hata.append(f"{yer}: {ne}")
        elif ne:
            uyari.append(f"{yer}: {ne}")
        for s, ne in kusurlar(x["kayit"]):
            (hata if s == "✗" else uyari).append(f"{yer}: {ne}")
    for h in hata:
        print("✗", h)
    for u in uyari:
        print("⚠", u)
    tamam = sum(bool(x["kayit"]) and muhur_durumu(x["kayit"], M)[0] == "tamam" for x in L)
    print(f"\n{len(L)} soru, {tamam} mühürlü. " + ("Soru kapısı: GEÇTİ." if L and not hata else f"Soru kapısı: GEÇMEDİ ({len(hata)} sorun). Geçmeyen basılmaz."))
    return bool(hata) or not L


def durum():
    M, S = muhurler(), havuz.sorular()
    for p in sorted((havuz.kok() / "icerik-yonergesi").glob("[0-9]*-*"), key=lambda p: [int(x) for x in p.name.split("-")]):
        L = [x for x in havuz.liste([p.name]) if x["kayit"]]
        n = sum(muhur_durumu(x["kayit"], M)[0] == "tamam" for x in L)
        print(f"{p.name}: basılacak {len(L)} sorudan {n} mühürlü" + ("" if n == len(L) else f", {len(L) - n} bekliyor"))
    d = collections.Counter(muhur_durumu(S[a], M)[0] for a in M if a in S)
    print(f"Havuz geneli: {len(S)} sorudan {d['tamam']} mühürlü" + "".join(f", {v} {k}" for k, v in (("kaldı", d["kaldı"]), ("değişti", d["metin"] + d["cizim"])) if v)
          + ". Mühürsüz soru yanlış demek değildir; basılacağı zaman çözülür.")
    return 0


def ders_notu(konu):
    """Konunun kartı ve ders notu (cevap anahtarı olmayan bölümler); çözen kapsamı buradan görür."""
    for p in havuz.icerik_dosyalari(konu) if konu and konu.count("-") == 2 else []:
        m = re.search(r"^## Konu kartı.*?(?=^## 3\.)", p.read_text(encoding="utf-8"), re.S | re.M)
        if m:
            return m[0].strip()
    return ""


def degisti(eski, simdi):
    """Sorunun metni ya da çizimi o günden beri değişti mi? (eski iz yoksa bilinmez, değişmedi sayılır)"""
    return any((eski or simdi).get(a) != simdi[a] for a in ("metin", "cizim"))


def paket(adlar, hepsi):
    M, L = muhurler(), []
    for x in havuz.liste(adlar):
        if not x["kayit"]:
            sys.exit(f"{x['ad']}: havuzda yok")
        if x["ad"] not in {y["ad"] for y in L} and (hepsi or muhur_durumu(x["kayit"], M)[0] != "tamam"):
            L.append(x)
    if not L:
        print("Çözülecek soru yok, hepsi mühürlü.")
        return 0
    ilk = Path(adlar[0]).stem if adlar[0].endswith((".md", ".json")) else adlar[0].replace("/", "-")
    ad = re.sub(r"[^\w.-]+", "_", ilk if len(adlar) == 1 else f"{ilk}_ve_{len(adlar) - 1}")
    hedef = klasor() / f"{ad}_cevaplar.json"
    eski, simdi = havuz.oku(hedef).get("cevaplar", {}) if hedef.exists() else {}, {x["ad"]: havuz.iz(x["kayit"]) for x in L}
    dolu = [a for a, i in simdi.items() if isinstance(eski.get(a), dict) and eski[a].get("cevap") and not degisti(eski[a].get("iz"), i) and degisti(M.get(a, {}).get("iz", {"metin": 0}), i)]
    if dolu:
        sys.exit(f"{hedef.name} içinde işlenmemiş {len(dolu)} cevap var. Önce: denetim.py isle denetim/{hedef.name} --kim <çözen>")
    s = [f"{len(L)} SORU · CEVAPSIZ", "", "Soruları cevap anahtarına, çözüme, havuza ve içerik dosyalarına bakmadan çöz.",
         f"Her soru için denetim/{ad}_cevaplar.json dosyasına harfi yaz. Kusur görürsen \"sorun\" alanına tek cümleyle yaz (harfi yine yaz; doğru seçenek yoksa \"-\").",
         "Aranacak kusurlar:", KUSURLAR, "", f"Bitince: python3 standart/araclar/denetim.py isle denetim/{ad}_cevaplar.json --kim <adın>"]
    onceki = None
    for konu, grup in [(k, [x for x in L if (x["kayit"]["konu"] or x["kayit"]["bolum"]) == k]) for k in dict.fromkeys(x["kayit"]["konu"] or x["kayit"]["bolum"] for x in L)]:
        s += ["", "=" * 70, f"KONU {konu or ad}"]
        if ders_notu(konu):
            s += ["Bu konuda öğretilenler (kapsam için):", ders_notu(konu)]
        for x in grup:
            k = x["kayit"]
            if k["bg"] and k["bg"] != onceki:
                s += ["", "BAĞLAM: " + havuz.baglam_metni(k)]
            onceki = k["bg"]
            s += ["", f"=== {x['ad']}" + (f" · {k['q']['kaz']}" if k["q"].get("kaz") else ""), havuz.metin(k)]
    (klasor() / f"{ad}_sorular.txt").write_text("\n".join(s) + "\n", encoding="utf-8")
    yaz(hedef, {"liste": adlar, "cevaplar": {a: {"cevap": "", "sorun": "", "iz": i} for a, i in simdi.items()}})
    print(f"{len(L)} soru → denetim/{ad}_sorular.txt\nCevaplar → denetim/{ad}_cevaplar.json")
    return 0


def isle(yol, kim):
    if not kim or kim.strip().lower() == "claude":
        sys.exit("Soruyu yazan çözmez: --kim Codex ya da temiz bir alt ajan olmalı.")
    try:
        d = havuz.oku(yol)
    except (OSError, ValueError) as h:
        sys.exit(f"{yol} okunamadı: {h}")
    test = {x["ad"]: x["kayit"] for a in d.get("liste", []) if a.endswith(".json") for x in havuz.liste([a])}
    cevap = d.get("cevaplar", d)
    bos = [a for a, c in cevap.items() if not (c if isinstance(c, str) else c.get("cevap"))]
    if bos:
        sys.exit(f"{len(bos)} sorunun cevabı boş ({', '.join(bos[:5])}…). Önce hepsini çöz; anahtar sonra gösterilir.")
    M, kalan, degisen = muhurler(), [], []
    for a, c in cevap.items():
        k = test.get(a) or havuz.bul(a)
        if not k:
            sys.exit(f"{a}: havuzda yok")
        c = {"cevap": c} if isinstance(c, str) else c
        harf, sorun = c["cevap"].strip().upper(), (c.get("sorun") or "").strip()
        if harf not in tuple("ABCDE-"):
            sys.exit(f"{a}: cevap “{c['cevap']}” olamaz; tek harf (A–E) ya da - yaz, düşünceni sorun alanına yaz. Hiçbir cevap işlenmedi.")
        if degisti(c.get("iz"), havuz.iz(k)):
            degisen.append(a)
            continue
        gecti = harf == k["q"]["c"] and not sorun
        M[k["ad"]] = {"sonuc": "geçti" if gecti else "kaldı", "kim": kim, "tarih": datetime.date.today().isoformat(), "cevap": harf, "iz": havuz.iz(k)}
        if sorun:
            M[k["ad"]]["sorun"] = sorun
        if not gecti:
            kalan.append((k, harf, sorun))
    klasor()
    yaz(havuz.kok() / "denetim/muhurler.json", dict(sorted(M.items())))
    print(f"{len(cevap)} soru, {len(cevap) - len(kalan) - len(degisen)} geçti, {len(kalan)} kaldı.")
    if degisen:
        print(f"✗ Paketten sonra değişti, cevabı sayılmadı; paketi yeniden çıkar: {', '.join(degisen)}")
    for k, harf, sorun in kalan:
        print(f"\n✗ {k['ad']}: anahtar {k['q']['c']}, çözen {harf}" + (f"\n  sorun: {sorun}" if sorun else "") + f"\n  çözüm: {havuz.duz(k['q'].get('cz') or '')}")
    return bool(kalan or degisen)


# ---------------------------------------------------------------- sayfa kapısı
BIRIM = r"(?:°C|K|g|mg|kg|mL|L|mol|atm|kPa|mmHg|kJ|J|cm|mm|nm|pm|s|dk|saat|gün|akb)"
ALT = str.maketrans("₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹", "01234567890123456789")


def pdf_oku(yol, *ek):
    kaynak = BURASI / "pdf_oku.swift"
    prog = Path(tempfile.gettempdir()) / f"fewrite_pdf_oku_{hashlib.sha1(kaynak.read_bytes()).hexdigest()[:10]}"
    if not prog.exists():
        r = subprocess.run(["swiftc", "-O", str(kaynak), "-o", str(prog)], capture_output=True, text=True)
        if r.returncode:
            sys.exit("PDF okuyucu derlenemedi: " + r.stderr[:300])
    r = subprocess.run([str(prog), str(yol), *map(str, ek)], capture_output=True)
    if r.returncode:
        sys.exit(f"{yol}: {r.stderr.decode().strip()}")
    return [] if ek else json.loads(r.stdout)


def sade(t):
    """Karşılaştırma için: yalnız harf ve rakam."""
    t = re.sub("\xad ?", "", str(t)).translate(ALT).replace("İ", "i").replace("I", "ı").lower()
    return re.sub(r"[\W_]+", "", t)


def aralik(L):
    """[4, 5, 6, 9] → 4–6, 9"""
    o = []
    for n in sorted(set(L)):
        if o and n == o[-1][1] + 1:
            o[-1][1] = n
        else:
            o.append([n, n])
    return ", ".join(f"{a}" if a == b else f"{a}–{b}" for a, b in o)


def govde(s):
    """Sayfanın üst ve alt süsü dışındaki yazılar."""
    return [p for p in s["parca"] if 24 < p[2] < 276]


def sayfa_denet(S, ogretmen):
    """[(✗ | ⚠, ne, sayfalar)]"""
    B = collections.OrderedDict()

    def ekle(sev, ne, no):
        B.setdefault((sev, ne), []).append(no)

    for s in S:
        if abs(s["en"] - 210) > 1 or abs(s["boy"] - 297) > 1:
            ekle("✗", f"A4 değil ({s['en']:.0f} × {s['boy']:.0f} mm)", s["no"])
        tam = "\n".join(p[0] for p in s["parca"])
        m = re.search(r"undefined|\bNaN\b|\bnull\b|\[object|�|□|<br|&nbsp;|&[lg]t;|__|[{}]", re.sub(r"_{3,}", "", tam))
        if m:
            ekle("✗", f"çöp yazı “{m[0]}”", s["no"])
        if not ogretmen and re.search(r"Öğretmen sürümü|Puanlama|(?i:cevap anahtar)|^\s*(Cevap|Çözüm)\s*:|^\d+\. Soru · [A-E]\b|[·–-] Çözüm(ler)?$|^Çözümler$", tam, re.M):
            ekle("✗", "öğrenci baskısında cevap ya da öğretmen notu", s["no"])
        G = govde(s)
        for p in G:
            if p[1] < 6 or p[1] + p[3] > 204:
                ekle("✗", f"yazı sayfadan taşıyor: “{p[0][:30]}”", s["no"])
            if len(p[0]) > 6 and (re.search(r"[→⇄⇌=×]$", p[0]) or re.search(r"[→⇄⇌].*\s\+$", p[0])):
                ekle("⚠", f"denklem satır sonunda bölünmüş: “{p[0][-24:]}”", s["no"])
        for i, p in enumerate(G):
            for r in G[i + 1:]:
                en, boy = min(p[1] + p[3], r[1] + r[3]) - max(p[1], r[1]), min(p[2] + p[4], r[2] + r[4]) - max(p[2], r[2])
                if en > 1.5 and boy > .5 * min(p[4], r[4]) and en * boy > .25 * min(p[3] * p[4], r[3] * r[4]) and min(len(p[0]), len(r[0])) > 1 \
                        and sade(p[0]) not in sade(r[0]) and sade(r[0]) not in sade(p[0]):       # beyaz kenarlı yazı iki kez çizilir
                    ekle("✗", f"yazılar üst üste: “{p[0][:22]}” ve “{r[0][:22]}”", s["no"])
        for p, r in zip(G, G[1:]):
            if re.search(r"(^|[\s(])\d+([.,]\d+)?$", p[0]) and re.match(BIRIM + r"(?![\w’'])", r[0]) and 1 < r[2] - p[2] < 8 and r[1] < p[1] + 5 and p[3] > 30:
                ekle("⚠", "sayı ile birimi ayrı satırda", s["no"])
        if s["bos"] > 110 and s["bosY"] + s["bos"] > 277:
            ekle("⚠", "sayfanın alt yarısı boş", s["no"])
    # sayfa numarası
    aday = {s["no"]: {int(p[0]) for p in s["parca"] if p[2] > 270 and re.fullmatch(r"\d{1,3}", p[0])} for s in S}
    fark = collections.Counter(x - n for n, l in aday.items() for x in l).most_common(1)
    if not fark:
        ekle("⚠", "hiçbir sayfada sayfa numarası yok", 0)
    else:
        for n, l in aday.items():
            if not l:
                ekle("⚠", "sayfa numarası yok", n)
            elif n + fark[0][0] not in l:
                ekle("✗", f"sayfa numarası sırası bozuk ({', '.join(map(str, sorted(l)))})", n)
    # test, deneme ve etkinlik sırası; soru numaraları
    bloklar = []
    for s in S:
        b = next((m for p in s["parca"] if p[2] < 24 for m in [re.fullmatch(r"(?:Fe\s+)?(Test|Deneme|Etkinlik|Yazılı)\s*(\d+)", p[0])] if m), None)
        if b:
            ad = (b[1], int(b[2]))
            if not bloklar or bloklar[-1][0] != ad:
                bloklar.append((ad, []))
            bloklar[-1][1].append(s)
        elif bloklar and bloklar[-1][0]:
            bloklar.append((None, []))
    son = {}
    for ad, sayfalar in bloklar:
        if not ad:
            continue
        if ad[1] != son.get(ad[0], 0) + 1:
            ekle("✗", f"{ad[0]} {ad[1]}, {ad[0]} {son.get(ad[0], 0)}’dan sonra geliyor" if son.get(ad[0]) else f"{ad[0]} {ad[1]} ile başlıyor", sayfalar[0]["no"])
        son[ad[0]] = ad[1]
        if ad[0] in ("Test", "Deneme"):
            no = [int(m[1]) for s in sayfalar for p in govde(s) for m in [re.match(r"(\d{1,2})\.(?!\d)", p[0])] if m and (12 < p[1] < 17.5 or 110 < p[1] < 116)]
            eksik, cift = sorted(set(range(1, max(no or [0]) + 1)) - set(no)), [n for n, c in collections.Counter(no).items() if c > 1]
            if eksik or cift or not no:
                ekle("✗", f"{ad[0]} {ad[1]} soru numaraları: " + "; ".join(x for x in (f"{aralik(eksik)} yok" if eksik else "", f"{aralik(cift)} iki kez" if cift else "", "" if no else "bulunamadı") if x), sayfalar[0]["no"])
    return [(sev, ne, no) for (sev, ne), no in B.items()]


def parmak(k):
    """Sorunun sayfada aranacak ayırt edici yazıları (uzundan kısaya)."""
    q = k["q"]
    aday = [q.get("on"), q.get("ks2"), *(q.get("onc") or []), q.get("ks"), *havuz.secenekler(q)]
    return sorted({x for a in aday if a for x in [sade(havuz.duz(a).split("\n")[0])] if len(x) > 14}, key=len, reverse=True)


def icerik_denet(S, L, ogretmen):
    metin = [sade("".join(p[0] for p in s["parca"])) for s in S]
    butun = "".join(metin)
    B, yok, bozuk = [], [], []
    say = collections.Counter(a for k in havuz.sorular().values() for a in parmak(k))
    for x in L:
        P = parmak(x["kayit"])
        T = [a for a in P if say[a] < 2] or P          # “yargılarından hangileri doğrudur” gibi ortak yazılar kanıt sayılmaz
        if sum(len(a) for a in T if a in butun) < max(1, .3 * sum(map(len, T))):
            yok.append(x)
            continue
        puan = [sum(len(a) for a in P if a in m) for m in metin]
        sayfalar = [s for s, n in zip(S, puan) if n > .7 * max(puan)]
        for kaynak in (x["kayit"]["q"], x["kayit"]["bg"] or {}):
            g = kaynak.get("gr") or {}
            for e in (g.get("x"), g.get("y")):
                ad = havuz.duz(e.get("ad") or "") if isinstance(e, dict) else ""
                if len(sade(ad)) < 3 or "^" in ad:
                    continue
                for s in sayfalar:
                    if not any(sade(ad) in sade(p[0]) for p in s["parca"]) and any(sade(ad.split("(")[0]) in sade(p[0]) for p in s["parca"]):
                        bozuk.append((s["no"], x["ad"]))
    if yok:
        B.append(("✗", f"{len(yok)} soru sayfalarda bulunamadı: " + ", ".join(f"{x['ad']} ({x['yer']})" for x in yok[:12]), [0]))
    if bozuk:
        B.append(("✗", "grafik parçalanmış, eksen adı bölünmüş: " + ", ".join(sorted({a for _, a in bozuk})), [n for n, _ in bozuk]))
    return B


def pdf(dosyalar, icerik, levha):
    L = havuz.liste(icerik) if icerik else []
    bilinmeyen = [x["ad"] for x in L if not x["kayit"]]
    if bilinmeyen or icerik is not None and not L:
        sys.exit(f"--icerik bulunamadı: {', '.join(bilinmeyen) or ' '.join(icerik) or 'boş'}. Bölüm (10-1), konu (10-1-6), soru adı, .md ya da .json yaz.")
    toplam = 0
    for d in dosyalar:
        ogretmen = "gretmen" in Path(d).name or "ozumlu" in Path(d).name
        S = pdf_oku(d)
        B = sayfa_denet(S, ogretmen) + (icerik_denet(S, L, ogretmen) if L else [])
        hata = [b for b in B if b[0] == "✗"]
        toplam += len(hata)
        print(f"\n{Path(d).name} · {len(S)} sayfa · {'öğretmen' if ogretmen else 'öğrenci'}")
        for sev, ne, no in sorted(B, key=lambda b: (b[0] != "✗", b[2])):
            no = [n for n in no if n]
            print(f"{sev} {'sayfa ' + aralik(no) + ': ' if no else ''}{ne}")
        if not B:
            print("✓ sorun yok")
    print("\nSayfa kapısı: " + ("ölçümden GEÇTİ. Levhalara gözle bakmadan bitti deme." if not toplam else f"GEÇMEDİ ({toplam} hata). Geçmeyen basılmaz."))
    for d in dosyalar if levha else []:
        hedef = Path(levha) / Path(d).stem
        pdf_oku(d, "--levha", hedef)
        print(f"Gözle bakılacak levhalar: {hedef}")
    return bool(toplam)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("komut", choices=["durum", "kapi", "paket", "isle", "pdf"])
    ap.add_argument("ad", nargs="*")
    ap.add_argument("--hepsi", action="store_true")
    ap.add_argument("--kim")
    ap.add_argument("--icerik", nargs="*")
    ap.add_argument("--levha")
    a = ap.parse_args()
    if a.komut != "durum" and not a.ad:
        ap.error("bölüm, konu, soru ya da dosya yaz")
    sys.exit(int(durum() if a.komut == "durum" else kapi(a.ad) if a.komut == "kapi" else paket(a.ad, a.hepsi) if a.komut == "paket"
                 else isle(a.ad[0], a.kim) if a.komut == "isle" else pdf(a.ad, a.icerik, a.levha)))
