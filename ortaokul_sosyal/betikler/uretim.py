"""Sosyal soru havuzu üretim yardımcıları (3.000 soru hedefi, 11.12.2026).
Kullanım: from uretim import *  → Q, vg, havuz_lib çizimleri, yaz_set(...)"""
import sys, os, json, re, collections
B = "/mnt/project-files/ortaokul_sosyal/betikler"; sys.path.insert(0, B)
from havuz_lib import *          # Q, balonlar, kavram, zaman, kartlar, sutun_grafik, daire_grafik, akis, karsilastir, tablo_svg, set_yaz, ozet
from vgorsel import vg, coz, bilgi
KOK = "/mnt/project-files/ortaokul_sosyal"
ONIZ = "/tmp/onizle"

def cz(tur, tarif, kaynak="vektör ders kitabı görseli + metin katmanı"):
    return {"tur": tur, "tarif": tarif, "kaynak": kaynak, "sizdirma": "yok"}

def _taban(svg):
    m = re.search(r'@@G@@[^"]*/([^/"]+)\.png', svg); return m.group(1) if m else None

def kullanim_kaydi(kod_kaz):
    p = f"{KOK}/{kod_kaz.split('.')[1]}/{kod_kaz}/gorsel_kullanim.json"
    return p, (json.load(open(p)) if os.path.exists(p) else {})

def yaz_set(kod_kaz, set_ad, baslik, OC, S, G, oyss=False):
    sinif = int(kod_kaz.split(".")[1])
    alt = "OYSS" if oyss else "test_setleri"
    kl = f"{KOK}/{sinif}/{kod_kaz}/{alt}/{sinif}_{kod_kaz}_{set_ad}"
    os.makedirs(kl + "/gorseller", exist_ok=True)
    p, kay = kullanim_kaydi(kod_kaz)
    for k in [k for k, v in kay.items() if isinstance(v, list)]:
        kay[k] = [x for x in kay[k] if not x.startswith(set_ad + "_")]
    G2 = {}
    for ad, s in G.items():
        t = _taban(s)
        if t: kay.setdefault(t, []).append(ad)
        G2[ad] = coz(s, kl + "/gorseller")
    json.dump(kay, open(p, "w"), ensure_ascii=False, indent=1)
    set_yaz(kl, dict(oc=OC, sinif=sinif, baslik=baslik, set_no=set_ad, profil="ortak sınav" if oyss else "okul"), S, G2)
    asim = {k: v for k, v in kay.items() if len(v) > 3}
    if asim: print("⚠ görsel 3'ten fazla soruda:", asim)
    if not oyss:
        ozet(S); denetle(S)
    else:
        oyss_ozet(S)
    onizle(kl)
    return kl

def denetle(S):
    n = len(S); g = sum(1 for q in S if q.get("gorsel"))
    if g / n < 0.6: print(f"⚠ görsel oranı %{100*g//n} < 60")
    ol = sum(1 for q in S if q.get("kok_tipi") == "olumsuz")
    if ol / n > 0.25: print("⚠ olumsuz kök > %25")
    if S[0].get("kok_tipi") == "olumsuz": print("⚠ ilk soru olumsuz")
    tc = collections.Counter(q["tip"] for q in S)
    if len(tc) < 10: print("⚠ farklı mantık < 10:", len(tc))
    if max(tc.values()) / n > 0.2: print("⚠ bir mantık > %20:", tc.most_common(1))
    for need in ("öncüllü", "bağlam", "grafik", "görsel", "uzun"):
        if not any(need in q["kalip"] for q in S): print("⚠ sette yok:", need)
    zc = collections.Counter(q["zorluk"] for q in S); print("zorluk", dict(zc))

def onizle(kl, gen=1100):
    import cairosvg
    ad = os.path.basename(kl); o = f"{ONIZ}/{ad}"; os.makedirs(o, exist_ok=True)
    for f in sorted(os.listdir(kl + "/gorseller")):
        if f.endswith(".svg"):
            try: cairosvg.svg2png(url=f"{kl}/gorseller/{f}", write_to=f"{o}/{f[:-4]}.png", output_width=gen, unsafe=True)
            except Exception as e: print("önizleme hatası", f, e)
    return o

