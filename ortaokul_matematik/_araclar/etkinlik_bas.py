#!/usr/bin/env python3
"""Maarif etkinliği PDF'i basar: python3 etkinlik_bas.py [KOD …] (kod verilmezse etkinlik/*.py dosyalarının hepsi).
Her etkinlik/<KOD>.py bir E sözlüğü tanımlar. Çıktı: <sınıf>/<KOD>/etkinlik/etkinlik-ogrenci.pdf ve etkinlik-ogretmen.pdf (cevaplı kâğıt + öğretmen sayfası).
Görev: (etiket, yönerge, [bloklar], cevap ya da None). Blok: ("svg", çizim, genişlik mm[, öğretmendeki çözülmüş çizim]) · ("tablo", başlıklar, satırlar, oranlar, satır mm) · ("satir", n) · ("bos", mm) · ("kart", [(ad, metin), …]) · ("metin", yazı)
E["kes"]: öğrenci kâğıdında yeni sayfaya geçen görevin sırası. Tabloda C("cevap") hücresi öğrencide boş, öğretmende kırmızıdır; O("…") örnek satırdır. Hazır adlar: KS(pay, payda) üst üste kesir, KOK(sayı, katsayı) üstü çizgili karekök."""
import glob, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H); sys.path[:0] = [H, "/mnt/project-files/sayfa_duzeni/kod"]
from a_duzeni import FONT, TEMA
import cizim
class C(str): pass
class O(str): pass
CSS = """@page{size:A4;margin:0 0 14mm;@bottom-center{content:counter(page);font:700 10pt Barlow;color:#fff;background:var(--c);border-radius:3mm;height:5mm;width:12mm;margin-bottom:5mm;text-align:center}}
@page{margin-top:10mm}@page:first{margin-top:0}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}body{margin:0;font:10.6pt/1.36 'Source Sans 3',sans-serif;color:#1d1d1f}p{margin:0 0 1.5mm}
.bant{display:flex;height:19mm;background:var(--c);color:#fff;font-family:Barlow;margin-bottom:3.5mm}.ders{background:var(--cd);padding:0 12mm 0 12mm;display:flex;flex-direction:column;justify-content:center;font-weight:800;font-size:13pt;clip-path:polygon(0 0,100% 0,calc(100% - 5mm) 100%,0 100%);white-space:nowrap}
small{font-size:8pt;font-weight:600;letter-spacing:.3px;opacity:.95}.ad{flex:1;padding:0 4mm;display:flex;flex-direction:column;justify-content:center;font-weight:700;font-size:14.5pt;line-height:1.2}
.kim{background:#fff;color:#222;border-radius:1.5mm;margin:3mm 12mm 3mm 0;padding:1.5mm 3mm;font:8.5pt Barlow;width:52mm;display:flex;flex-direction:column;justify-content:space-around}.kim span{display:flex;gap:1.5mm}.kim i{flex:1;border-bottom:.25mm solid #888}
main{padding:0 12mm}.amac{border:.3mm solid var(--c);background:var(--cl);border-radius:1.5mm;padding:1.6mm 3mm;margin-bottom:3mm;font-size:9.6pt}.amac b{color:var(--cd)}
.gir{display:flex;gap:5mm;align-items:center;margin-bottom:3mm;font-size:11pt}.gir>div:first-child{flex:1}.gir svg{display:block;width:100%;height:auto}
.g{border:.3mm solid #b9c9ee;border-radius:2mm;padding:2.2mm 3mm;margin-bottom:3mm;break-inside:avoid}.gb{display:grid;grid-template-columns:8mm 1fr;margin-bottom:1.5mm}.no{width:6mm;height:6mm;border-radius:50%;background:var(--c);color:#fff;font:800 10pt/6mm Barlow;text-align:center}
.et{font:700 7.6pt Barlow;color:var(--c);letter-spacing:.5px}.kok{font-weight:600}
table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:9.8pt;margin:1mm 0}th{background:var(--c);color:#fff;font:700 9pt Barlow;padding:1.2mm 1mm}td{border:.25mm solid #9fb4e4;text-align:center;padding:.8mm 1.2mm}
.sat{height:8mm;border-bottom:.25mm solid #aaa}.svg{text-align:center;margin:1mm auto}.svg svg{width:100%;height:auto;display:block}
.kr{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm;margin:1mm 0}.kart{border:.3mm solid var(--c);border-top:1.4mm solid var(--c);border-radius:1.5mm;padding:1.5mm 2.5mm;font-size:10pt}.kart b{color:var(--cd);font-family:Barlow}
.cv{color:#c0392b;font-weight:600}.cev{border-left:1mm solid #c0392b;background:#fdeeec;color:#b03024;padding:1.2mm 2.5mm;margin-top:1mm;font-size:10pt}
@page og{margin-top:0}sup{line-height:0;font-size:.72em}.ks{display:inline-block;vertical-align:middle;text-align:center;line-height:1.05}.ks span{display:block;padding:0 .8mm}.ks span+span{border-top:.25mm solid}.og{page:og;break-before:page}.kes{break-before:page}.sut{columns:2;column-gap:9mm;font-size:9.8pt}h3{display:inline-block;background:var(--cd);color:#fff;font:700 9pt Barlow;border-radius:1mm;padding:.6mm 2mm;margin:0 0 1mm;break-after:avoid}section{break-inside:avoid;margin-bottom:2.5mm}ul{margin:0;padding-left:4.5mm}
.pu td{text-align:left;font-size:9.2pt}.pu{margin-top:2mm;break-inside:avoid}"""
_US = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻ⁿ", "0123456789−n")
def us(h): return "".join(p if p.startswith("<svg") else re.sub("[⁰¹²³⁴⁵⁶⁷⁸⁹⁻ⁿ]+", lambda m: f"<sup>{m[0].translate(_US)}</sup>", p) for p in re.split(r"(<svg.*?</svg>)", h, flags=re.S))
def KS(a, b): return f'<span class="ks"><span>{a}</span><span>{b}</span></span>'
def KOK(x, k=""): return f'{k}<span style="white-space:nowrap">√<span style="border-top:.25mm solid">{x}</span></span>'
def blok(b, cevapli):
    t, *a = b
    if t == "svg" and len(a) > 2 and cevapli: a[0] = a[2]
    if t == "svg": return f'<div class="svg" style="width:{a[1]}mm">{a[0]}</div>'
    if t == "metin": return f"<p>{a[0]}</p>"
    if t == "kart": return '<div class="kr">' + "".join(f'<div class="kart"><b>{x}</b><br>{y}</div>' for x, y in a[0]) + "</div>"
    if t == "satir": return "" if cevapli else '<div class="sat"></div>' * a[0]
    if t == "bos": return "" if cevapli else f'<div style="height:{a[0]}mm"></div>'
    bas, sat, gen, yuk = a; hu = lambda x: (f'<span class="cv">{x}</span>' if cevapli else "") if isinstance(x, C) else f"<i>{x}</i>" if isinstance(x, O) else x
    return ("<table><colgroup>" + "".join(f'<col style="width:{100*g/sum(gen):.1f}%">' for g in gen) + "</colgroup><tr>" + "".join(f"<th>{x}</th>" for x in bas) + "</tr>"
            + "".join(f'<tr style="height:{yuk * (.75 if cevapli else 1)}mm">' + "".join(f"<td>{hu(x)}</td>" for x in s) + "</tr>" for s in sat) + "</table>")
