"""Kör çözüm paketi üretir: python3 kor_paket.py <havuz_dizini> <kazanım_kodu ör. ITA833> <çıktı.md> T01 T02 ... | O01 ..."""
import json, sys, os, re
hv, kk, out, *setler = sys.argv[1:]
L = [f"# Kör çözüm paketi · {kk}\n", "Her soruyu yalnız buradaki metin ve görselle çöz (görseli Read ile aç). Test: harf + tek cümle gerekçe. "
     "OYSS: her bölüme kısa cevap. Olgu hatası, birden çok doğru şık, görselde okunamayan/kesik yazı, kök-görsel çelişkisi varsa `sorun` alanına yaz.\n"]
for s in setler:
    d = f"{hv}/{'setler' if s[0]=='T' else 'oyss'}/{s}"
    J = json.load(open(f"{d}/sorular.json"))
    for q in J["sorular"]:
        L.append(f"\n## {q['kod']}\n")
        if q.get("gorsel"): L.append(f"Görsel: {d}/{q['gorsel'] if q['gorsel'].startswith('gorseller') else 'gorseller/' + os.path.basename(q['gorsel'])}\n")
        kok = re.sub(r"</?b>", "**", q["kok"]); L.append(kok + "\n")
        if "secenekler" in q:
            L.append("\n".join(f"{h}) {m}" for h, m in zip("ABCD", q["secenekler"])) + "\n")
        else:
            for p in q["parts"]: L.append(f"{p['label']}) {p['kok']} ({p['puan']} puan)")
            L.append("")
open(out, "w").write("\n".join(L)); print(out, sum(1 for x in L if x.startswith("\n## ")))
