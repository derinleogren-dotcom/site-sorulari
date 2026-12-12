import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.2.3"; OC = "SB.5.2.3 Yaşadığı ilde meydana gelebilecek afetlerin etkilerini azaltmaya yönelik farkındalık etkinliği fikrini eyleme dönüştürebilme"
BAS = "Sosyal Bilgiler 5 · SB.5.2.3 Afetlere Karşı Farkındalık Etkinliği · "
N4 = {0: "1", 1: "2", 2: "3", 3: "4"}
N8 = {i: str(i + 1) for i in range(8)}
def vv(kod, **kw): return vg("SB.5.2.3_" + kod, **kw)
def v06(**kw):  # gruplu sütun grafik, 0-16 ekseni
    yz = [(182, 860 - 720 * kk / 16 + 15, str(kk), 44, "end") for kk in range(0, 17, 2)]
    yz += [(1245, 74, "Etkinlikten önce", 40, "start"), (1245, 134, "Etkinlikten sonra", 40, "start")]
    return vg("SB.5.2.3_V06", bant={}, yazi=yz + kw.pop("yazi", []), **kw)
KZ14 = [(1500, 50, "K", 38, "middle")]
