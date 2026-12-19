"""8. sınıf İngilizce kırık görsel onarımı (denetim ing78, 12.2026).
Üreticilerin g= lambdaları bu modülü çağırır: O8.<fonk>(GD, n) -> "NN.png".
Ortak metin/çizim kiti: ortaokul_ingilizce/7_sinif/_onarim/gk.py (gri çubuk yok, metin PIL ile basılır)."""
import sys, os, math
BURA = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(BURA, "..", "..", "..", "..", "ortaokul_ingilizce", "7_sinif", "_onarim")))
from gk import *
from PIL import Image, ImageDraw, ImageEnhance


def _ad(GD, n): return os.path.join(GD, f"{n:02d}.png")


# ---------------- kodla çizilen küçük nesneler ----------------
def doktor_ikon(cx, cy, boy):
    """Tam boy doktor (önlük + steteskop) — yuvarlak portre yerine, anlam belirsizliği olmasın."""
    return circle(cx, cy, boy / 2, "#E8F4FB", sw=2.5) + kirp(f"dk{int(cx)}{int(cy)}", cx - boy / 2, cy - boy / 2, boy, boy,
                                                          K.kisi("doktor", "on_duz", cx, cy + boy * 1.55, boy * 2.3)) + circle(cx, cy, boy / 2, "none", sw=2.5)


def tencere(cx, alt, w, ic=""):
    h = w * 0.5
    return (rect(cx - w * 0.62, alt - h * 0.85, w * 0.14, h * 0.12, "#5E6670", rx=6, sw=2) + rect(cx + w * 0.48, alt - h * 0.85, w * 0.14, h * 0.12, "#5E6670", rx=6, sw=2) +
            ic + rect(cx - w / 2, alt - h, w, h, "#A7AFB8", rx=w * 0.06, sw=3) + rect(cx - w * 0.54, alt - h - 8, w * 1.08, 16, "#8C949C", rx=8, sw=2.5))


def tava(cx, alt, w, ic=""):
    return (rect(cx + w * 0.45, alt - w * 0.14, w * 0.5, w * 0.06, "#2E3440", rx=8, sw=2) + ic +
            f'<path d="M{f(cx-w/2)},{f(alt-w*0.16)} L{f(cx+w/2)},{f(alt-w*0.16)} L{f(cx+w*0.42)},{f(alt)} L{f(cx-w*0.42)},{f(alt)} Z" fill="#3E4550" stroke="{K.K}" stroke-width="3"/>')


def domates(cx, cy, r):
    return (circle(cx, cy, r, P["kirmizi"], sw=2.5) +
            f'<path d="M{f(cx-r*0.5)},{f(cy-r*0.85)} L{f(cx)},{f(cy-r*0.55)} L{f(cx+r*0.5)},{f(cy-r*0.85)} L{f(cx+r*0.15)},{f(cy-r*1.05)} L{f(cx-r*0.15)},{f(cy-r*1.05)} Z" fill="{P["koyu_yesil"]}" stroke="{K.K}" stroke-width="2"/>')


def misir_tanesi(cx, cy, r):
    return ellipse(cx, cy, r, r * 1.2, P["sari"], sw=1.5)


def patlamis(cx, cy, r):
    return "".join(circle(cx + r * a, cy + r * b, r * 0.6, "#FFFDF0", sw=1.5) for a, b in ((-0.4, 0), (0.4, 0), (0, -0.4), (0, 0.3)))


def kase(cx, alt, w, ic=""):
    return ic + f'<path d="M{f(cx-w/2)},{f(alt-w*0.35)} Q{f(cx)},{f(alt+w*0.12)} {f(cx+w/2)},{f(alt-w*0.35)} Z" fill="{P["acik_mavi"]}" stroke="{K.K}" stroke-width="3"/>'


def tuzluk(cx, alt, h):
    w = h * 0.5
    return (rect(cx - w / 2, alt - h * 0.8, w, h * 0.8, "#FFFFFF", rx=w * 0.25, sw=2.5) + rect(cx - w * 0.45, alt - h, w * 0.9, h * 0.22, "#A7AFB8", rx=w * 0.2, sw=2.5) +
            "".join(circle(cx + w * d, alt - h * 0.9, 2.5, K.K, sw=0.01) for d in (-0.2, 0, 0.2)))


