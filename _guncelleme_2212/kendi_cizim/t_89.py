"""8. sınıf İnkılap ve 5. sınıf Sosyal: Aralık sonunda eksik kalan görsellerin çizimleri."""
import os as _os, harita as _h, motor
def _al(ad):
    g = dict(globals()); _t, _c = list(motor.TUM), dict(motor.CIZ)
    exec(compile(open(_os.path.join(_os.path.dirname(_os.path.abspath(_h.__file__)), ad), encoding="utf-8").read(), ad, "exec"), g)
    motor.TUM[:] = _t; motor.CIZ.clear(); motor.CIZ.update(_c); return g
globals().update({a: b for a, b in _al("t_88.py").items() if a not in ("q", "_al")})
SIV = "#33363d"; KAH = "#4a4038"
# ---- parçalar
def hrt(x, y, w, kutu=(25.6, 35.8, 44.6, 42.4), ek=(), kara="#e2cf9c", deniz="#9cc3d8", cer_="#6b4a26"):
    """sınırsız Anadolu haritası levhası; ek: [(lon, lat, svg)]"""
    a, b, c, d = kutu; o = w/(c-a); hh = (d-b)*o*1.27
    P = lambda lo, la: (x+(lo-a)*o, y+(d-la)*o*1.27)
    G = _kes(_kr, a, b, c, d).simplify(.05); yol = ""
    for g in getattr(G, "geoms", [G]):
        for r in [g.exterior, *g.interiors]: yol += "M" + "L".join(f"{u:.1f} {v:.1f}" for u, v in (P(*q_) for q_ in r.coords)) + "z"
    return f'<rect x="{x}" y="{y}" width="{w}" height="{hh:.1f}" fill="{deniz}"/><path d="{yol}" fill="{kara}" fill-rule="evenodd" stroke="#a08a58" stroke-width="1"/>' + "".join(_g(*[round(v, 1) for v in P(lo, la)], 1, s) for lo, la, s in ek) + f'<rect x="{x}" y="{y}" width="{w}" height="{hh:.1f}" fill="none" stroke="{cer_}" stroke-width="4"/>'
def tel_hat(k, L):
    """merkezden şehirlere kesik haber hatları (hrt ile aynı ölçüde çizilir)"""
    return k, L
def ag(x, y, w, merkez_, L, kutu=(25.6, 35.8, 44.6, 42.4), renk="#b3221a"):
    a, b, c, d = kutu; o = w/(c-a); P = lambda p_: (x+(p_[0]-a)*o, y+(d-p_[1])*o*1.27); mx, my = P(merkez_)
    return hrt(x, y, w, kutu) + "".join(f'<path d="M{mx:.1f} {my:.1f}L{P(p_)[0]:.1f} {P(p_)[1]:.1f}" stroke="{renk}" stroke-width="2.4" stroke-dasharray="6 4"/><circle cx="{P(p_)[0]:.1f}" cy="{P(p_)[1]:.1f}" r="3.6" fill="#24476b"/>' for p_ in L) + f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="6.5" fill="{renk}" stroke="#fff" stroke-width="2"/>'
SEH = [(29,41),(26.6,41.4),(29.1,40.2),(27.9,39.6),(30.5,37.9),(32.5,37.9),(33.8,41.4),(36.3,41.2),(37,39.7),(39.7,41),(41.3,39.9),(40.2,37.9),(38.3,38.4),(35.5,38.7)]
def oda(W=560, H=330, duvar="#efe0c2", zem="#b98d5e", y=214): return f'<rect width="{W}" height="{H}" fill="{duvar}"/><rect y="{y}" width="{W}" height="{H-y}" fill="{zem}"/><path d="M0 {y}H{W}" stroke="#8a633d" stroke-width="6"/>'
def pen(x, y, w=64, h=84, c="#bfdcea"): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="#8a633d" stroke-width="6"/><path d="M{x+w/2} {y}v{h}M{x} {y+h/2}h{w}" stroke="#8a633d" stroke-width="3.5"/>'
def masaB(x, y, w, h=48, c="#7d5230", ort=""): return f'<path d="M{x-w/2+14} {y}v-{h}M{x+w/2-14} {y}v-{h}" stroke="#4f331b" stroke-width="10"/><rect x="{x-w/2}" y="{y-h-8}" width="{w}" height="14" rx="3" fill="{ort or c}" stroke="#4f331b" stroke-width="1.6"/>'
def manip(x, y, s=1): return _g(x, y, s, '<rect x="-20" y="-6" width="40" height="7" rx="2" fill="#6b3f22"/><path d="M-15 -9L16 -14" stroke="#c39a3f" stroke-width="4"/><circle cx="17" cy="-17" r="5" fill="#222"/><rect x="-6" y="-12" width="6" height="8" fill="#94742c"/>')
def yaprak(x, y, w=30, h=20, a=0, c="#fffdf4"): return f'<g transform="translate({x} {y}) rotate({a})"><path d="M0 0h{w}l-4 {-h*.5}h{-w+8}z" fill="{c}" stroke="#a89469" stroke-width="1.4"/></g>'
def levhaS(x, y, w, L, b=17, c="#fffdf4", r="#24211d", k_="#5a3a20"):
    h = 12 + len(L)*(b+5); return f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{h}" rx="2" fill="{c}" stroke="{k_}" stroke-width="2.6"/>' + "".join(yazi(x, y+b+5+i*(b+5), t, b, r) for i, t in enumerate(L))
def bayrak(x, y, s=1): return _g(x, y, s, '<path d="M0 0v-70" stroke="#5a4632" stroke-width="3.4"/><rect x="1" y="-70" width="42" height="28" fill="#d3202a"/><circle cx="16" cy="-56" r="7.6" fill="#fff"/><circle cx="18" cy="-56" r="6.1" fill="#d3202a"/><path d="M26.4 -60.2l1 2.9 3.1 0-2.5 1.8 1 3-2.6-1.9-2.5 1.9 1-3-2.6-1.8 3.1 0z" fill="#fff"/>')
def meclisB(x, y, s=1): return meclis(x, y, s) + bayrak(x, y-68*s, .55*s)
def oturan(x, y, h="fes", r="#4a5a78", s=1, sol=False):
    """bağdaş kurmuş kişi"""
    kad = {"fes": '<path d="M-7.5 -45l1.5-11h12l1.5 11z" fill="#b3221f"/>', "sarik": '<path d="M-6 -51q6-9 12 0z" fill="#b3221f"/><ellipse cx="0" cy="-47" rx="12" ry="5.5" fill="#fff" stroke="#ccc"/>', "yok": f'<path d="M-10 -40q0-12 10-12t10 12q-10-7-20 0z" fill="{K1}"/>'}[h]
    return _g(x, y, f"{-s if sol else s} {s}", f'<path d="M-20 0q0-13 20-13t20 13z" fill="#4b3d33"/><path d="M-11 -8l1-20q10-7 20 0l1 20z" fill="{r}"/><path d="M-8 -24L-3 -10M8 -24L4 -10" stroke="{r}" stroke-width="6" stroke-linecap="round"/><circle cx="0" cy="-39" r="10" fill="#e9b88f"/>' + kad)
