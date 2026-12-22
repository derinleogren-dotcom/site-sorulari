"""Tarif dosyalarının ortak yardımcıları ve temsilî tarih bölgeleri."""
from motor import *
from harita import *
from harita import _v
from motor import _r
from shapely.geometry import Polygon as _P
from shapely.ops import unary_union as _U
_K = "#c8261e"; _M = "#1f63b5"; _T = "#e8963a"
bosk = lambda x, s="": f'<div class="kutu orta" style="{s}">{m(x)}</div>'
soru = "<span style='font-size:84px;line-height:1;color:#b3221a;font-weight:700'>?</span>"
_dv = _v("devlet10")
_al = lambda *k: _U([_dv[a] for a in k if a in _dv])
_kes = lambda s, x0, y0, x1, y1: s.intersection(box(x0, y0, x1, y1))
_kr = _v("kara10")
_balkan = _kr.intersection(_P([(15.8,45.1),(19,45),(22.6,44.7),(26,43.7),(28.7,43.8),(28.9,41.5),(29,41.05),(27.2,40.6),(26.1,40),(25.4,39.9),(24.8,37.5),(23.5,36.2),(21,36.4),(19.3,39.5),(19,41.8),(17.5,43),(15.8,44)]))
_anad = _kr.intersection(_P([(26,40),(27.2,40.55),(29.05,41.1),(29.2,41.6),(33,42.3),(37.5,41.4),(38.4,40.8),(38,39.2),(36.9,38),(36,36.6),(35.5,35.8),(28,36),(25.9,38)]))
_mac = _P([(16.2,46.9),(17,48),(18.8,48.1),(20.5,48.5),(22.8,48),(21.6,46.4),(20,45.9),(18.6,45.8),(16.6,46.3)]); _sam = _kr.intersection(_P([(35.6,36),(36.6,36.7),(38.5,36.9),(42,37.3),(44.6,37.2),(45.9,35.6),(45.9,33.5),(47.8,31.2),(48.6,29.8),(47,29.8),(44,30.6),(41,32),(38.8,32),(36.6,29.4),(34.9,29.5),(34.2,31.3),(35,33.5)])); _mis = _kr.intersection(_P([(25,31.8),(25,24),(35.6,24),(34,27),(34.9,29.5),(34.2,31.4),(31,31.8)]))
_buyu = lambda a, b, c: [(_mac,c),(_sam,c),(_mis,c),(_balkan,b),(_anad,a)]

