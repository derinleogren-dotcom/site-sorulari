#!/usr/bin/env python3
"""Hat Motoru durum betiği. Yalnız okur, hiçbir dosya yazmaz.

Kullanım (FeWrite klasöründe):
  python3 standart/araclar/hat.py durum                  üç hattın özeti
  python3 standart/araclar/hat.py durum <hat>            blok tablosu, bitti ölçütü (HB1–HB9), sıradaki iş
  python3 standart/araclar/hat.py durum <hat> --tekrar   tekrar şüphesi olan soru çiftlerini de listeler
  python3 standart/araclar/hat.py durum <hat> --fark     kör cevabı anahtarı tutmayan soruları da listeler
  python3 standart/araclar/hat.py durum [hat] --json     makine için
Hatlar: olimpiyat, ib, universite. Ölçütler: standart/Hat_Motoru_Katalogu.md §10; hatlar: standart/brans/<hat>/Hat_Profili.md.

Derleme denetimi hattın betiğindeki dosya yazmayan işlevle yapılır (blok_derle.denetle, ib_havuz.dogrula);
betiklerin main() kısmı çalışmaz. Sabit tablolar (BLOK, DERSLER) betik çalıştırılmadan okunur.
Betik olarak çalıştırılınca (python3 standart/araclar/hat.py …; -m ile değil) __pycache__ yazılmaz.
Çıkış kodu 0; özette bir hat okunamadıysa 2.
"""
import ast, fnmatch, importlib.util, json, re, sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

sys.dont_write_bytecode = True   # hat betiklerini içe aktarırken .pyc yazılmasın


def kok_bul():
    adaylar = [Path.cwd(), *Path.cwd().parents, Path(__file__).resolve().parents[2]]
    for p in adaylar:
        if (p / "ORTAK_GUNLUK.md").is_file() and (p / "standart").is_dir():
            return p
    sys.exit("FeWrite klasörü bulunamadı; komutu FeWrite klasöründe çalıştır.")


R = kok_bul()
DURUMLAR = ("taslak", "kor", "incelendi", "onayli")
HAT_KOKLERI = ("olimpiyat", "ib", "universite")
# Kör çözenin kimyasız çözüm notu: satır başında "K: …" ya da "B · K: …". "K: yok" sayılmaz.
K_NOT = re.compile(r"\A\s*(?:[A-E](?![^\W\d_])\s*[·.:-]?\s*)?K\s*:(?!\s*(?i:yok\w*|hay[ıi]r|none|no)\b)")
K_IZ = re.compile(r"kimyas[ıi]z", re.I)                 # raporda K arandığının izi


@dataclass
class Soru:
    kimlik: str
    blok: str
    metin: str                 # tekrar taraması için kök (IB'de uyaran metniyle)
    cevap: str = ""
    tur: str = ""              # ÇS, köprü, 1A, 1B, P2
    durum: str = "taslak"      # ortak zincir: taslak | kor | incelendi | onayli
    gorsel_gerek: bool = False
    gorsel_var: bool = False
    kor: str = ""              # "" çözülmedi | "tuttu" | "fark"
    kor_harf: str = ""         # kör çözenin harfi; "A,E" iki harf, "yok" doğru şık yok dedi
    k: bool = False            # kör çözen "K:" notu yazdı
    kararli: bool = False      # fark karar dosyasıyla kapandı ("anahtar_dogru")
    ek: str = ""               # tekrar taraması için şıklar ve parça metinleri
    dogru: str = ""            # tekrar taraması için doğru seçeneğin metni
    dizgi: int = 0             # HK1–HK2 dizgi kusuru sayısı (hat_dizgi.py)
    gorselli: bool = False     # çizilmiş ya da çizilecek görsel (HK3)
    tablolu: bool = False      # `tablo` alanı ya da veri tablosu uyaranı


@dataclass
class Blok:
    ad: str
    yol: str = ""                                # FeWrite'a göre klasör
    sorular: list = field(default_factory=list)
    eksik: list = field(default_factory=list)    # eksik zorunlu dosyalar
    kusur: list = field(default_factory=list)    # hattın derleme denetiminin bulguları
    hedef: int = 0                               # beklenen soru sayısı; 0 bilinmiyor
    not_: str = ""                               # yazılıyor | yarım | başlanmadı | açık kayıtta


@dataclass
class Hat:
    ad: str
    baslik: str
    bloklar: list = field(default_factory=list)
    kor_iz: bool = False                   # kör çözüm kaydı var mı
    kor_tanim: str = "anahtarı tutan"
    k_iz: bool = False                     # kör çözümde K arandığına dair kayıt var mı
    sinavlar: object = 0                   # sayı; None: FeWrite'ta sınav dosyası yok, karar bekliyor
    sinav_notu: str = ""
    sinav_sorun: list = field(default_factory=list)
    pdfler: list = field(default_factory=list)
    pdf_istendi: object = True             # True | False | None (karar bekliyor)
    derle: str = ""                        # düzeltmeden sonra çalıştırılacak derleme komutu
    denetim_yok: str = ""                  # derleme denetim işlevi yüklenemediyse nedeni
    notlar: list = field(default_factory=list)
    anahtarlar: tuple = ()                 # günlükte hattı tanıtan sözler


# ---------------------------------------------------------------- okuma yardımcıları

def oku_json(yol):
    try:
        return json.loads(Path(yol).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def oku_metin(yol, bom=False):
    try:
        return Path(yol).read_text(encoding="utf-8-sig" if bom else "utf-8", errors="replace")
    except OSError:
        return ""


def sozluk(v):
    return v if isinstance(v, dict) else {}


def liste(v):
    return v if isinstance(v, list) else []


def kayitlar(v):
    """Listedeki sözlükler; liste değilse boş."""
    return [x for x in liste(v) if isinstance(x, dict)]


def yazi(v):
    return v if isinstance(v, str) else ""


def ast_degisken(yol, ad):
    """Betiği çalıştırmadan üst düzeydeki sabit tabloyu okur (ör. BLOK, DERSLER)."""
    try:
        agac = ast.parse(Path(yol).read_text(encoding="utf-8"))
    except (OSError, SyntaxError, ValueError):
        return None
    for n in agac.body:
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == ad for t in n.targets):
            try:
                return ast.literal_eval(n.value)
            except ValueError:
                return None
    return None


def islev_yukle(yol, ad):
    """Hat betiğindeki dosya yazmayan denetim işlevi: (işlev, hata metni)."""
    yol = Path(yol)
    try:
        spec = importlib.util.spec_from_file_location(f"hat_{yol.parent.parent.name}_{yol.stem}", yol)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return getattr(m, ad), ""
    except (Exception, SystemExit) as e:  # betik başka bir oturumda yazılıyor olabilir
        return None, f"{yol.relative_to(R)} yüklenemedi ({type(e).__name__})"


def metinler(v):
    """İç içe kayıttaki bütün metinler."""
    if isinstance(v, str):
        yield v
    elif isinstance(v, dict):
        for x in v.values():
            yield from metinler(x)
    elif isinstance(v, (list, tuple)):
        for x in v:
            yield from metinler(x)


def harf_al(v, harfler="ABCDE"):
    """Kör cevap kaydındaki harfler: "B", "A ve E", "A, E", ["A", "E"], {"cevap": …}, {"answer": "C"},
    "C. …", "A · …". Harfin ardından harf ya da rakam gelirse harf sayılmaz ("Bütün şıklar…")."""
    def bas(t):
        t = t or ""
        if re.fullmatch(rf"\s*[{harfler.lower()}]\s*", t):          # yalnız küçük harf: "b"
            return [t.strip().upper()]
        m = re.match(rf"\s*([{harfler}])(?!\w)((?:\s*(?:,|/|&|\bve\b|\band\b)\s*[{harfler}](?!\w))*)", t)
        return [m.group(1), *re.findall(rf"[{harfler}](?!\w)", m.group(2))] if m else []
    if isinstance(v, list):
        v = {"cevap": v}
    if isinstance(v, str):
        return bas(v)
    if isinstance(v, dict):
        c = v.get("cevap", v.get("answer"))
        if isinstance(c, list):
            return [x.strip().upper() for x in c
                    if isinstance(x, str) and len(x.strip()) == 1 and x.strip().upper() in harfler]
        return bas(c) if isinstance(c, str) else []
    return []


