#!/usr/bin/env python3
"""Test / deneme yapı denetimi (Test_Yapisi_Standardi A1–A8, set kuralları, Deneme D5–D6).

Girdi: soru listesi JSON dosyası. Her soru:
  {"no":1, "cevap":"B", "tip":"Tip3b", "olumsuz":false, "onculu":true,
   "zorluk":"K|O|Z", "hesap":false, "uyaran":"grafik|tablo|gorsel|deney|metin|yok", "oc":"KİM.9.1.6",
   "ek_uyaran":"tablo",     (set sorusunun setin dışında kendi verisi varsa)
   "banka":"B-9.1.6-02"}    (bağlam bankadan alındıysa; sette "baglamlar"."<ad>"."banka" ya da aynı "set" numarası)
Kullanım:
  python3 test_denetle.py sorular.json [--secenek 5] [--mod test|konu|deneme|gis|kitap] [--zorluk 40/45/15] [--ogretmen]
  python3 test_denetle.py --mod kitap denemeler/*.json [--oc 10.1.1-11]
  --mod deneme : D6 deneme harf kuralı (aynı harf en çok N÷seçenek, en az 2; 20 ve üstünde 1 fazlası) ve D5 ÖÇ tekrarı
  --mod konu   : konu denemesi; ÖÇ tekrarında sınır yok (aynı ÖÇ'nün farklı süreç bileşenleri sorulur)
  --mod gis    : deneme + A8 hesap oranı yalnız uyarı (GİS ve YKS uyarlamalı deneme; kitap genelinde denetlenir, D13)
  --mod kitap  : bütün dosyalar birlikte (TK1, TK3, TK4, TK6, D9, D13); --oc kapsamı verilirse hiç sorulmayan ÖÇ aranır
  --zorluk     : A7 hedefi, K/O/Z yüzdesi. Bir ÖÇ'nün ilk testi 40/45/15, son testi 20/45/35 (TK5); TTür5'te ve başlığında
                 "Konu Tarama" yazan DTür1'de kendiliğinden 0/40/60
  --ogretmen   : dağılımı öğretmen seçti; Tip serisi, A3 oranı ve A4–A8 ihlali ✗ değil "⚠ öğretmen tercihi" yazılır
Açık uçlu yazılıda (seçenek ve cevap harfi yoksa) yalnız puanlar denetlenir.
Çıkış kodu: 0 = ihlal yok, 1 = en az bir ihlal.
"""
import argparse, glob, json, math, os, re, sys
from collections import Counter

# Programın hesabı yasakladığı ve istediği ÖÇ'ler. Önce Kimya_Ogrenme_Ciktilari.md'deki "Hesap:" satırları okunur;
# dosya bulunamazsa bu liste kullanılır (Mufredat_ve_MEB_Mantigi.md §1).
HESAP = {"KİM." + k: d for d, l in {
    "yasak": "10.1.4 10.1.9 10.1.10 12.1.7",
    "istenir": "10.1.5 10.1.6 11.1.3 11.1.4 11.1.6 11.1.8 11.2.3 11.2.4 11.2.13 12.1.4",
    "sınırlı": "10.1.7 10.2.7 11.2.6 11.2.9 11.2.10 11.2.11 12.1.8",
}.items() for k in l.split()}


def hesap_izni():
    """{'KİM.10.1.9': 'yasak', ...}; durumlar: istenir · sınırlı · yok · yasak."""
    burasi = os.path.dirname(os.path.abspath(__file__))
    for klasor in ("../references", ".."):
        yol = os.path.join(burasi, klasor, "Kimya_Ogrenme_Ciktilari.md")
        if not os.path.exists(yol):
            continue
        d, kod = {}, None
        for satir in open(yol, encoding="utf-8"):
            m = re.match(r"\*\*(KİM\.[\d.]+\d)\*\*", satir)
            if m:
                kod = m.group(1)
            m = re.search(r"Hesap:\W*(istenir|sınırlı|yok|yasak)", satir)
            if m and kod:
                d[kod] = m.group(1)
        if d:
            return d
    return HESAP