# ---------- öğrenci büstleri ve metne göre simge ----------
_KIZ = set("Ayşe Ece Elif Defne Zeynep Selin Leyla Melis Nehir Oya Hande Sena Ceren Nil Selma Fatma Emine Derya Deniz Duru Azra Merve Esra Beyza İrem Asya Ela Zerrin Nisa Buse Cemre Aslı Meryem Hatice Ada Yağmur Gül Eda Lale Bahar İpek Irmak".split())
def ogr(ad, i=0, b=150, tuz=""):
    r = _r("ogr", ad, i, tuz); kiz = ad.split()[0] in _KIZ
    ten = r.choice(["#f3c9a5", "#e9b88f", "#dca579", "#f6d3b3"]); sac = r.choice(["#2d1d14", "#4a2c1a", "#6b3f22", "#1f1a1a", "#8a4b25"]); g = ["#3f76b5", "#c25b3d", "#4c9468", "#8361a8", "#c99a35", "#3a8f97"][i % 6]
    o = f'<svg viewBox="0 0 160 170" width="{b}" height="{b*1.06:.0f}">'
    st = r.choice("abc")
    if kiz: o += {"a": f'<path d="M36 66C30 10 130 10 124 66l8 66c-20 12-84 12-104 0z" fill="{sac}"/>', "b": f'<path d="M40 62C36 12 124 12 120 62l0 30H40z" fill="{sac}"/><path d="M118 40c34 0 30 50 18 78-10-14-18-30-20-50z" fill="{sac}"/>', "c": f'<path d="M34 70C24 8 136 8 126 70l2 34H32z" fill="{sac}"/>'}[st]
    o += f'<path d="M14 170c0-36 26-46 48-50h36c22 4 48 14 48 50z" fill="{g}"/><path d="M62 104h36v18c-6 14-30 14-36 0z" fill="{ten}" stroke="#0001"/><path d="M58 121l22 20 22-20 8 4-20 26-10-8-10 8-20-26z" fill="#fff"/>'
    o += f'<ellipse cx="80" cy="72" rx="35" ry="42" fill="{ten}"/><circle cx="44" cy="76" r="7" fill="{ten}"/><circle cx="116" cy="76" r="7" fill="{ten}"/>'
    if kiz: o += {"a": f'<path d="M43 66c4-32 26-38 40-38 20 0 32 14 34 38-20-2-34-10-40-20-6 10-18 18-34 20z" fill="{sac}"/>', "b": f'<path d="M43 62c2-28 20-36 37-36s35 8 37 36c-26-14-50-14-74 0z" fill="{sac}"/>', "c": f'<path d="M42 70c0-30 18-44 38-44s38 14 38 44l-8-14H50z" fill="{sac}"/>'}[st]
    else: o += {"a": f'<path d="M42 64c-4-34 20-44 42-42 24 0 38 16 34 42l-8-16c-18 4-44 4-58-2z" fill="{sac}"/>', "b": "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="{sac}"/>' for x, y in ((46,50),(56,36),(72,28),(90,28),(105,37),(114,51),(80,38),(64,42),(96,42))), "c": f'<path d="M42 62c-2-30 16-40 38-40 26 0 40 14 38 40l-10-12-14-10-20 10-18-2z" fill="{sac}"/>'}[st]
    goz = r.choice([1, 0, 0])
    o += '<g fill="#2a211c"><circle cx="66" cy="76" r="4.2"/><circle cx="94" cy="76" r="4.2"/></g><path d="M58 66q8-6 15-1M87 65q8-5 15 1" stroke="#3a261a" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M80 80l-4 11h6" stroke="#b07b55" stroke-width="2.4" fill="none"/><path d="M68 98q12 9 24 0" stroke="#8d3d33" stroke-width="3.4" fill="none" stroke-linecap="round"/>'
    if goz: o += '<g fill="none" stroke="#333" stroke-width="3"><circle cx="66" cy="77" r="12"/><circle cx="94" cy="77" r="12"/><path d="M78 76h4"/></g>'
    return o + "</svg>"
def konusma(L, dik=False):
    """(ad, söz) listesi: öğrenci büstü ve konuşma balonu"""
    if not dik and len(L) <= 3 and max(len(t) for _, t in L) < 150:
        return div("", "".join(f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:flex-end"><div class="bln" style="flex:1;display:flex;align-items:center;text-align:center;margin-bottom:22px">{m(t)}<svg width="34" height="24" viewBox="0 0 34 24" style="position:absolute;bottom:-23px;left:50%;margin-left:-17px"><path d="M1 0L17 22 33 0" fill="#fff" stroke="#555" stroke-width="2.5"/></svg></div>{ogr(a, i, tuz=t)}<b style="background:#fff;border-radius:6px;padding:0 14px;color:#24211d">{a}</b></div>' for i, (a, t) in enumerate(L)), f"display:grid;grid-template-columns:repeat({len(L)},1fr);gap:22px;color:#24211d")
    return div("", "".join(f'<div style="display:flex;gap:26px;align-items:center;flex-direction:{"row" if i%2==0 else "row-reverse"}"><div style="text-align:center;flex:none;width:130px">{ogr(a, i, 105, t)}<br><b style="background:#fff;border-radius:6px;padding:0 12px;color:#24211d">{a}</b></div><div class="bln" style="flex:1;color:#24211d">{m(t)}</div></div>' for i, (a, t) in enumerate(L)), "display:flex;flex-direction:column;gap:18px")
_SOZ = [("gazete|dergi|manşet|basın","newspaper"),("telgraf","n-envelope"),("uçak","airplane"),("denizaltı|donanma|zırhlı|gemi","ship"),("demiryolu|tren|lokomotif","locomotive"),("ferman|anayasa|kanun-|kanunu|kanun-i|genelge|antlaşma|ateşkes|bildiri|karar","scroll"),("meclis|meşrutiyet|mebus|parlamento","classical-building"),("fabrika|sanayi|buhar|makine","factory"),("silah|cephane|top ","bomb"),("cephe|savaş|muharebe|ordu|asker|taarruz","crossed-swords"),("kitap|eser|edebiyat|şiir|yazar","books"),("okul|mekteb|rüştiye|idadi|akademi|öğretmen|öğrenim|eğitim","school"),("borç|vergi|gümrük|para|kapitülasyon|ekonomi","coin"),("göç|muhacir","luggage"),("aile|anne|baba|kardeş|ev ","house"),("şehir|selanik|manastır|izmir|istanbul|ankara","cityscape"),("çiftlik|tarla|köy|buğday|erzak","sheaf-of-rice"),("adalet|mahkeme|hukuk|eşit","balance-scale"),("halk|millet|miting|cemiyet","megaphone"),("sömürge|dünya|devlet","globe-showing-europe-africa")]
def sim(t):
    k = t.replace("İ", "i").replace("I", "ı").lower()
    for d, a in _SOZ:
        if re.search(r"(?<![a-zçğıöşü])(" + d + ")", k): return a
    return ""
def notlar(bas_, L, y, sim_=True):
    """numaralı not listesi; y: yüzey işlevi"""
    g = []
    def bir(t):
        a = sim(t) if sim_ else ""
        if not a or a in g: return ""
        g.append(a); return ikon(a, 66, "sp")
    return y((bas(bas_) if bas_ else "") + "".join(f'<div style="display:flex;gap:18px;align-items:center;margin-bottom:14px"><b class="no">{n}</b><span style="flex:1">{m(t)}</span>{bir(t)}</div>' for n, t in L))

def ogrpano(L, c="", b=""): return pano(izgara(len(L), [div("kart", ogr(a, i, 120, t) + div("kb", a) + div("kt", m(t)), f"--r:{(-1)**i}deg") for i, (a, t) in enumerate(L)], bos=24), b, c)
import json as _j, os as _o
_MET = _j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "metinler.json"), encoding="utf-8"))
def Q(k): return _MET[k]
def no_ayir(t):
    """'1. metin', 'a) metin', 'I · metin' → (no, metin)"""
    x = re.match(r"\s*([IVX]+|\d+|[a-fA-F])\s*(?:[.)·:-]\s*|\s+)(.+)", t, re.S)
    return (x[1], x[2]) if x else ("", t)
