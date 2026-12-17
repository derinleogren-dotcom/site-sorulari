"""İTA.8.3.x (3. ünite) soru havuzu aracı.
Soru yazımı: Q(...); görsel: G.<sablon>(...) -> Sahne; set kaydı: set_yaz(kazanim, set_no, sorular).
Görseller ink_ortak şablonlarından üretilir, soruya özgü yazı eklenir; PNG (site için) + bağlantılı SVG.
"""
import sys, os, json, math, re, collections, importlib.util
sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
import ink_ortak as IO
from ink_ortak import *  # noqa
from vektorkit import Sahne, P
from vektorkit.harita import Harita, SEHIR

KOK = "/mnt/project-files/ortaokul_havuz/inkilap"
GKOK = "/mnt/project-files/gorseller/inkilap/8"
OC = {}
for m in re.finditer(r"\| (İTA\.8\.\d\.\d) \| (.+?) \|", open(f"{KOK}/00_KAZANIM_LISTESI_VE_HAVUZ_ONERISI.md").read()):
    OC.setdefault(m.group(1), m.group(1) + " " + m.group(2).replace("’", "'").strip())

MANTIK = {"K1": "öncüllü", "K2": "tek doğru / en uygun", "K3": "olumsuz kök", "K4": "hesaplamalı (süre/tarih)",
          "K5": "çok sütunlu seçenek", "K6": "eşleştirme", "K7": "sıralama", "K8": "boşluk / eksik halka",
          "K9": "D/Y dizisi", "K10": "hata bulma", "K12": "dallanmış ağaç", "K13": "görüş / diyalog",
          "Tip3c": "ek bilgi gerekir", "Tip3d": "hatalı ifadeyi düzelt", "Tip3k": "kanıt / araştırma sorusu",
          "H1": "harita okuma", "S1": "söz / belge yorumu", "S2": "benzer durum (analoji)", "S3": "kodlama / tablo okuma"}

_cur = {}  # aktif set: klasör, kazanım

def Q(mantik, zorluk, uyaran, kok, sec, cevap, ilke, veri, sonuc, celd, kalip="", beceri="çıkarım", kok_tipi="olumlu",
      gorsel=None, baz=None, cizim=None, baglam=False, uzun=False, **ek):
    assert mantik in MANTIK, mantik
    assert len(sec) == 4 and cevap in "ABCD" and set(celd) == set("ABCD") - {cevap}, (kok[:60], cevap, celd.keys())
    q = dict(mantik=mantik, kalip=kalip, beceri=beceri, zorluk=zorluk, uyaran=uyaran, kok_tipi=kok_tipi, kok=kok,
             secenekler=sec, cevap=cevap, ilke=ilke, veri=veri, sonuc=sonuc, celdiriciler=dict(sorted(celd.items())),
             baglam=baglam, uzun_sikli=uzun, uyaranlar=[], surum=1)
    if gorsel is not None:
        q["gorsel_sahne"] = gorsel; q["baz_gorsel"] = baz
        q["cizim"] = cizim or dict(tur=baz or "şema", tarif="", sizdirma="Görselde cevap yazılı değil.", durum="cizildi",
                                   cizen="Claude (vektorkit/ink_ortak)")
    q.update(ek)
    return q

def tasi(q, hedef):
    L = "ABCD"; i, j = L.index(q["cevap"]), L.index(hedef)
    if i == j: return q
    s = q["secenekler"]
    if q.get("sira_sabit"): return q
    s[i], s[j] = s[j], s[i]
    c = q["celdiriciler"]; c[L[i]] = c.pop(L[j]); q["celdiriciler"] = dict(sorted(c.items()))
    q["sonuc"] = q["sonuc"].replace(f"Cevap {L[i]}.", f"Cevap {hedef}."); q["cevap"] = hedef
    return q

