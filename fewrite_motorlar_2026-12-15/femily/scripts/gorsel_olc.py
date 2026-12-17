#!/usr/bin/env python3
"""Görsel Motoru'nun ölçüm aracı: çizimlerde baskıyı bozan kusurları arar (hiçbir şeyi değiştirmez). FeWrite klasöründe çalışır.

  gorsel_olc.py havuz [10-1 | 10-1-6/613 …]   havuzdaki çizimler; bir şey yazılmazsa hepsi (tarayıcı gerekmez)
  gorsel_olc.py bolum 10-1                    içerik dosyalarındaki [Görsel: …] isteklerinin SVG'leri var mı, ölçüleri doğru mu
  gorsel_olc.py dosya cizim.svg … [--en 88]   tek tek SVG dosyaları; --en: baskıdaki genişlik (mm)

Ölçümden geçen çizime yine de büyütülmüş provada gözle bakılır. Çıkış kodu: 0 = ✗ yok.
"""
import argparse, collections, json, re, subprocess, sys, tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import havuz

EN_AZ, EN_COK, BOY = 6.5, 10.5, 85                         # yazı boyu (pt), çizim boyu (mm)
SAHTE = """var window=this;var _p=new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>"":k===Symbol.iterator?function*(){}:k==="length"?0:k==="then"?undefined:_p,apply:()=>_p,construct:()=>_p,set:()=>true,has:()=>true});
var document=_p,localStorage={getItem:()=>null,setItem(){}},navigator={userAgent:""},location={hash:"",search:""},URL={createObjectURL:()=>"blob:x"},Blob=function(){},alert=()=>{},confirm=()=>false,setTimeout=()=>0,requestAnimationFrame=()=>0,addEventListener=()=>{},matchMedia=()=>_p,getComputedStyle=()=>_p,atob=()=>"",Image=function(){},MutationObserver=function(){return _p},ResizeObserver=function(){return _p};
"""
SOR = """var o={};for(const k in HAVUZ){const h=HAVUZ[k];const L=[...h.sorular,...(h.denemeSorular||[])].map(q=>[k+"/"+q.id,q]).concat(Object.entries({...h.baglamlar,...h.denemeBaglamlar}));
for(const [a,q] of L){const ad=a.includes("/")?a:k+"/"+a;if(SEC&&!SEC.includes(ad))continue;for(const t of ["gs","gr"])if(q[t]){let s;try{s=t==="gs"?gorsel(q.gs):grafik(q.gr)}catch(e){s="HATA "+e}o[ad+(t==="gr"?" grafik":"")]=[q[t].t||"svg",s.replace(/data:[^"')]+/g,"data:x")]}}}print(JSON.stringify(o));"""


def havuz_cizimleri(secilen=None):
    """{"10-1/613": [tür, çizimin HTML/SVG metni]}; derlenmiş havuzun kendi çizim kodu çalıştırılır."""
    h = (havuz.kok() / "soru-havuzu/Ferrum_Soru_Havuzu.html").read_text(encoding="utf-8")
    kod = SAHTE + "\n".join(re.findall(r"<script[^>]*>(.*?)</script>", h, re.S)) + "\nvar SEC=" + json.dumps(secilen) + ";" + SOR
    with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as f:
        f.write(kod)
        f.flush()
        r = subprocess.run([havuz.JSC, f.name], capture_output=True)
    if r.returncode:
        sys.exit("Çizimler üretilemedi: " + (r.stderr or r.stdout).decode("utf-8", "replace")[:300])
    return json.loads(r.stdout.decode().strip().splitlines()[-1])


