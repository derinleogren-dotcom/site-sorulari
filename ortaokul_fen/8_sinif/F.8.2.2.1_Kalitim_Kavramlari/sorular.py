KOD="F.8.2.2.1"; AD="Kalıtım ile ilgili kavramları tanımlar."
from ciz import *
import textwrap
import numpy as np
import matplotlib.patches as mp
# ---------------------------------------------------------------- DNA / kromozom / kalıtım çizim yardımcıları (yalnız bu kazanım)
BR={"A":"#ef9a9a","T":"#90caf9","G":"#a5d6a7","C":"#fff176","?":"#eeeeee"}
ES={"A":"T","T":"A","G":"C","C":"G"}
YENI="#e65100"; ESKI="#4e342e"
def _kutu(ax,x,y,t,fc="#e3f2fd",ec="#1565c0",fs=9,w=None,stil="round,pad=.35",kalin=False,z=3):
    ax.text(x,y,t if w is None else textwrap.fill(t,w),ha="center",va="center",fontsize=fs,weight="bold" if kalin else "normal",
            bbox=dict(boxstyle=stil,fc=fc,ec=ec,lw=1.2),zorder=z)
def _ok(ax,a,b,et=None,fs=9,c="#444",lw=1.4,dy=0,dx=0):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",lw=lw,color=c),zorder=2)
    if et: ax.text((a[0]+b[0])/2+dx,(a[1]+b[1])/2+dy,et,ha="center",va="center",fontsize=fs,style="italic",
                   bbox=dict(fc="white",ec="none",pad=.5),zorder=4)
def _no(ax,x,y,t,fs=9.5): ax.text(x,y,t,ha="center",va="center",fontsize=fs,weight="bold",bbox=dict(boxstyle="circle,pad=.22",fc="#fff9c4",ec="#555"),zorder=9)
def _seker(ax,x,y,r=.2,fc="#ffcc80",ec="#5d4037"): ax.add_patch(mp.RegularPolygon((x,y),5,radius=r,fc=fc,ec=ec,lw=1.1,zorder=5))
def _fosfat(ax,x,y,r=.12,fc="#ce93d8",ec="#4a148c"): ax.add_patch(mp.Circle((x,y),r,fc=fc,ec=ec,lw=1.1,zorder=5))
def _baz(ax,x,lo,hi,b,harf=True,w=.38,fs=9):
    lo,hi=min(lo,hi),max(lo,hi)
    ax.add_patch(mp.Rectangle((x-w/2,lo),w,hi-lo,fc=BR.get(b,"#eeeeee"),ec="#333",lw=1,zorder=3))
    if harf and b: ax.text(x,(lo+hi)/2,b,ha="center",va="center",fontsize=fs,weight="bold",zorder=6)
def _lad(ax,x0,y0,ust,alt="oto",s=1.0,ay=0.0,ur=ESKI,ar=ESKI,harf=True,fs=9,numara=(),cerceve=(),vurgu=(),ufc="#ffcc80",afc="#ffcc80"):
    """Yatay DNA merdiveni. ust/alt: dizi (str ya da liste); ' ' ya da None = o konumda nükleotid yok.
    alt='oto' -> tamamlayıcı zincir; alt=None -> tek zincir. ay: zincirleri dikeyde ayırma payı.
    numara: [(etiket, 'f'|'s'|'b', i, 'u'|'a')]; cerceve: [(i,'u'|'a')] kesikli nükleotid çerçevesi;
    vurgu: [(i0,i1,metin,renk)] üst zincirin üstünde köşeli parantez."""
    dx=1.0*s; sy=1.15*s
    ust=list(ust)
    if alt=="oto": alt=[ES.get(b," ") if b not in (None," ") else " " for b in ust]
    elif alt is not None: alt=list(alt)
    for dizi,yy,sg,ec,fc in ((ust,y0+sy+ay,-1,ur,ufc),(alt,y0-sy-ay,1,ar,afc)):
        if dizi is None: continue
        n=len(dizi)
        for i,b in enumerate(dizi):
            if b in (None," "): continue
            x=x0+i*dx
            ax.plot([x-.45*dx,x],[yy,yy],c=ec,lw=2.2*s+.6,zorder=2)
            if i+1<n and dizi[i+1] not in (None," "): ax.plot([x,x+.55*dx],[yy,yy],c=ec,lw=2.2*s+.6,zorder=2)
            _fosfat(ax,x-.45*dx,yy,.12*s); _seker(ax,x,yy,.2*s,fc=fc,ec=ec)
            _baz(ax,x,yy+sg*.2*s,yy+sg*(sy-.04*s),b,harf=harf,w=.38*s,fs=fs)
    for et,k,i,z in numara:
        yy=y0+(sy+ay if z=="u" else -sy-ay); sg=1 if z=="u" else -1; x=x0+i*dx
        if k=="f": px,py=x-.45*dx,yy; lx,ly=px,yy+sg*.62*s
        elif k=="s": px,py=x,yy; lx,ly=px,yy+sg*.62*s
        else: px,py=x,yy-sg*sy*.55; lx,ly=x+.5*dx,py
        ax.plot([px,lx],[py,ly],c="#555",lw=.8,zorder=7); _no(ax,lx,ly,et)
    for i,z in cerceve:
        yy=y0+(sy+ay if z=="u" else -sy-ay); x=x0+i*dx
        lo,hi=(yy-sy-.02*s,yy+.3*s) if z=="u" else (yy-.3*s,yy+sy+.02*s)
        ax.add_patch(mp.FancyBboxPatch((x-.66*dx,lo),.94*dx,hi-lo,boxstyle="round,pad=.03",fc="none",ec="#c62828",ls="--",lw=1.5,zorder=8))
    for i0,i1,t,c in vurgu:
        yy=y0+sy+ay+.42*s; a,b=x0+i0*dx-.6*dx,x0+i1*dx+.3*dx
        ax.plot([a,a,b,b],[yy-.12*s,yy,yy,yy-.12*s],c=c,lw=2,zorder=7); ax.text((a+b)/2,yy+.08*s,t,ha="center",va="bottom",fontsize=9,weight="bold",color=c)
def dna(ust,alt="oto",gen=None,baslik="",ust_et=None,alt_et=None,**k):
    n=len(ust)
    def f(ax):
        _lad(ax,0,0,ust,alt,**k)
        if ust_et: ax.text(-.75,1.15,ust_et,ha="right",va="center",fontsize=9,weight="bold")
        if alt_et: ax.text(-.75,-1.15,alt_et,ha="right",va="center",fontsize=9,weight="bold")
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.set_xlim(-.8-(1.3 if (ust_et or alt_et) else 0),n-.2); ax.set_ylim(-2.1,2.3 if k.get("vurgu") else 1.9); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(6,.42*n+1.4),2.4))
def gosterge(ax,x,y,fs=9):
    """Baz renk göstergesi."""
    for j,b in enumerate("ATGC"):
        ax.add_patch(mp.Rectangle((x+j*1.6,y-.15),.3,.3,fc=BR[b],ec="#333")); ax.text(x+j*1.6+.4,y,{"A":"Adenin","T":"Timin","G":"Guanin","C":"Sitozin"}[b],va="center",fontsize=fs)
def _krom(ax,x,y,h=2.0,w=.3,fc="#90a4ae",ec="#37474f",bant=(),cift=True,sent=.55,et=None):
    """x,y: sentromer; bant: [(oran 0(alt)-1(üst), renk)]"""
    lo=y-h*sent
    xs=(x-w*.56,x+w*.56) if cift else (x,)
    for cx in xs:
        ax.add_patch(mp.FancyBboxPatch((cx-w/2,lo),w,h,boxstyle=f"round,pad=0,rounding_size={w/2}",fc=fc,ec=ec,lw=1.2,zorder=3))
        for o,c in bant: ax.add_patch(mp.Rectangle((cx-w/2+.02,lo+o*h-.06),w-.04,.12,fc=c,ec="none",zorder=4))
    if cift: ax.add_patch(mp.Ellipse((x,y),w*.5,w*.7,fc=ec,ec=ec,zorder=5))
    if et: ax.text(x,lo-.25,et,ha="center",va="top",fontsize=9,weight="bold")
def _hucre(ax,x,y,r=1.0,cekirdek=True,krom=None,fc="#e8f5e9",ec="#2e7d32"):
    ax.add_patch(mp.Ellipse((x,y),2*r,1.7*r,fc=fc,ec=ec,lw=1.5,zorder=1))
    if cekirdek:
        ax.add_patch(mp.Circle((x+.1*r,y),.42*r,fc="#d1c4e9",ec="#4527a0",lw=1.3,zorder=2))
        rng=np.random.RandomState(4)
        if krom=="ip":
            for _ in range(5):
                t=np.linspace(0,1,30); cx,cy=x+.1*r+rng.uniform(-.2,.2)*r,y+rng.uniform(-.2,.2)*r
                ax.plot(cx+.16*r*np.cos(9*t+rng.uniform(0,6))*t,cy+.16*r*np.sin(7*t)*(1-t),c="#4527a0",lw=.8,zorder=3)
        elif krom=="x":
            for (a,b) in ((-.15,.12),(.12,.15),(0,-.15),(.22,-.05)):
                _krom(ax,x+.1*r+a*r,y+b*r,h=.22*r,w=.05*r,fc="#5e35b1",ec="#311b92")
def _nuk_buyuk(ax,x,y,b="A",s=1.0,et=None):
    """Tek nükleotid: fosfat - şeker - baz (soldan sağa)."""
    ax.plot([x-.9*s,x],[y,y],c=ESKI,lw=2,zorder=2); ax.plot([x,x+.5*s],[y,y],c=ESKI,lw=2,zorder=2)
    _fosfat(ax,x-.9*s,y,.28*s); _seker(ax,x,y,.42*s)
    ax.add_patch(mp.Rectangle((x+.5*s,y-.3*s),1.0*s,.6*s,fc=BR.get(b,"#eee"),ec="#333",lw=1.2,zorder=3))
    if b: ax.text(x+1.0*s,y,b,ha="center",va="center",fontsize=11,weight="bold",zorder=6)
def _tohum(ax,x,y,r=.3,renk="sarı",burusuk=False):
    c={"sarı":"#fdd835","yeşil":"#7cb342"}[renk]
    if burusuk:
        t=np.linspace(0,2*np.pi,60); rr=r*(1+.12*np.sin(7*t)+.05*np.cos(13*t))
        ax.add_patch(mp.Polygon(np.c_[x+rr*np.cos(t),y+rr*np.sin(t)],fc=c,ec="#33691e" if renk=="yeşil" else "#9e7c00",lw=1))
    else: ax.add_patch(mp.Circle((x,y),r,fc=c,ec="#33691e" if renk=="yeşil" else "#9e7c00",lw=1))
def agac(ifade,gen=(6.2,4.6),fs=8.5,w=21):
    """Tanılayıcı dallanmış ağaç: 7 ifade (BFS sırası), 8 çıkış."""
    def f(ax):
        ax.set_xlim(-.4,12.6); ax.set_ylim(.2,7.8); ax.axis("off")
        X=[1.55,5.25,8.95]; ys=[[4],[6,2],[7,5,3,1]]; k=0
        for lv in range(3):
            for j,y in enumerate(ys[lv]):
                _kutu(ax,X[lv],y,ifade[k],w=w,fs=fs,fc="#e3f2fd"); k+=1
                hed=[(X[lv+1]-1.45,yy) for yy in ys[lv+1][2*j:2*j+2]] if lv<2 else [(11.6,y+.42),(11.6,y-.42)]
                for n,((tx,ty),et) in enumerate(zip(hed,("D","Y"))):
                    a=(X[lv]+1.45,y); ax.annotate("",(tx,ty),a,arrowprops=dict(arrowstyle="-|>",lw=1.1,color="#555"))
                    ax.text((a[0]+tx)/2,(a[1]+ty)/2+(.22 if et=="D" else -.22),et,ha="center",va="center",fontsize=9,weight="bold",
                            color="#2e7d32" if et=="D" else "#c62828")
                    if lv==2: ax.text(tx+.45,ty,str(2*j+n+1),ha="center",va="center",fontsize=9,weight="bold",
                                      bbox=dict(boxstyle="circle,pad=.25",fc="#fff9c4",ec="#555"))
        ax.text(12.05,7.7,"Çıkış",ha="center",fontsize=9,weight="bold")
    return (f,gen)
def kartlar(liste,gen=None,fs=10,fc="#fffde7",ec="#8d6e63",w=1.9,h=1.25,ust=None,sut=None):
    """liste: kart metinleri; ust: kartların üstüne yazılacak etiketler (ör. 1, 2, 3)."""
    n=len(liste); sut=sut or n; sat=(n+sut-1)//sut
    def f(ax):
        for i,t in enumerate(liste):
            r,c=divmod(i,sut); x=c*(w+.3); y=-r*(h+.65)
            ax.add_patch(mp.FancyBboxPatch((x,y),w,h,boxstyle="round,pad=.04",fc=fc,ec=ec,lw=1.4))
            ax.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=fs)
            if ust: _no(ax,x+w/2,y+h+.2,ust[i])
        ax.set_xlim(-.15,sut*(w+.3)-.15); ax.set_ylim(-(sat-1)*(h+.65)-.15,h+.5); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen or (min(6,sut*1.25+.3),sat*1.15+.3))
def venn(sol,orta,sag,b1,b2,gen=(5.6,3.7)):
    def f(ax):
        ax.set_xlim(-3.6,3.6); ax.set_ylim(-2.2,2.5); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(mp.Circle((-.95,0),1.95,fc="#bbdefb",ec="#1565c0",alpha=.55,lw=1.5))
        ax.add_patch(mp.Circle((.95,0),1.95,fc="#f8bbd0",ec="#ad1457",alpha=.55,lw=1.5))
        ax.text(-1.7,2.15,b1,ha="center",fontsize=9.5,weight="bold"); ax.text(1.7,2.15,b2,ha="center",fontsize=9.5,weight="bold")
        for xs,L in ((-1.85,sol),(0,orta),(1.85,sag)):
            for i,t in enumerate(L): ax.text(xs,.75-.65*i,t,ha="center",va="center",fontsize=9)
    return (f,gen)
def tab(bas,sat,gen=None,fs=9.5,sut=None,vurgu=()):
    """Okunaklı tablo: bas sütun başlıkları, sat satırlar."""
    def f(ax):
        ax.axis("off"); t=ax.table(cellText=sat,colLabels=bas,loc="center",cellLoc="center",colWidths=sut)
        t.auto_set_font_size(False); t.set_fontsize(fs)
        if not sut: t.auto_set_column_width(list(range(len(bas))))
        t.scale(1,1.55); nl=max(str(b).count("\n")+1 for b in bas)
        for (i,j),c in t.get_celld().items():
            if i==0:
                c.set_facecolor("#dbe8f5"); c.set_text_props(weight="bold")
                if nl>1: c.set_height(c.get_height()*(.35+.65*nl))
            elif (i-1) in vurgu: c.set_facecolor("#fff8e1")
    return (f,gen or (5.6,.36*(len(sat)+1)+.4))
def cubukg(ad,de,yl,renk="#5c6bc0",ylim=None,gen=(5.4,3.0),xl=None,baslik=None,et=True,fs=9):
    def f(ax):
        ax.bar(ad,de,color=renk,ec="#222",width=.6); ax.set_ylabel(yl,fontsize=9.5); ax.spines[["top","right"]].set_visible(False)
        if xl: ax.set_xlabel(xl,fontsize=9.5)
        if ylim: ax.set_ylim(*ylim)
        if baslik: ax.set_title(baslik,fontsize=10)
        ax.tick_params(labelsize=fs)
        if et:
            for i,v in enumerate(de): ax.text(i,v+max(de)*.02,f"{v:g}".replace(".",","),ha="center",va="bottom",fontsize=9)
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_: f"{v:g}".replace(".",",")))
    return (f,gen)
import matplotlib.ticker
def harita(dugum,kenar,gen=(6,3.4),xl=None,yl=None,fs=9):
    """Kavram haritası. dugum: {ad:(x,y,metin,renk)}; kenar: [(a,b,etiket)]"""
    def f(ax):
        for a,b,e in kenar:
            xa,ya=dugum[a][:2]; xb,yb=dugum[b][:2]; v=np.array([xb-xa,yb-ya]); u=v/np.linalg.norm(v)
            _ok(ax,(xa+u[0]*.55,ya+u[1]*.32),(xb-u[0]*.55,yb-u[1]*.32),e,fs=8.6)
        for k,(x,y,t,c) in dugum.items(): _kutu(ax,x,y,t,fc=c,ec="#555",fs=fs,kalin=True)
        if xl: ax.set_xlim(*xl)
        if yl: ax.set_ylim(*yl)
        ax.axis("off")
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

# ---- bu kazanıma özgü çizimler: bezelye bitkisi, bakla, çiçek, gen taşıyan kromozom çifti
def _cicek(ax,x,y,r=.3,renk="mor",z=5):
    c={"mor":("#9c27b0","#4a148c"),"beyaz":("#fafafa","#9e9e9e")}[renk]
    for k in range(5):
        a=np.pi/2+k*2*np.pi/5; ax.add_patch(mp.Circle((x+.55*r*np.cos(a),y+.55*r*np.sin(a)),.48*r,fc=c[0],ec=c[1],lw=1,zorder=z))
    ax.add_patch(mp.Circle((x,y),.25*r,fc="#fdd835",ec="#9e7c00",lw=.8,zorder=z+1))
def _bakla(ax,x,y,L=1.6,renk="yeşil",bogumlu=False,h=.32,n=5,z=4):
    c={"yeşil":("#7cb342","#33691e"),"sarı":("#fdd835","#9e7c00")}[renk]
    t=np.linspace(0,1,120); w=h*np.sin(np.pi*t)**.55
    if bogumlu: w=w*(1-.42*np.cos(2*np.pi*n*t)**2*(np.sin(np.pi*t)>.2))
    else: w=w*(1+.06*np.sin(2*np.pi*n*t))
    xs=x-L/2+L*t; ax.add_patch(mp.Polygon(np.r_[np.c_[xs,y+w],np.c_[xs[::-1],y-w[::-1]]],fc=c[0],ec=c[1],lw=1.2,zorder=z))
    ax.plot([x-L/2-.15,x-L/2],[y+.05,y],c="#33691e",lw=1.5,zorder=z)
