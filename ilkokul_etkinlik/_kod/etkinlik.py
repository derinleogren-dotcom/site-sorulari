#!/usr/bin/env python3
"""İlkokul etkinlik sayfası motoru (A düzeni ailesi, ilkokul sarısı).

Kullanım:
  python3 etkinlik.py <etkinlik.json> [-o klasör]   → <ad>_ogrenci.pdf + <ad>_ogretmen.pdf

JSON alanları: ders, sinif, kod, kazanim, no, baslik, sure, bicim, sayfalar[[gorev..]..],
oz_degerlendirme[..], ogretmen{amac, materyal[], uygulama[], cevaplar[], farklilastirma{destek,zengin}, olcme}
Görev tipleri: gorsel, kutular, tablo, eslestir, dy, isaretle, cizim, yazi, siniflandir, metin, adimlar
"""
import argparse, html, json, re, shutil, subprocess, sys, tempfile, hashlib
from pathlib import Path

FONTS = Path("/mnt/project-files/sayfa_duzeni/kod/fonts")
DEPO = Path(__file__).resolve().parents[2]
PROJE_GORSEL = "/mnt/project-files/gorseller/"
TARAYICI = shutil.which("google-chrome") or "/opt/pw-browsers/chromium"
CACHE = Path(tempfile.gettempdir()) / "etk_gorsel"
A, K, L = "#e9a400", "#8a6100", "#fff5d9"   # ilkokul sarısı
PUNTO = {1: 15.5, 2: 14, 3: 13, 4: 12}

ICON = {  # küçük çizgisel simgeler (yönerge başında)
 "yaz": '<path d="M5 19l2-6 9-9 4 4-9 9z M14 6l4 4" />',
 "boya": '<path d="M4 20c3 0 4-2 4-4l9-11 3 3-11 9c-1 1-2 3-5 3z" />',
 "ciz": '<path d="M4 18h16 M6 15l5-9 4 6 2-3 3 6" />',
 "eslestir": '<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8 8l8 8"/>',
 "isaretle": '<path d="M4 12l5 5 11-11" />',
 "dinle": '<path d="M8 18c0 2 4 2 4-1 0-3 5-4 5-9a5 5 0 0 0-10 0" />',
 "grup": '<circle cx="8" cy="8" r="3"/><circle cx="16" cy="8" r="3"/><path d="M3 20c0-4 3-6 5-6s5 2 5 6 M11 20c0-4 3-6 5-6s5 2 5 6"/>',
 "deney": '<path d="M9 3h6 M10 3v6l-5 10c-1 2 0 2 2 2h10c2 0 3 0 2-2l-5-10V3"/>',
 "gozle": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "oku": '<path d="M3 5h7c1 0 2 1 2 2v13c0-1-1-2-2-2H3z M21 5h-7c-1 0-2 1-2 2v13c0-1 1-2 2-2h7z"/>',
 "konus": '<path d="M4 5h16v10H9l-5 4z"/>',
 "dusun": '<circle cx="12" cy="10" r="6"/><path d="M10 19h4 M10 16h4"/>',
}
YUZ = {  # öz değerlendirme yüzleri
 "iyi": '<circle cx="20" cy="20" r="17" fill="#d8f2d0" stroke="#3c8a2e" stroke-width="2.4"/><circle cx="14" cy="16" r="2" fill="#333"/><circle cx="26" cy="16" r="2" fill="#333"/><path d="M12 24q8 7 16 0" fill="none" stroke="#333" stroke-width="2.4" stroke-linecap="round"/>',
 "orta": '<circle cx="20" cy="20" r="17" fill="#fff1c4" stroke="#c99400" stroke-width="2.4"/><circle cx="14" cy="16" r="2" fill="#333"/><circle cx="26" cy="16" r="2" fill="#333"/><path d="M13 26h14" stroke="#333" stroke-width="2.4" stroke-linecap="round"/>',
 "zor": '<circle cx="20" cy="20" r="17" fill="#fde0dc" stroke="#c0392b" stroke-width="2.4"/><circle cx="14" cy="16" r="2" fill="#333"/><circle cx="26" cy="16" r="2" fill="#333"/><path d="M12 28q8-7 16 0" fill="none" stroke="#333" stroke-width="2.4" stroke-linecap="round"/>',
}
DERS_AD = {"matematik": "Matematik", "turkce": "Türkçe", "hayat": "Hayat Bilgisi", "fen": "Fen Bilimleri",
           "sosyal": "Sosyal Bilgiler", "ingilizce": "İngilizce", "din": "Din Kültürü", "ihvd": "İnsan Hakları"}
