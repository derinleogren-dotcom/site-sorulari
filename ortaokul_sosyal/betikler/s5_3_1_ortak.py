import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.3.1"; OC = "SB.5.3.1 Yaşadığı ildeki ortak miras ögelerine ilişkin oluşturduğu ürünü paylaşabilme"
BAS = "Sosyal Bilgiler 5 · SB.5.3.1 Ortak Miras Ögeleri · "
N4 = {i: str(i + 1) for i in range(4)}
N8 = {i: str(i + 1) for i in range(8)}
def vv(kod, **kw): return vg("SB.5.3.1_" + kod, **kw)
# V03: isaret 0-7 = kervansaray, davul-zurna, kale, ebru, çini tabak, çay takımı, cami, hat kalemi; bant 0-1 başlık, 2-9 kart altı
V03B = {2: "Kervansaray", 3: "Davul zurna müziği", 4: "Kale", 5: "Ebru sanatı", 6: "Çini tabak", 7: "Çay ikramı geleneği", 8: "Cami", 9: "Hat sanatı"}
# V20: isaret 0-3 = halı, tezhip, ebru, hat kalemi; bant 0 başlık, 1-4 çerçeve altı
V13B = {0: ["Somut", "kültürel miras"], 1: ["Somut olmayan", "kültürel miras"]}
