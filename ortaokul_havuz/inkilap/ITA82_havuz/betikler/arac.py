"""İnkılap 8 · 2. ünite (İTA.8.2.x) soru havuzu araçları.
Kullanım: set betiği `from arac import *`, sorular q(...) ile yazılır, sonunda set_kaydet(...).
- Şıklar: sabit=False ise doğru şık ilk sıradadır; araç onu sette harf dengesine göre yerleştirir.
  sabit=True (öncüllü, sayısal, sıralı şık) ise cevap harfi verilir, şık sırası korunur.
- Görsel: g=("ust", "V11", [metinler], numaralar) taban PNG'ye bağlantılı SVG (gömülü parça yok);
  g=("gk", fonksiyon_adı, argümanlar...) gkit vektör şeması; g=("bar"/"cizgi"/"pasta", ...) veri grafiği.
- Denetim: mantık ≤ %20, ≥ 10 mantık, görsel oranı, zorluk, kalıp varlığı, taban görsel ≤ 3 kullanım, tekrar taraması."""
import json, os, re, sys, html, importlib.util, collections, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA811_havuz/betikler")
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8"); sys.path.insert(0, "/mnt/project-files/vektor_cizim")
import gkit as G

KOK = "/mnt/project-files/ortaokul_havuz/inkilap/ITA82_havuz"
GOR = "/mnt/project-files/gorseller/inkilap/8"
OC = {}
for m in re.finditer(r"\| (İTA\.8\.\d\.\d) \| (.+?) \|", open("/mnt/project-files/ortaokul_havuz/inkilap/00_KAZANIM_LISTESI_VE_HAVUZ_ONERISI.md").read()):
    OC.setdefault(m.group(1), m.group(1) + " " + m.group(2).strip())
KONU = {"1": "Birinci Dünya Savaşı'nın Sebepleri", "2": "Birinci Dünya Savaşı'nda Osmanlı Devleti", "3": "Mondros Ateşkes Antlaşması",
        "4": "Kuvâ-yı Millîye", "5": "Millî Mücadele'nin Hazırlık Dönemi", "6": "Misakımillî ve TBMM'nin Açılışı",
        "7": "TBMM'ye Karşı Ayaklanmalar", "8": "Sevr Antlaşması"}

# ---------- taban görseller ----------
_TABAN = {}
def taban(kz, v):
    """kz '1'..'8', v 'V11' → (png yolu, w, h, etiket alanları, numara halkaları)."""
    key = (kz, v)
    if key in _TABAN: return _TABAN[key]
    d = f"{GOR}/ITA.8.2.{kz}"; png = f"{d}/ITA82{kz}_{v}.png"
    meta_yol = f"{d}/_etiket_alanlari.json"
    meta = json.load(open(meta_yol)) if os.path.exists(meta_yol) else {}
    if v not in meta:
        meta = _alan_cikar(kz)
    m = meta[v]; _TABAN[key] = (png, m["w"], m["h"], m["alan"], m["halka"]); return _TABAN[key]