DERS = set("fiz fizik biy biyo biyoloji mat matematik geo geometri fen tar tarih cog cografya edb edebiyat tde ing ingilizce fel felsefe din dkab".split())


def kodlar(oc):
    """Kimya ÖÇ kodları: 'KİM.10.1.9', 'KIM.10.1.9', 'kim 10.1.9', '10.1.9', '10.1.8-11' → ['KİM.10.1.9', …]. Başka dersin kodu sayılmaz."""
    s, o = ", ".join(map(str, oc)) if isinstance(oc, list) else str(oc or ""), []
    for on, ayrac, kok, a, b in re.findall(r"(?:([^\W\d_]+)([\s.]{0,2}))?(?<!\d)(?<!\d\.)(\d{1,2}\.\d{1,2}\.)(\d{1,2})(?!\.?\d)(?:\s*[-–]\s*(?:K[İI]M\.)?(?:\3)?(\d{1,2})(?!\.?\d))?", s):
        ders = on.translate(str.maketrans("İIıÇçĞğÖöŞşÜü", "iiiccggoossuu")).lower()
        if ders in ("kim", "kimya") or not (ders in DERS or "." in ayrac and on.isupper() and len(on) > 2):      # Fizik 10.1.4, TAR.9.1.2: başka ders
            o += [f"KİM.{kok}{i}" for i in range(int(a), max(int(a), int(b or a)) + 1)]
    return o


def durum(oc, izin):
    """Sorunun ÖÇ'sünde hesap: birden çok ÖÇ varsa en geniş izin geçerlidir. Kimya dışı derste hep 'istenir'."""
    k_ = kodlar(oc)
    if not k_:
        return "istenir"
    return next(d for d in ("istenir", "sınırlı", "yok", "yasak") if d in [izin.get(k, "yok") for k in k_])


def puan_say(m):
    """(puan, hata): alt maddelerin ya da parçaların puanları toplanır; ana puanla uyuşmazsa hata."""
    alt = [puan_say(k) for k in (m.get("alt") or []) + (m.get("parca") or [])]
    top, hata, ana = sum(p for p, _ in alt), any(h for _, h in alt), m.get("puan") or 0
    return ana or top, hata or bool(ana and top and ana != top)


def max_seri(x):
    m = cur = 0
    prev = object()
    for v in x:
        cur = cur + 1 if v == prev else 1
        prev = v
        m = max(m, cur)
    return m


def duz(s):
    """Tip ya da uyaran liste yazılmışsa ilki alınır; kalan uyaranlar ek_uyaran olur."""
    for k in ("tip", "uyaran"):
        if isinstance(s.get(k), list):
            s = dict({"ek_uyaran": s[k][1:]} if k == "uyaran" else {}, **dict(s, **{k: str((s[k] or [""])[0])}))
    return s


def oku(yol):
    """(sorular, bağlamlar, tür, başlık)"""
    d = json.load(open(yol, encoding="utf-8"))
    d = d if isinstance(d, dict) else {"sorular": d}
    return [duz(s) for s in d.get("sorular") or [] if isinstance(s, dict)], d.get("baglamlar") or {}, str(d.get("tur") or "").split(" ")[0], str(d.get("baslik") or "")


def ust_duzey(tur, baslik):
    """Zorluğu 0/40/60 olanlar: üst düzey test ve Konu Tarama denemesi."""
    return tur == "TTür5" or tur == "DTür1" and "tarama" in baslik.lower()


def yazili_mi(S, tur):
    """Açık uçlu yazılı: seçenek ve cevap harfi yok, puan var."""
    return bool(S) and not any(str(s.get("cevap") or "").strip() or s.get("sec") for s in S) and (tur == "DTür3" or any(puan_say(s)[0] for s in S))


