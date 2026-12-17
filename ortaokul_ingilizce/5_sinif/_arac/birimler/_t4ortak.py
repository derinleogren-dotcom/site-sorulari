# Theme 4 ortak görsel yardımcıları (icerik.py içinde exec edilir)
B2 = [(0.03, 0.04, 0.36, 0.2), (0.61, 0.04, 0.36, 0.2)]


def iki_balon(spec, sol, sag, kx1=0.3, kx2=0.7, ky=0.38):
    """spec'e iki boş balon ekler ve metinleri yazar."""
    spec = dict(spec); spec["balon"] = [(*B2[0], kx1, ky), (*B2[1], kx2, ky)]
    return sahne(spec, [balon(*B2[0], sol), balon(*B2[1], sag)])


def tek_balon(spec, metin, kx=0.3, ky=0.38, sag=False):
    b = B2[1] if sag else B2[0]
    spec = dict(spec); spec["balon"] = [(*b, kx, ky)]
    return sahne(spec, [balon(*b, metin)])


def hobi(kisi, poz, bg=None, nesne=None, kx=0.35, nx=0.65, ny=0.92, nh=0.4, kh=0.7, capa="alt", zemin=None):
    d = dict(kisiler=[(kisi, poz, kx, kh)])
    if bg: d["bg"] = bg
    else: d["zemin_renk"] = zemin or K.P["acik_gri"]
    if nesne: d["nesneler"] = [(nesne, nx, ny, nh, capa)]
    return d


def rutin(saat_list, ikonlar, etiketler=None, bos=None, H=700):
    """Saat + etkinlik şeridi; etiketler (I, II…) kutuların altına."""
    W = 1600
    def fn(yol):
        s = K.Sahne(W, H); s.ekle(K.rutin_seridi(W, H, saat_list, ikonlar, bos=bos)); s.kaydet(yol)
        if os.path.exists(yol + ".svg"): os.remove(yol + ".svg")
        if etiketler:
            n = len(saat_list); cw = 0.96 / n
            etiketle(yol + ".png", yol + ".png", [kutu(0.02 + i * cw, 0.875, cw, 0.06, e, kalin=True, maks=30) for i, e in enumerate(etiketler)])
        return yol + ".png"
    return fn


def pasta_etiketli(degerler, ikonlar, adlar, W=1600, H=1000):
    """Daire grafiği + sağda lejant (renk kutusu, ikon, ad) + dilim yüzdeleri."""
    renk = ["#4C7FC0", "#F2A93B", "#6BBF59", "#E06C75", "#9B7FD1"][:len(degerler)]
    cx, cy, r = 0.33 * W, 0.5 * H, 0.4 * H
    def ham(W_, H_):
        o = [K.pasta(cx, cy, r, degerler, None, renk)]
        for i, a in enumerate(ikonlar):
            y = H_ * (0.16 + i * 0.19)
            o.append(K.rect(0.62 * W_, y - 0.05 * H_, 0.06 * H_, 0.1 * H_, renk[i], rx=6, sw=2.5))
            o.append(K.ikon(a)(0.62 * W_ + 0.14 * H_, y, 0.13 * H_))
        return "".join(o)
    top = sum(degerler); a0 = -90; yz = []
    for d in degerler:
        a1 = a0 + 360 * d / top; am = math.radians((a0 + a1) / 2)
        x, y = cx + r * 0.62 * math.cos(am), cy + r * 0.62 * math.sin(am)
        yz.append(kutu(x / W - 0.05, y / H - 0.04, 0.1, 0.08, f"{round(100 * d / top)}%", kalin=True, maks=40)); a0 = a1
    for i, a in enumerate(adlar):
        yz.append(kutu(0.62 + 0.2 * H / W + 0.01, 0.16 + i * 0.19 - 0.05, 0.3, 0.1, a, kalin=True, maks=40))
    return sahne(dict(ham=[ham]), yz, W, H)
