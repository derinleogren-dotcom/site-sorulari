import matplotlib, matplotlib.patches
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle, Wedge
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle, Wedge
ONC=["Yalnız I","I ve II","I ve III","II ve III"]; ONC2=["Yalnız II","I ve III","II ve III","I, II ve III"]
def bos(ax,x=(-1,1),y=(-1,1)): ax.set_xlim(*x); ax.set_ylim(*y); ax.set_aspect("equal"); ax.axis("off")
def ok(ax,a,b,c="k",cs="arc3,rad=0"): ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=14,color=c,connectionstyle=cs,lw=1.6))
def ay(ax,x,y,r,leke=True,yuz=None):
    ax.add_patch(Circle((x,y),r,fc="#c9c9c9",ec="#555"))
    if leke:
        rng=np.random.RandomState(int(abs(x*100+y*10))+3)
        for _ in range(6):
            a,b=rng.uniform(-.55,.55,2); ax.add_patch(Circle((x+a*r,y+b*r),r*rng.uniform(.08,.18),fc="#a5a5a5",ec="#777",lw=.6))
    if yuz is not None:  # bayrak: Dünya'ya bakan yüz yönü (derece)
        t=np.radians(yuz); ax.plot([x+r*np.cos(t),x+1.6*r*np.cos(t)],[y+r*np.sin(t),y+1.6*r*np.sin(t)],c="r",lw=2)
def dunya(ax,x,y,r): ax.add_patch(Circle((x,y),r,fc="#4a90d9",ec="#1f4f7f")); ax.add_patch(Circle((x-.3*r,y+.2*r),.35*r,fc="#5cb85c",ec="none"))
def yorunge(konum,bayrak=True,etiket=True,ok_yon=1,baslik=""):
    def f(ax):
        bos(ax,(-1.5,1.5),(-1.4,1.4)); dunya(ax,0,0,.25)
        t=np.linspace(0,2*np.pi,200); ax.plot(np.cos(t),np.sin(t),"--",c="#888",lw=1)
        for i,(ad,a) in enumerate(konum):
            r=np.radians(a); ay(ax,np.cos(r),np.sin(r),.13,leke=False,yuz=(a+180) if bayrak else None)
            if etiket: ax.text(1.32*np.cos(r),1.32*np.sin(r),ad,ha="center",va="center",fontsize=12,weight="bold")
        ok(ax,(np.cos(.3),np.sin(.3)) if ok_yon>0 else (np.cos(.9),np.sin(.9)),(np.cos(.9),np.sin(.9)) if ok_yon>0 else (np.cos(.3),np.sin(.3)),cs=f"arc3,rad={.15*ok_yon}")
        ax.text(0,-.42,"Dünya",ha="center",fontsize=9)
        if baslik: ax.set_title(baslik,fontsize=10)
    return f
def tablo(baslik,satir,gen=(5.4,2.2),renk=None):
    def f(ax):
        ax.axis("off"); t=ax.table(cellText=satir,colLabels=baslik,loc="center",cellLoc="center")
        t.auto_set_font_size(False); t.set_fontsize(9); t.auto_set_column_width(list(range(len(baslik)))); t.scale(1,1.6)
        for (i,j),c in t.get_celld().items():
            if i==0: c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
    return (f,gen)
def cubuk(ad,de,yl,renk="#4a90d9",ylim=None,yatay=None):
    def f(ax):
        ax.bar(ad,de,color=renk,ec="k"); ax.set_ylabel(yl); ax.spines[["top","right"]].set_visible(False)
        if ylim: ax.set_ylim(*ylim)
        if yatay is not None: ax.axhline(yatay,c="k",lw=.8)
        import matplotlib.ticker as mt; ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,_: f"{v:,.10g}".replace(",", " ").replace(".", ",")))
        for i,v in enumerate(de): ax.text(i,v+(max(de)-min(0,min(de)))*.03 if v>=0 else v-(max(de)-min(de))*.08,f"{v:,.10g}".replace(","," ").replace(".",","),ha="center",fontsize=9)
    return (f,(5,3))
def cizgi(x,ys,etik,xl,yl,stil=("-o","-s")):
    def f(ax):
        for y,e,s in zip(ys,etik,stil): ax.plot(x,y,s,label=e)
        lo=min(min(y) for y in ys); hi=max(max(y) for y in ys); ax.set_ylim(min(0,lo*1.1),max(hi*1.1,1))
        if len(x)<=12: ax.set_xticks(x)
        ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.3); ax.legend(fontsize=8); ax.spines[["top","right"]].set_visible(False)
    return (f,(5.2,3))
def yuzey(ayak=True,krater=True,gok="black",bayrak=False):
    def f(ax):
        bos(ax,(0,10),(0,5)); ax.add_patch(Rectangle((0,0),10,5,fc=gok))
        ax.add_patch(Rectangle((0,0),10,1.6,fc="#9a9a9a"))
        if krater:
            for x,w in [(2,1.6),(6.5,2.4),(8.8,1)]: ax.add_patch(Wedge((x,1.6),w/2,180,360,fc="#777",ec="#555"))
        if ayak:
            for i in range(5): ax.add_patch(Rectangle((3.6+i*.55,1.1+(i%2)*.18),.35,.14,fc="#666"))
        if bayrak: ax.plot([5,5],[1.6,3.6],c="w",lw=2); ax.add_patch(Rectangle((5,3),1.1,.6,fc="#d33"))
        if gok=="black":
            rng=np.random.RandomState(1); ax.scatter(rng.uniform(0,10,40),rng.uniform(2,5,40),s=2,c="w")
            dunya(ax,8.3,4,.45)
    return (f,(5,2.5))
def gunes_dunya_ay(ay_aci=0,isik=True):
    def f(ax):
        bos(ax,(-3.2,1.6),(-1.2,1.2)); ax.add_patch(Circle((-2.8,0),.5,fc="#f5c518",ec="#d49b00")); ax.text(-2.8,-.75,"Güneş",ha="center",fontsize=9)
        dunya(ax,0,0,.25); r=np.radians(ay_aci); x,y=np.cos(r),np.sin(r)
        ax.add_patch(Circle((x,y),.13,fc="#222",ec="#555")); ax.add_patch(Wedge((x,y),.13,90,270,fc="#eee",ec="#555"))
        if isik:
            for yy in (-.6,0,.6): ok(ax,(-2.2,yy),(-1.2,yy),c="#e6a700")
        ax.text(x,y-.28,"Ay",ha="center",fontsize=9)
    return (f,(5,2.4))
def kure_terazi(d_kg,ay_kg):
    def f(ax):
        bos(ax,(0,10),(0,4))
        for x,ad,v,c in [(2.5,"Dünya'da",d_kg,"#4a90d9"),(7.5,"Ay'da",ay_kg,"#999")]:
            ax.add_patch(Rectangle((x-1.3,.3),2.6,.9,fc="#eee",ec="k")); ax.text(x,.75,f"{v} N",ha="center",va="center",fontsize=12,weight="bold")
            ax.add_patch(Rectangle((x-.6,1.2),1.2,1.2,fc="#c66",ec="k")); ax.text(x,2.9,ad,ha="center",fontsize=10)
    return (f,(5,2.2))
def ay_bayrak_dizi(n=4,yuzler=(270,270,270,270),aci=(0,90,180,270)):
    return yorunge([(str(i+1),a) for i,a in enumerate(aci)])
def evre_ciz(ax,x,y,r,f,sag=True):
    """f: aydınlık oran 0..1 (0 yeni ay, 1 dolunay); sag=True büyüyen (sağ taraf aydınlık, Kuzey Yarım Küre)"""
    ax.add_patch(Circle((x,y),r,fc="#1b1b1b",ec="#555"))
    t=np.linspace(-np.pi/2,np.pi/2,100); k=1-2*f
    xs=np.concatenate([r*np.cos(t), (k*r*np.cos(t))[::-1]]); ys=np.concatenate([r*np.sin(t),(r*np.sin(t))[::-1]])
    if not sag: xs=-xs
    ax.fill(x+xs,y+ys,color="#f3f0d8",lw=0)
EV={"yeni ay":(0,True),"hilal":(.25,True),"ilk dördün":(.5,True),"şişkin ay (büyüyen)":(.75,True),"dolunay":(1,True),"şişkin ay (küçülen)":(.75,False),"son dördün":(.5,False),"hilal (küçülen)":(.25,False)}
def evre_dizi(adlar,etiketler=None,baslik=""):
    def f(ax):
        n=len(adlar); bos(ax,(0,n*1.3),(-.9,.8))
        for i,a in enumerate(adlar):
            fr,s=EV[a]; evre_ciz(ax,.65+i*1.3,0,.5,fr,s)
            ax.text(.65+i*1.3,-.78,etiketler[i] if etiketler else a,ha="center",fontsize=9)
        if baslik: ax.set_title(baslik,fontsize=10)
    return (f,(1.2*len(adlar)+.6,1.8))
def evre_yorunge(isaret,goster_evre=False):
    """isaret: [(etiket, aci)] Güneş solda; Ay yörüngede, Güneş'e bakan yarısı aydınlık"""
    def f(ax):
        bos(ax,(-3.2,1.6),(-1.5,1.5)); ax.add_patch(Circle((-2.9,0),.45,fc="#f5c518",ec="#d49b00")); ax.text(-2.9,-.7,"Güneş ışınları",ha="center",fontsize=8)
        for yy in (-.9,0,.9): ok(ax,(-2.4,yy),(-1.6,yy),c="#e6a700")
        dunya(ax,0,0,.22); tt=np.linspace(0,2*np.pi,200); ax.plot(np.cos(tt),np.sin(tt),"--",c="#888",lw=1)
        for ad,a in isaret:
            r=np.radians(a); x,y=np.cos(r),np.sin(r)
            ax.add_patch(Circle((x,y),.12,fc="#1b1b1b",ec="#555")); ax.add_patch(Wedge((x,y),.12,90,270,fc="#f3f0d8",ec="#555"))
            ax.text(1.33*x,1.33*y,ad,ha="center",va="center",fontsize=11,weight="bold")
        ok(ax,(np.cos(-.25),np.sin(-.25)),(np.cos(.25),np.sin(.25)),cs="arc3,rad=.2")
    return (f,(5,3))
