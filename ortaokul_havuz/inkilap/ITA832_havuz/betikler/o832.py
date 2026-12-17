"""İTA.8.3.2 (Batı Cephesi) ortak sabitler."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_havuz/inkilap/ITA83_ortak")
from ita83 import *
K = "İTA.8.3.2"
BATI = (25.9, 37.6, 34.3, 42.0)          # Ege - Ankara
YAKIN = (28.6, 38.4, 33.8, 40.6)         # İnönü - Sakarya - Ankara
YUN = "#2f6496"
USAK = (29.41, 38.68); BILECIK = (29.98, 40.14); GEDIZ = (29.40, 39.00); BANDIRMA = (27.97, 40.35)
S_ = SEHIR
def bati(numaralar, oklar=(), yazilar=(), bbox=BATI, deniz=True):
    y = list(yazilar) + ([("Ege Denizi", (26.3, 39.25), 34), ("Marmara", (28.0, 40.75), 32)] if deniz and bbox == BATI else [])
    return harita(bbox, numaralar, oklar=oklar, yazilar=y)
