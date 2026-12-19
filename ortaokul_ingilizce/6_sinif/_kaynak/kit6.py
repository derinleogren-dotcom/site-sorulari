"""6. sınıf İngilizce (Maarif) birim üreticisi: 20 test + 5 OYSS, görseller, JSON.
Birim = tema × beceri grubu. İçerik tema dosyalarında (t1.py ...) Q()/O() çağrılarıyla yazılır.
"""
import sys, os, json, re, random, math, shutil, tempfile
sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
from etiketle import etiketle, balon, bant, telefon, kutu
import ingkit as K
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yazi as Y   # gri yer tutucu yerine gerçek metin

KOK = os.path.dirname(os.path.abspath(__file__))
CIKTI = os.path.join(KOK, "cikti")
HAVUZ6 = "/mnt/project-files/gorseller/ingilizce/6/"

KONU = {1: "school life with roles, and responsibilities at school; school routines; national days and celebrations",
        2: "classroom life with daily and study routines; learning activities in the classroom; cardinal numbers 100-500; ordinal numbers 1-50",
        3: "personal life with body parts, physical appearance and clothes; personality and character",
        4: "family life with family members’ jobs, working places, and job routines; different types of family homes and houses"}
TEMA_AD = {1: "School Life", 2: "Classroom Life", 3: "Personal Life", 4: "Family Life"}
GRUP = {"Dinleme": ["L1", "L2", "L3", "L4"], "Okuma": ["R1", "R2", "R3", "R4"], "Sozcuk": ["V1"],
        "DilBilgisi_Sesletim": ["G1", "P1"], "Yazma": ["W1", "W2", "W3", "W4", "W5", "W6"], "Konusma": ["S1", "S2", "S3", "S4", "S5", "S6"]}
GRUP_AD = {"Dinleme": "Dinleme (L1–L4)", "Okuma": "Okuma (R1–R4)", "Sozcuk": "Sözcük (V1)",
           "DilBilgisi_Sesletim": "Dil bilgisi ve sesletim (G1, P1)", "Yazma": "Yazma (W1–W6)", "Konusma": "Konuşma (S1–S6)"}

_OC = json.load(open("/mnt/project-files/ortaokul/ingilizce/ogrenme_ciktilari.json", encoding="utf-8"))


def oc_metin(t, kod):
    """Resmî metin; PDF'ten bitişik gelen sözcükler başka temanın aynı kodlu metninden kalıpla onarılır."""
    m = _OC[f"ENG.6.{t}.{kod}"]["metin"]
    if not re.search(r"[a-z]{28,}", m) and "100- 500" not in m:
        return m
    for t2 in (1, 2, 3, 4):
        m2 = _OC[f"ENG.6.{t2}.{kod}"]["metin"]
        if not re.search(r"[a-z]{28,}", m2) and "100- 500" not in m2:
            ic = re.search(r"“([^”]*)”", m2).group(1)
            return m2.replace(ic, KONU[t]).replace(" .", ".")
    return m


S, O = [], []


def Q(kod, kalip, z, kok, dogru, celd, ilke, veri, sonuc, g=None, uyaran="resim", tarif="", beceri="", kt="olumlu", uzun=False, belge=None, tablo=None, metin=None, bag=True):
    """kod: çıktı kodu (L2 gibi). celd: [(şık, gerekçe)]×3. g: görsel üretici (fn(yol)) ya da None."""
    S.append(dict(kod=kod, kalip=kalip, z=z, kok=kok, dogru=dogru, celd=celd, ilke=ilke, veri=veri, sonuc=sonuc, g=g, uyaran=uyaran if g or belge or tablo or metin else "metin",
                  tarif=tarif, beceri=beceri, kt=kt, uzun=uzun, belge=belge, tablo=tablo, metin=metin, bag=bag))


def P(kok, beklenen, puan, kismi=None):
    return dict(kok=kok, beklenen=beklenen, puan=puan, kismi=kismi)


def OY(kod, tip, z, kok, parts, ilke, g=None, uyaran="resim", tarif="", beceri=""):
    O.append(dict(kod=kod, tip=tip, z=z, kok=kok, parts=parts, ilke=ilke, g=g, uyaran=uyaran, tarif=tarif, beceri=beceri))