def yazili(S, kayit, no, ad=""):
    puan = [puan_say(s) for s in S]
    hatali, puansiz = [no(i, s) for i, s in enumerate(S) if puan[i][1]], [no(i, s) for i, s in enumerate(S) if not puan[i][0]]
    top = sum(p for p, _ in puan)
    kayit("Yazılı", top == 100 and not puansiz, f"{ad}{len(S)} açık uçlu soru; puan toplamı {top} (100 olmalı)" + (f"; puansız soru {puansiz}" if puansiz else ""))
    if hatali:
        kayit("Yazılı", False, f"{ad}soru {hatali}: alt maddelerin puanı sorunun puanını tutmuyor")


def alanlar(S, kayit, no, harfler):
    """Yanlış yazılmış cevap harfi ve zorluk."""
    kotu = [no(i, s) for i, s in enumerate(S) if str(s.get("cevap") or "").strip() and str(s["cevap"]).strip().upper() not in list(harfler)]
    if kotu:
        kayit("Cevap", False, f"cevap {', '.join(harfler)} harflerinden biri olmalı: soru {kotu}")
    kotu = [no(i, s) for i, s in enumerate(S) if s.get("zorluk") not in ("K", "O", "Z")]
    if kotu and any(s.get("zorluk") for s in S):
        kayit("A9", False, f"zorluk K, O ya da Z yazılmalı: soru {kotu}")


def baglam_yeri(S, BG):
    """Bankadan alınan bağlamlar: [(kimlik, kullanıldığı set ya da soru)]."""
    liste = lambda v: v if isinstance(v, list) else [v] if v else []
    kul = {(k, ad) for ad, b in BG.items() for k in liste(b.get("banka"))}
    for i, s in enumerate(S):
        ad = next((k for k, b in BG.items() if s.get("no") in b.get("sorular", [])), None)
        kul |= {(k, ad or (f"set {s['set']}" if s.get("set") else f"soru {s.get('no', i + 1)}")) for k in liste(s.get("banka"))}
    return sorted((k, ad) for k, ad in kul if k.upper().startswith("B-"))


def program(S, kayit, no, mod):
    """A9 programda olmayan ÖÇ, M2 yasak hesap, A8 hesap oranı."""
    izin = hesap_izni()
    kimya = sorted({k for s in S for k in kodlar(s.get("oc"))})
    if kimya and len(izin) > 50 and any(k not in izin for k in kimya):
        kayit("A9", False, f"programda olmayan öğrenme çıktısı: {', '.join(k for k in kimya if k not in izin)}")
    bos = [no(i, s) for i, s in enumerate(S) if not s.get("oc")]
    if kimya and bos:
        kayit("A9", False, f"öğrenme çıktısı yazılmamış: soru {bos}")
    yasak = [no(i, s) for i, s in enumerate(S) if s.get("hesap") and durum(s.get("oc"), izin) == "yasak"]
    kayit("M2", not yasak, f"programın yasakladığı hesap: soru {yasak or 'yok'}")
    yok = [no(i, s) for i, s in enumerate(S) if s.get("hesap") and durum(s.get("oc"), izin) == "yok"]
    if yok:
        kayit("M2", False, f"soru {yok}: program bu ÖÇ'de hesap istemiyor; hesapsız benzerini yaz (M4)", uyari=True)
    acik = [s for s in S if (s.get("oc") or not kimya) and durum(s.get("oc"), izin) in ("istenir", "sınırlı")]
    if acik:
        h = sum(bool(s.get("hesap")) for s in acik)
        kayit("A8", h >= 0.15 * len(acik), f"hesap {h}/{len(acik)} (hesaba açık sorularda ≥%15)" + (" — kitap genelinde denetlenir (D13)" if mod == "gis" else ""), uyari=(mod == "gis" or not kimya), tercih=True)
    else:
        kayit("A8", True, "uygulanmaz (ÖÇ'de hesap yok)")