def bardak(cx, alt, h, dolu=None):
    w = h * 0.62
    s = ""
    if dolu: s += f'<path d="M{f(cx-w*0.44)},{f(alt-h*0.75)} L{f(cx+w*0.44)},{f(alt-h*0.75)} L{f(cx+w*0.36)},{f(alt-4)} L{f(cx-w*0.36)},{f(alt-4)} Z" fill="{dolu}"/>'
    return (s + f'<path d="M{f(cx-w/2)},{f(alt-h)} L{f(cx+w/2)},{f(alt-h)} L{f(cx+w*0.4)},{f(alt)} L{f(cx-w*0.4)},{f(alt)} Z" fill="none" stroke="{K.K}" stroke-width="3"/>' +
            f'<path d="M{f(cx+w*0.47)},{f(alt-h*0.75)} q{f(w*0.4)},{f(h*0.05)} {f(w*0.05)},{f(h*0.5)}" fill="none" stroke="{K.K}" stroke-width="4"/>')


def poset_cay(cx, cy, h):
    return (line(cx, cy - h * 0.9, cx, cy - h * 0.1, sw=2) + rect(cx - h * 0.15, cy - h * 1.05, h * 0.3, h * 0.2, P["kirmizi"], rx=4, sw=2) +
            rect(cx - h * 0.25, cy - h * 0.1, h * 0.5, h * 0.6, "#E9DCC0", rx=6, sw=2.5))


def caydanlik_doken(cx, cy, w):
    """Eğik su ısıtıcısı: ağızdan aşağı akan su."""
    g = (f'<g transform="rotate(25 {f(cx)} {f(cy)})">' + rect(cx - w / 2, cy - w * 0.4, w, w * 0.8, "#D9574F", rx=w * 0.2, sw=3) +
         f'<path d="M{f(cx-w/2)},{f(cy-w*0.1)} L{f(cx-w*0.85)},{f(cy-w*0.35)} L{f(cx-w*0.82)},{f(cy-w*0.22)} L{f(cx-w/2)},{f(cy+w*0.08)} Z" fill="#D9574F" stroke="{K.K}" stroke-width="3"/>' +
         f'<path d="M{f(cx+w*0.5)},{f(cy-w*0.25)} q{f(w*0.3)},{f(w*0.25)} 0,{f(w*0.5)}" fill="none" stroke="{K.K}" stroke-width="6"/>' + rect(cx - w * 0.2, cy - w * 0.5, w * 0.4, w * 0.12, "#5E6670", rx=6, sw=2) + "</g>")
    return g


def el_sallayan(cx, cy, boy):
    return K.nesne("el_acik_on", cx, cy, h=boy, capa="merkez") + "".join(
        f'<path d="M{f(cx+boy*0.42)},{f(cy-boy*(0.25-0.17*i))} q{f(boy*0.1)},{f(boy*0.07)} 0,{f(boy*0.14)}" fill="none" stroke="{K.K}" stroke-width="3"/>' for i in range(3))


def bicak(x, y, uz, aci=0):
    return (f'<g transform="rotate({aci} {f(x)} {f(y)})">' + rect(x, y - uz * 0.05, uz * 0.32, uz * 0.1, P["kahve"], rx=uz * 0.03, sw=2.5) +
            f'<path d="M{f(x+uz*0.32)},{f(y-uz*0.06)} L{f(x+uz)},{f(y-uz*0.06)} Q{f(x+uz*0.9)},{f(y+uz*0.08)} {f(x+uz*0.32)},{f(y+uz*0.07)} Z" fill="#D3D8DE" stroke="{K.K}" stroke-width="2.5"/></g>')


def onluk(x, y, w, h, renk=None):
    """Önlük (apron): boyun askısı + gövde + cep."""
    renk = renk or P["kirmizi"]
    return (f'<path d="M{f(x+w*0.25)},{f(y)} Q{f(x+w*0.5)},{f(y-h*0.18)} {f(x+w*0.75)},{f(y)}" fill="none" stroke="{renk}" stroke-width="7"/>' +
            f'<path d="M{f(x+w*0.22)},{f(y)} L{f(x+w*0.78)},{f(y)} L{f(x+w*0.8)},{f(y+h*0.3)} L{f(x+w)},{f(y+h*0.34)} L{f(x+w*1.02)},{f(y+h)} L{f(x-w*0.02)},{f(y+h)} L{f(x)},{f(y+h*0.34)} L{f(x+w*0.2)},{f(y+h*0.3)} Z" '
            f'fill="{renk}" stroke="{K.K}" stroke-width="3" stroke-linejoin="round"/>' +
            rect(x + w * 0.3, y + h * 0.55, w * 0.4, h * 0.2, "#FFFFFF", rx=6, sw=2).replace('fill="#FFFFFF"', 'fill="#FFFFFF" fill-opacity="0.35"') +
            line(x, y + h * 0.34, x + w, y + h * 0.34, sw=4, color="#FFFFFF"))


