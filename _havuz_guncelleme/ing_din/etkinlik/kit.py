"""Maarif etkinlik kiti (İngilizce ve Din, 5-8). İçerik d7.py, d8.py, i7.py, i8.py dosyalarındadır; basan: bas.py
E(hat, birim, ad, sınıf(E1-E6), biçim, süre, amaç, lambda: [bloklar], ogr(...), no=1) bir etkinliği kaydeder.
Tablo ve kutularda "=" ile başlayan hücre cevaptır: öğrencide boş, öğretmende kırmızı basılır. Sayfalara bölmeyi bas.py yapar."""
import os, re, sys
sys.path.insert(0, "/mnt/project-files/sayfa_duzeni/kod")
sys.path[:0] = ["/mnt/project-files/ortaokul_din/havuz/_betikler/q"]
import ayet as AY
BURA = os.path.dirname(os.path.abspath(__file__)); LISTE = []; ISTEM = {}
D = type("D", (), dict(o=False, no=0, tr=True, renk="#0f8b8d"))
_say = {}


def E(hat, birim, ad, sinif, bicim, sure, amac, blok, ogr, no=1):
    LISTE.append(dict(hat=hat, birim=birim, ad=ad, sinif=sinif, bicim=bicim, sure=sure, amac=amac, blok=blok, ogr=ogr, no=no))


def ogr(uyg, yan, destek, zengin, kabul=(), dayanak="", not_="", rub=None, metin=""):
    return dict(uyg=uyg, yan=yan, destek=destek, zengin=zengin, kabul=kabul, dayanak=dayanak, not_=not_, rub=rub, metin=metin)


def c(x):
    x = str(x)
    return (f'<span class="r">{x[1:]}</span>' if D.o else "") if x.startswith("=") else x


def P(t): return f'<p class="p">{t}</p>'
def BAS(t): return f'<div class="bl">{t}</div>'


def G(etiket, kok, *ic):
    D.no += 1
    return f'<div class="g"><div class="b"><div class="n">{D.no}</div><div><div class="e">{etiket}</div><div class="s">{kok}</div></div></div>{"".join(ic)}</div>'


def T(bas, sat, gen=None, h=10, sol=(), kes=False):
    gen = gen or [1] * len(sat[0]); top = sum(gen); out = '<table class="%s"><colgroup>' % ("kes" if kes else "") + "".join(f'<col style="width:{100*g/top:.1f}%">' for g in gen) + "</colgroup>"
    if bas: out += "<tr>" + "".join(f"<th>{b}</th>" for b in bas) + "</tr>"
    for r in sat:
        bos = any(str(x).startswith("=") for x in r) or "" in r
        out += f'<tr{"" if D.o else f""" {"class=es" if bos else ""} data-h="{h}" style="height:{h}mm" """}>' + "".join(f'<td class="{"sol" if i in sol else ""}">{c(x)}</td>' for i, x in enumerate(r)) + "</tr>"
    return out + "</table>"


def Y(cevap, n=3, h=8.5): return f'<div class="y">{cevap}</div>' if D.o else f'<div class="l es" data-h="{h}" style="height:{h}mm"></div>' * n
def CIZ(cevap, h=45): return f'<div class="y">{cevap}</div>' if D.o else f'<div class="cz es" data-h="{h}" style="height:{h}mm"></div>'


def KR(kart, sut=2, mm=26, kes=False):
    """kart: [(başlık, gövde[, görsel kodu, istem])]"""
    s = f'<div class="kr{" ks" if kes else ""}" style="grid-template-columns:repeat({sut},1fr)">'
    for k in kart:
        s += '<div class="kart">' + (f"<h4>{k[0]}</h4>" if k[0] else "") + (R(k[2], mm, k[3]) if len(k) > 2 else "") + f"<div>{c(k[1])}</div></div>"
    return s + "</div>"


def R(kod, mm, istem, yer="center"):
    """Gemini sahnesi: gelene kadar yer ayrılmaz, istem listesine yazılır."""
    ISTEM[kod] = istem; f = f"{BURA}/gorsel/{kod}.jpg"
    return f'<div class="rs" style="height:{mm}mm;background:url(file://{f}) {yer}/cover"></div>' if os.path.exists(f) else ""


def SOH(bas, msj, sut=2):
    """bas: (kim, söz) sağdaki koyu balon ya da None; msj: [(kim, söz)]"""
    s = f'<div class="sh" style="grid-template-columns:repeat({sut},1fr)">'
    if bas: s += f'<div class="bal ko" style="grid-column:1/{sut+1}"><b>{bas[0]}:</b> {bas[1]}</div>'
    return s + "".join(f'<div class="bal"><b>{a}:</b> {c(m)}</div>' for a, m in msj) + "</div>"


def KON(sat):
    """Karşılıklı konuşma: [(kim, söz)]; söz "=" ile başlarsa öğrenci yazar."""
    return '<div class="kn">' + "".join(f'<div class="kk"><b>{a}</b><div class="{"bs es" if m.startswith("=") and not D.o else ""}"{" data-h=9 style=height:9mm" if m.startswith("=") and not D.o else ""}>{c(m)}</div></div>' for a, m in sat) + "</div>"