BICIM = {"bireysel": "Bireysel", "ikili": "İkili", "grup": "Grup", "deney": "Deney"}


def esc(s):  # **kalın**, <u>, <b>, <br> serbest
    s = html.escape(str(s), quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    for t in ("u", "b", "i", "br", "sup", "sub"):
        s = s.replace(f"&lt;{t}&gt;", f"<{t}>").replace(f"&lt;/{t}&gt;", f"</{t}>").replace(f"&lt;{t}/&gt;", f"<{t}/>")
    return s.replace("___", '<span class="bos"></span>')


def gorsel_yolu(p, en=1300, kirp=None):
    """Büyük PNG'yi PDF için küçült (proje alanına yazmaz)."""
    from PIL import Image
    src = Path(p)
    if not src.is_absolute(): src = DEPO / src
    elif str(p).startswith(PROJE_GORSEL):  # depodaki güncel kopya önce gelir
        yerel = DEPO / "gorseller" / str(p)[len(PROJE_GORSEL):]
        if yerel.exists(): src = yerel
    CACHE.mkdir(exist_ok=True)
    out = CACHE / (hashlib.md5(f"{src}t2{kirp}{src.stat().st_mtime_ns}".encode()).hexdigest()[:10] + ".jpg")
    if not out.exists():
        im = Image.open(src).convert("RGB")
        if kirp: im = im.crop((int(kirp[0]*im.width), int(kirp[1]*im.height), int(kirp[2]*im.width), int(kirp[3]*im.height)))
        from PIL import ImageChops
        bg = Image.new("RGB", im.size, im.getpixel((2, 2)))
        bb = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 18 else 0).getbbox()
        if bb and (bb[2]-bb[0])*(bb[3]-bb[1]) < 0.9*im.width*im.height:
            m = 24; im = im.crop((max(bb[0]-m,0), max(bb[1]-m,0), min(bb[2]+m,im.width), min(bb[3]+m,im.height)))
        if im.width > en: im = im.resize((en, round(im.height * en / im.width)))
        im.save(out, quality=88)
    return out.as_uri()


def ikon(ad):
    return (f'<svg class="ik" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICON.get(ad, ICON["yaz"])}</svg>')


def cizgiler(n, h=11):
    return f'<div class="cizgi" style="height:{n*h}mm;background-size:100% {h}mm"></div>'


