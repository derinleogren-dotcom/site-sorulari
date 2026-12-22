# Fen kazanım kurucu v2 (çeşitlendirme pilotu): python3 kur2.py <kazanim_klasoru>
# sorular.py içinde: KOD, AD, CIZ (kodla çizilen VERİ görselleri: tablo/grafik/şema), GEM (Gemini istemleri),
#   T (test listesi), O (OYSS listesi).
# Test sözlüğü: tip (soru mantığı), kalip, z (kolay/orta/zor), k (kök, **soru cümlesi** kalın),
#   s [doğru, ç1, ç2, ç3], cel [None, g1, g2, g3], coz (ayrıntılı çözüm), g (görsel anahtarı, isteğe bağlı), sira/dogru.
# OYSS sözlüğü: tip, z, k, p [(alt kök, beklenen, puan, kısmi puan ölçütü), ...], g.
# g: CIZ anahtarı ya da GEM anahtarı. GEM görseli PNG'si /mnt/project-files/gemini_kuyruk/fen/<KOD>_<anahtar>.png
#   ya da <klasör>/ham/<anahtar>.jpg adıyla gelince kullanılır; gelmeyene "hazırlanıyor" yer tutucusu basılır.
#   GEM değeri: (istem, [alt etiketler]). İstemler tek listede toplanır: istem_listesi.py.
# v3 (22.12.2026, soru-yazim-motoru §4-5): şık uzunluğu, çeldirici gerekçesi, çözüm uzunluğu ve OYSS görev
#   cümlesi de denetlenir. İsteğe bağlı alanlar: kurgu (KG1-KG18), islev (görselin işlevi), baglam (varsayılan True).
#   --denetle: yalnız denetler, dosya yazmaz. --pdfsiz: PDF basmaz.
# Kurallar (kurucu denetler, ihlalde durur):
#   - Her görsel anahtarı tek soruda kullanılır (test + OYSS birlikte).
#   - Kalın soru cümlesi en çok 2 kez, kökün ilk üç kelimesi en çok 2 kez tekrar eder.
#   - Hiçbir soru mantığı (tip) testin %20'sini geçmez; görselli oran >= %60.
import sys, os, json, random, importlib.util, re, collections, subprocess, shutil
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont
plt.rcParams["font.family"] = "DejaVu Sans"
d = os.path.abspath(sys.argv[1]); spec = importlib.util.spec_from_file_location("s", os.path.join(d, "sorular.py"))
S = importlib.util.module_from_spec(spec); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); spec.loader.exec_module(S)
GQ = "/mnt/project-files/gemini_kuyruk/fen"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
L = "ABCD"; G = os.path.join(d, "gorseller"); os.makedirs(G, exist_ok=True)
CIZ = getattr(S, "CIZ", {}); GEM = getattr(S, "GEM", {})
hata = []

# ---- denetim
kul = collections.Counter(x["g"] for x in S.T + S.O if x.get("g"))
for k, c in kul.items():
    if c > 1: hata.append(f"görsel {k} {c} soruda kullanılmış")
    if k not in CIZ and k not in GEM: hata.append(f"görsel {k} tanımsız")
def soru_cumlesi(k): return re.sub(r"[^\wçğıöşüÇĞİÖŞÜ ]", "", (re.findall(r"\*\*(.+?)\*\*", k, re.S) or [""])[-1]).lower().strip()
def acilis(k): return " ".join(re.sub(r"\*\*.*", "", k, flags=re.S).split()[:3]).lower()
for ad, f in (("soru cümlesi", soru_cumlesi), ("açılış", acilis)):
    for s, c in collections.Counter(f(x["k"]) for x in S.T + S.O).items():
        if s and c > 2: hata.append(f"{ad} {c} kez: «{s}»")
tip = collections.Counter(x["tip"] for x in S.T)
for t, c in tip.items():
    if c > 0.2 * len(S.T): hata.append(f"mantık {t} %{100*c//len(S.T)}")