def dinamo_ciz(ax,x,deger,maks=10,bolme=1,yuk="",ust="",h=3.0,renk="#c66",sifir_kayik=0):
    """x merkezli dikey dinamometre; deger N"""
    top=h+.6; ax.plot([x,x],[top+.4,top],c="k",lw=1.5); ax.add_patch(Rectangle((x-.28,.6),.56,h,fc="#eef",ec="k"))
    n=int(round(maks/bolme))
    for i in range(n+1):
        y=top-.1-(h-.3)*i/n; ax.plot([x-.28,x-.12 if i%max(1,n//5) else x-.02],[y,y],c="k",lw=.7)
        if i%max(1,n//5)==0: ax.text(x+.32,y,f"{i*bolme:g}".replace(".",","),fontsize=7,va="center")
    yy=top-.1-(h-.3)*(deger+sifir_kayik)/maks; ax.plot([x-.25,x+.22],[yy,yy],c="r",lw=2)
    ax.plot([x,x],[.6,.25],c="k",lw=1.2)
    if yuk!=None: ax.add_patch(Rectangle((x-.3,-.35),.6,.6,fc=renk,ec="k")); ax.text(x,-.05,yuk,ha="center",va="center",fontsize=9,weight="bold")
    if ust: ax.text(x,top+.55,ust,ha="center",fontsize=10,weight="bold")
    ax.text(x,.4+h+.25,"N",fontsize=7,ha="center")
def dinamolar(liste,genislik=None):
    """liste: [(deger,maks,bolme,yuk,ust)]"""
    def f(ax):
        n=len(liste); bos(ax,(-.2,n*1.5),(-.6,4.6))
        for i,d in enumerate(liste): dinamo_ciz(ax,.7+i*1.5,*d)
    return (f,(genislik or 1.3*len(liste)+.5,3))
def kuvvet_ok(cisim="kutu",oklar=[("→",3,"F")],zemin=True):
    """oklar: (yön '→' '←' '↑' '↓', uzunluk, etiket)"""
    def f(ax):
        bos(ax,(-5,5),(-2.2,2.6))
        if zemin: ax.add_patch(Rectangle((-5,-1.6),10,.2,fc="#bbb"))
        ax.add_patch(Rectangle((-.8,-1.4),1.6,1.4,fc="#d9a45b",ec="k")); ax.text(0,-.7,cisim,ha="center",va="center",fontsize=9)
        say={}
        for yon,L,e in oklar:
            j=say.get(yon,0); say[yon]=j+1
            if yon=="→": y=-.35-.4*j; a,b=(.8,y),(.8+L,y); tx,ty,ha=b[0]+.1,y,"left"
            elif yon=="←": y=-.35-.4*j; a,b=(-.8,y),(-.8-L,y); tx,ty,ha=b[0]-.1,y,"right"
            elif yon=="↑": x=-.35-.7*j; a,b=(x,0),(x,L*.6); tx,ty,ha=x-.12,b[1]*.7,"right"
            else: x=.35+.7*j; a,b=(x,1.9),(x,.05); tx,ty,ha=x+.12,1.3,"left"
            ok(ax,a,b,c="#c00"); ax.text(tx,ty,e,ha=ha,va="center",fontsize=9,c="#c00",weight="bold")
    return (f,(5,2.6))
def terazi(sol="",sag="",egim=0,sol_r="#c66",sag_r="#69c"):
    """egim>0: sol kefe aşağı"""
    def f(ax):
        bos(ax,(-3.2,3.2),(-.3,3.4)); ax.add_patch(Rectangle((-1,0),2,.2,fc="#777")); ax.plot([0,0],[.2,2.4],c="k",lw=3)
        a=np.radians(8*egim); dx,dy=2.4*np.cos(a),2.4*np.sin(a); ax.plot([-dx,dx],[2.4-dy,2.4+dy],c="k",lw=3)
        for sx,yy,lab,r in [(-dx,2.4-dy,sol,sol_r),(dx,2.4+dy,sag,sag_r)]:
            ax.plot([sx-.5,sx,sx+.5],[yy-1,yy,yy-1],c="k",lw=1); ax.plot([sx-.7,sx+.7],[yy-1,yy-1],c="k",lw=3)
            if lab: ax.add_patch(Rectangle((sx-.4,yy-.98),.8,.6,fc=r,ec="k")); ax.text(sx,yy-.68,lab,ha="center",va="center",fontsize=8,weight="bold")
    return (f,(4,2.4))
def hucre_ciz(ax,x,y,tur="bitki",etiket=None,s=1.0):
    """etiket: {parça: harf}. parçalar: duvar, zar, sitoplazma, cekirdek, koful, kloroplast, mitokondri, sentrozom"""
    E=etiket or {}; pos={}
    if tur=="bitki":
        ax.add_patch(Rectangle((x-1.6*s,y-1.1*s),3.2*s,2.2*s,fc="#cfe8b0",ec="#3a6b1f",lw=3)); pos["duvar"]=(x+1.6*s,y+1.0*s)
        ax.add_patch(Rectangle((x-1.5*s,y-1.0*s),3.0*s,2.0*s,fc="#eaf6d8",ec="#6a9",lw=1)); pos["zar"]=(x+1.5*s,y-.95*s); pos["sitoplazma"]=(x-1.3*s,y-.8*s)
        ax.add_patch(Rectangle((x-.6*s,y-.65*s),1.7*s,1.3*s,fc="#cde9f7",ec="#58a",lw=1)); pos["koful"]=(x+.25*s,y)
        ax.add_patch(Circle((x-1.05*s,y+.45*s),.32*s,fc="#b38bd1",ec="k")); pos["cekirdek"]=(x-1.05*s,y+.45*s)
        for cx,cy in [(-1.2,-.3),(1.3,.7),(1.3,-.7),(-.3,.85),(.6,-.85)]: ax.add_patch(matplotlib.patches.Ellipse((x+cx*s,y+cy*s),.32*s,.16*s,fc="#3c9a3c",ec="k",lw=.5))
        pos["kloroplast"]=(x+1.3*s,y+.7*s)
    else:
        t=np.linspace(0,2*np.pi,80); r=1.2*s*(1+.06*np.sin(5*t)); ax.fill(x+r*np.cos(t)*1.15,y+r*np.sin(t),fc="#f6dede",ec="#a55",lw=1.2)
        pos["zar"]=(x+1.38*s,y); pos["sitoplazma"]=(x+.6*s,y-.75*s)
        ax.add_patch(Circle((x-.15*s,y+.1*s),.38*s,fc="#b38bd1",ec="k")); pos["cekirdek"]=(x-.15*s,y+.1*s)
        for cx,cy in [(.55,.55),(-.8,-.5)]: ax.add_patch(Circle((x+cx*s,y+cy*s),.12*s,fc="#cde9f7",ec="#58a")); 
        pos["koful"]=(x+.55*s,y+.55*s)
        for cx,cy in [(-.7,.55),(.75,-.25)]: ax.add_patch(matplotlib.patches.Ellipse((x+cx*s,y+cy*s),.34*s,.16*s,fc="#e98a3a",ec="k",lw=.5))
        pos["mitokondri"]=(x+.75*s,y-.25*s); ax.plot([x+.25*s,x+.35*s],[y-.55*s,y-.45*s],c="k",lw=2); ax.plot([x+.3*s,x+.4*s],[y-.6*s,y-.5*s],c="k",lw=2); pos["sentrozom"]=(x+.33*s,y-.52*s)
    if tur=="bitki": ax.add_patch(matplotlib.patches.Ellipse((x-.35*s,y-.75*s),.3*s,.14*s,fc="#e98a3a",ec="k",lw=.5)); pos["mitokondri"]=(x-.35*s,y-.75*s)
    for p,h in E.items():
        px,py=pos[p]; tx=x+2.3*s if px>=x else x-2.3*s; ty=py
        ax.annotate(h,(px,py),(tx,ty),fontsize=10,weight="bold",ha="center",va="center",arrowprops=dict(arrowstyle="-|>",lw=.8,color="#c00",mutation_scale=9)); ax.plot(px,py,"o",ms=3,c="#c00")
def hucreler(liste,gen=None):
    """liste: [(tur, etiket dict, başlık)]"""
    def f(ax):
        n=len(liste); bos(ax,(-2.8,n*5.6-2.8),(-1.6,1.8))
        for i,(tu,e,b) in enumerate(liste):
            hucre_ciz(ax,i*5.6,0,tu,e)
            if b: ax.text(i*5.6,1.55,b,ha="center",fontsize=10,weight="bold")
    return (f,(gen or 3*len(liste),2.2))
def duzey_ciz(ax,x,y,tur,s=1.0,renk="#e99"):
    if tur=="hucre": ax.add_patch(Circle((x,y),.35*s,fc=renk,ec="k")); ax.add_patch(Circle((x,y),.12*s,fc="#a7c",ec="k"))
    elif tur=="doku":
        for i in range(4):
            for j in range(3): ax.add_patch(Rectangle((x-.8*s+i*.4*s,y-.6*s+j*.4*s),.4*s,.4*s,fc=renk,ec="k",lw=.6)); ax.add_patch(Circle((x-.6*s+i*.4*s,y-.4*s+j*.4*s),.06*s,fc="#a7c"))
    elif tur=="kalp":
        t=np.linspace(0,2*np.pi,100); xx=16*np.sin(t)**3; yy=13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t); ax.fill(x+xx*.045*s,y+yy*.045*s,fc="#d44",ec="k")
    elif tur=="yaprak":
        t=np.linspace(0,np.pi,50); ax.fill(np.concatenate([x-.9*s+1.8*s*t/np.pi,(x-.9*s+1.8*s*t/np.pi)[::-1]]),np.concatenate([y+.45*s*np.sin(t),(y-.45*s*np.sin(t))[::-1]]),fc="#5a5",ec="k"); ax.plot([x-.9*s,x+.9*s],[y,y],c="#264",lw=1)
    elif tur=="mide":
        t=np.linspace(-.3,np.pi+.3,60); ax.fill(x+.7*s*np.cos(t),y-.5*s*np.sin(t)*1.0,fc="#e9a",ec="k"); ax.plot([x-.65*s,x-.6*s],[y+.2*s,y+.7*s],c="k",lw=3)
    elif tur=="sistem":
        ax.plot([x,x],[y+.8*s,y-.8*s],c="#c33",lw=3); ax.plot([x-.5*s,x,x+.5*s],[y-.2*s,y+.3*s,y-.2*s],c="#c33",lw=2); ax.plot([x-.5*s,x-.5*s],[y-.2*s,y-.8*s],c="#33c",lw=2); ax.plot([x+.5*s,x+.5*s],[y-.2*s,y-.8*s],c="#33c",lw=2); duzey_ciz(ax,x,y+.3*s,"kalp",.25*s)
    elif tur=="insan":
        ax.add_patch(Circle((x,y+.6*s),.22*s,fc="#f2c9a0",ec="k")); ax.plot([x,x],[y+.38*s,y-.3*s],c="k",lw=2); ax.plot([x-.4*s,x,x+.4*s],[y,y+.2*s,y],c="k",lw=2); ax.plot([x-.3*s,x,x+.3*s],[y-.9*s,y-.3*s,y-.9*s],c="k",lw=2)
    elif tur=="agac":
        ax.add_patch(Rectangle((x-.1*s,y-.9*s),.2*s,.8*s,fc="#864",ec="k")); ax.add_patch(Circle((x,y+.3*s),.6*s,fc="#5a5",ec="k"))
def duzeyler(turler,etiketler,oklu=True,renk="#e99"):
    def f(ax):
        n=len(turler); bos(ax,(-1.2,n*2.4-1.2),(-1.5,1.3))
        for i,(tu,e) in enumerate(zip(turler,etiketler)):
            duzey_ciz(ax,i*2.4,0,tu,renk=renk); ax.text(i*2.4,-1.35,e,ha="center",fontsize=9,weight="bold")
            if oklu and i<n-1: ok(ax,(i*2.4+1.0,0),(i*2.4+1.4,0),c="#555")
    return (f,(1.3*len(turler)+.4,1.7))
def kemik_ciz(ax,x,y,tur,s=1.0):
    c="#efe6cf"
    if tur=="uzun":
        ax.add_patch(Rectangle((x-.12*s,y-.8*s),.24*s,1.6*s,fc=c,ec="k"))
        for yy in (-.85,.85):
            ax.add_patch(Circle((x-.13*s,y+yy*s),.17*s,fc=c,ec="k")); ax.add_patch(Circle((x+.13*s,y+yy*s),.17*s,fc=c,ec="k"))
    elif tur=="kisa": ax.add_patch(matplotlib.patches.FancyBboxPatch((x-.3*s,y-.25*s),.6*s,.5*s,boxstyle="round,pad=0.05",fc=c,ec="k"))
    elif tur=="yassi": ax.add_patch(matplotlib.patches.Ellipse((x,y),1.4*s,.9*s,fc=c,ec="k")); ax.add_patch(matplotlib.patches.Ellipse((x,y),1.3*s,.8*s,fc="none",ec="#aa9",lw=.5))
def kas_ciz(ax,x,y,tur,s=1.0):
    if tur=="cizgili":
        for i in range(3):
            ax.add_patch(Rectangle((x-.9*s,y-.45*s+i*.32*s),1.8*s,.26*s,fc="#e88",ec="k",lw=.6))
            for k in range(12): ax.plot([x-.85*s+k*.15*s]*2,[y-.43*s+i*.32*s,y-.21*s+i*.32*s],c="#933",lw=.6)
            ax.add_patch(Circle((x-.6*s+i*.5*s,y-.32*s+i*.32*s),.05*s,fc="#539"))
    elif tur=="duz":
        for i in range(3):
            t=np.linspace(-1,1,40); ax.fill(x+.8*s*t+(i-1)*.25*s,y+(i-1)*.3*s+.12*s*np.sqrt(1-t**2),fc="#f9b",ec="k",lw=.6); ax.fill(x+.8*s*t+(i-1)*.25*s,y+(i-1)*.3*s-.12*s*np.sqrt(1-t**2),fc="#f9b",ec="k",lw=.6)
            ax.add_patch(Circle((x+(i-1)*.25*s,y+(i-1)*.3*s),.05*s,fc="#539"))
    elif tur=="kalp":
        for (a,b,c2,d) in [(-.9,-.3,.9,-.3),(-.9,.25,.9,.25),(-.2,-.3,.1,.25),(.4,.25,.6,-.3)]:
            ax.plot([x+a*s,x+c2*s],[y+b*s,y+d*s],c="#c44",lw=7,solid_capstyle="round")
        for k in range(14): ax.plot([x-.85*s+k*.13*s]*2,[y-.35*s,y-.25*s],c="#822",lw=.5); ax.plot([x-.85*s+k*.13*s]*2,[y+.2*s,y+.3*s],c="#822",lw=.5)
def eklem_ciz(ax,x,y,tur,s=1.0):
    c="#efe6cf"
    if tur=="oynamaz":
        ax.add_patch(matplotlib.patches.Ellipse((x,y),1.6*s,1.2*s,fc=c,ec="k")); xx=np.linspace(-.6,.6,30); ax.plot(x+xx*s,y+.08*s*np.sin(xx*25),c="k",lw=1)
    elif tur=="yari":
        for i in range(3): ax.add_patch(Rectangle((x-.4*s,y-.9*s+i*.65*s),.8*s,.45*s,fc=c,ec="k")); 
        for i in range(2): ax.add_patch(Rectangle((x-.35*s,y-.45*s+i*.65*s),.7*s,.2*s,fc="#9cf",ec="k"))
    elif tur=="oynar":
        ax.add_patch(Rectangle((x-.15*s,y),.3*s,.9*s,fc=c,ec="k")); ax.add_patch(Circle((x,y),.25*s,fc=c,ec="k"))
        ax.add_patch(Rectangle((x-.15*s,y-.95*s),.3*s,.7*s,fc=c,ec="k")); ax.add_patch(Wedge((x,y),.38*s,200,340,fc=c,ec="k"))
def destek_dizi(liste):
    """liste: [(fn_ad, tur, etiket)] fn_ad: kemik/kas/eklem"""
    F={"kemik":kemik_ciz,"kas":kas_ciz,"eklem":eklem_ciz}
    def f(ax):
        n=len(liste); bos(ax,(-1.2,n*2.4-1.2),(-1.5,1.3))
        for i,(fn,tu,e) in enumerate(liste): F[fn](ax,i*2.4,0,tu); ax.text(i*2.4,-1.35,e,ha="center",fontsize=9,weight="bold")
    return (f,(1.3*len(liste)+.4,1.7))
def durus_ciz(ax,x,y,tur,s=1.0):
    """Çöp adam duruşları: dik_dur, dik_otur, kambur_otur, cift_omuz, tek_omuz, belden_egil, dizden_kaldir, telefon_egik"""
    L=lambda p,c="k",w=2.2: ax.plot([x+a*s for a,b in p],[y+b*s for a,b in p],c=c,lw=w,solid_capstyle="round")
    H=lambda a,b: ax.add_patch(Circle((x+a*s,y+b*s),.18*s,fc="#fde2c4",ec="k",lw=1.5))
    kutu=lambda a,b,w=.45,h=.35,c="#c96": ax.add_patch(Rectangle((x+a*s,y+b*s),w*s,h*s,fc=c,ec="k"))
    if tur in("dik_dur","cift_omuz","tek_omuz","telefon_egik"):
        L([(-.25,-1.2),(0,-.3),(.25,-1.2)])
        if tur=="tek_omuz":
            L([(0,-.3),(.1,.5)]); L([(-.25,.32),(.32,.45)]); H(.13,.72)
            L([(.32,.45),(.38,-.25)]); L([(-.25,.32),(-.3,-.3)]); kutu(.3,-.35,.32,.55,"#69c"); L([(.32,.45),(.45,.2)],"#246",1.5)
        elif tur=="telefon_egik":
            L([(0,-.3),(.05,.45)]); H(.32,.6); L([(.05,.38),(.3,.1),(.42,.25)]); kutu(.4,.18,.1,.16,"#333")
        else:
            L([(0,-.3),(0,.5)]); H(0,.72); L([(-.25,.4),(-.3,-.25)]); L([(.25,.4),(.3,-.25)]); L([(-.25,.4),(.25,.4)])
            if tur=="cift_omuz": kutu(-.62,-.15,.35,.6,"#69c"); L([(-.28,.42),(-.05,.4)],"#246",1.5)
        ax.plot([x-.6*s,x+.7*s],[y-1.2*s]*2,c="#888",lw=1)
    elif tur in("dik_otur","kambur_otur"):
        kutu(-.35,-.55,.65,.08,"#a76"); L([(-.3,-.55),(-.3,-1.2)],"#a76"); L([(.25,-.55),(.25,-1.2)],"#a76"); L([(-.35,-.47),(-.35,.5)],"#a76",3)
        if tur=="dik_otur": L([(-.25,-.4),(-.25,.4)]); H(-.25,.62); L([(-.25,.3),(.2,0)])
        else:
            import numpy as _n; t=_n.linspace(0,1,15); L(list(zip(-.15+.25*_n.sin(t*_n.pi*.9),-.4+.75*t))); H(.25,.45); L([(.05,.25),(.35,0)])
        L([(-.25,-.4),(.4,-.4),(.45,-1.2)])
        ax.plot([x-.6*s,x+.7*s],[y-1.2*s]*2,c="#888",lw=1)
    elif tur=="belden_egil":
        L([(-.1,-1.2),(0,-.35),(.1,-1.2)]); L([(0,-.35),(.6,.0)]); H(.78,.05); L([(.5,-.05),(.55,-.85)]); kutu(.35,-1.2,.45,.35)
        ax.plot([x-.6*s,x+1.0*s],[y-1.2*s]*2,c="#888",lw=1)
    elif tur=="dizden_kaldir":
        L([(-.2,-1.2),(.2,-.75),(-.15,-.5)]); L([(.15,-1.2),(.35,-.75),(-.15,-.5)]); L([(-.15,-.5),(-.05,.25)]); H(-.02,.47); L([(-.05,.15),(.35,-.7)]); kutu(.3,-1.2,.45,.35)
        ax.plot([x-.6*s,x+1.0*s],[y-1.2*s]*2,c="#888",lw=1)
def duruslar(liste):
    def f(ax):
        n=len(liste); bos(ax,(-.9,n*2.1-.9),(-1.65,1.05))
        for i,(tu,e) in enumerate(liste): durus_ciz(ax,i*2.1,0,tu); ax.text(i*2.1+.1,-1.55,e,ha="center",fontsize=9,weight="bold")
    return (f,(1.35*len(liste)+.3,1.9))
GEZ=["Merkür","Venüs","Dünya","Mars","Jüpiter","Satürn","Uranüs","Neptün"]
GR={"Merkür":(.16,"#9a9a9a"),"Venüs":(.24,"#e0c27a"),"Dünya":(.25,"#4a90d9"),"Mars":(.2,"#c1440e"),"Jüpiter":(.55,"#d8a46a"),"Satürn":(.47,"#e8cf8f"),"Uranüs":(.36,"#8fd3e0"),"Neptün":(.35,"#3f6fd1")}
def gunes_sis(etiket=None,kusak=True,vurgu=(),yorunge_ciz=False,gunes=True,sira=None,kusak_x=6.1):
    """etiket: 8 uzunlukta liste (None -> ad), '' -> yazısız"""
    et=etiket or (sira or GEZ)
    def f(ax):
        bos(ax,(-1.6,17.2),(-1.5,1.3))
        if gunes: ax.add_patch(Wedge((-1.6,0),1.5,-90,90,fc="#ffc92e",ec="#f39c12")); ax.text(-.9,-1.35,"Güneş",ha="center",fontsize=8)
        xs=[1,2.3,3.6,4.9,7.6,10.2,12.8,15.4]
        if kusak:
            r=np.random.RandomState(5)
            for _ in range(70): ax.plot(kusak_x+r.uniform(-.4,.4),r.uniform(-.9,.9),".",ms=2,c="#776")
        for i,(g,x) in enumerate(zip(sira or GEZ,xs)):
            rr,c=GR[g]
            if yorunge_ciz: ax.plot([x,x],[-1.1,1.1],c="#ccc",lw=.6,zorder=0)
            ax.add_patch(Circle((x,0),rr,fc=c,ec="k" if i in vurgu else "#555",lw=2.5 if i in vurgu else .6,zorder=3))
            if g=="Satürn": ax.add_patch(matplotlib.patches.Ellipse((x,0),rr*3.2,rr*.8,fill=False,ec="#b89b5e",lw=2,zorder=4))
            if g in("Jüpiter","Uranüs","Neptün"): ax.add_patch(matplotlib.patches.Ellipse((x,0),rr*2.6,rr*.5,fill=False,ec="#998",lw=.7,zorder=4))
            if g=="Dünya": ax.add_patch(Circle((x+.22,.32),.07,fc="#ccc",ec="#666",zorder=4))
            if et[i]: ax.text(x,-1.3,et[i],ha="center",fontsize=8.5,weight="bold")
    return (f,(9,1.6))
def meteor_ciz(et=("K","L","M")):
    def f(ax):
        bos(ax,(0,10),(0,6)); ax.add_patch(Rectangle((0,0),10,6,fc="#0b1a3a")); ax.add_patch(Rectangle((0,0),10,3.2,fc="#7fb3e6",alpha=.9)); ax.add_patch(Rectangle((0,0),10,.6,fc="#6b8e23"))
        ax.text(9.8,3.3,"Atmosfer sınırı",color="w",fontsize=7,ha="right",va="bottom"); ax.plot([0,10],[3.2,3.2],c="w",lw=.8,ls="--")
        ax.add_patch(Circle((2,5),.25,fc="#887",ec="#ccc")); ax.text(2,4.4,et[0],color="w",ha="center",weight="bold")
        ax.plot([4.2,5.6],[3.0,1.8],c="#ffb347",lw=4,solid_capstyle="round"); ax.plot([4.0,4.2],[3.15,3.0],c="#ffe08a",lw=2); ax.text(5.2,2.6,et[1],weight="bold")
        ax.add_patch(matplotlib.patches.Ellipse((8,.75),.7,.4,fc="#555",ec="k")); ax.text(8,1.1,et[2],ha="center",weight="bold")
    return (f,(4.2,2.5))
def tutulma(tur="gunes",et=None,golge=True,ay_y=0.0,ad=True):
    """tur: gunes (G-A-D), ay (G-D-A). et: 3 etiket (Güneş, ortadaki, sondaki) ya da None -> adlar"""
    def f(ax):
        bos(ax,(-.2,10.2),(-1.6,1.6)); ax.add_patch(Rectangle((-.2,-1.6),10.4,3.2,fc="#0b1a3a"))
        ax.add_patch(Circle((.6,0),1.3,fc="#ffc92e",ec="#f39c12"))
        if tur=="gunes":
            mx,mr,sx,sr=5.4,.22,8.6,.6
            golge_=golge and abs(ay_y)<.2
            if golge_: ax.add_patch(matplotlib.patches.Polygon([(mx,mr),(mx,-mr),(sx-.5,-.08),(sx-.5,.08)],fc="#000",ec="#555",alpha=.9))
            if golge_: ax.add_patch(matplotlib.patches.Polygon([(mx,mr),(mx,-mr),(sx-.45,-.5),(sx-.45,.5)],fc="#444",alpha=.45))
            ax.add_patch(Circle((mx,ay_y),mr,fc="#bbb",ec="#777")); dunya(ax,sx,0,sr)
            ad_=["Güneş","Ay","Dünya"]; xs=[.6,mx,sx]
        else:
            ex,er,mx,mr=5.0,.6,8.9,.22
            if golge: ax.add_patch(matplotlib.patches.Polygon([(ex,er),(ex,-er),(9.8,-.3),(9.8,.3)],fc="#000",ec="#555",alpha=.85))
            dunya(ax,ex,0,er); ax.add_patch(Circle((mx,ay_y),mr,fc="#a33" if (golge and abs(ay_y)<.2) else "#ddd",ec="#777"))
            ad_=["Güneş","Dünya","Ay"]; xs=[.6,ex,mx]
        for x,a in zip(xs,et or ad_):
            if a and ad: ax.text(x,-1.45,a,ha="center",color="w",fontsize=9,weight="bold")
    return (f,(5.2,1.7))
def tutulma_gorunum(tur):
    """tur: tam_gunes, parcali_gunes, ay, halkali? -> tam_gunes, parcali_gunes, tam_ay, normal"""
    def f(ax):
        bos(ax,(-1.2,1.2),(-1.2,1.2)); ax.add_patch(Rectangle((-1.2,-1.2),2.4,2.4,fc="#0b1a3a"))
        if tur=="tam_gunes":
            ax.add_patch(Circle((0,0),.85,fc="#ffe9a8",ec="none",alpha=.5)); ax.add_patch(Circle((0,0),.7,fc="#111",ec="#ffe9a8",lw=2))
        elif tur=="parcali_gunes":
            ax.add_patch(Circle((0,0),.7,fc="#ffc92e")); ax.add_patch(Circle((.45,.3),.7,fc="#0b1a3a"))
        elif tur=="tam_ay": ax.add_patch(Circle((0,0),.7,fc="#a33",ec="#622"))
        elif tur=="dolunay": ax.add_patch(Circle((0,0),.7,fc="#eee",ec="#999"))
        elif tur=="gunes": ax.add_patch(Circle((0,0),.7,fc="#ffc92e",ec="#f39c12"))
    return (f,(1.6,1.6))
def gorunumler(liste):
    def f(ax):
        n=len(liste); bos(ax,(-1.2,n*2.6-1.4),(-1.6,1.2))
        for i,(tu,e) in enumerate(liste):
            g=tutulma_gorunum(tu)[0]; x=i*2.6
            import matplotlib.transforms as mt
            ax.add_patch(Rectangle((x-1.1,-1.1),2.2,2.2,fc="#0b1a3a"))
            if tu=="tam_gunes": ax.add_patch(Circle((x,0),.85,fc="#ffe9a8",alpha=.5)); ax.add_patch(Circle((x,0),.7,fc="#111",ec="#ffe9a8",lw=2))
            elif tu=="parcali_gunes": ax.add_patch(Circle((x,0),.7,fc="#ffc92e")); ax.add_patch(Circle((x+.45,.3),.7,fc="#0b1a3a"))
            elif tu=="tam_ay": ax.add_patch(Circle((x,0),.7,fc="#a33",ec="#622"))
            elif tu=="parcali_ay": ax.add_patch(Circle((x,0),.7,fc="#ddd",ec="#999")); ax.add_patch(Circle((x-.5,.25),.75,fc="#622",alpha=.9))
            elif tu=="dolunay": ax.add_patch(Circle((x,0),.7,fc="#eee",ec="#999"))
            elif tu=="gunes": ax.add_patch(Circle((x,0),.7,fc="#ffc92e",ec="#f39c12"))
            ax.text(x,-1.45,e,ha="center",fontsize=9,weight="bold")
    return (f,(1.3*len(liste)+.2,1.5))
def duzenek(sira=("lamba","kucuk","buyuk"),et=None,isik=True,yukseklik=(0,0,0),masa=True):
    """Sınıf modeli: lamba (Güneş), büyük top, küçük top; yan görünüm."""
    def f(ax):
        bos(ax,(-.5,10),(-1.6,2.2))
        if masa: ax.add_patch(Rectangle((-.4,-1.0),10.2,.15,fc="#a76",ec="#654"))
        xs=[.8,4.8,8.4]
        for x,o,h,e in zip(xs,sira,yukseklik,et or [""]*3):
            y=.4+h
            ax.plot([x,x],[-.85,y-(.5 if o=="lamba" else .45 if o=="buyuk" else .2)],c="#555",lw=2)
            if o=="lamba":
                ax.add_patch(Circle((x,y),.5,fc="#fff3a0",ec="#e0a800",lw=2))
                if isik:
                    for a in (-20,0,20):
                        r=np.radians(a); ax.plot([x+.6*np.cos(r),x+1.6*np.cos(r)],[y+.6*np.sin(r),y+1.6*np.sin(r)],c="#e0a800",lw=1.5)
            elif o=="buyuk": ax.add_patch(Circle((x,y),.45,fc="#7fb3e6",ec="#246"))
            else: ax.add_patch(Circle((x,y),.2,fc="#ddd",ec="#666"))
            ax.text(x,-1.45,e,ha="center",fontsize=9,weight="bold")
    return (f,(5,1.9))
def rota(noktalar,et=None,olcek="1 kare = 10 m",yd=True,gen=(4,3)):
    """noktalar: [(x,y),...] kare ızgarada yol; yd: başlangıç-bitiş yer değiştirme oku (kesikli)"""
    def f(ax):
        xs=[p[0] for p in noktalar]; ys=[p[1] for p in noktalar]
        x0,x1,y0,y1=min(xs)-1,max(xs)+1,min(ys)-1,max(ys)+1
        ax.set_xlim(x0,x1); ax.set_ylim(y0,y1); ax.set_aspect("equal"); ax.set_xticks(range(x0,x1+1)); ax.set_yticks(range(y0,y1+1))
        ax.grid(c="#ccc",lw=.8); ax.tick_params(labelbottom=False,labelleft=False,length=0)
        cz=list(noktalar); kay=0
        for i,(a,b) in enumerate(zip(noktalar,noktalar[1:])):
            if i>0 and a[1]==b[1]==noktalar[i-1][1] and (b[0]-a[0])*(a[0]-noktalar[i-1][0])<0: kay-=.35
            a2=(a[0],a[1]+(kay if i>0 and kay else 0)); b2=(b[0],b[1]+kay)
            if kay and a2!=(cz[i][0],cz[i][1]): ax.plot([a[0],a2[0]],[cz[i][1],a2[1]],c="#c00",lw=1,ls=":")
            ok(ax,a2,b2,c="#c00"); cz[i+1]=b2
        if yd and noktalar[0]!=noktalar[-1]: ax.annotate("",xy=noktalar[-1],xytext=noktalar[0],arrowprops=dict(arrowstyle="-|>",ls="--",color="#246",lw=1.5))
        noktalar_=noktalar
        for i,p in enumerate(cz):
            if et and i<len(et) and et[i]: ax.plot(*p,"o",c="k",ms=5); ax.text(p[0]+.15,p[1]+.15,et[i],fontsize=10,weight="bold")
        ax.set_title(olcek,fontsize=8)
    return (f,gen)
def _hucre(ax,x,y,r,c="#9ad",cek=True):
    ax.add_patch(Circle((x,y),r,fc=c,ec="#246",lw=1.2))
    if cek: ax.add_patch(Circle((x,y),r*.3,fc="#5a7fb0",ec="#246",lw=.8))
def _yildiz(ax,x,y,r,kol=5,eksik=(),yeni=(),c="#f08a4b"):
    for i in range(5):
        a=np.radians(90+72*i)
        if i in eksik: continue
        L=r*(.45 if i in yeni else 1)
        ax.add_patch(matplotlib.patches.Polygon([(x+.25*r*np.cos(a+.6),y+.25*r*np.sin(a+.6)),(x+L*np.cos(a),y+L*np.sin(a)),(x+.25*r*np.cos(a-.6),y+.25*r*np.sin(a-.6))],fc=c,ec="#a5501c"))
    ax.add_patch(Circle((x,y),.27*r,fc=c,ec="none"))
def ureme_sema(tur,et=None):
    """tur: bolunme, tomurcuk, rejenerasyon, eseyli, spor, vejetatif"""
    def f(ax):
        bos(ax,(0,10),(-1.6,1.6))
        if tur=="bolunme":
            _hucre(ax,1,0,.7); ok(ax,(1.9,0),(2.9,0)); ax.add_patch(matplotlib.patches.Ellipse((4.1,0),1.8,1.1,fc="#9ad",ec="#246")); ax.add_patch(Circle((3.6,0),.2,fc="#5a7fb0")); ax.add_patch(Circle((4.6,0),.2,fc="#5a7fb0"))
            ok(ax,(5.2,0),(6.2,0)); _hucre(ax,7.1,.6,.5); _hucre(ax,7.1,-.7,.5)
            for i,x in enumerate((1,4.1,7.1)):
                if et: ax.text(x,-1.5,et[i],ha="center",fontsize=9,weight="bold")
        elif tur=="tomurcuk":
            for i,(x,s) in enumerate(((1.2,0),(4.6,.3),(8,.6))):
                ax.add_patch(matplotlib.patches.Ellipse((x,0),1.4,1.0,fc="#e8d38a",ec="#8a6d1c"))
                if s: ax.add_patch(Circle((x+.7+s*.4,.35),.18+s*.45,fc="#e8d38a",ec="#8a6d1c"))
                if i<2: ok(ax,(x+1.5,0),(x+2.4,0))
                if et: ax.text(x,-1.5,et[i],ha="center",fontsize=9,weight="bold")
        elif tur=="rejenerasyon":
            _yildiz(ax,1.2,0,1.1,eksik=(2,3)); ok(ax,(2.6,0),(3.6,0)); _yildiz(ax,5,0,1.1,yeni=(2,3)); ok(ax,(6.4,0),(7.4,0)); _yildiz(ax,8.7,0,1.1)
            if et:
                for i,x in enumerate((1.2,5,8.7)): ax.text(x,-1.5,et[i],ha="center",fontsize=9,weight="bold")
        elif tur=="eseyli":
            ax.text(.9,1.2,"Dişi",ha="center",fontsize=9); ax.text(.9,-1.2,"Erkek",ha="center",fontsize=9)
            _hucre(ax,.9,.5,.4,c="#f7b6c8",cek=False); _hucre(ax,.9,-.5,.4,c="#b6d0f7",cek=False)
            ok(ax,(1.4,.5),(2.8,.3)); ok(ax,(1.4,-.5),(2.8,-.3))
            _hucre(ax,3.4,.45,.35,c="#f7b6c8"); ax.add_patch(matplotlib.patches.Ellipse((3.4,-.45),.35,.2,fc="#b6d0f7",ec="#246")); ax.plot([3.58,3.95],[-.45,-.5],c="#246")
            ax.text(3.4,1.05,(et or ["Yumurta","Sperm","Zigot","Yavru"])[0],ha="center",fontsize=8); ax.text(3.6,-.95,(et or ["","Sperm"])[1],ha="center",fontsize=8)
            ok(ax,(4.2,0),(5.4,0)); ax.text(4.8,.25,"Döllenme",ha="center",fontsize=7.5); _hucre(ax,6.1,0,.45,c="#d7b6f7"); ax.text(6.1,-.8,(et or ["","","Zigot"])[2],ha="center",fontsize=8)
            ok(ax,(6.8,0),(7.9,0)); _hucre(ax,8.8,0,.7,c="#d7b6f7"); ax.text(8.8,-1.0,(et or ["","","","Yavru"])[3],ha="center",fontsize=8)
        elif tur=="spor":
            ax.plot([1.5,1.5],[-1.2,.3],c="#555",lw=2); ax.add_patch(Circle((1.5,.6),.45,fc="#6b6b6b",ec="k"))
            r=np.random.RandomState(2)
            for _ in range(14): ax.add_patch(Circle((2.3+r.uniform(0,2.5),r.uniform(-.6,1.1)),.07,fc="#444"))
            ok(ax,(5.2,0),(6.4,0))
            for x in (7.3,8.4,9.3): ax.plot([x,x],[-1.2,-.2],c="#555",lw=1.5); ax.add_patch(Circle((x,0),.22,fc="#6b6b6b"))
            if et:
                ax.text(1.5,-1.5,et[0],ha="center",fontsize=9,weight="bold"); ax.text(3.5,-1.5,et[1],ha="center",fontsize=9,weight="bold"); ax.text(8.3,-1.5,et[2],ha="center",fontsize=9,weight="bold")
        elif tur=="vejetatif":
            ax.add_patch(Rectangle((0,-1.6),10,.5,fc="#8b5a2b"))
            ax.plot([1.5,1.5],[-1.1,1.2],c="#2e7d32",lw=3)
            for yy in (.4,.9): ax.add_patch(matplotlib.patches.Ellipse((1.85,yy),.7,.3,fc="#4caf50"))
            ax.plot([1.5,4.5,7.5],[-1.05,-.95,-1.05],c="#2e7d32",lw=2)
            for x in (4.5,7.5): ax.plot([x,x],[-1.0,.2],c="#2e7d32",lw=2); ax.add_patch(matplotlib.patches.Ellipse((x+.3,.2),.6,.25,fc="#4caf50"))
            if et: ax.text(4.5,1.0,et[0],ha="center",fontsize=9,weight="bold")
    return (f,(5.2,1.7))
def cicek(et=None,vurgu=None):
    """Çiçek kesiti. et: dict yapı->etiket. yapılar: tac, canak, basicik, sapcik, tepecik, boru, yumurtalik, tohum_tasi, sap"""
    E=et or {}
    def f(ax):
        bos(ax,(-3,3),(-2.6,2.6)); P=matplotlib.patches
        ax.plot([0,0],[-2.6,-1.3],c="#2e7d32",lw=4)
        for s in (-1,1):
            ax.add_patch(P.Polygon([(0,-1.2),(s*1.0,-1.0),(s*.5,-.7)],fc="#66bb6a",ec="#2e7d32"))
            ax.add_patch(P.Ellipse((s*1.35,.6),1.1,2.6,angle=s*28,fc="#f8bbd0",ec="#c2185b",alpha=.9))
            ax.plot([s*.45,s*.75],[-.7,1.4],c="#8d6e63",lw=2); ax.add_patch(P.Ellipse((s*.78,1.55),.32,.5,fc="#fbc02d",ec="#a17c00"))
        ax.add_patch(P.Ellipse((0,-.6),.9,1.0,fc="#aed581",ec="#33691e"))
        for yy in (-.8,-.45): ax.add_patch(Circle((0,yy),.1,fc="#fff",ec="#33691e"))
        ax.plot([0,0],[-.1,1.5],c="#7cb342",lw=5); ax.add_patch(P.Ellipse((0,1.65),.5,.25,fc="#7cb342",ec="#33691e"))
        pos={"tac":(-1.6,1.4),"canak":(-.8,-1.0),"basicik":(.78,1.6),"sapcik":(.62,.6),"tepecik":(0,1.68),"boru":(0,.8),"yumurtalik":(.25,-.6),"tohum_tasi":(0,-.8),"sap":(0,-2.0)}
        yer={"tac":(-2.7,2.2),"canak":(-2.7,-1.5),"basicik":(2.4,2.2),"sapcik":(2.4,.6),"tepecik":(-1.2,2.4),"boru":(-2.7,.4),"yumurtalik":(2.4,-.6),"tohum_tasi":(-2.7,-.6),"sap":(2.4,-2.0)}
        for k,v in E.items():
            if k not in pos: continue
            x,y=pos[k]; tx,ty=yer[k]
            ax.plot([x,tx+(.2 if tx<0 else -.2)],[y,ty],c="#c00",lw=1); ax.plot(x,y,"o",c="#c00",ms=3)
            ax.text(tx,ty,v,ha="right" if tx<0 else "left",va="center",fontsize=10,weight="bold")
    return (f,(3.4,3.0))
def bitki_saksi(liste):
    """liste: [(boy(0-1), yaprak_renk, etiket, durum_metni)]"""
    def f(ax):
        n=len(liste); bos(ax,(-.8,n*2.2-1.2),(-1.9,2.3))
        for i,(h,rk,e,d) in enumerate(liste):
            x=i*2.2; P=matplotlib.patches
            ax.add_patch(P.Polygon([(x-.6,-1.2),(x+.6,-1.2),(x+.45,-.3),(x-.45,-.3)][::-1] and [(x-.5,-1.2),(x+.5,-1.2),(x+.65,-.3),(x-.65,-.3)],fc="#c97c4a",ec="#7a4520"))
            ax.add_patch(Rectangle((x-.65,-.38),1.3,.12,fc="#5d4037"))
            H=.2+1.9*h; ax.plot([x,x],[-.3,-.3+H],c="#558b2f" if rk!="#e6d36b" else "#b8a33c",lw=2.5)
            for j in range(int(1+h*4)):
                yy=-.1+(H-.2)*(j+1)/(int(1+h*4)+.5); sg=1 if j%2 else -1
                ax.add_patch(P.Ellipse((x+sg*.28,yy),.5,.2,angle=sg*25,fc=rk,ec="#33691e"))
            ax.text(x,-1.55,e,ha="center",fontsize=9,weight="bold")
            if d: ax.text(x,2.15,d,ha="center",fontsize=7.5)
    return (f,(1.35*len(liste)+.3,2.3))
def cim_kap(liste):
    """liste: [(su:'nemli'|'kuru'|'dolu', cimlendi:bool, etiket, ust_yazi)]"""
    def f(ax):
        n=len(liste); bos(ax,(-.9,n*2.2-1.3),(-1.8,2.1)); P=matplotlib.patches
        for i,(su,cim,e,u) in enumerate(liste):
            x=i*2.2
            ax.add_patch(Rectangle((x-.7,-1.2),1.4,2.2,fc="#f3f8fc",ec="#567",lw=1.5))
            ax.add_patch(Rectangle((x-.68,-1.18),1.36,.45,fc="#fff" if su!="nemli" else "#e3f0fb",ec="#bbb",hatch="..." ))
            if su=="dolu": ax.add_patch(Rectangle((x-.68,-1.18),1.36,1.9,fc="#90caf9",alpha=.55,ec="none"))
            for dx in (-.35,0,.35):
                ax.add_patch(P.Ellipse((x+dx,-.65),.25,.16,fc="#a1887f",ec="#5d4037"))
                if cim:
                    ax.plot([x+dx,x+dx+.02],[-.6,-.15],c="#43a047",lw=2); ax.add_patch(P.Ellipse((x+dx+.08,-.1),.18,.09,fc="#66bb6a"))
                    ax.plot([x+dx,x+dx-.05],[-.72,-.95],c="#efebe9",lw=1.5)
            ax.text(x,-1.55,e,ha="center",fontsize=9,weight="bold")
            if u: ax.text(x,1.4,u,ha="center",fontsize=7.5)
    return (f,(1.35*n+.3 if (n:=len(liste)) else 2,2.3))
def dongu(asamalar,baslik="",renk="#fff3e0"):
    """Yaşam döngüsü: kutular çember üzerinde, oklarla."""
    def f(ax):
        n=len(asamalar); bos(ax,(-2.3,2.3),(-1.9,2.1))
        if baslik: ax.text(0,0,baslik,ha="center",va="center",fontsize=9,style="italic")
        P=[(1.45*np.sin(2*np.pi*i/n),1.3*np.cos(2*np.pi*i/n)) for i in range(n)]
        for i,(x,y) in enumerate(P):
            a,b=P[i],P[(i+1)%n]; d=np.array(b)-np.array(a); u=d/np.linalg.norm(d)
            ok(ax,tuple(np.array(a)+u*.55),tuple(np.array(b)-u*.55),c="#555",cs="arc3,rad=-.2")
        for (x,y),e in zip(P,asamalar):
            ax.text(x,y,e,ha="center",va="center",fontsize=9,weight="bold",bbox=dict(boxstyle="round,pad=.35",fc=renk,ec="#e65100"))
    return (f,(3.4,3.0))

def akis(adim,renk="#e3f2fd",dikey=False):
    n=len(adim)
    def f(ax):
        w=2.2;g=0.8
        for i,a in enumerate(adim):
            x=i*(w+g)
            ax.add_patch(Rectangle((x,0),w,1,fc=renk if a!="?" else "#fff9c4",ec="#333",lw=1.4))
            ax.text(x+w/2,.5,a,ha="center",va="center",fontsize=10,wrap=True)
            if i<n-1: ax.annotate("",(x+w+g-.05,.5),(x+w+.05,.5),arrowprops=dict(arrowstyle="-|>",lw=1.6))
        ax.set_xlim(-.2,n*(w+g)-g+.2);ax.set_ylim(-.2,1.2);ax.set_aspect("equal");ax.axis("off")
    return (f,(min(1.6*n+.6,9.5),1.5))

def disi_sema(et=("Yumurtalık","Yumurta kanalı","Rahim","Doğum kanalı")):
    """Şematik dişi üreme sistemi; et: (yumurtalık, kanal, rahim, doğum kanalı) etiketleri."""
    def f(ax):
        bos(ax,(-4.2,4.2),(-3.2,2.2))
        from matplotlib.patches import Polygon,Ellipse
        ax.add_patch(Polygon([(-1,1),(1,1),(.45,-1),(-.45,-1)],fc="#f8bbd0",ec="#333",lw=1.5))
        ax.add_patch(Rectangle((-.3,-2.4),.6,1.4,fc="#f48fb1",ec="#333",lw=1.5))
        for s in (-1,1):
            xs=np.linspace(1,2.6,30);ys=1+.5*np.sin((xs-1)/1.6*np.pi)
            ax.plot(s*xs,ys,color="#333",lw=5);ax.plot(s*xs,ys,color="#f8bbd0",lw=3)
            ax.add_patch(Ellipse((s*2.6,.35),.9,.6,fc="#ce93d8",ec="#333",lw=1.5))
        L=[((2.6,.35),(3.4,-.6),et[0]),((1.8,1.5),(2.6,1.9),et[1]),((0,.2),(-2.4,-1.3),et[2]),((0,-2),(1.8,-2.6),et[3])]
        for (p,q,t) in L:
            if not t: continue
            ax.annotate(t,p,q,fontsize=11,fontweight="bold",ha="center",arrowprops=dict(arrowstyle="-",lw=1))
    return (f,(4.6,3.0))

def beyin_sema(et=("Büyük beyin","Beyincik","Omurilik soğanı","Omurilik")):
    """Şematik merkezi sinir sistemi (yandan)."""
    def f(ax):
        bos(ax,(-3.4,3.6),(-3.6,2.2))
        from matplotlib.patches import Ellipse
        ax.add_patch(Ellipse((-.2,.9),3.6,2.2,fc="#f8bbd0",ec="#333",lw=1.5))
        ax.add_patch(Ellipse((1.1,-.35),1.3,.8,fc="#ce93d8",ec="#333",lw=1.5))
        ax.add_patch(Rectangle((.05,-.9),.5,.8,fc="#ffcc80",ec="#333",lw=1.5))
        ax.add_patch(Rectangle((.12,-3.3),.36,2.4,fc="#fff59d",ec="#333",lw=1.5))
        L=[((-.6,1.1),(-2.4,1.9),et[0]),((1.3,-.35),(2.6,.5),et[1]),((.3,-.6),(-1.8,-.9),et[2]),((.3,-2.4),(1.8,-2.6),et[3])]
        for p,q,t in L:
            if t: ax.annotate(t,p,q,fontsize=11,fontweight="bold",ha="center",arrowprops=dict(arrowstyle="-",lw=1))
    return (f,(4.2,3.4))

BEZ_YER={"hipofiz":(0,3.15),"tiroit":(0,2.35),"timus":(0,1.6),"bobrekustu":(.55,.55),"pankreas":(-.35,.25),"esey":(0,-.75)}
def bez_sema(et):
    """et: {bez_anahtar: etiket}; vücut silueti üzerinde bez noktaları."""
    def f(ax):
        bos(ax,(-3,3),(-1.3,4))
        from matplotlib.patches import FancyBboxPatch
        ax.add_patch(Circle((0,3.2),.55,fc="#ffe0b2",ec="#555",lw=1.3))
        ax.add_patch(Rectangle((-.2,2.0),.4,.7,fc="#ffe0b2",ec="#555",lw=1.3))
        ax.add_patch(FancyBboxPatch((-1,-1),2,3,boxstyle="round,pad=0.1",fc="#ffe0b2",ec="#555",lw=1.3))
        for i,(k,t) in enumerate(et.items()):
            x,y=BEZ_YER[k]; ax.add_patch(Circle((x,y),.13,fc="#e53935",ec="#333",zorder=3))
            sx=2.3 if x>0 else (-2.3 if x<0 else (-2.3 if i%2==0 else 2.3))
            ax.annotate(t,(x,y),(sx,y),fontsize=11,fontweight="bold",ha="center",va="center",arrowprops=dict(arrowstyle="-",lw=1))
    return (f,(3.6,3.4))

def yansima_ciz(tur="duzgun",n=3,et=None,yansiyan=True,aci=40):
    """Paralel ışınların düz (düzgün) veya pürüzlü (dağınık) yüzeyden yansıması."""
    import math
    def f(ax):
        bos(ax,(-3.2,3.2),(-.8,3.2))
        if tur=="duzgun":
            ax.add_patch(Rectangle((-3,-.35),6,.35,fc="#b0bec5",ec="#333",lw=1.2))
            ax.plot([-3,3],[0,0],color="#333",lw=2)
        else:
            xs=np.linspace(-3,3,25); ys=np.array([.0 if i%2==0 else .22 for i in range(25)])
            ax.fill_between(xs,ys,-.35,color="#bcaaa4",ec="#333")
        a=math.radians(aci); L=2.6
        rng=np.random.RandomState(3)
        for i in range(n):
            x0=-1.2+i*1.0; y0=.0 if tur=="duzgun" else .11
            sx,sy=x0-L*math.sin(a),y0+L*math.cos(a)
            ax.annotate("",(x0,y0),(sx,sy),arrowprops=dict(arrowstyle="-|>",color="#e53935",lw=1.8))
            if yansiyan:
                b=a if tur=="duzgun" else math.radians([-35,10,55,-10,30][i%5])
                ex,ey=x0+L*.9*math.sin(b),y0+L*.9*math.cos(b)
                ax.annotate("",(ex,ey),(x0,y0),arrowprops=dict(arrowstyle="-|>",color="#1e88e5",lw=1.8))
        if et: ax.text(0,-.65,et,ha="center",fontsize=11,fontweight="bold")
    return (f,(4,2.6))

def iki_yuzey(et1="K",et2="L",ters=False):
    def f(ax):
        sr=[("duzgun",et1),("puruzlu",et2)] if not ters else [("puruzlu",et1),("duzgun",et2)]
        for k,(tur,et) in enumerate(sr):
            sub=ax.inset_axes([k*.5,0,.5,1]); yansima_ciz(tur,et=et)[0](sub)
        ax.axis("off")
    return (f,(7.6,2.6))

def kanun_ciz(gelme=40,et=("Gelen ışın","Normal","Yansıyan ışın"),aci_et=("i","r"),yansiyan=True,yuzey_aci=False,ayna_et="Ayna"):
    """Düz aynada yansıma kanunu: normal kesikli, açılar normalle."""
    import math
    def f(ax):
        bos(ax,(-3.3,3.3),(-.7,3.2))
        ax.add_patch(Rectangle((-3,-.3),6,.3,fc="#b0bec5",ec="#333",lw=1.2))
        for x in np.arange(-2.9,3,.35): ax.plot([x,x-.2],[-.3,-.55],color="#555",lw=.8)
        ax.plot([0,0],[0,2.9],"--",color="#333",lw=1.3)
        a=math.radians(gelme); L=2.7
        sx,sy=-L*math.sin(a),L*math.cos(a)
        ax.annotate("",(0,0),(sx,sy),arrowprops=dict(arrowstyle="-|>",color="#e53935",lw=2))
        if yansiyan: ax.annotate("",(-sx,sy),(0,0),arrowprops=dict(arrowstyle="-|>",color="#1e88e5",lw=2))
        from matplotlib.patches import Arc
        r=.9
        if aci_et[0]:
            ax.add_patch(Arc((0,0),2*r,2*r,theta1=90,theta2=90+gelme,color="#e53935"))
            ax.text(-r*1.4*math.sin(a/2),r*1.4*math.cos(a/2),aci_et[0],ha="center",va="center",fontsize=11,fontweight="bold")
        if yansiyan and aci_et[1]:
            ax.add_patch(Arc((0,0),2*r,2*r,theta1=90-gelme,theta2=90,color="#1e88e5"))
            ax.text(r*1.4*math.sin(a/2),r*1.4*math.cos(a/2),aci_et[1],ha="center",va="center",fontsize=11,fontweight="bold")
        if yuzey_aci:
            ax.add_patch(Arc((0,0),1.3,1.3,theta1=180-(90-gelme),theta2=180,color="#6a1b9a"))
            ax.text(-1.0,.18,yuzey_aci,fontsize=11,fontweight="bold",color="#6a1b9a")
        if et[0]: ax.text(sx-.1,sy+.12,et[0],ha="center",fontsize=10,fontweight="bold",color="#c62828")
        if et[1]: ax.text(0,3.0,et[1],ha="center",fontsize=10,fontweight="bold")
        if yansiyan and et[2]: ax.text(-sx+.1,sy+.12,et[2],ha="center",fontsize=10,fontweight="bold",color="#1565c0")
        if ayna_et: ax.text(2.4,-.2,ayna_et,fontsize=9,ha="center",va="center")
    return (f,(4,3))

def ayna_ciz(tur="cukur",isin=True,et=None):
    """Yandan ayna kesiti; soldan gelen paralel ışınlar. tur: duz|cukur|tumsek"""
    def f(ax):
        bos(ax,(-3.4,1.4),(-1.6,1.8))
        ys=np.linspace(-1.2,1.2,50)
        if tur=="duz": xs=np.zeros_like(ys)
        elif tur=="cukur": xs=-.3*(ys/1.2)**2
        else: xs=-.3*(1-(ys/1.2)**2)
        ax.plot(xs,ys,color="#37474f",lw=4)
        for yy in (-.8,0,.8):
            xm=np.interp(yy,ys,xs)
            if isin: ax.annotate("",(xm,yy),(-3,yy),arrowprops=dict(arrowstyle="-|>",color="#e53935",lw=1.6))
            if isin==True:
                if tur=="duz": ex,ey=-3,yy
                elif tur=="cukur": ex,ey=-2.6,-yy*1.5
                else: ex,ey=-3,yy*2.0
                if yy==0: ex,ey=-3,0
                ax.annotate("",(ex,ey) if tur!="duz" else (-2.2,yy+.15),(xm,yy),arrowprops=dict(arrowstyle="-|>",color="#1e88e5",lw=1.4,ls="--"))
        if et: ax.text(.6,-1.5,et,ha="center",fontsize=11,fontweight="bold")
    return (f,(3.4,2.4))

def ayna_uclu(et=("K","L","M"),sira=("duz","cukur","tumsek"),isin=True):
    def f(ax):
        for k,(tr,e) in enumerate(zip(sira,et)):
            sub=ax.inset_axes([k/3,0,1/3,1]); ayna_ciz(tr,isin,e)[0](sub)
        ax.axis("off")
    return (f,(8,2.4))

def madde_isik(tur="saydam",et=None):
    """Işık maddeye soldan gelir. tur: saydam|yarisaydam|opak|siyah"""
    def f(ax):
        bos(ax,(-3,3),(-1.4,1.4))
        renk={"saydam":"#e1f5fe","yarisaydam":"#cfd8dc","opak":"#8d6e63","siyah":"#212121"}[tur]
        ax.add_patch(Rectangle((-.3,-1),.6,2,fc=renk,ec="#333",lw=1.3,alpha=.9))
        ax.annotate("",(-.3,0),(-2.8,0),arrowprops=dict(arrowstyle="-|>",color="#f9a825",lw=3))
        if tur=="saydam": ax.annotate("",(2.8,0),(.3,0),arrowprops=dict(arrowstyle="-|>",color="#f9a825",lw=3))
        if tur=="yarisaydam":
            for dy in (-.5,0,.5): ax.annotate("",(2.2,dy*1.6),(.3,dy*.3),arrowprops=dict(arrowstyle="-|>",color="#f9a825",lw=1.2))
        if tur=="opak":
            ax.annotate("",(-2.4,.9),(-.3,.1),arrowprops=dict(arrowstyle="-|>",color="#f9a825",lw=1.8))
        if tur=="siyah":
            for k in range(3): ax.text(-.05+0*k,.6-.6*k,"≈",color="#ff7043",fontsize=14,ha="center")
        if et: ax.text(0,-1.3,et,ha="center",fontsize=11,fontweight="bold")
    return (f,(3.6,1.8))

def madde_uclu(et=("K","L","M"),sira=("saydam","yarisaydam","opak")):
    def f(ax):
        for k,(tr,e) in enumerate(zip(sira,et)):
            sub=ax.inset_axes([k/3,0,1/3,1]); madde_isik(tr,e)[0](sub)
        ax.axis("off")
    return (f,(8.4,1.9))

RENK7=[("Kırmızı","#e53935"),("Turuncu","#fb8c00"),("Sarı","#fdd835"),("Yeşil","#43a047"),("Mavi","#1e88e5"),("Lacivert","#3949ab"),("Mor","#8e24aa")]
def prizma_ciz(cikis=True,et=None,giris="Beyaz ışık",ters=False,etiket_renk=True):
    """Beyaz ışık prizmada renklere ayrılır. et: çıkış ışınlarına etiket listesi (7) ya da None."""
    from matplotlib.patches import Polygon
    def f(ax):
        bos(ax,(-3.2,4.2),(-1.6,2.2))
        ax.add_patch(Polygon([(-.9,-1.2),(.9,-1.2),(0,1.6)],fc="#e3f2fd",ec="#37474f",lw=1.5,alpha=.9))
        ax.plot([-3,-.45],[.0,.2],color="#9e9e9e",lw=4); ax.plot([-3,-.45],[.0,.2],color="white",lw=2)
        ax.text(-2.4,.35,giris,fontsize=9,fontweight="bold")
        if cikis:
            for k,(ad,c) in enumerate(RENK7):
                y=.6-k*.32 if not ters else -1.32+k*.32
                ax.plot([.45,3.2],[.15,y],color=c,lw=2.4)
                lab=(et[k] if et else (ad if etiket_renk else None))
                if lab: ax.text(3.3,y,lab,fontsize=8.5,va="center",fontweight="bold")
    return (f,(4.4,2.4))

def renk_carki(renkler=None,et=None,n=7):
    def f(ax):
        bos(ax,(-1.3,1.3),(-1.3,1.3))
        rr=renkler or [c for _,c in RENK7[:n]]
        for i,c in enumerate(rr):
            ax.add_patch(Wedge((0,0),1.1,i*360/len(rr),(i+1)*360/len(rr),fc=c,ec="white",lw=1.5))
        ax.add_patch(Circle((0,0),.08,fc="#333"))
        if et: ax.text(0,-1.27,et,ha="center",fontsize=10,fontweight="bold")
    return (f,(2.6,2.6))

def isik_birlesim(et=None,renk=True):
    """Kırmızı, yeşil, mavi ışıkların toplamsal karışımı (gerçek renklerle)."""
    def f(ax):
        n=300; xs=np.linspace(-2,2,n); X,Y=np.meshgrid(xs,np.linspace(1.9,-1.9,n))
        img=np.zeros((n,n,3))
        for k,(cx,cy) in enumerate([(0,.55),(-.55,-.4),(.55,-.4)]):
            img[...,k]+=((X-cx)**2+(Y-cy)**2<.81)
        if not renk: img=np.where(img.sum(-1,keepdims=True)>0,.25,0)*np.ones(3)
        ax.imshow(np.clip(img,0,1),extent=(-2,2,-1.9,1.9)); ax.axis("off")
        L=et or {"Kırmızı":(0,1.2),"Yeşil":(-1.25,-.8),"Mavi":(1.25,-.8)}
        for t_,(x,y) in L.items(): ax.text(x,y,t_,color="white" if t_!="?" else "black",ha="center",fontsize=10,fontweight="bold",bbox=dict(fc="black",alpha=.35,ec="none") if t_!="?" else dict(fc="white",ec="black"))
    return (f,(3,3))

RK={"kırmızı":"#e53935","yeşil":"#43a047","mavi":"#1e88e5","beyaz":"#ffffff","siyah":"#212121","sarı":"#fdd835","turuncu":"#fb8c00","mor":"#8e24aa","gri":"#9e9e9e"}
def renk_yansima(cisim="kırmızı",gelen=("kırmızı","yeşil","mavi"),yansiyan=("kırmızı",),et=None,cisim_goster=True,goz=True):
    """Soldan üstten gelen ışık renkleri cisme çarpar; yansıyanlar göze gider."""
    def f(ax):
        bos(ax,(-3.2,3.2),(-1.8,2.6))
        fc=RK.get(cisim,"#bdbdbd") if cisim_goster else "#e0e0e0"
        ax.add_patch(Rectangle((-1,-1.2),2,1.2,fc=fc,ec="#333",lw=1.5))
        if not cisim_goster: ax.text(0,-.6,"?",ha="center",va="center",fontsize=16,fontweight="bold")
        for k,c in enumerate(gelen):
            x0=-2.9+k*.18; ax.annotate("",(-.3+k*.15,0),(x0,2.3-k*.08),arrowprops=dict(arrowstyle="-|>",color=RK[c] if c!="beyaz" else "#bdbdbd",lw=2.2))
        for k,c in enumerate(yansiyan):
            ax.annotate("",(2.5-k*.18,2.2-k*.08),(.3+k*.15,0),arrowprops=dict(arrowstyle="-|>",color=RK[c] if c!="beyaz" else "#bdbdbd",lw=2.2,ls="--"))
        if goz:
            from matplotlib.patches import Ellipse
            ax.add_patch(Ellipse((2.8,2.35),.55,.32,fc="white",ec="#333")); ax.add_patch(Circle((2.8,2.35),.1,fc="#333"))
        if et: ax.text(0,-1.6,et,ha="center",fontsize=10,fontweight="bold")
    return (f,(3.6,2.6))

def teleskop_ciz(tur="mercekli",et=None,parca=None):
    """Şematik teleskop. tur: mercekli|aynali. parca: {'obj':'K','goz':'L'} gibi etiket."""
    from matplotlib.patches import Ellipse
    def f(ax):
        bos(ax,(-3.4,3.4),(-1.5,1.6))
        ax.add_patch(Rectangle((-2.6,-.55),4.6,1.1,fc="#eceff1",ec="#37474f",lw=1.5))
        for y in (.35,0,-.35): ax.annotate("",(-2.0 if tur=="mercekli" else 1.85,y),(-3.3,y),arrowprops=dict(arrowstyle="-|>",color="#fbc02d",lw=1.4))
        p=parca or {}
        if tur=="mercekli":
            ax.add_patch(Ellipse((-2.3,0),.3,1.05,fc="#81d4fa",ec="#01579b",lw=1.4))
            ax.add_patch(Rectangle((2.0,-.2),.6,.4,fc="#eceff1",ec="#37474f")); ax.add_patch(Ellipse((2.6,0),.12,.38,fc="#81d4fa",ec="#01579b"))
            for y in (.35,-.35): ax.plot([-2.2,1.9],[y,0],color="#fbc02d",lw=1)
            if p.get("obj"): ax.annotate(p["obj"],(-2.3,.5),(-2.3,1.3),ha="center",fontsize=11,fontweight="bold",arrowprops=dict(arrowstyle="-"))
            if p.get("goz"): ax.annotate(p["goz"],(2.6,.2),(2.6,1.1),ha="center",fontsize=11,fontweight="bold",arrowprops=dict(arrowstyle="-"))
        else:
            ax.plot(2.0-.18*(np.linspace(-.5,.5,30)/.5)**2,np.linspace(-.5,.5,30),color="#37474f",lw=4)
            ax.plot([0,0.3],[-.12,.12],color="#37474f",lw=3)
            for y in (.35,-.35): ax.plot([1.85,0.15],[y,0],color="#fbc02d",lw=1)
            ax.plot([.15,.15],[0,.95],color="#fbc02d",lw=1); ax.add_patch(Rectangle((-.05,.55),.4,.45,fc="#eceff1",ec="#37474f"))
            if p.get("obj"): ax.annotate(p["obj"],(2.0,-.4),(2.8,-1.2),ha="center",fontsize=11,fontweight="bold",arrowprops=dict(arrowstyle="-"))
            if p.get("goz"): ax.annotate(p["goz"],(.15,1.0),(.9,1.4),ha="center",fontsize=11,fontweight="bold",arrowprops=dict(arrowstyle="-"))
        if et: ax.text(0,-1.3,et,ha="center",fontsize=10,fontweight="bold")
    return (f,(4.4,2.2))
def _uydu(ax,x,y,s=.18,c="#c9c9c9",kirik=False):
    ax.add_patch(Rectangle((x-s/2,y-s/2),s,s,fc=c,ec="k",lw=.8,zorder=5))
    if kirik: ax.add_patch(Rectangle((x+s/2,y-s/4),s*.9,s/2,angle=25,fc="#8aa",ec="k",lw=.6,zorder=5))
    else:
        for d in (-1,1): ax.add_patch(Rectangle((x+d*s/2-(s*1.2 if d<0 else 0),y-s/4),s*1.2,s/2,fc="#3f6fb5",ec="k",lw=.6,zorder=5))
def cop_ciz(et=None,yorungeler=(1.9,),n_cop=40,tohum=3,kus=None):
    """et: [(etiket,(x,y),tur)] tur: uydu|olu|roket|parca"""
    def f(ax):
        ax.set_facecolor("#0b1026"); ax.set_xlim(-3,3); ax.set_ylim(-2.4,2.4); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
        dunya(ax,0,0,1)
        for r in yorungeler: ax.add_patch(Circle((0,0),r,fc="none",ec="#888",ls="--",lw=.8))
        rng=np.random.default_rng(tohum)
        for _ in range(n_cop):
            r=rng.choice(yorungeler)+rng.normal(0,.08); a=rng.uniform(0,2*np.pi)
            ax.plot(r*np.cos(a),r*np.sin(a),"o",ms=rng.uniform(1.5,3.5),c="#f0a050",zorder=4)
        for lab,(x,y),tur in (et or []):
            if tur=="uydu": _uydu(ax,x,y)
            elif tur=="olu": _uydu(ax,x,y,c="#7a7a7a",kirik=True)
            elif tur=="roket": ax.add_patch(Rectangle((x-.08,y-.25),.16,.5,angle=30,fc="#ddd",ec="k",zorder=5))
            else: ax.plot(x,y,"*",ms=12,c="#ff7043",zorder=5)
            ax.text(x+.25,y+.2,lab,color="w",fontsize=11,weight="bold",zorder=6)
        if kus: ax.text(-2.9,-2.3,kus,color="w",fontsize=8,va="bottom")
    return (f,(5,4))
def iz_foto(n_iz=2,tohum=1):
    def f(ax):
        ax.set_facecolor("black"); ax.set_xlim(0,10); ax.set_ylim(0,6); ax.set_xticks([]); ax.set_yticks([])
        rng=np.random.default_rng(tohum)
        ax.scatter(rng.uniform(0,10,160),rng.uniform(0,6,160),s=rng.uniform(.5,8,160),c="w")
        for i in range(n_iz):
            y0=rng.uniform(0,6); y1=rng.uniform(0,6); ax.plot([0,10],[y0,y1],c="#e0e0e0",lw=1.6,alpha=.9)
    return (f,(5,3))
YS_POS={"bulutsu":(0,0),"onyildiz":(1.7,0),"kucuk":(3.4,.95),"dev":(5.1,.95),"gb":(6.8,.95),"bc":(8.5,.95),
 "buyuk":(3.4,-.95),"superdev":(5.1,-.95),"sn":(6.8,-.95),"notron":(8.5,-.35),"kd":(8.5,-1.5)}
YS_AD={"bulutsu":"Bulutsu","onyildiz":"Önyıldız","kucuk":"Küçük kütleli\nyıldız","dev":"Kırmızı dev","gb":"Gezegenimsi\nbulutsu","bc":"Beyaz cüce",
 "buyuk":"Büyük kütleli\nyıldız","superdev":"Kırmızı\nsüperdev","sn":"Süpernova","notron":"Nötron yıldızı","kd":"Kara delik"}
YS_OK=[("bulutsu","onyildiz"),("onyildiz","kucuk"),("onyildiz","buyuk"),("kucuk","dev"),("dev","gb"),("gb","bc"),("buyuk","superdev"),("superdev","sn"),("sn","notron"),("sn","kd")]
def _ys_obje(ax,k,x,y,s=1.0):
    if k=="bulutsu":
        for i,(dx,dy,r) in enumerate([(-.15,.05,.32),(.12,-.06,.28),(0,.12,.22)]): ax.add_patch(matplotlib.patches.Ellipse((x+dx*s,y+dy*s),2*r*s,1.4*r*s,fc="#b39ddb",ec="none",alpha=.55))
    elif k=="onyildiz": ax.add_patch(Circle((x,y),.17*s,fc="#ffb74d",ec="#e65100"))
    elif k=="kucuk": ax.add_patch(Circle((x,y),.2*s,fc="#ffeb3b",ec="#f9a825"))
    elif k=="dev": ax.add_patch(Circle((x,y),.36*s,fc="#ef5350",ec="#b71c1c"))
    elif k=="gb": ax.add_patch(Circle((x,y),.33*s,fc="none",ec="#4dd0e1",lw=5*s)); ax.add_patch(Circle((x,y),.05*s,fc="w",ec="k"))
    elif k=="bc": ax.add_patch(Circle((x,y),.09*s,fc="white",ec="#555"))
    elif k=="buyuk": ax.add_patch(Circle((x,y),.27*s,fc="#90caf9",ec="#1565c0"))
    elif k=="superdev": ax.add_patch(Circle((x,y),.45*s,fc="#c62828",ec="#7f0000"))
    elif k=="sn":
        a=np.linspace(0,2*np.pi,25); r=np.where(np.arange(25)%2==0,.42,.2)*s
        ax.fill(x+r*np.cos(a),y+r*np.sin(a),fc="#fff176",ec="#ff6f00")
    elif k=="notron": ax.add_patch(Circle((x,y),.06*s,fc="#b3e5fc",ec="#01579b"))
    elif k=="kd": ax.add_patch(Circle((x,y),.2*s,fc="none",ec="#ff9800",lw=3*s)); ax.add_patch(Circle((x,y),.15*s,fc="black",ec="black"))
def yasam_ciz(et=None,goster=None,ad=True):
    """et: {anahtar: etiket} (ad yerine), goster: gösterilecek düğümler"""
    gs=set(goster or YS_POS)
    def f(ax):
        for a,b in YS_OK:
            if a in gs and b in gs:
                (x1,y1),(x2,y2)=YS_POS[a],YS_POS[b]; ax.annotate("",(x2-.45,y2+(y1-y2)*.25),(x1+.45,y1+(y2-y1)*.25),arrowprops=dict(arrowstyle="-|>",lw=1.3,color="#444"))
        for k in gs:
            x,y=YS_POS[k]; _ys_obje(ax,k,x,y)
            lab=(et or {}).get(k, YS_AD[k] if ad else "")
            if lab: ax.text(x,y-.52 if k!="notron" else y-.12,lab,ha="center",va="top",fontsize=8.5,weight="bold" if len(lab)<=2 else None)
        xs=[YS_POS[k][0] for k in gs]; ax.set_xlim(min(xs)-.7,max(xs)+.8); ax.set_ylim(-2.1,1.6); ax.set_aspect("equal"); ax.axis("off")
    w=max(3,(max(YS_POS[k][0] for k in gs)-min(YS_POS[k][0] for k in gs))*.95+1.6)
    return (f,(min(w,9.5),3.2))
def yildiz_sira(anahtarlar,et=None):
    def f(ax):
        for i,k in enumerate(anahtarlar):
            _ys_obje(ax,k,i*1.6,0)
            ax.text(i*1.6,-.6,(et[i] if et else YS_AD[k]),ha="center",va="top",fontsize=10,weight="bold")
        ax.set_xlim(-.7,(len(anahtarlar)-1)*1.6+.7); ax.set_ylim(-1.1,.6); ax.set_aspect("equal"); ax.axis("off")
    return (f,(1.5*len(anahtarlar)+.5,1.8))
def renk_yildiz(renkler,et):
    def f(ax):
        for i,(c,e) in enumerate(zip(renkler,et)):
            ax.add_patch(Circle((i*1.4,0),.4,fc=c,ec="#333")); ax.text(i*1.4,-.6,e,ha="center",va="top",fontsize=10,weight="bold",color="w")
        ax.set_xlim(-.6,(len(et)-1)*1.4+.6); ax.set_ylim(-1,.55); ax.set_aspect("equal"); ax.set_facecolor("#0b1026"); ax.set_xticks([]); ax.set_yticks([])
        for e in et: pass
    return (f,(1.4*len(et)+.4,1.6))
TAKIM={"buyukayi":([(0,0),(1,.25),(1.9,.2),(2.8,0),(3.0,-.8),(4.1,-.9),(4.2,-.1)],[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,3)],"Büyükayı"),
 "kucukayi":([(0,0),(.9,-.2),(1.7,-.2),(2.4,-.5),(2.5,-1.2),(3.4,-1.3),(3.3,-.6)],[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,3)],"Küçükayı"),
 "kralice":([(0,0),(1,-.9),(2,-.3),(3,-1.1),(4,-.1)],[(0,1),(1,2),(2,3),(3,4)],"Kraliçe"),
 "avci":([(0,2),(2,2.1),(.7,.9),(1,.8),(1.3,.7),(.1,-.5),(2.1,-.6),(1,2.7)],[(0,2),(1,4),(2,3),(3,4),(2,5),(4,6),(0,7),(1,7)],"Avcı")}
def takim_ciz(adlar,et=None,ad=False,kutup=False):
    def f(ax):
        ax.set_facecolor("#0b1026"); ax.set_xticks([]); ax.set_yticks([]); x0=0
        for i,a in enumerate(adlar):
            P,L,n=TAKIM[a]; xs=[p[0] for p in P]; ys=[p[1] for p in P]; mx=min(xs); my=(max(ys)+min(ys))/2; sc=2.2/max(max(xs)-mx,max(ys)-min(ys))
            Q=[(x0+(x-mx)*sc,(y-my)*sc) for x,y in P]
            for u,v in L: ax.plot([Q[u][0],Q[v][0]],[Q[u][1],Q[v][1]],c="#6f8fbf",lw=1)
            for j,(x,y) in enumerate(Q): ax.plot(x,y,"*",ms=13 if (kutup and a=="kucukayi" and j==0) else 8,c="#ffe082" if (kutup and a=="kucukayi" and j==0) else "w")
            lab=(et[i] if et else "")+((" "+n) if ad else "")
            ax.text(x0+1.1,-1.65,lab.strip(),color="w",ha="center",fontsize=11,weight="bold")
            x0+=3.1
        ax.set_xlim(-.4,x0-.5); ax.set_ylim(-2,1.6); ax.set_aspect("equal")
    return (f,(min(2.2*len(adlar)+.4,9.5),2.4))
def ic_ice(et=("Evren","Samanyolu Galaksisi","Güneş Sistemi","Dünya"),renk=("#e8eaf6","#c5cae9","#fff59d","#90caf9")):
    def f(ax):
        n=len(et)
        for i,(e,c) in enumerate(zip(et,renk)):
            w=8-i*1.9; h=4.6-i*1.1
            ax.add_patch(matplotlib.patches.FancyBboxPatch((-w/2,-h/2-i*.2),w,h,boxstyle="round,pad=0,rounding_size=.5",fc=c,ec="#333",lw=1.2))
            ax.text(0,h/2-i*.2-.3,e,ha="center",va="top",fontsize=10,weight="bold")
        ax.set_xlim(-4.2,4.2); ax.set_ylim(-2.8,2.5); ax.set_aspect("equal"); ax.axis("off")
    return (f,(5,3.2))
def galaksi_ciz(isaret=None,et=None,yan=False):
    def f(ax):
        ax.set_facecolor("#0b1026"); ax.set_xticks([]); ax.set_yticks([]); rng=np.random.default_rng(2)
        if yan:
            x=rng.normal(0,1.6,2500); y=rng.normal(0,.12,2500)*(1+2*np.exp(-x**2/.5)); ax.scatter(x,y,s=.6,c="#fff8e1",alpha=.7)
        else:
            for k in range(2):
                t=np.linspace(.3,3.2,900); r=.35*np.exp(.55*t); a=t+k*np.pi
                ax.scatter(r*np.cos(a)+rng.normal(0,.12,900),r*np.sin(a)+rng.normal(0,.12,900),s=.8,c="#cfd8dc",alpha=.8)
            ax.scatter(rng.normal(0,.25,600),rng.normal(0,.25,600),s=1.2,c="#fff3c4")
        if isaret:
            ax.plot(*isaret,"o",ms=7,mfc="none",mec="#ff5252",mew=2); ax.annotate(et or "",isaret,(max(-2.2,min(1.6,isaret[0]-1.2)),-1.95 if isaret[1]<0 else 1.85),color="w",ha="center",fontsize=10,weight="bold",arrowprops=dict(arrowstyle="->",color="#ff5252"))
        ax.set_xlim(-3,3); ax.set_ylim(-2.2 if not yan else -1.2,2.2 if not yan else 1.2); ax.set_aspect("equal")
    return (f,(4.4,3.3) if not yan else (5,2))
_YON={"sag":(1,0),"sol":(-1,0),"yukari":(0,1),"asagi":(0,-1),"capraz":(.75,.66)}
def _is_tek(ax,x0,kuvvet=None,hareket=None,duvar=False,et=None,cisim="kutu",yuk=0):
    ax.plot([x0-.2,x0+3.2],[0,0],c="#555",lw=2)
    for i in range(14): ax.plot([x0-.1+i*.24,x0-.25+i*.24],[0,-.15],c="#888",lw=.8)
    bx=x0+1.0; by=yuk
    if duvar: ax.add_patch(Rectangle((x0+2.0,0),.35,2.0,fc="#bcaaa4",ec="#5d4037",hatch="//"))
    if cisim=="kutu": ax.add_patch(Rectangle((bx,by),1.0,.8,fc="#ffcc80",ec="#e65100",lw=1.4))
    elif cisim=="top": ax.add_patch(Circle((bx+.5,by+.4),.4,fc="#ef9a9a",ec="#b71c1c"))
    cx,cy=bx+.5,by+.4
    if kuvvet:
        d,lab=kuvvet
        s_,e_={"sag":((bx-.9,cy),(bx,cy)),"sol":((bx+1.9,cy),(bx+1.0,cy)),"yukari":((cx,by+.8),(cx,by+1.7)),"asagi":((cx,by+1.7),(cx,by+.8))}[d]
        ax.annotate("",e_,s_,arrowprops=dict(arrowstyle="-|>",lw=2.2,color="#d32f2f"))
        ax.text((s_[0]+e_[0])/2+(.2 if d in("yukari","asagi") else 0),(s_[1]+e_[1])/2+(.12 if d in("sag","sol") else 0),lab,color="#d32f2f",fontsize=11,weight="bold",ha="left" if d in("yukari","asagi") else "center")
    if hareket:
        d,lab=hareket; dx,dy=_YON[d]
        if dy==0: ax.annotate("",(cx+dx*1.0,-.45),(cx-dx*1.0,-.45),arrowprops=dict(arrowstyle="-|>",lw=1.5,ls="--",color="#1565c0")); ax.text(cx,-.75,lab,ha="center",color="#1565c0",fontsize=10)
        else: ax.annotate("",(bx+1.35,by+.4+dy*1.1),(bx+1.35,by+.4-dy*.1),arrowprops=dict(arrowstyle="-|>",lw=1.5,ls="--",color="#1565c0")); ax.text(bx+1.5,by+.9,lab,color="#1565c0",fontsize=10)
    if et: ax.text(x0+1.5,2.3,et,ha="center",fontsize=12,weight="bold")
def is_ciz(durumlar):
    """durumlar: [dict(kuvvet=("sag","F"),hareket=("sag","x"),duvar=False,et="K",cisim="kutu",yuk=0)]"""
    def f(ax):
        for i,d in enumerate(durumlar): _is_tek(ax,i*3.8,**d)
        ax.set_xlim(-.4,len(durumlar)*3.8-.4); ax.set_ylim(-1.0,2.6); ax.set_aspect("equal"); ax.axis("off")
    return (f,(min(2.6*len(durumlar)+.4,9.5),2.4))
def raf_ciz(cisimler,olcek=True):
    """cisimler: [(et, h, kutle_et, r)] h metre (0-4)"""
    def f(ax):
        n=len(cisimler); ax.plot([-.5,n*2.0+.1],[0,0],c="#555",lw=2)
        for i,(e,h,m,r) in enumerate(cisimler):
            x=i*2.0+.5
            if h>0: ax.plot([x-.5,x+.5],[h,h],c="#795548",lw=4); ax.plot([x+.45,x+.45],[0,h],c="#a1887f",lw=1.5)
            ax.add_patch(Circle((x,h+r),r,fc="#90caf9",ec="#1565c0",lw=1.2)); ax.text(x,h+2*r+.12,e,ha="center",fontsize=11,weight="bold")
            if m: ax.text(x,h+r,m,ha="center",va="center",fontsize=8)
            if olcek and h>0: ax.annotate("",(x-.6,h),(x-.6,0),arrowprops=dict(arrowstyle="<->",color="#666")); ax.text(x-.68,h/2,f"{h:g} m".replace(".",","),ha="right",va="center",fontsize=8,color="#444")
        ax.set_xlim(-1.1,n*2.0); ax.set_ylim(-.2,max(c[1] for c in cisimler)+1.0); ax.set_aspect("equal"); ax.axis("off")
    return (f,(min(1.5*len(cisimler)+.8,9),2.8))
def araba_ciz(arabalar):
    """arabalar: [(et, kutle_et, hiz_et, ok_uzunluk)]"""
    def f(ax):
        for i,(e,m,v,L) in enumerate(arabalar):
            y=-i*1.3
            ax.plot([-.3,5.2],[y-.05,y-.05],c="#777",lw=1.5)
            ax.add_patch(Rectangle((0,y+.15),1.4,.45,fc="#ef9a9a",ec="#b71c1c")); ax.add_patch(Rectangle((.3,y+.6),.8,.3,fc="#ef9a9a",ec="#b71c1c"))
            for wx in (.3,1.1): ax.add_patch(Circle((wx,y+.12),.13,fc="#333"))
            ax.text(.7,y+.37,m,ha="center",va="center",fontsize=8)
            ax.text(-.5,y+.4,e,ha="right",va="center",fontsize=12,weight="bold")
            if L>0: ax.annotate("",(1.6+L,y+.4),(1.6,y+.4),arrowprops=dict(arrowstyle="-|>",lw=2,color="#2e7d32")); ax.text(1.6+L/2,y+.58,v,ha="center",fontsize=9,color="#2e7d32")
            else: ax.text(2.2,y+.4,v,va="center",fontsize=9,color="#555")
        ax.set_xlim(-1.1,5.4); ax.set_ylim(-1.3*(len(arabalar)-1)-.4,1.2); ax.set_aspect("equal"); ax.axis("off")
    return (f,(4.6,1.0+1.0*len(arabalar)))
def yay_ciz(yaylar):
    """yaylar: [(et, durum, miktar_et)] durum: normal|sikisik|gergin"""
    def f(ax):
        for i,(e,d,m) in enumerate(yaylar):
            y=-i*1.3; L={"normal":2.4,"sikisik":1.6,"cok_sikisik":.9,"gergin":3.2,"cok_gergin":4.0}[d]
            ax.add_patch(Rectangle((-.25,y-.5),.25,1.0,fc="#bcaaa4",ec="#5d4037",hatch="//"))
            xs=np.linspace(0,L,200); ax.plot(xs,y+.22*np.sin(xs/L*2*np.pi*9),c="#455a64",lw=1.4)
            ax.add_patch(Rectangle((L,y-.3),.6,.6,fc="#ffcc80",ec="#e65100"))
            ax.plot([2.4,2.4],[y-.5,y+.5],c="#999",ls=":",lw=1)
            ax.text(-.45,y,e,ha="right",va="center",fontsize=12,weight="bold")
            if m: ax.text(L+.8,y,m,va="center",fontsize=9)
        ax.set_xlim(-1,6.6); ax.set_ylim(-1.3*(len(yaylar)-1)-.6,.7); ax.set_aspect("equal"); ax.axis("off")
    return (f,(4.8,.9+1.0*len(yaylar)))
def sarkac_ciz(et=("K","L","M"),aci=35,top_at=0):
    def f(ax):
        L=3; ax.plot([-1.5,1.5],[0,0],c="#5d4037",lw=4)
        a=np.radians(aci); P=[(-L*np.sin(a),-L*np.cos(a)),(0,-L),(L*np.sin(a),-L*np.cos(a))]
        t=np.linspace(-a,a,60); ax.plot(L*np.sin(t),-L*np.cos(t),c="#999",ls=":")
        for i,((x,y),e) in enumerate(zip(P,et)):
            ax.plot([0,x],[0,y],c="#555",lw=1 if i!=top_at else 1.6,ls="-" if i==top_at else "--",alpha=1 if i==top_at else .5)
            ax.add_patch(Circle((x,y),.22,fc="#90caf9" if i==top_at else "#e3f2fd",ec="#1565c0"))
            ax.text(x,y-.45,e,ha="center",va="top",fontsize=12,weight="bold")
        ax.set_xlim(-2.6,2.6); ax.set_ylim(-3.8,.3); ax.set_aspect("equal"); ax.axis("off")
    return (f,(3.6,3))
def dusme_ciz(et=("K","L","M"),yuk=(3,1.8,.6)):
    def f(ax):
        ax.plot([-1,1.5],[0,0],c="#555",lw=2)
        for i in range(12): ax.plot([-.9+i*.2,-1.05+i*.2],[0,-.15],c="#888",lw=.8)
        for i,(e,h) in enumerate(zip(et,yuk)):
            ax.add_patch(Circle((0,h+.2),.2,fc="#ffab91" if i==0 else "#ffe0d6",ec="#bf360c",ls="-" if i==0 else "--"))
            ax.text(.35,h+.2,e,va="center",fontsize=12,weight="bold")
        ax.annotate("",(-.5,yuk[-1]+.1),(-.5,yuk[0]+.1),arrowprops=dict(arrowstyle="-|>",color="#666",ls="--"))
        ax.set_xlim(-1.2,1.6); ax.set_ylim(-.3,max(yuk)+.6); ax.set_aspect("equal"); ax.axis("off")
    return (f,(2.2,3))
def ray_ciz(h,et,olcek=False,top=0):
    """h: noktaların yükseklikleri; ray bu noktalardan geçer"""
    def f(ax):
        x=np.arange(len(h))*2.0; xs=np.linspace(x[0],x[-1],300)
        k=np.minimum((xs//2.0).astype(int),len(h)-2); u=(xs-x[k])/2.0; w=(1-np.cos(np.pi*u))/2
        ys=np.array(h)[k]*(1-w)+np.array(h)[k+1]*w
        ax.fill_between(xs,ys,-.3,color="#eceff1"); ax.plot(xs,ys,c="#37474f",lw=2.5)
        ax.plot([x[0]-.5,x[-1]+.5],[0,0],c="#555",lw=1)
        for i,(xx,hh,e) in enumerate(zip(x,h,et)):
            ax.plot(xx,hh,"o",ms=5,c="#37474f")
            ax.text(xx,hh+.45 if i!=top else hh+.75,e,ha="center",fontsize=11,weight="bold")
            if olcek: ax.text(xx,-.25,f"{hh:g} m".replace(".",","),ha="center",va="top",fontsize=8,color="#555")
        ax.add_patch(Circle((x[top],h[top]+.22),.22,fc="#ef5350",ec="#b71c1c",zorder=5))
        ax.set_xlim(x[0]-.7,x[-1]+.7); ax.set_ylim(-.7,max(h)+1.1); ax.set_aspect("equal"); ax.axis("off")
    return (f,(min(1.4*len(h)+1,9),2.8))
def cift_cubuk(kat,s1,s2,e1,e2,yl,renk=("#64b5f6","#ffb74d")):
    def f(ax):
        x=np.arange(len(kat)); w=.38
        ax.bar(x-w/2,s1,w,color=renk[0],ec="k",label=e1); ax.bar(x+w/2,s2,w,color=renk[1],ec="k",label=e2)
        for i,(a,b) in enumerate(zip(s1,s2)):
            m_=max(max(s1),max(s2))*.02; ax.text(i-w/2,a+m_,f"{a:g}",ha="center",fontsize=8); ax.text(i+w/2,b+m_,f"{b:g}",ha="center",fontsize=8)
        ax.set_xticks(x); ax.set_xticklabels(kat); ax.set_ylabel(yl); ax.legend(fontsize=8); ax.spines[["top","right"]].set_visible(False)
        ax.set_ylim(0,max(max(s1),max(s2))*1.2)
    return (f,(5.2,3))
def kilcik(bas,ustler,altlar):
    def f(ax):
        ax.annotate("",(9,0),(0,0),arrowprops=dict(arrowstyle="-|>",lw=2.5,color="#37474f"))
        ax.text(9.1,0,bas,va="center",fontsize=10,weight="bold",bbox=dict(fc="#fff9c4",ec="#555"))
        for i,e in enumerate(ustler):
            x=1.5+i*2.3; ax.plot([x-1,x],[1.3,0],c="#555"); ax.text(x-1,1.4,e,ha="center",va="bottom",fontsize=8.5,bbox=dict(fc="#e3f2fd",ec="#90caf9"))
        for i,e in enumerate(altlar):
            x=1.5+i*2.3; ax.plot([x-1,x],[-1.3,0],c="#555"); ax.text(x-1,-1.4,e,ha="center",va="top",fontsize=8.5,bbox=dict(fc="#fce4ec",ec="#f48fb1"))
        ax.set_xlim(-.8,12.5); ax.set_ylim(-2.3,2.3); ax.axis("off")
    return (f,(8,2.8))
SD_POS={"agiz":(0,9.0),"yemek_borusu":(.15,7.2),"mide":(1.3,5.2),"karaciger":(-1.3,5.5),"safra":(-.75,4.55),"pankreas":(.75,4.15),
 "ince":(0,2.6),"kalin":(-1.7,2.6),"anus":(.25,.15),"dil":(0,8.95)}
def sindirim_sema(et):
    """et: {organ: etiket}; sol taraftaki etiketler sola, sağdakiler sağa yazılır"""
    def f(ax):
        from matplotlib.patches import Ellipse, Polygon
        ax.add_patch(Ellipse((0,9.0),1.3,.6,fc="#f8bbd0",ec="#ad1457"))
        ax.plot([0,.05,.3],[8.7,7.5,6.0],c="#ad1457",lw=7,solid_capstyle="round"); ax.plot([0,.05,.3],[8.7,7.5,6.0],c="#f8bbd0",lw=4.5,solid_capstyle="round")
        t=np.linspace(0,1,40); mx=.3+1.6*np.sin(t*np.pi*.9)*.9; my=6.0-1.7*t
        w=.15+.55*np.sin(np.pi*t); ax.fill(np.r_[mx+w,mx[::-1]-w[::-1]],np.r_[my,my[::-1]],fc="#f48fb1",ec="#ad1457")
        ax.add_patch(Polygon([(-2.3,6.1),(.1,6.0),(-.3,4.9),(-2.2,4.7)],closed=True,fc="#8d6e63",ec="#4e342e"))
        ax.add_patch(Ellipse((-.75,4.55),.45,.3,fc="#81c784",ec="#2e7d32"))
        ax.add_patch(Ellipse((.75,4.15),1.5,.32,angle=-8,fc="#ffe082",ec="#f9a825"))
        xs=np.linspace(-1.1,1.1,200); 
        for k,y0 in enumerate([3.4,2.9,2.4,1.9]): ax.plot(xs,y0+.18*np.sin(xs*7+k),c="#ec407a",lw=3.5)
        ax.plot([-1.7,-1.7,1.6,1.6,.25,.25],[1.2,3.8,3.8,1.2,.9,.25],c="#ad1457",lw=9,solid_capstyle="round"); ax.plot([-1.7,-1.7,1.6,1.6,.25,.25],[1.2,3.8,3.8,1.2,.9,.25],c="#f8bbd0",lw=6,solid_capstyle="round")
        for k,lab in et.items():
            x,y=SD_POS[k]; sag=x>=.2 or k in("agiz","ince","anus","yemek_borusu")
            tx=3.0 if sag else -3.1
            if k=="ince": x,y=1.0,2.6
            ax.plot([x,tx-(.1 if sag else -.1)],[y,y],c="#555",lw=.8); ax.plot(x,y,"o",ms=3,c="#333")
            ax.text(tx,y,lab,ha="left" if sag else "right",va="center",fontsize=10,weight="bold")
        ax.set_xlim(-5.2,5.2); ax.set_ylim(-.2,9.6); ax.set_aspect("equal"); ax.axis("off")
    return (f,(4.2,4.0))
def tabak_ciz(dilim,baslik=""):
    """dilim: [(ad, pay, renk)]"""
    def f(ax):
        ad=[d[0] for d in dilim]; pay=[d[1] for d in dilim]; rn=[d[2] for d in dilim]
        ax.pie(pay,labels=ad,colors=rn,startangle=90,wedgeprops=dict(ec="w",lw=2),textprops=dict(fontsize=9))
        ax.add_patch(Circle((0,0),1.12,fc="none",ec="#9e9e9e",lw=3))
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.set_aspect("equal")
    return (f,(3.8,3.2))
def dolasim_sema(et=None,ok_et=None,renkli=True):
    """et: {kalp, akciger, vucut, kucuk, buyuk}; ok_et: {1:akciğere giden,2:akciğerden gelen,3:vücuda giden,4:vücuttan gelen}"""
    et=et or {}; ok_et=ok_et or {}
    R,B=("#e53935","#1e88e5") if renkli else ("#555","#555")
    def f(ax):
        from matplotlib.patches import FancyBboxPatch
        def kutu(x,y,w,h,c,lab):
            ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle="round,pad=.05,rounding_size=.25",fc=c,ec="#444"))
            if lab: ax.text(x,y,lab,ha="center",va="center",fontsize=10,weight="bold")
        kutu(0,3.3,3.2,1.0,"#f8bbd0",et.get("akciger","Akciğerler"))
        kutu(0,-3.3,3.2,1.0,"#ffe0b2",et.get("vucut","Vücut hücreleri"))
        ax.add_patch(Circle((0,0),.75,fc="#ef9a9a",ec="#b71c1c",lw=1.5)); ax.text(0,0,et.get("kalp","Kalp"),ha="center",va="center",fontsize=10,weight="bold")
        A=dict(arrowstyle="-|>",lw=2.5)
        ax.annotate("",(-1.0,2.75),(-.55,.55),arrowprops=dict(A,color=B,connectionstyle="arc3,rad=.25"))
        ax.annotate("",(.55,.55),(1.0,2.75),arrowprops=dict(A,color=R,connectionstyle="arc3,rad=.25"))
        ax.annotate("",(1.0,-2.75),(.55,-.55),arrowprops=dict(A,color=R,connectionstyle="arc3,rad=.25"))
        ax.annotate("",(-.55,-.55),(-1.0,-2.75),arrowprops=dict(A,color=B,connectionstyle="arc3,rad=.25"))
        P={1:(-1.55,1.6),2:(1.55,1.6),3:(1.55,-1.6),4:(-1.55,-1.6)}
        for k,v in ok_et.items(): x,y=P[k]; ax.text(x+(-.15 if x<0 else .15),y,v,ha="right" if x<0 else "left",va="center",fontsize=10,weight="bold")
        if "kucuk" in et: ax.text(2.0,2.0,et["kucuk"],fontsize=12,weight="bold",ha="left")
        if "buyuk" in et: ax.text(2.0,-2.0,et["buyuk"],fontsize=12,weight="bold",ha="left")
        ax.set_xlim(-4.2,4.6); ax.set_ylim(-4.0,4.0); ax.set_aspect("equal"); ax.axis("off")
    return (f,(3.8,3.6))
def damar_ciz(et=("K","L","M"),sira=("atar","toplar","kilcal"),ad=False):
    AD={"atar":"Atardamar","toplar":"Toplardamar","kilcal":"Kılcal damar"}
    def f(ax):
        for i,(e,d) in enumerate(zip(et,sira)):
            x=i*3.0
            if d=="atar": ax.add_patch(Circle((x,0),1.0,fc="#c62828",ec="#7f0000")); ax.add_patch(Circle((x,0),.45,fc="#ffcdd2",ec="#7f0000"))
            elif d=="toplar":
                ax.add_patch(matplotlib.patches.Ellipse((x,0),2.1,1.6,fc="#1565c0",ec="#0d47a1")); ax.add_patch(matplotlib.patches.Ellipse((x,0),1.75,1.25,fc="#bbdefb",ec="#0d47a1"))
                ax.plot([x-.85,x-.1],[.3,-.05],c="#0d47a1",lw=2); ax.plot([x+.85,x+.1],[.3,-.05],c="#0d47a1",lw=2)
            else: ax.add_patch(Circle((x,0),.35,fc="#ffcdd2",ec="#c62828",lw=1)); ax.add_patch(Circle((x,0),.1,fc="#e57373",ec="none"))
            ax.text(x,-1.35,e+(("\n"+AD[d]) if ad else ""),ha="center",va="top",fontsize=11,weight="bold")
        ax.set_xlim(-1.4,(len(et)-1)*3.0+1.4); ax.set_ylim(-2.2,1.2); ax.set_aspect("equal"); ax.axis("off")
    return (f,(min(2.2*len(et)+.4,8),2.2))
def kan_tup(et=("Plazma","Kan hücreleri"),oran=(55,45),yuzde=True):
    def f(ax):
        p=oran[0]/100*4
        ax.add_patch(Rectangle((0,0),1,4-p,fc="#b71c1c",ec="none")); ax.add_patch(Rectangle((0,4-p),1,p,fc="#fff59d",ec="none"))
        ax.add_patch(Rectangle((0,0),1,4.4,fc="none",ec="#555",lw=1.5))
        ax.plot([1.05,1.4],[4-p/2]*2,c="#555",lw=.8); ax.text(1.45,4-p/2,et[0]+(f" (%{oran[0]})" if yuzde else ""),va="center",fontsize=10)
        ax.plot([1.05,1.4],[(4-p)/2]*2,c="#555",lw=.8); ax.text(1.45,(4-p)/2,et[1]+(f" (%{oran[1]})" if yuzde else ""),va="center",fontsize=10)
        ax.set_xlim(-.5,5.2); ax.set_ylim(-.2,4.6); ax.set_aspect("equal"); ax.axis("off")
    return (f,(3.4,2.8))
SAPKA_R={"beyaz":"#ffffff","kirmizi":"#e53935","siyah":"#212121","sari":"#fdd835","yesil":"#43a047","mavi":"#1e88e5"}
def sapka_ciz(renkler,et):
    def f(ax):
        for i,(r,e) in enumerate(zip(renkler,et)):
            x=i*2.2; c=SAPKA_R.get(r,"#eeeeee")
            ax.add_patch(matplotlib.patches.Ellipse((x,0),1.9,.45,fc=c,ec="#333",lw=1.3))
            ax.add_patch(matplotlib.patches.FancyBboxPatch((x-.55,0),1.1,.9,boxstyle="round,pad=0,rounding_size=.25",fc=c,ec="#333",lw=1.3))
            ax.text(x,-.6,e,ha="center",va="top",fontsize=10,weight="bold")
        ax.set_xlim(-1.2,(len(et)-1)*2.2+1.2); ax.set_ylim(-1.3,1.1); ax.set_aspect("equal"); ax.axis("off")
    return (f,(min(1.4*len(et)+.4,9),1.6))
SL_POS={"burun":(.35,9.1),"yutak":(-.25,8.5),"girtlak":(0,7.6),"soluk_borusu":(0,6.6),"brons":(.75,5.35),"bronscuk":(-1.6,4.4),"akciger":(2.2,4.2),"diyafram":(0,2.05),"alveol":(-2.3,3.4)}
def solunum_sema(et,iki_yon=None):
    """et: {yapı: etiket}"""
    def f(ax):
        from matplotlib.patches import Ellipse, Polygon
        ax.add_patch(Polygon([(-.2,9.5),(.6,9.3),(.4,8.9),(-.2,8.8)],closed=True,fc="#ffccbc",ec="#bf360c"))
        ax.plot([-.25,-.25,0,0],[8.9,8.2,7.9,5.8],c="#bf360c",lw=9,solid_capstyle="round"); ax.plot([-.25,-.25,0,0],[8.9,8.2,7.9,5.8],c="#ffccbc",lw=6)
        ax.add_patch(Ellipse((0,7.6),.6,.45,fc="#ffab91",ec="#bf360c"))
        for k in range(8): ax.plot([-.13,.13],[7.2-k*.18]*2,c="#bf360c",lw=1)
        for s in (-1,1):
            ax.add_patch(Ellipse((s*1.75,4.1),2.6,3.7,fc="#f8bbd0",ec="#ad1457",lw=1.5,alpha=.9))
            ax.plot([0,s*.9],[5.8,5.0],c="#bf360c",lw=6); ax.plot([0,s*.9],[5.8,5.0],c="#ffccbc",lw=3.5)
            for a in (-.6,0,.6):
                x2,y2=s*(.9+.7),5.0-.9+a; ax.plot([s*.9,x2],[5.0,y2],c="#ad1457",lw=2)
                for b in (-.25,.25): ax.plot([x2,x2+s*.45],[y2,y2+b],c="#ad1457",lw=1); ax.add_patch(Circle((x2+s*.5,y2+b*1.1),.09,fc="#e91e63",ec="none"))
        t=np.linspace(-3.4,3.4,60); ax.plot(t,2.05+.0*t+ (0.45*np.cos(t/3.4*np.pi/2)),c="#6d4c41",lw=4)
        for k,lab in et.items():
            x,y=SL_POS[k]; sag=x>=0 and k not in("yutak",)
            if k=="diyafram": y=2.4; x=1.5
            tx=3.9 if sag else -3.9
            ax.plot([x,tx-(.1 if sag else -.1)],[y,y],c="#555",lw=.8); ax.plot(x,y,"o",ms=3,c="#333")
            ax.text(tx,y,lab,ha="left" if sag else "right",va="center",fontsize=10,weight="bold")
        ax.set_xlim(-6,6); ax.set_ylim(1.4,9.8); ax.set_aspect("equal"); ax.axis("off")
    return (f,(4.4,3.8))
def alveol_ciz(et=("O₂","CO₂"),ad=True,oksuz=False):
    def f(ax):
        ax.add_patch(Circle((0,0),1.6,fc="#fce4ec",ec="#ad1457",lw=2)); ax.plot([0,0],[1.6,3],c="#ad1457",lw=6); ax.plot([0,0],[1.6,3],c="#fce4ec",lw=4)
        t=np.linspace(-.9*np.pi,-.1*np.pi,60); ax.plot(1.85*np.cos(t),1.85*np.sin(t),c="#1e88e5",lw=10,alpha=.7)
        ax.plot(1.85*np.cos(t[:30]),1.85*np.sin(t[:30]),c="#1e88e5",lw=10); ax.plot(1.85*np.cos(t[30:]),1.85*np.sin(t[30:]),c="#e53935",lw=10)
        if not oksuz:
            ok(ax,(-.3,-.6),(-.5,-1.75),"#e53935"); ax.text(-.25,-.35,et[0],fontsize=12,weight="bold",color="#e53935",ha="center")
            ok(ax,(.9,-1.75),(.6,-.6),"#1e88e5"); ax.text(.75,-.35,et[1],fontsize=12,weight="bold",color="#1e88e5",ha="center")
        if ad:
            ax.text(0,.6,"Alveol",ha="center",fontsize=11,weight="bold"); ax.text(-2.4,-1.4,"Kılcal\ndamar",ha="right",fontsize=10)
        bos(ax,(-3.6,3.0),(-2.4,3.1))
    return (f,(3.6,3.0))
def nefes_ciz(durumlar,et=None):
    """durumlar: 'al' veya 'ver' listesi; göğüs kafesi, akciğer, diyafram"""
    def f(ax):
        for i,d in enumerate(durumlar):
            x0=i*5; sk=1.15 if d=="al" else .85
            ax.add_patch(Ellipse((x0,0),4.0*(1.08 if d=="al" else 1),4.6,fc="none",ec="#8d6e63",lw=2))
            for k in range(5): ax.add_patch(Ellipse((x0,1.4-k*.65),3.9*(1.08 if d=="al" else 1),.5,fc="none",ec="#bcaaa4",lw=1.2))
            for s in (-1,1): ax.add_patch(Ellipse((x0+s*.85,.3),1.3*sk,2.6*sk,fc="#f8bbd0",ec="#ad1457"))
            ax.plot([x0,x0],[2.4,1.4],c="#bf360c",lw=4)
            xs=np.linspace(-2,2,40); h=.15 if d=="al" else .9
            ax.plot(x0+xs,-1.9+h*np.cos(xs/2*np.pi/2),c="#6d4c41",lw=4)
            if d=="al": ok(ax,(x0,3.3),(x0,2.5),"#1e88e5"); ok(ax,(x0,-1.4),(x0,-2.1),"#6d4c41")
            else: ok(ax,(x0,2.5),(x0,3.3),"#e53935"); ok(ax,(x0,-2.1),(x0,-1.3),"#6d4c41")
            if et: ax.text(x0,-3.0,et[i],ha="center",fontsize=12,weight="bold")
        bos(ax,(-2.6,5*len(durumlar)-2.4),(-3.4,3.5))
    from matplotlib.patches import Ellipse
    return (f,(2.6*len(durumlar),3.0))
def model_ciz(durumlar,et=None):
    """fanus modeli: balonlar akciğer, lastik zar diyafram. durum 'cek' (aşağı) / 'it' (yukarı)"""
    def f(ax):
        from matplotlib.patches import Ellipse
        for i,d in enumerate(durumlar):
            x0=i*4.6; ax.plot([x0-1.6,x0-1.6,x0-.3],[-1.5,1.8,2.4],c="#546e7a",lw=2); ax.plot([x0+1.6,x0+1.6,x0+.3],[-1.5,1.8,2.4],c="#546e7a",lw=2)
            ax.plot([x0,x0],[2.9,1.2],c="#795548",lw=3); ax.plot([x0,x0-.5],[1.2,.9],c="#795548",lw=2); ax.plot([x0,x0+.5],[1.2,.9],c="#795548",lw=2)
            r=.65 if d=="cek" else .35
            for s in (-1,1): ax.add_patch(Ellipse((x0+s*.6,.9-r),r*1.3,r*2,fc="#f48fb1",ec="#ad1457"))
            yy=-2.1 if d=="cek" else -.9; ax.plot([x0-1.6,x0,x0+1.6],[-1.5,yy,-1.5],c="#ff7043",lw=3)
            ax.plot([x0,x0],[yy,yy-.7],c="#333",lw=2); ok(ax,(x0+.5,yy-.1),(x0+.5,yy-.8) if d=="cek" else (x0+.5,yy+.6),"#333")
            if et: ax.text(x0,-3.3,et[i],ha="center",fontsize=12,weight="bold")
        bos(ax,(-2.2,4.6*len(durumlar)-2.4),(-3.7,3.2))
    return (f,(2.5*len(durumlar),3.0))
BS_POS={"bobrek":(-1.5,3.0),"ureter":(-.95,1.6),"kese":(0,.35),"uretra":(0,-.55),"atar":(-.12,3.8),"toplar":(.25,3.8)}
def bosaltim_sema(et,damar=True):
    def f(ax):
        from matplotlib.patches import Ellipse
        if damar:
            ax.plot([-.12,-.12],[4.6,.9],c="#e53935",lw=5); ax.plot([.25,.25],[4.6,.9],c="#1e88e5",lw=5)
            for s in (-1,1): ax.plot([-.12,s*1.2],[3.15,3.15],c="#e53935",lw=2.5); ax.plot([.25,s*1.2],[2.85,2.85],c="#1e88e5",lw=2.5)
        for s in (-1,1):
            ax.add_patch(Ellipse((s*1.5,3.0),1.0,1.7,fc="#a1887f",ec="#4e342e",lw=1.5)); ax.add_patch(Ellipse((s*1.15,3.0),.3,.6,fc="#ffe0b2",ec="#4e342e"))
            ax.plot([s*1.1,s*.9,s*.35],[2.7,1.6,.6],c="#f9a825",lw=3)
        ax.add_patch(Ellipse((0,.3),1.1,.9,fc="#fff59d",ec="#f9a825",lw=1.5)); ax.plot([0,0],[-.15,-.9],c="#f9a825",lw=3)
        for k,lab in et.items():
            x,y=BS_POS[k]; sag=k in("kese","uretra","toplar")
            if k=="ureter": x,y=-.92,1.6
            tx=2.7 if sag else -2.7
            ax.plot([x,tx-(.1 if sag else -.1)],[y,y],c="#555",lw=.8); ax.plot(x,y,"o",ms=3,c="#333")
            ax.text(tx,y,lab,ha="left" if sag else "right",va="center",fontsize=10,weight="bold")
        ax.set_xlim(-5,5); ax.set_ylim(-1.1,4.8); ax.set_aspect("equal"); ax.axis("off")
    return (f,(4.0,2.6))
def atik_organ(organlar,et=None,atik=None):
    """organlar: listesi ('bobrek','deri','akciger','karaciger','kalin'); basit ikonlarla yan yana"""
    def f(ax):
        from matplotlib.patches import Ellipse, Rectangle, Polygon
        for i,o in enumerate(organlar):
            x=i*2.6
            if o=="bobrek": ax.add_patch(Ellipse((x,0),1.0,1.6,fc="#a1887f",ec="#4e342e"))
            elif o=="deri":
                ax.add_patch(Rectangle((x-.9,-.6),1.8,1.0,fc="#ffccbc",ec="#bf360c"))
                for d in (-.5,0,.5): ax.add_patch(Circle((x+d,.6),.12,fc="#4fc3f7",ec="none"))
            elif o=="akciger":
                for s in (-1,1): ax.add_patch(Ellipse((x+s*.45,0),.75,1.5,fc="#f8bbd0",ec="#ad1457"))
            elif o=="karaciger": ax.add_patch(Polygon([(x-1,.6),(x+1,.4),(x+.3,-.6),(x-.9,-.5)],closed=True,fc="#8d6e63",ec="#4e342e"))
            elif o=="kalin": ax.plot([x-.8,x-.8,x+.8,x+.8],[-.7,.6,.6,-.7],c="#ad1457",lw=10); ax.plot([x-.8,x-.8,x+.8,x+.8],[-.7,.6,.6,-.7],c="#f8bbd0",lw=7)
            if et: ax.text(x,-1.25,et[i],ha="center",fontsize=11,weight="bold")
            if atik: ax.text(x,1.25,atik[i],ha="center",fontsize=9,bbox=dict(fc="#fffde7",ec="#999"))
        bos(ax,(-1.4,2.6*len(organlar)-1.2),(-1.6,1.7))
    return (f,(1.7*len(organlar),2.2))
KR_N={"Hava":1.0,"Su":1.33,"Cam":1.5,"Elmas":2.4,"Zeytinyağı":1.47,"Alkol":1.36,"X":1.2,"Y":1.6,"K":1.0,"L":1.5}
KR_R={"Hava":"#ffffff","Su":"#bbdefb","Cam":"#cfd8dc","Elmas":"#e1bee7","Zeytinyağı":"#fff59d","Alkol":"#e0f7fa","X":"#e8f5e9","Y":"#c8e6c9","K":"#ffffff","L":"#cfd8dc"}
def _kr(ax,x0,ust,alt,aci,secenek=None,kirilan=True,normal=True,et_aci=False,ok_yon=1,ad=True,L=2.2):
    import math
    n1,n2=KR_N[ust],KR_N[alt]
    ax.add_patch(Rectangle((x0-2.6,0),5.2,2.6,fc=KR_R[ust],ec="none")); ax.add_patch(Rectangle((x0-2.6,-2.6),5.2,2.6,fc=KR_R[alt],ec="none"))
    ax.plot([x0-2.6,x0+2.6],[0,0],c="#333",lw=1.5)
    if normal: ax.plot([x0,x0],[-2.4,2.4],c="#777",ls="--",lw=1)
    a=math.radians(aci); sx,sy=x0-L*math.sin(a),L*math.cos(a)
    ok(ax,(sx,sy),(x0-.02,0.02),"#e53935"); ax.plot([sx,x0],[sy,0],c="#e53935",lw=2)
    if kirilan:
        s=n1/n2*math.sin(a); b=math.asin(min(1,s))
        ex,ey=x0+L*math.sin(b),-L*math.cos(b); ax.plot([x0,ex],[0,ey],c="#e53935",lw=2); ok(ax,(x0+(ex-x0)*.5,ey*.5),(ex,ey),"#e53935")
    if secenek:
        for lab,ang in secenek:
            b=math.radians(ang); ex,ey=x0+L*math.sin(b),-L*math.cos(b); ax.plot([x0,ex],[0,ey],c="#1e88e5",lw=1.6,ls="-")
            ax.text(ex+.15*math.sin(b),ey-.2,lab,fontsize=11,weight="bold",color="#1565c0",ha="center")
    if ad:
        ax.text(x0+2.5,1.0,ust,ha="right",fontsize=10,weight="bold"); ax.text(x0+2.5,-1.0,alt,ha="right",fontsize=10,weight="bold")
    if et_aci: ax.text(x0-.45,.75,"α",fontsize=12,color="#c62828"); ax.text(x0+.25,-.9,"β",fontsize=12,color="#c62828")
def kirilma_ciz(paneller,et=None,gen=None):
    """paneller: [(ust,alt,aci,dict(opsiyonlar))]"""
    def f(ax):
        for i,p in enumerate(paneller):
            ust,alt,aci=p[:3]; kw=p[3] if len(p)>3 else {}
            _kr(ax,i*5.8,ust,alt,aci,**kw)
            if et: ax.text(i*5.8,-3.1,et[i],ha="center",fontsize=12,weight="bold")
        ax.set_xlim(-2.8,5.8*len(paneller)-3.0); ax.set_ylim(-3.5 if et else -2.8,2.8); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (2.6*len(paneller),2.6))
