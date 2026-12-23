KOD="F.8.3.1.2"; AD="Sıvı basıncını etkileyen değişkenleri tahmin eder ve tahminlerini test eder."
from ciz import *
# ---- ortak çizim yardımcıları (kartlar, zaman çizelgesi, dallanmış ağaç, akış, grafikler)
import textwrap as _tw, re as _re, matplotlib.ticker as _mt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon
def _s(t,n): return "\n".join("\n".join(_tw.wrap(p,n)) for p in t.split("\n"))
def vir(c):
    fn,gen=c
    def f(ax):
        fn(ax)
        if ax.axison: ax.yaxis.set_major_formatter(_mt.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
        for t in ax.texts:
            if _re.fullmatch(r"-?\d+\.\d+",t.get_text()): t.set_text(t.get_text().replace(".",","))
    return (f,gen)
def kartlar(liste,sutun=2,gen=None,n=30,renk=("#e3f2fd","#1565c0"),fs=9,baslik=""):
    """liste: (başlık, metin); kutular ızgara."""
    sat=(len(liste)+sutun-1)//sutun
    sar=[_s(m,n) for _,m in liste]; hmax=max(s.count("\n")+1 for s in sar)
    H=.55+hmax*.36
    def f(ax):
        for i,((b,_),m) in enumerate(zip(liste,sar)):
            r,c=divmod(i,sutun); x=c*(n*.13+.4); y=-r*(H+.35)
            w=n*.13
            ax.add_patch(FancyBboxPatch((x,y-H),w,H,boxstyle="round,pad=0.02,rounding_size=0.12",fc="white",ec=renk[1],lw=1.4))
            ax.add_patch(Rectangle((x,y-.42),w,.42,fc=renk[0],ec=renk[1],lw=1.2))
            ax.text(x+w/2,y-.21,b,ha="center",va="center",fontsize=fs+.5,weight="bold",color="#222")
            ax.text(x+.12,y-.55,m,ha="left",va="top",fontsize=fs,color="#222",linespacing=1.35)
        W=sutun*(n*.13+.4)-.4
        if baslik: ax.text(W/2,.35,baslik,ha="center",va="center",fontsize=fs+1,weight="bold")
        ax.set_xlim(-.1,W+.1); ax.set_ylim(-sat*(H+.35)+.2,.7 if baslik else .1); ax.set_aspect("equal"); ax.axis("off")
    W=sutun*(n*.13+.4); Hh=sat*(H+.35)+(.6 if baslik else 0)
    s=min(6/W,1.0) if gen is None else None
    return (f,gen or (min(6,W*.62),max(1.4,Hh*.62)))
def zaman(olaylar,gen=(6,2.0),n=11,fs=8.5,renk="#6a1b9a"):
    """olaylar: (üst yazı, alt yazı); yatay çizelge."""
    def f(ax):
        k=len(olaylar); ax.annotate("",(k-.35,0),(-.65,0),arrowprops=dict(arrowstyle="-|>",lw=2,color="#555"))
        for i,(u,a) in enumerate(olaylar):
            ax.plot(i,0,"o",ms=9,mfc=renk,mec="white",zorder=3)
            ax.text(i,.22,u,ha="center",va="bottom",fontsize=fs+.5,weight="bold")
            ax.text(i,-.25,_s(a,n),ha="center",va="top",fontsize=fs,bbox=dict(boxstyle="round,pad=.3",fc="#f3e5f5",ec=renk,lw=.8))
        ax.set_xlim(-.7,k-.3); ax.set_ylim(-1.75,.65); ax.axis("off")
    return (f,gen)
def agac(I,II,III,gen=(6,3.2),fs=8.5,n=22):
    """Tanılayıcı dallanmış ağaç: I -> (D) II, (Y) III -> çıkışlar 1-4."""
    def f(ax):
        def kutu(x,y,t,c="#fff8e1",e="#f9a825"):
            ax.text(x,y,_s(t,n),ha="center",va="center",fontsize=fs,bbox=dict(boxstyle="round,pad=.35",fc=c,ec=e,lw=1.2))
        kutu(0,0,I); kutu(3.6,1.25,II); kutu(3.6,-1.25,III)
        for yy,et in ((1.25,"D"),(-1.25,"Y")):
            ax.annotate("",(2.25,yy),(1.4,0),arrowprops=dict(arrowstyle="-|>",lw=1.3,color="#555"))
            ax.text(1.65,yy*.45,et,fontsize=fs+1,weight="bold",color="#c62828" if et=="Y" else "#2e7d32")
        no=1
        for yy in (1.25,-1.25):
            for d,et in ((.55,"D"),(-.55,"Y")):
                ax.annotate("",(5.95,yy+d),(4.95,yy),arrowprops=dict(arrowstyle="-|>",lw=1.3,color="#555"))
                ax.text(5.3,yy+d*.8,et,fontsize=fs,weight="bold",color="#c62828" if et=="Y" else "#2e7d32")
                ax.text(6.05,yy+d,f"{no}. çıkış",va="center",fontsize=fs+.5,weight="bold"); no+=1
        ax.set_xlim(-1.6,7.5); ax.set_ylim(-2.1,2.1); ax.axis("off")
    return (f,gen)
def akis2(adim,gen=None,n=14,fs=8.5,renk="#e8f5e9",ec="#2e7d32",dikey=False):
    k=len(adim)
    def f(ax):
        for i,a in enumerate(adim):
            x,y=(0,-i*1.25) if dikey else (i*2.3,0)
            ax.text(x,y,_s(a,n),ha="center",va="center",fontsize=fs,bbox=dict(boxstyle="round,pad=.4",fc=renk if a!="?" else "#fff9c4",ec=ec,lw=1.2))
            if i<k-1:
                if dikey: ax.annotate("",(0,y-.8),(0,y-.45),arrowprops=dict(arrowstyle="-|>",lw=1.5))
                else: ax.annotate("",(x+1.5,0),(x+.82,0),arrowprops=dict(arrowstyle="-|>",lw=1.5))
        if dikey: ax.set_xlim(-1.4,1.4); ax.set_ylim(-(k-1)*1.25-.6,.6)
        else: ax.set_xlim(-1.1,(k-1)*2.3+1.1); ax.set_ylim(-.9,.9)
        ax.axis("off")
    return (f,gen or ((2.8,1.1*k) if dikey else (min(6,1.45*k),1.6)))
def cizgiG(x,ys,etik,xl,yl,ylim=None,stil=("-o","-s","-^","-d"),gen=(5.2,3),baslik="",xt=None,deger=(),deger_alt=False):
    def f(ax):
        for j,(y,e,s_) in enumerate(zip(ys,etik,stil)):
            ax.plot(x,y,s_,label=e,lw=1.8,ms=5)
            if j in deger:
                for a,b in zip(x,y): ax.annotate(f"{b:g}".replace(".",","),(a,b),textcoords="offset points",xytext=(0,-14 if deger_alt else 6),ha="center",fontsize=8.5)
        ax.set_xticks(xt if xt is not None else x); ax.set_xlabel(xl,fontsize=9.5); ax.set_ylabel(yl,fontsize=9.5); ax.grid(alpha=.35)
        if ylim: ax.set_ylim(*ylim)
        if len(ys)>1 or etik[0]: ax.legend(fontsize=8.5)
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=9)
    return vir((f,gen))
def cubukG(ad,de,yl,renk="#4a90d9",ylim=None,gen=(5,3),baslik="",xl="",deger=True,yatay=False):
    def f(ax):
        if yatay:
            ax.barh(ad,de,color=renk,ec="k"); ax.set_xlabel(yl,fontsize=9.5); ax.invert_yaxis()
            if deger:
                for i,v in enumerate(de): ax.text(v+max(de)*.02,i,f"{v:g}".replace(".",","),va="center",fontsize=9)
            if ylim: ax.set_xlim(*ylim)
        else:
            ax.bar(ad,de,color=renk,ec="k"); ax.set_ylabel(yl,fontsize=9.5)
            if deger:
                for i,v in enumerate(de): ax.text(i,v+max(de)*.02,f"{v:g}".replace(".",","),ha="center",fontsize=9)
            if ylim: ax.set_ylim(*ylim)
            if xl: ax.set_xlabel(xl,fontsize=9.5)
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=9)
    return vir((f,gen)) if not yatay else (f,gen)
def cift_cubukG(kat,seriler,etik,yl,renk=("#64b5f6","#ffb74d","#81c784"),ylim=None,gen=(5.4,3),baslik="",xl=""):
    import numpy as _np
    def f(ax):
        x=_np.arange(len(kat)); k=len(seriler); w=.8/k
        for j,(s_,e) in enumerate(zip(seriler,etik)):
            ax.bar(x-.4+w/2+j*w,s_,w,color=renk[j],ec="k",label=e)
            for i,v in enumerate(s_): ax.text(i-.4+w/2+j*w,v+max(map(max,seriler))*.02,f"{v:g}".replace(".",","),ha="center",fontsize=8)
        ax.set_xticks(x); ax.set_xticklabels(kat,fontsize=9); ax.set_ylabel(yl,fontsize=9.5); ax.legend(fontsize=8.5,ncol=k,loc="upper center",frameon=False)
        if xl: ax.set_xlabel(xl,fontsize=9.5)
        ax.set_ylim(*(ylim or (0,max(map(max,seriler))*1.3)))
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.spines[["top","right"]].set_visible(False)
    return vir((f,gen))
def tabloG(baslik,satir,gen=(5.6,2.2),fs=9.5,n=None,genis=None):
    """Tablo; n verilirse hücre yazıları n karakterde satır kaydırılır, satır yükseklikleri satır sayısına göre ayarlanır."""
    B=[_s(str(b),n or 18) for b in baslik]; R=[[_s(str(c),n) if n else str(c) for c in r] for r in satir]
    def f(ax):
        ax.axis("off"); t=ax.table(cellText=R,colLabels=B,loc="center",cellLoc="center")
        t.auto_set_font_size(False); t.set_fontsize(fs)
        if genis:
            for (i,j),c in t.get_celld().items(): c.set_width(genis[j])
        else: t.auto_set_column_width(list(range(len(B))))
        sat=[max(x.count("\n")+1 for x in B)]+[max(x.count("\n")+1 for x in r) for r in R]
        top=sum(sat)+.6*len(sat)
        for (i,j),c in t.get_celld().items():
            c.set_height(.96*(sat[i]+.6)/top)
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
    return (f,gen)
# ---- sıvı basıncı çizim yardımcıları (ölçekli kaplar, delikli kap, U borulu manometre)
import numpy as _np
SR={"su":"#9ecae1","tuzlu su":"#6baed6","zeytinyağı":"#f2d16b","sıvı yağ":"#f2d16b","alkol":"#d9f0f7","bal":"#e3a93b","gliserin":"#c6e2d3","K":"#9ecae1","L":"#f4a582","M":"#b2df8a","cıva":"#b0b0b0","kolonya":"#e8f4fa"}
SEK={"dik":(2,2),"genis":(3.4,3.4),"dar":(1.1,1.1),"konik":(3,1.2),"ters":(1.2,3)}
def _kap(ax,x0,p,H,cetvel,fs):
    wb,wt=SEK[p.get("sekil","dik")]; Hk=p.get("Hk",H); h=p["h"]; c=SR.get(p.get("sivi","su"),p.get("sivi","#9ecae1"))
    W=max(wb,wt); cx=x0+W/2
    def gen(y): return wb+(wt-wb)*y/Hk
    hw=gen(h)/2
    ax.add_patch(Polygon([(cx-wb/2,0),(cx+wb/2,0),(cx+hw,h),(cx-hw,h)],fc=c,ec="none",zorder=1))
    ax.plot([cx-wt/2,cx-wb/2,cx+wb/2,cx+wt/2],[Hk,0,0,Hk],c="#333",lw=2,zorder=3)
    for (fx,y,et) in p.get("noktalar",[]):
        w=gen(y); x=cx-w/2+fx*w
        ax.plot(x,y,"o",ms=5,c="#c62828",zorder=4); ax.text(x+.12,y+.08,et,fontsize=fs,weight="bold",zorder=5,color="#b71c1c")
    if cetvel:
        rx=x0-.45; ax.plot([rx,rx],[0,Hk],c="#555",lw=1)
        for t in range(0,int(Hk)+1):
            ax.plot([rx-.12,rx],[t,t],c="#555",lw=.8)
            if t%p.get("adim",2)==0: ax.text(rx-.16,t,str(t*p.get("birim",1)),fontsize=fs,ha="right",va="center",color="#444")
    if p.get("et"): ax.text(cx,-.35,p["et"],ha="center",va="top",fontsize=fs+2,weight="bold")
    if p.get("alt"): ax.text(cx,-1.0 if p.get("et") else -.35,p["alt"],ha="center",va="top",fontsize=fs)
    return W
def kaplar(P,H=6,cetvel=True,gen=None,fs=9,not_="",ara=1.4):
    def f(ax):
        x=.9 if cetvel else 0
        for i,p in enumerate(P):
            cv=bool(cetvel) and (cetvel!="ilk" or i==0)
            W=_kap(ax,x,p,H,cv,fs); x+=W+ara+(.6 if cetvel is True else 0)
        alt=-1.6 if any(p.get("alt") and p.get("et") for p in P) else (-1.0 if any(p.get("alt") or p.get("et") for p in P) else -.3)
        if not_: ax.text(x/2,alt-.35,not_,ha="center",va="top",fontsize=fs,color="#555"); alt-=.6
        ax.set_xlim(-.3,x-ara+.2); ax.set_ylim(alt-.2,H+.4); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(6,1.1*len(P)+1.6),3.0))
def delikli(P,H=6,S=2.5,gen=None,fs=9,dus=1.6):
    """P: her biri dict(h=sıvı yüksekliği, delikler=[(y,et)], sivi, et); fışkırmalar, delikten 'dus' kadar alçalana dek çizilir."""
    def f(ax):
        x=0
        for p in P:
            w=1.6; c=SR.get(p.get("sivi","su"),"#9ecae1")
            ax.add_patch(Rectangle((x,S),w,p["h"],fc=c,ec="none"))
            ax.plot([x,x,x+w,x+w],[S+H,S,S,S+H],c="#333",lw=2)
            ax.add_patch(Rectangle((x+.2,0),w-.4,S,fc="#d7ccc8",ec="#6d4c41"))
            for (y,et) in p.get("delikler",[]):
                d=p["h"]-y
                if d>0:
                    R=.9*_np.sqrt(d*dus); t=_np.linspace(0,1,40)
                    ax.plot(x+w+R*t,S+y-dus*t**2,c="#2171b5",lw=1.8)
                ax.plot(x+w,S+y,"o",ms=4,c="k"); ax.text(x+w-.1,S+y+.12,et,fontsize=fs+1,weight="bold",ha="right")
            if p.get("et"): ax.text(x+w/2,-.3,p["et"],ha="center",va="top",fontsize=fs+2,weight="bold")
            x+=w+p.get("bosluk",3.4)
        ax.plot([-.3,x-.6],[0,0],c="#6d4c41",lw=2)
        ax.set_xlim(-.4,x-.6); ax.set_ylim(-1.0,S+H+.4); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(6,1.9*len(P)+.6),3.0))
def manometreler(P,H=6,gen=None,fs=9,olcek=True):
    """P: dict(d=sondanın derinliği, h=sıvı yüksekliği, sivi, k=fark katsayısı, et, yon='asagi|yukari|yan')"""
    def f(ax):
        x=0
        for p in P:
            c=SR.get(p.get("sivi","su"),"#9ecae1"); h=p.get("h",5); d=p["d"]; w=2.2
            ax.add_patch(Rectangle((x,0),w,h,fc=c,ec="none")); ax.plot([x,x,x+w,x+w],[H,0,0,H],c="#333",lw=2)
            py=h-d; px=x+w*.45
            ax.add_patch(Polygon([(px-.28,py-.18),(px+.28,py-.18),(px,py+.2)],fc="#fff",ec="#333",lw=1.2,zorder=3))
            ax.plot([px,px,x+w+.6,x+w+.6],[py+.2,H+.5,H+.5,3.4],c="#555",lw=1.4)
            mx=x+w+.6; m2=mx+.9; D=p.get("k",.5)*d
            ax.plot([mx-.12,mx-.12,m2+.12,m2+.12],[3.4,.6,.6,3.4],c="#333",lw=1.2); ax.plot([mx+.12,mx+.12,m2-.12,m2-.12],[3.4,.84,.84,3.4],c="#333",lw=1.2)
            ax.add_patch(Rectangle((mx-.12,.6),m2-mx+.24,.24,fc="#ef5350",ec="none"))
            ax.add_patch(Rectangle((mx-.12,.84),.24,2-D/2-.84,fc="#ef5350",ec="none"))
            ax.add_patch(Rectangle((m2-.12,.84),.24,2+D/2-.84,fc="#ef5350",ec="none"))
            if olcek:
                for t in range(0,9):
                    yy=.8+t*.35; ax.plot([m2+.2,m2+.38],[yy,yy],c="#555",lw=.7)
            if p.get("et"): ax.text(x+w/2+.6,-.3,p["et"],ha="center",va="top",fontsize=fs+2,weight="bold")
            if p.get("alt"): ax.text(x+w/2+.6,-1.0,p["alt"],ha="center",va="top",fontsize=fs)
            x+=w+2.6
        ax.set_xlim(-.3,x-.6); ax.set_ylim(-1.6 if any(p.get("alt") for p in P) else -.9,H+.8); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(6,2.0*len(P)+.4),2.8))