# ------------------------------------------------------------------ görsel üreticiler (fn(yol_png))
def T(taban, ogeler=None):
    """Tema 1 havuz tabanı + metin bindirme. taban: 'ENG.6.1_Dinleme/ING6_T1L_G01'"""
    def fn(yol):
        etiketle(HAVUZ6 + taban + ".png", yol, ogeler or [])
    fn.kaynak = "havuz:" + taban
    return fn


def SC(spec, ogeler=None, boyut=None):
    """Yeni sahne: ingkit.ciz (kütüphane parçası + kod) + metin bindirme."""
    def fn(yol):
        W, H = boyut or spec.get("_boyut") or ((1600, 1200) if spec.get("tur") == "panel" and spec.get("satir", 1) == 2 else
                                               ((1800, 700) if spec.get("tur") == "panel" and spec["sutun"] >= 3 else (1600, 1000)))
        tmp = tempfile.mkdtemp(); b = os.path.join(tmp, "x")
        K.ciz(spec, b, W, H)
        etiketle(b + ".png", yol, ogeler or [], taban_boyut=(W, H))
        shutil.rmtree(tmp)
    fn.kaynak = "kod"
    return fn


def _sahne_png(s, yol, ogeler, W, H):
    tmp = tempfile.mkdtemp(); b = os.path.join(tmp, "x"); s.kaydet(b)
    etiketle(b + ".png", yol, ogeler or [], taban_boyut=(W, H)); shutil.rmtree(tmp)


def SOHBET(sol, sag, mesajlar, renk=None):
    """Mesajlaşma penceresi; mesajlar [("sol"|"sag", metin)]. sol/sag: kişi adı (ali, anne...)."""
    def fn(yol):
        W, H = 1600, 1000; s = K.Sahne(W, H); Pr = K.P
        s.ekle(K.rect(20, 20, W - 40, H - 40, "#FFFFFF", rx=30, sw=4), K.rect(20, 20, W - 40, 130, renk or Pr["acik_mavi"], rx=30, sw=4))
        s.ekle(K.ikon(sol + "_on_duz")(110, 85, 100), K.ikon(sag + "_on_duz")(W - 110, 85, 100))
        n_ = len(mesajlar); alan = H - 200; bh = alan / n_ * 0.8; ek = []
        for i, (yan, m) in enumerate(mesajlar):
            y = 175 + i * alan / n_; bw = W * 0.62; x = 60 if yan == "sol" else W - 60 - bw
            s.ekle(K.rect(x, y, bw, bh, "#E6E8EB" if yan == "sol" else "#D3ECC9", rx=26, sw=2.5))
            ek.append(kutu(x / W, y / H, bw / W, bh / H, m, maks=50, ic=0.05))
        _sahne_png(s, yol, ek, W, H)
    fn.kaynak = "kod"
    return fn


def _cubuk_ikonsuz(x, y, w, h, degerler, mx, izgara, renk=None):
    """ikonlu_cubuk ile aynı geometri, eksen altında ikon yok (ikon cevabı ele vermesin diye)."""
    renk = renk or K.P["mavi"]; o = [K.rect(x, y, w, h, "#FFFFFF", sw=0.01)]
    gx, gy, gw, gh = x + w * 0.1, y + h * 0.05, w * 0.86, h * 0.72
    for i in range(izgara + 1):
        yy = gy + gh - gh * i / izgara; o.append(K.line(gx, yy, gx + gw, yy, sw=1.2, color=K.P["acik_gri"]))
    bw = gw / len(degerler)
    for i, d in enumerate(degerler):
        bh = gh * d / mx; o.append(K.rect(gx + i * bw + bw * 0.2, gy + gh - bh, bw * 0.6, bh, renk, sw=2))
    o.append(K.line(gx, gy, gx, gy + gh, sw=3)); o.append(K.line(gx, gy + gh, gx + gw, gy + gh, sw=3))
    return "".join(o)


