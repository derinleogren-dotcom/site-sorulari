#!/usr/bin/env python3
"""Ortaokul etkinlik dizgisi: <KOD>_E?.py (sözlük E) -> <KOD>_E?_ogrenci.pdf + _ogretmen.pdf + .json
Kullanım: python3 _kod/etkinlik.py F.8.3.1.1_E4.py [...]
E["istem"] = {görsel adı: İngilizce istem}; görsel gorseller/<ad>.jpg|png olarak gelince kendiliğinden yerleşir.
Kurallar denetle() içinde; "HATA" kalmadan etkinlik bitmiş sayılmaz.
Sayfalar elle bölünür; taşma bulunursa çıkış kodu 1 olur. Yazı alanları sayfada kalan boşluğu paylaşır."""
import base64, json, re, runpy, subprocess, sys, tempfile
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
FONT = Path(__file__).resolve().parent / "fonts"
C, CD, CL = "#15936b", "#0b5e44", "#e6f5ef"
CSS = """
@page{size:A4;margin:0}*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font-family:'Source Sans 3',sans-serif;font-size:10.6pt;line-height:1.36;color:#1d1d1f;font-feature-settings:'liga' 0,'calt' 0}
p{margin:0 0 1mm}
.s{width:210mm;height:297mm;break-after:page;padding:0 12mm 13mm;position:relative;display:flex;flex-direction:column;gap:3.2mm;overflow:hidden}
.s:last-child{break-after:auto}.s.dv{padding-top:10mm}
.bant{display:flex;margin:0 -12mm;background:var(--c);color:#fff;min-height:20mm;font-family:Barlow;flex:none}
.bant .d{background:var(--cd);padding:0 10mm 0 12mm;display:flex;flex-direction:column;justify-content:center;font-weight:800;font-size:14pt;clip-path:polygon(0 0,100% 0,92% 100%,0 100%)}
.bant .d small{font-size:8.5pt;font-weight:600;letter-spacing:1.4px}
.bant .b{flex:1;display:flex;flex-direction:column;justify-content:center;padding-left:4mm}.bant .b b{font-size:16.5pt;line-height:1.1}.bant .b span{font-size:9pt}
.ad{background:#fff;color:#444;border-radius:2mm;margin:3mm 12mm 3mm 3mm;padding:1.5mm 3mm;font:600 8.4pt 'Source Sans 3';display:flex;flex-direction:column;justify-content:space-around;width:52mm}
.ad i{display:flex;font-style:normal;gap:1.5mm}.ad i:after{content:'';flex:1;border-bottom:.25mm solid #999}
.ku{display:flex;gap:3mm;font-size:9.4pt;background:var(--cl);border:.3mm solid var(--c);border-radius:1.8mm;padding:1.6mm 3mm;flex:none}.ku b{color:var(--cd)}.ku div:first-child{flex:1}.ku div+div{white-space:nowrap}
.uy{display:grid;gap:4mm;align-items:center;flex:none}.uy.yan{grid-template-columns:1fr var(--en)}.uy img{width:100%;border-radius:2mm;display:block}
.eks{height:42mm;border:.4mm dashed #bbb;border-radius:2mm;display:flex;align-items:center;justify-content:center;color:#999;font-size:9pt}
.g{border:.35mm solid #b9d9cd;border-radius:2.2mm;padding:2.4mm 3mm;display:flex;flex-direction:column;gap:1.8mm;flex:0 0 auto}.g.es{flex:1 0 auto}
.gb{display:grid;grid-template-columns:7mm 1fr;gap:2.4mm}.no{width:7mm;height:7mm;border-radius:50%;background:var(--c);color:#fff;font:800 11pt Barlow;display:flex;align-items:center;justify-content:center}
.tur{font:700 8pt Barlow;letter-spacing:.8px;color:var(--c);text-transform:uppercase;display:block;margin-bottom:.2mm}.gb .k{font-weight:600}
.sat{min-height:calc(var(--n)*7.2mm);flex:1 0 auto;background:repeating-linear-gradient(#fff 0 6.9mm,#a8a8a8 6.9mm 7.2mm)}
.kut{flex:1 0 auto;border:.3mm solid #bbb;border-radius:1.5mm;position:relative}.kut svg{position:absolute;inset:0;width:100%;height:100%}
.cz svg{display:block;margin:0 auto;max-width:100%}
table{border-collapse:collapse;width:100%;font-size:9.6pt;line-height:1.25}th{background:var(--c);color:#fff;font-weight:700;padding:1.2mm 1.6mm;border:.25mm solid var(--c)}td{border:.25mm solid #a9c9bd;padding:1.2mm 1.6mm;text-align:center;height:var(--h,8mm)}
td.l{text-align:left}td.o{color:#555;font-style:italic}
.cv{color:#c01f1f;font-weight:600}.g .cv.p{border-left:.8mm solid #c01f1f;background:#fdeeee;padding:1.2mm 2.4mm;font-weight:500;font-size:9.6pt}
ol.y{margin:0;padding-left:6mm}ol.y li{margin-bottom:.7mm}ol.y li::marker{font-weight:700;color:var(--cd)}ul{margin:0;padding-left:5mm}
.kt{border-radius:2.2mm;padding:2.2mm 3mm;flex:none}.kt h4{margin:0 0 .8mm;font:700 10.5pt Barlow;color:var(--cd)}.kt.guv{background:#fff4e0;border:.4mm solid #e39a1b}.kt.guv h4{color:#9a5d00}.kt.mal,.kt.bas{background:#f5f8f7;border:.3mm solid #cfdcd7}
.iki{display:grid;grid-template-columns:1fr 1fr;gap:3.2mm;flex:none}.iki.es{flex:1 0 auto}
.kar{display:grid;grid-template-columns:repeat(var(--k),1fr);gap:2.6mm;flex:none}.kar>div{border:.35mm solid var(--c);border-radius:2mm;overflow:hidden;font-size:9.1pt;line-height:1.28}.kar h4{margin:0;background:var(--cd);color:#fff;font:700 10pt Barlow;padding:1.2mm 2.4mm}.kar p{padding:.7mm 2.4mm 0;margin:0}.kar p:last-child{padding-bottom:1.5mm}.kar p b{color:var(--cd)}
.rb td{font-size:8.9pt;height:auto;text-align:left}.rb td:last-child{width:14mm}
.sn{position:absolute;bottom:4.5mm;left:12mm;right:12mm;border-top:.35mm solid var(--c);display:flex;justify-content:center}.sn b{background:var(--c);color:#fff;border-radius:3mm;padding:.2mm 4mm;margin-top:-2.4mm;font:700 9pt Barlow}
.og{columns:2;column-gap:8mm;font-size:9.8pt}.og section{break-inside:avoid;margin-bottom:3mm}.og h4{display:inline-block;margin:0 0 1mm;background:var(--cd);color:#fff;border-radius:1mm;padding:.3mm 2.4mm;font:700 9.6pt Barlow}
"""

