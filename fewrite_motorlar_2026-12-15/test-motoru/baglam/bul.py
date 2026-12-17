#!/usr/bin/env python3
"""Bağlam Bankası'nda arar (kimya 9–12).

Soru, test, etkinlik ya da deneme yazarken:
    python3 bul.py --oc 10.1.9 --oneri 4               hedef çıktı için 4 öneri (her çağrıda değişir)
    python3 bul.py --oc "9. sınıf hâl değişimi" --oneri 4    kod yerine konu adı
    python3 bul.py --oc 10.1.9 --oneri 4 --tip Tip5    grafik ve tabloya uyanlar öne gelir (✓)
    python3 bul.py --oc 10.1.8-11 --oneri 2            bölüm ya da deneme: her çıktıya 2 öneri
    python3 bul.py --oc 10.1.9 --oneri 4 --haric B-10.1.9-05,testler/    kullanılanlar çıkar
    python3 bul.py --id B-10.1.9-04                    kimliği bilinen kayıt (birden çoksa virgülle)
Göz atarken:
    python3 bul.py --oc 10.1.9 --ozet                  tek satırlık liste
    python3 bul.py --sinif 11 --tur BH                 11. sınıf bilim hikâyeleri
    python3 bul.py --ara "limon" --ozet                sözcük araması (geçtiği cümleyle)

--oc      10.1.9 · 10.1.8-11 · 10.1.9,10.2.4 · 10.1 (tema) · K7 (bölüm) · "konu adı"
--tip     Tip5, Sınıf3, ÖM13 …          --tur   GH BH BB TS SB ÇS KK DG          --veri   verisi olanlar
          Listede süzgeç, --oneri ile tercihtir: uyanlar ✓ alır, uyan yoksa ötekiler gelir.
--haric   kimlik, dosya ya da klasör; dosyalarda geçen bütün kimlikler kullanılmış sayılır
--kaynak  MEB MEBİ Ferrum Yayın Üniversite Site Dünya    --yeni   Ferrum'da kullanılmamış olanlar
--n 10    en çok 10 kayıt                        --json   JSON çıktısı
"""
import argparse
import json
import math
import random
import re
import sys
from pathlib import Path

KAT = str.maketrans("ıİIşŞğĞüÜöÖçÇâÂîÎûøØ₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹", "iiissgguuooccaaiiuoo01234567890123456789")
KOD = re.compile(r"(?:kim\.?)?\d{1,2}(?:\.\d{1,2}){0,2}\.?(?:[-–](?:kim\.?)?\d{1,2}(?:\.\d{1,2}){0,2})?|[ka]\d{1,2}")    # 10.1.9 · 10.1.8-11 · 10.1 · K7
KOD_ARA = re.compile(r"\d{1,2}\.\d\.\d{1,2}(?:\s*[-–]\s*(?:kim\.?\s*)?(?:\d{1,2}\.\d\.)?\d{1,2})?")     # KİM.10.1.11 (a, b) · 10.1.8 - 10.1.11
EK = re.compile(r"l[ae]r(?:i(?:n(?:d[ae](?:n|ki)?|in|[ae])?|ni)?|d[ae](?:n|ki)?|[ae])?|(?:s?in|n)(?:d[ae](?:n|ki)?|in|[ae])"
                r"|[dt][ae](?:n|ki)?|[ns][iu]n|[iu]n|[sy]?[iu]|[ny]?[ae]")                       # çekim ekleri: gazların → gaz