def CUBUK(degerler, ikonlar, maks, izgara, adlar=None, baslik=None, alt_adlar=None):
    """ikonlar=None: eksen altında ikon çizilmez; alt_adlar: sütun adları eksenin altına yazılır."""
    def fn(yol):
        W, H = 1600, 1000; s = K.Sahne(W, H)
        top = 0.1 if baslik else 0
        top += 0.07   # en yüksek sütunun adı üst sınıra binmesin
        if ikonlar: s.ekle(K.ikonlu_cubuk(0, top * H, W, H * (1 - top), degerler, ikonlar, max_deger=maks, izgara=izgara))
        else: s.ekle(_cubuk_ikonsuz(0, top * H, W, H * (1 - top), degerler, maks, izgara))
        gy, gh = 0.05 * (1 - top) + top, 0.72 * (1 - top)
        ek = [kutu(0.0, gy + gh - gh * i / izgara - 0.03, 0.09, 0.06, str(int(maks * i / izgara)), maks=34) for i in range(izgara + 1)]
        n_ = len(degerler); bw = 0.86 / n_
        for i, a in enumerate(adlar or []):
            top_y = gy + gh - gh * degerler[i] / maks
            ek.append(kutu(0.1 + (i + 0.5) * bw - bw / 2, top_y - 0.075, bw, 0.07, a, kalin=True, maks=40))
        for i, a in enumerate(alt_adlar or []):
            ek.append(kutu(0.1 + i * bw, gy + gh + 0.03, bw, 0.11, a, kalin=True, maks=44))
        if baslik: ek.append(kutu(0.1, 0.0, 0.8, 0.09, baslik, kalin=True, maks=46))
        _sahne_png(s, yol, ek, W, H)
    fn.kaynak = "kod"
    return fn


def _sol_metin(yol, x, y, w, h, metin, punto):
    """Sola yaslı, üstten başlayan metin; ** ile çevrili satır kalın. Sığana kadar küçülür."""
    from PIL import Image, ImageDraw, ImageFont
    import etiketle as E
    im = Image.open(yol).convert("RGB"); d = ImageDraw.Draw(im); Wp, Hp = im.size
    X, Y, GW, GH = x * Wp, y * Hp, w * Wp, h * Hp
    fs = int(punto * Wp / 1600)
    while fs > 10:
        sat = []
        for par in metin.split("\n"):
            k = par.startswith("**") and par.endswith("**"); p = par.replace("**", "")
            f = ImageFont.truetype(E.FONT_B if k else E.FONT, fs)
            for s_ in E._sar(d, p, f, GW): sat.append((s_, f))
        if len(sat) * fs * 1.3 <= GH: break
        fs -= 2
    for i, (s_, f) in enumerate(sat):
        d.text((X, Y + i * fs * 1.3), s_, font=f, fill=E.RENK)
    im.save(yol, optimize=True)


def BELGE(baslik, satirlar, ikonlar=(), renk=None, kisi=None, W=1600, H=None, punto=50, hiza="sol"):
    """Duyuru/poster/kart/ders programı tarzı belge: renkli başlık bandı, ikonlar, metin satırları.
    satirlar: metin (\\n ile satır)."""
    n_ = sum(max(1, math.ceil(len(p) / 60)) for p in satirlar.split("\n"))
    H = H or max(520, int(250 + n_ * 72))
    def fn(yol):
        s = K.Sahne(W, H); Pr = K.P
        s.ekle(K.rect(24, 24, W - 48, H - 48, "#FFFDF6", rx=26, sw=4), K.rect(24, 24, W - 48, 150, renk or Pr["acik_sari"], rx=26, sw=4))
        sag = 0
        for i, a in enumerate(ikonlar):
            s.ekle(K.ikon(a)(W - 130 - i * 170, 99, 120)); sag += 1
        sol = 0.06
        if kisi:
            s.ekle(K.ikon(kisi + "_on_duz")(130, 99, 120)); sol = 0.16
        ek = [kutu(sol, 30 / H, 0.94 - sol - sag * 0.106, 140 / H, baslik, kalin=True, maks=60)]
        _sahne_png(s, yol, ek, W, H)
        _sol_metin(yol, 0.06, 190 / H, 0.88, (H - 230) / H, satirlar, punto)
    fn.kaynak = "kod"
    return fn


