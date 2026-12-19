"""İngilizce 5. sınıf (Maarif) · birim başına 20 test + 5 OYSS üretim çerçevesi.

Birim klasörü: /home/user/ing5/birimler/<BIRIM>/icerik.py  (T(...) ve O(...) çağrıları)
Çalıştır:  python3 -I /home/user/ing5/cerceve.py <BIRIM> [--pdf]
Çıktı: /home/user/ing5/cikti/ortaokul_ingilizce/5_sinif/<BIRIM>/{test,oyss}/sorular.json + gorseller/*.png (+ PDF'ler /home/user/ing5/pdf/)
"""
import sys, os, json, re, random, subprocess, math
sys.path.insert(0, "/mnt/project-files/gorseller/ingilizce/_ortak")
from etiketle import etiketle, balon, bant, telefon, kutu   # noqa
import ingkit as K
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yazi as Y   # gri yer tutucu yerine gerçek metin
import veri5 as V   # 2. aşama: veri taşıyan görseller

KOK = os.path.dirname(os.path.abspath(__file__))
CIKTI = os.environ.get("ING5_CIKTI") or os.path.join(KOK, "cikti")
PDF_KOK = os.environ.get("ING5_PDF") or os.path.join(KOK, "pdf")
HAVUZ = "/mnt/project-files/gorseller/ingilizce/5/"
OC_JSON = "/mnt/project-files/ortaokul/ingilizce/ogrenme_ciktilari.json"
TEMA_ICERIK = {
    1: "school life with people, places and rules at school; school clubs; countries; national days and celebrations",
    2: "classroom life with classroom rules and language; school subjects; timetables; classroom objects; days of the week; time",
    3: "personal life with basic body parts and physical features; clothes; daily routines and activities",
    4: "family life with family members’ routines; family members’ hobbies and activities",
}
GRUP = {"Dinleme": ["L1", "L2", "L3", "L4"], "Okuma": ["R1", "R2", "R3", "R4"], "Sozcuk": ["V1"],
        "DilBilgisi_Sesletim": ["G1", "P1"], "Yazma": ["W1", "W2", "W3", "W4", "W5", "W6"], "Konusma": ["S1", "S2", "S3", "S4", "S5", "S6"]}
GRUP_AD = {"Dinleme": "Dinleme (L1–L4)", "Okuma": "Okuma (R1–R4)", "Sozcuk": "Sözcük (V1)", "DilBilgisi_Sesletim": "Dil bilgisi ve sesletim (G1, P1)",
           "Yazma": "Yazma (W1–W6)", "Konusma": "Konuşma (S1–S6)"}
TEMA_AD = {1: "Theme 1 · School Life", 2: "Theme 2 · Classroom Life", 3: "Theme 3 · Personal Life", 4: "Theme 4 · Family Life"}


def oc_metin(kod):
    d = json.load(open(OC_JSON, encoding="utf-8"))[kod]["metin"]
    t = int(kod.split(".")[2])
    d = re.sub(r"“[^”]*”", "“" + TEMA_ICERIK[t] + "”", d)
    d = re.sub(r"^Studentscan", "Students can ", d)
    d = d.replace("Studentscanselectandusethetargetvocabularyofthecurrentcontentabout", "Students can select and use the target vocabulary of the current content about ")
    d = d.replace("Studentscanorganiseacontentfortheassignedwritingtaskonthecurrentcontent", "Students can organise a content for the assigned writing task on the current content ")
    d = d.replace("decision-makingprocessesanduseitinanappropriateandeffectivewaywhencommunicating", "decision-making processes and use it in an appropriate and effective way when communicating")
    d = d.replace("ontheassigned", "on the assigned").replace("contenton“", "content on “").replace("on“", "on “").replace("about“", "about “").replace("content“", "content “")
    d = d.replace("testing-comprehension", "reading-comprehension").replace("writing-comprehension", "reading-comprehension")
    return re.sub(r"\s+", " ", d).strip()