def _alan_cikar(kz):
    from vektorkit import harita as H
    halk = []
    eski = H.Harita.numara
    def num(self, lon, lat, r=26, renk="#5e0f22"):
        halk.append(list(map(lambda v: round(v, 1), self.xy(lon, lat))) + [r]); return eski(self, lon, lat, r, renk)
    H.Harita.numara = num
    meta = {}
    for dosya in ("sahneler.py", "ek_sahneler.py"):
        p = f"{GOR}/ITA.8.2.{kz}/{dosya}"
        if not os.path.exists(p): continue
        spec = importlib.util.spec_from_file_location("m" + kz + dosya[:2], p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        ilk = getattr(m, "ILK", 1); n = ilk - 1
        for fn in m.OZEL:
            fn = fn[0] if isinstance(fn, tuple) else fn
            n += 1; halk.clear(); v = f"V{n:02d}"
            if fn.__code__.co_argcount == 1: meta[v] = dict(w=0, h=0, alan=[], halka=[]); continue
            s = fn(); meta[v] = dict(w=s.w, h=s.h, alan=[list(a) for a in s.etiket_alanlari], halka=list(halk))
        for fn, kw, *_ in getattr(m, "SABLON", []):
            n += 1; halk.clear(); r = fn(**kw); r = r[0] if isinstance(r, tuple) else r
            meta[f"V{n:02d}"] = dict(w=r.w, h=r.h, alan=[list(a) for a in r.etiket_alanlari], halka=list(halk))
    H.Harita.numara = eski
    json.dump(meta, open(f"{GOR}/ITA.8.2.{kz}/_etiket_alanlari.json", "w"))
    return meta

def _yazi(x, y, w, h, metin, fs=40, kalin=False, renk="#1d2a33"):
    from ink_ortak import yazi
    return yazi(x, y, w, h, metin, fs, renk, kalin)

def ust_svg(kz, v, metinler, numaralar, hedef, fs=54, ek=""):
    png, w, h, alan, halka = taban(kz, v)
    if not w:  # grafik tabanı (matplotlib): boyutu PNG'den
        from PIL import Image
        iw, ih = Image.open(png).size; w, h = 1600, round(1600 * ih / iw)
    rel = os.path.relpath(png, os.path.dirname(hedef))
    o = f'<image href="{html.escape(rel)}" x="0" y="0" width="{w}" height="{h}"/>'
    for (x, y, ww, hh), m in zip(alan, metinler or []):
        if m: o += '<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" fill="#fff" opacity="0"/>' % (x, y, ww, hh) + _yazi(x, y, ww, hh, m, fs)
    for (x, y, r), s in zip(halka, numaralar or []):
        if s:
            R = max(r * 1.45, 40)
            o += (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R:.0f}" fill="#fff" stroke="#5e0f22" stroke-width="6"/>'
                  f'<text x="{x:.1f}" y="{y + R * 0.4:.1f}" text-anchor="middle" font-family="Arial" font-weight="bold" '
                  f'font-size="{R * 1.15:.0f}" fill="#5e0f22">{html.escape(str(s))}</text>')
    o += ek
    open(hedef, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Arial, Helvetica, sans-serif">'
                           f'<rect width="{w}" height="{h}" fill="#fff"/>{o}</svg>')

def agac_ek():
    """bos_agac tabanı (V15 vb.) için D/Y dal etiketleri ve 1-8 çıkış numaraları."""
    o = ""
    def t(x, y, s, fs=40): return f'<text x="{x}" y="{y + fs * 0.36:.0f}" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="{fs}" fill="#5e0f22">{s}</text>'
    for x, y, s in ((616, 294, "D"), (984, 294, "Y"), (320, 565, "D"), (520, 565, "Y"), (1080, 565, "D"), (1280, 565, "Y")): o += t(x, y, s, 36)
    for cx in (208, 608, 992, 1392):
        for dx, s in ((-70, "D"), (70, "Y")): o += f'<circle cx="{cx+dx}" cy="865" r="24" fill="#fff"/>' + t(cx + dx, 865, s, 32)
    for i, x in enumerate((138, 278, 538, 678, 922, 1062, 1322, 1462), 1): o += t(x, 1010, str(i), 52)
    return o

def _halka_t(x, y, s, fs=44):
    return f'<text x="{x:.0f}" y="{y + fs * 0.36:.0f}" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="{fs}" fill="#5e0f22">{s}</text>'

def eslestir_ek(n, m=None, sol="1234567", sag="abcdefg", W=1600, H=1000):
    """bos_eslestir tabanının halkalarına numara/harf yazar."""
    m = m or n; o = ""; bw, gap = 560, 30
    for k, x, et in ((n, 60 + 55, sol), (m, W - 60 - bw + bw - 55, sag)):
        bh = (H - 80 - gap * (k - 1)) / k
        for i in range(k): o += _halka_t(x, 40 + i * (bh + gap) + bh / 2, et[i])
    return o