def govde(g, sinif, ogretmen):
    t = g["tip"]; o = []
    cev = lambda v: f'<span class="cv">{esc(v)}</span>' if ogretmen else ""
    if g.get("gorsel"):
        st = f'max-height:calc({g.get("gyuk", 62)}mm*var(--k,1))'
        o.append(f'<div class="gs"><img src="{gorsel_yolu(g["gorsel"], kirp=g.get("kirp"))}" style="{st}"></div>')
    if g.get("gorseller"):
        o.append(f'<div class="gyan" style="--gs:{g.get("gsutun", 25)}%">' + "".join(
            f'<figure><img src="{gorsel_yolu(x["yol"], kirp=x.get("kirp"))}" style="max-height:calc({g.get("gyuk", 40)}mm*var(--k,1))">'
            f'<figcaption>{esc(x.get("etiket", ""))}{"<span class=yazbos style=width:" + str(g.get("bos_en", 14)) + "mm></span>" if x.get("bos") else ""}'
            f'{cev(x.get("cevap","")) if x.get("cevap") else ""}</figcaption></figure>' for x in g["gorseller"]) + '</div>')
    if t == "kutular":
        if g.get("yan"): o.append('<div class="kyan">')
        for satir in g["satirlar"]:
            hucre = []
            for v in satir.get("degerler", []):
                if isinstance(v, dict):  # boş kutu
                    hucre.append(f'<div class="kt bosk">{cev(v["cevap"]) if ogretmen else ""}</div>')
                else:
                    hucre.append(f'<div class="kt">{esc(v)}</div>')
            ayr = '<div class="ok">›</div>' if satir.get("ok") else ""
            on = f'<div class="kon">{esc(satir["on"])}</div>' if satir.get("on") else ""
            o.append(f'<div class="ksatir">{on}{ayr.join(hucre)}</div>')
        if g.get("yan"): o.append('</div>')
    elif t == "tablo":
        th = "".join(f"<th>{esc(x)}</th>" for x in g["baslik"])
        rows = ""
        for r in g["satirlar"]:
            rows += "<tr>" + "".join(
                (f'<td class="tb">{cev(c["cevap"]) if ogretmen else ""}</td>' if isinstance(c, dict) else f"<td>{esc(c)}</td>")
                for c in r) + "</tr>"
        o.append(f'<table class="tbl" style="--rh:{g.get("satir_yuk", 10)}mm"><tr>{th}</tr>{rows}</table>')
    elif t == "eslestir":
        sol = "".join(f'<div class="es"><span>{esc(x)}</span><i class="nk"></i></div>' for x in g["sol"])
        sag = "".join(f'<div class="es sg"><i class="nk"></i><span>{esc(x)}</span></div>' for x in g["sag"])
        o.append(f'<div class="esw"><div>{sol}</div><div class="esara"></div><div>{sag}</div></div>')
        if ogretmen: o.append(f'<div class="cvblok">{esc(g["cevap"])}</div>')
    elif t == "dy":
        rows = "".join(
            f'<tr><td class="dyn">{i+1}</td><td>{esc(c["ifade"])}</td>'
            f'<td class="dyk"><span class="hb {"dolu" if ogretmen and c["cevap"]=="D" else ""}">D</span></td>'
            f'<td class="dyk"><span class="hb {"dolu" if ogretmen and c["cevap"]=="Y" else ""}">Y</span></td></tr>'
            for i, c in enumerate(g["ifadeler"]))
        o.append(f'<table class="dy">{rows}</table>')
        if ogretmen and g.get("duzeltme"): o.append(f'<div class="cvblok">{esc(g["duzeltme"])}</div>')
    elif t == "isaretle":
        o.append('<div class="isw">' + "".join(
            f'<div class="is"><span class="kare {"dolu" if ogretmen and x.get("dogru") else ""}"></span>{esc(x["metin"])}</div>'
            for x in g["secenekler"]) + "</div>")
    elif t == "cizim":
        etk = f'<div class="cizetk">{esc(g["etiket"])}</div>' if g.get("etiket") else ""
        o.append(f'<div class="cizim" style="height:calc({g.get("yuk", 45)}mm*var(--k,1))">{etk}'
                 f'{"<div class=cvic>" + esc(g["cevap"]) + "</div>" if ogretmen and g.get("cevap") else ""}</div>')
    elif t == "yazi":
        if g.get("balon"):
            o.append(f'<div class="balon">{esc(g["balon"])}</div>')
        if ogretmen:
            if g.get("cevap"): o.append(f'<div class="cvblok">{esc(g["cevap"])}</div>')
        else: o.append(cizgiler(g.get("satir", 2), 9 if sinif >= 3 else 11))
    elif t == "siniflandir":
        hd = "".join(f'<div class="sh">{esc(x["ad"])}</div>' for x in g["gruplar"])
        bd = "".join(f'<div class="sb" style="min-height:{g.get("yuk", 22)}mm">'
                     f'{cev(x.get("cevap","")) if ogretmen else ""}</div>' for x in g["gruplar"])
        n = len(g["gruplar"])
        if g.get("ogeler"):
            o.append('<div class="ogeler">' + "".join(f'<span>{esc(x)}</span>' for x in g["ogeler"]) + "</div>")
        o.append(f'<div class="sg2" style="grid-template-columns:repeat({n},1fr)">{hd}{bd}</div>')
    elif t == "ogeler":
        o.append('<div class="ogeler">' + "".join(f'<span>{esc(x)}</span>' for x in g["ogeler"]) + "</div>")
    elif t == "metin":
        o.append(f'<div class="metin">{esc(g["metin"])}</div>')
    elif t == "adimlar":
        o.append('<ol class="adim">' + "".join(f"<li>{esc(x)}</li>" for x in g["adimlar"]) + "</ol>")
    if g.get("alt"):  # görevin altına ek parça(lar)
        for a in g["alt"]:
            o.append(govde(a, sinif, ogretmen))
    if t == "gorsel" and g.get("satir"):
        o.append(cevap_yazi(g, sinif, ogretmen))
    return "".join(o)