def kor_dosyalari(klasor):
    """Hattın denetim klasöründeki JSON'lar, eskiden yeniye (değişme zamanına göre): [(yol, zaman)].
    Yeni tur eskisinin yerine geçer. Eski bir tur dosyası sonradan düzenlenirse en yeni sayılır."""
    out = []
    for p in (klasor.glob("*.json") if klasor.is_dir() else []):
        try:
            out.append((p.stat().st_mtime, p))
        except OSError:
            continue
    return [(p, t) for t, p in sorted(out)]


def kor_klasorlu(klasor, bloklar, harfler="ABCDE"):
    """{"<klasör>": {"<no>": cevap}} biçimindeki kör cevaplar:
    ({(klasör, no): (harfler, ham kayıt)}, {klasör: o klasörü taşıyan en yeni dosyanın zamanı}).
    Numara "01", "K01", "k1" de olabilir; "1" ve "K1" olarak okunur."""
    out, zaman = {}, {}
    for p, t in kor_dosyalari(klasor):
        if "KARAR" in p.name.upper():   # karar dosyası kör cevap değildir (kararlar_oku)
            continue
        d = oku_json(p)
        if not isinstance(d, dict) or not set(d) & bloklar:
            continue
        for blok, cevaplar in d.items():
            if blok in bloklar and isinstance(cevaplar, dict):
                zaman[blok] = t
                for no, v in cevaplar.items():
                    m = re.fullmatch(r"([Kk]?)0*(\d+)", str(no).strip())
                    out[(blok, m[1].upper() + m[2] if m else str(no).strip())] = (harf_al(v, harfler), v)
    return out, zaman


def secili(sec, harf):
    """Doğru seçeneğin metni (tekrar taraması için)."""
    harf = harf.strip().upper() if isinstance(harf, str) else ""
    if isinstance(sec, list) and len(harf) == 1 and 0 <= ord(harf) - 65 < len(sec):
        return yazi(sec[ord(harf) - 65])
    return ""


def siklar(q):
    """Tekrar taraması için şıklar."""
    return " ".join(x for x in liste(q.get("secenekler")) if isinstance(x, str))


def gorsel_dosyasi(d, ad):
    return isinstance(ad, str) and bool(ad) and (d / ad).is_file()


def kararlar_oku(klasor, bloklar):
    """Olimpiyat ve üniversite karar dosyaları (adında KARAR geçen JSON; katalog §5.2):
    {"<klasör>": {"<no>": {"karar": "anahtar_dogru" | "soru_duzeltildi", "gerekce": "…", "surum": n}}}
    → {(klasör, no): kayıt}. Yeni dosya eskisinin yerine geçer."""
    out = {}
    for p, _ in kor_dosyalari(klasor):
        if "KARAR" not in p.name.upper():
            continue
        d = oku_json(p)
        if not isinstance(d, dict):
            continue
        for blok, kayitlar_ in d.items():
            if blok in bloklar and isinstance(kayitlar_, dict):
                for no, v in kayitlar_.items():
                    m = re.fullmatch(r"([Kk]?)0*(\d+)", str(no).strip())
                    if isinstance(v, dict):
                        out[(blok, m[1].upper() + m[2] if m else str(no).strip())] = v
    return out


def surum_al(x):
    """Soru ya da kayıttaki `surum` (yoksa 1)."""
    v = x.get("surum") if isinstance(x, dict) else None
    return v if isinstance(v, int) and not isinstance(v, bool) and v > 0 else 1


def kor_isle(s, kayit, surum=1, karar=None):
    """Kör cevabı işler. Soru `surum` > 1 ise yalnız aynı ya da daha yeni sürümü çözen kayıt sayılır
    (katalog §5.4); "anahtar_dogru" kararı aynı sürümdeki farkı kapatır (katalog §5.2)."""
    if kayit is None or surum_al(kayit[1]) < surum:
        return
    harfler, ham = kayit
    s.k = any(K_NOT.search(t) for t in metinler(ham))
    if harfler:
        s.kor_harf = ",".join(harfler)
        s.kor = "tuttu" if harfler == [s.cevap] else "fark"
    elif (isinstance(ham, dict) and ham.get("cevap") == []
          and any(t.strip() for a, x in ham.items() if a != "cevap" for t in metinler(x))):
        s.kor_harf, s.kor = "yok", "fark"     # gerekçeli boş liste: "doğru şık yok" iddiası
    if (s.kor == "fark" and isinstance(karar, dict) and karar.get("karar") == "anahtar_dogru"
            and surum_al(karar) == surum):
        s.kor, s.kararli = "tuttu", True


def kor_sonra_degisen(h, zaman, kok):
    """Kör cevap dosyasından sonra sorular.json'u değişen bloklar (kör sayısı yalnız harfe bakar)."""
    out = []
    for b in h.bloklar:
        ad = b.yol.rsplit("/", 1)[-1]
        try:
            if ad in zaman and (kok / ad / "sorular.json").stat().st_mtime > zaman[ad] + 60:
                out.append(ad)
        except OSError:
            continue
    if out:
        h.notlar.append(f"Kör cevap dosyasından sonra sorular.json'u değişen {len(out)} blok: {', '.join(out)}. "
                        "Sürümü artırılmış soru yeniden çözülene kadar çözülmemiş sayılır; sürümü artırılmadan "
                        "kökü, verisi ya da şıkkı değişen soru katalog §5.4'e göre artırılıp yeniden kör çözülür.")
    kapanan = sum(1 for b in h.bloklar for s in b.sorular if s.kararli)
    if kapanan:
        h.notlar.append(f"{kapanan} fark karar dosyasıyla kapandı (anahtar doğru; denetim/{h.ad}/*KARAR*.json).")


def rapor_k_izi(klasor):
    return klasor.is_dir() and any(K_IZ.search(oku_metin(p)) for p in klasor.glob("*.md"))


def pdf_bul(*kokler):
    return sorted(str(p.relative_to(R)) for k in kokler if k.is_dir() for p in k.rglob("*.pdf")
                  if not any(x.startswith(".") for x in p.relative_to(R).parts))


def acik_kayit_metinleri():
    """Günlükte hâlâ "devam ediyor" olan kayıtlar: (başlık, gövde)."""
    out = []
    for kayit in re.split(r"(?m)^##(?!#)[ \t]*", oku_metin(R / "ORTAK_GUNLUK.md"))[1:]:
        bas, _, govde = kayit.partition("\n")
        if re.search(r"devam\s+ediyor", bas, re.I):
            out.append((bas.strip(), govde))
    return out


def acik_kayitlar(anahtarlar):
    """Bu hatta değen açık kayıtlar."""
    out = []
    for bas, govde in acik_kayit_metinleri():
        if any(re.search(a, bas + "\n" + govde, re.I) for a in anahtarlar):
            is_ = next((l for l in govde.splitlines() if l.startswith("- **İş:**")), "")
            out.append(f"{bas}: {is_[9:].strip()[:90]}")
    return out


def acik_desenler():
    """Açık kayıtların Dosyalar satırındaki yollar (glob olabilir). "<blok>" gibi yer tutucu * sayılır;
    "universite/kimya/FK1_*/, AK1_*/" gibi öneksiz devam önceki yolun klasörünü alır; hat kökü (ib/) tek
    başına bütün hattır."""
    out = []
    for _, govde in acik_kayit_metinleri():
        satir = next((l for l in govde.splitlines() if l.startswith("- **Dosyalar:**")), "")
        satir = re.sub(r"<[^<>]*>", "*", satir[len("- **Dosyalar:**"):])
        onceki = ""
        for t in re.split(r"[\s,;]+", satir):
            t = t.strip("`'\"().")
            dizin, t = t.endswith("/"), t.rstrip("/")
            if not t:
                continue
            if "/" in t or (dizin and t in HAT_KOKLERI):
                out.append(t)
                onceki = t
            elif onceki and "/" in onceki and (dizin or "*" in t):
                out.append(onceki.rsplit("/", 1)[0] + "/" + t)
    return out


def acik_kayitta(yol, desenler):
    """Blok klasörü bir desenle örtüşüyor mu: desen bloğun üstündeki klasör, bloğun kendisi ya da altındaki bir dosya."""
    yp = yol.split("/")
    return any(all(fnmatch.fnmatchcase(a, b) for a, b in zip(yp, d.split("/"))) for d in desenler)


def toplu_fark(h):
    """Bir blokta farkların çoğu toplu ise cevap harfleri kör çözümden sonra değişmiş olabilir."""
    for b in h.bloklar:
        n = len(b.sorular)
        f = sum(1 for s in b.sorular if s.kor == "fark")
        if n and f >= max(5, 0.2 * n):
            h.notlar.append(f"Toplu fark · {b.ad}: anahtarı tutmayan kör cevap {f}/{n}. Harfler kör çözümden "
                            "sonra değişmiş olabilir (günlüğe bak); blok yeniden kör çözülmeli.")