def kart_ek(n, etiket="1234567", W=1600, H=900):
    """bos_kartlar tabanının halkalarına numara yazar."""
    import math
    cols = 2 if n <= 4 else 3; rows = math.ceil(n / cols); cw = (W - 60 * (cols + 1)) / cols; chh = (H - 50 * (rows + 1)) / rows; o = ""
    for i in range(n):
        r, c = divmod(i, cols); o += _halka_t(60 + c * (cw + 60) + 70, 50 + r * (chh + 50) + chh / 2, etiket[i], 48)
    return o

# ---------- veri grafikleri (kendi çizimimiz) ----------
def bar_svg(baslik, etiketler, degerler, yad, hedef, renkler=None, ymax=None, birim="", yatay=False):
    W, H = 400, 250; L, T, R, B = 52, 34, 392, 206
    ymax = ymax or max(degerler) * 1.15
    adim = _adim(ymax); ymax = adim * (int(ymax / adim) + (0 if ymax % adim == 0 else 1))
    o = G.text(W / 2, 18, baslik, 13.5, G.KOYU, True)
    for i in range(0, int(ymax / adim) + 1):
        v = i * adim; y = B - v / ymax * (B - T)
        o += f'<line x1="{L}" y1="{y:.1f}" x2="{R}" y2="{y:.1f}" stroke="#ddd" stroke-width="1"/>' + G.text(L - 5, y + 4, _sayi(v), 10.5, "#333", a="end")
    n = len(degerler); bw = (R - L) / n
    for i, (e, v) in enumerate(zip(etiketler, degerler)):
        x = L + i * bw + bw * 0.18; hh = v / ymax * (B - T); c = (renkler or G.PAL_K)[i % len(renkler or G.PAL_K)]
        o += f'<rect x="{x:.1f}" y="{B - hh:.1f}" width="{bw * 0.64:.1f}" height="{hh:.1f}" fill="{c}" stroke="#333" stroke-width="0.8"/>'
        o += G.text(x + bw * 0.32, B - hh - 4, _sayi(v) + birim, 10.5, "#1d2a33", True)
        for j, s in enumerate(G.wrap(e, bw - 2, 10.5)): o += G.text(x + bw * 0.32, B + 14 + j * 12, s, 10.5)
    o += f'<line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="#333" stroke-width="1.4"/><line x1="{L}" y1="{T - 6}" x2="{L}" y2="{B}" stroke="#333" stroke-width="1.4"/>'
    o += f'<text x="14" y="{(T + B) / 2:.0f}" font-size="10.5" text-anchor="middle" transform="rotate(-90 14 {(T + B) / 2:.0f})" fill="#333">{html.escape(yad)}</text>'
    G.save(hedef, o, H)