def kagit(e, cevapli):
    s = f'<div class="bant"><div class="ders"><small>{e["sinif"]}. SINIF</small>MATEMATİK</div><div class="ad"><small>Etkinlik · {e["calisma"]} · {e["sure"]}</small>{e["ad"]}</div><div class="kim"><span>Ad Soyad <i></i></span><span>Sınıf / Tarih <i></i></span></div></div><main>'
    s += f'<div class="amac"><b>Amaç:</b> {e["amac"]}</div><div class="gir"><div>{e["giris"]}</div>' + (f'<div style="width:{e["gorsel_mm"]}mm">{e["gorsel"]}</div>' if e.get("gorsel") else "") + "</div>"
    for i, (et, kok, bl, cev) in enumerate(e["gorevler"], 1):
        s += f'<div class="g{" kes" if i == e.get("kes") and not cevapli else ""}"><div class="gb"><div class="no">{i}</div><div><div class="et">{et}</div><div class="kok">{kok}</div></div></div>' + "".join(blok(b, cevapli) for b in bl) + (f'<div class="cev">{cev}</div>' if cev and cevapli else "") + "</div>"
    return s + "</main>"
def ogretmen(e):
    s = f'<div class="og"><div class="bant"><div class="ders"><small>{e["sinif"]}. SINIF</small>ÖĞRETMEN SAYFASI</div><div class="ad"><small>{e["kod"]} · {e["tur"]}</small>{e["ad"]}</div></div><main><div class="amac"><b>{e["kod"]}</b> {e["cikti"]}</div><div class="sut">'
    for b, x in e["ogretmen"]: s += f"<section><h3>{b}</h3>" + ("<ul>" + "".join(f"<li>{y}</li>" for y in x) + "</ul>" if isinstance(x, list) else f"<p>{x}</p>") + "</section>"
    s += "</div>"
    if e.get("puanlama"): s += '<div class="pu"><h3>Dereceli puanlama</h3><table><tr><th>Ölçüt</th><th>3 puan</th><th>2 puan</th><th>1 puan</th></tr>' + "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in e["puanlama"]) + "</table></div>"
    return s + "</main></div>"
def bas(f):
    g = {"C": C, "O": O, "K": cizim, "KS": KS, "KOK": KOK}; exec(compile(open(f).read(), f, "exec"), g); e = g["E"]; k = e["kod"]; d = f"{R}/{'8' if k.startswith('M.') else k.split('.')[1]}_sinif/{k}/etkinlik"; os.makedirs(d, exist_ok=True); t = TEMA["matematik"]
    for ad, ic in (("ogrenci", kagit(e, False)), ("ogretmen", kagit(e, True) + ogretmen(e))):
        with tempfile.TemporaryDirectory() as T:
            open(f"{T}/a.html", "w").write(f'<!doctype html><html lang="tr"><meta charset="utf-8"><title>{e["ad"]}</title><style>{FONT}{CSS}:root{{--c:{t[0]};--cd:{t[1]};--cl:{t[2]}}}</style><body>{us(ic)}</body></html>')
            subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=5000", f"--user-data-dir={T}/u", f"--print-to-pdf={d}/etkinlik-{ad}.pdf", f"file://{T}/a.html"], capture_output=True, timeout=100, check=True)
    return f"ok {k}"
if __name__ == "__main__":
    F = [f"{H}/etkinlik/{k}.py" for k in sys.argv[1:]] or sorted(glob.glob(f"{H}/etkinlik/*.py"))
    with ThreadPoolExecutor(3) as p:
        for r in p.map(bas, F): print(r, flush=True)