def kalem_bardak(et=None,su=True):
    def f(ax):
        ax.plot([-1,-1,1,1],[2.2,-1.5,-1.5,2.2],c="#555",lw=2)
        if su: ax.add_patch(Rectangle((-1,-1.5),2,2.3,fc="#bbdefb",ec="none")); ax.plot([-1,1],[.8,.8],c="#1e88e5",lw=1.5)
        ax.plot([-1.4,-.15],[3.0,.8],c="#f9a825",lw=6,solid_capstyle="round")
        if su: ax.plot([.1,.75],[.8,-1.3],c="#f9a825",lw=6,solid_capstyle="round")
        else: ax.plot([-.15,.95],[.8,-1.1],c="#f9a825",lw=6,solid_capstyle="round")
        if et: ax.text(0,-2.1,et,ha="center",fontsize=11,weight="bold")
        bos(ax,(-2.2,2.2),(-2.5,3.3))
    return (f,(2.2,2.6))

# ---- dallanmış ağaç çeşitlendirmesi (22.12.2026): karar anahtarı, tablo, bilgi zinciri, çizelge ve şemalar
def sm_sar(t,n):
    import textwrap
    return "\n".join(textwrap.fill(s,n,break_long_words=False) for s in str(t).split("\n"))
def sm_anahtar(adimlar,son,gen=(6,4),n=30,m=20,basla=None):
    """Ayırt etme anahtarı. adimlar: [(soru, sağa giden yanıt, sağdaki sonuç)]; aşağı inen ok öteki yanıttır. son: en alttaki sonuç."""
    def f(ax):
        k=len(adimlar); y0=0
        if basla: ax.text(2.5,1.05,basla,ha="center",va="center",fontsize=10,weight="bold"); ax.annotate("",(2.5,.52),(2.5,.88),arrowprops=dict(arrowstyle="-|>",lw=1.4,color="#444"))
        for i,(s,yan,sonuc) in enumerate(adimlar):
            y=-i*1.75; bosk=s=="?"
            ax.add_patch(matplotlib.patches.FancyBboxPatch((.15,y-.5),4.7,1.0,boxstyle="round,pad=.02,rounding_size=.12",fc="#fff9c4" if bosk else "#e3f2fd",ec="#1565c0",lw=1.3))
            ax.text(2.5,y,sm_sar(s,n),ha="center",va="center",fontsize=16 if bosk else 10,weight="bold" if bosk else "normal")
            ax.annotate("",(6.35,y),(4.9,y),arrowprops=dict(arrowstyle="-|>",lw=1.4,color="#444")); ax.text(5.6,y+.12,yan,ha="center",va="bottom",fontsize=10,weight="bold")
            ax.add_patch(matplotlib.patches.FancyBboxPatch((6.4,y-.42),3.4,.84,boxstyle="round,pad=.02,rounding_size=.12",fc="#e8f5e9",ec="#2e7d32",lw=1.3))
            ax.text(8.1,y,sm_sar(sonuc,m),ha="center",va="center",fontsize=10,weight="bold")
            ax.annotate("",(2.5,y-1.22),(2.5,y-.53),arrowprops=dict(arrowstyle="-|>",lw=1.4,color="#444"))
            ax.text(2.65,y-.87,"Hayır" if yan=="Evet" else "Evet",ha="left",va="center",fontsize=10,weight="bold")
        y=-k*1.75
        ax.add_patch(matplotlib.patches.FancyBboxPatch((.8,y-.42),3.4,.84,boxstyle="round,pad=.02,rounding_size=.12",fc="#e8f5e9",ec="#2e7d32",lw=1.3))
        ax.text(2.5,y,sm_sar(son,m),ha="center",va="center",fontsize=10,weight="bold")
        ax.set_xlim(0,9.95); ax.set_ylim(y-.55,1.3 if basla else .62); ax.axis("off")
    return (f,gen)