def bilesik(kollar,h=4,H=6,noktalar=(),gen=(5,3),fs=9,sivi="su",cetvel=True):
    """Bileşik kap: kollar=[(genişlik, et)], alttan kanalla bağlı; noktalar=[(kol_no, y, et)]"""
    def f(ax):
        c=SR.get(sivi,sivi); x=.9; xs=[]
        for w,et in kollar: xs.append((x,w)); x+=w+1.0
        L=xs[-1][0]+xs[-1][1]
        ax.add_patch(Rectangle((xs[0][0],-.8),L-xs[0][0],.8,fc=c,ec="none"))
        ax.plot([xs[0][0],L],[-.8,-.8],c="#333",lw=2)
        for i,(x0,w) in enumerate(xs):
            ax.add_patch(Rectangle((x0,0),w,h,fc=c,ec="none")); ax.add_patch(Rectangle((x0,-.01),w,.02,fc=c,ec="none"))
            ax.plot([x0,x0],[H,0 if i else -.8],c="#333",lw=2); ax.plot([x0+w,x0+w],[H,0 if i<len(xs)-1 else -.8],c="#333",lw=2)
            if i<len(xs)-1: ax.plot([x0+w,xs[i+1][0]],[0,0],c="#333",lw=2)
            ax.text(x0+w/2,H+.15,kollar[i][1],ha="center",va="bottom",fontsize=fs+2,weight="bold")
        for k,y,et in noktalar:
            x0,w=xs[k]; ax.plot(x0+w/2,y,"o",ms=5,c="#c62828",zorder=4); ax.text(x0+w/2+.12,y+.08,et,fontsize=fs,weight="bold",color="#b71c1c")
        if cetvel:
            rx=.45; ax.plot([rx,rx],[-.8,H],c="#555",lw=1)
            for t in range(0,int(H)+1):
                ax.plot([rx-.12,rx],[t,t],c="#555",lw=.8)
                if t%2==0: ax.text(rx-.16,t,str(t),fontsize=fs,ha="right",va="center",color="#444")
        ax.set_xlim(-.3,L+.3); ax.set_ylim(-1.1,H+.8); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
CIZ={}; GEM={}; T=[]; O=[]
def q(tip,kalip,z,k,s,cel,coz,g=None,**e):
    d=dict(tip=tip,kalip=kalip,z=z,k=k,s=s,cel=cel,coz=coz); d.update(e)
    if g: d["g"]=g
    T.append(d)
def o(tip,z,k,p,g=None):
    d=dict(tip=tip,z=z,k=k,p=p)
    if g: d["g"]=g
    O.append(d)
CM=dict(birim=5)

# ===================== TEST =====================
# 1
CIZ["P01"]=kaplar([dict(sekil="dik",h=4,et="1",alt="su",**CM),dict(sekil="dik",h=4,sivi="zeytinyağı",et="2",alt="zeytinyağı",**CM),
                   dict(sekil="genis",h=4,et="3",alt="su",**CM),dict(sekil="dik",h=2,et="4",alt="su",**CM)],gen=(6,2.9),ara=1.0,cetvel="ilk",not_="(cetvel: cm; bütün kaplar aynı zemindedir)")
q("deney_tasarimi","görselli","kolay",
"Fen kulübündeki Ayşe, kapların tabanına yapıştırdığı basınç sensörleriyle ölçüm yapacak. Laboratuvar masasında sıvı doldurulmuş dört kap hazır bekliyor.\n\n**Ayşe, sıvının cinsinin sıvı basıncına etkisini incelemek için hangi iki kabı karşılaştırmalıdır?**",
["1 ve 2","1 ve 3","1 ve 4","2 ve 3"],
[None,"1 ve 3'te sıvı da yükseklik de aynıdır; değişen yalnız kabın genişliğidir, sıvının cinsi değişmemiştir.",
 "1 ve 4'te sıvı aynıdır (su); değişen sıvı yüksekliğidir. Bu çift derinliğin etkisini gösterir.",
 "2 ve 3'te hem sıvının cinsi hem kabın genişliği değişmiştir; fark hangisinden kaynaklandı ayırt edilemez."],
"Sıvının cinsinin etkisi incelenirken sıvı yüksekliği aynı, sıvı türü farklı olmalıdır. Cetvele göre 1 ve 2'de sıvı yüksekliği 20 cm'dir ve kaplar özdeştir; 1'de su, 2'de zeytinyağı vardır. 1-4 çifti en güçlü çeldiricidir: iki kapta da su vardır, değişen yükseklik olduğu için bu çift derinliğin etkisini gösterir.","P01")
# 2
CIZ["P02"]=delikli([dict(h=5.6,delikler=[(1,"K"),(2.8,"L"),(4.5,"M")])],gen=(3.6,3.2))
q("deney_yorumlama","görselli","kolay",
"Taha, boş bir pet şişenin yan yüzüne aynı büyüklükte üç delik açıyor. Şişeyi bir taburenin üzerine koyup ağzına kadar suyla dolduruyor ve deliklerden fışkıran suları fotoğraflıyor.\n\n**Taha'nın fotoğrafındaki gözlem hangi sonucu destekler?**",
["Sıvının derinliği arttıkça sıvı basıncı artar.",
 "Sıvı basıncı yalnızca kabın tabanına etki eder.",
 "Sıvı basıncı kaptaki sıvının yüzeyine yaklaştıkça artar.",
 "Deliklerden çıkan suyun uzaklığı sıvı basıncına bağlı değildir."],
[None,"Su yan duvardaki deliklerden fışkırmaktadır; sıvı basıncı yan yüzeylere de etki eder.",
 "En uzağa fışkıran su en alttaki K deliğindendir; yüzeye yakın M deliğinde basınç en küçüktür.",
 "Delikler aynı büyüklükte olduğu hâlde sular farklı uzaklıklara gitmiştir; fark derinlikteki basınçtan kaynaklanır."],
"Fotoğrafta en alttaki K deliğinden çıkan su en uzağa, en üstteki M deliğinden çıkan su en yakına fışkırmıştır. K deliği su yüzeyinden en derinde, M ise en sığdadır; bu yüzden en büyük basınç K'de, en küçük basınç M'dedir. B seçeneği sıvı basıncının yalnız aşağı doğru olduğunu sanan yaygın bir yanılgıdır; sular yan duvardan fışkırdığı için bu görüş yanlıştır.","P02")
# 3
CIZ["P03"]=tabloG(["Deneme","Kabın şekli","Sondanın derinliği (cm)","Manometredeki seviye farkı (cm)"],
 [["1","geniş silindir","5","4"],["2","dar silindir","5","4"],["3","huni biçimli","5","4"],["4","dar silindir","10","8"]],gen=(5.8,2.3))
q("hipotez_sinama","tablolu","orta",
"Selim, \"Aynı sıvıda aynı derinlikteki basınç, kabın şekli değişince değişir.\" hipotezini sınamak için su doldurduğu farklı kaplara U borulu manometrenin sondasını daldırıyor ve sonuçları çizelgeye yazıyor.\n\n**Çizelgedeki sonuçlar Selim'in hipotezi hakkında ne gösterir?**",
["Hipotezi çürütür; 1, 2 ve 3. denemelerde kap şekli farklı olduğu hâlde seviye farkı aynıdır.",
 "Hipotezi destekler; 4. denemede seviye farkı diğerlerinden büyüktür.",
 "Hipotezi destekler; dar silindirde ölçülen değerler birbirinden farklıdır.",
 "Hipotez hakkında bilgi vermez; çünkü bütün denemelerde su kullanılmıştır."],
[None,"4. denemede kap şekli değil derinlik değişmiştir; büyük fark derinliğin etkisidir.",
 "Dar silindirdeki iki denemede derinlik farklıdır (5 ve 10 cm); fark şekilden kaynaklanmaz.",
 "Hipotez aynı sıvıda şeklin etkisini sorduğu için suyun sabit tutulması gereklidir; bu bir eksiklik değildir."],
"Kap şeklinin etkisini görmek için derinliği aynı, şekli farklı denemelere bakılır. 1, 2 ve 3. denemelerde derinlik 5 cm'dir ve geniş silindir, dar silindir ile huni biçimli kapta seviye farkı aynı (4 cm) çıkmıştır; bu hipotezi çürütür. 4. denemeyi hipotezin kanıtı sanan öğrenci, derinliğin 10 cm'ye çıktığını gözden kaçırmıştır.","P03")
# 4
GEM["P04"]=("""Side-view cross-section of a concrete dam holding back a deep lake, textbook diagram style. The lake water is on the left side, filling up to near the top of the dam. The dam wall is drawn as a clear trapezoid cut-away: very narrow at the top (a narrow road on top with a small car for scale) and becoming much wider at the bottom (the base is about five times wider than the top). On the right (dry) side, a small river flows out from a pipe at the base and a few houses stand in the valley. Three small fish at different depths in the lake: one near the surface, one in the middle, one near the bottom. No text, no numbers, no arrows.""",[])
q("neden_sonuc","görselli","kolay",
"Bir mühendislik fakültesi gezisinde rehber, öğrencilere bir barajın kesit çizimini gösteriyor ve baraj duvarının biçimini soruyor.\n\n**Kesit çizimindeki baraj duvarının alt kısmının üst kısmından çok daha kalın yapılmasının nedeni nedir?**",
["Suyun duvara uyguladığı basınç derinlik arttıkça artar.",
 "Göldeki su miktarı en çok yüzeye yakın kısımda bulunur.",
 "Sıvı basıncı yalnızca göl tabanına etki eder, duvara etki etmez.",
 "Duvarın üst kısmı güneşe daha çok maruz kalır."],
[None,"Su miktarı basıncı belirlemez; basıncı belirleyen derinliktir.",
 "Sıvı basıncı her yöne etki eder; baraj duvarına da etki ettiği için duvarın kalınlığı önemlidir.",
 "Güneş ışığı ile duvar kalınlığı arasında bu tasarımı açıklayan bir ilişki yoktur."],
"Kesit çiziminde duvar üstte dar, tabanda çok geniştir. Göldeki suyun duvara uyguladığı basınç derinlikle artar; en büyük basınç duvarın dibine etki eder. Duvar bu yüzden alt kısımda daha dayanıklı, yani daha kalın yapılır. B seçeneği basıncı su miktarına bağlayan yaygın bir yanılgıdır.","P04")
# 5
CIZ["P05"]=manometreler([dict(d=1,et="1",k=.6),dict(d=2.5,et="2",k=.6),dict(d=4,et="3",k=.6)],gen=(6,2.9))
q("varsayim","görselli","zor",
"Fen öğretmeni Nur Hanım, aynı kaptaki suya U borulu manometrenin sondasını üç farklı derinliğe indirip manometrelerdeki seviye farklarını tahtaya çiziyor. Sondaların zarlı ağızları üç düzenekte de aşağıya bakmaktadır.\n\n**2. düzenekteki sonda aynı derinlikte kalıp ağzı yukarıya bakacak biçimde çevrilseydi manometredeki seviye farkı nasıl olurdu?**",
["2. düzenekteki önceki değeriyle aynı kalırdı.",
 "1. düzenekteki seviye farkına eşit olurdu.",
 "3. düzenekteki seviye farkına eşit olurdu.",
 "Sıfır olurdu; çünkü su yukarıya basınç uygulamaz."],
[None,"Seviye farkı derinliğe bağlıdır; sondanın derinliği değişmediği için 1. düzenekteki küçük değere inmez.",
 "Sonda daha derine inmemiştir; 3. düzenekteki büyük fark daha büyük derinliğe aittir.",
 "Sıvı basıncı her yöne etki eder; ağzı yukarı bakan sondaya da aynı derinlikte aynı basınç uygulanır."],
"Çizimde seviye farkı sondanın derinliği arttıkça artmaktadır: en az 1'de, en çok 3'te. Sıvı basıncı aynı derinlikte her yöne eşit etki ettiğinden, 2. düzenekteki sondanın yönü değişse de derinliği değişmediği için seviye farkı aynı kalır. D seçeneği sıvının yalnız aşağı doğru bastırdığını sanan öğrencinin seçimidir.","P05")
# 6
CIZ["P06"]=kaplar([dict(sekil="dik",h=5,et="1",alt="su",**CM),dict(sekil="genis",h=2.4,sivi="tuzlu su",et="2",alt="tuzlu su",**CM)],gen=(4.4,2.9),not_="(cetvel: cm)")
q("hata_bulma","görselli","orta",
"Efe, \"Yoğunluğu büyük olan sıvı, kabın tabanına daha büyük basınç uygular.\" düşüncesini sınamak için çizimdeki iki kabın tabanındaki basıncı ölçüyor. 1. kabın tabanındaki basınç daha büyük çıkınca \"Tuzlu suyun yoğunluğu büyük olsa da basıncı küçüktür.\" sonucuna varıyor.\n\n**Efe'nin deneyindeki hata hangisidir?**",
["Sıvıların yükseklikleri eşit tutulmamıştır.",
 "Kapların genişlikleri eşit tutulmuştur.",
 "Basınç kabın tabanında ölçülmüştür.",
 "Sıvılardan biri su olarak seçilmiştir."],
[None,"Kapların genişlikleri zaten farklıdır; üstelik genişlik sıvı basıncını etkilemez, asıl sorun yüksekliktir.",
 "Taban basıncını ölçmek uygun bir yöntemdir; hata ölçüm yerinde değildir.",
 "Suyu karşılaştırma sıvısı olarak seçmek doğrudur; sorun sıvı türünde değil, yüksekliktedir."],
"Cetvele göre 1. kaptaki su 25 cm, 2. kaptaki tuzlu su yalnızca 12 cm yüksekliktedir. Sıvının cinsinin etkisi incelenirken sıvı yükseklikleri eşit olmalıdır; aksi hâlde derinlik farkı sonucu belirler. 1. kapta basıncın büyük çıkması daha yüksek su sütunundan kaynaklanır. Kapların genişliğinin farklı olması ise sıvı basıncını etkilemediği için asıl hata değildir.","P06")
# 7
CIZ["P07"]=kaplar([dict(sekil="dik",h=4,et="1",noktalar=[(.5,.3,"K")],**CM),dict(sekil="konik",h=4,et="2",noktalar=[(.5,.3,"L")],**CM),dict(sekil="ters",h=4,et="3",noktalar=[(.5,.3,"M")],**CM)],gen=(5.4,2.7),not_="(cetvel: cm; üç kapta da su vardır)")
q("gorus_degerlendirme","görselli","orta",
"Fen dersinde öğretmen, farklı biçimlerdeki üç kaba su doldurup kap tabanlarına yakın K, L ve M noktalarını işaretliyor ve noktalardaki sıvı basınçlarını soruyor.\nIrmak: \"3. kapta en çok su olduğu için M noktasındaki basınç en büyüktür.\"\nBora: \"2. kabın tabanı en geniş olduğu için L noktasındaki basınç en büyüktür.\"\nDefne: \"Üç noktanın su yüzeyine uzaklığı aynı olduğu için basınçlar eşittir.\"\n\n**Çizime göre hangi öğrencinin görüşü doğrudur?**",
["Yalnız Defne","Yalnız Irmak","Yalnız Bora","Irmak ve Bora"],
[None,"Sıvı basıncı kaptaki su miktarına bağlı değildir; M'nin derinliği K ve L ile aynıdır.",
 "Taban genişliği sıvı basıncını değiştirmez; L de aynı derinliktedir.",
 "İki görüş de derinlik yerine su miktarı ya da taban genişliği gibi etkisiz değişkenlere dayanır."],
"Cetvele göre üç kapta su 20 cm yüksekliktedir ve K, L, M noktaları tabana yakın, aynı yüksekliktedir; yani su yüzeyine uzaklıkları eşittir. Sıvı basıncı sıvının cinsine ve derinliğe bağlıdır, kabın şekline ya da su miktarına bağlı değildir. Bu yüzden üç noktadaki basınç eşittir. Irmak'ın görüşü en güçlü yanılgıdır: 3. kapta su daha fazla olsa da derinlik aynıdır.","P07")
# 8
q("model_benzetme","bağlam","orta",
"Fen kulübündeki Sude, sıvı basıncını modellemek için aynı boyuttaki küplerden iki kule yapıyor. Birinci kulede beş tahta küp, ikinci kulede beş demir küp üst üste duruyor. Sude kuleleri özdeş terazilere koyduğunda demir küplü kulenin altındaki terazi daha büyük değer gösteriyor.\n\n**Sude'nin modelinde iki terazinin farklı değer göstermesi, sıvılarla ilgili hangi durumu temsil eder?**",
["Aynı derinlikte, yoğunluğu büyük olan sıvının daha büyük basınç oluşturmasını",
 "Aynı sıvıda, derindeki noktada yüzeye yakın noktadan daha büyük basınç oluşmasını",
 "Aynı derinlikte, geniş kaptaki sıvının dar kaptakinden daha büyük basınç oluşturmasını",
 "Aynı sıvıda, sıvı miktarı arttıkça her noktada daha büyük basınç oluşmasını"],
[None,"Derinliği kulelerin yüksekliği temsil eder; iki kulede de beş küp olduğu için yükseklikler eşittir.",
 "Küplerin boyutları aynıdır; modelde kap genişliğini değiştiren bir fark yoktur.",
 "Kulelerdeki küp sayısı eşittir; fark miktardan değil, küplerin cinsinden kaynaklanır."],
"İki kulenin yüksekliği ve küplerin boyutu aynıdır; değişen yalnız küplerin yapıldığı maddedir. Demirin yoğunluğu tahtanınkinden büyük olduğu için demir kule teraziye daha çok bastırır. Bu durum, aynı derinlikte yoğunluğu büyük olan sıvının daha büyük basınç oluşturmasına karşılık gelir. B seçeneği için kulelerin yüksekliği farklı olmalıydı.",kurgu="KG12")

# 9
CIZ["P09"]=kartlar([("I","Sondayı suya 5 cm derinliğe indirip manometredeki seviye farkını ölçmek."),
 ("II","Sondayı 10 cm ve 15 cm derinliğe indirip ölçümü tekrarlamak."),
 ("III","Kabı belli bir yüksekliğe kadar suyla doldurup cetveli kabın yanına sabitlemek."),
 ("IV","Ölçümleri çizelgeye yazıp derinlik ile seviye farkı arasındaki ilişkiyi yorumlamak.")],n=30,renk=("#e8f5e9","#2e7d32"))