def _bitki(ax,x,y,boy=2.0,cicek="mor",uc=False,yaprak=True,s=1.0):
    ax.plot([x,x],[y,y+boy],c="#558b2f",lw=2.4*s,zorder=2)
    ax.add_patch(mp.Rectangle((x-.5*s,y-.12*s),1.0*s,.12*s,fc="#8d6e63",ec="none",zorder=1))
    n=max(2,int(boy/.55))
    for i in range(1,n):
        yy=y+i*boy/n; sg=1 if i%2 else -1
        if yaprak: ax.add_patch(mp.Ellipse((x+sg*.26*s,yy),.42*s,.2*s,angle=sg*25,fc="#9ccc65",ec="#33691e",lw=.9,zorder=3))
        if not uc and i>=1: _cicek(ax,x-sg*.24*s,yy+.08*s,.17*s,cicek)
    if uc:
        for dx in (-.16,0,.16): _cicek(ax,x+dx*s,y+boy+.12*s+(.06 if dx==0 else 0)*s,.17*s,cicek)
def _krom_gen(ax,x,y,h=2.4,w=.42,genler=(),fc="#90caf9",ec="#1565c0",yan="sag",fs=10):
    """Tek kromatitli kromozom; genler: [(oran 0-1 alttan, harf)]"""
    lo=y-h/2
    ax.add_patch(mp.FancyBboxPatch((x-w/2,lo),w,h,boxstyle=f"round,pad=0,rounding_size={w/2}",fc=fc,ec=ec,lw=1.4,zorder=3))
    for o,hrf in genler:
        yy=lo+o*h; ax.add_patch(mp.Rectangle((x-w/2+.02,yy-.07),w-.04,.14,fc="#37474f",ec="none",zorder=4))
        ax.text(x+(w/2+.18 if yan=="sag" else -w/2-.18),yy,hrf,ha="left" if yan=="sag" else "right",va="center",fontsize=fs,weight="bold",zorder=5)
def kcift(g1,g2,et=None,gen=(2.6,3.0),fc=("#90caf9","#f8bbd0"),ust=("Anneden gelen","Babadan gelen")):
    """Karşılıklı kromozom çifti; g1,g2: [(oran,harf)]"""
    def f(ax):
        _krom_gen(ax,0,0,genler=g1,fc=fc[0],ec="#1565c0",yan="sol"); _krom_gen(ax,1.0,0,genler=g2,fc=fc[1],ec="#ad1457",yan="sag")
        if ust: ax.text(-.05,1.3,ust[0].replace(" ","\n"),ha="center",va="bottom",fontsize=9); ax.text(1.05,1.3,ust[1].replace(" ","\n"),ha="center",va="bottom",fontsize=9)
        if et: ax.text(.5,-1.6,et,ha="center",fontsize=10,weight="bold")
        ax.set_xlim(-1.1,2.1); ax.set_ylim(-1.85,2.0); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)


# ===================== TEST =====================
# 1
CIZ["P01"]=harita({"a":(0,3.2,"Kalıtım","#e3f2fd"),"k":(0,1.6,"K","#fff59d"),"l":(4.2,1.6,"L","#fff59d"),
                   "m":(1.6,-.1,"M","#fff59d"),"n":(5.2,-.1,"Melez döl","#e3f2fd"),"g":(4.2,3.2,"Gen","#e3f2fd")},
                  [("a","k","anne-babadan yavruya\naktarılan"),("g","k","oluşumunu\nsağlar"),("g","l","her karakter için\nbir"),
                   ("l","m","genleri aynıysa"),("l","n","genleri farklıysa")],gen=(5.6,3.4),xl=(-1.3,6.4),yl=(-.7,3.8),fs=9.5)
q("kavram_iliskisi","görselli","orta",
"Fen bilimleri öğretmeni Serap Hanım, kalıtımla ilgili bir kavram haritası hazırlayıp üç kutuya K, L ve M harflerini yazmış.\n\n**Serap Hanım'ın kavram haritasında K, L ve M yerine sırasıyla hangi kavramlar gelmelidir?**",
["Karakter – Gen çifti – Saf döl","Gen çifti – Karakter – Saf döl","Karakter – Gen çifti – Fenotip","Fenotip – Genotip – Saf döl"],
[None,"Anne-babadan yavruya aktarılan ve genlerin oluşumunu sağladığı şey karakterdir; K ile L yer değiştirmiştir.",
 "Gen çiftindeki genler aynı olan birey saf döldür; fenotip bireyin dış görünüşüdür.",
 "Genler karakterlerin oluşumunu sağlar; \"her karakter için bir\" bağlantısı genotipe değil gen çiftine uyar."],
"Kalıtımla anne-babadan yavruya aktarılan ve genlerin oluşumunu sağladığı özellikler karakterdir (K). Her karakter bir gen çiftiyle belirlenir (L). Gen çiftindeki iki gen aynıysa birey saf döl (M), farklıysa melez döldür.","P01")
# 2
CIZ["P02"]=kartlar(["S S","S D","d d","D d"],ust=["1","2","3","4"],fs=16,w=1.5,h=1.1,gen=(4.6,1.7))
q("kural_uygulama","görselli","orta",
"Biyoloji kulübündeki Batu, bezelyede tohum rengini S (sarı) ve s (yeşil), tohum şeklini D (düzgün) ve d (buruşuk) harfleriyle gösteriyor. Batu dört kart hazırlayıp her karta bir gen çifti yazmaya çalışıyor.\n\n**Batu'nun kartlarından hangisi bir karakterin gen çifti olarak yazılamaz?**",
["2","1","3","4"],
[None,"SS, tohum rengi bakımından iki sarı geni gösteren uygun bir gen çiftidir.",
 "dd, tohum şekli bakımından iki buruşuk geni gösteren uygun bir gen çiftidir.",
 "Dd, tohum şekli bakımından bir düzgün, bir buruşuk geni gösteren uygun bir gen çiftidir."],
"Bir gen çiftindeki iki gen aynı karaktere aittir ve aynı harfin büyük ya da küçük hâliyle gösterilir. 2. kartta S tohum rengine, D ise tohum şekline ait olduğu için bu iki harf bir gen çifti oluşturamaz. Diğer kartların her biri tek bir karaktere ait iki geni gösterir.","P02")
# 3
q("siniflandirma","bağlam","kolay",
"Botanikçi Ferhat, serada yetişen bir bezelye bitkisi için bilgi kartı dolduruyor. Kartın bazı satırlarını bitkiye bakarak yazıyor; bir satırı doldurmak için ise laboratuvardan sonuç beklemesi gerekiyor.\n\n**Ferhat hangi bilgiyi bitkiye bakarak <u>öğrenemez</u>?**",
["Çiçek rengi için Mm genlerini taşıdığını","Çiçeklerinin mor renkte açtığını","Gövdesinin uzun olduğunu","Baklalarının yeşil renkte olduğunu"],
[None,"Çiçeğin görünen rengini genotip sanır; mor renk gözle görülen bir fenotip bilgisidir.",
 "Boyu yalnız genlerle ilgili bir bilgi sayar; gövdenin uzunluğu bakılarak ya da ölçülerek görülür.",
 "Bakla rengini gizli bir özellik sanır; baklanın yeşil olması dışarıdan gözlenir."],
"Dışarıdan gözlenen özellikler fenotiptir; çiçeğin rengi, gövdenin boyu ve baklanın rengi bakılarak öğrenilir. Bitkinin taşıdığı genler ise genotiptir. Mor çiçekli bir bezelye MM de Mm de olabilir; bitkiye bakmak bu ikisini ayırmaya yetmez. Bu yüzden Ferhat Mm bilgisini laboratuvardan beklemelidir.",kurgu="KG1")
# 4
GEM["P04"]=("""One panel: a kitchen table, clean illustration. On the left, an open handwritten recipe book showing two pages, each page covered only with wavy grey scribble lines (no readable text) and a small hand-drawn sketch of a cake. On the right, a freshly baked round strawberry cake on a plate, with pink icing and three strawberries on top. No readable text, no numbers.""",[])
q("model_benzetme","görselli","kolay",
"Ev ekonomisi dersinde Gamze Hanım, kalıtım kavramlarını mutfaktan bir örnekle anlatıyor: \"Tarif defterinde yazanlar pastanın nasıl olacağını belirler; masadaki pasta ise o tariflerin sonucudur.\"\n\n**Gamze Hanım'ın benzetmesinde masadaki pasta hangi kavrama karşılık gelir?**",
["Fenotip","Genotip","Gen","Kromozom"],
[None,"Genotip, deftere yazılmış tariflere benzer; pastanın kendisi değil, onu belirleyen bilgidir.",
 "Gen, defterdeki tek bir tarife benzer; pasta ise tariflerin ortaya çıkardığı sonuçtur.",
 "Kromozom, tariflerin bulunduğu defter sayfasına benzetilebilir; pasta değildir."],
"Benzetmede defterde yazanlar kalıtsal bilgiyi, yani genleri ve genotipi temsil eder. Masadaki pasta ise bu bilginin sonucunda ortaya çıkan ve gözle görülebilen üründür. Bireyin gözlenebilen özellikleri fenotip olduğu için pasta fenotipe karşılık gelir.","P04")
# 5
CIZ["P05"]=tab(["Bitki","1. döl tohumları","2. döl tohumları","3. döl tohumları"],
 [["K","Hepsi sarı","Hepsi sarı","Hepsi sarı"],["L","Çoğu sarı, bir kısmı yeşil","Çoğu sarı, bir kısmı yeşil","Çoğu sarı, bir kısmı yeşil"],["M","Hepsi yeşil","Hepsi yeşil","Hepsi yeşil"]],gen=(6,1.8),sut=[.1,.3,.3,.3],fs=9)
q("deney_yorumlama","tablolu","orta",
"Bir tarım mühendisi; tohum rengi sarı ya da yeşil olan üç bezelye bitkisini kendi çiçek tozlarıyla tozlaştırıyor. Her bitkinin soyunu üç döl boyunca aynı yöntemle üretip tohum renklerini kaydediyor.\n\n**Mühendisin tablosuna göre hangi bitkiler tohum rengi bakımından saf döldür?**",
["K ve M","Yalnız K","K ve L","L ve M"],
[None,"M'nin soyunda da hep aynı özellik (yeşil) görülmüştür; M de saf döldür.",
 "L'nin soyunda iki farklı tohum rengi ortaya çıkmıştır; L iki farklı gen taşıyan melez döldür.",
 "L'nin döllerinde yeşil tohumlar da çıkmıştır; L saf döl değildir."],
"Saf döl bir bitki kendi çiçek tozlarıyla tozlaştığında döller boyunca hep aynı özelliği verir. K'nin soyunda yalnız sarı, M'nin soyunda yalnız yeşil tohum görüldüğü için ikisi de saf döldür. L'nin soyunda sarı tohumların yanında yeşil tohumlar da çıkması, L'nin iki farklı gen taşıyan melez döl olduğunu gösterir.","P05")
# 6
CIZ["P06"]=venn(["Gen çifti:\nSS ya da ss"],["Baskın özellik\ngösterebilir","Gen çifti\ntaşır"],["Gen çifti: Ss","Yalnız çekinik\nözellik gösterir"],"Saf döl","Melez döl")
q("hata_bulma","görselli","orta",
"Nesrin, saf döl ile melez döl bezelyeleri tohum rengi bakımından karşılaştırmak için bir Venn şeması hazırlıyor. Öğretmeni şemadaki bir bilginin yanlış bölgeye yazıldığını söylüyor.\n\n**Nesrin'in Venn şemasındaki yanlış bilgi hangisidir?**",
["Melez döl bölgesindeki \"Yalnız çekinik özellik gösterir.\"","Saf döl bölgesindeki \"Gen çifti: SS ya da ss\"","Ortak bölgedeki \"Baskın özellik gösterebilir.\"","Melez döl bölgesindeki \"Gen çifti: Ss\""],
[None,"Saf döller iki aynı gen taşır; SS ya da ss doğru gösterimdir.",
 "SS genotipli saf döl de Ss genotipli melez döl de sarı yani baskın özelliği gösterir; bilgi ortak bölgede doğrudur.",
 "Melez döl farklı iki gen taşır; Ss doğru gösterimdir."],
"Melez döl bir baskın ve bir çekinik gen taşır (Ss); baskın gen etkisini gösterdiği için melez döl her zaman baskın özelliği gösterir. Bu nedenle \"Yalnız çekinik özellik gösterir.\" bilgisi melez döl için yanlıştır. Çekinik özellik ancak iki çekinik geni bir arada taşıyan saf döllerde (ss) görülür.","P06")
# 7
q("neden_sonuc","bağlam","kolay",
"Bir bahçıvan, tohum rengi bakımından melez döl olan (Ss) bir bezelye bitkisinin tohumlarının sarı olduğunu görüyor. Bezelyede sarı tohum rengi geni (S), yeşil tohum rengi genine (s) baskındır.\n\n**Melez döl bitkinin tohumlarının sarı olmasının nedeni hangisidir?**",
["Baskın olan sarı tohum rengi geninin, çekinik genin yanında da etkisini göstermesi","Bitkide yeşil tohum rengi geninin hiç bulunmaması","Melez döllerde gen çiftindeki iki genin de etkisini eşit göstermesi","Çekinik genin, bitki büyüdükçe baskın gene dönüşmesi"],
[None,"Ss genotipinde yeşil tohum rengi geni (s) de vardır; yalnız etkisini gösterememektedir.",
 "İki gen eşit etki gösterseydi sarı ile yeşil arasında farklı bir renk beklenirdi; tohumlar sarıdır.",
 "Genler bitki büyüdükçe birbirine dönüşmez; gen çifti değişmeden kalır."],
"Ss genotipinde biri sarı (S), biri yeşil (s) olmak üzere iki gen bulunur. Baskın gen, çekinik genle bir arada olduğunda da etkisini gösterir ve çekinik genin etkisini örter. Bu nedenle melez döl bitkinin tohumları baskın özellik olan sarı renktedir; B seçeneği yeşil genin bulunmadığını sanarak genotipi yanlış yorumlar.")
# 8
q("varsayim","bağlam","zor",
"Ders kitabını okuyan Kerim, her karakterin bir gen çiftiyle belirlendiğini, bu genlerden birinin anneden diğerinin babadan geldiğini öğreniyor ve \"Her karakter için yalnız tek bir gen olsaydı ne değişirdi?\" diye düşünüyor.\n\n**Her karakter tek bir genle belirlenseydi aşağıdakilerden hangisi beklenirdi?**",
["Melez döl kavramı olmaz, bir özelliğin bireyde gizli kalıp sonraki döllerde ortaya çıkması görülmezdi.","Her karakterin ikiden fazla hâli ortaya çıkardı.","Bireylerin fenotipi ile genotipi arasında hiçbir ilişki kalmazdı.","Baskın özellikler hiç görülmez, yalnız çekinik özellikler ortaya çıkardı."],
[None,"Gen sayısının azalması karakterin hâllerini artırmaz; tek gen tek bir hâl belirlerdi.",
 "Fenotip yine bu tek gene göre oluşurdu; aksine genotip ile fenotip birebir aynı olurdu.",
 "Tek gen baskın da çekinik de olabilir; o gen hangisiyse o özellik görülürdü."],
"Melez döl, aynı karakter için birbirinden farklı iki gen taşıyan bireydir; bu durumda çekinik gen bireyde bulunur ama etkisini göstermez. Her karakter tek bir genle belirlenseydi bir bireyde aynı anda iki farklı gen bulunamaz, dolayısıyla melez döl ve gizli kalan çekinik özellik olmazdı. Her bireyin fenotipi doğrudan taşıdığı tek gene göre belirlenirdi.")
# 9
CIZ["P09"]=kcift([(.8,"S"),(.45,"D"),(.15,"u")],[(.8,"s"),(.45,"D"),(.15,"u")],gen=(2.8,3.1))
q("oncullu","öncüllü","zor",
"Bir genetik ders kitabında, bir bezelye bitkisinin karşılıklı iki kromozomu ve üç karakterin genleri şematize edilmiş. S: sarı tohum, s: yeşil tohum; D: düzgün tohum, d: buruşuk tohum; U: uzun gövde, u: kısa gövde genini gösteriyor.\n\nI. Bitki tohum rengi bakımından melez döldür.\nII. Bitki tohum şekli bakımından saf döldür ve tohumları düzgündür.\nIII. Bitkinin gövdesi kısadır.\n\n**Kitaptaki şemaya göre yukarıdakilerden hangileri doğrudur?**",
ONC2,["I ve III de doğrudur; şemada S ile s birlikte, iki u geni de bir arada bulunur.","II de doğrudur; iki kromozomda da D geni vardır.","I de doğrudur; tohum rengi için S ve s birlikte bulunur.",None],
"Şemada tohum rengi için bir kromozomda S, diğerinde s bulunur; bitki bu karakter bakımından melez döldür (I). Tohum şekli için iki kromozomda da D vardır; bitki saf döldür ve tohumları düzgündür (II). Gövde boyu için iki çekinik u geni bir arada olduğundan çekinik özellik görülür ve gövde kısadır (III).","P09",sira=True,dogru="I, II ve III")
# 10
CIZ["P10"]=tab(["No","İfade","D","Y"],
 [["1","Fenotip, bireyin gözlenebilen özellikleridir.","X",""],
  ["2","Melez döl bireyin gen çiftindeki genler birbirinin aynısıdır.","X",""],
  ["3","Çekinik özellik gösteren bir birey her zaman saf döldür.","X",""],
  ["4","Baskın gen büyük harfle, çekinik gen küçük harfle gösterilir.","","X"],
  ["5","Karakterlerin oluşumunu genler sağlar.","X",""]],gen=(6,2.5),sut=[.07,.77,.08,.08],fs=9)