def set_yaz(kazanim, set_no, sorular, harf_dengele=True, png=1400):
    kk = kazanim.replace("İTA.", "ITA").replace(".", "")
    k = f"{KOK}/{kk}_havuz/setler/T{set_no:02d}"; os.makedirs(k + "/gorseller", exist_ok=True)
    if harf_dengele:  # sabit sıralı soruların harfini say, esnek soruları en az kullanılan harfe taşı
        sayim = collections.Counter(q["cevap"] for q in sorular if q.get("sira_sabit"))
        for i, q in enumerate(sorular):
            if q.get("sira_sabit"): continue
            hedef = min("ABCD", key=lambda L: (sayim[L], (ord(L) + i + set_no) % 4)); tasi(q, hedef); sayim[hedef] += 1
    for i, q in enumerate(sorular, 1):
        q["no"] = i; q["ogrenme_ciktisi"] = OC[kazanim]; q["kod"] = f"{kk}_T{set_no:02d}_{i:02d}"
        s = q.pop("gorsel_sahne", None)
        if s is not None:
            s.kaydet(f"{k}/gorseller/{i}", png_genislik=png); q["gorsel"] = f"gorseller/{i}.png"
    d = dict(kademe="ortaokul", ders="T.C. İnkılap Tarihi ve Atatürkçülük", ders_kod="inkilap", sinif=8, program="2018",
             baslik=f"{kazanim} · Site Testi {set_no:02d}", sinav_profili="LGS", kazanim=kazanim, set_no=set_no, sorular=sorular)
    json.dump(d, open(f"{k}/sorular.json", "w"), ensure_ascii=False, indent=1)
    rapor(d)
    return k

def rapor(d):
    qs = d["sorular"]; n = len(qs); C = collections.Counter
    mc = C(q["mantik"] for q in qs); gor = sum(1 for q in qs if q.get("gorsel"))
    kal = {"öncüllü": any(q["kok_tipi"] == "öncüllü" for q in qs), "bağlam": any(q["baglam"] for q in qs),
           "grafikli": any(q["uyaran"] == "grafik" for q in qs), "görselli": gor > 0, "uzun şıklı": any(q["uzun_sikli"] for q in qs)}
    sorun = [f"{m} %{100*v//n}" for m, v in mc.items() if v / n > 0.20] + [k for k, v in kal.items() if not v]
    if gor / n < 0.60: sorun.append(f"görsel %{100*gor//n}")
    print(f"{d['baslik']}: {n} soru · görsel {gor} (%{100*gor//n}) · mantık {len(mc)} {dict(mc)} · zorluk {dict(C(q['zorluk'] for q in qs))}"
          f" · harf {dict(sorted(C(q['cevap'] for q in qs).items()))} · {'SORUN: ' + ', '.join(sorun) if sorun else 'ok'}")

# ---------------- OYSS ----------------
def A(no_unused=None, zorluk="orta", kok="", parts=(), ilke="", uyaran="metin", gorsel=None, baz=None, **ek):
    """Açık uçlu OYSS maddesi. parts: [(etiket, soru, puan, beklenen)]."""
    p = [dict(label=a, kok=b, puan=c, beklenen=d) for a, b, c, d in parts]
    q = dict(tur="açık uçlu", zorluk=zorluk, uyaran=uyaran, kok_tipi="olumlu", kok=kok, parts=p, puan=sum(x["puan"] for x in p),
             beklenen=" ".join(f"{x['label']}) {x['beklenen']}" for x in p), ilke=ilke,
             sonuc=" ".join(f"{x['label']}) {x['beklenen'].split('(')[0].strip()}" for x in p), baglam=False, uyaranlar=[], surum=1)
    if gorsel is not None: q["gorsel_sahne"] = gorsel; q["baz_gorsel"] = baz
    q.update(ek); return q