T_LIST, O_LIST = [], []


def T(kalip, z, oc, kok, dogru, celd, ilke, veri, sonuc, g=None, cizim="", uyaran="metin", beceri="", uzun=False,
      kt="olumlu", sutun=None, belge=None, tablo=None, bag=True, grafik=False, durum="cizildi", uretici=None):
    """Test sorusu. celd: [(metin, gerekçe)]×3. g: görsel üretici fn(yol) ya da None. oc: 'L2' gibi kısa kod."""
    assert len(celd) == 3
    T_LIST.append(dict(kalip=kalip, z=z, oc=oc, kok=kok, dogru=dogru, celd=celd, ilke=ilke, veri=veri, sonuc=sonuc, g=g, cizim=cizim,
                       uyaran=uyaran, beceri=beceri, uzun=uzun, kt=kt, sutun=sutun, belge=belge, tablo=tablo, bag=bag, grafik=grafik, durum=durum, uretici=uretici))


def O(z, oc, kok, parts, ilke, g=None, cizim="", uyaran="metin", beceri="", belge=None, tablo=None, durum="cizildi", uretici=None):
    """OYSS maddesi. parts: [(görev, beklenen, puan, kismi_ya_da_None)]; görev İngilizce emir kipinde."""
    O_LIST.append(dict(z=z, oc=oc, kok=kok, parts=parts, ilke=ilke, g=g, cizim=cizim, uyaran=uyaran, beceri=beceri, belge=belge, tablo=tablo, durum=durum, uretici=uretici))


# ------------------------------------------------------------------ görsel üreticiler
def _kucult(p, gen=1200):
    im = Image.open(p)
    if im.width > gen:
        im = im.convert("RGB").resize((gen, round(im.height * gen / im.width)), Image.LANCZOS)
    im.convert("P", palette=Image.ADAPTIVE, colors=256).save(p, optimize=True)


def _svg_png(spec, yol, W, H):
    K.ciz(spec, yol, W, H)
    if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
    return yol + ".png"


def sahne(spec, yazilar=(), W=1600, H=1000):
    """ingkit spec (bg, kisiler, nesneler, balon, telefon, takvim, ham, tur=panel ...) + oran koordinatlı metinler."""
    def fn(yol):
        p = _svg_png(spec, yol, W, H)
        etiketle(p, p, list(yazilar), taban_boyut=(W, H))
        return p
    return fn


def panel(paneller, sutun, satir, etiketler, W=1600, H=1000, bant_oran=0.14, yazilar=()):
    spec = dict(tur="panel", sutun=sutun, satir=satir, bant=bant_oran, paneller=paneller)
    return sahne(spec, [bant(sutun, satir, bant_oran, etiketler)] + list(yazilar), W, H)


def havuz(goreli, yazilar=()):
    """Görsel havuzundaki hazır PNG (ör. 'ENG.5.1_Dinleme/ING5_T1L_G05.png') + bindirme."""
    def fn(yol):
        p = yol + ".png"; etiketle(HAVUZ + goreli, p, list(yazilar)); return p
    return fn


def levha(x, y, w, h, renk="#FFFFFF"):
    """Sınıf duvarına asılı ahşap çerçeveli levha (ham katmanı için); yazı kutu() ile aynı oranlara yazılır."""
    return lambda W, H: (K.rect(x * W, y * H, w * W, h * H, K.P["ahsap"], rx=10, sw=3) +
                         K.rect(x * W + 12, y * H + 12, w * W - 24, h * H - 24, renk, rx=6, sw=2))


def orgu_sisi(x, y, boy=0.06):
    """Örgü şişleri (ham katmanı): (x, y) ellerin hemen üstü, çapraz iki şiş + uçlarında topuz. Oranlar tuvale göre."""
    def fn(W, H):
        o = []
        for dx in (-1, 1):
            x1, y1, x2, y2 = (x - dx * boy * 0.55) * W, (y - boy) * H, (x + dx * boy * 0.35) * W, (y + boy * 0.35) * H
            o.append(K.line(x1, y1, x2, y2, sw=6, color="#9AA3AD") + K.circle(x1, y1, 7, "#D9574F", sw=2))
        return "".join(o)
    return fn


