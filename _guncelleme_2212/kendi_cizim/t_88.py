"""8. sınıf İnkılap: sayısı ya da içeriği soruyla tutması gereken altı çizim."""
import os as _os, harita as _h
def _al(ad):  # başka tariflerin sahnelerini ve bölgelerini al, çizimlerini alma
    g = dict(globals()); _t, _c = list(motor.TUM), dict(motor.CIZ)
    exec(compile(open(_os.path.join(_os.path.dirname(_os.path.abspath(_h.__file__)), ad), encoding="utf-8").read(), ad, "exec"), g)
    motor.TUM[:] = _t; motor.CIZ.clear(); motor.CIZ.update(_c); return g
import motor
_g5, _g7 = _al("t_85.py"), _al("t_87.py")
globals().update({a: b for a, b in _g7.items() if a not in ("q", "_al", "_g5", "_g7")}); SEV, AN = _g5["SEV"], _g5["AN"]

def okuz(x, y, c="#8a5a34", s=1, sol=False, isaret=False):
    return _g(x, y, f"{-s if sol else s} {s}", f'<path d="M-30 0v-24M-20 0v-22M14 0v-22M24 0v-24" stroke="{c}" stroke-width="7"/><path d="M-38 -24q-2-24 14-25h42q14 0 16 8l12 0q8 4 6 14l-10 4-10-6q-2 12-12 12h-42q-14 0-16-7z" fill="{c}"/><path d="M-38 -44q-8 8-6 28" stroke="{c}" stroke-width="3" fill="none"/><path d="M34 -42q-6-12 4-17M42 -42q8-6 6-17" stroke="#efe3c8" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="42" cy="-34" r="2" fill="#222"/>' + ('<path d="M20 -40l-4 16" stroke="#c0392b" stroke-width="2"/><rect x="8" y="-26" width="15" height="12" rx="2" fill="#fffdf4" stroke="#c0392b" stroke-width="2.4"/>' if isaret else ""))
def cuval(x, y, s=1, isaret=False):
    return _g(x, y, s, '<path d="M-14 0q-6-20 6-31l-5-8h26l-5 8q12 11 6 31z" fill="#d9bd8a" stroke="#8a6a3a" stroke-width="2"/><path d="M-8 -31h16" stroke="#8a6a3a" stroke-width="2.6"/>' + ('<path d="M-7 -22L7 -7M7 -22L-7 -7" stroke="#b3221a" stroke-width="4"/>' if isaret else ""))
def araba(x, y, s=1, c="#8a5a34"):
    return _g(x, y, s, f'<path d="M-52 -18H52v-13H-52z" fill="{c}" stroke="#5a3a20" stroke-width="2"/><path d="M52 -22h40" stroke="#5a3a20" stroke-width="5"/>' + "".join(f'<circle cx="{a}" cy="-10" r="13" fill="#b98a55" stroke="#4a3018" stroke-width="4"/><circle cx="{a}" cy="-10" r="3" fill="#4a3018"/>' for a in (-30, 30)))
def buyuk(svg, vb, h): return f'<div style="height:{h}px;border:13px solid #a8782c;outline:3px solid #6b4a18;overflow:hidden"><svg viewBox="{vb}" preserveAspectRatio="xMidYMax slice" style="display:block;width:100%;height:100%">{svg}</svg></div>'
def tabela(x, y, t, w=96): return f'<rect x="{x-w/2}" y="{y}" width="{w}" height="26" fill="#fffdf4" stroke="#5a3a20" stroke-width="2.6"/>' + yazi(x, y+19, t, 17)

