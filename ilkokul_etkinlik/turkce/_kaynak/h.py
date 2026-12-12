"""Türkçe 3-4 etkinlik JSON yazıcısı (kısa yazım yardımcıları).
Kullanım: python3 t3_01.py  → ilkokul_etkinlik/turkce/<sinif>/<KOD>_E1.json yazar, --bas ile PDF de basar.
"""
import json, subprocess, sys
from pathlib import Path

KOK = Path("/mnt/project-files/ilkokul_etkinlik")
GOR = Path("/mnt/project-files/gorseller/turkce")
_KAZ = None


def I(s):
    """'3/T.O.3.2/V05' → tam yol (varlığı denetlenir)."""
    g, k, v = s.split("/")
    p = GOR / g / k / f"{k}_{v}.png"
    if not p.exists():
        raise SystemExit(f"GÖRSEL YOK: {p}")
    return str(p)


def kazanim(sinif, kod):
    global _KAZ
    if _KAZ is None:
        _KAZ = json.load(open("/mnt/project-files/ilkokul_havuz/kazanimlar/ilkokul_kazanimlar_2026-27.json"))
    for h in _KAZ[f"Turkce_{sinif}"]["haftalar"]:
        for c in h["ciktilar"]:
            if c["kod"] == kod:
                return c["metin"]
    raise SystemExit(f"kazanım yok: {kod}")


def _g(d, gen, ikon, rozet, gorsel_ekle=None):
    if gorsel_ekle:
        d["gorsel"] = I(gorsel_ekle[0]); d["gyuk"] = gorsel_ekle[1]
        if len(gorsel_ekle) > 2: d["kirp"] = gorsel_ekle[2]
    if gen != "tam": d["genislik"] = gen
    if ikon: d["ikon"] = ikon
    if rozet: d["rozet"] = rozet
    return d


def resim(yon, img, cevap=None, satir=0, gyuk=50, alt=None, ikon="gozle", gen="tam", rozet=None, kirp=None, gorsel_ekle=None):
    d = {"tip": "gorsel", "yonerge": yon, "gorsel": I(img), "gyuk": gyuk}
    if satir: d["satir"] = satir
    if cevap: d["cevap"] = cevap
    if alt: d["alt"] = alt
    if kirp: d["kirp"] = kirp
    return _g(d, gen, ikon, rozet, gorsel_ekle)


def resimler(yon, items, gyuk=34, sutun=33, alt=None, cevap=None, ikon="gozle", gen="tam", rozet=None, bos_en=None, satir=0, gorsel_ekle=None):
    """items: [(img, etiket, cevap|None, kirp|None)] ; cevap verilirse altında boş kutu."""
    gl = []
    for it in items:
        img, et = it[0], it[1]
        cv = it[2] if len(it) > 2 else None
        kp = it[3] if len(it) > 3 else None
        x = {"yol": I(img), "etiket": et}
        if cv is not None: x.update(bos=True, cevap=cv)
        if kp: x["kirp"] = kp
        gl.append(x)
    d = {"tip": "gorsel", "yonerge": yon, "gorseller": gl, "gyuk": gyuk, "gsutun": sutun}
    if bos_en: d["bos_en"] = bos_en
    if alt: d["alt"] = alt
    if cevap: d["cevap"] = cevap
    if satir: d["satir"] = satir
    return _g(d, gen, ikon, rozet, gorsel_ekle)


def yazi(yon, cevap, satir=2, balon=None, ikon="yaz", gen="tam", rozet=None, gorsel_ekle=None):
    d = {"tip": "yazi", "yonerge": yon, "satir": satir, "cevap": cevap}
    if balon: d["balon"] = balon
    return _g(d, gen, ikon, rozet, gorsel_ekle)


def dy(yon, ifadeler, duz=None, ikon="isaretle", gen="tam", rozet=None, alt=None, gorsel_ekle=None):
    d = {"tip": "dy", "yonerge": yon, "ifadeler": [{"ifade": a, "cevap": b} for a, b in ifadeler]}
    if duz: d["duzeltme"] = duz
    if alt: d["alt"] = alt
    return _g(d, gen, ikon, rozet, gorsel_ekle)


def esl(yon, sol, sag, cevap, ikon="eslestir", gen="tam", rozet=None, gorsel_ekle=None):
    return _g({"tip": "eslestir", "yonerge": yon, "sol": sol, "sag": sag, "cevap": cevap}, gen, ikon, rozet, gorsel_ekle)