def kitap(dosyalar, a, kayit):
    """Kitap geneli: yazılıların puanı, testlerin oranları; tekrar eden bağlam ve soru; ÖÇ kapsamı."""
    hepsi = [(os.path.basename(d).rsplit(".", 1)[0], *oku(d)) for d in dosyalar]
    hepsi = [t for t in hepsi if t[1] and not t[3].startswith("ESınıf")]
    sorular = lambda T: [dict(s, _ad=f"{ad}/{s.get('no', i + 1)}") for ad, q, *_ in T for i, s in enumerate(q)]
    S, testler = sorular(hepsi), [t for t in hepsi if not yazili_mi(t[1], t[3])]
    kayit("Kitap", bool(S), f"{len(hepsi)} test, {len(S)} soru")
    for ad, q, _, tur, _ in hepsi:
        if yazili_mi(q, tur):
            yazili(q, kayit, lambda i, s: s.get("no", i + 1), f"{ad}: ")
    if testler:
        oranlar(testler, sorular(testler), a, kayit)
    if not S:
        return
    yer, ayni = {}, {}
    for ad, q, BG, *_ in hepsi:
        for k, y in baglam_yeri(q, BG):
            yer.setdefault(k, []).append(f"{ad}/{y}")
    tekrar = {k: v for k, v in yer.items() if len(v) > 1}
    kayit("TK4", not tekrar, f"bankadan {len(yer)} bağlam; tekrar eden {'; '.join(f'{k} ({chr(44).join(v)})' for k, v in tekrar.items()) or 'yok'}")
    for s in S:
        sec = s.get("sec") or []
        m = [s.get(k) for k in ("gv", "metin", "onculler", "kok", "alt")] + sorted(map(str, sec.values() if isinstance(sec, dict) else sec))      # seçenek sırası değişse de aynı soru
        m = re.sub(r"<svg.*?</svg>|<[^>]+>|\W", "", " ".join(map(str, m)), flags=re.S).lower()
        if len(m) > 60:
            ayni.setdefault(m, []).append(s["_ad"])
    ayni = [v for v in ayni.values() if len(v) > 1]
    kayit("TK4", not ayni, f"aynı soru: {'; '.join(' = '.join(v) for v in ayni) or 'yok'}")
    oc = Counter(k for s in S for k in (kodlar(s.get("oc")) or (s["oc"] if isinstance(s.get("oc"), list) else [s["oc"]] if s.get("oc") else [])))
    if oc:
        kayit("ÖÇ", True, f"{len(oc)} öğrenme çıktısı: " + ", ".join(f"{k} {v}" for k, v in sorted(oc.items(), key=lambda x: [int(y) for y in re.findall(r"\d+", x[0])])))
    if a.oc:
        istenen = kodlar(a.oc)
        eksik = [k for k in istenen if k not in oc]
        kayit("TK1", bool(istenen) and not eksik, f"kapsamda hiç sorulmayan öğrenme çıktısı: {', '.join(eksik) or 'yok'}" if istenen else f"--oc anlaşılmadı: {a.oc}. Öğrenme çıktısı kodu yaz (10.1.1-11).")


