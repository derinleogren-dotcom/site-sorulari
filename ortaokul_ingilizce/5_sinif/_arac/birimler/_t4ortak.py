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


# ---- Eylemi gerçekten yapılan hobi panelleri (nesne elde / eylem pozu). a = panel yükseklik/genişlik oranı.
def _damla(noktalar, r=0.012):
    return lambda W, H: "".join(K.circle(x * W, y * H, r * H, "#6FB7E8", sw=1.5) for x, y in noktalar)


def p_orgu(bg="ap_salon", kx=0.35, h=0.62, a=0.55, kisi="nine"):
    d = 0.08 * a / 0.625
    return dict(bg=bg, kisiler=[(kisi, "yan_oturan", kx, h)], nesneler=[("atki", kx + d, 0.97 - 0.45 * h, 0.2 * h, "merkez")],
                ham=[orgu_sisi(kx + d * 0.94, 0.97 - 0.54 * h, 0.08 * h)])


def p_bisiklet(bg="ap_park", kx=0.5, h=0.75, kisi="kerem"):
    return dict(bg=bg, kisiler=[(kisi, "yan_bisiklette", kx, h)])


def p_sula(bg="ap_park", kx=0.3, h=0.7, a=0.55, kisi="dede"):
    d = 0.13 * a / 0.625 * h / 0.62; hx, hy = kx + d, 0.97 - 0.76 * h
    return dict(bg=bg, kisiler=[(kisi, "yan_gosteren", kx, h)],
                nesneler=[("cicek_saksi_pembe", hx + 0.14, 0.97, 0.2), ("cicek_saksi_sari", hx + 0.27, 0.97, 0.2)],
                ham=[lambda W, H: K.nesne("sulama_kabi", (hx + 0.03) * W, (hy + 0.03) * H, h=0.13 * H, capa="merkez", aci=28),
                     _damla([(hx + 0.09 + i * 0.012, hy + 0.1 + i * 0.06) for i in range(4)])])


def p_yemek(bg="ap_mutfak", kx=0.3, h=0.7, a=0.55, kisi="anne", tabak=("corba_kase",), boylar=(0.16, 0.1)):
    d = 0.13 * a / 0.625 * h / 0.62; hx, hy = kx + d, 0.97 - 0.76 * h
    tx = hx + 0.08
    return dict(bg=bg, masa=[(hx - 0.02, 0.66, 0.4)], kisiler=[(kisi, "yan_gosteren", kx, h)],
                nesneler=[(t, tx + i * 0.13, 0.665, boylar[min(i, len(boylar) - 1)]) for i, t in enumerate(tabak)],
                ham=[lambda W, H: K.line(hx * W, hy * H, tx * W, 0.6 * H, sw=7, color="#8A8F98") + K.circle(tx * W, 0.6 * H, 0.018 * H, "#8A8F98", sw=2),
                     lambda W, H: "".join(f'<path d="M{(tx + dx) * W},{0.5 * H} q{0.015 * W},{-0.04 * H} 0,{-0.08 * H} q{-0.015 * W},{-0.04 * H} 0,{-0.08 * H}" fill="none" stroke="#B8C4CE" stroke-width="5"/>' for dx in (-0.04, 0.0, 0.04))])


def p_kitap(bg="ap_salon", kx=0.4, h=0.66, a=0.55, kisi="dede"):
    d = 0.08 * a / 0.625
    return dict(bg=bg, kisiler=[(kisi, "yan_oturan", kx, h)], nesneler=[("kitap_acik", kx + d, 0.97 - 0.55 * h, 0.13 * h, "merkez", 14)])


def p_resim(bg="ap_salon", kx=0.3, h=0.68, a=0.55, kisi="nine"):
    d = 0.13 * a / 0.625 * h / 0.62; hx, hy = kx + d, 0.97 - 0.76 * h
    return dict(bg=bg, kisiler=[(kisi, "yan_gosteren", kx, h)], nesneler=[("tuval_sovale", hx + 0.13, 0.97, 0.62)],
                ham=[lambda W, H: K.line(hx * W, hy * H, (hx + 0.06) * W, (hy - 0.02) * H, sw=6, color="#8B5E3C") + K.circle((hx + 0.062) * W, (hy - 0.02) * H, 7, "#E8453C", sw=1.5)])


def p_piyano(bg="ap_salon", kx=0.34, h=0.6, kisi="anne"):
    return dict(bg=bg, kisiler=[(kisi, "yan_oturan", kx, h)], nesneler=[("piyano_dik", kx + 0.3, 0.97, 0.5)])


def p_kahvalti(bg="ap_mutfak", kx=0.3, h=0.7, a=0.55, kisi="baba"):
    return p_yemek(bg, kx, h, a, kisi, tabak=("yumurta_ikili", "ekmek"), boylar=(0.07, 0.07))


def p_futbol(bg="ap_park", kx=0.4, h=0.6, kisi="emre"):
    return dict(bg=bg, kisiler=[(kisi, "yan_kosan", kx, h)], nesneler=[("futbol_topu", kx + 0.2, 0.95, 0.13)])
