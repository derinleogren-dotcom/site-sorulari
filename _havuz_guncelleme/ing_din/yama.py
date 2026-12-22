#!/usr/bin/env python3
"""İngilizce ve Din 5-8 havuzu · soru güncelleme aracı (soru-yazim-motoru 2.0, §10).

yamalar/<hat>_<birim>.py dosyasındaki kararları ilgili sorular.json dosyalarına işler ve denetler.
  hat: i5 i6 i7 i8 (İngilizce), d5 d6 d7 d8 (Din).  Örnek: yamalar/i8_E8.1.L1.py, yamalar/d8_8.2.1.py

  python3 yama.py oku i8 E8.1.L1            soruları okunur biçimde yazar (yalnız okur)
  python3 yama.py sina i8 E8.1.L1           yamayı denetler, görselleri /tmp/yama/<hat>_<birim>/ altına çizer
  python3 yama.py yaz i8 E8.1.L1            havuza işler (tekrar çalıştırılabilir; taban her zaman TABAN commit'i)
  python3 yama.py pafta i8 E8.1.L1          yeni görselleri tek resimde toplar
  python3 yama.py istem                     bütün yamalardaki Gemini istemlerini tek listede toplar

Yama dosyası T (test) ve O (OYSS) sözlüklerini taşır: {no: dict(...)}; okunup bırakılanlar BT, BO listesindedir.
  karar="onar"|"yenile", kurgu="KG8", baglam_alani="...", neden="..."
  kok, ilke, veri, sonuc, zorluk, uyaran, gorsel_islev  → doğrudan yazılır
  **sec("B", dogru, [(celdirici, gerekce) x3])          → şıklar, cevap, çeldirici gerekçeleri
  g=lambda yol: ...   yeni görsel (yol'a yazar)          gorsel=None → görseli kaldır
  parts=[(gorev, beklenen, puan, (kismi_puan, kismi_metin) | None), ...]
  istem="..."         Gemini/ChatGPT sahnesi (İngilizce); gelene kadar soru eldeki görselle çözülebilir kalmalı
"""
import sys, os, json, re, glob, subprocess, importlib.util, collections, contextlib, io
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(B, "..", ".."))
TABAN = "6fd9a1db"
KG = {f"KG{i}" for i in range(1, 40)}
SIFIR = "Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır."


def yollar(hat, birim):
    d, s = hat[0], hat[1]
    if d == "d": k = f"ortaokul_din/{s}/{birim}"; return {"T": k + "/test/sorular.json", "O": k + "/oyss/sorular.json"}
    if s == "8": k = f"ortaokul/ingilizce/8/{birim}"; return {"T": k + "/Test/sorular.json", "O": k + "/OYSS/sorular.json"}
    k = f"ortaokul_ingilizce/{s}_sinif/{birim}"
    a = {"T": k + "/site.json", "O": k + "/oyss.json"}
    if os.path.exists(os.path.join(R, a["T"])): return a
    js = sorted(glob.glob(os.path.join(R, k, "**", "*.json"), recursive=True))
    return {"T": next(os.path.relpath(j, R) for j in js if "oyss" not in j.lower()), "O": next(os.path.relpath(j, R) for j in js if "oyss" in j.lower())}


def birimler(hat):
    d, s = hat[0], hat[1]
    k = f"ortaokul_din/{s}" if d == "d" else "ortaokul/ingilizce/8" if s == "8" else f"ortaokul_ingilizce/{s}_sinif"
    return [x for x in sorted(os.listdir(os.path.join(R, k))) if not x.startswith("_") and os.path.isdir(os.path.join(R, k, x))]