def cizgi_svg(baslik, xler, seriler, yad, hedef, ymax=None):
    """seriler: [(ad, [değerler], renk_idx)]"""
    W, H = 400, 250; L, T, R, B = 52, 34, 392, 206
    tum = [v for _, vs, *_ in seriler for v in vs if v is not None]; ymax = ymax or max(tum) * 1.15
    adim = _adim(ymax); ymax = adim * (int(ymax / adim) + (0 if ymax % adim == 0 else 1))
    o = G.text(W / 2, 18, baslik, 13.5, G.KOYU, True)
    for i in range(0, int(ymax / adim) + 1):
        v = i * adim; y = B - v / ymax * (B - T)
        o += f'<line x1="{L}" y1="{y:.1f}" x2="{R}" y2="{y:.1f}" stroke="#ddd"/>' + G.text(L - 5, y + 4, _sayi(v), 10.5, "#333", a="end")
    n = len(xler); X = lambda i: L + (i + 0.5) * (R - L) / n
    for i, s in enumerate(xler): o += G.text(X(i), B + 14, s, 10.5)
    for k, (ad, vs, ci) in enumerate(seriler):
        c = G.PAL_K[ci]; pts = [(X(i), B - v / ymax * (B - T)) for i, v in enumerate(vs) if v is not None]
        o += '<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="none" stroke="{c}" stroke-width="2.2"' + (' stroke-dasharray="6 4"' if k % 2 else "") + "/>"
        for x, y in pts: o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{c}"/>'
        if len(seriler) > 1: o += f'<rect x="{L + 8 + k * 120}" y="{T - 2}" width="14" height="4" fill="{c}"/>' + G.text(L + 26 + k * 120, T + 3, ad, 10.5, "#333", a="start")
    o += f'<line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="#333" stroke-width="1.4"/><line x1="{L}" y1="{T - 6}" x2="{L}" y2="{B}" stroke="#333" stroke-width="1.4"/>'
    o += f'<text x="14" y="{(T + B) / 2:.0f}" font-size="10.5" text-anchor="middle" transform="rotate(-90 14 {(T + B) / 2:.0f})" fill="#333">{html.escape(yad)}</text>'
    G.save(hedef, o, H)

RENK8 = ["#9b1d3a", "#2f6496", "#4d7d2a", "#b0640f", "#6a3fb0", "#9a7b00", "#2a8f8f", "#7a7a7a"]
def pasta_svg(baslik, dilimler, hedef, yuzde=True):
    """dilimler: [(etiket, değer)] — etiket ve yüzde lejantta."""
    import math
    top = sum(v for _, v in dilimler); cx, cy, r = 118, 140, 92; a = -90; o = G.text(200, 18, baslik, 13.5, G.KOYU, True)
    for i, (e, v) in enumerate(dilimler):
        b = a + 360 * v / top; la = 1 if b - a > 180 else 0
        x1, y1 = cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)); x2, y2 = cx + r * math.cos(math.radians(b)), cy + r * math.sin(math.radians(b))
        o += f'<path d="M{cx},{cy} L{x1:.1f},{y1:.1f} A{r},{r} 0 {la} 1 {x2:.1f},{y2:.1f} Z" fill="{RENK8[i % 8]}" stroke="#fff" stroke-width="2"/>'
        st = min(30, 190 / max(len(dilimler), 1)); y = 50 + i * st
        o += f'<rect x="232" y="{y - 11}" width="14" height="14" fill="{RENK8[i % 8]}"/>' + G.text(252, y, f"{e}" + (f" (%{round(100 * v / top)})" if yuzde else ""), min(11.5, st * 0.5), "#1d2a33", a="start")
        a = b
    G.save(hedef, o, 250)

def _adim(m):
    for a in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 2500, 5000, 10000, 20000, 50000, 100000, 200000, 500000, 1000000):
        if m / a <= 6: return a
    return 10 ** 6
def _sayi(v): return f"{v:,.0f}".replace(",", ".") if v == int(v) else str(v).replace(".", ",")

# ---------- soru ----------
def q(kalip, zorluk, mantik, kok, siklar, celd, ilke, veri, cevap=None, g=None, tablo=None, kok_tipi=None, beceri="çıkarım",
      sabit=False, uyaran=None, cizim=None, baglam=None):
    assert len(siklar) == 4 and len(celd) == 3, kok[:60]
    return dict(_kalip=kalip, _zor=zorluk, _mantik=mantik, kok=kok, _siklar=siklar, _celd=celd, ilke=ilke, veri=veri,
                _cevap=cevap, _g=g, tablo=tablo, kok_tipi=kok_tipi, beceri=beceri, _sabit=sabit or cevap is not None, _uyaran=uyaran,
                _cizim=cizim, _baglam=baglam)

def oy(baslik_uyaran, maddeler, oc_alt=None, g=None, tablo=None, cizim=None):
    """Açık uçlu OYSS maddesi. maddeler: [(soru, puan, beklenen cevap / puanlama)]"""
    return dict(_oy=True, uyaran_metin=baslik_uyaran, maddeler=maddeler, _g=g, tablo=tablo, _cizim=cizim)

