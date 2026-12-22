KOD="F.8.2.1.3"; AD="DNA'nın kendini nasıl eşlediğini ifade eder."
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

# ---- bu kazanıma özgü çizimler (eski zincir koyu kahve, yeni zincir turuncu)
def _nuk_serbest(ax,x,y,b,s=1.0,yon=1):
    """Serbest nükleotid: şeker altta (yon=1) ya da üstte, baz dik."""
    ax.plot([x-.45*s,x],[y,y],c=YENI,lw=2.2*s+.6,zorder=2); _fosfat(ax,x-.45*s,y,.12*s); _seker(ax,x,y,.2*s,fc="#ffe0b2",ec=YENI)
    _baz(ax,x,y+yon*.2*s,y+yon*1.1*s,b,w=.38*s,fs=9)
def _catal(ax,ust,k,yeni_u=(),yeni_a=(),serbest=(),s=1.0,acik=1.5,et=None,ox=0.0,oy=0.0):
    """Eşlenme çatalını (ox,oy) kaydırmasıyla çizer; (xmin,xmax,ymin,ymax) döndürür."""
    sy=1.15*s; n=len(ust)
    def kon(i):
        d=acik*s if i>=k else 0
        return oy+sy+d,oy-sy-d
    for z,(dizi,sg) in enumerate(((ust,-1),([ES[b] for b in ust],1))):
        pts=[]
        for i,b in enumerate(dizi):
            x=ox+i*s; yu,ya=kon(i); yy=yu if z==0 else ya; pts.append((x,yy))
            _seker(ax,x,yy,.2*s,ec=ESKI); _baz(ax,x,yy+sg*.2*s,yy+sg*(sy-.04*s),b,fs=9)
        ax.plot([p[0] for p in pts],[p[1] for p in pts],c=ESKI,lw=2.6,zorder=1)
        for (x1,y1),(x2,y2) in zip(pts[:-1],pts[1:]): _fosfat(ax,(x1+x2)/2,(y1+y2)/2,.12*s)
    for z,(liste,sg) in enumerate(((yeni_u,1),(yeni_a,-1))):
        pts=[]
        for i in sorted(liste):
            x=ox+i*s; yu,ya=kon(i); yy=(yu-2*sy) if z==0 else (ya+2*sy)
            b=ES[ust[i]] if z==0 else ust[i]
            _seker(ax,x,yy,.2*s,fc="#ffe0b2",ec=YENI); _baz(ax,x,yy+sg*.2*s,yy+sg*(sy-.04*s),b,fs=9); pts.append((x,yy))
        if pts:
            ax.plot([p[0] for p in pts],[p[1] for p in pts],c=YENI,lw=2.6,zorder=1)
            for (x1,y1),(x2,y2) in zip(pts[:-1],pts[1:]):
                if x2-x1<=s*1.01: _fosfat(ax,(x1+x2)/2,(y1+y2)/2,.12*s,fc="#ffccbc",ec=YENI)
    for x,y,b in serbest: _nuk_serbest(ax,ox+x,oy+y,b,s=s*.9)
    for i,(t,z) in (et or {}).items():
        yu,ya=kon(i); ax.text(ox+i*s+.42*s,(yu-1.5*sy) if z=="u" else (ya+1.5*sy),t,fontsize=10,weight="bold",color="#c62828",va="center")
    yu,ya=kon(n-1); xm=max([ox+n*s]+[ox+x+.5 for x,_,_ in serbest])
    return (ox-.7*s,xm+.2,min([ya]+[oy+y-.3 for _,y,_ in serbest])-.5,max([yu]+[oy+y+1.3 for _,y,_ in serbest])+.5)
def catal(ust,k,yeni_u=(),yeni_a=(),serbest=(),s=1.0,acik=1.5,et=None):
    def f(ax):
        x0,x1,y0,y1=_catal(ax,ust,k,yeni_u,yeni_a,serbest,s,acik,et)
        ax.set_xlim(x0,x1); ax.set_ylim(y0,y1); ax.set_aspect("equal"); ax.axis("off")
    return f
def iki_dna(ust,hatali=None,et=("1. DNA","2. DNA"),gen=(5.6,2.4),s=.8,renk=True,ters=False):
    """Eşlenme sonucu iki DNA: 1.'de üst zincir eski (koyu), alt yeni (turuncu); 2.'de tersi. ters=True: yanlış dağılım (biri iki eski, biri iki yeni)."""
    def f(ax):
        n=len(ust); w=n*s+.8
        y1=("ESKI","YENI") if not ters else ("ESKI","ESKI"); y2=("YENI","ESKI") if not ters else ("YENI","YENI")
        for j,(uu,aa) in enumerate((y1,y2)):
            x0=j*(w+.6)
            c={"ESKI":(ESKI,"#ffcc80"),"YENI":(YENI,"#ffe0b2")}
            _lad(ax,x0+.5,0,ust,s=s,ur=c[uu][0],ufc=c[uu][1],ar=c[aa][0],afc=c[aa][1])
            ax.text(x0+.5+(n-1)*s/2,-1.55,et[j],ha="center",fontsize=10,weight="bold")
        ax.plot([.0,.4],[-2.05,-2.05],c=ESKI,lw=3); ax.text(.5,-2.05,"Eski zincir",va="center",fontsize=9)
        ax.plot([2.4,2.8],[-2.05,-2.05],c=YENI,lw=3); ax.text(2.9,-2.05,"Yeni zincir",va="center",fontsize=9)
        ax.set_xlim(-.2,2*w+.6); ax.set_ylim(-2.3,1.3); ax.set_aspect("equal"); ax.axis("off")
    return (f,gen)
def gosterge2(ax,x,y):
    ax.plot([x,x+.4],[y,y],c=ESKI,lw=3); ax.text(x+.5,y,"Eski zincir",va="center",fontsize=9)
    ax.plot([x+2.4,x+2.8],[y,y],c=YENI,lw=3); ax.text(x+2.9,y,"Yeni zincir",va="center",fontsize=9)


# ===================== TEST =====================
# 1
def _sahne(ax):
    P=[("K","acik"),("L","iki"),("M","cift"),("N","eslesme")]
    u="GATC"
    for k,(et,t) in enumerate(P):
        x=(k%2)*3.4; y0=-(k//2)*3.3; ax.add_patch(mp.FancyBboxPatch((x,y0),3.1,2.8,boxstyle="round,pad=.04",fc="white",ec="#90a4ae"))
        if t=="cift": _lad(ax,x+.55,y0+1.4,u,s=.6,fs=9)
        elif t=="acik": _lad(ax,x+.55,y0+1.4,u,s=.6,ay=.35,fs=9)
        elif t=="eslesme":
            _lad(ax,x+.4,y0+2.05,u,alt=[ES[u[0]],ES[u[1]]," "," "],s=.42,ar=YENI,afc="#ffe0b2",harf=False)
            _lad(ax,x+.4,y0+.75,[u[0],u[1]," "," "],alt=[ES[b] for b in u],s=.42,ur=YENI,ufc="#ffe0b2",harf=False)
        else:
            _lad(ax,x+.4,y0+2.05,"GA",s=.42,ar=YENI,afc="#ffe0b2",harf=False); _lad(ax,x+1.6,y0+2.05,"TC",s=.42,ar=YENI,afc="#ffe0b2",harf=False)
            _lad(ax,x+.4,y0+.75,"GA",s=.42,ur=YENI,ufc="#ffe0b2",harf=False); _lad(ax,x+1.6,y0+.75,"TC",s=.42,ur=YENI,ufc="#ffe0b2",harf=False)
        ax.text(x+1.55,y0-.3,et,ha="center",fontsize=11,weight="bold")
    gosterge2(ax,.3,-4.1)
    ax.set_xlim(-.1,6.6); ax.set_ylim(-4.4,2.9); ax.set_aspect("equal"); ax.axis("off")
CIZ["P01"]=(_sahne,(4.6,5.0))
q("surec_siralama","görselli","kolay",
"Bir animasyon filminden alınan dört kare, DNA'nın kendini eşlemesini gösteriyor; ancak kareler karışık sırada kaydedilmiş. Karelerde eski zincirler koyu, yeni zincirler turuncu renkle çizilmiş.\n\n**Kareler olayların oluş sırasına göre dizilirse hangi sıralama elde edilir?**",
["M – K – N – L","K – M – N – L","M – N – K – L","L – N – K – M"],
[None,"Zincirler ayrılmadan önce DNA çift zincirli hâldedir; ilk kare M olmalıdır.",
 "Yeni nükleotidlerin eşleşebilmesi için önce zincirlerin ayrılması gerekir; K, N'den önce gelir.",
 "Sıralama tersten kurulmuştur; iki yeni DNA eşlenmenin sonucudur, başlangıcı değildir."],
"Eşlenme çift zincirli DNA ile başlar (M). Önce iki zincir birbirinden ayrılır (K). Ayrılan her zincirin karşısına, eşleşme kuralına uygun serbest nükleotidler gelerek yeni zinciri oluşturmaya başlar (N). Sonunda her biri bir eski ve bir yeni zincirden oluşan iki DNA ortaya çıkar (L).","P01")
# 2
def _p02(ax):
    u="TACGGA"; _lad(ax,0,0,u,alt=["A","T"," ","C"," ","T"],ar=YENI,afc="#ffe0b2",ay=.0)
    for i,et in ((2,"K"),(4,"L")):
        yy=-1.15; _fosfat(ax,i-.45,yy,.12,fc="#ffccbc",ec=YENI); _seker(ax,i,yy,.2,fc="#ffe0b2",ec=YENI)
        ax.add_patch(mp.Rectangle((i-.19,yy+.2),.38,.91,fc="white",ec="#333",ls="--",lw=1.2,zorder=3)); ax.text(i,yy+.65,et,ha="center",va="center",fontsize=11,weight="bold",color="#c62828")
    ax.plot([-.45,5],[-1.15,-1.15],c=YENI,lw=2.8,zorder=1)
    gosterge2(ax,0,-2.0)
    ax.set_xlim(-.8,5.8); ax.set_ylim(-2.3,1.6); ax.set_aspect("equal"); ax.axis("off")
CIZ["P02"]=(_p02,(4.2,2.6))
q("kural_uygulama","görselli","kolay",
"Eşlenmekte olan bir DNA'nın bir bölümü modellenmiş. Eski zincirin karşısına yeni nükleotidler yerleşiyor; iki konum henüz boş ve K, L harfleriyle işaretli.\n\n**K ve L konumlarına yerleşecek nükleotidlerin bazları sırasıyla hangileridir?**",
["Guanin – Sitozin","Sitozin – Guanin","Guanin – Guanin","Adenin – Timin"],
[None,"K'nin karşısında C, L'nin karşısında G vardır; bazlar ters eşleştirilmiştir.",
 "L'nin karşısında G bulunduğu için L sitozin olmalıdır; guanin guaninle eşleşmez.",
 "K ve L'nin karşısında A ya da T yoktur; adenin ve timin bu konumlara gelemez."],
"Yeni zincir, eski zincir kalıp olarak kullanılıp eşleşme kuralına göre oluşturulur. Modelde K'nin karşısındaki eski zincir bazı C (sitozin) olduğu için K'ye guanin, L'nin karşısındaki baz G (guanin) olduğu için L'ye sitozin yerleşir. B seçeneği eşleşmeyi doğru kurmuş ama konumları karıştırmıştır.","P02")
# 3
CIZ["P03"]=iki_dna("GACT")
q("karsilastirma","görselli","orta",
"Bir ders kitabında, bir DNA molekülü eşlendikten sonra oluşan iki DNA gösterilmiş. Eski zincirler koyu, yeni zincirler turuncu renkle çizilmiş.\n\n**Kitaptaki şemaya göre eşlenme sonucunda oluşan DNA'lar için hangisi doğrudur?**",
["Her birinde bir eski, bir yeni zincir bulunur ve baz dizilişleri aynıdır.","Birinde iki eski, diğerinde iki yeni zincir bulunur.","İki DNA'nın baz dizilişleri birbirinden farklıdır.","Her iki DNA'nın da iki zinciri tamamen yeni üretilmiştir."],
[None,"Şemada iki DNA'da da biri koyu, biri turuncu zincir vardır; eski zincirler bir arada kalmaz.",
 "İki DNA'da da üst zincir GACT, alt zincir CTGA'dır; dizilişler aynıdır.",
 "Şemadaki koyu zincirler eşlenmeden önceki DNA'ya aittir; her yeni DNA bir eski zincir taşır."],
"Eşlenmede DNA'nın iki zinciri ayrılır ve her eski zincir yeni bir zincir için kalıp olur. Şemada bu nedenle iki DNA'nın her birinde bir koyu (eski) ve bir turuncu (yeni) zincir vardır. Yeni zincirler eşleşme kuralına göre kurulduğu için iki DNA'nın baz dizilişi birbirinin ve eşlenen ilk DNA'nın aynısıdır.","P03")
# 4
GEM["P04"]=("""One panel: a close-up of a long zipper on a jacket lying flat, top view, clean illustration. The zipper slider is in the middle and is being pulled upward by two fingers: below the slider the zipper is closed with the teeth interlocked; above the slider the two sides are separated into a wide V shape, each side showing its row of teeth. No text, no numbers.""",[])
q("model_benzetme","görselli","kolay",
"Fen öğretmeni Leyla Hanım, DNA'nın eşlenmesinin ilk aşamasını bir montun fermuarıyla anlatıyor ve fermuarın sürgüsünü yukarı doğru çekiyor.\n\n**Öğretmenin fermuarla gösterdiği olay, eşlenmenin hangi aşamasına karşılık gelir?**",
["DNA'nın iki zincirinin birbirinden ayrılmasına","Yeni nükleotidlerin eski zincirin karşısına yerleşmesine","Yeni oluşan iki DNA'nın hücrelere paylaştırılmasına","DNA'nın paketlenerek kromozom oluşturmasına"],
[None,"Fermuarda yeni bir parça eklenmemektedir; yalnız iki taraf birbirinden ayrılmaktadır.",
 "Fermuarın açılması hücre bölünmesini değil, zincirlerin ayrılmasını temsil eder.",
 "Fermuar açılıp ayrılmaktadır; paketlenme ise DNA'nın sarılıp kısalmasıdır."],
"Fermuarın iki tarafı DNA'nın iki zincirine, kenetlenmiş dişler karşılıklı bazlara benzer. Sürgü çekildikçe dişlerin ayrılması, eşlenmenin başında iki zincirin bazlar arasındaki bağlardan birbirinden ayrılmasına karşılık gelir. Yeni nükleotidlerin eklenmesi bu ayrılmadan sonra gerçekleşir.","P04")
# 5
q("neden_sonuc","bağlam","kolay",
"Bir hücre biyoloğu, bölünmeye hazırlanan hücrelerde çekirdekteki DNA'nın önce kendini eşlediğini, ardından hücrenin ikiye bölündüğünü gözlemliyor.\n\n**Hücre bölünmeden önce DNA'nın eşlenmesinin nedeni aşağıdakilerden hangisidir?**",
["Yeni oluşan hücrelerin her birinin eksiksiz ve aynı kalıtsal bilgiyi alabilmesi","Hücredeki DNA miktarının kalıcı olarak iki katına çıkması","DNA'daki genlerin sayısının artırılması","Yeni hücrelerin ana hücreden farklı özellikler kazanması"],
[None,"Eşlenme sonrası DNA iki katına çıkar ama bölünmeyle yeni hücrelere paylaştırılır; artış kalıcı değildir.",
 "Eşlenmede genler kopyalanır; yeni gen oluşmaz, gen sayısı artmaz.",
 "Eşlenmenin amacı aynı kalıtsal bilgiyi korumaktır; yeni hücreler ana hücreyle aynı DNA'yı taşır."],
"Hücre bölündüğünde oluşan iki yeni hücrenin her biri ana hücredeki kalıtsal bilginin tamamına ihtiyaç duyar. Bölünmeden önce DNA eşlenerek birbirinin aynısı iki DNA oluşur ve bunlardan biri her yeni hücreye geçer. Böylece yeni hücreler ana hücreyle aynı kalıtsal bilgiyi taşır; B seçeneği eşlenmeden sonra gerçekleşen paylaştırmayı gözden kaçırır.")
# 6
CIZ["P06"]=iki_dna("GACT",ters=True)
q("hata_bulma","görselli","orta",
"Sinan, eşlenme sonucunda oluşan iki DNA'yı defterine çiziyor; eski zincirleri koyu, yeni zincirleri turuncu boyuyor. Öğretmeni çizimin eşlenmenin işleyişine uymadığını söylüyor.\n\n**Sinan'ın çizimindeki hata hangisidir?**",
["Eski iki zincir aynı DNA'da kalmıştır.","İki DNA'nın baz dizilişleri farklı çizilmiştir.","Yeni zincirlerde adenin timinle eşleşmemiştir.","DNA'lar tek zincirli çizilmiştir."],
[None,"Çizimdeki iki DNA'nın dizilişi aynıdır (GACT / CTGA); hata zincirlerin dağılımındadır.",
 "Yeni zincirlerde de A–T ve G–C eşleşmeleri doğrudur.",
 "Çizimdeki iki DNA da çift zincirlidir."],
"Eşlenmede eski DNA'nın iki zinciri ayrılır ve her biri yeni bir zincire kalıp olur; bu yüzden oluşan iki DNA'nın her birinde bir eski, bir yeni zincir bulunur. Sinan'ın çiziminde ise 1. DNA iki koyu (eski), 2. DNA iki turuncu (yeni) zincirden oluşmuştur. Bu dağılım, eski zincirlerin birbirinden ayrılmadığı anlamına gelir ve eşlenmeye uymaz.","P06")
# 7
def _dna_miktar(ax):
    t=[0,2,4,6,8,10,12,14,16,18,20]; y=[1,1,1,1.3,1.6,1.9,2,2,2,1,1]
    ax.step(t,y,where="post",c="#1565c0",lw=2) if False else ax.plot(t,y,"-o",c="#1565c0",ms=4)
    ax.axvspan(4,12,color="#fff59d",alpha=.5); ax.axvspan(16,18,color="#c8e6c9",alpha=.6)
    ax.text(8,2.35,"P aralığı",ha="center",fontsize=9.5,weight="bold"); ax.text(17,2.35,"R aralığı",ha="center",fontsize=9.5,weight="bold")
    ax.set_xticks(t); ax.set_ylim(0,2.6); ax.set_yticks([0,1,2]); ax.set_xlabel("Zaman (saat)",fontsize=9.5); ax.set_ylabel("Çekirdekteki göreli\nDNA miktarı",fontsize=9.5)
    ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False)
