"""Sosyal/İnkılap soruları için tarayıcıda basılan çizim motoru: pano, tahta, defter, belge, gazete, telgraf, ekran, harita.
Her tarif dosyası (t_*.py) C("KOD", yüzey(...)) satırlarından oluşur; `python3 bas.py t_01.py ÇIKTI_KLASÖRÜ` PNG üretir.
Tuval 1000 px genişliğindedir ve baskıda 85 mm sütuna iner; bu yüzden en küçük yazı 26 px'tir.
Simgeler: Fluent Emoji Flat ve Noto (MIT / Apache 2.0). Yazı tipleri: Fontsource (OFL)."""
import json, re, random, zlib, os
NM = os.environ.get("NM", "/tmp/ik/node_modules")
_F = json.load(open(f"{NM}/@iconify-json/fluent-emoji-flat/icons.json")); _N = json.load(open(f"{NM}/@iconify-json/noto/icons.json"))
CIZ = {}; TUM = []
_kod = [""]

def ikon(ad, b=None, cls=""):
    K = _F
    if ad.startswith("n-"): K = _N; ad = ad[2:]
    d = K["icons"].get(ad) or K["icons"].get(K.get("aliases", {}).get(ad, {}).get("parent", ""))
    if not d: raise KeyError("simge yok: " + ad)
    if ad in ("",): pass
    w = d.get("width", K.get("width", 32)); h = d.get("height", K.get("height", 32))
    u = f"i{random.randrange(10**9)}"; g = re.sub(r'id="([^"]+)"', lambda m: f'id="{u}{m[1]}"', d["body"]); g = re.sub(r"url\(#([^)]+)\)", lambda m: f"url(#{u}{m[1]})", g); g = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{u}{m[1]}"', g)
    s = f' style="width:{b}px;height:{b}px"' if b else ""
    return f'<svg class="ik {cls}" viewBox="0 0 {w} {h}"{s}>{g}</svg>'

def m(t):
    """metin: **kalın**, _altı çizili_ yok; :simge: satır içi simge; \\n satır."""
    if t is None: return ""
    t = str(t)
    if t.startswith("<"): return t
    t = t.replace("&", "&amp;").replace("<", "&lt;")
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t); t = re.sub(r"~~(.+?)~~", r"<u>\1</u>", t)
    return t.replace("\n", "<br>")

def C(kod, html): CIZ[kod] = html; TUM.append(kod)
def _r(*a): return random.Random(zlib.crc32("|".join(map(str, a)).encode()))
def div(c, x, s="", a=""): return f'<div class="{c}" style="{s}" {a}>{x}</div>'

# ---------- içerik blokları ----------
def bas(t, s=""): return div("bas", m(t), s)
def alt(t, s=""): return div("alt", m(t), s)
def p(t, s=""): return div("p", m(t), s)
def ul(L, im="•"): return "<ul class='u'>" + "".join(f"<li><i>{im}</i><span>{m(x)}</span></li>" for x in L) + "</ul>"
def kart(no="", ik="", t="", b="", c="", s=""):
    """no: rozet, ik: simge ya da simge listesi, b: başlık, t: metin"""
    iks = ik.split() if isinstance(ik, str) else ik
    r = _r(no, t, b).uniform(-1.4, 1.4)
    return div("kart " + c, (f'<b class="no">{no}</b>' if no != "" else "") + (div("iks", "".join(ikon(x) for x in iks)) if iks else "") + (div("kb", m(b)) if b else "") + (div("kt", m(t)) if t else ""), f"--r:{r:.2f}deg;{s}")
def izgara(n, L, c="", bos=20): return div("izg " + c, "".join(L), f"grid-template-columns:repeat({n},1fr);gap:{bos}px")
def akis(L, yon="h", ok="➜"):
    o = {"h": ok, "v": "⬇"}[yon] if ok == "➜" else ok
    return div("akis " + yon, f'<span class="ok">{o}</span>'.join(f'<div class="ak">{x}</div>' for x in L))