def oyss_yaz(kazanim, set_no, maddeler, png=1400):
    kk = kazanim.replace("İTA.", "ITA").replace(".", "")
    k = f"{KOK}/{kk}_havuz/oyss/O{set_no:02d}"; os.makedirs(k + "/gorseller", exist_ok=True)
    for i, q in enumerate(maddeler, 1):
        q["no"] = i; q["ogrenme_ciktisi"] = OC[kazanim]; q["kod"] = f"{kk}_O{set_no:02d}_{i:02d}"
        s = q.pop("gorsel_sahne", None)
        if s is not None: s.kaydet(f"{k}/gorseller/{i}", png_genislik=png); q["gorsel"] = f"gorseller/{i}.png"
    d = dict(kademe="ortaokul", ders="T.C. İnkılap Tarihi ve Atatürkçülük", ders_kod="inkilap", sinif=8, program="2018",
             baslik=f"{kazanim} · OYSS Hazırlık {set_no:02d}", sinav_profili="ortak sınav", kazanim=kazanim, set_no=set_no, sorular=maddeler)
    json.dump(d, open(f"{k}/sorular.json", "w"), ensure_ascii=False, indent=1)
    g = sum(1 for q in maddeler if q.get("gorsel"))
    print(f"{d['baslik']}: {len(maddeler)} madde · görselli {g} · puan {[q['puan'] for q in maddeler]}")
    return k

# ---------------- Görsel şablonları (soruya özgü yazıyla) ----------------
ROMA = ["I", "II", "III", "IV", "V", "VI"]
def yazi2(x, y, w, h, metin, fs=40, renk="#1d2a33", kalin=False, hiza="orta"):
    """Kelime bölmeden kutuya sığdırır; sığmazsa fontu küçültür."""
    import textwrap
    while True:
        n = max(4, int(w / (fs * 0.53))); sat = []
        for par in str(metin).split("\n"): sat += textwrap.wrap(par, n, break_long_words=False) or [""]
        if (len(sat) * fs * 1.25 <= h and max(len(s) for s in sat) <= n) or fs <= 16: break
        fs -= 2
    lh = fs * 1.25; y0 = y + (h - len(sat) * lh) / 2 + fs * 0.9
    ax = {"orta": ("middle", x + w / 2), "sol": ("start", x + 8)}[hiza]
    fw = ' font-weight="bold"' if kalin else ""
    return "".join(f'<text x="{f(ax[1])}" y="{f(y0 + i * lh)}" text-anchor="{ax[0]}" font-family="Arial" font-size="{fs}"{fw} fill="{renk}">{s.replace("&", "&amp;").replace("<", "&lt;")}</text>' for i, s in enumerate(sat))
OL = 1.5  # baskıda okunurluk: sütun genişliğinde etiketler ≥ 8 pt olsun
def _dl(s, m, fs=40, kalin=False):
    for (x, y, w, h), t in zip(s.etiket_alanlari, m):
        if t: s.ekle(yazi2(x, y, w, h, t, fs * OL, kalin=kalin))
    return s
def _yz(x, y, w, h, m, fs=40, renk="#1d2a33", kalin=False, hiza="orta"): return yazi2(x, y, w, h, m, fs * OL, renk, kalin, hiza)

def _num_halkalar(s, merkezler, etiketler, r=40, fs=36):
    for (x, y), e in zip(merkezler, etiketler): s.ekle(halka_yazi(x, y, e, r, fs))
    return s

