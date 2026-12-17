"""Test sayfalarının ardına soru + kareli kutuda mavi el yazısı çözüm sayfaları ekler.

Kullanım: python3 cozum_pdf.py test.json Cikti.pdf
Soruda "coz_adim" (adım listesi), testte "cozum_sayfalari" ([[1,2],[3],...]) alanlarını kullanır.
"""
import base64, json, re, sys, tempfile
from pathlib import Path
from html.parser import HTMLParser
import ferrum_dizgi as fd

CSS = """
.kcz{position:relative;width:210mm;height:297mm;margin:0 auto;background:#fff;overflow:hidden;break-after:page;padding:34mm 12mm 10mm;display:flex;flex-direction:column;font:10pt/1.38 Arial,sans-serif;color:#17191c}
.kcz .cz-ust{position:absolute;left:0;top:0;width:100%;height:27mm}
.kcz .cz-ust>svg{position:absolute;left:0;top:0;width:100%;height:100%}
.kcz .cz-logo{position:absolute;left:8mm;top:7mm;width:48mm}
.kcz h1{color:#b5121b;font-size:19pt;line-height:1.1;margin:0 0 1.5mm}
.kcz .cz-alt{color:#666d75;font-size:9.5pt;margin:0 0 5mm}
.kcz .ksoru{display:flex;gap:2mm;margin-bottom:3mm}.kcz .ksoru>b{flex:none;width:6mm}.kcz .kic{flex:1;min-width:0}
.kcz .kic.yan2{display:grid;grid-template-columns:84mm 1fr;gap:8mm;align-items:center}.kcz .kic.yan2>div:first-child{align-self:start}
.kcz .kic p{margin:0 0 2mm;text-align:left;hyphens:none}.kcz .kic p.kok{font-weight:bold}.kcz .kic svg,.kcz .kic img{max-width:100%}.kcz .kic{font-weight:400}.kcz .kic b,.kcz .kic th,.kcz .kic strong{font-weight:700!important;font-family:Arial!important;font-size:inherit}
.kcz .secenek{display:grid;gap:1.2mm 5mm}.kcz .secenek div{display:flex;gap:2.2mm}.kcz .secenek.kisa{grid-template-columns:repeat(5,auto);justify-content:space-between}
.kcz .sh{position:relative;flex:none;width:5mm;font-weight:normal}.kcz .dogru .sh::before,.kcz td.dogru::before{content:"";position:absolute;left:-1.5mm;top:-.7mm;width:6.4mm;height:5.6mm;border:.5mm solid #1559b7;border-radius:48% 52% 46% 54%;transform:rotate(-9deg)}
.kcz td.dogru::before{left:1.5mm;top:.25mm}
.kcz table.sut{border-collapse:collapse}.kcz table.sut td{padding:1mm 2mm}.kcz td.sh{width:10mm;padding-left:3mm!important;padding-right:3mm!important}
.kcz .kutu{flex:1;min-height:30mm;border:.3mm solid #dcdfe3;border-radius:3mm;padding:6mm 6mm 0;margin-bottom:7mm;background:#fafafa linear-gradient(#e6e9ec .2mm,transparent .2mm) 0 0/6mm 6mm;background-image:linear-gradient(#e3e7eb .2mm,transparent .2mm),linear-gradient(90deg,#e3e7eb .2mm,transparent .2mm);background-size:6mm 6mm;color:#1559b7;font:bold 12.5pt/6mm "Bradley Hand","Noteworthy","Segoe Print","Comic Sans MS",cursive;overflow:hidden}
.kcz .kutu:last-child{margin-bottom:0}.kcz .kutu div{display:flex;gap:2.5mm}.kcz .kutu .cvp{margin-top:0;padding-top:6mm}.kcz .kutu .cvp span{border-bottom:.5mm solid #1559b7}
.kcz .bag{display:grid;grid-template-columns:78mm 1fr;gap:6mm;align-items:center;margin-bottom:4mm;font-size:9.2pt}.kcz .bag svg{width:100%;border-radius:2mm}.kcz .bag.tek{display:block}.kcz .bag.tek svg,.kcz .bag.tek img{display:block;width:110mm;margin:0 auto}.kcz .bag p{margin:0 0 1.5mm;text-align:left}.kcz .yon{font-weight:bold;margin-bottom:2mm}
"""