def taban(yol):
    r = subprocess.run(["git", "show", f"{TABAN}:{yol}"], cwd=R, capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def sec(harf, dogru, celd):
    i = "ABCD".index(harf); s = [None] * 4; s[i] = dogru; cd = {}
    for k, (m, g) in zip([k for k in range(4) if k != i], celd): s[k] = m; cd["ABCD"[k]] = g
    return dict(secenekler=s, cevap=harf, celdiriciler=cd)


def kitler(hat):
    """Yama dosyasının ad alanına çizim kitini koyar."""
    sys.path.insert(0, B); import sahne
    ns = {"sec": sec, "S": sahne.S, "balon": sahne.balon, "etiket": sahne.etiket, "saat": sahne.saat}
    if hat[0] == "d":
        sys.path[:0] = ["/mnt/project-files/ortaokul_din/havuz/_betikler", "/mnt/project-files/ortaokul_din/havuz/_betikler/q"]
        import cizer, ayet
        ns["C"] = cizer; ns["AYET"] = ayet
        ns["svgyaz"] = lambda yol, s: open(yol, "w", encoding="utf-8").write(s)
    else:
        sys.path[:0] = [os.path.join(R, "ortaokul/ingilizce/8/_onarim"), os.path.join(R, "ortaokul_ingilizce/7_sinif/_onarim")]
        import kart8, f2kit
        ns["F"] = f2kit                                     # F.tablo(yol, ...), F.belge(yol, ...)
        class Kart:                                         # K8.telefon(yol, ...) : kart8'in (GD, n, ...) imzasını yol'a çevirir
            def __getattr__(self, ad):
                fn = getattr(kart8, ad)
                return lambda yol, *a, **k: fn(os.path.dirname(yol), os.path.basename(yol), *a, **k)
        ns["K8"] = Kart()
        asil = getattr(kart8.avatar, "asil", kart8.avatar)
        def portre(ad, cx, cy, d, zemin=None):              # kart8.avatar çocukların başını gözden kesiyor
            if ad is None or ad.startswith("ikon:"): return asil(ad, cx, cy, d, zemin)
            c = f"por_{ad}_{int(cx)}_{int(cy)}"
            return (f2kit.circle(cx, cy, d / 2, zemin or f2kit.P["acik_sari"], sw=2.5) + f'<clipPath id="{c}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{d / 2 - 2:.1f}"/></clipPath><g clip-path="url(#{c})">'
                    + f2kit.K.kisi(ad, "on_duz", cx, cy + d * 1.62, d * 2.02) + "</g>" + f2kit.circle(cx, cy, d / 2, "none", sw=2.5))
        portre.asil = asil; kart8.avatar = portre
    return ns


def yama_yukle(hat, birim):
    f = os.path.join(B, "yamalar", f"{hat}_{birim}.py")
    ns = kitler(hat); exec(compile(open(f, encoding="utf-8").read(), f, "exec"), ns)
    # Kör çözümde çıkan kusurların toplu düzeltmesi (yamanın üstüne işlenir)
    f2 = os.path.join(B, "kor_duzeltme.py"); eski = {}

    def duzelt(h, b, no, kok_=(), sik=None, svg_=(), **k):
        if (h, b) != (hat, birim): return
        if not eski: eski.update({q["no"]: q for q in taban(yollar(hat, birim)["T"])["sorular"]})
        T = ns["T"]; z = eski[no]; d = T.setdefault(no, dict(karar="onar"))
        if no in ns.get("BT", []): ns["BT"] = [x for x in ns["BT"] if x != no]
        kok = d.get("kok", z["kok"])
        for a, y in kok_:
            assert a in kok, (h, b, no, a); kok = kok.replace(a, y)
        if kok_: d["kok"] = kok
        if sik:
            s = list(d.get("secenekler", z["secenekler"])); c = dict(d.get("celdiriciler", z.get("celdiriciler") or {})); dog = d.get("cevap", z["cevap"])
            for harf, m in sik.items():
                s["ABCD".index(harf)] = m[0]
                if harf != dog: c[harf] = m[1]
            d["secenekler"] = s; d["celdiriciler"] = c
        if svg_:
            yol = os.path.join(os.path.dirname(yollar(hat, birim)["T"]), z["gorsel"])
            def cizdir(y):
                m = subprocess.run(["git", "show", f"{TABAN}:{yol}"], cwd=R, capture_output=True, text=True, check=True).stdout
                for a, yeni in svg_:
                    assert a in m, (h, b, no, a); m = m.replace(a, yeni)
                open(y, "w", encoding="utf-8").write(m)
            d["g"] = cizdir
        d.update(k)
    if os.path.exists(f2):
        ns["duzelt"] = duzelt; ns["hat_birim"] = (hat, birim); ns["TABAN_GORSEL"] = lambda no: subprocess.run(["git", "show", f"{TABAN}:{os.path.join(os.path.dirname(yollar(hat, birim)['T']), eski[no]['gorsel'])}"], cwd=R, capture_output=True, check=True).stdout
        exec(compile(open(f2, encoding="utf-8").read(), f2, "exec"), dict(ns))   # kopya: yamanın yardımcılarını ezmesin
        ns["TABAN_KOK"] = lambda t, no: next(q["kok"] for q in taban(yollar(hat, birim)[t])["sorular"] if q["no"] == no)
        f4 = os.path.join(B, "meb_duzeltme.py"); exec(compile(open(f4, encoding="utf-8").read(), f4, "exec"), dict(ns))   # MEB kitabına göre düzeltmeler
    f3 = os.path.join(B, "sahne_yerlesim.py")       # gelen Gemini sahneleri: YER[kod] = çizim, varsa duzelt(...)
    if os.path.exists(f3):
        import sahne; n3 = dict(ns, YER={}, S=sahne.S, balon=sahne.balon, etiket=sahne.etiket, saat=sahne.saat); exec(compile(open(f3, encoding="utf-8").read(), f3, "exec"), n3)
        for t in "TO":
            for no, d in ns.get(t, {}).items():
                g = n3["YER"].get(kod(hat, birim, t, no))
                if g: d["g"] = g; d["g_kaynak"] = "Gemini/ChatGPT sahnesi + kodla yazı" if kod(hat, birim, t, no) in n3["GELEN"] else None; d.pop("istem", None); d.pop("gorsel", None)
    return ns


duz = lambda s: re.sub(r"<[^>]+>|\*\*", "", " ".join(s) if isinstance(s, list) else str(s or ""))


def denetle(t, no, q, ch):
    h = []
    if ch.get("karar") not in ("onar", "yenile"): h.append("karar yok")
    if ch["karar"] == "yenile" and ch.get("kurgu") not in KG: h.append("kurgu kodu yok")
    if t == "T":
        s = [duz(x) for x in q["secenekler"]]
        if len(s) != 4 or len({x.lower().strip(" .") for x in s}) != 4: h.append("şıklar 4 ayrı değil")
        i = "ABCD".index(q["cevap"]); cd = q.get("celdiriciler") or {}
        if set(cd) != set("ABCD") - {q["cevap"]}: h.append("çeldirici harfleri tutmuyor")
        if any(len(duz(v).split()) < 4 for v in cd.values()): h.append("kısa çeldirici gerekçesi")
        if len({duz(v) for v in cd.values()}) < 3: h.append("aynı çeldirici gerekçesi")
        u = [len(x) for x in s]; dg = max(u[:i] + u[i + 1:])
        if u[i] > 1.35 * dg and u[i] > 20: h.append(f"doğru şık uzun {u[i]}/{dg}")
        if len(" ".join(duz(q.get(a)) for a in ("ilke", "veri", "sonuc")).split()) < 15: h.append("çözüm kısa")
        if any(re.search(r"\bhaklıdır\b|^(hiçbiri|hepsi|none of|all of)", x.lower()) for x in s): h.append("zayıf şık")
    else:
        for p in q["parts"]:
            if not duz(p["puanlama"]["kismi"]): h.append("kısmi yok")
            if len(re.findall(r"\?", p["kok"])) > 1: h.append(p["oy_no"] + " iki soru")
        if sum(p["puan"] for p in q["parts"]) != q["puan"]: h.append("puan toplamı")
    if ch.get("istem") and re.search(r"[çğıöşüÇĞİÖŞÜ]", ch["istem"]): h.append("istem İngilizce olmalı")
    return h


GENEL = re.compile(r"ana fikrini doğru|temel bileşen|sonucu hatalı|eksik bırakan öğrenciye")


def birak_denetle(t, q):
    """Dokunulmadan bırakılan sorunun da geçmesi gereken en az ölçüt."""
    h = []
    if t == "T":
        s = [duz(x) for x in q["secenekler"]]; i = "ABCD".index(q["cevap"]); cd = q.get("celdiriciler") or {}
        if set(cd) != set("ABCD") - {q["cevap"]} or any(len(duz(v).split()) < 4 for v in cd.values()): h.append("çeldirici gerekçesi eksik/kısa")
        u = [len(x) for x in s]
        if u[i] > 1.5 * max(u[:i] + u[i + 1:]) and u[i] > 20: h.append("doğru şık uzun")
        if len(" ".join(duz(q.get(a)) for a in ("ilke", "veri", "sonuc")).split()) < 12: h.append("çözüm kısa")
    elif any(not (p.get("puanlama") or {}).get("kismi") or GENEL.search(p["puanlama"]["kismi"]) for p in q["parts"]): h.append("kısmi puan yok ya da genel kalıp")
    bl = q.get("belge") or {}
    for z in (bl.get("satirlar") or []) if isinstance(bl, dict) else []:
        z = duz(z[-1] if isinstance(z, list) else z)
        if len(z.split()) > 4 and z in duz(q["kok"]): h.append("belge metni kökte ikinci kez basılıyor"); break
    return h


def isle(hat, birim, yaz):
    ns = yama_yukle(hat, birim); y = yollar(hat, birim); hata = 0
    on = f"/tmp/yama/{hat}_{birim}"; os.makedirs(on, exist_ok=True)
    for t in "TO":
        D = ns.get(t, {}); br = set(ns.get("B" + t, [])); d = taban(y[t]); S = {q["no"]: q for q in d["sorular"]}
        kl = os.path.dirname(os.path.join(R, y[t]))
        eks = set(S) - set(D) - br
        if eks or set(D) & br or (set(D) | br) - set(S): print(f"  ! {t}: karar verilmemiş {sorted(eks)} · çakışan {sorted(set(D) & br)} · olmayan {sorted((set(D) | br) - set(S))}"); hata += 1
        for no, ch in D.items():
            q = S[no]; ch = dict(ch); ham = dict(ch); g = ch.pop("g", None); eski = q.get("gorsel")
            for a in ("neden",): ch.pop(a, None)
            q["duzeltme"] = ch.pop("karar", None); ist = ch.pop("istem", None); kay = ch.pop("g_kaynak", None)
            if "parts" in ch:
                out = []
                for i, (kok, bek, puan, ks) in enumerate(ch.pop("parts")):
                    oy = f"{no}.{i + 1}."
                    out.append({"label": "abcdef"[i], "kok": kok, "beklenen": bek, "puan": puan, "oy_no": oy, "puanlama": {
                        "tam": f"{oy} TAM PUAN ({puan} PUAN)", "tam_cevap": bek,
                        "kismi": f"{oy} KISMİ PUAN ({ks[0]} PUAN)\n{ks[1]}" if ks else f"{oy} KISMİ PUAN\nBu maddede kısmi puan yoktur.", "sifir": SIFIR}})
                    if ks and ks[0] >= puan: print(f"  ! {t}{no}: kısmi puan tam puandan küçük olmalı"); hata += 1
                q["parts"] = out; q["puan"] = sum(p["puan"] for p in out)
                if "beklenen" in q: q["beklenen"] = "; ".join(f"{p['label']}) {p['beklenen']}" for p in out)
            q.update(ch)
            for a in [a for a, v in ch.items() if v is None and a != 'gorsel']: q.pop(a, None)   # alan=None → alanı sil
            if ch.get("gorsel", 1) is None: q.pop("cizim", None); q["gorsel"] = None
            if g:
                uz = "svg" if hat[0] == "d" else "png"; ad = f"v3_{t}{no:02d}.{uz}"
                hedef = os.path.join(kl, "gorseller", ad) if yaz else os.path.join(on, ad)
                os.makedirs(os.path.dirname(hedef), exist_ok=True)
                try:
                    with contextlib.redirect_stdout(io.StringIO()): g(hedef)
                except Exception as e: print(f"  ! {t}{no} çizim: {e!r}"); hata += 1
                if not os.path.exists(hedef): print(f"  ! {t}{no} görsel yazılmadı"); hata += 1
                q["gorsel"] = "gorseller/" + ad
                q["cizim"] = {"tur": q.get("uyaran", "resim"), "uretici": kay or "kod (_havuz_guncelleme/ing_din)", "tarif": ham.get("gorsel_islev", ""), "durum": "cizildi"}
            if ist: q["gorsel_bekleyen"] = {"kod": kod(hat, birim, t, no), "istem": ist}
            q["surum"] = q.get("surum", 1) + 1
            if yaz and eski and q.get("gorsel") != eski and not any(z.get("gorsel") == eski for z in d["sorular"]):
                e = os.path.join(kl, eski)
                if os.path.exists(e): os.remove(e)
            for m in denetle(t, no, q, ham): print(f"  ! {t}{no}: {m}"); hata += 1
            for m in birak_denetle(t, q): print(f"  ! {t}{no}: {m}"); hata += 1
        for no in sorted(br & set(S)):
            S[no]["duzeltme"] = "birak"
            for m in birak_denetle(t, S[no]): print(f"  ! {t}{no} (bırak): {m}"); hata += 1
        Q = d["sorular"]; n = len(Q); gor = sum(bool(q.get("gorsel")) for q in Q)
        if t == "T":
            c = "".join(q["cevap"] for q in Q); hs = collections.Counter(c)
            if max(hs.values()) - min(hs[x] for x in "ABCD") > 4: print("  ! T harf dengesi", dict(hs)); hata += 1
            uc = [i + 1 for i in range(n - 2) if c[i] == c[i + 1] == c[i + 2]]
            if uc: print("  ! T art arda üç aynı harf, başlangıç:", uc); hata += 1
            if gor < .6 * n: print(f"  ! T görsel oranı {gor}/{n}"); hata += 1
        son = collections.Counter(re.findall(r"\*\*(.+?)\*\*", q["kok"])[-1] if "**" in q["kok"] else "" for q in Q if t == "T")
        tk = [(k, v) for k, v in son.items() if v > 2 and k]
        if tk: print("  ! aynı soru cümlesi:", tk); hata += 1
        kr = collections.Counter(q.get("duzeltme") for q in Q); kg = collections.Counter(q.get("kurgu") for q in Q if q.get("kurgu"))
        print(f"{hat} {birim} {t}: {n} soru, {dict(kr)}, görselli {gor}, kurgu {dict(kg)}")
        if yaz:
            with open(os.path.join(R, y[t]), "w", encoding="utf-8") as f: json.dump(d, f, ensure_ascii=False, indent=1); f.write("\n")
    print("HATA" if hata else "TEMİZ", hata, "·", on); return hata


def kod(hat, birim, t, no): return f"{'ING' if hat[0] == 'i' else 'DIN'}{hat[1]}_{birim.replace('.', '')}_{t}{no:02d}"


def oku(hat, birim):
    y = yollar(hat, birim)
    for t in "TO":
        d = taban(y[t]); print(f"##### {t} · {d['sorular'][0]['ogrenme_ciktisi']}")
        for q in d["sorular"]:
            c = q.get("cizim"); tr = c.get("tarif") if isinstance(c, dict) else q.get("cizim_tarif") or q.get("gorsel_kaynak")
            print(f"\n[{t}{q['no']}] {q.get('mantik') or q.get('tip') or q.get('kalip') or q.get('oyss_kalip')} · {q['zorluk']}" + (f" · GÖRSEL {q['gorsel']}: {tr}" if q.get("gorsel") else ""))
            print(duz(q["kok"]))
            for a in ("belge", "uyaranlar", "tablo", "metin", "secenek_sutun"):
                if q.get(a): print(f"  {a}: {json.dumps(q[a], ensure_ascii=False)}")
            for h, s in zip("ABCD", q.get("secenekler") or []): print(f"  {'*' if h == q['cevap'] else ' '}{h}) {s}" + (f"   ← {(q.get('celdiriciler') or {}).get(h)}" if h != q["cevap"] else ""))
            if q.get("secenekler"): print(f"  çözüm: {q.get('ilke')} / {q.get('veri')} / {q.get('sonuc')}")
            for p in q.get("parts") or []: print(f"  {p.get('label')}) {duz(p['kok'])} [{p['puan']}] → {p['beklenen']} | kısmi: {duz((p.get('puanlama') or {}).get('kismi'))[:160]}")


def pafta(hat, birim):
    """Çizilen yeni görselleri tek sayfada toplar (gözle bakmak için)."""
    from PIL import Image, ImageDraw
    on = f"/tmp/yama/{hat}_{birim}"; L = []
    for f in sorted(glob.glob(on + "/v3_*")):
        if f.endswith(".svg"):
            import cairosvg; cairosvg.svg2png(url=f, write_to=f + ".pg", output_width=900, unsafe=True); L.append((f, Image.open(f + ".pg").convert("RGB"))); os.remove(f + ".pg")
        elif f.endswith(".png"): L.append((f, Image.open(f).convert("RGB")))
    for b in range(0, len(L), 12):
        S = Image.new("RGB", (3 * 660, 4 * 470), "#ccc"); dr = ImageDraw.Draw(S)
        for i, (f, m) in enumerate(L[b:b + 12]):
            m.thumbnail((640, 440)); x, y = i % 3 * 660 + 10, i // 3 * 470 + 22; S.paste(m, (x, y)); dr.text((x, y - 16), os.path.basename(f), fill="red", font_size=15)
        S.save(f"{on}/pafta{b // 12 + 1}.jpg", quality=88); print(f"{on}/pafta{b // 12 + 1}.jpg")


def istem():
    out = []
    for f in sorted(glob.glob(os.path.join(B, "yamalar", "*.py"))):
        hat, birim = os.path.basename(f)[:-3].split("_", 1); ns = yama_yukle(hat, birim)
        for t in "TO":
            for no, ch in ns.get(t, {}).items():
                if ch.get("istem"): out.append((hat, f"### {kod(hat, birim, t, no)}.png\n{ch['istem'].strip()}\n"))
    sira = {"i8": 0, "d8": 1, "i7": 2, "d7": 3}; out.sort(key=lambda x: sira.get(x[0], 9)); print("\n".join(x[1] for x in out))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["oku"]: oku(a[1], a[2])
    elif a[:1] == ["pafta"]: pafta(a[1], a[2])
    elif a[:1] == ["istem"]: istem()
    elif a[:1] in (["sina"], ["yaz"]):
        if a[0] == "yaz" and isle(a[1], a[2], False): sys.exit("önce hataları düzelt")
        sys.exit(1 if isle(a[1], a[2], a[0] == "yaz") else 0)
    else: print(__doc__)