# 834 O02 8: 10 çuval (4'ü işaretli ve ordu arabasında, 6'sı köylünün kağnısında), kumaşın çoğu dükkânda
_z = '<rect width="560" height="330" fill="#e9d6ae"/><rect width="560" height="92" fill="#cfe3ec"/><path d="M0 92q120-40 260-14t300-6v30H0z" fill="#b9bf8c"/><path d="M0 96h560v60H0z" fill="#cbb48a"/>' + "".join(f'<path d="M{x} {y}h36" stroke="#a8906a" stroke-width="2"/>' for x, y in ((20,112),(90,128),(170,110),(238,136),(300,116),(352,132)))
_dk = '<rect x="410" y="52" width="150" height="112" fill="#d9b98a" stroke="#7d5a34" stroke-width="3"/><path d="M400 52h170l-12-26H414z" fill="#a9583f"/><rect x="424" y="72" width="122" height="78" fill="#5a3a20"/>' + "".join(f'<rect x="{430+i*19}" y="{78+j*24}" width="15" height="19" rx="3" fill="{("#b3422f","#3f76b5","#d9a441","#4c9468","#7a4a8a","#e8e0cc")[(i+j*2)%6]}"/>' for i in range(6) for j in range(3))
_k1 = okuz(196, 246, "#9a6234", .95) + araba(80, 252, 1.05) + "".join(cuval(38+i*28, 232, .78) for i in range(3)) + "".join(cuval(38+i*28, 206, .78) for i in range(3)) + k(128, 318, "sarik", "#3f5b86", 1.05)
_k2 = at(484, 316, "#6b4426", "", "yok", "#0000").split("<g transform")[0] if 0 else ""
_k2 = araba(330, 312, 1.1) + "".join(cuval(290+i*27, 290, .84, True) for i in range(4)) + okuz(448, 312, "#5f463a", .95) + k(238, 316, "kalpak", HAKI, 1.1, "el") + k(196, 318, "fes", "#33363d", 1.08, "kagit")
_k3 = k(338, 206, "ortu", "#8a3b46", .95, "el") + '<path d="M366 158v18l10 5v-8l-3-4v-11z" fill="#fffdf4" stroke="#8a6a3a" stroke-width="1.6"/>' + k(392, 208, "kalpak", HAKI, .95, "", True) + k(516, 222, "fes", "#4a4038", 1.05, "", True) + '<rect x="474" y="176" width="34" height="9" fill="#b3422f"/><rect x="474" y="167" width="34" height="9" fill="#3f76b5"/>' + k(462, 222, "kalpak", HAKI, 1.0, "el")
C("ITA834_O02_08", masa(buyuk(_z + _dk + tabela(300, 100, "%40 orduya", 116) + _k1 + _k3 + _k2, "0 0 560 330", 520), "duvar"))

# 834 T09 11: on öküz: sekizi çiftçinin ağılında, işaretli ikisi askerlerle yolda
_z = '<rect width="600" height="340" fill="#b9c98a"/><rect width="600" height="80" fill="#cfe3ec"/><path d="M0 84q160-46 330-14t270-8v26H0z" fill="#94ad70"/><path d="M396 340L470 90h70l60 60v190z" fill="#e2cb98"/>'
_ag = "".join(f'<path d="M{x} 96v-26" stroke="#7d5230" stroke-width="6"/>' for x in range(14, 390, 46)) + '<path d="M10 78H384M10 90H384" stroke="#8f6238" stroke-width="5"/>'
_ag2 = "".join(f'<path d="M{x} 334v-34" stroke="#6b4426" stroke-width="7"/>' for x in range(14, 390, 46)) + '<path d="M8 308H388M8 322H388" stroke="#8f6238" stroke-width="6"/><path d="M386 74V334" stroke="#6b4426" stroke-width="7" stroke-dasharray="150 74 60"/>'
_ok = "".join(okuz(x, y, c, .98, sol) for x, y, c, sol in ((60,150,"#8a5a34",0),(158,146,"#5f463a",1),(256,150,"#a9713f",0),(344,146,"#7a4a2a",1),(66,218,"#a9713f",1),(330,216,"#5f463a",0),(150,286,"#7a4a2a",0),(262,288,"#8a5a34",1)))
_yl = okuz(470, 236, "#6b4a38", 1, False, True) + okuz(520, 296, "#9a6234", 1, False, True) + k(566, 240, "kalpak", HAKI, 1.05) + k(590-6, 312, "kalpak", HAKI, 1.1) + araba(500, 130, .62) + "".join(cuval(478+i*17, 118, .5) for i in range(3)) + okuz(566, 130, "#5f463a", .6)
C("ITA834_T09_11", masa(buyuk(_z + _ag + _ok + k(196, 226, "sarik", "#3f5b86", 1.15) + _ag2 + tabela(200, 302, "%20", 60) + _yl + k(418, 316, "kasket", "#33363d", 1.05, "kagit"), "0 0 600 340", 500), "ahsap"))