def ust(sinif):
    nokta = "".join(f'<circle cx="{x*3+1}" cy="{y*3+2}" r="{min(.55,.16+x/110):.2f}"/>' for x in range(46) for y in range(8) if not (2 <= x <= 19 and y >= 1))
    logo = base64.b64encode((Path(__file__).parent / "ferrumone_logo.png").read_bytes()).decode()
    return (f'<div class="cz-ust"><svg viewBox="0 0 210 27"><g fill="#f3c9cc">{nokta}</g><rect x="139" y="10.5" width="71" height="10" fill="#b5121b"/>'
            '<g transform="rotate(4 174 15)"><rect x="148.6" y="7.6" width="53" height="16" fill="#000" opacity=".16"/><rect x="148" y="7" width="53" height="16" fill="#fff" stroke="#e4e4e4" stroke-width=".2"/><rect x="148" y="7" width="53" height="1.6" fill="#f1f1f1"/>'
            f'<text x="174.5" y="17.2" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="5" fill="#1b1d20">{sinif}</text></g></svg>'
            f'<img class="cz-logo" src="data:image/png;base64,{logo}" alt="Ferrum One"></div>')

def secenekler(q):
    if not q.get("sec"): return ""                        # açık uçlu soru: yalnız çözüm kutusu
    L = list(zip("ABCDE", q["sec"])); d = q["cevap"]
    if all("|" in t for _, t in L):
        bas = q.get("sutun") or [str(i + 1) for i in range(L[0][1].count("|") + 1)]
        return ('<table class="sut"><tr><td></td>' + "".join(f"<td><u>{b}</u></td>" for b in bas) + "</tr>" +
                "".join(f'<tr><td class="sh{" dogru" if a == d else ""}">{a})</td>' + "".join(f"<td>{x}</td>" for x in t.split("|")) + "</tr>" for a, t in L) + "</table>")
    kisa = max(len(re.sub("<.*?>", "", t)) for _, t in L) < 16
    return f'<div class="secenek{" kisa" if kisa else ""}">' + "".join(f'<div{" class=dogru" if a == d else ""}><span class="sh">{a})</span><span>{t}</span></div>' for a, t in L) + "</div>"

def maddeler(m, no):
    """Açık uçlu sorunun parçaları ve alt maddeleri: a) · 2.1. · 2.1.1."""
    parca = lambda k: "".join(f' <b>{h})</b> {p.get("kok", "")}' for h, p in zip(fd.KUCUK, k.get("parca", [])))
    o = f"<p>{parca(m)}</p>" if no.count(".") == 1 and m.get("parca") else ""
    for i, k in enumerate(m.get("alt", []), 1):
        n = f"{no}{i}."; g = k.get("gv", "") + fd.oncul(k)
        y = k.get("kok", "") + parca(k)
        o += (f"<p><b>{n}</b></p>{g}" + (f"<p>{y}</p>" if y else "") if g else f"<p><b>{n}</b> {y}</p>") + maddeler(k, n)
    return o

class _GorselSiniri(HTMLParser):
    """Görseli içeren en dış HTML öğesinin bitişini bulur."""
    bos = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
           "meta", "param", "source", "track", "wbr"}

    def __init__(self, kaynak):
        super().__init__(convert_charrefs=False)
        self.kaynak = kaynak
        self.satirlar = [0] + [m.end() for m in re.finditer(r"\n", kaynak)]
        self.yigin = []
        self.gorselli = False
        self.son = 0

    def konum(self):
        satir, sutun = self.getpos()
        return self.satirlar[satir - 1] + sutun

    def handle_starttag(self, tag, attrs):
        if not self.yigin:
            self.gorselli = False
        self.gorselli |= tag in {"svg", "table", "img"}
        if tag not in self.bos:
            self.yigin.append(tag)
        elif not self.yigin and self.gorselli:
            self.son = self.konum() + len(self.get_starttag_text())

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self.bos:
            self.yigin.pop()
            if not self.yigin and self.gorselli:
                self.son = self.konum() + len(self.get_starttag_text())

    def handle_endtag(self, tag):
        if tag not in self.yigin:
            return
        while self.yigin.pop() != tag:
            pass
        if not self.yigin and self.gorselli:
            self.son = self.kaynak.index(">", self.konum()) + 1


def gorsel_sonu(gv):
    sinir = _GorselSiniri(gv)
    sinir.feed(gv)
    sinir.close()
    return sinir.son


