import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
from s6_2_1_ortak import anahtar, yatay_grafik, etiketle
from s6_2_2_ortak import oto_anahtar
from s6_2_3_ortak import anahtar_s
KAZ = "SB.6.3.2"; OC = "SB.6.3.2 VII-XIII. yüzyıllar arasında İslam medeniyetinin eğitim, bilim, hukuk, kültür, sanat ve mimari alanlarında insanlığın ortak mirasına katkılarına dair akıl yürütebilme"
BAS = "Sosyal Bilgiler 6 · SB.6.3.2 İslam Medeniyetinin Ortak Mirasa Katkıları · "
def vv(kod, **kw): return vg("SB.6.3.2_" + kod, **kw)
# Bileşenler: a katkıları belirler · b katkıları alanlarla ilişkilendirir · c katkılar hakkında çıkarım yapar
# Alan simgeleri: kitap = eğitim (mavi), usturlap = bilim (sarı), terazi = hukuk (yeşil), hat çerçevesi = sanat/kültür (pembe), cami = mimari (turuncu)
# V01 harita: isaret 0 Mekke, 1 Medine, 2 Şam, 3 Bağdat, 4 Kahire, 5 Kurtuba, 6 Buhara, 7 Semerkant, 8 Nişabur; bant 0 alt
# V02 usturlap: isaret 0 askı halkası (üst), 1 gösterge (sağ üst), 2 dış derece halkası (sağ alt), 3 gösterge kolunun ucu (sol alt)
# V03 sınıflama: bant 0-4 alan simgeleri altında (eğitim, bilim, hukuk, sanat, mimari); kartlar i0 medrese, i1 çini tabak, i2 ebru, i3 kervansaray, i4 kum saati, i5 tezhip, i6 parşömen, i7 şadırvan
#     (ebru ve kum saati dönem dışı olabilir: dönem iddiası kurma, yalnızca alan sınıflaması)
# V04 kütüphane: Elif (kız, solda, bant 0), Can (oğlan, sağda, bant 1); masada parşömen ve kitap
# V05 mimari kartlar: b0/i0 cami, b1/i1 kervansaray, b2/i2 medrese, b3/i3 şadırvan, b4/i4 mihrap, b5/i5 minber
# V06 çölde kervansaray (yazısız)
# V07 müze: vitrin bant 0 çini tabak, 1 kitap, 2 usturlap; iki öğrenci (kız solda, oğlan sağda)
# V08 sütun: mimari 12, bilim 9, sanat 7, eğitim 5, hukuk 3; eksen bantları 0..4 = 0, 3, 6, 9, 12
# V09 masa: terazi, kitap, mühürlü belge (yazısız)
# V10 raf: isaret 0 kitap, 1 şifalı otlar, 2 havan
# V11 kavram haritası: merkez sarı daire; kutular K_UST eğitim, K_SOL mimari, K_SAG bilim, K_ALTSOL sanat, K_ALTSAG hukuk
# V12 kâğıt yolu: isaret 0 Semerkant, 1 Bağdat, 2 Kahire, 3 Kurtuba, 4 Paris, 5 Palermo; bant 0 alt
N = lambda n: {i: str(i + 1) for i in range(n)}
V08_Y = [700, 563, 426, 289, 151]
def v08(): return vv("V08", kutu=[(30, y - 30, 140, 60, t, True, 44) for y, t in zip(V08_Y, ["0", "3", "6", "9", "12"])], yazi=[(860, 60, "Müze gezisi anketi: En çok ilgimi çeken alan", 40), (8, 108, "Öğrenci sayısı", 24, "start")])
V11_K = {"egitim": (697, 20, 208, 80), "mimari": (117, 390, 206, 80), "bilim": (1277, 390, 206, 80), "sanat": (338, 1004, 206, 80), "hukuk": (1055, 1004, 206, 80)}
def v11(yaz, merkez=None):
    """yaz: {alan: metin}; kutunun içine sığacak yazı boyutu. merkez: sarı dairenin içine yazı."""
    ek = ""
    for a, t in yaz.items():
        x, y, w, h = V11_K[a]; fs = min(52, int((w - 16) * 1.85 / max(len(t), 1)))
        ek += f'<rect x="{x+4}" y="{y+4}" width="{w-8}" height="{h-8}" rx="8" fill="#FFFFFF"/>'
        ek += f'<text x="{x+w/2:.0f}" y="{y+h/2+fs*0.36:.0f}" font-family="Arial, Liberation Sans, sans-serif" font-size="{fs}" font-weight="bold" fill="#2B2B2B" text-anchor="middle">{t}</text>'
    if merkez:
        fs = min(48, int(300 * 1.85 / len(merkez)))
        ek += f'<text x="800" y="{600+fs*0.36:.0f}" font-family="Arial, Liberation Sans, sans-serif" font-size="{fs}" font-weight="bold" fill="#2B2B2B" text-anchor="middle">{merkez}</text>'
    return vv("V11").replace("</svg>", ek + "</svg>")
def v04_adlar(a=("Elif", "Can")): return etiketle(vv("V04"), [(280, 415, 150, 52, a[0]), (1145, 425, 150, 52, a[1])])