def cevap_yazi(g, sinif, ogretmen):
    if ogretmen: return f'<div class="cvblok">{esc(g.get("cevap", ""))}</div>'
    return cizgiler(g["satir"], 9 if sinif >= 3 else 11)


def gorev_html(g, n, sinif, ogretmen):
    gen = "tam" if g.get("genislik", "tam") == "tam" else "yarim"
    rozet = f'<span class="rozet">{esc(g["rozet"])}</span>' if g.get("rozet") else ""
    ogcev = ""
    if ogretmen and g.get("cevap") and g["tip"] not in ("eslestir", "yazi", "gorsel"):
        ogcev = f'<div class="cvblok">{esc(g["cevap"])}</div>'
    return (f'<section class="gorev {gen}"><div class="gb"><span class="no">{n}</span>'
            f'<span class="ikw">{ikon(g.get("ikon","yaz"))}</span><div class="yon">{esc(g["yonerge"])}{rozet}</div></div>'
            f'<div class="gi">{govde(g, sinif, ogretmen)}{ogcev}</div></section>')


def oz_html(maddeler):
    rows = "".join(f'<tr><td>{esc(m)}</td>' + "".join(
        f'<td class="yz"><svg viewBox="0 0 40 40">{YUZ[k]}</svg></td>' for k in ("iyi", "orta", "zor")) + "</tr>" for m in maddeler)
    return (f'<section class="oz"><div class="ozb">Kendimi değerlendiriyorum <small>Sana uyan yüzü boya.</small></div>'
            f'<table>{rows}</table></section>')


ETK_SINIFI = {"E1": "Keşif", "E2": "Yapılandırma", "E3": "Pekiştirme", "E4": "Deney, gözlem",
              "E5": "Karar, proje", "E6": "Bütünleştirme"}


def ust_bant(d, kazanim=False):
    ders = DERS_AD.get(d["ders_kod"], d["ders_kod"])
    return (f'<header class="bant"><div class="sol"><div class="snf">{d["sinif"]}. SINIF</div><div class="drs">{ders}</div></div>'
            f'<div class="orta"><div class="etno">ETKİNLİK {esc(d["no"])} · {esc(BICIM.get(d.get("bicim","bireysel"),""))} · {esc(d.get("sure",""))}</div>'
            f'<div class="bsl">{esc(d["baslik"])}</div></div>'
            f'<div class="sag"><div>Adım: <span></span></div><div>Tarih: <span></span></div></div></header>'
            + (f'<div class="kaz"><span class="kod">{esc(d["kod"])}</span><span>{esc(d["kazanim"])}</span></div>' if kazanim else ""))


def bos_cevaplar(g):
    v = []
    for r in g.get("satirlar", []):
        for c in (r.get("degerler", []) if isinstance(r, dict) else r):
            if isinstance(c, dict) and c.get("cevap"): v.append(str(c["cevap"]))
    for a in g.get("alt", []): v += bos_cevaplar(a)
    return v


def anahtar(d):
    out = []
    for s in d["sayfalar"]:
        for g in s:
            c = g.get("cevap")
            if not c:
                if g["tip"] == "dy": c = ", ".join(f'{i+1}. {x["cevap"]}' for i, x in enumerate(g["ifadeler"]))
                elif g["tip"] == "siniflandir": c = " · ".join(f'{x["ad"]}: {x.get("cevap","")}' for x in g["gruplar"])
                elif g["tip"] == "isaretle": c = "; ".join(x["metin"] for x in g["secenekler"] if x.get("dogru"))
                else: c = ", ".join(bos_cevaplar(g)) or "Öğrenciye özgü yanıt (gözlem)."
            out.append(c)
    return out