# ---------------- grafikler (başlık, eksen adı, kategori adları) ----------------
def grafik(GD, n, degerler, ikonlar, adlar, maks, izgara, baslik, y_adi="Number of students", sayilar=True):
    W, H = 1600, 1000; c = Tuval(W, H)
    gx, gy, gw, gh = 190, 120, 1360, 560
    c.ekle(rect(0, 0, W, H, "#FFFFFF", sw=0.01))
    for i in range(izgara + 1):
        yy = gy + gh - gh * i / izgara; c.ekle(line(gx, yy, gx + gw, yy, sw=1.2, color=P["acik_gri"]))
    nn = len(degerler); bw = gw / nn
    for i, (d, ik) in enumerate(zip(degerler, ikonlar)):
        bh = gh * d / maks; c.ekle(rect(gx + i * bw + bw * 0.22, gy + gh - bh, bw * 0.56, bh, P["mavi"], sw=2))
        fn = doktor_ikon if ik == "DOKTOR" else K.ikon(ik)
        c.ekle(fn(gx + (i + 0.5) * bw, gy + gh + 85, 120))
    c.ekle(line(gx, gy, gx, gy + gh, sw=3), line(gx, gy + gh, gx + gw, gy + gh, sw=3))
    c.ciz()
    c.yaz(gx, 20, gw, 70, baslik, boy=44, kalin=True, hiza="orta", dikey="orta")
    for i in range(izgara + 1):
        c.yaz(gx - 75, gy + gh - gh * i / izgara - 20, 60, 40, str(int(maks * i / izgara)), boy=30, hiza="sag", dikey="orta")
    # y ekseni adı (dikey)
    t = Image.new("RGBA", (int(gh * c.k), int(60 * c.k)), (255, 255, 255, 0)); dt = ImageDraw.Draw(t); fn_ = font(32 * c.k, True)
    dt.text((t.width / 2, t.height / 2), y_adi, font=fn_, fill=KOYU, anchor="mm"); t = t.rotate(90, expand=True)
    c.im.paste(t, (int(20 * c.k), int(gy * c.k)), t)
    for i, a in enumerate(adlar):
        c.yaz(gx + i * bw + 5, gy + gh + 150, bw - 10, 80, a, boy=32, kalin=True, hiza="orta", dikey="ust")
        if sayilar:
            bh = gh * degerler[i] / maks; c.yaz(gx + i * bw, gy + gh - bh - 50, bw, 45, str(degerler[i]), boy=34, kalin=True, hiza="orta", dikey="orta")
    c.kaydet(_ad(GD, n)); return f"{n:02d}.png"


def grafik_ret_8a(GD, n):   # E8.1.L1 Test 3 (sayısal yorum: sayılar ızgaradan okunur)
    return grafik(GD, n, [9, 6, 3, 7], ["kitap_yigini", "nine_on_duz", "DOKTOR", "futbol_topu"],
                  ["studying", "visiting relatives", "being ill", "sports practice"], 10, 5, "Why did you say no to an invitation? (8/A)", sayilar=False)


def grafik_ret_8b(GD, n):   # E8.1.L1 OYSS 8
    return grafik(GD, n, [5, 8, 2, 4], ["kitap_yigini", "nine_on_duz", "DOKTOR", "futbol_topu"],
                  ["studying", "visiting relatives", "being ill", "sports practice"], 10, 5, "Why did you say no to an invitation? (8/B)", sayilar=False)


def grafik_gec_8d(GD, n):   # E8.1.L1 Test 39
    return grafik(GD, n, [8, 10, 4, 6], ["okul_servisi", "saat_duvar", "yagmur_bulutu", "trafik_isigi"],
                  ["missed the bus", "overslept", "rain", "traffic"], 12, 6, "Why were you late for school? (8/D)", sayilar=False)


def grafik_parti(GD, n):    # E8.1.SP1 Test 4 (kökteki ikon anahtarıyla uyumlu: doktor = hastalık)
    return grafik(GD, n, [6, 4, 3, 2], ["kitap_yigini", "nine_on_duz", "futbol_topu", "DOKTOR"],
                  ["", "", "", ""], 7, 7, "Why couldn't you come to Elif's party?", sayilar=True)


