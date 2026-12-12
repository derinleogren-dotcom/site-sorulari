import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.3.2"; OC = "SB.5.3.2 Anadolu'da ilk yerleşimleri kuran toplumların sosyal hayatlarına yönelik bakış açısı geliştirebilme"
BAS = "Sosyal Bilgiler 5 · SB.5.3.2 Anadolu'da İlk Yerleşimler · "
N3 = {i: str(i + 1) for i in range(3)}
N4 = {i: str(i + 1) for i in range(4)}
N6 = {i: str(i + 1) for i in range(6)}
def vv(kod, **kw): return vg("SB.5.3.2_" + kod, **kw)
# V06 isaret: 0 buğday (sol seki), 1 çömlek-figürin (sağ seki), 2 ocak, 3 çatı merdiveni
# V07 isaret: Hacılar, Çatalhöyük, Göbeklitepe, Çayönü
# V08 isaret: obsidyen, çömlek, buğday, kemik iğne, figürin, damga mühür
# V11 bant 0-4 katman (üstten alta): meyve suyu kutusu, top mermisi, çömlek+figürin, taş balta+obsidyen, boş
# V15 izgara: öğütme taşı, ağıl, duvar resmi, dokuma ; V17 isaret: kaynak, Çatalhöyük, güney ; V19 isaret 3 daire, bant ölçek
# V20 bant 0 arkeolog, 1 Can, 2 Elif, 3-5 pano notları
V03K = {0: "Arkeolog", 1: "Emre", 2: "Elif"}
V09K = {0: "Öğretmen", 1: "Defne", 2: "Ali", 3: "Zeynep"}
V18K = {0: "Öğretmen", 1: "Defne", 2: "Emre"}
V11N = {i: str(i + 1) for i in range(5)}
V13B = {0: ["Geçmiş", "(ilk yerleşimler)"], 1: "Bugün"}
V15B = {0: "Öğütme taşı", 1: "Taş duvarlı ağıl", 2: "Duvar resmi", 3: "Dokuma parçası"}