gor = sum(1 for x in S.T if x.get("g"))
if gor < 0.6 * len(S.T): hata.append(f"görselli oran %{100*gor//len(S.T)}")
for i, x in enumerate(S.T, 1):
    if len(x["s"]) != 4 or len(set(x["s"])) != 4: hata.append(f"T{i} şık sayısı/tekrar")
def duz(s): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>|\*\*|__", " ", str(s or ""))).strip()
EMIR = re.compile(r"\w+(?:ınız|iniz|unuz|ünüz)\b", re.I)
for i, x in enumerate(S.T, 1):
    s = [duz(v) for v in x["s"]]; di = x["s"].index(x["dogru"]) if x.get("sira") else 0
    kal = max(len(v) for j, v in enumerate(s) if j != di)
    if len(s[di]) > 25 and len(s[di]) > 1.5 * kal: hata.append(f"T{i} doğru şık belirgin uzun ({len(s[di])}/{kal})")
    c = [duz(v).lower() for j, v in enumerate(x["cel"]) if j != di]
    if any(len(v.split()) < 4 for v in c) or len(set(c)) < 3: hata.append(f"T{i} çeldirici gerekçesi eksik, kısa ya da aynı")
    if len(duz(x["coz"]).split()) < 15: hata.append(f"T{i} çözüm kısa")
    if " ".join(re.findall(r"\*\*(.+?)\*\*", x["k"], re.S)).count("?") > 1: hata.append(f"T{i} kökte birden çok soru")
    if x.get("baglam", True) and len(duz(x["k"]).split()) < 18: hata.append(f"T{i} bağlam çok kısa (doğrudan soruysa baglam=False, sette en çok %10)")
if sum(1 for x in S.T if not x.get("baglam", True)) > .1 * len(S.T): hata.append("bağlamsız soru %10'u aşıyor")
for i, x in enumerate(S.O, 1):
    for j, p in enumerate(x["p"], 1):
        k = duz(p[0]); e = len(EMIR.findall(k))
        if not e: hata.append(f"O{i}.{j} görev cümlesi emir kipinde değil")
        if e > 2 or k.count("?") > 1: hata.append(f"O{i}.{j} ikiden çok görev")
if "--denetle" in sys.argv:
    print(S.KOD, "TEMİZ" if not hata else "HATA:\n  " + "\n  ".join(hata)); sys.exit(bool(hata))
if hata and "--zorla" not in sys.argv:
    print("DENETİM HATASI:\n  " + "\n  ".join(hata)); sys.exit(1)

# ---- görseller
def yer_tutucu(p, kod, istem):
    im = Image.new("RGB", (1400, 700), "#f7f7f7"); dr = ImageDraw.Draw(im)
    dr.rectangle([8, 8, 1391, 691], outline="#9e9e9e", width=4)
    dr.text((40, 40), f"Görsel hazırlanıyor (Gemini): {kod}", font=ImageFont.truetype(FB, 40), fill="#555")
    sat, s = [], ""
    for w in istem.split():
        if len(s) + len(w) > 70: sat.append(s); s = ""
        s += w + " "
    sat.append(s)
    for i, t in enumerate(sat[:12]): dr.text((40, 120 + i * 42), t, font=ImageFont.truetype(FN, 28), fill="#777")
    im.save(p)
def kirp(im):  # dıştaki beyaz boşluğu at (üretilen görsellerde pay çok değişiyor)
    from PIL import ImageChops
    b = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 24 else 0).getbbox()
    if not b: return im
    m = 14; return im.crop((max(0, b[0] - m), max(0, b[1] - m), min(im.width, b[2] + m), min(im.height, b[3] + m)))
def bos_bant(im):  # panellerin altında bırakılmış boş etiket bandı: (üst, alt) ya da None
    import numpy as np
    a = np.asarray(im.convert("L")); W = a.shape[1]; dolu = (a < 232).mean(axis=1) > .02  # dikey çerçeve çizgileri sayılmaz
    y = im.height - 1
    while y > 0 and (not dolu[y] or (a[y] < 232).mean() > .6) and im.height - y < 40: y -= 1
    alt = y
    while y > 0 and not dolu[y]: y -= 1
    return (y, alt) if 50 <= alt - y <= .3 * im.height else None
