#!/usr/bin/env python3
"""Etkinlik JSON'undan öğrenci ve öğretmen PDF'i basar (A düzeni renkleri ve yazı tipleriyle).

Kullanım: python3 etkinlik_bas.py [KAZANIM …]   (kazanım verilmezse hepsi)
Çıktı: <kazanım>/etkinlik/<KAZ>_Etkinlik.pdf ve <KAZ>_Etkinlik_Ogretmen.pdf
"""
import glob, json, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = ["/mnt/project-files/sayfa_duzeni/kod", os.path.dirname(os.path.abspath(__file__))]
from a_duzeni import FONT, TEMA, md
from ciz import ciz

CSS = """
@page{size:A4;margin:12mm 13mm 15mm;@bottom-center{content:counter(page);font:700 10pt Barlow;color:var(--cd)}}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font-family:'Source Sans 3',sans-serif;font-size:11pt;line-height:1.38;color:#1d1d1f}
p{margin:0 0 1.5mm}
.bant{display:flex;align-items:stretch;min-height:19mm;background:var(--c);color:#fff;border-radius:2mm;overflow:hidden;margin-bottom:3mm;font-family:Barlow}
.bant .ders{background:var(--cd);padding:2mm 6mm;display:flex;flex-direction:column;justify-content:center;font-weight:800;font-size:14pt;white-space:nowrap}
.bant small{font-size:8.5pt;font-weight:600;letter-spacing:1px;opacity:.9}
.bant .ad{flex:1;padding:2mm 5mm;display:flex;flex-direction:column;justify-content:center;font-weight:700;font-size:14pt;line-height:1.15}
.kimlik{display:flex;gap:6mm;margin-bottom:3mm;font-size:10pt;color:#444}.kimlik span{flex:1;border-bottom:.3mm solid #999;padding-bottom:1mm}.kimlik span.k{flex:.35}
.amac{border:.3mm solid var(--c);background:var(--cl);border-radius:1.5mm;padding:2mm 3.5mm;margin-bottom:3mm}
.amac .r{display:flex;gap:8mm;margin-top:1mm;font-size:10pt}
b.v{color:var(--cd)}
.yon{margin:0 0 3mm;padding-left:6mm}.yon li{margin-bottom:.6mm}
.kutu{border:.3mm solid var(--c);border-left:2mm solid var(--c);border-radius:1mm;background:#fffdf7;padding:2.5mm 4mm;margin-bottom:4mm}
.kutu.t{white-space:pre-line}
.tb{font-family:Barlow;font-weight:700;color:var(--cd);margin:1mm 0 1.5mm}
table{width:100%;border-collapse:collapse;margin-bottom:3mm;table-layout:fixed;font-size:10.3pt}
th{background:var(--c);color:#fff;padding:1.3mm 2mm;text-align:left}td{border:.25mm solid #aaa;padding:1.3mm 2mm;vertical-align:top}
tr{break-inside:avoid}thead{display:table-header-group}
.uy tr:nth-child(even) td{background:var(--cl)}
.svg{text-align:center;margin-bottom:3mm;break-inside:avoid}.svg svg{max-width:100%;height:auto}
.g{margin-bottom:5mm}.g.kisa{break-inside:avoid}
.gk{display:grid;grid-template-columns:9mm 1fr;gap:0 3mm;margin-bottom:2mm;break-inside:avoid;break-after:avoid}
.no{background:var(--c);color:#fff;font:800 12pt Barlow;height:8mm;display:flex;align-items:center;justify-content:center;border-radius:1.2mm 0 1.2mm 0}
.gk p{font-weight:600;margin-top:.8mm}
.sat{height:9mm;border-bottom:.3mm solid #aaa}
.ciz{border:.35mm dashed var(--c);border-radius:2mm;break-inside:avoid}
.kartlar{display:grid;grid-template-columns:1fr 1fr;gap:3mm}.kart{border:.35mm solid var(--c);border-radius:2mm;padding:2mm 3mm 4mm;break-inside:avoid}
.kart b{color:var(--cd)}
h2{font:700 12.5pt Barlow;color:var(--cd);margin:4mm 0 1.5mm;break-after:avoid}
.og{font-size:10pt;line-height:1.32}.og table{font-size:9.4pt;break-inside:avoid}.og h2{margin-top:3mm;font-size:11.5pt}
ul{margin:0;padding-left:5.5mm}li{margin-bottom:1mm;break-inside:avoid}
"""

def tablo(bas, sat, gen=None, yuk=None, sinif=""):
    n = len(bas) if bas else len(sat[0]); gen = gen if gen and len(gen) == n else [1] * n
    col = "".join(f'<col style="width:{100*g/sum(gen):.1f}%">' for g in gen)
    h = "<thead><tr>" + "".join(f"<th>{md(x)}</th>" for x in bas) + "</tr></thead>" if bas else ""
    st = f' style="height:{yuk}mm"' if yuk else ""
    r = "".join(f"<tr{st}>" + "".join(f"<td>{md(x)}</td>" for x in s) + "</tr>" for s in sat)
    return f'<table class="{sinif}"><colgroup>{col}</colgroup>{h}<tbody>{r}</tbody></table>'

def alan(a):
    if "tablo" in a:
        t = a["tablo"]; return tablo(t["basliklar"], t["satirlar"], t.get("genislik"), t.get("yukseklik", 12))
    if "kartlar" in a:
        s = '<div class="sat"></div>' * a.get("satir", 3)
        return '<div class="kartlar">' + "".join(f'<div class="kart"><b>{md(k)}</b>{s}</div>' for k in a["kartlar"]) + "</div>"
    if "cizim_mm" in a: return f'<div class="ciz" style="height:{a["cizim_mm"]}mm"></div>'
    return '<div class="sat"></div>' * a.get("satir", 3)

