"""İTA.8.3.4 (Tekâlif-i Millîye) ortak sabitler ve sahne yardımcıları."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA83_ortak")
from ita83 import *
from ita83 import _yz, _dl
K = "İTA.8.3.4"
KS = "ITA.8.3.4"
S_ = SEHIR
YAKIN = (28.6, 38.2, 34.0, 40.7)
TR = (25.8, 35.8, 45.9, 42.4)
def yil(a, g, y=1921): return y + (sum([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30][:a - 1]) + g) / 365

def _bant(bant, fs, kutu_=(40, 40, 660, 90)): return [(kutu_, bant, fs)] if bant else []
def komisyon(bant=None, fs=36, halkalar=()):
    """Komisyon masası, eşya getiren kadın ve erkek, kağnı."""
    return sahne(KS, "komisyon", halkalar=halkalar, yazilar=_bant(bant, fs, (900, 40, 660, 90)))
ESYA_HALKA = [(330, 560), (710, 540), (1110, 520), (1430, 640)]   # çoraplar, çamaşır, çuvallar, nal
def esya(bant=None, fs=36, halkalar=()):
    return sahne(KS, "esya_yigini", halkalar=halkalar, yazilar=_bant(bant, fs))
def dikis(bant=None, fs=36):
    return sahne(KS, "kadin_dikis", yazilar=_bant(bant, fs))
def demirci(bant=None, fs=36):
    return sahne(KS, "demirci", yazilar=_bant(bant, fs))
def cephe_haritasi(numaralar, oklar=(), bbox=YAKIN, yazilar=()):
    return harita(bbox, numaralar, oklar=oklar, yazilar=yazilar)