q("surec_siralama","görselli","kolay",
"Zehra, \"Derinlik arttıkça sıvı basıncı artar.\" tahminini U borulu manometreyle test edecek. Deney basamaklarını kartlara yazıyor ama kartlar karışıyor.\n\n**Zehra'nın deney basamaklarının doğru sıralaması hangisidir?**",
["III, I, II, IV","I, III, II, IV","III, II, I, IV","I, II, III, IV"],
[None,"Ölçüme başlamadan önce kap doldurulup cetvel yerleştirilmelidir; III ilk basamaktır.",
 "Derinlik düzenli artırılmalıdır; önce 5 cm (I), sonra 10 ve 15 cm (II) ölçülmelidir.",
 "Kap su ile doldurulmadan sonda suya indirilemez; III başta olmalıdır."],
"Deney, düzeneğin hazırlanmasıyla başlar: kap doldurulur ve cetvel sabitlenir (III). Ardından sonda 5 cm'ye indirilip ilk ölçüm yapılır (I), sonra 10 ve 15 cm'de ölçüm tekrarlanır (II). En son veriler çizelgeye yazılıp yorumlanır (IV). Yorumlama her zaman ölçümlerden sonra gelir; I'den başlayan sıralamalar düzeneğin hazırlanmasını atlar.","P09",sira=True,dogru="III, I, II, IV")
# 10
CIZ["P10"]=kaplar([dict(sekil="genis",h=5.4,noktalar=[(.7,4.4,"K"),(.12,2.2,"L"),(.6,2.2,"M"),(.35,.6,"N")],**CM)],gen=(3.2,2.9),not_="(cetvel: cm)")
q("karsilastirma","görselli","orta",
"Bir akvaryum mağazasında çalışan Kadir, yeni aldığı geniş su tankında dört farklı noktaya küçük basınç sensörleri yerleştiriyor. Sensörlerin yerleri ölçekli çizimde gösterilmiştir.\n\n**Sensörlerin ölçtüğü sıvı basınçları için hangi karşılaştırma doğrudur?**",
["K < L = M < N","K = L = M = N","N < L = M < K","K < L < M < N"],
[None,"Basınç derinliğe bağlıdır; noktaların su yüzeyine uzaklıkları farklıdır, basınçlar eşit olamaz.",
 "Sıralama ters kurulmuştur; en derindeki N'de basınç en büyük, yüzeye yakın K'de en küçüktür.",
 "L ve M aynı derinliktedir; M'nin tankın ortasında olması basıncını büyütmez."],
"Cetvele göre su yüzeyi 27 cm yüksekliktedir. K yüzeye en yakın, N tabana en yakın noktadır; L ve M aynı yükseklikte olduğu için aynı derinliktedir. Sıvı basıncı derinlikle arttığından K < L = M < N olur. D seçeneği, tank ortasındaki noktanın duvara yakın noktadan daha büyük basınç gördüğünü sanan bir yanılgıya dayanır.","P10")
# 11
CIZ["P11"]=cizgiG([0,10,20,30,40],[[0,1.2,2.4,3.6,4.8],[0,1,2,3,4],[0,.9,1.8,2.7,3.6]],["Tuzlu su","Su","Zeytinyağı"],"Derinlik (cm)","Sensörün ölçtüğü basınç (kPa)",ylim=(0,5.4),stil=("-^","-o","-s"))
q("grafik_yorumlama","grafikli","orta",
"Bir okulun bilim fuarında, üç farklı sıvıya indirilen basınç sensörünün farklı derinliklerde ölçtüğü değerler grafikte gösteriliyor.\n\n**Grafiğe göre aynı derinlikte en büyük basıncı oluşturan sıvı ve bunun nedeni hangi seçenekte doğru verilmiştir?**",
["Tuzlu su; yoğunluğu en büyük olan sıvıdır.",
 "Zeytinyağı; yoğunluğu en büyük olan sıvıdır.",
 "Su; kaptaki miktarı en fazla olan sıvıdır.",
 "Tuzlu su; kaptaki miktarı en fazla olan sıvıdır."],
[None,"Grafikte zeytinyağının basıncı her derinlikte en küçüktür; yoğunluğu en küçük sıvıdır.",
 "Grafikte su ortadaki çizgidir; ayrıca sıvı miktarı basıncı belirlemez.",
 "Sıvı doğru, gerekçe yanlıştır; basıncı belirleyen miktar değil, yoğunluk ve derinliktir."],
"Grafikte her derinlikte en üstteki çizgi tuzlu suya aittir; örneğin 30 cm'de tuzlu su 3,6 kPa, su 3 kPa, zeytinyağı 2,7 kPa basınç oluşturur. Derinlik aynıyken basınç farkı sıvının yoğunluğundan kaynaklanır; yoğunluğu en büyük olan tuzlu su en büyük basıncı oluşturur. D seçeneği doğru sıvıyı seçse de sıvı miktarını gerekçe gösterdiği için yanlıştır.","P11")
# 12
GEM["P12"]=("""One wide landscape scene, side view, of a small village built on a gentle slope rising from left to right. On the left, at the lowest point, there is a stream. Several small houses with taps on their outer walls stand in the middle part of the slope. Three possible places for a water tank are shown, each with an identical cylindrical metal water tank on short legs, connected by a dashed-looking pipe drawn as a plain grey pipe down to the houses: tank position 1 is on flat ground lower than the houses (next to the stream); tank position 2 is at the same ground height as the houses; tank position 3 is on top of a high hill on the right, clearly much higher than all houses. Same size tanks. A few trees. No people, no text, no numbers.""",["1. yer","2. yer","3. yer"])
q("karar_tercih","görselli","kolay",
"Bir köyün muhtarı, evlerdeki musluklardan suyun güçlü akması için yeni bir su deposu yaptıracak. Mühendis, deponun yapılabileceği üç yeri köyün yamaç çizimi üzerinde gösteriyor.\n\n**Muhtarın deponun yapılması için hangi yeri seçmesi uygundur?**",
["3. yer; depodaki su yüzeyi ile musluklar arasındaki yükseklik farkı en büyüktür.",
 "1. yer; dere kenarında olduğu için depo daha çabuk dolar.",
 "2. yer; evlerle aynı yükseklikte olduğu için su borulara eşit dağılır.",
 "3. yer; tepedeki depo diğerlerinden daha fazla su alır."],
[None,"Depo evlerden aşağıda olduğunda suyun musluklara kendiliğinden çıkması için gereken basınç oluşmaz.",
 "Depo musluklarla aynı yükseklikte olursa sudaki yükseklik farkı çok küçük kalır, su zayıf akar.",
 "Yer doğru, gerekçe yanlıştır; çizimdeki depolar özdeştir, aldıkları su miktarı aynıdır."],
"Musluktaki suyun basıncı, depodaki su yüzeyi ile musluk arasındaki yükseklik farkına bağlıdır. Çizimde 3. yerdeki depo evlerden çok yüksektedir; bu yükseklik farkı musluklarda büyük bir basınç oluşturur ve su güçlü akar. 1. yerdeki depo evlerden alçakta olduğu için su musluklara kendiliğinden ulaşamaz. D seçeneği doğru yeri seçer ama özdeş depoların farklı miktarda su alacağını sanır.","P12")
# 13
GEM["P13"]=("""Four panels in a 2x2 grid, simple everyday scenes, side view. Panel 1: a child drinking orange juice from a glass through a plastic drinking straw. Panel 2: a rubber suction-cup hook stuck firmly to a bathroom tile wall, a towel hanging on it. Panel 3: a nurse drawing liquid medicine from a small vial into a syringe by pulling the plunger back. Panel 4: a child in winter clothes pulling a wooden sled with wide runners over deep snow; the runners leave only shallow tracks. No text, no numbers.""",["1","2","3","4"])
q("olumsuz_kok","görselli","kolay",
"Bir fen öğretmeni, sınıfa \"Açık hava basıncı günlük yaşamda nerelerde işe yarar?\" sorusunu sorup dört çizim gösteriyor.\n\n**Çizimlerdeki olaylardan hangisi açık hava basıncıyla <u>açıklanamaz</u>?**",
["4","1","2","3"],
[None,"Pipetle içerken ağızdaki hava basıncı azalır; dışarıdaki açık hava basıncı meyve suyunu pipete iter.",
 "Vantuzun altındaki hava dışarı itilince dışarıdaki açık hava basıncı vantuzu duvara bastırır.",
 "Piston geri çekilince enjektör içindeki basınç azalır; açık hava basıncı ilacı enjektöre iter."],
"1, 2 ve 3. çizimlerde bir bölgedeki hava basıncı azaltılmakta ve dışarıdaki açık hava basıncı sıvıyı ya da vantuzu itmektedir. 4. çizimde kızağın geniş ayakları ağırlığı büyük bir yüzeye dağıtır ve karda batmayı azaltır; bu bir katı basıncı örneğidir. Açık hava basıncının etkisi bu olayda belirleyici değildir.","P13")
# 14
CIZ["P14"]=tabloG(["Deneme","Sıvı","Sondanın derinliği (cm)","Seviye farkı (cm)"],
 [["1","su","10","6"],["2","su","20","12"],["3","gliserin","10","7,5"],["4","alkol","20","9,6"]],gen=(5.4,2.3))
q("oncullu_cikarim","öncüllü","zor",
"Bir araştırma grubu, U borulu manometrenin sondasını farklı sıvılara farklı derinliklerde indiriyor ve manometredeki seviye farklarını çizelgeye yazıyor.\n\nI. Aynı sıvıda derinlik iki katına çıkınca seviye farkı da artar.\nII. Gliserinin yoğunluğu sudan büyüktür.\nIII. Alkolün yoğunluğu sudan büyüktür.\n\n**Çizelgedeki verilere göre yukarıdaki yargılardan hangileri doğrudur?**",
ONC,["II de doğrudur; 10 cm'de gliserinin oluşturduğu fark sudakinden büyüktür.",None,"III yanlıştır; 20 cm'de alkoldeki fark (9,6 cm) sudakinden (12 cm) küçüktür.","I de doğrudur; suda 10 cm'den 20 cm'ye inince fark 6'dan 12 cm'ye çıkmıştır."],
"I için aynı sıvıdaki 1 ve 2. denemeler karşılaştırılır: derinlik 10 cm'den 20 cm'ye çıkınca seviye farkı 6 cm'den 12 cm'ye çıkmıştır, I doğrudur. II için aynı derinlikteki 1 ve 3. denemelere bakılır: gliserinde fark 7,5 cm, suda 6 cm'dir; gliserinin yoğunluğu büyüktür, II doğrudur. III için 20 cm'deki 2 ve 4. denemeler karşılaştırılır: alkolde 9,6 cm, suda 12 cm'dir; alkolün yoğunluğu küçüktür, III yanlıştır.","P14",sira=True,dogru="I ve II")
# 15
GEM["P15"]=("""Three panels side by side, same kitchen table, side view, showing the classic upside-down glass experiment. Panel 1: a transparent glass filled to the brim with water, a square piece of thin cardboard being placed flat on top by a hand. Panel 2: the same glass turned completely upside down, held only by the glass (the hand holds the glass, not the cardboard); the cardboard stays flat against the rim and NO water falls out. Panel 3: the same upside-down glass, but the cardboard now has a small hole punched in its middle with a pencil (pencil lying next to it on the table); water is streaming down through the hole onto the table and the cardboard is falling away. No text, no numbers.""",["1","2","3"])
q("dy_dizisi","görselli","orta",
"Kenan, ağzına kadar suyla doldurduğu bardağın üstüne bir karton koyup bardağı ters çeviriyor; ardından kartonu delip deneyi tekrarlıyor. Deneyin aşamaları çizimdeki gibidir. Kenan şu yargıları yazıyor:\nI. 2. aşamada kartonu düşmekten alıkoyan, açık hava basıncının kartona aşağıdan etki etmesidir.\nII. 3. aşamada su döküldüğüne göre açık hava basıncı ortadan kalkmıştır.\nIII. Bu deney, açık hava basıncının yalnız aşağı doğru etki ettiğini gösterir.\n\n**Kenan'ın yargıları doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?**",
["D, Y, Y","D, D, Y","Y, Y, D","D, Y, D"],
[None,"3. aşamada açık hava basıncı ortadan kalkmaz; delikten giren hava bardağın içine de basınç uygular ve denge bozulur.",
 "2. aşamada kartonu tutan, aşağıdan yukarı etki eden açık hava basıncıdır; I doğrudur.",
 "2. aşamada hava kartonu aşağıdan yukarı itmektedir; deney basıncın yalnız aşağı doğru etki ettiğini değil, her yöne etki ettiğini gösterir."],
"2. aşamada karton düşmez, çünkü dışarıdaki açık hava basıncı kartona aşağıdan yukarı doğru etki eder; I doğrudur. 3. aşamada açık hava basıncı hâlâ vardır; karton delinince hava bardağın içine de girer ve suya yukarıdan da basınç uygular, su ağırlığıyla dökülür; II yanlıştır. Deney havanın yukarı doğru da basınç uyguladığını gösterdiği için III yanlıştır.","P15",sira=True,dogru="D, Y, Y")
# 16
CIZ["P16"]=agac("Sıvı basıncı, sıvının derinliği arttıkça artar.",
 "Aynı derinlikte sıvı basıncı, kabın tabanı genişledikçe artar.",
 "Sıvı basıncı yalnızca kabın tabanına etki eder.")
T.append(dict(tip="dallanmis_agac",kalip="görselli",z="zor",g="P16",kurgu="KG5",
 k="Köy gezisinde bir kuyu ile bir gölü karşılaştıran Nazlı şöyle diyor: \"5 metre derinlikte gölün suyu kuyununkinden daha çok basınç yapar; çünkü gölün tabanı çok geniş.\" Nazlı, derine inildikçe basıncın arttığını da biliyor.\n\n**Nazlı ağaçta kendi düşüncesine göre ilerlerse hangi çıkışa ulaşır?**",
 s=["1. çıkış",
 "2. çıkış",
 "3. çıkış",
 "4. çıkış"],
 cel=[None,
 "Nazlı'nın taban genişliğiyle ilgili sözü göz ardı edilmiş, ikinci ifade bilimsel doğruya göre değerlendirilmiştir.",
 "Nazlı'nın derinlik bilgisinin yanlış olduğu sanılıp ilk ifadede Y oku izlenmiştir.",
 "Nazlı'nın ilk ifadeye Y dediği varsayılmıştır; oysa derine inildikçe basıncın arttığını bilmektedir."],
 coz="Nazlı derinlik arttıkça basıncın arttığını bildiği için ilk ifadeye D der. Aynı derinlikte tabanı geniş olan gölün daha çok basınç yaptığını düşündüğünden ikinci ifadeye de D der ve 1. çıkışa ulaşır. Oysa aynı sıvıda aynı derinlikteki basınç, kabın genişliğine bağlı değildir; doğru yol 2. çıkışa gider.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır.",
 sira=True,dogru="1. çıkış"))
