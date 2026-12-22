"""Testlerdeki dogru_metin alanını güncel doğru şıkla eşitler. Tekrar çalıştırmak zararsızdır."""
import glob, json, os
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
n = 0
for f in glob.glob(f"{KOK}/*/[1-4]_sinif/*/test/sorular.json"):
    d = json.load(open(f, encoding="utf-8"))
    degisti = 0
    for s in d if isinstance(d, list) else d["sorular"]:
        if "dogru_metin" not in s:
            continue
        i = "ABCDE".index(s["cevap"])
        t = s["secenekler"][i] if isinstance(s["secenekler"], list) else s["secenekler"][s["cevap"]]
        if s["dogru_metin"] != t:
            s["dogru_metin"] = t
            degisti += 1
    if degisti:
        json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        n += degisti
print("eşitlenen:", n)