KALIPLAR = ["öncüllü", "bağlam", "grafikli", "görselli", "uzun şıklı"]

def _gorsel(g, kz, klasor, ad):
    hedef = f"{klasor}/gorseller/{ad}.svg"; os.makedirs(os.path.dirname(hedef), exist_ok=True)
    t = g[0]; taban_ad = None
    if t == "ust":
        v = g[1]; met = g[2] if len(g) > 2 else []; num = g[3] if len(g) > 3 else []; fs = g[4] if len(g) > 4 else 54
        kz2 = kz
        if "/" in v: kz2, v = v.split("/")
        ust_svg(kz2, v, met, num, hedef, fs, g[5] if len(g) > 5 else ""); taban_ad = f"ITA82{kz2}_{v}"; uy = "resim" if _tur(kz2, v) == "resim" else "şema"
    elif t == "gk":
        fn = getattr(G, g[1]); b, h = fn(*g[2:]); G.save(hedef, b, h); uy = "şema"
    elif t == "bar": bar_svg(*g[1:], hedef=hedef) if False else bar_svg(g[1], g[2], g[3], g[4], hedef, **(g[5] if len(g) > 5 else {})); uy = "grafik"
    elif t == "cizgi": cizgi_svg(g[1], g[2], g[3], g[4], hedef, **(g[5] if len(g) > 5 else {})); uy = "grafik"
    elif t == "pasta": pasta_svg(g[1], g[2], hedef); uy = "grafik"
    elif t == "harita":  # ("harita", kz/V, numaralar, metinler) eşanlamlı
        return _gorsel(("ust", g[1], g[3] if len(g) > 3 else [], g[2]), kz, klasor, ad)
    else: raise ValueError(t)
    return f"gorseller/{ad}.svg", uy, taban_ad

_RESIM = {}
def _tur(kz, v):
    """Tabanın türü: harita/sahne → resim, şablon → şema (GORSEL_PLANI.md'den)."""
    if kz not in _RESIM:
        _RESIM[kz] = {}
        for dosya in ("GORSEL_PLANI.md", "EK_GORSEL_PLANI.md"):
            p = f"{GOR}/ITA.8.2.{kz}/{dosya}"
            if os.path.exists(p):
                for l in open(p):
                    m = re.match(r"\| ITA82\d_(V\d+) \| .*? \| (Harita|Sahne / şema|Grafik)", l)
                    if m: _RESIM[kz][m.group(1)] = "resim" if m.group(2) in ("Harita", "Sahne / şema") else "grafik"
    return _RESIM[kz].get(v, "şema")

