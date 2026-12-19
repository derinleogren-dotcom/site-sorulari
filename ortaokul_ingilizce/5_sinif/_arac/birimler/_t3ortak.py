# Tema 3 ortak görsel yardımcıları (icerik.py içinde exec ile yüklenir; cerceve globals'ı kullanır)
# Karakter görünüşleri (on_duz çizimi):
#  ali: kısa kahverengi saç, turuncu tişört, kot pantolon, gri spor ayakkabı
#  can: kıvırcık siyah saç, gözlük, mor kapüşonlu, kot, beyaz spor ayakkabı
#  defne: uzun kızıl örgülü saç, kırmızı ceket, beyaz bluz, kot, kırmızı ayakkabı
#  elif: uzun açık kahve düz saç, kırmızı saç bandı, sarı kazak, koyu gri pantolon, kahverengi ayakkabı
#  emre: kısa siyah saç, yeşil-beyaz çizgili tişört, bej pantolon, koyu spor ayakkabı
#  zeynep: kahverengi at kuyruğu, açık mavi kazak, lacivert pantolon, beyaz spor ayakkabı
#  ayse: kısa siyah küt saç, yeşil hırka, kahverengi etek, siyah külotlu çorap
#  ece: iki yandan toplu kahve saç, pembe elbise, gri tayt, pembe spor ayakkabı
#  kerem: çok kısa koyu saç, mavi tişört, lacivert pantolon, mavi spor ayakkabı
#  yusuf: kısa sarımsı kahve saç, kırmızı kazak, kot, koyu spor ayakkabı


def dizi(kisiler, etiketler, W=1600, H=900, bg=None, yazilar=()):
    """Yan yana kişiler (ad, poz) ve altlarında etiket."""
    n = len(kisiler)
    spec = dict(kisiler=[(a, p, (i + 0.5) / n, 0.72) + ((False, 0.83),) [0:0] for i, (a, p) in enumerate(kisiler)])
    spec["kisiler"] = [(a, p, (i + 0.5) / n, 0.74, False, 0.84) for i, (a, p) in enumerate(kisiler)]
    if bg: spec["bg"] = bg
    yz = [kutu(i / n + 0.01, 0.86, 1 / n - 0.02, 0.12, e, kalin=True, maks=46) for i, e in enumerate(etiketler)] + list(yazilar)
    return sahne(spec, yz, W, H)


def rutin(saatler, ikonlar, etiketler=None, bos=None, W=1600, H=700, gece=()):
    """gece: akşam/gece olan adımların indeksleri; kartın köşesine ay çizilir (9.00 akşam ↔ sabah karışmasın)."""
    n = len(saatler)
    yz = []
    if etiketler:
        cw = 0.96 / n
        yz = [kutu(0.02 + i * cw, 0.87, cw, 0.08, e, kalin=True, maks=34) for i, e in enumerate(etiketler)]
    def ay(W_, H_):
        cw_ = 0.96 * W_ / n
        return "".join(K.ikon("ay_hilal_ilk")(0.02 * W_ + (i + 0.5) * cw_ + cw_ * 0.27, 0.6 * H_, 0.1 * H_) for i in gece)
    return sahne(dict(ham=[lambda W_, H_: K.rutin_seridi(W_, H_, saatler, ikonlar, bos=bos), ay]), yz, W, H)


def vucut(ad, isaretler, W=1600, H=1100):
    """Büyük karakter (on_duz) ve numaralı ok etiketleri. isaretler: [(etiket, (px,py) figür oranı, sol/sag)]"""
    fx, fb, fh = 0.5, 0.97, 0.92   # figür merkez x, taban y, yükseklik (H oranı)
    fw = fh * H * 0.42 / W

    def ham(W_, H_):
        o = []
        for e, (px, py), yan in isaretler:
            hx = fx * W_ + (px - 0.5) * fh * H_ * 0.334; hy = (fb - fh * (1 - py)) * H_
            kx = 0.2 * W_ if yan == "sol" else 0.8 * W_
            o.append(K.line(kx, hy, hx, hy, sw=3)); o.append(K.circle(hx, hy, 7, "#1D2A33"))
            o.append(K.rect(kx - 55 if yan == "sol" else kx, hy - 32, 55, 64, "#FFFFFF", rx=10, sw=3) if False else "")
        return "".join(o)
    yz = []
    for e, (px, py), yan in isaretler:
        hy = fb - fh * (1 - py)
        x0 = 0.08 if yan == "sol" else 0.8
        yz.append(kutu(x0, hy - 0.04, 0.12, 0.08, e, kalin=True, maks=48))
    return sahne(dict(kisiler=[(ad, "on_duz", fx, fh, False, fb)], ham=[ham]), yz, W, H)
