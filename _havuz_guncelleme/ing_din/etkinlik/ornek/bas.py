#!/usr/bin/env python3
"""İngilizce ve Din etkinlik kâğıtlarını basar: python3 bas.py  →  <kod>_ogrenci.pdf, <kod>_ogretmen.pdf
İçerik din_8_2_3.py ve ing_E8_1_SI1.py içindedir; sayfalar(K) sayfa listesini, K.o öğretmen sürümü olduğunu verir."""
import importlib, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
KOK = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = ["/mnt/project-files/sayfa_duzeni/kod", KOK]
from a_duzeni import FONT, TEMA

CSS = """@page{size:A4;margin:0}*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font:10.6pt/1.36 'Source Sans 3',sans-serif;color:#1d1d1f}p{margin:0 0 1.4mm}ul{margin:0 0 1mm;padding-left:4.5mm}
.sf{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always}
.ust{height:20mm;background:var(--c);color:#fff;display:flex;font-family:Barlow}
.ust .d{background:var(--cd);width:61mm;padding:0 0 0 12mm;white-space:nowrap;display:flex;flex-direction:column;justify-content:center;font-weight:700;font-size:13.5pt;line-height:1.2;clip-path:polygon(0 0,100% 0,92% 100%,0 100%)}
.ust small{font-size:8.5pt;font-weight:600;letter-spacing:.8px}.ust .a{flex:1;padding-left:3mm;display:flex;flex-direction:column;justify-content:center;font-weight:700;font-size:15.5pt;line-height:1.15}.ust .a small{letter-spacing:0;font-size:9pt;font-weight:400}
.ust .k{width:52mm;margin:3mm 12mm 3mm 0;background:#fff;border-radius:1.5mm;color:#222;font-size:8.6pt;font-weight:600;padding:1.8mm 3mm;display:flex;flex-direction:column;justify-content:space-around}.ust .k span{display:flex;gap:2mm}.ust .k i{flex:1;border-bottom:.25mm solid #777}
.ic{padding:3.5mm 12mm 0;height:263mm;display:flex;flex-direction:column;gap:3mm}.sf.dv .ic{padding-top:9mm;height:283mm}
.amac{border:.3mm solid var(--c);background:var(--cl);border-radius:1.5mm;padding:1.4mm 3mm}.amac b{color:var(--cd)}
.alt{position:absolute;bottom:6mm;left:12mm;right:12mm;height:5mm;border-top:.3mm solid var(--c)}.alt b{position:absolute;left:50%;top:-2.6mm;transform:translateX(-50%);background:var(--c);color:#fff;border-radius:3mm;padding:0 4.5mm;font:700 9.5pt/5.2mm Barlow}
.g{border:.3mm solid var(--ck);border-radius:2mm;padding:2.4mm 3.2mm}.g>.b{display:flex;gap:2.6mm;margin-bottom:1.6mm}.g .n{flex:none;width:7mm;height:7mm;border-radius:50%;background:var(--c);color:#fff;font:700 11pt/7mm Barlow;text-align:center}
.g .e{font:700 7.8pt/1.2 Barlow;letter-spacing:.8px;color:var(--c)}.g .s{font-weight:600}
.l{height:8mm;border-bottom:.25mm solid #999}
table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:10pt}th{background:var(--c);color:#fff;font:700 9.4pt/1.2 Barlow;padding:1.3mm 1.6mm}td{border:.25mm solid var(--ck);padding:1.1mm 1.8mm;text-align:center;vertical-align:middle}td.sol{text-align:left}
.r{color:#b91c1c;font-weight:600}.y{border-left:.7mm solid #b91c1c;background:#fdeceb;color:#a11616;padding:1.2mm 2.6mm;font-size:10pt}
.kr{display:grid;grid-template-columns:1fr 1fr;gap:2.6mm}.kart{border:.35mm solid var(--c);border-radius:2mm;overflow:hidden}.kart h4{margin:0;background:var(--cl);color:var(--cd);font:700 10.6pt Barlow;padding:1.2mm 2.6mm;border-bottom:.3mm solid var(--c)}.kart div{padding:1mm 2.6mm;font-size:9.8pt;line-height:1.32}.kart b{color:var(--cd)}
.kr.uc{grid-template-columns:1fr 1fr 1fr}.kart .k{font-size:8.8pt;color:#555;text-align:right}
.iki{column-count:2;column-gap:7mm}.iki section{break-inside:avoid;margin-bottom:3mm}.iki h3{display:inline-block;margin:0 0 1mm;background:var(--cd);color:#fff;font:700 9.4pt Barlow;padding:.5mm 2.6mm;border-radius:1mm}
.f{display:flex;gap:4mm;align-items:center}.f>div{flex:1}
.bal{border-radius:3.5mm;padding:1.3mm 3mm;font-size:10pt;line-height:1.3}.bal b{color:var(--cd)}
svg text{font-family:'Source Sans 3'}"""