# 17
q("deney_tasarimi","uzun şıklı","orta",
"Burcu, \"Kaptaki su miktarı arttıkça kabın tabanındaki sıvı basıncı artar.\" tahminini test etmek istiyor. Elinde farklı genişlikte kaplar, su ve tabana yerleştirilebilen bir basınç sensörü var.\n\n**Burcu'nun tahminini test etmek için en uygun düzenek hangisidir?**",
["Genişlikleri farklı kapları aynı yüksekliğe kadar suyla doldurup tabandaki basınçları karşılaştırmak",
 "Aynı kabı farklı yüksekliklere kadar suyla doldurup tabandaki basınçları karşılaştırmak",
 "Aynı kabı aynı yüksekliğe kadar önce suyla, sonra zeytinyağıyla doldurup basınçları karşılaştırmak",
 "Genişlikleri farklı kapları farklı yüksekliklere kadar suyla doldurup basınçları karşılaştırmak"],
[None,"Aynı kapta yükseklik artınca hem su miktarı hem derinlik birlikte artar; etki hangisinden kaynaklanır ayırt edilemez.",
 "Bu düzenekte değişen sıvının cinsidir; su miktarının etkisi incelenmez.",
 "Hem genişlik hem yükseklik değiştiği için sonuç birden fazla değişkene bağlı olur."],
"Su miktarının etkisini derinlikten ayırmak için su yüksekliği sabit tutulmalı, su miktarı değiştirilmelidir. Bunu sağlamanın yolu, farklı genişlikteki kapları aynı yüksekliğe kadar doldurmaktır; geniş kapta daha çok su olur ama derinlik aynıdır. B seçeneği en güçlü çeldiricidir; su miktarını artırır ama derinliği de artırdığı için tahmini sınamaz.")
# 18
GEM["P18"]=("""Two panels side by side, school laboratory, side view. Both panels show the same empty metal paint can (thin metal walls, tight lid) standing on a table, connected by a rubber hose to a small electric vacuum pump. Panel 1: the pump is switched off; the can is perfectly round and undamaged. Panel 2: the pump has been running; the can's thin walls are strongly crushed inward from all sides (dented on the left, right, front and top), clearly squeezed evenly from every direction; the lid is still closed. A teacher's hand rests near the pump switch. No text, no numbers.""",["Pompa çalışmadan önce","Pompa çalıştıktan sonra"])
q("deney_yorumlama","görselli","orta",
"Fizik öğretmeni Leyla Hanım, ince metal bir kutunun içindeki havayı bir vakum pompasıyla boşaltıyor. Deneyden önceki ve sonraki durum çizimde gösterilmiştir.\n\n**Bu gözlemin en doğru açıklaması hangisidir?**",
["İçerideki hava boşaltılınca dışarıdaki açık hava basıncı kutuyu her yönden içeri doğru ezmiştir.",
 "Vakum pompası kutuyu kendine doğru çektiği için kutu yalnızca pompa tarafından ezilmiştir.",
 "Kutunun içindeki hava boşaltılınca kutunun ağırlığı artmış ve kutu kendi ağırlığıyla ezilmiştir.",
 "Açık hava basıncı yalnız yukarıdan aşağıya etki ettiği için kutunun yalnız kapağı çökmüştür."],
[None,"Çizimde kutu tek bir yönden değil, sağdan, soldan ve üstten eşit biçimde ezilmiştir.",
 "Hava boşaltılınca kutunun ağırlığı artmaz, azalır; ezilmenin nedeni dıştaki basınçtır.",
 "Çizimde yan duvarlar da içeri çökmüştür; açık hava basıncı her yöne etki eder."],
"Pompa çalışmadan önce kutunun içindeki havanın basıncı dışarıdaki açık hava basıncını dengeler. Hava boşaltılınca içerideki basınç çok azalır; dışarıdaki açık hava basıncı karşılanmadığı için kutuyu ezer. Çizimde kutunun her yüzü içeri çökmüştür; bu, açık hava basıncının her yöne etki ettiğini gösterir. B seçeneği ezilmeyi pompanın çekmesine bağlayan yaygın bir yanılgıdır.","P18")
# 19
GEM["P19"]=("""Three panels side by side, close-up, side view, a transparent drinking straw and a transparent glass of red cherry juice. Panel 1: the straw is dipped vertically into the juice; the juice level inside the straw is the same as in the glass. Panel 2: a child's index finger tightly covers the TOP opening of the straw and the straw has been lifted completely out of the glass, held in the air above the glass; the straw is still full of red juice and no juice drips out of the bottom. Panel 3: the finger has been lifted off the top opening; the red juice is falling out of the bottom of the straw back into the glass. No text, no numbers.""",["1","2","3"])
q("neden_sonuc","görselli","orta",
"Eda, kiraz suyunu içmeden önce pipetiyle çizimdeki gibi küçük bir deney yapıyor.\n\n**2. aşamada pipetteki kiraz suyunun dökülmemesinin nedeni hangisidir?**",
["Pipetin altındaki açık hava basıncının, üstü kapatılmış pipetteki sıvıyı yukarı doğru tutması",
 "Parmağın pipetteki sıvıyı yukarı doğru çekmesi",
 "Kiraz suyunun pipetin iç yüzeyine yapışarak hiç ağırlığının kalmaması",
 "Pipetin içindeki havanın sıvıyı aşağı doğru itmesi"],
[None,"Parmak pipetin ağzını kapatır; sıvıya dokunmadığı için onu çekemez.",
 "Sıvının ağırlığı yok olmaz; parmak çekilince sıvının hemen dökülmesi bunu gösterir.",
 "Üstteki hava sıvıyı aşağı itseydi sıvı dökülürdü; 2. aşamada dökülme yoktur."],
"2. aşamada pipetin üst ağzı parmakla kapalıdır; yukarıdan sıvıya etki eden açık hava basıncı engellenmiştir. Pipetin alt ağzındaki açık hava basıncı ise sıvıya aşağıdan yukarı etki eder ve onu tutar. 3. aşamada parmak çekilince hava üstten de girer, iki yöndeki basınç dengelenir ve sıvı ağırlığıyla dökülür. B seçeneği olayı parmağın çekmesine bağlayan bir yanılgıdır.","P19")
# 20
CIZ["P20"]=manometreler([dict(d=2,et="1",alt="su",k=.6),dict(d=4,et="2",alt="tuzlu su",sivi="tuzlu su",k=.72),dict(d=4,et="3",alt="su",k=.6)],gen=(6,3.1))
q("hipotez_sinama","görselli","zor",
"Murat, \"Aynı derinlikte, yoğunluğu büyük olan sıvının basıncı daha büyüktür.\" hipotezini sınamak için üç düzenek kuruyor. Kaplardaki sıvılar ve sondaların derinlikleri çizimde gösterilmiştir.\n\n**Murat'ın hipotezini sınamak için hangi iki düzeneği karşılaştırması yeterlidir?**",
["2 ve 3","1 ve 2","1 ve 3","1, 2 ve 3'ün hepsi gereklidir."],
[None,"1 ve 2'de hem sıvı hem sondanın derinliği farklıdır; fark hangisinden kaynaklandı ayırt edilemez.",
 "1 ve 3'te iki kapta da su vardır; değişen derinlik olduğu için yoğunluğun etkisi sınanmaz.",
 "Hipotezi sınamak için yalnız sıvı türü farklı, derinliği aynı iki düzenek yeterlidir; 1. düzenek gerekmez."],
"Hipotez aynı derinlikte sıvının cinsinin etkisini sorar; bu yüzden sondaların derinlikleri aynı, sıvıları farklı iki düzenek seçilmelidir. Çizimde 2 ve 3'te sondalar aynı derinliktedir; 2'de tuzlu su, 3'te su vardır ve 2'deki seviye farkı daha büyüktür. 1-2 çifti iki değişkeni birlikte değiştirdiği için hipotezi sınamaya uygun değildir.","P20")
# 21
q("varsayim","bağlam","orta",
"Bir bilim kurgu öyküsünde Ay'daki bir üste yaşayan Deniz, üssün dışına uzay giysisi giymeden çıkamıyor. Öykü yazarı, okurlarına \"Ay yüzeyinde havası olmayan açık bir alanda bardaktaki suyu pipetle içmeye çalışsaydık ne olurdu?\" diye soruyor. (Bardaktaki suyun donmadığı ve kaynamadığı varsayılacaktır.)\n\n**Bu sorunun en doğru cevabı hangisidir?**",
["Su pipette yükselmezdi; çünkü suyu pipete itecek açık hava basıncı yoktur.",
 "Su pipette Dünya'dakinden daha kolay yükselirdi; çünkü Ay'da her şey daha hafiftir.",
 "Su pipette yükselirdi; çünkü pipeti emmek suyu doğrudan yukarı çeker.",
 "Su bardaktan kendiliğinden taşardı; çünkü bardağın içindeki hava suyu dışarı iter."],
[None,"Ağırlığın az olması tek başına suyu pipete sokmaz; suyu iten bir dış basınç gerekir.",
 "Pipetle içerken su emilerek çekilmez; dışarıdaki hava basıncı suyu pipete iter.",
 "Varsayıma göre ortamda hava yoktur; bardakta suyu iten bir hava da bulunmaz."],
"Pipetle içerken ağızdaki basınç azaltılır; bardaktaki suyun yüzeyine etki eden açık hava basıncı suyu pipete iter. Havası olmayan bir ortamda suyun yüzeyine etki eden hava basıncı olmadığı için emme hareketi suyu yükseltemez. C seçeneği en yaygın yanılgıdır: pipetteki su emilerek değil, dışarıdaki hava tarafından itilerek yükselir.")
# 22
GEM["P22"]=("""Two panels side by side, underwater cut-away views with the water surface drawn as a straight horizontal line at the top of both panels at exactly the same height. Panel 1: a deep blue sea (with a small starfish and seaweed on the bottom) containing two scuba divers: diver A floats a short distance below the surface (about one fifth of the panel depth); diver B floats much deeper (about four fifths of the panel depth). Panel 2: a clear freshwater mountain lake (with reeds and a trout) containing one scuba diver C floating at exactly the same depth as diver B in panel 1. Divers wear identical equipment. A faint dotted horizontal guide line passes through B and C across both panels to show equal depth. No text, no numbers.""",["Deniz","Göl"])
q("gorus_degerlendirme","görselli","zor",
"Dalış eğitmeni Ozan Bey, öğrencilerine bir denizde ve bir tatlı su gölünde dalış yapan üç dalgıcın çizimini gösteriyor. Deniz suyunun yoğunluğunun göl suyundan büyük olduğunu hatırlatıp şu yorumları istiyor:\nPelin: \"B'ye etki eden sıvı basıncı A'ya etki edenden büyüktür.\"\nKorhan: \"B ile C aynı derinlikte olduğu için onlara etki eden sıvı basınçları eşittir.\"\nGizem: \"C'ye etki eden sıvı basıncı B'ye etki edenden küçüktür.\"\n\n**Hangi öğrencilerin yorumu doğrudur?**",
["Pelin ve Gizem","Pelin ve Korhan","Yalnız Korhan","Pelin, Korhan ve Gizem"],
[None,"Korhan derinliği doğru karşılaştırır ama sıvıların yoğunluklarının farklı olduğunu gözden kaçırır.",
 "Korhan'ın yorumu eksiktir; ayrıca Pelin'in yorumu da doğrudur.",
 "Korhan'ın yorumu yanlış olduğu için üçü birden doğru olamaz."],
"Çizimde A ve B aynı denizdedir; B daha derindedir, bu yüzden B'ye etki eden basınç daha büyüktür, Pelin haklıdır. B ve C aynı derinliktedir ama B deniz suyunda, C tatlı suda dalmaktadır; deniz suyunun yoğunluğu büyük olduğu için B'ye etki eden basınç daha büyüktür. Bu nedenle Gizem haklı, Korhan haksızdır; Korhan sıvının cinsinin de basıncı etkilediğini unutmuştur.","P22")
# 23
CIZ["P23"]=cizgiG([0,10,20,30,40],[[0,2,4,6,8],[0,1.5,3,4.5,6]],["X sıvısı","Y sıvısı"],"Derinlik (cm)","Ölçülen basınç (birim)",ylim=(0,9))
q("grafik_yorumlama","grafikli","zor",
"Bir kimya laboratuvarında, etiketi silinmiş iki sıvının ayırt edilmesi için farklı derinliklerde basınç ölçülüyor ve sonuçlar grafiğe aktarılıyor.\n\n**Grafiğe göre X sıvısında 15 cm derinlikteki basınç, Y sıvısında kaç cm derinlikteki basınca eşittir?**",
["20 cm","15 cm","10 cm","30 cm"],
[None,"Aynı derinlikte X'in basıncı Y'ninkinden büyüktür; 15 cm'de eşit olamaz.",
 "Y'de 10 cm'deki basınç 1,5 birimdir; X'in 15 cm'deki değerinden (3 birim) küçüktür.",
 "Y'de 30 cm'deki basınç 4,5 birimdir; aranan değerin üstündedir."],
"Grafikte X sıvısında 10 cm'de 2, 20 cm'de 4 birim basınç vardır; 15 cm'de basınç 3 birimdir. Y sıvısında 3 birimlik basınç 20 cm derinliğe karşılık gelir. Y'nin yoğunluğu X'inkinden küçük olduğu için aynı basınç Y'de daha derinde oluşur. 15 cm cevabı, iki sıvının aynı derinlikte aynı basıncı oluşturacağını sanan öğrencinin seçimidir.","P23")
# 24
GEM["P24"]=("""Two glass aquariums standing side by side on the same wooden cabinet, front view. Aquarium 1 is very long and wide (about three times longer than aquarium 2) holding a large amount of water; aquarium 2 is narrow and short in length but exactly the same height. Both are filled with clear water up to exactly the same water level (a faint horizontal dotted guide line runs across both water surfaces). At the very bottom of each aquarium, lying on the gravel in the middle, there is one identical small flat orange fish-shaped pressure sensor. A few plants and small fish in each. No text, no numbers.""",["1. akvaryum","2. akvaryum"])
q("karsilastirma","görselli","kolay",
"Bir evcil hayvan dükkânında iki akvaryumun tabanına aynı tür basınç sensörü yerleştirilmiştir. Akvaryumlardaki su yükseklikleri eşittir.\n\n**Çizime göre sensörlerin ölçtüğü sıvı basınçları için ne söylenebilir?**",
["İki sensörün ölçtüğü basınç eşittir.",
 "1. akvaryumdaki sensörün ölçtüğü basınç daha büyüktür.",
 "2. akvaryumdaki sensörün ölçtüğü basınç daha büyüktür.",
 "Akvaryumların boyları farklı olduğu için karşılaştırma yapılamaz."],
[None,"1. akvaryumda daha çok su vardır ama sıvı basıncı su miktarına değil, derinliğe bağlıdır.",
 "Dar akvaryumda su daha az olsa da sensör aynı derinliktedir; basınç daha büyük olmaz.",
 "Akvaryumların uzunlukları farklıdır ama sıvı basıncı için önemli olan derinlik ve sıvının cinsidir; bunlar aynıdır."],
"Çizimde iki akvaryumdaki su aynı yüksekliktedir ve sensörler tabanda, yani aynı derinliktedir. İki akvaryumda da su bulunduğuna göre sıvının cinsi de aynıdır. Sıvı basıncı derinlik ve sıvının cinsine bağlı olduğu için iki sensör eşit basınç ölçer. B seçeneği, büyük akvaryumdaki fazla suyun basıncı artıracağını sanan yaygın yanılgıdır.","P24")
# 25
CIZ["P25"]=kartlar([("K","Vantuzun içindeki havanın büyük kısmı dışarı çıkar."),("L","Vantuz yumuşak lastiği ezilecek biçimde cama bastırılır."),
 ("M","Dışarıdaki açık hava basıncı vantuzu cama sıkıca bastırır."),("N","Vantuz bırakılınca içindeki hava basıncı dışarıdakinden küçük kalır.")],n=28,renk=("#e1f5fe","#0277bd"))