q("dy_dizisi","görselli","orta",
"Rabia, kalıtım kavramlarıyla ilgili beş ifadeyi doğru (D) ya da yanlış (Y) olarak işaretleyip bir tabloya koyuyor.\n\n**Rabia'nın tablosundaki işaretlerden hangileri hatalıdır?**",
["2 ve 4","Yalnız 2","3 ve 4","2, 3 ve 4"],
[None,"4. ifade doğrudur ama Y işaretlenmiştir; bu işaret de hatalıdır.",
 "Çekinik özellik ancak iki çekinik gen bir aradayken görülür; 3. ifadeyi D işaretlemek doğrudur.",
 "3. ifade doğru işaretlenmiştir; hatalı olanlar yalnız 2 ve 4'tür."],
"Melez döl bireyin gen çiftindeki genler birbirinden farklıdır (Ss); bu nedenle 2. ifade yanlıştır ama Rabia D işaretlemiştir. Baskın genin büyük, çekinik genin küçük harfle gösterilmesi doğru bir bilgidir; Rabia 4. ifadeyi Y işaretleyerek hata yapmıştır. 1, 3 ve 5. ifadeler doğrudur ve doğru işaretlenmiştir.","P10")
# 11
CIZ["P11"]=agac(["Fenotip, bireyin dış görünüşüdür.",
 "Melez döl bireyin gen çiftindeki genler farklıdır.",
 "Genotip yalnız çekinik genleri ifade eder.",
 "Çekinik özellik melez döllerde de görülür.",
 "Saf döl bireyler yalnız baskın genler taşır.",
 "Genler karakterlerin oluşumunu sağlar.",
 "Baskın gen küçük harfle gösterilir."],fs=9,w=20,gen=(6.0,4.8))
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P11",kurgu="KG18",
 k="Bezelye serasında staj yapan Hira ile Toprak aynı dallanmış ağacı çözüyor; Hira 1. çıkışa, Toprak 2. çıkışa ulaşıyor. Serada uzun gövde geni (U), kısa gövde genine (u) baskındır. İkili, ayrıldıkları ifadede kimin doğru karar verdiğini serada gözleyerek bulmak istiyor.\n\n**Ayrıldıkları ifadede doğru karar veren kişi ve bunu gösteren gözlem hangisidir?**",
 s=["Toprak; Uu genotipli bezelyelerin gövdesi uzundur.",
 "Toprak; UU genotipli bezelyelerin gövdesi uzundur.",
 "Hira; uu genotipli bezelyelerin gövdesi kısadır.",
 "Hira; iki Uu bezelyenin kısa gövdeli yavrusu olabilir."],
 cel=[None,
 "UU saf döldür; ayrıldıkları ifade melez döllerle ilgili olduğu için bu gözlem tartışmayı çözmez.",
 "uu saf döldür; çekinik özelliğin saf dölde görülmesi, melez dölde de görüldüğünü göstermez.",
 "Kısa gövdeli yavrunun genotipi uu'dur; bu gözlem melez bitkinin kendisinde çekinik özelliğin görüldüğünü göstermez."],
 coz="İki öğrenci ilk iki ifadeye D deyip \"Çekinik özellik melez döllerde de görülür.\" kutusunda ayrılmıştır; Hira D, Toprak Y demiştir. Bu ifadeyi sınamak için melez (Uu) bitkinin görünüşüne bakılır. Uu genotipli bezelyeler uzun gövdelidir, çekinik özellik görülmez; doğru karar veren Toprak'tır.",
 islev="Öğrenci ifadeleri, okları ve çıkış numaralarını yalnız görselden alır."))
# 12
def _p12(ax):
    G=[("Sema","Tohumları aynı renkte olan iki bezelyenin genotipleri de kesinlikle aynıdır.","#e3f2fd","#1565c0"),
       ("Tarık","Yeşil tohumlu bir bezelye, tohum rengi bakımından mutlaka saf döldür.","#fce4ec","#ad1457"),
       ("Zehra","Bir bezelyenin genotipini bilirsek tohum rengini de söyleyebiliriz.","#e8f5e9","#2e7d32")]
    for i,(ad,t,fc,ec) in enumerate(G):
        y=-i*1.35
        ax.add_patch(mp.Circle((.45,y),.38,fc=fc,ec=ec,lw=1.5)); ax.text(.45,y,ad[0],ha="center",va="center",fontsize=11,weight="bold",color=ec)
        ax.text(.45,y-.55,ad,ha="center",va="top",fontsize=9,weight="bold")
        ax.text(1.35,y,textwrap.fill(t,48),ha="left",va="center",fontsize=9.5,bbox=dict(boxstyle="round,pad=.45",fc=fc,ec=ec,lw=1.2))
        ax.plot([.88,1.2],[y,y],c=ec,lw=1.2)
    ax.set_xlim(0,8.4); ax.set_ylim(-3.4,.6); ax.axis("off")
CIZ["P12"]=(_p12,(5.6,2.9))
q("gorus_degerlendirme","görselli","zor",
"Bezelyede sarı tohum rengi baskın, yeşil tohum rengi çekinik özelliktir. Fen dersinde bu bilgiyi tartışan üç öğrenci görüşlerini paylaşıyor.\n\n**Konuşma balonlarındaki görüşlerden hangileri doğrudur?**",
["Tarık ve Zehra'nın","Yalnız Tarık'ın","Sema ve Tarık'ın","Sema, Tarık ve Zehra'nın"],
[None,"Zehra da haklıdır; genotip bilinirse baskınlık ilişkisine göre fenotip kesin olarak söylenebilir.",
 "Sema'nın görüşü yanlıştır; sarı tohumlu iki bezelyeden biri SS, diğeri Ss olabilir.",
 "Sema'nın görüşü yanlıştır; aynı fenotip farklı genotiplerden oluşabilir."],
"Sarı tohumlu bir bezelye SS ya da Ss olabilir; bu nedenle aynı renkte tohum veren bezelyelerin genotipi farklı olabilir ve Sema yanılmaktadır. Yeşil tohum çekinik özellik olduğu için yalnız ss genotipinde görülür; yeşil tohumlu bezelye saf döldür (Tarık doğru). Genotip bilinirse baskın genin varlığına bakılarak tohum rengi belirlenebilir (Zehra doğru).","P12")
# 13
q("hipotez_sinama","uzun şıklı","zor",
"Fen kulübünde Alperen, yeşil tohumlu bezelyelerin çekinik özellik taşıdığını öğrenince \"Bezelyede yeşil renk her zaman çekiniktir.\" diye bir kural yazıyor. Arkadaşı Sude, kuralın yanlış olduğunu tek bir tozlaştırma sonucuyla göstermek istiyor.\n\n**Sude'nin bulduğu sonuçlardan hangisi Alperen'in kuralını çürütür?**",
["Yeşil ve sarı baklalı iki bitkinin çok sayıdaki yavrusunun hepsi yeşil baklalıdır.","Yeşil tohumlu iki bitkinin çok sayıdaki yavrusunun hepsi yeşil tohumludur.","Sarı tohumlu iki bitkinin yavrularından bazıları yeşil tohumludur.","Sarı baklalı iki bitkinin çok sayıdaki yavrusunun hepsi sarı baklalıdır."],
[None,"Yavruların hepsinin yeşil olmasını baskınlık kanıtı sanır; çekinik özellikli iki bitkinin yavruları da yalnız çekinik özelliği gösterir.",
 "Yeşilin ortaya çıkmasını baskınlık sanır; ebeveynlerde görülmeyip yavruda çıkan özellik çekiniktir ve kuralı destekler.",
 "Sarının sürmesini kurala aykırı bulur; karşısında yeşil özellik bulunmadığı için hangisinin baskın olduğu anlaşılmaz."],
"Kuralı çürütmek için yeşilin baskın olduğu bir örnek gerekir. Yeşil baklalı ve sarı baklalı bitkilerin yavruları iki rengin genlerini birlikte taşır; hepsinin yeşil baklalı olması yeşil baklanın sarıya baskın olduğunu gösterir. Demek ki yeşil renk tohumda çekinik, baklada baskındır; baskınlık renge değil karaktere göre belirlenir.",kurgu="KG10")
# 14
CIZ["P14"]=kartlar(["Farklı özellikteki\nsaf döl bitkileri\ntozlaştırdı.","Bitkileri birkaç döl\nkendi çiçek tozuyla\ntozlaştırıp saf döller\nelde etti.","Sonuçlardan özelliklerin\naktarılmasıyla ilgili\nçıkarımlar yaptı.","Oluşan yavruların\nözelliklerini gözleyip\nkaydetti."],
 ust=["1","2","3","4"],sut=2,w=2.8,h=1.5,fs=9.5,gen=(4.5,3.6))
q("surec_siralama","görselli","orta",
"Bir bilim tarihi sergisinde, Gregor Mendel'in bezelyelerle yürüttüğü çalışmanın aşamaları numaralı kartlara yazılmış; ancak kartlar karışık asılmış.\n\n**Sergideki kartlar Mendel'in çalışma sırasına göre dizilirse hangi sıralama elde edilir?**",
["2 – 1 – 4 – 3","1 – 2 – 4 – 3","2 – 4 – 1 – 3","4 – 2 – 1 – 3"],
[None,"Farklı özellikteki saf döller tozlaştırılabilmesi için önce saf döllerin elde edilmesi gerekir; 2, 1'den önce gelir.",
 "Yavrular ancak tozlaştırma yapıldıktan sonra oluşur; 4, 1'den sonra gelmelidir.",
 "Gözlenecek yavrular henüz oluşmadan kayıt yapılamaz; 4 başa konamaz."],
"Mendel önce bezelyeleri birkaç döl kendi çiçek tozuyla tozlaştırarak saf döller elde etti (2). Ardından farklı özellikteki saf döl bitkileri birbiriyle tozlaştırdı (1) ve oluşan yavruların özelliklerini gözleyip kaydetti (4). Son olarak sonuçlardan özelliklerin aktarılmasıyla ilgili çıkarımlar yaptı (3).","P14")
# 15
CIZ["P15"]=tab(["Bitki","Tohum rengi","Bitkiyle ilgili bilgi"],
 [["K","Sarı","Soyunda üç döl boyunca hep sarı tohum görülmüş"],["L","Sarı","Ebeveynlerinden biri yeşil tohumlu"],["M","Yeşil","Kendi tozuyla tozlaşınca hep yeşil tohum veriyor"],["N","Sarı","Kendi tozuyla tozlaşınca bazı tohumları yeşil çıkıyor"]],gen=(6,2.2),sut=[.1,.18,.72],fs=9)
q("karar_tercih","tablolu","zor",
"Bir tohum firması, kendi tozuyla tozlaştığında yalnız sarı tohum verecek bir bezelye bitkisini damızlık olarak seçmek istiyor. Bezelyede sarı tohum rengi baskın, yeşil çekinik özelliktir.\n\n**Firmanın tablosundaki bitkilerden hangisi bu amaca uygundur?**",
["K","L","M","N"],
[None,"Yeşil tohumlu ebeveynden L'ye mutlaka bir yeşil geni geçmiştir; L melez döldür.",
 "M saf döldür ama yeşil tohum verir; firmanın istediği sarı tohumdur.",
 "N'nin kendi tozuyla verdiği tohumların bir kısmı yeşil çıkmaktadır; N melez döldür."],
"Kendi tozuyla tozlaştığında yalnız sarı tohum veren bitki, tohum rengi bakımından sarı saf döl (SS) olmalıdır. Soyunda üç döl boyunca hep sarı tohum görülen K bu özelliğe sahiptir. L'nin ebeveynlerinden biri yeşil tohumlu olduğu için L bir yeşil gen taşır; bu nedenle sarı olmasına rağmen melez döldür.","P15")
# 16
q("model_benzetme","bağlam","orta",
"Bir öğretmen, kalıtımı canlandırmak için \"anne\" ve \"baba\" yazılı iki torbaya içinde S ya da s harfi yazan kartlar koyuyor. Her öğrenci iki torbadan birer kart çekip yan yana tutuyor.\n\n**Bir öğrencinin elinde yan yana tuttuğu iki kart, kalıtımda neyi temsil eder?**",
["Anneden ve babadan gelen genlerden oluşan genotipi","Bireyin dış görünüşü olan fenotipi","Karakterin baskın ya da çekinik olmasını","Anne ve babanın kromozom sayısını"],
[None,"Kartlar gen harflerini taşır; dış görünüş kartlardaki genlere göre ortaya çıkan sonuçtur.",
 "Tek bir kart baskın ya da çekinik bir geni gösterebilir; iki kart birlikte gen çiftini oluşturur.",
 "Etkinlikte kromozom sayısı değil, tek bir karakterin genleri temsil edilmektedir."],
"Her öğrenci biri anne, biri baba torbasından olmak üzere iki kart alır; bu, yavrunun her karakter için bir geni anneden, bir geni babadan almasına benzer. Yan yana duran iki kart (ör. Ss) öğrencinin o karakterle ilgili gen yapısını yani genotipini gösterir. Fenotip ise bu kartlara göre ortaya çıkacak görünüştür.")
# 17
CIZ["P70"]=cubukg(["SS","Ss","ss"],[20,35,15],"Bitki sayısı",renk="#78909c",ylim=(0,42),xl="Tohum rengi genotipi",gen=(5.2,2.8))
q("veri_yorumlama","grafikli","orta",
"Bir tarım enstitüsü, serasındaki 70 bezelye bitkisinin tohum rengi genotipini belirleyip grafiğe geçiriyor. Bezelyede sarı tohum rengi baskın, yeşil tohum rengi çekiniktir. Enstitü görevlisi, bitkileri görünüşlerine göre iki ayrı bölüme yerleştirecek.\n\n**Görevlinin sarı tohumlular bölümüne kaç bitki yerleştirmesi gerekir?**",
["20","35","55","70"],
["Yalnız iki baskın gen taşıyanları sarı tohumlu sayar; bir baskın gen de sarı rengin görülmesi için yeterlidir.",
 "Yalnız melez dölleri sayar; SS genotipli bitkilerin tohumları da sarıdır.",None,
 "Bütün bitkileri sayar; iki çekinik gen taşıyan 15 bitkinin tohumları yeşildir."],
"Sarı tohum rengi baskın olduğu için en az bir S geni taşıyan bitkilerin tohumları sarı görünür. Grafikte 20 bitki SS, 35 bitki Ss genotiplidir; 20 + 35 = 55 bitki sarı tohumludur. ss genotipli 15 bitki ise yeşil tohumludur ve öteki bölüme yerleştirilir.","P70",sira=True,dogru="55",kurgu="KG7",islev="Öğrenci her genotipteki bitki sayısı bilgisini yalnız görselden alır.")
# 18
q("neden_sonuc","bağlam","orta",
"Bir araştırmacı, genotipi aynı olan iki bezelye tohumunu ekiyor; birini bol ışıklı bir serada, diğerini az ışıklı bir depoda yetiştiriyor. Depodaki bitkinin yaprakları soluk renkli ve gövdesi zayıf kalıyor.\n\n**Genotipi aynı olan iki bitkinin görünüşünün farklı olmasının nedeni hangisidir?**",
["Fenotipin oluşumunda genotipin yanında çevre koşullarının da etkili olması","Depodaki bitkinin genlerinin karanlıkta başka genlere dönüşmesi","Sera bitkisinin genotipinin depo bitkisininkinden farklı olması","Az ışığın bitkideki baskın genleri çekinik gene çevirmesi"],
[None,"Işık eksikliği bitkinin genlerini değiştirmez; değişen yalnız görünüştür.",
 "Araştırmacı iki tohumun genotipinin aynı olduğunu belirtmiştir.",
 "Genlerin baskınlığı çevreyle değişmez; ışık yalnız genlerin etkisinin ortaya çıkışını etkiler."],
"Fenotip, bireyin genotipi ile içinde bulunduğu çevre koşullarının birlikte etkisiyle ortaya çıkar. İki bitkinin genotipi aynıdır; aralarındaki tek fark ışık miktarıdır. Bu nedenle depodaki bitkinin soluk ve zayıf görünmesi genlerinden değil, az ışıklı çevreden kaynaklanır.")
# 19
CIZ["P71"]=tab(["Çift","Ebeveynlerin tüyleri","Yavruların tüyleri"],[["1","Kısa tüylü ile kısa tüylü","14 kısa, 5 uzun"],["2","Uzun tüylü ile uzun tüylü","17 uzun"],["3","Kısa tüylü ile uzun tüylü","18 kısa"],["4","Kısa tüylü ile uzun tüylü","9 kısa, 8 uzun"]],gen=(6,2.2))
q("kanit_secme","tablolu","zor",
"Tavşan yetiştiren Hüseyin Bey, tüy uzunluğu için kısa tüyün mü yoksa uzun tüyün mü baskın olduğunu bilmiyor. Dört tavşan çiftinin birkaç yılda doğan bütün yavrularını kaydedip bir veterinere gösteriyor.\n\n**Hüseyin Bey'in kayıtlarında hangi çiftler, baskın özelliği tek başına gösteren kanıttır?**",
["1 ve 3","2 ve 4","3 ve 4","Yalnız 3"],
[None,"Yavruların ebeveynlere benzemesini kanıt sanır; 2'de karşılaştırılacak ikinci özellik yoktur, 4'te iki özellik de görülür.",
 "Farklı tüylü ebeveynleri yeterli sayar; 4. çiftin yavrularında iki özellik de görüldüğü için hangisinin baskın olduğu ayrılamaz.",
 "Yalnız farklı ebeveynlere bakar; 1. çiftte uzun tüyün gizli kalıp yavruda çıkması da uzun tüyün çekinik olduğunu gösterir."],
"1. çiftte iki ebeveyn de kısa tüylüdür ama uzun tüylü yavrular doğmuştur. Ebeveynlerde gizli kalıp yavruda ortaya çıkan özellik çekiniktir; demek ki kısa tüy baskındır. 3. çiftte iki özellikten gelen genler karşılaşmış, 18 yavrunun hepsi kısa tüylü olmuştur. 2. ve 4. çiftin sonuçları ise iki olasılıkla da açıklanabilir.","P71",kurgu="KG18",islev="Öğrenci ebeveynlerin ve yavruların tüy uzunluğu bilgisini yalnız görselden alır.")
# 20
q("kural_uygulama","bağlam","zor",
"Bir tohum bankası, hem sarı hem düzgün olan bezelye tohumlarını genotiplerine göre ayrı kavanozlarda saklayacak. Sarı tohum (S) yeşile (s), düzgün tohum (D) buruşuğa (d) baskındır. Görevli Yağmur, olası her genotip için bir kavanoz etiketi yazacak.\n\n**Yağmur'un en az kaç farklı etiket yazması gerekir?**",
["1","2","4","9"],
["Aynı görünen tohumların genotipini de aynı sanır; baskın özellik saf dölde de melez dölde de görülür.",
 "Yalnız SS DD ile Ss Dd'yi düşünür; bir karakterde saf, ötekinde melez olan tohumları atlar.",None,
 "İki karakter için yazılabilecek bütün genotipleri sayar; bunların içinde yeşil ya da buruşuk tohumlar da vardır."],
"Sarı tohumun genotipi SS ya da Ss, düzgün tohumun genotipi DD ya da Dd olabilir. Her renk genotipi iki şekil genotipiyle birlikte bulunabilir: SS DD, SS Dd, Ss DD ve Ss Dd. Dördü de sarı ve düzgün görünür. Bu yüzden görünüşü aynı olan bu tohumlar için 4 farklı etiket gerekir.",sira=True,dogru="4",kurgu="KG13")
# 21
def _p21(ax):
    _cicek(ax,0,1.4,.42,"mor"); _cicek(ax,2.4,1.4,.42,"beyaz")
    ax.text(1.2,1.4,"×",ha="center",va="center",fontsize=20)
    ax.text(0,.75,"Saf döl",ha="center",fontsize=9.5); ax.text(2.4,.75,"Saf döl",ha="center",fontsize=9.5)
    _ok(ax,(1.2,.55),(1.2,-.3))
    for i in range(5): _cicek(ax,-.6+i*.9,-.8,.32,"mor")
    ax.text(-1.55,1.4,"Ebeveynler",ha="center",va="center",fontsize=9.5,weight="bold"); ax.text(-1.55,-.8,"Yavrular",ha="center",va="center",fontsize=9.5,weight="bold")
    ax.set_xlim(-2.3,3.4); ax.set_ylim(-1.3,2.0); ax.set_aspect("equal"); ax.axis("off")
