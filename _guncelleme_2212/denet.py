"""Bütünlük denetimi: python3 denet.py"""
import sys,re,collections
from ortak import *
SOS=[f"SB.{g}.{x}" for g,l in((5,"1.1 1.2 1.3 2.1 2.2 2.3 2.4 3.1 3.2 3.3"),(6,"1.1 1.2 1.3 2.1 2.2 2.3 3.1 3.2 3.3 3.4"),(7,"1.1 1.2 1.3 2.1 2.2 3.1 3.2 3.3 4.1")) for x in l.split()]
INK=[f"ITA{x}" for x in "811 812 813 814 821 822 823 824 825 826 827 828 831 832 833 834 835".split()]
if __name__=="__main__":
    T=collections.defaultdict(collections.Counter);bek=collections.Counter();sor=[]
    for k in SOS+INK:
        g=k[:4] if k[0]=="S" else "INK";cum=collections.Counter()
        for a,y in setler(k):
            d=oku(y);tb=collections.Counter()
            for n,s in sorular(d):
                T[g]["soru"]+=1;T[g][s.get("duzeltme") or "KARARSIZ"]+=1;e=f"{k} {a} [{n}]"
                if s.get("gorsel_bekleyen"):T[g]["bekleyen"]+=1;bek[s["gorsel_bekleyen"]]+=1
                if s.get("gorsel_cizilecek"):sor.append(e+" cizilecek kalmış")
                if s.get("gorsel") and not os.path.exists(os.path.join(os.path.dirname(y),s["gorsel"])):sor.append(e+" görsel dosyası yok "+s["gorsel"])
                if s.get("ciz") : sor.append(e+" ciz alanı")
                if s.get("secenekler"):
                    c=s["cevap"];o=s["secenekler"]
                    if len(o)!=4 or c not in "ABCD" or set(s["celdiriciler"])!=set("ABCD")-{c}:sor.append(e+f" yapı {c} {sorted(s['celdiriciler'])} {len(o)}")
                    m=re.findall(r"Cevap:?\s+([A-D])\b(?![,-])",s.get("sonuc") or "")
                    if m and m[-1]!=c:sor.append(e+f" harf {c} {s['sonuc'][-60:]}")
                    if not isinstance(o[0],list):
                        u=[len(x) for x in o];i="ABCD".index(c);mx=max(u[:i]+u[i+1:]);T[g]["test"]+=1;T[g]["doğru en uzun"]+=u[i]>mx;T[g]["belirgin"]+=u[i]>1.1*mx and u[i]-mx>=6
                    if s["kok"].count("<b>")!=s["kok"].count("</b>") or s["kok"].count("<u>")!=s["kok"].count("</u>"):sor.append(e+" etiket bozuk")
                    q=re.findall(r"<b>(.*?)</b>",s["kok"],re.S);cum[q[-1] if q else s["kok"][-80:]]+=1
                else:
                    if s.get("puan") and sum(p["puan"] for p in s["parts"])!=s["puan"]:sor.append(e+" puan")
        for q,v in cum.items():
            if v>1:sor.append(f"{k} aynı soru cümlesi x{v}: {q[:90]}")
    for g in T:print(g,dict(T[g]))
    print("aynı bekleyen kod",[b for b,v in bek.items() if v>1]);print(len(sor));print("\n".join(sor[:60]))