# ---------------- belgeler ----------------
def profil4(GD, n):         # E8.1.R1 Test 1
    W, H = 1600, 1200; c = Tuval(W, H); kut = []
    for (ki, rk, ik, ad, met), (x, y) in zip([("can", P["mor"], ["gitar", "satranc"], "Can", "Age: 14\nClass: 8/A"), ("elif", P["sari"], ["boya_paleti", "kitap_acik"], "Elif", "Age: 13\nClass: 8/B"),
                                             ("emre", P["yesil"], ["futbol_topu", "kamera"], "Emre", "Age: 14\nClass: 8/A"), ("defne", P["kirmizi"], ["kek", "kamera"], "Defne", "Age: 13\nClass: 8/C")],
                                            [(0.03, 0.04), (0.52, 0.04), (0.03, 0.53), (0.52, 0.53)]):
        s, a, m = profil_karti(x * W, y * H, 0.45 * W, 0.42 * H, ki, rk, ik); c.ekle(s); kut.append((a, m, ad, met))
    c.ciz()
    for a, m, ad, met in kut: c.yaz(*a, ad, boy=42, kalin=True, dikey="orta"); c.yaz(*m, "My hobbies:\n" + met if False else met, boy=32)
    c.kaydet(_ad(GD, n)); return f"{n:02d}.png"


def can_telefon(GD, n):     # E8.1.R2 Test 8 — düşünce balonu tuval içinde
    W, H = 1600, 1000; c = Tuval(W, H)
    tx, ty, tw, th = 0.3 * W, 0.02 * H, 0.3 * W, 0.96 * H
    c.ekle(K.telefon_sohbet(tx, ty, tw, th, [("sol", 1.6), "sag", "sol"], ust_avatar=P["kirmizi"]))
    c.ekle(K.kisi("can", "on_duz", 0.8 * W, 0.97 * H, 0.6 * H))
    c.ekle(K.dusunce_balonu(0.64 * W, 0.03 * H, 0.3 * W, 0.3 * H, 0.78 * W, 0.38 * H, K.ikon("kitap_yigini")(0.79 * W, 0.18 * H, 0.16 * H)))
    c.ciz()
    c.yaz(tx + tw * 0.24, ty + th * 0.075, tw * 0.6, th * 0.06, "Ali", boy=34, kalin=True, dikey="orta")
    ay = ty + th * 0.18; alan = th * 0.72; birim = alan / 3.6; yy = ay
    for kat, yan, m in ((1.6, "sol", "Hi Can! We're going to the science museum on Saturday. Do you want to come?"), (1, "sag", "Sorry, I can't. I have to study."), (1, "sol", "Oh, OK. Good luck!")):
        bh = birim * kat - birim * 0.22; bw = tw * 0.68; bx = tx + tw * 0.09 if yan == "sol" else tx + tw * 0.91 - bw
        c.yaz(bx + 12, yy + 8, bw - 24, bh - 16, m, boy=30, hiza="orta", dikey="orta"); yy += birim * kat
    c.kaydet(_ad(GD, n)); return f"{n:02d}.png"