def ogretmen_sayfasi(d):
    t = d["ogretmen"]
    li = lambda xs: "<ul>" + "".join(f"<li>{esc(x)}</li>" for x in xs) + "</ul>"
    ol = lambda xs: "<ol>" + "".join(f"<li>{esc(x)}</li>" for x in xs) + "</ol>"
    f = t.get("farklilastirma", {})
    sinifi = f' · {ETK_SINIFI[d["etk_sinifi"]]} etkinliği' if d.get("etk_sinifi") else ""
    kabul = f'<h4>Kabul edilen başka yanıtlar</h4>{li(t["kabul"])}' if t.get("kabul") else ""
    yan = ('<h4>Olası yanılgılar ve sorulacak soru</h4>' + li([f'{y["yanilgi"]} → **{y["soru"]}**' for y in t["yanilgilar"]])
           if t.get("yanilgilar") else "")
    return (f'<div class="sayfa ogrt">{ust_bant(d, True)}<div class="ogtitle">Öğretmen sayfası</div>'
            f'<div class="og2"><div><h4>Amaç</h4><p>{esc(t["amac"])}</p>'
            f'<h4>Süre ve çalışma biçimi</h4><p>{esc(d.get("sure",""))} · {esc(BICIM.get(d.get("bicim",""),""))}{sinifi}</p>'
            f'<h4>Materyal</h4>{li(t.get("materyal", []))}</div>'
            f'<div><h4>Uygulama</h4>{ol(t["uygulama"])}</div></div>'
            f'<h4>Cevap anahtarı</h4>{ol(t.get("cevaplar") or anahtar(d))}{kabul}{yan}'
            f'<div class="og2"><div><h4>Destek gereken öğrenci</h4><p>{esc(f.get("destek",""))}</p></div>'
            f'<div><h4>Zenginleştirme</h4><p>{esc(f.get("zengin",""))}</p></div></div>'
            f'<h4>Gözlem için</h4><p>{esc(t.get("olcme",""))}</p>'
            f'<div class="pno">{len(d["sayfalar"])+1}</div></div>')


CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:'Nunito',sans-serif;color:#2b2b2b;font-size:var(--fs)}
.sayfa>*{flex-shrink:0}
.sayfa{width:210mm;height:297mm;padding:9mm 10mm 12mm;position:relative;overflow:hidden;page-break-after:always;
 display:flex;flex-direction:column;gap:3.2mm}