def dongu(L, orta=""):
    """dört kutulu saat yönünde döngü"""
    a, b, c, d = L
    return div("dongu", f'<div>{a}</div><span class="ok">➜</span><div>{b}</div><span class="ok">⬆</span><div class="ort">{orta}</div><span class="ok">⬇</span><div>{d}</div><span class="ok">⬅</span><div>{c}</div>')
def neden(L, sag, ters=False, ok=True, oran="1.25fr .5fr 1fr", c=""):
    """soldaki kutulardan sağdakine oklar (tarayıcıda çizilir)"""
    sag = sag if isinstance(sag, list) else [sag]
    A = "".join(f'<div class="bgl" data-a>{x}</div>' for x in L); B = "".join(f'<div class="bgl" data-b>{x}</div>' for x in sag)
    return div("neden bagla " + ("okl " if ok else "") + c, f'<div class="kol">{A}</div><div></div><div class="kol">{B}</div>', f"grid-template-columns:{oran}")
def merkez(orta, L, ok=False, sol=None):
    """ortadaki kutu, iki yana dağılan kutular"""
    n = sol or (len(L) + 1) // 2
    A = "".join(f'<div class="bgl" data-a>{x}</div>' for x in L[:n]); B = "".join(f'<div class="bgl" data-a>{x}</div>' for x in L[n:])
    return div("neden bagla " + ("okl" if ok else ""), f'<div class="kol">{A}</div><div class="kol"><div class="bgl ortak" data-b>{orta}</div></div><div class="kol">{B}</div>', "grid-template-columns:1fr .85fr 1fr;column-gap:56px")
def merdiven(L, yon="sag"):
    """alttan üste çıkan basamaklar; L alttan başlar"""
    n = len(L)
    return div("mdv", "".join(f'<div class="bsm" style="margin-left:{i*(34 if yon=="sag" else 0)}px;margin-right:{(n-1-i)*(34 if yon=="sag" else 0)}px">{x}</div>' for i, x in list(enumerate(L))[::-1]))
def esles(A, B, ha="", hb="", oran="1fr 1.15fr", c=""):
    h = f'<div class="eh">{m(ha)}</div><div class="eh">{m(hb)}</div>' if ha or hb else ""
    return div("esl " + c, h + f'<div class="kol">{"".join(A)}</div><div class="kol">{"".join(B)}</div>', f"grid-template-columns:{oran}")
def satir(no, t, ik="", c=""): return div("str " + c, (f'<b class="no">{no}</b>' if no != "" else "") + (ikon(ik) if ik else "") + f"<span>{m(t)}</span>")
RENK = ["#2f6fb0", "#c2562d", "#3d8a5a", "#7a4ea3", "#b8892b", "#2f8f98"]
def forum(L, c=""):
    o = ""
    for i, (ad, t) in enumerate(L):
        o += div("msj", f'<span class="av" style="background:{RENK[i%6]}">{ad[0]}</span><div class="mk"><b>{m(ad)}</b><br>{m(t)}</div>')
    return div("frm " + c, o)
def balon(ad, t, y="sol"): return div("bln " + y, (f"<b>{m(ad)}</b> " if ad else "") + m(t))
def serit(L, c=""):
    """yatay zaman şeridi: (tarih, metin, simge)"""
    o = "".join(f'<div class="sz">{(ikon(x[2]) if len(x)>2 and x[2] else "")}<b>{m(x[0])}</b><i></i><span>{m(x[1])}</span></div>' for x in L)
    return div("srt " + c, o, f"grid-template-columns:repeat({len(L)},1fr)")
def dserit(L, c=""):
    """dikey zaman şeridi"""
    return div("dsr " + c, "".join(f'<div class="dz"><b>{m(x[0])}</b><i></i><span>{(ikon(x[2]) if len(x)>2 and x[2] else "")}{m(x[1])}</span></div>' for x in L))