def davetiyeler(GD, n):     # E8.1.R2 Test 10 — dört davetiye, metinli
    W, H = 1800, 800; c = Tuval(W, H)
    kartlar = [(P["turuncu"], "kek", "Birthday Party", "Saturday, 3 p.m.\nCome and have cake with us!"),
               (P["yesil"], "meyve_sepeti", "Picnic Day", "Saturday, 10 a.m.\nBring some food and a blanket."),
               (P["mor"], "gitar", "School Concert", "Saturday, 7 p.m.\nListen to our school band!"),
               (P["mavi"], "satranc", "Chess Tournament", "Saturday, 1 p.m.\nPrize for the best player!")]
    pw = (W - 5 * 26) / 4; ph = H - 52; sh = ph * 0.86; bx = []
    for i, (rk, ik, bas, met) in enumerate(kartlar):
        x = 26 + i * (pw + 26); y = 26
        c.ekle(rect(x, y, pw, ph, "#FFFFFF", sw=3), line(x, y + sh, x + pw, y + sh, sw=2))
        kx, ky, kw, kh = x + pw * 0.06, y + sh * 0.04, pw * 0.88, sh * 0.92
        c.ekle(rect(kx, ky, kw, kh, rk, rx=24, sw=4), rect(kx + kw * 0.04, ky + kh * 0.04, kw * 0.92, kh * 0.92, "#FFFFFF", rx=16, sw=2),
               K.ikon(ik)(kx + kw / 2, ky + kh * 0.2, kh * 0.2), rect(kx + kw * 0.08, ky + kh * 0.34, kw * 0.84, kh * 0.13, rk, rx=10, sw=0.01))
        bx.append((x, y, pw, ph, sh, kx, ky, kw, kh, bas, met))
    c.ciz()
    for i, (x, y, pw_, ph_, sh_, kx, ky, kw, kh, bas, met) in enumerate(bx):
        c.yaz(kx + kw * 0.08, ky + kh * 0.34, kw * 0.84, kh * 0.13, bas, boy=30, kalin=True, hiza="orta", dikey="orta", renk=(255, 255, 255))
        c.yaz(kx + kw * 0.1, ky + kh * 0.5, kw * 0.8, kh * 0.44, met, boy=26, hiza="orta", dikey="orta")
        c.yaz(x, y + sh_, pw_, ph_ - sh_, "ABCD"[i], boy=44, kalin=True, hiza="orta", dikey="orta")
    c.kaydet(_ad(GD, n)); return f"{n:02d}.png"


def emre_doktor(GD, n):     # E8.1.SP1 Test 3
    W, H = 1600, 1000; c = Tuval(W, H)
    c.ekle(K.mini(dict(bg="ap_sinif", kisiler=[("ogrt_e", "yan_duz", 0.72, 0.72, True), ("emre", "yan_duz", 0.3, 0.6)],
                       balon=[(0.02, 0.02, 0.24, 0.17, 0.25, 0.4)]))(W, H))
    ic = (K.kisi("doktor", "on_duz", 0.46 * W, 0.31 * H, 0.25 * H) + K.kisi("emre", "on_duz", 0.56 * W, 0.31 * H, 0.2 * H) + K.nesne("termometre", 0.62 * W, 0.2 * H, h=0.1 * H, capa="merkez"))
    c.ekle(K.dusunce_balonu(0.36 * W, 0.02 * H, 0.32 * W, 0.32 * H, 0.31 * W, 0.4 * H, kirp("dbe", 0.38 * W, 0.05 * H, 0.28 * W, 0.26 * H, ic)))
    c.ciz()
    c.yaz(0.03 * W, 0.03 * H, 0.22 * W, 0.15 * H, "?", boy=60, kalin=True, hiza="orta", dikey="orta")
    c.kaydet(_ad(GD, n)); return f"{n:02d}.png"


def gerekce4(GD, n):        # E8.1.W1 Test 12 — B: hastane (kontrol)
    W, H = 1600, 622; c = Tuval(W, H)
    pw = (W - 5 * 26) / 4; ph = H - 52; sh = ph * 0.84
    ic = [lambda cx, cy: K.nesne("ucak", cx, cy, h=sh * 0.3, capa="merkez"),
          lambda cx, cy: K.nesne("hastane", cx, cy + sh * 0.36, h=sh * 0.62) + K.kisi("doktor", "on_duz", cx + pw * 0.33, cy + sh * 0.42, sh * 0.5),
          lambda cx, cy: K.nesne("kitap_yigini", cx, cy, h=sh * 0.4, capa="merkez"),
          lambda cx, cy: K.nesne("futbol_topu", cx, cy, h=sh * 0.4, capa="merkez")]
    for i, fn in enumerate(ic):
        x = 26 + i * (pw + 26)
        c.ekle(kirp(f"g4{i}", x, 26, pw, sh, fn(x + pw / 2, 26 + sh / 2)), rect(x, 26, pw, ph, "none", sw=3), line(x, 26 + sh, x + pw, 26 + sh, sw=2))
    c.ciz()
    for i in range(4): c.yaz(26 + i * (pw + 26), 26 + sh, pw, ph - sh, "ABCD"[i], boy=40, kalin=True, hiza="orta", dikey="orta")
    c.kaydet(_ad(GD, n)); return f"{n:02d}.png"