def kartlar(metinler, etiketler=None, fs=40, W=1600, H=None):
    n = len(metinler); H = H or (900 if n <= 4 else 1100)
    s = bos_kartlar(n, W, H); _dl(s, metinler, fs)
    cols = 2 if n <= 4 else 3; rows = math.ceil(n / cols)
    cw = (W - 60 * (cols + 1)) / cols; chh = (H - 50 * (rows + 1)) / rows
    mer = [(60 + (i % cols) * (cw + 60) + 70, 50 + (i // cols) * (chh + 50) + chh / 2) for i in range(n)]
    return _num_halkalar(s, mer, etiketler or ROMA[:n], 44, 34)

def akis(sebepler, sonuc, fs=38):
    s = yakinsak(len(sebepler)); return _dl(s, list(sebepler) + [sonuc], fs)

def dallan(olay, sonuclar, fs=38):
    s = iraksak(len(sonuclar)); return _dl(s, [olay] + list(sonuclar), fs)

def zaman(metinler, isaretli=None, fs=34, W=1600, H=700):
    return _dl(zaman_bos(len(metinler), W, H, isaretli), metinler, fs)

def kavram(merkez, dallar, fs=34):
    return _dl(bos_kavram(len(dallar)), list(dallar) + [merkez], fs)

def agac(kok, ikinci, ucuncu, fs=34):
    """Tanılayıcı D/Y ağacı (büyük kutulu). kok: 1 yargı · ikinci: [D kolu, Y kolu] · ucuncu: 4 yargı (a,b: sol kutunun D/Y; c,d: sağın).
    Alt kutuların D kolu tek, Y kolu çift numaralı çıkışa gider (1-8)."""
    W, H = 1600, 1300; s = Sahne(W, H)
    ys, bh = [30, 330, 650], [200, 220, 260]
    xs = [[W / 2], [W * 0.27, W * 0.73], [W * 0.125, W * 0.375, W * 0.625, W * 0.875]]
    bw = [720, 640, 370]
    for L in range(3):
        for j, x in enumerate(xs[L]):
            if L < 2:
                for k, x2 in enumerate(xs[L + 1][2 * j:2 * j + 2]):
                    s.ekle(ok_cizgi(x + (k * 2 - 1) * 80, ys[L] + bh[L], x2, ys[L + 1] - 6, KOYU, 5, 20))
                    mx, my = (x + (k * 2 - 1) * 80 + x2) / 2, (ys[L] + bh[L] + ys[L + 1]) / 2
                    s.ekle(halka_yazi(mx, my, "DY"[k], 34, 34))
            s.ekle(kutu(x - bw[L] / 2, ys[L], bw[L], bh[L], PAL[L], PAL_K[L], 20))
    for (x, y, w, h), m in zip([(xs[0][0] - bw[0] / 2, ys[0], bw[0], bh[0])] + [(x - bw[1] / 2, ys[1], bw[1], bh[1]) for x in xs[1]] +
                               [(x - bw[2] / 2, ys[2], bw[2], bh[2]) for x in xs[2]], [kok] + list(ikinci) + list(ucuncu)):
        s.ekle(_yz(x + 12, y + 10, w - 24, h - 20, m, fs))
    n = 0
    for x in xs[2]:
        for k, dx in enumerate((-85, 85)):
            n += 1; s.ekle(ok_cizgi(x + dx * 0.4, ys[2] + bh[2], x + dx, 1110, KOYU, 4, 18))
            s.ekle(_yz(x + dx * 0.7 - (40 if k == 0 else 0), 960, 40, 40, "DY"[k], 22, ANA, True))
            s.ekle(circle(x + dx, 1170, 52, PAL[n % 6], sw=4), _yz(x + dx - 40, 1140, 80, 60, str(n), 32, KOYU, True))
    return s

def tablo(baslik, satirlar, ikonlar=None, fs=34, W=1600, H=None):
    r, c = len(satirlar), len(baslik); H = H or min(1100, 170 * (r + 1) + 80)
    s = bos_tablo(r, c, W, H, ikonlar=ikonlar)
    bas = s.etiket_alanlari[:c]
    for (x, y, w, h), m in zip(bas, baslik): s.ekle(_yz(x, y, w, h, m, fs, renk="#FFFFFF", kalin=True))
    s.etiket_alanlari = s.etiket_alanlari[c:]
    _dl(s, [x for row in satirlar for x in row], fs)
    return s

def venn(sol_bas, sag_bas, sol, ortak, sag, fs=30):
    s = bos_venn(); W, H = 1600, 1000
    s.ekle(_yz(W * .12 - 145, 25, 290, 70, sol_bas, 32, kalin=True), _yz(W * .88 - 145, 25, 290, 70, sag_bas, 32, kalin=True))
    s.ekle(_yz(W * .135, H * .25, W * .235, H * .55, sol, fs), _yz(W * .395, H * .25, W * .21, H * .55, ortak, fs),
           _yz(W * .63, H * .25, W * .235, H * .55, sag, fs))
    return s

def eslestir(sol, sag, sol_et=None, sag_et=None, fs=34):
    n, m = len(sol), len(sag); s = bos_eslestir(n, m); _dl(s, list(sol) + list(sag), fs)
    W, H, bw, gap = 1600, 1000, 560, 30
    for col, k, x, et in ((0, n, 60, sol_et or [str(i + 1) for i in range(n)]), (1, m, W - 60 - bw, sag_et or list("abcdef"[:m]))):
        bh = (H - 80 - gap * (k - 1)) / k
        for i in range(k):
            y = 40 + i * (bh + gap); hx = x + 55 if col == 0 else x + bw - 55
            s.ekle(halka_yazi(hx, y + bh / 2, et[i], 34, 32))
    return s

AD = {"can": "Can", "elif": "Elif", "ali": "Ali", "zeynep": "Zeynep", "defne": "Defne", "emre": "Emre", "mert": "Mert", "ayse": "Ayşe"}
def ogrenciler(kisiler, metinler, fs=40, poz="on_duz", adlar=True):
    """Balonlu öğrenciler; adlar=True ise her öğrencinin yanında ad levhası (soruda adla anılıyorsa şart)."""
    s = _dl(ogrenciler_balonlu(kisiler, poz=poz), metinler, fs)
    if adlar:
        W, H = 1600, 1000; n = len(kisiler); ZY = H - 40; ch = H * 0.52
        for i, k in enumerate(kisiler):
            cx = W * (i + 0.5) / n; x, y = cx + 25, 348
            s.ekle(kutu(x, y, 190, 62, "#FFFFFF", KOYU, 14, 3), _yz(x + 6, y + 3, 178, 56, AD.get(k, k.title()), 36, KOYU, True))
    return s

def belge_(tur, metinler, fs=34):
    """tur: resmi [başlık, metin] · eski [metin] · gazete [manşet, alt başlık, metin] · telgraf [7 satır]."""
    return _dl(belge(tur=tur), metinler, fs)

def gazete(metinler, parca_adi="kale_surlari", fs=34, yukseklik=300):
    """Gazete sayfası; boş fotoğraf yeri yerine gravür havasında bir çizim (parça) konur."""
    g = belge_("gazete", metinler, fs)
    g.ekle(rect(172, 372, 483, 516, "#E8E2D4", sw=0), f'<path d="M172,640 L300,520 L420,600 L540,500 L655,590 V888 H172 Z" fill="#D2CBBB"/>',
           parca(parca_adi, 413, 860, yukseklik=yukseklik), rect(172, 372, 483, 516, "none", sw=3))
    return g

def merdiven_(metinler, isaretli=None, fs=28):
    return _dl(merdiven(len(metinler), isaretli=isaretli), metinler, fs)

def terazi_(sol, sag, egim=0, fs=30):
    return _dl(terazi(egim=egim), [sol, sag], fs)

def panel2(alt1, alt2, ic1=None, ic2=None, fs=46, ok=True):
    s, k = iki_panel(ok=ok); _dl(s, [alt1, alt2], 30)
    for (x, y, w, h), m in zip(k, (ic1, ic2)):
        if m: s.ekle(_yz(x + 30, y + 30, w - 60, h - 60, m, fs))
    return s

def panel3(altlar, icler, fs=40):
    s, k = uc_panel(); _dl(s, altlar, 28)
    for (x, y, w, h), m in zip(k, icler):
        if m: s.ekle(_yz(x + 25, y + 25, w - 50, h - 50, m, fs))
    return s

def madalya_(metinler, fs=30):
    return _dl(madalya(len(metinler)), metinler, fs)

def kapaklar(metinler, fs=30):
    return _dl(kitap_kapaklari(len(metinler)), metinler, fs)

def notlar(baslik, maddeler, fs=34, W=1600):
    """Numaralı not kâğıdı (K10 hata bulma): defter sayfası, numara halkaları."""
    n = len(maddeler); rh = 150; H = 160 + n * rh + 40; s = Sahne(W, H)
    s.ekle(kutu(40, 30, W - 80, H - 60, "#FFFDF5", KOYU, 22, 4))
    s.ekle(f'<path d="M40,52 Q40,30 62,30 H{W-62} Q{W-40},30 {W-40},52 V130 H40 Z" fill="{ACIK}"/>')
    s.ekle(_yz(80, 40, W - 160, 80, baslik, 40, KOYU, True))
    for i, m in enumerate(maddeler):
        y = 150 + i * rh
        s.ekle(f'<line x1="70" y1="{y+rh-8}" x2="{W-70}" y2="{y+rh-8}" stroke="#C7D3E0" stroke-width="3"/>')
        s.ekle(halka_yazi(120, y + rh / 2, ROMA[i] if n <= 6 else str(i + 1), 40, 30))
        s.ekle(_yz(185, y + 8, W - 270, rh - 24, m, fs, hiza="sol"))
    return s

def _ok_ciz(h, noktalar, renk, kesik, sw=8, bas=42, bosluk=62):
    """Harita oku: uç, hedefteki numara halkasının dışında kalsın diye son noktadan 'bosluk' px önce biter; belirgin ok başı."""
    pts = [h.xy(*p) for p in noktalar]
    (x1, y1), (x2, y2) = pts[-2], pts[-1]; a = math.atan2(y2 - y1, x2 - x1)
    L = math.hypot(x2 - x1, y2 - y1); k = min(bosluk, L * 0.4)
    x2, y2 = x2 - k * math.cos(a), y2 - k * math.sin(a); pts[-1] = (x2, y2)
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts[:-1]) + f" L{x2 - bas*0.6*math.cos(a):.1f},{y2 - bas*0.6*math.sin(a):.1f}"
    da = 'stroke-dasharray="18 12"' if kesik else ""
    h.ham(f'<path d="{d}" fill="none" stroke="{renk}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {da}/>')
    p1 = (x2 - bas * math.cos(a) + bas * .55 * math.sin(a), y2 - bas * math.sin(a) - bas * .55 * math.cos(a))
    p2 = (x2 - bas * math.cos(a) - bas * .55 * math.sin(a), y2 - bas * math.sin(a) + bas * .55 * math.cos(a))
    h.ham(f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{renk}" stroke="#fff" stroke-width="2"/>')

def harita(bbox, numaralar=(), oklar=(), noktalar=(), W=1600, alt_bant=0, bolgeler=(), yazilar=()):
    """numaralar: [(etiket, (lon, lat))]; oklar: [([(lon,lat),...], renk, kesik)]; bolgeler: [([(lon,lat)...], renk)];
    yazilar: [(metin, (lon,lat), fs)] — yalnız soru gerektiriyorsa (ör. deniz, şehir adı)."""
    h = Harita(bbox, W).kara()
    for pts, c in bolgeler: h.bolge(pts, c, opacity=0.45)
    for o in oklar:
        pts, renk, kesik = (o + (ANA, False))[:3] if isinstance(o, tuple) else (o, ANA, False)
        _ok_ciz(h, pts, renk, kesik)
    for p in noktalar: h.nokta(*p)
    for nn in numaralar:
        et, (lon, lat) = nn[0], nn[1]
        x, y = h.xy(lon, lat)
        if len(nn) > 2:  # şehir adı (halkanın sağında, beyaz kontur)
            for st in ('fill="#fff" stroke="#fff" stroke-width="8"', 'fill="#1d2a33"'):
                h.ham(f'<text x="{x+56:.1f}" y="{y+12:.1f}" font-family="Arial" font-weight="bold" font-size="34" {st}>{nn[2]}</text>')
        h.ham(halka_yazi(x, y, et, 46 if len(et) < 3 else 52, 42 if len(et) < 3 else 34))
    for m, (lon, lat), fs in yazilar:
        x, y = h.xy(lon, lat)
        for st in ('fill="#fff" stroke="#fff" stroke-width="7"', 'fill="#1d2a33"'):
            h.ham(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="{fs}" {st}>{m}</text>')
    return h.sahne(alt_bant)

def sahne(kazanim, fonk, halkalar=(), yazilar=()):
    """Görsel planındaki özel sahneyi (gorseller/inkilap/8/<kazanım>/sahneler.py) çağırır; halka/yazı ekler."""
    yol = f"{GKOK}/{kazanim}/sahneler.py"
    spec = importlib.util.spec_from_file_location("sah_" + kazanim.replace(".", ""), yol); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    s = getattr(mod, fonk)()
    for (x, y), e in halkalar: s.ekle(halka_yazi(x, y, e, 40, 34))
    for (x, y, w, h), m, fs in yazilar: s.ekle(kutu(x, y, w, h, "#FFFFFF", KOYU, 14, 3), _yz(x + 8, y + 6, w - 16, h - 12, m, fs))
    return s

def resim(kazanim, kod):
    """Hazır taban görseli (PNG) olduğu gibi kullan: Sahne sarmalayıcı (bağlantılı)."""
    from PIL import Image
    p = f"{GKOK}/{kazanim}/{kod}.png"; im = Image.open(p); W = 1600; H = round(im.height * W / im.width)
    s = Sahne(W, H, zemin=None)
    import base64, io
    b = io.BytesIO(); im.convert("RGB").resize((W, H)).save(b, "JPEG", quality=85)
    s.ekle(f'<image href="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}" x="0" y="0" width="{W}" height="{H}"/>')
    s._baz = p
    return s

# ---------------- Grafikler (veri grafiği: kendimiz çizeriz) ----------------
class _Grafik:
    def __init__(self, cizer): self.cizer = cizer
    def kaydet(self, yol, png_genislik=1400):
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        plt.rcParams["font.family"] = "DejaVu Sans"
        fig = self.cizer(plt); fig.savefig(yol + ".png", dpi=200, facecolor="white", bbox_inches="tight")
        fig.savefig(yol + ".svg", facecolor="white", bbox_inches="tight"); plt.close(fig)

def _eks(ax):
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    ax.set_axisbelow(True)

def cubuk(kategoriler, degerler, ybas="", xbas="", baslik="", renkler=None, yatay=False, deger_yaz=True, ylim=None, seri=None):
    """seri: [(ad, degerler)] verilirse gruplu çubuk."""
    def c(plt):
        fig, ax = plt.subplots(figsize=(7.2, 4.2))
        x = range(len(kategoriler))
        if seri:
            w = 0.8 / len(seri)
            for i, (ad, ds) in enumerate(seri):
                xs = [k - 0.4 + w * (i + .5) for k in x]
                b = ax.bar(xs, ds, w, label=ad, color=PAL_K[i % 6], edgecolor=KOYU, lw=.8)
                if deger_yaz: ax.bar_label(b, fontsize=9)
            ax.legend(frameon=False, fontsize=10)
        else:
            r = renkler or [PAL_K[i % 6] for i in x]
            b = (ax.barh if yatay else ax.bar)(list(x), degerler, color=r, edgecolor=KOYU, lw=.8, **({"height": .6} if yatay else {"width": .6}))
            if deger_yaz: ax.bar_label(b, fontsize=10, padding=2)
        (ax.set_yticks if yatay else ax.set_xticks)(list(x)); (ax.set_yticklabels if yatay else ax.set_xticklabels)(kategoriler, fontsize=10)
        if ylim: (ax.set_xlim if yatay else ax.set_ylim)(*ylim)
        ax.set_ylabel(ybas, fontsize=10); ax.set_xlabel(xbas, fontsize=10)
        if baslik: ax.set_title(baslik, fontsize=11, fontweight="bold", color=KOYU)
        ax.grid(axis="x" if yatay else "y", color="#DDD", lw=.7); _eks(ax); fig.tight_layout(); return fig
    return _Grafik(c)

def cizgi(xler, seriler, ybas="", xbas="", baslik="", ylim=None, deger_yaz=True):
    """seriler: [(ad, değerler)]"""
    def c(plt):
        fig, ax = plt.subplots(figsize=(7.2, 4.2))
        for i, (ad, ds) in enumerate(seriler):
            ax.plot(range(len(xler)), ds, marker="o", color=PAL_K[i % 6], lw=2.2, label=ad)
            if deger_yaz:
                for k, v in enumerate(ds): ax.annotate(str(v), (k, v), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=9)
        ax.set_xticks(range(len(xler))); ax.set_xticklabels(xler, fontsize=10)
        if ylim: ax.set_ylim(*ylim)
        if len(seriler) > 1: ax.legend(frameon=False, fontsize=10)
        ax.set_ylabel(ybas, fontsize=10); ax.set_xlabel(xbas, fontsize=10)
        if baslik: ax.set_title(baslik, fontsize=11, fontweight="bold", color=KOYU)
        ax.grid(axis="y", color="#DDD", lw=.7); _eks(ax); fig.tight_layout(); return fig
    return _Grafik(c)

def daire(etiketler, degerler, baslik="", yuzde=True):
    def c(plt):
        fig, ax = plt.subplots(figsize=(5.6, 4.4))
        ax.pie(degerler, labels=etiketler, colors=[PAL_K[i % 6] for i in range(len(degerler))], startangle=90, counterclock=False,
               autopct=(lambda p: f"%{p:.0f}") if yuzde else None, pctdistance=.7, textprops=dict(fontsize=10),
               wedgeprops=dict(edgecolor="white", linewidth=2))
        for t in ax.texts:
            if t.get_text().startswith("%"): t.set_color("white"); t.set_fontweight("bold")
        ax.set_aspect("equal")
        if baslik: ax.set_title(baslik, fontsize=11, fontweight="bold", color=KOYU)
        fig.tight_layout(); return fig
    return _Grafik(c)

# ---------------- Paket (kör çözüm) ----------------
def paket(kazanim, setler, yol):
    kk = kazanim.replace("İTA.", "ITA").replace(".", ""); out = [f"# Kör çözüm paketi · {kazanim}\n",
        "Her soruyu yalnız buradaki metin ve görselle çöz. Cevap: harf + tek cümle gerekçe; kusur varsa `sorun` alanı.\n"]
    for sn in setler:
        d = json.load(open(f"{KOK}/{kk}_havuz/setler/T{sn:02d}/sorular.json"))
        for q in d["sorular"]:
            out.append(f"\n## {q['kod']}\n")
            if q.get("gorsel"): out.append(f"Görsel: {KOK}/{kk}_havuz/setler/T{sn:02d}/{q['gorsel']}\n")
            out.append(q["kok"].replace("<b>", "**").replace("</b>", "**").replace("<u>", "_").replace("</u>", "_") + "\n")
            for L, s in zip("ABCD", q["secenekler"]): out.append(f"{L}) {s}")
    open(yol, "w").write("\n".join(out)); return yol

def gantt(kategoriler, araliklar, xticks, baslik="", xbas=""):
    """Zaman çubuğu: araliklar = [(başlangıç, bitiş)] ondalık yıl (1920.75 = Ekim 1920 civarı); xticks = [(değer, etiket)]."""
    def c(plt):
        fig, ax = plt.subplots(figsize=(7.2, 0.9 + 0.75 * len(kategoriler)))
        for i, (a, b) in enumerate(araliklar):
            ax.barh(i, b - a, left=a, height=0.5, color=PAL_K[i % 6], edgecolor=KOYU, lw=.8)
        ax.set_yticks(range(len(kategoriler))); ax.set_yticklabels(kategoriler, fontsize=10); ax.invert_yaxis()
        ax.set_xticks([v for v, _ in xticks]); ax.set_xticklabels([e for _, e in xticks], fontsize=9)
        ax.set_xlim(xticks[0][0], xticks[-1][0]); ax.grid(axis="x", color="#DDD", lw=.7); ax.set_xlabel(xbas, fontsize=10)
        if baslik: ax.set_title(baslik, fontsize=11, fontweight="bold", color=KOYU)
        _eks(ax); fig.tight_layout(); return fig
    return _Grafik(c)