.bant{display:flex;align-items:stretch;background:var(--c);border-radius:4mm;overflow:hidden;min-height:21mm}
.bant .sol{background:var(--cd);color:#fff;padding:2.5mm 5mm;display:flex;flex-direction:column;justify-content:center;min-width:36mm}
.snf{font-family:Barlow;font-weight:800;font-size:15pt;line-height:1}.drs{font-family:Barlow;font-weight:600;font-size:11pt;opacity:.9}
.bant .orta{flex:1;padding:2mm 5mm;display:flex;flex-direction:column;justify-content:center}
.etno{font-family:Barlow;font-weight:700;font-size:8.5pt;color:var(--cd);letter-spacing:.06em}
.bsl{font-family:Nunito;font-weight:900;font-size:17pt;color:#fff;line-height:1.05;text-shadow:0 .4mm 0 rgba(0,0,0,.12)}
.bant .sag{background:#fff;margin:2.2mm;border-radius:2.5mm;padding:1.5mm 3mm;font-size:9pt;font-weight:700;color:var(--cd);
 display:flex;flex-direction:column;justify-content:space-around;min-width:52mm}
.bant .sag span{display:inline-block;width:36mm;border-bottom:.3mm dotted #999}
.kaz{display:flex;gap:3mm;align-items:center;background:var(--cl);border-radius:2.5mm;padding:1.6mm 3mm;font-size:9pt;line-height:1.25}
.kaz .kod{background:var(--cd);color:#fff;font-family:Barlow;font-weight:700;border-radius:1.5mm;padding:.5mm 2mm;white-space:nowrap}
.izgara{display:flex;flex-wrap:wrap;gap:3.2mm;align-content:flex-start;flex:1}
.gorev{border:.5mm solid var(--c);border-radius:3.5mm;padding:2.4mm 3mm 3mm;background:#fff;break-inside:avoid}
.gorev.tam{width:100%}.gorev.yarim{width:calc(50% - 1.6mm)}
.gb{display:flex;align-items:flex-start;gap:2mm;margin-bottom:2mm}
.no{flex:none;width:7.5mm;height:7.5mm;border-radius:50%;background:var(--c);color:#fff;font-family:Barlow;font-weight:800;
 display:flex;align-items:center;justify-content:center;font-size:12pt}
.ikw{flex:none;width:7.5mm;height:7.5mm;border-radius:2mm;background:var(--cl);color:var(--cd);display:flex;align-items:center;justify-content:center}
.ik{width:5.2mm;height:5.2mm}
.yon{font-weight:700;line-height:1.28;padding-top:.6mm}
.rozet{display:inline-block;margin-left:2mm;font-size:.72em;background:var(--cl);color:var(--cd);border-radius:5mm;padding:0 2mm;font-weight:800}
.gs{text-align:center}.gs img{max-width:100%;border-radius:2mm}
.gyan{display:flex;flex-wrap:wrap;gap:2.5mm;justify-content:space-around;align-items:flex-end}
.gyan figure{margin:0;text-align:center;flex:1 0 calc(var(--gs,25%) - 3mm);max-width:calc(var(--gs,25%) - 1mm)}.gyan img{max-width:100%;border-radius:2mm}
.gyan figcaption{font-weight:700;font-size:.9em;margin-top:1mm}
.yazbos{display:block;height:8mm;width:14mm;margin-left:auto;margin-right:auto;border:.4mm dashed #aaa;border-radius:2mm;margin-top:1mm}
.ksatir{display:flex;align-items:center;gap:1.6mm;flex-wrap:wrap;margin:1.8mm 0;justify-content:center}
.kyan{display:flex;flex-wrap:wrap;justify-content:center;column-gap:5mm}.kyan .ksatir{margin:1mm 0}
.kon{font-weight:800;margin-right:2mm;color:var(--cd)}
.kt{min-width:12mm;height:12mm;border:.45mm solid #555;border-radius:2mm;display:flex;align-items:center;justify-content:center;
 font-weight:800;font-size:1.1em;padding:0 1.5mm;background:#fff}
.bosk{border:.5mm dashed var(--cd);background:var(--cl)}
.ok{color:var(--cd);font-weight:900;font-size:1.3em}
.tbl{width:100%;border-collapse:separate;border-spacing:0;border:.4mm solid var(--c);border-radius:2mm;overflow:hidden}
.tbl th{background:var(--c);color:#fff;font-family:Barlow;font-weight:700;padding:1.2mm 2mm;font-size:.92em}
.tbl td{border-top:.3mm solid #e6d59a;padding:1mm 2mm;height:var(--rh);text-align:center;font-weight:700}
.tbl tr:nth-child(odd) td{background:#fffaf0}
.tbl td.tb{background:#fff}
.esw{display:grid;grid-template-columns:1fr 18mm 1fr;align-items:stretch}
.es{display:flex;align-items:center;justify-content:space-between;gap:2mm;border:.4mm solid #ccc;border-radius:2mm;
 padding:1.4mm 2.4mm;margin:1.2mm 0;min-height:10mm;font-weight:700;background:#fff}
.es.sg{justify-content:flex-start}
.nk{flex:none;width:3.6mm;height:3.6mm;border-radius:50%;background:var(--cd)}
.dy{width:100%;border-collapse:collapse}
.dy td{padding:1.3mm 1.5mm;border-bottom:.3mm dashed #ddd;line-height:1.25}
.dyn{width:6mm;font-weight:800;color:var(--cd)}.dyk{width:10mm;text-align:center}
.hb{display:inline-flex;width:7.5mm;height:7.5mm;border-radius:50%;border:.45mm solid var(--cd);align-items:center;justify-content:center;
 font-family:Barlow;font-weight:800;color:var(--cd)}
.hb.dolu{background:var(--cd);color:#fff}
.isw{display:flex;flex-direction:column;gap:1.6mm}
.is{display:flex;gap:2.5mm;align-items:center;font-weight:600;line-height:1.25}
.kare{flex:none;width:6.5mm;height:6.5mm;border:.5mm solid var(--cd);border-radius:1.4mm;position:relative}
.kare.dolu::after{content:'✓';position:absolute;left:.8mm;top:-2.2mm;font-size:16pt;color:#c0392b;font-weight:900}
.cizim{border:.5mm dashed var(--c);border-radius:3mm;background:repeating-linear-gradient(0deg,transparent 0 7.9mm,#f6ecd0 7.9mm 8mm);position:relative}
.cizetk{position:absolute;left:3mm;top:2mm;font-size:.8em;color:var(--cd);font-weight:800}
.cvic{position:absolute;inset:8mm 4mm 3mm;color:#c0392b;font-weight:700;font-size:.92em}
.cizgi{background-image:linear-gradient(to bottom,transparent calc(100% - .35mm),#bbb calc(100% - .35mm));margin-top:1mm}
.sg2{display:grid;gap:0;border:.45mm solid var(--c);border-radius:2.5mm;overflow:hidden}
.sh{background:var(--c);color:#fff;font-family:Barlow;font-weight:700;text-align:center;padding:1.3mm;border-left:.3mm solid #fff}
.sb{border-left:.3mm solid var(--c);background:#fff;padding:1.5mm;font-weight:700}
.ogeler{display:flex;flex-wrap:wrap;gap:1.6mm;margin-bottom:2mm;justify-content:center}
.ogeler span{border:.4mm solid #bbb;border-radius:5mm;padding:.6mm 3mm;font-weight:700;background:#fffaf0}
.metin{background:var(--cl);border-left:1.6mm solid var(--c);border-radius:2mm;padding:2.2mm 3mm;line-height:1.35}
.balon{position:relative;background:#fff;border:.45mm solid #999;border-radius:5mm;padding:2mm 4mm;font-weight:700;margin:0 0 2mm 10mm;display:inline-block}
.adim{margin:0;padding-left:6mm;line-height:1.35}.adim li{margin:.6mm 0}
.bos{display:inline-block;width:16mm;border-bottom:.4mm solid #555;height:1em}
.oz{border:.5mm solid var(--cd);border-radius:3.5mm;overflow:hidden;margin-top:auto}
.ozb{background:var(--cd);color:#fff;font-family:Barlow;font-weight:700;padding:1.3mm 3mm;font-size:11pt}
.ozb small{font-weight:500;opacity:.85;margin-left:2mm}
.oz table{width:100%;border-collapse:collapse}.oz td{padding:.8mm 3mm;font-weight:700;border-top:.3mm solid #eee}
.oz .yz{width:13mm}.yz svg{width:9mm;height:9mm;display:block;margin:auto}
.pno{position:absolute;bottom:4.5mm;left:50%;transform:translateX(-50%);background:var(--c);color:#fff;font-family:Barlow;
 font-weight:800;font-size:9pt;border-radius:4mm;padding:.4mm 3.5mm}
.cv{color:#c0392b;font-weight:800}
.bosk .cv{font-size:.95em}
.cvblok{color:#c0392b;font-weight:700;border-left:1mm solid #c0392b;padding:.6mm 2mm;margin-top:1.5mm;background:#fff3f1;border-radius:1mm;line-height:1.3}
.ogrt{font-size:10.5pt}.ogtitle{font-family:Barlow;font-weight:800;color:var(--cd);font-size:15pt;margin-top:1mm}
.ogrt h4{font-family:Barlow;color:#fff;background:var(--cd);display:inline-block;padding:.3mm 2.5mm;border-radius:1.5mm;margin:2mm 0 1mm;font-size:10pt}
.ogrt p,.ogrt li{margin:.5mm 0;line-height:1.35}.ogrt ul,.ogrt ol{margin:0;padding-left:6mm}
.og2{display:grid;grid-template-columns:1fr 1fr;gap:6mm}
"""


def belge(d, ogretmen, olcek=None):
    olcek = olcek or {}
    sinif = int(d["sinif"])
    font = (FONTS / "fonts.css").read_text().replace("url(", f"url({FONTS.as_uri()}/")
    sayfalar = []; n = 0
    for i, s in enumerate(d["sayfalar"]):
        gor = []
        for g in s:
            n += 1; gor.append(gorev_html(g, n, sinif, ogretmen))
        bas = ust_bant(d, ogretmen) if i == 0 else ""
        son = oz_html(d["oz_degerlendirme"]) if i == len(d["sayfalar"]) - 1 and d.get("oz_degerlendirme") else ""
        sayfalar.append(f'<div class="sayfa" style="--k:{olcek.get(i, 1)}">{bas}<div class="izgara">{"".join(gor)}</div>{son}<div class="pno">{i+1}</div></div>')
    if ogretmen and d.get("ogretmen"):
        sayfalar.append(ogretmen_sayfasi(d))
    return (f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>{esc(d["baslik"])}</title>'
            f'<style>{font}{CSS}:root{{--c:{A};--cd:{K};--cl:{L};--fs:{PUNTO.get(sinif,13)}pt}}</style></head>'
            f'<body>{"".join(sayfalar)}<script>' + SIGDIR + '</script></body></html>')


SIGDIR = """window.addEventListener('load',()=>{document.querySelectorAll('.sayfa').forEach((s,i)=>{
 const tas=()=>{const sb=s.getBoundingClientRect().bottom-55;let m=0;s.querySelectorAll('.gorev,.oz').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom));return m>sb;};
 const el=[...s.querySelectorAll('.gi img')].map(e=>[e,'maxHeight',parseFloat(e.style.maxHeight)])
  .concat([...s.querySelectorAll('.cizim')].map(e=>[e,'height',parseFloat(e.style.height)]));
 let k=1; while(false && tas() && k>0.72){k-=0.03; el.forEach(([e,p,b])=>e.style[p]=(b*k)+'mm');}
 if(tas()){document.body.dataset.tasma=(document.body.dataset.tasma||'')+(i+1)+','}
});});"""


def pdf(h, out, son_metin=None, beklenen_sayfa=1):
    with tempfile.TemporaryDirectory() as t:
        hp = Path(t) / "e.html"; hp.write_text(h, encoding="utf-8")
        r = subprocess.run([TARAYICI, "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files",
                            "--no-pdf-header-footer", "--virtual-time-budget=8000", "--enable-logging=stderr", "--v=0",
                            f"--print-to-pdf={out}", hp.as_uri()], capture_output=True, text=True, timeout=240)
        pass
    # taşma denetimi (gerçek PDF): içerik kutusu 285 mm'de biter. 286.3-296.5 mm bandında, sayfa no hapı
    # (x %45.5-54.5, y 287.4-296.5; ince açık renkli çerçeve çizgileri için eşik 235) dışında mürekkep varsa içerik kesilmiş/taşmıştır. Büyütülmüş baskılar da buradan geçer.
    import glob
    from PIL import Image
    tasan = []
    with tempfile.TemporaryDirectory() as t2:
        subprocess.run(["pdftoppm", "-r", "60", "-png", str(out), t2 + "/p"], check=True)
        dosyalar = sorted(glob.glob(t2 + "/p*.png"), key=lambda f: int(re.findall(r"(\d+)\.png$", f)[0]))
        for i, f in enumerate(dosyalar):
            im = Image.open(f).convert("L"); W, H = im.size; px = im.load()
            mm = lambda v, tam: int(tam * v)
            y0, y1 = mm(286.3 / 297, H), mm(296.5 / 297, H)
            ph0 = mm(287.4 / 297, H)
            kotu = 0
            for y in range(y0, y1):
                for x in range(mm(.02, W), mm(.98, W)):
                    if y >= ph0 and mm(.455, W) <= x <= mm(.545, W): continue
                    if px[x, y] < 235: kotu += 1
            if kotu > 3: tasan.append(i)
    return tasan


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("json", type=Path); ap.add_argument("-o", type=Path)
    ap.add_argument("--html", action="store_true"); ap.add_argument("--buyutme-yok", dest="buyutme_yok", action="store_true")
    a = ap.parse_args()
    d = json.loads(a.json.read_text(encoding="utf-8"))
    od = a.o or a.json.parent; od.mkdir(parents=True, exist_ok=True)
    ad = a.json.stem
    for og, ek in ((False, "ogrenci"), (True, "ogretmen")):
        olcek = {}; out = (od / f"{ad}_{ek}.pdf").resolve()
        for _ in range(7):
            h = belge(d, og, olcek)
            tasan = [i for i in pdf(h, out) if i < len(d["sayfalar"])]
            if not tasan: break
            for i in tasan: olcek[i] = round(olcek.get(i, 1) - 0.07, 2)
            if min(olcek.values()) < 0.6: break
        if not tasan and not getattr(a, "buyutme_yok", False):  # boş kalan sayfalarda görselleri büyüt
            n = len(d["sayfalar"]); acik = [i for i in range(n) if i not in olcek]
            for aday in (1.7, 1.45, 1.25, 1.1):
                if not acik: break
                deneme = dict(olcek); deneme.update({i: aday for i in acik})
                t2 = set(pdf(belge(d, og, deneme), out))
                for i in list(acik):
                    if i not in t2: olcek[i] = aday; acik.remove(i)
            h = belge(d, og, olcek); pdf(h, out)
        if a.html: (od / f"{ad}_{ek}.html").write_text(h, encoding="utf-8")
        if tasan: print(f"UYARI taşma: {out.name} sayfa {[i+1 for i in tasan]} (içerik azaltılmalı)", file=sys.stderr)
        elif olcek: print(f"bilgi: {out.name} görsel ölçeği {olcek}", file=sys.stderr)
        print(out)


if __name__ == "__main__":
    main()