CIZ["P07"]=(_dna_miktar,(5.6,3.0))
q("veri_yorumlama","grafikli","orta",
"Bir araştırmacı, bölünmeye hazırlanan bir hücrenin çekirdeğindeki DNA miktarını saat saat izleyip grafikte gösteriyor. Grafikte iki zaman aralığı P ve R harfleriyle işaretlenmiş.\n\n**Grafiğe göre P ve R aralıklarında gerçekleşen olaylar sırasıyla hangileridir?**",
["DNA'nın eşlenmesi – Hücrenin bölünmesi","Hücrenin bölünmesi – DNA'nın eşlenmesi","DNA'nın eşlenmesi – DNA'nın eşlenmesi","DNA'nın paketlenmesi – DNA'nın onarılması"],
[None,"P'de DNA miktarı artmaktadır; bölünmede ise hücre başına düşen DNA azalır. Olaylar ters sıralanmıştır.",
 "R'de DNA miktarı yarıya inmektedir; eşlenme DNA miktarını azaltmaz.",
 "Paketlenme ve onarım DNA miktarını iki katına çıkarmaz ya da yarıya indirmez."],
"P aralığında çekirdekteki DNA miktarı 1'den 2'ye yükselir; bu artış DNA'nın kendini eşlemesiyle açıklanır. R aralığında miktar 2'den 1'e iner; çünkü hücre bölünür ve eşlenmiş DNA'lar iki yeni hücreye paylaştırılır. Grafik, eşlenmenin bölünmeden önce gerçekleştiğini gösterir.","P07")
# 8
q("varsayim","bağlam","zor",
"Ders kitabını okuyan Arda, eşlenme sırasında hücrede serbest hâlde bulunan nükleotidlerin eski zincirlerin karşısına eşleşme kuralına uygun olarak yerleştiğini öğreniyor ve bu kural olmasaydı ne olacağını merak ediyor.\n\n**Serbest nükleotidler eski zincirin karşısına rastgele yerleşseydi aşağıdakilerden hangisi beklenirdi?**",
["Yeni DNA'ların baz dizilişi eski DNA'dan farklı olurdu.","Yeni DNA'lar tek zincirli olurdu.","Eşlenme sonunda tek bir DNA oluşurdu.","Eski zincirler eşlenmeden sonra yok olurdu."],
[None,"Nükleotidler yine eski zincirin karşısına yerleşirdi; DNA'lar çift zincirli olurdu.",
 "Zincirler yine ayrılıp her biri yeni zincire kalıp olurdu; yine iki DNA oluşurdu.",
 "Eşleşmenin rastgele olması eski zincirlerin korunmasını etkilemez."],
"Yeni zincirin dizilişi, eski zincir kalıp kullanılarak A–T ve G–C kuralına göre belirlenir; bu sayede yeni DNA'lar eski DNA'nın aynısı olur. Nükleotidler rastgele yerleşseydi yeni zincirlerin dizilişi kalıba uymaz, oluşan DNA'lar eski DNA'dan ve birbirinden farklı olurdu. Bu durumda yeni hücrelere aynı kalıtsal bilgi aktarılamazdı.",kurgu="KG5")
# 9
CIZ["P09"]=(catal("GATCCA",3,yeni_u=(4,5),yeni_a=(3,4,5),serbest=[(6.6,1.2,"G"),(6.6,-2.6,"A")],s=1.0),(5.4,3.6))
q("oncullu","öncüllü","zor",
"Bir biyoloji kitabında eşlenmekte olan bir DNA'nın açılan bölümü şematize edilmiş; eski zincirler koyu, yeni eklenen nükleotidler turuncu renkle çizilmiş.\n\nI. DNA'nın iki zinciri bir uçtan başlayarak birbirinden ayrılmaktadır.\nII. Ayrılan zincirlerden yalnız biri yeni zincir için kalıp olarak kullanılmaktadır.\nIII. Yeni eklenen nükleotidler, eski zincirdeki bazlarla eşleşme kuralına göre yerleşmektedir.\n\n**Şemaya göre yukarıdakilerden hangileri doğrudur?**",
ONC,["III de doğrudur; turuncu nükleotidlerin bazları karşılarındaki eski bazlarla A–T, G–C biçiminde eşleşmiştir.","Şemada iki eski zincirin karşısına da turuncu nükleotidler eklenmektedir; II yanlıştır.",None,"I de doğrudur; ayrıca II şemayla çelişir."],
"Şemanın sol tarafında zincirler hâlâ bağlıdır, sağ tarafa doğru ise birbirinden ayrılmışlardır (I). Ayrılan üst zincirin de alt zincirin de karşısına turuncu yeni nükleotidler eklenmektedir; iki eski zincir de kalıp olur, II yanlıştır. Turuncu nükleotidlerin bazları karşılarındaki eski bazlarla A–T ve G–C biçiminde eşleşmiştir (III).","P09",sira=True,dogru="I ve III")
# 10
q("olumsuz_kok","bağlam","kolay",
"Bir fen dergisinde DNA'nın kendini eşlemesiyle ilgili bir bilgi kutusu hazırlanıyor. Editör, kutudaki cümlelerden birinin yanlış olduğunu fark ediyor.\n\n**Aşağıdakilerden hangisi DNA'nın eşlenmesi için <u>söylenemez</u>?**",
["Eşlenme bittikten sonra eski zincirler parçalanarak yok edilir.","Eşlenme hücre bölünmesinden önce gerçekleşir.","Eşlenmede ayrılan her zincir yeni bir zincire kalıp olur.","Eşlenmede kullanılan nükleotidler hücrede hazır bulunur."],
[None,"Eşlenme, bölünmeden önce gerçekleşir; ifade doğrudur.",
 "Her eski zincir yeni zincire kalıp olur; ifade doğrudur.",
 "Yeni zincirler hücrede bulunan serbest nükleotidlerle kurulur; ifade doğrudur."],
"Eşlenmede eski zincirler yok edilmez; her biri yeni oluşan DNA'lardan birinin zinciri olarak korunur. Bu nedenle eşlenme sonunda oluşan her DNA bir eski, bir yeni zincir taşır. Diğer üç ifade eşlenmenin zamanını, kalıp ilkesini ve kullanılan malzemeyi doğru anlatır.")

# 11
CIZ["P11"]=dna("TGCAAG",ust_et="1. zincir",alt_et="2. zincir")
q("kural_uygulama","görselli","orta",
"Bir genetik laboratuvarında incelenen DNA'nın kısa bir bölümü modellenmiş. Bu DNA eşlenmeye başladığında 1. ve 2. zincir birbirinden ayrılacak.\n\n**Modele göre 2. zincirin karşısında oluşacak yeni zincirin baz dizilişi soldan sağa hangisidir?**",
["T G C A A G","A C G T T C","G A A C G T","T G C A A C"],
[None,"Bu dizi 2. zincirin kendisidir; yeni zincir 2. zincirin tamamlayıcısı olmalıdır.",
 "Bu dizi 1. zincirin tersten okunuşudur; yeni zincir kalıp zincirin her bazıyla karşılıklı eşleşerek kurulur.",
 "2. zincirin son bazı C'dir; karşısına C değil G gelmelidir."],
"Modelde 2. zincirin dizilişi soldan sağa A C G T T C'dir. Eşleşme kuralına göre bu bazların karşısına sırasıyla T G C A A G gelir. Bu dizi 1. zincirle aynıdır; yani 2. zincirin karşısında oluşan yeni zincir, ayrılan 1. zincirin bir benzeri olur. B seçeneği kalıp zincirin kendisini yazmıştır.","P11")
# 12
GEM["P70"]=("""One panel: a sculptor's workbench seen from slightly above, natural colours, realistic. On a wooden table there are exactly two separate sets, one on the left and one on the right, with a clear empty gap between them. Each set consists of one raised seashell-shaped relief tile and one hollow mould tile with the matching seashell-shaped cavity, lying next to each other. In the left set the raised tile is old, dark grey, worn and chipped, while the hollow mould is brand new, clean and bright white. In the right set the hollow mould is old, dark grey, worn and chipped, while the raised tile is brand new, clean and bright white. Same size tiles, all four fully visible. No people, no text, no letters, no numbers.""",[])
q("model_benzetme","görselli","kolay",
"Bir atölyede deniz kabuğu kabartması ile onun çukur kalıbı yıllardır birlikte saklanıyor. Ustabaşı Rıza Bey bu ikiliyi ayırıyor; eski kabartmadan yeni bir kalıp, eski kalıptan da yeni bir kabartma çıkarıyor. Atölyedeki işin bitmiş hâlini fotoğraflayıp DNA'nın eşlenmesine benzetiyor.\n\n**Rıza Bey'in fotoğrafındaki ikililer, eşlenmenin hangi sonucunu gösterir?**",
["Her DNA'da bir eski, bir yeni zincir bulunduğunu","Eski zincirlerin aynı DNA'da birlikte kaldığını","Yeni DNA'ların yalnız yeni zincirlerden oluştuğunu","Eski zincirlerin kullanıldıktan sonra yok olduğunu"],
[None,"İki eski parçanın yan yana kaldığını sanır; oysa eski kabartma bir ikilide, eski kalıp öteki ikilidedir.",
 "Yalnız parlak yeni parçalara bakar; her ikilide yıpranmış bir eski parça da vardır.",
 "Kalıp olan parçanın tükendiğini sanır; eski parçaların ikisi de işin sonunda yerindedir."],
"Eski ikili ayrılmış, her eski parça eksik eşinin oluşmasına kalıplık etmiştir. Bu yüzden fotoğraftaki iki ikilinin her birinde bir eski, bir yeni parça vardır. DNA eşlenirken de iki zincir ayrılır, her birinin karşısına yeni zincir kurulur ve oluşan iki DNA'nın her biri bir eski, bir yeni zincir taşır.","P70",kurgu="KG12",islev="Öğrenci eski ve yeni parçaların ikililere nasıl dağıldığı bilgisini yalnız görselden alır.")
# 13
GEM["P13"]=("""Three panels side by side, the same child's knee seen from the front in each, textbook-style illustration. Panel 1: a fresh scrape on the knee, a small reddish raw area with a few tiny red dots. Panel 2: the same area covered by a dark brown scab, with thin pink new skin forming around the edges of the scab. Panel 3: the knee completely healed, normal skin with only a very faint lighter patch. No text, no numbers.""",["K","L","M"])
q("neden_sonuc","görselli","orta",
"Bisikletten düşen Emre'nin dizindeki sıyrık birkaç haftada iyileşiyor. Annesi yaranın üç farklı dönemdeki görünümünü fotoğraflıyor.\n\n**Fotoğraflardaki hangi dönemde yara bölgesindeki deri hücrelerinde DNA eşlenmesinin en sık gerçekleşmesi beklenir?**",
["L; yarayı kapatan yeni deri hücreleri bölünmeyle oluşur ve her bölünmeden önce DNA eşlenir.","K; yara açıldığı anda hasar gören hücrelerin DNA'ları hemen iki katına çıkar.","M; deri tamamen yenilendiği için hücrelerin DNA eşlemesi bu dönemde en yüksek düzeydedir.","Üç dönemde de aynı sıklıkta; çünkü deri hücreleri her zaman aynı hızda bölünür."],
[None,"Yaranın açılması hücreleri hemen eşlenmeye geçirmez; onarım için yeni hücre üretimi sonraki dönemde hızlanır.",
 "M'de yara kapanmıştır; yeni hücre ihtiyacı azaldığı için bölünme ve eşlenme sıklığı da azalır.",
 "Yara onarılırken hücre bölünmesi hızlanır; bölünme sıklığı her dönemde aynı değildir."],
"L fotoğrafında kabuğun kenarında yeni pembe deri oluşmaktadır; bu, hücrelerin hızla bölünerek yarayı kapattığı dönemdir. Her hücre bölünmeden önce DNA'sını eşlediği için eşlenme en sık bu dönemde görülür. M'de yara tamamen kapanmış olduğundan bölünme yavaşlamıştır.","P13")
# 14
def _p14(ax):
    for j,(cift,et) in enumerate(((False,"1. çekirdek"),(True,"2. çekirdek"))):
        x=j*4.6; ax.add_patch(mp.Circle((x,0),1.6,fc="#ede7f6",ec="#4527a0",lw=1.6))
        _krom(ax,x-.6,.15,h=1.5,w=.28,fc="#7986cb",ec="#283593",cift=cift,bant=[(.75,"#ffca28")])
        _krom(ax,x+.6,.05,h=.95,w=.28,fc="#f48fb1",ec="#880e4f",cift=cift,bant=[(.3,"#26a69a")])
        ax.text(x,-1.95,et,ha="center",fontsize=10,weight="bold")
    _ok(ax,(1.85,0),(2.75,0),"eşlenme",dy=.3)
    ax.set_xlim(-1.8,6.4); ax.set_ylim(-2.3,1.8); ax.set_aspect("equal"); ax.axis("off")
CIZ["P14"]=(_p14,(5.0,2.6))
q("karsilastirma","görselli","kolay",
"Mikroskopla çalışan bir araştırmacı, aynı hücrenin çekirdeğini DNA eşlenmesinden önce ve sonra şematize ediyor. Şemada kromozomlar kalınlaştırılarak çizilmiş.\n\n**Araştırmacının şemasındaki 1. ve 2. çekirdek karşılaştırıldığında hangisi söylenebilir?**",
["2. çekirdekteki her kromozom, birbirinin aynısı DNA'lar taşıyan iki koldan oluşur.","2. çekirdekteki kromozom sayısı 1. çekirdektekinin iki katıdır.","2. çekirdekteki kromozomların iki kolu farklı kalıtsal bilgi taşır.","1. çekirdekteki kromozomlar eşlenme sırasında yok olmuştur."],
[None,"Şemada iki çekirdekte de iki kromozom vardır; kromozomlar ikiye katlanmamış, her biri iki kollu hâle gelmiştir.",
 "Kollardaki bantlar aynı yerdedir; iki kol eşlenme sonucu oluşan aynı DNA'ları taşır.",
 "1. çekirdekteki kromozomlar kaybolmamış, eşlenerek iki kollu hâle gelmiştir."],
"Şemada 1. çekirdekteki kromozomlar tek kollu, 2. çekirdektekiler ise ortadan birbirine tutunmuş iki kollu çizilmiştir. Eşlenmede her DNA'dan birbirinin aynısı iki DNA oluştuğu için kromozomun iki kolu aynı bant düzenini, yani aynı kalıtsal bilgiyi taşır. Kromozom sayısı ikide de ikidir; B seçeneği kol sayısını kromozom sayısıyla karıştırır.","P14")
# 15
def _p15(ax):
    _lad(ax,0,0,"TAGCA",alt="ATCGT",s=.7,ar=YENI,afc="#ffe0b2",numara=[("1","s",1,"a"),("2","s",4,"a")])
    _lad(ax,4.4,0,"TAGAA",alt="ATCGT",s=.7,ur=YENI,ufc="#ffe0b2",numara=[("3","s",1,"u"),("4","s",3,"u")])
    ax.text(1.4,-1.75,"1. DNA",ha="center",fontsize=10,weight="bold"); ax.text(5.8,-1.75,"2. DNA",ha="center",fontsize=10,weight="bold")
    gosterge2(ax,.6,-2.3)
    ax.set_xlim(-.6,7.6); ax.set_ylim(-2.6,1.75); ax.set_aspect("equal"); ax.axis("off")
CIZ["P15"]=(_p15,(5.4,2.9))
q("hata_bulma","görselli","orta",
"Melis, eşlenme sonucunda oluşan iki DNA'yı eski zincirleri koyu, yeni zincirleri turuncu olacak biçimde çiziyor ve yeni zincirlerdeki bazlardan dördünü numaralandırıyor.\n\n**Melis'in çiziminde eşleşme kuralına uymayan yeni nükleotid hangisidir?**",
["4 numaralı; guaninin karşısına adenin yerleştirilmiş.","1 numaralı; adeninin karşısına timin yerleştirilmiş.","2 numaralı; adeninin karşısına timin yerleştirilmiş.","3 numaralı; timinin karşısına adenin yerleştirilmiş."],
[None,"Adenin timinle eşleşir; 1 numaralı baz doğru yerleştirilmiştir.",
 "2 numaralı bazın karşısında A vardır; A–T eşleşmesi doğrudur.",
 "3 numaralı bazın karşısında T vardır; T–A eşleşmesi doğrudur."],
"Yeni zincirdeki her baz, karşısındaki eski zincir bazıyla A–T ya da G–C biçiminde eşleşmelidir. 2. DNA'da 4 numaralı bazın karşısındaki eski zincir bazı G'dir; buraya C gelmesi gerekirken A çizilmiştir. Diğer numaralı bazların hepsi karşılarındaki bazlarla doğru eşleşmiştir.","P15")
# 16
CIZ["P16"]=tab(["Doku","Bir günde bölünen\nhücre oranı (%)"],
 [["Bağırsak iç yüzeyi","30"],["Kemik iliği","25"],["Deri alt tabakası","12"],["Karaciğer","1"],["Olgun sinir dokusu","0"]],gen=(4.2,2.3),sut=[.55,.45])