def K(t, ik=None, c="", s=""):
    """numaralı kısa metinden kart"""
    n, x = no_ayir(t); return kart(n, sim(x) if ik is None else ik, x, c=c, s=s)
def S(t, ik="", c=""): n, x = no_ayir(t); return satir(n, x, ik, c)
def notq(k, y, sim_=True, son=None): q = Q(k); return C(k, notlar(q[0], [no_ayir(x) for x in q[1:son]], y, sim_))
def adsoz(q): return [(q[i], q[i+1]) for i in range(0, len(q) - 1, 2)]
def ayrik(q): return [tuple(x.strip() for x in t.split(":", 1)) for t in q]
def serit_kag(L, b="", s=""): return "".join(f'<div class="sb" style="{s}">{m(x)}</div>' for x in L)
def temsili(x="(temsilî belge)"): return f'<div style="text-align:right;font-size:27px;opacity:.75;margin-top:12px">{x}</div>'
def ikikol(A, B, ha="", hb="", ca="", cb="", oran="1fr 1.2fr", ik=True):
    return esles([S(x, sim(x) if ik else "", ca) for x in A], [S(x, "", cb) for x in B], ha, hb, oran)
def venk(a, b, A, B, o=soru): return div("venn", f'<div class="vb"><b>{m(a)}</b><b>{m(b)}</b></div><div class="va"><div class="v1">{"".join(p(x) for x in A)}</div><div class="vo">{o}</div><div class="v2">{"".join(p(x) for x in B)}</div></div>')