def soru(q):
    gv = q.get("gv", ""); on = fd.oncul(q)
    kok = f'<p class="kok">{q["kok"]}</p>{secenekler(q)}' if q.get("kok") else ""
    kok += maddeler(q, f'{q["no"]}.')
    gorselli = "<svg" in gv or "<table" in gv or "<img" in gv
    if gorselli: kok = kok.replace("secenek kisa", "secenek")
    son = gorsel_sonu(gv)
    sol, sag = gv[:son], gv[son:]  # görselden sonraki açıklama ve öncüller sağa geçer
    ic = f'<div class="kic yan2"><div>{sol}</div><div>{sag}{on}{kok}</div></div>' if gorselli else f'<div class="kic">{gv}{on}{kok}</div>'
    adim = q.get("coz_adim")
    if not adim: sys.exit(f'{q["no"]}. sorunun çözüm adımları (coz_adim) eksik.')
    roma = [s for s in adim if re.match(r"(I{1,3}|IV|V)\. ", s)]     # tek "I. " numaralı adım sayılmaz; öncül sırası sayılır
    oz = lambda s: s in roma and (q.get("onculler") or len(roma) > 1) or re.match(r"\d →", s)
    yazi = "".join(f"<div><span>{s}</span></div>" if oz(s) else f"<div><span>{i}.</span><span>{s}</span></div>" for i, s in enumerate(adim, 1))
    return f'<div class="ksoru"><b>{q["no"]}.</b>{ic}</div><div class="kutu">{yazi}' + (f'<div class="cvp"><span>Cevap: {q["cevap"]}</span></div>' if q.get("sec") else "") + "</div>"

def isle(html):
    """Soru parçalarını ana dizginin görsel ve yazım işlemlerinden geçirir."""
    t = dict(tur="ogrenme", baslik="x", sorular=[], anahtar=False, sayfalar=[dict(sol=["<!--A-->" + html + "<!--Z-->"])])
    return fd.kur(t).partition("<!--A-->")[2].rpartition("<!--Z-->")[0]

def sayfalar(t):
    Q = {q["no"]: q for q in t["sorular"]}; o = ""
    gruplar = t.get("cozum_sayfalari") or [[n] for n in sorted(Q)]
    if sorted(n for g in gruplar for n in g) != sorted(Q): sys.exit("cozum_sayfalari bütün soruları birer kez içermeli.")
    for g in gruplar:
        ic = ""
        for b in t.get("baglamlar", {}).values():
            if b["sorular"][0] in g:
                gr = b.get("gorsel", ""); gr = fd.dosya_gorsel(gr) if isinstance(gr, dict) else gr
                m = b.get("metin", "")
                ic += fd.yonerge(b["sorular"]) + (f'<div class="bag"><div>{gr}</div><div>{m}</div></div>' if gr and m else f'<div class="bag tek">{gr}{m}</div>')
        ic += "".join(soru(Q[n]) for n in g)
        kod = t.get("kod", ""); sinif = str(t.get("sinif") or max(map(int, re.findall(r"(?<!\d)(?<!\d\.)(\d{1,2})\.\d{1,2}\.\d", kod)), default=""))   # 9.1.1–10.1.11 → 10
        o += f'<section class="kcz">{ust((sinif + ". SINIF " if sinif else "") + t.get("ders", "KİMYA"))}<h1>{t["baslik"]} - Çözüm</h1><p class="cz-alt">{kod} | {fd.kapsul_ad(t)} | {" ve ".join(map(str, g))}. soru</p>{isle(ic)}</section>'
    return o

OLC = """<script>addEventListener('load',()=>{let k=[];document.querySelectorAll(".kcz").forEach((s,i)=>{let a=s.scrollHeight>s.clientHeight+1||s.scrollWidth>s.clientWidth+1;s.querySelectorAll('.kutu').forEach(x=>a=a||x.scrollHeight>x.clientHeight+1);k.push([i+1,a])});let d=document.createElement('pre');d.textContent='##'+JSON.stringify(k)+'##';document.body.append(d)})</script>"""

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    g, c = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    t = fd.oku(str(g))
    doc = fd.kur(t).replace("</style>", CSS + "</style>", 1).replace("</body>", sayfalar(t) + "</body>", 1)
    ch = fd.chrome() or sys.exit("Chrome gerekiyor.")
    with tempfile.TemporaryDirectory() as tmp:
        h, p = Path(tmp) / "t.html", Path(tmp) / "t.pdf"
        h.write_text(doc.replace("</body>", OLC + "</body>", 1), encoding="utf-8")
        m = re.search(r"##(\[\[.*?\]\])##", fd.calistir(ch, ["--dump-dom"], lambda o: b"</html>" in open(o, "rb").read()[-400:], h.as_uri()).replace("&gt;", ">"))
        if not m: sys.exit("✗ Ölçüm alınamadı.")
        kotu = [s for s, a in json.loads(m[1]) if a]
        if kotu: sys.exit(f"✗ Çözüm sayfası taşıyor: {kotu}. cozum_sayfalari alanında soruları ayır.")
        h.write_text(doc, encoding="utf-8")
        fd.calistir(ch, [f"--print-to-pdf={p}"], lambda _: p.exists() and p.read_bytes().rstrip().endswith(b"%%EOF"), h.as_uri())
        if not p.exists(): sys.exit("✗ PDF basılamadı.")
        c.write_bytes(p.read_bytes())
    print(c)

if __name__ == "__main__": main()