# her sayfada içeriğin alt sınırını (mm) ölçer, sonra PDF basar
JS = """
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),g=await b.newPage(),o=[];
for(const [h,p] of JSON.parse(process.argv[1])){await g.goto('file://'+h);await g.evaluate(()=>document.fonts.ready.then(()=>0));
o.push(await g.evaluate(()=>[...document.querySelectorAll('.s')].map(s=>{const r=s.getBoundingClientRect(),m=r.height/297;let y=0;for(const c of s.children)if(!c.classList.contains('sn'))y=Math.max(y,c.getBoundingClientRect().bottom-r.top);return Math.round(y/m)})));
await g.pdf({path:p,preferCSSPageSize:true,printBackground:true})}
console.log(JSON.stringify(o));await b.close()})()
"""

def b64(p): return "data:image/%s;base64,%s" % ("png" if p.suffix == ".png" else "jpeg", base64.b64encode(p.read_bytes()).decode())
def gorsel(ad):
    for u in (".jpg", ".png"):
        p = KOK / "gorseller" / (ad + u)
        if p.exists(): return f'<img src="{b64(p)}">'
    return f'<div class="eks">Görsel hazırlanıyor</div>'
def cevap(c): return f'<div class="cv p">{c}</div>' if c else ""

def tablo(t, og):
    """satir hücresi: metin | ('?', cevap) boş hücre | ('o', metin) çözülmüş örnek"""
    h = "".join(f"<th{' style=width:'+g if g else ''}>{b}</th>" for b, g in zip(t["bas"], t.get("gen", [""] * len(t["bas"]))))
    r = ""
    for s in t["satir"]:
        r += "<tr>"
        for x in s:
            if isinstance(x, tuple) and x[0] == "?": r += f'<td class="cv">{x[1] if og else ""}</td>'
            elif isinstance(x, tuple): r += f'<td class="o">{x[1]}</td>'
            else: r += f"<td>{x}</td>"
        r += "</tr>"
    return f'<table style="--h:{t.get("yuk", 8)}mm"><tr>{h}</tr>{r}</table>'