def rahle(x, y, s=1): return _g(x, y, s, '<path d="M-10 0L10 -16M10 0L-10 -16" stroke="#7d5230" stroke-width="4"/><path d="M-13 -17l13 4 13-4v-4l-13 4-13-4z" fill="#fffdf4" stroke="#999"/>')
def sirada(x, y, r, s=1): return _g(x, y, s, f'<path d="M-11 -20l1-24q10-7 20 0l1 24z" fill="{r}"/><circle cx="0" cy="-55" r="10" fill="#e9b88f"/><path d="M-7.5 -61l1.5-11h12l1.5 11z" fill="#b3221f"/><rect x="-26" y="-24" width="52" height="7" fill="#a9763f" stroke="#6b4522"/><path d="M-22 -17v17M22 -17v17" stroke="#6b4522" stroke-width="4"/><path d="M-8 -25h16v-3h-16z" fill="#fffdf4" stroke="#999"/>')
def top_mebus(n, x0, x1, y, t=("",)): return halk(n, x0, x1, y, 1.05, t, ("kalpak", "fes", "sarik", "kasket"), tuz=4)
def tuval(svg, vb="0 0 560 330"): return f'<svg viewBox="{vb}" style="display:block;width:100%">{svg}</svg>'
def resim(svg, h=0): return f'<div style="border:13px solid #a8782c;outline:3px solid #6b4a18;overflow:hidden">{tuval(svg)}</div>'
def tabloR(svg, t): return resim(svg) + lvh(t, "margin:18px auto 0;width:64%")
def agac(x, y, s=1): return _g(x, y, s, '<path d="M-6 0q4-40 0-70h12q-4 40 0 70z" fill="#6b4a26"/><g fill="#5f9450"><circle cx="-24" cy="-78" r="22"/><circle cx="22" cy="-80" r="24"/><circle cx="0" cy="-100" r="27"/><circle cx="0" cy="-72" r="20"/></g><g fill="#7fb069"><circle cx="-14" cy="-98" r="13"/><circle cx="18" cy="-92" r="11"/></g>')
def ikili(a, b, na="", nb="", h=430, z="duvar", vb="0 0 300 260"):
    f = lambda s, n: f'<div>{buyuk(s, vb, h)}' + (f'<div style="text-align:center;margin-top:12px"><b class="no">{n}</b></div>' if n else "") + '</div>'
    return masa(iki(f(a, na), f(b, nb), bos=26), z)

# ---- 812 T01 3: eski usul mahalle mektebi (I), sıralı ve kara tahtalı yeni usul okul (II)
_a = oda(300, 260, "#e6d3ae", "#a9834f", 150) + pen(28, 34, 46, 62) + '<path d="M196 150V72q26-30 52 0v78z" fill="#8a6a44" stroke="#5a3a20" stroke-width="4"/><path d="M18 170H282V252H18z" fill="#a34a4a"/><path d="M26 178H274V244H26z" fill="none" stroke="#e8c87a" stroke-width="3" stroke-dasharray="8 6"/>' + oturan(150, 176, "sarik", "#54504a", 1.45) + rahle(150, 184, 1.3) + "".join(oturan(x, y, "fes", c, .98) + rahle(x, y+8, .8) for x, y, c in ((56,206,"#4a5a78"),(244,206,"#7a4a3a"),(78,244,"#3f6b5a"),(150,246,"#8a6a3a"),(222,244,"#6b5486")))
_b = oda(300, 260, "#e9e4cf", "#b98d5e", 150) + pen(20, 34, 46, 66) + '<rect x="92" y="34" width="130" height="80" fill="#26302b" stroke="#7d5230" stroke-width="7"/>' + yazi(157, 68, "1 + 2 = 3", 21, "#f4f1e4") + '<path d="M112 84h88M112 97h60" stroke="#f4f1e4" stroke-width="2.6"/>' + hrt(238, 44, 54) + k(236, 168, "fes", SIV, 1.25, "el", True) + "".join(sirada(x, y, c, s_) for y, s_, X in ((204, .95, (50, 118, 186)), (254, 1.08, (56, 142, 228))) for x, c in zip(X, ("#4a5a78", "#7a4a3a", "#3f6b5a")))
C("ITA812_T01_03", ikili(_a, _b, "I", "II"))

# ---- 823 T11 Y2: galip devletlerin temsilcileri Anadolu haritası başında
_bl = lambda c, p_: f'<path d="{p_}" fill="{c}" opacity=".62"/>'
_mp = '<g transform="translate(150 150) skewX(-14)">' + hrt(0, 0, 330) + _bl("#c25b3d", "M22 40l44-6 6 44-40 14z") + _bl("#4c9468", "M44 84l70 4 4 30-62-6z") + _bl("#3f76b5", "M170 78l84-12 18 42-94 12z") + _bl("#8361a8", "M238 14l70 0 4 44-66 8z") + '</g>'
_z = '<rect width="560" height="330" fill="#e9d9e2"/><rect y="196" width="560" height="134" fill="#a34a4a"/>' + "".join(f'<path d="M{x} 22q32-20 64 0v112h-64z" fill="#c9e0ea" stroke="#c39a3f" stroke-width="5"/>' for x in (34, 248, 462)) + '<path d="M0 196h560" stroke="#c39a3f" stroke-width="7"/>'
C("ITA823_T11_Y2", masa(resim(_z + "".join(k(x, 226, h, c, 1.5, "el", s_) for x, h, c, s_ in ((150,"silindir",SIV,0),(232,"kepi",FR,0),(330,"silindir",KAH,1),(414,"kepi",ING,1))) + '<path d="M56 292L118 140H510L520 292z" fill="#7d5230" stroke="#4f331b" stroke-width="4"/><path d="M56 292h464v16H56z" fill="#5f3d22"/>' + _mp + '<path d="M182 150l26 30M392 148l-22 34" stroke="#222" stroke-width="4"/>' + k(38, 322, "silindir", "#54504a", 1.55, "el") + k(532, 322, "silindir", SIV, 1.55, "el", True)), "kadife"))

# ---- 824 T06 Y2: üç tepede ayrı birlikler / cephe komutanlığı
_a = '<rect width="300" height="260" fill="#d5e8ee"/><path d="M-20 150Q50 46 128 150z" fill="#8fa98a"/><path d="M160 140Q236 30 320 140z" fill="#9cb58f"/><path d="M0 146h300v114H0z" fill="#a9c07c"/><path d="M40 262Q150 116 268 262z" fill="#c2b777"/>' + zeybekler(3, 30, 82, 118, .62) + '<path d="M56 78v-34l22 6-22 7" stroke="#5a4632" stroke-width="2.4" fill="#3f6b5a"/>' + "".join(k(x, 104+(i%2)*6, "kasket", c, .62, "tufek") for i, (x, c) in enumerate(((216,"#7a4a3a"),(238,"#4a4038"),(260,"#7a4a3a")))) + '<path d="M236 62v-34l22 6-22 7" stroke="#5a4632" stroke-width="2.4" fill="#c99a35"/>' + zeybekler(3, 104, 150, 212, .85) + k(176, 206, "zeybek", "#3f5b86", 1.1, "el") + '<path d="M196 132v-34l22 6-22 7" stroke="#5a4632" stroke-width="0" fill="none"/>' + k(236, 246, "kalpak", HAKI, 1.1, "kagit", False) + '<path d="M196 150l26 14M222 150l-26 14" stroke="#b3221f" stroke-width="5"/>'
_b = oda(300, 260, "#efe0c2", "#b98d5e", 164) + levhaS(150, 12, 236, ["Batı Cephesi Komutanlığı"], 18) + hrt(76, 50, 148, (25.6,36,34,42)) + sira(4, 52, 248, 214, "kalpak", HAKI, 1.15, "") + masaB(150, 250, 230, 44) + "".join(yaprak(x, 200, 34, 18) for x in (62, 112, 162, 210))
C("ITA824_T06_Y2", ikili(_a, _b, z="ahsap"))