def izgara_mi(src, et, istem, im):  # 2x2 panel: alt şeritteki dört etiket yanlış panele düşer, etiket panelin köşesine yazılır
    return len(et) == 4 and src.endswith(".jpg") and im.width / im.height < 2.1 and re.search(r"2 ?[x×] ?2|2-by-2|two[- ]by[- ]two", istem, re.I)
def etiketle(src, et, p, istem=""):
    im = kirp(Image.open(src).convert("RGB")); W = 1400; im = im.resize((W, int(im.height * W / im.width)))
    if et and izgara_mi(src, et, istem, im):
        dr = ImageDraw.Draw(im); f = ImageFont.truetype(FB, 40)
        for i, t in enumerate(et):
            x, y = (i % 2) * W // 2 + 22, (i // 2) * im.height // 2 + 22; g = max(60, dr.textlength(t, font=f) + 28)
            dr.rounded_rectangle((x, y, x + g, y + 60), 30, fill="white", outline="#222", width=3); dr.text((x + g / 2, y + 30), t, font=f, fill="#222", anchor="mm")
    elif et:
        n = len(et); h = 90; f = ImageFont.truetype(FB, 44); bant = bos_bant(im)
        while max(ImageDraw.Draw(im).textlength(t, font=f) for t in et) > W / n - 20 and f.size > 26: f = ImageFont.truetype(FB, f.size - 2)
        if bant: y0 = (bant[0] + bant[1]) / 2 - f.size * .6
        else:
            y0 = im.height + 18; yeni = Image.new("RGB", (W, im.height + h), "white"); yeni.paste(im, (0, 0)); im = yeni
        dr = ImageDraw.Draw(im)
        for i, t in enumerate(et):
            cx = W * (i + .5) / n; dr.text((cx - dr.textlength(t, font=f) / 2, y0), t, font=f, fill="#222")
    im.save(p)
def ham(ad):
    y = [f"{d}/ham/{ad}.jpg", f"{d}/ham/{ad}.png"] + [f"{GQ}/{S.KOD}_{ad}.{e}" for e in ("png", "jpeg", "jpg")]
    return next((p for p in y if os.path.exists(p)), None)
def ciz(ad):
    p = f"{G}/{ad}.png"
    if ad in GEM:
        istem, et = GEM[ad] if isinstance(GEM[ad], tuple) else (GEM[ad], [])
        kod = f"{S.KOD}_{ad}"; png = ham(ad)
        etiketle(png, et, p, istem) if png else yer_tutucu(p, kod, istem)
    else:
        c = CIZ[ad]; fn, gen = c if isinstance(c, tuple) else (c, (5, 3))
        fig, ax = plt.subplots(figsize=gen); fn(ax); fig.tight_layout(); fig.savefig(p, dpi=200); plt.close(fig)
    return f"gorseller/{ad}.png"