class K:
    def __init__(s, o, tr): s.o, s.tr = o, tr
    def c(s, t, bos=""): return f'<span class="r">{t}</span>' if s.o else bos            # hücre cevabı
    def y(s, t, n, h=8): return f'<div class="y">{t}</div>' if s.o else f'<div class="l" style="height:{h}mm"></div>' * n   # satırlı cevap
    def g(s, n, e, k, ic): return f'<div class="g"><div class="b"><div class="n">{n}</div><div><div class="e">{e}</div><div class="s">{k}</div></div></div>{ic}</div>'
    def t(s, bas, sat, gen, h=None, sol=()):
        st = f' style="height:{h}mm"' if h and not s.o else ""
        return ('<table><colgroup>' + "".join(f'<col style="width:{g}%">' for g in gen) + '</colgroup><tr>' + "".join(f"<th>{b}</th>" for b in bas) + "</tr>"
                + "".join(f"<tr{st}>" + "".join(f'<td class="{"sol" if i in sol else ""}">{x}</td>' for i, x in enumerate(r)) + "</tr>" for r in sat) + "</table>")

def resim(kod, mm, yer="center"):
    f = f"{KOK}/gorsel/{kod}.jpg"      # Gemini görseli gelene kadar yeri boş bırakılmaz
    return f'<div style="height:{mm}mm;flex:none;background:url(file://{f}) {yer}/cover;border-radius:1.5mm;padding:0"></div>' if os.path.exists(f) else ""

def ust(sol, ders, kucuk, ad, kunye):
    k = f'<div class="k"><span>{kunye[0]}<i></i></span><span>{kunye[1]}<i></i></span></div>' if kunye else ""
    return f'<div class="ust"><div class="d"><small>{sol}</small>{ders}</div><div class="a"><small>{kucuk}</small>{ad}</div>{k}</div>'

def belge(m, o):
    t = TEMA[m.TEMA]; k = K(o, m.TEMA == "din"); L = m.sayfalar(k); s = ""
    for i, (bas, ic) in enumerate(L):
        s += f'<div class="sf{"" if bas else " dv"}">{bas or ""}<div class="ic">{ic}</div><div class="alt"><b>{i+1}</b></div></div>'
    kod = {"ingilizce": ("#7c3aed44",), "din": ("#0f8b8d55",)}[m.TEMA][0]
    return f'<!doctype html><html lang="{"tr" if m.TEMA=="din" else "en"}"><meta charset="utf-8"><title>{m.AD}</title><style>{FONT}{CSS}:root{{--c:{t[0]};--cd:{t[1]};--cl:{t[2]};--ck:{kod}}}</style><body>{s}'

OLC = """<script>addEventListener('load',()=>document.fonts.ready.then(()=>{document.title='BOS '+[...document.querySelectorAll('.ic')].map(e=>
Math.round((e.getBoundingClientRect().bottom-e.lastElementChild.getBoundingClientRect().bottom)/3.78)).join(' ')}))</script>"""

def bas(is_):
    ad, o = is_; m = importlib.import_module(ad); f = f"{m.KOD}_{'ogretmen' if o else 'ogrenci'}"
    with tempfile.TemporaryDirectory() as g:
        open(g + "/a.html", "w", encoding="utf-8").write(belge(m, o) + OLC)
        cr = lambda *a: subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--no-pdf-header-footer",
                        "--virtual-time-budget=4000", f"--user-data-dir={g}/ud", *a, "file://" + g + "/a.html"], capture_output=True, text=True, timeout=120).stdout
        bos = re.search("<title>BOS ([-\\d ]+)", cr("--dump-dom")).group(1); cr(f"--print-to-pdf={KOK}/{f}.pdf")
    return f"{f}: sayfa altı boşluk mm {bos}" + ("  TAŞMA" if "-" in bos else "")

if __name__ == "__main__":
    with ThreadPoolExecutor(4) as p: print(*p.map(bas, [(a, o) for a in ("din_8_2_3", "ing_E8_1_SI1") for o in (0, 1)]), sep="\n")