q("surec_siralama","görselli","orta",
"Banyo duvarına havlu askısı takan Hülya, vantuzun cama nasıl tutunduğunu anlatmak için kartlar hazırlıyor; ancak kartları karışık sırayla diziyor.\n\n**Kartlardaki olayların doğru sıralaması hangisidir?**",
["L, K, N, M","K, L, N, M","L, N, K, M","L, K, M, N"],
[None,"Hava, lastik cama bastırılınca dışarı çıkar; K, L'den önce gerçekleşemez.",
 "Vantuz bırakılmadan önce içindeki hava dışarı çıkmalıdır; N, K'den sonra gelir.",
 "Vantuzu cama bastıran açık hava basıncıdır; bu, içteki basıncın küçük kalmasının sonucudur, ondan önce gelmez."],
"Önce vantuz cama bastırılır ve lastik ezilir (L). Bu sırada içindeki havanın büyük kısmı dışarı çıkar (K). Vantuz bırakılınca lastik eski biçimine dönmeye çalışır ve içerideki hava basıncı dışarıdakinden küçük kalır (N). Sonuçta dışarıdaki açık hava basıncı vantuzu cama sıkıca bastırır (M). M'yi N'den önce koyan öğrenci neden ile sonucu karıştırmıştır.","P25",sira=True,dogru="L, K, N, M")
# 26
CIZ["P26"]=bilesik([(.8,"K"),(2.4,"L"),(1.3,"M")],h=4,noktalar=[(0,1.2,"X"),(1,1.2,"Y"),(2,1.2,"Z")],gen=(4.6,2.9))
q("olumsuz_kok","görselli","orta",
"Bir cam atölyesinde, tabanları birbirine bağlı K, L ve M kollarından oluşan bir kaba su dolduruluyor. Ustanın çırağı, kolların içinde aynı yükseklikteki X, Y ve Z noktalarını işaretliyor.\n\n**Çizimdeki kapla ilgili aşağıdaki yargılardan hangisi <u>yanlıştır</u>?**",
["Y noktasındaki basınç, L kolu en geniş olduğu için en büyüktür.",
 "Üç koldaki su yüzeyleri aynı yüksekliktedir.",
 "X, Y ve Z noktalarındaki sıvı basınçları eşittir.",
 "En fazla su L kolunda bulunur."],
[None,"Çizimde üç kolun su yüzeyleri aynı çizgidedir; bu yargı doğrudur.",
 "Üç nokta aynı sıvıda ve su yüzeyinden aynı derinliktedir; basınçları eşittir.",
 "L kolu en geniş koldur ve su yüksekliği diğerleriyle aynıdır; en çok su L'dedir."],
"Çizimde bileşik kabın üç kolunda su yüzeyi aynı yüksekliktedir ve X, Y, Z noktaları aynı yükseklikte işaretlenmiştir. Bu noktalar aynı sıvıda aynı derinlikte olduğundan basınçları eşittir. L kolunun geniş olması ve içinde daha çok su bulunması Y'deki basıncı artırmaz. Yanlış olan yargı, basıncı kolun genişliğine bağlayan yargıdır.","P26")
# 27
q("karar_tercih","uzun şıklı","zor",
"Bir deniz araştırma enstitüsü, 300 metre derinliğe inerek mercanları inceleyecek küçük bir denizaltı tasarlıyor. Mühendis Yasemin Hanım, gövde tasarımı için ekibin önerilerini değerlendiriyor.\n\n**Yasemin Hanım'ın seçmesi gereken en uygun öneri hangisidir?**",
["Gövde her yönden etki eden ve derinlikle artan su basıncına dayanacak biçimde, bütün yüzeyleri güçlü yapılmalıdır.",
 "Sıvı basıncı yalnızca aşağıdan yukarı etki ettiği için gövdenin yalnızca alt yüzeyi kalın yapılmalıdır.",
 "Derin sularda su miktarı az olduğu için gövde, yüzeyde çalışan teknelerin gövdesinden daha ince yapılabilir.",
 "Denizaltı tatlı su gölünde denenip aynı derinlikteki sonuçların denizde de birebir aynı olacağı kabul edilmelidir."],
[None,"Sıvı basıncı yalnız bir yönden değil, her yönden etki eder; gövdenin her yanı aynı derinlikte aynı basınca maruz kalır.",
 "Derin noktada üstteki su sütunu yüksektir; basınç yüzeydekinden çok daha büyüktür.",
 "Deniz suyunun yoğunluğu tatlı sudan büyüktür; aynı derinlikte denizdeki basınç daha büyük olur."],
"Sıvı basıncı derinlik arttıkça artar ve aynı derinlikte her yöne eşit etki eder. 300 m derinlikte denizaltının üstü, altı ve yanları çok büyük bir basınçla karşılaşacağından gövdenin bütün yüzeyleri bu basınca dayanmalıdır. D seçeneği deneme fikriyle bilimsel görünse de deniz suyunun yoğunluğunun daha büyük olduğunu, bu yüzden aynı derinlikte basıncın da daha büyük olacağını gözden kaçırır.")
# 28
GEM["P28"]=("""One simple scene: a tall stack of eight identical soft fluffy white pillows piled on top of each other on a bedroom floor, side view. The top pillow is fully puffy and round; each pillow below is a little flatter than the one above it, and the bottom pillow is clearly the most squashed and thinnest. Next to the stack, a small simple sketch-style picture frame on the wall shows a mountain with a snowy peak and a seaside town at its foot (only a picture, no text). No people, no text, no numbers.""",[])
q("model_benzetme","görselli","orta",
"Coğrafya ve fen öğretmenlerinin ortak dersinde atmosfer anlatılırken öğretmen, Dünya'yı saran havayı çizimdeki gibi üst üste yığılmış yastıklara benzetiyor.\n\n**Bu modelde en alttaki yastığın en çok ezilmiş olması, açık hava basıncıyla ilgili hangi durumu temsil eder?**",
["Deniz seviyesindeki açık hava basıncının yüksek dağların tepesindekinden büyük olmasını",
 "Açık hava basıncının yalnız yukarıdan aşağıya etki etmesini",
 "Dağın tepesindeki açık hava basıncının deniz seviyesindekinden büyük olmasını",
 "Havanın ağırlığı olmadığı için açık hava basıncının her yerde aynı olmasını"],
[None,"Model basıncın yönünü değil büyüklüğünü anlatır; açık hava basıncı her yöne etki eder.",
 "Model ters okunmuştur; en üstteki yastık en az ezilmiştir, bu da yükseklerde basıncın küçük olduğunu temsil eder.",
 "Yastıkların farklı ezilmesi, üstteki katmanların ağırlığının alttakilere etki ettiğini gösterir; hava da ağırlığı olan bir maddedir."],
"Yastık yığınında en alttaki yastık üstündeki bütün yastıkların ağırlığını taşıdığı için en çok ezilir. Atmosferde de deniz seviyesindeki havanın üzerinde en kalın hava tabakası bulunur; bu yüzden açık hava basıncı deniz seviyesinde en büyüktür ve yükseklere çıkıldıkça azalır. C seçeneği modeli ters yorumlayan öğrencinin seçimidir.","P28")
# 29
CIZ["P29"]=cubukG(["10 cm\naşağı","10 cm\nyukarı","10 cm\nsağa","10 cm\nsola","20 cm\naşağı"],[6,6,6,6,12],"Seviye farkı (cm)",renk=["#64b5f6"]*4+["#1565c0"],ylim=(0,14),xl="Sondanın derinliği ve ağzının yönü",gen=(5.4,3))
q("deney_yorumlama","grafikli","zor",
"Bir öğrenci, U borulu manometrenin sondasını su dolu bir kapta önce 10 cm derinlikte tutup ağzını dört farklı yöne çeviriyor, sonra sondayı 20 cm derinliğe indiriyor. Manometredeki seviye farklarını grafikte gösteriyor.\n\n**Grafikteki sonuçlardan birlikte çıkarılabilecek iki sonuç hangi seçenekte verilmiştir?**",
["Sıvı basıncı aynı derinlikte her yönde eşittir; derinlik arttıkça artar.",
 "Sıvı basıncı yalnızca aşağı doğru etki eder; derinlik arttıkça artar.",
 "Sıvı basıncı aynı derinlikte her yönde eşittir; derinlikten etkilenmez.",
 "Sıvı basıncı yalnızca yanlara doğru etki eder; derinlik arttıkça azalır."],
[None,"Sonda yukarı ve yanlara çevrildiğinde de 6 cm'lik fark oluşmuştur; basınç yalnız aşağı doğru değildir.",
 "20 cm'de fark 12 cm'ye çıkmıştır; derinlik basıncı etkilemektedir.",
 "Aşağı yönde de basınç ölçülmüştür ve 20 cm'deki fark 10 cm'dekinden büyüktür."],
"Grafikte 10 cm derinlikte sondanın ağzı aşağı, yukarı, sağa ve sola çevrildiğinde seviye farkı hep 6 cm'dir; bu, aynı derinlikte basıncın her yönde eşit olduğunu gösterir. Sonda 20 cm'ye indiğinde fark 12 cm'ye çıkmıştır; basınç derinlikle artar. B seçeneği ikinci sonucu doğru verir ama yön verilerini gözden kaçırır.","P29")
# 30
CIZ["P30"]=cizgiG([0,5,10,15,20,25,30,35],[[0,4,8,12,12,8,4,0]],[""],"Dalışın başlamasından sonra geçen süre (dk)","Bulunulan derinlik (m)",ylim=(13,-1),gen=(5.4,2.9))
q("grafik_yorumlama","grafikli","kolay",
"Dalgıç Tuna'nın bileğindeki dalış bilgisayarı, dalış boyunca bulunduğu derinliği kaydediyor. Dalış sonunda bilgisayardaki kayıt grafikteki gibidir.\n\n**Grafiğe göre Tuna'ya etki eden sıvı basıncı hangi zaman aralığında en büyüktür?**",
["15-20 dk arasında","0-5 dk arasında","5-10 dk arasında","30-35 dk arasında"],
[None,"Bu aralıkta Tuna yüzeyden 4 m derinliğe inmektedir; derinlik en küçük değerlerdedir.",
 "Bu aralıkta Tuna 4 m'den 8 m'ye inmektedir; henüz en derin noktaya ulaşmamıştır.",
 "Bu aralıkta Tuna 4 m'den yüzeye çıkmaktadır; basınç azalmaktadır."],
"Grafikte Tuna 15. dakikada 12 m derinliğe ulaşmış ve 20. dakikaya kadar bu derinlikte kalmıştır; dalışın en derin bölümü budur. Sıvı basıncı derinlikle arttığı için Tuna'ya etki eden basınç en çok bu aralıkta büyüktür. Grafikte derinlik ekseni aşağı doğru arttığı için çizginin en alt kısmı en derin noktayı gösterir.","P30")
# 31
q("hata_bulma","bağlam","zor",
"Bir sınav sorusunda öğrencilerden barajlarla ilgili bir açıklama yapmaları isteniyor. Hakan şu cevabı yazıyor: \"Baraj gölündeki su miktarı ne kadar fazlaysa, baraj duvarının dibindeki su basıncı o kadar büyük olur. Bu nedenle yüzey alanı geniş olan göllerin barajları, dar göllerin barajlarından daha kalın yapılmalıdır.\"\n\n**Hakan'ın açıklamasındaki hata hangisidir?**",
["Duvarın dibindeki basıncı belirleyen etkenin su miktarı ya da göl genişliği değil, suyun derinliği olduğunu gözden kaçırması",
 "Baraj duvarının dibinde suyun basınç uyguladığını düşünmesi",
 "Su basıncının baraj duvarına yandan etki ettiğini kabul etmesi",
 "Baraj duvarlarının su basıncına dayanacak biçimde tasarlanması gerektiğini söylemesi"],
[None,"Su, baraj duvarının dibine gerçekten basınç uygular; bu düşünce doğrudur.",
 "Sıvı basıncı her yöne, dolayısıyla duvara yandan da etki eder; bu doğru bir kabuldür.",
 "Duvarların su basıncına dayanacak biçimde tasarlanması doğrudur; hata gerekçededir."],
"Sıvı basıncı sıvının derinliğine ve cinsine bağlıdır; kaptaki ya da göldeki sıvı miktarına ve göl yüzeyinin genişliğine bağlı değildir. Aynı derinlikteki geniş ve dar göllerin baraj duvarlarının dibine etki eden su basıncı eşittir. Hakan'ın asıl hatası su miktarını basıncın nedeni saymasıdır; açıklamasındaki diğer yargılar doğrudur.")
# 32
GEM["P32"]=("""Two panels side by side, school laboratory, side view. Panel 1: a transparent plastic bag filled with water, its top tied closed and held up by a hand at the top; the bag has been pierced with about eight small pin holes all around it (on the left side, right side, front and bottom); thin streams of water spray out from every hole in all directions (left, right, down and diagonally). Panel 2: a round rubber balloon being inflated by a small hand pump; the balloon is growing evenly and round in all directions. No text, no numbers.""",["1","2"])
q("oncullu_cikarim","öncüllü","orta",
"Bilim şenliğinde Elçin, ziyaretçilere çizimdeki iki gösteriyi yapıyor ve gösterilerden çıkarılabilecek sonuçları tartışıyor.\n\nI. Sıvılar bulundukları kabın her yönüne basınç uygular.\nII. Gazlar da sıvılar gibi bulundukları kabın her yönüne basınç uygular.\nIII. Sıvı basıncı yalnızca kabın tabanına doğru etki eder.\n\n**Çizimdeki gösterilerden yukarıdaki sonuçlardan hangileri çıkarılabilir?**",
ONC,["II de çıkarılabilir; balon her yönde eşit biçimde şişmektedir.",None,"III çıkarılamaz; 1. gösteride su yanlardan ve çapraz yönlerden de fışkırmaktadır.","I de çıkarılabilir; delikli torbadan su her yöne fışkırmaktadır."],
"1. gösteride su, torbanın sağındaki, solundaki ve altındaki deliklerin hepsinden fışkırmaktadır; sıvı her yöne basınç uygular, I çıkarılabilir. 2. gösteride balonun her yönde eşit biçimde şişmesi, içindeki havanın balonun her yanına basınç uyguladığını gösterir; II çıkarılabilir. III, 1. gösterideki yan ve çapraz fışkırmalarla çelişir.","P32",sira=True,dogru="I ve II")
# 33
q("dy_dizisi","bağlam","orta",
"Yüzme havuzu görevlisi Tarık, havuzun tabanına bir basınç sensörü yerleştiriyor. Su yüksekliği 2 m iken ilk ölçümü yapıyor. Suyu 1 m kalana kadar boşaltıp ikinci ölçümü alıyor. Son olarak su yüksekliğini 1 m'de tutup suya tuz karıştırıyor ve üçüncü ölçümü yapıyor. Tarık'ın öngörüleri doğru (D) ya da yanlış (Y) olarak değerlendirilecektir:\nI. İkinci ölçümdeki basınç ilk ölçümdekinden küçüktür.\nII. İlk ölçüm, su yüksekliği 2 m olan küçük bir havuzda yapılsaydı daha küçük bir değer bulunurdu.\nIII. Üçüncü ölçümdeki basınç ikinci ölçümdekinden büyüktür.\n\n**Tarık'ın öngörüleri sırasıyla nasıl değerlendirilmelidir?**",
["D, Y, D","D, D, D","Y, Y, D","D, Y, Y"],
[None,"II yanlıştır; su yüksekliği aynıysa havuzun büyüklüğü tabandaki basıncı değiştirmez.",
 "I doğrudur; su yüksekliği 2 m'den 1 m'ye inince sensörün derinliği azalır.",
 "III doğrudur; tuz karıştırılınca suyun yoğunluğu, dolayısıyla aynı derinlikteki basınç artar."],
"Su boşaltılınca sensörün derinliği azalır ve basınç küçülür; I doğrudur. Sıvı basıncı havuzun büyüklüğüne bağlı değildir; 2 m derinlikte küçük havuzda da aynı basınç ölçülür, II yanlıştır. Tuzlu suyun yoğunluğu daha büyük olduğundan aynı derinlikte basınç artar; III doğrudur. D, D, D seçeneği basıncı sıvı miktarına bağlayan yanılgıya dayanır.",kurgu="KG2")

# 34
CIZ["P34"]=sm_tablo(["Vantuzun yapıştırıldığı yer","Koparmak için gereken kuvvet"],[["Laboratuvarın zemini","52 N"],["Laboratuvarın duvarı","51 N"],["Laboratuvarın tavanı","52 N"],["Havası boşaltılmış fanusun içi","2 N"]],[3,2.4],gen=(5.6,2.5),fs=10.5)
T.append(dict(tip="veri_yorumlama",kalip="tablolu",z="orta",g="P34",kurgu="KG18",
 k="Oyuncak fabrikasında çalışan Sevda, aynı vantuzu düzgün ve temiz yüzeylere yapıştırıp dinamometreyle koparıyor. Arkadaşı ise \"Hava yalnız aşağı doğru bastırır; tavandaki vantuz neredeyse kendiliğinden düşer.\" diyor.\n\n**Sevda'nın ölçümlerinden hangi sonuç çıkarılır?**",
 s=["Vantuzu yüzeye hava bastırır ve bu etki her yönde görülür.",
 "Vantuzu yüzeye hava bastırır ve bu etki en çok aşağı doğrudur.",
 "Vantuzu yüzeyde içindeki hava tutar ve etki yöne göre değişir.",
 "Vantuzu yüzeyde kendi lastiği tutar ve havanın etkisi yoktur."],
 cel=[None,
 "Zemindeki 52 N, etkinin en büyüğü sanılmıştır; oysa tavanda da aynı kuvvet ölçülmüştür.",
 "Vantuz bastırılınca içindeki havanın çoğu dışarı çıkar; ölçümler de yöne göre belirgin değişmemiştir.",
 "Lastik fanusta da aynıdır, ama hava boşaltılınca kuvvet 52 N'dan 2 N'a düşmüştür."],
 coz="Zemin, duvar ve tavanda gereken kuvvetler birbirine çok yakındır; demek ki etki yalnız aşağı doğru değildir. Havası boşaltılmış fanusta ise vantuz 2 N ile kopmuştur; vantuzu tutan, dışarıdaki havanın basıncıdır. İki bulgu birlikte açık hava basıncının her yönde etki ettiğini gösterir ve arkadaşının sözünü çürütür.",
 islev="Öğrenci dört yerde ölçülen kuvvetleri yalnız tablodan alır."))
# 35
GEM["P35"]=("""Two panels side by side in a hospital room, side view, two adult patients lying in identical beds with an IV drip line in the left forearm. Panel 1: the IV bag of clear saline hangs very high on a tall pole, far above the patient's arm (about one metre above the arm); in the transparent drip chamber below the bag, many drops are falling quickly (several drops visible in the air at once). Panel 2: the same type of IV bag with the same amount of liquid hangs only slightly above the patient's arm (just a little higher than the bed); in its drip chamber only a single slow drop is visible. Same tubing in both. A nurse stands in panel 2 looking at the drip. No text, no numbers.""",["1. hasta","2. hasta"])
q("neden_sonuc","görselli","zor",
"Hemşire Gül Hanım, aynı serumun iki hastada farklı hızlarda damladığını fark ediyor. Hastaların serum düzenekleri çizimde gösterilmiştir.\n\n**1. hastadaki serumun daha hızlı damlamasının nedeni hangisidir?**",
["1. hastanın serumunun kola göre daha yükseğe asılması",
 "1. hastanın serum şişesinde daha fazla sıvı bulunması",
 "1. hastanın serum hortumunun daha kalın olması",
 "2. hastanın kolundaki basıncın sıfır olması"],
[None,"Kökte ve çizimde iki şişedeki serum miktarı aynıdır; ayrıca sıvı miktarı basıncı belirlemez.",
 "Çizimde iki düzenekte de aynı hortum kullanılmıştır.",
 "Hastanın damarında da bir basınç vardır; 2. hastada serum yine de yavaş akmaktadır, basınç sıfır değildir."],
"Çizimde 1. hastanın serum şişesi koldan çok yükseğe, 2. hastanınki ise koldan biraz yukarıya asılmıştır. İğnenin ucundaki sıvı basıncı, şişedeki sıvı yüzeyi ile iğne arasındaki yükseklik farkına bağlıdır; bu fark 1. hastada çok daha büyük olduğu için serum daha hızlı akar. B seçeneği basıncı sıvı miktarına bağlayan yaygın bir yanılgıdır.","P35",kurgu="KG17",islev="Öğrenci serumların asıldığı yükseklik bilgisini yalnız görselden alır.")
# 36
CIZ["P36"]=kaplar([dict(sekil="dik",h=4,et="1",alt="su",noktalar=[(.5,.3,"K")],**CM),dict(sekil="genis",h=4,sivi="tuzlu su",et="2",alt="tuzlu su",noktalar=[(.5,.3,"L")],**CM),
                   dict(sekil="konik",h=3,sivi="zeytinyağı",et="3",alt="zeytinyağı",noktalar=[(.5,.3,"M")],**CM)],gen=(5.6,2.9),not_="(cetvel: cm)")
