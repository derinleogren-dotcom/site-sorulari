import json,glob,os,re
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def setler(kaz):
    """kaz: SB.7.2.1 ya da ITA832 -> [(set_adi, yol)]"""
    if kaz.startswith("SB"):
        p=glob.glob(f"{KOK}/ortaokul_sosyal/{kaz[3]}/{kaz}/**/sorular.json",recursive=True)
    else:
        b=kaz[:5] if kaz.startswith("ITA82") else kaz
        t=f"{KOK}/ortaokul_havuz/inkilap/{b}_havuz"
        p=glob.glob(f"{t}/{kaz}/**/sorular.json" if kaz.startswith("ITA82") else f"{t}/**/sorular.json",recursive=True)
    o=[]
    for y in sorted(p):
        if re.search(r"/(ornek_v2|ornek|eski_v1|denetim|_pilot)/",y): continue
        k=os.path.basename(os.path.dirname(y)); k=re.sub(r"^\d_(SB\.[\d.]+_|ITA\d+_)","",k)
    
        if k in("Yazili","OYSS"): k=k+"A"
        if os.path.basename(os.path.dirname(y))=="test": k="T01"
        o.append((k,y))
    return o
def oku(y): return json.load(open(y,encoding="utf-8"))
def sorular(d):
    """[(no, soru, oyss_mu)]; ITA82 setlerinin acik_uclu maddeleri de gelir"""
    q=d["sorular"] if isinstance(d,dict) else d
    r=[(str(s["no"]),s) for s in q]
    if isinstance(d,dict): r+=[(str(s["no"]),s) for s in d.get("acik_uclu") or []]
    return r