def venn(a, A, b, B, o="", O=()):
    return div("venn", f'<div class="vb"><b>{m(a)}</b><b>{m(b)}</b></div><div class="va"><div class="v1">{"".join(p(x) for x in A)}</div><div class="vo">{(f"<b>{m(o)}</b>" if o else "")}{"".join(p(x) for x in O)}</div><div class="v2">{"".join(p(x) for x in B)}</div></div>')
def tablo(B, S, c="", oran=""):
    g = "".join(f'<col style="width:{x}%">' for x in oran.split()) if oran else ""
    return f'<table class="tb {c}">{g}' + ("<tr>" + "".join(f"<th>{m(x)}</th>" for x in B) + "</tr>" if B else "") + "".join("<tr>" + "".join(f"<td>{m(x)}</td>" for x in s) + "</tr>" for s in S) + "</table>"
def iki(a, b, oran="1fr 1fr", bos=30, s=""): return div("iki", f"<div>{a}</div><div>{b}</div>", f"grid-template-columns:{oran};gap:{bos}px;{s}")
def kutu(x, c="", s=""): return div("kutu " + c, m(x), s)
def not_(t, renk="#fff3a6", s=""): return div("yap", m(t), f"background:{renk};--r:{_r(t).uniform(-2,2):.1f}deg;{s}")
def muhur(t="", renk="#9c2b2b"): return f'<svg class="muh" viewBox="0 0 120 120"><g fill="none" stroke="{renk}" opacity=".75"><circle cx="60" cy="60" r="54" stroke-width="5"/><circle cx="60" cy="60" r="42" stroke-width="2"/><path d="M38 66q22-34 44 0M44 74h32M60 34v12" stroke-width="4"/></g></svg>'
def balmumu(): return '<svg class="bal" viewBox="0 0 100 100"><path d="M50 4c14-2 22 7 33 13 12 8 12 20 13 33 1 15-6 24-15 34-9 9-20 11-32 11-14 1-25-5-34-15C5 70 4 60 5 48c0-13 5-23 15-31C29 9 38 5 50 4z" fill="#9d1f22"/><circle cx="50" cy="50" r="29" fill="#b52a2c" stroke="#7c1518" stroke-width="3"/><path d="M50 32l5 12 13 1-10 8 4 13-12-7-12 7 4-13-10-8 13-1z" fill="#8a181b"/></svg>'

# ---------- yüzeyler ----------
def _y(c, x, s="", dis=""): return f'<div id="g" class="{dis}"><div class="yz {c}" style="{s}">{x}</div></div>'
def pano(x, bas_="", c="", s=""):
    r = _r(x[:400] + bas_)
    return _y("pano " + c, (div("pbas " + r.choice(["a", "b", "c"]), m(bas_)) if bas_ else "") + x, s)
def tahta(x, renk="yesil", s=""): return _y("tahta " + renk, x, s)
def defter(x, tur="cizgi", f=None, s=""):
    f = f or _r(x[:500]).choice(["Patrick Hand", "Kalam", "Mali", "Itim", "Shantell Sans", "Sriracha"])
    return _y("defter " + tur, x, f"font-family:'{f}';{s}")
def ikisayfa(a, b, tur="cizgi", f=None): return defter(iki(a, b, bos=70), tur + " ikis", f)
def belge(x, z="kadife", f="Old Standard TT", s=""): return _y("belge", x, f"font-family:'{f}';{s}", "z " + z)
def telgraf(x, ust="TELGRAF", z="ahsap", s=""): return _y("belge telg", f'<div class="tus"><b>{m(ust)}</b><span></span></div>' + x, s, "z " + z)
def gazete(ad, tarih, x, z="ahsap", s=""): return _y("belge gzt", (f'<div class="gad">{m(ad)}</div>' if ad else "") + (f'<div class="gta">{m(tarih)}</div>' if tarih else "") + x, s, "z " + z)
def telefon(ust, x, s="", renk="#1f6f5c"): return _y("tel", f'<div class="tust" style="background:{renk}">{m(ust)}</div><div class="tic">{x}</div>', s, "z gri")
def ekran(x, ust="", tur="tablet", s="", renk="#24476b"): return _y("ekr " + tur, (f'<div class="eust" style="background:{renk}">{m(ust)}</div>' if ust else "") + f'<div class="eic">{x}</div>', s, "z " + ("acik" if tur != "tv" else "koyu"))
def kagit(x, z="acik", s="", c=""): return _y("kagit " + c, x, s, "z " + z)
def afis(x, renk="#fdf6e6", kenar="#b5502c", z="duvar", s="", c=""): return _y("afis " + c, x, f"background:{renk};--k:{kenar};{s}", "z " + z)
def muze(x, ad="", s="", z="kadife"): return _y("muze", x + (f'<div class="plk">{m(ad)}</div>' if ad else ""), s, "z " + z)
def masa(x, z="ahsap", s=""): return _y("masa", x, s, "z " + z)

