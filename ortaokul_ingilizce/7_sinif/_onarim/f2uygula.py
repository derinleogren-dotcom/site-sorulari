"""2. aşama uygulayıcı: _onarim/f2/<BIRIM>.py içindeki S (site) ve O (oyss) sözlüklerini JSON'a işler,
yeni görselleri f2kit ile çizer. Kullanım: python3 -I f2uygula.py E7_1_L1 [--gorselsiz]
Birim modülü:
  S = {no: dict(kok=..., secenekler=[..], cevap='A', ilke=, veri=, sonuc=, celdiriciler={..}, zorluk=, tip=,
               gorsel=lambda yol: f2kit.tablo(yol, ...) | None | "koru")}
  O = {no: dict(kok=..., parts=[(kok, beklenen, puan, kismi)], gorsel=...)}
"""
import sys, os, json, importlib.util
BURA = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BURA)
KOK = os.path.dirname(BURA)


import re
def italik(t):
    return re.sub(r"(?<![*\w])\*(?!\*)([^*\n]+?)(?<!\*)\*(?![*\w])", r"<i>\1</i>", t)


def parts_yap(no, parts):
    out = []
    for i, p in enumerate(parts):
        kok, bek, puan, kismi = p
        oy = f"{no}.{i + 1}."
        out.append({"label": "abcdef"[i], "kok": kok, "beklenen": bek, "puan": puan, "oy_no": oy,
                    "puanlama": {"tam": f"{oy} TAM PUAN ({puan} PUAN)", "tam_cevap": bek,
                                 "kismi": (f"{oy} KISMİ PUAN ({kismi[0]} PUAN): {kismi[1]}" if kismi else
                                           f"{oy} KISMİ PUAN: Bu maddede kısmi puan yoktur; cevap ya tam ya sıfırdır."),
                                 "sifir": "Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır."}})
    return out


SURUM_YOL = os.path.join(BURA, "f2", "_surum0.json")
SURUM0 = json.load(open(SURUM_YOL)) if os.path.exists(SURUM_YOL) else {}


def uygula(birim, gorselli=True):
    spec = importlib.util.spec_from_file_location("b", os.path.join(BURA, "f2", birim + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    n_g = 0
    for fn, D, harf in (("site.json", getattr(m, "S", {}), "T"), ("oyss.json", getattr(m, "O", {}), "O")):
        yol = os.path.join(KOK, birim, fn)
        d = json.load(open(yol, encoding="utf-8"))
        for q in d["sorular"]:
            y = D.get(q["no"])
            if not y: continue
            y = dict(y)
            g = y.pop("gorsel", "koru")
            kaynak = y.pop("gorsel_kaynak", None)
            if "parts" in y:
                y["parts"] = parts_yap(q["no"], y["parts"])
                y["puan"] = sum(p["puan"] for p in y["parts"])
            degisti = any(q.get(k) != v for k, v in y.items())
            q.update(y)
            if g is None:
                if q.get("gorsel"): degisti = True
                q["gorsel"] = None; q["gorsel_kaynak"] = None
            elif g != "koru":
                ad = f"gorseller/{harf}{q['no']:02d}.png"
                if gorselli:
                    g(os.path.join(KOK, birim, ad)); n_g += 1
                q["gorsel"] = ad
                q["gorsel_kaynak"] = kaynak or f"kodla çizilen veri görseli (faz2, _onarim/f2/{birim}.py)"
                q["cizim_tarif"] = None
                degisti = True
            anahtar = f"{birim}/{fn}#{q['no']}"
            if anahtar not in SURUM0: SURUM0[anahtar] = q.get("surum", 1)
            if degisti:
                q["surum"] = SURUM0[anahtar] + 1
        for q in d["sorular"]:   # tek yıldızlı italik baskıda ham '*' görünüyordu → <i>
            q["kok"] = italik(q["kok"])
            for p in q.get("parts", []): p["kok"] = italik(p["kok"])
        json.dump(d, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        open(yol, "a").write("\n")
    json.dump(SURUM0, open(SURUM_YOL, "w"), ensure_ascii=False, indent=0)
    print(birim, "görsel:", n_g)


if __name__ == "__main__":
    uygula(sys.argv[1], "--gorselsiz" not in sys.argv)