# ---------------------------------------------------------------- hat okuyucuları

OLI_DOSYA = ("konu_notu.md", "kartlar.md", "haftalik_plan.md", "cozumlu_ornekler.md", "problemler.md", "sorular.json")


def olimpiyat():
    kok, ara = R / "olimpiyat" / "kimya", R / "olimpiyat" / "araclar"
    h = Hat("olimpiyat", "Kimya Olimpiyatı", pdf_istendi=None, anahtarlar=(r"olimpiyat", r"\bOLİ\b", r"TÜBİTAK"),
            derle="python3 olimpiyat/araclar/blok_derle.py olimpiyat/kimya/<Klasor> (sorular.md ve cevap_anahtari.md'yi yeniden yazar)")
    tablo_ = ast_degisken(ara / "deneme_kur.py", "BLOK")
    sira = [t[1] for t in liste(tablo_) if isinstance(t, (list, tuple)) and len(t) > 1 and isinstance(t[1], str)]
    if not sira:
        h.notlar.append("deneme_kur.py'deki BLOK listesi okunamadı; bloklar klasörden alındı.")
    varolan = sorted(p.name for p in kok.iterdir() if p.is_dir() and p.name[0] not in "._") if kok.is_dir() else []
    sira += [k for k in varolan if k not in sira]
    denetle, h.denetim_yok = islev_yukle(ara / "blok_derle.py", "denetle")
    kor, zaman = kor_klasorlu(R / "denetim" / "olimpiyat", set(sira))
    karar = kararlar_oku(R / "denetim" / "olimpiyat", set(sira))
    h.kor_iz = bool(kor)
    desen = acik_desenler()
    gorunen = {}
    for k in sira:
        d = kok / k
        b = Blok(k, f"olimpiyat/kimya/{k}", hedef=40)
        h.bloklar.append(b)
        if acik_kayitta(b.yol, desen):
            b.not_ = "açık kayıtta"
        if not d.is_dir():
            b.eksik, b.not_ = ["klasör"], b.not_ or "başlanmadı"
            continue
        b.eksik = [f for f in OLI_DOSYA if not (d / f).is_file()]
        try:   # bozuk bir blok hattın raporunu düşürmesin
            ham = oku_json(d / "sorular.json")
            veri = sozluk(ham)
            if (d / "sorular.json").is_file() and not isinstance(ham, dict) and (ham is not None or not denetle):
                b.kusur.append("sorular.json okunamadı ya da biçimi bozuk")
            if denetle and (d / "sorular.json").is_file():
                try:
                    b.kusur += [x for x in denetle(d)[0] if not x.startswith("eksik dosya")]
                except Exception as e:
                    b.kusur.append(f"denetle hata verdi ({type(e).__name__})")
            gorunen[yazi(veri.get("blok")) or k] = k
            for q in kayitlar(veri.get("sorular")):
                s = Soru(f"{k}#{q.get('no')}", k, yazi(q.get("kok")), yazi(q.get("cevap")), "ÇS", ek=siklar(q),
                         dogru=secili(q.get("secenekler"), q.get("cevap")))
                s.gorsel_gerek = bool(q.get("gorsel_tarifi") or q.get("cizim"))
                s.gorsel_var = gorsel_dosyasi(d, q.get("gorsel"))
                kalite(s, q)
                a = (k, str(q.get("no")))
                kor_isle(s, kor.get(a), surum_al(q), karar.get(a))
                s.durum = "kor" if s.kor == "tuttu" else "taslak"
                b.sorular.append(s)
        except Exception as e:
            b.kusur.append(f"okunamadı ({type(e).__name__}: {e})")
    S = [s for b in h.bloklar for s in b.sorular]
    h.k_iz = any(s.k for s in S) or rapor_k_izi(R / "denetim" / "olimpiyat")
    toplu_fark(h)
    kor_sonra_degisen(h, zaman, kok)

    # Sınavlar: _Denemeler/*_cevap.md tabloları ve blok minileri; cevaplar bugünkü anahtarla karşılaştırılır.
    # Mol minisinin kör dosyası (olimpiyat_mol_cevaplar.json, anahtarları "1"–"16") okunmaz (profil §15).
    anahtar = {tuple(s.kimlik.split("#")): s.cevap for s in S}
    den = kok / "_Denemeler"
    cevaplar = sorted(den.glob("*_cevap.md")) if den.is_dir() else []
    miniler = sorted(kok.glob("*/mini_deneme_cevap.md"))
    yer, bayat, sahipsiz, goren = 0, 0, 0, Counter()
    for p in cevaplar:
        for _, c, blok, no in re.findall(r"(?m)^\| (\d+) \| ([A-E]) \| ([^|]+?) \| (\d+) \|", oku_metin(p)):
            yer += 1
            k = gorunen.get(blok.strip())
            if k is None:
                sahipsiz += 1
                continue
            goren[(k, no)] += 1
            bayat += anahtar.get((k, no)) != c
    for p in miniler:
        k = p.parent.name
        e = sozluk(oku_json(p.parent / "sorular.json")).get("mini_deneme_eslesme")
        esl = ({str(a): str(v) for a, v in e.items()} if isinstance(e, dict)
               else dict(re.findall(r"(\d+)\s*→\s*(\d+)", yazi(e))))
        m = re.search(r"\*\*Anahtar:\*\*(.+)", oku_metin(p))
        for mno, c in re.findall(r"(\d+)\s*([A-E])", m.group(1) if m else ""):
            yer += 1
            if mno not in esl:
                sahipsiz += 1
                continue
            goren[(k, esl[mno])] += 1
            bayat += anahtar.get((k, esl[mno])) != c
    h.sinavlar = len(cevaplar) + len(miniler)
    h.sinav_notu = f"{len(cevaplar)} deneme, {len(miniler)} blok minisi, {yer} soru yeri"
    if bayat:
        h.sinav_sorun.append(f"{bayat} soru yerinde cevap bugünkü anahtarı tutmuyor")
    if sahipsiz:
        h.sinav_sorun.append(f"{sahipsiz} soru yerinin bloğu ya da havuz numarası bulunamadı")
    tekrar = sum(1 for v in goren.values() if v > 1)
    if tekrar:
        h.sinav_sorun.append(f"{tekrar} soru birden çok sınavda")
    h.pdfler = pdf_bul(R / "olimpiyat", R / "output" / "hat-baski" / "olimpiyat")
    return h


IB_DOSYA = ("havuz.json", "sorular.md", "markscheme.md")
IB_DURUM = {"taslak": "taslak", "codex": "kor", "inceleyici": "incelendi", "onayli": "onayli"}


def ib_sira(kod):
    m = re.match(r"([SR])(\d+)\.(\d+)(.*)", kod)
    return ("SR".index(m[1]), int(m[2]), int(m[3]), m[4]) if m else (9, 0, 0, kod)


def ib_kor(klasor):
    """1. tur {klasör: {no: cevap}}; 2. tur {soru id: cevap}; kararlar {soru id: {pass, reason}}.
    Kimlik anahtarlı dosyada `pass` alanlı kayıt ya da adında KARAR geçen dosyanın kaydı karardır."""
    kor1, kor2, karar = {}, {}, {}
    for p, _ in kor_dosyalari(klasor):
        d = oku_json(p)
        if not isinstance(d, dict) or not d:
            continue
        if all(str(k).startswith("IB-") for k in d):
            karar_dosyasi = "KARAR" in p.name.upper()
            for k, v in d.items():
                if karar_dosyasi or (isinstance(v, dict) and "pass" in v):
                    karar[k] = v
                else:
                    kor2[k] = v
            continue
        for blok, cev in d.items():
            if isinstance(cev, dict):
                for no, v in cev.items():
                    if str(no).strip().isdigit():
                        kor1[(blok, int(no))] = v
    return kor1, kor2, karar


