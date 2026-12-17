import json
def yol(s,k,v): return f"/mnt/project-files/gorseller/matematik_ilk/{s}/{k}/{k}_V{v:02d}.png"
def K(*vals, on=None, ok=False):
    r={"degerler":[{"cevap":str(v[1:])} if isinstance(v,str) and v.startswith("?") else str(v) for v in vals],"ok":ok}
    if on: r["on"]=on
    return r
def kut(*satirlar, **kw): return dict({"tip":"kutular","satirlar":list(satirlar)}, **kw)
def oyun(ad,adim,ikili=False,grup=False):
    t="Grupça" if grup else ("İkili" if ikili else "Sınıfça")
    return {"tip":"adimlar","ikon":"grup","yonerge":f"{t} oynayalım: <u>{ad}</u>","adimlar":adim}
def isr(*sec,dogru=0): return {"tip":"isaretle","secenekler":[dict({"metin":s},**({"dogru":True} if i==dogru else {})) for i,s in enumerate(sec)]}
def tablo(bas,satirlar,yuk=10,**kw): return dict({"tip":"tablo","baslik":bas,"satirlar":[[{"cevap":c[1:]} if isinstance(c,str) and c.startswith("?") else c for c in r] for r in satirlar],"satir_yuk":yuk},**kw)
KUTUSUZ={(f"M.4.1.{a}",b) for a,b in [('2.3',9),('3.2',10),('4.2',7),('4.3',1),('4.3',9),('4.4',7),('4.4',9),('4.5',1),('5.1',8),('5.1',9),('5.2',9),('5.3',6),('5.3',7),('5.4',1),('5.5',1),('5.5',5),('5.7',2),('5.7',3),('5.7',8),('5.8',3),('4.6',2),('4.6',8),('4.6',9),('4.4',2),('5.1',1),('5.1',3),('5.1',10),('5.2',1),('5.2',3),('5.2',8),('3.1',1),('3.1',2),('2.1',1),('2.1',4),('5.3',2),('5.5',4),('5.6',3),('5.8',8),('6.1',2),('6.1',3),('6.1',4),('6.1',7),('6.1',9),('6.1',10),('6.2',2),('6.2',4),('6.3',1),('6.3',2),('6.3',3),('6.3',5),('6.3',7),('6.3',9),('6.3',10)]}
TASI={"M.4.1.1.5":1}
class Yazici:
    def __init__(s,sinif,ders="matematik"):
        s.sinif=sinif; s.ders=ders; s.out=f"/mnt/project-files/ilkokul_etkinlik/{ders}/{sinif}/"
    def g(s,k,v,yon,ikon="yaz",cevap=None,**kw):
        if (k,v) in KUTUSUZ and "alt" in kw:  # görselin kendi boş kutuları var: ek kutu satırı koyma, cevabı öğretmene yaz
            cv=[c["cevap"] for a in kw.pop("alt") if a.get("tip")=="kutular" for r in a["satirlar"] for c in r["degerler"] if isinstance(c,dict)]
            if not cevap: cevap=", ".join(cv)
        d={"tip":"gorsel","ikon":ikon,"yonerge":yon,"gorsel":yol(s.sinif,k,v)}; d.update(kw)
        if cevap: d["cevap"]=cevap
        return d
    def E(s,k,no,kaz,bas,s1,s2,oz,amac,mat,uyg,destek,zengin,olcme,bicim="bireysel",sure="2 ders saati"):
        n=TASI.get(k,0)  # sayfa dengesi: -n = 1. sayfanın son n görevi 2. sayfaya; +n = 2. sayfanın ilk n görevi 1. sayfaya
        if n<0: s1,s2=s1[:n],s1[n:]+s2
        elif n>0: s1,s2=s1+s2[:n],s2[n:]
        d={"ders_kod":s.ders,"sinif":s.sinif,"kod":k,"no":no,"bicim":bicim,"sure":sure,"kazanim":kaz,"baslik":bas,
           "sayfalar":[x for x in (s1,s2) if x],"oz_degerlendirme":oz,
           "ogretmen":{"amac":amac,"materyal":mat,"uygulama":uyg,"farklilastirma":{"destek":destek,"zengin":zengin},"olcme":olcme}}
        json.dump(d,open(s.out+k+"_E1.json","w"),ensure_ascii=False,indent=1)