CIZ["P21"]=(_p21,(4.4,2.9))
q("deney_yorumlama","görselli","orta",
"Bir bilim insanı, çiçek rengi bakımından saf döl olan mor çiçekli bir bezelye ile beyaz çiçekli bir bezelyeyi birbirinin çiçek tozuyla tozlaştırıyor. Elde ettiği tohumları ekip yavru bitkilerin çiçek rengini gözlemliyor.\n\n**Bilim insanının şemasındaki sonuca göre hangi yargıya ulaşılır?**",
["Bezelyede mor çiçek rengi, beyaz çiçek rengine baskındır.","Yavru bitkiler çiçek rengi bakımından saf döldür.","Yavru bitkilerde beyaz çiçek rengi geni bulunmaz.","Bezelyede beyaz çiçek rengi, mor çiçek rengine baskındır."],
[None,"Yavrular bir mor, bir beyaz gen almıştır; gen çiftindeki genler farklı olduğu için melez döldür.",
 "Yavruların her biri beyaz çiçekli ebeveynden bir beyaz gen almıştır; bu gen etkisini göstermemektedir.",
 "Yavruların hepsi mor çiçeklidir; beyaz çiçek rengi etkisini gösterememiştir."],
"Yavrular, ebeveynlerin her birinden bir çiçek rengi geni alır; yani hepsi bir mor, bir beyaz gen taşır. Bu yavruların tamamının mor çiçek açması, mor çiçek geninin beyaz çiçek geninin etkisini örttüğünü gösterir. Bu nedenle mor çiçek rengi baskın, beyaz çiçek rengi çekinik özelliktir.","P21")
# 22
GEM["P22"]=("""One panel: a single garden pea plant (Pisum sativum) growing in a pot, side view, clean textbook illustration. The plant has green leaves, curling tendrils, a few white flowers, and several hanging pea pods that are clearly bright yellow in colour (all pods yellow), smooth and plump. No text, no numbers.""",[])
q("kural_uygulama","görselli","kolay",
"Bir sera görevlisi, saksıdaki bezelye bitkisinin baklalarının renginin diğer bitkilerinkinden farklı olduğunu fark ediyor. Bezelyede bakla rengi için yeşil (Y) baskın, sarı (y) çekinik özelliktir.\n\n**Saksıdaki bitkinin bakla rengi bakımından genotipi hangisidir?**",
["yy","YY","Yy","Y"],
[None,"YY genotipindeki bitkinin baklaları yeşil olur; fotoğraftaki baklalar sarıdır.",
 "Yy genotipinde baskın yeşil gen etkisini gösterir ve baklalar yeşil olur.",
 "Bir karakter için tek gen değil, iki genden oluşan gen çifti bulunur."],
"Fotoğraftaki bitkinin baklaları sarıdır ve sarı bakla rengi çekinik bir özelliktir. Çekinik özellik ancak iki çekinik gen bir arada bulunduğunda görüldüğü için bitkinin genotipi yy olmalıdır. YY ve Yy genotiplerinde baskın yeşil gen bulunduğundan baklalar yeşil olurdu.","P22")
# 23
def _p72(ax):
    K="#4a148c"; B="#ffffff"
    satir=[("Çiçek rengi",K,K),("Tohum rengi",K,B),("Tohum şekli",B,B),("Bakla rengi",B,K),("Bakla şekli",K,K),("Gövde boyu",K,B)]
    for x,t in ((0,"Anneden\ngelen"),(1.3,"Babadan\ngelen")):
        ax.plot([x,x],[.5,-5.5],c="#8d6e63",lw=2.2,zorder=1); ax.text(x,.75,t,ha="center",va="bottom",fontsize=9.5)
    for i,(ad,a,b) in enumerate(satir):
        for x,r in ((0,a),(1.3,b)): ax.add_patch(mp.Circle((x,-i),.33,fc=r,ec="#222",lw=1.4,zorder=3))
        ax.text(-.75,-i,ad,ha="right",va="center",fontsize=10)
    for y,r,t in ((-1.8,K,"Baskın gen"),(-2.8,B,"Çekinik gen")):
        ax.add_patch(mp.Circle((2.9,y),.28,fc=r,ec="#222",lw=1.4)); ax.text(3.4,y,t,va="center",fontsize=10)
    ax.set_xlim(-3.1,5.9); ax.set_ylim(-5.8,2.1); ax.set_aspect("equal"); ax.axis("off")
CIZ["P72"]=(_p72,(4.8,4.2))
q("model_yorumlama","görselli","orta",
"Takı tasarımcısı Işıl, bir bezelye bitkisinin altı karakterine ait genleri iki boncuk dizisiyle gösteriyor. Dizilerdeki aynı sırada duran iki boncuk, bir karakterin gen çiftini oluşturuyor.\n\n**Işıl'ın modelindeki bitki kaç karakterde baskın özelliği gösterir ama yavrularına çekinik gen de aktarabilir?**",
["2","3","4","5"],
["İki baskın gen taşıyan karakterleri sayar; bu karakterlerde yavruya aktarılacak çekinik gen yoktur.",None,
 "Çekinik gen bulunan bütün karakterleri sayar; tohum şeklinde iki gen de çekinik olduğu için çekinik özellik görülür.",
 "Baskın özellik görülen bütün karakterleri sayar; iki baskın gen taşıyanları ayırmaz."],
"Baskın özelliğin görülüp çekinik genin de aktarılabilmesi için gen çiftinde bir baskın, bir çekinik gen bulunmalıdır; yani bitki o karakterde melez döl olmalıdır. Modelde tohum rengi, bakla rengi ve gövde boyu böyledir. Çiçek rengi ile bakla şeklinde iki gen de baskın, tohum şeklinde iki gen de çekiniktir. Sonuç 3'tür.","P72",sira=True,dogru="3",kurgu="KG8",islev="Öğrenci her karakterin gen çifti bilgisini yalnız görselden alır.")
# 24
CIZ["P24"]=tab(["Bitki","Tohum şekli genotipi","Tohum şekli"],
 [["1","DD","Düzgün"],["2","Dd","Düzgün"],["3","dd","Buruşuk"],["4","Dd","Buruşuk"]],gen=(4.6,2.1),sut=[.18,.46,.36],fs=9.5)
q("hata_bulma","tablolu","kolay",
"Ödevini hazırlayan Can, dört bezelye bitkisinin tohum şekli genotiplerini ve tohum şekillerini bir tabloya yazıyor. Bezelyede düzgün tohum (D) baskın, buruşuk tohum (d) çekinik özelliktir.\n\n**Can'ın tablosunda hangi bitkiye ait bilgi hatalıdır?**",
["4","1","2","3"],
[None,"DD genotipinde iki baskın gen vardır; tohum düzgündür.",
 "Dd genotipinde baskın D geni etkisini gösterir; tohum düzgündür.",
 "dd genotipinde iki çekinik gen bir aradadır; tohum buruşuktur."],
"Dd genotipindeki bir bitkide baskın D geni, çekinik d geninin etkisini örter ve tohum düzgün olur. Tabloda 4. bitki Dd genotipinde olduğu hâlde tohum şekli buruşuk yazılmıştır; bu bilgi hatalıdır. Buruşuk tohum ancak dd genotipinde görülür.","P24")
# 25
GEM["P25"]=("""Four panels in a row, each showing one organism in its typical setting, clean textbook illustration. Panel 1: a small garden pea plant in a pot with white flowers and green pods. Panel 2: a large old walnut tree in a field. Panel 3: an adult elephant standing in savanna grass. Panel 4: a tall coconut palm tree on a beach. No text, no numbers.""",["K","L","M","N"])
q("karar_tercih","görselli","kolay",
"Kalıtımı inceleyen bir araştırmacı, birçok dölü kısa sürede gözlemleyebileceği ve özelliklerin kolay ayırt edilebildiği bir canlı seçmek istiyor.\n\n**Fotoğraflardaki canlılardan hangisi araştırmacının amacına en uygundur?**",
["K; kısa sürede çok sayıda tohum verir ve tohum, çiçek gibi özellikleri kolayca ayırt edilir.","L; çok uzun yaşadığı için aynı bireyi yıllarca gözlemlemek mümkündür.","M; büyük bir canlı olduğu için özellikleri daha kolay görülür.","N; çok yükseğe uzadığı için boy özelliği kolay ölçülür."],
[None,"Uzun ömürlü bir ağacın yeni döl vermesi yıllar alır; birçok dölü kısa sürede gözlemlemek mümkün olmaz.",
 "Filin yavru vermesi uzun sürer ve yavru sayısı azdır; birçok döl kısa sürede incelenemez.",
 "Hindistan cevizi ağacının yeni döl vermesi yıllar alır; boyun kolay ölçülmesi bu sorunu çözmez."],
"Kalıtım çalışmalarında birçok dölün kısa sürede incelenebilmesi ve özelliklerin kolayca ayırt edilebilmesi gerekir. Bezelye kısa sürede büyüyüp çok sayıda tohum verir; tohum rengi, çiçek rengi gibi karakterlerinin hâlleri birbirinden kolay ayırt edilir. Mendel de bu nedenle çalışmalarında bezelyeyi kullanmıştır.","P25")

# 26
CIZ["P26"]=tab(["Karakter","Baskın hâli","Çekinik hâli"],
 [["Tohum şekli","Düzgün","Buruşuk"],["Tohum rengi","Sarı","Yeşil"],["Çiçek rengi","Mor","Beyaz"],["Bakla şekli","Düz","Boğumlu"],
  ["Bakla rengi","Yeşil","Sarı"],["Çiçeğin konumu","Yanda (gövde boyunca)","Uçta"],["Gövde boyu","Uzun","Kısa"]],gen=(5.2,2.9),sut=[.34,.36,.3],fs=9)
q("kural_uygulama","tablolu","zor",
"Bir ziraat fakültesinin tanıtım afişinde, bezelyede kalıtım araştırmalarında incelenen yedi karakter ve bu karakterlerin hâlleri bir tabloda verilmiş. Afişin yanında kısa gövdeli, mor çiçekli, buruşuk tohumlu ve sarı baklalı bir bezelye bitkisi sergileniyor.\n\n**Afişteki tabloya göre sergilenen bitki hangi karakterler bakımından kesinlikle saf döldür?**",
["Gövde boyu, tohum şekli ve bakla rengi","Yalnız gövde boyu ve tohum şekli","Çiçek rengi, gövde boyu ve tohum şekli","Çiçek rengi ve bakla rengi"],
[None,"Sarı bakla rengi de çekinik bir özelliktir; bitki bakla rengi bakımından da kesinlikle saf döldür.",
 "Mor çiçek baskın bir özelliktir; mor çiçekli bitki saf da melez de olabilir.",
 "Mor çiçek baskın olduğu için çiçek rengi bakımından saf döl olduğu kesin değildir."],
"Bir bitki çekinik bir özelliği gösteriyorsa o karakter için iki çekinik gen taşır ve saf döldür. Tabloya göre kısa gövde, buruşuk tohum ve sarı bakla çekinik özelliklerdir; bitki bu üç karakter bakımından kesinlikle saf döldür. Mor çiçek ise baskın olduğundan bitki çiçek rengi bakımından saf ya da melez olabilir.","P26")
# 27
GEM["P27"]=("""Two panels side by side, each showing a single garden pea pod lying on a white surface, side view, same size, clean textbook illustration. Panel 1: a smooth, plump, inflated bright green pod with an even outline. Panel 2: a yellow pod that is clearly constricted between the seeds, with a wavy, pinched outline. No text, no numbers.""",["K","L"])
q("karsilastirma","görselli","zor",
"Bir pazarda iki farklı bezelye bitkisinden toplanmış K ve L baklaları yan yana fotoğraflanıyor. Bezelyede düz bakla şekli boğumluya, yeşil bakla rengi sarıya baskındır.\n\n**Fotoğraftaki baklaları veren bitkiler karşılaştırıldığında hangisi kesinlikle söylenebilir?**",
["L'yi veren bitki bakla şekli ve rengi bakımından saf döldür; K'yi veren bitki için bu kesin değildir.","K'yi veren bitki iki karakter bakımından da saf döldür.","İki bitki de bakla rengi bakımından melez döldür.","L'yi veren bitki baskın genler taşıdığı için baklaları farklı görünür."],
[None,"K'nin baklası baskın özellikleri gösterir; bu bitkinin genotipi saf da melez de olabilir.",
 "L sarı ve boğumlu baklalıdır; çekinik özellik gösteren bitki melez olamaz.",
 "L'nin baklası çekinik özellikleri gösterir; bu bitkide baskın gen bulunmaz."],
"L baklası sarı ve boğumludur; ikisi de çekinik özellik olduğundan L'yi veren bitki bu iki karakter için yalnız çekinik genler taşır ve saf döldür. K baklası yeşil ve düzdür; bu baskın özellikler saf döl de melez döl de bir bitkide görülebilir. Bu nedenle K'yi veren bitkinin genotipi fotoğraftan kesin olarak belirlenemez.","P27")
# 28
q("model_benzetme","bağlam","kolay",
"Müzik öğretmeni Ferda Hanım, baskın ve çekinik genleri bir düet örneğiyle anlatıyor: \"Gür sesli bir şarkıcı ile kısık sesli bir şarkıcı birlikte söylediğinde salonda yalnız gür ses duyulur. Kısık ses ancak iki kısık sesli şarkıcı birlikte söylediğinde duyulur.\"\n\n**Ferda Hanım'ın benzetmesinde salonda kısık sesin duyulması hangi duruma karşılık gelir?**",
["Gen çiftinde iki çekinik genin bir arada bulunmasıyla çekinik özelliğin görülmesi","Melez döl bireyde çekinik özelliğin görülmesi","Baskın genin, çekinik genle bir aradayken etkisini göstermesi","Gen çiftinde iki baskın genin bir arada bulunması"],
[None,"Benzetmede gür sesli şarkıcı varken kısık ses duyulmaz; melez döl de baskın özelliği gösterir.",
 "Bu durum salonda gür sesin duyulmasına karşılık gelir.",
 "İki baskın gen, iki gür sesli şarkıcıya benzer; kısık ses duyulmaz."],
"Benzetmede gür ses baskın geni, kısık ses çekinik geni temsil eder. Gür sesli şarkıcı varken kısık ses duyulmadığı gibi, baskın gen varken çekinik genin etkisi görülmez. Kısık sesin ancak iki kısık sesli şarkıcıyla duyulması, çekinik özelliğin yalnız iki çekinik gen bir aradayken ortaya çıkmasına karşılık gelir.")
# 29
def _p29(ax):
    ax.add_patch(mp.Circle((0,1.6),.9,fc="#fce4ec",ec="#ad1457",lw=1.5)); _krom_gen(ax,0,1.6,h=1.2,w=.26,genler=[(.6,"S")],fc="#f8bbd0",ec="#ad1457",fs=10)
    ax.text(0,.45,"Yumurta\n(anneden)",ha="center",va="top",fontsize=9.5)
    ax.add_patch(mp.Ellipse((3.2,1.6),1.2,.8,fc="#e3f2fd",ec="#1565c0",lw=1.5)); ax.plot([3.8,4.6],[1.6,1.75],c="#1565c0",lw=1.5)
    _krom_gen(ax,3.2,1.6,h=.6,w=.18,genler=[(.6,"s")],fc="#90caf9",ec="#1565c0",fs=10)
    ax.text(3.4,.9,"Sperm\n(babadan)",ha="center",va="top",fontsize=9.5)
    _ok(ax,(.6,.6),(1.3,-.5)); _ok(ax,(2.8,.6),(2.1,-.5))
    ax.add_patch(mp.Circle((1.7,-1.5),1.0,fc="#fff8e1",ec="#8d6e63",lw=1.5))
    _krom_gen(ax,1.45,-1.5,h=1.2,w=.24,genler=[(.6,"S")],fc="#f8bbd0",ec="#ad1457",yan="sol",fs=10); _krom_gen(ax,1.95,-1.5,h=1.2,w=.24,genler=[(.6,"s")],fc="#90caf9",ec="#1565c0",fs=10)
    ax.text(3.0,-1.5,"Döllenmiş\nyumurta",ha="left",va="center",fontsize=9.5)
    ax.set_xlim(-1.2,5.0); ax.set_ylim(-2.7,2.6); ax.set_aspect("equal"); ax.axis("off")
