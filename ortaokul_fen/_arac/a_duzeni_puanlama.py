#!/usr/bin/env python3
"""A düzeni (Renkli Soru Bankası) - bütün dersler için ortak sayfa şablonu.

Kullanım:
  python3 a_duzeni.py <set klasörü ya da sorular.json> [--cozumlu] [-o cikti.pdf] [--html] [--sinif-ton]

- Çift sütun, ders rengiyle başlık bandı, kazanım şeridi, renkli soru sekmesi, halkalı şıklar.
- Altta yalnızca sayfa numarası (Mert'in isteği: başka yazı yok).
- Test (secenekler) ve OYSS / açık uçlu (parts) sorularını tanır; ikisi aynı sette de olabilir.
- Öğrenci baskısında son soruların ardına cevap anahtarı; --cozumlu baskıda doğru şık işaretli,
  her sorunun altında kısa çözüm, açık uçlularda beklenen cevap.
- Renk ders_kod'dan gelir (TEMA). --sinif-ton: ders rengi sabit, sınıfa göre ton koyulaşır.
Sayfalama tarayıcıda yapılır (soru bölünmez, sütun dolunca yan sütuna, sonra yeni sayfaya geçer).
"""
import argparse, html, json, re, subprocess, sys, tempfile
from pathlib import Path

BURASI = Path(__file__).resolve().parent
FONT = (BURASI / "fonts/fonts.css").read_text().replace("url(", f"url(file://{BURASI}/fonts/")

# ders_kod -> (ana, koyu, açık zemin, banttaki ad)
TEMA = {
    "fen":       ("#15936b", "#0b5e44", "#e6f5ef", "FEN BİLİMLERİ"),
    "matematik": ("#2563eb", "#1e3a8a", "#e8efff", "MATEMATİK"),
    "turkce":    ("#d63a3a", "#8f1d1d", "#fdecec", "TÜRKÇE"),
    "sosyal":    ("#e07a12", "#93500c", "#fdf1e3", "SOSYAL BİLGİLER"),
    "ingilizce": ("#7c3aed", "#4c1d95", "#f1eafe", "İNGİLİZCE"),
    "din":       ("#0f8b8d", "#0a5557", "#e4f4f4", "DİN KÜLTÜRÜ"),
    "inkilap":   ("#9b1d3a", "#5e0f22", "#f8e8ec", "İNKILAP TARİHİ"),
    "ilkokul":   ("#e9a400", "#8a6100", "#fff5d9", "SINIF ÖĞRETMENİ"),
}
TEMA["mat"] = TEMA["matematik"]; TEMA["tr"] = TEMA["turkce"]; TEMA["sos"] = TEMA["sosyal"]; TEMA["ing"] = TEMA["ingilizce"]

def ton(h, w):
    r, g, b = (int(h[i:i + 2], 16) for i in (1, 3, 5))
    f = (lambda c: int(c + (255 - c) * w)) if w >= 0 else (lambda c: int(c * (1 + w)))
    return "#%02x%02x%02x" % (f(r), f(g), f(b))

