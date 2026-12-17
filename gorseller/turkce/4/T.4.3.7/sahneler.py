"""T.4.3.7 Kelimelerin zıt anlamlılarını bulur · 4. sınıf (2019). Her görsel zıt kavram çifti (2 panel) ya da eşleştirme ızgarası."""
import sys, os
sys.path.insert(0, "/mnt/project-files/gorseller/turkce")
from _tr_ilk import *

OUT = os.path.dirname(os.path.abspath(__file__)); KOD = "T.4.3.7"
BG = lambda r="#F6F8FA": rect(-5, -5, 810, 630, r, sw=0.01)


def cift(a, b, ra="#F6F8FA", rb="#F6F8FA"):
    return dizi([BG(ra)] + a, [BG(rb)] + b)


def bardak(cx, zy, dolu):
    o = [path(f"M{cx - 90},{zy - 300} L{cx - 70},{zy} L{cx + 70},{zy} L{cx + 90},{zy - 300}", "none", sw=4)]
    if dolu: o.insert(0, path(f"M{cx - 85},{zy - 260} L{cx - 70},{zy} L{cx + 70},{zy} L{cx + 85},{zy - 260} Z", P["acik_mavi"], sw=0.01))
    return "\n".join(o)


def kitap_yan(cx, zy, kal):
    return rect(cx - 160, zy - kal, 320, kal, P["kirmizi"], rx=8, sw=3) + rect(cx - 150, zy - kal + 8, 300, kal - 16, "#FFF6E5", rx=4, sw=2)


def V01(): return cift([esya("kedi", 400, 540, 360)], [esya("kedi", 400, 540, 130)])
def V02(): return cift([bardak(400, 520, True)], [bardak(400, 520, False)])
def V03(): return cift([esya("kitap_acik", 400, 320, 260, capa="merkez")], [esya("eski_kitap", 400, 320, 300, capa="merkez")])
def V04(): return cift([kisi("baba_on_duz", 400, 590, 560)], [kisi("yusuf_on_duz", 400, 590, 330)])
def V05(): return cift([esya("gunes_disk", 400, 300, 300, capa="merkez")], [esya("kar_tanesi", 400, 300, 280, capa="merkez")], "#FFF3D6", "#E3EEF7")
def V06(): return cift([kisi("dede_on_duz", 400, 590, 540)], [kisi("ece_on_duz", 400, 590, 380)])
def V07(): return cift([esya("ucak", 400, 300, 220, capa="merkez")], [esya("kagni", 400, 330, 230, capa="merkez")])
def V08(): return dizi([parka("ap_sehir"), esya("gunes_disk", 650, 90, 90, capa="merkez")], [parka("ap_sehir"), rect(-5, -5, 810, 630, "#14213D", sw=0.01, extra='opacity="0.55"'), esya("ay_dolunay", 650, 90, 80, capa="merkez")])
def V09(): return cift([esya("agirlik_seti", 400, 330, 260, capa="merkez")], [esya("balon", 400, 330, 340, capa="merkez")])
def V10(): return dizi([parka("ap_park"), esya("cinar", 400, PZ, 520), esya("kedi", 430, 200, 80, capa="merkez")], [parka("ap_park"), esya("cinar", 400, PZ, 520), esya("kedi", 560, PZ, 110)])
def V11(): return cift([kitap_yan(400, 450, 220)], [kitap_yan(400, 450, 40)])
def V12(): return cift([esya("kedi", 400, 400, 170), esya("koli", 400, 520, 260)], [esya("koli", 300, 500, 260), esya("kedi", 600, 500, 160)])
def V13(): return cift([yuz(400, 300, 200, "mutlu")], [yuz(400, 300, 200, "uzgun")])
def V14(): return dizi([parka("ap_park"), pk("kerem_yan_duz", 300), esya("kopek", 470, PZ, 150, True)], [parka("ap_park"), pk("kerem_yan_duz", 150), esya("kopek", 700, PZ - 60, 60, True)])
def V15(): return nesneler(["balon", "gunes_disk", "kagni", "agirlik_seti", "ucak", "ay_dolunay"], 3, boylar=[230, 200, 170, 170, 140, 180])


PLAN = [
    ("V01", "zıt çift", "Büyük kedi / yavru kedi", "K6 büyük-küçük", "Boyut", "2 panel bandı", V01),
    ("V02", "zıt çift", "Dolu bardak / boş bardak", "K6 dolu-boş", "Su", "2 panel bandı", V02),
    ("V03", "zıt çift", "Açık kitap / kapalı kitap", "K6 açık-kapalı", "Kapak", "2 panel bandı", V03),
    ("V04", "zıt çift", "Uzun boylu baba / kısa boylu Yusuf", "K6 uzun-kısa", "Boy", "2 panel bandı", V04),
    ("V05", "zıt çift", "Güneş / kar tanesi", "K6 sıcak-soğuk", "Simge", "2 panel bandı", V05),
    ("V06", "zıt çift", "Dede / Ece", "K6 yaşlı-genç", "Yaş", "2 panel bandı", V06),
    ("V07", "zıt çift", "Uçak / kağnı", "K6 hızlı-yavaş", "Taşıt", "2 panel bandı", V07),
    ("V08", "zıt çift", "Şehir gündüz / gece", "K6 gece-gündüz, aydınlık-karanlık", "Işık", "2 panel bandı", V08),
    ("V09", "zıt çift", "Ağırlık / balon", "K6 ağır-hafif", "Nesne", "2 panel bandı", V09),
    ("V10", "zıt çift", "Kedi ağacın tepesinde / dibinde", "K6 yukarı-aşağı", "Kedinin yeri", "2 panel bandı", V10),
    ("V11", "zıt çift", "Kalın kitap / ince kitap", "K6 kalın-ince", "Kalınlık", "2 panel bandı", V11),
    ("V12", "zıt çift", "Kedi kolinin içinde / dışında", "K6 iç-dış", "Kedinin yeri", "2 panel bandı", V12),
    ("V13", "zıt çift", "Mutlu yüz / üzgün yüz", "K6 sevinçli-üzgün", "Ağız", "2 panel bandı", V13),
    ("V14", "zıt çift", "Köpek yakın / uzak", "K6 yakın-uzak", "Uzaklık", "2 panel bandı", V14),
    ("V15", "eşleştirme ızgarası", "Balon, güneş, kağnı, ağırlık, uçak, ay (karışık zıt çiftler)", "K6 zıt eşleştirme", "Çiftler", "6 alt bant", V15),
]

if __name__ == "__main__":
    uret(PLAN, OUT, KOD, "Kelimelerin zıt anlamlılarını bulur", "4. sınıf Türkçe (2019 programı), 1-4. hafta. Hedef görselli oran %50.", sys.argv)