_G = lambda f, t, o: f"""url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='400' height='400'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='{f}' numOctaves='4' seed='{t}' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .25 0 0 0 0 .15 0 0 0 0 .05 0 0 0 {o} 0'/%3E%3C/filter%3E%3Crect width='400' height='400' filter='url(%23n)'/%3E%3C/svg%3E")"""
def fontlar():
    o = ""
    for f in ["barlow-condensed", "bitter", "caveat", "courier-prime", "itim", "kalam", "lora", "mali", "marck-script", "merriweather", "nunito", "old-standard-tt", "oswald", "patrick-hand", "playfair-display", "roboto-slab", "shantell-sans", "special-elite", "sriracha"]:
        ad = {"old-standard-tt": "Old Standard TT"}.get(f, f.replace("-", " ").title())
        for w in (400, 700):
            for a in ("latin", "latin-ext"):
                y = f"{NM}/@fontsource/{f}/files/{f}-{a}-{w}-normal.woff2"
                if os.path.exists(y): o += f"@font-face{{font-family:'{ad}';font-weight:{w};src:url('file://{y}');unicode-range:{'U+0000-00FF,U+0131,U+0152-0153,U+2000-206F,U+20AC' if a=='latin' else 'U+0100-0130,U+0132-0151,U+0154-024F,U+1E00-1EFF'}}}\n"
    return o