q("veri_yorumlama","tablolu","kolay",
"Bir tıp öğrencisi, bir laboratuvar hayvanının beş dokusunda bir gün içinde bölünen hücrelerin oranını belirleyip tabloya geçiriyor.\n\n**Tablodaki ölçümlere göre DNA eşlenmesinin en sık görüldüğü iki doku hangileridir?**",
["Bağırsak iç yüzeyi ve kemik iliği","Karaciğer ve olgun sinir dokusu","Deri alt tabakası ve karaciğer","Kemik iliği ve olgun sinir dokusu"],
[None,"Bu iki doku bölünme oranı en düşük olan dokulardır; eşlenme en az bunlarda görülür.",
 "Karaciğerde bölünen hücre oranı yalnız %1'dir; en sık eşlenen dokular arasında değildir.",
 "Olgun sinir dokusunda hiç bölünme görülmemiştir; eşlenme beklenmez."],
"Hücre bölünmeden önce DNA'sını eşlediği için bölünen hücre oranı yüksek olan dokularda eşlenme de sık görülür. Tabloda en yüksek oranlar bağırsak iç yüzeyinde (%30) ve kemik iliğindedir (%25). Olgun sinir dokusunda bölünme görülmediğinden eşlenme de beklenmez.","P16")
# 17
q("varsayim","bağlam","orta",
"Fen öğretmeni Can Bey tahtaya \"Eşlenmenin başında DNA'nın iki zinciri, karşılıklı bazlar arasındaki bağlardan birbirinden ayrılır.\" yazıyor ve öğrencilerine bir \"ya olmasaydı\" sorusu yöneltiyor.\n\n**Bir hücrede DNA'nın iki zinciri birbirinden ayrılamasaydı hangisi beklenirdi?**",
["Serbest nükleotidler kalıp zincirlerdeki bazlarla eşleşemeyeceği için eşlenme gerçekleşmezdi.","Yeni zincirler eski DNA'nın dış yüzeyinde rastgele dizilişle oluşurdu.","Eşlenme gerçekleşir ama yeni DNA'lar tek zincirli olurdu.","Hücredeki DNA miktarı eşlenme olmadan iki katına çıkardı."],
[None,"Yeni zincirin dizilişi ancak açığa çıkan bazlar okunarak belirlenebilir; kapalı DNA'nın dışında yeni zincir kurulamaz.",
 "Zincirler ayrılmadan kalıp olarak kullanılamaz; tek zincirli yeni DNA da oluşmaz.",
 "DNA miktarı ancak eşlenmeyle artar; eşlenme olmazsa miktar değişmez."],
"Serbest nükleotidlerin doğru yere yerleşebilmesi için eski zincirlerdeki bazların açığa çıkması gerekir. Zincirler ayrılmazsa bazlar birbirine bağlı kalır, kalıp olarak kullanılamaz ve eşlenme başlayamaz. Bu durumda hücredeki DNA miktarı da artmaz.")
# 18
def _p18(ax):
    G=[("Deniz","Eşlenmede DNA'nın iki zinciri birbirinden ayrılır.","#e3f2fd","#1565c0"),
       ("Bora","Eşlenme sonunda oluşan DNA'ların biri tamamen eski, diğeri tamamen yeni zincirlerden oluşur.","#fce4ec","#ad1457"),
       ("Ceren","Yeni zincirdeki bazların dizilişini, karşısındaki eski zincir belirler.","#e8f5e9","#2e7d32")]
    for i,(ad,t,fc,ec) in enumerate(G):
        y=-i*1.35
        ax.add_patch(mp.Circle((.45,y),.38,fc=fc,ec=ec,lw=1.5)); ax.text(.45,y,ad[0],ha="center",va="center",fontsize=11,weight="bold",color=ec)
        ax.text(.45,y-.55,ad,ha="center",va="top",fontsize=9,weight="bold")
        ax.text(1.35,y,textwrap.fill(t,48),ha="left",va="center",fontsize=9.5,bbox=dict(boxstyle="round,pad=.45",fc=fc,ec=ec,lw=1.2))
        ax.plot([.88,1.2],[y,y],c=ec,lw=1.2)
    ax.set_xlim(0,8.4); ax.set_ylim(-3.4,.6); ax.axis("off")
CIZ["P18"]=(_p18,(5.6,2.9))
q("gorus_degerlendirme","görselli","zor",
"Fen dersinde öğretmen, DNA'nın eşlenmesi sırasında zincirlere ne olduğunu ve yeni zincirin nasıl kurulduğunu soruyor. Üç öğrenci bu konudaki görüşünü söylüyor.\n\n**Konuşma balonlarındaki görüşlerden hangileri doğrudur?**",
["Deniz ve Ceren'in","Yalnız Deniz'in","Bora ve Ceren'in","Deniz, Bora ve Ceren'in"],
[None,"Ceren'in görüşü de doğrudur; yeni zincirin dizilişi kalıp olan eski zincire göre belirlenir.",
 "Bora'nın görüşü yanlıştır; eski zincirler ayrılıp farklı DNA'lara geçer.",
 "Bora'nın görüşü eşlenmenin işleyişine uymaz; her yeni DNA bir eski, bir yeni zincir taşır."],
"Eşlenme iki zincirin ayrılmasıyla başlar (Deniz doğru). Ayrılan her eski zincir kalıp olur; karşısına gelecek nükleotidleri eşleşme kuralıyla belirler (Ceren doğru). Bu nedenle oluşan iki DNA'nın her biri bir eski, bir yeni zincirden oluşur; Bora'nın anlattığı gibi eski zincirler bir arada kalmaz.","P18")
# 19
CIZ["P19"]=kartlar(["Hücre bölünür;\nDNA'lar yeni\nhücrelere geçer.","Serbest nükleotidler\neski zincirlerin\nkarşısına yerleşir.","DNA'nın iki zinciri\nbirbirinden ayrılır.","Her biri bir eski,\nbir yeni zincirli\niki DNA oluşur."],
 ust=["1","2","3","4"],sut=2,w=2.7,h=1.35,fs=9.5,gen=(4.4,3.3))
q("surec_siralama","görselli","kolay",
"Fen öğretmeni Gül Hanım, bölünmeye hazırlanan bir hücrede gerçekleşen olayları numaralı kartlara yazıp karıştırıyor.\n\n**Gül Hanım'ın kartları olayların oluş sırasına göre dizildiğinde sıralama nasıl olur?**",
["3 – 2 – 4 – 1","2 – 3 – 4 – 1","3 – 2 – 1 – 4","1 – 3 – 2 – 4"],
[None,"Nükleotidlerin yerleşebilmesi için önce zincirlerin ayrılması gerekir; 3, 2'den önce gelir.",
 "Bölünme, eşlenme tamamlanıp iki DNA oluştuktan sonra gerçekleşir; 1 sonda olmalıdır.",
 "Hücre önce DNA'sını eşler, sonra bölünür; 1 numaralı kart başa konamaz."],
"Eşlenme DNA'nın iki zincirinin ayrılmasıyla başlar (3). Ardından serbest nükleotidler eski zincirlerin karşısına yerleşir (2) ve her biri bir eski, bir yeni zincirli iki DNA oluşur (4). Hücre ancak bundan sonra bölünür ve DNA'lar yeni hücrelere geçer (1).","P19")
# 20
CIZ["P20"]=tab(["No","İfade","D","Y"],
 [["1","Eşlenme, hücre bölünmesinden önce gerçekleşir.","X",""],
  ["2","Eşlenmede yalnız bir eski zincir kalıp olur.","X",""],
  ["3","Yeni zincirdeki her baz, karşısındaki eski zincir bazıyla eşleşir.","","X"],
  ["4","Eşlenme sonunda oluşan DNA'ların baz dizilişleri aynıdır.","X",""],
  ["5","Eşlenmede kullanılan nükleotidler hücrede serbest hâlde bulunur.","X",""]],gen=(6,2.5),sut=[.07,.77,.08,.08],fs=9)
q("dy_dizisi","görselli","orta",
"Tuğba, eşlenmeyle ilgili beş ifadeyi doğru (D) ya da yanlış (Y) olarak değerlendirip işaretlerini bir tabloya koyuyor.\n\n**Tuğba'nın tablosundaki işaretlerden hangileri hatalıdır?**",
["2 ve 3","Yalnız 2","2 ve 5","1, 2 ve 3"],
[None,"3. ifade doğrudur ama Y işaretlenmiştir; bu işaret de hatalıdır.",
 "Nükleotidler hücrede serbest hâlde bulunur; 5. ifadeyi D işaretlemek doğrudur.",
 "Eşlenme bölünmeden önce gerçekleşir; 1. ifade doğru işaretlenmiştir."],
"2. ifade yanlıştır, çünkü eşlenmede iki eski zincir de kalıp olur; Tuğba bunu D işaretlemiştir. 3. ifade doğrudur, çünkü yeni zincirdeki bazlar eski zincirdeki bazlarla A–T, G–C kuralına göre eşleşir; Tuğba bunu Y işaretlemiştir. Diğer üç ifade doğrudur ve Tuğba onları D olarak doğru işaretlemiştir.","P20")
# 21
CIZ["P21"]=agac(["Eşlenmede DNA'nın iki zinciri birbirinden ayrılır.",
 "Eşlenmede yalnız bir eski zincir kalıp olur.",
 "Eşlenme, hücre bölündükten sonra gerçekleşir.",
 "Yeni zincirler serbest nükleotidlerden oluşur.",
 "     ?     ",
 "Kalıp zincir eşlenmeden sonra parçalanır.",
 "Eşlenmede G ile C eşleşir."],fs=9,w=20,gen=(6.0,4.8))
T.append(dict(tip="tanilayici_agac",kalip="görselli",z="zor",g="P21",kurgu="KG9",
 k="Biyoloji kulübünün bülteninde basılan ağaçta mürekkep lekesi bir kutuyu kapatmış. Bültenin arkasında \"Hatasız ilerleyenler 4. çıkışa ulaşır.\" yazıyor.\n\n**Lekenin altındaki ifade hangisi olabilir?**",
 s=["Eşlenme sonunda oluşan iki DNA'nın baz dizilişi farklıdır.",
 "Eşlenme, hücre bölünmeden önce gerçekleşir.",
 "Eşlenmede adeninin karşısına timin gelir.",
 "Eşlenme sonunda bir DNA'dan iki DNA oluşur."],
 cel=[None,
 "Bu ifade doğrudur; hatasız ilerleyen kişi D okunu izleyip 3. çıkışa giderdi.",
 "Adenin timinle eşleşir; doğru olan bu ifade kişiyi 4. çıkışa değil 3. çıkışa götürür.",
 "Eşlenme sonunda iki DNA oluşur; ifade doğru olduğu için 4. çıkışın Y oku izlenmez."],
 coz="4. çıkışın yolu D, Y, Y'dir. DNA'nın zincirleri ayrılır (D) ve iki eski zincir de kalıp olduğu için ikinci ifade yanlıştır (Y). Kapalı kutuda da Y denmesi gerektiğine göre oradaki ifade yanlış olmalıdır. Oluşan iki DNA'nın baz dizilişi aynıdır; farklı olduğunu söyleyen ifade yanlıştır.",
 islev="Öğrenci boş kutunun yerini, öteki ifadeleri ve çıkışları yalnız görselden alır."))
# 22
q("oncullu","öncüllü","orta",
"Bir fen dergisinde, DNA'nın eşlenmesiyle ilgili bir okuyucu sorusu yanıtlanıyor. Yanıtta şu üç bilgi yer alıyor:\n\nI. Eşlenme sonunda birbirinin aynısı iki DNA oluşur.\nII. Eşlenmede eski zincirler birbirine bağlı kalır, yeni zincirler ayrı bir DNA oluşturur.\nIII. Eşlenmede kullanılan nükleotidler hücrede serbest hâlde bulunur.\n\n**Dergideki yanıtta yer alan bilgilerden hangileri doğrudur?**",
ONC,["III de doğrudur; yeni zincirler hücrede serbest bulunan nükleotidlerle kurulur.","II yanlıştır; eski zincirler ayrılır ve her biri farklı bir DNA'ya geçer.",None,"I de doğrudur; ayrıca II eşlenmenin işleyişine uymaz."],
"Eşlenmede yeni zincirler eski zincirlere göre kurulduğu için oluşan iki DNA birbirinin aynısıdır (I). Eski zincirler birbirinden ayrılır ve her biri yeni bir zincirle eşleşerek farklı bir DNA'da yer alır; II yanlıştır. Yeni zincirler hücrede serbest hâlde bulunan nükleotidlerden oluşur (III).",sira=True,dogru="I ve III")
# 23
CIZ["P23"]=(catal("TCAGGTA",3,yeni_u=(3,4,5,6),yeni_a=(4,5,6),serbest=[(7.6,1.0,"C"),(7.6,-2.4,"G")],s=.9),(5.6,3.6))
q("olumsuz_kok","görselli","zor",
"Bir üniversitenin tanıtım gününde, eşlenmekte olan bir DNA bölümünü gösteren bir şema sergileniyor. Şemada eski zincirler koyu, yeni nükleotidler turuncu çizilmiş.\n\n**Sergilenen şemayla ilgili aşağıdakilerden hangisi <u>söylenemez</u>?**",
["Yeni nükleotidler, zincirlerin henüz ayrılmadığı bölümde de yerleşmeye başlamıştır.","Açılan iki eski zincirin her biri yeni zincir için kalıp olmaktadır.","Yeni nükleotidlerin bazları, karşılarındaki eski zincir bazlarına göre belirlenmiştir.","Ortamda henüz zincire katılmamış serbest nükleotidler bulunmaktadır."],
[None,"Şemada hem üst hem alt eski zincirin karşısına turuncu nükleotidler eklenmektedir; ifade doğrudur.",
 "Turuncu bazların hepsi karşılarındaki bazlarla A–T ya da G–C biçiminde eşleşmiştir; ifade doğrudur.",
 "Şemanın sağında zincire bağlanmamış iki turuncu nükleotid görülmektedir; ifade doğrudur."],
"Şemanın sol bölümünde zincirler hâlâ birbirine bağlıdır ve orada hiç turuncu nükleotid yoktur; yeni nükleotidler yalnız açılan bölümde yerleşmiştir. Bu nedenle A seçeneği şemaya uymaz. Açılan iki zincirin karşısında da kurallara uygun turuncu nükleotidler bulunur, sağda ise henüz zincire katılmamış serbest nükleotidler vardır.","P23")
# 24
GEM["P24"]=("""Two panels side by side, top view, clean illustration on a white table. Panel 1: a long double row of interlocking plastic toy building bricks (generic, no brand marks): a top row of eight bricks and a bottom row of eight bricks pressed together pair by pair; bricks come in four colours (red, blue, green, yellow) and the colour pairs across the rows are random-looking (for example red under green, blue under blue). Panel 2: the same two rows pulled apart with a gap between them, and a pile of loose bricks of the same four colours lying beside them. No text, no numbers.""",[])
q("model_benzetme","görselli","kolay",
"Teknoloji tasarım dersinde Ahmet, DNA'nın eşlenmesini oyuncak yapı tuğlalarıyla modelliyor. Dört renk tuğla dört bazı, üst ve alt sıra ise iki zinciri temsil ediyor.\n\n**Ahmet'in tuğla modelinin eşlenmeyi göstermedeki en önemli eksik yönü hangisidir?**",
["Her tuğla her renkteki tuğlaya takılabildiği için bazların yalnız belirli eşleriyle eşleştiği gösterilemez.","Sıralar birbirinden ayrılabildiği için zincirlerin ayrılması gösterilemez.","Yanda serbest tuğlalar bulunduğu için yeni nükleotidlerin kaynağı gösterilemez.","İki sıra kullanıldığı için DNA'nın çift zincirli olduğu gösterilemez."],
[None,"Sıraların ayrılabilmesi modelin güçlü yönüdür; zincirlerin ayrılmasını iyi gösterir.",
 "Yandaki serbest tuğlalar hücredeki serbest nükleotidleri temsil eder; bu modelin eksiği değildir.",
 "İki sıra, DNA'nın iki zincirini doğru biçimde temsil eder."],
"Modelde sıraların ayrılması zincirlerin ayrılmasını, yandaki tuğlalar serbest nükleotidleri iyi temsil eder. Ancak fotoğraftaki sıralarda kırmızı yeşile, mavi maviye takılmıştır; tuğlalar renkten bağımsız olarak birbirine takılabilir. Oysa DNA'da adenin yalnız timinle, guanin yalnız sitozinle eşleşir; model bu kuralı gösteremez.","P24")
# 25
q("karar_tercih","uzun şıklı","orta",
"Ortaokul öğrencisi Zeynep, eşlenmeyi anlatan bir maket hazırlayacak. İzleyenlerin \"Eşlenmeden sonra eski zincirler nerede?\" sorusunu maketine bakarak yanıtlayabilmesini istiyor.\n\n**Zeynep'in amacına en uygun maket planı hangisidir?**",
["Eski zincirleri kahverengi, yeni zincirleri turuncu iple yapmak ve her yeni DNA'da bir kahverengi, bir turuncu ip kullanmak",
 "Bütün zincirleri aynı renk iple yapmak, bazları ise dört farklı renkte boncukla göstermek",
 "Eski DNA'yı olduğu gibi bırakıp yanına tamamen turuncu iplerden ikinci bir DNA yapmak",
 "Bazları harflerle etiketlemek, zincirleri tek renk telle yapıp iki DNA'yı da sarmal biçimde bükmek"],
[None,"Zincirler aynı renkte olursa hangisinin eski, hangisinin yeni olduğu maketten anlaşılamaz.",
 "Bu plan eşlenmeyi yanlış gösterir; eski zincirler ayrılıp iki yeni DNA'ya dağılır.",
 "Sarmal biçim ve harfler DNA'nın yapısını gösterir ama eski ve yeni zincirleri ayırt ettirmez."],
"Zeynep'in amacı eski zincirlerin eşlenmeden sonra nereye gittiğini göstermektir; bunun için eski ve yeni zincirlerin farklı renkte olması gerekir. A planında her yeni DNA'da bir kahverengi (eski) ve bir turuncu (yeni) zincir bulunur; bu, eşlenmenin sonucunu doğru yansıtır. C planı renkleri ayırır ama eski zincirleri bir arada tuttuğu için yanlış bir sonuç gösterir.")
# 26
def _p26(ax):
    g=["Şekerli su","Şekerli su +\neşlenmeyi\ndurduran madde","Şekersiz su"]; b=[100,100,100]; s=[820,100,130]; x=np.arange(3)
    ax.bar(x-.18,b,.34,color="#b0bec5",ec="#222",label="Başlangıç"); ax.bar(x+.18,s,.34,color="#5c6bc0",ec="#222",label="24 saat sonra")
    for i in range(3): ax.text(x[i]-.18,b[i]+15,str(b[i]),ha="center",fontsize=9); ax.text(x[i]+.18,s[i]+15,str(s[i]),ha="center",fontsize=9)
    ax.set_xticks(x); ax.set_xticklabels(g,fontsize=9); ax.set_ylabel("Maya hücresi sayısı\n(göreli)",fontsize=9.5); ax.set_ylim(0,950)
    ax.legend(fontsize=9,frameon=False,loc="upper right"); ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=9)