def uyaran(u, ders):
    s = f'<div class="kutu t">{md(u["metin"])}</div>' if u.get("metin") else ""
    c = u.get("ciz")
    if c and c["tur"] == "tablo":
        s += (f'<div class="tb">{md(c["baslik"])}</div>' if c.get("baslik") else "") + tablo(c["basliklar"], c["satirlar"], c.get("genislik"), sinif="uy")
    elif c: s += f'<div class="svg">{ciz(c, ders)}</div>'
    return s

def bant(d, sinif, tema, alt):
    return (f'<div class="bant"><div class="ders"><small>{sinif}. SINIF</small>{tema[3]}</div>'
            f'<div class="ad"><small>{alt}</small>{md(d["baslik"])}</div></div>')

def ogrenci(d, sinif, tema, ders):
    s = bant(d, sinif, tema, "MAARİF ETKİNLİK")
    s += '<div class="kimlik"><span>Adı soyadı:</span><span class="k">Sınıfı:</span><span class="k">Tarih:</span></div>'
    s += (f'<div class="amac"><b class="v">Amaç:</b> {md(d["amac"])}<div class="r"><span><b class="v">Süre:</b> {md(d["sure"])}</span>'
          f'<span><b class="v">Çalışma:</b> {md(d["calisma"])}</span></div></div>')
    s += '<ol class="yon">' + "".join(f"<li>{md(y)}</li>" for y in d["yonerge"]) + "</ol>" + uyaran(d["uyaran"], ders)
    for g in d["gorevler"]:
        a = g["alan"]; kisa = "" if "kartlar" in a or len(a.get("tablo", {}).get("satirlar", [])) > 7 else " kisa"
        s += f'<div class="g{kisa}"><div class="gk"><div class="no">{g["no"]}</div><p>{md(g["kok"])}</p></div>{alan(a)}</div>'
    return s

def ogretmen(d, sinif, tema):
    o = d["ogretmen"]; li = lambda x: "<ul>" + "".join(f"<li>{md(i)}</li>" for i in x) + "</ul>"
    s = bant(d, sinif, tema, "MAARİF ETKİNLİK · ÖĞRETMEN SAYFASI")
    s += f'<div class="amac"><b class="v">Öğrenme çıktısı ve bileşen:</b> {md(o["bilesen"])}<div class="r"><span><b class="v">Etkinlik türü:</b> {md(d["sinif_kodu"])}</span><span><b class="v">Süre:</b> {md(d["sure"])}</span><span><b class="v">Çalışma:</b> {md(d["calisma"])}</span></div></div>'
    s += "<h2>Beklenen yanıtlar</h2>" + li(o["beklenen"]) + "<h2>Kabul edilen farklı yanıtlar</h2>" + li(o["kabul_edilen"])
    s += "<h2>Olası yanılgılar ve düzeltici sorular</h2>" + tablo(["Yanılgı", "Düzeltici soru"], [[y["yanilgi"], y["duzeltici_soru"]] for y in o["yanilgilar"]], sinif="uy")
    s += f'<h2>Uyarlama</h2><p><b class="v">Destek:</b> {md(o["destek"])}</p><p><b class="v">Zenginleştirme:</b> {md(o["zenginlestirme"])}</p>'
    if d.get("puanlama"):
        p = d["puanlama"]; bas = ["Ölçüt", "3 puan", "2 puan", "1 puan"]
        if str(p[0][0]).strip().lower().startswith("ölçüt"): bas, p = p[0], p[1:]
        s += "<h2>Dereceli puanlama</h2>" + tablo(bas, p, [2, 4, 4, 4], sinif="uy")
    return s

def bas(f):
    d = json.load(open(f, encoding="utf-8"))
    if "gorevler" not in d: return f"atlandı (eski biçim) {f}"
    k = d["kazanim"]; ders = "sosyal" if k.startswith("SB") else "inkilap"; sinif = k[3] if ders == "sosyal" else "8"; t = TEMA[ders]
    for ad, ic in ((f"{k}_Etkinlik", ogrenci(d, sinif, t, ders)), (f"{k}_Etkinlik_Ogretmen", ogretmen(d, sinif, t))):
        h = f'<!doctype html><html lang="tr"><meta charset="utf-8"><title>{ad}</title><style>{FONT}{CSS}:root{{--c:{t[0]};--cd:{t[1]};--cl:{t[2]}}}</style><body class="{"og" if "Ogretmen" in ad else ""}">{ic}</body></html>'
        with tempfile.TemporaryDirectory() as g:
            hp = os.path.join(g, "a.html"); open(hp, "w", encoding="utf-8").write(h)
            cikti = os.path.join(os.path.dirname(f), ad + ".pdf")
            subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--no-pdf-header-footer",
                            "--virtual-time-budget=5000", f"--user-data-dir={g}/ud", f"--print-to-pdf={cikti}", "file://" + hp], capture_output=True, timeout=120, check=True)
    return "ok " + k

if __name__ == "__main__":
    F = sorted(set(glob.glob(f"{KOK}/ortaokul_sosyal/*/*/etkinlik/*_etkinlik.json") + glob.glob(f"{KOK}/ortaokul_havuz/inkilap/**/etkinlik/*_etkinlik.json", recursive=True)))
    if sys.argv[1:]: F = [f for f in F if os.path.basename(f).replace("_etkinlik.json", "") in sys.argv[1:]]
    with ThreadPoolExecutor(4) as p:
        for r in p.map(bas, F): print(r, flush=True)