def TABLO(basliklar, satirlar, ikon_sutun=None, renk=None, W=1600, H=None, punto=40):
    """Hücreleri yazılı tablo (ders programı, anket, kayıt). ikon_sutun: ilk sütunda portre/ikon adları."""
    def fn(yol):
        n, m = len(satirlar) + 1, len(basliklar)
        HH = H or min(1100, 150 + 130 * n)
        s = K.Sahne(W, HH); Pr = K.P
        x0, y0, w, h = 30, 30, W - 60, HH - 60
        cw = w / m; ch = h / n
        s.ekle(K.rect(x0, y0, w, h, "#FFFFFF", rx=14, sw=3), K.rect(x0, y0, w, ch, renk or Pr["acik_mavi"], rx=14, sw=3))
        for i in range(1, m): s.ekle(K.line(x0 + i * cw, y0, x0 + i * cw, y0 + h, sw=2.5))
        for i in range(1, n): s.ekle(K.line(x0, y0 + i * ch, x0 + w, y0 + i * ch, sw=2.5))
        ek = [kutu((x0 + c * cw) / W, y0 / HH, cw / W, ch / HH, b, kalin=True, maks=punto) for c, b in enumerate(basliklar)]
        for r, sat in enumerate(satirlar):
            for c, v in enumerate(sat):
                if c == 0 and ikon_sutun:
                    s.ekle(K.ikon(ikon_sutun[r])(x0 + cw * 0.2, y0 + (r + 1.5) * ch, ch * 0.75))
                    ek.append(kutu((x0 + cw * 0.36) / W, (y0 + (r + 1) * ch) / HH, cw * 0.62 / W, ch / HH, v, kalin=True, maks=punto))
                elif v.startswith("!"):
                    ad, _, yazi = v[1:].partition(":")
                    s.ekle(K.ikon(ad)(x0 + (c + 0.5) * cw, y0 + (r + 1.5) * ch - (ch * 0.12 if yazi else 0), ch * (0.5 if yazi else 0.7)))
                    if yazi: ek.append(kutu((x0 + c * cw) / W, (y0 + (r + 1.72) * ch) / HH, cw / W, ch * 0.26 / HH, yazi, kalin=True, maks=punto))
                elif v.startswith("@"):
                    s.ekle(K.isaret(x0 + (c + 0.5) * cw, y0 + (r + 1.5) * ch, ch * 0.25, v[1:]))
                else:
                    ek.append(kutu((x0 + c * cw) / W, (y0 + (r + 1) * ch) / HH, cw / W, ch / HH, v, maks=punto))
        _sahne_png(s, yol, ek, W, HH)
    fn.kaynak = "kod"
    return fn