# ---- 825 T10 Y2: Temsil Heyeti toplantısı, masada belgeler
_z = oda() + pen(30, 36) + pen(466, 36) + hrt(196, 28, 168) + "".join(k(x, 236, h, c, 1.35) for x, h, c in ((92,"fes",KAH),(168,"kalpak","#4a5a78"),(280,"kalpak",SIV),(392,"sarik","#54504a"),(468,"fes","#3f5b52")))
_bk = lambda x, L, a, c="#fffdf4", w=142: f'<g transform="translate({x} 262) rotate({a})"><rect x="{-w/2}" y="-30" width="{w}" height="78" fill="{c}" stroke="#8a6a3a" stroke-width="2"/>' + "".join(yazi(0, -10+i*20, t, 14 if i else 16.5, "#24211d", "700" if not i else "400") for i, t in enumerate(L)) + '</g>'
C("ITA825_T10_Y2", masa(resim(_z + '<path d="M22 222H538L560 330H0z" fill="#7d5230" stroke="#4f331b" stroke-width="4"/>' + _bk(98, ["TELGRAF", "İstanbul'la haberleşme", "kesilmiştir."], -3, "#f3e7c6", 160) + _bk(280, ["ATAMA", "Ali Fuat Paşa", "komutanlığa getirildi."], 1, w=160) + _bk(462, ["GAZETE", "İrade-i Millîye", "Sivas, 1919"], 3, "#efe6d0", 150)), "duvar"))

# ---- 826 T04 Y1: 23 Nisan 1920, Meclis önü
_gk = '<rect width="560" height="330" fill="#cfe6f2"/><path d="M0 150q140-70 280-26t280-20v80H0z" fill="#b9bf8c"/><rect y="176" width="560" height="160" fill="#d8c7a3"/>'
C("ITA826_T04_Y1", masa(tabloR(_gk + meclisB(280, 200, 1.75) + '<path d="M0 40q90 34 180 6M380 46q90 28 180-6" stroke="#5a4632" stroke-width="2" fill="none"/>' + "".join(f'<path d="M{x} {y}h18v13h-18z" fill="#d3202a"/><circle cx="{x+8}" cy="{y+6.5}" r="3.2" fill="#fff"/>' for x, y in ((22,48),(62,57),(104,60),(146,56),(396,52),(438,60),(480,60),(520,54))) + sira(6, 24, 164, 262, "kalpak", HAKI, 1.15) + sira(6, 396, 536, 262, "kalpak", HAKI, 1.15) + k(240, 246, "kalpak", SIV, 1.1) + k(282, 244, "sarik", "#54504a", 1.1) + k(322, 246, "fes", KAH, 1.1) + halk(16, 14, 546, 326, 1.15, ("", "kol", ""), ("kalpak", "fes", "ortu", "sarik", "kasket")), "Ankara, 23 Nisan 1920"), "duvar"))

# ---- 826 T09 Y2: Ankara telgrafhanesi ve telgraf ağı
_z = oda() + pen(20, 40, 56, 80) + ag(170, 18, 300, (32.85,39.93), SEH) + levhaS(514, 34, 82, ["Telgraf", "ağı", "1920"], 17)
C("ITA826_T09_Y2", muze(resim(_z + k(96, 262, "fes", "#4a5a78", 1.45) + k(236, 262, "kalpak", SIV, 1.45) + k(382, 262, "fes", "#7a4a3a", 1.45) + masaB(240, 316, 420, 58) + "".join(manip(x, 250, 1.3) for x in (96, 236, 382)) + "".join(yaprak(x, 250, 38, 18) for x in (134, 278, 312)) + k(516, 320, "kalpak", HAKI, 1.6, "kagit", True))))

# ---- 826 T10 1: milletvekillerinin Ankara'da karşılanışı
_z = '<rect width="560" height="330" fill="#cfe6f2"/><path d="M0 130q120-70 260-26t300-24v80H0z" fill="#9cb58f"/><rect y="150" width="560" height="180" fill="#d8c7a3"/>'
C("ITA826_T10_01", kagit(resim(_z + istasyon(420, 212, 1.65) + '<rect x="376" y="104" width="90" height="24" fill="#fffdf4" stroke="#5a3a20" stroke-width="2.4"/>' + yazi(421, 122, "ANKARA", 18) + tren(196, 222, 1.55) + "".join(k(x, 274, h, c, 1.35, "bohca") for x, h, c in ((186,"fes",SIV),(246,"kalpak",KAH),(306,"sarik","#54504a"))) + bayrak(48, 280, 1) + bayrak(520, 282, 1) + halk(6, 24, 132, 322, 1.2, ("kol", "el"), tuz=2) + halk(8, 380, 546, 322, 1.2, ("kol", "", "el"), tuz=6, sol=True)), "acik", c="kitap"))

# ---- 827 T01 10: beş resimli kart, dördüncüsünün nedeni yanlış
_L = [(inzibat, "Kuvâ-yı İnzibatiye'yi İstanbul hükûmeti kurdu."), (hakim, "İstiklal Mahkemelerinin kararları kesindi."), (telgrafane, "Anadolu Ajansı, TBMM açılmadan önce kuruldu."), (SH("dag", at(90, 192, "#5a3a26", "tufek", "kalpak", KAH), at(220, 188, "#8a5a34", r="#58704a")), "Çerkez Ethem, İstanbul hükûmetinin kışkırtmasıyla ayaklandı."), (cete, "Pontusçu Rumlar, Karadeniz'de bir devlet kurmak istedi.")]
C("ITA827_T01_10", pano(izgara(6, [f'<div style="grid-column:span {2 if i < 3 else 3};display:grid">{rk(i+1, s_, t, 165 if i < 3 else 190, 28)}</div>' for i, (s_, t) in enumerate(_L)], bos=22), "Ayaklanmalar ve tedbirler", c="yesil"))

# ---- 827 T01 Y1: haber merkezi, bülten hazırlayanlar (kurum adı yazılmaz)
_z = oda(duvar="#dfe3d3") + ag(20, 18, 330, (32.85,39.93), SEH) + levhaS(468, 26, 150, ["Ankara", "Nisan 1920"], 20)
C("ITA827_T01_Y1", ekran(resim(_z + baski(496, 262, 1.35) + k(86, 268, "kalpak", SIV, 1.5) + k(196, 268, "fes", "#4a5a78", 1.5) + k(306, 268, "kasket", "#7a4a3a", 1.5) + masaB(200, 322, 370, 58) + manip(90, 256, 1.5) + "".join(yaprak(x, 256, 44, 20) for x in (150, 206, 258, 312)) + k(414, 322, "kasket", "#58704a", 1.5, "kagit")), "", "tv"))