q("karsilastirma","görselli","zor",
"Bir gıda kontrol laboratuvarında üç kaba farklı sıvılar konmuş ve kapların tabanına yakın, aynı yükseklikteki K, L ve M noktalarına basınç sensörleri yerleştirilmiştir. Yoğunlukları büyükten küçüğe sıralanırsa tuzlu su, su ve zeytinyağı biçimindedir.\n\n**Sensörlerin ölçtüğü sıvı basınçlarının büyükten küçüğe sıralaması hangisidir?**",
["L > K > M","K > L > M","L > M > K","M > K > L"],
[None,"K ile L aynı derinliktedir; L'deki tuzlu suyun yoğunluğu daha büyük olduğu için L'nin basıncı daha büyüktür.",
 "M'deki zeytinyağı hem daha sığdır hem yoğunluğu sudan küçüktür; basıncı K'den büyük olamaz.",
 "Konik kabın dar ağzı basıncı artırmaz; M en sığ ve en düşük yoğunluklu sıvıdadır."],
"Cetvele göre 1 ve 2. kaplarda sıvı yüksekliği 20 cm, 3. kapta 15 cm'dir; noktalar tabana yakın aynı yüksekliktedir. K ile L aynı derinliktedir ve tuzlu suyun yoğunluğu sudan büyük olduğu için L > K'dir. M'nin bulunduğu zeytinyağı hem daha sığdır hem yoğunluğu sudan küçüktür; bu yüzden M en küçüktür. 2. kabın geniş olması L'nin basıncını belirleyen etken değildir.","P36")
# 37
q("gorus_degerlendirme","bağlam","kolay",
"Ders arasında Tolga, \"Açık hava basıncı bu kadar büyükse neden bizi ezmiyor?\" diye soruyor. Arkadaşları şu cevapları veriyor:\nSevda: \"Vücudumuzdaki sıvıların ve gazların basıncı dışarıdaki açık hava basıncını dengeler.\"\nOğuz: \"Açık hava basıncı yalnızca yere etki eder, insanlara etki etmez.\"\nMine: \"Hava çok hafif olduğu için açık hava basıncı aslında yoktur.\"\n\n**Hangi öğrencinin cevabı doğrudur?**",
["Yalnız Sevda","Yalnız Oğuz","Sevda ve Mine","Oğuz ve Mine"],
[None,"Açık hava basıncı her yöne ve bütün yüzeylere, dolayısıyla insanlara da etki eder.",
 "Havanın ağırlığı vardır ve açık hava basıncı oluşturur; vakumla ezilen kutu bunu gösterir.",
 "İki cevap da yanlıştır: açık hava basıncı vardır ve insanlara da etki eder."],
"Açık hava basıncı Dünya'yı saran havanın ağırlığından kaynaklanır ve vücudumuza her yönden etki eder. Bizi ezmemesinin nedeni, vücudumuzdaki sıvıların ve gazların da dışarıya doğru basınç uygulayarak bu basıncı dengelemesidir; Sevda haklıdır. Oğuz basıncın yalnız yere etki ettiğini, Mine ise hiç olmadığını sanarak yanılmıştır.")
# 38
GEM["P38"]=("""One panel: laboratory materials neatly laid out on a white bench, seen from slightly above. Left: a U-shaped glass tube manometer mounted on a small wooden stand, half filled with red liquid, its left arm connected by a long transparent rubber hose to a small funnel whose wide mouth is covered with a stretched thin rubber membrane (the probe). Middle: two identical tall transparent glass beakers, both empty. Right: a jug of water, a packet of table salt with a spoon, and a 30-centimetre ruler. Nothing else. No people, no text, no numbers, no readable scale markings.""",[])
q("deney_tasarimi","görselli","zor",
"Laboratuvar dersinde Cansu'ya çizimdeki malzemeler veriliyor ve \"Sıvının yoğunluğu sıvı basıncını etkiler mi?\" sorusunu araştırması isteniyor. Tuz suda çözündüğünde oluşan tuzlu suyun yoğunluğu sudan büyüktür.\n\n**Cansu'nun bu malzemelerle yapması gereken en uygun deney hangisidir?**",
["Beherlerden birine su, diğerine aynı yüksekliğe kadar tuzlu su koyup sondayı ikisinde de aynı derinliğe indirerek manometredeki seviye farklarını karşılaştırmak",
 "Beherlerin ikisine de su koyup sondayı birinde sığa, diğerinde derine indirerek seviye farklarını karşılaştırmak",
 "Beherlerden birine su, diğerine tuzlu su koyup sondayı tuzlu suda daha derine indirerek seviye farklarını karşılaştırmak",
 "Beherlerden birine az, diğerine çok tuzlu su koyup sondayı ikisinde de aynı derinliğe indirerek manometredeki sıvının rengini gözlemek"],
[None,"Bu düzenekte sıvının cinsi değişmez; derinliğin etkisi incelenir.",
 "Hem sıvının cinsi hem sondanın derinliği değiştiği için farkın nedeni ayırt edilemez.",
 "Manometredeki sıvının rengi basınç hakkında bilgi vermez; ölçülmesi gereken seviye farkıdır."],
"Yoğunluğun etkisini incelemek için sıvının cinsi değiştirilmeli, sondanın derinliği aynı tutulmalıdır. Çizimdeki özdeş beherlerden birine su, diğerine tuzlu su konur ve sonda ikisinde de aynı derinliğe indirilir; manometredeki seviye farkları karşılaştırılır. C seçeneği en güçlü çeldiricidir; iki sıvıyı kullanır ama derinliği de değiştirdiği için sonucu yorumlanamaz hâle getirir.","P38")
# 39
CIZ["P39"]=cubukG(["5","10","15","20"],[40,57,69,80],"10 saniyede akan su (mL)",renk="#4fc3f7",xl="Deliğin su yüzeyinden derinliği (cm)",ylim=(0,92))
q("grafik_yorumlama","grafikli","orta",
"Bir tesisatçı çırağı, yüksek bir su kabının yan yüzüne açtığı aynı büyüklükteki deliklerden 10 saniyede akan suyu ölçüyor. Ölçüm sırasında kaptaki su yüksekliğini sabit tutuyor.\n\n**Grafikteki sonuçlara göre aşağıdaki yorumlardan hangisi doğrudur?**",
["Delik derinleştikçe akan su miktarı artar; bu, sıvı basıncının derinlikle arttığını gösterir.",
 "Delik derinliği iki katına çıkınca akan su miktarı da tam iki katına çıkar.",
 "Delik derinleştikçe akan su miktarı azalır; çünkü derinde su daha yavaş hareket eder.",
 "Akan su miktarı deliğin derinliğine bağlı değildir; farklar ölçüm hatasından kaynaklanır."],
[None,"5 cm'den 10 cm'ye çıkınca akan su 40 mL'den 57 mL'ye çıkmıştır; artış iki kat değildir.",
 "Grafikte akan su miktarı derinlikle 40 mL'den 80 mL'ye artmıştır; azalmamıştır.",
 "Değerler düzenli biçimde artmaktadır; bu tutarlı artış ölçüm hatasıyla açıklanamaz."],
"Grafikte deliğin derinliği 5, 10, 15 ve 20 cm iken 10 saniyede akan su sırasıyla 40, 57, 69 ve 80 mL'dir; derinlik arttıkça akan su düzenli biçimde artmaktadır. Delikler aynı büyüklükte olduğuna göre bu artış, derin deliklerde sıvı basıncının daha büyük olmasından kaynaklanır. B seçeneği güçlü bir çeldiricidir: artış vardır ama derinlik iki katına çıkınca akan su iki katına çıkmamaktadır.","P39")
# 40
q("olumsuz_kok","uzun şıklı","orta",
"Belgesel yapımcısı Aslı, bir gölde batık bir köyü çekmek için kamerasını koruyucu bir kutuya koyacak. Çekimden önce, kutunun suyun basıncına dayanıp dayanamayacağına karar vermek için bilgi topluyor.\n\n**Aslı'nın bu kararı verirken aşağıdaki bilgilerden hangisine ihtiyacı <u>yoktur</u>?**",
["Gölün yüzeyinin kapladığı alana",
 "Kameranın indirileceği derinliğe",
 "Göldeki suyun yoğunluğuna",
 "Kutunun dayanabildiği en büyük basınca"],
[None,"Derinlik arttıkça kutuya etki eden sıvı basıncı artar; bu bilgi gereklidir.",
 "Aynı derinlikte yoğunluğu büyük olan su daha büyük basınç uygular; bu bilgi gereklidir.",
 "Suyun basıncı, kutunun dayanabildiği değerle karşılaştırılmadan karar verilemez."],
"Kutuya etki eden sıvı basıncını derinlik ve suyun yoğunluğu belirler. Aslı bu ikisiyle basıncı öngörür, sonra kutunun dayanabildiği en büyük basınçla karşılaştırır. Gölün geniş ya da dar olması aynı derinlikteki basıncı değiştirmez; bu bilgi gereksizdir. Alanı gerekli sanan öğrenci, büyük göllerde basıncın daha büyük olduğunu düşünmektedir.",kurgu="KG9")

# 41
GEM["P41"]=("""Four separate small panels in a single row, each a close-up of a nurse's gloved hands with a plastic syringe and a small glass medicine vial with a rubber cap, side view. The panels are deliberately shown in a MIXED order. Panel 1: the needle is inside the upside-down vial and the hand is pulling the plunger back; liquid is entering the syringe barrel, which is about half full. Panel 2: the syringe is completely full of liquid and the needle has been pulled out of the vial; a drop at the needle tip. Panel 3: an empty syringe with the plunger pushed all the way in, needle cap removed, held next to the closed vial (not yet inserted). Panel 4: the needle has just been pushed through the rubber cap of the upside-down vial; the plunger is still fully pushed in and the syringe barrel is empty. No text, no numbers.""",["K","L","M","N"])
q("surec_siralama","görselli","zor",
"Sağlık meslek lisesi öğrencisi İrem, enjektörle ilaç çekme aşamalarını fotoğraflıyor; ancak fotoğrafları panoya karışık sırayla asıyor.\n\n**Fotoğraflardaki aşamaların doğru sıralaması hangisidir?**",
["M, N, K, L","N, M, K, L","M, K, N, L","K, M, N, L"],
[None,"İğne şişeye batırılmadan önce enjektörün pistonu sonuna kadar itilmiş olmalıdır; M, N'den önce gelir.",
 "Piston, iğne şişeye batırıldıktan sonra geri çekilebilir; K, N'den sonra gelir.",
 "İlaç çekilebilmesi için önce pistonun ileri itilmesi ve iğnenin şişeye girmesi gerekir; K ilk aşama olamaz."],
"İlaç çekmeye başlamadan önce piston sonuna kadar itilir ve enjektör boşaltılır (M). İğne şişenin lastik kapağına batırılır (N). Piston geri çekilince enjektörün içindeki basınç azalır ve şişedeki ilaç enjektöre dolar (K). Enjektör dolunca iğne şişeden çıkarılır (L). K'yi N'den önce koyan sıralamalar, iğne şişeye girmeden ilacın çekilebileceğini varsayar.","P41",sira=True,dogru="M, N, K, L")
# 42
GEM["P70"]=("""Two panels side by side, same scale, each showing an identical clear empty plastic water bottle with its cap tightly screwed on, standing on a flat stone, straight side view. Panel 1: high mountain pasture with snowy peaks far below eye level in the background; the bottle has its full normal round shape with smooth, straight walls. Panel 2: a sandy seaside with calm sea in the background, the same bottle still tightly capped, its side walls visibly buckled and pushed inward, clearly dented. The bottle contains no liquid. Weather looks similar in both panels. No hands, no people, no arrows, no gauges, no text, no numbers, no letters.""",["Yayla","Sahil"])
q("hipotez_sinama","görselli","zor",
"Yaylada piknik yapan Barış, içinde yalnız hava bulunan plastik şişenin kapağını orada sıkıca kapatıyor. Sahile indiğinde şişeye yeniden bakıyor. İki yerde hava sıcaklığı aynıdır ve şişe hiç açılmamıştır. Barış \"Deniz seviyesine inildikçe açık hava basıncı artar.\" hipotezini kuruyor.\n\n**Şişedeki değişim bu hipotezi nasıl etkiler?**",
["Destekler; sahilde dışarıdaki havanın basıncı, şişedeki havanınkinden büyüktür.",
 "Çürütür; sahilde dışarıdaki havanın basıncı, şişedeki havanınkinden küçüktür.",
 "Destekler; sahile inerken şişedeki havanın bir bölümü dışarı kaçmıştır.",
 "Çürütür; kapalı şişeye dışarıdaki havanın basıncı etki edemez."],
[None,"Dışarıdaki basınç küçük olsaydı şişenin yan yüzleri içe değil dışa doğru zorlanırdı.",
 "Şişenin kapağı sıkıca kapalıdır ve hiç açılmamıştır; içindeki hava miktarı değişmemiştir.",
 "Açık hava basıncı kapalı cisimlere de her yönden etki eder; şişenin biçim değiştirmesi bunu gösterir."],
"Şişe yaylada kapatıldığında içindeki havanın basıncı oradaki açık hava basıncına eşittir. Sahilde şişenin yan yüzleri içe doğru çökmüştür; demek ki dışarıdan etki eden basınç içeridekinden büyüktür. Kapak açılmadığı ve sıcaklık değişmediği için fark, sahildeki açık hava basıncının yayladakinden büyük olmasıyla açıklanır; gözlem hipotezi destekler.","P70",kurgu="KG18",islev="Öğrenci şişenin yaylada ve sahildeki biçimi bilgisini yalnız görselden alır.")

# 43
CIZ["P43"]=kaplar([dict(sekil="dik",h=4,et="1",alt="su",**CM),dict(sekil="konik",h=4,et="2",alt="su",**CM),dict(sekil="ters",h=4,et="3",alt="su",**CM),
                   dict(sekil="ters",h=4,sivi="zeytinyağı",et="4",alt="zeytinyağı",**CM),dict(sekil="genis",h=3,et="5",alt="su",**CM)],gen=(6,2.6),cetvel="ilk",ara=.9,not_="(cetvel: cm; bütün kaplar aynı zemindedir)")
q("deney_tasarimi","görselli","orta",
"Fen öğretmeni Kemal Bey, sıvı basıncının kabın biçimine bağlı olmadığını göstermek için tabanlarına basınç sensörü takılmış beş kaptan üçünü seçecek. Kaplar ve içlerindeki sıvılar çizimde gösterilmiştir.\n\n**Kemal Bey'in amacına uygun olarak seçmesi gereken üç kap hangileridir?**",
["1, 2 ve 3","1, 3 ve 5","2, 3 ve 4","1, 4 ve 5"],
[None,"5. kaptaki su 15 cm yüksekliktedir; derinlik farklı olduğu için kabın biçiminin etkisi ayrılamaz.",
 "4. kapta zeytinyağı vardır; sıvının cinsi değiştiği için biçimin etkisi tek başına görülemez.",
 "Bu üç kapta hem sıvının cinsi hem sıvı yüksekliği farklıdır."],
"Kabın biçiminin etkisini göstermek için sıvının cinsi ve yüksekliği aynı, kapların biçimi farklı olmalıdır. Cetvele göre 1, 2 ve 3. kaplarda su 20 cm yüksekliktedir ve kapların biçimleri farklıdır. 4. kapta zeytinyağı, 5. kapta 15 cm su vardır. Bu üç kaptaki sensörler eşit basınç ölçtüğünde basıncın kabın biçimine bağlı olmadığı görülür.","P43")
# 44
GEM["P44"]=("""One scene inside an unfinished room under construction, front view. A builder holds one end of a long transparent plastic hose filled with blue-tinted water against the LEFT wall; his helper holds the other end against the RIGHT wall across the room. The hose sags down in the middle, lying on the floor, but the water surface at both open ends is at exactly the same height; both men are drawing a short pencil mark on the walls exactly at the water surface. A faint dotted horizontal guide line connects the two water surfaces across the room. A bucket and tools on the floor. No text, no numbers.""",[])
q("neden_sonuc","görselli","kolay",
"Bir inşaat ustası, odanın karşılıklı iki duvarına aynı yükseklikte işaret koymak için içi su dolu şeffaf bir hortum kullanıyor. Hortumun ortası yerde dursa da iki uçtaki su yüzeylerinin aynı yükseklikte kaldığını görüyor.\n\n**Hortumun iki ucundaki su yüzeylerinin aynı yükseklikte olmasının nedeni hangisidir?**",
["Birbirine bağlı kaplardaki aynı sıvının serbest yüzeylerinin aynı yükseklikte durması",
 "Hortumun ortasının yerde durması nedeniyle suyun ağırlığının ortadan kalkması",
 "Hortumun uçlarını tutan kişilerin aynı boyda olması",
 "Suyun yalnızca yukarı doğru basınç uygulaması"],
[None,"Suyun ağırlığı ortadan kalkmaz; hortumun ortası yerde dursa da su yüzeyleri dengeye gelir.",
 "Su yüzeylerinin yüksekliği hortumu tutan kişilerin boyuna bağlı değildir.",
 "Su her yöne basınç uygular; yalnız yukarı doğru basınç uygulamaz."],
"Hortum, iki ucu açık ve tabanı birbirine bağlı bir bileşik kap gibi davranır. Aynı sıvının serbest yüzeyleri, iki uçta da aynı yükseklikte olduğunda hortumun en alt noktasında iki yandan gelen sıvı basınçları eşitlenir ve su durur. Usta bu ilkeyi kullanarak iki duvara aynı yükseklikte işaret koyar.","P44")
# 45
CIZ["P45"]=delikli([dict(h=5.4,delikler=[(1.2,"K")])],gen=(3.0,3.0))
q("varsayim","görselli","zor",
"Gizem, ağzı açık bir pet şişenin alt kısmına tek bir delik açıp şişeyi suyla dolduruyor; delikten su fışkırıyor. Ardından şişenin kapağını sıkıca kapatmayı düşünüyor.\n\n**Gizem şişenin kapağını sıkıca kapatsaydı deliğe ne olurdu?**",
["Kısa süre sonra delikten su akışı dururdu; dışarıdaki açık hava basıncı suyun çıkmasını engellerdi.",
 "Delikten su daha uzağa fışkırırdı; kapak suyu aşağı doğru iterdi.",
 "Su akışı değişmezdi; çünkü suyun çıkışı yalnızca derinliğe bağlıdır.",
 "Delikten içeri hava girer ve su şişenin ağzından dışarı taşardı."],
[None,"Kapak suya basınç uygulamaz; tersine, içeri hava girmediği için şişedeki havanın basıncı azalır.",
 "Kapak kapanınca suyun üstündeki havanın basıncı azalır; akış derinliğin yanında bu basınca da bağlıdır.",
 "Kapak kapalıyken şişenin ağzından su çıkamaz; beklenen sonuç taşma değil, delikteki akışın durmasıdır."],
"Kapak açıkken suyun yüzeyine açık hava basıncı etki eder ve su derinliğin oluşturduğu basınçla delikten fışkırır. Kapak kapatılınca su aktıkça şişede kalan hava genişler ve basıncı azalır; bir süre sonra delikteki su, dışarıdaki açık hava basıncını yenemez ve akış durur. C seçeneği, şişedeki havanın basıncının akışa etkisini gözden kaçıran öğrencinin seçimidir.","P45")
# 46
CIZ["P72"]=tabloG(["Sondanın tabana uzaklığı (cm)","Seviye farkı (cm)"],[["5","15"],["10","12"],["20","6"],["25","3"]],gen=(4.6,2.3))
q("deney_yorumlama","tablolu","zor",
"Mustafa, su yüksekliği 30 cm olan bir kapta U borulu manometrenin sondasını farklı yerlere yerleştiriyor. Kabın dibine cetvel dayadığı için her ölçümde sondanın su yüzeyine değil, tabana uzaklığını yazıyor.\n\n**Mustafa sondayı tabandan 15 cm yukarıda tutsaydı manometrede kaç cm seviye farkı okurdu?**",
["6","9","12","18"],
["Sonda tabandan 20 cm yukarıdayken okunan değerdir; 15 cm'de sonda daha derindedir.",None,
 "Sonda tabandan 10 cm yukarıdayken okunan değerdir; 15 cm'de sonda daha yüzeye yakındır.",
 "Tabana uzaklık arttıkça farkın büyüdüğü sanılıp 5 cm'deki 15 değerine 3 eklenmiştir."],
"Su yüksekliği 30 cm olduğundan tabandan 25, 20, 10 ve 5 cm yukarıdaki noktaların derinlikleri 5, 10, 20 ve 25 cm'dir. Derinlik her 5 cm arttığında seviye farkı 3 cm artmaktadır. Tabandan 15 cm yukarıdaki noktanın derinliği 30 − 15 = 15 cm'dir; seviye farkı 3 × 3 = 9 cm olur. 18 cevabı, tabana uzaklığı derinlik sanan öğrencinin seçimidir.","P72",sira=True,dogru="9",kurgu="KG14",islev="Öğrenci sondanın yeri ve seviye farkı bilgisini yalnız görselden alır.")

# 47
CIZ["P47"]=kartlar([("1","Sıvı basıncı derinlik arttıkça artar."),("2","Aynı derinlikte yoğunluğu büyük sıvının basıncı daha büyüktür."),
 ("3","Sıvı basıncı kaptaki sıvı miktarı arttıkça artar."),("4","Sıvılar bulundukları kabın her yönüne basınç uygular.")],n=27,renk=("#fff8e1","#f57f17"))