FIIL = re.compile(r"(.{3,}?)(?:[iu][ln]|[iu]s|[nt])?(?:y?[ae]n|m[iu]s\w*|m[ae](?:k|s[iu]\w*)?|[dt][iu][gk]\w*|[iuy]*nc[ae]|[iu]yor\w*|[ae]r[ae]k|[iuae]?r)")   # kararan → karar
FIIL_EK = r"(?:[iuae]?r|[dt][iu]|m[iu]s|m[ae]|y?[ae]n|t[iuae]r|[iu]yor|[iuy]*nc[ae]|y?[iu]p|[ae]r[ae]k|y?[ae]c[ae][gk]|[iu][ln]|s[ae])"
SORU = set("ne neden nicin nasil hangi kac".split())
SERT = {"g": "[gk]", "k": "[gk]", "b": "[bp]", "p": "[bp]", "d": "[dt]", "t": "[dt]"}            # çözünürlüğü ↔ çözünürlük, asidik ↔ asit
DOLGU = set("ve ile icin konu konusu konusunda konusundan unite unitesi tema temasi bolum bolumu".split())
KIMLIK = re.compile(r"\bB-(\d{1,2}\.\d\.\d{1,2})-(\d{1,3})\b", re.I)
TARANMAZ = {"baglam-bankasi", "baglam", "standart", "skills", "FeWrite", "paket", ".git"}   # buradaki kimlikler örnektir
UZANTI = {".json", ".md", ".txt", ".html", ".js", ".csv"}
HATIRLATMA = ("Kullanırken: metni kendi cümlelerinle yaz, nedeni metinde söyleme · kapsamı isteğin çıktısı belirler, “Dikkat”e uy · "
              "gerçek sayı yalnız “Veri”den · kimliği yalnız öğretmene yaz, bir kez kullan (BK5–BK9).")


def sade(s):
    return s.translate(KAT).lower()


def kok(t):
    """Sözcüğün çekim eki atılmış hâli; en az üç harf kalır."""
    return next((t[:i] for i in range(3, len(t)) if EK.fullmatch(t[i:])), t)


def desen(t, tam=False):
    """Sözcüğü ekleriyle bulan desen; sözcük başında arar. tam: kökün ardından yalnız çekim eki gelir (mol ↮ molekül, denge ↮ denklem)."""
    k = kok(t)
    govde = re.escape(k[:-1]) + SERT.get(k[-1], re.escape(k[-1])) if len(k) > 3 else re.escape(k)
    son = rf"(?:{EK.pattern}|[iu]k)?(?![a-z0-9])" if tam or len(k) < 3 else ""
    return re.compile(rf"(?<![a-z0-9])(?:{re.escape(t)}|{govde}){son}")


def genis(t):
    """Sözcüğün kendisi ya da fiil gövdesinin çekimleri: kararan → kararır, kararma (kararsız ✗); elma → elmanın (elmas ✗)."""
    m = FIIL.fullmatch(t)
    return re.compile(desen(t, True).pattern + (rf"|(?<![a-z0-9]){re.escape(m[1])}{FIIL_EK}" if m else ""))


def sozcukler(s):
    return [t for t in re.findall(r"[a-z0-9]+", sade(s)) if t not in DOLGU]


def liste(s):
    return [x for x in re.split(r"[,;\s]+", s or "") if x]


def kimlik(m):
    return f"B-{m[1]}-{int(m[2]):02d}"


def kimlik_oc(k):
    return k[2:].rsplit("-", 1)[0]                       # B-10.1.9-04 → 10.1.9


def oc_sinif(oc):
    return int(oc.split(".")[0]) if oc else 0


def banka_oku():
    """Çalışma klasöründeki bankayı okur; yoksa ya da eskiyse betiğin yanındakini."""
    yollar = [d / k / "baglam_bankasi.json" for d in (Path.cwd(), *Path.cwd().parents) for k in ("baglam-bankasi", "soru-havuzu/baglam-bankasi")]
    B = None
    for y in yollar + [Path(__file__).resolve().parent / "baglam_bankasi.json"]:
        if y.is_file():
            x = json.loads(y.read_text(encoding="utf-8"))
            if B is None or x["surum"] > B["surum"]:
                B = x
    if B is None:
        sys.exit("baglam_bankasi.json bulunamadı.")
    return B


def sinif_ayir(ad, sinif=0):
    """"9. sınıf hâl değişimi" → ("hâl değişimi", 9)"""
    m = re.search(r"(\d{1,2})\.?\s*s[ıi]n[ıi]f\w*", ad, re.I)
    return (ad.replace(m[0], " ").strip(), int(m[1])) if m else (ad, sinif)


