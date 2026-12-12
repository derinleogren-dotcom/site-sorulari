# SB.5.1.3 ortak yardımcılar
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.1.3"; OC = "SB.5.1.3 Toplumsal birliği sürdürmeye yönelik yardımlaşma ve dayanışma faaliyetlerine katkı sağlayabilme"
BAS = "Sosyal Bilgiler 5 · SB.5.1.3 Yardımlaşma ve Dayanışma · "

def v06(siniflar, baslik, adim=2, **kw):
    """V06 sütun grafiğine sınıf adları, başlık ve y ekseni sayıları yazar. Sütunlar 6-10-4-8 birim (adim=1 birimin değeri/2 çarpanı)."""
    yz = [(178, 880 - 740 * kk / 12 + 12, str(kk // 2 * adim), 46, "end") for kk in range(0, 13, 2)]
    return vg("SB.5.1.3_V06", bant={**{i: s for i, s in enumerate(siniflar)}, 5: baslik}, bant_kalin=True, yazi=yz, **kw)