# 825 T10 7: Temsil Heyeti (I) ile İstanbul hükûmeti (II)
_s1 = SH("salon", '<rect x="84" y="16" width="152" height="34" fill="#fffdf4" stroke="#8a633d" stroke-width="3"/>' + yazi(160, 40, "Millî irade", 23), sira(4, 50, 250, 168, "kalpak", "#33363d", 1, ""), masa_(150, 194, 220, 3), '<path d="M214 156h34v-7h-34zM220 149l26-10" stroke="#39434b" stroke-width="5" fill="#c39a3f"/>', halk(3, 268, 306, 198, .85, hs=("sarik", "kasket", "fes")))
_s2 = SH("salon", '<rect x="30" y="28" width="118" height="82" fill="#cfe3ec" stroke="#8a633d" stroke-width="5"/><rect x="33" y="82" width="112" height="26" fill="#5f9dc0"/>' + zirhli(88, 86, .62), k(140, 184, "fes", "#33363d", 1.35, "kagit"), masa_(170, 200, 230, 1), k(236, 190, "kepi", ING, 1.35, "el", True))
C("ITA825_T10_07", muze('<svg viewBox="0 0 800 60" style="display:block;width:100%"><path d="M170 60V20M630 60V20M146 24h48M606 24h48" stroke="#8f6238" stroke-width="7"/><path d="M170 22Q400 62 630 22" stroke="#e9dfc8" stroke-width="4" fill="none"/></svg>' + izgara(2, [cer(_s1, "I · Sivas", h=330, f=34), cer(_s2, "II · İstanbul", h=330, f=34)], bos=34)))

# 826 T09 Y1: İstanbul'un işgali ve kapıları kapatılan meclis
_kp = '<path d="M196 160V96q34-20 68 0v64z" fill="#6b4426" stroke="#4a3018" stroke-width="3"/><path d="M230 88v72" stroke="#4a3018" stroke-width="3"/><path d="M204 116h52M204 138h52" stroke="#39434b" stroke-width="5"/><rect x="222" y="120" width="16" height="16" rx="3" fill="#c39a3f" stroke="#7d6020" stroke-width="2"/>'
_ms = '<rect x="110" y="52" width="240" height="110" fill="#ece0c8" stroke="#a8946c" stroke-width="3"/><path d="M100 54h260l-14-14H114z" fill="#b9a47a"/><path d="M178 40l52-26 52 26z" fill="#d8c7a3" stroke="#a8946c" stroke-width="2.5"/>' + "".join(f'<rect x="{x}" y="{y}" width="24" height="30" fill="#7d5a3c" stroke="#5a3a20" stroke-width="2.4"/><path d="M{x+4} {y+8}h16M{x+4} {y+15}h16M{x+4} {y+22}h16" stroke="#5a3a20" stroke-width="2"/>' for x in (122, 158, 278, 314) for y in (64, 112)) + "".join(f'<path d="M{x} 162V60" stroke="#fffaf0" stroke-width="7"/>' for x in (188, 272)) + _kp
_z = '<rect width="600" height="330" fill="#cddde4"/><g opacity=".5">' + cami(470, 110, .7) + cami(560, 112, .5) + '</g><rect y="108" width="600" height="90" fill="#5f9dc0"/>' + zirhli(520, 126, .7) + zirhli(440, 158, .85) + '<path d="M0 162H352l40 46H600V330H0z" fill="#d9c9a6"/><path d="M392 208H600v10H392z" fill="#a8946c"/>'
C("ITA826_T09_Y1", kagit(buyuk(_z + _ms + k(300, 196, "migfer", ING, 1.15, "tufek") + k(160, 196, "migfer", ING, 1.15, "tufek") + kayik(556, 196, .8) + sira(5, 420, 580, 284, "migfer", ING, 1.1) + '<rect x="24" y="222" width="352" height="66" fill="#fffdf4" stroke="#7d6d4d" stroke-width="3"/>' + yazi(200, 251, "Meclis toplantıları", 27) + yazi(200, 278, "durdurulmuştur.", 27), "0 0 600 330", 480), "ahsap"))