def blok(b, og):
    t = b["t"]
    if t == "uyaran":
        g = gorsel(b["gorsel"]) if b.get("gorsel") else ""
        return f'<div class="uy {"yan" if g else ""}" style="--en:{b.get("en", 78)}mm"><div>{b["metin"]}</div>{g}</div>'
    if t == "gorev":
        ic = f'<div class="gb"><div class="no">{b["no"]}</div><div class="k"><span class="tur">{b["tur"]}</span>{b["k"]}</div></div>'
        if b.get("ciz"): ic += f'<div class="cz">{b["ciz"]}</div>'
        if b.get("tablo"): ic += tablo(b["tablo"], og)
        es = 0
        if og: ic += cevap(b.get("cev"))
        if b.get("kutu") and not (og and b.get("kutu_gizle")): ic += f'<div class="kut" style="min-height:{b["kutu"]}mm">{b.get("zemin", "")}</div>'; es = not og
        if b.get("satir") and not og: ic += f'<div class="sat" style="--n:{b["satir"]}"></div>'; es = 1
        return f'<div class="g {"es" if es else ""}">{ic}</div>'
    if t == "iki":
        ic = "".join(blok(x, og) for x in b["b"]); return f'<div class="iki {"es" if any(x.get("satir") for x in b["b"]) and not og else ""}">{ic}</div>'
    if t in ("guv", "mal", "bas"):
        ad = {"guv": "Güvenlik", "mal": "Malzemeler (grup başına)", "bas": "İşlem basamakları"}[t]; e = ("ol class=y", "ol") if t == "bas" else ("ul", "ul")
        return f'<div class="kt {t}"><h4>{b.get("ad", ad)}</h4><{e[0]}>' + "".join(f"<li>{x}</li>" for x in b["m"]) + f"</{e[1]}></div>"
    if t == "yonerge": return '<div class="kt mal"><h4>Yönerge</h4><ol class="y">' + "".join(f"<li>{x}</li>" for x in b["m"]) + "</ol></div>"
    if t == "kart":
        return f'<div class="kar" style="--k:{b.get("k", 2)}">' + "".join(f"<div><h4>{k[0]}</h4>" + "".join(f"<p><b>{a}:</b> {m}</p>" for a, m in k[1]) + "</div>" for k in b["m"]) + "</div>"
    if t == "rubrik":
        r = "".join(f"<tr><td><b>{x[0]}</b></td>" + "".join(f"<td>{y}</td>" for y in x[1:]) + "<td></td></tr>" for x in b["m"])
        return f'<div class="rb"><table><tr><th>Ölçüt</th><th>Geliştirilmeli (1)</th><th>Kısmen yeterli (2)</th><th>Yeterli (3)</th><th>Puan</th></tr>{r}</table></div>'
    raise ValueError(t)

def sayfalar(E, og):
    s = []
    for i, bl in enumerate(E["sayfalar"]):
        ust = ""
        if i == 0:
            ust = f'<div class="bant"><div class="d"><small>{E["sinif"]}. SINIF</small>FEN BİLİMLERİ</div><div class="b"><span>Etkinlik · {E["bicim"]} · {E["sure"]}</span><b>{E["baslik"]}</b></div><div class="ad"><i>Ad Soyad</i><i>Sınıf / Tarih</i></div></div>'
            ust += f'<div class="ku"><div><b>Amaç:</b> {E["amac"]}</div></div>'
        s.append(f'<div class="s {"" if i == 0 else "dv"}">{ust}{"".join(blok(b, og) for b in bl)}')
    if og:
        o = "".join(f"<section><h4>{a}</h4>" + ("<ul>" + "".join(f"<li>{x}</li>" for x in m) + "</ul>" if isinstance(m, list) else f"<p>{m}</p>") + "</section>" for a, m in E["ogretmen"])
        s.append(f'<div class="s"><div class="bant"><div class="d"><small>{E["sinif"]}. SINIF</small>ÖĞRETMEN SAYFASI</div><div class="b"><span>{E["kod"]} · {E["tur"]}</span><b>{E["baslik"]}</b></div></div><div class="ku"><div><b>{E["kod"]}</b> {E["kazanim"]}</div></div><div class="og">{o}</div>')
    return "".join(x + f'<div class="sn"><b>{i + 1}</b></div></div>' for i, x in enumerate(s))