SERBEST = ("b", "i", "u", "sub", "sup", "br", "strong", "em")
def md(t):
    t = html.escape(str(t), quote=False)
    t = re.sub(r"&lt;(/?)(%s)\s*/?&gt;" % "|".join(SERBEST), r"<\1\2>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t, flags=re.S)
    return t

ROMA = re.compile(r"^(I|II|III|IV|V|VI)\.\s+(.*)$")
def kok_html(k, vurgula=True):
    paras = [p for p in str(k).split("\n\n") if p.strip()]
    vurgulu = "**" in k or "<b>" in k
    out = []
    for i, para in enumerate(paras):
        satir, onc = [], []
        def bosalt():
            if onc:
                satir.append('<div class="onculler">' + "".join(
                    f'<div class="oncul"><span class="rn">{r}.</span><span>{md(t)}</span></div>' for r, t in onc) + "</div>")
                onc.clear()
        duz = []
        for l in para.split("\n"):
            m = ROMA.match(l.strip())
            if m:
                if duz: satir.append("<p>" + "<br>".join(md(x) for x in duz) + "</p>"); duz = []
                onc.append(m.groups())
            else:
                bosalt(); duz.append(l)
        bosalt()
        if duz:
            p = "<br>".join(md(x) for x in duz)
            son = vurgula and i == len(paras) - 1 and not vurgulu
            satir.append(f'<p class="kok-soru">{p}</p>' if son else f"<p>{p}</p>")
        out.append("".join(satir))
    return re.sub(r"<p><b>((?:(?!</b>|</p>).)*)</b></p>", r'<p class="kok-soru">\1</p>', "".join(out), flags=re.S)

def tablo_html(t):
    h = "".join(f"<th>{md(x)}</th>" for x in t.get("baslik", []))
    r = "".join("<tr>" + "".join(f"<td>{md(c)}</td>" for c in row) + "</tr>" for row in t.get("satirlar", []))
    return f'<table class="tablo">{"<thead><tr>"+h+"</tr></thead>" if h else ""}<tbody>{r}</tbody></table>'

def belge_html(b):
    bas = f'<div class="b-bas">{md(b["baslik"])}</div>' if b.get("baslik") else ""
    if b.get("kartlar"):
        ic = '<div class="bkart">' + "".join(f'<div><b>{md(k["ad"])}</b>{md(k["metin"])}</div>' for k in b["kartlar"]) + "</div>"
    else:
        ic = "".join(f'<div class="b-sat"><b>{md(s[0])}:</b> {md(s[1])}</div>' if isinstance(s, list)
                     else f'<div class="b-sat">{md(s)}</div>' for s in b.get("satirlar", []))
    return f'<div class="belge">{bas}{ic}</div>'

def baski(yol, enb=1000, esik=250_000):
    """Büyük resimleri PDF'e küçük JPEG olarak koyar (çizgi grafikler olduğu gibi kalır)."""
    if yol.suffix.lower() == ".svg" or not yol.exists() or yol.stat().st_size < esik: return yol.as_uri()
    import base64, io
    from PIL import Image
    im = Image.open(yol)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA"); zemin = Image.new("RGBA", im.size, "white"); zemin.alpha_composite(im); im = zemin
    im = im.convert("RGB"); im.thumbnail((enb, enb), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=88)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()

def uyaran(q, kok_dir):
    s = ""
    g = q.get("gorsel")
    for gg in ([g] if isinstance(g, str) else (g or [])):
        s += f'<div class="gorsel"><img src="{baski((kok_dir / gg).resolve())}"></div>'
    if q.get("metin"): s += f'<div class="belge metin">{kok_html(q["metin"])}</div>'
    if q.get("tablo"): s += tablo_html(q["tablo"])
    if q.get("belge"): s += belge_html(q["belge"])
    return s

def sec_duzen(secs):
    m = max(len(re.sub("<.*?>", "", str(s))) for s in secs)
    return "s4" if m <= 8 else ("s2" if m <= 28 else "s1")

def secenekler(q, coz):
    dogru = str(q.get("cevap", "")).strip().upper()[:1]
    if q.get("secenek_sutun"):  # sütunlu seçenek (Tip2b/3l/4b/5b): başlıklar + her seçenek bir satır
        bas = q["secenek_sutun"]
        th = '<td></td>' + "".join(f'<td style="font-weight:700;text-decoration:underline;padding:1px 8px 3px">{md(b)}</td>' for b in bas)
        rows = "".join(f'<tr class="ssec{" dogru" if coz and h == dogru else ""}"><td><span class="harf">{h}</span></td>' + "".join(f'<td style="padding:2px 8px">{md(c)}</td>' for c in row) + '</tr>'
                       for h, row in zip("ABCDE", q["secenekler"]))
        return f'<table class="secenekler sutunlu" style="border-collapse:collapse;margin-top:4px">{th and "<tr>"+th+"</tr>"}{rows}</table>'
    d = sec_duzen(q["secenekler"])
    return f'<div class="secenekler {d}">' + "".join(
        f'<div class="sec{" dogru" if coz and h == dogru else ""}"><span class="harf">{h}</span><span>{md(s)}</span></div>'
        for h, s in zip("ABCDE", q["secenekler"])) + "</div>"

def maddeler(q, coz):
    parts = q.get("parts") or [dict(label="", kok="", puan=q.get("puan"), beklenen=q.get("beklenen"))]
    out = ""
    for p in parts:
        lab = f'<span class="ml">{p["label"]}</span>' if p.get("label") else ""
        pu = f'<span class="pu">{p["puan"]} puan</span>' if p.get("puan") else ""
        if p.get("kok") or lab: out += f'<div class="madde">{lab}<span>{md(p.get("kok", ""))}</span>{pu}</div>'
        if coz:
            bek = p.get("beklenen") or ""
            out += f'<div class="beklenen"><b>Beklenen cevap:</b> {md(bek)}</div>' if bek else ""
            pz = p.get("puanlama")
            if pz:
                ks0 = pz.get("kismi") or ""; import re as _re; m_ = _re.search(r"\((\d+) PUAN\)", ks0.split(":")[0]); ks = ks0.split(":", 1)[1].strip() if ":" in ks0 else ks0; kp = f" ({m_.group(1)} p)" if m_ else ""
                out += f'<div class="beklenen" style="font-size:8pt"><b>Tam ({p.get("puan")} p):</b> beklenen cevap. <b>Kısmi{kp}:</b> {md(ks)} <b>Sıfır:</b> {md(pz.get("sifir",""))}</div>'
        else:
            out += f'<div class="cevap" style="height:{q["cevap_mm"]}mm"></div>' if q.get("cevap_mm") and not q.get("parts") else '<div class="cevap"></div>'  # cevap_mm: yazma görevi için uzun alan (isteğe bağlı)
    if coz and q.get("parts") and q.get("beklenen") and not any(p.get("beklenen") for p in parts):
        out += f'<div class="beklenen"><b>Beklenen cevap:</b> {md(q["beklenen"])}</div>'
    return out

def cozum(q):
    t = q.get("sonuc") or q.get("ilke") or ""
    return f'<div class="cozum"><b>Çözüm.</b> {md(q.get("ilke",""))} {md(q.get("sonuc",""))}</div>' if t and q.get("secenekler") else ""

def soru(q, kok_dir, coz):
    ic = secenekler(q, coz) + (cozum(q) if coz else "") if q.get("secenekler") else maddeler(q, coz)
    return f'<div class="soru"><div class="no">{q["no"]}</div><div class="govde">{uyaran(q, kok_dir)}{kok_html(q.get("kok",""), bool(q.get("secenekler")))}{ic}</div></div>'

def tur_etiketi(d):
    qs = d["sorular"]; prof = (d.get("sinav_profili") or "").lower()
    no = d.get("set_no")  # isteğe bağlı: sorular.json'da "set_no" (ör. "02", "B")
    if all(q.get("parts") or q.get("tur") == "açık uçlu" for q in qs): return ("OYSS", no or "A") if "ortak" in prof else ("YAZILI", no or "A")
    if "lgs" in prof: return ("LGS", no or "01")
    return ("TEST", no or "01")

def konu(d):
    """baslik'tan (kazanım kodu, ana başlık, alt satır) çıkarır. Ör. 'Fen Bilimleri 5 · FB.5.1.1 Güneş’in yapısı · Soru havuzu'."""
    ders = d.get("ders", "")
    parcalar = [p.strip() for p in d.get("baslik", "").split("·")]
    parcalar = [p for p in parcalar if p and not (ders and p.startswith(ders)) and p not in ("Ortaokul", "İlkokul")]
    kod, ana, kalan = "", "", []
    for p in parcalar:
        m = re.match(r"^([A-ZÇİÖŞÜ]{1,4}\.\d[\d.]*)\s*(.*)$", p)
        if m and not kod:
            kod = m.group(1)
            if m.group(2) and not ana: ana = m.group(2); continue
            if not m.group(2): continue
        if not ana: ana = p
        else: kalan.append(p)
    return kod, ana or d.get("baslik", ""), " · ".join(kalan)

CSS = """
@page{size:A4;margin:0}*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font-family:'Source Sans 3',sans-serif;font-size:9.6pt;line-height:1.36;color:#1d1d1f;font-feature-settings:'liga' 0,'calt' 0}
.sayfa{width:210mm;height:297mm;overflow:hidden;break-after:page;padding:9mm 11mm 13mm;position:relative;display:flex;flex-direction:column}
.sayfa:last-child{break-after:auto}
.ilk .bant{margin-top:-9mm}
.bant{display:flex;align-items:stretch;min-height:17mm;margin:0 -11mm 4mm;background:var(--c);color:#fff}
.bant .ders{background:var(--cd);padding:0 10mm 0 11mm;display:flex;flex-direction:column;justify-content:center;font-family:Barlow;font-weight:800;font-size:15pt;letter-spacing:.3px;clip-path:polygon(0 0,100% 0,92% 100%,0 100%);white-space:nowrap}
.bant .ders small{font-weight:600;font-size:8.5pt;opacity:.85;letter-spacing:1.5px}
.bant .konu{flex:1;display:flex;flex-direction:column;justify-content:center;padding:1.5mm 0 1.5mm 4mm;font-family:Barlow}
.bant .konu b{font-size:12pt;font-weight:700;line-height:1.15}.bant .konu span{font-size:8.5pt;opacity:.9}
.bant .test{background:#fff;color:var(--cd);margin:3mm 11mm 3mm 3mm;border-radius:2mm;padding:0 5mm;display:flex;flex-direction:column;justify-content:center;align-items:center;font-family:Barlow;font-weight:800;font-size:16pt;line-height:1}
.bant .test small{font-size:7pt;letter-spacing:2px;font-weight:700}
.kazanim{display:flex;gap:2mm;align-items:flex-start;font-size:8.3pt;color:#444;border:0.3mm solid var(--c);border-radius:1.5mm;padding:1.2mm 2.5mm;margin-bottom:4mm;background:var(--cl)}
.kazanim .kod{background:var(--c);color:#fff;font-weight:700;border-radius:1mm;padding:.3mm 1.8mm;font-family:Barlow;white-space:nowrap}
.alan{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;gap:0 9mm;position:relative}
.alan:before{content:'';position:absolute;left:50%;top:0;bottom:0;border-left:0.35mm solid var(--c)}
.sutun{min-width:0;min-height:0;height:100%;overflow:hidden}
.soru{display:grid;grid-template-columns:7.5mm 1fr;gap:0 2mm;margin-bottom:5mm;padding-bottom:4mm;border-bottom:0.25mm dashed #c9c9c9}
.no{background:var(--c);color:#fff;font-family:Barlow;font-weight:800;font-size:11pt;height:7mm;display:flex;align-items:center;justify-content:center;border-radius:1.2mm 0 1.2mm 0}
.govde{min-width:0}.govde p{margin:0 0 1.6mm;text-align:justify;hyphens:auto}
.kok-soru{font-weight:700;margin-top:1mm!important;text-align:left!important}
.gorsel{margin:0 0 2mm;text-align:center}.gorsel img{max-width:100%;max-height:62mm;object-fit:contain;border-radius:1.5mm}
.onculler{margin:0 0 1.6mm}.oncul{display:grid;grid-template-columns:6.5mm 1fr}.rn{font-weight:700;color:var(--cd)}
.tablo{width:100%;border-collapse:collapse;font-size:8.3pt;margin:0 0 2mm}
.tablo th{background:var(--c);color:#fff;padding:1mm;font-weight:700}.tablo td{border:0.25mm solid #bbb;padding:.8mm 1.2mm;text-align:center}
.tablo tr:nth-child(even) td{background:var(--cl)}
.belge{border:0.3mm solid var(--c);border-left:2mm solid var(--c);border-radius:1mm;padding:1.5mm 2.5mm;margin:0 0 2mm;font-size:8.6pt;background:#fffdf7}
.belge p{margin:0 0 1mm}.b-bas{font-weight:700;color:var(--cd);margin-bottom:1mm}
.bkart{display:grid;grid-template-columns:1fr 1fr;gap:1.5mm}.bkart div{border:0.25mm solid var(--c);border-radius:1.2mm;padding:1.2mm 1.8mm;background:#fff}.bkart b{display:block;color:var(--cd)}
.secenekler{display:grid;gap:1mm 3mm;margin-top:1.5mm}.s4{grid-template-columns:repeat(4,1fr)}.s2{grid-template-columns:1fr 1fr}.s1{grid-template-columns:1fr}
.sec{display:flex;gap:1.6mm;align-items:flex-start}
.harf{flex:none;width:4.6mm;height:4.6mm;border:0.35mm solid var(--c);color:var(--cd);border-radius:50%;font-weight:700;font-size:7.6pt;display:flex;align-items:center;justify-content:center;margin-top:.2mm}
.sec.dogru .harf{background:var(--c);color:#fff}.sec.dogru{font-weight:700}
.ssec.dogru .harf{background:var(--c);color:#fff}.ssec.dogru{font-weight:700}.sutunlu td{vertical-align:top;font-size:inherit}
.cozum,.beklenen{margin-top:2mm;background:var(--cl);border-left:1.2mm solid var(--c);border-radius:1mm;padding:1.5mm 2.5mm;font-size:8.6pt}
.cozum b,.beklenen b{color:var(--cd)}
.madde{margin:2mm 0 1mm;display:flex;gap:2mm;align-items:baseline}
.ml{font-weight:800;color:#fff;background:var(--cd);border-radius:50%;width:5mm;height:5mm;display:inline-flex;align-items:center;justify-content:center;flex:none;font-size:8pt}
.pu{margin-left:auto;flex:none;border:0.3mm solid var(--c);color:var(--cd);border-radius:1mm;font-weight:700;padding:0 1.5mm;font-size:8pt;white-space:nowrap}
.cevap{height:26mm;border-radius:1.2mm;border:0.3mm solid #cfcfcf;background:repeating-linear-gradient(#fff 0 5.4mm,#d6d6d6 5.4mm 5.65mm);margin-left:7mm}
.anahtar{border:0.35mm solid var(--c);border-radius:1.5mm;overflow:hidden;margin-bottom:4mm}
.anahtar .ab{background:var(--c);color:#fff;font-family:Barlow;font-weight:700;padding:1mm 3mm;font-size:9pt}
.anahtar .ag{display:grid;grid-template-columns:repeat(6,1fr);font-size:8.5pt;text-align:center}
.anahtar .ag div{border-right:0.25mm solid #ddd;border-bottom:0.25mm solid #ddd;padding:1mm}.anahtar .ag div b{display:block;color:var(--cd)}
.alt{position:absolute;left:11mm;right:11mm;bottom:6mm;display:flex;justify-content:center;border-top:0.35mm solid var(--c);padding-top:1.5mm}
.alt .pn{background:var(--c);color:#fff;font-family:Barlow;font-weight:800;border-radius:3mm;padding:.4mm 3.5mm;font-size:9pt}
"""

PAGER = """
window.addEventListener('load',async()=>{
 await document.fonts.ready; await Promise.all([...document.images].map(i=>Promise.race([i.decode().catch(()=>0),new Promise(r=>setTimeout(r,2000))])));
 const h=document.getElementById('havuz'),cards=[...h.children],ilk=document.getElementById('ilkust');let p=0,cols,ci,area;
 function yeni(){p++;const s=document.createElement('div');s.className='sayfa'+(p==1?' ilk':'');
  if(p==1){s.appendChild(ilk);ilk.style.display='';}
  const al=document.createElement('div');al.className='alan';s.appendChild(al);
  cols=[0,1].map(()=>{const d=document.createElement('div');d.className='sutun';al.appendChild(d);return d;});ci=0;area=cols[0];
  const a=document.createElement('div');a.className='alt';a.innerHTML='<span class="pn">'+p+'</span>';s.appendChild(a);document.body.appendChild(s);}
 const tas=()=>area.scrollHeight>area.clientHeight+1;
 yeni();
 for(const c of cards){area.appendChild(c);
  if(tas()&&area.children.length>1){area.removeChild(c);
   if(c.classList.contains('anahtar')&&ci==1){cols[0].appendChild(c);if(cols[0].scrollHeight<=cols[0].clientHeight+1)continue;cols[0].removeChild(c);}
   if(ci==0){ci=1;area=cols[1];}else yeni();area.appendChild(c);}
  if(tas()) console.log('TASMA '+c.querySelector('.no')?.textContent);}
 h.remove();
});"""

def belge(d, kok_dir, coz, sinif_ton=False):
    kod_d = d.get("ders_kod") or "fen"
    if d.get("kademe") == "ilkokul": kod_d = "ilkokul"
    a, k, l, dad = TEMA.get(kod_d, TEMA["fen"])
    sinif = int(d.get("sinif") or 0)
    if sinif_ton and 5 <= sinif <= 8:
        a = ton(a, [0.25, 0, -0.22, -0.42][sinif - 5]); k = ton(k, [0, -0.15, -0.3, -0.45][sinif - 5])
    tur, no = tur_etiketi(d)
    kod, ana, alt = konu(d)
    kaz = []
    for q in d["sorular"]:
        o = q.get("ogrenme_ciktisi")
        for x in (o if isinstance(o, list) else [o]):
            if x and x not in kaz: kaz.append(x)
    kaz_html = ""
    if kaz and coz:   # ÖÇ/kazanım öğrenci kâğıdına basılmaz; yalnız çözümlü/öğretmen sürümünde (motor kuralı, 11.12.2026)
        def ayir(x):
            m = re.match(r"^([A-ZÇİÖŞÜa-z]{1,5}\.[\d.]+[a-z]?)\s+(.*)$", x.strip())
            return m.groups() if m else ("", x)
        kaz_html = "".join(f'<div class="kazanim">{("<span class=kod>"+c+"</span>") if c else ""}<span>{md(t)}</span></div>' for c, t in map(ayir, kaz[:2]))
    sinif_txt = f"{sinif}. SINIF" if sinif else ""
    coz_txt = " · Çözümlü" if coz else ""
    alt_satir = " · ".join(x for x in [kod if coz else "", alt] if x) + coz_txt
    if not coz:   # başlıkta baştaki kazanım kodu da öğrenci kâğıdına basılmaz (ör. "T.O.5.20 Söz Varlığı" → "Söz Varlığı")
        ana = re.sub(r"^[A-ZÇİÖŞÜ]{1,4}\d?(\.[A-Za-z0-9]+){1,5}\s+", "", ana)
    bant = (f'<div class="bant"><div class="ders"><small>{sinif_txt}</small>{dad}</div>'
            f'<div class="konu"><b>{md(ana)}</b><span>{md(alt_satir)}</span></div>'
            f'<div class="test"><small>{tur}</small>{no}</div></div>{kaz_html}')
    kartlar = [soru(q, kok_dir, coz) for q in d["sorular"]]
    testler = [q for q in d["sorular"] if q.get("secenekler") and q.get("cevap")]
    if testler and not coz:
        kartlar.append('<div class="anahtar"><div class="ab">Cevap Anahtarı</div><div class="ag">' +
                       "".join(f'<div>{q["no"]}<b>{q["cevap"]}</b></div>' for q in testler) + "</div></div>")
    return (f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>{html.escape(d.get("baslik",""))}</title>'
            f'<style>{FONT}{CSS}:root{{--c:{a};--cd:{k};--cl:{l}}}</style></head><body>'
            f'<div id="ilkust" style="display:none">{bant}</div><div id="havuz" style="width:89.5mm">{"".join(kartlar)}</div>'
            f'<script>{PAGER}</script></body></html>')

def chrome():
    for c in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        try:
            subprocess.run([c, "--version"], capture_output=True, check=True); return c
        except Exception: pass
    raise SystemExit("Chrome/Chromium bulunamadı.")

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kaynak", type=Path); ap.add_argument("-o", "--cikti", type=Path)
    ap.add_argument("--cozumlu", action="store_true"); ap.add_argument("--html", action="store_true")
    ap.add_argument("--sinif-ton", action="store_true")
    a = ap.parse_args()
    src = a.kaynak.resolve(); src = src / "sorular.json" if src.is_dir() else src
    d = json.loads(src.read_text(encoding="utf-8"))
    h = belge(d, src.parent, a.cozumlu, a.sinif_ton)
    ek = "cozumlu" if a.cozumlu else "ogrenci"
    out = (a.cikti or src.parent / f"{src.parent.name}_A-{ek}.{'html' if a.html else 'pdf'}").resolve()
    if a.html:
        out.write_text(h, encoding="utf-8"); print(out); return
    with tempfile.TemporaryDirectory() as t:
        hp = Path(t) / "a.html"; hp.write_text(h, encoding="utf-8")
        r = subprocess.run([chrome(), "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files",
                            "--no-pdf-header-footer", "--virtual-time-budget=10000", "--enable-logging=stderr", "--v=0",
                            f"--print-to-pdf={out}", hp.as_uri()], capture_output=True, text=True, timeout=240)
        tas = re.findall(r"TASMA (\S+)", r.stderr)
        if tas: print("UYARI: sütuna sığmayan soru(lar):", ", ".join(tas), file=sys.stderr)
    print(out)

if __name__ == "__main__":
    main()
