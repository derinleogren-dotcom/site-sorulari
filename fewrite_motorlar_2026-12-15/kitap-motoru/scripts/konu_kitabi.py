#!/usr/bin/env python3
"""Konu anlatımlı soru kitabı (üniversite hattı): kapak, içindekiler, ünite açılışı, konu notu,
çözümlü örnekler, sorular ve adım adım çözümler. Soru ↔ çözüm ↔ konu bağlantıları tıklanır.

  python3 standart/araclar/konu_kitabi.py GK1 --blok Gazlar            # örnek ünite, A4 ve tablet
  python3 standart/araclar/konu_kitabi.py GK1                          # dersin bütün üniteleri
  python3 standart/araclar/konu_kitabi.py TUS-BIY --blok TUS_Karbonhidrat   # TUS Tıbbi Biyokimya örneği
  python3 standart/araclar/konu_kitabi.py OLI --blok Denge             # olimpiyat konusu
  python3 standart/araclar/konu_kitabi.py IB --blok S1.4_Mol           # IB konusu (İngilizce)
  python3 standart/araclar/konu_kitabi.py liste                        # basılabilecek kitaplar ve sınavlar
  python3 standart/araclar/konu_kitabi.py GK1 --sinav GK1_fen_final    # sınav çalışma kağıdı (vize, final, TUS deneme, IB mock)

Çıktı: output/konu-kitabi/<ders>[_<blok>]-{a4,tablet}.pdf
"""
import argparse, html, json, os, re, subprocess, sys
from pathlib import Path

ROOT = Path(os.environ.get("FEWRITE") or Path(__file__).resolve().parents[2])  # skill kopyası için: FEWRITE=<FeWrite klasörü>
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hat_baski as hb  # noqa: E402

UNI = ROOT / "universite" / "kimya"
CIKTI = ROOT / "output" / "konu-kitabi"
DERS_AD = {"GK1": "Genel Kimya 1", "GK2": "Genel Kimya 2", "ORG1": "Organik Kimya 1", "ORG2": "Organik Kimya 2",
           "FK1": "Fizikokimya 1", "FK2": "Fizikokimya 2", "AK1": "Analitik Kimya 1", "AK2": "Analitik Kimya 2", "AN1": "Anorganik Kimya 1"}
# TUS kitapları: tek "TUS" dersinin modülleri ayrı kitap olur
TUS = {"TUS-BIY": "TUS Tıbbi Biyokimya", "TUS-ANAT": "TUS Anatomi", "TUS-FIZ": "TUS Fizyoloji",
       "TUS-HIST": "TUS Histoloji ve Embriyoloji", "TUS-MIK": "TUS Tıbbi Mikrobiyoloji", "TUS-PAT": "TUS Tıbbi Patoloji",
       "TUS-FAR": "TUS Tıbbi Farmakoloji", "TUS-DAH": "TUS Dâhiliye", "TUS-CER": "TUS Cerrahi",
       "TUS-PED": "TUS Pediatri", "TUS-KD": "TUS Kadın Hastalıkları ve Doğum"}
YILDIZ = {"temel": 1, "orta": 2, "zor": 3, "ileri": 3}
KIR, MUR, SARI, KOYU = "#b71f18", "#231c1b", "#f4c64a", "#7d140f"
OLI = ROOT / "olimpiyat" / "kimya"
IB = ROOT / "ib" / "kimya"
ETIKET = {
    "tr": dict(konu="Konu", cozum="Çözüm →", soru="← Soru", cevap="CEVAP", neden="Neden diğerleri değil?",
               icindekiler="İçindekiler", anlatim="Konu anlatımı", sorular="Sorular", cozumler="Çözümler",
               anahtar="Cevap anahtarı", unite="Ünite", ogren="Bu ünitede öğreneceklerin", baslik_n="konu başlığı",
               soru_n="soru", cizim_n="çizim", kitap="Konu anlatımlı soru kitabı", ornek_bolum="Örnek bölüm",
               ilke="İlke", veri="Veri", sonuc="Sonuç", ornek="Örnek", ornekler="Çözümlü örnekler", ornek_n="çözümlü örnek",
               puan="puan", toplam="TOPLAM"),
    "en": dict(konu="Notes", cozum="Solution →", soru="← Question", cevap="ANSWER", neden="Why not the others?",
               icindekiler="Contents", anlatim="Notes", sorular="Practice questions", cozumler="Solutions and markscheme",
               anahtar="Answer key", unite="Topic", ogren="Guiding question", baslik_n="sections",
               soru_n="questions", cizim_n="figures", kitap="Notes and practice questions", ornek_bolum="Sample topic",
               ilke="Principle", veri="Working", sonuc="Result", ornek="Example", ornekler="Worked examples", ornek_n="worked examples",
               puan="marks", toplam="TOTAL"),
}
L = ETIKET["tr"]


def ic(t):
    """Satır içi: kalın, alt/üst indis (hat_baski.inline)."""
    return hb.inline(t)


def bolum_id(no):
    return "k-" + no.replace(".", "-")