EMIR = re.compile(r"\b\w+(?:ınız|iniz|unuz|ünüz)\b(?=[ .,;:!?)]|$)")
def denetle(p, E):
    h, b = [], [x for s in E["sayfalar"] for y in s for x in (y["b"] if y["t"] == "iki" else [y])]
    g = [x for x in b if x["t"] == "gorev"]; es = p.stem.split("_E")[1][0]
    d = [x for x in KOK.parent.glob(f"*_sinif/{E['kod']}_*/site.json")]
    if not d: h.append("kazanım klasörü yok")
    elif json.load(open(d[0]))["ad"] != E["kazanim"]: h.append("kazanım metni havuzdakiyle aynı değil")
    if [x["no"] for x in g] != list(range(1, len(g) + 1)): h.append("görev numaraları sıralı değil")
    if len(g) < (3 if es in "13" else 4): h.append("görev sayısı az")
    for x in g:
        if not x.get("cev") and not any(isinstance(c, tuple) and c[0] == "?" and c[1] for s in x.get("tablo", {}).get("satir", []) for c in s): h.append(f"görev {x['no']}: beklenen yanıt yok")
        if not (x.get("satir") or x.get("kutu") or x.get("tablo") or x.get("ciz")): h.append(f"görev {x['no']}: yanıt alanı yok")
        n = len([e for e in EMIR.findall(re.sub("<[^>]+>", " ", re.sub("“[^”]*”", "", x["k"]))) if not re.search("(ğ|s|kend)[ıiuü]n[ıiuü]z$", e)]) 
        if n > 2: h.append(f"görev {x['no']}: {n} emir var, en çok 2")
    if any(re.search(r"(^|\s)[A-D]\)", x["k"]) for x in g): h.append("çoktan seçmeli görünümü")
    t = {x["t"] for x in b}; o = " ".join(a.lower() for a, _ in E["ogretmen"])
    if es == "4" and not {"guv", "mal", "bas", "rubrik"} <= t: h.append("deney: güvenlik, malzeme, basamak, rubrik gerekli")
    if es in "56" and "rubrik" not in t: h.append("rubrik gerekli")
    if es == "1" and "rubrik" in t: h.append("keşif puanlanmaz")
    for s in ("yanılgı", "destek", "zengin", "dayanak"):
        if s not in o: h.append(f"öğretmen sayfasında '{s}' yok")
    for a in [x["gorsel"] for x in b if x.get("gorsel")]:
        if a not in E.get("istem", {}) and not any((KOK / "gorseller" / (a + u)).exists() for u in (".jpg", ".png")): h.append(f"{a}: istem yok")
    if not any(x.get("gorsel") for x in b): h.append("sahne görseli yok")
    return h

def main():
    hata = 0
    font = (FONT / "fonts.css").read_text()
    font = re.sub(r"url\(([^)]+)\)", lambda m: "url(data:font/woff2;base64," + base64.b64encode((FONT / m.group(1)).read_bytes()).decode() + ")", font)
    with tempfile.TemporaryDirectory() as td:
        is_ = []
        for a in sys.argv[1:]:
            p = Path(a).resolve(); E = runpy.run_path(str(p))["E"]
            for x in denetle(p, E): print(f"HATA {p.stem}: {x}"); hata = 1
            json.dump(E, open(p.with_suffix(".json"), "w"), ensure_ascii=False, indent=1)
            for tur in ("ogrenci", "ogretmen"):
                h = Path(td) / f"{p.stem}_{tur}.html"
                h.write_text(f'<html lang="tr"><meta charset="utf-8"><style>{font}:root{{--c:{C};--cd:{CD};--cl:{CL}}}{CSS}</style><body>{sayfalar(E, tur == "ogretmen")}</body></html>')
                is_.append([str(h), str(p.with_name(f"{p.stem}_{tur}.pdf"))])
        r = subprocess.run(["node", "-e", JS, json.dumps(is_)], capture_output=True, text=True)
        if r.returncode: sys.exit(r.stderr)
        for (h, _), t in zip(is_, json.loads(r.stdout)):
            print(Path(h).stem, "sayfa altları (mm):", t)
            if max(t) > 285: print("  HATA: taşma"); hata = 1
            if "_ogrenci" in h and min(t) < 235: print("  UYARI: sayfanın altı boş, yanıt alanını büyüt")
    sys.exit(hata)
main()
