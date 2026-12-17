#!/usr/bin/env python3
"""Görsel Motoru'nun hazır parçaları: havuzda çizilmiş, onaylanmış çizim türleri. FeWrite klasöründe çalışır.

  gorsel_parca.py bul piston      söze uyan parçalar, örnek sorular ve kopyalanacak çizim verisi
  gorsel_parca.py katalog         standart/Gorsel_Parca_Katalogu.md dosyasını havuzdan yeniler
  gorsel_parca.py levha           output/pdf/Gorsel_Parca_Levhasi.pdf (Chrome gerekir)
"""
import collections, json, os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import havuz

PARCA = {   # kod: (ad, ne anlatır, aranacak sözler)
    "kap": ("Tanecik kabı", "Kapta atom, molekül, iyon; önce–sonra, iki üç kap yan yana", "tanecik model molekül iyon çözelti beher karışım"),
    "modeller": ("Molekül modelleri", "Tek tek molekül ve atom modelleri, adlarıyla", "molekül model atom top çubuk"),
    "molekul-cerceve": ("Çerçeveli molekül", "Kutu içinde molekül ya da etkinleşmiş kompleks", "molekül çarpışma kompleks"),
    "tanecik-levha": ("Tanecik levhası", "Çözünme ve çözeltide taneciklerin dizilişi", "çözünme çözelti iyon su hidratlaşma"),
    "bagmodeli": ("Bağ modeli", "Atomlar arası bağın tanecik gösterimi", "bağ iyonik metalik kovalent"),
    "kristal": ("Kristal örgü", "İyonik örgü", "örgü tuz iyonik kristal"),
    "kesit": ("Madde kesiti", "Metal, tuz ya da maddenin iç yapısı", "metal elektron denizi örgü kesit"),
    "lewis": ("Lewis yapısı", "Nokta yapısı, ortaklanmış ve ortaklanmamış çiftler", "lewis değerlik elektron nokta"),
    "bulut-cifti": ("Elektron bulutu", "Polar ve apolar elektron dağılımı", "polar apolar bulut dipol"),
    "bohr": ("Katman modeli", "Çekirdek ve katmanlarda elektronlar", "katman bohr atom elektron iyon"),
    "orbital": ("Orbital kutuları", "Elektronların orbitallere dağılımı", "orbital elektron dizilimi kutu ok spin"),
    "orbital-sekilleri": ("Orbital biçimleri", "s, p, d orbitallerinin şekli", "orbital şekil küre"),
    "model": ("Atom modelleri", "Dalton, Thomson, Rutherford, Bohr, bulut modeli", "atom modeli tarih dalton thomson"),
    "seviye": ("Enerji düzeyleri", "Katmanlar arası geçiş", "enerji düzeyi ışıma geçiş"),
    "izotop": ("Atom kartı", "Proton, nötron, elektron sayıları; izotop, izobar", "izotop izoton izobar çekirdek"),
    "ptablo": ("Periyodik tablo kesiti", "Seçilen elementlerin yeri", "periyodik tablo grup periyot element"),
    "deney": ("Deney düzeneği", "Beher, tüp, termometre, ısıtıcı ve bağlantılar", "deney düzenek beher tüp ısıtma termometre"),
    "fotograf-sahne": ("Gerçekçi sahne", "Gündelik hayattan ya da laboratuvardan görüntü", "gündelik sahne fotoğraf olay"),
    "cam": ("Laboratuvar malzemesi", "Mezür, erlen, balon joje, büret… adlı ya da adsız", "malzeme cam mezür büret erlen laboratuvar"),
    "sise": ("Etiketli şişe", "Çözelti ya da kimyasal şişesi, etiketi ve işaretleri", "şişe etiket çözelti ilaç"),
    "pikto": ("Güvenlik işareti", "Uyarı işaretleri", "güvenlik uyarı işaret yanıcı zehirli"),
    "terazi": ("Dijital terazi", "Tek tartım", "terazi kütle tartım"),
    "terazi3": ("Tartım dizisi", "Önce–sonra ya da üç ayrı tartım", "terazi kütle korunum önce sonra"),
    "esitkol": ("Eşit kollu terazi", "İki kefeyi karşılaştırma", "terazi denge kefe mol"),
    "gazkap": ("Gaz kabı", "Pistonlu ya da sabit hacimli kap, vana, basınçölçer", "gaz piston basınç hacim vana manometre"),
    "boru": ("Gaz yayılma borusu", "İki uçtan yayılan gazlar", "yayılma difüzyon graham boru"),
    "utup": ("U borusu ve pencere", "Kapalı kapta ya da U borusunda gaz", "manometre cıva kapalı kap"),
    "denklem": ("Çizimli denklem", "Tanecikli, boşluklu ya da işaretli tepkime denklemi", "denklem katsayı tepkime eşleme"),
    "kartlar": ("Bilgi kartları", "Yan yana kısa bilgi, öğrenci notu ya da ölçüm kartı", "kart not bilgi görüş tanım"),
    "kutular": ("Kutulu gösterim", "Aşamalar ya da bölmeler", "kutu aşama bölme"),
    "akis": ("Akış şeması", "Basamaklı işlem ya da yol", "akış basamak süreç"),
    "defter": ("Defter sayfası", "Deney kaydı ya da çözüm basamakları", "defter kayıt hesap basamak"),
    "pe": ("Enerji grafiği", "Potansiyel enerji – tepkime koordinatı", "aktifleşme enerjisi potansiyel enerji katalizör"),
    "mb": ("Hız dağılımı", "Taneciklerin kinetik enerji dağılımı", "maxwell boltzmann sıcaklık tanecik hız"),
    "grafikler": ("Yan yana grafikler", "Seçenekte ya da gövdede birden çok grafik", "grafik seçenek"),
    "cizgi": ("Çizgi grafik", "Bir ya da iki serinin değişimi", "grafik zaman sıcaklık değişim eğri"),
    "sutun": ("Sütun grafik", "Karşılaştırma", "grafik sütun karşılaştırma"),
}


