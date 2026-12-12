import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.3.3"; OC = "SB.5.3.3 Mezopotamya ve Anadolu medeniyetlerinin ortak mirasa katkılarını karşılaştırabilme"
BAS = "Sosyal Bilgiler 5 · SB.5.3.3 Mezopotamya ve Anadolu Medeniyetleri · "
N4 = {i: str(i + 1) for i in range(4)}
def vv(kod, **kw): return vg("SB.5.3.3_" + kod, **kw)
# V06 isaret/bant 0-8 sırası: Ur, Babil, Asur, Hattuşa, Sardes, Gordion, Tuşpa, Milet, Kültepe; bant 9 alt
# V07 bant: 0 sol (Mezopotamya), 1 sağ (Anadolu), 2 orta
# V08 bant: 0-1 sütun başlıkları, 2-5 satır başlıkları (yazı, mimari, ekonomi, hukuk); Anadolu-hukuk boş
# V11 isaret: 0 Asur, 1 Kültepe ; V14 bant 0-5: zigurat, stel, tablet arşivi, aslanlı kapı, kale, sikke
# V15 izgara: tablet, tekerlekli araba, sikke, stel ; V16 bant: öğretmen, Elif, Can, Defne ; vitrinler: tablet, sikke, stel
V08B = {0: "Mezopotamya", 1: "Anadolu", 2: "Yazı", 3: "Mimari", 4: "Ekonomi", 5: "Hukuk"}
V16K = {0: "Öğretmen", 1: "Elif", 2: "Can", 3: "Defne"}
V07B = {0: "Mezopotamya", 1: "Anadolu", 2: "Ortak"}