def belgeli(goreli, islemler, yazilar=()):
    """Havuz görselindeki belge (afiş, kart, e-posta, mektup, pano) yer tutucularını gerçek metinle doldurur.
    islemler: yazi.uygula biçimi [("metin", alan, satirlar, {...}) | ("baslik", alan, yazi, {...}) | ("temizle", alan)]"""
    def fn(yol):
        p = yol + ".png"; Y.uygula(HAVUZ + goreli, p, islemler)
        if yazilar: etiketle(p, p, list(yazilar))
        return p
    return fn


def sohbet(sol, sag, mesajlar, renk=None, W=1600, H=1000):
    """Mesajlaşma ekranı. sol/sag: karakter adı (ali, elif, can, zeynep, emre, defne, ece, kerem, yusuf, ayse, anne, baba, nine, dede).
    mesajlar: [("sol"|"sag", metin)]"""
    def fn(yol):
        s = K.Sahne(W, H); P = K.P
        s.ekle(K.rect(20, 20, W - 40, H - 40, "#FFFFFF", rx=30, sw=4), K.rect(20, 20, W - 40, 130, renk or P["acik_mavi"], rx=30, sw=4))
        s.ekle(K.ikon(sol + "_on_duz")(110, 85, 100), K.ikon(sag + "_on_duz")(W - 110, 85, 100))
        n_ = len(mesajlar); alan = H - 200; bh = alan / n_ * 0.8; ek = []
        for i, (yan, m) in enumerate(mesajlar):
            y = 175 + i * alan / n_; bw = W * 0.66; x = 60 if yan == "sol" else W - 60 - bw
            s.ekle(K.rect(x, y, bw, bh, "#E6E8EB" if yan == "sol" else "#D3ECC9", rx=26, sw=2.5))
            ek.append(("kutu", x / W, y / H, bw / W, bh / H, m, False, None, 0.05, "s"))
        s.kaydet(yol)
        if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
        etiketle(yol + ".png", yol + ".png", ek)
        return yol + ".png"
    return fn


def cubuk(degerler, ikonlar, adlar, maks, izgara, baslik=None, W=1600, H=1000):
    """İkonlu sütun grafiği; y ekseni sayıları ve sütun üstünde adlar yazılır."""
    def fn(yol):
        s = K.Sahne(W, H)
        ust = 0.1   # en yüksek sütunun adı grafiğin üst sınırına binmesin diye üst boşluk
        s.ekle(K.ikonlu_cubuk(0, ust * H, W, H * (1 - ust), degerler, ikonlar, max_deger=maks, izgara=izgara))
        s.kaydet(yol)
        if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
        gy, gh = ust + 0.05 * (1 - ust), 0.72 * (1 - ust)
        ek = [kutu(0.0, gy + gh - gh * i / izgara - 0.03, 0.09, 0.06, str(int(maks * i / izgara)), maks=34) for i in range(izgara + 1)]
        bw = 0.86 / len(degerler)
        for i, a in enumerate(adlar):
            top_y = gy + gh - gh * degerler[i] / maks
            ek.append(kutu(0.1 + (i + 0.5) * bw - bw / 2, top_y - 0.075, bw, 0.07, a, kalin=True, maks=38))
        etiketle(yol + ".png", yol + ".png", ek)
        return yol + ".png"
    return fn


