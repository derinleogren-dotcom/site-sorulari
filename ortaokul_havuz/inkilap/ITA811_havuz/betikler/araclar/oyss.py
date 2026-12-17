"""OYSS (açık uçlu) set yazıcı."""
import json, sys
from pathlib import Path
sys.path.insert(0, "/home/claude/fw/standart/araclar")
from hv import KOK, OC

def M(no, zorluk, uyaran, kok, parts, ilke, sonuc, **ek):
    q = dict(zorluk=zorluk, uyaran=uyaran, kok_tipi="olumlu", kok=kok,
             parts=[dict(label=l, kok=k, puan=p, beklenen=b) for l, k, p, b in parts],
             ilke=ilke, sonuc=sonuc, baglam=uyaran != "uyaransız", uyaranlar=[], surum=1, tur="açık uçlu", no=no)
    q["puan"] = sum(p["puan"] for p in q["parts"])
    q["beklenen"] = " ".join(f'{p["label"]}) {p["beklenen"]}' for p in q["parts"])
    q.update(ek); return q

def cz(tur, tarif, cizen="Claude (gkit vektör)", sizdirma="Cevap görselde yazılı değil."):
    return dict(tur=tur, tarif=tarif, etiketler=[], veri={}, sizdirma=sizdirma, durum="cizildi", cizen=cizen)

def oyss_yaz(klasor, kod, konu, harf, Y):
    k = KOK / klasor; (k / "gorseller").mkdir(parents=True, exist_ok=True)
    try:
        od = {q["no"]: q for q in json.load(open(k / "sorular.json"))["sorular"]}
    except FileNotFoundError: od = {}
    for q in Y:
        q["ogrenme_ciktisi"] = OC[kod]
        o = od.get(q["no"])
        if o:
            ayni = all(o.get(f) == q.get(f) for f in ("kok", "parts", "tablo"))
            q["surum"] = o.get("surum", 1) if ayni else o.get("surum", 1) + 1
    d = dict(kademe="ortaokul", ders="T.C. İnkılap Tarihi ve Atatürkçülük", ders_kod="inkilap", sinif=8, program="2018",
             baslik=f"{kod} · {konu} · OYSS havuzu {harf} ({len(Y)} madde)", sinav_profili="ortak sınav", kazanim=kod, sorular=Y)
    json.dump(d, open(k / "sorular.json", "w"), ensure_ascii=False, indent=1)
    from collections import Counter
    print(klasor, len(Y), "madde · görselli", sum(q["uyaran"] in ("resim", "şema", "grafik") for q in Y),
          "· zorluk", dict(Counter(q["zorluk"] for q in Y)), "· puan", [q["puan"] for q in Y])
    return k