# ---- harf dağılımı (5-7 kur.py ile aynı)
def harfler(n, seed, sabit={}):
    r = random.Random(seed)
    while True:
        h = list("ABCD" * (n // 4 + 1))[:n]
        for v in sabit.values(): h.remove(v)
        r.shuffle(h)
        for i in sorted(sabit): h.insert(i, sabit[i])
        if all(not (h[i] == h[i - 1] == h[i - 2]) for i in range(2, n)): return h
T = []; H = harfler(len(S.T), S.KOD, {i: L[x["s"].index(x["dogru"])] for i, x in enumerate(S.T) if x.get("sira")})
for i, (x, h) in enumerate(zip(S.T, H), 1):
    s = x["s"]
    if x.get("sira"): h = L[s.index(x["dogru"])]; sec = s
    else:
        sec = [None] * 4; sec[L.index(h)] = s[0]; kal = iter(s[1:])
        for j in range(4):
            if sec[j] is None: sec[j] = next(kal)
    cel = {L[j]: x["cel"][s.index(t)] for j, t in enumerate(sec) if L[j] != h}
    if not hasattr(S, "_harf_duzelt") and not x.get("sira"):  # kaynakta harf = x["s"] sırası; çıktıdaki harfe çevir
        es = {L[k]: L[sec.index(t)] for k, t in enumerate(s)}
        rx = re.compile(r"\b([ABCD])\b(?=(?:\)?(?:,| ve| ile| veya) [ABCD]\b)*\)? (?:seçene|şık))")
        x = dict(x, coz=rx.sub(lambda m: es[m.group(1)], x["coz"])); cel = {k: (rx.sub(lambda m: es[m.group(1)], v) if v else v) for k, v in cel.items()}
    q = dict(no=i, kazanim=S.KOD, kaynak="özgün (FeWrite, Maarif tarzı, v2)", kalip=x["kalip"], tip=x["tip"], zorluk=x["z"],
             baglam=x.get("baglam", True), kok=x["k"], secenekler=sec, cevap=h, cozum=x["coz"], celdiriciler=cel)
    if x.get("kurgu"): q["kurgu"] = x["kurgu"]
    if x.get("g"): q["gorsel"] = ciz(x["g"])
    if x.get("islev"): q["gorsel_islev"] = x["islev"]
    T.append(q)
O = []
for i, x in enumerate(S.O, 1):
    parts = []
    for j, p in enumerate(x["p"]):
        parts.append(dict(label="abcd"[j], kok=p[0], beklenen=p[1], puan=p[2], oy_no=f"{i}.{j+1}.", puanlama=dict(
            tam=f"{i}.{j+1}. TAM PUAN ({p[2]} PUAN)", tam_cevap=p[1], kismi=p[3],
            sifir="Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır.")))
    q = dict(no=i, kazanim=S.KOD, kaynak="özgün (FeWrite, OYSS tarzı, v2)", tur="açık uçlu", tip=x["tip"], zorluk=x["z"], kok=x["k"], parts=parts)
    if x.get("g"): q["gorsel"] = ciz(x["g"])
    O.append(q)
for f in os.listdir(G):
    if f[:-4] not in kul: os.remove(os.path.join(G, f))
meta = dict(kademe="ortaokul", ders="Fen Bilimleri", ders_kod="fen", sinif=int(re.search(r"\.(\d)\.", S.KOD).group(1)), kazanim=S.KOD, ad=S.AD)
json.dump(dict(meta, sorular=T), open(f"{d}/site.json", "w"), ensure_ascii=False, indent=1)
json.dump(dict(meta, sorular=O), open(f"{d}/oyss.json", "w"), ensure_ascii=False, indent=1)
gem_bek = [k for k in kul if k in GEM and not ham(k)]
print(S.KOD, "test", len(T), "oyss", len(O), "görselli %", round(100 * gor / len(T)), "| kodla", sum(1 for k in kul if k in CIZ),
      "gemini", sum(1 for k in kul if k in GEM), "(bekleyen", len(gem_bek), ") | harf", collections.Counter(q["cevap"] for q in T),
      "| zorluk", collections.Counter(q["zorluk"] for q in T), "| kalıp", collections.Counter(q["kalip"] for q in T), "| mantık sayısı", len(tip))
if hata: print("UYARI (zorla):", hata)
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "a_duzeni_puanlama.py")
if "--pdfsiz" not in sys.argv and (os.path.exists(os.path.join(os.path.dirname(A), "fonts")) or os.path.exists("/tmp/ad/fonts")):
    if not os.path.exists(os.path.join(os.path.dirname(A), "fonts")): A = "/tmp/ad/a_duzeni_puanlama.py"
    for src, arg, out in (("site.json", [], "ogrenci.pdf"), ("site.json", ["--cozumlu"], "cozumlu.pdf"), ("oyss.json", ["--cozumlu"], "oyss_cozumlu.pdf")):
        subprocess.run([sys.executable, A, f"{d}/{src}", *arg, "-o", f"{d}/{out}"], check=True, capture_output=True)
    print("PDF: ogrenci.pdf, cozumlu.pdf, oyss_cozumlu.pdf")
