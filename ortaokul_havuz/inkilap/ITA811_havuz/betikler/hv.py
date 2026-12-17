"""hv: havuz seti yazma yardımcıları (İnkılap ve diğer dersler)."""
import json, base64, io, os, pathlib, sys
sys.path.insert(0, os.path.dirname(__file__))
import gkit as G

OC = {}
def oc_yukle():
    import re
    t = open("/mnt/project-files/ortaokul_havuz/inkilap/00_KAZANIM_LISTESI_VE_HAVUZ_ONERISI.md").read()
    for m in re.finditer(r"\| (İTA\.8\.\d\.\d) \| (.+?) \|", t):
        OC.setdefault(m.group(1), m.group(1) + " " + m.group(2).replace("’", "'").strip())
oc_yukle()

KOK = pathlib.Path("/home/claude/fw/ortaokul/inkilap")

def Q(no, kalip, zorluk, uyaran, kok, sec, cevap, ilke, veri, sonuc, celd, beceri="çıkarım", kok_tipi="olumlu",
      cizim=None, gorsel=None, baglam=False, **ek):
    q = dict(kalip=kalip, beceri=beceri, zorluk=zorluk, uyaran=uyaran, kok_tipi=kok_tipi)
    if cizim: q["cizim"] = cizim
    q.update(kok=kok, secenekler=sec, cevap=cevap, ilke=ilke, veri=veri, sonuc=sonuc, celdiriciler=celd,
             baglam=baglam, uyaranlar=[], surum=1, no=no)
    if gorsel: q["gorsel"] = gorsel
    q.update(ek)
    return q

def ciz(tur, tarif, cizen="Claude (gkit vektör)", etiketler=(), sizdirma="Görselde cevap yazılı değil.", durum="cizildi"):
    return dict(tur=tur, tarif=tarif, etiketler=list(etiketler), veri={}, sizdirma=sizdirma, durum=durum, cizen=cizen)

def set_yaz(klasor, kod, konu, set_no, sorular, eski=None):
    k = KOK / klasor; (k / "gorseller").mkdir(parents=True, exist_ok=True)
    for q in sorular: q["ogrenme_ciktisi"] = OC[kod]
    if eski:  # sürüm koru: metin değiştiyse artır
        try:
            od = {q["no"]: q for q in json.load(open(k / "sorular.json"))["sorular"]}
            for q in sorular:
                o = od.get(q["no"])
                if o:
                    if "havuz_durum" in o: q["havuz_durum"] = o["havuz_durum"]
                    ayni = all(o.get(f) == q.get(f) for f in ("kok", "secenekler", "cevap", "tablo", "belge"))
                    q["surum"] = o.get("surum", 1) if ayni else o.get("surum", 1) + 1
        except FileNotFoundError: pass
    d = dict(kademe="ortaokul", ders="T.C. İnkılap Tarihi ve Atatürkçülük", ders_kod="inkilap", sinif=8, program="2018",
             baslik=f"{kod} · {konu} · LGS Test {set_no:02d}", sinav_profili="LGS", kazanim=kod, set_no=set_no, sorular=sorular)
    json.dump(d, open(k / "sorular.json", "w"), ensure_ascii=False, indent=1)
    from collections import Counter
    print(klasor, len(sorular), "soru · görselli", sum(q["uyaran"] in ("resim", "şema", "grafik") for q in sorular),
          "· zorluk", dict(Counter(q["zorluk"] for q in sorular)), "· harf", dict(sorted(Counter(q["cevap"] for q in sorular).items())))
    return k

def gemini_img(path, W, px=1600):
    from PIL import Image
    im = Image.open(path).convert("RGB"); im = im.resize((px, round(im.height * px / im.width)))
    b = io.BytesIO(); im.save(b, "JPEG", quality=86)
    return base64.b64encode(b.getvalue()).decode(), round(im.height * W / px)

def harita(png, W, body, ust=0, alt=0):
    b64, ih = gemini_img(png, W)
    H = ih + ust + alt
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Arial, Helvetica, sans-serif">'
            f'<rect width="{W}" height="{H}" fill="#fff"/><image href="data:image/jpeg;base64,{b64}" x="0" y="{ust}" width="{W}" height="{ih}"/>{body}</svg>')

def isaret(x, y, s, r=34, fs=34):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#5e0f22" stroke-width="4"/>'
            f'<text x="{x}" y="{y + fs * 0.36}" font-size="{fs}" font-weight="bold" fill="#5e0f22" text-anchor="middle">{s}</text>')

def tasi(q, hedef):
    """Doğru şıkkı hedef harfe taşır (yer değiştirme), çeldirici anahtarlarını ve sonuç metnini günceller."""
    L = "ABCD"; i, j = L.index(q["cevap"]), L.index(hedef)
    if i == j: return q
    s = q["secenekler"]; s[i], s[j] = s[j], s[i]
    c = q["celdiriciler"]; c[L[i]] = c.pop(L[j])
    q["celdiriciler"] = dict(sorted(c.items()))
    q["sonuc"] = q["sonuc"].replace(f"Cevap {L[i]}.", f"Cevap {hedef}.")
    q["cevap"] = hedef
    return q
