"""İTA.8.3.3 (Maarif Kongresi; millî ve çağdaş eğitim) ortak sabitler ve sahne yardımcıları."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA83_ortak")
from ita83 import *
from ita83 import _yz, _dl
K = "İTA.8.3.3"
KS = "ITA.8.3.3"
YAKIN = (28.6, 38.2, 34.0, 40.7)
S_ = SEHIR
def yil(a, g, y=1921): return y + (sum([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30][:a - 1]) + g) / 365

def kongre(bant="Ankara · Temmuz 1921", fs=38, halkalar=()):
    """Kongre salonu (kürsü, kadın ve erkek öğretmenler, bayrak). Üst bant sol üstte."""
    return sahne(KS, "kongre_ogretmen", halkalar=halkalar, yazilar=[((40, 40, 660, 90), bant, fs)] if bant else [])

def cephe_okul(sol="Cephe", sag="Okul", fs=30):
    return sahne(KS, "cephe_okul", yazilar=[((120, 756, 540, 136), sol, fs), ((870, 756, 540, 136), sag, fs)])

def masa(bant=None, halkalar=(), fs=36):
    return sahne(KS, "kitap_masa", halkalar=halkalar, yazilar=[((40, 40, 560, 90), bant, fs)] if bant else [])

def sinif(bant=None, fs=36):
    return sahne(KS, "ogrenci_sira", yazilar=[((40, 40, 700, 90), bant, fs)] if bant else [])

def cephe_haritasi(numaralar, oklar=(), bbox=YAKIN):
    return harita(bbox, numaralar, oklar=oklar)

MASA_HALKA = [(360, 330), (720, 440), (1050, 420), (1320, 420)]   # kitap yığını, açık kitap, harita rulosu, kalem-divit
TR = (25.8, 35.8, 45.9, 42.4)
def ankaraya(sehirler, numarali=True):
    """Anadolu haritası: verilen şehirlerden Ankara'ya kesikli oklar (temsilî yolculuk)."""
    C = dict(S_, Kastamonu=(33.78, 41.38))
    nn = [(ROMA[i], C[s], s) for i, s in enumerate(sehirler)] if numarali else []
    ok = [([C[s], S_["Ankara"]], ANA, True) for s in sehirler]
    ax, ay = S_["Ankara"]
    return harita(TR, nn, oklar=ok, noktalar=[(ax, ay)], yazilar=[("Ankara", (ax, ay - 0.45), 34), ("Karadeniz", (37.6, 41.95), 36), ("Akdeniz", (31.0, 36.15), 36)])