CIZ["P29"]=(_p29,(4.2,3.5))
q("neden_sonuc","görselli","orta",
"Bir biyoloji öğretmeni, bezelyede tohum rengi geninin yavruya aktarılışını üreme hücreleri üzerinde şematize ediyor. Şemada her üreme hücresinde ve döllenmiş yumurtada bu gene ait kromozomlar gösterilmiş.\n\n**Öğretmenin şemasına göre yavru bireyin her karakter için iki gen taşımasının nedeni hangisidir?**",
["Bu genlerden birinin yumurtayla anneden, diğerinin spermle babadan gelmesi","Yavrunun anneden iki, babadan hiç gen almaması","Döllenmiş yumurtadaki genin bölünerek ikiye ayrılması","Baskın genin, çekinik geni kopyalayarak çoğaltması"],
[None,"Şemada yumurta ve sperm birer gen taşır; yavrunun iki geninden biri babadan gelir.",
 "Gen çiftindeki iki gen ayrı üreme hücrelerinden gelir; tek bir gen bölünerek oluşmaz.",
 "Şemadaki genler S ve s'dir; biri diğerinin kopyası değildir."],
"Şemada yumurta tohum rengi için yalnız bir S geni, sperm ise bir s geni taşımaktadır. Döllenmede yumurta ile sperm birleştiği için döllenmiş yumurtada iki kromozom ve dolayısıyla S ile s'den oluşan bir gen çifti bulunur. Bu nedenle yavru her karakter için biri anneden, biri babadan gelen iki gen taşır.","P29")
# 30
q("varsayim","bağlam","zor",
"Bezelyede sarı tohum rengi baskın, yeşil tohum rengi çekinik olduğu için yeşil tohumlu bezelyelerin hepsi tohum rengi bakımından saf döldür. Bir öğretmen öğrencilerine \"Baskınlık ilişkisi tam tersi olsaydı ne değişirdi?\" diye soruyor.\n\n**Bezelyede yeşil tohum rengi sarıya baskın olsaydı aşağıdakilerden hangisi doğru olurdu?**",
["Sarı tohumlu bezelyelerin hepsi saf döl olurdu.","Yeşil tohumlu bezelyelerin hepsi yine saf döl olurdu.","Sarı tohumlu bezelyeler melez döl olurdu.","Hiçbir bezelye tohum rengi bakımından saf döl olmazdı."],
[None,"Yeşil baskın olsaydı yeşil tohumlu bir bezelye iki yeşil gen de, bir yeşil bir sarı gen de taşıyabilirdi.",
 "Sarı çekinik olacağı için sarı tohumlu bezelyeler iki sarı gen taşıyan saf döller olurdu.",
 "İki aynı gen taşıyan bezelyeler, baskınlık ne olursa olsun saf döldür."],
"Çekinik bir özelliği gösteren birey iki çekinik gen taşıdığı için her zaman saf döldür; baskın özelliği gösteren birey ise saf da melez de olabilir. Yeşil baskın olsaydı yeşil tohumlu bezelyeler saf ya da melez olabilir, çekinik olan sarı tohumlu bezelyelerin hepsi ise saf döl olurdu. Böylece bugün yeşil tohumlular için söylenen kesinlik sarı tohumlulara geçerdi.",kurgu="KG5")
# 31
q("oncullu","öncüllü","zor",
"Ziraat mühendisi Okan Bey, gövde boyu bakımından melez döl olan uzun gövdeli bir bezelye bitkisi hakkında öğrencilere üç bilgi veriyor. Bezelyede uzun gövde (U) baskın, kısa gövde (u) çekinik özelliktir.\n\nI. Bitkinin gövde boyuyla ilgili gen çiftindeki genler birbirinden farklıdır.\nII. Bitki, taşıdığı çekinik genin özelliği olan kısa gövdeyi gösterir.\nIII. Bitki kendi çiçek tozuyla tozlaşırsa yavruları arasında kısa gövdeli bitkiler görülebilir.\n\n**Okan Bey'in verdiği bilgilerden hangileri doğrudur?**",
ONC,["III de doğrudur; melez bitkinin taşıdığı iki çekinik gen yavruda bir araya gelebilir.","II yanlıştır; melez döl, baskın özellik olan uzun gövdeyi gösterir.",None,"I de doğrudur; melez döl iki farklı gen (Uu) taşır."],
"Melez döl, gen çiftinde farklı iki gen taşıyan bireydir; bitkinin genotipi Uu'dur (I). Baskın U geni çekinik u geninin etkisini örttüğü için bitki uzun gövdelidir; II yanlıştır. Bitki u genini taşıdığından, kendi tozuyla tozlaştığında bazı yavrularda iki u geni bir araya gelebilir ve kısa gövdeli bitkiler görülebilir (III).",sira=True,dogru="I ve III")
# 32
q("gorus_degerlendirme","bağlam","zor",
"Biyoloji kulübünde iki öğrenci baskın özellikler hakkında tartışıyor.\nArda: \"Baskın özellikler her zaman çekinik özelliklerden daha sık görülür; bir toplumda en yaygın özellik mutlaka baskın olandır.\"\nMelis: \"Bir özelliğin baskın olması, onun yalnız çekinik genle bir aradayken etkisini göstermesi demektir; ne kadar yaygın olacağını tek başına belirlemez.\"\n\n**Arda ile Melis'in görüşleri için hangisi doğrudur?**",
["Yalnız Melis'in görüşü doğrudur.","Yalnız Arda'nın görüşü doğrudur.","İkisinin görüşü de doğrudur.","İkisinin görüşü de yanlıştır."],
[None,"Baskınlık genlerin birbirine etkisini anlatır; bir özelliğin toplumda ne kadar sık görüleceğini tek başına belirlemez.",
 "Arda'nın görüşü yanlıştır; bir toplumdaki bireylerin çoğu çekinik genleri taşıyorsa çekinik özellik daha yaygın olabilir.",
 "Melis'in görüşü baskınlığın anlamını doğru açıklar."],
"Baskınlık, baskın genin çekinik genle bir arada bulunduğunda etkisini göstermesi demektir; Melis bunu doğru açıklamıştır. Bir özelliğin bir toplumda ne kadar sık görüleceği ise o toplumdaki bireylerin hangi genleri ne kadar taşıdığına bağlıdır. Örneğin bir bahçedeki bezelyelerin çoğu yeşil tohum geni taşıyorsa çekinik yeşil tohum daha yaygın olabilir; bu nedenle Arda yanılmaktadır.")
# 33
def _p33(ax):
    _krom(ax,0,0,h=3.2,w=.55,fc="#90a4ae",ec="#37474f",cift=False,bant=[(.85,"#78909c"),(.3,"#78909c")])
    ax.add_patch(mp.Rectangle((-.27,.25),.54,.3,fc="#ff7043",ec="#bf360c",lw=1.4,zorder=6))
    ax.annotate("",(.35,.4),(1.4,.4),arrowprops=dict(arrowstyle="-|>",lw=1.3,color="#bf360c"))
    _no(ax,1.7,.4,"K")
    ax.text(2.1,.4,"Bezelyede tohum renginin\noluşumunu sağlayan bölüm",va="center",fontsize=9.5)
    ax.text(0,-2.25,"Bezelyenin bir kromozomu",ha="center",fontsize=9.5,weight="bold")
    ax.set_xlim(-1.4,5.6); ax.set_ylim(-2.5,2.0); ax.set_aspect("equal"); ax.axis("off")
GEM["P73"]=("""Four panels in a row, realistic natural photographs of the same friendly adult domestic cat in the same bright room, each panel a close-up of one feature. Panel 1: the cat's front paw wrapped in a clean white bandage. Panel 2: the cat's neck wearing a plain red collar with no tag. Panel 3: the cat's side showing its dark striped tabby fur pattern. Panel 4: one ear of the cat with a small healed notch missing from its edge. No people, no blood, no text, no letters, no numbers.""",["K","L","M","N"])
q("kavram_iliskisi","görselli","kolay",
"Barınaktan sahiplenilen bir kedi yakında yavrulayacak. Veteriner, kediyi muayene ederken dört fotoğraf çekiyor ve kedinin sahibi Zeynep'e bunlardan yalnız birinde genlerin oluşturduğu bir karakter görüldüğünü söylüyor.\n\n**Veterinerin fotoğraflarından hangisinde yavrulara genlerle aktarılabilecek bir özellik vardır?**",
["K","L","M","N"],
["Vücuttaki her durumu kalıtsal sanır; patideki sargı sonradan takılmıştır, genlerle ilgisi yoktur.",
 "Kedide hep görülen her şeyi karakter sanır; tasma insanın taktığı bir eşyadır.",None,
 "Kalıcı olan her izi kalıtsal sanır; kulaktaki çentik sonradan yaralanmayla oluşmuş, genleri değiştirmemiştir."],
"Karakter, genlerin oluşumunu sağladığı ve anne babadan yavruya aktarılabilen özelliktir. Tüylerin çizgili desenli olması genlerle belirlenir ve yavrularda da görülebilir. Sargı ve tasma sonradan takılmıştır. Kulaktaki çentik kalıcı olsa da yaralanmayla oluşmuştur; yavrular çentikli kulakla doğmaz.","P73",sira=True,dogru="M",kurgu="KG1",islev="Öğrenci kedinin her fotoğraftaki özelliği bilgisini yalnız görselden alır.")
# 34
def _p34(ax):
    T=[("sarı",False),("sarı",True),("yeşil",False),("yeşil",True)]
    for i,(r,b) in enumerate(T):
        x=i*1.6; _tohum(ax,x,0,.45,r,b); _no(ax,x,.85,str(i+1))
    ax.set_xlim(-.7,5.5); ax.set_ylim(-.65,1.2); ax.set_aspect("equal"); ax.axis("off")
CIZ["P34"]=(_p34,(4.2,1.5))
q("kural_uygulama","görselli","kolay",
"Bir tohum bankasındaki görevli, dört farklı bezelye tohumunu numaralandırıp fotoğraflıyor. Bezelyede sarı tohum (S) yeşile (s), düzgün tohum (D) buruşuğa (d) baskındır.\n\n**Genotipi Ss dd olan bir bezelyenin tohumu, görevlinin fotoğrafındaki hangi tohuma benzer?**",
["2","1","3","4"],
[None,"Tohum şekli dd'dir; iki çekinik gen bir arada olduğu için tohum düzgün değil buruşuk olur.",
 "Ss genotipinde baskın S geni etkisini gösterir; tohum yeşil değil sarı olur.",
 "Tohum rengi için baskın S geni bulunduğundan tohum yeşil olamaz."],
"Tohum rengi için Ss genotipinde baskın S geni bulunur; tohum sarıdır. Tohum şekli için dd genotipinde iki çekinik gen bir aradadır; tohum buruşuktur. Fotoğraftaki sarı ve buruşuk tohum 2 numaralı tohumdur.","P34")
# 35
CIZ["P35"]=tab(["Bitki","Tohum rengi genotipi","Çiçek rengi genotipi"],
 [["K","SS","mm"],["L","Ss","Mm"],["M","ss","MM"],["N","Ss","mm"]],gen=(4.8,2.1),sut=[.2,.4,.4],fs=9.5)
q("veri_yorumlama","tablolu","orta",
"Bir araştırma serasındaki dört bezelye bitkisinin iki karakterine ait genotipleri tabloya yazılmış. S: sarı tohum, s: yeşil tohum; M: mor çiçek, m: beyaz çiçek genini gösteriyor.\n\n**Seradaki tabloya göre fenotipleri tamamen aynı olan iki bitki hangileridir?**",
["K ve N","K ve L","L ve N","L ve M"],
[None,"K beyaz çiçekli, L mor çiçeklidir; tohumları sarı olsa da fenotipleri aynı değildir.",
 "L mor çiçekli, N beyaz çiçeklidir; tohum rengi genotipleri aynı olsa da fenotipleri farklıdır.",
 "L sarı tohumlu, M yeşil tohumludur; çiçekleri mor olsa da fenotipleri farklıdır."],
"K (SS mm) ve N (Ss mm) bitkilerinin ikisi de tohum rengi için baskın S genini taşıdığından sarı tohumlu, çiçek rengi için iki çekinik m genini taşıdığından beyaz çiçeklidir. Genotipleri farklı olsa da fenotipleri tamamen aynıdır. L sarı tohumlu ve mor çiçekli, M ise yeşil tohumlu ve mor çiçeklidir.","P35")
# 36
GEM["P36"]=("""Two rows, clean textbook illustration of garden pea plants in small identical pots. Top row: two parent pea plants side by side, both with purple flowers. A thin arrow points down from the top row to the bottom row. Bottom row: eight young pea plants in pots, side by side; six of them have purple flowers and two of them (the third and the seventh from the left) have white flowers. No text, no numbers.""",["Ebeveynler","Yavrular"])
q("hipotez_sinama","görselli","zor",
"Ceyda, \"Bir özellik ebeveynlerin ikisinde de görülmüyorsa yavrularda da ortaya çıkmaz.\" hipotezini sınamak için mor çiçekli iki bezelyeyi birbirinin çiçek tozuyla tozlaştırıyor ve elde ettiği tohumları ekiyor. Bezelyede mor çiçek rengi beyaza baskındır.\n\n**Ceyda'nın fotoğrafladığı sonuç hipotez için ne gösterir?**",
["Hipotezi çürütür; ebeveynlerde görülmeyen beyaz çiçek bazı yavrularda ortaya çıkmıştır.","Hipotezi destekler; yavruların çoğu ebeveynler gibi mor çiçeklidir.","Hipotezi destekler; ebeveynlerin ikisi de mor çiçeklidir.","Hipotezi çürütür; yavru sayısı ebeveyn sayısından fazladır."],
[None,"Yavruların çoğunun mor olması, beyaz çiçekli yavruların varlığını ortadan kaldırmaz.",
 "Ebeveynlerin mor olması deneyin koşuludur; hipotezi sınayan sonuç yavruların çiçek rengidir.",
 "Yavru sayısının fazla olması çiçek rengiyle ilgili hipotez hakkında bilgi vermez."],
"Fotoğrafta ebeveynlerin ikisi de mor çiçekli iken yavrulardan ikisi beyaz çiçeklidir. Bu, ebeveynlerin ikisinin de beyaz çiçek genini melez hâlde taşıdığını ve bu genlerin bazı yavrularda bir araya geldiğini gösterir. Ebeveynlerde görülmeyen bir özellik yavrularda ortaya çıktığı için hipotez çürür.","P36")
# 37
def _p37(ax):
    for j,(g1,g2,et) in enumerate((("S","S","1. bitki"),("S","s","2. bitki"))):
        x=j*3.2
        _krom_gen(ax,x,0,h=2.2,w=.4,genler=[(.65,g1)],fc="#90caf9",ec="#1565c0",yan="sol")
        _krom_gen(ax,x+.9,0,h=2.2,w=.4,genler=[(.65,g2)],fc="#f8bbd0",ec="#ad1457")
        ax.text(x+.45,-1.55,et,ha="center",fontsize=10,weight="bold")
    ax.set_xlim(-1.0,5.2); ax.set_ylim(-1.85,1.4); ax.set_aspect("equal"); ax.axis("off")
