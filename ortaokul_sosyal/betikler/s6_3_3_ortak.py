import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
from s6_2_1_ortak import anahtar, yatay_grafik, etiketle
from s6_2_2_ortak import oto_anahtar
from s6_2_3_ortak import anahtar_s
KAZ = "SB.6.3.3"; OC = "SB.6.3.3 İslamiyet'in kabulüyle Türklerin sosyal ve kültürel hayatlarında meydana gelen değişime tarihsel bağlam oluşturabilme"
BAS = "Sosyal Bilgiler 6 · SB.6.3.3 İslamiyet'in Kabulüyle Türklerde Değişim · "
def vv(kod, **kw): return vg("SB.6.3.3_" + kod, **kw)
# Bileşenler: a kaynaklara dayanarak analiz eder · b dönemin koşullarını fark eder · c sonuçları günümüz koşullarıyla karşılaştırır · ç sonuçları dönemin koşulları içinde açıklar
# V01 harita: isaret 0 Kaşgar, 1 Balasagun, 2 Buhara, 3 Semerkant, 4 Gazne, 5 Bağdat; kırmızı daire Talas; bant 0 alt
# V02 önce→sonra 4 satır (isaret 0-3 solda): 0 yazıtlı taş→kitap, 1 otağ→cami, 2 çadır→kervansaray, 3 kurgan→BOŞ (v02_bos)
# V03 3 kitap kapağı: i0/b0 kırmızı, i1/b1 mavi, i2/b2 yeşil; altta 3 boş kutu (v03_kutu)
# V04 zaman şeridi: kale, kitap, cami, kervansaray; bant 0/2/4/6 yıl (küçük), 1/3/5/7 açıklama (büyük, altta)
# V05 önce (i0, b0): bozkırda otağ ve çadır (arka plan buğday!) / sonra (i1, b1): kervansaray, cami (arka planda modern apartmanlar!)
# V06 kaynak kartları: i0 yazıtlı taş, i1 kitap, i2 sikke, i3 kervansaray, i4 çini tabak, i5 kümbet; bant 0 mavi kutu başlığı, 1 turuncu kutu başlığı
# V07 sınıf: Zeynep (kız, sol), Emre (oğlan, orta), Defne (kız, sağ); 3 boş balon (v07)
# V08 merkez cami → kitap (sol üst), kervansaray (sağ üst), hat (sol alt), BOŞ (sağ alt, v08_bos)
# V09 ticaret yolu: isaret 0 Semerkant, 1 Buhara, 2 Merv, 3 Nişabur, 4 Rey, 5 Bağdat, 6 Konya; bant 0 alt
# V10 otağ (tepesinde hilal, sirk çadırı görünümü!) i0/b0 ↔ kümbet i1/b1
# V11 i0/b0 iftar sofrası, i1/b1 bayram şekeri, i2/b2 ramazan pidesi, i3/b3 cami
# V12 sınıf: Ali (oğlan, sol), Elif (kız, sağ), büyüteç altında iki sikke (v12_adlar)
N = lambda n: {i: str(i + 1) for i in range(n)}
def _sar(t, cpl):
    sat, cur = [], ""
    for w in t.split():
        if len(cur) + len(w) + 1 > cpl and cur: sat.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    if cur: sat.append(cur)
    return sat
def yaz_kutu(svg, kutular, fs=34):
    """kutular: [(x, y, w, h, metin)] — kutu içine ortalanmış, satır kaydırmalı yazı."""
    ek = ""
    for x, y, w, h, t in kutular:
        f = fs
        while True:
            sat = _sar(t, max(6, int((w - 30) / (f * 0.53))))
            if len(sat) * f * 1.22 <= h - 16 or f <= 20: break
            f -= 2
        y0 = y + h / 2 - (len(sat) - 1) * f * 1.22 / 2 + f * 0.35
        for i, s in enumerate(sat):
            ek += f'<text x="{x + w / 2:.0f}" y="{y0 + i * f * 1.22:.0f}" font-family="Arial, Liberation Sans, sans-serif" font-size="{f}" fill="#2B2B2B" text-anchor="middle">{s}</text>'
    return svg.replace("</svg>", ek + "</svg>")
V07_B = [(102, 58, 374, 200), (612, 38, 374, 200), (1122, 58, 374, 200)]
def v07(metinler, adlar=True):
    s = vv("V07")
    if adlar: s = etiketle(s, [(235, 835, 170, 50, "Zeynep"), (725, 835, 150, 50, "Emre"), (1200, 835, 160, 50, "Defne")])
    return yaz_kutu(s, [(*V07_B[i], t) for i, t in enumerate(metinler) if t], fs=38)
def v12_adlar(): return etiketle(vv("V12"), [(320, 395, 120, 50, "Ali"), (1110, 385, 120, 50, "Elif")])
V03_K = [(96, 658, 408, 202), (596, 658, 408, 202), (1096, 658, 408, 202)]
def v03(bant=None, kutu=None, isaret=None): 
    s = vv("V03", bant=bant or {}, isaret=isaret or {})
    return yaz_kutu(s, [(*V03_K[i], t) for i, t in enumerate(kutu or []) if t], fs=42)
def v08_bos(t, fs=40): return yaz_kutu(vv("V08"), [(1150, 670, 392, 258, t)], fs=fs)
def v02_bos(t, isaret=None, fs=40): return yaz_kutu(vv("V02", isaret=isaret or {}), [(970, 910, 540, 268, t)], fs=fs)