def isaret(yon, sec, ikon="isaretle", gen="tam", rozet=None, cevap=None, gorsel_ekle=None):
    """sec: [(metin, dogru_mu)]"""
    d = {"tip": "isaretle", "yonerge": yon, "secenekler": [{"metin": m, "dogru": bool(v)} for m, v in sec]}
    if cevap: d["cevap"] = cevap
    return _g(d, gen, ikon, rozet, gorsel_ekle)


def sinif(yon, gruplar, ogeler=None, yuk=20, ikon="eslestir", gen="tam", rozet=None, gorsel_ekle=None):
    d = {"tip": "siniflandir", "yonerge": yon, "gruplar": [{"ad": a, "cevap": c} for a, c in gruplar], "yuk": yuk}
    if ogeler: d["ogeler"] = ogeler
    return _g(d, gen, ikon, rozet, gorsel_ekle)


def T(baslik, satirlar, yuk=10):
    """Tablo parçası. Hücrede '?x' → boş, cevap x."""
    rr = [[({"cevap": c[1:]} if isinstance(c, str) and c.startswith("?") else c) for c in r] for r in satirlar]
    return {"tip": "tablo", "baslik": baslik, "satirlar": rr, "satir_yuk": yuk}


def tablo(yon, baslik, satirlar, yuk=10, cevap=None, ikon="yaz", gen="tam", rozet=None, gorsel_ekle=None):
    d = T(baslik, satirlar, yuk); d["yonerge"] = yon
    if cevap: d["cevap"] = cevap
    return _g(d, gen, ikon, rozet, gorsel_ekle)


def M(metin):
    return {"tip": "metin", "metin": metin}


def metin(yon, m, alt=None, ikon="oku", gen="tam", rozet=None, cevap=None, gorsel_ekle=None):
    d = {"tip": "metin", "yonerge": yon, "metin": m}
    if alt: d["alt"] = alt
    if cevap: d["cevap"] = cevap
    return _g(d, gen, ikon, rozet, gorsel_ekle)


def A(adimlar):
    return {"tip": "adimlar", "adimlar": adimlar}


def adim(yon, adimlar, alt=None, ikon="grup", gen="tam", rozet=None, cevap=None, gorsel_ekle=None):
    d = {"tip": "adimlar", "yonerge": yon, "adimlar": adimlar}
    if alt: d["alt"] = alt
    if cevap: d["cevap"] = cevap
    return _g(d, gen, ikon, rozet, gorsel_ekle)


def Y(satir=1):
    return {"tip": "yazi", "satir": satir}


def O(ogeler):
    return {"tip": "ogeler", "ogeler": ogeler}


def ciz(yon, yuk=45, etiket=None, cevap=None, ikon="ciz", gen="tam", rozet=None, alt=None, gorsel_ekle=None):
    d = {"tip": "cizim", "yonerge": yon, "yuk": yuk}
    if etiket: d["etiket"] = etiket
    if cevap: d["cevap"] = cevap
    if alt: d["alt"] = alt
    return _g(d, gen, ikon, rozet, gorsel_ekle)


def C(yuk=30, etiket=None, cevap=None):
    d = {"tip": "cizim", "yuk": yuk}
    if etiket: d["etiket"] = etiket
    if cevap: d["cevap"] = cevap
    return d


