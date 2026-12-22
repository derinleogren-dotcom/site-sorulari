"""Test köklerinde soru cümlesini (son paragraf) kalın yapar. python3 kalin.py KAZ..."""
import sys,json
from ortak import *
for k in sys.argv[1:]:
    for a,y in setler(k):
        d=oku(y);n=0
        for i,s in sorular(d):
            if s.get("secenekler") and "<b>" not in s["kok"]:
                p=s["kok"].rsplit("\n\n",1)
                if len(p)==2 and p[1].strip().endswith(("?",":")) : s["kok"]=p[0]+"\n\n<b>"+p[1].strip()+"</b>";n+=1
                elif len(p)==1 and p[0].strip().endswith("?"):
                    import re
                    m=re.match(r"(?s)(.*[.!”\"]\s)([^.!?]*\?)$",p[0].strip()); s["kok"]=(m[1].rstrip()+"\n\n<b>"+m[2]+"</b>") if m else "<b>"+p[0].strip()+"</b>";n+=1
                else: print("bak",k,a,i,s["kok"][-120:])
        if n: json.dump(d,open(y,"w"),ensure_ascii=False,indent=1)