q("hata_bulma","görselli","kolay",
"Selin, sıvı basıncı konusunda öğrendiklerini not kartlarına yazıyor. Öğretmeni kartlardan birinde bilimsel bir hata olduğunu söylüyor.\n\n**Selin'in hatalı kartı hangisidir?**",
["3","1","2","4"],
[None,"Derinlik arttıkça üstteki sıvı sütunu yükselir ve basınç artar; bu kart doğrudur.",
 "Aynı derinlikte yoğunluğu büyük olan sıvının basıncı büyüktür; bu kart doğrudur.",
 "Sıvılar kabın tabanına ve yan yüzeylerine, yani her yöne basınç uygular; bu kart doğrudur."],
"Sıvı basıncı derinliğe ve sıvının yoğunluğuna bağlıdır; sıvı her yöne basınç uygular. 1, 2 ve 4. kartlar bu bilgilerle uyumludur. 3. karttaki ifade yanlıştır: aynı derinlikte geniş bir kapta dar bir kaba göre çok daha fazla su bulunsa da basınç eşittir; sıvı basıncı sıvı miktarına bağlı değildir.","P47")
# 48
q("oncullu_cikarim","öncüllü","kolay",
"Aşçı Melek, yiyecekleri el pompalı bir saklama kabına koyuyor. Kapağı kapatıp pompayla kabın içindeki havanın bir bölümünü çıkarınca kapağı eliyle açamıyor. Kapaktaki düğmeye basıp içeri hava girmesini sağlayınca kapak kolayca açılıyor. Melek üç yargı yazıyor:\n\nI. Pompa kullanılınca kabın içindeki havanın basıncı azalır.\nII. Kapağı kaba bastıran, dışarıdaki açık hava basıncıdır.\nIII. İçeri hava girince iç ve dış basınç arasındaki fark büyür.\n\n**Melek'in yargılarından hangileri doğrudur?**",
ONC,["II de doğrudur; içerideki basınç azalınca dışarıdaki hava kapağı kaba doğru iter.",None,"III yanlıştır; içeri giren hava iç basıncı artırır ve fark ortadan kalkar.","I de doğrudur; kaptan hava çıkarılınca içerideki havanın basıncı düşer."],
"Pompa kaptan hava çıkardığı için içerideki basınç azalır; I doğrudur. Dışarıdaki açık hava basıncı artık içeridekinden büyüktür ve kapağı kaba bastırır; II doğrudur. Düğmeye basılınca giren hava iç basıncı dış basınca eşitler; fark büyümez, ortadan kalkar ve kapak kolay açılır. Bu yüzden III yanlıştır.",sira=True,dogru="I ve II",kurgu="KG17")

# 49
CIZ["P49"]=cizgiG([0,10,20,30],[[0,3,6,9],[0,2,4,6]],["K sıvısı","L sıvısı"],"Derinlik (cm)","Basınç (birim)",ylim=(0,10),deger=(0,1))
q("dy_dizisi","grafikli","zor",
"İki farklı sıvının basınç-derinlik grafiğini inceleyen Mehmet, defterine şu üç yargıyı yazıyor:\nI. Aynı derinlikte L sıvısının basıncı K sıvısınınkinden büyüktür.\nII. K sıvısının yoğunluğu L sıvısınınkinden büyüktür.\nIII. Derinlik 10 cm arttığında iki sıvıdaki basınç eşit miktarda artar.\n\n**Mehmet'in yargıları doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?**",
["Y, D, Y","D, Y, D","Y, D, D","D, D, Y"],
[None,"Grafikte her derinlikte K'nin çizgisi L'ninkinin üstündedir; I yanlış, II doğrudur.",
 "Her 10 cm'de basınç K'de 3, L'de 2 birim artar; artışlar eşit olmadığından III yanlıştır.",
 "Aynı derinlikte K'nin basıncı daha büyüktür; I yanlıştır. Yalnız II ve III doğru değerlendirilmiştir."],
"Grafikte örneğin 20 cm'de K'nin basıncı 6, L'ninki 4 birimdir; aynı derinlikte K'nin basıncı büyüktür, I yanlıştır. Aynı derinlikte basıncı büyük olan sıvının yoğunluğu da büyüktür; II doğrudur. Derinlik her 10 cm arttığında basınç K'de 3, L'de 2 birim artar; III yanlıştır. D, Y, D seçeneği iki sıvının çizgilerini karıştıran öğrencinin seçimidir.","P49",sira=True,dogru="Y, D, Y",kurgu="KG3",islev="Öğrenci iki sıvının basınç değerleri bilgisini yalnız görselden alır.")
# 50
GEM["P50"]=("""Side-view cut-away drawing of a five-storey apartment building. On the flat roof stands a large cylindrical water tank, cut away to show it is about three quarters full of blue water. A single vertical pipe runs from the bottom of the tank straight down through all floors. On every floor a kitchen tap is connected to the pipe, and each tap is running: on the top (fifth) floor the stream of water is weak and thin, falling almost straight down; on each lower floor the stream is a little stronger; on the ground floor the stream is strong and thick, shooting out further. A woman stands at the ground floor tap and a man at the fifth floor tap. No text, no numbers.""",[])
q("gorus_degerlendirme","görselli","kolay",
"Beş katlı bir apartmanda su, çatıdaki depodan tek bir boruyla dairelere iniyor. Apartman toplantısında daire sakinleri musluklardaki suyun akışını konuşuyor:\nAysel Hanım (zemin kat): \"Bizim musluktan su daha güçlü akıyor; çünkü depodaki su yüzeyi ile musluğumuz arasındaki yükseklik farkı en fazla.\"\nRıza Bey (en üst kat): \"Depo bize en yakın olduğu için bizim musluktaki su basıncı en büyük olmalı.\"\nNecla Hanım (3. kat): \"Depodaki su azaldıkça bütün katlardaki musluklarda akış biraz zayıflar.\"\n\n**Çizime göre hangi sakinlerin görüşü doğrudur?**",
["Aysel Hanım ve Necla Hanım","Yalnız Rıza Bey","Aysel Hanım ve Rıza Bey","Yalnız Necla Hanım"],
[None,"Çizimde en üst kattaki su en zayıf akmaktadır; depoya yakın olmak basıncı artırmaz, azaltır.",
 "Rıza Bey'in görüşü çizimle çelişir; en üst kattaki musluk depoya en yakın olduğu için basıncı en küçüktür.",
 "Aysel Hanım'ın görüşü de doğrudur; zemin kattaki su en güçlü akmaktadır."],
"Musluktaki su basıncı, depodaki su yüzeyi ile musluk arasındaki yükseklik farkına bağlıdır. Çizimde zemin kattaki musluk bu farkın en büyük olduğu yerdedir ve su en güçlü orada akar; Aysel Hanım haklıdır. Depodaki su azaldıkça su yüzeyi alçalır ve her katta bu fark küçülür, bu yüzden Necla Hanım da haklıdır. Rıza Bey, depoya yakınlığı basıncın artması sanmıştır.","P50")

# ===================== OYSS =====================
# O1 — deney tasarlatan
GEM["P51"]=("""One panel: materials laid out neatly on a white school bench, seen from slightly above. Left: one tall empty transparent 2-litre plastic bottle with its top cut off. Next to it: a thick iron nail, a small candle with a box of matches (for heating the nail), and a roll of opaque electrical tape. Middle: a 30-centimetre ruler and a marker pen. Right: a large jug of water and an empty plastic basin/tray. Nothing else. No people, no text, no numbers, no readable markings.""",[])
o("deney_tasarimi","orta",
"Ortaokul öğrencisi Doruk, \"Derinlik arttıkça sıvı basıncı artar.\" tahminini çizimdeki malzemelerle test edecek. Öğretmeni, çivinin ısıtılıp şişeyi delmek için kullanılabileceğini ve bu işi öğretmen gözetiminde yapması gerektiğini söylüyor.",
[("Doruk'un deneyinde bağımsız ve bağımlı değişkenler ile sabit tutulması gereken iki değişkeni yazınız.","Bağımsız: deliğin su yüzeyinden derinliği (deliklerin şişedeki yüksekliği). Bağımlı: deliklerden fışkıran suyun yere düştüğü yatay uzaklık (şişe yüksek bir taburenin üzerindeyken). Sabit: deliklerin büyüklüğü, şişedeki su yüksekliği (şişenin sürekli dolu tutulması), suyun cinsi.",3,
  "Bağımsız değişkeni derinlik/delik yüksekliği olarak yazan 1 puan; bağımlı değişkeni fışkırma uzaklığı olarak yazan 1 puan; sabit tutulacak iki değişkeni (ör. delik büyüklüğü, su yüksekliği) yazan 1 puan alır. Tek sabit değişken yazana bu son puan verilmez."),
 ("Deneyin adımlarını sırasıyla yazınız.","1) Şişenin yan yüzüne aynı büyüklükte, farklı yüksekliklerde üç delik açmak ve bantla kapatmak. 2) Şişeyi yüksek bir taburenin kenarına koyup tepsiyi yere yerleştirmek ve şişeyi ağzına kadar suyla doldurmak. 3) Bantları aynı anda açıp suların yere düştüğü uzaklıkları cetvelle ölçmek. 4) Ölçümleri tabloya yazıp karşılaştırmak.",3,
  "Delik açma, doldurma ve ölçme adımlarını doğru sıralayıp deliklerin aynı büyüklükte olduğunu, şişenin yüksek bir yere konacağını ya da bantların aynı anda açılacağını belirtmeyen cevap 2 puan; yalnızca \"delik açıp suya bakarım\" düzeyinde kalan cevap 1 puan."),
 ("Tahminin doğru çıkması için hangi sonucun gözlenmesi gerektiğini yazınız.","En alttaki (en derindeki) delikten çıkan suyun en uzağa, en üstteki delikten çıkan suyun en yakına düşmesi gerekir.",2,
  "Derin delikteki suyun daha uzağa gideceğini yazıp deliklerin sıralamasını vermeyen cevap 1 puan.")],"P51")
# O2
CIZ["P52"]=manometreler([dict(d=1.5,et="1",alt="su",k=.6),dict(d=3,et="2",alt="su",k=.6),dict(d=3,et="3",alt="zeytinyağı",sivi="zeytinyağı",k=.55)],gen=(6,3.1))
o("deney_yorumlama","orta",
"Bir fen laboratuvarında aynı U borulu manometreyle üç ölçüm yapılmış ve düzenekler çizimdeki gibi çizilmiştir. Manometrelerin kollarındaki seviye farkı, sondaya etki eden sıvı basıncını gösterir.",
[("1 ve 2. düzenekleri karşılaştırarak hangi değişkenin sıvı basıncına etkisi hakkında ne söylenebileceğini yazınız.","İki düzenekte de su vardır, değişen sondanın derinliğidir; derinlik artınca (2. düzenek) seviye farkı artmıştır. Derinlik arttıkça sıvı basıncı artar.",2,
  "Derinliğin etkisini doğru söyleyip iki düzenekte sıvının aynı olduğunu belirtmeyen cevap 1 puan."),
 ("2 ve 3. düzeneklerdeki seviye farkları neden farklıdır? Açıklayınız.","Sondalar aynı derinliktedir; 2'de su, 3'te zeytinyağı vardır. Zeytinyağının yoğunluğu sudan küçük olduğu için aynı derinlikteki basıncı daha küçüktür ve seviye farkı az çıkar.",2,
  "Farkı sıvının cinsine bağlayıp yoğunluk karşılaştırmasını yapmayan cevap 1 puan."),
 ("1. düzenekteki sondanın derinliği değiştirilmeden kaptaki su, aynı yükseklikte tuzlu suyla değiştirilseydi manometredeki seviye farkı nasıl değişirdi? Gerekçesiyle yazınız.","Artardı; tuzlu suyun yoğunluğu sudan büyüktür, aynı derinlikte daha büyük basınç oluşturur.",2,
  "\"Artardı\" deyip yoğunluğu gerekçe göstermeyen cevap 1 puan.")],"P52")
# O3
CIZ["P53"]=cizgiG([0,10,20,30,40],[[0,1,2,3,4],[0,1.3,2.6,3.9,5.2]],["1. sıvı","2. sıvı"],"Derinlik (cm)","Sensörün ölçtüğü basınç (kPa)",ylim=(0,6),deger=(1,))
o("grafik_yorumlama","zor",
"Bir öğrenci, birinin saf su, diğerinin derişik şekerli su olduğunu bildiği iki sıvının etiketlerini karıştırıyor. Basınç sensörüyle iki sıvıda farklı derinliklerde ölçüm yapıp grafiği çiziyor. Şekerli suyun yoğunluğu saf suyunkinden büyüktür.",
[("Şekerli su olan sıvıyı bulunuz ve grafikten bir veriyle gerekçelendiriniz.","2. sıvı; örneğin 20 cm'de 2. sıvı 2,6 kPa, 1. sıvı 2 kPa basınç oluşturmuştur. Aynı derinlikte basıncı büyük olan sıvının yoğunluğu büyüktür.",2,
  "2. sıvıyı seçip grafikten değer okumadan yalnız \"çizgisi daha yukarıda\" diyen cevap 1 puan."),
 ("1. sıvıda 26 cm derinlikteki basınca eşit basınç, 2. sıvıda yaklaşık kaç cm derinlikte oluşacağını grafikten yararlanarak bulunuz.","Yaklaşık 20 cm; 1. sıvıda basınç her 10 cm'de 1 kPa arttığından 26 cm'de yaklaşık 2,6 kPa'dır. 2. sıvıda 2,6 kPa 20 cm derinliğe karşılık gelir.",3,
  "1. sıvıdaki 2,6 kPa değerini doğru bulup 2. sıvıda karşılık gelen derinliği yanlış okuyan cevap 2 puan; iki sıvıda aynı derinlik (26 cm) diyen cevap 0 puan, yalnız grafiğin artan olduğunu söyleyen cevap 1 puan."),
 ("Bu iki sıvının etiketlerini ayırt etmek için sıvı basıncı dışında kullanılabilecek bir yöntem yazınız.","Eşit hacimdeki iki sıvıyı tartmak (kütlesi büyük olan şekerli sudur) ya da aynı yumurtayı iki sıvıya bırakıp hangisinde daha çok yüzdüğüne bakmak.",2,
  "Yöntem yazıp hangi sonucun hangi sıvıyı göstereceğini belirtmeyen cevap 1 puan.")],"P53")
# O4
GEM["P54"]=("""Side-view cut-away of a deep sea, textbook style, the water surface a straight line at the top. Three objects at increasing depth from top to bottom: near the surface, a snorkeller with only a mask; in the middle depth, a scuba diver with a tank; very deep near the dark sea floor, a small round yellow research submarine with a very thick round hull and small round windows. Near the submarine, a crushed empty plastic water bottle drifts (squeezed inward from all sides). The water gets gradually darker blue with depth. No text, no numbers, no scale.""",[])
o("neden_sonuc","orta",
"Bir belgeselde, denizin farklı derinliklerinde bulunan dalgıçlar, bir araştırma denizaltısı ve suya düşmüş boş bir pet şişe çizimdeki gibi gösteriliyor.",
[("Denizin dibine yakın bölgedeki pet şişenin her yönden ezilmiş olmasının nedenini açıklayınız.","Derinlik arttıkça sıvı basıncı artar; dipteki büyük su basıncı şişeye her yönden etki ederek onu içeri doğru ezmiştir.",2,
  "Basıncın derinlikle arttığını yazıp ezilmenin her yönden olmasını açıklamayan cevap 1 puan."),
 ("Araştırma denizaltısının gövdesinin kalın ve yuvarlak yapılmasını sıvı basıncıyla ilişkilendiriniz.","Çok derinde suyun basıncı çok büyüktür ve gövdeye her yönden etki eder; kalın gövde bu basınca dayanır, yuvarlak biçim basıncın gövdeye her yönden eşit dağılmasına yardım eder.",2,
  "Gövdenin büyük basınca dayanmak için kalın olduğunu yazıp basıncın her yönden etkisinden söz etmeyen cevap 1 puan."),
 ("Şnorkelle yüzen kişi dalgıcın derinliğine yalnızca maskeyle inmeye çalışsaydı ne hissedebilirdi? Nedeniyle yazınız.","Kulaklarında ağrı ve göğsünde baskı hissedebilirdi; derinlik arttıkça kulak zarına ve vücuduna etki eden su basıncı artar.",2,
  "Hissedilecek etkiyi yazıp nedenini derinlikle artan basınca bağlamayan cevap 1 puan.")],"P54")
# O5
CIZ["P55"]=tabloG(["Deneme","Sıvı","Kabın şekli","Sondanın derinliği (cm)","Seviye farkı (cm)"],
 [["1","su","dar","10","6"],["2","tuzlu su","geniş","10","7"],["3","su","geniş","15","9"]],gen=(5.8,1.9))
o("hata_bulma","zor",
"Leyla, \"Kabın şekli sıvı basıncını etkiler mi?\" sorusunu araştırıyor. Yaptığı ölçümleri çizelgeye yazıp dar ve geniş kaplarda farklı sonuçlar bulunca \"Kabın şekli sıvı basıncını etkiler.\" sonucuna varıyor.",
[("Leyla'nın amacına göre çizelgede hatalı kurulan denemeleri bulunuz ve her birinin hatasını yazınız.","2. deneme: sıvı olarak tuzlu su kullanılmıştır, sıvının cinsi değişmiştir. 3. deneme: sonda 15 cm derinliğe indirilmiştir, derinlik değişmiştir.",3,
  "İki hatalı denemeyi de bulup yalnız birinin hatasını doğru açıklayan cevap 2 puan; yalnız bir hatalı denemeyi hatasıyla birlikte yazan cevap 1 puan."),
 ("Leyla'nın deneyi doğru biçimde nasıl yapması gerektiğini yazınız.","Dar ve geniş (ve farklı biçimli) kaplara aynı sıvıyı (su) koyup sondayı hepsinde aynı derinliğe (ör. 10 cm) indirerek seviye farklarını karşılaştırmalıdır.",2,
  "Sıvının ya da derinliğin sabit tutulmasından yalnız birini belirten cevap 1 puan."),
 ("Deney doğru yapılsaydı ulaşılacak sonucu ölçümlerle ilişkilendirerek yazınız.","Farklı biçimli kaplarda aynı derinlikteki seviye farkları eşit çıkardı; sıvı basıncı kabın biçimine bağlı değildir.",2,
  "\"Kabın şekli etkilemez\" deyip ölçümlerin eşit çıkacağını belirtmeyen cevap 1 puan.")],"P55")
# O6 — deney tasarlatan
o("deney_tasarimi","zor",
"Ece'nin kardeşi, \"Su yalnız altındaki yüzeye basınç uygular, yanlara uygulamaz.\" diyor. Ece bu düşüncenin doğru olup olmadığını evde göstermek istiyor. Elinde boş bir pet şişe, iğne, su geçirmez bant, cetvel, geniş bir leğen ve su var.",
[("Kardeşinin düşüncesini sınayacak bir deneyin adımlarını sırasıyla yazınız.","1) Şişenin yan yüzünde, tabandan aynı yükseklikte ve farklı yönlere bakan özdeş delikler açmak. 2) Delikleri bantla kapatıp şişeyi suyla doldurmak ve leğene koymak. 3) Bandı bir anda çekip bütün deliklerden su çıkıp çıkmadığına bakmak ve suyun ulaştığı uzaklıkları cetvelle ölçmek.",3,
  "Yan yüzde delik açmayı yazan 1 puan, deliklerin aynı yükseklikte ve farklı yönlerde olduğunu yazan 1 puan, gözlenecek ya da ölçülecek şeyi yazan 1 puan alır."),
 ("Kardeşinin düşüncesinin yanlış olduğunu gösterecek gözlemi yazınız.","Yan yüzdeki deliklerden dışarıya su fışkırmasıdır; su yan yüzlere basınç uygulamasaydı bu deliklerden dışarı itilmezdi.",2,
  "Yan deliklerden su çıkacağını yazıp bunu yan yüzlere etki eden basınçla ilişkilendirmeyen cevap 1 puan."),
 ("Delikler farklı yüksekliklerde açılsaydı, basıncın bütün yönlerde eşit olup olmadığına neden karar verilemeyeceğini açıklayınız.","Yükseklikleri farklı deliklerin su yüzeyine göre derinlikleri de farklı olur. Suyun farklı uzaklıklara gitmesinin yönden mi derinlikten mi kaynaklandığı ayırt edilemez.",2,
  "Derinliğin değiştiğini yazıp yönün etkisinin ayırt edilemeyeceğini belirtmeyen cevap 1 puan.")])