# ---- 827 T04 11: kürsüdeki milletvekili ve harita
_at = '<path d="M-7 -2q-5-12 4-21 2 8 6 6 6 8 3 15z" fill="#ef6a2a"/>'
_z = oda() + hrt(120, 14, 320, ek=[(31.4,40.8,_at),(37.0,39.8,_at),(32.5,37.7,_at),(34.8,39.6,_at),(27.3,40.2,_at)]) + '<path d="M130 92h52l-2-10 26 16-26 16 2-10h-52z" fill="#24476b"/><path d="M130 118h40l-2-8 22 13-22 13 2-8h-40z" fill="#24476b"/><circle cx="276" cy="68" r="6" fill="#b3221a" stroke="#fff" stroke-width="2"/>'
_lj = f'<div class="lej" style="display:flex;gap:40px;justify-content:center;margin-top:16px;font-size:29px;background:#fffdf6;border-radius:8px;padding:10px;color:#24211d"><span style="display:flex;align-items:center;gap:10px"><svg width="34" height="34" viewBox="-14 -26 28 28">{_at}</svg>İç ayaklanma</span><span style="display:flex;align-items:center;gap:10px"><svg width="60" height="30" viewBox="0 0 60 30"><path d="M0 9h34V0l24 15-24 15v-9H0z" fill="#24476b"/></svg>İlerleyen düşman ordusu</span></div>'
C("ITA827_T04_11", ekran(resim(_z + k(280, 226, "kalpak", SIV, 1.55, "kol") + '<path d="M234 262v-64h92v64z" fill="#7d5230" stroke="#4f331b" stroke-width="4"/>' + top_mebus(18, 16, 544, 326)) + _lj, "", "perde", s="background:#fff"))

# ---- 827 T04 12: Çerkez Ethem'in hayatından üç an
_e = lambda x, y, s=1.2, t="", sol=False: k(x, y, "kalpak", KAH, s, t, sol)
_1 = SH("dag", at(80, 170, "#5a3a26", "kol", "kalpak", KAH), at(26, 194, "#a07040", r="#7a4a3a"), k(196, 192, "fes", "#7a4a3a", 1.05, "kol", True), k(236, 188, "sarik", "#4a5a78", 1.05, "kol", True), k(278, 192, "kasket", "#54504a", 1.05, "kol", True), '<path d="M178 198l60-4M226 200l58-5" stroke="#4a3018" stroke-width="4"/>')
_2 = SH("dag", _e(96, 192, 1.35, "el", True), zeybekler(2, 30, 62, 188, 1), k(196, 192, "kalpak", HAKI, 1.3, "kagit", True), sira(3, 238, 300, 190, "kalpak", HAKI, 1.02))
_3 = SH("aksam", '<path d="M232 192v-96" stroke="#fff" stroke-width="9"/><path d="M232 192v-96" stroke="#24476b" stroke-width="9" stroke-dasharray="12 12"/>', at(140, 190, "#5a3a26", "", "kalpak", KAH), at(60, 180, "#8a5a34", "", r="#58704a"), sira(3, 252, 304, 192, "migfer", "#7f8b95", 1.05, "tufek", True), '<path d="M268 96v-42" stroke="#5a4632" stroke-width="3"/><path d="M269 54h36v24h-36z" fill="#2c6fb5"/><path d="M269 66h36M280 54v24" stroke="#fff" stroke-width="4"/>')
C("ITA827_T04_12", pano(izgara(3, [rk("", s_, t, 250, 28) for s_, t in ((_1, "1920: Ayaklananlar Kuvâ-yı Seyyare'ye teslim oluyor."), (_2, "1920 sonu: Orduya katılma emrini geri çeviriyor."), (_3, "Ocak 1921: Yenilgiden sonra"))], bos=18), "Çerkez Ethem", c="mavi"))

# ---- 827 T05 Y1: karşıt iki fetva
_a = SH("saray", k(160, 186, "sarik", "#efe6cf", 1.5, "kagit"), masa_(160, 200, 190, 1), k(48, 192, "fes", SIV, 1.2, "el"), k(276, 192, "fes", KAH, 1.2, "", True))
_b = SH("salon", sira(5, 50, 270, 178, "sarik", "#54504a", 1.15, ""), masa_(160, 200, 230, 4))
_f = lambda s_, a, t: f'<div style="background:#fffdf6;padding:14px;color:#24211d"><div style="font-size:36px;font-weight:700;text-align:center;margin-bottom:10px">{a}</div>{r_(s_, 300)}<div style="margin-top:14px;border:3px solid #a89469;background:#f7ecd0;padding:12px;text-align:center;font-size:30px;line-height:1.25">{t}</div></div>'
C("ITA827_T05_Y1", ekran(iki(_f(_a, "İstanbul · Nisan 1920", "“Ankara'dakilere uymak dine aykırıdır.”"), _f(_b, "Ankara · Nisan 1920", "“Vatanı savunmak dinin gereğidir.”"), bos=20) + temsili("(temsilî sözler)"), "", "perde"))

# ---- 827 T06 12: ajans ve köyde bülten okunması
_a = oda(300, 260, "#dfe3d3", "#b98d5e", 150) + ag(18, 16, 190, (32.85,39.93), SEH[::2]) + levhaS(252, 26, 82, ["Anadolu", "Ajansı"], 17) + k(76, 208, "kalpak", SIV, 1.4) + k(170, 208, "fes", "#4a5a78", 1.4) + masaB(124, 254, 214, 48) + manip(80, 198, 1.3) + yaprak(134, 198, 40, 18) + yaprak(178, 198, 40, 18) + k(262, 254, "kasket", "#7a4a3a", 1.4, "kagit", True)
_b = '<rect width="300" height="260" fill="#d9ecf3"/><path d="M0 126q80-46 160-14t140-14v60H0z" fill="#a9c07c"/><rect y="146" width="300" height="114" fill="#d1c08a"/>' + konak(60, 164, .95, kat=1) + konak(250, 160, .8, kat=1) + '' + agac(150, 172, 1.15) + k(150, 216, "fes", SIV, 1.4, "kagit") + halk(6, 24, 104, 254, 1.15, ("",), tuz=2) + halk(6, 200, 282, 254, 1.15, ("",), tuz=5, sol=True)
C("ITA827_T06_12", muze(iki(buyuk(_a, "0 0 300 260", 410) + '<div class="plk">Ajansın haber odası, 1920</div>', buyuk(_b, "0 0 300 260", 410) + '<div class="plk">Köyde bülten okunuyor</div>', bos=26)))

# ---- 827 T09 5: iki kuvvetin vitrini, ortak levha boş
_v = lambda b_, s_, L: f'<div style="background:#eef5f8;border:10px solid #7d5230;padding:14px;color:#24211d"><div style="font-size:32px;font-weight:700;text-align:center;margin-bottom:12px">{b_}</div>{r_(s_, 220)}' + "".join(f'<div style="background:#fffdf6;border-left:9px solid #b5502c;padding:9px 12px;margin-top:12px;font-size:28px;line-height:1.2">{t}</div>' for t in L) + '</div>'
C("ITA827_T09_05", muze(iki(_v("Kuvâ-yı İnzibatiye", inzibat, ["İstanbul hükûmetine bağlı", "Halife adına savaştığını duyurdu.", "Haziran 1920'de dağıldı."]), _v("Kuvâ-yı Seyyare", suvari, ["TBMM'ye bağlı", "Ayaklanmaların bastırılmasında görev aldı.", "Düzenli orduya geçilirken varlığı sona erdi."]), bos=26) + f'<div style="width:64%;margin:24px auto 0;background:#fffdf6;border:6px dashed #b3221a;border-radius:10px;padding:12px;text-align:center;color:#24211d;font-size:31px"><b>İkisinin ortak özelliği</b><br>{soru}</div>'))

