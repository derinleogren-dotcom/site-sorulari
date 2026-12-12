import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.1.1"; OC = "SB.5.1.1 Dâhil olduğu gruplar ve bu gruplardaki rolleri arasındaki ilişkileri çözümleyebilme"
BAS = "Sosyal Bilgiler 5 · SB.5.1.1 Gruplar ve Roller · "
def vv(kod, **kw): return vg("SB.5.1.1_" + kod, **kw)
# Bant sıraları GORSEL_PLANI'ndaki kişi sırasıdır (soldan sağa). V04 isaret 0-3 paneller; V05 bant: sol üst ev, sağ üst okul, sol alt futbol, sağ alt kitap
# V13 bantsız: satırlar Ali (turuncu), Zeynep (mavi), Emre (çizgili); sütunlar ev, okul, futbol, resim
# V14 bant: sol üst Defne (matara), sağ üst Can (kitaplar), sol alt Elif (kalemlik), sağ alt Ali (sabun)
V01K = {0: "Dede", 1: "Baba", 2: "Ali", 3: "Kerem", 4: "Anne"}
V14K = {0: "Defne", 1: "Can", 2: "Elif", 3: "Ali"}
# Görülerek doğrulandı (12.12): V02 bant 2-4 Emre, Elif, Can (oturan) · V03 bant 2-4 Can, Defne, Ali (Emre sarı kol bantlı kaptan)
# V06 sol: Ali evde Kerem'e kitap okuyor; sağ: Ali sınıfta öğretmeni dinliyor · V09 bant 0 öğretmen (kürsüde oturan), 1 Defne, 2 Emre, 3 Ali (izleyici)
# V10 bant 0 nöbetçi öğretmen, 1 Defne (ip), 2 Elif, 3 Can (top), 4 Emre · V12 lejant 0-3 futbol 1/2, kitap 1/4, resim 1/6, müzik 1/12
V02K = {0: "Öğretmen", 1: "Zeynep", 2: "Emre", 3: "Elif", 4: "Can"}
V03K = {0: "Antrenör", 1: "Emre", 2: "Can", 3: "Defne", 4: "Ali"}
V09K = {0: "Öğretmen", 1: "Defne", 2: "Emre", 3: "Ali"}
V10K = {0: "Nöbetçi öğretmen", 1: "Defne", 2: "Elif", 3: "Can", 4: "Emre"}