def konu_coz(ad, sinif, B):
    """Konu adını öğrenme çıktılarına çevirir: önce bölüm adı, sonra çıktının adı, cümlesi, bölümü; bulamazsa boş döner."""
    OC = {k: v for k, v in B["ogrenme_ciktilari"].items() if not sinif or k.startswith(f"{sinif}.")}
    soz = sozcukler(ad)
    if not soz:
        return list(OC) if sinif else []
    tam = [k for k, v in OC.items() if {kok(kok(t)) for t in sozcukler(v["bolum"])} == {kok(kok(t)) for t in soz}]
    for alanlar in (("konu", "adlar"), ("konu", "adlar", "metin"), ("konu", "adlar", "metin", "bolum", "tema")):
        for d in ([desen(t, True) for t in soz], [desen(t) for t in soz]):
            tam = tam or [k for k, v in OC.items() if all(r.search(sade(" ".join(v.get(a, "") for a in alanlar))) for r in d)]
    return tam


def oc_coz(s, B, sinif=0):
    """--oc değerini program sırasındaki çıktı kodlarına çevirir. İkinci değer: bulunamayan konu adları."""
    OC, cikan, yok = B["ogrenme_ciktilari"], [], []
    kodlar = [x for x in liste(s) if sade(x) not in DOLGU | {"kim"}]     # KİM 10.1.9 · 10.1.9 ve 10.2.4 · 10.1 teması
    if s and not (kodlar and all(KOD.fullmatch(sade(x)) for x in kodlar)):
        kodlar = [re.sub(r"\s", "", x) for x in KOD_ARA.findall(sade(s))]
    if s and not kodlar:                                 # konu adı
        for ad in (x.strip() for x in re.split(r"[,;]", s)):
            ek = konu_coz(*sinif_ayir(ad, sinif), B)
            yok += [] if ek or not ad else [ad]
            cikan += [k for k in ek if k not in cikan]
        return cikan, yok
    bolum = {e["oc"]: e["bolum_kodu"] for e in B["kayitlar"]}
    for x in kodlar:
        y = re.sub(r"^\D*", "", x).rstrip(".")           # KİM.10.1.9 → 10.1.9
        m = re.fullmatch(r"(\d+\.\d)\.(\d+)[-–]\D*(?:\d+\.\d\.)?(\d+)", y)
        if x.upper() in bolum.values():
            ek = [k for k in OC if bolum.get(k) == x.upper()]
        elif m:
            ek = [k for k in OC if k.rsplit(".", 1)[0] == m[1] and int(m[2]) <= int(k.rsplit(".", 1)[1]) <= int(m[3])]
        else:
            ek = [k for k in OC if k == y or k.startswith(y + ".")]
        if not ek:
            sys.exit(f"Bilinmeyen öğrenme çıktısı: {x}")
        cikan += [k for k in ek if k not in cikan]
    return cikan, yok


def haric_oku(s):
    cikan = set()
    for x in (y.strip() for y in (s or "").split(",")):
        if not x:
            continue
        if KIMLIK.fullmatch(x):
            cikan.add(kimlik(KIMLIK.fullmatch(x)))
            continue
        x_yol = Path(x).expanduser()
        yol = next((d / x_yol for d in (Path.cwd(), *Path.cwd().parents) if (d / x_yol).exists()), None)
        if yol is None:
            print(f"! --haric: “{x}” bulunamadı, oradaki bağlamlar elenmedi. Tam yolunu yaz.", file=sys.stderr)
            continue
        dosya = [yol] if yol.is_file() else [
            f for f in yol.rglob("*") if f.is_file() and f.suffix.lower() in UZANTI and not TARANMAZ & set(f.relative_to(yol).parts)]
        kimlikler = {kimlik(m) for f in dosya for m in KIMLIK.finditer(f.read_text(encoding="utf-8", errors="ignore"))}
        if not kimlikler:
            print(f"! --haric: “{x}” içinde bağlam kimliği yok, oradan bağlam elenmedi. Eski testin olayını yineleme.", file=sys.stderr)
        cikan |= kimlikler
    return cikan