CIZ["P26"]=(_p26,(5.4,3.2))
q("deney_yorumlama","grafikli","zor",
"Bir gıda mühendisi, eşit sayıda maya hücresini üç farklı ortamda 24 saat bekletiyor. Ortamlardan birine, hücrelerde DNA eşlenmesini durduran bir madde ekliyor.\n\n**Mühendisin grafiğindeki sonuçlardan hangi yargıya ulaşılabilir?**",
["Maya hücrelerinin çoğalabilmesi için DNA'larının eşlenmesi gerekir.","Şeker, maya hücrelerinde DNA eşlenmesini durdurur.","Eşlenmeyi durduran madde, maya hücrelerini kısa sürede öldürür.","Maya hücreleri şekersiz ortamda hiç çoğalmaz."],
[None,"Şekerli suda hücre sayısı en çok artmıştır; şeker eşlenmeyi durdurmaz.",
 "Maddenin eklendiği ortamda hücre sayısı azalmamış, 100'de kalmıştır; hücrelerin öldüğü söylenemez.",
 "Şekersiz suda hücre sayısı 100'den 130'a çıkmıştır; az da olsa çoğalma vardır."],
"Şekerli suda hücre sayısı 100'den 820'ye çıkarken aynı ortama eşlenmeyi durduran madde eklenince sayı hiç artmamıştır. İki ortam arasındaki tek fark eşlenmenin durdurulması olduğu için hücrelerin çoğalabilmesi için DNA eşlenmesinin gerektiği sonucuna varılır. Sayı 100'de sabit kaldığından maddenin hücreleri öldürdüğü söylenemez.","P26")
# 27
def _p27(ax):
    t=[0,1,2,3,4]; ax.plot(t,[1,2,4,8,16],"-o",c="#2e7d32",lw=2,ms=5,label="Timin eklenmiş ortam"); ax.plot(t,[1,1,1,1,1],"-s",c="#c62828",lw=2,ms=5,label="Timin eklenmemiş ortam")
    ax.set_xticks(t); ax.set_yticks([0,4,8,12,16]); ax.set_xlabel("Zaman (saat)",fontsize=9.5); ax.set_ylabel("Bakteri sayısı (göreli)",fontsize=9.5)
    ax.legend(fontsize=9,frameon=False,loc="upper left"); ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=9)
CIZ["P27"]=(_p27,(5.0,3.0))
q("hipotez_sinama","grafikli","zor",
"Bir mikrobiyolog, timin bazını kendisi üretemeyen bir bakteri türünü timin eklenmiş ve eklenmemiş iki besi ortamında üretiyor. Bu bakteriler ancak DNA'larını eşledikten sonra bölünerek çoğalabiliyor. Mikrobiyolog, \"Bu bakterilerin DNA'larını eşleyebilmesi için ortamdan timin alması gerekir.\" hipotezini sınıyor.\n\n**Mikrobiyoloğun grafiğindeki sonuçlar hipotez için ne gösterir?**",
["Hipotezi destekler; timin eklenmemiş ortamda bakteri sayısı hiç artmamıştır.","Hipotezi çürütür; iki ortamda da başlangıçtaki bakteri sayısı aynıdır.","Hipotezi destekler; timin eklenmiş ortamdaki bakteriler daha büyük olmuştur.","Hipotezi çürütür; timin eklenmemiş ortamdaki bakteri sayısı azalmamıştır."],
[None,"Başlangıç sayılarının eşit olması deneyin adil kurulduğunu gösterir; hipotezi çürütmez.",
 "Grafik bakteri sayısını gösterir; bakterilerin büyüklüğü hakkında bilgi vermez.",
 "Sayının azalmaması bakterilerin yaşadığını gösterebilir ama çoğalamadıklarını, yani eşlenemediklerini değiştirmez."],
"Timin eklenmiş ortamda bakteri sayısı her saat iki katına çıkarken timin eklenmemiş ortamda sayı 1'de sabit kalmıştır. Bakteriler ancak DNA'larını eşleyip bölünerek çoğalabildiği için timin yokluğunda eşlenmenin gerçekleşmediği anlaşılır. Bu sonuç, eşlenme için gerekli nükleotidlerin yapımında timine ihtiyaç olduğunu söyleyen hipotezi destekler.","P27")
# 28
def _p28(ax):
    _lad(ax,0,0,"GTACCA",harf=False)
    ax.text(2.5,2.05,"Üst zincir",ha="center",fontsize=9.5,weight="bold")
    gosterge(ax,-.3,-2.2)
    ax.set_xlim(-.8,6.0); ax.set_ylim(-2.5,2.4); ax.set_aspect("equal"); ax.axis("off")
q("kural_uygulama","bağlam","zor",
"Bir laboratuvarda 1000 nükleotidden oluşan bir DNA bölümü deney tüpünde bir kez eşlenecek. Teknisyen Melek, bu bölümde 200 adenin nükleotidi bulunduğunu biliyor ve tüpe her çeşit nükleotidden tam gerektiği kadar koymak istiyor.\n\n**Melek'in tüpe kaç guanin nükleotidi koyması gerekir?**",
["200","300","500","600"],
["Dört nükleotidin sayısını eşit sanır; adeninle eşit olan guanin değil timindir.",None,
 "Bir yeni zincirdeki toplam nükleotid sayısını bulur; bu sayının dört çeşide dağıldığını unutur.",
 "1000 − 400 = 600 bulur ama bunun guanin ile sitozinin toplamı olduğunu unutur."],
"Bölümde 200 adenin varsa karşılarında 200 timin vardır. Kalan 1000 − 400 = 600 nükleotidin yarısı guanin, yarısı sitozindir; yani bölümde 300 guanin bulunur. Bir kez eşlenince aynı bölümden iki tane olur. Eski zincirler korunduğundan ikinci bölümü tamamlamak için tüpte 300 serbest guanin nükleotidi gerekir.",sira=True,dogru="300",kurgu="KG6")
# 29
q("neden_sonuc","bağlam","zor",
"Bir genetik danışmanı, eşlenmede oluşan bir hatanın etkisini anlatmak için şu örneği veriyor: Bir deri hücresinde eşlenme sırasında yeni zincirlerden birine yanlış bir nükleotid yerleşmiş ve hücre bu hatayı onaramadan bölünmüştür.\n\n**Danışmanın örneğindeki bölünmenin sonucuyla ilgili hangisi doğrudur?**",
["Yeni hücrelerden birinin DNA'sı ana hücreninkinden farklı olur ve bu fark o hücreden oluşacak hücrelere geçebilir.","İki yeni hücrenin DNA'sı da ana hücreninkinden farklı olur.","Hata bölünme sırasında kendiliğinden düzelir; iki yeni hücrenin DNA'sı da aynı olur.","Hatalı DNA bölünmede hiçbir yeni hücreye geçmez."],
[None,"Hata yalnız bir yeni zincirdedir; diğer DNA hatasızdır ve öteki hücreye geçer.",
 "Hata onarılmadan bölünme gerçekleşmiştir; bölünme hatayı düzeltmez.",
 "Eşlenen iki DNA'nın her biri yeni hücrelerden birine geçer; hatalı DNA da bir hücreye aktarılır."],
"Eşlenmede iki ayrı DNA oluşur ve hata bunlardan yalnız birinin yeni zincirindedir. Bölünmede DNA'lardan biri bir hücreye, diğeri öteki hücreye geçtiği için yalnız bir yeni hücre farklı DNA taşır. Bu hücre de bölündüğünde hatalı DNA'yı eşleyerek kendi yavru hücrelerine aktarabilir.")
# 30
def _p30(ax):
    t=[0,2,4,5,8,9,12,14,15,18,19,24]; k=[1,1,2,2,2,1,1,2,2,2,1,1]
    tl=[0,6,8,10,12,14,16,20,21,24]; l=[1,1,1.33,1.67,2,2,2,2,1,1]
    ax.plot(t,k,"-o",c="#1565c0",lw=2,ms=4,label="K hücresi"); ax.plot(tl,l,"--s",c="#e65100",lw=2,ms=4,label="L hücresi")
    ax.set_xticks(range(0,25,2)); ax.set_ylim(0,2.6); ax.set_yticks([0,1,2]); ax.set_xlabel("Zaman (saat)",fontsize=9.5); ax.set_ylabel("Çekirdekteki göreli\nDNA miktarı",fontsize=9.5)
    ax.legend(fontsize=9,frameon=False,loc="upper center",ncol=2); ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=9)
def _p71(ax):
    D=[("K",4,0),("L",2,2),("M",1,3),("N",0,4)]
    for i,(a,x,y) in enumerate(D):
        ax.bar(i-.19,x,.36,color="#5d4037",ec="#222",label="İşaretli zincir taşıyan DNA" if i==0 else None); ax.bar(i+.19,y,.36,color="#ffb74d",ec="#222",label="İşaretli zincir taşımayan DNA" if i==0 else None)
        ax.text(i-.19,x+.08,str(x),ha="center",fontsize=9); ax.text(i+.19,y+.08,str(y),ha="center",fontsize=9)
    ax.set_xticks(range(4)); ax.set_xticklabels([f"{d[0]} tahmini" for d in D]); ax.set_yticks(range(5)); ax.set_ylim(0,5.6); ax.set_ylabel("DNA sayısı"); ax.legend(fontsize=8.5,ncol=2,loc="upper center"); ax.spines[["top","right"]].set_visible(False)
CIZ["P71"]=(_p71,(6,3.0))
q("model_yorumlama","grafikli","zor",
"Bir araştırmacı, iki zinciri de işaretlenmiş tek bir DNA'yı yalnız işaretsiz nükleotid bulunan bir tüpe koyuyor. DNA art arda iki kez eşleniyor ve dört DNA oluşuyor. Dört öğrenci, bu DNA'ların kaçında işaretli zincir bulunacağını önceden tahmin edip grafiğe geçirmiş.\n\n**Öğrencilerin tahminlerinden hangisi deneyin sonucuyla uyuşur?**",
["K","L","M","N"],
["İşaretin her eşlenmede bütün yeni zincirlere geçtiğini sanır; yeni zincirler işaretsiz nükleotidlerden kurulur.",None,
 "İki eski zincirin aynı DNA'da birlikte kaldığını sanır; zincirler ilk eşlenmede ayrılıp iki farklı DNA'ya geçer.",
 "Eski zincirlerin eşlenme sırasında yok olduğunu sanır; eski zincirler korunur ve kalıp olur."],
"İlk eşlenmede iki işaretli zincir ayrılır; oluşan iki DNA'nın her birinde bir işaretli, bir işaretsiz zincir bulunur. İkinci eşlenmede bu iki işaretli zincir yine korunur ve iki ayrı DNA'da yer alır. Öteki iki DNA yalnız işaretsiz zincirlerden oluşur. Dört DNA'nın ikisi işaretli zincir taşır; bu sonuç L tahminidir.","P71",sira=True,dogru="L",kurgu="KG7",islev="Öğrenci öğrencilerin tahmin ettiği DNA sayıları bilgisini yalnız görselden alır.")

# 31
q("hata_bulma","bağlam","kolay",
"Bilim şenliği için afiş hazırlayan Yiğit, eşlenmeyle ilgili dört cümle yazıyor. Öğretmeni cümlelerden birinin bilimsel olarak hatalı olduğunu söylüyor.\n\n**Yiğit'in afişindeki hatalı cümle hangisidir?**",
["Eşlenmede yeni DNA'ların iki zinciri de serbest nükleotidlerden yeniden oluşturulur.","Eşlenme, hücre bölünmeden önce gerçekleşir.","Eşlenmede yeni zincirlerin baz dizilişini eski zincirler belirler.","Eşlenme sonunda oluşan iki DNA birbirinin aynısıdır."],
[None,"Hücre DNA'sını bölünmeden önce eşler; cümle doğrudur.",
 "Yeni zincirler eski zincirler kalıp olarak kullanılarak kurulur; cümle doğrudur.",
 "Yeni zincirler eşleşme kuralına göre kurulduğu için iki DNA aynıdır; cümle doğrudur."],
"Eşlenmede her yeni DNA'nın yalnız bir zinciri serbest nükleotidlerden yeni kurulur; diğer zinciri eşlenen DNA'dan gelen eski zincirdir. Bu nedenle A cümlesi hatalıdır. Diğer cümleler eşlenmenin zamanını, kalıp ilkesini ve sonucunu doğru anlatır.")
# 32
def _p32(ax):
    def mini(x,y,eu,ea):
        c={"E":(ESKI,"#ffcc80"),"Y":(YENI,"#ffe0b2")}
        _lad(ax,x,y,"ATGC",s=.4,ur=c[eu][0],ufc=c[eu][1],ar=c[ea][0],afc=c[ea][1],harf=False)
    ax.add_patch(mp.Ellipse((1.2,0),2.6,2.1,fc="#e8f5e9",ec="#2e7d32",lw=1.5)); mini(.6,0,"E","E")
    ax.text(1.2,-1.35,"Ana hücre",ha="center",fontsize=9.5,weight="bold")
    _ok(ax,(2.6,0),(3.5,0),"eşlenme",dy=.3)
    ax.add_patch(mp.Ellipse((5.0,0),3.0,3.1,fc="#e8f5e9",ec="#2e7d32",lw=1.5)); mini(4.4,.68,"E","Y"); mini(4.4,-.68,"Y","E")
    _ok(ax,(6.5,0),(7.4,0),"bölünme",dy=.3)
    for yy,(a,b) in ((.85,("E","Y")),(-.85,("Y","E"))):
        ax.add_patch(mp.Ellipse((8.7,yy),2.3,1.55,fc="#e8f5e9",ec="#2e7d32",lw=1.5)); mini(8.1,yy,a,b)
    ax.text(10.05,.85,"1",fontsize=10,weight="bold"); ax.text(10.05,-.85,"2",fontsize=10,weight="bold")
    ax.text(8.7,-1.95,"Yeni hücreler",ha="center",fontsize=9.5,weight="bold")
    gosterge2(ax,2.6,-2.1)
    ax.set_xlim(-.2,10.5); ax.set_ylim(-2.4,1.75); ax.set_aspect("equal"); ax.axis("off")