def ib():
    kok = R / "ib" / "kimya"
    h = Hat("ib", "IB Kimya", kor_tanim="kör çözülüp kabul edilen", sinavlar=None, pdf_istendi=None,
            sinav_notu="sınav dosyası yok; kur: python3 standart/araclar/ib_sinav_kur.py (profil §7)",
            anahtarlar=(r"\bIB\b", r"ib/kimya", r"ib_havuz"),
            derle="python3 standart/araclar/ib_havuz.py dogrula ib/kimya/<klasör>/havuz.json")
    dogrula, h.denetim_yok = islev_yukle(R / "standart" / "araclar" / "ib_havuz.py", "dogrula")
    klasorler = [p for p in sorted(kok.iterdir()) if p.is_dir() and p.name[0] not in "._"
                 and any((p / f).is_file() for f in IB_DOSYA)] if kok.is_dir() else []
    kor1, kor2, karar = ib_kor(R / "denetim" / "ib")
    # HB6: ib/sinavlar/ (ib_sinav_kur.py) havuzla karşılaştırılır: bayat, SL'de HL, mock dışı, kör çözülmemiş, harf
    if (R / "ib" / "sinavlar").is_dir():
        sdenetle, _ = islev_yukle(R / "standart" / "araclar" / "ib_sinav_kur.py", "denetle")
        if sdenetle:
            n, sorun = sdenetle()
            if n:
                mock = len(list((R / "ib" / "sinavlar").glob("Mock_*.json")))
                h.sinavlar = n
                h.sinav_notu = f"{mock} Mock kâğıdı, {n - mock} Topic Test"
                h.sinav_sorun += sorun[:5] + ([f"… {len(sorun) - 5} sorun daha (ib_sinav_kur.py --denetle)"] if len(sorun) > 5 else [])
    h.kor_iz = bool(kor1 or kor2)
    desen = acik_desenler()
    kabul_fark, harfsiz = [], []
    for p in klasorler:
        ham = oku_json(p / "havuz.json")
        d = sozluk(ham)
        b = Blok(yazi(d.get("block")) or p.name, f"ib/kimya/{p.name}", hedef=27)
        h.bloklar.append(b)
        if acik_kayitta(b.yol, desen):
            b.not_ = "açık kayıtta"
        b.eksik = [f for f in IB_DOSYA if not (p / f).is_file()]
        try:   # bozuk bir blok hattın raporunu düşürmesin
            if (p / "havuz.json").is_file() and not isinstance(ham, dict) and (ham is not None or not dogrula):
                b.kusur.append("havuz.json okunamadı ya da biçimi bozuk")
            if dogrula and (p / "havuz.json").is_file():
                try:
                    b.kusur += list(dogrula(str(p / "havuz.json"))[1])
                except Exception as e:
                    b.kusur.append(f"dogrula hata verdi ({type(e).__name__})")
            for i, q in enumerate(kayitlar(d.get("items")), 1):
                qid = yazi(q.get("id")) or f"{b.ad}#{i}"
                ek = " ".join([*[o for o in liste(q.get("options")) if isinstance(o, str)],
                               *[yazi(pr.get("prompt")) for pr in kayitlar(q.get("parts"))]])
                s = Soru(qid, b.ad, " ".join([yazi(q.get("stem")), yazi(q.get("stimulus"))]), yazi(q.get("correct")),
                         {"2": "P2"}.get(str(q.get("paper")), str(q.get("paper") or "")), ek=ek,
                         dogru=secili(q.get("options"), q.get("correct")))
                s.durum = IB_DURUM.get(yazi(q.get("status")), "taslak")
                fig = q.get("figure")
                s.gorsel_gerek = isinstance(fig, dict) and fig.get("oncelik") != "iyilestirme"
                s.gorsel_var = isinstance(fig, dict) and gorsel_dosyasi(p, fig.get("dosya"))
                kalite(s, q)
                # 1. tur cevabı 1. sürümün metnine verildi; sürümü artan soruda yalnız 2. tur sayılır.
                surum = q.get("version") if isinstance(q.get("version"), int) else 1
                cev = kor2[qid] if qid in kor2 else (kor1.get((p.name, i)) if surum <= 1 else None)
                if cev is not None:
                    # 1B ve P2 cevabı serbest metin: sonuç durumdan okunur (codex = kabul, taslak = açık bulgu).
                    s.kor = "fark" if s.durum == "taslak" else "tuttu"
                    s.k = any(K_NOT.search(t) for t in metinler([cev, karar.get(qid)]))
                    if s.tur == "1A":
                        hrf = harf_al(cev, "ABCD")
                        s.kor_harf = ",".join(hrf)
                        if not hrf:
                            harfsiz.append(qid)
                        elif hrf != [s.cevap] and s.kor == "tuttu":
                            kabul_fark.append(qid)
                b.sorular.append(s)
        except Exception as e:
            b.kusur.append(f"okunamadı ({type(e).__name__}: {e})")
    h.bloklar.sort(key=lambda b: ib_sira(b.ad))
    if kabul_fark:
        h.notlar.append(f"1A'da kör harfi anahtarı tutmayan ama kabul edilmiş {len(kabul_fark)} soru: "
                        f"{', '.join(kabul_fark)}. Gerekçe denetim raporunda olmalı.")
    if harfsiz:
        h.notlar.append(f"1A'da kör cevabında harf olmayan: {', '.join(harfsiz)}.")
    h.k_iz = any(s.k for b in h.bloklar for s in b.sorular) or rapor_k_izi(R / "denetim" / "ib")
    h.pdfler = pdf_bul(R / "ib")
    belgeli = [b.ad for b in h.bloklar if (R / b.yol / "ders_notu.md").is_file()]
    if len(belgeli) < len(h.bloklar):
        h.notlar.append(f"Ders notu, kartlar ve öğretmen kartı {len(belgeli)}/{len(h.bloklar)} blokta var"
                        + (f" ({', '.join(belgeli)})" if belgeli else "")
                        + ". Diğer bloklarda zorunlu olup olmadığı karar bekliyor (profil §5, §17.1).")
    return h


UNI_DOSYA = ("ders_notu.md", "kartlar.md", "haftalik_plan.md", "cozumlu_problemler.md", "klasik_problemler.md", "sorular.json")


