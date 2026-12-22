#!/usr/bin/env python3
"""Etkinlikleri denetler ve basar.  python3 bas.py [d7|d8|i7|i8|8.1.2 …] [--istem DOSYA] [-n: yalnız denetle]
Çıktı: birim klasöründe etkinlik/<kod>_Etkinlik.pdf (öğrenci) ve <kod>_Etkinlik_Ogretmen.pdf"""
import importlib, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import kit
from kit import D, BURA
from a_duzeni import FONT, TEMA
R = os.path.dirname(os.path.dirname(os.path.dirname(BURA)))
sys.path.insert(1, os.path.dirname(BURA)); from yama import yollar, taban
SINIF = {"E1": "Keşif (konudan önce)", "E2": "Yapılandırma (konu sırasında)", "E3": "Pekiştirme (konu bitince)", "E4": "Deney ve inceleme", "E5": "Karar ve ürün (konu sonu)", "E6": "Bütünleştirme (tema sonu)"}

CSS = """@page{size:A4;margin:0}*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font:10.6pt/1.36 'Source Sans 3',sans-serif;color:#1d1d1f}p{margin:0 0 1.4mm}p.p{margin:0}ul{margin:0 0 1mm;padding-left:4.5mm}
.sf{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always}
.ust{height:20mm;background:var(--c);color:#fff;display:flex;font-family:Barlow}
.ust .d{background:var(--cd);width:61mm;padding:0 0 0 12mm;white-space:nowrap;display:flex;flex-direction:column;justify-content:center;font-weight:700;font-size:13.5pt;line-height:1.2;clip-path:polygon(0 0,100% 0,92% 100%,0 100%)}
.ust small{font-size:8.5pt;font-weight:600;letter-spacing:.8px}.ust .a{flex:1;padding-left:3mm;display:flex;flex-direction:column;justify-content:center;font-weight:700;font-size:15pt;line-height:1.12}.ust .a small{letter-spacing:0;font-size:9pt;font-weight:400}
.ust .k{width:50mm;margin:3mm 12mm 3mm 2mm;background:#fff;border-radius:1.5mm;color:#222;font-size:8.6pt;font-weight:600;padding:1.8mm 3mm;display:flex;flex-direction:column;justify-content:space-around}.ust .k span{display:flex;gap:2mm}.ust .k i{flex:1;border-bottom:.25mm solid #777}
.ic{padding:3.5mm 12mm 0;height:263mm;display:flex;flex-direction:column;gap:3mm}.sf.dv .ic{padding-top:9mm;height:283mm}.ic>*{flex:none}
.amac{border:.3mm solid var(--c);background:var(--cl);border-radius:1.5mm;padding:1.4mm 3mm}.amac b{color:var(--cd)}
.alt{position:absolute;bottom:6mm;left:12mm;right:12mm;height:5mm;border-top:.3mm solid var(--c)}.alt b{position:absolute;left:50%;top:-2.6mm;transform:translateX(-50%);background:var(--c);color:#fff;border-radius:3mm;padding:0 4.5mm;font:700 9.5pt/5.2mm Barlow}
.g{border:.3mm solid var(--ck);border-radius:2mm;padding:2.4mm 3.2mm}.g>.b{display:flex;gap:2.6mm;margin-bottom:1.6mm}.g .n{flex:none;width:7mm;height:7mm;border-radius:50%;background:var(--c);color:#fff;font:700 11pt/7mm Barlow;text-align:center}
.g .e{font:700 7.8pt/1.2 Barlow;letter-spacing:.8px;color:var(--c)}.g .s{font-weight:600}.g>*+*:not(.l){margin-top:1.8mm}.g .p{margin-top:1.4mm}
.l{border-bottom:.25mm solid #999}.cz{border:.35mm dashed var(--c);border-radius:2mm}
table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:10pt}th{background:var(--c);color:#fff;font:700 9.4pt/1.2 Barlow;padding:1.3mm 1.6mm}td{border:.25mm solid var(--ck);padding:1.1mm 1.8mm;text-align:center;vertical-align:middle}td.sol{text-align:left}
table.kes td{border:.35mm dashed #777}
.r{color:#b91c1c;font-weight:600}.y{border-left:.7mm solid #b91c1c;background:#fdeceb;color:#a11616;padding:1.2mm 2.6mm;font-size:10pt}
.kr{display:grid;gap:2.4mm}.kart{border:.35mm solid var(--c);border-radius:2mm;overflow:hidden;background:#fff}.ks .kart{border:.4mm dashed #666}.kart h4,.mt h4,.bg h4{margin:0;background:var(--cl);color:var(--cd);font:700 10.4pt Barlow;padding:1.1mm 2.6mm;border-bottom:.3mm solid var(--c)}.kart>div:not(.rs){padding:1.2mm 2.6mm;font-size:9.8pt;line-height:1.32}.kart b{color:var(--cd)}
.rs{border-radius:1.5mm;flex:none}.kart .rs{border-radius:0}
.sh{background:var(--cl);border-radius:3mm;padding:2.6mm;display:grid;gap:2mm}.bal{border-radius:3.5mm;padding:1.3mm 3mm;font-size:10pt;line-height:1.3;background:#fff;border:.25mm solid var(--ck)}.bal b{color:var(--cd)}.bal.ko{background:var(--cd);color:#fff;justify-self:end;max-width:88%}.bal.ko b{color:#fff}
.kn{display:flex;flex-direction:column;gap:1.4mm}.kk{display:flex;gap:2.5mm;align-items:center}.kk b{width:19mm;flex:none;color:var(--cd)}.kk>div{flex:1;background:var(--cl);border-radius:2.5mm;padding:1.1mm 3mm}.kk>div.bs{background:#fff;border:.3mm solid var(--c)}
.f{display:flex;gap:4mm;align-items:center}.f>div{min-width:0}
.kt{background:var(--cl);border-radius:2mm;padding:1.6mm 3mm}.kt b,.mt b{color:var(--cd)}.mt{border:.3mm solid #cdbf9a;background:#fffdf4;border-radius:1.5mm;overflow:hidden;padding:2mm 3.2mm}.mt h4{margin:-2mm -3.2mm 1.6mm;background:#f6edd2;color:#5b4a17;border-color:#cdbf9a}.mt p:last-child{margin:0}
.bg{border:.35mm solid #777;background:#fff}.bg h4{text-align:center}.bg div{display:flex;border-top:.2mm solid #bbb;font-size:9.8pt}.bg div>b{width:38%;background:#f5f5f5;padding:.9mm 2.4mm}.bg div>span{flex:1;padding:.9mm 2.4mm}
.ak{display:flex;align-items:center;gap:1mm}.ak>div{flex:1;align-self:stretch;border:.35mm solid var(--c);border-radius:2mm;padding:1.2mm 1.6mm;font-size:9.5pt;line-height:1.25;text-align:center;display:flex;align-items:center;justify-content:center;background:#fff}.ak i{color:var(--c);font-style:normal;font-size:12pt}
.zk{font:9px/1.22 'Source Sans 3';text-align:center;border:.7px solid var(--c);border-radius:4px;height:60px;padding:2px 3px;display:flex;align-items:center;justify-content:center;background:#fff}
.bl{font:700 11pt Barlow;color:var(--cd)}
.iki{column-count:2;column-gap:7mm}.iki section{break-inside:avoid;margin-bottom:2.6mm}.iki h3{display:inline-block;margin:0 0 1mm;background:var(--cd);color:#fff;font:700 9.4pt Barlow;padding:.5mm 2.6mm;border-radius:1mm}
svg{display:block}svg text{font-family:'Source Sans 3'}"""