def kullanim():
    """{tür: [(soru adı, veri)]}"""
    o = collections.defaultdict(list)
    for k in havuz.sorular().values():
        for a in ("gs", "gr"):
            g = k["q"].get(a)
            if g and not k["taslak"]:
                o[g.get("t") or "svg"].append((k["ad"], g))
    return o


def ornek(L):
    """Kopyalanmaya en uygun örnek: kısa ama boş olmayan veri."""
    return min(L, key=lambda x: abs(len(json.dumps(x[1], ensure_ascii=False)) - 260))


def veri(g, n=420):
    t = json.dumps({a: b for a, b in g.items() if a != "svg"}, ensure_ascii=False)
    return t if len(t) <= n else t[:n] + " …"


def bul(sozler):
    ayir = lambda t: re.findall(r"[a-z0-9]+", t.replace("İ", "i").lower().translate(str.maketrans("çğıöşüâî", "cgiosuai")))
    es = lambda a, w: 2 if w == a else len(a) > 2 and w.startswith(a) or len(w) > 3 and a.startswith(w[:-1] if w[-1] == "k" else w)     # "terazide" → terazi, "grafiği" → grafik
    U, A = kullanim(), [a for s in sozler for a in ayir(s)]
    puan = {t: sum(max(es(a, w) for w in ayir(" ".join((t,) + x))) for a in A) for t, x in PARCA.items()}
    secilen = [t for t in sorted(puan, key=lambda t: (-puan[t], -len(U[t]))) if puan[t] and U[t]][:4]
    for t in secilen:
        ad, g = ornek(U[t])
        print(f"\n{PARCA[t][0]} ({t}) · {len(U[t])} soruda · {PARCA[t][1]}\n  örnek {ad}: {veri(g)}\n  diğer örnekler: {', '.join(a for a, _ in U[t][:6] if a != ad)}")
    fotolar = [p for p in parcalar() if any(es(a, w) for a in A for w in ayir(p))]
    if fotolar:
        print("\nGerçekçi parçalar: " + ", ".join(fotolar[:20]))
    if not secilen and not fotolar:
        print("Uyan hazır parça yok. Soruyu yazılı ya da tablolu kur; çizim şartsa soruda “cizim” alanına “yeni parça: …” yaz.")


def parcalar():
    """Gerçekçi görsel parçalarının adları (gs3-varliklar)."""
    K = havuz.kok() / "soru-havuzu/kaynak/gs3-varliklar"
    ad = {re.sub(r"^parca-|-c\d+$|-v\d+$", "", p.stem) for p in K.iterdir() if p.suffix in (".jpg", ".png", ".webp") and p.stem.startswith("parca-")}
    return sorted(re.sub(r"^cam-t13-", "", a) for a in ad if "sahne" not in a)