CIZ["P32"]=(_p32,(6.0,2.6))
q("oncullu","öncüllü","zor",
"Bir hücre biyolojisi sunumunda, bölünen bir hücredeki DNA'nın yeni hücrelere aktarılışı şematize edilmiş. Şemada eski zincirler koyu, yeni zincirler turuncu çizilmiş ve yalnız bir DNA gösterilmiş.\n\nI. Eşlenme, hücre bölünmesinden önce gerçekleşmiştir.\nII. Yeni hücrelerin her biri eşlenen DNA'nın zincirlerinden birini taşır.\nIII. Yeni hücrelerin her birindeki DNA miktarı, ana hücrenin bölünmeden hemen önceki DNA miktarına eşittir.\n\n**Sunumdaki şemaya göre yukarıdakilerden hangileri doğrudur?**",
ONC,["II de doğrudur; 1 ve 2 numaralı hücrelerin DNA'larında birer koyu zincir vardır.",None,"III yanlıştır; bölünmeden hemen önce hücrede iki DNA vardır, her yeni hücreye biri geçer.","I de doğrudur; şemada eşlenme okun bölünmeden önce geldiği görülür."],
"Şemada önce eşlenme gerçekleşip hücrede iki DNA oluşmakta, ardından hücre bölünmektedir (I). Yeni hücrelerdeki DNA'ların her birinde bir koyu (eski) zincir bulunur (II). Bölünmeden hemen önce hücrede iki DNA vardır ve her yeni hücreye bunlardan yalnız biri geçer; bu nedenle III yanlıştır.","P32",sira=True,dogru="I ve II")
# 33
CIZ["P33"]=(catal("ACGTTG",2,yeni_u=(2,3,4,5),s=.9),(4.6,3.4))
q("varsayim","görselli","zor",
"Ece, eşlenmeyi anlatırken çatalın açılan bölümünde yalnız üst eski zincirin karşısına yeni nükleotidler yerleştiği bir şema çiziyor. Şemada eski zincirler koyu, yeni nükleotidler turuncu.\n\n**Eşlenme Ece'nin şemasındaki gibi yalnız bir zincir üzerinden gerçekleşseydi eşlenme tamamlandığında hangisi gözlenirdi?**",
["Bir çift zincirli DNA ile eşi olmayan tek bir eski zincir ortaya çıkardı.","Birbirinin aynısı iki çift zincirli DNA oluşurdu.","Her biri bir eski, bir yeni zincirli iki DNA oluşurdu.","Tamamen yeni zincirlerden oluşan iki DNA ortaya çıkardı."],
[None,"İki DNA oluşması için iki eski zincirin de kalıp olması gerekir; şemada alt zincir boşta kalmaktadır.",
 "Bu sonuç gerçek eşlenmeye aittir; şemadaki gibi tek zincir kullanılırsa ikinci DNA oluşmaz.",
 "Şemada yeni nükleotidler bir eski zincirin karşısına eklenmektedir; tamamen yeni DNA oluşmaz."],
"Ece'nin şemasında yalnız üst eski zincirin karşısına yeni nükleotidler eklenmektedir. Bu sürdürülürse üst zincir ve yeni zincir bir çift zincirli DNA oluşturur, alt eski zincir ise eşsiz kalır. Gerçek eşlenmede iki zincir de kalıp olduğu için birbirinin aynısı iki DNA oluşur.","P33")
# 34
GEM["P34"]=("""One panel: an office photocopy machine in a small stationery shop, clean illustration. The lid of the machine is raised and an original printed page with a simple picture of a tree and some grey lines (no readable text) lies face down on the glass, its corner visible. From the output tray on the side, an identical copy of the page with the same tree picture and grey lines is coming out. A shopkeeper's hand rests on the machine. No readable text, no numbers.""",[])
q("karsilastirma","görselli","orta",
"Kırtasiyeci Hasan Bey, bir belgenin fotokopisini çekiyor. Makineden çıkan kopya, camın üstünde duran asıl belgeyle aynı görünüyor ve asıl belge hiç değişmeden yerinde kalıyor.\n\n**Fotokopi çekme ile DNA'nın eşlenmesi karşılaştırıldığında hangisi eşlenmeye özgü bir farktır?**",
["Eşlenmede eski DNA'nın zincirleri ayrılır ve her yeni DNA eski zincirlerden birini taşır.","Eşlenmede de asıl DNA hiç değişmeden kalır, yanında tamamen yeni bir DNA oluşur.","Eşlenme sonucunda oluşan kopyalar asıl DNA'dan farklıdır.","Eşlenmede kopyalama için hiçbir malzeme kullanılmaz."],
[None,"Bu, fotokopiye benzeyen ama eşlenmede gerçekleşmeyen bir durumdur; eski DNA bir bütün olarak korunmaz.",
 "Eşlenmede de fotokopide olduğu gibi kopyalar asılla aynıdır; bu bir fark değildir.",
 "Eşlenmede hücredeki serbest nükleotidler kullanılır; malzemesiz kopyalama olmaz."],
"Fotokopide asıl belge bir bütün olarak korunur, kopya ise tamamen yeni kâğıt ve mürekkeple oluşur. Eşlenmede ise asıl DNA'nın iki zinciri birbirinden ayrılır; her eski zincir yeni bir zincirle eşleşerek ayrı bir DNA'da yer alır. İki süreçte de kopya asılla aynıdır; fark, asıl yapının korunma biçimindedir.","P34")
# 35
CIZ["P72"]=tab(["Tüp","DNA'nın bir zinciri","Tüpteki serbest nükleotidler"],[["K","A A T A T T","Adenin, timin"],["L","G C C G C G","Adenin, timin"],["M","A C G A T C","Adenin, guanin, sitozin"],["N","A A A A A A","Timin"]],gen=(6,2.2))
q("karar_tercih","tablolu","zor",
"Biyoteknoloji laboratuvarında çalışan Koray, dört tüpe çift zincirli kısa birer DNA bölümü koyuyor. Tüplere konan serbest nükleotid çeşitleri birbirinden farklı; eşlenme için gereken öteki bütün maddeler ise her tüpte yeterince var.\n\n**Koray hangi tüpteki DNA bölümünün eşlenmesini tamamlamasını beklemelidir?**",
["K","L","M","N"],
[None,"Adenin ve timinin her DNA'ya yeteceğini sanır; bu bölümdeki zincirler guanin ve sitozin gerektirir.",
 "Dört çeşitten üçünün bulunmasını yeterli sayar; adeninlerin karşısına gelecek timin tüpte yoktur.",
 "Yalnız tabloda yazılı zinciri düşünür; timinlerden oluşan öteki zincirin karşısına adenin gerekir."],
"Eşlenmede iki zincirin de karşısına yeni zincir kurulur. K'deki bölümün iki zincirinde yalnız adenin ve timin vardır; tüpte ikisi de bulunduğu için eşlenme tamamlanır. L'de guanin ve sitozin, M'de timin eksiktir. N'de yazılı zincir için timin yeter ama karşı zincir timinlerden oluşur ve tüpte adenin yoktur.","P72",kurgu="KG8",islev="Öğrenci tüplerdeki baz dizilişi ve nükleotid çeşidi bilgisini yalnız görselden alır.")
# 36
CIZ["P36"]=tab(["Grup","Yeni zincirlerin\nkurulma biçimi","Kuruluma başlanan\nnokta sayısı","Tamamlanma\nsüresi (dk)"],
 [["1","Önce üst, sonra alt zincir","1","24"],["2","İki zincir aynı anda","1","12"],["3","İki zincir aynı anda","3","5"]],gen=(6,1.9),sut=[.1,.4,.27,.23],fs=9)
