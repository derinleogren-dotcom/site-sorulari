#!/usr/bin/env python3
"""Ortaokul ve ilkokul setlerini Ferrum dizgisiyle A4'e basar (Kademe_Kalite_Standardi.md KK6).

hat_baski.py'nin dizgisini kullanır (gerçek <sub>/<sup>, Ferrum `ft` tablosu, SVG görsel, DZ11 çözüm),
üstüne kademenin sayfa düzenini koyar:
  ilkokul 1–3: tek sütun, 14 pt, büyük görsel   ilkokul 4: tek sütun, 12 pt
  ortaokul: sözel dersler iki sütun, Matematik ve Fen tek sütun (LGS kitapçığı gibi), 10 pt

  python3 standart/araclar/kademe_baski.py ortaokul/matematik/8_Mini_Test [--cozumlu] [-o çıktı.pdf] [--html]
Varsayılan çıktı: output/kademe-baski/<kademe>_<ders>_<set>-ogrenci.pdf (ya da -cozumlu.pdf)
"""
import argparse, json, sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI))
import hat_baski  # noqa: E402

KOK = BURASI.parents[1]
DUZEN = {
    "ilkokul12": ".hat-sutunlar{column-count:1}body{font-size:14pt;line-height:1.45}.kitapcik{padding-left:9mm;margin-bottom:7mm}"
                 ".gorsel img{max-height:80mm}.hat-sutunlar .secenek{grid-template-columns:repeat(3,1fr);gap:3mm}"
                 ".kitapcik .ft{font-size:13pt}.kitapcik p{text-align:left}",
    "ilkokul34": ".hat-sutunlar{column-count:1}body{font-size:12pt;line-height:1.4}.kitapcik{padding-left:8mm;margin-bottom:6mm}"
                 ".gorsel img{max-height:75mm}.kitapcik .ft{font-size:11pt}.kitapcik p{text-align:left}",
    "ortak": ".cevap-alani{height:28mm;border:.25mm dashed #c9b3ae;border-radius:1.5mm;margin:1mm 0 2mm;"
             "background:repeating-linear-gradient(#fff 0 6.6mm,#e7dcda 6.6mm 6.85mm)}"
             ".belge{border:.35mm solid #b5574f;border-radius:2mm;padding:2mm 3mm;margin:1mm 0 2.5mm;background:#fffaf7;break-inside:avoid}"
             ".belge .bb{font-weight:bold;color:#7d140f;text-align:center;margin-bottom:1.2mm;font-size:1.08em}.belge p{margin:0 0 .8mm;text-align:left}"
             ".belge.afiş,.belge.ilan,.belge.etiket{border-width:.6mm;border-style:double}"
             ".bkart{display:grid;grid-template-columns:1fr 1fr;gap:2mm}.bkart div{border:.25mm solid #d3958e;border-radius:1.5mm;padding:1.5mm 2mm;background:#fff}"
             ".bkart b{display:block;color:#14698c}"
             ".kitapcik .ft th,.kitapcik .ft td{overflow-wrap:normal;word-break:normal;hyphens:manual;padding:.9mm 1.4mm}",
    "ortaokul":  "body{font-size:10pt;line-height:1.34}.kitapcik .ft{font-size:9.4pt}.gorsel img{max-height:70mm}",
}


ALAN = '<div class="cevap-alani"></div>'


def belge_html(b):
    """`belge` alanı: afiş, ilan, etiket (baslik + satirlar), diyalog (satirlar: [[konuşan, söz]]), kartlar ([{ad, metin}])."""
    from hat_baski import inline
    bas = f'<div class="bb">{inline(b["baslik"])}</div>' if b.get("baslik") else ""
    if b.get("kartlar"):
        ic = '<div class="bkart">' + "".join(f'<div><b>{inline(k["ad"])}</b><span>{inline(k["metin"])}</span></div>'
                                             for k in b["kartlar"]) + "</div>"
    else:
        ic = "".join(f'<p><b>{inline(s[0])}:</b> {inline(s[1])}</p>' if isinstance(s, list) else f"<p>{inline(s)}</p>"
                     for s in b.get("satirlar", []))
    return f'<div class="belge {b.get("tur", "")}">{bas}{ic}</div>'