def katalog():
    U = kullanim()
    s = ["# Görsel Parça Kataloğu", "", "`gorsel_parca.py katalog` üretir; elle düzenleme. Havuzda çizilmiş ve kullanılan hazır parçalar. Resimli hâli: `output/pdf/Gorsel_Parca_Levhasi.pdf`.", "",
         "**Soru yazan:** görselli soruyu bu parçalarla kur; çizim verisini örnek sorudan kopyalayıp değiştir.  ", "**Çizen:** yeni çizimden önce buradaki parçayı kullan; gerçekten yeni parça gerekiyorsa çiz ve kataloğu yenile.", "",
         "| Parça | Kod | Ne anlatır | Kullanım | Örnek |", "|---|---|---|---|---|"]
    for t, (ad, ne, _) in sorted(PARCA.items(), key=lambda x: -len(U[x[0]])):
        if U[t]:
            s.append(f"| {ad} | `{t}` | {ne} | {len(U[t])} | {ornek(U[t])[0]} |")
    ozel = {t: L for t, L in U.items() if t not in PARCA}
    s += ["", f"**Özel sahneler** (bir iki soru için çizildi; benzeri gerekirse örnek alınır): " + ", ".join(f"{t} ({L[0][0]})" for t, L in sorted(ozel.items())) + ".",
          "", "**Gerçekçi parçalar** (`soru-havuzu/kaynak/gs3-varliklar/`): " + ", ".join(parcalar()) + ".", "", "## Çizim verisi örnekleri", "", "Soruda `gs` (grafikte `gr`) alanına yazılır.", ""]
    for t, (ad, _, _) in sorted(PARCA.items(), key=lambda x: -len(U[x[0]])):
        if U[t]:
            o, g = ornek(U[t])
            s += [f"**{ad}** · {o}", "```json", veri(g), "```", ""]
    y = havuz.kok() / "standart/Gorsel_Parca_Katalogu.md"
    y.write_text("\n".join(s) + "\n", encoding="utf-8")
    print(f"{sum(bool(U[t]) for t in PARCA)} parça, {len(ozel)} özel sahne → {y}")


STIL = """<style id="levha-stil">@page{size:A4;margin:0}html,body{margin:0!important;padding:0!important;background:#fff!important;display:block!important}
#baski.levha{display:block!important;font-family:Arial,sans-serif;color:#17191c}#baski.levha .sf{width:210mm;height:297mm;box-sizing:border-box;padding:13mm 11mm 9mm;break-after:page;position:relative;overflow:hidden}
#baski.levha .bas{display:flex;justify-content:space-between;align-items:baseline;border-bottom:.7mm solid #b5121b;padding-bottom:2mm;margin-bottom:4mm}#baski.levha .bas b{font-size:17pt;color:#b5121b}#baski.levha .bas span{font-size:9pt;color:#666d75}
#baski.levha .iz{display:grid;grid-template-columns:repeat(3,60mm);gap:4mm}#baski.levha .kt{height:48mm;border:.25mm solid #e1e4e8;border-radius:2mm;overflow:hidden;display:flex;flex-direction:column}
#baski.levha .cz{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;overflow:hidden}#baski.levha .cz>div{flex:none;width:81mm}#baski.levha .cz .gorsel{margin:0!important}
#baski.levha .ad{background:#faf1f1;padding:1.4mm 2.5mm;font-size:8.6pt;line-height:1.25}#baski.levha .ad b{color:#b5121b}#baski.levha .ad i{font-style:normal;color:#666d75;font-size:7.4pt}#baski.levha .ad{white-space:nowrap}#baski.levha .ad small{display:block;font-size:7pt;color:#555c64;white-space:normal}
#baski.levha .fo{display:grid;grid-template-columns:repeat(6,1fr);gap:3mm}#baski.levha .fo div{text-align:center;font-size:7pt;color:#333}#baski.levha .fo img{display:block;width:100%;height:27mm;object-fit:contain;margin-bottom:.6mm}</style>"""


