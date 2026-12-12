import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
from s6_2_1_ortak import etiketle
from s6_2_3_ortak import anahtar_s
from s6_3_3_ortak import yaz_kutu, N
KAZ = "SB.7.1.1"; OC = "SB.7.1.1 Dâhil olduğu gruplarda ve sosyal hayatta etkili iletişimin önemini sorgulayabilme"
BAS = "Sosyal Bilgiler 7 · SB.7.1.1 Gruplarda ve Sosyal Hayatta Etkili İletişim · "
def vv(kod, **kw): return vg("SB.7.1.1_" + kod, **kw)
# Bileşenler: a merak ettiği konuları tanımlar · b sorular sorar · c bilgi toplar · ç bilgilerin doğruluğunu değerlendirir · d olumlu iletişimin önemine çıkarım yapar
# V01 iki panel: i0 Zeynep-Ali yüz yüze (dinliyor), i1 Ali eğilmiş telefona bakıyor; bant 0, 1 panel altı
# V02 iletişim süreci: Emre (gönderici) + balon (mesaj) → telefon (kanal) → Defne (alıcı); turuncu geri bildirim oku; bant 0-3 üst, 4 alt
# V03 kartlar i0 mektup, i1 akıllı telefon, i2 radyo, i3 gazete, i4 televizyon, i5 telgraf; bant 0-5
# V04 grup çalışması: Ali, Zeynep, Emre, Elif; 4 balon (v04)
# V05 beden dili: i0 Can düz (gözlüklü), i1 Defne sırtı dönük, i2 Emre işaret ediyor, i3 Zeynep yukarı bakıyor; bant 0-3
# V06 sütun: isaret 0-4 (turuncu 11, sarı 9, mavi 8, yeşil 6, mor 4); bant 0-6 eksen (0..12), 7-11 sütun adları
# V07 sokak: kamyon gürültüsü, Ali (turuncu) ve Can (mor), balon (v07)
# V08 iki panel: i0 Elif-Zeynep sakin; i1 Emre Can'a işaret ediyor; balonlar (v08); bant 0, 1
# V09 kulüp toplantısı: öğretmen, Ali, Defne, Emre, Elif; isaret 0-3 baş üstü numara; adlar v09()
# V10 akış: kum saati → balon → ampul → tik; bant 0-3; balon v10
# V11 telefon: 5 mesaj balonu (sol beyaz gelen, sağ yeşil giden), isaret 0-4
# V12 aile sofrası: baba, Ali, anne, Elif; balon baba (sol) ve Elif (sağ) (v12)
def _ad(s, adlar): return etiketle(s, adlar)
def v04(m, adlar=True, fs=30):
    s = vv("V04")
    if adlar: s = _ad(s, [(240, 830, 120, 46, "Ali"), (490, 830, 140, 46, "Zeynep"), (980, 830, 120, 46, "Emre"), (1240, 830, 120, 46, "Elif")])
    return yaz_kutu(s, [(x, 40, 340, 140, t) for x, t in zip((40, 430, 840, 1230), m) if t], fs=fs)
def v07(t, fs=32):
    s = _ad(vv("V07"), [(1000, 830, 110, 46, "Ali"), (1250, 830, 110, 46, "Can")])
    return yaz_kutu(s, [(1000, 60, 360, 140, t)], fs=fs) if t else s
def v08(t1, t2, bant=None, isaret=None, fs=30):
    s = vv("V08", bant=bant or {}, isaret=isaret or {})
    s = _ad(s, [(210, 520, 120, 44, "Elif"), (470, 520, 140, 44, "Zeynep"), (990, 520, 120, 44, "Emre"), (1290, 520, 110, 44, "Can")])
    s = s.replace("</svg>", "".join(f'<rect x="{x + 6}" y="56" width="318" height="96" rx="12" fill="#FFFFFF"/>' for x in (80, 850)) + "</svg>")
    return yaz_kutu(s, [(x, 50, 330, 100, t) for x, t in ((80, t1), (850, t2)) if t], fs=fs)
def v09(isaret=None, adlar=True):
    s = vv("V09", isaret=isaret or {})
    return _ad(s, [(590, 830, 120, 46, "Ali"), (840, 830, 130, 46, "Defne"), (1090, 830, 120, 46, "Emre"), (1340, 830, 120, 46, "Elif")]) if adlar else s
def v10(bant, balon="", fs=28):
    s = vv("V10", bant=bant)
    return yaz_kutu(s, [(505, 140, 190, 100, balon)], fs=fs) if balon else s
V11_B = [(590, 110, 280, 110), (730, 242, 280, 90), (590, 354, 280, 140), (730, 516, 280, 110), (590, 648, 280, 90)]
def v11(m, isaret=None, fs=30):
    s = vv("V11", isaret=isaret or {})
    return yaz_kutu(s, [(*V11_B[i], t) for i, t in enumerate(m) if t], fs=fs)
def v12(t_baba, t_elif, fs=30):
    s = _ad(vv("V12"), [(260, 830, 120, 46, "Baba"), (500, 830, 110, 46, "Ali"), (990, 830, 120, 46, "Anne"), (1220, 830, 110, 46, "Elif")])
    return yaz_kutu(s, [(x, 40, 360, 130, t) for x, t in ((120, t_baba), (1120, t_elif)) if t], fs=fs)
def v02(m="", bant=None, fs=28):
    s = vv("V02", bant=bant or {})
    return yaz_kutu(s, [(360, 120, 260, 110, m)], fs=fs) if m else s