def set_kaydet(kz, set_no, sorular, oyss=None, tohum=0):
    kod = f"İTA.8.2.{kz}"; klasor = f"{KOK}/ITA82{kz}/setler/T{set_no:02d}"; os.makedirs(klasor, exist_ok=True)
    for f in os.listdir(klasor + "/gorseller") if os.path.exists(klasor + "/gorseller") else []: os.remove(f"{klasor}/gorseller/{f}")
    # harf dengesi
    sabit = collections.Counter(s["_cevap"] for s in sorular if s["_sabit"])
    say = collections.Counter({h: sabit.get(h, 0) for h in "ABCD"}); dongu = itertools.cycle("ABCD"[tohum % 4:] + "ABCD"[:tohum % 4])
    cikti = []; uyar = []
    for i, s in enumerate(sorular, 1):
        L = "ABCD"
        if s["_sabit"]:
            siklar = s["_siklar"]; cev = s["_cevap"]; yanlis = [h for h in L if h != cev]
            celd = dict(zip(yanlis, s["_celd"]))
        else:
            en_az = min(say.values()); aday = [h for h in L if say[h] == en_az]
            while True:
                h = next(dongu)
                if h in aday: break
            cev = h; say[h] += 1
            dogru, yanl = s["_siklar"][0], s["_siklar"][1:]; yc = list(zip(yanl, s["_celd"]))
            siklar = []; celd = {}; k = 0
            for j, hh in enumerate(L):
                if hh == cev: siklar.append(dogru)
                else: siklar.append(yc[k][0]); celd[hh] = yc[k][1]; k += 1
        d = dict(no=i, ogrenme_ciktisi=OC[kod], kalip=s["_kalip"], mantik=s["_mantik"], beceri=s["beceri"], zorluk=s["_zor"])
        gorsel = None; taban_ad = None; uy = s["_uyaran"]
        if s["_g"]:
            gorsel, uy0, taban_ad = _gorsel(s["_g"], kz, klasor, str(i)); uy = uy or uy0
        elif s["tablo"]: uy = uy or "tablo"
        uy = uy or "metin"
        kt = s["kok_tipi"] or ("öncüllü" if "öncüllü" in s["_kalip"] else ("olumsuz" if "<u>" in s["kok"] else "olumlu"))
        d.update(uyaran=uy, uyaranlar=(["tablo"] if s["tablo"] and uy != "tablo" else []), kok_tipi=kt,
                 baglam=s["_baglam"] if s["_baglam"] is not None else ("bağlam" in s["_kalip"]), kok=s["kok"])
        if s["tablo"]: d["tablo"] = s["tablo"]
        if gorsel:
            d["gorsel"] = gorsel
            d["cizim"] = dict(tur=s["_g"][0] if s["_g"][0] != "gk" else s["_g"][1], tarif=s["_cizim"] or "", taban=taban_ad,
                              cizen="Claude (vektör, taban PNG bağlantılı)" if taban_ad else "Claude (vektör)", sizdirma="Görselde cevap yazılı değil.", durum="cizildi")
        d.update(secenekler=siklar, cevap=cev, ilke=s["ilke"], veri=s["veri"], sonuc=f"Cevap {cev}.", celdiriciler=dict(sorted(celd.items())), surum=1)
        cikti.append(d)
    oy_cikti = []
    for j, o in enumerate(oyss or [], 1):
        d = dict(no=f"Y{j}", tur="açık uçlu", ogrenme_ciktisi=OC[kod],
                 kok=o["uyaran_metin"], parts=[dict(label="abcde"[k] + ")", kok=m[0], puan=m[1], beklenen=m[2]) for k, m in enumerate(o["maddeler"])])
        if o["_g"]:
            d["gorsel"], _, d["taban"] = _gorsel(o["_g"], kz, klasor, f"Y{j}")
        if o["tablo"]: d["tablo"] = o["tablo"]
        oy_cikti.append(d)
    veri = dict(kademe="ortaokul", ders="T.C. İnkılap Tarihi ve Atatürkçülük", ders_kod="inkilap", sinif=8, program="2018",
                baslik=f"{kod} · {KONU[kz]} · Site Testi {set_no:02d}", sinav_profili="LGS", kazanim=kod, set_no=set_no,
                sorular=cikti, acik_uclu=oy_cikti)
    json.dump(veri, open(f"{klasor}/sorular.json", "w"), ensure_ascii=False, indent=1)
    rapor(veri, klasor)
    return veri

def rapor(v, klasor=""):
    qs = v["sorular"]; n = len(qs); u = []
    c = collections.Counter(x["mantik"] for x in qs)
    if len(c) < 10: u.append(f"mantık çeşidi {len(c)}<10")
    for k, m in c.items():
        if m / n > 0.20: u.append(f"{k} %{100 * m // n}")
    gor = sum(x["uyaran"] in ("resim", "şema", "grafik") for x in qs)
    if gor / n < 0.6: u.append(f"görsel %{100 * gor // n}")
    for k in KALIPLAR:
        if not any(k in x["kalip"] for x in qs): u.append("kalıp yok: " + k)
    if not v.get("acik_uclu"): u.append("açık uçlu madde yok")
    z = collections.Counter(x["zorluk"] for x in qs); h = collections.Counter(x["cevap"] for x in qs)
    print(f"{v['baslik']}: {n} soru · görsel {gor} (%{100 * gor // n}) · mantık {len(c)} · zorluk {dict(z)} · harf {dict(sorted(h.items()))} · açık uçlu {len(v.get('acik_uclu', []))}"
          + (" · UYARI: " + "; ".join(u) if u else " · ok"))