# ---------- markdown (ders notlarının kullandığı alt küme) ----------
def md(text, birim):
    out, para, liste, tablo = [], [], None, []

    def bitir_para():
        if para:
            out.append(f"<p>{ic(' '.join(para))}</p>")
            para.clear()

    def bitir_liste():
        nonlocal liste
        if liste:
            tag, items = liste
            out.append(f"<{tag}>" + "".join(f"<li>{ic(x)}</li>" for x in items) + f"</{tag}>")
            liste = None

    def bitir_tablo():
        if tablo:
            satir = [[c.strip() for c in r.strip().strip("|").split("|")] for r in tablo if not re.match(r"^\|[\s:|-]+\|$", r.strip())]
            bas, govde = satir[0], satir[1:]
            out.append('<table class="nt"><thead><tr>' + "".join(f"<th>{ic(c)}</th>" for c in bas) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{ic(c)}</td>" for c in r) + "</tr>" for r in govde) + "</tbody></table>")
            tablo.clear()

    for satir in text.splitlines():
        s = satir.rstrip()
        if s.startswith("|"):
            bitir_para(); bitir_liste(); tablo.append(s); continue
        bitir_tablo()
        m = re.match(r"^(#{2,3})\s+(.*)", s)
        if m:
            bitir_para(); bitir_liste()
            seviye, baslik = len(m[1]), m[2]
            nm = re.match(r"^(\d+(?:\.\d+)?)\.?\s+(.*)", baslik)
            if nm:
                no, ad = nm[1], nm[2]
                out.append(f'<h{seviye + 1} id="{bolum_id(no)}"><span class="no">{birim}.{no}</span> {ic(ad)}</h{seviye + 1}>')
            else:
                out.append(f"<h{seviye + 1}>{ic(baslik)}</h{seviye + 1}>")
            continue
        m = re.match(r"^\s*(?:[-*]|(\d+)\.)\s+(.*)", s)
        if m:
            bitir_para()
            tag = "ol" if m[1] else "ul"
            if tag == "ol" and m[1] != "1" and not (liste and liste[0] == "ol"):
                bitir_liste(); para.append(s.strip()); continue  # "11. sınıf…" gibi cümle, liste değil
            if not liste or liste[0] != tag:
                bitir_liste(); liste = (tag, [])
            liste[1].append(m[2]); continue
        if not s.strip() or s.strip() == "---":
            bitir_para(); bitir_liste(); continue
        bitir_liste(); para.append(s.strip())
    bitir_para(); bitir_liste(); bitir_tablo()
    return "\n".join(out)


def not_bolumleri(metin):
    """Ders notunu başlık, hedefler, köprü bölümü ve geri kalanı olarak ayırır."""
    satirlar = metin.splitlines()
    baslik = satirlar[0].lstrip("# ").strip()
    hedef = next((l.split(":", 1)[1].strip() for l in satirlar if l.startswith("Öğrenme hedefleri")), "")
    govde = "\n".join(l for l in satirlar[1:] if not l.startswith("Öğrenme hedefleri"))
    parca = re.split(r"(?m)^(?=## )", govde)
    kopru = next((p for p in parca if re.match(r"## 1\. .*köprü", p, re.I)), "")
    kalan = "".join(p for p in parca if p is not kopru and p.startswith("## "))
    return baslik, hedef, kopru, kalan


def basliklar(metin):
    return re.findall(r"(?m)^## (\d+)\.\s+(.*)$", metin)


def ref_link(ref, birim):
    """'§6.3, §7.2' gibi referansları konu bölümüne bağlar; kitaptaki numarayla (4.6.3) yazar."""
    return re.sub(r"§(\d+(?:\.\d+)?)", lambda m: f'<a href="#{bolum_id(m[1])}">{L["konu"]} {birim}.{m[1]}</a>', html.escape(ref))


# ---------- çözümlü problemler ----------
def cozumlu(metin, birim):
    out = []
    for i, blok in enumerate(re.split(r"(?m)^## ", metin)[1:], 1):
        ilk, _, govde = blok.partition("\n")
        m = re.match(r"(?:Problem|Vaka|Örnek)\s+(\d+)\s*·\s*(.*?)\s*(\(§.*\))?$", ilk.strip())
        ad, ref = (m[2], m[3] or "") if m else (ilk, "")
        alanlar = re.split(r"(?m)^\*\*(İlke|Veri|Sonuç|Tuzak):\*\*\s*", govde)
        soru, kutular = alanlar[0], dict(zip(alanlar[1::2], alanlar[2::2]))
        ic_html = f'<div class="ornek-soru">{md(soru, birim)}</div>'
        for k, sinif in (("İlke", "ilke"), ("Veri", "veri"), ("Sonuç", "sonuc"), ("Tuzak", "tuzak")):
            if k in kutular:
                ic_html += f'<div class="ad-{sinif}"><b>{k}</b>{md(kutular[k], birim)}</div>'
        out.append(f'<section class="ornek"><header><span class="etiket">{"Vaka" if ilk.startswith("Vaka") else L["ornek"]} {birim}.{i}</span><h3>{ic(ad)}</h3>'
                   f'<span class="ref">{ref_link(ref.strip("()"), birim)}</span></header>{ic_html}</section>')
    return "".join(out)


# ---------- sorular ----------
def secenekler(q):
    ops = q.get("secenekler") or []
    if not ops:
        return ""
    uzun = max(len(re.sub(r"<[^>]+>", "", str(o))) for o in ops)
    sutun = 5 if uzun <= 9 else 3 if uzun <= 18 else 1
    return f'<div class="sec s{sutun}">' + "".join(
        f'<div><span class="harf">{h}</span><span>{hb.option_html(o)}</span></div>' for h, o in zip("ABCDE", ops)) + "</div>"


def soru_html(q, kod, klasor, tur):
    yildiz = YILDIZ.get(q.get("zorluk"), 0)
    ust = (f'<span class="etiket">{kod}</span>'
           + (f'<span class="yildiz" title="{q.get("zorluk")}">' + "★" * yildiz + '<i>' + "★" * (3 - yildiz) + "</i></span>" if yildiz else "")
           + f'<span class="konu">{ic(q.get("alt_baslik") or ("Köprü" if tur == "kopru" else ""))}</span>'
           + '<span class="baglar">'
           + (ref_link(q["not_ref"], kod.split(".")[0]) if q.get("not_ref") else "")
           + f'<a class="git" href="#c-{kod}">{L["cozum"]}</a></span>')
    gorsel = hb.figure_html(q, klasor) or ""
    govde = hb.stem_html(q, "kok")
    return (f'<article class="soru" id="s-{kod}"><div class="ust">{ust}</div>'
            f'<div class="govde{" gorselli" if gorsel else ""}">{gorsel}<div class="metin">{govde}{secenekler(q)}{parcalar(q)}</div></div></article>')


def cozum_html(q, kod, tur):
    parca = ""
    for k, ad in (("ilke", L["ilke"]), ("veri", L["veri"]), ("sonuc", L["sonuc"])):
        if q.get(k):
            parca += f'<p><b>{ad}</b> {ic(q[k])}</p>'
    if q.get("aciklama"):
        parca += f"<p>{ic(q['aciklama'])}</p>"
    cel = q.get("celdiriciler") or {}
    if cel:
        parca += f'<div class="cel"><b>{L["neden"]}</b>' + "".join(
            f'<p><span class="harf k">{h}</span> {ic(v)}</p>' for h, v in cel.items()) + "</div>"
    return (f'<article class="cozum" id="c-{kod}"><div class="ust"><span class="etiket">{kod}</span>'
            f'<a class="git" href="#s-{kod}">{L["soru"]}</a></div>{parca}{markscheme(q)}'
            + (f'<div class="cevap">{L["cevap"]} <b>{q["cevap"]}</b></div>' if q.get("cevap")
               else f'<div class="cevap">{L["toplam"]} <b>{q.get("_puan", "")}</b> {L["puan"]}</div>') + '</article>')


def parcalar(q):
    """IB yapılandırılmış soru: (a), (b)… alt soruları ve puanları."""
    ps = q.get("_parcalar") or []
    return ('<ol class="parca-l">' + "".join(
        f'<li><b>({p["label"]})</b> {ic(p["prompt"])} <span class="pn">[{p["marks"]}]</span></li>' for p in ps) + "</ol>") if ps else ""


def markscheme(q):
    ps = q.get("_parcalar") or []
    out = ""
    for p in ps:
        out += f'<div class="ms"><b>({p["label"]})</b><ul>'
        for m in p.get("markscheme") or []:
            ek = "".join(f' <i>{k}: {ic(m[a])}</i>' for a, k in (("accept", "accept"), ("reject", "reject")) if m.get(a))
            out += f'<li>{ic(m["point"])}{ek}{" <i>ECF</i>" if m.get("ecf") else ""}</li>'
        out += "</ul></div>"
    return out


# ---------- kapak ve çizimler ----------
def kapak_cizim(tur="gaz"):
    if tur == "biyokimya":
        return kapak_biyokimya()
    if tur in ("organik", "fizikokimya", "denge", "ib"):
        return KAPAK_EK[tur]()
    tanecik = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}" stroke="{MUR}" stroke-width="1.4"/>'
                      for x, y, c in [(62, 150, KIR), (96, 128, SARI), (128, 160, KIR), (80, 186, SARI), (150, 118, SARI),
                                      (160, 192, KIR), (112, 204, SARI), (54, 214, KIR), (140, 228, SARI), (176, 150, KIR)])
    oklar = "".join(f'<path d="M{x} {y}l{dx} {dy}" stroke="{MUR}" stroke-width="1.2" stroke-linecap="round" marker-end="url(#u)"/>'
                    for x, y, dx, dy in [(62, 150, -9, -8), (96, 128, 10, -6), (128, 160, 8, 9), (150, 118, 11, 3), (54, 214, -6, 9), (176, 150, 6, -9)])
    return f'''<svg viewBox="0 0 270 300" xmlns="http://www.w3.org/2000/svg">
<defs><marker id="u" viewBox="0 0 6 6" refX="5" refY="3" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L6 3 0 6z" fill="{MUR}"/></marker></defs>
<rect x="114" y="8" width="12" height="70" rx="3" fill="#fff" stroke="{MUR}" stroke-width="2"/>
<path d="M30 70V262a14 14 0 0 0 14 14H196a14 14 0 0 0 14-14V70" fill="#fdecea" stroke="{MUR}" stroke-width="2.4"/>
<rect x="33" y="78" width="174" height="20" rx="4" fill="{SARI}" stroke="{MUR}" stroke-width="2"/>
<path d="M30 70h-8M210 70h8" stroke="{MUR}" stroke-width="2.4" stroke-linecap="round"/>
{tanecik}{oklar}
<g transform="translate(210 168)"><path d="M0 0h18" stroke="{MUR}" stroke-width="2"/><circle cx="34" cy="0" r="16" fill="#fff" stroke="{MUR}" stroke-width="2"/>
<path d="M34 0l9-8" stroke="{KIR}" stroke-width="2.2" stroke-linecap="round"/><circle cx="34" cy="0" r="2" fill="{MUR}"/></g>
</svg>'''


def kapak_biyokimya():
    """Özgün çizim: Haworth glukoz halkası ve yanında glikoliz basamakları (oklu yol)."""
    def lab(x, y, t, a="middle"):
        return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Avenir Next, Arial" font-weight="600" font-size="11" fill="{MUR}">{t}</text>'
    halka = (f'<path d="M40 120 L78 100 L132 100 L160 124 L132 150 L68 150 Z" fill="#fdecea" stroke="{MUR}" stroke-width="2.6" stroke-linejoin="round"/>'
             f'<path d="M68 150 L132 150" stroke="{MUR}" stroke-width="6" stroke-linecap="round"/>'
             f'<circle cx="132" cy="100" r="11" fill="#fff" stroke="{MUR}" stroke-width="2"/>' + lab(132, 104, "O") +
             "".join(f'<path d="M{x} {y1}V{y2}" stroke="{MUR}" stroke-width="2"/>' for x, y1, y2 in
                     [(40, 120, 146), (68, 150, 130), (132, 150, 174), (160, 124, 146), (78, 100, 72)]) +
             lab(40, 160, "OH") + lab(68, 125, "OH") + lab(132, 188, "OH") + lab(160, 160, "OH") + lab(78, 66, "CH₂OH"))
    adim = ["G6P", "F6P", "F1,6BP", "PEP", "Piruvat"]
    yol = ""
    for i, a in enumerate(adim):
        y = 40 + i * 48
        renk = SARI if i in (0, 2, 4) else "#fff"
        yol += (f'<rect x="196" y="{y}" width="64" height="26" rx="13" fill="{renk}" stroke="{MUR}" stroke-width="2"/>' + lab(228, y + 17, a))
        if i < len(adim) - 1:
            yol += f'<path d="M228 {y + 27}V{y + 45}" stroke="{MUR}" stroke-width="2.4" marker-end="url(#b)"/>'
    return f'''<svg viewBox="0 0 270 300" xmlns="http://www.w3.org/2000/svg">
<defs><marker id="b" viewBox="0 0 6 6" refX="4" refY="3" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L6 3 0 6z" fill="{MUR}"/></marker></defs>
{halka}<path d="M164 124 C180 124 182 54 194 54" fill="none" stroke="{MUR}" stroke-width="2.4" stroke-dasharray="5 4" marker-end="url(#b)"/>
{yol}</svg>'''


def _svg(govde):
    return (f'<svg viewBox="0 0 270 300" xmlns="http://www.w3.org/2000/svg"><defs><marker id="m" viewBox="0 0 6 6" refX="5" refY="3" '
            f'markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L6 3 0 6z" fill="{MUR}"/></marker></defs>{govde}</svg>')