def sm_tablo(baslik,satir,gw,gen=(6,2.4),fs=9.5):
    """Hücre metinleri sarılan tablo; gw: sütun genişlik oranları."""
    def f(ax):
        X=np.cumsum([0]+[g/sum(gw) for g in gw]); wr=[max(5,int(gen[0]*13.2*9/fs*g/sum(gw))-2) for g in gw]
        rows=[[sm_sar(c,wr[j]) for j,c in enumerate(r)] for r in [baslik]+satir]; hs=[max(c.count("\n")+1 for c in r)+.8 for r in rows]; y=1
        for i,r in enumerate(rows):
            h=hs[i]/sum(hs)
            for j,c in enumerate(r):
                ax.add_patch(Rectangle((X[j],y-h),X[j+1]-X[j],h,fc="#dbe8f5" if i==0 else "white",ec="#555",lw=1))
                ax.text((X[j]+X[j+1])/2,y-h/2,c,ha="center",va="center",fontsize=fs,weight="bold" if i==0 or j==0 else "normal")
            y-=h
        ax.set_xlim(-.005,1.005); ax.set_ylim(-.01,1.01); ax.axis("off")
    return (f,gen)
def sm_zincir(kartlar,gen=(6,5.2),n=62):
    """Bir bilginin elden ele geçişi: [(kaynak, metin)] yukarıdan aşağıya."""
    def f(ax):
        for i,(ad,t) in enumerate(kartlar):
            y=-i*1.5
            ax.add_patch(Rectangle((0,y-.5),10,1.0,fc="white",ec="#555",lw=1.1)); ax.add_patch(Rectangle((0,y-.5),2.3,1.0,fc="#ffe0b2",ec="#555",lw=1.1))
            ax.text(1.15,y,sm_sar(ad,13),ha="center",va="center",fontsize=9.5,weight="bold"); ax.text(6.15,y,sm_sar(t,n),ha="center",va="center",fontsize=9.5)
            if i<len(kartlar)-1: ax.annotate("",(1.15,y-.98),(1.15,y-.53),arrowprops=dict(arrowstyle="-|>",lw=1.8,color="#444"))
        ax.set_xlim(-.05,10.05); ax.set_ylim(-(len(kartlar)-1)*1.5-.55,.55); ax.axis("off")
    return (f,gen)