SIRA = {3: ["T.D.2.1","T.D.2.2","T.D.2.3","T.D.2.5","T.K.2.1","T.K.2.2","T.K.2.3","T.K.2.4","T.O.2.1","T.O.2.2","T.O.2.3","T.O.2.4",
             "T.Y.2.1","T.Y.2.2","T.Y.2.3","T.D.3.1","T.D.3.2","T.D.3.3","T.D.3.4","T.D.3.5","T.K.3.1","T.K.3.2","T.K.3.3","T.K.3.5",
             "T.O.3.1","T.O.3.2","T.O.3.3","T.O.3.5","T.Y.3.1","T.Y.3.2","T.Y.3.3","T.Y.3.5"],
        4: ["T.4.1.1","T.4.1.3","T.4.1.4","T.4.1.5","T.4.1.6","T.4.1.7","T.4.1.8","T.4.1.9","T.4.1.10","T.4.1.11","T.4.1.12",
             "T.4.2.2","T.4.2.3","T.4.2.5","T.4.2.6",
             "T.4.3.1","T.4.3.2","T.4.3.3","T.4.3.5","T.4.3.6","T.4.3.7","T.4.3.8","T.4.3.9","T.4.3.10","T.4.3.11","T.4.3.12",
             "T.4.3.15","T.4.3.16","T.4.3.17","T.4.3.18","T.4.3.20","T.4.3.21","T.4.3.22","T.4.3.23","T.4.3.25","T.4.3.26",
             "T.4.3.27","T.4.3.28","T.4.3.29","T.4.3.31","T.4.3.32","T.4.3.34","T.4.3.36","T.4.3.37",
             "T.4.4.1","T.4.4.2","T.4.4.3","T.4.4.4","T.4.4.7","T.4.4.8","T.4.4.9","T.4.4.10","T.4.4.12","T.4.4.13","T.4.4.14",
             "T.4.4.15","T.4.4.18","T.4.4.19","T.4.4.20","T.4.4.21"]}


def E(sinif_, kod, no, baslik, sayfalar, oz, amac, materyal, uygulama, destek, zengin, olcme,
      sure="2 ders saati", bicim="bireysel", bas=True, dinle=None):
    if no is None: no = f"{SIRA[sinif_].index(kod)+1:02d}"
    if dinle: uygulama = [f"**Dinleme metni** (iki kez, anlamlı vurgu ve tonlamayla okuyun): {dinle}"] + list(uygulama)
    d = {"ders_kod": "turkce", "sinif": sinif_, "kod": kod, "no": no, "kazanim": kazanim(sinif_, kod),
         "baslik": baslik, "sure": sure, "bicim": bicim, "sayfalar": sayfalar, "oz_degerlendirme": oz,
         "ogretmen": {"amac": amac, "materyal": materyal, "uygulama": uygulama,
                      "farklilastirma": {"destek": destek, "zengin": zengin}, "olcme": olcme}}
    # kural denetimi
    gorevler = [g for s in sayfalar for g in s]
    for g in gorevler:
        if g["tip"] == "metin" and not g.get("cevap"): g["cevap"] = "Metni okur; bilgiler sonraki görevlerde kullanılır."
    tipler = {g["tip"] if not g.get("gorseller") else "gorseller" for g in gorevler}
    gorselli = sum(1 for g in gorevler if g.get("gorsel") or g.get("gorseller"))
    uyar = []
    if not 6 <= len(gorevler) <= 10: uyar.append(f"görev sayısı {len(gorevler)}")
    if len(tipler) < 4: uyar.append(f"tip çeşidi {len(tipler)}")
    if gorselli * 2 < len(gorevler): uyar.append(f"görselli {gorselli}/{len(gorevler)}")
    if not any(g.get("rozet") for g in gorevler): uyar.append("grup/oyun rozeti yok")
    if len(oz) != 3: uyar.append("öz değerlendirme 3 değil")
    out = KOK / "turkce" / str(sinif_) / f"{kod}_E1.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(out.name, len(gorevler), "görev,", gorselli, "görselli", ("UYARI: " + "; ".join(uyar)) if uyar else "OK")
    if bas and "--json" not in sys.argv:
        r = subprocess.run([sys.executable, str(KOK / "_kod/etkinlik.py"), str(out)], capture_output=True, text=True)
        if r.returncode or "UYARI" in r.stderr:
            print(r.stderr[-800:])
    return out


def G(gorev, img, gyuk=34, kirp=None):
    """Herhangi bir göreve üstte görsel ekler."""
    gorev["gorsel"] = I(img); gorev["gyuk"] = gyuk
    if kirp: gorev["kirp"] = kirp
    return gorev


def S(gruplar, ogeler=None, yuk=18):
    d = {"tip": "siniflandir", "gruplar": [{"ad": a, "cevap": c} for a, c in gruplar], "yuk": yuk}
    if ogeler: d["ogeler"] = ogeler
    return d


def D(ifadeler):
    return {"tip": "dy", "ifadeler": [{"ifade": a, "cevap": b} for a, b in ifadeler]}


def ES(sol, sag, cevap):
    return {"tip": "eslestir", "sol": sol, "sag": sag, "cevap": cevap}