def _yazi(x, y, t, boy=12, renk=MUR, a="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Avenir Next, Arial" font-weight="600" font-size="{boy}" fill="{renk}">{t}</text>'


def kapak_organik():
    """Benzen halkası ve iskelet formülüyle bir alkol zinciri."""
    import math
    cx, cy, r = 90, 150, 46
    k = [(cx + r * math.cos(math.radians(90 + 60 * i)), cy + r * math.sin(math.radians(90 + 60 * i))) for i in range(6)]
    halka = f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in k)}" fill="#fdecea" stroke="{MUR}" stroke-width="3" stroke-linejoin="round"/>'
    halka += f'<circle cx="{cx}" cy="{cy}" r="28" fill="none" stroke="{MUR}" stroke-width="2.4"/>'
    x0, y0 = k[5]
    zincir = [(x0, y0), (x0 + 30, y0 - 17), (x0 + 60, y0), (x0 + 90, y0 - 17), (x0 + 120, y0)]
    yol = f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in zincir)}" fill="none" stroke="{MUR}" stroke-width="3" stroke-linejoin="round"/>'
    oh = f'<path d="M{zincir[2][0]:.1f} {zincir[2][1]:.1f}v28" stroke="{MUR}" stroke-width="3"/>' + _yazi(zincir[2][0], zincir[2][1] + 46, "OH", 14, "#fff")
    kiral = f'<circle cx="{zincir[2][0]:.1f}" cy="{zincir[2][1]:.1f}" r="6" fill="{SARI}" stroke="{MUR}" stroke-width="2"/>' + _yazi(zincir[2][0] + 12, zincir[2][1] - 10, "*", 18, MUR, "start")
    return _svg(halka + yol + oh + kiral)


PANO = '<rect x="8" y="22" width="258" height="276" rx="14" fill="#fff" stroke="#231c1b" stroke-width="2.4"/>'


def kapak_fizikokimya():
    """P–V diyagramında Carnot benzeri bir çevrim; alanı iş."""
    eks = PANO + f'<path d="M36 260V40M36 260H250" stroke="{MUR}" stroke-width="2.6" marker-end="url(#m)"/>' + _yazi(28, 44, "P", 14, MUR, "end") + _yazi(250, 282, "V", 14)
    cevrim = (f'<path d="M70 80 C110 96 140 108 170 124 C190 150 205 175 222 200 C180 186 140 178 110 172 C96 140 84 112 70 80Z" '
              f'fill="{SARI}" fill-opacity=".85" stroke="{MUR}" stroke-width="2.6"/>')
    oklar = "".join(f'<path d="M{a} {b}l{c} {d}" stroke="{KIR}" stroke-width="3" marker-end="url(#m)"/>' for a, b, c, d in
                    [(118, 101, 14, 7), (194, 160, 7, 12), (170, 184, -16, -3), (92, 135, -4, -14)])
    nok = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" stroke="{MUR}" stroke-width="2"/>' for x, y in [(70, 80), (170, 124), (222, 200), (110, 172)])
    return _svg(eks + cevrim + oklar + nok + _yazi(146, 152, "w", 16, MUR))


def kapak_denge():
    """Derişim–zaman: ürün ve girenler dengede sabitlenir."""
    eks = PANO + f'<path d="M36 260V40M36 260H250" stroke="{MUR}" stroke-width="2.6" marker-end="url(#m)"/>' + _yazi(250, 282, "t", 14) + _yazi(28, 44, "[ ]", 13, MUR, "end")
    a = f'<path d="M38 70 C80 150 120 175 250 178" fill="none" stroke="{MUR}" stroke-width="3.2"/>'
    b = f'<path d="M38 258 C80 170 120 132 250 128" fill="none" stroke="{KIR}" stroke-width="3.2"/>'
    cizgi = f'<path d="M140 50V258" stroke="{MUR}" stroke-width="1.6" stroke-dasharray="5 4"/>' + _yazi(196, 116, "ürün", 12, KIR) + _yazi(196, 200, "giren", 12, MUR)
    ok = f'<g transform="translate(150 60)"><path d="M0 0h70" stroke="{MUR}" stroke-width="2.4" marker-end="url(#m)"/><path d="M72 12h-70" stroke="{MUR}" stroke-width="2.4" marker-end="url(#m)"/></g>'
    return _svg(eks + a + b + cizgi + ok)


def kapak_ib():
    """Terazide örnek ve yanında taneciklerle mol: kütleden sayıya."""
    t = (f'<path d="M135 60V230M70 230h130" stroke="{MUR}" stroke-width="3" stroke-linecap="round"/>'
         f'<path d="M60 90h150" stroke="{MUR}" stroke-width="3" stroke-linecap="round"/><circle cx="135" cy="60" r="6" fill="{SARI}" stroke="{MUR}" stroke-width="2"/>'
         f'<path d="M60 90l-22 52h44zM210 90l-22 52h44z" fill="none" stroke="{MUR}" stroke-width="2"/>'
         f'<path d="M34 142a26 10 0 0 0 52 0zM184 142a26 10 0 0 0 52 0z" fill="#fdecea" stroke="{MUR}" stroke-width="2.2"/>')
    tan = "".join(f'<circle cx="{x}" cy="{y}" r="5.5" fill="{c}" stroke="{MUR}" stroke-width="1.4"/>' for x, y, c in
                  [(50, 132, KIR), (62, 128, SARI), (74, 132, KIR), (56, 120, SARI), (68, 118, KIR)])
    ag = f'<rect x="196" y="118" width="28" height="22" rx="3" fill="{SARI}" stroke="{MUR}" stroke-width="2"/>' + _yazi(210, 134, "1 g", 10)
    return _svg(t + tan + ag + _yazi(135, 270, "n = m / M", 16, MUR))


KAPAK_EK = {"organik": kapak_organik, "fizikokimya": kapak_fizikokimya, "denge": kapak_denge, "ib": kapak_ib}