def sm_is_cizelgesi(satirlar,saatler,lejant,gen=(6.2,3.6)):
    """Zaman çizelgesi. satirlar: [(ad,[(baş,bit,tür)])]; saatler: [(dakika,etiket)]; lejant: {tür:(ad,renk,tarama)}"""
    def f(ax):
        k=len(satirlar)
        for i,(ad,isl) in enumerate(satirlar):
            y=k-1-i
            for j,(b,s,t) in enumerate(isl):
                _,c,h=lejant[t]; ax.add_patch(Rectangle((b,y+(.02 if j%2==0 else -.34)),s-b,.32,fc=c,ec="#333",lw=1,hatch=h))
            ax.axhline(y-.5,c="#bbb",lw=.8)
        for d_,e in saatler: ax.axvline(d_,c="#ccc",lw=.8,ls=":",zorder=0)
        ax.set_yticks(range(k)); ax.set_yticklabels([a for a,_ in satirlar][::-1],fontsize=11,weight="bold"); ax.set_xticks([a for a,_ in saatler]); ax.set_xticklabels([b for _,b in saatler],fontsize=9)
        ax.set_xlim(saatler[0][0],saatler[-1][0]); ax.set_ylim(-.5,k-.5); ax.tick_params(length=0)
        ax.legend(handles=[Rectangle((0,0),1,1,fc=c,ec="#333",hatch=h,label=a) for a,c,h in lejant.values()],loc="upper center",bbox_to_anchor=(.5,-.12),ncol=2,fontsize=9,frameon=False)
    return (f,gen)