def kusur(s):
    """Her çizimde bakılanlar: [(✗ | ⚠, ne)]"""
    o = []
    if not s.strip() or s.startswith("HATA") or not re.search(r"<(svg|div|table)", s):
        return [("✗", "çizilmiyor " + s[:80])]
    m = re.search(r"\bundefined\b|\bNaN\b|\bInfinity\b", s)
    if m:
        o.append(("✗", f"çizimde “{m[0]}”: …{s[max(0, m.start() - 24):m.end()]}"))
    for ic in re.findall(r"<svg.*?</svg>", s, re.S):
        m = re.search(r"<(span|div|p|br|sub|sup|b|i|u|strong|em|table)\b", re.sub(r"<foreignObject.*?</foreignObject>", "", ic, flags=re.S))
        if m:
            o.append(("✗", f"çizimin içinde HTML etiketi <{m[1]}>: tarayıcı çizimi orada kapatır"))
            break
    if re.search(r"feDropShadow|box-shadow", s):
        o.append(("✗", "gölge efekti: baskıda kutu olarak çıkar"))
    for e in re.findall(r"<(?:path|rect|ellipse|circle|polygon|g|use)\b[^>]*>", s):
        if re.search(r'(?<![-\w])opacity\s*[=:]', e) and re.search(r'(fill|stroke)\s*[=:]\s*"?url\(', e):
            o.append(("✗", "geçişli şekilde opacity: baskıda gri kutu (fill-opacity kullan)"))
            break
    if "<mask" in s:
        o.append(("⚠", "<mask> var: Önizleme'de gri kutu olabilir, provada bak"))
    if "mix-blend-mode" in s and "isolation" not in s:
        o.append(("⚠", "mix-blend-mode yalıtılmamış (isolation:isolate ekle)"))
    return o


# ---------------------------------------------------------------- tek SVG dosyası
def donusum(t):
    """transform → (ölçek, dx, dy); döndürme yok sayılır."""
    k = dx = dy = 0
    k = 1
    for ad, ic in re.findall(r"(\w+)\(([^)]*)\)", t or ""):
        s = [float(x) for x in re.findall(r"-?[\d.]+(?:e-?\d+)?", ic)]
        if ad == "translate":
            dx, dy = dx + k * s[0], dy + k * (s[1] if len(s) > 1 else 0)
        elif ad == "scale":
            k *= s[0]
        elif ad == "matrix":
            dx, dy, k = dx + k * s[4], dy + k * s[5], k * (s[0] ** 2 + s[1] ** 2) ** .5
    return k, dx, dy


def svg_denet(yol, en):
    if not Path(yol).is_file():
        return [("✗", "SVG dosyası yok")]
    ham = Path(yol).read_text(encoding="utf-8")
    o = kusur(re.sub(r"data:[^\"')]+", "data:x", ham))
    try:
        kok = ET.fromstring(ham)
    except ET.ParseError as e:
        return o + [("✗", f"SVG bozuk: {e}")]
    vb = [float(x) for x in re.findall(r"-?[\d.]+", kok.get("viewBox") or "")]
    if len(vb) != 4:
        return o + [("✗", "viewBox yok")]
    mm = en / vb[2]
    if vb[3] * mm > BOY:
        o.append(("✗", f"{en} mm genişlikte boyu {vb[3] * mm:.0f} mm (en çok {BOY})"))
    sinif = {c: float(b) for c, b in re.findall(r"\.([\w-]+)[^{}]*\{[^}]*font-size:\s*([\d.]+)", " ".join(re.findall(r"<style.*?</style>", ham, re.S)))}
    yazilar = []

    def gez(e, k, dx, dy, boy, hiza):
        kk, x, y = donusum(e.get("transform"))
        dx, dy, k = dx + k * x, dy + k * y, k * kk
        st = e.get("style") or ""
        m = re.search(r"font-size:\s*([\d.]+)", st) or re.match(r"([\d.]+)", e.get("font-size") or "")
        boy = float(m[1]) if m else next((sinif[c] for c in (e.get("class") or "").split() if c in sinif), boy)
        hiza = e.get("text-anchor") or (re.search(r"text-anchor:\s*(\w+)", st) or [0, hiza])[1]
        if e.tag.endswith("}text") or e.tag == "text":
            t = " ".join("".join(e.itertext()).split())
            if t and boy:
                w, sayi = len(t) * .5 * boy * k, lambda a: float((re.findall(r"-?[\d.]+", e.get(a) or "0") or ["0"])[0])
                px = dx + k * sayi("x") - {"middle": w / 2, "end": w}.get(hiza, 0)
                yazilar.append((t, boy * k * mm * 72 / 25.4, px, dy + k * (sayi("y") - .74 * boy), w, .8 * boy * k))
            return
        if not e.tag.endswith(("}defs", "}symbol", "}style")):
            for c in e:
                gez(c, k, dx, dy, boy, hiza)

    gez(kok, 1, 0, 0, 16, "start")
    kucuk = [y for y in yazilar if y[1] < EN_AZ - .05 and len(y[0]) > 3 or y[1] < EN_AZ - 1]     # küredeki Na⁺ gibi kısa etiket 5,5 puntoya inebilir
    kisa = [y for y in yazilar if y not in kucuk and y[1] < EN_AZ - .05 and re.search(r"\w", y[0])]
    buyuk = [y for y in yazilar if y[1] > EN_COK + .05]
    if kucuk:
        o.append(("✗", f"{len(kucuk)} yazı {EN_AZ:g} puntodan küçük (en küçüğü {min(y[1] for y in kucuk):.1f}): “{min(kucuk, key=lambda y: y[1])[0][:24]}”"))
    if kisa:
        o.append(("⚠", f"{len(kisa)} kısa yazı {EN_AZ:g} puntodan küçük: “{kisa[0][0]}”"))
    if buyuk:
        o.append(("⚠", f"{len(buyuk)} yazı {EN_COK:g} puntodan büyük (en büyüğü {max(y[1] for y in buyuk):.1f})"))
    for t, pt, x, y, w, h in yazilar:
        if x < vb[0] - .03 * vb[2] or x + w > vb[0] + 1.03 * vb[2] or y < vb[1] - .03 * vb[3] or y + h > vb[1] + 1.03 * vb[3]:
            o.append(("⚠", f"yazı çerçeveden taşıyor olabilir: “{t[:24]}”"))
    for i, a in enumerate(yazilar):
        for b in yazilar[i + 1:]:
            g, v = min(a[2] + a[4], b[2] + b[4]) - max(a[2], b[2]), min(a[3] + a[5], b[3] + b[5]) - max(a[3], b[3])
            if g > 0 and v > 0 and g * v > .3 * min(a[4] * a[5], b[4] * b[5]) and a[0] != b[0]:
                o.append(("⚠", f"yazılar üst üste olabilir: “{a[0][:18]}” ve “{b[0][:18]}”"))
    return o


