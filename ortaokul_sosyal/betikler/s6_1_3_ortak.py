import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.6.1.3"; OC = "SB.6.1.3 Toplumsal hayatta karşılaşılan sorunlara yönelik çözüm önerilerini müzakere edebilme"
BAS = "Sosyal Bilgiler 6 · SB.6.1.3 Toplumsal Sorunlar ve Çözüm Önerileri · "
def vv(kod, **kw): return vg("SB.6.1.3_" + kod, **kw)
# Bileşenler: a fark eder · b nedenlere farklı bakış açılarını karşılaştırır · c çözüm önerisi geliştirir · ç farklı görüşleri dikkate alarak düzenler · d savunur
# V01 sokak: isaret 0 çöp torbaları, 1 yaya geçidini kapatan kamyon (nine bekliyor), 2 apartmandan gürültü, 3 aç kedi; bant 0 alt
# V02 trafik sıkışıklığı + gürültü çizgileri (bant yok) · V03 önce (çöp torbaları, kedi) → sonra (3 geri dönüşüm kutusu, yürüyen kız); bant 0, 1 panel altı
# V04 muhtarlık masası: mavi gömlekli adam, önlüklü esnaf, nine, kız; bant 0-2 balon (kuyruklar belirsiz: konuşanı adla değil numarayla ver)
# V05 balık kılçığı: bant 0-3 neden kutuları (üst sol, üst sağ, alt sol, alt sağ), 4 baş (çöp sorunu)
# V06 yatay çubuk (yukarıdan): çöp 18, trafik 14, gürültü 9, sokak hayvanı 6, park eksikliği (ağaç) 11; eksen 0-20, tik 5'er; bant 0 eksen adı
# V07 akış bant 0-4: fark et, tartış, çözüm üret, oyla, uygula · V08 dilek-öneri kutusu: bant 0 kutu etiketi, 1-4 kartlar
# V09 2×2 isaret 0-3 + bant 0-3: 1 geri dönüşüm (okul önü kutular), 2 bisiklet, 3 toplu taşıma (durakta yaşlı adam, otobüs), 4 ağaç dikme
# V10 çetele: geri dönüşüm 12, bisiklet 7, toplu taşıma 9, ağaçlandırma 4 (yazısız)
# V11 kroki: sol üst okul (i3), orta üst park/koru (i1), sağ üst market, sol alt apartman, orta alt hastane, sağ alt cami (i4); i0 apartman-hastane arası yol, i2 sağ kavşak; i5 kuzey oku (kullanma)
# V12 münazara: bant 0, 1 sol iki erkek öğrenci, 2 öğretmen (moderatör), 3, 4 sağ iki kız öğrenci; 5 sol grup balonu, 6 sağ grup balonu
N4 = {i: str(i + 1) for i in range(4)}
import re as _re
def anahtar(S, yeni):
    """Doğru şıkkı yeni harfe taşır: o harfteki çeldiriciyle yer değiştirir; celd ve 'Cevap X.' güncellenir."""
    L = "ABCD"; assert len(yeni) == len(S)
    for q, y in zip(S, yeni):
        e = q["cevap"]
        if e == y: continue
        i, j = L.index(e), L.index(y); s = q["secenekler"]; s[i], s[j] = s[j], s[i]
        c = q["celdiriciler"]
        if y in c: c[e] = c.pop(y)
        q["cevap"] = y
        assert q["sonuc"].count(f"Cevap {e}.") == 1, q["sonuc"]
        q["sonuc"] = q["sonuc"].replace(f"Cevap {e}.", f"Cevap {y}.")
_V06 = [(72, 1362, 18), (272, 1132, 14), (472, 844, 9), (672, 672, 6), (872, 960, 11)]
def v06(eksen="Kişi sayısı"):
    """Mahalle anketi çubukları: çubuk sonlarına değer, eksene 0-20 sayıları eklenir."""
    k = [(x + 12, y + 20, 90, 56, str(v), True, 46) for y, x, v in _V06]
    k += [(327 + 287.5 * i - 30, 1040, 60, 40, str(5 * i), False, 32) for i in range(5)]
    return vv("V06", bant={0: eksen}, kutu=k)
