"""python3 uzun.py KAZ... : doğru şıkkı belirgin en uzun olan sorular"""
import sys
from ortak import *
for k in sys.argv[1:]:
    for a,y in setler(k):
        for n,s in sorular(oku(y)):
            if not s.get("secenekler"):continue
            u=[len(x) for x in s["secenekler"]];i="ABCD".index(s["cevap"]);m=max(u[:i]+u[i+1:])
            if u[i]>1.1*m and u[i]-m>=6:
                print(f"\n## {k} {a} [{n}] {u[i]}/{m}\n{s['kok']}");[print(f" {h}{'*' if h==s['cevap'] else ''} {x}"+("" if h==s['cevap'] else f"   <{s['celdiriciler'].get(h)}>")) for h,x in zip("ABCD",s["secenekler"])];print("ÇÖZ:",s.get("ilke"),"|",s.get("veri"),"|",s.get("sonuc"))