CIZ["P37"]=(_p37,(4.0,2.2))
q("karsilastirma","görselli","orta",
"Bir laboratuvarda iki bezelye bitkisinin tohum rengi genlerini taşıyan karşılıklı kromozomları incelenmiş. S sarı tohum, s yeşil tohum genini gösteriyor; sarı tohum rengi baskındır.\n\n**Laboratuvardaki şemaya göre 1. ve 2. bitki karşılaştırıldığında hangisi doğrudur?**",
["İkisinin de tohumları sarıdır; ancak yalnız 2. bitki yeşil tohum geni taşır.","İkisi de tohum rengi bakımından saf döldür.","1. bitkinin tohumları sarı, 2. bitkininkiler yeşildir.","İkisinin genotipi aynı, fenotipi farklıdır."],
[None,"2. bitki farklı iki gen (Ss) taşıdığı için melez döldür.",
 "2. bitkide baskın S geni bulunduğundan tohumlar sarıdır.",
 "Genotipler farklıdır (SS ve Ss); fenotip ise aynıdır."],
"1. bitkinin iki kromozomunda da S geni vardır (SS); 2. bitkide ise bir S ve bir s geni bulunur (Ss). İki bitkide de baskın S geni olduğu için tohumların ikisi de sarıdır, yani fenotipleri aynıdır. Fark, yeşil tohum geninin yalnız 2. bitkide bulunması ve bu bitkinin melez döl olmasıdır.","P37")
# 38
q("bilgi_yeterliligi","bağlam","orta",
"Fide satan Elif, henüz bakla vermemiş bir bezelye fidesinin ileride hangi renkte bakla vereceğini müşterisine kesin olarak söylemek istiyor. Bezelyede yeşil bakla rengi sarıya baskındır. Elif'in, fidenin üreticisine yalnız bir soru sorma hakkı var.\n\n**Aşağıdaki yanıtlardan hangisi Elif'in bakla rengini kesin söylemesine yeter?**",
["\"Bakla rengi genlerinden biri baskındır.\"","\"Bakla rengi genlerinden biri çekiniktir.\"","\"Bu fidenin annesi yeşil baklalıydı.\"","\"Bu fidenin tohumu yeşil renkliydi.\""],
[None,"Tek bir çekinik genin sarı baklaya yettiğini sanır; öteki gen baskınsa baklalar yeşil olur.",
 "Yavrunun annesine benzeyeceğini kesin sanır; anne çekinik gen taşıyor ve bunu fideye aktarmış olabilir.",
 "Tohum rengi ile bakla rengini aynı karakter sanır; bunlar farklı genlerle belirlenir."],
"Baskın gen, yanındaki gen baskın da olsa çekinik de olsa etkisini gösterir. Bu yüzden genlerden birinin baskın olduğunu bilmek yeşil bakla için yeterlidir; ikinci geni bilmeye gerek yoktur. Çekinik gen bilgisi tek başına yetmez, çünkü öteki gen sonucu değiştirir. Annenin görünüşü ve tohum rengi de kesin sonuç vermez.",kurgu="KG9")
# 39
GEM["P39"]=("""One panel: a garden bed of pea plants on a sunny day, clean textbook illustration. Several pea flowers on the plants are each covered with a small white paper bag tied loosely at the base with string. A bee is flying near an uncovered flower on another plant in the background. A pair of small tweezers and a fine paintbrush lie on a wooden plank beside the bed. No people, no text, no numbers.""",[])
q("neden_sonuc","görselli","kolay",
"Bir botanik bahçesinde, bezelyelerle kalıtım deneyi yapan araştırmacılar bazı çiçeklerin üzerini küçük kâğıt torbalarla örtüyor.\n\n**Araştırmacıların çiçeklerin üzerini torbayla örtmesinin nedeni hangisidir?**",
["Başka bitkilerden istenmeyen çiçek tozu gelmesini engellemek","Çiçeklerin güneş ışığından hiç yararlanmamasını sağlamak","Çiçeklerin rengini değiştirerek yeni fenotipler elde etmek","Bitkilerin genotipini torba içinde değiştirmek"],
[None,"Torba yalnız çiçeği örter; bitkinin yaprakları güneş ışığından yararlanmaya devam eder.",
 "Torba çiçek tozunun giriş çıkışını denetler; çiçeklerin rengini değiştirmez.",
 "Torba bitkinin genlerini değiştiremez; yalnız hangi çiçek tozuyla tozlaşacağını denetler."],
"Kalıtım deneylerinde araştırmacılar hangi çiçek tozunun hangi çiçeğe ulaştığını bilmek zorundadır. Fotoğraftaki arı gibi böcekler ya da rüzgâr, başka bitkilerden çiçek tozu getirerek sonuçları bozabilir. Çiçeklerin torbayla örtülmesi bu istenmeyen tozlaşmayı engeller ve yavruların genlerinin bilinen ebeveynlerden gelmesini sağlar.","P39")
# 40
GEM["P40"]=("""One panel: a section of an indoor wall, clean illustration. Most of the wall is painted a solid purple colour. In one area near the middle, a palm-sized patch of the purple paint has been scraped off, revealing an older white paint layer underneath. A paint scraper lies on the floor below. No people, no text, no numbers.""",[])
q("model_benzetme","görselli","kolay",
"Odasını yenileyen Tuna, duvardaki mor boyanın bir köşesini kazıyınca altında eski beyaz boyayı görüyor. Fen öğretmeni bu durumu melez döl bir bezelyenin çiçek rengine benzetiyor; bezelyede mor çiçek beyaza baskındır.\n\n**Öğretmenin benzetmesinde duvardaki mor boyanın altında kalan beyaz boya neyi temsil eder?**",
["Melez döldeki, etkisi görülmeyen çekinik geni","Melez döldeki baskın geni","Bitkinin çiçek rengi fenotipini","Saf döl beyaz çiçekli bitkinin genotipini"],
[None,"Baskın gen, duvarda görünen mor boyaya karşılık gelir.",
 "Görünen çiçek rengi duvarın dışarıdan görünen mor rengine benzer.",
 "Benzetmede tek bir duvar, yani mor görünen tek bir melez birey vardır."],
"Melez döl bezelye bir mor, bir beyaz çiçek geni taşır ama mor çiçek açar. Duvarda da beyaz boya hâlâ vardır ama üstündeki mor boya nedeniyle görünmez. Bu nedenle alttaki beyaz boya, melez bireyde bulunan ama etkisini gösteremeyen çekinik geni temsil eder.","P40")
# 41
q("varsayim","bağlam","zor",
"Bir sınıf tartışmasında öğretmen, fenotipin hem genotipin hem de çevre koşullarının etkisiyle oluştuğunu hatırlatıyor ve \"Fenotip yalnız genotipe bağlı olsaydı, çevrenin hiçbir etkisi olmasaydı...\" diyerek bir soru soruyor.\n\n**Fenotip yalnız genotipe bağlı olsaydı aşağıdakilerden hangisi beklenirdi?**",
["Aynı genotipteki iki bezelye, farklı ışık ve su koşullarında yetişse de aynı görünüşte olurdu.","Fenotipleri aynı olan bezelyelerin genotipleri de her zaman farklı olurdu.","Melez döl bezelyeler çekinik özelliği gösterirdi.","Bezelyelerde baskın ve çekinik gen ayrımı ortadan kalkardı."],
[None,"Fenotipin yalnız genotipe bağlı olması, aynı görünüşün farklı genotiplerden oluşmasını engellemez; SS ve Ss yine aynı görünürdü.",
 "Baskın genin çekinik geni örtmesi çevreden değil genlerin kendisinden kaynaklanır; melez döl yine baskın özelliği gösterirdi.",
 "Baskınlık genler arasındaki bir ilişkidir; çevrenin etkisinin olmaması bu ilişkiyi değiştirmez."],
"Bugün aynı genotipteki iki bitki farklı ışık ve su koşullarında farklı boy ve renkte görünebilir; bunun nedeni çevrenin fenotip üzerindeki etkisidir. Çevrenin hiçbir etkisi olmasaydı aynı genotipe sahip bireyler hangi koşulda yetişirse yetişsin aynı görünüşte olurdu. Baskınlık ilişkileri ise genlerin kendi özelliği olduğu için değişmezdi.")
# 42
def _p42(ax):
    for j,(boy,ck,uc,et) in enumerate(((2.6,"mor",False,"K"),(1.2,"mor",False,"L"),(2.6,"beyaz",True,"M"))):
        x=j*2.0; _bitki(ax,x,0,boy,ck,uc); ax.text(x,-.55,et,ha="center",fontsize=11,weight="bold")
    ax.set_xlim(-.9,4.9); ax.set_ylim(-.85,3.2); ax.set_aspect("equal"); ax.axis("off")
CIZ["P42"]=(_p42,(4.0,2.9))
q("oncullu","öncüllü","zor",
"Bir okul bahçesindeki üç bezelye bitkisi çizilerek bir posterde gösterilmiş. Bezelyede uzun gövde kısaya, mor çiçek beyaza, gövde boyunca yanda dizilen çiçek uçta toplanan çiçeğe baskındır.\n\nI. L, gövde boyu bakımından saf döldür.\nII. M, çiçek rengi bakımından saf döldür.\nIII. K, çiçeklerin konumu bakımından saf döldür.\n\n**Posterdeki bitkilere göre yukarıdakilerden hangileri kesinlikle doğrudur?**",
ONC,["II de kesinlikle doğrudur; M'nin beyaz çiçekleri çekinik bir özelliktir.",None,"III kesin değildir; K'nin çiçekleri yanda dizilmiştir ve bu baskın bir özelliktir.","I de kesinlikle doğrudur; ayrıca III kesin değildir."],
"L kısa gövdelidir; kısa gövde çekinik olduğu için L bu karakter bakımından kesinlikle saf döldür (I). M beyaz çiçeklidir; beyaz çiçek çekinik olduğundan M çiçek rengi bakımından saf döldür (II). K'nin çiçekleri gövde boyunca yanda dizilmiştir; bu baskın özellik saf döllerde de melez döllerde de görülebileceği için III kesin değildir.","P42",sira=True,dogru="I ve II")
# 43
CIZ["P43"]=tab(["No","İfade","İşaret"],
 [["1","Genotipi aynı olan bireylerin fenotipi aynı ortamda aynı olur.","D"],
  ["2","Saf döl bireyler yalnız baskın genler taşır.","D"],
  ["3","Gen çiftindeki genlerden biri anneden, diğeri babadan gelir.","D"],
  ["4","Melez döl bireyler çekinik geni yavrularına aktarabilir.","Y"],
  ["5","Kısa gövdeli bezelyeler gövde boyu bakımından saf döldür.","D"]],gen=(6,2.5),sut=[.07,.73,.2],fs=9)
q("dy_dizisi","görselli","zor",
"Bir kalıtım sınavında her ifade doğru (D) ya da yanlış (Y) olarak işaretleniyor; her doğru işaret 4 puan, yanlış işaret 0 puan değerinde. Bezelyede uzun gövde kısa gövdeye baskındır. Hande'nin işaretleri tabloda verilmiş.\n\n**Tabloya göre Hande bu bölümden kaç puan alır?**",
["12","8","16","20"],
[None,"2. ve 4. ifadelerin ikisi de yanlış işaretlenmiştir; doğru işaret sayısı 2 değil 3'tür.",
 "4. ifade doğrudur ama Hande Y işaretlemiştir; bu nedenle 4 doğru işaret yoktur.",
 "Hande 2. ve 4. ifadelerde hata yapmıştır; bütün işaretler doğru değildir."],
"1, 3 ve 5. ifadeler doğrudur ve Hande bunları D işaretlemiştir. 2. ifade yanlıştır, çünkü ss gibi iki çekinik gen taşıyan bireyler de saf döldür; Hande bunu D işaretlemiştir. 4. ifade doğrudur, çünkü melez döl taşıdığı çekinik geni yavrusuna aktarabilir; Hande bunu Y işaretlemiştir. Böylece 3 doğru işaretle 12 puan alır.","P43")
# 44
q("gorus_degerlendirme","bağlam","orta",
"Bir belgeselde katırın at ile eşeğin çiftleşmesinden doğduğunu öğrenen iki öğrenci \"melez\" kelimesini tartışıyor.\nDeniz: \"Bezelyede melez döl de katır gibi iki farklı canlı türünden oluşan bireydir.\"\nEmre: \"Bezelyede melez döl, bir karakter için gen çiftinde birbirinden farklı iki gen taşıyan bezelyedir.\"\n\n**Deniz ile Emre'nin görüşleri için hangisi doğrudur?**",
["Yalnız Emre'nin görüşü doğrudur.","Yalnız Deniz'in görüşü doğrudur.","İkisinin görüşü de doğrudur.","İkisinin görüşü de yanlıştır."],
[None,"Melez döl bezelye de bir bezelyedir; iki farklı türden oluşmaz.",
 "Deniz kelimenin günlük dildeki anlamını kalıtımdaki kavramla karıştırmıştır.",
 "Emre melez dölü kalıtımdaki anlamıyla doğru tanımlamıştır."],
"Kalıtımda melez döl, bir karakter için gen çiftinde birbirinden farklı iki gen taşıyan bireydir; örneğin Ss genotipli bezelye. Bu birey de bir bezelyedir ve iki farklı türün çiftleşmesiyle ilgili değildir. Bu nedenle Emre haklı, Deniz ise kelimenin günlük kullanımını kalıtım kavramıyla karıştırmıştır.")
# 45
q("cikarim","bağlam","kolay",
"Bir araştırmacı, sarı tohumdan yetişen bir bezelyenin tohum rengi genotipini Ss olarak belirliyor. Ardından aynı bitkinin yaprağından bir hücre alıp çekirdeğindeki tohum rengi genlerini inceliyor. Yapraklar yeşil, tohumlar sarı.\n\n**Araştırmacının yaprak hücresinde hangi genleri bulması beklenir?**",
["S ve s genlerinin ikisini","Yalnız S genini","Yalnız s genini","Tohum rengi geni bulamaması"],
[None,"Yalnız etkisi görülen genin hücrede bulunduğunu sanır; çekinik gen etkisini göstermese de hücrede vardır.",
 "Yaprağın yeşil olmasını yeşil tohum genine bağlar; yaprak rengi ile tohum rengi farklı karakterlerdir.",
 "Tohum rengi geninin yalnız tohumda bulunduğunu sanır; bitkinin vücut hücreleri aynı genotipi taşır."],
"Bir bitkinin vücut hücreleri aynı kalıtsal bilgiyi taşır; genotip organdan organa değişmez. Bitkinin tohum rengi genotipi Ss olduğuna göre yaprak hücresinde de bir S, bir s geni bulunur. Çekinik s geninin etkisinin görülmemesi yok olduğu anlamına gelmez. Yaprağın yeşil olması ise başka bir karakterdir.",kurgu="KG2")
# 46
CIZ["P46"]=tab(["Kavram","Bezelyeden örnek"],
 [["Fenotip","Buruşuk tohum"],["Genotip","Dd"],["Saf döl","DD genotipli bezelye"],["Melez döl","dd genotipli bezelye"]],gen=(4.6,2.1),sut=[.36,.64],fs=9.5)
q("hata_bulma","tablolu","kolay",
"Performans ödevi hazırlayan Pelin, kalıtım kavramlarını bezelyeden örneklerle eşleştirip bir tabloya yazıyor. D düzgün tohum, d buruşuk tohum genini gösteriyor.\n\n**Pelin'in tablosundaki hangi eşleştirme yanlıştır?**",
["Melez döl – dd genotipli bezelye","Fenotip – Buruşuk tohum","Genotip – Dd","Saf döl – DD genotipli bezelye"],
[None,"Buruşuk tohum gözlenebilen bir özelliktir; fenotip örneğidir.",
 "Dd, bezelyenin tohum şekliyle ilgili gen yapısını gösterir; genotip örneğidir.",
 "DD genotipinde iki aynı gen vardır; saf döl örneğidir."],
"Melez döl, gen çiftinde farklı iki gen taşıyan bireydir; tohum şekli için örneği Dd genotipli bezelyedir. dd genotipli bezelye iki aynı gen taşıdığı için saf döldür; Pelin bu satırda hata yapmıştır. Diğer satırlar fenotip, genotip ve saf döl kavramlarını doğru örneklerle eşleştirir.","P46")
# 47
CIZ["P47"]=cubukg(["UU","Uu","uu","uu "],[182,178,46,51],"Gövde boyu (cm)",renk="#43a047",ylim=(0,210),xl="Bitkinin gövde boyu genotipi",gen=(4.6,2.9))
q("veri_yorumlama","grafikli","zor",
"Bir tarım öğrencisi, aynı tarlada yetiştirilen ve gövde boyu genotipleri bilinen dört bezelye bitkisinin boyunu ölçüp grafiğe geçiriyor. U uzun gövde, u kısa gövde genini gösteriyor.\n\n**Öğrencinin grafiğine göre aşağıdakilerden hangisi söylenebilir?**",
["Uu genotipli bitki, baskın olan uzun gövde özelliğini göstermiştir.","Uu genotipli bitki, UU ve uu bitkilerinin ortası bir boyda olmuştur.","Kısa gövdeli iki bitki gövde boyu bakımından melez döldür.","Bitkilerin boyları genotiplerinden bağımsızdır."],
[None,"Uu bitkisinin boyu (178 cm) UU bitkisininkine (182 cm) çok yakındır; ara bir boy görülmemiştir.",
 "Kısa gövdeli bitkiler uu genotiplidir; iki aynı gen taşıdıkları için saf döldür.",
 "U geni taşıyan iki bitki uzun, taşımayan iki bitki kısa olmuştur; boy genotiple ilişkilidir."],
"Grafikte U genini taşıyan UU ve Uu bitkileri yaklaşık 180 cm boyundayken uu bitkileri 50 cm civarında kalmıştır. Uu bitkisinin UU kadar uzun olması, baskın U geninin çekinik u geninin etkisini örttüğünü gösterir. uu bitkilerinin aralarındaki küçük boy farkı ise aynı genotipte bile küçük fenotip farklılıkları olabileceğini gösterir.","P47")
# 48
GEM["P48"]=("""Four panels in a row, clean textbook close-up illustrations on a plain white background. Panel 1: a small pile of round, smooth, bright yellow dry pea seeds. Panel 2: a single purple garden pea flower. Panel 3: a small pile of round, smooth, green dry pea seeds. Panel 4: a single white garden pea flower. No text, no numbers.""",["K","L","M","N"])
q("kavram_iliskisi","görselli","kolay",
"Bir tohumcu, satış standına bezelye bitkisinin bazı özelliklerini gösteren dört fotoğraf asıyor.\n\n**Tohumcunun fotoğraflarından hangi ikisi aynı karakterin farklı hâllerini gösterir?**",
["K ve M","K ve L","L ve M","M ve N"],
[None,"K tohum rengini, L çiçek rengini gösterir; bunlar farklı karakterlerdir.",
 "L çiçek rengini, M tohum rengini gösterir; bunlar farklı karakterlerdir.",
 "M tohum rengini, N çiçek rengini gösterir; bunlar farklı karakterlerdir."],
"Karakter, canlıda gözlenen ve kalıtımla aktarılan bir özelliktir; tohum rengi bir karakter, sarı ve yeşil bu karakterin iki farklı hâlidir. K'de sarı, M'de yeşil tohum bulunduğu için ikisi tohum rengi karakterinin farklı hâlleridir. L ve N ise çiçek rengi karakterinin hâlleridir ve seçeneklerde birlikte verilmemiştir.","P48")
# 49
q("bilimin_dogasi","bağlam","orta",
"Gregor Mendel bezelyelerle yaptığı çalışmaların sonuçlarını 1866'da yayımladı, ancak çalışmaları uzun yıllar ilgi görmedi. 1900 yılında üç farklı bilim insanı, birbirinden habersiz yürüttükleri araştırmalarda Mendel'inkine benzer sonuçlara ulaşınca çalışmalar yeniden değerlendirildi.\n\n**Bu tarihî örnek bilimin doğasıyla ilgili hangi yargıyı en iyi destekler?**",
["Bilimsel bir bulgu, farklı araştırmacıların benzer sonuçlara ulaşmasıyla güç kazanabilir.","Bilimsel bilgiler ilk yayımlandıkları anda herkes tarafından kabul edilir.","Bir bilim insanının sonuçları başka araştırmalarla sınanamaz.","Bilimsel bilgiler yalnız tek bir bilim insanının çalışmasıyla oluşur."],
[None,"Mendel'in çalışmaları yayımlandıktan sonra uzun yıllar ilgi görmemiştir.",
 "1900'deki araştırmalar Mendel'in sonuçlarını farklı çalışmalarla sınamış ve desteklemiştir.",
 "Mendel'in bulguları başka bilim insanlarının çalışmalarıyla birlikte güç kazanmıştır."],
"Mendel'in sonuçları ilk yayımlandığında geniş kabul görmemiş, ancak başka bilim insanlarının bağımsız araştırmalarında benzer sonuçlar elde edilince önem kazanmıştır. Bu durum, bilimsel bilginin tekrarlanabilir ve sınanabilir olduğunu, farklı araştırmalarla desteklendikçe güçlendiğini gösterir.")
# 50
CIZ["P74"]=tab(["Bitki","Etikette okunan","Bitkiyle ilgili not"],[["K","S ■","Tohumları sarı"],["L","■ s","Tohumları yeşil"],["M","■ s","Tohumları sarı"],["N","S ■","Kendi tozuyla yeşil tohum da verdi"]],gen=(6,2.2))
q("bilgi_yeterliligi","tablolu","orta",
"Botanik bahçesindeki etiketler yağmurda ıslanmış ve dört bezelyenin tohum rengi genotipindeki harflerden biri silinmiş. Bahçıvan Kemal, silinen harfleri bitkilerle ilgili notlardan bulmaya çalışıyor. Sarı tohum (S) yeşile (s) baskındır.\n\n**Kemal hangi bitkinin silinen harfini kesin olarak <u>yazamaz</u>?**",
["K","L","M","N"],
[None,"Yeşil tohumun iki genotipte görülebileceğini sanır; çekinik özellik için iki gen de s olmalıdır.",
 "Yanında s geni olan bitkinin yeşil tohum vereceğini sanır; tohumlar sarı olduğuna göre silinen harf S'dir.",
 "Yavru bilgisini genotiple ilişkilendirmez; yeşil tohum verebilmesi bitkide s geni bulunduğunu gösterir."],
"L'nin tohumları yeşildir; genotipi ss, silinen harf s'dir. M'de s vardır ama tohumlar sarıdır; silinen harf S'dir. N yeşil tohum da verdiği için s geni taşır; silinen harf s'dir. K'de ise S geninin yanında S de s de bulunsa tohumlar sarı olur; bu yüzden silinen harf kesin yazılamaz.","P74",kurgu="KG9",islev="Öğrenci etiketlerde kalan harf ve bitki notu bilgisini yalnız görselden alır.")