CSS = """
@page { size: __BOY__; margin: __KENAR__;
  @bottom-left { content: "www.ferrumone.com  |  __DERS__"; color: #8a7f7d; font: 7.5pt "Avenir Next", Arial }
  @bottom-right { content: counter(page); color: #8a7f7d; font: 600 8pt "Avenir Next", Arial } }
@page kapak { margin: 0; @bottom-left { content: none } @bottom-right { content: none } }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact }
body { margin: 0; color: #231c1b; font: 9.6pt/1.42 "Avenir Next", Avenir, Arial, sans-serif }
sub, sup { font-size: .72em; line-height: 0 } sub { vertical-align: -.22em } sup { vertical-align: .38em }
a { color: #a01a13; text-decoration: none }
.kapak { page: kapak; height: __YUK__; position: relative; overflow: hidden; break-after: page; background: #fff }
.kapak .bant { position: absolute; inset: 0 0 auto 0; height: 44%; background: #b71f18 }
.kapak .kb { position: absolute; left: 16mm; top: 16mm; color: #fff }
.kapak .kb small { font-size: 10pt; letter-spacing: .4mm; font-weight: 600; opacity: .9 }
.kapak h1 { font-size: 40pt; line-height: 1; margin: 5mm 0 3mm; font-weight: 800 }
.kapak .tur { font-size: 15pt; font-weight: 500 }
.kapak .cizim { position: absolute; right: 14mm; top: 21%; width: 40% }
.kapak .liste { position: absolute; left: 16mm; right: 16mm; top: 58%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1.6mm 8mm; font-size: 10pt }
.kapak .liste div { min-width: 0 }
.kapak .liste div { display: flex; gap: 2.5mm; border-bottom: .3mm solid #eee5e3; padding-bottom: 1.2mm }
.kapak .liste b { color: #b71f18; min-width: 6mm }
.kapak .liste.sik { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1mm 6mm; font-size: 8.2pt; top: 56% } .kapak .liste.sik b { min-width: 9mm }
.kapak .liste.sik div span { white-space: nowrap; overflow: hidden; text-overflow: ellipsis }
.kapak .liste .on { font-weight: 700 }
.kapak .sayi { position: absolute; left: 16mm; bottom: 34mm; font-size: 12pt; color: #6d6260 }
.kapak .sayi b { display: block; color: #231c1b; font-size: 15pt; margin-bottom: 1mm }
.kapak .ornek-not { position: absolute; left: 16mm; bottom: 16mm; background: #fff1cc; border: .4mm solid #231c1b; border-radius: 2mm; padding: 2mm 4mm; font-size: 9.5pt }
.kapak .marka { position: absolute; right: 16mm; bottom: 16mm; font-weight: 800; font-size: 14pt; color: #b71f18 }
h2.bolumb { font-size: 18pt; margin: 0 0 4mm; color: #231c1b; border-bottom: 1mm solid #b71f18; padding-bottom: 2mm }
.icindekiler { break-after: page }
.icindekiler .modul { margin: 5mm 0 1.5mm; font-size: 8.5pt; letter-spacing: .3mm; color: #8a7f7d; font-weight: 700; text-transform: uppercase }
.icindekiler .un { display: grid; grid-template-columns: 11mm 1fr auto; gap: 2mm; align-items: baseline; padding: 1.6mm 0; border-bottom: .25mm solid #eee5e3 }
.icindekiler .un .n { font-weight: 800; color: #b71f18; font-size: 12pt }
.icindekiler .un.pasif { color: #a69c9a } .icindekiler .un.pasif .n { color: #d8c9c6 }
.icindekiler .un small { color: #8a7f7d }
.acilis { break-before: page; break-after: page }
.acilis .dev { font-size: 64pt; font-weight: 800; color: #b71f18; line-height: .9 }
.acilis h2 { font-size: 26pt; margin: 2mm 0 1mm }
.acilis .kunye { color: #6d6260; margin-bottom: 6mm }
.acilis .hedef { background: #fff1cc; border: .4mm solid #231c1b; border-radius: 3mm; padding: 3.5mm 4.5mm; margin-bottom: 5mm }
.acilis .hedef b { display: block; margin-bottom: 1mm }
.acilis .harita { columns: 2; column-gap: 8mm; margin: 4mm 0 }
.acilis .harita a { display: block; color: #231c1b; padding: .8mm 0; break-inside: avoid }
.acilis .harita a span { color: #b71f18; font-weight: 700; display: inline-block; min-width: 12mm }
.acilis .sayilar { display: flex; gap: 4mm; margin-top: 5mm }
.acilis .sayilar div { flex: 1; border: .4mm solid #231c1b; border-radius: 3mm; padding: 2.5mm 3mm }
.acilis .sayilar b { display: block; font-size: 17pt; color: #b71f18; line-height: 1.1 }
.kisim { break-before: page }
.kisim > .bas { display: flex; align-items: center; gap: 3mm; margin-bottom: 4mm }
.kisim > .bas span { background: #b71f18; color: #fff; font-weight: 700; border-radius: 1.6mm; padding: .8mm 2.6mm; font-size: 9pt }
.kisim > .bas h2 { margin: 0; font-size: 16pt }
.notlar h3 { font-size: 13pt; margin: 6mm 0 2mm; padding-top: 1mm; border-top: .5mm solid #231c1b; break-after: avoid }
.notlar h4 { font-size: 10.5pt; margin: 4mm 0 1.2mm; break-after: avoid }
.notlar .no { color: #b71f18; font-weight: 800; margin-right: 1mm }
.notlar p { margin: 0 0 2mm; text-align: justify }
.notlar ul, .notlar ol { margin: 0 0 2mm; padding-left: 5mm } .notlar li { margin-bottom: .8mm }
.notlar li::marker { color: #b71f18 }
table.nt { width: 100%; border-collapse: collapse; margin: 2mm 0 3.5mm; font-size: 8.6pt; break-inside: avoid }
table.nt th { background: #231c1b; color: #fff; text-align: left; padding: 1.2mm 2mm; font-weight: 600 }
table.nt td { padding: 1.1mm 2mm; border-bottom: .25mm solid #e6dedc; vertical-align: top }
table.nt tr:nth-child(even) td { background: #faf6f5 }
.ornek { border: .5mm solid #231c1b; border-radius: 3mm; padding: 3.5mm 4.5mm; margin-bottom: 5mm; box-decoration-break: clone; -webkit-box-decoration-break: clone }
.ornek header, .ornek-soru, .ornek div[class^="ad-"] { break-inside: avoid } .ornek header { break-after: avoid }
.ornek header { display: flex; align-items: baseline; gap: 2.5mm; margin-bottom: 2mm }
.ornek h3 { margin: 0; font-size: 11pt; flex: 1 } .ornek .ref { font-size: 8.5pt }
.ornek p { margin: 0 0 1.5mm } .ornek ol, .ornek ul { margin: .5mm 0 1.5mm; padding-left: 5mm }
.ornek-soru { margin-bottom: 2.5mm }
.ornek div[class^="ad-"] { border-left: 1.2mm solid #e6dedc; padding: .5mm 0 .5mm 3mm; margin-bottom: 2mm }
.ornek div[class^="ad-"] > b { font-size: 8.5pt; letter-spacing: .3mm; text-transform: uppercase; color: #6d6260 }
.ornek .ad-sonuc { border-color: #b71f18 !important; background: #fdf1ef } .ornek .ad-sonuc > b { color: #b71f18 !important }
.ornek .ad-tuzak { border-color: #f4c64a !important; background: #fffaeb }
.etiket { background: #b71f18; color: #fff; font-weight: 800; border-radius: 1.6mm; padding: .4mm 2.2mm; font-size: 9pt; white-space: nowrap }
.soru { border-bottom: .3mm solid #e6dedc; padding: 3mm 0 3.5mm; break-inside: avoid }
.ust { display: flex; align-items: center; gap: 2.5mm; margin-bottom: 2mm; font-size: 8.6pt }
.yildiz { color: #b71f18; letter-spacing: .3mm } .yildiz i { color: #e6dedc; font-style: normal }
.ust .konu { color: #6d6260; flex: 1 }
.baglar { display: flex; gap: 3mm }
.git { font-weight: 700; border: .35mm solid #b71f18; border-radius: 1.6mm; padding: .2mm 2mm }
.govde.gorselli { display: grid; grid-template-columns: 1fr 58mm; gap: 5mm; align-items: start }
.govde.gorselli .gorsel { order: 2; margin: 0 }
.gorsel img { max-width: 100%; max-height: 62mm; display: block; margin: auto }
.metin p { margin: 0 0 1.8mm; text-align: justify }
.metin table.ft { border-collapse: collapse; margin: 1mm 0 2mm; font-size: 8.6pt }
.metin table.ft th, .metin table.ft td { border: .25mm solid #cfc5c3; padding: .8mm 1.8mm }
.sec { display: grid; gap: 1.2mm 4mm; margin-top: 1.5mm }
.sec.s5 { grid-template-columns: repeat(5, 1fr) } .sec.s3 { grid-template-columns: repeat(3, 1fr) } .sec.s1 { grid-template-columns: 1fr }
.sec > div { display: flex; gap: 1.6mm; align-items: baseline }
.harf { display: inline-grid; place-items: center; width: 4.6mm; height: 4.6mm; flex: none; border: .35mm solid #231c1b; border-radius: 50%; font-size: 7.6pt; font-weight: 700 }
.harf.k { width: 4mm; height: 4mm; font-size: 7pt }
.ara { font-size: 10.5pt; font-weight: 700; margin: 6mm 0 1mm; color: #6d6260 }
.cozumler { columns: 2; column-gap: 7mm; column-rule: .25mm solid #e6dedc }
.cozum { break-inside: avoid; margin-bottom: 4mm; font-size: 8.8pt }
.cozum p { margin: 0 0 1.4mm } .cozum .cel { background: #faf6f5; border-radius: 2mm; padding: 1.6mm 2.4mm; margin: 1.5mm 0 }
.cozum .cel b { display: block; font-size: 8pt; color: #6d6260; margin-bottom: .8mm }
.cozum .cel p { margin: 0 0 .8mm; display: flex; gap: 1.4mm; align-items: baseline }
.cevap { display: inline-block; border: .5mm solid #b71f18; color: #b71f18; border-radius: 1.6mm; padding: .4mm 2.6mm; font-weight: 700; font-size: 8.5pt; letter-spacing: .3mm }
.cevap b { font-size: 10pt; margin-left: 1mm }
.parca-l { list-style: none; padding: 0; margin: 1.5mm 0 0 } .parca-l li { margin: 0 0 1.2mm } .parca-l .pn { color: #8a7f7d; float: right }
.ms { margin: 0 0 1.6mm } .ms ul { margin: .4mm 0 0; padding-left: 4.5mm } .ms i { color: #6d6260; font-size: 8pt }
.uyari { font-size: 7.5pt; color: #6d6260; margin-top: 2mm }
.anahtar { display: grid; grid-template-columns: repeat(7, 1fr); gap: 1.5mm; margin-top: 3mm }
.anahtar a { border: .35mm solid #231c1b; border-radius: 1.6mm; padding: .8mm 1.8mm; color: #231c1b; display: flex; justify-content: space-between }
.anahtar a b { color: #b71f18 }
"""


def _baslik_buyut(t):
    return t[:1].upper() + t[1:]


# ---------- hat yükleyicileri: her biri kitap bilgisi ve ünite listesi verir ----------
def uni_yukle(ders):
    tus = ders in TUS
    ad = TUS.get(ders) or DERS_AD.get(ders, ders)
    tum = sorted((json.loads((p / "sorular.json").read_text(encoding="utf-8")) for p in UNI.iterdir()
                  if (p / "sorular.json").exists() and p.name[:1] != "_"), key=lambda d: d.get("bolum", 0))
    tum = [d for d in tum if isinstance(d, dict) and
           ((d.get("ders") == "TUS" and d.get("modul") == ad) if tus else d.get("ders") == ders)]
    cizim = "biyokimya" if tus else {"ORG1": "organik", "FK1": "fizikokimya"}.get(ders, "gaz")
    kitap_b = dict(ad=ad, dil="tr", ust="TUS · TIPTA UZMANLIK SINAVI" if tus else "ÜNİVERSİTE · FEN, MÜHENDİSLİK, TIP",
                   cizim=cizim, alt="konu notu, çözümlü klinik vaka, adım adım çözüm" if tus else "konu notu, çözümlü örnek, adım adım çözüm",
                   moduller=not tus, ornekler="Çözümlü klinik vakalar" if tus else "Çözümlü örnekler",
                   ornek_n="çözümlü vaka" if tus else "çözümlü örnek")
    uniteler = []
    for d in tum:
        k = UNI / d["klasor"]

        def doldur(d=d, k=k):
            notm = (k / "ders_notu.md").read_text(encoding="utf-8")
            _, hedef, kopru, kalan = not_bolumleri(notm)
            koz = (k / "cozumlu_problemler.md").read_text(encoding="utf-8") if (k / "cozumlu_problemler.md").exists() else ""
            if tus:
                kn = ad + (" · Köprü: " + d["kopru_kaynagi"] if d.get("kopru_kaynagi", "—") not in ("—", "") else "")
            else:
                kn = f'{ad} · Modül {d.get("modul", "")} · Hafta {d.get("hafta", "")} · Lise köprüsü: {d.get("lise_koprusu", "—")}'
            ara = "Liseden köprü soruları" if re.search(r"Liseden", kopru) else "Önceki derslerden köprü soruları"
            return dict(kunye=kn, hedef=hedef, kopru_md=kopru, kalan_md=kalan, cozumlu_md=koz,
                        sorular=d["sorular"], kopru_s=d.get("kopru", []), kopru_ara=ara)
        uniteler.append(dict(no=str(d["bolum"]), anahtar=d["klasor"], ad=_baslik_buyut(d["blok"]), modul=d.get("modul"),
                             sag="" if d.get("hafta", "—") in ("—", "") else "hafta " + d["hafta"], klasor=k,
                             n_soru=len(d["sorular"]) + len(d.get("kopru", [])), doldur=doldur))
    return kitap_b, uniteler


