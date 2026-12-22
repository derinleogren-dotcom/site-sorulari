"""python3 incele.py GELEN_KLASÖR ÇIKTI_KLASÖRÜ — gelen görselleri 9'lu numaralı sayfalara dizer, yanına sorularını yazar (bakarak denetim için)."""
import sys, os, glob, subprocess
from ortak import *; from denet import SOS, INK
g, c = sys.argv[1:3]; os.makedirs(c, exist_ok=True)
G = {os.path.splitext(os.path.basename(f))[0]: f for f in glob.glob(g + "/*") if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))}
L = []
for k in SOS + INK:
    for a, y in setler(k):
        for n, s in sorular(oku(y)):
            if s.get("gorsel_bekleyen") in G: L.append((s["gorsel_bekleyen"], s))
with open(c + "/sorular.txt", "w") as o:
    for i, (b, s) in enumerate(L):
        if i % 9 == 0: o.write(f"\n===== SAYFA {i//9+1}\n")
        o.write(f"[{b}] {s['kok']}\n  " + (" | ".join(map(str, s["secenekler"])) + f"  =={s['cevap']}" if s.get("secenekler") else " / ".join(p["kok"] + " >> " + p["beklenen"] for p in s["parts"])) + (f"\n  ETİKET {s['gorsel_etiketleri']}" if s.get("gorsel_etiketleri") else "") + "\n")
for i in range(0, len(L), 9):
    subprocess.run(["montage", "-label", "%t"] + [G[b] for b, _ in L[i:i+9]] + ["-resize", "640x480", "-tile", "3x", "-geometry", "+6+6", "-pointsize", "18", "-quality", "85", f"{c}/s{i//9+1}.jpg"])
print(len(L), "eşleşen;", "sorusu yok:", sorted(set(G) - {b for b, _ in L}))