JS = """<script>addEventListener('load',()=>document.fonts.ready.then(()=>{const mm=3.7795,ogr=%d,K=document.getElementById('k'),ust=K.dataset.ust,B=[...K.children],not=[];let ic,n=0;
const sayfa=u=>{const s=document.createElement('div');s.className='sf'+(u?'':' dv');s.innerHTML=u+'<div class="ic"></div><div class="alt"><b>'+(++n)+'</b></div>';document.body.appendChild(s);ic=s.querySelector('.ic')};
const bos=()=>ic.getBoundingClientRect().bottom-ic.lastElementChild.getBoundingClientRect().bottom;const sf=[];
const boy=k=>B.forEach(b=>{b.querySelectorAll('.es').forEach(e=>{const v=(e.dataset.h*k)+'mm';e.style.height=v;if(e.style.minHeight)e.style.minHeight=v})});
const diz=()=>{document.querySelectorAll('.sf').forEach(x=>x.remove());n=0;sf.length=0;not.length=0;sayfa(ust);sf.push(ic);for(const b of B){if(b.className=='yeni'){sayfa(b.dataset.ust||'');sf.push(ic);continue}ic.appendChild(b);if(bos()<0&&ic.children.length>1){sayfa('');sf.push(ic);ic.appendChild(b)}if(bos()<0)not.push('TAŞMA s'+n+' '+Math.round(-bos()/mm)+'mm')}return n};
let en=diz();if(!ogr){let iyi=1;for(const k of [.9,.8,.72]){boy(k);const m=diz();if(m<en){en=m;iyi=k}}boy(iyi);diz();var kat=iyi}
K.remove();if(!ogr)for(ic of sf){const es=[...ic.querySelectorAll('.es')];if(!es.length)continue;const t=[...new Set(es.map(e=>e.getBoundingClientRect().top))].length;let a=kat,u=1.75;for(let i=0;i<9;i++){const m=(a+u)/2;es.forEach(e=>{const v=(e.dataset.h*m)+'mm';e.style.height=v;if(e.parentElement.className=='ak')e.style.minHeight=v});if(bos()>6)a=m;else u=m}es.forEach(e=>{const v=(e.dataset.h*a)+'mm';e.style.height=v})}
document.querySelectorAll('.g .s,.kart,.bal,td').forEach(e=>{if(e.scrollWidth>e.clientWidth+3)not.push('ENİNE '+e.textContent.slice(0,40))});document.querySelectorAll('.zk').forEach(e=>{if(e.scrollHeight>e.clientHeight+2)not.push('ZAMAN '+e.textContent.slice(0,30))});
document.title='BOS '+sf.map(x=>{ic=x;return Math.round(bos()/mm)}).join(' ')+' | '+not.join('; ')}))</script>"""