# O7
CIZ["P73"]=tabloG(["Saat modeli","Dayanabildiği en büyük derinlik (tatlı suda, m)"],[["K","30"],["L","45"],["M","80"]],gen=(5.6,1.9),n=30)
o("gunluk_yasam","orta",
"Dalış okulundaki Umut, öğrencileri için su geçirmez saat alacak. Üretici, saatlerin dayanabildiği en büyük derinliği tatlı suda deneyerek çizelgeye yazmıştır. Öğrenciler 45 metreye kadar dalacaktır.",
[("Tatlı su gölünde 45 metreye yapılacak dalış için uygun olan saat modellerini gerekçesiyle yazınız.","L ve M. Bu saatler tatlı suda 45 m derinlikteki basınca dayanır; K en çok 30 m'deki basınca dayanabildiği için uygun değildir.",2,
  "Modellerden yalnız birini gerekçesiyle yazan ya da ikisini gerekçesiz yazan cevap 1 puan."),
 ("Aynı derinliğe tuzlu suyla dolu bir denizde dalınacak olsaydı L saatinin neden riskli olacağını açıklayınız.","Deniz suyunun yoğunluğu tatlı suyunkinden büyüktür; 45 m derinlikte denizin basıncı tatlı suyun basıncından büyük olur ve L saatinin dayanabildiği sınırı aşar.",3,
  "Yoğunluğun büyük olduğunu yazan 1 puan, aynı derinlikte basıncın arttığını yazan 1 puan, saatin sınırının aşılacağını yazan 1 puan alır."),
 ("Bir öğrenci \"Küçük bir tatlı su gölünde 45 metreye dalarsak K saati yeter.\" diyor. Bu görüşü bilimsel gerekçesiyle değerlendiriniz.","Görüş yanlıştır; sıvı basıncı gölün büyüklüğüne değil derinliğe ve sıvının yoğunluğuna bağlıdır. Küçük gölde de 45 m'deki basınç aynıdır ve K saatinin sınırını aşar.",2,
  "Görüşün yanlış olduğunu yazıp gölün büyüklüğünün etkisiz olduğunu belirtmeyen cevap 1 puan.")],"P73")

# O8
GEM["P58"]=("""Two panels side by side, kitchen scene, side view. Panel 1: a girl drinks lemonade from a glass using a transparent straw; the lemonade is rising up inside the straw toward her mouth. Panel 2: the same girl tries to drink from a closed glass bottle of lemonade through a straw that passes through a tight-fitting rubber stopper sealing the bottle mouth (no gaps around the straw); she sucks hard, her cheeks are hollow, but the lemonade in the straw has risen only a tiny bit and stopped. No text, no numbers.""",["1","2"])
o("neden_sonuc","orta",
"Melek, bardaktaki limonatayı pipetle rahatça içebiliyor. Ancak ağzı lastik tıpayla sıkıca kapatılmış bir şişedeki limonatayı tıpadan geçirilmiş pipetle içmeye çalıştığında çok az limonata yükseliyor (çizim).",
[("1. durumda limonatanın pipette yükselmesini sağlayan nedir? Açıklayınız.","Melek pipetteki havayı çekince pipetin içindeki basınç azalır; bardaktaki limonatanın yüzeyine etki eden açık hava basıncı limonatayı pipete iter.",2,
  "Açık hava basıncını söyleyip pipet içindeki basıncın azaldığını belirtmeyen ya da olayı \"emme\" ile açıklayan cevap 1 puan."),
 ("2. durumda limonatanın yükselmemesinin nedenini açıklayınız.","Şişenin ağzı kapalı olduğu için limonatanın yüzeyine dışarıdaki açık hava basıncı etki edemez; şişedeki az miktardaki hava da limonatayı pipete itecek kadar basınç oluşturamaz.",2,
  "Şişenin kapalı olmasını neden olarak gösterip açık hava basıncının limonataya ulaşamadığını açıklamayan cevap 1 puan."),
 ("Melek'in 2. durumdaki limonatayı pipetle içebilmesi için tıpada ne değişiklik yapılabilir? Gerekçesiyle yazınız.","Tıpaya ikinci küçük bir delik açılabilir; böylece şişeye hava girer ve açık hava basıncı limonatanın yüzeyine etki ederek onu pipete iter.",2,
  "Delik açmayı ya da tıpayı gevşetmeyi önerip gerekçesini yazmayan cevap 1 puan.")],"P58")
# O9
GEM["P59"]=("""Three panels side by side, side view, close-up of a smooth glass window and a rubber suction cup with a small hook. Panel 1: a hand presses the suction cup flat against the glass so that its rubber rim is squashed flat. Panel 2: the hand has let go; the suction cup sticks firmly to the glass and a small shopping bag hangs from its hook. Panel 3: the same suction cup, but now a small hole has been punched through the centre of its rubber dome; the suction cup has fallen down off the glass and lies on the window sill with the bag. No text, no numbers.""",["1","2","3"])
o("deney_yorumlama","kolay",
"Arda, mutfak camına bir vantuzlu askı yapıştırıyor ve ardından vantuzun ortasına küçük bir delik açarak yeniden deniyor. Gözlemleri çizimde gösterilmiştir.",
[("2. aşamada vantuzun cama tutunmasını açık hava basıncıyla açıklayınız.","Vantuz bastırılınca altındaki hava dışarı çıkar; vantuzun içindeki basınç dışarıdakinden küçük kalır ve dışarıdaki açık hava basıncı vantuzu cama bastırır.",2,
  "Açık hava basıncının vantuzu bastırdığını yazıp içerideki basıncın azaldığını belirtmeyen cevap 1 puan."),
 ("3. aşamada vantuzun düşmesinin nedenini yazınız.","Delikten içeri hava girer; vantuzun içindeki ve dışındaki hava basınçları eşitlenir, vantuzu cama bastıran kuvvet ortadan kalkar ve vantuz ağırlığıyla düşer.",2,
  "Hava girdiğini yazıp basınçların eşitlendiğini belirtmeyen cevap 1 puan."),
 ("Vantuzun pürüzlü bir duvara iyi tutunmamasının nedenini tahmin ediniz.","Pürüzlü yüzeyde lastik kenarla duvar arasında küçük boşluklar kalır; bu boşluklardan içeri hava girer ve içerideki basınç dışarıdakine eşitlenir.",2,
  "Boşluk kaldığını yazıp hava girişiyle basınç eşitlenmesini açıklamayan cevap 1 puan.")],"P59")
# O10
CIZ["P60"]=bilesik([(1.0,"K"),(2.2,"L"),(1.0,"M")],h=3.6,noktalar=[(0,2.4,"X"),(1,.6,"Y"),(2,2.4,"Z")],gen=(4.4,2.9))
o("karsilastirma","orta",
"Bir fen kitabında, tabanları birbirine bağlı K, L ve M kollarından oluşan bir kaba su doldurulmuş ve kollarda X, Y, Z noktaları işaretlenmiştir.",
[("Kolların su yüzeylerinin konumunu karşılaştırınız ve nedenini açıklayınız.","Üç kolda su yüzeyleri aynı yüksekliktedir; tabanları birbirine bağlı kaplarda aynı sıvının serbest yüzeyleri aynı seviyede durur.",2,
  "Yüzeylerin aynı yükseklikte olduğunu yazıp nedenini açıklamayan cevap 1 puan."),
 ("X, Y ve Z noktalarındaki sıvı basınçlarını büyükten küçüğe sıralayınız ve sıralamanızı açıklayınız.","Y > X = Z. Y noktası su yüzeyinden en derindedir; X ve Z aynı yükseklikte olduğu için aynı derinliktedir.",3,
  "Y'yi en büyük bulup X ile Z'nin eşitliğini belirtmeyen cevap 2 puan; L kolu geniş olduğu için Y'yi en büyük bulan, derinlikten söz etmeyen cevap 1 puan."),
 ("K koluna bir miktar su eklenirse kolların su yüzeylerinde gözlenecek değişimi yazınız.","Su üç kola dağılır; bir süre sonra üç kolda da su yüzeyleri yine aynı yükseklikte (öncekinden biraz yukarıda) olur.",2,
  "Yalnız K kolunun yükseleceğini söyleyen cevap 0 puan; yüzeylerin yükseleceğini yazıp eşitlendiğini belirtmeyen cevap 1 puan.")],"P60")
# O11
CIZ["P61"]=delikli([dict(h=5.4,delikler=[(1,"K"),(3.4,"L")],et="1"),dict(h=3.2,delikler=[(1,"K"),(3.4,"L")],et="2")],gen=(5.2,3.1))
o("varsayim","zor",
"Özdeş iki şişenin yan yüzüne aynı yüksekliklerde K ve L delikleri açılmıştır. Şişeler farklı yüksekliklere kadar suyla doldurulmuş ve deliklerden akan su çizimdeki gibi gözlenmiştir.",
[("1. şişede K ve L deliklerinden çıkan suların farklı uzaklıklara fışkırmasının nedenini yazınız.","K deliği su yüzeyinden daha derindedir; K'deki sıvı basıncı L'dekinden büyük olduğu için su daha uzağa fışkırır.",2,
  "Farkı deliklerin konumuna bağlayıp derinlik-basınç ilişkisini kurmayan cevap 1 puan."),
 ("2. şişenin L deliğinden neden su akmadığını açıklayınız.","2. şişede su yüzeyi L deliğinin altındadır; L deliğinin üstünde su olmadığı için orada sıvı basıncı yoktur.",2,
  "Suyun deliğe ulaşmadığını yazıp sıvı basıncıyla ilişkilendirmeyen cevap 1 puan."),
 ("1. şişe ağzına kadar dolu tutulmasaydı ve su azaldıkça izlenseydi K deliğinden fışkıran suyun uzaklığı nasıl değişirdi? Nedeniyle yazınız.","Giderek azalırdı; su azaldıkça K deliğinin su yüzeyinden derinliği azalır, buna bağlı olarak K'deki sıvı basıncı küçülür.",2,
  "\"Azalırdı\" deyip derinliğin azalmasını gerekçe göstermeyen cevap 1 puan.")],"P61")
# O12
CIZ["P62"]=kaplar([dict(sekil="dar",h=5,et="1",alt="su",noktalar=[(.5,.3,"K")],**CM),dict(sekil="genis",h=5,et="2",alt="su",noktalar=[(.5,.3,"L")],**CM),
                   dict(sekil="dik",h=3,et="3",alt="su",noktalar=[(.5,.3,"M")],**CM),dict(sekil="dik",h=5,sivi="tuzlu su",et="4",alt="tuzlu su",noktalar=[(.5,.3,"N")],**CM)],gen=(6,2.9),ara=1.0,not_="(cetvel: cm)")
o("karsilastirma","zor",
"Bir öğrenci dört kaba sıvı doldurup kap tabanlarına yakın, aynı yükseklikteki K, L, M ve N noktalarını işaretliyor. Tuzlu suyun yoğunluğu sudan büyüktür.",
[("K, L, M ve N noktalarındaki sıvı basınçlarını büyükten küçüğe sıralayınız.","N > K = L > M.",2,
  "K ile L'nin eşitliğini doğru gösterip N ya da M'nin yerini yanlış veren cevap 1 puan."),
 ("K ve L noktalarındaki basınçlar için yaptığınız karşılaştırmanın gerekçesini yazınız.","İki kapta da su vardır ve su yükseklikleri aynıdır (25 cm); noktalar aynı derinliktedir. Kabın genişliği ve su miktarı sıvı basıncını etkilemez.",2,
  "Derinliğin aynı olduğunu yazıp kap genişliğinin etkisiz olduğunu belirtmeyen cevap 1 puan."),
 ("M noktasındaki basıncı K noktasındakine eşitlemek için 3. kapta yapılması gereken değişikliği yazınız.","3. kaba, su yüksekliği 25 cm olana kadar su eklenmelidir.",2,
  "Su eklenmesi gerektiğini yazıp hangi yüksekliğe kadar ekleneceğini belirtmeyen cevap 1 puan.")],"P62")
# O13
o("gorus_degerlendirme","orta",
"Bir dalış kulübünde iki öğrenci tartışıyor.\nAhu: \"Göldeki 10 metre derinlikte bulunan bir dalgıca etki eden su basıncı, denizdeki 10 metre derinlikte bulunan dalgıca etki edenle aynıdır; çünkü derinlikler eşittir.\"\nKerim: \"Deniz çok büyük olduğu için denizdeki dalgıca etki eden su basıncı, gölde aynı derinlikteki dalgıca etki edenden çok daha büyüktür.\"",
[("Ahu'nun görüşündeki eksikliği yazınız.","Ahu yalnız derinliği dikkate almış, sıvının yoğunluğunu unutmuştur; deniz suyunun yoğunluğu göl suyundan büyüktür, bu yüzden aynı derinlikte denizdeki basınç biraz daha büyüktür.",2,
  "Yoğunluğun dikkate alınmadığını yazıp hangi sıvının yoğunluğunun büyük olduğunu belirtmeyen cevap 1 puan."),
 ("Kerim'in gerekçesindeki hatayı açıklayınız.","Sıvı basıncı denizin büyüklüğüne ya da su miktarına bağlı değildir; farkın nedeni deniz suyunun yoğunluğunun büyük olmasıdır.",2,
  "Kerim'in gerekçesinin yanlış olduğunu söyleyip doğru nedeni (yoğunluk) yazmayan cevap 1 puan."),
 ("Göldeki dalgıcın denizdeki dalgıçla aynı basınca maruz kalması için ne yapması gerektiğini yazınız.","Göl suyunun yoğunluğu daha küçük olduğu için gölde biraz daha derine inmesi gerekir.",2,
  "Daha derine inmesi gerektiğini yazıp gerekçesini belirtmeyen cevap 1 puan.")])
# O14
GEM["P64"]=("""Side-view cut-away of a large concrete water reservoir dam and a small hydroelectric setup, textbook style. On the left, a deep lake behind a trapezoid-shaped dam (narrow at top, wide at bottom). Two water outlet pipes pass through the dam: pipe 1 near the TOP of the dam just below the water surface, pipe 2 near the BOTTOM of the dam. Water jets out of both pipes on the right side into a channel: the jet from pipe 1 is weak and short, the jet from pipe 2 is strong and shoots far. A small water wheel turbine stands under the end of pipe 2. No people, no text, no numbers.""",["1. boru","2. boru"])
o("deney_yorumlama","orta",
"Bir baraj gölünün suyu, baraj duvarının farklı yüksekliklerindeki iki borudan dışarı akıtılmaktadır (çizim).",
[("İki borudan çıkan suyun fışkırma biçimlerini karşılaştırarak bu gözlemden çıkarılabilecek sonucu yazınız.","2. borudan çıkan su daha güçlü ve uzağa fışkırmaktadır; 2. boru daha derindedir. Derinlik arttıkça sıvı basıncı artar.",2,
  "Gözlemi doğru karşılaştırıp derinlik-basınç sonucunu yazmayan cevap 1 puan."),
 ("Su türbininin 2. borunun önüne konmasının nedenini açıklayınız.","2. borudan çıkan su, daha büyük basınç nedeniyle daha güçlü akar; türbini daha etkili döndürür.",2,
  "Suyun güçlü aktığını yazıp bunu basınçla ilişkilendirmeyen cevap 1 puan."),
 ("Kurak bir yazda göldeki su seviyesi düşerse 2. borudan çıkan suyun akışı nasıl değişir? Nedeniyle yazınız.","Zayıflar; su seviyesi düşünce borunun su yüzeyinden derinliği azalır ve borunun ağzındaki sıvı basıncı küçülür.",2,
  "\"Zayıflar\" deyip derinliğin azalmasını gerekçe göstermeyen cevap 1 puan.")],"P64")
# O15 — çözüm tasarlatan
o("deney_tasarimi","zor",
"Bir okulun fen laboratuvarında etiketleri silinmiş, renkleri aynı iki sıvı vardır: biri saf su, diğeri tuzlu su. Öğretmen, sıvıların tadına bakılmadan ve tartı kullanılmadan, yalnızca sıvı basıncından yararlanarak ayırt edilmelerini istiyor. Masada U borulu manometre, sonda, iki özdeş beher ve cetvel bulunuyor.",
[("Sıvıları ayırt etmek için bir yöntem tasarlayınız; adımları yazınız.","Özdeş beherlere iki sıvıyı aynı yüksekliğe kadar koymak; sondayı önce birine, sonra diğerine cetvelle ölçülen aynı derinliğe (ör. 8 cm) indirmek; manometredeki seviye farklarını okuyup karşılaştırmak.",3,
  "Sondanın iki sıvıda aynı derinliğe indirileceğini belirtip seviye farklarının karşılaştırılacağını yazmayan cevap 2 puan; derinliği sabit tutmayan yöntem 1 puan."),
 ("Hangi sonuç elde edilirse sıvının tuzlu su olduğuna karar verirsiniz? Gerekçesiyle yazınız.","Seviye farkının daha büyük çıktığı sıvı tuzlu sudur; tuzlu suyun yoğunluğu büyük olduğu için aynı derinlikte daha büyük basınç oluşturur.",2,
  "Doğru sıvıyı belirleyip yoğunluk gerekçesini yazmayan cevap 1 puan."),
 ("Ölçümlerin güvenilirliğini artırmak için yapabileceğiniz bir işlemi yazınız.","Ölçümü farklı derinliklerde (ör. 4, 8, 12 cm) ya da her derinlikte birkaç kez tekrarlamak; sondayı her seferinde aynı yöne çevirmek.",2,
  "Tekrar yapılacağını yazıp nasıl yapılacağını belirtmeyen cevap 1 puan.")])
