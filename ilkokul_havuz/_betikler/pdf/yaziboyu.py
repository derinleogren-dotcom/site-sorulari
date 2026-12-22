"""Görseldeki en küçük yazının x-yüksekliğini tahmin eder (görsel genişliğine oranla). Yazı bulamazsa None."""
import numpy as np
from PIL import Image
from scipy import ndimage as nd


def x_orani(im):
    g = im.convert("L")
    if g.width > 2400: g = g.resize((2400, round(g.height * 2400 / g.width)))
    a = np.asarray(g, dtype=np.int16); W = a.shape[1]
    ort = nd.uniform_filter(a.astype(np.float32), size=max(15, W // 45))
    en_kucuk = None; sayilar = []; satirlar = []   # (x-yüksekliği, harf sayısı)
    for acik, maske in enumerate((a < ort - 28, a > ort + 38)):          # koyu yazı, açık yazı
        et, n = nd.label(maske, np.ones((3, 3)))
        if not n: continue
        kut = nd.find_objects(et); alan = np.bincount(et.ravel())[1:]
        k = np.array([(s[0].start, s[0].stop, s[1].start, s[1].stop) for s in kut]); h, w = k[:, 1] - k[:, 0], k[:, 3] - k[:, 2]
        dol = alan / (h * w)
        iyi = (h >= 6) & (h <= W * .05) & (w >= h * .25) & (w <= h * 1.7) & (dol > .22) & (dol < .9)
        if acik: iyi &= np.array([ort[t:b, l:r].mean() < 165 for t, b, l, r in k])   # harflerin içindeki boşluk değil, koyu zemindeki yazı
        k, h, w = k[iyi], h[iyi], w[iyi]
        if len(k) < 5: continue
        # aynı taban çizgisinde yan yana ≥5 benzer boyda harf = yazı satırı
        sir = np.lexsort((k[:, 2], np.round(k[:, 1] / 3))); k, h, w = k[sir], h[sir], w[sir]
        dizi = [0]
        def bitir():
            if len(dizi) >= 5:
                hs = h[dizi]; x = np.percentile(hs, 30)
                ws = w[dizi]
                if ws.std() / ws.mean() > .16 and np.mean((hs > x * .8) & (hs < x * 1.7)) > .8:
                    satirlar.append((x, len(dizi)))   # pencere, kitap gibi eş enli dizilişler yazı sayılmaz
            elif len(dizi) in (3, 4) and np.ptp(h[dizi]) <= max(1, .1 * h[dizi].mean()): sayilar.append(float(h[dizi].mean()))   # 440, 1000 gibi sayılar
        for i in range(1, len(k)):
            o = dizi[-1]
            if abs(k[i, 1] - k[o, 1]) <= max(2, .15 * h[o]) and 0 <= k[i, 2] - k[o, 3] + 1 <= 1.6 * max(h[i], h[o]) and .5 < h[i] / h[o] < 2: dizi.append(i)
            else: bitir(); dizi = [i]
        bitir()
    satirlar = [s for s in satirlar if s[0] >= W * .0075]     # daha küçüğü desendir (cam, kitap)
    for x, _ in sorted(satirlar):     # o boyda en az 9 harf varsa gerçek yazıdır
        if sum(n for y, n in satirlar if x <= y < x * 1.3) >= 9: en_kucuk = x; break
    sayilar = [y for y in sayilar if y >= W * .0095]
    if en_kucuk is None and len(sayilar) >= 3: en_kucuk = float(np.median(sayilar)) * .8   # rakam yüksekliği → x-yüksekliği
    return None if en_kucuk is None else float(en_kucuk / W)


if __name__ == "__main__":
    import sys
    for y in sys.argv[1:]:
        o = x_orani(Image.open(y).convert("RGB")); print(y.split("/")[-1], o and round(o * 80, 2), "mm (80 mm genişlikte)")