def tip_uyan(e, tipler):
    """Kaydın, istenen Tip, Sınıf ve ÖM kodlarından taşıdıkları."""
    def uyar(k, t):
        return k == t or (not t.startswith("om") and (k.startswith(t) or t.startswith(k)))     # Tip3 ↔ Tip3k; ÖM1 ↮ ÖM13
    return [k for k in e.get("soru_sinifi", []) + e.get("tip", []) + e.get("om", []) if any(uyar(sade(k), t) for t in tipler)]


def oner(aday, oc, n, tip, tur, veri):
    """Hedefe uyan, kullanılmamış ve birbirinden farklı türde n kayıt seçer; küçük bir rastgelelik hep aynıların gelmesini önler."""
    def puan(e):
        i = e.get("isaret", [])
        return (1.5 * (e["oc"] == oc) + 3 * bool(tip_uyan(e, tip)) + 3 * (e["tur"] in tur) + 2 * bool(veri and e.get("veri"))
                - 6 * ("kullanildi" in i) - 3 * ("dogrula" in i) - 3 * (0 < oc_sinif(oc) < e["sinif"]) + 2.5 * random.random())
    p, secilen, kalan = {e["id"]: puan(e) for e in aday}, [], list(aday)
    while kalan and len(secilen) < n:
        s = max(kalan, key=lambda e: p[e["id"]] - 1.5 * sum(x["tur"] == e["tur"] for x in secilen))
        secilen.append(s)
        kalan = [e for e in kalan if e is not s and e["id"] not in s.get("es", [])]             # aynı olayı iki kez önerme
    return secilen


def gecen(e, soz):
    """Aranan sözcüğün geçtiği cümle; başlıkta geçiyorsa olayın ilk cümlesi."""
    def cumleler(m):
        return re.split(r"(?<!\d\.)(?<=[.!?])\s+", m)
    if any(r.search(sade(e["baslik"])) for r in soz):
        return cumleler(e["not"])[0]
    return next((c for a in ("not", "kimya", "veri", "soru", "dikkat") for c in cumleler(e.get(a, "")) if any(r.search(sade(c)) for r in soz)), "")


def metin(e):
    return sade(re.sub(r"https:\S+", "", " ".join(v for v in e.values() if isinstance(v, str))))


def yakinlik(e, soz):
    """Arama sırası: sözcüğün kendisi başlıkta, olayda, başka satırda ya da yalnız başka bir sözcüğün başında (pas, Pasteur)."""
    return next((i for i, m in enumerate((sade(e["baslik"]), sade(e["not"]), metin(e))) if all(r.search(m) for r in soz)), 3)


def en_yakin(soz, K, n=8):
    """Sözcüklerin hepsi bir kayıtta geçmiyorsa: seyrek sözcükleri, en çok da adları taşıyan kayıtların kimlikleri."""
    M, puan = {e["id"]: (sade(e["baslik"]), metin(e)) for e in K}, {}
    for x in soz:
        d, agirlik = genis(x), .5 if FIIL.fullmatch(x) or re.search("[ae]n$", x) else 1
        bulunan = [i for i, (_, m) in M.items() if d.search(m)]
        for i in bulunan:
            puan[i] = puan.get(i, 0) + agirlik * math.log(len(K) / len(bulunan)) * (1.5 if d.search(M[i][0]) else 1)
    sira = sorted(puan, key=puan.get, reverse=True)[:n]
    return [i for i in sira if puan[i] >= .6 * puan[sira[0]]]