# ---------- kazanım geneli denetim ----------
def _norm(s): return re.sub(r"[^a-zçğıöşü0-9 ]", " ", re.sub(r"<[^>]+>", " ", s.lower())).split()
def kazanim_denetim(kz):
    import glob
    yollar = sorted(glob.glob(f"{KOK}/ITA82{kz}/setler/T*/sorular.json"))
    tum = []; taban_say = collections.Counter(); mantik = collections.Counter(); gor = 0; oy = 0
    for p in yollar:
        v = json.load(open(p)); oy += len(v.get("acik_uclu", []))
        for x in v["sorular"]:
            tum.append((os.path.basename(os.path.dirname(p)), x["no"], x["kok"] + " " + " ".join(x["secenekler"])))
            mantik[x["mantik"]] += 1; gor += x["uyaran"] in ("resim", "şema", "grafik")
            if x.get("cizim", {}).get("taban"): taban_say[x["cizim"]["taban"]] += 1
        for x in v.get("acik_uclu", []):
            if x.get("taban"): taban_say[x["taban"]] += 1
    # tekrar: kelime 5-gram Jaccard
    gr = [(a, b, set(zip(*[_norm(t)[i:] for i in range(5)]))) for a, b, t in tum]
    benz = []
    for i in range(len(gr)):
        for j in range(i + 1, len(gr)):
            A, B = gr[i][2], gr[j][2]
            if A and B:
                jac = len(A & B) / len(A | B)
                if jac > 0.25: benz.append((gr[i][:2], gr[j][:2], round(jac, 2)))
    n = len(tum)
    print(f"İTA.8.2.{kz}: {len(yollar)} set · {n} test · {oy} açık uçlu · görsel %{100 * gor // max(n, 1)} · mantık {dict(mantik.most_common())}")
    fazla = {k: v for k, v in taban_say.items() if v > 3}
    print("taban görsel kullanımı:", len(taban_say), "farklı", "· 3'ü aşan:", fazla or "yok")
    print("benzer soru çiftleri:", benz or "yok")
    return dict(n=n, oy=oy, taban=dict(taban_say), benz=benz)

def kor_paket(kz, setler, hedef):
    """Cevapsız kör çözüm paketi (markdown)."""
    o = []
    for t in setler:
        v = json.load(open(f"{KOK}/ITA82{kz}/setler/T{t:02d}/sorular.json"))
        for x in v["sorular"]:
            s = f"### T{t:02d}-{x['no']}\n{re.sub('<[^>]+>', '', x['kok'])}\n"
            if x.get("tablo"):
                tb = x["tablo"]; s += "\nTablo: " + " | ".join(tb["baslik"]) + "\n" + "\n".join(" | ".join(map(str, r)) for r in tb["satirlar"]) + "\n"
            if x.get("gorsel"):
                s += f"\n[Görsel: /tmp/ita82/ITA82{kz}/setler/T{t:02d}/{x['gorsel'][:-4]}.png]\n"
            s += "\n" + "\n".join(f"{h}) {c}" for h, c in zip("ABCD", x["secenekler"])) + "\n"
            o.append(s)
    open(hedef, "w").write("\n".join(o))