# ---- 827 T09 8: duyuruyu okuyan ayaklanmacılar silahlarını bırakıyor
_z = '<rect width="560" height="330" fill="#d6e7ef"/>' + cami(478, 178, 1) + konak(90, 190, 1.5, "#e0cba4") + '<rect y="186" width="560" height="144" fill="#d1bf95"/><path d="M206 206V70h172v136z" fill="#a9763f" stroke="#5a3a20" stroke-width="6"/><path d="M218 240V60M366 240V60" stroke="#5a3a20" stroke-width="9"/><rect x="226" y="80" width="132" height="112" fill="#fffdf4" stroke="#a89469" stroke-width="2"/>' + yazi(292, 104, "Hıyanet-i", 18) + yazi(292, 124, "Vataniye Kanunu", 16) + "".join(f'<path d="M238 {138+i*11}h{108 if i%2 else 92}" stroke="#7a6d55" stroke-width="2.6"/>' for i in range(5))
C("ITA827_T09_08", muze(resim(_z + k(238, 290, "kasket", "#7a4a3a", 1.4) + k(292, 296, "sarik", "#4a5a78", 1.4, "el", True) + k(140, 300, "fes", "#58704a", 1.45, "el") + k(440, 300, "zeybek", "#3f5b86", 1.45, "el", True) + k(60, 306, "kasket", "#54504a", 1.45, "tufek") + '<g stroke="#4a3018" stroke-width="6" stroke-linecap="round"><path d="M160 318l96-8M190 326l92-14M320 322l94-12M330 310l80 14M372 326l70-14"/></g><g stroke="#666" stroke-width="3"><path d="M206 314l50-4M236 319l46-7M366 316l48-6M370 317l40 7"/></g>' + k(520, 306, "kalpak", HAKI, 1.45, "tufek", True)), "Müze canlandırması, 1920"))

# ---- 827 T09 10: dört bilgi kartı, üçüncüsünde sıra yanlış
_L = [(telgrafane, "Anadolu Ajansı kuruldu, ardından haberleri telgrafla yurda yaydı."), (kanun, "TBMM açıldı, altı gün sonra Hıyanet-i Vataniye Kanunu kabul edildi."), (hakim, "İstiklal Mahkemeleri kuruldu, ardından Sevr Antlaşması imzalandı."), (fetvaa, "İstanbul'da fetva yayımlandı, ardından Ankara Müftüsü Rifat Efendi karşı fetva hazırladı.")]
C("ITA827_T09_10", masa(izgara(2, [rk(i+1, s_, t, 185, 30) for i, (s_, t) in enumerate(_L)], bos=26), "lacivert"))

# ---- 827 T09 11: ajans odasında birbirine ters iki yazı
_z = oda(duvar="#dfe3d3") + '<g transform="translate(34 14) rotate(-1.5)"><rect width="226" height="146" fill="#f6efdc" stroke="#8a7a58" stroke-width="2.4"/>' + yazi(113, 26, "İSTANBUL GAZETESİ", 18, "#5a4632") + '<path d="M10 34h206" stroke="#5a4632" stroke-width="2"/>' + yazi(113, 66, "MİLLÎ KUVVETLER", 23) + yazi(113, 94, "DAĞILDI", 27) + "".join(f'<path d="M14 {108+i*10}h92M120 {108+i*10}h92" stroke="#9a8f78" stroke-width="2.6"/>' for i in range(4)) + '</g><g transform="translate(300 16) rotate(1.5)"><rect width="226" height="146" fill="#fffdf4" stroke="#8a7a58" stroke-width="2.4"/>' + yazi(113, 26, "ANADOLU AJANSI BÜLTENİ", 16, "#8a2a22") + '<path d="M10 34h206" stroke="#8a2a22" stroke-width="2"/>' + yazi(113, 66, "Millî kuvvetler", 23) + yazi(113, 94, "görevinin başındadır.", 21) + "".join(f'<path d="M14 {108+i*10}h{198-i*14}" stroke="#9a8f78" stroke-width="2.6"/>' for i in range(4)) + '</g>'
C("ITA827_T09_11", masa(resim(_z + k(110, 272, "kalpak", SIV, 1.45) + k(236, 272, "fes", "#4a5a78", 1.45) + masaB(190, 324, 330, 56) + manip(112, 260, 1.4) + yaprak(162, 260, 42, 18) + yaprak(246, 260, 42, 18) + k(410, 320, "kasket", "#7a4a3a", 1.5, "kagit") + k(486, 320, "kalpak", KAH, 1.5, "el", True)) + '<div style="text-align:right;font-size:27px;color:#fff;margin-top:10px">(temsilî yazılar)</div>', "ahsap"))

# ---- 827 T09 Y4: ajansta telgrafla haber geçenler (kuruluş tarihi yazılmaz)
_z = oda(duvar="#d8cbb0", zem="#8f6a44") + pen(24, 30, 72, 96, "#23345c") + '<circle cx="66" cy="58" r="9" fill="#f6efcf"/>' + '<rect x="150" y="26" width="260" height="42" fill="#fffdf4" stroke="#5a3a20" stroke-width="4"/>' + yazi(280, 56, "ANADOLU AJANSI", 26) + '<rect x="446" y="34" width="92" height="150" fill="#7d5230" stroke="#4f331b" stroke-width="4"/>' + "".join(f'<path d="M452 {70+i*36}h80" stroke="#4f331b" stroke-width="4"/>' + "".join(f'<rect x="{455+j*13}" y="{46+i*36}" width="10" height="22" fill="{("#8a3b46","#3f6b5a","#c99a35","#4a5a78")[(i+j)%4]}"/>' for j in range(6)) for i in range(4))
C("ITA827_T09_Y4", muze(resim(_z + k(150, 266, "fes", "#4a5a78", 1.7) + k(360, 266, "kalpak", SIV, 1.7, "", True) + masaB(256, 322, 440, 60) + manip(130, 254, 1.9) + manip(384, 254, 1.9) + _g(256, 254, 1.5, '<circle cx="0" cy="-22" r="34" fill="#ffe59a" opacity=".4"/><path d="M-8 0h16l-3-9h-10z" fill="#c39a3f"/><path d="M-6 -9q-4-14 6-24 10 10 6 24z" fill="#fff3c4" stroke="#aaa"/>') + '<path d="M168 254q30-10 58 0" stroke="#fffdf4" stroke-width="7" fill="none"/><path d="M290 254q30-10 58 0" stroke="#fffdf4" stroke-width="7" fill="none"/>' + k(516, 324, "kalpak", HAKI, 1.55, "kagit", True))))