def pasta(degerler, ikonlar, W=1600, H=1000):
    def fn(yol):
        s = K.Sahne(W, H); s.ekle(K.pasta(800, 500, 330, degerler, ikonlar)); s.kaydet(yol)
        if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
        top = sum(degerler); a0 = -90; ek = []
        for d in degerler:
            a1 = a0 + 360 * d / top; am = math.radians((a0 + a1) / 2)
            cx, cy = 800 + 200 * math.cos(am), 500 + 200 * math.sin(am)
            ek.append(kutu(cx / 1600 - 0.05, cy / 1000 - 0.04, 0.1, 0.08, f"{round(100 * d / top)}%", kalin=True, maks=40))
            a0 = a1
        etiketle(yol + ".png", yol + ".png", ek)
        return yol + ".png"
    return fn


def program(izgara, gunler, satir_adlari, W=1600, H=1000):
    """Ders programı / haftalık plan: izgara[r][c] = ikon adı ya da None; gün başlıkları ve satır adları yazılır."""
    def fn(yol):
        s = K.Sahne(W, H); s.ekle(K.ders_programi(W, H, izgara)); s.kaydet(yol)
        if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
        sut = len(izgara[0]); sat = len(izgara); cw = 0.9 / (sut + 1); ch = 0.9 / (sat + 1)
        ek = [kutu(0.05 + (c + 1) * cw, 0.05, cw, ch, g, kalin=True, maks=40) for c, g in enumerate(gunler)]
        ek += [kutu(0.05, 0.05 + (r + 1) * ch, cw, ch, a, kalin=True, maks=36) for r, a in enumerate(satir_adlari)]
        etiketle(yol + ".png", yol + ".png", ek)
        return yol + ".png"
    return fn


def tablo_resim(kisiler, ikon_basliklar, dag, W=1600, H=1000):
    """Portre satırları × ikon sütunları tik/çarpı tablosu; portrelerin yanında ad yazılmaz (adlar kökte verilir) — ad etiketi için yazilar kullan."""
    return sahne(dict(ham=[lambda W_, H_: K.tablo_genel(W_, H_, kisiler, len(ikon_basliklar), dag, ikon_basliklar)]), (), W, H)


def saatler(liste, etiketler, W=1600, H=600):
    """Yan yana analog saatler: liste [(saat, dakika)], altında etiket (I, II… ya da ad)."""
    n = len(liste)
    def ham(W_, H_):
        return "".join(K.saat_kadran(W_ * (i + 0.5) / n, H_ * 0.42, min(W_ / n * 0.7, H_ * 0.66), s, d) for i, (s, d) in enumerate(liste))
    yz = [kutu(i / n, 0.8, 1 / n, 0.16, e, kalin=True, maks=44) for i, e in enumerate(etiketler)]
    return sahne(dict(ham=[ham]), yz, W, H)


def ikon_satiri(ikonlar, etiketler, W=1600, H=520, kutulu=True):
    """Yan yana ikon kartları ve altlarında etiket (görsel seçenek, sözcük eşleştirme)."""
    n = len(ikonlar)
    def ham(W_, H_):
        o = []
        for i, a in enumerate(ikonlar):
            cx = W_ * (i + 0.5) / n
            if kutulu: o.append(K.rect(cx - W_ / n * 0.45, H_ * 0.05, W_ / n * 0.9, H_ * 0.9, "#FFFFFF", rx=18, sw=3))
            o.append(K.ikon(a)(cx, H_ * 0.42, min(W_ / n * 0.6, H_ * 0.55)))
        return "".join(o)
    yz = [kutu(i / n + 0.01, 0.76, 1 / n - 0.02, 0.17, e, kalin=True, maks=44) for i, e in enumerate(etiketler)]
    return sahne(dict(ham=[ham]), yz, W, H)


