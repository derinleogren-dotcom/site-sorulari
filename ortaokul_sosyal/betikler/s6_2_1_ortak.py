import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.6.2.1"; OC = "SB.6.2.1 Ülkemizin, kıtaların ve okyanusların konum özelliklerini algılayabilme"
BAS = "Sosyal Bilgiler 6 · SB.6.2.1 Ülkemizin, Kıtaların ve Okyanusların Konumu · "
def vv(kod, **kw): return vg("SB.6.2.1_" + kod, **kw)
# Bileşenler: a belirler · b görselleştirir · c özetler (göreceli konum + mutlak konum)
# V01 dünya: isaret 0 K.Amerika, 1 G.Amerika, 2 Avrupa, 3 Afrika, 4 Asya, 5 Okyanusya, 6 Pasifik (batı), 7 Atlas, 8 Hint, 9 Pasifik (güneydoğu Pasifik, sol alt), 10 Antarktika; bant 0 alt; sağ üstte pusula
# V02 Türkiye ızgara: bant 0-3 paraleller aşağıdan yukarı (36,38,40,42), bant 4-9 meridyenler soldan sağa (26,30,34,38,42,45); isaret 0 batı uç, 1 doğu uç, 2 kuzey uç (Sinop), 3 güney uç (Hatay)
# V03 küre: bant 0 sağdaki ok (Ekvator), 1 üstteki ok (Başlangıç meridyeni), 2 alt
# V04: isaret 0 Avrupa, 1 Asya, 2 Afrika, 3 Akdeniz, 4 Karadeniz, 5 Hazar; bant 0 alt
# V05: üst panel kuzey yarım küre gölgeli + Ekvator (bant 0 sol, 1 sağ alt yazı), alt panel doğu yarım küre gölgeli + Başlangıç meridyeni (bant 2, 3); Türkiye kırmızı nokta
# V06 ızgara: bant 0-4 meridyenler soldan sağa (2 kırmızı = Başlangıç), 5-9 paraleller yukarıdan aşağıya (7 kırmızı = Ekvator); noktalar: sarı(isaret 0) KB, yeşil KD, mor GD, turuncu GB
# V07 kıtalar kartı: isaret 0 Asya, 1 Afrika, 2 K.Amerika, 3 G.Amerika, 4 Avrupa, 5 Okyanusya; bant 0-5 kart altları
# V08 okyanus sütun: bant 0-6 eksen 0..180 (30'ar), 7-11 sütunlar Pasifik 165, Atlas 106, Hint 70, Güney 20, Arktik 14
# V09 denizler: isaret 0 Karadeniz, 1 Akdeniz, 2 Ege, 3 Marmara, 4 Çanakkale Boğazı, 5 İstanbul Boğazı; bant 0 alt
# V10 sınıf küre: bant 0-3 alt adlar (sol erkek, kız, öğretmen, sağ erkek); 4-7 aynı kişilerin ayak hizası
# V11: sol panel isaret 0 sarı nokta (39K-35D kesişimi), isaret 7 panel no; sağ panel isaret 1 Karadeniz, 2 Akdeniz, 3 Ege, 4 KB komşular (Balkanlar), 5 GD komşu (Suriye), 6 GD/D komşu (Irak); isaret 8 panel no; bant 0, 1 alt büyük
# V12 yakınlaştırma: bant 0 dünya, 1 Türkiye çevresi, 2 Türkiye (Ankara kırmızı), 3 Ankara ili
import re as _re
def anahtar(S, yeni):
    L = "ABCD"; assert len(yeni) == len(S)
    for q, y in zip(S, yeni):
        e = q["cevap"]
        if e == y: continue
        i, j = L.index(e), L.index(y); s = q["secenekler"]; s[i], s[j] = s[j], s[i]
        c = q["celdiriciler"]
        if y in c: c[e] = c.pop(y)
        q["cevap"] = y
        assert q["sonuc"].count(f"Cevap {e}.") == 1, q["sonuc"]
        q["sonuc"] = q["sonuc"].replace(f"Cevap {e}.", f"Cevap {y}.")
N11 = {i: str(i + 1) for i in range(11)}
PAR = {0: "36° K", 1: "38° K", 2: "40° K", 3: "42° K"}
MER = {4 + i: f"{v}° D" for i, v in enumerate((26, 30, 34, 38, 42, 45))}

# Yatay sütun grafiği: uzun etiketler çakışmasın diye (kör çözüm düzeltmesi)
from havuz_lib import txt as _txt, svg as _svg, ANA as _ANA, K as _K, KOYU as _KOYU
def yatay_grafik(baslik, etiketler, degerler, eksen, xmax, adim, renk=_ANA):
    n = len(etiketler); L, R, T = 250, 930, 90; sh = 62; B = T + n * sh
    body = _txt(500, 45, baslik, 34, True, _KOYU, "middle", 980)
    v = 0
    while v <= xmax:
        xx = L + (R - L) * v / xmax
        body += f'<line x1="{xx:.0f}" y1="{T-8}" x2="{xx:.0f}" y2="{B}" stroke="#d0d0d0" stroke-width="2"/>' + _txt(xx, B + 38, str(v), 28, False, _K, "middle")
        v += adim
    for i, (e, d) in enumerate(zip(etiketler, degerler)):
        y = T + i * sh; w = (R - L) * d / xmax
        body += _txt(L - 14, y + sh / 2 + 10, e, 30, False, _K, "end")
        body += f'<rect x="{L}" y="{y+10:.0f}" width="{max(w,3):.0f}" height="{sh-20}" fill="{renk}" stroke="{_K}" stroke-width="2.5"/>'
        body += _txt(L + w + 10, y + sh / 2 + 10, str(d), 28, True, _KOYU, "start")
    body += f'<line x1="{L}" y1="{T-8}" x2="{L}" y2="{B}" stroke="{_K}" stroke-width="3"/><line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="{_K}" stroke-width="3"/>'
    body += _txt((L + R) / 2, B + 80, eksen, 30, False, _K, "middle")
    return _svg(1000, B + 100, body)

# vg çıktısına beyaz zeminli ad etiketi ekler (V10 ad bantları görselin altında/ayakta kaldığı için)
def etiketle(s, kutular):
    ek = ""
    for x, y, w, h, t in kutular:
        ek += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#FFFFFF" fill-opacity="0.92" stroke="#2B2B2B" stroke-width="2"/>'
        ek += f'<text x="{x+w/2:.0f}" y="{y+h*0.72:.0f}" font-family="Arial, Liberation Sans, sans-serif" font-size="{int(h*0.68)}" font-weight="bold" fill="#2B2B2B" text-anchor="middle">{t}</text>'
    return s.replace("</svg>", ek + "</svg>")
V10_AD = [(265, 395, 140, 50), (490, 400, 140, 50), (1222, 255, 170, 50), (1385, 400, 130, 50)]
def v10_adlar(adlar): return etiketle(vv("V10"), [(*V10_AD[i][:4], a) for i, a in enumerate(adlar) if a])