# ---- 828 T03 Y2: Sevr haberi köy kahvesinde
_z = oda(duvar="#e3cda0", zem="#9a7445") + pen(26, 36, 70, 86) + '<path d="M448 214V84h84v130z" fill="#c9b594" stroke="#8a6a3a" stroke-width="4"/><path d="M462 214v-70q28-28 56 0v70z" fill="#5a3a20"/><path d="M478 206q-6-22 12-36 4 14 12 12 8 14 0 24z" fill="#ef8a2a"/><path d="M440 78h100v10H440z" fill="#7d5230"/><path d="M456 78v-14h12v14zM484 78v-20h14v20zM512 78v-12h12v12z" fill="#c39a3f"/>'
_cy = lambda x, y: _g(x, y, 1.3, '<path d="M-5 0l-1-10h12l-1 10z" fill="#b5421f" stroke="#fff" stroke-width="1.4"/><path d="M-8 1h16" stroke="#ddd" stroke-width="2"/>')
C("ITA828_T03_Y2", kagit(resim(_z + k(276, 236, "fes", SIV, 1.6) + _g(300, 172, 1, '<path d="M-54 0l6-50h84l6 50z" fill="#fffdf4" stroke="#888" stroke-width="2"/>' + yazi(-3, -27, "SEVR İMZALANDI", 10) + '<path d="M-42 -18h70M-44 -11h74" stroke="#9a8f78" stroke-width="2.4"/>') + k(140, 246, "sarik", "#4a5a78", 1.4, "el") + k(196, 236, "kasket", "#7a4a3a", 1.35, "kol") + k(392, 246, "kalpak", "#58704a", 1.4, "kol", True) + k(60, 300, "fes", "#6b4a3a", 1.45, "el") + k(500, 304, "kasket", "#54504a", 1.45, "el", True) + masaB(160, 322, 130, 46) + masaB(370, 322, 130, 46) + _cy(136, 268) + _cy(180, 268) + _cy(350, 268) + _cy(394, 268)), "acik", c="kitap"))

# ---- 828 T04 9: iki cümlelik temsilî bülten
C("ITA828_T04_09", muze('<div style="background:#f7ecd0;border:3px solid #a89469;padding:34px 46px;color:#2b2418;font-family:\'Courier Prime\'">' + '<div style="display:flex;align-items:center;gap:20px;border-bottom:4px double #6b4a26;padding-bottom:14px;margin-bottom:24px">' + ikon("n-envelope", 76, "sp") + '<div style="flex:1;text-align:center"><b style="font-size:42px">ANADOLU AJANSI</b><br><span style="font-size:30px">Ankara, Ağustos 1920</span></div>' + ikon("newspaper", 76, "sp") + '</div><p style="font-size:35px;line-height:1.42;margin:0 0 20px">“İstanbul hükûmetinin imzaladığı antlaşmada Türk milletinin onayı yoktur.</p><p style="font-size:35px;line-height:1.42;margin:0">Büyük Millet Meclisi bu antlaşmayı tanımamaktadır.”</p>' + temsili("(temsilî bülten)") + '</div>', "Ajans bülteni"))

# ---- 832 O05 1: zafer haberi Meclis önünde
_km = "".join(f'<circle cx="{(i*71)%560}" cy="{(i*43)%150+6}" r="3.4" fill="#fff"/>' for i in range(34))
_z = '<rect width="560" height="330" fill="#cbd9e4"/><path d="M0 140q140-60 280-20t280-24v70H0z" fill="#eef3f7"/><rect y="160" width="560" height="170" fill="#e6e6e2"/>' + meclisB(150, 216, 1.75) + '<path d="M12 90L48 55H252L288 90l-20-4H34z" fill="#fff" opacity="0"/>'
C("ITA832_O05_01", masa(tabloR(_z + _km + at(438, 236, "#5a3a26", "kagit", "kalpak", HAKI) + "".join(bayrak(x, y, s_) for x, y, s_ in ((44,282,1),(206,270,.95),(330,284,1),(500,288,1.05))) + halk(12, 20, 380, 280, 1.15, ("kol", "", "kol"), tuz=3) + halk(16, 14, 546, 328, 1.25, ("kol", "el", "kol"), tuz=8), "1921 başı"), "yesilz"))

# ---- 832 T03 3: geri çekilme sonrası Meclis oturumu
_z = oda(duvar="#e6d6b4") + pen(20, 28, 60, 84) + pen(480, 28, 60, 84) + hrt(200, 14, 160, (28.5,38.4,33.6,41.2), ek=[(30.52,39.78,'<circle r="4.5" fill="#24476b"/>'),(32.85,39.93,'<circle r="5" fill="#b3221a"/>'),(31.0,39.55,'<path d="M0 0h26l-1-6 14 9-14 9 1-6H0z" fill="#b3221a"/>')])
C("ITA832_T03_03", masa(tabloR(_z + k(280, 232, "kalpak", SIV, 1.5) + '<path d="M226 270v-62h108v62z" fill="#7d5230" stroke="#4f331b" stroke-width="4"/>' + k(120, 262, "fes", KAH, 1.45, "kol") + k(176, 256, "sarik", "#54504a", 1.35, "el") + k(440, 262, "kalpak", "#4a5a78", 1.45, "kol", True) + k(388, 256, "fes", "#7a4a3a", 1.35, "el", True) + halk(9, 14, 210, 328, 1.2, ("", "kol", ""), ("kalpak", "fes", "sarik", "kasket"), tuz=7) + halk(9, 350, 546, 328, 1.2, ("kol", "", ""), ("kalpak", "fes", "sarik", "kasket"), tuz=9, sol=True), "Meclis oturumu, 1921 yazı"), "kadife"))

# ---- 833 O01 3: masada dört araç
_ktp = lambda r, y1, y2, ic: f'<path d="M14 176V22q0-10 10-10h122v154z" fill="{r}" stroke="#0004" stroke-width="3"/><path d="M14 176q0-12 12-12h120" stroke="#f3ead6" stroke-width="9" fill="none"/>' + yazi(83, 50, y1, 18.5, "#fff3cf") + yazi(83, 74, y2, 18.5, "#fff3cf") + ic
_kr4 = [("I", _ktp("#7a2a26", "TÜRK TARİHİ", "ATLASI", hrt(44, 90, 84))), ("II", _ktp("#2f6b5c", "TÜRKÇE", "OKUMA", '<path d="M86 146q-18-9-38-3v-38q20-6 38 3 18-9 38-3v38q-20-6-38 3z" fill="#fffdf4" stroke="#c39a3f" stroke-width="2"/><path d="M86 108v38M54 114q12-2 24 2M54 124q12-2 24 2M94 116q12-4 24-2M94 126q12-4 24-2" stroke="#8a8378" stroke-width="2.4" fill="none"/>')), ("III", hrt(4, 34, 152, (25.6,35.8,42,42.4)) + '<path d="M0 28h160v8H0zM0 124h160v8H0z" fill="#7d5230"/>' + yazi(80, 160, "ANADOLU", 21)), ("IV", '<path d="M40 176h52l5-44q0-14-14-16v-14H49v14q-14 2-14 16z" fill="#33507a" stroke="#1d3150" stroke-width="3"/><rect x="45" y="94" width="42" height="11" fill="#c39a3f"/><path d="M76 98Q96 40 142 14q-4 46-56 86" fill="#f3ead6" stroke="#a89469" stroke-width="2.4"/><path d="M74 104L130 28" stroke="#a89469" stroke-width="2.4"/><rect x="100" y="166" width="56" height="10" fill="#fffdf4" stroke="#999"/>')]
C("ITA833_O01_03", masa(izgara(4, [f'<div style="text-align:center"><svg viewBox="0 0 160 184" style="width:100%;filter:drop-shadow(0 8px 7px #0006)">{s_}</svg><b class="no" style="margin-top:14px">{n}</b></div>' for n, s_ in _kr4], bos=30), "ahsap", s="padding:26px 6px"))