def oli_yukle(_):
    uniteler = []
    for k in sorted(p for p in OLI.iterdir() if (p / "konu_notu.md").exists()):
        notm = (k / "konu_notu.md").read_text(encoding="utf-8")
        ilk = notm.splitlines()[0]
        m = re.search(r"Blok\s+(\d+)", ilk)
        no = int(m[1]) if m else 17
        ad = re.sub(r"^#\s*(Olimpiyat\s*·\s*)?(Blok\s+\d+\s*·\s*)?", "", ilk)
        ad = re.sub(r"\s*(·\s*)?\(?[Kk]onu notu\)?|\s*\(Modül.*\)$", "", ad).strip(" ·")
        d = json.loads((k / "sorular.json").read_text(encoding="utf-8"))
        modul = re.search(r"\*\*Modül:\*\*\s*([^·*]+)", notm)

        def doldur(k=k, notm=notm, d=d):
            satir = notm.splitlines()
            kapsam = next((l.split(":**", 1)[1].strip() for l in satir if l.startswith("**Kapsam:**")), "")
            ust = next((l for l in satir if l.startswith("**Modül:**")), "")
            govde = "\n".join(l for l in satir[1:] if not l.startswith(("**Modül:**", "**Kapsam:**")))
            parca = re.split(r"(?m)^(?=## )", govde)
            kopru = next((p for p in parca if re.match(r"## 0\.", p)), "")
            kalan = "".join(p for p in parca if p is not kopru and p.startswith("## "))
            koz = (k / "cozumlu_ornekler.md").read_text(encoding="utf-8") if (k / "cozumlu_ornekler.md").exists() else ""
            kn = "Kimya Olimpiyatı · " + re.sub(r"\*\*", "", ust).replace("Modül:", "Modül").replace("Hafta:", "Hafta").replace("Profil:", "Profil")
            return dict(kunye=kn, hedef=kapsam, kopru_md=kopru, kalan_md=kalan, cozumlu_md=koz,
                        sorular=d["sorular"], kopru_s=[], kopru_ara="")
        uniteler.append(dict(no=str(no), anahtar=k.name, ad=_baslik_buyut(ad), modul=(modul[1].strip() if modul else ""), sag="",
                             klasor=k, n_soru=len(d["sorular"]), doldur=doldur))
    uniteler.sort(key=lambda u: int(u["no"]))
    kitap_b = dict(ad="Kimya Olimpiyatı", dil="tr", ust="TÜBİTAK 1. VE 2. AŞAMA · IChO HAZIRLIK", cizim="denge",
                   alt="konu notu, çözümlü örnek, adım adım çözüm", moduller=True, ornekler="Çözümlü örnekler", ornek_n="çözümlü örnek")
    return kitap_b, uniteler


def ib_soru(it):
    """havuz.json maddesini kitap sorusuna çevirir."""
    zor = {"kolay": "temel", "orta": "orta", "zor": "zor"}.get(it.get("difficulty"), "")
    q = dict(no=it["id"].rsplit("-", 1)[1].lstrip("0"), zorluk=zor, kok=it.get("stem") or "",
             alt_baslik=f'Paper {it["paper"]} · {it.get("level", "")} · {it.get("marks")} mark{"s" if it.get("marks", 1) > 1 else ""}',
             secenekler=it.get("options") or [], cevap=it.get("correct") or "", celdiriciler=it.get("distractors") or {},
             aciklama=it.get("explanation") or "", figure=it.get("figure") or {}, _parcalar=it.get("parts") or [], _puan=it.get("marks"))
    st = it.get("stimulus")
    if isinstance(st, dict) and st.get("type") == "table":
        q["tablo"] = {"baslik": st["headers"], "satirlar": st["rows"], "paragraf": 1}
    elif isinstance(st, dict) and st.get("text"):
        q["kok"] += "\n\n" + st["text"]
    return q


def ib_yukle(_):
    uniteler = []
    for k in sorted(p for p in IB.iterdir() if p.is_dir() and not p.name.endswith("_HL") and (p / "sorular.md").exists()):
        ilk = (k / "sorular.md").read_text(encoding="utf-8").splitlines()[0]
        kod = k.name.split("_")[0]
        ad = re.sub(r"^#\s*\S+\s*·?\s*", "", ilk).split(" · ")[0].strip()

        def doldur(k=k):
            notm = (k / "ders_notu.md").read_text(encoding="utf-8")
            satir = notm.splitlines()
            rehber = next((l.split(":**", 1)[1].strip() for l in satir if l.startswith("**Guiding question:**")), "")
            meb = next((l.split(":**", 1)[1].strip() for l in satir if l.startswith("**MEB karşılığı:**")), "")
            seviye = next((re.sub(r"\s*\(.*", "", l.split(":**", 1)[1]).strip() for l in satir if l.startswith("**Level:**")), "")
            govde = notm.split("\n---\n", 1)[1] if "\n---\n" in notm else notm
            havuz = json.loads((k / "havuz.json").read_text(encoding="utf-8"))
            sira = {"1A": 0, "1B": 1, "2": 2}
            its = sorted((i for i in havuz["items"] if i.get("pool") == "practice"), key=lambda i: (sira.get(i["paper"], 9), i["id"]))
            return dict(kunye=f"IB Chemistry · {seviye} · MEB: {meb}", hedef=rehber, kopru_md="", kalan_md=govde,
                        cozumlu_md="", sorular=[ib_soru(i) for i in its], kopru_s=[], kopru_ara="")
        n = len(json.loads((k / "havuz.json").read_text(encoding="utf-8")).get("items", [])) if (k / "havuz.json").exists() else 0
        uniteler.append(dict(no=kod, anahtar=k.name, ad=ad, modul={"S": "Structure", "R": "Reactivity"}[kod[0]], sag="",
                             klasor=k, n_soru=n, doldur=doldur, notu_var=(k / "ders_notu.md").exists()))
    kitap_b = dict(ad="IB Chemistry", dil="en", ust="IB DIPLOMA PROGRAMME · SL AND HL", cizim="ib",
                   alt="notes, practice questions, markscheme", moduller=True, ornekler="Worked examples", ornek_n="worked examples",
                   uyari="Developed independently, not endorsed by the International Baccalaureate (IB).")
    return kitap_b, uniteler


def yukle(ders):
    if ders == "OLI":
        return oli_yukle(ders)
    if ders == "IB":
        return ib_yukle(ders)
    return uni_yukle(ders)


