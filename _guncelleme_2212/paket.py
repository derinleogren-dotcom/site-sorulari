"""python3 paket.py KAZANIM -> /tmp/paket/<KAZ>_<SET>.txt : soruların okunur dökümü"""
import sys,os,re,glob,json,collections
from ortak import *
istem={}
for f in glob.glob("/mnt/project-files/gemini_kuyruk/_relay/paket_21_*.txt"):
    for b in re.split(r"^### ",open(f,encoding="utf-8").read(),flags=re.M)[1:]:
        ad,_,g=b.partition("\n"); g="\n".join(l for l in g.split("\n") if not l.startswith(("Soru:","Text rule")))
        istem[ad.strip()[:-4]]=re.sub(r"Aspect ratio[^\n]*?no logos\.\s*","",g).strip()
benzer=set(re.findall(r"^(\S+)  \(",open("/mnt/project-files/havuz_guncelleme/gemini_7-8_cesitlendirilecek.txt").read(),flags=re.M))
def yazi(y):
    if not os.path.exists(y): return "(dosya yok)"
    t=open(y,encoding="utf-8",errors="replace").read()
    return "taban="+",".join(sorted({os.path.basename(h) for h in re.findall(r'href="([^"#]+)"',t) if not h.startswith("data:")}))+" yazılar=["+" · ".join(x.strip() for x in re.findall(r">([^<>]+)</t(?:ext|span)>",t) if x.strip())[:700]+"]"
for kaz in sys.argv[1:]:
    S=setler(kaz);tab=collections.Counter()
    for ad,y in S:
        for n,s in sorular(oku(y)):
            if s.get("gorsel") and not s.get("gorsel_bekleyen"): 
                m=re.search(r"taban=(\S+)",yazi(re.sub(r"\.png$",".svg",os.path.join(os.path.dirname(y),s["gorsel"])))); s_=s.get("baz_gorsel") or (m and m[1]); tab[s_]+=1
    for ad,y in S:
        o=[f"## {kaz} {ad}  ({os.path.relpath(y,KOK)})"]
        for n,s in sorular(oku(y)):
            o.append(f"\n[{n}] {s.get('kalip') or ''} | {s.get('mantik') or s.get('tip') or ''} | {s.get('zorluk','')}"); o.append("KÖK: "+s["kok"].replace("\n"," "))
            for h,x in zip("ABCD",s.get("secenekler") or []): o.append(f" {h}{'*' if h==s['cevap'] else ''} {x}"+("" if h==s["cevap"] else "   <"+str((s.get("celdiriciler") or {}).get(h))+">"))
            if s.get("secenekler"): o.append(f"ÇÖZ: ilke={s.get('ilke')} | veri={s.get('veri')} | sonuc={s.get('sonuc')}")
            for p in s.get("parts") or []: o.append(f" - {p.get('label')} ({p.get('puan')}p) {p['kok']}\n    beklenen: {p.get('beklenen')}\n    kismi: {(p.get('puanlama') or {}).get('kismi')}")
            if s.get("tablo"): o.append("TABLO: "+json.dumps(s["tablo"],ensure_ascii=False)[:600])
            b=s.get("gorsel_bekleyen")
            if b: o.append(f"GÖRSEL (Gemini'de üretiliyor, kod {b}{', BENZER: farklı sahne ister' if b in benzer else ''}): "+istem.get(b,"(istem yok)").replace("\n"," "))
            elif s.get("gorsel_cizilecek"): o.append("GÖRSEL ÇİZİLECEK: "+str(s["gorsel_cizilecek"]))
            elif s.get("gorsel"):
                v=re.sub(r"\.png$",".svg",os.path.join(os.path.dirname(y),s["gorsel"]));z=yazi(v);m=re.search(r"taban=(\S+)",z);k=tab[s.get("baz_gorsel") or (m and m[1])]
                o.append(f"GÖRSEL (hazır{f', aynı taban {k} soruda' if k>1 and (s.get('baz_gorsel') or m and m[1]) else ''}): {s['gorsel']} {z} {(s.get('cizim') or {}).get('tarif','')}")
        open(f"/tmp/paket/{kaz}_{ad}.txt","w").write("\n".join(o)); print(f"/tmp/paket/{kaz}_{ad}.txt",len(sorular(oku(y))),sum(map(len,o)))
