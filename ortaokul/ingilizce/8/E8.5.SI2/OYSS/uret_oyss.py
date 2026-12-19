"""8. sınıf · Unit 5 The Internet · E8.5.SI2 · OYSS havuzu (5 açık uçlu madde).
Kural: yalnız açık uçlu ve kısa cevaplı; şık, D/Y, eşleştirme yok. Her maddede ÖÇ kodu (öğretmen anahtarında), puan ve esnek puanlama anahtarı.
Görsel yardımcıları test üreticisinden (../../8_E8.1.L1/uret.py) alınır; çıktı bu klasörün gorseller/ klasörüne yazılır.
"""
import sys, os, json, importlib.util
BURA = os.path.dirname(os.path.abspath(__file__))
TEST = os.path.join(BURA, "..", "..", "8_E8.5.SI2", "uret.py")
spec = importlib.util.spec_from_file_location("uret_test", TEST); U = importlib.util.module_from_spec(spec); spec.loader.exec_module(U)
U.GD = os.path.join(BURA, "gorseller"); os.makedirs(U.GD, exist_ok=True)
from etiketle import balon, bant, kutu
B2 = U.B2
OC = U.OC
M = []


def O(z, uyaran, kok, parts, ilke, g=None, cizim="", beceri="", metin=None, belge=None):
    M.append(dict(z=z, uyaran=uyaran, kok=kok, parts=parts, ilke=ilke, g=g, cizim=cizim, beceri=beceri, metin=metin, belge=belge))


def p(label, kok, beklenen, puan, tam, kismi, sifir): return dict(label=label, kok=kok, beklenen=beklenen, puan=puan, puanlama=dict(tam=tam, kismi=kismi, sifir=sifir))


exec(open(os.path.join(BURA, "maddeler.py"), encoding="utf-8").read())


def kur():
    assert len(M) == 5, len(M)
    out = []
    for i, m in enumerate(M, 1):
        g = m["g"](i) if callable(m["g"]) else None
        top = sum(x["puan"] for x in m["parts"])
        d = dict(no=i, soru_kodu=f"ING8_OYSS_E85SI2_{i:02d}", tur="açık uçlu", tip="OYSS" + (" (görselli)" if g else ""), ogrenme_ciktisi=OC,
                 beceri=m["beceri"], zorluk=m["z"], uyaran=m["uyaran"], uyaranlar=[], baglam=True, kok_tipi="olumlu", kok=m["kok"],
                 parts=m["parts"], puan=top, ilke=m["ilke"], sonuc="Bkz. alt maddelerin beklenen yanıtları ve puanlama.", surum=1)
        if m["metin"]: d["metin"] = m["metin"]
        if m["belge"]: d["belge"] = m["belge"]
        if g:
            d["gorsel"] = "gorseller/" + g
            d["cizim"] = dict(tur=m["uyaran"], uretici="vektör kit (Gemini parçası + kod)", tarif=m["cizim"], sizdirma="Görselde cevap yazmaz.", durum="cizildi")
        out.append(d)
    json.dump(dict(kademe="ortaokul", ders="İngilizce", ders_kod="ingilizce", sinif=8, program="2018",
                   baslik="Unit 5 · The Internet · E8.5.SI2 · OYSS Havuzu (5)", sinav_profili="ortak sınav", sorular=out),
              open(os.path.join(BURA, "sorular.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("yazıldı:", len(out), "görselli:", sum(1 for d in out if d.get("gorsel")))


if __name__ == "__main__":
    kur()
    import subprocess as _sp; _sp.run([sys.executable, "-I", os.path.join(BURA, "..", "..", "_onarim", "faz2.py"), os.path.basename(os.path.dirname(BURA))])  # 2. aşama düzeltmeleri