def IKI(a, b, x=1, y=1): return f'<div class="f"><div style="flex:{x}">{a}</div><div style="flex:{y}">{b}</div></div>'
def KUTU(bas, ic): return f'<div class="kt"><b>{bas}</b> {ic}</div>'
def METIN(t, bas=""): return f'<div class="mt">{f"<h4>{bas}</h4>" if bas else ""}{t}</div>'
def BELGE(bas, sat): return f'<div class="bg"><h4>{bas}</h4>' + "".join(f'<div><b>{a}</b><span>{c(b) or "&nbsp;"}</span></div>' for a, b in sat) + "</div>"
def AKIS(sat, h=15): return '<div class="ak">' + '<i>➜</i>'.join(f'<div class="{"es" if str(x).startswith("=") and not D.o else ""}" data-h="{h}" style="min-height:{h}mm">{c(x)}</div>' for x in sat) + "</div>"
def OZ(*m): return "" if D.o else f'<div class="amac"><b>{"Kendimi değerlendiriyorum:" if D.tr else "Check yourself:"}</b> ' + " &nbsp; ".join(x + " ☐" for x in m) + "</div>"
def YENI(): return '<div class="yeni"></div>'


def GRAF(ay, deg, bas, W=420, H=176, ust=None, renk=None):
    ust = ust or max(deg); ad = next(a for a in (1, 2, 5, 10, 20, 50, 100, 200, 500) if ust / a <= 6); N = -(-ust // ad) * ad; k = (H - 51) / N; tb = H - 26; g = (W - 40) / len(ay); b = min(42, g * .62)
    s = f'<svg viewBox="0 0 {W} {H}" style="width:100%"><text x="6" y="12" font-size="11.5" fill="#333">{bas}</text>'
    for v in range(0, int(N) + 1, ad):
        y = tb - v * k; s += f'<line x1="30" x2="{W-6}" y1="{y:.1f}" y2="{y:.1f}" stroke="{"#444" if not v else "#d5dede"}"/><text x="25" y="{y+4:.1f}" font-size="10.5" text-anchor="end">{v}</text>'
    for i, (a, v) in enumerate(zip(ay, deg)):
        x = 34 + i * g + (g - b) / 2; s += f'<rect x="{x:.1f}" y="{tb-v*k:.1f}" width="{b:.1f}" height="{v*k:.1f}" fill="{renk or D.renk}"/><text x="{x+b/2:.1f}" y="{tb-v*k-5:.1f}" font-size="11.5" font-weight="700" text-anchor="middle">{v}</text><text x="{x+b/2:.1f}" y="{H-9}" font-size="11" text-anchor="middle">{a}</text>'
    return s + "</svg>"


def SAAT(saatler, en=118):
    """[(saat, dakika)]: yan yana çizilmiş duvar saatleri, altında sıra harfi"""
    import math
    W = en * len(saatler); s = f'<svg viewBox="0 0 {W} 118" style="width:{min(100, 18*len(saatler))}%;margin:0 auto">'
    for i, (h, m) in enumerate(saatler):
        x = en * i + en / 2; s += f'<circle cx="{x}" cy="50" r="44" fill="#fff" stroke="{D.renk}" stroke-width="5"/>'
        for k in range(1, 13): a = k * math.pi / 6; s += f'<text x="{x+34*math.sin(a):.1f}" y="{54-34*math.cos(a):.1f}" font-size="11" font-weight="600" text-anchor="middle" fill="#333">{k}</text>'
        for a, u, k in (((h % 12 + m / 60) * math.pi / 6, 19, 4.5), (m * math.pi / 30, 28, 3)): s += f'<line x1="{x}" y1="50" x2="{x+u*math.sin(a):.1f}" y2="{50-u*math.cos(a):.1f}" stroke="#222" stroke-width="{k}" stroke-linecap="round"/>'
        s += f'<circle cx="{x}" cy="50" r="3.5" fill="#222"/><text x="{x}" y="113" font-size="13" font-weight="700" text-anchor="middle" fill="{D.renk}">{chr(65+i)}</text>'
    return s + "</svg>"


def ZAMAN(olay, W=560):
    """[(tarih, olay)]: yatay zaman çizgisi; "=" cevap, öğrencide boş kutu."""
    n = len(olay); g = W / n; H = 104; s = f'<svg viewBox="0 0 {W} {H}" style="width:100%"><line x1="6" x2="{W-6}" y1="28" y2="28" stroke="{D.renk}" stroke-width="3"/>'
    for i, (t, o) in enumerate(olay):
        x = g * i + g / 2; b = t.startswith("="); tt = (t[1:] if D.o else "……") if b else t
        s += f'<circle cx="{x:.1f}" cy="28" r="6" fill="#fff" stroke="{D.renk}" stroke-width="3"/><text x="{x:.1f}" y="15" font-size="12.5" font-weight="700" text-anchor="middle" fill="{"#b91c1c" if b and D.o else "#222"}">{tt}</text>'
        s += f'<foreignObject x="{g*i+3:.1f}" y="40" width="{g-6:.1f}" height="62"><div xmlns="http://www.w3.org/1999/xhtml" class="zk">{c(o)}</div></foreignObject>'
    return s + "</svg>"