q("deney_yorumlama","tablolu","zor",
"Bir fen kulübünde üç grup, 30 baz çiftlik aynı şekerleme DNA modelini eşleme yarışı yapıyor. Her grup aynı sayıda öğrenciden oluşuyor; gruplar yeni zincirleri farklı biçimlerde kurup süreyi ölçüyor.\n\n**Kulübün tablosundaki sonuçlardan hangisi çıkarılabilir?**",
["İki eski zincirin aynı anda ve birden çok noktadan kalıp olarak kullanılması eşlemeyi hızlandırmıştır.","Kuruluma başlanan nokta sayısının artması süreyi uzatmıştır.","Zincirlerin sırayla kullanılması eşlemeyi hızlandırmıştır.","Modelin tamamlanma süresini yalnız öğrencilerin dikkati belirlemiştir."],
[None,"3. grup 3 noktadan başlayıp en kısa sürede (5 dk) bitirmiştir; nokta sayısı süreyi kısaltmıştır.",
 "Zincirleri sırayla kuran 1. grup en uzun süreyi (24 dk) harcamıştır.",
 "Öğrencilerin dikkati ölçülmemiştir; gruplar arasındaki fark kurma biçimiyle açıklanır."],
"1. ve 2. gruplar tek noktadan başlamış; iki zinciri aynı anda kuran 2. grup süreyi yarıya indirmiştir. 2. ve 3. gruplar ise iki zinciri aynı anda kurmuş; üç noktadan başlayan 3. grup daha da hızlı bitirmiştir. Böylece iki zincirin aynı anda ve birden çok noktadan kalıp olarak kullanılmasının eşlemeyi hızlandırdığı sonucuna varılır.","P36")
# 37
q("kanit_secme","bağlam","orta",
"Doku kültürü uzmanı Hale, bir kaptaki hücrelerin birkaç saat içinde bölüneceğini düşünüyor. Meslektaşı bu düşünceye ikna olmak için mikroskopla ve ölçüm aletleriyle elde edilmiş bir kanıt istiyor.\n\n**Hale'nin düşüncesini en güçlü biçimde destekleyen kanıt hangisidir?**",
["Çekirdeklerdeki DNA miktarının iki katına çıkmış olması","Hücrelerin DNA'sında dört çeşit nükleotid bulunması","Hücrelerin hepsinin aynı kalıtsal bilgiyi taşıması","Kaptaki hücre sayısının son bir gündür değişmemesi"],
[None,"Her hücrede bulunan bir özelliği bölünme belirtisi sanır; bölünmeyen hücrelerin DNA'sında da dört çeşit nükleotid vardır.",
 "Aynı kalıtsal bilgiyi yeni bölünme belirtisi sanır; aynı canlının bölünmeyen hücreleri de aynı bilgiyi taşır.",
 "Sayının sabit kalmasını hazırlık belirtisi sanır; bölünmeyi hiç gerçekleştirmeyen hücrelerin sayısı da değişmez."],
"Hücre bölünmeden önce DNA'sını eşler; böylece çekirdekteki DNA miktarı iki katına çıkar. Hücrelerde bu artışın görülmesi bölünmeye hazırlandıklarını gösterir. Dört çeşit nükleotidin ya da aynı kalıtsal bilginin bulunması bölünmeyen hücreler için de geçerlidir; sayının sabit kalması ise bölünme olmadığını gösterir.",kurgu="KG18")
# 38
def _p38(ax):
    d=[("GTAC","CATG","E","Y"),("GTAC","CATG","Y","Y"),("GTAC","CTTG","E","Y"),("GTAC","GTAC","E","Y")]
    c={"E":(ESKI,"#ffcc80"),"Y":(YENI,"#ffe0b2")}
    for j,(u,a,eu,ea) in enumerate(d):
        x=(j%2)*4.0; y=-(j//2)*2.9
        _lad(ax,x,y,u,alt=a,s=.7,ur=c[eu][0],ufc=c[eu][1],ar=c[ea][0],afc=c[ea][1],fs=9)
        ax.text(x+1.05,y-1.35,f"{j+1}. çizim",ha="center",fontsize=10,weight="bold")
    gosterge2(ax,.6,-4.85)
    ax.set_xlim(-.6,7.0); ax.set_ylim(-5.15,1.1); ax.set_aspect("equal"); ax.axis("off")
CIZ["P38"]=(_p38,(4.4,3.5))
q("kural_uygulama","görselli","zor",
"Bir öğretmen, üst zincirinin baz dizilişi GTAC olan bir DNA'nın eşlenmesinden sonra oluşabilecek DNA'lar için öğrencilerinin yaptığı dört çizimi topluyor. Çizimlerde eski zincirler koyu, yeni zincirler turuncu.\n\n**Öğrencilerin çizimlerinden hangisi bu eşlenmenin doğru bir ürününü gösterir?**",
["1. çizim","2. çizim","3. çizim","4. çizim"],
[None,"2. çizimde iki zincir de turuncudur; eşlenmede her yeni DNA bir eski zincir taşır.",
 "3. çizimde yeni zincirin ikinci bazı T'dir; eski zincirdeki T'nin karşısına A gelmelidir.",
 "4. çizimde yeni zincir eski zincirin aynısı çizilmiştir; yeni zincir eski zincirin tamamlayıcısı olmalıdır."],
"Eşlenmeden sonra oluşan DNA, eski zincirlerden birini (koyu) ve onun karşısına eşleşme kuralıyla kurulmuş yeni bir zinciri (turuncu) taşır. 1. çizimde eski GTAC zincirinin karşısında turuncu CATG zinciri vardır; bu doğru bir üründür. 3. çizimde zincir renkleri doğru olsa da T'nin karşısına yine T çizildiği için eşleşme kuralı bozulmuştur.","P38")
# 39
def _p73(ax):
    def h(x,y,r):
        ax.add_patch(mp.Circle((x,y),r,fc="#e8f5e9",ec="#2e7d32",lw=1.6)); ax.add_patch(mp.Circle((x,y),r*.38,fc="#b39ddb",ec="#4527a0",lw=1.1))
    h(0,0,.95)
    for i in range(8): h(4.2+(i%4)*1.0,.5-(i//4)*1.0,.48)
    _ok(ax,(1.3,0),(3.3,0)); ax.text(0,-1.45,"Başlangıç",ha="center",fontsize=10,weight="bold"); ax.text(5.7,-1.45,"Gözlemin sonu",ha="center",fontsize=10,weight="bold")
    ax.set_xlim(-1.2,8); ax.set_ylim(-1.8,1.3); ax.set_aspect("equal"); ax.axis("off")
CIZ["P73"]=(_p73,(5.6,2.0))
q("cikarim","görselli","orta",
"Bir embriyolog, deniz kestanesinin döllenmiş yumurtasını mikroskopta izliyor. Hücrelerin hepsi aynı anda bölünüyor; her bölünmede oluşan yeni hücreler bir sonraki bölünmeden önce DNA'larını yeniden eşliyor. Embriyolog, gözlemin başını ve sonunu çiziyor.\n\n**Embriyoloğun çizdiği son duruma ulaşılana kadar art arda kaç kez DNA eşlenmesi gerçekleşmiştir?**",
["2","3","4","8"],
["Bir bölünmeyi eksik sayar; iki bölünme sonunda 4 hücre oluşur.",None,
 "Hücre sayısını ikiye bölüp 8 : 2 = 4 der; oysa hücre sayısı her bölünmede ikiye katlanır.",
 "Son durumdaki hücre sayısını eşlenme sayısı sanır; hücreler aynı anda bölündüğü için sayı her seferinde ikiye katlanır."],
"Çizime göre bir hücreden 8 hücre oluşmuştur. Hücreler aynı anda bölündüğü için sayı 1, 2, 4, 8 biçiminde artar; bu üç bölünme demektir. Her bölünmeden önce DNA bir kez eşlendiği için art arda 3 eşlenme gerçekleşmiştir. Böylece sekiz hücrenin hepsi aynı kalıtsal bilgiyi taşır.","P73",sira=True,dogru="3",kurgu="KG6",islev="Öğrenci gözlemin sonundaki hücre sayısı bilgisini yalnız görselden alır.")
# 40
q("gorus_degerlendirme","bağlam","orta",
"Selin ile Kaan, bölünmeye hazırlanan bir hücredeki DNA miktarının nasıl değiştiğini tartışıyor.\nSelin: \"Eşlenme tamamlandığında hücredeki DNA miktarı iki katına çıkar.\"\nKaan: \"Bölünmeden sonra her yeni hücredeki DNA miktarı, ana hücrenin eşlenmeden önceki miktarına eşit olur.\"\n\n**Selin ile Kaan'ın görüşleri için hangisi doğrudur?**",
["İkisinin görüşü de doğrudur.","Yalnız Selin'in görüşü doğrudur.","Yalnız Kaan'ın görüşü doğrudur.","İkisinin görüşü de yanlıştır."],
[None,"Kaan da haklıdır; eşlenmeyle iki katına çıkan DNA bölünmede iki hücreye eşit paylaştırılır.",
 "Selin de haklıdır; eşlenme sonunda her DNA'dan iki tane bulunur.",
 "Eşlenmede DNA miktarı artar, bölünmede yarıya iner; iki görüş de bu değişimi doğru anlatır."],
"Eşlenmede her DNA'dan birbirinin aynısı iki DNA oluştuğu için hücredeki DNA miktarı iki katına çıkar; Selin haklıdır. Bölünmede bu DNA'lar iki yeni hücreye eşit paylaştırılır ve her yeni hücre, ana hücrenin eşlenmeden önceki DNA miktarına sahip olur; Kaan da haklıdır.")
# 41
GEM["P41"]=("""Four panels in a row, each showing one plant sample on a small white laboratory dish, clean textbook illustration. Panel 1: the bottom of an onion bulb with many fresh, white, actively growing root tips. Panel 2: a single dry, brown, curled dead autumn leaf. Panel 3: a small piece of thick, rough, grey-brown old tree bark. Panel 4: a large, mature, dark green leaf. No text, no numbers.""",["K","L","M","N"])
q("karar_tercih","görselli","kolay",
"Mikroskopta DNA eşlenmesi yapan çok sayıda hücre görmek isteyen Damla, laboratuvardaki dört bitki örneğinden birini seçecek.\n\n**Damla'nın amacına en uygun örnek ve gerekçesi hangisidir?**",
["K; uzamakta olan kök uçlarında hücreler sık bölünür.","L; yaprak döküldüğü için hücreleri hızla yenilenir.","M; kalın kabuk çok sayıda hücreden oluşur.","N; olgun yaprak büyük olduğu için çok sayıda hücre içerir."],
[None,"Kurumuş yapraktaki hücreler canlılığını yitirmiştir; bölünme ve eşlenme beklenmez.",
 "Hücre sayısının çok olması hücrelerin bölündüğünü göstermez; kalın kabuk büyük ölçüde büyümesini tamamlamış hücrelerden oluşur.",
 "Olgun yaprak büyümesini tamamlamıştır; hücre sayısı çok olsa da bölünme sıklığı düşüktür."],
"Eşlenme bölünmeye hazırlanan hücrelerde gerçekleştiği için hücrelerin sık bölündüğü bir bölge seçilmelidir. Soğanın uzamakta olan beyaz kök uçlarında hücreler sürekli bölünerek kökü uzatır. Hücre sayısının fazla olması (M ve N) tek başına bölünmenin sık olduğunu göstermez.","P41")
# 42
CIZ["P74"]=tab(["Kap","Sıcaklık","Besin miktarı","Başlangıçtaki hücre"],[["1","37 °C","10 mL","1000"],["2","30 °C","10 mL","1000"],["3","30 °C","20 mL","1000"],["4","37 °C","10 mL","5000"]],gen=(6,2.2))
q("deney_tasarimi","tablolu","orta",
"Maya hücreleriyle çalışan Tolga, \"Sıcaklık, hücrelerin DNA'larını eşleme sıklığını etkiler.\" hipotezini sınamak istiyor. Hazırladığı dört kapta sekiz saat boyunca kaç eşlenme gerçekleştiğini ölçecek; ancak yalnız iki kabı karşılaştırmaya yetecek kadar ölçüm malzemesi var.\n\n**Tolga'nın hipotezini sınamak için hangi iki kabı karşılaştırması gerekir?**",
["1 ve 2","1 ve 3","2 ve 3","1 ve 4"],
[None,"Sıcaklığın farklı olmasını yeterli sayar; bu kaplarda besin miktarı da farklıdır, sonucun nedeni bilinemez.",
 "Tek farklı koşulu doğru arar ama sıcaklığı değil besin miktarını değiştirmiş olur.",
 "Sıcaklığı aynı tutmayı gerekli sanır; bu kaplarda değişen, başlangıçtaki hücre sayısıdır."],
"Hipotezde etkisi araştırılan koşul sıcaklıktır; iki kap yalnız sıcaklık bakımından farklı olmalıdır. 1. ve 2. kaplarda sıcaklık 37 °C ve 30 °C, besin miktarı ve başlangıçtaki hücre sayısı ise aynıdır. 1 ile 3'te iki koşul birden değişir; 2 ile 3'te ve 1 ile 4'te sıcaklık aynıdır.","P74",kurgu="KG11",islev="Öğrenci kaplardaki koşullar bilgisini yalnız görselden alır.")
# 43
GEM["P43"]=("""Two panels side by side, the same scene style: a clear glass jar filled with water with a brown onion bulb resting on its mouth so that only the bottom of the bulb touches the water, clean textbook illustration, side view. Panel 1: from the bottom of the bulb many long, white, healthy roots hang deep into the water, reaching almost to the bottom of the jar. Panel 2: the same kind of jar and onion of the same size, but only a few tiny white root bumps, a few millimetres long, at the bottom of the bulb. No text, no numbers, no labels.""",["1. kap","2. kap"])
q("hipotez_sinama","görselli","zor",
"Ayla Hanım'ın öğrencileri, aynı büyüklükteki iki soğanı köksüz hâldeyken kaplara yerleştiriyor: 1. kaba yalnız su, 2. kaba su ve DNA eşlenmesini durduran madde koyuyorlar. Beş gün sonra soğanları fotoğraflıyorlar. Öğrencilerden Mete ise \"Kök hücreleri DNA'sını eşlemeden de bölünerek kökü uzatabilir.\" görüşünü savunuyor.\n\n**Fotoğraftaki sonuç Mete'nin hipotezi için ne gösterir?**",
["Hipotezi desteklemez; eşlenmesi durdurulan 2. kaptaki soğanda kökler neredeyse hiç uzamamıştır.","Hipotezi destekler; iki kaptaki soğanların büyüklüğü aynıdır.","Hipotezi desteklemez; 1. kaptaki soğanın kökleri kısa kalmıştır.","Hipotezi destekler; 1. kaptaki soğanın kökleri çok uzamıştır."],
[None,"Soğanların büyüklüğü deneyin başında eşit seçilmiştir; hipotez hakkında bilgi vermez.",
 "Fotoğrafta uzun kökler 1. kaptadır; sonuç ters okunmuştur.",
 "1. kapta eşlenme durdurulmamıştır; buradaki uzama hipotezi desteklemez."],
"Fotoğrafta yalnız su konan 1. kaptaki soğanın kökleri uzunken eşlenmeyi durduran madde eklenen 2. kaptaki soğanda kökler neredeyse hiç oluşmamıştır. Kaplar arasındaki tek fark eşlenmenin durdurulması olduğu için kök uzaması için eşlenmenin gerektiği anlaşılır. Bu sonuç, eşlenme olmadan kökün uzayabileceğini söyleyen hipotezi desteklemez.","P43")
# 44
CIZ["P44"]=tab(["Satır","Özellik","Eşlenmeden\nönce","Eşlenmeden\nsonra"],
 [["1","DNA sayısı","1","2"],["2","Her DNA'daki zincir sayısı","2","2"],["3","Her DNA'daki eski zincir sayısı","2","2"],["4","DNA'ların baz dizilişi","—","Eşlenen DNA ile aynı"]],gen=(6,2.2),sut=[.1,.42,.2,.28],fs=9)
q("hata_bulma","tablolu","orta",
"Kerem, bir DNA'nın eşlenmeden önceki ve sonraki durumunu karşılaştıran bir tablo hazırlıyor. Öğretmeni tablonun bir satırında hata olduğunu söylüyor.\n\n**Kerem'in tablosunda hata hangi satırdadır?**",
["3. satırda","1. satırda","2. satırda","4. satırda"],
[None,"Bir DNA eşlenince iki DNA oluşur; 1. satır doğrudur.",
 "Eşlenmeden sonra da her DNA çift zincirlidir; 2. satır doğrudur.",
 "Yeni DNA'lar eşleşme kuralıyla kurulduğu için eşlenen DNA ile aynı dizilişe sahiptir; 4. satır doğrudur."],
"Eşlenmede eski DNA'nın iki zinciri ayrılır ve her biri farklı bir yeni DNA'ya geçer. Bu nedenle eşlenmeden sonra oluşan her DNA'da bir eski zincir bulunur; Kerem 3. satıra 2 yazarak hata yapmıştır. Diğer satırlar DNA sayısının ikiye çıktığını, DNA'ların çift zincirli kaldığını ve dizilişin korunduğunu doğru gösterir.","P44")
# 45
CIZ["P45"]=tab(["İfade","Ece","Barış","Nil","Kaan"],
 [["1. Eşlenmede iki eski zincir de kalıp olur.","D","D","Y","D"],
  ["2. Eşlenme, hücre bölündükten sonra gerçekleşir.","Y","D","Y","Y"],
  ["3. Eşlenmeyle oluşan DNA'ların baz dizilişleri aynıdır.","D","D","D","Y"],
  ["4. Eşlenme sonunda hücredeki gen çeşitleri artar.","Y","Y","D","Y"]],gen=(6.2,2.2),sut=[.6,.1,.1,.1,.1],fs=9)
q("dy_dizisi","tablolu","orta",
"Dört öğrenci, öğretmenlerinin hazırladığı dört ifadeyi doğru (D) ya da yanlış (Y) olarak değerlendiriyor. Öğretmen öğrencilerin işaretlerini bir tabloda topluyor.\n\n**Öğretmenin tablosuna göre bütün ifadeleri doğru değerlendiren öğrenci kimdir?**",
["Ece","Barış","Nil","Kaan"],
[None,"Barış 2. ifadeyi D işaretlemiştir; eşlenme bölünmeden önce gerçekleşir.",
 "Nil 1. ifadeyi Y, 4. ifadeyi D işaretlemiştir; ikisi de hatalıdır.",
 "Kaan 3. ifadeyi Y işaretlemiştir; yeni zincirler eşleşme kuralıyla kurulduğu için iki DNA'nın dizilişi aynıdır."],
"1. ve 3. ifadeler doğrudur: iki eski zincir de kalıp olur ve oluşan DNA'lar aynı dizilişe sahiptir. 2. ifade yanlıştır, çünkü eşlenme bölünmeden önce gerçekleşir; 4. ifade de yanlıştır, çünkü eşlenme var olan genleri kopyalar, yeni gen çeşidi oluşturmaz. Doğru dizi D–Y–D–Y'dir ve bu diziyi yalnız Ece işaretlemiştir.","P45")
# 46
CIZ["P75"]=tab(["Hücre","Alındığı yer","Ölçülen DNA miktarı (birim)"],[["K","İnsan derisi","12"],["L","İnsan karaciğeri","6"],["M","Soğan kök ucu","68"],["N","Soğan yaprağı","34"]],gen=(6,2.2))
q("veri_yorumlama","tablolu","zor",
"Bir araştırma merkezinde dört vücut hücresinin çekirdeğindeki DNA miktarı ölçülüyor. Eşlenmeden önce insanın vücut hücresinde 6 birim, soğanın vücut hücresinde ise 34 birim DNA bulunduğu biliniyor. Araştırmacı Sevda, bölünmeye hazırlanan hücreleri ayırmak istiyor.\n\n**Sevda'nın tablosuna göre hangi hücreler DNA'sını eşlemiştir?**",
["K ve M","M ve N","L ve N","Yalnız M"],
[None,"DNA miktarı büyük olan hücreleri seçer; soğan hücresinde eşlenmeden önce de 34 birim DNA vardır.",
 "Bilinen miktarla aynı değeri taşıyanları seçer; bu hücreler DNA'sını henüz eşlememiştir.",
 "En büyük değeri arar; insan derisindeki hücrede de miktar 6'dan 12'ye, yani iki katına çıkmıştır."],
"Eşlenmeyi tamamlayan hücrede DNA miktarı o canlı için bilinen miktarın iki katı olur. İnsanda 6'nın iki katı 12'dir; K bu değeri taşır. Soğanda 34'ün iki katı 68'dir; M bu değeri taşır. L ve N ise eşlenmeden önceki miktardadır. Farklı canlıların hücreleri doğrudan birbiriyle karşılaştırılmaz.","P75",kurgu="KG15",islev="Öğrenci hücrelerde ölçülen DNA miktarı bilgisini yalnız görselden alır.")
# 47
def _p47(ax):
    P=[("1",3,(3,4),(3,4)),("2",5,(),()),("3",1,(1,2,3,4),(1,2,3,4))]
    for j,(et,k,yu,ya) in enumerate(P):
        oy=-j*4.3
        _catal(ax,"ATGCA",k,yeni_u=yu,yeni_a=ya,s=.62,acik=1.5,ox=1.0,oy=oy)
        ax.text(-.2,oy,et,fontsize=12,weight="bold",ha="center",va="center",bbox=dict(boxstyle="circle,pad=.3",fc="#fff9c4",ec="#555"))
    gosterge2(ax,.2,-11.4)
    ax.set_xlim(-.7,5.0); ax.set_ylim(-11.8,2.2); ax.set_aspect("equal"); ax.axis("off")
q("karsilastirma","bağlam","orta",
"Bir kök hücre uzmanı, bir hücreyi DNA'sını eşlemeye başlamadan hemen önce inceliyor. Aynı hücreye eşlenme tamamlandıktan sonra, ama hücre henüz bölünmemişken yeniden bakıyor ve iki incelemenin notlarını karşılaştırıyor.\n\n**Uzmanın iki incelemesi arasında aşağıdakilerden hangisi değişmiştir?**",
["Çekirdekteki toplam nükleotid sayısı","Genlerdeki bazların diziliş sırası","İncelenen hücrenin sayısı","DNA'daki nükleotid çeşidi sayısı"],
[None,"Yeni DNA'nın farklı bir dizilişle kurulduğunu sanır; eşleşme kuralı dizilişin aynı kalmasını sağlar.",
 "Eşlenmeyi hücre bölünmesiyle karıştırır; hücre henüz bölünmediği için hâlâ tek hücredir.",
 "Miktarın artmasıyla yeni çeşitlerin geldiğini sanır; DNA'da yine aynı dört çeşit nükleotid vardır."],
"Eşlenmede her eski zincirin karşısına yeni nükleotidler yerleşir; çekirdekteki DNA ve toplam nükleotid sayısı iki katına çıkar. Yeni zincirler eşleşme kuralıyla kurulduğu için bazların dizilişi değişmez. Nükleotid çeşidi yine dörttür. Hücre bölünmediği için hücre sayısı da aynıdır.",kurgu="KG2")
# 48
GEM["P48"]=("""Two panels side by side, clean illustration on a classroom table. Panel 1: a small child's hand pressing flat into a smooth slab of soft grey clay inside a shallow tray, fingers spread. Panel 2: the same clay slab with a clear hollow hand-shaped imprint in it; next to the tray lies a white plaster hand shape that has just been removed from the imprint, matching it exactly. No text, no numbers.""",[])
q("model_benzetme","görselli","kolay",
"Anaokulu öğretmeni Pınar Hanım, öğrencileriyle kil ve alçı kullanarak el heykeli yapıyor: önce kile el izi çıkarılıyor, sonra iz alçıyla dolduruluyor. Etkinliği izleyen bir fen öğretmeni, bu işin DNA eşlenmesine benzetilebileceğini söylüyor.\n\n**Bu benzetmede kildeki el izi, eşlenmede neye karşılık gelir?**",
["Yeni zincirin baz dizilişini belirleyen eski zincire","Hücrede serbest hâlde bulunan nükleotidlere","Eşlenme sonunda oluşan iki yeni DNA'ya","Zincirlerin birbirinden ayrılması olayına"],
[None,"İzi dolduran alçı, yeni zinciri kuran malzemeye yani serbest nükleotidlere benzer.",
 "Ortaya çıkan alçı el, kalıba göre oluşan ürüne yani yeni zincire benzer.",
 "Kilin ize göre biçim vermesi bir olay değil, bir kalıptır; ayrılma bu etkinlikte gösterilmemektedir."],
"Alçı elin biçimini kildeki iz belirler; iz bir kalıp görevi görür. Eşlenmede de yeni zincirin baz dizilişini, karşısında bulunan eski zincir belirler; eski zincir kalıptır. İzi dolduran alçı ise yeni zinciri oluşturan serbest nükleotidlere karşılık gelir.","P48")
# 49
def _p49(ax):
    c={"E":(ESKI,"#ffcc80"),"Y":(YENI,"#ffe0b2")}
    def tam(x,y,eu,ea): _lad(ax,x,y,"GACT",s=.5,ur=c[eu][0],ufc=c[eu][1],ar=c[ea][0],afc=c[ea][1],harf=False)
    def karisik(x,y,ilk_u):
        o,p=("E","Y") if ilk_u=="E" else ("Y","E")
        _lad(ax,x,y,list("GA  "),alt=list("CT  "),s=.5,ur=c[o][0],ufc=c[o][1],ar=c[p][0],afc=c[p][1],harf=False)
        _lad(ax,x,y,list("  CT"),alt=list("  GA"),s=.5,ur=c[p][0],ufc=c[p][1],ar=c[o][0],afc=c[o][1],harf=False)
        for yy,cc in ((y+.575,c[o][0]),(y-.575,c[p][0])): ax.plot([x+.5*.5,x+.5*.5+.28],[yy,yy],c=cc,lw=1.7,zorder=2)
    for j in range(3):
        x=j*3.3
        if j==0: tam(x,1.5,"E","Y"); tam(x,-.6,"Y","E")
        elif j==1: tam(x,1.5,"E","E"); tam(x,-.6,"Y","Y")
        else: karisik(x,1.5,"E"); karisik(x,-.6,"Y")
        ax.text(x+.75,-1.65,f"{j+1}. çizim",ha="center",fontsize=10,weight="bold")
        if j<2: ax.plot([x+2.45,x+2.45],[-1.4,2.4],c="#bbb",lw=1,ls=":")
    gosterge2(ax,1.6,-2.3)
    ax.set_xlim(-.5,8.6); ax.set_ylim(-2.6,2.5); ax.set_aspect("equal"); ax.axis("off")
CIZ["P49"]=(_p49,(5.4,3.2))
q("karar_tercih","görselli","zor",
"Bilim fuarında eşlenmeyi anlatan bir afiş hazırlayan öğrenciler, \"eşlenmenin sonucu\" bölümü için üç farklı çizim yapmış. Çizimlerde eski zincir parçaları koyu, yeni zincir parçaları turuncu.\n\n**Afişte eşlenmenin sonucunu doğru anlatan çizim olarak hangisi kullanılmalıdır?**",
["1. çizim; her DNA'da bir zincir tamamen eski, diğeri tamamen yenidir.","2. çizim; eski zincirler bir arada korunmuş, yeni zincirler ayrı bir DNA oluşturmuştur.","3. çizim; her zincir eski ve yeni parçaların karışımından oluşmuştur.","Üçü de; DNA'ların baz dizilişi aynı olduğu için zincirlerin rengi önemli değildir."],
[None,"Eşlenmede eski zincirler birbirinden ayrılır; bir arada kalan iki eski zincir eşlenmeye uymaz.",
 "Eski zincirler parçalanıp yeni parçalarla karışmaz; her biri bütün hâlinde kalıp olur.",
 "Çizimlerin amacı eski ve yeni zincirlerin dağılımını göstermektir; renkler bu nedenle önemlidir."],
"Eşlenmede eski DNA'nın iki zinciri bütün hâlinde birbirinden ayrılır ve her biri yeni bir zincir için kalıp olur. Bu nedenle oluşan iki DNA'nın her birinde tamamen eski bir zincir ile tamamen yeni bir zincir bulunur; bunu yalnız 1. çizim gösterir. 3. çizim eski zincirlerin parçalanıp yeni parçalarla karıştığını varsaydığı için yanlıştır.","P49")
# 50
q("model_benzetme","bağlam","kolay",
"Bir oyuncakçıda satılan iki sıralı yap-boz şeridinde, üst sıradaki her parçanın girintisi alt sıradaki yalnız bir parça biçimine uyuyor. Oyunun amacı, şeridin iki sırası ayrıldıktan sonra her sıranın eksik eşlerini kutudaki parçalarla tamamlamak.\n\n**Bu oyun, DNA eşlenmesinin hangi özelliğini en iyi temsil eder?**",
["Eski zincirin karşısına yalnız uygun nükleotidlerin gelmesini","DNA'nın kromozom içinde paketlenmesini","Eşlenmenin yalnız üreme hücrelerinde gerçekleşmesini","Eşlenme sonunda eski zincirlerin yok olmasını"],
[None,"Oyunda paketlenme ya da sarılma yoktur; yalnız eşleşen parçalar tamamlanmaktadır.",
 "Eşlenme bölünen bütün hücrelerde gerçekleşir; oyun da hücre türüyle ilgili bir bilgi içermez.",
 "Oyunda ayrılan sıralar korunur ve tamamlanır; eski zincirler de eşlenmede korunur."],
"Oyunda her parça yalnız biçimine uyan tek bir parçayla birleşebilir; bu, DNA'da adeninin yalnız timinle, guaninin yalnız sitozinle eşleşmesine benzer. Ayrılan her sıranın eksiklerinin kutudaki parçalarla tamamlanması da eski zincirlerin karşısına serbest nükleotidlerin yerleşmesini temsil eder. Böylece her sıradan, başlangıçtaki şeridin aynısı iki şerit elde edilir.")

# ===================== OYSS =====================
# O1 — model tasarlatan
GEM["P51"]=("""One panel: craft materials on a classroom table, top view, clean illustration. Two long dark brown licorice sticks lying side by side; two long orange licorice sticks lying separately; four small bowls of gummy bears, one colour per bowl (red, blue, green, yellow); a box of wooden toothpicks; a few white marshmallows in a small bowl. No people, no text, no numbers.""",[])
o("model_tasarimi","orta",
"Bir fen kulübü, masadaki şekerleme malzemeleriyle DNA'nın kendini eşlemesini adım adım gösteren bir model hazırlayacak.",
[("Kahverengi ve turuncu meyan kökü çubuklarının modelde neyi temsil etmesi gerektiğini gerekçesiyle yazınız.","Kahverengi çubuklar eşlenecek DNA'nın eski zincirlerini, turuncu çubuklar eşlenmede oluşacak yeni zincirleri temsil etmelidir. Farklı renkler, eşlenme sonunda eski ve yeni zincirlerin nereye gittiğini ayırt etmeyi sağlar.",2,
  "Renkleri eski/yeni zincirle doğru eşleştirip renk farkının amacını açıklamayan cevap 1 puan."),
 ("Modelle eşlenmeyi göstermek için yapılacak işlemleri sırasıyla yazınız.","1) Kahverengi iki çubuk ve aralarındaki baz çiftleriyle (iki ayıcık takılı kürdanlar) DNA kurulur. 2) Kürdanlardaki ayıcık çiftleri ortadan ayrılarak iki eski zincir birbirinden uzaklaştırılır. 3) Her eski zincirdeki ayıcığın karşısına eşleşme kuralına uygun renkte yeni ayıcık takılır ve bu ayıcıklar turuncu çubukla birleştirilir.",3,
  "Zincirlerin ayrılması ve yeni bazların eklenmesi adımlarını doğru sırada yazıp eşleşme kuralını belirtmeyen cevap 2 puan; adımlardan yalnız birini yazan cevap 1 puan."),
 ("Model tamamlandığında oluşan DNA'ların renk düzenini yazınız.","İki DNA oluşmalı ve her birinde bir kahverengi (eski) ve bir turuncu (yeni) çubuk bulunmalıdır; iki DNA'daki ayıcık dizilişi birbirinin aynısı olmalıdır.",2,
  "Her DNA'da bir eski bir yeni zincir olduğunu yazıp dizilişlerin aynı olduğunu belirtmeyen cevap 1 puan.")],"P51")
# O2
def _p52(ax):
    s_=.9; x0,x1,y0,y1=_catal(ax,"GCATTG",2,yeni_u=(2,3),yeni_a=(2,),s=s_)
    sy=1.15*s_; yu=sy+1.5*s_
    for i,et in ((4,"1"),(5,"2")):
        ax.add_patch(mp.Rectangle((i*s_-.19*s_,yu-2*sy+.2*s_),.38*s_,sy-.24*s_,fc="white",ec="#333",ls="--",lw=1.2,zorder=3))
        ax.text(i*s_,yu-1.5*sy,et,ha="center",va="center",fontsize=11,weight="bold",color="#c62828",zorder=6)
    ax.set_xlim(x0,x1); ax.set_ylim(y0,y1); ax.set_aspect("equal"); ax.axis("off")
CIZ["P52"]=(_p52,(4.8,3.4))
o("kural_uygulama","orta",
"Bir ders kitabında eşlenmekte olan bir DNA bölümü çizilmiştir. Çatalın açılan kısmında yeni nükleotidlerin bir bölümü henüz yerleşmemiştir; üst eski zincirin karşısındaki iki boş konum 1 ve 2 ile gösterilmiştir.",
[("1 ve 2 numaralı konumlara gelecek nükleotidlerin bazlarını gerekçesiyle yazınız.","1: Adenin, çünkü karşısındaki eski zincir bazı timindir. 2: Sitozin, çünkü karşısındaki eski zincir bazı guanindir.",2,
  "İki bazdan yalnız birini doğru gerekçeyle yazan cevap 1 puan."),
 ("Alt eski zincirin karşısında eşlenme tamamlandığında oluşacak yeni zincirin baz dizilişini soldan sağa yazınız.","G C A T T G (üst eski zincirle aynı dizi)",2,
  "Altı bazdan en çok biri hatalı olan cevap 1 puan."),
 ("Eşlenme bittiğinde oluşan iki DNA'nın baz dizilişinin aynı olmasını nedeniyle açıklayınız.","İki eski zincir birbirinin tamamlayıcısıdır ve her biri eşleşme kuralına göre kendi tamamlayıcısını kurar. Böylece her yeni DNA'da üst zincir GCATTG, alt zincir CGTAAC olur; iki DNA eşlenen DNA'nın aynısıdır.",2,
  "Eşleşme kuralına değinip iki eski zincirin tamamlayıcı olduğuna bağlamayan cevap 1 puan.")],"P52")
# O3
def _p53(ax):
    t=[0,3,6,8,10,13,16,18,20,23,26,28,30]; y=[1,2,2,1,1,2,2,1,1,2,2,1,1]
    ax.plot(t,y,"-o",c="#1565c0",lw=2,ms=4)
    ax.set_xticks(range(0,31,2)); ax.set_ylim(0,2.6); ax.set_yticks([0,1,2]); ax.set_xlabel("Zaman (saat)",fontsize=9.5); ax.set_ylabel("Çekirdekteki göreli\nDNA miktarı",fontsize=9.5)
    ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=9)
CIZ["P53"]=(_p53,(5.8,2.8))
o("veri_yorumlama","orta",
"Bir araştırmacı, kültürde üretilen bir hücrenin ve bölündükçe yeni hücrelerinden birinin çekirdeğindeki DNA miktarını 30 saat boyunca izleyip grafiğe dökmüştür.",
[("Grafikte DNA eşlenmesinin gerçekleştiği zaman aralıklarını yazınız ve nasıl belirlediğinizi açıklayınız.","0–3, 10–13 ve 20–23. saatler; bu aralıklarda DNA miktarı 1'den 2'ye, yani iki katına çıkmıştır.",2,
  "Aralıkları doğru yazıp gerekçe göstermeyen ya da üç aralıktan yalnız ikisini yazan cevap 1 puan."),
 ("6–8, 16–18 ve 26–28. saatlerde DNA miktarının azalmasını açıklayınız.","Bu aralıklarda hücre bölünmüştür; eşlenmeyle oluşan iki DNA'dan biri her yeni hücreye geçtiği için ölçülen hücredeki DNA miktarı yarıya inmiştir.",2,
  "Azalmayı bölünmeye bağlayıp DNA'nın yeni hücrelere paylaştırılmasını açıklamayan cevap 1 puan."),
 ("Bu hücrelerin kaç saatte bir bölündüğünü yazınız; her bölünmeden önce eşlenme görülmesinin nedenini açıklayınız.","Yaklaşık 10 saatte bir. Bölünmeyle oluşacak her yeni hücrenin kalıtsal bilginin tamamını alabilmesi için DNA bölünmeden önce eşlenmelidir.",3,
  "Süreyi doğru bulup eşlenmenin gerekliliğini açıklamayan ya da yalnız açıklamayı doğru yapan cevap 2 puan; süreyi yanlış bulup eşlenmeyi yalnız \"bölünme için\" diye geçiştiren cevap 1 puan.")],"P53")
# O4 — deney tasarlatan
GEM["P54"]=("""One panel: laboratory materials neatly arranged on a white bench, clean textbook illustration, seen from slightly above. Four identical small brown onion bulbs without roots; four identical clear glass jars; a jug of water; a small dropper bottle with a plain unlabeled cap; a plastic ruler; a measuring cylinder; a marker pen. No people, no text, no labels, no numbers.""",[])
o("deney_tasarimi","zor",
"Gizem, laboratuvardaki damlalıklı şişede DNA eşlenmesini durduran bir madde bulunduğunu öğreniyor. \"Kök ucundaki hücreler DNA'larını eşleyemezse soğan kökü uzamaz.\" hipotezini masadaki malzemelerle sınamak istiyor.",
[("Deneyin bağımsız, bağımlı ve iki kontrol değişkenini yazınız.","Bağımsız: suya eşlenmeyi durduran maddenin eklenip eklenmemesi. Bağımlı: belirli bir sürede oluşan kök uzunluğu. Kontrol: soğanların büyüklüğü ve türü, su miktarı, sıcaklık, ışık, bekletme süresi.",3,
  "Bağımsız ve bağımlı değişkeni doğru yazıp tek kontrol değişkeni veren cevap 2 puan; değişkenlerden yalnız birini doğru yazan cevap 1 puan."),
 ("Deneyin adımlarını sırasıyla yazınız.","1) Dört kavanoza ölçü silindiriyle eşit miktarda su koymak. 2) İki kavanoza aynı sayıda damla madde eklemek, ikisini maddesiz bırakmak ve kalemle işaretlemek. 3) Soğanları köksüz tabanları suya değecek biçimde yerleştirip aynı ortamda bekletmek. 4) Örneğin beş gün sonra kökleri cetvelle ölçüp gruplara göre karşılaştırmak.",3,
  "Maddeli ve maddesiz grupları kurup ölçüm yapan ama eşit koşulları (su miktarı, süre, ortam) belirtmeyen cevap 2 puan; yalnız \"suya madde katıp bakarım\" düzeyinde kalan cevap 1 puan."),
 ("Hipotezi destekleyecek sonucu yazınız.","Maddeli kavanozlardaki soğanlarda kökler oluşmamalı ya da maddesiz kavanozlardakilere göre çok kısa kalmalıdır.",1,
  "Bu maddede kısmi puan yoktur.")],"P54")
# O5
def _p55(ax):
    _lad(ax,0,0,"CATGA",alt="GTACT",s=.7,ur=ESKI,ar=ESKI)
    _lad(ax,4.4,0,"CATCA",alt="GTACT",s=.7,ur=YENI,ufc="#ffe0b2",ar=YENI,afc="#ffe0b2")
    ax.text(1.4,-1.6,"1. DNA",ha="center",fontsize=10,weight="bold"); ax.text(5.8,-1.6,"2. DNA",ha="center",fontsize=10,weight="bold")
    gosterge2(ax,.6,-2.2)
    ax.set_xlim(-.6,7.6); ax.set_ylim(-2.5,1.3); ax.set_aspect("equal"); ax.axis("off")
CIZ["P55"]=(_p55,(5.4,2.6))
o("hata_bulma","orta",
"Burak, üst zinciri CATGA olan bir DNA'nın eşlenmesiyle oluşan iki DNA'yı çizmiştir. Eski zincirleri koyu, yeni zincirleri turuncu boyamıştır. Öğretmeni çizimde iki farklı türde hata bulunduğunu söylemiştir.",
[("Burak'ın çizimindeki zincir renkleriyle ilgili hatayı açıklayınız.","1. DNA'nın iki zinciri de koyu (eski), 2. DNA'nın iki zinciri de turuncu (yeni) çizilmiştir. Oysa eşlenmede eski zincirler ayrılır ve her DNA bir eski, bir yeni zincir taşır.",2,
  "Renk dağılımının yanlış olduğunu söyleyip doğru dağılımı açıklamayan cevap 1 puan."),
 ("Burak'ın çizimindeki eşleşme hatasını bulup düzeltiniz.","2. DNA'nın üst zincirindeki dördüncü baz C çizilmiştir; karşısındaki alt zincir bazı da C olduğu için buraya G gelmelidir. Doğru üst zincir CATGA'dır.",2,
  "Hatalı konumu bulup doğru bazı yazmayan cevap 1 puan."),
 ("İki DNA'yı doğru biçimde nasıl renklendirmesi gerektiğini yazınız.","1. DNA: üst zincir CATGA koyu (eski), alt zincir GTACT turuncu (yeni). 2. DNA: üst zincir CATGA turuncu (yeni), alt zincir GTACT koyu (eski).",2,
  "Her DNA'da bir eski, bir yeni zincir gösterip hangi eski zincirin hangi DNA'da kaldığını karıştıran cevap 1 puan.")],"P55")
# O6
def _p56(ax):
    c={"E":(ESKI,"#ffcc80"),"Y":(YENI,"#ffe0b2")}
    def mini(x,y,u,a,hata=False,ust="ATGC",alt="TACG"):
        _lad(ax,x,y,ust,alt,s=.42,ur=c[u][0],ufc=c[u][1],ar=c[a][0],afc=c[a][1],harf=True,fs=7.5)
        if hata: ax.add_patch(mp.Rectangle((x+2*.42-.19,y-.62),.38,1.24,fc="none",ec="#c62828",lw=2,ls="--",zorder=9))
    mini(0,0,"E","E"); _no(ax,.65,-1.05,"K")
    pos1=[(3.2,1.6,"E","Y",False,"L"),(3.2,-1.6,"Y","E",True,"M")]
    for x,y,u,a,h,et in pos1:
        mini(x,y,u,a,h,ust="ATTC" if h else "ATGC"); _no(ax,x+.65,y-1.05,et); _ok(ax,(1.5,0 if y>0 else 0),(x-.4,y),fs=9)
    pos2=[(6.6,2.4,"P"),(6.6,.8,"R"),(6.6,-.8,"S"),(6.6,-2.4,"T")]
    for i,(x,y,et) in enumerate(pos2):
        src=pos1[i//2]; u_,a_=(("E","Y") if i%2==0 else ("Y","E")) if i<2 else (("Y","E") if i%2==0 else ("E","Y")); mini(x,y,u_,a_,hata=(i==3),ust="ATTC" if i==3 else "ATGC",alt="TAAG" if i==3 else "TACG"); _no(ax,x+1.7,y,et)
        _ok(ax,(src[0]+1.5,src[1]),(x-.4,y))
    ax.text(.65,1.0,"1. eşlenme\nöncesi",ha="center",va="bottom",fontsize=9)
    ax.text(7.4,3.35,"2. eşlenme sonrası",ha="center",fontsize=9)
    ax.text(3.85,2.55,"1. eşlenme sonrası",ha="center",fontsize=9)
    ax.add_patch(mp.Rectangle((-.2,-3.75),.36,.5,fc="none",ec="#c62828",lw=2,ls="--")); ax.text(.3,-3.5,"Hatalı baz çifti",va="center",fontsize=9)
    ax.plot([3.0,3.4],[-3.5,-3.5],c=ESKI,lw=3); ax.text(3.5,-3.5,"Kalıp olan zincir",va="center",fontsize=9)
    ax.plot([3.0,3.4],[-3.95,-3.95],c=YENI,lw=3); ax.text(3.5,-3.95,"O eşlenmede kurulan zincir",va="center",fontsize=9)
    ax.set_xlim(-.6,8.7); ax.set_ylim(-4.25,3.7); ax.set_aspect("equal"); ax.axis("off")
CIZ["P56"]=(_p56,(5.4,4.6))
o("neden_sonuc","zor",
"Bir genetik laboratuvarında hazırlanan şemada bir DNA'nın art arda iki kez eşlenmesi gösterilmiştir. Her eşlenmede kalıp olan zincirler koyu, o eşlenmede kurulan zincirler turuncu çizilmiştir. İlk eşlenmede yeni zincirlerden birine yanlış bir nükleotid yerleşmiş ve bu hata onarılmamıştır; hatalı baz çiftleri kesikli kırmızı çerçeveyle gösterilmiştir.",
[("İlk eşlenmede hatanın oluştuğu DNA'yı yazınız ve hatanın neden yalnız bu DNA'da görüldüğünü açıklayınız.","M'de. Hata, M'deki yeni (turuncu) zincire yanlış nükleotid yerleşmesiyle oluşmuştur; L'deki yeni zincir ayrı bir kalıp üzerinde kurulduğu için bu hatadan etkilenmemiştir.",2,
  "M'yi bulup hatanın tek bir yeni zincirde oluştuğunu açıklamayan cevap 1 puan."),
 ("İkinci eşlenmeden sonra P, R, S, T DNA'larından hangisinin hatayı taşıdığını ve nedenini yazınız.","T. M'nin hatalı yeni zinciri ikinci eşlenmede kalıp olmuş ve karşısına bu hatalı baza uyan nükleotid yerleşmiştir; böylece hata T'de kalıcı bir baz çifti hâline gelmiştir. M'nin doğru olan eski zincirinden oluşan S ise hatasızdır.",3,
  "T'yi bulup hatalı zincirin kalıp olmasıyla açıklamayan cevap 2 puan; yalnız \"M'den gelenler hatalıdır\" diyerek S ile T'yi ayırt etmeyen cevap 1 puan."),
 ("Bu şemaya dayanarak eşlenmede oluşan hataların hücre bölünmeden önce onarılmasının neden önemli olduğunu açıklayınız.","Onarılmayan hata eşlenmeyle sonraki DNA'lara kopyalanır ve bölünmeyle yeni hücrelere aktarılır; hata kalıcı hâle gelir ve giderek daha çok hücrede görülebilir.",2,
  "Hatanın sonraki DNA'lara aktarılacağını söyleyip kalıcılığına ya da yayılmasına değinmeyen cevap 1 puan.")],"P56")
# O7
def _p57(ax):
    G=[("Arzu","Sinir hücrelerimizin çoğu bölünmediği için bu hücrelerde DNA eşlenmesi pek görülmez.","#e3f2fd","#1565c0"),
       ("Onur","Bir hücre DNA'sını eşledikten sonra bölünmeden de iki ayrı hücreymiş gibi davranır.","#fce4ec","#ad1457"),
       ("Pelin","Kemik iliğinde her gün çok sayıda kan hücresi oluştuğu için orada eşlenme sık gerçekleşir.","#e8f5e9","#2e7d32")]
    for i,(ad,t,fc,ec) in enumerate(G):
        y=-i*1.35
        ax.add_patch(mp.Circle((.45,y),.38,fc=fc,ec=ec,lw=1.5)); ax.text(.45,y,ad[0],ha="center",va="center",fontsize=11,weight="bold",color=ec)
        ax.text(.45,y-.55,ad,ha="center",va="top",fontsize=9,weight="bold")
        ax.text(1.35,y,textwrap.fill(t,50),ha="left",va="center",fontsize=9.5,bbox=dict(boxstyle="round,pad=.45",fc=fc,ec=ec,lw=1.2))
        ax.plot([.88,1.2],[y,y],c=ec,lw=1.2)
    ax.set_xlim(0,8.6); ax.set_ylim(-3.4,.6); ax.axis("off")
CIZ["P57"]=(_p57,(5.8,2.9))
o("gorus_degerlendirme","orta",
"Bir biyoloji kulübü toplantısında üç öğrenci, vücudumuzun farklı bölgelerinde DNA eşlenmesinin ne sıklıkla gerçekleştiğini tartışmıştır.",
[("Görüşü doğru olan öğrencileri yazıp her birini gerekçelendiriniz.","Arzu ve Pelin. Eşlenme bölünmeye hazırlanan hücrelerde gerçekleşir; bölünmeyen sinir hücrelerinde pek görülmez (Arzu), sürekli yeni kan hücresi üreten kemik iliğinde ise sık görülür (Pelin).",3,
  "İki doğru öğrenciyi bulup yalnız birini gerekçelendiren cevap 2 puan; yalnız birini doğru gerekçeyle yazan cevap 1 puan."),
 ("Onur'un görüşündeki yanlışı açıklayınız.","Eşlenme hücre sayısını artırmaz; eşlenmeden sonra hücre hâlâ tek hücredir ve iki DNA'yı taşır. İki ayrı hücre ancak bölünme gerçekleşince oluşur.",2,
  "Eşlenmenin hücre sayısını artırmadığını söyleyip bölünmenin gerekliliğini belirtmeyen cevap 1 puan."),
 ("Eşlenmenin hızlı gerçekleştiği bir başka vücut bölgesi örneği verip gerekçesini yazınız.","Deri alt tabakası, bağırsak iç yüzeyi ya da yara bölgesi; bu bölgelerde ölen ya da hasar gören hücrelerin yerine sürekli yeni hücre üretilir.",2,
  "Uygun bir bölge yazıp hücre yenilenmesiyle ilişkilendirmeyen cevap 1 puan.")],"P57")
# O8
GEM["P58"]=("""Three panels in a row, a school stage seen from the audience, clean illustration, same twelve teenage students in each panel wearing plain vests in four colours (red, blue, green, yellow). Panel 1: the students stand in two facing rows of six, each student holding hands with the student directly across. Panel 2: the two rows have let go of each other and stepped apart, leaving a wide gap; beside the stage a group of other students in the same four vest colours wait. Panel 3: four separate rows are on stage: each original row now has a row of new students standing facing it and holding hands with it; the new students wear orange caps, the original students wear no caps. No text, no numbers.""",["1","2","3"])
o("model_benzetme","kolay",
"Bir okulun bilim şenliğinde öğrenciler, DNA'nın eşlenmesini üç sahneden oluşan bir drama ile canlandırmıştır. Eşlenme sırasında sahneye katılan öğrenciler turuncu şapka takmıştır.",
[("Her sahnenin eşlenmenin hangi aşamasını temsil ettiğini yazınız.","1: eşlenmeden önceki çift zincirli DNA. 2: DNA'nın iki zincirinin birbirinden ayrılması. 3: serbest nükleotidlerin eski zincirlerin karşısına yerleşmesiyle iki yeni DNA'nın oluşması.",3,
  "Üç sahneden ikisini doğru eşleştiren cevap 2 puan; yalnız birini doğru eşleştiren cevap 1 puan."),
 ("3. sahnede şapkasız ve şapkalı öğrencilerin dizilişinden eşlenmeyle ilgili çıkarılacak sonucu yazınız.","Her yeni DNA'da bir sıra şapkasız (eski zincir) ve bir sıra şapkalı (yeni zincir) öğrenci vardır; eşlenmede her yeni DNA bir eski ve bir yeni zincir taşır.",2,
  "Şapkaların eski/yeni zinciri gösterdiğini söyleyip her DNA'daki dağılımı açıklamayan cevap 1 puan."),
 ("Dramanın eşleşme kuralını daha iyi göstermesi için bir öneride bulununuz.","Yelek renkleri eşleştirilmeli: örneğin kırmızı yelekliler yalnız mavi yeleklilerle, yeşil yelekliler yalnız sarı yeleklilerle el ele tutuşmalıdır; böylece A–T ve G–C eşleşmesi gösterilir.",2,
  "Renk eşleştirmesi önerip hangi rengin hangisiyle eşleşeceğini belirtmeyen cevap 1 puan.")],"P58")
# O9 — gözlem planı tasarlatan
GEM["P59"]=("""One panel: a single long white onion root lying straight on a glass microscope slide, enlarged and clean textbook illustration, side view, root tip pointing right. Three regions of the root are visible: near the very tip on the right, a small slightly darker, dense, rounded tip region; in the middle, a smooth translucent region; on the left, an older region near the bulb with a few thin root hairs. No microscope, no people, no text, no numbers.""",["K","L","M"])
o("deney_tasarimi","zor",
"Ufuk, soğan kökünün farklı bölgelerinde DNA eşlenmesinin ne sıklıkla gerçekleştiğini karşılaştırmak istiyor. Laboratuvarda mikroskop, lam, lamel ve hücreleri boyayan bir boya bulunuyor. Eşlenmiş kromozomların bölünen hücrelerde kalın, iki kollu yapılar olarak görülebildiğini biliyor.",
[("Ufuk'un sınayabileceği bir hipotez yazınız.","Kök ucuna yakın K bölgesinde, eşlenmiş kromozom taşıyan (bölünmekte olan) hücre sayısı L ve M bölgelerindekinden fazladır.",2,
  "Bölgeleri karşılaştıran ama ölçülecek şeyi (eşlenmiş kromozom taşıyan hücre sayısı) belirtmeyen cevap 1 puan."),
 ("Gözlemin adımlarını, adil bir karşılaştırma yapılacak biçimde yazınız.","1) K, L ve M bölgelerinden eşit büyüklükte parçalar kesilir. 2) Parçalar aynı boyayla aynı sürede boyanıp lam-lamel arasında ezilir. 3) Her preparatta mikroskobun aynı büyütmesinde, aynı sayıda (ör. 100) hücre sayılır ve bunların kaçında iki kollu kalın kromozom görüldüğü kaydedilir. 4) Gözlem birkaç kökle tekrarlanır.",3,
  "Üç bölgeden örnek alıp sayım yapan ama eşit koşulları (aynı boyama, aynı hücre sayısı, tekrar) belirtmeyen cevap 2 puan; yalnız \"mikroskopta bakarım\" düzeyinde kalan cevap 1 puan."),
 ("Hipotezi destekleyecek sonucu yazınız ve bu sonucu kökün büyümesiyle ilişkilendiriniz.","K bölgesinde eşlenmiş kromozom taşıyan hücre oranı en yüksek çıkar. Kök ucundaki hücreler sık bölünerek kökün uzamasını sağlar; her bölünmeden önce DNA eşlendiği için eşlenme en sık burada görülür.",2,
  "Beklenen sonucu yazıp kök uzamasıyla ilişkilendirmeyen cevap 1 puan.")],"P59")
# O10
def _p60(ax):
    t=list(range(0,8)); y=[50,100,200,400,410,405,400,400]
    ax.plot(t,y,"-o",c="#6a1b9a",lw=2,ms=5); ax.axvline(3,c="#c62828",ls="--",lw=1.4)
    ax.text(3.1,470,"Madde eklendi",color="#c62828",fontsize=9.5,va="bottom")
    ax.set_xticks(t); ax.set_ylim(0,520); ax.set_xlabel("Zaman (gün)",fontsize=9.5); ax.set_ylabel("Kaptaki hücre sayısı\n(bin)",fontsize=9.5)
    ax.grid(alpha=.3); ax.spines[["top","right"]].set_visible(False); ax.tick_params(labelsize=9)
CIZ["P60"]=(_p60,(5.2,2.9))
o("veri_yorumlama","orta",
"Bir laboratuvarda kapta üretilen deri hücreleri her gün sayılmıştır. Üçüncü günün sonunda kaba, hücrelerde DNA eşlenmesini durduran bir madde eklenmiştir.",
[("İlk üç gündeki hücre sayısı değişimini açıklayınız.","Hücre sayısı her gün iki katına çıkmıştır (50'den 400 bine); hücreler DNA'larını eşleyip bölünerek çoğalmıştır.",2,
  "Artışı yazıp eşlenme ve bölünmeyle açıklamayan cevap 1 puan."),
 ("Madde eklendikten sonra hücre sayısının artmamasını açıklayınız.","Madde eşlenmeyi durdurduğu için hücreler DNA'larını eşleyemez; eşlenme olmadan bölünme gerçekleşmediğinden hücre sayısı artmaz.",2,
  "Eşlenmenin durduğunu söyleyip bölünmenin de durmasıyla ilişkilendirmeyen cevap 1 puan."),
 ("Madde eklendikten sonra hücre sayısının azalmamasından hücreler hakkında çıkarılabilecek sonucu yazınız.","Hücre sayısı yaklaşık aynı kaldığı için madde hücreleri kısa sürede öldürmemiş, yalnız çoğalmalarını durdurmuştur.",2,
  "\"Hücreler yaşıyor\" deyip çoğalmanın durduğunu belirtmeyen cevap 1 puan.")],"P60")
# O11
o("varsayim","zor",
"Bir fen öğretmeni öğrencilerine iki \"ya öyle olsaydı\" durumu veriyor: 1. durumda hücreler DNA'larını eşlemeden bölünmekte, 2. durumda ise hücreler DNA'larını eşledikten sonra hiç bölünmeden yaşamaya devam etmektedir.",
[("1. durumda oluşan yeni hücrelerin kalıtsal bilgisinin nasıl etkileneceğini açıklayınız.","Hücredeki tek DNA takımı iki hücreye paylaştırılmak zorunda kalırdı; yeni hücreler kalıtsal bilginin yalnız bir bölümünü alır ya da hücrelerden biri hiç DNA almazdı. Hücreler eksik bilgiyle yaşamlarını sürdüremeyebilirdi.",3,
  "Yeni hücrelerin eksik kalıtsal bilgi alacağını söyleyip bunun nedenini (eşlenmemiş DNA'nın paylaştırılması) açıklamayan cevap 2 puan; yalnız \"hücreler farklı olur\" diyen cevap 1 puan."),
 ("2. durumda hücredeki DNA miktarının ve hücre sayısının nasıl değişeceğini yazınız.","Hücredeki DNA miktarı iki katına çıkar ama hücre sayısı artmazdı; eşlenme tek başına yeni hücre oluşturmaz.",2,
  "İki değişkenden yalnız birini doğru yazan cevap 1 puan."),
 ("İki durumu da değerlendirerek eşlenme ile bölünmenin birbirini nasıl tamamladığını açıklayınız.","Eşlenme kalıtsal bilginin iki tam kopyasını hazırlar; bölünme bu kopyaları iki yeni hücreye paylaştırır. Biri olmadan diğeri ya eksik bilgili hücreler ya da çoğalmayan hücreler oluşturur.",2,
  "İki olayın görevini yazıp birbirine bağlamayan cevap 1 puan.")])
# O12
CIZ["P62"]=harita({"a":(0,3.2,"Hücre bölünmesi\nöncesi","#e3f2fd"),"b":(0,1.6,"1","#fff59d"),"c":(4.6,1.6,"2","#fff59d"),"d":(4.6,3.2,"Serbest\nnükleotidler","#e3f2fd"),"e":(2.3,0,"3","#fff59d")},
                  [("a","b","DNA'nın zincirleri\nayrılır"),("b","c","kalıp olur"),("d","c","A–T, G–C\nkuralıyla"),("b","e",""),("c","e","")],gen=(5.4,3.3),xl=(-1.4,6.2),yl=(-.6,3.8),fs=9.5)
o("kavram_iliskisi","orta",
"Bir öğrenci eşlenmeyle ilgili bir kavram haritası hazırlamış ancak üç kutuyu numaralandırıp boş bırakmıştır.",
[("1, 2 ve 3 numaralı kutulara yazılması gereken kavramları yazınız.","1: Ayrılan eski zincir (kalıp zincir). 2: Yeni zincir. 3: Bir eski ve bir yeni zincirden oluşan yeni DNA.",3,
  "Üç kutudan ikisini doğru dolduran cevap 2 puan; yalnız birini doğru dolduran cevap 1 puan."),
 ("Haritadaki \"A–T, G–C kuralıyla\" bağlantısının eşlenmedeki önemini açıklayınız.","Serbest nükleotidler eski zincirdeki bazların karşısına bu kurala göre yerleşir; böylece yeni zincirin dizilişi kesin olarak belirlenir ve yeni DNA'lar eşlenen DNA'nın aynısı olur.",2,
  "Kuralın nükleotidlerin yerleşmesini belirlediğini söyleyip DNA'ların aynı olmasıyla ilişkilendirmeyen cevap 1 puan."),
 ("Haritaya \"3\" numaralı kutudan sonra eklenebilecek bir kavramı ve bağlantı ifadesini yazınız.","\"Bölünmeyle yeni hücrelere geçer\" bağlantısıyla \"Yeni hücreler\" kavramı (ya da \"kromozomda paketlenir\" bağlantısıyla \"Kromozom\").",2,
  "Uygun bir kavram yazıp bağlantı ifadesini vermeyen cevap 1 puan.")],"P62")
# O13
def _p63(ax):
    for j,(cift,et) in enumerate(((False,"K"),(True,"L"))):
        x=j*4.6; ax.add_patch(mp.Circle((x,0),1.6,fc="#ede7f6",ec="#4527a0",lw=1.6))
        _krom(ax,x-.8,.2,h=1.5,w=.26,fc="#7986cb",ec="#283593",cift=cift,bant=[(.8,"#ffca28"),(.25,"#26a69a")])
        _krom(ax,x,.1,h=1.1,w=.26,fc="#f48fb1",ec="#880e4f",cift=cift,bant=[(.6,"#26a69a")])
        _krom(ax,x+.8,0,h=.75,w=.26,fc="#a5d6a7",ec="#1b5e20",cift=cift,bant=[(.4,"#ffca28")])
        ax.text(x,-1.95,et,ha="center",fontsize=11,weight="bold")
    ax.set_xlim(-1.8,6.4); ax.set_ylim(-2.3,1.8); ax.set_aspect("equal"); ax.axis("off")
CIZ["P63"]=(_p63,(5.0,2.6))
o("karsilastirma","orta",
"Bir araştırmacı, aynı canlıya ait iki hücrenin çekirdeğini şematize etmiştir. Hücrelerden biri DNA'sını eşlemiş, diğeri henüz eşlememiştir.",
[("K ve L çekirdeklerinden hangisinin DNA'sını eşlemiş olduğunu gerekçesiyle yazınız.","L; L'deki her kromozom ortadan birbirine tutunmuş, aynı bant düzenine sahip iki koldan oluşur. Bu iki kol eşlenmeyle oluşan birbirinin aynısı iki DNA'yı taşır.",2,
  "L'yi seçip iki kollu yapıyı eşlenmeyle ilişkilendirmeyen cevap 1 puan."),
 ("İki çekirdekteki kromozom sayılarını ve DNA miktarlarını karşılaştırınız.","Kromozom sayıları aynıdır (üçer). L'deki DNA miktarı ise K'dekinin iki katıdır, çünkü her kromozom iki DNA taşır.",2,
  "Karşılaştırmalardan yalnız birini doğru yapan cevap 1 puan."),
 ("L'deki bir kromozomun iki kolundaki bantların aynı yerde olmasının nedenini açıklayınız.","Eşlenmede yeni zincirler eski zincirler kalıp olarak kullanılıp eşleşme kuralına göre kurulur; bu nedenle iki DNA'nın baz dizilişi ve taşıdığı genler aynıdır.",2,
  "Kolların aynı olduğunu söyleyip nedenini eşlenmenin kalıp ilkesine bağlamayan cevap 1 puan.")],"P63")
# O14
GEM["P64"]=("""Three panels side by side, the same small brown lizard on a flat grey rock, side view, textbook illustration. Panel 1: the lizard with a full long tail. Panel 2: the lizard with its tail broken off short, leaving a short stump; the detached tail piece lies on the rock behind it. Panel 3: the lizard some weeks later with a new tail grown from the stump; the new part is slightly shorter and a little lighter in colour than the original tail was. No text, no numbers.""",["1","2","3"])
o("neden_sonuc","orta",
"Bir doğa belgeselinde, avcısından kaçmak için kuyruğunu koparan bir kertenkelenin birkaç hafta içinde yeni bir kuyruk çıkardığı gösterilmiştir.",
[("2. ve 3. fotoğraf arasındaki sürede kuyruk kökündeki hücrelerde sık sık gerçekleşen iki olayı sırasıyla yazınız.","Önce DNA eşlenmesi, ardından hücre bölünmesi. Bu iki olay art arda tekrarlanarak çok sayıda yeni hücre oluşturur.",2,
  "İki olayı yazıp sırasını belirtmeyen ya da yalnız birini yazan cevap 1 puan."),
 ("Yeni kuyruktaki hücrelerin kertenkelenin diğer hücreleriyle aynı kalıtsal bilgiyi taşımasını açıklayınız.","Her bölünmeden önce DNA eşlenir ve birbirinin aynısı iki DNA oluşur; her yeni hücre bunlardan birini aldığı için kalıtsal bilgi değişmeden aktarılır.",3,
  "Eşlenmenin aynı DNA'ları oluşturduğunu ve bunların hücrelere paylaştırıldığını açıklayan ama \"birbirinin aynısı\" vurgusunu yapmayan cevap 2 puan; yalnız \"aynı canlı olduğu için\" diyen cevap 1 puan."),
 ("Kuyruk tamamen yenilendikten sonra bu bölgede eşlenme sıklığının nasıl değişeceğini nedeniyle açıklayınız.","Azalır; yeni hücre ihtiyacı ortadan kalktığı için hücreler daha seyrek bölünür ve eşlenme de seyrekleşir.",2,
  "Azalacağını yazıp gerekçelendirmeyen cevap 1 puan.")],"P64")
# O15
o("bilimin_dogasi","orta",
"Watson ve Crick, 1953'te DNA'nın ikili sarmal modelini yayımlarken makalelerine \"Önerdiğimiz özgül baz eşleşmesinin, kalıtsal maddenin kopyalanması için olası bir yol düşündürdüğü dikkatimizden kaçmadı.\" cümlesini eklemiştir.",
[("Özgül baz eşleşmesi ifadesiyle anlatılan özelliği açıklayınız.","DNA'da bir zincirdeki adenin karşısına yalnız timin, guanin karşısına yalnız sitozin gelir; zincirler birbirini tamamlar.",2,
  "Eşleşmeleri yazıp \"yalnız\" kısıtlamasını ya da tamamlayıcılığı belirtmeyen cevap 1 puan."),
 ("Bu özelliğin DNA'nın kendini eşlemesini nasıl mümkün kıldığını açıklayınız.","Zincirler ayrıldığında her biri kalıp olur; karşısına gelecek nükleotidler eşleşme kuralıyla kesin olarak belirlendiği için her eski zincirden eşlenen DNA'nın aynısı yeni bir DNA kurulur.",3,
  "Zincirlerin ayrılıp kalıp olduğunu yazıp yeni zincirin dizilişinin kuralla belirlendiğini açıklamayan cevap 2 puan; yalnız \"bazlar eşleşir\" diyen cevap 1 puan."),
 ("Watson ve Crick'in \"olası bir yol\" ifadesini kullanmalarını bilimin doğası açısından yorumlayınız.","Model eşlenmenin nasıl olabileceğine dair bir öneri sunuyordu; bilim insanları bunu henüz deneylerle kanıtlanmamış bir açıklama olarak sundu. Bilimsel bilgi kanıtla desteklenir ve yeni kanıtlarla sınanır.",2,
  "İfadenin bir öneri/tahmin olduğunu söyleyip kanıtla sınanma gereğine değinmeyen cevap 1 puan.")])
