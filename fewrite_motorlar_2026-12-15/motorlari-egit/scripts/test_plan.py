#!/usr/bin/env python3
"""Test Motoru — soru dağılımı planlayıcı (Mod-O otomatik / Mod-S öğretmen seçimli).

Mod-O (varsayılan): yalnız soru sayısı verilir; motor Soru Sınıfı, set (bağlam),
uyaran (bağlamsız/metin/görsel/deney/grafik/tablo), kök biçimi (öncüllü/olumsuz/hesap),
Tip ve zorluk dağılımını öğrenilmiş oranlardan hesaplar.
Mod-S: öğretmen bazı ya da bütün sayıları verir (--secim); verilmeyenler Mod-O ile dolar.

Kullanım:
  python3 test_plan.py --tur ogrenme --n 10 --oc KİM.10.1.9         # --n yazılmazsa türün olağan soru sayısı
  python3 test_plan.py --tur ogrenme --n 100            # 10–12'lik testlere böler
  python3 test_plan.py --tur ogrenme --n 100 --bolme yok
  python3 test_plan.py --tur ogrenme --n 10 --secim "set:0,grafik:4,onculu:5,Tip6b:2"
  python3 test_plan.py --tur ogrenme --n 12 --zorluk 40/45/15      # bir ÖÇ'nün ilk testi (TK5)
Türler: ogrenme · beceri · bolum · tema · sarmal · ust_duzey
--oc    : testin ÖÇ'leri (virgülle). Program o ÖÇ'de hesap istemiyorsa hesap sorusu konmaz; --hesap yok da aynı işi görür.
--secim : set (toplam set sorusu; "set:2x2" iki tane ikili, "set:1x4" tek dörtlü) · sinif1/sinif2 (tekil soru sınıfı) ·
  yok/metin/gorsel/deney/grafik/tablo (uyaran) · onculu/olumsuz/hesap · K/O/Z (zorluk) ·
  TipXy (Tip5a:2 tam iki tane, Tip5a:0 hiç; Tip5:3 alt tipi serbest). Verilen sayı aynen uygulanır.
"? ..." satırı öğretmene sorulacak sorudur: plan yazılmaz, çıkış kodu 2. Cevap alınmadan soru yazma.
--sorma : sorulacak şey olsa da plan yapar (öğretmen "olduğu gibi yap" derse).
"""
import argparse, json, math, re, sys
from collections import Counter
from functools import lru_cache
from itertools import cycle, islice

KOVA = ["yok", "metin", "gorsel", "deney", "grafik", "tablo"]
KOVA_AD = {"yok": "Bağlamsız", "metin": "Metin/günlük hayat", "gorsel": "Görsel/model",
           "deney": "Deney", "grafik": "Grafik", "tablo": "Tablo"}

# Öğrenilmiş varsayılanlar: piyasa uyaran dağılımı (5.082 soru) A4/A6/A8/TK6 sınırlarına çekildi.
TUR = {
    "ogrenme":   dict(ad="TTür1 Öğrenme Testi", aralik=(10, 12), set_pay=0.25, set_sinif="Sınıf3", tekil_sinif="Sınıf1",
                      birlestirici=0.0, uyaran=[20, 25, 15, 15, 12.5, 12.5], onculu=0.30, olumsuz=0.15, hesap=0.20,
                      zorluk=(0.30, 0.45, 0.25), set_yer="son"),
    "beceri":    dict(ad="TTür2 Beceri/Bağlam Testi", aralik=(4, 8), set_pay=1.0, set_sinif="Sınıf3", tekil_sinif="Sınıf1",
                      birlestirici=0.0, uyaran=[0, 50, 10, 15, 12.5, 12.5], onculu=0.25, olumsuz=0.15, hesap=0.25,
                      zorluk=(0.30, 0.45, 0.25), set_yer="bas"),
    "bolum":     dict(ad="TTür3 Bölüm Testi", aralik=(10, 12), set_pay=0.25, set_sinif="Sınıf4", tekil_sinif="Sınıf2",
                      birlestirici=0.5, uyaran=[20, 25, 15, 15, 12.5, 12.5], onculu=0.30, olumsuz=0.15, hesap=0.20,
                      zorluk=(0.30, 0.45, 0.25), set_yer="orta"),
    "tema":      dict(ad="TTür3 Tema Testi", aralik=(10, 12), set_pay=0.25, set_sinif="Sınıf4", tekil_sinif="Sınıf2",
                      birlestirici=0.5, uyaran=[20, 25, 15, 15, 12.5, 12.5], onculu=0.30, olumsuz=0.15, hesap=0.20,
                      zorluk=(0.30, 0.45, 0.25), set_yer="orta"),
    "sarmal":    dict(ad="TTür4 Sarmal Test", aralik=(8, 10), set_pay=0.0, set_sinif="Sınıf3", tekil_sinif="Sınıf1",
                      birlestirici=0.3, uyaran=[20, 25, 15, 15, 12.5, 12.5], onculu=0.30, olumsuz=0.15, hesap=0.20,
                      zorluk=(0.30, 0.45, 0.25), set_yer="yok"),
    "ust_duzey": dict(ad="TTür5 Üst Düzey Test", aralik=(6, 8), set_pay=0.5, set_sinif="Sınıf4", tekil_sinif="Sınıf2",
                      birlestirici=1.0, uyaran=[0, 30, 15, 25, 15, 15], onculu=0.25, olumsuz=0.10, hesap=0.25,
                      zorluk=(0.0, 0.40, 0.60), set_yer="bas"),
}

# kova × biçim → Tip seçenekleri (sırayla döndürülür)
TIP = {
    "yok":    {"onculu": ["Tip3g"], "olumsuz": ["Tip3a"], "hesap": ["Tip3f"], "tek": ["Tip3e", "Tip3i", "Tip2c", "Tip3h", "Tip3l"]},
    "metin":  {"onculu": ["Tip1"], "olumsuz": ["Tip3a"], "hesap": ["Tip3f"], "tek": ["Tip3j", "Tip3b", "Tip3k", "Tip3c"]},
    "gorsel": {"onculu": ["Tip4a"], "olumsuz": ["Tip4c"], "hesap": [], "tek": ["Tip4d", "Tip4b"]},
    "deney":  {"onculu": ["Tip6c", "Tip6d"], "olumsuz": ["Tip6c"], "hesap": ["Tip6b"], "tek": ["Tip6a", "Tip6e"]},
    "grafik": {"onculu": ["Tip5a"], "olumsuz": ["Tip5c"], "hesap": ["Tip5d"], "tek": ["Tip5d", "Tip5b"]},
    "tablo":  {"onculu": ["Tip5a"], "olumsuz": ["Tip5c"], "hesap": ["Tip5d"], "tek": ["Tip2b", "Tip5b"]},
}
BICIM_TERCIH = {  # biçimin yerleşeceği kova sırası
    "hesap":   ["deney", "grafik", "tablo", "metin", "yok"],
    "onculu":  ["metin", "yok", "gorsel", "deney", "grafik", "tablo"],
    "olumsuz": ["yok", "gorsel", "grafik", "tablo", "metin", "deney"],
}
BICIM_AD = {"onculu": "öncüllü", "olumsuz": "olumsuz", "hesap": "hesap"}
# yalnız öğretmenin seçimi gerektirirse kullanılan birleşimler
EK = [("gorsel", "tek", "Tip4c"), ("grafik", "tek", "Tip5c"), ("tablo", "tek", "Tip5c"), ("tablo", "tek", "Tip5d"), ("deney", "tek", "Tip6c"), ("deney", "tek", "Tip6d"),
      ("tablo", "tek", "Tip2a"), ("tablo", "tek", "Tip2d"), ("gorsel", "tek", "Tip3d"), ("metin", "tek", "Tip3d")]