def bas(e, B, ozet=False, tik="", soz=(), sinif=0):
    isr = [B["isaretler"][x] for x in e.get("isaret", [])]
    if e["oc"] != kimlik_oc(e["id"]):                    # başka çıktıya taşınmış kayıt
        isr.append(f"öğrenme çıktısı KİM.{e['oc']}")
    if sinif and e["sinif"] > sinif:
        isr.append(f"{e['sinif']}. sınıfın kaydı, üst sınıf bilgisini alma")
    if ozet:
        kod = e.get("soru_sinifi", []) + e.get("tip", []) + e.get("om", [])
        print(" · ".join([e["id"], e["baslik"], e["konu"], B["turler"][e["tur"]]] + ([", ".join(kod)] if kod else []) +
                         (["veri"] if e.get("veri") else []) + [f"! {x}" for x in isr]) + tik)
        if soz and gecen(e, soz):
            print(f"    {gecen(e, soz)}")
        return
    print(f"\n{e['id']} · {e['baslik']}  [{B['turler'][e['tur']]}]{tik}" + (f"  ! {' · '.join(isr)}" if isr else ""))
    print(f"  {e['not']}")
    for ad, k in (("Kimya", "kimya"), ("Veri", "veri"), ("Soru fikri", "soru"), ("Dikkat", "dikkat")):
        if e.get(k):
            print(f"  {ad}: {e[k]}")
    c, es = e.get("capraz", []), e.get("es", [])
    print(f"  Kaynak: {e['kaynak']} · KİM.{e['oc']}" + (f", şuna da uyar: {', '.join('KİM.' + x for x in c)}" if c else "") +
          (f" · Aynı olay: {', '.join(es)}" if es else ""))


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for x in ("--oc", "--tip", "--tur", "--kaynak", "--ara", "--id", "--haric"):
        a.add_argument(x)
    for x in ("--sinif", "--oneri", "--n"):
        a.add_argument(x, type=int, default=0)
    for x in ("--veri", "--yeni", "--ozet", "--json"):
        a.add_argument(x, action="store_true")
    p = a.parse_args()
    B = banka_oku()
    K, (ocler, yok), haric = B["kayitlar"], oc_coz(p.oc, B, p.sinif), haric_oku(p.haric)
    if yok and ocler:
        print(f"! Bulunamayan konu: {', '.join(yok)}", file=sys.stderr)
    elif yok:                                            # konu adı yoksa sözcükleri kayıtlarda ara
        p.ara, p.sinif = sinif_ayir(yok[0], p.sinif)
        if sozcukler(p.ara): print(f"! “{yok[0]}” programda bir konu adı değil; sözcüklerin geçtiği kayıtlara bakıldı.", file=sys.stderr)
    tip = [sade(x) for x in liste(p.tip)]
    aranan, yakin = sozcukler(p.ara or ""), []
    aranan = [t for t in aranan if t not in SORU] or aranan
    if p.ara is not None and not aranan:
        sys.exit("Aranacak sözcüğü ya da öğrenme çıktısının kodunu yaz (10.1.9).")
    soz = [desen(t) for t in aranan]
    if soz:                                              # sözcük başında yoksa içinde, o da yoksa fiil gövdesiyle ara
        yol = (soz, [re.compile(t) for t in aranan], [genis(t) for t in aranan])
        soz = next((d for d in yol if any(all(r.search(metin(e)) for r in d) for e in K)), yol[2])
        if not any(all(r.search(metin(e)) for r in soz) for e in K):
            if yok:
                sys.exit(f"“{yok[0]}” ne konu adı olarak ne de kayıtlarda var. Öğrenme çıktısının kodunu yaz (10.1.9).")
            yakin = en_yakin(aranan, K)
            if yakin:
                print(f"! “{p.ara}”: sözcüklerin hepsi birlikte geçmiyor, en yakın kayıtlar gösteriliyor.", file=sys.stderr)
    tur = [k for k in B["turler"] if sade(k) in map(sade, liste(p.tur))]
    if len(tur) < len(liste(p.tur)):
        sys.exit("Türler: " + " · ".join(f"{k} {v}" for k, v in B["turler"].items()))
    elenen = haric | {x for e in K if e["id"] in haric for x in e.get("es", [])}

    def yeri(e, oc):
        return e["oc"] in oc or any(x in oc for x in e.get("capraz", []))

    def uyar(e):
        return (e["id"] not in elenen and (not p.sinif or e["sinif"] == p.sinif) and (not p.kaynak or sade(e["kaynak_turu"]) == sade(p.kaynak))
                and not (p.yeni and "kullanildi" in e.get("isaret", [])) and (e["id"] in yakin if yakin else all(r.search(metin(e)) for r in soz)))

    gruplar, tik = [], {}                                # (başlık, kayıtlar), kimlik → karşıladığı tercihler
    if p.id:
        istenen = [kimlik(m) for m in KIMLIK.finditer(p.id)]
        bulunan = {e["id"]: e for e in K if e["id"] in istenen}
        for x in istenen:
            if x not in bulunan:
                es = [e["id"] for e in K if e["oc"] == kimlik_oc(x)]
                print(f"! {x} bankada yok." + (f" Bu çıktıdakiler: {es[0]} … {es[-1]}" if es else ""), file=sys.stderr)
        if not istenen:
            sys.exit("Kimlik B-10.1.9-04 biçiminde yazılır.")
        gruplar.append(("", [bulunan[x] for x in istenen if x in bulunan]))
    elif p.oneri:
        istek = ([(p.tip, lambda e: tip_uyan(e, tip))] if tip else []) + ([(p.tur, lambda e: [e["tur"]] * (e["tur"] in tur))] if tur else []) + (
            [("veri", lambda e: ["veri"] * bool(e.get("veri")))] if p.veri else [])
        verilen = set()
        for oc in ocler or [""]:
            aday = [e for e in K if uyar(e) and e["id"] not in verilen and (not oc or e["oc"] == oc or oc in e.get("capraz", []) and e["oc"] not in ocler)]
            r = oner(aday, oc, p.oneri, tip, tur, p.veri)
            for e in r:
                verilen.update([e["id"]] + e.get("es", []))
                karsilanan = [x for _, f in istek for x in f(e)]
                tik[e["id"]] = f"  ✓ {', '.join(karsilanan)}" if karsilanan else ""
            bilgi, yok = B["ogrenme_ciktilari"].get(oc), [ad for ad, f in istek if not any(map(f, aday))]
            gruplar.append(((f"KİM.{oc} · {bilgi['konu']}: {bilgi['metin']}" if bilgi else "Öneriler") +
                            (f"\n! {' · '.join(yok)} etiketli kayıt yok; olayı en uygun olanı seç, istenene sen çevir." if yok and aday else ""), r))
    else:
        r = [e for e in K if uyar(e) and (not ocler or yeri(e, ocler)) and (not tip or tip_uyan(e, tip))
             and (not tur or e["tur"] in tur) and (not p.veri or e.get("veri"))]
        tam = [desen(t, True) for t in aranan]
        r.sort(key=lambda e: (yakin.index(e["id"]) if yakin else yakinlik(e, tam) if tam else 0, bool(ocler) and e["oc"] not in ocler))    # önce sözcüğün asıl konu olduğu, asıl yeri bu çıktı olanlar
        gruplar.append(("", r[:p.n] if p.n else r))

    toplam = [e for _, r in gruplar for e in r]
    if p.json:
        print(json.dumps(toplam, ensure_ascii=False, indent=1))
        return
    print(f"{len(toplam)} bağlam" + (f" ({len(haric)} kimlik kullanılmış sayıldı)" if haric else ""))
    for baslik, r in gruplar:
        if baslik:
            print(f"\n# {baslik}" + ("" if r else "\n  Kullanılmamış bağlam yok."))
        for e in r:
            bas(e, B, p.ozet, tik.get(e["id"], ""), soz, max(map(oc_sinif, ocler), default=0))
    if (p.oneri or p.id) and toplam:
        print(f"\n{HATIRLATMA}")


if __name__ == "__main__":
    main()
