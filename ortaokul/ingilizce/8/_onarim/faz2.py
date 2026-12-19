"""2. aşama (faz2) düzeltmelerini bir birimin sorular.json dosyalarına uygular.
Kaynak: <birim>/faz2_duzelt.py  →  T = {no: {...}} (Test), O = {no: {...}} (OYSS).
Alanlar doğrudan soruya yazılır; özel anahtarlar:
  g      : lambda GD, n -> "NN.png"  (yeni görseli üretir; cizim.tarif için 'cizim' metni)
  gorsel : None → görseli kaldır
  parts  : OYSS alt maddeleri; liste elemanları sırayla mevcut parçaya birleştirilir (dict.update)
surum, taban sürümün (faz2 öncesi commit) 1 fazlası olur; betik tekrar çalıştırılabilir.
Kullanım: python3 -I faz2.py E8.1.R1 [--gorselsiz]
"""
import sys, os, json, subprocess, importlib.util
BURA = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BURA)
U = os.path.normpath(os.path.join(BURA, ".."))
TABAN_COMMIT = "5e60de8c"


def taban_json(yol):
    rel = os.path.relpath(yol, subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=U, capture_output=True, text=True).stdout.strip())
    r = subprocess.run(["git", "show", f"{TABAN_COMMIT}:{rel}"], cwd=U, capture_output=True, text=True)
    return json.loads(r.stdout) if r.returncode == 0 else None


def uygula(birim, gorselsiz=False):
    kay = os.path.join(U, birim, "faz2_duzelt.py")
    spec = importlib.util.spec_from_file_location("faz2_" + birim.replace(".", "_"), kay)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    ozet = []
    for alt, D in (("Test", getattr(m, "T", {})), ("OYSS", getattr(m, "O", {}))):
        if not D: continue
        yol = os.path.join(U, birim, alt, "sorular.json"); GD = os.path.join(U, birim, alt, "gorseller")
        d = json.load(open(yol, encoding="utf-8")); taban = taban_json(yol)
        tsur = {q["no"]: q.get("surum", 1) for q in (taban or d)["sorular"]}
        S = {q["no"]: q for q in d["sorular"]}
        for no, ch in D.items():
            q = S[no]; ch = dict(ch)
            g = ch.pop("g", None); tarif = ch.pop("cizim", None)
            if "parts" in ch:
                for p, yeni in zip(q["parts"], ch.pop("parts")): p.update(yeni)
            if "gorsel" in ch and ch["gorsel"] is None:
                ch.pop("gorsel"); q.pop("gorsel", None); q.pop("cizim", None)
            q.update(ch)
            if g is not None:
                ad = f"{no:02d}.png"
                if not gorselsiz: ad = g(GD, no)
                q["gorsel"] = "gorseller/" + ad
                q["cizim"] = dict(tur=q.get("uyaran", "resim"), uretici="kod (_onarim/kart8.py, 2. aşama)", tarif=tarif or "",
                                  sizdirma="Görselde cevap yazmaz.", durum="cizildi")
            elif tarif and q.get("cizim"):
                q["cizim"]["tarif"] = tarif
            q["surum"] = tsur.get(no, 1) + 1
            ozet.append(f"{alt}#{no}{'+g' if g else ''}")
        json.dump(d, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(birim, "uygulandı:", len(ozet), " ".join(ozet))


if __name__ == "__main__":
    uygula(sys.argv[1], "--gorselsiz" in sys.argv)


def sec(harf, dogru, celd):
    """Şıkları kurar: doğru şık 'harf'e, çeldiriciler [(metin, gerekçe)] kalan harflere sırayla."""
    i = "ABCD".index(harf); s = [None] * 4; s[i] = dogru; cd = {}
    for j, (t, g) in zip([k for k in range(4) if k != i], celd):
        s[j] = t; cd["ABCD"[j]] = g
    return dict(secenekler=s, cevap=harf, celdiriciler=cd)


def govde(birim, alt, no):
    """Taban (faz2 öncesi) kökün gövdesi: 'Listen/Look/Read…' ile başlayan ilk satır ve sondaki **soru** atılır."""
    import re
    yol = os.path.join(U, birim, alt, "sorular.json")
    q = {x["no"]: x for x in taban_json(yol)["sorular"]}[no]
    k = re.sub(r"\n*\*\*[^*]+\*\*\s*$", "", q["kok"]).strip()
    sat = k.split("\n")
    if sat and re.match(r"^(Listen|Look|Read)\b", sat[0]):
        ilk = sat[0]; m = ilk.find('"')
        sat = ([ilk[m:]] if m > 0 else []) + sat[1:]
    return "\n".join(sat).strip()
