import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.6.1.2"; OC = "SB.6.1.2 Kültürel bağlarımızın ve millî değerlerimizin toplumsal birliğe etkisini yorumlayabilme"
BAS = "Sosyal Bilgiler 6 · SB.6.1.2 Kültürel Bağlar ve Millî Değerler · "
def vv(kod, **kw): return vg("SB.6.1.2_" + kod, **kw)
# Bileşenler: a inceler · b bağlamdan kopmadan dönüştürür · c nesnel ve anlamı değiştirmeden yeniden ifade eder
# V01 tören: bant 0 müdür, 1 Ali, 2 Zeynep, 3 Emre, 4 Elif, 5 Defne, 6 öğretmen · V02 anıt: 0 öğretmen, 1 Defne (çiçek bırakıyor), 2 Can, 3 Zeynep
# V03 şema: merkez bayrak; 0 kitap (dil), 1 şeker kâsesi (bayram), 2 çay (gelenek), 3 kale (ortak tarih)
# V04 mahalle sofrası (parkta): 0 dede, 1 kadın, 2 esnaf (önlüklü), 3 nine, 4 küçük kız · V05 maç izleyen aile: 0 dede, 1 baba, 2 Ali, 3 Kerem; isaret 0 ekranda
# V06 harita: 10 ilden Malatya'ya oklar; bant 0 alt · V07 halk oyunu: 0 Ali, 1 Zeynep, 2 Emre, 3 Elif, 4 Can, 5 Defne, 6 dede (davul-zurna)
# V08 resimli grafik satırlar: bayram 5, dil 6, gelenek (çay) 3, yardımlaşma (koli) 4,5 simge; bant 0 = anahtar
# V09 akış: bayrak → koli → çay → sofra (bant 0-3) · V10 gazete → afiş (bant 0 afiş başlığı, 1 alt satırlar)
# V11 dede ve Zeynep: bant 0 dede, 1 Zeynep, 2 dede balonu, 3 Zeynep balonu
# V12 2×2 isaret 0-3: el öpme (nine-Ali), köy düğünü davul-zurna, asker uğurlama (otobüs, bayrak), cami önünde bayramlaşma
N4 = {i: str(i + 1) for i in range(4)}
def v10(baslik, s1, s2):
    """Afiş: başlık bandı + alt iki kutu (bant 1 iki kutuyu kapsadığı için kutu ile yazılır)."""
    return vv("V10", bant={0: baslik}, kutu=[(944, 642, 552, 66, s1, False, 40), (944, 728, 552, 70, s2, False, 40)])
import re as _re
def anahtar(S, yeni):
    """Doğru şıkkı yeni harfe taşır: o harfteki çeldiriciyle yer değiştirir; celd ve 'Cevap X.' güncellenir."""
    L = "ABCD"; assert len(yeni) == len(S)
    for q, y in zip(S, yeni):
        e = q["cevap"]
        if e == y: continue
        i, j = L.index(e), L.index(y); s = q["secenekler"]; s[i], s[j] = s[j], s[i]
        c = q["celiriciler"] if "celiriciler" in q else q["celdiriciler"]
        if y in c: c[e] = c.pop(y)
        q["cevap"] = y
        assert q["sonuc"].count(f"Cevap {e}.") == 1, q["sonuc"]
        q["sonuc"] = q["sonuc"].replace(f"Cevap {e}.", f"Cevap {y}.")
        if _re.search(r"\b[ABCD] seçeneği", q["sonuc"]): print("⚠ sonuçta şık harfi:", q["sonuc"][:80])