def kitap(ders, bloklar, boy):
    global L
    kb, tum = yukle(ders)
    L = ETIKET[kb["dil"]]
    ders_ad = kb["ad"]
    secili = [u for u in tum if not bloklar or u["anahtar"] in bloklar]
    if not secili:
        raise SystemExit(f"Blok bulunamadı: {bloklar}. Seçenekler: {', '.join(u['anahtar'] for u in tum)}")
    toplam_soru = sum(u["n_soru"] for u in tum)
    toplam_cizim = sum(len(list((u["klasor"] / "gorseller").glob("*.svg"))) for u in tum if (u["klasor"] / "gorseller").exists())
    birim = L["unite"]

    # kapak
    ornek = (f'<div class="ornek-not">{L["ornek_bolum"]}: {birim} {secili[0]["no"]} · {html.escape(secili[0]["ad"])}</div>'
             if bloklar and len(secili) < len(tum) else "")
    sayi = (f'{len(tum)} topics · {toplam_soru} questions · {toplam_cizim} figures' if kb["dil"] == "en"
            else f'{len(tum)} ünite · {toplam_soru} soru · {toplam_cizim} çizim')
    govde = (f'<section class="kapak"><div class="bant"></div><div class="kb"><small>{kb["ust"]}</small>'
             f'<h1>{ders_ad}</h1><div class="tur">{L["kitap"]}</div></div>'
             f'<div class="cizim">{kapak_cizim(kb["cizim"])}</div>'
             f'<div class="sayi"><b>{sayi}</b>{kb["alt"]}{"<div class=uyari>" + kb["uyari"] + "</div>" if kb.get("uyari") else ""}</div>'
             f'<div class="liste{" sik" if len(tum) > 14 else ""}">' + "".join(
                 f'<div class="{"on" if u in secili and bloklar else ""}"><b>{u["no"]}</b><span>{html.escape(u["ad"])}</span></div>' for u in tum) + '</div>'
             f'{ornek}<div class="marka">Ferrum</div></section>')

    # içindekiler
    ic_html, modul = f'<section class="icindekiler"><h2 class="bolumb">{L["icindekiler"]}</h2>', None
    for u in tum:
        if kb["moduller"] and u.get("modul") != modul:
            modul = u.get("modul")
            ic_html += f'<div class="modul">{"" if kb["dil"] == "en" or not modul else "Modül "}{html.escape(modul or "")}</div>'
        aktif = u in secili
        ic_html += (f'<{"a href=#u-" + u["no"] if aktif else "div"} class="un{"" if aktif else " pasif"}">'
                    f'<span class="n">{u["no"]}</span><span>{html.escape(u["ad"])}</span><small>{u["sag"]}</small></{"a" if aktif else "div"}>')
    govde += ic_html + "</section>"

    for u in secili:
        b, klasor = u["no"], u["klasor"]
        v = u["doldur"]()
        kalan, sorular, kopru_s = v["kalan_md"], v["sorular"], v["kopru_s"]
        n_ornek = len(re.findall(r"(?m)^## (?:Problem|Vaka|Örnek)", v["cozumlu_md"]))
        harita = "".join(f'<a href="#{bolum_id(n)}"><span>{b}.{n}</span>{ic(t)}</a>' for n, t in basliklar(kalan))
        hedef = v["hedef"]
        kutular = f'<div><b>{len(basliklar(kalan))}</b>{L["baslik_n"]}</div>'
        if n_ornek:
            kutular += f'<div><b>{n_ornek}</b>{kb["ornek_n"]}</div>'
        kutular += (f'<div><b>{len(sorular) + len(kopru_s)}</b>{L["soru_n"]}</div>'
                    f'<div><b>{len(list((klasor / "gorseller").glob("*.svg")))}</b>{L["cizim_n"]}</div>')
        govde += (f'<section class="acilis" id="u-{b}"><div class="dev">{b}</div><h2>{html.escape(u["ad"])}</h2>'
                  f'<div class="kunye">{html.escape(v["kunye"])}</div>'
                  + (f'<div class="hedef"><b>{L["ogren"]}</b>{ic(_baslik_buyut(hedef))}</div>' if hedef else "")
                  + f'<div class="notlar">{md(v["kopru_md"], b)}</div><div class="harita">{harita}</div>'
                  f'<div class="sayilar">{kutular}</div></section>')
        govde += f'<section class="kisim notlar"><div class="bas"><span>{birim} {b}</span><h2>{L["anlatim"]}</h2></div>{md(kalan, b)}</section>'
        if v["cozumlu_md"]:
            govde += f'<section class="kisim"><div class="bas"><span>{birim} {b}</span><h2>{kb["ornekler"]}</h2></div>{cozumlu(v["cozumlu_md"], b)}</section>'
        govde += f'<section class="kisim"><div class="bas"><span>{birim} {b}</span><h2>{L["sorular"]}</h2></div>'
        govde += "".join(soru_html(q, f"{b}.{q['no']}", klasor, "test") for q in sorular)
        if kopru_s:
            govde += f'<div class="ara">{v["kopru_ara"]}</div>' + "".join(
                soru_html(q, f"{b}.K{q['no']}", klasor, "kopru") for q in kopru_s)
        govde += "</section>"
        govde += f'<section class="kisim"><div class="bas"><span>{birim} {b}</span><h2>{L["cozumler"]}</h2></div><div class="cozumler">'
        govde += "".join(cozum_html(q, f"{b}.{q['no']}", "test") for q in sorular)
        govde += "".join(cozum_html(q, f"{b}.K{q['no']}", "kopru") for q in kopru_s)
        anahtar = [(f"{b}.{q['no']}", q) for q in sorular if q.get("cevap")] + [(f"{b}.K{q['no']}", q) for q in kopru_s]
        govde += f'</div><div class="ara">{L["anahtar"]}</div><div class="anahtar">' + "".join(
            f'<a href="#s-{k}">{k} <b>{q["cevap"]}</b></a>' for k, q in anahtar) + "</div></section>"

    olcu = {"a4": ("A4", "15mm 15mm 16mm", "297mm"), "tablet": ("200mm 267mm", "11mm 11mm 13mm", "267mm")}[boy]
    css = CSS.replace("__BOY__", olcu[0]).replace("__KENAR__", olcu[1]).replace("__YUK__", olcu[2]).replace("__DERS__", ders_ad)
    return (f'<!doctype html><html lang="{kb["dil"]}"><head><meta charset="utf-8"><title>{ders_ad} · {L["kitap"]}</title>'
            f'<style>{css}</style></head><body>{govde}</body></html>')



def sinav_bul(ad):
    ad = ad.removesuffix(".json") + ".json"
    for kok in (ROOT / "universite" / "sinavlar", IB.parent / "sinavlar"):
        if (kok / ad).exists():
            return kok / ad
    raise SystemExit(f"Sınav bulunamadı: {ad} (universite/sinavlar ya da ib/sinavlar)")


def _uni_bloklar():
    """Bütün üniversite ve TUS blokları: klasör → (bölüm no, ad, yol)."""
    out = {}
    for p in UNI.iterdir():
        if (p / "sorular.json").exists() and p.name[:1] != "_":
            d = json.loads((p / "sorular.json").read_text(encoding="utf-8"))
            if isinstance(d, dict):
                out[p.name] = dict(no=str(d.get("bolum", "")), ad=_baslik_buyut(d.get("blok", p.name)), yol=p, ders=d.get("ders"), modul=d.get("modul"))
    return out


def _onem(pay):
    return ("Çok önemli", "o3") if pay >= .15 else ("Önemli", "o2") if pay >= .08 else ("Az", "o1")


def sinav_kapak(s, cs, kl, kl_u, baslik, ust, bilgi, cizim, ib):
    """Sınav çalışma kağıdının kapağı: sayılar, ünite ağırlığı (önem), zorluk, içindekiler."""
    dag = {}
    for q in cs:
        d = dag.setdefault(q["_u"][0], dict(ad=q["_u"][1], n=0, p=0, k=0))
        d["n"] += 1
        d["p"] += q["_p"]
    for k in kl:
        b = kl_u.get(k.get("bolum"))
        d = dag.setdefault(b["no"] if b else "?", dict(ad=b["ad"] if b else k.get("bolum", "?"), n=0, p=0, k=0))
        d["k"] += k.get("puan", 0)
        d["p"] += k.get("puan", 0)
    top = sum(d["p"] for d in dag.values()) or 1
    def sira(x):
        try:
            return (0, float(x.replace("S", "1").replace("R", "2")) if not x[0].isdigit() else float(x))
        except ValueError:
            return (1, 0)
    en = max(d["p"] for d in dag.values()) or 1
    satir = ""
    for no, d in sorted(dag.items(), key=lambda t: sira(t[0])):
        pay = d["p"] / top
        on, sinif = _onem(pay)
        if ib:
            on = {"o3": "High", "o2": "Medium", "o1": "Low"}[sinif]
        kls = (f' + K {d["k"]} p' if d["k"] else "")
        satir += (f'<tr><td class="no">{html.escape(str(no))}</td><td class="ad">{html.escape(d["ad"])}</td>'
                  f'<td>{d["n"]}{kls}</td><td>{d["p"]}</td>'
                  f'<td class="cubuk"><i style="width:{d["p"] / en * 100:.0f}%"></i><span>%{pay * 100:.0f}</span></td>'
                  f'<td><b class="{sinif}">{on}</b></td></tr>')
    zr = {"temel": 0, "orta": 0, "zor": 0}
    for q in cs:
        z = q.get("zorluk") or q.get("difficulty") or "orta"
        zr[{"kolay": "temel", "easy": "temel", "medium": "orta", "hard": "zor"}.get(z, z)] = zr.get(z, 0) + 1
    zr = {k: v for k, v in zr.items() if k in ("temel", "orta", "zor")}
    zt = sum(zr.values()) or 1
    zorluk = "".join(f'<div class="z-{k}" style="flex:{v}"><b>{v}</b> {k}</div>' for k, v in zr.items() if v)
    E = ib
    basl = ("Topic", "Questions", "Marks", "Share", "Weight") if E else ("Ünite", "Soru", "Puan", "Pay", "Önem")
    icerik = [("#formul", "Data booklet" if E else "Formül kağıdı"), ("#sorular", "Questions" if E else "Sorular")]
    if kl:
        icerik.append(("#s-K1", "Klasik sorular"))
    icerik += [("#cozumler", "Markscheme" if E else "Çözümler"), ("#anahtar", "Answer key" if E else "Cevap anahtarı")]
    adim = (["Read the data booklet once.", "Sit the paper in the time given, no notes.", "Mark it with the markscheme; redo what you missed."] if E else
            ["Formül kağıdını bir kez baştan sona oku.", "Süre tut, kitaba bakmadan çöz.", "Çözümlerle puanla; yanlışlarını ünitesinden tekrar et."])
    return (f'<section class="kapak sk-kapak"><div class="bant"></div><div class="kb"><small>{ust}</small>'
            f'<h1>{html.escape(baslik.split(" · ")[0])}</h1><div class="tur">{html.escape(" · ".join(baslik.split(" · ")[1:]))}'
            f'{"" if E else " · çalışma kağıdı"}</div></div><div class="cizim">{kapak_cizim(cizim)}</div>'
            f'<div class="sk-govde"><div class="sk-bilgi">' + "".join(f"<div><b>{a}</b>{b}</div>" for a, b in bilgi) + '</div>'
            f'<h3>{"What the paper covers" if E else "Hangi ünite ne kadar önemli?"}</h3>'
            f'<table class="agirlik"><tr><th></th><th>{basl[0]}</th><th>{basl[1]}</th><th>{basl[2]}</th><th>{basl[3]}</th><th>{basl[4]}</th></tr>{satir}</table>'
            f'<div class="sk-alt"><div><h4>{"Difficulty" if E else "Zorluk"}</h4><div class="zorluk">{zorluk}</div></div>'
            f'<div><h4>{"Contents" if E else "İçindekiler"}</h4><ol class="ic">' + "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in icerik) + '</ol></div>'
            f'<div><h4>{"How to use" if E else "Nasıl çalışmalı?"}</h4><ol class="adim">' + "".join(f"<li>{a}</li>" for a in adim) + '</ol></div></div>'
            f'</div><div class="marka">www.ferrumone.com</div></section>')


