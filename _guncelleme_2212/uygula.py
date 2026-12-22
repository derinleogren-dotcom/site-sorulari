"""python3 uygula.py YAMA.json [...]  — yamayı denetler, hata yoksa sorular.json'a işler. --dene: yalnız denetler.
Yama biçimi BRIEF.md'de. Aynı yama ikinci kez uygulanırsa sürüm artmaz."""
import sys,os,re,shutil,json,collections,hashlib
from ortak import *
from ciz import ciz
ALAN={"no","karar","neden","kurgu","baglam_alani","zorluk","kalip","kok","secenekler","cevap","celdiriciler","ilke","veri","sonuc","parts","beceri","bilesen","kaynak_bilgi","gorsel_islev","ciz","istem","etiketler","gorselsiz","sira_sabit","ayni_istem"}
GK=re.compile(r"(bir kısmını|yalnız bir kısm|kısmen doğru|eksik cevaplar|çözüm yolu doğru|beklenen öğelerin)",re.I)
EMIR=re.compile(r"[ıiuü]n[ıiuü]z\b")
def harfsiz(s): return re.sub(r"\s*(?:Doğru\s+)?[Cc]evap:?\s+[A-D]\.?\s*$","",(s or "").strip())
def sabit(s): 
    o=s["secenekler"]; return bool(s.get("sira_sabit")) or all(re.fullmatch(r"[\W\dIVXDY,.\-–a-e veile Yalnız]+",x) for x in o) or all(re.match(r"^\W*[\d.,]+",x) for x in o)