CSS = """*{box-sizing:border-box;margin:0}body{background:#fff;width:1000px;font-family:Nunito;font-size:29px;line-height:1.28;color:#24211d}
#g{width:1000px;position:relative;overflow:hidden}#g.z{padding:34px 40px}.yz{position:relative;width:100%}
.z.ahsap{background:"""+_G(".012 .35", 3, .5)+""",linear-gradient(#b98a5c,#a87747)}.z.kadife{background:"""+_G(".7", 5, .35)+""",radial-gradient(#6a2230,#3d111b)}.z.lacivert{background:"""+_G(".7", 5, .35)+""",radial-gradient(#2b4465,#162338)}
.z.gri{background:linear-gradient(#e7ebee,#ccd4da)}.z.acik{background:"""+_G(".012 .3", 8, .22)+""",linear-gradient(#ecd9bb,#e0c8a3)}.z.koyu{background:linear-gradient(#2a2f38,#15181d)}.z.duvar{background:"""+_G(".5", 2, .1)+""",#dfe6e4}.z.tas{background:"""+_G(".05", 9, .4)+""",#b9b4a8}.z.yesilz{background:"""+_G(".7", 5, .3)+""",radial-gradient(#33594a,#1b3329)}
.bas{font-weight:700;font-size:38px;text-align:center;margin-bottom:18px;line-height:1.15}.alt{font-size:27px;text-align:center;opacity:.8;margin:6px 0 12px}.p{margin:0 0 10px}.p:last-child{margin:0}
.u{list-style:none;padding:0}.u li{display:flex;gap:12px;margin:0 0 10px}.u i{font-style:normal}
.ik{width:84px;height:84px;flex:none}.izg{display:grid;align-items:stretch}.iki{display:grid}.kol{display:flex;flex-direction:column;gap:18px;justify-content:space-around}
.no{display:inline-flex;align-items:center;justify-content:center;min-width:44px;height:44px;padding:0 9px;border-radius:22px;background:var(--k,#b5502c);color:#fff;font:700 27px Nunito;flex:none}
.kart{background:#fffdf8;border:1px solid #cfc6b5;border-radius:8px;padding:16px 16px;text-align:center;position:relative;box-shadow:0 3px 7px #0003;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px}
.kart .no{position:absolute;left:-10px;top:-12px}.iks{display:flex;gap:6px;justify-content:center}.kb{font-weight:700;line-height:1.15}.kt{font-size:28px;line-height:1.22}
.kart.yan .no,.pano .kart.yan .no{position:static}.kart.yan{flex-direction:row;text-align:left;justify-content:flex-start;gap:16px}.kart.duz{box-shadow:none;background:#fff}.kart.no2 .no{position:static}.kart.sol{text-align:left;align-items:flex-start}
.kart.sepya .ik,.sepya .ik{filter:sepia(.75) saturate(.75)}.kart.cizim{background:none;border:3px solid currentColor;box-shadow:none;border-radius:16px 10px 18px 9px}
.sp{filter:sepia(.55) saturate(.8)}.kart:not(.yan):not(.no2):not(:has(.iks)):has(.no){padding-top:36px}.akis{display:flex;align-items:stretch;gap:8px}.akis.v{flex-direction:column}.akis .ak{flex:1}.ok{align-self:center;font:700 36px DejaVu Sans;color:var(--k,#b5502c);line-height:1;text-align:center}
.dongu{display:grid;grid-template-columns:1fr 60px 1fr;gap:12px 14px;align-items:center}.dongu>div{height:100%}
.neden{display:grid;position:relative}.neden>svg.bg{position:absolute;inset:0;width:100%;height:100%;z-index:0;overflow:visible}.neden .kol{z-index:1;justify-content:center}
.mdv{display:flex;flex-direction:column;gap:9px}.bsm{background:#fff;border-left:12px solid var(--k,#b5502c);border-radius:4px;padding:12px 18px;box-shadow:0 3px 6px #0003;display:flex;align-items:center;gap:16px}.bsm .ik{width:62px;height:62px}
.esl{display:grid;gap:16px 90px}.eh{font-weight:700;text-align:center;border-bottom:4px solid var(--k,#b5502c);padding-bottom:4px}
.str{display:flex;align-items:center;gap:14px;background:#fff;border:2px solid #b9b0a0;border-radius:9px;padding:12px 14px;flex:1}.str .ik{width:60px;height:60px}.str.ciz{background:none;border-color:currentColor}.str.yal{background:none;border:0;padding:4px 0}
.msj{display:flex;gap:14px;margin-bottom:16px}.msj:last-child{margin:0}.av{width:62px;height:62px;border-radius:50%;color:#fff;font:700 32px/62px Nunito;text-align:center;flex:none}.mk{background:#fff;border-radius:4px 18px 18px 18px;padding:12px 18px;box-shadow:0 1px 4px #0003;flex:1}
.frm.cizgi .mk{background:none;box-shadow:none;border-bottom:2px solid #d5dade;border-radius:0}
.bln{background:#fff;border:2px solid #555;border-radius:18px;padding:14px 18px;position:relative}
.srt{display:grid;position:relative;text-align:center;gap:14px}.srt:before{content:"";position:absolute;left:0;right:0}.sz{display:flex;flex-direction:column;align-items:center;gap:8px;position:relative}.sz i{width:100%;height:12px;background:var(--k,#b5502c);position:relative}.sz i:after{content:"";position:absolute;left:50%;top:-8px;width:28px;height:28px;margin-left:-14px;border-radius:50%;background:#fff;border:6px solid var(--k,#b5502c)}.srt{gap:0}.sz span{padding:12px 9px 0}.sz b{font-size:32px}
.dz{display:grid;grid-template-columns:190px 34px 1fr;gap:16px;align-items:center;min-height:86px}.dz b{text-align:right;color:var(--k,#b5502c)}.dz i{align-self:stretch;background:linear-gradient(var(--k,#b5502c),var(--k,#b5502c)) center/6px 100% no-repeat;position:relative}.dz i:after{content:"";position:absolute;left:4px;top:50%;margin-top:-13px;width:26px;height:26px;border-radius:50%;background:#fff;border:6px solid var(--k,#b5502c)}.dz span{display:flex;align-items:center;gap:14px;padding:9px 0}.dz .ik{width:60px;height:60px}
.vb{display:flex;justify-content:space-around;font-size:34px;margin-bottom:8px}.va{display:grid;grid-template-columns:1fr .9fr 1fr;position:relative;min-height:400px;align-items:center;text-align:center;padding:26px 34px}.va:before,.va:after{content:"";position:absolute;top:0;bottom:0;width:64%;border-radius:50%;border:5px solid #2f6fb0;background:#2f6fb01f}.va:before{left:0}.va:after{right:0;border-color:#c2562d;background:#c2562d1f}.va>div{z-index:1;padding:0 12px}.va .v1{padding:0 6px 0 22px}.va .v2{padding:0 22px 0 6px}
.tb{width:100%;border-collapse:collapse}.tb td,.tb th{border:2px solid #8d8576;padding:12px 14px;text-align:left;vertical-align:middle}.tb th{background:var(--k,#b5502c);color:#fff;text-align:center}.tb.mrk td{text-align:center}.tb.ciz td,.tb.ciz th{border-color:currentColor;background:none;color:inherit}.tb .ik{width:62px;height:62px;vertical-align:middle}
.kutu{border:3px solid var(--k,#b5502c);border-radius:10px;padding:14px 18px;background:#fff}.kutu.golge{background:#f1ede2;border-color:#b9b0a0}.kutu.kes{border-style:dashed}.kutu.ciz{background:none;border-color:currentColor}.kutu.dolu{background:var(--k,#b5502c);color:#fff;text-align:center;font-weight:700}.kutu.orta{text-align:center}
.yap{padding:20px 20px;box-shadow:0 5px 9px #0004;transform:rotate(var(--r));font-family:'Patrick Hand';font-size:32px}
.muh{width:120px;height:120px}.bal{width:92px;height:92px}
.pano{background:"""+_G(".55", 4, .75)+""",#cf9f64;border:16px solid #8a5a33;padding:34px 36px 38px;box-shadow:inset 0 0 22px #0005}.pano .kart:not(.duz){transform:rotate(var(--r));border-radius:3px}.pano .kart:not(.duz):before{content:"";position:absolute;top:-9px;left:50%;width:22px;height:22px;margin-left:-11px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ff8d7c,#b3221a);box-shadow:2px 4px 4px #0006}
.pano .kart .no{left:8px;top:8px}.pano.mavi{background:"""+_G(".6", 4, .25)+""",#3f6d94;border-color:#d8dde1}.pano.yesil{background:"""+_G(".6", 4, .3)+""",#4d7d5d;border-color:#c8a26b}.pano.gri{background:"""+_G(".6", 4, .2)+""",#aeb6ba;border-color:#6d767c}
.pbas{font:700 38px/1.15 'Roboto Slab';text-align:center;padding:12px 26px;margin:0 auto 34px;width:fit-content;background:#fff;box-shadow:0 3px 7px #0005}.pbas.b{background:#24476b;color:#fff;font-family:Oswald}.pbas.c{background:#f6d96b;font-family:Bitter;transform:rotate(-.6deg)}
.tahta{padding:38px 44px;border:16px solid #a97b4d;font-family:'Patrick Hand';font-size:34px;color:#f5f3ea;--k:#f3d77a}.tahta.yesil{background:"""+_G(".02 .06", 6, .35)+""",#2d5a48}.tahta.siyah{background:"""+_G(".02 .06", 6, .35)+""",#30363a;border-color:#7d5a38}.tahta.beyaz{background:linear-gradient(120deg,#fff,#eef2f4);color:#1f3f77;border-color:#b7bec4;--k:#c0392b}.tahta .bas{font-size:44px;font-weight:400}.tahta .kart{color:#24211d}.tahta .kart.cizim{color:inherit}.tahta .kt{font-size:32px}.tahta .no{background:none;border:3px solid currentColor;color:inherit;font-family:inherit}.tahta .kart:not(.cizim) .no{background:#c0392b;color:#fff;border:0}.tahta .str{color:#24211d}.tahta .str.ciz,.tahta .str.yal{color:inherit}
.defter{background:#fffef9;padding:36px 44px 40px 96px;font-size:33px;color:#1e3c78;border:1px solid #ccc;--k:#c0392b}.defter.cizgi{background:linear-gradient(90deg,transparent 72px,#e58b8b 72px,#e58b8b 75px,transparent 75px),repeating-linear-gradient(#fffef9 0 42px,#bcd3e8 42px 44px)}.defter.kare{background:repeating-linear-gradient(90deg,#c4d8e8 0 1.5px,transparent 1.5px 32px),repeating-linear-gradient(#c4d8e8 0 1.5px,transparent 1.5px 32px),#fffef9;padding-left:44px}.defter.sari{background:repeating-linear-gradient(#fff4c4 0 42px,#e3cf8e 42px 44px)}.defter.duz2{padding-left:44px}
.defter.ikis{padding:36px 40px;background:linear-gradient(90deg,transparent 49%,#0002 49.6%,#0004 50%,#0002 50.4%,transparent 51%),repeating-linear-gradient(#fffef9 0 42px,#c9dbea 42px 44px)}.defter.cizgi{line-height:44px}.defter.ikis{line-height:1.3}.defter .bas{font-size:40px;color:#b3262b}.defter .kt{font-size:31px;line-height:1.2}.defter .kart{color:#24211d;line-height:1.2}.defter .kart.cizim{color:inherit;background:#fffef9}.defter .kutu.ciz,.defter .str.ciz{background:#fffef9}.defter .str{line-height:1.2}
.belge{background:"""+_G(".012", 7, .32)+""","""+_G(".6", 2, .12)+""",radial-gradient(#f3e4bd 55%,#d9bd86);padding:44px 54px;font-size:32px;color:#33261a;box-shadow:0 10px 22px #000a;--k:#7a2f22;border-radius:3px 8px 4px 9px}.belge .bas{font-size:41px;letter-spacing:.5px}
.telg{font-family:'Special Elite';font-size:31px;padding:32px 44px 40px;line-height:1.35}.tus{display:flex;align-items:center;gap:20px;border-bottom:5px double #5b4630;padding-bottom:10px;margin-bottom:22px;font:700 34px 'Old Standard TT';letter-spacing:3px}.tus span{flex:1;height:20px;background:repeating-linear-gradient(90deg,#5b4630 0 22px,transparent 22px 32px,#5b4630 32px 38px,transparent 38px 52px);opacity:.55}.sb{background:#fffaf0;border:1px solid #bba67d;padding:9px 16px;margin:0 0 9px;width:fit-content;max-width:100%}
.gzt{padding:30px 40px 40px}.gad{font:700 62px/1.05 'Playfair Display';text-align:center;letter-spacing:1px}.gta{text-align:center;border-top:3px solid #33261a;border-bottom:3px solid #33261a;margin:10px 0 18px;font-size:27px;padding:3px}.man{font:700 50px/1.1 'Playfair Display';text-align:center;margin:8px 0 16px}.man2{font:700 37px/1.15 'Playfair Display';text-align:center;margin:0 0 12px}.yazi{height:var(--h,60px);background:repeating-linear-gradient(#33261a55 0 5px,transparent 5px 15px);margin:14px 0}
.tel{width:640px;margin:0 auto;background:#efe9df;border:16px solid #1c1f24;border-radius:52px;overflow:hidden}.tust{color:#fff;font-weight:700;font-size:32px;padding:20px 26px 16px}.tic{padding:22px 20px 34px}
.ekr{background:#fff;border:20px solid #20242a;border-radius:26px;overflow:hidden}.ekr.tv{border-width:14px;border-radius:8px}.ekr.perde{border:0;border-radius:0;box-shadow:0 0 0 10px #fff,0 0 0 14px #888}.ekr.laptop{border-width:18px 18px 34px;border-radius:18px 18px 6px 6px}.eust{color:#fff;font-weight:700;font-size:34px;line-height:1.2;padding:18px 28px}.eic{padding:26px 28px 30px;--k:#24476b}
.kagit{background:#fff;padding:36px 42px;box-shadow:0 7px 16px #0006;--k:#24476b}.kagit.krem{background:#fbf5e6;font-family:Bitter}.kagit.kitap{font-family:Merriweather;font-size:27px;--k:#3d6b52;border-left:18px solid #e5e0d3}.kagit.kitap .kt{font-size:27px}
.afis{padding:36px 40px 40px;border:10px solid var(--k);box-shadow:0 6px 14px #0005}.afis .bas{font:700 46px/1.1 Oswald;color:var(--k)}.afis.b{border:0;border-top:26px solid var(--k)}.afis.b .bas{font-family:'Roboto Slab';font-size:42px}.afis.c{border:3px solid var(--k);outline:10px solid #fff;border-radius:18px}.afis.c .bas{font-family:'Shantell Sans';font-size:42px}
.muze{padding:4px 0}.plk{background:linear-gradient(#e8cf8d,#c39a48);color:#33220c;font:700 30px 'Playfair Display';padding:11px 26px;width:fit-content;margin:24px auto 0;border-radius:4px;box-shadow:0 3px 6px #0008;text-align:center}
.masa .kart{box-shadow:0 6px 12px #0006;transform:rotate(var(--r))}.et{background:#c0392b;color:#fff;font-weight:700;border-radius:6px;padding:4px 14px;display:inline-block}
.imza{font-family:'Marck Script';font-size:40px;text-align:right;margin-top:14px}.sag{text-align:right}.orta{text-align:center}.bosluk{display:inline-block;border-bottom:4px solid currentColor;min-width:220px;height:38px}
.cerceve{border:16px solid #8a6134;border-image:linear-gradient(135deg,#c79a56,#7d5426,#c79a56) 1;background:#fffaf0;padding:20px;box-shadow:0 8px 14px #0007}
"""
JS = """document.querySelectorAll('.bagla').forEach(K=>{const r=K.getBoundingClientRect(),b=[...K.querySelectorAll('[data-b]')],a=[...K.querySelectorAll('[data-a]')],o=K.classList.contains('okl');
let col=getComputedStyle(K).getPropertyValue('--k')||'#b5502c',s='<defs><marker id="mk" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="'+col+'"/></marker></defs>';
b.forEach(B=>{const q=B.getBoundingClientRect();a.forEach((A,i)=>{const t=A.getBoundingClientRect(),sol=t.left<q.left;let x1=(sol?t.right:t.left)-r.left,y1=t.top+t.height/2-r.top,x2=(sol?q.left-5:q.right+5)-r.left,n=a.length,y2=q.top-r.top+q.height/2+Math.max(-q.height*.38,Math.min(q.height*.38,(y1-(q.top+q.height/2-r.top))*.45));
s+=`<path d="M${x1} ${y1}L${x2} ${y2}" stroke="${col}" stroke-width="5" fill="none" ${o?'marker-end="url(#mk)"':''}/>`})});
const v=document.createElementNS('http://www.w3.org/2000/svg','svg');v.setAttribute('class','bg');v.innerHTML=s;K.prepend(v);v.outerHTML=v.outerHTML});"""
def sayfa(h): return f"<!DOCTYPE html><meta charset=utf-8><style>{fontlar()}{CSS}</style><body>{h}<script>{JS}</script>"