def kor_md(kl, cikti=None):
    """Kör çözüm paketi: anahtarsız markdown + görsel önizleme yolları."""
    d = json.load(open(kl + "/sorular.json")); ad = os.path.basename(kl); o = f"{ONIZ}/{ad}"
    L = [f"# {d['baslik']} (kör çözüm)\n"]
    for q in d["sorular"]:
        L.append(f"## Soru {q['no']}")
        if q.get("gorsel"): L.append(f"[Görsel: {o}/{os.path.basename(q['gorsel'])[:-4]}.png]")
        if q.get("tablo"):
            t = q["tablo"]; L.append("| " + " | ".join(t["baslik"]) + " |"); L.append("|" + "---|" * len(t["baslik"]))
            for r in t["satirlar"]: L.append("| " + " | ".join(r) + " |")
        L.append(q["kok"])
        if q.get("parts"):
            for p in q["parts"]: L.append(f"{p.get('label','')}) {p.get('kok','')} ({p.get('puan','')} puan)")
        else:
            bas = q.get("secenek_sutun")
            if bas: L.append("Sütunlar: " + " / ".join(bas))
            for h, s in zip("ABCD", q["secenekler"]): L.append(f"{h}) {' / '.join(s) if isinstance(s, list) else s}")
        L.append("")
    cikti = cikti or f"{o}/kor.md"; open(cikti, "w").write("\n".join(L)); return cikti

def OQ(kok, parts, zorluk, kalip, gorsel=None, uyaran="metin", ilke="", sonuc="", tablo=None, cizim=None, beceri="KB2.4 çözümleme"):
    """OYSS açık uçlu madde. parts: [(etiket, kök, beklenen, puan, bileşen)]"""
    P_ = [dict(label=a, kok=b, beklenen=c, puan=d, surec_bileseni=e) for a, b, c, d, e in parts]
    q = dict(tur="açık uçlu", zorluk=zorluk, uyaran=uyaran, uyaranlar=[], baglam=True, kok_tipi="olumlu", kalip=kalip, kok=kok, parts=P_,
             puan=sum(p["puan"] for p in P_), surec_bileseni=",".join(sorted(set(p["surec_bileseni"] for p in P_))), beceri=beceri,
             ilke=ilke, veri="", sonuc=sonuc, surum=1, soru_sinifi="Sınıf5", aktarim="🟡")
    if gorsel:
        q["gorsel"] = gorsel; q["ek_uyaran"] = ["gorsel"]; q["cizim"] = cizim or {"tur": uyaran, "tarif": "", "kaynak": "vektör", "sizdirma": "yok"}
    if tablo: q["tablo"] = tablo
    return q

def oyss_ozet(S):
    import collections
    n = len(S); g = sum(1 for q in S if q.get("gorsel")); top = sum(q["puan"] for q in S)
    kal = collections.Counter(k for q in S for k in q["kalip"].split(" + "))
    print(f"OYSS {n} madde · görselli {g} (%{100*g//n}) · toplam puan {top} · kalıplar {dict(kal)} · zorluk {dict(collections.Counter(q['zorluk'] for q in S))}")
    if top != 100: print("⚠ toplam puan 100 değil")
    if len(kal) < 3: print("⚠ 3'ten az kalıp")

def baski(kl, cikti, cozumlu=False, kor=False):
    """Baskı: seti /tmp'ye kopyalar, bağlantılı SVG'leri PNG'ye çevirir, a_duzeni ile PDF basar (kor=True: anahtarsız)."""
    import shutil, tempfile, subprocess, cairosvg
    t = tempfile.mkdtemp(); d = os.path.join(t, os.path.basename(kl.rstrip("/")))
    os.makedirs(d + "/gorseller")
    j = json.load(open(kl + "/sorular.json"))
    for q in j["sorular"]:
        g = q.get("gorsel")
        if g and g.endswith(".svg"):
            png = g[:-4] + ".png"
            cairosvg.svg2png(url=os.path.join(kl, g), write_to=os.path.join(d, png), output_width=1400, unsafe=True); q["gorsel"] = png
        if kor:
            for k in ("cevap", "ilke", "sonuc", "celdiriciler", "veri", "cizim", "beklenen"): q.pop(k, None)
            for p in q.get("parts", []): p.pop("beklenen", None)
    json.dump(j, open(d + "/sorular.json", "w"), ensure_ascii=False)
    cmd = ["python3", "/mnt/project-files/sayfa_duzeni/kod/a_duzeni.py", d, "-o", cikti] + (["--cozumlu"] if cozumlu else [])
    r = subprocess.run(cmd, capture_output=True, text=True); shutil.rmtree(t)
    if r.returncode: print(r.stderr[-800:])
    return cikti