def levha():
    import ferrum_dizgi as fd
    from urllib.request import pathname2url
    U, kart = kullanim(), []
    for t, (ad, ne, _) in sorted(PARCA.items(), key=lambda x: -len(U[x[0]])):
        if U[t]:
            k = havuz.bul(ornek(U[t])[0])
            kart.append([k["bolum"], k["q"]["id"], "gr" if (k["q"].get("gr") or {}).get("t") == t else "gs", ad, ne, t, len(U[t])])
    sayfa = [kart[i:i + 15] for i in range(0, len(kart), 15)]
    K = havuz.kok() / "soru-havuzu/kaynak/gs3-varliklar"
    foto = {}
    for p in sorted(K.iterdir()):
        ad = re.sub(r"^parca-(cam-t13-)?|-c\d+$|-v\d+$", "", p.stem)
        if p.stem.startswith("parca-") and p.suffix in (".jpg", ".png", ".webp") and "sahne" not in ad and (ad not in foto or p.suffix == ".webp"):
            foto[ad] = p
    foto = {a: p for a, p in foto.items() if re.sub(r"-(saydam|kefe|isitici|yatay)$", "", a) == a or re.sub(r"-(saydam|kefe|isitici|yatay)$", "", a) not in foto}
    L = list(foto.items())
    top = len(sayfa) + (len(L) + 41) // 42
    bas = lambda i, alt: f'<div class="bas"><b>Görsel Parça Levhası</b><span>{alt} · {i}/{top}</span></div>'
    g = "".join(f'<div class="sf">{bas(i, "hazır çizimler")}<div class="iz">' + "".join(
        f'<div class="kt"><div class="cz"><div data-b="{b}" data-i="{n}" data-a="{a}"></div></div><div class="ad"><b>{ad}</b> <i>{c} soru</i><small>{ne}</small></div></div>' for b, n, a, ad, ne, t, c in s)
        + "</div></div>" for i, s in enumerate(sayfa, 1))
    g += "".join(f'<div class="sf">{bas(len(sayfa) + j // 42 + 1, "gerçekçi parçalar")}<div class="fo">' + "".join(
        f'<div><img src="file://{pathname2url(str(p))}">{ad}</div>' for ad, p in L[j:j + 42]) + "</div></div>" for j in range(0, len(L), 42))
    kod = """<script>document.querySelectorAll('body>*:not(.levha):not(script):not(style)').forEach(e=>e.remove());document.body.className='';
const L=[...document.querySelectorAll('#baski.levha [data-b]')];
for(const e of L){const h=HAVUZ[e.dataset.b],q=[...h.sorular,...(h.denemeSorular||[])].find(x=>x.id==e.dataset.i);e.innerHTML=e.dataset.a==='gs'?gorsel(q.gs):grafik(q.gr);}
removeEventListener('beforeprint',a4GorselleriniOlcekle);a4GorselleriniOlcekle();   // önce gerçek baskı boyu, sonra karta sığdır
for(const e of L){const k=e.parentElement.getBoundingClientRect(),r=e.getBoundingClientRect();e.style.zoom=Math.min((k.width-12)/r.width,(k.height-10)/r.height,1);}</script>"""
    h = (havuz.kok() / "soru-havuzu/Ferrum_Soru_Havuzu.html").read_text(encoding="utf-8")
    i = h.rindex("</body>")
    c = havuz.kok() / "output/pdf/Gorsel_Parca_Levhasi.pdf"
    gecici = c.with_suffix(".html")
    gecici.write_text(h[:i] + '<div id="baski" class="levha">' + g + "</div>" + STIL + kod + h[i:], encoding="utf-8")
    ch = fd.chrome()
    if c.exists():
        c.unlink()
    fd.calistir(ch, ["--allow-file-access-from-files", f"--print-to-pdf={c}"], lambda o: c.exists() and c.read_bytes()[-8:].strip().endswith(b"%%EOF"), "file://" + pathname2url(str(gecici)))
    gecici.unlink()
    print(f"PDF: {c}" if c.exists() else "✗ PDF basılamadı (korumalı alan Chrome'u engelliyor olabilir).")


if __name__ == "__main__":
    if sys.argv[1:2] == ["bul"] and len(sys.argv) > 2:
        bul(sys.argv[2:])
    elif sys.argv[1:] == ["katalog"]:
        katalog()
    elif sys.argv[1:] == ["levha"]:
        levha()
    else:
        sys.exit(__doc__)