def ust(sol, ders, kucuk, ad, kunye=None):
    k = f'<div class="k"><span>{kunye[0]}<i></i></span><span>{kunye[1]}<i></i></span></div>' if kunye else ""
    return f'<div class="ust"><div class="d"><small>{sol}</small>{ders}</div><div class="a"><small>{kucuk}</small>{ad}</div>{k}</div>'.replace('"', "&quot;")


def cikti(e):
    q = taban(yollar(e["hat"], e["birim"])["T"])["sorular"][0]["ogrenme_ciktisi"]; k, _, m = q.partition(" ")
    return k.rstrip("."), m


def belge(e, o):
    tr = e["hat"][0] == "d"; D.o = bool(o); D.no = 0; D.tr = tr; t = TEMA["din" if tr else "ingilizce"]; D.renk = t[0]; s = e["hat"][1]; kd, cm = cikti(e); g = e["ogr"]
    bant = ust(f"{s}. SINIF" if tr else f"GRADE {s}", "DİN KÜLTÜRÜ" if tr else "ENGLISH", f"{'Etkinlik' if tr else 'Activity'} · {e['bicim']} · {e['sure']} {'dakika' if tr else 'minutes'}" if isinstance(e["sure"], int) else f"{'Etkinlik' if tr else 'Activity'} · {e['bicim']} · {e['sure']}", e["ad"], None if o else (("Ad Soyad", "Sınıf / Tarih") if tr else ("Name", "Class / Date")))
    ic = f'<div class="amac"><b>{"Amaç" if tr else "Aim"}:</b> {e["amac"]}</div>' + "".join(e["blok"]())
    if o:
        D.tr = True; h = lambda b, i: f"<section><h3>{b}</h3>{i}</section>" if i else ""; li = lambda x: "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>" if x else ""; p = lambda x: f"<p>{x}</p>" if x else ""
        ic += f'<div class="yeni" data-ust="{ust(f"{s}. SINIF", "ÖĞRETMEN SAYFASI", f"{kd} · {e["sinif"]} {SINIF[e["sinif"]]}", e["ad"])}"></div><div class="amac"><b>{kd}</b> {cm}</div>'
        if g["metin"]: ic += kit.METIN(g["metin"], "Sesli okunacak metin (iki kez, doğal hızda)")
        ic += '<div class="iki">' + h("Uygulama", li(g["uyg"])) + h("Kabul edilen farklı yanıtlar", li(g["kabul"])) + h("Olası yanılgılar ve sorulacak soru", li(g["yan"])) + h("Bilgi notu", p(g["not_"])) + h("Destek", p(g["destek"])) + h("Zenginleştirme", p(g["zengin"])) + h("Dayanak", p(f"{'Program' if tr else 'TYMM 2025 İngilizce programı,' if s in '56' else '2018 İngilizce programı,'} {kd}. {g['dayanak'] or 'Kişiler ve olaylar kurgudur.'}")) + "</div>"
        if g["rub"]: ic += "<div>" + kit.T(["Ölçüt", "Yeterli (3)", "Kısmen yeterli (2)", "Geliştirilmeli (1)"], g["rub"], [19, 27, 27, 27]) + "</div>"
    ic = re.sub(r"(?<=[\w.)])'(?=\w)", "’", ic)
    return f'<!doctype html><html lang="{"tr" if tr else "en"}"><meta charset="utf-8"><title>x</title><style>{FONT}{CSS}:root{{--c:{t[0]};--cd:{t[1]};--cl:{t[2]};--ck:{t[0]}55}}</style><body><div id="k" data-ust="{bant}">{ic}</div>{JS % o}'