# ===================== OYSS =====================
# O1 — deney tasarlatan
GEM["P51"]=("""One panel: materials neatly arranged on a garden potting table, clean textbook illustration, seen from slightly above. A single potted garden pea plant with several unopened flower buds and a few open white-purple flowers; a stack of small white paper bags; a roll of thin string; a fine paintbrush; a pair of small tweezers; a few empty plant pots and a bag of potting soil; blank plant tags. No people, no text, no numbers.""",[])
o("deney_tasarimi","zor",
"Murat, sarı tohumlu bir bezelye bitkisinin tohum rengi bakımından saf döl mü yoksa melez döl mü olduğunu masadaki malzemelerle belirlemek istiyor. Bezelyede sarı tohum rengi yeşile baskındır.",
[("Bitkinin genotipini yalnız tohum rengine bakarak neden belirleyemeyeceğini açıklayınız.","Sarı tohum baskın özelliktir; SS genotipli saf döl ile Ss genotipli melez döl bitkilerin ikisi de sarı tohum verir. Görünüşleri aynı olduğu için genotip yalnız fenotipten anlaşılamaz.",2,
  "Sarı tohumun baskın olduğunu söyleyip iki genotipin aynı görünüşü verdiğini açıklamayan cevap 1 puan."),
 ("Malzemeleri kullanarak izleyeceği yolu sırasıyla yazınız.","1) Açılmamış çiçekleri kâğıt torbayla örtüp bağlamak; böylece başka bitkilerden çiçek tozu gelmesini engellemek. 2) Bitkinin kendi çiçek tozunu fırçayla aynı bitkinin çiçeklerine taşımak ve torbaları yeniden kapatmak. 3) Oluşan baklalardaki tohumları toplayıp renklerini incelemek (gerekirse ekip yeni bitkilerin tohumlarına da bakmak).",3,
  "Kendi tozuyla tozlaştırma ve tohumların incelenmesini yazıp istenmeyen tozlaşmanın önlenmesini belirtmeyen cevap 2 puan; yalnız \"tohumlarını ekip bakarım\" diyen cevap 1 puan."),
 ("Bitkinin saf döl ve melez döl olması durumunda hangi sonuçların beklendiğini yazınız.","Saf döl (SS) ise tohumların hepsi sarı olur. Melez döl (Ss) ise tohumların çoğu sarı olmakla birlikte bazıları yeşil çıkar; çünkü iki çekinik gen bazı tohumlarda bir araya gelir.",2,
  "İki durumdan yalnız birinin sonucunu doğru yazan cevap 1 puan.")],"P51")
# O2
CIZ["P52"]=harita({"a":(0,3.2,"Karakter","#e3f2fd"),"b":(0,1.6,"1","#fff59d"),"c":(4.4,1.6,"2","#fff59d"),"d":(4.4,3.2,"Gen çifti","#e3f2fd"),
                   "e":(0,0,"3","#fff59d"),"f":(4.4,0,"4","#fff59d")},
                  [("a","b","gözlenebilen\nhâli"),("d","c","harflerle\ngösterimi"),("c","b","çevreyle birlikte\nbelirler"),("c","e","iki gen aynıysa"),("c","f","iki gen farklıysa")],
                  gen=(5.4,3.4),xl=(-1.3,5.9),yl=(-.6,3.8),fs=9.5)
o("kavram_iliskisi","orta",
"Bir öğrencinin kalıtım konusu için hazırladığı kavram haritasında dört kutu numaralandırılıp boş bırakılmıştır.",
[("1, 2, 3 ve 4 numaralı kutulara yazılması gereken kavramları yazınız.","1: Fenotip. 2: Genotip. 3: Saf döl. 4: Melez döl.",4,
  "Dört kutudan üçünü doğru dolduran cevap 3 puan, ikisini dolduran 2 puan, birini dolduran 1 puan."),
 ("Haritaya göre \"3\" ve \"4\" kavramları için bezelyenin tohum şekli karakterinden (D: düzgün, d: buruşuk) birer genotip örneği yazınız.","3 (saf döl): DD ya da dd. 4 (melez döl): Dd.",2,
  "İki örnekten yalnız birini doğru yazan cevap 1 puan."),
 ("Haritadaki \"çevreyle birlikte belirler\" bağlantısını bir örnekle açıklayınız.","Fenotip genotip ile çevre koşullarının birlikte etkisiyle oluşur; örneğin uzun gövde genine sahip bir bezelye az ışıklı ya da susuz ortamda beklenenden kısa ve zayıf kalabilir.",2,
  "Çevrenin fenotipi etkilediğini söyleyip örnek vermeyen cevap 1 puan.")],"P52")
# O3
CIZ["P53"]=tab(["Bitki","Tohum rengi\n(S: sarı, s: yeşil)","Çiçek rengi\n(M: mor, m: beyaz)","Gövde boyu\n(U: uzun, u: kısa)"],
 [["K","SS","Mm","uu"],["L","ss","mm","Uu"],["M","Ss","MM","UU"]],gen=(5.8,1.9),sut=[.1,.3,.3,.3],fs=9)
o("kural_uygulama","orta",
"Bir araştırma serasında üç bezelye bitkisinin üç karakterine ait genotipleri belirlenip tabloya yazılmıştır.",
[("K, L ve M bitkilerinin fenotiplerini (tohum rengi, çiçek rengi, gövde boyu) yazınız.","K: sarı tohumlu, mor çiçekli, kısa gövdeli. L: yeşil tohumlu, beyaz çiçekli, uzun gövdeli. M: sarı tohumlu, mor çiçekli, uzun gövdeli.",3,
  "Üç bitkiden ikisinin fenotipini doğru yazan cevap 2 puan; yalnız birini doğru yazan cevap 1 puan."),
 ("Her bitkinin hangi karakterler bakımından melez döl olduğunu yazınız.","K: çiçek rengi. L: gövde boyu. M: tohum rengi.",2,
  "Üç bitkiden yalnız ikisi için doğru karakteri yazan cevap 1 puan."),
 ("K ve M bitkilerinin tohum ve çiçek rengi fenotipleri aynı olduğu hâlde genotiplerinin farklı olmasını açıklayınız.","Baskın özellik, iki baskın gen taşıyan saf döllerde de bir baskın bir çekinik gen taşıyan melez döllerde de görülür. K tohum rengi için SS, M ise Ss olduğu hâlde ikisinin tohumları sarıdır; çiçek renginde de K Mm, M ise MM'dir.",2,
  "Baskın genin melez dölde etkisini gösterdiğini söyleyip tablodan örnek vermeyen cevap 1 puan.")],"P53")
# O4
CIZ["P54"]=tab(["Bitki","Çiçek rengi","Kendi tozuyla elde edilen yavruların çiçek rengi"],
 [["1","Mor","96 mor"],["2","Mor","71 mor, 24 beyaz"],["3","Beyaz","88 beyaz"],["4","Mor","102 mor"]],gen=(5.6,2.0),sut=[.12,.2,.68],fs=9)
o("deney_yorumlama","orta",
"Bir ziraat mühendisi, çiçek rengi bilinen dört bezelyeyi kendi çiçek tozlarıyla tozlaştırmış ve elde ettiği yavruların çiçek renklerini kaydetmiştir. Bezelyede mor çiçek beyaza baskındır.",
[("Hangi bitkilerin çiçek rengi bakımından saf döl olduğunu tablodan gerekçesiyle yazınız.","1, 3 ve 4. bitkiler; bu bitkilerin bütün yavruları ebeveynle aynı çiçek rengindedir.",2,
  "Saf döl bitkilerden ikisini doğru gerekçeyle yazan cevap 1 puan."),
 ("2. bitkinin genotipini harflerle (M, m) yazıp bu sonuca nasıl ulaştığınızı açıklayınız.","Mm. Bitki mor çiçeklidir ama yavruları arasında beyaz çiçekliler çıkmıştır; bu, bitkinin beyaz çiçek genini çekinik hâlde taşıdığını gösterir.",3,
  "Mm yazıp gerekçede yalnız \"beyaz yavru çıktı\" diyerek çekinik genin taşındığını açıklamayan cevap 2 puan; genotipi yanlış yazıp beyaz yavrulara dikkat çeken cevap 1 puan."),
 ("3. bitkinin genotipinin yavrulara bakmadan da söylenip söylenemeyeceğini açıklayınız.","Evet; beyaz çiçek çekinik bir özellik olduğu için yalnız iki çekinik gen bir aradayken görülür. Beyaz çiçekli bitki mm genotiplidir.",2,
  "\"Evet\" deyip çekinik özelliğin yalnız mm genotipinde görüldüğünü açıklamayan cevap 1 puan.")],"P54")
# O5 — model tasarlatan
GEM["P55"]=("""One panel: classroom craft materials on a table, top view, clean illustration. Two small cloth drawstring bags, one blue and one red; a bowl of large purple beads; a bowl of large white beads; a few short pieces of string; a small stack of blank white index cards; two pencils. No people, no text, no numbers.""",[])
o("model_tasarimi","orta",
"Sınıfta kalıtım kavramlarını canlandırmak isteyen Yasemin, bezelyenin çiçek rengi karakteri için masadaki malzemelerle bir model oyunu tasarlayacak. Bezelyede mor çiçek beyaza baskındır.",
[("Torbaların ve boncukların modelde neyi temsil edeceğini yazınız.","Mavi torba anneden, kırmızı torba babadan gelen genleri; mor boncuk baskın mor çiçek genini (M), beyaz boncuk çekinik beyaz çiçek genini (m) temsil eder.",2,
  "Boncukları genlerle doğru eşleştirip torbaların anne-baba kaynağını göstermesini belirtmeyen cevap 1 puan."),
 ("Oyunda bir öğrencinin \"yavru bezelye\"nin genotipini ve fenotipini nasıl belirleyeceğini adım adım yazınız.","Öğrenci gözü kapalı her torbadan bir boncuk çeker ve iki boncuğu ipe dizer; bu iki boncuk yavrunun genotipidir (MM, Mm ya da mm). Dizide en az bir mor boncuk varsa yavru mor çiçekli, iki boncuk da beyazsa beyaz çiçekli kabul edilir ve sonuç karta yazılır.",3,
  "Her torbadan bir boncuk çekmeyi ve genotip yazmayı doğru anlatıp fenotipin baskınlığa göre belirlenmesini açıklamayan cevap 2 puan; yalnız \"boncuk çekeriz\" diyen cevap 1 puan."),
 ("Oyunda saf döl ve melez döl yavruların nasıl tanınacağını açıklayınız.","İpe dizilen iki boncuk aynı renkteyse (iki mor ya da iki beyaz) yavru saf döl, farklı renkteyse (bir mor bir beyaz) melez döldür.",2,
  "Yalnız saf ya da yalnız melez dölün nasıl tanınacağını yazan cevap 1 puan.")],"P55")
# O6
def _p56(ax):
    L=[("1","Gen: Karakterlerin oluşumunu sağlayan kalıtım birimidir."),("2","Genotip: Bireyin dış görünüşüdür."),
       ("3","Çekinik gen: Baskın genin yanında etkisini gösteremeyen gendir."),("4","Melez döl: Gen çiftinde iki aynı gen taşıyan bireydir."),
       ("5","Baskın gen: Büyük harfle gösterilir.")]
    ax.add_patch(mp.FancyBboxPatch((0,-.2),10.2,5.6,boxstyle="round,pad=.1",fc="#fffde7",ec="#8d6e63",lw=1.5))
    ax.text(5.1,5.0,"KALITIM SÖZLÜĞÜM",ha="center",fontsize=11,weight="bold",color="#5d4037")
    for i,(n,t) in enumerate(L):
        y=4.1-i*.9; _no(ax,.5,y,n); ax.text(1.0,y,t,va="center",fontsize=9.5)
    ax.set_xlim(-.2,10.4); ax.set_ylim(-.4,5.6); ax.axis("off")
CIZ["P56"]=(_p56,(5.8,3.3))
o("hata_bulma","kolay",
"Selda, sınıf panosu için kalıtım kavramlarını tanımladığı bir sözlük posteri hazırlamıştır. Öğretmeni posterde iki tanımın yanlış olduğunu söylemiştir.",
[("Yanlış olan tanımların numaralarını yazınız.","2 ve 4.",2,
  "Yanlış tanımlardan yalnız birini bulan cevap 1 puan."),
 ("Yanlış tanımları düzelterek yeniden yazınız.","2: Genotip, bireyin bir karakterle ilgili gen yapısıdır (ör. Ss). 4: Melez döl, gen çiftinde birbirinden farklı iki gen taşıyan bireydir.",3,
  "İki tanımı doğru düzeltip örnek ya da ayrıntı eksik bırakan cevap 2 puan; yalnız bir tanımı düzelten cevap 1 puan."),
 ("Selda'nın 2 numaralı tanımda karıştırdığı kavramı yazıp iki kavram arasındaki ilişkiyi açıklayınız.","Fenotip. Fenotip bireyin dış görünüşüdür ve genotip ile çevre koşullarının birlikte etkisiyle ortaya çıkar.",2,
  "Fenotip kavramını bulup genotip ile ilişkisini açıklamayan cevap 1 puan.")],"P56")
# O7
def _p57(ax):
    G=[("Ece","Annem ile babamın göz rengi aynı; bu yüzden benim de gözlerim kesinlikle onlarınkiyle aynı renkte olmalı.","#e3f2fd","#1565c0"),
       ("Kaan","Bir özellik anne-babada görülmese bile genleri taşınıyorsa çocukta ortaya çıkabilir.","#fce4ec","#ad1457"),
       ("Nil","Saf döl bir canlı yalnız baskın genler taşır; çekinik genler hep melez döllerde bulunur.","#e8f5e9","#2e7d32")]
    for i,(ad,t,fc,ec) in enumerate(G):
        y=-i*1.4
        ax.add_patch(mp.Circle((.45,y),.38,fc=fc,ec=ec,lw=1.5)); ax.text(.45,y,ad[0],ha="center",va="center",fontsize=11,weight="bold",color=ec)
        ax.text(.45,y-.55,ad,ha="center",va="top",fontsize=9,weight="bold")
        ax.text(1.35,y,textwrap.fill(t,52),ha="left",va="center",fontsize=9.5,bbox=dict(boxstyle="round,pad=.45",fc=fc,ec=ec,lw=1.2))
        ax.plot([.88,1.2],[y,y],c=ec,lw=1.2)
    ax.set_xlim(0,8.8); ax.set_ylim(-3.5,.65); ax.axis("off")
CIZ["P57"]=(_p57,(5.9,3.0))
o("gorus_degerlendirme","orta",
"Bir fen dersinde öğrenciler, ailelerindeki özelliklerden yola çıkarak kalıtımla ilgili görüşlerini paylaşmıştır.",
[("Görüşü doğru olan öğrenciyi yazıp gerekçelendiriniz.","Kaan. Anne ve baba bir özelliğin çekinik genini melez hâlde taşıyıp o özelliği göstermeyebilir; bu çekinik genler çocukta bir araya gelirse özellik ortaya çıkar.",2,
  "Kaan'ı seçip çekinik genlerin melez ebeveynlerde gizli taşınmasını açıklamayan cevap 1 puan."),
 ("Ece'nin görüşünü değerlendiriniz.","Yanlıştır. Anne ve babanın fenotipi aynı olsa da genotipleri melez olabilir; çocuk onlardan çekinik genleri alırsa onlardan farklı bir özellik gösterebilir.",2,
  "\"Yanlış\" deyip genotip-fenotip farkıyla açıklamayan cevap 1 puan."),
 ("Nil'in görüşündeki yanlışı bir bezelye örneğiyle açıklayınız.","Saf döl, aynı iki geni taşıyan bireydir; bu genler çekinik de olabilir. Örneğin yeşil tohumlu bezelye (ss) iki çekinik gen taşıyan bir saf döldür.",3,
  "Saf dölün çekinik genler de taşıyabileceğini söyleyip doğru bir örnek vermeyen cevap 2 puan; yalnız \"yanlış\" diyen cevap 1 puan.")],"P57")
