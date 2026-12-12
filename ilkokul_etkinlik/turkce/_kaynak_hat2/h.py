import json, os, subprocess
B="/mnt/project-files/gorseller/turkce"
OUT="/mnt/project-files/ilkokul_etkinlik/turkce"
def T(s,k,n): return f"{B}/{s}/{k}/{k}_V{n:02d}.png"
def SES(h,v): return f"{B}/1/SES_v2/{h}/SES_{h}_{v}.png"
def G(yon,img,ikon="gozle",**kw):
    d={"tip":"gorsel","ikon":ikon,"yonerge":yon,"gorsel":img}; d.update(kw); return d
def ISA(*ops,dogru=()):
    if isinstance(dogru,int): dogru=(dogru,)
    return {"tip":"isaretle","secenekler":[dict(metin=o,**({"dogru":True} if i in dogru else {})) for i,o in enumerate(ops)]}
def CIZ(yon,yuk=40,ikon="ciz",**kw):
    d={"tip":"cizim","ikon":ikon,"yonerge":yon,"yuk":yuk}; d.update(kw); return d
def ADIM(yon,adimlar,ikon="grup",**kw):
    d={"tip":"adimlar","ikon":ikon,"yonerge":yon,"adimlar":adimlar}; d.update(kw); return d
def YAZI(yon,satir=2,ikon="yaz",**kw):
    d={"tip":"yazi","ikon":ikon,"yonerge":yon,"satir":satir}; d.update(kw); return d
def ES(yon,sol,sag,cevap,ikon="eslestir",**kw):
    d={"tip":"eslestir","ikon":ikon,"yonerge":yon,"sol":sol,"sag":sag,"cevap":cevap}; d.update(kw); return d
def TAB(yon,baslik,satirlar,ikon="yaz",**kw):
    sat=[[({"cevap":c[1:]} if isinstance(c,str) and c.startswith("?") else c) for c in r] for r in satirlar]
    d={"tip":"tablo","ikon":ikon,"yonerge":yon,"baslik":baslik,"satirlar":sat}; d.update(kw); return d
def SIN(yon,gruplar,ogeler=None,ikon="gozle",**kw):
    d={"tip":"siniflandir","ikon":ikon,"yonerge":yon,"gruplar":[{"ad":a,"cevap":c} for a,c in gruplar]}
    if ogeler: d["ogeler"]=ogeler
    d.update(kw); return d
def DY(yon,ifadeler,ikon="isaretle",**kw):
    d={"tip":"dy","ikon":ikon,"yonerge":yon,"ifadeler":[{"ifade":a,"cevap":c} for a,c in ifadeler]}; d.update(kw); return d
def KART(yon,img,kirplar,ikon="yaz",gyuk=34,gsutun=25,**kw):
    d={"tip":"gorsel","ikon":ikon,"yonerge":yon,"gorsel":None}
    d.pop("gorsel")
    d["gorseller"]=[dict(yol=img,kirp=k,**e) for k,e in kirplar]; d["gyuk"]=gyuk; d["gsutun"]=gsutun; d.update(kw); return d
def kaydet(d, bas=True):
    klasor=f"{OUT}/{d['sinif']}"; os.makedirs(klasor,exist_ok=True)
    d.setdefault("ders_kod","turkce"); d.setdefault("sure","2 ders saati"); d.setdefault("bicim","bireysel")
    p=f"{klasor}/{d.get('dosya',d['kod'])+('' if d.get('dosya') else '_E1')}.json"
    json.dump(d,open(p,"w"),ensure_ascii=False,indent=1)
    if bas:
        for ek in ([],):
            r=subprocess.run(["python3","/mnt/project-files/ilkokul_etkinlik/_kod/etkinlik.py",p]+ek,capture_output=True,text=True)
            k=""
            if not k: break
        print(d['kod'], r.returncode, "\n".join(l for l in r.stderr.splitlines() if "UYARI" in l or "bilgi" in l), ek, k.strip())
    return p

import glob, tempfile, copy, re
from PIL import Image
def _boslar(pdf):
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["pdftoppm","-r","40","-png",pdf,t+"/p"],check=True)
        res=[]
        for f in sorted(glob.glob(t+"/p*.png")):
            im=Image.open(f).convert("L"); W,H=im.size; px=im.load()
            mm=H/297; best=0; run=0
            for y in range(int(40*mm),int(282*mm)):
                if all(px[x,y]>245 for x in range(int(W*.05),int(W*.95),2)): run+=1; best=max(best,run)
                else: run=0
            res.append(best/mm)
        return res
def _olcekle(g,f):
    if g["tip"]=="gorsel" or g.get("gorsel") or g.get("gorseller"):
        g["gyuk"]=round(g.get("gyuk",62)*f,1)
    if g["tip"]=="cizim": g["yuk"]=round(g.get("yuk",45)*f,1)
    for a in g.get("alt",[]): _olcekle(a,f)
def kaydet2(d,tur=5):
    d=copy.deepcopy(d); son=None
    for it in range(tur):
        p=kaydet(d,bas=False)
        r=subprocess.run(["python3","/mnt/project-files/ilkokul_etkinlik/_kod/etkinlik.py",p],capture_output=True,text=True)
        msg=r.stderr; kuc={}
        for m in re.finditer(r"ogrenci\.pdf görseller küçültüldü \{([^}]*)\}",msg):
            for k,v in re.findall(r"(\d+): ([\d.]+)",m.group(1)): kuc[int(k)]=float(v)
        if "UYARI" in msg and "ogrenci" in msg: print(d["kod"],"UYARI",msg); return
        pdf=p.replace(".json","_ogrenci.pdf"); bos=_boslar(pdf)
        degisti=False
        for i,s in enumerate(d["sayfalar"]):
            if i in kuc:
                if kuc[i]<0.995 and son and it>0 and son.get(i):  # büyütme fazla geldi: geri al yarısı
                    for g in s: _olcekle(g,1/ (1+(son[i]-1)/2)); 
                    son[i]=1; degisti=True
                continue
            if bos[i]>16:
                f=1+min(0.35,bos[i]/170)
                for g in s: _olcekle(g,f)
                son=son or {}; son[i]=f; degisti=True
        print(d["kod"],"tur",it,"boş(mm)",[round(b) for b in bos],"küçültme",kuc)
        if not degisti: break
    if degisti:
        p=kaydet(d,bas=True)

def tasi(E,kod,fp,idx,tp,pos=None):
    for d in E:
        if d["kod"]==kod:
            g=d["sayfalar"][fp].pop(idx)
            d["sayfalar"][tp].insert(len(d["sayfalar"][tp]) if pos is None else pos,g)