# ---------------- adım tabloları ----------------
def adim_tablosu(GD, n, adlar, hucreler, bos=None):
    """hucreler: her biri fn(cx, cy, boy)->svg ya da None; bos: '?' basılacak hücre indeksi."""
    W, H = 1600, 1000; c = Tuval(W, H)
    x, y, w, h = 60, 230, 1480, 540; nn = len(adlar); cw = w / nn; bh = 70
    c.ekle(rect(x, y, w, h, "#FFFFFF", rx=14, sw=3), rect(x, y, w, bh, P["acik_mavi"], rx=14, sw=3))
    for i in range(1, nn): c.ekle(line(x + i * cw, y, x + i * cw, y + h, sw=2))
    for i, fn in enumerate(hucreler):
        if fn: c.ekle(fn(x + (i + 0.5) * cw, y + bh + (h - bh) / 2, min(cw, h - bh) * 0.85))
    c.ciz()
    for i, a in enumerate(adlar):
        c.yaz(x + i * cw, y, cw, bh, a, boy=32, kalin=True, hiza="orta", dikey="orta")
    if bos is not None:
        c.yaz(x + bos * cw, y + bh, cw, h - bh, "?", boy=140, kalin=True, hiza="orta", dikey="orta", renk=(150, 160, 175))
    c.kaydet(_ad(GD, n)); return f"{n:02d}.png"