# O8
GEM["P58"]=("""Two panels side by side, each showing one garden pea plant growing in an identical pot, side view, clean textbook illustration, same scale. Panel 1: a tall pea plant (about twice as tall as the other) with purple flowers spaced along the stem at the leaf joints and green, smooth, plump pods. Panel 2: a short pea plant with white flowers clustered only at the top of the stem and yellow pods that are constricted between the seeds. No text, no numbers.""",["K","L"])
o("karsilastirma","zor",
"Bir okulun bahçesinde yetiştirilen iki bezelye bitkisi fotoğraflanmıştır. Bezelyede uzun gövde kısaya, mor çiçek beyaza, yanda dizilen çiçek uçtaki çiçeğe, yeşil bakla sarıya, düz bakla boğumluya baskındır.",
[("L bitkisinin fotoğrafta görülen beş karakter bakımından genotipini gerekçesiyle açıklayınız.","L kısa gövdeli, beyaz ve uçta çiçekli, sarı ve boğumlu baklalıdır. Bunların hepsi çekinik özellik olduğu için L beş karakter bakımından da iki çekinik gen taşır ve hepsi için saf döldür.",3,
  "L'nin çekinik özellikler gösterdiğini söyleyip saf döl olduğu sonucunu beş karakterin yalnız bir bölümü için kuran cevap 2 puan; yalnız fenotipleri yazan cevap 1 puan."),
 ("K bitkisinin genotipi hakkında aynı kesinlikte bilgi verilip verilemeyeceğini nedeniyle açıklayınız.","Hayır; K'nin bütün özellikleri baskındır ve baskın özellik saf döllerde de melez döllerde de görülür. K her karakter için iki baskın ya da bir baskın bir çekinik gen taşıyor olabilir.",2,
  "\"Hayır\" deyip baskın özelliğin iki genotipte de görüldüğünü açıklamayan cevap 1 puan."),
 ("K'nin gövde boyu bakımından saf döl olup olmadığını öğrenmek için yapılabilecek bir çalışmayı yazınız.","K kendi çiçek tozuyla tozlaştırılıp elde edilen tohumlar ekilir; yavrular arasında kısa gövdeli bitki çıkarsa K melez, hepsi uzun gövdeliyse saf döldür.",2,
  "Kendi tozuyla tozlaştırmayı önerip sonuçların nasıl yorumlanacağını yazmayan cevap 1 puan.")],"P58")
# O9
def _p59(ax):
    for j,(et,g1,g2) in enumerate((("Anne bezelye","D","d"),("Baba bezelye","D","d"))):
        x=j*4.4
        _krom_gen(ax,x,1.3,h=1.6,w=.3,genler=[(.6,g1)],fc="#f8bbd0" if j==0 else "#90caf9",ec="#ad1457" if j==0 else "#1565c0",yan="sol")
        _krom_gen(ax,x+.7,1.3,h=1.6,w=.3,genler=[(.6,g2)],fc="#f8bbd0" if j==0 else "#90caf9",ec="#ad1457" if j==0 else "#1565c0")
        ax.text(x+.35,2.45,et,ha="center",fontsize=9.5,weight="bold")
    _ok(ax,(.5,.3),(1.7,-.6)); _ok(ax,(4.6,.3),(3.4,-.6))
    _krom_gen(ax,2.2,-1.5,h=1.6,w=.3,genler=[(.6,"d")],fc="#f8bbd0",ec="#ad1457",yan="sol"); _krom_gen(ax,2.9,-1.5,h=1.6,w=.3,genler=[(.6,"d")],fc="#90caf9",ec="#1565c0")
    ax.text(2.55,-2.6,"Yavru bezelye",ha="center",fontsize=9.5,weight="bold")
    ax.set_xlim(-1.0,5.9); ax.set_ylim(-2.9,2.8); ax.set_aspect("equal"); ax.axis("off")
CIZ["P59"]=(_p59,(4.0,3.3))
o("neden_sonuc","zor",
"Bir biyoloji kitabında, tohum şekli bakımından genotipleri gösterilen iki ebeveyn bezelye ile bunlardan oluşan bir yavru bezelyenin karşılıklı kromozomları şematize edilmiştir. D düzgün, d buruşuk tohum genini gösterir.",
[("Ebeveynlerin ve yavrunun tohum şekli fenotiplerini yazınız.","Anne ve baba Dd genotiplidir; tohumları düzgündür. Yavru dd genotiplidir; tohumları buruşuktur.",2,
  "Ebeveynlerin ya da yavrunun fenotipini doğru yazıp diğerini yanlış yazan cevap 1 puan."),
 ("Ebeveynlerde görülmeyen buruşuk tohum özelliğinin yavruda ortaya çıkmasının nedenini açıklayınız.","Ebeveynlerin ikisi de çekinik d genini melez hâlde taşır, ancak baskın D geni bu genin etkisini örter. Yavru, anneden bir d, babadan bir d geni almış; iki çekinik gen bir araya gelince buruşuk tohum özelliği ortaya çıkmıştır.",3,
  "Yavrunun her ebeveynden bir d aldığını yazıp ebeveynlerde bu genin baskın gen nedeniyle görünmediğini açıklamayan cevap 2 puan; yalnız \"çekinik gen\" diyen cevap 1 puan."),
 ("Yavrunun tohum şekli bakımından saf döl mü melez döl mü olduğunu gerekçesiyle yazınız.","Saf döldür; gen çiftindeki iki gen de d'dir, yani birbirinin aynısıdır.",2,
  "\"Saf döl\" deyip gerekçe yazmayan cevap 1 puan.")],"P59")
# O10 — deney tasarlatan
GEM["P60"]=("""One panel: materials on a laboratory bench, clean textbook illustration, seen from slightly above. Six identical small pots each with one young pea seedling of the same size; a desk grow lamp; a large cardboard box big enough to cover three pots; a watering can; a plastic ruler; a notebook and pencil. No people, no text, no numbers.""",[])
o("deney_tasarimi","zor",
"Tülin, \"Bezelyede fenotip yalnız genotipe değil, ışık gibi çevre koşullarına da bağlıdır.\" düşüncesini sınamak istiyor. Masadaki fideler, uzun gövde bakımından saf döl tek bir bitkiden alınmış tohumlardan yetiştirilmiştir.",
[("Fidelerin tek bir saf döl bitkinin tohumlarından yetiştirilmiş olmasının deney için önemini açıklayınız.","Bu fideler gövde boyu bakımından aynı genotipe (UU) sahiptir; böylece bitkiler arasında çıkacak bir fark genotipe değil çevre koşuluna bağlanabilir.",2,
  "Genotiplerin aynı olduğunu söyleyip bunun sonucun yorumlanmasındaki önemini açıklamayan cevap 1 puan."),
 ("Deneyin bağımsız, bağımlı ve iki kontrol değişkenini yazınız.","Bağımsız: ışık miktarı (lamba altında ya da kutu altında). Bağımlı: belirli sürede bitkilerin boyu ve yaprak rengi. Kontrol: fidelerin genotipi ve başlangıç boyu, verilen su, saksı ve toprak, sıcaklık, süre.",3,
  "Bağımsız ve bağımlı değişkeni doğru yazıp tek kontrol değişkeni veren cevap 2 puan; değişkenlerden yalnız birini doğru yazan cevap 1 puan."),
 ("Düşünceyi destekleyecek sonucu yazınız.","Aynı genotipteki fidelerden ışık alanlar sağlıklı ve uzun, kutu altında kalanlar soluk ve zayıf olmalıdır; yani aynı genotipe rağmen fenotipler farklı çıkmalıdır.",2,
  "Fenotiplerin farklı çıkacağını yazıp bunu aynı genotiple ilişkilendirmeyen cevap 1 puan.")],"P60")
# O11
o("varsayim","zor",
"Bir fen öğretmeni, \"Bezelyede çekinik gen diye bir şey olmasaydı, yani her gen etkisini her durumda gösterseydi...\" diyerek öğrencilerine bir düşünce deneyi yaptırmaktadır.",
[("Bu durumda sarı ve yeşil tohum geni taşıyan melez döl bir bezelyenin beklenen görünüşünü yazınız.","Melez döl bezelyede iki gen de etkisini göstereceği için tohumda iki rengin de etkisi görülürdü (ör. ara bir renk ya da iki rengin birlikte görülmesi); tohum yalnız sarı olmazdı.",3,
  "İki genin etkisinin birlikte görüleceğini söyleyip melez dölün görünüşünün saf döllerden farklı olacağını açıklamayan cevap 2 puan; yalnız \"farklı olurdu\" diyen cevap 1 puan."),
 ("Bu durumda bir bezelyenin genotipini fenotipine bakarak belirlemenin kolaylaşıp kolaylaşmayacağını açıklayınız.","Evet; her genotip farklı bir görünüş oluşturacağı için (iki sarı gen, iki yeşil gen, bir sarı bir yeşil gen) görünüşe bakarak genotip söylenebilirdi.",2,
  "\"Evet\" deyip her genotipin ayrı görünüş vereceğini açıklamayan cevap 1 puan."),
 ("Gerçekte bir özelliğin ebeveynlerde görülmeyip yavruda ortaya çıkabilmesini baskın-çekinik ilişkisiyle açıklayınız.","Çekinik gen baskın genle bir aradayken etkisini gösteremez; ebeveynler bu geni melez hâlde gizli taşıyabilir. Yavruya iki ebeveynden de çekinik gen geçerse özellik ortaya çıkar.",2,
  "Çekinik genin gizli taşınmasını açıklayıp yavruda bir araya gelmesine değinmeyen cevap 1 puan.")])
# O12
def _p62(ax):
    k=["Tohum rengi","Çiçek rengi","Gövde boyu"]; b=[132,150,118]; c=[48,30,62]; x=np.arange(3)
    ax.bar(x-.18,b,.34,color="#7e57c2",ec="#222",label="Baskın özellik gösteren"); ax.bar(x+.18,c,.34,color="#ffb74d",ec="#222",label="Çekinik özellik gösteren")
    for i in range(3): ax.text(x[i]-.18,b[i]+3,str(b[i]),ha="center",fontsize=9); ax.text(x[i]+.18,c[i]+3,str(c[i]),ha="center",fontsize=9)
    ax.set_xticks(x); ax.set_xticklabels(k,fontsize=9.5); ax.set_ylabel("Bitki sayısı",fontsize=9.5); ax.set_ylim(0,190)
    ax.legend(fontsize=9,frameon=False,loc="upper right",ncol=1); ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=9)
CIZ["P62"]=(_p62,(5.4,3.0))
o("veri_yorumlama","orta",
"Bir araştırmacı, bir tarladaki 180 bezelye bitkisini üç karakter bakımından incelemiş; her karakter için baskın ve çekinik özelliği gösteren bitki sayılarını grafiğe dökmüştür.",
[("Grafiğe göre üç karakterin her biri için kaç bitkinin kesinlikle saf döl olduğunu yazıp gerekçelendiriniz.","Tohum rengi: 48, çiçek rengi: 30, gövde boyu: 62 bitki. Çekinik özellik ancak iki çekinik gen bir aradayken görüldüğü için çekinik özellik gösteren bitkilerin hepsi saf döldür.",3,
  "Sayıları doğru okuyup gerekçe yazmayan ya da gerekçeyi doğru yazıp bir sayıyı yanlış okuyan cevap 2 puan; yalnız \"çekinik olanlar saf döldür\" diyen cevap 1 puan."),
 ("Baskın özellik gösteren 150 mor çiçekli bitkinin olası genotiplerini yazınız.","Bu bitkiler MM genotipli saf döl ya da Mm genotipli melez döl olabilir; grafik hangisi olduklarını ayırt etmeye yetmez.",2,
  "İki genotip olasılığından yalnız birini yazan cevap 1 puan."),
 ("Bir öğrenci grafiğe bakarak \"Bu tarlada baskın özellikler daha yaygın; demek ki baskın özellikler her yerde daha sık görülür.\" demiştir. Bu genellemeyi değerlendiriniz.","Genelleme yanlıştır; bir özelliğin sıklığı o topluluktaki bireylerin hangi genleri taşıdığına bağlıdır. Başka bir tarlada çekinik genler daha yaygınsa çekinik özellikler daha sık görülebilir; tek bir tarladan bütün topluluklar için sonuç çıkarılamaz.",2,
  "Genellemeyi yanlış bulup gerekçesini sıklığın gen dağılımına bağlı olmasıyla açıklamayan cevap 1 puan.")],"P62")
# O13
o("bilimin_dogasi","orta",
"Gregor Mendel, 1856-1863 yılları arasında manastır bahçesinde binlerce bezelye bitkisiyle çalışmış; her karakteri ayrı ayrı inceleyip gözlemlerini sayılarla kaydetmiştir. Mendel'in zamanında \"gen\" kelimesi henüz kullanılmıyordu; o, yavrulara aktarılan bu birimlere \"faktör\" adını vermişti.",
[("Mendel'in bezelyeyi seçmesinin kalıtım çalışmaları için iki avantajını yazınız.","Bezelye kısa sürede çok sayıda tohum verir; tohum rengi, çiçek rengi gibi karakterlerin hâlleri birbirinden kolay ayırt edilir. Ayrıca kendi kendine tozlaşabildiği için saf döller kolayca elde edilir ve tozlaşma denetlenebilir.",2,
  "Avantajlardan yalnız birini yazan cevap 1 puan."),
 ("Binlerce bitkiyle çalışıp sonuçları sayılarla kaydetmesinin bilimsel açıdan önemini açıklayınız.","Çok sayıda bitkiyle çalışmak tesadüflerin etkisini azaltır ve sonuçları güvenilir kılar; sayılarla kayıt tutmak sonuçların karşılaştırılmasını ve başkalarınca tekrarlanıp sınanmasını sağlar.",3,
  "Güvenilirlik ya da tekrarlanabilirlikten yalnız birine değinen cevap 2 puan; yalnız \"daha iyi olur\" diyen cevap 1 puan."),
 ("Mendel'in \"faktör\" dediği birimin bugünkü karşılığını yazıp bu durumun bilimsel bilgi hakkında ne gösterdiğini açıklayınız.","Bugünkü karşılığı gendir. Mendel genlerin yapısını bilmeden onların varlığını sonuçlardan çıkarmıştır; sonraki araştırmalar bu birimlerin DNA üzerindeki genler olduğunu göstermiştir. Bilimsel bilgi yeni bulgularla gelişir ve kavramlar zamanla yeniden adlandırılabilir.",2,
  "\"Gen\" yazıp bilimsel bilginin gelişen yapısına değinmeyen cevap 1 puan.")])
# O14
GEM["P64"]=("""Two rows, clean textbook illustration. Top row: a single garden pea plant in a pot with green, smooth pods. A thin arrow points down to the bottom row. Bottom row: six young pea plants in identical pots side by side, each with pods; four of them have green pods and two of them (the second and the fifth from the left) have yellow pods. No text, no numbers.""",["Ebeveyn bitki","Yavru bitkiler"])
o("hipotez_sinama","orta",
"Volkan, yeşil baklalı bir bezelye bitkisinin bakla rengi bakımından saf döl olduğunu düşünüyor. Bu düşüncesini sınamak için bitkiyi kendi çiçek tozuyla tozlaştırıp elde ettiği tohumları ekiyor. Bezelyede yeşil bakla sarıya baskındır.",
[("Fotoğraftaki sonucun Volkan'ın düşüncesini destekleyip desteklemediğini açıklayınız.","Desteklemez; yavru bitkilerden bazılarının baklaları sarıdır. Ebeveyn bitki saf döl olsaydı yavruların hepsi yeşil baklalı olurdu.",2,
  "\"Desteklemez\" deyip sarı baklalı yavrulara değinmeyen cevap 1 puan."),
 ("Ebeveyn bitkinin bakla rengi genotipini (Y: yeşil, y: sarı) yazıp gerekçelendiriniz.","Yy. Bitki yeşil baklalıdır, yani baskın Y genini taşır; yavrularda sarı bakla görüldüğü için çekinik y genini de taşımaktadır.",3,
  "Yy yazıp gerekçede yalnız Y ya da yalnız y geninin varlığını açıklayan cevap 2 puan; genotipi yanlış yazıp sarı baklalı yavruları fark eden cevap 1 puan."),
 ("Sarı baklalı yavruların bakla rengi genotipini yazınız ve neden saf döl olduklarını açıklayınız.","yy; sarı bakla çekinik özellik olduğu için iki çekinik gen bir aradadır, gen çiftindeki genler aynı olduğu için saf döldürler.",2,
  "yy yazıp saf döl olmalarını açıklamayan cevap 1 puan.")],"P64")
# O15
CIZ["P65"]=kartlar(["S S","s s","S s","D d","d d","D D"],ust=["1","2","3","4","5","6"],sut=3,fs=15,w=1.5,h=1.0,gen=(4.2,2.5))
o("kural_uygulama","kolay",
"Bir öğretmen, bezelyenin tohum rengi (S: sarı, s: yeşil) ve tohum şekli (D: düzgün, d: buruşuk) karakterlerine ait altı genotip kartı hazırlamıştır.",
[("Kartları saf döl ve melez döl olarak iki gruba ayırınız.","Saf döl: 1, 2, 5, 6. Melez döl: 3, 4.",2,
  "Altı karttan en çok biri yanlış grupta olan cevap 1 puan."),
 ("Her kartın gösterdiği fenotipi yazınız.","1: sarı tohum, 2: yeşil tohum, 3: sarı tohum, 4: düzgün tohum, 5: buruşuk tohum, 6: düzgün tohum.",3,
  "Altı fenotipten en çok biri hatalı olan cevap 2 puan; en çok üçü hatalı olan cevap 1 puan."),
 ("1 ve 3 numaralı kartların fenotipleri aynı olduğu hâlde genotiplerinin farklı olmasını açıklayınız.","İki kartta da baskın S geni vardır; baskın gen çekinik genle bir aradayken de etkisini gösterdiği için SS ve Ss genotiplerinin ikisi de sarı tohum verir.",2,
  "Baskın genin varlığına değinip melez dölde de etkisini gösterdiğini açıklamayan cevap 1 puan.")],"P65")