def kod(e): return cikti(e)[0]
def klasor(e):
    t, h = os.path.dirname(yollar(e["hat"], e["birim"])["T"]), e["hat"]
    if h not in ("i6", "i7"): t = os.path.dirname(t)          # test/ klasörünün bir üstü
    return os.path.join(R, t, "Etkinlik" if h == "i8" else "etkinlik")


def bas(is_):
    e, o, html, yalniz = is_; f = f"{kod(e)}_Etkinlik{'' if e['no'] == 1 else e['no']}{'_Ogretmen' if o else ''}"
    with tempfile.TemporaryDirectory() as g:
        open(g + "/a.html", "w", encoding="utf-8").write(html)
        cr = lambda *a: subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--no-pdf-header-footer", "--virtual-time-budget=4000", f"--user-data-dir={g}/ud", *a, "file://" + g + "/a.html"], capture_output=True, text=True, timeout=120).stdout
        m = re.search("<title>BOS (.*?)</title>", cr("--dump-dom")); m = m.group(1) if m else "ÖLÇÜLEMEDİ"
        if not yalniz: os.makedirs(klasor(e), exist_ok=True); cr(f"--print-to-pdf={klasor(e)}/{f}.pdf")
    return f"{e['hat']} {f}: {m}"


def denetle(e):
    h = []; D.o = True; D.no = 0; D.tr = e["hat"][0] == "d"; t = "".join(e["blok"]()); g = e["ogr"]; duz = re.sub(r"<[^>]+>", " ", t)
    if D.no < 3: h.append("3'ten az görev")
    if 'class="r"' not in t and 'class="y"' not in t: h.append("cevap yok")
    if re.search(r"\b[A-D]\) .*\b[B-D]\) .*\bC\) .*\bD\) ", duz): h.append("çoktan seçmeli olabilir")
    if len(g["yan"]) < 2: h.append("yanılgı < 2")
    if e["sinif"] in ("E5", "E6") and not g["rub"]: h.append("dereceli puanlama yok")
    if "—" in duz: h.append("uzun çizgi")
    if not re.search("svg|kart|bal|mt|bg|ak|table", t): h.append("uyaran yok")
    return h


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("-")]; ist = sys.argv[sys.argv.index("--istem") + 1] if "--istem" in sys.argv else None
    if ist: a.remove(ist)
    for m in ("d5", "d6", "d7", "d8", "i5", "i6", "i7", "i8"):
        if os.path.exists(f"{BURA}/{m}.py"): importlib.import_module(m)
    L = [e for e in kit.LISTE if not a or e["hat"] in a or e["birim"] in a]; H = 0
    for e in L:
        for x in denetle(e): print("!", e["hat"], e["birim"], x); H += 1
    J = [(e, o, belge(e, o), "-n" in sys.argv) for e in L for o in (0, 1)]
    with ThreadPoolExecutor(4) as p: print(*p.map(bas, J), sep="\n")
    print(len(L), "etkinlik, hata", H)
    if ist: open(ist, "w", encoding="utf-8").write("\n\n".join(f"=== {k}\n{v}" for k, v in kit.ISTEM.items()) + "\n"); print(len(kit.ISTEM), "istem")