def sm_arti_parca(parcalar,gen=(6.2,4.6)):
    """Periyodik tablodan kesilmiş artı biçimli parçalar: [(ad,(üst,sol,orta,sağ,alt))]"""
    def f(ax):
        for i,(ad,(u,s,o_,r,a)) in enumerate(parcalar):
            x,y=(i%2)*4.6,-(i//2)*3.7
            for dx,dy,v in ((0,1,u),(-1,0,s),(0,0,o_),(1,0,r),(0,-1,a)):
                ax.add_patch(Rectangle((x+dx-.5,y+dy-.5),1,1,fc="#fff9c4" if (dx,dy)==(0,0) else "white",ec="#333",lw=1.4)); ax.text(x+dx,y+dy,str(v),ha="center",va="center",fontsize=13,weight="bold")
            ax.text(x-1.55,y+1.05,ad,fontsize=14,weight="bold",color="#1565c0",ha="center",va="center")
        ax.set_xlim(-2,6.3); ax.set_ylim(-5.4,1.7); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def sm_ray(gen=(6,3.4)):
    """Tren yolu kesiti: tekerlek, ray, geniş travers, taş dolgu."""
    def f(ax):
        r=np.random.RandomState(4)
        ax.add_patch(Rectangle((-5.2,-2.3),10.4,1.35,fc="#e0e0e0",ec="none"))
        for _ in range(230): ax.add_patch(matplotlib.patches.Ellipse((r.uniform(-5.1,5.1),r.uniform(-2.2,-1.05)),r.uniform(.25,.5),r.uniform(.18,.32),angle=r.uniform(0,180),fc=r.choice(["#9e9e9e","#bdbdbd","#8d8d8d"]),ec="#555",lw=.5))
        ax.add_patch(Rectangle((-4.1,-.95),8.2,.55,fc="#a1887f",ec="#4e342e",lw=1.4))
        for x in (-2,2):
            ax.add_patch(matplotlib.patches.Polygon([(x-.6,-.4),(x+.6,-.4),(x+.55,-.25),(x+.12,-.18),(x+.12,.3),(x+.25,.36),(x+.25,.55),(x-.25,.55),(x-.25,.36),(x-.12,.3),(x-.12,-.18),(x-.55,-.25)],fc="#78909c",ec="#263238",lw=1.2))
            ax.add_patch(Rectangle((x-.33,.56),.66,1.75,fc="#546e7a",ec="#263238",lw=1.2)); s_=1 if x<0 else -1; ax.add_patch(Rectangle((x+(.33 if x<0 else -.55),.32),.22,1.99,fc="#546e7a",ec="#263238",lw=1.2))
        ax.add_patch(Rectangle((-1.45,1.35),2.9,.32,fc="#90a4ae",ec="#263238",lw=1.2))
        for (x,y,t,tx,ty) in ((2.33,1.6,"Tekerlek",4.6,1.9),(2.25,.05,"Ray",4.6,.6),(3.9,-.65,"Travers",5.9,-.35),(4.7,-1.6,"Taş dolgu",6.2,-1.6)):
            ax.annotate(t,(x,y),(tx,ty),fontsize=10.5,weight="bold",ha="left",va="center",arrowprops=dict(arrowstyle="-",lw=1.1,color="#333"))
        ax.set_xlim(-5.3,8.3); ax.set_ylim(-2.4,2.5); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def sm_tanecik_sise(siseler,gen=(6.2,3.2)):
    """Çözelti şişeleri ve içindeki tanecikler: [(ad,[(etiket,renk,adet)])]"""
    def f(ax):
        for i,(ad,tan) in enumerate(siseler):
            x=i*3.1
            ax.add_patch(matplotlib.patches.FancyBboxPatch((x+.1,0),2.4,3.0,boxstyle="round,pad=.02,rounding_size=.25",fc="#e1f5fe",ec="#333",lw=1.5)); ax.add_patch(Rectangle((x+.85,3.0),.9,.45,fc="white",ec="#333",lw=1.5)); ax.add_patch(Rectangle((x+.78,3.45),1.04,.25,fc="#90a4ae",ec="#333",lw=1.2))
            yer=[(.65,.5),(1.85,.55),(.65,1.5),(1.9,1.5),(.7,2.5),(1.85,2.5)]; k=0; hepsi=[(e,c) for e,c,m in tan for _ in range(m)]; hepsi=hepsi[::2]+hepsi[1::2] if len(tan)>1 else hepsi
            for (e,c),(px,py) in zip(hepsi,yer): ax.add_patch(Circle((x+px,py),.4,fc=c,ec="#333",lw=1)); ax.text(x+px,py,e,ha="center",va="center",fontsize=9 if len(e)<5 else 7,weight="bold")
            ax.text(x+1.3,-.4,ad,ha="center",va="center",fontsize=13,weight="bold",color="#1565c0")
        ax.set_xlim(-.1,3.1*len(siseler)-.4); ax.set_ylim(-.75,3.8); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def sm_yanma(gen=(6.2,3.0)):
    """Bilinmeyen madde + oksijen → karbondioksit ve su (tanecik modeli)."""
    def f(ax):
        K,O_,H="#424242","#ef5350","white"
        def d(x,y,r,c): ax.add_patch(Circle((x,y),r,fc=c,ec="#222",lw=1.1))
        ax.add_patch(matplotlib.patches.FancyBboxPatch((0,.6),1.9,1.9,boxstyle="round,pad=.02,rounding_size=.2",fc="#fff9c4",ec="#333",lw=1.4)); ax.text(.95,1.55,"?",fontsize=24,weight="bold",ha="center",va="center"); ax.text(.95,.15,"Bilinmeyen\nmadde",ha="center",va="center",fontsize=9.5,weight="bold")
        ax.text(2.4,1.55,"+",fontsize=18,weight="bold",ha="center",va="center")
        for y in (2.36,1.84,1.32,.8): d(3.17,y,.23,O_); d(3.57,y,.23,O_)
        ax.text(3.4,.15,"Havadaki\noksijen",ha="center",va="center",fontsize=9.5,weight="bold")
        ax.annotate("",(5.35,1.5),(4.25,1.5),arrowprops=dict(arrowstyle="-|>",lw=2,color="#333")); ax.text(4.8,1.85,"yanma",ha="center",fontsize=9.5)
        for y in (2.1,1.0): d(5.88,y,.23,O_); d(6.72,y,.23,O_); d(6.3,y,.28,K)
        ax.text(6.3,.15,"1. ürün",ha="center",va="center",fontsize=9.5,weight="bold"); ax.text(7.45,1.55,"+",fontsize=18,weight="bold",ha="center",va="center")
        for x,y in ((8.25,2.1),(9.35,2.1),(8.25,1.05),(9.35,1.05)): d(x-.24,y-.2,.17,H); d(x+.24,y-.2,.17,H); d(x,y,.23,O_)
        ax.text(8.8,.15,"2. ürün",ha="center",va="center",fontsize=9.5,weight="bold")
        for x,c,t in ((1.6,K,"Karbon atomu"),(4.4,O_,"Oksijen atomu"),(7.3,H,"Hidrojen atomu")): d(x,-.75,.17,c); ax.text(x+.3,-.75,t,va="center",fontsize=9.5)
        ax.set_xlim(-.1,10); ax.set_ylim(-1.05,2.65); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def sm_kart(kartlar,gen=(6,2.6),n=30):
    """2 sütunlu bilgi kartları: [(ad,metin)]"""
    def f(ax):
        for i,(ad,t) in enumerate(kartlar):
            x,y=(i%2)*5,-(i//2)*1.35
            ax.add_patch(Rectangle((x,y),4.8,1.15,fc="#fffde7",ec="#6d4c41",lw=1.2)); ax.add_patch(Rectangle((x,y),.7,1.15,fc="#ffcc80",ec="#6d4c41",lw=1.2))
            ax.text(x+.35,y+.575,ad,ha="center",va="center",fontsize=13,weight="bold"); ax.text(x+2.75,y+.575,sm_sar(t,n),ha="center",va="center",fontsize=9.5)
        ax.set_xlim(-.05,9.85); ax.set_ylim(-((len(kartlar)-1)//2)*1.35-.05,1.2); ax.axis("off")
    return (f,gen)
def sm_yatay(ad,de,yl,renk="#a1887f",gen=(6,3.4)):
    """Yatay çubuk grafik; değerler çubuk ucunda."""
    def f(ax):
        y=range(len(ad))[::-1]; ax.barh(list(y),de,color=renk,ec="#333",height=.65); ax.set_yticks(list(y)); ax.set_yticklabels(ad,fontsize=10)
        for a,b in zip(y,de): ax.text(b+max(de)*.015,a,str(b),va="center",fontsize=10,weight="bold")
        ax.set_xlim(0,max(de)*1.1); ax.set_xlabel(yl,fontsize=10); ax.grid(axis="x",alpha=.35); ax.set_axisbelow(True); ax.spines[["top","right"]].set_visible(False)
    return (f,gen)