TIPLER = {t for kv in TIP.values() for l in kv.values() for t in l} | {t for _, _, t in EK}
VARSAYILAN = {"ogrenme": 10, "beceri": 5, "bolum": 12, "tema": 12, "sarmal": 10, "ust_duzey": 8}
ES = {"bağlamsız": "yok", "metinli": "metin", "gündelik": "metin", "günlük": "metin", "görsel": "gorsel", "görselli": "gorsel", "gorselli": "gorsel", "deneyli": "deney",
      "grafikli": "grafik", "tablolu": "tablo", "öncüllü": "onculu", "öncül": "onculu", "oncullu": "onculu", "hesaplı": "hesap", "hesapli": "hesap", "işlem": "hesap", "işlemli": "hesap",
      "kolay": "K", "orta": "O", "zor": "Z", "k": "K", "o": "O", "z": "Z", "sınıf1": "sinif1", "sınıf2": "sinif2", "bağlam": "set", "bağlamlı": "set"}
YAZIYLA = {w: i for i, w in enumerate("sıfır bir iki üç dört beş altı yedi sekiz dokuz on".split())}
SAYI = {2: "iki mi", 4: "dört mü", 6: "altı mı", 8: "sekiz mi", 10: "on mu", 12: "on iki mi"}
HESAPSIZ = {"Tip3f": "Tip3i", "Tip6b": "Tip6e"}          # hesap istenmeyen ÖÇ'de yerine önerilen Tip
AGIR = {"Tip6b", "Tip6d"}                                # çok adımlı; kolay sıraya konmaz
SET_ZORLUK = {2: ["KZ"], 3: ["KOZ"], 4: ["KOOZ"], 5: ["KOOOZ", "KOOZZ"], 6: ["KKOOZZ"]}
SET_ZORLUK_UST = {2: ["OZ"], 3: ["OOZ"], 4: ["OOZZ"], 5: ["OOZZZ"], 6: ["OOOZZZ"]}   # kolay sorusu olmayan testte