# ---- 833 T04 5: kongre salonu, takvim, harita ve haberci
_z = oda() + pen(20, 30, 58, 86) + levhaS(280, 14, 200, ["Eğitim Kongresi"], 21) + hrt(178, 54, 204, (25.6,35.8,42,42.4)) + '<rect x="410" y="26" width="84" height="98" fill="#fffdf4" stroke="#999" stroke-width="2"/><rect x="410" y="26" width="84" height="26" fill="#b3221f"/>' + yazi(452, 46, "TEMMUZ", 17, "#fff") + yazi(452, 82, "1921", 27) + "".join(f'<path d="M418 {96+i*9}h68" stroke="#999" stroke-width="2.4" stroke-dasharray="6 6"/>' for i in range(3))
C("ITA833_T04_05", kagit(resim(_z + k(280, 238, "kalpak", SIV, 1.5, "el") + '<path d="M238 272v-60h84v60z" fill="#7d5230" stroke="#4f331b" stroke-width="4"/>' + halk(16, 16, 420, 328, 1.2, ("", "kagit", ""), ("fes", "kalpak", "ortu", "yok"), tuz=5) + '<path d="M478 214v-86h70v86z" fill="#8a633d" stroke="#5a3a20" stroke-width="4"/>' + k(488, 306, "kalpak", HAKI, 1.7, "kagit", True) + '<path d="M508 262l28 18" stroke="#6b4a26" stroke-width="5"/><rect x="516" y="262" width="26" height="20" rx="3" fill="#8a6a3a" stroke="#4f331b"/>'), "duvar"))

# ---- 834 O02 1: komisyon deposunun dört bölümü
_kat = lambda x, y, c: f'<path d="M{x} {y}h34v-10h-34z" fill="{c}" stroke="#0003"/>'
_gy = SH("atolye", '<path d="M20 196v-116h150v116M20 118h150M20 156h150" stroke="#6b4a2c" stroke-width="7" fill="none"/>', "".join(_kat(28+i*46, y-j*11, ("#efe6cf","#c9d6dd","#b9a47a")[(i+j)%3]) for y in (114, 152, 192) for i in range(3) for j in range(2)), "".join(f'<path d="M{x} 190q2-14 14-12l4 6 16 2q8 4 4 10h-36z" fill="#8a5a34" stroke="#4f331b" stroke-width="2"/>' for x in (190, 236)), "".join(f'<path d="M{x} 92h13v26l16 9q3 9-7 9l-22-9z" fill="#efe6cf" stroke="#a89469" stroke-width="2"/>' for x in (190, 226, 262)), '<path d="M186 90h108" stroke="#6b4a2c" stroke-width="4"/>')
_yy = SH("atolye", "".join(cuval(x, y, 1.1) for x, y in ((40,160),(76,160),(24,196),(60,196),(96,196))), "".join(f'<path d="M{x} 196q-14-30 4-52h24q18 22 4 52z" fill="#b5613f" stroke="#7a3a20" stroke-width="2"/><path d="M{x+2} 144h28" stroke="#7a3a20" stroke-width="5"/>' for x in (150, 206)), k(284, 196, "kalpak", HAKI, 1.2, "", True))
_ts = SH("kir", okuz(236, 190, "#8a5a34", 1.1), araba(104, 194, 1.25), "".join(cuval(66+i*34, 170, .8) for i in range(3)))
_sl = SH("atolye", '<path d="M20 196h130M20 122h130" stroke="#6b4a2c" stroke-width="7"/>', "".join(f'<path d="M{34+i*22} 194V92" stroke="#4a3018" stroke-width="5"/><path d="M{34+i*22} 126V84" stroke="#555" stroke-width="3"/>' for i in range(6)), sandiklar(176, 196, 4), mermi(250, 196, 5))
C("ITA834_O02_01", muze(izgara(2, [cer(s_, t, h=235, f=31) for s_, t in ((_gy, "GİYİM"), (_yy, "YİYECEK"), (_ts, "TAŞIMA"), (_sl, "SİLAH"))], bos=30), "Komisyon deposu"))

# ---- 834 O04 3: karargâh, boş sandık, raporlar, harita
_z = oda(duvar="#e3d3b0") + pen(24, 32, 58, 84) + hrt(156, 16, 262, (26,37.2,35,41.8), ek=[(32.85,39.93,'<circle r="6" fill="#b3221a" stroke="#fff" stroke-width="2"/>' + yazi(24, -8, "Ankara", 15)),(28.6,39.2,'<path d="M0 0h62l-3-9 24 14-24 14 3-9H0z" fill="#24476b"/>')])
_sn = _g(478, 312, 1.35, '<path d="M-44 0v-34H44V0z" fill="#8a5a30" stroke="#4f331b" stroke-width="3"/><path d="M-44 -34l-8-34H36l8 34z" fill="#a9763f" stroke="#4f331b" stroke-width="3"/><path d="M-37 -33h74l-5 7h-64z" fill="#2c1d10"/>') + yazi(478, 304, "HAZİNE", 17, "#fff3cf")
C("ITA834_O04_03", ekran(resim(_z + k(120, 258, "kalpak", HAKI, 1.45) + k(228, 254, "kalpak", SIV, 1.5) + k(336, 258, "kalpak", HAKI, 1.45, "", True) + '<path d="M50 262H400L414 326H36z" fill="#7d5230" stroke="#4f331b" stroke-width="4"/>' + "".join(f'<g transform="translate({x} 294) rotate({a})"><rect x="-54" y="-24" width="108" height="46" fill="#fffdf4" stroke="#a89469" stroke-width="2"/>{yazi(0, -5, "RAPOR", 14)}{yazi(0, 14, t, 16)}</g>' for x, a, t in ((102,-3,"Cephane eksik"),(224,1,"Çarık eksik"),(346,3,"Erzak eksik"))) + _sn), "Ankara · Ağustos 1921", "perde"))

# ---- 834 T06 7: takvim için dört karışık resim
_tk = SH("kent", masa_(66, 192, 100, 2), k(56, 172, "kalpak", HAKI, 1.05), masa_(66, 192, 100, 2), k(140, 194, "ortu", "#8a3b46", 1.15, "balya"), k(188, 194, "sarik", "#4a5a78", 1.15, "sandik"), k(236, 194, "ortu", "#3f6b5a", 1.15, "sandik"), k(284, 194, "kasket", "#7a4a3a", 1.15, "balya"), '<rect x="6" y="58" width="100" height="28" fill="#fffdf4" stroke="#5a3a20" stroke-width="3"/>' + yazi(56, 79, "Komisyon", 20))
_bt = SH("aksam", siper(190), top(60, 176, 1.15), top(140, 178, 1.15), "".join(f'<path d="M{x} {y}l5-11 5 9 10-5-4 10 10 5-11 3 1 11-9-7-9 7 1-11-11-4z" fill="#f6b23c"/>' for x, y in ((100,120),(184,122),(262,96),(292,116))), sira(3, 226, 300, 186, "kalpak", HAKI, 1.05, "nisan"))
_in = SH("kar", siper(186, "#e9eff3"), sira(5, 40, 270, 184, "kalpak", HAKI, 1.05, "nisan"), "".join(f'<circle cx="{(i*53)%320}" cy="{(i*37)%140+8}" r="3" fill="#fff"/>' for i in range(24)))
_tm = SH("dag", '<rect y="122" width="320" height="78" fill="#d8c7a3"/>', meclisB(160, 164, 1.05), halk(10, 14, 306, 200, .8, ("kol", ""), ("kalpak", "fes", "sarik", "ortu")))
C("ITA834_T06_07", masa(izgara(2, [f'<div style="transform:rotate({a}deg)">{rk(n, s_, t, 205, 30)}</div>' for n, s_, t, a in (("I", _tk, "Tekâlif-i Millîye Emirleri uygulanıyor.", -1.2), ("II", _tm, "TBMM açılıyor.", 1), ("III", _bt, "Büyük Taarruz başlıyor.", .8), ("IV", _in, "I. İnönü Savaşı yapılıyor.", -.8))], bos=30), "ahsap"))