def formul_kagidi(ders, s, cs, kl_u, ib):
    """Sınavın başına formül kağıdı: universite/formul/<ders>.json (yalnız sınavın üniteleri); IB'de data booklet."""
    if ib:
        db = s.get("data_booklet") or {}
        kut = " · ".join(f"{k} {v}" for k, v in db.items() if isinstance(v, (int, float)))
        sab = "".join(f'<tr><td>{ic(k)}</td><td>{ic(v)}</td></tr>' for k, v in db.items() if not isinstance(v, (int, float)))
        return (f'<section class="kisim fk" id="formul"><div class="bas"><span>Data</span><h2>Data booklet</h2></div>'
                f'<p class="fk-not">Values used in this paper. Bond enthalpies, ΔH°f and ΔH°c are given in the questions.</p>'
                f'<div class="fk-izgara"><div class="fk-kart sabit"><div class="fk-bas"><b>A<sub>r</sub></b>Relative atomic masses</div><p class="kut">{kut}</p></div>'
                f'<div class="fk-kart sabit"><div class="fk-bas"><b>K</b>Constants and data</div><table>{sab}</table></div></div></section>')
    yol = ROOT / "universite" / "formul" / f"{ders}.json"
    if not yol.exists():
        print(f"uyarı: formül kağıdı yok ({yol.relative_to(ROOT)}); kağıt formülsüz basıldı", file=sys.stderr)
        return ""
    f = json.loads(yol.read_text(encoding="utf-8"))
    bl = _uni_bloklar()
    kapsam = set(s.get("kapsam") or []) | {q.get("_kl") for q in cs} | {b["yol"].name for b in kl_u.values() if b}
    kartlar = ""
    for u in f["uniteler"]:
        if kapsam and u["klasor"] not in kapsam:
            continue
        b = bl.get(u["klasor"], dict(no="", ad=u["klasor"]))
        n = sum(1 for q in cs if q.get("_kl") == u["klasor"])
        kartlar += (f'<div class="fk-kart"><div class="fk-bas"><b>{b["no"]}</b>{html.escape(b["ad"])}'
                    f'{f"<em>{n} soru</em>" if n else ""}</div><table>'
                    + "".join(f'<tr><td class="f">{ic(r["f"])}</td><td class="a">{ic(r["a"])}</td></tr>' for r in u["satirlar"])
                    + "</table>" + (f'<p class="dk">{ic(u["dikkat"])}</p>' if u.get("dikkat") else "") + "</div>")
    sab = "".join(f'<tr><td class="f">{ic(a)}</td><td class="a">{ic(b)}</td></tr>' for a, b in f.get("sabitler", []))
    kartlar += (f'<div class="fk-kart sabit"><div class="fk-bas"><b>K</b>Sabitler ve dönüşümler</div><table>{sab}</table>'
                + (f'<p class="kut"><b>Atom kütleleri (g/mol):</b> {ic(f["kutleler"])}</p>' if f.get("kutleler") else "") + "</div>")
    return (f'<section class="kisim fk" id="formul"><div class="bas"><span>Formül</span><h2>{html.escape(f.get("baslik", "Formül kağıdı"))}</h2></div>'
            f'<p class="fk-not">{ic(f.get("not", ""))}</p><div class="fk-izgara">{kartlar}</div></section>')


KAPAK_CSS = """
.sk-kapak .bant { height: 34% } .sk-kapak .cizim { top: 6%; width: 34%; right: 12mm }
.sk-kapak h1 { font-size: 34pt; white-space: nowrap } .sk-kapak .kb { right: 44% }
.sk-bas { break-before: page }
.sk-govde { position: absolute; left: 16mm; right: 16mm; top: 37%; bottom: 24mm; display: flex; flex-direction: column }
.sk-govde .sk-bilgi { margin-bottom: 3mm } .sk-govde .sk-bilgi div { padding: 1.5mm 3mm } .sk-govde .sk-bilgi b { font-size: 14pt }
.sk-govde h3 { font-size: 11pt; margin: 1mm 0 1.5mm; font-weight: 800 }
.sk-govde h4 { font-size: 8.5pt; margin: 0 0 1.2mm; color: #b71f18; letter-spacing: .2mm; text-transform: uppercase }
table.agirlik { width: 100%; border-collapse: collapse; font-size: 8.4pt }
.agirlik th { text-align: left; font-size: 7.4pt; color: #6d6260; font-weight: 600; border-bottom: .4mm solid #231c1b; padding: .6mm 1.5mm }
.agirlik td { border-bottom: .25mm solid #eee5e3; padding: .75mm 1.5mm; white-space: nowrap }
.agirlik td.no { color: #b71f18; font-weight: 800; width: 7mm } .agirlik td.ad { white-space: normal; width: 44% }
.agirlik td.cubuk { width: 26% } .agirlik .cubuk i { display: inline-block; height: 2.6mm; background: #b71f18; border-radius: .6mm; vertical-align: middle; max-width: 70% }
.agirlik .cubuk span { font-size: 7.4pt; color: #6d6260; margin-left: 1.5mm }
.agirlik b { font-size: 7.2pt; padding: .3mm 1.6mm; border-radius: 1mm } .agirlik .o3 { background: #b71f18; color: #fff } .agirlik .o2 { background: #f4c64a } .agirlik .o1 { color: #6d6260; border: .25mm solid #d9cfcd }
.sk-alt { display: grid; grid-template-columns: 1.2fr .8fr 1.2fr; gap: 6mm; margin-top: 7mm }
.zorluk { display: flex; gap: .8mm; font-size: 7.6pt } .zorluk div { border-radius: 1mm; padding: 1mm 1.5mm; white-space: nowrap; min-width: 9mm }
.zorluk b { font-size: 10pt } .z-temel { background: #f3eeec } .z-orta { background: #f4c64a } .z-zor { background: #b71f18; color: #fff }
ol.ic, ol.adim { margin: 0; padding-left: 4mm; font-size: 8.2pt } ol.ic a { color: #231c1b; text-decoration: none; border-bottom: .3mm solid #f4c64a }
.fk-not { font-size: 8.4pt; color: #6d6260; margin: 0 0 3mm }
.fk-izgara { columns: 2; column-gap: 5mm }
.fk-kart { break-inside: avoid; border: .4mm solid #231c1b; border-radius: 2.4mm; margin: 0 0 4mm; overflow: hidden; font-size: 8.3pt }
.fk-bas { background: #b71f18; color: #fff; font-weight: 700; padding: 1.4mm 2.5mm; display: flex; align-items: center; gap: 2mm; font-size: 9pt }
.fk-bas b { background: #fff; color: #b71f18; border-radius: 1mm; padding: 0 1.6mm; font-weight: 800 } .fk-bas em { margin-left: auto; font-style: normal; font-size: 7.4pt; font-weight: 500; opacity: .9 }
.fk-kart table { width: 100%; border-collapse: collapse } .fk-kart td { padding: 1mm 2.5mm; border-bottom: .25mm solid #eee5e3; vertical-align: top }
.fk-kart td.f { font-weight: 600; width: 54% } .fk-kart td.a { color: #6d6260; font-size: 7.6pt }
.fk-kart .dk { margin: 0; background: #fff1cc; padding: 1.4mm 2.5mm; font-size: 7.6pt; border-top: .3mm solid #f4c64a }
.fk-kart.sabit .fk-bas { background: #231c1b } .fk-kart.sabit .fk-bas b { color: #231c1b } .fk-kart .kut { margin: 0; padding: 1.4mm 2.5mm; font-size: 7.6pt }
"""