def desenler(b, kolay, hepsi=False):
    """Set içi zorluk: kolayla (üst düzeyde ortayla) başlar, zorla biter, arada geri düşmez."""
    if hepsi:
        olagan = desenler(b, kolay)
        butun = ["K" * i + "O" * (b - i - k) + "Z" * k for i in range(1, b) for k in range(1, b - i + 1)] if kolay else ["O" * i + "Z" * (b - i) for i in range(1, b)]
        return olagan + [x for x in butun if x not in olagan]
    hazir = (SET_ZORLUK if kolay else SET_ZORLUK_UST).get(b)
    if hazir:
        return hazir
    u = b // 3
    return ["K" * u + "O" * (b - 2 * u) + "Z" * u] if kolay else ["O" * (b // 2) + "Z" * (b - b // 2)]


def yuvarla(x):
    return int(math.floor(x + 0.5))


def hamilton(n, agirlik):
    """n'yi ağırlıklara en büyük kalanla böl; eşitlikte önceki öge."""
    t = sum(agirlik)
    if n <= 0 or t <= 0:
        return [0] * len(agirlik)
    kes = [n * a / t for a in agirlik]
    taban = [int(math.floor(k)) for k in kes]
    kalan = n - sum(taban)
    sira = sorted(range(len(kes)), key=lambda i: (-(kes[i] - taban[i]), i))
    for i in sira[:kalan]:
        taban[i] += 1
    return taban


def bol(tur, n):
    """Büyük sayıyı türün aralığındaki testlere böl. Beceri testi 4–6 ya da 8 sorudur (7 olmaz)."""
    if tur == "beceri":
        son = {0: [], 1: [5, 4], 2: [5, 5], 3: [6, 5], 4: [4], 5: [5], 6: [6], 7: [5, 5, 5]}[n % 8]
        return [8] * (n // 8 - (1 if n % 8 in (1, 2, 3, 7) else 0)) + son
    lo, hi = TUR[tur]["aralik"]
    k = max(1, math.ceil(n / hi))
    while n / k < lo and k > 1:
        k -= 1
    taban, art = divmod(n, k)
    return [taban + (1 if i < art else 0) for i in range(k)]


def secim_oku(s):
    """'set:2, grafik:4, 3 öncüllü' → (sayılar, anlaşılmayan parçalar)."""
    d, anlasilmadi = {}, []
    for parca in re.split(r"[,;]", s or ""):
        if not parca.strip():
            continue
        m = re.fullmatch(r"\s*(.+?)\s*[:=]\s*(.+?)\s*", parca) or re.fullmatch(r"\s*(\D.*?)\s+(\d+)\s*", parca)
        ters = re.fullmatch(r"\s*(\d+)\s+(.+?)\s*", parca)
        k, v = (ters.group(2), ters.group(1)) if ters and not m else m.groups() if m else (parca, "")
        k = re.sub(r"\s+soru(su)?$", "", k.replace("İ", "i").replace("I", "ı").lower())
        tip = re.fullmatch(r"t[iı]p\s*([1-6])\s*([a-l]?)", k)
        k = f"Tip{tip.group(1)}{tip.group(2)}" if tip else ES.get(k, k)
        v = v.replace(" ", "").lower()
        boy = re.fullmatch(r"(\d+)x(\d+)", v)
        if k == "set" and boy:                            # 2x2 → [2, 2]; 1x4 → [4]
            d[k] = [int(boy.group(2))] * int(boy.group(1))
        elif k == "set" and re.fullmatch(r"\d+(\+\d+)+", v):
            d[k] = [int(x) for x in v.split("+")]
        elif (v.isdigit() or v in YAZIYLA) and (k in ("set", "sinif1", "sinif2", "K", "O", "Z", *KOVA, *BICIM_AD) or any(x.startswith(k) for x in TIPLER if tip)):
            d[k] = int(v) if v.isdigit() else YAZIYLA[v]
        else:
            anlasilmadi.append(parca.strip())
    return d, anlasilmadi


def uyar(y, k):
    """Soru (uyaran, biçim, Tip[, zorluk]) k seçimine giriyor mu? Tip5 bütün alt tipleri kapsar."""
    return (y[2] == k or (len(k) == 4 and y[2].startswith(k))) if k.startswith("Tip") else k in y


def say(S, k):
    """Sorularda k seçiminin sayısı (uyaran, biçim, zorluk, Tip ya da Tip ailesi)."""
    if k in ("sinif1", "sinif2"):
        return sum(not s["set"] and s["sinif"] == "Sınıf" + k[-1] for s in S)
    return sum(uyar((s["kova"], s["bicim"], s["tip"], s.get("zorluk")), k) for s in S)


def set_bol(tur, n, istenen=None):
    """Set boyları. Basılı sayfada set ya sağ sütunda 2 ya da tam sayfada 4–6 sorudur; artan soru tekil kalır."""
    if isinstance(istenen, list):
        return istenen
    if istenen is None:
        pay = TUR[tur]["set_pay"]
        if pay >= 1:
            istenen = n
        elif tur == "ust_duzey":                          # testin yarısı, 4–6 soruluk setlerle
            istenen = max(4, math.ceil(n * pay)) if n >= 4 else 0
        elif pay == 0 or n < 8:
            return []
        else:
            return [2] * max(1, yuvarla(n * pay) // 2)
    if istenen < 2:
        return []
    if tur in ("beceri", "ust_duzey"):
        istenen += 1 if tur == "ust_duzey" and istenen == 7 and n >= 8 else 0
        k = math.ceil(istenen / 6) if tur == "ust_duzey" else max(1, istenen // 4) if istenen > 7 else math.ceil(istenen / 6)
        return [istenen // k + (1 if i < istenen % k else 0) for i in range(k)]
    if istenen % 2:                                       # tek sayı yalnız --sorma ile gelir
        return [3] + [2] * ((istenen - 3) // 2) if istenen >= 3 else []
    return [2] * (istenen // 2)


def sorulacak(tur, n, secim):
    """Toplamı tutmayan ya da basılamayan seçimler; öğretmene sorulacak cümleler."""
    L = []
    ad = lambda d, adlar: ", ".join(f"{adlar.get(k, k)} {v}" for k, v in d.items())
    kv = {k: secim[k] for k in KOVA if k in secim}
    if sum(kv.values()) > n or (len(kv) == 6 and sum(kv.values()) != n):
        L.append(f"Uyaran seçimi {sum(kv.values())} soru ediyor ({ad(kv, KOVA_AD)}); test {n} soru. Hangisi değişsin?")
    b = {k: secim[k] for k in BICIM_AD if k in secim}
    if sum(b.values()) > n:
        L.append(f"Biçim seçimi {sum(b.values())} soru ediyor ({ad(b, BICIM_AD)}); test {n} soru. Hangisi azalsın?")
    z = {k: secim[k] for k in "KOZ" if k in secim}
    if sum(z.values()) > n or (len(z) == 3 and sum(z.values()) != n):
        L.append(f"Zorluk seçimi {sum(z.values())} soru ediyor ({ad(z, {'K': 'kolay', 'O': 'orta', 'Z': 'zor'})}); test {n} soru. Hangisi değişsin?")
    t = {k: v for k, v in secim.items() if k.startswith("Tip")}
    if sum(t.values()) > n:
        L.append(f"Tip seçimi {sum(t.values())} soru ediyor ({ad(t, {})}); test {n} soru. Hangisi azalsın?")
    s = secim.get("set")
    boy = s if isinstance(s, list) else set_bol(tur, n, s) if s else []
    top = sum(s) if isinstance(s, list) else (s or 0)
    if top > n:
        L.append(f"Set soruları {top}; test {n} soru. Set kaç soru olsun?")
    elif top == 1 or 1 in boy:
        L.append("Bir soruluk set olmaz: set olmasın mı, iki soru mu olsun?")
    elif any(x > 6 for x in boy):
        L.append("Bir sette en çok altı soru olur: kaç sete bölelim?")
    elif top and (3 in boy or (not isinstance(s, list) and top % 2 and tur not in ("beceri", "ust_duzey"))):
        L.append("Basılı sayfada set iki ya da dört–altı sorudur: " + (f"{SAYI.get(top - 1, top - 1)}, {SAYI.get(top + 1, top + 1)} olsun?"))
    sinif = secim.get("sinif1", 0) + secim.get("sinif2", 0)
    if sinif and sinif + top > n:
        L.append(f"Tekil soru seçimi {sinif}, set {top}; test {n} soru. Hangisi azalsın?")
    zorunlu = boy or (set_bol(tur, n) if tur == "beceri" else [])
    if zorunlu and secim.get("Z", 99) < len(zorunlu):
        L.append("Her set zor soruyla biter; zor soru sayısı buna yetmiyor. " + ("Zor soru eklensin mi?" if tur == "beceri" else "Zor soru mu eklensin, set mi çıksın?"))
    elif zorunlu and tur != "ust_duzey" and secim.get("K", 99) < len(zorunlu):
        L.append("Her set kolay soruyla başlar; kolay soru sayısı buna yetmiyor. " + ("Kolay soru eklensin mi?" if tur == "beceri" else "Kolay soru mu eklensin, set mi çıksın?"))
    if secim.get("olumsuz", 0) > n // 2:
        L.append(f"Olumsuz sorular art arda gelmez ve ilk soru olmaz; {n} soruda en çok {n // 2} olur. {n // 2} soru olsun mu?")
    if tur == "beceri" and n < 4:
        L.append("Beceri testi en az dört sorudur: dört mü olsun?")
    if tur == "beceri" and n == 7 and s is None:
        L.append("Beceri testi dört–altı soruluk tek set ya da sekiz soruluk iki settir: altı mı, sekiz mi olsun?")
    return L


def uygun_plan(tur, n, hesap_uygun=True, secim=None, borc=None, bborc=None, **ek):
    """Öğretmen set istemediyse ve seçtiği sayılar tutmuyorsa set azaltılarak yeniden denenir."""
    ilk = None
    for eksi in range(n):
        b, bb = None if borc is None else list(borc), None if bborc is None else dict(bborc)
        p = planla(tur, n, hesap_uygun, secim, borc=b, bborc=bb, set_eksi=eksi, **ek)
        tamam = not tutmayan(p, p["istek"])
        if tamam or ilk is None:
            ilk = p, b, bb
        if tamam or not secim or "set" in secim or tur == "beceri" or not p["set_boy"]:
            break
    p, b, bb = ilk
    if borc is not None:
        borc[:] = b
    if bborc is not None:
        bborc.update(bb)
    return p


def olumsuz_yeri(grup, gerek):
    """Olumsuz soruların yerleri (sona yakın): ilk soru değil, art arda değil; grup[i] = sorunun seti, gerek[set] = olumsuz sayısı."""
    adlar = sorted(gerek)

    @lru_cache(None)
    def ara(i, onceki, kalan):
        if i == len(grup):
            return None if any(kalan) else ()
        son = ara(i + 1, False, kalan)
        if son is None and i and not onceki and grup[i] in gerek and kalan[adlar.index(grup[i])]:
            son = ara(i + 1, True, tuple(k - (a == grup[i]) for a, k in zip(adlar, kalan)))
            son = None if son is None else (i, *son)
        return son
    return ara(0, False, tuple(gerek[a] for a in adlar))


def planla(tur, n, hesap_uygun=True, secim=None, ofset=0, borc=None, bborc=None, zorluk=None, set_eksi=0):
    """ofset: kitaptaki test sırası (set uyaranı ve Tip döndürme); borc: kova açığı (kitap dengesi); set_eksi: konmayacak set sayısı."""
    T = TUR[tur]
    secim = dict(secim or {})
    mod = "ogretmen" if secim else "otomatik"
    uyari, notlar, yerine = [], [], Counter()
    if not hesap_uygun:
        notlar.append("Program bu öğrenme çıktısında hesap istemiyor; hesap sorusu yok, A8 uygulanmaz.")
        istenen = secim.pop("hesap", 0)
        if istenen:
            yerine = Counter(islice(cycle(["Tip5d", "Tip2b", "Tip6e", "Tip3i"]), istenen))
            uyari.append(f"istenen {istenen} hesap sorusunun yerine hesapsız benzerleri konur")
        for eski, yeni in HESAPSIZ.items():
            if eski in secim:
                adet = secim.pop(eski)
                if adet:
                    secim[yeni] = secim.get(yeni, 0) + adet
                    uyari.append(f"{eski} yerine hesapsız benzeri {yeni} konur")
    istek = {k: v for k, v in secim.items() if k in KOVA or k in BICIM_AD or k.startswith("Tip")}
    hepsi = dict(secim)
    # 1) set ve setin uyaranı: otantik (3a/4a: metin, deney) ile veri (3b/4b: tablo, grafik) sırayla
    istenen_set = secim.pop("set", None)
    set_boy = set_bol(tur, n, istenen_set)
    if istenen_set is None and tur != "beceri":           # öğretmen set istemediyse set, seçtiği sayılara yer bırakır
        olagan_set = len(set_boy)
        yer_ = n - max(sum(v for k, v in secim.items() if k.startswith("Tip")), secim.get("sinif1", 0) + secim.get("sinif2", 0))
        while set_boy and (sum(set_boy) > yer_ or len(set_boy) > min(secim.get("Z", n), secim.get("K", n) if (zorluk or T["zorluk"])[0] else n)):
            set_boy.pop()
        set_boy = set_boy[:max(0, len(set_boy) - set_eksi)]
        if len(set_boy) < olagan_set:
            notlar.append(f"Seçilen sayılara yer açmak için set {'azaltıldı' if set_boy else 'konmadı'}.")
    set_q = sum(set_boy)
    acik_yer = n - sum(secim[k] for k in KOVA if k in secim)      # seçilmeyen uyaranlara kalan soru
    set_kova, dolu = [], Counter()
    for i, b in enumerate(set_boy):
        t = i + ofset
        ilk = ["metin", "metin", "deney"][(t // 2) % 3] if t % 2 == 0 else ["tablo", "grafik"][(t // 2) % 2]
        yer_ = lambda k: secim[k] - dolu[k] if k in secim else acik_yer - sum(v for x, v in dolu.items() if x not in secim)
        kv = next((k for k in [ilk, "metin", "tablo", "grafik", "deney", "gorsel"] if yer_(k) >= b), ilk)
        set_kova.append(kv)
        dolu[kv] += b
    # 2) uyaran kovaları: öğretmenin sayısı aynen, kalanı oranla
    hedef = [n * w / 100 for w in T["uyaran"]]
    if borc is not None:
        hedef = [h + b for h, b in zip(hedef, borc)]
    hedef = [max(0.0, h - dolu[kv]) for h, kv in zip(hedef, KOVA)]
    tekil = n - set_q
    sabit = {kv: max(0, secim.pop(kv) - dolu[kv]) for kv in KOVA if kv in secim}
    kalan = tekil - sum(sabit.values())
    serbest = [0 if KOVA[i] in sabit else h for i, h in enumerate(hedef)]
    if kalan > 0 and not sum(serbest):
        serbest = [0 if KOVA[i] in sabit else w for i, w in enumerate(T["uyaran"])]
    kova_say = hamilton(kalan, serbest)
    tavan = int(math.floor(n * 0.25))  # A6: bağlamsız ≤ %25
    while "yok" not in sabit and kova_say[0] > tavan:
        adaylar = [j for j in range(1, 6) if KOVA[j] not in sabit]
        if not adaylar:
            break
        j = max(adaylar, key=lambda j: (serbest[j] - kova_say[j], -j))
        kova_say[0] -= 1
        kova_say[j] += 1
    for kv, v in sabit.items():
        kova_say[KOVA.index(kv)] = v
    if n >= 8:                                            # A6: en az bir grafik/tablo ve bir görsel/deney (set sahnesi sayılır)
        for cift, var in ((("tablo", "grafik"), dolu["tablo"] + dolu["grafik"]), (("gorsel", "deney"), set_q)):
            uygun = [kv for kv in cift if kv not in sabit]
            if uygun and not var and not sum(kova_say[KOVA.index(kv)] for kv in cift):
                veren = [j for j in range(6) if KOVA[j] not in sabit and KOVA[j] not in cift and kova_say[j] > 0]
                if veren:
                    kova_say[max(veren, key=lambda j: kova_say[j])] -= 1
                    kova_say[KOVA.index(uygun[0])] += 1
    fark = sum(kova_say) - tekil
    if fark:
        uyari.append(f"uyaran seçimi set sorularıyla birlikte {abs(fark)} soru {'fazla' if fark > 0 else 'eksik'}; tekil sorularda düzeltildi")
        while sum(kova_say) > tekil:
            kova_say[max(range(6), key=lambda j: kova_say[j])] -= 1
        while sum(kova_say) < tekil:
            kova_say[max(range(6), key=lambda j: T["uyaran"][j] - 100 * kova_say[j] / n)] += 1
    if borc is not None:
        for i, kv in enumerate(KOVA):
            borc[i] += n * T["uyaran"][i] / 100 - kova_say[i] - dolu[kv]
    # 3) soru iskeleti
    sorular = []
    for si, (b, kv) in enumerate(zip(set_boy, set_kova)):
        for _ in range(b):
            sorular.append(dict(set=si + 1, kova=kv, sinif=T["set_sinif"] + ("a" if kv in ("metin", "deney") else "b"), bicim="tek"))
    for kv, c in zip(KOVA, kova_say):
        for _ in range(c):
            sorular.append(dict(set=0, kova=kv, sinif=T["tekil_sinif"], bicim="tek"))

    # Sınıf: birleştirici pay (bölüm/tema ≥%50, sarmal %30, üst düzey hepsi)
    if T["birlestirici"] and T["tekil_sinif"] == "Sınıf2":
        set_birl = sum(1 for b in set_boy if b >= 3)      # Sınıf4 setinde üç soru ve üstünde en az biri birleştirici
        gerek = max(0, math.ceil(n * T["birlestirici"]) - set_birl)
        for s in sorular:
            if not s["set"]:
                s["sinif"] = "Sınıf2" if gerek > 0 else "Sınıf1"
                gerek -= 1
    if tur == "sarmal":
        s2 = yuvarla(n * T["birlestirici"])
        for s in [s for s in sorular if not s["set"]]:
            s["sinif"] = "Sınıf2" if s2 > 0 else "Sınıf1"
            s2 -= 1
    for k in ["sinif1", "sinif2"]:
        if k in secim:
            hedef_s = "Sınıf" + k[-1]
            say = secim.pop(k)
            tek = [s for s in sorular if not s["set"]]
            for i, s in enumerate(tek):
                s["sinif"] = hedef_s if i < say else ("Sınıf2" if hedef_s == "Sınıf1" else "Sınıf1")
    for k in ["sinif3", "sinif4"]:
        secim.pop(k, None)  # set sınıfı türden gelir; set sayısını 'set' ile ver

    # 4) kök biçimi
    oran = {"hesap": T["hesap"] if hesap_uygun else 0, "onculu": T["onculu"], "olumsuz": T["olumsuz"]}
    bicim_hedef = {b: yuvarla(n * o) for b, o in oran.items()}
    bicim_hedef["olumsuz"] = math.floor(n * oran["olumsuz"] + 1e-9)                                  # kitapta ≤ %15
    if hesap_uygun and n >= 5:
        bicim_hedef["hesap"] = max(bicim_hedef["hesap"], math.ceil(n * 0.15))                        # A8
    if bborc is not None:
        for b in bicim_hedef:
            ham = n * oran[b] + bborc.get(b, 0.0)
            yeni = max(0, yuvarla(ham))
            if b == "onculu": yeni = min(yeni, int(math.floor(n * 0.4)))
            if b == "hesap" and hesap_uygun: yeni = max(yeni, math.ceil(n * 0.15))                  # A8 her testte
            if b == "olumsuz": yeni = max(0, min(math.floor(ham + 1e-9), math.floor(n * 0.25)))      # kitapta ≤ %15
            bborc[b] = ham - yeni
            bicim_hedef[b] = yeni
    for b in bicim_hedef:
        if b in secim:
            bicim_hedef[b] = secim.pop(b)
    for b in ["hesap", "onculu", "olumsuz"]:
        kalan = bicim_hedef[b]
        tur_kova = BICIM_TERCIH[b]
        # Önce kovalara dengeli dağıt: her turda tercih sırasıyla birer soru
        while kalan > 0:
            yerlesti = False
            for kv in tur_kova:
                if kalan == 0:
                    break
                if not TIP[kv][b]:
                    continue
                aday = [s for s in sorular if s["kova"] == kv and s["bicim"] == "tek"]
                # set içinde: set başına en çok 1 öncüllü, 1 olumsuz, 1 hesap
                aday = [s for s in aday if not s["set"] or not any(
                    t["set"] == s["set"] and t["bicim"] == b for t in sorular)]
                if b == "olumsuz" and sum(t["bicim"] == b for t in sorular if not t["set"]) >= math.ceil(tekil / 2):
                    aday = [s for s in aday if s["set"]]          # tekillerde olumsuzlar art arda gelmesin
                if aday:
                    aday[0]["bicim"] = b
                    kalan -= 1
                    yerlesti = True
            if not yerlesti:      # otomatik hedefte kalan soru tek seçenekli olur; öğretmenin sayısı aşağıda tamamlanır
                break

    # 5) Tip ata (kova × biçim, döndürerek; set içi farklı Tip)
    don = Counter()
    for kv in KOVA:
        for b in ["onculu", "olumsuz", "hesap", "tek"]:
            don[(kv, b, 0)] = ofset
    for s in sorular:
        secenek = TIP[s["kova"]][s["bicim"]] or TIP[s["kova"]]["tek"]
        if s["set"] and s["kova"] == "metin" and s["bicim"] == "tek":
            secenek = ["Tip3k", "Tip3c", "Tip3j", "Tip3d"] if tur == "ust_duzey" else ["Tip3c", "Tip3j", "Tip3b", "Tip3k"]
        elif tur == "ust_duzey" and s["kova"] == "metin" and s["bicim"] == "tek":
            secenek = ["Tip3k", "Tip3c", "Tip3d"]
        anahtar = (s["kova"], s["bicim"], s["set"])
        s["tip"] = secenek[don[anahtar] % len(secenek)]
        don[anahtar] += 1
    for k in [k for k in secim if k.startswith("Tip")]:
        secim.pop(k)
    if istek or yerine:
        onar(sorular, istek, yerine, n, hesap_uygun)
    # A5 onarımı: hiçbir Tip %40'ı geçmesin
    for _ in range(0 if istek else n):
        c = Counter(s["tip"] for s in sorular)
        tip, adet = c.most_common(1)[0]
        if adet <= 0.4 * n or n < 8:
            break
        for s in sorular:
            if s["tip"] == tip and not s["set"]:
                alt = [x for x in TIP[s["kova"]][s["bicim"]] + TIP[s["kova"]]["tek"] if x != tip]
                if alt:
                    s["tip"] = alt[0]
                    if alt[0] in TIP[s["kova"]]["tek"]:
                        s["bicim"] = "tek"
                    break
        else:
            break

    # 6) zorluk: önce testin toplamı, sonra setler (kolayla başlar, zorla biter), kalanı tekillere
    zk = zorluk or T["zorluk"]
    ver = {k: secim.pop(k) for k in "KOZ" if k in secim}
    if ver:
        bos = [k for k in "KOZ" if k not in ver]
        dag = dict(zip(bos, hamilton(n - sum(ver.values()), [zk["KOZ".index(k)] for k in bos]))) if bos else {}
        zs = [ver.get(k, dag.get(k, 0)) for k in "KOZ"]
        zs[1] += n - sum(zs)
    else:
        zh = [n * z for z in zk]
        if bborc is not None:
            zh = [max(0.0, h + bborc.get("z" + str(i), 0.0)) for i, h in enumerate(zh)]
        zs = hamilton(n, zh)
        if any(abs(z - n * o) > 1 + 1e-9 for z, o in zip(zs, zk)):      # kitap dengesi testi A7'nin dışına itmesin
            zs = hamilton(n, list(zk))
    agirlik = {"onculu": 0, "tek": 1, "olumsuz": 2, "hesap": 3}
    setler = [sorted([s for s in sorular if s["set"] == i + 1], key=lambda s: agirlik[s["bicim"]]) for i in range(len(set_boy))]
    kalan_z = Counter(dict(zip("KOZ", zs)))
    for st in setler:
        # testin toplamına en yakın kalan desen seçilir
        desen = min(desenler(len(st), zs[0] > 0, bool(ver)), key=lambda d: sum(max(0, d.count(k) - kalan_z[k]) for k in "KOZ"))
        for s, z in zip(st, desen):
            s["zorluk"] = z
            kalan_z[z] -= 1
    tek = [s for s in sorular if not s["set"]]
    while min(kalan_z.values(), default=0) < 0:           # setlerin fazlası en bol düzeyden düşülür
        eksi = min("KOZ", key=lambda k: kalan_z[k])
        arti = max("KOZ", key=lambda k: kalan_z[k])
        kalan_z[eksi] += 1
        kalan_z[arti] -= 1
    tek_z = [k for k in "KOZ" for _ in range(kalan_z[k])]
    if bborc is not None:
        c = Counter(tek_z) + Counter(s["zorluk"] for st in setler for s in st)
        for i, k in enumerate("KOZ"):
            bborc["z" + str(i)] = bborc.get("z" + str(i), 0.0) + n * zk[i] - c[k]

    # 7) sıra: tekillerin uyaranları karışır; setler türün yerine girer
    gruplar = {kv: [s for s in tek if s["kova"] == kv] for kv in KOVA}
    serp = []
    while any(gruplar.values()):
        for kv in sorted(gruplar, key=lambda k: -len(gruplar[k])):
            if gruplar[kv]:
                serp.append(gruplar[kv].pop(0))
    duz = [s for st in setler for s in st]
    if T["set_yer"] == "bas":
        sira = duz + serp
    else:
        # Sayfa ya beş tekildir ya üç tekil + sağ sütunda ikili set: ikili set 4–5, 9–10, 14–15… olur; dörtlü ve uzun set yeni sayfadan başlar.
        orta = T["set_yer"] == "orta" and tek_z[-1:] == ["Z"]
        sira, kuyruk, sayfa = [], list(serp), 0
        for si, st in enumerate(setler):
            sayfa = max(sayfa + 1, yuvarla((si + 1) * n / 5 / (len(setler) + (1 if orta else 0))))
            once = (5 * sayfa if len(st) > 2 else 5 * sayfa - 2) - len(sira)
            if si == len(setler) - 1 and not orta:
                once = len(kuyruk)
            sira += kuyruk[:max(0, once)]
            kuyruk = kuyruk[max(0, once):]
            sira += st
        sira += kuyruk
    yer = [i for i, s in enumerate(sira) if not s["set"]]
    for i, z in zip(yer, tek_z):
        sira[i]["zorluk"] = z

    def ceza(d):
        c = 0
        for i, s in enumerate(d):
            ol = s["bicim"] == "olumsuz"
            c += 100 * (ol and i == 0)                                                   # A3
            c += 100 * (ol and i > 0 and d[i - 1]["bicim"] == "olumsuz")
            c += 50 * (i > 1 and s["tip"] == d[i - 1]["tip"] == d[i - 2]["tip"])         # A2
            c += 20 * (s["tip"] in AGIR and zor[i] == "K")
            c += 1 * (i > 0 and not s["set"] and s["kova"] == d[i - 1]["kova"])
        return c
    zor = [s["zorluk"] for s in sira]                     # zorluk yere bağlıdır; tekiller yer değiştirince yerinde kalır
    en = ceza(sira)
    for _ in range(6):
        once = en
        for a in range(len(yer)):
            for b in range(a + 1, len(yer)):
                if not en:
                    break
                i, j = yer[a], yer[b]
                sira[i], sira[j] = sira[j], sira[i]
                yeni = ceza(sira)
                if yeni < en:
                    en = yeni
                else:
                    sira[i], sira[j] = sira[j], sira[i]
        if en == once:
            break
    ol = [i for i, s in enumerate(sira) if s["bicim"] == "olumsuz"]
    if 0 in ol or any(j - i == 1 for i, j in zip(ol, ol[1:])):      # çok olumsuz istendiyse: birer atlayarak; set soruları set içinde yer değiştirir
        grup = [s["set"] for s in sira]
        olan = olumsuz_yeri(grup, Counter(grup[i] for i in ol))
        for g in set(grup) if olan is not None else ():
            p_ = [i for i, x in enumerate(grup) if x == g]
            evet, hayir = [[sira[i] for i in p_ if (sira[i]["bicim"] == "olumsuz") == x] for x in (True, False)]
            for i in p_:
                sira[i] = (evet if i in olan else hayir).pop(0)
    for i, s in enumerate(sira):
        s["zorluk"], s["no"] = zor[i], i + 1
    return dict(tur=T["ad"], n=n, mod=mod, set_boy=set_boy, sorular=sira, uyari=uyari, notlar=notlar, hesap=hesap_uygun, istek=hepsi)


def onar(S, istek, yerine, n, hesap_uygun):
    """Öğretmenin uyaran, biçim ve Tip sayıları tutana dek soruları değiştirir: önce tek tek, olmazsa ikişer ikişer."""
    ilk = {k: say(S, k) for k in (*KOVA, *BICIM_AD)}

    def bedel():                                          # (öğretmenin sayısından sapma, dağılım kurallarından sapma)
        t = Counter(s["tip"] for s in S)
        c = {k: say(S, k) for k in ilk}
        sert = sum(abs(say(S, k) - v) for k, v in istek.items())
        yum = sum(abs(c[k] - v) for k, v in ilk.items() if k not in istek) + 3 * sum(max(0, v - t[k]) for k, v in yerine.items())
        yum += 8 * (max(0, c["onculu"] - 0.4 * n) + max(0, c["olumsuz"] - 0.25 * n) + max(0, c["yok"] - 0.25 * n))
        yum += sum(0.5 * max(0, v - 2) for v in t.values())
        if n >= 8:
            yum += 8 * (max(0, max(t.values()) - 0.4 * n) + max(0, 4 - len(t)) + (not c["grafik"] + c["tablo"]) + (not c["gorsel"] + c["deney"] and not any(s["set"] for s in S)))
        if hesap_uygun:
            yum += 8 * max(0, 0.15 * n - c["hesap"])
        tek = [s["bicim"] == "olumsuz" for s in S if not s["set"]]
        yum += 8 * max(0, sum(tek) - math.ceil(len(tek) / 2))            # olumsuzlar art arda gelmesin
        for i in {s["set"] for s in S if s["set"]}:       # sette en çok bir öncüllü, bir olumsuz, bir hesap; Tip'ler ayrı
            q = [s for s in S if s["set"] == i]
            yum += sum(6 * max(0, sum(s["bicim"] == b for s in q) - 1) ** 2 for b in BICIM_AD) + 3 * (len(q) - len({s["tip"] for s in q})) + (len({s["kova"] for s in q}) - 1)
        return sert, round(yum, 6)

    hal = lambda s: (s["kova"], s["bicim"], s["tip"])
    etki = lambda y: tuple(int(uyar(y, k)) for k in istek)

    def koy(s, y):
        s["kova"], s["bicim"], s["tip"] = y

    def hamleler():
        gorulen = set()
        for s in S:
            if (s["set"], hal(s)) not in gorulen:         # eş sorulardan birini denemek yeter
                gorulen.add((s["set"], hal(s)))
                for y in secenek:
                    if y != hal(s) and not (s["set"] and y[0] == "yok"):      # set sorusu bağlamsız olmaz
                        yield s, y

    olagan = [(kv, b, t) for kv in KOVA for b, l in TIP[kv].items() for t in l]
    for secenek in (olagan, olagan + EK):
        secenek = [y for y in secenek if hesap_uygun or (y[1] != "hesap" and y[2] not in HESAPSIZ)]
        en = bedel()
        while True:
            iyi = None
            for s, y in hamleler():
                once = hal(s)
                koy(s, y)
                b = bedel()
                koy(s, once)
                if b < (iyi[0] if iyi else en):
                    iyi = (b, s, y)
            if iyi:
                en = iyi[0]
                koy(*iyi[1:])
                continue
            if not en[0]:
                return
            # ikili değişim: biri bir sayıyı düzeltir, öteki onun bozduğunu
            fark = [v - say(S, k) for k, v in istek.items()]
            adim = {}
            for s in S:
                a_ = etki(hal(s))
                for y in secenek:
                    e = tuple(b - a for a, b in zip(a_, etki(y)))
                    if any(e) and not (s["set"] and y[0] == "yok"):
                        adim.setdefault(e, {}).setdefault(id(s), (s, y))
            aday = []
            for e1 in adim:
                for e2 in adim:
                    yeni = sum(abs(f - x - z) for f, x, z in zip(fark, e1, e2))
                    if yeni < en[0]:
                        cift = next(((u, w) for u in adim[e1].values() for w in adim[e2].values() if u[0] is not w[0]), None)
                        if cift:
                            aday.append((yeni, len(aday), cift))
            if not aday:
                break
            koy(*min(aday)[2][0])
            koy(*min(aday)[2][1])
            en = bedel()


def tutmayan(p, istek):
    """Öğretmenin verdiği sayılardan plana yansımayanlar ve olumsuz soru sırası."""
    S, L = p["sorular"], []
    ad = {**KOVA_AD, **BICIM_AD, "K": "kolay", "O": "orta", "Z": "zor", "sinif1": "Sınıf1", "sinif2": "Sınıf2"}
    for k, v in istek.items():
        var = sum(p["set_boy"]) if k == "set" else say(S, k)
        if var != (sum(v) if isinstance(v, list) else v):
            L.append(f"{ad.get(k, k)}: {sum(v) if isinstance(v, list) else v} istendi, {var} yerleşti")
    ol = [s["bicim"] == "olumsuz" for s in S]
    if istek and (ol[0] or any(x and y for x, y in zip(ol, ol[1:]))):
        L.append("olumsuz sorular art arda ya da ilk sırada kalıyor")
    return L


def ozet(p):
    S = p["sorular"]
    n = p["n"]
    c_k = Counter(s["kova"] for s in S)
    c_b = Counter(s["bicim"] for s in S)
    c_s = Counter(s["sinif"] for s in S)
    c_t = Counter(s["tip"] for s in S)
    c_z = Counter(s["zorluk"] for s in S)
    pct = lambda x: f"{x}/{n} (%{round(100 * x / n)})"
    L = [f"## {p['tur']} · {n} soru"]
    if p["set_boy"]:
        L.append(f"Set (bağlam): {len(p['set_boy'])} set → {' + '.join(map(str, p['set_boy']))} = {sum(p['set_boy'])} soru")
    else:
        L.append("Set (bağlam): yok")
    L.append("Soru Sınıfı : " + " · ".join(f"{k} {v}" for k, v in sorted(c_s.items())))
    L.append("Uyaran      : " + " · ".join(f"{KOVA_AD[k]} {c_k[k]}" for k in KOVA if c_k[k]))
    L.append(f"Kök biçimi  : öncüllü {pct(c_b['onculu'])} · olumsuz {pct(c_b['olumsuz'])} · hesap {pct(c_b['hesap'])} · tek seçenek {c_b['tek']}")
    L.append("Tip         : " + " · ".join(f"{k} {v}" for k, v in sorted(c_t.items(), key=lambda kv: (-kv[1], kv[0]))))
    L.append(f"Zorluk      : K {c_z['K']} · O {c_z['O']} · Z {c_z['Z']}")
    # sınır kontrolleri (plan düzeyi)
    chk = []
    chk.append(("A4 öncüllü ≤%40", c_b["onculu"] <= 0.4 * n))
    chk.append(("A3 olumsuz ≤%25", c_b["olumsuz"] <= 0.25 * n))
    if n >= 8:
        chk.append(("A5 ≥4 Tip, hiçbiri >%40", len(c_t) >= 4 and max(c_t.values()) <= 0.4 * n))
        chk.append(("A6 grafik/tablo ≥1, görsel/deney ≥1 (set sahnesi sayılır), bağlamsız ≤%25",
                    c_k["grafik"] + c_k["tablo"] >= 1 and c_k["gorsel"] + c_k["deney"] + len(p["set_boy"]) >= 1 and c_k["yok"] <= 0.25 * n))
    if p.get("hesap", True):                             # --hesap yok: A8 uygulanmaz
        chk.append(("A8 hesap ≥%15", c_b["hesap"] >= 0.15 * n))
    if p["tur"].startswith("TTür5"):
        ust = sum(1 for s in S if s["tip"] == "Tip3k" or s["tip"].startswith("Tip6") or s["sinif"].startswith("Sınıf4"))
        chk.append((f"TTür5 karar/deney/çoklu uyaran ≥%50 ({ust}/{n})", ust >= 0.5 * n))
    kotu = "⚠ (öğretmen tercihi) " if p.get("mod") == "ogretmen" else "✗ "
    L.append(("Mod: öğretmen seçimli (verilmeyenler otomatik)" if p.get("mod") == "ogretmen" else "Mod: otomatik"))
    L.append("Plan denetimi: " + " · ".join(("✓ " if ok else kotu) + ad for ad, ok in chk))
    L += ["⚠ " + u for u in p["uyari"]] + ["Not: " + u for u in p.get("notlar", [])]
    L.append("")
    L.append("| No | Sınıf | Set | Uyaran | Biçim | Tip | Zorluk |")
    L.append("|---|---|---|---|---|---|---|")
    for s in S:
        L.append(f"| {s['no']} | {s['sinif']} | {s['set'] or '—'} | {KOVA_AD[s['kova']]} | {s['bicim']} | {s['tip']} | {s['zorluk']} |")
    return "\n".join(L)


def secim_dagit(secim, boylar, tur):
    """Öğretmen seçimini testlere orantılı dağıt; set soruları ikişer (üst düzeyde dörder) dağılır."""
    P = [dict() for _ in boylar]
    for k, v in secim.items():
        if k == "set":
            if isinstance(v, list):
                for i, x in enumerate(v):
                    P[i % len(P)].setdefault("set", []).append(x)
                for p in P:
                    p.setdefault("set", 0)
            else:
                birim = 4 if tur in ("beceri", "ust_duzey") and v % 4 == 0 else 2
                for p, x in zip(P, hamilton(v // birim, boylar)):
                    p["set"] = x * birim
        else:
            for p, x in zip(P, hamilton(v, boylar)):
                p[k] = x
    return P


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tur", choices=list(TUR), default="ogrenme", type=lambda s: {"beceri_baglam": "beceri", "konu": "ogrenme"}.get(s, s))
    ap.add_argument("--n", type=int, help="soru sayısı; yazılmazsa " + ", ".join(f"{k} {v}" for k, v in VARSAYILAN.items()))
    ap.add_argument("--hesap", choices=["var", "yok"], default="var")
    ap.add_argument("--oc", default="", help="ÖÇ kodu/kodları; hesap izni programdan okunur")
    ap.add_argument("--zorluk", default="", help="K/O/Z yüzdesi, ör. 40/45/15 (TK5)")
    ap.add_argument("--secim", default="")
    ap.add_argument("--bolme", choices=["var", "yok"], default="var")
    ap.add_argument("--sorma", action="store_true")
    ap.add_argument("--json")
    ap.add_argument("--ozet", action="store_true", help="büyük N'de soru tablosunu gösterme")
    a = ap.parse_args()
    T = TUR[a.tur]
    a.n = a.n or VARSAYILAN[a.tur]
    secim, anlasilmadi = secim_oku(a.secim)

    def sor(sorular):
        for s in sorular:
            print("? " + s)
        sys.exit(2)
    if anlasilmadi:
        sor([f"Seçim anlaşılmadı: {', '.join(anlasilmadi)}. (Seçilebilenler: set, sinif1, sinif2, {', '.join(KOVA)}, onculu, olumsuz, hesap, K, O, Z, TipXy)"])
    zorluk = tuple(float(x) / 100 for x in a.zorluk.replace(",", ".").split("/")) if a.zorluk else None
    hesap = a.hesap == "var"
    d, kod = "istenir" if hesap else "yok", []
    if a.oc:
        from test_denetle import durum, hesap_izni, kodlar
        izin, kod = hesap_izni(), kodlar(a.oc)
        yok = [k for k in kod if k not in izin] if len(izin) > 50 else []
        if yok or not re.search(r"\d+\.\d+\.\d+", a.oc):
            sor([f"Öğrenme çıktısı bulunamadı: {', '.join(yok) or a.oc}. Hangi çıktı olsun?"])
        d = durum(a.oc, izin)
        hesap = hesap and d in ("istenir", "sınırlı")
        print(f"Hesap ({', '.join(kod) or a.oc}): {d}\n")
    soru = sorulacak(a.tur, a.n, secim)
    if not hesap and any(secim.get(k) for k in ("hesap", *HESAPSIZ)):
        soru.append(f"Program bu öğrenme çıktısında hesabı {'yasaklıyor' if d == 'yasak' else 'istemiyor'}. Yerine aynı konunun hesapsız sorularını yazayım mı?")
    if soru and not a.sorma:
        sor(soru)
    esik = 8 if a.tur == "beceri" else max(24, 2 * max(T["aralik"]))  # bu sayıya kadar tek test (A kuralları oransal)
    if a.n > esik and a.bolme == "var":
        boylar = bol(a.tur, a.n)
        planlar = []
        borc = [0.0] * 6
        bborc = {}
        for i, (b, sec_i) in enumerate(zip(boylar, secim_dagit(secim, boylar, a.tur))):
            sira = sum(len(p["set_boy"]) for p in planlar) if a.tur == "beceri" else i   # set uyaranları dönsün
            # bir ÖÇ'nün ilk testi kolay, son testi zor ağırlıklı (TK5)
            tk5 = ((0.40, 0.45, 0.15) if i == 0 else (0.20, 0.45, 0.35) if i == len(boylar) - 1 else None) if a.tur == "ogrenme" and len(kod) < 2 and not any(k in secim for k in "KOZ") else None
            planlar.append(uygun_plan(a.tur, b, hesap, sec_i, ofset=sira, borc=borc, bborc=bborc, zorluk=zorluk or tk5))
            if tk5 and not zorluk:
                planlar[-1]["notlar"].append(f"Öğrenme çıktısının {'ilk' if i == 0 else 'son'} testi: denetimde --zorluk {'40/45/15' if i == 0 else '20/45/35'}")
        print(f"# {T['ad']} · toplam {a.n} soru → {len(boylar)} test ({' + '.join(map(str, boylar))})\n")
        hepsi = [s for p in planlar for s in p["sorular"]]
        top = dict(tur=T["ad"] + " — KİTAP/FASİKÜL TOPLAMI", n=a.n, mod="ogretmen" if secim else "otomatik",
                   set_boy=[b for p in planlar for b in p["set_boy"]], sorular=hepsi,
                   uyari=sorted(set(u for p in planlar for u in p["uyari"])), hesap=hesap)
        kalan = tutmayan(top, {k: v for k, v in secim.items() if hesap or k not in ("hesap", *HESAPSIZ, *HESAPSIZ.values())})
        if kalan and not a.sorma:
            sor([f"Bu seçim birlikte sağlanamıyor ({'; '.join(kalan)}). Hangisi değişsin?"])
        top["uyari"] += kalan
        print("\n".join(l for l in ozet(top).split("\n") if not l.startswith("|")))
        c_t = Counter(s["tip"] for s in hepsi)
        c_o = sum(s["bicim"] == "olumsuz" for s in hepsi)
        print(f"TK3 kitap geneli: hiçbir Tip >%30 → {'✓' if max(c_t.values()) <= 0.30 * a.n else '✗'} (en sık %{round(100 * max(c_t.values()) / a.n)}) · "
              f"olumsuz ≤%15 → {'✓' if c_o <= 0.15 * a.n + 1e-9 else '⚠'} ({c_o}/{a.n})\n")
        for i, p in enumerate(planlar):
            txt = ozet(dict(p, tur=f"Test {i + 1}"))
            print("\n".join(l for l in txt.split("\n") if not (a.ozet and l.startswith("|"))))
            print()
        out = dict(testler=planlar)
    else:
        p = uygun_plan(a.tur, a.n, hesap, secim, zorluk=zorluk)
        kalan = tutmayan(p, p["istek"])
        if kalan and not a.sorma:
            sor([f"Bu seçim birlikte sağlanamıyor ({'; '.join(kalan)}). Hangisi değişsin?"])
        p["uyari"] += kalan
        if a.n > esik:
            p["uyari"].append(f"{a.n} soru tek blok istendi (bölme eşiği {esik}); A kuralları oransal uygulandı")
        print(ozet(p))
        out = p
    if a.json:
        json.dump(out, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
