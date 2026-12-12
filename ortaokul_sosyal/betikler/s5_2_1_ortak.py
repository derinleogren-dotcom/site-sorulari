# SB.5.2.1 ortak yardımcılar
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.2.1"; OC = "SB.5.2.1 Yaşadığı ilin göreceli konum özelliklerini algılayabilme"
BAS = "Sosyal Bilgiler 5 · SB.5.2.1 Yaşadığı İlin Göreceli Konumu · "
# pusula gülünün üstüne "K" harfi
_KP = {"T": (1480, 50, 44), "Y": (1280, 66, 38), "V05": (1280, 46, 38), "V06": (1535, 48, 34), "V10": (700, 102, 30)}
def KZ(tur="T"):
    x, y, s = _KP[tur]; return [(x, y, "K", s)]
def vk(kod, tur="T", yazi=None, **kw):
    return vg("SB.5.2.1_" + kod, yazi=KZ(tur) + (yazi or []), **kw)

KROKI = {0: "Hastane", 1: "Okul", 2: "Cami", 3: "Orman", 4: "Muhtarlık", 5: "Market", 6: "Kütüphane", 7: "İtfaiye"}