def adim_misir(GD, n):      # E8.3.SP1 Test 3
    def yag(cx, cy, b): return tencere(cx, cy + b * 0.35, b * 0.75) + K.nesne("zeytinyagi_sise", cx + b * 0.3, cy - b * 0.05, h=b * 0.5, capa="merkez", aci=-50)
    def misir(cx, cy, b):
        return tencere(cx, cy + b * 0.4, b * 0.75) + "".join(misir_tanesi(cx - b * 0.15 + (i % 4) * b * 0.1, cy - b * 0.35 + (i // 4) * b * 0.12, b * 0.035) for i in range(8)) 
    def kase_tuz(cx, cy, b): return kase(cx - b * 0.1, cy + b * 0.35, b * 0.7, "".join(patlamis(cx - b * 0.3 + i * b * 0.13, cy + b * 0.05 - (i % 2) * b * 0.08, b * 0.07) for i in range(4))) + tuzluk(cx + b * 0.38, cy + b * 0.35, b * 0.35)
    return adim_tablosu(GD, n, ["1 heat oil", "2 add corn", "3 ?", "4 bowl & salt"], [yag, misir, None, kase_tuz], bos=2)


def adim_cay(GD, n):        # E8.3.W1 Test 1
    def poset(cx, cy, b): return bardak(cx, cy + b * 0.4, b * 0.55) + poset_cay(cx + b * 0.02, cy + b * 0.05, b * 0.42)
    def dok(cx, cy, b):
        return (caydanlik_doken(cx - b * 0.15, cy - b * 0.25, b * 0.32) + f'<path d="M{f(cx-b*0.38)},{f(cy-b*0.25)} Q{f(cx-b*0.12)},{f(cy-b*0.1)} {f(cx+b*0.05)},{f(cy+b*0.05)}" fill="none" stroke="{P["deniz"]}" stroke-width="7"/>' +
                bardak(cx + b * 0.08, cy + b * 0.42, b * 0.42, dolu="#B5652B"))
    return adim_tablosu(GD, n, ["1 boil water", "2 tea bag", "3 pour", "4 sugar"],
                        [lambda cx, cy, b: K.nesne("cay_takimi", cx, cy, h=b * 0.6, capa="merkez"), poset, dok, lambda cx, cy, b: K.nesne("kup_seker", cx, cy, h=b * 0.5, capa="merkez")])


def adim_menemen(GD, n):    # E8.3.W1 OYSS 1
    def dom(cx, cy, b): return tava(cx - b * 0.1, cy + b * 0.3, b * 0.6, "".join(domates(cx - b * 0.28 + i * b * 0.18, cy + b * 0.08 - (i % 2) * b * 0.05, b * 0.08) for i in range(3))) + domates(cx + b * 0.3, cy - b * 0.3, b * 0.12)
    return adim_tablosu(GD, n, ["1 chop", "2 fry peppers", "3 add tomatoes", "4 eggs"],
                        [lambda cx, cy, b: K.nesne("sebze_tabak", cx, cy, h=b * 0.5, capa="merkez"), lambda cx, cy, b: K.nesne("zeytinyagi_sise", cx, cy, h=b * 0.6, capa="merkez"),
                         dom, lambda cx, cy, b: K.nesne("yumurta_ikili", cx, cy, h=b * 0.5, capa="merkez")])


def adim_telefon(GD, n):    # E8.4.W1 Test 14
    return adim_tablosu(GD, n, ["1 greet", "2 invite", "3 ?", "4 bye"],
                        [lambda cx, cy, b: K.nesne("akilli_telefon", cx, cy, h=b * 0.6, capa="merkez"), lambda cx, cy, b: K.nesne("bilet_bos", cx, cy, h=b * 0.4, capa="merkez"),
                         None, lambda cx, cy, b: el_sallayan(cx, cy, b * 0.6)], bos=2)


# ---------------- mutfak sahneleri ----------------
def tezgah_ekle(c, W, H):
    pass


def nine_onluk(GD, n):      # E8.3.R2 Test 9
    W, H = 1600, 1000; c = Tuval(W, H)
    c.ekle(K.mini(dict(bg="ap_mutfak", kisiler=[("nine", "yan_gosteren", 0.4, 0.9)], nesneler=[("corba_kase", 0.88, 0.545, 0.07)]))(W, H))
    c.ekle(onluk(*ONLUK))
    c.ciz(); c.kaydet(_ad(GD, n)); return f"{n:02d}.png"
ONLUK = (0.312 * 1600, 0.39 * 1000, 0.095 * 1600, 0.37 * 1000)


EKMEK2 = [None]


def ekmek_taze_bayat(GD, n):  # E8.3.R2 Test 16
    W, H = 1600, 800; c = Tuval(W, H)
    s = K.Sahne(W, H)
    K.paneller(s, W, H, 2, 1, [K.mini(dict(bg="ap_mutfak")), K.mini(dict(bg="ap_mutfak"))], bant=0.12)
    c.ekle(*s.ogeler)
    pw = (W - 3 * 26) / 2; ph = H - 52; sh = ph * 0.88
    for i in range(2):
        cx = 26 + i * (pw + 26) + pw / 2; zy = 26 + sh * 0.86
        c.ekle(ellipse(cx, zy, pw * 0.34, sh * 0.05, "#C8A26B", sw=2.5))   # ekmek tahtası
        e = K.nesne("ekmek", cx, zy - sh * 0.02, h=sh * 0.3); c.ekle(e)
        if i == 1: EKMEK2[0] = e
    # taze: buhar
    cx0 = 26 + pw / 2
    for k in range(3):
        x = cx0 - 70 + k * 70
        c.ekle(f'<path d="M{f(x)},{f(26+sh*0.5)} q-20,-35 0,-70 q20,-35 0,-70" fill="none" stroke="#9AA5B1" stroke-width="6" stroke-linecap="round"/>')
    c.ciz()
    # bayat: yalnız II. paneldeki ekmek piksellerini soldur (ekmeksiz kopya ile fark maskesi)
    c2 = Tuval(W, H); c2.ekle(*[p for p in c.parcalar if p is not EKMEK2[0]]); c2.ciz()
    from PIL import ImageChops
    fark = ImageChops.difference(c.im, c2.im).convert("L").point(lambda v: 255 if v > 18 else 0)
    k = c.k; x0 = int((26 + pw + 26) * k); fark.paste(0, (0, 0, x0, fark.height))
    soluk = ImageEnhance.Brightness(ImageEnhance.Color(c.im).enhance(0.3)).enhance(0.82)
    c.im.paste(soluk, (0, 0), fark)
    d = c.d; cx1 = (26 + pw + 26 + pw / 2) * k; cy1 = (26 + sh * 0.7) * k
    for (a, b2, cc, dd) in ((-120, -40, -60, 10), (-20, -55, 30, -5), (60, -40, 110, 5), (-80, 0, -30, 25)):
        d.line([(cx1 + a, cy1 + b2), (cx1 + (a + cc) / 2, cy1 + (b2 + dd) / 2 - 8), (cx1 + cc, cy1 + dd)], fill=(90, 70, 50), width=4)
    for (a, b2) in ((-200, 90), (-170, 100), (180, 95), (210, 88), (150, 102)):
        d.ellipse([cx1 + a - 7, cy1 + b2 - 5, cx1 + a + 7, cy1 + b2 + 5], fill=(170, 140, 100), outline=(90, 70, 50))
    for i, t in enumerate(("I  fresh", "II  one week later")):
        c.yaz(26 + i * (pw + 26), 26 + sh, pw, ph - sh, t, boy=38, kalin=True, hiza="orta", dikey="orta")
    c.kaydet(_ad(GD, n)); return f"{n:02d}.png"


def tezgah(W, H, x, y, w):
    return rect(x, y, w, 0.03 * H, "#E3C79B", rx=4, sw=2.5)


def baba_bicak(GD, n):      # E8.3.R2 Test 17
    W, H = 1600, 1000; c = Tuval(W, H)
    c.ekle(K.mini(dict(bg="ap_mutfak", kisiler=[("baba", "yan_duz", 0.32, 0.9), ("can", "yan_duz", 0.14, 0.62)]))(W, H))
    c.ekle(rect(0.4 * W, 0.56 * H, 0.36 * W, 0.42 * H, "#C99B6A", sw=3), tezgah(W, H, 0.38 * W, 0.53 * H, 0.4 * W))
    c.ekle(rect(0.44 * W, 0.5 * H, 0.3 * W, 0.035 * H, "#D9B98C", rx=8, sw=2.5))
    c.ekle(K.nesne("ekmek", 0.53 * W, 0.525 * H, h=0.085 * H))
    for i in range(3): c.ekle(rect(0.615 * W + i * 0.022 * W, 0.44 * H, 0.016 * W, 0.068 * H, "#F6E4BD", rx=10, sw=4).replace(f'stroke="{K.K}"', 'stroke="#B5763A"'))
    c.ekle(bicak(0.45 * W, 0.535 * H, 0.15 * W, aci=0))
    c.ciz(); c.kaydet(_ad(GD, n)); return f"{n:02d}.png"


def ali_hamur(GD, n):       # E8.3.SI1 Test 17
    W, H = 1600, 1000; c = Tuval(W, H)
    c.ekle(K.mini(dict(bg="ap_mutfak", kisiler=[("ali", "yan_gosteren", 0.22, 0.75), ("baba", "yan_duz", 0.86, 0.9, True)]))(W, H))
    c.ekle(rect(0.36 * W, 0.6 * H, 0.38 * W, 0.38 * H, "#C99B6A", sw=3), tezgah(W, H, 0.34 * W, 0.57 * H, 0.42 * W))
    c.ekle(rect(0.42 * W, 0.545 * H, 0.22 * W, 0.028 * H, "#8C949C", rx=6, sw=2.5))   # tepsi
    c.ekle(ellipse(0.53 * W, 0.53 * H, 0.08 * W, 0.04 * H, "#F3E3C3", sw=2.5))     # hamur
    c.ekle(K.nesne("un_fabrikasi", 0, 0, h=1) if False else "", rect(0.67 * W, 0.47 * H, 0.06 * W, 0.1 * H, "#FFFFFF", rx=8, sw=2.5))
    c.ekle(K.konusma_balonu(0.42 * W, 0.04 * H, 0.32 * W, 0.18 * H, 0.27 * W, 0.3 * H))
    c.ciz()
    c.yaz(0.67 * W, 0.49 * H, 0.06 * W, 0.06 * H, "FLOUR", boy=22, kalin=True, hiza="orta", dikey="orta")
    c.yaz(0.43 * W, 0.05 * H, 0.3 * W, 0.16 * H, "?", boy=60, kalin=True, hiza="orta", dikey="orta")
    c.kaydet(_ad(GD, n)); return f"{n:02d}.png"


def elif_kardes(GD, n):     # E8.5.SI2 OYSS 5 — küçük erkek kardeş sorar
    W, H = 1600, 1000; c = Tuval(W, H)
    c.ekle(K.arka("ap_salon", W, H))
    c.ekle(K.masa(0.36 * W, 0.66 * H, 0.32 * W, 0.97 * H), K.nesne("bilgisayar", 0.52 * W, 0.665 * H, h=0.18 * H))
    c.ekle(K.kisi("elif", "yan_oturan", 0.3 * W, 0.97 * H, 0.58 * H))
    c.ekle(K.kisi("kerem", "yan_duz", 0.8 * W, 0.97 * H, 0.46 * H, ayna=True))
    c.ekle(K.konusma_balonu(0.52 * W, 0.04 * H, 0.44 * W, 0.2 * H, 0.79 * W, 0.48 * H))
    c.ciz()
    c.yaz(0.54 * W, 0.05 * H, 0.4 * W, 0.18 * H, "Can I use the Internet too? What should I know?", boy=38, hiza="orta", dikey="orta")
    c.kaydet(_ad(GD, n)); return f"{n:02d}.png"