def universite():
    kok, ara = R / "universite" / "kimya", R / "universite" / "araclar"
    h = Hat("universite", "Üniversite Kimyası", pdf_istendi=True,  # kullanıcı kararı 10.12.2026: PDF de çıkacak (universite/pdf/)
            anahtarlar=(r"üniversite", r"universite/", r"\bTUS\b"),
            derle="python3 universite/araclar/blok_derle.py universite/kimya/<Klasor> (sorular.md ve cevap_anahtari.md'yi yeniden yazar)")
    dersler = sozluk(ast_degisken(ara / "sinav_kur.py", "DERSLER"))
    if not dersler:
        h.notlar.append("sinav_kur.py'deki DERSLER okunamadı; bölümler klasörden alındı.")
    plan = []
    for ders, deger in dersler.items():
        try:
            plan += [(ders, t[0]) for t in deger[0] if isinstance(t[0], str)]
        except (TypeError, IndexError, KeyError):
            h.notlar.append(f"sinav_kur.py DERSLER'deki {ders} satırı okunamadı.")
    planli = {k for _, k in plan}
    varolan = sorted(p.name for p in kok.iterdir() if p.is_dir() and not p.name.startswith(".")) if kok.is_dir() else []
    plan += [("", k) for k in varolan if k not in planli]
    kodlar = {d for d in dersler if d != "TUS"} | {m.group(1) for k in varolan if (m := re.match(r"([A-Z]{2,4}\d)_", k))}
    if kodlar:   # günlükte ders kodu geçen kayıt da hatta değer (FK2 gibi yeni dersler dahil)
        h.anahtarlar += (r"\b(" + "|".join(sorted(kodlar)) + r")\b",)
    denetle, h.denetim_yok = islev_yukle(ara / "blok_derle.py", "denetle")
    kor, zaman = kor_klasorlu(R / "denetim" / "universite", {k for _, k in plan})
    karar = kararlar_oku(R / "denetim" / "universite", {k for _, k in plan})
    h.kor_iz = bool(kor)
    desen = acik_desenler()
    ham_q, ders_tam = {}, {}
    for ders, k in plan:
        d = kok / k
        ham = oku_json(d / "sorular.json")
        veri = sozluk(ham)
        ders = yazi(veri.get("ders")) or ders
        b = Blok(k if not ders or k.startswith(ders + "_") else f"{ders} · {k}", f"universite/kimya/{k}", hedef=35)
        h.bloklar.append(b)
        acik = acik_kayitta(b.yol, desen)
        if not d.is_dir():
            b.eksik, b.not_ = ["klasör"], "yazılıyor" if acik else "başlanmadı"
        else:
            b.eksik = [f for f in UNI_DOSYA if not (d / f).is_file() and not (k.startswith("TUS_") and f == "klasik_problemler.md")]
            b.not_ = ("yazılıyor" if acik else "yarım") if ham is None else ("açık kayıtta" if acik else "")
        try:   # bozuk bir blok hattın raporunu düşürmesin
            if ham is not None and not isinstance(ham, dict):
                b.kusur.append("sorular.json biçimi bozuk")
            if denetle and ham is not None:
                try:
                    b.kusur += [x for x in denetle(d)[0] if not x.startswith("eksik dosya")]
                except Exception as e:
                    b.kusur.append(f"denetle hata verdi ({type(e).__name__})")
            for q in kayitlar(veri.get("sorular")):
                s = Soru(f"{k}#{q.get('no')}", b.ad, yazi(q.get("kok")), yazi(q.get("cevap")), "ÇS", ek=siklar(q),
                         dogru=secili(q.get("secenekler"), q.get("cevap")))
                s.gorsel_gerek = bool(q.get("gorsel_tarifi") or q.get("cizim"))
                s.gorsel_var = gorsel_dosyasi(d, q.get("gorsel"))
                kalite(s, q)
                a = (k, str(q.get("no")))
                kor_isle(s, kor.get(a), surum_al(q), karar.get(a))
                s.durum = "kor" if s.kor == "tuttu" else "taslak"
                b.sorular.append(s)
                if isinstance(q.get("no"), (int, str)):
                    ham_q[(k, q.get("no"))] = q
            for q in kayitlar(veri.get("kopru")):
                s = Soru(f"{k}#K{q.get('no')}", b.ad, yazi(q.get("kok")), yazi(q.get("cevap")), "köprü", ek=siklar(q),
                         dogru=secili(q.get("secenekler"), q.get("cevap")))
                a = (k, f"K{q.get('no')}")
                kor_isle(s, kor.get(a), surum_al(q), karar.get(a))
                s.durum = "kor" if s.kor == "tuttu" else "taslak"
                b.sorular.append(s)
        except Exception as e:
            b.kusur.append(f"okunamadı ({type(e).__name__}: {e})")
        if k.startswith("TUS_") and ham is not None:   # TUS: 30 ÇS + 0–5 köprü
            b.hedef = 30 + len(kayitlar(veri.get("kopru")))
        tam = not b.eksik and not b.kusur and len(b.sorular) == b.hedef
        ders_tam[ders] = ders_tam.get(ders, True) and tam
    h.k_iz = any(s.k for b in h.bloklar for s in b.sorular) or rapor_k_izi(R / "denetim" / "universite")
    toplu_fark(h)
    kor_sonra_degisen(h, zaman, kok)

    # Sınavlar soruların kopyasını taşır: kök, şık ve cevap bugünkü bölümle karşılaştırılır.
    sk = R / "universite" / "sinavlar"
    jsonlar = sorted(sk.glob("*.json")) if sk.is_dir() else []
    yer, bayat, ders_say, goren = 0, 0, Counter(), defaultdict(set)
    for p in jsonlar:
        sn = sozluk(oku_json(p))
        ders_ = yazi(sn.get("ders")) or "?"
        ders_say[ders_] += 1
        for q in kayitlar(sn.get("sorular")):
            yer += 1
            a = (q.get("_klasor"), q.get("no"))
            cur = ham_q.get(a) if all(isinstance(x, (int, str)) for x in a) else None
            if cur is not None:
                goren[a].add((ders_, yazi(sn.get("fakulte")), yazi(sn.get("tur"))))
            bayat += cur is None or any(cur.get(x) != q.get(x) for x in ("kok", "secenekler", "cevap"))
    h.sinavlar = len(jsonlar)
    # Aynı ders ve fakültenin vize ve finalinde aynı ÇS: profil §7'ye göre izinli, bilgi olarak sayılır.
    ayni = sum(1 for v in goren.values() if any(n > 1 for n in Counter((d, f) for d, f, _ in v).values()))
    arasi = sum(1 for v in goren.values() if len({f for _, f, _ in v}) > 1)
    parca = [", ".join(f"{d} {n}" for d, n in ders_say.items())] if ders_say else []
    parca.append(f"{yer} ÇS yeri")
    if arasi:
        parca.append(f"{arasi} ÇS birden çok fakültenin sınavında")
    h.sinav_notu = "; ".join(parca)
    if bayat:
        h.sinav_sorun.append(f"{bayat} soru yeri bölümdeki bugünkü soruyla aynı değil (sınavı yeniden kur)")
    if ayni:   # kullanıcı kararı (09.12.2026): izinli, yalnız bilgi (profil §7)
        parca.append(f"{ayni} ÇS aynı ders ve fakültenin vize ve finalinde (izinli, profil §7)")
        h.sinav_notu = "; ".join(parca)
    sinavsiz = sorted(d for d, t in ders_tam.items() if d and t and d not in ders_say)
    if sinavsiz:
        h.sinav_sorun.append(f"bölümleri tamam ama sınavı olmayan ders: {', '.join(sinavsiz)}")
    h.pdfler = pdf_bul(R / "universite")
    return h


HATLAR = {"olimpiyat": olimpiyat, "ib": ib, "universite": universite}


# ---------------------------------------------------------------- ortak ölçümler

_TR = str.maketrans("İIÂÎÛ", "iıâîû")
_SIMGE = set("₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻°Δ")
_BIRIM = {"cm", "dm", "m", "mm", "nm", "mol", "s", "g", "kg", "mg", "J", "kJ", "L", "mL", "K", "Pa", "kPa",
          "atm", "mmHg", "°C", "min", "h", "M"}
_YER_TUTUCU = {"II", "III", "IV", "VI", "VII", "VIII"}   # öncül numaraları
_GENEL = {"artar", "azalır", "azalir", "değişmez", "degismez", "değişir", "hepsi", "hiçbiri", "hicbiri",
          "doğru", "yanlış", "eşit", "aynı", "yalnız"}
_US = re.compile(r"[×x·]\s*10\s*[⁻⁺−-]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+")


def _ad(t):
    """Büyük harfle başlayan adı küçültür ("2-Büten" → "2-büten"); formül (NaCl, CO, Cl) aynı kalır."""
    return re.sub(r"[A-ZÇĞİÖŞÜ][a-zçğıöşüâîû]{2,}", lambda m: m.group(0).translate(_TR).lower(), t)


def belirtecler(s, birim_veri=False):
    """(kelime kümesi, veri kümesi). Kelimeler sorunun kalıbını, veri (sayı, formül, simge) içeriğini verir.
    Birim kökte veri sayılmaz; şıklarda sayılır (birimi soran soru)."""
    s = re.sub(r"<[^>]+>|\\[a-zA-Z]+|[{}_^$*|]", " ", s or "")
    kel, veri = set(), set()
    for t in s.split():
        t = re.split(r"['’]", t.strip(".,;:?!\"“”()[]"))[0]   # "AgCl'nin" → "AgCl"
        if not t:
            continue
        if re.fullmatch(r"[−-]?\d+(?:[.,]\d+)?", t):              # 0,10 ile 0,100 aynı sayı
            veri.add("%g" % float(t.replace(",", ".").replace("−", "-")))
        elif t in _YER_TUTUCU or (not birim_veri and re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]", "", t) in _BIRIM):
            continue                                            # öncül numarası ya da birim: veri değil
        elif any(c.isdigit() or c in _SIMGE for c in t) or sum(c.isupper() for c in t) >= 2:
            veri.add(_ad(t))                                    # tek harf (X, Y, K) yer tutucudur, veri sayılmaz
        else:
            kel.update(w for w in re.findall(r"[a-zçğıöşüâîû]+", t.translate(_TR).lower()) if len(w) > 2)
    return frozenset(kel), frozenset(veri)


def jaccard(a, b):
    return len(a & b) / len(a | b) if a or b else 0.0


def _anlamli(sayi):
    """Anlamlı basamak sayısı: 6,98 → 3; 20,0 → 1; 0,10 → 1."""
    try:
        g = "%g" % float(sayi.replace(",", "."))
    except ValueError:
        return 0
    return len(re.sub(r"\D", "", g.split("e")[0]).strip("0"))