# ---- 835 T01 7: a-d resimleri
_sk = SH("kir", '<path d="M196 200q-30-30 4-46t-20-44h26q34 24 0 46t24 44z" fill="#6fa9c4"/>', siper(192).replace("v40H0z", "v40H0z"), sira(4, 30, 128, 188, "kalpak", HAKI, 1, "nisan"), sira(3, 250, 304, 172, "migfer", "#7f8b95", .9, "tufek", True))
_iz = SH("rihtim", _g(228, 184, 1.45, '<path d="M-20 0v-14h40V0zM-14 -14v-26h28v26zM-10 -40v-30H10v30z" fill="#e9dcc3" stroke="#b9a47a" stroke-width="1.6"/><path d="M-12 -70q12-26 24 0z" fill="#8398a5"/><circle cx="0" cy="-56" r="7" fill="#fff" stroke="#333" stroke-width="1.8"/><path d="M0 -56v-4M0 -56h3.5" stroke="#333" stroke-width="1.4"/><path d="M-6 -14v-12q6-8 12 0v12z" fill="#7a5a3c"/>'), at(70, 192, "#5a3a26", "kol", "kalpak", HAKI), at(142, 194, "#8a5a34", "tufek", "kalpak", HAKI), bayrak(292, 194, 1.1), k(270, 196, "ortu", "#8a3b46", .9, "kol", True))
_bt2 = SH("aksam", '<path d="M0 200V126L60 112l80 40 180 28v20z" fill="#7d6a44"/>', k(58, 122, "kalpak", HAKI, .9, "el"), k(92, 134, "kalpak", HAKI, .85, "kagit"), top(190, 178, 1), top(256, 190, 1), "".join(f'<path d="M{x} {y}l5-11 5 9 10-5-4 10 10 5-11 3 1 11-9-7-9 7 1-11-11-4z" fill="#f6b23c"/>' for x, y in ((232,126),(290,136),(262,92))))
C("ITA835_T01_07", kagit(izgara(2, [rk(n, s_, t, 210, 30) for n, s_, t in (("a", _sk, "Sakarya Meydan Savaşı'nın başlaması"), ("b", _bt2, "Büyük Taarruz'un başlaması"), ("c", _iz, "İzmir'in kurtuluşu"), ("d", _tm, "TBMM'nin açılışı"))], bos=24), "acik"))

# ---- 835 T05 11: 1922 baharı, iki milletvekili
_bn = lambda x, y, w, L, uc: f'<path d="M{x} {y}h{w}v{len(L)*22+16}h{-w}z" fill="#fffdf4" stroke="#5a4632" stroke-width="2.6"/><path d="M{uc} {y+len(L)*22+15}l8 20 12-20z" fill="#fffdf4" stroke="#5a4632" stroke-width="2.6"/><path d="M{uc+1} {y+len(L)*22+14}h18" stroke="#fffdf4" stroke-width="4"/>' + "".join(yazi(x+w/2, y+25+i*22, t, 18) for i, t in enumerate(L))
_z = oda(duvar="#e6d6b4") + '<path d="M242 214V96h76v118z" fill="#8a3b2e" stroke="#5a3a20" stroke-width="4"/>' + yazi(280, 124, "TBMM", 21, "#fff3cf") + yazi(280, 148, "1922", 19, "#fff3cf")
C("ITA835_T05_11", masa(resim(_z + _bn(16, 14, 226, ["Ordu tam hazır olmadan", "taarruz edilmemeli."], 150) + _bn(318, 14, 226, ["Taarruz geciktikçe", "düşman güçleniyor."], 390) + k(172, 262, "kalpak", SIV, 1.9, "el") + k(388, 262, "fes", KAH, 1.9, "el", True) + halk(16, 14, 546, 330, 1.12, ("",), ("kalpak", "fes", "sarik", "kasket"), tuz=3)), "yesilz"))

# ---- SB.5.1.3 T06 1: okul bahçesinde yardım kampanyası
def cck(x, y, r, s=1, t="", sol=False, kiz=False, sac="#3b2a20"):
    o = k(x, y, "yok", r, s, t, sol)
    return o + (_g(x, y, f"{-s if sol else s} {s}", f'<path d="M-10 -68q-9 6-7 22 5 2 7-4z" fill="{sac}"/>') if kiz else "")
_z = '<rect width="560" height="330" fill="#cfe6f2"/><rect x="170" y="24" width="390" height="166" fill="#f0dcae" stroke="#b99a5a" stroke-width="3"/><path d="M160 26h410v-14H160z" fill="#b5502c"/>' + "".join(f'<rect x="{x}" y="50" width="42" height="50" fill="#8fbcd2" stroke="#fff" stroke-width="4"/>' for x in (196, 262, 432, 498)) + '<path d="M334 190v-90h64v90z" fill="#7a5230" stroke="#fff" stroke-width="4"/><path d="M0 190h560v140H0z" fill="#c9c2ae"/>' + agac(72, 200, 1.35) + '<rect x="292" y="24" width="150" height="24" fill="#fffdf4" stroke="#b5502c" stroke-width="2.6"/>' + yazi(367, 42, "Yardım Kampanyası", 16)
_kt = lambda x, y, n=4: "".join(f'<rect x="{x-i%2*2}" y="{y-(i+1)*8}" width="32" height="8" rx="1.5" fill="{("#b3422f","#3f76b5","#d9a441","#4c9468")[i%4]}" stroke="#0003"/>' for i in range(n))
_ad = lambda x, y, t: f'<rect x="{x-len(t)*5.6-7}" y="{y}" width="{len(t)*11.2+14}" height="25" rx="6" fill="#fffdf4" stroke="#24476b" stroke-width="2.2"/>' + yazi(x, y+18.5, t, 18, "#24476b")
C("SB.5.1.3_T06_01", kagit(resim(_z + k(420, 272, "yok", "#3f6b5a", 1.6, "el", True) + masaB(320, 306, 270, 60, "#a9763f") + _kt(236, 238, 5) + _kt(282, 238, 3) + _kt(330, 238, 4) + cck(72, 300, "#c25b3d", 1.4, "", kiz=False) + '<g transform="translate(54 258)">' + _kt(8, 0, 3) + '</g>' + cck(156, 312, "#8361a8", 1.4, "", kiz=True) + '<g transform="translate(142 270)">' + _kt(6, 0, 2) + '</g>' + cck(506, 306, "#3f76b5", 1.4, "", True) + '<g transform="translate(478 262)">' + _kt(4, 0, 3) + '</g><rect x="250" y="264" width="100" height="36" fill="#fffdf4" stroke="#b5502c" stroke-width="2"/>' + yazi(300, 288, "KİTAP", 21, "#b5502c") + _ad(426, 122, "Öğretmen") + _ad(72, 166, "Emre") + _ad(166, 178, "Zeynep") + _ad(506, 172, "Kerem")), "duvar"))
