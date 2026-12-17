#!/usr/bin/env python3
"""YKS payına göre deneme / GİS soru dağılımı (Deneme Kataloğu DTür2, DTür4).

Konu payları branş profilinden okunur (brans/<ders>.json → konu_paylari).
Kullanım:
  python3 dagilim.py brans/kimya.json --profil TYT_kimya_7 --blok 7 --kapsam K1-K5,K6:5/7 [--adet 4]
  python3 dagilim.py brans/kimya.json --profil AYT_kimya_13 --blok 13 --kapsam A1-A5 --adet 3
Kapsam: konu kodları (ilk kelime: K1, A3…). "K6:5/7" yarım konu = işlenen ÖÇ oranı.
"Ön koşul" ile başlayan satır sabit pay alır (AYT'de 2) ve kapsamda yazılmasa da eklenir.
Yöntem: en büyük kalan (ağırlık = ders saati; eşitlikte müfredatta önce gelen konu); --adet > 1 ise kitap toplamı korunur ve konular denemelere döndürülür.
"""
import json, argparse, sys
from fractions import Fraction

def hamilton(w, n):
    s = sum(w.values())
    if s == 0 or n <= 0: return {k: 0 for k in w}
    ex = {k: v * n / s for k, v in w.items()}
    fl = {k: int(x) for k, x in ex.items()}
    # eşitlikte (1e-9) müfredatta önce gelen konu kazanır (sorted kararlıdır)
    for k in sorted(ex, key=lambda k: -round(ex[k] - fl[k], 9))[: n - sum(fl.values())]: fl[k] += 1
    return fl

def kapsam_coz(kapsam, kodlar):
    sec = {}
    for parca in kapsam.replace("–", "-").split(","):
        parca = parca.strip()
        if not parca: continue
        oran = 1.0
        if ":" in parca:
            parca, o = (x.strip() for x in parca.split(":", 1))
            try: oran = float(Fraction(o))
            except (ValueError, ZeroDivisionError): oran = 0
            if not 0 < oran <= 1: sys.exit(f"? Yarım konu oranı anlaşılmadı: {parca}:{o}. İşlenen ÖÇ / konunun ÖÇ sayısı diye yaz (K6:5/7).")
        if "-" in parca:
            a, b = (k.strip() for k in parca.split("-", 1))
            if a in kodlar and b in kodlar:
                a, b = sorted((kodlar.index(a), kodlar.index(b)))
                for k in kodlar[a:b + 1]: sec[k] = 1.0
                sec[kodlar[b]] = oran                     # K1-K6:5/7 → yalnız son konu yarım
            else: sec[parca] = oran
        else:
            sec[parca] = oran
    yok = [k for k in sec if k not in kodlar]
    if yok or not sec: sys.exit(f"? Konu kodu bulunamadı: {', '.join(yok) or kapsam}. Bu profilin kodları: {', '.join(kodlar)}")
    return {k: sec[k] for k in kodlar if k in sec}             # kapsam hangi sırayla yazılırsa yazılsın müfredat sırası

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("profil_dosyasi"); ap.add_argument("--profil", required=True)
    ap.add_argument("--blok", type=int, required=True); ap.add_argument("--kapsam", required=True)
    ap.add_argument("--adet", type=int, default=1)
    a = ap.parse_args()
    try: paylar = json.load(open(a.profil_dosyasi, encoding="utf-8")).get("konu_paylari", {})
    except OSError: sys.exit(f"? Branş profili dosyası bulunamadı: {a.profil_dosyasi}")
    if a.profil not in paylar: sys.exit(f"? Profil bulunamadı: {a.profil}. Bu dosyadaki profiller: {', '.join(paylar) or 'yok'}")
    P = paylar[a.profil]
    sabit = {r[0]: r[2] for r in P if r[0].startswith("Ön koşul")}
    satir = {r[0].split()[0]: r for r in P if not r[0].startswith("Ön koşul")}
    sec = kapsam_coz(a.kapsam, list(satir))
    w = {k: (satir[k][3] if len(satir[k]) > 3 and satir[k][3] else satir[k][2]) * o for k, o in sec.items()}
    sabit_n = int(round(sum(sabit.values())))
    kalan = a.blok - sabit_n
    if kalan < 1 or a.adet < 1: sys.exit(f"? Soru sayısı en az {sabit_n + 1}, deneme sayısı en az 1 olmalı" + (f" ({sabit_n} soru ön koşula ayrılır)." if sabit_n else "."))
    ad = lambda k: satir[k][0]
    print(f"Profil {a.profil} · blok {a.blok} · kapsam {a.kapsam}" + (f" · sabit ön koşul {sabit_n}" if sabit_n else ""))
    tek = hamilton(w, kalan)
    print("\nTek deneme:")
    for k in w: print(f"  {ad(k):45s} {tek[k]}   (tam pay {w[k] * kalan / sum(w.values()):.2f})")
    if sabit_n: print(f"  {'Ön koşul havuzu':45s} {sabit_n}")
    if a.adet > 1:
        top = hamilton(w, kalan * a.adet)
        print(f"\nKitap ({a.adet} deneme, {a.blok * a.adet} soru) toplamı: " + " · ".join(f"{k} {top[k]}" for k in w))
        atanan = {k: 0 for k in w}
        for i in range(a.adet):
            hedef = {k: top[k] * (i + 1) / a.adet - atanan[k] for k in w}
            d = {k: 0 for k in w}
            for _ in range(kalan):
                k = max(hedef, key=lambda k: hedef[k] - d[k]); d[k] += 1
            for k in w: atanan[k] += d[k]
            print(f"  Deneme {i + 1}: " + " · ".join(f"{k} {d[k]}" for k in w if d[k]) + (f" · Ön k. {sabit_n}" if sabit_n else ""))

if __name__ == "__main__":
    main()