def cevap_izi(s):
    """(iz, cevap verisi). İz doğru seçeneğin boşluksuz, küçük harfli metnidir; özgül değilse boş.
    Özgül: en az 3 anlamlı basamaklı sayı (2,87; −183; 1,8×10⁻⁵), formül ya da simgeli metin
    ([Ar]3d⁵, Zn²⁺, sp², sp², sp), en az 5 harfli ad ya da söz (glisin, katılma). Özgül değil: küçük ya da
    yuvarlak sayı (20,0; +6; 2:1), öncül (I ve II), genel söz (artar, değişmez). Cevap verisi: doğru seçeneğin
    1–2 basamaklı tam sayı dışındaki verisi (ters problemi tanımak için)."""
    v = (s.dogru or "").strip().rstrip(".").replace("−", "-")
    veri = frozenset(t for t in belirtecler(v)[1] if not re.fullmatch(r"-?\d{1,2}", t))
    iz = re.sub(r"\s+", "", v).translate(_TR).lower()
    if not iz or re.fullmatch(r"(?:yalnız|yalniz|ve|ile|[ıivx]+|[,;/]|hepsi|hiçbiri)+", iz):
        return "", veri
    sade = _US.sub(" ", v)
    parca = [p for p in re.split(r"[\s/·()\[\]]+", re.sub(r"[\d.,:;+\-%]", " ", sade)) if p]
    if all(re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]", "", p) in _BIRIM for p in parca):          # sayısal (birimli olabilir)
        basamak = sum(_anlamli(x) for x in re.findall(r"\d+(?:[.,]\d+)?", sade)) + bool(_US.search(v))
        return (iz if basamak >= 3 else ""), veri
    if re.fullmatch(r"[a-zçğıöşüâîû'’\-]+", iz):                                  # ad ya da söz
        return (iz if len(re.sub(r"[^a-zçğıöşüâîû]", "", iz)) >= 5 and iz not in _GENEL else ""), veri
    return iz, veri                                                                 # formül, simge, karışık


def benzer(x, y):
    """İki soru aynı mı: (karar, kalıp benzerliği, veri benzerliği). Benzerlik Jaccard'dır; veri benzerliği
    kök ve şıkların verisi birlikte ölçülür. x, y: (kelimeler, kök verisi, şık verisi, cevap izi, cevap verisi).
    Kelimeler kökten ve şıklardan gelir; birim (kökte) ve yer tutucu harf veri sayılmaz. Aynı sayılır:
    0. Doğru seçenek aynı ve özgül (cevap_izi), üstelik şık verisi aynı (en az 2 öğe, ≥ 0,75) ya da, kökler
       ayrı veri taşımıyorsa (ΔH ile ΔS), kalıp ≥ 0,4 ya da kök verisinin en az 2 öğesi ortak (≥ 0,5).
    1. Kök verisi aynı (en az 3 öğe, ≥ 0,75) ve biraz ortak kalıp (≥ 0,35): aynı problem, başka sözle.
       İki doğru cevap da özgül ve farklıysa, biri diğerinin kökünde veri değilse (ters problem değilse)
       kalıp ≥ 0,6 gerekir: aynı veriyle başka nicelik soran kardeş soru tekrar sayılmaz.
    2. Şık takımı aynı (en az 3 öğe, ≥ 0,8; yalnız tam sayılar değil) ve kalıp ≥ 0,6: aynı soru.
    3. Kalıp aynı (≥ 0,85) ve kök ile şıkların verisi çoğunlukla aynı (≥ 0,6): aynı soru.
    4. Hiç veri yoksa kalıp ≥ 0,9 yeter."""
    (wa, ka, sa, ia, ca), (wb, kb, sb, ib, cb) = x, y
    jw = jaccard(wa, wb)
    ta, tb = ka | sa, kb | sb
    jt = jaccard(ta, tb)
    if ia and ia == ib:
        if len(sa | sb) >= 2 and jaccard(sa, sb) >= 0.75:
            return True, jw, jt
        kok_ayri = ka and kb and not ka & kb         # kökler başka nicelik soruyor (ΔH ile ΔS)
        if not kok_ayri and (jw >= 0.4 or (len(ka & kb) >= 2 and jaccard(ka, kb) >= 0.5)):
            return True, jw, jt
    ters = bool(ca & kb or cb & ka)
    esik = 0.6 if ia and ib and ia != ib and not ters else 0.35
    if len(ka | kb) >= 3 and jaccard(ka, kb) >= 0.75 and jw >= esik:
        return True, jw, jt
    if (len(sa | sb) >= 3 and jaccard(sa, sb) >= 0.8 and jw >= 0.6
            and any(not re.fullmatch(r"-?\d+", v) for v in sa | sb)):
        return True, jw, jt
    if len(ta | tb) <= 1:
        return jw >= 0.9, jw, jt
    return jw >= 0.85 and jt >= 0.6, jw, jt


def tekrarlar(sorular):
    """Aynı soru ya da aynı problemi başka sözle soran soru çiftleri: [(kalıp, veri, a, b)].
    Hatta 8'den çok soruda doğru cevap olan iz genel sayılır ve kural 0'a girmez."""
    hazir = []
    for s in sorular:
        w1, c1 = belirtecler(s.metin)
        w2, c2 = belirtecler(s.ek, birim_veri=True)
        if len(w1 | w2) + len(c1 | c2) >= 5:
            hazir.append((s, [w1 | w2, c1, c2, *cevap_izi(s)]))
    sayac = Counter(x[3] for _, x in hazir if x[3])
    for _, x in hazir:
        if sayac[x[3]] > 8:
            x[3] = ""
    hazir.sort(key=lambda h: len(h[1][0]))
    ciftler = []
    for i, (a, xa) in enumerate(hazir):
        kisa = False
        for b, xb in hazir[i + 1:]:
            if not kisa and len(xa[0]) < 0.35 * len(xb[0]):
                if not xa[3]:
                    break              # bundan sonra kalıp benzerliği 0,35'e ulaşamaz
                kisa = True            # yalnız aynı cevap izli sorular kalır (kural 0)
            if kisa and xb[3] != xa[3]:
                continue
            ayni, jw, jc = benzer(xa, xb)
            if ayni:
                ciftler.append((round(jw, 2), round(jc, 2), a, b))
    return sorted(ciftler, key=lambda c: (-(c[0] + c[1]), c[2].kimlik))


def sorun_ozeti(b):
    parca = [b.not_] if b.not_ else []
    if b.eksik:
        parca.append("eksik: " + ", ".join(b.eksik))
    if b.kusur:
        parca.append(b.kusur[0] + (f" (+{len(b.kusur) - 1})" if len(b.kusur) > 1 else ""))
    if b.hedef and len(b.sorular) != b.hedef and not b.eksik:
        parca.append(f"{len(b.sorular)}/{b.hedef} soru")
    return "; ".join(parca)


def sorunlu(b):
    return bool(b.eksik or b.kusur or (b.hedef and len(b.sorular) != b.hedef))


def tekrar_bul(h):
    """Tekrar şüphesi olan çiftler, kabul edilenler çıkarılmış: (çiftler, kabul edilen çift sayısı).
    Kabul dosyası: standart/brans/<hat>/tekrar_kabul.txt, satır başına `A ~ B | gerekçe`; // yorumdur."""
    kabul = set()
    yol = R / "standart" / "brans" / h.ad / "tekrar_kabul.txt"
    if yol.is_file():
        for satir in oku_metin(yol, bom=True).splitlines():
            cift = satir.split("|", 1)[0]
            if "~" in cift and not satir.lstrip().startswith("//"):
                kabul.add(frozenset(x.strip() for x in cift.split("~", 1)))
    hepsi = tekrarlar([s for b in h.bloklar for s in b.sorular])
    kalan = [c for c in hepsi if frozenset((c[2].kimlik, c[3].kimlik)) not in kabul]
    return kalan, len(hepsi) - len(kalan)


def kalite(s, q):
    """HK1–HK4 ölçümü: dizgi kusuru, görselli, tablolu (Hat_Kalite_Standardi.md)."""
    try:
        import hat_dizgi
        s.dizgi = sum(hat_dizgi.kusurlar(q).values())
    except Exception:
        s.dizgi = 0
    fig = q.get("figure")
    s.gorselli = bool(q.get("cizim") or q.get("gorsel") or q.get("gorsel_tarifi") or (isinstance(fig, dict) and fig))
    s.tablolu = bool(q.get("tablo")) or yazi(q.get("uyaran")) == "veri tablosu" or bool(q.get("stimulus"))