def sinav_kagidi(yol, boy):
    """Sınav (üniversite vize/final, TUS deneme, IB mock) için çalışma kağıdı: sorular, çözümler, klasik ve anahtar."""
    global L
    s = json.loads(Path(yol).read_text(encoding="utf-8"))
    ib = "items" in s
    L = ETIKET["en" if ib else "tr"]
    if ib:
        klasor = {p.name.split("_")[0]: p for p in IB.iterdir() if p.is_dir()}
        cs = []
        for it in s["items"]:
            q = ib_soru(it)
            k = klasor.get(it.get("block"))
            q.update(_yer=k or IB, _etiket=f'{it.get("block")} · {q["alt_baslik"]}',
                     _u=(it.get("block", "?"), (k.name.split("_", 1)[-1].replace("_", " ") if k else it.get("block", "?"))), _p=it.get("marks", 1))
            cs.append(q)
        kl, baslik, ust = [], s.get("title", Path(yol).stem), "IB CHEMISTRY · PRACTICE PAPER"
        bilgi = [(len(cs), "questions"), (sum(i.get("marks", 0) for i in s["items"]), "marks"), (s.get("sinav", {}).get("sure_dk", "—"), "minutes")]
        not_ = ("Answer every question. Use the data booklet values given. Then check your answers in the markscheme. "
                + s.get("uyari", ""))
        tur_et = "Markscheme"
        ders_kod, cizim, kl_u = "IB", "ib", {}
    else:
        bloklar = _uni_bloklar()
        ad_ile = {}
        for k, b in bloklar.items():
            ad_ile.setdefault(b["ad"].lower(), b)
        tus = s["ders"].startswith("TUS")
        cs = []
        for q in s["sorular"]:
            b = bloklar.get(q.get("_klasor") or "") or ad_ile.get((q.get("_bolum") or "").lower())
            et = (f'Ünite {b["no"]} · ' if b else "") + (q.get("alt_baslik") or "")
            if q.get("not_ref") and b:
                et += f' · Konu {b["no"]}.{q["not_ref"].lstrip("§")}'
            if tus and b:
                et = f'{b["ad"]} · ' + et.split(" · ", 1)[-1]
            cs.append(dict({k: v for k, v in q.items() if k != "not_ref"}, _yer=b["yol"] if b else UNI, _etiket=et,
                           _u=(b["no"], b["ad"]) if b else ("?", q.get("_bolum", "?")), _p=s.get("cs_puan") or 1, _kl=b and b["yol"].name))
        kl = s.get("klasik", [])
        kl_u = {k.get("bolum"): bloklar.get(k.get("bolum")) for k in kl}
        ders_kod = s["ders"]
        cizim = "biyokimya" if tus else {"ORG1": "organik", "FK1": "fizikokimya"}.get(s["ders"], "gaz")
        if tus:
            ilk = next((bloklar.get(q.get("_klasor")) for q in s["sorular"] if bloklar.get(q.get("_klasor"))), None)
            ders_ad = ilk["modul"] if ilk and s["ders"] != "TUS" else "TUS"
            baslik, ust = f"{ders_ad} · Deneme", "ÇALIŞMA KAĞIDI · TUS"
        else:
            fak = {"fen": "Fen Fakültesi", "muh": "Mühendislik", "tip": "Tıp", "tek": "Teknik"}.get(s["fakulte"], s["fakulte"])
            ders_ad = DERS_AD.get(s["ders"], s["ders"])
            baslik = f'{ders_ad} · {"Final" if s["tur"] == "final" else "Vize"} sınavı'
            ust = f"ÇALIŞMA KAĞIDI · {fak.upper()}"
        toplam = len(cs) * s.get("cs_puan", 0) + sum(k.get("puan", 0) for k in kl)
        bilgi = [(len(cs), "çoktan seçmeli" + (f' · {s["cs_puan"]} puan' if s.get("cs_puan") else ""))]
        if kl:
            bilgi.append((len(kl), "klasik soru"))
        bilgi.append((s.get("sure_dk"), "dakika"))
        if toplam:
            bilgi.append((toplam, "puan"))
        not_ = ("Her sorunun yanında hangi ünite ve konu başlığından geldiği yazar; takıldığında kitapta o başlığa dön. "
                "Önce süre tutarak çöz, sonra çözümlere bak.")
        tur_et = "Çözüm"
    kapak = sinav_kapak(s, cs, kl, kl_u, baslik, ust, bilgi, cizim, ib)
    formul = formul_kagidi(ders_kod, s, cs, kl_u, ib)
    ad_satir = ("Name: ______________________ &nbsp; Date: __________" if ib
                else "Ad Soyad: ______________________ &nbsp; Numara: __________ &nbsp; Tarih: __________")
    govde = kapak + formul + (f'<section class="sk-bas"><small>{ust}</small><h1>{html.escape(baslik)}</h1><div class="sk-bilgi">'
             + "".join(f"<div><b>{a}</b>{b}</div>" for a, b in bilgi) + f'</div><div class="sk-ad">{ad_satir}</div>'
             f'<p class="sk-not">{html.escape(not_)}</p></section><section class="sk-sorular" id="sorular">')
    for i, q in enumerate(cs, 1):
        govde += soru_html(dict(q, alt_baslik=q["_etiket"]), str(i), q["_yer"], "test")
    govde += "</section>"
    if kl:
        govde += '<section class="kisim"><div class="bas"><span>Klasik</span><h2>Açık uçlu sorular</h2></div>'
        for j, k in enumerate(kl, 1):
            b = _uni_bloklar().get(k.get("bolum")) if not ib else None
            govde += (f'<article class="soru klasik" id="s-K{j}"><div class="ust"><span class="etiket">K{j}</span>'
                      f'<span class="konu">{("Ünite " + b["no"] + " · ") if b else ""}{ic(k.get("baslik", ""))} · {k.get("puan")} puan</span>'
                      f'<span class="baglar"><a class="git" href="#c-K{j}">{L["cozum"]}</a></span></div>'
                      f'<div class="metin">{hb.paragraphs(k.get("metin", ""))}</div><div class="cevap-alan"></div></article>')
        govde += "</section>"
    govde += f'<section class="kisim" id="cozumler"><div class="bas"><span>{tur_et}</span><h2>{L["cozumler"]}</h2></div><div class="cozumler">'
    govde += "".join(cozum_html(q, str(i), "test") for i, q in enumerate(cs, 1)) + "</div>"
    for j, k in enumerate(kl, 1):
        govde += (f'<article class="cozum klasik-c" id="c-K{j}"><div class="ust"><span class="etiket">K{j}</span>'
                  f'<a class="git" href="#s-K{j}">{L["soru"]}</a></div>{md(k.get("anahtar", ""), "K" + str(j))}</article>')
    govde += f'<div class="ara" id="anahtar">{L["anahtar"]}</div><div class="anahtar">' + "".join(
        f'<a href="#s-{i}">{i} <b>{q["cevap"]}</b></a>' for i, q in enumerate(cs, 1) if q.get("cevap")) + "</div></section>"
    olcu = {"a4": ("A4", "15mm 15mm 16mm", "297mm"), "tablet": ("200mm 267mm", "11mm 11mm 13mm", "267mm")}[boy]
    css = CSS.replace("__BOY__", olcu[0]).replace("__KENAR__", olcu[1]).replace("__YUK__", olcu[2]).replace("__DERS__", baslik) + SK_CSS + KAPAK_CSS
    return (f'<!doctype html><html lang="{"en" if ib else "tr"}"><head><meta charset="utf-8"><title>{html.escape(baslik)}</title>'
            f'<style>{css}</style></head><body>{govde}</body></html>')


def liste():
    """Basılabilecek kitapları ve sınavları yazar; dosya yazmaz."""
    bl = _uni_bloklar()
    dersler = sorted({b["ders"] for b in bl.values() if b["ders"] and b["ders"] != "TUS"})
    print("Üniversite kitapları :", " ".join(dersler))
    print("TUS kitapları        :", " ".join(TUS))
    print("Olimpiyat            : OLI  (bloklar:", " ".join(sorted(p.name for p in OLI.iterdir() if (p / "konu_notu.md").exists())) + ")")
    print("IB                   : IB   (ders notu olan:", " ".join(sorted(p.name for p in IB.iterdir() if (p / "ders_notu.md").exists())) + ")")
    for kok in (ROOT / "universite" / "sinavlar", IB.parent / "sinavlar"):
        print(f"Sınavlar ({kok.relative_to(ROOT)}):", " ".join(sorted(p.stem for p in kok.glob("*.json"))))


SK_CSS = """
.sk-bas { border-top: 3mm solid #b71f18; padding-top: 5mm; margin-bottom: 4mm }
.sk-bas small { color: #b71f18; font-weight: 700; letter-spacing: .4mm; font-size: 8.5pt }
.sk-bas h1 { font-size: 24pt; margin: 1.5mm 0 4mm; font-weight: 800 }
.sk-bilgi { display: grid; grid-template-columns: repeat(4, 1fr); gap: 3mm; margin-bottom: 4mm }
.sk-bilgi div { border: .5mm solid #231c1b; border-radius: 2.5mm; padding: 2mm 3mm; font-size: 8.5pt }
.sk-bilgi b { display: block; font-size: 16pt; color: #b71f18 }
.sk-ad { border-bottom: .3mm solid #e6dedc; padding: 2mm 0; font-size: 9pt }
.sk-not { font-size: 8.5pt; color: #6d6260 }
.klasik .metin p { margin: 0 0 1.5mm } .cevap-alan { height: 70mm; border: .3mm dashed #d9cfcd; border-radius: 2mm; margin-top: 2mm }
.klasik-c { break-inside: auto; margin-top: 6mm } .klasik-c table.nt { font-size: 7.8pt }
"""

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ders", help="liste · GK1, ORG1, FK1 … · TUS kitabı: " + ", ".join(TUS) + " · OLI (olimpiyat) · IB")
    ap.add_argument("--blok", action="append", help="yalnız bu blok klasörü (birden çok verilebilir)")
    ap.add_argument("--boy", choices=["a4", "tablet", "ikisi"], default="ikisi")
    ap.add_argument("--ad", help="çıktı dosyasının adı (varsayılan: ders_blok)")
    ap.add_argument("--sinav", help="sınav çalışma kağıdı: universite/sinavlar/<ad>.json (ör. GK1_fen_final)")
    a = ap.parse_args()
    CIKTI.mkdir(parents=True, exist_ok=True)
    if a.ders in ("liste", "list"):
        return liste()
    if a.sinav:
        yol = sinav_bul(a.sinav)
        for boy in (["a4", "tablet"] if a.boy == "ikisi" else [a.boy]):
            pdf = CIKTI / f"{a.ad or Path(yol).stem + '_calisma'}-{boy}.pdf"
            hb.print_pdf(sinav_kagidi(yol, boy), pdf)
            print(pdf)
        return
    ad = a.ad or (a.ders + ("_" + "_".join(a.blok) if a.blok else ""))
    for boy in (["a4", "tablet"] if a.boy == "ikisi" else [a.boy]):
        metin = kitap(a.ders, a.blok, boy)
        pdf = CIKTI / f"{ad}-{boy}.pdf"
        hb.print_pdf(metin, pdf)
        print(pdf)


if __name__ == "__main__":
    main()