# ------------------------------------------------------------------ harf dizisi
def harf_dizisi(n, tohum, sabit=None):
    """sabit: {indeks: harf} — Romen/sayı şıklı sorularda harf sıralamadan gelir (değiştirilemez)."""
    r = random.Random(tohum); sabit = sabit or {}
    for _ in range(200000):
        h = list("ABCD" * (n // 4)) + list("ABCD"[: n % 4]); r.shuffle(h)
        for i, v in sabit.items():
            j = next((k for k in range(n) if h[k] == v and k not in sabit), None)
            if j is not None: h[i], h[j] = h[j], h[i]
        if all(h[i] == v for i, v in sabit.items()) and all(not (h[i] == h[i - 1] == h[i - 2]) for i in range(2, n)): return h
    return h


def _kok_duzen(k):
    k = k.replace("<br>", "\n"); return re.sub(r"\n{3,}", "\n\n", k)


def _puanlama(oy, puan, beklenen, kismi):
    d = dict(tam=f"{oy} TAM PUAN ({puan} PUAN)", tam_cevap=beklenen, kismi=None,
             sifir="SIFIR PUAN: Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır.")
    if kismi: d["kismi"] = f"{oy} KISMİ PUAN: {kismi}"
    return d


def kur(birim, pdf=False):
    """birim: '5_T1_Dinleme' gibi."""
    T_LIST.clear(); O_LIST.clear()
    m = re.match(r"5_T(\d)_(\w+)$", birim); tema, grup = int(m.group(1)), m.group(2)
    kaynak_dir = os.path.join(KOK, "birimler", birim)
    exec(open(os.path.join(kaynak_dir, "icerik.py"), encoding="utf-8").read(), globals())
    kodlar = [f"ENG.5.{tema}.{c}" for c in GRUP[grup]]
    oc = {c: f"ENG.5.{tema}.{c} {oc_metin(f'ENG.5.{tema}.{c}')}" for c in GRUP[grup]}
    kisa = f"T{tema}{grup[:3].upper()}"
    cik = os.path.join(CIKTI, birim)
    hatalar = []
    # ---------------- test
    td = os.path.join(cik, "test"); gd = os.path.join(td, "gorseller"); os.makedirs(gd, exist_ok=True)
    for f_ in os.listdir(gd): os.remove(os.path.join(gd, f_))
    n = len(T_LIST)
    if n != 20: hatalar.append(f"test sayısı {n} (20 olmalı)")
    RM0 = {"I": 1, "II": 2, "III": 3, "IV": 4}
    def _dg(t):
        t = str(t).strip("() "); return RM0.get(t, int(t) if t.isdigit() else None)
    sabit = {}
    for i, q in enumerate(T_LIST):
        tum = [q["dogru"]] + [c[0] for c in q["celd"]]
        if all(isinstance(x, str) and _dg(x) is not None for x in tum):
            sabit[i] = "ABCD"[sorted(tum, key=_dg).index(q["dogru"])]
    harfler = harf_dizisi(n, birim, sabit)
    out = []
    for i, (q, h) in enumerate(zip(T_LIST, harfler), 1):
        if q["oc"] not in GRUP[grup]: hatalar.append(f"S{i}: ÖÇ {q['oc']} bu grupta yok")
        sec = [None] * 4; idx = "ABCD".index(h); sec[idx] = q["dogru"]; celd = {}
        for j, (t, ner) in zip([j for j in range(4) if j != idx], q["celd"]):
            sec[j] = t; celd["ABCD"[j]] = ner
        RM = {"I": 1, "II": 2, "III": 3, "IV": 4}
        def deger(t):
            t = str(t).strip("() "); return RM.get(t, int(t) if t.isdigit() else None)
        if all(isinstance(x, str) and deger(x) is not None for x in sec):
            sira = sorted(range(4), key=lambda j: deger(sec[j])); eski = {"ABCD"[j]: (sec[j], celd.get("ABCD"[j])) for j in range(4)}
            sec = [sec[j] for j in sira]; yc = {}
            for k_, j in enumerate(sira):
                if "ABCD"[j] == h: yh = "ABCD"[k_]
                else: yc["ABCD"[k_]] = eski["ABCD"[j]][1]
            h, celd = yh, yc
        if len(set(map(str, sec))) != 4: hatalar.append(f"S{i}: aynı şık iki kez")
        d = dict(no=i, soru_kodu=f"ING5_{kisa}_S{i:02d}", tip=q["kalip"], ogrenme_ciktisi=oc[q["oc"]], beceri=q["beceri"], zorluk=q["z"],
                 uyaran=q["uyaran"], uyaranlar=[], baglam=q["bag"], kok_tipi=q["kt"], kok=_kok_duzen(q["kok"]), secenekler=sec, cevap=h,
                 ilke=q["ilke"], veri=q["veri"], sonuc=q["sonuc"], celdiriciler=celd, uzun_sikli=q["uzun"], surum=1)
        for a, b in (("sutun", "secenek_sutun"), ("belge", "belge"), ("tablo", "tablo")):
            if q[a]: d[b] = q[a]
        if q["g"]:
            p = q["g"](os.path.join(gd, f"{i:02d}")); _kucult(p)
            d["gorsel"] = f"gorseller/{i:02d}.png"
            d["cizim"] = dict(tur=q["uyaran"], uretici=q.get("uretici") or "vektör kit (kütüphane parçası + kod)", tarif=q["cizim"], sizdirma="Görselde cevap yazmaz.", durum=q.get("durum") or "cizildi")
        d["kaynak"] = f"Program {oc[q['oc']].split(' ', 1)[0]} · {oc[q['oc']].split(' ', 1)[1]} — dayanak"
        out.append(d)
    # denetimler
    gorselli = sum(1 for d in out if d.get("gorsel"))
    if gorselli < 0.6 * n: hatalar.append(f"görsel oranı {gorselli}/{n} < %60")
    if not any(q["kalip"].startswith("K1") for q in T_LIST): hatalar.append("öncüllü (K1) yok")
    if not any(q["grafik"] for q in T_LIST): hatalar.append("grafikli soru yok")
    if not any(q["uzun"] for q in T_LIST): hatalar.append("uzun şıklı soru yok")
    if not any(q["bag"] for q in T_LIST): hatalar.append("bağlamlı soru yok")
    ol = sum(1 for q in T_LIST if q["kt"] != "olumlu" and "NOT" in q["kok"])
    if ol > 4: hatalar.append(f"olumsuz kök {ol} > 4")
    kal = {}
    for q in T_LIST: kal[q["kalip"].split()[0]] = kal.get(q["kalip"].split()[0], 0) + 1
    if len(kal) < 10: hatalar.append(f"farklı kalıp {len(kal)} < 10")
    if max(kal.values()) > 4: hatalar.append(f"bir kalıp %20'yi geçiyor: {kal}")
    hs = [d["cevap"] for d in out]
    if any(hs[i] == hs[i - 1] == hs[i - 2] for i in range(2, len(hs))): hatalar.append("aynı harf art arda 3")
    zor = {z: sum(1 for q in T_LIST if q["z"] == z) for z in ("kolay", "orta", "zor")}
    eksik_oc = [c for c in GRUP[grup] if not any(q["oc"] == c for q in T_LIST)]
    if eksik_oc: hatalar.append(f"testte işlenmeyen ÖÇ: {eksik_oc}")
    baslik = f"5. Sınıf · {TEMA_AD[tema]} · {GRUP_AD[grup]} · Site Testi (20)"
    json.dump(dict(kademe="ortaokul", ders="İngilizce", ders_kod="ingilizce", sinif=5, program="Maarif (2025)", tema=TEMA_AD[tema],
                   beceri_grubu=GRUP_AD[grup], ogrenme_ciktilari=kodlar, baslik=baslik, sinav_profili="site testi", sorular=out),
              open(os.path.join(td, "sorular.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # ---------------- OYSS
    od = os.path.join(cik, "oyss"); ogd = os.path.join(od, "gorseller"); os.makedirs(ogd, exist_ok=True)
    for f_ in os.listdir(ogd): os.remove(os.path.join(ogd, f_))
    if len(O_LIST) != 5: hatalar.append(f"OYSS sayısı {len(O_LIST)} (5 olmalı)")
    oo = []
    for i, q in enumerate(O_LIST, 1):
        parts = []
        for j, (gorev, bek, puan, kismi) in enumerate(q["parts"], 1):
            oy = f"{i}.{j}."
            parts.append(dict(label="abcdef"[j - 1], kok=f"**{gorev}**" if not gorev.startswith("**") else gorev, beklenen=bek, puan=puan, oy_no=oy,
                              puanlama=_puanlama(oy, puan, bek, kismi)))
        d = dict(no=i, soru_kodu=f"ING5_OYSS_{kisa}_{i:02d}", tur="açık uçlu", tip="OYSS (görselli)" if q["g"] else "OYSS",
                 ogrenme_ciktisi=oc[q["oc"]], beceri=q["beceri"], zorluk=q["z"], uyaran=q["uyaran"], uyaranlar=[], baglam=True, kok_tipi="olumlu",
                 kok=_kok_duzen(q["kok"]), parts=parts, puan=sum(p["puan"] for p in parts), ilke=q["ilke"],
                 sonuc="Bkz. alt maddelerin beklenen yanıtları ve puanlama.", surum=1)
        if q["belge"]: d["belge"] = q["belge"]
        if q["tablo"]: d["tablo"] = q["tablo"]
        if q["g"]:
            p = q["g"](os.path.join(ogd, f"{i:02d}")); _kucult(p)
            d["gorsel"] = f"gorseller/{i:02d}.png"
            d["cizim"] = dict(tur=q["uyaran"], uretici=q.get("uretici") or "vektör kit (kütüphane parçası + kod)", tarif=q["cizim"], sizdirma="Görselde cevap yazmaz.", durum=q.get("durum") or "cizildi")
        d["kaynak"] = f"Program {oc[q['oc']].split(' ', 1)[0]} · {oc[q['oc']].split(' ', 1)[1]} — dayanak"
        oo.append(d)
    og = sum(1 for d in oo if d.get("gorsel"))
    if og < 3: hatalar.append(f"OYSS görselli {og}/5 < 3")
    json.dump(dict(kademe="ortaokul", ders="İngilizce", ders_kod="ingilizce", sinif=5, program="Maarif (2025)", tema=TEMA_AD[tema],
                   beceri_grubu=GRUP_AD[grup], ogrenme_ciktilari=kodlar, baslik=f"5. Sınıf · {TEMA_AD[tema]} · {GRUP_AD[grup]} · OYSS (5)",
                   sinav_profili="ortak sınav", sorular=oo),
              open(os.path.join(od, "sorular.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{birim}: test {n} (görselli {gorselli}, zorluk {zor}, harf {''.join(hs)}, kalıp {len(kal)}), OYSS {len(oo)} (görselli {og})")
    if pdf:
        pd = os.path.join(PDF_KOK, birim); os.makedirs(pd, exist_ok=True)
        A = "/mnt/project-files/sayfa_duzeni/kod/a_duzeni.py"
        for ad, kl in (("Test", td), ("OYSS", od)):
            for coz in (False, True):
                o = os.path.join(pd, f"ING5_{birim}_{ad}_{'cozumlu' if coz else 'ogrenci'}.pdf")
                subprocess.run([sys.executable, A, os.path.join(kl, "sorular.json"), "-o", o] + (["--cozumlu"] if coz else []),
                               check=True, capture_output=True)
                mb = os.path.getsize(o) / 1e6
                print(f"  {os.path.basename(o)} {mb:.1f} MB" + ("  (!) 7 MB üstü" if mb > 7 else ""))
    if hatalar:
        print("DENETİM HATALARI:"); [print("  -", h) for h in hatalar]
    else:
        print("denetim: geçti")
    return hatalar


if __name__ == "__main__":
    kur(sys.argv[1], "--pdf" in sys.argv)