# HK4: kaynak analizinden ders bloğu tabanı (Hat_Kalite_Standardi HK4, 10.12.2026).
# (önek, görselli en az, görselli+tablolu en az); ilk eşleşen önek kullanılır, özel önek önce.
HK4 = [
    # TUS
    ("TUS_ANAT", .60, .60), ("TUS_HIST", .50, .50), ("TUS_PAT", .25, .35), ("TUS_FIZ", .25, .30),
    ("TUS_MIK", .20, .30), ("TUS_FAR", .12, .17), ("TUS_DAH", .15, .30), ("TUS_PED", .15, .25),
    ("TUS_CER", .15, .25), ("TUS_KD", .20, .20), ("TUS_", .15, .25),
    # Üniversite kimyası
    ("ORG1_Stereo", .70, .70), ("ORG1", .60, .60), ("ORG2_NMR", .60, .65), ("ORG2_Spektroskopi", .60, .65),
    ("ORG2", .50, .55), ("AK2_Kromatografi", .30, .40), ("EA_GC", .30, .40), ("EA_NMR", .40, .45),
    ("EA_Luminesans", .40, .45), ("AK1", .12, .27), ("AK2", .25, .37), ("EA_", .25, .37),
    ("FK1_Faz", .40, .45), ("FK1", .20, .32), ("FK2", .20, .32), ("AN1_Simetri", .50, .50),
    ("AN1", .35, .43), ("AN2", .35, .43), ("BK_", .20, .28), ("KK_", .20, .25),
    # IB
    ("S1.1", .40, .50), ("S1.2", .35, .45), ("S1.3", .45, .50), ("S1.4", .20, .32), ("S1.5", .20, .32),
    ("S2.", .45, .55), ("S3.1", .40, .60), ("S3.2", .70, .75), ("R1.", .35, .50), ("R2.1", .05, .20),
    ("R2.2", .55, .75), ("R2.3", .25, .45), ("R3.1", .30, .40), ("R3.2", .35, .50), ("R3.3", .50, .55),
    ("R3.4", .50, .55),
    # Olimpiyat
    ("Stereokimya", .80, .80), ("Organik_Tepkimeler", .80, .80), ("Adlandirma", .55, .55),
    ("Atom_", .12, .12), ("Bag_", .12, .12), ("MO_", .12, .12), ("Koordinasyon_", .12, .12), ("Kati_Hal", .12, .12),
    ("Mol_", .07, .07), ("Redoks_", .07, .07), ("Cekirdek_", .07, .07),
    ("Gazlar", .10, .10), ("Cozeltiler_", .10, .10), ("Termokimya", .10, .10), ("Kinetik", .10, .10),
    ("Denge", .10, .10), ("Asit_Baz", .10, .10), ("Cozunurluk", .10, .10),
]


def hk4_hedef(blok):
    return next(((g, gt) for on, g, gt in HK4 if blok.startswith(on)), (.12, .20))  # öneksiz: GK1/GK2


def olcut(h, ciftler, kabul=0):
    """HB1–HB9: (kod, işaret, açıklama, sıradaki iş). İşaret: ✓ tamam, ✗ eksik, ? bilinmiyor ya da karar bekliyor."""
    S = [s for b in h.bloklar for s in b.sorular]
    n = len(S)
    say = {d: sum(1 for s in S if s.durum == d) for d in DURUMLAR}
    out = []

    kotu = [b for b in h.bloklar if sorunlu(b)]
    bekleyen = [b for b in kotu if b.not_ in ("yazılıyor", "açık kayıtta")]
    ac = f"{len(h.bloklar) - len(kotu)}/{len(h.bloklar)} blok derlemeden geçti"
    if kotu:
        ac += "; sorunlu: " + ", ".join(f"{b.ad} ({sorun_ozeti(b)})" for b in kotu[:6]) + (" …" if len(kotu) > 6 else "")
    if bekleyen:
        ac += f". {len(bekleyen)} blok başka bir oturumun açık kaydında; ona dokunma"
    if h.denetim_yok:
        ac += f". Derleme denetimi yapılamadı: {h.denetim_yok}"
    if kotu and len(bekleyen) < len(kotu):
        is_ = f"sorunlu blokları düzelt ya da doldur, sonra derle: {h.derle}"
    elif h.denetim_yok:
        is_ = "betik yüklenemedi (başka bir oturum yazıyor olabilir); o iş bitince yeniden çalıştır"
    else:
        is_ = ""
    out.append(("HB1", "✗" if kotu else "?" if h.denetim_yok else "✓", ac, is_))

    out.append(("HB2", "✗" if ciftler else "✓",
                (f"{len(ciftler)} tekrar şüphesi (liste: --tekrar)" if ciftler else "tekrar şüphesi yok")
                + (f"; {kabul} çift tekrar sayılmadı (tekrar_kabul.txt)" if kabul else ""),
                "tekrar şüphelerini oku; gerçek tekrarı yeniden yaz, tekrar olmayanı gerekçesiyle "
                f"standart/brans/{h.ad}/tekrar_kabul.txt'ye yaz (--tekrar)"))

    tuttu = sum(1 for s in S if s.kor == "tuttu")
    fark = sum(1 for s in S if s.kor == "fark")
    if not h.kor_iz:
        out.append(("HB3", "✗", "kör çözüm kaydı yok", "cevapsız paketi hazırla, günlüğe Haber: Codex (katalog §5.1)"))
    else:
        out.append(("HB3", "✓" if n and tuttu == n else "✗",
                    f"{h.kor_tanim} {tuttu}/{n}, farklı {fark}" + (" (liste: --fark)" if fark else "")
                    + f", çözülmemiş {n - tuttu - fark}",
                    "farkları işle (katalog §5.2), çözülmeyenleri kör çözdür"))

    kli = sum(1 for s in S if s.k)
    if kli:
        out.append(("HB4", "✗", f"{kli} soruda kimyasız çözüm (K) notu", "K notlu soruları yeniden yaz"))
    elif not h.k_iz:
        out.append(("HB4", "?", "kör çözümde K arandığına dair kayıt yok", "kör çözümde kimyasız çözümü (K) de aratmak"))
    else:
        out.append(("HB4", "✓", "K notu yok", ""))

    gg = [s for s in S if s.gorsel_gerek]
    gv = sum(1 for s in gg if s.gorsel_var)
    out.append(("HB5", "✓" if gv == len(gg) else "✗", f"gerekli görsel {gv}/{len(gg)}", "eksik görselleri Codex'e çizdir"))

    if h.sinavlar is None:
        out.append(("HB6", "?", h.sinav_notu or "sınav dosyası izi yok", "sınavların FeWrite'ta kurulup kurulmayacağını sor"))
    else:
        out.append(("HB6", "✓" if h.sinavlar and not h.sinav_sorun else "✗",
                    f"{h.sinavlar} sınav" + (f" ({h.sinav_notu})" if h.sinav_notu else "")
                    + "".join(f"; {x}" for x in h.sinav_sorun),
                    "sınavları hattın kurucusuyla yeniden kur (profil §14)"))

    out.append(("HB7", "✓" if n and say["onayli"] == n else "✗",
                f"taslak {say['taslak']}, kör çözüldü {say['kor']}, incelendi {say['incelendi']}, onaylı {say['onayli']}",
                "kör çözülenleri incelet, kullanıcı onayına sun"))

    if h.pdfler:
        out.append(("HB8", "✓", f"{len(h.pdfler)} PDF (denetim kaydına ayrıca bak)", ""))
    elif h.pdf_istendi is None:
        out.append(("HB8", "?", "PDF istenip istenmeyeceği karar bekliyor", "PDF kararını kullanıcıya sor"))
    else:
        out.append(("HB8", "✗", "PDF yok", "onaydan sonra Codex'e DZ11 PDF istemi"))

    dz = [s for s in S if s.dizgi]
    out.append(("HB10", "✗" if dz else "✓", f"dizgi kusurlu soru {len(dz)}" + (f" (ör. {', '.join(s.kimlik for s in dz[:4])})" if dz else ""),
                "python3 standart/araclar/hat_dizgi.py duzelt <klasör>; kalanı elle (Hat_Kalite_Standardi HK1–HK2)"))
    eksik_b, gtop = [], 0
    for b in h.bloklar:
        q = b.sorular
        if not q:
            continue
        g = sum(1 for s in q if s.gorselli); gt = sum(1 for s in q if s.gorselli or s.tablolu); gtop += g
        hg, hgt = hk4_hedef(b.ad)
        if g < hg * len(q) - 1e-9 or gt < hgt * len(q) - 1e-9:
            eksik_b.append((b.ad, g, len(q), hg))
    nS = len(S) or 1
    out.append(("HB11", "✗" if eksik_b else "✓",
                f"görselli soru {gtop}/{len(S)} (%{100 * gtop // nS}); hedefin altında {len(eksik_b)}/{len([b for b in h.bloklar if b.sorular])} blok"
                + (" (ör. " + ", ".join(f"{a} {g}/{n}, hedef %{int(hg * 100)}" for a, g, n, hg in eksik_b[:3]) + ")" if eksik_b else ""),
                "sözel soruları görselliye çevir, `cizim` yaz, Codex'e çizdir (Hat_Kalite_Standardi HK3, HK4, HK7)"))

    acik = acik_kayitlar(h.anahtarlar)
    out.append(("HB9", "✗" if acik else "✓", f"{len(acik)} açık kayıt" + "".join(f"\n      · {a}" for a in acik),
                "açık kayıtların sahibine sor ya da kendi kaydını kapat"))
    return out