def yamala(f,dene):
    Y=json.load(open(f,encoding="utf-8"));kaz,ad=Y["kazanim"],Y["set"];yol=dict(setler(kaz))[ad];asil=f"/tmp/asil/{os.path.basename(f)}";ek=bool(Y.get("ek_yama"));d=oku(asil if os.path.exists(asil) else yol);Q=dict(sorular(d));H=[];U=[];ders="sosyal" if kaz.startswith("SB") else "inkilap";svg={};istem=[]
    iz=hashlib.md5(json.dumps(Y,sort_keys=True).encode()).hexdigest()[:8];gorulen=set()
    for e in Y["sorular"]:
        n=str(e["no"]);k=e.get("karar");b=f"{kaz} {ad} [{n}]"
        if n not in Q: H.append(b+" böyle soru yok");continue
        gorulen.add(n);s=Q[n];x=set(e)-ALAN
        if x:H.append(f"{b} bilinmeyen alan {x}")
        if k not in("birak","onar","yenile"):H.append(b+" karar?");continue
        if k=="birak":
            if set(e)-{"no","karar","kurgu","neden"}:H.append(b+" birak kararında alan değişmez")
            if e.get("kurgu"):s["kurgu"]=e["kurgu"]
            s["duzeltme"]="birak";continue
        if k=="yenile" and not(e.get("kok") and e.get("kurgu") and e.get("baglam_alani")):H.append(b+" yenile: kok, kurgu, baglam_alani gerekli")
        for a in("zorluk","kalip","kok","ilke","veri","sonuc","kurgu","baglam_alani","beceri","gorsel_islev","sira_sabit"):
            if a in e:s[a]=e[a]
        if "bilesen" in e:s["surec_bileseni"]=e["bilesen"]
        if "kaynak_bilgi" in e:s["kaynak_bilgi"]=e["kaynak_bilgi"]
        if s.get("secenekler"):
            if "secenekler" in e and not("cevap" in e and "celdiriciler" in e):H.append(b+" şık değişince cevap ve celdiriciler birlikte gelir")
            for a in("secenekler","cevap"):
                if a in e:s[a]=e[a]
            if "celdiriciler" in e:s["celdiriciler"]={**({} if "secenekler" in e else {h:v for h,v in s["celdiriciler"].items() if h!=s["cevap"]}),**e["celdiriciler"]}
            o,c=s["secenekler"],s["cevap"];cl=s["celdiriciler"]
            if len(o)!=4 or len({x.strip().lower() for x in o})!=4:H.append(b+" 4 farklı şık olmalı")
            if c not in list("ABCD"):H.append(b+" cevap?");continue
            if set(cl)!=set("ABCD")-{c}:H.append(f"{b} çeldirici harfleri {sorted(cl)} cevap {c}")
            g=list(cl.values())
            if any(len(str(v).split())<4 for v in g) or len(set(g))<len(g):H.append(b+" çeldirici gerekçesi kısa ya da aynı")
            u=[len(x) for x in o];i="ABCD".index(c);m=max(u[:i]+u[i+1:])
            if u[i]>1.25*m and u[i]-m>=6:H.append(f"{b} doğru şık uzun ({u[i]}/{m})")
            if any(re.search(r"\bhaklıdır\b|^hiçbiri|^hepsi",x.lower()) for x in o):H.append(b+" zayıf şık (haklıdır/hiçbiri/hepsi)")
            if k=="yenile" and "<b>" not in s["kok"]:H.append(b+" kökte <b> soru cümlesi yok")
            if s["kok"].count("?")>1 and k=="yenile":U.append(b+" kökte birden çok soru işareti")
            if len(" ".join(str(s.get(a) or "") for a in("ilke","veri","sonuc")).split())<18:H.append(b+" çözüm kısa")
        else:
            if "parts" in e:
                P={str(p["label"]).strip(")"):p for p in s["parts"]}
                if k=="yenile":s["parts"]=[]
                for j,p in enumerate(e["parts"]):
                    l=str(p.get("label","abcdef"[j])).strip(")");t=P.get(l,{}) if k=="onar" else {}
                    if k=="onar" and not t:H.append(f"{b} {l} alt sorusu yok");continue
                    pu=t.setdefault("puanlama",{});no=t.get("oy_no") or f"{n}.{j+1}."
                    t.update({a:p[a] for a in("kok","puan","beklenen") if a in p});t.setdefault("label",l)
                    if "bilesen" in p:t["surec_bileseni"]=p["bilesen"]
                    t["oy_no"]=no;pu["tam"]=f"{no} TAM PUAN ({t['puan']} PUAN)";pu["tam_cevap"]=t["beklenen"]
                    if "kismi" in p:pu["kismi"]=re.sub(r"^(\d*\.?\d+\.?\s*)?KISMİ PUAN[^:]*:\s*","",p["kismi"]) if not p["kismi"].lower().startswith("kısmi puan yok") else "Kısmi puan yoktur."
                    pu["sifir"]="Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır."
                    if pu["kismi" ] if "kismi" in pu else False:
                        if not pu["kismi"].startswith(no) and pu["kismi"]!="Kısmi puan yoktur.":pu["kismi"]=f"{no} KISMİ PUAN: "+pu["kismi"]
                    else:H.append(f"{b} {l} kismi yok")
                    if k=="yenile":s["parts"].append(t)
            for p in s["parts"]:
                if not EMIR.search(p["kok"].lower()):H.append(f"{b} {p['label']} emir kipi yok")
                if GK.search(str((p.get("puanlama")or{}).get("kismi",""))):H.append(f"{b} {p['label']} kısmi puan genel kalıp: bu soruya özgü yaz")
            tp=sum(p["puan"] for p in s["parts"])
            if s.get("puan") and tp!=s["puan"]:H.append(f"{b} alt puan toplamı {tp}, soru {s['puan']}")
            if not s.get("sonuc") or k=="yenile" or "parts" in e:s["sonuc"]=" ".join(f"{p['label'].strip(')')}) {p['beklenen']}" for p in s["parts"])
            if "beklenen" in s:s["beklenen"]=s["sonuc"]
        if "ciz" in e:
            try:svg[n]=(s,ciz(e["ciz"],ders))
            except Exception as h:H.append(f"{b} çizim: {h!r}")
            s["cizim"]={"tur":e["ciz"].get("tur"),"veri":e["ciz"],"cizen":"kod","sizdirma":"yok"}
        if "istem" in e:
            eski=s.get("gorsel_bekleyen");kod=f"{kaz}_{ad}_{int(n):02d}" if n.isdigit() else f"{kaz}_{ad}_{n}";kod+="_v2"
            if len(e["istem"].split())<35:H.append(b+" istem çok kısa")
            istem.append({"kod":kod,"eski":eski if eski!=kod else None,"yol":os.path.relpath(yol,KOK),"no":n,"istem":e["istem"],"etiketler":e.get("etiketler",[])})
            if not dene:s["gorsel_bekleyen"]=kod;s["gorsel_etiketleri"]=e.get("etiketler",[]);s.pop("gorsel_cizilecek",None)
        elif ("ciz" in e or e.get("gorselsiz")) and s.get("gorsel_bekleyen"):istem.append({"kod":None,"eski":s["gorsel_bekleyen"],"yol":os.path.relpath(yol,KOK),"no":n})
        if e.get("gorselsiz"):
            for a in("gorsel","gorsel_bekleyen","gorsel_cizilecek","cizim","baz_gorsel"):s.pop(a,None)
        s["duzeltme"]=k;s["duzeltme_nedeni"]=e.get("neden","")
        if s.get("yama")!=iz:s["surum"]=int(s.get("surum") or 1)+1;s["yama"]=iz
        s["_d"]=1
    eksik=[n for n in Q if n not in gorulen]
    if eksik and not ek:H.append(f"{kaz} {ad} karar verilmeyen: {eksik}")
    T=[s for s in Q.values() if s.get("secenekler")]
    ks=collections.Counter(s.get("kurgu") for s in T if s.get("kurgu"));sin=max(3,int(.2*len(T)+.5))
    for a,v in ks.items():
        if v>sin:H.append(f"{kaz} {ad} kurgu {a} {v} kez (en çok {sin})")
    if T and sum(ks.values())<len(T):H.append(f"{kaz} {ad} kurgu kodu olmayan test sorusu: {[s['no'] for s in T if not s.get('kurgu')]}")
    uz=[]
    for s in T:
        u=[len(x) for x in s["secenekler"]];i="ABCD".index(s["cevap"]);m=max(u[:i]+u[i+1:])
        if u[i]>1.1*m and u[i]-m>=6:uz.append(s["no"])
    if len(uz)>max(2,.2*len(T)):H.append(f"{kaz} {ad} doğru şık {len(uz)} soruda belirgin en uzun {uz}: en çok {int(max(2,.2*len(T)))}; doğru şıkkı kısalt ya da çeldiricileri aynı ayrıntıda yaz")
    if T:
        go=sum(bool(s.get("gorsel") or s.get("gorsel_bekleyen") or str(s["no"]) in svg) for s in T)/len(T)
        if go<.6:H.append(f"{kaz} {ad} görselli oran %{go*100:.0f}")
        if not H:
            # sonuç cümlesi ve cevap harfi dengesi
            for _ in range(200):
                c=[s["cevap"] for s in T];say=collections.Counter(c);uc=[i for i in range(len(c)-2) if c[i]==c[i+1]==c[i+2]];fz=max("ABCD",key=lambda h:say[h]);az=min("ABCD",key=lambda h:say[h])
                if say[fz]-say[az]<=2 and not uc:break
                aday=[i for i in (uc and [uc[0]+1] or range(len(c))) if not sabit(T[i]) and (uc or c[i]==fz)] or [i for i in range(len(c)) if not sabit(T[i]) and c[i]==fz]
                if not aday:break
                s=T[aday[_%len(aday)]];h=min((x for x in "ABCD" if x!=s["cevap"]),key=lambda x:(say[x],x));a,b_="ABCD".index(s["cevap"]),"ABCD".index(h)
                if re.search(r"\b[A-D] (?:şıkkı|seçeneği|şık)|\b[A-D],? [A-D] ",f"{s.get('ilke')} {s.get('veri')} {s.get('sonuc')}"):s["sira_sabit"]=True;continue
                o=s["secenekler"];o[a],o[b_]=o[b_],o[a];cl=s["celdiriciler"];cl[s["cevap"]]=cl.pop(h);s["cevap"]=h;s["celdiriciler"]=dict(sorted(cl.items()))
            for s in T:
                m=re.sub(r"^[A-D]\.\s*$","",harfsiz(s.get("sonuc")));o=s["secenekler"]["ABCD".index(s["cevap"])]
                s["sonuc"]=(m or o.rstrip(".")+".").rstrip()+f" Cevap {s['cevap']}."
    if H or dene:return H,U,istem,Y
    for n,(s,g) in svg.items():
        nm=f"gorseller/{ad}_{n.zfill(2)}_g2.svg";os.makedirs(os.path.dirname(yol)+"/gorseller",exist_ok=True);open(os.path.join(os.path.dirname(yol),nm),"w").write(g);s["gorsel"]=nm;s.pop("gorsel_bekleyen",None);s.pop("gorsel_cizilecek",None)
    for s in Q.values():s.pop("_d",None)
    os.makedirs("/tmp/asil",exist_ok=True)
    if not os.path.exists(asil):shutil.copy(yol,asil)
    json.dump(d,open(yol,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    if istem:json.dump(istem,open(f"{KOK}/_guncelleme_2212/istem/{os.path.basename(f)[:-5]}.json","w"),ensure_ascii=False,indent=1)
    return H,U,istem,Y
if __name__=="__main__":
    os.makedirs(f"{KOK}/_guncelleme_2212/istem",exist_ok=True);dene="--dene" in sys.argv;kod=0
    for f in [a for a in sys.argv[1:] if not a.startswith("--")]:
        try:H,U,I,Y=yamala(f,dene)
        except Exception as e:
            import traceback;print(f,"OKUNAMADI",repr(e)[:300]);kod=1;continue
        c=collections.Counter(e.get("karar") for e in Y["sorular"]);print(os.path.basename(f),"HATA" if H else ("denetim geçti" if dene else "UYGULANDI"),dict(c),f"istem {sum(bool(i['kod']) for i in I)}")
        for x in H:print("  !",x);kod=1
        for x in U:print("  ~",x)
    sys.exit(kod)
