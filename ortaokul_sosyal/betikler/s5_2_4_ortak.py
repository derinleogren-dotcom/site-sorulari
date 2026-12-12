import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.2.4"; OC = "SB.5.2.4 Ülkemize kara sınırı olan komşu devletler hakkında bilgi toplayabilme"
BAS = "Sosyal Bilgiler 5 · SB.5.2.4 Kara Sınırı Komşularımız · "
N3 = {i: str(i + 1) for i in range(3)}
N4 = {i: str(i + 1) for i in range(4)}
N5 = {i: str(i + 1) for i in range(5)}
N8 = {i: str(i + 1) for i in range(8)}
KZ = [(1500, 35, "K", 36, "middle")]
def vv(kod, **kw): return vg("SB.5.2.4_" + kod, **kw)
def harita(kod, **kw):  # pusulalı haritalar: K harfi eklenir
    return vv(kod, yazi=KZ + kw.pop("yazi", []), **kw)
# V05 kart işaretleri: 0 küre, 2 ansiklopedi, 4 tablet, 5 gazete, 6 eski kitap, 7 harita rulosu
N05 = {0: "1", 2: "2", 4: "3", 5: "4", 6: "5", 7: "6"}
# V08: 0-3 silüet (Gürcistan, Suriye, Bulgaristan, İran); 4-7 harita (İran, Bulgaristan, Suriye, Gürcistan)
N08 = {0: "1", 1: "2", 2: "3", 3: "4", 4: "K", 5: "L", 6: "M", 7: "N"}
V09Y = [(920, 1492, "Türkiye ile kara sınırı uzunluğu", 44, "middle")]