# ---------------------------------------------------------------- çıktı

def soru_ozeti(S):
    t = Counter(s.tur for s in S)
    return f"{len(S)} soru" + (f" ({', '.join(f'{k} {v}' for k, v in t.items())})" if len(t) > 1 else "")


def tablo(h):
    satirlar = [("Blok", "Soru", "Derleme", "Kör çözüm", "Görsel", "taslak/kör/inc/onaylı")]
    for b in h.bloklar:
        S = b.sorular
        n = len(S)
        soru = f"{n}" + (f"/{b.hedef}" if b.hedef and n != b.hedef else "")
        der = (f"eksik {len(b.eksik)}" if b.eksik else f"kusur {len(b.kusur)}" if b.kusur
               else "sayı" if b.hedef and n != b.hedef else "denetlenmedi" if h.denetim_yok else "GEÇTİ")
        kor = f"{sum(1 for s in S if s.kor == 'tuttu')}/{n}" if n else "-"
        fk = sum(1 for s in S if s.kor == "fark")
        bos = sum(1 for s in S if not s.kor) if h.kor_iz and any(s.kor for s in S) else 0
        kor += f" ({', '.join(x for x in (f'{fk} fark' if fk else '', f'{bos} boş' if bos else '') if x)})" if fk or bos else ""
        gg = [s for s in S if s.gorsel_gerek]
        gor = f"{sum(1 for s in gg if s.gorsel_var)}/{len(gg)}" if gg else "-"
        dur = "/".join(str(sum(1 for s in S if s.durum == d)) for d in DURUMLAR)
        satirlar.append((b.ad + (f" ({b.not_})" if b.not_ else ""), soru, der, kor, gor, dur))
    gen = [max(len(r[i]) for r in satirlar) for i in range(6)]
    return "\n".join("  ".join(c.ljust(gen[i]) if i == 0 else c.rjust(gen[i]) for i, c in enumerate(r))
                     for r in satirlar)


def fark_listesi(b):
    """Kör cevabı anahtarı tutmayan sorular: [(kimlik, kör harf, anahtar, tür)]. IB'de durumu taslak olan
    (açık bulgulu) sorulardır; 1B ve P2'de harf yoktur."""
    return [(s.kimlik, s.kor_harf, s.cevap, s.tur) for s in b.sorular if s.kor == "fark"]


def ozet_satiri(h, olc):
    S = [s for b in h.bloklar for s in b.sorular]
    eksik = [k for k, i, _, _ in olc if i == "✗"]
    belirsiz = [k for k, i, _, _ in olc if i == "?"]
    sira = next(((k, s) for k, i, _, s in olc if i != "✓" and s), None)
    return (f"{h.baslik}: {len(h.bloklar)} blok, {soru_ozeti(S)}; kör çözüm "
            f"{sum(1 for s in S if s.kor == 'tuttu')}/{len(S)}; onaylı {sum(1 for s in S if s.durum == 'onayli')}; "
            f"eksik: {', '.join(eksik) or 'yok'}" + (f"; belirsiz ya da karar bekliyor: {', '.join(belirsiz)}" if belirsiz else "")
            + (f"\n  sıradaki iş: {sira[0]}: {sira[1]}" if sira else ""))


def durum(ad, tekrar_listesi=False, fark_goster=False, js=False):
    h = HATLAR[ad]()
    S = [s for b in h.bloklar for s in b.sorular]
    ciftler, kabul = tekrar_bul(h)
    olc = olcut(h, ciftler, kabul)
    if js:
        return {"hat": h.ad, "baslik": h.baslik, "bloklar": [
                    {"ad": b.ad, "yol": b.yol, "soru": len(b.sorular), "hedef": b.hedef, "eksik": b.eksik,
                     "kusur": b.kusur, "not": b.not_,
                     "durum": {d: sum(1 for s in b.sorular if s.durum == d) for d in DURUMLAR},
                     "kor_tuttu": sum(1 for s in b.sorular if s.kor == "tuttu"),
                     "kor_fark": sum(1 for s in b.sorular if s.kor == "fark"),
                     "fark": [{"kimlik": k, "kor": c, "anahtar": a, "tur": t} for k, c, a, t in fark_listesi(b)],
                     "k_notu": [s.kimlik for s in b.sorular if s.k],
                     "gorsel_gerek": sum(1 for s in b.sorular if s.gorsel_gerek),
                     "gorsel_var": sum(1 for s in b.sorular if s.gorsel_gerek and s.gorsel_var)}
                    for b in h.bloklar],
                "olcut": [{"kod": k, "isaret": i, "aciklama": a, "is": s} for k, i, a, s in olc],
                "tekrar": [{"kelime": jw, "veri": jc, "a": a.kimlik, "b": b.kimlik} for jw, jc, a, b in ciftler],
                "pdfler": h.pdfler, "notlar": h.notlar}
    print(f"{h.baslik} · {len(h.bloklar)} blok · {soru_ozeti(S)}\n")
    print(tablo(h))
    print("\nBitti ölçütü (Hat_Motoru_Katalogu.md §10)")
    for k, i, a, _ in olc:
        print(f"  {i} {k} {a}")
    if tekrar_listesi and ciftler:
        print("\nAynı ya da aynı problemi soran sorular (kelime/veri benzerliği, 0–1)")
        for jw, jc, a, b in ciftler[:60]:
            print(f"  {jw:.2f}/{jc:.2f} {a.kimlik} ~ {b.kimlik}")
        if len(ciftler) > 60:
            print(f"  … ve {len(ciftler) - 60} çift daha (hepsi: --json)")
    if fark_goster:
        farklar = [(b.ad, fark_listesi(b)) for b in h.bloklar]
        farklar = [(ad, f) for ad, f in farklar if f]
        if not farklar:
            print("\nKör cevabı anahtarı tutmayan soru yok.")
        elif h.ad == "ib":
            print("\nAçık bulgulu sorular (durumu taslak; 1A'da kör/anahtar harfi)")
        else:
            print("\nKör cevabı anahtarı tutmayan sorular (kör/anahtar; yok: doğru şık yok dedi)")
        for ad, f in farklar:
            print(f"  {ad}: " + ", ".join(f"{k.rsplit('#', 1)[-1]} " + (f"{c or '—'}/{a}" if a and len(a) == 1 else t)
                                          for k, c, a, t in f))
    for n_ in h.notlar:
        print(f"\nNot: {n_}")
    sira = next(((k, s) for k, i, _, s in olc if i != "✓" and s), None)
    print(f"\nSıradaki iş: {sira[0]}: {sira[1]}" if sira else "\nBitti ölçütünün hepsi tamam.")
    return None


SECENEKLER = ("--json", "--tekrar", "--fark")


def main(argv):
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    bayrak = {a for a in argv if a.startswith("--")}
    arg = [a for a in argv if not a.startswith("--")]
    if not arg or arg[0] != "durum" or len(arg) > 2:
        sys.exit(__doc__)
    if len(arg) == 2 and arg[1] not in HATLAR:
        sys.exit(f"Bilinmeyen hat: {arg[1]}. Hatlar: {', '.join(HATLAR)}.")
    if bayrak - set(SECENEKLER):
        sys.exit(f"Bilinmeyen seçenek: {', '.join(sorted(bayrak - set(SECENEKLER)))}. Seçenekler: {', '.join(SECENEKLER)}.")
    js = "--json" in bayrak
    if len(arg) == 2:
        r = durum(arg[1], "--tekrar" in bayrak, "--fark" in bayrak, js)
        if js:
            print(json.dumps(r, ensure_ascii=False, indent=1))
        return 0
    hepsi, hata = [], False
    for ad, f in HATLAR.items():
        try:   # bir hattın okunamaması diğerlerini durdurmasın
            h = f()
            olc = olcut(h, *tekrar_bul(h))
            satir = ozet_satiri(h, olc)
        except Exception as e:
            hata = True
            hepsi.append({"hat": ad, "hata": f"{type(e).__name__}: {e}"}) if js else print(f"{ad}: okunamadı ({type(e).__name__}: {e})")
            continue
        hepsi.append({"hat": ad, "ozet": satir}) if js else print(satir)
    if js:
        print(json.dumps(hepsi, ensure_ascii=False, indent=1))
    return 2 if hata else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