def belgeli(q, belgeler):
    if not q.get("belge"):
        return q
    q = json.loads(json.dumps(q))
    belgeler.append(belge_html(q["belge"]))
    q["kok"] = f"\u2063BELGE{len(belgeler) - 1}\u2063\n\n" + q.get("kok", "")
    return q


def acik_uclu(q, cozumlu):
    """Açık uçlu maddeye puanı yazar; öğrenci baskısına cevap alanı, çözümlüye beklenen cevabı koyar."""
    if q.get("tur") != "açık uçlu":
        return q
    q = json.loads(json.dumps(q))
    parcalar = q.get("parts") or [q]
    for p in parcalar:
        if p.get("puan"):
            p["kok"] = p.get("kok", "") + f" <b>({p['puan']} puan)</b>"
        if cozumlu and p.get("beklenen"):
            p["aciklama"] = "<b>Beklenen cevap:</b> " + p["beklenen"]
        elif not cozumlu:
            p["kok"] += "\n\n" + "\u2063ALAN\u2063"
    return q


def duzen(kademe, sinif, ders_kod):
    if kademe == "ilkokul":
        return DUZEN["ilkokul12" if sinif <= 3 else "ilkokul34"]
    if ders_kod in ("matematik", "fen"):          # LGS sayısal kitapçığı: tam genişlik (profil §5)
        return DUZEN["ortaokul"] + ".hat-sutunlar{column-count:1}.kitapcik{margin-bottom:6mm}.gorsel img{max-height:80mm}"
    return DUZEN["ortaokul"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("klasor", type=Path)
    ap.add_argument("-o", "--cikti", type=Path)
    ap.add_argument("--html", action="store_true")
    ap.add_argument("--cozumlu", action="store_true")
    a = ap.parse_args()
    kaynak = (a.klasor.resolve() / "sorular.json") if a.klasor.is_dir() else a.klasor.resolve()
    d = json.loads(kaynak.read_text(encoding="utf-8"))
    kademe, sinif = d["kademe"], int(d["sinif"])
    ad = {"ilkokul": "İlkokul", "ortaokul": "Ortaokul"}.get(kademe, kademe[:1].upper() + kademe[1:])
    hat = ad if d.get("ders", "") in str(d.get("baslik", "")) else f"{ad} · {d['ders']} · {sinif}. sınıf"
    belgeler = []
    d = dict(d, ders=None, sorular=[acik_uclu(belgeli(q, belgeler), a.cozumlu) for q in d["sorular"]])
    html = hat_baski.document(kaynak, d, a.cozumlu)
    html = html.replace("Üniversite Kimyası", hat)
    html = html.replace("</style>", duzen(kademe, sinif, d.get("ders_kod")) + DUZEN["ortak"] + "</style>", 1)
    html = html.replace("<p>\u2063ALAN\u2063</p>", ALAN)
    for i, b in enumerate(belgeler):   # çözümlü baskıda kitapçık ve çözüm bölümünde ikişer kez geçer
        html = html.replace(f"<p>\u2063BELGE{i}\u2063</p>", b)
    if "\u2063" in html:
        raise SystemExit("Belge ya da cevap alanı işareti yerine konamadı (dizgi işareti değiştirdi).")
    rel = kaynak.parent.relative_to(KOK)
    ek = "cozumlu" if a.cozumlu else "ogrenci"
    cikti = (a.cikti or KOK / "output/kademe-baski" / f"{'_'.join(rel.parts)}-{ek}.{'html' if a.html else 'pdf'}").resolve()
    cikti.parent.mkdir(parents=True, exist_ok=True)
    if a.html:
        cikti.write_text(html, encoding="utf-8")
    else:
        hat_baski.print_pdf(html, cikti)
    print(cikti)


if __name__ == "__main__":
    main()