# ------------------------------------------------------------------ harf dizisi
def harf_dizisi(n, tohum):
    r = random.Random(tohum)
    while True:
        h = list("ABCD" * (n // 4) + "ABCD"[: n % 4]); r.shuffle(h)
        if all(not (h[i] == h[i - 1] == h[i - 2]) for i in range(2, n)) and h[0] != "A":
            return h


def _yerlestir(q, h):
    sec = [None] * 4; idx = "ABCD".index(h); sec[idx] = q["dogru"]
    bos = [j for j in range(4) if j != idx]; celd = {}
    for j, (t, n) in zip(bos, q["celd"]):
        sec[j] = t; celd["ABCD"[j]] = n
    RM = {"I": 1, "II": 2, "III": 3, "IV": 4, "I ve II": 12, "I ve III": 13, "II ve III": 23, "I, II ve III": 123,
          "I and II": 12, "I and III": 13, "II and III": 23, "I, II and III": 123, "Only I": 1, "Only II": 2, "Only III": 3}
    def deger(t):
        t = str(t).strip("() ")
        if t in RM: return RM[t]
        return int(t) if t.isdigit() else None
    if all(isinstance(x, str) and deger(x) is not None for x in sec):
        sira = sorted(range(4), key=lambda j: deger(sec[j]))
        eski = {"ABCD"[j]: (sec[j], celd.get("ABCD"[j])) for j in range(4)}
        sec = [sec[j] for j in sira]; yc = {}
        for k, j in enumerate(sira):
            if "ABCD"[j] == h: yh = "ABCD"[k]
            else: yc["ABCD"[k]] = eski["ABCD"[j]][1]
        h, celd = yh, yc
    return sec, h, celd


def _ardisik_duzelt(harfler):
    """Sıralama sonrası 3'lü tekrar varsa False."""
    return all(not (harfler[i] == harfler[i - 1] == harfler[i - 2]) for i in range(2, len(harfler)))


def kur(t, grup, ciz=True):
    assert len(S) == 20, (grup, len(S)); assert len(O) == 5, (grup, len(O))
    kod_kisa = {"Dinleme": "L", "Okuma": "R", "Sozcuk": "V", "DilBilgisi_Sesletim": "G", "Yazma": "W", "Konusma": "S"}[grup]
    ad = f"ENG.6.{t}_{grup}"
    out_dir = os.path.join(CIKTI, ad); gd = os.path.join(out_dir, "gorseller"); os.makedirs(gd, exist_ok=True)
    for kod in set(q["kod"] for q in S + O): assert kod in GRUP[grup], kod
    eksik = set(GRUP[grup]) - set(q["kod"] for q in S + O); assert not eksik, eksik
    # harf: sayısal sıralama sonrası da kural tutsun diye tohum dene
    for tohum in range(500):
        H = harf_dizisi(20, f"{ad}-{tohum}")
        son = [_yerlestir(q, h)[1] for q, h in zip(S, H)]
        if _ardisik_duzelt(son) and all(son.count(x) >= 4 for x in "ABCD"): break
    ts = []
    for i, (q, h) in enumerate(zip(S, H), 1):
        sec, hh, celd = _yerlestir(q, h)
        oc = f"ENG.6.{t}.{q['kod']}"
        d = dict(no=i, soru_kodu=f"ING6_T{t}{kod_kisa}_S{i:02d}", tip=q["kalip"], ogrenme_ciktisi=f"{oc} {oc_metin(t, q['kod'])}",
                 cikti_kodu=oc, beceri=q["beceri"], zorluk=q["z"], uyaran=q["uyaran"], uyaranlar=[], baglam=q["bag"], kok_tipi=q["kt"],
                 kok=q["kok"], secenekler=sec, cevap=hh, ilke=q["ilke"], veri=q["veri"], sonuc=q["sonuc"], celdiriciler=celd,
                 uzun_sikli=q["uzun"], surum=1)
        for k in ("belge", "tablo", "metin"):
            if q[k]: d[k] = q[k]
        if q["g"]:
            yol = os.path.join(gd, f"S{i:02d}.png")
            if ciz or not os.path.exists(yol): q["g"](yol)
            d["gorsel"] = f"gorseller/S{i:02d}.png"
            d["cizim"] = dict(tur=q["uyaran"], uretici="vektör kit (kütüphane parçası + kod)", kaynak=getattr(q["g"], "kaynak", "kod"),
                              tarif=q["tarif"], sizdirma="Görselde cevap yazmaz.", durum="cizildi")
        d["kaynak"] = f"Program {oc} · {oc_metin(t, q['kod'])} — dayanak"
        ts.append(d)
    os_ = []
    for i, o in enumerate(O, 1):
        oc = f"ENG.6.{t}.{o['kod']}"
        parts = []; top = 0
        for j, p in enumerate(o["parts"]):
            no = f"{i}.{j + 1}."; top += p["puan"]
            parts.append(dict(label="abcdef"[j], kok=p["kok"], beklenen=p["beklenen"], puan=p["puan"], oy_no=no,
                              puanlama=dict(tam=f"{no} TAM PUAN ({p['puan']} PUAN)", tam_cevap=p["beklenen"],
                                            kismi=(f"{no} KISMİ PUAN: {p['kismi']}" if p["kismi"] else None),
                                            sifir="Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır.")))
        d = dict(no=i, soru_kodu=f"ING6_OYSS_T{t}{kod_kisa}_{i:02d}", tur="açık uçlu", tip=o["tip"], ogrenme_ciktisi=f"{oc} {oc_metin(t, o['kod'])}",
                 cikti_kodu=oc, beceri=o["beceri"], zorluk=o["z"], uyaran=o["uyaran"] if o["g"] else "metin", uyaranlar=[], baglam=True,
                 kok_tipi="olumlu", kok=o["kok"], parts=parts, puan=top, ilke=o["ilke"], sonuc="Bkz. alt maddelerin beklenen yanıtları ve puanlama.", surum=1)
        if o["g"]:
            yol = os.path.join(gd, f"O{i:02d}.png")
            if ciz or not os.path.exists(yol): o["g"](yol)
            d["gorsel"] = f"gorseller/O{i:02d}.png"
            d["cizim"] = dict(tur=o["uyaran"], uretici="vektör kit (kütüphane parçası + kod)", kaynak=getattr(o["g"], "kaynak", "kod"),
                              tarif=o["tarif"], sizdirma="Görselde cevap yazmaz.", durum="cizildi")
        d["kaynak"] = f"Program {oc} · {oc_metin(t, o['kod'])} — dayanak"
        os_.append(d)
    ust = dict(kademe="ortaokul", ders="İngilizce", ders_kod="ingilizce", sinif=6, program="TYMM 2025 (Maarif)",
               tema=f"Theme {t}: {TEMA_AD[t]}", beceri_grubu=GRUP_AD[grup], ciktilar=[f"ENG.6.{t}.{k}" for k in GRUP[grup]])
    json.dump(dict(ust, baslik=f"Theme {t} · {TEMA_AD[t]} · {GRUP_AD[grup]} · Site Testi (20)", sinav_profili="site", sorular=ts),
              open(os.path.join(out_dir, "site.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(dict(ust, baslik=f"Theme {t} · {TEMA_AD[t]} · {GRUP_AD[grup]} · OYSS (5)", sinav_profili="ortak sınav", sorular=os_),
              open(os.path.join(out_dir, "oyss.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    gs = sum(1 for d in ts if "gorsel" in d); go = sum(1 for d in os_ if "gorsel" in d)
    print(f"{ad}: test {len(ts)} (görselli {gs}), OYSS {len(os_)} (görselli {go}), harf {''.join(d['cevap'] for d in ts)}")
    S.clear(); O.clear()
    return out_dir


_SP = {}
def _spec(kod):
    """Tema 1 havuz görselinin sahne tanımı (balon/bant/telefon yerleri için)."""
    if not _SP:
        for g in GRUP:
            yol = HAVUZ6 + f"ENG.6.1_{g}/sahneler.py"
            ns = {"__name__": "havuz", "__file__": yol}
            exec(open(yol, encoding="utf-8").read(), ns)
            for k, *_, sp in ns["G"]: _SP[k] = (g, sp)
    return _SP[kod]


def TB(kod, metinler=(), ek=(), numara=None):
    """Tema 1 havuz tabanı; metinler sırayla balonlara / panel bantlarına / telefon mesajlarına yazılır."""
    g, sp = _spec(kod)
    W, H = sp.get("_boyut", (1600, 1000))
    if "_boyut" not in sp and sp.get("tur") == "panel":
        W, H = (1600, 1200) if sp.get("satir", 1) == 2 else ((1800, 700) if sp["sutun"] >= 3 else (1600, 800))
    og = list(ek); m = list(metinler)
    if numara:   # ikon_izgara: sol üst sarı dairelere 1..n
        n, su = numara; sa = math.ceil(n / su); cw, ch = W / su, H / sa
        for i in range(n):
            r, c = divmod(i, su)
            og.append(kutu((c * cw + 16) / W, (r * ch + 16) / H, 40 / W, 40 / H, str(i + 1), kalin=True, maks=30, ic=0.0))
    if m:
        if sp.get("tur") == "panel":
            og.append(bant(sp["sutun"], sp["satir"], sp.get("bant", 0.12), m))
        elif sp.get("telefon"):
            x, y, w, h, yanlar = sp["telefon"][:5]; og.append(telefon(x, y, w, h, yanlar, m))
        else:
            for (x, y, w, h, *_), t in zip(sp.get("balon", []), m):
                og.append(balon(x, y, w, h, t))
    def fn(yol):
        etiketle(HAVUZ6 + f"ENG.6.1_{g}/{kod}.png", yol, og, taban_boyut=(W, H))
    fn.kaynak = "havuz:" + kod
    return fn


def TBY(kod, islemler, ek=(), numara=None):
    """Tema 1 havuz tabanındaki belge yer tutucularını (gri çizgi, boş başlık) gerçek metinle doldurur (yazi.uygula).
    numara=(n, sütun): ikon ızgarasında sol üst dairelere 1..n (TB ile aynı)."""
    g, sp = _spec(kod)
    ek = list(ek)
    if numara:
        W, H = sp.get("_boyut", (1600, 1000)); n, su = numara; sa = math.ceil(n / su); cw, ch = W / su, H / sa
        for i in range(n):
            r, c = divmod(i, su)
            ek.append(kutu((c * cw + 16) / W, (r * ch + 16) / H, 40 / W, 40 / H, str(i + 1), kalin=True, maks=30, ic=0.0))
    def fn(yol):
        Y.uygula(HAVUZ6 + f"ENG.6.1_{g}/{kod}.png", yol, islemler)
        if ek: etiketle(yol, yol, list(ek))
    fn.kaynak = "havuz:" + kod
    return fn


def TBX(kod, degis=None, ogeler=(), ek_ham=()):
    """Tema 1 havuz sahnesini sahne tanımından yeniden çizer; degis ile anahtarlar (nesneler, kisiler…) değiştirilir,
    ek_ham ile üstüne çizim eklenir (havada kalan nesneyi ele almak, levha/tabela eklemek için)."""
    g, sp = _spec(kod)
    sp = dict(sp); sp.update(degis or {})
    if ek_ham: sp["ham"] = list(sp.get("ham", [])) + list(ek_ham)
    W, H = sp.get("_boyut", (1600, 1000))
    if "_boyut" not in sp and sp.get("tur") == "panel":
        W, H = (1600, 1200) if sp.get("satir", 1) == 2 else ((1800, 700) if sp["sutun"] >= 3 else (1600, 800))
    f_ = SC(sp, list(ogeler), boyut=(W, H)); f_.kaynak = "havuz sahnesi + kod:" + kod
    return f_


def AFIS_SATIR(baslik, satirlar, punto=60):
    """Havuzdaki afis() düzeni (1200×1400): başlık bandı + 4 ikonlu satır."""
    return [("baslik", (0.08, 0.03, 0.84, 0.13), baslik, {"punto": 84})] + \
           [("metin", (0.29, 0.19 + i * 0.188 + 0.03, 0.6, 0.13), [t], {"punto": punto}) for i, t in enumerate(satirlar)]


# poz kütüphanede yoksa en yakın poza düş (uyarı ver)
from vektorkit.kutuphane import dizin as _dizin
_kisi0 = K.kisi
def _kisi_guvenli(ad, poz, x, y, h, ayna=False):
    d = _dizin()
    if f"{ad}_{poz}" not in d:
        yedek = {"on_konusan": "on_gosteren", "yan_gosteren": "yan_duz", "yan_egilmis": "yan_duz", "yan_telefon": "yan_duz",
                 "on_kollar_acik": "on_duz", "on_mutlu": "on_duz", "on_uzgun": "on_duz", "yan_kosan": "yan_yuruyen"}.get(poz, "on_duz" if poz.startswith("on") else "yan_duz")
        for p in (yedek, "on_gosteren", "yan_duz", "on_duz"):
            if f"{ad}_{p}" in d:
                print(f"  ! {ad}_{poz} yok → {ad}_{p}"); poz = p; break
    return _kisi0(ad, poz, x, y, h, ayna)
K.kisi = _kisi_guvenli
