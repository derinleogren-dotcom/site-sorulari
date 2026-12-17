"""OYSS (açık uçlu) madde yardımcısı: kazanım başına 15 madde, iki sete (8 + 7) bölünür; her set 100 puan."""
import json, os

def M(z, uyaran, kok, parts, tam, kismi, sifir, **k):
    """parts: [(etiket, kök, beklenen, puan), ...]"""
    P = [{"label": a, "kok": b, "beklenen": c, "puan": d} for a, b, c, d in parts]
    q = {"tur": "açık uçlu", "zorluk": {"K": "kolay", "O": "orta", "Z": "zor"}[z], "uyaran": uyaran, "baglam": k.pop("baglam", True),
         "kok_tipi": "olumlu", "kok": kok, "parts": P, "puan": sum(p["puan"] for p in P) or k.pop("puan", 20),
         "beklenen": "; ".join(f"{p['label']}) {p['beklenen']}" for p in P) or k.pop("beklenen", ""),
         "puanlama_anahtari": {"tam": tam, "kismi": kismi, "sifir": sifir}, "surum": 1}
    if not P: q["cevap_mm"] = k.pop("cevap_mm", 150)
    q.update(k); return q

def olcekle(S, hedef=100):
    """Set toplamını 100'e getirir: son maddenin puanını ayarlar (yazma görevi)."""
    t = sum(q["puan"] for q in S)
    son = S[-1]; fark = hedef - t
    if son["parts"]:
        son["parts"][-1]["puan"] += fark; son["puan"] = sum(p["puan"] for p in son["parts"])
    else: son["puan"] += fark

def yaz_oyss(S, klasor, sinif, kaz_kod, kaz_metin, kod_onek, baslik_konu, hafta, bolumler=None):
    """S: 15 madde. 1-8 → OYSS01, 9-15 → OYSS02. Son madde her sette yazma görevi olmalı."""
    os.makedirs(klasor, exist_ok=True)
    for i, q in enumerate(S): q["kod"] = f"{kod_onek}_OYSS_{i+1:02d}"; q["ogrenme_ciktisi"] = f"{kaz_kod}. {kaz_metin}"; q.setdefault("hafta", hafta)
    havuz = {"kademe": "ortaokul", "ders": "Türkçe", "ders_kod": "turkce", "sinif": sinif, "program": "maarif" if sinif < 8 else "2018",
             "baslik": f"Türkçe · {kaz_kod} {baslik_konu} · OYSS havuzu ({len(S)} madde)", "sinav_profili": "ortak sınav", "sorular": S}
    json.dump(dict(havuz, sorular=[{x: y for x, y in q.items() if x != "_v"} for q in S]), open(os.path.join(klasor, "havuz.json"), "w"), ensure_ascii=False, indent=1)
    for n, (a, b) in enumerate(bolumler or [(0, 8), (8, 15)], 1):
        T = [dict(q) for q in S[a:b]]
        for j, q in enumerate(T): q["no"] = j + 1
        olcekle(T)
        d = dict(havuz, sorular=T, baslik=f"Türkçe · {kaz_kod} {baslik_konu} · OYSS {n:02d}", set_no=f"{n:02d}", sinav_profili="ortak sınav")
        k = os.path.join(klasor, f"oyss{n:02d}"); os.makedirs(k, exist_ok=True)
        from gorsel_bag import bagla
        for q in T:
            v = q.pop("_v", None)
            if v: q["gorsel"] = bagla(v[0], v[1], k, **(v[2] if len(v) > 2 else {}))
        json.dump(d, open(os.path.join(k, "sorular.json"), "w"), ensure_ascii=False, indent=1)
        print(k, len(T), "madde", sum(q["puan"] for q in T), "puan")