# 827 T06 8: düzenli orduya geçişin nedenleri, dördüncü resmin levhası boş
_n = [(SH("dag", zeybekler(3, 40, 130, 192, 1.05), halk(4, 200, 300, 176, .85, ("tufek", "kol"), ("kasket", "fes"), sol=True)), "Ayaklanmaların bastırılmasındaki güçlükler"),
      (SH("dag", at(80, 192, "#5a3a26", "tufek", "kalpak", "#4a4038"), k(196, 192, "kalpak", HAKI, 1.25, "kagit", True), at(270, 176, "#8a5a34")), "Çerkez Ethem'in tutumu"),
      (SH("kir", *[sira(7, 20+i*6, 290+i*4, 150+i*21, "migfer", "#7f8b95", .66+i*.12) for i in range(3)]), "Yunan ordusunun ilerlemesi"),
      (SH("kent", '<path d="M16 132h112v14H16z" fill="#8a5a34"/><path d="M12 92h120l-10-22H22z" fill="#b3422f"/><path d="M20 92v84M124 92v84" stroke="#5a3a20" stroke-width="5"/>', balyalar(30, 132, 2), k(74, 178, "ortu", "#8a3b46", .95, "kol"), k(136, 194, "zeybek", "#3f5b86", 1.15, "sandik"), k(182, 194, "kasket", "#7a4a3a", 1.15, "balya"), k(280, 192, "kalpak", HAKI, 1.25, "el", True), '<circle cx="263" cy="112" r="5" fill="#c39a3f"/><path d="M250 104l-14-8M248 112h-16M250 120l-14 8" stroke="#24211d" stroke-width="3"/>'), " ")]
C("ITA827_T06_08", muze(izgara(2, [cer(s, t, i+1, 225, 28) for i, (s, t) in enumerate(_n)], bos=28) + '<div style="text-align:center;font-size:58px;line-height:1;color:#f3c64f;margin:14px 0 6px">▼</div><div style="width:66%;margin:0 auto">' + cer(SH("kir", *[sira(9, 26, 300, y, "kalpak", HAKI, .95) for y in (160, 192)]), "Düzenli orduya geçiş", h=230, f=33) + '</div>'))

# 828 T01 12: Sevr paylaşım haritası + zaman şeridi + 1920 mitingi
_L = [("1920", "Sevr imzalandı"), ("1921–1922", "Cephelerde zaferler"), ("1923", "Lozan")]
_zs = '<div style="display:grid;grid-template-columns:1fr 34px 1fr 34px 1fr;align-items:center;margin-top:20px">' + '<span style="text-align:center;font-size:32px;color:#8a3b2e">➜</span>'.join(f'<div style="background:#fffdf6;border:3px solid #8a3b2e;border-radius:8px;padding:12px 6px;text-align:center;font-size:27px;color:#24211d"><b style="font-size:31px">{a}</b><br>{b}</div>' for a, b in _L) + '</div>'
C("ITA828_T01_12", pano('<div style="background:#fffdf6;padding:12px;border:9px solid #7d5230">' + '<div style="text-align:center;font-size:32px;font-weight:700;color:#24211d;margin-bottom:8px">Sevr\'e göre paylaşım (1920)</div>' + harita(AN, 880, bolge=[(a, b, .8) for a, b in SEV], tema="eski", pusula="alt sag") + '</div>' + _zs + f'<div style="width:62%;margin:22px auto 0;background:#fff;padding:12px 12px 8px;box-shadow:0 5px 10px #0005"><div style="height:215px;filter:sepia(.75) saturate(.5)">{miting2}</div><div style="text-align:center;font-size:29px;color:#24211d;font-weight:700;margin-top:6px">Halk Sevr\'e karşı</div></div>'))
