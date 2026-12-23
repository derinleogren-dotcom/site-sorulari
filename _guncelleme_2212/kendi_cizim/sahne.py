"""Küçük düz renk sahneler (320x200): zemin + insan, gemi, bina parçaları. S("deniz", vapur(60), ...) → svg"""
import random, zlib
K1 = "#3b2a20"
def _g(x, y, s, t): return f'<g transform="translate({x} {y}) scale({s})">{t}</g>'
def _dag(c, k, kar=False):
    o = "".join(f'<path d="M{x-75} 130L{x} {y}L{x+75} 130z" fill="{c}"/>' + (f'<path d="M{x-23} {y+23*(130-y)/75:.0f}L{x} {y}L{x+23} {y+23*(130-y)/75:.0f}l-12 -5l-11 9l-11 -9z" fill="#fff"/>' if kar else "") for x, y in k)
    return o
def _gun(c="#f8d77a", x=265, y=38): return f'<circle cx="{x}" cy="{y}" r="16" fill="{c}"/>'
def _zem(ad):
    f = lambda c, y=0, h=200: f'<rect y="{y}" width="320" height="{h}" fill="{c}"/>'
    if ad == "deniz": return f("#cfe6f2") + _gun("#fbe3a0") + '<path d="M0 118q60-30 120-8t110-10 90 12v20H0z" fill="#9cbf9a"/>' + f("#5f9dc0", 120, 80) + "".join(f'<path d="M{x} {y}q8-6 16 0t16 0" stroke="#a9cfe2" stroke-width="2.5" fill="none"/>' for x, y in ((20,150),(130,185),(230,160),(270,188),(70,180)))
    if ad == "gdeniz": return f("#22335c") + _gun("#f6efcf") + '<path d="M0 118q60-34 120-8t110-10 90 12v20H0z" fill="#152343"/>' + f("#2c4a78", 120, 80) + "".join(f'<path d="M{x} {y}q8-6 16 0t16 0" stroke="#5c7dab" stroke-width="2.5" fill="none"/>' for x, y in ((20,150),(130,185),(230,160),(270,188)))
    if ad == "rihtim": return f("#cfe6f2") + '<path d="M0 100q60-26 120-8t110-10 90 12v20H0z" fill="#9cbf9a"/>' + f("#5f9dc0", 104, 50) + f("#c9b594", 150, 50) + '<path d="M0 152h320" stroke="#9d8762" stroke-width="5"/>'
    if ad == "kar": return f("#d9e6ef") + _dag("#93a9bd", ((60,40),(170,26),(270,48)), True) + f("#f4f8fb", 126, 74)
    if ad == "dag": return f("#d5e8ee") + _gun() + _dag("#8fa98a", ((50,56),(160,36),(275,58))) + f("#a9c07c", 124, 76)
    if ad == "kir": return f("#d9ecf3") + _gun() + '<path d="M0 120q80-46 170-14t150-14v110H0z" fill="#a9c07c"/><path d="M0 152q120-26 320 0v50H0z" fill="#c7bd7d"/>'
    if ad == "gkir": return f("#26345a") + _gun("#f6efcf") + '<path d="M0 120q80-46 170-14t150-14v110H0z" fill="#3d5a4a"/><path d="M0 152q120-26 320 0v50H0z" fill="#5c5a48"/>'
    if ad == "aksam": return f("#f2c08a") + _gun("#fdf0c8", 160, 92) + '<path d="M0 128q80-56 160-20t160-22v116H0z" fill="#8c7a4d"/><path d="M0 156q120-26 320 0v50H0z" fill="#a89055"/>'
    if ad == "col": return f("#fbe8c2") + _gun("#f3b95c") + '<path d="M0 130q80-40 160-8t160-12v92H0z" fill="#e6c27c"/><path d="M0 160q120-22 320 4v40H0z" fill="#d9ad60"/>'
    if ad in ("kent", "gkent"):
        g = ad[0] == "g"; r = random.Random(4); o = f("#d6e7ef" if not g else "#2a3760") ; x = 0
        while x < 320:
            w = r.choice((38, 46, 54)); h = r.choice((50, 62, 74)); c = r.choice(("#e8d3ae", "#dfbf9a", "#efe3cc", "#cfa98a"))
            o += f'<rect x="{x}" y="{140-h}" width="{w}" height="{h}" fill="{c}"/><path d="M{x-4} {140-h}L{x+w/2} {122-h}L{x+w+4} {140-h}z" fill="#b5613f"/>' + "".join(f'<rect x="{x+9+i*18}" y="{152-h}" width="9" height="14" fill="#6d8ba0"/>' for i in range((w-8)//18)); x += w + 2
        return o + f("#d8c7a3", 138, 62)
    if ad in ("salon", "ksalon"): # ksalon: penceresinden karlı dağ görünen
        o = f("#efe0c2") + f("#b98d5e", 140, 60) + '<path d="M0 140h320" stroke="#8a633d" stroke-width="5"/>'
        for x in (30, 230): o += f'<rect x="{x}" y="24" width="60" height="70" fill="#bfdcea" stroke="#8a633d" stroke-width="5"/>' + (f'<path d="M{x+3} 91l20-36 14 18 10-12 11 30z" fill="#fff"/>' if ad[0] == "k" else "") + f'<path d="M{x+30} 24v70M{x} 58h60" stroke="#8a633d" stroke-width="3.5"/>'
        return o
    if ad == "saray": return f("#e9d9e2") + f("#a34a4a", 142, 58) + "".join(f'<path d="M{x} 24q20-14 40 0v96h-40z" fill="#c9e0ea" stroke="#c39a3f" stroke-width="4"/>' for x in (30, 140, 250)) + '<path d="M0 142h320" stroke="#c39a3f" stroke-width="6"/>'
    if ad == "atolye": return f("#d9cbb7") + f("#8f7f6c", 146, 54) + "".join(f'<rect x="{x}" y="18" width="56" height="42" fill="#f4e8bd" stroke="#76604a" stroke-width="4"/><path d="M{x+28} 18v42" stroke="#76604a" stroke-width="3"/>' for x in (22, 132, 242))
    if ad == "gece": return f("#4a3a2c") + f("#6e4f33", 140, 60) + '<rect x="215" y="24" width="60" height="70" fill="#1d2b4f" stroke="#2f2219" stroke-width="5"/><circle cx="252" cy="46" r="9" fill="#f6efcf"/>'
    raise KeyError(ad)
def S(z, *p, h=200): return f'<svg viewBox="0 0 320 {h}" preserveAspectRatio="xMidYMax slice" style="display:block;width:100%;height:100%">{_zem(z)}{"".join(p)}</svg>'
TEN = ("#f0c49c", "#e3b083", "#d79f70")
def k(x, y=188, h="fes", r="#4a5a78", s=1, t="", sol=False):
    """insan: h şapka (fes, kalpak, kasket, sarik, zeybek, ortu, silindir, migfer, kepi, anzak, yok), t elindeki (tufek, kol, el, balya, kagit, sandik, pankart, bohca)"""
    n = zlib.crc32(f"{x}{h}{r}".encode()); ten = TEN[n % 3]
    kad = h == "ortu"; as_ = h in ("migfer", "kepi", "anzak") or r in ASK
    o = (f'<path d="M-13 0L-9 -52H9L13 0z" fill="{r}"/>' if kad else f'<path d="M-8 -30h7v30h-8zM1 -30h7l1 30h-8z" fill="{r if as_ else "#4b3d33"}"/><path d="M-10 0h9v-5h-8zM1 0h10l-2-5H1z" fill="#2a211b"/><path d="M-11 -56q11-6 22 0l1 32h-24z" fill="{r}"/>')
    if as_: o += '<path d="M-12 -32h24" stroke="#5a3d22" stroke-width="3.5"/>'
    if h == "zeybek": o += '<path d="M-12 -34h24" stroke="#b03a2e" stroke-width="7"/><path d="M-9 -55L9 -36M9 -55L-9 -36" stroke="#6b4a26" stroke-width="2.6"/>'
    kol = lambda a, b, c, d: f'<path d="M{a} {b}L{c} {d}" stroke="{r}" stroke-width="7" stroke-linecap="round"/><circle cx="{c}" cy="{d}" r="3.6" fill="{ten}"/>'
    if t == "kol": o += kol(9, -52, 18, -80) + kol(-9, -52, -13, -28)
    elif t == "el": o += kol(9, -50, 23, -40) + kol(-9, -52, -13, -28)
    elif t == "tufek": o += '<path d="M15 -4L15 -86" stroke="#4a3018" stroke-width="3.6"/><path d="M15 -46v-44" stroke="#555" stroke-width="2.2"/>' + kol(9, -50, 15, -36) + kol(-9, -52, -13, -28)
    elif t == "nisan": o += '<path d="M2 -46L44 -52" stroke="#4a3018" stroke-width="4"/>' + kol(9, -50, 22, -48)
    elif t == "kagit": o += kol(9, -50, 15, -38) + kol(-9, -50, 3, -38) + '<rect x="0" y="-48" width="18" height="14" fill="#fff" stroke="#999"/>'
    elif t == "sandik": o += '<rect x="-13" y="-46" width="28" height="17" fill="#a9763f" stroke="#6b4522" stroke-width="2"/>' + kol(9, -50, 13, -32) + kol(-9, -50, -11, -32)
    elif t == "balya": o += f'<ellipse cx="2" cy="-84" rx="17" ry="9" fill="#f3ead6" stroke="#a89469" stroke-width="2"/>' + kol(9, -52, 13, -76) + kol(-9, -52, -9, -76)
    elif t == "pankart": o += '<path d="M15 -30V-104" stroke="#6b4a26" stroke-width="3"/><rect x="-7" y="-118" width="44" height="22" fill="#fffdf4" stroke="#555" stroke-width="1.6"/>' + kol(9, -50, 15, -48) + kol(-9, -52, -13, -28)
    elif t == "bohca": o += '<path d="M-22 -72L14 -46" stroke="#6b4a26" stroke-width="3"/><circle cx="-24" cy="-66" r="9" fill="#b5613f"/>' + kol(9, -50, 13, -46) + kol(-9, -52, -13, -28)
    else: o += kol(9, -52, 13, -28) + kol(-9, -52, -13, -28)
    o += f'<circle cx="0" cy="-66" r="10" fill="{ten}"/>'
    o += {"fes": '<path d="M-7.5 -72l1.5-11h12l1.5 11z" fill="#b3221f"/><path d="M1 -83l7 5v5" stroke="#222" stroke-width="1.6" fill="none"/>', "kalpak": '<path d="M-10 -70l2-14h16l2 14z" fill="#2b2523"/>', "kasket": '<path d="M-10 -71q10-13 20 0l5 2H-10z" fill="#5d5348"/>', "sarik": '<path d="M-6 -78q6-9 12 0z" fill="#b3221f"/><ellipse cx="0" cy="-74" rx="12" ry="5.5" fill="#fff" stroke="#ccc"/>',
      "zeybek": '<path d="M-8 -75l1-11h14l1 11z" fill="#b3221f"/><path d="M-11 -72q11-8 22 0v4h-22z" fill="#2f6b5c"/>', "ortu": '<path d="M-12 -56q-3-24 12-24t12 24l-5 2q3-18-7-18t-7 18z" fill="#f1e6cf" stroke="#cdb98e"/>', "silindir": '<path d="M-13 -72h26M-8 -72v-15h16v15z" fill="#222" stroke="#222" stroke-width="2.6"/>', "migfer": '<path d="M-12 -70q12-18 24 0z" fill="#6d7a5c"/>', "kepi": '<path d="M-9 -71l1-9h15l2 9 5 3H-9z" fill="#35507a"/>', "anzak": '<path d="M-17 -71q17-6 34 0-17 4-34 0zM-8 -73q8-14 16 0z" fill="#8a7040"/>', "yok": f'<path d="M-10 -67q0-12 10-12t10 12q-10-7-20 0z" fill="{K1}"/>'}[h]
    if not kad and n % 5 < 3 and h != "yok": o += f'<path d="M-5 -61q5-4 10 0" stroke="{K1}" stroke-width="2.4" fill="none"/>'
    return _g(x, y, f"{-s if sol else s} {s}", o)
HAKI, ING, FR, YES = ASK = ("#8a7a4e", "#a08c5a", "#4f6fa0", "#66764f")
def sira(n, x0, x1, y=188, h="kalpak", r=HAKI, s=1, t="tufek", sol=False): return "".join(k(x0 + (x1-x0)*i/max(1, n-1), y, h, r, s, t, sol) for i in range(n))
def halk(n, x0, x1, y=188, s=.85, t=("",), hs=("fes", "kasket", "ortu", "kalpak", "sarik"), sol=False, tuz=0):
    R = random.Random(n + tuz); C = ("#4a5a78", "#7a4a3a", "#3f6b5a", "#6b5486", "#a0632f", "#54504a", "#8a3b46"); o = ""; y0 = y
    for j, yy in ((1, y-26), (0, y)): # iki sıra
        m = n // 2 if j else n - n // 2
        for i in range(m): o += k(round(x0 + (x1-x0)*(i + (.5 if j else 0))/max(1, m-1 if not j else m), 1), yy, hs[(i*2 + j + tuz) % len(hs)], R.choice(C), s*(.93 if j else 1), t[(i + j) % len(t)], sol)
    return o
def zeybekler(n, x0, x1, y=188, s=1): return "".join(k(x0 + (x1-x0)*i/max(1, n-1), y - (i % 2)*13, ("zeybek", "kasket", "fes", "sarik")[i % 4], ("#3f5b86", "#7a4a3a", "#58704a", "#8a6a3a")[i % 4], s, ("tufek", "", "tufek", "nisan")[i % 4] if i < n-1 else "tufek", i % 3 == 1) for i in range(n))
def zirhli(x, y=140, s=1): return _g(x, y, s, '<path d="M-62 0H66L54 22H-50z" fill="#66727c"/><path d="M-50 12h106" stroke="#4a545c" stroke-width="3"/><path d="M-30 0v-12h56V0zM-14 -12v-12h26v12z" fill="#7f8b95"/><rect x="-10" y="-46" width="8" height="22" fill="#59646d"/><rect x="4" y="-44" width="8" height="20" fill="#59646d"/><path d="M-20 -12v-46M22 -12v-40" stroke="#4a545c" stroke-width="2.6"/><path d="M-34 -4L-58 -12M32 -4L58 -12" stroke="#3f484f" stroke-width="4.5"/><path d="M-6 -48q-8-12 6-16 14-6 24-2-10 4-14 10-6 8-12 8z" fill="#8d9296" opacity=".7"/>')
def vapur(x, y=140, s=1): return _g(x, y, s, '<path d="M-58 -4q58 8 116-4L48 22H-48z" fill="#2e3440"/><path d="M-52 10h102" stroke="#a83a2e" stroke-width="5"/><path d="M-32 -2v-16h58v16zM-18 -18v-10h32v10z" fill="#f3ead6"/><path d="M-26 -10h46" stroke="#54718a" stroke-width="4" stroke-dasharray="6 5"/><rect x="-6" y="-48" width="11" height="20" fill="#c2562d"/><path d="M-42 -4v-44M42 -4v-42" stroke="#5a4632" stroke-width="2.6"/><path d="M0 -50q-8-12 6-16 14-6 24-2-10 4-14 10-6 8-12 8z" fill="#8d9296" opacity=".7"/>')
def kayik(x, y=160, s=1): return _g(x, y, s, '<path d="M-34 -8H36L26 8H-26z" fill="#7a5230"/>' + "".join(k(a, 2, "anzak", ING, .45) for a in (-18, -4, 10, 22)) + '<path d="M-34 -8H36L26 8H-26z" fill="#7a5230"/>')
def fabrika(x, y=146, s=1): return _g(x, y, s, '<path d="M-60 0v-42l24-14v14l24-14v14l24-14v14h48V0z" fill="#a9583f"/>' + "".join(f'<rect x="{a}" y="-28" width="12" height="14" fill="#f0d68a"/>' for a in (-50, -28, -6, 16, 38)) + "".join(f'<path d="M{a} -42l2-52h9l2 52z" fill="#8a4431"/><path d="M{a+6} -96q-9-10 5-15 16-8 34 0-14 4-18 11-10 8-21 4z" fill="#8d9296" opacity=".75"/>' for a in (24, 44)))
def top(x, y=186, s=1): return _g(x, y, s, '<path d="M-30 0L0 -20" stroke="#5a4632" stroke-width="7"/><path d="M-10 -24L46 -40l3 8L-6 -13z" fill="#4c565e"/><circle cx="2" cy="-13" r="14" fill="none" stroke="#6b4a26" stroke-width="5"/><path d="M2 -27v28M-12 -13h28" stroke="#6b4a26" stroke-width="3"/>')
def mermi(x, y=188, n=4): return "".join(f'<path d="M{x+i*13} {y}v-20q5-12 10 0v20z" fill="#c39a3f" stroke="#7d6020" stroke-width="1.5"/>' for i in range(n))
def cami(x, y=140, s=1): return _g(x, y, s, '<path d="M-34 0v-32h68V0z" fill="#e9dcc3"/><path d="M-26 -32q0-30 26-30t26 30z" fill="#8398a5"/><path d="M0 -62v-10" stroke="#c39a3f" stroke-width="2.6"/><path d="M-8 0v-16q8-10 16 0V0z" fill="#7a5a3c"/>' + "".join(f'<path d="M{a} 0v-74h9V0zM{a-2} -52h13v4h-13z" fill="#f3ead6" stroke="#cbb98f"/><path d="M{a-1} -74l5.5-18 5.5 18z" fill="#6d8290"/>' for a in (-50, 41)))
def konak(x, y=146, s=1, c="#d9c3a0", kapi="#5a4632", kat=2):
    h = 34*kat; return _g(x, y, s, f'<rect x="-48" y="{-h}" width="96" height="{h}" fill="{c}"/><path d="M-54 {-h}L0 {-h-22}L54 {-h}z" fill="#a5553a"/>' + "".join(f'<rect x="{a}" y="{-34*q-26}" width="13" height="18" fill="#6d8ba0" stroke="#fff" stroke-width="2"/>' for q in range(kat) for a in (-40, -20, 8, 28) if not (q == 0 and a in (-20, 8))) + f'<path d="M-10 0v-24h20V0z" fill="{kapi}"/>')
def meclis(x, y=150, s=1): return _g(x, y, s, '<path d="M-82 0v-16H82V0z" fill="#8d6a56"/><rect x="-80" y="-52" width="160" height="37" fill="#b9806a"/><path d="M-88 -52L-66 -72H66L88 -52z" fill="#8f4a36"/>' + "".join(f'<path d="M{a} -22v-16q6-8 12 0v16z" fill="#5f7c90" stroke="#ecdcc6" stroke-width="2"/>' for a in (-70, -50, -30, 18, 38, 58)) + '<path d="M-12 -15v-22q12-12 24 0v22z" fill="#5a3d28" stroke="#ecdcc6" stroke-width="2"/><path d="M-18 0l4-15h28l4 15z" fill="#cdbba4"/>')
def istasyon(x, y=150, s=1): return _g(x, y, s, '<rect x="-60" y="-46" width="120" height="46" fill="#d6c4a2"/><path d="M-70 -46L-50 -66H50L70 -46z" fill="#9a4f38"/>' + "".join(f'<path d="M{a} 0v-26q8-9 16 0V0z" fill="#5d4532"/>' for a in (-44, -8, 28)) + '<circle cx="0" cy="-54" r="8" fill="#fff" stroke="#333" stroke-width="2"/><path d="M0 -54v-5M0 -54h4" stroke="#333" stroke-width="1.6"/>')
def tren(x, y=184, s=1): return _g(x, y, s, '<path d="M-120 2H70" stroke="#6b5a48" stroke-width="4"/><path d="M-40 -8v-34h26v14h50v20z" fill="#2f3b45"/><rect x="24" y="-44" width="9" height="16" fill="#2f3b45"/><path d="M28 -48q-8-10 4-14 12-6 22-1-9 3-12 9-6 7-14 6z" fill="#8d9296" opacity=".75"/>' + '<rect x="-112" y="-38" width="66" height="30" fill="#8a3b2e"/>' + "".join(f'<rect x="{a}" y="-32" width="12" height="11" fill="#f0e2b8"/>' for a in (-106, -88, -70)) + "".join(f'<circle cx="{a}" cy="-4" r="7" fill="#1f262c" stroke="#a83a2e" stroke-width="2.4"/>' for a in (-100, -60, -30, -8, 14, 32)))
def cadir(x, y=180, s=1, c="#efe6cf", hac=False): return _g(x, y, s, f'<path d="M-34 0L0 -46L34 0z" fill="{c}" stroke="#a89469" stroke-width="2"/><path d="M-9 0L0 -30L9 0z" fill="#8a774c"/>' + ('<path d="M14 -22q-9 9 3 14-14 1-14-10 2-8 11-4z" fill="#c0392b"/>' if hac else ""))
def masa_(x=160, y=188, w=120, kagit=1, s=1): return _g(x, y, s, f'<path d="M{-w/2+8} 0v-28M{w/2-8} 0v-28" stroke="#5a3a20" stroke-width="7"/><rect x="{-w/2}" y="-36" width="{w}" height="10" rx="2" fill="#7d5230"/>' + "".join(f'<path d="M{-w/2+20+i*34} -37l5-7h22l-3 7z" fill="#fffdf4" stroke="#aaa"/>' for i in range(kagit)))
def lamba(x, y=152): return _g(x, y, 1, '<circle cx="0" cy="-22" r="34" fill="#ffe59a" opacity=".32"/><path d="M-8 0h16l-3-9h-10z" fill="#c39a3f"/><path d="M-6 -9q-4-14 6-24 10 10 6 24z" fill="#fff3c4" stroke="#aaa"/><path d="M0 -12q-4-6 0-12 4 6 0 12z" fill="#f08a24"/>')
def sandiklar(x, y=188, n=3): return "".join(f'<rect x="{x+(i%2)*32+(i//2)*0}" y="{y-20*(i//2+1)}" width="30" height="19" fill="#a9763f" stroke="#6b4522" stroke-width="2"/>' for i in range(n))
def balyalar(x, y=188, n=3): return "".join(f'<rect x="{x+(i%2)*32+(i//2)*14}" y="{y-20*(i//2+1)}" width="30" height="19" rx="6" fill="#f3ead6" stroke="#a89469" stroke-width="2"/><path d="M{x+(i%2)*32+(i//2)*14+15} {y-20*(i//2+1)}v19" stroke="#a89469" stroke-width="2"/>' for i in range(n))
def palmiye(x, y=160, s=1): return _g(x, y, s, '<path d="M-3 0q4-40 0-64h6q4 26 2 64z" fill="#8a6a3a"/>' + "".join(f'<path d="M0 -64q{a} {b} {c} {d}q{-c/3} -12 {-c} {-d}z" fill="#4f8a4a"/>' for a, b, c, d in ((18,-18,36,2),(-18,-18,-36,2),(12,-28,22,-18),(-12,-28,-22,-18))))
def cam(x, y=150, s=1): return _g(x, y, s, '<path d="M-3 0h6v-12h-6z" fill="#6b4a26"/><path d="M-18 -10L0 -36L18 -10zM-14 -26L0 -50L14 -26z" fill="#3f6b4a"/>')
def sur(x, y=146, s=1): return _g(x, y, s, '<path d="M-90 0v-44h12v-8h12v8h12v-8h12v8h12v-8h12v8H6v-8h12v8h12v-8h12v8h12v-8h12v8h12v-8h12V0z" fill="#b7a78a"/><path d="M-100 0v-66h28V0zM72 0v-66h28V0z" fill="#a08f70"/><path d="M-14 0v-24q14-16 28 0V0z" fill="#5a4a36"/>')
def ates(x, y=188): return _g(x, y, 1, '<path d="M-16 0L16 -6M-16 -6L16 0" stroke="#5a3a20" stroke-width="5"/><path d="M-10 -5q-6-16 6-28 2 10 8 8 8 10 4 20z" fill="#ef8a2a"/><path d="M-4 -5q-2-9 4-15 6 7 4 15z" fill="#fbd75b"/>')
def siper(y=178, r="#8a6b40"): return f'<path d="M0 {y}q20-12 40 0t40 0 40 0 40 0 40 0 40 0 40 0 40 0v40H0z" fill="{r}"/>' + "".join(f'<ellipse cx="{a}" cy="{y-3}" rx="17" ry="7" fill="#d1bd8c" stroke="#9c8654"/>' for a in range(18, 320, 34))
def defter_(x, y=150, s=1): return _g(x, y, s, '<path d="M0 0q-30-14-62-4v-60q32-10 62 4 30-14 62-4v60q-32-10-62 4z" fill="#fffdf4" stroke="#8a6a3a" stroke-width="4"/><path d="M0 0v-60" stroke="#c9b68c" stroke-width="3"/>')
def belge_(x, y=170, s=1, yirtik=False, muhur=1, c="#f7ecd0"):
    o = f'<path d="M-42 0v-112H42V0z" fill="{c}" stroke="#a89469" stroke-width="3"/>' + "".join(f'<path d="M-30 {-98+i*12}h{60 if i%3 else 44}" stroke="#7a6d55" stroke-width="3"/>' for i in range(6)) + "".join(f'<circle cx="{-22+i*22}" cy="-14" r="8" fill="#b3221f"/>' for i in range(muhur))
    if yirtik: o = f'<g transform="rotate(-9)"><path d="M-46 0v-112H0l-7 20 9 18-10 18 9 20-8 18 7 18z" fill="{c}" stroke="#a89469" stroke-width="3"/><path d="M-38 -96h26M-38 -82h28M-38 -68h24M-38 -54h26M-38 -40h22" stroke="#7a6d55" stroke-width="3"/></g><g transform="translate(12 0) rotate(10)"><path d="M46 0v-112H0l-7 20 9 18-10 18 9 20-8 18 7 18z" fill="{c}" stroke="#a89469" stroke-width="3"/><path d="M8 -96h28M10 -82h26M8 -68h28M10 -54h24" stroke="#7a6d55" stroke-width="3"/><circle cx="28" cy="-18" r="9" fill="#b3221f"/></g>'
    return _g(x, y, s, o)
def baski(x, y=188, s=1): return _g(x, y, s, '<path d="M-40 0v-70h12V0zM28 0v-70h12V0z" fill="#39434b"/><path d="M-44 -76h88v12h-88z" fill="#4c565e"/><path d="M-4 -64h8v24h-8zM-26 -42h52v9h-52z" fill="#6d7a84"/><path d="M-34 -26h68v8h-68z" fill="#4c565e"/><path d="M-24 -30h48v5h-48z" fill="#fffdf4"/><path d="M4 -88h34" stroke="#39434b" stroke-width="5"/><circle cx="40" cy="-88" r="5" fill="#a83a2e"/>')
def kopru(x, y=170, s=1, kirik=False): return _g(x, y, s, '<path d="M-90 0v-34H90V0H72q-4-22-22-22T28 0H18Q14 -22 0 -22T-18 0H-28q-4-22-22-22T-72 0z" fill="#b7a78a" stroke="#8d7c5c" stroke-width="2"/>')
def yazi(x, y, t, b=22, c="#24211d", f="700", z=""): return f'<text x="{x}" y="{y}" font-size="{b}" font-weight="{f}" fill="{c}" text-anchor="middle" {z}>{t}</text>'
