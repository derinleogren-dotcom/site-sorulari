# SB.5.2.2 ortak yardımcılar
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.2.2"; OC = "SB.5.2.2 Yaşadığı ilde doğal ve beşerî çevredeki değişimi neden ve sonuçlarıyla yorumlayabilme"
BAS = "Sosyal Bilgiler 5 · SB.5.2.2 Doğal ve Beşerî Çevredeki Değişim · "
KUZEY = [(1520, 30, "K", 28)]

def vv(kod, **kw): return vg("SB.5.2.2_" + kod, **kw)

def grafik_y(kod, donemler, baslik, ust, adim=2, carp=1, **kw):
    """V05 (sütun, ust=12) / V06 (çizgi, ust=10): y ekseni sayıları, dönem kutuları ve başlık."""
    yz = [(182, 860 - 720 * kk / ust + 14, str(kk * carp), 40, "end") for kk in range(0, ust + 1, adim)]
    b = {i + 1: d for i, d in enumerate(donemler)}; b[len(donemler) + 1] = baslik
    return vg("SB.5.2.2_" + kod, bant=b, bant_kalin=True, yazi=yz + kw.pop("yazi", []), **kw)