def yaz(sonuc):
    """{yer: [(sev, ne)]} → aynı kusurlar tek satırda."""
    if not sonuc:
        print("✗ Ölçülecek çizim bulunamadı: ad yanlış, bölüm derlenmemiş ya da çizimi yok.")
        return True
    grup = collections.OrderedDict()
    for yer, L in sonuc.items():
        for sev, ne in L:
            grup.setdefault((sev, ne), []).append(yer)
    for (sev, ne), yer in sorted(grup.items(), key=lambda x: x[0][0] != "✗"):
        print(f"{sev} {', '.join(yer[:12])}{f' ve {len(yer) - 12} çizim daha' if len(yer) > 12 else ''}: {ne}")
    x = sum(any(s == "✗" for s, _ in L) for L in sonuc.values())
    print(f"\n{len(sonuc)} çizim, {x} hatalı, {sum(bool(L) and not any(s == '✗' for s, _ in L) for L in sonuc.values())} bakılacak.")
    return bool(x)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("komut", choices=["havuz", "bolum", "dosya"])
    ap.add_argument("ad", nargs="*")
    ap.add_argument("--en", type=float, default=88)
    a = ap.parse_args()
    if a.komut == "havuz":
        sec = None
        if a.ad:
            K = [k for b in a.ad for k in ([x["kayit"] for x in havuz.liste([b])] if "/" in b else [k for k in havuz.sorular().values() if not k["taslak"] and (k["bolum"] == b or k["konu"] == b)]) if k]
            sec = [f"{k['bolum']}/{k['q']['id']}" for k in K] + [f"{k['bolum']}/{k['q']['bg']}" for k in K if k["q"].get("bg")]
        sys.exit(yaz({ad: kusur(s) for ad, (t, s) in havuz_cizimleri(sec).items()}))
    if a.komut == "dosya":
        sys.exit(yaz({Path(d).name: svg_denet(d, a.en) for d in a.ad}))
    sonuc = {}
    for b in a.ad:
        for p in havuz.icerik_dosyalari(b):
            kod = re.search(r"\d+-\d+-(?:\d+|son)", p.stem)[0]
            for i, (ne, en) in enumerate(re.findall(r"\[Görsel:([^\]]*?(\d+) mm[^\]]*)\]", p.read_text(encoding="utf-8")), 1):
                d = havuz.kok() / "icerik-yonergesi" / "-".join(kod.split("-")[:2]) / "gorseller" / f"{kod}-{i}.svg"
                sonuc[f"{kod}-{i}"] = svg_denet(d, float(en))
    sys.exit(yaz(sonuc))