def oranlar(testler, S, a, kayit):
    """Kitaptaki testlerin harf, biçim, Tip, uyaran, zorluk ve hesap oranları."""
    N, harfler = len(S), "ABCDE"[:a.secenek]
    alanlar(S, kayit, lambda i, s: s["_ad"], harfler)
    c = Counter(str(s.get("cevap") or "").strip().upper() for s in S)
    top = sum(c[h] for h in harfler)
    if top:
        kayit("A1", all(abs(100 * c[h] / top - 100 / a.secenek) <= 2 + 1e-9 for h in harfler),
              f"harf payı {' · '.join(f'{h} %{100 * c[h] / top:.0f}' for h in harfler)} (%{100 // a.secenek} ± 2)", uyari=top < 100)
    say = lambda alan: sum(bool(s.get(alan)) for s in S)
    kayit("A3", say("olumsuz") <= 0.15 * N, f"olumsuz {say('olumsuz')}/{N} (kitapta ≤%15)", uyari=N < 100, tercih=True)
    kayit("A4", say("onculu") <= 0.40 * N, f"öncüllü {say('onculu')}/{N} (≤%40)", tercih=True)
    tip = Counter(s["tip"] for s in S if s.get("tip"))
    if tip:
        ad, adet = tip.most_common(1)[0]
        kayit("TK3", adet <= 0.30 * N, f"{len(tip)} farklı Tip; en sık {ad} {adet}/{N} (≤%30)", tercih=True)
    uy = Counter(s["uyaran"] for s in S if s.get("uyaran"))
    if uy and not all(t.startswith("DTür") for _, _, _, t, _ in testler):
        veri, gor = uy["grafik"] + uy["tablo"], uy["gorsel"] + uy["deney"]
        kayit("TK6", veri >= 0.20 * N and gor >= 0.15 * N and uy["yok"] <= 0.25 * N,
              f"grafik/tablo {veri}/{N} (≥%20), görsel/deney {gor}/{N} (≥%15), bağlamsız {uy['yok']}/{N} (≤%25)", tercih=True)
    z = Counter(s["zorluk"] for _, q, _, t, b in testler if not ust_duzey(t, b) for s in q if s.get("zorluk") in ("K", "O", "Z"))
    if sum(z.values()):
        kayit("A7", all(abs(100 * z[k] / sum(z.values()) - h) <= 7 for k, h in zip("KOZ", (30, 45, 25))),
              f"K/O/Z = {z['K']}/{z['O']}/{z['Z']} (kitapta ≈%30/45/25)", uyari=True)
    program(S, kayit, lambda i, s: s["_ad"], a.mod)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dosya", nargs="+")
    ap.add_argument("--secenek", type=int, default=5)
    ap.add_argument("--mod", choices=["test", "konu", "deneme", "gis", "kitap"], default="test")
    ap.add_argument("--zorluk", default="")
    ap.add_argument("--oc", default="")
    ap.add_argument("--ogretmen", action="store_true")
    a = ap.parse_args()
    dosyalar = [f for d in a.dosya for f in (sorted(glob.glob(os.path.join(glob.escape(d), "*.json"))) if os.path.isdir(d) else [d])]
    if len(dosyalar) != 1:
        a.mod = "kitap"
    S, BG, tur, baslik = oku(dosyalar[0]) if a.mod != "kitap" else ([], {}, "", "")
    N, harfler = len(S), "ABCDE"[:a.secenek]
    den = a.mod != "test"
    sonuc = []

    def kayit(kod, ok, msg, uyari=False, tercih=False):
        if not ok and tercih and a.ogretmen:
            uyari, msg = True, msg + " — öğretmen tercihi"
        sonuc.append(("✓" if ok else ("⚠" if uyari else "✗"), kod, msg))

    def bitir():
        for s_, k, m in sonuc:
            print(f"{s_} {k}: {m}")
        sys.exit(1 if any(s_ == "✗" for s_, _, _ in sonuc) else 0)

    if a.mod == "kitap":
        kitap(dosyalar, a, kayit)
        bitir()
    no = lambda i, s: s.get("no", i + 1)
    if yazili_mi(S, tur):                                  # açık uçlu yazılı: A kuralları uygulanmaz
        yazili(S, kayit, no)
        bitir()
    bos = [no(i, s) for i, s in enumerate(S) if not str(s.get("cevap") or "").strip()]
    if bos:
        kayit("Cevap", False, f"{len(bos)} sorunun cevabı yazılmamış: {bos}")
    alanlar(S, kayit, no, harfler)
    S = [s if s.get("zorluk") in ("K", "O", "Z") else dict(s, zorluk="O") for s in S]

    cev = [str(s.get("cevap", "")).strip().upper() for s in S]
    c = Counter(cev)
    # A1 / D6
    if den:
        ust = max(2, math.ceil(N / a.secenek)) + (N >= 20)
        eksik = [h for h in harfler if c[h] == 0] if N >= a.secenek else []
        fazla = [h for h in harfler if c[h] > ust]
        kayit("D6", not eksik and not fazla, f"harf dağılımı {dict(c)}; eksik {eksik or '-'}; >{ust} {fazla or '-'}")
    elif N >= 10:
        ust = math.ceil(N / a.secenek) + 1
        eksik = [h for h in harfler if c[h] == 0]
        fazla = [h for h in harfler if c[h] > ust]
        kayit("A1", not eksik and not fazla, f"harf dağılımı {dict(c)}; eksik {eksik or '-'}; >{ust} {fazla or '-'}")
    elif N >= 5:
        kayit("A1", len(c) >= 4, f"farklı harf sayısı {len(c)} (en az 4)")
    # A2 seri (deneme: art arda aynı harf yok)
    sinir = 1 if den else 2
    seri = max_seri(cev)
    kayit("A2", seri <= sinir, f"en uzun aynı harf serisi {seri} (sınır {sinir})")
    tseri = max_seri([s.get("tip", "") for s in S])
    kayit("A2", tseri <= 2, f"en uzun aynı Tip serisi {tseri} (sınır 2)", tercih=True)
    # A3 olumsuz
    ol = [bool(s.get("olumsuz")) for s in S]
    ard = any(ol[i] and ol[i + 1] for i in range(N - 1))
    kayit("A3", sum(ol) <= 0.25 * N, f"olumsuz {sum(ol)}/{N} (≤%25)", tercih=True)
    kayit("A3", not ard and not (N and ol[0]), f"olumsuz sırası: art arda {'var' if ard else 'yok'}; ilk soru {'olumsuz' if N and ol[0] else 'değil'}")
    # A4 öncüllü
    on = sum(bool(s.get("onculu")) for s in S)
    kayit("A4", on <= 0.40 * N, f"öncüllü {on}/{N} (≤%40)", tercih=True)
    # A5 tip çeşitliliği
    tip_ana = Counter(s.get("tip", "") for s in S)
    if N >= 8:
        kayit("A5", len(tip_ana) >= 4 and max(tip_ana.values()) <= 0.4 * N and tip_ana.get("Tip3h", 0) <= 2,
              f"{len(tip_ana)} farklı Tip; en sık {max(tip_ana.values())}/{N}", tercih=True)
    # A6 uyaran (set sahnesinin çizimi ve soruların kendi ek verisi de sayılır)
    if N >= 8:
        uy = Counter(s.get("uyaran", "yok") for s in S)
        ek = Counter(u for s in S for u in ([s["ek_uyaran"]] if isinstance(s.get("ek_uyaran"), str) else s.get("ek_uyaran") or []))
        sahne = sum(1 for b in BG.values() if b.get("gorsel"))
        veri = uy["grafik"] + uy["tablo"] + ek["grafik"] + ek["tablo"]
        gor = uy["gorsel"] + uy["deney"] + ek["gorsel"] + ek["deney"] + sahne
        kayit("A6", veri >= 1 and gor >= 1 and uy["yok"] <= 0.25 * N, f"uyaranlar {dict(uy)}" + (f"; set sahnesi {sahne}" if sahne else ""), tercih=True)
    # A7 zorluk
    if a.zorluk:
        oran = [float(x) / 100 for x in a.zorluk.replace(",", ".").split("/")]
    else:
        oran = [0, 0.40, 0.60] if ust_duzey(tur, baslik) else [0.30, 0.45, 0.25]
    z = Counter(s.get("zorluk", "O") for s in S)
    hedef = dict(zip("KOZ", (o * N for o in oran)))
    sap = all(abs(z[k] - hedef[k]) <= 1.0 + 1e-9 for k in hedef)
    ilk = all(s["zorluk"] != "Z" for s in S[:1 if den else 2])                         # denemede yalnız ilk soru (D8)
    son = any(s.get("zorluk") == "Z" for s in S[-(2 if den else max(1, N // 4)):])   # denemede son iki soru (D8)
    kayit("A7", sap and ilk and son, f"K/O/Z = {z['K']}/{z['O']}/{z['Z']} (hedef ≈{hedef['K']:.1f}/{hedef['O']:.1f}/{hedef['Z']:.1f}); {'ilk soru' if den else 'ilk 2'} {'uygun' if ilk else 'zor' if den else 'zor var'}; {'son ikide' if den else 'son çeyrekte'} zor {'var' if son else 'yok'}", tercih=True)
    # Set kuralları (Sınıf3 madde 14, 16, 17)
    setler = {ad: b.get("sorular", []) for ad, b in BG.items()}
    if not setler:
        for i, s in enumerate(S):
            if s.get("set"):
                setler.setdefault(f"set {s['set']}", []).append(s.get("no", i + 1))
    noya = {s.get("no", i + 1): s for i, s in enumerate(S)}
    for ad, nolar in setler.items():
        q = [noya[k] for k in nolar if k in noya]
        if not q:
            continue
        zz = "".join(s.get("zorluk", "O") for s in q)
        hh = [str(s.get("cevap", "")).strip().upper() for s in q]
        kusur = []
        if len(q) < 2 or len(q) > 6:
            kusur.append(f"{len(q)} soru (2–6 olmalı)")
        if any("KOZ".index(x) > "KOZ".index(y) for x, y in zip(zz, zz[1:])) or zz[-1:] != "Z" or (zz[0] != "K" and oran[0] > 0) or zz[0] == "Z":
            kusur.append(f"zorluk {'-'.join(zz)} (kolayla başlar, zorla biter)")
        if max_seri(hh) > 1 or max(Counter(hh).values()) > 2:
            kayit("Set", False, f"{ad}: cevap harfi art arda ya da ikiden çok yinelenmiş ({'-'.join(hh)})")
        if sum(bool(s.get("olumsuz")) for s in q) > 1:
            kusur.append("birden çok olumsuz kök")
        kayit("Set", not kusur, f"{ad}: {'; '.join(kusur) or f'{len(q)} soru, zorluk ' + '-'.join(zz)}", tercih=True)
        if len(q) == 3:
            kayit("Set", False, f"{ad}: 3 soruluk set basılı sayfaya sığmaz; 2 ya da 4–6 soru yap", uyari=True)
    # M2 yasak hesap, A8 hesap oranı
    program(S, kayit, no, a.mod)
    # D5 ÖÇ tekrarı
    if den:
        oc = Counter(" + ".join(s["oc"]) if isinstance(s.get("oc"), list) else s.get("oc", "") for s in S)
        ust = 1 if N <= 7 else 2
        fazla = {k: v for k, v in oc.items() if v > ust}
        if a.mod == "konu" or (a.mod == "deneme" and len(oc) == 1):   # tek ÖÇ'li konunun denemesi de konu denemesidir
            kayit("D5", True, f"ÖÇ başına soru {dict(oc)}; konu denemesinde sınır yok, farklı süreç bileşenleri sorulur")
        else:
            kayit("D5", not fazla, f"ÖÇ tekrarı (sınır {ust}{', zorunluysa 2' if ust == 1 else ''}): {fazla or 'yok'}", uyari=bool(fazla) and ust == 1 and max(fazla.values()) <= 2)
    # TK4 / D9 bağlam tekrarı: aynı banka kimliği iki ayrı soruda ya da sette olmaz
    kul = [k for k, _ in baglam_yeri(S, BG)]
    if kul:
        tekrar = sorted({b for b in kul if kul.count(b) > 1})
        kayit("TK4", not tekrar, f"bankadan {len(set(kul))} bağlam; tekrar eden {tekrar or 'yok'}")
    bitir()


if __name__ == "__main__":
    main()