def png_yap(kz, setler, px=900):
    """Kör çözüm ve önizleme için gorseller/*.svg → .png (bağlantılı taban dahil)."""
    import cairosvg, glob
    for t in setler:
        for p in glob.glob(f"{KOK}/ITA82{kz}/setler/T{t:02d}/gorseller/*.svg"):
            h = p.replace(KOK, "/tmp/ita82")[:-4] + ".png"; os.makedirs(os.path.dirname(h), exist_ok=True)
            cairosvg.svg2png(url=p, write_to=h, output_width=px, unsafe=True)

# ---------- ek taban görseller (V18+) ----------
def ek_uret(kz, ozel, sablon, ilk=18):
    """ozel: [(fonksiyon, 'açıklama', 'Harita'|'Sahne / şema')]; sablon: [(fonksiyon, kwargs, 'açıklama')]."""
    from ink_ortak import kaydet
    out = f"{GOR}/ITA.8.2.{kz}"; n = ilk - 1; satir = []
    for fn, ac, tur in ozel:
        n += 1; kod = f"ITA82{kz}_V{n:02d}"; kaydet(fn(), out, kod); satir.append(f"| {kod} | {ac} | {tur} |")
    for fn, kw, ac in sablon:
        n += 1; kod = f"ITA82{kz}_V{n:02d}"; r = fn(**kw); r = r[0] if isinstance(r, tuple) else r; kaydet(r, out, kod)
        satir.append(f"| {kod} | {ac} | Şablon |")
    open(f"{out}/EK_GORSEL_PLANI.md", "w").write(f"# İTA.8.2.{kz} · Ek görseller (soru yazımı hattı)\n\nKod: `ek_sahneler.py`. Görselde yazı yok; etiketler soruya göre bağlantılı SVG ile eklenir.\n\n| Kod | Sahne | Tür |\n|---|---|---|\n" + "\n".join(satir) + "\n")
    if os.path.exists(f"{out}/_etiket_alanlari.json"): os.remove(f"{out}/_etiket_alanlari.json")
    _TABAN.clear(); _RESIM.clear(); _alan_cikar(kz)
    return n

def baski(kz, set_no, cozumlu=False, cikti=None):
    """Örnek sayfa: SVG'leri PNG'ye çevirip (Chrome img içinde bağlantılı görsel açmaz) A düzeniyle PDF basar."""
    import subprocess, copy
    png_yap(kz, [set_no], px=800)
    src = f"{KOK}/ITA82{kz}/setler/T{set_no:02d}"; v = json.load(open(f"{src}/sorular.json")); d = copy.deepcopy(v)
    pdir = src.replace(KOK, "/tmp/ita82"); n = len(d["sorular"])
    for x in d["sorular"]:
        if x.get("gorsel"): x["gorsel"] = f"{pdir}/{x['gorsel'][:-4]}.png"
    for j, x in enumerate(d.get("acik_uclu", []), 1):
        x["no"] = n + j
        if x.get("gorsel"): x["gorsel"] = f"{pdir}/{x['gorsel'][:-4]}.png"
        d["sorular"].append(x)
    os.makedirs(pdir, exist_ok=True); json.dump(d, open(f"{pdir}/baski.json", "w"), ensure_ascii=False)
    cikti = cikti or f"{pdir}/T{set_no:02d}_{'cozumlu' if cozumlu else 'ogrenci'}.pdf"
    hp = f"{pdir}/baski.html"
    subprocess.run(["python3", "/mnt/project-files/sayfa_duzeni/kod/a_duzeni.py", f"{pdir}/baski.json", "--html", "-o", hp] + (["--cozumlu"] if cozumlu else []), capture_output=True, text=True)
    h = open(hp).read().replace("await Promise.all([...document.images].map(i=>i.decode().catch(()=>0)));", "")  # çok görselde headless decode takılıyor
    open(hp, "w").write(h)
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--no-pdf-header-footer",
                    "--virtual-time-budget=20000", f"--print-to-pdf={cikti}", "file://" + hp], capture_output=True, text=True, timeout=240)
    print(cikti); return cikti
